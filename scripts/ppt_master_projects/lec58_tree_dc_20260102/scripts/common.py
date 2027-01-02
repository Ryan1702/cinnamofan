"""Shared constants, verified C++17 code arrays, and helpers for Lecture 58."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Optional, Sequence, Tuple

PROJ = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = PROJ.parent
if str(PROJECTS_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECTS_ROOT))

import cinnamo_svg as C  # noqa: E402
from svg_slide import Group, Rect, Slide  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 47
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 58 讲"

P3806_CODE = (PROJ / "code" / "p3806.cpp").read_text(encoding="utf-8").splitlines()
P4178_CODE = (PROJ / "code" / "p4178.cpp").read_text(encoding="utf-8").splitlines()
P6329_CODE = (PROJ / "code" / "p6329.cpp").read_text(encoding="utf-8").splitlines()

# Unified 9-node demo tree (centroid = node 1, maxPart = 4 <= 9/2)
DEMO_REL: Dict[str, Tuple[float, float]] = {
    "1": (0.50, 0.08),
    "2": (0.20, 0.42),
    "3": (0.50, 0.42),
    "4": (0.80, 0.42),
    "5": (0.08, 0.78),
    "6": (0.26, 0.78),
    "7": (0.50, 0.78),
    "8": (0.72, 0.78),
    "9": (0.90, 0.78),
}


def demo_tree(ox: float, oy: float, sw: float, sh: float, tones: Optional[Dict[str, str]] = None):
    nodes = {}
    default_t = {"1": "amber", "2": "sky", "5": "sky", "6": "sky", "3": "mint", "7": "mint", "4": "violet", "8": "violet", "9": "violet"}
    for k, (rx, ry) in DEMO_REL.items():
        tn = tones[k] if tones and k in tones else default_t[k]
        nodes[k] = (ox + rx * sw, oy + ry * sh, k, tn)
    edges = [
        ("1", "2", C.TONES["sky"]["strong"], 2.8, None, False),
        ("1", "3", C.TONES["mint"]["strong"], 2.8, None, False),
        ("1", "4", C.TONES["violet"]["strong"], 2.8, None, False),
        ("2", "5", C.TONES["sky"]["strong"], 2.4, None, False),
        ("2", "6", C.TONES["sky"]["strong"], 2.4, None, False),
        ("3", "7", C.TONES["mint"]["strong"], 2.4, None, False),
        ("4", "8", C.TONES["violet"]["strong"], 2.4, None, False),
        ("4", "9", C.TONES["violet"]["strong"], 2.4, None, False),
    ]
    return nodes, edges


def make_slide(page_no: int, kicker: str, title: str, *, title_size: float = 38.0) -> Slide:
    s = C.new_slide(PROJ, role="content")
    C.add_header(s, kicker, title, kicker_size=18.0, title_size=title_size)
    C.add_footer(s, page_no, TOTAL, FOOTER_LABEL, size=15.0)
    return s


def save_slide(s: Slide, page_no: int, slug: str) -> None:
    s.save(OUT / f"{page_no:02d}_{slug}.svg")


def card_with_badge(
    g: Group, x: float, y: float, w: float, h: float, num: str, title: str,
    *, tone: str = "sky", accent_top: Optional[str] = None,
    accent_left: Optional[str] = None, r: float = 16.0, title_size: float = 21.0,
) -> float:
    C.add_card_in(g, x, y, w, h, tone="white", radius=r, accent_top=accent_top, accent_left=accent_left)
    rh = C.add_badge_title_row_in(
        g, x + 20, y + 14, w - 40, num, title, tone=tone, r=16.5, num_size=16.0, title_size=title_size
    )
    return y + 14 + rh + 12


def safe_hl(code_arr: Sequence[str], st: int, en: int, hl: Sequence[int]) -> list[int]:
    return [ln for ln in hl if st <= ln <= en and code_arr[ln - 1].strip() not in ("{", "}", "", "else")]


def add_code_slide(
    pg: int, kicker: str, title: str, slug: str, code_arr: Sequence[str], fname: str,
    st: int, en: int, hl: Sequence[int],
    c1t: str, c1b: Sequence[str], c2t: str, c2txt: str, call: str, tone: str,
) -> None:
    slice_lines = list(code_arr[st - 1:en])
    assert len(slice_lines) <= 16, f"Slice too tall ({len(slice_lines)}) on slide {pg}"
    max_len = max((len(x) for x in slice_lines), default=0)
    if max_len > 54:
        cw, csz = 758.0, 16.0
    elif max_len > 46:
        cw, csz = 716.0, 16.5
    else:
        cw, csz = 674.0, 17.2
    n_ln = len(slice_lines)
    lh = 23.6 if n_ln >= 15 else (25.0 if n_ln >= 13 else 26.8)
    s = make_slide(pg, kicker, title)
    C.add_code_box(
        s, f"s{pg}-code", 64, 150, cw, slice_lines,
        title=f"{fname} (L{st}-{en})", hl_lines=safe_hl(code_arr, st, en, hl),
        size_px=csz, line_h_px=lh, head_h=34, pad_y=10, start_ln=st,
    )
    rx = 64 + cw + 20
    rw = 1216 - rx
    top_h = 268.0 if len(c1b) >= 4 else (246.0 if len(c1b) == 3 else 212.0)
    gap_y = 20.0
    bot_y = 150.0 + top_h + gap_y
    bot_h = 584.0 - bot_y
    b_space = 8 if len(c1b) >= 4 else 11
    b_size = 16.0 if len(c1b) >= 4 else 16.6
    with s.group(f"s{pg}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, top_h, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 168, rw - 40, c1t, size=19.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 202, rw - 40, list(c1b), size=b_size, bullet_color=C.TONES[tone]["strong"], space_after=b_space)
        C.add_card_in(g, rx, bot_y, rw, bot_h, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, bot_y + 18, rw - 40, c2t, size=19.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, bot_y + 52, rw - 40, c2txt, size=16.6, color=C.TEXT, leading=1.36)
    C.add_callout(s, f"s{pg}-call", 64, 602, 1152, 52, call, tone=tone, size=18.0)
    save_slide(s, pg, slug)


def add_dual_code_slide(
    pg: int, kicker: str, title: str, slug: str, code_arr: Sequence[str], fname: str,
    s1: int, e1: int, hl1: Sequence[int],
    s2: int, e2: int, hl2: Sequence[int],
    call: str, tone: str,
) -> None:
    l1 = list(code_arr[s1 - 1:e1])
    l2 = list(code_arr[s2 - 1:e2])
    assert len(l1) <= 16 and len(l2) <= 16, f"Dual slice too tall on slide {pg}"
    lh1 = 23.0 if len(l1) >= 15 else 24.8
    lh2 = 23.0 if len(l2) >= 15 else 24.8
    s = make_slide(pg, kicker, title)
    C.add_code_box(
        s, f"s{pg}-c1", 64, 152, 568, l1,
        title=f"{fname} (L{s1}-{e1})", hl_lines=safe_hl(code_arr, s1, e1, hl1),
        size_px=16.0, line_h_px=lh1, head_h=34, pad_y=10, start_ln=s1,
    )
    C.add_code_box(
        s, f"s{pg}-c2", 648, 152, 568, l2,
        title=f"{fname} (L{s2}-{e2})", hl_lines=safe_hl(code_arr, s2, e2, hl2),
        size_px=16.0, line_h_px=lh2, head_h=34, pad_y=10, start_ln=s2,
    )
    C.add_callout(s, f"s{pg}-call", 64, 602, 1152, 52, call, tone=tone, size=18.0)
    save_slide(s, pg, slug)
