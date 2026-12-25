"""生成第 17 讲 PPTX：DFS 回溯与搜索剪枝（CinnamoFan 天空浅蓝白主题，19 页）."""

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
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 17 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "17-DFS回溯与搜索剪枝.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1706_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10",
    "using namespace std;",
    "int n, path[Maxn + 5];",
    "bool vis[Maxn + 5];",
    "void dfs(int step)",
    "{",
    "    if (step > n)",
    "    {",
    "        for (int i = 1; i <= n; i++)",
    "            cout << setw(5) << path[i];",
    "        cout << '\\n';",
    "        return;",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (vis[i])",
    "            continue;",
    "        vis[i] = true;",
    "        path[step] = i;",
    "        dfs(step + 1);",
    "        vis[i] = false;",
    "    }",
    "}",
    "int main()",
    "{",
    "    cin >> n;",
    "    dfs(1);",
    "    return 0;",
    "}",
]

P1036_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 25",
    "using namespace std;",
    "int n, k, ans;",
    "int a[Maxn + 5];",
    "bool isPrime(int x)",
    "{",
    "    if (x < 2)",
    "        return false;",
    "    for (int i = 2; i <= x / i; i++)",
    "        if (x % i == 0)",
    "            return false;",
    "    return true;",
    "}",
    "void dfs(int pos, int cnt, int sum)",
    "{",
    "    if (cnt == k)",
    "    {",
    "        if (isPrime(sum))",
    "            ans++;",
    "        return;",
    "    }",
    "    if (cnt + (n - pos + 1) < k)",
    "        return;",
    "    if (pos > n)",
    "        return;",
    "    dfs(pos + 1, cnt + 1, sum + a[pos]);",
    "    dfs(pos + 1, cnt, sum);",
    "}",
    "int main()",
    "{",
    "    cin >> n >> k;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    dfs(1, 0, 0);",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1596_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "using namespace std;",
    "int n, m, ans;",
    "char g[Maxn + 5][Maxn + 5];",
    "int dx[8] = {-1, -1, -1, 0, 0, 1, 1, 1};",
    "int dy[8] = {-1, 0, 1, -1, 1, -1, 0, 1};",
    "void dfs(int x, int y)",
    "{",
    "    g[x][y] = '.';",
    "    for (int d = 0; d < 8; d++)",
    "    {",
    "        int nx = x + dx[d];",
    "        int ny = y + dy[d];",
    "        if (nx < 1 || nx > n || ny < 1 || ny > m)",
    "            continue;",
    "        if (g[nx][ny] == 'W')",
    "            dfs(nx, ny);",
    "    }",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> g[i][j];",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            if (g[i][j] == 'W')",
    "            {",
    "                ans++;",
    "                dfs(i, j);",
    "            }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _draw_node(s, cx, cy, r, label, tone="sky", size=16):
    tn = T.TONES[tone]
    add_circle(s, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.0)
    add_text(
        s, cx - r, cy - r, 2 * r, 2 * r, label,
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 17 讲", tone="sky", size=15)

    add_text(s, 72, 206, 650, 136, "DFS 回溯\n与搜索剪枝", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Depth-First Search, Backtracking & Pruning", size=19, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 610, 64, "一路走到底，撞墙就回头；\n掌握“选 → 递归 → 撤销”，系统枚举整棵搜索树！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 154, 38, "排列组合子集", tone="sky", size=15)
    add_chip(s, 240, 536, 154, 38, "网格连通块", tone="mint", size=15)
    add_chip(s, 408, 536, 154, 38, "搜索剪枝", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：迷你搜索树
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 先画边，再画圆节点（Z-order 严格规范）
    root = (977, 232)
    l1 = [(857, 314), (977, 314), (1097, 314)]
    l2 = [(817, 396), (897, 396), (977, 396), (1097, 396)]
    for p in l1:
        add_line(s, root[0], root[1], p[0], p[1], color="#B9D7FA", width_px=2.2)
    add_line(s, l1[0][0], l1[0][1], l2[0][0], l2[0][1], color=T.PRIMARY, width_px=2.4)
    add_line(s, l1[0][0], l1[0][1], l2[1][0], l2[1][1], color="#B9D7FA", width_px=2.0)
    add_line(s, l1[1][0], l1[1][1], l2[2][0], l2[2][1], color="#B9D7FA", width_px=2.0)
    add_line(s, l1[2][0], l1[2][1], l2[3][0], l2[3][1], color="#F5B7D2", width_px=2.0, dash=True)

    _draw_node(s, root[0], root[1], 20, "空", tone="sky", size=14)
    _draw_node(s, l1[0][0], l1[0][1], 19, "1", tone="sky", size=15)
    _draw_node(s, l1[1][0], l1[1][1], 19, "2", tone="violet", size=15)
    _draw_node(s, l1[2][0], l1[2][1], 19, "3", tone="pink", size=15)
    _draw_node(s, l2[0][0], l2[0][1], 18, "12", tone="mint", size=13.5)
    _draw_node(s, l2[1][0], l2[1][1], 18, "13", tone="sky", size=13.5)
    _draw_node(s, l2[2][0], l2[2][1], 18, "21", tone="violet", size=13.5)
    _draw_node(s, l2[3][0], l2[3][1], 18, "×", tone="pink", size=15)

    add_text(s, 774, 434, 406, 26, "选 → 递归 → 撤销，**剪掉无解子树！**", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 472, 390, 42, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.2, radius=10)
    add_text(s, 796, 472, 362, 42, "状态不重不漏  ·  回溯还原现场", size=15, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_chip(s, 790, 528, 374, 36, "配套：洛谷 P1706 · P1036 · P1596", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "搜索树与 DFS 直觉", "把暴力枚举画成一棵树，\n理解“一条路走到底，撞墙回退”。", "sky", 64, 158),
        ("02", "三步法回溯模板", "牢记“选 → 递归 → 撤销”，\n拿下排列、组合、子集三大模型。", "violet", 656, 158),
        ("03", "网格连通块 Flood Fill", "学会用 `dx[], dy[]` 方向数组，\n秒解 P1596 湖泊计数（无需撤销！）。", "mint", 64, 348),
        ("04", "可行性与最优性剪枝", "识别并剪掉注定无解或更差的子树，\n让指数搜索跑出飞一般的速度！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "本讲开启**搜索专题**：先用 DFS 搞定“遍历所有方案与连通块”，下一讲用 BFS 征服“最少步数最短路”！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_search_tree(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 核心直觉", "DFS 的本质：在**搜索树**上“一条路走到底再回头”")

    # 左侧：画一棵 3 层搜索树（先边后节点）
    add_card(s, 64, 156, 620, 408, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 178, 568, 28, "决策过程展开就是一棵搜索树（以选 2 个数为例）", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    r_pt = (374, 248)
    c_pts = [(194, 348), (374, 348), (554, 348)]
    gc_pts = [(134, 460), (254, 460), (314, 460), (434, 460), (494, 460), (614, 460)]
    for p in c_pts:
        add_line(s, r_pt[0], r_pt[1], p[0], p[1], color="#B9D7FA", width_px=2.2)
    for i, parent in enumerate(c_pts):
        add_line(s, parent[0], parent[1], gc_pts[2 * i][0], gc_pts[2 * i][1], color="#B9D7FA", width_px=2.0)
        add_line(s, parent[0], parent[1], gc_pts[2 * i + 1][0], gc_pts[2 * i + 1][1], color="#B9D7FA", width_px=2.0)

    # 突出最左侧的一条深搜路径
    add_line(s, r_pt[0], r_pt[1], c_pts[0][0], c_pts[0][1], color=T.PRIMARY, width_px=3.0)
    add_line(s, c_pts[0][0], c_pts[0][1], gc_pts[0][0], gc_pts[0][1], color=T.TONES["mint"]["strong"], width_px=3.0)

    _draw_node(s, r_pt[0], r_pt[1], 23, "根", tone="sky", size=15)
    for p, lbl in zip(c_pts, ["选1", "选2", "选3"]):
        _draw_node(s, p[0], p[1], 24, lbl, tone="sky" if lbl == "选1" else "violet", size=14)
    gc_lbls = ["12", "13", "21", "23", "31", "32"]
    for i, (p, lbl) in enumerate(zip(gc_pts, gc_lbls)):
        _draw_node(s, p[0], p[1], 21, lbl, tone="mint" if i == 0 else "slate", size=14.5)

    add_text(s, 90, 506, 568, 38, "走到 `12`（叶子）→ 记下答案 → 退回 `选1` → 再走 `13`！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：三个关键映射
    add_card(s, 712, 156, 504, 408, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 742, 184, 444, 30, "搜索树的三要素对应", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 742, 232, 444, 300, [
        "**树上的节点**：当前的搜索状态（填到第 `step` 位、哪些数已用）。",
        "**树上的边**：做一次合法选择（第 `step` 位选数字 `i`）。",
        "**叶子节点**：所有位置填满，找到一个完整方案！",
        "**DFS 的走法**：靠递归调用栈自动记住“来时的路”，不用手写栈。",
    ], size=16.5, space_after=16)

    add_callout(s, 64, 588, 1152, 62, "类比走迷宫：DFS 就是“右手扶墙一条路走到死胡同，再退回上一个岔路口换一条路继续试”！", tone="mint", size=17)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_three_steps(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 万能骨架", "回溯 DFS 固定三步法：**选 → 递归 → 撤销**")

    add_code_box(
        s, 64, 158, 650,
        [
            "void dfs(int step)",
            "{",
            "    if (step > n)              // 1. 递归出口",
            "    {",
            "        // 处理找到的完整方案",
            "        return;",
            "    }",
            "    for (int i = 1; i <= n; i++)",
            "    {",
            "        if (vis[i]) continue;  // 跳过已选",
            "        vis[i] = true;         // 2. 选",
            "        path[step] = i;",
            "        dfs(step + 1);         // 3. 递归",
            "        vis[i] = false;        // 4. 撤销",
            "    }",
            "}",
        ],
        title="backtrack_template.cpp", hl_lines=[3, 11, 13, 14],
        size_px=14.4, line_h_px=23.2, head_h=28, pad_y=10,
    )

    # 右侧：流程图 + 不变量说明
    add_flow_node(s, 770, 166, 390, 74, "1. 做出选择", "标记 vis[i] = true，写入 path[step]", tone="sky", title_size=18, sub_size=14)
    add_arrow(s, 965, 240, 965, 276, color=T.PRIMARY, width_px=2.4)
    add_flow_node(s, 770, 278, 390, 74, "2. 递归深搜", "带着新状态进入下一层 dfs(step + 1)", tone="violet", title_size=18, sub_size=14)
    add_arrow(s, 965, 352, 965, 388, color=T.TONES["violet"]["strong"], width_px=2.4)
    add_flow_node(s, 770, 390, 390, 74, "3. 撤销现场", "恢复 vis[i] = false，把棋子拿回来！", tone="pink", title_size=18, sub_size=14)

    add_card(s, 744, 488, 472, 136, tone="amber", radius=14)
    add_text(s, 770, 504, 420, 28, "核心不变量：进出一致", size=17.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 770, 538, 420, 74, "每次 `dfs(step + 1)` 返回时，所有全局标记必须**恢复成调用前的原样**，否则兄弟分支会看到“脏数据”！", size=15.5, color=T.TEXT, line_spacing=1.45)

    add_footer(s, 4, TOTAL, LABEL)


def slide_05_three_models(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 三大枚举模型", "排列、组合、子集：一眼分清状态参数怎么设计")

    add_table(
        s, 64, 158, 1152, 276,
        headers=["模型", "顺序有影响吗？", "方案总数", "递归参数", "如何防重复？"],
        rows=[
            ["**排列 (Perm.)**", "有（`1 2 ≠ 2 1`）", "`n!`", "`dfs(step)`", "用 **`vis[]`** 标记\n每层仍从 `1` 枚举"],
            ["**组合 (Comb.)**", "无（`1 2 == 2 1`）", "`C(n, m)`", "`dfs(pos, cnt)`", "参数 **`pos` 递增**或\n枚举 `i = start..n`"],
            ["**子集 (Sub.)**", "无（选或不选）", "`2^{n}`", "`dfs(pos)`", "每个元素决定一次\n选 / 不选两条分支"],
        ],
        col_widths=[190, 210, 170, 210, 372],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet"],
    )

    add_code_box(
        s, 64, 460, 560,
        [
            "// 组合递增枚举：避免 {1,2} 与 {2,1} 重复",
            "for (int i = start; i <= n; i++)",
            "{",
            "    path[cnt + 1] = i;",
            "    dfs(i + 1, cnt + 1);",
            "}",
        ],
        title="comb_start_trick.cpp", hl_lines=[2, 5],
        size_px=14.2, line_h_px=21.2, head_h=26, pad_y=8, show_ln=False,
    )
    add_card(s, 656, 460, 560, 180, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 482, 504, 28, "复杂度快速警戒线", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 686, 520, 504, 108, [
        "排列 `n!`：`n ≤ 10`（`10! ≈ 3.6 × 10^{6}`）",
        "子集 / 组合 `2^{n}`：`n ≤ 20`（`2^{20} ≈ 10^{6}`）",
        "超过上限就必须**剪枝、折半或换 DP**！",
    ], size=15.8, bullet_color=T.TONES["amber"]["strong"], space_after=8)

    add_footer(s, 5, TOTAL, LABEL)


def slide_06_perm_tree(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 排列手推", "画出 `n = 3` 的完整全排列搜索树与访问顺序")

    add_card(s, 64, 152, 1152, 412, tone="white", radius=16, accent_top=T.PRIMARY)

    # 坐标设计：4 层（根 -> step=1 -> step=2 -> step=3/输出），右移避开左侧层级标签
    root = (684, 198)
    l1 = [(316, 290), (684, 290), (1052, 290)]
    l2 = [
        (224, 386), (408, 386),
        (592, 386), (776, 386),
        (960, 386), (1144, 386),
    ]
    l3 = [
        (224, 484), (408, 484),
        (592, 484), (776, 484),
        (960, 484), (1144, 484),
    ]

    # 先画连线（背景层）
    for p in l1:
        add_line(s, root[0], root[1], p[0], p[1], color="#B9D7FA", width_px=2.2)
    for i, parent in enumerate(l1):
        add_line(s, parent[0], parent[1], l2[2 * i][0], l2[2 * i][1], color="#B9D7FA", width_px=2.0)
        add_line(s, parent[0], parent[1], l2[2 * i + 1][0], l2[2 * i + 1][1], color="#B9D7FA", width_px=2.0)
    for p2, p3 in zip(l2, l3):
        add_line(s, p2[0], p2[1], p3[0], p3[1], color="#A7F3D0", width_px=2.2)

    # 再画节点（前景层）
    _draw_node(s, root[0], root[1], 21, "空", tone="slate", size=14)
    for p, lbl in zip(l1, ["1", "2", "3"]):
        _draw_node(s, p[0], p[1], 22, lbl, tone="sky", size=16)
    l2_lbls = ["12", "13", "21", "23", "31", "32"]
    for p, lbl in zip(l2, l2_lbls):
        _draw_node(s, p[0], p[1], 22, lbl, tone="violet", size=14.5)
    l3_lbls = ["1 2 3", "1 3 2", "2 1 3", "2 3 1", "3 1 2", "3 2 1"]
    for i, (p, lbl) in enumerate(zip(l3, l3_lbls)):
        add_rect(s, p[0] - 49, p[1] - 20, 98, 40, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=10)
        add_text(s, p[0] - 49, p[1] - 20, 98, 40, lbl, size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, p[0] - 49, p[1] + 24, 98, 22, f"第 {i + 1} 个", size=13.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 左侧层级标签（右边缘 152，与最左叶框 175 留出 23px 间距）
    for y_lbl, txt in [(198, "step=1"), (290, "step=2"), (386, "step=3"), (484, "step=4")]:
        add_chip(s, 76, y_lbl - 14, 76, 26, txt, tone="slate", size=13.5)

    add_callout(s, 64, 588, 1152, 62, "观察叶子顺序：`1 2 3 → 1 3 2 → 2 1 3 → ...` 因为每层从 `i = 1` 到 `n` 枚举，**天然严格按字典序输出！**", tone="sky", size=17)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_p1706_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 分析", "洛谷 P1706：全排列问题（`1 ≤ n ≤ 9`）")

    add_card(s, 64, 158, 560, 264, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 30, "题目要求", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 180, [
        "输入一个正整数 `n`（`1 ≤ n ≤ 9`）。",
        "按**字典序**输出 `1 ~ n` 的所有不重复全排列。",
        "**格式坑点**：每个数字占 **5 个场宽**（右对齐），用 `cout << setw(5) << path[i]`！",
    ], size=16.5, space_after=12)

    add_card(s, 656, 158, 560, 264, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 30, "规模评估与状态设计", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 226, 504, 180, [
        "`n = 9` 时共 `9! = 362880` 个排列，DFS 轻松秒过！",
        "`path[step]`：记录第 `step` 个位置放了哪个数字。",
        "`vis[i]`：记录数字 `i` 当前是否已经被使用。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 64, 446, 1152, 186, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 466, 1096, 26, "回溯瞬间：`1 2 3` 输出完毕，准备退回 `step = 2` 改选 `3`", size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 160, 534, ["1", "2", "3"],
        cell_w=86, cell_h=48, gap=12,
        indices=["path[1]", "path[2]", "path[3]"],
        tones=["sky", "amber", "slate"], size=20,
    )
    add_text(s, 470, 534, 180, 48, "撤销 `vis[3], vis[2]`\n→ 改选 `i = 3`", size=14.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)
    add_arrow(s, 660, 558, 720, 558, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_array_strip(
        s, 742, 534, ["1", "3", "2"],
        cell_w=86, cell_h=48, gap=12,
        indices=["path[1]", "path[2]", "path[3]"],
        tones=["sky", "mint", "mint"], size=20,
    )
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p1706_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P1706：全排列问题 完整 C++17 代码")

    add_code_box(
        s, 64, 150, 560, P1706_CODE[:16],
        title="p1706_part1.cpp", hl_lines=[6, 8, 11],
        size_px=14.0, line_h_px=22.4, head_h=28, pad_y=10,
    )
    add_code_box(
        s, 648, 150, 568, P1706_CODE[16:],
        title="p1706_part2.cpp", hl_lines=[1, 3, 4, 5, 6],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=10, start_ln=17,
    )

    add_callout(s, 64, 588, 1152, 62, "千万别漏第 22 行 **`vis[i] = false;`** ！同时注意 `setw(5)` 只对紧跟的下一个输出有效，必须放在 `for` 循环内部。", tone="amber", size=16.5)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_comb_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合直觉", "从“选顺序”到“只选集合”：如何消灭重复组合？")

    add_card(s, 64, 162, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 188, 500, 30, "错误写法：还用排列的 `vis[]`", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 94, 232, 500,
        [
            "for (int i = 1; i <= n; i++)",
            "{",
            "    if (vis[i]) continue;",
            "    // 会先后得到 {1,2} 和 {2,1}!",
            "    dfs(cnt + 1);",
            "}",
        ],
        title="wrong_comb.cpp", hl_lines=[1, 4],
        size_px=14.2, line_h_px=22.4, head_h=28, pad_y=8, show_ln=False,
    )
    add_text(s, 94, 412, 500, 28, "每个 `k` 元组合会被重复算 `k!` 遍！", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 656, 162, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 188, 500, 30, "正确写法：强制下标只往右走！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 232, 500,
        [
            "// 对第 pos 个数只有两种决定:",
            "// 1) 选 a[pos] -> cnt + 1",
            "dfs(pos + 1, cnt + 1, sum + a[pos]);",
            "// 2) 不选 a[pos] -> cnt 不变",
            "dfs(pos + 1, cnt, sum);",
        ],
        title="right_comb.cpp", hl_lines=[3, 5],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=8, show_ln=False,
    )
    add_text(s, 686, 412, 500, 28, "参数传值不改全局，连撤销都不用写！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 488, 1152, 126, "核心技巧：**强制规定“只能按编号从小到大挑”！**\n同一组元素只有唯一一条升序排列的方式（如 `{1, 2, 4}`），因此 `C(n, k)` 个组合**每个恰好被搜到一次**！", tone="sky", size=17.5)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_p1036_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 分析", "洛谷 P1036：选数（组合 DFS + 素数判定）")

    add_card(s, 64, 158, 560, 250, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 30, "题目要求（`1 ≤ k < n ≤ 20`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 166, [
        "给定 `n` 个整数 `a[1..n]`（单个 `≤ 5 × 10^{6}`）。",
        "从中任选 **`k`** 个相加，求**和为素数**的选法有多少种。",
        "规模：`C(20, 10) = 184756`，加上剩余不够就剪枝，极快！",
    ], size=16.2, space_after=10)

    add_card(s, 656, 158, 560, 250, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 182, 504, 30, "核心状态：`dfs(pos, cnt, sum)`", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 224, 504, 166, [
        "`pos`：当前考虑第几个数（`1 ~ n`）。",
        "`cnt`：已经选了几个数（目标 `cnt == k`）。",
        "`sum`：已选数的和（达标时调用 `isPrime(sum)`）。",
    ], size=16.2, space_after=10)

    add_table(
        s, 64, 434, 1152, 200,
        headers=["样例：`n=4, k=3`, `a=[3, 7, 12, 19]`", "选中的 3 个数", "元素和 `sum`", "是否素数？"],
        rows=[
            ["组合 1", "`3 + 7 + 12`", "`22`", "否（`2 × 11`）"],
            ["组合 2", "`3 + 7 + 19`", "**`29`**", "**是！（`ans = 1`）**"],
            ["组合 3", "`3 + 12 + 19`", "`34`", "否（`2 × 17`）"],
            ["组合 4", "`7 + 12 + 19`", "`38`", "否（`2 × 19`）"],
        ],
        col_widths=[360, 260, 220, 312],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None, None],
    )
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p1036_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1036：选数 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, P1036_CODE[:19],
        title="p1036_part1.cpp", hl_lines=[8, 10, 15, 17],
        size_px=14.0, line_h_px=19.6, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1036_CODE[19:],
        title="p1036_part2.cpp", hl_lines=[4, 5, 8, 9],
        size_px=14.0, line_h_px=19.6, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 588, 1152, 62, "细节亮点：第 10 行写 **`i <= x / i`** 防止 `i * i` 溢出；第 23 行 **`cnt + (n - pos + 1) < k`** 剩余不够直接剪枝！", tone="mint", size=16.5)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_subset_model(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 子集生成", "“选 or 不选”二叉树：轻松枚举全部 `2^{n}` 个子集")

    add_code_box(
        s, 64, 158, 560,
        [
            "int chosen[Maxn + 5];",
            "void dfs(int pos, int len)",
            "{",
            "    if (pos > n)",
            "    {",
            "        // 输出 chosen[1..len]",
            "        return;",
            "    }",
            "    // 分支 1: 不选 a[pos]",
            "    dfs(pos + 1, len);",
            "    // 分支 2: 选 a[pos]",
            "    chosen[len + 1] = a[pos];",
            "    dfs(pos + 1, len + 1);",
            "}",
        ],
        title="subset_dfs.cpp", hl_lines=[4, 10, 12, 13],
        size_px=14.2, line_h_px=22.4, head_h=28, pad_y=10,
    )

    add_card(s, 656, 158, 560, 390, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 686, 182, 500, 28, "以 `a = [1, 2, 3]` 为例的全部 `2^{3} = 8` 个子集", size=17, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_table(
        s, 686, 224, 500, 294,
        headers=["决策串", "选出的子集", "对应二进制 (第3讲)"],
        rows=[
            ["不 不 不", "`{ }`（空集）", "`000`"],
            ["不 不 选", "`{ 3 }`", "`001`"],
            ["不 选 不", "`{ 2 }`", "`010`"],
            ["不 选 选", "`{ 2, 3 }`", "`011`"],
            ["选 不 不", "`{ 1 }`", "`100`"],
            ["选 不 选", "`{ 1, 3 }`", "`101`"],
            ["选 选 不", "`{ 1, 2 }`", "`110`"],
            ["选 选 选", "`{ 1, 2, 3 }`", "`111`"],
        ],
        col_widths=[140, 180, 180],
        header_size=14.5, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_callout(s, 64, 580, 1152, 68, "知识联动：子集 DFS（递归树 `2^{n}`）与第 3 讲的**二进制状压枚举 `0 ~ 2^{n}-1`** 一一对应！选哪种顺手就用哪种。", tone="sky", size=17)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_grid_flood_fill(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 网格 DFS", "二维连通块染色（Flood Fill）：用方向数组优雅走八方")

    add_card(s, 64, 156, 480, 396, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 178, 432, 26, "中心 `(x, y)` 周围 8 个方向的偏移 `(dx, dy)`", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    grid_vals = [
        ["-1,-1", "-1,0", "-1,+1"],
        ["0,-1", "x,y", "0,+1"],
        ["+1,-1", "+1,0", "+1,+1"],
    ]
    hl = {
        (1, 1): "sky",
        (0, 1): "mint", (2, 1): "mint", (1, 0): "mint", (1, 2): "mint",
        (0, 0): "amber", (0, 2): "amber", (2, 0): "amber", (2, 2): "amber",
    }
    add_grid(s, 181, 218, grid_vals, cell_size=78, gap=6, highlights=hl, font_size=15)
    add_text(s, 84, 496, 440, 34, "绿色：4 方向（上下左右） · 绿+黄：8 方向（含斜角）", size=13.8, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_code_box(
        s, 572, 156, 644,
        [
            "int dx[4] = {-1, 1, 0, 0};     // 上下左右",
            "int dy[4] = {0, 0, -1, 1};",
            "void dfs(int x, int y)",
            "{",
            "    vis[x][y] = true;          // 染色后不再撤销!",
            "    for (int d = 0; d < 4; d++)",
            "    {",
            "        int nx = x + dx[d], ny = y + dy[d];",
            "        if (nx < 1 || nx > n || ny < 1 || ny > m)",
            "            continue;          // 越界先判!",
            "        if (!vis[nx][ny] && g[nx][ny] == '#')",
            "            dfs(nx, ny);",
            "    }",
            "}",
        ],
        title="flood_fill_template.cpp", hl_lines=[5, 8, 9],
        size_px=14.0, line_h_px=23.2, head_h=28, pad_y=10,
    )

    add_callout(s, 64, 582, 1152, 66, "超级关键区别：**求连通块时绝对不要撤销 `vis[x][y]`！** 每个格子只染一次色，总时间严格是 **`O(nm)`**！", tone="pink", size=17)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_p1596_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 分析", "洛谷 P1596：Lake Counting S（8 连通水洼计数）")

    add_card(s, 64, 156, 560, 396, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 30, "题目描述（`N, M ≤ 100`）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 290, [
        "给出 `n × m` 的地图，`'W'` 表示积水，`'.'` 表示干地。",
        "只要两格积水在**八个方向（含对角线）**相邻，就属于同一个水洼。",
        "求地图上一共有**多少个独立的水洼**。",
        "思路：双层循环扫描每个格子，每遇到一个未访问的 `'W'`，就 **`ans++`** 并触发 `dfs(i, j)` 把整片水洼全部抹成 `'.'`！",
    ], size=16.5, space_after=14)

    add_card(s, 656, 156, 560, 396, tone="white", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 684, 180, 504, 28, "示例 `4 × 6` 网格：共染色出 **4** 个水洼", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    sample_grid = [
        ["W", ".", ".", ".", "W", "W"],
        [".", "W", ".", ".", ".", "W"],
        [".", ".", ".", "W", ".", "."],
        [".", "W", ".", ".", ".", "."],
    ]
    hl = {
        (0, 0): "sky", (1, 1): "sky",
        (0, 4): "mint", (0, 5): "mint", (1, 5): "mint", (2, 3): "amber",
        (3, 1): "violet",
    }
    # 注意 (2,3) 与 (1,5) 不八连通；(0,0) 与 (1,1) 对角线连通!
    hl[(2, 3)] = "violet"
    hl[(3, 1)] = "amber"
    add_grid(s, 730, 216, sample_grid, cell_size=56, gap=6, highlights=hl, row_labels=["1", "2", "3", "4"], col_labels=["1", "2", "3", "4", "5", "6"], font_size=19)
    add_text(s, 684, 508, 504, 30, "蓝=水洼1  ·  绿=水洼2  ·  紫=水洼3  ·  黄=水洼4", size=14.2, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    add_callout(s, 64, 580, 1152, 68, "检查上面网格：`(1,1)` 和 `(2,2)` **斜对角相连**，算同一个水洼；共蓝、绿、紫、黄 **4** 个水洼！", tone="sky", size=16.8)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_p1596_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码", "洛谷 P1596：Lake Counting S 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, P1596_CODE[:19],
        title="p1596_part1.cpp", hl_lines=[6, 7, 10, 15, 17],
        size_px=14.0, line_h_px=19.6, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1596_CODE[19:],
        title="p1596_part2.cpp", hl_lines=[10, 12, 13],
        size_px=14.0, line_h_px=20.6, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 588, 1152, 62, "直接把 **`g[x][y] = '.'`** 省掉了 `vis[][]` 数组！时间复杂度 **`O(nm)`**，`100 × 100 = 10^{4}` 格，递归栈深完全安全。", tone="mint", size=16.5)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_pruning_feasibility(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 搜索剪枝（一）", "可行性剪枝：一刀剪掉注定无解的整棵子树！")

    add_card(s, 64, 156, 540, 396, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 90, 178, 488, 28, "越靠近树根剪一刀，砍掉的节点越多！", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 画一棵带剪枝标记的树（先边后点）
    rt = (334, 240)
    a1, a2 = (204, 326), (464, 326)
    b1, b2 = (144, 418), (264, 418)
    b3, b4 = (404, 418), (524, 418)
    add_line(s, rt[0], rt[1], a1[0], a1[1], color=T.PRIMARY, width_px=2.4)
    add_line(s, rt[0], rt[1], a2[0], a2[1], color=T.TONES["pink"]["strong"], width_px=2.4, dash=True)
    add_line(s, a1[0], a1[1], b1[0], b1[1], color="#B9D7FA", width_px=2.0)
    add_line(s, a1[0], a1[1], b2[0], b2[1], color="#B9D7FA", width_px=2.0)
    add_line(s, a2[0], a2[1], b3[0], b3[1], color="#F5B7D2", width_px=1.8, dash=True)
    add_line(s, a2[0], a2[1], b4[0], b4[1], color="#F5B7D2", width_px=1.8, dash=True)

    _draw_node(s, rt[0], rt[1], 22, "根", tone="sky", size=14.5)
    _draw_node(s, a1[0], a1[1], 24, "合法", tone="mint", size=14)
    _draw_node(s, a2[0], a2[1], 24, "剪枝", tone="pink", size=14)
    _draw_node(s, b1[0], b1[1], 22, "解1", tone="sky", size=14)
    _draw_node(s, b2[0], b2[1], 22, "解2", tone="sky", size=14)
    _draw_node(s, b3[0], b3[1], 20, "×", tone="slate", size=15)
    _draw_node(s, b4[0], b4[1], 20, "×", tone="slate", size=15)

    # 剪刀横线视觉提醒（在节点上方）
    add_text(s, 90, 476, 488, 52, "在“剪枝”节点处发现“怎么选都不可能凑够”\n→ **直接 `return;`**，下面整片子树压根不进！", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_card(s, 632, 156, 584, 396, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 660, 182, 528, 30, "三种最立竿见影的可行性剪枝", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 660, 224, 528,
        [
            "// 1. 剩余元素全选都不够 k 个 (P1036)",
            "if (cnt + (n - pos + 1) < k) return;",
            "",
            "// 2. 当前和已超过目标 (全为正数时)",
            "if (sum > target) return;",
            "",
            "// 3. 排序技巧: 从大到小试, 更早超界!",
            "sort(a + 1, a + n + 1, greater<int>());",
        ],
        title="feasibility_prune.cpp", hl_lines=[2, 5, 8],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 660, 484, 528, 48, "口诀：**上界不够就剪、下界超了就剪、先试大数早撞墙！**", size=15.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 580, 1152, 68, "写剪枝第一铁律：**绝对不能把合法解误剪掉！**（例如有负数时，不能写 `if (sum > target) return;`）", tone="amber", size=17)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_pruning_opt(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 搜索剪枝（二）", "最优性剪枝、排除等效冗余与记忆化预告")

    cards = [
        ("01", "最优性剪枝", "求最小值时，维护全局最优 **`best`**；\n一旦 **`cur >= best`**，后面只会更大或相等，\n立刻 `return;`！", "mint", 64, 158),
        ("02", "排除等效冗余", "如选数顺序无关就强制递增；\n有重复元素先排序，跳过同层重复项：\n`if (i > start && a[i] == a[i-1])`", "violet", 460, 158),
        ("03", "记忆化搜索预告", "如果同一个状态 `(pos, sum)` 被反复计算，\n用数组 **`memo[pos][sum]`** 存下答案！\n→ 从指数级直接进化成 **DP**！", "sky", 856, 158),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 360, 260, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 22, 316, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 24, y + 76, 312, 162, desc, size=14.8, color=T.TEXT_SUB, line_spacing=1.55)

    add_table(
        s, 64, 444, 1152, 198,
        headers=["问题特征", "典型数据范围", "首选做法", "常见剪枝/优化"],
        rows=[
            ["全排列枚举", "`n ≤ 10`", "回溯 `dfs(step)` + `vis[]`", "提前判合法、尽早 return"],
            ["子集 / 组合选取", "`n ≤ 20`", "选/不选 `dfs(pos, cnt)`", "剩余个数剪枝、降序排序"],
            ["网格连通块统计", "`n, m ≤ 1000`", "Flood Fill DFS（无撤销）", "注意栈深，太大换 BFS"],
        ],
        col_widths=[240, 210, 352, 350],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet"],
    )
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "DFS 回溯与剪枝最常见的 6 个低级 Bug")

    pitfalls = [
        ("1", "回溯忘记撤销", "`vis[i] = true` 后递归回来忘了 `vis[i] = false`，导致方案严重漏解！", "pink"),
        ("2", "连通块误加撤销", "P1596 若把 `g[x][y]` 还原成 `'W'`，立刻从 `O(nm)` 爆炸成死循环或 TLE。", "amber"),
        ("3", "网格越界判晚了", "必须先判 **`nx < 1 || nx > n || ny < 1 || ny > m`**，再读 `g[nx][ny]`！", "pink"),
        ("4", "8 方向写成 4 方向", "湖泊计数题含斜角相邻，漏写 4 个对角偏移直接 WA。", "amber"),
        ("5", "`isPrime(1)` 判错", "素数定义要求 `x >= 2`，且循环写 `i <= x / i` 防止 `i × i` 爆 `int`。", "violet"),
        ("6", "有负数仍超界剪枝", "只有在全为非负数时，才能安全写 `if (sum > target) return;`！", "sky"),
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
    add_header(s, "10 · 本讲总结", "一页回顾 DFS 回溯与剪枝 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲三大核心模板速查", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**排列回溯**：`vis[]` 标记 + 选/递归/撤销（`O(n!)`）。",
        "**组合/子集**：传 `pos` 只往右走，自然去重（`O(2^{n})`）。",
        "**网格连通块**：`dx[], dy[]` 染色**不撤销**（`O(nm)`）。",
        "**剪枝铁律**：可行性剪枝 + 最优性剪枝 + 排序提前撞墙。",
    ], size=16.8, space_after=16)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 17 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1706", "全排列问题", "回溯三步法 + `setw(5)`"],
            ["P1157", "组合的输出", "`start` 递增组合模板"],
            ["P1036", "选数", "组合 DFS + 素数 + 剪枝"],
            ["P1596", "Lake Counting S", "8 方向 Flood Fill"],
            ["P1605", "迷宫", "障碍物回溯求方案数"],
        ],
        col_widths=[96, 200, 208],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲（第 18 讲）：**BFS 广度优先搜索**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "DFS 求的是“所有方案 / 能否到达 / 连通块”；想求**最少步数 / 最短路径**，马上来看下一讲 BFS！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_search_tree,
        slide_04_three_steps,
        slide_05_three_models,
        slide_06_perm_tree,
        slide_07_p1706_intro,
        slide_08_p1706_code,
        slide_09_comb_intuition,
        slide_10_p1036_intro,
        slide_11_p1036_code,
        slide_12_subset_model,
        slide_13_grid_flood_fill,
        slide_14_p1596_intro,
        slide_15_p1596_code,
        slide_16_pruning_feasibility,
        slide_17_pruning_opt,
        slide_18_pitfalls,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
