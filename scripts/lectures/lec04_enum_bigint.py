"""生成第 4 讲 PPTX：枚举优化与高精度运算（CinnamoFan 天空浅蓝白主题，41 页大字精讲版）."""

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

TOTAL = 41
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 04 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "04-枚举优化与高精度运算.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1618_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "bool check(int x, int y, int z)",
    "{",
    "    if (y < 100 || y > 999 || z < 100 || z > 999)",
    "        return false;",
    "    int cnt[10] = {0};",
    "    int nums[3] = {x, y, z};",
    "    for (int i = 0; i < 3; i++)",
    "    {",
    "        int t = nums[i];",
    "        while (t > 0)",
    "        {",
    "            cnt[t % 10]++;",
    "            t /= 10;",
    "        }",
    "    }",
    "    if (cnt[0] > 0)",
    "        return false;",
    "    for (int d = 1; d <= 9; d++)",
    "        if (cnt[d] != 1)",
    "            return false;",
    "    return true;",
    "}",
    "int main()",
    "{",
    "    int A, B, C;",
    "    cin >> A >> B >> C;",
    "    if (A == 0 || B == 0 || C == 0)",
    "    {",
    "        cout << \"No!!!\" << '\\n';",
    "        return 0;",
    "    }",
    "    bool found = false;",
    "    for (int x = 123; x <= 987; x++)",
    "    {",
    "        if (x * B % A != 0 || x * C % A != 0)",
    "            continue;",
    "        int y = x * B / A, z = x * C / A;",
    "        if (check(x, y, z))",
    "        {",
    "            cout << x << ' ' << y << ' ' << z << '\\n';",
    "            found = true;",
    "        }",
    "    }",
    "    if (!found)",
    "        cout << \"No!!!\" << '\\n';",
    "    return 0;",
    "}",
]

BIG_ADD_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 505",
    "using namespace std;",
    "int a[Maxn + 5], b[Maxn + 5], c[Maxn + 5];",
    "int main()",
    "{",
    "    string s1, s2;",
    "    cin >> s1 >> s2;",
    "    int la = s1.size(), lb = s2.size();",
    "    for (int i = 0; i < la; i++)",
    "        a[i] = s1[la - 1 - i] - '0';",
    "    for (int i = 0; i < lb; i++)",
    "        b[i] = s2[lb - 1 - i] - '0';",
    "    int lc = max(la, lb), carry = 0;",
    "    for (int i = 0; i < lc; i++)",
    "    {",
    "        int sum = a[i] + b[i] + carry;",
    "        c[i] = sum % 10;",
    "        carry = sum / 10;",
    "    }",
    "    if (carry > 0)",
    "        c[lc++] = carry;",
    "    for (int i = lc - 1; i >= 0; i--)",
    "        cout << c[i];",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

BIG_SUB_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10090",
    "using namespace std;",
    "int a[Maxn + 5], b[Maxn + 5], c[Maxn + 5];",
    "bool cmp(int la, int lb)",
    "{",
    "    if (la != lb)",
    "        return la > lb;",
    "    for (int i = la - 1; i >= 0; i--)",
    "        if (a[i] != b[i])",
    "            return a[i] > b[i];",
    "    return true;",
    "}",
    "void sub(int x[], int lx, int y[])",
    "{",
    "    int borrow = 0;",
    "    for (int i = 0; i < lx; i++)",
    "    {",
    "        int t = x[i] - y[i] - borrow;",
    "        if (t < 0)",
    "        {",
    "            t += 10;",
    "            borrow = 1;",
    "        }",
    "        else",
    "            borrow = 0;",
    "        c[i] = t;",
    "    }",
    "    int lc = lx;",
    "    while (lc > 1 && c[lc - 1] == 0)",
    "        lc--;",
    "    for (int i = lc - 1; i >= 0; i--)",
    "        cout << c[i];",
    "    cout << '\\n';",
    "}",
    "int main()",
    "{",
    "    string s1, s2;",
    "    cin >> s1 >> s2;",
    "    int la = s1.size(), lb = s2.size();",
    "    for (int i = 0; i < la; i++)",
    "        a[i] = s1[la - 1 - i] - '0';",
    "    for (int i = 0; i < lb; i++)",
    "        b[i] = s2[lb - 1 - i] - '0';",
    "    if (cmp(la, lb))",
    "        sub(a, la, b);",
    "    else",
    "    {",
    "        cout << '-';",
    "        sub(b, lb, a);",
    "    }",
    "    return 0;",
    "}",
]

BIG_MUL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 2005",
    "using namespace std;",
    "int a[Maxn + 5], b[Maxn + 5];",
    "int c[Maxn * 2 + 5];",
    "int main()",
    "{",
    "    string s1, s2;",
    "    cin >> s1 >> s2;",
    "    int la = s1.size(), lb = s2.size();",
    "    for (int i = 0; i < la; i++)",
    "        a[i] = s1[la - 1 - i] - '0';",
    "    for (int i = 0; i < lb; i++)",
    "        b[i] = s2[lb - 1 - i] - '0';",
    "    for (int i = 0; i < la; i++)",
    "        for (int j = 0; j < lb; j++)",
    "            c[i + j] += a[i] * b[j];",
    "    int lc = la + lb;",
    "    for (int i = 0; i < lc; i++)",
    "    {",
    "        c[i + 1] += c[i] / 10;",
    "        c[i] %= 10;",
    "    }",
    "    while (lc > 1 && c[lc - 1] == 0)",
    "        lc--;",
    "    for (int i = lc - 1; i >= 0; i--)",
    "        cout << c[i];",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

BIG_DIV_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5005",
    "using namespace std;",
    "typedef long long ll;",
    "int a[Maxn + 5], c[Maxn + 5];",
    "int main()",
    "{",
    "    string s;",
    "    ll b;",
    "    cin >> s >> b;",
    "    int la = s.size();",
    "    for (int i = 0; i < la; i++)",
    "        a[i] = s[i] - '0';",
    "    ll r = 0;",
    "    for (int i = 0; i < la; i++)",
    "    {",
    "        r = r * 10 + a[i];",
    "        c[i] = r / b;",
    "        r %= b;",
    "    }",
    "    int pos = 0;",
    "    while (pos < la - 1 && c[pos] == 0)",
    "        pos++;",
    "    for (int i = pos; i < la; i++)",
    "        cout << c[i];",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


def _dual_right_cards(
    s,
    x,
    w,
    top_title,
    top_items,
    bot_title,
    bot_items,
    top_tone="sky",
    bot_tone="mint",
    y_top=146,
    h_top=242,
    gap=16,
    h_bot=240,
    bullet_size=19.0,
):
    """分栏代码右侧堆叠双卡片（均分垂直空间，零大片留白）."""
    add_card(s, x, y_top, w, h_top, tone=top_tone, radius=16, accent_left=T.TONES[top_tone]["strong"])
    add_text(s, x + 24, y_top + 16, w - 42, 32, top_title, size=23, color=T.TONES[top_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, x + 24, y_top + 54, w - 42, h_top - 64, top_items, size=bullet_size, bullet_color=T.TONES[top_tone]["strong"], space_after=6, line_spacing=1.26)

    y_bot = y_top + h_top + gap
    add_card(s, x, y_bot, w, h_bot, tone=bot_tone, radius=16, accent_left=T.TONES[bot_tone]["strong"])
    add_text(s, x + 24, y_bot + 16, w - 42, 32, bot_title, size=23, color=T.TONES[bot_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, x + 24, y_bot + 54, w - 42, h_bot - 64, bot_items, size=bullet_size, bullet_color=T.TONES[bot_tone]["strong"], space_after=6, line_spacing=1.26)


def _pitfall_card(s, x, y, w, h, num, title, tone, reason, bad_code, good_code, mantra):
    """四段式结构化避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(s, x, y, w, h, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
    add_badge_title_row(s, x + 24, y + 18, w - 48, num, title, tone=tone, r=19, num_size=17, title_size=23)

    # 1. 触发原因
    add_rect(s, x + 22, y + 70, w - 44, 102, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=10)
    add_chip(s, x + 34, y + 79, 110, 28, "触发原因", tone="sky", size=16)
    add_text(s, x + 36, y + 112, w - 72, 54, reason, size=18.0, color=T.TEXT, line_spacing=1.22, valign=MSO_ANCHOR.MIDDLE)

    # 2. 错误写法
    add_rect(s, x + 22, y + 184, w - 44, 90, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=10)
    add_chip(s, x + 34, y + 193, 110, 28, "错误写法", tone="pink", size=16)
    add_text(s, x + 36, y + 225, w - 72, 44, bad_code, size=17.2, color=T.TONES["pink"]["text"], latin_family=T.F_CODE, line_spacing=1.18, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["pink"]["text"])

    # 3. 正确写法
    add_rect(s, x + 22, y + 286, w - 44, 96, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_chip(s, x + 34, y + 295, 110, 28, "正确写法", tone="mint", size=16)
    add_text(s, x + 36, y + 327, w - 72, 50, good_code, size=17.2, color=T.TONES["mint"]["text"], latin_family=T.F_CODE, line_spacing=1.18, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["mint"]["text"])

    # 4. 自检口诀
    add_rect(s, x + 22, y + 394, w - 44, 76, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], radius=10)
    add_text(s, x + 36, y + 400, w - 72, 64, mantra, size=18.5, color=T.TONES["amber"]["text"], bold=True, line_spacing=1.22, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["amber"]["text"])


# =====================================================================
# 01–07：封面、路线图与枚举优化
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 04 讲", tone="sky", size=17)

    add_text(
        s, 72, 200, 660, 140,
        "枚举优化与\n高精度运算",
        size=54, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 368, 620, 36,
        "Enumeration & Big Integer Arithmetic",
        size=21, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 420, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 446, 620, 74,
        "先学会给暴力枚举“瘦身”降维，再用数组模拟小学竖式，\n突破 `long long` 只能存 18 位整数的上限。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.48,
    )

    add_chip(s, 72, 542, 168, 42, "枚举降维优化", tone="sky", size=17)
    add_chip(s, 254, 542, 180, 42, "高精加减乘模板", tone="mint", size=17)
    add_chip(s, 448, 542, 180, 42, "高精除以低精度", tone="violet", size=17)

    add_text(
        s, 72, 642, 620, 32,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16, color=T.TEXT_MUTED,
    )

    # 右侧预览卡：竖式进位 98 + 45 = 143（倒序数组）
    add_card(s, 738, 128, 478, 466, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 158, 422, 32, "本讲核心模型预览", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, 766, 200, 422, 28, "竖式 `98 + 45 = 143`（倒序存数组）", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_array_strip(
        s, 0, 272, ["8", "9", "0"],
        cell_w=74, cell_h=52, gap=16,
        indices=["i=0", "i=1", "i=2"],
        tones=["sky", "sky", "white"], size=23, index_size=16,
        center_in=(738, 478),
    )
    add_array_strip(
        s, 0, 338, ["5", "4", "0"],
        cell_w=74, cell_h=52, gap=16,
        tones=["violet", "violet", "white"], size=23,
        center_in=(738, 478),
    )
    add_line(s, 846, 404, 1108, 404, color=T.PRIMARY, width_px=2.2)
    add_array_strip(
        s, 0, 418, ["3", "4", "1"],
        cell_w=74, cell_h=52, gap=16,
        tones=["mint", "mint", "amber"], size=23,
        center_in=(738, 478),
    )
    add_text(s, 766, 484, 422, 30, "最高位进位 `1` 直接放 `c[2]`，不用右移！", size=17, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_chip(s, 768, 530, 418, 42, "配套 5 道洛谷经典：P1618 ~ P1480", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "枚举三要素与降维", "把 9 重循环压缩成 1 重循环，\n用等式、缩界与桶判重把超时变秒过。", "sky", 64, 152),
        ("02", "整数溢出与倒序存储", "认清 `int` 与 `ll` 的位数上限，\n理解高精度为何把个位放下标 `0`。", "violet", 656, 152),
        ("03", "高精加 / 减 / 乘模板", "用小学竖式写出三大可复用模板，\n攻克进位、借位、负号与去前导零。", "mint", 64, 344),
        ("04", "高精除低精与实战选型", "分清为何除法必须正序遍历，\n掌握考场避坑清单与何时改用取模。", "amber", 656, 344),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 170, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 78, 456, 74, desc, size=20, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 548, 1152, 86,
        "核心主线：先算复杂度决定怎么枚举；\n一旦数字超过 18 位，立刻切回小学竖式数组模拟。",
        tone="sky", size=20.5,
    )
    _ftr(s, 2)


def slide_03_enum_basics(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 枚举思维", "枚举不是蛮干：先拆清三要素")

    steps = [
        ("1", "枚举对象", "要试哪些变量？", "比如鸡兔同笼里的鸡和兔；\n三连击里的三个三位数。", "sky", 64),
        ("2", "枚举范围", "上下界在哪里？", "按题意定死最小和最大，\n绝不白试不可能的候选值。", "mint", 460),
        ("3", "判断条件", "怎样才算合法？", "写清等式、不等式或桶判重，\n命中条件就记录答案。", "violet", 856),
    ]
    for num, title, q, desc, tone, x in steps:
        add_card(s, x, 156, 360, 290, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 182, 312, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_rect(s, x + 24, 246, 312, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 32, 246, 296, 48, q, size=20, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, x + 26, 316, 308, 108, desc, size=20, color=T.TEXT_SUB, line_spacing=1.48)

    add_card(s, 64, 474, 1152, 168, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 496, 1088, 34, "写代码前的 3 秒口算原则（对照 1 秒约 10^8 次运算）", size=23, color=T.TONES["amber"]["text"], bold=True, line_spacing=1.0)
    add_text(
        s, 96, 540, 1088, 84,
        "•  把“循环次数 × 单次内部操作数”算出来，先看量级再动键盘！\n"
        "•  枚举不是越聪明越好，**不超时前提下代码越短越稳**。",
        size=20.5, color=T.TEXT, line_spacing=1.46,
    )
    _ftr(s, 3)


def slide_04_enum_budget(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 枚举优化", "写枚举前必算：1 秒时间预算")

    add_table(
        s, 64, 154, 1152, 256,
        headers=["总循环次数", "大致耗时", "评测结果", "建议动作"],
        rows=[
            ["`≤ 10^6`", "不到 10 ms", "轻松 AC", "直接写最朴素的枚举，稳准快"],
            ["`10^7` 左右", "约 0.1 秒", "基本安全", "注意内层别写多余的耗时操作"],
            ["`10^8` 左右", "约 1.0 秒", "危险边缘", "尽量缩界或剪掉一维保平安"],
            ["`≥ 10^9`", "超过 10 秒", "必定 TLE", "必须用等式降维或换新算法！"],
        ],
        col_widths=[220, 210, 220, 502],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "sky", "amber", "pink"],
    )

    add_card(s, 64, 442, 560, 198, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 466, 504, 32, "好消息：什么时候放心暴力？", size=23, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 92, 512, 504, 116, [
        "数据范围很小（如 `n ≤ 100` 三重循环仅 `10^6`）。",
        "枚举能直接拿满测试点时，绝不画蛇添足。",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 442, 560, 198, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 466, 504, 32, "警报：什么时候必须降维？", size=23, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 684, 512, 504, 116, [
        "遇到 `n = 1000` 还开三重循环（`10^9` 必炸）。",
        "遇到排列型题（如 `9^9` 约 `3.8 × 10^8` 太慢）。",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=10)
    _ftr(s, 4)


def slide_05_enum_opt_overview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 枚举优化", "给循环瘦身的三大常用策略")

    add_table(
        s, 64, 158, 1152, 342,
        headers=["优化策略", "朴素写法（慢 / 易错）", "优化后写法（快 / 简洁）", "典型收益"],
        rows=[
            ["等式降维", "已知 `x + y + z = n`，\n暴力枚举 3 个数 `O(n^3)`", "只枚举 `x, y`，直接算出\n`z = n - x - y`（`O(n^2)`）", "快 1000 倍"],
            ["收缩上下界", "百钱百鸡里公鸡 5 元，\n循环却从 `0` 写到 `100`", "公鸡最多买 `n / 5` 只，\n直接卡死 `x ≤ n / 5`", "剪废支 / 防越界"],
            ["桶数组判重", "每次和前面所有数字\n两两比较判重 `O(k^2)`", "开 `cnt[10]` 桶计数，\n拆一位直接 `cnt[d]++`", "判重 `O(1)`"],
        ],
        col_widths=[190, 340, 402, 220],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_callout(
        s, 64, 534, 1152, 98,
        "核心口诀：**能算出来的值，绝不再开一层 `for` 循环去猜！**\n多利用一个已知等式，就能直接砍掉一整层循环。",
        tone="sky", size=21,
    )
    _ftr(s, 5)


def slide_06_opt_dim_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 对照代码 1", "技巧一：用等式降维 O(n^3) → O(n^2)")

    add_code_box(
        s, 64, 152, 560,
        [
            "// 朴素写法：3 层循环盲猜 z",
            "int ans = 0;",
            "for (int x = 0; x <= n; x++)",
            "    for (int y = 0; y <= n; y++)",
            "        for (int z = 0; z <= n; z++)",
            "            if (x + y + z == n)",
            "                ans++;",
            "// n = 1000 时跑 10^9 次 -> TLE!",
        ],
        title="slow_dim3.cpp", hl_lines=[5, 6],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, title_size=16,
    )
    add_code_box(
        s, 656, 152, 560,
        [
            "// 降维写法：z 由等式直接算出",
            "int ans = 0;",
            "for (int x = 0; x <= n; x++)",
            "    for (int y = 0; y <= n - x; y++)",
            "    {",
            "        int z = n - x - y;",
            "        if (z >= 0) ans++;",
            "    }",
        ],
        title="fast_dim2.cpp", hl_lines=[4, 6],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, title_size=16,
    )

    add_card(s, 64, 466, 560, 174, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 490, 504, 32, "为什么慢？", size=23, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.0)
    add_text(
        s, 92, 534, 504, 86,
        "固定 `x, y` 后，合法的 `z` 只有 **1 个**，\n朴素循环却把 `0 ~ n` 全部白试了一遍！",
        size=20, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 656, 466, 560, 174, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 490, 504, 32, "速度提升对比（n = 1000）", size=23, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_text(
        s, 684, 534, 504, 86,
        "循环次数从 `10^9` 暴降到 `5 × 10^5`，\n**整整快了 2000 倍**，还同时缩紧了 `y` 上界！",
        size=20, color=T.TEXT, line_spacing=1.42,
    )
    _ftr(s, 6)


def slide_07_opt_bound_bucket(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 对照代码 2", "技巧二：缩界与桶数组 O(1) 判重")

    add_code_box(
        s, 64, 152, 560,
        [
            "// 百钱百鸡：先缩上下界 + 算小鸡",
            "for (int x = 0; x <= n / 5; x++)",
            "    for (int y = 0; y <= n / 3; y++)",
            "    {",
            "        int z = n - x - y;",
            "        if (z >= 0 && z % 3 == 0",
            "            && 5 * x + 3 * y + z / 3 == n)",
            "            cout << x << ' ' << y << '\\n';",
            "    }",
        ],
        title="bound_prune.cpp", hl_lines=[2, 3, 5],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=16,
    )
    add_code_box(
        s, 656, 152, 560,
        [
            "// 桶判重：检查数字每位是否出现一次",
            "int cnt[10] = {0};",
            "while (t > 0)",
            "{",
            "    cnt[t % 10]++;   // 对应桶加 1",
            "    t /= 10;",
            "}",
            "bool ok = (cnt[0] == 0);",
            "for (int d = 1; d <= 9; d++)",
            "    if (cnt[d] != 1) ok = false;",
        ],
        title="bucket_dedup.cpp", hl_lines=[2, 5, 8],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=16,
    )

    add_callout(
        s, 64, 500, 1152, 136,
        "实战小贴士：桶数组 `cnt[10] = {0}` 务必写在**函数或循环内部**，保证每次都清零！\n"
        "判断整数 `z / 3` 之前，先写 `z % 3 == 0`，防止 C++ 整除向下取整造成误判。",
        tone="violet", size=20.5,
    )
    _ftr(s, 7)


# =====================================================================
# 08–12：洛谷 P1618《三连击（升级版）》思路与三分栏大字代码
# =====================================================================
def slide_08_p1618_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1（降维枚举）", "洛谷 P1618：三连击（升级版）")

    add_card(s, 64, 152, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述", size=23, color=T.TEXT, bold=True, line_spacing=1.0)
    add_bullets(s, 92, 224, 504, 200, [
        "把 `1 ~ 9` 九个数字分成 3 组，组成三个三位数 `x, y, z`。",
        "每个数字恰好用 1 次（不能出现 `0`）。",
        "给定 `A : B : C`（`0 ≤ A, B, C ≤ 1000`），要求比例相等。",
        "按 `x` 升序输出所有解；无解输出 `No!!!`。",
    ], size=19.5, space_after=8, line_spacing=1.34)

    add_card(s, 656, 152, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "如何从 9! 降维到 865 次？", size=23, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_flow_node(s, 684, 232, 148, 86, "只枚举 x", "123 ~ 987", tone="sky", title_size=20, sub_size=16)
    add_arrow(s, 838, 275, 866, 275, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 872, 232, 152, 86, "比例推 y, z", "整除才要", tone="violet", title_size=19.5, sub_size=16)
    add_arrow(s, 1030, 275, 1058, 275, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 1064, 232, 126, 86, "桶判重", "1~9 各1次", tone="mint", title_size=19.5, sub_size=16)
    add_text(
        s, 684, 340, 504, 82,
        "候选数从 `9! = 362880` 暴降到 **865 次**，\n总计算量不到 1 万次，0 ms 秒过！",
        size=20, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 64, 468, 1152, 172, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 490, 520, 30, "样例输入：`1 2 3`", size=22, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 96, 532, 520, 86, "样例输出（4 组，按 `x` 升序）：\n`192 384 576`   `219 438 657`\n`273 546 819`   `327 654 981`", size=19.5, color=T.TEXT, line_spacing=1.38)
    add_rect(s, 636, 494, 2, 120, fill=T.TONES["sky"]["border"], border=None)
    add_text(s, 668, 490, 516, 30, "缩界小细节", size=22, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 668, 532, 516, 86, "最小含 3 个不同非零数字的三位数是 **`123`**，\n最大是 **`987`**，连 `100~122` 都不用白试！", size=19.5, color=T.TEXT, line_spacing=1.42)
    _ftr(s, 8)


def slide_09_p1618_analysis(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 推导", "P1618：比例整除与边界特判")

    cards = [
        ("1", "为什么先判整除？", "sky", "由 `x : y = A : B` 得 `y = x * B / A`。\n若直接除，小数会被截断！\n先判 `x * B % A == 0` 保证精确。"),
        ("2", "比例不互质怎么办？", "mint", "比如输入 `2 4 6`，其实等价于 `1 2 3`。\n用 `x * B % A == 0` 自动兼容，\n不需要手写 `gcd` 约分也绝不漏解！"),
        ("3", "必须特判哪些坑？", "pink", "数据范围包含 `0`！\n若 `A == 0`，`% A` 会除零崩溃（RE）。\n`B == 0` 或 `C == 0` 同理必无解。"),
    ]
    for (num, title, tone, desc), x in zip(cards, [64, 460, 856]):
        add_card(s, x, 158, 360, 326, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 184, 316, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_rect(s, x + 22, 248, 316, 2, fill=T.LINE, border=None)
        add_text(s, x + 24, 268, 312, 186, desc, size=20, color=T.TEXT, line_spacing=1.52)

    add_callout(
        s, 64, 518, 1152, 114,
        "检查 `check(x, y, z)` 时的顺序：**先判 `y, z` 都是三位数（`100 ~ 999`）**，再拆位进桶。\n"
        "因为 `x` 最多 987，按比例算出的 `y, z` 可能变成两位数或四位数！",
        tone="amber", size=20,
    )
    _ftr(s, 9)


def slide_10_p1618_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 代码 1/3", "P1618 完整代码 1/3：判重拆位")

    add_code_box(
        s, 64, 144, 700, P1618_CODE[:17],
        title="p1618_part1.cpp", hl_lines=[5, 7, 14, 15],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=10, start_ln=1, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "第 5 行先拦掉非法三位数 `y, z`。",
            "`cnt[10] = {0}` 局部开桶自动清零。",
            "用 `nums[3]` 统一循环拆 3 个数。",
        ],
        "状态快照：192, 384, 576",
        [
            "`192` → 桶 `1, 9, 2` 各 +1。",
            "`384` → 桶 `3, 8, 4` 各 +1。",
            "`576` → 桶 `5, 7, 6` 各 +1。",
        ],
        top_tone="sky", bot_tone="mint",
        y_top=144, h_top=246, gap=18, h_bot=242, bullet_size=19.0,
    )
    _ftr(s, 10)


def slide_11_p1618_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 代码 2/3", "P1618 完整代码 2/3：收尾与特判")

    add_code_box(
        s, 64, 146, 700, P1618_CODE[17:33],
        title="p1618_part2.cpp", hl_lines=[1, 4, 12, 14],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=18, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "`cnt[0] > 0` 直接拒掉含数字 `0` 的组合。",
            "检查 `1 ~ 9` 每一位是否**恰好**出现 1 次。",
            "第 29 行拦住 `A/B/C` 为 0 的数据，直接结束。",
        ],
        "边界提醒",
        [
            "为何不写 `cnt[d] == 0`？要防重复。",
            "输入 `0 1 2` 直接印 `No!!!`，不 RE。",
            "题面感叹号是**三个英文 `!`**。",
        ],
        top_tone="violet", bot_tone="pink",
        y_top=146, h_top=240, gap=18, h_bot=240, bullet_size=19.0,
    )
    _ftr(s, 11)


def slide_12_p1618_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 代码 3/3", "P1618 完整代码 3/3：枚举主循环")

    add_code_box(
        s, 64, 146, 700, P1618_CODE[33:],
        title="p1618_part3.cpp", hl_lines=[2, 4, 6, 13],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=34, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "`found` 标记是否至少找到一组解。",
            "从小到大枚举 `x`，输出天然满足升序要求。",
            "整除判断在前，保证 `y, z` 没有小数截断。",
        ],
        "样例核对：`1 2 3`",
        [
            "第 1 组：`x=192` → `384, 576`。",
            "共命中 4 组解，`found` 变为 `true`。",
            "输入 `1 2 4` 无解，印 `No!!!`。",
        ],
        top_tone="sky", bot_tone="amber",
        y_top=146, h_top=240, gap=18, h_bot=240, bullet_size=19.0,
    )
    _ftr(s, 12)


# =====================================================================
# 13–16：高精度引入、选型决策与倒序存储原理
# =====================================================================
def slide_13_why_bigint(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 高精度引入", "为什么需要高精度？装不下啦！")

    add_table(
        s, 64, 152, 1152, 248,
        headers=["C++ 类型", "字节数", "最大能存多少", "大概几位数"],
        rows=[
            ["`int`", "4 字节", "`2,147,483,647`（约 `2.1 × 10^9`）", "9 ~ 10 位"],
            ["`unsigned int`", "4 字节", "`4,294,967,295`（约 `4.2 × 10^9`）", "9 ~ 10 位"],
            ["`long long`", "8 字节", "`9,223,372,036,854,775,807`（`9.2 × 10^{18}`）", "18 ~ 19 位"],
            ["`unsigned long long`", "8 字节", "约 `1.8 × 10^{19}`", "19 ~ 20 位"],
        ],
        col_widths=[250, 140, 572, 190],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 430, 560, 210, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 454, 504, 32, "一旦数字长到几百位……", size=23, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 92, 500, 504, 124, [
        "高精度 A + B：每个数有 **500 位**。",
        "高精度 A × B：每个数有 **2000 位**。",
        "直接用 `ll` 会瞬间溢出成负数或乱码！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=8)

    add_card(s, 656, 430, 560, 210, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 454, 504, 32, "解法：回归小学竖式模拟！", size=23, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 684, 500, 504, 124, [
        "用 `string` 读入，数组每格存 **1 个数位**（0~9）。",
        "按竖式规律逐位进位、借位与错位累加。",
        "想存几千位，就把数组开到几千！",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=8)
    _ftr(s, 13)


def slide_14_decision(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 考场判断", "审题时，什么时候该上高精度？")

    add_arrow(s, 540, 240, 244, 304, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 640, 240, 640, 304, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_arrow(s, 740, 240, 1036, 304, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_flow_node(s, 430, 158, 420, 84, "看题目答案最大可能是多少", "估算上限位数或指数", tone="sky", title_size=22, sub_size=17)

    branches = [
        ("≤ 9 位", "直接用 `int`", "最省心、速度最快；\n留意乘法中间值是否爆 `int`。", "mint", 64),
        ("10 ~ 18 位", "用 `long long`", "别忘了强转防溢出：\n`1LL * a * b` 最稳妥。", "amber", 460),
        ("> 18 位", "先看要不要取模！", "要求对 `10^9+7` 取模就别高精；\n不取模才上高精度！", "pink", 856),
    ]
    for cond, ans, note, tone, x in branches:
        add_card(s, x, 312, 360, 212, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 90, 336, 180, 38, cond, tone=tone, size=17.5)
        add_text(s, x + 22, 390, 316, 36, ans, size=24, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, x + 22, 436, 316, 74, note, size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.4)

    add_callout(
        s, 64, 552, 1152, 86,
        "竞赛小秘密：真正考高精度的题通常会给几百~几千位；\n如果题目写了“答案对 `998244353` 取模”，**千万别傻写高精度**！",
        tone="violet", size=20.5,
    )
    _ftr(s, 14)


def slide_15_reverse_store(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 存储规则", "高精加减乘：为何必须倒序存储？")

    add_card(s, 64, 158, 560, 290, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 186, 512, 32, "正序字符串 `s = \"12345\"`（高位在左）", size=21, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_array_strip(
        s, 0, 272, ["1", "2", "3", "4", "5"],
        cell_w=74, cell_h=58, gap=14,
        indices=["s[0]", "s[1]", "s[2]", "s[3]", "s[4]"],
        tones=["pink", "white", "white", "white", "sky"], size=24, index_size=16,
        center_in=(64, 560),
    )
    add_text(s, 90, 358, 508, 70, "两数位数不同时很难对齐个位；\n最高位一旦进位，还得把**整个数组右移**！", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.42)

    add_card(s, 656, 158, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 680, 186, 512, 32, "倒序存入 `a[]`（个位永远在下标 0）", size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_array_strip(
        s, 0, 272, ["5", "4", "3", "2", "1", "进"],
        cell_w=68, cell_h=58, gap=10,
        indices=["a[0]", "a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["sky", "white", "white", "white", "mint", "amber"], size=23, index_size=16,
        center_in=(656, 560),
    )
    add_text(s, 682, 358, 508, 70, "不管数字多长，`a[i]` 永远代表 **10^{i} 位**！\n最高位进位直接追加到 `a[len++]`，零搬家。", size=19.5, color=T.TONES["mint"]["text"], align=PP_ALIGN.CENTER, line_spacing=1.42)

    add_callout(
        s, 64, 488, 1152, 134,
        "记住这个对应关系：`a[0]` 个位、`a[1]` 十位、`a[2]` 百位 …… `a[i]` 表示 `10^{i}` 位。\n"
        "正因如此，**加法、减法、乘法全都天然对齐**，唯有“高精除以低精”例外（要正序）！",
        tone="sky", size=20.5,
    )
    _ftr(s, 15)


def slide_16_reverse_io_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 存储代码", "字符转数字：倒序读入与倒序打印")

    add_code_box(
        s, 64, 152, 680,
        [
            "string s1;",
            "cin >> s1;",
            "int la = s1.size();",
            "// 倒序读入 + 字符转数字 0 ~ 9",
            "for (int i = 0; i < la; i++)",
            "    a[i] = s1[la - 1 - i] - '0';",
            "",
            "// 算完之后，从最高位倒着打印",
            "for (int i = lc - 1; i >= 0; i--)",
            "    cout << c[i];",
            "cout << '\\n';",
        ],
        title="reverse_io.cpp", hl_lines=[6, 9],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, title_size=16,
    )

    _dual_right_cards(
        s, 772, 444,
        "为什么必须 - '0'？",
        [
            "字符 `'0'` 的 ASCII 码是 **48**。",
            "字符 `'5'` 其实是 `53`，`53 - 48 = 5`。",
            "忘减 `'0'`，算出来全是乱码！",
        ],
        "手推：s1 = \"905\"（la = 3）",
        [
            "`i=0`：`s1[2] - '0' = 5` → `a[0]`。",
            "`i=1`：`s1[1] - '0' = 0` → `a[1]`。",
            "`i=2`：`s1[0] - '0' = 9` → `a[2]`。",
        ],
        top_tone="amber", bot_tone="sky",
        y_top=152, h_top=232, gap=18, h_bot=242, bullet_size=19.0,
    )
    add_callout(
        s, 64, 548, 680, 76,
        "小技巧：`s1[la - 1 - i]` 当 `i=0` 指向末位，当 `i=la-1` 指向首位。",
        tone="mint", size=19,
    )
    _ftr(s, 16)


# =====================================================================
# 17–20：高精度加法（洛谷 P1601）竖式 + 推演 + 大字分栏代码
# =====================================================================
def slide_17_add_vertical(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 高精加法图解", "洛谷 P1601：竖式加法 987 + 45")

    # 左侧：完整竖式示意图（倒序对应）
    add_card(s, 64, 152, 640, 480, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 584, 32, "小学竖式 vs 倒序数组对齐", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 进位行
    add_text(s, 98, 232, 92, 34, "进位:", size=19, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 224, 228, ["1", "1", "1", " "], cell_w=82, cell_h=38, gap=16, tones=["amber", "amber", "amber", "white"], size=20)

    # 被加数 a = 987 -> [7, 8, 9]
    add_text(s, 98, 286, 92, 56, "a = 987", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 224, 286, ["0", "9", "8", "7"], cell_w=82, cell_h=56, gap=16, tones=["white", "sky", "sky", "sky"], size=25)

    # 加数 b = 45 -> [5, 4]
    add_text(s, 98, 358, 92, 56, "+ b = 45", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 224, 358, ["0", "0", "4", "5"], cell_w=82, cell_h=56, gap=16, tones=["white", "white", "violet", "violet"], size=25)

    add_line(s, 114, 434, 646, 434, color=T.PRIMARY, width_px=2.6)

    # 结果 c = 1032
    add_text(s, 98, 456, 92, 56, "结果 c", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 224, 456, ["1", "0", "3", "2"], cell_w=82, cell_h=56, gap=16, tones=["amber", "mint", "mint", "mint"], size=25)

    # 底部对应下标
    add_array_strip(s, 224, 540, ["i=3", "i=2", "i=1", "i=0"], cell_w=82, cell_h=34, gap=16, tones=["slate", "slate", "slate", "slate"], size=16.5)
    add_text(s, 92, 588, 584, 28, "全局数组未赋值的位默认是 `0`，直接参与相加！", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 右侧：核心不变量 + 边界
    _dual_right_cards(
        s, 732, 484,
        "加法核心三连公式",
        [
            "`sum = a[i] + b[i] + carry`。",
            "留下个位：`c[i] = sum % 10`。",
            "传递进位：`carry = sum / 10`。",
        ],
        "数据规模与易漏点",
        [
            "P1601 长度 `≤ 500`，`Maxn` 开 `505` 够用。",
            "两数相加最多只多 **1 位**（如 `999+1`）。",
            "若 `carry > 0`，补 `c[lc++] = carry;`。",
        ],
        top_tone="sky", bot_tone="mint",
        y_top=152, h_top=226, gap=22, h_bot=232, bullet_size=19.5,
    )
    _ftr(s, 17)


def slide_18_add_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 高精加法推演", "手推 987 + 45：逐位相加与进位")

    steps = [
        ("i = 0", "个位", "7 + 5 + 0 = 12", "写 `c[0] = 2`\n`carry = 1`", "sky", 64),
        ("i = 1", "十位", "8 + 4 + 1 = 13", "写 `c[1] = 3`\n`carry = 1`", "violet", 358),
        ("i = 2", "百位", "9 + 0 + 1 = 10", "写 `c[2] = 0`\n`carry = 1`", "amber", 652),
        ("收尾", "最高位", "carry = 1 > 0", "补 `c[3] = 1`\n`lc` 变 4！", "mint", 946),
    ]
    for tag, pos, expr, act, tone, x in steps:
        add_card(s, x, 156, 270, 232, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 20, 180, 102, 34, tag, tone=tone, size=16.5)
        add_text(s, x + 130, 180, 120, 34, pos, size=17.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_rect(s, x + 18, 234, 234, 50, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 22, 234, 226, 50, expr, size=19, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, x + 20, 300, 230, 72, act, size=19, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.42)

    add_card(s, 64, 414, 1152, 224, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 434, 1088, 32, "最终倒序数组 `c[0..3]` → 倒着打印即为 `1032`", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_array_strip(
        s, 0, 506, ["2", "3", "0", "1"],
        cell_w=118, cell_h=60, gap=28,
        indices=["c[0] 个位", "c[1] 十位", "c[2] 百位", "c[3] 千位"],
        tones=["sky", "violet", "amber", "mint"], size=26, index_size=16,
        center_in=(64, 1152),
    )
    add_text(s, 96, 586, 1088, 32, "核对：987 + 45 = **1032**（正确）  |  输出循环：`for (int i = lc - 1; i >= 0; i--)`", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.0)
    _ftr(s, 18)


def slide_19_add_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 高精加法代码 1/2", "P1601 完整代码 1/2：倒序读入")

    add_code_box(
        s, 64, 146, 700, BIG_ADD_CODE[:13],
        title="p1601_part1.cpp", hl_lines=[2, 4, 11, 13],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "`a, b, c` 开成**全局数组**，自动清零。",
            "多留 `+5` 格，防止下标边界意外越界。",
            "两个 `for` 分别倒序写入并 `- '0'` 转整数。",
        ],
        "变量快照：\"987\" 与 \"45\"",
        [
            "`la = 3` → `a = [7, 8, 9, 0, ...]`。",
            "`lb = 2` → `b = [5, 4, 0, 0, ...]`。",
            "短数高位全是 0，循环无需写特判！",
        ],
        top_tone="sky", bot_tone="mint",
        y_top=146, h_top=236, gap=20, h_bot=224, bullet_size=19,
    )
    _ftr(s, 19)


def slide_20_add_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 高精加法代码 2/2", "P1601 完整代码 2/2：进位与输出")

    add_code_box(
        s, 64, 146, 700, BIG_ADD_CODE[13:],
        title="p1601_part2.cpp", hl_lines=[1, 4, 5, 6, 8, 9],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "`lc` 初始取较长者 `max(la, lb)`。",
            "循环顺序固定：求和 → 取余 → 进位。",
            "有残余进位就 `c[lc++] = carry`。",
        ],
        "边界样例核对",
        [
            "`999 + 1`：循环完补进位得 `1000`。",
            "`0 + 0`：`lc = 1`，直接打印 `0`。",
            "时间复杂度：`O(max(la, lb))`。",
        ],
        top_tone="violet", bot_tone="amber",
        y_top=146, h_top=240, gap=18, h_bot=240, bullet_size=19.0,
    )
    _ftr(s, 20)


# =====================================================================
# 21–28：高精度减法（洛谷 P2142）规则 + 竖式 + cmp + 五分栏大字代码
# =====================================================================
def slide_21_sub_overview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法规则", "洛谷 P2142：高精减法三步走")

    cards = [
        ("1", "先比大小定符号", "sky", "大减小才好借位！\n若 `a < b`：先印 `'-'`，\n再反过来算 `b - a`。", "`5 - 12` → 印 `-` 算 `12 - 5`"),
        ("2", "不够减借 1 当 10", "violet", "`t = x[i] - y[i] - borrow`\n若 `t < 0`：`t += 10`,\n`borrow = 1`；否则归 0。", "`1000 - 1` 连续借位全自动"),
        ("3", "去除高位前导零", "amber", "减完高位可能剩一堆 `0`：\n`while (lc > 1 &&`\n`    c[lc - 1] == 0) lc--;`", "守住 `lc > 1`，保留 `0`！"),
    ]
    for (num, title, tone, desc, ex), x in zip(cards, [64, 460, 856]):
        add_card(s, x, 156, 360, 300, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 182, 316, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_text(s, x + 24, 244, 312, 134, desc, size=19.5, color=T.TEXT, line_spacing=1.46)
        add_rect(s, x + 18, 390, 324, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 24, 390, 312, 48, ex, size=16.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 64, 482, 1152, 156, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 500, 1088, 30, "示例：`1000 - 999` 借位后的数组变化（去前导零前后对比）", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_array_strip(
        s, 0, 560, ["1", "0", "0", "0"],
        cell_w=88, cell_h=50, gap=14,
        indices=["c[0]", "c[1]", "c[2]", "c[3]"],
        tones=["mint", "pink", "pink", "pink"], size=22, index_size=16,
        center_in=(160, 460),
    )
    add_arrow(s, 626, 585, 694, 585, color=T.PRIMARY, width_px=2.8)
    add_text(s, 614, 544, 92, 28, "去零", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_array_strip(
        s, 0, 560, ["1"],
        cell_w=108, cell_h=50, gap=14,
        indices=["c[0]"],
        tones=["mint"], size=24, index_size=16,
        center_in=(718, 220),
    )
    add_text(s, 924, 558, 266, 56, "输出：**`1`**\n而不是 `0001`！", size=19.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)
    _ftr(s, 21)


def slide_22_sub_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法图解", "手推 1000 - 999：连续借位竖式")

    add_table(
        s, 64, 152, 1152, 294,
        headers=["轮次", "被减位 `x[i]`", "减位 `y[i]`", "进前借位 `borrow`", "`t = x[i]-y[i]-borrow`", "结果 `c[i]` & 新借位"],
        rows=[
            ["i = 0", "0", "9", "0", "0 - 9 - 0 = -9 < 0", "`c[0] = 1`, `borrow = 1`"],
            ["i = 1", "0", "9", "1", "0 - 9 - 1 = -10 < 0", "`c[1] = 0`, `borrow = 1`"],
            ["i = 2", "0", "9", "1", "0 - 9 - 1 = -10 < 0", "`c[2] = 0`, `borrow = 1`"],
            ["i = 3", "1", "0", "1", "1 - 0 - 1 = 0 >= 0", "`c[3] = 0`, `borrow = 0`"],
        ],
        col_widths=[104, 150, 128, 200, 264, 306],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 474, 1152, 162, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 494, 1088, 32, "为什么不用担心 `t` 会小于 `-10`？", size=22.5, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_text(
        s, 96, 536, 1088, 84,
        "每一位最小是 `0 - 9 - 1 = -10`，所以只要 `t < 0`，**加一次 `10` 就必然落回 `0 ~ 9`**！\n"
        "因为事先保证了 `x >= y`，最高位算完 `borrow` 一定归 `0`。",
        size=20, color=T.TEXT, line_spacing=1.44,
    )
    _ftr(s, 22)


def slide_23_sub_cmp_why(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法推导", "为何 cmp 先比长度，再比高位？")

    add_card(s, 64, 156, 560, 344, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 182, 504, 32, "大整数比大小两条铁律", size=23, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)

    add_rect(s, 90, 228, 508, 114, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=10)
    add_chip(s, 106, 238, 156, 30, "规则 1：比长度", tone="sky", size=16.5)
    add_text(s, 106, 276, 476, 56, "没有前导零时，位数多的一定更大！\n例：`\"100\"`（3 位） > `\"99\"`（2 位）", size=18.0, color=T.TEXT, line_spacing=1.24)

    add_rect(s, 90, 354, 508, 132, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=10)
    add_chip(s, 106, 364, 178, 30, "规则 2：从高位比", tone="violet", size=16.5)
    add_text(s, 106, 402, 476, 74, "长度相同时，从 `la - 1` 往 `0` 逐位比，\n**第一个不相等的位**直接决定大小！\n例：`345` vs `329` → 十位 `4 > 2`。", size=18.0, color=T.TEXT, line_spacing=1.24)

    add_card(s, 656, 156, 560, 344, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 32, "函数传参交换：省去搬运大数组", size=23, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 684, 236, 504, 230, [
        "新手常用 `swap` 交换上万位数组，既慢又啰嗦。",
        "直接写 `sub(int x[], int lx, int y[])`：",
        "`a >= b` 时调用 `sub(a, la, b)`。",
        "`a < b` 时先输出 `'-'`，再调 `sub(b, lb, a)`！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(
        s, 64, 532, 1152, 102,
        "思考：如果 `a == b`（如 `123 - 123`），`cmp` 返回 `true` 不输出负号，\n"
        "最后去前导零守住 `lc > 1`，**正确输出 `0` 而不会出现 `-0`！**",
        tone="amber", size=20.5,
    )
    _ftr(s, 23)


def slide_24_sub_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法代码 1/5", "P2142 完整代码 1/5：cmp 判大小")

    add_code_box(
        s, 64, 146, 700, BIG_SUB_CODE[:13],
        title="p2142_part1.cpp", hl_lines=[2, 5, 8, 11, 12],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "P2142 长度 `10086`，`Maxn` 取 `10090`。",
            "`la != lb` 时位数多者直接胜出。",
            "从最高位 `la - 1` 倒着往 `0` 比较。",
        ],
        "为什么相等返回 true？",
        [
            "相等代表 `a - b = 0`，**不该输出负号**。",
            "返回 `true` 走正数分支，不印 `-`。",
            "彻底杜绝 `-0` 这个高频 WA 边界！",
        ],
        top_tone="sky", bot_tone="mint",
        y_top=146, h_top=240, gap=18, h_bot=240, bullet_size=19.0,
    )
    _ftr(s, 24)


def slide_25_sub_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法代码 2/5", "P2142 完整代码 2/5：sub 借位循环")

    add_code_box(
        s, 64, 146, 700, BIG_SUB_CODE[13:27],
        title="p2142_part2.cpp", hl_lines=[3, 6, 7, 9, 10],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "`x` 一定大于等于 `y`，循环长度 `lx`。",
            "每轮同时减 `y[i]` 和上轮 `borrow`。",
            "`t >= 0` 时**必须**把 `borrow` 清零！",
        ],
        "状态提醒：`borrow` 忘记清零",
        [
            "如果不写 `else borrow = 0;`，借位会一直传下去。",
            "例：`105 - 12` 十位借走后，百位多减 1 错成 `-1`！",
            "`c[i] = t` 存入本位最终结果。",
        ],
        top_tone="violet", bot_tone="pink",
        y_top=146, h_top=236, gap=20, h_bot=224, bullet_size=19,
    )
    _ftr(s, 25)


def slide_26_sub_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法代码 3/5", "P2142 完整代码 3/5：去零与输出")

    add_code_box(
        s, 64, 146, 700, BIG_SUB_CODE[27:35],
        title="p2142_part3.cpp", hl_lines=[2, 3, 4, 5],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=28, title_size=16,
    )
    # 代码下方：去前导零动态图示
    add_card(s, 64, 462, 700, 174, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 90, 480, 648, 28, "图示：`c = [1, 0, 0, 0]` → `lc` 从 4 退到 1（停！）", size=19, color=T.TONES["amber"]["text"], bold=True, line_spacing=1.0)
    add_array_strip(
        s, 0, 540, ["1", "0", "0", "0"],
        cell_w=82, cell_h=52, gap=14,
        indices=["c[0] 留", "c[1] 删", "c[2] 删", "c[3] 删"],
        tones=["mint", "pink", "pink", "pink"], size=23, index_size=16,
        center_in=(90, 440),
    )
    add_text(s, 546, 540, 198, 52, "打印 `c[0] = 1`", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "结果长度上限是 `lx`，先令 `lc = lx`。",
            "从高位 `c[lc - 1]` 往低位删掉 `0`。",
            "倒序打印 `c[lc - 1]` 到 `c[0]`。",
        ],
        "为什么守住 lc > 1？",
        [
            "结果是 **`0`**（如 `999 - 999`）时：",
            "只写 `c[lc - 1] == 0`，`lc` 会变 `0`！",
            "加上 `lc > 1`，保留 `c[0] = 0`。",
        ],
        top_tone="sky", bot_tone="amber",
        y_top=146, h_top=240, gap=18, h_bot=240, bullet_size=19.0,
    )
    _ftr(s, 26)


def slide_27_sub_code4(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法代码 4/5", "P2142 完整代码 4/5：读入与倒序")

    add_code_box(
        s, 64, 146, 700, BIG_SUB_CODE[35:44],
        title="p2142_part4.cpp", hl_lines=[3, 5, 7, 9],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=36, title_size=16,
    )
    # 代码下方：读入倒序映射图示
    add_card(s, 64, 488, 700, 148, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 90, 506, 648, 28, "输入 `\"98\"` 与 `\"123\"` 倒序存入后（个位对齐）：", size=19, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 96, 558, 120, 48, "a (`la=2`):", size=18.5, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(s, 224, 558, ["8", "9"], cell_w=64, cell_h=48, gap=10, tones=["sky", "sky"], size=22)
    add_text(s, 404, 558, 120, 48, "b (`lb=3`):", size=18.5, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(s, 532, 558, ["3", "2", "1"], cell_w=64, cell_h=48, gap=10, tones=["violet", "violet", "violet"], size=22)

    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "大整数用 `string` 读入，长度可达上万位。",
            "分别记录 `la, lb` 供 `cmp` 与 `sub` 使用。",
            "统一 `- '0'` 倒序转成数字数组 `a, b`。",
        ],
        "数据范围提醒",
        [
            "P2142 题目保证输入没有前导零。",
            "变式题有前导零时，读入后先删。",
            "时间复杂度：`O(max(la, lb))`。",
        ],
        top_tone="sky", bot_tone="mint",
        y_top=146, h_top=236, gap=20, h_bot=234, bullet_size=19,
    )
    _ftr(s, 27)


def slide_28_sub_code5(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 高精减法代码 5/5", "P2142 完整代码 5/5：定号调用")

    add_code_box(
        s, 64, 146, 700, BIG_SUB_CODE[44:],
        title="p2142_part5.cpp", hl_lines=[1, 2, 5, 6],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=45, title_size=16,
    )
    # 代码下方：双分支流程图
    add_card(s, 64, 488, 700, 148, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_arrow(s, 260, 562, 304, 534, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 260, 562, 304, 592, color=T.TONES["pink"]["strong"], width_px=2.2)
    add_flow_node(s, 92, 532, 168, 60, "cmp(la, lb)", tone="sky", title_size=19)
    add_flow_node(s, 310, 506, 426, 48, "true（a >= b）：sub(a, la, b)", tone="mint", title_size=18.5)
    add_flow_node(s, 310, 566, 426, 48, "false（a < b）：先印 '-' 再 sub(b, lb, a)", tone="pink", title_size=18.5)

    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "按 `cmp` 决定传参顺序，零拷贝！",
            "`a < b` 先印 `'-'`，`sub` 不管符号。",
            "两个分支共享 `sub`，简洁好背。",
        ],
        "样例核对：`98 - 123`",
        [
            "`la=2 < lb=3` → 返回 `false`。",
            "先印 `'-'`，再算 `123 - 98 = 25`。",
            "屏幕最终输出：**`-25`**（正确）。",
        ],
        top_tone="violet", bot_tone="mint",
        y_top=146, h_top=236, gap=20, h_bot=234, bullet_size=19,
    )
    _ftr(s, 28)


# =====================================================================
# 29–32：高精度乘法（洛谷 P1303）矩阵 + 进位表 + 二分栏大字代码
# =====================================================================
def slide_29_mul_matrix(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 高精乘法规律", "洛谷 P1303：错位累加 c[i + j]")

    add_card(s, 64, 152, 624, 342, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 576, 30, "以 `123 × 45` 为例（倒序：`a=[3,2,1], b=[5,4]`）", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_table(
        s, 88, 218, 576, 224,
        headers=["`a[i] × b[j]`", "j = 0 (`b[0]=5`)", "j = 1 (`b[1]=4`)"],
        rows=[
            ["i = 0 (`3`)", "3×5 = 15 → `c[0]`", "3×4 = 12 → `c[1]`"],
            ["i = 1 (`2`)", "2×5 = 10 → `c[1]`", "2×4 = 8 → `c[2]`"],
            ["i = 2 (`1`)", "1×5 = 5 → `c[2]`", "1×4 = 4 → `c[3]`"],
        ],
        col_widths=[164, 206, 206],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    add_text(s, 88, 454, 576, 28, "数学本质：10^{i} × 10^{j} = 10^{i+j}，下标直接相加！", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_card(s, 716, 152, 500, 342, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 744, 178, 444, 32, "最稳写法：先累加，再统一进位", size=22.5, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 744, 226, 444, 246, [
        "**第一步**：二重循环不急着进位，直接累加 `c[i + j] += a[i] * b[j]`。",
        "**第二步**：一遍单循环扫完进位：`c[i + 1] += c[i] / 10; c[i] %= 10;`。",
        "**防溢出核对**：每对积最大 `81`，2000 位最多累加 `1.6 × 10^5`，远不爆 `int`！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.34)

    add_card(s, 64, 518, 1152, 120, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 530, 360, 96, "累加完尚未进位：\n`c = [15, 22, 13, 4]`\n统一进位后 → **`5535`**", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)
    add_array_strip(
        s, 0, 560, ["5", "3", "5", "5"],
        cell_w=104, cell_h=52, gap=18,
        indices=["c[0]", "c[1]", "c[2]", "c[3]"],
        tones=["sky", "sky", "sky", "mint"], size=24, index_size=16,
        center_in=(474, 710),
    )
    _ftr(s, 29)


def slide_30_mul_carry_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 高精乘法图解", "手推 123 × 45：统一进位全过程")

    add_table(
        s, 64, 152, 1152, 278,
        headers=["下标 `i`", "进位前 `c[i]`", "向高位进位 `c[i] / 10`", "留下 `c[i] %= 10`", "更新后 `c[i + 1]`"],
        rows=[
            ["i = 0", "15", "+1", "5", "22 + 1 = 23"],
            ["i = 1", "23", "+2", "3", "13 + 2 = 15"],
            ["i = 2", "15", "+1", "5", "4 + 1 = 5"],
            ["i = 3", "5", "0", "5", "0（最高位 `c[4]=0` 后续删）"],
        ],
        col_widths=[140, 190, 250, 220, 352],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 456, 560, 182, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 92, 480, 504, 32, "数组到底要开多大？", size=23, color=T.TONES["amber"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 92, 524, 504, 102, [
        "`la` 位数 × `lb` 位数，最长 **`la + lb` 位**。",
        "`c[]` 必须开到 `Maxn * 2 + 5`（**两倍空间**）！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 656, 456, 560, 182, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 480, 504, 32, "必考边界：乘数为 0！", size=23, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 684, 524, 504, 102, [
        "`12345 × 0` 算完 `c` 全为 0，但 `lc = 6`。",
        "必须用 `lc > 1 && c[lc - 1] == 0` 删成 **`0`**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)
    _ftr(s, 30)


def slide_31_mul_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 高精乘法代码 1/2", "P1303 完整代码 1/2：数组与读入")

    add_code_box(
        s, 64, 146, 700, BIG_MUL_CODE[:14],
        title="p1303_part1.cpp", hl_lines=[2, 5, 12, 14],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "P1303 乘数 2000 位，积最长 4000 位。",
            "第 5 行写 `c[Maxn * 2 + 5]` 加倍！",
            "读入与倒序转换和加减法**完全一样**。",
        ],
        "变量快照：123 × 45",
        [
            "`la = 3` → `a = [3, 2, 1]`。",
            "`lb = 2` → `b = [5, 4]`。",
            "全局数组 `c[]` 初始全为 `0`。",
        ],
        top_tone="sky", bot_tone="mint",
        y_top=146, h_top=240, gap=20, h_bot=224, bullet_size=19,
    )
    _ftr(s, 31)


def slide_32_mul_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 高精乘法代码 2/2", "P1303 完整代码 2/2：累加与进位")

    add_code_box(
        s, 64, 146, 700, BIG_MUL_CODE[14:],
        title="p1303_part2.cpp", hl_lines=[3, 7, 8, 10, 11],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=15, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "二重循环必用 **`+=`**，不能用 `=`。",
            "进位先加 `c[i] / 10`，再 `c[i] %= 10`。",
            "去前导零后倒序输出 `c[lc-1..0]`。",
        ],
        "复杂度与边界",
        [
            "时间复杂度：`O(la × lb)`。",
            "`2000×2000 = 4×10^6`，约 20 ms 过。",
            "`0 × 99999` 去零后输出单个 **`0`**。",
        ],
        top_tone="violet", bot_tone="amber",
        y_top=146, h_top=240, gap=20, h_bot=224, bullet_size=19,
    )
    _ftr(s, 32)


# =====================================================================
# 33–36：高精度除以低精度（洛谷 P1480）规则 + 防溢出图解 + 二分栏代码
# =====================================================================
def slide_33_div_overview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 高精除低精规则", "洛谷 P1480：只有除法正序计算！")

    add_callout(
        s, 64, 150, 1152, 70,
        "回忆小学长除法：除数 `b` 是普通整数，我们**从最高位往最低位**逐位下拉，边攒余数边写商！",
        tone="violet", size=20.5,
    )

    add_table(
        s, 64, 240, 1152, 266,
        headers=["轮次", "当前位 `a[i]`", "拉下来：`r = r * 10 + a[i]`", "商：`c[i] = r / 5`", "新余数：`r %= 5`"],
        rows=[
            ["i = 0", "1", "0 × 10 + 1 = 1", "0（前导零）", "1"],
            ["i = 1", "2", "1 × 10 + 2 = 12", "2", "2"],
            ["i = 2", "3", "2 × 10 + 3 = 23", "4", "3"],
            ["i = 3", "4", "3 × 10 + 4 = 34", "6", "4（最终余数）"],
        ],
        col_widths=[124, 168, 340, 260, 260],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 530, 1152, 108, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 96, 544, 1088, 80,
        "商数组 `c = [0, 2, 4, 6]` → **从左跳过开头 `0`** → 输出 **`246`**（余数是 `4`，核对：`246 × 5 + 4 = 1234`！）\n"
        "注意：和加减乘相反，这里**读入正序、遍历正序、去零正序、输出也正序**！",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    _ftr(s, 33)


def slide_34_div_overflow_visual(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 高精除低精图解", "长除法竖式与 ll 余数防爆演示")

    # 左侧：1234 / 5 正序数组流向图
    add_card(s, 64, 154, 610, 476, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 554, 32, "正序数组 `a` 与商数组 `c`（`pos` 右移去零）", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_text(s, 96, 250, 100, 48, "被除数 a:", size=18.5, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(s, 214, 250, ["1", "2", "3", "4"], cell_w=92, cell_h=54, gap=14, indices=["a[0]", "a[1]", "a[2]", "a[3]"], tones=["sky", "sky", "sky", "sky"], size=24, index_size=16)

    add_arrow(s, 260, 316, 260, 358, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 366, 316, 366, 358, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 472, 316, 472, 358, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 578, 316, 578, 358, color=T.PRIMARY, width_px=2.2)

    add_text(s, 96, 384, 100, 48, "商数组 c:", size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(s, 214, 384, ["0", "2", "4", "6"], cell_w=92, cell_h=54, gap=14, indices=["跳过", "pos=1", "c[2]", "c[3]"], tones=["pink", "mint", "mint", "mint"], size=24, index_size=16)

    add_rect(s, 96, 464, 546, 144, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=12)
    add_text(
        s, 116, 476, 506, 120,
        "去前导零守卫：`while (pos < la - 1 && c[pos] == 0) pos++;`\n"
        "当被除数 `< b`（如 `3 ÷ 5`）时，`pos` 停在末位 `la - 1`，\n"
        "正确输出 **`0`**，不会打印空白！",
        size=18.0, color=T.TEXT, line_spacing=1.32,
    )

    # 右侧：为什么 r 必须开 long long
    add_card(s, 702, 154, 514, 476, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 730, 180, 458, 32, "血泪坑：余数 r 为什么爆 int？", size=23, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 730, 234, 458, 224, [
        "P1480 中除数 `b` 最大可达 **`10^9`**。",
        "每轮前余数 `r` 最大为 `b - 1 = 999,999,999`。",
        "执行 `r * 10 + a[i]` 时最大值飙到 **`10^{10}`**！",
        "`int` 上限仅 `2.1 × 10^9`，直接溢出 WA！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_rect(s, 730, 478, 458, 122, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(
        s, 750, 496, 418, 86,
        "解法：把 **`b`** 和 **`r`** 都声明成 **`ll`**！\n"
        "(`ll` 上限 `9.2 × 10^{18}`，容纳 `10^{10}` 绰绰有余)\n"
        "顺手福利：循环结束后 `r` 就是精确余数 `A % b`！",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.38,
    )
    _ftr(s, 34)


def slide_35_div_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 高精除低精代码 1/2", "P1480 完整代码 1/2：正序读入")

    add_code_box(
        s, 64, 146, 700, BIG_DIV_CODE[:13],
        title="p1480_part1.cpp", hl_lines=[4, 9, 13],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "第 4 行：`typedef long long ll;`。",
            "除数 `b` 是低精整数，仍开成 `ll`。",
            "第 13 行用 **`s[i] - '0'`** 正序存！",
        ],
        "与加减乘的鲜明对比",
        [
            "加减乘：`a[i] = s[la-1-i] - '0'`。",
            "除低精：`a[i] = s[i] - '0'`（正序）。",
            "被除数 ≤ 5000 位，`Maxn` 开 `5005`。",
        ],
        top_tone="violet", bot_tone="sky",
        y_top=146, h_top=240, gap=16, h_bot=240, bullet_size=19.0,
    )
    _ftr(s, 35)


def slide_36_div_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 高精除低精代码 2/2", "P1480 完整代码 2/2：长除与输出")

    add_code_box(
        s, 64, 146, 700, BIG_DIV_CODE[13:],
        title="p1480_part2.cpp", hl_lines=[1, 4, 5, 6, 9],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    _dual_right_cards(
        s, 788, 428,
        "逐行要点解析",
        [
            "`ll r` 存余数，防 `r * 10` 爆 `int`。",
            "先求商 `r / b`，再更新余数 `r %= b`。",
            "从 `pos=0` 跳前导 `0`，留末位保 `0`。",
        ],
        "复杂度与扩展用途",
        [
            "复杂度 `O(la)`，5000 位不到 1 ms。",
            "若题目只求 `A % b`，直接印最后 `r`！",
            "若 `b` 也很大，需配合减法试商。",
        ],
        top_tone="mint", bot_tone="amber",
        y_top=146, h_top=240, gap=16, h_bot=240, bullet_size=19.0,
    )
    _ftr(s, 36)


# =====================================================================
# 37–41：四则全景速查表、3 页结构化四段避坑卡与总结题单
# =====================================================================
def slide_37_cheatsheet(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 速查对照", "高精度四则运算全景速查表")

    add_table(
        s, 64, 152, 1152, 386,
        headers=["运算 / 题号", "存储 & 遍历", "结果上限", "核心动作", "最易踩坑"],
        rows=[
            ["高精 + P1601", "倒序 · 低→高", "`max(la,lb)+1`", "`sum=a[i]+b[i]+carry`\n留余进商", "忘处理最后的 `carry`"],
            ["高精 - P2142", "倒序 · 低→高", "`max(la,lb)`", "`cmp` 定号，借 1 加 10，\n去前导零保 1 位", "漏负号 / 忘清 `borrow`"],
            ["高精 × P1303", "倒序 · 二重", "`la + lb`", "`c[i+j] += a[i]*b[j]`\n最后统一进位", "`c` 没加倍 / 乘 `0` 边界"],
            ["高精 ÷ P1480", "**正序 · 高→低**", "`la`", "`r = r*10 + a[i]`\n`c[i] = r/b, r %= b`", "余数 `r` 没开 `ll` 溢出"],
        ],
        col_widths=[185, 180, 175, 342, 270],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(
        s, 64, 560, 1152, 82,
        "记忆口诀：**加减乘全倒序，唯有除低精正序**；凡可能留多余 `0`（减/乘/除），统一去前导零保 1 位！",
        tone="sky", size=20,
    )
    _ftr(s, 37)


def slide_38_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 避坑卡片 1/3", "高频 Bug 1–2：删空 0 与忘减 '0'")

    _pitfall_card(
        s, 64, 152, 560, 494,
        "1", "去前导零把 0 删空", "pink",
        "结果为 0（如 `999-999`、`123×0`）时，循环停不下来导致输出空白！",
        "while (c[lc - 1] == 0)\n    lc--;  // lc 减到 0 无输出!",
        "while (lc > 1 && c[lc - 1] == 0)\n    lc--;  // 除法用 pos < la - 1",
        "口诀：去零必守“留一位”，否则答 0 变空白！",
    )
    _pitfall_card(
        s, 656, 152, 560, 494,
        "2", "字符数字忘减 '0'", "amber",
        "把 `string` 里的字符直接塞进 `int` 数组，存进去的是 ASCII 码 `48 ~ 57`。",
        "a[i] = s1[la - 1 - i];\n// 存入的是 48~57, 不是 0~9!",
        "a[i] = s1[la - 1 - i] - '0';\n// 减去 '0' (48) 才是真数位!",
        "口诀：字符进数组先减 `'0'`，否则结果飞上天！",
    )
    _ftr(s, 38)


def slide_39_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 避坑卡片 2/3", "高频 Bug 3–4：漏负号与余数溢出")

    _pitfall_card(
        s, 64, 152, 560, 494,
        "3", "高精减法漏判负号", "pink",
        "直接算 `5 - 12` 时最高位仍要借位，没有提前比较大小就会输出错乱负数。",
        "sub(a, la, b);\n// 没判 a < b, 结果全是乱码!",
        "if (cmp(la, lb)) sub(a, la, b);\nelse { cout << '-'; sub(b, lb, a); }",
        "口诀：高精减法先 `cmp`，小减大就先吐 `'-'`！",
    )
    _pitfall_card(
        s, 656, 152, 560, 494,
        "4", "高精除低精 r 爆 int", "amber",
        "除数 `b` 接近 `10^9` 时，`r * 10` 高达 `10^{10}`，远超 `int` 的 `2.1 × 10^9`。",
        "int b, r = 0;\nr = r * 10 + a[i];  // 溢出!",
        "ll b, r = 0;\nr = r * 10 + a[i];  // ll 安全!",
        "口诀：除低精里 `b` 和 `r`，两个变量全开 `ll`！",
    )
    _ftr(s, 39)


def slide_40_pitfalls_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 避坑卡片 3/3", "高频 Bug 5–6：数组开小与除零 RE")

    _pitfall_card(
        s, 64, 152, 560, 494,
        "5", "乘法 c[] 空间只开一半", "violet",
        "`la` 位数乘 `lb` 位数最多有 `la + lb` 位，只开 `Maxn` 会越界写入邻近内存。",
        "int a[Maxn + 5], b[Maxn + 5];\nint c[Maxn + 5];  // 长度不够!",
        "int a[Maxn + 5], b[Maxn + 5];\nint c[Maxn * 2 + 5];  // 务必加倍",
        "口诀：乘法结果长度加倍，数组一定开 `2 * Maxn`！",
    )
    _pitfall_card(
        s, 656, 152, 560, 494,
        "6", "比例枚举漏判 A == 0", "sky",
        "像洛谷 P1618 数据范围包含 `0`，直接 `% A` 或 `/ A` 会立刻触发浮点异常 RE。",
        "if (x * B % A != 0) continue;\n// A == 0 直接除零崩溃 RE!",
        "if (A == 0 || B == 0 || C == 0)\n{ cout << \"No!!!\" << '\\n'; return 0; }",
        "口诀：写 `/` 和 `%` 前抬头看一眼，分母能不能是 `0`！",
    )
    _ftr(s, 40)


def slide_41_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 总结与练习", "一页回顾第 4 讲 & 洛谷必刷题单")

    add_card(s, 64, 152, 560, 408, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "本讲核心笔记", size=23, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_bullets(s, 92, 224, 504, 316, [
        "**枚举优化**：先算量级，用等式压维度。",
        "**倒序存储**：加减乘个位放 `0`，进位追加。",
        "**高精减法**：先 `cmp` 定号，去零保 1 位。",
        "**高精乘法**：`c[i+j] += a[i]*b[j]`，开两倍。",
        "**高精除低精**：正序算，`ll r = r*10+a[i]`。",
    ], size=19.5, space_after=16, line_spacing=1.38)

    add_card(s, 656, 152, 560, 408, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "洛谷课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_table(
        s, 684, 224, 504, 260,
        headers=["题号", "题目", "核心考点"],
        rows=[
            ["P1618", "三连击（升级版）", "降维枚举+桶"],
            ["P1601", "A+B（高精）", "倒序加法"],
            ["P2142", "高精度减法", "比大小+借位"],
            ["P1303", "A*B Problem", "错位累加+乘0"],
            ["P1480", "A/B Problem", "正序 + ll 余数"],
        ],
        col_widths=[104, 206, 194],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 504, 504, 36, "下讲预告：**第 5 讲 · 排序、自定义规则与离散化**", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 582, 1152, 62, "建议练法：合上课件，独立默写加、减、乘、除四个模板并全部交洛谷 AC！", tone="mint", size=20)
    _ftr(s, 41)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_enum_basics,
        slide_04_enum_budget,
        slide_05_enum_opt_overview,
        slide_06_opt_dim_code,
        slide_07_opt_bound_bucket,
        slide_08_p1618_intro,
        slide_09_p1618_analysis,
        slide_10_p1618_code1,
        slide_11_p1618_code2,
        slide_12_p1618_code3,
        slide_13_why_bigint,
        slide_14_decision,
        slide_15_reverse_store,
        slide_16_reverse_io_code,
        slide_17_add_vertical,
        slide_18_add_trace,
        slide_19_add_code1,
        slide_20_add_code2,
        slide_21_sub_overview,
        slide_22_sub_trace,
        slide_23_sub_cmp_why,
        slide_24_sub_code1,
        slide_25_sub_code2,
        slide_26_sub_code3,
        slide_27_sub_code4,
        slide_28_sub_code5,
        slide_29_mul_matrix,
        slide_30_mul_carry_trace,
        slide_31_mul_code1,
        slide_32_mul_code2,
        slide_33_div_overview,
        slide_34_div_overflow_visual,
        slide_35_div_code1,
        slide_36_div_code2,
        slide_37_cheatsheet,
        slide_38_pitfalls_1,
        slide_39_pitfalls_2,
        slide_40_pitfalls_3,
        slide_41_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
