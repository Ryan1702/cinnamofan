"""PPTX 自动化体检脚本（11 项硬性检查）：
1. 标准 16:9 画布尺寸 (12192000 x 6858000 EMU)
2. 字体白名单（仅限 Hiragino Sans GB 与 Menlo）
3. Menlo run 内零 CJK 字符
4. 零小于 10 pt 的字号
5. 零 Unicode 上标字符（必须使用原生 OpenXML baseline="30000" / "-25000" 上下标）
6. 零字面 `**` Markdown 残留
7. 边界守卫：内容页所有非页脚元素必须在 x ∈ [0, 1280] 且 y + h <= 668（绝不压到页脚线）
8. 文本框溢出 & 卡片越界估算检查（提前拦截字超出方框！）
9. 代码高亮对齐守卫：全课件零 `<a:spAutoFit/>`，且每个 CODE_HL 高亮条与对应行号框/代码框/注释框高度误差 ≤ 0.5 px、视觉微调偏移 ∈ [0.0, 1.6] px
10. 字形覆盖守卫（macOS）：验证每个 run 的所有非空白字符均真实存在于其声明字体的 cmap 表中（零缺字回落 / 零 emoji 替代）
11. 原始未渲染公式守卫：零残留 `_{` / `^{`、零未渲染数学下标（如 `t_A`, `T_i`, `log_2`, `(1101)_2`）、零未渲染上标（如 `10^i`, `a^b`）
"""

import math
import os
import re
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile

EMU_PER_PX = 9525.0
CANVAS_W = 1280.0
FOOTER_LINE_Y = 672.0
CONTENT_MAX_Y = 668.0

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
}
ALLOWED_FONTS = {"Hiragino Sans GB", "Menlo"}
CJK_RE = re.compile(r"[\u3000-\u303f\u3400-\u9fff\uff00-\uffef]")
UNI_SUP_RE = re.compile(r"[\u2070\u00b9\u00b2\u00b3\u2074-\u2079\u207f]")
FONT_FILES = {
    "Hiragino Sans GB": "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "Menlo": "/System/Library/Fonts/Menlo.ttc",
}
CPP_SNAKE_ALLOW = {
    "lower_bound", "upper_bound", "sync_with_stdio", "stable_sort",
    "priority_queue", "__builtin_popcount", "builtin_popcount",
    "size_t", "qpow_rec", "qpow_iterative", "next_permutation",
    "push_back", "make_pair", "long_long", "max_element", "min_element",
    "bit_width", "INT_MAX", "INT_MIN", "LLONG_MAX", "LLONG_MIN",
    "unordered_map", "unordered_set", "is_same",
    "push_front", "pop_front", "pop_back", "emplace_back",
    "prev_permutation", "to_string", "nth_element", "is_sorted",
    "make_tuple", "ios_base", "partial_sum", "adjacent_difference",
    "UINT64_MAX", "INT64_MAX",
}


def _load_font_cmaps():
    cmaps = {}
    for fam, path in FONT_FILES.items():
        if not os.path.exists(path):
            continue
        with open(path, "rb") as f:
            data = f.read()
        off = struct.unpack(">I", data[12:16])[0] if data[:4] == b"ttcf" else 0
        num_tables = struct.unpack(">H", data[off + 4:off + 6])[0]
        cmap_off = None
        for i in range(num_tables):
            t_off = off + 12 + i * 16
            if data[t_off:t_off + 4] == b"cmap":
                cmap_off = struct.unpack(">I", data[t_off + 8:t_off + 12])[0]
                break
        if cmap_off is None:
            continue
        num_sub = struct.unpack(">H", data[cmap_off + 2:cmap_off + 4])[0]
        cps = set()
        for i in range(num_sub):
            rec = cmap_off + 4 + i * 8
            _, _, sub_off = struct.unpack(">HHI", data[rec:rec + 8])
            st = cmap_off + sub_off
            fmt = struct.unpack(">H", data[st:st + 2])[0]
            if fmt == 4:
                seg_x2 = struct.unpack(">H", data[st + 6:st + 8])[0]
                seg = seg_x2 // 2
                ends = struct.unpack(f">{seg}H", data[st + 14:st + 14 + seg_x2])
                starts = struct.unpack(f">{seg}H", data[st + 16 + seg_x2:st + 16 + 2 * seg_x2])
                for s_c, e_c in zip(starts, ends):
                    if s_c != 0xFFFF:
                        cps.update(range(s_c, e_c + 1))
            elif fmt == 12:
                n_grp = struct.unpack(">I", data[st + 12:st + 16])[0]
                for g in range(n_grp):
                    s_c, e_c, _ = struct.unpack(">III", data[st + 16 + g * 12:st + 28 + g * 12])
                    cps.update(range(s_c, e_c + 1))
        cmaps[fam] = cps
    return cmaps


def _char_width_px(ch: str, sz_px: float, is_code: bool, is_sup: bool) -> float:
    scale = 0.68 if is_sup else 1.0
    if CJK_RE.match(ch):
        return sz_px * 1.03 * scale
    if ch == " ":
        return sz_px * (0.60 if is_code else 0.34) * scale
    return sz_px * (0.61 if is_code else 0.57) * scale


def _get_xfrm(sp):
    spPr = sp.find("p:spPr", NS)
    if spPr is None:
        return None
    xfrm = spPr.find("a:xfrm", NS)
    if xfrm is None:
        return None
    off = xfrm.find("a:off", NS)
    ext = xfrm.find("a:ext", NS)
    if off is None or ext is None:
        return None
    return (
        int(off.get("x", 0)) / EMU_PER_PX,
        int(off.get("y", 0)) / EMU_PER_PX,
        int(ext.get("cx", 0)) / EMU_PER_PX,
        int(ext.get("cy", 0)) / EMU_PER_PX,
    )


def _estimate_text_height(txBody, box_w: float) -> float:
    bodyPr = txBody.find("a:bodyPr", NS)
    if bodyPr is not None and bodyPr.get("wrap") == "none":
        wrap = False
    else:
        wrap = True
    ml = int(bodyPr.get("lIns", 0)) / EMU_PER_PX if bodyPr is not None else 0
    mr = int(bodyPr.get("rIns", 0)) / EMU_PER_PX if bodyPr is not None else 0
    mt = int(bodyPr.get("tIns", 0)) / EMU_PER_PX if bodyPr is not None else 0
    mb = int(bodyPr.get("bIns", 0)) / EMU_PER_PX if bodyPr is not None else 0
    avail_w = max(10.0, box_w - ml - mr)

    total_h = mt + mb
    for p in txBody.findall("a:p", NS):
        pPr = p.find("a:pPr", NS)
        ln_ratio = 1.25
        ln_pts = None
        spc_aft_px = 0.0
        mar_l_px = 0.0
        indent_px = 0.0
        if pPr is not None:
            mar_l_px = int(pPr.get("marL", 0)) / EMU_PER_PX
            indent_px = int(pPr.get("indent", 0)) / EMU_PER_PX
            lnSpc = pPr.find("a:lnSpc", NS)
            if lnSpc is not None:
                pct = lnSpc.find("a:spcPct", NS)
                pts = lnSpc.find("a:spcPts", NS)
                if pct is not None:
                    ln_ratio = int(pct.get("val", 125000)) / 100000.0
                elif pts is not None:
                    ln_pts = int(pts.get("val", 1200)) / 100.0 / 0.75
            spcAft = pPr.find("a:spcAft", NS)
            if spcAft is not None:
                pts = spcAft.find("a:spcPts", NS)
                if pts is not None:
                    spc_aft_px = int(pts.get("val", 0)) / 100.0 / 0.75

        first_line_w = max(10.0, avail_w - max(0.0, mar_l_px + indent_px))
        cont_line_w = max(10.0, avail_w - max(0.0, mar_l_px))

        max_sz = 16.0
        cur_w = 0.0
        lines = 1
        has_text = False
        for r in p.findall("a:r", NS):
            t_el = r.find("a:t", NS)
            txt = t_el.text if (t_el is not None and t_el.text) else ""
            if not txt:
                continue
            has_text = True
            rPr = r.find("a:rPr", NS)
            sz_px = (int(rPr.get("sz", 1200)) / 100.0) / 0.75 if rPr is not None else 16.0
            if sz_px > max_sz:
                max_sz = sz_px
            is_sup = rPr is not None and rPr.get("baseline") is not None and int(rPr.get("baseline", 0)) != 0
            lat = rPr.find("a:latin", NS) if rPr is not None else None
            is_code = lat is not None and lat.get("typeface") == "Menlo"
            for ch in txt:
                if ch == "\n":
                    lines += 1
                    cur_w = 0.0
                    continue
                cw = _char_width_px(ch, sz_px, is_code, is_sup)
                line_limit = first_line_w if lines == 1 else cont_line_w
                if wrap and cur_w > 0 and cur_w + cw > line_limit:
                    lines += 1
                    cur_w = cw
                else:
                    cur_w += cw
        line_h = ln_pts if ln_pts is not None else (max_sz * ln_ratio)
        if not has_text:
            total_h += line_h * 0.5
        else:
            total_h += lines * line_h + spc_aft_px
    return total_h


def verify_pptx(path: str) -> bool:
    ok = True
    with zipfile.ZipFile(path, "r") as z:
        pres_xml = z.read("ppt/presentation.xml").decode("utf-8")
        m_sz = re.search(r'<p:sldSz[^>]*cx="(\d+)"[^>]*cy="(\d+)"', pres_xml)
        if not m_sz or (m_sz.group(1), m_sz.group(2)) != ("12192000", "6858000"):
            print(f"[FAIL] Slide size invalid: {m_sz.group(0) if m_sz else 'MISSING'}")
            ok = False
        else:
            print("[PASS] 1. Slide size: 12192000 x 6858000 EMU (13.333 x 7.5 in)")

        slide_names = sorted(
            [n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
            key=lambda s: int(re.findall(r"\d+", s)[0]),
        )
        print(f"[INFO] Total slides: {len(slide_names)}")

        fonts = {}
        cjk_in_menlo = []
        tiny_fonts = []
        uni_sups = []
        literal_stars = []
        boundary_issues = []
        overflow_issues = []
        code_align_issues = []
        raw_formula_issues = []
        missing_glyphs = {}
        font_cmaps = _load_font_cmaps()

        for idx, sn in enumerate(slide_names, 1):
            is_cover = (idx == 1)
            raw = z.read(sn)
            root = ET.fromstring(raw)

            # Collect runs checks
            for r in root.findall(".//a:r", NS):
                rPr = r.find("a:rPr", NS)
                t_el = r.find("a:t", NS)
                txt = t_el.text if (t_el is not None and t_el.text) else ""
                if UNI_SUP_RE.search(txt):
                    uni_sups.append((sn, txt[:30]))
                if "**" in txt:
                    literal_stars.append((sn, txt[:30]))
                if rPr is None:
                    continue
                sz = rPr.get("sz")
                if sz and int(sz) < 1000 and txt.strip():
                    tiny_fonts.append((sn, int(sz) / 100, txt[:20]))
                run_fams = set()
                for tag in ("a:latin", "a:ea", "a:cs"):
                    el = rPr.find(tag, NS)
                    if el is not None:
                        tf = el.get("typeface")
                        if tf:
                            fonts[tf] = fonts.get(tf, 0) + 1
                            run_fams.add(tf)
                if "Menlo" in run_fams and CJK_RE.search(txt):
                    cjk_in_menlo.append((sn, txt[:40]))
                lat_el = rPr.find("a:latin", NS)
                decl_fam = lat_el.get("typeface") if lat_el is not None else None
                if decl_fam in font_cmaps and txt:
                    cmap = font_cmaps[decl_fam]
                    for ch in txt:
                        if ch in ("\t", "\n", "\r", " "):
                            continue
                        if ord(ch) not in cmap:
                            missing_glyphs.setdefault((decl_fam, ch, f"U+{ord(ch):04X}"), set()).add(sn)

            # Collect cards for containment checks & shapes for Check 9
            cards = []
            hl_bars = []
            slide_tbs = []
            for sp in root.findall(".//p:spTree/p:sp", NS):
                xf = _get_xfrm(sp)
                if xf is None:
                    continue
                x, y, w, h = xf
                spPr = sp.find("p:spPr", NS)
                prst = spPr.find("a:prstGeom", NS) if spPr is not None else None
                if prst is not None and prst.get("prst") == "roundRect" and w >= 240 and h >= 95:
                    cards.append((x, y, w, h))

                # Detect CODE_HL highlight bars (#DCEBFF, w >= 100)
                if spPr is not None and w >= 100 and h <= 45:
                    solid = spPr.find("a:solidFill", NS)
                    srgb = solid.find("a:srgbClr", NS) if solid is not None else None
                    if srgb is not None and srgb.get("val", "").upper() == "DCEBFF":
                        hl_bars.append((x, y, w, h))

                # Boundary check on non-cover content slides (skip footer y >= 670 and decorative full-width top bar y == 0)
                if not is_cover:
                    if y < 670 and y + h > CONTENT_MAX_Y and w > 40 and h > 10:
                        boundary_issues.append((sn, f"bottom={y + h:.1f} > {CONTENT_MAX_Y} (y={y:.1f}, h={h:.1f}, w={w:.1f})"))
                    if y >= 10 and (x < -1 or x + w > CANVAS_W + 1):
                        boundary_issues.append((sn, f"horiz x={x:.1f}..{x + w:.1f}"))

                # Textbox overflow & card bottom check
                txBody = sp.find("p:txBody", NS)
                if txBody is None:
                    continue
                full_txt = "".join(t.text or "" for t in txBody.findall(".//a:t", NS)).strip()
                if not full_txt:
                    continue
                slide_tbs.append((x, y, w, h, full_txt))
                # Skip footer
                if y >= 670:
                    continue
                est_h = _estimate_text_height(txBody, w)
                # Ignore code boxes with explicit single-line spacing when width fits (allow tiny 6px tolerance)
                if est_h > h + 6.0:
                    overflow_issues.append((sn, f"textbox overflow est={est_h:.1f} > h={h:.1f} | {full_txt[:28]!r}"))
                # Check against tightest enclosing card
                enclosing = [
                    c for c in cards
                    if c[0] - 2 <= x and x + w <= c[0] + c[2] + 2
                    and c[1] - 2 <= y and y < c[1] + c[3]
                    and not (abs(c[0] - x) < 1 and abs(c[1] - y) < 1 and abs(c[2] - w) < 1 and abs(c[3] - h) < 1)
                ]
                if enclosing:
                    card = min(enclosing, key=lambda c: c[2] * c[3])
                    est_bot = y + est_h
                    card_bot = card[1] + card[3]
                    if est_bot > card_bot - 6.0:
                        overflow_issues.append((sn, f"card overflow est_bot={est_bot:.1f} vs card_bot={card_bot:.1f} | {full_txt[:28]!r}"))

            # Collect code-box rectangles (light blue #F3F8FF CODE_BG rects) so Check 11 skips literal code/output inside code boxes
            code_boxes = []
            for sp in root.findall(".//p:spTree/p:sp", NS):
                xf = _get_xfrm(sp)
                if xf is None:
                    continue
                spPr = sp.find("p:spPr", NS)
                if spPr is not None:
                    solid = spPr.find("a:solidFill", NS)
                    srgb = solid.find("a:srgbClr", NS) if solid is not None else None
                    if srgb is not None and srgb.get("val", "").upper() == "F3F8FF" and xf[2] >= 180 and xf[3] >= 40:
                        code_boxes.append(xf)

            # Check 11: Zero unrendered raw math formulas in prose / tables (skip code boxes)
            for node in root.findall(".//p:spTree/p:sp", NS) + root.findall(".//a:tc", NS):
                txBody = node.find("p:txBody", NS) if node.tag.endswith("sp") else node.find("a:txBody", NS)
                if txBody is None:
                    continue
                if node.tag.endswith("sp"):
                    nxf = _get_xfrm(node)
                    if nxf is not None and any(
                        cb[0] - 2 <= nxf[0] and nxf[0] + nxf[2] <= cb[0] + cb[2] + 4
                        and cb[1] - 2 <= nxf[1] and nxf[1] + nxf[3] <= cb[1] + cb[3] + 2
                        for cb in code_boxes
                    ):
                        continue
                for p in txBody.findall("a:p", NS):
                    full = "".join((t.text or "") for t in p.findall(".//a:t", NS)).strip()
                    if not full:
                        continue
                    if ".cpp" in full or ".txt" in full:
                        continue
                    if "_{" in full or "^{" in full:
                        raw_formula_issues.append((sn, f"unparsed brace: {full[:44]!r}"))
                    for m in re.finditer(r"[A-Za-z0-9)\]]+(?:_[A-Za-z0-9]+)+", full):
                        tok = m.group(0)
                        if tok in CPP_SNAKE_ALLOW or tok.startswith("__"):
                            continue
                        raw_formula_issues.append((sn, f"raw sub {tok!r} in {full[:44]!r}"))
                    for m in re.finditer(r"\S\^\S", full):
                        tok = m.group(0)
                        if tok in ("、^、", "'^'", "`^`", "|^~"):
                            continue
                        raw_formula_issues.append((sn, f"raw sup {tok!r} in {full[:44]!r}"))

            # Check 9: Zero <a:spAutoFit/> anywhere + CODE_HL bar alignment with ln_tb/cd_tb/cmt_tb
            sp_autofits = root.findall(".//a:spAutoFit", NS)
            if sp_autofits:
                code_align_issues.append((sn, f"found {len(sp_autofits)} <a:spAutoFit/> element(s) — must use MSO_AUTO_SIZE.NONE"))
            for bx, by, bw, bh in hl_bars:
                b_cy = by + bh / 2.0
                row_matches = [
                    (tx, ty, tw, th, txt)
                    for tx, ty, tw, th, txt in slide_tbs
                    if tx >= bx - 2.0 and tx + tw <= bx + bw + 4.0
                    and abs((ty + th / 2.0) - b_cy) <= bh * 0.45
                ]
                code_matches = [m for m in row_matches if m[2] > 60]
                if not code_matches:
                    code_align_issues.append((sn, f"hl bar at y={by:.1f}, h={bh:.1f} has no aligned code textbox"))
                    continue
                for tx, ty, tw, th, txt in row_matches:
                    dy = by - ty
                    if abs(th - bh) > 0.5 or not (0.0 <= dy <= 1.6):
                        code_align_issues.append(
                            (sn, f"misaligned row: bar(y={by:.2f}, h={bh:.2f}) vs tb(y={ty:.2f}, h={th:.2f}, dy={dy:.2f}) | {txt[:24]!r}")
                        )

        def report(num, ok_flag, pass_msg, fail_label, items):
            nonlocal ok
            if items:
                print(f"[FAIL] {num}. {fail_label} ({len(items)}):")
                for item in items[:15]:
                    print("  ", item)
                ok = False
            else:
                print(f"[PASS] {num}. {pass_msg}")

        bad_fonts = sorted(set(fonts.keys()) - ALLOWED_FONTS)
        if bad_fonts:
            print(f"[FAIL] 2. Disallowed fonts found: {bad_fonts}")
            ok = False
        else:
            print(f"[PASS] 2. Fonts strictly safe: {fonts}")

        report(3, not cjk_in_menlo, "Zero CJK characters inside Menlo runs", "CJK found in Menlo runs", cjk_in_menlo)
        report(4, not tiny_fonts, "Zero font sizes below 10 pt", "Font sizes < 10pt found", tiny_fonts)
        report(5, not uni_sups, "Zero Unicode superscript chars (all native baseline)", "Unicode superscripts found", uni_sups)
        report(6, not literal_stars, "Zero literal ** markdown markers", "Literal ** found", literal_stars)
        report(7, not boundary_issues, "All content shapes strictly inside bounds & above footer", "Boundary/footer violations", boundary_issues)
        report(8, not overflow_issues, "Zero estimated textbox/card overflows", "Potential textbox/card overflows", overflow_issues)
        report(9, not code_align_issues, "Zero spAutoFit & all code highlight bars aligned with code/line-number/comment rows", "Code row/highlight alignment or spAutoFit issues", code_align_issues)
        glyph_items = [(k, sorted(v)) for k, v in sorted(missing_glyphs.items())]
        if font_cmaps:
            report(10, not glyph_items, "All glyphs natively present in declared macOS font cmaps (zero fallback/emoji)", "Missing glyphs in declared font", glyph_items)
        else:
            print("[SKIP] 10. macOS font files not found locally for cmap check")
        report(11, not raw_formula_issues, "Zero unrendered raw math formulas (all superscripts/subscripts natively rendered)", "Unrendered raw math formulas found", raw_formula_issues)

    return ok


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/ppt_kit/verify.py <path.pptx>")
        sys.exit(2)
    sys.exit(0 if verify_pptx(sys.argv[1]) else 1)
