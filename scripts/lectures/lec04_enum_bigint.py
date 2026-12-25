"""生成第 4 讲 PPTX：枚举优化与高精度运算（CinnamoFan 天空浅蓝白主题，20 页）."""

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
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 4 讲"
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


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 04 讲", tone="sky", size=15)

    add_text(
        s, 72, 208, 660, 134,
        "枚举优化与\n高精度运算",
        size=52, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 366, 620, 34,
        "Enumeration & Big Integer Arithmetic",
        size=20, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 64,
        "先学会给暴力枚举“瘦身”降维，再用数组模拟小学竖式，\n突破 `long long` 只能存 18 位整数的上限。",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.55,
    )

    add_chip(s, 72, 536, 152, 38, "枚举降维优化", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "高精加减乘模板", tone="mint", size=15)
    add_chip(s, 408, 536, 158, 38, "高精除以低精度", tone="violet", size=15)

    add_text(
        s, 72, 642, 600, 30,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=15, color=T.TEXT_MUTED,
    )

    # 右侧预览卡：竖式进位 98 + 45 = 143（倒序数组）
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 208, 406, 24, "竖式加法 `98 + 45 = 143`（倒序存进数组）", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 268, ["8", "9", "0"],
        cell_w=64, cell_h=46, gap=14,
        indices=["i=0", "i=1", "i=2"],
        tones=["sky", "sky", "white"], size=20,
        center_in=(742, 470),
    )
    add_array_strip(
        s, 0, 326, ["5", "4", "0"],
        cell_w=64, cell_h=46, gap=14,
        tones=["violet", "violet", "white"], size=20,
        center_in=(742, 470),
    )
    add_line(s, 840, 384, 1114, 384, color=T.PRIMARY, width_px=2.0)
    add_array_strip(
        s, 0, 396, ["3", "4", "1"],
        cell_w=64, cell_h=46, gap=14,
        tones=["mint", "mint", "amber"], size=20,
        center_in=(742, 470),
    )
    add_text(s, 774, 456, 406, 26, "最高位进位 `1` 直接放到末尾 `c[2]`，不用右移！", size=14.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_chip(s, 774, 514, 406, 38, "配套 5 道洛谷经典：P1618 ~ P1480", tone="amber", size=14.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "枚举三要素与降维", "学会把 9 重循环压缩成 1 重循环，\n用等式、范围和桶查重把超时变秒过。", "sky", 64, 158),
        ("02", "整数溢出与倒序存储", "认清 `int` 与 `long long` 的位数极限，\n理解高精度为什么要把个位放在下标 0。", "violet", 656, 158),
        ("03", "高精加 / 减 / 乘模板", "用小学竖式思路写出可复用的三大模板，\n彻底攻克进位、借位与去前导零。", "mint", 64, 348),
        ("04", "高精除低精与实战选型", "分清为何除法要正序遍历，\n知道考场何时写高精、何时改 `ll` 或取模。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(
        s, 64, 550, 1152, 72,
        "核心主线：算清复杂度决定怎么枚举 → 位数超过 18 位就切回小学竖式数组模拟。",
        tone="sky", size=18,
    )
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_enum_basics(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 枚举思维", "枚举不是蛮干：先拆清三要素，再算总次数")

    steps = [
        ("1", "枚举对象", "要试哪些变量？", "比如鸡兔同笼里的鸡和兔；\n三连击里的三组三位数。", "sky", 64),
        ("2", "枚举范围", "上下界在哪里？", "根据题意定死最小和最大，\n绝不白试不可能的候选值。", "mint", 460),
        ("3", "判断条件", "怎样才算合法？", "写清楚等式、不等式或\n查重条件，命中就记录答案。", "violet", 856),
    ]
    for num, title, q, desc, tone, x in steps:
        add_card(s, x, 164, 360, 272, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, 190, 308, num, title, tone=tone, r=18, num_size=16, title_size=22)
        add_rect(s, x + 26, 250, 308, 42, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 36, 250, 288, 42, q, size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, 314, 308, 92, desc, size=17, color=T.TEXT_SUB, line_spacing=1.55)

    add_card(s, 64, 466, 1152, 166, tone="amber", radius=16)
    add_text(s, 96, 488, 1088, 30, "写枚举前必做的 3 秒估算（对照 1 秒 ≈ 10^8 次运算）", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 96, 530, 1088, 80,
        "如果暴力总次数 `≤ 10^7`：直接写最朴素的循环，稳准快、绝不出错！\n"
        "如果暴力总次数 `≥ 10^9`：一定超时，立刻想想能不能用等式减少循环层数。",
        size=18, color=T.TEXT, line_spacing=1.55,
    )
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_enum_opt(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 枚举优化", "给循环瘦身的三大常用策略")

    rows = [
        ["用等式降维", "已知 `x + y + z = n`，\n暴力枚举 3 个数 `O(n^3)`", "只枚举 `x, y`，直接算出\n`z = n - x - y`，降为 `O(n^2)`", "n=1000 快 1000 倍"],
        ["收缩上下界", "百钱百鸡里公鸡最多 100，\n循环从 0 到 100", "公鸡 5 元一只最多 20 只，\n而且 `x ≤ n / 5`", "剪废支、防越界"],
        ["桶数组查重", "每次拿新数和前面所有数\n两两比较判重 `O(k^2)`", "开 `cnt[10]` 桶计数，\n每拆出一位直接 `cnt[d]++`", "查重 O(1) 代码短"],
    ]
    add_table(
        s, 64, 152, 1152, 240,
        headers=["优化策略", "朴素写法（慢）", "优化后写法（快）", "收益"],
        rows=rows,
        col_widths=[190, 340, 412, 210],
        header_size=16.5, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_code_box(
        s, 64, 414, 560,
        [
            "for (int x = 0; x <= n; x++)",
            "    for (int y = 0; y <= n; y++)",
            "        for (int z = 0; z <= n; z++)",
            "            if (x + y + z == n) ans++;",
        ],
        title="slow_O_n3.cpp (枚举 3 个数)", hl_lines=[3],
        size_px=14.4, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_code_box(
        s, 656, 414, 560,
        [
            "for (int x = 0; x <= n; x++)",
            "    for (int y = 0; y <= n - x; y++)",
            "    {",
            "        int z = n - x - y; // 直接算，省一层!",
            "        if (z >= 0) ans++;",
            "    }",
        ],
        title="fast_O_n2.cpp (用等式降维)", hl_lines=[4],
        size_px=14.2, line_h_px=19.0, head_h=28, pad_y=9, show_ln=False,
    )
    add_text(
        s, 64, 588, 1152, 48,
        "口诀：**能算出来的值，绝不再开一层 `for` 循环去猜！** 多一个等式就能少掉一整层循环。",
        size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_p1618_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1（降维枚举）", "洛谷 P1618：三连击（升级版）")

    add_card(s, 64, 154, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 30, "题目描述", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 222, 504, 176, [
        "把 `1 ~ 9` 九个数字分成 3 组，组成三个三位数 `x, y, z`。",
        "每个数字恰好使用一次（不能出现 `0`）。",
        "给定比例 `A : B : C`（`0 ≤ A, B, C ≤ 1000`），要求 `x : y : z = A : B : C`。",
        "按 `x` 升序输出全部解；无解输出 `No!!!`。",
    ], size=17, space_after=10)

    add_card(s, 656, 154, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 30, "怎么从 9^9 降维到 865 次？", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_flow_node(s, 684, 228, 150, 74, "只枚举 x", "123 ~ 987", tone="sky", title_size=18)
    add_arrow(s, 840, 265, 868, 265, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 874, 228, 156, 74, "比例推 y, z", "整除才能要", tone="violet", title_size=17)
    add_arrow(s, 1036, 265, 1064, 265, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 1070, 228, 120, 74, "桶判重", "1~9 各1次", tone="mint", title_size=17)
    add_text(
        s, 684, 326, 504, 72,
        "`y = x * B / A`，`z = x * C / A`（先判 `x * B % A == 0`）\n"
        "循环次数从 `9! = 362880` 暴降到 **865 次**！",
        size=16.5, color=T.TEXT, line_spacing=1.55,
    )

    add_card(s, 64, 444, 1152, 186, tone="pink", radius=16)
    add_text(s, 96, 466, 1088, 30, "样例与必须特判的坑", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 96, 506, 500, 104, "样例输入：`1 2 3`\n样例输出：`192 384 576` / `219 438 657` /\n`273 546 819` / `327 654 981`", size=16.5, color=T.TEXT, line_spacing=1.55)
    add_rect(s, 628, 508, 2, 100, fill=T.TONES["pink"]["border"], border=None)
    add_text(
        s, 660, 506, 524, 104,
        "坑点 1：`A == 0` 时直接除以 `A` 会除零崩溃（RE）！\n"
        "坑点 2：如果 `A, B, C` 不互质（如 `2 4 6`），\n用 `x * B % A == 0` 自动兼容，绝不漏解。",
        size=16.5, color=T.TEXT, line_spacing=1.55,
    )
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_p1618_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "P1618 完整代码：一重循环 + 桶判重")

    # 左右分栏：左 check 函数（24 行），右 main 函数（25 行），留足底部 callout 间距
    add_code_box(
        s, 64, 144, 560, P1618_CODE[:24],
        title="p1618_check.cpp", hl_lines=[5, 7, 18, 21],
        size_px=13.5, line_h_px=17.4, head_h=26, pad_y=8,
    )
    add_code_box(
        s, 648, 144, 568, P1618_CODE[24:],
        title="p1618_main.cpp", hl_lines=[5, 11, 13, 15],
        size_px=13.5, line_h_px=16.8, head_h=26, pad_y=8, start_ln=25,
    )

    add_callout(
        s, 64, 620, 1152, 42,
        "时间复杂度：仅枚举 865 个 `x`，每个数拆 9 位 → 总计算量不到 10000 次，0ms 秒过！",
        tone="mint", size=16,
    )
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_why_bigint(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 高精度引入", "为什么需要高精度？内置类型装不下啦！")

    add_table(
        s, 64, 160, 1152, 232,
        headers=["C++ 类型", "字节数", "最大能存多少", "大概几位数"],
        rows=[
            ["`int`", "4 字节", "`2,147,483,647`（约 `2.1 × 10^9`）", "9 ~ 10 位"],
            ["`unsigned int`", "4 字节", "`4,294,967,295`（约 `4.2 × 10^9`）", "9 ~ 10 位"],
            ["`long long`", "8 字节", "`9,223,372,036,854,775,807`（约 `9.2 × 10^{18}`）", "18 ~ 19 位"],
            ["`unsigned long long`", "8 字节", "约 `1.8 × 10^{19}`", "19 ~ 20 位"],
        ],
        col_widths=[250, 150, 562, 190],
        header_size=17, cell_size=16,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 424, 560, 206, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 448, 504, 30, "一旦题目数字长到这样……", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 492, 504, 118, [
        "高精度 A + B：每个数有 **500 位**。",
        "高精度 A × B：每个数有 **2000 位**。",
        "`long long` 会直接溢出变成负数或乱码！",
    ], size=17.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 424, 560, 206, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 448, 504, 30, "解决方案：回归小学竖式！", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 492, 504, 118, [
        "用 `string s` 读入，`a[Maxn + 5]` 每格存 1 位（0~9）。",
        "模拟小学竖式的进位、借位与错位相乘。",
        "**注意**：题目若要求对 `10^9+7` 取模，别傻写高精！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=8)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_reverse_store(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 存储规则", "高精度加减乘：为什么必须“倒序存储”？")

    add_card(s, 64, 160, 560, 240, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 184, 504, 28, "输入字符串 `s = \"12345\"`（高位在左）", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 250, ["1", "2", "3", "4", "5"],
        cell_w=68, cell_h=54, gap=12,
        indices=["s[0]", "s[1]", "s[2]", "s[3]", "s[4]"],
        tones=["pink", "white", "white", "white", "sky"], size=22,
        center_in=(64, 560),
    )
    add_text(s, 92, 326, 504, 54, "如果直接正序相加，两个数位数不同不好对齐；\n最高位产生进位时，还得把整个数组往右挪 1 格！", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_card(s, 656, 160, 560, 240, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 28, "倒序存入数组 `a[]`（个位永远在下标 0）", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 250, ["5", "4", "3", "2", "1", "进"],
        cell_w=64, cell_h=54, gap=10,
        indices=["a[0]", "a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["sky", "white", "white", "white", "mint", "amber"], size=20,
        center_in=(656, 560),
    )
    add_text(s, 684, 326, 504, 54, "不管数字多长，`a[0]` 永远是个位，`a[i]` 是 10^{i} 位！\n最高位进位直接写进 `a[len++]`，丝滑零搬家。", size=15.5, color=T.TONES["mint"]["text"], align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_code_box(
        s, 64, 434, 620,
        [
            "int la = s1.size();",
            "for (int i = 0; i < la; i++)",
            "    a[i] = s1[la - 1 - i] - '0';   // 字符转数字 0~9",
            "// 输出时记得倒着打印回来：",
            "for (int i = lc - 1; i >= 0; i--)",
            "    cout << c[i];",
        ],
        title="reverse_io.cpp", hl_lines=[3, 5],
        size_px=15.5, line_h_px=24.0, head_h=32, pad_y=12,
    )

    add_card(s, 712, 434, 504, 200, tone="amber", radius=16)
    add_text(s, 742, 460, 444, 28, "零基础最容易忘的两件事", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 742, 500, 444, 114, [
        "一定要 **`- '0'`** 把字符 `'5'` 变成整数 `5`！",
        "输出时一定要从 `lc - 1` **倒着打印到 `0`**。",
    ], size=17, bullet_color=T.TONES["amber"]["strong"], space_after=14)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_add_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 高精加法推演", "手推 `987 + 45`：逐位相加 + 传递进位")

    steps = [
        ("i = 0", "个位", "7 + 5 + 0 = 12", "写 `c[0] = 2`\n`carry = 1`", "sky", 64),
        ("i = 1", "十位", "8 + 4 + 1 = 13", "写 `c[1] = 3`\n`carry = 1`", "violet", 358),
        ("i = 2", "百位", "9 + 0 + 1 = 10", "写 `c[2] = 0`\n`carry = 1`", "amber", 652),
        ("收尾", "最高位", "carry = 1 > 0", "补 `c[3] = 1`\n`lc` 变 4！", "mint", 946),
    ]
    for tag, pos, expr, act, tone, x in steps:
        add_card(s, x, 162, 270, 212, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 22, 184, 96, 30, tag, tone=tone, size=14.5)
        add_text(s, x + 128, 184, 120, 30, pos, size=15.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, x + 20, 232, 230, 44, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 26, 232, 218, 44, expr, size=16.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, x + 22, 294, 226, 60, act, size=16, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_card(s, 64, 404, 1152, 228, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 424, 1088, 28, "最终倒序数组 `c[0..3]` → 倒着打印即为 `1032`", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 492, ["2", "3", "0", "1"],
        cell_w=108, cell_h=56, gap=24,
        indices=["c[0] 个位", "c[1] 十位", "c[2] 百位", "c[3] 千位"],
        tones=["sky", "violet", "amber", "mint"], size=24,
        center_in=(64, 1152),
    )
    add_text(s, 96, 574, 1088, 36, "核对：987 + 45 = **1032** （正确）   |   小细节：`b` 较短时高位未赋值为全局默认 `0`，直接参与相加。", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_add_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 高精加法模板", "洛谷 P1601：A + B Problem（高精）完整代码")

    add_code_box(
        s, 64, 152, 700, BIG_ADD_CODE,
        title="p1601_add.cpp", hl_lines=[14, 17, 18, 19, 21, 22],
        size_px=13.6, line_h_px=17.4, head_h=28, pad_y=8,
    )

    add_card(s, 792, 152, 424, 240, tone="sky", radius=16)
    add_text(s, 822, 178, 364, 28, "逐行抓重点", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 822, 218, 364, 162, [
        "`a, b, c` 开成**全局数组**，默认全为 0。",
        "核心三连：相加 → 取余留位 → 整除进位。",
        "`if (carry > 0)` 别漏，防 `999 + 1` 错。",
    ], size=15.5, space_after=10, line_spacing=1.36)

    add_card(s, 792, 414, 424, 218, tone="mint", radius=16)
    add_text(s, 822, 440, 364, 28, "数据范围与复杂度", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 822, 480, 364, 142, [
        "原题长度 `≤ 500`，`Maxn 505` 留足余量。",
        "时间复杂度：`O(max(la, lb))`。",
        "`0 + 0` 时 `lc = 1`，直接打印 `0`。",
    ], size=15.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.36)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_sub_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 高精减法规则", "高精减法三步走：比大小、借位、去前导零")

    cards = [
        ("1", "先比大小定符号", "sky", "大数减小数才好借位！\n如果 `a < b`：先输出 `'-'`，\n再反过来算 `b - a`。", "如 `5 - 12` → 输出 `-`，算 `12 - 5`"),
        ("2", "不够减就借 1 当 10", "violet", "算 `t = x[i] - y[i] - borrow`。\n若 `t < 0`：`t += 10`，`borrow = 1`；\n否则 `borrow = 0`。", "连续借位如 `1000 - 1` 自动传递"),
        ("3", "必须去除前导零", "amber", "减完高位可能留一堆 `0`：\n`while (lc > 1 && c[lc - 1] == 0)`\n`    lc--;`", "守住 `lc > 1`，保留结果 `0` 本身！"),
    ]
    xs = [64, 460, 856]
    for (num, title, tone, desc, ex), x in zip(cards, xs):
        add_card(s, x, 160, 360, 290, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 184, 312, num, title, tone=tone, r=17, num_size=15, title_size=20)
        add_text(s, x + 26, 240, 308, 126, desc, size=16.5, color=T.TEXT, line_spacing=1.55)
        add_rect(s, x + 20, 382, 320, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 28, 382, 304, 48, ex, size=14.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 478, 1152, 152, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 496, 1088, 28, "示例：`1000 - 999` 借位后的数组变化（去前导零前后对比）", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 548, ["1", "0", "0", "0"],
        cell_w=86, cell_h=48, gap=14,
        indices=["c[0]", "c[1]", "c[2]", "c[3]"],
        tones=["mint", "pink", "pink", "pink"], size=20,
        center_in=(180, 440),
    )
    add_arrow(s, 622, 572, 686, 572, color=T.PRIMARY, width_px=2.6)
    add_text(s, 610, 534, 90, 26, "去零", size=14.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 548, ["1"],
        cell_w=108, cell_h=48, gap=14,
        indices=["c[0]"],
        tones=["mint"], size=22,
        center_in=(720, 220),
    )
    add_text(s, 920, 550, 270, 44, "输出：**`1`**\n而不是 `0001`！", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_sub_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 高精减法模板", "洛谷 P2142：高精度减法完整代码")

    add_code_box(
        s, 64, 144, 564, BIG_SUB_CODE[:27],
        title="p2142_cmp_sub.cpp", hl_lines=[5, 19, 20],
        size_px=13.5, line_h_px=16.6, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 648, 144, 568, BIG_SUB_CODE[27:],
        title="p2142_main.cpp", hl_lines=[2, 3, 18, 20, 21, 22],
        size_px=13.5, line_h_px=16.0, head_h=24, pad_y=6, start_ln=28,
    )

    add_card(s, 648, 608, 568, 52, tone="sky", radius=12)
    add_text(
        s, 672, 612, 520, 44,
        "小妙招：`sub(x, lx, y)` 直接传参切换，无需复制交换大数组！",
        size=15, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_mul_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 高精乘法规律", "核心公式：`a[i] × b[j]` 永远累加到 `c[i + j]`！")

    # 左侧：3x2 乘积落位矩阵表
    add_card(s, 64, 156, 610, 326, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 554, 28, "以 `123 × 45` 为例（倒序：`a=[3,2,1], b=[5,4]`）", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 94, 222, 550, 210,
        headers=["`a[i] × b[j]`", "j=0 (`b[0]=5`)", "j=1 (`b[1]=4`)"],
        rows=[
            ["i=0 (`a[0]=3`)", "3×5=15 → `c[0]`", "3×4=12 → `c[1]`"],
            ["i=1 (`a[1]=2`)", "2×5=10 → `c[1]`", "2×4=8 → `c[2]`"],
            ["i=2 (`a[2]=1`)", "1×5=5 → `c[2]`", "1×4=4 → `c[3]`"],
        ],
        col_widths=[180, 185, 185],
        header_size=15, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    add_text(s, 92, 444, 554, 24, "规律：10^{i} × 10^{j} = 10^{i+j}，下标直接相加！", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 右侧：两步分离法
    add_card(s, 704, 156, 512, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 734, 180, 452, 28, "最稳写法：先累加，再统一进位！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 734, 228, 452, 226, [
        "**第一步（不急着进位）**：\n二重循环把 `a[i] * b[j]` 全部加进 `c[i + j]`。",
        "**第二步（一遍扫完进位）**：\n`c[i + 1] += c[i] / 10; c[i] %= 10;`",
        "**为什么不爆 `int`？**\n每位最大 9×9=81，2000 位最多累加 `81 × 2000 ≈ 1.6 × 10^5`，远远安全！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    # 底部验证条
    add_card(s, 64, 512, 1152, 120, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 526, 300, 92, "累加完 → 统一进位\n`c = [15, 22, 13, 4]`\n结果 **`5535`**", size=16.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)
    add_array_strip(
        s, 0, 552, ["5", "3", "5", "5"],
        cell_w=92, cell_h=48, gap=16,
        indices=["c[0]", "c[1]", "c[2]", "c[3]"],
        tones=["sky", "sky", "sky", "mint"], size=21,
        center_in=(410, 760),
    )
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_mul_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 高精乘法模板", "洛谷 P1303：A × B Problem 完整代码")

    add_code_box(
        s, 64, 148, 700, BIG_MUL_CODE,
        title="p1303_mul.cpp", hl_lines=[15, 16, 17, 21, 22, 24, 25],
        size_px=13.5, line_h_px=16.0, head_h=26, pad_y=6,
    )

    add_card(s, 792, 148, 424, 232, tone="amber", radius=16)
    add_text(s, 822, 174, 364, 28, "数组到底要开多大？", size=20, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 822, 216, 364, 148, [
        "一个 `la` 位数乘一个 `lb` 位数，结果最多 **`la + lb` 位**。",
        "所以 `c[]` 必须开到 **`Maxn × 2 + 5`**！",
        "只开 `Maxn` 会直接数组越界（RE / WA）。",
    ], size=16.0, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 792, 404, 424, 232, tone="pink", radius=16)
    add_text(s, 822, 430, 364, 28, "必考边界：乘数为 0！", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 822, 472, 364, 148, [
        "比如 `12345 × 0`，算完 `c` 里全是 0，但 `lc = 6`。",
        "没有 `while (lc > 1 && c[lc - 1] == 0)` 会输出 `000000`！",
        "保留最后 1 位，正确输出 **`0`**。",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_div_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 高精除低精规则", "只有除法是“正序从高位开始算”！")

    add_callout(
        s, 64, 152, 1152, 58,
        "回忆小学长除法：除数 `b` 是普通整数，我们**从最高位往最低位**一位一位往下拉，边借余数边写商！",
        tone="violet", size=17.5,
    )

    # 手推 1234 ÷ 5 表格
    add_table(
        s, 64, 236, 1152, 260,
        headers=["轮次", "当前位 `a[i]`", "拉下来：`r = r * 10 + a[i]`", "商：`c[i] = r / 5`", "新余数：`r %= 5`"],
        rows=[
            ["i = 0", "1", "0 × 10 + 1 = 1", "0（前导零）", "1"],
            ["i = 1", "2", "1 × 10 + 2 = 12", "2", "2"],
            ["i = 2", "3", "2 × 10 + 3 = 23", "4", "3"],
            ["i = 3", "4", "3 × 10 + 4 = 34", "6", "4（最终余数）"],
        ],
        col_widths=[120, 170, 342, 260, 260],
        header_size=16, cell_size=16,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 526, 1152, 108, tone="mint", radius=16)
    add_text(
        s, 96, 540, 1088, 80,
        "商数组 `c = [0, 2, 4, 6]` → 跳过开头的 `0` → 输出 **`246`**（余数是 `4`，核对：`246 × 5 + 4 = 1234` （正确））\n"
        "关键细节：余数 `r` 必须开 **`long long`**！因为 `r` 接近 `b ≤ 10^9` 时，`r * 10` 高达 `10^{10}` 会爆 `int`！",
        size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.52,
    )
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_div_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 高精除低精模板", "洛谷 P1480：A / B Problem 完整代码")

    add_code_box(
        s, 64, 148, 680, BIG_DIV_CODE,
        title="p1480_div.cpp", hl_lines=[14, 17, 18, 19, 22],
        size_px=13.5, line_h_px=16.6, head_h=26, pad_y=8,
    )

    add_card(s, 772, 152, 444, 240, tone="violet", radius=16)
    add_text(s, 802, 178, 384, 28, "和加减乘最大的 3 个不同", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 802, 220, 384, 154, [
        "存储方向：**正序** `a[i] = s[i] - '0'`。",
        "去前导零：从**左边 `pos = 0`** 往右跳过 0。",
        "输出方向：**正序**从 `pos` 打印到 `la - 1`。",
    ], size=16.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 772, 414, 444, 222, tone="sky", radius=16)
    add_text(s, 802, 440, 384, 28, "顺手能求余数！", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 802, 482, 384, 134, [
        "循环结束后，`r` 就是 `A % b` 的精确结果！",
        "如果题目要求被除数 `< b`，`while (pos < la - 1 ...)` 守住最后一位，输出 **`0`**。",
        "时间复杂度：`O(la)`，5000 位不到 1ms。",
    ], size=16, space_after=10)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_cheatsheet(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 速查对照", "高精度四则运算全景速查表")

    add_table(
        s, 64, 162, 1152, 376,
        headers=["运算", "存储 & 遍历", "结果最大长度", "核心动作", "最易踩坑"],
        rows=[
            ["高精 + (P1601)", "倒序 / 从低到高", "`max(la, lb) + 1`", "`sum = a[i]+b[i]+carry`\n留余进商", "忘了处理最后\n多出的进位"],
            ["高精 - (P2142)", "倒序 / 从低到高", "`max(la, lb)`", "先比大小定负号，\n不够减借 1 加 10", "漏判负数 / 漏去\n前导零"],
            ["高精 × (P1303)", "倒序 / 二重循环", "`la + lb`", "`c[i+j] += a[i]*b[j]`\n最后统一进位", "`c` 数组开小 /\n乘 0 输出一堆 0"],
            ["高精 ÷ 低精 (P1480)", "**正序 / 从高到低**", "`la`", "`r = r*10 + a[i]`\n`c[i] = r/b, r %= b`", "中间余数 `r` 没开\n`long long` 溢出"],
        ],
        col_widths=[210, 195, 185, 305, 257],
        header_size=16.5, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(
        s, 64, 566, 1152, 68,
        "记忆口诀：**加减乘全倒序，唯有除低精正序**；凡是可能出现多余 `0` 的（减/乘/除），统一去前导零保 1 位！",
        tone="sky", size=17.5,
    )
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_decision(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 考场判断", "审题时，什么时候该上高精度？")

    add_flow_node(s, 456, 166, 368, 72, "看题目答案最大可能是多少", "估算上限位数或指数", tone="sky", title_size=19)
    add_arrow(s, 540, 238, 250, 306, color=T.TONES["mint"]["strong"])
    add_arrow(s, 640, 238, 640, 306, color=T.TONES["amber"]["strong"])
    add_arrow(s, 740, 238, 1030, 306, color=T.TONES["pink"]["strong"])

    branches = [
        ("≤ 9 位", "直接用 `int`", "最省心、速度最快，\n注意乘积是否临时爆 `int`。", "mint", 64),
        ("10 ~ 18 位", "用 `long long`", "别忘了输出格式或\n字面量写 `1LL * a * b`。", "amber", 460),
        ("> 18 位", "先看要不要取模！", "有 `mod 10^9+7` 就取模；\n没有取模才写高精度。", "pink", 856),
    ]
    for cond, ans, note, tone, x in branches:
        add_card(s, x, 314, 360, 212, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 100, 338, 160, 34, cond, tone=tone, size=15.5)
        add_text(s, x + 24, 388, 312, 34, ans, size=21, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, 434, 308, 72, note, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_callout(
        s, 64, 558, 1152, 74,
        "竞赛小秘密：真正要求写高精度的题大多会给到几百~几千位；\n如果题目说了“答案对 `998244353` 取模”，**千万别傻写高精度**！",
        tone="violet", size=17,
    )
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "这 6 个低级 Bug，90% 的初学者都踩过")

    pitfalls = [
        ("1", "去前导零把 `0` 删空", "写成 `while (c[lc - 1] == 0) lc--;`，答案是 `0` 时什么都不输出！必须加上 **`lc > 1`**。", "pink"),
        ("2", "字符数字忘减 `'0'`", "`a[i] = s[la - 1 - i]` 存进的是 ASCII 码 `48~57`，算出来的结果直接爆炸。", "amber"),
        ("3", "高精减法漏判负号", "`5 - 12` 直接减会借位到负数死循环，必须先 `cmp` 比大小，小减大时先输出 `'-'`。", "pink"),
        ("4", "高精除低精 `r` 爆 `int`", "`r = r * 10 + a[i]` 在 `b = 10^9` 时会飙到 `10^{10}`，务必把 `r` 和 `b` 都开成 `ll`。", "amber"),
        ("5", "乘法 `c[]` 空间只开一半", "`la` 位 × `lb` 位最长 `la + lb` 位，`c[]` 至少开 `Maxn×2+5`。", "violet"),
        ("6", "枚举比例题未判 `A == 0`", "像 P1618 数据范围包含 `0`，直接 `% A` 或 `/ A` 会立刻触发浮点异常 RE。", "sky"),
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
    add_header(s, "10 · 总结与练习", "一页回顾第 4 讲 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲核心笔记", size=21, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**枚举优化**：算清总次数再写代码，用等式把循环维度压下去（能算的不枚举）。",
        "**倒序存储**：高精加/减/乘统一把个位放下标 `0`，进位自然追加在尾部。",
        "**高精减法**：先 `cmp` 比大小定符号，借位后记得 `lc > 1` 去前导零。",
        "**高精乘法**：`c[i + j] += a[i] * b[j]`，最后统一进位，`c[]` 开两倍长。",
        "**高精除低精**：正序从高位算起，`ll r = r * 10 + a[i]`。",
    ], size=17, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "洛谷课后必刷题单", size=21, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1618", "三连击（升级版）", "降维枚举 + 桶判重"],
            ["P1601", "A+B Problem（高精）", "倒序加法模板"],
            ["P2142", "高精度减法", "比大小 + 借位 + 负号"],
            ["P1303", "A*B Problem", "错位累加 + 乘 0 边界"],
            ["P1480", "A/B Problem", "正序长除 + `ll` 余数"],
        ],
        col_widths=[100, 214, 190],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 5 讲）：**排序算法、自定义规则与离散化**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "建议练习法：合上 PPT，自己把加、减、乘、除四个模板各默写一遍并交洛谷 AC！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_enum_basics,
        slide_04_enum_opt,
        slide_05_p1618_intro,
        slide_06_p1618_code,
        slide_07_why_bigint,
        slide_08_reverse_store,
        slide_09_add_trace,
        slide_10_add_code,
        slide_11_sub_trace,
        slide_12_sub_code,
        slide_13_mul_trace,
        slide_14_mul_code,
        slide_15_div_trace,
        slide_16_div_code,
        slide_17_cheatsheet,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
