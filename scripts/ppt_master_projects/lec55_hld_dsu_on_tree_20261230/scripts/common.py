"""Shared constants, verified C++17 code arrays, and helpers for Lecture 55 (44-slide pilot)."""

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
TOTAL = 46
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 55 讲"

P3384_CODE = (PROJ / "code" / "p3384.cpp").read_text(encoding="utf-8").splitlines()
CF600E_CODE = (PROJ / "code" / "cf600e.cpp").read_text(encoding="utf-8").splitlines()

# Unified 9-node HLD demo tree (normalized relative coords in [0, 1] x [0, 1]).
# Heavy chains:
#   Chain 1 (sky,    top=1): 1 -> 2 -> 5 -> 8 -> 9   (dfn 1..5)
#   Chain 2 (mint,   top=4): 4 -> 7                  (dfn 6..7)
#   Chain 3 (violet, top=3): 3 -> 6                  (dfn 8..9)
# Light edges: (1, 3), (2, 4)
HLD_REL_POS: Dict[str, Tuple[float, float]] = {
    "1": (0.50, 0.00),
    "2": (0.30, 0.25),
    "3": (0.82, 0.25),
    "4": (0.10, 0.50),
    "5": (0.48, 0.50),
    "6": (0.82, 0.50),
    "7": (0.10, 0.75),
    "8": (0.48, 0.75),
    "9": (0.48, 1.00),
}

HLD_NODE_TONE: Dict[str, str] = {
    "1": "sky", "2": "sky", "5": "sky", "8": "sky", "9": "sky",
    "4": "mint", "7": "mint",
    "3": "violet", "6": "violet",
}

HLD_META: Dict[str, Dict[str, int]] = {
    "1": {"fa": 0, "dep": 1, "siz": 9, "son": 2, "top": 1, "dfn": 1},
    "2": {"fa": 1, "dep": 2, "siz": 6, "son": 5, "top": 1, "dfn": 2},
    "3": {"fa": 1, "dep": 2, "siz": 2, "son": 6, "top": 3, "dfn": 8},
    "4": {"fa": 2, "dep": 3, "siz": 2, "son": 7, "top": 4, "dfn": 6},
    "5": {"fa": 2, "dep": 3, "siz": 3, "son": 8, "top": 1, "dfn": 3},
    "6": {"fa": 3, "dep": 3, "siz": 1, "son": 0, "top": 3, "dfn": 9},
    "7": {"fa": 4, "dep": 4, "siz": 1, "son": 0, "top": 4, "dfn": 7},
    "8": {"fa": 5, "dep": 4, "siz": 2, "son": 9, "top": 1, "dfn": 4},
    "9": {"fa": 8, "dep": 5, "siz": 1, "son": 0, "top": 1, "dfn": 5},
}


def hld_tree(
    ox: float,
    oy: float,
    sw: float,
    sh: float,
    *,
    tone_override: Optional[Dict[str, str]] = None,
    label_override: Optional[Dict[str, str]] = None,
) -> Tuple[Dict[str, Tuple[float, float, str, str]], list]:
    """Return (nodes, edges) for the unified 9-node HLD tree inside (ox, oy, sw, sh)."""
    nodes: Dict[str, Tuple[float, float, str, str]] = {}
    for k, (rx, ry) in HLD_REL_POS.items():
        cx = ox + rx * sw
        cy = oy + ry * sh
        lbl = label_override[k] if label_override and k in label_override else k
        tn = tone_override[k] if tone_override and k in tone_override else HLD_NODE_TONE[k]
        nodes[k] = (cx, cy, lbl, tn)

    sky_c = C.TONES["sky"]["strong"]
    mint_c = C.TONES["mint"]["strong"]
    vio_c = C.TONES["violet"]["strong"]
    lt_c = C.TEXT_MUTED
    edges = [
        ("1", "2", sky_c, 4.4, None, False),
        ("2", "5", sky_c, 4.4, None, False),
        ("5", "8", sky_c, 4.4, None, False),
        ("8", "9", sky_c, 4.4, None, False),
        ("4", "7", mint_c, 4.2, None, False),
        ("3", "6", vio_c, 4.2, None, False),
        ("1", "3", lt_c, 2.2, "6,4", False),
        ("2", "4", lt_c, 2.2, "6,4", False),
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


def pill_tag(g: Group, cx: float, cy: float, w: float, h: float, text: str, *, tone: str = "sky", size: float = 16.0) -> None:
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
    assert len(slice_lines) <= 18, f"Slice too tall ({len(slice_lines)}) on slide {pg}"
    max_len = max((len(x) for x in slice_lines), default=0)
    if max_len > 54:
        cw, csz = 768.0, 16.0
    elif max_len > 48:
        cw, csz = 724.0, 16.4
    else:
        cw, csz = 678.0, 17.2
    n_ln = len(slice_lines)
    if n_ln >= 17:
        lh = 21.8
        csz = min(csz, 16.0)
    elif n_ln >= 16:
        lh = 23.0
    elif n_ln >= 15:
        lh = 24.4
    else:
        lh = 25.8
    s = make_slide(pg, kicker, title)
    C.add_code_box(
        s, f"s{pg}-code", 64, 150, cw, slice_lines,
        title=f"{fname} (L{st}-{en})", hl_lines=list(hl),
        size_px=csz, line_h_px=lh, head_h=34, pad_y=10, start_ln=st,
    )
    rx = 64 + cw + 20
    rw = 1216 - rx
    # Balanced top/bottom right-hand cards: zero overflow & zero dead empty space
    top_h = 268.0 if len(c1b) >= 4 else (246.0 if len(c1b) == 3 else 210.0)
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
