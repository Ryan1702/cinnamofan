"""生成第 26 讲 PPTX：区间 DP 与树形 DP（CinnamoFan 天空浅蓝白主题，19 页）."""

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
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 26 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "26-区间DP与树形DP.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1880_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200",
    "using namespace std;",
    "const int INF = 1e9;",
    "int a[Maxn + 5], s[Maxn + 5];",
    "int dpMin[Maxn + 5][Maxn + 5], dpMax[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        a[i + n] = a[i];",
    "    }",
    "    for (int i = 1; i <= 2 * n; i++)",
    "        s[i] = s[i - 1] + a[i];",
    "    for (int len = 2; len <= n; len++)",
    "        for (int l = 1; l + len - 1 <= 2 * n; l++)",
    "        {",
    "            int r = l + len - 1;",
    "            dpMin[l][r] = INF;",
    "            dpMax[l][r] = 0;",
    "            int cost = s[r] - s[l - 1];",
    "            for (int k = l; k < r; k++)",
    "            {",
    "                dpMin[l][r] = min(dpMin[l][r],",
    "                    dpMin[l][k] + dpMin[k + 1][r] + cost);",
    "                dpMax[l][r] = max(dpMax[l][r],",
    "                    dpMax[l][k] + dpMax[k + 1][r] + cost);",
    "            }",
    "        }",
    "    int ansMin = INF, ansMax = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ansMin = min(ansMin, dpMin[i][i + n - 1]);",
    "        ansMax = max(ansMax, dpMax[i][i + n - 1]);",
    "    }",
    "    cout << ansMin << '\\n' << ansMax << '\\n';",
    "    return 0;",
    "}",
]

P1352_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 6000",
    "using namespace std;",
    "int r[Maxn + 5], hasBoss[Maxn + 5];",
    "int f[Maxn + 5][2];",
    "vector<int> e[Maxn + 5];",
    "void dfs(int u)",
    "{",
    "    f[u][0] = 0;",
    "    f[u][1] = r[u];",
    "    for (int v : e[u])",
    "    {",
    "        dfs(v);",
    "        f[u][0] += max(f[v][0], f[v][1]);",
    "        f[u][1] += f[v][0];",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> r[i];",
    "    for (int i = 1; i < n; i++)",
    "    {",
    "        int l, k;",
    "        cin >> l >> k;",
    "        e[k].push_back(l);",
    "        hasBoss[l] = 1;",
    "    }",
    "    int root = 1;",
    "    for (int i = 1; i <= n; i++)",
    "        if (!hasBoss[i])",
    "            root = i;",
    "    dfs(root);",
    "    cout << max(f[root][0], f[root][1]) << '\\n';",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 26 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "区间 DP 与\n树形 DP", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Interval DP & Tree DP", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "跳出“从左到右”的线性思维！\n学会在 **区间长度** 与 **树上子树** 两个维度做 DP。", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "枚举区间长度", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "断环成链技巧", tone="amber", size=15)
    add_chip(s, 408, 536, 158, 38, "树上选或不选", tone="mint", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲两大拓扑顺序预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 780, 214, 394, 114, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 226, 362, 26, "区间 DP：从小区间合并到大区间", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 268, ["[l..k]", "+", "[k+1..r]"],
        cell_w=104, cell_h=38, gap=8,
        tones=["sky", "white", "violet"], size=15,
        center_in=(780, 394),
    )

    add_rect(s, 780, 348, 394, 134, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 360, 362, 26, "树形 DP：后序 DFS 自底向上汇总", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 796, 396, 362, 74, "不选 `u`：`f_{u,0} += max(f_{v,0}, f_{v,1})`\n选 `u`：`f_{u,1} += f_{v,0}`\n（先算完所有儿子 `v`，再算父亲 `u`！）", size=14.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_chip(s, 790, 512, 374, 38, "配套：洛谷 P1880 石子合并 & P1352", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "跳出线性 DP：掌握非线性的两大支柱")

    cards = [
        ("01", "区间 DP：按长度枚举", "小区间合并出大区间，用前缀和 `O(1)` 算代价，\n理解为什么不能按左端点 `l` 顺序填表。", "sky", 64, 158),
        ("02", "核心技巧：断环成链", "把长度为 `n` 的环复制一倍变成 `2n` 的链，\n枚举所有长度为 `n` 的窗口即可覆盖每种切法。", "amber", 656, 158),
        ("03", "树形 DP：后序汇总", "利用树无环、天然分层的特性，\n在 `dfs(u)` 回溯时把儿子答案汇总给父亲。", "mint", 64, 348),
        ("04", "两大经典真题 AC", "洛谷 P1880《石子合并》（最小 + 最大）\n洛谷 P1352《没有上司的舞会》（最大独立集）。", "violet", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "所有 DP 的灵魂都一样：**按拓扑序计算**——计算当前状态时，它依赖的子状态必须已经算完！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_interval_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 区间 DP 直觉", "按区间长度 `len` 从小到大枚举，保证子区间已就绪")

    add_card(s, 64, 156, 540, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 484, 30, "什么是区间 DP？", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 484, 154, [
        "状态通常定义为 **`dp_{l,r}`**：区间 `[l, r]` 的最优解。",
        "大区间 `[l, r]` 由两个更短的相邻子区间 **`[l, k]` 与 `[k+1, r]`** 合并而来。",
        "因此外层 **必须先枚举长度 `len`**（`2 → n`）！",
    ], size=16.5, space_after=12)

    add_card(s, 628, 156, 588, 240, tone="sky", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 656, 180, 532, 30, "固定 3 重循环骨架（复杂度 `O(n^{3})`）", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 656, 224, 532, 154, [
        "第 1 层：`len` 从 `2` 到 `n`（`len=1` 为初值）。",
        "第 2 层：`l` 从 `1` 开始，右端点 **`r = l + len - 1`**。",
        "第 3 层：枚举分界点 `k ∈ [l, r - 1]`，更新 `dp_{l,r}`。",
    ], size=16.5, space_after=12)

    add_code_box(
        s, 64, 424, 1152,
        [
            "for (int len = 2; len <= n; len++)                 // 1. 先枚举区间长度",
            "    for (int l = 1; l + len - 1 <= n; l++)         // 2. 再枚举左端点 l",
            "    {",
            "        int r = l + len - 1;                       // 算出右端点 r（别漏 -1!）",
            "        for (int k = l; k < r; k++)                // 3. 枚举最后一次合并的分界点 k",
            "            dp[l][r] = min(dp[l][r], dp[l][k] + dp[k + 1][r] + cost(l, r));",
            "    }",
        ],
        title="interval_dp_template.cpp", hl_lines=[1, 4, 6],
        size_px=14.4, line_h_px=22.5, head_h=28, pad_y=10,
    )
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_linear_stone(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 线性石子合并", "逆向思考：把“最后一次合并”拆成分界点 `k`")

    add_card(s, 64, 156, 1152, 238, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 178, 1088, 28, "题意：排成一排的 `n` 堆石子，每次只能合并 **相邻两堆**，代价是两堆之和，求合成 1 堆的最小代价", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 先画背景箭头
    add_arrow(s, 330, 294, 490, 294, color=T.TONES["sky"]["strong"], width_px=2.6)
    add_arrow(s, 950, 294, 790, 294, color=T.TONES["violet"]["strong"], width_px=2.6)

    # 再画前景节点
    add_flow_node(s, 128, 250, 240, 88, "左子区间 [l, k]", "最小代价 dp_{l,k}", tone="sky", title_size=18, sub_size=15)
    add_flow_node(s, 488, 236, 304, 116, "最后合成 [l, r]", "总代价 + (s_{r} - s_{l-1})", tone="mint", title_size=19, sub_size=15.5)
    add_flow_node(s, 912, 250, 240, 88, "右子区间 [k+1, r]", "最小代价 dp_{k+1,r}", tone="violet", title_size=18, sub_size=15)

    add_card(s, 64, 422, 560, 200, tone="sky", radius=16)
    add_text(s, 92, 446, 504, 28, "为什么最后一步代价固定？", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 486, 504, 116, "不管 `[l, k]` 内部怎么合并，\n合完后它的总重量一定是 `a_{l} + ... + a_{k}`；\n加上右堆总重量，最后一步代价永远是\n区间总和 **`s_{r} - s_{l-1}`**！", size=16, color=T.TEXT, line_spacing=1.48)

    add_card(s, 656, 422, 560, 200, tone="mint", radius=16)
    add_text(s, 684, 446, 504, 28, "转移方程与初值", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 486, 504, 116, [
        "初值：单堆无需合并 → **`dp_{i,i} = 0`**。",
        "转移：`dp_{l,r} = min_{l ≤ k < r}(dp_{l,k} + dp_{k+1,r}) + s_{r} - s_{l-1}`。",
        "前缀和 `s_{i}` 预处理，`O(1)` 算出区间和！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.35)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_interval_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 填表顺序手推", "线性石子 `[4, 5, 9, 4]`：沿对角线一层层往右上填！")

    add_card(s, 64, 154, 1152, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_grid(
        s, 146, 208,
        values=[
            ["0", "9", "27", "44"],
            ["-", "0", "14", "31"],
            ["-", "-", "0", "13"],
            ["-", "-", "-", "0"],
        ],
        cell_size=68, gap=10,
        row_labels=["l=1", "l=2", "l=3", "l=4"],
        col_labels=["r=1", "r=2", "r=3", "r=4"],
        highlights={
            (0, 0): "slate", (1, 1): "slate", (2, 2): "slate", (3, 3): "slate",
            (0, 1): "sky", (1, 2): "sky", (2, 3): "sky",
            (0, 2): "amber", (1, 3): "amber",
            (0, 3): "mint",
        },
        font_size=21, label_size=14.5,
    )

    add_card(s, 556, 208, 616, 314, tone="sky", radius=14)
    add_text(s, 586, 232, 556, 28, "按对角线推进（每层依赖前一层）", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 586, 274, 556, 224, [
        "灰 `len=1`：`dp_{i,i} = 0`（对角线初值）。",
        "蓝 `len=2`：`[1,2]=9`、`[2,3]=14`、`[3,4]=13`。",
        "黄 `len=3`：`dp_{1,3} = min(0+14, 9+0) + 18 = 27`；\n`dp_{2,4} = min(0+13, 14+0) + 18 = 31`。",
        "绿 `len=4`：`dp_{1,4} = min(0+31, 9+13, 27+0) + 22 = 44`！",
    ], size=16, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.38)

    add_callout(s, 64, 584, 1152, 64, "注意悬念：线性 `[4, 5, 9, 4]` 最小代价是 **`44`**，但如果它们围成一个 **圆环**，答案居然是 **`43`**！", tone="amber", size=17.5)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_circle_to_line(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 核心技巧：断环成链", "把环复制一倍接在后面，一口气算完所有切法！")

    add_card(s, 64, 156, 1152, 260, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 96, 178, 1088, 28, "原环 `[4, 5, 9, 4]` → 复制成长度为 `2n = 8` 的链（`a_{i+n} = a_{i}`）", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 248, ["4", "5", "9", "4", "4", "5", "9", "4"],
        cell_w=92, cell_h=52, gap=12,
        indices=["1", "2", "3", "4", "5", "6", "7", "8"],
        tones=["sky", "sky", "sky", "mint", "mint", "mint", "mint", "slate"], size=21,
        center_in=(64, 1152),
    )

    # 下方括号高亮 [4, 7]
    add_line(s, 540, 316, 944, 316, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_text(s, 96, 330, 1088, 66, "看绿色长度为 `n = 4` 的窗口 **`[4, 7] = [4, 4, 5, 9]`**！\n先合 `4 + 4 = 8`，再合 `8 + 5 = 13`，再合 `13 + 9 = 22` → 总代价 **`8 + 13 + 22 = 43`**（比 `44` 更小！）", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 64, 446, 560, 176, tone="sky", radius=16)
    add_text(s, 92, 470, 504, 28, "为什么这样不会漏掉任何切法？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 510, 504, 92, "环上有 `n` 个位置可以切开，分别对应链上\n**`[1, n]`, `[2, n+1]`, ..., `[n, 2n-1]`**\n这 `n` 个长度为 `n` 的连续窗口！", size=16, color=T.TEXT, line_spacing=1.48)

    add_card(s, 656, 446, 560, 176, tone="violet", radius=16)
    add_text(s, 684, 470, 504, 28, "只跑一次区间 DP，省 `n` 倍时间！", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 684, 510, 504, 92, "无需枚举 `n` 次切口再各跑一遍 `O(n^{3})`！\n在 `2n` 长链上 **只跑 1 次** `O(n^{3})`\n（注意 `len` 最多到 `n` 即可！），最后扫一遍取最优。", size=16, color=T.TEXT, line_spacing=1.48)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_p1880_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 转化", "洛谷 P1880：石子合并（环形最小 + 最大）")

    add_card(s, 64, 156, 560, 232, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 504, 30, "题目要求（`n ≤ 100`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 146, [
        "圆形操场摆放 `n` 堆石子，每次合并相邻两堆。",
        "同时输出合成 1 堆的 **最小得分** 和 **最大得分**。",
        "断环成链 → 数组与前缀和开 **`2n`（`Maxn = 200`）**！",
    ], size=16.5, space_after=12)

    add_table(
        s, 656, 156, 560, 232,
        headers=["数组", "初始状态", "转移方式", "最终汇总"],
        rows=[
            ["最小 `dpMin`", "`INF`（对角线 `0`）", "取 `min`", "`min(dpMin_{i,i+n-1})`"],
            ["最大 `dpMax`", "`0`（对角线 `0`）", "取 `max`", "`max(dpMax_{i,i+n-1})`"],
        ],
        col_widths=[128, 174, 96, 162],
        header_size=15.2, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "amber"],
    )

    add_card(s, 64, 420, 1152, 200, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 444, 1088, 28, "官方样例：`n = 4`，石子 `[4, 5, 9, 4]`", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_bullets(s, 110, 488, 1060, 114, [
        "**最小得分 `43`**：从窗口 `[4, 7] = [4, 4, 5, 9]` 合并 → `(4+4) + (8+5) + (13+9) = 43`。",
        "**最大得分 `54`**：从窗口 `[2, 5] = [5, 9, 4, 4]` 合并 → `(5+9) + (14+4) + (18+4) = 54`！",
    ], size=16.8, bullet_color=T.TONES["mint"]["strong"], space_after=12)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p1880_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "洛谷 P1880：石子合并 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, P1880_CODE[:20],
        title="p1880_stones (1/2).cpp", hl_lines=[6, 14, 17, 18, 19],
        size_px=14.0, line_h_px=19.2, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1880_CODE[20:],
        title="p1880_stones (2/2).cpp", hl_lines=[1, 2, 4, 7, 9, 16, 17],
        size_px=14.0, line_h_px=18.2, head_h=28, pad_y=7, start_ln=21,
    )

    add_callout(s, 64, 594, 1152, 54, "复杂度 **`O(n^{3})`**（`n = 100` 时约 `10^{6}` 次操作，飞速 AC！） · 注意 `r` 的上界是 **`2n`**！", tone="sky", size=16.8)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_interval_patterns(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 举一反三", "认出这 4 类题，统统套用“枚举 `len → l → k`”！")

    add_table(
        s, 64, 160, 1152, 326,
        headers=["经典题目", "区间状态 `dp_{l,r}`", "合并代价 / 转移特征", "是否需断环成链"],
        rows=[
            ["石子合并（P1880）", "合成 1 堆的最小/最大得分", "`s_{r} - s_{l-1}`", "**是**"],
            ["能量项链（P1063）", "合并 `[l, r]` 释放的最大能量", "`a_{l} × a_{k+1} × a_{r+1}`", "**是**"],
            ["加分二叉树（P1040）", "区间构成二叉树的最大加分", "根 `k` 枚举：`dp_{l,k-1} × dp_{k+1,r} + a_{k}`", "否"],
            ["最长回文子序列（LC 516）", "`[l, r]` 内最长回文子序列长度", "两端相等：`dp_{l+1,r-1} + 2`", "否"],
        ],
        col_widths=[270, 310, 412, 160],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "amber", "violet", "mint"],
    )

    add_callout(s, 64, 526, 1152, 94, "判断信号：题目出现 **“环形”**、**“相邻合并”**、**“括号/回文子串”** 或数据范围 **`n ≤ 300`** 时，\n第一时间想到 **区间 DP**（`O(n^{3})` 正好在 `n ≤ 500` 内稳过）！", tone="sky", size=17.5)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_tree_dp_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 树形 DP 直觉", "树上没有环！后序 DFS 自底向上汇总儿子答案")

    add_card(s, 64, 156, 560, 232, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 504, 30, "树形 DP 的三步固定套路", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 92, 224, 504, 146, [
        "1. **设计状态**：`f_{u, ...}` 表示以 `u` 为根的 **子树** 最优解。",
        "2. **先递归儿子**：调用 `dfs(v)` 算出每个儿子的答案。",
        "3. **回溯时汇总**：用儿子的 `f_{v, ...}` 更新父亲 `f_{u, ...}`！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 156, 560, 232, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 30, "为什么不会有“循环依赖”？", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 684, 226, 504, 134, "一棵树是 **有向无环（分层）** 的结构：\n• 叶子节点没有儿子，直接得到初值；\n• 每个父节点只要等所有直属儿子算完；\n• 整个过程就是一次 **`O(n)` 的后序遍历**！", size=16.5, color=T.TEXT, line_spacing=1.5)

    add_code_box(
        s, 64, 418, 1152,
        [
            "void dfs(int u)",
            "{",
            "    // 1. 初始化 u 自身状态（相当于叶子边界）",
            "    for (int v : e[u])",
            "    {",
            "        dfs(v);                                  // 2. 先递归把儿子 v 算完",
            "        // 3. 回溯时用 f[v][...] 累加/更新 f[u][...]",
            "    }",
            "}",
        ],
        title="tree_dp_skeleton.cpp", hl_lines=[3, 6, 7],
        size_px=14.4, line_h_px=21.2, head_h=28, pad_y=8,
    )
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_indep_set(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 树上最大独立集", "经典模型：“选或不选”（相邻两点不能同时选）")

    # 左卡：可视化示意图
    add_card(s, 64, 156, 540, 464, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 180, 484, 28, "两种状态：选 `u` 还是不选 `u`？", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 上图：选 u -> 儿子必须不选
    add_rect(s, 92, 224, 484, 176, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=12)
    add_text(s, 112, 236, 444, 24, "情况 1：选 `u`（`f_{u,1}`） → 儿子 **全部不许选！**", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    # 边先画
    add_line(s, 334, 294, 234, 354, color=T.TEXT_MUTED, width_px=2.0)
    add_line(s, 334, 294, 434, 354, color=T.TEXT_MUTED, width_px=2.0)
    add_circle(s, 334, 294, 26, fill=T.TONES["pink"]["strong"], border=None)
    add_text(s, 308, 268, 52, 52, "选 u", size=14, color=T.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_circle(s, 234, 354, 24, fill=T.WHITE, border=T.TEXT_MUTED, border_w=2.0)
    add_text(s, 210, 330, 48, 48, "不选", size=14, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_circle(s, 434, 354, 24, fill=T.WHITE, border=T.TEXT_MUTED, border_w=2.0)
    add_text(s, 410, 330, 48, 48, "不选", size=14, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 下图：不选 u -> 儿子随意
    add_rect(s, 92, 418, 484, 176, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=12)
    add_text(s, 112, 430, 444, 24, "情况 2：不选 `u`（`f_{u,0}`） → 儿子 **可选可不选！**", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_line(s, 334, 488, 234, 548, color=T.TEXT_MUTED, width_px=2.0)
    add_line(s, 334, 488, 434, 548, color=T.TEXT_MUTED, width_px=2.0)
    add_circle(s, 334, 488, 26, fill=T.WHITE, border=T.TEXT_MUTED, border_w=2.0)
    add_text(s, 308, 462, 52, 52, "不选", size=14, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_circle(s, 234, 548, 24, fill=T.TONES["mint"]["strong"], border=None)
    add_text(s, 210, 524, 48, 48, "max", size=14, color=T.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_circle(s, 434, 548, 24, fill=T.TONES["mint"]["strong"], border=None)
    add_text(s, 410, 524, 48, 48, "max", size=14, color=T.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 右卡：状态转移公式
    add_card(s, 632, 156, 584, 464, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 662, 184, 524, 30, "两行核心转移方程（背下来！）", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 662, 234, 524, 210, [
        "初值：`f_{u,0} = 0`，`f_{u,1} = r_{u}`（`r_{u}` 是选 `u` 的权值）。",
        "**不选 `u`**：儿子 `v` 不受约束，各自取最大：\n`f_{u,0} += max(f_{v,0}, f_{v,1})`",
        "**选 `u`**：儿子 `v` 不能选，只能取 `0` 状态：\n`f_{u,1} += f_{v,0}`",
    ], size=17, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.45)

    add_rect(s, 662, 474, 524, 114, fill=T.WHITE, border=T.PRIMARY, border_w=1.5, radius=12)
    add_text(s, 682, 488, 484, 86, "最终答案在根节点 `root`：\n**`ans = max(f_{root,0}, f_{root,1})`**\n时间 **`O(n)`** · 每个点只进出 `dfs` 一次！", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p1352_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 转化", "洛谷 P1352：没有上司的舞会（`n ≤ 6000`）")

    add_card(s, 64, 158, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 30, "题目描述", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 174, [
        "公司有 `n` 位职员，每人有快乐指数 `r_{i} ∈ [-128, 127]`（**可能有负数！**）。",
        "除了校长外，每人都有唯一的 **直接上司**。",
        "若某人的直接上司来舞会，**他就不会来**；求快乐指数总和最大值。",
    ], size=16.5, space_after=12)

    add_card(s, 656, 158, 560, 260, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 182, 504, 30, "两个超级容易 WA 的读入细节！", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 226, 504, 174, [
        "**边方向**：输入 `l k` 表示 **`k` 是 `l` 的直接上司** → 建有向边 **`e[k].push_back(l)`**！",
        "**找树根**：校长不一定是 1 号！标记 `hasBoss[l] = 1`，找到唯一 **`hasBoss[i] == 0`** 的点！",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=14)

    add_callout(s, 64, 460, 1152, 148, "负数快乐值怎么办？**不用特判！**\n• 如果 `r_{u} < 0`，那么 `f_{u,1} = r_{u} + sum(f_{v,0})` 会比 `f_{u,0}` 小，父节点 `max(f_{u,0}, f_{u,1})` 自动放弃选 `u`！\n• 若全员都是负数，`f_{root,0} = 0` 会击败负数 `f_{root,1}`，完美表示“谁都不请，快乐值 0”！", tone="mint", size=17.5)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_p1352_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 样例树", "自底向上手推官方样例（7 人，全员 `r_{i} = 1`）")

    add_card(s, 64, 154, 720, 468, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 664, 26, "节点标注：`编号` / `(f_{u,0}, f_{u,1})`", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    # 树坐标
    pos = {
        5: (424, 250),
        3: (244, 376),
        4: (604, 376),
        1: (154, 514),
        2: (334, 514),
        6: (514, 514),
        7: (694, 514),
    }
    edges = [(5, 3), (5, 4), (3, 1), (3, 2), (4, 6), (4, 7)]
    # 先画边（Z-order 在圆节点之下）
    for u, v in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        add_line(s, x1, y1, x2, y2, color=T.PRIMARY_LIGHT, width_px=2.6)

    # 再画节点（选中方案：5, 1, 2, 6, 7 高亮 mint）
    picked = {5, 1, 2, 6, 7}
    labels = {
        5: ("5 (root)", "(4, 5)"),
        3: ("3", "(2, 1)"),
        4: ("4", "(2, 1)"),
        1: ("1", "(0, 1)"),
        2: ("2", "(0, 1)"),
        6: ("6", "(0, 1)"),
        7: ("7", "(0, 1)"),
    }
    for u, (cx, cy) in pos.items():
        tone = "mint" if u in picked else "slate"
        tn = T.TONES[tone]
        add_circle(s, cx, cy, 34, fill=tn["fill"], border=tn["strong"], border_w=2.2)
        title_txt, pair_txt = labels[u]
        add_text(s, cx - 32, cy - 22, 64, 22, "5" if u == 5 else str(u), size=17, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, cx - 34, cy, 68, 22, pair_txt, size=13.5, color=tn["text"], bold=(u in picked), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 右侧：逐步汇总
    add_card(s, 808, 154, 408, 468, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 834, 180, 356, 28, "自底向上计算顺序", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 834, 218, 356, 326, [
        "**叶子 1, 2, 6, 7**：\n`f_{v,0} = 0`，`f_{v,1} = 1`。",
        "**中间层 3（管 1, 2）**：\n`f_{3,0} = 1 + 1 = 2`\n`f_{3,1} = 1 + 0 + 0 = 1`。",
        "**中间层 4（管 6, 7）**：\n同上，得 `(2, 1)`。",
        "**校长 5（管 3, 4）**：\n`f_{5,0} = max(2,1) + max(2,1) = 4`\n`f_{5,1} = 1 + 2 + 2 = 5`！",
    ], size=15.2, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.28)

    add_chip(s, 834, 558, 356, 42, "输出 max(4, 5) = 5（选 5,1,2,6,7）", tone="sky", size=14.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_p1352_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1352：没有上司的舞会 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, P1352_CODE[:20],
        title="p1352_party (1/2).cpp", hl_lines=[6, 9, 10, 13, 14, 15],
        size_px=14.0, line_h_px=19.2, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1352_CODE[20:],
        title="p1352_party (2/2).cpp", hl_lines=[6, 10, 11, 15, 16, 18],
        size_px=14.0, line_h_px=19.2, head_h=28, pad_y=8, start_ln=21,
    )

    add_callout(s, 64, 588, 1152, 58, "总共只有 **`n - 1` 条边**（`for (int i = 1; i < n; i++)`）！时间与空间复杂度均为 **`O(n)`**！", tone="mint", size=16.8)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_tree_patterns(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 进阶扩展", "无根树怎么写？+ 树形 DP 常见三大变形")

    add_card(s, 64, 156, 560, 282, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 28, "若题目给的是无向边（无根树）", size=19, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 220, 504,
        [
            "void dfs(int u, int fa)",
            "{",
            "    for (int v : e[u])",
            "    {",
            "        if (v == fa) continue;  // 绝不走回头路!",
            "        dfs(v, u);",
            "        // 汇总儿子 v 到 u",
            "    }",
            "}",
        ],
        title="unrooted_tree_dfs.cpp", hl_lines=[1, 5, 6],
        size_px=14.0, line_h_px=18.2, head_h=26, pad_y=6, show_ln=False,
    )

    add_card(s, 656, 156, 560, 282, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 180, 504, 28, "三种必见的树形 DP 变形", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 684, 226, 504, 186, [
        "**最小点覆盖**（P2016 战略游戏）：每条边至少选一端，`f_{u,0} += f_{v,1}`。",
        "**树上背包**（P2015 二叉苹果树）：子树里选 `k` 条边/点，倒序合并 `01` 背包。",
        "**换根 DP**（P3478）：先自底向上算一次，再自顶向下把父亲信息传下去。",
    ], size=15.8, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.36)

    add_callout(s, 64, 464, 1152, 152, "对比记忆（极易混淆！）：\n• **最大独立集（P1352）**：两点 **不能同时选** → `f_{u,1} += f_{v,0}`，`f_{u,0} += max(f_{v,0}, f_{v,1})`。\n• **最小点覆盖（P2016）**：两点 **不能同时不选** → `f_{u,0} += f_{v,1}`，`f_{u,1} += min(f_{v,0}, f_{v,1})`。", tone="sky", size=16.8)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_dp_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 四大 DP 横向串联", "线性 / 背包 / 区间 / 树形：一张图看懂怎么选模型！")

    add_table(
        s, 64, 164, 1152, 344,
        headers=["DP 类型", "状态维度", "拓扑依赖方向", "典型复杂度", "经典代表题"],
        rows=[
            ["线性 DP（第 24 讲）", "`dp_{i}` / `dp_{i,j}`", "下标从小到大", "`O(n)` ~ `O(n^{2})`", "LIS、LCS、最大子段和"],
            ["背包 DP（第 25 讲）", "`dp_{j}`（容量）", "01 倒序 / 完全正序", "`O(nV)`", "P1048、P1616、P1776"],
            ["区间 DP（第 26 讲）", "`dp_{l,r}`（区间）", "长度 `len` 从小到大", "`O(n^{3})`", "P1880 石子合并"],
            ["树形 DP（第 26 讲）", "`f_{u,0/1}`（子树）", "后序 DFS 自底向上", "`O(n)`", "P1352 没有上司的舞会"],
        ],
        col_widths=[230, 210, 250, 200, 262],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "amber", "mint"],
    )

    add_callout(s, 64, 540, 1152, 86, "解题第一步永远不是写代码，而是问自己：**① 状态代表什么？ ② 它依赖谁？ ③ 按什么顺序算？**", tone="mint", size=18)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "区间 DP 与树形 DP 最容易踩的 6 个坑")

    pitfalls = [
        ("1", "区间 DP 按 `l` 枚举", "必须最外层枚举 **`len`**！按 `l` 枚举时 `dp_{k+1,r}` 还没算出来。", "pink"),
        ("2", "右端点 `r` 漏减 1", "闭区间长度为 `len`，右端点是 **`l + len - 1`**，不是 `l + len`！", "amber"),
        ("3", "断环成链数组开小", "`a[]`, `s[]`, `dpMin[][]`, `dpMax[][]` 全都必须开到 **`2n + 5`**。", "pink"),
        ("4", "P1352 边方向建反", "输入 `l k` 表示 `k` 是上司，应建 **`e[k].push_back(l)`**。", "violet"),
        ("5", "树根硬写 `dfs(1)`", "题目没说 1 号是校长！必须找 **`!hasBoss[i]`** 的点作为 `root`。", "amber"),
        ("6", "无根树忘判 `v == fa`", "双向存边漏判 `v == fa`，会直接死循环爆栈！", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_practice(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战练习清单", "按难度分级刷题，巩固区间 DP 与树形 DP")

    add_table(
        s, 64, 166, 1152, 344,
        headers=["难度", "题号", "题目名称", "核心练习点"],
        rows=[
            ["入门", "P1775", "石子合并（弱化版）", "线性区间 DP + 前缀和模板"],
            ["入门", "P1352", "没有上司的舞会", "树形 DP 选或不选（最大独立集）"],
            ["进阶", "P1880", "石子合并（环形）", "断环成链 + 同时维护最小/最大"],
            ["进阶", "P1063", "能量项链", "断环成链 + 乘积合并转移"],
            ["进阶", "P2016", "战略游戏", "树形 DP 最小点覆盖对比"],
            ["挑战", "P2015", "二叉苹果树", "树形 DP + 背包合并（25+26 融合！）"],
        ],
        col_widths=[120, 140, 320, 572],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "mint", "sky", "sky", "violet", "amber"],
    )

    add_callout(s, 64, 544, 1152, 76, "强烈建议刷完 P1352 后立刻做 P2016《战略游戏》，把“最大独立集”和“最小点覆盖”的差异刻进 DNA！", tone="violet", size=17)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 本讲总结", "一页回顾区间 DP 与树形 DP 两大模板")

    add_card(s, 64, 162, 560, 356, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 190, 500, 30, "区间 DP 核心三板斧", size=21, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 240, 500, 236, [
        "**状态**：`dp_{l,r}` 表示区间 `[l, r]` 最优解。",
        "**顺序**：外层 **`len = 2 → n`**，内层 `l`，算出 `r = l + len - 1`，再枚举分界点 `k`。",
        "**断环成链**：复制一份接在后面开 **`2n`**，最后扫所有长为 `n` 的窗口 `[i, i+n-1]`。",
        "**代表题**：洛谷 P1880《石子合并》（`O(n^{3})`）。",
    ], size=16.5, bullet_color=T.PRIMARY, space_after=14)

    add_card(s, 656, 162, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 190, 500, 30, "树形 DP 核心三板斧", size=21, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 240, 500, 236, [
        "**状态**：`f_{u,0}` 不选 `u`，`f_{u,1}` 选 `u`。",
        "**顺序**：**后序 DFS**，先递归 `dfs(v)`，回溯时汇总给父亲 `u`。",
        "**转移**：`f_{u,0} += max(f_{v,0}, f_{v,1})`；`f_{u,1} += f_{v,0}`。",
        "**代表题**：洛谷 P1352《没有上司的舞会》（`O(n)`）。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    add_callout(s, 64, 548, 1152, 78, "下一讲预告（第 27 讲）：**状压 DP 与数位 DP** —— 用二进制整数压状态，轻松搞定小 `n` 棋盘与大范围数字计数！", tone="amber", size=17.5)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_interval_intro,
        slide_04_linear_stone,
        slide_05_interval_trace,
        slide_06_circle_to_line,
        slide_07_p1880_intro,
        slide_08_p1880_code,
        slide_09_interval_patterns,
        slide_10_tree_dp_intro,
        slide_11_indep_set,
        slide_12_p1352_intro,
        slide_13_p1352_trace,
        slide_14_p1352_code,
        slide_15_tree_patterns,
        slide_16_dp_compare,
        slide_17_pitfalls,
        slide_18_practice,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
