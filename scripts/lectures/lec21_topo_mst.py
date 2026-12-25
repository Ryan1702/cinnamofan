"""生成第 21 讲 PPTX：拓扑排序与最小生成树（CinnamoFan 天空浅蓝白主题，19 页）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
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
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 21 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "21-拓扑排序与最小生成树.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
B3644_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "using namespace std;",
    "vector<int> g[Maxn + 5];",
    "int indeg[Maxn + 5], ans[Maxn + 5];",
    "int main()",
    "{",
    "    int n, x, cnt = 0;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        while (cin >> x && x != 0)",
    "        {",
    "            g[i].push_back(x);",
    "            indeg[x]++;",
    "        }",
    "    }",
    "    queue<int> q;",
    "    for (int i = 1; i <= n; i++)",
    "        if (indeg[i] == 0)",
    "            q.push(i);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        ans[++cnt] = u;",
    "        for (int i = 0; i < (int)g[u].size(); i++)",
    "        {",
    "            int v = g[u][i];",
    "            indeg[v]--;",
    "            if (indeg[v] == 0)",
    "                q.push(v);",
    "        }",
    "    }",
    "    for (int i = 1; i <= cnt; i++)",
    "        cout << ans[i] << (i == cnt ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

P3366_KRUSKAL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5000",
    "#define Maxm 200000",
    "using namespace std;",
    "typedef long long ll;",
    "struct Edge",
    "{",
    "    int u, v, w;",
    "    bool operator<(const Edge &other) const",
    "    {",
    "        return w < other.w;",
    "    }",
    "};",
    "Edge e[Maxm + 5];",
    "int fa[Maxn + 5];",
    "int Find(int x)",
    "{",
    "    if (fa[x] == x)",
    "        return x;",
    "    return fa[x] = Find(fa[x]);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "        cin >> e[i].u >> e[i].v >> e[i].w;",
    "    sort(e + 1, e + m + 1);",
    "    for (int i = 1; i <= n; i++)",
    "        fa[i] = i;",
    "    int cnt = 0;",
    "    ll ans = 0;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int fx = Find(e[i].u), fy = Find(e[i].v);",
    "        if (fx != fy)",
    "        {",
    "            fa[fx] = fy;",
    "            ans += e[i].w;",
    "            cnt++;",
    "            if (cnt == n - 1)",
    "                break;",
    "        }",
    "    }",
    "    if (cnt < n - 1)",
    "        cout << \"orz\\n\";",
    "    else",
    "        cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P3366_PRIM_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5000",
    "#define INF 0x3f3f3f3f",
    "using namespace std;",
    "typedef long long ll;",
    "struct Edge",
    "{",
    "    int v, w;",
    "};",
    "struct Node",
    "{",
    "    int u, d;",
    "    bool operator<(const Node &other) const",
    "    {",
    "        return d > other.d;",
    "    }",
    "};",
    "vector<Edge> g[Maxn + 5];",
    "int dis[Maxn + 5];",
    "bool vis[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, w;",
    "        cin >> u >> v >> w;",
    "        g[u].push_back({v, w});",
    "        g[v].push_back({u, w});",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        dis[i] = INF;",
    "    dis[1] = 0;",
    "    priority_queue<Node> q;",
    "    q.push({1, 0});",
    "    int cnt = 0;",
    "    ll ans = 0;",
    "    while (!q.empty() && cnt < n)",
    "    {",
    "        Node cur = q.top();",
    "        q.pop();",
    "        int u = cur.u;",
    "        if (vis[u])",
    "            continue;",
    "        vis[u] = true;",
    "        ans += cur.d;",
    "        cnt++;",
    "        for (int i = 0; i < (int)g[u].size(); i++)",
    "        {",
    "            int v = g[u][i].v, w = g[u][i].w;",
    "            if (!vis[v] && w < dis[v])",
    "            {",
    "                dis[v] = w;",
    "                q.push({v, w});",
    "            }",
    "        }",
    "    }",
    "    if (cnt < n)",
    "        cout << \"orz\\n\";",
    "    else",
    "        cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _draw_node(slide, cx, cy, label, r=22, tone="sky", size=17, border_w=2.0):
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=border_w)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, str(label),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
    )


def _draw_dir_edge(slide, x1, y1, x2, y2, r1=22, r2=22, color=T.PRIMARY, width_px=2.3):
    import math
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1e-3:
        return
    ux, uy = dx / dist, dy / dist
    add_arrow(
        slide,
        x1 + ux * (r1 + 2), y1 + uy * (r1 + 2),
        x2 - ux * (r2 + 3), y2 - uy * (r2 + 3),
        color=color, width_px=width_px,
    )


def _draw_weight_label(slide, mx, my, text, tone="white", w=32, h=22, size=14):
    tn = T.TONES[tone]
    add_rect(slide, mx - w / 2, my - h / 2, w, h, fill=tn["fill"], border=tn["border"], border_w=1.0, radius=6)
    add_text(
        slide, mx - w / 2, my - h / 2, w, h, str(text),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
    )


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 21 讲", tone="sky", size=15)

    add_text(s, 72, 208, 640, 134, "拓扑排序与\n最小生成树", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Topological Sort & Minimum Spanning Tree", size=19, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 68, "学会给有向依赖排出合法先后顺序，\n并用最少的总边权把一张无向图连成一棵树！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "DAG 与 Kahn", tone="sky", size=15)
    add_chip(s, 238, 536, 158, 38, "Kruskal + DSU", tone="mint", size=15)
    add_chip(s, 410, 536, 146, 38, "Prim 堆优化", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：小图 MST 预览（严格先画边再画节点）
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 204, 406, 24, "最小生成树：n 个点选 n - 1 条最轻边连通", size=14.8, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # Preview 4-node MST
    p1, p2, p3, p4 = (842, 290), (1018, 260), (924, 396), (1112, 374)
    add_line(s, p1[0], p1[1], p2[0], p2[1], color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, p2[0], p2[1], p3[0], p3[1], color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, p3[0], p3[1], p4[0], p4[1], color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, p1[0], p1[1], p3[0], p3[1], color=T.CARD_BORDER, width_px=2.0, dash=True)
    add_line(s, p2[0], p2[1], p4[0], p4[1], color=T.CARD_BORDER, width_px=2.0, dash=True)
    _draw_weight_label(s, 930, 264, "2", tone="mint")
    _draw_weight_label(s, 976, 330, "1", tone="mint")
    _draw_weight_label(s, 1022, 392, "3", tone="mint")
    _draw_weight_label(s, 872, 352, "6", tone="slate")
    _draw_weight_label(s, 1074, 310, "7", tone="slate")
    _draw_node(s, p1[0], p1[1], "1", r=21, tone="sky")
    _draw_node(s, p2[0], p2[1], "2", r=21, tone="mint")
    _draw_node(s, p3[0], p3[1], "3", r=21, tone="mint")
    _draw_node(s, p4[0], p4[1], "4", r=21, tone="sky")

    add_rect(s, 780, 440, 394, 62, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.2, radius=12)
    add_text(s, 792, 442, 370, 58, "Kahn 判环：`cnt < n`\nMST 判连通：`cnt < n - 1`", size=14.6, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_chip(s, 790, 520, 374, 38, "配套：洛谷 B3644 · P3366（双解法 AC）", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "DAG 与拓扑排序", "理解有向无环图的依赖关系，\n把所有事件排成不违背先后顺序的序列。", "sky", 64, 158),
        ("02", "Kahn 入度队列与判环", "掌握 `indeg[] + queue` 标准模板，\n用一句 `cnt < n` 瞬间判断图中有没有环！", "violet", 656, 158),
        ("03", "MST 直觉与切分定理", "看懂为什么 n 个点的连通图只保留\nn - 1 条最轻边就能“无环且全连通”。", "mint", 64, 348),
        ("04", "Kruskal & Prim 双模板", "稀疏图用 Kruskal（排序 + 并查集 `Find`），\n稠密图或近最短路思维用 Prim 堆优化！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 78, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 74, "前情衔接：本讲直接复用第 14 讲的**并查集 `Find(x)`**、第 18 讲的**队列 BFS** 以及第 20 讲的**邻接表建图**！", tone="sky", size=17.5)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_dag_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 拓扑排序", "什么是 DAG 与拓扑序？—— 先修课程的“合法课表”")

    # Left card: DAG
    add_card(s, 64, 158, 560, 320, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 504, 30, "DAG（有向无环图）：**一定存在拓扑序**", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    # Edges first
    c1, c2, c3, c4 = (156, 290), (318, 250), (318, 356), (506, 302)
    _draw_dir_edge(s, c1[0], c1[1], c2[0], c2[1], r1=24, r2=24, color=T.TONES["mint"]["strong"])
    _draw_dir_edge(s, c1[0], c1[1], c3[0], c3[1], r1=24, r2=24, color=T.TONES["mint"]["strong"])
    _draw_dir_edge(s, c2[0], c2[1], c4[0], c4[1], r1=24, r2=24, color=T.TONES["mint"]["strong"])
    _draw_dir_edge(s, c3[0], c3[1], c4[0], c4[1], r1=24, r2=24, color=T.TONES["mint"]["strong"])
    _draw_node(s, c1[0], c1[1], "语法", r=26, tone="mint", size=14.5)
    _draw_node(s, c2[0], c2[1], "数组", r=26, tone="sky", size=14.5)
    _draw_node(s, c3[0], c3[1], "递归", r=26, tone="sky", size=14.5)
    _draw_node(s, c4[0], c4[1], "图论", r=26, tone="violet", size=14.5)
    add_text(s, 92, 408, 504, 52, "合法拓扑序不唯一：`语法 → 数组 → 递归 → 图论`\n或 `语法 → 递归 → 数组 → 图论` 都满足所有箭头向左指右！", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    # Right card: Cyclic graph
    add_card(s, 656, 158, 560, 320, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 180, 504, 30, "有环图：陷入死锁，**不存在拓扑序！**", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    d1, d2, d3 = (936, 250), (824, 368), (1048, 368)
    _draw_dir_edge(s, d1[0], d1[1], d2[0], d2[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=2.6)
    _draw_dir_edge(s, d2[0], d2[1], d3[0], d3[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=2.6)
    _draw_dir_edge(s, d3[0], d3[1], d1[0], d1[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=2.6)
    _draw_node(s, d1[0], d1[1], "A", r=24, tone="pink", size=18)
    _draw_node(s, d2[0], d2[1], "B", r=24, tone="pink", size=18)
    _draw_node(s, d3[0], d3[1], "C", r=24, tone="pink", size=18)
    add_text(s, 684, 408, 504, 52, "A 等 C、C 等 B、B 等 A —— 互相卡死！\n**充要条件**：有向图存在拓扑序 当且仅当 它是 **DAG**！", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_callout(s, 64, 514, 1152, 116, "定义：拓扑排序就是把所有顶点排成一条直线，使得图中每一条有向边 `u → v` 都满足 **`u` 出现在 `v` 前面**。\n生活中无处不在：**选课先修关系、软件编译依赖、工程关键路径、家谱辈分排列**！", tone="sky", size=17.5)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_kahn_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · Kahn 算法", "Kahn 入度队列算法：谁“没有前置条件”，谁就先出发！")

    add_code_box(
        s, 64, 158, 636,
        [
            "queue<int> q;",
            "for (int i = 1; i <= n; i++)",
            "    if (indeg[i] == 0)          // 没有先修依赖",
            "        q.push(i);",
            "int cnt = 0;",
            "while (!q.empty())",
            "{",
            "    int u = q.front(); q.pop();",
            "    ans[++cnt] = u;             // 确定排入序列",
            "    for (int v : g[u])",
            "    {",
            "        indeg[v]--;             // 撕掉一条依赖边",
            "        if (indeg[v] == 0)",
            "            q.push(v);          // v 依赖清零可出发",
            "    }",
            "}",
            "// 若 cnt < n 说明图里有环！",
        ],
        title="kahn_template.cpp", hl_lines=[3, 9, 12, 13, 14, 17],
        size_px=14.0, line_h_px=21.2, head_h=28, pad_y=10,
    )

    add_card(s, 728, 158, 488, 250, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 756, 182, 432, 30, "核心不变量（为什么一定对？）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 756, 224, 432, 168, [
        "**入度 `indeg[v]`**：还剩几个前置点没完成。",
        "只有 `indeg[v] == 0` 的点才能安全入队。",
        "每次弹出 `u`，就相当于完成了任务 `u`，把从它出发的边全部“撕掉”。",
    ], size=16.5, space_after=12)

    add_card(s, 728, 430, 488, 198, tone="mint", radius=16)
    add_text(s, 756, 456, 432, 28, "复杂度分析", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 756, 496, 432, 114, [
        "每个点最多入队、出队各 **1 次** → `O(n)`。",
        "每条边最多被 `indeg[v]--` 扫描 **1 次** → `O(m)`。",
        "总时间：**`O(n + m)`**（线性极快！）",
    ], size=16.2, bullet_color=T.TONES["mint"]["strong"], space_after=9)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_kahn_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · Kahn 手推", "5 个点的 DAG 手推追踪：看入度怎么一层层清零")

    # Top diagram card
    add_card(s, 64, 152, 1152, 174, tone="white", radius=16, accent_top=T.PRIMARY)
    n1, n2, n3, n4, n5 = (180, 238), (420, 196), (420, 282), (690, 238), (940, 238)
    _draw_dir_edge(s, n1[0], n1[1], n2[0], n2[1], r1=22, r2=22, color=T.PRIMARY)
    _draw_dir_edge(s, n1[0], n1[1], n3[0], n3[1], r1=22, r2=22, color=T.PRIMARY)
    _draw_dir_edge(s, n2[0], n2[1], n4[0], n4[1], r1=22, r2=22, color=T.PRIMARY)
    _draw_dir_edge(s, n3[0], n3[1], n4[0], n4[1], r1=22, r2=22, color=T.PRIMARY)
    _draw_dir_edge(s, n4[0], n4[1], n5[0], n5[1], r1=22, r2=22, color=T.PRIMARY)
    _draw_node(s, n1[0], n1[1], "1", r=22, tone="mint")
    _draw_node(s, n2[0], n2[1], "2", r=22, tone="sky")
    _draw_node(s, n3[0], n3[1], "3", r=22, tone="sky")
    _draw_node(s, n4[0], n4[1], "4", r=22, tone="violet")
    _draw_node(s, n5[0], n5[1], "5", r=22, tone="amber")
    add_text(s, 1002, 188, 190, 96, "初始入度：\n`indeg[1] = 0`\n`indeg[2,3,5] = 1`\n`indeg[4] = 2`", size=14.8, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4)

    add_table(
        s, 64, 348, 1152, 238,
        headers=["轮次", "弹出队首 `u`", "松弛/减入度的邻居 `v`", "新入队（变 0）", "当前队列 `q`", "已输出拓扑序"],
        rows=[
            ["初始", "-", "-", "点 1", "`[1]`", "`[]`"],
            ["1", "**`1`**", "`2→0`, `3→0`", "点 2, 3", "`[2, 3]`", "`[1]`"],
            ["2", "**`2`**", "`4→1`（未到 0 不入）", "无", "`[3]`", "`[1, 2]`"],
            ["3", "**`3`**", "`4→0`（终于清零！）", "点 4", "`[4]`", "`[1, 2, 3]`"],
            ["4", "**`4`**", "`5→0`", "点 5", "`[5]`", "`[1, 2, 3, 4]`"],
            ["5", "**`5`**", "无出边", "无", "`[]`", "**`[1, 2, 3, 4, 5]`**"],
        ],
        col_widths=[90, 146, 286, 176, 178, 276],
        header_size=15, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "amber", "mint", None, "sky"],
    )

    add_callout(s, 64, 604, 1152, 52, "注意第 2 轮：点 `4` 的入度从 `2` 减到 `1`，**不能提前入队**，必须等 `2` 和 `3` 都完成、清零到 `0`！", tone="mint", size=16)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_cycle_variants(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 判环与变体", "为什么 `cnt < n` 就能断定图中有环？")

    add_card(s, 64, 158, 560, 232, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 182, 504, 30, "反证直觉：环上的人谁也出不去！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 224, 504, 146, [
        "假设图里有环 `A → B → C → A`。",
        "环上每个点至少被环内**前驱**指着，初始入度 `≥ 1`。",
        "除非前驱先出队，否则自己入度永远降不到 `0` → **全体卡死在外面，`cnt < n`！**",
    ], size=16, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 158, 560, 232, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 182, 504, 30, "判环只需 2 行代码", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 684, 224, 504,
        [
            "if (cnt < n)",
            "    cout << \"HAS CYCLE\\n\";",
            "else",
            "    cout << \"IS DAG\\n\";",
        ],
        title="check_cycle.cpp", hl_lines=[1, 2],
        size_px=15.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_table(
        s, 64, 418, 1152, 218,
        headers=["常见题目变体", "只需修改哪里？", "典型例题"],
        rows=[
            ["**字典序最小**的拓扑序", "把 `queue<int>` 换成小根堆 `priority_queue<int, vector<int>, greater<int>>`", "HDU 1285 确定比赛名次"],
            ["**DAG 上递推 / DP**", "出队 `u` 更新邻居 `v` 时顺便转移：`f[v] = max(f[v], f[u] + val[v])`", "洛谷 P1113 杂务 / P4017"],
            ["求**最长完成时间**", "同上！按拓扑序算完所有前驱，再去推后继，保证无后效性", "关键路径 / 工程调度"],
        ],
        col_widths=[270, 562, 320],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", None],
    )
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_b3644_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 转化", "洛谷 B3644：【模板】拓扑排序 / 家谱树")

    add_card(s, 64, 158, 560, 294, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 30, "题意与输入格式（`n ≤ 100`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 210, [
        "第 `i` 行给出第 `i` 个人的所有后代编号，以 **`0` 结尾**。",
        "要求输出一个合法序列，让**每个人都排在自己后代前面**。",
        "建边方式：读到 `x != 0`，就加有向边 `i → x`\n并执行 **`indeg[x]++`**！",
    ], size=16.5, space_after=14)

    # Sample graph card
    add_card(s, 656, 158, 560, 294, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 180, 504, 26, "样例建图：`2→4,5,1  3→1  4→5,3  5→3`", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    p2, p4, p5, p3, p1 = (734, 296), (854, 248), (946, 344), (1054, 266), (1142, 344)
    _draw_dir_edge(s, p2[0], p2[1], p4[0], p4[1], r1=20, r2=20, color=T.PRIMARY)
    _draw_dir_edge(s, p2[0], p2[1], p5[0], p5[1], r1=20, r2=20, color=T.PRIMARY)
    _draw_dir_edge(s, p2[0], p2[1], p1[0], p1[1], r1=20, r2=20, color=T.TEXT_MUTED, width_px=1.6)
    _draw_dir_edge(s, p4[0], p4[1], p5[0], p5[1], r1=20, r2=20, color=T.PRIMARY)
    _draw_dir_edge(s, p4[0], p4[1], p3[0], p3[1], r1=20, r2=20, color=T.PRIMARY)
    _draw_dir_edge(s, p5[0], p5[1], p3[0], p3[1], r1=20, r2=20, color=T.PRIMARY)
    _draw_dir_edge(s, p3[0], p3[1], p1[0], p1[1], r1=20, r2=20, color=T.PRIMARY)
    _draw_node(s, p2[0], p2[1], "2", r=20, tone="mint", size=16)
    _draw_node(s, p4[0], p4[1], "4", r=20, tone="sky", size=16)
    _draw_node(s, p5[0], p5[1], "5", r=20, tone="sky", size=16)
    _draw_node(s, p3[0], p3[1], "3", r=20, tone="violet", size=16)
    _draw_node(s, p1[0], p1[1], "1", r=20, tone="amber", size=16)
    add_text(s, 684, 396, 504, 38, "初始入度：`[1]:2  [2]:0  [3]:2  [4]:1  [5]:2`\n唯一合法出队顺序：**`2 4 5 3 1`**！", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(s, 64, 488, 1152, 134, "读入技巧：`while (cin >> x && x != 0)` 会自动跳过空格、一直读到当前行的结束符 **`0`**！\n如果把 `2` 的儿子 `1` 误写成 `1 → 2`（边方向反了），输出就会完全颠倒 —— **记住：谁必须在前面，谁就指向谁！**", tone="amber", size=17)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_b3644_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "洛谷 B3644：家谱树 完整 C++17 代码")

    add_code_box(
        s, 64, 150, 560, B3644_CODE[:21],
        title="b3644_part1.cpp", hl_lines=[12, 14, 15, 20, 21],
        size_px=14.0, line_h_px=19.2, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 150, 568, B3644_CODE[21:],
        title="b3644_part2.cpp", hl_lines=[5, 9, 10, 11, 15],
        size_px=14.0, line_h_px=21.2, head_h=28, pad_y=8, start_ln=22,
    )

    add_callout(s, 64, 600, 1152, 54, "时间复杂度 **`O(n + m)`** · 空间 **`O(n + m)`** · 官方样例输出 **`2 4 5 3 1`**", tone="mint", size=16.5)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_mst_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 最小生成树 MST", "用最少的花费，把 n 个村庄全部连通！")

    # Card 1: Original graph
    add_card(s, 64, 160, 368, 300, tone="white", radius=16, accent_top=T.TEXT_MUTED)
    add_text(s, 86, 182, 324, 28, "原图（4 点 5 边）", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    g1, g2, g3, g4 = (158, 280), (338, 280), (158, 404), (338, 404)
    add_line(s, g1[0], g1[1], g2[0], g2[1], color=T.TEXT_MUTED, width_px=2.4)
    add_line(s, g1[0], g1[1], g3[0], g3[1], color=T.TEXT_MUTED, width_px=2.4)
    add_line(s, g2[0], g2[1], g3[0], g3[1], color=T.TEXT_MUTED, width_px=2.4)
    add_line(s, g2[0], g2[1], g4[0], g4[1], color=T.TEXT_MUTED, width_px=2.4)
    add_line(s, g3[0], g3[1], g4[0], g4[1], color=T.TEXT_MUTED, width_px=2.4)
    _draw_weight_label(s, 248, 266, "2", tone="slate")
    _draw_weight_label(s, 138, 342, "4", tone="slate")
    _draw_weight_label(s, 248, 342, "1", tone="slate")
    _draw_weight_label(s, 358, 342, "5", tone="slate")
    _draw_weight_label(s, 248, 418, "3", tone="slate")
    for p, lb in [(g1, "1"), (g2, "2"), (g3, "3"), (g4, "4")]:
        _draw_node(s, p[0], p[1], lb, r=20, tone="slate", size=16)

    # Card 2: Bad spanning tree
    add_card(s, 456, 160, 368, 300, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 478, 182, 324, 28, "普通生成树（总权 11）", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    h1, h2, h3, h4 = (550, 280), (730, 280), (550, 404), (730, 404)
    add_line(s, h1[0], h1[1], h2[0], h2[1], color=T.TONES["amber"]["strong"], width_px=3.6)
    add_line(s, h1[0], h1[1], h3[0], h3[1], color=T.TONES["amber"]["strong"], width_px=3.6)
    add_line(s, h2[0], h2[1], h4[0], h4[1], color=T.TONES["amber"]["strong"], width_px=3.6)
    _draw_weight_label(s, 640, 266, "2", tone="amber")
    _draw_weight_label(s, 530, 342, "4", tone="amber")
    _draw_weight_label(s, 750, 342, "5", tone="amber")
    for p, lb in [(h1, "1"), (h2, "2"), (h3, "3"), (h4, "4")]:
        _draw_node(s, p[0], p[1], lb, r=20, tone="amber", size=16)

    # Card 3: True MST
    add_card(s, 848, 160, 368, 300, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 870, 182, 324, 28, "最小生成树 MST（总权 6！）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    m1, m2, m3, m4 = (942, 280), (1122, 280), (942, 404), (1122, 404)
    add_line(s, m1[0], m1[1], m2[0], m2[1], color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, m2[0], m2[1], m3[0], m3[1], color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, m3[0], m3[1], m4[0], m4[1], color=T.TONES["mint"]["strong"], width_px=4.0)
    _draw_weight_label(s, 1032, 266, "2", tone="mint")
    _draw_weight_label(s, 1032, 342, "1", tone="mint")
    _draw_weight_label(s, 1032, 418, "3", tone="mint")
    for p, lb in [(m1, "1"), (m2, "2"), (m3, "3"), (m4, "4")]:
        _draw_node(s, p[0], p[1], lb, r=20, tone="mint", size=16)

    add_callout(s, 64, 496, 1152, 128, "最小生成树（Minimum Spanning Tree，MST）三个硬条件：\n1. 包含图中**全部 `n` 个顶点**；  2. 恰好选择 **`n - 1` 条边**（连通且无环 = 一棵树）；  3. 所有选中边的**边权总和最小**！\n（如果原图本身不连通，则**不存在**最小生成树！）", tone="sky", size=17)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_mst_properties(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 正确性直觉", "为什么“每次贪心选最轻边”居然真的能拿全局最优？")

    add_card(s, 64, 162, 560, 326, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 186, 504, 30, "切分定理（Cut Property）", size=20, color=T.PRIMARY_DARK, bold=True)
    # Draw cut diagram: dashed vertical line dividing two sets
    add_line(s, 344, 240, 344, 392, color=T.TONES["amber"]["strong"], width_px=2.2, dash=True)
    add_line(s, 232, 276, 456, 276, color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, 232, 356, 456, 356, color=T.TEXT_MUTED, width_px=2.0, dash=True)
    _draw_weight_label(s, 344, 276, "1", tone="mint", w=34, h=22)
    _draw_weight_label(s, 344, 356, "9", tone="slate", w=34, h=22)
    _draw_node(s, 232, 276, "A", r=22, tone="sky")
    _draw_node(s, 232, 356, "B", r=22, tone="sky")
    _draw_node(s, 456, 276, "C", r=22, tone="violet")
    _draw_node(s, 456, 356, "D", r=22, tone="violet")
    add_text(s, 92, 404, 504, 68, "把点任意切成左右两堆，**跨过切口的最轻那条边**（权 `1`）\n一定属于某棵 MST！（交换证明：用 `1` 换掉更重的跨边 `9` 更省！）", size=15.4, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 656, 162, 560, 326, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 186, 504, 30, "两大经典算法 = 切分定理的两种用法", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 240, 504, 224, [
        "**Kruskal（加边法）**：把所有边按权从小到大排序；每条合法跨边（两端不在同一连通块）都是切口上的最轻边！",
        "**Prim（加点法）**：把点切成“已入树 `S`”和“未入树 `V - S`”；每次拉进来距离 `S` 最近的点，选的就是切口上的最轻边！",
        "**推论**：如果边权各不相同，MST **唯一**；存在相等边权时可能有多种形态，但**总权值一定唯一！**",
    ], size=16.2, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    add_callout(s, 64, 524, 1152, 98, "这就是算法竞赛里最优雅的贪心之一：局部每次拿最轻的“合法桥”，拼起来恰好就是全局最省的生成树！", tone="mint", size=18)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_kruskal_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · Kruskal 算法", "Kruskal：边排序 + 并查集 `Find(x)` 判环")

    add_code_box(
        s, 64, 158, 636,
        [
            "sort(e + 1, e + m + 1);       // 1. 所有边按权升序",
            "for (int i = 1; i <= n; i++)",
            "    fa[i] = i;                // 2. 初始化并查集",
            "int cnt = 0; ll ans = 0;",
            "for (int i = 1; i <= m; i++)",
            "{",
            "    int fx = Find(e[i].u);",
            "    int fy = Find(e[i].v);",
            "    if (fx != fy)             // 3. 不连通才加边",
            "    {",
            "        fa[fx] = fy;          //    合并连通块",
            "        ans += e[i].w;",
            "        cnt++;",
            "        if (cnt == n - 1) break;",
            "    }",
            "}",
        ],
        title="kruskal_core.cpp", hl_lines=[1, 7, 8, 9, 11, 14],
        size_px=14.0, line_h_px=22.4, head_h=28, pad_y=10,
    )

    add_card(s, 728, 158, 488, 250, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 756, 182, 432, 30, "为什么用并查集？", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 756, 224, 432, 168, [
        "加边 `(u, v)` 会成环，等价于 **`u` 和 `v` 已经连通**！",
        "并查集 `Find(u) == Find(v)` 近 **`O(1)`** 可判定。",
        "遇到自环 `(u, u)`：`Find(u) == Find(u)` **自动跳过**！",
    ], size=16.5, space_after=12)

    add_card(s, 728, 430, 488, 198, tone="violet", radius=16)
    add_text(s, 756, 456, 432, 28, "复杂度 & 判不连通", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 756, 496, 432, 114, [
        "瓶颈在排序：**`O(m log m)`**（几乎无视 `n` 的大小！）。",
        "循环结束若 **`cnt < n - 1`**：图不连通，输出 `orz`！",
        "特别适合**稀疏图**和**已给边集**的题目！",
    ], size=16.0, bullet_color=T.TONES["violet"]["strong"], space_after=8)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_kruskal_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · Kruskal 手推", "5 点 7 边无向图：按边权升序逐条“选 / 舍”")

    # Left: graph diagram
    add_card(s, 64, 158, 466, 378, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 180, 418, 28, "最终选出 4 条 MST 边（绿色实线）", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    p1, p2, p3, p4, p5 = (150, 268), (300, 240), (446, 300), (200, 424), (378, 434)
    # Rejected edges first (dashed pink)
    add_line(s, p1[0], p1[1], p4[0], p4[1], color=T.TONES["pink"]["strong"], width_px=2.2, dash=True)
    add_line(s, p2[0], p2[1], p5[0], p5[1], color=T.TONES["pink"]["strong"], width_px=2.2, dash=True)
    add_line(s, p4[0], p4[1], p5[0], p5[1], color=T.TONES["pink"]["strong"], width_px=2.2, dash=True)
    # MST edges (solid mint)
    add_line(s, p1[0], p1[1], p2[0], p2[1], color=T.TONES["mint"]["strong"], width_px=4.2)
    add_line(s, p2[0], p2[1], p3[0], p3[1], color=T.TONES["mint"]["strong"], width_px=4.2)
    add_line(s, p2[0], p2[1], p4[0], p4[1], color=T.TONES["mint"]["strong"], width_px=4.2)
    add_line(s, p3[0], p3[1], p5[0], p5[1], color=T.TONES["mint"]["strong"], width_px=4.2)
    _draw_weight_label(s, 224, 240, "2", tone="mint")
    _draw_weight_label(s, 376, 256, "1", tone="mint")
    _draw_weight_label(s, 232, 336, "3", tone="mint")
    _draw_weight_label(s, 418, 368, "4", tone="mint")
    _draw_weight_label(s, 152, 350, "5", tone="pink")
    _draw_weight_label(s, 344, 346, "6", tone="pink")
    _draw_weight_label(s, 290, 444, "7", tone="pink")
    for p, lb in [(p1, "1"), (p2, "2"), (p3, "3"), (p4, "4"), (p5, "5")]:
        _draw_node(s, p[0], p[1], lb, r=21, tone="sky", size=16.5)
    add_text(s, 88, 480, 418, 36, "最小生成树总边权 = `1 + 2 + 3 + 4 = 10`", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # Right: sorted edges table
    add_table(
        s, 556, 158, 660, 378,
        headers=["边 `(u, v)`", "边权 `w`", "选 / 舍", "原因", "`cnt`", "`ans`"],
        rows=[
            ["`(2, 3)`", "`1`", "**选**", "2, 3 不连通", "1", "1"],
            ["`(1, 2)`", "`2`", "**选**", "1, 2 不连通", "2", "3"],
            ["`(2, 4)`", "`3`", "**选**", "2, 4 不连通", "3", "6"],
            ["`(3, 5)`", "`4`", "**选**", "3, 5 不连通", "**4**", "**10**"],
            ["`(1, 4)`", "`5`", "舍", "已达 `n - 1` 条 / 成环", "4", "10"],
            ["`(2, 5)`", "`6`", "舍", "提前 `break` 跳过", "4", "10"],
            ["`(4, 5)`", "`7`", "舍", "提前 `break` 跳过", "4", "10"],
        ],
        col_widths=[110, 88, 76, 238, 72, 76],
        header_size=14.8, cell_size=14.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "mint", "mint", "pink", None, None],
    )

    add_callout(s, 64, 566, 1152, 70, "一凑齐 `cnt == n - 1 = 4` 条边，就可以立刻 **`break`**！剩下的更重边再怎么看也只会形成环！", tone="sky", size=17)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_p3366_kruskal_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2（Kruskal）", "洛谷 P3366：【模板】最小生成树（Kruskal 完整代码）")

    add_code_box(
        s, 64, 148, 560, P3366_KRUSKAL_CODE[:26],
        title="p3366_kruskal_1.cpp", hl_lines=[9, 10, 11, 16, 20],
        size_px=14.0, line_h_px=16.0, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 648, 148, 568, P3366_KRUSKAL_CODE[26:],
        title="p3366_kruskal_2.cpp", hl_lines=[4, 6, 11, 12, 17, 21, 22],
        size_px=14.0, line_h_px=16.0, head_h=24, pad_y=6, start_ln=27,
    )

    add_callout(s, 64, 608, 1152, 46, "`n ≤ 5000, m ≤ 2 × 10^{5}`  |  排序 `O(m log m)`  |  重边/自环自动处理  |  不连通输出 `orz`", tone="mint", size=15.8)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_prim_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · Prim 算法", "Prim：像滚雪球一样，从 1 个点向外“长出一棵树”")

    add_code_box(
        s, 64, 158, 636,
        [
            "// 朴素 O(n^2) Prim：适合极稠密图 (m ≈ n^2)",
            "for (int i = 1; i <= n; i++) dis[i] = INF;",
            "dis[1] = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    int u = -1;",
            "    for (int j = 1; j <= n; j++)",
            "        if (!vis[j] && (u == -1 || dis[j] < dis[u]))",
            "            u = j;",
            "    if (dis[u] == INF) return false; // 不连通",
            "    vis[u] = true; ans += dis[u];",
            "    for (int v = 1; v <= n; v++)",
            "        if (!vis[v] && g[u][v] < dis[v])",
            "            dis[v] = g[u][v];        // 直接比单边权!",
            "}",
        ],
        title="prim_naive_core.cpp", hl_lines=[8, 11, 13, 14],
        size_px=14.0, line_h_px=22.4, head_h=28, pad_y=10,
    )

    add_card(s, 728, 158, 488, 252, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 756, 182, 432, 30, "`dis[v]` 的含义最容易和 Dijkstra 混淆！", size=18, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 756, 224, 432, 166, [
        "**Prim 的 `dis[v]`**：点 `v` 到**整棵已选树**的**单条最短边权**（`w < dis[v]`）！",
        "**Dijkstra 的 `dis[v]`**（下一讲）：点 `v` 到**起点 `s`** 的**累加路径长度**（`dis[u] + w < dis[v]`）！",
    ], size=16.0, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 728, 432, 488, 196, tone="amber", radius=16)
    add_text(s, 756, 456, 432, 28, "什么时候比 Kruskal 更香？", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 756, 496, 432, 112, [
        "完全图 / 极稠密图（`n = 2000, m ≈ 2 × 10^{6}`）！",
        "用朴素 `O(n^{2})` Prim 根本不用存、不用排 `m` 条边！",
        "稀疏图则把“找最小 `u`”换成小根堆 → **`O(m log n)`**！",
    ], size=15.6, bullet_color=T.TONES["amber"]["strong"], space_after=8)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_prim_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · Prim 手推", "堆优化 Prim：从点 1 出发，逐步把最近的点吸进树里")

    add_table(
        s, 64, 158, 1152, 286,
        headers=["步数", "出队并入树 `u`", "入树代价 `d`", "新松弛的邻边 `(v, w)`", "入树后未访点 `dis` 快照", "累加 `ans`"],
        rows=[
            ["初始", "-", "-", "起点入堆 `{1, 0}`", "`[1:0, 2:INF, 3:INF, 4:INF, 5:INF]`", "0"],
            ["1", "**`1`**", "`0`", "`(2, 2), (4, 5)`", "`[2:2, 3:INF, 4:5, 5:INF]`", "0"],
            ["2", "**`2`**", "`2`", "`(3, 1), (4, 3), (5, 6)`", "`[3:1, 4:3, 5:6]`", "2"],
            ["3", "**`3`**", "`1`", "`(5, 4)`（比 6 更小！）", "`[4:3, 5:4]`", "3"],
            ["4", "**`4`**", "`3`", "`(5, 7)`（不优于 4，忽略）", "`[5:4]`", "6"],
            ["5", "**`5`**", "`4`", "无未访问邻居", "全部入树！`cnt = 5`", "**10**"],
        ],
        col_widths=[78, 134, 110, 286, 424, 120],
        header_size=14.8, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", "mint", None, "sky"],
    )

    add_card(s, 64, 470, 560, 156, tone="mint", radius=16)
    add_text(s, 92, 494, 504, 28, "堆里有重复点怎么办？（惰性删除）", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 92, 530, 504, 78, "点 `5` 先后以 `(5, 6)` 和 `(5, 4)` 入堆。\n`4` 更小，会先出队并把 **`vis[5] = true`**；\n之后 `(5, 6)` 出队时遇到 **`if (vis[u]) continue;`** 直接丢掉！", size=15.4, color=T.TEXT, line_spacing=1.45)

    add_card(s, 656, 470, 560, 156, tone="sky", radius=16)
    add_text(s, 684, 494, 504, 28, "别忘了检查重边！", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 684, 530, 504, 78, "邻接表版 Prim 把重边全存进 `g[u]` 也没关系：\n只有权值最小的边会更新 `dis[v]` 并率先出堆！\n（如果用邻接矩阵，读入务必写 **`min(g[u][v], w)`**！）", size=15.4, color=T.TEXT, line_spacing=1.45)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_p3366_prim_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2（Prim）", "洛谷 P3366：【模板】最小生成树（Prim 堆优化代码）")

    add_code_box(
        s, 64, 140, 560, P3366_PRIM_CODE[:33],
        title="p3366_prim_1.cpp", hl_lines=[13, 14, 15, 31, 32],
        size_px=13.6, line_h_px=13.0, head_h=22, pad_y=9,
    )
    add_code_box(
        s, 648, 140, 568, P3366_PRIM_CODE[33:],
        title="p3366_prim_2.cpp", hl_lines=[8, 13, 14, 15, 16, 21, 22],
        size_px=13.6, line_h_px=13.0, head_h=22, pad_y=9, start_ln=34,
    )

    add_callout(s, 64, 618, 1152, 42, "注意第 46 行 **`if (vis[u]) continue;`** 必须写在 **`ans += cur.d; cnt++;`** 之前！否则重复点会被加两次！", tone="amber", size=15.2)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_kruskal_vs_prim(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 双解对比", "Kruskal vs Prim：考场遇到 MST 题到底选哪一个？")

    add_table(
        s, 64, 162, 1152, 342,
        headers=["对比维度", "Kruskal（加边法）", "Prim 堆优化 / 朴素版（加点法）"],
        rows=[
            ["思考视角", "全局按边权排序，逐条选不构成环的边", "从单点出发，每次吸纳离当前树最近的点"],
            ["核心数据结构", "结构体数组 + 排序 + 并查集 `Find(x)`", "邻接表 + 小根堆（或邻接矩阵）"],
            ["时间复杂度", "**`O(m log m)`**", "堆优化 `O(m log n)` / 朴素 **`O(n^{2})`**"],
            ["最擅长图类型", "**稀疏图**、已给边集、边权动态问题", "**极稠密图** / 平面点欧氏距离完全图"],
            ["代码好写程度", "极短极稳（主力首选！）", "与下一讲堆优化 Dijkstra 几乎一模一样"],
            ["判不连通条件", "循环结束 **`cnt < n - 1`**", "循环结束 **`cnt < n`**"],
        ],
        col_widths=[200, 476, 476],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", "amber", None, "pink"],
    )

    add_callout(s, 64, 536, 1152, 88, "实战黄金口诀：**平时 MST 无脑上 Kruskal（写得快、不易错）；**\n遇到“`n ≤ 5000` 个平面点任意两两连边（`m ≈ 1.2 × 10^{7}`）”存不下所有边时，**果断上朴素 `O(n^{2})` Prim！**", tone="mint", size=17)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "拓扑排序与最小生成树最常见的 6 个致命 Bug")

    pitfalls = [
        ("1", "拓扑排序建反边", "谁必须先做谁指向谁！`u → v` 对应 `indeg[v]++`，别反写成 `indeg[u]++`。", "pink"),
        ("2", "忘判环 / 忘判不连通", "Kahn 结束查 **`cnt < n`**；Kruskal 查 **`cnt < n - 1`**，Prim 查 **`cnt < n`**。", "amber"),
        ("3", "并查集忘初始化", "Kruskal 前必须写 `for (i = 1..n) fa[i] = i;`，否则 `Find` 死循环或全连通！", "pink"),
        ("4", "Prim 忘写 `vis[u]` 跳过", "出队后不判断 `if (vis[u]) continue;` 会把同一点重复计入 `ans` 和 `cnt`。", "amber"),
        ("5", "把 `dis` 更新写成累加", "Prim 比较的是单边权 **`w < dis[v]`**，不是 Dijkstra 的 `dis[u] + w < dis[v]`！", "violet"),
        ("6", "`ans` 开 `int` 溢出", "边权上 `10^{9}`、`n` 上 `10^{5}` 时 MST 总权远超 `2.1 × 10^{9}` → 养成开 **`ll`** 好习惯！", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.4, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 总结与练习", "一页回顾第 21 讲核心模型 & 必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲三大核心模板速记", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**Kahn 拓扑排序**：`indeg == 0` 入队 → 出队减邻居入度 → `cnt < n` 即有环（`O(n + m)`）。",
        "**Kruskal**：边升序排序 + 并查集 `Find(u) != Find(v)` → 选满 `n - 1` 条停（`O(m log m)`）。",
        "**Prim**：`vis[] + dis[]`（存到树的最短单边）+ 小根堆（`O(m log n)`）/ 朴素（`O(n^{2})`）。",
        "**共同灵魂**：**贪心 / 不变量 + 严格的计数校验**！",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 21 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 266,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["B3644", "拓扑排序 / 家谱树", "Kahn 入度队列模板"],
            ["P3366", "最小生成树", "Kruskal 与 Prim 双解"],
            ["P1113", "杂务", "拓扑序 + 最早完成 DP"],
            ["P4017", "最大食物链计数", "DAG 上路径方案数"],
            ["P1195", "口袋的天空", "Kruskal 选 `n - k` 条边"],
            ["P1194", "买礼物", "超级源点转 MST"],
        ],
        col_widths=[96, 200, 208],
        header_size=15, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 514, 504, 38, "下一讲预告（第 22 讲）：**最短路算法（Floyd / Dijkstra / SPFA）**", size=14.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "掌握了 Prim 的小根堆写法，下一讲你只需要改**一个加号**就能瞬间学会 Dijkstra！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_dag_concept,
        slide_04_kahn_concept,
        slide_05_kahn_trace,
        slide_06_cycle_variants,
        slide_07_b3644_intro,
        slide_08_b3644_code,
        slide_09_mst_intro,
        slide_10_mst_properties,
        slide_11_kruskal_concept,
        slide_12_kruskal_trace,
        slide_13_p3366_kruskal_code,
        slide_14_prim_concept,
        slide_15_prim_trace,
        slide_16_p3366_prim_code,
        slide_17_kruskal_vs_prim,
        slide_18_pitfalls,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
