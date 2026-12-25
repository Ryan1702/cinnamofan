"""生成第 2 讲 PPTX：字符串处理与进制转换（CinnamoFan 天空浅蓝白主题，20 页）."""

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
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 20
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 2 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "02-字符串处理与进制转换.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
CAESAR_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int k;",
    "    string s;",
    "    cin >> k >> s;",
    "    int len = s.size();",
    "    for (int i = 0; i < len; i++)",
    "    {",
    "        int x = s[i] - 'a';",
    "        s[i] = char((x + k % 26 + 26) % 26 + 'a');",
    "    }",
    "    cout << s << '\\n';",
    "    return 0;",
    "}",
]

P1308_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "string toLower(string s)",
    "{",
    "    int len = s.size();",
    "    for (int i = 0; i < len; i++)",
    "        if (s[i] >= 'A' && s[i] <= 'Z')",
    "            s[i] = s[i] - 'A' + 'a';",
    "    return s;",
    "}",
    "int main()",
    "{",
    "    string w, s;",
    "    getline(cin, w);",
    "    getline(cin, s);",
    "    w = \" \" + toLower(w) + \" \";",
    "    s = \" \" + toLower(s) + \" \";",
    "    int cnt = 0, firstPos = -1;",
    "    size_t pos = s.find(w, 0);",
    "    while (pos != string::npos)",
    "    {",
    "        if (cnt == 0)",
    "            firstPos = pos;",
    "        cnt++;",
    "        pos = s.find(w, pos + 1);",
    "    }",
    "    if (cnt == 0)",
    "        cout << -1 << '\\n';",
    "    else",
    "        cout << cnt << ' ' << firstPos << '\\n';",
    "    return 0;",
    "}",
]

P1143_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int toVal(char c)",
    "{",
    "    if (c >= '0' && c <= '9')",
    "        return c - '0';",
    "    return c - 'A' + 10;",
    "}",
    "char toChar(int v)",
    "{",
    "    if (v < 10)",
    "        return char('0' + v);",
    "    return char('A' + v - 10);",
    "}",
    "int main()",
    "{",
    "    int a, b;",
    "    string s;",
    "    cin >> a >> s >> b;",
    "    ll x = 0;",
    "    int len = s.size();",
    "    for (int i = 0; i < len; i++)",
    "        x = x * a + toVal(s[i]);",
    "    if (x == 0)",
    "    {",
    "        cout << 0 << '\\n';",
    "        return 0;",
    "    }",
    "    string ans = \"\";",
    "    while (x > 0)",
    "    {",
    "        ans += toChar(x % b);",
    "        x /= b;",
    "    }",
    "    reverse(ans.begin(), ans.end());",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 02 讲", tone="sky", size=15)

    add_text(
        s, 72, 208, 660, 134,
        "字符串处理与\n进制转换",
        size=52, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 366, 620, 34,
        "Strings & Number Base Conversion",
        size=20, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 64,
        "吃透字符的本质（ASCII 编码），熟练驾驭 `string` 常用操作，\n用一套通用模板打通任意进制互转。",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.55,
    )

    add_chip(s, 72, 536, 146, 38, "ASCII 编码", tone="sky", size=15)
    add_chip(s, 232, 536, 152, 38, "string 操作", tone="mint", size=15)
    add_chip(s, 398, 536, 168, 38, "任意进制互转", tone="violet", size=15)

    add_text(
        s, 72, 642, 600, 30,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=15, color=T.TEXT_MUTED,
    )

    # 右侧预览卡
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 774, 210, 406, 24, "字符在计算机里就是整数（ASCII）", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 266, ["'0'→48", "'A'→65", "'a'→97"],
        cell_w=122, cell_h=54, gap=14,
        indices=["数字字符", "大写字母", "小写字母"],
        tones=["mint", "sky", "violet"], size=16.5,
        center_in=(742, 470),
    )

    add_text(s, 774, 356, 406, 24, "十进制做桥梁：任意 A 进制 → B 进制", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_flow_node(s, 776, 396, 114, 66, "2F", "16 进制", tone="pink", title_size=22, sub_size=13.5)
    add_arrow(s, 894, 429, 916, 429, T.PRIMARY, 2.2)
    add_flow_node(s, 920, 396, 114, 66, "47", "十进制", tone="sky", title_size=22, sub_size=13.5)
    add_arrow(s, 1038, 429, 1060, 429, T.PRIMARY, 2.2)
    add_flow_node(s, 1064, 396, 114, 66, "101111", "2 进制", tone="mint", title_size=18, sub_size=13.5)

    add_chip(s, 804, 514, 346, 38, "配套两道洛谷经典：P1308 & P1143", tone="amber", size=14.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "ASCII 与字符运算", "记住 `'0' / 'A' / 'a'` 三个基准值，\n轻松完成大小写转换与凯撒移位。", "sky", 64, 158),
        ("02", "字符桶计数 `cnt[26]`", "用下标映射字母，在 `O(n)` 时间内\n统计频率、查重与判断异位词。", "violet", 656, 158),
        ("03", "`string` 读入与常用操作", "分清 `cin` 与 `getline` 的换行坑，\n掌握 `find`、`substr` 与双端比对。", "mint", 64, 348),
        ("04", "任意进制互转模板", "吃透「乘基加位」与「除基取余」，\n以十进制为桥梁打通 2~36 进制。", "amber", 656, 348),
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
        "两道配套实战例题：洛谷 P1308《统计单词数》（整词匹配）  +  洛谷 P1143《进制转换》（任意 A → B 进制）\n"
        "目标：告别字符与读入玄学 Bug，写出干净、可直接 AC 的字符串与进制代码。",
        tone="sky", size=17.5,
    )
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_ascii(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 字符编码", "ASCII 的核心直觉：每个字符背后都是整数")

    add_table(
        s, 64, 154, T.CONTENT_W, 232,
        ["字符类别", "字符范围", "对应 ASCII 码", "排布规律与记忆要点"],
        [
            ["数字字符", "'0' ~ '9'", "48 ~ 57", "连续排列，'0' 是 48，'9' = '0' + 9"],
            ["大写字母", "'A' ~ 'Z'", "65 ~ 90", "连续 26 个，'A' = 65"],
            ["小写字母", "'a' ~ 'z'", "97 ~ 122", "连续 26 个，比对应大写字母正好大 32"],
            ["空格 / 换行", "' ' / '\\n'", "32 / 10", "不可见字符；`cin >>` 会跳过它们"],
        ],
        col_widths=[180, 180, 220, 572],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "sky", "violet", "slate"],
        col_code=[False, True, True, False],
        cell_size=16.5,
    )

    add_text(s, 64, 412, 600, 28, "不必死背数字！记住这 3 个黄金转换式就够了", size=18.5, color=T.TEXT, bold=True)

    formulas = [
        ("数字字符 → 数值", "int d = c - '0';", "例：`'7' - '0' = 55 - 48 = 7`\n反向：数字转字符 `char('0' + d)`", "mint"),
        ("字母 → 序号 0..25", "int id = c - 'a';", "例：`'c' - 'a' = 2`（小写）\n大写字母用 `c - 'A'`", "sky"),
        ("大写 → 小写", "c = c - 'A' + 'a';", "例：`'B' - 'A' + 'a' = 'b'`\n不用背 `32`，写 `'a' - 'A'` 更直观", "violet"),
    ]
    for i, (tit, code, desc, tone) in enumerate(formulas):
        x = 64 + i * 394
        add_card(s, x, 452, 364, 186, title=tit, tone="white", radius=14, accent_top=T.TONES[tone]["strong"], title_size=18)
        add_rect(s, x + 20, 502, 324, 46, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.2, radius=10)
        add_text(s, x + 26, 502, 312, 46, f"`{code}`", size=16.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES[tone]["text"])
        add_text(s, x + 22, 560, 320, 64, desc, size=15.0, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.45)

    add_footer(s, 3, TOTAL, LABEL)


def slide_04_caesar(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 字符运算热身", "凯撒密码：把字母表当成 26 格圆环")

    # 左栏：绕圈示意
    add_card(s, 64, 152, 520, 484, title="例子：向后移动 `k = 3` 位", tone="white", accent_top=T.PRIMARY)
    add_text(s, 90, 206, 468, 28, "普通字母直接加 3，但 `'x' 'y' 'z'` 会超出 `'z'`：", size=16, color=T.TEXT_SUB)
    add_array_strip(
        s, 114, 274, ["x", "y", "z", "a", "b"],
        cell_w=72, cell_h=54, gap=14,
        indices=["23", "24", "25", "0", "1"],
        tones=["sky", "sky", "pink", "mint", "mint"], size=22,
    )
    add_arrow(s, 150, 344, 408, 344, T.PRIMARY, 2.5)
    add_text(s, 90, 356, 468, 28, "`'x'`(23) 向后走 3 步 → `(23 + 3) % 26 = 0` → `'a'`", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 90, 412, 468, 198, title="三步安全绕圈公式（衔接第 1 讲取模）", tone="sky", radius=14, title_size=17.5)
    add_bullets(
        s, 112, 460, 424, 138,
        [
            "先减 `'a'`：把 `'a'..'z'` 映射到 `0..25`",
            "安全取模：`(x + k % 26 + 26) % 26`",
            "再加 `'a'`：变回小写字母（强转 `char`）",
        ],
        size=16, space_after=12, line_spacing=1.38,
    )

    # 右栏：代码框
    add_card(s, 616, 152, 600, 484, title="完整可提交代码（洛谷 P1914 风格）", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_code_box(
        s, 636, 204, 560, CAESAR_CODE,
        title="caesar.cpp", hl_lines=[11, 12], size_px=15.0, line_h_px=22.5, head_h=30, pad_y=12, h=412,
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_bucket(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 字符桶计数", "开一个 `cnt[26]`，一遍扫描统计所有字母")

    add_text(s, 64, 146, 700, 28, "例子：统计字符串 `\"banana\"` 里每个小写字母出现了几次", size=18, color=T.TEXT, bold=True)

    # 字符串数组条
    add_array_strip(
        s, 64, 214, list("banana"),
        cell_w=64, cell_h=52, gap=10,
        indices=["0", "1", "2", "3", "4", "5"],
        tones=["sky", "pink", "violet", "pink", "violet", "pink"], size=22,
    )
    add_text(s, 520, 224, 200, 32, "→ 遇到 `s[i]` 就执行", size=16.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 720, 218, 220, 42, "`cnt[s[i] - 'a']++`", tone="mint", size=16.5)

    # 桶数组条（前 5 个关键字母 + ... + n）
    add_text(s, 64, 304, 460, 26, "统计完成后，桶 `cnt[]` 里的内容：", size=16.5, color=T.TEXT, bold=True)
    add_array_strip(
        s, 64, 366, ["3", "1", "0", "0", "...", "2", "0"],
        cell_w=72, cell_h=54, gap=12,
        indices=["'a'(0)", "'b'(1)", "'c'(2)", "'d'(3)", "...", "'n'(13)", "'z'(25)"],
        tones=["pink", "sky", "white", "white", "slate", "violet", "white"], size=21,
    )

    # 左下代码框 + 右下应用场景
    add_code_box(
        s, 64, 456, 620,
        [
            "int cnt[26] = {0};",
            "int len = s.size();",
            "for (int i = 0; i < len; i++)",
            "    cnt[s[i] - 'a']++;",
            "// 之后想查字母 'a' 出现几次，直接读 cnt[0]！",
        ],
        title="bucket.cpp", hl_lines=[4], size_px=15.5, line_h_px=24, head_h=30, pad_y=12, h=182,
    )
    add_card(s, 712, 456, 504, 182, title="为什么不用二重循环？", tone="sky", radius=14, accent_left=T.PRIMARY)
    add_bullets(
        s, 736, 506, 458, 120,
        [
            "二重循环查每个字母次数：`O(n^2)`",
            "桶计数只需扫一遍：**时间 `O(n)`，空间 `O(1)`**",
            "常用于：找只出现 1 次的字符、判断两串字母组成相同",
        ],
        size=15.5, space_after=9, line_spacing=1.35,
    )
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_string_ops(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · string 常用操作", "零基础必会的 7 个 `string` 朴素操作")

    add_table(
        s, 64, 150, T.CONTENT_W, 424,
        ["写法 / 函数", "作用说明", "小例子", "返回值 / 注意点"],
        [
            ["s.size()", "获取字符串长度", "`string s=\"abc\"; s.size()`", "返回无符号整数 `3`"],
            ["s[i]", "读写第 i 个字符（从 0 起）", "`s[0] = 'x';`", "越界会 RE，确保 `0 ≤ i < len`"],
            ["s + t / s += c", "拼接字符串或末尾加字符", "`\"hi\" + \"!\"`", "得到 `\"hi!\"`"],
            ["== / < / >", "按字典序比较两个字符串", "`\"apple\" < \"banana\"`", "比较 ASCII 大小，返回 `true`"],
            ["s.substr(p, k)", "从下标 p 截取长度为 k 的子串", "`\"abcdef\".substr(2, 3)`", "返回 `\"cde\"`（不是终点！）"],
            ["s.find(t, p)", "从 p 开始找子串 t 首次位置", "`\"ababa\".find(\"ba\", 2)`", "找不到返回 `string::npos`"],
            ["reverse(...)", "原地反转字符串", "`reverse(s.begin(), s.end())`", "进制转换、判回文超好用"],
        ],
        col_widths=[196, 300, 324, 332],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False, False],
        header_size=16.5,
        cell_size=15.5,
    )

    add_callout(
        s, 64, 594, T.CONTENT_W, 60,
        "高频大坑：`s.size()` 是**无符号整数**！空串时 `s.size() - 1` 会变成极大正数！\n"
        "好习惯：循环前先写 `int len = s.size();`，后面统一用 `int` 参与减法和比较。",
        tone="pink", size=15.5,
    )
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_cin_getline(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 读入大坑", "`cin >>` 还是 `getline`？读整行千万小心残留回车")

    # 上方双卡对照
    add_card(s, 64, 150, 560, 198, title="`cin >> s;`（读一个「单词」）", tone="white", accent_left=T.PRIMARY)
    add_bullets(
        s, 88, 202, 512, 132,
        [
            "自动跳过开头的**空格、Tab 和换行**",
            "遇到下一个空格或换行立刻停止",
            "输入 `\"Hello World\"` → 只读到 **`\"Hello\"`**",
        ],
        size=16.5, space_after=11, line_spacing=1.38,
    )

    add_card(s, 656, 150, 560, 198, title="`getline(cin, s);`（读一整行）", tone="white", accent_left=T.TONES["mint"]["strong"])
    add_bullets(
        s, 680, 202, 512, 132,
        [
            "**会保留中间的空格**，直到遇见 `'\\n'`",
            "会把行末的 `'\\n'` 从输入流里读走并丢弃",
            "输入 `\"Hello World\"` → 完整读到 **`\"Hello World\"`**",
        ],
        size=16.5, space_after=11, line_spacing=1.38,
    )

    # 下方缓冲区图解 + 修复代码
    add_card(s, 64, 372, 1152, 266, title="最容易翻车的混用场景：`cin >> n;` 紧接着 `getline(cin, s);`", tone="pink", radius=14, title_size=18.5)
    add_text(s, 88, 424, 520, 26, "输入缓冲区的真实内容（你敲了 `3` 然后按回车）：", size=15.5, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 88, 480, ["'3'", "'\\n'", "'H'", "'i'", "' '", "'A'"],
        cell_w=66, cell_h=50, gap=10,
        indices=["被cin读", "残留!", "正文", "正文", "正文", "正文"],
        tones=["slate", "pink", "mint", "mint", "mint", "mint"], size=17.5,
    )
    add_text(s, 88, 548, 520, 70, "如果直接 `getline(cin, s);`，它会立刻撞上残留的 `'\\n'`，\n结果 `s` 读成一个**空字符串**，后面全部错位！", size=15.5, color=T.TEXT, line_spacing=1.45)

    add_code_box(
        s, 628, 426, 562,
        [
            "int n;",
            "string s;",
            "cin >> n;",
            "cin.ignore();       // 吃掉数字后面的 '\\n'",
            "getline(cin, s);    // 现在才能读到 \"Hi A\"",
        ],
        title="fix_getline.cpp", hl_lines=[4], size_px=15.0, line_h_px=24, head_h=30, pad_y=12, h=184,
    )
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_lower_pal(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 基础操作演练", "两个超高频小函数：统一小写 & 双端判回文")

    # 左：转小写
    add_card(s, 64, 152, 560, 484, title="小函数 1：整串转小写 `toLower`", tone="white", accent_top=T.PRIMARY)
    add_code_box(
        s, 84, 206, 520,
        [
            "string toLower(string s)",
            "{",
            "    int len = s.size();",
            "    for (int i = 0; i < len; i++)",
            "        if (s[i] >= 'A' && s[i] <= 'Z')",
            "            s[i] = s[i] - 'A' + 'a';",
            "    return s;",
            "}",
        ],
        title="tolower.cpp", hl_lines=[5, 6], size_px=15.2, line_h_px=24.5, head_h=30, pad_y=12, h=250,
    )
    add_callout(
        s, 84, 484, 520, 118,
        "为什么先 `if (s[i] >= 'A' && s[i] <= 'Z')`？\n"
        "因为字符串里可能混有**小写字母、空格或标点**，\n不加判断直接加 `'a' - 'A'` 会把空格变成别的字符！",
        tone="sky", size=15.5, align=PP_ALIGN.LEFT,
    )

    # 右：判回文
    add_card(s, 656, 152, 560, 484, title="小函数 2：双端比对判回文（正读=反读）", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_array_strip(
        s, 756, 232, list("level"),
        cell_w=64, cell_h=50, gap=10,
        indices=["0", "1", "2", "3", "4"],
        tones=["mint", "sky", "slate", "sky", "mint"], size=21,
    )
    add_text(s, 680, 292, 512, 24, "比对 `(0, 4)` → `(1, 3)`，只需遍历到 `len / 2`", size=15, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    add_code_box(
        s, 676, 330, 520,
        [
            "bool isPal(string s)",
            "{",
            "    int len = s.size();",
            "    for (int i = 0; i < len / 2; i++)",
            "        if (s[i] != s[len - 1 - i])",
            "            return false;",
            "    return true;",
            "}",
        ],
        title="palindrome.cpp", hl_lines=[5], size_px=15.2, line_h_px=24.5, head_h=30, pad_y=12, h=250,
    )
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_p1308_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题一 · 题面", "洛谷 P1308 · 统计单词数（先读题思考）")

    # 左：题目描述
    add_card(s, 64, 152, 620, 484, title="题目描述", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 206, 572, 254,
        [
            "第 1 行是目标单词 `W`，第 2 行是**空格分隔单词**的文章 `S`。",
            "匹配规则：**不区分大小写**，但必须是**完全匹配的独立单词**（不能是另一个单词的一部分）。",
            "找到则输出**次数与首次下标**（从 `0` 起）；否则输出 **`-1`**。",
        ],
        size=17.0, space_after=15, line_spacing=1.48,
    )
    add_callout(
        s, 88, 466, 572, 58,
        "数据范围：`1 ≤ |W| ≤ 10`，`1 ≤ |S| ≤ 10^6`",
        tone="amber", size=16.5,
    )
    add_text(
        s, 88, 548, 572, 64,
        "思考 1 分钟：\n为什么不能直接用 `s.find(\"to\")` 去文章里搜？",
        size=17.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.45,
    )

    # 右：两组样例
    add_card(s, 714, 152, 502, 228, title="样例 1（能找到）", tone="mint", radius=14)
    add_text(s, 738, 202, 454, 108, "单词：`To`\n文章：`to be or not to be is a question`", size=16, color=T.TEXT, line_spacing=1.55)
    add_chip(s, 738, 318, 260, 38, "输出：`2 0`（出现 2 次，始于 0）", tone="white", size=15)

    add_card(s, 714, 408, 502, 228, title="样例 2（经典陷阱！）", tone="pink", radius=14)
    add_text(s, 738, 458, 454, 108, "单词：`to`\n文章：`Did the Ottoman Empire lose its power`", size=16, color=T.TEXT, line_spacing=1.55)
    add_chip(s, 738, 574, 340, 38, "输出：`-1`（Ottoman 里的 to 不算！）", tone="white", size=15)

    add_footer(s, 9, TOTAL, LABEL)


def slide_10_p1308_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题一 · 思路转化", "神来之笔：给单词和文章「前后各补一个空格」")

    # 上：错误做法
    add_card(s, 64, 152, 1152, 168, title="直接搜 `\"to\"` 会误伤子串！", tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_array_strip(
        s, 92, 214, list("Ottoman"),
        cell_w=54, cell_h=46, gap=6,
        tones=["white", "pink", "pink", "white", "white", "white", "white"], size=20,
    )
    add_text(
        s, 550, 214, 636, 80,
        "直接 `s.find(\"to\")` 会错误命中 `O`**`tt`**`o` 里的 `\"to\"`！\n更麻烦的是：目标词在**开头或结尾**时一侧没空格，特判很容易出错。",
        size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5,
    )

    # 中：补空格技巧
    add_card(s, 64, 346, 1152, 198, title="转化：统一小写 + 前后各补一个 `' '`", tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 396, 290, 24, "目标词 `w = \" \" + w + \" \"`：", size=15.0, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 92, 434, ["␣", "t", "o", "␣"],
        cell_w=54, cell_h=46, gap=6,
        tones=["mint", "sky", "sky", "mint"], size=20,
    )

    add_text(s, 392, 396, 780, 24, "文章 `s = \" \" + toLower(s) + \" \"`（补空格后，`␣to␣` 的下标居然刚好等于原下标！）：", size=15.5, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 392, 456, ["␣", "t", "o", "␣", "b", "e", "␣", "o", "r", "..."],
        cell_w=52, cell_h=46, gap=6,
        indices=["0", "1", "2", "3", "4", "5", "6", "7", "8", "..."],
        tones=["mint", "sky", "sky", "mint", "white", "white", "white", "white", "white", "slate"], size=18,
    )

    # 下：结论
    add_callout(
        s, 64, 568, T.CONTENT_W, 76,
        "为什么下标**不用减 1**？因为 `w` 的开头也多了一个空格 `' '`！\n"
        "命中 `\" to \"` 时，它的起点正好是 `t` 前面那 1 个补出来的空格 → 下标 `pos` 与原串中 `\"to\"` 的 0-based 起点完全相等！",
        tone="sky", size=16.0,
    )
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p1308_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题一 · 完整代码", "P1308 统计单词数：简洁可靠的 C++17 代码")

    left_lines = P1308_CODE[:15]
    right_lines = P1308_CODE[15:]

    add_text(s, 64, 140, 560, 24, "前半段：转小写函数与 `getline` 读入", size=15.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 64, 168, 562, left_lines,
        title="P1308.cpp  (1/2)", hl_lines=[7, 8, 14, 15],
        size_px=14.6, line_h_px=21.2, head_h=28, pad_y=10, start_ln=1, h=384,
    )

    add_text(s, 656, 140, 560, 24, "后半段：补空格 + 循环 `find` 计数", size=15.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 656, 168, 560, right_lines,
        title="P1308.cpp  (2/2)", hl_lines=[1, 2, 4, 10],
        size_px=14.5, line_h_px=19.8, head_h=28, pad_y=8, start_ln=16, h=384,
    )

    add_callout(
        s, 64, 570, 562, 82,
        "复杂度：时间 `O(|S|)`，空间 `O(|S|)`\n`pos = s.find(w, pos + 1)` 保证每次向后推进、绝不死循环",
        tone="mint", size=15.5,
    )
    add_callout(
        s, 656, 570, 560, 82,
        "注意：`s.find` 找不到时返回 `string::npos`（用 `size_t` 接收）；\n在 Windows 换行测试文件里若行末带 `'\\r'`，记得提前弹出。",
        tone="amber", size=15.0,
    )
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_base_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 进制的本质", "所有进制都在做同一件事：按「位权」展开求和")

    add_table(
        s, 64, 150, T.CONTENT_W, 250,
        ["进制", "可用数字字符", "例子", "按位权展开公式（结果全为十进制）"],
        [
            ["十进制 (B=10)", "0 ~ 9", "2026", "2×10^3 + 0×10^2 + 2×10^1 + 6×10^0 = 2026"],
            ["二进制 (B=2)", "0, 1", "1011 (2 进制)", "1×2^3 + 0×2^2 + 1×2^1 + 1×2^0 = 11"],
            ["八进制 (B=8)", "0 ~ 7", "57 (8 进制)", "5×8^1 + 7×8^0 = 47"],
            ["十六进制 (B=16)", "0 ~ 9, A ~ F", "2F (16 进制)", "2×16^1 + 15×16^0 = 47"],
        ],
        col_widths=[196, 178, 178, 600],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "amber", "violet"],
        col_code=[False, True, True, False],
        cell_size=16,
    )

    add_card(s, 64, 428, 1152, 206, title="超过 9 怎么办？—— 用大写字母 `A ~ F` 接着数！（十六进制对照）", tone="white", accent_top=T.PRIMARY)
    add_array_strip(
        s, 0, 514, ["10", "11", "12", "13", "14", "15"],
        cell_w=120, cell_h=56, gap=18,
        indices=["'A'", "'B'", "'C'", "'D'", "'E'", "'F'"],
        tones=["sky", "sky", "violet", "violet", "mint", "mint"], size=22,
        center_in=(64, 1152),
    )
    add_text(
        s, 88, 586, 1104, 30,
        "规则推广到 36 进制也一样：`'0'..'9'` 表示 `0..9`，`'A'..'Z'` 表示 `10..35`（`c - 'A' + 10`）。",
        size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER,
    )
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_to_dec(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 进制转换（一）", "任意 B 进制 → 十进制：从左往右「乘基加位」")

    # 左：手推表
    add_card(s, 64, 152, 578, 484, title="手推例子：把 16 进制 `2F` 转成十进制", tone="white", accent_top=T.PRIMARY)
    add_text(s, 88, 204, 530, 26, "初始 `x = 0`，每读一位就做 `x = x * b + val`：", size=16, color=T.TEXT_SUB)
    add_table(
        s, 88, 242, 530, 174,
        ["步骤", "读入字符", "数值 val", "计算 `x = x * 16 + val`"],
        [
            ["初始", "—", "—", "x = 0"],
            ["第 1 位", "'2'", "2", "0 × 16 + 2 = 2"],
            ["第 2 位", "'F'", "15", "2 × 16 + 15 = 47"],
        ],
        col_widths=[100, 100, 100, 230],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", "sky", "mint"],
        col_code=[False, True, True, True],
        cell_size=15.5,
    )
    add_text(s, 88, 438, 530, 26, "再验算一个二进制：`1011`", size=16, color=T.TEXT, bold=True)
    add_table(
        s, 88, 472, 530, 140,
        ["位", "1", "0", "1", "1"],
        [
            ["x 变化", "0→1", "1→2", "2→5", "5→11"],
        ],
        col_widths=[110, 105, 105, 105, 105],
        aligns=[PP_ALIGN.CENTER] * 5,
        col_code=[False, True, True, True, True],
        cell_size=16,
    )

    # 右：代码 + 提示
    add_card(s, 672, 152, 544, 484, title="通用模板（霍纳法则，无需调用 `pow`！）", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_code_box(
        s, 694, 206, 500,
        [
            "long long x = 0;",
            "int len = s.size();",
            "for (int i = 0; i < len; i++)",
            "{",
            "    int val = toVal(s[i]);",
            "    x = x * a + val;",
            "}",
        ],
        title="base_to_dec.cpp", hl_lines=[6], size_px=15.5, line_h_px=25.5, head_h=30, pad_y=12, h=234,
    )
    add_callout(
        s, 694, 464, 500, 74,
        "为什么不用 `pow(b, k)`？\n`pow` 返回浮点数 `double`，大数时会有**精度误差**！",
        tone="pink", size=15.5,
    )
    add_callout(
        s, 694, 554, 500, 62,
        "防爆 `int`：中间变量 `x` 统一用 `long long`！",
        tone="amber", size=15.5,
    )
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_from_dec(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 进制转换（二）", "十进制 → 任意 B 进制：除基取余，倒序输出")

    # 左：短除法手推 47 -> 2F 和 47 -> 101111
    add_card(s, 64, 152, 578, 484, title="手推：把十进制 `47` 转成 16 进制与 2 进制", tone="white", accent_top=T.PRIMARY)
    add_text(s, 88, 204, 530, 26, "转 16 进制（不断除以 16 取余）：", size=16, color=T.TEXT, bold=True)
    add_table(
        s, 88, 236, 530, 126,
        ["被除数 x", "商 x / 16", "余数 x % 16", "对应字符"],
        [
            ["47", "2", "15", "'F'（最低位）"],
            ["2", "0", "2", "'2'（最高位）"],
        ],
        col_widths=[120, 120, 130, 160],
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["sky", "mint"],
        col_code=[True, True, True, False],
        cell_size=15.5,
    )
    add_text(s, 88, 376, 530, 26, "从下往上倒着读余数：`\"F2\"` 反转 → **`\"2F\"`**！", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 88, 424, 530, 26, "转 2 进制（余数序列倒序读）：", size=16, color=T.TEXT, bold=True)
    add_array_strip(
        s, 0, 480, ["1", "1", "1", "1", "0", "1"],
        cell_w=64, cell_h=46, gap=10,
        indices=["÷2余", "÷2余", "÷2余", "÷2余", "÷2余", "最后"],
        tones=["sky", "sky", "sky", "sky", "violet", "mint"], size=19,
        center_in=(64, 578),
    )
    add_text(s, 88, 542, 530, 62, "从右往左倒着拼起来得到：`101111`！\n验算：`32 + 8 + 4 + 2 + 1 = 47`（正确）", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.45)

    # 右：代码 + 0 特判
    add_card(s, 672, 152, 544, 484, title="通用模板（记得特判 `x == 0`！）", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_code_box(
        s, 694, 206, 500,
        [
            "if (x == 0)",
            "    return \"0\";",
            "string ans = \"\";",
            "while (x > 0)",
            "{",
            "    ans += toChar(x % b);",
            "    x /= b;",
            "}",
            "reverse(ans.begin(), ans.end());",
        ],
        title="dec_to_base.cpp", hl_lines=[1, 2, 6, 9], size_px=15.0, line_h_px=24.5, head_h=30, pad_y=12, h=276,
    )
    add_callout(
        s, 694, 508, 500, 102,
        "必考大坑：如果输入就是 `0`，\n`while (x > 0)` 一次都不执行，会输出**空串**！\n所以一定要单独写 `if (x == 0) cout << 0;`。",
        tone="pink", size=15.5,
    )
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_helpers(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 代码拆解", "字符与数值互转的两个万能小函数")

    # 左右严格等高卡片与代码框
    add_card(s, 64, 152, 560, 360, title="字符 → 数值：`toVal(char c)`", tone="white", accent_top=T.PRIMARY)
    add_code_box(
        s, 86, 206, 516,
        [
            "int toVal(char c)",
            "{",
            "    if (c >= '0' && c <= '9')",
            "        return c - '0';",
            "    return c - 'A' + 10;",
            "}",
        ],
        title="to_val.cpp", hl_lines=[4, 5], size_px=16.0, line_h_px=27, head_h=32, pad_y=14, h=222,
    )
    add_text(s, 88, 444, 512, 48, "输入 `'0'..'9'` 返回 `0..9`；\n输入 `'A'..'F'`（甚至 `'Z'`）返回 `10..15`（或 `35`）。", size=15.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_card(s, 656, 152, 560, 360, title="数值 → 字符：`toChar(int v)`", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_code_box(
        s, 678, 206, 516,
        [
            "char toChar(int v)",
            "{",
            "    if (v < 10)",
            "        return char('0' + v);",
            "    return char('A' + v - 10);",
            "}",
        ],
        title="to_char.cpp", hl_lines=[4, 5], size_px=16.0, line_h_px=27, head_h=32, pad_y=14, h=222,
    )
    add_text(s, 680, 444, 512, 48, "若题目输出要求**小写** `a..f`，\n只需把第 5 行的 `'A'` 改成 `'a'` 即可！", size=15.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 540, T.CONTENT_W, 88,
        "小技巧：遇到「输入大小写混合」的题目，可以在 `toVal` 里再加一行：\n"
        "`if (c >= 'a' && c <= 'z') return c - 'a' + 10;`  →  一口气通吃 2~36 进制！",
        tone="sky", size=16.5,
    )
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_bridge(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 通用思路", "任意 A 进制 → 任意 B 进制：用十进制当桥梁")

    add_flow_node(s, 64, 178, 330, 128, "A 进制字符串 `s`", "如 `\"101111\"` (A = 2)", tone="pink", title_size=22, sub_size=16)
    add_arrow(s, 404, 242, 464, 242, T.PRIMARY, 3.2)
    add_text(s, 396, 206, 76, 26, "乘基加位", size=14, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 474, 178, 332, 128, "十进制整数 `x`", "`long long x = 47`", tone="sky", title_size=22, sub_size=16)
    add_arrow(s, 816, 242, 876, 242, T.PRIMARY, 3.2)
    add_text(s, 808, 206, 76, 26, "除基取余", size=14, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 886, 178, 330, 128, "B 进制字符串 `ans`", "如 `\"2F\"` (B = 16)", tone="mint", title_size=22, sub_size=16)

    # 下方完整演示卡
    add_card(s, 64, 344, 1152, 206, title="完整演练：把 2 进制 `101111` 转成 16 进制", tone="white", accent_top=T.TONES["violet"]["strong"])
    add_bullets(
        s, 92, 398, 1096, 134,
        [
            "**第 1 步（2 → 10）**：`(((((1×2 + 0)×2 + 1)×2 + 1)×2 + 1)×2 + 1) = 47`",
            "**第 2 步（10 → 16）**：`47 % 16 = 15 → 'F'`，`47 / 16 = 2`；`2 % 16 = 2 → '2'`，`2 / 16 = 0`",
            "**第 3 步（倒序）**：`\"F2\"` 反转 → 最终输出 **`\"2F\"`**！",
        ],
        size=17.5, space_after=14, line_spacing=1.42,
    )

    add_callout(
        s, 64, 574, T.CONTENT_W, 66,
        "学会这两步组合，任何 `2 ≤ A, B ≤ 36` 的进制转换题，10 秒内就能搭出完整代码框架！",
        tone="amber", size=17.5,
    )
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p1143_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题二 · 题面", "洛谷 P1143 · 进制转换（先读题思考）")

    add_card(s, 64, 152, 620, 484, title="题目描述", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 206, 572, 240,
        [
            "输入第 1 行：原进制 `A`（`2 ≤ A ≤ 16`）。",
            "输入第 2 行：一个 `A` 进制整数 `s`（字母均为**大写** `'A'..'F'`）。",
            "输入第 3 行：目标进制 `B`（`2 ≤ B ≤ 16`）。",
            "请将该数转换为 **`B` 进制**后输出（字母用大写）。",
        ],
        size=17.5, space_after=14, line_spacing=1.45,
    )
    add_callout(
        s, 88, 466, 572, 58,
        "数据范围：转换后的数值在 32 位有符号整数 `int` 范围内",
        tone="amber", size=16.0,
    )
    add_text(
        s, 88, 548, 572, 64,
        "思考 1 分钟：\n哪些边界情况会让代码 WA（如输入 `\"0\"` 或很大正数）？",
        size=17.0, color=T.PRIMARY_DARK, bold=True, line_spacing=1.45,
    )

    # 右：样例 + 拆解流程
    add_card(s, 714, 152, 502, 224, title="样例", tone="mint", radius=14)
    add_text(s, 738, 202, 454, 102, "输入：\n`16`\n`FF`\n`2`", size=16.5, color=T.TEXT, line_spacing=1.35)
    add_chip(s, 738, 318, 260, 38, "输出：`11111111`", tone="white", size=16)

    add_card(s, 714, 404, 502, 232, title="手推验证（`FF` = 15×16 + 15）", tone="sky", radius=14)
    add_bullets(
        s, 738, 458, 454, 158,
        [
            "第 1 步（16 → 10）：`x = 15 × 16 + 15 = 255`",
            "第 2 步（10 → 2）：`255 = 2^8 - 1`，8 个余数全是 `1`",
            "第 3 步（倒序输出）：**`11111111`**（正确）",
        ],
        size=16, space_after=12, line_spacing=1.42,
    )
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_p1143_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题二 · 完整代码", "P1143 进制转换：两小函数 + 主函数完整模板")

    left_lines = P1143_CODE[:15]
    right_lines = P1143_CODE[15:]

    add_text(s, 64, 140, 560, 24, "前半段：`toVal` 与 `toChar`（函数间不空行）", size=15.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 64, 168, 562, left_lines,
        title="P1143.cpp  (1/2)", hl_lines=[6, 7, 8, 12, 13, 14],
        size_px=14.6, line_h_px=21.0, head_h=26, pad_y=10, start_ln=1, h=430,
    )

    add_text(s, 656, 140, 560, 24, "后半段：主函数 `main`（特判 0 + 倒序输出）", size=15.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 656, 168, 560, right_lines,
        title="P1143.cpp  (2/2)", hl_lines=[9, 10, 11, 18, 21],
        size_px=14.0, line_h_px=16.0, head_h=26, pad_y=7, start_ln=16, h=430,
    )

    add_callout(
        s, 64, 608, 562, 52,
        "复杂度：时间 `O(|s| + log_{B}(x))`，空间 `O(log_{B}(x))`",
        tone="mint", size=15.0,
    )
    add_callout(
        s, 656, 608, 560, 52,
        "即使题目保证在 `int` 范围内，用 `long long` 永远更稳！",
        tone="sky", size=15.0,
    )
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "字符串与进制题最易丢分的 6 个坑")

    pitfalls = [
        ("01", "`cin` 与 `getline` 混用", "`cin >> n` 后会残留 `'\\n'`，紧接 `getline` 前必须写 `cin.ignore()`。", "pink"),
        ("02", "`s.size() - 1` 下溢", "`size()` 返回无符号数，空串减 1 会变成极大正数！先转 `int len`。", "amber"),
        ("03", "整词匹配漏补空格", "直接 `find(\"to\")` 会误命中 `Ottoman`；前后各补 `' '` 最干净。", "violet"),
        ("04", "短除法漏判 `x == 0`", "`while (x > 0)` 遇到 `0` 直接跳过输出空串，必须单独特判。", "pink"),
        ("05", "取余后忘记倒序", "短除法先算出的是**最低位**，拼完字符串务必调用 `reverse()`。", "sky"),
        ("06", "进制转换爆 `int`", "中间结果 `x = x * a + val` 增长很快，养成习惯一律用 `long long`。", "mint"),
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
        "提交前自检 3 秒：含空格用 `getline` 了吗？`len` 转成 `int` 了吗？进制为 `0` 测过了吗？",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER,
    )
    add_footer(s, 19, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 总结与练习", "本讲小结 & 课后巩固刷题清单")

    add_card(s, 64, 158, 560, 396, title="这一讲一定要带走的 3 件事", tone="white", accent_left=T.PRIMARY)
    takeaways = [
        ("01", "字符就是整数", "牢记 `c - '0'`、`c - 'a'`、`c - 'A' + 'a'`，用 `cnt[26]` 实现 `O(n)` 统计。", "sky"),
        ("02", "读入与匹配防坑", "`cin` 混用 `getline` 先 `ignore()`；整词匹配前后各补空格。", "mint"),
        ("03", "进制互转双步曲", "A → 10 乘基加位，10 → B 除基取余、`reverse` 并特判 `0`。", "violet"),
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
            ["P1308", "统计单词数", "本讲例题 · 补空格整词匹配"],
            ["P1143", "进制转换", "本讲例题 · A → B 进制"],
            ["P1914", "小书童-凯撒密码", "字符环绕取模"],
            ["P5015", "标题统计", "含空格整行读入与过滤"],
        ],
        col_widths=[110, 174, 228],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
        cell_size=15.5,
    )

    add_callout(
        s, 64, 580, T.CONTENT_W, 66,
        "下一讲预告 · 第 3 讲《位运算与二进制思维》：六大位运算 · `lowbit` 与异或性质 · 二进制子集枚举",
        tone="sky", size=17.5,
    )
    add_footer(s, 20, TOTAL, LABEL)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    slide_01_cover(prs)
    slide_02_roadmap(prs)
    slide_03_ascii(prs)
    slide_04_caesar(prs)
    slide_05_bucket(prs)
    slide_06_string_ops(prs)
    slide_07_cin_getline(prs)
    slide_08_lower_pal(prs)
    slide_09_p1308_problem(prs)
    slide_10_p1308_idea(prs)
    slide_11_p1308_code(prs)
    slide_12_base_concept(prs)
    slide_13_to_dec(prs)
    slide_14_from_dec(prs)
    slide_15_helpers(prs)
    slide_16_bridge(prs)
    slide_17_p1143_problem(prs)
    slide_18_p1143_code(prs)
    slide_19_pitfalls(prs)
    slide_20_summary(prs)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
