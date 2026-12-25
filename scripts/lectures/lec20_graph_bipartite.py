"""生成第 20 讲 PPTX：图论基础、存图与二分图判定（CinnamoFan 天空浅蓝白主题，19 页）."""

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
    add_footer,
    add_grid,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 20 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "20-图论基础、存图与二分图判定.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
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

BIPARTITE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "#define Maxm 400000",
    "using namespace std;",
    "int head[Maxn + 5], to[Maxm + 5], nex[Maxm + 5], tot;",
    "int col[Maxn + 5];",
    "void add(int u, int v)",
    "{",
    "    to[++tot] = v;",
    "    nex[tot] = head[u];",
    "    head[u] = tot;",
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

P1330_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10000",
    "#define Maxm 200000",
    "using namespace std;",
    "int head[Maxn + 5], to[Maxm + 5], nex[Maxm + 5], tot;",
    "int col[Maxn + 5], c1, c2;",
    "void add(int u, int v)",
    "{",
    "    to[++tot] = v;",
    "    nex[tot] = head[u];",
    "    head[u] = tot;",
    "}",
    "bool dfs(int u, int c)",
    "{",
    "    col[u] = c;",
    "    if (c == 1)",
    "        c1++;",
    "    else",
    "        c2++;",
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


def _draw_node(slide, cx, cy, r, label, tone="sky", size=16):
    from ppt_kit.components import _set_line_spacing, _set_run_font
    tn = T.TONES[tone]
    shp = add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.0)
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    _set_line_spacing(p, 1.0)
    run = p.add_run()
    run.text = str(label)
    _set_run_font(run, T.F_CODE, size, tn["text"], bold=True)
    return shp


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 20 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "图论基础、存图\n与二分图判定", size=48, color=T.TEXT, bold=True, line_spacing=1.24)
    add_text(s, 72, 366, 620, 34, "Graph Basics, Storage & Bipartite Check", size=18.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "掌握**邻接矩阵、`vector` 邻接表、链式前向星**\n三大存图武器，用黑白染色秒判二分图与奇环！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 156, 38, "链式前向星", tone="sky", size=15)
    add_chip(s, 242, 536, 156, 38, "DFS / BFS", tone="mint", size=15)
    add_chip(s, 412, 536, 156, 38, "二分图染色", tone="pink", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：二分图双色连边（先画边，再画圆点）
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 198, 406, 24, "二分图：所有边只在 **异色点** 之间相连", size=14.8, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    left_pts = [(860, 266), (860, 336), (860, 406)]
    right_pts = [(1094, 266), (1094, 336), (1094, 406)]
    for li, ri in [(0, 0), (0, 1), (1, 1), (1, 2), (2, 0), (2, 2)]:
        add_line(s, left_pts[li][0], left_pts[li][1], right_pts[ri][0], right_pts[ri][1], color=T.PRIMARY_LIGHT, width_px=2.3)
    for i, (cx, cy) in enumerate(left_pts, 1):
        _draw_node(s, cx, cy, 20, str(i), tone="sky", size=16)
    for i, (cx, cy) in enumerate(right_pts, 4):
        _draw_node(s, cx, cy, 20, str(i), tone="pink", size=16)
    add_text(s, 820, 434, 80, 22, "色 1", size=14, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 1054, 434, 80, 22, "色 2", size=14, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 466, 390, 46, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=12)
    add_text(s, 796, 468, 362, 42, "链式前向星：`head[] · to[] · nex[] · w[]`", size=14.6, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 784, 526, 386, 38, "配套：洛谷 P5318 查找文献 & P1330 封锁", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "图论基础与度数", "理解顶点/边、有向/无向/带权图、\n入度/出度、重边/自环与握手定理。", "sky", 64, 158),
        ("02", "三大存图方式大比拼", "吃透邻接矩阵、`vector` 邻接表与\n竞赛高频神器 **链式前向星**！", "violet", 656, 158),
        ("03", "图遍历与连通块", "掌握带 `vis[]` 的 DFS / BFS 遍历，\nAC 洛谷 P5318《查找文献》。", "mint", 64, 348),
        ("04", "黑白染色判二分图", "理解奇环等价定理，写出完整染色判定，\n拿下洛谷 P1330《封锁阳光大学》！", "pink", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "本讲是从“树”走向“一般图”的第一站：学会**存图 + 防环 + 染色**，后续最短路/拓扑/最小生成树全靠它！", tone="sky", size=17.8)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_graph_terms(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 图的基本概念", "图 `G = (V, E)`：点集 `V` 和边集 `E` 的组合")

    cards = [
        ("无向图", "边没有方向：`(u, v)` 双向可达\n如：双向公路、微信好友关系。", "sky", 64),
        ("有向图", "边有方向：`u → v` 单向通行\n如：关注列表、先修课程依赖。", "violet", 460),
        ("带权图", "每条边带数值 `w`（距离/费用）\n如：城市高速里程、航班票价。", "mint", 856),
    ]
    for title, desc, tone, x in cards:
        add_card(s, x, 156, 360, 300, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 24, 180, 312, 30, title, size=21, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)

        # 小图示意（先画线/箭头，再画圆点）
        c1, c2, c3 = (x + 100, 266), (x + 260, 266), (x + 180, 338)
        if title == "无向图":
            add_line(s, c1[0], c1[1], c2[0], c2[1], color=T.PRIMARY, width_px=2.5)
            add_line(s, c1[0], c1[1], c3[0], c3[1], color=T.PRIMARY, width_px=2.5)
            add_line(s, c2[0], c2[1], c3[0], c3[1], color=T.PRIMARY, width_px=2.5)
        elif title == "有向图":
            add_arrow(s, c1[0] + 18, c1[1], c2[0] - 20, c2[1], color=T.TONES["violet"]["strong"], width_px=2.5)
            add_arrow(s, c2[0] - 12, c2[1] + 14, c3[0] + 14, c3[1] - 14, color=T.TONES["violet"]["strong"], width_px=2.5)
            add_arrow(s, c3[0] - 14, c3[1] - 14, c1[0] + 12, c1[1] + 14, color=T.TONES["violet"]["strong"], width_px=2.5)
        else:
            add_line(s, c1[0], c1[1], c2[0], c2[1], color=T.TONES["mint"]["strong"], width_px=2.5)
            add_line(s, c1[0], c1[1], c3[0], c3[1], color=T.TONES["mint"]["strong"], width_px=2.5)
            add_line(s, c2[0], c2[1], c3[0], c3[1], color=T.TONES["mint"]["strong"], width_px=2.5)
            add_text(s, x + 160, 238, 40, 22, "5", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
            add_text(s, x + 104, 298, 36, 22, "3", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
            add_text(s, x + 220, 298, 36, 22, "8", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

        for lbl, (cx, cy) in zip(["1", "2", "3"], [c1, c2, c3]):
            _draw_node(s, cx, cy, 19, lbl, tone=tone, size=15)

        add_text(s, x + 24, 378, 312, 62, desc, size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_card(s, 64, 480, 1152, 148, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 502, 1092, 26, "两个竞赛高频边界名词（读题先看有没有！）", size=18.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 536, 1092, 82, [
        "**重边**：同一对点 `(u, v)` 之间有多条边；**自环**：起点终点相同的边 `(u, u)`。",
        "**简单图**：既无重边也无自环；**连通图**：无向图中任意两点互相可达（**树** = 连通 + 无环 + `m = n - 1`）。",
    ], size=15.8, bullet_color=T.TONES["amber"]["strong"], space_after=8)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_degrees(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 度数与握手定理", "统计每个点连了几条边：`deg[]`、`ind[]`、`out[]`")

    add_card(s, 64, 160, 560, 290, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 186, 504, 30, "无向图：度数 `deg[u]`", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 194, [
        "**度数 `deg[u]`** = 与点 `u` 相连的边数。",
        "每读入无向边 `(u, v)`：\n`deg[u]++; deg[v]++;`",
        "**握手定理**：所有点的度数之和 = **`2m`**！\n（因为每条边贡献 2 个端点！）",
    ], size=16.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.42)

    add_card(s, 656, 160, 560, 290, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 186, 504, 30, "有向图：入度 `ind[u]` 与出度 `out[u]`", size=20, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 194, [
        "**入度 `ind[v]`**：指向 `v` 的箭头个数（拓扑排序核心！）。",
        "**出度 `out[u]`**：从 `u` 出发的箭头个数。",
        "每读入有向边 `u → v`：`out[u]++; ind[v]++;`",
        "**守恒律**：`Σ ind[u] == Σ out[u] == m`！",
    ], size=16.5, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.4)

    add_callout(s, 64, 488, 1152, 130, "秒懂推论（握手定理）：**任意无向图中，度数为奇数的顶点个数一定是偶数！**\n小规模判断技巧：无向图存在欧拉回路 当且仅当 连通且所有点度数为偶数；存在拓扑序 当且仅当 有向无环图（DAG）。", tone="mint", size=16.5)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_adj_matrix(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图方式 1：邻接矩阵", "最直观的二维数组 `g[u][v]`：好写但怕 `n` 大")

    add_card(s, 64, 156, 540, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 484, 28, "4 点带权无向图 → 4×4 邻接矩阵", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 174, 232,
        [
            ["0", "5", "∞", "2"],
            ["5", "0", "3", "∞"],
            ["∞", "3", "0", "7"],
            ["2", "∞", "7", "0"],
        ],
        cell_size=56, gap=6,
        highlights={(0, 1): "sky", (1, 0): "sky", (1, 2): "mint", (2, 1): "mint", (0, 3): "amber", (3, 0): "amber", (2, 3): "violet", (3, 2): "violet"},
        row_labels=["1", "2", "3", "4"],
        col_labels=["1", "2", "3", "4"],
        font_size=18, label_size=14.5,
    )
    add_text(s, 92, 496, 484, 30, "无向图关于主对角线对称：`g[u][v] == g[v][u]`", size=14.8, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_code_box(
        s, 634, 156, 582,
        [
            "int g[Maxn + 5][Maxn + 5]; // n <= 2000",
            "// 读入边 (u, v, w)",
            "g[u][v] = min(g[u][v], w); // 防重边保留最小",
            "g[v][u] = min(g[v][u], w); // 无向图对称赋值",
            "// 查询 u 到 v 是否有边：O(1)",
            "if (g[u][v] < INF) ...",
        ],
        title="adj_matrix.cpp", hl_lines=[1, 3, 4, 6],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=10,
    )

    add_card(s, 634, 396, 582, 146, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 662, 418, 526, 26, "优缺点一目了然", size=18.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 662, 452, 526, 78, [
        "**优点**：`O(1)` 查边是否存在，写 Floyd 最短路必备。",
        "**致命缺点**：空间 **`O(n^{2})`**！`n = 10^{5}` 需要 `40 GB` 内存直接 MLE！",
    ], size=15.5, bullet_color=T.TONES["pink"]["strong"], space_after=8)

    add_callout(s, 64, 566, 1152, 74, "记忆：**`n ≤ 500`（尤其 Floyd）首选邻接矩阵**；`n ≥ 10^{4}` 请立刻换 `vector` 邻接表或链式前向星！", tone="sky", size=17)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_adj_list_vector(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图方式 2：`vector` 邻接表", "只存真实存在的边：空间 **`O(n + m)`**，入门最友好！")

    # 左侧：示意图
    add_card(s, 64, 156, 500, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 180, 448, 28, "每个点自带一个“可变长小口袋” `g[u]`", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    rows_data = [
        ("g[1]", ["2", "4"], "sky"),
        ("g[2]", ["1", "3"], "mint"),
        ("g[3]", ["2", "4"], "violet"),
        ("g[4]", ["1", "3"], "amber"),
    ]
    for idx, (lbl, vals, tn) in enumerate(rows_data):
        ry = 232 + idx * 68
        add_arrow(s, 174, ry + 22, 224, ry + 22, color=T.CARD_BORDER, width_px=2.2)
        add_rect(s, 96, ry, 78, 44, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=1.8, radius=10)
        add_text(s, 96, ry, 78, 44, lbl, size=15.5, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_array_strip(s, 230, ry, vals, cell_w=64, cell_h=44, gap=10, tones=[tn, tn], size=17)
        add_text(s, 392, ry + 8, 146, 28, f"共 {len(vals)} 个邻居", size=14.2, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 90, 502, 448, 28, "方便对邻居 `sort(g[u].begin(), g[u].end())`！", size=14.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 右侧：代码
    add_code_box(
        s, 594, 156, 622,
        [
            "// 无权图",
            "vector<int> g[Maxn + 5];",
            "g[u].push_back(v);",
            "g[v].push_back(u); // 无向图存两次",
            "for (int v : g[u])",
            "    ...",
            "// 带权图（pair 或 struct Edge）",
            "struct Edge { int to, w; };",
            "vector<Edge> gw[Maxn + 5];",
            "gw[u].push_back({v, w});",
            "for (Edge e : gw[u])",
            "    int v = e.to, c = e.w;",
        ],
        title="adj_list_vector.cpp", hl_lines=[2, 3, 5, 8, 10],
        size_px=14.2, line_h_px=22.8, head_h=28, pad_y=10,
    )

    add_callout(s, 64, 566, 1152, 74, "`vector` 邻接表代码短、可排序、支持 `auto` / 范围 `for`，唯一小缺点是动态扩容略慢（**竞赛 90% 题目完全够用**）！", tone="mint", size=16.8)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_forward_star_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 存图方式 3：链式前向星", "用 4 个静态数组模拟链表：零扩容、极限快！")

    add_card(s, 64, 154, 1152, 116, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 168, 1092, 88, "**核心思想（头插法）**：把所有边依次编号 `1, 2, 3, ...` 存进连续数组！\n• **`head[u]`**：点 `u` 的**最新一条**出边编号（0 表示空）   • **`to[i]`**：第 `i` 条边指向的终点\n• **`nex[i]`**：与第 `i` 条边同起点的**上一条**出边编号       • **`w[i]`**：第 `i` 条边的权值（无权可省略）", size=15.8, color=T.PRIMARY_DARK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55)

    # 下部：手推头插 3 条边：(1->2), (1->3), (1->4)
    add_card(s, 64, 290, 1152, 266, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 310, 1088, 28, "手推给点 `1` 依次加边：`1 → 2` (边1)  →  `1 → 3` (边2)  →  `1 → 4` (边3)", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 链表图解（先线后点）
    add_arrow(s, 232, 384, 326, 384, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_arrow(s, 496, 384, 590, 384, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 760, 384, 854, 384, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 1024, 384, 1094, 384, color=T.CARD_BORDER, width_px=2.4)

    add_rect(s, 96, 358, 136, 52, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, 96, 358, 136, 52, "head[1] = 3", size=15, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    boxes = [
        (328, "边 3", "to=4  nex=2", "mint"),
        (592, "边 2", "to=3  nex=1", "sky"),
        (856, "边 1", "to=2  nex=0", "sky"),
    ]
    for bx, btitle, bsub, tn in boxes:
        add_rect(s, bx, 352, 168, 64, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=1.8, radius=12)
        add_text(s, bx, 356, 168, 26, btitle, size=15, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, bx, 384, 168, 26, bsub, size=14.2, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 1096, 366, 68, 36, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
    add_text(s, 1096, 366, 68, 36, "0 结束", size=14, color=T.TONES["slate"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 120, 444, 1040, 26, "遍历点 `1` 的出边：`i = 3 (to=4)` → `i = nex[3] = 2 (to=3)` → `i = nex[2] = 1 (to=2)` → `i = nex[1] = 0`（停！）", size=15.5, color=T.TEXT, align=PP_ALIGN.CENTER, bold=True)

    # 底部数组状态
    add_array_strip(s, 180, 496, ["-", "2", "3", "4"], cell_w=64, cell_h=38, gap=6, indices=["to[0]", "to[1]", "to[2]", "to[3]"], tones=["slate", "sky", "sky", "mint"], size=16)
    add_array_strip(s, 680, 496, ["-", "0", "1", "2"], cell_w=64, cell_h=38, gap=6, indices=["nex[0]", "nex[1]", "nex[2]", "nex[3]"], tones=["slate", "amber", "amber", "amber"], size=16)

    add_callout(s, 64, 580, 1152, 66, "记住一个铁坑：无向图加边要调用两次 `add`，所以 **`to[] / nex[] / w[]` 必须开 `2 × m` 大小！**", tone="pink", size=16.8)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_forward_star_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 模板与横向对比", "链式前向星 8 行模板 & 三大存图方式怎么选？")

    add_code_box(
        s, 64, 152, 560,
        [
            "int head[Maxn + 5], to[Maxm + 5];",
            "int nex[Maxm + 5], w[Maxm + 5], tot;",
            "void add(int u, int v, int c)",
            "{",
            "    to[++tot] = v;       // 存终点",
            "    w[tot] = c;          // 存边权",
            "    nex[tot] = head[u];  // 接旧表头",
            "    head[u] = tot;       // 更新表头",
            "}",
            "// 遍历 u 的所有出边（0 自动结束！）",
            "for (int i = head[u]; i; i = nex[i])",
            "{",
            "    int v = to[i], c = w[i];",
            "}",
        ],
        title="forward_star.cpp", hl_lines=[5, 7, 8, 11],
        size_px=14.0, line_h_px=21.2, head_h=28, pad_y=10,
    )

    add_card(s, 656, 152, 560, 198, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 684, 174, 504, 26, "多测清空 & 进阶 `tot = 1` 技巧", size=18.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 210, 504, 126, [
        "多组测试数据只需 **`tot = 0;`** + 清零 `head[1..n]`！",
        "`to[]` 与 `nex[]` 会被新边直接覆盖，无需清空。",
        "后期学网络流/桥边时，可设 `tot = 1` 让正反边编号成对 `(2, 3), (4, 5)`，用 **`i ^ 1`** 秒找反向边！",
    ], size=15.0, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.35)

    add_table(
        s, 656, 372, 560, 264,
        headers=["维度", "邻接矩阵", "`vector`", "链式前向星"],
        rows=[
            ["空间复杂度", "`O(n^{2})`", "`O(n + m)`", "**`O(n + m)`**"],
            ["查边 `(u,v)`", "**`O(1)`**", "`O(deg)`", "`O(deg)`"],
            ["遍历速度", "慢 `O(n)`", "快", "**最快（连续）**"],
            ["邻居排序", "天然有序", "**一行 `sort`**", "不支持"],
            ["适用场景", "`n ≤ 500` / Floyd", "日常 / 排序", "大 `m` / 网络流"],
        ],
        col_widths=[126, 144, 140, 150],
        header_size=14.6, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", None, "amber"],
    )
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_graph_traversal(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 图的遍历与连通块", "比树遍历只多 1 件事：图里有环，必须加 **`vis[]`**！")

    add_code_box(
        s, 64, 156, 560,
        [
            "int vis[Maxn + 5];",
            "void dfs(int u)",
            "{",
            "    vis[u] = 1;",
            "    for (int v : g[u])",
            "        if (!vis[v])",
            "            dfs(v);",
            "}",
            "// 统计无向图有几个连通块！",
            "int cnt = 0;",
            "for (int i = 1; i <= n; i++)",
            "    if (!vis[i])",
            "    {",
            "        cnt++;",
            "        dfs(i);",
            "    }",
        ],
        title="graph_dfs_cc.cpp", hl_lines=[4, 6, 12, 14],
        size_px=14.2, line_h_px=21.2, head_h=28, pad_y=10,
    )

    add_card(s, 656, 156, 560, 212, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 178, 504, 26, "非连通图示例：共 **3 个连通块**", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 块 1 (1-2-3)
    add_line(s, 720, 250, 796, 250, color=T.PRIMARY, width_px=2.4)
    add_line(s, 720, 250, 758, 316, color=T.PRIMARY, width_px=2.4)
    add_line(s, 796, 250, 758, 316, color=T.PRIMARY, width_px=2.4)
    for lbl, (cx, cy) in [("1", (720, 250)), ("2", (796, 250)), ("3", (758, 316))]:
        _draw_node(s, cx, cy, 18, lbl, tone="sky", size=15)
    # 块 2 (4-5)
    add_line(s, 916, 258, 976, 310, color=T.TONES["mint"]["strong"], width_px=2.4)
    _draw_node(s, 916, 258, 18, "4", tone="mint", size=15)
    _draw_node(s, 976, 310, 18, "5", tone="mint", size=15)
    # 块 3 (孤立点 6)
    _draw_node(s, 1110, 282, 18, "6", tone="amber", size=15)

    add_card(s, 656, 390, 560, 152, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 412, 504, 28, "BFS 最容易犯的致命 Bug！", size=18.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 684, 448, 504, 80, "**`vis[v] = 1` 一定要写在 `q.push(v)` 入队时！**\n若等到 `q.pop()` 出队才标记，同一个点可能被多个邻居反复塞进队列，直接 **TLE / MLE**！", size=15.4, color=T.TONES["pink"]["text"], line_spacing=1.45)

    add_callout(s, 64, 574, 1152, 66, "复杂度：每个点进一次、每条边看一次 → DFS / BFS 总时间都是 **`O(n + m)`**！", tone="mint", size=17)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_p5318_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 思路", "洛谷 P5318：查找文献（有向图 DFS 序 + BFS 序）")

    add_card(s, 64, 158, 560, 276, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 28, "题意与约束（`n ≤ 10^{5}, m ≤ 10^{6}`）", size=19, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 190, [
        "`n` 篇文章、`m` 条**有向**引用关系 `u → v`。",
        "从 **`1` 号点**出发，分别做 **DFS** 和 **BFS**。",
        "规则：若同时有多个未访问邻居，**优先选编号最小**的！",
        "输出两行：DFS 访问顺序、BFS 访问顺序。",
    ], size=16.0, space_after=10)

    add_card(s, 656, 158, 560, 276, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 28, "解题三步（为什么选 `vector` 存图？）", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 224, 504, 190, [
        "1. 用 `vector<int> g[Maxn + 5]` 存有向边。",
        "2. 对每个点 **`sort(g[i].begin(), g[i].end())`**，保证优先走编号小的！",
        "3. `dfs(1)` 完后，**务必 `memset(vis, 0, sizeof(vis))`** 再跑 `bfs(1)`！",
    ], size=16.0, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 470, 1152, 146, "样例直觉：即使图里有**重边**、**自环**或**环**，我们的 `if (!vis[v])` 也能保证每个点恰好输出 1 次！\n注意 **`m ≤ 10^{6}`**，千万别漏 **`ios::sync_with_stdio(false); cin.tie(0);`**！", tone="sky", size=17)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p5318_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P5318：查找文献 完整 C++17 代码")

    add_code_box(
        s, 64, 140, 560, P5318_CODE[:27],
        title="p5318_part1.cpp", hl_lines=[8, 17, 18, 25, 27],
        size_px=13.5, line_h_px=15.0, head_h=24, pad_y=10,
    )
    add_code_box(
        s, 648, 140, 568, P5318_CODE[27:],
        title="p5318_part2.cpp", hl_lines=[1, 7, 8, 15, 18, 21],
        size_px=13.5, line_h_px=15.0, head_h=24, pad_y=10, start_ln=28,
    )

    add_callout(s, 64, 608, 1152, 48, "总复杂度：排序 `O(m log m)` + 两次遍历 `O(n + m)`；切记 **第 27 行 `vis[v] = 1` 在入队前立刻标记**！", tone="mint", size=15.8)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_bipartite_def(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 什么是二分图？", "能把所有顶点染成**黑白两色**，且**每条边两端异色**")

    add_card(s, 64, 156, 560, 344, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 504, 28, "是二分图！（所有边都跨越左右两半）", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    L = [(220, 266), (220, 346), (220, 426)]
    R = [(468, 266), (468, 346), (468, 426)]
    for li, ri in [(0, 0), (0, 2), (1, 0), (1, 1), (2, 1), (2, 2)]:
        add_line(s, L[li][0], L[li][1], R[ri][0], R[ri][1], color=T.TONES["mint"]["strong"], width_px=2.3)
    for i, (cx, cy) in enumerate(L, 1):
        _draw_node(s, cx, cy, 20, str(i), tone="sky", size=16)
    for i, (cx, cy) in enumerate(R, 4):
        _draw_node(s, cx, cy, 20, str(i), tone="pink", size=16)
    add_text(s, 160, 456, 120, 26, "左部 A（色 1）", size=14.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 408, 456, 120, 26, "右部 B（色 2）", size=14.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 656, 156, 560, 344, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 180, 504, 28, "不是二分图！（同侧出现了红边冲突）", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    tri = [(936, 256), (826, 408), (1046, 408)]
    add_line(s, tri[0][0], tri[0][1], tri[1][0], tri[1][1], color=T.CARD_BORDER, width_px=2.5)
    add_line(s, tri[0][0], tri[0][1], tri[2][0], tri[2][1], color=T.CARD_BORDER, width_px=2.5)
    add_line(s, tri[1][0], tri[1][1], tri[2][0], tri[2][1], color=T.TONES["pink"]["strong"], width_px=4.0)
    _draw_node(s, tri[0][0], tri[0][1], 22, "1", tone="sky", size=16)
    _draw_node(s, tri[1][0], tri[1][1], 22, "2", tone="pink", size=16)
    _draw_node(s, tri[2][0], tri[2][1], 22, "3", tone="pink", size=16)
    add_text(s, 868, 418, 136, 28, "冲突！2 和 3 同色", size=14.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 684, 456, 504, 26, "怎么染都避不开三角形（3 环）里的同色边！", size=14.8, color=T.TONES["pink"]["text"], align=PP_ALIGN.CENTER)

    add_callout(s, 64, 534, 1152, 94, "常见建模场景：**敌人/冲突分组**（把所有人分两队，互为仇人的不能同队）、**棋盘黑白格**、**男女/人岗匹配**！\n只要问题本质是“**把对象分成互相不冲突的两组**”，第一时间想到**二分图**！", tone="sky", size=16.8)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_odd_cycle_theorem(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 核心定理", "奇环等价：图是二分图 **当且仅当** 不含奇数长度的环！")

    add_card(s, 64, 158, 560, 294, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 182, 504, 28, "偶环（例：4 环）→ **成功交替染色！**", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    sq = [(244, 250), (444, 250), (444, 386), (244, 386)]
    for i in range(4):
        add_line(s, sq[i][0], sq[i][1], sq[(i + 1) % 4][0], sq[(i + 1) % 4][1], color=T.TONES["mint"]["strong"], width_px=2.8)
    for i, (cx, cy) in enumerate(sq):
        _draw_node(s, cx, cy, 21, str(i + 1), tone="sky" if i % 2 == 0 else "pink", size=16)
    add_text(s, 108, 412, 472, 26, "1(蓝) → 2(粉) → 3(蓝) → 4(粉) → 1(蓝)  **无冲突！**", size=14.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 656, 158, 560, 294, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 182, 504, 28, "奇环（例：5 环）→ **必然撞色！**", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    pent = [(936, 238), (1042, 298), (1002, 392), (870, 392), (830, 298)]
    for i in range(5):
        col = T.TONES["pink"]["strong"] if i == 4 else T.CARD_BORDER
        add_line(s, pent[i][0], pent[i][1], pent[(i + 1) % 5][0], pent[(i + 1) % 5][1], color=col, width_px=3.6 if i == 4 else 2.5)
    for i, (cx, cy) in enumerate(pent):
        _draw_node(s, cx, cy, 20, str(i + 1), tone="sky" if i % 2 == 0 else "pink", size=16)
    add_text(s, 696, 412, 480, 26, "1(蓝) → 2(粉) → 3(蓝) → 4(粉) → 5(蓝) → **1(蓝) 撞色！**", size=14.8, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 64, 480, 1152, 146, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 504, 1088, 26, "为什么这个定理超级实用？（一句话证明）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 96, 538, 1088, 80, [
        "每沿一条边走 1 步，颜色就反转一次（`1 → 2 → 1 → ...`）；绕环一圈必须变回自己 → **环长必为偶数**！",
        "**树**没有环，所以**所有树（以及森林）都一定是二分图**！",
    ], size=15.8, bullet_color=T.PRIMARY, space_after=8)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_coloring_algo(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 黑白染色算法", "用 **`3 - c`** 巧妙反转颜色，记得枚举所有连通块！")

    add_code_box(
        s, 64, 156, 610,
        [
            "int col[Maxn + 5]; // 0未染 1黑 2白",
            "bool dfs(int u, int c)",
            "{",
            "    col[u] = c;",
            "    for (int i = head[u]; i; i = nex[i])",
            "    {",
            "        int v = to[i];",
            "        if (!col[v])              // 没染过：染反色",
            "        {",
            "            if (!dfs(v, 3 - c)) return false;",
            "        }",
            "        else if (col[v] == c)     // 同色：发现奇环！",
            "            return false;",
            "    }",
            "    return true;",
            "}",
        ],
        title="bipartite_dfs.cpp", hl_lines=[4, 8, 10, 12],
        size_px=14.0, line_h_px=21.2, head_h=28, pad_y=10,
    )

    cards = [
        ("色值技巧 `3 - c`", "`col[u] = 0` 代表**未染色**，`1 / 2` 为反色。\n`3 - 1 = 2`，`3 - 2 = 1`，一行反转！", "sky"),
        ("不连通怎么办？", "图可能分成多个岛！主函数必须写：\n`for (int i = 1; i <= n; i++)`\n`    if (!col[i] && !dfs(i, 1)) ...`", "pink"),
        ("复杂度", "每个点最多染色 **1 次**，每条边检查 **2 次**。\n总时间复杂度 **`O(n + m)`**！", "mint"),
    ]
    for idx, (title, desc, tone) in enumerate(cards):
        y = 156 + idx * 144
        add_card(s, 704, y, 512, 128, tone=tone, radius=14, accent_left=T.TONES[tone]["strong"])
        add_text(s, 732, y + 14, 456, 26, title, size=18, color=T.TONES[tone]["text"], bold=True)
        add_text(s, 732, y + 46, 456, 72, desc, size=14.6, color=T.TEXT, line_spacing=1.36)

    add_callout(s, 64, 594, 1152, 54, "DFS 染完无冲突 = 成功（二分图）；任意一条边发现 `col[v] == col[u]` = 失败（存在奇环）！", tone="amber", size=16.5)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_bipartite_full_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 完整代码实战", "二分图黑白染色判定（链式前向星版）完整 C++17 代码")

    add_code_box(
        s, 64, 142, 560, BIPARTITE_CODE[:25],
        title="bipartite_1.cpp", hl_lines=[5, 6, 9, 10, 11, 21, 24, 25],
        size_px=13.5, line_h_px=16.8, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 648, 142, 568, BIPARTITE_CODE[25:],
        title="bipartite_2.cpp", hl_lines=[14, 15, 19, 20, 21],
        size_px=13.5, line_h_px=16.8, head_h=24, pad_y=6, start_ln=26,
    )

    add_callout(s, 64, 608, 1152, 48, "链式前向星 + `dfs(u, c)` 完整模板：无向图加边 **`add(u, v); add(v, u);`**，**`Maxm`** 开 **`2 × m`** 以上！", tone="mint", size=15.8)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_p1330_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 进阶思路", "洛谷 P1330：封锁阳光大学（黑白染色 + 连通块取 `min`）")

    add_card(s, 64, 158, 560, 278, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 28, "题意转化（`n ≤ 10^{4}, m ≤ 10^{5}`）", size=19, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 194, [
        "在部分路口放“河蟹”封锁相连的**所有街道**。",
        "要求：① 每条边至少 1 端有；② **相邻两个路口不能同时有**！",
        "翻译一下：**每条边必须恰好 1 端放，1 端不放！**",
        "→ 这不就是 **严格黑白染色** 吗？",
    ], size=16.0, space_after=10)

    add_card(s, 656, 158, 560, 278, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 28, "一个容易漏掉的细节：**图可能不连通！**", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 224, 504, 194, [
        "某个连通块一旦定下起点颜色，**全块配色就唯一确定**（要么放色1共 `c1` 个，要么放色2共 `c2` 个）。",
        "不同连通块**互相独立**，各自挑更小的那个！",
        "**`ans += min(c1, c2);`**",
        "只要有任意一块染色冲突 → 输出 **`Impossible`**！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35)

    add_card(s, 64, 464, 1152, 156, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 96, 486, 1088, 26, "小例子秒懂：两个不相连的连通块", size=18.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 96, 522, 1088, 76, "块 1 是星形（中心 1 个 + 叶子 4 个）：`c1 = 1, c2 = 4` → 选 **`min(1, 4) = 1`** 个！\n块 2 是孤立点（`n = 1`）：`c1 = 1, c2 = 0` → 选 **`min(1, 0) = 0`** 个！总最少 = **`1 + 0 = 1`** 个！", size=16.5, color=T.TEXT, line_spacing=1.55)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p1330_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码（无向图 Maxm=200000 · 每新块清零 c1, c2）", "洛谷 P1330：封锁阳光大学 完整 C++17 代码")

    add_code_box(
        s, 64, 140, 560, P1330_CODE[:31],
        title="p1330_part1.cpp", hl_lines=[3, 6, 16, 17, 19, 25, 28],
        size_px=13.5, line_h_px=15.0, head_h=24, pad_y=12,
    )
    add_code_box(
        s, 648, 140, 568, P1330_CODE[31:],
        title="p1330_part2.cpp", hl_lines=[19, 20, 21, 23, 26],
        size_px=13.5, line_h_px=15.0, head_h=24, pad_y=12, start_ln=32,
    )
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "存图、遍历与二分图最常见的 6 个低级 Bug")

    pitfalls = [
        ("1", "无向图忘存反向边", "只写 `add(u, v)` 漏掉 `add(v, u)`，图直接变成单向残图！", "pink"),
        ("2", "链式前向星 `Maxm` 开小", "无向图边数翻倍，`to[], nex[], w[]` 一定要开 **`2 × m`**！", "amber"),
        ("3", "遍历图漏写 `vis[]`", "只要有 1 个环立刻无限递归爆栈 RE / 死循环 TLE！", "pink"),
        ("4", "BFS 出队才标 `vis[]`", "重复入队指数级爆炸，必须写在 **`q.push(v)`** 入队瞬间。", "amber"),
        ("5", "二分图只从 `1` 号点染", "漏掉不连通的奇环块！务必 `for (i = 1..n)` 检查 `!col[i]`。", "violet"),
        ("6", "P1330 忘清零 `c1, c2`", "换新连通块忘记重置计数，或者直接加 `c1` 忘取 `min(c1, c2)`。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=18.5)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 总结与课后题单", "一页回顾第 20 讲：存图三剑客与二分图染色")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "核心知识卡片速览", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**握手定理**：无向图 `Σ deg = 2m`；有向图 `Σ ind = Σ out = m`。",
        "**存图选择**：小图 Floyd 邻接矩阵；常规/排序 `vector`；大 `m` 链式前向星。",
        "**链式前向星**：`to[++tot] = v; nex[tot] = head[u]; head[u] = tot;`",
        "**图遍历防环**：DFS 进门标 `vis`；BFS **入队前**标 `vis`！",
        "**二分图等价**：可黑白染色 = 无奇环；\n染色用 `3 - c`，记得枚举全部连通块！",
    ], size=15.8, space_after=12, line_spacing=1.38)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 20 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P5318", "查找文献", "`vector` 排序 + DFS/BFS"],
            ["P3916", "图的遍历", "反向建图 + DFS"],
            ["P1330", "封锁阳光大学", "黑白染色 + `min(c1, c2)`"],
            ["P1525", "关押罪犯", "二分答案 + 二分图判定"],
            ["P3386", "二分图最大匹配", "进阶预告（匈牙利算法）"],
        ],
        col_widths=[96, 194, 214],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 21 讲）：**拓扑排序与最短路算法**", size=16.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "图论大门已经完全打开！接下来所有高级图论算法，都将站在今天这套存图与遍历模板上！", tone="mint", size=16.8)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_graph_terms,
        slide_04_degrees,
        slide_05_adj_matrix,
        slide_06_adj_list_vector,
        slide_07_forward_star_intro,
        slide_08_forward_star_compare,
        slide_09_graph_traversal,
        slide_10_p5318_intro,
        slide_11_p5318_code,
        slide_12_bipartite_def,
        slide_13_odd_cycle_theorem,
        slide_14_coloring_algo,
        slide_15_bipartite_full_code,
        slide_16_p1330_idea,
        slide_17_p1330_code,
        slide_18_pitfalls,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
