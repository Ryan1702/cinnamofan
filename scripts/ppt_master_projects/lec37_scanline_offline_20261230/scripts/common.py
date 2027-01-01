"""Shared constants, verified C++17 code arrays, and geometric sweep helpers for Lecture 37."""

from __future__ import annotations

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
TOTAL = 47
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 37 讲"

P5490_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "struct line",
    "{",
    "    ll x, y1, y2;",
    "    int tag;",
    "} e[Maxn + 5];",
    "ll raw[Maxn + 5];",
    "int cnt[Maxn << 2];",
    "ll len[Maxn << 2];",
    "bool cmp(const line &a, const line &b)",
    "{",
    "    if (a.x != b.x)",
    "        return a.x < b.x;",
    "    return a.tag > b.tag;",
    "}",
    "void pushup(int u, int l, int r)",
    "{",
    "    if (cnt[u] > 0)",
    "        len[u] = raw[r + 1] - raw[l];",
    "    else if (l == r)",
    "        len[u] = 0;",
    "    else",
    "        len[u] = len[u << 1] + len[u << 1 | 1];",
    "}",
    "void update(int u, int l, int r, int L, int R, int val)",
    "{",
    "    if (L <= l && r <= R)",
    "    {",
    "        cnt[u] += val;",
    "        pushup(u, l, r);",
    "        return;",
    "    }",
    "    int mid = (l + r) >> 1;",
    "    if (L <= mid)",
    "        update(u << 1, l, mid, L, R, val);",
    "    if (R > mid)",
    "        update(u << 1 | 1, mid + 1, r, L, R, val);",
    "    pushup(u, l, r);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, ec = 0, yc = 0;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll x1, yy1, x2, y2;",
    "        cin >> x1 >> yy1 >> x2 >> y2;",
    "        e[++ec] = {x1, yy1, y2, 1};",
    "        e[++ec] = {x2, yy1, y2, -1};",
    "        raw[++yc] = yy1;",
    "        raw[++yc] = y2;",
    "    }",
    "    sort(raw + 1, raw + yc + 1);",
    "    int m = unique(raw + 1, raw + yc + 1) - (raw + 1);",
    "    sort(e + 1, e + ec + 1, cmp);",
    "    ll ans = 0;",
    "    for (int i = 1; i < ec; i++)",
    "    {",
    "        int l = lower_bound(raw + 1, raw + m + 1, e[i].y1) - raw;",
    "        int r = lower_bound(raw + 1, raw + m + 1, e[i].y2) - raw - 1;",
    "        if (l <= r)",
    "            update(1, 1, m - 1, l, r, e[i].tag);",
    "        ans += len[1] * (e[i + 1].x - e[i].x);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]
P1856_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10000",
    "using namespace std;",
    "typedef long long ll;",
    "struct line",
    "{",
    "    int x, y1, y2, tag;",
    "} e[Maxn + 5];",
    "int raw[Maxn + 5];",
    "int cnt[Maxn << 2], len[Maxn << 2], seg[Maxn << 2];",
    "bool lc[Maxn << 2], rc[Maxn << 2];",
    "bool cmp(const line &a, const line &b)",
    "{",
    "    if (a.x != b.x)",
    "        return a.x < b.x;",
    "    return a.tag > b.tag;",
    "}",
    "void pushup(int u, int l, int r)",
    "{",
    "    if (cnt[u] > 0)",
    "    {",
    "        len[u] = raw[r + 1] - raw[l];",
    "        seg[u] = 1;",
    "        lc[u] = rc[u] = true;",
    "    }",
    "    else if (l == r)",
    "    {",
    "        len[u] = seg[u] = 0;",
    "        lc[u] = rc[u] = false;",
    "    }",
    "    else",
    "    {",
    "        int ls = u << 1, rs = u << 1 | 1;",
    "        len[u] = len[ls] + len[rs];",
    "        seg[u] = seg[ls] + seg[rs] - (rc[ls] && lc[rs] ? 1 : 0);",
    "        lc[u] = lc[ls];",
    "        rc[u] = rc[rs];",
    "    }",
    "}",
    "void update(int u, int l, int r, int L, int R, int val)",
    "{",
    "    if (L <= l && r <= R)",
    "    {",
    "        cnt[u] += val;",
    "        pushup(u, l, r);",
    "        return;",
    "    }",
    "    int mid = (l + r) >> 1;",
    "    if (L <= mid)",
    "        update(u << 1, l, mid, L, R, val);",
    "    if (R > mid)",
    "        update(u << 1 | 1, mid + 1, r, L, R, val);",
    "    pushup(u, l, r);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, ec = 0, yc = 0;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int x1, yy1, x2, y2;",
    "        cin >> x1 >> yy1 >> x2 >> y2;",
    "        e[++ec] = {x1, yy1, y2, 1};",
    "        e[++ec] = {x2, yy1, y2, -1};",
    "        raw[++yc] = yy1;",
    "        raw[++yc] = y2;",
    "    }",
    "    sort(raw + 1, raw + yc + 1);",
    "    int m = unique(raw + 1, raw + yc + 1) - (raw + 1);",
    "    sort(e + 1, e + ec + 1, cmp);",
    "    ll ans = 0;",
    "    int lastLen = 0;",
    "    for (int i = 1; i <= ec; i++)",
    "    {",
    "        int l = lower_bound(raw + 1, raw + m + 1, e[i].y1) - raw;",
    "        int r = lower_bound(raw + 1, raw + m + 1, e[i].y2) - raw - 1;",
    "        if (l <= r)",
    "            update(1, 1, m - 1, l, r, e[i].tag);",
    "        ans += abs(len[1] - lastLen);",
    "        lastLen = len[1];",
    "        if (i < ec)",
    "            ans += 2LL * seg[1] * (e[i + 1].x - e[i].x);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]
P2163_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 500000",
    "using namespace std;",
    "struct event",
    "{",
    "    int x, y, type, id, sgn;",
    "} ev[Maxn * 5 + 5];",
    "int raw[Maxn * 5 + 5], tr[Maxn * 5 + 5], ans[Maxn + 5];",
    "int m;",
    "bool cmp(const event &a, const event &b)",
    "{",
    "    if (a.x != b.x)",
    "        return a.x < b.x;",
    "    return a.type < b.type;",
    "}",
    "int lowbit(int x)",
    "{",
    "    return x & (-x);",
    "}",
    "void add(int p, int v)",
    "{",
    "    for (; p <= m; p += lowbit(p))",
    "        tr[p] += v;",
    "}",
    "int ask(int p)",
    "{",
    "    int ret = 0;",
    "    for (; p > 0; p -= lowbit(p))",
    "        ret += tr[p];",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, q, ec = 0, yc = 0;",
    "    cin >> n >> q;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int x, y;",
    "        cin >> x >> y;",
    "        ev[++ec] = {x, y, 0, 0, 1};",
    "        raw[++yc] = y;",
    "    }",
    "    for (int i = 1; i <= q; i++)",
    "    {",
    "        int a, b, c, d;",
    "        cin >> a >> b >> c >> d;",
    "        ev[++ec] = {c, d, 1, i, 1};",
    "        ev[++ec] = {a - 1, d, 1, i, -1};",
    "        ev[++ec] = {c, b - 1, 1, i, -1};",
    "        ev[++ec] = {a - 1, b - 1, 1, i, 1};",
    "        raw[++yc] = d;",
    "        raw[++yc] = b - 1;",
    "    }",
    "    sort(raw + 1, raw + yc + 1);",
    "    m = unique(raw + 1, raw + yc + 1) - (raw + 1);",
    "    sort(ev + 1, ev + ec + 1, cmp);",
    "    for (int i = 1; i <= ec; i++)",
    "    {",
    "        int pos = lower_bound(raw + 1, raw + m + 1, ev[i].y) - raw;",
    "        if (ev[i].type == 0)",
    "            add(pos, 1);",
    "        else",
    "            ans[ev[i].id] += ev[i].sgn * ask(pos);",
    "    }",
    "    for (int i = 1; i <= q; i++)",
    "        cout << ans[i] << '\\n';",
    "    return 0;",
    "}",
]
assert len(P5490_CODE) == 72, len(P5490_CODE)
assert len(P1856_CODE) == 88, len(P1856_CODE)
assert len(P2163_CODE) == 70, len(P2163_CODE)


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


def draw_p5490_plane(
    g: Group,
    ox: float,
    oy: float,
    pw: float,
    ph: float,
    *,
    sweep_x: Optional[float] = None,
    shade_strip: Optional[tuple[float, float]] = None,
    show_cover_bar: bool = False,
    cover_y: Optional[tuple[float, float]] = None,
    label_size: float = 16.0,
) -> None:
    """Draw exact P5490 sample: R1=[100,100,200,200], R2=[150,150,250,255]."""
    xmin, xmax, ymin, ymax = 70.0, 280.0, 70.0, 285.0

    def sx(x: float) -> float:
        return ox + (x - xmin) / (xmax - xmin) * pw

    def sy(y: float) -> float:
        return oy + (ymax - y) / (ymax - ymin) * ph

    # Grid & axes
    for xv in (100, 150, 200, 250):
        g.line(sx(xv), oy, sx(xv), oy + ph, stroke="#EBF2FA", stroke_width=1.0)
    for yv in (100, 150, 200, 255):
        g.line(ox, sy(yv), ox + pw, sy(yv), stroke="#EBF2FA", stroke_width=1.0)
    g.line(ox, oy + ph, ox + pw + 8, oy + ph, stroke=C.TEXT_SUB, stroke_width=1.8, marker_end="arrow", marker_size="med")
    g.line(ox, oy + ph, ox, oy - 8, stroke=C.TEXT_SUB, stroke_width=1.8, marker_end="arrow", marker_size="med")

    # Optional shaded area strip
    if shade_strip is not None:
        a, b = shade_strip
        if cover_y is not None:
            ya, yb = cover_y
            g.rect(sx(a), sy(yb), sx(b) - sx(a), sy(ya) - sy(yb), fill="#A7F3D0", stroke="none", fill_opacity=0.55)

    # Rectangles
    g.rect(sx(100), sy(200), sx(200) - sx(100), sy(100) - sy(200), fill="#4A90E2", stroke="#2563EB", stroke_width=2.0, fill_opacity=0.18)
    g.rect(sx(150), sy(255), sx(250) - sx(150), sy(150) - sy(255), fill="#8B5CF6", stroke="#6D28D9", stroke_width=2.0, fill_opacity=0.18)

    # Sweep line
    if sweep_x is not None:
        g.line(sx(sweep_x), oy - 2, sx(sweep_x), oy + ph, stroke="#E86CA0", stroke_width=2.8, dash="6,4")
        if show_cover_bar and cover_y is not None:
            ya, yb = cover_y
            g.line(sx(sweep_x), sy(ya), sx(sweep_x), sy(yb), stroke="#10B981", stroke_width=6.0)

    # Axis ticks
    for xv in (100, 150, 200, 250):
        C.add_rich_text_in(g, sx(xv) - 24, oy + ph + 6, 48, str(xv), size=label_size, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
    for yv in (100, 150, 200, 255):
        C.add_rich_text_in(g, ox - 48, sy(yv) - 10, 42, str(yv), size=label_size, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="end", leading=1.0)
