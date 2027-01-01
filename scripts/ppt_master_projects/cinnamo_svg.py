"""Shared CinnamoFan x PPT-Master SVG Slide Helper (v1).

Wraps `ppt-master`'s `svg_slide.py` to generate 100% native editable SVG slides
that strictly follow:
- CinnamoFan sky-blue-white theme & exact cover/header/footer coordinates (PPTX_DESIGN_SPEC.md)
- macOS Office zero-fallback dual-font whitelist: Hiragino Sans GB & Menlo
- Rich inline syntax (**bold**, `code`, x^{sup}, x_{sub}) with CJK split out of Menlo
- Native ppt-master capabilities: Office presets (g.preset), bindable connectors (g.connect),
  tabler-outline vector icons (g.icon), focal-cropped photo logo (g.photo), and speaker notes.
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path
from typing import Iterable, List, Optional, Sequence, Tuple

SKILL_DIR = Path("/Users/wuwei/.gemini/config/plugins/ppt-master/skills/ppt-master")
if str(SKILL_DIR / "scripts") not in sys.path:
    sys.path.insert(0, str(SKILL_DIR / "scripts"))

from svg_slide import Group, Rect, Slide  # noqa: E402

# Canvas & layout constants (exact match with PPTX_DESIGN_SPEC.md)
CANVAS_W = 1280
CANVAS_H = 720
MARGIN_X = 64
CONTENT_W = CANVAS_W - 2 * MARGIN_X  # 1152

F_CN = "Hiragino Sans GB"
F_CODE = "Menlo"

# Base palette
BG = "#F8FBFF"
WHITE = "#FFFFFF"
CARD_BORDER = "#D6E6F8"
LINE = "#DFECFB"
SKY_TINT = "#EBF4FF"
ZEBRA = "#F4F8FE"
PRIMARY = "#4A90E2"
PRIMARY_DARK = "#2563EB"
PRIMARY_LIGHT = "#74B4FA"
TOP_PINK = "#F497BE"
TEXT = "#1B3550"
TEXT_SUB = "#526A85"
TEXT_MUTED = "#8FA3B8"

TONES = {
    "sky":    {"fill": "#EBF4FF", "border": "#B9D7FA", "text": "#2563EB", "strong": "#4A90E2"},
    "pink":   {"fill": "#FDF0F6", "border": "#F5B7D2", "text": "#BE2E6B", "strong": "#E86CA0"},
    "mint":   {"fill": "#ECFDF5", "border": "#A7F3D0", "text": "#047857", "strong": "#10B981"},
    "amber":  {"fill": "#FFFBEB", "border": "#FDE68A", "text": "#B45309", "strong": "#F59E0B"},
    "violet": {"fill": "#F5F3FF", "border": "#DDD6FE", "text": "#6D28D9", "strong": "#8B5CF6"},
    "slate":  {"fill": "#F1F5F9", "border": "#CBD5E1", "text": "#475569", "strong": "#64748B"},
    "white":  {"fill": "#FFFFFF", "border": "#D6E6F8", "text": "#1B3550", "strong": "#4A90E2"},
}

CODE_BG = "#F3F8FF"
CODE_HEADER = "#E5F0FD"
CODE_BORDER = "#CCE0F7"
CODE_HL = "#DCEBFF"
CODE_LN = "#8FA3B8"
CODE_TEXT = "#1B3550"
CODE_KW = "#2563EB"
CODE_TYPE = "#7C3AED"
CODE_COMMENT = "#0F766E"
CODE_STR = "#B45309"
CODE_NUM = "#BE2E6B"
CODE_PP = "#0284C7"
CODE_DOTS = ["#F497BE", "#FCD34D", "#6EE7B7"]

# CJK & full-width detector (never allowed inside Menlo runs)
_CJK_RE = re.compile(
    r"([\u3000-\u303f\u3400-\u9fff\uff00-\uffef"
    r"\u2014\u2018-\u201d\u2026\u00b7"
    r"\u2190-\u2193\u2196-\u2199"
    r"\u2260-\u2265\u00d7\u00f7\u221a]+)"
)
_SCRIPT_RE = re.compile(
    r"(?<=[A-Za-z0-9)\]])(?:(\^)(?:\{([^}]+)\}|([0-9A-Za-z])(?![A-Za-z0-9_]))|(_)\{([^}]+)\})"
)
_CPP_KW = {
    "if", "else", "for", "while", "do", "switch", "case", "break", "continue",
    "return", "using", "namespace", "struct", "class", "const", "typedef",
    "sizeof", "true", "false", "and", "or", "not", "inline", "static", "default",
}
_CPP_TYPE = {
    "int", "long", "double", "float", "char", "bool", "void", "string", "ll",
    "unsigned", "ull", "vector", "stack", "queue", "deque", "set", "map", "pair",
    "priority_queue", "unordered_map", "unordered_set", "multiset", "greater",
    "size_t", "auto", "mt19937", "mt19937_64", "uniform_int_distribution",
}
_CPP_TOK_RE = re.compile(
    r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|\b[A-Za-z_]\w*\b|\b\d+(?:\.\d+)?[lLuUfF]*\b)'
)


def _split_cjk_spans(
    text: str,
    *,
    size: float,
    color: str,
    bold: bool = False,
    italic: bool = False,
    latin_font: str = F_CN,
    sup: bool = False,
    sub: bool = False,
) -> List[Tuple[str, dict]]:
    out: List[Tuple[str, dict]] = []
    if not text:
        return out
    for seg in _CJK_RE.split(text):
        if not seg:
            continue
        is_cjk = bool(_CJK_RE.fullmatch(seg))
        fam = F_CN if is_cjk else latin_font
        props: dict = {"font": fam, "color": color, "size": size}
        if bold:
            props["weight"] = "bold"
        if italic:
            props["italic"] = True
        if sup:
            props["sup"] = True
            props["size"] = size
        elif sub:
            props["sub"] = True
            props["size"] = size
        out.append((seg, props))
    return out


def _emit_script_spans(
    text: str,
    *,
    size: float,
    color: str,
    bold: bool,
    italic: bool,
    latin_font: str,
) -> List[Tuple[str, dict]]:
    out: List[Tuple[str, dict]] = []
    pos = 0
    for m in _SCRIPT_RE.finditer(text):
        if m.start() > pos:
            out.extend(
                _split_cjk_spans(
                    text[pos : m.start()],
                    size=size,
                    color=color,
                    bold=bold,
                    italic=italic,
                    latin_font=latin_font,
                )
            )
        if m.group(1) == "^":
            scr_txt = m.group(2) if m.group(2) is not None else m.group(3)
            out.extend(
                _split_cjk_spans(
                    scr_txt,
                    size=size,
                    color=color,
                    bold=bold,
                    italic=italic,
                    latin_font=latin_font,
                    sup=True,
                )
            )
        else:
            scr_txt = m.group(5)
            out.extend(
                _split_cjk_spans(
                    scr_txt,
                    size=size,
                    color=color,
                    bold=bold,
                    italic=italic,
                    latin_font=latin_font,
                    sub=True,
                )
            )
        pos = m.end()
    if pos < len(text):
        out.extend(
            _split_cjk_spans(
                text[pos:],
                size=size,
                color=color,
                bold=bold,
                italic=italic,
                latin_font=latin_font,
            )
        )
    return out


def parse_spans(
    text: str,
    *,
    size: float = 20,
    color: str = TEXT,
    bold: bool = False,
    italic: bool = False,
    latin_font: str = F_CN,
    code_color: Optional[str] = None,
) -> List[Tuple[str, dict]]:
    """Parse **bold**, `code`, x^{sup}, x_{sub} into CJK-safe svg_slide spans."""
    if not text:
        return []
    out: List[Tuple[str, dict]] = []
    bold_parts = re.split(r"(\*\*[^*]+\*\*)", text)
    for bp in bold_parts:
        if not bp:
            continue
        is_b = bold
        chunk = bp
        if bp.startswith("**") and bp.endswith("**") and len(bp) > 4:
            is_b = True
            chunk = bp[2:-2]
        code_parts = re.split(r"(`[^`]+`)", chunk)
        for cp in code_parts:
            if not cp:
                continue
            if cp.startswith("`") and cp.endswith("`") and len(cp) >= 2:
                inner = cp[1:-1]
                out.extend(
                    _emit_script_spans(
                        inner,
                        size=max(10.0, size - 0.5),
                        color=code_color or PRIMARY_DARK,
                        bold=is_b,
                        italic=italic,
                        latin_font=F_CODE,
                    )
                )
            else:
                out.extend(
                    _emit_script_spans(
                        cp,
                        size=size,
                        color=color,
                        bold=is_b,
                        italic=italic,
                        latin_font=latin_font,
                    )
                )
    return out


def _clean_plain(text: str) -> str:
    s = re.sub(r"\*\*|`", "", text)
    return _SCRIPT_RE.sub(lambda m: (m.group(2) or m.group(3) or m.group(5) or ""), s)


def est_line_width(text: str, size: float, is_code: bool = False) -> float:
    clean = _clean_plain(text)
    w = 0.0
    for ch in clean:
        if _CJK_RE.match(ch):
            w += size * 1.03
        elif ch == " ":
            w += size * (0.60 if is_code else 0.34)
        else:
            w += size * (0.60 if is_code else 0.56)
    return w


def _anchor_x(x: float, w: float, align: str) -> float:
    if align in ("center", "middle"):
        return x + w / 2.0
    if align in ("end", "right"):
        return x + w
    return x


def _svg_align(align: str) -> str:
    if align in ("center", "middle"):
        return "center"
    if align in ("end", "right"):
        return "end"
    return "start"


def new_slide(project_path: Path, role: str = "content", bg: str = BG) -> Slide:
    return Slide(
        CANVAS_W, CANVAS_H, project_path=project_path, role=role, lang="zh-CN", bg=bg, font=F_CN
    )


def add_top_bar(s: Slide, h: float = 5.0) -> None:
    with s.group("top-accent-bar", role="decoration", bounds=Rect(0, 0, CANVAS_W, h)) as g:
        g.rect(0, 0, 960, h, fill=PRIMARY, stroke="none")
        g.rect(960, 0, 320, h, fill=TOP_PINK, stroke="none")


def add_header(
    s: Slide,
    kicker: str,
    title: str,
    *,
    kicker_size: float = 18.0,
    title_size: float = 38.0,
) -> None:
    add_top_bar(s, h=5.0)
    ky, kh = (29.0, 26.0) if kicker_size >= 17.0 else (31.0, 24.0)
    ty, th = (59.0, 54.0) if title_size >= 36.0 else (62.0, 52.0)
    with s.group("slide-header", role="header", bounds=Rect(MARGIN_X, ky, CONTENT_W, 126 - ky)) as g:
        g.rect(MARGIN_X, ky + (kh - 20.0) / 2.0, 5.0, 20.0, rx=2.5, fill=PRIMARY, stroke="none")
        g.text(
            MARGIN_X + 14, ky, CONTENT_W - 14,
            spans=parse_spans(kicker, size=kicker_size, color=PRIMARY_DARK, bold=True),
            size=kicker_size, leading=1.0, valign="middle", box_h=kh, align="start",
        )
        g.text(
            MARGIN_X, ty, CONTENT_W,
            spans=parse_spans(title, size=title_size, color=TEXT, bold=True),
            size=title_size, leading=1.0, valign="middle", box_h=th, align="start",
        )
        g.rect(MARGIN_X, 124.0, CONTENT_W, 1.8, fill=LINE, stroke="none")


def add_footer(
    s: Slide,
    page_no: int,
    total: int,
    label: str,
    *,
    size: float = 15.0,
) -> None:
    with s.group("slide-footer", role="footer", bounds=Rect(MARGIN_X, 672, CONTENT_W, 34)) as g:
        g.rect(MARGIN_X, 672.0, CONTENT_W, 1.0, fill=LINE, stroke="none")
        g.text(
            MARGIN_X, 680.0, 760.0,
            spans=parse_spans(label, size=size, color=TEXT_MUTED),
            size=size, leading=1.0, valign="middle", box_h=26.0, align="start",
        )
        g.text(
            1216.0, 680.0, 140.0,
            spans=_split_cjk_spans(f"{page_no:02d} / {total:02d}", size=size, color=TEXT_MUTED, latin_font=F_CODE),
            size=size, leading=1.0, valign="middle", box_h=26.0, align="end",
        )


def add_cover_base(
    s: Slide,
    *,
    lec_chip: str,
    title_lines: Sequence[str],
    subtitle_en: str,
    intro: str,
    tags: Sequence[Tuple[str, str]],
    meta_text: str = "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
    title_size: float = 54.0,
    chip_w: float = 276.0,
) -> Group:
    """Render unified CinnamoFan cover left side + background circles + empty right preview card.

    Returns the preview card Group anchor coords as (736, 128, 480, 474).
    """
    with s.group("cover-bg-decor", role="decoration", bounds=Rect(0, 0, CANVAS_W, CANVAS_H)) as g:
        g.circle(1140, 110, 260, fill="#E8F2FF", stroke="none")
        g.circle(1080, 620, 220, fill="#FCEFF6", stroke="none")
        g.circle(60, 660, 160, fill="#EFF6FF", stroke="none")
    add_top_bar(s, h=6.0)

    with s.group("cover-left", bounds=Rect(68, 84, 640, 586)) as g:
        g.photo(68, 84, 92, 92, "logo_circle.png", clip="circle")
        add_chip_in(g, 178, 111, chip_w, 38, lec_chip, tone="sky", size=17.0)
        cur_y = 212.0
        for i, line in enumerate(title_lines):
            g.text(
                72, cur_y, 628,
                spans=parse_spans(line, size=title_size, color=TEXT, bold=True),
                size=title_size, leading=1.08, valign="top", align="start",
            )
            cur_y += title_size * 1.24
        g.text(
            72, cur_y + 6, 628,
            spans=_split_cjk_spans(subtitle_en, size=20.0, color=PRIMARY_DARK, bold=False, latin_font=F_CODE),
            size=20.0, leading=1.0, valign="top", align="start",
        )
        bar_y = cur_y + 48
        g.rect(72, bar_y, 120, 6, rx=3, fill=PRIMARY, stroke="none")
        intro_y = bar_y + 26
        g.text(
            72, intro_y, 620,
            spans=parse_spans(intro, size=21.0, color=TEXT_SUB),
            size=21.0, leading=1.42, valign="top", align="start",
        )
        tag_x = 72.0
        tag_y = 548.0
        for label, tone in tags:
            tw = max(124.0, est_line_width(label, 16.5) + 38.0)
            add_chip_in(g, tag_x, tag_y, tw, 42, label, tone=tone, size=16.5)
            tag_x += tw + 14.0
        g.text(
            72, 640, 640,
            spans=parse_spans(meta_text, size=16.5, color=TEXT_MUTED),
            size=16.5, leading=1.0, valign="middle", box_h=30.0, align="start",
        )

    pv = s.group("cover-preview", bounds=Rect(736, 128, 480, 474))
    pv.__enter__()
    add_card_in(pv, 736, 128, 480, 474, tone="white", radius=22, accent_top=PRIMARY, border_w=1.6)
    return pv


def add_card_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    tone: str = "white",
    radius: float = 14.0,
    accent_top: Optional[str] = None,
    accent_left: Optional[str] = None,
    border_w: float = 1.4,
    id: Optional[str] = None,
) -> None:
    tn = TONES[tone]
    g.rect(x, y, w, h, rx=radius, fill=tn["fill"], stroke=tn["border"], stroke_width=border_w, id=id)
    if accent_top:
        g.rect(x + 16, y, w - 32, 4, rx=2, fill=accent_top, stroke="none")
    if accent_left:
        g.rect(x, y + 12, 5, h - 24, rx=2.5, fill=accent_left, stroke="none")


def add_chip_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    *,
    tone: str = "sky",
    size: float = 16.5,
    bold: bool = True,
) -> None:
    tn = TONES[tone]
    g.rect(x, y, w, h, rx=h / 2.0, fill=tn["fill"], stroke=tn["border"], stroke_width=1.2)
    g.text(
        _anchor_x(x + 6, max(10.0, w - 12), "center"), y, max(10.0, w - 12),
        spans=parse_spans(text, size=size, color=tn["text"], bold=bold, code_color=tn["text"]),
        size=size, leading=1.0, valign="middle", box_h=h, align="center",
    )


def add_callout_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    *,
    tone: str = "sky",
    size: float = 19.5,
    bold: bool = True,
    align: str = "center",
) -> None:
    tn = TONES[tone]
    g.rect(x, y, w, h, rx=12, fill=tn["fill"], stroke=tn["border"], stroke_width=1.3)
    g.rect(x, y + 8, 5, h - 16, rx=2.5, fill=tn["strong"], stroke="none")
    lines = text.split("\n")
    leading = 1.0 if len(lines) == 1 else 1.32
    g.text(
        _anchor_x(x + 22, w - 40, align), y + 6, w - 40,
        spans=parse_spans(text, size=size, color=tn["text"], bold=bold, code_color=tn["text"]),
        size=size, leading=leading, valign="middle", box_h=h - 12, align=_svg_align(align),
    )


def add_callout(
    s: Slide,
    gid: str,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    *,
    tone: str = "sky",
    size: float = 19.5,
    bold: bool = True,
    align: str = "center",
) -> None:
    with s.group(gid, bounds=Rect(x, y, w, h)) as g:
        add_callout_in(g, x, y, w, h, text, tone=tone, size=size, bold=bold, align=align)


def add_badge_title_row_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    num: str,
    title: str,
    *,
    tone: str = "sky",
    r: float = 18.0,
    num_size: float = 16.5,
    title_size: float = 23.0,
    title_color: str = TEXT,
) -> float:
    tn = TONES[tone]
    row_h = max(2.0 * r, title_size * 1.35)
    cy = y + row_h / 2.0
    g.circle(x + r, cy, r, fill=tn["fill"], stroke=tn["strong"], stroke_width=1.8)
    fam = F_CODE if str(num).isascii() else F_CN
    g.text(
        x + r, cy - r, 2.0 * r,
        spans=_split_cjk_spans(str(num), size=num_size, color=tn["text"], bold=True, latin_font=fam),
        size=num_size, leading=1.0, valign="middle", box_h=2.0 * r, align="center",
    )
    g.text(
        x + 2.0 * r + 14.0, y, max(10.0, w - 2.0 * r - 14.0),
        spans=parse_spans(title, size=title_size, color=title_color, bold=True),
        size=title_size, leading=1.0, valign="middle", box_h=row_h, align="start",
    )
    return row_h


def add_bullets_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    items: Sequence[str],
    *,
    size: float = 20.0,
    color: str = TEXT,
    bullet_color: str = PRIMARY,
    line_h: Optional[float] = None,
    space_after: float = 10.0,
    code_color: Optional[str] = None,
) -> float:
    """Draw crisp dot-aligned bullet rows using exact Menlo bullet + hanging text column."""
    lh = line_h if line_h is not None else round(size * 1.36, 1)
    bullet_w = round(size * 0.95, 1)
    cur_y = y
    for item in items:
        g.text(
            x, cur_y, bullet_w,
            spans=[("•", {"font": F_CODE, "size": size, "color": bullet_color, "weight": "bold"})],
            size=size, leading=1.0, valign="top", align="start",
        )
        bot = g.text(
            x + bullet_w, cur_y, max(20.0, w - bullet_w),
            spans=parse_spans(item, size=size, color=color, code_color=code_color),
            size=size, leading=lh / size, valign="top", align="start",
        )
        cur_y = max(cur_y + lh, bot) + space_after
    return cur_y - space_after


def add_rich_text_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    text: str,
    *,
    size: float = 20.0,
    color: str = TEXT,
    bold: bool = False,
    leading: float = 1.34,
    align: str = "start",
    valign: str = "top",
    box_h: Optional[float] = None,
    latin_font: str = F_CN,
    code_color: Optional[str] = None,
) -> float:
    return g.text(
        _anchor_x(x, w, align), y, w,
        spans=parse_spans(
            text, size=size, color=color, bold=bold, latin_font=latin_font, code_color=code_color
        ),
        size=size, leading=leading, align=_svg_align(align), valign=valign, box_h=box_h,
    )


def add_table_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    h: float,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    col_widths: Sequence[float],
    *,
    header_size: float = 19.0,
    cell_size: float = 18.0,
    aligns: Optional[Sequence[str]] = None,
    row_tones: Optional[Sequence[Optional[str]]] = None,
    col_code: Optional[set] = None,
    head_h: Optional[float] = None,
) -> None:
    """Minimal horizontal-rule editable vector table (100% Hiragino Sans GB + Menlo)."""
    n_cols = len(headers)
    n_rows = len(rows)
    total_cw = sum(col_widths)
    ws = [cw * (w / total_cw) for cw in col_widths]
    hh = head_h if head_h is not None else max(38.0, min(48.0, h / (n_rows + 1)))
    rh = (h - hh) / max(1, n_rows)
    als = aligns or ["center"] * n_cols
    col_code = col_code or set()

    # Header band + top/bottom rules
    g.rect(x, y, w, hh, fill=SKY_TINT, stroke="none")
    g.rect(x, y, w, 1.8, fill=PRIMARY, stroke="none")
    g.rect(x, y + hh - 1.6, w, 1.6, fill=PRIMARY, stroke="none")

    cx = x
    for ci, hd in enumerate(headers):
        al = als[ci]
        tx = cx + 10 if al == "start" else cx + 6
        tw = max(10.0, ws[ci] - (16 if al == "start" else 12))
        g.text(
            _anchor_x(tx, tw, al), y, tw,
            spans=parse_spans(hd, size=header_size, color=PRIMARY_DARK, bold=True, code_color=PRIMARY_DARK),
            size=header_size, leading=1.0, valign="middle", box_h=hh, align=_svg_align(al),
        )
        cx += ws[ci]

    ry = y + hh
    for ri, row in enumerate(rows):
        tone = row_tones[ri] if row_tones and ri < len(row_tones) else None
        fill = TONES[tone]["fill"] if tone else (ZEBRA if ri % 2 == 1 else WHITE)
        g.rect(x, ry, w, rh, fill=fill, stroke="none")
        g.rect(x, ry + rh - 1.0, w, 1.0, fill=LINE, stroke="none")
        cx = x
        for ci, val in enumerate(row):
            al = als[ci]
            is_c = ci in col_code
            tx = cx + 10 if al == "start" else cx + 6
            tw = max(10.0, ws[ci] - (16 if al == "start" else 12))
            lines = str(val).split("\n")
            lead = 1.0 if len(lines) == 1 else 1.24
            base_col = TONES[tone]["text"] if (tone and ci == 0) else (PRIMARY_DARK if is_c else TEXT)
            g.text(
                _anchor_x(tx, tw, al), ry + 2, tw,
                spans=parse_spans(
                    str(val),
                    size=cell_size,
                    color=base_col,
                    bold=(ci == 0 and tone is not None),
                    latin_font=F_CODE if is_c else F_CN,
                    code_color=PRIMARY_DARK if not tone else TONES[tone]["text"],
                ),
                size=cell_size, leading=lead, valign="middle", box_h=rh - 4, align=_svg_align(al),
            )
            cx += ws[ci]
        ry += rh


def _tokenize_cpp(line: str) -> Tuple[List[Tuple[str, str]], Optional[str]]:
    """Split a C++ line into (colored tokens, trailing comment or None)."""
    stripped = line.lstrip()
    if stripped.startswith("//"):
        return [], line
    if stripped.startswith("#"):
        return [(line, CODE_PP)], None
    in_str = None
    esc = False
    cmt_idx = -1
    for i, ch in enumerate(line):
        if esc:
            esc = False
            continue
        if in_str:
            if ch == "\\":
                esc = True
            elif ch == in_str:
                in_str = None
            continue
        if ch in ('"', "'"):
            in_str = ch
        elif ch == "/" and i + 1 < len(line) and line[i + 1] == "/":
            cmt_idx = i
            break
    code_part = line[:cmt_idx].rstrip() if cmt_idx != -1 else line
    cmt_part = line[cmt_idx:] if cmt_idx != -1 else None

    tokens: List[Tuple[str, str]] = []
    pos = 0
    for m in _CPP_TOK_RE.finditer(code_part):
        if m.start() > pos:
            tokens.append((code_part[pos : m.start()], CODE_TEXT))
        tok = m.group(0)
        if tok[0] in ('"', "'"):
            col = CODE_STR
        elif tok[0].isdigit():
            col = CODE_NUM
        elif tok in _CPP_KW:
            col = CODE_KW
        elif tok in _CPP_TYPE:
            col = CODE_TYPE
        else:
            col = CODE_TEXT
        tokens.append((tok, col))
        pos = m.end()
    if pos < len(code_part):
        tokens.append((code_part[pos:], CODE_TEXT))
    return tokens, cmt_part


def add_code_box_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    lines: Sequence[str],
    *,
    title: str = "solution.cpp",
    hl_lines: Optional[Iterable[int]] = None,
    size_px: float = 18.0,
    line_h_px: float = 27.5,
    head_h: float = 36.0,
    pad_y: float = 12.0,
    show_ln: bool = True,
    start_ln: int = 1,
    title_size: float = 15.5,
) -> float:
    """Light macOS-style C++ code panel with exact #DCEBFF highlight bar alignment."""
    hl_set = set(hl_lines or [])
    n_lines = len(lines)
    total_h = head_h + pad_y * 2 + n_lines * line_h_px

    # Outer frame & macOS header bar
    g.rect(x, y, w, total_h, rx=12, fill=CODE_BG, stroke=CODE_BORDER, stroke_width=1.4)
    g.rect(x, y, w, head_h, rx=12, fill=CODE_HEADER, stroke="none")
    g.rect(x, y + head_h - 12, w, 12, fill=CODE_HEADER, stroke="none")
    g.rect(x, y + head_h, w, 1.2, fill=CODE_BORDER, stroke="none")
    for idx, col in enumerate(CODE_DOTS):
        g.circle(x + 22 + idx * 18, y + head_h / 2.0, 5.2, fill=col, stroke="none")
    g.text(
        x + w - 16, y, w - 106,
        spans=_split_cjk_spans(title, size=title_size, color=TEXT_SUB, latin_font=F_CODE),
        size=title_size, leading=1.0, valign="middle", box_h=head_h, align="end",
    )

    ln_w = 38.0 if show_ln else 0.0
    code_x = x + (10.0 + ln_w + 10.0 if show_ln else 18.0)
    code_w = max(80.0, x + w - 14.0 - code_x)
    ln_size = max(13.5, size_px - 2.0)
    hl_shift = round(size_px * 0.065, 2)

    cur_y = y + head_h + pad_y
    for i, raw in enumerate(lines):
        ln_no = start_ln + i
        if ln_no in hl_set:
            g.rect(x + 6, cur_y + hl_shift, w - 12, line_h_px, rx=5, fill=CODE_HL, stroke="none")
            g.rect(x + 6, cur_y + hl_shift + 2, 3.5, max(2.0, line_h_px - 4), rx=1.5, fill=PRIMARY, stroke="none")
        if show_ln:
            g.text(
                x + 10 + ln_w, cur_y, ln_w,
                spans=[(str(ln_no), {"font": F_CODE, "size": ln_size, "color": CODE_LN})],
                size=ln_size, leading=1.0, valign="middle", box_h=line_h_px, align="end",
            )
        tokens, cmt = _tokenize_cpp(raw)
        if tokens:
            spans: List[Tuple[str, dict]] = []
            for tok, col in tokens:
                spans.extend(_split_cjk_spans(tok, size=size_px, color=col, bold=(col == CODE_KW), latin_font=F_CODE))
            g.text(
                code_x, cur_y, code_w,
                spans=spans,
                size=size_px, leading=1.0, valign="middle", box_h=line_h_px, align="start",
                preserve_space=True,
            )
        if cmt:
            cmt_idx = raw.find("//")
            lead_spaces = max(0, cmt_idx)
            cmt_x = code_x + lead_spaces * (size_px * 0.60205) if tokens else code_x + (len(raw) - len(raw.lstrip())) * (size_px * 0.60205)
            rem_w = max(40.0, x + w - 12.0 - cmt_x)
            g.text(
                cmt_x, cur_y, rem_w,
                spans=_split_cjk_spans(cmt, size=size_px - 0.5, color=CODE_COMMENT, latin_font=F_CODE),
                size=size_px - 0.5, leading=1.0, valign="middle", box_h=line_h_px, align="start",
                preserve_space=True,
            )
        cur_y += line_h_px
    return total_h


def add_code_box(
    s: Slide,
    gid: str,
    x: float,
    y: float,
    w: float,
    lines: Sequence[str],
    **kwargs,
) -> float:
    est_h = kwargs.get("head_h", 36.0) + kwargs.get("pad_y", 12.0) * 2 + len(lines) * kwargs.get("line_h_px", 27.5)
    with s.group(gid, bounds=Rect(x, y, w, est_h)) as g:
        return add_code_box_in(g, x, y, w, lines, **kwargs)


def add_array_strip_in(
    g: Group,
    x: float,
    y: float,
    vals: Sequence[str],
    *,
    cell_w: float = 68.0,
    cell_h: float = 48.0,
    gap: float = 8.0,
    tones: Optional[Sequence[str]] = None,
    indices: Optional[Sequence[str]] = None,
    index_size: float = 16.0,
    val_size: float = 18.0,
    center_in: Optional[Tuple[float, float]] = None,
) -> float:
    n = len(vals)
    total_w = n * cell_w + max(0, n - 1) * gap
    sx = center_in[0] + (center_in[1] - total_w) / 2.0 if center_in else x
    for i, v in enumerate(vals):
        cx = sx + i * (cell_w + gap)
        tn = TONES[tones[i] if tones and i < len(tones) else "white"]
        if indices is not None and i < len(indices):
            g.text(
                cx + cell_w / 2.0, y - 26, cell_w,
                spans=_split_cjk_spans(str(indices[i]), size=index_size, color=TEXT_MUTED, latin_font=F_CODE),
                size=index_size, leading=1.0, valign="middle", box_h=22, align="center",
            )
        g.rect(cx, y, cell_w, cell_h, rx=9, fill=tn["fill"], stroke=tn["strong"] if tones and tones[i] != "white" else tn["border"], stroke_width=1.6 if tones and tones[i] != "white" else 1.3)
        g.text(
            cx + cell_w / 2.0, y, cell_w - 4,
            spans=parse_spans(str(v), size=val_size, color=tn["text"], bold=bool(tones and tones[i] != "white"), latin_font=F_CODE),
            size=val_size, leading=1.0, valign="middle", box_h=cell_h, align="center",
        )
    return sx + total_w


def add_flow_node_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    *,
    subtitle: str = "",
    tone: str = "sky",
    id: Optional[str] = None,
    title_size: float = 19.0,
    sub_size: float = 16.0,
) -> None:
    tn = TONES[tone]
    g.rect(x, y, w, h, rx=14, fill=tn["fill"], stroke=tn["strong"], stroke_width=1.8, id=id)
    if subtitle:
        g.text(
            x + w / 2.0, y + h * 0.16, w - 16,
            spans=parse_spans(title, size=title_size, color=tn["text"], bold=True),
            size=title_size, leading=1.0, valign="middle", box_h=h * 0.38, align="center",
        )
        g.text(
            x + w / 2.0, y + h * 0.54, w - 16,
            spans=parse_spans(subtitle, size=sub_size, color=TEXT_SUB),
            size=sub_size, leading=1.0, valign="middle", box_h=h * 0.32, align="center",
        )
    else:
        g.text(
            x + w / 2.0, y, w - 16,
            spans=parse_spans(title, size=title_size, color=tn["text"], bold=True),
            size=title_size, leading=1.0, valign="middle", box_h=h, align="center",
        )


def add_graph_node_in(
    g: Group,
    cx: float,
    cy: float,
    r: float,
    label: str,
    *,
    tone: str = "sky",
    size: float = 19.0,
    id: Optional[str] = None,
) -> None:
    tn = TONES[tone]
    g.circle(cx, cy, r, fill=tn["fill"], stroke=tn["strong"], stroke_width=2.2, id=id)
    g.text(
        cx, cy - r, 2 * r,
        spans=parse_spans(label, size=size, color=tn["text"], bold=True, latin_font=F_CODE),
        size=size, leading=1.0, valign="middle", box_h=2 * r, align="center",
    )


def add_arrow_in(
    g: Group,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    color: str = PRIMARY,
    width: float = 2.4,
    dash: Optional[str] = None,
) -> None:
    g.line(x1, y1, x2, y2, stroke=color, stroke_width=width, dash=dash, marker_end="arrow", marker_size="med")


def add_pitfall_row_in(
    g: Group,
    x: float,
    y: float,
    w: float,
    h: float,
    num: str,
    title: str,
    cols: Sequence[Tuple[str, str, str]],
    *,
    badge_tone: str = "pink",
) -> None:
    """4-column structured pitfall/comparison card (e.g., 触发原因/错误写法/正确写法/自检口诀)."""
    add_card_in(g, x, y, w, h, tone="white", radius=14, accent_left=TONES[badge_tone]["strong"], border_w=1.4)
    add_badge_title_row_in(g, x + 18, y + 10, w - 36, num, title, tone=badge_tone, r=16, num_size=16, title_size=21.5)
    band_y = y + 52
    band_h = h - 64
    gap = 12.0
    n = len(cols)
    cw = (w - 36 - gap * (n - 1)) / n
    cx = x + 18
    for head, body, tone in cols:
        tn = TONES[tone]
        g.rect(cx, band_y, cw, band_h, rx=10, fill=tn["fill"], stroke=tn["border"], stroke_width=1.2)
        g.rect(cx + 6, band_y, cw - 12, 28, fill=tn["border"], stroke="none")
        g.text(
            cx + cw / 2.0, band_y, cw - 12,
            spans=parse_spans(head, size=16.0, color=tn["text"], bold=True),
            size=16.0, leading=1.0, valign="middle", box_h=28, align="center",
        )
        g.text(
            cx + cw / 2.0, band_y + 32, cw - 20,
            spans=parse_spans(body, size=16.5, color=TEXT, code_color=tn["text"]),
            size=16.5, leading=1.24, valign="middle", box_h=band_h - 36, align="center",
        )
        cx += cw + gap


# ---------------------------------------------------------------------------
# Native OMML Formula, Derivation Prototypes & Zero-Defect Vector Graphs
# (FORMULA_AND_DIAGRAM_SPEC.md)
# ---------------------------------------------------------------------------
def inline_formula_span(
    latex: str,
    preview: str,
    *,
    size: float = 18.0,
    color: str = TEXT,
    bold: bool = False,
) -> Tuple[str, dict]:
    """Return a Level-1 inline formula span tuple for g.text(..., spans=...)."""
    props: dict = {"formula": latex, "size": size, "color": color}
    if bold:
        props["weight"] = "bold"
    return (preview, props)


def add_formula(
    s: Slide,
    obj_id: str,
    latex: str,
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    size: float = 24.0,
    color: str = TEXT,
    align: str = "center",
    preview_text: Optional[str] = None,
) -> None:
    """Emit a Level-2 native editable OMML block formula on the slide root.

    Call AFTER exiting any enclosing card `with s.group(...)` so the formula
    paints cleanly on top of the card background in Z-order.
    """
    s.formula(
        obj_id,
        latex,
        x,
        y,
        w,
        h,
        size=size,
        color=color,
        align=align,
        preview_text=preview_text,
    )


def add_derivation_ladder(
    s: Slide,
    gid: str,
    x: float,
    y: float,
    w: float,
    h: float,
    latex_aligned: str,
    steps: Sequence[Tuple[str, str, str]],
    *,
    formula_size: float = 21.0,
    left_ratio: float = 0.61,
    gap: float = 18.0,
    card_tone: str = "white",
    accent_top: Optional[str] = PRIMARY,
    header_title: Optional[str] = None,
    preview_text: Optional[str] = None,
) -> None:
    """Prototype B: Left aligned derivation formula card + right numbered step pills."""
    lw = round((w - gap) * left_ratio, 1)
    rw = round(w - gap - lw, 1)
    rx = x + lw + gap
    pad_top = 46.0 if header_title else 18.0
    pad_bot = 18.0

    with s.group(gid, bounds=Rect(x, y, w, h)) as g:
        add_card_in(g, x, y, lw, h, tone=card_tone, radius=16, accent_top=accent_top)
        if header_title:
            add_rich_text_in(
                g, x + 22, y + 14, lw - 44, header_title,
                size=19.0, bold=True, color=PRIMARY_DARK, leading=1.0,
            )
        n_steps = max(1, len(steps))
        slot_h = (h - 0.0) / n_steps
        for idx, (num, label, tone) in enumerate(steps):
            cy = y + slot_h * (idx + 0.5)
            card_h = min(slot_h - 14.0, 96.0)
            cy_top = cy - card_h / 2.0
            tn = TONES[tone]
            add_card_in(g, rx, cy_top, rw, card_h, tone="white", radius=14, accent_left=tn["strong"])
            g.circle(rx + 28, cy, 15.0, fill=tn["fill"], stroke=tn["strong"], stroke_width=1.8)
            g.text(
                rx + 28, cy - 15.0, 30.0,
                spans=_split_cjk_spans(str(num), size=15.5, color=tn["text"], bold=True, latin_font=F_CODE),
                size=15.5, leading=1.0, valign="middle", box_h=30.0, align="center",
            )
            add_rich_text_in(
                g, rx + 52, cy_top + 6, rw - 66, label,
                size=17.0, color=TEXT, bold=False, leading=1.28, valign="middle", box_h=card_h - 12.0,
                code_color=tn["text"],
            )
            if idx < n_steps - 1:
                next_cy_top = y + slot_h * (idx + 1.5) - card_h / 2.0
                if next_cy_top - (cy_top + card_h) >= 16.0:
                    add_arrow_in(g, rx + rw / 2.0, cy_top + card_h + 2.0, rx + rw / 2.0, next_cy_top - 4.0, color=PRIMARY, width=2.0)

    add_formula(
        s,
        f"{gid}-formula",
        latex_aligned,
        x + 22,
        y + pad_top,
        lw - 44,
        h - pad_top - pad_bot,
        size=formula_size,
        color=TEXT,
        align="center",
        preview_text=preview_text,
    )


def _point_to_seg_dist(px: float, py: float, x1: float, y1: float, x2: float, y2: float) -> float:
    dx, dy = x2 - x1, y2 - y1
    len_sq = dx * dx + dy * dy
    if len_sq < 1e-9:
        return math.hypot(px - x1, py - y1)
    t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / len_sq))
    proj_x, proj_y = x1 + t * dx, y1 + t * dy
    return math.hypot(px - proj_x, py - proj_y)


def _quad_point(p0: Tuple[float, float], p1: Tuple[float, float], p2: Tuple[float, float], t: float) -> Tuple[float, float]:
    mt = 1.0 - t
    return (
        mt * mt * p0[0] + 2 * mt * t * p1[0] + t * t * p2[0],
        mt * mt * p0[1] + 2 * mt * t * p1[1] + t * t * p2[1],
    )


def add_self_loop_in(
    g: Group,
    cx: float,
    cy: float,
    r: float,
    *,
    angle_deg: float = -90.0,
    loop_r: float = 34.0,
    color: str = "#E86CA0",
    width: float = 2.6,
    dash: Optional[str] = None,
    label: Optional[str] = None,
    label_tone: str = "pink",
    label_w: float = 156.0,
    label_h: float = 34.0,
) -> None:
    """Draw a clean Bezier self-loop exiting/re-entering outside circle boundary."""
    theta = math.radians(angle_deg)
    spread = math.radians(34.0)
    a1 = theta - spread
    a2 = theta + spread
    sx = cx + math.cos(a1) * (r + 3.0)
    sy = cy + math.sin(a1) * (r + 3.0)
    ex = cx + math.cos(a2) * (r + 5.0 + width)
    ey = cy + math.sin(a2) * (r + 5.0 + width)
    reach = r + loop_r * 2.25
    c1x = cx + math.cos(a1 - 0.35) * reach
    c1y = cy + math.sin(a1 - 0.35) * reach
    c2x = cx + math.cos(a2 + 0.35) * reach
    c2y = cy + math.sin(a2 + 0.35) * reach
    d = f"M {sx:.1f} {sy:.1f} C {c1x:.1f} {c1y:.1f} {c2x:.1f} {c2y:.1f} {ex:.1f} {ey:.1f}"
    msize = "lg" if width >= 2.8 else "med"
    g.path(d, fill="none", stroke=color, stroke_width=width, dash=dash, marker_end="arrow", marker_size=msize)
    if label:
        lx = cx + math.cos(theta) * (r + loop_r * 1.95 + label_h * 0.52)
        ly = cy + math.sin(theta) * (r + loop_r * 1.95 + label_h * 0.52)
        add_chip_in(g, lx - label_w / 2.0, ly - label_h / 2.0, label_w, label_h, label, tone=label_tone, size=15.5)


def draw_graph_in(
    g: Group,
    nodes: dict,
    edges: Sequence[tuple],
    *,
    r: float = 22.0,
    size: float = 17.0,
    labels: Optional[dict] = None,
) -> None:
    """Zero-defect 3-layer graph renderer (edges -> nodes -> edge-weight pills).

    Supports:
    - Exact circle-edge trim: start_trim = r + 3.0, end_trim = r + 5.0 + sw
    - Bidirectional & parallel edge automatic quadratic Bezier separation
    - Non-endpoint node automatic bypass (dist < r + 10 -> arc detour)
    - Optional 7th tuple element `(u, v, col, sw, dash, is_arrow, label_text)` or `labels` dict
    """
    labels = labels or {}
    # Count unordered pairs to separate bidirectional / parallel edges
    pair_list: dict = {}
    for idx, e in enumerate(edges):
        u, v = e[0], e[1]
        key = tuple(sorted((u, v)))
        pair_list.setdefault(key, []).append(idx)

    pill_items: List[Tuple[float, float, str, str]] = []

    # Layer 1: edges
    for idx, e in enumerate(edges):
        u, v, col, sw, dsh, is_arrow = e[:6]
        lbl = e[6] if len(e) >= 7 else labels.get((u, v))
        x1, y1, _, _ = nodes[u]
        x2, y2, _, _ = nodes[v]
        dx, dy = x2 - x1, y2 - y1
        dist = max(1e-6, math.hypot(dx, dy))
        ux, uy = dx / dist, dy / dist
        nx, ny = -uy, ux  # left normal

        key = tuple(sorted((u, v)))
        siblings = pair_list[key]
        offset = 0.0
        if len(siblings) >= 2:
            pos = siblings.index(idx)
            # Each directed edge curves to its own left normal (-uy, ux),
            # so opposite edges (u->v and v->u) automatically bow to opposite sides!
            mag = min(38.0, max(24.0, dist * 0.16))
            if len(siblings) == 2:
                offset = mag if siblings.index(idx) == 0 or (u, v) != (edges[siblings[0]][0], edges[siblings[0]][1]) else -mag
            else:
                step = (pos - (len(siblings) - 1) / 2.0)
                offset = step * mag

        # Check third-party node piercing if currently straight
        if abs(offset) < 1e-3:
            for w_name, (wx, wy, _, _) in nodes.items():
                if w_name == u or w_name == v:
                    continue
                d_to_seg = _point_to_seg_dist(wx, wy, x1, y1, x2, y2)
                if d_to_seg < r + 10.0:
                    side = 1.0 if ((wx - x1) * nx + (wy - y1) * ny) <= 0 else -1.0
                    offset = side * (1.6 * r + 24.0)
                    break

        start_trim = r + 3.0
        end_trim = r + (5.0 + sw if is_arrow else 3.0)
        msize = "lg" if sw >= 2.8 else "med"

        if abs(offset) < 1e-3:
            sx = x1 + ux * start_trim
            sy = y1 + uy * start_trim
            ex = x2 - ux * end_trim
            ey = y2 - uy * end_trim
            if is_arrow:
                g.line(sx, sy, ex, ey, stroke=col, stroke_width=sw, dash=dsh, marker_end="arrow", marker_size=msize)
            else:
                g.line(sx, sy, ex, ey, stroke=col, stroke_width=sw, dash=dsh)
            if lbl:
                pill_items.append(((sx + ex) / 2.0, (sy + ey) / 2.0, lbl, col))
        else:
            mx = (x1 + x2) / 2.0 + nx * offset
            my = (y1 + y2) / 2.0 + ny * offset
            # Trim along start/end tangent directions toward control point
            d_s = max(1e-6, math.hypot(mx - x1, my - y1))
            d_e = max(1e-6, math.hypot(x2 - mx, y2 - my))
            sx = x1 + (mx - x1) / d_s * start_trim
            sy = y1 + (my - y1) / d_s * start_trim
            ex = x2 - (x2 - mx) / d_e * end_trim
            ey = y2 - (y2 - my) / d_e * end_trim
            d_path = f"M {sx:.1f} {sy:.1f} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}"
            g.path(
                d_path,
                fill="none",
                stroke=col,
                stroke_width=sw,
                dash=dsh,
                marker_end="arrow" if is_arrow else None,
                marker_size=msize,
            )
            if lbl:
                px, py = _quad_point((sx, sy), (mx, my), (ex, ey), 0.5)
                pill_items.append((px, py, lbl, col))

    # Layer 2: nodes
    for _, (cx, cy, lbl, tn) in nodes.items():
        add_graph_node_in(g, cx, cy, r, lbl, tone=tn, size=size)

    # Layer 3: edge-weight pills
    for px, py, lbl, col in pill_items:
        pw = max(36.0, est_line_width(lbl, 14.5) + 18.0)
        ph = 26.0
        g.rect(px - pw / 2.0, py - ph / 2.0, pw, ph, rx=7.0, fill=WHITE, stroke=CARD_BORDER, stroke_width=1.2)
        g.text(
            px, py - ph / 2.0, pw - 4.0,
            spans=parse_spans(lbl, size=14.5, color=col, bold=True),
            size=14.5, leading=1.0, valign="middle", box_h=ph, align="center",
        )


# ---------------------------------------------------------------------------
# macOS Office / LibreOffice Zero-Fallback Post-Export OpenXML Normalizer
# ---------------------------------------------------------------------------
def _est_run_px(txt: str, sz_px: float, is_code: bool, is_bold: bool, is_sup: bool) -> float:
    scale = 0.72 if is_sup else 1.0
    bscale = 1.06 if is_bold else 1.0
    w = 0.0
    for ch in txt:
        if _CJK_RE.match(ch):
            w += sz_px * 1.06 * scale * bscale
        elif ch == " ":
            w += sz_px * (0.62 if is_code else 0.36) * scale
        else:
            w += sz_px * (0.625 if is_code else 0.59) * scale * bscale
    return w


def normalize_macos_pptx(pptx_path: str | Path) -> None:
    """Post-process an exported ppt-master PPTX in place for 100% macOS Office parity.

    Without touching ppt-master plugin files, this deterministically:
    1. Remaps theme & run fonts strictly to {Hiragino Sans GB, Menlo} (zero CJK in Menlo).
    2. Replaces every <a:spAutoFit/> with <a:noAutofit/>.
    3. Widens single-line / unwrapped textboxes to macOS Menlo / Hiragino metrics so
       strings like chips, footers, table cells, and code lines never wrap unexpectedly.
    4. Aligns #DCEBFF code highlight bars with matched row textboxes (dy=1.1px, anchor=ctr).
    """
    import os
    import tempfile
    import zipfile
    from xml.etree import ElementTree as ET

    EMU = 9525.0
    MAX_CX = 12192000
    A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
    P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
    R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
    A14_NS = "http://schemas.microsoft.com/office/drawing/2010/main"
    MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
    ET.register_namespace("a", A_NS)
    ET.register_namespace("p", P_NS)
    ET.register_namespace("r", R_NS)
    ET.register_namespace("m", M_NS)
    ET.register_namespace("mc", MC_NS)
    ET.register_namespace("p14", "http://schemas.microsoft.com/office/powerpoint/2010/main")
    ET.register_namespace("a14", A14_NS)

    def q(ns: str, tag: str) -> str:
        return f"{{{ns}}}{tag}"

    def _has_omml(el: ET.Element) -> bool:
        return (
            el.find(f".//{q(A14_NS, 'm')}") is not None
            or el.find(f".//{q(M_NS, 'oMath')}") is not None
            or el.find(f".//{q(M_NS, 'oMathPara')}") is not None
        )

    def _fix_omml_subscripts(root_el: ET.Element) -> None:
        """Replace <m:nor/> inside <m:sub>/<m:sup>/<m:lim> with <m:sty m:val='p'/>.

        PowerPoint renders <m:nor m:val='on'/> at 100% base size instead of shrinking
        subscripts/superscripts (e.g. a_{\\text{pre}} becomes huge). <m:sty m:val='p'/>
        keeps upright text properly scaled at ~70% like \\mathrm{pre}.
        """
        for container_tag in ("sub", "sup", "lim"):
            for sub_el in root_el.iter(q(M_NS, container_tag)):
                for rPr in sub_el.iter(q(M_NS, "rPr")):
                    nors = list(rPr.findall(q(M_NS, "nor")))
                    if not nors:
                        continue
                    for nor in nors:
                        rPr.remove(nor)
                    if rPr.find(q(M_NS, "sty")) is None:
                        sty = ET.SubElement(rPr, q(M_NS, "sty"))
                        sty.set(q(M_NS, "val"), "p")

    def _set_three_fonts(rPr: ET.Element, fam: str) -> None:
        for tag in ("latin", "ea", "cs"):
            old = rPr.find(q(A_NS, tag))
            if old is not None:
                rPr.remove(old)
            el = ET.SubElement(rPr, q(A_NS, tag))
            el.set("typeface", fam)
        rPr.set("dirty", "0")

    def _get_sp_xfrm(sp: ET.Element) -> Optional[Tuple[int, int, int, int, ET.Element, ET.Element]]:
        spPr = sp.find(q(P_NS, "spPr"))
        if spPr is None:
            return None
        xfrm = spPr.find(q(A_NS, "xfrm"))
        if xfrm is None:
            return None
        off = xfrm.find(q(A_NS, "off"))
        ext = xfrm.find(q(A_NS, "ext"))
        if off is None or ext is None:
            return None
        return (
            int(off.get("x", "0")),
            int(off.get("y", "0")),
            int(ext.get("cx", "0")),
            int(ext.get("cy", "0")),
            off,
            ext,
        )

    def _get_max_p_width_px(txBody: ET.Element) -> Tuple[int, float]:
        ps = txBody.findall(q(A_NS, "p"))
        max_w = 0.0
        for p in ps:
            pw = 0.0
            for child in list(p):
                if child.tag == q(A_NS, "br"):
                    if pw > max_w:
                        max_w = pw
                    pw = 0.0
                    continue
                if child.tag != q(A_NS, "r"):
                    continue
                t_el = child.find(q(A_NS, "t"))
                txt = t_el.text if (t_el is not None and t_el.text) else ""
                if not txt:
                    continue
                rPr = child.find(q(A_NS, "rPr"))
                sz_px = (int(rPr.get("sz", "1200")) / 100.0) / 0.75 if rPr is not None else 16.0
                lat = rPr.find(q(A_NS, "latin")) if rPr is not None else None
                is_code = lat is not None and lat.get("typeface") == F_CODE
                is_bold = rPr is not None and rPr.get("b") == "1"
                is_sup = rPr is not None and rPr.get("baseline") not in (None, "0")
                pw += _est_run_px(txt, sz_px, is_code, is_bold, is_sup)
            if pw > max_w:
                max_w = pw
        return len(ps), max_w

    def _normalize_container(container: ET.Element) -> None:
        # Collect direct shape children for code-highlight row alignment
        sps = container.findall(q(P_NS, "sp"))
        hl_bars: List[Tuple[int, int, int, int]] = []
        tx_sps: List[Tuple[ET.Element, int, int, int, int, ET.Element, ET.Element]] = []
        for sp in sps:
            xf = _get_sp_xfrm(sp)
            if xf is None:
                continue
            x, y, cx, cy, off, ext = xf
            spPr = sp.find(q(P_NS, "spPr"))
            if spPr is not None and cx >= int(100 * EMU) and cy <= int(45 * EMU):
                solid = spPr.find(q(A_NS, "solidFill"))
                srgb = solid.find(q(A_NS, "srgbClr")) if solid is not None else None
                if srgb is not None and srgb.get("val", "").upper() == "DCEBFF":
                    hl_bars.append((x, y, cx, cy))
            txBody = sp.find(q(P_NS, "txBody"))
            if txBody is not None:
                # Protect native OMML formula shapes (preserve Cambria Math & exact bbox)
                if _has_omml(txBody):
                    continue
                tx_sps.append((sp, x, y, cx, cy, off, ext))
                # 1. Disable spAutoFit -> noAutofit
                bodyPr = txBody.find(q(A_NS, "bodyPr"))
                if bodyPr is not None:
                    for old in list(bodyPr.findall(q(A_NS, "spAutoFit"))):
                        idx = list(bodyPr).index(old)
                        bodyPr.remove(old)
                        bodyPr.insert(idx, ET.Element(q(A_NS, "noAutofit")))
                # 2. Strict font normalization per run (zero CJK in Menlo; isolate '•' U+2022 into Menlo
                #    so LibreOffice never falls back to OpenSymbol)
                for p_el in txBody.findall(q(A_NS, "p")):
                    for r in list(p_el.findall(q(A_NS, "r"))):
                        t_el = r.find(q(A_NS, "t"))
                        txt = t_el.text if (t_el is not None and t_el.text) else ""
                        rPr = r.find(q(A_NS, "rPr"))
                        if rPr is None:
                            continue
                        lat = rPr.find(q(A_NS, "latin"))
                        cur_fam = lat.get("typeface", "") if lat is not None else ""
                        cur_fam = THEME_MAP.get(cur_fam[:3], cur_fam) if cur_fam.startswith(("+mj", "+mn")) else cur_fam
                        if "\u2022" in txt:
                            segs = [s for s in re.split(r"(\u2022+)", txt) if s]
                            idx_r = list(p_el).index(r)
                            p_el.remove(r)
                            for si, seg in enumerate(segs):
                                nr = ET.Element(q(A_NS, "r"))
                                nrPr = ET.fromstring(ET.tostring(rPr))
                                is_bul = seg[0] == "\u2022"
                                want_code = is_bul or (cur_fam in ("Consolas", "Menlo") and not _CJK_RE.search(seg))
                                _set_three_fonts(nrPr, F_CODE if want_code else F_CN)
                                if want_code:
                                    nrPr.set("lang", "en-US")
                                nr.append(nrPr)
                                nt = ET.SubElement(nr, q(A_NS, "t"))
                                nt.text = seg
                                if seg != seg.strip():
                                    nt.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                                p_el.insert(idx_r + si, nr)
                        else:
                            want_code = cur_fam in ("Consolas", "Menlo") and not _CJK_RE.search(txt)
                            _set_three_fonts(rPr, F_CODE if want_code else F_CN)
                            if want_code:
                                rPr.set("lang", "en-US")
                # 2b. Convert <a:br/> inside <a:p> into separate <a:p> elements (prevents
                # LibreOffice Impress left-shift bug when wrap="none" meets <a:br/>)
                for p in list(txBody.findall(q(A_NS, "p"))):
                    if p.find(q(A_NS, "br")) is None:
                        continue
                    pPr = p.find(q(A_NS, "pPr"))
                    chunks: List[List[ET.Element]] = [[]]
                    for ch in list(p):
                        if ch.tag == q(A_NS, "pPr"):
                            continue
                        if ch.tag == q(A_NS, "br"):
                            chunks.append([])
                        else:
                            chunks[-1].append(ch)
                    idx_p = list(txBody).index(p)
                    txBody.remove(p)
                    for ci, chs in enumerate(chunks):
                        np_el = ET.Element(q(A_NS, "p"))
                        if pPr is not None:
                            np_el.append(ET.fromstring(ET.tostring(pPr)))
                        for ch in chs:
                            np_el.append(ch)
                        txBody.insert(idx_p + ci, np_el)
                # 3. Widen single-line / unwrapped boxes to macOS metrics
                wrap_attr = bodyPr.get("wrap", "square") if bodyPr is not None else "square"
                n_p, max_w_px = _get_max_p_width_px(txBody)
                if (wrap_attr == "none" or n_p == 1) and max_w_px > 0:
                    cur_w_px = cx / EMU
                    # Only widen if text is actually single-line (no intentional multi-line prose wrap)
                    # Determine whether SVG marked it wrap="none" or it fits within a reasonable margin
                    need_w_px = max_w_px + 10.0
                    # For wrap="none" (produced by svg_to_pptx for single-line SVG <text>), always widen
                    if wrap_attr == "none" and need_w_px > cur_w_px:
                        p_first = txBody.find(q(A_NS, "p"))
                        pPr = p_first.find(q(A_NS, "pPr")) if p_first is not None else None
                        algn = pPr.get("algn", "l") if pPr is not None else "l"
                        new_cx = min(int(round(need_w_px * EMU)), MAX_CX)
                        if algn == "ctr":
                            mid = x + cx // 2
                            new_x = max(0, min(MAX_CX - new_cx, mid - new_cx // 2))
                        elif algn == "r":
                            right = x + cx
                            new_x = max(0, right - new_cx)
                        else:
                            new_x = max(0, min(MAX_CX - new_cx, x))
                        off.set("x", str(new_x))
                        ext.set("cx", str(new_cx))
        # 4. Align #DCEBFF highlight-bar row textboxes (line number, code, comment)
        for bx, by, bw, bh in hl_bars:
            b_cy = by + bh / 2.0
            for sp, x, y, cx, cy, off, ext in tx_sps:
                if x >= bx - int(2 * EMU) and x + cx <= bx + bw + int(4 * EMU):
                    if abs((y + cy / 2.0) - b_cy) <= bh * 0.45:
                        new_y = by - int(round(1.1 * EMU))
                        off.set("y", str(new_y))
                        ext.set("cy", str(bh))
                        txBody = sp.find(q(P_NS, "txBody"))
                        bodyPr = txBody.find(q(A_NS, "bodyPr")) if txBody is not None else None
                        if bodyPr is not None:
                            bodyPr.set("anchor", "ctr")
        # 4b. Normalize <mc:Fallback> shapes inside <mc:AlternateContent> (while keeping <mc:Choice> OMML untouched)
        for ac in container.findall(q(MC_NS, "AlternateContent")):
            fb = ac.find(q(MC_NS, "Fallback"))
            if fb is not None:
                _normalize_container(fb)
        # 5. Recurse into child groups and expand grpSp off/ext/chOff/chExt 1:1 if needed
        for grp in container.findall(q(P_NS, "grpSp")):
            _normalize_container(grp)
            g_spPr = grp.find(q(P_NS, "grpSpPr"))
            g_xfrm = g_spPr.find(q(A_NS, "xfrm")) if g_spPr is not None else None
            if g_xfrm is None:
                continue
            g_off = g_xfrm.find(q(A_NS, "off"))
            g_ext = g_xfrm.find(q(A_NS, "ext"))
            g_choff = g_xfrm.find(q(A_NS, "chOff"))
            g_chext = g_xfrm.find(q(A_NS, "chExt"))
            if None in (g_off, g_ext, g_choff, g_chext):
                continue
            gx0 = int(g_off.get("x", "0"))
            gy0 = int(g_off.get("y", "0"))
            gx1 = gx0 + int(g_ext.get("cx", "0"))
            gy1 = gy0 + int(g_ext.get("cy", "0"))
            # Only update when 1:1 scale
            if g_off.get("x") == g_choff.get("x") and g_ext.get("cx") == g_chext.get("cx"):
                for csp in grp.findall(q(P_NS, "sp")):
                    cxf = _get_sp_xfrm(csp)
                    if cxf is None:
                        continue
                    cx0, cy0, cw0, ch0, _, _ = cxf
                    if cx0 < gx0:
                        gx0 = cx0
                    if cy0 < gy0:
                        gy0 = cy0
                    if cx0 + cw0 > gx1:
                        gx1 = cx0 + cw0
                    if cy0 + ch0 > gy1:
                        gy1 = cy0 + ch0
                g_off.set("x", str(gx0))
                g_off.set("y", str(gy0))
                g_ext.set("cx", str(gx1 - gx0))
                g_ext.set("cy", str(gy1 - gy0))
                g_choff.set("x", str(gx0))
                g_choff.set("y", str(gy0))
                g_chext.set("cx", str(gx1 - gx0))
                g_chext.set("cy", str(gy1 - gy0))

    p_path = Path(pptx_path)
    THEME_MAP: dict = {}
    with zipfile.ZipFile(p_path, "r") as _z0:
        _th = _z0.read("ppt/theme/theme1.xml").decode("utf-8")
        for _kind, _key in (("major", "+mj"), ("minor", "+mn")):
            _m = re.search(rf'<a:{_kind}Font>\s*<a:latin typeface="([^"]*)"', _th)
            THEME_MAP[_key] = _m.group(1) if _m else F_CN
    fd, tmp_name = tempfile.mkstemp(suffix=".pptx", dir=str(p_path.parent))
    os.close(fd)
    try:
        with zipfile.ZipFile(p_path, "r") as zin, zipfile.ZipFile(tmp_name, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                if item.filename == "ppt/theme/theme1.xml":
                    txt = data.decode("utf-8")
                    for old_f in ("Microsoft YaHei", "Consolas", "Arial", "Calibri", "DengXian", "SimHei", "SimSun"):
                        txt = txt.replace(f'typeface="{old_f}"', f'typeface="{F_CN}"')
                    data = txt.encode("utf-8")
                elif re.match(r"ppt/(theme/theme\d+|slideMasters/slideMaster\d+|slideLayouts/slideLayout\d+|notesMasters/notesMaster\d+)\.xml$", item.filename):
                    txt = data.decode("utf-8")
                    for old_f in ("Microsoft YaHei", "Consolas", "Arial", "Calibri", "DengXian", "SimHei", "SimSun"):
                        txt = txt.replace(f'typeface="{old_f}"', f'typeface="{F_CN}"')
                    data = txt.encode("utf-8")
                elif re.match(r"ppt/slides/slide\d+\.xml$", item.filename):
                    root = ET.fromstring(data)
                    _fix_omml_subscripts(root)
                    for t_el in root.iter(q(A_NS, "t")):
                        if t_el.text and "课程 · 作者：" in t_el.text:
                            t_el.text = t_el.text.replace("课程 · 作者：", "课程  ·  作者：")
                    cSld = root.find(q(P_NS, "cSld"))
                    spTree = cSld.find(q(P_NS, "spTree")) if cSld is not None else None
                    if spTree is not None:
                        _normalize_container(spTree)
                    data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
                zout.writestr(item, data)
        os.replace(tmp_name, p_path)
    except Exception:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)
        raise
