"""Shared constants, verified C++17 code arrays, and tree diagram helpers for Lecture 36."""

from __future__ import annotations

import math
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
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 36 讲"

# ---------------------------------------------------------------------------
# 3 Verified C++17 Programs (g++-15 -std=c++17 -O2 -Wall -Wextra -Werror)
# ---------------------------------------------------------------------------
P1168_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5], b[Maxn + 5];",
    "int cnt[Maxn << 2];",
    "void update(int u, int l, int r, int pos)",
    "{",
    "    cnt[u]++;",
    "    if (l == r)",
    "        return;",
    "    int mid = (l + r) >> 1;",
    "    if (pos <= mid)",
    "        update(u << 1, l, mid, pos);",
    "    else",
    "        update(u << 1 | 1, mid + 1, r, pos);",
    "}",
    "int kth(int u, int l, int r, int k)",
    "{",
    "    if (l == r)",
    "        return l;",
    "    int mid = (l + r) >> 1;",
    "    if (k <= cnt[u << 1])",
    "        return kth(u << 1, l, mid, k);",
    "    return kth(u << 1 | 1, mid + 1, r, k - cnt[u << 1]);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        b[i] = a[i];",
    "    }",
    "    sort(b + 1, b + n + 1);",
    "    int m = unique(b + 1, b + n + 1) - (b + 1);",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int pos = lower_bound(b + 1, b + m + 1, a[i]) - b;",
    "        update(1, 1, m, pos);",
    "        if (i & 1)",
    "            cout << b[kth(1, 1, m, (i + 1) >> 1)] << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

P3369_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxnode 2500000",
    "#define OFF 10000001",
    "#define V 20000001",
    "using namespace std;",
    "int ls[Maxnode + 5], rs[Maxnode + 5], cnt[Maxnode + 5];",
    "int rt, tot;",
    "void update(int &u, int l, int r, int pos, int val)",
    "{",
    "    if (!u)",
    "        u = ++tot;",
    "    cnt[u] += val;",
    "    if (l == r)",
    "        return;",
    "    int mid = (l + r) >> 1;",
    "    if (pos <= mid)",
    "        update(ls[u], l, mid, pos, val);",
    "    else",
    "        update(rs[u], mid + 1, r, pos, val);",
    "}",
    "int querySum(int u, int l, int r, int L, int R)",
    "{",
    "    if (!u || L > R)",
    "        return 0;",
    "    if (L <= l && r <= R)",
    "        return cnt[u];",
    "    int mid = (l + r) >> 1, ret = 0;",
    "    if (L <= mid)",
    "        ret += querySum(ls[u], l, mid, L, R);",
    "    if (R > mid)",
    "        ret += querySum(rs[u], mid + 1, r, L, R);",
    "    return ret;",
    "}",
    "int kth(int u, int l, int r, int k)",
    "{",
    "    if (l == r)",
    "        return l;",
    "    int mid = (l + r) >> 1;",
    "    if (k <= cnt[ls[u]])",
    "        return kth(ls[u], l, mid, k);",
    "    return kth(rs[u], mid + 1, r, k - cnt[ls[u]]);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int q;",
    "    cin >> q;",
    "    while (q--)",
    "    {",
    "        int op, x;",
    "        cin >> op >> x;",
    "        if (op == 1)",
    "            update(rt, 1, V, x + OFF, 1);",
    "        else if (op == 2)",
    "            update(rt, 1, V, x + OFF, -1);",
    "        else if (op == 3)",
    "            cout << querySum(rt, 1, V, 1, x + OFF - 1) + 1 << '\\n';",
    "        else if (op == 4)",
    "            cout << kth(rt, 1, V, x) - OFF << '\\n';",
    "        else if (op == 5)",
    "        {",
    "            int rk = querySum(rt, 1, V, 1, x + OFF - 1);",
    "            cout << kth(rt, 1, V, rk) - OFF << '\\n';",
    "        }",
    "        else",
    "        {",
    "            int rk = querySum(rt, 1, V, 1, x + OFF) + 1;",
    "            cout << kth(rt, 1, V, rk) - OFF << '\\n';",
    "        }",
    "    }",
    "    return 0;",
    "}",
]

SEG_BSEARCH_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5], mx[Maxn << 2];",
    "void pushup(int u)",
    "{",
    "    mx[u] = max(mx[u << 1], mx[u << 1 | 1]);",
    "}",
    "void build(int u, int l, int r)",
    "{",
    "    if (l == r)",
    "    {",
    "        mx[u] = a[l];",
    "        return;",
    "    }",
    "    int mid = (l + r) >> 1;",
    "    build(u << 1, l, mid);",
    "    build(u << 1 | 1, mid + 1, r);",
    "    pushup(u);",
    "}",
    "void update(int u, int l, int r, int pos, int val)",
    "{",
    "    if (l == r)",
    "    {",
    "        mx[u] = val;",
    "        return;",
    "    }",
    "    int mid = (l + r) >> 1;",
    "    if (pos <= mid)",
    "        update(u << 1, l, mid, pos, val);",
    "    else",
    "        update(u << 1 | 1, mid + 1, r, pos, val);",
    "    pushup(u);",
    "}",
    "int firstGe(int u, int l, int r, int L, int R, int x)",
    "{",
    "    if (mx[u] < x)",
    "        return -1;",
    "    if (l == r)",
    "        return l;",
    "    int mid = (l + r) >> 1, ret = -1;",
    "    if (L <= mid)",
    "        ret = firstGe(u << 1, l, mid, L, R, x);",
    "    if (ret == -1 && R > mid)",
    "        ret = firstGe(u << 1 | 1, mid + 1, r, L, R, x);",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, q;",
    "    cin >> n >> q;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    build(1, 1, n);",
    "    while (q--)",
    "    {",
    "        int op;",
    "        cin >> op;",
    "        if (op == 1)",
    "        {",
    "            int pos, val;",
    "            cin >> pos >> val;",
    "            update(1, 1, n, pos, val);",
    "        }",
    "        else",
    "        {",
    "            int l, r, x;",
    "            cin >> l >> r >> x;",
    "            cout << firstGe(1, 1, n, l, r, x) << '\\n';",
    "        }",
    "    }",
    "    return 0;",
    "}",
]


# ---------------------------------------------------------------------------
# Slide Lifecycle & Shared Card Helpers
# ---------------------------------------------------------------------------
def make_slide(page_no: int, kicker: str, title: str, *, title_size: float = 38.0) -> Slide:
    s = C.new_slide(PROJ, role="content")
    C.add_header(s, kicker, title, kicker_size=18.0, title_size=title_size)
    C.add_footer(s, page_no, TOTAL, FOOTER_LABEL, size=15.0)
    return s


def save_slide(s: Slide, page_no: int, slug: str) -> None:
    s.save(OUT / f"{page_no:02d}_{slug}.svg")


def card_with_badge(
    g: Group,
    x: float,
    y: float,
    w: float,
    h: float,
    num: str,
    title: str,
    *,
    tone: str = "sky",
    accent_top: Optional[str] = None,
    accent_left: Optional[str] = None,
    r: float = 16.0,
    title_size: float = 22.0,
) -> float:
    C.add_card_in(g, x, y, w, h, tone="white", radius=r, accent_top=accent_top, accent_left=accent_left)
    rh = C.add_badge_title_row_in(
        g, x + 20, y + 14, w - 40, num, title, tone=tone, r=16.5, num_size=16.0, title_size=title_size
    )
    return y + 14 + rh + 12


def icon_card_header(
    g: Group,
    x: float,
    y: float,
    w: float,
    icon_name: str,
    title: str,
    *,
    tone: str = "sky",
    title_size: float = 22.0,
) -> float:
    tn = C.TONES[tone]
    g.circle(x + 20, y + 20, 20, fill=tn["fill"], stroke=tn["border"], stroke_width=1.4)
    g.icon(icon_name, x + 8, y + 8, size=24, fill=tn["text"], stroke_width=2.0)
    C.add_rich_text_in(
        g, x + 52, y, w - 54, title, size=title_size, color=C.TEXT, bold=True, leading=1.0, valign="middle", box_h=40
    )
    return y + 50


def pill_tag(g: Group, cx: float, cy: float, w: float, h: float, text: str, *, tone: str = "sky", size: float = 16.0) -> None:
    C.add_chip_in(g, cx - w / 2.0, cy - h / 2.0, w, h, text, tone=tone, size=size)


# ---------------------------------------------------------------------------
# Segment Tree Vector Diagram Helper
# ---------------------------------------------------------------------------
def draw_seg_node(
    g: Group,
    cx: float,
    cy: float,
    w: float,
    h: float,
    val: str,
    sub: str = "",
    *,
    tone: str = "white",
    dashed: bool = False,
    val_size: float = 18.0,
    sub_size: float = 14.5,
) -> None:
    tn = C.TONES[tone]
    dash = "5,4" if dashed else None
    stroke = tn["border"] if dashed else (tn["strong"] if tone != "white" else C.CARD_BORDER)
    sw = 1.6 if tone == "white" else 2.1
    g.rect(cx - w / 2.0, cy - h / 2.0, w, h, rx=10, fill=tn["fill"], stroke=stroke, stroke_width=sw, dash=dash)
    if sub:
        C.add_rich_text_in(
            g, cx - w / 2.0 + 4, cy - h / 2.0 + 3, w - 8, val,
            size=val_size, color=tn["text"] if not dashed else C.TEXT_MUTED, bold=True,
            latin_font=C.F_CODE, align="center", valign="middle", box_h=h * 0.56, leading=1.0,
        )
        C.add_rich_text_in(
            g, cx - w / 2.0 + 2, cy - h / 2.0 + h * 0.55, w - 4, sub,
            size=sub_size, color=C.TEXT_MUTED, latin_font=C.F_CODE,
            align="center", valign="middle", box_h=h * 0.42, leading=1.0,
        )
    else:
        C.add_rich_text_in(
            g, cx - w / 2.0 + 4, cy - h / 2.0, w - 8, val,
            size=val_size, color=tn["text"] if not dashed else C.TEXT_MUTED, bold=True,
            latin_font=C.F_CODE, align="center", valign="middle", box_h=h, leading=1.0,
        )


def draw_seg_edge(
    g: Group,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    color: str = "#B9D7FA",
    width: float = 2.0,
    arrow: bool = False,
    dash: Optional[str] = None,
) -> None:
    if arrow:
        C.add_arrow_in(g, x1, y1, x2, y2, color=color, width=width, dash=dash)
    else:
        g.line(x1, y1, x2, y2, stroke=color, stroke_width=width, dash=dash)


def draw_tree_nodes(
    g: Group,
    nodes: Dict[str, Tuple[float, float, float, float, str, str, str]],
    edges: Sequence[Tuple[str, str, str, float, bool, Optional[str]]],
    *,
    val_size: float = 18.0,
    sub_size: float = 16.0,
    dashed_ids: Optional[set] = None,
) -> None:
    """Layer edges first, then rounded rect segment-tree nodes (strict Z-order).

    nodes[id] = (cx, cy, w, h, val, sub, tone)
    edges = [(u, v, color, width, arrow, dash), ...]
    """
    dashed_ids = dashed_ids or set()
    for u, v, col, sw, arr, dsh in edges:
        x1, y1, _, h1, *_ = nodes[u]
        x2, y2, _, h2, *_ = nodes[v]
        draw_seg_edge(g, x1, y1 + h1 / 2.0, x2, y2 - h2 / 2.0, color=col, width=sw, arrow=arr, dash=dsh)
    for nid, (cx, cy, w, h, val, sub, tone) in nodes.items():
        draw_seg_node(
            g, cx, cy, w, h, val, sub,
            tone=tone, dashed=(nid in dashed_ids),
            val_size=val_size, sub_size=sub_size,
        )
