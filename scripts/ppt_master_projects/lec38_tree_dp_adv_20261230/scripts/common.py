"""Shared constants, verified C++17 code arrays, and tree helpers for Lecture 38."""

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
from svg_slide import Group, Slide  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 35
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 38 讲"

P3478_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, head[Maxn + 5], to[Maxn * 2 + 5], nex[Maxn * 2 + 5], tot;",
    "int siz[Maxn + 5];",
    "ll f[Maxn + 5];",
    "void init()",
    "{",
    "    memset(head, -1, sizeof(head));",
    "    tot = 0;",
    "}",
    "void add(int u, int v)",
    "{",
    "    to[++tot] = v;",
    "    nex[tot] = head[u];",
    "    head[u] = tot;",
    "}",
    "void dfs1(int u, int fa, int dep)",
    "{",
    "    siz[u] = 1;",
    "    f[1] += dep;",
    "    for (int i = head[u]; i != -1; i = nex[i])",
    "    {",
    "        int v = to[i];",
    "        if (v == fa)",
    "            continue;",
    "        dfs1(v, u, dep + 1);",
    "        siz[u] += siz[v];",
    "    }",
    "}",
    "void dfs2(int u, int fa)",
    "{",
    "    for (int i = head[u]; i != -1; i = nex[i])",
    "    {",
    "        int v = to[i];",
    "        if (v == fa)",
    "            continue;",
    "        f[v] = f[u] + n - 2LL * siz[v];",
    "        dfs2(v, u);",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    init();",
    "    cin >> n;",
    "    for (int i = 1; i < n; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        add(u, v);",
    "        add(v, u);",
    "    }",
    "    dfs1(1, 0, 0);",
    "    dfs2(1, 0);",
    "    int ans = 1;",
    "    for (int i = 2; i <= n; i++)",
    "        if (f[i] > f[ans])",
    "            ans = i;",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]
P2014_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 305",
    "using namespace std;",
    "int n, m, w[Maxn + 5], siz[Maxn + 5];",
    "int dp[Maxn + 5][Maxn + 5], tmp[Maxn + 5];",
    "vector<int> g[Maxn + 5];",
    "void dfs(int u)",
    "{",
    "    siz[u] = 1;",
    "    dp[u][1] = w[u];",
    "    for (int idx = 0; idx < (int)g[u].size(); idx++)",
    "    {",
    "        int v = g[u][idx];",
    "        dfs(v);",
    "        int limU = min(m + 1, siz[u]);",
    "        int limV = min(m + 1, siz[v]);",
    "        int lim = min(m + 1, siz[u] + siz[v]);",
    "        for (int i = 1; i <= lim; i++)",
    "            tmp[i] = 0;",
    "        for (int i = 1; i <= limU; i++)",
    "        {",
    "            for (int j = 0; j <= limV && i + j <= m + 1; j++)",
    "                tmp[i + j] = max(tmp[i + j], dp[u][i] + dp[v][j]);",
    "        }",
    "        for (int i = 1; i <= lim; i++)",
    "            dp[u][i] = tmp[i];",
    "        siz[u] += siz[v];",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int k;",
    "        cin >> k >> w[i];",
    "        g[k].push_back(i);",
    "    }",
    "    dfs(0);",
    "    cout << dp[0][m + 1] << '\\n';",
    "    return 0;",
    "}",
]
P2607_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, head[Maxn + 5], to[Maxn * 2 + 5], nex[Maxn * 2 + 5], tot = 1;",
    "ll w[Maxn + 5], dp[Maxn + 5][2];",
    "bool vis[Maxn + 5];",
    "int rt1, rt2, banEdge;",
    "void add(int u, int v)",
    "{",
    "    to[++tot] = v;",
    "    nex[tot] = head[u];",
    "    head[u] = tot;",
    "}",
    "void findCycle(int u, int inEdge)",
    "{",
    "    vis[u] = true;",
    "    for (int i = head[u]; i; i = nex[i])",
    "    {",
    "        if (i == (inEdge ^ 1))",
    "            continue;",
    "        int v = to[i];",
    "        if (!vis[v])",
    "            findCycle(v, i);",
    "        else",
    "        {",
    "            rt1 = u;",
    "            rt2 = v;",
    "            banEdge = i;",
    "        }",
    "    }",
    "}",
    "void dfs(int u, int inEdge)",
    "{",
    "    dp[u][0] = 0;",
    "    dp[u][1] = w[u];",
    "    for (int i = head[u]; i; i = nex[i])",
    "    {",
    "        if (i == (inEdge ^ 1) || i == banEdge || i == (banEdge ^ 1))",
    "            continue;",
    "        int v = to[i];",
    "        dfs(v, i);",
    "        dp[u][0] += max(dp[v][0], dp[v][1]);",
    "        dp[u][1] += dp[v][0];",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int x;",
    "        cin >> w[i] >> x;",
    "        add(i, x);",
    "        add(x, i);",
    "    }",
    "    ll ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (vis[i])",
    "            continue;",
    "        banEdge = 0;",
    "        findCycle(i, 0);",
    "        dfs(rt1, 0);",
    "        ll best = dp[rt1][0];",
    "        dfs(rt2, 0);",
    "        best = max(best, dp[rt2][0]);",
    "        ans += best;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]
assert len(P3478_CODE) == 64, len(P3478_CODE)
assert len(P2014_CODE) == 44, len(P2014_CODE)
assert len(P2607_CODE) == 74, len(P2607_CODE)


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


def draw_graph(
    g: Group,
    nodes: Dict[str, Tuple[float, float, str, str]],
    edges: Sequence[Tuple[str, str, str, float, Optional[str], bool]],
    *,
    r: float = 22.0,
    size: float = 18.0,
) -> None:
    """Layer edges behind circle nodes. nodes[id] = (cx, cy, label, tone)."""
    for u, v, col, sw, dsh, arr in edges:
        x1, y1, _, _ = nodes[u]
        x2, y2, _, _ = nodes[v]
        dx, dy = x2 - x1, y2 - y1
        dist = max(1e-6, math.hypot(dx, dy))
        sx = x1 + dx / dist * (r + 1)
        sy = y1 + dy / dist * (r + 1)
        ex = x2 - dx / dist * (r + (4 if arr else 1))
        ey = y2 - dy / dist * (r + (4 if arr else 1))
        if arr:
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=sw, dash=dsh)
        else:
            g.line(sx, sy, ex, ey, stroke=col, stroke_width=sw, dash=dsh)
    for nid, (cx, cy, lbl, tn) in nodes.items():
        C.add_graph_node_in(g, cx, cy, r, lbl, tone=tn, size=size)


def code_slide(
    page: int,
    kicker: str,
    title: str,
    code_lines: Sequence[str],
    filename: str,
    start: int,
    end: int,
    hl: Sequence[int],
    c1t: str,
    c1b: Sequence[str],
    c2t: str,
    c2txt: str,
    callout: str,
    slug: str,
    *,
    tone: str = "sky",
    line_h: float = 23.8,
) -> None:
    s = make_slide(page, kicker, title)
    C.add_code_box(
        s, f"s{page}-code", 64, 150, 686, code_lines[start - 1:end],
        title=f"{filename} (L{start}-{end})", hl_lines=hl,
        size_px=17.5, line_h_px=line_h, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=(770, 150, 446, 434)) as g:  # type: ignore[arg-type]
        C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, 794, 170, 398, c1t, size=20.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, 794, 210, 398, c1b, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, 770, 392, 446, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, 794, 412, 398, c2t, size=20.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, 794, 452, 398, c2txt, size=17.5, color=C.TEXT, leading=1.4)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    save_slide(s, page, slug)
