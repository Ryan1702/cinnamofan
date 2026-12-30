"""Shared constants, verified C++17 code arrays, and diagram helpers for Lecture 46."""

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
TOTAL = 34
FOOTER_LABEL = 'CinnamoFan · C++ 算法竞赛课程 · 第 46 讲'

P1297_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 10000000',
    'using namespace std;',
    'typedef long long ll;',
    'int a[Maxn + 5];',
    'int main()',
    '{',
    '    int n, A, B, C;',
    '    scanf("%d%d%d%d%d", &n, &A, &B, &C, &a[1]);',
    '    for (int i = 2; i <= n; i++)',
    '        a[i] = ((ll)a[i - 1] * A + B) % 100000001;',
    '    for (int i = 1; i <= n; i++)',
    '        a[i] = a[i] % C + 1;',
    '    double ans = 0.0;',
    '    for (int i = 1; i <= n; i++)',
    '    {',
    '        int pre = (i == 1 ? n : i - 1);',
    '        ans += 1.0 / max(a[i], a[pre]);',
    '    }',
    '    printf("%.3f\\n", ans);',
    '    return 0;',
    '}',
]
assert len(P1297_CODE) == 22, len(P1297_CODE)

P4550_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 10000',
    'using namespace std;',
    'double f[Maxn + 5], g[Maxn + 5];',
    'int main()',
    '{',
    '    int n;',
    '    scanf("%d", &n);',
    '    f[n] = 0.0;',
    '    g[n] = 0.0;',
    '    for (int i = n - 1; i >= 0; i--)',
    '    {',
    '        double p = (double)n / (n - i);',
    '        f[i] = f[i + 1] + p;',
    '        g[i] = g[i + 1] + f[i + 1]',
    '            + (double)i / (n - i) * f[i] + p;',
    '    }',
    '    printf("%.2f\\n", g[0]);',
    '    return 0;',
    '}',
]
assert len(P4550_CODE) == 20, len(P4550_CODE)

P1850_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 2000',
    '#define Maxv 300',
    '#define INF 0x3f3f3f3f',
    'using namespace std;',
    'int c[Maxn + 5], d[Maxn + 5];',
    'int dis[Maxv + 5][Maxv + 5];',
    'double k[Maxn + 5], dp[2][Maxn + 5][2];',
    'int main()',
    '{',
    '    int n, m, v, e;',
    '    scanf("%d%d%d%d", &n, &m, &v, &e);',
    '    for (int i = 1; i <= n; i++)',
    '        scanf("%d", &c[i]);',
    '    for (int i = 1; i <= n; i++)',
    '        scanf("%d", &d[i]);',
    '    for (int i = 1; i <= n; i++)',
    '        scanf("%lf", &k[i]);',
    '    memset(dis, 0x3f, sizeof(dis));',
    '    for (int i = 1; i <= v; i++)',
    '        dis[i][i] = 0;',
    '    for (int i = 1; i <= e; i++)',
    '    {',
    '        int x, y, z;',
    '        scanf("%d%d%d", &x, &y, &z);',
    '        dis[x][y] = min(dis[x][y], z);',
    '        dis[y][x] = min(dis[y][x], z);',
    '    }',
    '    for (int t = 1; t <= v; t++)',
    '        for (int i = 1; i <= v; i++)',
    '            for (int j = 1; j <= v; j++)',
    '                if (dis[i][t] + dis[t][j] < dis[i][j])',
    '                    dis[i][j] = dis[i][t] + dis[t][j];',
    '    for (int j = 0; j <= m; j++)',
    '        dp[1][j][0] = dp[1][j][1] = 1e18;',
    '    dp[1][0][0] = 0.0;',
    '    if (m >= 1)',
    '        dp[1][1][1] = 0.0;',
    '    for (int i = 2; i <= n; i++)',
    '    {',
    '        int cur = i & 1, pre = cur ^ 1;',
    '        int lim = min(i, m);',
    '        double p = k[i - 1], q = k[i];',
    '        int c0 = c[i - 1], d0 = d[i - 1];',
    '        int c1 = c[i], d1 = d[i];',
    '        for (int j = 0; j <= m; j++)',
    '            dp[cur][j][0] = dp[cur][j][1] = 1e18;',
    '        for (int j = 0; j <= lim; j++)',
    '        {',
    '            double v00 = dp[pre][j][0] + dis[c0][c1];',
    '            double v10 = dp[pre][j][1] + p * dis[d0][c1]',
    '                + (1.0 - p) * dis[c0][c1];',
    '            dp[cur][j][0] = min(v00, v10);',
    '            if (j >= 1)',
    '            {',
    '                double v01 = dp[pre][j - 1][0]',
    '                    + q * dis[c0][d1] + (1.0 - q) * dis[c0][c1];',
    '                double v11 = dp[pre][j - 1][1]',
    '                    + p * q * dis[d0][d1]',
    '                    + p * (1.0 - q) * dis[d0][c1]',
    '                    + (1.0 - p) * q * dis[c0][d1]',
    '                    + (1.0 - p) * (1.0 - q) * dis[c0][c1];',
    '                dp[cur][j][1] = min(v01, v11);',
    '            }',
    '        }',
    '    }',
    '    double ans = 1e18;',
    '    int last = n & 1;',
    '    for (int j = 0; j <= m; j++)',
    '        ans = min(ans, min(dp[last][j][0], dp[last][j][1]));',
    '    printf("%.2f\\n", ans);',
    '    return 0;',
    '}',
]
assert len(P1850_CODE) == 73, len(P1850_CODE)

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
