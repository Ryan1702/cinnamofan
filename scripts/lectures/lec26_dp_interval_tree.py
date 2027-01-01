"""生成第 26 讲 PPTX：区间 DP 与树形 DP（CinnamoFan 天空浅蓝白主题，46 页课堂投影大字版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_array_strip,
    add_arrow,
    add_badge_num,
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

TOTAL = 46
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 26 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "26-区间DP与树形DP.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
STONE_LINEAR_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 300",
    "using namespace std;",
    "const int INF = 1e9;",
    "int a[Maxn + 5], s[Maxn + 5];",
    "int dp[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        s[i] = s[i - 1] + a[i];",
    "    }",
    "    for (int len = 2; len <= n; len++)",
    "        for (int l = 1; l + len - 1 <= n; l++)",
    "        {",
    "            int r = l + len - 1;",
    "            dp[l][r] = INF;",
    "            int cost = s[r] - s[l - 1];",
    "            for (int k = l; k < r; k++)",
    "                dp[l][r] = min(dp[l][r],",
    "                    dp[l][k] + dp[k + 1][r] + cost);",
    "        }",
    "    cout << dp[1][n] << '\\n';",
    "    return 0;",
    "}",
]

P1880_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200",
    "using namespace std;",
    "const int INF = 1e9;",
    "int a[Maxn + 5], s[Maxn + 5];",
    "int dpMin[Maxn + 5][Maxn + 5];",
    "int dpMax[Maxn + 5][Maxn + 5];",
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

PAL_INSERT_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "using namespace std;",
    "int dp[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    int n = (int)s.size();",
    "    for (int len = 2; len <= n; len++)",
    "        for (int l = 0; l + len - 1 < n; l++)",
    "        {",
    "            int r = l + len - 1;",
    "            if (s[l] == s[r])",
    "                dp[l][r] = dp[l + 1][r - 1];",
    "            else",
    "                dp[l][r] = min(dp[l + 1][r],",
    "                    dp[l][r - 1]) + 1;",
    "        }",
    "    cout << dp[0][n - 1] << '\\n';",
    "    return 0;",
    "}",
]

SUBTREE_SZ_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "vector<int> e[Maxn + 5];",
    "int sz[Maxn + 5];",
    "void dfs(int u, int fa)",
    "{",
    "    sz[u] = 1;",
    "    for (int v : e[u])",
    "    {",
    "        if (v == fa)",
    "            continue;",
    "        dfs(v, u);",
    "        sz[u] += sz[v];",
    "    }",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i < n; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        e[u].push_back(v);",
    "        e[v].push_back(u);",
    "    }",
    "    dfs(1, 0);",
    "    for (int i = 1; i <= n; i++)",
    "        cout << sz[i] << (i == n ? '\\n' : ' ');",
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


# =====================================================================
# 复用排版辅助函数
# =====================================================================
def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：消除右侧空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            slide, x + 20, cy + 16, w - 36, num, title,
            tone=tone, r=19, num_size=17, title_size=22.5,
        )
        add_bullets(
            slide, x + 24, cy + 68, w - 44, h1 - 80, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, cause, counter, right, motto, tone="pink"):
    """结构化四段式避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(
        slide, x + 22, y + 10, w - 44, num, title,
        tone=tone, r=17, num_size=16, title_size=22,
    )
    band_y = y + 54
    band_h = h - 66
    specs = [
        ("错因", cause, "slate", 252),
        ("反例", counter, "pink", 268),
        ("正确写法", right, "mint", 316),
        ("口诀", motto, "amber", 232),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(slide, cx, band_y, bw, 28, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 16, bw, 12, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 28, label,
            size=16, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE,
            align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 30, bw - 20, band_h - 34, body,
            size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE,
            align=PP_ALIGN.CENTER, line_spacing=1.24, code_color=tn["text"],
        )
        cx += bw + gap


def _draw_tree_node(slide, cx, cy, r, line1, line2=None, tone="sky", s1=18, s2=16):
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.2)
    if line2 is None:
        add_text(
            slide, cx - r, cy - r, 2 * r, 2 * r, str(line1),
            size=s1, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
    else:
        add_text(
            slide, cx - r, cy - r * 0.68, 2 * r, r * 0.72, str(line1),
            size=s1, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
        add_text(
            slide, cx - r - 4, cy + 1, 2 * r + 8, r * 0.70, str(line2),
            size=s2, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )


def _draw_sample_tree_edges(slide, pos):
    for u, v in [(5, 3), (5, 4), (3, 1), (3, 2), (4, 6), (4, 7)]:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        add_line(slide, x1, y1, x2, y2, color=T.PRIMARY_LIGHT, width_px=2.8)


# =====================================================================
# 01 封面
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 26 讲", tone="sky", size=17)

    add_text(s, 72, 198, 640, 148, "区间 DP 与\n树形 DP", size=58, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 368, 620, 36, "Interval DP & Tree DP", size=22, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 422, 118, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 620, 74,
        "跳出“从左到右”的线性思维！\n学会在 **区间长度** 与 **树上子树** 两大维度做 DP。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.48,
    )

    add_chip(s, 72, 548, 166, 42, "枚举区间长度", tone="sky", size=17)
    add_chip(s, 252, 548, 166, 42, "断环成链技巧", tone="amber", size=17)
    add_chip(s, 432, 548, 166, 42, "树上选或不选", tone="mint", size=17)
    add_text(s, 72, 640, 620, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 738, 132, 478, 472, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 160, 422, 32, "本讲两大拓扑顺序预览", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 770, 210, 414, 128, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_text(s, 786, 224, 382, 28, "区间 DP：从小区间合并到大区间", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 268, ["[l, k]", "+", "[k+1, r]"],
        cell_w=112, cell_h=46, gap=8,
        tones=["sky", "white", "violet"], size=17,
        center_in=(770, 414),
    )

    add_rect(s, 770, 358, 414, 152, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 786, 372, 382, 28, "树形 DP：后序 DFS 自底向上汇总", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(
        s, 786, 408, 382, 86,
        "不选 `u`：`f_{u,0} += max(f_{v,0}, f_{v,1})`\n选 `u`：`f_{u,1} += f_{v,0}`\n先算完所有儿子 `v`，再回溯算 `u`",
        size=16.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_chip(s, 780, 534, 394, 44, "配套：洛谷 P1880 & P1352", tone="amber", size=16.5)


# =====================================================================
# 02–03 导学与核心思想
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "从线性到非线性：本讲知识地图", kicker_size=18, title_size=38)

    cards = [
        ("01", "区间 DP 与填表顺序", "以 `[l, r]` 为状态，按长度 `len` 枚举。\n讲透对角线填表与石子合并手推。", "sky", 64, 154),
        ("02", "断环成链与两端收缩", "复制 `2n` 链解决洛谷 P1880 环形合并。\n再学回文串最少插入这一收缩形态。", "amber", 656, 154),
        ("03", "树形 DP 与独立集", "后序 DFS 自底向上，区分有根与无根树。\n精讲洛谷 P1352 选或不选与负权边界。", "mint", 64, 356),
        ("04", "模型拓展与避坑", "对比最小点覆盖，预告树上背包与换根。\n配备 6 张四段式高频避坑卡。", "violet", 656, 356),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 84, 456, 72, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 562, 1152, 80,
        "所有 DP 的灵魂都一样：**按拓扑序计算**——算当前状态时，它依赖的子状态必须已经算完！",
        tone="sky", size=20.5,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


def slide_03_why_nonlinear(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 核心思想", "为什么需要跳出“从左到右”？", kicker_size=18, title_size=38)

    add_table(
        s, 64, 156, 1152, 342,
        headers=["DP 类型", "状态定义", "计算顺序（拓扑序）", "常见复杂度"],
        rows=[
            ["线性 DP", "`dp[i]` 前 `i` 个元素", "下标 `i` 从 `1` 到 `n`", "`O(n)` ~ `O(n^{2})`"],
            ["背包 DP", "`dp[j]` 容量为 `j`", "01 倒序 / 完全正序", "`O(nV)`"],
            ["区间 DP", "`dp[l][r]` 区间 `[l, r]`", "长度 `len` 从 `2` 到 `n`", "`O(n^{3})`"],
            ["树形 DP", "`f[u][s]` 以 `u` 为根子树", "后序 DFS 自底向上", "`O(n)`"],
        ],
        col_widths=[190, 322, 360, 280],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "amber", "mint"],
    )

    add_callout(
        s, 64, 536, 1152, 108,
        "遇到“合并相邻区间”或“树上父子约束”时，不存在简单的 `i - 1 → i` 顺序；\n我们要用 **区间长度**（从小到大）和 **子树后序**（从叶到根）来保证无后效性！",
        tone="mint", size=20.0,
    )
    add_footer(s, 3, TOTAL, LABEL, size=15)


# =====================================================================
# 04–07 区间 DP 核心思想与填表顺序
# =====================================================================
def slide_04_interval_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 区间 DP 直觉", "什么是区间 DP？以 [l, r] 为状态", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 576, 488, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 178, 516, 32, "核心分解思想", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 224, 516, 184, [
        "用 **`dp[l][r]`** 表示闭区间 `[l, r]` 的最优答案。",
        "最后一步合并，一定发生在某个分界点 **`k`**。",
        "大区间被一刀劈成 **`[l, k]` 与 `[k + 1, r]`**。",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.34)

    # 下方合成分解矢量图（先画箭头再画节点）
    add_rect(s, 92, 424, 520, 186, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.2, radius=14)
    add_arrow(s, 232, 496, 294, 528, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 472, 496, 410, 528, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 114, 444, 180, 62, "[l, k]", "更短左区间", tone="sky", title_size=19, sub_size=16)
    add_flow_node(s, 410, 444, 180, 62, "[k+1, r]", "更短右区间", tone="violet", title_size=19, sub_size=16)
    add_flow_node(s, 244, 530, 216, 62, "[l, r]", "合并后的大区间", tone="mint", title_size=19, sub_size=16)

    add_card(s, 668, 152, 548, 488, tone="sky", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 698, 178, 488, 32, "两大识别特征与信号", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 698, 226, 488, 252, [
        "**相邻操作**：每次合并相邻两堆或切开一段。",
        "**两端收缩**：判断回文、消消乐、括号匹配。",
        "**数据范围**：常见 `n ≤ 500`（`O(n^{3})` 稳过）。",
        "**常见变形**：环形题（断环成链）、带乘积合并。",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_rect(s, 698, 502, 488, 108, fill=T.WHITE, border=T.PRIMARY, border_w=1.4, radius=12)
    add_text(
        s, 718, 514, 448, 84,
        "子区间严格更短！\n`len([l, k]) < len([l, r])`\n`len([k+1, r]) < len([l, r])`",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30,
    )
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_diag_order(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 区间 DP 顺序", "为什么必须按长度 len 从小到大？", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 588, 492, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 532, 30, "上三角矩阵：沿对角线一层层向右上推", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 180, 214,
        values=[
            ["L1", "L2", "L3", "L4"],
            ["×", "L1", "L2", "L3"],
            ["×", "×", "L1", "L2"],
            ["×", "×", "×", "L1"],
        ],
        cell_size=70, gap=10,
        row_labels=["l=1", "l=2", "l=3", "l=4"],
        col_labels=["r=1", "r=2", "r=3", "r=4"],
        highlights={
            (0, 0): "slate", (1, 1): "slate", (2, 2): "slate", (3, 3): "slate",
            (0, 1): "sky", (1, 2): "sky", (2, 3): "sky",
            (0, 2): "amber", (1, 3): "amber",
            (0, 3): "mint",
            (1, 0): "white", (2, 0): "white", (2, 1): "white",
            (3, 0): "white", (3, 1): "white", (3, 2): "white",
        },
        font_size=21, label_size=16,
    )
    # 沿对角线推进箭头
    add_arrow(s, 228, 574, 534, 574, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_text(s, 108, 590, 500, 36, "推进方向：先填 L1，再填 L2，再填 L3，最后填 L4", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 680, 150, 536, 492, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 710, 178, 476, 32, "每一层的依赖关系", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 710, 228, 476, 272, [
        "灰 `L1`：单元素区间，初值已知。",
        "蓝 `L2`：只依赖两个 `L1`（正下方与正左方）。",
        "黄 `L3`：只依赖 `L1` 与 `L2`（都在左下方）。",
        "绿 `L4`：目标 `[1, n]`，所有依赖均已算完！",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_rect(s, 710, 514, 476, 98, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.5, radius=12)
    add_text(
        s, 730, 526, 436, 74,
        "左下角的矩阵不需要填！\n因为合法区间必须满足 **`l ≤ r`**。",
        size=19.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_wrong_order(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 顺序对比", "逐行正序填表到底错在哪里？", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 588, 430, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 174, 532, 30, "错误顺序：外层 `l = 1→4`，内层 `r = l→4`", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画背景格子
    add_grid(
        s, 152, 224,
        values=[
            ["√", "√", "√", "?"],
            ["×", "空", "空", "空"],
            ["×", "×", "空", "空"],
            ["×", "×", "×", "空"],
        ],
        cell_size=72, gap=10,
        row_labels=["l=1", "l=2", "l=3", "l=4"],
        col_labels=["r=1", "r=2", "r=3", "r=4"],
        highlights={
            (0, 0): "mint", (0, 1): "mint", (0, 2): "mint",
            (0, 3): "amber",
            (1, 3): "pink", (2, 3): "pink", (3, 3): "pink",
            (1, 1): "slate", (1, 2): "slate", (2, 2): "slate",
        },
        font_size=21, label_size=16,
    )
    # 依赖箭头从下方的空格子指向 (0,3)
    add_arrow(s, 480, 344, 480, 316, color=T.TONES["pink"]["strong"], width_px=3.0)

    add_card(s, 680, 150, 536, 430, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 710, 178, 476, 32, "现场抓包：读到了未算的格子！", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 710, 232, 476, 312, [
        "算第 1 行 **`dp[1][4]`** 时，枚举到 `k = 1`：",
        "公式要读取 **`dp[2][4]`**（第 2 行第 4 列）。",
        "但 `l = 2` 还没轮到！里面装的全是 **`0` 或垃圾值**。",
        "答案直接错掉，而且编译运行**不会报任何错**！",
    ], size=20.0, bullet_color=T.TONES["pink"]["strong"], space_after=16, line_spacing=1.34)

    add_callout(
        s, 64, 598, 1152, 58,
        "口诀：外层 **`len` 从小到大**，永远保证“正左方”和“正下方”的小区间先算完！",
        tone="amber", size=20.5,
    )
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_interval_template(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 通用模板", "区间 DP 三重循环标准骨架", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 1152,
        [
            "for (int len = 2; len <= n; len++)                 // 1. 外层枚举区间长度",
            "    for (int l = 1; l + len - 1 <= n; l++)         // 2. 中层枚举左端点 l",
            "    {",
            "        int r = l + len - 1;                       // 计算闭区间右端点 r",
            "        dp[l][r] = INF;                            // 求最小值先设无穷大",
            "        for (int k = l; k < r; k++)                // 3. 内层枚举分界点 k",
            "            dp[l][r] = min(dp[l][r],",
            "                dp[l][k] + dp[k + 1][r] + cost(l, r));",
            "    }",
        ],
        title="interval_dp_template.cpp", hl_lines=[1, 4, 5, 6],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16,
    )

    cards = [
        ("1", "外层：len = 2 .. n", "`len = 1` 是单元素初值。\n通常为 `0`，全局数组默认就绪。", "sky"),
        ("2", "中层：r = l + len - 1", "闭区间 `[l, r]` 长度为 `r - l + 1`。\n别漏减 `1`，循环条件防 `r > n`。", "amber"),
        ("3", "内层：l ≤ k < r", "切点 `k` 让左右都非空。\n左 `[l, k]`，右 `[k + 1, r]`。", "mint"),
    ]
    for idx, (num, title, body, tone) in enumerate(cards):
        cx = 64 + idx * 394
        add_card(s, cx, 492, 364, 152, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 18, 510, 326, num, title, tone=tone, r=18, num_size=16, title_size=21.5)
        add_text(s, cx + 22, 562, 320, 68, body, size=18.5, color=T.TEXT_SUB, line_spacing=1.35)
    add_footer(s, 7, TOTAL, LABEL, size=15)


# =====================================================================
# 08–13 链式石子合并（前缀和 + 手推 + 分段代码）
# =====================================================================
def slide_08_linear_stone_model(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 链式石子合并", "题意建模：逆向看“最后一次合并”", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 96, 170, 1088, 32,
        "排成一排的 `n` 堆石子，每次只能合并 **相邻两堆**，代价为两堆之和，求合成 1 堆的最小总代价",
        size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER,
    )
    add_arrow(s, 364, 290, 466, 290, color=T.TONES["sky"]["strong"], width_px=2.8)
    add_arrow(s, 916, 290, 814, 290, color=T.TONES["violet"]["strong"], width_px=2.8)
    add_flow_node(s, 114, 240, 250, 100, "左子区间 [l, k]", "最小代价 dp[l][k]", tone="sky", title_size=20.5, sub_size=17)
    add_flow_node(s, 470, 228, 340, 124, "最后合成 [l, r]", "总代价 + sum(l, r)", tone="mint", title_size=22, sub_size=18)
    add_flow_node(s, 916, 240, 250, 100, "右子区间 [k+1, r]", "最小代价 dp[k+1][r]", tone="violet", title_size=20.5, sub_size=17)

    add_card(s, 64, 412, 560, 230, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 438, 500, 32, "为什么最后一步代价固定？", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 96, 486, 500, 140, [
        "无论 `[l, k]` 内部怎么合并，总重不变。",
        "无论 `[k + 1, r]` 怎么合并，总重也不变。",
        "合在一起那一步的代价恒等于 **区间总和**。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.32)

    add_card(s, 656, 412, 560, 230, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 688, 438, 500, 32, "状态转移方程与初值", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 688, 486, 500, 140, [
        "初值：单堆无需合并，**`dp[i][i] = 0`**。",
        "转移：`min(dp[l][k]+dp[k+1][r]) + sum`。",
        "目标：最终输出 **`dp[1][n]`**。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.32)
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_prefix_sum_opt(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 前缀和优化", "用前缀和 O(1) 算出合并代价", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 238, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 174, 210, 44, "原数组 `a[]`", size=20, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 330, 178, ["4", "5", "9", "4"],
        cell_w=108, cell_h=52, gap=14,
        indices=["a[1]", "a[2]", "a[3]", "a[4]"],
        tones=["white", "sky", "sky", "white"], size=21, index_size=16,
    )
    add_text(s, 94, 286, 210, 44, "前缀和 `s[]`", size=20, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 208, 290, ["0", "4", "9", "18", "22"],
        cell_w=108, cell_h=52, gap=14,
        indices=["s[0]", "s[1]", "s[2]", "s[3]", "s[4]"],
        tones=["slate", "amber", "white", "mint", "white"], size=21, index_size=16,
    )
    add_text(
        s, 858, 224, 334, 110,
        "求 `[2, 3]` 区间和：\n**`s[3] - s[1]`**\n`= 18 - 4 = 14`",
        size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_table(
        s, 64, 418, 1152, 198,
        headers=["区间和计算方式", "单次耗时", "总时间复杂度", "n = 300 运算量"],
        rows=[
            ["每次用 `for` 循环累加", "`O(n)`", "`O(n^{4})`", "约 `8 × 10^{9}`（必 TLE）"],
            ["预处理前缀和 `s[r] - s[l - 1]`", "`O(1)`", "`O(n^{3})`", "约 `2.7 × 10^{7}`（稳过）"],
        ],
        col_widths=[360, 160, 220, 412],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "mint"],
    )
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_linear_trace_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 手推填表 (1/2)", "链式 [4, 5, 9, 4]：len=1 与 len=2", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 492, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 504, 30, "已完成：对角线 `len=1` 与蓝色 `len=2`", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 166, 214,
        values=[
            ["0", "9", "?", "?"],
            ["-", "0", "14", "?"],
            ["-", "-", "0", "13"],
            ["-", "-", "-", "0"],
        ],
        cell_size=70, gap=10,
        row_labels=["l=1", "l=2", "l=3", "l=4"],
        col_labels=["r=1", "r=2", "r=3", "r=4"],
        highlights={
            (0, 0): "slate", (1, 1): "slate", (2, 2): "slate", (3, 3): "slate",
            (0, 1): "sky", (1, 2): "sky", (2, 3): "sky",
        },
        font_size=24, label_size=16,
    )
    add_chip(s, 134, 580, 420, 42, "前缀和 s = [0, 4, 9, 18, 22]", tone="slate", size=17)

    add_card(s, 654, 150, 562, 492, tone="sky", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 684, 178, 502, 32, "逐格手推过程", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 228, 502, 340, [
        "**`len = 1`（灰）**：\n单堆无需合并，全部 `dp[i][i] = 0`。",
        "**`[1, 2]`（`k = 1`）**：\n`0 + 0 + (s[2] - s[0]) = 9`。",
        "**`[2, 3]`（`k = 2`）**：\n`0 + 0 + (s[3] - s[1]) = 14`。",
        "**`[3, 4]`（`k = 3`）**：\n`0 + 0 + (s[4] - s[2]) = 13`。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.32)

    add_text(s, 684, 586, 502, 36, "下一步：用灰 + 蓝算出黄色 `len = 3`！", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_linear_trace_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 手推填表 (2/2)", "链式 [4, 5, 9, 4]：len=3 与 len=4", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 492, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 504, 30, "全部完成：最终答案 `dp[1][4] = 44`", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 166, 214,
        values=[
            ["0", "9", "27", "44"],
            ["-", "0", "14", "31"],
            ["-", "-", "0", "13"],
            ["-", "-", "-", "0"],
        ],
        cell_size=70, gap=10,
        row_labels=["l=1", "l=2", "l=3", "l=4"],
        col_labels=["r=1", "r=2", "r=3", "r=4"],
        highlights={
            (0, 0): "slate", (1, 1): "slate", (2, 2): "slate", (3, 3): "slate",
            (0, 1): "sky", (1, 2): "sky", (2, 3): "sky",
            (0, 2): "amber", (1, 3): "amber",
            (0, 3): "mint",
        },
        font_size=24, label_size=16,
    )
    add_chip(s, 134, 580, 420, 42, "最优切点：k = 2 → (4+5) 与 (9+4)", tone="mint", size=16.5)

    add_card(s, 654, 150, 562, 492, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 502, 32, "枚举所有分界点 `k` 取最小", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 226, 502, 384, [
        "**`dp[1][3]`**（`cost = 18`）：\n`k=1`: `0+14+18=32` | `k=2`: `9+0+18=27` → **`27`**",
        "**`dp[2][4]`**（`cost = 18`）：\n`k=2`: `0+13+18=31` | `k=3`: `14+0+18=32` → **`31`**",
        "**`dp[1][4]`**（`cost = 22`）：\n`k=1`: `0 + 31 + 22 = 53`\n`k=2`: `9 + 13 + 22 = 44`（最小！）\n`k=3`: `27 + 0 + 22 = 49`",
    ], size=19.0, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)
    add_footer(s, 11, TOTAL, LABEL, size=15)


def slide_12_stone_linear_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 链式代码 (1/2)", "链式石子合并：数组、读入与前缀和", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, STONE_LINEAR_CODE[:15],
        title="stone_linear.cpp (1/2)", hl_lines=[4, 5, 6, 14],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16, h=486,
    )
    _add_dual_cards(
        s, 770, 150, 446, 486, 20,
        ("1", "全局变量默认清零", [
            "`dp[i][i]` 自动为 **`0`**。",
            "`s[0]` 自动为 **`0`**，安全。",
            "`INF = 1e9` 防溢出够用。",
        ], "sky"),
        ("2", "样例前缀和快照", [
            "输入 `n = 4`，`4 5 9 4`。",
            "`s[1..4]` = `4, 9, 18, 22`。",
            "边读入边累加，省一次循环。",
        ], "mint"),
    )
    add_footer(s, 12, TOTAL, LABEL, size=15)


def slide_13_stone_linear_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 链式代码 (2/2)", "链式石子合并：三重循环与输出", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 680, STONE_LINEAR_CODE[15:],
        title="stone_linear.cpp (2/2)", hl_lines=[1, 4, 5, 6, 8, 9, 11],
        size_px=18.0, line_h_px=28.8, head_h=36, pad_y=12, start_ln=16, title_size=16, h=450,
    )
    _add_dual_cards(
        s, 770, 146, 446, 450, 20,
        ("1", "先置 `INF` 再取 `min`", [
            "算 `dp[l][r]` 前必须设为 `INF`。",
            "`cost` 提到 `k` 循环外只算一次。",
        ], "amber"),
        ("2", "样例核对与复杂度", [
            "`[4, 5, 9, 4]` 输出 **`44`**。",
            "时间 `O(n^{3})`，空间 `O(n^{2})`。",
        ], "mint"),
    )
    add_callout(s, 64, 610, 1152, 52, "小边界：`n = 1` 时 `len = 2 <= 1` 不执行，直接输出 `dp[1][1] = 0` √", tone="sky", size=18.5)
    add_footer(s, 13, TOTAL, LABEL, size=15)


# =====================================================================
# 14–20 环形石子合并（断环成链 + P1880 完整分段）
# =====================================================================
def slide_14_ring_puzzle(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 断环成链", "环形石子合并：为何 44 不是最优？", kicker_size=18, title_size=38)

    # 左卡：环形图示（先画连线，再画圆节点）
    add_card(s, 64, 150, 560, 492, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 174, 504, 30, "4 堆石子围成一个圆环", size=22, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    cx, cy, R = 344, 376, 116
    # 环形圆线
    add_circle(s, cx, cy, R, fill=None, border=T.PRIMARY_LIGHT, border_w=3.5)
    # 标记第 4 堆与第 1 堆之间切口（左上弧）
    add_line(s, cx - 102, cy - 102, cx - 64, cy - 64, color=T.TONES["pink"]["strong"], width_px=3.6, dash=True)
    add_text(s, cx - 130, 558, 260, 34, "绿色相邻两堆可先合并！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    ring_nodes = [
        (cx, cy - R, "4", "第 1 堆", "mint"),
        (cx + R, cy, "5", "第 2 堆", "sky"),
        (cx, cy + R, "9", "第 3 堆", "sky"),
        (cx - R, cy, "4", "第 4 堆", "mint"),
    ]
    for nx, ny, val, tag, tone in ring_nodes:
        _draw_tree_node(s, nx, ny, 36, val, tone=tone, s1=25)

    add_card(s, 654, 150, 562, 492, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 178, 502, 32, "把第 4 堆和第 1 堆先合起来！", size=22.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 232, 502, 260, [
        "第 4 堆 `4` 与第 1 堆 `4` 在环上 **紧挨着**！",
        "第 1 步：`4 + 4 = 8`（代价 `8`）。",
        "第 2 步：`8 + 5 = 13`（代价 `13`）。",
        "第 3 步：`13 + 9 = 22`（代价 `22`）。",
    ], size=20.0, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.34)

    add_rect(s, 684, 514, 502, 96, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.8, radius=12)
    add_text(
        s, 704, 526, 462, 72,
        "总代价 = `8 + 13 + 22 = `**`43`**\n比链式的 **`44`** 更小！",
        size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
    )
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_circle_to_line(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 断环成链", "核心技巧：复制一倍，2n 链覆盖所有环", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 268, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(
        s, 96, 174, 1088, 30,
        "原环 `[4, 5, 9, 4]` → 复制成长度为 `2n = 8` 的链（`a[i + n] = a[i]`）",
        size=20, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER,
    )
    add_array_strip(
        s, 0, 248, ["4", "5", "9", "4", "4", "5", "9", "4"],
        cell_w=100, cell_h=56, gap=14,
        indices=["1", "2", "3", "4", "5", "6", "7", "8"],
        tones=["sky", "sky", "sky", "mint", "mint", "mint", "mint", "slate"],
        size=22, center_in=(64, 1152), index_size=16,
    )
    add_line(s, 533, 318, 975, 318, color=T.TONES["mint"]["strong"], width_px=3.5)
    add_text(
        s, 96, 336, 1088, 62,
        "绿色长度为 `n = 4` 的窗口 **`[4, 7] = [4, 4, 5, 9]`** → 最小代价恰好为 **`43`**！",
        size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 444, 560, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 468, 500, 32, "为什么不漏掉任何一种切法？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 94, 514, 500, 108,
        "环上共有 `n` 个切口，恰好对应链上\n**`[1, n]`, `[2, n+1]`, ..., `[n, 2n-1]`**\n这 `n` 个长度为 `n` 的连续窗口。",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 656, 444, 560, 198, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 686, 468, 500, 32, "只跑 1 次 DP，省下 n 倍时间！", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(
        s, 686, 514, 500, 108,
        "无需枚举 `n` 次切口再各跑一次 `O(n^{3})`。\n在 `2n` 长链上**只跑 1 次**（`len ≤ n`），\n最后扫一遍 `i = 1..n` 取最优即可。",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )
    add_footer(s, 15, TOTAL, LABEL, size=15)


def slide_16_p1880_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 P1880", "洛谷 P1880：同时求最小与最大得分", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 520, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 176, 464, 32, "题目要求（`n ≤ 100`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 464, 166, [
        "圆形操场摆放 `n` 堆石子，相邻合并。",
        "同时输出合成 1 堆的 **最小** 与 **最大** 得分。",
        "断环成链后数组开 **`Maxn = 200`**。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.34)

    add_table(
        s, 612, 150, 604, 260,
        headers=["数组", "初值", "转移", "汇总答案"],
        rows=[
            ["`dpMin`", "`INF`", "取 `min`", "`min(dpMin[i][i+n-1])`"],
            ["`dpMax`", "`0`", "取 `max`", "`max(dpMax[i][i+n-1])`"],
        ],
        col_widths=[116, 100, 110, 278],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "amber"],
    )

    add_card(s, 64, 438, 1152, 204, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 464, 1088, 32, "官方样例：`n = 4`，石子 `[4, 5, 9, 4]`", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_bullets(s, 110, 512, 1060, 112, [
        "**最小得分 `43`**：窗口 `[4, 7] = [4, 4, 5, 9]` → `(4+4) + (8+5) + (13+9) = 43`。",
        "**最大得分 `54`**：窗口 `[2, 5] = [5, 9, 4, 4]` → `(5+9) + (14+4) + (18+4) = 54`。",
    ], size=20.0, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.32)
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_p1880_naming_warning(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P1880 细节", "致命撞名提醒：绝不用 fmin / fmax！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 182, 500, 32, "× 危险写法：命名为 fmin / fmax", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 94, 232, 500,
        [
            "#include <bits/stdc++.h>",
            "using namespace std;",
            "int fmin[205][205];  // 编译报错 CE!",
            "int fmax[205][205];  // 与 <cmath> 冲突!",
        ],
        title="bad_name.cpp", hl_lines=[3, 4],
        size_px=17.5, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 94, 412, 500, 74,
        "标准库 `<cmath>` 已定义 `fmin()` 与 `fmax()`，\n在 `using namespace std;` 下直接编译报错！",
        size=18.5, color=T.TONES["pink"]["text"], line_spacing=1.36,
    )

    add_card(s, 656, 154, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 182, 500, 32, "√ 安全写法：命名为 dpMin / dpMax", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 232, 500,
        [
            "#include <bits/stdc++.h>",
            "using namespace std;",
            "int dpMin[205][205]; // 语义清晰无冲突",
            "int dpMax[205][205]; // 放心提交评测",
        ],
        title="safe_name.cpp", hl_lines=[3, 4],
        size_px=17.5, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 686, 412, 500, 74,
        "另一个好习惯：用 `r = l + len - 1` 检查 **`<= 2n`**，\n并且 `len` 只要枚举到 **`n`** 就够了，无需算到 `2n`！",
        size=18.5, color=T.TONES["mint"]["text"], line_spacing=1.36,
    )

    add_callout(
        s, 64, 540, 1152, 92,
        "考场保命提示：全局数组千万别起 `y1`、`next`、`left`、`right`、`fmin`、`fmax`、`time` 等与标准库撞名的名字！",
        tone="amber", size=20.0,
    )
    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_p1880_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P1880 代码 (1/3)", "P1880 代码：数组定义与断环复制", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 690, P1880_CODE[:16],
        title="p1880.cpp (1/3 · 复制成链)", hl_lines=[2, 6, 7, 15],
        size_px=17.5, line_h_px=26.8, head_h=36, pad_y=12, title_size=16, h=490,
    )
    _add_dual_cards(
        s, 780, 148, 436, 490, 20,
        ("1", "数组全部开到 `2n + 5`", [
            "`n ≤ 100`，故 `Maxn = 200`。",
            "使用 `dpMin`、`dpMax` 避撞名。",
            "多留 `+5` 防止边界越界。",
        ], "sky"),
        ("2", "样例复制后快照", [
            "输入 `n = 4`：`4 5 9 4`。",
            "`a[1..4]`：`4, 5, 9, 4`。",
            "`a[5..8]`：`4, 5, 9, 4`。",
        ], "amber"),
    )
    add_footer(s, 18, TOTAL, LABEL, size=15)


def slide_19_p1880_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P1880 代码 (2/3)", "P1880 代码：长度与分界点双转移", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 712, P1880_CODE[16:33],
        title="p1880.cpp (2/3 · 区间双 DP)", hl_lines=[1, 3, 4, 7, 8, 9, 12, 14],
        size_px=17.5, line_h_px=26.2, head_h=36, pad_y=10, start_ln=17, title_size=16, h=504,
    )
    _add_dual_cards(
        s, 796, 148, 420, 504, 20,
        ("1", "循环上界必须分清", [
            "前缀和 `i` 算到 **`2n`**。",
            "区间长度 `len` 只到 **`n`**。",
            "右端点 `r` 上界是 **`2n`**。",
        ], "sky"),
        ("2", "同步更新最小与最大", [
            "`dpMin` 先设 `INF`，取 `min`。",
            "`dpMax` 先设 `0`，取 `max`。",
            "`cost` 只需计算一次。",
        ], "mint"),
    )
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_p1880_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P1880 代码 (3/3)", "P1880 代码：扫描 n 个窗口取答案", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 712, P1880_CODE[33:],
        title="p1880.cpp (3/3 · 汇总输出)", hl_lines=[1, 2, 4, 5, 7],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=12, start_ln=34, title_size=16, h=340,
    )
    _add_dual_cards(
        s, 796, 154, 420, 340, 18,
        ("1", "为何扫 `i = 1..n`？", [
            "`[i, i + n - 1]` 刚好是",
            "长度为 `n` 的第 `i` 种切法。",
        ], "amber"),
        ("2", "样例 4 窗口核对", [
            "`[1,4]` 44/54 · `[2,5]` 44/54",
            "`[3,6]` 43/52 · `[4,7]` 43/54",
        ], "mint"),
    )
    add_callout(
        s, 64, 532, 1152, 108,
        "最终结果：**`ansMin = 43`**、**`ansMax = 54`**（与官方样例完全一致）！\n注意 `n = 1` 边界：循环不执行，但 `dpMin[1][1] = 0`、`dpMax[1][1] = 0`，正确输出 `0` 和 `0`！",
        tone="sky", size=19.5,
    )
    add_footer(s, 20, TOTAL, LABEL, size=15)


# =====================================================================
# 21–25 区间 DP 第二形态：两端收缩型（回文串最少插入）
# =====================================================================
def slide_21_two_forms(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 区间 DP 第二形态", "两端收缩型：回文串最少插入字符", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 290, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 178, 500, 32, "形态一：枚举分界点 `k`（合并型）", size=22, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 226, 500, 190, [
        "代表题：石子合并、能量项链、加分二叉树。",
        "转移：把 `[l, r]` 劈成 `[l, k]` 和 `[k+1, r]`。",
        "复杂度：通常 **`O(n^{3})`**（三重循环）。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 152, 560, 290, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 686, 178, 500, 32, "形态二：比较两端 `l, r`（收缩型）", size=22, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 686, 226, 500, 190, [
        "代表题：回文串最少插入、区间涂色、消消乐。",
        "转移：直接看首尾 `s[l]` 与 `s[r]` 是否相等。",
        "复杂度：常可降为 **`O(n^{2})`**（无需 `k` 循环）！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=14, line_spacing=1.34)

    add_card(s, 64, 468, 1152, 174, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 492, 1088, 32, "回文串最少插入字符：转移方程（`dp[l][r]` = 把子串 `[l, r]` 补成回文的最少插入数）", size=20.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 96, 536, 1088, 86,
        "• 若 **`s[l] == s[r]`**：两头已配对，直接往里缩 → **`dp[l][r] = dp[l + 1][r - 1]`**\n• 若 **`s[l] ≠ s[r]`**：补左边或补右边配对，取较小加 1 → **`dp[l][r] = min(dp[l + 1][r], dp[l][r - 1]) + 1`**",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )
    add_footer(s, 21, TOTAL, LABEL, size=15)


def slide_22_pal_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 回文串手推", "手推 \"abca\"：两头相等直接缩进", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 492, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 174, 504, 30, "字符串 `s = \"abca\"`（0-based 下标）", size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 166, 214,
        values=[
            ["0", "1", "2", "1"],
            ["-", "0", "1", "2"],
            ["-", "-", "0", "1"],
            ["-", "-", "-", "0"],
        ],
        cell_size=70, gap=10,
        row_labels=["l=0", "l=1", "l=2", "l=3"],
        col_labels=["r=0", "r=1", "r=2", "r=3"],
        highlights={
            (0, 0): "slate", (1, 1): "slate", (2, 2): "slate", (3, 3): "slate",
            (0, 1): "sky", (1, 2): "sky", (2, 3): "sky",
            (0, 2): "amber", (1, 3): "amber",
            (0, 3): "mint",
        },
        font_size=24, label_size=16,
    )
    add_chip(s, 134, 580, 420, 42, "插 1 个 'b' 或 'c' → \"abcba\" / \"acbca\"", tone="mint", size=16.5)

    add_card(s, 654, 150, 562, 492, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 502, 32, "依然按 `len = 2 → 4` 推进！", size=23, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 684, 228, 502, 376, [
        "**`len = 2`**：`\"ab\"`, `\"bc\"`, `\"ca\"` 两头都不等，\n至少各插 1 个字符 → 全为 **`1`**。",
        "**`len = 3`**：`[0,2]=\"abc\"`、`[1,3]=\"bca\"`\n两头不等 → `min(1, 1) + 1 = `**`2`**。",
        "**`len = 4`**：`[0,3]=\"abca\"`，\n`s[0] == s[3] == 'a'`！直接继承 **`dp[1][2] = 1`**。",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=18, line_spacing=1.34)
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_pal_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 回文串代码 (1/2)", "回文串最少插入：读入与循环框架", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, PAL_INSERT_CODE[:11],
        title="palindrome_insert.cpp (1/2)", hl_lines=[4, 9, 10, 11],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, title_size=16, h=404,
    )
    _add_dual_cards(
        s, 770, 152, 446, 404, 20,
        ("1", "0-based 下标细节", [
            "`string` 从 `0` 开始编号。",
            "条件改为 **`l + len - 1 < n`**。",
        ], "sky"),
        ("2", "单字符初值自动就绪", [
            "全局 `dp` 默认全为 **`0`**。",
            "`len = 1` 本身就是回文。",
        ], "mint"),
    )
    add_callout(s, 64, 582, 1152, 64, "注意 `len = 2` 且 `s[l] == s[r]` 时会读 `dp[l + 1][l]`，它落在下三角，值正好是 **`0`**！", tone="amber", size=19.5)
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_pal_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 回文串代码 (2/2)", "回文串最少插入：两端转移与输出", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, PAL_INSERT_CODE[11:],
        title="palindrome_insert.cpp (2/2)", hl_lines=[3, 4, 6, 7, 10],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=12, title_size=16, h=404,
    )
    _add_dual_cards(
        s, 770, 152, 446, 404, 20,
        ("1", "两分支各司其职", [
            "相等：白赚一对，直接缩进。",
            "不等：选较省的一端补字符。",
        ], "violet"),
        ("2", "多组样例核对", [
            "`\"abca\"` → `1` · `\"aaa\"` → `0`",
            "`\"Ab3bd\"` → `2` · `\"abcd\"` → `3`",
        ], "mint"),
    )
    add_callout(s, 64, 582, 1152, 64, "时间复杂度 **`O(n^{2})`**（比合并型少一层 `k` 循环），空间 **`O(n^{2})`**！", tone="sky", size=20.0)
    add_footer(s, 24, TOTAL, LABEL, size=15)


def slide_25_interval_summary_table(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 区间 DP 题型库", "四大经典区间 DP 一表看懂", kicker_size=18, title_size=38)

    add_table(
        s, 64, 156, 1152, 344,
        headers=["经典题目", "区间状态 dp[l][r]", "转移特征", "断环"],
        rows=[
            ["石子合并（P1880）", "合成 1 堆的最小/最大得分", "枚举 `k`，加 `s[r] - s[l - 1]`", "是"],
            ["能量项链（P1063）", "合并释放的最大能量", "枚举 `k`，加 `a[l] × a[k+1] × a[r+1]`", "是"],
            ["加分二叉树（P1040）", "构成二叉树的最大加分", "枚举根 `k`，左右积 `+ a[k]`", "否"],
            ["回文最少插入", "补成回文最少插几个字符", "比较 `s[l]` 与 `s[r]` 向内收缩", "否"],
        ],
        col_widths=[270, 326, 446, 110],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "amber", "violet", "mint"],
    )

    add_callout(
        s, 64, 536, 1152, 108,
        "判断信号：题目出现 **“环形”**、**“相邻合并”**、**“回文/括号”** 且 **`n ≤ 500`** 时，\n第一时间套用区间 DP——先判断是“**枚举分界点 k**”还是“**两端收缩 l, r**”！",
        tone="sky", size=20.0,
    )
    add_footer(s, 25, TOTAL, LABEL, size=15)


# =====================================================================
# 26–30 树形 DP 核心思想、后序遍历、有根/无根与子树大小
# =====================================================================
def slide_26_tree_dp_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 树形 DP 直觉", "为什么树天然适合做动态规划？", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 492, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 504, 30, "树的天然分层结构（无环 + 子树独立）", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画边
    tp = {1: (344, 258), 2: (224, 384), 3: (464, 384), 4: (154, 514), 5: (294, 514), 6: (464, 514)}
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6)]:
        add_line(s, tp[u][0], tp[u][1], tp[v][0], tp[v][1], color=T.PRIMARY_LIGHT, width_px=2.8)
    # 虚线框标记子树 2 独立
    add_rect(s, 102, 336, 244, 224, fill=None, border=T.TONES["mint"]["strong"], border_w=2.0, radius=16)
    add_text(s, 108, 568, 232, 30, "左子树相互独立", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 376, 568, 176, 30, "右子树相互独立", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    _draw_tree_node(s, 344, 258, 30, "根", tone="amber", s1=20)
    _draw_tree_node(s, 224, 384, 28, "2", tone="mint", s1=20)
    _draw_tree_node(s, 464, 384, 28, "3", tone="sky", s1=20)
    _draw_tree_node(s, 154, 514, 26, "叶", tone="slate", s1=18)
    _draw_tree_node(s, 294, 514, 26, "叶", tone="slate", s1=18)
    _draw_tree_node(s, 464, 514, 26, "叶", tone="slate", s1=18)

    add_card(s, 654, 150, 562, 492, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 502, 32, "树形 DP 的三大黄金优势", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 230, 502, 290, [
        "**天然无环**：从父到子绝不会绕回来循环依赖。",
        "**子树独立**：左子树和右子树互不干扰，各自求解。",
        "**叶子是边界**：没有儿子的点直接给出初始值。",
        "**状态清晰**：`f[u][...]` 代表以 `u` 为根的子树最优解。",
    ], size=20.0, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_rect(s, 684, 526, 502, 84, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.5, radius=12)
    add_text(
        s, 704, 536, 462, 64,
        "每个节点进出一次 DFS，总时间通常 **`O(n)`**！",
        size=20.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_postorder_dfs(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 后序遍历顺序", "树形 DP 的灵魂：先算儿子，回溯汇总", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 540, 492, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 174, 488, 30, "下潜递归（蓝）→ 回溯汇总（绿）", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 树坐标
    r_p, l_p, rr_p = (334, 266), (206, 456), (462, 456)
    add_line(s, r_p[0], r_p[1], l_p[0], l_p[1], color=T.LINE, width_px=2.5)
    add_line(s, r_p[0], r_p[1], rr_p[0], rr_p[1], color=T.LINE, width_px=2.5)

    # 下潜箭头（外侧）与回溯箭头（内侧）
    add_arrow(s, 286, 294, 198, 418, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 240, 428, 326, 304, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 382, 294, 470, 418, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 428, 428, 342, 304, color=T.TONES["mint"]["strong"], width_px=2.6)

    # 顺序编号徽标
    add_badge_num(s, 212, 344, "1", tone="sky", r=17, size=16)
    add_badge_num(s, 304, 384, "2", tone="mint", r=17, size=16)
    add_badge_num(s, 456, 344, "3", tone="sky", r=17, size=16)
    add_badge_num(s, 364, 384, "4", tone="mint", r=17, size=16)

    _draw_tree_node(s, r_p[0], r_p[1], 36, "u", tone="amber", s1=24)
    _draw_tree_node(s, l_p[0], l_p[1], 34, "v1", tone="sky", s1=21)
    _draw_tree_node(s, rr_p[0], rr_p[1], 34, "v2", tone="sky", s1=21)

    add_text(s, 96, 526, 476, 88, "1 下潜 `v1` → 2 汇总 `v1` 到 `u`\n3 下潜 `v2` → 4 汇总 `v2` 到 `u`\n只有所有儿子回来后，**`u` 的答案才完整**！", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 632, 150, 584, 492, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 662, 178, 524, 32, "树形 DP 通用代码骨架", size=23, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 662, 226, 524,
        [
            "void dfs(int u)",
            "{",
            "    // 1. 初始化 u 自身状态",
            "    for (int v : e[u])",
            "    {",
            "        dfs(v);      // 2. 先算儿子",
            "        // 3. 回溯时汇总 v 到 u",
            "    }",
            "}",
        ],
        title="tree_dp_skeleton.cpp", hl_lines=[3, 6, 7],
        size_px=18.0, line_h_px=30.0, head_h=36, pad_y=12, show_ln=False, title_size=16,
    )
    add_text(
        s, 662, 562, 524, 58,
        "牢记：**`dfs(v)` 必须写在转移语句之前**！\n写在后面就会读到还没算过的 `f[v]`。",
        size=19.0, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_rooted_vs_unrooted(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 有根树 vs 无根树", "两种建树写法：单向边与传参 fa", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 420, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 174, 500, 32, "情况 1：有根树（单向边：父 → 子）", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 94, 218, 500,
        [
            "e[parent].push_back(child);",
            "void dfs(int u)",
            "{",
            "    for (int v : e[u])",
            "    {",
            "        dfs(v);",
            "        // 汇总儿子 v",
            "    }",
            "}",
        ],
        title="rooted.cpp", hl_lines=[1, 2, 6],
        size_px=17.5, line_h_px=25.5, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )
    add_text(s, 94, 518, 500, 36, "例：P1352 明确给出上司与下属。", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 150, 560, 420, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 686, 174, 500, 32, "情况 2：无根树（双向边 + 传 fa）", size=22, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 686, 218, 500,
        [
            "e[u].push_back(v);",
            "e[v].push_back(u);",
            "void dfs(int u, int fa)",
            "{",
            "    for (int v : e[u])",
            "    {",
            "        if (v == fa) continue;",
            "        dfs(v, u);",
            "    }",
            "}",
        ],
        title="unrooted.cpp", hl_lines=[3, 7, 8],
        size_px=17.5, line_h_px=24.2, head_h=34, pad_y=8, show_ln=False, title_size=15.5,
    )
    add_text(s, 686, 518, 500, 36, "漏判 `v == fa` 会父子互跳爆栈 RE！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 592, 1152, 60, "无根树通常任意选 `1` 号点当根调用 **`dfs(1, 0)`**，因为 `0` 不可能是合法节点编号！", tone="sky", size=20.0)
    add_footer(s, 28, TOTAL, LABEL, size=15)


def slide_29_subtree_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 无根树代码 (1/2)", "子树大小模板：双向建边与递归", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, SUBTREE_SZ_CODE[:16],
        title="tree_subtree_sz.cpp (1/2)", hl_lines=[6, 8, 11, 12, 13, 14],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 150, 446, 492, 20,
        ("1", "`sz[u] = 1` 别漏自己", [
            "子树包含节点 **`u` 本身**。",
            "叶子没有儿子，直接得 `1`。",
        ], "mint"),
        ("2", "防回头 + 后序累加", [
            "`if (v == fa) continue;` 必写。",
            "递归完 `v` 再 **`sz[u] += sz[v]`**。",
        ], "sky"),
    )
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_subtree_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 无根树代码 (2/2)", "子树大小模板：主函数与样例验证", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, SUBTREE_SZ_CODE[16:],
        title="tree_subtree_sz.cpp (2/2)", hl_lines=[5, 9, 10, 12],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=17, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 150, 446, 492, 20,
        ("1", "树恰好有 `n - 1` 条边", [
            "循环 `for (i = 1; i < n; i++)`。",
            "无向树每条边连两个方向。",
        ], "amber"),
        ("2", "5 点树样例核对", [
            "边：(1,2),(1,3),(2,4),(2,5)。",
            "输出：`5 3 1 1 1`。",
            "验证：根 `sz[1]` 恒等于 `n` √",
        ], "mint"),
    )
    add_footer(s, 30, TOTAL, LABEL, size=15)


# =====================================================================
# 31–39 树上最大独立集 & 洛谷 P1352《没有上司的舞会》
# =====================================================================
def slide_31_indep_set(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 最大独立集", "“选或不选”模型：状态与约束", kicker_size=18, title_size=38)

    # 左卡：两种状态可视化图
    add_card(s, 64, 150, 548, 492, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 174, 492, 30, "相邻两点不能同时选！", size=22, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 上图：选 u
    add_rect(s, 92, 218, 492, 188, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=14)
    add_text(s, 112, 228, 452, 28, "选 `u`（`f[u][1]`） → 所有儿子必须不选！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_line(s, 338, 294, 228, 358, color=T.TEXT_MUTED, width_px=2.2)
    add_line(s, 338, 294, 448, 358, color=T.TEXT_MUTED, width_px=2.2)
    add_circle(s, 338, 294, 30, fill=T.TONES["pink"]["strong"], border=None)
    add_text(s, 308, 264, 60, 60, "选 u", size=16.5, color=T.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_tree_node(s, 228, 358, 28, "不选", tone="white", s1=16)
    _draw_tree_node(s, 448, 358, 28, "不选", tone="white", s1=16)

    # 下图：不选 u
    add_rect(s, 92, 424, 492, 188, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 112, 434, 452, 28, "不选 `u`（`f[u][0]`） → 儿子可选可不选！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_line(s, 338, 500, 228, 564, color=T.TEXT_MUTED, width_px=2.2)
    add_line(s, 338, 500, 448, 564, color=T.TEXT_MUTED, width_px=2.2)
    _draw_tree_node(s, 338, 500, 30, "不选", tone="white", s1=16)
    add_circle(s, 228, 564, 28, fill=T.TONES["mint"]["strong"], border=None)
    add_text(s, 200, 536, 56, 56, "max", size=16.5, color=T.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_circle(s, 448, 564, 28, fill=T.TONES["mint"]["strong"], border=None)
    add_text(s, 420, 536, 56, 56, "max", size=16.5, color=T.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 右卡：方程
    add_card(s, 640, 150, 576, 492, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 670, 178, 516, 32, "两行核心转移方程（必背！）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 670, 232, 516, 236, [
        "初值：`f[u][0] = 0`，`f[u][1] = r[u]`。",
        "**不选 `u`**：各儿子独立取最优\n`f[u][0] += max(f[v][0], f[v][1])`",
        "**选 `u`**：各儿子被迫不选\n`f[u][1] += f[v][0]`",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.34)

    add_rect(s, 670, 492, 516, 118, fill=T.WHITE, border=T.PRIMARY, border_w=1.6, radius=12)
    add_text(
        s, 690, 506, 476, 90,
        "最终答案在根节点 `root`：\n**`ans = max(f[root][0], f[root][1])`**\n每个点进出一次，时间 **`O(n)`**。",
        size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36,
    )
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_plus_equals_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 转移深析", "为什么是累加 += 而不是赋值 =？", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 412, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 176, 500, 32, "× 错误写法：使用 `=` 直接覆盖", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    # 1父3子示意
    add_line(s, 344, 266, 194, 358, color=T.LINE, width_px=2.4)
    add_line(s, 344, 266, 344, 358, color=T.LINE, width_px=2.4)
    add_line(s, 344, 266, 494, 358, color=T.TONES["pink"]["strong"], width_px=2.8)
    _draw_tree_node(s, 344, 266, 28, "u", tone="amber", s1=20)
    _draw_tree_node(s, 194, 358, 28, "丢!", tone="slate", s1=17)
    _draw_tree_node(s, 344, 358, 28, "丢!", tone="slate", s1=17)
    _draw_tree_node(s, 494, 358, 28, "保留", tone="pink", s1=16)

    add_text(
        s, 94, 418, 500, 114,
        "`f[u][1] = r[u] + f[v][0];`\n前两个儿子的快乐值全被最后一个儿子**覆盖掉**！\n同时选多个不相邻的儿子，本该**相加**！",
        size=19.0, color=T.TONES["pink"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.40,
    )

    add_card(s, 656, 150, 560, 412, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 176, 500, 32, "√ 正确写法：先赋初值，再 `+=`", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_line(s, 936, 266, 786, 358, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_line(s, 936, 266, 936, 358, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_line(s, 936, 266, 1086, 358, color=T.TONES["mint"]["strong"], width_px=2.8)
    _draw_tree_node(s, 936, 266, 28, "u", tone="amber", s1=20)
    _draw_tree_node(s, 786, 358, 28, "+v1", tone="mint", s1=17)
    _draw_tree_node(s, 936, 358, 28, "+v2", tone="mint", s1=17)
    _draw_tree_node(s, 1086, 358, 28, "+v3", tone="mint", s1=17)

    add_text(
        s, 686, 418, 500, 114,
        "进门先写 `f[u][0] = 0; f[u][1] = r[u];`\n循环里每个儿子独立贡献：\n**`f[u][1] += f[v][0];`**（全员累加）",
        size=19.0, color=T.TONES["mint"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.40,
    )

    add_callout(s, 64, 586, 1152, 62, "原则：**子树之间彼此独立，父节点的总收益 = 自身收益 + 所有儿子的独立收益之和！**", tone="sky", size=20.0)
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_33_p1352_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 舞会题目 P1352", "洛谷 P1352：没有上司的舞会", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 322, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 500, 32, "题目建模（`n ≤ 6000`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 94, 228, 500, 220, [
        "职员 = 树节点，快乐值 `r[i]` 在 `[-128, 127]` 内。",
        "上司与下属 = 树上的有向边（父 → 子）。",
        "直接上司来舞会，下属就不来（相邻互斥）。",
        "目标：求参加舞会的 **快乐值总和最大**。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 322, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 686, 178, 500, 32, "两个极易 WA 的读入细节", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 686, 228, 500, 220, [
        "**边方向别反**：输入 `l k` 表示 `k` 是 `l` 的上司！\n一定要写 **`e[k].push_back(l)`**。",
        "**校长不是 1 号**：标记 `hasBoss[l] = 1`。\n唯一 **`hasBoss[i] == 0`** 的点才是根 `root`！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=18, line_spacing=1.38)

    add_callout(
        s, 64, 506, 1152, 124,
        "这正是 **树上最大独立集** 的教科书模板！\n输入共 `n - 1` 条关系，直接建有向树，找唯一入度为 `0` 的根，跑一遍后序 `dfs(root)` 即可！",
        tone="mint", size=20.0,
    )
    add_footer(s, 33, TOTAL, LABEL, size=15)


def slide_34_negative_weights(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 负数边界", "全员快乐值都是负数，怎么办？", kicker_size=18, title_size=38)

    scenarios = [
        ("1", "单点负数：r[1] = -3", "f[1][0] = 0\nf[1][1] = -3", "max(0, -3) = 0", "不请他来，得 0 分！", "sky"),
        ("2", "父负子正：-5 → 8", "子 8：(0, 8)\n父 -5：(8, -5)", "max(8, -5) = 8", "跳过负父，只请儿子！", "mint"),
        ("3", "全负树：-5, -2, -1", "子：(0,-2), (0,-1)\n根：(0, -5)", "max(0, -5) = 0", "全员不请，安全得 0！", "amber"),
    ]
    for idx, (num, title, calc, ans, note, tone) in enumerate(scenarios):
        cx = 64 + idx * 394
        add_card(s, cx, 156, 364, 344, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 20, 180, 324, num, title, tone=tone, r=18, num_size=16, title_size=21)
        add_rect(s, cx + 24, 240, 316, 108, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.2, radius=12)
        add_text(
            s, cx + 34, 248, 296, 92, calc,
            size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            line_spacing=1.40, latin_family=T.F_CODE,
        )
        add_chip(s, cx + 38, 372, 288, 44, ans, tone=tone, size=19)
        add_text(s, cx + 24, 434, 316, 46, note, size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 534, 1152, 108,
        "结论：**完全不需要特判负数！**\n因为 **`f[u][0] = 0`** 永远保留了“不选 `u`”的合法退路；只要最后输出 **`max(f[root][0], f[root][1])`** 就一定正确！",
        tone="mint", size=20.0,
    )
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_35_p1352_trace_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · P1352 手推 (1/2)", "官方样例树：从叶子算出中间层", kicker_size=18, title_size=38)

    add_card(s, 64, 148, 700, 496, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 168, 644, 28, "7 人全员 `r[i] = 1` · 节点标注：编号 / `(f[u][0], f[u][1])`", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    pos = {5: (414, 256), 3: (244, 392), 4: (584, 392), 1: (160, 538), 2: (328, 538), 6: (500, 538), 7: (668, 538)}
    _draw_sample_tree_edges(s, pos)
    _draw_tree_node(s, 414, 256, 44, "5", "(?, ?)", tone="slate", s1=20, s2=16)
    _draw_tree_node(s, 244, 392, 44, "3", "(2, 1)", tone="amber", s1=20, s2=16)
    _draw_tree_node(s, 584, 392, 44, "4", "(2, 1)", tone="amber", s1=20, s2=16)
    for u in (1, 2, 6, 7):
        _draw_tree_node(s, pos[u][0], pos[u][1], 44, str(u), "(0, 1)", tone="sky", s1=20, s2=16)

    add_card(s, 792, 148, 424, 496, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 818, 176, 372, 32, "第 1–2 层计算过程", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 818, 228, 372, 340, [
        "**叶子 1, 2, 6, 7（蓝）**：\n没有下属，直接初始化\n`f[v][0] = 0`，`f[v][1] = 1`。",
        "**中间层 3（管 1, 2）**：\n`f[3][0] = max(0,1) + max(0,1)`\n`= 2`，`f[3][1] = 1 + 0 + 0 = 1`。",
        "**中间层 4（管 6, 7）**：\n结构对称，同得 `(2, 1)`。",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.34)
    add_chip(s, 818, 578, 372, 42, "下一步：回到校长 5 汇总！", tone="amber", size=17)
    add_footer(s, 35, TOTAL, LABEL, size=15)


def slide_36_p1352_trace_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · P1352 手推 (2/2)", "官方样例树：根节点汇总得出答案", kicker_size=18, title_size=38)

    add_card(s, 64, 148, 700, 496, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 168, 644, 28, "绿色为最优方案：选 `{5, 1, 2, 6, 7}` 共 5 人参加", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    pos = {5: (414, 256), 3: (244, 392), 4: (584, 392), 1: (160, 538), 2: (328, 538), 6: (500, 538), 7: (668, 538)}
    _draw_sample_tree_edges(s, pos)
    _draw_tree_node(s, 414, 256, 44, "5", "(4, 5)", tone="mint", s1=20, s2=16)
    _draw_tree_node(s, 244, 392, 44, "3", "(2, 1)", tone="slate", s1=20, s2=16)
    _draw_tree_node(s, 584, 392, 44, "4", "(2, 1)", tone="slate", s1=20, s2=16)
    for u in (1, 2, 6, 7):
        _draw_tree_node(s, pos[u][0], pos[u][1], 44, str(u), "(0, 1)", tone="mint", s1=20, s2=16)

    add_card(s, 792, 148, 424, 496, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 818, 176, 372, 32, "校长 5（唯一无上司）", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 818, 228, 372, 270, [
        "**不请校长 5**：\n`f[5][0] = max(2,1) + max(2,1)`\n`= 2 + 2 = 4`（请 3, 4 的下属）",
        "**请校长 5**：\n`f[5][1] = 1 + 2 + 2 = 5`\n（3, 4 不来，全请 1, 2, 6, 7！）",
    ], size=19.0, bullet_color=T.TONES["mint"]["strong"], space_after=16, line_spacing=1.34)

    add_rect(s, 818, 518, 372, 98, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.8, radius=12)
    add_text(
        s, 830, 530, 348, 74,
        "输出 **`max(4, 5) = 5`**\n与官方样例完全吻合 √",
        size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
    )
    add_footer(s, 36, TOTAL, LABEL, size=15)


def slide_37_p1352_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · P1352 代码 (1/3)", "P1352 代码：数组定义与 dfs(u)", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 690, P1352_CODE[:17],
        title="p1352.cpp (1/3 · dfs)", hl_lines=[5, 9, 10, 13, 14, 15],
        size_px=17.5, line_h_px=26.2, head_h=36, pad_y=10, title_size=16, h=502,
    )
    _add_dual_cards(
        s, 780, 148, 436, 502, 20,
        ("1", "`f[u][0]` 与 `f[u][1]`", [
            "`0`：不选 `u` 的子树最优值。",
            "`1`：选 `u` 的子树最优值。",
            "进门先重置初值 `0` 和 `r[u]`。",
        ], "sky"),
        ("2", "后序遍历 + `+=` 累加", [
            "必须先调用 **`dfs(v)`**。",
            "每个儿子的贡献用 **`+=`**。",
            "选 `u` 只能加 `f[v][0]`。",
        ], "mint"),
    )
    add_footer(s, 37, TOTAL, LABEL, size=15)


def slide_38_p1352_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · P1352 代码 (2/3)", "P1352 代码：读入点权与有向建边", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 690, P1352_CODE[17:32],
        title="p1352.cpp (2/3 · 建树)", hl_lines=[9, 13, 14],
        size_px=17.8, line_h_px=27.8, head_h=36, pad_y=12, start_ln=18, title_size=16, h=480,
    )
    _add_dual_cards(
        s, 780, 150, 436, 480, 20,
        ("1", "建边方向是上司 → 下属", [
            "题目给 `l k`：`k` 是上司。",
            "写 **`e[k].push_back(l)`**。",
            "建反会直接 WA 全挂！",
        ], "amber"),
        ("2", "同步标记 `hasBoss[l]`", [
            "`l` 有上司，肯定不是校长。",
            "整棵树只有 `n - 1` 条边。",
        ], "sky"),
    )
    add_footer(s, 38, TOTAL, LABEL, size=15)


def slide_39_p1352_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · P1352 代码 (3/3)", "P1352 代码：找唯一根与输出答案", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 710, P1352_CODE[32:],
        title="p1352.cpp (3/3 · 找根输出)", hl_lines=[2, 3, 4, 5, 6],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=12, start_ln=33, title_size=16, h=320,
    )
    _add_dual_cards(
        s, 796, 154, 420, 320, 18,
        ("1", "扫描找唯一校长", [
            "`!hasBoss[i]` 即入度为 0。",
            "绝不能硬写 **`dfs(1)`**！",
        ], "amber"),
        ("2", "复杂度与边界", [
            "时间 / 空间均 **`O(n)`**。",
            "全负权也正确输出 `0`。",
        ], "mint"),
    )
    add_callout(
        s, 64, 518, 1152, 118,
        "自检第 38 行：一定要写 **`max(f[root][0], f[root][1])`**！\n如果只输出 `f[root][1]`，当校长不该来（例如校长快乐值为负数或不如全请下属）时就会 WA！",
        tone="pink", size=20.0,
    )
    add_footer(s, 39, TOTAL, LABEL, size=15)


# =====================================================================
# 40–41 树形 DP 拓展：最小点覆盖 + 树上背包与换根预告
# =====================================================================
def slide_40_indep_vs_cover(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 拓展视野", "两大模型对比：独立集 vs 点覆盖", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 392, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 178, 500, 32, "最大独立集（P1352 舞会）", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_chip(s, 94, 222, 260, 38, "相邻两点：不能同时选", tone="white", size=17.5)
    add_bullets(s, 94, 282, 500, 210, [
        "目标：总权值 **最大**。",
        "`f[u][1] += f[v][0]`\n（选 `u`，儿子必不选）",
        "`f[u][0] += max(f[v][0], f[v][1])`\n（不选 `u`，儿子随意）",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_card(s, 656, 152, 560, 392, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 686, 178, 500, 32, "最小点覆盖（P2016 战略游戏）", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_chip(s, 686, 222, 276, 38, "相邻两点：不能同时不选", tone="white", size=17.5)
    add_bullets(s, 686, 282, 500, 210, [
        "目标：总点数 **最小**。",
        "`f[u][0] += f[v][1]`\n（不选 `u`，儿子必选）",
        "`f[u][1] += min(f[v][0], f[v][1])`\n（选 `u`，儿子随意）",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(
        s, 64, 570, 1152, 74,
        "对称之美：把 `0/1` 和 `max/min` 对调，就从“最大独立集”变成了“最小点覆盖”！",
        tone="sky", size=20.0,
    )
    add_footer(s, 40, TOTAL, LABEL, size=15)


def slide_41_tree_advanced_preview(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 进阶预告", "树形 DP 进阶：树上背包与换根思想", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 400, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 90, 178, 508, "1", "树上背包（例：P2015 二叉苹果树）", tone="amber", r=19, num_size=17, title_size=22)
    add_bullets(s, 90, 236, 508, 168, [
        "多一维 `j`：`f[u][j]` 子树 `u` 内选 `j` 个物品。",
        "本质：把每个儿子子树当成一组物品做分组背包。",
        "注意：内层容量 **`j` 倒序枚举**（防重复选）。",
    ], size=19.0, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.32)
    add_rect(s, 90, 424, 508, 100, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.2, radius=12)
    add_text(s, 106, 438, 476, 72, "第 25 讲（背包）+ 第 26 讲（树形）\n完美融合的进阶必做题！", size=19.0, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_card(s, 656, 152, 560, 400, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 682, 178, 508, "2", "换根 DP（例：P3478 最大深度和）", tone="sky", r=19, num_size=17, title_size=22)
    add_bullets(s, 682, 236, 508, 146, [
        "痛点：枚举每个点当根跑 DFS 要 `O(n^{2})`。",
        "解法：两次 DFS 做到 **`O(n)`**！",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.32)
    # 两次 DFS 箭头流程
    add_arrow(s, 888, 444, 982, 444, color=T.PRIMARY, width_px=2.8)
    add_flow_node(s, 686, 398, 200, 92, "第 1 次 DFS", "自底向上算子树", tone="sky", title_size=19, sub_size=16)
    add_flow_node(s, 984, 398, 200, 92, "第 2 次 DFS", "自顶向下换新根", tone="mint", title_size=19, sub_size=16)

    add_callout(s, 64, 578, 1152, 66, "先吃透“选或不选”和“子树大小”，再上树上背包和换根 DP，水到渠成！", tone="mint", size=20.0)
    add_footer(s, 41, TOTAL, LABEL, size=15)


# =====================================================================
# 42–43 四段式避坑卡（6 张完整覆盖）
# =====================================================================
def slide_42_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (1/2)", "常见避坑卡：区间 DP 三大高频错误", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "区间 DP 按左端点 `l` 正序枚举",
        "习惯性写双层\n`for l` / `for r`",
        "算 `dp[1][4]` 时\n`dp[2][4]` 还没算",
        "外层 `len = 2..n`\n内层 `r = l + len - 1`",
        "先长度再左端\n右端别忘减 1",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "`dpMin` 未初始化为 `INF`",
        "求最小值却直接\n用全局默认初值 `0`",
        "`min(0, 正数)` 恒得 `0`\n答案全变成 `0`",
        "转移前先写：\n`dpMin[l][r] = INF;`",
        "求小先设无穷\n求大初值设 0",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "断环成链数组没开 `2n` 或撞名",
        "只开 `n + 5` 空间\n或起名 `fmin/fmax`",
        "`a[i+n]` 越界 RE\n或与 `<cmath>` CE",
        "`#define Maxn 200`\n改名 `dpMin/dpMax`",
        "断环空间翻倍\n避开库函数名",
        tone="violet",
    )
    add_footer(s, 42, TOTAL, LABEL, size=15)


def slide_43_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (2/2)", "常见避坑卡：树形 DP 三大高频错误", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "无根树 DFS 忘记传参 `fa`",
        "双向存边却只写\n`dfs(int u)`",
        "父子之间无限递归\n直接爆栈 RE",
        "`if (v == fa)`\n`    continue;`",
        "无根树进门\n先拦父亲节点",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "儿子状态覆盖 `=` 而非累加 `+=`",
        "循环里直接写成\n`f[u][1] = r[u]+f[v][0]`",
        "前几个儿子被覆盖\n只剩最后 1 个儿子",
        "进门 `f[u][1] = r[u]`\n循环 `f[u][1] += f[v][0]`",
        "初值放循环外\n汇总一律 `+=`",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "漏找根或忘写 `max(0, 1)` 边界",
        "硬写 `dfs(1)` 或\n只输出 `f[root][1]`",
        "根不是 1 或全负权\n答案直接 WA",
        "找 `!hasBoss[i]` 为根\n`max(f[root][0], f[root][1])`",
        "入度零找校长\n负权不漏状态 0",
        tone="sky",
    )
    add_footer(s, 43, TOTAL, LABEL, size=15)


# =====================================================================
# 44–46 横向串联、刷题路线与总结
# =====================================================================
def slide_44_dp_compare_all(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 横向串联", "四大 DP 模型一张总表速查", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 344,
        headers=["DP 类型", "状态维度", "拓扑依赖方向", "典型复杂度", "代表题"],
        rows=[
            ["线性 DP", "`dp[i]` / `dp[i][j]`", "下标从小到大", "`O(n)` ~ `O(n^{2})`", "LIS、LCS"],
            ["背包 DP", "`dp[j]` 容量", "01 倒序 / 完全正序", "`O(nV)`", "P1048、P1616"],
            ["区间 DP", "`dp[l][r]` 区间", "长度 `len` 从小到大", "`O(n^{3})`", "P1880 石子合并"],
            ["树形 DP", "`f[u][0/1]` 子树", "后序 DFS 自底向上", "`O(n)`", "P1352 舞会"],
        ],
        col_widths=[180, 230, 270, 222, 250],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "amber", "mint"],
    )

    add_callout(
        s, 64, 540, 1152, 92,
        "解题第一步永远不是写代码，而是三连问：**① 状态代表什么？ ② 它依赖谁？ ③ 按什么顺序算？**",
        tone="mint", size=20.5,
    )
    add_footer(s, 44, TOTAL, LABEL, size=15)


def slide_45_practice_list(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 刷题路线", "按难度分级刷题：从模板到融合", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 362,
        headers=["难度", "题号", "题目名称", "核心练习点"],
        rows=[
            ["入门", "P1775", "石子合并（弱化版）", "链式区间 DP + 前缀和模板"],
            ["入门", "P1352", "没有上司的舞会", "树上最大独立集 + 负权边界"],
            ["进阶", "P1880", "石子合并（环形）", "断环成链 + 最小/最大双维护"],
            ["进阶", "P1063", "能量项链", "断环成链 + 乘积合并转移"],
            ["进阶", "P2016", "战略游戏", "树上最小点覆盖（与 P1352 对比）"],
        ],
        col_widths=[130, 146, 330, 546],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "mint", "sky", "sky", "violet"],
    )

    add_callout(
        s, 64, 550, 1152, 84,
        "挑战题推荐：**洛谷 P2015《二叉苹果树》** —— 树形 DP + 分组背包融合（25 讲 + 26 讲联动！）",
        tone="amber", size=20.0,
    )
    add_footer(s, 45, TOTAL, LABEL, size=15)


def slide_46_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 本讲总结", "一页回顾区间 DP 与树形 DP 模板", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 386, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 182, 500, 32, "区间 DP 核心四要点", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 232, 500, 276, [
        "**状态**：`dp[l][r]` 表示区间 `[l, r]` 最优解。",
        "**顺序**：外层 **`len = 2 → n`**，再 `l`，算出 `r`。",
        "**优化**：前缀和 `O(1)` 算代价；`dpMin` 初设 `INF`。",
        "**断环**：复制 `2n`，扫 `i = 1..n` 窗口取最优。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 154, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 182, 500, 32, "树形 DP 核心四要点", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 232, 500, 276, [
        "**状态**：`f[u][0]` 不选 `u`，`f[u][1]` 选 `u`。",
        "**顺序**：**后序 DFS**，先算儿子再回溯汇总。",
        "**转移**：`0` 加 `max(0, 1)`，`1` 加 `0`，一律 `+=`。",
        "**防坑**：无根传 `fa`、入度 0 找根、输出取 `max`。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(
        s, 64, 566, 1152, 80,
        "下一讲预告（第 27 讲）：**状压 DP 与数位 DP** —— 用二进制整数压状态，轻松搞定棋盘与数字计数！",
        tone="amber", size=20.0,
    )
    add_footer(s, 46, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_why_nonlinear,
        slide_04_interval_concept,
        slide_05_diag_order,
        slide_06_wrong_order,
        slide_07_interval_template,
        slide_08_linear_stone_model,
        slide_09_prefix_sum_opt,
        slide_10_linear_trace_1,
        slide_11_linear_trace_2,
        slide_12_stone_linear_code_1,
        slide_13_stone_linear_code_2,
        slide_14_ring_puzzle,
        slide_15_circle_to_line,
        slide_16_p1880_intro,
        slide_17_p1880_naming_warning,
        slide_18_p1880_code_1,
        slide_19_p1880_code_2,
        slide_20_p1880_code_3,
        slide_21_two_forms,
        slide_22_pal_trace,
        slide_23_pal_code_1,
        slide_24_pal_code_2,
        slide_25_interval_summary_table,
        slide_26_tree_dp_why,
        slide_27_postorder_dfs,
        slide_28_rooted_vs_unrooted,
        slide_29_subtree_code_1,
        slide_30_subtree_code_2,
        slide_31_indep_set,
        slide_32_plus_equals_why,
        slide_33_p1352_intro,
        slide_34_negative_weights,
        slide_35_p1352_trace_1,
        slide_36_p1352_trace_2,
        slide_37_p1352_code_1,
        slide_38_p1352_code_2,
        slide_39_p1352_code_3,
        slide_40_indep_vs_cover,
        slide_41_tree_advanced_preview,
        slide_42_pitfalls_1,
        slide_43_pitfalls_2,
        slide_44_dp_compare_all,
        slide_45_practice_list,
        slide_46_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
