"""Shared constants, verified C++17 code arrays, and helpers for Lecture 54 (42 slides)."""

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
TOTAL = 45
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 54 讲"

P3388_CODE = (PROJ / "code" / "p3388.cpp").read_text(encoding="utf-8").splitlines()
P8436_CODE = (PROJ / "code" / "p8436.cpp").read_text(encoding="utf-8").splitlines()
P4782_CODE = (PROJ / "code" / "p4782.cpp").read_text(encoding="utf-8").splitlines()

# Unified 7-node undirected demo graph:
#   Triangle 1-2-3 (eBCC A), bridge 3-4, Triangle 4-5-6 (eBCC B), bridge 6-7, leaf 7 (eBCC C).
#   Cut vertices: 3, 4, 6.  Bridges: (3,4), (6,7).
BCC_REL_POS: Dict[str, Tuple[float, float]] = {
    "1": (0.04, 0.16),
    "2": (0.04, 0.84),
    "3": (0.30, 0.50),
    "4": (0.54, 0.50),
    "5": (0.76, 0.14),
    "6": (0.76, 0.84),
    "7": (0.98, 0.84),
}


def bcc_graph(
    ox: float, oy: float, sw: float, sh: float,
    *,
    tone_override: Optional[Dict[str, str]] = None,
    bridge_color: Optional[str] = None,
) -> Tuple[Dict[str, Tuple[float, float, str, str]], list]:
    base_tones = {"1": "sky", "2": "sky", "3": "pink", "4": "pink", "5": "mint", "6": "pink", "7": "amber"}
    nodes = {}
    for k, (rx, ry) in BCC_REL_POS.items():
        tn = tone_override[k] if tone_override and k in tone_override else base_tones[k]
        nodes[k] = (ox + rx * sw, oy + ry * sh, k, tn)
    bc = bridge_color or C.TONES["pink"]["strong"]
    edges = [
        ("1", "2", C.PRIMARY, 3.4, None, False),
        ("1", "3", C.PRIMARY, 3.4, None, False),
        ("2", "3", C.PRIMARY, 3.4, None, False),
        ("3", "4", bc, 3.8, "6,4", False),
        ("4", "5", C.TONES["mint"]["strong"], 3.4, None, False),
        ("4", "6", C.TONES["mint"]["strong"], 3.4, None, False),
        ("5", "6", C.TONES["mint"]["strong"], 3.4, None, False),
        ("6", "7", bc, 3.8, "6,4", False),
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


def pill_tag(g: Group, cx: float, cy: float, w: float, h: float, text: str, *, tone: str = "sky", size: float = 15.0) -> None:
    C.add_chip_in(g, cx - w / 2.0, cy - h / 2.0, w, h, text, tone=tone, size=size)


def draw_graph(
    g: Group,
    nodes: Dict[str, Tuple[float, float, str, str]],
    edges: Sequence[tuple],
    *,
    r: float = 22.0,
    size: float = 17.0,
    labels: Optional[dict] = None,
) -> None:
    C.draw_graph_in(g, nodes, edges, r=r, size=size, labels=labels)


def add_code_slide(
    pg: int, kicker: str, title: str, slug: str, code_arr: Sequence[str], fname: str,
    st: int, en: int, hl: Sequence[int],
    c1t: str, c1b: Sequence[str], c2t: str, c2txt: str, call: str, tone: str,
) -> None:
    slice_lines = list(code_arr[st - 1:en])
    assert len(slice_lines) <= 20, f"Slice too tall ({len(slice_lines)}) on slide {pg}"
    max_len = max((len(x) for x in slice_lines), default=0)
    if max_len > 54:
        cw, csz = 768.0, 16.0
    elif max_len > 48:
        cw, csz = 724.0, 16.2
    else:
        cw, csz = 678.0, 17.0
    n_ln = len(slice_lines)
    if n_ln >= 19:
        lh = 20.4
        csz = min(csz, 16.0)
        head_h, pad_y = 32.0, 8.0
    elif n_ln >= 17:
        lh = 21.8
        csz = min(csz, 16.0)
        head_h, pad_y = 34.0, 10.0
    elif n_ln >= 16:
        lh = 23.0
        head_h, pad_y = 34.0, 10.0
    elif n_ln >= 15:
        lh = 24.4
        head_h, pad_y = 34.0, 10.0
    else:
        lh = 25.8
        head_h, pad_y = 34.0, 10.0
    s = make_slide(pg, kicker, title)
    C.add_code_box(
        s, f"s{pg}-code", 64, 150, cw, slice_lines,
        title=f"{fname} (L{st}-{en})", hl_lines=list(hl),
        size_px=csz, line_h_px=lh, head_h=head_h, pad_y=pad_y, start_ln=st,
    )
    rx = 64 + cw + 20
    rw = 1216 - rx
    top_h = 266.0 if len(c1b) >= 4 else (246.0 if len(c1b) == 3 else 210.0)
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
