"""生成第 25 讲 PPTX：背包 DP 全家桶（CinnamoFan 天空浅蓝白主题，20 页）."""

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

TOTAL = 20
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 25 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "25-背包DP全家桶.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1048_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxt 1000",
    "#define Maxn 100",
    "using namespace std;",
    "int w[Maxn + 5], v[Maxn + 5];",
    "int dp[Maxt + 5];",
    "int main()",
    "{",
    "    int T, M;",
    "    cin >> T >> M;",
    "    for (int i = 1; i <= M; i++)",
    "        cin >> w[i] >> v[i];",
    "    for (int i = 1; i <= M; i++)",
    "        for (int j = T; j >= w[i]; j--)",
    "            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
    "    cout << dp[T] << '\\n';",
    "    return 0;",
    "}",
]

P1616_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxt 10000000",
    "#define Maxn 10000",
    "using namespace std;",
    "typedef long long ll;",
    "int w[Maxn + 5], v[Maxn + 5];",
    "ll dp[Maxt + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int t, m;",
    "    cin >> t >> m;",
    "    for (int i = 1; i <= m; i++)",
    "        cin >> w[i] >> v[i];",
    "    for (int i = 1; i <= m; i++)",
    "        for (int j = w[i]; j <= t; j++)",
    "            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
    "    cout << dp[t] << '\\n';",
    "    return 0;",
    "}",
]

P1776_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 40000",
    "using namespace std;",
    "typedef long long ll;",
    "ll dp[Maxw + 5];",
    "void pack(int cw, ll cv, int W)",
    "{",
    "    for (int j = W; j >= cw; j--)",
    "        dp[j] = max(dp[j], dp[j - cw] + cv);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, W;",
    "    cin >> n >> W;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int v, w, m;",
    "        cin >> v >> w >> m;",
    "        for (int k = 1; k <= m; k *= 2)",
    "        {",
    "            ll cw = (ll)k * w;",
    "            if (cw <= W)",
    "                pack((int)cw, (ll)k * v, W);",
    "            m -= k;",
    "        }",
    "        if (m > 0)",
    "        {",
    "            ll cw = (ll)m * w;",
    "            if (cw <= W)",
    "                pack((int)cw, (ll)m * v, W);",
    "        }",
    "    }",
    "    cout << dp[W] << '\\n';",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 25 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "背包 DP\n全家桶", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Knapsack Dynamic Programming", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "从 01 背包倒序、完全背包正序到二进制拆分，\n一次打通竞赛 DP 最经典的“容量决策”模型！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "01 背包倒序", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "完全背包正序", tone="mint", size=15)
    add_chip(s, 408, 536, 158, 38, "二进制拆分", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心口诀预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 780, 214, 394, 72, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 224, 362, 52, "01 背包（每件最多选 1 次）\n一维容量 **倒序** 枚举：`j = V → w_{i}`", size=15.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_rect(s, 780, 302, 394, 72, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 312, 362, 52, "完全背包（每件可无限选）\n一维容量 **正序** 枚举：`j = w_{i} → V`", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_rect(s, 780, 390, 394, 92, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 400, 362, 72, "多重背包（每件最多 `m_{i}` 次）\n按 `1, 2, 4, ..., rest` 拆成 `O(log m_{i})` 包\n全部丢进 **01 背包** 一起算！", size=15, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_chip(s, 786, 512, 382, 38, "配套：P1048 采药 · P1616 · P1776 宝物筛选", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大背包技能？")

    cards = [
        ("01", "01 背包：二维 → 一维", "理解 `dp_{i,j}` 状态与选/不选决策，\n彻底弄懂为什么一维必须 **倒序枚举**。", "sky", 64, 158),
        ("02", "完全背包：无限次拿取", "只需把内层循环改成 **正序**，\n搞定 P1616《疯狂的采药》与 `ll` 防爆。", "mint", 656, 158),
        ("03", "多重背包：二进制拆分", "把数量 `m_{i}` 拆成 `1, 2, 4, ..., rest`，\n复杂度骤降至 `O(V log m_{i})`（P1776）。", "violet", 64, 348),
        ("04", "恰好装满与方案数变形", "掌握 `dp` 初值技巧（`0` vs `-INF`）\n以及组合数 vs 排列数的循环顺序！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "背包是 **动态规划** 最高频的基础模型：学会“选或不选”与“枚举顺序”，后面做 DP 就如鱼得水！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_01_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 01 背包概念", "每件物品最多选 1 次：二维状态定义与转移方程")

    add_card(s, 64, 156, 552, 260, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 496, 30, "状态定义（二维视角最直观）", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 496, 174, [
        "`n` 件物品，背包总容量 `V`；第 `i` 件重量 `w_{i}`、价值 `v_{i}`。",
        "**`dp_{i,j}`**：只考虑前 `i` 件物品、总重量 **不超过 `j`** 时的最大价值。",
        "最终答案：**`dp_{n,V}`**。",
    ], size=16.5, space_after=12)

    add_card(s, 640, 156, 576, 260, tone="sky", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 668, 180, 520, 30, "第 `i` 件物品只有两种选择：不选 / 选", size=20, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 668, 220, 520, 138, "情况 1：**不选** 第 `i` 件（容量不够时只能这样）\n`dp_{i,j} = dp_{i-1,j}`\n情况 2：**选** 第 `i` 件（前提 `j ≥ w_{i}`）\n`dp_{i,j} = dp[i-1][j-w[i]] + v_{i}`", size=16.5, color=T.TEXT, line_spacing=1.40)
    add_chip(s, 668, 366, 520, 36, "两情况取 `max` → 每件物品只决策 0 或 1 次！", tone="mint", size=15)

    add_code_box(
        s, 64, 438, 1152,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 0; j <= V; j++)",
            "    {",
            "        dp[i][j] = dp[i - 1][j];                    // 不选第 i 件",
            "        if (j >= w[i])",
            "            dp[i][j] = max(dp[i][j], dp[i - 1][j - w[i]] + v[i]);  // 选第 i 件",
            "    }",
        ],
        title="knapsack_01_2d.cpp", hl_lines=[4, 6],
        size_px=14.4, line_h_px=21.5, head_h=28, pad_y=8,
    )
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_01_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 01 背包手推", "极小例子填表：`V = 5`，3 件物品 `(w=2,v=3) (3,4) (4,5)`")

    add_card(s, 64, 154, 1152, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 174, 1092, 26, "每一行只依赖 **上一行** 左上方的值；下面高亮 `i=2, j=5` 的转移过程：", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_grid(
        s, 134, 224,
        values=[
            ["0", "0", "0", "0", "0", "0"],
            ["0", "0", "3", "3", "3", "3"],
            ["0", "0", "3", "4", "4", "7"],
            ["0", "0", "3", "4", "5", "7"],
        ],
        cell_size=62, gap=8,
        row_labels=["i=0", "i=1", "i=2", "i=3"],
        col_labels=["j=0", "j=1", "j=2", "j=3", "j=4", "j=5"],
        highlights={
            (1, 2): "amber",
            (1, 5): "sky",
            (2, 5): "mint",
            (3, 5): "violet",
        },
        font_size=20, label_size=14,
    )

    add_card(s, 646, 236, 534, 286, tone="sky", radius=14)
    add_text(s, 676, 258, 474, 28, "拆解 `dp_{2,5}`（`w_{2}=3, v_{2}=4`）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 676, 300, 474, 200, [
        "蓝色 **不选**：看正上方 `dp_{1,5} = 3`。",
        "黄色 **选它**：看左上方 `dp_{1,5-3} = dp_{1,2} = 3`，加上 `v_{2}=4` 得 **`7`**！",
        "绿色取 `max(3, 7) = 7`！",
        "紫色最终答案 **`dp_{3,5} = 7`**（选第 1、2 件）。",
    ], size=15.5, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.36)

    add_callout(s, 64, 588, 1152, 62, "观察核心规律：**计算第 `i` 行时，永远只读取第 `i-1` 行下标 `≤ j` 的格子！** 这就是一维压缩的前提！", tone="mint", size=17)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_01_1d_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 一维滚动优化", "灵魂拷问：一维 01 背包为什么 **必须倒序** 枚举容量？")

    # 左卡：倒序（正确）
    add_card(s, 64, 156, 560, 404, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 504, 30, "正确做法：倒序 `j = 5 → 2`（物品 `w=2, v=3`）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 92, 214, 504, 24, "先更新右边 `dp_{5}`，此时左边 `dp_{3}` 还是 **旧值**！", size=15, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    # 先画背景箭头（Z-order 在 array strip 之下/上方不穿字）
    add_array_strip(
        s, 0, 290, ["0", "0", "0", "0", "0", "0"],
        cell_w=68, cell_h=48, gap=8,
        indices=["j=0", "1", "2", "3", "4", "5"],
        tones=["slate", "slate", "slate", "amber", "slate", "mint"], size=18,
        center_in=(64, 560),
    )
    add_arrow(s, 384, 344, 536, 344, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_text(s, 92, 358, 504, 26, "更新 `dp_{5}` 读取 `dp_{3}`（上一行旧值 `0`）→ 仅选 **1 次**！", size=14.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 424, ["0", "0", "3", "3", "3", "3"],
        cell_w=68, cell_h=48, gap=8,
        indices=["j=0", "1", "2", "3", "4", "5"],
        tones=["white", "white", "sky", "sky", "sky", "mint"], size=18,
        center_in=(64, 560),
    )
    add_text(s, 92, 492, 504, 48, "最终结果全为 `3`（正确！）：\n`dp_{4} = dp_{2} + 3 = 0 + 3 = 3`", size=15.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    # 右卡：正序（错误）
    add_card(s, 656, 156, 560, 404, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 180, 504, 30, "错误做法：正序 `j = 2 → 5`（物品 `w=2, v=3`）", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 684, 214, 504, 24, "先改写了 `dp_{2} = 3`，算 `dp_{4}` 时读到了 **本行新值**！", size=15, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 290, ["0", "0", "3", "3", "6", "6"],
        cell_w=68, cell_h=48, gap=8,
        indices=["j=0", "1", "2", "3", "4", "5"],
        tones=["white", "white", "pink", "white", "pink", "pink"], size=18,
        center_in=(656, 560),
    )
    add_arrow(s, 898, 344, 1050, 344, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_text(s, 684, 358, 504, 26, "`dp_{4} = dp_{2} + 3 = 3 + 3 = 6`（同一件被拿了 **2 次**！）", size=14.8, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 696, 412, 480, 114, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=12)
    add_text(s, 716, 424, 440, 90, "错因总结：覆盖太早！\n`j` 从小到大走时，左边的格子已经被第 `i` 件\n物品污染过了，再加一次就变成“拿两件”了！", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_callout(s, 64, 588, 1152, 62, "一句话记牢：**01 背包倒序保护左侧旧状态**；等一会儿讲完全背包，你会发现正序刚好就是它想要的！", tone="sky", size=17.5)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_01_template(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 二维 vs 一维对比", "去掉第一维 `i`，空间从 `O(nV)` 骤降至 `O(V)`")

    add_card(s, 64, 156, 560, 380, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 30, "二维写法（`O(nV)` 空间，便于调试输出方案）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 224, 504,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 0; j <= V; j++)",
            "    {",
            "        dp[i][j] = dp[i - 1][j];",
            "        if (j >= w[i])",
            "            dp[i][j] = max(dp[i][j],",
            "                dp[i - 1][j - w[i]] + v[i]);",
            "    }",
        ],
        title="01_2d.cpp", hl_lines=[2, 6, 7],
        size_px=14.4, line_h_px=23.5, head_h=28, pad_y=10,
    )
    add_text(s, 92, 488, 504, 32, "空间较大，但回溯选择了哪些物品非常直观。", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 156, 560, 380, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 30, "一维滚动写法（竞赛标配，`O(V)` 空间）", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 224, 504,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = V; j >= w[i]; j--)",
            "        dp[j] = max(dp[j],",
            "                    dp[j - w[i]] + v[i]);",
            "// j < w[i] 时自动保留旧值 dp[j]!",
        ],
        title="01_1d.cpp", hl_lines=[2, 3, 4],
        size_px=14.4, line_h_px=26.5, head_h=28, pad_y=12,
    )
    add_text(s, 684, 488, 504, 32, "下界直接写成 `j >= w[i]`，无需再写 `if` 判断！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 568, 1152, 72, "时间复杂度都是 **`O(nV)`**，但一维写法代码更短、缓存命中率更高、不会爆内存！", tone="amber", size=17.5)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_p1048_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 转化", "洛谷 P1048：采药（01 背包教科书入门题）")

    add_card(s, 64, 156, 560, 250, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 504, 30, "题目描述（`T ≤ 1000, M ≤ 100`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 164, [
        "总共有采药时间 **`T`**，山洞里有 **`M`** 株草药。",
        "每株草药采摘耗时 `w_{i}`，价值 `v_{i}`；每株最多采 **1 次**。",
        "求时间不超过 `T` 时能获得的 **最大总价值**。",
    ], size=16.5, space_after=12)

    add_table(
        s, 656, 156, 560, 250,
        headers=["题目概念", "01 背包映射"],
        rows=[
            ["总时间 `T`", "背包总容量 `V`"],
            ["草药数量 `M`", "物品个数 `n`"],
            ["每株耗时 `w_{i}`", "物品重量 `w_{i}`"],
            ["每株价值 `v_{i}`", "物品价值 `v_{i}`"],
        ],
        col_widths=[280, 280],
        header_size=16, cell_size=16,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", None],
    )

    add_card(s, 64, 434, 1152, 194, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 456, 1088, 28, "官方样例手推：`T = 70, M = 3` → 三株草药 `(71, 100), (69, 1), (1, 2)`", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_bullets(s, 110, 498, 1060, 112, [
        "第 1 株耗时 `71 > 70`，**根本装不下**（内层 `for (j = 70; j >= 71; j--)` 直接跳过）。",
        "第 2、3 株总耗时 `69 + 1 = 70 ≤ 70`，全部采摘，价值 `1 + 2 = 3` → 输出 **`3`**！",
    ], size=16.8, bullet_color=T.PRIMARY, space_after=10)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p1048_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "洛谷 P1048：采药 完整 C++17 代码（AC 模板）")

    add_code_box(
        s, 64, 154, 650, P1048_CODE,
        title="p1048_herbs.cpp", hl_lines=[6, 13, 14, 15],
        size_px=14.6, line_h_px=22.4, head_h=30, pad_y=12,
    )

    add_card(s, 744, 154, 472, 218, tone="mint", radius=16)
    add_text(s, 774, 180, 412, 28, "复杂度 & 边界检查", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 774, 224, 412, 128, [
        "时间：**`O(MT)`**（`100 × 1000 = 10^{5}`，秒过！）。",
        "空间：**`O(T)`**（全局 `dp` 默认全 0）。",
        "若某株耗时 `w_{i} > T`，循环自动不执行，安全！",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 744, 396, 472, 224, tone="violet", radius=16)
    add_text(s, 774, 422, 412, 28, "为什么全局数组省心？", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 774, 464, 412, 134, "C++ 中定义在 `main()` 外面的全局数组\n自动初始化为 **`0`**，不会出现局部变量\n随机垃圾值导致 WA 的惨剧，且不怕爆栈！", size=16.5, color=T.TEXT, line_spacing=1.55)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_unbounded_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 完全背包概念", "每件物品 **无限次拿取**：为什么一维要改成正序？")

    add_card(s, 64, 156, 560, 224, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 504, 30, "从 01 到完全，方程只改了一个下标！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 92, 226, 504, 132, "01 背包（不能重复选第 `i` 件）：\n`dp[i][j] = max(dp[i-1][j], dp[i-1][j-w[i]] + v[i])`\n完全背包（选了第 `i` 件还能再选第 `i` 件！）：\n**`dp[i][j] = max(dp[i-1][j], dp[i][j-w[i]] + v[i])`**", size=14.6, color=T.TEXT, line_spacing=1.52)

    add_card(s, 656, 156, 560, 224, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 30, "正序更新恰好对应 `dp[i][j - w[i]]`！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 226, 504, 134, [
        "因为 `j` 从小到大走，算 `dp_{j}` 时，左边的 **`dp[j - w[i]]`** 已经是 **本层更新过的新值**！",
        "它代表“已经考虑过选 0、1、2... 次第 `i` 件”。",
        "再 `+ v_{i}` 就是顺理成章地再拿 1 次！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.36)

    # 下半可视化条
    add_card(s, 64, 408, 1152, 224, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 428, 1088, 26, "示例：只有 1 种物品 `(w=2, v=3)`，容量 `V=6`，正序 `j = 2 → 6` 自动拿满 3 件！", size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 492, ["0", "0", "3", "3", "6", "6", "9"],
        cell_w=92, cell_h=48, gap=14,
        indices=["j=0", "j=1", "j=2 (1件)", "j=3", "j=4 (2件)", "j=5", "j=6 (3件)"],
        tones=["slate", "white", "sky", "white", "mint", "white", "violet"], size=19,
        center_in=(64, 1152),
    )
    add_arrow(s, 540, 550, 680, 550, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 750, 550, 892, 550, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_text(s, 96, 566, 1088, 34, "每往右走 `w=2` 格，就在上一格的新值上再 **`+3`**：`0 → 3 → 6 → 9`！", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_01_vs_unbounded(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 终极对比", "01 背包 vs 完全背包：核心代码只差一行循环方向！")

    add_card(s, 64, 156, 560, 210, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 28, "01 背包（倒序）", size=19, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 216, 504,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = V; j >= w[i]; j--)  // 倒序!",
            "        dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
        ],
        title="01_knapsack.cpp", hl_lines=[2],
        size_px=14.0, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 656, 156, 560, 210, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 28, "完全背包（正序）", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 216, 504,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = w[i]; j <= V; j++)  // 正序!",
            "        dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
        ],
        title="unbounded_knapsack.cpp", hl_lines=[2],
        size_px=14.0, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_table(
        s, 64, 396, 1152, 240,
        headers=["对比维度", "01 背包", "完全背包"],
        rows=[
            ["物品数量", "每件 **最多 1 次**", "每件 **无限次**"],
            ["内层循环顺序", "**倒序** `j = V → w_{i}`", "**正序** `j = w_{i} → V`"],
            ["转移读取的状态", "上一层旧值 `dp[i-1][j - w[i]]`", "本层新值 `dp[i][j - w[i]]`"],
            ["时间 / 空间复杂度", "`O(nV)` / `O(V)`", "`O(nV)` / `O(V)`"],
        ],
        col_widths=[270, 441, 441],
        header_size=16, cell_size=15.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "amber", "sky", None],
    )
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p1616_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 转化", "洛谷 P1616：疯狂的采药（完全背包 + 防爆 `int`）")

    add_card(s, 64, 158, 560, 260, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 182, 504, 30, "与 P1048 的两处核心变化", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 174, [
        "每种草药可以 **无限制地疯狂采摘** → 完全背包！",
        "数据范围暴增：`t ≤ 10^{7}`，`m ≤ 10^{4}`，`m × t ≤ 10^{7}`（题目保证乘积可控）。",
        "总价值最高可达 **`10^{7} × 10^{4} = 10^{11}`**！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 158, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 182, 504, 30, "必须开 `long long` + 估算内存！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 226, 504, 174, [
        "`int` 最大只有 `2.1 × 10^{9}`，**装不下 `10^{11}`！**",
        "`ll dp[10^{7} + 5]` 占内存约 `10^{7} × 8 B ≈ 80 MB`（本题限制 128 MB，安全！）。",
        "同样记得加上 `ios::sync_with_stdio(false); cin.tie(0);`。",
    ], size=16, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_callout(s, 64, 464, 1152, 148, "官方样例：`t = 70, m = 3`，三株草药 `(71, 100), (69, 1), (1, 2)`\n第 1 株耗时 `71 > 70` 无法采；第 3 株每秒赚 `2` 元最划算，疯狂采 **70 次** → `70 × 2 = 140`！", tone="mint", size=18)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p1616_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1616：疯狂的采药 完整 C++17 代码")

    add_code_box(
        s, 64, 150, 650, P1616_CODE,
        title="p1616_crazy_herbs.cpp", hl_lines=[5, 7, 16, 17, 18],
        size_px=14.2, line_h_px=20.0, head_h=28, pad_y=10,
    )

    add_card(s, 744, 150, 472, 224, tone="sky", radius=16)
    add_text(s, 774, 176, 412, 28, "第 17 行细节提醒", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 774, 218, 412, 134, "只改了 `for (int j = w[i]; j <= t; j++)`\n这一行和 **`ll dp[]`**，就拿到了满分！\n注意 `dp[j - w[i]] + v[i]` 因为左项是 `ll`，\n相加会自动提升为 `ll`，不会溢出。", size=16, color=T.TEXT, line_spacing=1.52)

    add_card(s, 744, 396, 472, 224, tone="amber", radius=16)
    add_text(s, 774, 422, 412, 28, "小贴士：如果以后 `t` 更大？", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 774, 464, 412, 134, [
        "本题 `O(mt)` 能过是因为出题人保证了 `m × t` 规模。",
        "若 `w_{i}` 与 `v_{i}` 满足倍数关系，甚至可按性价比去重剪枝。",
    ], size=15.8, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_multiple_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 多重背包概念", "每件最多选 `m_{i}` 次：二进制拆分把 `O(m)` 压成 `O(log m)`！")

    add_card(s, 64, 154, 1152, 124, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 174, 1088, 84, "朴素想法：把第 `i` 件物品“复制”成 `m_{i}` 个独立物品，直接做 01 背包。\n瓶颈：复杂度 **`O(V ∑ m_{i})`**！当 `∑ m_{i} = 10^{5}, V = 4 × 10^{4}` 时，运算量 `4 × 10^{9}` 直接 **TLE**！", size=17.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 64, 304, 1152, 232, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 324, 1088, 28, "二进制拆分核心思想：以 `m = 13` 为例，只需打包成 **4 个大包裹**！", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 比例条：1, 2, 4, 6
    add_rect(s, 148, 376, 68, 60, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=10)
    add_text(s, 148, 376, 68, 60, "1", size=22, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 232, 376, 136, 60, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(s, 232, 376, 136, 60, "2", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 384, 376, 272, 60, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, 384, 376, 272, 60, "4", size=22, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 672, 376, 460, 60, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=2.0, radius=10)
    add_text(s, 672, 376, 460, 60, "rest = 6  (13 - 1 - 2 - 4)", size=20, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 96, 456, 1088, 62, "用 `{1, 2, 4}` 可以无重复凑出 **`0 ~ 7`** 任意件数；\n再加上剩下的 **`6`**，就能精确凑出 **`0 ~ 13`** 的任意一个整数（而且绝不会超过 13）！", size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_callout(s, 64, 566, 1152, 74, "例：`11 = 1 + 2 + 4 + 4`（要选 10 件？选 `2 + 4 + 4`！） · `13 = 1 + 2 + 4 + 6`（要选 9 件？选 `1 + 2 + 6`！）", tone="sky", size=17)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_multiple_split(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 二进制拆分模板", "一边拆包裹，一边直接做 01 背包（零额外数组）")

    add_code_box(
        s, 64, 156, 650,
        [
            "for (int k = 1; k <= m; k *= 2)",
            "{",
            "    ll cw = (ll)k * w;   // 打包重量",
            "    ll cv = (ll)k * v;   // 打包价值",
            "    if (cw <= W)",
            "        for (int j = W; j >= cw; j--)",
            "            dp[j] = max(dp[j], dp[j - cw] + cv);",
            "    m -= k;",
            "}",
            "if (m > 0)               // 别忘处理余数 rest!",
            "{",
            "    ll cw = (ll)m * w, cv = (ll)m * v;",
            "    if (cw <= W)",
            "        for (int j = W; j >= cw; j--)",
            "            dp[j] = max(dp[j], dp[j - cw] + cv);",
            "}",
        ],
        title="binary_split.cpp", hl_lines=[1, 8, 10],
        size_px=14.0, line_h_px=22.0, head_h=28, pad_y=10,
    )

    add_table(
        s, 744, 156, 472, 232,
        headers=["原数量 `m`", "朴素拆包", "二进制拆包"],
        rows=[
            ["`m = 13`", "13 包", "**4 包** (`1,2,4,6`)"],
            ["`m = 100`", "100 包", "**7 包** (`1..32,37`)"],
            ["`m = 1000`", "1000 包", "**10 包** (`1..256,489`)"],
            ["`m = 10^{5}`", "100000 包", "**17 包**！"],
        ],
        col_widths=[128, 134, 210],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "sky", "mint"],
    )

    add_card(s, 744, 412, 472, 198, tone="amber", radius=16)
    add_text(s, 774, 438, 412, 28, "为什么 `cw` 要开 `ll` 并判 `<= W`？", size=18.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 774, 478, 412, 114, "若 `m = 10^{5}, w = 4 × 10^{4}`，\n乘积 `k × w` 可能 **超过 `int` 上限**！\n先转 `(ll)k * w` 再判 `cw <= W`，\n既防溢出又省去无效循环！", size=15.5, color=T.TEXT, line_spacing=1.48)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_p1776_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 转化", "洛谷 P1776：宝物筛选（多重背包经典模板题）")

    add_card(s, 64, 156, 1152, 112, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 174, 1088, 76, "题意：共有 `n` 种宝物（`n ≤ 100`），背包总承重 **`W ≤ 4 × 10^{4}`**。\n每种宝物给定 **价值 `v_{i}`、重量 `w_{i}`、数量 `m_{i}`**（注意：是 **`v w m`** 的顺序！），求最大总价值。", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_table(
        s, 64, 294, 1152, 238,
        headers=["宝物编号", "输入 `(v, w, m)`", "二进制拆出的 `(数量)`", "最优解中拿几件", "贡献重量 / 价值"],
        rows=[
            ["1", "`v=3, w=9, m=3`", "`1, 2`", "0 件", "0 / 0"],
            ["2", "`v=5, w=9, m=1`", "`1`", "1 件", "9 / 5"],
            ["3", "`v=9, w=4, m=2`", "`1, 1`", "2 件", "8 / 18"],
            ["4", "`v=8, w=1, m=3`", "`1, 2`", "3 件", "3 / 24"],
        ],
        col_widths=[120, 256, 266, 220, 290],
        header_size=15.5, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", "violet"],
    )

    add_callout(s, 64, 560, 1152, 74, "官方样例 `n = 4, W = 20`：总重量 `9 + 8 + 3 = 20`，总价值 `5 + 18 + 24 = 47` → 输出 **`47`**！", tone="mint", size=18)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_p1776_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码", "洛谷 P1776：宝物筛选 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, P1776_CODE[:19],
        title="p1776_treasure (1/2).cpp", hl_lines=[6, 8, 9, 13, 14],
        size_px=14.0, line_h_px=19.8, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1776_CODE[19:],
        title="p1776_treasure (2/2).cpp", hl_lines=[1, 2, 4, 6, 9, 12],
        size_px=14.0, line_h_px=19.8, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 588, 1152, 58, "把 01 背包内层抽成 `pack()` 函数更清晰！复杂度 **`O(W ∑ log m_{i})`** · 读入顺序别忘是 **`v w m`**！", tone="violet", size=16.8)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_exact_fill(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 变形技巧一", "“不超过容量 `V`” vs “恰好装满容量 `V`”：差别全在 **初值**！")

    add_table(
        s, 64, 156, 1152, 212,
        headers=["题目要求", "`dp_{0}` 初值", "`dp_{1..V}` 初值", "最终答案取法", "不可达判定"],
        rows=[
            ["**不超过** `V` 的最大价值", "`0`", "`0`", "`dp_{V}`", "总有空背包，必可达"],
            ["**恰好装满** `V` 的最大价值", "`0`", "**`-INF`**（如 `-10^{18}`）", "`dp_{V}`", "`dp_{V} < 0` → 无解"],
            ["**恰好装满** `V` 的最小代价", "`0`", "**`+INF`**（如 `10^{18}`）", "`dp_{V}`", "`dp_{V} ≥ INF` → 无解"],
        ],
        col_widths=[300, 150, 260, 180, 262],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "pink", "amber"],
    )

    add_code_box(
        s, 64, 398, 616,
        [
            "const ll INF = 1e18;",
            "dp[0] = 0;",
            "for (int j = 1; j <= V; j++)",
            "    dp[j] = -INF;          // 其余容量初始“非法”",
            "for (int i = 1; i <= n; i++)",
            "    for (int j = V; j >= w[i]; j--)",
            "        if (dp[j - w[i]] != -INF)",
            "            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
        ],
        title="exact_fill_max.cpp", hl_lines=[2, 4, 7],
        size_px=14.0, line_h_px=23.5, head_h=28, pad_y=10,
    )

    add_card(s, 708, 398, 508, 236, tone="mint", radius=16)
    add_text(s, 738, 424, 448, 28, "为什么这样就能保证“恰好装满”？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 738, 466, 448, 150, [
        "初始只有容量 **`0`** 是合法状态（啥也不装）。",
        "加上 `if (dp[j - w[i]] != -INF)`，保证每个合法状态都一定是从 `0` 一步步凑出来的！",
        "同时还能防止 `-INF + v`（或 `+INF - v`）造成误判或溢出。",
    ], size=15.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.36)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_count_ways(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 变形技巧二", "求凑出总和 `V` 的 **方案数**：把 `max` 换成 **`+`**！")

    add_card(s, 64, 156, 560, 260, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 28, "组合数（顺序无关：`1+2` 与 `2+1` 算 1 种）", size=18, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 218, 504,
        [
            "dp[0] = 1;                 // 什么都不选算 1 种",
            "for (int i = 1; i <= n; i++)        // 外层物品",
            "    for (int j = w[i]; j <= V; j++) // 内层容量",
            "        dp[j] += dp[j - w[i]];",
        ],
        title="count_combinations.cpp", hl_lines=[1, 2, 3],
        size_px=14.0, line_h_px=26.5, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 92, 376, 504, 28, "例：物品 `{1, 2}` 凑 `3` → `1+1+1`, `1+2`（共 **2** 种）", size=14.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 156, 560, 260, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 28, "排列数（顺序有关：`1+2` 与 `2+1` 算 2 种）", size=18, color=T.TONES["violet"]["text"], bold=True)
    add_code_box(
        s, 684, 218, 504,
        [
            "dp[0] = 1;",
            "for (int j = 1; j <= V; j++)        // 外层容量",
            "    for (int i = 1; i <= n; i++)    // 内层物品",
            "        if (j >= w[i]) dp[j] += dp[j - w[i]];",
        ],
        title="count_permutations.cpp", hl_lines=[2, 3],
        size_px=14.0, line_h_px=26.5, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 684, 376, 504, 28, "例：`{1, 2}` 凑 `3` → `1+1+1, 1+2, 2+1`（共 **3** 种）", size=14.8, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 456, 1152, 160, "超级好记的区分法（LC 518 零钱兑换 II vs LC 377 组合总和 IV）：\n• **外层物品、内层容量** → 按物品编号顺序依次放入，强制去重 → 求的是 **组合数**！\n• **外层容量、内层物品** → 每个容量都能把所有物品再接在末尾 → 求的是 **排列数**！\n（若是 01 背包方案数，同样外层物品、内层 **倒序** 容量，初值 `dp_{0} = 1`！）", tone="amber", size=16.8)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "背包 DP 最容易犯的 6 个致命 Bug")

    pitfalls = [
        ("1", "01 与完全循环写反", "01 背包必须 **倒序** `V → w_{i}`；完全背包必须 **正序** `w_{i} → V`！", "pink"),
        ("2", "P1616 忘开 `long long`", "总价值可达 `10^{11}`，`int` 直接溢出成负数 WA。", "amber"),
        ("3", "二进制拆分漏余数 `rest`", "拆完 `1, 2, 4, ...` 后必须补 **`if (m > 0)`**，否则漏选物品！", "pink"),
        ("4", "P1776 读入顺序写反", "本题输入是 **`v w m`**（价值、重量、数量），不是 `w v m`！", "violet"),
        ("5", "恰好装满漏判非法态", "不写 `if (dp[j - w_{i}] != -INF)`，可能导致 `-INF` 加减溢出。", "amber"),
        ("6", "组合/排列内外循环颠倒", "求组合数必须 **外物品内容量**；求排列数才是 **外容量内物品**。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 19, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 本讲总结与题单", "一张表带走背包 DP 全家桶！")

    add_table(
        s, 64, 156, 1152, 266,
        headers=["背包类型", "每件上限", "核心写法", "复杂度", "代表题"],
        rows=[
            ["01 背包", "最多 1 件", "外物品 + 内 **倒序**", "`O(nV)`", "P1048 采药"],
            ["完全背包", "无限件", "外物品 + 内 **正序**", "`O(nV)`", "P1616 疯狂的采药"],
            ["多重背包", "最多 `m_{i}` 件", "二进制拆分 → 01 背包", "`O(V ∑ log m_{i})`", "P1776 宝物筛选"],
            ["恰好装满", "任意", "`dp_{0}=0`, 其余 `±INF`", "同上", "P2918 / LC 322"],
            ["方案数", "任意", "`dp_{0}=1`, `max` 改 `+`", "同上", "P1164 / LC 518"],
        ],
        col_widths=[180, 160, 320, 222, 270],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet", "amber", None],
    )

    add_card(s, 64, 448, 680, 180, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 470, 620, 28, "课后分层必刷题单", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 508, 620, 108, [
        "入门：P1048 采药、P1049 装箱问题、P1164 小 A 点菜（01 方案数）。",
        "进阶：P1616 疯狂的采药、P1776 宝物筛选、LC 518 零钱兑换 II。",
        "挑战：P1757 通天之分组背包、LC 377 组合总和 IV。",
    ], size=15.5, space_after=8, line_spacing=1.32)

    add_card(s, 768, 448, 448, 180, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 796, 478, 392, 30, "下一讲预告 · 第 26 讲", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 796, 518, 392, 82, "**区间 DP 与树形 DP**\n按区间长度枚举 & 断环成链\n后序 DFS 树上选或不选！", size=16, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48)
    add_footer(s, 20, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_01_intro,
        slide_04_01_trace,
        slide_05_01_1d_why,
        slide_06_01_template,
        slide_07_p1048_intro,
        slide_08_p1048_code,
        slide_09_unbounded_why,
        slide_10_01_vs_unbounded,
        slide_11_p1616_intro,
        slide_12_p1616_code,
        slide_13_multiple_intro,
        slide_14_multiple_split,
        slide_15_p1776_intro,
        slide_16_p1776_code,
        slide_17_exact_fill,
        slide_18_count_ways,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
