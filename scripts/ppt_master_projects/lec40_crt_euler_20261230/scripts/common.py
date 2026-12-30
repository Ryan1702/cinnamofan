"""Shared constants, verified C++17 code arrays, and number theory diagram helpers for Lecture 40."""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Optional

PROJ = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = PROJ.parent
if str(PROJECTS_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECTS_ROOT))

import cinnamo_svg as C  # noqa: E402
from svg_slide import Group, Slide  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 26
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 40 讲"

P1495_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10",
    "using namespace std;",
    "typedef long long ll;",
    "ll yu[Maxn + 5], m[Maxn + 5], s[Maxn + 5];",
    "ll exgcd(ll a, ll b, ll &x, ll &y)",
    "{",
    "    if (b == 0)",
    "    {",
    "        x = 1;",
    "        y = 0;",
    "        return a;",
    "    }",
    "    ll d = exgcd(b, a % b, x, y);",
    "    x -= a / b * y;",
    "    swap(x, y);",
    "    return d;",
    "}",
    "ll inv(ll a, ll b)",
    "{",
    "    ll x, y;",
    "    exgcd(a, b, x, y);",
    "    return (x % b + b) % b;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    ll prod = 1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> m[i] >> yu[i];",
    "        prod *= m[i];",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        s[i] = inv(prod / m[i], m[i]);",
    "    ll ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        ans = (ans + (__int128)yu[i] * s[i] % prod * (prod / m[i])) % prod;",
    "    cout << (ans % prod + prod) % prod << '\\n';",
    "    return 0;",
    "}",
]
P4777_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll exgcd(ll a, ll b, ll &x, ll &y)",
    "{",
    "    if (b == 0)",
    "    {",
    "        x = 1;",
    "        y = 0;",
    "        return a;",
    "    }",
    "    ll d = exgcd(b, a % b, x, y);",
    "    x -= a / b * y;",
    "    swap(x, y);",
    "    return d;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    ll ans = 0, mod = 1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll m, r;",
    "        cin >> m >> r;",
    "        ll c = ((r - ans) % m + m) % m;",
    "        ll k1, k2;",
    "        ll g = exgcd(mod, m, k1, k2);",
    "        if (c % g != 0)",
    "        {",
    "            cout << -1 << '\\n';",
    "            return 0;",
    "        }",
    "        ll step = m / g;",
    "        k1 = (ll)((__int128)k1 * (c / g) % step);",
    "        k1 = (k1 % step + step) % step;",
    "        ans += k1 * mod;",
    "        mod = mod / g * m;",
    "        ans = (ans % mod + mod) % mod;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]
P5091_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll getPhi(ll m)",
    "{",
    "    ll ret = m;",
    "    for (ll i = 2; i * i <= m; i++)",
    "    {",
    "        if (m % i == 0)",
    "        {",
    "            ret = ret / i * (i - 1);",
    "            while (m % i == 0)",
    "                m /= i;",
    "        }",
    "    }",
    "    if (m > 1)",
    "        ret = ret / m * (m - 1);",
    "    return ret;",
    "}",
    "ll qpow(ll a, ll b, ll m)",
    "{",
    "    ll ret = 1 % m;",
    "    a %= m;",
    "    while (b > 0)",
    "    {",
    "        if (b & 1)",
    "            ret = (ll)((__int128)ret * a % m);",
    "        a = (ll)((__int128)a * a % m);",
    "        b >>= 1;",
    "    }",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    ll a, m;",
    "    string s;",
    "    cin >> a >> m >> s;",
    "    ll phi = getPhi(m);",
    "    ll b = 0;",
    "    bool big = false;",
    "    for (int i = 0; i < (int)s.size(); i++)",
    "    {",
    "        b = b * 10 + (s[i] - '0');",
    "        if (b >= phi)",
    "        {",
    "            big = true;",
    "            b %= phi;",
    "        }",
    "    }",
    "    if (big)",
    "        b += phi;",
    "    cout << qpow(a, b, m) << '\\n';",
    "    return 0;",
    "}",
]
assert len(P1495_CODE) == 44, len(P1495_CODE)
assert len(P4777_CODE) == 45, len(P4777_CODE)
assert len(P5091_CODE) == 56, len(P5091_CODE)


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


def draw_rho_diagram(g: Group, ox: float, oy: float, *, compact: bool = False) -> None:
    """Draw the classic rho-shaped (tadpole) cycle diagram for Extended Euler's Theorem: 2^k mod 12."""
    # Tail: 1 -> 2 -> 4 (entry to cycle)
    # 2-node cycle: 4 -> 8 -> 4 (length = 2 divides phi(12) = 4)
    r = 21.0 if compact else 24.0
    if compact:
        cy = oy + 90
        pts = {
            "a0": (ox + 40, cy, "1", "slate"),
            "a1": (ox + 128, cy, "2", "pink"),
            "a2": (ox + 218, cy, "4", "mint"),
            "a3": (ox + 332, cy, "8", "sky"),
        }
        q_off = 74.0
    else:
        cy = oy + 126
        pts = {
            "a0": (ox + 46, cy, "1", "slate"),
            "a1": (ox + 148, cy, "2", "pink"),
            "a2": (ox + 256, cy, "4", "mint"),
            "a3": (ox + 408, cy, "8", "sky"),
        }
        q_off = 84.0
    # Tail straight arrows: 1 -> 2 -> 4
    for u, v, col in [("a0", "a1", "#94A3B8"), ("a1", "a2", "#E86CA0")]:
        x1, y1, _, _ = pts[u]
        x2, y2, _, _ = pts[v]
        C.add_arrow_in(g, x1 + r + 1, y1, x2 - r - 4, y2, color=col, width=2.6)
    # 2-node cycle curved arrows: 4 -> 8 (top) and 8 -> 4 (bottom)
    x2, y2, _, _ = pts["a2"]
    x3, y3, _, _ = pts["a3"]
    mx = (x2 + x3) / 2.0
    pad_x = r * 0.56
    pad_y = r * 0.84
    g.path(
        f"M {x2 + pad_x:.1f},{y2 - pad_y:.1f} Q {mx:.1f},{cy - q_off:.1f} {x3 - pad_x - 2:.1f},{y3 - pad_y - 2:.1f}",
        fill="none", stroke="#4A90E2", stroke_width=2.6, marker_end="arrow", marker_size="med",
    )
    g.path(
        f"M {x3 - pad_x:.1f},{y3 + pad_y:.1f} Q {mx:.1f},{cy + q_off:.1f} {x2 + pad_x + 2:.1f},{y2 + pad_y + 2:.1f}",
        fill="none", stroke="#10B981", stroke_width=2.6, marker_end="arrow", marker_size="med",
    )
    for _, (cx, ncy, lbl, tn) in pts.items():
        C.add_graph_node_in(g, cx, ncy, r, lbl, tone=tn, size=17.0 if compact else 18.5)
    # Annotations
    if not compact:
        pill_tag(g, (pts["a0"][0] + pts["a1"][0]) / 2.0, oy + 68, 168, 28, "柄部（未进环）", tone="pink", size=16.0)
        pill_tag(g, mx, oy + 28, 212, 28, "环长 2 | φ(12)=4", tone="mint", size=16.0)
        C.add_rich_text_in(g, pts["a0"][0] - 36, oy + 196, 72, "k=0", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
        C.add_rich_text_in(g, pts["a1"][0] - 36, oy + 196, 72, "k=1", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
        C.add_rich_text_in(g, pts["a2"][0] - 62, oy + 196, 120, "k=2 (进环)", size=16.0, color="#047857", bold=True, align="center", leading=1.0)
        C.add_rich_text_in(g, pts["a3"][0] - 36, oy + 196, 72, "k=3", size=16.0, color="#2563EB", latin_font=C.F_CODE, align="center", leading=1.0)
