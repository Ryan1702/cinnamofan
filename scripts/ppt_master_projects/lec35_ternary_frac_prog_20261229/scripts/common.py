"""Shared constants, verified C++17 code sources, and vector plotting helpers for Lecture 35."""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Callable, Optional, Sequence, Tuple

PROJ = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = PROJ.parent
if str(PROJECTS_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECTS_ROOT))

import cinnamo_svg as C  # noqa: E402
from svg_slide import Group, Rect, Slide  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 44
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 35 讲"

# ---------------------------------------------------------------------------
# 3 Verified C++17 Programs (g++-15 -std=c++17 -O2 -Wall -Wextra -Werror)
# ---------------------------------------------------------------------------
P3382_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 15",
    "using namespace std;",
    "int n;",
    "double a[Maxn + 5];",
    "double f(double x)",
    "{",
    "    double ret = 0;",
    "    for (int i = n; i >= 0; i--)",
    "        ret = ret * x + a[i];",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    double l, r;",
    "    cin >> n >> l >> r;",
    "    for (int i = n; i >= 0; i--)",
    "        cin >> a[i];",
    "    for (int i = 1; i <= 100; i++)",
    "    {",
    "        double m1 = l + (r - l) / 3.0;",
    "        double m2 = r - (r - l) / 3.0;",
    "        if (f(m1) < f(m2))",
    "            l = m1;",
    "        else",
    "            r = m2;",
    "    }",
    "    cout << fixed << setprecision(5) << l << '\\n';",
    "    return 0;",
    "}",
]

INT_TERNARY_SNIPPET = [
    "while (r - l > 5)",
    "{",
    "    int m1 = l + (r - l) / 3;",
    "    int m2 = r - (r - l) / 3;",
    "    if (f(m1) < f(m2))",
    "        l = m1;",
    "    else",
    "        r = m2;",
    "}",
    "int ans = l;",
    "for (int i = l + 1; i <= r; i++)",
    "    if (f(i) > f(ans))",
    "        ans = i;",
]

P4377_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 250",
    "#define Maxw 1000",
    "#define INF 0x3f3f3f3f3f3f3f3f",
    "using namespace std;",
    "typedef long long ll;",
    "int n, W;",
    "ll w[Maxn + 5], t[Maxn + 5];",
    "ll dp[Maxw + 5];",
    "bool check(ll mid)",
    "{",
    "    for (int j = 0; j <= W; j++)",
    "        dp[j] = -INF;",
    "    dp[0] = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll val = 1000LL * t[i] - mid * w[i];",
    "        for (int j = W; j >= 0; j--)",
    "        {",
    "            if (dp[j] == -INF)",
    "                continue;",
    "            int nxt = (j + w[i] >= W) ? W : (int)(j + w[i]);",
    "            dp[nxt] = max(dp[nxt], dp[j] + val);",
    "        }",
    "    }",
    "    return dp[W] >= 0;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> n >> W;",
    "    ll r = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> w[i] >> t[i];",
    "        r = max(r, 1000LL * t[i] / w[i]);",
    "    }",
    "    ll l = 0;",
    "    while (l < r)",
    "    {",
    "        ll mid = (l + r + 1) >> 1;",
    "        if (check(mid))",
    "            l = mid;",
    "        else",
    "            r = mid - 1;",
    "    }",
    "    cout << l << '\\n';",
    "    return 0;",
    "}",
]

P3199_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 3000",
    "#define Maxm 10000",
    "using namespace std;",
    "int n, m;",
    "int head[Maxn + 5], to[Maxm + 5], nex[Maxm + 5], tot;",
    "double w[Maxm + 5], dis[Maxn + 5];",
    "bool vis[Maxn + 5];",
    "void init()",
    "{",
    "    memset(head, -1, sizeof(head));",
    "    tot = 0;",
    "}",
    "void add(int u, int v, double z)",
    "{",
    "    to[++tot] = v;",
    "    nex[tot] = head[u];",
    "    w[tot] = z;",
    "    head[u] = tot;",
    "}",
    "bool dfs(int u, double mid)",
    "{",
    "    vis[u] = true;",
    "    for (int i = head[u]; i != -1; i = nex[i])",
    "    {",
    "        int v = to[i];",
    "        double nw = w[i] - mid;",
    "        if (dis[v] > dis[u] + nw)",
    "        {",
    "            dis[v] = dis[u] + nw;",
    "            if (vis[v] || dfs(v, mid))",
    "                return true;",
    "        }",
    "    }",
    "    vis[u] = false;",
    "    return false;",
    "}",
    "bool check(double mid)",
    "{",
    "    memset(vis, 0, sizeof(vis));",
    "    for (int i = 1; i <= n; i++)",
    "        dis[i] = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (dfs(i, mid))",
    "            return true;",
    "    }",
    "    return false;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    init();",
    "    cin >> n >> m;",
    "    double l = 1e9, r = -1e9;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v;",
    "        double z;",
    "        cin >> u >> v >> z;",
    "        add(u, v, z);",
    "        l = min(l, z);",
    "        r = max(r, z);",
    "    }",
    "    for (int i = 1; i <= 70; i++)",
    "    {",
    "        double mid = (l + r) / 2.0;",
    "        if (check(mid))",
    "            r = mid;",
    "        else",
    "            l = mid;",
    "    }",
    "    cout << fixed << setprecision(8) << l << '\\n';",
    "    return 0;",
    "}",
]

# ---------------------------------------------------------------------------
# Slide Lifecycle Helpers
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
    """Draw a white card with badge+title header and return y of body start."""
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
    return y + 52


# ---------------------------------------------------------------------------
# Coordinate-Plot Helpers (Native SVG Vector Paths)
# ---------------------------------------------------------------------------
class PlotBox:
    """Maps mathematical coordinates (x, y) cleanly onto an SVG rectangle."""

    def __init__(
        self,
        px: float,
        py: float,
        pw: float,
        ph: float,
        xmin: float,
        xmax: float,
        ymin: float,
        ymax: float,
    ) -> None:
        self.px = px
        self.py = py
        self.pw = pw
        self.ph = ph
        self.xmin = xmin
        self.xmax = xmax
        self.ymin = ymin
        self.ymax = ymax

    def sx(self, x: float) -> float:
        return self.px + (x - self.xmin) / (self.xmax - self.xmin) * self.pw

    def sy(self, y: float) -> float:
        return self.py + (self.ymax - y) / (self.ymax - self.ymin) * self.ph

    def draw_axes(
        self,
        g: Group,
        *,
        xlabel: str = "x",
        ylabel: str = "f(x)",
        show_grid: bool = True,
        y_zero_axis: bool = False,
        x_zero_axis: bool = False,
        label_size: float = 16.0,
    ) -> None:
        if show_grid:
            for k in range(1, 5):
                gx = self.px + self.pw * k / 5.0
                g.line(gx, self.py, gx, self.py + self.ph, stroke="#EBF2FA", stroke_width=1.0)
            for k in range(1, 4):
                gy = self.py + self.ph * k / 4.0
                g.line(self.px, gy, self.px + self.pw, gy, stroke="#EBF2FA", stroke_width=1.0)
        ax_y = self.sy(0.0) if (y_zero_axis and self.ymin <= 0.0 <= self.ymax) else self.py + self.ph
        ax_x = self.sx(0.0) if (x_zero_axis and self.xmin <= 0.0 <= self.xmax) else self.px
        # X-axis & Y-axis with clean native arrowheads
        g.line(self.px - 6, ax_y, self.px + self.pw + 12, ax_y, stroke=C.TEXT_SUB, stroke_width=1.8, marker_end="arrow", marker_size="sm")
        g.line(ax_x, self.py + self.ph + 6, ax_x, self.py - 12, stroke=C.TEXT_SUB, stroke_width=1.8, marker_end="arrow", marker_size="sm")
        if xlabel:
            C.add_rich_text_in(
                g, self.px + self.pw - 18, ax_y + 8, 52, xlabel,
                size=label_size, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle",
            )
        if ylabel:
            C.add_rich_text_in(
                g, ax_x - 30, self.py - 36, 76, ylabel,
                size=label_size, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle",
            )

    def draw_curve(
        self,
        g: Group,
        fn: Callable[[float], float],
        *,
        x0: Optional[float] = None,
        x1: Optional[float] = None,
        samples: int = 80,
        color: str = C.PRIMARY,
        width: float = 3.0,
        dash: Optional[str] = None,
    ) -> None:
        a = self.xmin if x0 is None else x0
        b = self.xmax if x1 is None else x1
        pts = []
        for i in range(samples + 1):
            xv = a + (b - a) * i / samples
            yv = fn(xv)
            yv = max(self.ymin, min(self.ymax, yv))
            pts.append(f"{self.sx(xv):.1f},{self.sy(yv):.1f}")
        d = "M " + " L ".join(pts)
        g.path(d, fill="none", stroke=color, stroke_width=width, dash=dash, cap="round", join="round")

    def shade_x(self, g: Group, x0: float, x1: float, *, fill: str, opacity: float = 0.35) -> None:
        sx0 = max(self.px, self.sx(x0))
        sx1 = min(self.px + self.pw, self.sx(x1))
        if sx1 > sx0:
            g.rect(sx0, self.py, sx1 - sx0, self.ph, fill=fill, stroke="none", fill_opacity=opacity)

    def vline(self, g: Group, x: float, y_top: float, *, color: str = C.PRIMARY, dash: Optional[str] = "5,4", width: float = 1.6, y_bot: Optional[float] = None) -> None:
        sy_b = self.py + self.ph if y_bot is None else self.sy(y_bot)
        g.line(self.sx(x), sy_b, self.sx(x), self.sy(y_top), stroke=color, stroke_width=width, dash=dash)

    def dot(self, g: Group, x: float, y: float, *, r: float = 6.0, fill: str = C.WHITE, stroke: str = C.PRIMARY_DARK, width: float = 2.4) -> None:
        g.circle(self.sx(x), self.sy(y), r, fill=fill, stroke=stroke, stroke_width=width)


def pill_tag(g: Group, cx: float, cy: float, w: float, h: float, text: str, *, tone: str = "sky", size: float = 16.0) -> None:
    """Centered compact capsule label placed over diagrams without line collision."""
    C.add_chip_in(g, cx - w / 2.0, cy - h / 2.0, w, h, text, tone=tone, size=size)


# ---------------------------------------------------------------------------
# P3199 4-Node Directed Graph Helper
# ---------------------------------------------------------------------------
def draw_p3199_graph(
    g: Group,
    ox: float,
    oy: float,
    w: float,
    h: float,
    weights: Sequence[str],
    *,
    hl_edges: Optional[set] = None,
    hl_color: str = "#E86CA0",
    edge_tones: Optional[Sequence[str]] = None,
) -> None:
    """Draw the exact 4-node P3199 sample structure inside (ox, oy, w, h).

    Edges order: (1->2, 2->3, 3->1, 2->4, 4->1).
    """
    hl_edges = hl_edges or set()
    # Node positions symmetric inside box
    pos = {
        1: (ox + w * 0.22, oy + h * 0.30),
        2: (ox + w * 0.78, oy + h * 0.30),
        3: (ox + w * 0.50, oy + h * 0.14),
        4: (ox + w * 0.50, oy + h * 0.76),
    }
    # Slight tweaks for clear triangles
    pos = {
        1: (ox + w * 0.17, oy + h * 0.52),
        2: (ox + w * 0.83, oy + h * 0.52),
        3: (ox + w * 0.50, oy + h * 0.16),
        4: (ox + w * 0.50, oy + h * 0.86),
    }
    r = 21.0
    edges = [(1, 2), (2, 3), (3, 1), (2, 4), (4, 1)]
    # Label offsets (dx, dy) from midpoint
    lbl_pos = [
        (ox + w * 0.50, oy + h * 0.52 - 22),  # 1->2 middle (above)
        (ox + w * 0.73 + 24, oy + h * 0.27 - 16),  # 2->3 upper right
        (ox + w * 0.27 - 24, oy + h * 0.27 - 16),  # 3->1 upper left
        (ox + w * 0.73 + 24, oy + h * 0.75 + 16),  # 2->4 lower right
        (ox + w * 0.27 - 24, oy + h * 0.75 + 16),  # 4->1 lower left
    ]
    # Layer 1: arrows
    for idx, (u, v) in enumerate(edges):
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy)
        sx = x1 + dx / dist * (r + 2)
        sy = y1 + dy / dist * (r + 2)
        ex = x2 - dx / dist * (r + 4)
        ey = y2 - dy / dist * (r + 4)
        is_hl = idx in hl_edges
        col = hl_color if is_hl else "#7AA8DC"
        sw = 3.2 if is_hl else 2.2
        C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=sw)
    # Layer 2: edge weight pills
    for idx, wt in enumerate(weights):
        lx, ly = lbl_pos[idx]
        et = edge_tones[idx] if edge_tones else ("pink" if idx in hl_edges else "white")
        pill_w = max(50.0, len(wt) * 10.5 + 18.0)
        pill_tag(g, lx, ly, pill_w, 26, wt, tone=et, size=16.0)
    # Layer 3: circle nodes
    for u in (1, 2, 3, 4):
        nx, ny = pos[u]
        ntone = "pink" if (u in (1, 2, 4) and (0 in hl_edges and 3 in hl_edges and 4 in hl_edges)) else "sky"
        C.add_graph_node_in(g, nx, ny, r, str(u), tone=ntone, size=19.0)


def draw_curve_badge_mini(
    g: Group,
    cx: float,
    cy: float,
    w: float,
    h: float,
    fn: Callable[[float], float],
    xmin: float,
    xmax: float,
    ymin: float,
    ymax: float,
    *,
    color: str = C.PRIMARY,
) -> None:
    pb = PlotBox(cx, cy, w, h, xmin, xmax, ymin, ymax)
    g.line(cx, cy + h, cx + w, cy + h, stroke=C.TEXT_MUTED, stroke_width=1.4)
    g.line(cx, cy, cx, cy + h, stroke=C.TEXT_MUTED, stroke_width=1.4)
    pb.draw_curve(g, fn, samples=60, color=color, width=2.8)
