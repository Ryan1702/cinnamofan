"""生成第 6 讲 PPTX：递推、递归与快速幂（CinnamoFan 天空浅蓝白主题，35 页投影大字精讲版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_formula,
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
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 35
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 06 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "06-递推、递归与快速幂.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# 课堂投影大字标准（1280x720，1 px = 0.75 pt）
HDR_KICKER = 18
HDR_TITLE = 38
FTR_SIZE = 15
CODE_TITLE_SZ = 16.0

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
STAIRS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 90",
    "using namespace std;",
    "typedef long long ll;",
    "ll f[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    f[1] = 1;",
    "    f[2] = 2;",
    "    for (int i = 3; i <= n; i++)",
    "        f[i] = f[i - 1] + f[i - 2];",
    "    cout << f[n] << '\\n';",
    "    return 0;",
    "}",
]

FAC_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll fac(int n)",
    "{",
    "    if (n <= 1)",
    "        return 1;",
    "    return n * fac(n - 1);",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    cout << fac(n) << '\\n';",
    "    return 0;",
    "}",
]

FIB_MEMO_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 90",
    "using namespace std;",
    "typedef long long ll;",
    "ll memo[Maxn + 5];",
    "ll fib(int n)",
    "{",
    "    if (n <= 2)",
    "        return 1;",
    "    if (memo[n] != 0)",
    "        return memo[n];",
    "    memo[n] = fib(n - 1) + fib(n - 2);",
    "    return memo[n];",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    cout << fib(n) << '\\n';",
    "    return 0;",
    "}",
]

P1028_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "int f[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    f[1] = 1;",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        if (i % 2 == 1)",
    "            f[i] = f[i - 1];",
    "        else",
    "            f[i] = f[i - 1] + f[i / 2];",
    "    }",
    "    cout << f[n] << '\\n';",
    "    return 0;",
    "}",
]

QPOW_REC_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll qpowRec(ll a, ll b, ll p)",
    "{",
    "    if (b == 0)",
    "        return 1 % p;",
    "    ll t = qpowRec(a, b >> 1, p);",
    "    t = t * t % p;",
    "    if (b & 1)",
    "        t = t * (a % p) % p;",
    "    return t;",
    "}",
    "int main()",
    "{",
    "    ll a, b, p;",
    "    cin >> a >> b >> p;",
    "    cout << qpowRec(a, b, p) << '\\n';",
    "    return 0;",
    "}",
]

P1226_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll quickpow(ll base, ll b, ll p)",
    "{",
    "    ll res = 1 % p;",
    "    base %= p;",
    "    while (b > 0)",
    "    {",
    "        if (b & 1)",
    "            res = res * base % p;",
    "        base = base * base % p;",
    "        b >>= 1;",
    "    }",
    "    return res;",
    "}",
    "int main()",
    "{",
    "    ll a, b, p;",
    "    cin >> a >> b >> p;",
    "    ll ans = quickpow(a, b, p);",
    "    cout << a << '^' << b << \" mod \" << p;",
    "    cout << '=' << ans << '\\n';",
    "    return 0;",
    "}",
]


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SIZE)


def _draw_pitfall_card(s, y, num, title, trigger, bad_code, good_code, motto, tone="pink"):
    """横向四段式结构化避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(s, 64, y, 1152, 156, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(s, 86, y + 10, 420, num, title, tone=tone, r=17, num_size=16, title_size=21.5)
    # 触发原因胶囊条
    add_rect(s, 496, y + 12, 696, 32, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
    add_text(
        s, 510, y + 12, 668, 32,
        f"触发原因：{trigger}",
        size=16.5, color=T.TONES["slate"]["text"], bold=False, valign=MSO_ANCHOR.MIDDLE,
    )
    # 错误写法 vs 正确写法
    add_rect(s, 86, y + 54, 540, 52, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=10)
    add_text(s, 100, y + 54, 88, 52, "错误写法", size=16.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 192, y + 54, 422, 52, bad_code, size=16.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, code_color=T.TONES["pink"]["text"])

    add_rect(s, 650, y + 54, 542, 52, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 664, y + 54, 88, 52, "正确写法", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 756, y + 54, 424, 52, good_code, size=16.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, code_color=T.TONES["mint"]["text"])

    # 自检口诀
    add_rect(s, 86, y + 114, 1106, 32, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], radius=8)
    add_text(
        s, 102, y + 114, 1074, 32,
        f"自检口诀：{motto}",
        size=16.8, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["amber"]["text"],
    )


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 06 讲", tone="sky", size=17)

    add_text(
        s, 72, 200, 640, 148,
        "递推、递归\n与快速幂",
        size=56, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 368, 636, 36,
        "Recurrence, Recursion & Binary Exponentiation",
        size=20.5, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 420, 118, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 626, 72,
        "用已知推未知建立递推思维，看懂递归调用栈与\n记忆化搜索，再用二进制拆幂压到 `O(log_{2} b)`。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.50,
    )

    add_chip(s, 72, 542, 168, 42, "递推与记忆化", tone="sky", size=16.5)
    add_chip(s, 254, 542, 164, 42, "递归调用栈", tone="mint", size=16.5)
    add_chip(s, 432, 542, 174, 42, "快速幂与取模", tone="violet", size=16.5)

    add_text(
        s, 72, 640, 640, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )

    # 右侧预览卡
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 762, 156, 428, 32, "本讲核心模型预览", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 762, 206, 428, 28, "递推填表：`f[i] = f[i - 1] + f[i - 2]`", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 272, ["1", "1", "2", "3", "5", "8"],
        cell_w=60, cell_h=52, gap=8,
        indices=["f[1]", "f[2]", "f[3]", "f[4]", "f[5]", "f[6]"],
        tones=["sky", "sky", "white", "white", "mint", "amber"],
        size=21, index_size=16,
        center_in=(736, 480),
    )

    add_rect(s, 772, 356, 408, 146, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.4, radius=14)
    add_text(s, 788, 370, 376, 30, "快速幂拆解：`13 = (1101)_{2} = 8 + 4 + 1`", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(
        s, 788, 408, 376, 80,
        "3^{13} = 3^{8} × 3^{4} × 3^{1}\n连乘 13 次 → 只需 **4 轮平方**！",
        size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45,
    )

    add_chip(s, 776, 530, 400, 42, "配套洛谷：P1028 数的计算 & P1226 快速幂", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "递推三步法", "定义状态 `f[i]`、定死边界初值、\n写出转移式，拿下 P1028 奇偶化简。", "sky", 64, 156),
        ("02", "递归三要素与调用栈", "掌握函数契约、终止条件与缩小规模，\n看懂栈帧“递”下去与“归”回来。", "violet", 656, 156),
        ("03", "记忆化消灭重复计算", "用 `memo[]` 缓存已经算过的子问题，\n把指数爆炸 `O(2^{n})` 压成 `O(n)`！", "mint", 64, 348),
        ("04", "分治与快速幂取模", "拆解 `a^{b} mod p` 的二进制本质，\n吃透 P1226 防溢出与 `p = 1` 特判。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 168, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 76, 456, 76, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.45)

    add_callout(
        s, 64, 548, 1152, 86,
        "模块二（第 6–10 讲）正式开启：递推、前缀和、贪心、二分、双指针，是竞赛拿分的核心基石！",
        tone="sky", size=21,
    )
    _ftr(s, 2)


def slide_03_recurrence_steps(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 递推思维", "递推三步法：用已知推未知的固定套路")

    add_card(s, 64, 152, 1152, 114, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 166, 1088, 86,
        "什么是递推？把大问题拆成**同形状的小问题**，从最小已知答案出发，\n用 `for` 循环一路往后推，直到算出目标 `f[n]`！（它正是动态规划的雏形）",
        size=21, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.46,
    )

    steps = [
        ("1", "定义状态", "`f[i]` 代表什么含义？", "用一句精确的中文\n锁死 `f[i]` 的意义。\n含义含糊，公式必错！", "sky", 64),
        ("2", "找准边界", "最小几个已知答案？", "手动枚举 `i = 1, 2`\n等最简单的小情况。\n漏初始化，全盘皆错！", "mint", 460),
        ("3", "写转移式", "怎么从旧值推新值？", "盯住**最后一步选择**，\n用前面算好的 `f[...]`\n写出 `f[i]` 的表达式。", "violet", 856),
    ]
    for num, title, q, desc, tone, x in steps:
        add_card(s, x, 294, 360, 268, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 318, 312, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_rect(s, x + 24, 378, 312, 46, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 34, 378, 292, 46, q, size=18.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, 440, 308, 108, desc, size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_callout(
        s, 64, 586, 1152, 62,
        "口诀：**先想清 `f[i]` 是什么，再手算前两项，最后只看“最后一步从哪来”！**",
        tone="amber", size=20.5,
    )
    _ftr(s, 3)


def slide_04_stairs_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 经典引入", "爬楼梯：最后一步决定递推转移方程")

    add_card(s, 64, 152, 1152, 102, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 166, 1088, 74,
        "题目：共 `n` 级楼梯，每次只能爬 **1 级**或 **2 级**，问走到第 `n` 级共有多少种走法？\n"
        "设 `f[i]` = 到达第 `i` 级楼梯的合法走法总数。",
        size=21, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45,
    )

    # 左：两种最后一步
    add_arrow(s, 380, 344, 480, 344, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 800, 344, 700, 344, color=T.TONES["mint"]["strong"], width_px=2.6)

    add_card(s, 64, 278, 316, 134, tone="sky", radius=14)
    add_text(s, 82, 294, 280, 32, "情况 A：最后迈 1 级", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 82, 336, 280, 58, "先到第 `i - 1` 级\n共有 `f[i - 1]` 种", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.36)

    add_flow_node(s, 484, 298, 212, 94, "到达第 i 级", "互斥不重不漏", tone="amber", title_size=22, sub_size=17)

    add_card(s, 800, 278, 416, 134, tone="mint", radius=14)
    add_text(s, 818, 294, 380, 32, "情况 B：最后迈 2 级", size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 818, 336, 380, 58, "先到第 `i - 2` 级\n共有 `f[i - 2]` 种", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.36)

    # 下方：数组填表条
    add_card(s, 64, 438, 1152, 204, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(
        s, 96, 456, 1088, 32,
        "边界：`f[1] = 1`（1），`f[2] = 2`（1+1 或 2）  |  转移：**`f[i] = f[i - 1] + f[i - 2]`**",
        size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER,
    )
    add_array_strip(
        s, 0, 536, ["1", "2", "3", "5", "8", "13", "21"],
        cell_w=118, cell_h=58, gap=16,
        indices=["f[1]", "f[2]", "f[3]", "f[4]", "f[5]", "f[6]", "f[7]"],
        tones=["sky", "sky", "white", "white", "mint", "mint", "amber"],
        size=24, index_size=17,
        center_in=(64, 1152),
    )
    add_text(
        s, 96, 604, 1088, 28,
        "核对：从左往右填表，每次只加前两格（这正是向右平移 1 位的斐波那契数列！）",
        size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER,
    )
    _ftr(s, 4)


def slide_05_stairs_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 爬楼梯代码", "爬楼梯完整 C++17 代码与滚动空间优化")

    add_code_box(
        s, 64, 148, 690, STAIRS_CODE,
        title="stairs.cpp", hl_lines=[5, 10, 11, 12, 13],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12,
        title_size=CODE_TITLE_SZ,
    )

    add_card(s, 780, 148, 436, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 170, 388, 30, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 214, 388, 148, [
        "开 `ll`：`n = 90` 达 `4.6×10^{18}`。",
        "定边界 `f[1..2]`，循环从 `3` 起。",
        "时间 `O(n)`，空间 `O(n)`。",
    ], size=19, space_after=14, line_spacing=1.34)

    add_card(s, 780, 404, 436, 228, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 804, 426, 388, 30, "进阶：空间压成 `O(1)`", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 804, 466, 388, 68,
        "每次只用到**前两格**，不必存整个数组：\n用 `a, b` 两个变量滚动前进即可！",
        size=18.5, color=T.TEXT, line_spacing=1.40,
    )
    add_rect(s, 804, 542, 388, 66, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=10)
    add_text(
        s, 818, 546, 360, 58,
        "ll c = a + b;\na = b; b = c;",
        size=18, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.28,
    )
    _ftr(s, 5)


def slide_06_rec_vs_iter(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 递推 vs 递归", "两种思考方向：自底向上 vs 自顶向下")

    add_card(s, 64, 154, 560, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 34, "递推（Iteration）：从下往上填表", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_arrow(s, 344, 286, 344, 326, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 344, 378, 344, 418, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 118, 232, 452, 58, "已知边界：f[1]=1, f[2]=2", tone="mint", title_size=19)
    add_flow_node(s, 118, 326, 452, 58, "依次算出：f[3] → f[4] → f[5]", tone="sky", title_size=19)
    add_flow_node(s, 118, 420, 452, 58, "直接取出终点：f[n]", tone="amber", title_size=19)
    add_text(s, 92, 492, 504, 34, "优点：`for` 循环，**零栈开销、运行极快**！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 656, 154, 560, 386, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 34, "递归（Recursion）：从上往下拆解", size=23, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_arrow(s, 936, 286, 936, 326, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_arrow(s, 936, 378, 936, 418, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 710, 232, 452, 58, "要求大问题：solve(n)", tone="amber", title_size=19)
    add_flow_node(s, 710, 326, 452, 58, "拆给小自己：solve(n-1) + solve(n-2)", tone="violet", title_size=18.5)
    add_flow_node(s, 710, 420, 452, 58, "撞边界返回：n ≤ 2 直接 return", tone="mint", title_size=19)
    add_text(s, 684, 492, 504, 34, "优点：贴合直觉，**写树/搜索/分治极自然**！", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 564, 1152, 82,
        "一句话记忆：**递推是“砌墙”，从地基往楼顶垒；递归是“外包”，大问题一层层甩给更小的自己！**",
        tone="sky", size=20.5,
    )
    _ftr(s, 6)


def slide_07_rec_three(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 递归三要素", "写递归不晕的秘诀：只盯住这 3 件事")

    cards = [
        ("1", "明确函数契约", "sky", "先定死一句话：\n`fac(n)` 就代表\n“返回 `n` 的阶乘”。\n写函数时无条件信它！", "别去人肉展开 10 层"),
        ("2", "守住终止条件", "pink", "什么时候直接停下\n并返回结果？\n`if (n <= 1)`\n就立刻 `return 1;`", "漏写 = 无限递归 RE"),
        ("3", "缩小问题规模", "mint", "每次自己调用自己，\n参数必须**严格靠近**\n终止条件：\n`n → n - 1 → ... → 1`", "否则原地打转爆栈"),
    ]
    for (num, title, tone, desc, tip), x in zip(cards, [64, 460, 856]):
        add_card(s, x, 152, 360, 294, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 174, 316, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 24, 232, 312, 140, desc, size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
        add_chip(s, x + 32, 386, 296, 40, tip, tone=tone, size=17)

    add_card(s, 64, 468, 1152, 176, tone="amber", radius=16)
    add_code_box(
        s, 88, 482, 560,
        [
            "ll fac(int n)",
            "{",
            "    if (n <= 1) return 1;  // 终止条件",
            "    return n * fac(n - 1); // 缩小规模",
            "}",
        ],
        title="fac_core.cpp", hl_lines=[3, 4],
        size_px=17.5, line_h_px=21.5, head_h=28, pad_y=6, show_ln=False,
        title_size=15.5,
    )
    add_text(
        s, 672, 484, 520, 144,
        "初学者秘诀：**“递归信任法”**\n"
        "别脑内模拟 10 层调用！\n"
        "只要相信 `fac(n - 1)` 能算对，\n"
        "再乘上 `n` 就一定是对的！",
        size=20.5, color=T.TONES["amber"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45,
    )
    _ftr(s, 7)


def slide_08_fac_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 递归完整代码", "阶乘递归 `fac(n)`：完整 C++17 代码")

    add_code_box(
        s, 64, 148, 680, FAC_CODE,
        title="fac_demo.cpp", hl_lines=[4, 6, 7, 8],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12,
        title_size=CODE_TITLE_SZ,
    )

    add_card(s, 770, 148, 446, 238, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 796, 170, 394, 30, "逐行契约对照", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 796, 214, 394, 152, [
        "第 4 行：契约 `fac(n)` 返回 `n!`。",
        "第 6–7 行：覆盖 `n = 0` 与 `1`。",
        "第 8 行：缩小成 `fac(n - 1)` 再乘 `n`。",
    ], size=19, space_after=14, line_spacing=1.36)

    add_card(s, 770, 410, 446, 222, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 796, 434, 394, 30, "数据范围与边界提醒", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 796, 476, 394, 140, [
        "`20!` 约 `2.43 × 10^{18}`，`ll` 刚好装下。",
        "`21!` 超过 `LLONG_MAX` 直接溢出！",
        "若写成 `n == 1`，输入 `0` 会爆栈 RE。",
    ], size=19, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.36)
    _ftr(s, 8)


def slide_09_stack_push(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 调用栈展开", "手推 `fac(4)`：压栈“递”下去，逐层等答案")

    add_card(s, 64, 152, 560, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 174, 508, 30, "系统调用栈：新函数帧从上往下压入", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 先画背景箭头
    for ay in (274, 354, 434):
        add_arrow(s, 344, ay, 344, ay + 24, color=T.PRIMARY, width_px=2.4)

    frames_down = [
        ("fac(4)", "等待 4 × fac(3)", "sky", 220),
        ("fac(3)", "等待 3 × fac(2)", "sky", 300),
        ("fac(2)", "等待 2 × fac(1)", "sky", 380),
        ("fac(1)", "撞到边界 → 返回 1!", "mint", 460),
    ]
    for name, txt, tone, y in frames_down:
        add_rect(s, 108, y, 472, 56, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=12)
        add_text(s, 130, y, 130, 56, name, size=20, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 266, y, 294, 56, txt, size=19, color=T.TEXT, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：每层栈帧保存的状态表
    add_card(s, 656, 152, 560, 404, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 682, 174, 508, 30, "电脑在栈帧里记了什么？", size=21.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 682, 224, 508, 250,
        headers=["栈帧", "局部变量 `n`", "当前动作"],
        rows=[
            ["第 1 层", "4", "调用 `fac(3)`，暂停"],
            ["第 2 层", "3", "调用 `fac(2)`，暂停"],
            ["第 3 层", "2", "调用 `fac(1)`，暂停"],
            ["第 4 层", "1", "满足 `n <= 1`，停！"],
        ],
        col_widths=[122, 146, 240],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, "mint"],
    )
    add_text(
        s, 682, 490, 508, 46,
        "每一层都有自己**独立的一份 `n`**，互不覆盖！",
        size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 578, 1152, 68,
        "“递”阶段还没有算出最终乘法！它只是把还没算完的账本一页一页压进系统栈。",
        tone="sky", size=20.5,
    )
    _ftr(s, 9)


def slide_10_stack_pop(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 调用栈回溯", "手推 `fac(4)`：弹栈“归”回来，逐层算结果")

    add_card(s, 64, 152, 560, 404, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 90, 174, 508, 30, "返回值逐层向上传，栈帧用完即弹出", size=21.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画背景向上箭头
    for ay in (300, 380, 460):
        add_arrow(s, 344, ay, 344, ay - 24, color=T.TONES["amber"]["strong"], width_px=2.4)

    frames_up = [
        ("fac(4)", "4 × 6 = 24 → 输出!", "amber", 220),
        ("fac(3)", "3 × 2 = 6 → 回传", "violet", 300),
        ("fac(2)", "2 × 1 = 2 → 回传", "violet", 380),
        ("fac(1)", "return 1", "mint", 460),
    ]
    for name, txt, tone, y in frames_up:
        add_rect(s, 108, y, 472, 56, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=12)
        add_text(s, 130, y, 130, 56, name, size=20, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 266, y, 294, 56, txt, size=19, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 200, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 32, "为什么最后得到 `24`？", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 218, 504, 118, [
        "`fac(1)` 最先结束并弹出，把 `1` 交给 `fac(2)`。",
        "接力结算：`1 → 2 → 6 → 24`。",
        "栈遵守**后进先出（LIFO）**原则。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.34)

    add_card(s, 656, 374, 560, 182, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 396, 504, 32, "什么是爆栈（Stack Overflow）？", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 440, 504, 106, [
        "系统调用栈容量有限（常为几 MB）。",
        "递归深度超过约 `10^{5}` 层就容易 **RE 崩溃**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.38)

    add_callout(
        s, 64, 578, 1152, 68,
        "深层递归不仅比循环慢，还有爆栈风险；能轻松改写为 `for` 递推时，优先用递推！",
        tone="amber", size=20.5,
    )
    _ftr(s, 10)


def slide_11_memo_crisis(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 重复计算危机", "朴素 `fib(n)` 为什么会慢成 `O(2^{n})`？")

    add_card(s, 64, 148, 1152, 326, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 166, 1096, 30, "画出 `fib(5)` 的递归调用树：同一棵子树被算了好多遍！", size=21, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画背景连线箭头
    add_arrow(s, 600, 250, 412, 286, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 680, 250, 868, 286, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 368, 336, 224, 372, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 434, 336, 536, 372, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 848, 336, 744, 372, color=T.TONES["pink"]["strong"], width_px=2.2)
    add_arrow(s, 914, 336, 1044, 372, color=T.TONES["pink"]["strong"], width_px=2.2)

    # 再画前景节点
    add_flow_node(s, 560, 206, 160, 48, "fib(5)", tone="sky", title_size=20)
    add_flow_node(s, 326, 288, 152, 48, "fib(4)", tone="violet", title_size=19.5)
    add_flow_node(s, 802, 288, 152, 48, "fib(3) #1", tone="pink", title_size=19)

    add_flow_node(s, 144, 374, 152, 48, "fib(3) #1", tone="pink", title_size=19)
    add_flow_node(s, 460, 374, 152, 48, "fib(2) #2", tone="amber", title_size=19)
    add_flow_node(s, 668, 374, 152, 48, "fib(2) #2", tone="amber", title_size=19)
    add_flow_node(s, 972, 374, 152, 48, "fib(1)", tone="mint", title_size=19)

    add_text(
        s, 96, 430, 1088, 34,
        "粉色的 `fib(3)` 和琥珀色的 `fib(2)` **完全相同**，却被反复展开计算！",
        size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER,
    )

    # 下方：朴素调用次数爆炸表
    add_card(s, 64, 496, 1152, 150, tone="pink", radius=16)
    add_text(s, 92, 512, 1096, 30, "朴素递归 `fib(n)` 的函数调用总次数（指数爆炸！）", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 574, ["109 次", "1.35 万", "166 万", "22 亿次!"],
        cell_w=236, cell_h=54, gap=30,
        indices=["n = 10", "n = 20", "n = 30", "n = 45 (TLE)"],
        tones=["white", "amber", "amber", "pink"],
        size=21, index_size=17,
        center_in=(64, 1152),
    )
    _ftr(s, 11)


def slide_12_memo_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 记忆化直觉", "记忆化搜索：算过一次就记进 `memo[]`！")

    add_card(s, 64, 148, 1152, 266, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 166, 1096, 30, "剪掉重复分支后的 `fib(5)`：每个状态只算 **1 次**！", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画背景连线
    add_arrow(s, 598, 250, 424, 286, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 682, 250, 868, 286, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 368, 336, 240, 366, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 434, 336, 540, 366, color=T.TONES["mint"]["strong"], width_px=2.2)

    add_flow_node(s, 558, 206, 164, 48, "fib(5)", tone="sky", title_size=20)
    add_flow_node(s, 326, 288, 156, 48, "fib(4)", tone="violet", title_size=19.5)
    add_flow_node(s, 780, 288, 260, 48, "fib(3) 查 memo! (秒返)", tone="mint", title_size=18.5)
    add_flow_node(s, 146, 356, 174, 46, "fib(3) 存入", tone="sky", title_size=18.5)
    add_flow_node(s, 462, 356, 174, 46, "fib(2) 边界", tone="mint", title_size=18.5)

    # 三步口诀卡片
    steps = [
        ("1", "准备小本本", "`ll memo[Maxn + 5];`\n全局数组默认全 `0`，\n表示“还没算过”。", "sky", 64),
        ("2", "进门先查表", "`if (memo[n] != 0)`\n直接返回记下的答案，\n不再往下递归！", "mint", 460),
        ("3", "算完立刻存", "`memo[n] = ...;`\n算一次就永久缓存，\n下次遇到 `O(1)` 秒返。", "violet", 856),
    ]
    for num, title, desc, tone, x in steps:
        add_card(s, x, 436, 360, 206, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 456, 312, num, title, tone=tone, r=18, num_size=17, title_size=23)
        add_text(s, x + 24, 506, 312, 120, desc, size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
    _ftr(s, 12)


def slide_13_memo_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 记忆化代码 1/2", "记忆化 `fib(n)`：完整代码（函数与查表）")

    add_code_box(
        s, 64, 148, 690, FIB_MEMO_CODE[:14],
        title="fib_memo.cpp (1/2)", hl_lines=[5, 10, 11, 12, 13],
        size_px=17.5, line_h_px=27.5, head_h=36, pad_y=12,
        start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 780, 148, 436, 224, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 170, 388, 30, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 214, 388, 144, [
        "第 5 行：全局数组自动清 `0`。",
        "第 10–11 行：算过就直接返回。",
        "第 12–13 行：先存 `memo` 再返回。",
    ], size=19, space_after=14, line_spacing=1.36)

    add_card(s, 780, 396, 436, 236, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 804, 418, 388, 30, "查表小细节（很关键！）", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 804, 460, 388, 156, [
        "本题答案都 `≥ 1`，所以 `0` 能安全充当“未计算”标记。",
        "若答案可能为 `0` 或负数，应先 `memset` 为 `-1` 或另开 `vis[]`！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.38)
    _ftr(s, 13)


def slide_14_memo_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 记忆化代码 2/2", "记忆化 `fib(n)`：完整代码（主函数与提速）")

    add_code_box(
        s, 64, 148, 690, FIB_MEMO_CODE[14:],
        title="fib_memo.cpp (2/2)", hl_lines=[5],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12,
        start_ln=15, title_size=CODE_TITLE_SZ,
    )

    # 左下方：n = 6 时 memo 数组快照
    add_card(s, 64, 424, 690, 210, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 444, 638, 30, "`fib(6)` 结束后的 `memo[]` 状态快照", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 522, ["0", "0", "2", "3", "5", "8"],
        cell_w=92, cell_h=56, gap=12,
        indices=["memo[1]", "memo[2]", "memo[3]", "memo[4]", "memo[5]", "memo[6]"],
        tones=["slate", "slate", "mint", "mint", "mint", "amber"],
        size=22, index_size=16,
        center_in=(64, 690),
    )
    add_text(s, 90, 588, 638, 30, "`n ≤ 2` 直接命中边界返回，所以 `memo[1..2]` 保持 0", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_card(s, 780, 148, 436, 224, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 804, 166, 388, 30, "惊人提速效果", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_table(
        s, 804, 212, 388, 138,
        headers=["`n`", "朴素递归", "记忆化"],
        rows=[
            ["30", "166 万次", "**57 次**"],
            ["45", "22 亿次", "**87 次**"],
        ],
        col_widths=[90, 154, 144],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint"],
    )

    add_card(s, 780, 396, 436, 238, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 418, 388, 30, "复杂度总结", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 462, 388, 152, [
        "状态一共只有 `n` 个，每个最多算一次。",
        "时间：**`O(2^{n}) → O(n)`**！",
        "空间：`O(n)` 数组 + `O(n)` 栈。",
    ], size=19.5, space_after=10, line_spacing=1.38)
    _ftr(s, 14)


def slide_15_memo_vs_iter(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 记忆化 vs 递推", "同一道斐波那契：两种 `O(n)` 写法对照")

    add_code_box(
        s, 64, 148, 562,
        [
            "ll fib(int n)",
            "{",
            "    if (n <= 2) return 1;",
            "    if (memo[n] != 0)",
            "        return memo[n];",
            "    memo[n] = fib(n - 1) + fib(n - 2);",
            "    return memo[n];",
            "}",
        ],
        title="记忆化（自顶向下）", hl_lines=[4, 5, 6],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10,
        show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_code_box(
        s, 654, 148, 562,
        [
            "ll solve(int n)",
            "{",
            "    f[1] = 1;",
            "    f[2] = 1;",
            "    for (int i = 3; i <= n; i++)",
            "        f[i] = f[i - 1] + f[i - 2];",
            "    return f[n];",
            "}",
        ],
        title="递推（自底向上）", hl_lines=[3, 4, 5, 6],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10,
        show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_table(
        s, 64, 444, 1152, 200,
        headers=["对比维度", "记忆化递归", "朴素递推（Iteration）"],
        rows=[
            ["时间 / 空间", "`O(n)` / `O(n)` + 调用栈", "`O(n)` / `O(n)`（可压成 `O(1)`）"],
            ["爆栈风险", "深度 `> 10^{5}` 有 RE 风险", "**零调用栈，绝对安全**"],
            ["何时优先选？", "转移顺序复杂、只想按需算状态", "**顺序清晰时首选，更快更稳**"],
        ],
        col_widths=[216, 468, 468],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=[None, None, "mint"],
    )
    _ftr(s, 15)


def slide_16_p1028_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 建模", "洛谷 P1028：数的计算与原始递推式")

    add_card(s, 64, 148, 560, 272, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 170, 504, 32, "题目规则（`1 ≤ n ≤ 1000`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 214, 504, 190, [
        "初始数列只有一个正整数 `[n]`。",
        "可在末尾追加正整数，但不超过上一个数的**一半**。",
        "求一共能构造出多少个合法数列？",
    ], size=20, space_after=12, line_spacing=1.38)

    add_card(s, 656, 148, 560, 272, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 170, 504, 32, "手算样例：`n = 6`", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 214, 504, 190, [
        "不追加：`6`（1 个）",
        "末位补 `1`：`61`（1 个）",
        "末位补 `2`：`62, 621`（2 个）",
        "末位补 `3`：`63, 631`（2 个）→ 共 **`6`** 个",
    ], size=19.5, space_after=8, line_spacing=1.34)

    add_card(s, 64, 444, 1152, 198, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 466, 1088, 32, "递推建模：设 `f[i]` = 以 `i` 开头的合法数列总数", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 96, 510, 1088, 108,
        "• 只含 `i` 自己：`1` 个    • 第二个数选 `j`（`1 ≤ j ≤ i / 2`）：后面还有 `f[j]` 种接法\n"
        "于是得到原始转移式：**`f[i] = 1 + f[1] + f[2] + ... + f[i / 2]`**（直接求需 `O(n^{2})`）",
        size=20.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.50,
    )
    _ftr(s, 16)


def slide_17_p1028_opt(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 化简", "奇偶化简神技：把 `O(n^{2})` 压成 `O(n)`！")

    add_card(s, 64, 148, 1152, 260, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 168, 1096, 32, "对比相邻两项的求和范围（整数除法自动向下取整）：", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    rows = [
        ("f[4]", "1 + f[1] + f[2]", "4 / 2 = 2", "sky"),
        ("f[5]", "1 + f[1] + f[2]", "5 / 2 = 2  (一模一样!)", "mint"),
        ("f[6]", "1 + f[1] + f[2] + f[3]", "6 / 2 = 3  (仅多 f[3]!)", "amber"),
    ]
    for idx, (lhs, rhs, note, tone) in enumerate(rows):
        ry = 216 + idx * 60
        add_rect(s, 96, ry, 130, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=10)
        add_text(s, 96, ry, 130, 48, lhs, size=20.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 236, ry, 42, 48, "=", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, 286, ry, 500, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, 304, ry, 464, 48, rhs, size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_rect(s, 810, ry, 374, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, 822, ry, 350, 48, note, size=18.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 434, 560, 146, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 456, 500, 32, "当 `i` 是奇数（`i % 2 == 1`）", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 94, 502, 500, 52, "**`f[i] = f[i - 1]`**  （上限没变）", size=22, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 434, 560, 146, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 456, 500, 32, "当 `i` 是偶数（`i % 2 == 0`）", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 686, 502, 500, 52, "**`f[i] = f[i - 1] + f[i / 2]`**", size=22, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 598, 1152, 56,
        "只需一行判断，把内层求和循环彻底干掉，复杂度从 `O(n^{2})` 暴降为 **`O(n)`**！",
        tone="sky", size=20,
    )
    _ftr(s, 17)


def slide_18_p1028_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 代码 1/2", "P1028 完整代码 1/2：数组与边界初始化")

    add_code_box(
        s, 64, 148, 690, P1028_CODE[:9],
        title="p1028_count.cpp (1/2)", hl_lines=[2, 4, 9],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12,
        start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 488, 690, 146, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 508, 630, 30, "为什么不用写 `f[0]`？", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 94, 548, 630, 68,
        "题目要求数列里是正整数（`n ≥ 1`）。\n以 `1` 开头时 `1 / 2 = 0`，不能再追加任何数，所以 `f[1] = 1`！",
        size=19, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 780, 148, 436, 224, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 170, 388, 30, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 212, 388, 148, [
        "第 2 行：`n ≤ 1000`，开 `Maxn 1005`。",
        "第 4 行：数组多留 5 格防越界。",
        "第 9 行：定死最小边界 `f[1] = 1`。",
    ], size=19.5, space_after=10, line_spacing=1.36)

    add_card(s, 780, 396, 436, 238, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 418, 388, 30, "答案会爆 `int` 吗？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 462, 388, 152, [
        "本题 `n = 1000` 答案 **`1.98 × 10^{9}`**。",
        "逼近 `int` 上限 `2.14 × 10^{9}`（仍安全）。",
        "拿不准时直接开 `ll` 更稳！",
    ], size=19, space_after=10, line_spacing=1.38)
    _ftr(s, 18)


def slide_19_p1028_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 代码 2/2", "P1028 完整代码 2/2：奇偶转移与验算")

    add_code_box(
        s, 64, 148, 690, P1028_CODE[9:],
        title="p1028_count.cpp (2/2)", hl_lines=[3, 4, 5, 6],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12,
        start_ln=10, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 506, 690, 128, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 524, 630, 30, "先写朴素版还是直接写化简版？", size=21.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 94, 562, 630, 56,
        "`n ≤ 1000` 时 `O(n^{2})` 也能 AC；先写出正确暴力式，再观察奇偶化简到 `O(n)` 最不易出错！",
        size=18.5, color=T.TEXT, line_spacing=1.36,
    )

    add_card(s, 780, 148, 436, 268, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 804, 170, 388, 30, "`f[1..8]` 手推核对条", size=22.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 244, ["1", "2", "2", "4"],
        cell_w=82, cell_h=50, gap=12,
        indices=["f[1]", "f[2]", "f[3]", "f[4]"],
        tones=["mint", "sky", "white", "sky"],
        size=21, index_size=16,
        center_in=(780, 436),
    )
    add_array_strip(
        s, 0, 336, ["4", "6", "6", "10"],
        cell_w=82, cell_h=50, gap=12,
        indices=["f[5]", "f[6]", "f[7]", "f[8]"],
        tones=["white", "amber", "white", "violet"],
        size=21, index_size=16,
        center_in=(780, 436),
    )

    add_card(s, 780, 438, 436, 196, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 804, 460, 388, 30, "代入公式核对", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 804, 502, 388, 114, [
        "`f[6] = f[5]+f[3] = 4+2 = 6`",
        "`f[8] = f[7]+f[4] = 6+4 = 10`",
        "`f[10] = f[9]+f[5] = 10+4 = 14`",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34)
    _ftr(s, 19)


def slide_20_recurrence_cheatsheet(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 递推模型速查", "三大经典递推三件套（配套课后题单）")

    # 列标题条
    cols = [
        (64, 232, "经典问题"),
        (312, 270, "状态 f[i] 含义"),
        (598, 224, "边界初值"),
        (838, 378, "转移方程"),
    ]
    for cx, cw, cname in cols:
        add_rect(s, cx, 152, cw, 44, fill=T.SKY_TINT, border=T.PRIMARY, border_w=1.2, radius=10)
        add_text(s, cx, 152, cw, 44, cname, size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    models = [
        ("斐波那契", "P1255 数楼梯", "第 i 项 / 爬 i 级方案数", "f[1] = 1, f[2] = 2", "f[i] = f[i - 1] + f[i - 2]", "sky"),
        ("数的计算", "P1028 奇偶化简", "以 i 开头的合法数列数", "f[1] = 1", "奇: f[i-1] | 偶: f[i-1]+f[i/2]", "mint"),
        ("卡特兰数", "P1044 栈出栈序", "i 个数合法出栈序列数", "f[0] = f[1] = 1", "f[i] = sum(f[j]×f[i-1-j])", "violet"),
    ]
    for idx, (name, tag, state, init, trans, tone) in enumerate(models):
        ry = 212 + idx * 108
        add_card(s, 64, ry, 1152, 92, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_text(s, 84, ry + 14, 200, 34, name, size=22, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_chip(s, 102, ry + 50, 164, 28, tag, tone=tone, size=16)

        add_line(s, 304, ry + 16, 304, ry + 76, color=T.LINE, width_px=1.4)
        add_text(s, 316, ry, 262, 92, state, size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

        add_line(s, 590, ry + 16, 590, ry + 76, color=T.LINE, width_px=1.4)
        add_text(s, 602, ry, 216, 92, init, size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

        add_line(s, 830, ry + 16, 830, ry + 76, color=T.LINE, width_px=1.4)
        add_rect(s, 846, ry + 14, 352, 64, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        if idx == 2:
            add_formula(
                s, 852, ry + 16, 340, 60,
                r"f[i] = \sum_{j=0}^{i-1} f[j]\cdot f[i-1-j]",
                size=16.5, color=T.TONES[tone]["text"],
                preview_text="f[i] = sum f[j] * f[i-1-j]",
            )
        else:
            add_text(s, 854, ry + 14, 336, 64, trans, size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(
        s, 64, 550, 1152, 88,
        "小提示：P1255《数楼梯》的 `n ≤ 5000`，答案高达上千位！把第 4 讲**高精加法**与递推合体即可 AC。",
        tone="mint", size=20.5,
    )
    _ftr(s, 20)


def slide_21_pow_divide(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 分治折半思想", "求 `a^{b} mod p`：暴力超时，折半只要 30 步")

    add_card(s, 64, 152, 560, 276, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 176, 504, 32, "朴素连乘：老老实实乘 `b` 次", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 92, 222, 504,
        [
            "ll res = 1 % p;",
            "for (ll i = 0; i < b; i++)",
            "    res = res * (a % p) % p;",
        ],
        title="slow_pow.cpp", hl_lines=[2],
        size_px=17.5, line_h_px=26.0, head_h=30, pad_y=10,
        show_ln=False, title_size=15.5,
    )
    add_text(s, 92, 370, 504, 42, "复杂度 **`O(b)`**：`b = 10^{9}` 直接超时 TLE！", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 276, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 176, 504, 32, "分治折半：每次把指数砍一半！", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 228, 504, 126, [
        "偶数：`a^{b} = (a^{b/2})^{2}`",
        "奇数：`a^{b} = a × (a^{b/2})^{2}`",
        "只需先算一半，**自平方**就能翻倍！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.38)
    add_text(s, 684, 370, 504, 42, "复杂度 **`O(log_{2} b)`**：指数每步除 2！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 454, 1152, 188, tone="sky", radius=16)
    add_text(s, 92, 474, 1096, 30, "直观感受 `O(b)` 和 `O(log_{2} b)` 的差距：", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 114, 514, 1052, 112,
        headers=["指数 `b`", "`10^{6}`", "`10^{9}`", "`10^{18}`（100 亿亿！）"],
        rows=[
            ["连乘 vs 快速幂", "100 万 vs **20 步**", "10 亿 vs **30 步**", "算到地球毁灭 vs **60 步**"],
        ],
        col_widths=[240, 250, 250, 312],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    _ftr(s, 21)


def slide_22_pow_binary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 二进制拆幂直觉", "把指数 `b` 写成二进制：1 乘 0 跳！")

    add_card(s, 64, 148, 1152, 266, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(
        s, 96, 168, 1088, 32,
        "以计算 **`3^{13}`** 为例：把 13 拆成 2 的幂之和：`13 = 8 + 4 + 1 = (1101)_{2}`",
        size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER,
    )
    add_array_strip(
        s, 0, 246, ["1", "1", "0", "1"],
        cell_w=138, cell_h=64, gap=30,
        indices=["位权 8 (3^{8})", "位权 4 (3^{4})", "位权 2 (3^{2})", "位权 1 (3^{1})"],
        tones=["mint", "mint", "slate", "mint"],
        size=28, index_size=17.5,
        center_in=(64, 1152),
    )
    add_text(
        s, 96, 330, 1088, 70,
        "所以 **`3^{13} = 3^{8} × 3^{4} × 3^{1}`**（为 `0` 的 `3^{2}` 直接跳过！）\n"
        "每轮只要把底数自己平方：**`3^{1} → 3^{2} → 3^{4} → 3^{8}`**，刚好一一对应每个二进制位！",
        size=19.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 64, 438, 560, 202, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 462, 500, 32, "联动第 3 讲位运算！", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 506, 500, 114, [
        "`if (b & 1)`：看 `b` 当前最低位是不是 `1`。",
        "`b >>= 1`：右移一位，看下一个二进制位。",
    ], size=20, space_after=12, line_spacing=1.38)

    add_card(s, 656, 438, 560, 202, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 462, 500, 32, "每轮循环固定三件事", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 506, 500, 118, [
        "1. 若 `b & 1`：`res = res * base % p;`",
        "2. 底数平方：`base = base * base % p;`",
        "3. 指数右移：`b >>= 1;`",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.32)
    _ftr(s, 22)


def slide_23_pow_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 快速幂手推表", "逐轮追踪 `quickpow(3, 13, 100)`，验算得 `23`")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["轮次", "`b` (二进制)", "`b & 1`", "乘进 `res`？", "轮末 `res`", "轮末 `base` (`% 100`)"],
        rows=[
            ["初始", "13 (1101)", "-", "-", "1", "3 (`3^{1}`)"],
            ["第 1 轮", "13 (1101)", "1", "是：`1 × 3`", "3", "9 (`3^{2}`)"],
            ["第 2 轮", "6 (110)", "0", "否（跳过）", "3", "81 (`3^{4}`)"],
            ["第 3 轮", "3 (11)", "1", "是：`3 × 81`", "43", "61 (`6561 % 100`)"],
            ["第 4 轮", "1 (1)", "1", "是：`43 × 61`", "**23**", "21（`b` 变 0 停）"],
        ],
        col_widths=[126, 200, 116, 220, 160, 330],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", None, None, None, "mint"],
    )

    add_callout(
        s, 64, 534, 1152, 108,
        "精确验算：`3^{13} = 1,594,323`，末尾两位 `mod 100` 正好等于 **`23`**！\n"
        "整个过程每一步数值都严格 `< 100`，**边算边取模，绝不溢出！**",
        tone="amber", size=20.5,
    )
    _ftr(s, 23)


def slide_24_mod_rules_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 取模铁律（一）", "加、减、乘都能拆开取模，注意负数陷阱！")

    cards = [
        ("加法取模", "(a + b) % p = ((a % p) + (b % p)) % p", "安全！两项相加可能再超 `p`，所以括号外还要 `% p`。\n例：`(18 + 27) % 10 = (8 + 7) % 10 = 5`", "mint", 154),
        ("乘法取模", "(a × b) % p = ((a % p) × (b % p)) % p", "快速幂灵魂！先缩小再相乘，避免直接溢出。\n若 `p ≤ 10^{9}`，用 `ll` 相乘 `≤ 10^{18}` 非常安全。", "sky", 296),
        ("负数安全取模", "(a - b) % p  →  ((a - b) % p + p) % p", "C++ 中 `-3 % 5` 得 **`-3`** 而非 `2`！\n记住万能保正公式：**`((x % p) + p) % p`**。", "amber", 438),
    ]
    for title, formula, desc, tone, y in cards:
        add_card(s, 64, y, 1152, 126, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_text(s, 96, y + 14, 240, 32, title, size=22.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, 356, y + 12, 830, 38, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=8)
        add_text(s, 372, y + 12, 798, 38, formula, size=18.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 96, y + 58, 1090, 56, desc, size=19, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34)

    add_callout(
        s, 64, 582, 1152, 66,
        "常见质数模数：`10^{9} + 7` 与 `998244353` — 两数相乘约 `10^{18}`，刚好装进 `long long`（上限 `9.2 × 10^{18}`）！",
        tone="violet", size=19.5,
    )
    _ftr(s, 24)


def slide_25_mod_rules_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 取模铁律（二）", "除法禁忌：为什么绝不能直接拆开取模？")

    add_card(s, 64, 152, 1152, 128, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 170, 1088, 34, "经典反例：计算 `(6 ÷ 2) % 5`（正确答案明显是 `3`）", size=22.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(
        s, 96, 212, 1088, 50,
        "错误拆法：`(6 % 5) ÷ (2 % 5) = 1 ÷ 2 = 0`  ≠  `3`！  **当场 WA！**",
        size=21, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_table(
        s, 64, 306, 1152, 224,
        headers=["运算", "直接拆分是否合法？", "正确写法 / 出路"],
        rows=[
            ["加 / 减 / 乘", "**合法**（减法防负数）", "每一步运算后都 `% p`"],
            ["整数除法 `÷ b`", "**绝对错误！**", "改用**乘法逆元**：乘 `b^{p-2} mod p`（第 29 讲）"],
            ["整除判断", "不可乱取模", "只能先算原值或靠数学性质化简"],
        ],
        col_widths=[240, 310, 602],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "pink", None],
    )

    add_callout(
        s, 64, 558, 1152, 84,
        "伏笔彩蛋：当 `p` 是质数时，第 29 讲的**费马小定理**就用今天的快速幂算 `b^{p - 2} mod p`！",
        tone="violet", size=20.5,
    )
    _ftr(s, 25)


def slide_26_qpow_rec_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 递归版快速幂 1/2", "折半函数 `qpowRec`：直译分治公式")

    add_code_box(
        s, 64, 148, 690, QPOW_REC_CODE[:13],
        title="qpow_rec.cpp (1/2)", hl_lines=[6, 7, 8, 9, 10, 11],
        size_px=17.5, line_h_px=27.5, head_h=36, pad_y=12,
        start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 780, 148, 436, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 170, 388, 30, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 214, 388, 148, [
        "第 6–7 行：`b == 0` 返 `1 % p`。",
        "第 8–9 行：存 `t` 自平方，只调一次！",
        "第 10–11 行：奇数多乘 `a % p`。",
    ], size=19, space_after=14, line_spacing=1.36)

    add_card(s, 780, 404, 436, 228, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 804, 426, 388, 30, "头号禁忌：别调两次！", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(
        s, 804, 466, 388, 64,
        "如果写成下面这样，\n`O(log_{2} b)` 会瞬间退化成 **`O(b)`**！",
        size=18.5, color=T.TEXT, line_spacing=1.38,
    )
    add_rect(s, 804, 538, 388, 68, fill=T.WHITE, border=T.TONES["pink"]["border"], radius=10)
    add_text(
        s, 816, 542, 364, 60,
        "qpow(a, b/2) * qpow(a, b/2)",
        size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE,
    )
    _ftr(s, 26)


def slide_27_qpow_rec_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 递归版快速幂 2/2", "主函数与 `qpowRec(3, 13, 100)` 调用链")

    add_code_box(
        s, 64, 148, 690, QPOW_REC_CODE[13:],
        title="qpow_rec.cpp (2/2)", hl_lines=[5],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12,
        start_ln=14, title_size=CODE_TITLE_SZ,
    )

    # 左下：说明递归深度
    add_card(s, 64, 456, 690, 178, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 476, 630, 32, "为什么递归版快速幂不会爆栈？", size=22, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 518, 630, 98, [
        "每层指数都砍掉一半：`b >> 1`。",
        "就算 `b = 10^{18}`，调用栈深度也只有 **60 层**！",
    ], size=19.5, space_after=10, line_spacing=1.38)

    # 右侧：纵向返回链条
    add_card(s, 780, 148, 436, 486, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 804, 170, 388, 30, "逐层回传（mod 100）", size=22.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    for ay in (268, 344, 420, 496):
        add_arrow(s, 998, ay + 24, 998, ay, color=T.TONES["violet"]["strong"], width_px=2.2)

    chain = [
        ("b = 13 (奇)", "29×29×3 → 23", "amber", 216),
        ("b = 6  (偶)", "27×27 → 29", "violet", 292),
        ("b = 3  (奇)", "3×3×3 → 27", "sky", 368),
        ("b = 1  (奇)", "1×1×3 → 3", "sky", 444),
        ("b = 0", "返回 1 % 100 = 1", "mint", 520),
    ]
    for lbl, val, tone, y in chain:
        add_rect(s, 808, y, 380, 50, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=10)
        add_text(s, 822, y, 134, 50, lbl, size=17.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 958, y, 214, 50, val, size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 804, 582, 388, 34, "校对：29 × 29 × 3 % 100 = **23**（正确！）", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 27)


def slide_28_p1226_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 2 建模", "洛谷 P1226：【模板】快速幂与两大必坑点")

    add_card(s, 64, 148, 560, 266, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 170, 504, 32, "题目要求", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 212, 504, 128, [
        "给定 `0 ≤ a, b < 2^{31}`，`1 ≤ p < 2^{31}`。",
        "求 `a^{b} mod p`，并按**严格格式**输出：",
    ], size=20, space_after=10, line_spacing=1.38)
    add_code_box(
        s, 92, 328, 504,
        ["2^10 mod 9=7   // 等号两边无空格!"],
        title="output_format.txt",
        size_px=17.5, line_h_px=24.0, head_h=28, pad_y=8,
        show_ln=False, title_size=15.5,
    )

    add_card(s, 656, 148, 560, 266, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 170, 504, 32, "交题前必查的两个坑！", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 214, 504, 180, [
        "**坑 1：`base × base` 爆 `int`**\n`p` 约 `2 × 10^{9}` 时平方高达 `4 × 10^{18}` → **全开 `ll`！**",
        "**坑 2：`b = 0, p = 1`**\n任何数 `mod 1` 都是 `0`！必须写 **`res = 1 % p`**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.38)

    add_card(s, 64, 438, 1152, 200, tone="mint", radius=16)
    add_text(s, 92, 458, 1096, 32, "三组必测样例（提交前自测）", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 114, 500, 1052, 116,
        headers=["`2 10 9`", "`3 13 100`", "`2 0 1`（边界必测！）"],
        rows=[
            ["`2^{10} mod 9=7`", "`3^{13} mod 100=23`", "`2^{0} mod 1=0`"],
        ],
        col_widths=[350, 350, 352],
        header_size=19, cell_size=19.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    _ftr(s, 28)


def slide_29_p1226_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 2 代码 1/2", "P1226 完整代码 1/2：`quickpow` 迭代函数")

    add_code_box(
        s, 64, 148, 690, P1226_CODE[:16],
        title="p1226_quickpow.cpp (1/2)", hl_lines=[6, 7, 10, 11, 12, 13],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12,
        start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 780, 148, 436, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 170, 388, 30, "逐行要点解析", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 212, 388, 152, [
        "第 6 行：`1 % p` 秒杀 `b = 0, p = 1`。",
        "第 7 行：`base %= p` 压回 `[0, p)` 防首轮平方爆炸。",
        "第 10–13 行：1 乘、自平方、右移。",
    ], size=19, space_after=10, line_spacing=1.34)

    add_card(s, 780, 404, 436, 230, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 804, 426, 388, 30, "为什么用 `ll` 就够了？", size=22.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 804, 466, 388, 148,
        "本题 `p < 2^{31}`（约 `2.14 × 10^{9}`）。\n"
        "提前 `% p` 后每次相乘最大约：\n"
        "**`4.61 × 10^{18} < 9.22 × 10^{18}`**\n"
        "刚好稳稳装进 `long long`！",
        size=18.5, color=T.TEXT, line_spacing=1.44,
    )
    _ftr(s, 29)


def slide_30_p1226_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 2 代码 2/2", "P1226 完整代码 2/2：主函数与格式核对")

    add_code_box(
        s, 64, 148, 690, P1226_CODE[16:],
        title="p1226_quickpow.cpp (2/2)", hl_lines=[5, 6, 7],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12,
        start_ln=17, title_size=CODE_TITLE_SZ,
    )

    # 左下：格式逐段拆解 strip
    add_card(s, 64, 482, 690, 152, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 498, 638, 28, "输出字符串逐段拼接核对（输入 `2 10 9`）", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 562, ["2", "^", "10", " mod ", "9", "=", "7"],
        cell_w=84, cell_h=48, gap=8,
        indices=["a", "'^'", "b", "带空格", "p", "'='", "ans"],
        tones=["sky", "amber", "sky", "mint", "sky", "pink", "violet"],
        size=18.5, index_size=16,
        center_in=(64, 690),
    )

    add_card(s, 780, 148, 436, 224, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 804, 170, 388, 30, "千万别改坏原值 `a, b`！", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 212, 388, 144, [
        "C++ 默认**值传递**，函数里改 `base` 和 `b` 不会影响 `main` 里的 `a, b`。",
        "若写成内联循环，要提前备份原值再输出！",
    ], size=19, space_after=10, line_spacing=1.38)

    add_card(s, 780, 396, 436, 238, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 804, 418, 388, 30, "时间 & 空间复杂度", size=23, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 804, 462, 388, 152, [
        "时间：**`O(log_{2} b)`**（最多 31 轮）。",
        "空间：**`O(1)`**（仅 3 个变量）。",
        "考场必背模板，8 行默写零失误！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.38)
    _ftr(s, 30)


def slide_31_qpow_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 迭代 vs 递归幂", "同样是 `O(log_{2} b)`，为什么考场选迭代版？")

    add_table(
        s, 64, 158, 1152, 266,
        headers=["对比维度", "递归版 `qpowRec`", "迭代版 `quickpow`（推荐）"],
        rows=[
            ["时间 / 空间", "`O(log_{2} b)` / `O(log_{2} b)` 栈", "`O(log_{2} b)` / **`O(1)`**"],
            ["运行常数", "每次折半都有函数栈开销", "**纯位运算循环，速度更快**"],
            ["代码长度", "约 8 行", "约 10 行（同样好背）"],
            ["迁移能力", "写矩阵快速幂略繁琐", "**直接套用矩阵快速幂模板**"],
        ],
        col_widths=[216, 468, 468],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", None, "sky"],
    )

    cards = [
        ("记住核心三行", "if (b & 1)\n    res = res * base % p;\nbase = base * base % p;\nb >>= 1;", "sky", 64),
        ("记住边界初值", "ll res = 1 % p;\nbase %= p;\nwhile (b > 0)", "mint", 460),
        ("何时用递归版？", "刚学分治理解概念时\n用递归版最直观；\n打比赛一律上迭代版！", "violet", 856),
    ]
    for title, body, tone, x in cards:
        add_card(s, x, 454, 360, 186, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 22, 474, 316, 30, title, size=22, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        is_code = (tone != "violet")
        add_text(
            s, x + 26, 512, 308, 114, body,
            size=17 if is_code else 19,
            color=T.TEXT,
            align=PP_ALIGN.LEFT if is_code else PP_ALIGN.CENTER,
            valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE if is_code else T.F_CN,
            line_spacing=1.22 if is_code else 1.42,
        )
    _ftr(s, 31)


def slide_32_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑卡 1/2", "递推与递归：考场最常见的 3 个失误")

    _draw_pitfall_card(
        s, 150, "1", "漏写终止条件",
        "忘记写边界或没覆盖 `n = 0`",
        "return n * fac(n - 1);",
        "if (n <= 1) return 1;",
        "写递归第一行先写终止条件，并检查输入最小值！",
        tone="pink",
    )
    _draw_pitfall_card(
        s, 322, "2", "忘了加记忆化",
        "重复计算子树引发 `O(2^{n})` 超时",
        "return fib(n - 1) + fib(n - 2);",
        "if (memo[n]) return memo[n];",
        "同一个状态会被多次算到，立刻开 `memo[]` 记下来！",
        tone="amber",
    )
    _draw_pitfall_card(
        s, 494, "3", "递归太深爆栈",
        "递归深度超 `10^{5}` 耗尽系统栈",
        "int s(int n) { return n + s(n - 1); }",
        "for (int i = 1; i <= n; i++) ans += i;",
        "线性的深层递归别硬扛，能用 `for` 递推就用递推！",
        tone="violet",
    )
    _ftr(s, 32)


def slide_33_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑卡 2/2", "快速幂与取模：考场最常见的 3 个失误")

    _draw_pitfall_card(
        s, 150, "4", "`base` 平方爆 `int`",
        "`p` 在 `10^{9}` 级，平方高达 `10^{18}`",
        "int base, res = 1 % p;",
        "ll base = a % p, res = 1 % p;",
        "快速幂全家开 `long long`，进循环前先 `base %= p`！",
        tone="pink",
    )
    _draw_pitfall_card(
        s, 322, "5", "忽略 `b = 0, p = 1`",
        "指数为 0 且模数为 1 时输出 `1`",
        "ll res = 1; while (b > 0) ...",
        "ll res = 1 % p; while (b > 0) ...",
        "任何数 `mod 1` 都是 `0`，初值永远写 `1 % p`！",
        tone="amber",
    )
    _draw_pitfall_card(
        s, 494, "6", "除法与负数取模",
        "拆开除或减法出现负余数",
        "(a / b) % p  或  (a - b) % p",
        "除法用逆元; ((a-b)%p + p) % p",
        "加减乘可拆除法不行；减完先 `+ p` 再 `% p` 保非负！",
        tone="sky",
    )
    _ftr(s, 33)


def slide_34_preview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 知识衔接", "今天的三个种子，以后会长成哪些大树？")

    links = [
        ("递推思维", "动态规划 (DP)", "第 24–27 讲", "定义状态 + 边界 + 转移，\n就是 DP 的一半灵魂！", "sky", 64),
        ("递归 + 记忆化", "DFS 与记忆化 DP", "第 17 / 24 讲", "走迷宫、全排列、树形 DP\n和区间 DP 全靠它驱动。", "mint", 460),
        ("快速幂 + 取模", "逆元与矩阵快速幂", "第 29 讲", "费马小定理 `a^{p-2} mod p`\n和 `10^{18}` 项斐波那契！", "violet", 856),
    ]
    for src, dst, lec, desc, tone, x in links:
        add_card(s, x, 166, 360, 356, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_arrow(s, x + 180, 260, x + 180, 304, color=T.TONES[tone]["strong"], width_px=2.8)
        add_flow_node(s, x + 40, 204, 280, 58, src, tone="slate", title_size=20.5)
        add_flow_node(s, x + 40, 308, 280, 72, dst, lec, tone=tone, title_size=20.5, sub_size=16.5)
        add_text(s, x + 28, 404, 304, 96, desc, size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_callout(
        s, 64, 556, 1152, 82,
        "学算法最快乐的瞬间：发现后面的高级模板，全是用今天这几块积木拼出来的！",
        tone="amber", size=21,
    )
    _ftr(s, 34)


def slide_35_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 总结与练习", "一页回顾第 6 讲 & 洛谷课后必刷题单")

    add_card(s, 64, 150, 540, 418, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 484, 34, "本讲核心笔记", size=24, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 484, 326, [
        "**递推三步**：定状态 → 定边界 → 写转移。",
        "**递归三要素**：契约 + 终止 + 缩小规模。",
        "**记忆化**：`memo[]` 缓存，`O(2^{n}) → O(n)`。",
        "**快速幂**：二进制拆幂，迭代版 `O(1)` 空间。",
        "**取模铁律**：加减乘可拆；`res = 1 % p`。",
    ], size=20.5, space_after=16, line_spacing=1.38)

    add_card(s, 630, 150, 586, 418, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 656, 170, 534, 34, "洛谷课后必刷题单", size=24, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 656, 222, 534, 272,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1028", "数的计算", "递推建模与奇偶化简"],
            ["P1255", "数楼梯", "斐波那契 + 高精度"],
            ["P1226", "【模板】快速幂", "迭代模板 + `ll` + `p=1`"],
            ["P1044", "栈（卡特兰）", "经典递推 / 记忆化"],
            ["P1464", "Function", "三维记忆化搜索入门"],
        ],
        col_widths=[102, 184, 248],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 656, 512, 534, 38,
        "下一讲预告（第 7 讲）：**前缀和与差分**",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 588, 1152, 62,
        "课后挑战：把第 4 讲高精加法和本讲斐波那契合体，独立 AC 洛谷 **P1255 数楼梯**！",
        tone="mint", size=20.5,
    )
    _ftr(s, 35)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_recurrence_steps,
        slide_04_stairs_intro,
        slide_05_stairs_code,
        slide_06_rec_vs_iter,
        slide_07_rec_three,
        slide_08_fac_code,
        slide_09_stack_push,
        slide_10_stack_pop,
        slide_11_memo_crisis,
        slide_12_memo_idea,
        slide_13_memo_code_1,
        slide_14_memo_code_2,
        slide_15_memo_vs_iter,
        slide_16_p1028_intro,
        slide_17_p1028_opt,
        slide_18_p1028_code_1,
        slide_19_p1028_code_2,
        slide_20_recurrence_cheatsheet,
        slide_21_pow_divide,
        slide_22_pow_binary,
        slide_23_pow_trace,
        slide_24_mod_rules_1,
        slide_25_mod_rules_2,
        slide_26_qpow_rec_1,
        slide_27_qpow_rec_2,
        slide_28_p1226_intro,
        slide_29_p1226_code_1,
        slide_30_p1226_code_2,
        slide_31_qpow_compare,
        slide_32_pitfalls_1,
        slide_33_pitfalls_2,
        slide_34_preview,
        slide_35_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
