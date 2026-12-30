"""Shared constants, verified C++17 code arrays, and diagram helpers for Lecture 43."""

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
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 43 讲"

P1879_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 12',
    '#define Mod 100000000',
    'using namespace std;',
    'int g[Maxn + 5], st[4096], cnt;',
    'int dp[Maxn + 5][4096];',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int m, n;',
    '    cin >> m >> n;',
    '    for (int i = 1; i <= m; i++)',
    '    {',
    '        for (int j = 0; j < n; j++)',
    '        {',
    '            int x;',
    '            cin >> x;',
    '            g[i] = (g[i] << 1) | x;',
    '        }',
    '    }',
    '    int full = 1 << n;',
    '    for (int s = 0; s < full; s++)',
    '    {',
    '        if ((s & (s << 1)) == 0)',
    '            st[++cnt] = s;',
    '    }',
    '    dp[0][1] = 1;',
    '    for (int i = 1; i <= m; i++)',
    '    {',
    '        for (int j = 1; j <= cnt; j++)',
    '        {',
    '            if ((st[j] & g[i]) != st[j])',
    '                continue;',
    '            for (int k = 1; k <= cnt; k++)',
    '            {',
    '                if ((st[j] & st[k]) == 0)',
    '                    dp[i][j] = (dp[i][j] + dp[i - 1][k]) % Mod;',
    '            }',
    '        }',
    '    }',
    '    int ans = 0;',
    '    for (int j = 1; j <= cnt; j++)',
    '        ans = (ans + dp[m][j]) % Mod;',
    "    cout << ans << '\\n';",
    '    return 0;',
    '}',
]
P2704_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 100',
    'using namespace std;',
    'int g[Maxn + 5], st[65], num[65], cnt;',
    'int dp[2][65][65];',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int n, m;',
    '    cin >> n >> m;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        string s;',
    '        cin >> s;',
    '        for (int j = 0; j < m; j++)',
    "            g[i] = (g[i] << 1) | (s[j] == 'P');",
    '    }',
    '    int full = 1 << m;',
    '    for (int s = 0; s < full; s++)',
    '    {',
    '        if ((s & (s << 1)) || (s & (s << 2)))',
    '            continue;',
    '        st[++cnt] = s;',
    '        num[cnt] = __builtin_popcount(s);',
    '    }',
    '    int ans = 0;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        int cur = i & 1, pre = cur ^ 1;',
    '        memset(dp[cur], 0, sizeof(dp[cur]));',
    '        for (int a = 1; a <= cnt; a++)',
    '        {',
    '            if ((st[a] & g[i]) != st[a])',
    '                continue;',
    '            for (int b = 1; b <= cnt; b++)',
    '            {',
    '                if (st[a] & st[b])',
    '                    continue;',
    '                int best = 0;',
    '                for (int c = 1; c <= cnt; c++)',
    '                {',
    '                    if ((st[a] & st[c]) || (st[b] & st[c]))',
    '                        continue;',
    '                    best = max(best, dp[pre][b][c]);',
    '                }',
    '                dp[cur][a][b] = best + num[a];',
    '                ans = max(ans, dp[cur][a][b]);',
    '            }',
    '        }',
    '    }',
    "    cout << ans << '\\n';",
    '    return 0;',
    '}',
]
POJ2411_CODE = [
    '#include <bits/stdc++.h>',
    'using namespace std;',
    'typedef long long ll;',
    'll dp[2][2048];',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int n, m;',
    '    while (cin >> n >> m && (n || m))',
    '    {',
    '        if (n * m % 2 == 1)',
    '        {',
    "            cout << 0 << '\\n';",
    '            continue;',
    '        }',
    '        int full = 1 << m;',
    '        int cur = 0;',
    '        memset(dp[cur], 0, sizeof(dp[cur]));',
    '        dp[cur][full - 1] = 1;',
    '        for (int i = 0; i < n; i++)',
    '        {',
    '            for (int j = 0; j < m; j++)',
    '            {',
    '                cur ^= 1;',
    '                memset(dp[cur], 0, sizeof(dp[cur]));',
    '                for (int s = 0; s < full; s++)',
    '                {',
    '                    ll v = dp[cur ^ 1][s];',
    '                    if (!v)',
    '                        continue;',
    '                    if (s & (1 << j))',
    '                    {',
    '                        dp[cur][s ^ (1 << j)] += v;',
    '                        if (j > 0 && !(s & (1 << (j - 1))))',
    '                            dp[cur][s | (1 << (j - 1))] += v;',
    '                    }',
    '                    else',
    '                        dp[cur][s | (1 << j)] += v;',
    '                }',
    '            }',
    '        }',
    "        cout << dp[cur][full - 1] << '\\n';",
    '    }',
    '    return 0;',
    '}',
]
assert len(P1879_CODE) == 47, len(P1879_CODE)
assert len(P2704_CODE) == 54, len(P2704_CODE)
assert len(POJ2411_CODE) == 46, len(POJ2411_CODE)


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
