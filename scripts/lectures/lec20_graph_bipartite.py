"""生成第 20 讲 PPTX：图论基础、存图与二分图判定（CinnamoFan 天空浅蓝白主题，50 页课堂投影大字版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_array_strip,
    add_arrow,
    add_badge_title_row,
    add_blank_slide,
    add_bullets,
    add_callout,
    add_card,
    add_chip,
    add_circle,
    add_code_box,
    add_flow_node,
    add_footer,
    add_grid,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 50
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 20 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "20-图论基础、存图与二分图判定.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
ADJ_MATRIX_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 500",
    "using namespace std;",
    "const int INF = 0x3f3f3f3f;",
    "int g[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    memset(g, 0x3f, sizeof(g));",
    "    for (int i = 1; i <= n; i++)",
    "        g[i][i] = 0;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, w;",
    "        cin >> u >> v >> w;",
    "        g[u][v] = min(g[u][v], w);",
    "        g[v][u] = min(g[v][u], w);",
    "    }",
    "    int x, y;",
    "    cin >> x >> y;",
    "    if (g[x][y] < INF)",
    "        cout << g[x][y] << '\\n';",
    "    else",
    "        cout << -1 << '\\n';",
    "    return 0;",
    "}",
]

ADJ_LIST_VEC_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "struct Edge",
    "{",
    "    int to, w;",
    "};",
    "vector<int> g[Maxn + 5];",
    "vector<Edge> gw[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, w;",
    "        cin >> u >> v >> w;",
    "        g[u].push_back(v);",
    "        g[v].push_back(u);",
    "        gw[u].push_back({v, w});",
    "        gw[v].push_back({u, w});",
    "    }",
    "    int u;",
    "    cin >> u;",
    "    for (Edge e : gw[u])",
    "        cout << e.to << ' ' << e.w << '\\n';",
    "    return 0;",
    "}",
]

FORWARD_STAR_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "#define Maxm 200000",
    "using namespace std;",
    "int head[Maxn + 5], to[Maxm + 5];",
    "int nex[Maxm + 5], w[Maxm + 5], cnt;",
    "void add(int u, int v, int c)",
    "{",
    "    to[++cnt] = v;",
    "    w[cnt] = c;",
    "    nex[cnt] = head[u];",
    "    head[u] = cnt;",
    "}",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, c;",
    "        cin >> u >> v >> c;",
    "        add(u, v, c);",
    "        add(v, u, c);",
    "    }",
    "    int u;",
    "    cin >> u;",
    "    for (int i = head[u]; i; i = nex[i])",
    "        cout << to[i] << ' ' << w[i] << '\\n';",
    "    return 0;",
    "}",
]

GRAPH_CC_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "vector<int> g[Maxn + 5];",
    "int vis[Maxn + 5];",
    "void dfs(int u)",
    "{",
    "    vis[u] = 1;",
    "    for (int v : g[u])",
    "        if (!vis[v])",
    "            dfs(v);",
    "}",
    "void bfs(int st)",
    "{",
    "    queue<int> q;",
    "    vis[st] = 1;",
    "    q.push(st);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        for (int v : g[u])",
    "            if (!vis[v])",
    "            {",
    "                vis[v] = 1;",
    "                q.push(v);",
    "            }",
    "    }",
    "}",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        g[u].push_back(v);",
    "        g[v].push_back(u);",
    "    }",
    "    int cc = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        if (!vis[i])",
    "        {",
    "            cc++;",
    "            dfs(i);",
    "        }",
    "    cout << cc << '\\n';",
    "    return 0;",
    "}",
]

P5318_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "vector<int> g[Maxn + 5];",
    "int vis[Maxn + 5];",
    "void dfs(int u)",
    "{",
    "    vis[u] = 1;",
    "    cout << u << ' ';",
    "    for (int v : g[u])",
    "        if (!vis[v])",
    "            dfs(v);",
    "}",
    "void bfs(int st)",
    "{",
    "    queue<int> q;",
    "    vis[st] = 1;",
    "    q.push(st);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        cout << u << ' ';",
    "        for (int v : g[u])",
    "            if (!vis[v])",
    "            {",
    "                vis[v] = 1;",
    "                q.push(v);",
    "            }",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        g[u].push_back(v);",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        sort(g[i].begin(), g[i].end());",
    "    dfs(1);",
    "    cout << '\\n';",
    "    memset(vis, 0, sizeof(vis));",
    "    bfs(1);",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

BIP_DFS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "#define Maxm 400000",
    "using namespace std;",
    "int head[Maxn + 5], to[Maxm + 5];",
    "int nex[Maxm + 5], cnt, col[Maxn + 5];",
    "void add(int u, int v)",
    "{",
    "    to[++cnt] = v;",
    "    nex[cnt] = head[u];",
    "    head[u] = cnt;",
    "}",
    "bool dfs(int u, int c)",
    "{",
    "    col[u] = c;",
    "    for (int i = head[u]; i; i = nex[i])",
    "    {",
    "        int v = to[i];",
    "        if (!col[v])",
    "        {",
    "            if (!dfs(v, 3 - c))",
    "                return false;",
    "        }",
    "        else if (col[v] == c)",
    "            return false;",
    "    }",
    "    return true;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        add(u, v);",
    "        add(v, u);",
    "    }",
    "    bool ok = true;",
    "    for (int i = 1; i <= n; i++)",
    "        if (!col[i] && !dfs(i, 1))",
    "            ok = false;",
    "    cout << (ok ? \"YES\" : \"NO\") << '\\n';",
    "    return 0;",
    "}",
]

BIP_BFS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "#define Maxm 400000",
    "using namespace std;",
    "int head[Maxn + 5], to[Maxm + 5];",
    "int nex[Maxm + 5], cnt, col[Maxn + 5];",
    "void add(int u, int v)",
    "{",
    "    to[++cnt] = v;",
    "    nex[cnt] = head[u];",
    "    head[u] = cnt;",
    "}",
    "bool bfs(int st)",
    "{",
    "    queue<int> q;",
    "    col[st] = 1;",
    "    q.push(st);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        for (int i = head[u]; i; i = nex[i])",
    "        {",
    "            int v = to[i];",
    "            if (!col[v])",
    "            {",
    "                col[v] = 3 - col[u];",
    "                q.push(v);",
    "            }",
    "            else if (col[v] == col[u])",
    "                return false;",
    "        }",
    "    }",
    "    return true;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        add(u, v);",
    "        add(v, u);",
    "    }",
    "    bool ok = true;",
    "    for (int i = 1; i <= n; i++)",
    "        if (!col[i] && !bfs(i))",
    "            ok = false;",
    "    cout << (ok ? \"YES\" : \"NO\") << '\\n';",
    "    return 0;",
    "}",
]

P1330_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10000",
    "#define Maxm 200000",
    "using namespace std;",
    "int head[Maxn + 5], to[Maxm + 5];",
    "int nex[Maxm + 5], cnt;",
    "int col[Maxn + 5], c1, c2;",
    "void add(int u, int v)",
    "{",
    "    to[++cnt] = v;",
    "    nex[cnt] = head[u];",
    "    head[u] = cnt;",
    "}",
    "bool dfs(int u, int c)",
    "{",
    "    col[u] = c;",
    "    c == 1 ? c1++ : c2++;",
    "    for (int i = head[u]; i; i = nex[i])",
    "    {",
    "        int v = to[i];",
    "        if (!col[v])",
    "        {",
    "            if (!dfs(v, 3 - c)) return false;",
    "        }",
    "        else if (col[v] == c)",
    "            return false;",
    "    }",
    "    return true;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        add(u, v);",
    "        add(v, u);",
    "    }",
    "    int ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (col[i])",
    "            continue;",
    "        c1 = 0, c2 = 0;",
    "        if (!dfs(i, 1))",
    "        {",
    "            cout << \"Impossible\\n\";",
    "            return 0;",
    "        }",
    "        ans += min(c1, c2);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _draw_node(slide, cx, cy, r, label, tone="sky", size=19, border_w=2.2):
    tn = T.TONES[tone]
    shp = add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=border_w)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, str(label),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )
    return shp


def _add_edge_weight(slide, cx, cy, text, tone="mint", w=34, h=26, size=16.5):
    tn = T.TONES[tone]
    add_rect(slide, cx - w / 2, cy - h / 2, w, h, fill=T.WHITE, border=tn["border"], border_w=1.2, radius=8)
    add_text(
        slide, cx - w / 2, cy - h / 2, w, h, str(text),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：消除右侧空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_bullets(
            slide, x + 24, cy + 66, w - 44, h1 - 78, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, reason, counter, right, motto, tone="pink"):
    """结构化四段式避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 10, w - 44, num, title, tone=tone, r=16, num_size=16, title_size=21.5)

    band_y = y + 52
    band_h = h - 64
    specs = [
        ("错因", reason, "slate", 252),
        ("反例", counter, "pink", 268),
        ("正确写法", right, "mint", 316),
        ("口诀", motto, "amber", 232),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(slide, cx, band_y, bw, 28, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 16, bw, 12, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 28, label,
            size=16, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 30, bw - 20, band_h - 34, body,
            size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.22,
            code_color=tn["text"],
        )
        cx += bw + gap


def _draw_unit_arrow(slide, x1, y1, x2, y2, r1, r2, color=T.PRIMARY, width_px=2.6):
    """画起止点严格落在两圆边缘的直箭头（保持方向精确）."""
    import math
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist <= r1 + r2 + 2:
        return
    ux, uy = dx / dist, dy / dist
    add_arrow(slide, x1 + ux * r1, y1 + uy * r1, x2 - ux * r2, y2 - uy * r2, color=color, width_px=width_px)


# =====================================================================
# Slide 01: 封面（无页脚）
# =====================================================================
def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 20 讲", tone="sky", size=17)

    add_text(s, 72, 208, 636, 146, "图论基础、存图\n与二分图判定", size=52, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "Graph Basics, Storage & Bipartite Check", size=20.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 628, 74,
        "吃透**邻接矩阵、`vector`、链式前向星**三大存图，\n掌握防环遍历与黑白染色判定二分图！",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 540, 162, 42, "链式前向星", tone="sky", size=17)
    add_chip(s, 248, 540, 158, 42, "DFS / BFS", tone="mint", size=17)
    add_chip(s, 420, 540, 162, 42, "二分图染色", tone="pink", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：二分图双色连边（先画边，再画圆点）
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 154, 424, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 764, 192, 424, 28, "二分图：所有边只在 **异色点** 之间相连", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    left_pts = [(856, 266), (856, 336), (856, 406)]
    right_pts = [(1096, 266), (1096, 336), (1096, 406)]
    for li, ri in [(0, 0), (0, 1), (1, 1), (1, 2), (2, 0), (2, 2)]:
        add_line(s, left_pts[li][0], left_pts[li][1], right_pts[ri][0], right_pts[ri][1], color=T.PRIMARY_LIGHT, width_px=2.6)
    for i, (cx, cy) in enumerate(left_pts, 1):
        _draw_node(s, cx, cy, 22, str(i), tone="sky", size=18)
    for i, (cx, cy) in enumerate(right_pts, 4):
        _draw_node(s, cx, cy, 22, str(i), tone="pink", size=18)
    add_text(s, 806, 434, 100, 26, "色 1 (左)", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 1046, 434, 100, 26, "色 2 (右)", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 766, 472, 420, 52, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 776, 474, 400, 48,
        "前向星：`head[] · to[] · nex[] · w[]`",
        size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_chip(s, 766, 538, 420, 42, "配套：P5318 查找文献 & P1330 封锁", tone="amber", size=16.5)


# =====================================================================
# Slide 02: 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大核心？", kicker_size=18, title_size=38)

    cards = [
        ("01", "图论基础与握手定理", "理解无向/有向/带权图、重边自环、\n连通分量与 `sum deg = 2m` 证明。", "sky", 64, 152),
        ("02", "三大存图方式大比拼", "手推邻接矩阵、`vector` 邻接表与\n竞赛高频神器 **链式前向星**。", "violet", 656, 152),
        ("03", "图遍历与 P5318 实战", "掌握 `vis[]` 防环 DFS / BFS 遍历，\nAC 洛谷 P5318《查找文献》。", "mint", 64, 358),
        ("04", "二分图判定与 P1330", "吃透奇环等价定理与 DFS/BFS 染色，\n拿下洛谷 P1330《封锁阳光大学》。", "pink", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 566, 1152, 78,
        "本讲是从“树”迈向“一般图”的第一站：学会**存图 + 防环 + 染色**，后续图论全靠它！",
        tone="sky", size=21,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 03-07: 模块 1 图论基本概念与度数
# =====================================================================
def slide_03_graph_types(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 图的基本概念 (1/3)", "图 `G = (V, E)`：三种最常见的图类型", kicker_size=18, title_size=38)

    cards = [
        ("无向图", "边无方向：`(u, v)` 双向可达\n例：双向公路、微信好友。", "sky", 64),
        ("有向图", "边有方向：`u → v` 单向通行\n例：关注列表、先修课程。", "violet", 460),
        ("带权图", "每条边附带数值 `w`\n例：里程距离、航班票价。", "mint", 856),
    ]
    for title, desc, tone, x in cards:
        add_card(s, x, 152, 360, 386, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 24, 178, 312, 34, title, size=24, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)

        c1, c2, c3 = (x + 96, 286), (x + 264, 286), (x + 180, 382)
        if title == "无向图":
            add_line(s, c1[0], c1[1], c2[0], c2[1], color=T.PRIMARY, width_px=3.0)
            add_line(s, c1[0], c1[1], c3[0], c3[1], color=T.PRIMARY, width_px=3.0)
            add_line(s, c2[0], c2[1], c3[0], c3[1], color=T.PRIMARY, width_px=3.0)
        elif title == "有向图":
            _draw_unit_arrow(s, c1[0], c1[1], c2[0], c2[1], 24, 25, color=T.TONES["violet"]["strong"], width_px=3.0)
            _draw_unit_arrow(s, c2[0], c2[1], c3[0], c3[1], 24, 25, color=T.TONES["violet"]["strong"], width_px=3.0)
            _draw_unit_arrow(s, c3[0], c3[1], c1[0], c1[1], 24, 25, color=T.TONES["violet"]["strong"], width_px=3.0)
        else:
            add_line(s, c1[0], c1[1], c2[0], c2[1], color=T.TONES["mint"]["strong"], width_px=3.0)
            add_line(s, c1[0], c1[1], c3[0], c3[1], color=T.TONES["mint"]["strong"], width_px=3.0)
            add_line(s, c2[0], c2[1], c3[0], c3[1], color=T.TONES["mint"]["strong"], width_px=3.0)
            _add_edge_weight(s, x + 180, 286, "5", tone="mint")
            _add_edge_weight(s, x + 126, 342, "3", tone="mint")
            _add_edge_weight(s, x + 234, 342, "8", tone="mint")

        for lbl, (cx, cy) in zip(["1", "2", "3"], [c1, c2, c3]):
            _draw_node(s, cx, cy, 24, lbl, tone=tone, size=19)

        add_text(s, x + 24, 434, 312, 82, desc, size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.42)

    add_callout(
        s, 64, 566, 1152, 78,
        "约定：竞赛中常用 **`n = |V|`** 表示顶点数（通常编号 `1..n`），**`m = |E|`** 表示边数！",
        tone="sky", size=21,
    )
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_simple_multi_loop(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 图的基本概念 (2/3)", "读题先看边界：简单图、重边与自环", kicker_size=18, title_size=38)

    # 左卡：简单图
    add_card(s, 64, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 34, "√ 简单图（无重边、无自环）", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    p1, p2, p3, p4 = (184, 290), (444, 290), (444, 404), (184, 404)
    for a, b in [(p1, p2), (p2, p3), (p3, p4), (p4, p1)]:
        add_line(s, a[0], a[1], b[0], b[1], color=T.TONES["mint"]["strong"], width_px=3.0)
    for lbl, (cx, cy) in zip(["1", "2", "3", "4"], [p1, p2, p3, p4]):
        _draw_node(s, cx, cy, 24, lbl, tone="white", size=19)
    add_text(s, 92, 462, 504, 54, "每对顶点之间 **最多 1 条边**，且无 `(u, u)`。\n大多数基础图论题默认是简单图。", size=19, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.36)

    # 右卡：含重边与自环
    add_card(s, 656, 152, 560, 386, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 34, "含重边与自环（必须特别留心）", size=23, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    q1, q2, q3 = (792, 342), (968, 342), (1092, 342)
    # 重边：两条平行略分开的线模拟 (1,2) 重边
    add_line(s, q1[0], q1[1] - 10, q2[0], q2[1] - 10, color=T.TONES["pink"]["strong"], width_px=3.0)
    add_line(s, q1[0], q1[1] + 10, q2[0], q2[1] + 10, color=T.TONES["amber"]["strong"], width_px=3.0)
    add_line(s, q2[0], q2[1], q3[0], q3[1], color=T.PRIMARY, width_px=2.8)
    # 自环：在节点 3 上方画空心圆环
    add_circle(s, q3[0], q3[1] - 38, 22, fill=None, border=T.TONES["pink"]["strong"], border_w=3.0)
    for lbl, (cx, cy) in zip(["1", "2", "3"], [q1, q2, q3]):
        _draw_node(s, cx, cy, 24, lbl, tone="white", size=19)
    _add_edge_weight(s, 880, 306, "w=3", tone="pink", w=52, h=26, size=16)
    _add_edge_weight(s, 880, 378, "w=7", tone="amber", w=52, h=26, size=16)
    add_text(s, 1024, 248, 136, 28, "自环 (3,3)", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 684, 462, 504, 54, "**重边**：邻接矩阵要取 `min`，不能直接覆盖！\n**自环**：二分图中若有自环，**直接判 NO**！", size=19, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.36)

    add_callout(
        s, 64, 566, 1152, 78,
        "做题习惯：读完题干第一眼确认——有没有**方向**、有没有**边权**、允不允许**重边与自环**！",
        tone="amber", size=21,
    )
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_path_cycle_cc(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 图的基本概念 (3/3)", "路径、环、连通分量与稠密/稀疏图", kicker_size=18, title_size=38)

    # 上左：非连通图（3 个连通块）+ 环
    add_card(s, 64, 152, 660, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 176, 604, 32, "非连通无向图示例（共 3 个连通分量）", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 块 1 虚线框
    add_rect(s, 96, 232, 252, 240, fill=T.TONES["sky"]["fill"], border=T.PRIMARY_LIGHT, border_w=1.6, radius=16)
    add_text(s, 96, 434, 252, 28, "块 1（含 3 环 1-2-3-1）", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    t1, t2, t3 = (156, 290), (288, 290), (222, 392)
    add_line(s, t1[0], t1[1], t2[0], t2[1], color=T.PRIMARY, width_px=3.0)
    add_line(s, t2[0], t2[1], t3[0], t3[1], color=T.PRIMARY, width_px=3.0)
    add_line(s, t3[0], t3[1], t1[0], t1[1], color=T.PRIMARY, width_px=3.0)
    for lbl, (cx, cy) in [("1", t1), ("2", t2), ("3", t3)]:
        _draw_node(s, cx, cy, 22, lbl, tone="white", size=18)

    # 块 2
    add_rect(s, 376, 232, 184, 240, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.6, radius=16)
    add_text(s, 376, 434, 184, 28, "块 2（简单路径）", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_line(s, 424, 292, 512, 388, color=T.TONES["mint"]["strong"], width_px=3.0)
    _draw_node(s, 424, 292, 22, "4", tone="white", size=18)
    _draw_node(s, 512, 388, 22, "5", tone="white", size=18)

    # 块 3（孤立点）
    add_rect(s, 588, 232, 110, 240, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.6, radius=16)
    add_text(s, 588, 434, 110, 28, "块 3", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _draw_node(s, 643, 338, 22, "6", tone="white", size=18)

    add_text(s, 92, 490, 604, 30, "**路径**：沿边走过的点序列；**环**：起点与终点相同的路径。", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    # 右侧：稠密图 vs 稀疏图
    _add_dual_cards(
        s, 752, 152, 464, 386, 20,
        ("1", "稠密图 vs 稀疏图", [
            "**稠密图**：`m` 接近 `n^{2}`（边极多）。",
            "**稀疏图**：`m` 接近 `n`（绝大多数题）。",
            "如 `n = 10^{5}, m = 2 × 10^{5}`。",
        ], "violet"),
        ("2", "树是一种特殊的图", [
            "**树** = 连通 + 无环的无向图。",
            "恰好满足 **`m = n - 1`**。",
            "去掉“无环”就是一般连通图！",
        ], "mint"),
        bullet_size=19.5,
    )

    add_callout(
        s, 64, 566, 1152, 78,
        "特别提醒：**连通图**保证任意两点可达；若题目没说连通，**遍历和染色必须扫遍全部 `1..n`！**",
        tone="sky", size=20.5,
    )
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_degrees(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 度数与握手定理 (1/2)", "统计每个点连了几条边：`deg[]`、`ind[]`、`out[]`", kicker_size=18, title_size=38)

    # 左卡：无向图
    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 34, "无向图：度数 `deg[u]`", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    u1, u2, u3, u4 = (196, 286), (344, 286), (344, 396), (492, 286)
    for a, b in [(u1, u2), (u2, u3), (u1, u3), (u2, u4)]:
        add_line(s, a[0], a[1], b[0], b[1], color=T.PRIMARY, width_px=2.8)
    for lbl, (cx, cy), dtxt in [("1", u1, "deg=2"), ("2", u2, "deg=3"), ("3", u3, "deg=2"), ("4", u4, "deg=1")]:
        _draw_node(s, cx, cy, 22, lbl, tone="sky", size=18)
        dy = -54 if lbl != "3" else 30
        add_text(s, cx - 44, cy + dy, 88, 24, dtxt, size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    add_bullets(s, 92, 464, 504, 88, [
        "每读入无向边 `(u, v)`：`deg[u]++; deg[v]++;`",
        "例图边数 `m = 4`，度数和 = `2+3+2+1 = 8`。",
    ], size=19, bullet_color=T.PRIMARY, space_after=8)

    # 右卡：有向图
    add_card(s, 656, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 34, "有向图：入度 `ind[]` 与出度 `out[]`", size=23, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    v1, v2, v3 = (792, 290), (1076, 290), (934, 398)
    _draw_unit_arrow(s, v1[0], v1[1], v2[0], v2[1], 24, 25, color=T.TONES["violet"]["strong"], width_px=2.8)
    _draw_unit_arrow(s, v1[0], v1[1], v3[0], v3[1], 24, 25, color=T.TONES["violet"]["strong"], width_px=2.8)
    _draw_unit_arrow(s, v2[0], v2[1], v3[0], v3[1], 24, 25, color=T.TONES["violet"]["strong"], width_px=2.8)
    for lbl, (cx, cy), dtxt, dy in [
        ("1", v1, "入0 出2", -46),
        ("2", v2, "入1 出1", -46),
        ("3", v3, "入2 出0", 28),
    ]:
        _draw_node(s, cx, cy, 22, lbl, tone="violet", size=18)
        add_text(s, cx - 58, cy + dy, 116, 24, dtxt, size=16.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_bullets(s, 684, 464, 504, 88, [
        "每读入有向边 `u → v`：`out[u]++; ind[v]++;`",
        "入度总和 = `0+1+2 = 3` = 出度总和 = `m`。",
    ], size=19, bullet_color=T.TONES["violet"]["strong"], space_after=8)

    add_callout(
        s, 64, 586, 1152, 62,
        "入度 `ind[u] == 0` 是下节课 **拓扑排序** 的出发点；度数为奇数的点个数决定 **欧拉路径**！",
        tone="mint", size=20,
    )
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_handshaking_lemma(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 度数与握手定理 (2/2)", "握手定理 `sum deg = 2m`：为什么总和一定是偶数？", kicker_size=18, title_size=38)

    # 左卡：直观证明图
    add_card(s, 64, 152, 560, 386, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 34, "一句话直观证明：按“边”来数端点！", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 画三条独立的“边小棒”
    for idx, (e_lbl, u_lbl, v_lbl) in enumerate([("边 1", "u", "v"), ("边 2", "x", "y"), ("边 3", "a", "b")]):
        ey = 258 + idx * 80
        add_line(s, 232, ey, 432, ey, color=T.PRIMARY, width_px=4.0)
        _draw_node(s, 232, ey, 22, u_lbl, tone="white", size=18)
        _draw_node(s, 432, ey, 22, v_lbl, tone="white", size=18)
        add_text(s, 96, ey - 16, 100, 32, e_lbl, size=19, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
        add_chip(s, 474, ey - 18, 124, 36, "贡献 +2 度", tone="mint", size=16.5)

    add_text(s, 92, 480, 504, 38, "共 `m` 条边，每条边恰好贡献 **2 个端点**！", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右卡：两个公式 + 经典推论
    _add_dual_cards(
        s, 656, 152, 560, 386, 20,
        ("1", "两条核心守恒式", [
            "无向图：**`sum deg[u] = 2m`**。",
            "有向图：**`sum ind[u] = sum out[u] = m`**。",
            "（有自环 `(u, u)` 时 `deg[u]` 加 2！）",
        ], "violet"),
        ("2", "竞赛秒杀推论", [
            "任意无向图中，**奇度顶点个数必为偶数**。",
            "不可能造出“5 人每人恰好认识 3 人”！",
            "（因为总度数 `5 × 3 = 15` 是奇数。）",
        ], "amber"),
        bullet_size=19.5,
    )

    add_callout(
        s, 64, 566, 1152, 78,
        "遇到“给出每个点度数能否建图”的构造/判定题，第一步先算总和是不是 **偶数**！",
        tone="mint", size=21,
    )
    add_footer(s, 7, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 08-18: 模块 2 三大存图方式
# =====================================================================
def slide_08_adj_matrix_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 1：邻接矩阵 (1/2)", "二维数组 `g[u][v]`：最直观的表格存图法", kicker_size=18, title_size=38)

    # 左：4 点带权无向图
    add_card(s, 64, 152, 520, 388, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 464, 32, "4 点带权无向原图", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    pts = {1: (184, 276), 2: (464, 276), 3: (464, 444), 4: (184, 444)}
    edges = [
        (1, 2, "5", "sky", 324, 276),
        (2, 3, "3", "mint", 464, 360),
        (3, 4, "7", "violet", 324, 444),
        (1, 4, "2", "amber", 184, 360),
    ]
    for u, v, w, tn, wx, wy in edges:
        add_line(s, pts[u][0], pts[u][1], pts[v][0], pts[v][1], color=T.TONES[tn]["strong"], width_px=3.2)
        _add_edge_weight(s, wx, wy, w, tone=tn, w=38, h=28, size=17)
    for u, (cx, cy) in pts.items():
        _draw_node(s, cx, cy, 25, str(u), tone="white", size=20)
    add_text(s, 92, 494, 464, 30, "无边相连的两点（如 `1` 和 `3`）记为 **`INF`**！", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    # 右：4x4 邻接矩阵
    add_card(s, 616, 152, 600, 388, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 644, 178, 544, 32, "对应的 4×4 邻接矩阵 `g[u][v]`", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 768, 218,
        [
            ["0", "5", "INF", "2"],
            ["5", "0", "3", "INF"],
            ["INF", "3", "0", "7"],
            ["2", "INF", "7", "0"],
        ],
        cell_size=54, gap=6,
        highlights={
            (0, 1): "sky", (1, 0): "sky",
            (1, 2): "mint", (2, 1): "mint",
            (2, 3): "violet", (3, 2): "violet",
            (0, 3): "amber", (3, 0): "amber",
        },
        row_labels=["1", "2", "3", "4"],
        col_labels=["1", "2", "3", "4"],
        font_size=18.0, label_size=17,
    )
    add_text(s, 644, 500, 544, 30, "无向图沿主对角线对称：**`g[u][v] == g[v][u]`**", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 566, 1152, 78,
        "`g[u][v]` 直接回答“点 `u` 到点 `v` 有没有边、边权多少”，**查询只要 `O(1)`**！",
        tone="sky", size=21,
    )
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_adj_matrix_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 1：邻接矩阵 (2/2)", "邻接矩阵代码：注意初始化 `INF` 与重边取 `min`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, ADJ_MATRIX_CODE[3:19],
        title="adj_matrix.cpp", hl_lines=[7, 14, 15],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=4, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 152, 446, 492, 20,
        ("1", "三个关键细节", [
            "`0x3f` 让每格约 `1.06 × 10^{9}`。",
            "自身距离 `g[i][i] = 0`。",
            "用 `min` 保留重边中的最小权。",
        ], "sky"),
        ("2", "优缺点与适用上限", [
            "**优点**：查边 `O(1)`，Floyd 必备。",
            "**致命伤**：空间严格 **`O(n^{2})`**！",
            "`n = 10^{5}` 需要 **40 GB** 直接爆内存。",
        ], "pink"),
        bullet_size=19.5,
    )
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_adj_list_vec_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 2：`vector` 邻接表 (1/2)", "只存真实存在的边：空间从 `O(n^{2})` 降到 `O(n + m)`", kicker_size=18, title_size=38)

    # 左：每个点的可变长小口袋
    add_card(s, 64, 152, 590, 388, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 178, 538, 32, "每个点自带一个“可变长数组” `g[u]`", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    rows_data = [
        ("g[1]", ["2", "4"], "sky"),
        ("g[2]", ["1", "3"], "mint"),
        ("g[3]", ["2", "4"], "violet"),
        ("g[4]", ["1", "3"], "amber"),
    ]
    for idx, (lbl, vals, tn) in enumerate(rows_data):
        ry = 234 + idx * 68
        add_arrow(s, 186, ry + 24, 240, ry + 24, color=T.CARD_BORDER, width_px=2.6)
        add_rect(s, 94, ry, 92, 48, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=2.0, radius=10)
        add_text(s, 94, ry, 92, 48, lbl, size=18.5, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_array_strip(s, 248, ry, vals, cell_w=72, cell_h=48, gap=12, tones=[tn, tn], size=19)
        add_text(s, 422, ry + 8, 200, 32, f"共 {len(vals)} 个邻居", size=18, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 90, 502, 538, 26, "无向图每条边存两次，总元素数 = `2m`", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    # 右：空间震撼对比卡
    add_card(s, 682, 152, 534, 388, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 712, 178, 474, 32, "当 `n = 10^{5}, m = 10^{5}` 时有多省？", size=22.5, color=T.PRIMARY_DARK, bold=True)

    # 两条比例对比条
    add_text(s, 712, 240, 474, 28, "邻接矩阵（`10^{10}` 个 `int`）", size=18.5, color=T.TONES["pink"]["text"], bold=True)
    add_rect(s, 712, 276, 468, 42, fill=T.TONES["pink"]["strong"], border=None, radius=10)
    add_text(s, 728, 276, 436, 42, "约 40,000 MB  (直接 MLE!)", size=18, color=T.WHITE, bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)

    add_text(s, 712, 344, 474, 28, "`vector` 邻接表（仅存 `2m` 个 `int`）", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_rect(s, 712, 380, 468, 42, fill=T.TONES["slate"]["fill"], border=T.CARD_BORDER, border_w=1.2, radius=10)
    add_rect(s, 712, 380, 42, 42, fill=T.TONES["mint"]["strong"], border=None, radius=10)
    add_text(s, 768, 380, 400, 42, "约 0.8 MB  (省 50,000 倍!)", size=18, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 712, 452, 474, 64, "稀疏图几乎 **99.99%** 的格子都是空气，\n邻接表只为**真实存在的边**花内存！", size=19, color=T.TEXT, line_spacing=1.4)

    add_callout(
        s, 64, 566, 1152, 78,
        "`vector` 邻接表最大福利：可以直接对每个点的邻居写 **`sort(g[u].begin(), g[u].end())`**！",
        tone="mint", size=21,
    )
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_adj_list_vec_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 2：`vector` 邻接表 (2/2)", "无权与带权 `vector` 写法：入门最友好", kicker_size=18, title_size=38)

    code_snippet = [
        "struct Edge",
        "{",
        "    int to, w;",
        "};",
        "vector<int> g[Maxn + 5];",
        "vector<Edge> gw[Maxn + 5];",
        "// 读入无向带权边 (u, v, w)",
        "g[u].push_back(v);",
        "g[v].push_back(u);",
        "gw[u].push_back({v, w});",
        "gw[v].push_back({u, w});",
        "// 遍历点 u 的所有出边",
        "for (Edge e : gw[u])",
        "    cout << e.to << ' ' << e.w << '\\n';",
    ]
    add_code_box(
        s, 64, 152, 680, code_snippet,
        title="adj_list_vector.cpp", hl_lines=[1, 6, 10, 13],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16, h=452,
    )
    _add_dual_cards(
        s, 770, 152, 446, 452, 20,
        ("1", "无权 vs 带权怎么选", [
            "无权图直接用 `vector<int>`。",
            "带权图推荐 **`struct Edge`**，",
            "`e.to` 和 `e.w` 一眼读懂。",
        ], "mint"),
        ("2", "日常 90% 题目够用", [
            "代码最短，支持 `push_back`。",
            "支持 `sort` 排邻居编号。",
            "唯一小缺点：动态扩容略慢。",
        ], "sky"),
        bullet_size=19.5,
    )
    add_callout(
        s, 64, 616, 1152, 44,
        "多测清空写法：`for (int i = 1; i <= n; i++) g[i].clear();`（别用 `memset` 清 `vector`！）",
        tone="amber", size=19,
    )
    add_footer(s, 11, TOTAL, LABEL, size=15)


def slide_12_fstar_roles(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 3：链式前向星 (1/5)", "四个静态数组 + `cnt`：零扩容、极限快", kicker_size=18, title_size=38)

    add_callout(
        s, 64, 148, 1152, 82,
        "**核心思想（头插法链表）**：把所有边按加入顺序编号为 **`1, 2, 3, ...`**，\n用静态数组串起每个顶点 `u` 的所有出边！",
        tone="sky", size=20.5,
    )

    roles = [
        ("`head[u]`", "起点表头（开 `Maxn`）", "保存点 `u` 的**最新一条**出边编号；\n`0` 表示点 `u` 目前没有出边。", "violet", 64, 256),
        ("`to[e]`", "边终点（开 `Maxm`）", "保存第 `e` 条有向边指向的**终点**；\n想查走去哪个点就读 `to[e]`。", "sky", 656, 256),
        ("`nex[e]`", "下一条边（开 `Maxm`）", "保存与边 `e` 同起点的**上一条**出边；\n`0` 表示后面已经没有出边了。", "amber", 64, 434),
        ("`w[e]` 与 `cnt`", "权值与边计数", "`w[e]` 存第 `e` 条边权（无权可省）；\n`cnt` 记录当前已加入几条边。", "mint", 656, 434),
    ]
    for name, sub, desc, tone, x, y in roles:
        add_card(s, x, y, 560, 158, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_chip(s, x + 24, y + 20, 168, 38, name, tone=tone, size=17.5)
        add_text(s, x + 208, y + 20, 326, 38, sub, size=18.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, y + 72, 508, 70, desc, size=19, color=T.TEXT_SUB, line_spacing=1.38)

    add_callout(
        s, 64, 608, 1152, 50,
        "小提示：不用 `next` 作为数组名，因为 C++ 标准库里有 `std::next`，推荐写 **`nex[]`**！",
        tone="pink", size=19,
    )
    add_footer(s, 12, TOTAL, LABEL, size=15)


def slide_13_fstar_step12(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 3：链式前向星 (2/5)", "头插法手推（上）：插入边 1 和边 2", kicker_size=18, title_size=38)

    # 步骤 0：初始状态
    add_card(s, 64, 150, 1152, 110, tone="slate", radius=14, accent_left=T.TONES["slate"]["strong"])
    add_badge_title_row(s, 88, 168, 260, "0", "初始空图状态", tone="slate", r=17, num_size=16, title_size=22)
    add_text(
        s, 376, 168, 816, 74,
        "全局数组默认全为 `0`：**`cnt = 0`**，`head[1] = 0`，`head[2] = 0`。\n每次加边只需 3 句：**`to[++cnt] = v;  nex[cnt] = head[u];  head[u] = cnt;`**",
        size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    # 步骤 1：插入 1 -> 2
    add_card(s, 64, 278, 1152, 174, tone="white", radius=14, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 294, 520, "1", "插入有向边 `1 → 2`（分配编号 `cnt = 1`）", tone="sky", r=17, num_size=16, title_size=21.5)
    add_text(s, 88, 340, 430, 96, "`to[1] = 2`\n`nex[1] = head[1] = 0`\n`head[1] = 1`", size=19, color=T.TEXT, latin_family=T.F_CODE, line_spacing=1.35)

    add_arrow(s, 694, 386, 768, 386, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 948, 386, 1022, 386, color=T.CARD_BORDER, width_px=2.6)
    add_rect(s, 544, 356, 150, 60, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, 544, 356, 150, 60, "head[1]=1", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 770, 352, 178, 68, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=2.0, radius=12)
    add_text(s, 770, 358, 178, 28, "边 1", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 770, 388, 178, 26, "to=2  nex=0", size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 1024, 364, 96, 44, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
    add_text(s, 1024, 364, 96, 44, "0 结束", size=16.5, color=T.TONES["slate"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 步骤 2：插入 1 -> 3
    add_card(s, 64, 470, 1152, 184, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 486, 520, "2", "插入有向边 `1 → 3`（分配编号 `cnt = 2`）", tone="mint", r=17, num_size=16, title_size=21.5)
    add_text(s, 88, 534, 360, 96, "`to[2] = 3`\n`nex[2] = head[1] = 1`\n`head[1] = 2`", size=19, color=T.TEXT, latin_family=T.F_CODE, line_spacing=1.35)

    add_arrow(s, 616, 582, 668, 582, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_arrow(s, 846, 582, 898, 582, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 1076, 582, 1114, 582, color=T.CARD_BORDER, width_px=2.6)
    add_rect(s, 468, 552, 148, 60, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, 468, 552, 148, 60, "head[1]=2", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 670, 548, 176, 68, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=12)
    add_text(s, 670, 554, 176, 28, "边 2 (新头!)", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 670, 584, 176, 26, "to=3  nex=1", size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 900, 548, 176, 68, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=1.8, radius=12)
    add_text(s, 900, 554, 176, 28, "边 1", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 900, 584, 176, 26, "to=2  nex=0", size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 1116, 560, 74, 44, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
    add_text(s, 1116, 560, 74, 44, "0 停", size=16, color=T.TONES["slate"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_footer(s, 13, TOTAL, LABEL, size=15)


def slide_14_fstar_step34(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 3：链式前向星 (3/5)", "头插法手推（下）：再插 `1 → 4` 和 `2 → 3`", kicker_size=18, title_size=38)

    # 链 1：head[1] -> 3 -> 2 -> 1 -> 0
    add_card(s, 64, 150, 1152, 168, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 88, 166, 680, "3", "插入 `1 → 4`（`cnt = 3`）：继续插到点 `1` 链头！", tone="amber", r=17, num_size=16, title_size=21.5)

    add_arrow(s, 240, 254, 304, 254, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_arrow(s, 484, 254, 548, 254, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_arrow(s, 728, 254, 792, 254, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 972, 254, 1036, 254, color=T.CARD_BORDER, width_px=2.6)

    add_rect(s, 92, 224, 148, 60, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, 92, 224, 148, 60, "head[1]=3", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    for bx, bt, bs, tn in [
        (306, "边 3 (最新)", "to=4  nex=2", "amber"),
        (550, "边 2", "to=3  nex=1", "mint"),
        (794, "边 1", "to=2  nex=0", "sky"),
    ]:
        add_rect(s, bx, 220, 178, 68, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=2.0, radius=12)
        add_text(s, bx, 226, 178, 28, bt, size=16.5, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, bx, 256, 178, 26, bs, size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 1038, 232, 92, 44, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
    add_text(s, 1038, 232, 92, 44, "0 结束", size=16, color=T.TONES["slate"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 链 2：head[2] -> 4 -> 0（不同起点互不干扰）
    add_card(s, 64, 336, 1152, 134, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 352, 740, "4", "插入 `2 → 3`（`cnt = 4`）：点 `2` 有自己独立的链表！", tone="pink", r=17, num_size=16, title_size=21.5)

    add_arrow(s, 240, 424, 304, 424, color=T.TONES["pink"]["strong"], width_px=2.8)
    add_arrow(s, 484, 424, 548, 424, color=T.CARD_BORDER, width_px=2.6)
    add_rect(s, 92, 398, 148, 52, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=10)
    add_text(s, 92, 398, 148, 52, "head[2]=4", size=18, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 306, 394, 178, 60, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=12)
    add_text(s, 306, 399, 178, 25, "边 4", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 306, 426, 178, 24, "to=3  nex=0", size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 550, 402, 92, 44, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
    add_text(s, 550, 402, 92, 44, "0 结束", size=16, color=T.TONES["slate"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 676, 400, 504, 48, "不同起点的边共用 `to[]` 与 `nex[]`，\n靠 **`head[u]`** 区分各自起点！", size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # 底部最终数组快照
    add_card(s, 64, 488, 1152, 162, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 504, 1096, 26, "插入 4 条边后的全局数组最终快照（下标 `0` 留作结束哨兵！）", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 116, 574, ["-", "2", "3", "4", "3"], cell_w=76, cell_h=48, gap=10,
        indices=["to[0]", "to[1]", "to[2]", "to[3]", "to[4]"],
        tones=["slate", "sky", "mint", "amber", "pink"], size=19, index_size=16,
    )
    add_array_strip(
        s, 720, 574, ["-", "0", "1", "2", "0"], cell_w=76, cell_h=48, gap=10,
        indices=["nex[0]", "nex[1]", "nex[2]", "nex[3]", "nex[4]"],
        tones=["slate", "slate", "sky", "mint", "slate"], size=19, index_size=16,
    )
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_fstar_traversal(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 3：链式前向星 (4/5)", "遍历循环跟踪与“无向图开 `2m`”原因", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 1096, 30, "遍历点 `u = 1`：`for (int i = head[1]; i; i = nex[i])`", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    steps = [
        ("第 1 轮", "i = head[1] = 3", "访问终点 to[3] = 4", "amber"),
        ("第 2 轮", "i = nex[3] = 2", "访问终点 to[2] = 3", "mint"),
        ("第 3 轮", "i = nex[2] = 1", "访问终点 to[1] = 2", "sky"),
        ("终止", "i = nex[1] = 0", "条件 i 为假，退出!", "slate"),
    ]
    for idx, (st, cond, act, tn) in enumerate(steps):
        sx = 94 + idx * 282
        add_flow_node(s, sx, 224, 240, 96, f"{st}：{cond}", act, tone=tn, title_size=17.5, sub_size=17)
        if idx < 3:
            add_arrow(s, sx + 244, 272, sx + 278, 272, color=T.PRIMARY, width_px=2.6)

    add_text(s, 92, 336, 1096, 32, "发现了吗？头插法遍历顺序与插入顺序**恰好相反**（先加的后访问），但不影响连通性和最短路！", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 下部左右双卡：为何开 2m + 为什么用 ++cnt
    bot_specs = [
        ("1", "为什么无向图 `to/nex/w` 开 `2m`？", [
            "每条无向边调两次 `add(u,v); add(v,u);`。",
            "`cnt` 最多涨到 **`2 × m`**，只开 `m` 必越界！",
        ], "pink", 64),
        ("2", "为什么用 `++cnt` 而不是 `cnt++`？", [
            "真实边从 **`1`** 编号，留 **`0`** 作结束哨兵！",
            "若从 `0` 起，条件 `i` 为假会丢掉第 `0` 条边！",
        ], "amber", 656),
    ]
    for num, title, items, tone, bx in bot_specs:
        add_card(s, bx, 408, 560, 232, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, bx + 22, 428, 514, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(s, bx + 26, 488, 508, 134, items, size=19.5, bullet_color=T.TONES[tone]["strong"], space_after=14, line_spacing=1.34)
    add_footer(s, 15, TOTAL, LABEL, size=15)


def slide_16_fstar_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图 3：链式前向星 (5/5)", "链式前向星完整模板：定义、加边与遍历", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, FORWARD_STAR_CODE[4:13] + ["// 无向图加两条，有向图加一条", "add(u, v, c);", "add(v, u, c);", "// 遍历点 u 的所有出边", "for (int i = head[u]; i; i = nex[i])", "    cout << to[i] << ' ' << w[i] << '\\n';"],
        title="forward_star.cpp", hl_lines=[5, 7, 8, 14],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, h=465,
    )
    _add_dual_cards(
        s, 770, 152, 446, 465, 20,
        ("1", "多测清空只要 2 行", [
            "**`cnt = 0;`**",
            "`for (i=1..n) head[i] = 0;`",
            "`to/nex/w` 会被覆盖无需清！",
        ], "amber"),
        ("2", "进阶 `cnt = 1` 小彩蛋", [
            "网络流/找桥时常设 `cnt = 1`。",
            "正反边成对 `(2, 3), (4, 5)`，",
            "用 **`i ^ 1`** 瞬间找到反向边！",
        ], "violet"),
        bullet_size=19.5,
    )
    add_callout(
        s, 64, 628, 1152, 34,
        "无权图直接删掉 `w[]` 与参数 `c` 即可，更加省内存！",
        tone="mint", size=17.5,
    )
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_storage_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 三大存图方式横评", "一张表秒选最适合当前题目的存图武器", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 316,
        headers=["对比维度", "邻接矩阵", "`vector` 邻接表", "链式前向星"],
        rows=[
            ["空间复杂度", "`O(n^{2})`", "`O(n + m)`", "**`O(n + m)`**"],
            ["查边 `(u, v)`", "**`O(1)`**", "`O(deg)`", "`O(deg)`"],
            ["遍历速度", "慢 `O(n)`", "较快", "**最快（连续内存）**"],
            ["邻居排序", "天然有序", "**一行 `sort`**", "不支持排序"],
            ["典型适用题", "`n <= 500` / Floyd", "日常 / 字典序遍历", "大 `m` / 树 / 网络流"],
        ],
        col_widths=[220, 292, 310, 330],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", None, "amber"],
    )

    # 下方一句话选型决策流
    add_card(s, 64, 496, 1152, 150, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 514, 1096, 28, "考场 3 秒选型决策流", size=21.5, color=T.PRIMARY_DARK, bold=True)

    add_flow_node(s, 92, 554, 240, 74, "写 Floyd 或 `n <= 500`", "→ 选 **邻接矩阵**", tone="sky", title_size=17.5, sub_size=17)
    add_arrow(s, 338, 591, 386, 591, color=T.PRIMARY, width_px=2.6)
    add_flow_node(s, 392, 554, 286, 74, "要按编号排序邻居", "→ 选 **`vector` 邻接表**", tone="mint", title_size=17.5, sub_size=17)
    add_arrow(s, 684, 591, 732, 591, color=T.PRIMARY, width_px=2.6)
    add_flow_node(s, 738, 554, 450, 74, "超大 `m`（如 `10^{6}`）或要反向边", "→ 选 **链式前向星**", tone="violet", title_size=17.5, sub_size=17)

    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_directed_undirected_sizing(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 建图细节核对", "有向 vs 无向建图：数组要开多大？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 176, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 170, 506, "1", "无向图（双向通行）", tone="sky", r=18, num_size=16, title_size=23)
    add_bullets(s, 92, 222, 504, 92, [
        "调用两次：`add(u, v); add(v, u);`",
        "边数组 `Maxm` 至少开 **`2 × m + 5`**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=8)

    add_card(s, 656, 152, 560, 176, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 680, 170, 506, "2", "有向图（单向箭头）", tone="violet", r=18, num_size=16, title_size=23)
    add_bullets(s, 684, 222, 504, 92, [
        "只调用一次：`add(u, v);`（别加反边！）",
        "边数组 `Maxm` 开 **`m + 5`** 即可。",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=8)

    add_table(
        s, 64, 356, 1152, 240,
        headers=["题目常见形态", "`head / vis / col`", "`to / nex / w`", "多测每组清零内容"],
        rows=[
            ["树（`n <= 10^{5}`）", "`Maxn + 5`", "`2 × Maxn + 5`", "`cnt=0` 及 `1..n` 的 `head`"],
            ["无向图（`m <= 2 × 10^{5}`）", "`Maxn + 5`", "`2 × m + 5`", "`cnt=0` 及 `head/vis/col`"],
            ["有向图（`m <= 10^{6}`）", "`Maxn + 5`", "`m + 5`", "`cnt=0` 及 `head/vis/col`"],
            ["无向图配对反向边", "`Maxn + 5`", "`2 × m + 10`", "`cnt=1`（从偶数 `2` 起）"],
        ],
        col_widths=[300, 232, 240, 380],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=[None, "pink", "mint", "amber"],
    )

    add_callout(
        s, 64, 610, 1152, 46,
        "小口诀：**`Maxn` 跟点数 `n` 走，`Maxm` 跟总加边次数走**；树虽然给 `n`，但有 `n - 1` 条无向边！",
        tone="mint", size=19.5,
    )
    add_footer(s, 18, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 19-30: 模块 3 图的遍历（DFS / BFS）与洛谷 P5318
# =====================================================================
def slide_19_graph_vs_tree_vis(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 图的遍历与防环", "比树遍历只多 1 件事：图里有环，必加 `vis[]`", kicker_size=18, title_size=38)

    # 左：错误演示（无 vis 死循环）
    add_card(s, 64, 152, 560, 388, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 178, 504, 34, "不加 `vis[]`：绕环无限递归！", size=23, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    c1, c2, c3 = (344, 266), (224, 396), (464, 396)
    _draw_unit_arrow(s, c1[0], c1[1], c2[0], c2[1], 24, 25, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_unit_arrow(s, c2[0], c2[1], c3[0], c3[1], 24, 25, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_unit_arrow(s, c3[0], c3[1], c1[0], c1[1], 24, 25, color=T.TONES["pink"]["strong"], width_px=3.0)
    for lbl, (cx, cy) in [("1", c1), ("2", c2), ("3", c3)]:
        _draw_node(s, cx, cy, 24, lbl, tone="white", size=19)
    add_rect(s, 260, 344, 168, 34, fill=T.WHITE, border=T.TONES["pink"]["border"], border_w=1.2, radius=10)
    add_text(s, 260, 344, 168, 34, "1→2→3→1→...", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 92, 464, 504, 54, "哪怕只有 1 个环，光拦父亲 `v != f` 也没用！\n程序会无限绕圈直到 **爆栈 RE / TLE**！", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.38)

    # 右：正确做法（加 vis[]）
    add_card(s, 656, 152, 560, 388, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 34, "√ 加上 `vis[]`：每点只进 1 次！", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    d1, d2, d3 = (936, 266), (816, 396), (1056, 396)
    _draw_unit_arrow(s, d1[0], d1[1], d2[0], d2[1], 24, 25, color=T.TONES["mint"]["strong"], width_px=3.0)
    _draw_unit_arrow(s, d2[0], d2[1], d3[0], d3[1], 24, 25, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_line(s, d3[0] - 18, d3[1] - 18, d1[0] + 18, d1[1] + 18, color=T.TEXT_MUTED, width_px=2.4, dash=True)
    for lbl, (cx, cy) in [("1", d1), ("2", d2), ("3", d3)]:
        _draw_node(s, cx, cy, 24, lbl, tone="mint", size=19)
    add_text(s, 998, 300, 128, 28, "已访! 跳过", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 456, ["1", "1", "1"], cell_w=72, cell_h=46, gap=14,
        indices=["vis[1]", "vis[2]", "vis[3]"], tones=["mint", "mint", "mint"],
        size=19, center_in=(656, 560), index_size=16,
    )

    add_callout(
        s, 64, 566, 1152, 78,
        "时间复杂度：每个点最多访问 **1 次**、每条边最多检查 **2 次** → DFS 与 BFS 都是 **`O(n + m)`**！",
        tone="sky", size=21,
    )
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_dfs_cc(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 图的遍历：DFS 与连通块", "外层枚举 `1..n`，轻松数清所有连通块", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680,
        [
            "int vis[Maxn + 5];",
            "void dfs(int u)",
            "{",
            "    vis[u] = 1;",
            "    for (int v : g[u])",
            "        if (!vis[v])",
            "            dfs(v);",
            "}",
            "// 主函数：枚举所有连通块",
            "int cc = 0;",
            "for (int i = 1; i <= n; i++)",
            "    if (!vis[i])",
            "    {",
            "        cc++;",
            "        dfs(i);",
            "    }",
        ],
        title="graph_dfs_cc.cpp", hl_lines=[4, 6, 12, 14],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, h=492,
    )

    # 右上：连通块执行示意图；右下：要点
    add_card(s, 770, 152, 446, 236, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 794, 174, 398, 30, "外层 `for` 触发过程（`n = 6`）", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 块 1
    add_line(s, 822, 250, 886, 250, color=T.PRIMARY, width_px=2.6)
    add_line(s, 822, 250, 854, 304, color=T.PRIMARY, width_px=2.6)
    add_line(s, 886, 250, 854, 304, color=T.PRIMARY, width_px=2.6)
    for lbl, (cx, cy) in [("1", (822, 250)), ("2", (886, 250)), ("3", (854, 304))]:
        _draw_node(s, cx, cy, 19, lbl, tone="sky", size=17)
    add_text(s, 798, 336, 112, 26, "`i=1` 触发", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 块 2
    add_line(s, 962, 258, 1022, 304, color=T.TONES["mint"]["strong"], width_px=2.6)
    _draw_node(s, 962, 258, 19, "4", tone="mint", size=17)
    _draw_node(s, 1022, 304, 19, "5", tone="mint", size=17)
    add_text(s, 936, 336, 112, 26, "`i=4` 触发", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 块 3
    _draw_node(s, 1136, 280, 19, "6", tone="amber", size=17)
    add_text(s, 1080, 336, 112, 26, "`i=6` 触发", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 770, 408, 446, 236, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 790, 424, 406, "1", "为什么一次不漏？", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 794, 476, 398, 152, [
        "第 1 次 `dfs(1)` 染完 `{1, 2, 3}`。",
        "`i = 2, 3` 时 `vis` 为 1，直接跳过。",
        "最终 `cc = 3` 即为连通块总数！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_footer(s, 20, TOTAL, LABEL, size=15)


def slide_21_bfs_mark_timing(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 图的遍历：BFS 与入队标记", "BFS 致命细节：`vis[v] = 1` 必须写在入队时！", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, GRAPH_CC_CODE[12:28],
        title="graph_bfs.cpp", hl_lines=[4, 5, 13, 14],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=13, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 152, 446, 492, 20,
        ("1", "错误写法（出队才标）", [
            "点 `A` 和 `B` 都能走到点 `C`。",
            "`C` 尚未出队，`vis[C]` 仍为 `0`！",
            "`C` 被重复塞入队列，边多直接 **MLE**。",
        ], "pink"),
        ("2", "正确写法（入队即标）", [
            "每次 `q.push(v)` 前立刻 **`vis[v] = 1`**。",
            "保证队列里绝无重复顶点。",
            "队内最多 **`n`** 个元素，稳稳 `O(n + m)`！",
        ], "mint"),
        bullet_size=19.5,
    )
    add_footer(s, 21, TOTAL, LABEL, size=15)


def slide_22_p5318_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 思路：洛谷 P5318", "查找文献：有向图按字典序输出 DFS 与 BFS", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题意与约束（`n <= 10^{5}, m <= 10^{6}`）", size=22.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 286, [
        "`n` 篇文章、`m` 条**有向**引用 `u → v`。",
        "从 **`1` 号点**出发，分别做 **DFS** 与 **BFS**。",
        "若有多个未访问邻居，**优先选编号最小**的。",
        "存在**重边/自环/环**，每点恰好输出 1 次。",
        "注意 `m <= 10^{6}`，务必**关同步快读**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.34)

    # 右侧：小样例有向图示意 (n=5)
    add_card(s, 656, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "手推样例图（`n = 5, m = 6`）", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    sp = {1: (780, 268), 2: (956, 240), 3: (956, 336), 4: (1116, 286), 5: (956, 434)}
    for u, v in [(1, 3), (1, 2), (2, 4), (3, 4), (1, 5), (3, 5)]:
        _draw_unit_arrow(s, sp[u][0], sp[u][1], sp[v][0], sp[v][1], 22, 23, color=T.TONES["mint"]["strong"], width_px=2.6)
    for u, (cx, cy) in sp.items():
        _draw_node(s, cx, cy, 22, str(u), tone="sky" if u == 1 else "white", size=19)

    add_rect(s, 684, 474, 504, 46, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 696, 476, 480, 42, "关键步骤：先对每个 `g[i]` 执行 **`sort`**！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 566, 1152, 78,
        "为什么这道题首选 **`vector` 邻接表** 而非链式前向星？因为需要 **`sort` 邻居编号**！",
        tone="sky", size=21,
    )
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_p5318_trace_dfs(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P5318 样例手推 (1/2)", "先排序邻接表，再从 `1` 号点手推 DFS 序列", kicker_size=18, title_size=38)

    # 左：排序前 vs 排序后邻接表
    add_card(s, 64, 152, 540, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 178, 488, 32, "排序后各点邻居 `g[i]`", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    adj_rows = [
        ("g[1]", ["2", "3", "5"], "sky"),
        ("g[2]", ["4"], "mint"),
        ("g[3]", ["4", "5"], "violet"),
        ("g[4]", [], "slate"),
        ("g[5]", [], "slate"),
    ]
    for idx, (lbl, vals, tn) in enumerate(adj_rows):
        ry = 232 + idx * 58
        add_rect(s, 96, ry, 86, 42, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=1.8, radius=9)
        add_text(s, 96, ry, 86, 42, lbl, size=17.5, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        if vals:
            add_array_strip(s, 206, ry, vals, cell_w=64, cell_h=42, gap=10, tones=[tn] * len(vals), size=18.5)
        else:
            add_text(s, 206, ry, 180, 42, "（无出边）", size=17.5, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE)

    # 右：DFS 递归过程 5 步
    add_card(s, 634, 152, 582, 386, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 662, 178, 526, 32, "DFS 一条路走到底（遇到已访问就跳过）", size=22, color=T.TONES["mint"]["text"], bold=True)
    steps = [
        "1. `dfs(1)`：输出 **`1`**，最小未访邻居 `2` → 深入 `dfs(2)`。",
        "2. `dfs(2)`：输出 **`2`**，唯一邻居 `4` → 深入 `dfs(4)`。",
        "3. `dfs(4)`：输出 **`4`**，无出边 → 回溯至 `2` → 回溯至 `1`。",
        "4. `dfs(1)` 选下个邻居 `3`：输出 **`3`**，`4` 已访 → 进 `dfs(5)`。",
        "5. `dfs(5)`：输出 **`5`**，回溯结束！",
    ]
    add_bullets(s, 662, 228, 526, 290, steps, size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.34)

    add_callout(
        s, 64, 566, 1152, 78,
        "最终 **DFS 输出序列**：**`1 2 4 3 5`**（每到新点立刻标记 `vis[u] = 1` 并输出！）",
        tone="mint", size=21.5,
    )
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_p5318_trace_bfs(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P5318 样例手推 (2/2)", "清零 `vis[]` 后，用队列手推 BFS 序列", kicker_size=18, title_size=38)

    steps = [
        ("1", "起点 `1` 入队", ["1"], "（待出队）", "sky"),
        ("2", "弹 `1`，推 `2 3 5`", ["2", "3", "5"], "1", "mint"),
        ("3", "弹 `2`，推 `4`", ["3", "5", "4"], "1 2", "violet"),
        ("4", "依次弹 `3 5 4`", ["∅"], "1 2 3 5 4", "amber"),
    ]
    for i, (num, title, q_items, out_txt, tone) in enumerate(steps):
        x = 64 + i * 294
        add_card(s, x, 152, 272, 366, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 16, 174, 240, num, title, tone=tone, r=17, num_size=16, title_size=19.5)
        add_text(s, x + 16, 236, 240, 28, "当前队列（左队头）", size=17, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)
        q_tones = [tone] + ["white"] * (len(q_items) - 1)
        add_array_strip(
            s, 0, 286, q_items, cell_w=62, cell_h=54, gap=10,
            tones=q_tones, size=22, center_in=(x, 272),
        )
        add_rect(s, x + 18, 386, 236, 104, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=12)
        add_text(s, x + 28, 396, 216, 28, "累计输出", size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 28, 430, 216, 44, out_txt, size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(
        s, 64, 546, 1152, 100,
        "对比两行输出：DFS = **`1 2 4 3 5`**（先深挖 `4`），BFS = **`1 2 3 5 4`**（先扫完 `1` 的全部邻居）！\n注意第 3 步弹 `3` 时，`4` 与 `5` 都已在队里标记 `vis = 1`，**绝不重复入队**！",
        tone="sky", size=20,
    )
    add_footer(s, 24, TOTAL, LABEL, size=15)


def slide_25_p5318_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P5318 代码 (1/5)", "全局声明与 `dfs(int u)` 递归遍历", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P5318_CODE[:13],
        title="p5318.cpp (1/5 · DFS)", hl_lines=[4, 8, 9, 11],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=16, h=444,
    )
    _add_dual_cards(
        s, 770, 152, 446, 444, 20,
        ("1", "逐行要点解析", [
            "`g[Maxn + 5]` 用 `vector` 存有向边。",
            "进门立刻 `vis[u] = 1` 并输出 `u`。",
            "邻居已按升序排好，顺序遍历即可。",
        ], "sky"),
        ("2", "重边与自环安全", [
            "重边：第 2 次遇到 `vis[v] == 1` 跳过。",
            "自环：自身 `vis[u]` 已置 1，自动忽略。",
        ], "mint"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 610, 1152, 46, "提醒：若 `n <= 10^{5}` 退化为长链，注意评测机栈空间通常足够（Linux 默认 8~64 MB）。", tone="amber", size=18.5)
    add_footer(s, 25, TOTAL, LABEL, size=15)


def slide_26_p5318_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P5318 代码 (2/5)", "`bfs(int st)` 前半：起点入队与出队输出", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P5318_CODE[13:23],
        title="p5318.cpp (2/5 · BFS 前半)", hl_lines=[4, 5, 8, 9],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=12, start_ln=14, title_size=16, h=420,
    )
    _add_dual_cards(
        s, 770, 152, 446, 420, 20,
        ("1", "起点入队铁律", [
            "第 17 行 `vis[st] = 1` 先标记，",
            "第 18 行再 `q.push(st)` 进队。",
        ], "sky"),
        ("2", "出队顺序即 BFS 序", [
            "每次取队头 `q.front()` 并弹出。",
            "按层输出保证距离起点由近到远。",
        ], "mint"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 596, 1152, 54, "千万别漏第 22 行 **`q.pop()`**，否则队头永远不出来，立刻死循环 TLE！", tone="pink", size=20)
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_p5318_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P5318 代码 (3/5)", "`bfs(int st)` 后半：邻居拓展与入队标记", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P5318_CODE[23:31],
        title="p5318.cpp (3/5 · BFS 后半)", hl_lines=[4, 5],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=24, title_size=16, h=400,
    )
    _add_dual_cards(
        s, 770, 152, 446, 400, 20,
        ("1", "核心两行并列", [
            "`vis[v] = 1;` 与 `q.push(v);`",
            "必须**成对绑定**在 `if (!vis[v])` 内！",
        ], "mint"),
        ("2", "变量快照核对", [
            "弹出 `2` 时，邻居 `4` 未访 → 入队。",
            "弹出 `3` 时，`4` 与 `5` 已标 `1` 跳过。",
        ], "violet"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 578, 1152, 72, "检查标准：整份代码里**每一次 `q.push(x)` 上面紧挨着一句 `vis[x] = 1`**！", tone="mint", size=20.5)
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_p5318_code_4(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P5318 代码 (4/5)", "`main()` 前半：快读、建有向图与排序", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P5318_CODE[31:45],
        title="p5318.cpp (4/5 · 读入排序)", hl_lines=[3, 4, 11, 14],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=32, title_size=16, h=472,
    )
    _add_dual_cards(
        s, 770, 152, 446, 472, 20,
        ("1", "为什么只加一条边？", [
            "文献引用 `u → v` 是**有向边**！",
            "只写 `g[u].push_back(v);`。",
            "误加反向边会彻底算错。",
        ], "amber"),
        ("2", "关同步防 TLE", [
            "本题 `m <= 10^{6}` 读入量极大。",
            "必加 `sync_with_stdio(false)`，",
            "并配 `cin.tie(0);`。",
        ], "sky"),
        bullet_size=19.5,
    )
    add_footer(s, 28, TOTAL, LABEL, size=15)


def slide_29_p5318_code_5(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P5318 代码 (5/5)", "`main()` 后半：清零 `vis[]` 再跑 BFS", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P5318_CODE[45:],
        title="p5318.cpp (5/5 · 输出)", hl_lines=[1, 3, 4],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=46, title_size=16, h=380,
    )
    _add_dual_cards(
        s, 770, 152, 446, 380, 20,
        ("1", "致命遗漏：清零 `vis`", [
            "跑完 `dfs(1)` 后 `vis` 全是 `1`。",
            "必须 `memset(vis, 0, sizeof(vis))`！",
        ], "pink"),
        ("2", "总时间复杂度", [
            "排序：约 `O(m log m)`。",
            "遍历：两次严格 `O(n + m)`。",
        ], "mint"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 560, 1152, 86, "边界提醒：题目要求**只从 `1` 号点出发**，不可达的文献不要输出！\n（如果题面换成“遍历整张图”，才需要外层 `for (int i = 1; i <= n; i++)`。）", tone="sky", size=20)
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_dfs_vs_bfs(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 遍历方法小结", "DFS vs BFS：遇到图论题怎么挑？", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 344,
        headers=["对比维度", "深度优先搜索（DFS）", "广度优先搜索（BFS）"],
        rows=[
            ["底层结构", "系统递归栈（代码极短）", "显式队列 `queue<int>`"],
            ["搜索特点", "一条路撞南墙再回溯", "像水波一样逐层向外扩"],
            ["无权最短路", "不能直接求最短路", "**首次到达即最短路**"],
            ["防爆栈能力", "超深链状图可能 RE", "**天然迭代，绝不爆栈**"],
            ["典型应用", "连通块 / 判环 / 树上 DP", "迷宫 / 最少步数 / 拓扑序"],
        ],
        col_widths=[240, 456, 456],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=[None, "sky", "mint", "amber", None],
    )

    add_callout(
        s, 64, 528, 1152, 112,
        "实战经验：两者时间复杂度都是 **`O(n + m)`**！\n求**最少步数 / 最短边数**必用 BFS；图深度极深（`n >= 2 × 10^{5}` 怕爆栈）优先用 BFS！",
        tone="violet", size=20.5,
    )
    add_footer(s, 30, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 31-41: 模块 4 二分图定义、奇环等价与 DFS/BFS 两种判定
# =====================================================================
def slide_31_bipartite_def(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 什么是二分图？", "把所有顶点染成**黑白两色**，每条边两端必异色", kicker_size=18, title_size=38)

    # 左：合法二分图
    add_card(s, 64, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 32, "√ 是二分图（所有边横跨左右）", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    L = [(220, 266), (220, 352), (220, 438)]
    R = [(468, 266), (468, 352), (468, 438)]
    for li, ri in [(0, 0), (0, 2), (1, 0), (1, 1), (2, 1), (2, 2)]:
        add_line(s, L[li][0], L[li][1], R[ri][0], R[ri][1], color=T.TONES["mint"]["strong"], width_px=2.6)
    for i, (cx, cy) in enumerate(L, 1):
        _draw_node(s, cx, cy, 23, str(i), tone="sky", size=19)
    for i, (cx, cy) in enumerate(R, 4):
        _draw_node(s, cx, cy, 23, str(i), tone="pink", size=19)
    add_text(s, 148, 476, 144, 28, "左部 A（色 1）", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 396, 476, 144, 28, "右部 B（色 2）", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 右：非二分图（三角形）
    add_card(s, 656, 152, 560, 386, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 32, "不是二分图（出现同色冲突边）", size=23, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    tri = [(936, 266), (816, 424), (1056, 424)]
    add_line(s, tri[0][0], tri[0][1], tri[1][0], tri[1][1], color=T.CARD_BORDER, width_px=2.8)
    add_line(s, tri[0][0], tri[0][1], tri[2][0], tri[2][1], color=T.CARD_BORDER, width_px=2.8)
    add_line(s, tri[1][0], tri[1][1], tri[2][0], tri[2][1], color=T.TONES["pink"]["strong"], width_px=4.8)
    _draw_node(s, tri[0][0], tri[0][1], 24, "1", tone="sky", size=19)
    _draw_node(s, tri[1][0], tri[1][1], 24, "2", tone="pink", size=19)
    _draw_node(s, tri[2][0], tri[2][1], 24, "3", tone="pink", size=19)
    add_chip(s, 846, 406, 180, 36, "冲突！2 和 3 同色", tone="pink", size=16.5)
    add_text(s, 684, 476, 504, 28, "无论怎么换色，三角形里必有一条同色边！", size=18, color=T.TONES["pink"]["text"], align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 566, 1152, 78,
        "形式化定义：存在划分 `V = A 并 B` 且 `A 交 B 为空`，使得图上**每条边恰好一端在 `A`、一端在 `B`**！",
        tone="sky", size=20.5,
    )
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_bipartite_modeling(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分图建模直觉", "遇到哪三类题，第一反应就是二分图？", kicker_size=18, title_size=38)

    # 卡片 1：冲突分组
    add_card(s, 64, 152, 360, 386, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 178, 312, 32, "1. 冲突 / 敌人分组", size=22.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _draw_node(s, 168, 288, 24, "甲", tone="sky", size=18)
    _draw_node(s, 320, 288, 24, "乙", tone="pink", size=18)
    add_line(s, 192, 288, 296, 288, color=T.TONES["pink"]["strong"], width_px=3.0)
    add_text(s, 194, 248, 100, 26, "有矛盾", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_bullets(s, 92, 356, 304, 164, [
        "把对象分进 **A / B 两组**。",
        "有矛盾的两人必须异组。",
        "例：洛谷 P1525 关押罪犯。",
    ], size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    # 卡片 2：棋盘黑白格
    add_card(s, 460, 152, 360, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 484, 178, 312, 32, "2. 棋盘黑白格模型", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    hl_cb = {(r, c): ("sky" if (r + c) % 2 == 0 else "white") for r in range(3) for c in range(3)}
    add_grid(s, 570, 224, [["", "", ""], ["", "", ""], ["", "", ""]], cell_size=42, gap=4, highlights=hl_cb)
    add_bullets(s, 488, 368, 304, 152, [
        "相邻格子 `(r+c)` 奇偶不同。",
        "天然构成二分图！",
        "多米诺骨牌覆盖常用。",
    ], size=18.5, bullet_color=T.PRIMARY, space_after=8)

    # 卡片 3：人岗/双边匹配
    add_card(s, 856, 152, 360, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 880, 178, 312, 32, "3. 人岗 / 课程匹配", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    for idx, (ly, ry) in enumerate([(256, 256), (316, 316)]):
        add_line(s, 964, ly, 1108, ry, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_line(s, 964, 256, 1108, 316, color=T.CARD_BORDER, width_px=2.4)
    _draw_node(s, 964, 256, 23, "人1", tone="sky", size=16)
    _draw_node(s, 964, 316, 23, "人2", tone="sky", size=16)
    _draw_node(s, 1108, 256, 23, "岗A", tone="mint", size=16)
    _draw_node(s, 1108, 316, 23, "岗B", tone="mint", size=16)
    add_bullets(s, 884, 368, 304, 152, [
        "左边选对象，右边选目标。",
        "同侧之间绝不连边。",
        "进阶：匈牙利最大匹配。",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_callout(
        s, 64, 566, 1152, 78,
        "建模信号词：**“分成两队”“互不冲突”“每条边恰选一端”“黑白染色”** → 立刻往二分图想！",
        tone="amber", size=20.5,
    )
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_33_even_cycle(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 奇环等价定理 (1/2)", "偶环：交替染色绕一圈，刚好回到原色！", kicker_size=18, title_size=38)

    # 左：4 环
    add_card(s, 64, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 32, "4 环（偶数长度）→ √ 完美交替", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    sq = [(240, 266), (448, 266), (448, 422), (240, 422)]
    for i in range(4):
        add_line(s, sq[i][0], sq[i][1], sq[(i + 1) % 4][0], sq[(i + 1) % 4][1], color=T.TONES["mint"]["strong"], width_px=3.2)
    for i, (cx, cy) in enumerate(sq):
        _draw_node(s, cx, cy, 24, str(i + 1), tone="sky" if i % 2 == 0 else "pink", size=19)
    add_text(s, 92, 476, 504, 34, "1(蓝)→2(粉)→3(蓝)→4(粉)→**1(蓝) 无冲突!**", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 右：6 环
    add_card(s, 656, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "6 环（偶数长度）→ √ 完美交替", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    import math
    hex_pts = [(936 + 108 * math.cos(math.radians(-90 + 60 * i)), 344 + 88 * math.sin(math.radians(-90 + 60 * i))) for i in range(6)]
    for i in range(6):
        add_line(s, hex_pts[i][0], hex_pts[i][1], hex_pts[(i + 1) % 6][0], hex_pts[(i + 1) % 6][1], color=T.TONES["mint"]["strong"], width_px=3.2)
    for i, (cx, cy) in enumerate(hex_pts):
        _draw_node(s, cx, cy, 22, str(i + 1), tone="sky" if i % 2 == 0 else "pink", size=18)
    add_text(s, 684, 476, 504, 34, "走 6 步翻转 6 次，回到起点还是蓝！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 566, 1152, 78,
        "核心规律：每走 1 条边颜色翻转 1 次（`1 → 2 → 1 → 2`）；**走偶数步，颜色一定变回自己！**",
        tone="sky", size=21,
    )
    add_footer(s, 33, TOTAL, LABEL, size=15)


def slide_34_odd_cycle_theorem(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 奇环等价定理 (2/2)", "奇环必撞色：二分图 **当且仅当** 不含奇环！", kicker_size=18, title_size=38)

    # 左：5 环必冲突
    add_card(s, 64, 152, 560, 386, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 178, 504, 32, "5 环（奇数长度）→ 必然撞色！", size=23, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    import math
    pent = [(344 + 114 * math.cos(math.radians(-90 + 72 * i)), 352 + 96 * math.sin(math.radians(-90 + 72 * i))) for i in range(5)]
    for i in range(5):
        col = T.TONES["pink"]["strong"] if i == 4 else T.CARD_BORDER
        add_line(s, pent[i][0], pent[i][1], pent[(i + 1) % 5][0], pent[(i + 1) % 5][1], color=col, width_px=5.0 if i == 4 else 2.8)
    for i, (cx, cy) in enumerate(pent):
        _draw_node(s, cx, cy, 23, str(i + 1), tone="sky" if i % 2 == 0 else "pink", size=19)
    add_chip(s, 112, 252, 134, 34, "5-1 同蓝撞色", tone="pink", size=16)
    add_text(s, 92, 476, 504, 34, "1(蓝)→2(粉)→3(蓝)→4(粉)→5(蓝)→**1(蓝)!**", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 右：定理与推论
    _add_dual_cards(
        s, 656, 152, 560, 386, 20,
        ("1", "为什么是“当且仅当”？", [
            "**无奇环 → 可染**：交替染必无冲突。",
            "**有奇环 → 必撞**：绕奇数步必变反色！",
        ], "violet"),
        ("2", "两个超实用推论", [
            "**树与森林**无环 → 必是二分图！",
            "**自环** `(u, u)` 是 `1` 环 → 非二分图！",
        ], "mint"),
        bullet_size=19.5,
    )

    add_callout(
        s, 64, 566, 1152, 78,
        "这个等价定理把抽象的“二分图性质”直接变成了**一遍 `O(n + m)` 黑白染色检查**！",
        tone="sky", size=21,
    )
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_35_coloring_principle(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 黑白染色算法原理", "色值 `0 / 1 / 2` 与 **`3 - c`** 一行反转技巧", kicker_size=18, title_size=38)

    # 上部三张状态卡
    states = [
        ("`col[u] = 0`", "尚未染色", "相当于 `vis[u] == 0`，\n遇到它就染反色并继续搜！", "slate", 64),
        ("`col[u] = 1`", "蓝组（集合 A）", "它的所有邻居必须染 **`3 - 1 = 2`**；\n若邻居中已有 `1` → 冲突！", "sky", 460),
        ("`col[u] = 2`", "粉组（集合 B）", "它的所有邻居必须染 **`3 - 2 = 1`**；\n若邻居中已有 `2` → 冲突！", "pink", 856),
    ]
    for code_lbl, title, desc, tn, x in states:
        add_card(s, x, 152, 360, 232, tone="white", radius=16, accent_top=T.TONES[tn]["strong"])
        add_chip(s, x + 98, 176, 164, 40, code_lbl, tone=tn, size=18)
        add_text(s, x + 24, 228, 312, 32, title, size=22.5, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 24, 272, 312, 92, desc, size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.38)

    # 下部：多连通块流程
    add_card(s, 64, 412, 1152, 144, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 428, 1092, 30, "千万别忘了：整张图可能分裂成好几个“小岛”！", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 468, 1092, 74, [
        "哪怕块 1（含 `1` 号点）是合法二分图，块 2 也可能藏着一个**三角形奇环**！",
        "主函数必须循环 **`for (int i = 1; i <= n; i++) if (!col[i])`** 逐块染完，全部通过才算 YES！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=8)

    add_callout(
        s, 64, 578, 1152, 72,
        "小技巧：**`col[]` 一鱼两吃**——既当访问标记 `vis[]`，又存颜色 `1 / 2`，省一个数组！",
        tone="mint", size=20.5,
    )
    add_footer(s, 35, TOTAL, LABEL, size=15)


def slide_36_bip_dfs_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分图 DFS 判定 (1/4)", "链式前向星声明与 `add(u, v)` 加边", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, BIP_DFS_CODE[:12],
        title="bip_dfs.cpp (1/4 · 建图)", hl_lines=[3, 5, 6, 9, 10, 11],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=16, h=440,
    )
    _add_dual_cards(
        s, 770, 152, 446, 440, 20,
        ("1", "数组大小核对", [
            "`Maxm` 开 **`400000`**（无向图翻倍）。",
            "`col[]` 取代 `vis[]`，省空间！",
        ], "amber"),
        ("2", "无需边权 `w[]`", [
            "二分图判定只关心连边关系。",
            "去掉 `w[]` 让代码更清爽。",
        ], "sky"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 608, 1152, 46, "核心复习：无向图每条输入边要调用两次 `add`，`cnt` 最高涨到 `2m`。", tone="mint", size=19.5)
    add_footer(s, 36, TOTAL, LABEL, size=15)


def slide_37_bip_dfs_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分图 DFS 判定 (2/4)", "`bool dfs(int u, int c)`：递归交替染色", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, BIP_DFS_CODE[12:28],
        title="bip_dfs.cpp (2/4 · 染色)", hl_lines=[3, 7, 9, 12, 13],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=13, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 152, 446, 492, 20,
        ("1", "邻居 `v` 的两种分支", [
            "`!col[v]`：没染过 → 递归染 `3 - c`。",
            "子调用返回 `false` → **一路透传退出**。",
            "`col[v] == c`：撞色 → **发现奇环！**",
        ], "sky"),
        ("2", "含自环也会被拦截", [
            "若存在自环 `(u, u)`，循环遇到 `v = u`。",
            "此时 `col[u]` 刚被置为 `c`，",
            "立刻触发 `col[v] == c` 返回 `false`！",
        ], "pink"),
        bullet_size=19.5,
    )
    add_footer(s, 37, TOTAL, LABEL, size=15)


def slide_38_bip_dfs_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分图 DFS 判定 (3/4)", "`main()` 前半：快读与读入无向边", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, BIP_DFS_CODE[28:41],
        title="bip_dfs.cpp (3/4 · 读入)", hl_lines=[11, 12],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=29, title_size=16, h=440,
    )
    _add_dual_cards(
        s, 770, 152, 446, 440, 20,
        ("1", "双向加边铁律", [
            "第 39 行 `add(u, v);`",
            "第 40 行 `add(v, u);`",
            "漏写任何一行都会误判奇环！",
        ], "pink"),
        ("2", "复杂度预估", [
            "读入与加边严格 `O(n + m)`。",
            "配合快读 `m = 2 × 10^{5}` 秒过。",
        ], "mint"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 608, 1152, 46, "小检查：如果本题有多组测试数据，读入 `n, m` 前记得清零 `cnt`、`head[1..n]`、`col[1..n]`！", tone="amber", size=19)
    add_footer(s, 38, TOTAL, LABEL, size=15)


def slide_39_bip_dfs_4(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分图 DFS 判定 (4/4)", "`main()` 后半：扫遍所有连通块防漏判", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, BIP_DFS_CODE[41:],
        title="bip_dfs.cpp (4/4 · 判定)", hl_lines=[2, 3, 4],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=42, title_size=16, h=340,
    )
    _add_dual_cards(
        s, 770, 152, 446, 340, 20,
        ("1", "短路求值顺序", [
            "必须先写 `!col[i]` 再写 `!dfs(i, 1)`。",
            "已染色的点绝不重复染！",
        ], "sky"),
        ("2", "孤立点安全", [
            "孤立点染成 `1` 后直接返回 `true`。",
            "没有任何冲突边。",
        ], "mint"),
        bullet_size=19.5,
    )
    add_callout(
        s, 64, 526, 1152, 112,
        "完整 `DFS` 版二分图判定总时间复杂度：**`O(n + m)`**，空间复杂度：**`O(n + m)`**！\n如果是长链图担心递归爆栈？下一页立刻解锁 **BFS 迭代版写法**！",
        tone="violet", size=20.5,
    )
    add_footer(s, 39, TOTAL, LABEL, size=15)


def slide_40_bip_bfs_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分图 BFS 判定 (1/2)", "队列 BFS 染色函数（前 15 行）：天然防爆栈", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, BIP_BFS_CODE[12:27],
        title="bip_bfs.cpp (1/2 · 队列)", hl_lines=[4, 5, 13, 15],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=13, title_size=16, h=476,
    )
    _add_dual_cards(
        s, 770, 152, 446, 476, 20,
        ("1", "和 DFS 的唯一差别", [
            "不用递归传参数 `c`，",
            "起点入队前直接 `col[st] = 1;`。",
            "扩展邻居时读取 `col[u]`！",
        ], "sky"),
        ("2", "入队瞬间就染色", [
            "遇到未染色的 `v`：",
            "立刻写 **`col[v] = 3 - col[u];`**",
            "然后再 `q.push(v);` 防重复！",
        ], "mint"),
        bullet_size=19.5,
    )
    add_footer(s, 40, TOTAL, LABEL, size=15)


def slide_41_bip_bfs_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分图 BFS 判定 (2/2)", "BFS 染色收尾与 DFS / BFS 判定写法对比", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, BIP_BFS_CODE[27:35],
        title="bip_bfs.cpp (2/2 · 冲突判定)", hl_lines=[1, 3, 4],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=28, title_size=16, h=360,
    )
    _add_dual_cards(
        s, 770, 152, 446, 360, 20,
        ("1", "主函数只需改 1 处", [
            "把 `dfs(i, 1)` 换成 `bfs(i)`。",
            "其余建图与扫全图完全一致！",
        ], "mint"),
        ("2", "何时改用 BFS 版？", [
            "大图 `n >= 2 × 10^{5}` 怕爆栈。",
            "（或题目本来就要按层求距离。）",
        ], "amber"),
        bullet_size=19.5,
    )
    add_callout(
        s, 64, 540, 1152, 102,
        "小对比：DFS 版短 5 行、适合同时做回溯/统计；BFS 版**绝对不爆栈**，比赛遇大图更稳！\n两份代码均已完成 `-Wall -Wextra -Werror` 严格编译与边界测试。",
        tone="sky", size=20,
    )
    add_footer(s, 41, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 42-47: 例题 2 洛谷 P1330《封锁阳光大学》
# =====================================================================
def slide_42_p1330_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 思路：洛谷 P1330", "封锁阳光大学：河蟹封锁转化为黑白染色", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题意与约束（`n <= 10^{4}, m <= 10^{5}`）", size=22.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 286, [
        "在部分点放“河蟹”封锁相连的所有边。",
        "条件①：每条边**至少 1 端**放河蟹。",
        "条件②：**相邻两点不能同时**放河蟹。",
        "合起来等价于：**每条边恰好 1 端放，1 端不放！**",
        "求最少河蟹数；无解输出 **`Impossible`**。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "核心转化：二分图染色 + 取 `min`", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 228, 504, 286, [
        "把放河蟹看作**色 1**（共 `c1` 个），\n不放看作**色 2**（共 `c2` 个）。",
        "一旦某个连通块定下起点颜色，\n**整个块的染色方案唯一确定**！",
        "方案 A 放 `c1` 个；方案 B 放 `c2` 个。",
        "各连通块**互相独立**，每块选 **`min(c1, c2)`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.34)

    add_callout(
        s, 64, 566, 1152, 78,
        "只要有**任意一个连通块**染色冲突（含奇环），立刻输出 **`Impossible`** 并结束程序！",
        tone="pink", size=21,
    )
    add_footer(s, 42, TOTAL, LABEL, size=15)


def slide_43_p1330_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · P1330 样例手推图解", "每个连通块独立统计 `c1, c2`，分别取 `min`", kicker_size=18, title_size=38)

    # 块 1：星形图 (c1=1, c2=4 -> min=1)
    add_card(s, 64, 152, 468, 360, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 176, 420, 30, "连通块 1（星形，5 点 4 边）", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    ctr = (298, 304)
    leaves = [(196, 250), (400, 250), (196, 358), (400, 358)]
    for lx, ly in leaves:
        add_line(s, ctr[0], ctr[1], lx, ly, color=T.PRIMARY_LIGHT, width_px=2.8)
    _draw_node(s, ctr[0], ctr[1], 24, "1", tone="sky", size=19)
    for i, (lx, ly) in enumerate(leaves, 2):
        _draw_node(s, lx, ly, 21, str(i), tone="pink", size=18)
    add_rect(s, 96, 408, 404, 80, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 108, 414, 380, 68, "`c1 = 1`（蓝），`c2 = 4`（粉）\n选 **`min(1, 4) = 1`** 只河蟹！", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 块 2：单边 (c1=1, c2=1 -> min=1)
    add_card(s, 558, 152, 316, 360, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 580, 176, 272, 30, "连通块 2（1 条边）", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_line(s, 650, 304, 782, 304, color=T.TONES["mint"]["strong"], width_px=3.0)
    _draw_node(s, 650, 304, 24, "6", tone="sky", size=19)
    _draw_node(s, 782, 304, 24, "7", tone="pink", size=19)
    add_rect(s, 584, 408, 264, 80, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 594, 414, 244, 68, "`c1 = 1`，`c2 = 1`\n选 **`min(1, 1) = 1`**！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 块 3：孤立点 (c1=1, c2=0 -> min=0)
    add_card(s, 900, 152, 316, 360, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 922, 176, 272, 30, "连通块 3（孤立点）", size=21.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _draw_node(s, 1058, 304, 24, "8", tone="sky", size=19)
    add_rect(s, 926, 408, 264, 80, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], radius=12)
    add_text(s, 936, 414, 244, 68, "`c1 = 1`，`c2 = 0`\n选 **`min(1, 0) = 0`**！", size=19, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(
        s, 64, 540, 1152, 102,
        "总最少河蟹数：`ans = 1 + 1 + 0 = 2`！\n注意块 3 孤立点**没有相连的边**，不用放河蟹，公式 **`min(1, 0) = 0`** 自动处理得完美无瑕！",
        tone="mint", size=20.5,
    )
    add_footer(s, 43, TOTAL, LABEL, size=15)


def slide_44_p1330_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · P1330 代码 (1/4)", "数组定义、计数器 `c1, c2` 与 `add(u, v)`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1330_CODE[:13],
        title="p1330.cpp (1/4 · 定义)", hl_lines=[3, 7, 10, 11, 12],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=16, h=454,
    )
    _add_dual_cards(
        s, 770, 152, 446, 454, 20,
        ("1", "`Maxm = 200000` 原因", [
            "题面 `m <= 10^{5}` 且为**无向图**。",
            "双向加边至少需要 `2 × 10^{5}`。",
        ], "pink"),
        ("2", "`c1` 与 `c2` 的含义", [
            "统计**当前连通块**内色 1 和色 2",
            "各有多少个顶点。",
            "换新块时必须清零！",
        ], "sky"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 618, 1152, 42, "习惯检查：定义好 `Maxn = 10000, Maxm = 200000` 后，开数组统一加 `+ 5` 防边界！", tone="amber", size=18.5)
    add_footer(s, 44, TOTAL, LABEL, size=15)


def slide_45_p1330_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · P1330 代码 (2/4)", "`bool dfs(int u, int c)`：染色同时累加人数", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1330_CODE[13:29],
        title="p1330.cpp (2/4 · 染色计数)", hl_lines=[3, 4, 10, 12],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=14, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 152, 446, 492, 20,
        ("1", "第 17 行三目写法", [
            "`c == 1 ? c1++ : c2++;`",
            "等价于 `if (c == 1) c1++;`",
            "`else c2++;`，统计两色个数。",
        ], "mint"),
        ("2", "撞色立刻终止", [
            "遇到已染同色 `col[v] == c`，",
            "说明此块含奇环 → 返回 `false`。",
            "外层收到后直接输出 `Impossible`。",
        ], "pink"),
        bullet_size=19.5,
    )
    add_footer(s, 45, TOTAL, LABEL, size=15)


def slide_46_p1330_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · P1330 代码 (3/4)", "`main()` 前半：快读并建立无向街道图", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1330_CODE[29:42],
        title="p1330.cpp (3/4 · 建图)", hl_lines=[11, 12],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=30, title_size=16, h=454,
    )
    _add_dual_cards(
        s, 770, 152, 446, 454, 20,
        ("1", "双向加边核对", [
            "街道是无向的，双向封锁！",
            "`add(u, v);` 和 `add(v, u);`",
            "两条边缺一不可。",
        ], "sky"),
        ("2", "读题小坑提示", [
            "本题没有保证校园是连通的！",
            "且可能存在重边（对染色无碍，",
            "但 `Maxm` 仍需 `>= 2m`）。",
        ], "amber"),
        bullet_size=19.5,
    )
    add_callout(s, 64, 618, 1152, 42, "无向图易错检查：每条输入边都加了两次，时间复杂度 `O(n + m)` 稳过 `m = 10^{5}`！", tone="mint", size=18.5)
    add_footer(s, 46, TOTAL, LABEL, size=15)


def slide_47_p1330_code_4(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · P1330 代码 (4/4)", "`main()` 后半：逐块清零、`Impossible` 与求和", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1330_CODE[42:],
        title="p1330.cpp (4/4 · 答案汇总)", hl_lines=[6, 7, 9, 12],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=43, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 152, 446, 492, 20,
        ("1", "必记第 48 行清零", [
            "每次进入新连通块前：",
            "**`c1 = 0, c2 = 0;`**",
            "忘清零会把上一块重复累加！",
        ], "pink"),
        ("2", "输出大小写核对", [
            "无解必须输出 **`Impossible`**",
            "（首字母大写 `I`，其余小写）。",
            "直接 `return 0;` 防多输出！",
        ], "mint"),
        bullet_size=19.5,
    )
    add_footer(s, 47, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 48-49: 四段式避坑卡 (6 张)
# =====================================================================
def slide_48_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑卡 (1/2)", "存图与遍历三大高频 Bug 四段式避坑卡", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "无向图只加单向边",
        "读入无向边 `(u, v)`\n只写了一次 `add`",
        "图变成残缺单向图\n连通块与染色全错",
        "`add(u, v);`\n`add(v, u);`",
        "无向加两次\n有向加一次",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "链式前向星开 `m` 没开 `2m`",
        "无向图忘记边数翻倍\n直接开 `to[Maxm]` = `m`",
        "`cnt` 越界写坏 `head[]`\n引发玄学 WA 或 RE",
        "`#define Maxm 200000`\n（设为 `2 × m + 5`）",
        "无向边翻倍\n边数组双倍",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "BFS 出队才标 `vis[]` 或漏 `vis[]`",
        "把 `vis[v] = 1` 写在\n`q.pop()` 之后",
        "同一顶点重复入队\n边多直接 TLE / MLE",
        "`vis[v] = 1;`\n`q.push(v);` 成对写",
        "有环必判访\n入队立刻标",
        tone="violet",
    )
    add_footer(s, 48, TOTAL, LABEL, size=15)


def slide_49_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑卡 (2/2)", "二分图与多测三大高频 Bug 四段式避坑卡", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "二分图只从 `1` 号点开始染",
        "默认整张图连通\n直接调用 `dfs(1, 1)`",
        "漏掉不连通的奇环块\n把 NO 误判成 YES",
        "`for (i=1..n)`\n`if (!col[i]) dfs(i,1);`",
        "图不保连通\n外层扫全图",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "P1330 忘清零 `c1, c2` 或漏 `min`",
        "换新块没重置计数器\n或只加 `c1` 没取小",
        "前面块的点数重复算\n答案明显偏大 WA",
        "`c1 = 0, c2 = 0;`\n`ans += min(c1, c2);`",
        "新块先归零\n两色取最小",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "多测忘清空 `head / cnt / vis / col`",
        "用全局数组跑多组数据\n下一组残留旧链表",
        "新边挂到旧图链表上\n结果混乱甚至死循环",
        "`cnt = 0;` 并清零\n`1..n` 的 `head/vis/col`",
        "多测开局清\n计数表头零",
        tone="sky",
    )
    add_footer(s, 49, TOTAL, LABEL, size=15)


# =====================================================================
# Slide 50: 小结与练习建议
# =====================================================================
def slide_50_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 总结与练习建议", "一页回顾第 20 讲 & 课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "核心知识卡片速览", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 316, [
        "**握手定理**：`sum deg = 2m`；奇度点必偶数个。",
        "**三大存图**：矩阵 / `vector` / 链式前向星。",
        "**前向星**：`to[++cnt]=v; nex[cnt]=head[u];`\n`head[u]=cnt;`（无向图数组开 **`2m`**！）",
        "**防环遍历**：DFS 进门标；BFS **入队标**。",
        "**二分图**：无奇环；`3 - c` 染色扫全图！",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 152, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "第 20 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 682, 224, 508, 286,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P5318", "查找文献", "排序 + DFS/BFS"],
            ["P3916", "图的遍历", "反向建图 + DFS"],
            ["P1330", "封锁阳光大学", "染色 + `min(c1,c2)`"],
            ["P1525", "关押罪犯", "二分答案 + 二分图"],
            ["P3386", "二分图最大匹配", "进阶：匈牙利算法"],
        ],
        col_widths=[104, 194, 210],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 684, 518, 504, 34,
        "下一讲预告（第 21 讲）：**拓扑排序与最短路算法**",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 588, 1152, 62,
        "图论大门已完全敞开！后续最短路、最小生成树、拓扑排序全靠今天这套存图与遍历模板！",
        tone="mint", size=20.5,
    )
    add_footer(s, 50, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_graph_types,
        slide_04_simple_multi_loop,
        slide_05_path_cycle_cc,
        slide_06_degrees,
        slide_07_handshaking_lemma,
        slide_08_adj_matrix_visual,
        slide_09_adj_matrix_code,
        slide_10_adj_list_vec_visual,
        slide_11_adj_list_vec_code,
        slide_12_fstar_roles,
        slide_13_fstar_step12,
        slide_14_fstar_step34,
        slide_15_fstar_traversal,
        slide_16_fstar_code,
        slide_17_storage_compare,
        slide_18_directed_undirected_sizing,
        slide_19_graph_vs_tree_vis,
        slide_20_dfs_cc,
        slide_21_bfs_mark_timing,
        slide_22_p5318_intro,
        slide_23_p5318_trace_dfs,
        slide_24_p5318_trace_bfs,
        slide_25_p5318_code_1,
        slide_26_p5318_code_2,
        slide_27_p5318_code_3,
        slide_28_p5318_code_4,
        slide_29_p5318_code_5,
        slide_30_dfs_vs_bfs,
        slide_31_bipartite_def,
        slide_32_bipartite_modeling,
        slide_33_even_cycle,
        slide_34_odd_cycle_theorem,
        slide_35_coloring_principle,
        slide_36_bip_dfs_1,
        slide_37_bip_dfs_2,
        slide_38_bip_dfs_3,
        slide_39_bip_dfs_4,
        slide_40_bip_bfs_1,
        slide_41_bip_bfs_2,
        slide_42_p1330_idea,
        slide_43_p1330_trace,
        slide_44_p1330_code_1,
        slide_45_p1330_code_2,
        slide_46_p1330_code_3,
        slide_47_p1330_code_4,
        slide_48_pitfalls_1,
        slide_49_pitfalls_2,
        slide_50_summary,
    ]:
        fn(prs)
    assert len(prs.slides) == TOTAL, f"Expected {TOTAL} slides, got {len(prs.slides)}"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
