"""生成第 24 讲 PPTX：动态规划入门与线性 DP（CinnamoFan 天空浅蓝白主题，21 页）."""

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

TOTAL = 21
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 24 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "24-动态规划入门与线性DP.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1115_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5], dp[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    dp[1] = a[1];",
    "    ll ans = dp[1];",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        dp[i] = max(dp[i - 1] + a[i], a[i]);",
    "        ans = max(ans, dp[i]);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1020_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5], d[Maxn + 5];",
    "int main()",
    "{",
    "    int n = 0, x;",
    "    while (cin >> x)",
    "        a[++n] = x;",
    "    int len1 = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int pos = upper_bound(d + 1, d + len1 + 1,",
    "                              a[i], greater<int>()) - d;",
    "        d[pos] = a[i];",
    "        if (pos > len1)",
    "            len1 = pos;",
    "    }",
    "    int len2 = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int pos = lower_bound(d + 1, d + len2 + 1,",
    "                              a[i]) - d;",
    "        d[pos] = a[i];",
    "        if (pos > len2)",
    "            len2 = pos;",
    "    }",
    "    cout << len1 << '\\n' << len2 << '\\n';",
    "    return 0;",
    "}",
]

P1434_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "using namespace std;",
    "int r, c, h[Maxn + 5][Maxn + 5];",
    "int dp[Maxn + 5][Maxn + 5];",
    "int dx[4] = {-1, 1, 0, 0};",
    "int dy[4] = {0, 0, -1, 1};",
    "int dfs(int x, int y)",
    "{",
    "    if (dp[x][y])",
    "        return dp[x][y];",
    "    int best = 1;",
    "    for (int k = 0; k < 4; k++)",
    "    {",
    "        int nx = x + dx[k], ny = y + dy[k];",
    "        if (nx < 1 || nx > r || ny < 1 || ny > c)",
    "            continue;",
    "        if (h[nx][ny] < h[x][y])",
    "            best = max(best, dfs(nx, ny) + 1);",
    "    }",
    "    dp[x][y] = best;",
    "    return best;",
    "}",
    "int main()",
    "{",
    "    cin >> r >> c;",
    "    for (int i = 1; i <= r; i++)",
    "        for (int j = 1; j <= c; j++)",
    "            cin >> h[i][j];",
    "    int ans = 0;",
    "    for (int i = 1; i <= r; i++)",
    "        for (int j = 1; j <= c; j++)",
    "            ans = max(ans, dfs(i, j));",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _draw_node(slide, cx, cy, r, label, tone="sky", size=14.5, bold=True):
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=1.8)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, label,
        size=size, color=tn["text"], bold=bold,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        latin_family=T.F_CODE,
    )


def slide_01_cover(prs, pno):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 24 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "动态规划入门\n与线性 DP", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Dynamic Programming & Linear DP", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "从“重复算到怀疑人生”的暴力递归出发，\n学会记忆化搜索与填表递推，正式踏入 DP 大门！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "记忆化 → 递推", tone="sky", size=14.5)
    add_chip(s, 238, 536, 146, 38, "DP 四步法", tone="mint", size=15)
    add_chip(s, 398, 536, 172, 38, "LIS / LCS / 最大段", tone="violet", size=14.5)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：斐波那契状态转移
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "DP 核心直觉：记住算过的答案！", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 240, ["1", "1", "2", "3", "5", "8"],
        cell_w=52, cell_h=48, gap=8,
        indices=["dp_{1}", "dp_{2}", "dp_{3}", "dp_{4}", "dp_{5}", "dp_{6}"],
        tones=["slate", "slate", "sky", "sky", "mint", "amber"], size=19,
        center_in=(742, 470),
    )
    add_text(s, 774, 304, 406, 26, "`dp_{i} = dp_{i-1} + dp_{i-2}`  (`O(2^{n})` → **`O(n)`**)", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 348, 390, 140, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(
        s, 796, 360, 362, 116,
        "1. 定义状态：`dp[i]` 代表什么？\n"
        "2. 转移方程：怎么由小推大？\n"
        "3. 边界初值：最小情况等于几？\n"
        "4. 枚举顺序：保证算大时小已算好！",
        size=15, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55,
    )

    add_chip(s, 790, 514, 374, 38, "配套：洛谷 P1115 · P1020 · P1434", tone="amber", size=14)


def slide_02_roadmap(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能真正跨过 DP 入门门槛！")

    cards = [
        ("01", "三步破冰理解 DP 本质", "暴力递归 → 记忆化搜索 → 递推填表，\n看清 DP 就是“带备忘录的聪明穷举”。", "sky", 64, 158),
        ("02", "DP 四步法与两大前提", "状态定义、转移方程、边界与顺序，\n搞懂最优子结构与无后效性。", "violet", 656, 158),
        ("03", "数字三角形 & 最大子段和", "从二维路径到一维前缀决策，\n拿下洛谷 P1115（含全负数坑点）。", "mint", 64, 348),
        ("04", "LIS、LCS 与记忆化搜索", "掌握 `O(n^{2})` 与二分优化直觉，\n完整 AC 洛谷 P1020 与 P1434 滑雪！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "DP 不是背公式！只要学会**“以 `i` 结尾 / 前 `i` 个元素”**的定义思路，线性 DP 一学就会！", tone="sky", size=18)
    add_footer(s, pno, TOTAL, LABEL)


def slide_03_fib_explosion(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (1/2)", "为什么暴力递归算 `fib(5)` 慢到爆炸？")

    add_card(s, 64, 156, 668, 434, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 176, 612, 26, "粉色节点 = **一模一样被重复计算**的子问题！", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画边（Z-order：背景连线在圆之前）
    edges = [
        (398, 240, 260, 316), (398, 240, 536, 316),
        (260, 316, 176, 396), (260, 316, 344, 396),
        (536, 316, 468, 396), (536, 316, 604, 396),
        (176, 396, 128, 478), (176, 396, 224, 478),
        (344, 396, 304, 478), (344, 396, 384, 478),
        (468, 396, 434, 478), (468, 396, 502, 478),
    ]
    for x1, y1, x2, y2 in edges:
        add_line(s, x1, y1, x2, y2, color="#CBD5E1", width_px=2.0)

    _draw_node(s, 398, 240, 26, "f(5)", tone="sky", size=15)
    _draw_node(s, 260, 316, 26, "f(4)", tone="sky", size=15)
    _draw_node(s, 536, 316, 26, "f(3)", tone="pink", size=15)
    _draw_node(s, 176, 396, 25, "f(3)", tone="pink", size=14.5)
    _draw_node(s, 344, 396, 25, "f(2)", tone="amber", size=14.5)
    _draw_node(s, 468, 396, 25, "f(2)", tone="amber", size=14.5)
    _draw_node(s, 604, 396, 25, "f(1)", tone="slate", size=14.5)
    _draw_node(s, 128, 478, 23, "f(2)", tone="amber", size=13.5)
    _draw_node(s, 224, 478, 23, "f(1)", tone="slate", size=13.5)
    _draw_node(s, 304, 478, 23, "f(1)", tone="slate", size=13.5)
    _draw_node(s, 384, 478, 23, "f(0)", tone="slate", size=13.5)
    _draw_node(s, 434, 478, 23, "f(1)", tone="slate", size=13.5)
    _draw_node(s, 502, 478, 23, "f(0)", tone="slate", size=13.5)

    add_text(s, 96, 526, 604, 44, "只是 `n = 5`，`f(3)` 算了 **2 次**、`f(2)` 算了 **3 次**！\n当 `n = 50` 时，总调用次数超过 **`10^{10}` 次** —— 直接 TLE！", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_card(s, 758, 156, 458, 434, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 788, 182, 398, 28, "第 1 步：暴力递归（`O(2^{n})`）", size=19, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 788, 226, 398,
        [
            "int fib(int n)",
            "{",
            "    if (n <= 1) return n;",
            "    return fib(n - 1) + fib(n - 2);",
            "}",
        ],
        title="step1_naive.cpp", hl_lines=[4],
        size_px=14.2, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_bullets(s, 788, 412, 398, 154, [
        "代码只有 5 行，逻辑完全正确！",
        "但没有“记性”，同样的 `f(k)` 算了一遍又一遍。",
        "**解决思路**：算过一次就存进数组 `memo[n]`，下次直接查表！",
    ], size=15.5, space_after=12)
    add_footer(s, pno, TOTAL, LABEL)


def slide_04_memo_vs_iter(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (2/2)", "第 2 步记忆化搜索 → 第 3 步递推填表")

    add_card(s, 64, 156, 560, 356, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 180, 500, 28, "第 2 步：记忆化搜索（自顶向下）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 94, 224, 500,
        [
            "int memo[Maxn + 5]; // 初始全 -1",
            "int fib(int n)",
            "{",
            "    if (n <= 1) return n;",
            "    if (memo[n] != -1)",
            "        return memo[n]; // 算过直接用!",
            "    memo[n] = fib(n - 1) + fib(n - 2);",
            "    return memo[n];",
            "}",
        ],
        title="step2_memo.cpp", hl_lines=[5, 6, 7],
        size_px=14.0, line_h_px=20.0, head_h=26, pad_y=8, show_ln=False,
    )
    add_text(s, 94, 468, 500, 30, "复杂度：**`O(n)`** · 只需加 3 行备忘录！", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 156, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 180, 500, 28, "第 3 步：递推填表（自底向上）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 224, 500,
        [
            "int dp[Maxn + 5];",
            "dp[0] = 0;",
            "dp[1] = 1;",
            "for (int i = 2; i <= n; i++)",
            "    dp[i] = dp[i - 1] + dp[i - 2];",
            "cout << dp[n] << '\\n';",
        ],
        title="step3_dp.cpp", hl_lines=[4, 5],
        size_px=14.4, line_h_px=24.0, head_h=26, pad_y=10, show_ln=False,
    )
    add_text(s, 686, 468, 500, 30, "复杂度：**`O(n)`** · 零递归开销，绝不爆栈！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 542, 1152, 82, "记忆化搜索和递推填表**数学上完全等价**！新手卡壳时先写暴力递归 → 加上 `memo[]` → 再改 `for` 循环，三步稳稳拿下 DP！", tone="amber", size=17)
    add_footer(s, pno, TOTAL, LABEL)


def slide_05_four_steps(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · DP 方法论", "做每一道 DP 题前，先按“四步法”填空！")

    steps = [
        ("1. 定义状态", "`dp[i]` 代表什么？\n（常用：以 `i` 结尾）", "sky", 64),
        ("2. 转移方程", "最后一步有哪些\n合法来源/决策？", "mint", 360),
        ("3. 边界初值", "最简单的小状态\n直接填几？", "amber", 656),
        ("4. 枚举顺序", "算大状态前保证\n小状态已经算好", "violet", 952),
    ]
    for title, sub, tone, x in steps:
        add_flow_node(s, x, 178, 264, 134, title, sub, tone=tone, title_size=20, sub_size=15)
    for ax in [332, 628, 924]:
        add_arrow(s, ax, 245, ax + 24, 245, color=T.PRIMARY, width_px=2.6)

    add_card(s, 64, 362, 560, 248, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 386, 500, 28, "前提一：最优子结构", size=20, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 94, 428, 500, 152, "大问题的最优解，可以由它拆出来的\n**子问题的最优解**拼出来！\n\n例如：走到 `(i, j)` 的最大路径和，\n一定是 `max(左上最优, 正上最优) + a[i][j]`。", size=16.2, color=T.TEXT, line_spacing=1.55)

    add_card(s, 656, 362, 560, 248, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 386, 500, 28, "前提二：无后效性", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 686, 428, 500, 152, "一旦某个状态 `dp[i]` 的值确定了，\n它**过去是怎么算出来的**，不会影响未来的决策！\n\n就像下棋：只需知道当前棋盘长什么样，\n不用管前 20 步怎么走过来的。", size=16.2, color=T.TEXT, line_spacing=1.55)
    add_footer(s, pno, TOTAL, LABEL)


def slide_06_triangle(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 经典模型 1", "数字三角形（洛谷 P1216）：二维线性 DP 入门")

    add_card(s, 64, 156, 540, 456, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 484, 28, "每次只能向**左下**或**右下**走，求最大路径和", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 先画最优路径箭头背景（7 -> 3 -> 8 -> 7）
    rows_tri = [
        [(334, 250, "7", "mint")],
        [(286, 332, "3", "mint"), (382, 332, "8", "white")],
        [(238, 414, "8", "mint"), (334, 414, "1", "white"), (430, 414, "0", "white")],
        [(190, 496, "2", "white"), (286, 496, "7", "mint"), (382, 496, "4", "white"), (478, 496, "4", "white")],
    ]
    add_line(s, 334, 250, 286, 332, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_line(s, 286, 332, 238, 414, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_line(s, 238, 414, 286, 496, color=T.TONES["mint"]["strong"], width_px=3.0)
    for row in rows_tri:
        for cx, cy, val, tn in row:
            _draw_node(s, cx, cy, 24, val, tone=tn, size=18)

    add_text(s, 92, 550, 484, 34, "最优路径：`7 → 3 → 8 → 7` = **`25`**！", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 634, 156, 582, 456, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 664, 182, 522, 28, "DP 四步法套用模板", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 664, 224, 522, 134, [
        "**状态**：`dp[i][j]` = 走到第 `i` 行第 `j` 列的最大和。",
        "**来源**：只能从左上 `(i-1, j-1)` 或正上 `(i-1, j)` 来。",
        "**答案**：最后一行最大值 `max_{1≤j≤n} dp[n][j]`。",
    ], size=15.8, space_after=8)
    add_code_box(
        s, 664, 368, 522,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 1; j <= i; j++)",
            "        dp[i][j] = max(dp[i - 1][j - 1],",
            "                       dp[i - 1][j]) + a[i][j];",
        ],
        title="triangle_dp.cpp", hl_lines=[3, 4],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 664, 552, 522, 30, "小技巧：从 **1-indexed** 存，第 0 行/列天然是 `0` 不越界！", size=14.8, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    add_footer(s, pno, TOTAL, LABEL)


def slide_07_maxsub_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 转化", "洛谷 P1115：最大子段和（`n ≤ 2 × 10^{5}`）")

    add_card(s, 64, 158, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 182, 500, 28, "题目要求：选一段**非空连续**子数组使和最大", size=19, color=T.TEXT, bold=True)
    add_bullets(s, 94, 226, 500, 200, [
        "给出 `n` 个整数（**可能全是负数！**）。",
        "选出一个非空连续区间 `[l, r]`，使元素之和最大。",
        "例如 `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` → 最大和为 **`6`**（区间 `[4, -1, 2, 1]`）。",
        "枚举 `[l, r]` 需要 `O(n^{2})`，必超时！",
    ], size=16, space_after=12)

    add_card(s, 656, 158, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 182, 500, 28, "神来之笔：定义 **`dp_{i}` = 以 `a[i]` 结尾**的最大和！", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 226, 500, 200, [
        "站在第 `i` 个数面前，你只有**两种选择**：",
        "  • **接上前一段**：`dp[i - 1] + a[i]`（前段是正贡献）",
        "  • **另起炉灶**：只要 `a[i]` 自己（前段拖后腿了！）",
        "转移方程：**`dp[i] = max(dp[i - 1] + a[i], a[i])`**！",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 482, 1152, 128, "为什么不是“前 `i` 个数的最大子段和”？因为**连续**要求必须能接在末尾！\n定义“**以 `i` 结尾**”，就完美满足了衔接性，最后取 **`ans = max_{1≤i≤n} dp[i]`** 即可！\n（警报：全负数时答案可以是负数，所以 **`ans` 必须初始化为 `dp[1]`**，千万别设成 `0`！）", tone="pink", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_08_maxsub_trace(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 手推", "追踪最大子段和：`dp[i - 1] < 0` 时果断抛弃前段！")

    add_card(s, 64, 158, 1152, 344, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 182, 1088, 26, "数组 `a[1..9]` 与对应 `dp[1..9]` 逐格对比：", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 114, 246, 86, 46, "`a[i]`:", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 214, 246, ["-2", "1", "-3", "4", "-1", "2", "1", "-5", "4"],
        cell_w=92, cell_h=48, gap=10,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6", "i=7", "i=8", "i=9"],
        tones=["slate", "white", "white", "mint", "mint", "mint", "mint", "white", "white"], size=19,
    )

    add_text(s, 114, 338, 86, 46, "`dp[i]`:", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 214, 338, ["-2", "1", "-2", "4", "3", "5", "6", "1", "5"],
        cell_w=92, cell_h=48, gap=10,
        indices=["起点", "重开!", "接上", "重开!", "接上", "接上", "峰值!", "接上", "接上"],
        tones=["slate", "amber", "sky", "amber", "sky", "sky", "mint", "sky", "sky"], size=19,
    )

    add_text(
        s, 96, 418, 1088, 60,
        "• `i = 2`：`dp[1] = -2 < 0`，**抛弃 -2**，重开 `dp[2] = 1`！   |   `i = 4`：`dp[3] = -2 < 0`，**抛弃前段**，重开 `dp[4] = 4`！\n"
        "• 随后一路接上 `-1, +2, +1`，在 **`i = 7`** 达到全局最大值 **`dp[7] = 6`**（即子段 **`[4, -1, 2, 1]`**）！",
        size=15.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55,
    )

    add_callout(s, 64, 536, 1152, 82, "这个算法也叫 **Kadane 算法**，时间 **`O(n)`**！\n进阶思考：因为 `dp[i]` 只用到 `dp[i - 1]`，甚至可以只开一个变量 `cur` 滚着算（空间 `O(1)`）！", tone="sky", size=17)
    add_footer(s, pno, TOTAL, LABEL)


def slide_09_p1115_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码", "洛谷 P1115：最大子段和 完整 C++17 代码")

    add_code_box(
        s, 64, 152, 650, P1115_CODE,
        title="p1115_max_subarray.cpp", hl_lines=[14, 15, 18, 19],
        size_px=14.0, line_h_px=18.8, head_h=26, pad_y=8,
    )

    add_card(s, 744, 152, 472, 224, tone="pink", radius=16)
    add_text(s, 774, 178, 412, 28, "全负数陷阱：别写 `ans = 0`！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 774, 218, 412, 134, "如果输入是 `[-5, -2, -9]`：\n题目要求**非空**子段，正确输出是 **`-2`**。\n若把 `ans` 初始化成 `0`，就会错误输出 `0`！\n务必写成 **`ans = dp[1]`**，并开 **`ll`** 防爆！", size=15.8, color=T.TEXT, line_spacing=1.52)

    add_card(s, 744, 398, 472, 224, tone="mint", radius=16)
    add_text(s, 774, 424, 412, 28, "和第 7 讲前缀和也能联动！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 774, 464, 412, 134, "最大子段和 = **`max(s[r] - min_{l≤r} s[l - 1])`**。\n无论用前缀和贪心还是线性 DP，\n本质上都是在每一步丢掉**负数拖累**！\n时间 **`O(n)`** · 空间 **`O(n)`**", size=15.8, color=T.TEXT, line_spacing=1.52)
    add_footer(s, pno, TOTAL, LABEL)


def slide_10_lis_dp(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型", "最长上升子序列 LIS：经典 `O(n^{2})` DP 写法")

    add_card(s, 64, 156, 1152, 92, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 170, 1088, 64, "先分清两个词：**子串**（必须连续）vs **子序列**（可以跳着选，只要保持原来先后顺序！）\n如 `[3, 1, 4, 2, 5]` 中，`[1, 2, 5]` 是长度为 **3** 的严格上升子序列！", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_code_box(
        s, 64, 272, 624,
        [
            "int ans = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    dp[i] = 1; // 至少包含自己",
            "    for (int j = 1; j < i; j++)",
            "        if (a[j] < a[i])",
            "            dp[i] = max(dp[i], dp[j] + 1);",
            "    ans = max(ans, dp[i]);",
            "}",
        ],
        title="lis_on2.cpp", hl_lines=[4, 6, 7],
        size_px=14.4, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 718, 272, 498, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 748, 296, 438, 28, "手推 `[3, 1, 4, 2, 5]`：", size=19, color=T.PRIMARY_DARK, bold=True)
    add_array_strip(
        s, 0, 354, ["3", "1", "4", "2", "5"],
        cell_w=72, cell_h=44, gap=10,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5"],
        tones=["sky", "mint", "sky", "mint", "mint"], size=19,
        center_in=(718, 498),
    )
    add_array_strip(
        s, 0, 432, ["1", "1", "2", "2", "3"],
        cell_w=72, cell_h=44, gap=10,
        indices=["dp_{1}", "dp_{2}", "dp_{3}", "dp_{4}", "dp_{5}"],
        tones=["slate", "slate", "sky", "sky", "amber"], size=19,
        center_in=(718, 498),
    )
    add_text(s, 748, 498, 438, 44, "状态：`dp[i]` = **以 `a[i]` 结尾**的 LIS 长度\n最终答案：`ans = max(dp[i]) = 3`", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_callout(s, 64, 586, 1152, 54, "痛点：`O(n^{2})` 只适合 `n ≤ 5000`；当 **`n = 10^{5}`**（如洛谷 P1020）怎么办？下页看二分飞跃！", tone="sky", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_11_lis_bs(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 二分优化", "从 `O(n^{2})` 到 `O(n log n)`：让尾巴越小越好！")

    add_card(s, 64, 156, 1152, 112, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 170, 1088, 84,
        "核心数组 **`d[k]`**：长度为 `k` 的所有上升子序列中，**最小的结尾数字**！\n"
        "贪心直觉：**同样长度，尾巴越小，后面能接上新数的机会越大！** 而且 **`d[]` 必然严格单调递增** → 可以二分！",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55,
    )

    add_table(
        s, 64, 294, 1152, 238,
        headers=["读入 `a[i]`", "二分查找动作（`lower_bound` 找首个 `≥ a[i]`）", "更新后的 `d[]` 数组", "当前长度 `len`"],
        rows=[
            ["`3`", "接在末尾", "`[3]`", "1"],
            ["`1`", "替换首个 `≥ 1` 的元素 `3`", "`[1]`（更好接！）", "1"],
            ["`4`", "比 `1` 大，接在末尾", "`[1, 4]`", "2"],
            ["`2`", "替换首个 `≥ 2` 的元素 `4`", "`[1, 2]`（更好接！）", "2"],
            ["`5`", "比 `2` 大，接在末尾", "`[1, 2, 5]`", "**3**"],
        ],
        col_widths=[140, 440, 380, 192],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "amber", None, "amber", "mint"],
    )

    add_callout(s, 64, 558, 1152, 68, "特别注意：**`d[]` 的最终长度就是精确的 LIS 长度**，但 `d[]` 里的元素**不一定**是一个真实的原序列子序列！", tone="pink", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_12_p1020_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 转化", "洛谷 P1020：导弹拦截（NOIP 经典双问）")

    add_card(s, 64, 158, 560, 212, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 180, 500, 28, "第 1 问：一套系统最多拦截几发？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 94, 218, 500, 130, "规则：后一发高度**不能高于**前一发（`≤`）。\n等价于：**最长不上升子序列**！\n样例：`389, 300, 299, 170, 158, 65` → **`6`**！", size=16, color=T.TEXT, line_spacing=1.55)

    add_card(s, 656, 158, 560, 212, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 180, 500, 28, "第 2 问：最少需要配备几套系统？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 686, 218, 500, 130, "由 **Dilworth 定理**（链划分 = 最长反链）：\n最少不上升序列数 = **最长严格上升子序列**！\n样例：`207, 299`（或 `155, 170`）→ **`2`**！", size=16, color=T.TEXT, line_spacing=1.55)

    add_table(
        s, 64, 400, 1152, 224,
        headers=["LIS 变种（`O(n log n)` 速查）", "允许相等？", "二分函数（在 `d[1..len]` 中查找）", "`d[]` 单调性"],
        rows=[
            ["最长**严格上升**（P1020 第 2 问）", "否（`<`）", "`lower_bound(d+1, d+len+1, x)`", "严格递增"],
            ["最长**不下降**", "是（`≤`）", "`upper_bound(d+1, d+len+1, x)`", "不降"],
            ["最长**不上升**（P1020 第 1 问）", "是（`≥`）", "`upper_bound(d+1, d+len+1, x, greater<int>())`", "不升"],
            ["最长**严格下降**", "否（`>`）", "`lower_bound(d+1, d+len+1, x, greater<int>())`", "严格递减"],
        ],
        col_widths=[340, 136, 512, 164],
        header_size=15, cell_size=14.6,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "sky", None],
    )
    add_footer(s, pno, TOTAL, LABEL)


def slide_13_p1020_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 代码", "洛谷 P1020：导弹拦截 完整 C++17 代码（`O(n log n)`）")

    add_code_box(
        s, 64, 148, 564, P1020_CODE[:18],
        title="p1020_missile (1/2).cpp", hl_lines=[8, 9, 13, 14, 15],
        size_px=13.8, line_h_px=20.0, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1020_CODE[18:],
        title="p1020_missile (2/2).cpp", hl_lines=[4, 5, 6, 10],
        size_px=13.8, line_h_px=21.0, head_h=28, pad_y=8, start_ln=19,
    )

    add_callout(s, 64, 592, 1152, 56, "注意本题**不给 `n`**，需用 `while (cin >> x)` 读到 EOF  |  样例输出 **`6`** 和 **`2`**", tone="mint", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_14_lcs_concept(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 模型", "最长公共子序列 LCS：两个字符串的二维 DP")

    add_card(s, 64, 156, 560, 304, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 180, 500, 28, "状态定义：`dp[i][j]`", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 224, 500, 210, [
        "给定字符串 `s[1..n]` 与 `t[1..m]`。",
        "**`dp[i][j]`** = **`s` 前 `i` 个** 与 **`t` 前 `j` 个**的最长公共子序列长度。",
        "看末尾 `s[i]` 与 `t[j]` 是否相等：",
        "  • **相等**：双双配对，左上角 **`+1`**！",
        "  • **不等**：至少扔掉一个末尾，取上/左较大！",
    ], size=15.8, space_after=10)

    add_card(s, 656, 156, 560, 304, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 180, 500, 28, "核心转移代码（`O(n × m)`）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 222, 500,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 1; j <= m; j++)",
            "    {",
            "        if (s[i] == t[j])",
            "            dp[i][j] = dp[i - 1][j - 1] + 1;",
            "        else",
            "            dp[i][j] = max(dp[i - 1][j],",
            "                           dp[i][j - 1]);",
            "    }",
        ],
        title="lcs_dp.cpp", hl_lines=[4, 5, 7, 8],
        size_px=13.8, line_h_px=19.6, head_h=26, pad_y=6, show_ln=False,
    )

    add_callout(s, 64, 490, 1152, 122, "同样推荐 **1-indexed**：第 0 行和第 0 列代表“空串”，天然全为 `0`，不用任何特判！\n拓展：如果两个序列都是 `1..n` 的**排列**（洛谷 P1439），LCS 可以用位置映射转化为 **`O(n log n)` 的 LIS**！", tone="violet", size=16.8)
    add_footer(s, pno, TOTAL, LABEL)


def slide_15_lcs_grid(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 手推", "二维填表手推：`s = \"ABCB\"` vs `t = \"BDCB\"`")

    add_card(s, 64, 156, 610, 444, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 554, 26, "绿色格子表示 **`s[i] == t[j]`**（斜左上 `+1`）", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 142, 224,
        values=[
            ["0", "0", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
            ["0", "1", "1", "1", "1"],
            ["0", "1", "1", "2", "2"],
            ["0", "1", "1", "2", "3"],
        ],
        cell_size=64, gap=6,
        highlights={
            (2, 1): "mint", (2, 4): "mint",
            (3, 3): "mint",
            (4, 1): "mint", (4, 4): "amber",
        },
        row_labels=["∅", "A", "B", "C", "B"],
        col_labels=["∅", "B", "D", "C", "B"],
        font_size=22, label_size=16,
    )

    add_card(s, 704, 156, 512, 444, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 734, 184, 452, 28, "怎么读出具体的公共子序列？", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 734, 232, 452, 290, [
        "从右下角 **`dp[4][4] = 3`** 倒推回去！",
        "`s[4] == t[4] == 'B'` → 记下 **`'B'`**，\n走斜左上到 `(3, 3)`。",
        "`s[3] == t[3] == 'C'` → 记下 **`'C'`**，\n走斜左上到 `(2, 2)`。",
        "`s[2] != t[2]` → 往左到 `(2, 1)`，\n`'B' == 'B'` → 记下 **`'B'`**！",
        "倒过来拼：**`\"BCB\"`**，长度正是 **3**！",
    ], size=15.8, bullet_color=T.TONES["amber"]["strong"], space_after=14)
    add_footer(s, pno, TOTAL, LABEL)


def slide_16_p1434_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 例题 3 转化", "洛谷 P1434：滑雪 —— 为什么这题必须用记忆化搜索？")

    add_card(s, 64, 156, 540, 444, tone="white", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 92, 178, 484, 26, "示例 3×3 高度图（只能往**严格更低**的四邻格滑）", size=15.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 176, 226,
        values=[
            ["1", "2", "3"],
            ["8", "9", "4"],
            ["7", "6", "5"],
        ],
        cell_size=82, gap=10,
        highlights={(1, 1): "amber", (1, 0): "mint", (2, 0): "sky", (2, 1): "sky", (2, 2): "sky", (1, 2): "sky", (0, 2): "sky", (0, 1): "sky", (0, 0): "pink"},
        font_size=24,
    )
    add_text(s, 92, 514, 484, 58, "从最高点 **`9`** 出发，螺旋滑到 **`1`**：\n`9 → 8 → 7 → 6 → 5 → 4 → 3 → 2 → 1`，共 **9** 格！", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 634, 156, 582, 444, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 664, 184, 522, 28, "为什么不用普通 `for` 循环填表？", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 664, 232, 522, 240, [
        "路径可能**上下左右拐来拐去**，找不到简单的按行/按列 `for` 顺序！",
        "但高度要求 **`h[nx][ny] < h[x][y]`**（严格递减）！",
        "这就保证了**永远不可能滑回自己**（构成有向无环图 DAG，满足无后效性）！",
        "**最优解法**：记忆化搜索 `dfs(x, y)` = 从 `(x, y)` 出发的最长滑行距离！",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=14)
    add_callout(s, 664, 502, 522, 66, "转移：`dp[x][y] = 1 + max(dp[nx][ny])`", tone="mint", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_17_p1434_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 例题 3 代码", "洛谷 P1434：滑雪 完整 C++17 代码（记忆化搜索）")

    add_code_box(
        s, 64, 148, 564, P1434_CODE[:23],
        title="p1434_ski (1/2).cpp", hl_lines=[10, 11, 18, 19, 21],
        size_px=13.4, line_h_px=17.4, head_h=26, pad_y=6,
    )
    add_code_box(
        s, 648, 148, 568, P1434_CODE[23:],
        title="p1434_ski (2/2).cpp", hl_lines=[7, 8, 9, 10],
        size_px=14.0, line_h_px=20.4, head_h=28, pad_y=8, start_ln=24,
    )

    add_callout(s, 64, 596, 1152, 52, "每个格子 `(x, y)` 只会被真正计算 **1 次**！总时间复杂度 **`O(R × C)`**！", tone="mint", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_18_iter_vs_memo(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "10 · 递推 vs 记搜", "写 DP 时，到底该用 `for` 填表还是记忆化搜索？")

    add_table(
        s, 64, 166, 1152, 316,
        headers=["对比维度", "递推填表（自底向上）", "记忆化搜索（自顶向下）"],
        rows=[
            ["思考方式", "先找枚举顺序，从小推到大", "只管写“大问题怎么调小问题”"],
            ["运行速度与栈", "**无递归开销**，不会爆栈", "略慢一点，极深时可能栈溢出"],
            ["空间滚动优化", "**容易**（如只保留上一行）", "一般需要完整保留 `dp` 数组"],
            ["最擅长题型", "数字三角形、最大子段和、LIS、LCS", "**滑雪（DAG）**、树形 DP、数位 DP"],
        ],
        col_widths=[220, 466, 466],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "violet"],
    )

    add_callout(s, 64, 516, 1152, 102, "黄金法则：**拓扑顺序一眼看清 → 写 `for` 递推**；**状态转移方向不规则（但保证无环）→ 写记忆化搜索！**", tone="amber", size=17.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_19_cheatsheet(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "10 · 模型汇总", "线性 DP 五大经典模型一页速查表")

    add_table(
        s, 64, 158, 1152, 444,
        headers=["模型名称", "状态定义", "核心转移方程", "复杂度", "易错点"],
        rows=[
            ["数字三角形 (P1216)", "`dp[i][j]` 走到\n`(i, j)` 的最大和", "`max(dp[i-1][j-1],`\n`dp[i-1][j]) + a[i][j]`", "`O(n^{2})`", "1-indexed\n省去边界特判"],
            ["最大子段和 (P1115)", "`dp[i]` 以 `a[i]`\n结尾的最大和", "`max(dp[i-1] + a[i],`\n`a[i])`", "`O(n)`", "全负数时 `ans`\n别初始化成 `0`"],
            ["LIS / P1020", "`dp[i]` 以 `a[i]`\n结尾的最长长度", "`dp[j]+1` 或 `d[]` 二分\n`lower`/`upper_bound`", "`O(n log n)`", "分清严格 `<`\n与非严格 `≤`"],
            ["LCS 最长公共子序列", "`dp[i][j]` 前 `i, j`\n个字符的 LCS", "相等 `+1`，否则取\n`max(上, 左)`", "`O(n × m)`", "区分连续子串\n与跳跃子序列"],
            ["滑雪 DAG (P1434)", "`dp[x][y]` 从该格\n出发的最长距离", "`1 + max(dfs(nx, ny))`\n(`h[nx][ny] < h[x][y]`)", "`O(R × C)`", "别忘判\n`if (dp[x][y])`"],
        ],
        col_widths=[216, 206, 316, 148, 266],
        header_size=15.5, cell_size=14.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "amber", "violet", None],
    )
    add_footer(s, pno, TOTAL, LABEL)


def slide_20_pitfalls(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "11 · 避坑清单", "新手写动态规划最容易踩的 6 个坑")

    pitfalls = [
        ("1", "最大子段和初值设 `0`", "全负数输入时会输出错误 `0`！务必写成 **`ans = dp[1]`** 并开 **`ll`**。", "pink"),
        ("2", "LIS 混淆 `<` 与 `≤`", "严格上升用 `lower_bound`，不下降用 `upper_bound`！", "amber"),
        ("3", "把 `d[]` 当真实子序列", "二分优化里的 `d[]` **只有长度绝对正确**，内容可能已打乱。", "sky"),
        ("4", "记搜忘判已计算", "漏写 **`if (dp[x][y]) return dp[x][y];`**\n直接退回 `O(2^{n})` TLE！", "pink"),
        ("5", "枚举顺序颠倒", "递推若用了未算出的格子，结果全错！\n必要时检查 DAG 依赖顺序。", "amber"),
        ("6", "下标 `i - 1` 越界", "线性 DP 和 LCS 一律 **1-indexed**，\n第 0 行/列天然留作边界！", "violet"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, pno, TOTAL, LABEL)


def slide_21_summary(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "12 · 本讲总结与题单", "一页回顾第 24 讲 & 课后必刷线性 DP 题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "第 24 讲四大核心收获", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**破冰三部曲**：暴力递归 → 记忆化搜索 → 递推填表。",
        "**DP 四步法**：状态定义、转移方程、边界初值、枚举顺序。",
        "**三大经典模型**：最大子段和、LIS（含二分）、LCS。",
        "**实战思维**：顺序清晰写填表，无环难排序写记忆化搜索！",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "课后必刷线性 DP 题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1216", "数字三角形", "二维 DP 入门"],
            ["P1115", "最大子段和", "以 `i` 结尾 + 全负数"],
            ["P1020", "导弹拦截", "LIS 双问 + `O(n log n)`"],
            ["P1439", "两个排列的 LCS", "LCS 转 LIS 进阶"],
            ["P1434", "滑雪", "DAG 记忆化搜索"],
        ],
        col_widths=[96, 200, 208],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 25 讲）：**背包 DP 全家桶**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "恭喜正式跨入动态规划（DP）的大门！把这 5 道经典题手敲一遍，你就会彻底爱上 DP！", tone="mint", size=17)
    add_footer(s, pno, TOTAL, LABEL)


SLIDES = [
    slide_01_cover,
    slide_02_roadmap,
    slide_03_fib_explosion,
    slide_04_memo_vs_iter,
    slide_05_four_steps,
    slide_06_triangle,
    slide_07_maxsub_intro,
    slide_08_maxsub_trace,
    slide_09_p1115_code,
    slide_10_lis_dp,
    slide_11_lis_bs,
    slide_12_p1020_intro,
    slide_13_p1020_code,
    slide_14_lcs_concept,
    slide_15_lcs_grid,
    slide_16_p1434_intro,
    slide_17_p1434_code,
    slide_18_iter_vs_memo,
    slide_19_cheatsheet,
    slide_20_pitfalls,
    slide_21_summary,
]


def build():
    assert len(SLIDES) == TOTAL, f"Expected {TOTAL} slides, got {len(SLIDES)}"
    prs = new_deck()
    for idx, fn in enumerate(SLIDES, 1):
        fn(prs, idx)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
