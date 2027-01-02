"""Shared constants, verified C++17 code arrays, and helpers for Lecture 56."""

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
TOTAL = 49
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 56 讲"

BLK_CODE = (PROJ / "code" / "block_range_add.cpp").read_text(encoding="utf-8").splitlines()
P3396_CODE = (PROJ / "code" / "p3396.cpp").read_text(encoding="utf-8").splitlines()
P1494_CODE = (PROJ / "code" / "p1494.cpp").read_text(encoding="utf-8").splitlines()
P5906_CODE = (PROJ / "code" / "p5906.cpp").read_text(encoding="utf-8").splitlines()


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


def pill_tag(g: Group, cx: float, cy: float, w: float, h: float, text: str, *, tone: str = "sky", size: float = 16.0) -> None:
    C.add_chip_in(g, cx - w / 2.0, cy - h / 2.0, w, h, text, tone=tone, size=size)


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
    if n_ln >= 15:
        lh = 23.6
    elif n_ln >= 13:
        lh = 25.0
    else:
        lh = 26.8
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
    assert len(l1) <= 16 and len(l2) <= 16, f"Dual slice too tall on slide {pg}: {len(l1)}, {len(l2)}"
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
