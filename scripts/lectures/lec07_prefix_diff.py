"""生成第 7 讲 PPTX：前缀和与差分（CinnamoFan 天空浅蓝白主题，20 页）."""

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
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 7 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "07-前缀和与差分.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P8218_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "ll s[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll x;",
    "        cin >> x;",
    "        s[i] = s[i - 1] + x;",
    "    }",
    "    cin >> m;",
    "    while (m--)",
    "    {",
    "        int l, r;",
    "        cin >> l >> r;",
    "        cout << s[r] - s[l - 1] << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

P2004_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "typedef long long ll;",
    "ll s[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    int n, m, c;",
    "    cin >> n >> m >> c;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "        {",
    "            ll x;",
    "            cin >> x;",
    "            s[i][j] = s[i - 1][j] + s[i][j - 1]",
    "                      - s[i - 1][j - 1] + x;",
    "        }",
    "    ll best = -4000000000000000000LL;",
    "    int ax = 1, ay = 1;",
    "    for (int i = c; i <= n; i++)",
    "        for (int j = c; j <= m; j++)",
    "        {",
    "            ll sum = s[i][j] - s[i - c][j]",
    "                     - s[i][j - c] + s[i - c][j - c];",
    "            if (sum > best)",
    "            {",
    "                best = sum;",
    "                ax = i - c + 1;",
    "                ay = j - c + 1;",
    "            }",
    "        }",
    "    cout << ax << ' ' << ay << '\\n';",
    "    return 0;",
    "}",
]

P2367_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5000000",
    "using namespace std;",
    "int b[Maxn + 5];",
    "int main()",
    "{",
    "    int n, p;",
    "    scanf(\"%d%d\", &n, &p);",
    "    int prev = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int x;",
    "        scanf(\"%d\", &x);",
    "        b[i] = x - prev;",
    "        prev = x;",
    "    }",
    "    while (p--)",
    "    {",
    "        int l, r, v;",
    "        scanf(\"%d%d%d\", &l, &r, &v);",
    "        b[l] += v;",
    "        b[r + 1] -= v;",
    "    }",
    "    int ans = 1e9, cur = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cur += b[i];",
    "        if (cur < ans)",
    "            ans = cur;",
    "    }",
    "    printf(\"%d\\n\", ans);",
    "    return 0;",
    "}",
]

P3397_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "int d[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    while (m--)",
    "    {",
    "        int x1, y1, x2, y2;",
    "        cin >> x1 >> y1 >> x2 >> y2;",
    "        d[x1][y1]++;",
    "        d[x1][y2 + 1]--;",
    "        d[x2 + 1][y1]--;",
    "        d[x2 + 1][y2 + 1]++;",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        for (int j = 1; j <= n; j++)",
    "        {",
    "            d[i][j] += d[i - 1][j] + d[i][j - 1]",
    "                       - d[i - 1][j - 1];",
    "            cout << d[i][j] << (j == n ? '\\n' : ' ');",
    "        }",
    "    }",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 07 讲", tone="sky", size=15)

    add_text(
        s, 72, 208, 660, 134,
        "前缀和与\n差分数组",
        size=52, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 366, 620, 34,
        "Prefix Sums & Difference Arrays",
        size=20, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 64,
        "一对互为“逆运算”的区间神器：前缀和让区间求和变 `O(1)`，\n差分让区间加减变 `O(1)`，一维二维一套通吃。",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.55,
    )

    add_chip(s, 72, 536, 152, 38, "一维 / 二维前缀和", tone="sky", size=14.5)
    add_chip(s, 238, 536, 156, 38, "一维 / 二维差分", tone="mint", size=14.5)
    add_chip(s, 408, 536, 158, 38, "容斥原理图解", tone="violet", size=14.5)

    add_text(
        s, 72, 642, 600, 30,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=15, color=T.TEXT_MUTED,
    )

    # 右侧预览卡：原数组 a[] vs 前缀和 s[]
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 774, 210, 406, 24, "原数组 `a[1..5]`（区间 `[2, 4]` 求和 = `7`）", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 264, ["3", "1", "4", "2", "5"],
        cell_w=64, cell_h=44, gap=10,
        indices=["1", "2", "3", "4", "5"],
        tones=["white", "sky", "sky", "sky", "white"], size=19,
        center_in=(742, 470),
    )
    add_text(s, 774, 322, 406, 24, "前缀和 `s[1..5]`：`s[4] - s[1] = 10 - 3 = 7`", size=15, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 356, ["3", "4", "8", "10", "15"],
        cell_w=64, cell_h=44, gap=10,
        tones=["amber", "white", "white", "mint", "white"], size=18,
        center_in=(742, 470),
    )

    add_rect(s, 782, 422, 390, 68, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 796, 430, 362, 52, "差分逆操作：区间 `[l, r] += v`\n只需 `b[l] += v; b[r + 1] -= v;`！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_chip(s, 784, 514, 386, 38, "洛谷：P8218 · P2004 · P2367 · P3397", tone="amber", size=14.2)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "一维前缀和（P8218）", "预处理 `s[i] = s[i-1] + a[i]`，\n任意 `[l, r]` 区间和 `O(1)` 秒答。", "sky", 64, 158),
        ("02", "二维前缀和（P2004）", "看懂容斥加减矩形图解，\n`O(1)` 求出任意子矩阵之和。", "violet", 656, 158),
        ("03", "一维差分（P2367）", "把批量区间加减压成端点 `+v / -v`，\n最后一遍前缀和还原全数组。", "mint", 64, 348),
        ("04", "二维差分（P3397）", "用 4 个角点操控整个子矩阵修改，\n分清四大模型的适用边界。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(
        s, 64, 550, 1152, 72,
        "核心铁律：**这一讲全部从 `1` 号下标开始存（1-indexed）！** 令第 0 行/列自然为 0，永远不会越界。",
        tone="sky", size=18,
    )
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_motivation(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 为什么学它", "暴力每次扫区间？`n, m ≤ 10^5` 直接 TLE！")

    add_card(s, 64, 164, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 192, 500, 30, "朴素暴力查询", size=21, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 94, 240, 500,
        [
            "while (m--)",
            "{",
            "    int sum = 0;",
            "    for (int i = l; i <= r; i++)",
            "        sum += a[i];",
            "}",
        ],
        title="slow_sum.cpp", hl_lines=[4, 5],
        size_px=15.0, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )
    add_text(s, 94, 424, 500, 26, "`O(n × m) = 10^{10}` 次运算 → 严重超时！", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 164, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 192, 500, 30, "前缀和预处理（空间换时间）", size=21, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 240, 500,
        [
            "for (int i = 1; i <= n; i++)",
            "    s[i] = s[i - 1] + a[i];",
            "while (m--)",
            "    cout << s[r] - s[l - 1] << '\\n';",
        ],
        title="prefix_sum.cpp", hl_lines=[2, 4],
        size_px=15.0, line_h_px=28.0, head_h=28, pad_y=14, show_ln=False,
    )
    add_text(s, 686, 424, 500, 26, "`O(n + m) = 2 × 10^5` 次运算 → **快 5 万倍！**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 492, 1152, 128,
        "生活类比：你每天查“第 5 页到第 20 页一共有多少字”。\n"
        "与其每次一页一页重数，不如提前记好“从第 1 页到第 `i` 页累计有多少字”，以后只需**做一次减法**！",
        tone="sky", size=18,
    )
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_prefix_1d(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 一维前缀和", "手推 `a = [3, 1, 4, 2, 5]`：为什么要多留一格 `s[0] = 0`？")

    add_card(s, 64, 158, 1152, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 110, 212, 170, 44, "原数组 `a[]`", size=17, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 210, ["0", "3", "1", "4", "2", "5"],
        cell_w=104, cell_h=50, gap=14,
        indices=["i=0", "i=1", "i=2", "i=3", "i=4", "i=5"],
        tones=["slate", "white", "sky", "sky", "sky", "white"], size=21,
        center_in=(300, 820),
    )

    add_text(s, 110, 304, 170, 44, "前缀和 `s[]`", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 302, ["0", "3", "4", "8", "10", "15"],
        cell_w=104, cell_h=50, gap=14,
        tones=["slate", "amber", "white", "white", "mint", "white"], size=21,
        center_in=(300, 820),
    )

    add_text(
        s, 96, 378, 1088, 52,
        "查询区间 **`[2, 4]`**（元素 `1 + 4 + 2 = 7`）：直接算 **`s[4] - s[1] = 10 - 3 = 7`**！\n"
        "查询区间 **`[1, 3]`**（元素 `3 + 1 + 4 = 8`）：直接算 **`s[3] - s[0] = 8 - 0 = 8`**（无需特判 `l == 1`！）",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5,
    )

    add_code_box(
        s, 64, 476, 560,
        [
            "s[0] = 0;",
            "for (int i = 1; i <= n; i++)",
            "    s[i] = s[i - 1] + a[i]; // O(n) 预处理",
        ],
        title="prefix_1d_build.cpp", hl_lines=[3],
        size_px=14.6, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_code_box(
        s, 656, 476, 560,
        [
            "// 查询区间 [l, r] 之和（O(1)）",
            "ll ans = s[r] - s[l - 1];",
            "// 切记是 l - 1，不是 l！",
        ],
        title="prefix_1d_query.cpp", hl_lines=[2],
        size_px=14.6, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_p8218_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 例题 1 代码", "洛谷 P8218：求区间和 完整 C++17 代码")

    add_code_box(
        s, 64, 152, 660, P8218_CODE,
        title="p8218_prefix.cpp", hl_lines=[5, 14, 21],
        size_px=13.8, line_h_px=18.8, head_h=28, pad_y=8,
    )

    add_card(s, 754, 152, 462, 224, tone="amber", radius=16)
    add_text(s, 784, 178, 402, 28, "为什么要开 `long long s[]`？", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 784, 220, 402, 138, [
        "`n = 10^5`，即使每个数只有 `10^5`，",
        "总和也会高达 **`10^{10}`**，直接爆 `int`！",
        "前缀和数组无脑开 `ll` 最保险。",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 754, 398, 462, 224, tone="mint", radius=16)
    add_text(s, 784, 424, 402, 28, "样例 & 省数组小技巧", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 784, 466, 402, 138, [
        "样例：`a = [4, 3, 2, 1]` → 查 `[1, 4]` 得 **`10`**，查 `[2, 3]` 得 **`5`**。",
        "若后续不需要原数组 `a[]`，边读入 `x` 边累加 `s[i]` 更省内存！",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_prefix_2d_build(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 二维前缀和构造", "容斥原理图解：把 `(1, 1)` 到 `(i, j)` 的矩形加起来")

    # 左侧：网格可视化
    add_card(s, 64, 158, 520, 464, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 180, 464, 28, "左上角重合块被加了两次，必须减掉一次！", size=16.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 140, 232,
        [
            ["交", "交", "上", ""],
            ["交", "交", "上", ""],
            ["左", "左", "新", ""],
            ["", "", "", ""],
        ],
        cell_size=68, gap=6,
        highlights={
            (0, 0): "pink", (0, 1): "pink", (1, 0): "pink", (1, 1): "pink",
            (0, 2): "sky", (1, 2): "sky",
            (2, 0): "mint", (2, 1): "mint",
            (2, 2): "amber",
        },
        row_labels=["1", "2", "i", ""],
        col_labels=["1", "2", "j", ""],
        font_size=18,
    )
    add_text(s, 92, 558, 464, 44, "粉色“交” = `s[i-1][j-1]`  |  橙色“新” = `a[i][j]`", size=15.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：构造公式与步骤拆解
    add_card(s, 616, 158, 600, 464, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 648, 188, 536, 30, "构造公式（一定要背得滚瓜烂熟！）", size=20, color=T.PRIMARY_DARK, bold=True)
    add_rect(s, 648, 236, 536, 68, fill=T.SKY_TINT, border=T.PRIMARY, border_w=1.6, radius=12)
    add_text(
        s, 658, 240, 516, 60,
        "s[i][j] = s[i-1][j] + s[i][j-1] - s[i-1][j-1] + a[i][j]",
        size=15.2, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
    )

    add_bullets(s, 648, 332, 536, 260, [
        "**`s[i-1][j]`** = 蓝色“上” + 粉色“交”（上方大矩形）。",
        "**`s[i][j-1]`** = 绿色“左” + 粉色“交”（左方大矩形）。",
        "两块相加时，粉色“交”被算了 **2 次**，所以 **`- s[i-1][j-1]`**。",
        "最后加上当前格子自己 **`+ a[i][j]`**！",
        "1-indexed 下，第 0 行与第 0 列自动全是 `0`，不用特判边界。",
    ], size=16.5, space_after=12)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_prefix_2d_query(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 二维前缀和查询", "任意子矩阵 `(x1, y1)` 到 `(x2, y2)`：减两块补一角")

    # 左侧：3x3 数值矩阵手算
    add_card(s, 64, 158, 520, 464, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 464, 28, "目标子矩阵：`(2, 2)` 到 `(3, 3)`（蓝色部分）", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 174, 234,
        [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"],
        ],
        cell_size=76, gap=8,
        highlights={
            (0, 0): "pink", (0, 1): "amber", (0, 2): "amber",
            (1, 0): "violet", (2, 0): "violet",
            (1, 1): "sky", (1, 2): "sky", (2, 1): "sky", (2, 2): "sky",
        },
        row_labels=["1", "2", "3"],
        col_labels=["1", "2", "3"],
        font_size=22,
    )
    add_text(s, 92, 522, 464, 72, "手算验证：总和 `45` - 上块 `6` - 左块 `12` + 角 `1`\n= **`28`**  （检查：`5 + 6 + 8 + 9 = 28` （正确））", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.52)

    # 右侧：查询公式
    add_card(s, 616, 158, 600, 464, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 648, 188, 536, 30, "查询公式（切记左上角是 `x1 - 1, y1 - 1`！）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_rect(s, 648, 238, 536, 82, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.6, radius=12)
    add_text(
        s, 660, 244, 512, 70,
        "s[x2][y2] - s[x1-1][y2]\n- s[x2][y1-1] + s[x1-1][y1-1]",
        size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35, latin_family=T.F_CODE,
    )

    add_bullets(s, 648, 348, 536, 244, [
        "**`s[x2][y2]`**：整块从 `(1, 1)` 到 `(x2, y2)`。",
        "**`- s[x1-1][y2]`**：裁掉目标上方多余的橙色块。",
        "**`- s[x2][y1-1]`**：裁掉目标左方多余的紫色块。",
        "**`+ s[x1-1][y1-1]`**：粉色角被减了 **2 次**，加回来！",
        "查询复杂度：**`O(1)`**（预处理 `O(n × m)`）。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p2004_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 2 转化", "洛谷 P2004：领地选择（二维前缀和经典）")

    add_card(s, 64, 160, 560, 286, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目描述（`n, m ≤ 1000`）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 200, [
        "给定 `n × m` 的整数网格（**数值可能是负数！**）。",
        "选出一个 **`c × c` 的正方形区域**，使区域内数值总和最大。",
        "输出这个最佳正方形的**左上角坐标 `(x, y)`**。",
    ], size=17, space_after=14)

    add_card(s, 656, 160, 560, 286, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "怎么转化成二维前缀和？", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 228, 504, 200, [
        "暴力枚举正方形再逐格求和：`O(n m c^2) ≈ 10^{12}` 超时！",
        "改用二维前缀和后，枚举**右下角 `(i, j)`**（`i ≥ c, j ≥ c`）：",
        "对应左上角是 `(i - c + 1, j - c + 1)`，`O(1)` 算和！",
        "总复杂度降到 **`O(n × m) ≈ 10^6`**，瞬间 AC！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(
        s, 64, 484, 1152, 130,
        "头号陷阱：**地图里全是负数怎么办？**\n"
        "如果把最大值初值设成 `best = 0`，全负数地图里一个正方形也不会更新，输出错坐标！\n"
        "务必初始化 **`ll best = -4000000000000000000LL;`**（即 `-4 × 10^{18}`）！",
        tone="pink", size=17.5,
    )
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_p2004_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 2 代码", "P2004 完整 C++17 代码")

    add_code_box(
        s, 64, 150, 568, P2004_CODE[:17],
        title="p2004_build.cpp", hl_lines=[5, 15, 16],
        size_px=13.5, line_h_px=21.2, head_h=28, pad_y=10,
    )
    add_code_box(
        s, 652, 150, 564, P2004_CODE[17:],
        title="p2004_query.cpp", hl_lines=[1, 6, 7, 11, 12],
        size_px=13.5, line_h_px=21.2, head_h=28, pad_y=10, start_ln=18,
    )

    add_callout(
        s, 64, 578, 1152, 62,
        "小核对：`x1 = i - c + 1` → 代入公式的 `x1 - 1` 正好就是 **`i - c`**！所以公式写成 `s[i][j] - s[i-c][j] - s[i][j-c] + s[i-c][j-c]`。",
        tone="sky", size=16.5,
    )
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_diff_1d_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 一维差分直觉", "差分是前缀和的“逆运算”：相邻两数作差！")

    add_card(s, 64, 158, 1152, 266, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 180, 1088, 28, "定义：`b[i] = a[i] - a[i - 1]`（默认 `a[0] = 0`），反过来对 `b` 求前缀和就还原 `a`！", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 110, 248, 170, 44, "原数组 `a[]`", size=17, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 246, ["0", "3", "4", "8", "10", "15"],
        cell_w=104, cell_h=48, gap=14,
        indices=["0", "1", "2", "3", "4", "5"],
        tones=["slate", "sky", "sky", "sky", "sky", "sky"], size=21,
        center_in=(300, 820),
    )

    add_text(s, 110, 336, 170, 44, "差分数组 `b[]`", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 334, ["0", "3", "1", "4", "2", "5"],
        cell_w=104, cell_h=48, gap=14,
        tones=["slate", "mint", "mint", "mint", "mint", "mint"], size=21,
        center_in=(300, 820),
    )
    add_text(s, 96, 392, 1088, 22, "发现了吗？**`b` 的前缀和 = `a`，`a` 的前缀和 = `s`** —— 它们是一对互逆的搭档！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 64, 456, 560, 170, tone="sky", radius=16)
    add_text(s, 94, 480, 500, 28, "前缀和擅长什么？", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 520, 500, 88, [
        "**数组不变**，频繁做**区间求和**查询。",
        "预处理 `O(n)`，每次查询 `O(1)`。",
    ], size=16.5, space_after=10)

    add_card(s, 656, 456, 560, 170, tone="mint", radius=16)
    add_text(s, 686, 480, 500, 28, "差分擅长什么？", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 520, 500, 88, [
        "频繁做**批量区间加减**，最后统一查结果。",
        "每次修改 `O(1)`，最后还原 `O(n)`！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_diff_1d_op(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 一维差分核心", "区间 `[l, r]` 全部加 `v`，为什么只改两格就够？")

    add_card(s, 64, 158, 1152, 314, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 180, 1088, 28, "假设要把 **`[2, 4]`** 每个数都 **`+5`**：只做 **`b[2] += 5;`** 和 **`b[5] -= 5;`**！", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 96, 248, 190, 44, "对 `b` 的改动", size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 246, ["0", "+5", "0", "0", "-5", "0"],
        cell_w=104, cell_h=48, gap=14,
        indices=["i=1", "l=2", "i=3", "r=4", "r+1=5", "i=6"],
        tones=["white", "mint", "white", "white", "pink", "white"], size=20,
        center_in=(300, 820),
    )

    add_text(s, 96, 332, 190, 44, "前缀和还原增量", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 330, ["0", "+5", "+5", "+5", "0", "0"],
        cell_w=104, cell_h=48, gap=14,
        tones=["white", "sky", "sky", "sky", "white", "white"], size=20,
        center_in=(300, 820),
    )

    add_text(
        s, 96, 398, 1088, 56,
        "• 从 `l = 2` 开始，前缀和一路携带 `+5` 往右传播（2、3、4 全部 `+5`）\n"
        "• 一跨过 `r` 到达 **`r + 1 = 5`**，碰上 **`-5`** 刚好抵消归零（5、6 毫发无伤）！",
        size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5,
    )

    add_code_box(
        s, 64, 496, 560,
        [
            "b[l] += v;      // 从 l 起全部 +v",
            "b[r + 1] -= v;  // 到 r+1 处抵消归零",
        ],
        title="diff_1d_add.cpp (O(1) 修改)", hl_lines=[1, 2],
        size_px=14.8, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_callout(
        s, 656, 496, 560, 118,
        "越界防坑：当 `r = n` 时会访问 **`b[n + 1]`**！\n"
        "所以差分数组至少开 **`b[Maxn + 5]`**，绝别卡死开 `b[n]`！",
        tone="amber", size=16.5,
    )
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p2367_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 3 代码", "洛谷 P2367：语文成绩（`n ≤ 5 × 10^6`）完整代码")

    add_code_box(
        s, 64, 150, 560, P2367_CODE[:16],
        title="p2367_build.cpp", hl_lines=[2, 4, 14],
        size_px=13.8, line_h_px=21.8, head_h=28, pad_y=10,
    )
    add_code_box(
        s, 648, 150, 568, P2367_CODE[16:],
        title="p2367_op_ans.cpp", hl_lines=[5, 6, 11],
        size_px=13.8, line_h_px=20.6, head_h=28, pad_y=10, start_ln=17,
    )

    add_callout(
        s, 64, 576, 1152, 62,
        "数据规模 `n = 5 × 10^6`：① **必须用 `scanf / printf`** 防止读入超时；② 边读边作差只开 1 个 `b[]` 数组（仅占 20 MB）！",
        tone="mint", size=16.5,
    )
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_diff_2d(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 二维差分核心", "4 个角点操控整个矩形：`(x1, y1)` 到 `(x2, y2)` 全部 `+v`")

    # 左侧：角点示意图
    add_card(s, 64, 158, 520, 464, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 180, 464, 28, "目标矩形 `(2, 2) ~ (3, 3)` 全部 `+v`", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 140, 232,
        [
            ["", "", "", ""],
            ["", "+v", "", "-v"],
            ["", "", "", ""],
            ["", "-v", "", "+v"],
        ],
        cell_size=68, gap=6,
        highlights={
            (1, 1): "mint", (1, 2): "sky", (2, 1): "sky", (2, 2): "sky",
            (1, 3): "pink", (3, 1): "pink", (3, 3): "amber",
        },
        row_labels=["1", "2", "3", "4"],
        col_labels=["1", "2", "3", "4"],
        font_size=18,
    )
    add_text(s, 84, 558, 480, 42, "二维前缀和后：仅蓝色 2×2 为 `+v`，其余全抵消！", size=14.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：4 行公式
    add_card(s, 616, 158, 600, 464, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 648, 188, 536, 30, "二维差分修改固定 4 行（记住符号口诀！）", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_code_box(
        s, 648, 240, 536,
        [
            "d[x1][y1]         += v;   // 左上角开启",
            "d[x1][y2 + 1]     -= v;   // 右上外侧截断",
            "d[x2 + 1][y1]     -= v;   // 左下外侧截断",
            "d[x2 + 1][y2 + 1] += v;   // 右下角补回",
        ],
        title="diff_2d_add.cpp", hl_lines=[1, 4],
        size_px=14.5, line_h_px=28.0, head_h=30, pad_y=12, show_ln=False,
    )
    add_bullets(s, 648, 426, 536, 168, [
        "口诀：**左上 `x1, y1` 加，右上/左下 `+1` 减，右下双 `+1` 加回！**",
        "每次修改矩阵只需 **4 次赋值 `O(1)`**，与矩形面积无关！",
        "与 `m` 次修改相比，总复杂度仅 **`O(m + n^2)`**。",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=12)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_diff_2d_restore(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 二维差分还原", "全部修改打完标记后，做一遍“二维前缀和”原地还原！")

    add_card(s, 64, 162, 1152, 232, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 184, 1088, 28, "验证上页：只修改 4 个角点 `(2,2)+1, (2,4)-1, (4,2)-1, (4,4)+1`，逐格算前缀和", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 左边 d，中间箭头，右边还原矩阵（围绕画布中心 x=640 严格对称）
    add_grid(
        s, 312, 224,
        [
            ["0", "0", "0", "0"],
            ["0", "1", "0", "-1"],
            ["0", "0", "0", "0"],
            ["0", "-1", "0", "1"],
        ],
        cell_size=38, gap=5,
        highlights={(1, 1): "mint", (1, 3): "pink", (3, 1): "pink", (3, 3): "amber"},
        font_size=14,
    )
    add_arrow(s, 540, 308, 740, 308, color=T.PRIMARY, width_px=3.0)
    add_text(s, 540, 268, 200, 28, "二维前缀和还原", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 801, 224,
        [
            ["0", "0", "0", "0"],
            ["0", "1", "1", "0"],
            ["0", "1", "1", "0"],
            ["0", "0", "0", "0"],
        ],
        cell_size=38, gap=5,
        highlights={(1, 1): "sky", (1, 2): "sky", (2, 1): "sky", (2, 2): "sky"},
        font_size=14.5,
    )

    add_card(s, 64, 424, 1152, 200, tone="mint", radius=16)
    add_text(s, 96, 446, 1088, 28, "神奇的原地还原代码（只需 2 行！）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 96, 486, 1088,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 1; j <= n; j++)",
            "        d[i][j] += d[i - 1][j] + d[i][j - 1] - d[i - 1][j - 1];   // d[i][j] 就是最终值！",
        ],
        title="restore_2d.cpp", hl_lines=[3],
        size_px=15.0, line_h_px=24.0, head_h=28, pad_y=10, show_ln=False,
    )
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_p3397_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 4 代码", "洛谷 P3397：地毯（铺 `m` 张矩形，求每格覆盖次数）")

    add_code_box(
        s, 64, 152, 710, P3397_CODE,
        title="p3397_carpet.cpp", hl_lines=[13, 14, 15, 16, 22, 23],
        size_px=13.5, line_h_px=16.8, head_h=26, pad_y=8,
    )

    add_card(s, 800, 152, 416, 214, tone="sky", radius=16)
    add_text(s, 828, 178, 360, 28, "为什么适合二维差分？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 828, 216, 360, 128,
        "每铺一张地毯，相当于给\n`(x1, y1) ~ (x2, y2)` 整块 **`+1`**！\n"
        "所有地毯铺完后统一输出一次，\n是标准的“先批量改，后一次查”！",
        size=15.5, color=T.TEXT, line_spacing=1.48,
    )

    add_card(s, 800, 388, 416, 238, tone="amber", radius=16)
    add_text(s, 828, 414, 360, 28, "样例验算", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 828, 456, 360, 148,
        "输入：`n = 2, m = 2`\n"
        "地毯 1：`(1, 1) ~ (2, 2)`\n"
        "地毯 2：`(1, 2) ~ (2, 2)`\n"
        "输出：\n`1 2`\n`1 2`",
        size=15.5, color=T.TEXT, line_spacing=1.34,
    )
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 全景对照表", "前缀和 vs 差分：四大模型一眼选对")

    add_table(
        s, 64, 162, 1152, 360,
        headers=["模型", "擅长操作", "预处理 / 修改", "查询复杂度", "代表例题"],
        rows=[
            ["一维前缀和", "静态区间求和", "预处理 `O(n)`", "**`O(1)`**", "P8218 求区间和"],
            ["二维前缀和", "静态子矩阵求和", "预处理 `O(nm)`", "**`O(1)`**", "P2004 领地选择"],
            ["一维差分", "批量区间加减", "单次修改 **`O(1)`**", "还原 `O(n)`", "P2367 语文成绩"],
            ["二维差分", "批量子矩阵加减", "单次修改 **`O(1)`**", "还原 `O(nm)`", "P3397 地毯"],
        ],
        col_widths=[190, 230, 250, 220, 262],
        header_size=16.5, cell_size=16,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint", "amber"],
    )

    add_callout(
        s, 64, 552, 1152, 78,
        "局限提示：前缀和与差分只适合**“离线静态”**（改和查不穿插）。\n"
        "如果题目一边改一边问区间和 → 就要请出第 16 讲的**树状数组 & 线段树**（每次都是 `O(log n)`）！",
        tone="violet", size=17,
    )
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_init_and_combo(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实用技巧与串联", "差分初始化 & 差分串联前缀和（离线批量查改）")

    add_card(s, 64, 158, 560, 272, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 182, 504, 28, "技巧 A：原数组非零时的两种初始化", size=19, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 224, 504,
        [
            "// 法 1（一维）：b[i] = a[i] - a[i - 1];",
            "// 法 2（二维通用）：把单格当区间修改！",
            "void add(int l, int r, int v)",
            "{",
            "    b[l] += v; b[r + 1] -= v;",
            "}",
            "// 初始化直接调用：add(i, i, a[i]);",
        ],
        title="init_diff.cpp", hl_lines=[7],
        size_px=14.0, line_h_px=20.0, head_h=26, pad_y=8, show_ln=False,
    )

    add_card(s, 656, 158, 560, 272, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 28, "技巧 B：先 `m` 次区间加，再 `q` 次求和！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 224, 504,
        [
            "// 1. 差分批量修改 O(m)",
            "b[l] += v; b[r + 1] -= v;",
            "// 2. 一遍前缀和还原原数组 O(n)",
            "for (int i = 1; i <= n; i++) a[i] = a[i - 1] + b[i];",
            "// 3. 再做一遍前缀和查区间和 O(n + q)",
            "for (int i = 1; i <= n; i++) s[i] = s[i - 1] + a[i];",
            "ll ans = s[r] - s[l - 1];",
        ],
        title="diff_then_prefix.cpp", hl_lines=[4, 6, 7],
        size_px=14.0, line_h_px=20.0, head_h=26, pad_y=8, show_ln=False,
    )

    add_card(s, 64, 456, 1152, 168, tone="sky", radius=16)
    add_text(s, 96, 480, 1088, 28, "三步流水线总复杂度：`O(m + n + q)`！", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    boxes = [
        ("第 1 步", "差分批量打标记", "O(m)", "mint", 134),
        ("第 2 步", "1 次前缀和还原 a[]", "O(n)", "sky", 480),
        ("第 3 步", "再 1 次前缀和答 s[]", "O(n + q)", "violet", 826),
    ]
    for tag, title, comp, tone, x in boxes:
        add_rect(s, x, 520, 320, 84, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=12)
        add_text(s, x + 12, 528, 296, 30, f"{tag}：{title}", size=15.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 12, 560, 296, 32, comp, size=16, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_arrow(s, 458, 562, 476, 562, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, 804, 562, 822, 562, color=T.PRIMARY, width_px=2.4)
    add_footer(s, 17, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "前缀和与差分最常见的 6 个低级 Bug")

    pitfalls = [
        ("1", "用 0-indexed 导致越界", "查询 `s[r] - s[l - 1]` 在 `l = 0` 时变成 `s[-1]` RE！务必统一 **1-indexed**。", "pink"),
        ("2", "查询错写成 `s[r] - s[l]`", "少算了左端点 `a[l]`！正确公式永远是 **`s[r] - s[l - 1]`**。", "amber"),
        ("3", "差分数组没多留 `+ 5`", "`b[r + 1]` 和 `d[x2 + 1][y2 + 1]` 在贴边时会写越界！务必开到 `Maxn + 5`。", "pink"),
        ("4", "二维容斥符号写反", "构造和查询都是“**大块减两旁，加回左上角**”——最容易把最后一个 `+` 写成 `-`！", "amber"),
        ("5", "P2004 最大值初值设 `0`", "矩阵全为负数时会输出错误坐标，务必设 `-4e18`（并开 `ll`）！", "violet"),
        ("6", "前缀和忘开 `long long`", "哪怕每个元素都 `≤ 10^9`，累加 `10^5` 个也会达到 `10^{14}` 爆 `int`。", "sky"),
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


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 总结与练习", "一页回顾第 7 讲 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲核心笔记", size=21, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**一维前缀和**：`s[i] = s[i-1] + a[i]`，区间 `[l,r]` = `s[r]-s[l-1]`。",
        "**二维前缀和**：容斥构造查询，左上减一即 `x1-1, y1-1`。",
        "**一维差分**：`b[l] += v; b[r+1] -= v;`，前缀和还原。",
        "**二维差分**：4 个角点打标记，原地前缀和还原。",
        "**习惯铁律**：统一 1-indexed、`Maxn+5`、求和开 `ll`。",
    ], size=17, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "洛谷课后必刷题单", size=21, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P8218", "【深进1.例1】求区间和", "一维前缀和模板"],
            ["P2004", "领地选择", "二维前缀和 + 负数初值"],
            ["P2367", "语文成绩", "一维差分 + 快读"],
            ["P3397", "地毯", "二维差分 4 角点"],
            ["P1719", "最大加权矩形", "二维前缀和综合枚举"],
        ],
        col_widths=[96, 208, 200],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 8 讲）：**贪心算法**", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "口诀再背一遍：静态求和找前缀和，批量加减找差分，一律从下标 1 开始写！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_motivation,
        slide_04_prefix_1d,
        slide_05_p8218_code,
        slide_06_prefix_2d_build,
        slide_07_prefix_2d_query,
        slide_08_p2004_intro,
        slide_09_p2004_code,
        slide_10_diff_1d_intro,
        slide_11_diff_1d_op,
        slide_12_p2367_code,
        slide_13_diff_2d,
        slide_14_diff_2d_restore,
        slide_15_p3397_code,
        slide_16_compare,
        slide_17_init_and_combo,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
