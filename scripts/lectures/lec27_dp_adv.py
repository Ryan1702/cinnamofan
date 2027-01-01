"""生成第 27 讲 PPTX：动态规划综合与优化（CinnamoFan 天空浅蓝白主题，47 页课堂投影大字版）."""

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

TOTAL = 47
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 27 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "27-动态规划综合与优化.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（全部经 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
HAMILTON_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 20",
    "using namespace std;",
    "const int INF = 0x3f3f3f3f;",
    "int w[Maxn][Maxn];",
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
    "            {",
    "                if ((prev & (1 << v))",
    "                    && dp[prev][v] < INF)",
    "                    dp[mask][u] = min(",
    "                        dp[mask][u],",
    "                        dp[prev][v] + w[v][u]);",
    "            }",
    "        }",
    "    }",
    "    cout << dp[full][n - 1] << '\\n';",
    "    return 0;",
    "}",
]

LIS_PATH_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "int a[Maxn], dp[Maxn], pre[Maxn];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int best = 1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        dp[i] = 1;",
    "        pre[i] = -1;",
    "        for (int j = 1; j < i; j++)",
    "            if (a[j] < a[i] && dp[j] + 1 > dp[i])",
    "            {",
    "                dp[i] = dp[j] + 1;",
    "                pre[i] = j;",
    "            }",
    "        if (dp[i] > dp[best])",
    "            best = i;",
    "    }",
    "    vector<int> seq;",
    "    for (int cur = best; cur != -1; cur = pre[cur])",
    "        seq.push_back(a[cur]);",
    "    reverse(seq.begin(), seq.end());",
    "    cout << dp[best] << '\\n';",
    "    for (int i = 0; i < (int)seq.size(); i++)",
    "        cout << (i ? \" \" : \"\") << seq[i];",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

KNAP_PATH_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "#define Maxm 1005",
    "using namespace std;",
    "int w[Maxn], v[Maxn], dp[Maxn][Maxm];",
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
    "                dp[i][j] = max(dp[i][j],",
    "                    dp[i - 1][j - w[i]] + v[i]);",
    "        }",
    "    }",
    "    cout << dp[n][m] << '\\n';",
    "    vector<int> chosen;",
    "    int cur = m;",
    "    for (int i = n; i >= 1; i--)",
    "    {",
    "        if (cur >= w[i] &&",
    "            dp[i][cur] == dp[i - 1][cur - w[i]] + v[i])",
    "        {",
    "            chosen.push_back(i);",
    "            cur -= w[i];",
    "        }",
    "    }",
    "    reverse(chosen.begin(), chosen.end());",
    "    for (int i = 0; i < (int)chosen.size(); i++)",
    "        cout << (i ? \" \" : \"\") << chosen[i];",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

KNAP_LEX_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "#define Maxm 1005",
    "using namespace std;",
    "int w[Maxn], v[Maxn], dp[Maxn][Maxm];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> w[i] >> v[i];",
    "    for (int i = n; i >= 1; i--)",
    "    {",
    "        for (int j = 0; j <= m; j++)",
    "        {",
    "            dp[i][j] = dp[i + 1][j];",
    "            if (j >= w[i])",
    "                dp[i][j] = max(dp[i][j],",
    "                    dp[i + 1][j - w[i]] + v[i]);",
    "        }",
    "    }",
    "    cout << dp[1][m] << '\\n';",
    "    int cur = m;",
    "    bool first = true;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (cur >= w[i] &&",
    "            dp[i][cur] == dp[i + 1][cur - w[i]] + v[i])",
    "        {",
    "            if (!first)",
    "                cout << ' ';",
    "            cout << i;",
    "            first = false;",
    "            cur -= w[i];",
    "        }",
    "    }",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

ROLL_2ROW_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxm 5005",
    "using namespace std;",
    "int w[Maxm], v[Maxm], dp[2][Maxm];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> w[i] >> v[i];",
    "    int cur = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cur ^= 1;",
    "        int prev = cur ^ 1;",
    "        memset(dp[cur], 0, sizeof(dp[cur]));",
    "        for (int j = 0; j <= m; j++)",
    "        {",
    "            dp[cur][j] = dp[prev][j];",
    "            if (j >= w[i])",
    "                dp[cur][j] = max(dp[cur][j],",
    "                    dp[prev][j - w[i]] + v[i]);",
    "        }",
    "    }",
    "    cout << dp[cur][m] << '\\n';",
    "    return 0;",
    "}",
]

ROLL_1D_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxm 5005",
    "using namespace std;",
    "int w[Maxm], v[Maxm], dp[Maxm];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> w[i] >> v[i];",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = m; j >= w[i]; j--)",
    "            dp[j] = max(dp[j],",
    "                dp[j - w[i]] + v[i]);",
    "    cout << dp[m] << '\\n';",
    "    return 0;",
    "}",
]


def _draw_node(slide, cx, cy, r, label, tone="sky", size=22):
    tn = T.TONES[tone]
    shp = add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.4)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, str(label),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )
    return shp


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：消除右侧空白，大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            slide, x + 20, cy + 16, w - 36, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_bullets(
            slide, x + 24, cy + 68, w - 44, h1 - 80, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"],
            space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, reason, counter, right, motto, tone="pink"):
    """结构化四段式避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=15, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(
        slide, x + 22, y + 14, w - 44, num, title,
        tone=tone, r=18, num_size=17, title_size=23,
    )
    band_y = y + 66
    band_h = h - 84
    specs = [
        ("错因", reason, "slate", 234),
        ("反例", counter, "pink", 304),
        ("正确写法", right, "mint", 316),
        ("口诀", motto, "amber", 218),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=12)
        add_rect(slide, cx, band_y, bw, 32, fill=tn["border"], border=None, radius=10)
        add_rect(slide, cx, band_y + 18, bw, 14, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 32, label,
            size=17.5, color=tn["text"], bold=True,
            valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 12, band_y + 38, bw - 24, band_h - 46, body,
            size=18.0, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE,
            align=PP_ALIGN.CENTER, line_spacing=1.28, code_color=tn["text"],
        )
        cx += bw + gap


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 27 讲", tone="sky", size=17)

    add_text(s, 72, 206, 630, 146, "动态规划\n综合与优化", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 370, 630, 36, "Bitmask DP · Path · Rolling Array", size=21, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 422, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 446, 630, 74,
        "把集合压成二进制整数、把空间压成两行，\n再掌握 **方案还原与五大 DP 总复盘**！",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 540, 150, 42, "状压 DP", tone="sky", size=17)
    add_chip(s, 236, 540, 150, 42, "方案还原", tone="mint", size=17)
    add_chip(s, 400, 540, 150, 42, "滚动数组", tone="violet", size=17)
    add_chip(s, 564, 540, 150, 42, "五大复盘", tone="amber", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    add_card(s, 744, 128, 472, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 772, 156, 416, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 772, 198, 416, 28, "集合 `{0, 1, 3}` -> `mask = 1011_{2}`", size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 272, ["1", "0", "1", "1"],
        cell_w=76, cell_h=60, gap=14,
        indices=["位3 √", "位2 ×", "位1 √", "位0 √"],
        tones=["mint", "slate", "sky", "sky"], size=25,
        center_in=(744, 472), index_size=16,
    )
    add_text(s, 772, 354, 416, 32, "一个整数存下 **`n` 个元素的访问状态**", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 780, 404, 400, 108, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(
        s, 794, 414, 372, 88,
        "状态：`dp[mask][u]`（终点 `u`）\n还原：`pre[]` 与倒推 · 压缩：`i & 1`",
        size=18.5, color=T.TONES["violet"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_chip(s, 780, 534, 400, 44, "哈密顿路径 · LIS · 01 背包字典序", tone="amber", size=17)


# =====================================================================
# Slide 02: 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大板块？")

    cards = [
        ("01", "状压 DP 入门", "用整数 `mask` 压缩 `n <= 20` 的集合，\n攻克最短哈密顿路径（TSP 变体）！", "sky", 64, 152),
        ("02", "DP 方案路径还原", "前驱 `pre[]`、二维表倒推 01 背包，\n进阶掌握字典序最小输出写法。", "mint", 656, 152),
        ("03", "滚动数组空间压缩", "掌握 `dp[2][M]` 与一维原地覆盖，\n学会赛场内存估算与清层铁律。", "violet", 64, 358),
        ("04", "全景优化与总复盘", "建立进阶优化直觉地图，一表对比\n线性 / 背包 / 区间 / 树形 / 状压。", "amber", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 566, 1152, 78,
        "本讲是 **模块六（动态规划专题）收官之战**，打通 DP 思想后直奔基础数论！",
        tone="sky", size=21,
    )
    _ftr(s, 2)


# =====================================================================
# Slide 03: 状压 DP 入门
# =====================================================================
def slide_03_bitmask_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 状压 DP 入门", "把“集合”压成一个二进制整数 `mask`")

    add_card(s, 64, 148, 1152, 224, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 168, 1088, 34, "例：4 座城市 `{0, 1, 2, 3}`，已访问 **0 号、2 号、3 号**城市", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 236, ["1", "1", "0", "1"],
        cell_w=120, cell_h=64, gap=24,
        indices=["城市3 (2^{3})", "城市2 (2^{2})", "城市1 (2^{1})", "城市0 (2^{0})"],
        tones=["mint", "mint", "slate", "mint"], size=26,
        center_in=(64, 1152), index_size=17,
    )
    add_text(
        s, 96, 316, 1088, 38,
        "二进制 `1101_{2}` = `8 + 4 + 0 + 1 = 13`  ->  只需数组下标 **`dp[13]`**！",
        size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 398, 560, 246, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 418, 512, "×", "不用状压的痛点", tone="pink", r=18, num_size=18, title_size=23)
    add_bullets(s, 92, 474, 504, 152, [
        "不能开 `dp[set<int>]`，太慢且费内存",
        "`bool vis[20]` 无法直接做数组下标",
        "枚举全排列要 **`n!`**，`n = 20` 爆炸",
    ], size=20.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.32)

    add_card(s, 656, 398, 560, 246, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 418, 512, "√", "状态压缩的优势", tone="mint", r=18, num_size=18, title_size=23)
    add_bullets(s, 684, 474, 504, 152, [
        "适用信号：题面集合规模 **`n <= 20`**",
        "整数 `0 .. (1 << n) - 1` 共 **`2^{n}`** 个状态",
        "位运算 **`O(1)`** 完成查、加、删元素",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.32)
    _ftr(s, 3)


# =====================================================================
# Slide 04: 位运算速查表
# =====================================================================
def slide_04_bit_ops(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 位运算速查", "状压 DP 最常用的位操作图解速查表")

    add_table(
        s, 64, 150, 748, 394,
        headers=["操作目的", "C++ 位运算", "例：`1101_{2}`"],
        rows=[
            ["判第 `i` 位是否在", "`(mask >> i) & 1`", "`i=2` -> `1`"],
            ["把 `i` 加入集合", "`mask | (1 << i)`", "`i=1` -> `1111_{2}`"],
            ["去除已在的 `i`", "`mask ^ (1 << i)`", "`i=2` -> `1001_{2}`"],
            ["表示全集 `{0..n-1}`", "`(1 << n) - 1`", "`n=4` -> `15`"],
        ],
        col_widths=[250, 286, 212],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", None],
    )

    add_card(s, 836, 150, 380, 394, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 858, 174, 336, "+", "两个高频辅助操作", tone="violet", r=18, num_size=18, title_size=22.5)
    add_bullets(s, 862, 228, 330, 224, [
        "强制清零第 `i` 位：\n`mask & ~(1 << i)`",
        "统计集合元素个数：\n`__builtin_popcount(mask)`",
        "等价判位写法：\n`(mask & (1 << i)) != 0`",
    ], size=19.0, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.28)
    add_chip(s, 862, 474, 328, 46, "`1101_{2}` 的 popcount = `3`", tone="violet", size=17.5)

    add_callout(
        s, 64, 570, 1152, 76,
        "**铁律**：位运算符 `&` `|` `^` 优先级比 `==`、`!=` 低！判位务必写成 **`((mask >> i) & 1) == 1`**！",
        tone="pink", size=20.5,
    )
    _ftr(s, 4)


# =====================================================================
# Slide 05: 枚举子集与规模
# =====================================================================
def slide_05_subsets_and_scale(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 枚举子集与规模", "枚举集合的所有子集 & 赛场规模判断表")

    add_card(s, 64, 150, 620, 488, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 172, 572, "1", "枚举 `mask` 的全部非空子集", tone="sky", r=19, num_size=17, title_size=23)
    add_code_box(
        s, 88, 228, 572,
        [
            "// 从大到小枚举 mask 的非空子集",
            "for (int sub = mask; sub > 0;",
            "     sub = (sub - 1) & mask)",
            "{",
            "    // 在这里处理子集 sub",
            "}",
        ],
        title="enum_sub.cpp", hl_lines=[2, 3],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, title_size=15.5,
    )
    add_text(s, 92, 470, 564, 30, "例：`mask = 1011_{2}` 的 7 个非空子集（降序）：", size=18.5, color=T.TEXT_SUB, bold=True)
    subs = ["1011", "1010", "1001", "1000", "0011", "0010", "0001"]
    for idx, sb in enumerate(subs):
        rx = 92 + (idx % 4) * 142
        ry = 514 + (idx // 4) * 52
        add_chip(s, rx, ry, 130, 40, f"`{sb}_{{2}}`", tone="sky" if idx < 4 else "mint", size=17.5)

    add_card(s, 712, 150, 504, 488, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 736, 172, 456, "2", "数据范围 `n` -> 状压信号", tone="amber", r=19, num_size=17, title_size=23)
    add_table(
        s, 736, 232, 456, 290,
        headers=["`n` 范围", "状态数 `2^{n}`", "常见复杂度"],
        rows=[
            ["`n <= 12`", "`4096`", "`O(3^{n})` 子集 DP"],
            ["`n <= 16`", "`65536`", "`O(n^{2} · 2^{n})`"],
            ["`n <= 20`", "`1.05 × 10^{6}`", "`O(n^{2} · 2^{n})`"],
            ["`n >= 25`", "`>= 3.3 × 10^{7}`", "不能直接状压"],
        ],
        col_widths=[122, 156, 178],
        header_size=18.5, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", "amber", "pink"],
    )
    add_callout(
        s, 736, 542, 456, 74,
        "小结论：所有 `mask` 的子集总数\n合起来恰好只有 **`3^{n}`** 个！",
        tone="mint", size=18.5,
    )
    _ftr(s, 5)


# =====================================================================
# Slide 06 (新增): 状压 DP 枚举非空子集跳步过程图
# =====================================================================
def slide_06_subset_enum_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 枚举子集跳步图", "`mask = 1011_{2}` 如何跳出全部 7 个子集？")

    # 顶部递减链总览卡
    add_card(s, 64, 144, 1152, 130, tone="white", radius=15, accent_top=T.PRIMARY)
    add_text(
        s, 88, 150, 1104, 24,
        "递减枚举链（`mask = 1011_{2}`，共 `2^{3} - 1 = 7` 个非空子集）：粉红箭头标记 `& mask` **抹除多余位**的跳步",
        size=17.2, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    chain = [
        ("1011", "(11)", "sky"),
        ("1010", "(10)", "sky"),
        ("1001", "(9)", "sky"),
        ("1000", "(8)", "amber"),
        ("0011", "(3)", "mint"),
        ("0010", "(2)", "mint"),
        ("0001", "(1)", "mint"),
        ("0000", "终止", "slate"),
    ]
    bw, bh, bgap = 108, 44, 35
    x0 = 64 + (1152 - (8 * bw + 7 * bgap)) / 2.0  # 84.5
    by = 202
    # 先画连接箭头（底层 Z 序）
    for i in range(7):
        ax1 = x0 + i * (bw + bgap) + bw + 2
        ax2 = x0 + (i + 1) * (bw + bgap) - 2
        is_jump = (i == 3)
        add_arrow(
            s, ax1, by + bh / 2, ax2, by + bh / 2,
            color=T.TONES["pink"]["strong"] if is_jump else T.PRIMARY,
            width_px=3.2 if is_jump else 2.2,
        )
    # 跳步胶囊标签
    jcx = x0 + 3 * (bw + bgap) + bw + bgap / 2.0
    add_chip(s, jcx - 48, 177, 96, 22, "`& mask`", tone="pink", size=16.0)
    # 再画节点框与十进制标注
    for i, (bits, dec, tone) in enumerate(chain):
        bx = x0 + i * (bw + bgap)
        tn = T.TONES[tone]
        add_rect(s, bx, by, bw, bh, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=10)
        add_text(
            s, bx, by, bw, bh, bits,
            size=19.5, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
        add_text(
            s, bx, by + bh + 3, bw, 22, dec,
            size=16.0, color=T.TONES["pink"]["text"] if i == 3 else T.TEXT_MUTED,
            bold=(i == 3 or i == 7), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            line_spacing=1.0,
        )

    # 左下卡：关键跳步逐位拆解 1000 -> 0011
    add_card(s, 64, 286, 688, 366, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(
        s, 86, 300, 644, "!", "关键跳步拆解：`1000_{2} -> 0011_{2}`",
        tone="pink", r=17, num_size=16.5, title_size=21.5,
    )

    col_x = 226
    cw, ch, cgap = 76, 39, 12
    # 位列标题
    bit_labels = [("位3", "sky"), ("位2 (0!)", "pink"), ("位1", "sky"), ("位0", "sky")]
    for c, (bl, btone) in enumerate(bit_labels):
        add_text(
            s, col_x + c * (cw + cgap), 344, cw, 22, bl,
            size=16.0, color=T.TONES[btone]["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )

    rows_spec = [
        ("`sub`", ["1", "0", "0", "0"], ["sky", "slate", "slate", "slate"], "= 8", 369),
        ("`sub - 1`", ["0", "1", "1", "1"], ["slate", "pink", "sky", "sky"], "借位减 1 (= 7)", 416),
        ("`mask`", ["1", "0", "1", "1"], ["amber", "pink", "amber", "amber"], "原掩码 (= 11)", 469),
        ("`& mask`", ["0", "0", "1", "1"], ["slate", "pink", "mint", "mint"], "= 3 (抹掉位2!)", 522),
    ]
    # 分隔线（mask 下方作按位与横线）
    add_line(s, col_x - 8, 515, col_x + 4 * cw + 3 * cgap + 8, 515, color=T.TEXT_SUB, width_px=2.0)
    add_text(s, 192, 471, 26, 35, "&", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    for rlabel, vals, rtones, rnote, ry in rows_spec:
        add_text(
            s, 82, ry, 102, ch, rlabel,
            size=17.5, color=T.TEXT, bold=True,
            align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        for c, (v, rt) in enumerate(zip(vals, rtones)):
            tn = T.TONES[rt]
            cx = col_x + c * (cw + cgap)
            add_rect(s, cx, ry, cw, ch, fill=tn["fill"], border=tn["strong"] if rt != "slate" else tn["border"], border_w=2.0 if rt == "pink" else 1.4, radius=8)
            add_text(
                s, cx, ry, cw, ch, v,
                size=19.5, color=tn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE, line_spacing=1.0,
            )
        add_text(
            s, col_x + 4 * cw + 3 * cgap + 16, ry, 152, ch, rnote,
            size=16.5, color=T.TONES["pink"]["text"] if "抹掉" in rnote else T.TEXT_SUB,
            bold=("抹掉" in rnote), align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )

    add_callout(
        s, 86, 574, 644, 62,
        "其余 6 步未在位 2 产生 `1`，`& mask` 原样保留；\n只有 `1000 - 1 = 0111` 借位波及位 2，被 `& mask` **瞬间清零跳至 `0011`**！",
        tone="mint", size=16.8,
    )

    # 右下卡：O(3^n) 复杂度直觉
    add_card(s, 772, 286, 444, 366, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(
        s, 794, 300, 400, "式", "为何总枚举量是 **`O(3^{n})`**？",
        tone="violet", r=17, num_size=17, title_size=21.5,
    )
    add_text(
        s, 794, 344, 400, 26,
        "考察任意一个二进制位 `k` 的 `(mask_{k}, sub_{k})`：",
        size=16.8, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE,
    )

    combos = [
        ("`(0, 0)`", "不在 `mask`，也不在 `sub`", "slate", "√"),
        ("`(1, 0)`", "在 `mask`，未选入 `sub`", "sky", "√"),
        ("`(1, 1)`", "在 `mask`，选入 `sub`", "mint", "√"),
        ("`(0, 1)`", "不在 `mask` 却在 `sub`（不可能）", "pink", "×"),
    ]
    for idx, (pair, desc, tone, mk) in enumerate(combos):
        ry = 378 + idx * 45
        tn = T.TONES[tone]
        add_rect(s, 794, ry, 400, 38, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=9)
        add_text(
            s, 806, ry, 86, 38, pair,
            size=17.0, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, 892, ry, 264, 38, desc,
            size=16.2, color=tn["text"] if tone == "pink" else T.TEXT,
            bold=(tone == "pink"), valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, 1156, ry, 28, 38, mk,
            size=18.0, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )

    add_rect(s, 794, 566, 400, 70, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.4, radius=12)
    add_text(
        s, 806, 572, 376, 58,
        "每位仅 **3** 种合法态 -> 枚举对总数 **`3^{n}`**\n（非空子集和：`3^{n} - 2^{n}`；`n=4` 时 `81-16=65`）",
        size=16.6, color=T.TONES["violet"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30,
    )
    _ftr(s, 6)


# =====================================================================
# Slide 07: 课堂快问快答
# =====================================================================
def slide_06_bit_quiz(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 随堂热身", "快问快答：读懂 `mask = 10110_{2}`")

    add_card(s, 64, 150, 1152, 148, tone="white", radius=16, accent_top=T.PRIMARY)
    add_array_strip(
        s, 0, 196, ["1", "0", "1", "1", "0"],
        cell_w=104, cell_h=58, gap=22,
        indices=["位4 (16)", "位3 (8)", "位2 (4)", "位1 (2)", "位0 (1)"],
        tones=["sky", "slate", "sky", "sky", "slate"], size=26,
        center_in=(64, 1152), index_size=17,
    )
    add_text(s, 96, 260, 1088, 28, "当前十进制值：`16 + 4 + 2 = 22`，集合 = `{1, 2, 4}`", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    puzzles = [
        ("1", "判断 3 号元素在不在？", "`(mask >> 3) & 1`", "结果 `0`（不在）", "pink"),
        ("2", "把 3 号元素加入集合？", "`mask | (1 << 3)`", "`11110_{2} = 30`", "mint"),
        ("3", "把 2 号元素踢出集合？", "`mask ^ (1 << 2)`", "`10010_{2} = 18`", "violet"),
        ("4", "一共有多少个非空子集？", "`2^{3} - 1`", "`7` 个非空子集", "amber"),
    ]
    for i, (num, q, expr, ans, tone) in enumerate(puzzles):
        cx = 64 + (i % 2) * 592
        cy = 326 + (i // 2) * 164
        add_card(s, cx, cy, 560, 142, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 22, cy + 18, 514, num, q, tone=tone, r=18, num_size=17, title_size=22)
        add_chip(s, cx + 72, cy + 78, 250, 44, expr, tone="slate", size=18)
        add_arrow(s, cx + 332, cy + 100, cx + 364, cy + 100, color=T.PRIMARY, width_px=2.4)
        add_chip(s, cx + 374, cy + 78, 166, 44, ans, tone=tone, size=17.5)
    _ftr(s, 7)


# =====================================================================
# Slide 07: 最短哈密顿路径问题
# =====================================================================
def slide_07_hamilton_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 最短哈密顿路径", "AcWing 91：把 `O(n!)` 压成 `O(n^{2} · 2^{n})`")

    add_card(s, 64, 154, 560, 300, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 178, 512, "题", "题目要求（`n <= 20`）", tone="sky", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 92, 238, 504, 198, [
        "给一张 `n` 个点的带权图（编号 `0 .. n - 1`）",
        "从起点 **`0`** 出发，**不重不漏**走过每个点",
        "最后恰好停在终点 **`n - 1`**",
        "求整条路径的**最小总权值**（`w <= 10^{7}`）",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.30)

    add_card(s, 656, 154, 560, 300, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "!", "为什么暴力全排列不行？", tone="pink", r=19, num_size=18, title_size=23.5)
    add_bullets(s, 684, 238, 504, 198, [
        "中间 `n - 2` 个点任意排列有 `(n - 2)!` 种",
        "`n = 20` 时 `18!` 约 `6.4 × 10^{15}`，彻底 TLE",
        "大量排列其实有**相同的已访集合与终点**",
        "我们根本不需要关心“中间先走了谁”",
    ], size=20.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.30)

    add_callout(
        s, 64, 492, 1152, 148,
        "**核心洞察（无后效性）**\n只要两条路径**访问过的集合 `mask` 完全相同，且当前都停在点 `u`**，\n剩下的路程最优解就完全一样！因此只需保留其中**更短的那一条**。",
        tone="mint", size=21,
    )
    _ftr(s, 8)


# =====================================================================
# Slide 08: 状态定义与转移方程
# =====================================================================
def slide_08_hamilton_eq(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 状态与转移", "最短哈密顿路径：DP 四要素一次定清")

    specs = [
        ("1", "状态定义 `dp[mask][u]`", "已访问集合为 `mask`，且**停在点 `u`** 的最短距离。\n前提：`mask` 的第 `u` 位必须是 `1`。", "sky", 64, 148),
        ("2", "边界初值", "`dp[1][0] = 0`（只走过 `{0}`，停在 `0`）；\n其余全设为 **`INF = 0x3f3f3f3f`**。", "mint", 656, 148),
        ("3", "状态转移方程", "记 `prev = mask ^ (1 << u)`：\n`dp[mask][u] = min(dp[prev][v] + w[v][u])`", "violet", 64, 344),
        ("4", "最终答案与枚举顺序", "答案：**`dp[(1 << n) - 1][n - 1]`**。\n外层按 `mask` 递增，保证 **`prev < mask`**！", "amber", 656, 344),
    ]
    for num, title, body, tone, x, y in specs:
        add_card(s, x, y, 560, 178, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, x + 26, y + 72, 508, 92, body, size=19.5, color=T.TEXT, line_spacing=1.35)

    add_callout(
        s, 64, 542, 1152, 98,
        "小剪枝：所有合法路径必须从 `0` 出发，所以 **`if (!(mask & 1)) continue;`**\n跳过不包含起点 `0` 的集合，直接砍掉一半无效状态！",
        tone="sky", size=20.5,
    )
    _ftr(s, 9)


# =====================================================================
# Slide 09: 4 点完全图图示
# =====================================================================
def slide_09_graph_4node(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 4 点图例", "4 点完全图：直观感受 `prev < mask` 拓扑序")

    add_card(s, 64, 150, 580, 492, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 172, 532, 32, "无向带权完全图（起点 `0`，终点 `3`）", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    pts = {0: (196, 286), 1: (508, 286), 2: (196, 518), 3: (508, 518)}
    edges = [
        (0, 1, "2", 352, 258, True),
        (0, 2, "5", 162, 402, False),
        (1, 3, "6", 542, 402, False),
        (2, 3, "1", 352, 544, True),
        (1, 2, "3", 412, 356, True),
        (0, 3, "9", 292, 356, False),
    ]
    # 先画边
    for a, b, wt, lx, ly, best in edges:
        x1, y1 = pts[a]
        x2, y2 = pts[b]
        add_line(
            s, x1, y1, x2, y2,
            color=T.TONES["mint"]["strong"] if best else "#CBD5E1",
            width_px=4.8 if best else 2.4,
        )
    # 再画边权标签
    for a, b, wt, lx, ly, best in edges:
        add_rect(
            s, lx - 19, ly - 16, 38, 32,
            fill=T.TONES["mint"]["fill"] if best else T.WHITE,
            border=T.TONES["mint"]["strong"] if best else T.CARD_BORDER,
            border_w=1.5, radius=9,
        )
        add_text(
            s, lx - 19, ly - 16, 38, 32, wt,
            size=18, color=T.TONES["mint"]["text"] if best else T.TEXT_SUB,
            bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
    # 最后画节点
    ntones = {0: "sky", 1: "amber", 2: "amber", 3: "mint"}
    for idx, (cx, cy) in pts.items():
        _draw_node(s, cx, cy, 30, str(idx), tone=ntones[idx], size=24)

    add_chip(s, 114, 580, 480, 42, "最优路线：`0 -> 1 -> 2 -> 3`，总长 `6`", tone="mint", size=18.5)

    add_card(s, 672, 150, 544, 492, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 696, 178, 496, "?", "为什么从小到大枚举 `mask`？", tone="violet", r=19, num_size=18, title_size=23)
    add_bullets(s, 700, 240, 488, 250, [
        "去掉当前点 `u`：某一位由 `1` 变成 `0`",
        "所以一定有 **`prev < mask`**",
        "算 `dp[mask][u]` 时，所有 `dp[prev][v]`\n早已在前面的循环算好了",
        "对比错误路线 `0 -> 2 -> 1 -> 3`：\n总长 `5 + 3 + 6 = 14`，远不如 **`6`**",
    ], size=20.0, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.32)

    add_callout(
        s, 698, 520, 492, 92,
        "核心不变量：按 **`mask` 递增**\n天然构成无环 DAG 的拓扑序！",
        tone="violet", size=19.5,
    )
    _ftr(s, 10)


# =====================================================================
# Slide 10: 4 点手推表 (1/2)
# =====================================================================
def slide_10_trace_part1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 手推过程 (1/2)", "前 4 个关键集合：走过 1 个或 2 个点")

    add_table(
        s, 64, 156, 1152, 344,
        headers=["`mask`（二进制）", "集合含义", "终点 `u`", "来源 `prev`", "`dp[mask][u]`"],
        rows=[
            ["`0001_{2}` (1)", "`{0}`", "`0`", "起点初值", "**`0`**"],
            ["`0011_{2}` (3)", "`{0, 1}`", "`1`", "`0001_{2}` (`v=0`)", "`0 + 2 = 2`"],
            ["`0101_{2}` (5)", "`{0, 2}`", "`2`", "`0001_{2}` (`v=0`)", "`0 + 5 = 5`"],
            ["`1001_{2}` (9)", "`{0, 3}`", "`3`", "`0001_{2}` (`v=0`)", "`0 + 9 = 9`"],
        ],
        col_widths=[216, 190, 130, 326, 290],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["sky", None, "amber", None],
    )

    add_callout(
        s, 64, 534, 1152, 108,
        "观察：当 `mask` 只有 1 个或 2 个点时，**起点 `0` 只能作为出发点**（`u = 0` 的 `prev = 0` 直接跳过）。\n这些值正好对应从 `0` 直接连出的三条边：`w[0][1]=2`、`w[0][2]=5`、`w[0][3]=9`！",
        tone="sky", size=20.5,
    )
    _ftr(s, 11)


# =====================================================================
# Slide 11: 4 点手推表 (2/2)
# =====================================================================
def slide_11_trace_part2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 手推过程 (2/2)", "集合扩到 3 个或 4 个点，锁死答案 `6`")

    add_table(
        s, 64, 156, 1152, 344,
        headers=["`mask`（二进制）", "终点 `u`", "候选前驱 `v`", "算式比较", "`dp[mask][u]`"],
        rows=[
            ["`0111_{2}` (7)", "`2`", "`0011_{2}` (`v=1`)", "`dp[3][1] + w[1][2] = 2 + 3`", "**`5`**"],
            ["`0111_{2}` (7)", "`1`", "`0101_{2}` (`v=2`)", "`dp[5][2] + w[2][1] = 5 + 3`", "`8`"],
            ["`1011_{2}` (11)", "`1`", "`1001_{2}` (`v=3`)", "`dp[9][3] + w[3][1] = 9 + 6`", "`15`"],
            ["`1111_{2}` (15)", "`3`", "`v = 1, 2`", "`min(8+6, 5+1)`", "**`6`**"],
        ],
        col_widths=[210, 120, 240, 386, 196],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["amber", None, None, "mint"],
    )

    add_callout(
        s, 64, 534, 1152, 108,
        "终局时刻：`mask = 1111_{2} = 15` 且 `u = 3`，前驱集合 `prev = 0111_{2} = 7`。\n对比 `v=1`（`8+6=14`）与 `v=2`（`5+1=6`），答案 **`dp[15][3] = 6`**（路线 `0 -> 1 -> 2 -> 3`）！",
        tone="mint", size=20.5,
    )
    _ftr(s, 12)


# =====================================================================
# Slide 12: 复杂度与内存账
# =====================================================================
def slide_12_hamilton_cost(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 时空复杂度", "状态数、时间复杂度与极限内存估算")

    add_table(
        s, 64, 152, 712, 340,
        headers=["`n`", "状态数 `n · 2^{n}`", "`int` 内存", "`ll` 内存"],
        rows=[
            ["`16`", "`1.05 × 10^{6}`", "`约 4 MB`", "`约 8 MB`"],
            ["`18`", "`4.72 × 10^{6}`", "`约 18 MB`", "`约 36 MB`"],
            ["`20`", "`2.10 × 10^{7}`", "`约 80 MB`", "`约 160 MB`"],
            ["`22`", "`9.23 × 10^{7}`", "`约 352 MB`", "`MLE!`"],
        ],
        col_widths=[100, 260, 176, 176],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["mint", "sky", "amber", "pink"],
    )

    add_card(s, 804, 152, 412, 340, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 826, 176, 368, "式", "复杂度公式", tone="sky", r=18, num_size=18, title_size=23)
    add_bullets(s, 830, 236, 360, 236, [
        "状态总数：`n · 2^{n}`",
        "每个状态枚举 `n` 个 `v`",
        "总时间：**`O(n^{2} · 2^{n})`**",
        "跳过 `!(mask & 1)` 与无效位后，\n`n=20` 实际仅约 `5 × 10^{7}` 次",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.30)

    add_callout(
        s, 64, 526, 1152, 114,
        "**`INF` 安全检查**：`0x3f3f3f3f` 约 `1.06 × 10^{9}`，单条边权 `<= 10^{7}`，`n = 20` 路径总长 `<= 2 × 10^{8}`。\n所以 **`int` 不溢出**，`dp[prev][v] + w[v][u]` 绝不会爆 `INT_MAX`（`2.14 × 10^{9}`）！",
        tone="amber", size=20.0,
    )
    _ftr(s, 13)


# =====================================================================
# Slide 13-15: 哈密顿路径完整代码 (3 段宽敞大字版)
# =====================================================================
def slide_13_hamilton_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 哈密顿代码 (1/3)", "数组定义、读入与边界初始化")

    add_code_box(
        s, 64, 148, 690, HAMILTON_CODE[:15],
        title="hamilton.cpp (1-15)", hl_lines=[2, 4, 6],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 480, 18,
        ("1", "逐行要点解析", [
            "`dp[1 << Maxn][Maxn]` 正好 `2^{20} × 20`",
            "`INF = 0x3f3f3f3f` 配合 `memset` 赋值",
            "点编号统一 **`0 .. n - 1`** 对齐位下标",
        ], "sky"),
        ("2", "读入与快 IO 核对", [
            "`cin.tie(0)` 加速 `20 × 20` 矩阵读入",
            "数组开在**全局区**，不占栈空间",
            "4 点图时 `w[0][1]=2, w[2][3]=1`",
        ], "mint"),
    )
    _ftr(s, 14)


def slide_14_hamilton_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 哈密顿代码 (2/3)", "外层 `mask` 递增，逐点枚举转移")

    add_code_box(
        s, 64, 148, 690, HAMILTON_CODE[15:29],
        title="hamilton.cpp (16-29)", hl_lines=[1, 2, 3, 6, 10, 12],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=16, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 459, 18,
        ("1", "关键转移细节", [
            "`dp[1][0] = 0`：起点状态唯一合法",
            "`!(mask & 1)`：跳过不含 `0` 的集合",
            "`prev = mask ^ (1 << u)` 去掉终点 `u`",
        ], "sky"),
        ("2", "边界 `n = 1` 核对", [
            "`full = (1 << 1) - 1 = 1`",
            "`mask = 1, u = 0` 时 `prev == 0`",
            "直接 `continue`，保留 **`dp[1][0] = 0`**",
        ], "amber"),
    )
    _ftr(s, 15)


def slide_15_hamilton_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 哈密顿代码 (3/3)", "内层前驱松弛与最终答案输出")

    add_code_box(
        s, 64, 148, 690, HAMILTON_CODE[29:],
        title="hamilton.cpp (30-42)", hl_lines=[3, 4, 5, 6, 7, 11],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=30, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 437, 18,
        ("1", "松弛条件解析", [
            "`prev & (1 << v)` 确保 `v` 已访问过",
            "`dp[prev][v] < INF` 过滤不可达状态",
            "最后输出 `dp[full][n - 1]` 即可",
        ], "mint"),
        ("2", "自测验收结果", [
            "`n = 1` -> `0`；`n = 2` -> `w[0][1]`",
            "4 点完全图实测输出 **`6`**",
            "随机有向图 10 组对拍全排列 **AC**",
        ], "violet"),
    )
    add_callout(
        s, 64, 600, 1152, 54,
        "编译验证：`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 零警告通过！",
        tone="mint", size=19.5,
    )
    _ftr(s, 16)


# =====================================================================
# Slide 16: DP 方案还原总览
# =====================================================================
def slide_16_path_overview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 方案路径还原", "不止求最优值：如何输出“具体选了哪些”？")

    add_card(s, 64, 154, 560, 356, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 178, 512, "1", "记录前驱 `pre[]` 数组", tone="sky", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 92, 238, 504, 186, [
        "每次更新 `dp[i]` 时顺手记下 **`pre[i] = j`**",
        "终点一路顺着 `cur = pre[cur]` 回溯",
        "转移复杂、有平局时最稳妥清晰",
        "典型场景：**LIS**、状压 DP、最短路",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.30)
    add_chip(s, 92, 444, 504, 44, "代价：多开一个 `pre` 数组", tone="white", size=18)

    add_card(s, 656, 154, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "2", "二维 DP 表反向倒推", tone="mint", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 684, 238, 504, 186, [
        "不额外开 `pre`，保留完整二维 `dp[i][j]`",
        "从 `(n, m)` 检查最优值从哪格转移来",
        "适合转移来源只有 2 种的简洁模型",
        "典型场景：**01 背包**、网格路径 DP",
    ], size=20.0, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.30)
    add_chip(s, 684, 444, 504, 44, "进阶：想**字典序最小**要倒序做 DP", tone="white", size=18)

    add_callout(
        s, 64, 542, 1152, 98,
        "**共同铁律**：顺着转移往回走还原出的答案一定是 **倒序的（终点 -> 起点）**！\n输出前别忘 **`reverse(ans.begin(), ans.end())`**！",
        tone="amber", size=20.5,
    )
    _ftr(s, 17)


# =====================================================================
# Slide 17: 方法一：前驱 pre[] (LIS 图解)
# =====================================================================
def slide_17_lis_pre_visual(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 方法一：前驱 pre[]", "LIS 回溯图解：`[10, 9, 2, 5, 3, 7, 101, 18]`")

    add_card(s, 64, 150, 1152, 344, tone="white", radius=16, accent_top=T.PRIMARY)

    vals = ["10", "9", "2", "5", "3", "7", "101", "18"]
    dps = ["1", "1", "1", "2", "2", "3", "4", "4"]
    pres = ["-1", "-1", "-1", "3", "3", "5", "6", "6"]
    tones_a = ["slate", "slate", "mint", "slate", "mint", "mint", "slate", "amber"]
    tones_p = ["slate", "slate", "sky", "slate", "sky", "sky", "slate", "amber"]

    add_text(s, 84, 198, 104, 50, "`a[i]`", size=19.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 206, 198, vals, cell_w=104, cell_h=50, gap=14, indices=[f"i={i}" for i in range(1, 9)], tones=tones_a, size=20, index_size=16)

    add_text(s, 84, 276, 104, 48, "`dp[i]`", size=19.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 206, 276, dps, cell_w=104, cell_h=48, gap=14, tones=tones_p, size=20)

    add_text(s, 84, 348, 104, 48, "`pre[i]`", size=19.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 206, 348, pres, cell_w=104, cell_h=48, gap=14, tones=tones_p, size=20)

    # 回溯箭头：8 -> 6 -> 5 -> 3 (下方清晰折线)
    y_bot = 426
    x_centers = [206 + i * 118 + 52 for i in range(8)]
    for src, dst in [(7, 5), (5, 4), (4, 2)]:
        add_line(s, x_centers[src], 398, x_centers[src], y_bot, color=T.PRIMARY, width_px=2.6)
        add_line(s, x_centers[src], y_bot, x_centers[dst], y_bot, color=T.PRIMARY, width_px=2.6)
        add_arrow(s, x_centers[dst], y_bot, x_centers[dst], 398, color=T.PRIMARY, width_px=2.6)

    add_text(
        s, 96, 442, 1088, 36,
        "从 `best = 8` 倒走：`8 (18) -> 6 (7) -> 5 (3) -> 3 (2) -> -1`  (遇 `-1` 停止！)",
        size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 526, 1152, 112,
        "回溯收进 `seq` 得到 **`[18, 7, 3, 2]`**，执行 **`reverse`** 后输出 **`2 3 7 18`**（最长长度 **`4`**）！\n注：`dp[7] = dp[8] = 4`，若用严格 `>` 更新 `best`，选到首个最大值 `7 (101)` 或改成 `>=` 选 `8 (18)` 均合法。",
        tone="mint", size=19.5,
    )
    _ftr(s, 18)


# =====================================================================
# Slide 18-19: LIS 前驱还原完整代码 (2 段)
# =====================================================================
def slide_18_lis_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · LIS 代码 (1/2)", "状态转移时同步记录 `pre[i] = j`")

    add_code_box(
        s, 64, 148, 690, LIS_PATH_CODE[:16],
        title="lis_path.cpp (1-16)", hl_lines=[4, 14, 15],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 492, 18,
        ("1", "初始化要点", [
            "每个位置至少自成长度 `1` 的序列",
            "`pre[i] = -1` 标记“无前驱（起点）”",
            "`best = 1` 保证 `n = 1` 也正确",
        ], "sky"),
        ("2", "数组下标约定", [
            "下标从 `1` 开始，`-1` 不会冲突",
            "比 `0`-indexed 更易防止误判起点",
            "`a[j] < a[i]` 表示严格上升子序列",
        ], "mint"),
    )
    _ftr(s, 19)


def slide_19_lis_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · LIS 代码 (2/2)", "找到 `best` 下标，顺着 `pre[]` 倒推反转")

    add_code_box(
        s, 64, 148, 700, LIS_PATH_CODE[16:],
        title="lis_path.cpp (17-34)", hl_lines=[1, 4, 10, 11, 12],
        size_px=17.5, line_h_px=25.5, head_h=34, pad_y=10, start_ln=17, title_size=15.5,
    )
    _add_dual_cards(
        s, 790, 148, 426, 503, 18,
        ("1", "回溯循环剖析", [
            "从 `cur = best` 沿 `pre[cur]` 回溯",
            "把 `a[cur]` 压入 `seq`（别写错成 `cur`）",
            "`reverse` 把终点->起点翻回正序",
        ], "violet"),
        ("2", "实测边界核对", [
            "`[10,9,2,5,3,7,101,18]` -> `4`",
            "`[42]` -> `1 / 42`；`[7,7,7]` -> `1 / 7`",
            "`[5,4,3,2,1]` -> `1 / 5`（全通过）",
        ], "mint"),
    )
    _ftr(s, 20)


# =====================================================================
# Slide 20: 方法二：01 背包二维 DP 表倒推图示
# =====================================================================
def slide_20_knap_grid(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 方法二：倒推 dp 表", "01 背包（容量 `m = 5`）：高亮倒推轨迹")

    add_card(s, 64, 154, 376, 336, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 86, 178, 332, 32, "3 件物品清单（`m = 5`）", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 88, 228, 328, 224,
        headers=["物品", "重量 `w`", "价值 `v`"],
        rows=[
            ["1 号", "2", "3"],
            ["2 号", "3", "4"],
            ["3 号", "4", "5"],
        ],
        col_widths=[108, 110, 110],
        header_size=19.0, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER] * 3,
        row_tones=["mint", "mint", "slate"],
    )

    add_card(s, 468, 154, 748, 336, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 494, 174, 696, 30, "`dp[i][j]` 二维表：橙=起点，绿=选了该物，蓝=终点", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 657, 224,
        [
            ["0", "0", "0", "0", "0", "0"],
            ["0", "0", "3", "3", "3", "3"],
            ["0", "0", "3", "4", "4", "7"],
            ["0", "0", "3", "4", "5", "7"],
        ],
        cell_size=48, gap=7,
        row_labels=["i=0", "i=1", "i=2", "i=3"],
        col_labels=["j=0", "j=1", "j=2", "j=3", "j=4", "j=5"],
        highlights={
            (0, 0): "sky",
            (1, 2): "mint",
            (2, 5): "mint",
            (3, 5): "amber",
        },
        font_size=20, label_size=16,
    )

    add_callout(
        s, 64, 524, 1152, 112,
        "倒推起点是右下角 **`(i = 3, cur = 5)`**，值为 `7`。\n每一步只看 **`dp[i][cur]` 是否等于 `dp[i-1][cur-w[i]] + v[i]`**，命中就说明**选了第 `i` 件**！",
        tone="mint", size=20.5,
    )
    _ftr(s, 21)


# =====================================================================
# Slide 21: 倒推轨迹 3 步走
# =====================================================================
def slide_21_knap_steps(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 倒推轨迹拆解", "从 `(3, 5)` 一步步倒退回 `(0, 0)`")

    add_table(
        s, 64, 156, 1152, 344,
        headers=["当前 `(i, cur)`", "检查能否选 `i`", "决策", "下一步 `(i-1, cur)`"],
        rows=[
            ["`(3, 5)`", "`dp[2][1] + 5 = 5 != 7`", "不选 3 号", "`(2, 5)`"],
            ["`(2, 5)`", "`dp[1][2] + 4 = 7 == 7`", "**选 2 号 √**", "`(1, 5 - 3) = (1, 2)`"],
            ["`(1, 2)`", "`dp[0][0] + 3 = 3 == 3`", "**选 1 号 √**", "`(0, 2 - 2) = (0, 0)`"],
            ["`reverse`", "收集得 `[2, 1]`", "反转输出", "**`1 2`**（总价值 `7`）"],
        ],
        col_widths=[200, 360, 220, 372],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["slate", "mint", "mint", "amber"],
    )

    add_callout(
        s, 64, 534, 1152, 108,
        "**边界提醒**：若某件物品**价值为 `0` 且发生平局**，仅靠 `dp` 数值相等可能会误选它；\n如果需要严格忠实于转移过程，可多开 **`bool take[Maxn][Maxm]`** 记录每格决策（仅 1 字节/格）！",
        tone="sky", size=20.0,
    )
    _ftr(s, 22)


# =====================================================================
# Slide 22-23: 01 背包倒推完整代码 (2 段)
# =====================================================================
def slide_22_knap_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 背包倒推代码 (1/2)", "保留完整二维 `dp[i][j]` 表")

    add_code_box(
        s, 64, 148, 690, KNAP_PATH_CODE[:16],
        title="knap_path.cpp (1-16)", hl_lines=[5, 12, 14, 16],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 492, 18,
        ("1", "关键点解析", [
            "这里**不能**滚动压成一维数组",
            "倒推必须读到历史行 `dp[i - 1][...]`",
            "`dp[0][j] = 0` 由全局数组自动清零",
        ], "sky"),
        ("2", "内存账核对", [
            "`Maxn = 1005, Maxm = 1005`",
            "元素总数约 `10^{6}`，`int` 仅 **约 `4 MB`**",
            "赛场 `128 MB` 内存绰绰有余！",
        ], "mint"),
    )
    _ftr(s, 23)


def slide_23_knap_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 背包倒推代码 (2/2)", "完成填表、反向倒推并反转输出")

    add_code_box(
        s, 64, 148, 690, KNAP_PATH_CODE[16:32],
        title="knap_path.cpp (17-32)", hl_lines=[9, 11, 12, 14, 15],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=17, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 484, 18,
        ("1", "倒推条件防越界", [
            "务必先判 **`cur >= w[i]`** 再算下标",
            "否则 `cur - w[i]` 为负直接 RE",
            "选中后立刻 **`cur -= w[i]`**",
        ], "amber"),
        ("2", "收尾 7 行提醒", [
            "`reverse(chosen.begin(), chosen.end());`",
            "再按空格分隔逐个打印编号",
            "容量 `m = 0` 时直接输出 `0` 与空行",
        ], "violet"),
    )
    _ftr(s, 24)


# =====================================================================
# Slide 24: 进阶：字典序最小方案
# =====================================================================
def slide_24_lex_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 进阶：字典序最小", "为什么“正序 DP + 倒推”拿不到最小字典序？")

    add_card(s, 64, 154, 560, 306, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 178, 512, "×", "反例：`m = 4`，3 件物品", tone="pink", r=18, num_size=18, title_size=23)
    add_table(
        s, 90, 236, 508, 156,
        headers=["物品", "重量 `w`", "价值 `v`"],
        rows=[
            ["1 号", "2", "5"],
            ["2 号", "2", "5"],
            ["3 号", "4", "10"],
        ],
        col_widths=[168, 170, 170],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 3,
        row_tones=["mint", "mint", "amber"],
    )
    add_text(s, 90, 404, 508, 42, "最优价值 `10` 有两解：`{1, 2}` 与 `{3}`", size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 154, 560, 306, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "√", "正解：倒序 DP + 正序贪心", tone="mint", r=18, num_size=18, title_size=23)
    add_bullets(s, 684, 236, 504, 200, [
        "正序倒推先看 3 号，**误选出 `3`**！",
        "改定义 `dp[i][j]` = 从 **`i .. n`** 里选的最优值",
        "外层改为 **`i = n` 递减到 `1`** 填表",
        "最后从 **`i = 1` 到 `n`** 能选就优先选！",
    ], size=20.0, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.30)

    add_callout(
        s, 64, 496, 1152, 136,
        "**核心直觉**：字典序最小就是**尽量让小编号出现得越早越好**！\n倒序填表让 `dp[i+1][...]` 提前存好了“**后面那堆物品**的最优潜力”，\n所以从 `i = 1` 正序扫描时，我们能瞬间判断“**选下 `i` 会不会耽误最优总价值**”！",
        tone="violet", size=20.0,
    )
    _ftr(s, 25)


# =====================================================================
# Slide 26 (新增): 字典序最小方案还原对比图
# =====================================================================
def slide_26_lex_trace_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 字典序对比图", "同一样例对比：正序倒推 vs 倒序 DP 正序选")

    # 顶部样例条
    add_rect(s, 64, 142, 1152, 48, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.3, radius=11)
    add_text(
        s, 84, 142, 1112, 48,
        "样例：容量 `W = 4`  ·  物品 `1:(2, 3)`、`2:(4, 6)`、`3:(2, 3)`  ·  同获最大价值 **`6`**：`{1, 3}` 与 `{2}`，要求字典序最小 **`1 3`**",
        size=18.2, color=T.TONES["amber"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    def _draw_side(x, tone, badge, title, row_labels, mat, highlights, steps, res_text, res_tone, foot_note, step_arrows):
        add_card(s, x, 204, 564, 378, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(
            s, x + 20, 218, 524, badge, title,
            tone=tone, r=17, num_size=17, title_size=21.0,
        )
        # 左侧二维 dp 网格（add_grid 自动加 off_x=46, off_y=26 给行列标！）
        gx = x + 16
        gy = 264
        cs, gp = 42, 7
        cells_x = gx + 46
        cells_y = gy + 26
        add_grid(
            s, gx, gy, mat,
            cell_size=cs, gap=gp,
            row_labels=row_labels,
            col_labels=["j=0", "j=1", "j=2", "j=3", "j=4"],
            highlights=highlights,
            font_size=18.5, label_size=16.0,
        )
        # 在 7px 列间隙内画短垂直箭头提示（绝不压数字）
        for (r1, c1, r2, c2, acol) in step_arrows:
            if c1 == c2:
                cx = cells_x + c1 * (cs + gp) + cs / 2.0
                if r2 > r1:
                    y1 = cells_y + r1 * (cs + gp) + cs
                    y2 = cells_y + r2 * (cs + gp)
                else:
                    y1 = cells_y + r1 * (cs + gp)
                    y2 = cells_y + r2 * (cs + gp) + cs
                add_arrow(s, cx, y1, cx, y2, color=acol, width_px=2.6)

        # 右侧决策轨迹框（grid 右边界 = x + 62 + 5*42 + 4*7 = x + 300）
        dx = x + 314
        dw = (x + 564 - 16) - dx  # 234
        add_rect(s, dx, 268, dw, 212, fill=T.BG, border=T.CARD_BORDER, border_w=1.2, radius=12)
        for i, (stitle, sdesc, stone) in enumerate(steps):
            sy = 278 + i * 68
            stn = T.TONES[stone]
            if i < 2:
                add_arrow(s, dx + dw / 2.0, sy + 50, dx + dw / 2.0, sy + 67, color=stn["strong"], width_px=2.2)
            add_rect(s, dx + 10, sy, dw - 20, 50, fill=stn["fill"], border=stn["strong"], border_w=1.4, radius=9)
            add_text(
                s, dx + 14, sy + 3, dw - 28, 22, stitle,
                size=16.0, color=stn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
            )
            add_text(
                s, dx + 14, sy + 24, dw - 28, 22, sdesc,
                size=16.0, color=T.TEXT, bold=False,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
            )

        # 结果胶囊 + 严谨说明
        add_chip(s, x + 16, 494, 532, 38, res_text, tone=res_tone, size=17.5)
        add_text(
            s, x + 18, 538, 528, 34, foot_note,
            size=16.0, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15,
        )

    # 左卡：正序 DP + 倒推（按“不选优先”规则）
    _draw_side(
        64, "pink", "×", "正序 DP (`1..3`) + 倒推（易错）",
        ["i=0", "i=1", "i=2", "i=3"],
        [
            ["0", "0", "0", "0", "0"],
            ["0", "0", "3", "3", "3"],
            ["0", "0", "3", "3", "6"],
            ["0", "0", "3", "3", "6"],
        ],
        {(3, 4): "amber", (2, 4): "pink", (1, 0): "pink", (0, 0): "slate"},
        [
            ("`(3,4) -> (2,4)`", "`dp[2][4]=6` 跳过 3", "amber"),
            ("`(2,4) -> (1,0)`", "`0+6=6` **锁死 2!**", "pink"),
            ("`(1,0) -> (0,0)`", "余量 `0` 结束", "slate"),
        ],
        "输出：`2`（丢失更优字典序 `1 3`!）", "pink",
        "若改“选优先”，遇 `(2,3),(2,3),(4,6)` 仍会先锁 `3`！",
        [
            (3, 4, 2, 4, T.TONES["pink"]["strong"]),
            (1, 0, 0, 0, T.TEXT_MUTED),
        ],
    )

    # 右卡：倒序 DP (i=3..1) + 正序贪心
    _draw_side(
        652, "mint", "√", "倒序 DP (`3..1`) + 正序贪心",
        ["i=1", "i=2", "i=3", "i=4"],
        [
            ["0", "0", "3", "3", "6"],
            ["0", "0", "3", "3", "6"],
            ["0", "0", "3", "3", "3"],
            ["0", "0", "0", "0", "0"],
        ],
        {(0, 4): "mint", (1, 2): "sky", (2, 2): "mint", (3, 0): "amber"},
        [
            ("`(1,4) -> (2,2)`", "`6==3+3` **选 1!**", "mint"),
            ("`(2,2) -> (3,2)`", "`2 < 4` 跳过 2", "sky"),
            ("`(3,2) -> (4,0)`", "`3==0+3` **选 3!**", "mint"),
        ],
        "输出：`1 3`（价值 `6`，最小字典序 √）", "mint",
        "`i=4` 为空集哨兵全 `0`；`dp[i][j]` 存后缀 `i..3` 最优值！",
        [(1, 2, 2, 2, T.PRIMARY)],
    )

    add_callout(
        s, 64, 594, 1152, 60,
        "核心洞察：正序倒推**先决策大号 `n`**，无法全局兼顾小编号；倒序填表让 `dp[i+1][...]` 备妥**后缀最优值**，从 `i = 1` 起**能选必选**！",
        tone="violet", size=19.0,
    )
    _ftr(s, 26)


# =====================================================================
# Slide 27-28: 字典序最小完整代码 (2 段)
# =====================================================================
def slide_25_lex_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 字典序代码 (1/2)", "把 DP 循环改成 `i = n .. 1` 倒序")

    add_code_box(
        s, 64, 148, 690, KNAP_LEX_CODE[:16],
        title="knap_lex.cpp (1-16)", hl_lines=[12, 16],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 492, 18,
        ("1", "状态含义变化", [
            "以前：`1 .. i`（前缀）最优值",
            "现在：**`i .. n`（后缀）**最优值",
            "`dp[n + 1][j] = 0` 自动作空集边界",
        ], "violet"),
        ("2", "数组越界安全", [
            "`Maxn = 1005` 够放 `i + 1 = n + 1`",
            "最终全局最优值在 **`dp[1][m]`**",
            "不再是原来的 `dp[n][m]`",
        ], "amber"),
    )
    _ftr(s, 27)


def slide_26_lex_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 字典序代码 (2/2)", "正序贪心优先选小编号，无需反转")

    add_code_box(
        s, 64, 148, 690, KNAP_LEX_CODE[16:32],
        title="knap_lex.cpp (17-32)", hl_lines=[6, 9, 11, 12, 16],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=17, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 484, 18,
        ("1", "正序输出零反转", [
            "`i` 从 `1` 递增到 `n`，天然升序",
            "只要选 `i` 不降总值，**立刻选下**",
            "并更新 `cur -= w[i]`（末尾收尾 7 行）",
        ], "mint"),
        ("2", "反例实测对比", [
            "输入：`(2,5),(2,5),(4,10), m = 4`",
            "普通倒推输出：`10` / **`3`**",
            "倒序 DP 贪心输出：`10` / **`1 2`** √",
        ], "sky"),
    )
    _ftr(s, 28)


# =====================================================================
# Slide 27: 状压 DP 路径还原贴士
# =====================================================================
def slide_27_hamilton_pre_tip(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 状压路径还原", "记录 `char pre[1 << 20][20]` 省 4 倍内存")

    add_code_box(
        s, 64, 148, 690,
        [
            "int cand = dp[prev][v] + w[v][u];",
            "if (cand < dp[mask][u])",
            "{",
            "    dp[mask][u] = cand;",
            "    pre[mask][u] = (char)v;",
            "}",
            "// 还原：从 (full, n - 1) 往回走",
            "int mask = full, u = n - 1;",
            "while (u != -1)",
            "{",
            "    path.push_back(u);",
            "    int v = pre[mask][u];",
            "    mask ^= (1 << u);",
            "    u = v;",
            "}",
            "reverse(path.begin(), path.end());",
        ],
        title="hamilton_pre.cpp (核心片段)", hl_lines=[5, 12, 13, 16],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 484, 18,
        ("1", "为什么要开 `char`？", [
            "城市编号只有 `0 .. 19`（`-1` 表起点）",
            "`int pre[1<<20][20]` 占 **`80 MB`**",
            "`char pre[1<<20][20]` 仅 **`20 MB`**！",
        ], "mint"),
        ("2", "回溯 3 步防错", [
            "`memset(pre, -1, sizeof(pre))`",
            "先读 `v = pre[mask][u]`，再异或 `mask`",
            "4 点图实测输出：`6` / **`0 1 2 3`** √",
        ], "sky"),
    )
    _ftr(s, 29)


# =====================================================================
# Slide 28: 滚动数组核心直觉
# =====================================================================
def slide_28_rolling_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 滚动数组优化", "只依赖上一层 `i - 1`？留 2 行就够了！")

    add_card(s, 64, 152, 1152, 296, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 32, "两行交替滚动：`cur` 写新层，`prev = cur ^ 1` 读旧层", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 92, 240, 186, 56, "`row = 0`", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 300, 240, ["dp[0][0]", "dp[0][1]", "dp[0][2]", "...", "dp[0][m]"], cell_w=146, cell_h=56, gap=14, tones=["sky", "sky", "sky", "slate", "sky"], size=18.5)

    add_arrow(s, 668, 302, 668, 344, color=T.PRIMARY, width_px=3.0)
    add_text(s, 694, 302, 430, 42, "算完 `i=1` 后，`i=2` 直接覆写 `row=0`！", size=19, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 92, 352, 186, 56, "`row = 1`", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 300, 352, ["dp[1][0]", "dp[1][1]", "dp[1][2]", "...", "dp[1][m]"], cell_w=146, cell_h=56, gap=14, tones=["mint", "mint", "mint", "slate", "mint"], size=18.5)

    add_callout(
        s, 64, 480, 1152, 152,
        "**何时能滚动？** 当且仅当第 `i` 层状态 **只依赖第 `i - 1` 层**，且再也用不到第 `i - 2` 层！\n若依赖 `i - 2` 层，把第一维改成 **`dp[3][M]`** 并用 **`i % 3`** 滚动即可！",
        tone="amber", size=20.5,
    )
    _ftr(s, 30)


# =====================================================================
# Slide 31 (新增): dp[2][M] 奇偶滚动数组乒乓交替读写图
# =====================================================================
def slide_31_rolling_pingpong_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 乒乓滚动过程图", "`dp[2][M]` 奇偶滚动：`cur ^= 1` 交替读写 3 轮")

    rounds = [
        {
            "title": "第 `i = 1` 轮  `(w=2, v=3)`",
            "role": "`prev = r0` (读)  ->  `cur = r1` (写)",
            "prev_row": 0,
            "r0": ["0", "0", "0", "0", "0"],
            "r1": ["0", "0", "3", "3", "3"],
            "r0_tone": ["sky"] * 5,
            "r1_tone": ["mint", "mint", "mint", "mint", "mint"],
            "hl_prev": 2,
            "hl_prev_same": 4,
            "hl_cur": 4,
            "arrow_dir": "down",
            "formula": "`j=4: max(0, 0+3)=3`",
            "warn": "初值全 `0`，先清 `r1`",
            "warn_tone": "sky",
            "note": "`cur = 0 ^ 1 = 1`，写完 **`r1`**\n`r1 = [0, 0, 3, 3, 3]`",
            "card_tone": "sky",
        },
        {
            "title": "第 `i = 2` 轮  `(w=3, v=4)`",
            "role": "`prev = r1` (读)  ->  `cur = r0` (写)",
            "prev_row": 1,
            "r0": ["0", "0", "3", "4", "4"],
            "r1": ["0", "0", "3", "3", "3"],
            "r0_tone": ["mint"] * 5,
            "r1_tone": ["sky"] * 5,
            "hl_prev": 1,
            "hl_prev_same": 4,
            "hl_cur": 4,
            "arrow_dir": "up",
            "formula": "`j=4: max(3, 0+4)=4`",
            "warn": "翻行！先清 `r0` 再写",
            "warn_tone": "amber",
            "note": "`cur = 1 ^ 1 = 0`，覆写 **`r0`**\n`r0 = [0, 0, 3, 4, 4]`",
            "card_tone": "violet",
        },
        {
            "title": "第 `i = 3` 轮  `(w=2, v=5)`",
            "role": "`prev = r0` (读)  ->  `cur = r1` (写)",
            "prev_row": 0,
            "r0": ["0", "0", "3", "4", "4"],
            "r1": ["0", "0", "5", "5", "8"],
            "r0_tone": ["sky"] * 5,
            "r1_tone": ["mint", "mint", "mint", "mint", "amber"],
            "hl_prev": 2,
            "hl_prev_same": 4,
            "hl_cur": 4,
            "arrow_dir": "down",
            "formula": "`j=4: max(4, 3+5)=8`",
            "warn": "必清 `r1`！抹 `i=1` 旧值",
            "warn_tone": "pink",
            "note": "`cur = 0 ^ 1 = 1`，写完 **`r1`**\n答案 **`dp[1][4] = 8`**",
            "card_tone": "mint",
        },
    ]

    cw, ch, cgap = 368, 430, 24
    cell_w, cell_h, cell_gap = 52, 46, 6

    for idx, rd in enumerate(rounds):
        cx = 64 + idx * (cw + cgap)
        cy = 144
        add_card(s, cx, cy, cw, ch, tone="white", radius=16, accent_top=T.TONES[rd["card_tone"]]["strong"])
        add_chip(s, cx + 18, cy + 16, cw - 36, 36, rd["title"], tone=rd["card_tone"], size=17.5)
        add_text(
            s, cx + 16, cy + 59, cw - 32, 24, rd["role"],
            size=16.0, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )

        ax0 = cx + 58
        y_r0 = cy + 110
        y_r1 = cy + 256
        # 列标 j=0..4
        for j in range(5):
            add_text(
                s, ax0 + j * (cell_w + cell_gap), y_r0 - 24, cell_w, 20, f"j={j}",
                size=16.0, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE, line_spacing=1.0,
            )

        # 行标签
        r0_lbl_col = T.TONES["mint"]["text"] if rd["prev_row"] == 1 else T.PRIMARY_DARK
        r1_lbl_col = T.TONES["mint"]["text"] if rd["prev_row"] == 0 else T.PRIMARY_DARK
        add_text(s, cx + 10, y_r0, 42, cell_h, "`r0`", size=17.5, color=r0_lbl_col, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx + 10, y_r1, 42, cell_h, "`r1`", size=17.5, color=r1_lbl_col, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

        # 先画中间绿色跨行转移箭头（Z 序底层）
        x_same = ax0 + rd["hl_prev_same"] * (cell_w + cell_gap) + cell_w / 2.0
        x_from = ax0 + rd["hl_prev"] * (cell_w + cell_gap) + cell_w / 2.0
        x_to = ax0 + rd["hl_cur"] * (cell_w + cell_gap) + cell_w / 2.0
        g_col = T.TONES["mint"]["strong"]
        if rd["arrow_dir"] == "down":
            y_src, y_dst = y_r0 + cell_h + 2, y_r1 - 2
        else:
            y_src, y_dst = y_r1 - 2, y_r0 + cell_h + 2
        add_arrow(s, x_same, y_src, x_same, y_dst, color=g_col, width_px=2.6)
        add_arrow(s, x_from, y_src, x_to - 6, y_dst, color=g_col, width_px=2.6)

        # 中央转移公式与清零警告胶囊（净空充足，Z 序在箭头之上）
        add_chip(s, cx + 16, cy + 174, 212, 26, rd["formula"], tone="mint", size=16.0)
        add_chip(s, cx + 16, cy + 208, 212, 26, rd["warn"], tone=rd["warn_tone"], size=16.0)

        # 画两行格子（Z 序前景）
        for rname, ry, vals, tones in [("r0", y_r0, rd["r0"], rd["r0_tone"]), ("r1", y_r1, rd["r1"], rd["r1_tone"])]:
            for j, (v, tn_name) in enumerate(zip(vals, tones)):
                tn = T.TONES[tn_name]
                bx = ax0 + j * (cell_w + cell_gap)
                is_hl = (rname == ("r0" if rd["prev_row"] == 0 else "r1") and j in (rd["hl_prev"], rd["hl_prev_same"])) or (
                    rname == ("r1" if rd["prev_row"] == 0 else "r0") and j == rd["hl_cur"]
                )
                add_rect(
                    s, bx, ry, cell_w, cell_h,
                    fill=tn["fill"], border=tn["strong"],
                    border_w=2.4 if is_hl else 1.4, radius=8,
                )
                add_text(
                    s, bx, ry, cell_w, cell_h, v,
                    size=19.5, color=tn["text"], bold=True,
                    align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                    latin_family=T.F_CODE, line_spacing=1.0,
                )

        # 底部状态小结
        add_rect(s, cx + 18, cy + 318, cw - 36, 92, fill=T.BG, border=T.CARD_BORDER, border_w=1.2, radius=12)
        add_text(
            s, cx + 26, cy + 324, cw - 52, 80, rd["note"],
            size=17.5, color=T.TEXT, bold=False,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
        )

        # 轮次间翻行箭头
        if idx < 2:
            add_arrow(s, cx + cw + 2, cy + 206, cx + cw + cgap - 2, cy + 206, color=T.PRIMARY, width_px=2.8)

    add_callout(
        s, 64, 590, 1152, 64,
        "**为何必须先清零 `dp[cur]`？** 如第 `i = 3` 轮所示，`r1` 残留的是 **两轮前（`i = 1`）的旧值 `[0, 0, 3, 3, 3]`**；\n遇到累加计数、`min` 或带条件跳过转移时，不清空新层就会把旧层脏数据直接混进答案！",
        tone="pink", size=18.2,
    )
    _ftr(s, 31)


# =====================================================================
# Slide 32: 两行滚动 vs 一维原地覆盖
# =====================================================================
def slide_29_rolling_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 两种滚动写法", "`dp[2][M]` 奇偶滚动 vs 一维 `dp[M]` 原地覆盖")

    add_card(s, 64, 154, 560, 348, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 178, 512, "1", "两行滚动：`dp[2][M]`", tone="sky", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 92, 238, 504, 186, [
        "下标写法：`i & 1` 或 **`cur ^= 1`**",
        "读写完全分离：**不会误覆盖旧层**",
        "内层循环正序、倒序都能随便写",
        "几乎不爆错，考场**首选稳妥写法**",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.30)
    add_chip(s, 92, 438, 504, 44, "记忆：每轮先清 `dp[cur]` 再转移", tone="sky", size=18)

    add_card(s, 656, 154, 560, 348, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "2", "一维覆盖：`dp[M]`", tone="mint", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 684, 238, 504, 186, [
        "01 背包：**倒序** `j = m .. w[i]`",
        "左边还没被改写，仍是上一层 `i - 1`",
        "完全背包：**正序** `j = w[i] .. m`",
        "左边刚被更新，恰好允许重复选",
    ], size=20.0, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.30)
    add_chip(s, 684, 438, 504, 44, "记忆：少一倍空间，但方向不能写反", tone="mint", size=18)

    add_callout(
        s, 64, 534, 1152, 102,
        "口诀：**能两行稳过就不冒险压一维**；背包类想省到极限时，牢记 **01 倒序、完全正序**！",
        tone="violet", size=20.5,
    )
    _ftr(s, 32)


# =====================================================================
# Slide 30-31: 两行滚动完整代码 (2 段)
# =====================================================================
def slide_30_roll2_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 两行滚动代码 (1/2)", "切换 `cur ^= 1` 并清空新层")

    add_code_box(
        s, 64, 148, 690, ROLL_2ROW_CODE[:16],
        title="roll_2row.cpp (1-16)", hl_lines=[4, 11, 14, 15, 16],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 492, 18,
        ("1", "三行模板核心", [
            "`cur ^= 1` 在 `0` 和 `1` 间翻转",
            "`prev = cur ^ 1` 指向刚算完的旧层",
            "`memset` 把 `dp[cur]` 全部归零",
        ], "sky"),
        ("2", "为何要先清零？", [
            "两轮前的旧值仍留在 `dp[cur]` 里",
            "若求最小值，清零改成 `0x3f`",
            "不清空就会被旧状态污染 WA",
        ], "pink"),
    )
    _ftr(s, 33)


def slide_31_roll2_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 两行滚动代码 (2/2)", "从 `prev` 读旧值，写入 `cur`")

    add_code_box(
        s, 64, 148, 690, ROLL_2ROW_CODE[16:],
        title="roll_2row.cpp (17-27)", hl_lines=[3, 5, 6, 9],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=17, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 405, 18,
        ("1", "读写分离好处", [
            "`j` 从 `0` 到 `m` 正序写也完全正确",
            "最终答案在 **`dp[cur][m]`**",
            "千万别误写成固定 `dp[n & 1][m]` 漏改",
        ], "mint"),
        ("2", "边界核对", [
            "`m = 0` 时 `dp[cur][0] = 0` 正确",
            "`n = 3, m = 5` 手推样例输出 **`7`**",
            "20 组随机样例与二维表 100% 一致",
        ], "violet"),
    )
    add_callout(
        s, 64, 578, 1152, 68,
        "思考：如果 `m = 10^{5}` 而 `n` 只有 `500`，`memset(dp[cur], 0, (m+1)*sizeof(int))` 只清到 `m` 更快！",
        tone="amber", size=19.5,
    )
    _ftr(s, 34)


# =====================================================================
# Slide 32: 一维原地覆盖完整代码
# =====================================================================
def slide_32_roll1d_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 一维滚动代码", "01 背包一维版：倒序循环防重复选")

    add_code_box(
        s, 64, 148, 690, ROLL_1D_CODE,
        title="roll_1d.cpp (1-17)", hl_lines=[4, 12, 13, 14],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    _add_dual_cards(
        s, 780, 148, 436, 510, 18,
        ("1", "为什么倒序是对的？", [
            "更新 `dp[j]` 时需要读取 `dp[j - w[i]]`",
            "因为 `j` 从大到小走，左侧还没更新",
            "所以 `dp[j - w[i]]` 仍是上一层的值",
        ], "mint"),
        ("2", "改成正序会怎样？", [
            "`j` 从 `w[i]` 到 `m` 正序枚举",
            "左侧刚更新完，第 `i` 件会被**多次选用**",
            "那就是第 25 讲的**完全背包**！",
        ], "violet"),
    )
    _ftr(s, 35)


# =====================================================================
# Slide 33: 赛场内存估算实战
# =====================================================================
def slide_33_memory_calc(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 内存估算实战", "赛场必算：`5000 × 5000` 的 `ll` 直接超限！")

    add_table(
        s, 64, 154, 1152, 336,
        headers=["数组声明", "元素总数", "单格字节", "估算内存（`1 MB` 约 `10^{6} B`）"],
        rows=[
            ["`ll dp[5000][5000]`", "`2.5 × 10^{7}`", "`8 B`", "**约 `200 MB`（MLE!）**"],
            ["`int dp[5000][5000]`", "`2.5 × 10^{7}`", "`4 B`", "约 `100 MB`（紧绷）"],
            ["`bool take[5000][5000]`", "`2.5 × 10^{7}`", "`1 B`", "约 `25 MB`（安全）"],
            ["`ll dp[2][5005]`（滚动）", "`1.0 × 10^{4}`", "`8 B`", "**约 `80 KB`（省 2500 倍!）**"],
        ],
        col_widths=[320, 210, 180, 442],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "amber", "sky", "mint"],
    )

    add_callout(
        s, 64, 526, 1152, 114,
        "**赛前心算公式**：`总元素数 × 单元素字节 ÷ 10^{6}` 约等于 `MB 数`！\n常见比赛内存限制多为 **`128 MB` 或 `256 MB`**（部分题 `512 MB`），提交前 3 秒算完告别 MLE！",
        tone="mint", size=20.5,
    )
    _ftr(s, 36)


# =====================================================================
# Slide 34: 清空旧层与方案权衡
# =====================================================================
def slide_34_rolling_caveats(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 滚动两大权衡", "省下空间之前，想清楚这两件大事")

    add_card(s, 64, 154, 560, 356, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 88, 178, 512, "1", "滚动前务必清空新层", tone="amber", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 92, 238, 504, 240, [
        "`dp[cur]` 残留着**两轮前 `i - 2` 的数据**",
        "最大值 DP：每轮 **`memset(dp[cur], 0, ...)`**",
        "最小值 DP：每轮 **`memset(dp[cur], 0x3f, ...)`**",
        "如果每个 `j` 都显式赋值，也推荐顺手清",
    ], size=20.0, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.30)

    add_card(s, 656, 154, 560, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "2", "滚动后丢失历史行！", tone="pink", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 684, 238, 504, 240, [
        "过去每一行的 `dp[i - 1][j]` 已被覆盖",
        "**不能再直接用二维 `dp` 表倒推方案**",
        "既要省内存又要还原方案怎么办？",
        "答案：滚动 `dp[2][M]` + 存 **`bool take[N][M]`**",
    ], size=20.0, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.30)

    add_callout(
        s, 64, 540, 1152, 98,
        "**黄金折中**：`ll dp[2][5005]` 仅 `80 KB` + `bool take[5000][5000]` 仅 `25 MB`，\n既避免 `200 MB` MLE，又能完美还原具体选择！",
        tone="sky", size=20.5,
    )
    _ftr(s, 37)


# =====================================================================
# Slide 35: DP 优化方向全景地图 (进阶预告，建立直觉)
# =====================================================================
def slide_35_opt_panorama(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 优化方向全景", "进阶预告：从 `O(n^{2})` 再加速的 5 把钥匙")

    items = [
        ("1", "前缀和 / 差分优化", "转移是连续区间求和", "`O(n^{2}) -> O(n)`", "sky"),
        ("2", "单调队列优化", "定长滑动窗口取 `min/max`", "`O(nk) -> O(n)`", "mint"),
        ("3", "数据结构（BIT / 线段树）", "任意前缀或区间查询最值", "`O(n^{2}) -> O(n log n)`", "violet"),
        ("4", "矩阵快速幂", "线性常系数递推，`n <= 10^{18}`", "`O(n) -> O(k^{3} log n)`", "amber"),
        ("5", "斜率优化 / 四边形", "满足决策单调性的高阶题", "省去冗余决策枚举", "pink"),
    ]
    for idx, (num, title, sig, gain, tone) in enumerate(items):
        ry = 148 + idx * 96
        add_card(s, 64, ry, 1152, 82, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 86, ry + 20, 390, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_text(s, 496, ry + 20, 410, 42, f"触发信号：{sig}", size=19.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
        add_chip(s, 916, ry + 19, 276, 44, gain, tone=tone, size=17.5)

    add_text(s, 64, 634, 1152, 28, "零基础阶段只需记住“看到什么信号 -> 往哪个方向优化”，无需死背高阶证明！", size=18.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 38)


# =====================================================================
# Slide 39 (新增): DP 进阶优化全景路线图 (Stage 4-6)
# =====================================================================
def slide_39_dp_adv_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 进阶优化路线图", "DP 进阶优化全景：衔接 Stage 4–6 讲次")

    # 3 列阶段标题带 + 阶梯连接箭头（从左向右递进）
    col_specs = [
        (64, "Stage 4 · 提高破壁（31–50 讲）", "sky"),
        (462, "Stage 5 · 省选金奖（51–71 讲）", "violet"),
        (860, "Stage 6 · NOI/WF（72–92 讲）", "pink"),
    ]
    cw = 356
    for cx, title, tone in col_specs:
        tn = T.TONES[tone]
        add_rect(s, cx, 144, cw, 44, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=12)
        add_text(
            s, cx + 10, 144, cw - 20, 44, title,
            size=17.5, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
    # 阶段间大箭头
    add_arrow(s, 424, 166, 458, 166, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 822, 166, 856, 166, color=T.TONES["violet"]["strong"], width_px=3.0)

    # 先画 Col 2 -> Col 3 同家族直接优化箭头（Z 序底层）
    add_arrow(s, 820, 245, 858, 245, color=T.TONES["sky"]["strong"], width_px=2.8)
    add_arrow(s, 820, 341, 858, 341, color=T.TONES["pink"]["strong"], width_px=2.8)

    def _draw_node_card(x, y, w, h, lec, title, desc, tone):
        tn = T.TONES[tone]
        add_card(s, x, y, w, h, tone="white", radius=13, accent_left=tn["strong"], border_w=1.4)
        add_chip(s, x + 16, y + 10, 88, 26, lec, tone=tone, size=16.0)
        add_text(
            s, x + 112, y + 9, w - 126, 28, title,
            size=18.2, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, x + 16, y + 43, w - 30, h - 50, desc,
            size=16.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22,
        )

    # Col 1: Stage 4（状态建模进阶）
    c1_nodes = [
        ("第 43 讲", "轮廓线 & 状压进阶", "子集枚举 `3^{n}` 证明 · 逐行压成逐格\n插头直觉（衔接第 `82` 讲 SOS）", "sky", 206, 108),
        ("第 48 讲", "数位 DP 记忆化模板", "按位 DFS + `limit` 上界与前导零\n统计 `[L, R]` 区间数字性质", "amber", 330, 108),
        ("第 46 讲", "概率论与期望 DP", "期望线性性拆贡献（无需独立）\n概率多正推 · 期望多倒推", "slate", 454, 108),
    ]
    for lec, title, desc, tone, ny, nh in c1_nodes:
        _draw_node_card(64, ny, cw, nh, lec, title, desc, tone)

    # Col 2: Stage 5（决策与数据结构优化）
    c2_nodes = [
        ("第 64 讲", "BIT / 线段树 / 李超树", "承接第 `16` 讲 · 维护非单调斜率", "sky", 204, 82),
        ("第 62 讲", "斜率优化 (CHT)", "移项成 `y = kx + b` 维护凸壳", "violet", 300, 82),
        ("第 62 讲", "单调队列优化 DP", "承接第 `13` 讲 · 多重背包 `O(nW)`", "mint", 396, 82),
        ("第 62 讲", "决策单调性 / 四边形", "满足不等式 · 分治消去枚举", "amber", 492, 82),
    ]
    for lec, title, desc, tone, ny, nh in c2_nodes:
        _draw_node_card(462, ny, cw, nh, lec, title, desc, tone)

    # Col 3: Stage 6（高阶综合压轴武器）
    c3_nodes = [
        ("74–75 讲", "线段树合并优化", "动态开点合并加速树形 DP", "sky", 204, 82),
        ("79–80 讲", "WQS 二分 / Slope", "凸函数惩罚斜率 · 拐点可并堆", "pink", 300, 82),
        ("第 81 讲", "动态 DP (DDP)", "重链剖分 + 广义矩阵乘法", "violet", 396, 82),
        ("82–83 讲", "SOS & DP 套 DP", "高维前缀和 · 自动机压缩内层", "mint", 492, 82),
    ]
    for lec, title, desc, tone, ny, nh in c3_nodes:
        _draw_node_card(860, ny, cw, nh, lec, title, desc, tone)

    # 底部学习路径提示
    add_callout(
        s, 64, 594, 1152, 60,
        "前置锚点：先打牢 **第 `13` 讲单调队列**、**第 `16` 讲 BIT / 线段树** 与 **第 `27` 讲状压滚动**；后续 Stage 4 -> 5 -> 6 **按需解锁、绝不跳步**！",
        tone="sky", size=18.2,
    )
    _ftr(s, 39)


# =====================================================================
# Slide 40: 五大 DP 题型总复盘表
# =====================================================================
def slide_36_five_types_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 五大 DP 总复盘", "一表对比竞赛最常考的 5 大 DP 模型")

    add_table(
        s, 64, 152, 1152, 392,
        headers=["DP 类型", "状态维度特征", "高频优化手段", "代表经典题"],
        rows=[
            ["**线性 DP**", "`dp[i]` 按下标推进", "二分 / 前缀和 / `pre[]`", "LIS、LCS、最大子段和"],
            ["**背包 DP**", "`dp[i][j]` 前 `i` 件容量 `j`", "滚动数组 / `take` 倒推", "01 / 完全 / 多重背包"],
            ["**区间 DP**", "`dp[l][r]` 按长度扩张", "拆环为 `2n` / 记断点", "石子合并、能量项链"],
            ["**树形 DP**", "`dp[u][0/1]` DFS 后序", "换根两次 DFS / 树背包", "没有上司的舞会、重心"],
            ["**状压 DP**", "`dp[mask][u]` 压缩集合", "剪枝 / `char pre`", "最短哈密顿路径"],
        ],
        col_widths=[170, 326, 332, 324],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "amber", "violet", "pink"],
    )

    add_callout(
        s, 64, 574, 1152, 72,
        "读题第一反应：**看规模 -> 定类型 -> 写状态**，绝不瞎猜公式！",
        tone="sky", size=21,
    )
    _ftr(s, 40)


# =====================================================================
# Slide 37: 五大 DP 识别信号速查卡
# =====================================================================
def slide_37_dp_signals(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 审题识别信号", "题面出现这些词，第一时间想到对应 DP")

    signals = [
        ("1", "线性 DP", "子序列 / 子数组 / 结尾状态 / 编辑距离", "第 24 讲", "sky"),
        ("2", "背包 DP", "总重量 <= `m` / 价值最大 / 凑金额方案数", "第 25 讲", "mint"),
        ("3", "区间 DP", "合并相邻两堆 / 括号匹配 / 环形断链", "第 26 讲", "amber"),
        ("4", "树形 DP", "无环连通图 / 父子不能同选 / 子树贡献", "第 26 讲", "violet"),
        ("5", "状压 DP", "`n <= 20` / 不重不漏全访问 / 棋盘行状态", "第 27 讲", "pink"),
    ]
    for idx, (num, name, kw, lec, tone) in enumerate(signals):
        ry = 148 + idx * 98
        add_card(s, 64, ry, 1152, 82, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 86, ry + 20, 210, num, name, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, 316, ry + 20, 700, 42, kw, size=20.0, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)
        add_chip(s, 1028, ry + 19, 162, 44, lec, tone=tone, size=17.5)
    _ftr(s, 41)


# =====================================================================
# Slide 38: 从审题到 AC 完整检查清单
# =====================================================================
def slide_38_checklist(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 解题检查清单", "面对陌生 DP 题，按 4 步稳稳写出 AC")

    add_arrow(s, 306, 224, 356, 224, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 600, 224, 650, 224, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 894, 224, 944, 224, color=T.PRIMARY, width_px=3.0)

    add_flow_node(s, 64, 158, 240, 132, "1. 定义状态", "需要哪些维度\n才能决定未来？", tone="sky", title_size=23, sub_size=17.5)
    add_flow_node(s, 358, 158, 240, 132, "2. 写转移", "枚举最后一步\n从哪转移而来", tone="mint", title_size=23, sub_size=17.5)
    add_flow_node(s, 652, 158, 240, 132, "3. 初值顺序", "边界填 0 / INF\n前驱必须先算", tone="violet", title_size=23, sub_size=17.5)
    add_flow_node(s, 946, 158, 240, 132, "4. 优化核对", "算内存防 MLE\n手推最小样例", tone="amber", title_size=23, sub_size=17.5)

    add_card(s, 64, 326, 1152, 312, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 350, 1080, "√", "提交前 4 项必查清单", tone="mint", r=19, num_size=18, title_size=23.5)
    add_bullets(s, 94, 412, 1090, 206, [
        "**写不出转移？** 八成是状态少了一维（如忘了当前终点 `u` 或选/不选标记）",
        "**答案离奇偏小或溢出？** 检查最小值初值是否 `INF`，结果是否需开 **`ll`**",
        "**时间空间报警？** 先估算 `元素数 × 字节`，再看能否滚动或剪枝",
        "**交题前最后一步**：拿 **`n = 1, 2`** 与小样例在草稿纸完整手推一遍！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.30)
    _ftr(s, 42)


# =====================================================================
# Slide 39-41: 4 段式避坑指南 (6 张完整卡)
# =====================================================================
def slide_39_pitfalls1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑指南 (1/3)", "位运算最容易爆掉的两个隐形坑")

    _add_pitfall_card(
        s, 64, 156, 1152, 224,
        "1", "位运算优先级低于 `==` 和 `!=`",
        "误以为 `&` 比 `==`\n先计算，实际相反",
        "`if (mask & (1<<u) == 0)`\n先算 `(1<<u)==0` 得 `0`",
        "`if (((mask >> u) & 1) == 0)`\n或 `if (!(mask & (1 << u)))`",
        "判位必加括号\n优先右移 `& 1`",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 408, 1152, 224,
        "2", "`1 << n` 没开 `1LL` 或 `n` 过大",
        "`1` 默认 32 位 `int`\n左移 `>= 31` 未定义",
        "`int s = (1 << 35);`\n或 `n = 25` 开 `dp[1<<25]`",
        "需要 64 位写 `1LL << n`\n状压先确认 `n <= 20`",
        "超 30 用 `1LL`\n开数组算 `2^{n}`",
        tone="amber",
    )
    _ftr(s, 43)


def slide_40_pitfalls2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑指南 (2/3)", "滚动数组清层与字典序最小两大坑")

    _add_pitfall_card(
        s, 64, 156, 1152, 224,
        "3", "滚动数组漏清空新层 `dp[cur]`",
        "`cur ^= 1` 翻回旧行\n残留两轮前的数据",
        "翻行后直接用 `min`\n或 `+=` 累加旧值",
        "`memset(dp[cur], 0, ...)`\n求最小改填 `0x3f`",
        "翻行第一句\n先清当前层",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 408, 1152, 224,
        "4", "求字典序最小误用正序 DP 倒推",
        "倒推先决策大编号\n会挤掉更小编号解",
        "`i=1..n` 后倒推：\n`{1,2}` 被误判成 `3`",
        "倒序填表 `i=n..1`\n再正序 `i=1..n` 贪心",
        "最小字典序\n倒填正着选",
        tone="violet",
    )
    _ftr(s, 44)


def slide_41_pitfalls3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑指南 (3/3)", "初值设置与方案还原收尾坑")

    _add_pitfall_card(
        s, 64, 156, 1152, 224,
        "5", "最小值 DP 初值误留 `0`",
        "全局数组默认 `0`\n`min(0, 正数)` 永远 `0`",
        "没 `memset(dp, 0x3f)`\n答案恒输出 `0`",
        "`memset(dp, 0x3f, ...)`\n再单设 `dp[1][0] = 0`",
        "求最小先 INF\n只把起点归零",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 408, 1152, 224,
        "6", "倒推路径忘 `reverse` 或错用 `int`",
        "回溯顺终点往起点\n大数组类型太浪费",
        "直接打印得 `18 7 3 2`\n`int pre[1<<20][20]` 80M",
        "输出前 `reverse(...)`\n小编号改 `char pre`",
        "回溯必反转\n小值省字节",
        tone="sky",
    )
    _ftr(s, 45)


# =====================================================================
# Slide 42: 本讲知识小结
# =====================================================================
def slide_42_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 本讲小结", "第 27 讲四大核心口诀一页带走")

    cards = [
        ("1", "状压 DP", "`n <= 20` 用 `mask` 表示集合；\n`prev = mask ^ (1 << u)` 保序；\n`dp[1 << 20][20]` 约 `80 MB`。", "sky", 64, 154),
        ("2", "方案还原", "线性/状压记 `pre[]` 回溯反转；\n01 背包可倒推二维 `dp` 表；\n字典序最小用倒序 DP + 正序选。", "mint", 656, 154),
        ("3", "滚动数组", "只依赖 `i - 1` 就留 `dp[2][M]`；\n翻行先清零，注意防丢历史行；\n开数组前心算 `元素数 × 字节`。", "violet", 64, 356),
        ("4", "五大 DP 复盘", "线性 / 背包 / 区间 / 树形 / 状压；\n审题看规模定维度再写方程；\n交题前手推 `n = 1, 2` 小样例。", "amber", 656, 356),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 178, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 20, 514, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 76, y + 72, 460, 92, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.34)

    add_callout(
        s, 64, 566, 1152, 78,
        "恭喜 **模块六（动态规划专题）** 圆满收官！下一讲（第 28 讲）：**基础数论（素数筛 / GCD / 同余）**",
        tone="mint", size=20.5,
    )
    _ftr(s, 46)


# =====================================================================
# Slide 43: 分层综合题单
# =====================================================================
def slide_43_practice(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 综合题单", "课后分层训练：从模板巩固到综合应用")

    add_table(
        s, 64, 154, 1152, 376,
        headers=["难度层", "题号", "题目名称", "核心训练目标"],
        rows=[
            ["模板必做", "AcWing 91", "最短 Hamilton 路径", "状压 DP 标准写法与剪枝"],
            ["基础还原", "LC 300 改编", "最长上升子序列输出", "`pre[]` 回溯 + `reverse` 输出"],
            ["背包还原", "P1048 改编", "采药输出最小字典序", "倒序 DP + 正序贪心"],
            ["空间压缩", "P1048 / P1616", "01 / 完全背包", "对比 `dp[2][M]` 与一维方向"],
            ["状压进阶", "P1433 / P1896", "吃奶酪 / 互不侵犯", "实数距离与棋盘行状压"],
        ],
        col_widths=[160, 210, 326, 456],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "sky", "violet", "amber", "pink"],
    )

    add_callout(
        s, 64, 562, 1152, 82,
        "刷题建议：先把 **AcWing 91** 与 **背包输出最小字典序** 独立盲敲 AC，\n再挑战 **P1433** 与 **P1896**，感受状态压缩从图论到棋盘的迁移！",
        tone="sky", size=20.0,
    )
    _ftr(s, 47)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_bitmask_intro,
        slide_04_bit_ops,
        slide_05_subsets_and_scale,
        slide_06_subset_enum_diagram,
        slide_06_bit_quiz,
        slide_07_hamilton_intro,
        slide_08_hamilton_eq,
        slide_09_graph_4node,
        slide_10_trace_part1,
        slide_11_trace_part2,
        slide_12_hamilton_cost,
        slide_13_hamilton_code1,
        slide_14_hamilton_code2,
        slide_15_hamilton_code3,
        slide_16_path_overview,
        slide_17_lis_pre_visual,
        slide_18_lis_code1,
        slide_19_lis_code2,
        slide_20_knap_grid,
        slide_21_knap_steps,
        slide_22_knap_code1,
        slide_23_knap_code2,
        slide_24_lex_idea,
        slide_26_lex_trace_compare,
        slide_25_lex_code1,
        slide_26_lex_code2,
        slide_27_hamilton_pre_tip,
        slide_28_rolling_intuition,
        slide_31_rolling_pingpong_diagram,
        slide_29_rolling_compare,
        slide_30_roll2_code1,
        slide_31_roll2_code2,
        slide_32_roll1d_code,
        slide_33_memory_calc,
        slide_34_rolling_caveats,
        slide_35_opt_panorama,
        slide_39_dp_adv_roadmap,
        slide_36_five_types_table,
        slide_37_dp_signals,
        slide_38_checklist,
        slide_39_pitfalls1,
        slide_40_pitfalls2,
        slide_41_pitfalls3,
        slide_42_summary,
        slide_43_practice,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL}, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
