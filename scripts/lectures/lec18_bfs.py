"""生成第 18 讲 PPTX：BFS 广度优先搜索（CinnamoFan 天空浅蓝白主题，40 页大字投影版）."""

import math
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

TOTAL = 40
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 18 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "18-BFS广度优先搜索.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片大字分栏展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、单语句无多余花括号、函数间不空行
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

P1135_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 205",
    "using namespace std;",
    "int n, a, b;",
    "int k[Maxn + 5];",
    "int dis[Maxn + 5];",
    "int bfs()",
    "{",
    "    memset(dis, -1, sizeof(dis));",
    "    queue<int> q;",
    "    dis[a] = 0;",
    "    q.push(a);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        if (u == b)",
    "            return dis[u];",
    "        int nxt[2] = {u + k[u], u - k[u]};",
    "        for (int i = 0; i < 2; i++)",
    "        {",
    "            int v = nxt[i];",
    "            if (v < 1 || v > n || dis[v] != -1)",
    "                continue;",
    "            dis[v] = dis[u] + 1;",
    "            q.push(v);",
    "        }",
    "    }",
    "    return -1;",
    "}",
    "int main()",
    "{",
    "    cin >> n >> a >> b;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> k[i];",
    "    cout << bfs() << '\\n';",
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
    "int dx[4] = {-1, 1, 0, 0}, dy[4] = {0, 0, -1, 1};",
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
    "        for (int j = 1; j <= m; j++)",
    "            cout << dis[i][j] << (j == m ? '\\n' : ' ');",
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


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


def _split_code_slide(
    s,
    page_no,
    kicker,
    title,
    code_lines,
    code_title,
    start_ln,
    hl_lines,
    card1,
    card2,
    code_size=17.5,
    line_h=27.0,
    code_w=710,
    callout_text=None,
    callout_tone="sky",
):
    """通用大字分栏代码页：左侧宽代码块 + 右侧上下双卡，垂直均衡无大块留白."""
    _hdr(s, kicker, title)
    box_h = add_code_box(
        s, 64, 146, code_w, code_lines,
        title=code_title, hl_lines=hl_lines,
        size_px=code_size, line_h_px=line_h,
        head_h=36, pad_y=12, start_ln=start_ln, title_size=15.5,
    )
    if callout_text and box_h <= 430:
        cy = 146 + box_h + 18
        ch = min(74, 652 - cy)
        add_callout(s, 64, cy, code_w, ch, callout_text, tone=callout_tone, size=19.5)

    rx = 64 + code_w + 24
    rw = 1280 - 64 - rx
    # 右侧双卡高度精准填满 y=146..646（与左侧视觉等高）
    c_gap = 20
    c_h = (500 - c_gap) / 2.0
    for idx, (ctitle, items, tone) in enumerate([card1, card2]):
        cy = 146 + idx * (c_h + c_gap)
        add_card(s, rx, cy, rw, c_h, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, rx + 24, cy + 20, rw - 48, 34, ctitle, size=23, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_bullets(s, rx + 24, cy + 66, rw - 48, c_h - 82, items, size=19.5, bullet_color=T.TONES[tone]["strong"], space_after=11, line_spacing=1.34)

    _ftr(s, page_no)


def _draw_equal_arrow(s, x0, y0, x1, y1, trim_start, trim_end, color, width_px=3.0):
    """沿两点单位方向向量精准缩进起止点，保证多方向箭头严格等长等粗."""
    dx = x1 - x0
    dy = y1 - y0
    dist = math.hypot(dx, dy)
    ux = dx / dist
    uy = dy / dist
    sx = x0 + ux * trim_start
    sy = y0 + uy * trim_start
    ex = x1 - ux * trim_end
    ey = y1 - uy * trim_end
    add_arrow(s, sx, sy, ex, ey, color=color, width_px=width_px)


def _draw_pitfall_card(s, x, y, w, h, num, title, tone, cause, wrong, right, check):
    """结构化 4 段式避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(s, x, y, w, h, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
    add_badge_title_row(s, x + 22, y + 18, w - 44, num, title, tone=tone, r=19, num_size=17, title_size=23)

    bands = [
        ("触发原因", cause, "amber", 90),
        ("错误写法", wrong, "pink", 108),
        ("正确写法", right, "mint", 108),
        ("自检口诀", check, "sky", 86),
    ]
    by = y + 72
    bw = w - 44
    for label, content, btone, bh in bands:
        tn = T.TONES[btone]
        add_rect(s, x + 22, by, bw, bh, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(s, x + 22, by + 8, 5, bh - 16, fill=tn["strong"], border=None, radius=2.5)
        add_chip(s, x + 36, by + (bh - 30) / 2, 98, 30, label, tone=btone, size=16.5)
        add_text(
            s, x + 148, by + 8, bw - 158, bh - 16, content,
            size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28,
        )
        by += bh + 12


# =====================================================================
# Slide 01 — 封面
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 18 讲", tone="sky", size=17)

    add_text(s, 72, 200, 640, 146, "BFS 广度\n优先搜索", size=56, color=T.TEXT, bold=True, line_spacing=1.2)
    add_text(s, 72, 368, 620, 36, "Breadth-First Search & Shortest Path", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 420, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 448, 610, 72, "像水波一样按层扩散：\n首次到达终点，就是等权图的**全局最短路**！", size=21, color=T.TEXT_SUB, line_spacing=1.45)

    add_chip(s, 72, 542, 164, 42, "队列 + dis[]", tone="sky", size=17)
    add_chip(s, 250, 542, 152, 42, "多源 BFS", tone="mint", size=17)
    add_chip(s, 416, 542, 174, 42, "0-1 双端 BFS", tone="violet", size=17)

    add_text(s, 72, 640, 620, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：层层扩散的距离网格
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 156, 424, 34, "本讲核心模型：按层扩散", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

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
    add_grid(s, 858, 206, preview_g, cell_size=54, gap=6, highlights=phl, font_size=21)

    add_text(s, 760, 456, 432, 30, "红=0  →  蓝=1  →  绿=2  →  紫=3  →  黄=4", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 774, 496, 404, 40, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=10)
    add_text(s, 788, 496, 376, 40, "铁律：入队立刻标记 dis，绝不重复！", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_chip(s, 774, 548, 404, 38, "P1443 马的遍历 · P1135 电梯 · 0-1 BFS", tone="amber", size=16)


# =====================================================================
# Slide 02 — 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "按层扩散 = 最短路", "理解队列 FIFO 与距离单调性证明，\n看懂入队即标记为何不能改。", "sky", 64, 156),
        ("02", "网格与状态图 BFS", "掌握迷宫最短路、P1443 马的遍历，\n以及 P1135 奇怪的电梯建模。", "violet", 656, 156),
        ("03", "多源 BFS 超级源点", "所有起点同时入队只需跑一遍，\n把 `O(S × nm)` 降到 `O(nm)`。", "mint", 64, 356),
        ("04", "0-1 双端队列 BFS", "边权只有 `0` 和 `1` 用 `deque`，\n头插尾插依然线性 `O(V + E)`。", "amber", 656, 356),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 28, y + 26, 504, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, x + 80, y + 80, 452, 74, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(s, 64, 566, 1152, 78, "看到“**最少步数 / 最短时间 / 最少操作**”且每步代价相同，第一反应就是 **BFS**！", tone="sky", size=21.5)
    _ftr(s, 2)


# =====================================================================
# Slide 03 — 核心直觉：DFS vs BFS
# =====================================================================
def slide_03_wave_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心直觉", "DFS 钻到底，BFS 像水波按层扩散")

    # 左卡：DFS
    add_card(s, 64, 152, 560, 408, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 176, 504, 34, "DFS：一条路走到底（不保证最短）", size=23, color=T.TONES["pink"]["text"], bold=True)
    dfs_g = [
        ["S", "1", "2", "3"],
        ["", "", "", "4"],
        ["T", "7", "6", "5"],
    ]
    dfs_hl = {(0, 0): "pink", (0, 1): "amber", (0, 2): "amber", (0, 3): "amber", (1, 3): "amber", (2, 3): "amber", (2, 2): "amber", (2, 1): "amber", (2, 0): "mint"}
    add_grid(s, 210, 224, dfs_g, cell_size=56, gap=6, highlights=dfs_hl, font_size=20)
    add_bullets(s, 92, 424, 504, 120, [
        "先绕了一大圈才碰到 `T`（走了 **8 步**）。",
        "找最短路必须搜完**所有路径**，指数爆炸！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    # 右卡：BFS
    add_card(s, 656, 152, 560, 408, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 176, 504, 34, "BFS：逐层扩开（首次到达 = 最短）", size=23, color=T.TONES["mint"]["text"], bold=True)
    bfs_g = [
        ["0", "1", "2", "3"],
        ["1", "2", "3", "4"],
        ["2", "3", "4", "5"],
    ]
    bfs_hl = {(0, 0): "pink", (0, 1): "sky", (1, 0): "sky", (2, 0): "mint", (0, 2): "sky", (1, 1): "sky"}
    add_grid(s, 802, 224, bfs_g, cell_size=56, gap=6, highlights=bfs_hl, font_size=20)
    add_bullets(s, 684, 424, 504, 120, [
        "先看 `1` 步，再看 `2` 步，`T` 只要 **2 步**！",
        "每步像丢石子，波纹匀速一圈圈荡开。",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(s, 64, 582, 1152, 68, "要实现“**先到的先扩散**”，刚好对应第 11 讲的 **队列 `queue`（FIFO 先进先出）**！", tone="sky", size=21)
    _ftr(s, 3)


# =====================================================================
# Slide 04 — FIFO 队列驱动机制
# =====================================================================
def slide_04_fifo_pipeline(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 执行机制", "队列 FIFO 如何驱动按层扩散？")

    add_card(s, 64, 154, 1152, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 178, 1092, 34, "每一轮循环，只做这 4 个标准动作", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 先画背景连接箭头，再画前景流程节点
    xs = [98, 384, 670, 956]
    for i in range(3):
        add_arrow(s, xs[i] + 228, 286, xs[i + 1] - 6, 286, color=T.PRIMARY, width_px=3.0)

    nodes = [
        ("1. 弹出队头", "u = q.front(); q.pop()", "sky"),
        ("2. 枚举邻居", "上下左右 / 8 方向", "violet"),
        ("3. 检查合法", "未越界、可走、未访问", "amber"),
        ("4. 标记入队", "dis[v]=dis[u]+1; push", "mint"),
    ]
    for (ntitle, nsub, ntone), nx in zip(nodes, xs):
        add_flow_node(s, nx, 238, 226, 96, ntitle, nsub, tone=ntone, title_size=21, sub_size=16.5)

    add_card(s, 64, 420, 560, 214, tone="sky", radius=16)
    add_text(s, 92, 444, 504, 34, "为什么队头总是最早的一层？", size=23, color=T.TONES["sky"]["text"], bold=True)
    add_bullets(s, 92, 490, 504, 130, [
        "新扩出来的点一律**排到队尾**。",
        "只有当前层**全部弹出**，下一层才到队头。",
    ], size=20.5, bullet_color=T.TONES["sky"]["strong"], space_after=12)

    add_card(s, 656, 420, 560, 214, tone="mint", radius=16)
    add_text(s, 684, 444, 504, 34, "循环何时结束？", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 490, 504, 130, [
        "条件：`while (!q.empty())`。",
        "所有可达格子各入队 **1 次**，总时间 `O(V + E)`。",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)
    _ftr(s, 4)


# =====================================================================
# Slide 05 — 正确性证明：队列单调性
# =====================================================================
def slide_05_queue_monotonic(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 正确性证明", "队列两段性：为什么首次到达一定最短？")

    add_card(s, 64, 152, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 174, 1092, 32, "任意时刻，队列里的距离值永远满足**“两段性 & 单调不减”**", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 250, ["d=1", "d=1", "d=1", "d=2", "d=2", "d=2", "d=2"],
        cell_w=118, cell_h=56, gap=12,
        indices=["队头 pop", "", "", "", "", "", "队尾 push"],
        tones=["sky", "sky", "sky", "mint", "mint", "mint", "mint"],
        size=21, index_size=16.5, center_in=(64, 1152),
    )
    add_text(s, 94, 324, 1092, 42, "队内所有元素最多跨相邻两层：**`[ d, d, ..., d, d+1, d+1, ... ]`**", size=20, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    steps = [
        ("1", "初始成立", "只有起点 `dis = 0` 入队，队列 `[0]` 满足两段性。", "sky", 64),
        ("2", "弹出保持", "弹出队头 `d`，其邻居必为 `d + 1` 并插到队尾。", "violet", 458),
        ("3", "反证最短", "若存在更短路径 `d' < d`，它早已更先被弹出！", "mint", 852),
    ]
    for num, stitle, sdesc, stone, sx in steps:
        add_card(s, sx, 412, 364, 226, tone="white", radius=16, accent_top=T.TONES[stone]["strong"])
        add_badge_title_row(s, sx + 22, 434, 320, num, stitle, tone=stone, r=19, num_size=17, title_size=23)
        add_text(s, sx + 26, 494, 312, 120, sdesc, size=20, color=T.TEXT_SUB, line_spacing=1.42)
    _ftr(s, 5)


# =====================================================================
# Slide 06 — 适用边界：边权不等反例
# =====================================================================
def slide_06_unweighted_limit(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 适用边界", "注意！边权不等时，普通 BFS 会算错")

    add_card(s, 64, 154, 600, 396, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 174, 544, 32, "经典反例：直走 1 步 vs 绕路 2 步", size=22.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画矢量边（背景），再画圆节点（前景）
    add_arrow(s, 174, 372, 548, 372, color=T.TONES["pink"]["strong"], width_px=3.5)
    add_arrow(s, 166, 350, 338, 274, color=T.TONES["mint"]["strong"], width_px=3.5)
    add_arrow(s, 390, 274, 560, 350, color=T.TONES["mint"]["strong"], width_px=3.5)

    add_chip(s, 304, 388, 120, 34, "边权 10", tone="pink", size=17)
    add_chip(s, 168, 268, 110, 34, "边权 1", tone="mint", size=17)
    add_chip(s, 448, 268, 110, 34, "边权 1", tone="mint", size=17)

    # 前景圆节点
    for cx, cy, lbl, tone in [(142, 372, "S", "sky"), (364, 262, "A", "mint"), (586, 372, "T", "amber")]:
        add_circle(s, cx, cy, 34, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=2.4)
        add_text(s, cx - 24, cy - 22, 48, 44, lbl, size=24, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 92, 448, 544, 86, "BFS 只看步数，会**第 1 步**先到达 `T`（误报代价 **10**）。\n真实最短路是 `S → A → T`，总代价仅 **1 + 1 = 2**！", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_card(s, 692, 154, 524, 396, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 720, 178, 468, 34, "遇到不同边权怎么选算法？", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 720, 234, 468, 290, [
        "边权**全部为 1**：用 **普通 BFS**（本讲）。",
        "边权为 **0 和 1**：用 **0-1 双端 BFS**。",
        "边权**任意非负**：用 **Dijkstra**（图论）。",
        "边权**含负数**：用 **Bellman-Ford / SPFA**。",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=16)

    add_callout(s, 64, 578, 1152, 70, "记住一句话：**普通 BFS 保证的是“最少边数 / 最少步数”，不是“最小任意权和”！**", tone="amber", size=21)
    _ftr(s, 6)


# =====================================================================
# Slide 07 — 标准 BFS 核心骨架
# =====================================================================
def slide_07_core_skeleton(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 7, "03 · 万能模板", "标准 BFS 代码骨架：核心 17 行",
        [
            "memset(dis, -1, sizeof(dis));",
            "queue<Node> q;",
            "dis[sx][sy] = 0;            // 1. 起点距离",
            "q.push({sx, sy});           //    立刻入队",
            "while (!q.empty())",
            "{",
            "    Node u = q.front(); q.pop();",
            "    for (int d = 0; d < 4; d++)",
            "    {",
            "        int nx = u.x + dx[d], ny = u.y + dy[d];",
            "        if (nx < 1 || nx > n || ny < 1 || ny > m)",
            "            continue;",
            "        if (dis[nx][ny] != -1) continue;",
            "        dis[nx][ny] = dis[u.x][u.y] + 1; // 入队改",
            "        q.push({nx, ny});",
            "    }",
            "}",
        ],
        "bfs_template.cpp", start_ln=1, hl_lines=[3, 4, 13, 14, 15],
        card1=("dis[] 一举两得", [
            "初始全填 **`-1`**，代表从未访问。",
            "访问时立刻改 **`dis[u] + 1`**。",
            "直接省掉单独的 `vis[][]` 数组！",
        ], "mint"),
        card2=("核心铁律（第 13–15 行）", [
            "判重条件：`dis[nx][ny] != -1`。",
            "在 `q.push` **之前**立刻更新 `dis`。",
            "保证每个格子最多入队 **1 次**！",
        ], "pink"),
        code_size=17.5, line_h=26.5, code_w=720,
    )


# =====================================================================
# Slide 08 — 为何必须入队即标记（指数重复入队反例）
# =====================================================================
def slide_08_mark_on_push(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 核心铁律", "为何必须入队即标记，不能出队再标记？")

    add_card(s, 64, 152, 550, 404, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 90, 174, 498, 32, "反例：`X(2,2)` 被两个邻居同时塞进队", size=21.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画指向 X 的两条红箭头背景
    # 3x3 grid center offsets
    gx, gy, cs, gp = 216, 222, 72, 10
    # cell (0,1) center and (1,0) center -> (1,1) center
    add_grid(s, gx, gy, [
        ["0", "1", ""],
        ["1", "X", ""],
        ["", "", ""],
    ], cell_size=cs, gap=gp, highlights={(0, 0): "sky", (0, 1): "amber", (1, 0): "amber", (1, 1): "pink"}, font_size=24)
    # Draw crisp vectors on the gap edges pointing into X
    _draw_equal_arrow(s, gx + 1 * (cs + gp) + cs / 2, gy + cs - 2, gx + 1 * (cs + gp) + cs / 2, gy + cs + gp + 2, 0, 0, T.TONES["pink"]["strong"], 3.5)
    _draw_equal_arrow(s, gx + cs - 2, gy + 1 * (cs + gp) + cs / 2, gx + cs + gp + 2, gy + 1 * (cs + gp) + cs / 2, 0, 0, T.TONES["pink"]["strong"], 3.5)

    add_text(s, 90, 480, 498, 56, "第 1 层 `(1,2)` 和 `(2,1)` **同时**在队里：\n若出队才标记，它们都会把 **`X` 入队一次！**", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 646, 152, 570, 404, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 676, 176, 510, 34, "空网格上的恐怖雪崩（重复入队）", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 676, 224, 510, 176, [
        "第 `k` 层对角线有 **`k`** 个格子。",
        "出队才标记时，入队次数按 **`C(2k, k)` 指数增长**！",
        "到第 `20` 步队列里已塞满上百万重复节点。",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_array_strip(
        s, 0, 454, ["1", "2", "6", "20", "70", "252", "924"],
        cell_w=64, cell_h=48, gap=9,
        indices=["k=0", "k=1", "k=2", "k=3", "k=4", "k=5", "k=6"],
        tones=["sky", "sky", "amber", "amber", "pink", "pink", "pink"],
        size=18, index_size=16, center_in=(676, 510),
    )
    add_text(s, 676, 512, 510, 30, "仅走到第 6 步，中心点附近已爆炸式膨胀！", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 580, 1152, 68, "写错这一行，样例 `5 × 5` 照样 AC，一交大数据立刻 **MLE / TLE**！", tone="pink", size=21)
    _ftr(s, 8)


# =====================================================================
# Slide 09 — 入队标记 vs 出队标记对比表
# =====================================================================
def slide_09_push_vs_pop_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 对比辨析", "入队标记 vs 出队标记：一张表看清危害")

    add_table(
        s, 64, 158, 1152, 340,
        headers=["对比维度", "入队时立刻标记（正确）", "出队时才标记（致命错）"],
        rows=[
            ["同一点入队次数", "严格 **1 次**（绝对唯一）", "最多 **指数级重复**"],
            ["队列最大长度", "`O(nm)`（稳稳不爆内存）", "瞬间飙升 → **MLE**"],
            ["运行时间", "`O(nm)`（`10^{6}` 毫秒级）", "反复扩展 → **TLE**"],
            ["代码写法", "`dis[v] = dis[u] + 1; q.push(v);`", "先 `push(v)`，等 `pop` 再写"],
        ],
        col_widths=[240, 456, 456],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "sky", "amber", "pink"],
    )

    add_callout(s, 64, 536, 1152, 108, "自检口诀：**“看到 `q.push(v)` 的上一行，必须紧跟着 `dis[v] = dis[u] + 1`！”**\n（例外：0-1 BFS 允许被更短路径再次松弛入队，但同样在 `push` 前立刻更新 `dis[v]`。）", tone="sky", size=20.5)
    _ftr(s, 9)


# =====================================================================
# Slide 10 — 例题 1 手推：迷宫原图与四方向箭头
# =====================================================================
def slide_10_maze_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 分析", "网格迷宫最短路：题面与四方向偏移")

    add_card(s, 64, 152, 560, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 174, 508, 32, "`5 × 5` 原始迷宫（`S` 起点，`T` 终点，`#` 墙）", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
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
    add_grid(s, 168, 224, raw_maze, cell_size=52, gap=6, highlights=rhl, row_labels=["1", "2", "3", "4", "5"], col_labels=["1", "2", "3", "4", "5"], font_size=20, label_size=16)

    # 右卡：四方向严格等长等粗十字箭头图
    add_card(s, 656, 152, 560, 404, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 682, 174, 508, 32, "四方向偏移数组（上 / 下 / 左 / 右）", size=21.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    cx, cy, step = 936, 338, 92
    # 先画 4 条严格等长等粗矢量箭头
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        _draw_equal_arrow(s, cx, cy, cx + dc * step, cy + dr * step, 28, 28, T.TONES["violet"]["strong"], 3.4)
    # 中心节点
    add_circle(s, cx, cy, 26, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.2)
    add_text(s, cx - 22, cy - 20, 44, 40, "u", size=22, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    # 四个目标节点
    for dr, dc, lbl in [(-1, 0, "上"), (1, 0, "下"), (0, -1, "左"), (0, 1, "右")]:
        tx, ty = cx + dc * step, cy + dr * step
        add_circle(s, tx, ty, 26, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0)
        add_text(s, tx - 22, ty - 20, 44, 40, lbl, size=19, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 682, 478, 508, 60, "`dx[4] = {-1, 1, 0, 0};`\n`dy[4] = {0, 0, -1, 1};`", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35, latin_family=T.F_CODE)

    add_callout(s, 64, 580, 1152, 68, "目标：从 `S(1,1)` 走到 `T(5,5)`，求最少步数；若无法到达输出 **`-1`**。", tone="sky", size=21)
    _ftr(s, 10)


# =====================================================================
# Slide 11 — 例题 1 手推：扩散填表与队列追踪
# =====================================================================
def slide_11_maze_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 手推", "迷宫逐层扩散：填满 `dis[][]` 只要 1 遍")

    add_card(s, 64, 152, 540, 404, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 174, 488, 32, "BFS 填完的 `dis[][]`（最短 = **8** 步）", size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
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
    add_grid(s, 158, 224, dis_maze, cell_size=52, gap=6, highlights=dhl, row_labels=["1", "2", "3", "4", "5"], col_labels=["1", "2", "3", "4", "5"], font_size=19, label_size=16)

    add_card(s, 632, 152, 584, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 658, 174, 532, 32, "前 5 层队列里的新增节点", size=22, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 658, 222, 532, 304,
        headers=["层数 `d`", "本层新入队坐标"],
        rows=[
            ["0", "`(1,1)` 起点 `S`"],
            ["1", "`(1,2)`"],
            ["2", "`(1,3)`"],
            ["3", "`(2,3)`"],
            ["4 ~ 5", "`(3,3)` → `(3,2), (3,4)`"],
        ],
        col_widths=[120, 412],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "sky", "sky", "mint", "amber"],
    )

    add_callout(s, 64, 580, 1152, 68, "沿蓝格走：`S(1,1)→(1,2)→(1,3)→(2,3)→(3,3)→(3,4)→(3,5)→(4,5)→T(5,5)`，共 **8 步**！", tone="mint", size=20)
    _ftr(s, 11)


# =====================================================================
# Slides 12–14 — 例题 1 迷宫完整代码 (1/3 ~ 3/3)
# =====================================================================
def slide_12_maze_code_1(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 12, "04 · 例题 1 代码 (1/3)", "迷宫最短路：结构体与全局数组",
        MAZE_BFS_CODE[:16], "maze_bfs.cpp (1/3)", start_ln=1, hl_lines=[2, 4, 10, 11, 12, 15],
        card1=("数组与下标规范", [
            "`Maxn` 取 `105`，开 `[Maxn + 5]`。",
            "`Node` 存坐标 `(x, y)` 清晰易读。",
            "`g[][]` 存地图，`dis[][]` 存步数。",
        ], "sky"),
        card2=("`dx / dy` 与初始化", [
            "4 组偏移严格一一对应上下左右。",
            "`memset(dis, -1, sizeof(dis))`。",
            "`-1` 代表尚未访问过（兼判重）。",
        ], "violet"),
        code_size=17.5, line_h=27.0,
    )


def slide_13_maze_code_2(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 13, "04 · 例题 1 代码 (2/3)", "迷宫最短路：BFS 扩散核心循环",
        MAZE_BFS_CODE[16:33], "maze_bfs.cpp (2/3)", start_ln=17, hl_lines=[1, 2, 11, 13, 15, 16],
        card1=("三步判断顺序不能反", [
            "第 1 关：先判**是否越界**！",
            "第 2 关：再判墙 `'#'` 和已访问。",
            "反着写会访问 `g[0][0]` 等越界下标！",
        ], "amber"),
        card2=("铁律再次强调", [
            "起点先 `dis[sx][sy] = 0` 再入队。",
            "新点先 `dis = 父 + 1` 再 `q.push`。",
            "所有可达格子保证各进队 **1 次**。",
        ], "mint"),
        code_size=17.5, line_h=26.5,
    )


def slide_14_maze_code_3(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 14, "04 · 例题 1 代码 (3/3)", "迷宫最短路：主函数读入与输出",
        MAZE_BFS_CODE[33:], "maze_bfs.cpp (3/3)", start_ln=34, hl_lines=[2, 6, 12, 13, 15],
        card1=("自动识别起点与终点", [
            "读入时顺手记下 `'S'` 与 `'T'` 坐标。",
            "到不了时，`dis[tx][ty]` 为 `-1`。",
            "直接返回即可自然处理无解情况！",
        ], "sky"),
        card2=("拓展：输出最短路径", [
            "新增前驱数组 `pre[][]` 记父节点。",
            "更新时记 `pre[nx][ny] = u`。",
            "最后从终点倒推回起点再逆序打印。",
        ], "violet"),
        code_size=17.5, line_h=26.5,
    )


# =====================================================================
# Slide 15 — 例题 2：洛谷 P1443 马的遍历（8 跳跃严格等长等粗矢量箭头）
# =====================================================================
def slide_15_p1443_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 分析", "洛谷 P1443：马的遍历与 8 跳跃向量")

    add_card(s, 64, 152, 536, 404, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 476, 34, "题意与数据规模（`1 ≤ n, m ≤ 400`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 94, 228, 476, 300, [
        "棋盘 `n × m`，马从 `(sx, sy)` 出发走“日”字。",
        "求到达**每一个格子**的最少步数；到不了输出 `-1`。",
        "`400×400 = 1.6×10^{5}` 格，耗时 `O(nm)`。",
        "**格式大坑**：每数**左对齐占 5 格宽**！\n`cout << left << setw(5) << dis[i][j];`",
    ], size=20, space_after=14)

    # 右卡：8 跳跃偏移图（严格等长等粗原生矢量箭头 add_arrow！）
    add_card(s, 628, 152, 588, 404, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 654, 174, 536, 32, "中心出发的 8 个“日”字落点（等长等粗向量）", size=21, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画 5x5 淡淡的棋盘背景方格（无遮挡箭头）
    cs, gp = 44, 6
    step = cs + gp
    gx = 628 + (588 - (5 * cs + 4 * gp)) / 2.0
    gy = 216
    for r in range(5):
        for c in range(5):
            add_rect(s, gx + c * step, gy + r * step, cs, cs, fill="#F8FBFF", border=T.LINE, border_w=1.0, radius=6)

    # 再画 8 条严格等长等粗原生矢量箭头（欧氏距离全部为 sqrt(5) * step，缩进完全一致！）
    cx = gx + 2 * step + cs / 2.0
    cy = gy + 2 * step + cs / 2.0
    jumps = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
    for dr, dc in jumps:
        tx = gx + (2 + dc) * step + cs / 2.0
        ty = gy + (2 + dr) * step + cs / 2.0
        _draw_equal_arrow(s, cx, cy, tx, ty, trim_start=20, trim_end=20, color=T.TONES["violet"]["strong"], width_px=2.8)

    # 最后画前景圆徽标（中心马 + 8 个编号落点）
    add_circle(s, cx, cy, 19, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.2)
    add_text(s, cx - 18, cy - 18, 36, 36, "马", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    for idx, (dr, dc) in enumerate(jumps, 1):
        tx = gx + (2 + dc) * step + cs / 2.0
        ty = gy + (2 + dr) * step + cs / 2.0
        add_circle(s, tx, ty, 18, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0)
        add_text(s, tx - 16, ty - 16, 32, 32, str(idx), size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 650, 476, 544, 62, "`dx[8] = {-2,-2,-1,-1,1,1,2,2}`\n`dy[8] = {-1,1,-2,2,-2,2,-1,1}`", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35, latin_family=T.F_CODE)

    add_callout(s, 64, 580, 1152, 68, "本质就是把迷宫模板的 **4 个方向换成 8 个日字偏移**，跑完一次性打印整张 `dis[][]`！", tone="mint", size=21)
    _ftr(s, 15)


# =====================================================================
# Slide 16 — 例题 2 样例手推与 setw(5) 格式对齐
# =====================================================================
def slide_16_p1443_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 手推", "样例 `3 3 1 1` 扩散结果与 `setw(5)` 对齐")

    add_card(s, 64, 152, 536, 404, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 174, 484, 34, "`3 × 3` 棋盘从 `(1, 1)` 出发的步数", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    p1443_g = [
        ["0", "3", "2"],
        ["3", "-1", "1"],
        ["2", "1", "4"],
    ]
    phl = {(0, 0): "pink", (1, 2): "sky", (2, 1): "sky", (0, 2): "mint", (2, 0): "mint", (0, 1): "violet", (1, 0): "violet", (2, 2): "amber", (1, 1): "slate"}
    add_grid(s, 206, 222, p1443_g, cell_size=68, gap=7, highlights=phl, row_labels=["1", "2", "3"], col_labels=["1", "2", "3"], font_size=24, label_size=16.5)
    add_text(s, 90, 492, 484, 36, "中心 `(2, 2)` 怎么跳都到不了，输出 **`-1`**！", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 628, 152, 588, 404, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 656, 174, 532, 34, "左对齐宽 5 格：`left << setw(5)` 可视化", size=21.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 666, 230, 512, 28, "第 2 行：`3    -1   1    `（每数占 5 格）", size=18, color=T.TEXT_SUB, bold=True)
    row_chars = ["3", "·", "·", "·", "·", "-", "1", "·", "·", "·", "1", "·", "·", "·", "·"]
    row_tones = ["sky"] * 5 + ["pink"] * 5 + ["mint"] * 5
    add_array_strip(s, 0, 286, row_chars, cell_w=31, cell_h=44, gap=3, tones=row_tones, size=18, center_in=(656, 532))
    add_text(s, 666, 344, 512, 26, "蓝：第 1 列 5 格    红：第 2 列 5 格    绿：第 3 列 5 格", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_bullets(s, 666, 392, 512, 138, [
        "头文件：`#include <iomanip>`（已含在万能头）。",
        "**`setw(5)` 只对紧跟的下一个数生效**！",
        "**`left`** 设置左对齐（一次设置持续有效）。",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_callout(s, 64, 580, 1152, 68, "写错成 `cout << dis[i][j] << ' ';` 会因为场宽不对直接 **WA**！", tone="amber", size=21)
    _ftr(s, 16)


# =====================================================================
# Slides 17–19 — 例题 2 P1443 完整代码 (1/3 ~ 3/3)
# =====================================================================
def slide_17_p1443_code_1(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 17, "05 · 例题 2 代码 (1/3)", "P1443 马的遍历：框架与 8 方向",
        P1443_CODE[:16], "p1443.cpp (1/3)", start_ln=1, hl_lines=[2, 9, 10, 11, 14, 16],
        card1=("数组与范围", [
            "`n, m ≤ 400`，宏定义 `Maxn 405`。",
            "不需地图数组 `g[][]`，无障碍物。",
            "`dis[][]` 同样用 `-1` 兼顾判重。",
        ], "sky"),
        card2=("8 方向核对口诀", [
            "横走 `±2` 时纵走 `±1`（4 组）。",
            "横走 `±1` 时纵走 `±2`（4 组）。",
            "满足 `|dx|+|dy|=3` 且都不为 `0`。",
        ], "violet"),
        code_size=17.5, line_h=27.0,
    )


def slide_18_p1443_code_2(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 18, "05 · 例题 2 代码 (2/3)", "P1443 马的遍历：BFS 核心遍历",
        P1443_CODE[16:31], "p1443.cpp (2/3)", start_ln=17, hl_lines=[1, 6, 12, 14, 15],
        card1=("和迷宫模板对比", [
            "唯一变化：方向循环改成 `d < 8`。",
            "删去了 `g[nx][ny] == '#'` 判断。",
            "模板复用的威力：**改 2 行切新题**！",
        ], "mint"),
        card2=("边界与判重", [
            "坐标 `1..n` 和 `1..m`，先判越界。",
            "判 `dis[nx][ny] != -1` 防重复入队。",
            "更新并入队，距离单调递增。",
        ], "amber"),
        code_size=17.5, line_h=28.0,
    )


def slide_19_p1443_code_3(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 19, "05 · 例题 2 代码 (3/3)", "P1443 马的遍历：主函数与输出",
        P1443_CODE[31:], "p1443.cpp (3/3)", start_ln=32, hl_lines=[6, 11],
        card1=("格式输出细节", [
            "双层循环逐行输出 `dis[i][j]`。",
            "`left << setw(5)` 放进循环内。",
            "每行结束必须换行 `cout << '\\n'`。",
        ], "pink"),
        card2=("复杂度分析", [
            "每格入队 1 次，扩展 8 个方向。",
            "总操作 `≤ 1.3 × 10^{6}` 次。",
            "时空均 **`O(nm)`**，稳稳 AC！",
        ], "sky"),
        code_size=17.5, line_h=28.0,
    )


# =====================================================================
# Slide 20 — 一维状态图 BFS：洛谷 P1135 奇怪的电梯
# =====================================================================
def slide_20_p1135_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 一维状态图", "BFS 不止走网格！洛谷 P1135 奇怪的电梯")

    add_card(s, 64, 152, 560, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 34, "题目描述（`1 ≤ n ≤ 200`）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 290, [
        "大楼共 `n` 层，每层 `i` 有一个按钮数字 **`k[i]`**。",
        "上跳 **`i + k[i]`**，下跳 **`i - k[i]`**。",
        "不能越过 `1` 楼或 `n` 楼！",
        "求从 **`a` 楼到 `b` 楼**最少按几次按钮（到不了 `-1`）。",
    ], size=20, space_after=14)

    add_card(s, 656, 152, 560, 404, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 34, "BFS 建模三问（套用一切状态题）", size=23, color=T.TONES["mint"]["text"], bold=True)
    items = [
        ("1", "状态是什么？", "当前所在的楼层编号 **`u` 在 `[1, n]`**。", "sky"),
        ("2", "合法转移？", "`u + k[u]` 和 `u - k[u]`（需在 `1..n` 内）。", "violet"),
        ("3", "判重与答案？", "一维数组 **`dis[Maxn + 5]`**，首达 `b` 即停！", "mint"),
    ]
    for idx, (num, qt, qa, qt_tone) in enumerate(items):
        yy = 232 + idx * 102
        add_badge_title_row(s, 684, yy, 504, num, qt, tone=qt_tone, r=19, num_size=17, title_size=22)
        add_text(s, 736, yy + 42, 452, 40, qa, size=19.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 580, 1152, 68, "只要每一步操作代价相等，**楼层、数字、字符串**都能抽象成图跑 BFS！", tone="sky", size=21)
    _ftr(s, 20)


# =====================================================================
# Slide 21 — P1135 状态转移图手推
# =====================================================================
def slide_21_p1135_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 状态图手推", "样例 `n=5, a=1, b=5`：电梯转移路径")

    add_card(s, 64, 150, 1152, 248, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 94, 166, 1092, 28, "`k = [3, 3, 1, 2, 5]`：从 `1` 楼出发，箭头代表“按一次按钮”", size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画转移箭头（背景），再画楼层节点（前景）
    fxs = [164, 400, 636, 872, 1108]
    fy = 304
    # 1 -> 4 (y=258)
    add_line(s, fxs[0], fy - 30, fxs[0], 258, color=T.PRIMARY, width_px=3.0)
    add_line(s, fxs[0], 258, fxs[3], 258, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, fxs[3], 258, fxs[3], fy - 32, color=T.PRIMARY, width_px=3.0)
    add_chip(s, 456, 242, 112, 28, "+k[1]=+3", tone="sky", size=16)

    # 4 -> 2 (y=358)
    add_line(s, fxs[3], fy + 30, fxs[3], 358, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_line(s, fxs[3], 358, fxs[1], 358, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_arrow(s, fxs[1], 358, fxs[1], fy + 32, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_chip(s, 580, 344, 112, 28, "-k[4]=-2", tone="violet", size=16)

    # 2 -> 5 (y=224)
    add_line(s, fxs[1], fy - 30, fxs[1], 224, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_line(s, fxs[1], 224, fxs[4], 224, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_arrow(s, fxs[4], 224, fxs[4], fy - 32, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_chip(s, 726, 208, 112, 28, "+k[2]=+3", tone="mint", size=16)

    # 前景楼层圆形节点
    ftones = ["pink", "violet", "slate", "sky", "mint"]
    for i, (fx, ft) in enumerate(zip(fxs, ftones), 1):
        add_circle(s, fx, fy, 30, fill=T.TONES[ft]["fill"], border=T.TONES[ft]["strong"], border_w=2.4)
        add_text(s, fx - 24, fy - 20, 48, 40, f"{i}楼", size=18.5, color=T.TONES[ft]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 下方分层结果表
    add_table(
        s, 64, 416, 1152, 228,
        headers=["按按钮次数 `dis`", "本层新到达楼层", "合法跳转去向（越界自动丢弃）"],
        rows=[
            ["0", "`1`（起点 `a`）", "`1+3 = 4`（合法），`1-3 = -2`（越界）"],
            ["1", "`4`", "`4+2 = 6`（越界），`4-2 = 2`（合法）"],
            ["2", "`2`", "`2+3 = 5`（到达终点 `b`！），`2-3 = -1`（越界）"],
            ["3", "**`5`（终点 `b`）**", "立即 `return dis[5]` → 答案 **`3`**！"],
        ],
        col_widths=[210, 260, 682],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "sky", "violet", "mint"],
    )
    _ftr(s, 21)


# =====================================================================
# Slides 22–24 — P1135 奇怪的电梯 完整代码 (1/3 ~ 3/3)
# =====================================================================
def slide_22_p1135_code_1(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 22, "06 · P1135 代码 (1/3)", "奇怪的电梯：定义与起点入队",
        P1135_CODE[:12], "p1135.cpp (1/3)", start_ln=1, hl_lines=[2, 5, 6, 9, 11, 12],
        card1=("一维队列更轻巧", [
            "无需 `Node`，直接 **`queue<int>`**。",
            "`k[i]` 存第 `i` 层按钮数字。",
            "`dis[i]` 存到第 `i` 层最少次数。",
        ], "sky"),
        card2=("起点特判也自动搞定", [
            "若 `a == b`，起点入队 `dis[a] = 0`。",
            "下一轮弹出即命中 `u == b`。",
            "直接返回 **`0`**，无需额外特判！",
        ], "mint"),
        code_size=18.5, line_h=30.0,
        callout_text="提示：开 `Maxn = 205` 足够覆盖题面 `1 ≤ n ≤ 200`。",
        callout_tone="sky",
    )


def slide_23_p1135_code_2(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 23, "06 · P1135 代码 (2/3)", "奇怪的电梯：上下双方向转移",
        P1135_CODE[12:26], "p1135.cpp (2/3)", start_ln=13, hl_lines=[5, 6, 7, 11, 13, 14],
        card1=("提前返回省时间", [
            "弹出队头先判 `if (u == b)`。",
            "因队列单调，首次遇到就是最短。",
            "立刻 `return dis[u]` 提前结束！",
        ], "violet"),
        card2=("优雅写法：`nxt[2]`", [
            "把 `u + k[u]` 与 `u - k[u]` 放进数组。",
            "用 `for` 循环统一做越界和判重。",
            "避免重复复制粘贴两段相同代码！",
        ], "amber"),
        code_size=18.0, line_h=28.5,
    )


def slide_24_p1135_code_3(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 24, "06 · P1135 代码 (3/3)", "奇怪的电梯：无解返回与主函数",
        P1135_CODE[26:], "p1135.cpp (3/3)", start_ln=27, hl_lines=[3, 10],
        card1=("无解与复杂度", [
            "队空未到 `b`，返回 **`-1`**。",
            "每层入队 1 次，最多转移 2 次。",
            "时间 **`O(n)`**，空间 **`O(n)`**，极快！",
        ], "mint"),
        card2=("同类题举一反三", [
            "洛谷 **P1588 抓住那头牛**：\n`nxt = {u-1, u+1, u*2}`。",
            "注意 `u*2` 可能超过终点 `k`，判重上界**要开到 2 倍左右**！",
        ], "sky"),
        code_size=18.5, line_h=30.0,
        callout_text="记住：状态图题一定要检查**“中间态会不会短暂冲出终点范围”**！",
        callout_tone="amber",
    )


# =====================================================================
# Slide 25 — 多源 BFS 原理：超级源点
# =====================================================================
def slide_25_multi_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 多源 BFS", "多个起点同时出发？用**超级源点**！")

    add_card(s, 64, 152, 560, 224, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 176, 504, 34, "朴素写法：每个源点各跑一次", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 222, 504, 140, [
        "有 `S` 个火源就跑 `S` 遍 BFS。",
        "最坏 `S` 约 `nm`，复杂度 **`O(n^{2} m^{2})`**！",
        "`n = m = 500` 直接超时爆掉！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 152, 560, 224, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 176, 504, 34, "正解：所有源点同时入队", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 222, 504, 140, [
        "`while` 前把所有源点 **`dis = 0` 并 `push`**。",
        "多处火点同步扩散，每格先被**最近**火点碰到。",
        "只需跑 **1 遍** BFS，稳稳 **`O(nm)`**！",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    # 下方超级源点示意图
    add_card(s, 64, 400, 1152, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 420, 1092, 32, "等价理解：想象空中有一个虚拟“超级源点 `S_{0}`”，向所有真实起点连 `0` 权边", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 背景箭头先画
    sx, sy = 240, 540
    targets = [(540, 490, "源点 1"), (540, 550, "源点 2"), (540, 610, "源点 3")]
    for tx, ty, _ in targets:
        add_arrow(s, sx + 52, sy, tx - 68, ty, color=T.PRIMARY, width_px=2.8)
    add_chip(s, 322, 474, 96, 30, "权 = 0", tone="sky", size=16)

    # 队列条
    add_arrow(s, 622, 550, 704, 550, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_array_strip(s, 720, 522, ["源1 (0)", "源2 (0)", "源3 (0)"], cell_w=134, cell_h=56, gap=14, tones=["pink", "pink", "pink"], size=18.5, indices=["t=0", "t=0", "t=0"], index_size=16)

    # 前景超级源点 & 真实源点
    add_circle(s, sx, sy, 44, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.4)
    add_text(s, sx - 36, sy - 20, 72, 40, "S_{0}", size=22, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    for tx, ty, tlbl in targets:
        add_rect(s, tx - 62, ty - 22, 124, 44, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.8, radius=10)
        add_text(s, tx - 60, ty - 20, 120, 40, tlbl, size=18, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 25)


# =====================================================================
# Slide 26 — 多源 BFS 手推：4×5 双源同时扩散
# =====================================================================
def slide_26_multi_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 多源手推", "两个源点同时扩散：一次算清最近距离")

    add_card(s, 64, 152, 540, 404, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 90, 174, 488, 32, "初始（`t = 0`：2 个 `'1'` 同时入队）", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    g0 = [
        ["1", "0", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
        ["0", "0", "0", "0", "1"],
    ]
    add_grid(s, 158, 228, g0, cell_size=62, gap=9, highlights={(0, 0): "pink", (3, 4): "pink"}, font_size=22)
    add_text(s, 90, 506, 488, 32, "队列初始：`[(1,1), (4,5)]`，`dis` 全设 `0`", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_arrow(s, 616, 354, 664, 354, color=T.PRIMARY, width_px=3.6)

    add_card(s, 676, 152, 540, 404, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 702, 174, 488, 32, "结束：每格记录到最近源点的距离", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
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
    add_grid(s, 770, 228, g1, cell_size=62, gap=9, highlights=hl1, font_size=22)
    add_text(s, 702, 506, 488, 32, "两股波纹在中线汇合，最大距离 = **`3`**！", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 580, 1152, 68, "初始化把所有源点一起入队，后面的 `while` 循环与单源 BFS **一字不差**！", tone="sky", size=21)
    _ftr(s, 26)


# =====================================================================
# Slides 27–29 — 多源 BFS 完整代码 (1/3 ~ 3/3)
# =====================================================================
def slide_27_multi_code_1(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 27, "07 · 多源代码 (1/3)", "多源 BFS：网格定义与方向数组",
        MULTI_BFS_CODE[:17], "multi_bfs.cpp (1/3)", start_ln=1, hl_lines=[2, 9, 10, 11, 14, 16],
        card1=("经典应用场景", [
            "求每格到最近 `'1'` 的距离。",
            "腐烂的橘子（全部同时扩散）。",
            "洛谷 **P1332 血色先锋队**。",
        ], "sky"),
        card2=("数组开多大？", [
            "`Maxn = 505`，适合 `n, m ≤ 500`。",
            "`500 × 500 = 2.5 × 10^{5}` 格。",
            "普通单次 BFS 远低于 1 秒时限。",
        ], "mint"),
        code_size=17.5, line_h=26.5,
    )


def slide_28_multi_code_2(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 28, "07 · 多源代码 (2/3)", "多源 BFS：所有源点同时入队",
        MULTI_BFS_CODE[17:34], "multi_bfs.cpp (2/3)", start_ln=18, hl_lines=[1, 3, 4, 15, 17],
        card1=("唯一新增的初始化", [
            "扫一遍全图，找到所有 `'1'`。",
            "每个 `'1'` 设 **`dis = 0`** 并 `push`。",
            "注意：**绝不能**在 `for` 里跑 `while`！",
        ], "pink"),
        card2=("单调性依然成立", [
            "初始队列里全是 `0`，满足两段性。",
            "第 1 层全是 `1`，第 2 层全是 `2`……",
            "与单源 BFS 证明完全相同！",
        ], "mint"),
        code_size=17.5, line_h=26.5,
    )


def slide_29_multi_code_3(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 29, "07 · 多源代码 (3/3)", "多源 BFS：扩散收尾与输出",
        MULTI_BFS_CODE[34:], "multi_bfs.cpp (3/3)", start_ln=35, hl_lines=[1, 2, 12, 15],
        card1=("扩散循环零改动", [
            "出队 → 4 方向 → 越界 → 判重 → 入队。",
            "写熟一套模板，通杀单源与多源。",
        ], "sky"),
        card2=("常见问法变形", [
            "问“全部感染多久”：取最大 `dis`。",
            "若某格仍为 `-1`，说明永远走不到！",
        ], "amber"),
        code_size=17.5, line_h=26.5,
    )


# =====================================================================
# Slide 30 — 0-1 BFS 原理：双端队列 deque
# =====================================================================
def slide_30_01bfs_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 0-1 BFS 原理", "边权只有 `0` 和 `1`？换双端队列 `deque`！")

    add_card(s, 64, 152, 1152, 248, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 94, 174, 1092, 32, "维持两段单调性的魔法：**免费 `0` 插队头，花钱 `1` 排队尾！**", size=21.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画箭头
    add_arrow(s, 354, 290, 412, 290, color=T.PRIMARY, width_px=3.2)
    add_arrow(s, 926, 290, 868, 290, color=T.TONES["mint"]["strong"], width_px=3.2)

    add_flow_node(s, 96, 246, 252, 88, "边权 w = 0", "dq.push_front(v)", tone="sky", title_size=21, sub_size=17)
    add_array_strip(
        s, 422, 262, ["d", "d", "d+1", "d+1", "d+1"],
        cell_w=82, cell_h=56, gap=7,
        indices=["front", "", "", "", "back"],
        tones=["sky", "sky", "mint", "mint", "mint"],
        size=19, index_size=16,
    )
    add_flow_node(s, 932, 246, 252, 88, "边权 w = 1", "dq.push_back(v)", tone="mint", title_size=21, sub_size=17)

    add_text(s, 94, 348, 1092, 38, "弹出距离 `d`：走 `0` 边仍为 **`d`**（插队头立刻处理）；走 `1` 边为 **`d + 1`**（排队尾稍后处理）！", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 426, 560, 212, tone="sky", radius=16)
    add_text(s, 92, 450, 504, 34, "为何比 Dijkstra 更快？", size=23, color=T.TONES["sky"]["text"], bold=True)
    add_bullets(s, 92, 496, 504, 126, [
        "`priority_queue` 插入要 `O(log V)`。",
        "`deque` 头插 / 尾插都是 **`O(1)`**！",
    ], size=20.5, bullet_color=T.TONES["sky"]["strong"], space_after=12)

    add_card(s, 656, 426, 560, 212, tone="mint", radius=16)
    add_text(s, 684, 450, 504, 34, "常用 `deque` 成员函数", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 496, 504, 126, [
        "`dq.push_front(x)` / `dq.push_back(x)`",
        "`dq.front()` / `dq.pop_front()` / `dq.empty()`",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=12)
    _ftr(s, 30)


# =====================================================================
# Slide 31 — 0-1 BFS 关键区别与松弛反例
# =====================================================================
def slide_31_01bfs_diff(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 0-1 BFS 关键点", "普通 BFS vs 0-1 BFS vs Dijkstra")

    add_table(
        s, 64, 152, 1152, 328,
        headers=["对比项", "普通 BFS", "0-1 BFS", "Dijkstra"],
        rows=[
            ["适用边权", "全部为 `1`", "仅含 **`0` 和 `1`**", "任意非负权"],
            ["核心容器", "`queue`", "**`deque`**", "`priority_queue`"],
            ["`dis` 初值", "`-1`", "**`INF`** (`10^{9}`)", "`INF`"],
            ["更新条件", "`dis[v] == -1`", "**`dis[u]+w < dis[v]`**", "`dis[u]+w < dis[v]`"],
            ["复杂度", "`O(V + E)`", "**`O(V + E)`**", "`O((V+E) log V)`"],
        ],
        col_widths=[196, 286, 336, 334],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "violet", "amber", "pink", "mint"],
    )

    add_callout(s, 64, 512, 1152, 128, "头号易错点：**0-1 BFS 绝不能只判 `dis[v] == -1`！**\n例如点 `v` 先经 `1` 边被更新成 `dis[v] = 2`，后来又经 `0` 边得到更短的 **`1`**！\n必须写**松弛判断 `dis[u] + w < dis[v]`**，允许更短路径覆盖旧距离！", tone="pink", size=19.5)
    _ftr(s, 31)


# =====================================================================
# Slides 32–35 — 0-1 BFS 完整代码 (1/4 ~ 4/4，大字无压缩)
# =====================================================================
def slide_32_01bfs_code_1(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 32, "08 · 0-1 BFS 代码 (1/4)", "0-1 BFS：`INF` 常量与网格定义",
        ZERO_ONE_BFS_CODE[:13], "bfs01.cpp (1/4)", start_ln=1, hl_lines=[4, 10, 11],
        card1=("为什么改用 `INF`？", [
            "因为要做**小于比较**松弛判断。",
            "`dis[u] + w < dis[v]` 要求初值很大。",
            "常用 `const int INF = 1e9`。",
        ], "amber"),
        card2=("题意设定（网格最小代价）", [
            "踏进 `'0'` 格花费 **`0`**（免费）。",
            "踏进 `'1'` 格花费 **`1`**（扣 1）。",
            "求从 `(1, 1)` 到 `(n, m)` 最小总代价！",
        ], "sky"),
        code_size=18.5, line_h=29.5,
        callout_text="记住：不要设成 `INT_MAX`，防止 `INF + 1` 发生整数溢出！",
        callout_tone="amber",
    )


def slide_33_01bfs_code_2(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 33, "08 · 0-1 BFS 代码 (2/4)", "0-1 BFS：双端队列初始化与出队",
        ZERO_ONE_BFS_CODE[13:26], "bfs01.cpp (2/4)", start_ln=14, hl_lines=[5, 6, 7, 8, 11, 12],
        card1=("初始化全部 `INF`", [
            "双层 `for` 填 `dis` 为 `INF`。",
            "写法直白零门槛，绝不踩 `memset` 坑。",
            "起点 `(1, 1)` 设 `0` 并 `push_front`。",
        ], "mint"),
        card2=("每次从队头取出", [
            "使用 `deque<Node> dq;`。",
            "出队：`front()` + `pop_front()`。",
            "保证优先处理当前最小距离 `d`！",
        ], "violet"),
        code_size=18.5, line_h=29.5,
        callout_text="说明：起点 `(1, 1)` 费用设为 `0`，只计算踏入新格子的费用。",
        callout_tone="sky",
    )


def slide_34_01bfs_code_3(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 34, "08 · 0-1 BFS 代码 (3/4)", "0-1 BFS：松弛判断与头插/尾插",
        ZERO_ONE_BFS_CODE[26:40], "bfs01.cpp (3/4)", start_ln=27, hl_lines=[6, 7, 9, 10, 11, 12, 13],
        card1=("边权提取与松弛", [
            "`int w = g[nx][ny] - '0';`",
            "把字符 `'0'/'1'` 转成整数 `0/1`。",
            "只有更优才更新并入队。",
        ], "amber"),
        card2=("头插 / 尾插口诀", [
            "`w == 0` → **`dq.push_front(...)`**。",
            "`w == 1` → **`dq.push_back(...)`**。",
            "两句写反就退化成普通错误 BFS！",
        ], "pink"),
        code_size=18.0, line_h=28.5,
    )


def slide_35_01bfs_code_4(prs):
    s = add_blank_slide(prs)
    _split_code_slide(
        s, 35, "08 · 0-1 BFS 代码 (4/4)", "0-1 BFS：返回值与主函数",
        ZERO_ONE_BFS_CODE[40:], "bfs01.cpp (4/4)", start_ln=41, hl_lines=[3, 11],
        card1=("线性复杂度", [
            "每点被 `0/1` 边各优化 1 次。",
            "总时间严格 **`O(nm)`**，无 `log` 因子！",
            "`n = m = 500` 轻松跑进几十毫秒。",
        ], "mint"),
        card2=("实战真题推荐", [
            "洛谷 **P4554 小明的游戏**：\n相邻字符相同代价 `0`，不同代价 `1`。",
            "只需把 `w` 改成 `(g[nx][ny] != g[u.x][u.y])`！",
        ], "violet"),
        code_size=18.5, line_h=30.0,
        callout_text="同一套双端队列模板，改一行边权表达式即可 AC 洛谷 P4554！",
        callout_tone="mint",
    )


# =====================================================================
# Slide 36 — DFS vs BFS 终极选型对比
# =====================================================================
def slide_36_dfs_vs_bfs(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 终极对比", "DFS vs BFS：3 秒决定比赛用哪个！")

    add_table(
        s, 64, 152, 1152, 344,
        headers=["对比维度", "DFS（第 17 讲）", "BFS（第 18 讲）"],
        rows=[
            ["底层结构", "递归调用栈（LIFO）", "队列 `queue` / `deque`（FIFO）"],
            ["搜索顺序", "一条路钻到底，撞墙回溯", "波纹按层推进，逐圈扩散"],
            ["空间开销", "`O(最大深度)`（通常更省）", "`O(最大层宽)`（注意内存）"],
            ["最短路能力", "不保证（需全搜，指数爆炸）", "**等权首次到达 = 全局最短**"],
            ["典型题型", "全排列、方案数、连通块、剪枝", "**最少步数、多源扩散、0-1 代价**"],
        ],
        col_widths=[200, 476, 476],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=[None, "sky", None, "amber", "mint"],
    )

    add_callout(s, 64, 528, 1152, 114, "黄金选型口诀：**问“有多少种 / 输出全部方案” → DFS；问“最少几步 / 最小代价” → BFS / 0-1 BFS；**\n只问“能不能连通”两者皆可，网格特别大时优先 **BFS（防系统栈溢出）**！", tone="sky", size=20.5)
    _ftr(s, 36)


# =====================================================================
# Slides 37–39 — 结构化 4 段式避坑卡（每页 2 张大字卡）
# =====================================================================
def slide_37_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑卡 (1/3)", "高频 Bug：标记时机与 `dis` 初始化")

    _draw_pitfall_card(
        s, 64, 152, 560, 494, "1", "出队时才标记 `dis`", "pink",
        cause="多邻居同时在队，重复压入同一格。",
        wrong="`q.push({nx, ny});`\n// 出队后再改 `dis[u.x][u.y]`",
        right="`dis[nx][ny] = dis[u.x][u.y]+1;`\n`q.push({nx, ny});`",
        check="`push` 上一行必须紧跟 `dis = ...`！",
    )
    _draw_pitfall_card(
        s, 656, 152, 560, 494, "2", "忘初始化 `-1` 或起点 `0`", "amber",
        cause="全局数组默认全 `0`，不初始化一个点都扩不动。",
        wrong="直接 `q.push({sx, sy});`\n忘写 `memset(dis, -1, sizeof(dis));`",
        right="`memset(dis, -1, sizeof(dis));`\n`dis[sx][sy] = 0;`\n`q.push({sx, sy});`",
        check="进 `while` 前先查 `memset` 和 `= 0`！",
    )
    _ftr(s, 37)


def slide_38_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑卡 (2/3)", "高频 Bug：多源循环与输出格式")

    _draw_pitfall_card(
        s, 64, 152, 560, 494, "3", "多源 BFS 写外层循环", "sky",
        cause="习惯单源写法，见一个源点就调一次 BFS。",
        wrong="for each 源点 `s`:\n    `bfs(s);`  // `O(S × nm)` 超时！",
        right="for each 源点 `s`:\n    `dis[s] = 0; q.push(s);`",
        check="多源只写 **1 个** `while` 循环！",
    )
    _draw_pitfall_card(
        s, 656, 152, 560, 494, "4", "P1443 忘左对齐宽 5", "pink",
        cause="只关注算法本身，漏看题面输出场宽要求。",
        wrong="`cout << dis[i][j] << ' ';`\n或把 `setw(5)` 写在双循环外",
        right="内层循环每格都写：\n`cout << left << setw(5)`\n`     << dis[i][j];`",
        check="`setw` 是一次性消耗品，放内层循环！",
    )
    _ftr(s, 38)


def slide_39_pitfalls_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑卡 (3/3)", "高频 Bug：0-1 松弛与状态图上界")

    _draw_pitfall_card(
        s, 64, 152, 560, 494, "5", "0-1 BFS 用 `== -1` 判重", "violet",
        cause="照搬普通 BFS，忽视 `0` 边可以再次缩短距离。",
        wrong="`if (dis[nx][ny] != -1) continue;`\n先走 `1` 边后锁死，错过更优 `0` 边",
        right="`if (dis[u]+w < dis[nx][ny])`\n`{ dis[nx][ny] = dis[u]+w; ... }`",
        check="有 `0` 权边必须用 `INF` + 小于松弛！",
    )
    _draw_pitfall_card(
        s, 656, 152, 560, 494, "6", "状态图越界未检查", "amber",
        cause="数组只开到终点 `k`，或判重写在越界前。",
        wrong="`if (dis[v] != -1 || v > Maxn)`\n访问 `dis[v]` 时早已越界 RE！",
        right="`if (v < 1 || v > n) continue;`\n`if (dis[v] != -1) continue;`",
        check="短路 `||`：边界检查永远放最左边！",
    )
    _ftr(s, 39)


# =====================================================================
# Slide 40 — 总结与必刷题单
# =====================================================================
def slide_40_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 本讲总结", "一页回顾 BFS 全家桶与必刷题单")

    add_card(s, 64, 152, 550, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 494, 34, "BFS 四大核心要点速查", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 494, 316, [
        "**单源 BFS**：`queue` + `-1` + **入队即标记**。",
        "**状态图 BFS**：确定状态、转移与上界即可套用。",
        "**多源 BFS**：所有起点先 `dis = 0` 入队，跑 1 遍。",
        "**0-1 BFS**：`deque` + `INF` + 松弛，`0` 前 `1` 后。",
    ], size=20, space_after=16)

    add_card(s, 642, 152, 574, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 670, 178, 518, 34, "第 18 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 670, 226, 518, 266,
        headers=["题号", "题目", "核心考点"],
        rows=[
            ["P1443", "马的遍历", "8 方向 + `setw(5)`"],
            ["P1135", "奇怪的电梯", "一维状态图 BFS"],
            ["P1588", "抓住那头牛", "三种跳转 BFS"],
            ["P1332", "血色先锋队", "标准多源 BFS"],
            ["P4554", "小明的游戏", "0-1 双端 BFS"],
        ],
        col_widths=[102, 186, 230],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 670, 508, 518, 40, "下一讲（第 19 讲）：**二叉树与树的常见算法**", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 584, 1152, 64, "搜索双雄 DFS + BFS 全部解锁！下一讲把搜索思维带进**树形结构**。", tone="mint", size=21)
    _ftr(s, 40)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_wave_intuition,
        slide_04_fifo_pipeline,
        slide_05_queue_monotonic,
        slide_06_unweighted_limit,
        slide_07_core_skeleton,
        slide_08_mark_on_push,
        slide_09_push_vs_pop_table,
        slide_10_maze_intro,
        slide_11_maze_trace,
        slide_12_maze_code_1,
        slide_13_maze_code_2,
        slide_14_maze_code_3,
        slide_15_p1443_intro,
        slide_16_p1443_trace,
        slide_17_p1443_code_1,
        slide_18_p1443_code_2,
        slide_19_p1443_code_3,
        slide_20_p1135_intro,
        slide_21_p1135_trace,
        slide_22_p1135_code_1,
        slide_23_p1135_code_2,
        slide_24_p1135_code_3,
        slide_25_multi_intro,
        slide_26_multi_trace,
        slide_27_multi_code_1,
        slide_28_multi_code_2,
        slide_29_multi_code_3,
        slide_30_01bfs_intro,
        slide_31_01bfs_diff,
        slide_32_01bfs_code_1,
        slide_33_01bfs_code_2,
        slide_34_01bfs_code_3,
        slide_35_01bfs_code_4,
        slide_36_dfs_vs_bfs,
        slide_37_pitfalls_1,
        slide_38_pitfalls_2,
        slide_39_pitfalls_3,
        slide_40_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
