"""Shared constants, verified C++17 code arrays, and diagram helpers for Lecture 49."""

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
TOTAL = 37
FOOTER_LABEL = 'CinnamoFan · C++ 算法竞赛课程 · 第 49 讲'

P3807_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 100000',
    'using namespace std;',
    'typedef long long ll;',
    'll fac[Maxn + 5], inv[Maxn + 5];',
    'll qpow(ll a, ll b, ll mod)',
    '{',
    '    ll ret = 1 % mod;',
    '    a %= mod;',
    '    while (b > 0)',
    '    {',
    '        if (b & 1)',
    '            ret = ret * a % mod;',
    '        a = a * a % mod;',
    '        b >>= 1;',
    '    }',
    '    return ret;',
    '}',
    'void init(int p)',
    '{',
    '    fac[0] = 1;',
    '    for (int i = 1; i < p; i++)',
    '        fac[i] = fac[i - 1] * i % p;',
    '    inv[p - 1] = qpow(fac[p - 1], p - 2, p);',
    '    for (int i = p - 2; i >= 0; i--)',
    '        inv[i] = inv[i + 1] * (i + 1) % p;',
    '}',
    'll C(ll n, ll m, ll p)',
    '{',
    '    if (m < 0 || m > n)',
    '        return 0;',
    '    return fac[n] * inv[m] % p * inv[n - m] % p;',
    '}',
    'll lucas(ll n, ll m, ll p)',
    '{',
    '    if (m == 0)',
    '        return 1;',
    '    if (n < m)',
    '        return 0;',
    '    return C(n % p, m % p, p) * lucas(n / p, m / p, p) % p;',
    '}',
    'int main()',
    '{',
    '    ios::sync_with_stdio(false);',
    '    cin.tie(0);',
    '    int T;',
    '    cin >> T;',
    '    while (T--)',
    '    {',
    '        ll n, m, p;',
    '        cin >> n >> m >> p;',
    '        init(p);',
    "        cout << lucas(n + m, n, p) << '\\n';",
    '    }',
    '    return 0;',
    '}',
]
assert len(P3807_CODE) == 56, len(P3807_CODE)

P1641_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 2000000',
    '#define Mod 20100403',
    'using namespace std;',
    'typedef long long ll;',
    'll fac[Maxn + 5], inv[Maxn + 5];',
    'll qpow(ll a, ll b)',
    '{',
    '    ll ret = 1;',
    '    a %= Mod;',
    '    while (b > 0)',
    '    {',
    '        if (b & 1)',
    '            ret = ret * a % Mod;',
    '        a = a * a % Mod;',
    '        b >>= 1;',
    '    }',
    '    return ret;',
    '}',
    'void init(int n)',
    '{',
    '    fac[0] = 1;',
    '    for (int i = 1; i <= n; i++)',
    '        fac[i] = fac[i - 1] * i % Mod;',
    '    inv[n] = qpow(fac[n], Mod - 2);',
    '    for (int i = n - 1; i >= 0; i--)',
    '        inv[i] = inv[i + 1] * (i + 1) % Mod;',
    '}',
    'll C(int n, int m)',
    '{',
    '    if (m < 0 || m > n)',
    '        return 0;',
    '    return fac[n] * inv[m] % Mod * inv[n - m] % Mod;',
    '}',
    'int main()',
    '{',
    '    int n, m;',
    '    cin >> n >> m;',
    '    init(n + m);',
    '    ll ans = (C(n + m, m) - C(n + m, m - 1) + Mod) % Mod;',
    "    cout << ans << '\\n';",
    '    return 0;',
    '}',
]
assert len(P1641_CODE) == 43, len(P1641_CODE)

STIRLING2_CODE = [
    '#include <bits/stdc++.h>',
    '#define Maxn 1000000',
    '#define Mod 1000000007',
    'using namespace std;',
    'typedef long long ll;',
    'll fac[Maxn + 5], inv[Maxn + 5];',
    'll qpow(ll a, ll b)',
    '{',
    '    ll ret = 1;',
    '    a %= Mod;',
    '    while (b > 0)',
    '    {',
    '        if (b & 1)',
    '            ret = ret * a % Mod;',
    '        a = a * a % Mod;',
    '        b >>= 1;',
    '    }',
    '    return ret;',
    '}',
    'void init(int n)',
    '{',
    '    fac[0] = 1;',
    '    for (int i = 1; i <= n; i++)',
    '        fac[i] = fac[i - 1] * i % Mod;',
    '    inv[n] = qpow(fac[n], Mod - 2);',
    '    for (int i = n - 1; i >= 0; i--)',
    '        inv[i] = inv[i + 1] * (i + 1) % Mod;',
    '}',
    'll stirling2(ll n, int k)',
    '{',
    '    if (k < 0 || k > n)',
    '        return 0;',
    '    if (k == 0)',
    '        return n == 0 ? 1 : 0;',
    '    ll ans = 0;',
    '    for (int j = 0; j <= k; j++)',
    '    {',
    '        ll term = qpow(j, n) * inv[j] % Mod * inv[k - j] % Mod;',
    '        if ((k - j) & 1)',
    '            ans = (ans - term + Mod) % Mod;',
    '        else',
    '            ans = (ans + term) % Mod;',
    '    }',
    '    return ans;',
    '}',
    'int main()',
    '{',
    '    ll n;',
    '    int k;',
    '    cin >> n >> k;',
    '    init(k);',
    "    cout << stirling2(n, k) << '\\n';",
    '    return 0;',
    '}',
]
assert len(STIRLING2_CODE) == 54, len(STIRLING2_CODE)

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
