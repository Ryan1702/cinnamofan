"""Shared constants, verified C++17 code sources, and vector graph helpers for Lecture 33."""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Optional, Sequence, Tuple

PROJ = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = PROJ.parent
if str(PROJECTS_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECTS_ROOT))

import cinnamo_svg as C  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 53
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 33 讲"

# ---------------------------------------------------------------------------
# 3 Verified C++17 Programs (compiled with g++-15 -std=c++17 -O2 -Wall -Wextra -Werror)
# ---------------------------------------------------------------------------
P4568_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10000",
    "#define Maxk 10",
    "#define INF 0x3f3f3f3f",
    "using namespace std;",
    "struct node",
    "{",
    "    int to, w;",
    "};",
    "struct state",
    "{",
    "    int u, used, d;",
    "    bool operator < (const state &o) const",
    "    {",
    "        return d > o.d;",
    "    }",
    "};",
    "vector<node> g[Maxn + 5];",
    "int dis[Maxn + 5][Maxk + 5];",
    "bool vis[Maxn + 5][Maxk + 5];",
    "int n, m, k, s, t;",
    "void dij()",
    "{",
    "    memset(dis, 0x3f, sizeof(dis));",
    "    memset(vis, 0, sizeof(vis));",
    "    priority_queue<state> q;",
    "    dis[s][0] = 0;",
    "    q.push({s, 0, 0});",
    "    while (!q.empty())",
    "    {",
    "        state cur = q.top();",
    "        q.pop();",
    "        int u = cur.u, j = cur.used;",
    "        if (vis[u][j])",
    "            continue;",
    "        vis[u][j] = true;",
    "        for (int i = 0; i < (int)g[u].size(); i++)",
    "        {",
    "            int v = g[u][i].to, w = g[u][i].w;",
    "            if (dis[u][j] + w < dis[v][j])",
    "            {",
    "                dis[v][j] = dis[u][j] + w;",
    "                q.push({v, j, dis[v][j]});",
    "            }",
    "            if (j < k && dis[u][j] < dis[v][j + 1])",
    "            {",
    "                dis[v][j + 1] = dis[u][j];",
    "                q.push({v, j + 1, dis[v][j + 1]});",
    "            }",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> n >> m >> k >> s >> t;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, w;",
    "        cin >> u >> v >> w;",
    "        g[u].push_back({v, w});",
    "        g[v].push_back({u, w});",
    "    }",
    "    dij();",
    "    int ans = INF;",
    "    for (int j = 0; j <= k; j++)",
    "        ans = min(ans, dis[t][j]);",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P3403_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef unsigned long long ull;",
    "struct node",
    "{",
    "    int to;",
    "    ull w;",
    "};",
    "struct state",
    "{",
    "    int u;",
    "    ull d;",
    "    bool operator < (const state &o) const",
    "    {",
    "        return d > o.d;",
    "    }",
    "};",
    "vector<node> g[Maxn + 5];",
    "ull dis[Maxn + 5];",
    "bool vis[Maxn + 5];",
    "ull h, x, y, z;",
    "void dij()",
    "{",
    "    for (int i = 0; i < (int)x; i++)",
    "    {",
    "        dis[i] = ~0ULL;",
    "        vis[i] = false;",
    "    }",
    "    priority_queue<state> q;",
    "    dis[0] = 0;",
    "    q.push({0, 0});",
    "    while (!q.empty())",
    "    {",
    "        int u = q.top().u;",
    "        q.pop();",
    "        if (vis[u])",
    "            continue;",
    "        vis[u] = true;",
    "        for (int i = 0; i < (int)g[u].size(); i++)",
    "        {",
    "            int v = g[u][i].to;",
    "            ull w = g[u][i].w;",
    "            if (dis[u] + w < dis[v])",
    "            {",
    "                dis[v] = dis[u] + w;",
    "                q.push({v, dis[v]});",
    "            }",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> h >> x >> y >> z;",
    "    if (x > y)",
    "        swap(x, y);",
    "    if (x > z)",
    "        swap(x, z);",
    "    h--; // 1..h 转化为偏移量 0..h-1",
    "    for (int i = 0; i < (int)x; i++)",
    "    {",
    "        g[i].push_back({(int)((i + y) % x), y});",
    "        g[i].push_back({(int)((i + z) % x), z});",
    "    }",
    "    dij();",
    "    ull ans = 0;",
    "    for (int r = 0; r < (int)x; r++)",
    "    {",
    "        if (dis[r] <= h)",
    "            ans += (h - dis[r]) / x + 1;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P5960_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5000",
    "#define Maxm 15000",
    "#define INF 0x3f3f3f3f",
    "using namespace std;",
    "int n, m;",
    "int head[Maxn + 5], to[Maxm + 5];",
    "int nex[Maxm + 5], w[Maxm + 5], tot;",
    "int dis[Maxn + 5], cnt[Maxn + 5];",
    "bool vis[Maxn + 5];",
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
    "bool spfa(int s)",
    "{",
    "    memset(dis, 0x3f, sizeof(dis));",
    "    memset(cnt, 0, sizeof(cnt));",
    "    memset(vis, 0, sizeof(vis));",
    "    queue<int> q;",
    "    dis[s] = 0;",
    "    q.push(s);",
    "    vis[s] = true;",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        vis[u] = false;",
    "        for (int i = head[u]; i != -1; i = nex[i])",
    "        {",
    "            int v = to[i];",
    "            if (dis[u] + w[i] < dis[v])",
    "            {",
    "                dis[v] = dis[u] + w[i];",
    "                cnt[v] = cnt[u] + 1;",
    "                if (cnt[v] >= n + 1) // 共 n+1 个点",
    "                    return false;",
    "                if (!vis[v])",
    "                {",
    "                    q.push(v);",
    "                    vis[v] = true;",
    "                }",
    "            }",
    "        }",
    "    }",
    "    return true;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    init();",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int c1, c2, y;",
    "        cin >> c1 >> c2 >> y;",
    "        add(c2, c1, y); // x[c1] - x[c2] <= y",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        add(0, i, 0); // 超级源点连向所有点",
    "    if (!spfa(0))",
    "        cout << \"NO\\n\";",
    "    else",
    "    {",
    "        for (int i = 1; i <= n; i++)",
    "            cout << dis[i] << (i == n ? '\\n' : ' ');",
    "    }",
    "    return 0;",
    "}",
]


# ---------------------------------------------------------------------------
# Slide & Vector Graph Helpers
# ---------------------------------------------------------------------------
def save_slide(s, idx: int, slug: str) -> None:
    s.save(OUT / f"{idx:02d}_{slug}.svg", force=True)


def base_content(idx: int, kicker: str, title: str, title_size: float = 38.0):
    s = C.new_slide(PROJ)
    C.add_header(s, kicker, title, title_size=title_size)
    C.add_footer(s, idx, TOTAL, FOOTER_LABEL)
    return s


def pill_in(
    g,
    cx: float,
    cy: float,
    text: str,
    *,
    w: Optional[float] = None,
    h: float = 26.0,
    tone: str = "white",
    border: Optional[str] = None,
    text_color: Optional[str] = None,
    size: float = 16.0,
    bold: bool = True,
) -> None:
    tn = C.TONES[tone]
    pw = w if w is not None else max(38.0, C.est_line_width(text, size) + 20.0)
    fill = tn["fill"]
    stroke = border if border is not None else tn["border"]
    tc = text_color if text_color is not None else tn["text"]
    g.rect(cx - pw / 2.0, cy - h / 2.0, pw, h, rx=h / 2.0, fill=fill, stroke=stroke, stroke_width=1.3)
    g.text(
        cx, cy - h / 2.0, pw - 8.0,
        spans=C.parse_spans(text, size=size, color=tc, bold=bold, code_color=tc),
        size=size, leading=1.0, valign="middle", box_h=h, align="center",
    )


def rim_line(
    g,
    x1: float,
    y1: float,
    r1: float,
    x2: float,
    y2: float,
    r2: float,
    *,
    color: str = C.PRIMARY,
    width: float = 2.4,
    dash: Optional[str] = None,
    arrow: bool = True,
    curve: float = 0.0,
    end_pad: float = 2.0,
) -> Tuple[float, float]:
    """Draw a straight or quadratic-bezier edge strictly from circle rim to circle rim.

    Returns (mx, my) on the curve midpoint (t=0.5) for label pill placement.
    """
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1e-3:
        return (x1, y1)
    ux, uy = dx / dist, dy / dist
    nx, ny = -uy, ux

    if abs(curve) < 0.5:
        sx = x1 + ux * r1
        sy = y1 + uy * r1
        ex = x2 - ux * (r2 + (end_pad if arrow else 0.0))
        ey = y2 - uy * (r2 + (end_pad if arrow else 0.0))
        if arrow:
            g.line(sx, sy, ex, ey, stroke=color, stroke_width=width, dash=dash, marker_end="arrow", marker_size="med")
        else:
            g.line(sx, sy, ex, ey, stroke=color, stroke_width=width, dash=dash)
        return ((sx + ex) / 2.0, (sy + ey) / 2.0)

    mid_x = (x1 + x2) / 2.0
    mid_y = (y1 + y2) / 2.0
    cpx = mid_x + nx * curve
    cpy = mid_y + ny * curve

    # Start tangent: toward control point
    sdx, sdy = cpx - x1, cpy - y1
    sd = max(1e-3, math.hypot(sdx, sdy))
    sx = x1 + (sdx / sd) * r1
    sy = y1 + (sdy / sd) * r1

    # End tangent: from control point to center 2
    edx, edy = x2 - cpx, y2 - cpy
    ed = max(1e-3, math.hypot(edx, edy))
    ex = x2 - (edx / ed) * (r2 + (end_pad if arrow else 0.0))
    ey = y2 - (edy / ed) * (r2 + (end_pad if arrow else 0.0))

    d_str = f"M {sx:.1f} {sy:.1f} Q {cpx:.1f} {cpy:.1f} {ex:.1f} {ey:.1f}"
    g.path(
        d_str, fill="none", stroke=color, stroke_width=width, dash=dash,
        marker_end="arrow" if arrow else None, marker_size="med",
    )
    lx = 0.25 * sx + 0.5 * cpx + 0.25 * ex
    ly = 0.25 * sy + 0.5 * cpy + 0.25 * ey
    return (lx, ly)


def code_walk_slide(
    idx: int,
    slug: str,
    kicker: str,
    title: str,
    code_lines: Sequence[str],
    start_ln: int,
    file_title: str,
    hl_lines: Sequence[int],
    top_num: str,
    top_tone: str,
    top_title: str,
    top_bullets: Sequence[str],
    bot_num: str,
    bot_tone: str,
    bot_title: str,
    bot_bullets: Sequence[str],
    callout: str,
    callout_tone: str = "sky",
    code_w: float = 720.0,
    size_px: float = 17.5,
    line_h_px: float = 27.0,
) -> None:
    """Golden code walkthrough layout: spacious left code box + stacked right dual cards + callout."""
    s = base_content(idx, kicker, title)
    code_y = 146.0
    code_h = C.add_code_box(
        s, f"code-{idx}", 64.0, code_y, code_w, code_lines,
        title=file_title, hl_lines=hl_lines, size_px=size_px,
        line_h_px=line_h_px, head_h=34.0, pad_y=10.0, start_ln=start_ln,
    )
    rx = 64.0 + code_w + 22.0
    rw = 1216.0 - rx
    # Match right column height with nice balance from y=146 down to y=584 (438px total)
    col_h = max(424.0, min(454.0, code_h))
    top_h = round(col_h * 0.52, 0)
    bot_y = code_y + top_h + 16.0
    bot_h = col_h - top_h - 16.0
    with s.group(f"walk-top-{idx}", bounds=C.Rect(rx, code_y, rw, top_h)) as g:
        C.add_card_in(g, rx, code_y, rw, top_h, tone="white", radius=14, accent_left=C.TONES[top_tone]["strong"])
        C.add_badge_title_row_in(g, rx + 20, code_y + 14, rw - 40, top_num, top_title, tone=top_tone, r=16, title_size=20.0)
        C.add_bullets_in(g, rx + 20, code_y + 58, rw - 38, top_bullets, size=17.0, bullet_color=C.TONES[top_tone]["strong"], line_h=24.5, space_after=8.0)
    with s.group(f"walk-bot-{idx}", bounds=C.Rect(rx, bot_y, rw, bot_h)) as g:
        C.add_card_in(g, rx, bot_y, rw, bot_h, tone=bot_tone if bot_tone in ("amber", "sky", "mint", "pink", "violet") else "white", radius=14, accent_left=C.TONES[bot_tone]["strong"])
        C.add_badge_title_row_in(g, rx + 20, bot_y + 14, rw - 40, bot_num, bot_title, tone=bot_tone, r=16, title_size=20.0)
        C.add_bullets_in(g, rx + 20, bot_y + 58, rw - 38, bot_bullets, size=17.0, bullet_color=C.TONES[bot_tone]["strong"], line_h=24.5, space_after=8.0, code_color=C.TONES[bot_tone]["text"])
    call_y = max(code_y + code_h, bot_y + bot_h) + 14.0
    call_h = min(56.0, 658.0 - call_y)
    if call_h >= 40.0:
        C.add_callout(s, f"walk-tip-{idx}", 64.0, call_y, 1152.0, call_h, callout, tone=callout_tone, size=17.5)
    save_slide(s, idx, slug)
