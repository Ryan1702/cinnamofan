"""生成第 22 讲 PPTX：最短路算法（CinnamoFan 天空浅蓝白主题，20 页）."""

import math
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

TOTAL = 21
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 22 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "22-最短路算法.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
B3647_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "#define INF 0x3f3f3f3f",
    "using namespace std;",
    "int dis[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= n; j++)",
    "            dis[i][j] = (i == j ? 0 : INF);",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, w;",
    "        cin >> u >> v >> w;",
    "        dis[u][v] = min(dis[u][v], w);",
    "        dis[v][u] = min(dis[v][u], w);",
    "    }",
    "    for (int k = 1; k <= n; k++)",
    "        for (int i = 1; i <= n; i++)",
    "            for (int j = 1; j <= n; j++)",
    "                if (dis[i][k] < INF && dis[k][j] < INF)",
    "                    dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j]);",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= n; j++)",
    "            cout << dis[i][j] << (j == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

P4779_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "const ll INF = 4000000000000000000LL;",
    "struct Edge",
    "{",
    "    int v;",
    "    ll w;",
    "};",
    "struct Node",
    "{",
    "    int u;",
    "    ll d;",
    "    bool operator<(const Node &other) const",
    "    {",
    "        return d > other.d;",
    "    }",
    "};",
    "vector<Edge> g[Maxn + 5];",
    "ll dis[Maxn + 5];",
    "bool vis[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m, s;",
    "    cin >> n >> m >> s;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v;",
    "        ll w;",
    "        cin >> u >> v >> w;",
    "        g[u].push_back({v, w});",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        dis[i] = INF;",
    "    dis[s] = 0;",
    "    priority_queue<Node> q;",
    "    q.push({s, 0});",
    "    while (!q.empty())",
    "    {",
    "        Node cur = q.top();",
    "        q.pop();",
    "        int u = cur.u;",
    "        if (vis[u])",
    "            continue;",
    "        vis[u] = true;",
    "        for (int i = 0; i < (int)g[u].size(); i++)",
    "        {",
    "            int v = g[u][i].v;",
    "            ll w = g[u][i].w;",
    "            if (dis[u] + w < dis[v])",
    "            {",
    "                dis[v] = dis[u] + w;",
    "                q.push({v, dis[v]});",
    "            }",
    "        }",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        cout << dis[i] << (i == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

P3385_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 2005",
    "using namespace std;",
    "typedef long long ll;",
    "const ll INF = 4000000000000000000LL;",
    "struct Edge",
    "{",
    "    int v;",
    "    ll w;",
    "};",
    "vector<Edge> g[Maxn + 5];",
    "ll dis[Maxn + 5];",
    "int cnt[Maxn + 5];",
    "bool inQ[Maxn + 5];",
    "bool spfa(int n)",
    "{",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        dis[i] = INF;",
    "        cnt[i] = 0;",
    "        inQ[i] = false;",
    "    }",
    "    queue<int> q;",
    "    dis[1] = 0;",
    "    inQ[1] = true;",
    "    q.push(1);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        inQ[u] = false;",
    "        for (int i = 0; i < (int)g[u].size(); i++)",
    "        {",
    "            int v = g[u][i].v;",
    "            ll w = g[u][i].w;",
    "            if (dis[u] + w < dis[v])",
    "            {",
    "                dis[v] = dis[u] + w;",
    "                cnt[v] = cnt[u] + 1;",
    "                if (cnt[v] >= n)",
    "                    return true;",
    "                if (!inQ[v])",
    "                {",
    "                    q.push(v);",
    "                    inQ[v] = true;",
    "                }",
    "            }",
    "        }",
    "    }",
    "    return false;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int T;",
    "    cin >> T;",
    "    while (T--)",
    "    {",
    "        int n, m;",
    "        cin >> n >> m;",
    "        for (int i = 1; i <= n; i++)",
    "            g[i].clear();",
    "        for (int i = 1; i <= m; i++)",
    "        {",
    "            int u, v;",
    "            ll w;",
    "            cin >> u >> v >> w;",
    "            g[u].push_back({v, w});",
    "            if (w >= 0)",
    "                g[v].push_back({u, w});",
    "        }",
    "        if (spfa(n))",
    "            cout << \"YES\\n\";",
    "        else",
    "            cout << \"NO\\n\";",
    "    }",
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


def _draw_weight_label(slide, mx, my, text, tone="white", w=34, h=22, size=14):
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 22 讲", tone="sky", size=15)

    add_text(s, 72, 208, 640, 134, "最短路\n三大算法", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Floyd  ·  Dijkstra  ·  Bellman-Ford / SPFA", size=19, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 68, "从全源 `O(n^{3})` 到单源 `O(m log n)`，再到负权与负环检测，\n一张选型表彻底搞定竞赛图论最核心命题！", size=18.2, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 148, 38, "Floyd 全源", tone="sky", size=15)
    add_chip(s, 234, 536, 164, 38, "Dijkstra 堆优化", tone="mint", size=15)
    add_chip(s, 412, 536, 152, 38, "SPFA 判负环", tone="pink", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # Preview card: Dijkstra 4-node directed graph
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 204, 406, 24, "绕路 `1 → 2 → 3 → 4` 比直飞更短！", size=14.8, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    p1, p2, p3, p4 = (824, 326), (944, 260), (998, 382), (1126, 316)
    _draw_dir_edge(s, p1[0], p1[1], p2[0], p2[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, p2[0], p2[1], p3[0], p3[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, p3[0], p3[1], p4[0], p4[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, p1[0], p1[1], p3[0], p3[1], r1=21, r2=21, color=T.CARD_BORDER, width_px=2.0)
    _draw_dir_edge(s, p2[0], p2[1], p4[0], p4[1], r1=21, r2=21, color=T.CARD_BORDER, width_px=2.0)
    _draw_weight_label(s, 874, 276, "2", tone="mint")
    _draw_weight_label(s, 978, 320, "1", tone="mint")
    _draw_weight_label(s, 1072, 366, "2", tone="mint")
    _draw_weight_label(s, 902, 372, "5", tone="slate")
    _draw_weight_label(s, 1042, 270, "6", tone="slate")
    _draw_node(s, p1[0], p1[1], "1", r=21, tone="sky")
    _draw_node(s, p2[0], p2[1], "2", r=21, tone="mint")
    _draw_node(s, p3[0], p3[1], "3", r=21, tone="mint")
    _draw_node(s, p4[0], p4[1], "4", r=21, tone="violet")

    add_rect(s, 780, 442, 394, 56, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.2, radius=12)
    add_text(s, 792, 442, 370, 56, "核心松弛：`dis[v] = min(dis[v], dis[u] + w_{uv})`", size=14.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_chip(s, 790, 518, 374, 38, "配套：洛谷 B3647 · P4779 · P3385", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "松弛操作与选型表", "看懂最短路的统一本质——三角形不等式松弛，\n拿到题 3 秒判断该上哪种算法。", "sky", 64, 158),
        ("02", "Floyd 全源最短路", "理解 DP 状态压缩，彻底搞懂\n为什么中转点 **`k` 必须放在最外层循环**！", "violet", 656, 158),
        ("03", "Dijkstra 朴素与堆优化", "非负权单源王者：证明贪心正确性、看懂负权反例，\n写熟 `O(m log n)` 小根堆 AC 模板。", "mint", 64, 348),
        ("04", "Bellman-Ford / SPFA", "处理负权边与负环检测！吃透 P3385\n两大坑点：正边双向负边单向 + 起点可达。", "pink", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 78, 456, 68, desc, size=16.8, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 74, "和第 18 讲串联：所有边权都是 `1` 用 **BFS**；边权是 `0 / 1` 用 **0-1 BFS**；一般带权图就用**本讲三大算法**！", tone="sky", size=17.2)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_relax_and_table(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 选型决策表", "最短路统一核心“松弛” + 考场 3 秒选型表")

    add_callout(s, 64, 152, 1152, 70, "所有最短路算法都在反复做同一件事 —— **松弛（Relax）**：\n若从 `u` 经边 `(u, v, w)` 走到 `v` 比目前记录更短，即 **`dis[u] + w < dis[v]`**，就更新 **`dis[v] = dis[u] + w`**！", tone="mint", size=16.5)

    add_table(
        s, 64, 244, 1152, 342,
        headers=["题型特征 / 数据范围", "首选算法", "负权边?", "时间复杂度", "典型模板题"],
        rows=[
            ["**无权图**（所有边权 = 1）", "普通 BFS（第 18 讲）", "否", "`O(n + m)`", "网格迷宫最少步数"],
            ["**多源/全源**，`n ≤ 400`", "**Floyd**", "可（无负环）", "`O(n^{3})`", "洛谷 B3647"],
            ["单源 + **非负权** + 稠密图 `n ≤ 5000`", "**朴素 Dijkstra**", "否", "`O(n^{2})`", "完全图最短路"],
            ["单源 + **非负权** + 稀疏图 `n, m ≤ 2 × 10^{5}`", "**堆优化 Dijkstra**", "否", "`O(m log n)`", "洛谷 P4779（必背）"],
            ["单源 + **含负权** / **判负环**", "**SPFA / Bellman-Ford**", "**可！**", "`O(nm)` 最坏", "洛谷 P3385"],
        ],
        col_widths=[368, 224, 128, 178, 254],
        header_size=15.2, cell_size=14.6,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", None, "mint", "pink"],
    )

    add_callout(s, 64, 606, 1152, 48, "铁律：**只要题目保证所有边权 `≥ 0`，闭眼上 Dijkstra！** 千万别贪省事用 SPFA，正权图出题人最爱卡 SPFA！", tone="amber", size=16)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_floyd_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · Floyd 全源最短路", "为什么只有 5 行代码，中转点 `k` 却必须在最外层？")

    add_code_box(
        s, 64, 158, 636,
        [
            "// 初始: dis[i][i] = 0, 有边取 min, 无边 INF",
            "for (int k = 1; k <= n; k++)       // 中转点",
            "    for (int i = 1; i <= n; i++)   // 起点 i",
            "        for (int j = 1; j <= n; j++) // 终点 j",
            "            if (dis[i][k] < INF && dis[k][j] < INF)",
            "                dis[i][j] = min(dis[i][j],",
            "                                dis[i][k] + dis[k][j]);",
        ],
        title="floyd_core.cpp", hl_lines=[2, 5, 6],
        size_px=14.0, line_h_px=26.5, head_h=28, pad_y=12,
    )

    add_card(s, 728, 158, 488, 224, tone="violet", radius=16)
    add_text(s, 756, 182, 432, 30, "本质是三维区间/阶段 DP！", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 756, 222, 432, 140, "原状态 **`dp[k][i][j]`** 表示：\n“从 `i` 到 `j`，中间只允许借道 **`{1, 2, ..., k}`**\n这些中转点的最短距离。”\n因为第 `k` 层只依赖第 `k - 1` 层，直接省掉第一维！", size=15.8, color=T.TEXT, line_spacing=1.5)

    add_card(s, 728, 404, 488, 224, tone="pink", radius=16)
    add_text(s, 756, 428, 432, 28, "写错成 `i, j, k` 为什么会错？", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 756, 468, 432, 142, [
        "`i, j, k` 固定一对 `(i, j)` 只尝试**单步**中转一次。",
        "如果 `dis[i][k]` 自己还要绕道别点才能算准，你就拿着**还没更新好的旧值**去拼结果，彻底漏解！",
    ], size=15.8, bullet_color=T.TONES["pink"]["strong"], space_after=10)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_floyd_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · Floyd 手推反例", "亲眼看 `1 → 4 → 3 → 2` 怎么被错写顺序 `i, j, k` 漏掉！")

    add_card(s, 64, 158, 560, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 28, "一条长 3 跳的最短路：`1 → 4 → 3 → 2`（总长 3）", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    f1, f4, f3, f2 = (140, 296), (272, 296), (404, 296), (536, 296)
    _draw_dir_edge(s, f1[0], f1[1], f4[0], f4[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, f4[0], f4[1], f3[0], f3[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, f3[0], f3[1], f2[0], f2[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_weight_label(s, 206, 272, "1", tone="mint")
    _draw_weight_label(s, 338, 272, "1", tone="mint")
    _draw_weight_label(s, 470, 272, "1", tone="mint")
    _draw_node(s, f1[0], f1[1], "1", r=21, tone="sky")
    _draw_node(s, f4[0], f4[1], "4", r=21, tone="amber")
    _draw_node(s, f3[0], f3[1], "3", r=21, tone="amber")
    _draw_node(s, f2[0], f2[1], "2", r=21, tone="violet")
    add_text(s, 92, 344, 504, 96, "若把循环写成 **`i, j, k`**：\n算 `(i=1, j=2)` 时，`dis[1][3]` 还是 **`INF`**（中转点 `4` 未算过）！\n等后面算出 `dis[1][3] = 2`，程序不再回头重算 `(1, 2)` → **错得 `INF`！**", size=14.4, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_card(s, 656, 158, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 28, "正确顺序 `k, i, j` 的逐步演化", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 684, 224, 504, 202,
        headers=["阶段 `k`", "新中转点", "新打通路径", "`dis[1][2]`"],
        rows=[
            ["`k = 1..2`", "1, 2", "无新连接", "`INF`"],
            ["`k = 3`", "允许过 `3`", "打通 `4→3→2` (长 2)", "`INF`"],
            ["`k = 4`", "允许过 `4`", "打通 `1→4→2` (1+2)", "**`3` (正确)**"],
        ],
        col_widths=[102, 96, 194, 112],
        header_size=14.2, cell_size=14.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "amber", "mint"],
    )

    add_callout(s, 64, 488, 1152, 128, "记住这句话：**Floyd 外层枚举的不是起点 `i`，而是“中转点集合一步步变大”！**\n而且注意 `if (dis[i][k] < INF && dis[k][j] < INF)` 保护 —— 哪怕图里有负权边，也不会把 `INF + (-5)` 误当成合法路径！", tone="sky", size=17)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_b3647_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "洛谷 B3647：【模板】Floyd 完整 C++17 代码")

    add_code_box(
        s, 64, 146, 684, B3647_CODE,
        title="b3647_floyd.cpp", hl_lines=[12, 17, 18, 20, 23, 24],
        size_px=13.8, line_h_px=15.6, head_h=24, pad_y=10,
    )

    add_card(s, 774, 150, 442, 224, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 800, 174, 390, 28, "题目要点（`n ≤ 100, m ≤ 4500`）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 800, 214, 390, 144, [
        "无向带权图，**可能有重边与自环**！",
        "读边务必写 **`min(dis[u][v], w)`**，别直接赋值 `=` 覆盖！",
        "输出 `n × n` 矩阵，表示任意两点间最短距离。",
    ], size=15.5, space_after=10)

    add_card(s, 774, 396, 442, 216, tone="mint", radius=16)
    add_text(s, 800, 420, 390, 28, "Floyd 隐藏神技", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 800, 460, 390, 134, [
        "**判负环**：跑完若存在 `dis[i][i] < 0`！",
        "**传递闭包**：用 `bool` 写 `g[i][j] |= g[i][k] && g[k][j]`！",
        "时间 `O(n^{3})` · `n = 400` 约 `6.4 × 10^{7}` 次，稳过！",
    ], size=15.2, bullet_color=T.TONES["mint"]["strong"], space_after=9)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_dijkstra_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · Dijkstra 直觉", "非负权图的贪心奇迹：为什么“最近的未锁定点”已定型？")

    add_card(s, 64, 158, 600, 322, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 544, 28, "图解反证：起点 `s` 已锁定集合 `S`（蓝色）", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    # Dashed region divider
    add_line(s, 290, 224, 290, 434, color=T.TONES["amber"]["strong"], width_px=2.2, dash=True)
    add_text(s, 120, 220, 150, 24, "已锁定 S", size=14.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 360, 220, 220, 24, "未锁定 V - S", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    ps, pu, px_ = (168, 330), (414, 286), (414, 392)
    _draw_dir_edge(s, ps[0], ps[1], pu[0], pu[1], r1=22, r2=22, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, ps[0], ps[1], px_[0], px_[1], r1=22, r2=22, color=T.TEXT_MUTED, width_px=2.2)
    _draw_dir_edge(s, px_[0], px_[1], pu[0], pu[1], r1=22, r2=22, color=T.TONES["amber"]["strong"], width_px=2.4)
    _draw_weight_label(s, 290, 296, "dis[u]=3", tone="mint", w=84, h=24, size=14)
    _draw_weight_label(s, 290, 384, "dis[x]=5", tone="slate", w=84, h=24, size=14)
    _draw_weight_label(s, 466, 338, "w >= 0", tone="amber", w=74, h=24, size=14)
    _draw_node(s, ps[0], ps[1], "s", r=22, tone="sky")
    _draw_node(s, pu[0], pu[1], "u", r=22, tone="mint")
    _draw_node(s, px_[0], px_[1], "x", r=22, tone="amber")
    add_text(s, 92, 434, 544, 34, "想绕路 `s → x → u`？可是 **`5 + (>= 0) >= 3`**，绝不可能更短！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 688, 158, 528, 322, tone="sky", radius=16)
    add_text(s, 716, 184, 472, 30, "Dijkstra 三步循环（和 Prim 孪生！）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 716, 232, 472, 224, [
        "**初始化**：`dis[s] = 0`，其余全设为 `INF`。",
        "**找最近**：在所有未锁定点里，选出当前 **`dis[u]` 最小**的点 `u`，标记 `vis[u] = true`。",
        "**松弛邻居**：用 `u` 更新它所有出边邻居：`if (dis[u] + w < dis[v]) dis[v] = dis[u] + w;`。",
        "重复直到所有点都锁定（或队列空）！",
    ], size=16.0, space_after=14)

    add_callout(s, 64, 514, 1152, 110, "看清核心前提：**所有边权必须 `≥ 0`**！因为边权非负，绕更远的路永远不会让总长度变短，\n所以每轮选出来的最小 `dis[u]` 就可以**放心盖章 `vis[u] = true` 永不反悔**！", tone="mint", size=17.5)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_dijkstra_naive(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 朴素版 Dijkstra", "O(n^{2}) 朴素版：不用堆，10 行搞定稠密图")

    add_code_box(
        s, 64, 158, 650,
        [
            "for (int i = 1; i <= n; i++) dis[i] = INF;",
            "dis[s] = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    int u = -1;",
            "    for (int j = 1; j <= n; j++)",
            "        if (!vis[j] && (u == -1 || dis[j] < dis[u]))",
            "            u = j;",
            "    if (u == -1 || dis[u] == INF) break;",
            "    vis[u] = true;",
            "    for (int v = 1; v <= n; v++)",
            "        if (dis[u] + g[u][v] < dis[v])",
            "            dis[v] = dis[u] + g[u][v];",
            "}",
        ],
        title="dijkstra_naive.cpp", hl_lines=[7, 10, 12, 13],
        size_px=14.0, line_h_px=23.6, head_h=28, pad_y=10,
    )

    add_card(s, 742, 158, 474, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 770, 184, 418, 28, "复杂度瓶颈在哪？", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 770, 224, 418, 156, [
        "外层循环跑 `n` 次。",
        "内层扫一遍找最小 `dis[u]`：**`O(n)`**。",
        "松弛边总次数：**`O(n^{2})`**（邻接矩阵）。",
        "适合 **`n ≤ 5000` 的稠密图**！",
    ], size=16.0, space_after=10)

    add_card(s, 742, 420, 474, 200, tone="amber", radius=16)
    add_text(s, 770, 444, 418, 28, "升级思路 → 堆优化版！", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 770, 484, 418, 118, "稀疏图里 `n = 10^{5}`，`O(n^{2})` 直接超时！\n把第 5–8 行的“线性扫最小 `dis[u]`”\n换成**小根堆 `priority_queue`**，\n复杂度瞬间暴降成 **`O(m log n)`**！", size=15.8, color=T.TEXT, line_spacing=1.48)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_dijkstra_neg_counterexample(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 负权反例", "一旦出现负权边，Dijkstra 立刻 WA 给你看！")

    add_card(s, 64, 158, 1152, 266, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 178, 1088, 28, "3 个点的极小反例：求从 **`1`** 到 **`2`** 的最短路", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    p1, p2, p3 = (320, 302), (960, 250), (640, 376)
    _draw_dir_edge(s, p1[0], p1[1], p2[0], p2[1], r1=24, r2=24, color=T.TONES["amber"]["strong"], width_px=3.6)
    _draw_dir_edge(s, p1[0], p1[1], p3[0], p3[1], r1=24, r2=24, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p3[0], p3[1], p2[0], p2[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.8)
    _draw_weight_label(s, 640, 256, "w = 2", tone="amber", w=74, h=26, size=15)
    _draw_weight_label(s, 466, 356, "w = 5", tone="mint", w=74, h=26, size=15)
    _draw_weight_label(s, 816, 336, "w = -4", tone="pink", w=78, h=26, size=15)
    _draw_node(s, p1[0], p1[1], "1", r=24, tone="sky", size=19)
    _draw_node(s, p2[0], p2[1], "2", r=24, tone="pink", size=19)
    _draw_node(s, p3[0], p3[1], "3", r=24, tone="mint", size=19)

    add_card(s, 64, 456, 560, 170, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 478, 504, 28, "Dijkstra 的错误执行过程", size=18.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 518, 504, 96, [
        "第 1 步：`dis[2]=2 < dis[3]=5`，**提前锁死 `vis[2]`！**",
        "第 2 步：到 `3` 后 `5+(-4)=1 < 2`，但 **`2` 已无法修正！**",
    ], size=15.0, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 456, 560, 170, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 478, 504, 28, "真实答案 vs 正确做法", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 516, 504, 96, [
        "真实最短路是 **`1 → 3 → 2 = 5 + (-4) = 1`**（Dijkstra 错输出 `2`）！",
        "只要图中存在**任何一条负权边**，请改用 **Bellman-Ford / SPFA**！",
    ], size=15.0, bullet_color=T.TONES["mint"]["strong"], space_after=8)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_dijkstra_heap_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 堆优化 Dijkstra", "用小根堆 + 惰性删除，把复杂度压到 `O(m log n)`！")

    add_code_box(
        s, 64, 156, 650,
        [
            "struct Node",
            "{",
            "    int u; ll d;",
            "    bool operator<(const Node &other) const",
            "    {",
            "        return d > other.d;     // 小根堆: 越小越优先!",
            "    }",
            "};",
            "priority_queue<Node> q;",
            "dis[s] = 0; q.push({s, 0});",
            "while (!q.empty())",
            "{",
            "    Node cur = q.top(); q.pop();",
            "    int u = cur.u;",
            "    if (vis[u]) continue;       // 惰性删除过期记录!",
            "    vis[u] = true;",
            "    for (Edge e : g[u])",
            "        if (dis[u] + e.w < dis[e.v])",
            "        {",
            "            dis[e.v] = dis[u] + e.w;",
            "            q.push({e.v, dis[e.v]});",
            "        }",
            "}",
        ],
        title="dijkstra_heap.cpp", hl_lines=[6, 15, 16, 18, 20, 21],
        size_px=14.0, line_h_px=17.4, head_h=24, pad_y=6,
    )

    add_card(s, 742, 156, 474, 216, tone="amber", radius=16)
    add_text(s, 770, 180, 418, 28, "为什么 `operator<` 里写 **`>`**？", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 770, 218, 418, 134, "C++ 的 `priority_queue` 默认是**大根堆**，\n它把认为“更大”的元素放堆顶。\n返回 `d > other.d`，等于把“距离更小”\n的节点伪装成“优先级更高” → **秒变小根堆！**", size=15.4, color=T.TEXT, line_spacing=1.48)

    add_card(s, 742, 394, 474, 226, tone="mint", radius=16)
    add_text(s, 770, 418, 418, 28, "不修改堆内旧元素，直接再 `push` 一份！", size=18.2, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 770, 458, 418, 146, [
        "STL 优先队列不支持原地 decrease-key。",
        "发现更短距离直接把新 `{v, dis[v]}` 塞进去。",
        "它一定会比旧的大值先出堆并设 `vis[v] = true`；旧值出来时被 **`if (vis[u]) continue;`** 扔掉！",
    ], size=15.2, bullet_color=T.TONES["mint"]["strong"], space_after=9)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_dijkstra_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · Dijkstra 手推", "4 点有向图（起点 1）：一步步追踪小根堆出队与松弛")

    add_card(s, 64, 152, 1152, 162, tone="white", radius=16, accent_top=T.PRIMARY)
    d1, d2, d3, d4 = (210, 232), (480, 192), (680, 272), (960, 232)
    _draw_dir_edge(s, d1[0], d1[1], d2[0], d2[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, d2[0], d2[1], d3[0], d3[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, d3[0], d3[1], d4[0], d4[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, d1[0], d1[1], d3[0], d3[1], r1=21, r2=21, color=T.TEXT_MUTED, width_px=2.0)
    _draw_dir_edge(s, d2[0], d2[1], d4[0], d4[1], r1=21, r2=21, color=T.TEXT_MUTED, width_px=2.0)
    _draw_weight_label(s, 344, 198, "2", tone="mint")
    _draw_weight_label(s, 594, 218, "1", tone="mint")
    _draw_weight_label(s, 822, 266, "2", tone="mint")
    _draw_weight_label(s, 450, 268, "5", tone="slate")
    _draw_weight_label(s, 726, 198, "6", tone="slate")
    _draw_node(s, d1[0], d1[1], "1", r=21, tone="sky")
    _draw_node(s, d2[0], d2[1], "2", r=21, tone="mint")
    _draw_node(s, d3[0], d3[1], "3", r=21, tone="mint")
    _draw_node(s, d4[0], d4[1], "4", r=21, tone="violet")
    add_text(s, 1020, 190, 170, 86, "最终答案：\n`dis[1] = 0`\n`dis[2] = 2`\n`dis[3] = 3, [4] = 5`", size=14.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_table(
        s, 64, 336, 1152, 250,
        headers=["轮次", "堆顶弹出 `{u, d}`", "跳过?", "松弛更新 / 入堆动作", "当前 `dis[1..4]`"],
        rows=[
            ["1", "`{1, 0}`", "否（锁 1）", "`2←2`, `3←5`；入堆 `{2,2}, {3,5}`", "`[0, 2, 5, INF]`"],
            ["2", "`{2, 2}`", "否（锁 2）", "`3←2+1=3`, `4←2+6=8`；入堆 `{3,3}, {4,8}`", "`[0, 2, 3, 8]`"],
            ["3", "`{3, 3}`", "否（锁 3）", "`4←3+2=5`；入堆 `{4,5}`", "`[0, 2, 3, 5]`"],
            ["4", "`{4, 5}`", "否（锁 4）", "无出边", "**`[0, 2, 3, 5]`**"],
            ["5", "`{3, 5}`", "**是！`vis[3]`**", "过期旧记录，直接 `continue`！", "`[0, 2, 3, 5]`"],
            ["6", "`{4, 8}`", "**是！`vis[4]`**", "过期旧记录，直接 `continue`！", "`[0, 2, 3, 5]`"],
        ],
        col_widths=[74, 166, 146, 466, 300],
        header_size=14.8, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "mint", "sky", "amber", "amber"],
    )

    add_callout(s, 64, 606, 1152, 48, "看第 5、6 行：旧的 `{3, 5}` 和 `{4, 8}` 虽留在堆里，但出堆瞬间就被 **`vis[]`** 拦下，毫不影响结果和复杂度！", tone="sky", size=15.8)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p4779_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P4779：【模板】单源最短路径（标准版）完整代码")

    add_code_box(
        s, 64, 140, 560, P4779_CODE[:32],
        title="p4779_dijkstra_1.cpp", hl_lines=[5, 17, 25, 26],
        size_px=13.6, line_h_px=13.4, head_h=22, pad_y=9,
    )
    add_code_box(
        s, 648, 140, 568, P4779_CODE[32:],
        title="p4779_dijkstra_2.cpp", hl_lines=[6, 14, 15, 21, 23, 24],
        size_px=13.6, line_h_px=13.4, head_h=22, pad_y=9, start_ln=33,
    )

    add_callout(s, 64, 618, 1152, 42, "`n ≤ 10^{5}, m ≤ 2 × 10^{5}, w ≤ 10^{9}`  |  总距离可能爆 `int`，务必开 **`ll` + `INF = 4e18`** + 读入加速！", tone="mint", size=15.4)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_bellman_ford(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · Bellman-Ford", "负权边救星：对所有边盲目松弛 `n - 1` 轮！")

    add_code_box(
        s, 64, 158, 636,
        [
            "for (int i = 1; i <= n; i++) dis[i] = INF;",
            "dis[s] = 0;",
            "for (int round = 1; round <= n - 1; round++)",
            "    for (int i = 1; i <= m; i++)",
            "    {",
            "        int u = e[i].u, v = e[i].v, w = e[i].w;",
            "        if (dis[u] < INF && dis[u] + w < dis[v])",
            "            dis[v] = dis[u] + w;",
            "    }",
            "// 第 n 轮还能松弛? 一定存在负权环!",
        ],
        title="bellman_ford.cpp", hl_lines=[3, 7, 8, 10],
        size_px=14.0, line_h_px=26.2, head_h=28, pad_y=12,
    )

    add_card(s, 728, 158, 488, 226, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 756, 182, 432, 28, "为什么刚好 `n - 1` 轮就够了？", size=19.2, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 756, 222, 432, 142, [
        "不含负环的图里，任何最短路都是**简单路径**（不重复经过点）。",
        "`n` 个点的简单路径最多只有 **`n - 1` 条边**！",
        "每轮至少把最短路多往前推进 1 条边！",
    ], size=15.8, space_after=10)

    add_card(s, 728, 406, 488, 222, tone="pink", radius=16)
    add_text(s, 756, 430, 432, 28, "判断负环的黄金准则", size=19.2, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 756, 470, 432, 138, "如果第 **`n` 轮**扫描时还有某条边能松弛成功，\n说明存在一条长度 **`>= n` 条边**的更短路径 ——\n根据抽屉原理必有**重复顶点** → \n图里一定存在**负权环**！", size=15.6, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.48)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_spfa_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · SPFA 算法", "SPFA：只让“刚刚变小”的点去松弛别人！")

    add_code_box(
        s, 64, 158, 636,
        [
            "queue<int> q;",
            "dis[1] = 0; q.push(1); inQ[1] = true;",
            "while (!q.empty())",
            "{",
            "    int u = q.front(); q.pop();",
            "    inQ[u] = false;             // 出队解除标记",
            "    for (Edge e : g[u])",
            "        if (dis[u] + e.w < dis[e.v])",
            "        {",
            "            dis[e.v] = dis[u] + e.w;",
            "            cnt[e.v] = cnt[u] + 1;",
            "            if (cnt[e.v] >= n) return true; // 负环!",
            "            if (!inQ[e.v])",
            "            {",
            "                q.push(e.v); inQ[e.v] = true;",
            "            }",
            "        }",
            "}",
        ],
        title="spfa_cycle.cpp", hl_lines=[6, 11, 12, 13, 15],
        size_px=14.0, line_h_px=21.2, head_h=28, pad_y=10,
    )

    add_card(s, 728, 158, 488, 224, tone="sky", radius=16)
    add_text(s, 756, 182, 432, 28, "和普通 BFS 的本质区别？", size=19.2, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 756, 222, 432, 140, [
        "普通 BFS 每个点只进队 **1 次**（用 `vis[]`）。",
        "SPFA 的点**可以反复进队**！只要 `dis[v]` 又变小了，就重新去通知它的邻居。",
        "`inQ[v]` 仅防止**同一个点同时在队列里待两份**！",
    ], size=15.6, space_after=10)

    add_card(s, 728, 404, 488, 224, tone="violet", radius=16)
    add_text(s, 756, 428, 432, 28, "判负环核心：`cnt[v] = cnt[u] + 1`", size=18.2, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 756, 468, 432, 136, "`cnt[v]` 记录的是“当前这条最短路径经过了几条边”！\n（**推荐写法**，比统计入队次数更不易被卡）\n一旦 **`cnt[v] >= n`**，说明路径至少有 `n` 条边，\n立刻断定存在**负环**，返回 `true`！", size=15.4, color=T.TEXT, line_spacing=1.48)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_spfa_trace_warning(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 负环手推与警示", "负环怎么触发 `cnt[v] >= n`？以及 SPFA 为什么会 TLE？")

    add_card(s, 64, 158, 560, 290, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 180, 504, 28, "P3385 样例 2：3 个点，负环总权 `-1 < 0`", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    c1, c2, c3 = (190, 286), (490, 236), (430, 372)
    _draw_dir_edge(s, c1[0], c1[1], c2[0], c2[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.8)
    _draw_dir_edge(s, c2[0], c2[1], c3[0], c3[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.8)
    _draw_dir_edge(s, c3[0], c3[1], c1[0], c1[1], r1=22, r2=22, color=T.TONES["pink"]["strong"], width_px=3.6)
    _draw_weight_label(s, 338, 244, "3", tone="sky")
    _draw_weight_label(s, 482, 304, "4", tone="sky")
    _draw_weight_label(s, 294, 346, "-8", tone="pink")
    _draw_node(s, c1[0], c1[1], "1", r=22, tone="sky")
    _draw_node(s, c2[0], c2[1], "2", r=22, tone="mint")
    _draw_node(s, c3[0], c3[1], "3", r=22, tone="pink")
    add_text(s, 92, 410, 504, 28, "绕一圈 `1 → 2 → 3 → 1`：`dis` 每次 **`-1`**，永无止境！", size=14.8, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 158, 560, 290, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 180, 504, 28, "追踪 `dis[1]` 与边数 `cnt[1]`", size=18, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 684, 224, 504, 202,
        headers=["绕环圈数", "`dis[1]`", "`cnt[1]`", "触发 `>= 3`?"],
        rows=[
            ["初始出发", "`0`", "`0`", "否"],
            ["绕完 1 圈", "`-1`", "**`3`**", "**是！输出 YES**"],
            ["（若 0 权环）", "`0`（不严格 `<`）", "不更新", "**否！输出 NO**"],
        ],
        col_widths=[128, 128, 98, 150],
        header_size=14.4, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "pink", "mint"],
    )

    add_callout(s, 64, 488, 1152, 128, "警示：**为什么竞赛圈常说“关于 SPFA，它死了”？**\n在随机图里 SPFA 接近 `O(km)` 飞快，但出题人构造**网格图 / 菊花图**就能把它卡回最坏 **`O(nm)`**！\n所以记住铁律：**无负权用 Dijkstra；要判负环才请出 SPFA！**", tone="amber", size=17)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_p3385_traps(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 题意", "洛谷 P3385：【模板】负环 — 题面藏着两个必踩大坑！")

    add_card(s, 64, 162, 560, 268, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 188, 504, "1", "边方向随 `w` 正负而变！", tone="pink", r=17, num_size=15, title_size=20)
    add_bullets(s, 92, 240, 504, 168, [
        "若 **`w >= 0`**：这是一条**双向边**（`u → v` 和 `v → u` 都要加）！",
        "若 **`w < 0`**：这是一条**单向边**（只加 `u → v`）！",
        "漏写 `if (w >= 0)` 直接全图 WA 爆零！",
    ], size=16.0, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 162, 560, 268, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 684, 188, 504, "2", "只判“从顶点 `1` 可达”的负环！", tone="amber", r=17, num_size=15, title_size=20)
    add_bullets(s, 684, 240, 504, 168, [
        "如果图里某个与 `1` **不连通**的角落有个负环，答案应是 **`NO`**！",
        "所以本题**只把起点 `1` 入队**（`dis[1] = 0`）！",
        "若题目问“整张图任意位置有没有负环”，才把 **`1..n` 全部入队**！",
    ], size=16.0, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(s, 64, 470, 1152, 148, "坑点 3：**多组测试数据 `T ≤ 10`**！\n每组开始前必须把 **`g[i].clear()`**，在 `spfa()` 里把 **`dis[i] = INF`、`cnt[i] = 0`、`inQ[i] = false`** 全部重置！\n另外注意 **0 权环不是负环**：松弛条件必须是严格 **`<`**（`dis[u] + w < dis[v]`）！", tone="sky", size=17)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p3385_code_spfa(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码 (1/2)", "洛谷 P3385：【模板】负环 — 全局定义与 `spfa()` 函数")

    add_code_box(
        s, 64, 148, 560, P3385_CODE[:26],
        title="p3385_spfa_1a.cpp", hl_lines=[5, 19, 20, 21, 24, 25, 26],
        size_px=13.8, line_h_px=15.6, head_h=24, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P3385_CODE[26:50],
        title="p3385_spfa_1b.cpp", hl_lines=[5, 10, 13, 14, 15, 19],
        size_px=13.8, line_h_px=16.8, head_h=24, pad_y=8, start_ln=27,
    )

    add_callout(s, 64, 608, 1152, 46, "第 24–26 行**只入队起点 `1`**（仅判从 1 可达负环） |  第 36 行严格 **`<`**  |  第 40 行 **`cnt[v] >= n`** 判负环！", tone="mint", size=15.6)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_p3385_code_main(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码 (2/2)", "洛谷 P3385：【模板】负环 — `main()` 多测清空与建边")

    add_code_box(
        s, 64, 150, 640, P3385_CODE[50:],
        title="p3385_main.cpp", hl_lines=[11, 12, 18, 19, 20, 22, 23, 25],
        size_px=13.8, line_h_px=15.6, head_h=24, pad_y=8, start_ln=51,
    )

    add_card(s, 734, 150, 482, 214, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 762, 174, 426, 28, "第 68–70 行：正双向，负单向！", size=18.8, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 762, 214, 426, 136, [
        "`g[u].push_back({v, w});` 无论正负都加。",
        "`if (w >= 0)` 才补反向边 `v → u`！",
        "写漏这句 `if` 直接把题读反 WA 爆零。",
    ], size=15.4, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 734, 386, 482, 214, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 762, 410, 426, 28, "多组测试清空检查表（`T ≤ 10`）", size=18.8, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 762, 450, 426, 136, [
        "`g[1..n]`：在 `main()` 里 `clear()`！",
        "`dis[], cnt[], inQ[]`：在 `spfa()` 开头重置！",
        "样例 1：`NO`（0 权环） · 样例 2：`YES`（-1 负环）",
    ], size=15.4, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_footer(s, 18, TOTAL, LABEL)


def slide_19_compare_all(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 全景对比", "四大最短路算法一表通览：特点、复杂度与死穴")

    add_table(
        s, 64, 158, 1152, 348,
        headers=["算法", "单源 / 全源", "支持负权?", "判负环?", "时间复杂度", "最大死穴 / 注意点"],
        rows=[
            ["**Floyd**", "全源", "是（无负环）", "可 (`dis[i][i]<0`)", "`O(n^{3})`", "只适合 `n ≤ 400`；`k` 必须在最外层"],
            ["**朴素 Dijkstra**", "单源", "**否！**", "否", "`O(n^{2})`", "负权边必错；适合稠密图"],
            ["**堆优化 Dijkstra**", "单源", "**否！**", "否", "`O(m log n)`", "负权边必错；别忘 `vis[u]` 跳过"],
            ["**Bellman-Ford**", "单源", "是", "是（第 `n` 轮）", "`O(nm)`", "常数较大，多用于有边数限制最短路"],
            ["**SPFA**", "单源", "是", "**是（首选）**", "最坏 `O(nm)`", "正权网格图易被卡 TLE！"],
        ],
        col_widths=[178, 124, 126, 166, 164, 394],
        header_size=15.0, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", None, "pink"],
    )

    add_callout(s, 64, 536, 1152, 88, "补充彩蛋：**有边数限制（最多走 `k` 条边）的最短路** —— 别用 SPFA 也别用 Dijkstra，\n直接用 **Bellman-Ford** 跑 **`k` 轮**（记得用 `backup[]` 数组备份上一轮 `dis` 防止串联更新）！", tone="violet", size=16.5)
    add_footer(s, 19, TOTAL, LABEL)


def slide_20_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "最短路考场最容易痛失 AK 的 6 个低级 Bug")

    pitfalls = [
        ("1", "正权图强行写 SPFA", "出题人专门造网格图卡你 `O(nm)` TLE。记住：非负权图**必用 Dijkstra**！", "pink"),
        ("2", "Dijkstra 写反大根堆", "`operator<` 忘写成 `d > other.d`，或者忘写 `if (vis[u]) continue;` 重复松弛！", "amber"),
        ("3", "爆 `int` / `INF` 太小", "P4779 路径和可达 `10^{14}`！请养成 **`ll dis[]` + `INF = 4e18`** 习惯。", "pink"),
        ("4", "Floyd 把 `k` 写在内层", "一旦写成 `i, j, k`，超过 2 跳的最短路就会因为未就绪值而直接漏解 WA！", "amber"),
        ("5", "P3385 多测忘清空", "只清 `dis` 忘了 **`g[i].clear()`**，上一组旧边残留直接污染下一组数据！", "violet"),
        ("6", "重边直接 `=` 覆盖", "邻接矩阵建图读边必须写 **`min(g[u][v], w)`**；用邻接表则无需担心重边。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.4, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 20, TOTAL, LABEL)


def slide_21_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 总结与练习", "一页回顾第 22 讲三大模板 & 必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲三大核心模板速记", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**Floyd**：`k → i → j` 三重循环 + `INF` 保护，全源 `O(n^{3})`。",
        "**Dijkstra 堆优化**：非负权首选，小根堆 + `vis[u]` 惰性删除，`O(m log n)`。",
        "**SPFA 判负环**：`inQ[]` 队列 + `cnt[v] = cnt[u] + 1 >= n` 判负环。",
        "**统一灵魂**：**松弛 `dis[v] = min(dis[v], dis[u] + w)`**，按边权正负和数据范围精准选型！",
    ], size=16.4, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 22 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 266,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["B3647", "Floyd 模板", "`k` 在最外层 + 重边"],
            ["P4779", "单源最短路（标准版）", "堆优化 Dijkstra + `ll`"],
            ["P3385", "负环模板", "SPFA + 正双向负单向"],
            ["P1144", "最短路计数", "松弛时顺便维护方案数"],
            ["P1462", "通往奥格瑞玛的道路", "二分答案 + Dijkstra"],
            ["P1993", "小 K 的农场", "差分约束转 SPFA 判负环"],
        ],
        col_widths=[96, 204, 204],
        header_size=15, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 514, 504, 38, "图论核心模块完成！下一阶段开启动态规划与进阶算法", size=14.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "能独立默写 B3647、P4779、P3385 三个模板，图论最短路题型就已经通关 80%！", tone="mint", size=17)
    add_footer(s, 21, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_relax_and_table,
        slide_04_floyd_concept,
        slide_05_floyd_trace,
        slide_06_b3647_code,
        slide_07_dijkstra_intuition,
        slide_08_dijkstra_naive,
        slide_09_dijkstra_neg_counterexample,
        slide_10_dijkstra_heap_concept,
        slide_11_dijkstra_trace,
        slide_12_p4779_code,
        slide_13_bellman_ford,
        slide_14_spfa_concept,
        slide_15_spfa_trace_warning,
        slide_16_p3385_traps,
        slide_17_p3385_code_spfa,
        slide_18_p3385_code_main,
        slide_19_compare_all,
        slide_20_pitfalls,
        slide_21_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
