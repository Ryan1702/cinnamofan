"""Shared constants, verified C++17 code arrays, and diagram helpers for Lecture 45."""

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
TOTAL = 30
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 45 讲"

P5854_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 10000000',
    'using namespace std;',
    'typedef long long ll;',
    'int p[Maxn + 5], ls[Maxn + 5], rs[Maxn + 5], st[Maxn + 5];',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int n, top = 0;',
    '    cin >> n;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        cin >> p[i];',
    '        int k = top;',
    '        while (k > 0 && p[st[k]] > p[i])',
    '            k--;',
    '        if (k > 0)',
    '            rs[st[k]] = i;',
    '        if (k < top)',
    '            ls[i] = st[k + 1];',
    '        st[++k] = i;',
    '        top = k;',
    '    }',
    '    ll xl = 0, xr = 0;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        xl ^= 1LL * i * (ls[i] + 1);',
    '        xr ^= 1LL * i * (rs[i] + 1);',
    '    }',
    "    cout << xl << ' ' << xr << '\\n';",
    '    return 0;',
    '}',
]
HISTOGRA_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 100000',
    'using namespace std;',
    'typedef long long ll;',
    'int h[Maxn + 5], ls[Maxn + 5], rs[Maxn + 5], st[Maxn + 5];',
    'll ans;',
    'int dfs(int u)',
    '{',
    '    if (!u)',
    '        return 0;',
    '    int sz = 1 + dfs(ls[u]) + dfs(rs[u]);',
    '    ans = max(ans, 1LL * h[u] * sz);',
    '    return sz;',
    '}',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int n, top = 0;',
    '    cin >> n;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        cin >> h[i];',
    '        int k = top;',
    '        while (k > 0 && h[st[k]] > h[i])',
    '            k--;',
    '        if (k > 0)',
    '            rs[st[k]] = i;',
    '        if (k < top)',
    '            ls[i] = st[k + 1];',
    '        st[++k] = i;',
    '        top = k;',
    '    }',
    '    dfs(st[1]);',
    "    cout << ans << '\\n';",
    '    return 0;',
    '}',
]
EULER_LCA_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 500000',
    'using namespace std;',
    'int head[Maxn + 5], to[Maxn * 2 + 5], nex[Maxn * 2 + 5], tot;',
    'int dep[Maxn + 5], pos[Maxn + 5], eul[Maxn * 2 + 5], len;',
    'int st[21][Maxn * 2 + 5], lg2[Maxn * 2 + 5];',
    'void add(int u, int v)',
    '{',
    '    to[++tot] = v;',
    '    nex[tot] = head[u];',
    '    head[u] = tot;',
    '}',
    'void dfs(int u, int f)',
    '{',
    '    dep[u] = dep[f] + 1;',
    '    eul[++len] = u;',
    '    pos[u] = len;',
    '    for (int i = head[u]; i; i = nex[i])',
    '    {',
    '        int v = to[i];',
    '        if (v == f)',
    '            continue;',
    '        dfs(v, u);',
    '        eul[++len] = u;',
    '    }',
    '}',
    'int better(int a, int b)',
    '{',
    '    return dep[a] < dep[b] ? a : b;',
    '}',
    'void buildST()',
    '{',
    '    for (int i = 2; i <= len; i++)',
    '        lg2[i] = lg2[i >> 1] + 1;',
    '    for (int i = 1; i <= len; i++)',
    '        st[0][i] = eul[i];',
    '    for (int k = 1; (1 << k) <= len; k++)',
    '    {',
    '        int h = 1 << (k - 1), lim = len - (1 << k) + 1;',
    '        for (int i = 1; i <= lim; i++)',
    '            st[k][i] = better(st[k - 1][i], st[k - 1][i + h]);',
    '    }',
    '}',
    'int lca(int u, int v)',
    '{',
    '    int l = pos[u], r = pos[v];',
    '    if (l > r)',
    '        swap(l, r);',
    '    int k = lg2[r - l + 1];',
    '    return better(st[k][l], st[k][r - (1 << k) + 1]);',
    '}',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int n, m, s;',
    '    cin >> n >> m >> s;',
    '    for (int i = 1; i < n; i++)',
    '    {',
    '        int u, v;',
    '        cin >> u >> v;',
    '        add(u, v);',
    '        add(v, u);',
    '    }',
    '    dfs(s, 0);',
    '    buildST();',
    '    while (m--)',
    '    {',
    '        int u, v;',
    '        cin >> u >> v;',
    "        cout << lca(u, v) << '\\n';",
    '    }',
    '    return 0;',
    '}',
]
assert len(P5854_CODE) == 33, len(P5854_CODE)
assert len(HISTOGRA_CODE) == 37, len(HISTOGRA_CODE)
assert len(EULER_LCA_CODE) == 74, len(EULER_LCA_CODE)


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
    accent_left: Optional[str] = None, r: float = 16.0, title_size: float = 21.5,
) -> float:
    C.add_card_in(g, x, y, w, h, tone="white", radius=r, accent_top=accent_top, accent_left=accent_left)
    rh = C.add_badge_title_row_in(
        g, x + 20, y + 14, w - 40, num, title, tone=tone, r=16.5, num_size=16.0, title_size=title_size
    )
    return y + 14 + rh + 12


def icon_card_header(
    g: Group, x: float, y: float, w: float, icon_name: str, title: str,
    *, tone: str = "sky", title_size: float = 20.0,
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


def draw_graph(
    g: Group,
    nodes: Dict[str, Tuple[float, float, str, str]],
    edges: Sequence[Tuple[str, str, str, float, Optional[str], bool]],
    *,
    r: float = 22.0,
    size: float = 17.0,
) -> None:
    for u, v, col, sw, dsh, is_arrow in edges:
        x1, y1, _, _ = nodes[u]
        x2, y2, _, _ = nodes[v]
        dx, dy = x2 - x1, y2 - y1
        dist = max(1e-6, math.hypot(dx, dy))
        sx = x1 + dx / dist * (r + 1)
        sy = y1 + dy / dist * (r + 1)
        ex = x2 - dx / dist * (r + (4 if is_arrow else 1))
        ey = y2 - dy / dist * (r + (4 if is_arrow else 1))
        if is_arrow:
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=sw, dash=dsh)
        else:
            g.line(sx, sy, ex, ey, stroke=col, stroke_width=sw, dash=dsh)
    for _, (cx, cy, lbl, tn) in nodes.items():
        C.add_graph_node_in(g, cx, cy, r, lbl, tone=tn, size=size)


def add_code_slide(
    pg: int, kicker: str, title: str, slug: str, code_arr: Sequence[str], fname: str,
    st: int, en: int, hl: Sequence[int],
    c1t: str, c1b: Sequence[str], c2t: str, c2txt: str, call: str, tone: str,
) -> None:
    slice_lines = list(code_arr[st - 1:en])
    max_len = max((len(x) for x in slice_lines), default=0)
    if max_len > 54:
        cw, csz = 756.0, 16.0
    elif max_len > 48:
        cw, csz = 720.0, 16.5
    else:
        cw, csz = 686.0, 17.5
    n_ln = len(slice_lines)
    lh = 23.8 if n_ln >= 16 else (25.0 if n_ln >= 15 else 25.8)
    s = make_slide(pg, kicker, title)
    C.add_code_box(
        s, f"s{pg}-code", 64, 150, cw, slice_lines,
        title=f"{fname} (L{st}-{en})", hl_lines=list(hl),
        size_px=csz, line_h_px=lh, head_h=34, pad_y=10, start_ln=st,
    )
    rx = 64 + cw + 20
    rw = 1216 - rx
    with s.group(f"s{pg}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 22, 170, rw - 44, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 22, 208, rw - 44, list(c1b), size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 22, 412, rw - 44, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 22, 450, rw - 44, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{pg}-call", 64, 602, 1152, 52, call, tone=tone, size=18.0)
    save_slide(s, pg, slug)
