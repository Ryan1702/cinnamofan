"""生成第 27 讲 PPTX：动态规划综合与优化（CinnamoFan 天空浅蓝白主题，19 页）."""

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
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 27 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "27-动态规划综合与优化.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
HAMILTON_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 20",
    "using namespace std;",
    "const int INF = 0x3f3f3f3f;",
    "int w[Maxn + 5][Maxn + 5];",
    "int dp[1 << Maxn][Maxn];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 0; i < n; i++)",
    "        for (int j = 0; j < n; j++)",
    "            cin >> w[i][j];",
    "    memset(dp, 0x3f, sizeof(dp));",
    "    dp[1][0] = 0;",
    "    int full = (1 << n) - 1;",
    "    for (int mask = 1; mask <= full; mask++)",
    "    {",
    "        if (!(mask & 1))",
    "            continue;",
    "        for (int u = 0; u < n; u++)",
    "        {",
    "            if (!(mask & (1 << u)))",
    "                continue;",
    "            int prev = mask ^ (1 << u);",
    "            if (prev == 0)",
    "                continue;",
    "            for (int v = 0; v < n; v++)",
    "                if ((prev & (1 << v)) && dp[prev][v] < INF)",
    "                    dp[mask][u] = min(dp[mask][u],",
    "                        dp[prev][v] + w[v][u]);",
    "        }",
    "    }",
    "    cout << dp[full][n - 1] << '\\n';",
    "    return 0;",
    "}",
]

KNAP_PATH_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "#define Maxm 1000",
    "using namespace std;",
    "int w[Maxn + 5], v[Maxn + 5];",
    "int dp[Maxn + 5][Maxm + 5];",
    "bool take[Maxn + 5][Maxm + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> w[i] >> v[i];",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        for (int j = 0; j <= m; j++)",
    "        {",
    "            dp[i][j] = dp[i - 1][j];",
    "            if (j >= w[i])",
    "            {",
    "                int cand = dp[i - 1][j - w[i]] + v[i];",
    "                if (cand > dp[i][j])",
    "                {",
    "                    dp[i][j] = cand;",
    "                    take[i][j] = true;",
    "                }",
    "            }",
    "        }",
    "    }",
    "    cout << dp[n][m] << '\\n';",
    "    vector<int> chosen;",
    "    int cur = m;",
    "    for (int i = n; i >= 1; i--)",
    "    {",
    "        if (take[i][cur])",
    "        {",
    "            chosen.push_back(i);",
    "            cur -= w[i];",
    "        }",
    "    }",
    "    reverse(chosen.begin(), chosen.end());",
    "    for (int i = 0; i < (int)chosen.size(); i++)",
    "    {",
    "        if (i > 0)",
    "            cout << ' ';",
    "        cout << chosen[i];",
    "    }",
    "    cout << '\\n';",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 27 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "动态规划\n综合与优化", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Bitmask DP · Path · Rolling Array", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "把集合压成二进制整数、把空间压成两行，\n再学会还原具体方案，打通 DP 任督二脉！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 148, 38, "状压 DP 入门", tone="sky", size=15)
    add_chip(s, 232, 536, 148, 38, "方案路径还原", tone="mint", size=15)
    add_chip(s, 392, 536, 142, 38, "滚动数组", tone="violet", size=15)
    add_chip(s, 546, 536, 152, 38, "五大题型复盘", tone="amber", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：二进制 mask 集合压缩
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 210, 406, 24, "集合 `{0, 1, 3}`  →  二进制 `mask = 1011_{2} = 11`", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 272, ["1", "0", "1", "1"],
        cell_w=68, cell_h=52, gap=14,
        indices=["位3 ✓", "位2 ×", "位1 ✓", "位0 ✓"],
        tones=["mint", "slate", "sky", "sky"], size=22,
        center_in=(742, 470),
    )
    add_text(s, 774, 340, 406, 26, "一个整数同时记录 **`n` 个元素的选/未选**", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 388, 390, 92, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 398, 362, 72, "状态：`dp_{mask,u}`（已访集合 `mask`，终点 `u`）\n还原：`take` 数组倒推 · 压缩：`i & 1` 滚动", size=14.8, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55)

    add_chip(s, 790, 514, 374, 38, "配套：最短哈密顿路径 · 01 背包输出方案", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "状压 DP 入门", "衔接第 3 讲位运算，用 `mask` 表示集合，\n攻克 `n ≤ 20` 的最短哈密顿路径！", "sky", 64, 158),
        ("02", "DP 方案路径还原", "不止输出最优值，用 `take` / `pre` 记录\n或直接倒推 `dp` 表，还原具体选择方案。", "mint", 656, 158),
        ("03", "滚动数组空间压缩", "掌握 `dp[2][j]` 奇偶滚动与一维滚动，\n分清什么时候能压、什么时候不能压。", "violet", 64, 348),
        ("04", "DP 五大题型总复盘", "线性 / 背包 / 区间 / 树形 / 状压一表对比，\n收官 DP 四步建模法与高频避坑清单。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "本讲是**模块六（动态规划专题）**的收官之战，学完就能进入模块七（基础数论与数学）！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_bitmask_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 状压 DP 入门", "把“集合”压成一个整数 `mask`（衔接第 3 讲位运算）")

    add_card(s, 64, 160, 1152, 198, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 180, 1088, 28, "例子：4 座城市 `{0, 1, 2, 3}`，目前已经去过 **0 号、2 号、3 号**城市", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 238, ["1", "1", "0", "1"],
        cell_w=108, cell_h=52, gap=18,
        indices=["城市 3 (2^{3}=8)", "城市 2 (2^{2}=4)", "城市 1 (2^{1}=2)", "城市 0 (2^{0}=1)"],
        tones=["mint", "mint", "slate", "mint"], size=22,
        center_in=(64, 1152),
    )
    add_text(s, 96, 308, 1088, 32, "二进制 `1101_{2}` = **`8 + 4 + 0 + 1 = 13`**  →  只需一个数组下标 **`dp[13]`** 就能存下这个集合！", size=16.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 386, 560, 234, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 412, 500, 30, "没有状压时：数组下标放不下集合", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 456, 500, 146, [
        "不能开 `dp[set<int>]`，太慢且费内存。",
        "用 `bool vis[20]` 当状态，没法直接当数组下标。",
        "枚举所有排列要 **`n!`**（`n = 20` 达 `2.4 × 10^{18}`）。",
    ], size=16.2, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 386, 560, 234, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 412, 500, 30, "状态压缩后：整数天然可做数组下标！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 456, 500, 146, [
        "整数范围 `0 ~ (1 << n) - 1`，总共 **`2^{n}`** 个状态。",
        "`n = 20` 时仅 **`1,048,576`** 个集合，秒级可算！",
        "位运算 **`O(1)`** 完成查成员、加入、删除！",
    ], size=16.2, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_bit_ops_and_scale(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 位运算工具表", "状压 DP 最常用的 6 个位运算 & 题目规模信号")

    add_table(
        s, 64, 156, 700, 366,
        headers=["操作目的", "C++ 位运算写法", "例子 (`mask = 1101_{2}`)"],
        rows=[
            ["判断 `u` 是否在集合中", "`mask & (1 << u)`", "`u=2` → `4` (非 0，在)"],
            ["把 `u` 加入集合", "`mask | (1 << u)`", "`u=1` → `1111_{2}`"],
            ["从集合删除 `u`（已知在）", "`mask ^ (1 << u)`", "`u=2` → `1001_{2}`"],
            ["全集 `{0..n-1}`", "`(1 << n) - 1`", "`n=4` → `1111_{2} = 15`"],
            ["强制清掉 `u`（无论在否）", "`mask & ~(1 << u)`", "`u=1` → 仍 `1101_{2}`"],
            ["集合元素个数", "`__builtin_popcount(mask)`", "`1101_{2}` → `3`"],
        ],
        col_widths=[240, 250, 210],
        header_size=15.2, cell_size=14.6,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", None, "violet", None],
    )

    add_card(s, 790, 156, 426, 224, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 818, 180, 370, 28, "看到什么数据范围想到状压？", size=18.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 818, 220, 370, 144, [
        "**`n ≤ 12`**：`O(n^{2} × 2^{n})` 或 `3^{n}` 稳过。",
        "**`n ≤ 18 ~ 20`**：经典状压 DP 主场！",
        "**`n ≥ 25`**：`2^{25} ≈ 3.3 × 10^{7}`，换思路！",
    ], size=15.6, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_code_box(
        s, 790, 396, 426,
        [
            "// 枚举集合 mask 的所有非空子集",
            "for (int sub = mask; sub;",
            "     sub = (sub - 1) & mask)",
            "    处理(sub);",
        ],
        title="enum_subset.cpp", hl_lines=[2, 3],
        size_px=14.0, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 554, 1152, 74, "记忆提醒：**位运算优先级比 `==`、`!=` 低！** 判断某一位务必加括号写成 `if ((mask & (1 << u)) != 0)` 或 `if (mask & (1 << u))`！", tone="pink", size=16.8)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_hamilton_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1：最短哈密顿路径", "AcWing 91 经典模型：`n ≤ 20` 怎么把 `n!` 降成 `O(n^{2} × 2^{n})`？")

    add_card(s, 64, 160, 560, 276, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 184, 500, 30, "题目描述（`1 ≤ n ≤ 20, 0 ≤ w_{i,j} ≤ 10^{7}`）", size=19, color=T.TEXT, bold=True)
    add_bullets(s, 94, 228, 500, 188, [
        "给定一张 `n` 个点的带权完全图（编号 `0 ~ n - 1`）。",
        "求从起点 **`0`** 出发，**不重不漏**经过每个点一次，\n最终到达终点 **`n - 1`** 的最短路径长度。",
        "暴力枚举全排列是 `O(n!)`，`n = 20` 绝无可能。",
    ], size=16.2, space_after=12)

    add_card(s, 656, 160, 560, 276, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 686, 184, 500, 30, "状压 DP 状态三要素", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 686, 228, 500, 188, [
        "**状态 `dp_{mask,u}`**：已访点集为 `mask`，当前停在点 `u` 的最短路径长度。",
        "**初值**：`dp_{1,0} = 0`（只走过 `{0}`，停在 `0`），其余全设为 **`INF`**。",
        "**目标**：输出 **`dp_{(1<<n)-1,n-1}`**！",
    ], size=16.2, bullet_color=T.PRIMARY, space_after=12)

    add_callout(s, 64, 472, 1152, 146, "为什么只要记录“集合 `mask`”和“终点 `u`”，不用记录中间顺序？\n因为不管前面怎么走，只要**经过的点集完全相同且最后都停在 `u`**，剩下的路程费用就只取决于 **`u`** 和未访问的点！\n这就是把 `n!` 压缩成 **`n × 2^{n}`** 个状态的威力！", tone="mint", size=17.5)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_hamilton_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 状态转移手推", "4 个点的最短哈密顿路径：从 `0` 出发到 `3`")

    # 左侧：4 点带权图（先画连线，再画圆与标签，严格 Z-order）
    add_card(s, 64, 158, 430, 456, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 84, 178, 390, 26, "无向带权图 (`n = 4`)", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    pts = {0: (164, 278), 1: (394, 278), 2: (164, 492), 3: (394, 492)}
    edges = [
        (0, 1, "2", 279, 250),
        (0, 2, "5", 136, 385),
        (1, 3, "6", 420, 385),
        (2, 3, "1", 279, 514),
        (1, 2, "3", 336, 332),
        (0, 3, "9", 222, 332),
    ]
    for a, b, wt, lx, ly in edges:
        x1, y1 = pts[a]
        x2, y2 = pts[b]
        is_best = (a, b) in ((0, 1), (1, 2), (2, 3))
        add_line(s, x1, y1, x2, y2, color=T.TONES["mint"]["strong"] if is_best else "#CBD5E1", width_px=4.0 if is_best else 2.2)
    for a, b, wt, lx, ly in edges:
        is_best = (a, b) in ((0, 1), (1, 2), (2, 3))
        add_rect(s, lx - 16, ly - 13, 32, 26, fill=T.TONES["mint"]["fill"] if is_best else T.WHITE, border=T.TONES["mint"]["strong"] if is_best else T.CARD_BORDER, border_w=1.2, radius=8)
        add_text(s, lx - 16, ly - 13, 32, 26, wt, size=14.5, color=T.TONES["mint"]["text"] if is_best else T.TEXT_SUB, bold=is_best, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    node_tones = {0: "sky", 1: "amber", 2: "amber", 3: "mint"}
    for idx, (cx, cy) in pts.items():
        tn = T.TONES[node_tones[idx]]
        add_circle(s, cx, cy, 26, fill=tn["fill"], border=tn["strong"], border_w=2.4)
        add_text(s, cx - 26, cy - 26, 52, 52, str(idx), size=20, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 94, 558, 370, 38, "绿色最优路径：**`0 → 1 → 2 → 3`**\n总长度：`2 + 3 + 1 = 6`", size=15.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.35)

    # 右侧：关键 DP 状态转移表
    add_table(
        s, 520, 158, 696, 360,
        headers=["`mask` (已访点)", "终点 `u`", "来源 `prev`", "`dp_{mask,u}`"],
        rows=[
            ["`0001_{2}` `{0}`", "`0`", "起点初值", "**`0`**"],
            ["`0011_{2}` `{0,1}`", "`1`", "`0001_{2}` 从 `0`", "`0 + 2 = 2`"],
            ["`0101_{2}` `{0,2}`", "`2`", "`0001_{2}` 从 `0`", "`0 + 5 = 5`"],
            ["`0111_{2}` `{0,1,2}`", "`2`", "`0011_{2}` 从 `1`", "**`2 + 3 = 5`**"],
            ["`0111_{2}` `{0,1,2}`", "`1`", "`0101_{2}` 从 `2`", "`5 + 3 = 8`"],
            ["`1111_{2}` `{0,1,2,3}`", "`3`", "比较 `v = 1, 2`", "`min(8+6, 5+1)` = **`6`**"],
        ],
        col_widths=[180, 96, 196, 224],
        header_size=15, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, None, "amber", None, "mint"],
    )

    add_callout(s, 520, 540, 696, 74, "状态转移方程：**`dp_{mask,u} = min(dp_{prev,v} + w_{v,u})`**\n其中 `prev = mask ^ (1 << u)`，枚举所有满足 `v ∈ prev` 的前驱！", tone="violet", size=15.5)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_hamilton_order(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 枚举顺序与复杂度", "为什么外层必须先枚举 `mask`？内存会爆吗？")

    add_code_box(
        s, 64, 160, 648,
        [
            "int full = (1 << n) - 1;",
            "for (int mask = 1; mask <= full; mask++)",
            "{",
            "    if (!(mask & 1)) continue;       // 必含起点 0",
            "    for (int u = 0; u < n; u++)",
            "    {",
            "        if (!(mask & (1 << u))) continue;",
            "        int prev = mask ^ (1 << u);  // prev 一定 < mask!",
            "        for (int v = 0; v < n; v++)",
            "            if ((prev & (1 << v)) && dp[prev][v] < INF)",
            "                dp[mask][u] = min(dp[mask][u], dp[prev][v] + w[v][u]);",
            "    }",
            "}",
        ],
        title="hamilton_core.cpp", hl_lines=[2, 8, 10, 11],
        size_px=14.0, line_h_px=24.0, head_h=30, pad_y=12,
    )

    add_card(s, 740, 160, 476, 200, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 768, 184, 420, 28, "无后效性来自 `prev < mask`！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 768, 224, 420, 114, "删掉点 `u` 相当于把某一位 `1` 变成 `0`，\n所得整数 `prev` **严格小于** `mask`！\n所以按 `mask` 从小到大枚举时，\n所有前驱状态 `dp_{prev,v}` 早已算完！", size=15.8, color=T.TEXT, line_spacing=1.48)

    add_card(s, 740, 382, 476, 232, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 768, 406, 420, 28, "时空账本（`n = 20` 极限数据）", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 768, 448, 420, 146, [
        "**空间**：`2^{20} × 20 × 4B ≈ 80 MB`（`int` 够用！）。",
        "**时间**：内层有效 `(mask, u, v)` 约 `2^{19} × 10 × 10 ≈ 5 × 10^{7}`，跑得飞快。",
        "**`INF`**：`0x3f3f3f3f ≈ 1.06 × 10^{9}`，加 `w ≤ 10^{7}` 绝不溢出！",
    ], size=15.4, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_hamilton_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "最短哈密顿路径（`n ≤ 20`）完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, HAMILTON_CODE[:19],
        title="hamilton_part1.cpp", hl_lines=[2, 6, 16, 17, 18],
        size_px=14.0, line_h_px=20.0, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, HAMILTON_CODE[19:],
        title="hamilton_part2.cpp", hl_lines=[3, 7, 9, 13, 14, 15, 18],
        size_px=14.0, line_h_px=19.8, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 594, 1152, 54, "实测注意：点编号用 **`0 ~ n - 1`** 与二进制位 `0 ~ n - 1` 一一对应  |  `n = 1` 时 `prev == 0` 跳过内层，直接输出 **`0`**！", tone="mint", size=16.0)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_path_recon_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · DP 方案路径还原", "不止求最优值！题目要输出“具体选了哪些物品/路径”怎么办？")

    add_card(s, 64, 164, 560, 326, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 190, 500, 30, "方法 A：保留完整 `dp` 表直接倒推", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 238, 500, 152, [
        "**思路**：从终点状态 `dp_{n,m}` 往回查，看它是从哪个转移变过来的。",
        "**优点**：**零额外 `pre` 数组**，代码最省内存。",
        "**局限**：转移方程复杂或带 `min/max` 平局时，倒推条件容易写漏。",
    ], size=16.2, bullet_color=T.PRIMARY, space_after=12)
    add_chip(s, 94, 424, 500, 38, "适合：01 背包、LIS、网格 DP", tone="sky", size=14.8)

    add_card(s, 656, 164, 560, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 190, 500, 30, "方法 B：同步记录 `take` / `pre` 前驱数组", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 238, 500, 152, [
        "**思路**：每次更新 `dp` 成功时，顺手记下“是谁转移过来的”！",
        "**优点**：**万能清晰**，倒推时只需一路顺着 `pre` / `take` 走即可。",
        "**代价**：多开一份 `bool take` 或 `int pre` 数组。",
    ], size=16.2, bullet_color=T.TONES["mint"]["strong"], space_after=12)
    add_chip(s, 686, 424, 500, 38, "适合：状压 DP、最短路、复杂转移、求字典序", tone="mint", size=14.8)

    add_callout(s, 64, 526, 1152, 92, "铁律：**凡是顺着转移往回走还原出的方案，顺序都是“倒着的”（从终点到起点）！**\n输出前一定要用 **`reverse(chosen.begin(), chosen.end())`** 或递归输出！", tone="amber", size=17.5)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_knap_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 方案还原手推", "01 背包（容量 `m = 5`）：从 `dp_{3,5}` 倒推选中物品")

    add_card(s, 64, 158, 340, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 182, 292, 28, "3 件物品清单 (`m = 5`)", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 86, 224, 296, 198,
        headers=["物品", "重量 `w`", "价值 `v`"],
        rows=[
            ["1 号", "2", "3"],
            ["2 号", "3", "4"],
            ["3 号", "4", "5"],
        ],
        col_widths=[96, 100, 100],
        header_size=15, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "slate"],
    )

    add_card(s, 434, 158, 782, 290, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 464, 178, 722, 26, "`dp_{i,j}` 二维表与倒推高亮路径（绿格 = `take = true` 选中）", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    # 先画 grid，位置居中在卡片内
    add_grid(
        s, 608, 214,
        [
            ["0", "0", "0", "0", "0", "0"],
            ["0", "0", "3", "3", "3", "3"],
            ["0", "0", "3", "4", "4", "7"],
            ["0", "0", "3", "4", "5", "7"],
        ],
        cell_size=44, gap=8,
        row_labels=["i=0", "i=1", "i=2", "i=3"],
        col_labels=["0", "1", "2", "3", "4", "5"],
        highlights={
            (0, 0): "sky",
            (1, 2): "mint",
            (2, 5): "mint",
            (3, 5): "amber",
        },
        font_size=17, label_size=13.5,
    )

    add_card(s, 64, 474, 1152, 148, tone="mint", radius=16)
    add_text(s, 96, 494, 1088, 28, "倒推 3 步：从 `(i = 3, cur = 5)` 开始", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 96, 530, 1088, 72, "① `(3, 5)`：`take = false`（`7` 继承自 `dp_{2,5}`）→ **不选 3 号**，留在 `cur = 5`\n② `(2, 5)`：`take = true`（`3 + 4 = 7 > 3`）→ **选 2 号！** `cur = 5 - 3 = 2`\n③ `(1, 2)`：`take = true`（`0 + 3 = 3 > 0`）→ **选 1 号！** `cur = 2 - 2 = 0`   →  反转得 **`1 2`**（总价值 **`7`**）！", size=15.4, color=T.TEXT, line_spacing=1.42)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_knap_path_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 2 代码", "01 背包输出具体选择方案（完整 C++17 代码）")

    add_code_box(
        s, 64, 144, 560, KNAP_PATH_CODE[:25],
        title="knap_path_part1.cpp", hl_lines=[6, 7, 18, 21, 24, 25],
        size_px=14.0, line_h_px=16.0, head_h=24, pad_y=8,
    )
    add_code_box(
        s, 648, 144, 568, KNAP_PATH_CODE[25:],
        title="knap_path_part2.cpp", hl_lines=[8, 10, 12, 13, 16],
        size_px=14.0, line_h_px=16.0, head_h=24, pad_y=8, start_ln=26,
    )

    add_callout(s, 64, 594, 1152, 54, "为什么用 `take[i][j]` 比直接判 `dp` 更稳？当有**价值为 0 的物品或恰好平局**时，它仍严格忠实于转移决策！", tone="sky", size=16.0)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_path_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 路径还原细节", "进阶追问：如果题目要求“字典序最小”的方案怎么办？")

    add_card(s, 64, 164, 560, 276, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 94, 190, 500, 30, "经典技巧：把物品“倒着做” DP！", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 94, 236, 500, 180, [
        "改定义 `dp_{i,j}` = 从第 **`i ~ n`** 件物品里选，容量 `j` 的最大价值。",
        "最后从 **`i = 1`** 正序往 **`n`** 还原！",
        "只要 `dp_{i,cur} == dp_{i+1,cur-w[i]} + v[i]`，就**贪心优先选 `i`**，自然字典序最小！",
    ], size=16.0, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 656, 164, 560, 276, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 686, 190, 500, 30, "状压 DP 怎么还原哈密顿路径？", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 686, 234, 500,
        [
            "// 更新成功时顺手记录前驱点 v",
            "if (dp[prev][v] + w[v][u] < dp[mask][u])",
            "{",
            "    dp[mask][u] = dp[prev][v] + w[v][u];",
            "    pre[mask][u] = v;",
            "}",
        ],
        title="save_pre.cpp", hl_lines=[5],
        size_px=14.0, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 480, 1152, 134, "省空间小贴士：`pre[1 << 20][20]` 如果开 `int` 是 `80 MB`，\n因为城市编号只有 `0 ~ 19`，改开 **`char pre[1 << 20][20]`** 瞬间降到 **`20 MB`**（省 4 倍内存）！", tone="mint", size=17.0)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_rolling_array(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 滚动数组空间压缩", "如果 `dp_{i,j}` 只依赖上一行 `dp_{i-1,...}`，开 `2` 行就够了！")

    add_card(s, 64, 158, 1152, 260, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 180, 1088, 28, "奇偶滚动法：用 `i & 1` 当当前行，`(i - 1) & 1`（或 `cur ^ 1`）当上一行", size=18.0, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 先画行切换箭头，再画数组格
    add_text(s, 120, 244, 180, 42, "第 0 行 (`row = 0`)", size=15.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    add_array_strip(s, 324, 244, ["dp[0][0]", "dp[0][1]", "dp[0][2]", "...", "dp[0][m]"], cell_w=118, cell_h=44, gap=12, tones=["sky", "sky", "sky", "slate", "sky"], size=15)

    add_text(s, 120, 326, 180, 42, "第 1 行 (`row = 1`)", size=15.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    add_array_strip(s, 324, 326, ["dp[1][0]", "dp[1][1]", "dp[1][2]", "...", "dp[1][m]"], cell_w=118, cell_h=44, gap=12, tones=["mint", "mint", "mint", "slate", "mint"], size=15)

    add_arrow(s, 636, 290, 636, 322, color=T.PRIMARY, width_px=2.5)
    add_text(s, 654, 292, 340, 28, "算完 `i=1` 后，`i=2` 直接覆盖 `row=0`！", size=14.6, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 96, 384, 1088, 26, "内存对比：原 `dp[10^{4}][10^{4}]` 需要 **`400 MB` (MLE!)**   →   滚动 `dp[2][10^{4}]` 只要 **`80 KB` (降 5000 倍!)**", size=16.0, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 456, 1152, 160, "核心前提：**第 `i` 层状态只由第 `i - 1` 层转移而来**，且之后再也不会用到第 `i - 2` 层！\n如果转移依赖 `i - 2` 怎么办？开 `dp[3][Maxm + 5]`，下标用 **`i % 3`** 滚动即可！\n**重要习惯**：每层开始算之前，若存在 `min/max` 累加或未覆盖格子，记得先**重新初始化当前行**！", tone="amber", size=17.0)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_rolling_templates(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 三种压缩写法", "滚动数组两行版 vs 一维倒序（01 背包）vs 一维正序（完全背包）")

    # 3 张卡片，各嵌精炼模板代码
    add_card(s, 64, 158, 368, 380, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 84, 180, 328, 28, "1. 奇偶滚动 `dp[2][j]`", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_code_box(
        s, 80, 224, 336,
        [
            "int cur = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    cur ^= 1;",
            "    memset(dp[cur], 0,",
            "           sizeof(dp[cur]));",
            "    for (int j = 0; j <= m; j++)",
            "        // 用 dp[cur ^ 1] 更新",
            "        dp[cur][j] = ...;",
            "}",
        ],
        title="roll_2row.cpp", hl_lines=[4, 5],
        size_px=14.0, line_h_px=21.5, head_h=28, pad_y=10, show_ln=False,
    )
    add_text(s, 84, 492, 328, 34, "最不易写错！正序倒序随便写", size=14.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 456, 158, 368, 380, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 476, 180, 328, 28, "2. 一维倒序（01 背包）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_code_box(
        s, 472, 224, 336,
        [
            "// 每件物品最多选 1 次",
            "for (int i = 1; i <= n; i++)",
            "    for (int j = m; j >= w[i]; j--)",
            "        dp[j] = max(",
            "            dp[j],",
            "            dp[j - w[i]] + v[i]",
            "        );",
        ],
        title="roll_01.cpp", hl_lines=[3],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 476, 492, 328, 34, "左半边尚未被本轮改写（还是 `i-1`）", size=14.4, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 848, 158, 368, 380, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 868, 180, 328, 28, "3. 一维正序（完全背包）", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_code_box(
        s, 864, 224, 336,
        [
            "// 每件物品可无限选",
            "for (int i = 1; i <= n; i++)",
            "    for (int j = w[i]; j <= m; j++)",
            "        dp[j] = max(",
            "            dp[j],",
            "            dp[j - w[i]] + v[i]",
            "        );",
        ],
        title="roll_unbounded.cpp", hl_lines=[3],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 868, 492, 328, 34, "左半边刚被更新，恰好允许重复选", size=14.4, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 562, 1152, 62, "实战建议：**只要不是卡死在几 MB 内存，优先写 `dp[2][j]` 奇偶滚动！** 既省 99% 内存，又绝不会因为搞反枚举方向 WA！", tone="sky", size=16.5)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_tradeoff(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 空间优化权衡", "滚动压缩了之后，还能还原路径吗？怎么估算 DP 内存？")

    add_card(s, 64, 162, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 188, 500, 30, "压缩的代价：历史行被覆盖丢失！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 234, 500, 168, [
        "滚动成 `dp[2][j]` 或 `dp[j]` 后，过去的 `dp_{i-1,j}` 已被覆写。",
        "想同时输出具体方案，**不要丢弃决策信息**！",
        "要么保留二维 `dp`；要么只存紧凑的 **`bool take[n][m]`**（1 字节/格，比 `int` 省 4 倍）。",
    ], size=16.0, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 162, 560, 260, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 686, 188, 500, 30, "常用数据类型内存速算表（1 MB ≈ 10^{6} B）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 230, 504, 166,
        headers=["数组声明", "元素总数", "估算内存"],
        rows=[
            ["`int a[10^{6}]`", "`10^{6}`", "`≈ 4 MB`"],
            ["`int dp[5000][5000]`", "`2.5 × 10^{7}`", "`≈ 100 MB`"],
            ["`int dp[1<<20][20]`", "`2.1 × 10^{7}`", "`≈ 80 MB`"],
            ["`bool take[5000][5000]`", "`2.5 × 10^{7}`", "`≈ 25 MB`"],
        ],
        col_widths=[216, 152, 136],
        header_size=14.6, cell_size=14.2,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_callout(s, 64, 462, 1152, 150, "赛前心算公式：**总元素数 × 单元素字节 ÷ `10^{6}` ≈ MB 数！**\n大多数比赛默认内存限制为 **`128 MB ~ 256 MB`**（部分题 `512 MB`），提交前养成心算数组大小的习惯，告别 MLE！", tone="mint", size=17.5)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_five_dp_types(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · DP 五大题型总复盘", "一张表看懂竞赛最常考的 5 大 DP 模型")

    add_table(
        s, 64, 156, 1152, 412,
        headers=["DP 类型", "状态定义特征", "常见标志词", "常用优化/还原", "代表题目"],
        rows=[
            ["**线性 DP**", "`dp_{i}` / `dp_{i,j}`\n按序列下标推进", "子序列、子段、\nLCS、LIS、编辑距离", "二分 `O(n log n)`\n`pre` 还原方案", "最大子段和\n最长上升子序列"],
            ["**背包 DP**", "`dp_{i,j}`\n前 `i` 件容量 `j`", "体积限制、价值最大、\n方案数、恰好装满", "滚动数组压缩\n`take` 倒推方案", "01 / 完全 /\n多重背包"],
            ["**区间 DP**", "`dp_{l,r}`\n枚举长度 `len` 扩张", "合并石子、括号匹配、\n环形拆链为 `2n`", "记录分割点 `k`\n（进阶四边形优化）", "石子合并\n能量项链"],
            ["**树形 DP**", "`dp_{u,0/1}`\nDFS 后序自底向上", "父子互斥、树上选点、\n子树权值/距离", "换根 DP（两次 DFS）\n树形背包", "没有上司的舞会\n树的重心"],
            ["**状压 DP**", "`dp_{mask,u}`\n`mask` 表示小集合", "`n ≤ 20`、遍历全点、\n棋盘相邻不冲突", "预处理合法行状态\n`char pre` 还原", "最短哈密顿路径\n互不侵犯"],
        ],
        col_widths=[146, 224, 240, 260, 282],
        header_size=15.5, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "amber", "violet", "pink"],
    )

    add_callout(s, 64, 592, 1152, 56, "读题第一秒先**看规模 + 找维度**：小集合 `n ≤ 20` 想到状压，树结构想到 DFS 后序，区间合并想到 `len` 扩张！", tone="sky", size=16.5)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_dp_4steps(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 解题方法论", "面对一道陌生 DP 题，按这 4 步稳稳建模")

    # 背景箭头先画
    add_arrow(s, 306, 256, 356, 256, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 600, 256, 650, 256, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 894, 256, 944, 256, color=T.PRIMARY, width_px=3.0)

    add_flow_node(s, 64, 198, 240, 116, "1. 定义状态", "需要哪些信息才能\n唯一决定未来？", tone="sky", title_size=21, sub_size=15)
    add_flow_node(s, 358, 198, 240, 116, "2. 写转移方程", "枚举“最后一步”\n是怎么到达当前状态的", tone="mint", title_size=21, sub_size=15)
    add_flow_node(s, 652, 198, 240, 116, "3. 定初值与顺序", "边界填 `0`/`INF`？\n保证前驱先被计算", tone="violet", title_size=21, sub_size=15)
    add_flow_node(s, 946, 198, 240, 116, "4. 检查优化与还原", "空间够不够？要滚动？\n要不要 `pre`/`take`？", tone="amber", title_size=21, sub_size=15)

    add_card(s, 64, 356, 1152, 248, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 382, 1092, 30, "遇到卡壳时的 3 个自检灵魂发问", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 428, 1092, 152, [
        "**发问 1**：如果转移写不出来，往往是**状态少了一维**（比如忘了记录当前停在哪个点 `u`、有没有选上一个 `0/1`）。",
        "**发问 2**：如果时间超了，先看有没有**无用状态或冗余循环**（比如 `if (!(mask & 1)) continue;`、前缀和优化）。",
        "**发问 3**：写完后一定拿**最小样例（`n = 1, 2`）手推 `dp` 表**，核对每一格初值与转移！",
    ], size=16.5, space_after=14)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "动态规划综合与优化最常见的 6 个致命 Bug")

    pitfalls = [
        ("1", "位运算忘了加括号", "`mask & (1 << u) == 0` 会先算 `==`！务必写 `(mask & (1 << u)) == 0`。", "pink"),
        ("2", "状压枚举顺序写反", "外层必须先枚举 `mask` 再枚举 `u, v`，才能保证 `prev < mask`。", "amber"),
        ("3", "求最小却初始化为 0", "最小值 DP 初值应为 **`INF = 0x3f3f3f3f`**，并防止 `INF + w` 溢出。", "pink"),
        ("4", "滚动数组忘清空当前行", "奇偶滚动 `cur ^= 1` 后，旧一轮残留数据会污染新一轮答案！", "amber"),
        ("5", "方案倒推忘记反转", "顺着 `pre`/`take` 往回找是终点到起点，输出前别忘 `reverse`。", "violet"),
        ("6", "MLE 没先算字节数", "开 `dp[1 << 20][20]` 前先算内存：\n`int` 约 80 MB，`ll` 约 160 MB！", "sky"),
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
    add_header(s, "08 · 总结与下讲预告", "一页回顾第 27 讲核心精华 & 模块六圆满收官")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲四大核心口诀", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**状压 DP**：`n ≤ 20` 用整数压集合，外层枚举 `mask`，`prev = mask ^ (1 << u)` 严格变小。",
        "**路径还原**：简单倒推 `dp`，万能记录 `take` / `pre`，记得最后 `reverse` 输出。",
        "**滚动压缩**：只靠上一行就 `dp[2][j]`；要还原方案别丢信息；开数组先心算 MB 数。",
        "**五型总览**：线性 / 背包 / 区间 / 树形 / 状压，读题抓特征套四步法！",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "课后推荐巩固题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["AcWing 91", "最短 Hamilton 路径", "状压 DP 标准模板"],
            ["P1433", "吃奶酪", "实数距离状压 DP"],
            ["P1896", "互不侵犯", "棋盘行状态压缩"],
            ["LC 300", "最长上升子序列", "附加输出具体序列"],
            ["P1048", "采药（改编）", "01 背包滚动 + 还原"],
        ],
        col_widths=[116, 198, 190],
        header_size=15.0, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲（第 28 讲）：**基础数论（素数筛/GCD/同余）**", size=16.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "恭喜打通 DP 全专题！接下来走进数论的世界，感受数学与算法结合的优雅！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_bitmask_intuition,
        slide_04_bit_ops_and_scale,
        slide_05_hamilton_intro,
        slide_06_hamilton_trace,
        slide_07_hamilton_order,
        slide_08_hamilton_code,
        slide_09_path_recon_intro,
        slide_10_knap_trace,
        slide_11_knap_path_code,
        slide_12_path_pitfalls,
        slide_13_rolling_array,
        slide_14_rolling_templates,
        slide_15_tradeoff,
        slide_16_five_dp_types,
        slide_17_dp_4steps,
        slide_18_pitfalls,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
