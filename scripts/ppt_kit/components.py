"""原生可编辑 python-pptx 组件库（CinnamoFan 天空浅蓝白 + macOS 字体零回落）."""

import re
from typing import Iterable, List, Optional, Sequence, Tuple

from pptx import Presentation
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn

from . import theme as T

# CJK 与全角字符检测（绝不能放进 Menlo run）
_CJK_RE = re.compile(r"([\u3000-\u303f\u3400-\u9fff\uff00-\uffef\u2014\u2018-\u201d\u2026\u00b7\u2190-\u2193\u2196-\u2199\u2260-\u2265\u00d7\u00f7\u221a\u2264\u2265]+)")
# 简单 C++ 词法高亮
_CPP_KW = {
    "if", "else", "for", "while", "do", "switch", "case", "break", "continue",
    "return", "using", "namespace", "struct", "class", "const", "typedef",
    "sizeof", "true", "false", "and", "or", "not", "inline", "static",
}
_CPP_TYPE = {
    "int", "long", "double", "float", "char", "bool", "void", "string", "ll",
    "unsigned", "ull",
    "vector", "stack", "queue", "deque", "set", "map", "pair", "priority_queue",
    "unordered_map", "unordered_set", "multiset", "greater",
    "size_t", "auto",
}
_CPP_TOK_RE = re.compile(
    r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|\b[A-Za-z_]\w*\b|\b\d+(?:\.\d+)?[lLuUfF]*\b)'
)


# 原生上标/下标解析：
# - 上标：10^{10} / 10^8 / 10^i / a^b / n^2 / (a^{b/2})^2（避免误伤 C++ 异或 `a ^ b`）
# - 下标：显式花括号 t_{A} / T_{i} / g_{1} / (1101)_{2} / log_{2}（绝不误伤 lower_bound 等 C++ 标识符）
_SCRIPT_RE = re.compile(
    r"(?<=[A-Za-z0-9)\]])(?:(\^)(?:\{([^}]+)\}|([0-9A-Za-z])(?![A-Za-z0-9_]))|(_)\{([^}]+)\})"
)


def _set_run_font(
    run,
    family: str,
    size_px: float,
    color: str,
    bold: bool = False,
    italic: bool = False,
    superscript: bool = False,
    script: Optional[str] = None,
):
    run.font.name = family
    run.font.size = T.pt(size_px)
    run.font.color.rgb = T.rgb(color)
    run.font.bold = bold
    run.font.italic = italic
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is not None:
            rPr.remove(el)
        new_el = parse_xml(f'<{tag} {nsdecls("a")} typeface="{family}"/>')
        rPr.append(new_el)
    if script == "sup" or superscript:
        rPr.set("baseline", "30000")
    elif script == "sub":
        rPr.set("baseline", "-25000")
    # 设置 noProof 避免 PowerPoint 下方波浪线干扰
    rPr.set("dirty", "0")


def _emit_text_with_sup(
    p,
    text: str,
    size_px: float,
    color: str,
    bold: bool,
    italic: bool,
    latin_family: str,
    force_code: bool = False,
):
    """按原生上下标和 CJK/ASCII 双字体规则写入 run（Menlo 绝不混中文）."""
    pos = 0
    for m in _SCRIPT_RE.finditer(text):
        if m.start() > pos:
            normal = text[pos:m.start()]
            for seg in _CJK_RE.split(normal):
                if not seg:
                    continue
                r = p.add_run()
                r.text = seg
                fam = T.F_CN if _CJK_RE.fullmatch(seg) else (T.F_CODE if force_code else latin_family)
                _set_run_font(r, fam, size_px, color, bold=bold, italic=italic)
        if m.group(1) == "^":
            scr_txt = m.group(2) if m.group(2) is not None else m.group(3)
            scr_kind = "sup"
        else:
            scr_txt = m.group(5)
            scr_kind = "sub"
        for seg in _CJK_RE.split(scr_txt):
            if not seg:
                continue
            r = p.add_run()
            r.text = seg
            fam = T.F_CN if _CJK_RE.fullmatch(seg) else (T.F_CODE if force_code else latin_family)
            _set_run_font(r, fam, size_px, color, bold=bold, italic=italic, script=scr_kind)
        pos = m.end()
    if pos < len(text):
        tail = text[pos:]
        for seg in _CJK_RE.split(tail):
            if not seg:
                continue
            r = p.add_run()
            r.text = seg
            fam = T.F_CN if _CJK_RE.fullmatch(seg) else (T.F_CODE if force_code else latin_family)
            _set_run_font(r, fam, size_px, color, bold=bold, italic=italic)


def add_mixed_runs(
    p,
    text: str,
    size_px: float = 18,
    color: str = T.TEXT,
    bold: bool = False,
    italic: bool = False,
    latin_family: str = T.F_CN,
    code_color: Optional[str] = None,
):
    """支持 **粗体**、`inline code`、原生上标 `10^{10}`/`10^8`/`n^2`（Menlo 绝不混中文）."""
    if not text:
        return
    bold_parts = re.split(r"(\*\*[^*]+\*\*)", text)
    for bp in bold_parts:
        if not bp:
            continue
        is_b = bold
        chunk = bp
        if bp.startswith("**") and bp.endswith("**") and len(bp) > 4:
            is_b = True
            chunk = bp[2:-2]
        parts = re.split(r"(`[^`]+`)", chunk)
        for part in parts:
            if not part:
                continue
            if part.startswith("`") and part.endswith("`") and len(part) >= 2:
                inner = part[1:-1]
                c_col = code_color or T.PRIMARY_DARK
                _emit_text_with_sup(
                    p, inner, size_px - 0.5, c_col, is_b, italic, T.F_CODE, force_code=True
                )
            else:
                _emit_text_with_sup(
                    p, part, size_px, color, is_b, italic, latin_family, force_code=False
                )


def _strip_shadow(shape):
    shape.shadow.inherit = False
    sp = shape._element
    # 移除主题默认的 effectRef 阴影（否则 PowerPoint/LibreOffice 仍会画出黑影）
    style = sp.find(qn("p:style"))
    if style is not None:
        eff_ref = style.find(qn("a:effectRef"))
        if eff_ref is not None:
            eff_ref.set("idx", "0")
    spPr = sp.spPr
    for old in spPr.findall(qn("a:effectLst")):
        spPr.remove(old)
    spPr.append(parse_xml(f'<a:effectLst {nsdecls("a")}/>'))


def _set_round_radius(shape, radius_px: float, w_px: float, h_px: float):
    """把圆角矩形的圆角精准控制在 radius_px."""
    m = min(w_px, h_px)
    if m <= 0:
        return
    adj = max(0.0, min(0.5, radius_px / m))
    shape.adjustments[0] = adj


def _set_line_spacing(p, ratio: float):
    pPr = p._p.get_or_add_pPr()
    for old in pPr.findall(qn("a:lnSpc")):
        pPr.remove(old)
    pPr.append(
        parse_xml(
            f'<a:lnSpc {nsdecls("a")}><a:spcPct val="{int(round(ratio * 100000))}"/></a:lnSpc>'
        )
    )


def _set_space_after(p, px_val: float):
    pPr = p._p.get_or_add_pPr()
    for old in pPr.findall(qn("a:spcAft")):
        pPr.remove(old)
    pPr.append(
        parse_xml(
            f'<a:spcAft {nsdecls("a")}><a:spcPts val="{int(round(px_val * 0.75 * 100))}"/></a:spcAft>'
        )
    )


def _set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    for side, spec in (("lnT", top), ("lnB", bottom), ("lnL", left), ("lnR", right)):
        old = tcPr.find(qn(f"a:{side}"))
        if old is not None:
            tcPr.remove(old)
        if spec is None:
            tcPr.append(
                parse_xml(f'<a:{side} {nsdecls("a")} w="0"><a:noFill/></a:{side}>')
            )
        else:
            col, width_px = spec
            w_emu = int(round(width_px * T.EMU_PER_PX))
            h = col.lstrip("#")
            tcPr.append(
                parse_xml(
                    f'<a:{side} {nsdecls("a")} w="{w_emu}" cap="flat" cmpd="sng" algn="ctr">'
                    f'<a:solidFill><a:srgbClr val="{h}"/></a:solidFill>'
                    f'<a:prstDash val="solid"/></a:{side}>'
                )
            )


def new_deck() -> Presentation:
    prs = Presentation()
    prs.slide_width = T.SLIDE_W
    prs.slide_height = T.SLIDE_H
    return prs


def add_blank_slide(prs: Presentation):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    return slide


def add_bg(slide, color: str = T.BG):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = T.rgb(color)


def add_rect(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: Optional[str] = T.WHITE,
    border: Optional[str] = T.CARD_BORDER,
    border_w: float = 1.25,
    radius: float = 0,
):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if radius > 0 else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(st, T.px(x), T.px(y), T.px(w), T.px(h))
    if radius > 0:
        _set_round_radius(shp, radius, w, h)
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = T.rgb(fill)
    if border is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = T.rgb(border)
        shp.line.width = T.px(border_w)
    _strip_shadow(shp)
    return shp


def add_circle(
    slide,
    cx: float,
    cy: float,
    r: float,
    fill: str = T.PRIMARY,
    border: Optional[str] = None,
    border_w: float = 1.5,
):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, T.px(cx - r), T.px(cy - r), T.px(2 * r), T.px(2 * r)
    )
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = T.rgb(fill)
    if border is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = T.rgb(border)
        shp.line.width = T.px(border_w)
    _strip_shadow(shp)
    return shp


def _est_text_line_w(text: str, size_px: float) -> float:
    """估算单行文本渲染宽度（px），用于判断是否需要行距 1.0 以实现真正垂直居中."""
    clean = re.sub(r"\*\*|`", "", text)
    clean = _SCRIPT_RE.sub(lambda m: (m.group(2) or m.group(3) or m.group(5) or ""), clean)
    w = 0.0
    for ch in clean:
        if _CJK_RE.match(ch):
            w += size_px * 1.05
        elif ch == " ":
            w += size_px * 0.35
        else:
            w += size_px * 0.62
    return w


def _set_para_indent(p, mar_l_px: float, indent_px: float):
    """设置 OpenXML 悬挂缩进（marL 为折行左边界，indent 为首行相对偏移）."""
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(int(round(mar_l_px * T.EMU_PER_PX))))
    pPr.set("indent", str(int(round(indent_px * T.EMU_PER_PX))))


def add_text(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    size: float = 18,
    color: str = T.TEXT,
    bold: bool = False,
    italic: bool = False,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    line_spacing: float = 1.38,
    latin_family: str = T.F_CN,
    code_color: Optional[str] = None,
):
    tb = slide.shapes.add_textbox(T.px(x), T.px(y), T.px(w), T.px(h))
    tf = tb.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = T.px(0)
    tf.margin_right = T.px(0)
    tf.margin_top = T.px(0)
    tf.margin_bottom = T.px(0)
    eff_ls = line_spacing
    if (
        valign == MSO_ANCHOR.MIDDLE
        and "\n" not in text
        and _est_text_line_w(text, size) <= w * 0.96
    ):
        eff_ls = 1.0
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        _set_line_spacing(p, eff_ls)
        add_mixed_runs(
            p,
            line,
            size_px=size,
            color=color,
            bold=bold,
            italic=italic,
            latin_family=latin_family,
            code_color=code_color,
        )
    return tb


def add_bullets(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items: Sequence[str],
    size: float = 18,
    color: str = T.TEXT,
    bullet_color: str = T.PRIMARY,
    space_after: float = 10,
    line_spacing: float = 1.42,
    bullet_char: str = "• ",
):
    tb = slide.shapes.add_textbox(T.px(x), T.px(y), T.px(w), T.px(h))
    tf = tb.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = True
    tf.margin_left = T.px(0)
    tf.margin_right = T.px(0)
    tf.margin_top = T.px(0)
    tf.margin_bottom = T.px(0)
    b_txt = bullet_char.strip()
    if b_txt == "▸":
        b_txt = "•"
    mar_l_px = size * 0.95
    first_para = True
    for item in items:
        sublines = item.split("\n")
        for s_idx, sub in enumerate(sublines):
            p = tf.paragraphs[0] if first_para else tf.add_paragraph()
            first_para = False
            p.alignment = PP_ALIGN.LEFT
            _set_line_spacing(p, line_spacing)
            is_last_sub = (s_idx == len(sublines) - 1)
            _set_space_after(p, space_after if is_last_sub else max(2.0, space_after * 0.25))
            if s_idx == 0:
                _set_para_indent(p, mar_l_px, -mar_l_px)
                rb = p.add_run()
                rb.text = b_txt + " "
                _set_run_font(rb, T.F_CODE if b_txt == "•" else T.F_CN, size, bullet_color, bold=True)
            else:
                _set_para_indent(p, mar_l_px, 0)
            add_mixed_runs(p, sub, size_px=size, color=color, bold=False)
    return tb


def add_header(slide, kicker: str, title: str, kicker_size: float = 16, title_size: float = 34):
    """标准内容页页眉：左侧天蓝竖条 + 章节小标 + 大标题 + 细分隔线."""
    # 顶部细装饰条（天空蓝渐变替代：双段拼色简洁干净）
    add_rect(slide, 0, 0, CANVAS_W_VAL := 960, 5, fill=T.PRIMARY, border=None)
    add_rect(slide, CANVAS_W_VAL, 0, 320, 5, fill="#F497BE", border=None)
    # Kicker 竖条 + 文案（中心严格对齐 y=43）
    ky = 29 if kicker_size >= 17 else 31
    kh = 26 if kicker_size >= 17 else 24
    add_rect(slide, T.MARGIN_X, ky + (kh - 20) / 2, 5, 20, fill=T.PRIMARY, border=None, radius=2.5)
    add_text(
        slide, T.MARGIN_X + 14, ky, 680, kh, kicker,
        size=kicker_size, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    # 主标题（单行 lnSpc=1.0 真正垂直居中）
    ty = 59 if title_size >= 36 else 62
    th = 54 if title_size >= 36 else 52
    add_text(
        slide, T.MARGIN_X, ty, T.CONTENT_W, th, title,
        size=title_size, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    # 分隔线
    add_rect(slide, T.MARGIN_X, 124, T.CONTENT_W, 1.8, fill=T.LINE, border=None)


def add_footer(slide, page_no: int, total: int, label: str = "CinnamoFan · C++ 算法竞赛课程 · 第 01 讲", size: float = 15):
    add_rect(slide, T.MARGIN_X, 672, T.CONTENT_W, 1.0, fill=T.LINE, border=None)
    add_text(
        slide, T.MARGIN_X, 680, 760, 26, label,
        size=size, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        slide, T.CANVAS_W - T.MARGIN_X - 140, 680, 140, 26,
        f"{page_no:02d} / {total:02d}",
        size=size, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
    )


def add_card(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    title: Optional[str] = None,
    tone: str = "white",
    radius: float = 14,
    accent_top: Optional[str] = None,
    accent_left: Optional[str] = None,
    title_size: float = 20,
    border_w: float = 1.4,
):
    tn = T.TONES[tone]
    card = add_rect(
        slide, x, y, w, h,
        fill=tn["fill"], border=tn["border"], border_w=border_w, radius=radius,
    )
    if accent_top:
        add_rect(slide, x + 16, y, w - 32, 4, fill=accent_top, border=None, radius=2)
    if accent_left:
        add_rect(slide, x, y + 12, 5, h - 24, fill=accent_left, border=None, radius=2.5)
    if title:
        tx = x + (22 if not accent_left else 24)
        add_text(
            slide, tx, y + 16, w - 40, 32, title,
            size=title_size, color=tn["text"] if tone != "white" else T.TEXT,
            bold=True, valign=MSO_ANCHOR.MIDDLE,
        )
    return card


def add_chip(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    tone: str = "sky",
    size: float = 15,
    bold: bool = True,
):
    tn = T.TONES[tone]
    shp = add_rect(
        slide, x, y, w, h,
        fill=tn["fill"], border=tn["border"], border_w=1.2, radius=h / 2,
    )
    tf = shp.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = T.px(6)
    tf.margin_right = T.px(6)
    tf.margin_top = T.px(1)
    tf.margin_bottom = T.px(1)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_mixed_runs(p, text, size_px=size, color=tn["text"], bold=bold)
    return shp


def add_callout(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    tone: str = "sky",
    size: float = 18,
    bold: bool = True,
    align=PP_ALIGN.CENTER,
):
    tn = T.TONES[tone]
    add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=12)
    add_rect(slide, x, y + 8, 5, h - 16, fill=tn["strong"], border=None, radius=2.5)
    add_text(
        slide, x + 22, y + 10, w - 40, h - 20, text,
        size=size, color=tn["text"], bold=bold, align=align, valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.0 if "\n" not in text else 1.34, code_color=tn["text"],
    )


def add_badge_num(slide, cx: float, cy: float, num: str, tone: str = "sky", r: float = 18, size: float = 17):
    tn = T.TONES[tone]
    shp = add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=1.8)
    tf = shp.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = False
    tf.margin_left = T.px(0)
    tf.margin_right = T.px(0)
    tf.margin_top = T.px(0)
    tf.margin_bottom = T.px(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    _set_line_spacing(p, 1.0)
    run = p.add_run()
    run.text = str(num)
    use_code = str(num).isascii() or str(num) == "−"
    _set_run_font(run, T.F_CODE if use_code else T.F_CN, size, tn["text"], bold=True)
    return shp


def add_badge_title_row(
    slide,
    x: float,
    y: float,
    w: float,
    num: str,
    title: str,
    tone: str = "sky",
    r: float = 17,
    num_size: float = 15,
    title_size: float = 20,
    title_color: str = T.TEXT,
) -> float:
    """圆形编号徽标 + 单行标题，严格共用同一垂直中心线 row_h/2."""
    row_h = max(2 * r, title_size * 1.35)
    add_badge_num(slide, x + r, y + row_h / 2, num, tone=tone, r=r, size=num_size)
    text_x = x + 2 * r + 14
    add_text(
        slide, text_x, y, max(10.0, w - 2 * r - 14), row_h, title,
        size=title_size, color=title_color, bold=True,
        valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    return row_h


def add_arrow(slide, x1: float, y1: float, x2: float, y2: float, color: str = T.PRIMARY, width_px: float = 2.4):
    conn = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, T.px(x1), T.px(y1), T.px(x2), T.px(y2)
    )
    conn.line.color.rgb = T.rgb(color)
    conn.line.width = T.px(width_px)
    ln = conn.line._get_or_add_ln()
    ln.append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="triangle" w="med" len="med"/>'))
    _strip_shadow(conn)
    return conn


def add_line(slide, x1: float, y1: float, x2: float, y2: float, color: str = T.LINE, width_px: float = 1.6, dash: bool = False):
    conn = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, T.px(x1), T.px(y1), T.px(x2), T.px(y2)
    )
    conn.line.color.rgb = T.rgb(color)
    conn.line.width = T.px(width_px)
    if dash:
        ln = conn.line._get_or_add_ln()
        ln.append(parse_xml(f'<a:prstDash {nsdecls("a")} val="dash"/>'))
    _strip_shadow(conn)
    return conn


def add_table(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    col_widths: Sequence[float],
    header_size: float = 16.5,
    cell_size: float = 16,
    aligns: Optional[Sequence] = None,
    row_tones: Optional[Sequence[Optional[str]]] = None,
    col_code: Optional[Sequence[bool]] = None,
):
    n_rows = len(rows) + 1
    n_cols = len(headers)
    gf = slide.shapes.add_table(n_rows, n_cols, T.px(x), T.px(y), T.px(w), T.px(h))
    tbl = gf.table
    # 关闭 PowerPoint 默认样式阴影/条纹干扰
    tblPr = tbl._tbl.tblPr
    for attr in ("bandRow", "firstRow", "bandCol", "lastCol", "firstCol", "lastRow"):
        tblPr.set(attr, "0")
    for ci, cw in enumerate(col_widths):
        tbl.columns[ci].width = T.px(cw)
    # 表头高度略紧凑，数据行均分剩余高度
    hdr_h = min(48, max(38, h / n_rows))
    data_h = (h - hdr_h) / max(1, len(rows))
    tbl.rows[0].height = T.px(hdr_h)
    for ri in range(len(rows)):
        tbl.rows[ri + 1].height = T.px(data_h)

    def _style_cell(cell, text, is_hdr=False, fill_hex=T.WHITE, txt_hex=T.TEXT, al=PP_ALIGN.LEFT, is_code=False, col_w: float = 200):
        cell.fill.solid()
        cell.fill.fore_color.rgb = T.rgb(fill_hex)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = T.px(12)
        cell.margin_right = T.px(12)
        cell.margin_top = T.px(6)
        cell.margin_bottom = T.px(6)
        _set_cell_borders(
            cell,
            top=(T.CARD_BORDER, 1.0) if not is_hdr else (T.PRIMARY, 1.5),
            bottom=(T.PRIMARY, 1.6) if is_hdr else (T.LINE, 1.0),
            left=None,
            right=None,
        )
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = al
        sz = header_size if is_hdr else cell_size
        single_line = ("\n" not in text) and (_est_text_line_w(text, sz) <= max(20.0, col_w - 26))
        _set_line_spacing(p, 1.0 if single_line else 1.22)
        if is_code and not is_hdr:
            _emit_text_with_sup(p, text, cell_size - 0.5, txt_hex, False, False, T.F_CODE, force_code=True)
        else:
            add_mixed_runs(
                p, text,
                size_px=sz,
                color=txt_hex, bold=is_hdr,
            )

    for ci, htext in enumerate(headers):
        al = aligns[ci] if aligns else PP_ALIGN.LEFT
        _style_cell(tbl.cell(0, ci), htext, is_hdr=True, fill_hex=T.SKY_TINT, txt_hex=T.PRIMARY_DARK, al=al, col_w=col_widths[ci])
    for ri, row in enumerate(rows):
        rtone = row_tones[ri] if row_tones else None
        if rtone:
            fill_hex = T.TONES[rtone]["fill"]
            txt_default = T.TONES[rtone]["text"]
        else:
            fill_hex = T.WHITE if ri % 2 == 0 else "#F4F8FE"
            txt_default = T.TEXT
        for ci, val in enumerate(row):
            al = aligns[ci] if aligns else PP_ALIGN.LEFT
            ic = col_code[ci] if col_code else False
            _style_cell(tbl.cell(ri + 1, ci), val, is_hdr=False, fill_hex=fill_hex, txt_hex=txt_default, al=al, is_code=ic, col_w=col_widths[ci])
    return gf


def _append_cpp_code_runs(p, code_part: str, size_px: float):
    """写入纯 C++ 代码 token（Menlo；若字符串字面量含中文仍拆回 Hiragino）."""
    if code_part.lstrip().startswith("#"):
        for seg in _CJK_RE.split(code_part):
            if not seg:
                continue
            r = p.add_run()
            r.text = seg
            fam = T.F_CN if _CJK_RE.fullmatch(seg) else T.F_CODE
            _set_run_font(r, fam, size_px, T.CODE_PP, bold=False)
        return

    pos = 0
    for m in _CPP_TOK_RE.finditer(code_part):
        if m.start() > pos:
            gap = code_part[pos:m.start()]
            for seg in _CJK_RE.split(gap):
                if not seg:
                    continue
                r = p.add_run()
                r.text = seg
                fam = T.F_CN if _CJK_RE.fullmatch(seg) else T.F_CODE
                _set_run_font(r, fam, size_px, T.CODE_TEXT)
        tok = m.group(0)
        if tok[0] in ("'", '"'):
            col, is_b = T.CODE_STR, False
        elif tok[0].isdigit():
            col, is_b = T.CODE_NUM, False
        elif tok in _CPP_KW:
            col, is_b = T.CODE_KW, True
        elif tok in _CPP_TYPE:
            col, is_b = T.CODE_TYPE, False
        else:
            col, is_b = T.CODE_TEXT, False
        for seg in _CJK_RE.split(tok):
            if not seg:
                continue
            r = p.add_run()
            r.text = seg
            fam = T.F_CN if _CJK_RE.fullmatch(seg) else T.F_CODE
            _set_run_font(r, fam, size_px, col, bold=is_b)
        pos = m.end()
    if pos < len(code_part):
        tail = code_part[pos:]
        for seg in _CJK_RE.split(tail):
            if not seg:
                continue
            r = p.add_run()
            r.text = seg
            fam = T.F_CN if _CJK_RE.fullmatch(seg) else T.F_CODE
            _set_run_font(r, fam, size_px, T.CODE_TEXT)


def _append_cpp_comment_runs(p, cmt_part: str, size_px: float):
    """写入行尾注释 token（ASCII 用 Menlo，中文用 Hiragino，独立 textbox 避开 lineGap）."""
    for seg in _CJK_RE.split(cmt_part):
        if not seg:
            continue
        r = p.add_run()
        r.text = seg
        fam = T.F_CN if _CJK_RE.fullmatch(seg) else T.F_CODE
        _set_run_font(r, fam, size_px - 0.5, T.CODE_COMMENT, bold=False)


def _append_cpp_line_runs(p, code_line: str, size_px: float):
    """把一行 C++ 代码拆成 Menlo 代码 token + Hiragino 中文注释 token."""
    cmt_idx = code_line.find("//")
    if cmt_idx >= 0:
        code_part = code_line[:cmt_idx]
        cmt_part = code_line[cmt_idx:]
    else:
        code_part = code_line
        cmt_part = ""
    if code_part:
        _append_cpp_code_runs(p, code_part, size_px)
    if cmt_part:
        _append_cpp_comment_runs(p, cmt_part, size_px)


def add_code_box(
    slide,
    x: float,
    y: float,
    w: float,
    lines: Sequence[str],
    title: str = "solution.cpp",
    hl_lines: Optional[Iterable[int]] = None,
    size_px: float = 16.0,
    line_h_px: float = 24.0,
    head_h: float = 34.0,
    pad_y: float = 14.0,
    show_ln: bool = True,
    start_ln: int = 1,
    h: Optional[float] = None,
    title_size: float = 14.0,
):
    """浅色 macOS 风格代码块（行号 + 关键行高亮 + 零 CJK-in-Menlo）."""
    hl_set = set(hl_lines or [])
    calc_h = head_h + pad_y * 2 + len(lines) * line_h_px
    box_h = h if h is not None else calc_h

    # 外框
    add_rect(slide, x, y, w, box_h, fill=T.CODE_BG, border=T.CODE_BORDER, border_w=1.4, radius=12)
    # 标题栏
    add_rect(slide, x + 1, y + 1, w - 2, head_h, fill=T.CODE_HEADER, border=None, radius=11)
    # 补齐标题栏底部直角
    add_rect(slide, x + 1, y + head_h - 10, w - 2, 11, fill=T.CODE_HEADER, border=None)
    add_rect(slide, x + 1, y + head_h, w - 2, 1.2, fill=T.CODE_BORDER, border=None)
    # 柔和三色圆点
    for idx, dot_c in enumerate(T.CODE_DOTS):
        add_circle(slide, x + 22 + idx * 18, y + head_h / 2, 5.2, fill=dot_c, border=None)
    # 文件名标签
    add_text(
        slide, x + 84, y + 4, w - 104, head_h - 6, title,
        size=title_size, color=T.TEXT_SUB, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE,
    )

    ln_w = 38 if show_ln else 14
    code_x = x + (ln_w + 14 if show_ln else 18)
    code_w = w - (ln_w + 26 if show_ln else 30)
    # Menlo 小写字形视觉中线比行盒中线偏低约 0.065 * size_px（ascent=0.928, descent=0.236）
    hl_shift = round(size_px * 0.065, 2)
    cmt_top_pad = max(0.0, (line_h_px - 1.1641 * size_px) / 2.0 + 0.4)

    # 逐行绘制：禁 spAutoFit；行内注释拆到独立 textbox 避开 Hiragino 0.50em hhea.lineGap
    for i, line in enumerate(lines):
        row_y = y + head_h + pad_y + i * line_h_px
        if (i + 1) in hl_set:
            add_rect(
                slide, x + 6, row_y + hl_shift, w - 12, line_h_px,
                fill=T.CODE_HL, border=None, radius=5,
            )
            add_rect(
                slide, x + 6, row_y + hl_shift + 2, 3.5, max(2.0, line_h_px - 4),
                fill=T.PRIMARY, border=None, radius=1.5,
            )

        if show_ln:
            ln_tb = slide.shapes.add_textbox(T.px(x + 6), T.px(row_y), T.px(ln_w), T.px(line_h_px))
            ln_tf = ln_tb.text_frame
            ln_tf.auto_size = MSO_AUTO_SIZE.NONE
            # word_wrap=True 防止 PowerPoint/Keynote 下右对齐行号盒宽度塌缩左移
            ln_tf.word_wrap = True
            ln_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            ln_tf.margin_left = ln_tf.margin_right = ln_tf.margin_top = ln_tf.margin_bottom = T.px(0)
            p = ln_tf.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT
            _set_line_spacing(p, 1.0)
            r = p.add_run()
            r.text = str(start_ln + i)
            _set_run_font(r, T.F_CODE, max(13.5, size_px - 2.0), T.CODE_LN)

        cmt_idx = line.find("//")
        if cmt_idx >= 0:
            code_part = line[:cmt_idx].rstrip()
            cmt_part = line[cmt_idx:]
        else:
            code_part = line
            cmt_part = ""

        if code_part or not cmt_part:
            cd_tb = slide.shapes.add_textbox(T.px(code_x), T.px(row_y), T.px(code_w), T.px(line_h_px))
            cd_tf = cd_tb.text_frame
            cd_tf.auto_size = MSO_AUTO_SIZE.NONE
            cd_tf.word_wrap = False
            cd_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            cd_tf.margin_left = cd_tf.margin_right = cd_tf.margin_top = cd_tf.margin_bottom = T.px(0)
            p = cd_tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            _set_line_spacing(p, 1.0)
            if code_part:
                _append_cpp_code_runs(p, code_part, size_px)
            else:
                r = p.add_run()
                r.text = " "
                _set_run_font(r, T.F_CODE, size_px, T.CODE_TEXT)

        if cmt_part:
            cmt_x = code_x + cmt_idx * (size_px * 0.60205)
            cmt_w = max(40.0, code_x + code_w - cmt_x)
            cmt_tb = slide.shapes.add_textbox(T.px(cmt_x), T.px(row_y), T.px(cmt_w), T.px(line_h_px))
            cmt_tf = cmt_tb.text_frame
            cmt_tf.auto_size = MSO_AUTO_SIZE.NONE
            cmt_tf.word_wrap = False
            cmt_tf.vertical_anchor = MSO_ANCHOR.TOP
            cmt_tf.margin_left = cmt_tf.margin_right = cmt_tf.margin_bottom = T.px(0)
            cmt_tf.margin_top = T.px(cmt_top_pad)
            p = cmt_tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            _set_line_spacing(p, 1.0)
            _append_cpp_comment_runs(p, cmt_part, size_px)

    return box_h


def add_flow_node(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    sub: Optional[str] = None,
    tone: str = "sky",
    title_size: float = 19,
    sub_size: float = 14.5,
):
    tn = T.TONES[tone]
    add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=14)
    if sub:
        add_text(
            slide, x + 10, y + h * 0.14, w - 20, h * 0.42, title,
            size=title_size, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        )
        add_text(
            slide, x + 10, y + h * 0.52, w - 20, h * 0.36, sub,
            size=sub_size, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        )
    else:
        add_text(
            slide, x + 10, y + 6, w - 20, h - 12, title,
            size=title_size, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        )


def add_grid(
    slide,
    x: float,
    y: float,
    values: Sequence[Sequence[str]],
    cell_size: float = 54,
    gap: float = 5,
    highlights: Optional[dict] = None,
    row_labels: Optional[Sequence[str]] = None,
    col_labels: Optional[Sequence[str]] = None,
    font_size: float = 20,
    label_size: float = 14,
):
    """二维网格可视化组件（支持行列坐标标签与单格语义高亮）."""
    hl = highlights or {}
    rows = len(values)
    cols = len(values[0]) if rows else 0
    off_x = 46 if row_labels else 0
    off_y = 26 if col_labels else 0

    if col_labels:
        for c, cl in enumerate(col_labels):
            cx = x + off_x + c * (cell_size + gap)
            add_text(
                slide, cx, y, cell_size, 22, str(cl),
                size=label_size, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER,
                valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )
    if row_labels:
        for r, rl in enumerate(row_labels):
            ry = y + off_y + r * (cell_size + gap)
            add_text(
                slide, x, ry, 40, cell_size, str(rl),
                size=label_size, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT,
                valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )

    for r in range(rows):
        for c in range(cols):
            cx = x + off_x + c * (cell_size + gap)
            ry = y + off_y + r * (cell_size + gap)
            tone_key = hl.get((r, c), "white")
            tn = T.TONES[tone_key]
            shp = add_rect(
                slide, cx, ry, cell_size, cell_size,
                fill=tn["fill"],
                border=tn["strong"] if tone_key != "white" else T.CARD_BORDER,
                border_w=2.0 if tone_key != "white" else 1.3,
                radius=10,
            )
            tf = shp.text_frame
            tf.auto_size = MSO_AUTO_SIZE.NONE
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            val = str(values[r][c])
            add_mixed_runs(
                p, val, size_px=font_size,
                color=tn["text"] if tone_key != "white" else T.TEXT,
                bold=(tone_key != "white"),
                latin_family=T.F_CODE,
            )


def add_array_strip(
    slide,
    x: float,
    y: float,
    items: Sequence[str],
    cell_w: float = 68,
    cell_h: float = 48,
    gap: float = 8,
    indices: Optional[Sequence[str]] = None,
    tones: Optional[Sequence[str]] = None,
    size: float = 18,
    center_in: Optional[Tuple[float, float]] = None,
    index_size: float = 14,
):
    if center_in is not None and items:
        total_w = len(items) * cell_w + (len(items) - 1) * gap
        x = center_in[0] + (center_in[1] - total_w) / 2.0
    for i, val in enumerate(items):
        cx = x + i * (cell_w + gap)
        tkey = tones[i] if tones else "white"
        tn = T.TONES[tkey]
        if indices:
            idx_off = 26 if index_size >= 15 else 24
            idx_h = 22 if index_size >= 15 else 20
            add_text(
                slide, cx, y - idx_off, cell_w, idx_h, str(indices[i]),
                size=index_size, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER,
                valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )
        shp = add_rect(
            slide, cx, y, cell_w, cell_h,
            fill=tn["fill"],
            border=tn["strong"] if tkey != "white" else T.CARD_BORDER,
            border_w=1.8 if tkey != "white" else 1.3,
            radius=9,
        )
        tf = shp.text_frame
        tf.auto_size = MSO_AUTO_SIZE.NONE
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        add_mixed_runs(
            p, str(val), size_px=size,
            color=tn["text"] if tkey != "white" else T.TEXT,
            bold=(tkey != "white"), latin_family=T.F_CODE,
        )


def add_formula(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    latex: str,
    *,
    size: float = 21.0,
    color: str = T.TEXT,
    align: str = "center",
    preview_text: str = "",
) -> None:
    """Embed a native editable OMML equation box into a python-pptx slide."""
    import sys
    from xml.etree import ElementTree as ET

    pm_scripts = "/Users/wuwei/.gemini/config/plugins/ppt-master/skills/ppt-master/scripts"
    if pm_scripts not in sys.path:
        sys.path.insert(0, pm_scripts)

    from svg_to_pptx.native_objects.formula_compiler import compile_latex_to_omml
    from svg_to_pptx.native_objects.formula_run_properties import (
        merge_formula_control_properties,
        merge_formula_run_properties,
        serialize_styled_formula_omml,
    )

    DML_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
    M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
    A14_NS = "http://schemas.microsoft.com/office/drawing/2010/main"
    MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
    P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

    ET.register_namespace("a", DML_NS)
    ET.register_namespace("m", M_NS)

    omml_raw = compile_latex_to_omml(latex)
    root = ET.fromstring(omml_raw)

    # Fix PowerPoint subscript scaling: <m:nor/> inside <m:sub>/<m:sup>/<m:lim> -> <m:sty m:val="p"/>
    for ctag in ("sub", "sup", "lim"):
        for sub_el in root.iter(f"{{{M_NS}}}{ctag}"):
            for rPr in sub_el.iter(f"{{{M_NS}}}rPr"):
                nors = list(rPr.findall(f"{{{M_NS}}}nor"))
                if nors:
                    for n in nors:
                        rPr.remove(n)
                    if rPr.find(f"{{{M_NS}}}sty") is None:
                        sty = ET.Element(f"{{{M_NS}}}sty")
                        sty.set(f"{{{M_NS}}}val", "p")
                        rPr.insert(0, sty)

    hpt = int(round(size * 0.75 * 100))
    hex_col = color.lstrip("#").upper()
    rpr = ET.Element(f"{{{DML_NS}}}rPr", {"sz": str(hpt), "i": "0"})
    sf = ET.SubElement(rpr, f"{{{DML_NS}}}solidFill")
    ET.SubElement(sf, f"{{{DML_NS}}}srgbClr", {"val": hex_col})
    for ftag in ("latin", "ea", "cs"):
        ET.SubElement(rpr, f"{{{DML_NS}}}{ftag}", {"typeface": "Cambria Math"})

    for run in root.iter(f"{{{M_NS}}}r"):
        merge_formula_run_properties(run, rpr)
    merge_formula_control_properties(root, rpr)
    omml_xml = serialize_styled_formula_omml(root)

    algn = {"center": "ctr", "left": "l", "right": "r"}.get(align, "ctr")
    off_x, off_y = int(T.px(x)), int(T.px(y))
    ext_cx, ext_cy = int(T.px(w)), int(T.px(h))

    max_id = 1
    for cnv in slide.shapes._spTree.iter(f"{{{P_NS}}}cNvPr"):
        try:
            max_id = max(max_id, int(cnv.get("id", "1")))
        except ValueError:
            pass
    sid = max_id + 1
    fb = (preview_text or latex).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    mc_xml = (
        f'<mc:AlternateContent xmlns:mc="{MC_NS}" xmlns:p="{P_NS}" xmlns:a="{DML_NS}" xmlns:m="{M_NS}" xmlns:a14="{A14_NS}">'
        f'<mc:Choice Requires="a14">'
        f'<p:sp>'
        f'<p:nvSpPr><p:cNvPr id="{sid}" name="Formula {sid}"/><p:cNvSpPr txBox="1"><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{off_x}" y="{off_y}"/><a:ext cx="{ext_cx}" cy="{ext_cy}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>'
        f'<p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" wrap="none" anchor="ctr"><a:noAutofit/></a:bodyPr>'
        f'<a:lstStyle/><a:p><a:pPr algn="{algn}"/><a14:m>{omml_xml}</a14:m></a:p></p:txBody>'
        f'</p:sp>'
        f'</mc:Choice>'
        f'<mc:Fallback>'
        f'<p:sp>'
        f'<p:nvSpPr><p:cNvPr id="{sid}" name="FormulaFB {sid}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{off_x}" y="{off_y}"/><a:ext cx="{ext_cx}" cy="{ext_cy}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>'
        f'<p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" wrap="square" anchor="ctr"><a:noAutofit/></a:bodyPr>'
        f'<a:lstStyle/><a:p><a:pPr algn="{algn}"/>'
        f'<a:r><a:rPr sz="{hpt}" lang="zh-CN"><a:solidFill><a:srgbClr val="{hex_col}"/></a:solidFill>'
        f'<a:latin typeface="{T.F_CN}"/><a:ea typeface="{T.F_CN}"/><a:cs typeface="{T.F_CN}"/></a:rPr>'
        f'<a:t>{fb}</a:t></a:r></a:p></p:txBody>'
        f'</p:sp>'
        f'</mc:Fallback>'
        f'</mc:AlternateContent>'
    )
    slide.shapes._spTree.append(parse_xml(mc_xml))
