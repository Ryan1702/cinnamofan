"""Shared constants, verified C++17 code arrays, and diagram helpers for Lecture 50."""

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
TOTAL = 40
FOOTER_LABEL = 'CinnamoFan · C++ 算法竞赛课程 · 第 50 讲'

CF817D_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 1000000',
    'using namespace std;',
    'typedef long long ll;',
    'int n, a[Maxn + 5], st[Maxn + 5], L[Maxn + 5], R[Maxn + 5];',
    'll sumMax()',
    '{',
    '    int top = 0;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        while (top > 0 && a[st[top]] <= a[i])',
    '            top--;',
    '        L[i] = (top > 0 ? st[top] : 0);',
    '        st[++top] = i;',
    '    }',
    '    top = 0;',
    '    for (int i = n; i >= 1; i--)',
    '    {',
    '        while (top > 0 && a[st[top]] < a[i])',
    '            top--;',
    '        R[i] = (top > 0 ? st[top] : n + 1);',
    '        st[++top] = i;',
    '    }',
    '    ll ret = 0;',
    '    for (int i = 1; i <= n; i++)',
    '        ret += 1LL * a[i] * (i - L[i]) * (R[i] - i);',
    '    return ret;',
    '}',
    'll sumMin()',
    '{',
    '    int top = 0;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        while (top > 0 && a[st[top]] >= a[i])',
    '            top--;',
    '        L[i] = (top > 0 ? st[top] : 0);',
    '        st[++top] = i;',
    '    }',
    '    top = 0;',
    '    for (int i = n; i >= 1; i--)',
    '    {',
    '        while (top > 0 && a[st[top]] > a[i])',
    '            top--;',
    '        R[i] = (top > 0 ? st[top] : n + 1);',
    '        st[++top] = i;',
    '    }',
    '    ll ret = 0;',
    '    for (int i = 1; i <= n; i++)',
    '        ret += 1LL * a[i] * (i - L[i]) * (R[i] - i);',
    '    return ret;',
    '}',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    cin >> n;',
    '    for (int i = 1; i <= n; i++)',
    '        cin >> a[i];',
    "    cout << sumMax() - sumMin() << '\\n';",
    '    return 0;',
    '}',
]
assert len(CF817D_CODE) == 61, len(CF817D_CODE)

P1197_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 400000',
    'using namespace std;',
    'vector<int> g[Maxn + 5];',
    'int fa[Maxn + 5], hit[Maxn + 5], dead[Maxn + 5], ans[Maxn + 5];',
    'int Find(int x)',
    '{',
    '    if (fa[x] == x)',
    '        return x;',
    '    return fa[x] = Find(fa[x]);',
    '}',
    'bool merge(int x, int y)',
    '{',
    '    x = Find(x);',
    '    y = Find(y);',
    '    if (x == y)',
    '        return false;',
    '    fa[x] = y;',
    '    return true;',
    '}',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int n, m;',
    '    cin >> n >> m;',
    '    for (int i = 0; i < n; i++)',
    '        fa[i] = i;',
    '    for (int i = 1; i <= m; i++)',
    '    {',
    '        int u, v;',
    '        cin >> u >> v;',
    '        g[u].push_back(v);',
    '        g[v].push_back(u);',
    '    }',
    '    int k;',
    '    cin >> k;',
    '    for (int i = 1; i <= k; i++)',
    '    {',
    '        cin >> hit[i];',
    '        dead[hit[i]] = 1;',
    '    }',
    '    int comp = n - k;',
    '    for (int u = 0; u < n; u++)',
    '    {',
    '        if (dead[u])',
    '            continue;',
    '        for (int v : g[u])',
    '            if (!dead[v] && merge(u, v))',
    '                comp--;',
    '    }',
    '    ans[k] = comp;',
    '    for (int i = k; i >= 1; i--)',
    '    {',
    '        int u = hit[i];',
    '        dead[u] = 0;',
    '        comp++;',
    '        for (int v : g[u])',
    '            if (!dead[v] && merge(u, v))',
    '                comp--;',
    '        ans[i - 1] = comp;',
    '    }',
    '    for (int i = 0; i <= k; i++)',
    "        cout << ans[i] << '\\n';",
    '    return 0;',
    '}',
]
assert len(P1197_CODE) == 66, len(P1197_CODE)

CF1486D_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 200000',
    'using namespace std;',
    'int n, k, a[Maxn + 5], s[Maxn + 5];',
    'bool check(int x)',
    '{',
    '    int preMin = 0;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        s[i] = s[i - 1] + (a[i] >= x ? 1 : -1);',
    '        if (i >= k)',
    '        {',
    '            preMin = min(preMin, s[i - k]);',
    '            if (s[i] - preMin > 0)',
    '                return true;',
    '        }',
    '    }',
    '    return false;',
    '}',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    cin >> n >> k;',
    '    int l = 1, r = n;',
    '    for (int i = 1; i <= n; i++)',
    '        cin >> a[i];',
    '    int ans = l;',
    '    while (l <= r)',
    '    {',
    '        int mid = (l + r) >> 1;',
    '        if (check(mid))',
    '        {',
    '            ans = mid;',
    '            l = mid + 1;',
    '        }',
    '        else',
    '            r = mid - 1;',
    '    }',
    "    cout << ans << '\\n';",
    '    return 0;',
    '}',
]
assert len(CF1486D_CODE) == 42, len(CF1486D_CODE)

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
        cw, csz = 772.0, 16.2
    elif max_len > 48:
        cw, csz = 732.0, 16.6
    else:
        cw, csz = 688.0, 17.5
    n_ln = len(slice_lines)
    lh = 23.6 if n_ln >= 16 else (24.8 if n_ln >= 15 else 25.8)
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
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 206, rw - 40, list(c1b), size=16.8, bullet_color=C.TONES[tone]["strong"], space_after=9)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 448, rw - 40, c2txt, size=16.8, color=C.TEXT, leading=1.36)
    C.add_callout(s, f"s{pg}-call", 64, 602, 1152, 52, call, tone=tone, size=18.0)
    save_slide(s, pg, slug)
