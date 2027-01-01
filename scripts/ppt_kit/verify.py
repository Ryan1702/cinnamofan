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
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    "a14": "http://schemas.microsoft.com/office/drawing/2010/main",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
}
M_NS = NS["m"]
A14_NS = NS["a14"]
MC_NS = NS["mc"]
ALLOWED_FONTS = {"Hiragino Sans GB", "Menlo"}
ALLOWED_OMML_FONTS = {"Hiragino Sans GB", "Menlo", "Cambria Math"}
RAW_LATEX_RE = re.compile(
    r"\\(?:frac|sum|prod|begin\{|end\{|neg\b|lfloor|lceil|binom|sqrt|equiv|cap\b|cup\b|subseteq|pmod\b|textcolor)"
)
BANNED_MATH_GLYPHS_RE = re.compile(r"[⌈⌉⌊⌋¬∨∧⊕⊗∑∏∫∬≡≈↔⇒⟺∤∈∉⊆∪∩∀∃Σ]")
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
    "UINT64_MAX", "INT64_MAX", "builtin_ctzll",
    "builtin_popcount", "builtin_popcountll", "max_right",
    "julian_p7075", "steady_clock", "uniform_int_distribution", "mt19937_64",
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
        omml_issues = []
        banned_glyph_issues = []
        missing_glyphs = {}
        font_cmaps = _load_font_cmaps()
        omml_count = 0

        for idx, sn in enumerate(slide_names, 1):
            is_cover = (idx == 1)
            raw = z.read(sn)
            root = ET.fromstring(raw)

            # Build parent map & mark OMML / formula-fallback subtrees
            parent_map = {child: par for par in root.iter() for child in par}

            def _in_tag(el, tag_set):
                cur = el
                while cur is not None:
                    if cur.tag in tag_set:
                        return True
                    cur = parent_map.get(cur)
                return False

            def _in_formula_fallback(el):
                cur = el
                while cur is not None:
                    if cur.tag == f"{{{MC_NS}}}Fallback":
                        ac = parent_map.get(cur)
                        if ac is not None and ac.find(f".//{{{A14_NS}}}m") is not None:
                            return True
                    cur = parent_map.get(cur)
                return False

            omml_tags = {f"{{{A14_NS}}}m", f"{{{M_NS}}}oMath", f"{{{M_NS}}}oMathPara"}

            # Collect runs checks
            for r in root.findall(".//a:r", NS):
                in_omml = _in_tag(r, omml_tags)
                in_fb = _in_formula_fallback(r)
                rPr = r.find("a:rPr", NS)
                t_el = r.find("a:t", NS)
                txt = t_el.text if (t_el is not None and t_el.text) else ""
                if not in_omml and not in_fb:
                    if UNI_SUP_RE.search(txt):
                        uni_sups.append((sn, txt[:30]))
                    if "**" in txt:
                        literal_stars.append((sn, txt[:30]))
                if rPr is None:
                    continue
                sz = rPr.get("sz")
                if not in_omml and sz and int(sz) < 1000 and txt.strip():
                    tiny_fonts.append((sn, int(sz) / 100, txt[:20]))
                run_fams = set()
                for tag in ("a:latin", "a:ea", "a:cs"):
                    el = rPr.find(tag, NS)
                    if el is not None:
                        tf = el.get("typeface")
                        if tf:
                            if not in_omml:
                                fonts[tf] = fonts.get(tf, 0) + 1
                            elif tf not in ALLOWED_OMML_FONTS:
                                omml_issues.append((sn, f"disallowed OMML font: {tf}"))
                            run_fams.add(tf)
                if not in_omml and "Menlo" in run_fams and CJK_RE.search(txt):
                    cjk_in_menlo.append((sn, txt[:40]))
                lat_el = rPr.find("a:latin", NS)
                decl_fam = lat_el.get("typeface") if lat_el is not None else None
                if not in_omml and not in_fb and decl_fam in font_cmaps and txt:
                    cmap = font_cmaps[decl_fam]
                    for ch in txt:
                        if ch in ("\t", "\n", "\r", " "):
                            continue
                        if ord(ch) not in cmap:
                            missing_glyphs.setdefault((decl_fam, ch, f"U+{ord(ch):04X}"), set()).add(sn)

            # Check 12a: OMML structure & zero raw LaTeX leak in <m:t>
            for omp in root.findall(f".//{{{M_NS}}}oMathPara"):
                omml_count += 1
                if omp.find(f"{{{M_NS}}}oMath") is None:
                    omml_issues.append((sn, "<m:oMathPara> missing <m:oMath> child"))
            for mt in root.findall(f".//{{{M_NS}}}t"):
                if mt.text and RAW_LATEX_RE.search(mt.text):
                    omml_issues.append((sn, f"raw LaTeX inside <m:t>: {mt.text[:40]!r}"))
            for c_tag in ("sub", "sup", "lim"):
                for sub_el in root.findall(f".//{{{M_NS}}}{c_tag}"):
                    if sub_el.find(f".//{{{M_NS}}}nor") is not None:
                        omml_issues.append((sn, f"<m:nor> inside <m:{c_tag}> causes oversized script in PowerPoint — use \\mathrm{{...}}"))
            for ac in root.findall(f".//{{{MC_NS}}}AlternateContent"):
                ch = ac.find(f"{{{MC_NS}}}Choice")
                if ch is None or ch.find(f".//{{{A14_NS}}}m") is None:
                    continue
                omml_count += len(ch.findall(f".//{{{M_NS}}}oMath"))
                sp_el = ch.find("p:sp", NS)
                if sp_el is not None:
                    xf = _get_xfrm(sp_el)
                    if xf is not None:
                        fx, fy, fw, fh = xf
                        if not is_cover and (fx < 62 or fx + fw > 1218 or fy < 136 or fy + fh > 658):
                            omml_issues.append((sn, f"formula out of safe area: x={fx:.1f}..{fx+fw:.1f}, y={fy:.1f}..{fy+fh:.1f}"))
                        has_tall = ch.find(f".//{{{M_NS}}}nary") is not None or ch.find(f".//{{{M_NS}}}f") is not None
                        if has_tall and fh < 60.0:
                            omml_issues.append((sn, f"tall formula (nary/frac) box height {fh:.1f}px < 60px"))
                        for eq_arr in ch.findall(f".//{{{M_NS}}}eqArr"):
                            k_rows = len(eq_arr.findall(f"{{{M_NS}}}e"))
                            min_h = 40.0 * k_rows + 16.0
                            if fh < min_h:
                                omml_issues.append((sn, f"eqArr ({k_rows} rows) box height {fh:.1f}px < {min_h:.1f}px"))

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
            for sp in root.findall(".//p:sp", NS):
                xf = _get_xfrm(sp)
                if xf is None:
                    continue
                spPr = sp.find("p:spPr", NS)
                if spPr is not None:
                    solid = spPr.find("a:solidFill", NS)
                    srgb = solid.find("a:srgbClr", NS) if solid is not None else None
                    if srgb is not None and srgb.get("val", "").upper() == "F3F8FF" and xf[2] >= 180 and xf[3] >= 40:
                        code_boxes.append(xf)

            # Check 11/12b/13: Zero unrendered raw math formulas, LaTeX leaks, or banned bare math glyphs
            for node in root.findall(".//p:sp", NS) + root.findall(".//a:tc", NS):
                if _in_tag(node, omml_tags) or _in_formula_fallback(node):
                    continue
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
                    if _in_tag(p, omml_tags):
                        continue
                    # Only inspect non-OMML <a:t> inside this paragraph
                    parts = []
                    for t_el in p.findall(".//a:t", NS):
                        if not _in_tag(t_el, omml_tags) and not _in_formula_fallback(t_el):
                            parts.append(t_el.text or "")
                    full = "".join(parts).strip()
                    if not full:
                        continue
                    if ".cpp" in full or ".txt" in full or ".md" in full:
                        continue
                    if RAW_LATEX_RE.search(full):
                        omml_issues.append((sn, f"raw LaTeX leak in text: {full[:44]!r}"))
                    m_bg = BANNED_MATH_GLYPHS_RE.search(full)
                    if m_bg:
                        banned_glyph_issues.append((sn, f"banned bare glyph {m_bg.group(0)!r} in {full[:44]!r}"))
                    if "_{" in full or "^{" in full:
                        raw_formula_issues.append((sn, f"unparsed brace: {full[:44]!r}"))
                    for m in re.finditer(r"[A-Za-z0-9)\]]+(?:_[A-Za-z0-9]+)+", full):
                        tok = m.group(0)
                        if tok in CPP_SNAKE_ALLOW or tok.startswith("__") or re.fullmatch(r"[A-Z][A-Z0-9]*_[A-Z0-9_]+", tok):
                            continue
                        raw_formula_issues.append((sn, f"raw sub {tok!r} in {full[:44]!r}"))
                    for m in re.finditer(r"\S\^\S", full):
                        tok = m.group(0)
                        if tok in ("、^、", "'^'", "`^`", "|^~", "(^)"):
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
        report(12, not omml_issues, f"OMML native formula integrity & zero LaTeX leaks (oMath nodes checked: {omml_count})", "OMML/LaTeX leak issues", omml_issues)
        report(13, not banned_glyph_issues, "Zero banned bare math glyphs outside OMML", "Banned bare math glyphs found", banned_glyph_issues)

    return ok


def _pt_to_seg_dist(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> float:
    dx, dy = x2 - x1, y2 - y1
    lsq = dx * dx + dy * dy
    if lsq < 1e-9:
        return math.hypot(px - x1, py - y1)
    t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / lsq))
    return math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))


def verify_svg_dir(svg_dir: str) -> bool:
    """SVG arrow geometry check: tiny markers, collinear overlaps, node piercing, short shafts."""
    ok = True
    issues = []
    svg_files = sorted(f for f in os.listdir(svg_dir) if f.endswith(".svg"))
    SVG_NS = "http://www.w3.org/2000/svg"
    for fname in svg_files:
        path = os.path.join(svg_dir, fname)
        raw = open(path, "r", encoding="utf-8").read()
        if 'marker_size="sm"' in raw:
            issues.append((fname, 'uses marker_size="sm"'))
        root = ET.fromstring(raw)
        # Collect small graph-node circles (12 <= r <= 40)
        circles = []
        for c in root.findall(f".//{{{SVG_NS}}}circle"):
            try:
                cx = float(c.get("cx", "0"))
                cy = float(c.get("cy", "0"))
                r = float(c.get("r", "0"))
                if 12.0 <= r <= 40.0:
                    circles.append((cx, cy, r))
            except ValueError:
                pass
        # Collect straight directed lines (marker-end present)
        dir_lines = []
        for ln in root.findall(f".//{{{SVG_NS}}}line"):
            if not ln.get("marker-end"):
                continue
            try:
                x1, y1 = float(ln.get("x1")), float(ln.get("y1"))
                x2, y2 = float(ln.get("x2")), float(ln.get("y2"))
            except (TypeError, ValueError):
                continue
            length = math.hypot(x2 - x1, y2 - y1)
            if length < 12.0:
                issues.append((fname, f"very short directed line len={length:.1f} at ({x1:.0f},{y1:.0f})->({x2:.0f},{y2:.0f})"))
            dir_lines.append((x1, y1, x2, y2))
            # Piercing check against non-endpoint circles
            for cx, cy, r in circles:
                d_end1 = math.hypot(cx - x1, cy - y1)
                d_end2 = math.hypot(cx - x2, cy - y2)
                if d_end1 <= r + 14.0 or d_end2 <= r + 14.0:
                    continue
                d_seg = _pt_to_seg_dist(cx, cy, x1, y1, x2, y2)
                if d_seg < r + 4.0:
                    issues.append((fname, f"directed line pierces circle ({cx:.0f},{cy:.0f}, r={r:.0f}) dist={d_seg:.1f}"))
        # Collinear overlap check between opposite directed lines
        for i in range(len(dir_lines)):
            ax1, ay1, ax2, ay2 = dir_lines[i]
            amx, amy = (ax1 + ax2) / 2.0, (ay1 + ay2) / 2.0
            for j in range(i + 1, len(dir_lines)):
                bx1, by1, bx2, by2 = dir_lines[j]
                bmx, bmy = (bx1 + bx2) / 2.0, (by1 + by2) / 2.0
                if math.hypot(amx - bmx, amy - bmy) < 4.0:
                    if math.hypot(ax1 - bx2, ay1 - by2) < 16.0 and math.hypot(ax2 - bx1, ay2 - by1) < 16.0:
                        issues.append((fname, f"collinear overlapping bidirectional edges near ({amx:.0f},{amy:.0f})"))
        # Check 14b: Headless curved arrow guard in directed graphs
        all_paths = root.findall(f".//{{{SVG_NS}}}path")
        has_directed = bool(dir_lines) or any(p.get("marker-end") for p in all_paths)
        if has_directed and circles:
            for p_el in all_paths:
                if p_el.get("marker-end"):
                    continue
                fill = (p_el.get("fill") or "").lower()
                stroke = (p_el.get("stroke") or "").lower()
                d_str = (p_el.get("d") or "").strip()
                if fill != "none" or not stroke or stroke == "none" or not d_str:
                    continue
                if d_str.upper().endswith("Z") or not re.search(r"[QCAqca]", d_str):
                    continue
                nums = re.findall(r"-?\d+(?:\.\d+)?", d_str)
                if len(nums) < 4:
                    continue
                sx, sy = float(nums[0]), float(nums[1])
                ex, ey = float(nums[-2]), float(nums[-1])
                near_start = any(math.hypot(cx - sx, cy - sy) <= r + 18.0 for cx, cy, r in circles)
                near_end = any(math.hypot(cx - ex, cy - ey) <= r + 18.0 for cx, cy, r in circles)
                if near_start and near_end:
                    issues.append((fname, f"headless curved arrow in directed graph: ({sx:.0f},{sy:.0f})->({ex:.0f},{ey:.0f}) missing marker-end"))
    if issues:
        print(f"[FAIL] 14. SVG arrow geometry issues ({len(issues)}):")
        for item in issues[:15]:
            print("  ", item)
        ok = False
    else:
        print(f"[PASS] 14. SVG arrow geometry clean across {len(svg_files)} slides")

    # Check 15: Automated element overlap & containment guard
    overlap_issues = []
    for fname in svg_files:
        path = os.path.join(svg_dir, fname)
        raw = open(path, "r", encoding="utf-8").read()
        root = ET.fromstring(raw)

        # Collect graph-node / badge circles (12 <= r <= 42)
        circles = []
        for c in root.findall(f".//{{{SVG_NS}}}circle"):
            try:
                cx = float(c.get("cx", "0"))
                cy = float(c.get("cy", "0"))
                r = float(c.get("r", "0"))
                if 12.0 <= r <= 42.0:
                    circles.append((cx, cy, r))
            except ValueError:
                pass

        # Collect content rects (exclude accent stripes, full-canvas bg, and code-box header fill strips)
        raw_rects = []
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            try:
                rx = float(el.get("x", "0"))
                ry = float(el.get("y", "0"))
                rw = float(el.get("width", "0"))
                rh = float(el.get("height", "0"))
            except ValueError:
                continue
            if rw < 24.0 or rh < 20.0:
                continue
            if rw >= 1200.0 and rh >= 650.0:
                continue
            fill = (el.get("fill") or "").upper()
            if fill == "NONE":
                continue
            fop = el.get("fill-opacity")
            if fop is not None:
                try:
                    if float(fop) < 0.7:
                        continue
                except ValueError:
                    pass
            raw_rects.append((rx, ry, rw, rh, fill))

        rects = []
        for rx, ry, rw, rh, fill in raw_rects:
            # Skip macOS code-box header bar fill (#E5F0FD) that intentionally overlays top of #F3F8FF frame
            if fill == "#E5F0FD" and any(
                f2 == "#F3F8FF" and abs(rx - x2) < 1.0 and abs(rw - w2) < 1.0 and abs(ry - y2) < 2.0
                for x2, y2, w2, h2, f2 in raw_rects
            ):
                continue
            rects.append((rx, ry, rw, rh))

        # 15a. Circle vs non-enclosing rect overlap (2px clearance)
        for cx, cy, r in circles:
            for rx, ry, rw, rh in rects:
                if rx - 1.0 <= cx - r and ry - 1.0 <= cy - r and cx + r <= rx + rw + 1.0 and cy + r <= ry + rh + 1.0:
                    continue
                if cx + r + 2.0 > rx and cx - r - 2.0 < rx + rw and cy + r + 2.0 > ry and cy - r - 2.0 < ry + rh:
                    overlap_issues.append(
                        (fname, f"circle({cx:.0f},{cy:.0f},r={r:.0f}) overlaps rect({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f})")
                    )

        # 15b. Formula vs sibling formula / non-enclosing rect / circle
        formulas = []
        for g in root.findall(f".//{{{SVG_NS}}}g"):
            if g.get("data-pptx-replace-with") != "formula":
                continue
            try:
                fx = float(g.get("data-pptx-x", "0"))
                fy = float(g.get("data-pptx-y", "0"))
                fw = float(g.get("data-pptx-width", "0"))
                fh = float(g.get("data-pptx-height", "0"))
            except ValueError:
                continue
            fid = g.get("id", "formula")
            formulas.append((fx, fy, fw, fh, fid))

        for i in range(len(formulas)):
            ax, ay, aw, ah, aid = formulas[i]
            for j in range(i + 1, len(formulas)):
                bx, by, bw, bh, bid = formulas[j]
                if ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by:
                    overlap_issues.append((fname, f"formula {aid} overlaps formula {bid}"))
            for cx, cy, r in circles:
                if ax < cx + r and ax + aw > cx - r and ay < cy + r and ay + ah > cy - r:
                    overlap_issues.append((fname, f"formula {aid} overlaps circle({cx:.0f},{cy:.0f},r={r:.0f})"))
            for rx, ry, rw, rh in rects:
                ix = min(ax + aw, rx + rw) - max(ax, rx)
                iy = min(ay + ah, ry + rh) - max(ay, ry)
                if ix <= 2.0 or iy <= 2.0:
                    continue
                rect_contains = rx - 2.0 <= ax and ry - 2.0 <= ay and ax + aw <= rx + rw + 2.0 and ay + ah <= ry + rh + 2.0
                if not rect_contains:
                    overlap_issues.append(
                        (fname, f"formula {aid}({ax:.0f},{ay:.0f},{aw:.0f}x{ah:.0f}) partially overlaps/overflows rect({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f})")
                    )

        # 15c. Partial rect vs rect overlap (>4px overlap, neither contains the other)
        for i in range(len(rects)):
            ax, ay, aw, ah = rects[i]
            if aw < 30.0 or ah < 24.0:
                continue
            for j in range(i + 1, len(rects)):
                bx, by, bw, bh = rects[j]
                if bw < 30.0 or bh < 24.0:
                    continue
                # Skip stacked code-box / table header strips sharing exact x and w
                if abs(ax - bx) < 1.0 and abs(aw - bw) < 1.0:
                    continue
                ix = min(ax + aw, bx + bw) - max(ax, bx)
                iy = min(ay + ah, by + bh) - max(ay, by)
                if ix <= 4.0 or iy <= 4.0:
                    continue
                a_in_b = bx - 2.0 <= ax and by - 2.0 <= ay and ax + aw <= bx + bw + 2.0 and ay + ah <= by + bh + 2.0
                b_in_a = ax - 2.0 <= bx and ay - 2.0 <= by and bx + bw <= ax + aw + 2.0 and by + bh <= ay + ah + 2.0
                if not a_in_b and not b_in_a:
                    overlap_issues.append(
                        (fname, f"rect({ax:.0f},{ay:.0f},{aw:.0f}x{ah:.0f}) partially overlaps rect({bx:.0f},{by:.0f},{bw:.0f}x{bh:.0f})")
                    )

        # Helper: collect all formula <g> sub-elements so we skip text inside formulas
        formula_text_ids = set()
        for fg in root.findall(f".//{{{SVG_NS}}}g"):
            if fg.get("data-pptx-replace-with") == "formula":
                for sub_t in fg.findall(f".//{{{SVG_NS}}}text"):
                    formula_text_ids.add(id(sub_t))

        def _est_w_local(txt: str, fsz: float) -> float:
            ws = 0.0
            for ch in txt:
                if CJK_RE.match(ch):
                    ws += fsz * 1.03
                elif ch == " ":
                    ws += fsz * 0.34
                else:
                    ws += fsz * 0.59
            return ws

        def _text_bbox(tx_el):
            """Return (tx1, ty1, tx2, ty2, anchor_x, first_y, n_lines, full_txt) for <text>."""
            try:
                base_x = float(tx_el.get("x", "0"))
                base_y = float(tx_el.get("y", "0"))
                base_fsz = float(tx_el.get("font-size", "16"))
            except ValueError:
                return None
            anchor = tx_el.get("text-anchor", "start")
            tspans = tx_el.findall(f"{{{SVG_NS}}}tspan")
            lines_info = []
            if tspans:
                # Group tspans by row y
                cur_y = base_y
                row_map = {}
                row_order = []
                for ts in tspans:
                    ry_attr = ts.get("y")
                    dy_attr = ts.get("dy")
                    if ry_attr is not None:
                        try:
                            cur_y = float(ry_attr)
                        except ValueError:
                            pass
                    elif dy_attr is not None:
                        try:
                            cur_y += float(dy_attr.replace("px", "").replace("em", "")) * (base_fsz if "em" in dy_attr else 1.0)
                        except ValueError:
                            pass
                    tfsz = base_fsz
                    if ts.get("font-size"):
                        try:
                            tfsz = float(ts.get("font-size"))
                        except ValueError:
                            pass
                    txt = "".join(ts.itertext())
                    rk = round(cur_y, 1)
                    if rk not in row_map:
                        row_map[rk] = {"y": cur_y, "w": 0.0, "max_fsz": tfsz, "txt": ""}
                        row_order.append(rk)
                    row_map[rk]["w"] += _est_w_local(txt, tfsz)
                    row_map[rk]["max_fsz"] = max(row_map[rk]["max_fsz"], tfsz)
                    row_map[rk]["txt"] += txt
                for rk in row_order:
                    ri = row_map[rk]
                    lines_info.append((ri["y"], ri["w"], ri["max_fsz"], ri["txt"]))
            else:
                txt = "".join(tx_el.itertext())
                if not txt.strip():
                    return None
                lines_info.append((base_y, _est_w_local(txt, base_fsz), base_fsz, txt))
            if not lines_info:
                return None
            # Keep non-empty lines for height/bounds
            ne = [li for li in lines_info if li[3].strip()]
            if not ne:
                return None
            tx1 = 1e9
            tx2 = -1e9
            ty1 = 1e9
            ty2 = -1e9
            for ly, lw, lfsz, _ in ne:
                if anchor == "middle":
                    lx1, lx2 = base_x - lw / 2.0, base_x + lw / 2.0
                elif anchor == "end":
                    lx1, lx2 = base_x - lw, base_x
                else:
                    lx1, lx2 = base_x, base_x + lw
                tx1 = min(tx1, lx1)
                tx2 = max(tx2, lx2)
                ty1 = min(ty1, ly - 0.85 * lfsz)
                ty2 = max(ty2, ly + 0.25 * lfsz)
            full_txt = " ".join(li[3].strip() for li in ne)
            return (tx1, ty1, tx2, ty2, base_x, ne[0][0], len(ne), full_txt)

        # 15d. Text-vs-card containment & text-vs-sibling-rect overlap
        card_rects = [(rx, ry, rw, rh) for (rx, ry, rw, rh) in rects if rw >= 100.0 and rh >= 40.0]
        sib_rects = [(rx, ry, rw, rh) for (rx, ry, rw, rh) in rects if rw >= 40.0 and rh >= 24.0]
        for tx_el in root.findall(f".//{{{SVG_NS}}}text"):
            if id(tx_el) in formula_text_ids:
                continue
            tb = _text_bbox(tx_el)
            if tb is None:
                continue
            tx1, ty1, tx2, ty2, anchor_x, first_y, n_lines, full_txt = tb
            if not full_txt or first_y < 140.0 or first_y > 670.0:
                continue
            # Find smallest enclosing card rect containing (anchor_x, first_y)
            encl = None
            encl_area = 1e18
            for rx, ry, rw, rh in card_rects:
                if rx - 1.0 <= anchor_x <= rx + rw + 1.0 and ry - 1.0 <= first_y <= ry + rh + 1.0:
                    area = rw * rh
                    if area < encl_area:
                        encl_area = area
                        encl = (rx, ry, rw, rh)
            if encl is not None:
                ex, ey, ew, eh = encl
                if ty2 > ey + eh - 3.0:
                    overlap_issues.append(
                        (fname, f"text {full_txt[:24]!r} overflows bottom of card({ex:.0f},{ey:.0f},{ew:.0f}x{eh:.0f}): ty2={ty2:.1f} > {ey+eh-3.0:.1f}")
                    )
            # Check overlap against any non-enclosing sibling rect
            for rx, ry, rw, rh in sib_rects:
                if encl is not None and abs(rx - encl[0]) < 1.0 and abs(ry - encl[1]) < 1.0 and abs(rw - encl[2]) < 1.0 and abs(rh - encl[3]) < 1.0:
                    continue
                # Skip rects that fully enclose the text anchor & first line
                if rx - 1.0 <= anchor_x <= rx + rw + 1.0 and ry - 1.0 <= first_y <= ry + rh + 1.0:
                    continue
                # Skip code-box highlight bars
                ix = min(tx2, rx + rw) - max(tx1, rx)
                iy = min(ty2, ry + rh) - max(ty1, ry)
                if ix > 2.0 and iy > 2.0:
                    # Skip if text is just slightly overlapping horizontal code-box highlight bar
                    if rh <= 30.0 and rw >= 400.0:
                        continue
                    overlap_issues.append(
                        (fname, f"text {full_txt[:24]!r} overlaps sibling rect({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f}) by {ix:.1f}x{iy:.1f}px")
                    )

        # 15e. Pill/small-box vs graph edge line intersection
        def _seg_hits_rect(x1: float, y1: float, x2: float, y2: float, rx: float, ry: float, rw: float, rh: float, pad: float = 1.5) -> bool:
            xmin, ymin, xmax, ymax = rx - pad, ry - pad, rx + rw + pad, ry + rh + pad
            # Liang-Barsky clipping
            dx, dy = x2 - x1, y2 - y1
            t0, t1 = 0.0, 1.0
            for p, q in [(-dx, x1 - xmin), (dx, xmax - x1), (-dy, y1 - ymin), (dy, ymax - y1)]:
                if p == 0:
                    if q < 0:
                        return False
                else:
                    r = q / p
                    if p < 0:
                        if r > t1:
                            return False
                        t0 = max(t0, r)
                    else:
                        if r < t0:
                            return False
                        t1 = min(t1, r)
            return t0 <= t1

        edge_lines = []
        for ln in root.findall(f".//{{{SVG_NS}}}line"):
            try:
                x1, y1 = float(ln.get("x1")), float(ln.get("y1"))
                x2, y2 = float(ln.get("x2")), float(ln.get("y2"))
                sw = float(ln.get("stroke-width", "1"))
            except (TypeError, ValueError):
                continue
            if sw < 2.0:
                continue
            if math.hypot(x2 - x1, y2 - y1) < 20.0:
                continue
            if max(y1, y2) < 145.0 or min(y1, y2) > 650.0:
                continue
            if abs(y1 - y2) < 1.0 and abs(x2 - x1) > 350.0:
                continue
            edge_lines.append((x1, y1, x2, y2))

        small_pills = []
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            try:
                rx = float(el.get("x", "0"))
                ry = float(el.get("y", "0"))
                rw = float(el.get("width", "0"))
                rh = float(el.get("height", "0"))
                rc = float(el.get("rx", "0"))
            except ValueError:
                continue
            if 20.0 <= rh <= 56.0 and 36.0 <= rw <= 280.0 and rc >= 6.0:
                fill = (el.get("fill") or "").upper()
                if fill == "NONE":
                    continue
                small_pills.append((rx, ry, rw, rh))

        for x1, y1, x2, y2 in edge_lines:
            for rx, ry, rw, rh in small_pills:
                # Skip arrows whose endpoint clearly terminates at the pill border
                if (rx - 14 <= x1 <= rx + rw + 14 and ry - 14 <= y1 <= ry + rh + 14) or (
                    rx - 14 <= x2 <= rx + rw + 14 and ry - 14 <= y2 <= ry + rh + 14
                ):
                    continue
                if _seg_hits_rect(x1, y1, x2, y2, rx, ry, rw, rh, pad=1.5):
                    overlap_issues.append(
                        (fname, f"edge ({x1:.0f},{y1:.0f})->({x2:.0f},{y2:.0f}) crosses pill({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f})")
                    )

        # 15f. Minimum inner padding (>= 8px) from enclosing large card border
        code_box_bounds = set()
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            if (el.get("fill") or "").upper() == "#F3F8FF":
                try:
                    code_box_bounds.add((round(float(el.get("x", "0"))), round(float(el.get("y", "0"))), round(float(el.get("width", "0")))))
                except ValueError:
                    pass
        big_cards = [
            (rx, ry, rw, rh) for (rx, ry, rw, rh) in rects
            if rw >= 250.0 and rh >= 150.0 and (round(rx), round(ry), round(rw)) not in code_box_bounds
        ]
        for rx, ry, rw, rh in small_pills:
            for cx, cy, cw, ch in big_cards:
                if rx > cx and ry > cy and rx + rw < cx + cw and ry + rh < cy + ch:
                    pad_l = rx - cx
                    pad_r = (cx + cw) - (rx + rw)
                    pad_t = ry - cy
                    pad_b = (cy + ch) - (ry + rh)
                    min_p = min(pad_l, pad_r, pad_t, pad_b)
                    if min_p < 8.0:
                        overlap_issues.append(
                            (fname, f"pill({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f}) hugs enclosing card border (min_pad={min_p:.1f}px < 8px)")
                        )
                    break

    if overlap_issues:
        print(f"[FAIL] 15. Element overlap / containment issues ({len(overlap_issues)}):")
        for item in overlap_issues[:15]:
            print("  ", item)
        ok = False
    else:
        print(f"[PASS] 15. Zero element overlaps or formula-card overflows across {len(svg_files)} slides")

    # Check 16: Circle label discipline, shape inner padding, and LaTeX aesthetics
    import json as _json
    _LATEX_ASCII_OP_RE = re.compile(r"(?:<=|>=|!=|->|=>|\*)")
    _LATEX_BARE_FN_RE = re.compile(r"(?<![\\A-Za-z])(max|min|log|gcd|lcm|floor|ceil|sum|prod)(?![A-Za-z])")
    _STRIP_TEXT_RM_RE = re.compile(r"\\(?:mathrm|text)\{[^}]*\}")
    _MIXED_BADGE_RE = re.compile(r"(\d.*[(\u3400-\u9fff★]|[(\u3400-\u9fff★].*\d)")

    def _est_svg_txt_w(txt: str, fsz: float) -> float:
        w_sum = 0.0
        for ch in txt:
            if CJK_RE.match(ch):
                w_sum += fsz * 1.03
            elif ch == " ":
                w_sum += fsz * 0.34
            else:
                w_sum += fsz * 0.59
        return w_sum

    c16_issues = []
    for fname in svg_files:
        path = os.path.join(svg_dir, fname)
        raw = open(path, "r", encoding="utf-8").read()
        root = ET.fromstring(raw)

        # Collect circles (12 <= r <= 42) and pill rects (20 <= h <= 56, w >= 36, rx >= 6)
        circles = []
        for c in root.findall(f".//{{{SVG_NS}}}circle"):
            try:
                cx = float(c.get("cx", "0"))
                cy = float(c.get("cy", "0"))
                r = float(c.get("r", "0"))
                if 12.0 <= r <= 42.0:
                    circles.append((cx, cy, r))
            except ValueError:
                pass

        pill_rects = []
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            try:
                rx = float(el.get("x", "0"))
                ry = float(el.get("y", "0"))
                rw = float(el.get("width", "0"))
                rh = float(el.get("height", "0"))
                rc = float(el.get("rx", "0"))
            except ValueError:
                continue
            if 20.0 <= rh <= 80.0 and rw >= 36.0 and rc >= 6.0:
                pill_rects.append((rx, ry, rw, rh))

        # Inspect centered <text> elements (including multi-line <tspan> pills!)
        for tx_el in root.findall(f".//{{{SVG_NS}}}text"):
            if tx_el.get("text-anchor") != "middle":
                continue
            full_txt = "".join(tx_el.itertext()).strip()
            if not full_txt:
                continue
            try:
                tx = float(tx_el.get("x", "0"))
                ty = float(tx_el.get("y", "0"))
                fsz = float(tx_el.get("font-size", "16"))
            except ValueError:
                continue
            # Count distinct tspan rows (multi-line detection)
            tspans = tx_el.findall(f"{{{SVG_NS}}}tspan")
            row_ys = []
            if tspans:
                cur_y = ty
                for ts in tspans:
                    ry_a = ts.get("y")
                    dy_a = ts.get("dy")
                    if ry_a is not None:
                        try:
                            cur_y = float(ry_a)
                        except ValueError:
                            pass
                    elif dy_a is not None:
                        try:
                            cur_y += float(dy_a.replace("px", "").replace("em", "")) * (fsz if "em" in dy_a else 1.0)
                        except ValueError:
                            pass
                    if "".join(ts.itertext()).strip():
                        if not row_ys or all(abs(cur_y - py) > 2.0 for py in row_ys):
                            row_ys.append(cur_y)
            n_lines = max(1, len(row_ys))
            tcy = (sum(row_ys) / len(row_ys) - 0.35 * fsz) if row_ys else (ty - 0.35 * fsz)
            ty_top = (min(row_ys) - 0.85 * fsz) if row_ys else (ty - 0.85 * fsz)
            ty_bot = (max(row_ys) + 0.25 * fsz) if row_ys else (ty + 0.25 * fsz)
            th = ty_bot - ty_top
            tw = _est_svg_txt_w(full_txt, fsz) if n_lines == 1 else max(_est_svg_txt_w("".join(ts.itertext()), fsz) for ts in tspans)

            # 16a. Circle label discipline & clearance (single-line only)
            if n_lines == 1:
                matched_circle = None
                for cx, cy, r in circles:
                    if math.hypot(tx - cx, tcy - cy) <= r * 0.65:
                        matched_circle = (cx, cy, r)
                        break
                if matched_circle is not None:
                    cx, cy, r = matched_circle
                    n_cjk = len(CJK_RE.findall(full_txt))
                    if n_cjk > 1:
                        c16_issues.append((fname, f"circle({cx:.0f},{cy:.0f},r={r:.0f}) has {n_cjk} CJK chars {full_txt!r} (max 1 CJK char)"))
                    elif _MIXED_BADGE_RE.search(full_txt) and not re.fullmatch(r"[A-Za-z]\d+", full_txt):
                        c16_issues.append((fname, f"circle({cx:.0f},{cy:.0f},r={r:.0f}) mixes digits with CJK/symbols {full_txt!r} (use pure number)"))
                    if tw > 1.55 * r:
                        c16_issues.append((fname, f"circle({cx:.0f},{cy:.0f},r={r:.0f}) text {full_txt!r} too tight/wide (est={tw:.1f} > {1.55*r:.1f})"))
                    continue

            # 16b. Pill / rounded small box inner padding & multi-line wrap guard
            for rx, ry, rw, rh in pill_rects:
                if rx + 1.0 <= tx <= rx + rw - 1.0 and ry + 1.0 <= tcy <= ry + rh - 1.0:
                    if rh <= 38.0 and n_lines >= 2:
                        c16_issues.append((fname, f"pill({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f}) wraps into {n_lines} lines: {full_txt[:26]!r}"))
                    elif rh <= 56.0 and n_lines == 1 and tw > rw - 10.0:
                        c16_issues.append((fname, f"pill({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f}) text {full_txt!r} hugs edges (est={tw:.1f} > {rw-10:.1f})"))
                    if th > rh - 6.0:
                        c16_issues.append((fname, f"pill({rx:.0f},{ry:.0f},{rw:.0f}x{rh:.0f}) text height {th:.1f} > {rh-6:.1f}: {full_txt[:26]!r}"))
                    break

        # 16c. LaTeX aesthetics check inside formula metadata
        for g in root.findall(f".//{{{SVG_NS}}}g"):
            if g.get("data-pptx-replace-with") != "formula":
                continue
            meta_el = g.find(f"{{{SVG_NS}}}metadata")
            if meta_el is None or not meta_el.text:
                continue
            try:
                meta = _json.loads(meta_el.text.strip())
            except Exception:
                continue
            latex = meta.get("latex", "")
            stripped = _STRIP_TEXT_RM_RE.sub("", latex)
            m_op = _LATEX_ASCII_OP_RE.search(stripped)
            if m_op:
                c16_issues.append((fname, f"formula {g.get('id')} uses ASCII op {m_op.group(0)!r} in {latex[:48]!r}"))
            m_fn = _LATEX_BARE_FN_RE.search(stripped)
            if m_fn:
                c16_issues.append((fname, f"formula {g.get('id')} uses bare fn {m_fn.group(0)!r} (use \\{m_fn.group(0)}) in {latex[:48]!r}"))

    if c16_issues:
        print(f"[FAIL] 16. Circle/pill padding or LaTeX aesthetics issues ({len(c16_issues)}):")
        for item in c16_issues[:20]:
            print("  ", item)
        ok = False
    else:
        print(f"[PASS] 16. Circle labels, shape padding & LaTeX aesthetics clean across {len(svg_files)} slides")

    # Check 17: Code box highlight & slicing sanity
    _FUNC_SIG_RE = re.compile(r"^(?:void|int|ll|long\s+long|bool|double|string|auto)\s+[A-Za-z_]\w*\s*\([^;]*\)\s*$")
    c17_issues = []
    for fname in svg_files:
        path = os.path.join(svg_dir, fname)
        raw = open(path, "r", encoding="utf-8").read()
        root = ET.fromstring(raw)

        # Identify code boxes (rect with fill="#F3F8FF")
        code_boxes = []
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            if (el.get("fill") or "").upper() == "#F3F8FF":
                try:
                    code_boxes.append((
                        float(el.get("x", "0")),
                        float(el.get("y", "0")),
                        float(el.get("width", "0")),
                        float(el.get("height", "0")),
                    ))
                except ValueError:
                    pass
        if not code_boxes:
            continue

        # Collect highlight bars (#DCEBFF)
        hl_bars = []
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            if (el.get("fill") or "").upper() == "#DCEBFF":
                try:
                    hl_bars.append((
                        float(el.get("x", "0")),
                        float(el.get("y", "0")),
                        float(el.get("width", "0")),
                        float(el.get("height", "0")),
                    ))
                except ValueError:
                    pass

        for bx, by, bw, bh in code_boxes:
            # Collect code lines inside this box (skip header title at y < by + 38 and line numbers at x <= bx + 48)
            code_lines = []
            for tx_el in root.findall(f".//{{{SVG_NS}}}text"):
                try:
                    tx = float(tx_el.get("x", "0"))
                    ty = float(tx_el.get("y", "0"))
                    fsz = float(tx_el.get("font-size", "16"))
                except ValueError:
                    continue
                if tx_el.get("text-anchor") == "end":
                    continue
                if bx + 4.0 < tx < bx + bw and by + 38.0 <= ty <= by + bh:
                    txt = "".join(tx_el.itertext()).strip()
                    if tx <= bx + 46.0 and txt.isdigit():
                        continue
                    # Group by baseline y to combine code + trailing comment
                    code_lines.append((ty - 0.35 * fsz, txt))
            # Merge items sharing nearly the same y
            code_lines.sort(key=lambda item: item[0])
            merged = []
            for cy, txt in code_lines:
                if merged and abs(cy - merged[-1][0]) < 4.0:
                    merged[-1] = (merged[-1][0], (merged[-1][1] + " " + txt).strip())
                else:
                    merged.append((cy, txt))
            if not merged:
                continue

            # Check 17b: Anti-Code-Compression & Density Gate
            if len(merged) > 16:
                c17_issues.append((fname, f"code box has {len(merged)} lines (> 16); split across slides instead of cramming"))
            for _, ln_txt in merged:
                code_only = ln_txt.split("//")[0].strip()
                if not code_only:
                    continue
                no_agg = re.sub(r"(?:=|push_back\(|push\(|return\s+)\s*\{[^;{}]*\}", "", code_only)
                if ("{" in no_agg and "}" in no_agg and ";" in no_agg) or re.search(
                    r"\b(?:void|int|ll|bool|double|string)\s+[A-Za-z_]\w*\s*\([^)]*\)\s*\{", code_only
                ):
                    c17_issues.append((fname, f"compressed one-line func/block: {code_only!r}"))
                elif code_only.endswith("{") and len(code_only) > 1 and not code_only.startswith("struct") and "=" not in code_only:
                    c17_issues.append((fname, f"K&R trailing brace: {code_only!r}"))
                elif code_only.count(";") >= 2 and not re.match(r"^for\s*\(", code_only):
                    c17_issues.append((fname, f"multi-statement line: {code_only!r}"))
                elif re.match(r"^(?:if|else\s+if|while|for)\s*\(.*\)\s+[^\{\s].*;$", code_only) or re.match(
                    r"^else\s+[^\{\s].*;$", code_only
                ):
                    c17_issues.append((fname, f"inline control-flow body: {code_only!r}"))

            # Slicing sanity: first/last lines
            first_txt = merged[0][1]
            last_txt = merged[-1][1]
            if first_txt in ("}", "};"):
                c17_issues.append((fname, f"code box starts with dangling brace {first_txt!r}"))
            if last_txt == "{" or _FUNC_SIG_RE.match(last_txt):
                c17_issues.append((fname, f"code box ends with unclosed header/brace {last_txt!r}"))

            # Highlight sanity: never highlight empty, bare brace, or comment-only line
            for hx, hy, hw, hh in hl_bars:
                if not (bx - 2.0 <= hx and hx + hw <= bx + bw + 2.0 and by <= hy <= by + bh):
                    continue
                hcy = hy + hh / 2.0
                best = min(merged, key=lambda item: abs(item[0] - hcy))
                if abs(best[0] - hcy) > max(hh * 0.65, 16.0):
                    continue
                htxt = best[1].strip()
                if not htxt or htxt in ("{", "}", "};", "else") or htxt.startswith("//"):
                    c17_issues.append((fname, f"highlight bar lands on meaningless line {htxt!r} (y={hcy:.0f})"))

    if c17_issues:
        print(f"[FAIL] 17. Code box highlight/slicing issues ({len(c17_issues)}):")
        for item in c17_issues[:20]:
            print("  ", item)
        ok = False
    else:
        print(f"[PASS] 17. Code box highlights & function slicing clean across {len(svg_files)} slides")

    # Check 18: Card whitespace balance guard
    c18_issues = []
    for fname in svg_files:
        if fname.startswith("01_"):
            continue
        path = os.path.join(svg_dir, fname)
        raw = open(path, "r", encoding="utf-8").read()
        root = ET.fromstring(raw)

        # Collect content cards (rw >= 200, rh >= 170, excluding canvas bg, code boxes)
        cand_cards = []
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            try:
                rx = float(el.get("x", "0"))
                ry = float(el.get("y", "0"))
                rw = float(el.get("width", "0"))
                rh = float(el.get("height", "0"))
            except ValueError:
                continue
            if rw < 200.0 or rh < 170.0 or (rw >= 1200.0 and rh >= 650.0):
                continue
            fill = (el.get("fill") or "").upper()
            if fill in ("NONE", "#F3F8FF", "#E5F0FD"):
                continue
            fop = el.get("fill-opacity")
            if fop is not None:
                try:
                    if float(fop) < 0.7:
                        continue
                except ValueError:
                    pass
            cand_cards.append((rx, ry, rw, rh))

        # Collect circles, graph lines, formula boxes
        all_circles = []
        for c in root.findall(f".//{{{SVG_NS}}}circle"):
            try:
                cx, cy, r = float(c.get("cx", "0")), float(c.get("cy", "0")), float(c.get("r", "0"))
                if r >= 12.0:
                    all_circles.append((cx, cy, r))
            except ValueError:
                pass
        all_lines = []
        for ln in root.findall(f".//{{{SVG_NS}}}line"):
            try:
                x1, y1 = float(ln.get("x1")), float(ln.get("y1"))
                x2, y2 = float(ln.get("x2")), float(ln.get("y2"))
                if math.hypot(x2 - x1, y2 - y1) >= 24.0:
                    all_lines.append((x1, y1, x2, y2))
            except (TypeError, ValueError):
                pass
        all_formulas = []
        for fg in root.findall(f".//{{{SVG_NS}}}g"):
            if fg.get("data-pptx-replace-with") == "formula":
                try:
                    all_formulas.append((
                        float(fg.get("data-pptx-x", "0")),
                        float(fg.get("data-pptx-y", "0")),
                        float(fg.get("data-pptx-width", "0")),
                        float(fg.get("data-pptx-height", "0")),
                    ))
                except ValueError:
                    pass
        all_inner_rects = []
        for el in root.findall(f".//{{{SVG_NS}}}rect"):
            try:
                rx, ry = float(el.get("x", "0")), float(el.get("y", "0"))
                rw, rh = float(el.get("width", "0")), float(el.get("height", "0"))
            except ValueError:
                continue
            if rw >= 30.0 and rh >= 20.0:
                all_inner_rects.append((rx, ry, rw, rh))

        for cx, cy, cw, ch in cand_cards:
            # Skip cards containing graph nodes (>1 circle), formulas, or multiple lines (tables/graphs)
            n_circ = sum(1 for ox, oy, _ in all_circles if cx <= ox <= cx + cw and cy <= oy <= cy + ch)
            n_line = sum(1 for x1, y1, x2, y2 in all_lines if cx <= x1 <= cx + cw and cy <= y1 <= cy + ch and cx <= x2 <= cx + cw and cy <= y2 <= cy + ch)
            n_form = sum(1 for fx, fy, fw, fh in all_formulas if cx - 2 <= fx and fx + fw <= cx + cw + 2 and cy - 2 <= fy and fy + fh <= cy + ch + 2)
            if n_circ > 1 or n_line >= 2 or n_form >= 1:
                continue
            # Find max bottom edge of all text and inner rects inside this card
            max_y = cy
            n_items = 0
            for tx_el in root.findall(f".//{{{SVG_NS}}}text"):
                try:
                    tx = float(tx_el.get("x", "0"))
                    ty = float(tx_el.get("y", "0"))
                    fsz = float(tx_el.get("font-size", "16"))
                except ValueError:
                    continue
                if not (cx <= tx <= cx + cw and cy <= ty <= cy + ch):
                    continue
                tspans = tx_el.findall(f"{{{SVG_NS}}}tspan")
                cur_y = ty
                bot = ty + 0.25 * fsz
                if tspans:
                    for ts in tspans:
                        ry_a = ts.get("y")
                        dy_a = ts.get("dy")
                        if ry_a is not None:
                            try:
                                cur_y = float(ry_a)
                            except ValueError:
                                pass
                        elif dy_a is not None:
                            try:
                                cur_y += float(dy_a.replace("px", "").replace("em", "")) * (fsz if "em" in dy_a else 1.0)
                            except ValueError:
                                pass
                        if "".join(ts.itertext()).strip():
                            bot = max(bot, cur_y + 0.25 * fsz)
                max_y = max(max_y, bot)
                n_items += 1
            for rx, ry, rw, rh in all_inner_rects:
                if rx > cx + 2.0 and ry > cy + 2.0 and rx + rw < cx + cw - 2.0 and ry + rh < cy + ch - 2.0:
                    max_y = max(max_y, ry + rh)
                    n_items += 1
            if n_items == 0:
                continue
            dead_bot = (cy + ch) - max_y
            limit = max(92.0, ch * 0.46)
            if dead_bot > limit:
                c18_issues.append(
                    (fname, f"card({cx:.0f},{cy:.0f},{cw:.0f}x{ch:.0f}) has {dead_bot:.0f}px empty bottom ({dead_bot/ch*100:.0f}% > limit {limit:.0f}px)")
                )

    if c18_issues:
        print(f"[FAIL] 18. Card whitespace balance issues ({len(c18_issues)}):")
        for item in c18_issues[:20]:
            print("  ", item)
        ok = False
    else:
        print(f"[PASS] 18. Card whitespace balance clean across {len(svg_files)} slides")
    return ok


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/ppt_kit/verify.py <path.pptx> [--svg-dir <dir>]")
        sys.exit(2)
    pptx_ok = verify_pptx(sys.argv[1])
    svg_ok = True
    if "--svg-dir" in sys.argv:
        idx = sys.argv.index("--svg-dir")
        if idx + 1 < len(sys.argv):
            svg_ok = verify_svg_dir(sys.argv[idx + 1])
    sys.exit(0 if (pptx_ok and svg_ok) else 1)
