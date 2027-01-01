"""生成第 7 讲 PPTX：前缀和与差分数组（CinnamoFan 天空浅蓝白主题，38 页投影大字精讲版）."""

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

TOTAL = 38
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 07 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "07-前缀和与差分.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# 课堂投影大字标准（1280 x 720 px, 1 px = 0.75 pt）
HDR_KICKER = 18
HDR_TITLE = 38
FTR_SIZE = 15
CODE_TITLE_SZ = 16.0


def hdr(slide, kicker, title):
    add_header(slide, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def ftr(slide, page_no):
    add_footer(slide, page_no, TOTAL, LABEL, size=FTR_SIZE)


def pitfall_card(slide, x, y, w, h, num, title, tone, cause, wrong, right, check):
    """结构化四段避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    tn = T.TONES[tone]
    add_card(slide, x, y, w, h, tone="white", radius=16, accent_top=tn["strong"])
    add_badge_title_row(
        slide, x + 24, y + 20, w - 48, num, title,
        tone=tone, r=19, num_size=17, title_size=23, title_color=tn["text"],
    )
    add_line(slide, x + 24, y + 66, x + w - 24, y + 66, color=T.LINE, width_px=1.4)

    bands = [
        ("触发原因", cause, "slate", 82, 92),
        ("错误写法", wrong, "pink", 186, 86),
        ("正确写法", right, "mint", 284, 86),
        ("自检口诀", check, "sky", 382, 74),
    ]
    for tag, body, bt, by, bh in bands:
        btn = T.TONES[bt]
        add_rect(
            slide, x + 24, y + by, w - 48, bh,
            fill=btn["fill"], border=btn["border"], border_w=1.2, radius=12,
        )
        add_chip(
            slide, x + 38, y + by + (bh - 34) / 2, 108, 34, tag,
            tone=bt, size=16.5, bold=True,
        )
        add_text(
            slide, x + 160, y + by + 8, w - 196, bh - 16, body,
            size=19, color=btn["text"] if bt != "slate" else T.TEXT,
            bold=(bt == "sky"), valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
            code_color=btn["text"] if bt in ("pink", "mint", "sky") else T.PRIMARY_DARK,
        )


# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# 单语句 if/for/while 不加多余大括号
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
    "void add(int x1, int y1, int x2, int y2, int v)",
    "{",
    "    d[x1][y1] += v;",
    "    d[x1][y2 + 1] -= v;",
    "    d[x2 + 1][y1] -= v;",
    "    d[x2 + 1][y2 + 1] += v;",
    "}",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    while (m--)",
    "    {",
    "        int x1, y1, x2, y2;",
    "        cin >> x1 >> y1 >> x2 >> y2;",
    "        add(x1, y1, x2, y2, 1);",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= n; j++)",
    "        {",
    "            d[i][j] += d[i - 1][j] + d[i][j - 1]",
    "                       - d[i - 1][j - 1];",
    "            cout << d[i][j] << (j == n ? '\\n' : ' ');",
    "        }",
    "    return 0;",
    "}",
]


# =====================================================================
# 第 1 页：封面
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 07 讲", tone="sky", size=17)

    add_text(
        s, 72, 200, 620, 146,
        "前缀和与\n差分数组",
        size=56, color=T.TEXT, bold=True, line_spacing=1.20,
    )
    add_text(
        s, 72, 368, 600, 36,
        "Prefix Sums & Difference Arrays",
        size=21, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 74,
        "一对互为“逆运算”的区间神器：前缀和让区间求和变 `O(1)`，\n差分让区间加减变 `O(1)`，一维二维一套通吃。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.5,
    )

    add_chip(s, 72, 540, 182, 42, "一维/二维前缀和", tone="sky", size=16.5)
    add_chip(s, 268, 540, 172, 42, "一维/二维差分", tone="mint", size=16.5)
    add_chip(s, 454, 540, 152, 42, "容斥面积图解", tone="violet", size=16.5)

    add_text(
        s, 72, 642, 610, 32,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE,
    )

    # 右侧预览卡：原数组 a[] vs 前缀和 s[]
    add_card(s, 726, 128, 490, 468, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 756, 154, 430, 32, "本讲核心模型预览", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 756, 200, 430, 28, "原数组 `a[1..5]`（区间 `[2, 4]` 求和 = `7`）", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 260, ["3", "1", "4", "2", "5"],
        cell_w=68, cell_h=48, gap=10,
        indices=["1", "2", "3", "4", "5"],
        tones=["white", "sky", "sky", "sky", "white"], size=21,
        center_in=(726, 490), index_size=16,
    )
    add_text(s, 756, 326, 430, 28, "前缀和 `s[1..5]`：`s[4] - s[1] = 10 - 3 = 7`", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 362, ["3", "4", "8", "10", "15"],
        cell_w=68, cell_h=48, gap=10,
        tones=["amber", "white", "white", "mint", "white"], size=20,
        center_in=(726, 490), index_size=16,
    )

    add_rect(s, 760, 432, 422, 74, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=14)
    add_text(
        s, 774, 440, 394, 58,
        "差分逆操作：区间 `[l, r] += v`\n只需 `b[l] += v; b[r + 1] -= v;`！",
        size=18, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_chip(s, 760, 524, 422, 44, "洛谷：P8218 · P2004 · P2367 · P3397", tone="amber", size=16.5)


# =====================================================================
# 第 2 页：学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "一维前缀和（P8218）", "预处理 `s[i] = s[i-1] + a[i]`，区间和 `O(1)` 秒答；掌握 `s[0]=0` 与 `ll` 防溢出。", "sky", 64, 152),
        ("02", "二维前缀和（P2004）", "看懂容斥面积拼图（构造 + 查询），`O(1)` 算任意子矩阵之和；攻克全负数地图初值陷阱。", "violet", 656, 152),
        ("03", "一维差分（P2367）", "把批量区间加减压成端点 `+v / -v`，最后一遍前缀和还原；牢记 `[Maxn + 5]` 与快读。", "mint", 64, 350),
        ("04", "二维差分（P3397）", "用 4 个角点操控整个矩形修改，原地前缀和还原；串联差分与前缀和，分清四大模型边界。", "amber", 656, 350),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 178, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 28, y + 26, 504, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, x + 80, y + 80, 452, 82, desc, size=20, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 558, 1152, 84,
        "核心铁律：**这一讲全部从 `1` 号下标开始存（1-indexed）！**\n令第 0 行、第 0 列自然为 `0`，查询和还原永远不会出现 `-1` 越界。",
        tone="sky", size=20.5,
    )
    ftr(s, 2)


# =====================================================================
# 第 3 页：为什么学它（暴力 vs 前缀和）
# =====================================================================
def slide_03_motivation(prs):
    s = add_blank_slide(prs)
    hdr(s, "02 · 为什么学它", "暴力每次扫区间？n, m ≤ 10^5 直接 TLE")

    add_card(s, 64, 150, 560, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 174, 500, 34, "朴素暴力查询（每次重算）", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 94, 218, 500,
        [
            "while (m--)",
            "{",
            "    ll sum = 0;",
            "    for (int i = l; i <= r; i++)",
            "        sum += a[i];",
            "}",
        ],
        title="slow_sum.cpp", hl_lines=[4, 5],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_text(
        s, 94, 456, 500, 36,
        "`O(n × m) = 10^{10}` 次运算 → 严重超时！",
        size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 656, 150, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 174, 500, 34, "前缀和预处理（空间换时间）", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 686, 218, 500,
        [
            "for (int i = 1; i <= n; i++)",
            "    s[i] = s[i - 1] + a[i];",
            "while (m--)",
            "    cout << s[r] - s[l - 1]",
            "         << '\\n';",
        ],
        title="prefix_sum.cpp", hl_lines=[2, 4],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_text(
        s, 686, 456, 500, 36,
        "`O(n + m) = 2 × 10^5` 次 → **快 5 万倍！**",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 530, 1152, 108,
        "生活类比：你每天查“第 5 页到第 20 页一共有多少字”。\n与其每次一页一页重数，不如提前记好“第 1 页到第 `i` 页累计多少字”，以后只需**做一次减法**！",
        tone="sky", size=20.5,
    )
    ftr(s, 3)


# =====================================================================
# 第 4 页：一维前缀和手推数组（为何留 s[0] = 0）
# =====================================================================
def slide_04_prefix_1d(prs):
    s = add_blank_slide(prs)
    hdr(s, "02 · 一维前缀和", "手推数组：为什么要多留一格 s[0] = 0？")

    add_card(s, 64, 150, 1152, 316, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 172, 1104, 30, "定义：`s[i]` = 前 `i` 个元素之和 = `a[1] + a[2] + ... + a[i]`（约定 `s[0] = 0`）", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 96, 254, 190, 52, "原数组 `a[]`", size=20, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 252, ["0", "3", "1", "4", "2", "5"],
        cell_w=112, cell_h=56, gap=16,
        indices=["i=0", "i=1", "i=2", "i=3", "i=4", "i=5"],
        tones=["slate", "white", "sky", "sky", "sky", "white"], size=24,
        center_in=(308, 860), index_size=16,
    )

    add_text(s, 96, 350, 190, 52, "前缀和 `s[]`", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 348, ["0", "3", "4", "8", "10", "15"],
        cell_w=112, cell_h=56, gap=16,
        tones=["slate", "amber", "white", "white", "mint", "white"], size=24,
        center_in=(308, 860), index_size=16,
    )
    add_text(s, 96, 416, 1088, 34, "灰色 `s[0] = 0` 是专门留出的**“哨兵格”**，让所有区间统一用同一个公式！", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 492, 560, 150, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 514, 504, 32, "查询一般区间 `[2, 4]`", size=22, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 92, 554, 504, 68, "`a[2] + a[3] + a[4] = 1 + 4 + 2 = 7`\n用公式：`s[4] - s[1] = 10 - 3 = 7`", size=20, color=T.TEXT, line_spacing=1.42)

    add_card(s, 656, 492, 560, 150, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 514, 504, 32, "查询贴边区间 `[1, 3]`（不特判！）", size=22, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 684, 554, 504, 68, "`a[1] + a[2] + a[3] = 3 + 1 + 4 = 8`\n用公式：`s[3] - s[0] = 8 - 0 = 8`", size=20, color=T.TEXT, line_spacing=1.42)
    ftr(s, 4)


# =====================================================================
# 第 5 页：一维前缀和核心代码与数学正确性
# =====================================================================
def slide_05_prefix_1d_core(prs):
    s = add_blank_slide(prs)
    hdr(s, "02 · 一维前缀和核心", "构建与查询：核心代码与公式证明")

    add_code_box(
        s, 64, 154, 610,
        [
            "s[0] = 0;",
            "for (int i = 1; i <= n; i++)",
            "    s[i] = s[i - 1] + a[i];",
        ],
        title="prefix_1d_build.cpp (O(n))", hl_lines=[3],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=14, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_code_box(
        s, 64, 336, 610,
        [
            "// 查询任意 [l, r]（1 <= l <= r <= n）",
            "ll ans = s[r] - s[l - 1];",
            "// 切记减的是 s[l - 1]，不是 s[l]",
        ],
        title="prefix_1d_query.cpp (O(1))", hl_lines=[2],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=14, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 704, 154, 512, 346, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 732, 178, 456, 34, "为什么 `s[r] - s[l - 1]` 一定对？", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 732, 222, 456, 124, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=12)
    add_text(
        s, 744, 232, 432, 104,
        "`s[r]   = a[1]+..+a[l-1]+a[l]+..+a[r]`\n"
        "`s[l-1] = a[1]+..+a[l-1]`\n"
        "上下相减，前缀部分刚好**全部抵消**！",
        size=18, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_bullets(s, 732, 362, 456, 124, [
        "单元素 `[k, k]`：`s[k] - s[k - 1] = a[k]`。",
        "复杂度：预处理 `O(n)`，查询 `O(1)`。",
    ], size=19.5, space_after=10, line_spacing=1.34)

    add_callout(
        s, 64, 530, 1152, 102,
        "适用条件：一维前缀和要求**“静态不变”**——先读完所有数建成 `s[]`，之后不再修改原数组 `a[]`。\n若题目满足这个前提，任意次区间求和都能在 `O(1)` 内完成！",
        tone="mint", size=20.5,
    )
    ftr(s, 5)


# =====================================================================
# 第 6 页：s[0] = 0 与 long long 两个保命习惯
# =====================================================================
def slide_06_prefix_1d_safety(prs):
    s = add_blank_slide(prs)
    hdr(s, "02 · 一维前缀和边界", "留 s[0] = 0 与开 long long：两大保命习惯")

    add_card(s, 64, 154, 560, 358, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 180, 500, 34, "习惯一：如果硬用 0-indexed 会怎样？", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 228, 500, 260, [
        "当 `l = 0` 时，直接算 `s[r] - s[l - 1]` 会访问 `s[-1]`，**直接越界 RE / 读垃圾值**！",
        "每次查询都得补 `if (l == 0)` 特判，二维甚至要分 4 种情况写，极易漏掉。",
        "统一 **1-indexed** + 全局数组默认清零，`s[0] = 0` 白送，代码简洁一半！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 656, 154, 560, 358, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 686, 180, 500, 34, "习惯二：什么时候前缀和必须开 `ll`？", size=23, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 686, 232, 500, 206,
        headers=["`n` 上限", "单元素上限", "总和上限", "会爆 `int`？"],
        rows=[
            ["`10^5`", "`10^4`", "`10^9`", "压线危险"],
            ["`10^5`", "`10^5`", "`10^{10}`", "**必爆！**"],
            ["`10^5`", "`10^9`", "`10^{14}`", "**必爆！**"],
        ],
        col_widths=[108, 128, 134, 130],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["white", "amber", "pink"],
    )
    add_text(s, 686, 452, 500, 42, "`int` 上限仅 `2.1 × 10^9`，前缀和数组无脑开 `ll`！", size=19, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 540, 1152, 92,
        "小提醒：即使 `a[i]` 每个都只有几百，只要题目出现**“区间和 / 子矩阵和”**，先把 `s[]` 和答案变量 `ans` 都设为 **`typedef long long ll;`**！",
        tone="sky", size=20,
    )
    ftr(s, 6)


# =====================================================================
# 第 7 页：例题 1 审题（P8218）
# =====================================================================
def slide_07_p8218_intro(prs):
    s = add_blank_slide(prs)
    hdr(s, "02 · 例题 1 审题", "洛谷 P8218：【深进1.例1】求区间和")

    add_card(s, 64, 152, 552, 340, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 492, 34, "题目要求与数据范围", size=23, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 224, 492, 256, [
        "给出 `n` 个正整数 `a[1..n]`（`n ≤ 10^5`）。",
        "再给出 `m` 次询问（`m ≤ 10^5`），每次给 **`[l, r]`**。",
        "依次输出 `a[l] + ... + a[r]` 的和。",
        "元素 `≤ 10^4`（同类题常达 `10^9`，统一开 `ll`）。",
    ], size=20, space_after=10, line_spacing=1.34)

    add_card(s, 648, 152, 568, 340, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 678, 178, 508, 34, "官方样例手算核对", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 678, 226, 508, 28, "输入：`n = 4`，`a = [4, 3, 2, 1]`", size=19, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 0, 284, ["0", "4", "7", "9", "10"],
        cell_w=82, cell_h=50, gap=12,
        indices=["s[0]", "s[1]", "s[2]", "s[3]", "s[4]"],
        tones=["slate", "amber", "white", "mint", "sky"], size=21,
        center_in=(678, 508), index_size=16,
    )
    add_bullets(s, 678, 356, 508, 122, [
        "问 `[1, 4]`：`s[4] - s[0] = 10 - 0 =` **`10`**。",
        "问 `[2, 3]`：`s[3] - s[1] = 9 - 4 =` **`5`**。",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(
        s, 64, 524, 1152, 108,
        "省内存小技巧：如果后面的代码**不再单独用到原数组 `a[i]`**，\n完全可以在读入每个数 `x` 时，直接写 **`s[i] = s[i - 1] + x;`**，连 `a[]` 都不用开！",
        tone="sky", size=20.5,
    )
    ftr(s, 7)


# =====================================================================
# 第 8 页：P8218 完整代码 1/2
# =====================================================================
def slide_08_p8218_code1(prs):
    s = add_blank_slide(prs)
    hdr(s, "02 · 例题 1 代码 1/2", "P8218 完整代码：预处理前缀和数组")

    add_code_box(
        s, 64, 152, 684, P8218_CODE[:15],
        title="p8218_prefix.cpp (1/2)", hl_lines=[4, 5, 14],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 774, 152, 442, 214, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 802, 172, 386, 32, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 212, 386, 138, [
        "第 5 行：`ll s[]` 自动 `s[0] = 0`。",
        "第 10 行：从 `i = 1` 读到 `n`。",
        "第 14 行：边读边累，省掉 `a[]`。",
    ], size=19.5, space_after=10, line_spacing=1.30)

    add_card(s, 774, 384, 442, 246, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 802, 402, 386, 30, "变量状态快照（样例 `4 3 2 1`）", size=21, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 802, 440, 386, 172,
        headers=["`i`", "`x`", "`s[i - 1]`", "`s[i]`"],
        rows=[
            ["1", "4", "0", "**4**"],
            ["2", "3", "4", "**7**"],
            ["3", "2", "7", "**9**"],
            ["4", "1", "9", "**10**"],
        ],
        col_widths=[74, 78, 126, 108],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    ftr(s, 8)


# =====================================================================
# 第 9 页：P8218 完整代码 2/2
# =====================================================================
def slide_09_p8218_code2(prs):
    s = add_blank_slide(prs)
    hdr(s, "02 · 例题 1 代码 2/2", "P8218 完整代码：O(1) 回答 m 次查询")

    add_code_box(
        s, 64, 152, 684, P8218_CODE[15:],
        title="p8218_prefix.cpp (2/2)", hl_lines=[2, 6],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=16, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 488, 684, 144, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 506, 624, 30, "样例查询执行快照（`s = [0, 4, 7, 9, 10]`）", size=21, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 94, 544, 624, 76,
        "• 第 1 次：`[1, 4]` → `s[4] - s[0] = 10 - 0 = 10`（不越界）\n"
        "• 第 2 次：`[2, 3]` → `s[3] - s[1] = 9 - 4 = 5`",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_card(s, 774, 152, 442, 246, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 802, 174, 386, 32, "逐行要点解析", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 214, 386, 170, [
        "第 17 行：`while (m--)` 执行 `m` 次。",
        "第 21 行：`'\\n'` 比 `endl` 输出更快。",
        "总复杂度：`O(n + m)`，稳过 `10^5`。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34)

    add_card(s, 774, 418, 442, 214, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 802, 440, 386, 32, "边界提醒", size=22.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 480, 386, 138, [
        "若未保证 `l ≤ r`，先 `if (l > r) swap(l, r);`。",
        "高频输出忌用 `endl`（反复冲刷缓冲区）。",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.34)
    ftr(s, 9)


# =====================================================================
# 第 10 页：二维前缀和直觉（定义）
# =====================================================================
def slide_10_prefix_2d_def(prs):
    s = add_blank_slide(prs)
    hdr(s, "03 · 二维前缀和定义", "从一维到二维：矩形前缀和 s[i][j] 的含义")

    add_card(s, 64, 152, 616, 480, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 174, 560, 30, "原矩阵 `a[1..3][1..3]` → 二维前缀和 `s[1..3][1..3]`", size=19.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_grid(
        s, 84, 240,
        [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"],
        ],
        cell_size=62, gap=6,
        highlights={(0, 0): "sky", (0, 1): "sky", (1, 0): "sky", (1, 1): "sky"},
        row_labels=["1", "2", "3"], col_labels=["1", "2", "3"],
        font_size=22, label_size=16,
    )
    add_arrow(s, 336, 360, 396, 360, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_text(s, 326, 316, 80, 30, "累加", size=17, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_grid(
        s, 404, 240,
        [
            ["1", "3", "6"],
            ["5", "12", "21"],
            ["12", "27", "45"],
        ],
        cell_size=62, gap=6,
        highlights={(1, 1): "mint", (2, 2): "amber"},
        row_labels=["1", "2", "3"], col_labels=["1", "2", "3"],
        font_size=21, label_size=16,
    )
    add_text(s, 88, 504, 568, 102, "绿色 **`s[2][2] = 1 + 2 + 4 + 5 = 12`**（左上 2×2 的和）\n橙色 **`s[3][3] = 45`**（整张 3×3 矩阵的总和）", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 708, 152, 508, 480, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 738, 180, 448, 34, "二维前缀和精确定义", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 738, 228, 448, 86, fill=T.SKY_TINT, border=T.PRIMARY, border_w=1.6, radius=12)
    add_text(
        s, 752, 236, 420, 70,
        "`s[i][j]` = 以 `(1, 1)` 为左上角、\n`(i, j)` 为右下角的矩形元素之和",
        size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )
    add_bullets(s, 738, 330, 448, 286, [
        "第 0 行、第 0 列全是 `0`（哨兵边界）。",
        "暴力双重循环求子矩阵和：`O(n m q)` TLE。",
        "二维前缀和：**预处理 `O(nm)`，查询 `O(1)`**。",
        "如何快速建表？看下页容斥面积拼图！",
    ], size=19.5, space_after=12, line_spacing=1.34)
    ftr(s, 10)


# =====================================================================
# 第 11 页：二维前缀和构造（容斥面积拼图）
# =====================================================================
def slide_11_prefix_2d_build(prs):
    s = add_blank_slide(prs)
    hdr(s, "03 · 二维前缀和构造", "容斥面积拼图：把 (1,1) 到 (i,j) 拼起来")

    add_card(s, 64, 152, 520, 480, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 88, 174, 472, 32, "粉色“交”被加了 2 次，必须减 1 次！", size=19.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_grid(
        s, 140, 228,
        [
            ["交", "交", "上"],
            ["交", "交", "上"],
            ["左", "左", "新"],
        ],
        cell_size=84, gap=8,
        highlights={
            (0, 0): "pink", (0, 1): "pink", (1, 0): "pink", (1, 1): "pink",
            (0, 2): "sky", (1, 2): "sky",
            (2, 0): "mint", (2, 1): "mint",
            (2, 2): "amber",
        },
        row_labels=["1", "2", "i"], col_labels=["1", "2", "j"],
        font_size=24, label_size=16,
    )
    add_text(s, 88, 548, 472, 62, "粉色“交” = `s[i-1][j-1]`\n橙色“新” = `a[i][j]`（当前格本身）", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 616, 152, 600, 480, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 648, 180, 536, 34, "构造公式（务必背得滚瓜烂熟！）", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 648, 228, 536, 86, fill=T.SKY_TINT, border=T.PRIMARY, border_w=1.8, radius=12)
    add_text(
        s, 662, 236, 508, 70,
        "s[i][j] = s[i-1][j] + s[i][j-1]\n        - s[i-1][j-1] + a[i][j]",
        size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34, latin_family=T.F_CODE,
    )

    add_bullets(s, 648, 340, 536, 268, [
        "**`s[i-1][j]`**：蓝色“上” + 粉色“交”（上方大块）。",
        "**`s[i][j-1]`**：绿色“左” + 粉色“交”（左方大块）。",
        "**`- s[i-1][j-1]`**：把算重了 1 次的粉色“交”减掉。",
        "**`+ a[i][j]`**：加上最后右下角的橙色新格子！",
    ], size=20.5, space_after=14)
    ftr(s, 11)


# =====================================================================
# 第 12 页：二维前缀和查询（容斥面积拼图）
# =====================================================================
def slide_12_prefix_2d_query(prs):
    s = add_blank_slide(prs)
    hdr(s, "03 · 二维前缀和查询", "任意子矩阵 (x_{1},y_{1}) 到 (x_{2},y_{2})：减两块补一角")

    add_card(s, 64, 152, 520, 480, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 472, 32, "目标：`(2, 2)` 到 `(3, 3)`（蓝色 2×2 区域）", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_grid(
        s, 140, 228,
        [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"],
        ],
        cell_size=84, gap=8,
        highlights={
            (0, 0): "pink", (0, 1): "amber", (0, 2): "amber",
            (1, 0): "violet", (2, 0): "violet",
            (1, 1): "sky", (1, 2): "sky", (2, 1): "sky", (2, 2): "sky",
        },
        row_labels=["1", "2", "3"], col_labels=["1", "2", "3"],
        font_size=26, label_size=16,
    )
    add_text(
        s, 88, 544, 472, 68,
        "总 `45` - 上 `6` - 左 `12` + 角 `1` = **`28`**\n直加核对：`5 + 6 + 8 + 9 = 28`（完全一致）",
        size=19, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 616, 152, 600, 480, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 648, 180, 536, 34, "查询公式（切记左上角要减 1！）", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 648, 228, 536, 86, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=12)
    add_text(
        s, 662, 236, 508, 70,
        "s[x2][y2] - s[x1-1][y2]\n- s[x2][y1-1] + s[x1-1][y1-1]",
        size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34, latin_family=T.F_CODE,
    )

    add_bullets(s, 648, 340, 536, 268, [
        "**`s[x2][y2]`**：从 `(1, 1)` 到 `(x2, y2)` 的整块。",
        "**`- s[x1-1][y2]`**：裁掉目标正上方多余的橙块。",
        "**`- s[x2][y1-1]`**：裁掉目标正左方多余的紫块。",
        "**`+ s[x1-1][y1-1]`**：粉色角被减了 2 次，加回 1 次！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=14)
    ftr(s, 12)


# =====================================================================
# 第 13 页：二维构造 vs 查询对照表
# =====================================================================
def slide_13_prefix_2d_compare(prs):
    s = add_blank_slide(prs)
    hdr(s, "03 · 二维公式对照", "构造 vs 查询：两张容斥公式一次记牢")

    add_table(
        s, 64, 158, 1152, 326,
        headers=["维度", "二维前缀和构造", "二维子矩阵查询"],
        rows=[
            ["目标", "求出 `s[i][j]`", "求 `(x_{1},y_{1})~(x_{2},y_{2})` 之和"],
            ["核心公式", "`+ s[i-1][j] + s[i][j-1] - s[i-1][j-1] + a[i][j]`", "`s[x2][y2] - s[x1-1][y2] - s[x2][y1-1] + s[x1-1][y1-1]`"],
            ["重合角符号", "**`-`** `s[i-1][j-1]`（多加了 1 次）", "**`+`** `s[x1-1][y1-1]`（多减了 1 次）"],
            ["记忆口诀", "上加左，减左上，加自己", "整减上，整减左，补左上"],
        ],
        col_widths=[180, 486, 486],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["white", "sky", "amber", "mint"],
    )

    add_callout(
        s, 64, 514, 1152, 118,
        "自检绝招：把 **`(x1, y1) = (i, j)` 且 `(x2, y2) = (i, j)`** 代入查询公式：\n"
        "`a[i][j] = s[i][j] - s[i-1][j] - s[i][j-1] + s[i-1][j-1]` —— 移项正好就是**构造公式**！\n"
        "这两个公式本来就是同一个等式，忘了一个也能现场推出来！",
        tone="violet", size=20,
    )
    ftr(s, 13)


# =====================================================================
# 第 14 页：例题 2 审题（P2004）
# =====================================================================
def slide_14_p2004_intro(prs):
    s = add_blank_slide(prs)
    hdr(s, "04 · 例题 2 审题", "洛谷 P2004：领地选择（二维前缀和经典）")

    add_card(s, 64, 152, 552, 326, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 492, 34, "题目描述（`n, m ≤ 1000`）", size=23, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 228, 492, 232, [
        "给出 `n × m` 的整数网格（**格子可以是负数！**）。",
        "选出一个 **`c × c` 的正方形**，使里面所有数字之和最大。",
        "输出最佳正方形的**左上角坐标 `(x, y)`**。",
        "地图总面积可达 `10^6`，需要 `O(nm)` 解决。",
    ], size=20.5, space_after=14)

    add_card(s, 648, 152, 568, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 678, 178, 508, 34, "暴力 vs 二维前缀和", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 678, 228, 508, 232, [
        "暴力枚举正方形再逐格求和：`O(n m c^2)` 约 `10^{12}` 直接超时！",
        "改用二维前缀和：枚举每个**右下角 `(i, j)`**（`i ≥ c, j ≥ c`）。",
        "每次查询子矩阵和仅 **`O(1)`**，总复杂度降至 **`O(nm)` 约 `10^6`**！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=16)

    add_callout(
        s, 64, 510, 1152, 124,
        "头号陷阱：**如果地图里全是负数怎么办？**\n"
        "把最大值初值设成 `best = 0`，全负数地图里没有正方形能满足 `sum > 0`，坐标直接输出错的默认值！\n"
        "务必初始化 **`ll best = -4000000000000000000LL;`**（即 `-4 × 10^{18}`）！",
        tone="pink", size=20,
    )
    ftr(s, 14)


# =====================================================================
# 第 15 页：P2004 坐标对齐推导
# =====================================================================
def slide_15_p2004_coord(prs):
    s = add_blank_slide(prs)
    hdr(s, "04 · 例题 2 推导", "枚举右下角 (i, j)：c × c 正方形坐标怎么对齐？")

    add_card(s, 64, 152, 540, 480, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 174, 488, 32, "图示：`c = 2`，枚举右下角 `(i, j) = (3, 3)`", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_grid(
        s, 130, 224,
        [
            ["×", "×", "×", ""],
            ["×", "左上", "上", ""],
            ["×", "左", "右下", ""],
            ["", "", "", ""],
        ],
        cell_size=76, gap=7,
        highlights={
            (0, 0): "pink", (0, 1): "amber", (0, 2): "amber",
            (1, 0): "violet", (2, 0): "violet",
            (1, 1): "mint", (1, 2): "sky", (2, 1): "sky", (2, 2): "sky",
        },
        row_labels=["1", "2", "3", "4"], col_labels=["1", "2", "3", "4"],
        font_size=20, label_size=16,
    )
    add_text(s, 90, 560, 488, 52, "绿色左上角 = `(2, 2)`  |  裁剪线：第 `1` 行、第 `1` 列", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 636, 152, 580, 276, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 666, 176, 520, 34, "三行坐标推导（绝不会错 ±1！）", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 666, 224, 520, 184, [
        "右下角：`(i, j)`（循环 `c..n, c..m`）。",
        "左上角：`x1 = i-c+1`，`y1 = j-c+1`。",
        "代入公式：`x1-1 = i-c`，`y1-1 = j-c`！",
    ], size=20.5, space_after=12, line_spacing=1.34)

    add_card(s, 636, 448, 580, 184, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 666, 470, 520, 32, "为什么输出要加 `+ 1`？", size=22.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 666, 510, 520, 100,
        "例子：`c = 2, i = 3`，包含的行是第 **`2, 3`** 行。\n"
        "裁剪到 `i - c = 1` 为止，正方形起点就是 **`i - c + 1 = 2`**！",
        size=20, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    ftr(s, 15)


# =====================================================================
# 第 16 页：P2004 完整代码 1/3
# =====================================================================
def slide_16_p2004_code1(prs):
    s = add_blank_slide(prs)
    hdr(s, "04 · 例题 2 代码 1/3", "P2004 完整代码：数组定义与读入尺寸")

    add_code_box(
        s, 64, 152, 684, P2004_CODE[:9],
        title="p2004_territory.cpp (1/3)", hl_lines=[2, 4, 5],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 496, 684, 134, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 94, 516, 624, 30, "二维前缀和内存估算", size=21.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 94, 554, 624, 58,
        "`1010 × 1010 × 8 B` 约 `8.16 MB` —— 远低于题目 `128 MB` 限制！\n而且务必开在**全局区**（静态内存），不要开在 `main()` 栈里。",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )

    add_card(s, 774, 152, 442, 248, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 802, 174, 386, 32, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 214, 386, 174, [
        "第 2 行：`Maxn` 取 `1005` 留足余量。",
        "第 5 行：全局 `ll s[][]` 默认全 `0`。",
        "第 9 行：读入 `n`、`m` 与边长 `c`。",
    ], size=19.5, space_after=10, line_spacing=1.34)

    add_card(s, 774, 418, 442, 212, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 802, 440, 386, 32, "为什么只开 `s[][]`？", size=22, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 802, 480, 386, 134,
        "和 P8218 同理：构造 `s[i][j]` 时只用到当前格的值 `x`。\n"
        "边读边递推，**省掉整张 `a[][]`（再省 8 MB）**！",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )
    ftr(s, 16)


# =====================================================================
# 第 17 页：P2004 完整代码 2/3
# =====================================================================
def slide_17_p2004_code2(prs):
    s = add_blank_slide(prs)
    hdr(s, "04 · 例题 2 代码 2/3", "P2004 完整代码：二维容斥构造与负权初值")

    add_code_box(
        s, 64, 148, 684, P2004_CODE[9:19],
        title="p2004_territory.cpp (2/3)", hl_lines=[6, 7, 9],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=10, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 502, 684, 130, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 94, 518, 624, 28, "全负数地图反例检验", size=21, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 94, 552, 624, 64,
        "若所有格都是 `-5`、`c = 2`，最大正方形和是 **`-20`**；\n若误设 `best = 0`，将完全错过更新！",
        size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_card(s, 774, 148, 442, 250, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 802, 170, 386, 32, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 210, 386, 174, [
        "第 10–11 行：遍历 `1..n` 与 `1..m`。",
        "第 15–16 行：左上加、减角、加 `x`。",
        "第 18 行：`best` 设极小 `ll` 初值。",
    ], size=19.5, space_after=10, line_spacing=1.34)

    add_card(s, 774, 418, 442, 214, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 802, 440, 386, 32, "为什么写 `LL` 后缀？", size=22, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 802, 480, 386, 134,
        "`-4000000000000000000LL` 带 `LL` 后缀，显式声明为 **`long long`**。\n"
        "既比 `LLONG_MIN` 好记，也不怕减法溢出！",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )
    ftr(s, 17)


# =====================================================================
# 第 18 页：P2004 完整代码 3/3
# =====================================================================
def slide_18_p2004_code3(prs):
    s = add_blank_slide(prs)
    hdr(s, "04 · 例题 2 代码 3/3", "P2004 完整代码：枚举正方形与输出左上角")

    add_code_box(
        s, 64, 152, 696, P2004_CODE[19:],
        title="p2004_territory.cpp (3/3)", hl_lines=[4, 5, 9, 10],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=20, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 786, 152, 430, 250, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 812, 174, 378, 32, "逐行要点解析", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 812, 214, 378, 174, [
        "第 20–21 行：右下角从 `c` 起步不越界。",
        "第 23–24 行：`O(1)` 算 `c × c` 和。",
        "第 28–29 行：存左上 `(ax, ay)`。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34)

    add_card(s, 786, 418, 430, 212, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 812, 440, 378, 32, "小核对（样例模拟）", size=22, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 812, 480, 378, 134,
        "若 `c = 2`、右下角 `(3, 3)` 最优：\n"
        "• `ax = 3 - 2 + 1 = 2`\n"
        "• `ay = 3 - 2 + 1 = 2`\n"
        "输出左上角 **`2 2`**（准确无误）！",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )
    ftr(s, 18)


# =====================================================================
# 第 19 页：一维差分直觉
# =====================================================================
def slide_19_diff_1d_intro(prs):
    s = add_blank_slide(prs)
    hdr(s, "05 · 一维差分直觉", "差分是前缀和的“逆运算”：相邻两数作差")

    add_card(s, 64, 152, 1152, 290, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 174, 1088, 30, "定义：`b[i] = a[i] - a[i - 1]`（默认 `a[0] = 0`）；反过来，**对 `b[]` 求前缀和就还原 `a[]`！**", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 96, 250, 190, 50, "原数组 `a[]`", size=20, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 248, ["0", "3", "4", "8", "10", "15"],
        cell_w=112, cell_h=52, gap=16,
        indices=["0", "1", "2", "3", "4", "5"],
        tones=["slate", "sky", "sky", "sky", "sky", "sky"], size=23,
        center_in=(308, 860), index_size=16,
    )

    add_text(s, 96, 336, 190, 50, "差分数组 `b[]`", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 334, ["0", "3", "1", "4", "2", "5"],
        cell_w=112, cell_h=52, gap=16,
        tones=["slate", "mint", "mint", "mint", "mint", "mint"], size=23,
        center_in=(308, 860), index_size=16,
    )
    add_text(s, 96, 398, 1088, 32, "验算：`b` 的前缀和 = `3, 3+1=4, 4+4=8, 8+2=10, 10+5=15` —— 严丝合缝回到 `a[]`！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 468, 560, 166, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 492, 500, 32, "前缀和擅长什么？", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 536, 500, 82, [
        "**数组不变**，频繁做**区间求和**。",
        "预处理 `O(n)`，每次查询 `O(1)`。",
    ], size=20, space_after=8)

    add_card(s, 656, 468, 560, 166, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 492, 500, 32, "差分擅长什么？", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 686, 536, 500, 82, [
        "频繁做**批量区间加减**，最后统一还原。",
        "每次修改 `O(1)`，最终还原 `O(n)`！",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=8)
    ftr(s, 19)


# =====================================================================
# 第 20 页：一维差分核心（两格标记原理）
# =====================================================================
def slide_20_diff_1d_op(prs):
    s = add_blank_slide(prs)
    hdr(s, "05 · 一维差分核心", "区间 [l, r] 全部加 v：为何只改两格就够？")

    add_card(s, 64, 152, 1152, 314, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "要把 **`[2, 4]`** 每个数都 **`+5`**：只做 **`b[2] += 5;`** 和 **`b[5] -= 5;`**！", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 96, 250, 190, 50, "对 `b[]` 改动", size=19.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 248, ["0", "+5", "0", "0", "-5", "0"],
        cell_w=112, cell_h=52, gap=16,
        indices=["i=1", "l=2", "i=3", "r=4", "r+1=5", "i=6"],
        tones=["white", "mint", "white", "white", "pink", "white"], size=22,
        center_in=(308, 860), index_size=16,
    )

    add_text(s, 96, 336, 190, 50, "前缀和增量", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 334, ["0", "+5", "+5", "+5", "0", "0"],
        cell_w=112, cell_h=52, gap=16,
        tones=["white", "sky", "sky", "sky", "white", "white"], size=22,
        center_in=(308, 860), index_size=16,
    )
    add_text(
        s, 96, 398, 1088, 54,
        "从 `l = 2` 起，前缀和一路带着 `+5` 往右传播（2、3、4 全部 `+5`）；\n"
        "跨过 `r` 到达 **`r + 1 = 5`** 时碰上 **`-5`**，刚好抵消归零（5、6 毫发无伤）！",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_code_box(
        s, 64, 492, 560,
        [
            "b[l] += v;      // l 起全部 +v",
            "b[r + 1] -= v;  // r+1 处归零",
        ],
        title="diff_1d_add.cpp (O(1))", hl_lines=[1, 2],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 656, 492, 560, 118,
        "越界防坑：当 `r = n` 时会访问 **`b[n + 1]`**！\n所以差分数组至少开 **`b[Maxn + 5]`**，绝别卡死开 `b[n]`！",
        tone="amber", size=19.5,
    )
    ftr(s, 20)


# =====================================================================
# 第 21 页：多次修改叠加 & 边界安全
# =====================================================================
def slide_21_diff_1d_superpose(prs):
    s = add_blank_slide(prs)
    hdr(s, "05 · 一维差分还原", "多次修改如何叠加？为何必开 [Maxn + 5]")

    add_card(s, 64, 152, 704, 480, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 176, 644, 32, "演示：初始全 `0`（`n = 5`），连续做两次区间加", size=21.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 94, 214, 644, 28, "操作 1：`[1, 3] +2`    操作 2：`[2, 5] +3`", size=19, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 94, 256, 644, 274,
        headers=["阶段", "1", "2", "3", "4", "5", "6(哨兵)"],
        rows=[
            ["操作1后 `b`", "+2", "0", "0", "-2", "0", "0"],
            ["操作2后 `b`", "+2", "+3", "0", "-2", "0", "**-3**"],
            ["还原 `a`", "**2**", "**5**", "**5**", "**3**", "**3**", "0"],
        ],
        col_widths=[146, 76, 76, 76, 76, 76, 118],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 7,
        row_tones=["white", "amber", "mint"],
    )
    add_text(
        s, 94, 548, 644, 64,
        "验证第 2、3 格：同时被两次操作覆盖 → `2 + 3 = 5`！\n注意操作 2 的 `r = 5`，`-3` 正好写进了**第 `6` 格（哨兵格）**！",
        size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )

    add_card(s, 796, 152, 420, 232, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 824, 178, 364, 32, "为什么写 `Maxn + 5`？", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 824, 224, 364, 146, [
        "1-indexed 占用下标 `1..n`。",
        "`b[r + 1]` 贴边会写到 `n + 1`。",
        "多留 **`+ 5`** 彻底杜绝越界踩内存！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 796, 404, 420, 228, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 824, 430, 364, 32, "线性叠加性质", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 824, 474, 364, 134,
        "前缀和满足加法交换律：**操作顺序不影响最终结果！**\n"
        "所以不必每次修改后立刻还原，等全部改完再做**唯一一遍**前缀和。",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    ftr(s, 21)


# =====================================================================
# 第 22 页：例题 3 审题（P2367）
# =====================================================================
def slide_22_p2367_intro(prs):
    s = add_blank_slide(prs)
    hdr(s, "05 · 例题 3 审题", "洛谷 P2367：语文成绩（n ≤ 5 × 10^6）")

    add_card(s, 64, 152, 552, 336, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 492, 34, "题目描述与规模", size=23, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 228, 492, 238, [
        "`n` 名同学的初始成绩 `a[1..n]`（`n ≤ 5 × 10^6`）。",
        "接下来 `p` 次操作（`p ≤ 5 × 10^6`）：给区间 **`[l, r]`** 每位同学加 **`v`** 分。",
        "全部操作完成后，输出全班**最低分**是多少。",
        "数据量高达 **500 万**，时间和空间都要精打细算！",
    ], size=20, space_after=14)

    add_card(s, 648, 152, 568, 336, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 678, 178, 508, 34, "官方样例演练", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 678, 226, 508, 30, "初始 `n = 3, p = 2`，成绩 `[1, 1, 1]`", size=19, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 678, 270, 508, 198, [
        "初始差分 `b = [0, 1, 0, 0]`（`b[i] = x - prev`）。",
        "操作 1：`[1, 2] +1` → `b = [0, 2, 0, -1]`。",
        "操作 2：`[2, 3] +1` → `b = [0, 2, 1, -1]`。",
        "还原成绩：`[2, 3, 3]` → 最低分 **`2`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(
        s, 64, 518, 1152, 112,
        "500 万大数据两招保命：① **使用 `scanf / printf`** 防止 `cin` 读入超时；\n"
        "② 边读入边做 `b[i] = x - prev`，**只开 1 个 `int b[]` 数组**（`5 × 10^6 × 4 B` 约 `20 MB`），内存轻松稳过！",
        tone="amber", size=20,
    )
    ftr(s, 22)


# =====================================================================
# 第 23 页：P2367 完整代码 1/3
# =====================================================================
def slide_23_p2367_code1(prs):
    s = add_blank_slide(prs)
    hdr(s, "05 · 例题 3 代码 1/3", "P2367 完整代码：快读与边读边建差分")

    add_code_box(
        s, 64, 152, 684, P2367_CODE[:16],
        title="p2367_scores.cpp (1/3)", hl_lines=[2, 4, 14],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 774, 152, 442, 252, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 802, 174, 386, 32, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 214, 386, 176, [
        "第 4 行：仅开 `b[]` 省一半内存。",
        "第 9 行：`prev` 存上一个数（初值 `0`）。",
        "第 14–15 行：作差后更新 `prev = x`。",
    ], size=19.5, space_after=10, line_spacing=1.34)

    add_card(s, 774, 420, 442, 210, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 802, 442, 386, 30, "变量快照（`a = [1, 1, 1]`）", size=21, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 802, 480, 386, 132,
        headers=["`i`", "`x`", "`prev`", "`b[i]`"],
        rows=[
            ["1", "1", "0", "**1**"],
            ["2", "1", "1", "**0**"],
            ["3", "1", "1", "**0**"],
        ],
        col_widths=[76, 86, 110, 114],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER] * 4,
    )
    ftr(s, 23)


# =====================================================================
# 第 24 页：P2367 完整代码 2/3
# =====================================================================
def slide_24_p2367_code2(prs):
    s = add_blank_slide(prs)
    hdr(s, "05 · 例题 3 代码 2/3", "P2367 完整代码：执行 p 次 O(1) 区间加")

    add_code_box(
        s, 64, 152, 684, P2367_CODE[16:23],
        title="p2367_scores.cpp (2/3)", hl_lines=[5, 6],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=17, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 444, 684, 188, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 458, 624, 30, "样例差分标记快照（初始 `b = [0, 1, 0, 0, 0]`）", size=21, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 532, ["0", "2", "1", "-1", "-1"],
        cell_w=104, cell_h=50, gap=16,
        indices=["b[0]", "b[1]", "b[2]", "b[3]", "b[4]"],
        tones=["slate", "mint", "mint", "pink", "pink"], size=22,
        center_in=(94, 624), index_size=16,
    )
    add_text(s, 94, 594, 624, 28, "经过 `[1,2]+1` 与 `[2,3]+1` 后，`b[4]` 安全承接越界减法！", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 774, 152, 442, 250, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 802, 174, 386, 32, "逐行要点解析", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 214, 386, 174, [
        "第 20 行：`scanf` 读入 `l, r, v`。",
        "第 21–22 行：两行完成整段加 `v`。",
        "若要区间减 `v`，直接传 `-v` 即可。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34)

    add_card(s, 774, 418, 442, 214, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 802, 440, 386, 32, "最易错下标检查", size=22.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 480, 386, 138, [
        "右端写 **`b[r+1] -= v`**，勿漏 `+1`！",
        "若未保证 `l ≤ r`，先 `swap(l, r)`。",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.34)
    ftr(s, 24)


# =====================================================================
# 第 25 页：P2367 完整代码 3/3
# =====================================================================
def slide_25_p2367_code3(prs):
    s = add_blank_slide(prs)
    hdr(s, "05 · 例题 3 代码 3/3", "P2367 完整代码：前缀和还原与求最小值")

    add_code_box(
        s, 64, 152, 684, P2367_CODE[23:],
        title="p2367_scores.cpp (3/3)", hl_lines=[1, 4, 6],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=24, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 520, 684, 112, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 538, 624, 30, "总复杂度：`O(n + p)`（约 `10^7` 次基本操作）", size=21, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 94, 574, 624, 42, "样例还原：`cur` 依次为 `2 → 3 → 3`，最终输出最小值 **`2`**！", size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 774, 152, 442, 250, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 802, 174, 386, 32, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 802, 214, 386, 174, [
        "第 24 行：`cur` 累加还原 `a[i]`。",
        "第 27–29 行：同步打擂台更新 `ans`。",
        "第 31 行：`printf` 输出，零多余数组。",
    ], size=19.5, space_after=10, line_spacing=1.34)

    add_card(s, 774, 418, 442, 214, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 802, 440, 386, 32, "关于 `ans = 1e9` 的提醒", size=22, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 802, 480, 386, 134,
        "本题最大成绩 `≤ 5 × 10^8`，`1e9` 安全。\n"
        "遇到**通用大数题**，改用 `INT_MAX` 或 `ll` 版本的 `4e18`！",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )
    ftr(s, 25)


# =====================================================================
# 第 26 页：二维差分 4 角点原理图
# =====================================================================
def slide_26_diff_2d(prs):
    s = add_blank_slide(prs)
    hdr(s, "06 · 二维差分核心", "4 个角点操控整个矩形：子矩阵全部 +v")

    add_card(s, 64, 152, 520, 480, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 88, 174, 472, 32, "目标矩形 `(2, 2) ~ (3, 3)` 全部 `+v`", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_grid(
        s, 126, 226,
        [
            ["", "", "", ""],
            ["", "+v", "", "-v"],
            ["", "", "", ""],
            ["", "-v", "", "+v"],
        ],
        cell_size=68, gap=7,
        highlights={
            (1, 1): "mint", (1, 2): "sky", (2, 1): "sky", (2, 2): "sky",
            (1, 3): "pink", (3, 1): "pink", (3, 3): "amber",
        },
        row_labels=["1", "2", "3", "4"], col_labels=["1", "2", "3", "4"],
        font_size=21, label_size=16,
    )
    add_text(s, 88, 560, 472, 50, "左上绿 `+v` 开启，右上/左下粉 `-v` 截断，\n右下橙 `+v` 补回被减了 2 次的右下区域！", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_card(s, 616, 152, 600, 480, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 648, 180, 536, 34, "二维差分修改固定 4 行（牢记符号！）", size=23, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 648, 228, 536,
        [
            "d[x1][y1]         += v; // 左上",
            "d[x1][y2 + 1]     -= v; // 右上",
            "d[x2 + 1][y1]     -= v; // 左下",
            "d[x2 + 1][y2 + 1] += v; // 右下",
        ],
        title="diff_2d_add.cpp (O(1))", hl_lines=[1, 4],
        size_px=18.0, line_h_px=29.5, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_bullets(s, 648, 424, 536, 186, [
        "口诀：**左上不变加，单边 `+1` 减，双边 `+1` 加回！**",
        "每次修改矩阵仅 **4 次赋值 `O(1)`**，与矩形大小无关。",
        "贴边访问 `n+1`，务必开 `Maxn + 5`！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=14)
    ftr(s, 26)


# =====================================================================
# 第 27 页：二维差分原地前缀和还原
# =====================================================================
def slide_27_diff_2d_restore(prs):
    s = add_blank_slide(prs)
    hdr(s, "06 · 二维差分还原", "全部标记打完后，一遍二维前缀和原地还原")

    add_card(s, 64, 152, 1152, 262, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 172, 1088, 30, "验证上页：只改 4 角点 `(2,2)+1, (2,4)-1, (4,2)-1, (4,4)+1`，原地做二维前缀和", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_grid(
        s, 240, 214,
        [
            ["0", "0", "0", "0"],
            ["0", "1", "0", "-1"],
            ["0", "0", "0", "0"],
            ["0", "-1", "0", "1"],
        ],
        cell_size=40, gap=6,
        highlights={(1, 1): "mint", (1, 3): "pink", (3, 1): "pink", (3, 3): "amber"},
        font_size=17, label_size=16,
    )
    add_arrow(s, 476, 302, 764, 302, color=T.PRIMARY, width_px=3.2)
    add_text(s, 476, 256, 288, 34, "一遍二维前缀和原地还原", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_grid(
        s, 816, 214,
        [
            ["0", "0", "0", "0"],
            ["0", "1", "1", "0"],
            ["0", "1", "1", "0"],
            ["0", "0", "0", "0"],
        ],
        cell_size=40, gap=6,
        highlights={(1, 1): "sky", (1, 2): "sky", (2, 1): "sky", (2, 2): "sky"},
        font_size=17, label_size=16,
    )

    add_card(s, 64, 438, 1152, 194, tone="mint", radius=16)
    add_text(s, 96, 458, 1088, 32, "原地还原核心代码（覆盖 `d[i][j]` 省掉第二张二维数组！）", size=22, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 96, 502, 1088,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 1; j <= n; j++)",
            "        d[i][j] += d[i - 1][j] + d[i][j - 1] - d[i - 1][j - 1];",
        ],
        title="restore_2d.cpp (O(n^2))", hl_lines=[3],
        size_px=18.5, line_h_px=28.0, head_h=34, pad_y=8, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    ftr(s, 27)


# =====================================================================
# 第 28 页：例题 4 审题（P3397）
# =====================================================================
def slide_28_p3397_intro(prs):
    s = add_blank_slide(prs)
    hdr(s, "06 · 例题 4 审题", "洛谷 P3397：地毯（批量矩形覆盖统计）")

    add_card(s, 64, 152, 552, 336, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 492, 34, "题目描述（`n, m ≤ 1000`）", size=23, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 228, 492, 238, [
        "在 `n × n` 的空地上，铺上 `m` 张矩形地毯。",
        "第 `k` 张覆盖 **`(x1, y1)`** 到 **`(x2, y2)`**。",
        "所有地毯铺完后，输出**每个格子被覆盖了几次**。",
        "每铺一张 = 给整个子矩阵 **`+1`**，标准的二维差分！",
    ], size=20.5, space_after=14)

    add_card(s, 648, 152, 568, 336, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 678, 178, 508, 34, "小样例可视化（`n = 2, m = 2`）", size=23, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 678, 250, 276, 150, "地毯 1：`(1, 1) ~ (2, 2)`\n地毯 2：`(1, 2) ~ (2, 2)`\n右侧为最终覆盖次数：", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.65)
    add_grid(
        s, 976, 250,
        [
            ["1", "2"],
            ["1", "2"],
        ],
        cell_size=76, gap=8,
        highlights={(0, 0): "sky", (1, 0): "sky", (0, 1): "amber", (1, 1): "amber"},
        row_labels=["1", "2"], col_labels=["1", "2"],
        font_size=26, label_size=16,
    )
    add_text(s, 678, 434, 508, 32, "输出每行用空格隔开，行末直接换行！", size=19, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 518, 1152, 112,
        "复杂度对比：逐格暴力铺地毯最坏 **`O(m × n^2) = 10^9`**，容易超时；\n"
        "二维差分每张地毯只需 4 次操作，总复杂度降至 **`O(m + n^2)` 约 `10^6`**，瞬间 AC！",
        tone="mint", size=20.5,
    )
    ftr(s, 28)


# =====================================================================
# 第 29 页：P3397 完整代码 1/3
# =====================================================================
def slide_29_p3397_code1(prs):
    s = add_blank_slide(prs)
    hdr(s, "06 · 例题 4 代码 1/3", "P3397 完整代码：数组定义与四角点函数")

    add_code_box(
        s, 64, 152, 696, P3397_CODE[:11],
        title="p3397_carpet.cpp (1/3)", hl_lines=[5, 7, 8, 9, 10],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 526, 696, 106, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 544, 636, 70, "封装 `add(x1, y1, x2, y2, v)` 的大好处：\n不仅铺地毯调用 `add(..., 1)`，**二维非零初始化**也能直接复用！", size=19.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_card(s, 786, 152, 430, 250, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 812, 174, 378, 32, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 812, 214, 378, 174, [
        "第 4 行：二维数组留 `+ 5` 防越界。",
        "第 5 行：通用参数 `v`，加减通用。",
        "第 7–10 行：按“加减减加”打标记。",
    ], size=19.5, space_after=10, line_spacing=1.34)

    add_card(s, 786, 418, 430, 214, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 812, 440, 378, 32, "符号自检小口诀", size=22, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 812, 480, 378, 134,
        "4 项坐标中 `+1` 数量对应符号：\n"
        "• `0` 个 `+1` → **`+v`**\n"
        "• `1` 个 `+1` → **`-v`**（共 2 项）\n"
        "• `2` 个 `+1` → **`+v`**",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )
    ftr(s, 29)


# =====================================================================
# 第 30 页：P3397 完整代码 2/3
# =====================================================================
def slide_30_p3397_code2(prs):
    s = add_blank_slide(prs)
    hdr(s, "06 · 例题 4 代码 2/3", "P3397 完整代码：读入并批量铺设地毯")

    add_code_box(
        s, 64, 152, 696, P3397_CODE[11:21],
        title="p3397_carpet.cpp (2/3)", hl_lines=[5, 8, 9],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=12, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 512, 696, 120, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 530, 636, 30, "样例 2 张地毯打标后的 `d[1..3][1..3]`", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 94, 562, 636, 56,
        "地毯 1 `(1,1)~(2,2)` + 地毯 2 `(1,2)~(2,2)`\n"
        "打标后：`d[1][1]=1, d[1][2]=1, d[1][3]=-2, ...`",
        size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    add_card(s, 786, 152, 430, 250, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 812, 174, 378, 32, "逐行要点解析", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 812, 214, 378, 174, [
        "第 15 行：读入网格 `n` 与地毯数 `m`。",
        "第 16–21 行：循环读角点并打标记。",
        "整段循环耗时仅 `O(m)`，极快！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34)

    add_card(s, 786, 418, 430, 214, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 812, 440, 378, 32, "注意！若题目给的坐标乱序", size=21.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 812, 480, 378, 134,
        "若未保证 `x1 ≤ x2, y1 ≤ y2`，\n"
        "先 `if (x1 > x2) swap(x1, x2);`，`y` 同理！",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )
    ftr(s, 30)


# =====================================================================
# 第 31 页：P3397 完整代码 3/3
# =====================================================================
def slide_31_p3397_code3(prs):
    s = add_blank_slide(prs)
    hdr(s, "06 · 例题 4 代码 3/3", "P3397 完整代码：原地前缀和还原并输出")

    add_code_box(
        s, 64, 152, 696, P3397_CODE[21:],
        title="p3397_carpet.cpp (3/3)", hl_lines=[4, 5, 6],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=22, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 496, 696, 136, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 514, 636, 30, "样例最终还原输出核对（`n = 2`）", size=21, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 94, 550, 636, 66,
        "• `d[1][1]=1`、`d[1][2]=1+1=2`（第一行输出：`1 2`）\n"
        "• `d[2][1]=1`、`d[2][2]=2`（第二行输出：`1 2`，完全吻合！）",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 786, 152, 430, 250, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 812, 174, 378, 32, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 812, 214, 378, 174, [
        "第 22–23 行：正序双重扫描 `1..n`。",
        "第 25–26 行：原地还原为覆盖次数。",
        "第 27 行：三目控制空格与换行。",
    ], size=19.5, space_after=10, line_spacing=1.34)

    add_card(s, 786, 418, 430, 214, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 812, 440, 378, 32, "常见变式提醒", size=22, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 812, 480, 378, 134,
        "若带大权重 `v`，把 `d[][]` 改 **`long long`**。\n"
        "若输出量达 `10^6`，可关同步或用 `printf`。",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )
    ftr(s, 31)


# =====================================================================
# 第 32 页：原数组非零时的两种初始化写法
# =====================================================================
def slide_32_init_methods(prs):
    s = add_blank_slide(prs)
    hdr(s, "07 · 初始化双写法", "原数组非零时，差分数组怎么初始化？")

    add_card(s, 64, 152, 560, 360, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 178, 500, 34, "写法 A：定义法（一维最直观）", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 94, 228, 500,
        [
            "// a[0] 默认 0",
            "for (int i = 1; i <= n; i++)",
            "    b[i] = a[i] - a[i - 1];",
        ],
        title="init_def.cpp (一维)", hl_lines=[3],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_bullets(s, 94, 388, 500, 108, [
        "优点：只需 1 次循环，速度极快（P2367 同款）。",
        "缺点：推广到二维要写 4 项公式，易错。",
    ], size=19.5, space_after=10)

    add_card(s, 656, 152, 560, 360, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 178, 500, 34, "写法 B：单格修改法（一二维通吃！）", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 686, 228, 500,
        [
            "// 把 (i, j) 当成 1×1 矩形修改！",
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 1; j <= m; j++)",
            "        add(i, j, i, j, a[i][j]);",
        ],
        title="init_universal.cpp (通用)", hl_lines=[4],
        size_px=17.5, line_h_px=27.5, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_bullets(s, 686, 404, 500, 96, [
        "优点：**零记忆负担！** 一维调用 `add(i, i, a[i])`。",
        "直接复用修改函数，**彻底告别二维初始化手滑**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(
        s, 64, 538, 1152, 92,
        "实战建议：**一维大数据（如 `n=5×10^6`）用写法 A 边读边差；**\n**二维题无脑用写法 B 调用 `add(i, j, i, j, x)`！**",
        tone="sky", size=20.5,
    )
    ftr(s, 32)


# =====================================================================
# 第 33 页：离线串联流水线（差分 + 前缀和）
# =====================================================================
def slide_33_pipeline(prs):
    s = add_blank_slide(prs)
    hdr(s, "07 · 离线串联流水线", "先批量差分修改，再前缀和区间查询！")

    # 顶层三步流程图
    add_card(s, 64, 150, 1152, 166, tone="sky", radius=16)
    add_text(s, 96, 168, 1088, 30, "经典离线题型：“先做 `m` 次区间加减，再做 `q` 次区间求和” → 总复杂度 **`O(m + n + q)`**", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    boxes = [
        ("第 1 步", "差分批量打标记", "O(m)", "mint", 112),
        ("第 2 步", "1 遍前缀和还原 a[]", "O(n)", "sky", 472),
        ("第 3 步", "再 1 遍前缀和建 s[]", "O(n + q)", "violet", 832),
    ]
    for tag, title, comp, tone, x in boxes:
        tn = T.TONES[tone]
        add_rect(s, x, 212, 336, 86, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=14)
        add_text(s, x + 12, 222, 312, 32, f"{tag}：{title}", size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 12, 256, 312, 30, comp, size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_arrow(s, 452, 255, 468, 255, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 812, 255, 828, 255, color=T.PRIMARY, width_px=2.8)

    # 左下代码，右下手算样例
    add_code_box(
        s, 64, 338, 636,
        [
            "// 1. 批量区间加减 O(m)",
            "b[l] += v; b[r + 1] -= v;",
            "// 2. 还原最终数组 a[] O(n)",
            "for (int i = 1; i <= n; i++)",
            "    a[i] = a[i - 1] + b[i];",
            "// 3. 再做前缀和答区间和 O(n + q)",
            "for (int i = 1; i <= n; i++)",
            "    s[i] = s[i - 1] + a[i];",
        ],
        title="diff_then_prefix.cpp", hl_lines=[2, 5, 8],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 726, 338, 490, 294, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 756, 362, 430, 32, "串联手算快照（`n = 4`）", size=22, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 756, 404, 430, 158,
        headers=["数组", "1", "2", "3", "4"],
        rows=[
            ["差分 `b[]`", "+2", "+3", "0", "-2"],
            ["还原 `a[]`", "2", "5", "5", "3"],
            ["前缀 `s[]`", "2", "7", "12", "15"],
        ],
        col_widths=[146, 71, 71, 71, 71],
        header_size=18, cell_size=18,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["mint", "sky", "violet"],
    )
    add_text(s, 756, 576, 430, 42, "查 `[2,4]`：`s[4]-s[1] = 15-2 =` **`13`**！", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    ftr(s, 33)


# =====================================================================
# 第 34 页：四大模型选型对比表
# =====================================================================
def slide_34_compare(prs):
    s = add_blank_slide(prs)
    hdr(s, "07 · 全景对照表", "前缀和 vs 差分：四大模型一眼选对")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["模型", "擅长操作", "预处理 / 修改", "查询 / 还原", "代表例题"],
        rows=[
            ["一维前缀和", "静态区间求和", "预处理 `O(n)`", "单次查询 **`O(1)`**", "P8218 求区间和"],
            ["二维前缀和", "静态子矩阵求和", "预处理 `O(nm)`", "单次查询 **`O(1)`**", "P2004 领地选择"],
            ["一维差分", "批量区间加减", "单次修改 **`O(1)`**", "统一还原 `O(n)`", "P2367 语文成绩"],
            ["二维差分", "批量子矩阵加减", "单次修改 **`O(1)`**", "统一还原 `O(nm)`", "P3397 地毯"],
        ],
        col_widths=[196, 232, 246, 232, 246],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint", "amber"],
    )

    add_callout(
        s, 64, 530, 1152, 102,
        "局限提示：前缀和与差分只适合**“离线静态”**（改和查不穿插）。\n"
        "若题目要求**一边动态修改、一边实时查区间和** → 就要请出第 16 讲的**树状数组 / 线段树**（均 `O(log n)`）！",
        tone="violet", size=20,
    )
    ftr(s, 34)


# =====================================================================
# 第 35 页：结构化避坑卡 1/3（避坑 1 & 2）
# =====================================================================
def slide_35_pitfalls1(prs):
    s = add_blank_slide(prs)
    hdr(s, "08 · 避坑指南 1/3", "一维前缀和最常见的两个低级 Bug")

    pitfall_card(
        s, 64, 152, 560, 480, "1", "用 0-indexed 导致越界", "pink",
        cause="习惯从 `0` 开始存数组，查询 `l = 0` 时访问了 `s[-1]`。",
        wrong="`for (int i = 0; i < n; i++)` 且 `s[r] - s[l - 1]`",
        right="统一 `i = 1..n`，全局 `s[0] = 0` 当哨兵！",
        check="前缀和与差分一律从下标 `1` 开始！",
    )
    pitfall_card(
        s, 656, 152, 560, 480, "2", "查询漏减左端点 a[l]", "amber",
        cause="把区间 `[l, r]` 误想成减 `s[l]`，结果把 `a[l]` 也一起减掉了。",
        wrong="`ll ans = s[r] - s[l];`",
        right="`ll ans = s[r] - s[l - 1];`",
        check="用 `[k, k]` 代入：必得 `s[k] - s[k-1] = a[k]`！",
    )
    ftr(s, 35)


# =====================================================================
# 第 36 页：结构化避坑卡 2/3（避坑 3 & 4）
# =====================================================================
def slide_36_pitfalls2(prs):
    s = add_blank_slide(prs)
    hdr(s, "08 · 避坑指南 2/3", "差分边界与二维容斥的两个低级 Bug")

    pitfall_card(
        s, 64, 152, 560, 480, "3", "差分数组没留 + 5 余量", "pink",
        cause="贴边操作 `r = n` 时，`b[r + 1]` 写进 `b[n + 1]` 直接越界。",
        wrong="`int b[Maxn];` / `int d[n+1][n+1];`",
        right="`int b[Maxn+5];`、`int d[Maxn+5][Maxn+5];`",
        check="见 `r+1` 或 `x2+1`，开 `Maxn + 5`！",
    )
    pitfall_card(
        s, 656, 152, 560, 480, "4", "二维容斥最后一项符号反", "amber",
        cause="构造和查询都在抵消重算，最容易把角点 `+ / -` 写反。",
        wrong="查询末项写成 `- s[x1 - 1][y1 - 1]`",
        right="构造减左上角；查询/修改**补回**对应角！",
        check="用 `1×1` 小矩阵手算一遍，5 秒验出符号！",
    )
    ftr(s, 36)


# =====================================================================
# 第 37 页：结构化避坑卡 3/3（避坑 5 & 6）
# =====================================================================
def slide_37_pitfalls3(prs):
    s = add_blank_slide(prs)
    hdr(s, "08 · 避坑指南 3/3", "负权初值与整数溢出的两个低级 Bug")

    pitfall_card(
        s, 64, 152, 560, 480, "5", "P2004 最大值初值设成 0", "violet",
        cause="地图全为负数时，没有任何子矩阵和 `> 0`，更新被跳过。",
        wrong="`ll best = 0;`",
        right="`ll best = -4000000000000000000LL;`",
        check="求最大值先问自己：答案可能是负数吗？",
    )
    pitfall_card(
        s, 656, 152, 560, 480, "6", "前缀和忘开 long long", "sky",
        cause="单元素不爆 `int`，但 `10^5` 个累加可达 `10^{10} ~ 10^{14}`。",
        wrong="`int s[Maxn + 5];`、`int ans = s[r] - s[l - 1];`",
        right="`ll s[Maxn + 5];`、`ll ans = s[r] - s[l - 1];`",
        check="凡“求和”，`s[]` 与 `ans` 无脑开 `ll`！",
    )
    ftr(s, 37)


# =====================================================================
# 第 38 页：总结与课后必刷题单
# =====================================================================
def slide_38_summary(prs):
    s = add_blank_slide(prs)
    hdr(s, "09 · 总结与练习", "一页回顾第 7 讲 & 洛谷课后必刷题单")

    add_card(s, 64, 152, 552, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 178, 492, 34, "本讲核心速记", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 226, 492, 314, [
        "**一维前缀和**：`s[i]=s[i-1]+a[i]`，区间 `s[r]-s[l-1]`。",
        "**二维前缀和**：容斥拼图，减 `x1-1, y1-1` 补左上角。",
        "**一维差分**：`b[l]+=v; b[r+1]-=v;`，前缀和还原。",
        "**二维差分**：4 角点打标记，原地前缀和还原。",
        "**保命铁律**：1-indexed、`Maxn + 5`、求和开 `ll`。",
    ], size=19.5, space_after=13)

    add_card(s, 648, 152, 568, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 678, 178, 508, 34, "洛谷课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 678, 226, 508, 266,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P8218", "求区间和", "一维前缀和模板"],
            ["P2004", "领地选择", "二维前缀和 + 负权"],
            ["P2367", "语文成绩", "一维差分 + 快读"],
            ["P3397", "地毯", "二维差分 4 角点"],
            ["P1719", "最大加权矩形", "二维前缀和枚举"],
        ],
        col_widths=[108, 184, 216],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 678, 506, 508, 42,
        "下一讲预告（第 8 讲）：**贪心算法**",
        size=20.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 586, 1152, 64,
        "终极口诀：静态求和找前缀和，批量加减找差分，一律从下标 `1` 开始写，开 `Maxn + 5` 与 `ll`！",
        tone="mint", size=20,
    )
    ftr(s, 38)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_motivation,
        slide_04_prefix_1d,
        slide_05_prefix_1d_core,
        slide_06_prefix_1d_safety,
        slide_07_p8218_intro,
        slide_08_p8218_code1,
        slide_09_p8218_code2,
        slide_10_prefix_2d_def,
        slide_11_prefix_2d_build,
        slide_12_prefix_2d_query,
        slide_13_prefix_2d_compare,
        slide_14_p2004_intro,
        slide_15_p2004_coord,
        slide_16_p2004_code1,
        slide_17_p2004_code2,
        slide_18_p2004_code3,
        slide_19_diff_1d_intro,
        slide_20_diff_1d_op,
        slide_21_diff_1d_superpose,
        slide_22_p2367_intro,
        slide_23_p2367_code1,
        slide_24_p2367_code2,
        slide_25_p2367_code3,
        slide_26_diff_2d,
        slide_27_diff_2d_restore,
        slide_28_p3397_intro,
        slide_29_p3397_code1,
        slide_30_p3397_code2,
        slide_31_p3397_code3,
        slide_32_init_methods,
        slide_33_pipeline,
        slide_34_compare,
        slide_35_pitfalls1,
        slide_36_pitfalls2,
        slide_37_pitfalls3,
        slide_38_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
