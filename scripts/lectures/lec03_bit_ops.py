"""生成第 3 讲 PPTX：位运算与二进制思维（CinnamoFan 天空浅蓝白主题，20 页）."""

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
    add_header,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 3 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "03-位运算与二进制思维.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# 注意：正文中异或运算符 ^ 前后必须留空格，以免被 _SUP_RE 误转为上标！
# =====================================================================
LOWBIT_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int lowbit(int x)",
    "{",
    "    return x & (-x);",
    "}",
    "int countOnes(int x)",
    "{",
    "    int cnt = 0;",
    "    while (x > 0)",
    "    {",
    "        x -= lowbit(x);",
    "        cnt++;",
    "    }",
    "    return cnt;",
    "}",
    "bool isPow2(int x)",
    "{",
    "    return x > 0 && (x & (x - 1)) == 0;",
    "}",
    "int main()",
    "{",
    "    int x;",
    "    cin >> x;",
    "    cout << countOnes(x) << ' ';",
    "    cout << isPow2(x) << '\\n';",
    "    return 0;",
    "}",
]

P1100_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    unsigned int n;",
    "    cin >> n;",
    "    unsigned int hi = n >> 16;",
    "    unsigned int lo = n << 16;",
    "    unsigned int ans = hi | lo;",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1469_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int n, x, ans = 0;",
    "    scanf(\"%d\", &n);",
    "    for (int i = 0; i < n; i++)",
    "    {",
    "        scanf(\"%d\", &x);",
    "        ans ^= x;",
    "    }",
    "    printf(\"%d\\n\", ans);",
    "    return 0;",
    "}",
]

SUBSET_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 20",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, target;",
    "    cin >> n >> target;",
    "    for (int i = 0; i < n; i++)",
    "        cin >> a[i];",
    "    int ans = 0;",
    "    for (int mask = 0; mask < (1 << n); mask++)",
    "    {",
    "        int sum = 0;",
    "        for (int i = 0; i < n; i++)",
    "            if ((mask >> i) & 1)",
    "                sum += a[i];",
    "        if (sum == target)",
    "            ans++;",
    "    }",
    "    cout << ans << '\\n';",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 03 讲", tone="sky", size=15)

    add_text(
        s, 72, 208, 660, 134,
        "位运算与\n二进制思维",
        size=52, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 366, 620, 34,
        "Bitwise Operations & Binary Thinking",
        size=20, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 64,
        "把整数看成一排 0/1 开关，掌握六大位运算、`lowbit`、\n异或消消乐，以及用二进制整数枚举全部子集。",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.55,
    )

    add_chip(s, 72, 536, 148, 38, "六大位运算", tone="sky", size=15)
    add_chip(s, 234, 536, 158, 38, "lowbit 与异或", tone="mint", size=15)
    add_chip(s, 406, 536, 174, 38, "二进制子集枚举", tone="violet", size=15)

    add_text(
        s, 72, 642, 600, 30,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=15, color=T.TEXT_MUTED,
    )

    # 右侧预览卡：8 位开关条
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 774, 212, 406, 24, "一个整数 = 一排独立开关（1 开 / 0 关）", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 272, ["1", "0", "1", "1", "0", "1", "0", "0"],
        cell_w=44, cell_h=50, gap=7,
        indices=["7", "6", "5", "4", "3", "2", "1", "0"],
        tones=["sky", "white", "sky", "sky", "white", "mint", "white", "white"], size=20,
        center_in=(742, 470),
    )
    add_text(s, 774, 338, 406, 28, "最低位的 1：第 2 位 → `lowbit = 2^2 = 4`", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 796, 392, 362, 84, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.4, radius=14)
    add_text(s, 808, 404, 338, 60, "异或消消乐：`a ^ a = 0`，`a ^ 0 = a`\n子集压缩：`mask ∈ [0, 2^n - 1]`", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48)

    add_chip(s, 804, 514, 346, 38, "配套两道洛谷经典：P1100 & P1469", tone="amber", size=14.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "掌握六大位运算符", "看懂 `&`、`|`、`^`、`~`、`<<`、`>>`\n的按位规则、直觉与优先级坑。", "sky", 64, 158),
        ("02", "读写与翻转第 k 位", "用 4 个一行公式完成判奇偶、\n查位、置 1、清 0 与翻转。", "violet", 656, 158),
        ("03", "`lowbit` 与异或性质", "理解补码与 `x & (-x)`，\n用异或 `a ^ a = 0` 秒杀找落单题。", "mint", 64, 348),
        ("04", "二进制表示与枚举子集", "用一个整数 `mask` 记录选或不选，\n优雅衔接后续状压 DP 与 Trie。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 26, 512, num, title,
            tone=tone, r=20, num_size=16, title_size=21,
        )
        add_text(s, x + 80, y + 26 + rh + 10, 452, 68, desc, size=18, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(
        s, 64, 548, T.CONTENT_W, 86,
        "两道配套实战例题：洛谷 P1100《高低位交换》（移位与或）  +  洛谷 P1469《找筷子》（异或 O(1) 空间）\n"
        "目标：不仅记住公式，更真正建立「把状态装进二进制位里」的竞赛思维。",
        tone="sky", size=17.0,
    )
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_binary_switches(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 二进制直觉", "计算机眼里的整数：一排从 0 开始编号的开关")

    add_card(s, 64, 154, 1152, 286, title="例子：整数 `13` 的 8 位二进制表示 `00001101`", tone="white", accent_top=T.PRIMARY)

    # 位权重标签（对齐到每一个格子）
    weights = ["128", "64", "32", "16", "8", "4", "2", "1"]
    bits = ["0", "0", "0", "0", "1", "1", "0", "1"]
    tones = ["white", "white", "white", "white", "sky", "mint", "white", "violet"]
    sx, cw, gap = 228, 92, 12
    for i, wt in enumerate(weights):
        add_text(s, sx + i * (cw + gap), 218, cw, 24, f"位权 {wt}", size=14, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_array_strip(
        s, sx, 280, bits,
        cell_w=cw, cell_h=68, gap=gap,
        indices=["第 7 位", "第 6 位", "第 5 位", "第 4 位", "第 3 位", "第 2 位", "第 1 位", "第 0 位"],
        tones=tones, size=26,
    )
    add_text(
        s, 92, 374, 1096, 42,
        "`13 = 1 × 8 + 1 × 4 + 0 × 2 + 1 × 1 = 2^3 + 2^2 + 2^0`",
        size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 468, 560, 154,
        "**核心约定**\n最右边那一位永远叫 **第 0 位**，位权是 `2^0 = 1`；\n往左第 `k` 位的位权就是 `2^k`。",
        tone="sky", size=17.0,
    )
    add_callout(
        s, 656, 468, 560, 154,
        "**为什么学位运算？**\nCPU 直接按位并行操作，速度极快；\n更是**树状数组、状压 DP、0-1 Trie** 的共同地基！",
        tone="mint", size=17.0,
    )
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_operators(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 六大位运算符", "一张表看懂全部 6 个位运算符")

    add_table(
        s, 64, 152, T.CONTENT_W, 386,
        ["运算符", "名称", "逐位规则（对每位独立计算）", "极小例子（二进制）"],
        [
            ["&", "按位与 (AND)", "两位都为 1，结果才为 1；否则为 0", "`1100 & 1010 = 1000` (12 & 10 = 8)"],
            ["|", "按位或 (OR)", "两位只要有一个 1，结果就是 1", "`1100 | 1010 = 1110` (12 | 10 = 14)"],
            ["^", "按位异或 (XOR)", "两位不同为 1，相同为 0", "`1100 ^ 1010 = 0110` (12 ^ 10 = 6)"],
            ["~", "按位取反 (NOT)", "每一位 0 变 1，1 变 0（含符号位！）", "`~0 = -1`（补码全 1）"],
            ["<<", "左移 (SHL)", "整体左移 k 位，右侧补 0（相当于 ×2^k）", "`5 << 2 = 20`（101 → 10100）"],
            [">>", "右移 (SHR)", "整体右移 k 位，丢弃末位（非负即 ÷2^k）", "`13 >> 1 = 6`（1101 → 110）"],
        ],
        col_widths=[120, 210, 442, 380],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet", "pink", "amber", "slate"],
        col_code=[True, False, False, False],
        header_size=16.5,
        cell_size=15.5,
    )

    add_callout(
        s, 64, 566, T.CONTENT_W, 68,
        "三字口诀：**`&` 都 1 才 1  ·  `|` 有 1 就 1  ·  `^` 不同为 1**",
        tone="sky", size=19.0,
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_bitwise_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 极小手推", "对齐看每一位：`a = 12 (1100)` 与 `b = 10 (1010)`")

    add_card(s, 64, 152, 1152, 480, title="上下逐位对齐计算（只看同一列！）", tone="white", accent_top=T.PRIMARY)

    rows = [
        ("a = 12", ["1", "1", "0", "0"], ["sky", "sky", "white", "white"], "十进制 12", 218),
        ("b = 10", ["1", "0", "1", "0"], ["sky", "white", "sky", "white"], "十进制 10", 282),
        ("a & b", ["1", "0", "0", "0"], ["mint", "white", "white", "white"], "= 8（只有第 3 位都是 1）", 374),
        ("a | b", ["1", "1", "1", "0"], ["amber", "amber", "amber", "white"], "= 14（只有第 0 位全为 0）", 446),
        ("a ^ b", ["0", "1", "1", "0"], ["white", "violet", "violet", "white"], "= 6（第 2、1 位不同！）", 518),
    ]
    for label, vals, tones, note, ry in rows:
        add_text(s, 128, ry, 180, 52, f"`{label}`", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT)
        add_array_strip(s, 344, ry, vals, cell_w=72, cell_h=52, gap=14, tones=tones, size=24)
        add_text(s, 710, ry, 460, 52, note, size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    # 分隔横线
    add_rect(s, 140, 352, 1000, 2, fill=T.LINE, border=None)

    add_text(
        s, 128, 588, 1024, 28,
        "发现一个小彩蛋：对于任何两个非负整数，恒有 **`(a & b) + (a | b) == a + b`**！（验证：8 + 14 = 22 = 12 + 10）",
        size=16.0, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_shift_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 移位运算与两大坑", "`<<` 与 `>>` 很好用，但这 2 个坑 90% 的人都踩过")

    # 左：移位图解
    add_card(s, 64, 152, 560, 480, title="左移与右移的直观画面", tone="white", accent_top=T.PRIMARY)
    add_text(s, 88, 206, 512, 26, "`5 = 00101`（2 进制），左移 2 位 `5 << 2`：", size=16.5, color=T.TEXT, bold=True)
    add_array_strip(
        s, 0, 246, ["0", "0", "1", "0", "1"],
        cell_w=64, cell_h=46, gap=10,
        tones=["white", "white", "sky", "white", "sky"], size=20,
        center_in=(64, 560),
    )
    add_text(s, 88, 304, 512, 24, "↓ 整体左移 2 格，右侧补两个 `0` → `20`", size=15, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 338, ["1", "0", "1", "0", "0"],
        cell_w=64, cell_h=46, gap=10,
        tones=["mint", "white", "mint", "amber", "amber"], size=20,
        center_in=(64, 560),
    )

    add_rect(s, 96, 412, 496, 1.5, fill=T.LINE, border=None)
    add_text(s, 88, 434, 512, 26, "`13 = 1101`（2 进制），右移 1 位 `13 >> 1`：", size=16.5, color=T.TEXT, bold=True)
    add_array_strip(
        s, 0, 476, ["1", "1", "0", "1"],
        cell_w=64, cell_h=46, gap=10,
        tones=["sky", "sky", "white", "pink"], size=20,
        center_in=(64, 560),
    )
    add_text(s, 88, 534, 512, 68, "最低位 `1` 被丢掉 → `110`（2 进制）= 6（等价 `13 / 2`）\n**常用**：`1 << k` 就是 `2^k`；`(l + r) >> 1` 求中点。", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.5)

    # 右：两大坑卡片
    add_card(s, 656, 152, 560, 226, title="坑 1：位运算优先级比 `==` 和 `+ -` 还低！", tone="pink", radius=14)
    add_code_box(
        s, 680, 206, 512,
        [
            "if (x & 1 == 0)    // 错！先算 1 == 0",
            "if ((x & 1) == 0)  // 对！养成习惯加括号",
        ],
        title="precedence.cpp", hl_lines=[2], size_px=15.2, line_h_px=27, head_h=30, pad_y=12, show_ln=False,
    )
    add_text(s, 680, 326, 512, 34, "口诀：**凡写 `& | ^ << >>`，外面一律加括号！**", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 406, 560, 226, title="坑 2：`1 << 31` 会爆有符号 `int`！", tone="amber", radius=14)
    add_code_box(
        s, 680, 460, 512,
        [
            "int bad = 1 << 31;       // 溢出！UB",
            "long long ok = 1LL << 31; // 正确：2 的 31 次方",
        ],
        title="shift_overflow.cpp", hl_lines=[2], size_px=15.2, line_h_px=27, head_h=30, pad_y=12, show_ln=False,
    )
    add_text(s, 680, 580, 512, 34, "超过第 30 位时，务必写 **`1LL << k`**（64 位）！", size=15.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_four_tricks(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 高频基本功", "二进制位操作四件套：查、置 1、清 0、翻转")

    add_table(
        s, 64, 152, T.CONTENT_W, 290,
        ["操作目标", "一行代码写法", "原理解析", "结果（x=10, k=2）"],
        [
            ["判断奇偶", "(x & 1) == 1", "最低位是 1 即为奇数，0 为偶数", "10 & 1 = 0（偶）"],
            ["查看第 k 位", "(x >> k) & 1", "把第 k 位右移到最末位，再 `& 1` 取出", "(1010 >> 2) & 1 = 0"],
            ["第 k 位置 1", "x | (1 << k)", "与 `00100` 做或，其他位不变", "1010 | 0100 = 1110 (14)"],
            ["第 k 位清 0", "x & ~(1 << k)", "与 `11011` 做与，其他位不变", "1010 & 1011 = 1010 (10)"],
            ["第 k 位翻转", "x ^ (1 << k)", "0 ^ 1 = 1，1 ^ 1 = 0，其他位异或 0 不变", "1010 ^ 0100 = 1110 (14)"],
        ],
        col_widths=[170, 224, 428, 330],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", "amber", "pink", "violet"],
        col_code=[False, True, False, True],
        header_size=16.5,
        cell_size=15.5,
    )

    add_card(s, 64, 472, 1152, 158, title="把 `x = 10 (1010)` 的第 2 位（目前是 0）翻转成 1", tone="white", accent_left=T.PRIMARY)
    add_array_strip(
        s, 115, 540, ["1", "0", "1", "0"],
        cell_w=60, cell_h=48, gap=10,
        indices=["3", "2", "1", "0"],
        tones=["white", "pink", "white", "white"], size=21,
    )
    add_text(s, 401, 542, 44, 44, "`^`", size=24, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.PRIMARY_DARK)
    add_array_strip(
        s, 461, 540, ["0", "1", "0", "0"],
        cell_w=60, cell_h=48, gap=10,
        indices=["3", "2", "1", "0"],
        tones=["white", "amber", "white", "white"], size=21,
    )
    add_text(s, 747, 542, 44, 44, "`=`", size=24, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.PRIMARY_DARK)
    add_array_strip(
        s, 807, 540, ["1", "1", "1", "0"],
        cell_w=60, cell_h=48, gap=10,
        indices=["3", "2", "1", "0"],
        tones=["white", "mint", "white", "white"], size=21,
    )
    add_text(s, 1093, 542, 72, 44, "= 14", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_lowbit(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 补码与神器 lowbit", "`lowbit(x) = x & (-x)`：一击取出最低位的 1")

    add_card(s, 64, 152, 480, 480, title="为什么 `x & (-x)` 能做到？", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 208, 432, 268,
        [
            "在计算机（补码）里，**`-x = (~x) + 1`**",
            "取反后末尾的 `0` 全变 `1`，最低位 `1` 变 `0`",
            "再 `+ 1` 连锁进位归 `0`，恰好停在最低位 `1`！",
            "高位与原数相反 → 一做 `&`，**只剩最低位的 1！**",
        ],
        size=16.5, space_after=16, line_spacing=1.45,
    )
    add_callout(
        s, 88, 520, 432, 82,
        "例子：`lowbit(12) = 4`\n因为 `12 = 8 + 4`，最低位的 1 代表 **4**！",
        tone="mint", size=16.5,
    )

    add_card(s, 576, 152, 640, 480, title="8 位手推演示：`x = 12`", tone="white", accent_top=T.TONES["violet"]["strong"])
    rows = [
        ("x = 12", ["0", "0", "0", "0", "1", "1", "0", "0"], ["white", "white", "white", "white", "sky", "mint", "white", "white"], 224),
        ("~x", ["1", "1", "1", "1", "0", "0", "1", "1"], ["slate", "slate", "slate", "slate", "slate", "amber", "pink", "pink"], 306),
        ("-x = ~x+1", ["1", "1", "1", "1", "0", "1", "0", "0"], ["slate", "slate", "slate", "slate", "slate", "mint", "white", "white"], 388),
        ("x & (-x)", ["0", "0", "0", "0", "0", "1", "0", "0"], ["white", "white", "white", "white", "white", "mint", "white", "white"], 494),
    ]
    for lbl, vals, tones, ry in rows:
        add_text(s, 594, ry, 146, 50, f"`{lbl}`", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT)
        add_array_strip(s, 756, ry, vals, cell_w=46, cell_h=50, gap=7, tones=tones, size=20)
    add_rect(s, 608, 466, 576, 2, fill=T.LINE, border=None)
    add_chip(s, 662, 566, 468, 42, "结果：`00000100`（2 进制）= 4（精确锁定第 2 位！）", tone="mint", size=15.0)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_lowbit_apps(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · lowbit 实战", "两个高频用法：数二进制 1 的个数 & 判断 2 的幂")

    add_code_box(
        s, 64, 152, 578, LOWBIT_CODE,
        title="lowbit_demo.cpp", hl_lines=[5, 12, 19],
        size_px=13.8, line_h_px=15.6, head_h=26, pad_y=7, h=486,
    )

    add_card(s, 672, 152, 544, 152, title="应用 1：统计二进制里 `1` 的个数", tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 696, 202, 496, 86,
        "每次 `x -= lowbit(x)` 会精准删掉**最右边的一个 1**；\n循环了几次就说明有几个 `1` → 时间 **`O(1 的个数)`**！\n（比赛里也可用 `__builtin_popcount(x)`。）",
        size=15.5, color=T.TEXT, line_spacing=1.45,
    )

    add_card(s, 672, 326, 544, 152, title="应用 2：`O(1)` 判断是否是 2 的幂", tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 696, 376, 496, 86,
        "2 的幂（1, 2, 4, 8...）二进制里**只有一个 `1`**。\n`x & (x - 1)` 恰好删掉最低位的 1：\n若 **`x > 0 && (x & (x - 1)) == 0`**，它就是 2 的幂！",
        size=15.5, color=T.TEXT, line_spacing=1.45,
    )

    add_card(s, 672, 500, 544, 138, title="后续伏笔：第 15 讲《树状数组》", tone="violet", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(
        s, 696, 550, 496, 72,
        "你的算法大全里 `树状数组点修区查` 的核心就是\n`for (int i = x; i <= n; i += lowbit(i))`！",
        size=15.5, color=T.TEXT, line_spacing=1.48,
    )
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_xor_props(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 异或的魔法", "记住异或 `^` 的三大性质，消消乐秒杀一大片题")

    props = [
        ("01", "归零律", "`a ^ a = 0`", "任何数和自己异或，\n每一位都相同，结果全是 `0`！\n**成对出现就会自动抵消。**", "pink"),
        ("02", "恒等律", "`a ^ 0 = a`", "任何数和 `0` 异或，\n所有位原封不动保持不变！\n**所以累异或初值设为 `0`。**", "sky"),
        ("03", "交换与结合律", "`a ^ b = b ^ a`", "先后顺序完全不影响结果！\n`(a ^ b) ^ c = a ^ (b ^ c)`\n**相同数隔再远也能配对！**", "mint"),
    ]
    for i, (num, tit, eq, desc, tone) in enumerate(props):
        x = 64 + i * 394
        add_card(s, x, 160, 364, 306, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 186, 320, num, tit, tone=tone, r=18, num_size=15.5, title_size=21)
        add_rect(s, x + 22, 242, 320, 62, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.4, radius=12)
        add_text(s, x + 28, 242, 308, 62, eq, size=24, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES[tone]["text"])
        add_text(s, x + 24, 324, 316, 120, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 64, 498, 1152, 134, title="消消乐演示：哪怕相同数字不挨着，也会自动消掉！", tone="violet", radius=14)
    add_text(
        s, 88, 550, 1104, 62,
        "`3 ^ 5 ^ 3  =  (3 ^ 3) ^ 5  =  0 ^ 5  =  5`",
        size=28, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["violet"]["text"],
    )
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p1100_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题一 · 题面与思路", "洛谷 P1100 · 高低位交换（移位与按位或）")

    # 左：题面 + unsigned int 重点
    add_card(s, 64, 152, 578, 484, title="题目描述", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 206, 530, 210,
        [
            "给定一个 32 位非负整数 `n`（`0 ≤ n < 2^{32}`）。",
            "把它的 32 位二进制分成**高 16 位**和**低 16 位**两半，互换位置后输出新的十进制整数。",
        ],
        size=17.5, space_after=14, line_spacing=1.5,
    )
    add_callout(
        s, 88, 386, 530, 128,
        "为什么必须用 **`unsigned int`**？\n"
        "1. 范围刚好覆盖 `0 ~ 2^{32} - 1`（`int` 装不下！）\n"
        "2. 右移时高位严格**补 0**，左移自动截断超出 32 位的高位。",
        tone="pink", size=15.5, align=PP_ALIGN.LEFT,
    )
    add_chip(s, 88, 548, 250, 40, "样例输入：`1314520`", tone="sky", size=15.5)
    add_chip(s, 360, 548, 258, 40, "样例输出：`249036820`", tone="mint", size=15.5)

    # 右：32 位高低半区交换图解
    add_card(s, 672, 152, 544, 484, title="可视化：16 位两半互换", tone="white", accent_top=T.TONES["mint"]["strong"])

    add_text(s, 696, 208, 496, 24, "原数 `n`（32 位）：", size=16, color=T.TEXT_SUB, bold=True)
    add_rect(s, 696, 242, 244, 68, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=10)
    add_text(s, 696, 242, 244, 68, "高 16 位 (A)\n0x0014 = 20", size=17, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)
    add_rect(s, 948, 242, 244, 68, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=10)
    add_text(s, 948, 242, 244, 68, "低 16 位 (B)\n0x0ED8 = 3800", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    add_text(s, 696, 336, 244, 30, "`n << 16` → 移到左半边", size=15, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 948, 336, 244, 30, "`n >> 16` → 移到右半边", size=15, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 696, 382, 244, 62, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.8, radius=10)
    add_text(s, 696, 382, 244, 62, "B（高 16 位）", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 948, 382, 244, 62, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.4, radius=10)
    add_text(s, 948, 382, 244, 62, "全 0", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 696, 456, 244, 62, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.4, radius=10)
    add_text(s, 696, 456, 244, 62, "全 0", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 948, 456, 244, 62, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=10)
    add_text(s, 948, 456, 244, 62, "A（低 16 位）", size=16.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 696, 536, 496, 76,
        "两行拼在一起（按位或 `|`）：\n**`ans = (n >> 16) | (n << 16);`**",
        tone="mint", size=17.5,
    )
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p1100_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题一 · 完整代码", "P1100 高低位交换：3 行位运算直接 AC")

    add_code_box(
        s, 64, 152, 578, P1100_CODE,
        title="P1100.cpp", hl_lines=[5, 7, 8, 9],
        size_px=16.0, line_h_px=27, head_h=32, pad_y=16, h=406,
    )
    add_callout(
        s, 64, 578, 578, 60,
        "复杂度：时间 **`O(1)`**，空间 **`O(1)`**",
        tone="mint", size=17.0,
    )

    add_card(s, 672, 152, 544, 486, title="手推样例 `n = 1314520`", tone="white", accent_left=T.PRIMARY)
    add_table(
        s, 696, 210, 496, 286,
        ["变量 / 步骤", "十六进制", "十进制"],
        [
            ["输入 n", "0x00140ED8", "1314520"],
            ["hi = n >> 16", "0x00000014", "20"],
            ["lo = n << 16", "0x0ED80000", "249036800"],
            ["ans = hi | lo", "0x0ED80014", "249036820"],
        ],
        col_widths=[184, 166, 146],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", "sky", "pink", "mint"],
        col_code=[True, True, True],
        cell_size=15.5,
    )
    add_callout(
        s, 696, 518, 496, 94,
        "验算：`3800 × 2^{16} + 20`\n`= 3800 × 65536 + 20 = 249036820`（正确）",
        tone="sky", size=16.5,
    )
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_p1469_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题二 · 题面与思路转化", "洛谷 P1469 · 找筷子（异或降维打击）")

    # 左：题面 + 瓶颈
    add_card(s, 64, 152, 560, 484, title="题目描述", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 206, 512, 230,
        [
            "有 `n` 根筷子（`n` 为**奇数**），每根有一个长度。",
            "除了一根**落单**的筷子外，其余所有筷子都**成对出现**（两根长度完全相同）。",
            "请找出这根落单筷子的长度！",
        ],
        size=17.5, space_after=15, line_spacing=1.48,
    )
    add_callout(
        s, 88, 444, 512, 62,
        "数据范围：`1 ≤ n ≤ 10^7`（极卡内存与时间！）",
        tone="pink", size=16.0,
    )
    add_text(
        s, 88, 526, 512, 86,
        "**常规思路全炸了**：\n开 `a[10^7]` 光数组就占 **40 MB**；排序 `O(n log n)` → 爆时间/内存！",
        size=16.0, color=T.TEXT_SUB, line_spacing=1.5,
    )

    # 右：转化方案
    add_card(s, 656, 152, 560, 484, title="神级转化：全部异或在一起！", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_callout(
        s, 680, 208, 512, 88,
        "利用 `a ^ a = 0` 与 `a ^ 0 = a`：\n**把所有筷子长度边读边异或到 `ans` 里！**",
        tone="mint", size=17.5,
    )
    add_text(s, 680, 326, 512, 28, "例子：`[2, 5, 2, 7, 5]`", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 370, ["2", "5", "2", "7", "5"],
        cell_w=74, cell_h=52, gap=14,
        tones=["sky", "amber", "sky", "mint", "amber"], size=22,
        center_in=(656, 560),
    )
    add_text(
        s, 680, 446, 512, 86,
        "`2 ^ 5 ^ 2 ^ 7 ^ 5`\n`= (2 ^ 2) ^ (5 ^ 5) ^ 7  =  0 ^ 0 ^ 7  =  7`",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55,
    )
    add_chip(s, 718, 558, 436, 44, "不需要数组！时间 `O(n)` · 空间 **`O(1)`**！", tone="sky", size=16.0)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_p1469_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题二 · 完整代码", "P1469 找筷子：零数组、`O(1)` 空间 AC 代码")

    add_code_box(
        s, 64, 152, 562, P1469_CODE,
        title="P1469.cpp", hl_lines=[5, 10],
        size_px=15.8, line_h_px=25.5, head_h=30, pad_y=14, h=416,
    )
    add_callout(
        s, 64, 586, 562, 56,
        "遇到 **`10^7` 级输入**，用 `scanf / printf` 比普通 `cin` 快得多！",
        tone="amber", size=15.0,
    )

    add_card(s, 656, 152, 560, 490, title="逐步追踪：`[2, 5, 2, 7, 5]`", tone="white", accent_left=T.TONES["mint"]["strong"])
    add_table(
        s, 680, 210, 512, 316,
        ["步数 i", "读入 x", "计算 `ans ^= x`", "二进制 `ans`"],
        [
            ["初值", "—", "ans = 0", "000"],
            ["0", "2", "0 ^ 2 = 2", "010"],
            ["1", "5", "2 ^ 5 = 7", "111"],
            ["2", "2", "7 ^ 2 = 5（2 消掉了!）", "101"],
            ["3", "7", "5 ^ 7 = 2", "010"],
            ["4", "5", "2 ^ 5 = 7（5 消掉了!）", "111"],
        ],
        col_widths=[88, 92, 222, 110],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["slate", "sky", "white", "amber", "white", "mint"],
        col_code=[True, True, False, True],
        cell_size=15.0,
    )
    add_callout(
        s, 680, 544, 512, 72,
        "最终输出 **`7`**！无论输入顺序如何打乱，\n所有成对数字都会在结束前全部归零。",
        tone="mint", size=15.5,
    )
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_subset_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 进阶思维", "用一个整数 `mask` 表示整个集合的子集！")

    # 左：核心直觉
    add_card(s, 64, 152, 540, 484, title="把「选或不选」变成 0 和 1", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 208, 492, 244,
        [
            "假设有 `n` 个物品，编号 `0, 1, ..., n-1`。",
            "用一个 `n` 位二进制数 `mask` 表示一种选法：\n第 `i` 位是 **`1`** → 选第 `i` 个物品\n第 `i` 位是 **`0`** → 不选第 `i` 个物品",
            "让 `mask` 从 **`0`** 循环到 **`(1 << n) - 1`**，\n就自动不重不漏遍历了全部 **`2^n`** 个子集！",
        ],
        size=16.5, space_after=14, line_spacing=1.45,
    )
    add_callout(
        s, 88, 514, 492, 92,
        "记忆口诀：\n判断第 `i` 个物品选没选：\n**`if ((mask >> i) & 1)`**",
        tone="violet", size=16.5,
    )

    # 右：n = 3 全部 8 个子集表
    add_card(s, 636, 152, 580, 484, title="`n = 3`（物品 `{A, B, C}`）全部 `2^3 = 8` 个子集", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_table(
        s, 660, 206, 532, 404,
        ["mask", "二进制 (C B A)", "对应选中的子集"],
        [
            ["0", "0 0 0", "{}（空集）"],
            ["1", "0 0 1", "{A}"],
            ["2", "0 1 0", "{B}"],
            ["3", "0 1 1", "{A, B}"],
            ["4", "1 0 0", "{C}"],
            ["5", "1 0 1", "{A, C}"],
            ["6", "1 1 0", "{B, C}"],
            ["7", "1 1 1", "{A, B, C}"],
        ],
        col_widths=[100, 178, 254],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["slate", "white", "white", "sky", "white", "mint", "sky", "violet"],
        col_code=[True, True, False],
        header_size=16,
        cell_size=15.5,
    )
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_subset_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 子集手推", "枚举 `a = {2, 5, 7}`，找和等于 `target = 9` 的子集")

    cards = [
        ("mask = 3", ["0", "1", "1"], ["white", "sky", "sky"], "选中 `a[0]=2`、`a[1]=5`\n子集和 = `2 + 5 = 7` ≠ 9", "sky"),
        ("mask = 5", ["1", "0", "1"], ["mint", "white", "mint"], "选中 `a[0]=2`、`a[2]=7`\n子集和 = `2 + 7 = 9` → **命中！**", "mint"),
        ("mask = 6", ["1", "1", "0"], ["amber", "amber", "white"], "选中 `a[1]=5`、`a[2]=7`\n子集和 = `5 + 7 = 12` ≠ 9", "amber"),
    ]
    for idx, (tit, bits, tones, desc, tone) in enumerate(cards):
        x = 64 + idx * 394
        add_card(s, x, 162, 366, 360, title=tit, tone="white", accent_top=T.TONES[tone]["strong"], title_size=22)
        add_text(s, x + 22, 224, 322, 24, "位下标对应物品：", size=15, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
        add_array_strip(
            s, x + 57, 290, bits,
            cell_w=74, cell_h=62, gap=15,
            indices=["a[2]=7", "a[1]=5", "a[0]=2"],
            tones=tones, size=26,
        )
        add_rect(s, x + 26, 386, 314, 108, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.3, radius=12)
        add_text(s, x + 36, 396, 294, 88, desc, size=16.5, color=T.TONES[tone]["text"], bold=(tone == "mint"), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_callout(
        s, 64, 554, T.CONTENT_W, 84,
        "全部 8 个 `mask = 0..7` 枚举完后，只有 `mask = 5 (101)` 满足和为 `9`，所以最终答案 `ans = 1`！\n"
        "比起写递归 DFS，二进制枚举代码只有几行，**无需回溯、不容易写错**。",
        tone="sky", size=16.5,
    )
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_subset_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 枚举子集模板", "二进制枚举子集和：朴素可提交 C++17 代码")

    add_code_box(
        s, 64, 150, 686, SUBSET_CODE,
        title="subset_sum.cpp", hl_lines=[12, 16, 17],
        size_px=14.6, line_h_px=19.4, head_h=28, pad_y=8, h=498,
    )

    add_card(s, 778, 150, 438, 176, title="复杂度分析（衔接第 1 讲）", tone="mint", radius=14)
    add_bullets(
        s, 800, 200, 394, 112,
        [
            "外层 `2^n` 次，内层 `n` 次",
            "总时间复杂度：**`O(n · 2^n)`**",
            "空间复杂度：**`O(n)`**（几乎不占内存）",
        ],
        size=15.5, space_after=10,
    )

    add_card(s, 778, 348, 438, 166, title="什么时候能用？（10^8 规则）", tone="amber", radius=14)
    add_bullets(
        s, 800, 400, 394, 102,
        [
            "`n ≤ 20`：`20 × 2^{20} ≈ 2×10^7` → **稳过！**",
            "`n ≥ 25`：超过 `10^8` → **会 TLE，需换法！**",
        ],
        size=15.5, space_after=12, line_spacing=1.4,
    )

    add_callout(
        s, 778, 536, 438, 112,
        "如果只要「选 `k` 个物品」的子集：\n加一行 `if (__builtin_popcount(mask) != k) continue;`",
        tone="sky", size=14.8, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_roadmap_future(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 视野拓展", "今天学的位运算，会在后面哪些大招里重逢？")

    cards = [
        ("01", "`lowbit(x)`  →  树状数组（第 15 讲）", "利用 `x += lowbit(x)` 和 `x -= lowbit(x)` 在 **`O(log n)`** 时间内完成单点修改与前缀和查询，代码短到只有 10 行。", "mint"),
        ("02", "`mask` 表示集合  →  状压 DP（第 27 讲）", "把「哪些城市已经访问过」直接压成一个整数下标 `dp[mask][u]`，解决旅行商 TSP 等经典组合优化难题。", "violet"),
        ("03", "二进制拆位  →  0-1 Trie 最大异或对", "把每个数按 31 位从高到低插进字典树，贪心每次往相反的 bit 走，**`O(n log V)`** 找到数组里异或值最大的两个数。", "sky"),
    ]
    for i, (num, tit, desc, tone) in enumerate(cards):
        y = 166 + i * 150
        add_card(s, 64, y, T.CONTENT_W, 128, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(s, 96, y + 22, 1080, num, tit, tone=tone, r=19, num_size=16, title_size=21)
        add_text(s, 148, y + 22 + rh + 8, 1020, 48, desc, size=17, color=T.TEXT_SUB, line_spacing=1.42)

    add_text(
        s, 64, 622, T.CONTENT_W, 30,
        "提示：上面所有进阶模板都已经整理在网站「算法大全」里，打好这一讲的基础以后一眼就能看懂！",
        size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER,
    )
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "位运算最容易踩的 6 个坑，写完必查")

    pitfalls = [
        ("01", "优先级忘加括号", "`==` 和 `+ -` 优先级都高于 `& | ^`；一律写成 `(x & 1) == 0`！", "pink"),
        ("02", "`1 << 31` 溢出", "默认 `1` 是 32 位有符号 `int`，左移 ≥31 位会溢出；改写 **`1LL << k`**。", "amber"),
        ("03", "有符号右移补 1", "负数右移可能补符号位；做位拼接/高低位交换时用 **`unsigned int`**。", "violet"),
        ("04", "混淆 `&` 与 `&&`", "`&` 是按位与（算数值），`&&` 是逻辑与（判真假），千万别少打一个！", "pink"),
        ("05", "同变量异或交换", "`swap(a, a)` 若用异或写法，第一步 `a ^= a` 会把自己直接**清零**！", "sky"),
        ("06", "子集枚举 `n > 20`", "`O(n · 2^n)` 一旦 `n = 25` 就会超时，甚至 `1 << 31` 爆 `int`。", "mint"),
    ]
    cw, ch = 366, 200
    gx, gy = 27, 26
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 3
        row = idx // 3
        x = 64 + col * (cw + gx)
        y = 166 + row * (ch + gy)
        add_card(s, x, y, cw, ch, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 22, y + 26, cw - 44, num, title,
            tone=tone, r=18, num_size=15.5, title_size=18.5,
        )
        add_text(s, x + 24, y + 26 + rh + 14, cw - 48, 96, desc, size=16.0, color=T.TEXT_SUB, line_spacing=1.52)

    add_text(
        s, 64, 622, T.CONTENT_W, 30,
        "养成一个终生受益的好习惯：**只要用到位运算，不管记没记住优先级，统统加括号！**",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER,
    )
    add_footer(s, 18, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 总结与练习", "本讲小结 & 课后巩固刷题清单")

    add_card(s, 64, 158, 560, 396, title="这一讲一定要带走的 3 件事", tone="white", accent_left=T.PRIMARY)
    takeaways = [
        ("01", "按位操作 + 必加括号", "查 `(x >> k) & 1`、置 1 `|`、清 0 `& ~`、翻转 `^`，一律加括号。", "sky"),
        ("02", "`lowbit` 与异或性质", "`x & (-x)` 取最低位 1；`a ^ a = 0`、`a ^ 0 = a` 找落单。", "mint"),
        ("03", "二进制枚举子集", "`mask ∈ [0, (1 << n) - 1]` 枚举 `2^n` 个子集（`n ≤ 20`）。", "violet"),
    ]
    for idx, (num, tit, desc, tone) in enumerate(takeaways):
        yy = 216 + idx * 108
        rh = add_badge_title_row(
            s, 90, yy, 508, num, tit,
            tone=tone, r=18, num_size=15, title_size=18.5,
        )
        add_text(s, 140, yy + rh + 4, 458, 56, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_card(s, 656, 158, 560, 396, title="课后推荐刷题（洛谷）", tone="white", accent_left=T.TONES["amber"]["strong"])
    add_table(
        s, 680, 212, 512, 314,
        ["题号", "题目名称", "巩固重点"],
        [
            ["P1100", "高低位交换", "例题 · 移位与 `unsigned int`"],
            ["P1469", "找筷子", "例题 · 异或 `O(1)` 空间"],
            ["P5657", "格雷码", "二进制规律与 `ull`"],
            ["P1036", "选数", "用 `mask` 枚举子集"],
        ],
        col_widths=[102, 134, 276],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
        cell_size=15.5,
    )

    add_callout(
        s, 64, 580, T.CONTENT_W, 66,
        "下一讲预告 · 第 4 讲《枚举优化与高精度运算》：减少枚举维度 · 竖式高精度加/减/乘与高精除低精",
        tone="sky", size=17.5,
    )
    add_footer(s, 19, TOTAL, LABEL)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    slide_01_cover(prs)
    slide_02_roadmap(prs)
    slide_03_binary_switches(prs)
    slide_04_operators(prs)
    slide_05_bitwise_trace(prs)
    slide_06_shift_pitfalls(prs)
    slide_07_four_tricks(prs)
    slide_08_lowbit(prs)
    slide_09_lowbit_apps(prs)
    slide_10_xor_props(prs)
    slide_11_p1100_idea(prs)
    slide_12_p1100_code(prs)
    slide_13_p1469_idea(prs)
    slide_14_p1469_code(prs)
    slide_15_subset_concept(prs)
    slide_16_subset_trace(prs)
    slide_17_subset_code(prs)
    slide_19_pitfalls(prs)
    slide_20_summary(prs)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
