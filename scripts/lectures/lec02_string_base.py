"""生成第 2 讲 PPTX：字符串处理与进制转换（CinnamoFan 天空浅蓝白主题，33 页教室大字版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    _set_line_spacing,
    _set_para_indent,
    _set_run_font,
    _set_space_after,
    add_array_strip,
    add_arrow,
    add_badge_title_row,
    add_blank_slide,
    add_callout,
    add_card,
    add_chip,
    add_circle,
    add_code_box,
    add_flow_node,
    add_footer,
    add_header,
    add_line,
    add_mixed_runs,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 33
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

FREQ_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    int cnt[26] = {0}, len = s.size();",
    "    for (int i = 0; i < len; i++)",
    "        cnt[s[i] - 'a']++;",
    "    int best = 0;",
    "    for (int i = 1; i < 26; i++)",
    "        if (cnt[i] > cnt[best])",
    "            best = i;",
    "    cout << char('a' + best) << ' ' << cnt[best] << '\\n';",
    "    return 0;",
    "}",
]

EXTRACT_NUM_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    int len = s.size();",
    "    for (int i = 0; i < len; i++)",
    "    {",
    "        if (s[i] < '0' || s[i] > '9')",
    "            continue;",
    "        ll num = 0;",
    "        while (i < len && s[i] >= '0' && s[i] <= '9')",
    "            num = num * 10 + (s[i++] - '0');",
    "        cout << num << '\\n';",
    "    }",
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
    "    string s, ans = \"\";",
    "    cin >> a >> s >> b;",
    "    ll x = 0;",
    "    int len = s.size();",
    "    for (int i = 0; i < len; i++)",
    "        x = x * a + toVal(s[i]);",
    "    if (x == 0)",
    "        ans = \"0\";",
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


def _hdr(slide, kicker, title):
    add_header(slide, kicker, title, kicker_size=18, title_size=38)


def _ftr(slide, page_no):
    add_footer(slide, page_no, TOTAL, LABEL, size=15)


def _bullets(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items,
    size: float = 20.0,
    color: str = T.TEXT,
    bullet_color: str = T.PRIMARY,
    space_after: float = 12,
    line_spacing: float = 1.40,
):
    """零 \\t 制表符的项目符号列表，避免 LibreOffice 与 PowerPoint 默认制表位错位."""
    tb = slide.shapes.add_textbox(T.px(x), T.px(y), T.px(w), T.px(h))
    tf = tb.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = True
    tf.margin_left = T.px(0)
    tf.margin_right = T.px(0)
    tf.margin_top = T.px(0)
    tf.margin_bottom = T.px(0)
    mar_l_px = size * 0.85
    first_para = True
    for item in items:
        sublines = item.split("\n")
        for s_idx, sub in enumerate(sublines):
            p = tf.paragraphs[0] if first_para else tf.add_paragraph()
            first_para = False
            p.alignment = PP_ALIGN.LEFT
            _set_line_spacing(p, line_spacing)
            is_last_sub = (s_idx == len(sublines) - 1)
            _set_space_after(p, space_after if is_last_sub else max(2.0, space_after * 0.25))
            if s_idx == 0:
                _set_para_indent(p, mar_l_px, -mar_l_px)
                rb = p.add_run()
                rb.text = "• "
                _set_run_font(rb, T.F_CODE, size, bullet_color, bold=True)
            else:
                _set_para_indent(p, mar_l_px, 0)
            add_mixed_runs(p, sub, size_px=size, color=color, bold=False)
    return tb


def _pitfall_card(slide, x, y, w, h, num, title, bad_label, bad_lines, good_label, good_lines, why_text, tone):
    """三段式避坑卡：错误写法 / 正确写法 / 原因与自检，零大片空白."""
    add_card(slide, x, y, w, h, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 20, y + 14, w - 40, num, title, tone=tone, r=18, num_size=16.5, title_size=21.0)

    # 错误写法框（浅粉）
    by = y + 64
    bh = 108
    add_rect(slide, x + 16, by, w - 32, bh, fill="#FFF1F5", border="#F3B8C8", border_w=1.2, radius=10)
    add_text(slide, x + 26, by + 6, w - 52, 22, bad_label, size=16.0, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(
        slide, x + 26, by + 29, w - 52, 72,
        "\n".join(bad_lines),
        size=16.0, color="#9F1239", valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.20, latin_family=T.F_CODE,
    )

    # 正确写法框（浅薄荷）
    gy = by + bh + 10
    gh = 108
    add_rect(slide, x + 16, gy, w - 32, gh, fill="#EEFCF5", border="#8CDFB4", border_w=1.2, radius=10)
    add_text(slide, x + 26, gy + 6, w - 52, 22, good_label, size=16.0, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(
        slide, x + 26, gy + 29, w - 52, 72,
        "\n".join(good_lines),
        size=16.0, color="#065F46", valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.20, latin_family=T.F_CODE,
    )

    # 原因与自检
    wy = gy + gh + 10
    wh = y + h - wy - 12
    add_rect(slide, x + 16, wy, w - 32, wh, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.0, radius=10)
    add_text(
        slide, x + 26, wy + 6, w - 52, wh - 12,
        why_text,
        size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.28, code_color=T.TONES[tone]["text"],
    )


# =====================================================================
# Slide 01: 封面（大字清朗预览，无页脚）
# =====================================================================
def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(78), width=T.px(96), height=T.px(96))
    add_chip(s, 182, 106, 276, 40, "CinnamoFan · 第 02 讲", tone="sky", size=17)

    add_text(
        s, 72, 198, 650, 146,
        "字符串处理与\n进制转换",
        size=56, color=T.TEXT, bold=True, line_spacing=1.20,
    )
    add_text(
        s, 72, 362, 620, 36,
        "Strings & Number Base Conversion",
        size=22, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 416, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 630, 74,
        "吃透字符本质（ASCII 编码），熟练驾驭 `string` 操作，\n用一套通用模板打通任意进制互转。",
        size=21, color=T.TEXT_SUB, line_spacing=1.50,
    )

    add_chip(s, 72, 544, 162, 42, "ASCII 编码", tone="sky", size=17)
    add_chip(s, 248, 544, 168, 42, "string 操作", tone="mint", size=17)
    add_chip(s, 430, 544, 184, 42, "任意进制互转", tone="violet", size=17)

    add_text(
        s, 72, 642, 620, 32,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16, color=T.TEXT_MUTED,
    )

    # 右侧大字预览卡
    add_card(s, 738, 128, 478, 468, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 158, 426, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 764, 206, 426, 28, "字符背后就是整数（ASCII）", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 270, ["'0'→48", "'A'→65", "'a'→97"],
        cell_w=126, cell_h=58, gap=14,
        indices=["数字字符", "大写字母", "小写字母"],
        tones=["mint", "sky", "violet"], size=18.5, index_size=16,
        center_in=(738, 478),
    )

    add_text(s, 764, 366, 426, 28, "十进制做桥梁：任意 A 进制 → B 进制", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_arrow(s, 894, 448, 916, 448, T.PRIMARY, 2.5)
    add_arrow(s, 1044, 448, 1066, 448, T.PRIMARY, 2.5)
    add_flow_node(s, 768, 412, 122, 72, "2F", "16 进制", tone="pink", title_size=24, sub_size=16.0)
    add_flow_node(s, 918, 412, 122, 72, "47", "十进制", tone="sky", title_size=24, sub_size=16.0)
    add_flow_node(s, 1068, 412, 122, 72, "101111", "2 进制", tone="mint", title_size=19, sub_size=16.0)

    add_chip(s, 780, 526, 394, 42, "配套洛谷经典：P1308 & P1143", tone="amber", size=16.5)


# =====================================================================
# Slide 02: 本讲学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "ASCII 与字符运算", "牢记 `'0'`、`'A'`、`'a'`、`' '` 基准值，\n轻松完成大小写转换与凯撒移位。", "sky", 64, 152),
        ("02", "字符桶计数 `cnt[26]`", "用数组下标映射字母，`O(n)` 扫一遍\n统计频次、找最高频与字典序最小。", "violet", 656, 152),
        ("03", "`string` 读入与常用操作", "吃透 `cin` 与 `getline` 的换行大坑，\n避开 `char[]` 陷阱，掌握 `substr`/`find`。", "mint", 64, 344),
        ("04", "任意进制互转模板", "掌握 2/8/16 分组秒换、乘基加位与短除，\n以十进制为桥梁打通 2~36 进制。", "amber", 656, 344),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 168, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 22, 510, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_text(s, x + 78, y + 22 + rh + 12, 456, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.46)

    add_callout(
        s, 64, 542, T.CONTENT_W, 102,
        "两道洛谷实战例题：P1308《统计单词数》 + P1143《进制转换》\n"
        "目标：告别字符与读入玄学 Bug，写出干净、可直接 AC 的代码。",
        tone="sky", size=20.5,
    )
    _ftr(s, 2)


# =====================================================================
# Slide 03: ASCII 编码本质
# =====================================================================
def slide_03_ascii(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 字符编码", "ASCII 的本质：每个字符背后都是整数")

    add_table(
        s, 64, 150, T.CONTENT_W, 276,
        ["字符类别", "范围", "ASCII 码", "排布规律与记忆要点"],
        [
            ["数字字符", "'0' ~ '9'", "48 ~ 57", "连续 10 个，'0' 是 48，'9' = '0' + 9"],
            ["大写字母", "'A' ~ 'Z'", "65 ~ 90", "连续 26 个，'A' = 65，'Z' = 90"],
            ["小写字母", "'a' ~ 'z'", "97 ~ 122", "连续 26 个，比对应大写字母大 32"],
            ["空格 / 换行", "' ' / '\\n'", "32 / 10", "不可见字符；`cin >>` 会自动跳过"],
        ],
        col_widths=[188, 176, 176, 612],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "sky", "violet", "slate"],
        col_code=[False, True, True, False],
        header_size=19.5,
        cell_size=19.0,
    )

    add_card(s, 64, 452, T.CONTENT_W, 194, title="只需记住这 4 个「锚点」字符（其余全靠加减偏移）", tone="white", radius=16, accent_top=T.PRIMARY, title_size=22)
    add_array_strip(
        s, 0, 540, ["'0' = 48", "'A' = 65", "'a' = 97", "' ' = 32"],
        cell_w=220, cell_h=64, gap=36,
        indices=["数字起点", "大写起点", "小写起点", "空格符"],
        tones=["mint", "sky", "violet", "amber"], size=22, index_size=16.5,
        center_in=(64, T.CONTENT_W),
    )
    add_text(s, 88, 614, 1104, 24, "写代码时直接写字符常量 `'0'` / `'A'` / `'a'`，既直观又不用死背数字。", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    _ftr(s, 3)


# =====================================================================
# Slide 04: 高频字符运算四件套
# =====================================================================
def slide_04_char_ops(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 字符编码", "高频字符运算四件套")

    items = [
        ("01", "字符与数字互转", "int d = c - '0';", "反向：`char('0' + d)`，如 `'7'-'0'=7`", "mint", 64, 150),
        ("02", "大小写字母互转", "c = c - 'A' + 'a';", "小写转大写：`c - 'a' + 'A'`（相差 32）", "sky", 656, 150),
        ("03", "字母映射到 0..25", "int id = c - 'a';", "用于数组下标或取模，大写用 `c - 'A'`", "violet", 64, 356),
        ("04", "手动判断字符类别", "c >= '0' && c <= '9'", "大写 `'A'..'Z'`，小写 `'a'..'z'`，直接好写", "amber", 656, 356),
    ]
    for num, tit, code, desc, tone, x, y in items:
        add_card(s, x, y, 560, 186, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, y + 18, 512, num, tit, tone=tone, r=19, num_size=17, title_size=23)
        add_rect(s, x + 24, y + 70, 512, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.2, radius=10)
        add_text(s, x + 32, y + 70, 496, 48, f"`{code}`", size=20.0, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES[tone]["text"])
        add_text(s, x + 24, y + 130, 512, 40, desc, size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 566, T.CONTENT_W, 82,
        "小提示：第 4 条也可以用 `<cctype>` 里的 `isdigit` / `isupper` / `islower`，\n"
        "但比赛里手写范围判断 `c >= 'A' && c <= 'Z'` 最直观，零参数坑！",
        tone="sky", size=20.0,
    )
    _ftr(s, 4)


# =====================================================================
# Slide 05: 凯撒密码原理
# =====================================================================
def slide_05_caesar_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 字符运算热身", "凯撒密码原理：26 格字母圆环")

    # 左：圆环展开条
    add_card(s, 64, 150, 570, 382, title="例子：向后移动 `k = 3` 位会怎样？", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_text(s, 90, 206, 518, 32, "`'x'`、`'y'`、`'z'` 直接 `+3` 会越界，需绕回 `'a'`：", size=19.5, color=T.TEXT_SUB)
    # 箭头与背景标注先画，防止遮盖前景
    add_arrow(s, 148, 366, 444, 366, T.PRIMARY, 3.0)
    add_array_strip(
        s, 0, 286, ["x", "y", "z", "a", "b"],
        cell_w=82, cell_h=60, gap=14,
        indices=["23", "24", "25", "0", "1"],
        tones=["sky", "sky", "pink", "mint", "mint"], size=24, index_size=16.5,
        center_in=(64, 570),
    )
    add_text(s, 90, 382, 518, 34, "`'x'`(23) + 3 = 26 → `26 % 26 = 0` → `'a'`", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 90, 442, 518, 64, "同理：`'y'`(24) → `'b'`(1)，`'z'`(25) → `'c'`(2)\n把字母看成一个首尾相连的 **26 格圆环**。", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.45)

    # 右：公式推导（每步附微示例，充实均匀）
    add_card(s, 662, 150, 554, 382, title="三步推导出通用移位公式", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=23)
    steps = [
        ("1", "归一化：`x = s[i] - 'a'`（范围 `0..25`）", "代入 `'x'`：`'x' - 'a' = 23`", "sky"),
        ("2", "圆环移位：`x = (x + k % 26 + 26) % 26`", "代入 `k = 3`：`(23 + 3 + 26) % 26 = 0`", "mint"),
        ("3", "还原字符：`s[i] = char(x + 'a')`", "代入 `x = 0`：`char(0 + 'a') = 'a'`", "violet"),
    ]
    for i, (n, txt, ex, tn) in enumerate(steps):
        yy = 216 + i * 102
        rh = add_badge_title_row(s, 690, yy, 500, n, txt, tone=tn, r=19, num_size=17, title_size=19.5)
        add_text(s, 742, yy + rh + 4, 446, 28, ex, size=17.5, color=T.TONES[tn]["text"], code_color=T.TONES[tn]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(
        s, 64, 556, T.CONTENT_W, 92,
        "为什么不直接写 `(x + k) % 26`？\n"
        "因为 C++ 中负数取模仍为负（如 `-1 % 26 = -1`），写成 `(x + k % 26 + 26) % 26` 可通吃**任意正负 `k`**！",
        tone="pink", size=20.0,
    )
    _ftr(s, 5)


# =====================================================================
# Slide 06: 凯撒密码完整代码（洛谷 P1914）
# =====================================================================
def slide_06_caesar_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 字符运算热身", "凯撒密码完整代码（洛谷 P1914）")

    add_code_box(
        s, 64, 150, 728, CAESAR_CODE,
        title="caesar.cpp", hl_lines=[8, 11, 12],
        size_px=18.5, line_h_px=27.5, head_h=36, pad_y=12, title_size=16.0, h=500,
    )

    # 右栏双卡均衡布局
    add_card(s, 820, 150, 396, 286, title="逐行读懂关键点", tone="white", accent_top=T.PRIMARY, title_size=22)
    _bullets(
        s, 844, 208, 348, 210,
        [
            "第 8 行：先转 `int len = s.size();`，避免无符号坑。",
            "第 11 行：`s[i] - 'a'` 得到 `0..25` 序号。",
            "第 12 行：双层 `% 26` 安全处理极大 `k` 或**负数 `k`**。",
        ],
        size=19.0, space_after=14, line_spacing=1.40,
    )
    add_card(s, 820, 456, 396, 194, title="手测样例与边界核对", tone="mint", radius=14, accent_top=T.TONES["mint"]["strong"], title_size=20)
    add_table(
        s, 840, 506, 356, 128,
        ["输入 (k, s)", "输出", "检验点"],
        [
            ["1, \"xyz\"", "yza", "末尾绕回"],
            ["-1, \"abc\"", "zab", "负数取模"],
            ["29, \"abc\"", "def", "k > 26"],
        ],
        col_widths=[122, 92, 142],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, True, False],
        header_size=17.0,
        cell_size=16.5,
    )
    _ftr(s, 6)


# =====================================================================
# Slide 07: 字符桶计数原理
# =====================================================================
def slide_07_bucket_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 字符桶计数", "字符桶计数：`cnt[26]` 与 `cnt[128]` 一遍扫描")

    add_text(s, 64, 146, 620, 30, "例子：扫描 `\"banana\"`，遇到哪个字母就往哪格 `+1`", size=20.5, color=T.TEXT, bold=True)
    add_arrow(s, 558, 246, 636, 246, T.PRIMARY, 3.0)
    add_array_strip(
        s, 64, 218, list("banana"),
        cell_w=70, cell_h=56, gap=12,
        indices=["0", "1", "2", "3", "4", "5"],
        tones=["sky", "pink", "violet", "pink", "violet", "pink"], size=24, index_size=16,
    )
    add_chip(s, 650, 224, 286, 46, "`cnt[s[i] - 'a']++`", tone="mint", size=19)

    add_text(s, 64, 304, 620, 28, "扫描完毕后，桶数组 `cnt[]` 记录了每个字母的频次：", size=20, color=T.TEXT, bold=True)
    add_array_strip(
        s, 64, 376, ["3", "1", "0", "0", "...", "2", "0"],
        cell_w=88, cell_h=58, gap=16,
        indices=["'a'(0)", "'b'(1)", "'c'(2)", "'d'(3)", "...", "'n'(13)", "'z'(25)"],
        tones=["pink", "sky", "white", "white", "slate", "violet", "white"], size=23, index_size=16,
    )

    add_card(s, 64, 466, 560, 182, title="`cnt[26]`（只含单一大小写字母）", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=22)
    _bullets(
        s, 88, 520, 512, 112,
        [
            "下标映射：`s[i] - 'a'` 或 `s[i] - 'A'`",
            "省空间、方便遍历 `0..25` 查字典序",
        ],
        size=20.0, space_after=12, line_spacing=1.42,
    )
    add_card(s, 656, 466, 560, 182, title="`cnt[128]`（含数字、符号、大小写）", tone="violet", radius=14, accent_left=T.TONES["violet"]["strong"], title_size=22)
    _bullets(
        s, 680, 520, 512, 112,
        [
            "标准 ASCII 共 `0..127`，写 `cnt[(int)s[i]]++`",
            "避免负下标越界，含扩展字符改 `cnt[256]`",
        ],
        size=20.0, space_after=12, line_spacing=1.42,
    )
    _ftr(s, 7)


# =====================================================================
# Slide 08: 字符桶计数完整模板
# =====================================================================
def slide_08_bucket_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 字符桶计数", "完整模板：最高频字母（同频取字典序最小）")

    add_code_box(
        s, 64, 150, 748, FREQ_CODE,
        title="freq_letter.cpp", hl_lines=[7, 9, 12, 13],
        size_px=18.2, line_h_px=27.5, head_h=36, pad_y=12, title_size=16.0, h=500,
    )

    add_card(s, 838, 150, 378, 286, title="模板精析", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=22)
    _bullets(
        s, 862, 208, 330, 212,
        [
            "`cnt[26] = {0}`：局部数组必须清零！",
            "时间 **`O(n)`**，远快于二重循环 `O(n^{2})`。",
            "第 12 行严格 `>`：同频保留更小下标。",
        ],
        size=19.0, space_after=14, line_spacing=1.40,
    )
    add_card(s, 838, 456, 378, 194, title="变量状态快照（`s = \"baba\"`）", tone="amber", radius=14, accent_top=T.TONES["amber"]["strong"], title_size=20)
    add_table(
        s, 858, 506, 338, 128,
        ["变量", "值", "说明"],
        [
            ["cnt[0]", "2", "'a' 出现 2 次"],
            ["cnt[1]", "2", "2 > 2 为假"],
            ["输出", "a 2", "字典序最小"],
        ],
        col_widths=[102, 74, 162],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, True, False],
        header_size=17.0,
        cell_size=16.5,
    )
    _ftr(s, 8)


# =====================================================================
# Slide 09: char[] vs std::string
# =====================================================================
def slide_09_char_vs_string(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 字符串容器", "`char[]` vs `std::string`：为什么首选 `string`")

    add_table(
        s, 64, 154, T.CONTENT_W, 344,
        ["对比维度", "C 风格字符数组 `char s[]`", "C++ `std::string`（零基础首选）"],
        [
            ["长度与扩容", "必须预估上限，易爆数组", "动态管理内存，想多长就多长"],
            ["获取长度", "`strlen(s)` 每次都要扫到 `'\\0'`", "`s.size()` 直接 **`O(1)`** 返回"],
            ["拼接与比较", "要背 `strcat` / `strcmp`", "直接 `+` 拼接、`<` `==` 字典序比较"],
            ["常见坑点", "漏留 `'\\0'` 位置引发越界", "注意 `s.size()` 是无符号整数"],
        ],
        col_widths=[220, 466, 466],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=[None, "pink", "mint", None],
        header_size=19.5,
        cell_size=19.0,
    )

    add_callout(
        s, 64, 530, T.CONTENT_W, 114,
        "零基础铁律：能用 `std::string` 就别碰 `char[]`！\n"
        "下一页专门拆解 `char[]` 最致命的两个大雷：`'\\0'` 结束符越界与 `strlen(s)` 放进 `for` 变 **`O(n^{2})`**。",
        tone="sky", size=20.0,
    )
    _ftr(s, 9)


# =====================================================================
# Slide 10 [NEW]: C 风格 char[] 的致命坑：'\0' 与 strlen 变 O(n^2)
# =====================================================================
def slide_10_char_pitfalls(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 字符串容器", "C 风格 `char[]` 致命坑：`'\\0'` 与 `strlen` 变 `O(n^{2})`")

    # 上卡：内存格子图展示末尾 '\0'
    add_card(s, 64, 148, T.CONTENT_W, 214, title="原理图解：`char s[10] = \"hello\";` 内存中藏着隐形结束符 `'\\0'`（ASCII 为 0）", tone="white", accent_top=T.PRIMARY, title_size=21.5)
    add_array_strip(
        s, 92, 232, ["'h'", "'e'", "'l'", "'l'", "'o'", "'\\0'", "'?'", "'?'"],
        cell_w=86, cell_h=56, gap=12,
        indices=["s[0]", "s[1]", "s[2]", "s[3]", "s[4]", "结束符!", "未用垃圾", "未用垃圾"],
        tones=["sky", "sky", "sky", "sky", "sky", "pink", "slate", "slate"], size=20.0, index_size=16.0,
    )
    add_callout(
        s, 886, 216, 304, 122,
        "存 `n` 个字符\n至少开 **`char s[n + 1]`**！\n漏留 `'\\0'` → 读到\n后面垃圾内存引发 RE/WA",
        tone="pink", size=17.5,
    )

    # 下左：反例代码 O(n^2)
    add_card(s, 64, 386, 560, 262, title="反例：把 `strlen(s)` 放进 `for` 条件", tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"], title_size=21.5)
    add_code_box(
        s, 86, 438, 516,
        [
            "for (int i = 0; i < strlen(s); i++)",
            "    cnt[s[i] - 'a']++;",
            "// 每次循环都要从 s[0] 数到 '\\0'!",
        ],
        title="bad_strlen.cpp  [TLE!]", hl_lines=[1],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, title_size=16.0, h=144,
    )
    add_chip(s, 86, 594, 516, 38, "复杂度 O(n^{2})  ·  n = 10^{5} 约 5×10^{9} 次必超时", tone="white", size=16.5)

    # 下右：正解代码 O(n)
    add_card(s, 656, 386, 560, 262, title="正解：提前缓存长度（或直接用 `string`）", tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"], title_size=21.5)
    add_code_box(
        s, 678, 438, 516,
        [
            "int len = strlen(s);   // 只扫 1 次!",
            "for (int i = 0; i < len; i++)",
            "    cnt[s[i] - 'a']++;",
        ],
        title="good_strlen.cpp  [AC!]", hl_lines=[1],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, title_size=16.0, h=144,
    )
    add_chip(s, 678, 594, 516, 38, "复杂度 O(n)  ·  改用 s.size() 连扫 1 次都省了", tone="white", size=16.5)
    _ftr(s, 10)


# =====================================================================
# Slide 11: string 必会操作 (1/2)
# =====================================================================
def slide_11_string_ops1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · string 常用操作", "`string` 必会操作 (1/2)：长度、拼接与比较")

    add_table(
        s, 64, 146, T.CONTENT_W, 244,
        ["操作写法", "作用说明", "小例子", "返回 / 效果"],
        [
            ["s.size()", "获取字符个数（`O(1)`）", "`string s = \"hi\"; s.size()`", "无符号整数 `2`"],
            ["s[i]", "读写第 `i` 个字符（0 起）", "`s[0] = 'H';`", "确保 `0 ≤ i < len`"],
            ["s + t / s += c", "拼接字符串或末尾加字符", "`\"ab\" + \"cd\"`", "得到 `\"abcd\"`"],
            ["== / < / >", "按字典序（ASCII）比较", "`\"abc\" < \"abd\"`", "返回 `true`"],
        ],
        col_widths=[200, 320, 340, 292],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False, False],
        header_size=19.5,
        cell_size=18.5,
    )

    add_code_box(
        s, 64, 412, 578,
        [
            "string a = \"apple\", b = \"banana\";",
            "int len = a.size();   // 先转成 int!",
            "a += '!';             // \"apple!\"",
            "string t = a + \" vs \" + b;",
            "if (a < b) cout << \"a 更靠前\\n\";",
            "cout << len << ' ' << t << '\\n';",
        ],
        title="string_basic.cpp", hl_lines=[2, 4],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, title_size=16.0, h=238,
    )
    add_card(s, 668, 412, 548, 238, title="头号大坑：`s.size()` 无符号下溢！", tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"], title_size=22)
    _bullets(
        s, 692, 466, 502, 168,
        [
            "`s.size()` 类型是 **`size_t`（无符号）**",
            "空串 `s.size() - 1` 变成极大正数 `1.8×10^{19}`！",
            "铁律：做减法或比较前先写 `int len = s.size();`",
        ],
        size=19.5, space_after=12, line_spacing=1.38,
    )
    _ftr(s, 11)


# =====================================================================
# Slide 12: string 必会操作 (2/2)  [修复右卡溢出]
# =====================================================================
def slide_12_string_ops2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · string 常用操作", "`string` 必会操作 (2/2)：截取、查找与反转")

    add_table(
        s, 64, 148, T.CONTENT_W, 210,
        ["操作写法", "作用说明", "最容易踩的坑"],
        [
            ["s.substr(pos, len)", "从下标 `pos` 起截取**长度为 `len`** 的子串", "第 2 参数是**长度**，不是结束下标！"],
            ["s.find(t, pos)", "从 `pos` 起找子串 `t` 首次出现的下标", "找不到返回 `string::npos`（`size_t`）"],
            ["reverse(s.begin(), s.end())", "原地反转整个字符串", "需 `<algorithm>`（万能头已包含）"],
        ],
        col_widths=[304, 392, 456],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
        header_size=19.5,
        cell_size=18.5,
    )

    add_code_box(
        s, 64, 384, 678,
        [
            "string s = \"abcdef\";",
            "cout << s.substr(2, 3) << '\\n';",
            "size_t p = s.find(\"de\", 0);",
            "cout << p << '\\n';",
            "cout << (s.find(\"zz\") == string::npos) << '\\n';",
            "reverse(s.begin(), s.end());",
            "cout << s << '\\n';",
        ],
        title="string_more.cpp", hl_lines=[2, 3, 6],
        size_px=18.0, line_h_px=27.5, head_h=34, pad_y=12, title_size=16.0, h=264,
    )
    add_card(s, 770, 384, 446, 264, title="实测输出对照", tone="mint", radius=14, accent_top=T.TONES["mint"]["strong"], title_size=22)
    add_table(
        s, 792, 440, 402, 188,
        ["行号", "输出", "原因"],
        [
            ["第 2 行", "cde", "下标 2 起取 3 个"],
            ["第 4 行", "3", "\"de\" 始于下标 3"],
            ["第 5 行", "1", "未找到 = npos"],
            ["第 7 行", "fedcba", "原地反转完成"],
        ],
        col_widths=[96, 108, 198],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[False, True, False],
        header_size=17.5,
        cell_size=17.0,
    )
    _ftr(s, 12)


# =====================================================================
# Slide 13: 读入大坑 cin >> vs getline 缓冲区光标图解
# =====================================================================
def slide_13_cin_getline(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 读入大坑", "`cin >>` vs `getline`：残留回车怎么吃掉下一行")

    add_card(s, 64, 148, 560, 178, title="`cin >> s;`（只读一个「单词」）", tone="white", accent_left=T.PRIMARY, title_size=22)
    _bullets(
        s, 88, 198, 512, 116,
        [
            "跳过开头空格 / Tab / 换行",
            "遇到下一个空格或换行立刻停止",
            "输入 `Hi A` → 只读到 **`\"Hi\"`**",
        ],
        size=19.5, space_after=8, line_spacing=1.38,
    )

    add_card(s, 656, 148, 560, 178, title="`getline(cin, s);`（读一整行）", tone="white", accent_left=T.TONES["mint"]["strong"], title_size=22)
    _bullets(
        s, 680, 198, 512, 116,
        [
            "保留中间空格，直到遇见 `'\\n'`",
            "会把行末的 `'\\n'` 读走并丢弃",
            "输入 `Hi A` → 完整读到 **`\"Hi A\"`**",
        ],
        size=19.5, space_after=8, line_spacing=1.38,
    )

    add_card(s, 64, 350, T.CONTENT_W, 300, title="缓冲区过程图解：你输入了 `3`，按回车，再输入 `Hi A`", tone="pink", radius=16, title_size=22)
    add_text(s, 96, 404, 1088, 30, "第 1 步：执行 `cin >> n;` 后，它拿走了 `'3'`，但光标**停在残留 `'\\n'` 正前方**：", size=20.0, color=T.TEXT)

    # 先画箭头再画格子
    add_arrow(s, 302, 540, 302, 578, T.TONES["pink"]["strong"], 3.0)
    add_array_strip(
        s, 144, 476, ["'3'", "'\\n'", "'H'", "'i'", "' '", "'A'", "'\\n'"],
        cell_w=96, cell_h=58, gap=14,
        indices=["已读走", "残留!", "正文", "正文", "正文", "正文", "行末"],
        tones=["slate", "pink", "mint", "mint", "mint", "mint", "slate"], size=21, index_size=16,
    )
    add_text(s, 96, 584, 1088, 48, "第 2 步：若紧接着直接 `getline(cin, s);`，它会立刻撞上残留的 `'\\n'` → 读出**空串 `\"\"`**，后面全错位！", size=20.0, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 13)


# =====================================================================
# Slide 14: 解决残留回车的标准写法 + 手动切分单词
# =====================================================================
def slide_14_fix_getline(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 读入大坑", "吞换行的标准写法 & 手动按空格切分单词")

    add_text(s, 64, 146, 550, 28, "方案一：吞掉数字后面的残留回车", size=21, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 64, 184, 560,
        [
            "int n;",
            "string s;",
            "cin >> n;",
            "cin.ignore();     // 吃掉 '\\n'",
            "getline(cin, s);  // 读到 \"Hi A\"",
        ],
        title="fix_newline.cpp", hl_lines=[4],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=14, title_size=16.0, h=222,
    )
    add_card(s, 64, 422, 560, 130, title="Windows 测试数据 `'\\r\\n'` 终极保险", tone="amber", radius=14, title_size=20.5)
    add_text(
        s, 84, 470, 520, 66,
        "行末有空格改 `while (cin.get() != '\\n');`；多 `'\\r'` 则弹出：\n`if (!s.empty() && s.back() == '\\r') s.pop_back();`",
        size=16.5, color=T.TONES["amber"]["text"], line_spacing=1.45,
        code_color=T.TONES["amber"]["text"], valign=MSO_ANCHOR.MIDDLE,
    )

    add_text(s, 656, 146, 560, 28, "方案二：整行读入后，手动按空格切分单词", size=21, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 656, 184, 560,
        [
            "string line, word = \"\";",
            "getline(cin, line);",
            "line += ' ';            // 哨兵逼出末词",
            "int len = line.size();",
            "for (int i = 0; i < len; i++)",
            "{",
            "    if (line[i] != ' ')",
            "        word += line[i];",
            "    else if (!word.empty())",
            "        cout << word << '\\n', word = \"\";",
            "}",
        ],
        title="split_words.cpp", hl_lines=[3, 9, 10],
        size_px=17.5, line_h_px=27.2, head_h=36, pad_y=12, title_size=16.0, h=368,
    )

    add_callout(
        s, 64, 574, T.CONTENT_W, 74,
        "末尾补 `' '` 当**哨兵**是神技：哪怕中间连续多个空格，也能干净地切出每个独立单词！",
        tone="mint", size=20.0,
    )
    _ftr(s, 14)


# =====================================================================
# Slide 15: 高频双小函数 toLower & isPal
# =====================================================================
def slide_15_lower_pal(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 基础操作演练", "高频双小函数：统一小写 & 双端判回文")

    add_card(s, 64, 150, 560, 496, title="小函数 1：整串转小写 `toLower`", tone="white", accent_top=T.PRIMARY, title_size=23)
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
        title="tolower.cpp", hl_lines=[5, 6],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16.0, h=284,
    )
    add_callout(
        s, 84, 512, 520, 112,
        "为什么先判断 `'A' <= s[i] <= 'Z'`？\n"
        "防止把**小写字母、空格或标点**也加上 32 改坏！",
        tone="sky", size=19.5,
    )

    add_card(s, 656, 150, 560, 496, title="小函数 2：双端比对判回文 `isPal`", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_array_strip(
        s, 0, 232, list("level"),
        cell_w=68, cell_h=50, gap=12,
        indices=["0", "1", "2", "3", "4"],
        tones=["mint", "sky", "slate", "sky", "mint"], size=22, index_size=16,
        center_in=(656, 560),
    )
    add_text(s, 680, 290, 512, 26, "对称比对 `(0, 4)` 与 `(1, 3)`，只需遍历到 `len / 2`", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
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
        title="palindrome.cpp", hl_lines=[5],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16.0, h=284,
    )
    _ftr(s, 15)


# =====================================================================
# Slide 16: 字符串模拟实战：提取整数
# =====================================================================
def slide_16_extract_num(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 字符串模拟实战", "从混合串 `\"ab123cd45\"` 中提取所有整数")

    add_code_box(
        s, 64, 144, 668, EXTRACT_NUM_CODE,
        title="extract_num.cpp", hl_lines=[13, 14, 15, 16],
        size_px=17.5, line_h_px=24.0, head_h=34, pad_y=10, title_size=16.0, h=512,
    )

    add_card(s, 758, 144, 458, 336, title="核心公式手推（`ab123cd45`）", tone="white", accent_top=T.TONES["amber"]["strong"], title_size=22)
    add_rect(s, 782, 200, 410, 46, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.2, radius=10)
    add_text(s, 788, 200, 398, 46, "`num = num * 10 + (c - '0');`", size=19.0, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["amber"]["text"])

    add_table(
        s, 782, 260, 410, 198,
        ["当前字符", "计算过程", "num"],
        [
            ["'1'", "0 × 10 + 1", "1"],
            ["'2'", "1 × 10 + 2", "12"],
            ["'3'", "12 × 10 + 3", "123"],
            ["'c'→'4'", "输出 123，重读 45", "45"],
        ],
        col_widths=[108, 220, 82],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "sky", "mint", "pink"],
        col_code=[True, False, True],
        header_size=18.0,
        cell_size=17.5,
    )

    add_card(s, 758, 498, 458, 158, title="边界核对（为什么不会漏末尾数？）", tone="mint", radius=14, accent_top=T.TONES["mint"]["strong"], title_size=20)
    _bullets(
        s, 782, 546, 410, 98,
        [
            "第 14–15 行 `while` 吃完数字即输出，末尾无字母也能打印 **`45`**。",
            "前导零 `\"007abc0\"` → 输出 `7`、`0`。",
        ],
        size=17.5, space_after=8, line_spacing=1.34,
    )
    _ftr(s, 16)


# =====================================================================
# Slide 17: 例题一 · 题面：洛谷 P1308《统计单词数》
# =====================================================================
def slide_17_p1308_problem(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题一 · 题面", "洛谷 P1308 · 统计单词数")

    add_card(s, 64, 150, 616, 496, title="题目描述", tone="white", accent_top=T.PRIMARY, title_size=23)
    _bullets(
        s, 88, 210, 568, 232,
        [
            "第 1 行是目标单词 `W`，第 2 行是空格分隔的文章 `S`。",
            "规则：**不区分大小写**，但必须是**独立完整的单词**。",
            "找到则输出**次数与首次下标**（从 0 起）；否则输出 **`-1`**。",
        ],
        size=20.0, space_after=16, line_spacing=1.44,
    )
    add_callout(
        s, 88, 468, 568, 66,
        "数据范围：`1 ≤ |W| ≤ 10`，`1 ≤ |S| ≤ 10^{6}`",
        tone="amber", size=20.0,
    )
    add_text(
        s, 88, 554, 568, 72,
        "思考 1 分钟：\n为什么不能直接用 `s.find(\"to\")` 去文章里搜？",
        size=20.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.44,
    )

    add_card(s, 708, 150, 508, 234, title="样例 1（能找到）", tone="mint", radius=14, title_size=22)
    add_text(s, 732, 206, 460, 96, "单词：`To`\n文章：`to be or not to be is a question`", size=19.5, color=T.TEXT, line_spacing=1.50)
    add_chip(s, 732, 318, 300, 44, "输出：`2 0`（2 次，始于 0）", tone="white", size=17.5)

    add_card(s, 708, 412, 508, 234, title="样例 2（经典陷阱！）", tone="pink", radius=14, title_size=22)
    add_text(s, 732, 464, 460, 108, "单词：`to`\n文章：`Did the Ottoman Empire lose its power`", size=18.5, color=T.TEXT, line_spacing=1.46)
    add_chip(s, 732, 584, 396, 44, "输出：`-1`（Ottoman 里的 to 不算！）", tone="white", size=17.5)
    _ftr(s, 17)


# =====================================================================
# Slide 18: 例题一 · 思路转化  [修复 Ottoman 高亮下标 2,3]
# =====================================================================
def slide_18_p1308_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题一 · 思路转化", "前后补空格妙招 & 下标 `pos` 严格对齐")

    add_card(s, 64, 148, T.CONTENT_W, 156, title="错误做法：直接搜 `\"to\"` 会误命中单词内部", tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"], title_size=22)
    add_array_strip(
        s, 92, 214, list("Ottoman"),
        cell_w=60, cell_h=52, gap=8,
        tones=["white", "white", "pink", "pink", "white", "white", "white"], size=22,
    )
    add_text(
        s, 600, 206, 586, 78,
        "`Ot`**`to`**`man` 里的 `\"to\"` 不是独立单词！\n且词在**开头或结尾**时一侧缺空格，特判非常繁琐。",
        size=20.0, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.46,
    )

    add_card(s, 64, 328, T.CONTENT_W, 204, title="正确转化：统一小写 + 前后各补一个空格 `' '`", tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"], title_size=22)
    add_text(s, 92, 382, 304, 28, "`w = \" \" + toLower(w) + \" \"`：", size=17.5, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 92, 444, ["␣", "t", "o", "␣"],
        cell_w=58, cell_h=52, gap=8,
        tones=["mint", "sky", "sky", "mint"], size=22,
    )

    add_text(s, 404, 382, 782, 28, "`s = \" \" + toLower(s) + \" \"`（观察下标 `pos`）：", size=17.5, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 404, 444, ["␣", "t", "o", "␣", "b", "e", "␣", "o", "r", "..."],
        cell_w=58, cell_h=52, gap=8,
        indices=["0", "1", "2", "3", "4", "5", "6", "7", "8", "..."],
        tones=["mint", "sky", "sky", "mint", "white", "white", "white", "white", "white", "slate"], size=20, index_size=16,
    )

    add_callout(
        s, 64, 556, T.CONTENT_W, 92,
        "严格对齐证明：`s` 开头补了 1 个空格（原单词下标 **+1**），`w` 开头也补了 1 个空格（匹配起点 **-1**）；\n"
        "两者抵消 **`+1 - 1 = 0`**，因此 `pos` 与原串中独立单词的 0-based 起点**完全相等**！",
        tone="sky", size=19.5,
    )
    _ftr(s, 18)


# =====================================================================
# Slide 19: 例题一 · 完整代码 (1/2)  [右栏双卡]
# =====================================================================
def slide_19_p1308_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题一 · 完整代码 (1/2)", "P1308：`toLower` 函数与补空格预处理")

    add_code_box(
        s, 64, 148, 720, P1308_CODE[:17],
        title="P1308.cpp  (1/2)", hl_lines=[7, 8, 14, 15, 16, 17],
        size_px=18.5, line_h_px=26.2, head_h=34, pad_y=10, start_ln=1, title_size=16.0, h=500,
    )

    # 右栏双卡均衡
    add_card(s, 810, 148, 406, 276, title="逐行要点解析", tone="white", accent_top=T.PRIMARY, title_size=22)
    _bullets(
        s, 834, 204, 358, 204,
        [
            "第 3–10 行：`toLower` 统一转小写，不破坏空格。",
            "第 14–15 行：`getline` 读整行，完整保留空格。",
            "第 16–17 行：前后各补 `' '`，统一首尾单词边界。",
        ],
        size=18.5, space_after=11, line_spacing=1.36,
    )
    add_card(s, 810, 440, 406, 208, title="变量状态快照 & 易错提醒", tone="sky", radius=14, accent_top=T.TONES["sky"]["strong"], title_size=20)
    add_table(
        s, 830, 488, 366, 94,
        ["变量", "预处理后的值"],
        [
            ["w", "\" to \""],
            ["s", "\" to be or ... \""],
        ],
        col_widths=[90, 276],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True],
        header_size=17.0,
        cell_size=17.0,
    )
    add_text(s, 830, 592, 366, 44, "提醒：若数据含 `'\\r'`，读入后顺手 `pop_back()`！", size=16.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 19)


# =====================================================================
# Slide 20: 例题一 · 完整代码 (2/2)  [右栏双卡]
# =====================================================================
def slide_20_p1308_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题一 · 完整代码 (2/2)", "P1308：循环 `find` 与为何步进 `pos + 1`")

    add_code_box(
        s, 64, 148, 720, P1308_CODE[17:],
        title="P1308.cpp  (2/2)", hl_lines=[2, 3, 5, 6, 8],
        size_px=18.5, line_h_px=28.0, head_h=34, pad_y=12, start_ln=18, title_size=16.0, h=500,
    )

    add_card(s, 810, 148, 406, 286, title="为什么必须写 `pos + 1`？", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=21.5)
    add_text(s, 834, 204, 358, 26, "反例：`\"to to\"`（补完空格后）：", size=18.0, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 834, 260, ["␣", "t", "o", "␣", "t", "o", "␣"],
        cell_w=44, cell_h=44, gap=6,
        indices=["0", "1", "2", "3", "4", "5", "6"],
        tones=["mint", "sky", "sky", "amber", "violet", "violet", "mint"], size=18.5, index_size=16,
    )
    _bullets(
        s, 834, 322, 358, 100,
        [
            "第 2 次必须从 `pos + 1` 起找，才能命中共享中间空格的 **`pos = 3`**！",
            "误写 `pos + w.size()` 会直接漏掉！",
        ],
        size=17.5, space_after=8, line_spacing=1.34,
    )

    add_card(s, 810, 452, 406, 196, title="边界核对 & 复杂度", tone="mint", radius=14, accent_top=T.TONES["mint"]["strong"], title_size=20)
    add_table(
        s, 830, 500, 366, 94,
        ["轮次", "find 起点", "命中 pos", "cnt"],
        [
            ["1", "0", "0", "1"],
            ["2", "1", "3", "2"],
        ],
        col_widths=[72, 106, 114, 74],
        aligns=[PP_ALIGN.CENTER] * 4,
        col_code=[True] * 4,
        header_size=16.5,
        cell_size=16.5,
    )
    add_chip(s, 830, 602, 366, 36, "时间 O(|S|)  ·  空间 O(|S|)  ·  无则输出 -1", tone="white", size=16.0)
    _ftr(s, 20)


# =====================================================================
# Slide 21: 进制的本质
# =====================================================================
def slide_21_base_concept(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 进制的本质", "所有进制都在做同一件事：按「位权」展开求和")

    add_table(
        s, 64, 150, T.CONTENT_W, 262,
        ["进制", "可用数字字符", "示例", "按位权展开公式（结果全为十进制）"],
        [
            ["十进制 (B=10)", "0 ~ 9", "2026", "2×10^{3} + 0×10^{2} + 2×10^{1} + 6×10^{0} = 2026"],
            ["二进制 (B=2)", "0, 1", "(1011)_{2}", "1×2^{3} + 0×2^{2} + 1×2^{1} + 1×2^{0} = 11"],
            ["八进制 (B=8)", "0 ~ 7", "(57)_{8}", "5×8^{1} + 7×8^{0} = 47"],
            ["十六进制 (B=16)", "0~9, A~F", "(2F)_{16}", "2×16^{1} + 15×16^{0} = 47"],
        ],
        col_widths=[206, 174, 168, 604],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "amber", "violet"],
        col_code=[False, True, False, False],
        header_size=19.5,
        cell_size=18.5,
    )

    add_card(s, 64, 438, T.CONTENT_W, 208, title="超过 9 怎么办？用大写字母 `'A'..'F'` 接着数！（十六进制）", tone="white", accent_top=T.PRIMARY, title_size=22)
    add_array_strip(
        s, 0, 528, ["10", "11", "12", "13", "14", "15"],
        cell_w=126, cell_h=58, gap=20,
        indices=["'A'", "'B'", "'C'", "'D'", "'E'", "'F'"],
        tones=["sky", "sky", "violet", "violet", "mint", "mint"], size=24, index_size=17,
        center_in=(64, T.CONTENT_W),
    )
    add_text(
        s, 88, 602, 1104, 30,
        "推广到 36 进制也完全一样：`'0'..'9'` 表示 `0..9`，`'A'..'Z'` 表示 `10..35`（`c - 'A' + 10`）。",
        size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER,
    )
    _ftr(s, 21)


# =====================================================================
# Slide 22: 0 ~ 15 常用进制速查对照表
# =====================================================================
def slide_22_base_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 进制的本质", "`0 ~ 15` 常用进制速查对照表（建议熟背）")

    # 左右各 8 行对照表，对称充实
    left_rows = [
        [str(i), f"{i:04b}", f"{i:o}", f"{i:X}"]
        for i in range(8)
    ]
    right_rows = [
        [str(i), f"{i:04b}", f"{i:o}", f"{i:X}"]
        for i in range(8, 16)
    ]
    add_table(
        s, 64, 150, 560, 392,
        ["十进制", "二进制 (4 位)", "八进制", "十六进制"],
        left_rows,
        col_widths=[120, 180, 125, 135],
        aligns=[PP_ALIGN.CENTER] * 4,
        col_code=[True, True, True, True],
        header_size=18.5,
        cell_size=18.5,
    )
    add_table(
        s, 656, 150, 560, 392,
        ["十进制", "二进制 (4 位)", "八进制", "十六进制"],
        right_rows,
        col_widths=[120, 180, 125, 135],
        aligns=[PP_ALIGN.CENTER] * 4,
        col_code=[True, True, True, True],
        header_size=18.5,
        cell_size=18.5,
    )

    add_callout(
        s, 64, 564, T.CONTENT_W, 84,
        "规律一眼看穿：`8 = 2^{3}`（每 **3** 位二进制 = **1** 位八进制）  ·  `16 = 2^{4}`（每 **4** 位二进制 = **1** 位十六进制）\n"
        "下一页用 `(10110110)_{2}` 彩色分组色块手推演示「一秒心算」技巧！",
        tone="sky", size=19.5,
    )
    _ftr(s, 22)


# =====================================================================
# Slide 23 [NEW]: 二 / 八 / 十六进制分组秒换手推演示
# =====================================================================
def slide_23_group_convert(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 进制速算", "二 / 八 / 十六进制：分组秒换手推演示")

    # 上卡：2 → 8（每 3 位一组，高位补 0）
    add_card(s, 64, 148, T.CONTENT_W, 198, title="方法 A：二进制 → 八进制（右起每 3 位一组，不足 3 位左侧补 `0` · 位权 `4-2-1`）", tone="white", accent_top=T.TONES["amber"]["strong"], title_size=21.0)
    # 箭头先画
    add_arrow(s, 540, 268, 610, 268, T.TONES["amber"]["strong"], 3.0)
    add_arrow(s, 938, 268, 1004, 268, T.TONES["amber"]["strong"], 3.0)
    # 原串 8 位 + 左侧补 0 = 9 位（3 组×3）
    oct_chars = ["0", "1", "0", "1", "1", "0", "1", "1", "0"]
    oct_tones = ["amber", "amber", "amber", "sky", "sky", "sky", "mint", "mint", "mint"]
    oct_idx = ["补0", "2", "1", "4", "2", "1", "4", "2", "1"]
    add_array_strip(
        s, 90, 240, oct_chars,
        cell_w=42, cell_h=54, gap=7,
        indices=oct_idx, tones=oct_tones, size=22.0, index_size=16.0,
    )
    add_text(s, 90, 304, 434, 28, "← 分成 3 组：`010` | `110` | `110`（高位补 `0`）", size=17.0, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 622, 240, ["2", "6", "6"],
        cell_w=92, cell_h=54, gap=14,
        indices=["0+2+0", "4+2+0", "4+2+0"],
        tones=["amber", "sky", "mint"], size=26.0, index_size=16.0,
    )
    add_flow_node(s, 1016, 224, 174, 86, "(266)_{8}", "一秒得出", tone="amber", title_size=26.0, sub_size=16.5)

    # 下卡：2 → 16（每 4 位一组）
    add_card(s, 64, 368, T.CONTENT_W, 198, title="方法 B：二进制 → 十六进制（右起每 4 位一组 · 位权 `8-4-2-1`）", tone="white", accent_top=T.PRIMARY, title_size=21.0)
    add_arrow(s, 540, 488, 610, 488, T.PRIMARY, 3.0)
    add_arrow(s, 938, 488, 1004, 488, T.PRIMARY, 3.0)
    hex_chars = ["1", "0", "1", "1", "0", "1", "1", "0"]
    hex_tones = ["pink", "pink", "pink", "pink", "violet", "violet", "violet", "violet"]
    hex_idx = ["8", "4", "2", "1", "8", "4", "2", "1"]
    add_array_strip(
        s, 114, 460, hex_chars,
        cell_w=44, cell_h=54, gap=8,
        indices=hex_idx, tones=hex_tones, size=22.0, index_size=16.0,
    )
    add_text(s, 114, 524, 408, 28, "← 分成 2 组：`1011` | `0110`", size=17.0, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 644, 460, ["B", "6"],
        cell_w=124, cell_h=54, gap=22,
        indices=["8+2+1=11", "4+2=6"],
        tones=["pink", "violet"], size=26.0, index_size=16.0,
    )
    add_flow_node(s, 1016, 444, 174, 86, "(B6)_{16}", "一秒得出", tone="sky", title_size=26.0, sub_size=16.5)

    add_callout(
        s, 64, 586, T.CONTENT_W, 66,
        "反向拆开同样秒换：`(2F)_{16}` → `0010 | 1111` → `(101111)_{2}`；仅**非 2 的幂**进制（如 7→13）才需十进制桥梁！",
        tone="mint", size=19.0,
    )
    _ftr(s, 23)


# =====================================================================
# Slide 24: 任意 B 进制 → 十进制
# =====================================================================
def slide_24_to_dec(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 进制转换（一）", "任意 B 进制 → 十进制：秦九韶「乘基加位」")

    add_card(s, 64, 150, 574, 496, title="手推例子：把 `(2F)_{16}` 转成十进制", tone="white", accent_top=T.PRIMARY, title_size=22.5)
    add_text(s, 88, 206, 526, 28, "初始 `x = 0`，每读一位就做 `x = x * a + val`：", size=19.5, color=T.TEXT_SUB)
    add_table(
        s, 88, 248, 526, 202,
        ["步骤", "字符", "数值", "`x = x * 16 + val`"],
        [
            ["初始", "-", "-", "x = 0"],
            ["第 1 位", "'2'", "2", "0 × 16 + 2 = 2"],
            ["第 2 位", "'F'", "15", "2 × 16 + 15 = 47"],
        ],
        col_widths=[106, 86, 86, 248],
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["slate", "sky", "mint"],
        col_code=[False, True, True, True],
        header_size=19.0,
        cell_size=18.5,
    )
    add_text(s, 88, 474, 526, 28, "快速验算二进制 `(1011)_{2}`：", size=19.5, color=T.TEXT, bold=True)
    add_array_strip(
        s, 0, 536, ["0→1", "1→2", "2→5", "5→11"],
        cell_w=114, cell_h=56, gap=14,
        indices=["读 '1'", "读 '0'", "读 '1'", "读 '1'"],
        tones=["sky", "slate", "sky", "mint"], size=20, index_size=16,
        center_in=(64, 574),
    )

    add_card(s, 666, 150, 550, 496, title="核心模板（无需 `pow()`！）", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22.5)
    add_code_box(
        s, 688, 208, 506,
        [
            "long long x = 0;",
            "int len = s.size();",
            "for (int i = 0; i < len; i++)",
            "{",
            "    int val = toVal(s[i]);",
            "    x = x * a + val;",
            "}",
        ],
        title="base_to_dec.cpp", hl_lines=[6],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, title_size=16.0, h=262,
    )
    add_callout(
        s, 688, 494, 506, 128,
        "为什么**禁用 `pow(a, k)`**？\n"
        "`pow` 返回 `double` 浮点数，大数会产生精度误差（如 `99.99999` 强转变成 `99`）！\n"
        "整数「乘基加位」既精确又是 `O(|s|)`。",
        tone="pink", size=18.5,
    )
    _ftr(s, 24)


# =====================================================================
# Slide 25: 十进制 → 任意 B 进制
# =====================================================================
def slide_25_from_dec(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 进制转换（二）", "十进制 → 任意 B 进制：除基取余，倒序输出")

    add_card(s, 64, 150, 574, 496, title="短除法手推：十进制 `47` 转 16 / 2 进制", tone="white", accent_top=T.PRIMARY, title_size=22.5)
    add_table(
        s, 88, 208, 526, 154,
        ["被除数 x", "商 x / 16", "余数 x % 16", "对应字符"],
        [
            ["47", "2", "15", "'F'（最低位）"],
            ["2", "0", "2", "'2'（最高位）"],
        ],
        col_widths=[116, 114, 148, 148],
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["sky", "mint"],
        col_code=[True, True, True, False],
        header_size=18.5,
        cell_size=18.5,
    )
    add_text(s, 88, 378, 526, 30, "余数顺序 `\"F2\"` → 反转得到 **`(2F)_{16}`**！", size=20.0, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 88, 430, 526, 28, "转 2 进制（不断除以 2，记录余数）：", size=19.5, color=T.TEXT, bold=True)
    add_array_strip(
        s, 0, 494, ["1", "1", "1", "1", "0", "1"],
        cell_w=68, cell_h=52, gap=12,
        indices=["47%2", "23%2", "11%2", "5%2", "2%2", "1%2"],
        tones=["sky", "sky", "sky", "sky", "violet", "mint"], size=22, index_size=16,
        center_in=(64, 574),
    )
    add_text(s, 88, 566, 526, 62, "从右往左倒序拼接：**`(101111)_{2}`**\n验算：`32 + 8 + 4 + 2 + 1 = 47`", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.42)

    add_card(s, 666, 150, 550, 496, title="通用模板（别忘了特判 `0`！）", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22.5)
    add_code_box(
        s, 688, 208, 506,
        [
            "if (x == 0)",
            "    ans = \"0\";",
            "while (x > 0)",
            "{",
            "    ans += toChar(x % b);",
            "    x /= b;",
            "}",
            "reverse(ans.begin(), ans.end());",
        ],
        title="dec_to_base.cpp", hl_lines=[1, 2, 5, 8],
        size_px=18.2, line_h_px=27.5, head_h=36, pad_y=12, title_size=16.0, h=280,
    )
    add_callout(
        s, 688, 510, 506, 112,
        "必考大坑：若 `x == 0`，`while` 会直接跳过！\n"
        "漏掉特判将输出**空串**导致 WA。",
        tone="pink", size=19.5,
    )
    _ftr(s, 25)


# =====================================================================
# Slide 26: 字符与数值互转万能小函数
# =====================================================================
def slide_26_helpers(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 代码拆解", "字符与数值互转万能小函数（2~36 进制）")

    add_card(s, 64, 150, 560, 382, title="字符 → 数值：`toVal(char c)`", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_code_box(
        s, 86, 208, 516,
        [
            "int toVal(char c)",
            "{",
            "    if (c >= '0' && c <= '9')",
            "        return c - '0';",
            "    return c - 'A' + 10;",
            "}",
        ],
        title="to_val.cpp", hl_lines=[4, 5],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=14, title_size=16.0, h=242,
    )
    add_text(s, 88, 464, 512, 52, "`'0'..'9'` → `0..9`；`'A'..'Z'` → `10..35`。", size=20.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)

    add_card(s, 656, 150, 560, 382, title="数值 → 字符：`toChar(int v)`", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_code_box(
        s, 678, 208, 516,
        [
            "char toChar(int v)",
            "{",
            "    if (v < 10)",
            "        return char('0' + v);",
            "    return char('A' + v - 10);",
            "}",
        ],
        title="to_char.cpp", hl_lines=[4, 5],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=14, title_size=16.0, h=242,
    )
    add_text(s, 680, 464, 512, 52, "若题目要求输出**小写** `a..f`，把 `'A'` 改为 `'a'`。", size=20.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 556, T.CONTENT_W, 92,
        "大小写混合输入怎么办？在 `toVal` 中补一行：\n"
        "`if (c >= 'a' && c <= 'z') return c - 'a' + 10;`  →  一口气通吃 **2~36 进制**！",
        tone="sky", size=20.0,
    )
    _ftr(s, 26)


# =====================================================================
# Slide 27: 任意 A 进制 → 任意 B 进制桥梁流程图  [补充高精度预告]
# =====================================================================
def slide_27_bridge(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 通用思路", "任意 A 进制 → 任意 B 进制：十进制当桥梁")

    add_arrow(s, 398, 236, 468, 236, T.PRIMARY, 3.4)
    add_arrow(s, 812, 236, 882, 236, T.PRIMARY, 3.4)
    add_flow_node(s, 64, 170, 326, 132, "A 进制串 `s`", "如 `(101111)_{2}`", tone="pink", title_size=24, sub_size=18.5)
    add_text(s, 386, 194, 92, 30, "乘基加位", size=17.0, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 476, 170, 328, 132, "十进制整数 `x`", "`long long x = 47`", tone="sky", title_size=24, sub_size=18.5)
    add_text(s, 800, 194, 92, 30, "除基取余", size=17.0, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 890, 170, 326, 132, "B 进制串 `ans`", "如 `(2F)_{16}`", tone="mint", title_size=24, sub_size=18.5)

    add_card(s, 64, 330, T.CONTENT_W, 186, title="完整演练：`(101111)_{2}` → `(2F)_{16}`", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=23)
    _bullets(
        s, 92, 386, 1096, 118,
        [
            "**第 1 步（2 → 10）**：`(((((1×2 + 0)×2 + 1)×2 + 1)×2 + 1)×2 + 1) = 47`",
            "**第 2 步（10 → 16）**：`47 % 16 = 15 ('F')`，`2 % 16 = 2 ('2')`，倒序反转得 **`\"2F\"`**",
        ],
        size=20.0, space_after=16, line_spacing=1.42,
    )

    add_callout(
        s, 64, 536, T.CONTENT_W, 112,
        "防溢出铁律：桥梁整数 `x` 一律开 **`long long`**（上限约 `9×10^{18}`，仅 19 位十进制 / 63 位二进制）。\n"
        "**超 `long long` 位数怎么办？**（如 100 位二进制转十进制）任何内置整数类型都会溢出 →\n"
        "需要**第 4 讲《高精度》**用大整数数组模拟「乘基加位」与「除基取余」！",
        tone="amber", size=18.5,
    )
    _ftr(s, 27)


# =====================================================================
# Slide 28: 例题二 · 题面：洛谷 P1143《进制转换》
# =====================================================================
def slide_28_p1143_problem(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题二 · 题面", "洛谷 P1143 · 进制转换")

    add_card(s, 64, 150, 616, 496, title="题目描述", tone="white", accent_top=T.PRIMARY, title_size=23)
    _bullets(
        s, 88, 210, 568, 240,
        [
            "第 1 行：原进制 `A`（`2 ≤ A ≤ 16`）。",
            "第 2 行：`A` 进制整数 `s`（字母均为**大写** `'A'..'F'`）。",
            "第 3 行：目标进制 `B`（`2 ≤ B ≤ 16`）。",
            "输出转换后的 **`B` 进制**表示（字母用大写）。",
        ],
        size=20.0, space_after=14, line_spacing=1.42,
    )
    add_callout(
        s, 88, 470, 568, 64,
        "数据范围：转换后的数值在 `int` 范围内",
        tone="amber", size=20.0,
    )
    add_text(
        s, 88, 554, 568, 70,
        "思考 1 分钟：\n输入 `\"0\"` 时，你的短除法循环会输出什么？",
        size=20.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.44,
    )

    add_card(s, 708, 150, 508, 232, title="官方样例", tone="mint", radius=14, title_size=22)
    add_text(s, 732, 206, 460, 100, "输入：`16`、`FF`、`2`（三行）", size=20.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 732, 318, 320, 44, "输出：`11111111`", tone="white", size=19.0)

    add_card(s, 708, 408, 508, 238, title="手推验证：`(FF)_{16}` → `(11111111)_{2}`", tone="sky", radius=14, title_size=21.5)
    _bullets(
        s, 732, 466, 460, 162,
        [
            "第 1 步：`x = 15 × 16 + 15 = 255`",
            "第 2 步：`255 = 2^{8} - 1`，8 次取余全是 `1`",
            "第 3 步：倒序输出 **`11111111`**（正确）",
        ],
        size=19.5, space_after=12, line_spacing=1.40,
    )
    _ftr(s, 28)


# =====================================================================
# Slide 29: 例题二 · 完整代码 (1/2)  [右栏双卡]
# =====================================================================
def slide_29_p1143_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题二 · 完整代码 (1/2)", "P1143：`toVal` 与 `toChar` 互转函数")

    add_code_box(
        s, 64, 148, 720, P1143_CODE[:15],
        title="P1143.cpp  (1/2)", hl_lines=[6, 7, 8, 12, 13, 14],
        size_px=18.5, line_h_px=28.0, head_h=34, pad_y=12, start_ln=1, title_size=16.0, h=500,
    )

    add_card(s, 810, 148, 406, 272, title="逐行要点解析", tone="white", accent_top=T.PRIMARY, title_size=22)
    _bullets(
        s, 834, 204, 358, 202,
        [
            "第 3 行：`ll` 防中间乘法爆 `int`。",
            "第 4–9 行：`toVal` 映射字符到 `0..15`。",
            "第 10–15 行：`toChar` 反向还原（`char` 强转避免输出 ASCII 数字）。",
        ],
        size=19.0, space_after=12, line_spacing=1.38,
    )
    add_card(s, 810, 438, 406, 210, title="互转映射快照（函数间不空行）", tone="sky", radius=14, accent_top=T.TONES["sky"]["strong"], title_size=19.5)
    add_table(
        s, 830, 488, 366, 142,
        ["字符 c", "toVal(c)", "toChar(v)"],
        [
            ["'0' ~ '9'", "0 ~ 9", "'0' + v"],
            ["'A'", "10", "'A' + 0"],
            ["'F'", "15", "'A' + 5"],
        ],
        col_widths=[122, 114, 130],
        aligns=[PP_ALIGN.CENTER] * 3,
        col_code=[True] * 3,
        header_size=17.0,
        cell_size=16.5,
    )
    _ftr(s, 29)


# =====================================================================
# Slide 30: 例题二 · 完整代码 (2/2)  [右栏双卡]
# =====================================================================
def slide_30_p1143_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题二 · 完整代码 (2/2)", "P1143：主函数两阶段转换与特判 0")

    add_code_box(
        s, 64, 148, 720, P1143_CODE[15:],
        title="P1143.cpp  (2/2)", hl_lines=[6, 9, 10, 11, 14, 17],
        size_px=17.5, line_h_px=23.2, head_h=34, pad_y=10, start_ln=16, title_size=16.0, h=516,
    )

    add_card(s, 810, 148, 406, 286, title="主函数三段逻辑", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22)
    _bullets(
        s, 834, 204, 358, 218,
        [
            "**阶段 1（A → 10）**：`x = x * a + toVal(s[i])`。",
            "**特判 0**：`if (x == 0) ans = \"0\";` 防止跳过循环输出空串。",
            "**阶段 2（10 → B）**：短除拼串，最后 `reverse` 反转。",
        ],
        size=19.0, space_after=13, line_spacing=1.38,
    )

    add_card(s, 810, 452, 406, 212, title="状态快照（16, \"FF\", 2）", tone="mint", radius=14, accent_top=T.TONES["mint"]["strong"], title_size=20)
    add_table(
        s, 830, 500, 366, 98,
        ["阶段", "关键变量状态"],
        [
            ["A → 10", "x: 0 → 15 → 255"],
            ["10 → B", "ans: \"11111111\""],
        ],
        col_widths=[108, 258],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[False, True],
        header_size=17.0,
        cell_size=16.5,
    )
    add_chip(s, 830, 610, 366, 38, "时间 O(|s| + log_{B}(x))  ·  空间 O(log_{B}(x))", tone="white", size=16.0)
    _ftr(s, 30)


# =====================================================================
# Slide 31: 避坑清单 (1/2)  [错误写法 / 正确写法 / 原因与自检]
# =====================================================================
def slide_31_pitfalls1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑清单 (1/2)", "字符串题三大高频失分点")

    cw, ch, gap = 366, 418, 27
    _pitfall_card(
        s, 64, 148, cw, ch, "01", "`cin` 与 `getline` 混用",
        "错误写法（读出空串错位）",
        ["cin >> n;", "getline(cin, s);"],
        "正确写法（先吞掉换行）",
        ["cin >> n;", "cin.ignore();  // 吞 '\\n'", "getline(cin, s);"],
        "原因：`cin >> n` 把 `'\\n'` 留在缓冲区。\n自检：含空格整行读入前先吞回车（遇 `'\\r'` 再 `pop_back`）。",
        "pink",
    )
    _pitfall_card(
        s, 64 + cw + gap, 148, cw, ch, "02", "`s.size() - 1` 下溢",
        "错误写法（空串变极大正数）",
        ["for (int i = 0;", "     i < s.size() - 1; i++)"],
        "正确写法（先转有符号 int）",
        ["int len = s.size();", "for (int i = 0;", "     i < len - 1; i++)"],
        "原因：`size()` 返回无符号 `size_t`，`0 - 1` 下溢。\n自检：做减法或比较前一律先存 `int len`。",
        "amber",
    )
    _pitfall_card(
        s, 64 + 2 * (cw + gap), 148, cw, ch, "03", "`substr` 第二参数坑",
        "错误写法（误当闭区间 [l, r]）",
        ["// 想取 s[2..4]", "s.substr(2, 4);"],
        "正确写法（第 2 参数是长度）",
        ["// 取长度 r - l + 1", "s.substr(l, r - l + 1);"],
        "原因：第 2 参数是**长度**而非终点下标。\n自检：默念 `substr(起点, 长度)`。",
        "violet",
    )

    add_callout(
        s, 64, 584, T.CONTENT_W, 66,
        "提交前自检：含空格用 `getline` 了吗？`size()` 转 `int` 了吗？`substr` 传的是长度吗？",
        tone="sky", size=20.0,
    )
    _ftr(s, 31)


# =====================================================================
# Slide 32: 避坑清单 (2/2)  [错误写法 / 正确写法 / 原因与自检]
# =====================================================================
def slide_32_pitfalls2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑清单 (2/2)", "进制转换题三大高频失分点")

    cw, ch, gap = 366, 418, 27
    _pitfall_card(
        s, 64, 148, cw, ch, "04", "禁用 `pow()` 算位权",
        "错误写法（浮点误差少 1）",
        ["x += (s[i] - '0')", "     * pow(a, len-1-i);"],
        "正确写法（整数乘基加位）",
        ["for (int i = 0; i < len; i++)", "    x = x * a + toVal(s[i]);"],
        "原因：`pow()` 返回 `double`，强转截断小数。\n自检：进制转十进制永远用整数秦九韶。",
        "pink",
    )
    _pitfall_card(
        s, 64 + cw + gap, 148, cw, ch, "05", "漏判 `0` 与忘反转",
        "错误写法（测 0 输出空串）",
        ["while (x > 0)", "    ans += toChar(x % b);", "cout << ans;  // 倒了!"],
        "正确写法（特判 0 + reverse）",
        ["if (x == 0) ans = \"0\";", "while (x > 0) ...", "reverse(ans.begin(),ans.end());"],
        "原因：`while` 跳过 `0` 且余数从**最低位**起。\n自检：必测样例 `\"0\"` 和非对称数 `\"12\"`。",
        "sky",
    )
    _pitfall_card(
        s, 64 + 2 * (cw + gap), 148, cw, ch, "06", "中间变量爆 `int`",
        "错误写法（转换中途变负）",
        ["int x = 0;", "x = x * a + val;"],
        "正确写法（桥梁开 long long）",
        ["long long x = 0;", "x = x * a + val;"],
        "原因：中间值超 `2×10^{9}` 溢出（超 `10^{18}` 上高精度）。\n自检：十进制桥梁变量默认写 `ll`。",
        "mint",
    )

    add_callout(
        s, 64, 584, T.CONTENT_W, 66,
        "提交前自检：用 `long long` 了吗？测过输入 `\"0\"` 了吗？余数字符串 `reverse` 了吗？",
        tone="amber", size=20.0,
    )
    _ftr(s, 32)


# =====================================================================
# Slide 33: 本讲核心复盘 & 课后阶梯刷题清单
# =====================================================================
def slide_33_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 总结与练习", "本讲核心复盘 & 课后阶梯刷题清单")

    add_card(s, 64, 154, 560, 404, title="一定要带走的 3 件事", tone="white", accent_left=T.PRIMARY, title_size=23)
    takeaways = [
        ("01", "字符就是整数", "牢记 `'0'`/`'A'`/`'a'`/`' '` 四个锚点，用 `cnt[26]` 实现 `O(n)` 统计。", "sky"),
        ("02", "读入与匹配防坑", "避开 `strlen` 变 `O(n^{2})`；`cin` 混 `getline` 先 `ignore()`；整词补 `' '`。", "mint"),
        ("03", "进制互转双步曲", "2/8/16 分组秒换；一般 A → 10 → B（超 `long long` 上第 4 讲高精度）。", "violet"),
    ]
    for idx, (num, tit, desc, tone) in enumerate(takeaways):
        yy = 212 + idx * 114
        rh = add_badge_title_row(s, 90, yy, 508, num, tit, tone=tone, r=19, num_size=17, title_size=22)
        add_text(s, 142, yy + rh + 6, 456, 54, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.34)

    add_card(s, 656, 154, 560, 404, title="课后阶梯刷题（洛谷）", tone="white", accent_left=T.TONES["amber"]["strong"], title_size=23)
    add_table(
        s, 680, 214, 512, 316,
        ["题号", "题目名称", "阶梯 / 重点"],
        [
            ["P1914", "小书童-凯撒密码", "入门 · 字符圆环取模"],
            ["P5015", "标题统计", "入门 · 整行读入过滤"],
            ["P1308", "统计单词数", "例题一 · 补空格匹配"],
            ["P1143", "进制转换", "例题二 · A → B 进制"],
        ],
        col_widths=[108, 192, 212],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
        header_size=19.0,
        cell_size=18.5,
    )

    add_callout(
        s, 64, 582, T.CONTENT_W, 70,
        "下一讲预告 · 第 3 讲《位运算与二进制思维》：六大位运算 · `lowbit` 与异或性质 · 二进制子集枚举",
        tone="sky", size=20.0,
    )
    _ftr(s, 33)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    slide_01_cover(prs)
    slide_02_roadmap(prs)
    slide_03_ascii(prs)
    slide_04_char_ops(prs)
    slide_05_caesar_idea(prs)
    slide_06_caesar_code(prs)
    slide_07_bucket_idea(prs)
    slide_08_bucket_code(prs)
    slide_09_char_vs_string(prs)
    slide_10_char_pitfalls(prs)
    slide_11_string_ops1(prs)
    slide_12_string_ops2(prs)
    slide_13_cin_getline(prs)
    slide_14_fix_getline(prs)
    slide_15_lower_pal(prs)
    slide_16_extract_num(prs)
    slide_17_p1308_problem(prs)
    slide_18_p1308_idea(prs)
    slide_19_p1308_code1(prs)
    slide_20_p1308_code2(prs)
    slide_21_base_concept(prs)
    slide_22_base_table(prs)
    slide_23_group_convert(prs)
    slide_24_to_dec(prs)
    slide_25_from_dec(prs)
    slide_26_helpers(prs)
    slide_27_bridge(prs)
    slide_28_p1143_problem(prs)
    slide_29_p1143_code1(prs)
    slide_30_p1143_code2(prs)
    slide_31_pitfalls1(prs)
    slide_32_pitfalls2(prs)
    slide_33_summary(prs)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
