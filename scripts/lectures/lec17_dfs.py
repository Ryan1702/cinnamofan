"""生成第 17 讲 PPTX：DFS 回溯与搜索剪枝（CinnamoFan 天空浅蓝白主题，37 页）."""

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

TOTAL = 37
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 17 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "17-DFS回溯与搜索剪枝.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片分栏展示 + 独立提取编译自测）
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


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


def _draw_node(s, cx, cy, r, label, tone="sky", size=17, code=True):
    tn = T.TONES[tone]
    add_circle(s, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.2)
    add_text(
        s, cx - r, cy - r, 2 * r, 2 * r, label,
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE if code else T.F_CN,
        line_spacing=1.0,
    )


def _draw_pitfall_card(s, x, y, w, h, badge, title, tone, cause, wrong, right, rule):
    """结构化四段式避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    tn = T.TONES[tone]
    add_card(s, x, y, w, h, tone="white", radius=16, accent_top=tn["strong"])
    add_badge_title_row(s, x + 24, y + 18, w - 48, badge, title, tone=tone, r=19, num_size=17, title_size=23)

    bands = [
        ("触发原因", cause, "slate", 82),
        ("错误写法", wrong, "pink", 104),
        ("正确写法", right, "mint", 104),
        ("自检口诀", rule, "amber", 82),
    ]
    cy = y + 72
    gap = 12
    for lbl, body, btone, bh in bands:
        btn = T.TONES[btone]
        add_rect(s, x + 22, cy, w - 44, bh, fill=btn["fill"], border=btn["border"], border_w=1.2, radius=10)
        add_rect(s, x + 22, cy + 8, 5, bh - 16, fill=btn["strong"], border=None, radius=2.5)
        add_text(
            s, x + 40, cy + 6, 112, bh - 12, lbl,
            size=18.5, color=btn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, x + 158, cy + 8, w - 196, bh - 16, body,
            size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
            latin_family=T.F_CN, code_color=btn["text"],
        )
        cy += bh + gap


def _draw_side_card(s, x, y, w, h, badge, title, tone, items, bullet_size=19.5, space_after=10):
    tn = T.TONES[tone]
    add_card(s, x, y, w, h, tone="white", radius=16, accent_left=tn["strong"])
    add_badge_title_row(s, x + 22, y + 18, w - 40, badge, title, tone=tone, r=18, num_size=16.5, title_size=22.5)
    add_bullets(
        s, x + 24, y + 66, w - 44, h - 78, items,
        size=bullet_size, bullet_color=tn["strong"], space_after=space_after, line_spacing=1.34,
    )


# =====================================================================
# Slide 01: 封面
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 17 讲", tone="sky", size=17)

    add_text(s, 72, 198, 640, 146, "DFS 回溯\n与搜索剪枝", size=56, color=T.TEXT, bold=True, line_spacing=1.20)
    add_text(s, 72, 368, 620, 34, "Depth-First Search, Backtracking & Pruning", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 610, 74,
        "一条路走到底，撞墙就回头；\n掌握“选 → 递归 → 撤销”，系统枚举整棵搜索树！",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.5,
    )

    add_chip(s, 72, 542, 174, 42, "排列组合子集", tone="sky", size=17)
    add_chip(s, 260, 542, 160, 42, "网格连通块", tone="mint", size=17)
    add_chip(s, 434, 542, 144, 42, "搜索剪枝", tone="violet", size=17)

    add_text(s, 72, 644, 620, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：迷你搜索树（严格先边后点）
    add_card(s, 738, 128, 478, 472, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 154, 422, 34, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    root = (977, 232)
    l1 = [(852, 320), (977, 320), (1102, 320)]
    l2 = [(808, 410), (896, 410), (977, 410), (1102, 410)]
    for p in l1:
        add_line(s, root[0], root[1], p[0], p[1], color="#B9D7FA", width_px=2.4)
    add_line(s, l1[0][0], l1[0][1], l2[0][0], l2[0][1], color=T.PRIMARY, width_px=3.0)
    add_line(s, l1[0][0], l1[0][1], l2[1][0], l2[1][1], color="#B9D7FA", width_px=2.2)
    add_line(s, l1[1][0], l1[1][1], l2[2][0], l2[2][1], color="#B9D7FA", width_px=2.2)
    add_line(s, l1[2][0], l1[2][1], l2[3][0], l2[3][1], color="#F5B7D2", width_px=2.4, dash=True)

    _draw_node(s, root[0], root[1], 24, "空", tone="sky", size=17, code=False)
    _draw_node(s, l1[0][0], l1[0][1], 23, "1", tone="sky", size=18)
    _draw_node(s, l1[1][0], l1[1][1], 23, "2", tone="violet", size=18)
    _draw_node(s, l1[2][0], l1[2][1], 23, "3", tone="pink", size=18)
    _draw_node(s, l2[0][0], l2[0][1], 22, "12", tone="mint", size=16.5)
    _draw_node(s, l2[1][0], l2[1][1], 22, "13", tone="sky", size=16.5)
    _draw_node(s, l2[2][0], l2[2][1], 22, "21", tone="violet", size=16.5)
    _draw_node(s, l2[3][0], l2[3][1], 22, "×", tone="pink", size=18, code=False)

    add_text(s, 764, 448, 426, 34, "选 → 递归 → 撤销，**剪掉无解子树！**", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 774, 492, 406, 44, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.2, radius=10)
    add_text(s, 788, 492, 378, 44, "状态不重不漏  ·  回溯还原现场", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 782, 548, 390, 38, "洛谷 P1706 · P1036 · P1596", tone="amber", size=16.5)


# =====================================================================
# Slide 02: 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "搜索树与回溯铁律", "把暴力枚举画成一棵树，\n吃透“选 → 递归 → 撤销”恢复现场。", "sky", 64, 154),
        ("02", "排列 · 组合 · 子集", "对比三大枚举模型与状态参数，\n拿下 P1706 全排列与 P1036 选数。", "violet", 656, 154),
        ("03", "去重剪枝与网格搜索", "掌握重复元素排序去重铁律，\n用方向数组秒解 P1596 湖泊计数。", "mint", 64, 360),
        ("04", "剪枝四大心法与避坑", "可行性 · 最优性 · 顺序 · 记忆化，\n配齐四段式避坑自检卡。", "amber", 656, 360),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 28, y + 26, 504, num, title, tone=tone, r=20, num_size=18, title_size=24)
        add_text(s, x + 82, y + 86, 446, 76, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.45)

    add_callout(
        s, 64, 570, 1152, 76,
        "本讲开启**搜索专题**：先用 DFS 搞定“遍历所有方案与连通块”，下一讲用 BFS 征服“最少步数最短路”！",
        tone="sky", size=20.5,
    )
    _ftr(s, 2)


# =====================================================================
# Slide 03: 为什么需要 DFS
# =====================================================================
def slide_03_why_dfs(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心直觉", "为什么 for 循环不够用？必须请出 DFS")

    add_card(s, 64, 154, 560, 392, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 180, 504, "×", "多层 for 循环的死穴", tone="pink", r=19, num_size=18, title_size=23.5)
    add_code_box(
        s, 92, 238, 504,
        [
            "// 只能写死 k = 3 层!",
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 1; j <= n; j++)",
            "        for (int k = 1; k <= n; k++)",
            "            if (i != j && j != k)",
            "                ...",
        ],
        title="fixed_loops.cpp", hl_lines=[1],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 92, 468, 504, 58,
        "题目输入 `k`（可能 3，也可能 9），\n**无法根据变量动态写出 `k` 层循环！**",
        size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.35,
    )

    add_card(s, 656, 154, 560, 392, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 180, 504, "√", "DFS 递归：动态控制层数", tone="mint", r=19, num_size=18, title_size=23.5)
    add_code_box(
        s, 684, 238, 504,
        [
            "// 一份代码，自动嵌套任意 k 层!",
            "void dfs(int step)",
            "{",
            "    if (step > k) return;",
            "    for (int i = 1; i <= n; i++)",
            "        dfs(step + 1);",
            "}",
        ],
        title="dynamic_dfs.cpp", hl_lines=[4, 6],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 684, 488, 504, 42,
        "`step` 从 `1` 走到 `k`，**想开几层就开几层！**",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 574, 1152, 72,
        "一句话理解：DFS 就是**把层数由输入决定的多重 for 循环，用递归函数优雅写出来**！",
        tone="sky", size=21,
    )
    _ftr(s, 3)


# =====================================================================
# Slide 04: 搜索树直觉
# =====================================================================
def slide_04_search_tree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心直觉", "DFS 的本质：在搜索树上走到底再回头")

    # 左侧：3 层搜索树（严格先边后点）
    add_card(s, 64, 152, 624, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 84, 172, 584, 30, "决策过程展开就是一棵搜索树（选 2 个数）", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    r_pt = (376, 246)
    c_pts = [(186, 348), (376, 348), (566, 348)]
    gc_pts = [(128, 456), (244, 456), (318, 456), (434, 456), (508, 456), (624, 456)]
    for p in c_pts:
        add_line(s, r_pt[0], r_pt[1], p[0], p[1], color="#B9D7FA", width_px=2.2)
    for i, parent in enumerate(c_pts):
        add_line(s, parent[0], parent[1], gc_pts[2 * i][0], gc_pts[2 * i][1], color="#B9D7FA", width_px=2.0)
        add_line(s, parent[0], parent[1], gc_pts[2 * i + 1][0], gc_pts[2 * i + 1][1], color="#B9D7FA", width_px=2.0)

    # 突出最左侧深搜路径
    add_line(s, r_pt[0], r_pt[1], c_pts[0][0], c_pts[0][1], color=T.PRIMARY, width_px=3.6)
    add_line(s, c_pts[0][0], c_pts[0][1], gc_pts[0][0], gc_pts[0][1], color=T.TONES["mint"]["strong"], width_px=3.6)

    _draw_node(s, r_pt[0], r_pt[1], 25, "根", tone="sky", size=17.5, code=False)
    for p, lbl in zip(c_pts, ["选1", "选2", "选3"]):
        _draw_node(s, p[0], p[1], 27, lbl, tone="sky" if lbl == "选1" else "violet", size=16.5, code=False)
    for i, (p, lbl) in enumerate(zip(gc_pts, ["12", "13", "21", "23", "31", "32"])):
        _draw_node(s, p[0], p[1], 23, lbl, tone="mint" if i == 0 else "slate", size=16.5)

    add_text(
        s, 84, 502, 584, 38,
        "走到 `12` → 记录答案 → 退回 `选1` → 再走 `13`",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 右侧：搜索树三要素
    add_card(s, 714, 152, 502, 404, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 742, 178, 446, 34, "搜索树四要素对应", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 742, 228, 446, 308, [
        "**节点**：当前状态（第 `step` 位与已选）。",
        "**树边**：做一次合法选择（填入数字 `i`）。",
        "**叶子**：所有位置填满，产出完整方案。",
        "**调用栈**：系统自动记住来路，无需手写栈。",
    ], size=20, space_after=16, line_spacing=1.38)

    add_callout(
        s, 64, 580, 1152, 68,
        "类比走迷宫：DFS 就是“右手扶墙一路走到死胡同，再退回上一个岔路口换一条路继续试”！",
        tone="mint", size=20.5,
    )
    _ftr(s, 4)


# =====================================================================
# Slide 05: 递归调用栈轨迹
# =====================================================================
def slide_05_call_stack(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心直觉", "跟着调用栈看 DFS：深入与回退全过程")

    # 顶部 5 帧横排流程（展示 1→2→回退→3 的关键时刻）
    steps = [
        ("时刻 1", "dfs(1)", "选 1", "sky", "vis={1}"),
        ("时刻 2", "dfs(2)", "选 2", "violet", "vis={1,2}"),
        ("时刻 3", "dfs(3)", "输出 12", "mint", "触底 return"),
        ("时刻 4", "回到 dfs(2)", "撤销 2", "pink", "vis={1}"),
        ("时刻 5", "dfs(2)", "改选 3", "amber", "vis={1,3}"),
    ]
    cw, gap = 212, 23
    x0 = 64
    for i, (tag, fn, act, tone, state) in enumerate(steps):
        cx = x0 + i * (cw + gap)
        tn = T.TONES[tone]
        add_card(s, cx, 160, cw, 224, tone="white", radius=16, accent_top=tn["strong"])
        add_chip(s, cx + 38, 178, cw - 76, 32, tag, tone=tone, size=16.5)
        add_text(s, cx + 10, 224, cw - 20, 36, fn, size=20, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_rect(s, cx + 18, 272, cw - 36, 44, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_text(s, cx + 18, 272, cw - 36, 44, act, size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, cx + 10, 330, cw - 20, 32, state, size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        if i < len(steps) - 1:
            add_arrow(s, cx + cw + 2, 272, cx + cw + gap - 2, 272, color=T.PRIMARY, width_px=2.8)

    # 下方两个平衡解读卡
    _draw_side_card(
        s, 64, 412, 560, 226, "1", "向下深入（压栈）", "sky",
        [
            "每调用 `dfs(step + 1)`，当前 `i` 自动压栈保存。",
            "局部变量互不干扰，返回后循环自动从 **`i + 1`** 继续！",
        ],
        bullet_size=20, space_after=14,
    )
    _draw_side_card(
        s, 656, 412, 560, 226, "2", "向上回退（弹栈）", "pink",
        [
            "遇到 `return;` 或跑完循环，自动退回上一层。",
            "全局数组 **`vis[]` 不会自动回滚**，必须手写撤销代码！",
        ],
        bullet_size=20, space_after=14,
    )
    _ftr(s, 5)


# =====================================================================
# Slide 06: 回溯三步铁律
# =====================================================================
def slide_06_three_steps(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 万能骨架", "回溯 DFS 三步铁律：选 → 递归 → 撤销")

    add_code_box(
        s, 64, 152, 686,
        [
            "void dfs(int step)",
            "{",
            "    if (step > n)          // 递归出口",
            "    {",
            "        // 处理找到的完整方案",
            "        return;",
            "    }",
            "    for (int i = 1; i <= n; i++)",
            "    {",
            "        if (vis[i]) continue;",
            "        vis[i] = true;     // 1. 选",
            "        path[step] = i;",
            "        dfs(step + 1);     // 2. 递归",
            "        vis[i] = false;    // 3. 撤销",
            "    }",
            "}",
        ],
        title="backtrack_template.cpp", hl_lines=[3, 11, 13, 14],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, title_size=15.5,
    )

    # 右侧：竖向三步流程图 + 核心不变量卡
    add_flow_node(s, 780, 154, 436, 86, "1. 做出选择", "标记 vis[i] = true，写入 path[step]", tone="sky", title_size=22, sub_size=16.5)
    add_arrow(s, 998, 240, 998, 274, color=T.PRIMARY, width_px=2.8)
    add_flow_node(s, 780, 276, 436, 86, "2. 递归深搜", "带着新状态进入下一层 dfs(step + 1)", tone="violet", title_size=22, sub_size=16.5)
    add_arrow(s, 998, 362, 998, 396, color=T.TONES["violet"]["strong"], width_px=2.8)
    add_flow_node(s, 780, 398, 436, 86, "3. 撤销现场", "恢复 vis[i] = false，拿回棋子", tone="pink", title_size=22, sub_size=16.5)

    add_card(s, 780, 504, 436, 142, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 808, 520, 384, 32, "核心不变量：进出一致", size=22, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 808, 558, 384, 74,
        "每次 `dfs(step + 1)` 返回时，所有全局状态必须**恢复成调用前的原样**！",
        size=18.5, color=T.TEXT, line_spacing=1.35,
    )
    _ftr(s, 6)


# =====================================================================
# Slide 07: 恢复现场深度解析
# =====================================================================
def slide_07_restore_state(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 万能骨架", "为什么必须恢复现场？脏数据后果演示")

    # 左：忘记撤销
    add_card(s, 64, 154, 560, 404, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 178, 504, "×", "忘记写 vis[i] = false", tone="pink", r=19, num_size=18, title_size=23.5)
    add_text(s, 92, 232, 504, 32, "输出 `1 2 3` 并退回 `step = 1` 后：", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 92, 314, ["true", "true", "true"],
        cell_w=130, cell_h=56, gap=24,
        indices=["vis[1]", "vis[2]", "vis[3]"],
        tones=["pink", "pink", "pink"], size=20, index_size=16.5, center_in=(92, 504),
    )
    add_bullets(s, 92, 400, 504, 138, [
        "准备试 `i = 2` 和 `i = 3`，却发现**全是 `true`**！",
        "后面整片搜索树被直接跳过，最终只输出 1 个解！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    # 右：正确撤销
    add_card(s, 656, 154, 560, 404, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 178, 504, "√", "正确执行 vis[i] = false", tone="mint", r=19, num_size=18, title_size=23.5)
    add_text(s, 684, 232, 504, 32, "输出 `1 2 3` 并退回 `step = 1` 后：", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 684, 314, ["false", "false", "false"],
        cell_w=130, cell_h=56, gap=24,
        indices=["vis[1]", "vis[2]", "vis[3]"],
        tones=["mint", "mint", "mint"], size=20, index_size=16.5, center_in=(684, 504),
    )
    add_bullets(s, 684, 400, 504, 138, [
        "每个节点离开时把借走的棋子**原样放回盘里**。",
        "`i = 2`、`i = 3` 看到的都是干净现场，**6 个全齐**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(
        s, 64, 582, 1152, 66,
        "小技巧：`path[step] = i` 下次会被直接覆盖，**不用撤销**；但 `vis[i]`、`sum` 等共用状态必须成对恢复！",
        tone="amber", size=20,
    )
    _ftr(s, 7)


# =====================================================================
# Slide 08: 三大枚举模型对比表
# =====================================================================
def slide_08_three_models(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 三大枚举模型", "排列、组合、子集：一张表分清三大模型")

    add_table(
        s, 64, 154, 1152, 268,
        headers=["模型", "顺序影响", "方案总数", "递归参数", "如何防重复"],
        rows=[
            ["**排列**", "有（`1 2 ≠ 2 1`）", "`n!`", "`dfs(step)`", "用 `vis[]`，每层从 `1` 试"],
            ["**组合**", "无（`1 2 == 2 1`）", "`C(n, m)`", "`dfs(start, cnt)`", "下标递增，只往右选"],
            ["**子集**", "无（选或不选）", "`2^{n}`", "`dfs(pos)`", "每人决定一次选/不选"],
        ],
        col_widths=[160, 240, 170, 232, 350],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet"],
    )

    _draw_side_card(
        s, 64, 448, 560, 194, "1", "复杂度红线速记", "amber",
        [
            "**排列 `n!`**：`n ≤ 10`（`10!` 约 `3.6 × 10^{6}`）",
            "**子集 / 组合 `2^{n}`**：`n ≤ 20`（`2^{20}` 约 `10^{6}`）",
        ],
        bullet_size=19.5, space_after=12,
    )
    _draw_side_card(
        s, 656, 448, 560, 194, "2", "审题三秒判定法", "sky",
        [
            "题面写**“排队 / 顺序不同算不同”** → 排列模板。",
            "题面写**“选出 k 个 / 集合 / 总和”** → 组合或子集。",
        ],
        bullet_size=19.5, space_after=12,
    )
    _ftr(s, 8)


# =====================================================================
# Slide 09: 三大模型代码骨架横向对照
# =====================================================================
def slide_09_models_code_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 三大枚举模型", "三大模板核心循环：一眼看出唯一区别")

    rows = [
        (
            "01", "排列模板", "每层从 1 枚举\n靠 vis[] 防重用", "sky",
            [
                "for (int i = 1; i <= n; i++)",
                "    if (!vis[i])",
                "    { vis[i] = true; dfs(step + 1); vis[i] = false; }",
            ],
            [2, 3], 150,
        ),
        (
            "02", "组合模板", "从 start 往右枚举\n绝不回头找小数", "mint",
            [
                "for (int i = start; i <= n; i++)",
                "{",
                "    path[cnt + 1] = i; dfs(i + 1, cnt + 1);",
                "}",
            ],
            [1, 3], 314,
        ),
        (
            "03", "子集模板", "每层二叉决策\n选或不选直接递归", "violet",
            [
                "dfs(pos + 1, len);                 // 不选",
                "chosen[len + 1] = a[pos];",
                "dfs(pos + 1, len + 1);             // 选",
            ],
            [1, 3], 496,
        ),
    ]
    for badge, title, desc, tone, code_lines, hls, y in rows:
        tn = T.TONES[tone]
        ch = 142 if len(code_lines) == 3 else 160
        add_card(s, 64, y, 326, ch, tone="white", radius=16, accent_left=tn["strong"])
        add_badge_title_row(s, 86, y + 18, 286, badge, title, tone=tone, r=18, num_size=16.5, title_size=22.5)
        add_text(s, 88, y + 66, 282, ch - 76, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.35)
        add_code_box(
            s, 412, y, 804, code_lines,
            title=f"model_{badge}.cpp", hl_lines=hls,
            size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, h=ch, title_size=15.5,
        )
    _ftr(s, 9)


# =====================================================================
# Slide 10: 排列手推 n=3 完整搜索树
# =====================================================================
def slide_10_perm_tree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 全排列 P1706", "手推 n = 3 完整全排列搜索树")

    add_card(s, 64, 150, 1152, 412, tone="white", radius=16, accent_top=T.PRIMARY)

    root = (698, 198)
    l1 = [(342, 290), (698, 290), (1054, 290)]
    l2 = [(252, 386), (432, 386), (608, 386), (788, 386), (964, 386), (1144, 386)]
    l3 = [(252, 480), (432, 480), (608, 480), (788, 480), (964, 480), (1144, 480)]

    # 先画连线（背景层）
    for p in l1:
        add_line(s, root[0], root[1], p[0], p[1], color="#B9D7FA", width_px=2.2)
    for i, parent in enumerate(l1):
        add_line(s, parent[0], parent[1], l2[2 * i][0], l2[2 * i][1], color="#B9D7FA", width_px=2.0)
        add_line(s, parent[0], parent[1], l2[2 * i + 1][0], l2[2 * i + 1][1], color="#B9D7FA", width_px=2.0)
    for p2, p3 in zip(l2, l3):
        add_line(s, p2[0], p2[1], p3[0], p3[1], color="#6EE7B7", width_px=2.4)

    # 再画节点（前景层）
    _draw_node(s, root[0], root[1], 24, "空", tone="slate", size=16.5, code=False)
    for p, lbl in zip(l1, ["1", "2", "3"]):
        _draw_node(s, p[0], p[1], 24, lbl, tone="sky", size=18)
    for p, lbl in zip(l2, ["12", "13", "21", "23", "31", "32"]):
        _draw_node(s, p[0], p[1], 24, lbl, tone="violet", size=17)
    l3_lbls = ["1 2 3", "1 3 2", "2 1 3", "2 3 1", "3 1 2", "3 2 1"]
    for i, (p, lbl) in enumerate(zip(l3, l3_lbls)):
        add_rect(s, p[0] - 58, p[1] - 22, 116, 44, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
        add_text(s, p[0] - 58, p[1] - 22, 116, 44, lbl, size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, p[0] - 58, p[1] + 26, 116, 26, f"第 {i + 1} 个", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 左侧层级标签
    for y_lbl, txt in [(198, "step=1"), (290, "step=2"), (386, "step=3"), (480, "step=4")]:
        add_chip(s, 78, y_lbl - 17, 94, 34, txt, tone="slate", size=16)

    add_callout(
        s, 64, 582, 1152, 66,
        "叶子顺序：`1 2 3 → 1 3 2 → 2 1 3 → ...` 因为每层从 `i = 1` 到 `n` 枚举，**天然按字典序输出！**",
        tone="sky", size=20,
    )
    _ftr(s, 10)


# =====================================================================
# Slide 11: 洛谷 P1706 题意与状态设计
# =====================================================================
def slide_11_p1706_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 全排列 P1706", "洛谷 P1706：题目要求与状态设计")

    _draw_side_card(
        s, 64, 152, 560, 262, "1", "题目要求（1 ≤ n ≤ 9）", "sky",
        [
            "输入正整数 `n`，按**字典序**输出 `1 ~ n` 的全排列。",
            "**格式坑点**：每个数占 **5 个场宽**右对齐。",
            "使用 `cout << setw(5) << path[i]` 自动补空格。",
        ],
        bullet_size=20, space_after=12,
    )
    _draw_side_card(
        s, 656, 152, 560, 262, "2", "规模与数组设计", "mint",
        [
            "`9! = 362880`，回溯 DFS 轻松毫秒级通过。",
            "`path[step]`：记录第 `step` 位填入的数字。",
            "`vis[i]`：标记数字 `i` 当前是否正在使用。",
        ],
        bullet_size=20, space_after=12,
    )

    # 下方：回溯瞬间数组条图解
    add_card(s, 64, 436, 1152, 206, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(
        s, 92, 456, 1096, 32,
        "回溯瞬间：输出 `1 2 3` 后，退回 `step = 2` 改选 `3`",
        size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_array_strip(
        s, 116, 540, ["1", "2", "3"],
        cell_w=96, cell_h=56, gap=14,
        indices=["path[1]", "path[2]", "path[3]"],
        tones=["sky", "amber", "slate"], size=22, index_size=16,
    )
    add_text(
        s, 460, 536, 224, 62,
        "撤销 `vis[3], vis[2]`\n再改选 `i = 3`",
        size=18.5, color=T.TONES["pink"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )
    add_arrow(s, 694, 568, 766, 568, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_array_strip(
        s, 790, 540, ["1", "3", "2"],
        cell_w=96, cell_h=56, gap=14,
        indices=["path[1]", "path[2]", "path[3]"],
        tones=["sky", "mint", "mint"], size=22, index_size=16,
    )
    _ftr(s, 11)


# =====================================================================
# Slide 12: 洛谷 P1706 完整代码 (1/2)
# =====================================================================
def slide_12_p1706_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 全排列 P1706", "洛谷 P1706 完整 C++17 代码（1/2）")

    add_code_box(
        s, 64, 150, 706, P1706_CODE[:16],
        title="p1706_part1.cpp", hl_lines=[6, 8, 11, 13],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _draw_side_card(
        s, 796, 150, 420, 232, "1", "全局声明与防越界", "sky",
        [
            "`#define Maxn 10` 覆盖 `n ≤ 9`。",
            "数组统一开 `[Maxn + 5]`，杜绝边界越界。",
            "全局数组默认初值全为 `0 / false`。",
        ],
        bullet_size=19, space_after=10,
    )
    _draw_side_card(
        s, 796, 404, 420, 246, "2", "出口与场宽坑点", "amber",
        [
            "`step > n` 代表 `1..n` 已全部填满。",
            "`setw(5)` **只管紧跟的一个输出**！",
            "必须写在 `for` 循环里，每个数写一次。",
        ],
        bullet_size=19, space_after=10,
    )
    _ftr(s, 12)


# =====================================================================
# Slide 13: 洛谷 P1706 完整代码 (2/2)
# =====================================================================
def slide_13_p1706_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 全排列 P1706", "洛谷 P1706 完整 C++17 代码（2/2）")

    add_code_box(
        s, 64, 150, 706, P1706_CODE[16:],
        title="p1706_part2.cpp", hl_lines=[3, 4, 5, 6],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=17, title_size=15.5,
    )
    _draw_side_card(
        s, 796, 150, 420, 246, "3", "三步铁律逐行核对", "mint",
        [
            "第 19 行：选定 `vis[i] = true`。",
            "第 20 行：记录 `path[step] = i`。",
            "第 21 行：深入 `dfs(step + 1)`。",
            "第 22 行：撤销 `vis[i] = false`。",
        ],
        bullet_size=19, space_after=8,
    )
    _draw_side_card(
        s, 796, 418, 420, 200, "4", "主函数与样例输出", "violet",
        [
            "`dfs(1)` 从第 1 个空位开始填。",
            "输入 `3` 输出 6 行：`1 2 3` ... `3 2 1`。",
        ],
        bullet_size=19, space_after=12,
    )
    _ftr(s, 13)


# =====================================================================
# Slide 14: 组合直觉：消灭重复
# =====================================================================
def slide_14_comb_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 组合与选数", "从选顺序到选集合：如何消灭重复组合")

    add_card(s, 64, 154, 560, 344, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 178, 504, "×", "错误：照搬排列的 vis[]", tone="pink", r=19, num_size=18, title_size=23)
    add_code_box(
        s, 92, 232, 504,
        [
            "for (int i = 1; i <= n; i++)",
            "{",
            "    if (vis[i]) continue;",
            "    // 会先后得到 {1,2} 和 {2,1}!",
            "    dfs(cnt + 1);",
            "}",
        ],
        title="wrong_comb.cpp", hl_lines=[1, 4],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )
    add_text(s, 92, 448, 504, 34, "每个 `k` 元组合会被重复算 `k!` 遍！", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 154, 560, 344, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 178, 504, "√", "正确：强制下标只往右走", tone="mint", r=19, num_size=18, title_size=23)
    add_code_box(
        s, 684, 232, 504,
        [
            "// 对 a[pos] 只有选或不选",
            "dfs(pos + 1, cnt + 1, sum + a[pos]);",
            "// 跳过 a[pos], cnt 和 sum 不变",
            "dfs(pos + 1, cnt, sum);",
        ],
        title="right_comb.cpp", hl_lines=[2, 4],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_text(s, 684, 448, 504, 34, "参数传值不改全局，连撤销都不用写！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 526, 1152, 114,
        "核心技巧：**强制规定“只能按编号从小到大挑”！**\n同一组元素只有唯一一条升序路径（如 `{1, 2, 4}`），因此 `C(n, k)` 个组合**每个恰好被搜到一次**。",
        tone="sky", size=20.5,
    )
    _ftr(s, 14)


# =====================================================================
# Slide 15: start 递增树可视化
# =====================================================================
def slide_15_start_tree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 组合与选数", "C(4, 2) 搜索树：看懂 start 如何天然去重")

    add_card(s, 64, 152, 1152, 342, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 172, 1096, 30, "从 `1, 2, 3, 4` 选 2 个：下一层永远从 `i + 1` 开始", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    rt = (640, 238)
    p1 = [(260, 326), (640, 326), (960, 326)]
    p2 = [(140, 428), (260, 428), (380, 428), (580, 428), (700, 428), (960, 428)]
    for p in p1:
        add_line(s, rt[0], rt[1], p[0], p[1], color="#A7F3D0", width_px=2.4)
    for idx, ch in enumerate(p2[:3]):
        add_line(s, p1[0][0], p1[0][1], ch[0], ch[1], color="#B9D7FA", width_px=2.2)
    for ch in p2[3:5]:
        add_line(s, p1[1][0], p1[1][1], ch[0], ch[1], color="#B9D7FA", width_px=2.2)
    add_line(s, p1[2][0], p1[2][1], p2[5][0], p2[5][1], color="#B9D7FA", width_px=2.2)

    _draw_node(s, rt[0], rt[1], 24, "空", tone="slate", size=16.5, code=False)
    for p, lbl in zip(p1, ["选1", "选2", "选3"]):
        _draw_node(s, p[0], p[1], 26, lbl, tone="mint", size=16.5, code=False)
    for p, lbl in zip(p2, ["1 2", "1 3", "1 4", "2 3", "2 4", "3 4"]):
        add_rect(s, p[0] - 48, p[1] - 21, 96, 42, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=10)
        add_text(s, p[0] - 48, p[1] - 21, 96, 42, lbl, size=18, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 右侧说明为什么没有“选4”
    add_chip(s, 1020, 309, 172, 34, "选4: 后续不够", tone="pink", size=16)

    _draw_side_card(
        s, 64, 508, 560, 144, "1", "写法 A：start 枚举", "mint",
        [
            "适合按字典序输出具体组合的题（P1157）。",
            "每层 `for (int i = start; i <= n; i++)`。",
        ],
        bullet_size=18.5, space_after=8,
    )
    _draw_side_card(
        s, 656, 508, 560, 144, "2", "写法 B：选或不选", "sky",
        [
            "代码极短，适合求和计数类题（P1036）。",
            "无需 `vis[]`，参数传值天然回溯。",
        ],
        bullet_size=18.5, space_after=8,
    )
    _ftr(s, 15)


# =====================================================================
# Slide 16: 洛谷 P1036 题意与样例手推
# =====================================================================
def slide_16_p1036_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 组合与选数", "洛谷 P1036 选数：题意与样例手推")

    _draw_side_card(
        s, 64, 152, 560, 244, "1", "题目要求（1 ≤ k < n ≤ 20）", "sky",
        [
            "给定 `n` 个正整数 `a[1..n]`（单个 `≤ 5 × 10^{6}`）。",
            "任选 **`k`** 个相加，求**和为素数**的选法数。",
            "规模：`C(20, 10) = 184756`，DFS 极快！",
        ],
        bullet_size=19.5, space_after=10,
    )
    _draw_side_card(
        s, 656, 152, 560, 244, "2", "状态设计：dfs(pos, cnt, sum)", "mint",
        [
            "`pos`：当前考虑第几个数（`1 ~ n`）。",
            "`cnt`：已选个数（目标 `cnt == k`）。",
            "`sum`：已选数的和（最大 `10^{8}`，不爆 `int`）。",
        ],
        bullet_size=19.5, space_after=10,
    )

    add_table(
        s, 64, 420, 1152, 224,
        headers=["样例：n = 4, k = 3, a = [3, 7, 12, 19]", "选中的 3 个数", "和 sum", "是否素数"],
        rows=[
            ["组合 1", "`3 + 7 + 12`", "`22`", "否（`2 × 11`）"],
            ["组合 2", "`3 + 7 + 19`", "**`29`**", "**是（ans = 1）**"],
            ["组合 3", "`3 + 12 + 19`", "`34`", "否（`2 × 17`）"],
            ["组合 4", "`7 + 12 + 19`", "`38`", "否（`2 × 19`）"],
        ],
        col_widths=[410, 250, 180, 312],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None, None],
    )
    _ftr(s, 16)


# =====================================================================
# Slide 17: 洛谷 P1036 完整代码 (1/3)
# =====================================================================
def slide_17_p1036_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 组合与选数", "洛谷 P1036 完整 C++17 代码（1/3）")

    add_code_box(
        s, 64, 150, 706, P1036_CODE[:14],
        title="p1036_part1.cpp", hl_lines=[6, 8, 10],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _draw_side_card(
        s, 796, 150, 420, 212, "1", "全局定义与范围", "sky",
        [
            "`#define Maxn 25` 覆盖 `n ≤ 20`。",
            "`ans` 存合法素数和方案总数。",
            "最多 `C(20, 10)` 种，`int` 足够。",
        ],
        bullet_size=18.5, space_after=9,
    )
    _draw_side_card(
        s, 796, 382, 420, 264, "2", "素数判定两大细节", "amber",
        [
            "特判 **`x < 2`**（`0, 1` 非素数）。",
            "写 **`i <= x / i`** 防止 `i * i` 溢出！",
            "单次判定时间仅 **`O(√sum)`**。",
        ],
        bullet_size=18.5, space_after=14,
    )
    _ftr(s, 17)


# =====================================================================
# Slide 18: 洛谷 P1036 完整代码 (2/3)
# =====================================================================
def slide_18_p1036_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 组合与选数", "洛谷 P1036 完整 C++17 代码（2/3）")

    add_code_box(
        s, 64, 150, 706, P1036_CODE[14:29],
        title="p1036_part2.cpp", hl_lines=[3, 9, 13, 14],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=15, title_size=15.5,
    )
    _draw_side_card(
        s, 796, 150, 420, 232, "3", "出口顺序极其关键", "pink",
        [
            "必须先判 **`cnt == k`**，再判 `pos > n`！",
            "如果选到第 `n` 个正好凑够 `k` 个，此时 `pos == n + 1`！",
        ],
        bullet_size=19, space_after=12,
    )
    _draw_side_card(
        s, 796, 404, 420, 232, "4", "可行性剪枝一刀切", "mint",
        [
            "剩余元素个数为 `n - pos + 1`。",
            "全选都不够 `k` 个时**立刻 `return;`**！",
            "无需任何 `vis[]` 或手动撤销。",
        ],
        bullet_size=19, space_after=10,
    )
    _ftr(s, 18)


# =====================================================================
# Slide 19: 洛谷 P1036 完整代码 (3/3)
# =====================================================================
def slide_19_p1036_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 组合与选数", "洛谷 P1036 完整 C++17 代码（3/3）")

    add_code_box(
        s, 64, 150, 706, P1036_CODE[29:],
        title="p1036_part3.cpp", hl_lines=[3, 6, 7],
        size_px=19.0, line_h_px=30.5, head_h=36, pad_y=14, start_ln=30, title_size=15.5,
    )
    _draw_side_card(
        s, 796, 150, 420, 336, "5", "启动与边界核验", "violet",
        [
            "`for` 循环 `1`-based 读入 `a[1..n]`。",
            "调用 `dfs(1, 0, 0)`：第 1 个起，已选 0 个，当前和 0。",
            "全局 `ans` 默认初值为 `0`，无需清零。",
            "输出总方案数 `ans` 与换行。",
        ],
        bullet_size=18.5, space_after=12,
    )

    add_card(s, 64, 514, 1152, 130, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 532, 1092, 30, "时间复杂度与最坏规模体检", size=22, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 94, 570, 1092, 56,
        "`n = 20, k = 10` 时叶子数 `C(20, 10) = 184756`，每个叶子做一次 `O(√sum)` 试除（约 `10^{4}` 次），\n配合剩余个数剪枝，洛谷实测轻松 **AC（< 30 ms）**！",
        size=18.5, color=T.TEXT, line_spacing=1.35,
    )
    _ftr(s, 19)


# =====================================================================
# Slide 20: 子集生成与二进制联动
# =====================================================================
def slide_20_subset_model(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 子集生成", "选或不选二叉树：枚举全部 2^{n} 个子集")

    add_code_box(
        s, 64, 152, 620,
        [
            "int chosen[Maxn + 5];",
            "void dfs(int pos, int len)",
            "{",
            "    if (pos > n)",
            "    {",
            "        // 输出 chosen[1..len]",
            "        return;",
            "    }",
            "    dfs(pos + 1, len);          // 不选",
            "    chosen[len + 1] = a[pos];",
            "    dfs(pos + 1, len + 1);      // 选",
            "}",
        ],
        title="subset_dfs.cpp", hl_lines=[4, 9, 10, 11],
        size_px=17.5, line_h_px=28.0, head_h=36, pad_y=12, title_size=15.5,
    )

    add_table(
        s, 708, 152, 508, 256,
        headers=["决策串", "对应子集", "二进制位"],
        rows=[
            ["不 不 不", "`{ }`（空集）", "`000`"],
            ["不 选 选", "`{2, 3}`", "`011`"],
            ["选 不 选", "`{1, 3}`", "`101`"],
            ["选 选 选", "`{1, 2, 3}`", "`111`"],
        ],
        col_widths=[160, 192, 156],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_card(s, 708, 430, 508, 134, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 736, 446, 456, 30, "子集数量公式与上界", size=21.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 736, 484, 456, 68,
        "每个元素 2 种选择，共 **`2^{n}`** 个子集。\n`n = 20` 约 `10^{6}`，超过 `20` 需折半或 DP！",
        size=18.5, color=T.TEXT, line_spacing=1.35,
    )

    add_callout(
        s, 64, 586, 1152, 62,
        "知识联动：子集 DFS 与**二进制状压枚举 `0 ~ 2^{n} - 1`** 一一对应！选写着顺手的即可。",
        tone="sky", size=20,
    )
    _ftr(s, 20)


# =====================================================================
# Slide 21: 重复元素去重 —— 为什么会重复？
# =====================================================================
def slide_21_dedup_problem(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 重复元素去重", "有重复数字时，为什么会产出相同方案？")

    add_card(s, 64, 152, 680, 404, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 90, 174, 628, 30, "样例：`a = [1_{a}, 1_{b}, 2]` 选 2 个数（两颗 `1` 数值相同！）", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    rt = (404, 244)
    l1 = [(204, 342), (444, 342), (628, 342)]
    l2 = [(134, 450), (274, 450), (444, 450)]
    add_line(s, rt[0], rt[1], l1[0][0], l1[0][1], color=T.PRIMARY, width_px=2.6)
    add_line(s, rt[0], rt[1], l1[1][0], l1[1][1], color=T.TONES["pink"]["strong"], width_px=2.6, dash=True)
    add_line(s, rt[0], rt[1], l1[2][0], l1[2][1], color="#CBD5E1", width_px=2.0)
    add_line(s, l1[0][0], l1[0][1], l2[0][0], l2[0][1], color=T.TONES["mint"]["strong"], width_px=2.6)
    add_line(s, l1[0][0], l1[0][1], l2[1][0], l2[1][1], color=T.PRIMARY, width_px=2.6)
    add_line(s, l1[1][0], l1[1][1], l2[2][0], l2[2][1], color=T.TONES["pink"]["strong"], width_px=2.6, dash=True)

    _draw_node(s, rt[0], rt[1], 24, "空", tone="slate", size=16.5, code=False)
    _draw_node(s, l1[0][0], l1[0][1], 27, "1_{a}", tone="sky", size=16.5)
    _draw_node(s, l1[1][0], l1[1][1], 27, "1_{b}", tone="pink", size=16.5)
    _draw_node(s, l1[2][0], l1[2][1], 24, "2", tone="slate", size=17)
    _draw_node(s, l2[0][0], l2[0][1], 28, "[1,1]", tone="mint", size=16)
    _draw_node(s, l2[1][0], l2[1][1], 28, "[1,2]", tone="sky", size=16)
    _draw_node(s, l2[2][0], l2[2][1], 28, "[1,2]", tone="pink", size=16)

    add_chip(s, 92, 496, 200, 36, "保留：不同层取 1", tone="mint", size=16)
    add_chip(s, 344, 496, 260, 36, "剪掉：同层重复取 1！", tone="pink", size=16)

    _draw_side_card(
        s, 770, 152, 446, 404, "!", "核心洞察：树层 vs 树枝", "amber",
        [
            "**不同层（同一条树枝）**：`1_{a}` 下面再选 `1_{b}` 得到 `[1, 1]`，这是**合法新方案**，必须保留！",
            "**同一层（兄弟分支）**：左边已经用 `1_{a}` 开过头，右边再用 `1_{b}` 开头只会重复 `[1, 2]`，**直接剪掉**！",
        ],
        bullet_size=19.5, space_after=18,
    )

    add_callout(
        s, 64, 580, 1152, 66,
        "去重口诀：**“树层去重，树枝不去重”** —— 先排序让相同数挨在一起，再跳过同层第二颗！",
        tone="sky", size=20.5,
    )
    _ftr(s, 21)


# =====================================================================
# Slide 22: 去重剪枝铁律：sort + i > start && a[i] == a[i - 1]
# =====================================================================
def slide_22_dedup_rule(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 重复元素去重", "去重铁律：sort + i > start && a[i] == a[i - 1]")

    add_code_box(
        s, 64, 150, 706,
        [
            "sort(a + 1, a + n + 1); // 必须先排序!",
            "void dfs(int start, int len)",
            "{",
            "    if (len == k)",
            "    {",
            "        // 输出 path[1..k]",
            "        return;",
            "    }",
            "    for (int i = start; i <= n; i++)",
            "    {",
            "        if (i > start && a[i] == a[i - 1])",
            "            continue;",
            "        path[len + 1] = a[i];",
            "        dfs(i + 1, len + 1);",
            "    }",
            "}",
        ],
        title="dedup_comb.cpp", hl_lines=[1, 11, 12],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, title_size=15.5,
    )
    _draw_side_card(
        s, 796, 150, 420, 224, "1", "为什么必须先排序？", "sky",
        [
            "只有排好序，相同的数才会**紧挨在一起**。",
            "才能用 `a[i] == a[i - 1]` 在 `O(1)` 内抓出重复！",
        ],
        bullet_size=19, space_after=12,
    )
    _draw_side_card(
        s, 796, 396, 420, 250, "2", "为什么写 i > start？", "mint",
        [
            "`i == start` 是本层**第一次**拿到这个数，合法（可凑 `[1, 1]`）。",
            "`i > start` 且等于前一个，说明**本层刚才试过了**，直接 `continue;`！",
            "错写成 `i > 1` 会把 `[1, 1]` 误杀！",
        ],
        bullet_size=18.5, space_after=10,
    )
    _ftr(s, 22)


# =====================================================================
# Slide 23: 扩展 —— 含重复元素的全排列去重
# =====================================================================
def slide_23_dedup_perm(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 重复元素去重", "扩展：含重复元素的全排列怎么去重？")

    add_code_box(
        s, 64, 150, 710,
        [
            "// 调用前先 sort(a + 1, a + n + 1);",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    if (vis[i]) continue;",
            "    if (i > 1 && a[i] == a[i - 1] && !vis[i - 1])",
            "        continue;",
            "    vis[i] = true;",
            "    path[step] = a[i];",
            "    dfs(step + 1);",
            "    vis[i] = false;",
            "}",
        ],
        title="dedup_perm.cpp", hl_lines=[5, 6],
        size_px=17.5, line_h_px=28.5, head_h=36, pad_y=12, title_size=15.5,
    )

    _draw_side_card(
        s, 800, 150, 416, 200, "1", "读懂 !vis[i - 1]", "violet",
        [
            "若 `a[i - 1]` **没被选中**，说明它是刚撤销回来的同层兄弟，跳过！",
            "保证相同数严格按原顺序填入。",
        ],
        bullet_size=18.5, space_after=10,
    )

    add_table(
        s, 800, 372, 416, 178,
        headers=["模型", "同层判重条件"],
        rows=[
            ["**组合/子集**", "`i > start && a[i] == a[i-1]`"],
            ["**全排列**", "`i > 1 && a[i] == a[i-1]`\n`&& !vis[i-1]`"],
        ],
        col_widths=[122, 294],
        header_size=18, cell_size=16,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "violet"],
    )

    add_callout(
        s, 64, 578, 1152, 68,
        "代入 `[1, 1, 2]` 验证：全排列从 `3! = 6` 个精准去重为 **`1 1 2`、`1 2 1`、`2 1 1`**（恰好 3 个）！",
        tone="mint", size=20,
    )
    _ftr(s, 23)


# =====================================================================
# Slide 24: 网格 Flood Fill —— 严格等长等粗原生矢量箭头
# =====================================================================
def slide_24_directions_arrows(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 网格 Flood Fill", "4 方向与 8 方向：等长矢量偏移图解")

    def draw_rose(cx, cy, r_inner, r_outer, dirs, label_r, title, tone, chips_note):
        """所有箭头严格等长 (r_outer - r_inner) 且等粗 (width_px=3.2)."""
        # 先画箭头（严格等长欧氏距离）
        for dr, dc, col, txt in dirs:
            ang = math.atan2(dr, dc)
            x1 = cx + r_inner * math.cos(ang)
            y1 = cy + r_inner * math.sin(ang)
            x2 = cx + r_outer * math.cos(ang)
            y2 = cy + r_outer * math.sin(ang)
            add_arrow(s, x1, y1, x2, y2, color=col, width_px=3.2)
            lx = cx + label_r * math.cos(ang)
            ly = cy + label_r * math.sin(ang)
            chip_w = 72
            add_chip(s, lx - chip_w / 2, ly - 15, chip_w, 30, txt, tone="mint" if col == T.TONES["mint"]["strong"] else "amber", size=16)
        # 后画中心节点（严格先线后节点）
        _draw_node(s, cx, cy, r_inner - 2, "x,y", tone="sky", size=17)

    # 左卡：4 方向（严格 4 条等长正交矢量）
    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 504, 32, "4 方向（上下左右 · 十字相邻）", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    dirs4 = [
        (-1, 0, T.TONES["mint"]["strong"], "-1,0"),
        (1, 0, T.TONES["mint"]["strong"], "+1,0"),
        (0, -1, T.TONES["mint"]["strong"], "0,-1"),
        (0, 1, T.TONES["mint"]["strong"], "0,+1"),
    ]
    draw_rose(344, 372, 34, 108, dirs4, 138, "4dir", "mint", "")

    # 右卡：8 方向（严格 8 条等长矢量，含 4 条对角线同样长 74px！）
    add_card(s, 656, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 174, 504, 32, "8 方向（含斜对角 · 九宫格相邻）", size=22.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    dirs8 = [
        (-1, 0, T.TONES["mint"]["strong"], "-1,0"),
        (1, 0, T.TONES["mint"]["strong"], "+1,0"),
        (0, -1, T.TONES["mint"]["strong"], "0,-1"),
        (0, 1, T.TONES["mint"]["strong"], "0,+1"),
        (-1, -1, T.TONES["amber"]["strong"], "-1,-1"),
        (-1, 1, T.TONES["amber"]["strong"], "-1,+1"),
        (1, -1, T.TONES["amber"]["strong"], "+1,-1"),
        (1, 1, T.TONES["amber"]["strong"], "+1,+1"),
    ]
    draw_rose(936, 372, 34, 108, dirs8, 144, "8dir", "amber", "")

    add_callout(
        s, 64, 586, 1152, 62,
        "图中所有矢量箭头**严格等长（74 px）且等粗（3.2 px）**：绿色 = 4 方向，绿 + 橙 = 8 方向！",
        tone="sky", size=20,
    )
    _ftr(s, 24)


# =====================================================================
# Slide 25: Flood Fill 模板与“染色不撤销”铁律
# =====================================================================
def slide_25_flood_fill_template(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 网格 Flood Fill", "连通块模板：染色之后绝对不要撤销")

    add_code_box(
        s, 64, 146, 696,
        [
            "int dx[4] = {-1, 1, 0, 0};",
            "int dy[4] = {0, 0, -1, 1};",
            "void dfs(int x, int y)",
            "{",
            "    vis[x][y] = true; // 绝不撤销!",
            "    for (int d = 0; d < 4; d++)",
            "    {",
            "        int nx = x + dx[d], ny = y + dy[d];",
            "        if (nx < 1 || nx > n || ny < 1 || ny > m)",
            "            continue; // 越界先判!",
            "        if (!vis[nx][ny] && g[nx][ny] == '#')",
            "            dfs(nx, ny);",
            "    }",
            "}",
        ],
        title="flood_fill.cpp", hl_lines=[5, 9, 10],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=15.5,
    )

    add_table(
        s, 784, 146, 432, 218,
        headers=["对比维度", "方案回溯", "Flood Fill"],
        rows=[
            ["**撤销标记**", "必须撤销", "**绝不撤销**"],
            ["**访问次数**", "指数次", "每格 **1 次**"],
            ["**复杂度**", "`O(n!)` / `2^{n}`", "**`O(nm)`**"],
        ],
        col_widths=[128, 150, 154],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "sky", "mint"],
    )

    _draw_side_card(
        s, 784, 384, 432, 193, "!", "越界判断铁律", "amber",
        [
            "**先判越界**，再读 `g[nx][ny]`！",
            "利用 `||` 短路，防下标 `-1` 崩溃。",
        ],
        bullet_size=18.5, space_after=12,
    )

    add_callout(
        s, 64, 594, 1152, 62,
        "核心差异：回溯要枚举“所有走法”；Flood Fill 只关心“哪些格子连成一片”，每个格子扫一遍就够了！",
        tone="pink", size=19.5,
    )
    _ftr(s, 25)


# =====================================================================
# Slide 26: 洛谷 P1596 题意与样例水洼图解
# =====================================================================
def slide_26_p1596_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 网格 Flood Fill", "洛谷 P1596：Lake Counting S 水洼计数")

    _draw_side_card(
        s, 64, 152, 540, 404, "1", "题目要求（N, M ≤ 100）", "sky",
        [
            "给出 `n × m` 地图，`'W'` 是积水，`'.'` 是干地。",
            "**八方向相邻**（含对角）即同属一水洼。",
            "求地图上一共有**多少个独立水洼**。",
            "巧招：搜到 `'W'` 直接改成 `'.'`，省 `vis[][]`！",
        ],
        bullet_size=19.5, space_after=12,
    )

    add_card(s, 632, 152, 584, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 660, 174, 528, 30, "示例 4 × 6 网格：共染色出 **4** 个水洼", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    sample_grid = [
        ["W", ".", ".", ".", "W", "W"],
        [".", "W", ".", ".", ".", "W"],
        [".", ".", ".", "W", ".", "."],
        [".", "W", ".", ".", ".", "."],
    ]
    hl = {
        (0, 0): "sky", (1, 1): "sky",
        (0, 4): "mint", (0, 5): "mint", (1, 5): "mint",
        (2, 3): "violet",
        (3, 1): "amber",
    }
    add_grid(
        s, 704, 214, sample_grid,
        cell_size=60, gap=6, highlights=hl,
        row_labels=["1", "2", "3", "4"], col_labels=["1", "2", "3", "4", "5", "6"],
        font_size=21, label_size=16,
    )
    add_chip(s, 666, 508, 118, 32, "蓝：水洼1", tone="sky", size=16)
    add_chip(s, 796, 508, 118, 32, "绿：水洼2", tone="mint", size=16)
    add_chip(s, 926, 508, 118, 32, "紫：水洼3", tone="violet", size=16)
    add_chip(s, 1056, 508, 118, 32, "橙：水洼4", tone="amber", size=16)

    add_callout(
        s, 64, 582, 1152, 64,
        "检查网格：`(1, 1)` 与 `(2, 2)` **斜对角连通**算同一个水洼；其余 3 处互不八连通，答案 = **4**！",
        tone="sky", size=20,
    )
    _ftr(s, 26)


# =====================================================================
# Slide 27: 洛谷 P1596 完整代码 (1/3)
# =====================================================================
def slide_27_p1596_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 网格 Flood Fill", "洛谷 P1596 完整 C++17 代码（1/3）")

    add_code_box(
        s, 64, 150, 710, P1596_CODE[:13],
        title="p1596_part1.cpp", hl_lines=[6, 7, 10],
        size_px=17.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _draw_side_card(
        s, 800, 150, 416, 224, "1", "八方向数组核对", "amber",
        [
            "`dx` / `dy` 按行 `-1, 0, +1` 排列。",
            "跳过 `(0, 0)` 原地不动，共恰好 **8 组**。",
        ],
        bullet_size=19, space_after=12,
    )
    _draw_side_card(
        s, 800, 396, 416, 224, "2", "原地抹平省内存", "mint",
        [
            "第 10 行直接把 `g[x][y]` 改成 `'.'`！",
            "从此这格变干地，再不会被重复搜索。",
            "省掉了额外的 `vis[Maxn+5][Maxn+5]`。",
        ],
        bullet_size=18.5, space_after=10,
    )
    _ftr(s, 27)


# =====================================================================
# Slide 28: 洛谷 P1596 完整代码 (2/3)
# =====================================================================
def slide_28_p1596_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 网格 Flood Fill", "洛谷 P1596 完整 C++17 代码（2/3）")

    add_code_box(
        s, 64, 150, 710, P1596_CODE[13:27],
        title="p1596_part2.cpp", hl_lines=[2, 3, 4, 5],
        size_px=17.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=14, title_size=15.5,
    )
    _draw_side_card(
        s, 800, 150, 416, 224, "3", "先判越界再读格", "pink",
        [
            "第 15 行严格判 `1..n` 和 `1..m`。",
            "越界直接 `continue`，绝不越界访问！",
            "确认是 `'W'` 才递归染色。",
        ],
        bullet_size=19, space_after=10,
    )
    _draw_side_card(
        s, 800, 396, 416, 224, "4", "字符网格安全读入", "sky",
        [
            "`cin >> g[i][j]` 自动跳过空格和换行！",
            "统一用 `1`-based 坐标，边界简洁不易错。",
        ],
        bullet_size=19, space_after=12,
    )
    _ftr(s, 28)


# =====================================================================
# Slide 29: 洛谷 P1596 完整代码 (3/3)
# =====================================================================
def slide_29_p1596_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 网格 Flood Fill", "洛谷 P1596 完整 C++17 代码（3/3）")

    add_code_box(
        s, 64, 150, 710, P1596_CODE[27:],
        title="p1596_part3.cpp", hl_lines=[2, 4, 5],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=14, start_ln=28, title_size=15.5,
    )
    _draw_side_card(
        s, 800, 150, 416, 178, "5", "何时 ans++", "mint",
        [
            "只有主循环遇到没抹掉的 `'W'` 才 `ans++` 并启动 `dfs`。",
        ],
        bullet_size=19, space_after=8,
    )
    _draw_side_card(
        s, 800, 348, 416, 180, "6", "栈深与复杂度", "violet",
        [
            "时间 `O(nm)`，`100 × 100 = 10^{4}` 格，DFS 栈深安全。",
            "若 `n, m ≤ 1000` 建议改用 BFS 防爆栈！",
        ],
        bullet_size=18.5, space_after=8,
    )

    add_callout(
        s, 64, 566, 1152, 74,
        "样例扫描顺序：命中 `(1,1)` 蓝 → `(1,5)` 绿 → `(3,4)` 紫 → `(4,2)` 橙\n共启动 **4** 次 `dfs`，输出 **`4`**！",
        tone="mint", size=18.5,
    )
    _ftr(s, 29)


# =====================================================================
# Slide 30: 剪枝四大心法总览
# =====================================================================
def slide_30_pruning_overview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 搜索剪枝", "剪枝四大心法：把指数级搜索砍到飞起")

    cards = [
        ("01", "可行性剪枝", "还没走到底就发现**注定无解**，\n立刻 `return;` 砍掉整片子树！", "pink", 64, 154),
        ("02", "最优性剪枝", "求最值时，当前代价**已不如历史最优**，\n再往下只会更差，立刻停！", "mint", 656, 154),
        ("03", "搜索顺序优化", "优先试大数 / 选择最少的层，\n**更早撞墙剪枝**，更快找到好答案。", "amber", 64, 360),
        ("04", "记忆化与去重", "相同子问题算一次存表里，\n重复等效分支只走一条（进化向 **DP**）！", "violet", 656, 360),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 28, y + 26, 504, num, title, tone=tone, r=20, num_size=18, title_size=24)
        add_text(s, x + 82, y + 86, 446, 76, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 570, 1152, 74,
        "写剪枝第一铁律：**绝对不能把合法解误剪掉！**（有负数时不能写 `if (sum > target) return;`）",
        tone="amber", size=20.5,
    )
    _ftr(s, 30)


# =====================================================================
# Slide 31: 剪枝心法 1 —— 可行性剪枝
# =====================================================================
def slide_31_pruning_feasibility(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 搜索剪枝", "可行性剪枝：越靠近树根砍掉越多！")

    add_card(s, 64, 152, 540, 404, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 90, 174, 488, 30, "高处一刀 `return;`，整片子树不进！", size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    rt = (334, 244)
    a1, a2 = (204, 336), (464, 336)
    b1, b2, b3, b4 = (138, 434), (270, 434), (398, 434), (530, 434)
    add_line(s, rt[0], rt[1], a1[0], a1[1], color=T.PRIMARY, width_px=2.8)
    add_line(s, rt[0], rt[1], a2[0], a2[1], color=T.TONES["pink"]["strong"], width_px=2.8, dash=True)
    add_line(s, a1[0], a1[1], b1[0], b1[1], color="#B9D7FA", width_px=2.2)
    add_line(s, a1[0], a1[1], b2[0], b2[1], color="#B9D7FA", width_px=2.2)
    add_line(s, a2[0], a2[1], b3[0], b3[1], color="#F5B7D2", width_px=2.0, dash=True)
    add_line(s, a2[0], a2[1], b4[0], b4[1], color="#F5B7D2", width_px=2.0, dash=True)

    _draw_node(s, rt[0], rt[1], 24, "根", tone="sky", size=16.5, code=False)
    _draw_node(s, a1[0], a1[1], 26, "合法", tone="mint", size=16, code=False)
    _draw_node(s, a2[0], a2[1], 26, "剪枝", tone="pink", size=16, code=False)
    _draw_node(s, b1[0], b1[1], 24, "解1", tone="sky", size=16, code=False)
    _draw_node(s, b2[0], b2[1], 24, "解2", tone="sky", size=16, code=False)
    _draw_node(s, b3[0], b3[1], 22, "×", tone="slate", size=17, code=False)
    _draw_node(s, b4[0], b4[1], 22, "×", tone="slate", size=17, code=False)

    add_text(
        s, 90, 486, 488, 52,
        "如果全选都凑不够，**压根别进入下面两层！**",
        size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 632, 152, 584, 404, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 660, 176, 528, 32, "两大立竿见影的判断公式", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 660, 224, 528,
        [
            "// 1. 剩余元素全选都不够 k 个 (P1036)",
            "if (cnt + (n - pos + 1) < k)",
            "    return;",
            "",
            "// 2. 当前和已超目标 (前提: 全为非负!)",
            "if (sum > target)",
            "    return;",
        ],
        title="feasibility_prune.cpp", hl_lines=[2, 6],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 660, 492, 528, 42,
        "口诀：**上界不够就剪，下界超了就剪！**",
        size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 582, 1152, 64,
        "剪枝越靠近搜索树根部，一次砍掉的节点数呈**指数级放大**！",
        tone="mint", size=20.5,
    )
    _ftr(s, 31)


# =====================================================================
# Slide 32: 剪枝心法 2 —— 最优性剪枝
# =====================================================================
def slide_32_pruning_optimality(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 搜索剪枝", "最优性剪枝：当前已经更差，立刻停下")

    add_code_box(
        s, 64, 152, 706,
        [
            "int best = 1e9; // 维护全局最小代价",
            "void dfs(int step, int cost)",
            "{",
            "    if (cost >= best) // 最优性剪枝!",
            "        return;",
            "    if (step > n)",
            "    {",
            "        best = cost;",
            "        return;",
            "    }",
            "    // 继续枚举下一层选择...",
            "}",
        ],
        title="optimality_prune.cpp", hl_lines=[1, 4, 5, 8],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, title_size=15.5,
    )

    _draw_side_card(
        s, 796, 152, 420, 212, "1", "适用前提：代价不减少", "mint",
        [
            "只有在后续步数代价 **`≥ 0`** 时，才能安全写 `if (cost >= best) return;`。",
            "求**最大值**时，用剩余乐观上界判 `cur + rem <= best`。",
        ],
        bullet_size=18.5, space_after=10,
    )
    _draw_side_card(
        s, 796, 386, 420, 174, "2", "配合“先找好答案”", "amber",
        [
            "`best` 降得越早，后面能砍掉的垃圾分支越多！",
        ],
        bullet_size=19, space_after=8,
    )

    add_callout(
        s, 64, 582, 1152, 64,
        "思考：如果先用**贪心法**算出一个还不错的初值赋给 `best`，搜索效率往往还能再翻倍！",
        tone="sky", size=20,
    )
    _ftr(s, 32)


# =====================================================================
# Slide 33: 剪枝心法 3 & 4 —— 顺序优化与记忆化搜索预告
# =====================================================================
def slide_33_pruning_order_memo(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 搜索剪枝", "顺序优化与记忆化搜索（迈向 DP）")

    # 左列：顺序优化
    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 92, 178, 504, "3", "搜索顺序优化：先大后小", tone="amber", r=19, num_size=18, title_size=23.5)
    add_code_box(
        s, 92, 232, 504,
        [
            "// 拼木棍 / 凑和问题常用:",
            "sort(a + 1, a + n + 1, greater<int>());",
        ],
        title="sort_desc.cpp", hl_lines=[2],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=12, show_ln=False, title_size=15.5,
    )
    # 对比进度条
    add_text(s, 92, 360, 504, 30, "升序试小数：凑很久才超目标", size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 92, 396, 480, 34, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.2, radius=8)
    add_text(s, 108, 396, 448, 34, "深度 1 → 2 → 3 → 4 → 5 → 6 才撞墙", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 92, 448, 504, 30, "降序试大数：极早触发剪枝", size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 92, 484, 236, 34, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=8)
    add_text(s, 100, 484, 220, 34, "深度 1 → 2 即撞墙!", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右列：记忆化搜索预告
    add_card(s, 656, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 684, 178, 504, "4", "记忆化搜索：存下算过的状态", tone="violet", r=19, num_size=18, title_size=23.5)
    add_code_box(
        s, 684, 232, 504,
        [
            "int dfs(int pos, int sum)",
            "{",
            "    if (memo[pos][sum] != -1)",
            "        return memo[pos][sum];",
            "    // 计算结果存入 memo 返回",
            "}",
        ],
        title="memo_preview.cpp", hl_lines=[3, 4],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_bullets(s, 684, 456, 504, 96, [
        "同一个 **`(pos, sum)`** 绝不算第二遍！",
        "时间从指数级 **`2^{n}`** 直降到 **`O(n × S)`**！",
    ], size=19, bullet_color=T.TONES["violet"]["strong"], space_after=8)

    add_callout(
        s, 64, 586, 1152, 62,
        "知识预告：当你给 DFS 加上 **`memo[][]`** 数组，它就已经跨进了**动态规划（DP）**的大门！",
        tone="violet", size=20,
    )
    _ftr(s, 33)


# =====================================================================
# Slide 34: 结构化四段式避坑卡（1/2）
# =====================================================================
def slide_34_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑清单", "高频避坑卡（1/2）：回溯与染色陷阱")

    _draw_pitfall_card(
        s, 64, 152, 560, 496, "1", "回溯忘记撤销标记", "pink",
        "求排列或路径方案时，不同分支需要复用同一个数字或格子。",
        "vis[i] = true;\ndfs(step + 1);\n// 忘了把 vis[i] 改回 false",
        "vis[i] = true;\ndfs(step + 1);\nvis[i] = false; // 恢复现场!",
        "“有借有还，再搜不难”：\n写完标记立刻先敲撤销行！",
    )
    _draw_pitfall_card(
        s, 656, 152, 560, 496, "2", "Flood Fill 误加撤销", "amber",
        "照抄排列模板，把连通块染色 `g[x][y] = '.'` 又还原成了 `'W'`。",
        "g[x][y] = '.';\ndfs(nx, ny);\ng[x][y] = 'W'; // 死循环 / TLE!",
        "g[x][y] = '.';\n// 只染一次，绝对不要还原!\ndfs(nx, ny);",
        "“方案回溯要还原，连通染色永不退”！",
    )
    _ftr(s, 34)


# =====================================================================
# Slide 35: 结构化四段式避坑卡（2/2）
# =====================================================================
def slide_35_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑清单", "高频避坑卡（2/2）：越界、素数与误剪")

    _draw_pitfall_card(
        s, 64, 152, 560, 496, "3", "越界判晚 / 漏写斜角", "violet",
        "先读 `g[nx][ny]` 再判越界，或把 P1596 八连通写成四方向。",
        "if (g[nx][ny] == 'W' && nx <= n)\n// dx[4] 漏了 4 个对角偏移!",
        "if (nx < 1 || nx > n || ny < 1 || ny > m)\n    continue;\nif (g[nx][ny] == 'W') dfs(nx, ny);",
        "“先查户口再进门，十字八方读题准”！",
    )
    _draw_pitfall_card(
        s, 656, 152, 560, 496, "4", "isPrime(1) 或负数误剪", "sky",
        "忘记特判 `x < 2`，或有负数仍写\n`if (sum > target) return;`。",
        "for (i = 2; i * i <= x; i++) ...\nif (sum > target) return; // 负数会反弹!",
        "if (x < 2) return false;\nfor (i = 2; i <= x / i; i++) ...\n// 非负前提才做 sum > target 剪枝!",
        "“0/1 非素数，除号防溢出；有负勿剪超界”！",
    )
    _ftr(s, 35)


# =====================================================================
# Slide 36: 考场选题决策表与复杂度速查
# =====================================================================
def slide_36_decision_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 实战速查", "考场看到搜索题，3 秒定模型与剪枝")

    add_table(
        s, 64, 154, 1152, 304,
        headers=["问题特征", "常见数据范围", "首选模板", "必加剪枝 / 注意事项"],
        rows=[
            ["**全排列 / 排队**", "`n ≤ 10`", "回溯 `dfs(step)` + `vis[]`", "成对撤销；重复元素用 `!vis[i-1]`"],
            ["**组合 / 选数**", "`n ≤ 20`", "`dfs(pos, cnt, sum)`", "剩余不够剪枝；重复元素用 `i > start`"],
            ["**网格连通块**", "`n, m ≤ 1000`", "Flood Fill（无撤销）", "先判越界；大图换 BFS 防爆栈"],
            ["**求最小代价**", "小规模搜索", "DFS + 全局 `best`", "最优性剪枝 + 降序优先试大数"],
        ],
        col_widths=[220, 190, 322, 420],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet", "amber"],
    )

    # 下方 3 步考场思考流程
    add_flow_node(s, 64, 486, 344, 146, "第 1 步：算总量", "估算 n! / C(n,k) / 2^{n}\n决定能否直接搜", tone="sky", title_size=22, sub_size=17.5)
    add_arrow(s, 412, 559, 464, 559, color=T.PRIMARY, width_px=3.0)
    add_flow_node(s, 468, 486, 344, 146, "第 2 步：定状态", "写清 dfs 参数、出口条件\n决定要不要撤销", tone="mint", title_size=22, sub_size=17.5)
    add_arrow(s, 816, 559, 868, 559, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_flow_node(s, 872, 486, 344, 146, "第 3 步：加剪枝", "先保正确不误剪\n再加可行性 / 最优性剪枝", tone="violet", title_size=22, sub_size=17.5)
    _ftr(s, 36)


# =====================================================================
# Slide 37: 本讲总结与课后必刷题单
# =====================================================================
def slide_37_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 本讲总结", "一页回顾 DFS 回溯与课后必刷题单")

    _draw_side_card(
        s, 64, 152, 520, 416, "★", "本讲四大核心口诀", "sky",
        [
            "**回溯铁律**：选 → 递归 → 撤销（进出一致）。",
            "**组合去重**：`start` 递增或选/不选；同层重复 `i > start && a[i] == a[i - 1]`。",
            "**网格染色**：`dx[], dy[]` 先判越界，染色**绝不撤销**。",
            "**剪枝心法**：可行 · 最优 · 顺序 · 记忆化。",
        ],
        bullet_size=19.5, space_after=14,
    )

    add_card(s, 610, 152, 606, 416, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 638, 178, 550, 32, "第 17 讲课后必刷题单（洛谷）", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 638, 224, 550, 272,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1706", "全排列问题", "回溯三步法 + `setw(5)`"],
            ["P1157", "组合的输出", "`start` 递增组合模板"],
            ["P1036", "选数", "组合 DFS + 素数 + 剪枝"],
            ["P1596", "Lake Counting S", "8 方向 Flood Fill"],
            ["P1605", "迷宫", "障碍物回溯求方案数"],
        ],
        col_widths=[102, 212, 236],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 638, 514, 550, 38,
        "下一讲（第 18 讲）：**BFS 广度优先搜索**",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 588, 1152, 60,
        "DFS 求的是“所有方案 / 能否到达 / 连通块”；想求**最少步数 / 最短路径**，马上进入下一讲 BFS！",
        tone="mint", size=20,
    )
    _ftr(s, 37)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_why_dfs,
        slide_04_search_tree,
        slide_05_call_stack,
        slide_06_three_steps,
        slide_07_restore_state,
        slide_08_three_models,
        slide_09_models_code_compare,
        slide_10_perm_tree,
        slide_11_p1706_intro,
        slide_12_p1706_code1,
        slide_13_p1706_code2,
        slide_14_comb_intuition,
        slide_15_start_tree,
        slide_16_p1036_intro,
        slide_17_p1036_code1,
        slide_18_p1036_code2,
        slide_19_p1036_code3,
        slide_20_subset_model,
        slide_21_dedup_problem,
        slide_22_dedup_rule,
        slide_23_dedup_perm,
        slide_24_directions_arrows,
        slide_25_flood_fill_template,
        slide_26_p1596_intro,
        slide_27_p1596_code1,
        slide_28_p1596_code2,
        slide_29_p1596_code3,
        slide_30_pruning_overview,
        slide_31_pruning_feasibility,
        slide_32_pruning_optimality,
        slide_33_pruning_order_memo,
        slide_34_pitfalls_1,
        slide_35_pitfalls_2,
        slide_36_decision_table,
        slide_37_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
