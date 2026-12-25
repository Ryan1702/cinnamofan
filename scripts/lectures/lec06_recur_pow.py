"""生成第 6 讲 PPTX：递推、递归与快速幂（CinnamoFan 天空浅蓝白主题，20 页）."""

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
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 6 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "06-递推、递归与快速幂.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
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


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 06 讲", tone="sky", size=15)

    add_text(
        s, 72, 208, 660, 134,
        "递推、递归\n与快速幂",
        size=52, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 366, 620, 34,
        "Recurrence, Recursion & Binary Exponentiation",
        size=19, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 64,
        "掌握用已知推未知的递推思维，看懂递归调用栈与\n记忆化，再用二进制拆幂把 `O(b)` 压成 `O(log b)`。",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.55,
    )

    add_chip(s, 72, 536, 152, 38, "递推与记忆化", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "递归调用栈", tone="mint", size=15)
    add_chip(s, 408, 536, 158, 38, "快速幂取模", tone="violet", size=15)

    add_text(
        s, 72, 642, 600, 30,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=15, color=T.TEXT_MUTED,
    )

    # 右侧预览卡：斐波那契递推条 + 3^13 二进制拆幂
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 774, 212, 406, 24, "递推填表：`f[i] = f[i-1] + f[i-2]`", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 266, ["1", "1", "2", "3", "5", "8"],
        cell_w=54, cell_h=46, gap=8,
        indices=["f[1]", "f[2]", "f[3]", "f[4]", "f[5]", "f[6]"],
        tones=["sky", "sky", "white", "white", "mint", "amber"], size=18,
        center_in=(742, 470),
    )

    add_rect(s, 782, 348, 390, 128, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 360, 362, 26, "快速幂拆解：`13 = (1101)_{2} = 8 + 4 + 1`", size=15.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 796, 396, 362, 66, "3^{13} = 3^8 × 3^4 × 3^1\n乘 13 次 → 只需 **4 轮平方**！", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48)

    add_chip(s, 794, 514, 366, 38, "配套洛谷：P1028 数的计算 & P1226 快速幂", tone="amber", size=14.2)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "递推三步法", "定义状态 `f[i]`、定死边界初值、\n写出转移式，为动态规划打好地基。", "sky", 64, 158),
        ("02", "递归三要素与调用栈", "看懂函数自己调用自己时，\n电脑怎么用“栈帧”一层层往回算。", "violet", 656, 158),
        ("03", "记忆化消灭重复计算", "给递归加一个 `memo[]` 小本本，\n把 `O(2^n)` 指数爆炸压成 `O(n)`！", "mint", 64, 348),
        ("04", "分治与快速幂取模", "掌握考场必背 8 行 `quickpow` 模板，\n避开 `base * base` 溢出与 `p = 1` 坑。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(
        s, 64, 550, 1152, 72,
        "模块二（第 6–10 讲）正式开启：递推、前缀和、贪心、二分、双指针，是拿高分的核心基本功！",
        tone="sky", size=18,
    )
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_recurrence(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 递推思维", "递推：站在已知小问题的肩膀上算大问题")

    add_card(s, 64, 158, 1152, 168, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 178, 1088, 28, "经典引入：爬 `n` 级楼梯，每次只能爬 1 级或 2 级，共有多少种走法？", size=19, color=T.TEXT, bold=True)
    add_text(
        s, 96, 218, 1088, 86,
        "到达第 `i` 级楼梯的最后一步，**要么从 `i - 1` 级迈 1 步上来，要么从 `i - 2` 级迈 2 步上来**。\n"
        "所以总走法数：`f[i] = f[i - 1] + f[i - 2]`！（这就是著名的斐波那契数列）",
        size=17.5, color=T.TEXT_SUB, line_spacing=1.58,
    )

    steps = [
        ("1", "定义状态", "`f[i]` 表示什么含义？", "例：`f[i]` = 爬到第 `i` 级\n的合法走法总数。", "sky", 64),
        ("2", "找准边界", "最小几个已知答案？", "例：`f[1] = 1`（走 1），\n`f[2] = 2`（1+1 或 2）。", "mint", 460),
        ("3", "写转移式", "怎么从旧值推新值？", "例：用 `for` 从 `3` 到 `n`\n顺推 `f[i] = f[i-1] + f[i-2]`。", "violet", 856),
    ]
    for num, title, q, desc, tone, x in steps:
        add_card(s, x, 356, 360, 272, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, 382, 308, num, title, tone=tone, r=18, num_size=16, title_size=21)
        add_rect(s, x + 26, 442, 308, 42, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 36, 442, 288, 42, q, size=16.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, 506, 308, 92, desc, size=16.5, color=T.TEXT_SUB, line_spacing=1.55)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_rec_vs_iter(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 递推 vs 递归", "同一道题的两种方向：自底向上 vs 自顶向下")

    add_card(s, 64, 160, 560, 356, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 186, 504, 30, "递推（Iteration）：从下往上填表", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_flow_node(s, 144, 240, 400, 54, "已知边界：f[1]=1, f[2]=2", tone="mint", title_size=16.5)
    add_arrow(s, 344, 296, 344, 318, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 144, 320, 400, 54, "依次算出：f[3] → f[4] → f[5]", tone="sky", title_size=16.5)
    add_arrow(s, 344, 376, 344, 398, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 144, 400, 400, 54, "直接取出终点：f[n]", tone="amber", title_size=16.5)
    add_text(s, 92, 468, 504, 28, "优点：用 `for` 循环，**零栈开销、运行极快**！", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 656, 160, 560, 356, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 186, 504, 30, "递归（Recursion）：从上往下拆解", size=20, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_flow_node(s, 736, 240, 400, 54, "要求大问题：solve(n)", tone="amber", title_size=16.5)
    add_arrow(s, 936, 296, 936, 318, color=T.TONES["violet"]["strong"])
    add_flow_node(s, 736, 320, 400, 54, "拆给小自己：solve(n-1) + solve(n-2)", tone="violet", title_size=16.5)
    add_arrow(s, 936, 376, 936, 398, color=T.TONES["violet"]["strong"])
    add_flow_node(s, 736, 400, 400, 54, "撞到边界返回：n ≤ 2 直接 return", tone="mint", title_size=16.5)
    add_text(s, 684, 468, 504, 28, "优点：贴合人的直觉，**写树/搜索/分治超自然**！", size=15.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 548, 1152, 82,
        "一句话总结：**递推是“砌墙”，从地基往楼顶垒；递归是“外包”，大老板把小任务甩给下属直到最小任务！**",
        tone="sky", size=17.5,
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_rec_three(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 递归三要素", "写递归不晕的秘诀：只盯住这 3 件事")

    cards = [
        ("1", "明确函数契约", "sky", "先用一句话定死：\n`fac(n)` 就代表\n“返回 `n` 的阶乘”。\n写里面时**无条件相信**它！", "不要人肉展开 10 层"),
        ("2", "守住终止条件", "pink", "什么时候直接停下来\n返回答案，不再往下调？\n`if (n <= 1) return 1;`", "漏写 = 无限递归爆栈 (RE)"),
        ("3", "缩小问题规模", "mint", "每次递归调用的参数，\n必须**严格靠近**终止条件！\n`return n * fac(n - 1);`", "n → n-1 → ... → 1"),
    ]
    xs = [64, 460, 856]
    for (num, title, tone, desc, tip), x in zip(cards, xs):
        add_card(s, x, 162, 360, 326, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 188, 312, num, title, tone=tone, r=17, num_size=15, title_size=21)
        add_text(s, x + 26, 250, 308, 146, desc, size=17, color=T.TEXT, line_spacing=1.55)
        add_chip(s, x + 28, 420, 304, 38, tip, tone=tone, size=14.5)

    add_card(s, 64, 504, 1152, 144, tone="amber", radius=16)
    add_code_box(
        s, 88, 514, 490,
        [
            "int fac(int n)",
            "{",
            "    if (n <= 1) return 1;    // 终止条件",
            "    return n * fac(n - 1);   // 缩小规模",
            "}",
        ],
        title="fac_core.cpp", hl_lines=[3, 4],
        size_px=14.0, line_h_px=17.6, head_h=22, pad_y=6, show_ln=False,
    )
    add_text(
        s, 600, 514, 592, 122,
        "初学者秘诀：**“递归信任法”**\n"
        "不要人肉展开 10 层！只要 `fac(n - 1)` 能算对，\n"
        "乘上 `n` 就一定算对！",
        size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45,
    )
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_call_stack(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 调用栈可视化", "手推 `fac(4)`：压栈“递”下去，弹栈“归”回来")

    # 左侧：递（压栈）
    add_card(s, 64, 158, 560, 392, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 28, "“递”：一路往下喊（函数帧压入系统栈）", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    frames_down = [
        ("fac(4)", "等 4 × fac(3)", "sky", 230),
        ("fac(3)", "等 3 × fac(2)", "sky", 308),
        ("fac(2)", "等 2 × fac(1)", "sky", 386),
        ("fac(1)", "撞到边界 → 1!", "mint", 464),
    ]
    for name, txt, tone, y in frames_down:
        add_rect(s, 134, y, 420, 54, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=12)
        add_text(s, 156, y, 130, 54, name, size=18, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 290, y, 244, 54, txt, size=16.5, color=T.TEXT, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
        if y < 464:
            add_arrow(s, 344, y + 54, 344, y + 76, color=T.PRIMARY, width_px=2.2)

    # 右侧：归（出栈）
    add_card(s, 656, 158, 560, 392, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 180, 504, 28, "“归”：拿到结果逐层返回（栈帧弹出）", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    frames_up = [
        ("fac(4)", "4 × 6 = 24", "amber", 230),
        ("fac(3)", "3 × 2 = 6", "violet", 308),
        ("fac(2)", "2 × 1 = 2", "violet", 386),
        ("fac(1)", "return 1", "mint", 464),
    ]
    for name, txt, tone, y in frames_up:
        add_rect(s, 726, y, 420, 54, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=12)
        add_text(s, 748, y, 130, 54, name, size=18, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 882, y, 244, 54, txt, size=17, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
        if y > 230:
            add_arrow(s, 936, y, 936, y - 22, color=T.TONES["amber"]["strong"], width_px=2.2)

    add_callout(
        s, 64, 576, 1152, 62,
        "什么是**爆栈（Stack Overflow）**？系统调用栈空间有限（约几 MB），递归太深（如超过 `10^5` 层）就会 RE 崩溃！",
        tone="pink", size=17,
    )
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_memo_tree(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 重复计算危机", "朴素 `fib(n)` 为什么会慢成 `O(2^n)`？")

    # 递归树可视化：fib(5)
    add_card(s, 64, 154, 1152, 314, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_flow_node(s, 570, 174, 140, 44, "fib(5)", tone="sky", title_size=17)
    add_arrow(s, 610, 218, 410, 250, color=T.PRIMARY)
    add_arrow(s, 670, 218, 870, 250, color=T.PRIMARY)

    add_flow_node(s, 330, 252, 136, 44, "fib(4)", tone="violet", title_size=16.5)
    add_flow_node(s, 814, 252, 136, 44, "fib(3) *", tone="pink", title_size=16.5)

    add_arrow(s, 370, 296, 230, 330, color=T.TONES["violet"]["strong"])
    add_arrow(s, 426, 296, 530, 330, color=T.TONES["violet"]["strong"])
    add_arrow(s, 854, 296, 750, 330, color=T.TONES["pink"]["strong"])
    add_arrow(s, 910, 296, 1020, 330, color=T.TONES["pink"]["strong"])

    add_flow_node(s, 156, 332, 132, 42, "fib(3) *", tone="pink", title_size=16)
    add_flow_node(s, 470, 332, 132, 42, "fib(2) #", tone="amber", title_size=16)
    add_flow_node(s, 686, 332, 132, 42, "fib(2) #", tone="amber", title_size=16)
    add_flow_node(s, 960, 332, 132, 42, "fib(1)", tone="mint", title_size=16)

    add_text(
        s, 96, 396, 1088, 56,
        "看标了星号 `*` 的 `fib(3)` 和标了 `#` 的 `fib(2)`：同一张子问题被反反复复算了无数遍！\n"
        "当 `n = 50` 时，朴素递归要算 **`10^{10}` 次以上**，电脑当场卡死超时！",
        size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5,
    )

    add_card(s, 64, 496, 1152, 138, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 514, 1088, 28, "救星：**记忆化搜索（Memoization）** — 算过一次就记进小本本 `memo[]`！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 96, 554, 1088, 64,
        "每次进函数先查 `if (memo[n] != 0) return memo[n];`；算完立刻存 `return memo[n] = ...;`。\n"
        "每个状态只算 **1 次**，复杂度从 **`O(2^n)` 瞬间暴降到 `O(n)`**！（这其实就是自顶向下版的动态规划）",
        size=16.5, color=T.TEXT, line_spacing=1.5,
    )
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_memo_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 代码对照", "同一个斐波那契：记忆化递归 vs 朴素递推")

    add_code_box(
        s, 64, 154, 564,
        [
            "ll memo[100];",
            "ll fib(int n)",
            "{",
            "    if (n <= 2)",
            "        return 1;",
            "    if (memo[n] != 0)",
            "        return memo[n];",
            "    memo[n] = fib(n - 1) + fib(n - 2);",
            "    return memo[n];",
            "}",
        ],
        title="fib_memo.cpp (自顶向下)", hl_lines=[6, 7, 8],
        size_px=14.8, line_h_px=24.0, head_h=30, pad_y=12,
    )
    add_code_box(
        s, 652, 154, 564,
        [
            "ll f[100];",
            "ll solve(int n)",
            "{",
            "    f[1] = 1;",
            "    f[2] = 1;",
            "    for (int i = 3; i <= n; i++)",
            "        f[i] = f[i - 1] + f[i - 2];",
            "    return f[n];",
            "}",
            "// 空间也可压缩成两个变量！",
        ],
        title="fib_iter.cpp (自底向上)", hl_lines=[4, 5, 6, 7],
        size_px=14.8, line_h_px=24.0, head_h=30, pad_y=12,
    )

    add_table(
        s, 64, 480, 1152, 148,
        headers=["对比维度", "记忆化递归", "朴素递推"],
        rows=[
            ["时间 / 空间", "`O(n)` / `O(n)` + 递归栈", "`O(n)` / `O(n)`（可压到 `O(1)`）"],
            ["适用场景", "状态转移顺序不好确定时更顺手", "转移顺序清晰时，**更快更稳不爆栈**"],
        ],
        col_widths=[200, 476, 476],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_p1028_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1（递推化简）", "洛谷 P1028：数的计算")

    add_card(s, 64, 156, 560, 274, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 504, 30, "题目描述（`1 ≤ n ≤ 1000`）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 190, [
        "给出一个正整数 `n`，最初数列只有 `[n]`。",
        "每次可在数列末尾加上一个正整数，但它**不能超过上一个数的一半**。",
        "求一共可以构造出多少个合法数列？",
        "如 `n = 6`：`6, 61, 62, 621, 63, 631` → 共 **`6`** 个。",
    ], size=16.5, space_after=10)

    add_card(s, 656, 156, 560, 274, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 30, "先写原始递推，再观察规律化简！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 684, 224, 504, 186,
        "设 `f[i]` = 以 `i` 开头的合法数列总数：\n"
        "• 不追加新数：有 `1` 个（只含 `i` 自己）\n"
        "• 追加 `j`（`1 ≤ j ≤ i / 2`）：各有 `f[j]` 个\n"
        "于是：**`f[i] = 1 + f[1] + f[2] + ... + f[i/2]`**",
        size=16.5, color=T.TEXT, line_spacing=1.62,
    )

    add_card(s, 64, 460, 1152, 172, tone="sky", radius=16)
    add_text(s, 96, 482, 1088, 28, "神级化简：比较 `f[i]` 和 `f[i - 1]`，直接把 `O(n^2)` 压成 `O(n)`！", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 96, 522, 1088, 92,
        "• 当 `i` 是**奇数**（如 5）：`5 / 2 = 4 / 2 = 2`，后面加的项完全一样 → **`f[i] = f[i - 1]`**！\n"
        "• 当 `i` 是**偶数**（如 6）：`6 / 2 = 3` 只比 `5 / 2 = 2` 多了一项 `f[3]` → **`f[i] = f[i - 1] + f[i / 2]`**！",
        size=17, color=T.TEXT, line_spacing=1.6,
    )
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_p1028_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "P1028 完整 C++17 代码 & `f[1..8]` 验算条")

    add_code_box(
        s, 64, 154, 620, P1028_CODE,
        title="p1028_count.cpp", hl_lines=[9, 12, 13, 14, 15],
        size_px=14.2, line_h_px=21.0, head_h=30, pad_y=10,
    )

    add_card(s, 714, 154, 502, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 742, 178, 446, 28, "前 8 项手推验证（对应代码）", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 248, ["1", "2", "2", "4", "4", "6", "6", "10"],
        cell_w=48, cell_h=48, gap=7,
        indices=["1", "2", "3", "4", "5", "6", "7", "8"],
        tones=["mint", "sky", "white", "sky", "white", "amber", "white", "violet"], size=18,
        center_in=(714, 502),
    )
    add_text(s, 742, 316, 446, 46, "`f[6] = f[5] + f[3] = 4 + 2 = 6` （正确）\n`f[10] = f[9] + f[5] = 10 + 4 = 14` （正确）", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_card(s, 714, 412, 502, 186, tone="mint", radius=16)
    add_text(s, 742, 438, 446, 28, "为什么推荐先写对朴素版？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 742, 480, 446, 102, [
        "本题 `n ≤ 1000`，`O(n^2)` 也能直接 AC。",
        "化简到 `O(n)` 只需多一步奇偶观察，速度飙升！",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_pow_div(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 分治与快速幂", "算 `a^{b} mod p`：为什么暴力会超时，折半只要 30 步？")

    add_card(s, 64, 160, 560, 268, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 186, 504, 30, "朴素连乘：一步一步乘 `b` 次", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 92, 232, 504,
        [
            "ll res = 1;",
            "for (ll i = 0; i < b; i++)",
            "    res = res * a % p;",
        ],
        title="slow_pow.cpp", hl_lines=[2],
        size_px=15.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 92, 366, 504, 42, "当 `b = 10^9`：需要循环 **10 亿次** → 严重 TLE！", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 160, 560, 268, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 186, 504, 30, "分治折半：每次把指数砍一半！", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 684, 238, 504, 120,
        "• 若 `b` 是偶数：`a^{b} = (a^{b/2})^2`\n"
        "• 若 `b` 是奇数：`a^{b} = a × (a^{b/2})^2`\n"
        "只要先算出 `half = a^{b/2}`，平方一下就完事！",
        size=17, color=T.TEXT, line_spacing=1.62,
    )
    add_text(s, 684, 366, 504, 42, "当 `b = 10^9`：只需 **30 步**（`log_{2} 10^9 ≈ 30`）！", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 466, 1152, 150,
        "感受一下 `O(log b)` 的恐怖威力：\n"
        "哪怕指数 `b = 10^{18}`（100 亿亿！），连乘要算到宇宙毁灭；\n"
        "而快速幂只需要 **`60` 次循环**，不到 **0.000001 秒**就得出精确答案！",
        tone="sky", size=18,
    )
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_pow_binary(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二进制拆幂直觉", "把指数 `b` 写成二进制，1 乘 0 跳！")

    add_card(s, 64, 158, 1152, 260, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 180, 1088, 28, "以计算 **`3^{13}`** 为例：因为 `13 = 8 + 4 + 1 = (1101)_{2}`", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 248, ["1", "1", "0", "1"],
        cell_w=120, cell_h=56, gap=24,
        indices=["位权 8 (3^8)", "位权 4 (3^4)", "位权 2 (3^2)", "位权 1 (3^1)"],
        tones=["mint", "mint", "slate", "mint"], size=24,
        center_in=(64, 1152),
    )
    add_text(
        s, 96, 330, 1088, 66,
        "所以 **`3^{13} = 3^8 × 3^4 × 3^1`**（位为 `0` 的 `3^2` 直接跳过不乘进答案！）\n"
        "并且每一轮的 `base` 只要**不断自己平方**：`3^1 → 3^2 → 3^4 → 3^8`，刚好一一对应每个二进制位！",
        size=16.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.52,
    )

    add_card(s, 64, 448, 560, 182, tone="sky", radius=16)
    add_text(s, 94, 474, 500, 28, "衔接第 3 讲位运算！", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 514, 500, 96, [
        "`if (b & 1)`：看 `b` 当前最低位是不是 `1`。",
        "`b >>= 1`：右移一位，准备看下一个二进制位。",
    ], size=16.5, space_after=12)

    add_card(s, 656, 448, 560, 182, tone="mint", radius=16)
    add_text(s, 686, 474, 500, 28, "每轮固定三步（仅 4 行代码）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 514, 500, 96, [
        "1. 最低位是 1：`res = res * base % p;`",
        "2. 底数自平方：`base = base * base % p;`",
        "3. 指数右移：`b >>= 1;`",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.3)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_pow_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 快速幂手推表", "逐轮追踪 `quickpow(3, 13, 100)`，答案必须是 `23`")

    add_table(
        s, 64, 162, 1152, 316,
        headers=["轮次", "当前 `b` (二进制)", "`b & 1`", "是否乘进 `res`", "轮末 `res`", "轮末 `base` (`base^2 % 100`)"],
        rows=[
            ["初始", "13 (1101)", "-", "-", "1", "3 (`3^1`)"],
            ["第 1 轮", "13 (1101)", "1", "是：`1 × 3 % 100`", "3", "9 (`3^2`)"],
            ["第 2 轮", "6 (110)", "0", "否（跳过）", "3", "81 (`3^4`)"],
            ["第 3 轮", "3 (11)", "1", "是：`3 × 81 % 100`", "43", "61 (`3^8`: 6561%100)"],
            ["第 4 轮", "1 (1)", "1", "是：`43 × 61 % 100`", "**23**", "21（`b` 变 0 结束）"],
        ],
        col_widths=[120, 210, 110, 250, 140, 322],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", None, None, None, "mint"],
    )

    add_callout(
        s, 64, 514, 1152, 110,
        "验算：3^{13} = 1,594,323 → 末尾两位 `mod 100` 正好等于 **`23`** （正确）！\n"
        "整个过程**每一步数字都严格 `< 100`，绝不会爆溢出！**",
        tone="amber", size=17.5,
    )
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_mod_rules(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 模运算安全法则", "取模的加减乘都能拆，唯独除法不能直接取模！")

    cards = [
        ("加法取模", "(a + b) % p = ((a % p) + (b % p)) % p", "安全！两数相加可能超过 `p`，\n最后再 `% p` 一次。", "mint", 64, 160),
        ("减法取模", "(a - b) % p = ((a - b) % p + p) % p", "C++ 负数取模会得**负数**！\n先 `+ p` 再 `% p` 保正数。", "amber", 656, 160),
        ("乘法取模", "(a × b) % p = ((a % p) × (b % p)) % p", "快速幂核心！若 `p ≤ 10^9`，\n`long long` 乘积 `≤ 10^{18}` 安全。", "sky", 64, 344),
        ("除法取模（警告！）", "(a ÷ b) % p  ≠  (a % p) ÷ (b % p)", "**绝对错误！**（例 `(6/2)%5 = 3`，\n`1/2 = 0`）需用**乘法逆元**（第 29 讲）。", "pink", 656, 344),
    ]
    for title, formula, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 158, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_text(s, x + 28, y + 16, 504, 26, title, size=18.5, color=T.TONES[tone]["text"], bold=True)
        add_rect(s, x + 28, y + 48, 504, 38, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=8)
        add_text(s, x + 36, y + 48, 488, 38, formula, size=14.8, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, x + 28, y + 96, 504, 52, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.38)

    add_callout(
        s, 64, 534, 1152, 92,
        "常见质数模数：`10^9 + 7` 与 `998244353`（都在 `10^9` 量级），\n"
        "两数相乘最大约 `10^{18}`，刚好能稳稳装进 `long long`（上限 `9.2 × 10^{18}`）！",
        tone="violet", size=17,
    )
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_rec_vs_iter_pow(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 写法对比", "快速幂：为什么考场更推荐“迭代版”？")

    add_code_box(
        s, 64, 156, 564,
        [
            "ll qpow_rec(ll a, ll b, ll p)",
            "{",
            "    if (b == 0) return 1 % p;",
            "    ll t = qpow_rec(a, b >> 1, p);",
            "    t = t * t % p;",
            "    if (b & 1) t = t * (a % p) % p;",
            "    return t;",
            "}",
        ],
        title="qpow_recursive.cpp", hl_lines=[4, 5, 6],
        size_px=14.8, line_h_px=25.0, head_h=30, pad_y=12,
    )
    add_code_box(
        s, 652, 156, 564,
        [
            "ll quickpow(ll base, ll b, ll p)",
            "{",
            "    ll res = 1 % p;",
            "    base %= p;",
            "    while (b > 0)",
            "    {",
            "        if (b & 1) res = res * base % p;",
            "        base = base * base % p;",
            "        b >>= 1;",
            "    }",
            "    return res;",
            "}",
        ],
        title="qpow_iterative.cpp (推荐)", hl_lines=[3, 7, 8],
        size_px=14.4, line_h_px=20.0, head_h=30, pad_y=10,
    )

    add_card(s, 64, 480, 1152, 148, tone="sky", radius=16)
    add_text(s, 96, 502, 1088, 28, "两种写法时间都是 `O(log b)`，但迭代版完胜的原因：", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 96, 540, 1088, 76, [
        "**零函数调用栈开销**，常数更小、跑得更快。",
        "只需记死 `res = 1 % p` 和 `while (b > 0)` 就能写到全系列通用（矩阵快速幂也一模一样！）。",
    ], size=16.5, space_after=8, line_spacing=1.35)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_p1226_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 转化", "洛谷 P1226：【模板】快速幂（两个必坑细节）")

    add_card(s, 64, 160, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目要求", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 174, [
        "给定三个整数 `a, b, p`（`0 ≤ a, b < 2^{31}`，`2^0 ≤ p < 2^{31}`）。",
        "计算 `a^{b} mod p`。",
        "严格输出格式如下（等号两边无空格）：",
    ], size=17, space_after=10)
    add_code_box(
        s, 92, 344, 504,
        ["2^10 mod 9=7   // 格式: a^b mod p=s"],
        title="output_format.txt",
        size_px=14.6, line_h_px=22.0, head_h=24, pad_y=6, show_ln=False,
    )

    add_card(s, 656, 160, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 184, 504, 30, "交题前必查的两个坑！", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 228, 504, 174, [
        "**坑 1：`base × base` 爆 `int`**：`p` 可达 `2 × 10^9`，平方达到 `4 × 10^{18}` → **全开 `long long`！**",
        "**坑 2：`b = 0, p = 1`**：任何数 `mod 1` 都是 `0`！初值必须写 **`ll res = 1 % p;`** 而不是 `1`！",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 64, 452, 1152, 174, tone="mint", radius=16)
    add_text(s, 96, 476, 1088, 28, "三组自测样例对照", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 144, 514, 992, 92,
        headers=["`2 10 9`", "`3 13 100`", "`2 0 1`（边界必测！）"],
        rows=[
            ["`2^{10} mod 9=7`", "`3^{13} mod 100=23`", "`2^0 mod 1=0`"],
        ],
        col_widths=[330, 330, 332],
        header_size=15.5, cell_size=16,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p1226_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 代码", "P1226 快速幂完整 C++17 代码")

    add_code_box(
        s, 64, 152, 690, P1226_CODE,
        title="p1226_quickpow.cpp", hl_lines=[6, 7, 10, 11, 12, 13],
        size_px=13.8, line_h_px=18.2, head_h=28, pad_y=8,
    )

    add_card(s, 782, 152, 434, 214, tone="sky", radius=16)
    add_text(s, 810, 176, 378, 28, "为什么 `base %= p;` 很关键？", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 810, 214, 378, 128,
        "如果输入 `a` 已经很大（如 `2 × 10^9`），\n"
        "第一次 `base * base` 可能超出 `9.2 × 10^{18}`。\n"
        "提前 `base %= p` 就把它压回 `[0, p)`，\n"
        "之后再也不会溢出！",
        size=15.5, color=T.TEXT, line_spacing=1.48,
    )

    add_card(s, 782, 388, 434, 238, tone="violet", radius=16)
    add_text(s, 810, 414, 378, 28, "时间 & 空间复杂度", size=18.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 810, 456, 378, 150, [
        "时间复杂度：**`O(log b)`**（最多 31 轮）。",
        "空间复杂度：**`O(1)`**。",
        "记住 `a` 原值要单独保留用于最后输出，不要在 `main` 里改坏它。",
    ], size=15.8, bullet_color=T.TONES["violet"]["strong"], space_after=10)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_preview(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 知识衔接", "今天的三个种子，以后会长成哪些大树？")

    links = [
        ("递推思维", "动态规划 (DP)", "第 24–27 讲", "递推的状态定义和转移式，\n就是 DP 的一半灵魂！", "sky", 64),
        ("递归 + 记忆化", "DFS 搜索 & 记忆化", "第 17 / 24 讲", "用递归走迷宫、做全排列、\n解决树形 DP 与区间 DP。", "mint", 460),
        ("快速幂 + 取模", "逆元 & 矩阵快速幂", "第 29 讲", "费马小定理 `a^{p-2} mod p`\n和 `10^{18}` 项斐波那契全靠它！", "violet", 856),
    ]
    for src, dst, lec, desc, tone, x in links:
        add_card(s, x, 176, 360, 344, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_flow_node(s, x + 44, 210, 272, 54, src, tone="slate", title_size=18)
        add_arrow(s, x + 180, 268, x + 180, 304, color=T.TONES[tone]["strong"], width_px=2.6)
        add_flow_node(s, x + 44, 308, 272, 58, dst, lec, tone=tone, title_size=18)
        add_text(s, x + 32, 392, 296, 98, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.55)

    add_callout(
        s, 64, 554, 1152, 74,
        "学会算法最快乐的瞬间，就是发现后面的高级模板，全是用今天这几块积木拼出来的！",
        tone="amber", size=17.5,
    )
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "递推、递归与快速幂最常见的 6 个坑")

    pitfalls = [
        ("1", "递归漏写终止条件", "忘记 `if (n <= 1) return` 会无限调用自己，直接栈溢出 RE。", "pink"),
        ("2", "忘了加记忆化 `memo[]`", "重复计算同一子问题导致 `O(2^n)` 超时，`n = 45` 就跑不动。", "amber"),
        ("3", "快速幂没开 `long long`", "`base * base` 在 `p = 10^9` 时高达 `10^{18}`，`int` 瞬间溢出！", "pink"),
        ("4", "忽略 `b = 0, p = 1`", "若初值写 `res = 1` 会错输出 `1`，必须写 **`res = 1 % p`**。", "amber"),
        ("5", "对除法直接取模", "`(a / b) % p ≠ (a % p) / (b % p)`，除法取模必须学逆元。", "violet"),
        ("6", "P1226 输出多加空格", "输出格式形如 `\"2\"` 加字符 `'^'` 加 `\"10 mod 9=7\"`，等号无空格！", "sky"),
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
    add_header(s, "10 · 总结与练习", "一页回顾第 6 讲 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲核心笔记", size=21, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**递推三步**：定状态 → 定边界 → 写转移，自底向上。",
        "**递归三要素**：契约 + 终止条件 + 缩小规模。",
        "**记忆化**：用 `memo[]` 缓存，`O(2^n)` 变 `O(n)`。",
        "**快速幂**：二进制拆幂，每轮 `b & 1` 乘 `base`。",
        "**取模铁律**：加减乘可拆，除法不可；`res=1%p`。",
    ], size=17, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "洛谷课后必刷题单", size=21, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1028", "数的计算", "递推建模与奇偶化简"],
            ["P1255", "数楼梯", "斐波那契 + 高精度结合！"],
            ["P1226", "【模板】快速幂", "迭代模板 + `ll` + `p=1`"],
            ["P1044", "栈（卡特兰数）", "经典递推 / 记忆化"],
            ["P1464", "Function", "三维记忆化搜索入门"],
        ],
        col_widths=[96, 186, 222],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 7 讲）：**前缀和与差分**", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "小挑战：把第 4 讲的高精加法和本讲的斐波那契结合，就能一举拿下 P1255 数楼梯！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_recurrence,
        slide_04_rec_vs_iter,
        slide_05_rec_three,
        slide_06_call_stack,
        slide_07_memo_tree,
        slide_08_memo_code,
        slide_09_p1028_intro,
        slide_10_p1028_code,
        slide_11_pow_div,
        slide_12_pow_binary,
        slide_13_pow_trace,
        slide_14_mod_rules,
        slide_15_rec_vs_iter_pow,
        slide_16_p1226_intro,
        slide_17_p1226_code,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
