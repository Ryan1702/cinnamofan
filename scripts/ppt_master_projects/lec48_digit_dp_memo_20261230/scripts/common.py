"""Shared constants, verified C++17 code arrays, and diagram helpers for Lecture 48."""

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
TOTAL = 36
FOOTER_LABEL = 'CinnamoFan · C++ 算法竞赛课程 · 第 48 讲'

P2602_CODE = [
    '#include <bits/stdc++.h>',
    'using namespace std;',
    'typedef long long ll;',
    'int dig[15], len;',
    'll dp[15][15];',
    'll dfs(int pos, int cnt, int tar, int lim, int lead)',
    '{',
    '    if (pos == 0)',
    '        return cnt;',
    '    if (!lim && !lead && dp[pos][cnt] != -1)',
    '        return dp[pos][cnt];',
    '    int up = lim ? dig[pos] : 9;',
    '    ll ret = 0;',
    '    for (int d = 0; d <= up; d++)',
    '    {',
    '        int nlead = lead && (d == 0);',
    '        int ncnt = cnt;',
    '        if (!nlead && d == tar)',
    '            ncnt++;',
    '        ret += dfs(pos - 1, ncnt, tar, lim && (d == up), nlead);',
    '    }',
    '    if (!lim && !lead)',
    '        dp[pos][cnt] = ret;',
    '    return ret;',
    '}',
    'll solve(ll x, int tar)',
    '{',
    '    if (x <= 0)',
    '        return 0;',
    '    len = 0;',
    '    while (x > 0)',
    '    {',
    '        dig[++len] = x % 10;',
    '        x /= 10;',
    '    }',
    '    memset(dp, -1, sizeof(dp));',
    '    return dfs(len, 0, tar, 1, 1);',
    '}',
    'int main()',
    '{',
    '    ll l, r;',
    '    cin >> l >> r;',
    '    for (int d = 0; d <= 9; d++)',
    '    {',
    '        if (d > 0)',
    "            cout << ' ';",
    '        cout << solve(r, d) - solve(l - 1, d);',
    '    }',
    "    cout << '\\n';",
    '    return 0;',
    '}',
]
assert len(P2602_CODE) == 51, len(P2602_CODE)

P2657_CODE = [
    '#include <bits/stdc++.h>',
    'using namespace std;',
    'typedef long long ll;',
    'int dig[15], len;',
    'll dp[15][15];',
    'll dfs(int pos, int pre, int lim, int lead)',
    '{',
    '    if (pos == 0)',
    '        return lead ? 0 : 1;',
    '    if (!lim && !lead && dp[pos][pre] != -1)',
    '        return dp[pos][pre];',
    '    int up = lim ? dig[pos] : 9;',
    '    ll ret = 0;',
    '    for (int d = 0; d <= up; d++)',
    '    {',
    '        if (!lead && abs(d - pre) < 2)',
    '            continue;',
    '        int nlead = lead && (d == 0);',
    '        ret += dfs(pos - 1, d, lim && (d == up), nlead);',
    '    }',
    '    if (!lim && !lead)',
    '        dp[pos][pre] = ret;',
    '    return ret;',
    '}',
    'll solve(ll x)',
    '{',
    '    if (x <= 0)',
    '        return 0;',
    '    len = 0;',
    '    while (x > 0)',
    '    {',
    '        dig[++len] = x % 10;',
    '        x /= 10;',
    '    }',
    '    return dfs(len, 0, 1, 1);',
    '}',
    'int main()',
    '{',
    '    memset(dp, -1, sizeof(dp));',
    '    ll l, r;',
    '    cin >> l >> r;',
    "    cout << solve(r) - solve(l - 1) << '\\n';",
    '    return 0;',
    '}',
]
assert len(P2657_CODE) == 44, len(P2657_CODE)

P4124_CODE = [
    '#include <bits/stdc++.h>',
    'using namespace std;',
    'typedef long long ll;',
    'int dig[15];',
    'll dp[15][11][11][2][2][2];',
    'll dfs(int pos, int p1, int p2, int tri,',
    '    int h4, int h8, int lim)',
    '{',
    '    if (h4 && h8)',
    '        return 0;',
    '    if (pos == 0)',
    '        return tri;',
    '    if (!lim && dp[pos][p1][p2][tri][h4][h8] != -1)',
    '        return dp[pos][p1][p2][tri][h4][h8];',
    '    int up = lim ? dig[pos] : 9;',
    '    int low = (pos == 11 ? 1 : 0);',
    '    ll ret = 0;',
    '    for (int d = low; d <= up; d++)',
    '    {',
    '        int ntri = tri || (d == p1 && d == p2);',
    '        int n4 = h4 || (d == 4), n8 = h8 || (d == 8);',
    '        ret += dfs(pos - 1, p2, d, ntri,',
    '            n4, n8, lim && (d == up));',
    '    }',
    '    if (!lim)',
    '        dp[pos][p1][p2][tri][h4][h8] = ret;',
    '    return ret;',
    '}',
    'll solve(ll x)',
    '{',
    '    if (x < 10000000000LL)',
    '        return 0;',
    '    for (int i = 1; i <= 11; i++)',
    '    {',
    '        dig[i] = x % 10;',
    '        x /= 10;',
    '    }',
    '    return dfs(11, 10, 10, 0, 0, 0, 1);',
    '}',
    'int main()',
    '{',
    '    memset(dp, -1, sizeof(dp));',
    '    ll l, r;',
    '    cin >> l >> r;',
    "    cout << solve(r) - solve(l - 1) << '\\n';",
    '    return 0;',
    '}',
]
assert len(P4124_CODE) == 47, len(P4124_CODE)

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
