"""Shared constants, verified C++17 code arrays, and 0-1 Trie diagram helpers for Lecture 39."""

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
from svg_slide import Group, Slide  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 40
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 39 讲"

P10471_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int ch[Maxn * 31 + 5][2], tot;",
    "void insert(int x)",
    "{",
    "    int p = 0;",
    "    for (int i = 30; i >= 0; i--)",
    "    {",
    "        int b = (x >> i) & 1;",
    "        if (!ch[p][b])",
    "            ch[p][b] = ++tot;",
    "        p = ch[p][b];",
    "    }",
    "}",
    "int query(int x)",
    "{",
    "    int p = 0, ret = 0;",
    "    for (int i = 30; i >= 0; i--)",
    "    {",
    "        int b = (x >> i) & 1;",
    "        if (ch[p][!b])",
    "        {",
    "            ret |= (1 << i);",
    "            p = ch[p][!b];",
    "        }",
    "        else",
    "            p = ch[p][b];",
    "    }",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    int ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        insert(a[i]);",
    "        ans = max(ans, query(a[i]));",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]
P4551_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int head[Maxn + 5], to[Maxn * 2 + 5], nex[Maxn * 2 + 5], w[Maxn * 2 + 5], tot;",
    "int d[Maxn + 5], ch[Maxn * 31 + 5][2], idx;",
    "void init()",
    "{",
    "    memset(head, -1, sizeof(head));",
    "    tot = 0;",
    "}",
    "void add(int u, int v, int z)",
    "{",
    "    to[++tot] = v;",
    "    nex[tot] = head[u];",
    "    w[tot] = z;",
    "    head[u] = tot;",
    "}",
    "void dfs(int u, int fa)",
    "{",
    "    for (int i = head[u]; i != -1; i = nex[i])",
    "    {",
    "        int v = to[i];",
    "        if (v == fa)",
    "            continue;",
    "        d[v] = d[u] ^ w[i];",
    "        dfs(v, u);",
    "    }",
    "}",
    "void insert(int x)",
    "{",
    "    int p = 0;",
    "    for (int i = 30; i >= 0; i--)",
    "    {",
    "        int b = (x >> i) & 1;",
    "        if (!ch[p][b])",
    "            ch[p][b] = ++idx;",
    "        p = ch[p][b];",
    "    }",
    "}",
    "int query(int x)",
    "{",
    "    int p = 0, ret = 0;",
    "    for (int i = 30; i >= 0; i--)",
    "    {",
    "        int b = (x >> i) & 1;",
    "        if (ch[p][!b])",
    "        {",
    "            ret |= (1 << i);",
    "            p = ch[p][!b];",
    "        }",
    "        else",
    "            p = ch[p][b];",
    "    }",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    init();",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i < n; i++)",
    "    {",
    "        int u, v, z;",
    "        cin >> u >> v >> z;",
    "        add(u, v, z);",
    "        add(v, u, z);",
    "    }",
    "    dfs(1, 0);",
    "    int ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        insert(d[i]);",
    "        ans = max(ans, query(d[i]));",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]
CF706D_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxq 200000",
    "using namespace std;",
    "int ch[Maxq * 31 + 5][2], cnt[Maxq * 31 + 5], tot;",
    "void update(int x, int delta)",
    "{",
    "    int p = 0;",
    "    for (int i = 29; i >= 0; i--)",
    "    {",
    "        int b = (x >> i) & 1;",
    "        if (!ch[p][b])",
    "            ch[p][b] = ++tot;",
    "        p = ch[p][b];",
    "        cnt[p] += delta;",
    "    }",
    "}",
    "int query(int x)",
    "{",
    "    int p = 0, ret = 0;",
    "    for (int i = 29; i >= 0; i--)",
    "    {",
    "        int b = (x >> i) & 1;",
    "        if (ch[p][!b] && cnt[ch[p][!b]] > 0)",
    "        {",
    "            ret |= (1 << i);",
    "            p = ch[p][!b];",
    "        }",
    "        else",
    "            p = ch[p][b];",
    "    }",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    update(0, 1);",
    "    int q;",
    "    cin >> q;",
    "    while (q--)",
    "    {",
    "        char op;",
    "        int x;",
    "        cin >> op >> x;",
    "        if (op == '+')",
    "            update(x, 1);",
    "        else if (op == '-')",
    "            update(x, -1);",
    "        else",
    "            cout << query(x) << '\\n';",
    "    }",
    "    return 0;",
    "}",
]
assert len(P10471_CODE) == 48, len(P10471_CODE)
assert len(P4551_CODE) == 79, len(P4551_CODE)
assert len(CF706D_CODE) == 53, len(CF706D_CODE)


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
    title_size: float = 21.0,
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


def draw_labeled_tree(
    g: Group,
    nodes: Dict[str, Tuple[float, float, str, str]],
    edges: Sequence[Tuple[str, str, str, str, float, Optional[str], bool]],
    *,
    r: float = 20.0,
    size: float = 17.5,
) -> None:
    """edges = (u, v, bit_label, color, width, dash, is_hl)."""
    for u, v, bl, col, sw, dsh, is_hl in edges:
        x1, y1, _, _ = nodes[u]
        x2, y2, _, _ = nodes[v]
        dx, dy = x2 - x1, y2 - y1
        dist = max(1e-6, math.hypot(dx, dy))
        sx = x1 + dx / dist * (r + 1)
        sy = y1 + dy / dist * (r + 1)
        ex = x2 - dx / dist * (r + (4 if is_hl else 1))
        ey = y2 - dy / dist * (r + (4 if is_hl else 1))
        if is_hl:
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=sw, dash=dsh)
        else:
            g.line(sx, sy, ex, ey, stroke=col, stroke_width=sw, dash=dsh)
        if bl:
            mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
            pill_h = 22.0 if r <= 18.0 else 26.0
            if abs(dx) < 1.0 and r > 18.0:
                my -= 2.0
            cjk_n = sum(1 for ch in bl if ord(ch) > 127)
            asc_n = len(bl) - cjk_n
            pill_w = max(34.0, cjk_n * 17.5 + asc_n * 10.5 + 18.0)
            if r > 20.0:
                if dx < -1.0:
                    mx -= pill_w * 0.95
                    my -= 10.0
                elif dx > 1.0:
                    mx += pill_w * 0.95
                    my -= 10.0
                else:
                    mx += pill_w * 0.72
            pill_tag(g, mx, my, pill_w, pill_h, bl, tone="mint" if is_hl else "white", size=16.0)
    for nid, (cx, cy, lbl, tn) in nodes.items():
        C.add_graph_node_in(g, cx, cy, r, lbl, tone=tn, size=size)


def draw_trie_356(
    g: Group,
    ox: float,
    oy: float,
    *,
    hl_edges: Optional[set] = None,
    show_cnt: bool = False,
    dead_5: bool = False,
    step_y: float = 82.0,
    r: float = 20.0,
) -> None:
    """Draw 3-bit 0-1 Trie for {3(011), 5(101), 6(110)}."""
    hl_edges = hl_edges or set()
    y0 = oy + r + 6
    y1 = y0 + step_y
    y2 = y1 + step_y
    y3 = y2 + step_y
    nodes = {
        "r": (ox + 260, y0, "rt", "sky"),
        "0": (ox + 130, y1, "c=1" if show_cnt else "·", "white"),
        "1": (ox + 390, y1, ("c=1" if dead_5 else "c=2") if show_cnt else "·", "white"),
        "01": (ox + 170, y2, "c=1" if show_cnt else "·", "white"),
        "10": (ox + 310, y2, "0" if dead_5 else ("c=1" if show_cnt else "·"), "slate" if dead_5 else "white"),
        "11": (ox + 460, y2, "c=1" if show_cnt else "·", "white"),
        "011": (ox + 170, y3, "3", "mint" if ("01", "011") in hl_edges else "sky"),
        "101": (ox + 310, y3, "5×" if dead_5 else "5", "slate" if dead_5 else "violet"),
        "110": (ox + 460, y3, "6", "amber"),
    }
    raw_edges = [
        ("r", "0", "0"), ("r", "1", "1"),
        ("0", "01", "1"), ("1", "10", "0"), ("1", "11", "1"),
        ("01", "011", "1"), ("10", "101", "1"), ("11", "110", "0"),
    ]
    edges = []
    for u, v, bl in raw_edges:
        is_hl = (u, v) in hl_edges
        is_dead = dead_5 and v in ("10", "101")
        col = "#10B981" if is_hl else ("#CBD5E1" if is_dead else "#93C5FD")
        sw = 3.2 if is_hl else 2.2
        dsh = "5,4" if is_dead else None
        edges.append((u, v, bl, col, sw, dsh, is_hl))
    draw_labeled_tree(g, nodes, edges, r=r, size=16.0)
