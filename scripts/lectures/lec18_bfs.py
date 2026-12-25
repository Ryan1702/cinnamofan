"""生成第 18 讲 PPTX：BFS 广度优先搜索（CinnamoFan 天空浅蓝白主题，19 页）."""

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

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 18 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "18-BFS广度优先搜索.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
MAZE_BFS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "using namespace std;",
    "struct Node",
    "{",
    "    int x, y;",
    "};",
    "int n, m;",
    "char g[Maxn + 5][Maxn + 5];",
    "int dis[Maxn + 5][Maxn + 5];",
    "int dx[4] = {-1, 1, 0, 0};",
    "int dy[4] = {0, 0, -1, 1};",
    "int bfs(int sx, int sy, int tx, int ty)",
    "{",
    "    memset(dis, -1, sizeof(dis));",
    "    queue<Node> q;",
    "    dis[sx][sy] = 0;",
    "    q.push({sx, sy});",
    "    while (!q.empty())",
    "    {",
    "        Node u = q.front();",
    "        q.pop();",
    "        for (int d = 0; d < 4; d++)",
    "        {",
    "            int nx = u.x + dx[d];",
    "            int ny = u.y + dy[d];",
    "            if (nx < 1 || nx > n || ny < 1 || ny > m)",
    "                continue;",
    "            if (g[nx][ny] == '#' || dis[nx][ny] != -1)",
    "                continue;",
    "            dis[nx][ny] = dis[u.x][u.y] + 1;",
    "            q.push({nx, ny});",
    "        }",
    "    }",
    "    return dis[tx][ty];",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    int sx = 1, sy = 1, tx = n, ty = m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "        {",
    "            cin >> g[i][j];",
    "            if (g[i][j] == 'S') { sx = i; sy = j; }",
    "            if (g[i][j] == 'T') { tx = i; ty = j; }",
    "        }",
    "    cout << bfs(sx, sy, tx, ty) << '\\n';",
    "    return 0;",
    "}",
]

P1443_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 405",
    "using namespace std;",
    "struct Node",
    "{",
    "    int x, y;",
    "};",
    "int n, m, sx, sy;",
    "int dis[Maxn + 5][Maxn + 5];",
    "int dx[8] = {-2, -2, -1, -1, 1, 1, 2, 2};",
    "int dy[8] = {-1, 1, -2, 2, -2, 2, -1, 1};",
    "void bfs()",
    "{",
    "    memset(dis, -1, sizeof(dis));",
    "    queue<Node> q;",
    "    dis[sx][sy] = 0;",
    "    q.push({sx, sy});",
    "    while (!q.empty())",
    "    {",
    "        Node u = q.front();",
    "        q.pop();",
    "        for (int d = 0; d < 8; d++)",
    "        {",
    "            int nx = u.x + dx[d];",
    "            int ny = u.y + dy[d];",
    "            if (nx < 1 || nx > n || ny < 1 || ny > m)",
    "                continue;",
    "            if (dis[nx][ny] != -1)",
    "                continue;",
    "            dis[nx][ny] = dis[u.x][u.y] + 1;",
    "            q.push({nx, ny});",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m >> sx >> sy;",
    "    bfs();",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        for (int j = 1; j <= m; j++)",
    "            cout << left << setw(5) << dis[i][j];",
    "        cout << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

MULTI_BFS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 505",
    "using namespace std;",
    "struct Node",
    "{",
    "    int x, y;",
    "};",
    "int n, m;",
    "char g[Maxn + 5][Maxn + 5];",
    "int dis[Maxn + 5][Maxn + 5];",
    "int dx[4] = {-1, 1, 0, 0};",
    "int dy[4] = {0, 0, -1, 1};",
    "void multiBfs()",
    "{",
    "    memset(dis, -1, sizeof(dis));",
    "    queue<Node> q;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            if (g[i][j] == '1')",
    "            {",
    "                dis[i][j] = 0;",
    "                q.push({i, j});",
    "            }",
    "    while (!q.empty())",
    "    {",
    "        Node u = q.front();",
    "        q.pop();",
    "        for (int d = 0; d < 4; d++)",
    "        {",
    "            int nx = u.x + dx[d];",
    "            int ny = u.y + dy[d];",
    "            if (nx < 1 || nx > n || ny < 1 || ny > m)",
    "                continue;",
    "            if (dis[nx][ny] != -1)",
    "                continue;",
    "            dis[nx][ny] = dis[u.x][u.y] + 1;",
    "            q.push({nx, ny});",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> g[i][j];",
    "    multiBfs();",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        for (int j = 1; j <= m; j++)",
    "            cout << dis[i][j] << (j == m ? '\\n' : ' ');",
    "    }",
    "    return 0;",
    "}",
]

ZERO_ONE_BFS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 505",
    "using namespace std;",
    "const int INF = 1e9;",
    "struct Node",
    "{",
    "    int x, y;",
    "};",
    "int n, m;",
    "char g[Maxn + 5][Maxn + 5];",
    "int dis[Maxn + 5][Maxn + 5];",
    "int dx[4] = {-1, 1, 0, 0};",
    "int dy[4] = {0, 0, -1, 1};",
    "int bfs01()",
    "{",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            dis[i][j] = INF;",
    "    deque<Node> dq;",
    "    dis[1][1] = 0;",
    "    dq.push_front({1, 1});",
    "    while (!dq.empty())",
    "    {",
    "        Node u = dq.front();",
    "        dq.pop_front();",
    "        for (int d = 0; d < 4; d++)",
    "        {",
    "            int nx = u.x + dx[d];",
    "            int ny = u.y + dy[d];",
    "            if (nx < 1 || nx > n || ny < 1 || ny > m)",
    "                continue;",
    "            int w = g[nx][ny] - '0';",
    "            if (dis[u.x][u.y] + w < dis[nx][ny])",
    "            {",
    "                dis[nx][ny] = dis[u.x][u.y] + w;",
    "                if (w == 0)",
    "                    dq.push_front({nx, ny});",
    "                else",
    "                    dq.push_back({nx, ny});",
    "            }",
    "        }",
    "    }",
    "    return dis[n][m];",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> g[i][j];",
    "    cout << bfs01() << '\\n';",
    "    return 0;",
    "}",
]


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 18 讲", tone="sky", size=15)

    add_text(s, 72, 206, 650, 136, "BFS 广度\n优先搜索", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Breadth-First Search & Shortest Path", size=19.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 610, 64, "像水波一样按层扩散：\n首次到达终点，就是边权为 1 的**全局最短路**！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 154, 38, "队列 + dis[]", tone="sky", size=15)
    add_chip(s, 240, 536, 154, 38, "多源 BFS", tone="mint", size=15)
    add_chip(s, 408, 536, 154, 38, "0-1 双端 BFS", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：层层扩散的距离网格
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    preview_g = [
        ["2", "1", "2", "3"],
        ["1", "0", "1", "2"],
        ["2", "1", "2", "3"],
        ["3", "2", "3", "4"],
    ]
    phl = {
        (1, 1): "pink",
        (0, 1): "sky", (2, 1): "sky", (1, 0): "sky", (1, 2): "sky",
        (0, 0): "mint", (0, 2): "mint", (1, 3): "mint", (2, 0): "mint", (2, 2): "mint", (3, 1): "mint",
        (0, 3): "violet", (2, 3): "violet", (3, 0): "violet", (3, 2): "violet",
        (3, 3): "amber",
    }
    add_grid(s, 862, 212, preview_g, cell_size=52, gap=6, highlights=phl, font_size=18)

    add_text(s, 774, 452, 406, 24, "红=起点(0) → 蓝(1) → 绿(2) → 紫(3) → 黄(4)", size=14, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 484, 390, 36, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=10)
    add_text(s, 796, 484, 362, 36, "铁律：入队即标记 dis，绝不重复入队！", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_chip(s, 790, 532, 374, 36, "配套：洛谷 P1443 马的遍历 · 迷宫 · 0-1 BFS", tone="amber", size=13.8)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "按层扩散 = 最短路", "理解队列 FIFO 如何让波纹一圈圈扩散，\n为什么边权为 1 时首次到达一定最短。", "sky", 64, 158),
        ("02", "标准 BFS 模板", "掌握 `queue` + `dis[]` + **入队即标记**，\n搞定迷宫最短路 & P1443 马的遍历。", "violet", 656, 158),
        ("03", "多源 BFS 超级源点", "多个起点同时入队只需跑一次 BFS，\n把 `O(S × nm)` 降成丝滑的 `O(nm)`！", "mint", 64, 348),
        ("04", "0-1 双端队列 BFS", "边权只有 `0` 和 `1` 怎么办？\n`push_front` 与 `push_back` 依然 `O(V + E)`！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "遇到“**最少步数 / 最短时间 / 最少操作**”且每步代价相等，第一反应就是：**BFS！**", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_wave_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 核心直觉", "DFS 像走迷宫钻到底，BFS 像**水波一圈圈扩散**")

    add_card(s, 64, 158, 560, 396, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 184, 500, 30, "DFS：一头扎到底（不保证最短！）", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 232, 500, 290, [
        "看到一条路就一直往前冲，可能绕了一大圈才碰到终点。",
        "为了找最短路，必须把**所有可能路径**全搜一遍（指数爆炸！）。",
        "适合：求方案数、枚举排列组合、连通块染色。",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=16)

    add_card(s, 656, 158, 560, 396, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 184, 500, 30, "BFS：按层推进（首次到达 = 最短！）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 232, 500, 290, [
        "先看所有离起点 **1 步**的格子，再看 **2 步**，再看 **3 步**……",
        "每步像往池塘丢颗石子，波纹匀速向外荡开。",
        "因此终点**第一次**被波纹碰到时，步数一定最少！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=16)

    add_callout(s, 64, 580, 1152, 68, "数据结构联动：实现“先进来的先扩散”刚好需要第 11 讲的 **队列 `queue`（FIFO 先进先出）**！", tone="sky", size=17.5)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_queue_monotonic(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 正确性证明", "队列的“单调性”：为什么首次到达一定最短？")

    add_card(s, 64, 158, 1152, 236, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 180, 1088, 28, "任何时刻，队列里元素的 `dis` 值都满足**“两段性 & 单调不减”**", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 246, ["d=1", "d=1", "d=1", "d=2", "d=2", "d=2", "d=2"],
        cell_w=108, cell_h=52, gap=10,
        indices=["队头 pop", "", "", "", "", "", "队尾 push"],
        tones=["sky", "sky", "sky", "mint", "mint", "mint", "mint"], size=19,
        center_in=(64, 1152),
    )
    add_text(s, 96, 322, 1088, 56, "从队头弹出一个距离为 `d` 的点，它扩出的新邻居距离一定是 **`d + 1`**，排到队尾！\n所以队列里永远只有相邻两层 **`[ d, d, ..., d+1, d+1 ]`**，小的层全部处理完才轮到大的层！", size=16, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 64, 422, 560, 198, tone="mint", radius=16)
    add_text(s, 92, 446, 504, 28, "成立前提（缺一不可）", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 92, 486, 504, 116, [
        "每走一步的**代价完全相同**（通常都是 `1`）。",
        "因此总时间严格 **`O(V + E)`**，网格图就是 **`O(nm)`**。",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 422, 560, 198, tone="pink", radius=16)
    add_text(s, 684, 446, 504, 28, "反例：边权不等时普通 BFS 会错！", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 486, 504, 116, [
        "`S → T` 直走边权 **10**；`S → A → T` 总权 **1 + 1 = 2**。",
        "普通 BFS 会先摸到直达边 `T`（少步数但高代价）→ **WA**！",
    ], size=16, bullet_color=T.TONES["pink"]["strong"], space_after=10)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_bfs_template(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 万能模板", "标准 BFS 代码骨架与核心铁律：**入队即标记！**")

    add_code_box(
        s, 64, 154, 650,
        [
            "memset(dis, -1, sizeof(dis));",
            "queue<Node> q;",
            "dis[sx][sy] = 0;               // 1. 起点距离=0",
            "q.push({sx, sy});              //    立刻入队",
            "while (!q.empty())",
            "{",
            "    Node u = q.front(); q.pop();",
            "    for (int d = 0; d < 4; d++)",
            "    {",
            "        int nx = u.x + dx[d], ny = u.y + dy[d];",
            "        if (nx < 1 || nx > n || ny < 1 || ny > m)",
            "            continue;",
            "        if (dis[nx][ny] != -1) continue;",
            "        dis[nx][ny] = dis[u.x][u.y] + 1; // 2. 入队前改",
            "        q.push({nx, ny});",
            "    }",
            "}",
        ],
        title="bfs_template.cpp", hl_lines=[3, 4, 13, 14, 15],
        size_px=14.0, line_h_px=22.4, head_h=28, pad_y=10,
    )

    add_card(s, 744, 154, 472, 224, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 772, 180, 416, 28, "惨痛对比：出队再标记会怎样？", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 772, 222, 416, 134, "如果一个格子的左邻居和上邻居\n**同时**在队里，它们都会以为该格子\n没被访问过，于是把它**重复塞进队两次**！\n在网格上会引发**指数级重复入队 → MLE / TLE**！", size=15.5, color=T.TEXT, line_spacing=1.5)

    add_card(s, 744, 402, 472, 224, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 772, 428, 416, 28, "`dis[]` 一举两得！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 772, 468, 416, 138, [
        "初始全填 **`-1`** 表示“从未访问过”。",
        "一旦访问，立刻赋值 **`dis = 父 + 1`**。",
        "直接省掉单独的 `vis[][]` 数组，代码更短！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_maze_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 手推", "网格迷宫最短路：`5 × 5` 迷宫逐层扩散示意")

    add_card(s, 64, 156, 560, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 178, 508, 26, "原始迷宫（`S`=起点，`T`=终点，`#`=墙）", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    raw_maze = [
        ["S", ".", ".", "#", "."],
        ["#", "#", ".", "#", "."],
        [".", ".", ".", ".", "."],
        [".", "#", "#", "#", "."],
        [".", ".", ".", ".", "T"],
    ]
    rhl = {
        (0, 0): "pink", (4, 4): "mint",
        (0, 3): "slate", (1, 0): "slate", (1, 1): "slate", (1, 3): "slate",
        (3, 1): "slate", (3, 2): "slate", (3, 3): "slate",
    }
    add_grid(s, 176, 224, raw_maze, cell_size=54, gap=6, highlights=rhl, row_labels=["1", "2", "3", "4", "5"], col_labels=["1", "2", "3", "4", "5"], font_size=19)

    add_card(s, 656, 156, 560, 396, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 682, 178, 508, 26, "BFS 填完的 `dis[][]`（终点最短 = **8** 步）", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    dis_maze = [
        ["0", "1", "2", "#", "8"],
        ["#", "#", "3", "#", "7"],
        ["6", "5", "4", "5", "6"],
        ["7", "#", "#", "#", "7"],
        ["8", "9", "10", "9", "8"],
    ]
    dhl = {
        (0, 0): "pink", (0, 1): "sky", (0, 2): "sky",
        (1, 2): "sky", (2, 2): "sky", (2, 3): "sky", (2, 4): "sky",
        (3, 4): "sky", (4, 4): "mint",
        (0, 3): "slate", (1, 0): "slate", (1, 1): "slate", (1, 3): "slate",
        (3, 1): "slate", (3, 2): "slate", (3, 3): "slate",
    }
    add_grid(s, 768, 224, dis_maze, cell_size=54, gap=6, highlights=dhl, row_labels=["1", "2", "3", "4", "5"], col_labels=["1", "2", "3", "4", "5"], font_size=18)

    add_callout(s, 64, 580, 1152, 68, "看蓝色格子：`S(1,1) → (1,2) → (1,3) → (2,3) → (3,3) → (3,4) → (3,5) → (4,5) → T(5,5)`，正好 **8** 步！", tone="mint", size=17)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_maze_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "网格迷宫最短路 完整 C++17 代码")

    add_code_box(
        s, 64, 144, 560, MAZE_BFS_CODE[:25],
        title="maze_bfs_part1.cpp", hl_lines=[15, 17, 18, 25],
        size_px=13.5, line_h_px=15.6, head_h=24, pad_y=10,
    )
    add_code_box(
        s, 648, 144, 568, MAZE_BFS_CODE[25:],
        title="maze_bfs_part2.cpp", hl_lines=[1, 2, 4, 6, 7, 10],
        size_px=13.5, line_h_px=15.6, head_h=24, pad_y=10, start_ln=26,
    )

    add_callout(s, 64, 594, 1152, 56, "小技巧：若题目还要**输出最短路径**，只需多记一个 `pre[nx][ny] = {u.x, u.y}`，结束后从终点倒推即可！", tone="sky", size=16.5)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p1443_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 分析", "洛谷 P1443：马的遍历（中国象棋“马走日”）")

    add_card(s, 64, 156, 560, 396, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 30, "题目描述（`1 ≤ n, m ≤ 400`）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 290, [
        "给定 `n × m` 棋盘和马的初始坐标 `(sx, sy)`。",
        "求马最少跳几步能到达**每一个格子**；到不了输出 `-1`。",
        "**格式细节**：每个数**左对齐、占 5 格宽**：\n`cout << left << setw(5) << dis[i][j];`",
        "规模：`400 × 400 = 1.6 × 10^{5}` 格，BFS 只需 `O(nm)`！",
    ], size=16.2, space_after=14)

    add_card(s, 656, 156, 560, 396, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 26, "马从中心 `(0, 0)` 出发的 8 个“日”字落点", size=16.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    knight_g = [
        [".", "1", ".", "2", "."],
        ["3", ".", ".", ".", "4"],
        [".", ".", "马", ".", "."],
        ["5", ".", ".", ".", "6"],
        [".", "7", ".", "8", "."],
    ]
    khl = {
        (2, 2): "pink",
        (0, 1): "mint", (0, 3): "mint", (1, 0): "mint", (1, 4): "mint",
        (3, 0): "mint", (3, 4): "mint", (4, 1): "mint", (4, 3): "mint",
    }
    add_grid(s, 811, 216, knight_g, cell_size=46, gap=5, highlights=khl, font_size=16)
    add_text(s, 684, 490, 504, 48, "`dx = {-2,-2,-1,-1,1,1,2,2}`\n`dy = {-1,1,-2,2,-2,2,-1,1}`", size=14.2, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35, latin_family=T.F_CODE)

    add_callout(s, 64, 580, 1152, 68, "提示：别被“棋盘”吓到，P1443 就是把迷宫模板的 **4 个方向换成 8 个日字偏移**，再一次性把整张 `dis[][]` 印出来！", tone="mint", size=16.8)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_p1443_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1443：马的遍历 完整 C++17 代码")

    add_code_box(
        s, 64, 146, 560, P1443_CODE[:24],
        title="p1443_part1.cpp", hl_lines=[10, 11, 14, 16, 17],
        size_px=13.5, line_h_px=16.2, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 648, 146, 568, P1443_CODE[24:],
        title="p1443_part2.cpp", hl_lines=[6, 7, 18],
        size_px=13.5, line_h_px=17.4, head_h=24, pad_y=6, start_ln=25,
    )

    add_callout(s, 64, 594, 1152, 56, "样例 `3 3 1 1` 输出：`0 3 2` / `3 -1 1` / `2 1 4`（注意每个数字**左对齐宽 5 格** `left << setw(5)`）！", tone="amber", size=16.5)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_state_graph(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 视野拓展", "BFS 不止能走网格！任何“最少操作步数”都能建状态图")

    add_card(s, 64, 158, 540, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 484, 30, "经典题：一维跳转（如抓住那头牛 P1588）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 484, 146, [
        "从 `x` 出发，每 1 步可走到 **`x-1`**、**`x+1`**、**`2x`**。",
        "求从 `n` 到 `k` 的最少步数！",
    ], size=16, space_after=10)
    add_table(
        s, 92, 366, 484, 162,
        headers=["`dis`", "当前层新到达的位置（从 `5` 到 `17`）"],
        rows=[
            ["0", "`5`"],
            ["1", "`4, 6, 10`"],
            ["2", "`3, 7, 8, 9, 11, 12, 20`"],
            ["3~4", "`... → 10→9→18→17`（**4 步**）"],
        ],
        col_widths=[74, 410],
        header_size=14.8, cell_size=14.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "sky", "mint", "amber"],
    )

    add_code_box(
        s, 632, 158, 584,
        [
            "int nexts[3] = {u - 1, u + 1, u * 2};",
            "for (int i = 0; i < 3; i++)",
            "{",
            "    int v = nexts[i];",
            "    if (v < 0 || v > Maxn) continue;",
            "    if (dis[v] != -1) continue;",
            "    dis[v] = dis[u] + 1;",
            "    q.push(v);",
            "}",
        ],
        title="state_bfs_1d.cpp", hl_lines=[1, 5, 6, 7],
        size_px=14.2, line_h_px=26.5, head_h=28, pad_y=12,
    )

    add_callout(s, 64, 580, 1152, 68, "建模三问：① 状态是什么？ ② 一次合法操作能变到哪些新状态？ ③ **判重数组 `dis[]` 上界开多大？**", tone="sky", size=17.2)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_multi_bfs_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 多源 BFS", "多个起点同时出发？**把它们一起塞进初始队列！**")

    add_card(s, 64, 158, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 184, 500, 30, "朴素想法：每个源点各跑一次 BFS", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 232, 500, 160, [
        "如果有 `S` 个火源 / 感染源，就跑 `S` 遍 BFS。",
        "最坏情况下 `S ≈ nm`，复杂度直接飙升到 **`O(n^{2} m^{2})`**！",
        "`n = m = 500` 直接超时爆掉！",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 158, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 184, 500, 30, "正解：超级源点（同时入队）！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 232, 500, 160, [
        "在 `while` 开始前，把**所有源点**都设为 `dis = 0` 并 `push` 进队列！",
        "就像多处火点**同时**开始向外烧，每个格子自然先被**最近**的火点烧到！",
        "只需跑 **1 遍** BFS，总时间稳稳 **`O(nm)`**！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 458, 1152, 162, "等价理解：想象空中有一个看不见的**“超级源点”**，它向每个真实起点连一条长度为 `0` 的边。\n把所有真实起点提前 `dis = 0` 入队，就完全等价于从这个超级源点跑一次普通单源 BFS！\n典型题目：**腐烂的橘子、洛谷 P1332 血色先锋队、矩阵到最近 `1` 的距离**。", tone="sky", size=17.2)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_multi_bfs_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 多源手推", "两个源点同时扩散：`4 × 5` 网格距离一次算清")

    add_card(s, 64, 158, 550, 392, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 90, 180, 498, 28, "初始状态（`t = 0`，2 个 `'1'` 同时入队）", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    g0 = [
        ["1", "0", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
        ["0", "0", "0", "0", "1"],
    ]
    hl0 = {(0, 0): "pink", (3, 4): "pink"}
    add_grid(s, 174, 232, g0, cell_size=60, gap=8, highlights=hl0, font_size=20)
    add_text(s, 90, 502, 498, 30, "红格 `'1'` 初始入队：`[(1,1), (4,5)]`，`dis` 全设 `0`", size=14.2, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_arrow(s, 622, 354, 658, 354, color=T.PRIMARY, width_px=3.0)

    add_card(s, 666, 158, 550, 392, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 692, 180, 498, 28, "扩散结束：每格记录到最近源点的距离", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    g1 = [
        ["0", "1", "2", "3", "3"],
        ["1", "2", "3", "3", "2"],
        ["2", "3", "3", "2", "1"],
        ["3", "3", "2", "1", "0"],
    ]
    hl1 = {
        (0, 0): "pink", (3, 4): "pink",
        (0, 1): "sky", (1, 0): "sky", (2, 4): "sky", (3, 3): "sky",
        (0, 2): "mint", (1, 1): "mint", (2, 0): "mint", (1, 4): "mint", (2, 3): "mint", (3, 2): "mint",
        (0, 3): "violet", (0, 4): "violet", (1, 2): "violet", (1, 3): "violet",
        (2, 1): "violet", (2, 2): "violet", (3, 0): "violet", (3, 1): "violet",
    }
    add_grid(s, 776, 232, g1, cell_size=60, gap=8, highlights=hl1, font_size=20)
    add_text(s, 692, 502, 498, 30, "两股波纹在中线自然汇合，**最大距离 = `3`**！", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 580, 1152, 68, "只要记住“初始化循环里把所有源点一起入队”，后面 `while` 循环和单源 BFS **一字不差**！", tone="sky", size=17)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_multi_bfs_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 多源示范代码", "多源 BFS（到最近 `'1'` 的距离）完整 C++17 代码")

    add_code_box(
        s, 64, 144, 560, MULTI_BFS_CODE[:27],
        title="multi_bfs_part1.cpp", hl_lines=[17, 19, 21, 22],
        size_px=13.5, line_h_px=14.6, head_h=24, pad_y=10,
    )
    add_code_box(
        s, 648, 144, 568, MULTI_BFS_CODE[27:],
        title="multi_bfs_part2.cpp", hl_lines=[9, 10, 20],
        size_px=13.5, line_h_px=14.6, head_h=24, pad_y=10, start_ln=28,
    )

    add_callout(s, 64, 594, 1152, 56, "如果题目问“全图所有点都被感染需要几分钟？”，只需取所有 `dis[i][j]` 的最大值 `ans = max(ans, dis[i][j])`！", tone="mint", size=16.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_01bfs_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 0-1 BFS 入门", "边权只有 `0` 和 `1`？换用**双端队列 `deque`**！")

    add_card(s, 64, 158, 1152, 240, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 180, 1088, 28, "维持队列单调性的魔法：**免费走 `0` 插队头，花钱走 `1` 排队尾！**", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 98, 248, 250, 74, "边权 w = 0", "dq.push_front(v)", tone="sky", title_size=18, sub_size=14.5)
    add_arrow(s, 354, 285, 408, 285, color=T.PRIMARY, width_px=2.8)

    add_array_strip(
        s, 418, 258, ["d", "d", "d+1", "d+1", "d+1"],
        cell_w=80, cell_h=54, gap=8,
        indices=["front", "", "", "", "back"],
        tones=["sky", "sky", "mint", "mint", "mint"], size=18,
    )

    add_arrow(s, 922, 285, 868, 285, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_flow_node(s, 930, 248, 250, 74, "边权 w = 1", "dq.push_back(v)", tone="mint", title_size=18, sub_size=14.5)

    add_text(s, 96, 344, 1088, 36, "从队头弹出距离 `d`：走 `0` 边得到距离仍为 **`d`**（插队头马上处理）；走 `1` 边距离为 **`d+1`**（排队尾稍后处理）！", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 438, 1152, 168, "为什么它这么快？\n因为我们**不需要堆（`priority_queue`）的 `O(log V)` 排序开销**！\n双端队列 `deque` 的头插和尾插都是 **`O(1)`**，所以 0-1 BFS 的复杂度依然是线性的 **`O(V + E)`**！", tone="sky", size=17.5)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_01bfs_diff(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 0-1 BFS 关键区别", "普通 BFS vs 0-1 BFS vs Dijkstra 一张表看懂")

    add_table(
        s, 64, 162, 1152, 330,
        headers=["对比项", "普通 BFS", "0-1 BFS", "Dijkstra"],
        rows=[
            ["适用边权", "全部为 `1`（等权）", "仅含 **`0` 和 `1`**", "任意非负边权"],
            ["核心容器", "`queue`", "**`deque`**", "`priority_queue`"],
            ["`dis[]` 初始化", "`-1`（未访问）", "**`INF`**（如 `10^{9}`）", "`INF`"],
            ["更新判定", "`dis[v] == -1`", "**`dis[u] + w < dis[v]`**", "`dis[u] + w < dis[v]`"],
            ["时间复杂度", "`O(V + E)`", "**`O(V + E)`**", "`O((V + E) log V)`"],
        ],
        col_widths=[210, 290, 326, 326],
        header_size=15.8, cell_size=15.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "violet", "amber", "pink", "mint"],
    )

    add_callout(s, 64, 528, 1152, 102, "头号易错点：**0-1 BFS 不能只判 `dis[v] == -1`！**\n因为一个点可能先经 `1` 边被更新成 `d+1`，后来又经 `0` 边找到更短路径 **`d`**，必须写松弛判断 `dis[u] + w < dis[v]`！", tone="pink", size=17)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_01bfs_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 0-1 BFS 代码", "网格最小代价（踏 `'0'` 花 0，踏 `'1'` 花 1）完整 C++17 代码")

    add_code_box(
        s, 64, 144, 560, ZERO_ONE_BFS_CODE[:27],
        title="bfs01_part1.cpp", hl_lines=[4, 18, 19, 21, 24],
        size_px=13.5, line_h_px=14.6, head_h=24, pad_y=10,
    )
    add_code_box(
        s, 648, 144, 568, ZERO_ONE_BFS_CODE[27:],
        title="bfs01_part2.cpp", hl_lines=[5, 6, 9, 10, 12],
        size_px=13.5, line_h_px=14.6, head_h=24, pad_y=10, start_ln=28,
    )

    add_callout(s, 64, 594, 1152, 56, "从 `(1, 1)`（费用 `0`）走到 `(n, m)`，只需把每格字符转边权 **`w = g[nx][ny] - '0'`**，`0` 头插、`1` 尾插！", tone="mint", size=16.5)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_dfs_vs_bfs(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 终极对比", "DFS vs BFS：比赛拿到搜索题，3 秒决定用哪个！")

    add_table(
        s, 64, 164, 1152, 326,
        headers=["对比维度", "DFS（第 17 讲）", "BFS（第 18 讲）"],
        rows=[
            ["底层结构", "递归调用栈（LIFO）", "队列 `queue` / `deque`（FIFO）"],
            ["搜索顺序", "一条路走到底，撞墙回溯", "按层扩散，波纹一圈圈推进"],
            ["空间复杂度", "`O(最大深度)`（通常更省）", "`O(最大层宽)`（图大注意内存）"],
            ["代码难度", "通常极短（几行递归）", "稍长（建结构体 + 队列循环）"],
            ["最适合题型", "排列组合、全部方案、连通块、剪枝", "**最少步数、无权最短路、多源扩散**"],
        ],
        col_widths=[210, 471, 471],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=[None, "sky", None, None, "mint"],
    )

    add_callout(s, 64, 526, 1152, 102, "黄金选择口诀：**求“有多少种方案 / 输出所有方案” → DFS；求“最少几步 / 最小代价” → BFS / 0-1 BFS；**\n只是求“能不能连通”，两者都能做，网格特别大时优先用 **BFS（防系统栈溢出）**！", tone="sky", size=17)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 避坑清单", "BFS 广度优先搜索最常见的 6 个低级 Bug")

    pitfalls = [
        ("1", "出队时才标记 `dis`", "同一节点被多个邻居重复塞进队列，直接导致 **MLE / TLE**！必须入队即标记。", "pink"),
        ("2", "起点忘设 `dis = 0`", "导致起点被当成未访问节点再次入队，距离全错！", "amber"),
        ("3", "P1443 忘左对齐宽 5", "要求 `cout << left << setw(5) << dis[i][j]`，不按格式打印直接 WA。", "pink"),
        ("4", "忘初始化 `dis`", "单源/多源忘了 `memset(dis, -1, sizeof(dis))`，默认全 `0` 一个点都扩不动！", "amber"),
        ("5", "0-1 BFS 用 `== -1`", "可能先被 `1` 边更新、再被 `0` 边变短，必须写 **`dis[u] + w < dis[v]`**！", "violet"),
        ("6", "多源 BFS 写外层循环", "逐个源点跑 BFS 是 `O(S · nm)`，正确做法是一开始**全部同时入队**。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 本讲总结", "一页回顾 BFS 全家桶 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "BFS 三大核心模板速查", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**单源 BFS**：`queue` + `dis=-1` + **入队即标记**（`O(nm)`）。",
        "**多源 BFS**：全部起点先 `dis=0` 入队，只跑 1 遍 BFS。",
        "**0-1 BFS**：`deque` + `INF` + 松弛判断，`0` 头插 `1` 尾插。",
        "**状态图 BFS**：只要单步代价相等，万物皆可 BFS！",
    ], size=16.8, space_after=16)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 18 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1443", "马的遍历", "8 方向 BFS + `setw(5)`"],
            ["P1135", "奇怪的电梯", "一维状态图 BFS"],
            ["P1588", "抓住那头牛", "三种跳转 BFS"],
            ["P1332", "血色先锋队", "标准多源 BFS"],
            ["P4554", "小明的游戏", "经典 0-1 双端 BFS"],
        ],
        col_widths=[96, 200, 208],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲（第 19 讲）：**二叉树与树的常见算法**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "搜索双雄 DFS + BFS 已全部解锁！下一讲我们将把搜索思维带进**树形结构**。", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_wave_intuition,
        slide_04_queue_monotonic,
        slide_05_bfs_template,
        slide_06_maze_intro,
        slide_07_maze_code,
        slide_08_p1443_intro,
        slide_09_p1443_code,
        slide_10_state_graph,
        slide_11_multi_bfs_intro,
        slide_12_multi_bfs_trace,
        slide_13_multi_bfs_code,
        slide_14_01bfs_intro,
        slide_15_01bfs_diff,
        slide_16_01bfs_code,
        slide_17_dfs_vs_bfs,
        slide_18_pitfalls,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
