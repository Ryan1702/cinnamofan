"""生成 Pre-02 讲 PPTX：分支判断、布尔逻辑与边界思维（CinnamoFan 天空浅蓝白主题，42 页原生矢量版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    _set_line_spacing,
    _set_round_radius,
    _set_run_font,
    _strip_shadow,
    add_arrow,
    add_badge_num,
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
    add_mixed_runs,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 42
LABEL = "CinnamoFan · C++ 算法竞赛课程 · Pre-02 讲"
OUT_PATH = os.path.join(
    ROOT, "docs", "teaching", "courseware", "Pre-02-分支判断、布尔逻辑与边界思维.pptx"
)
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

HDR_KICK = 18
HDR_TIT = 38
FTR_SZ = 15
CB_HEAD = 36
CB_PAD = 12
CB_TIT = 15.5

# =====================================================================
# 完整可编译 C++17 示例程序（严格遵循 CPP_STYLE_SPEC.md）
# Allman 大括号、4 空格缩进、Vim = 空格、函数间零空行、显式 return 0;
# =====================================================================
ASCII_CHECK_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    char ch;",
    "    cin >> ch;",
    "    if ('0' <= ch && ch <= '9')",
    "        cout << \"Digit: \" << (ch - '0') << '\\n';",
    "    else if ('a' <= ch && ch <= 'z')",
    "        cout << \"Lower\" << '\\n';",
    "    else if ('A' <= ch && ch <= 'Z')",
    "        cout << \"Upper\" << '\\n';",
    "    else",
    "        cout << \"Other\" << '\\n';",
    "    return 0;",
    "}",
]

SHORT_CIRCUIT_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int a, b;",
    "    cin >> a >> b;",
    "    if (b != 0 && a / b > 2)",
    "        cout << \"YES\" << '\\n';",
    "    else",
    "        cout << \"NO\" << '\\n';",
    "    return 0;",
    "}",
]

COMPOUND_CHECK_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    bool ok = (n >= 10 && n <= 99);",
    "    bool odd = (n % 2 != 0);",
    "    if (ok && odd)",
    "        cout << \"YES\" << '\\n';",
    "    else",
    "        cout << \"NO\" << '\\n';",
    "    return 0;",
    "}",
]

TERNARY_SORT3_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll a, b, c;",
    "    cin >> a >> b >> c;",
    "    ll mn = min(a, min(b, c));",
    "    ll mx = max(a, max(b, c));",
    "    ll mid = (a + b + c) - mn - mx;",
    "    cout << mn << ' ' << mid << ' ' << mx << '\\n';",
    "    return 0;",
    "}",
]

FLOAT_EQ_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    double a = 0.1 + 0.2;",
    "    double b = 0.3;",
    "    const double EPS = 1e-9;",
    "    if (fabs(a - b) < EPS)",
    "        cout << \"Equal\" << '\\n';",
    "    else",
    "        cout << \"Not equal\" << '\\n';",
    "    return 0;",
    "}",
]

LEAP_YEAR_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int y;",
    "    cin >> y;",
    "    if (y % 400 == 0)",
    "        cout << \"YES\" << '\\n';",
    "    else if (y % 100 == 0)",
    "        cout << \"NO\" << '\\n';",
    "    else if (y % 4 == 0)",
    "        cout << \"YES\" << '\\n';",
    "    else",
    "        cout << \"NO\" << '\\n';",
    "    return 0;",
    "}",
]

TIERED_WATER_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll w, cost = 0;",
    "    cin >> w;",
    "    if (w <= 15)",
    "        cost = w * 2;",
    "    else if (w <= 25)",
    "        cost = 15 * 2 + (w - 15) * 3;",
    "    else",
    "        cost = 15 * 2 + 10 * 3 + (w - 25) * 5;",
    "    cout << cost << '\\n';",
    "    return 0;",
    "}",
]

TRIANGLE_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll a, b, c;",
    "    cin >> a >> b >> c;",
    "    if (a > b)",
    "        swap(a, b);",
    "    if (b > c)",
    "        swap(b, c);",
    "    if (a > b)",
    "        swap(a, b);",
    "    if (a <= 0 || a + b <= c)",
    "        cout << \"Not triangle\" << '\\n';",
    "    else",
    "    {",
    "        ll lhs = a * a + b * b, rhs = c * c;",
    "        if (lhs == rhs)",
    "            cout << \"Right\" << '\\n';",
    "        else if (lhs > rhs)",
    "            cout << \"Acute\" << '\\n';",
    "        else",
    "            cout << \"Obtuse\" << '\\n';",
    "        if (a == b || b == c)",
    "            cout << \"Isosceles\" << '\\n';",
    "        if (a == b && b == c)",
    "            cout << \"Equilateral\" << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

MONTH_DAYS_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "bool isLeap(int y)",
    "{",
    "    return (y % 400 == 0) || (y % 4 == 0 && y % 100 != 0);",
    "}",
    "int main()",
    "{",
    "    int y, m, days = 0;",
    "    cin >> y >> m;",
    "    switch (m)",
    "    {",
    "        case 1: case 3: case 5: case 7:",
    "        case 8: case 10: case 12:",
    "            days = 31; break;",
    "        case 4: case 6: case 9: case 11:",
    "            days = 30; break;",
    "        case 2:",
    "            days = isLeap(y) ? 29 : 28;",
    "            break;",
    "        default:",
    "            days = -1;",
    "            break;",
    "    }",
    "    if (days == -1)",
    "        cout << \"Invalid\" << '\\n';",
    "    else",
    "        cout << days << '\\n';",
    "    return 0;",
    "}",
]

# =====================================================================
# 本讲专用原生矢量辅助组件
# =====================================================================


def _new_content(prs, page_no: int, kicker: str, title: str):
    s = add_blank_slide(prs)
    add_header(s, kicker, title, kicker_size=HDR_KICK, title_size=HDR_TIT)
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SZ)
    return s


def _add_diamond(slide, cx: float, cy: float, w: float, h: float, text: str, tone="sky", size=17.5):
    tn = T.TONES[tone]
    shp = slide.shapes.add_shape(
        MSO_SHAPE.DIAMOND, T.px(cx - w / 2), T.px(cy - h / 2), T.px(w), T.px(h)
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = T.rgb(tn["fill"])
    shp.line.color.rgb = T.rgb(tn["strong"])
    shp.line.width = T.px(2.0)
    _strip_shadow(shp)
    tf = shp.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    _set_line_spacing(p, 1.0)
    add_mixed_runs(p, text, size_px=size, color=tn["text"], bold=True)
    return shp


def _pill_label(slide, cx: float, cy: float, w: float, h: float, text: str, tone="white", size=16, bold=True):
    tn = T.TONES[tone]
    shp = add_rect(
        slide, cx - w / 2, cy - h / 2, w, h,
        fill=tn["fill"], border=tn["border"], border_w=1.2, radius=h / 2,
    )
    tf = shp.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = T.px(4)
    tf.margin_right = T.px(4)
    tf.margin_top = tf.margin_bottom = T.px(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    _set_line_spacing(p, 1.0)
    add_mixed_runs(p, text, size_px=size, color=tn["text"], bold=bold)
    return shp


def _pitfall_card(slide, x: float, y: float, w: float, h: float, num: str, title: str, cols, tone="pink"):
    """四栏结构化避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(slide, x, y, w, h, accent_left=T.TONES[tone]["strong"], radius=14)
    add_badge_title_row(
        slide, x + 22, y + 12, w - 40, num, title,
        tone=tone, r=16, num_size=16, title_size=21.5,
    )
    col_defs = [
        ("触发原因", "slate"),
        ("错误写法", "pink"),
        ("正确写法", "mint"),
        ("自检口诀", "amber"),
    ]
    inner_x = x + 22
    inner_w = w - 42
    gap = 12
    cw = (inner_w - gap * 3) / 4.0
    band_y = y + 58
    band_h = h - 72
    for i, ((cname, ctone), body) in enumerate(zip(col_defs, cols)):
        cx = inner_x + i * (cw + gap)
        tn = T.TONES[ctone]
        add_rect(slide, cx, band_y, cw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        # 列头色带（底部直角补齐）
        add_rect(slide, cx + 1, band_y + 1, cw - 2, 29, fill=tn["border"], border=None, radius=9)
        add_rect(slide, cx + 1, band_y + 20, cw - 2, 11, fill=tn["border"], border=None)
        add_text(
            slide, cx + 8, band_y + 2, cw - 16, 27, cname,
            size=16, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            slide, cx + 12, band_y + 38, cw - 24, band_h - 46, body,
            size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            line_spacing=1.26, code_color=tn["text"],
        )


def _draw_code_plus_cards(slide, code_lines, title, hl_lines, start_ln, top_title, top_items, bot_title, bot_items,
                          code_w=690, size_px=17.5, line_h_px=27.0, top_tone="sky", bot_tone="mint",
                          callout_text=None, callout_tone="amber", top_h=None):
    code_x = 64
    code_y = 142
    box_h = add_code_box(
        slide, code_x, code_y, code_w, code_lines,
        title=title, hl_lines=hl_lines, size_px=size_px, line_h_px=line_h_px,
        head_h=CB_HEAD, pad_y=CB_PAD, show_ln=True, start_ln=start_ln, title_size=CB_TIT,
    )
    rx = code_x + code_w + 20
    rw = 1216 - rx
    total_rh = max(box_h, 456)
    if callout_text:
        total_rh = min(total_rh, 446)
        cy = code_y + max(box_h, 446) + 14
        if cy + 56 <= 662:
            add_callout(slide, 64, cy, 1152, 54, callout_text, tone=callout_tone, size=18.5)
    else:
        total_rh = 508
    th = top_h if top_h is not None else int(total_rh * 0.52)
    bh = total_rh - th - 16
    add_card(slide, rx, code_y, rw, th, accent_top=T.TONES[top_tone]["strong"], radius=14)
    add_text(slide, rx + 20, code_y + 14, rw - 40, 28, top_title, size=20.0, color=T.TONES[top_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(slide, rx + 20, code_y + 48, rw - 38, th - 58, top_items, size=17.0, bullet_color=T.TONES[top_tone]["strong"], space_after=6, line_spacing=1.24)

    by = code_y + th + 16
    add_card(slide, rx, by, rw, bh, accent_top=T.TONES[bot_tone]["strong"], radius=14)
    add_text(slide, rx + 20, by + 14, rw - 40, 28, bot_title, size=20.0, color=T.TONES[bot_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(slide, rx + 20, by + 48, rw - 38, bh - 58, bot_items, size=17.0, bullet_color=T.TONES[bot_tone]["strong"], space_after=6, line_spacing=1.24)


# =====================================================================
# 幻灯片构造（01 – 42）
# =====================================================================


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    # 浅色背景装饰圆（底层）
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    # 顶部双色细条
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)
    # 统一 Logo 与左上角标
    s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · Pre-02 讲", tone="sky", size=17)
    # 主标题 + 英文副标 + 短横条 + 简介 + 3 胶囊 + 脚标
    add_text(
        s, 72, 220, 640, 134, "分支判断、布尔逻辑\n与边界思维",
        size=54, color=T.TEXT, bold=True, line_spacing=1.18,
    )
    add_text(
        s, 72, 376, 620, 34, "Branching, Boolean Logic & Edge Cases",
        size=20.5, color=T.PRIMARY, bold=False, latin_family=T.F_CODE, line_spacing=1.0,
    )
    add_rect(s, 72, 420, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 442, 620, 74, "从零掌握关系与逻辑运算、短路保护、数轴抽屉切分，\n再用 4 道完整 C++17 例题把边界思维练扎实。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.42,
    )
    add_chip(s, 72, 536, 152, 42, "短路求值", tone="sky", size=17)
    add_chip(s, 238, 536, 152, 42, "数轴抽屉", tone="mint", size=17)
    add_chip(s, 404, 536, 152, 42, "边界自测", tone="amber", size=17)
    add_text(
        s, 72, 640, 640, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )
    # 右侧预览卡（决策菱形 + 真假双支 + 边界胶囊）
    rx, ry, rw, rh = 736, 128, 480, 474
    add_card(s, rx, ry, rw, rh, accent_top=T.PRIMARY, radius=22, border_w=1.6)
    add_text(s, rx + 26, ry + 22, rw - 52, 30, "核心心法预览：一次判断流程", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 底层连线箭头
    cx = rx + rw / 2
    add_arrow(s, cx, ry + 114, cx, ry + 150, color=T.PRIMARY, width_px=2.4)
    add_line(s, cx - 105, ry + 216, cx - 118, ry + 216, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_arrow(s, cx - 118, ry + 216, cx - 118, ry + 278, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_line(s, cx + 105, ry + 216, cx + 118, ry + 216, color=T.TONES["pink"]["strong"], width_px=2.4)
    add_arrow(s, cx + 118, ry + 216, cx + 118, ry + 278, color=T.TONES["pink"]["strong"], width_px=2.4)
    # 前景节点
    add_flow_node(s, cx - 96, ry + 66, 192, 48, "输入数据 x", tone="slate", title_size=18)
    _add_diamond(s, cx, ry + 216, 210, 118, "条件 cond ?", tone="sky", size=18)
    _pill_label(s, cx - 118, ry + 247, 74, 28, "true", tone="mint", size=16)
    _pill_label(s, cx + 118, ry + 247, 74, 28, "false", tone="pink", size=16)
    add_flow_node(s, cx - 196, ry + 282, 156, 56, "执行分支 A", tone="mint", title_size=18)
    add_flow_node(s, cx + 40, ry + 282, 156, 56, "执行分支 B", tone="pink", title_size=18)
    # 底部 3 颗核心提示条
    add_rect(s, rx + 26, ry + 368, rw - 52, 78, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=12)
    add_text(s, rx + 40, ry + 378, rw - 80, 26, "不重不漏：每一类输入只进一个抽屉", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, rx + 40, ry + 410, rw - 80, 26, "边界先测：端点 / 零值 / 退化 / 防溢出", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)


def slide_02_map(prs):
    s = _new_content(prs, 2, "01 · 学习地图", "Pre-02 讲：让程序学会判断与防翻车")
    mods = [
        ("1", "关系与判等", "6 大关系运算符\n= 与 == 的本质区别\n连写不等式翻车轨迹", "sky", "P03–P06"),
        ("2", "逻辑与短路", "bool 非零即真\n真值表与德摩根律\n短路求值防除零 RE", "violet", "P07–P12"),
        ("3", "分支结构", "数轴抽屉切分区间\n悬挂 else 与 Allman\nswitch 穿透与三目", "mint", "P13–P19"),
        ("4", "误差与边界", "0.1 + 0.2 为何不准\nEPS 安全判等区间\n五类边界自测清单", "amber", "P20–P23"),
        ("5", "四大实战题", "闰年决策树 / 阶梯水费\n三角形排序与分类\nswitch 月份天数", "pink", "P24–P37"),
    ]
    x0, gap = 64, 16
    cw = (1152 - 4 * gap) / 5.0
    for i, (num, title, desc, tone, pages) in enumerate(mods):
        cx = x0 + i * (cw + gap)
        add_card(s, cx, 152, cw, 248, accent_top=T.TONES[tone]["strong"], radius=14)
        add_badge_num(s, cx + cw / 2, 198, num, tone=tone, r=20, size=18)
        add_text(s, cx + 10, 226, cw - 20, 32, title, size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx + 12, 264, cw - 24, 82, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34)
        add_chip(s, cx + (cw - 118) / 2, 358, 118, 30, pages, tone=tone, size=16)

    # 下方左右双卡：学完目标 + 避坑路线
    add_card(s, 64, 424, 566, 156, accent_left=T.PRIMARY, radius=14)
    add_text(s, 90, 440, 514, 30, "本讲学完你将掌握", size=22, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 90, 478, 514, 90, [
        "把中文题目条件**精确翻译**成无歧义的布尔表达式。",
        "用**数轴抽屉**设计互斥完备的 `if / else if / else`。",
        "提交前主动构造**边界用例**，稳拿容易丢的 10–20% 分数。",
    ], size=17.5, space_after=6, line_spacing=1.28)

    add_card(s, 650, 424, 566, 156, accent_left=T.TONES["pink"]["strong"], radius=14)
    add_text(s, 676, 440, 514, 30, "配套巩固与验收模块", size=22, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 676, 478, 514, 90, [
        "**四栏避坑卡**（P38–P39）：一眼识别 4 大高频丢分坑。",
        "**随堂快测**（P40）：4 道预测输出题，现场检验直觉。",
        "**总结衔接**（P41–P42）：自检清单并平滑过渡至 Pre-03。",
    ], size=17.5, bullet_color=T.TONES["pink"]["strong"], space_after=6, line_spacing=1.28)

    add_callout(s, 64, 598, 1152, 56, "核心理念：写分支不难，难的是**条件不重不漏**、**求值不翻车**、**边界全测到**！", tone="sky", size=20)


def slide_03_rel_ops(prs):
    s = _new_content(prs, 3, "02 · 关系运算", "让程序“做判断”：从生活条件到关系式")
    add_text(s, 64, 144, 1152, 32, "程序每秒能做上亿次比较，但前提是我们先用 **6 个关系运算符** 把条件说清楚：", size=20, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    headers = ["运算符", "数学含义", "C++ 示例", "判断结果", "初学者易错提醒"]
    rows = [
        ["==", "等于", "x == 5", "相等得 true (1)，否则 false (0)", "必须是双等号，单等号是赋值"],
        ["!=", "不等于", "x != 0", "不相等得 true (1)", "感叹号在前，中间不能加空格"],
        ["< / <=", "小于 / 小于等于", "score <= 100", "左边更小或相等为 true", "尖角朝左，= 永远写在右边"],
        ["> / >=", "大于 / 大于等于", "age >= 18", "左边更大或相等为 true", "没有 => 或 =< 这种写法"],
    ]
    add_table(
        s, 64, 190, 1152, 266, headers, rows,
        col_widths=[140, 188, 196, 300, 328],
        header_size=19, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, True, False, False],
    )

    # 下方流程示意图：输入 -> 比较 -> bool -> 分支
    add_card(s, 64, 476, 1152, 108, tone="white", radius=14)
    add_arrow(s, 294, 530, 356, 530, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 586, 530, 648, 530, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 878, 530, 940, 530, color=T.PRIMARY, width_px=2.6)
    add_flow_node(s, 96, 498, 198, 64, "生活条件", "满 18 岁", tone="slate", title_size=18.5, sub_size=16)
    add_flow_node(s, 358, 498, 228, 64, "关系表达式", "age >= 18", tone="sky", title_size=18.5, sub_size=16)
    add_flow_node(s, 650, 498, 228, 64, "布尔结果", "true (1) / false (0)", tone="amber", title_size=18.5, sub_size=16)
    add_flow_node(s, 942, 498, 240, 64, "决定执行路径", "进入 if 或 else", tone="mint", title_size=18.5, sub_size=16)

    add_callout(s, 64, 600, 1152, 54, "关系表达式**一定会产出数值**：真对应 `1`，假对应 `0`（记住这点就能看懂下一坑！）", tone="amber", size=19)


def slide_04_assign_vs_eq(prs):
    s = _new_content(prs, 4, "02 · 关系运算", "赋值 = 与判等 ==：最容易混淆的一对")
    # 左卡：赋值 =
    add_card(s, 64, 148, 562, 344, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_badge_title_row(s, 88, 168, 514, "1", "单个 = ：赋值（把右值放进盒子里）", tone="pink", r=17, num_size=16, title_size=21)
    # 图示：盒子覆盖
    add_rect(s, 112, 232, 128, 72, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["strong"], border_w=1.8, radius=12)
    add_text(s, 112, 206, 128, 24, "变量 x 原值", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 112, 238, 128, 60, "3", size=30, color=T.TONES["slate"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_arrow(s, 250, 268, 356, 268, color=T.TONES["pink"]["strong"], width_px=2.8)
    _pill_label(s, 303, 244, 88, 28, "x = 0", tone="pink", size=16)
    add_rect(s, 366, 232, 128, 72, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=12)
    add_text(s, 366, 206, 128, 24, "变量 x 新值", size=16, color=T.TONES["pink"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 366, 238, 128, 60, "0", size=30, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 502, 242, 108, 52, "已被\n覆盖！", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.2)

    add_rect(s, 88, 330, 514, 140, fill=T.CODE_BG, border=T.CODE_BORDER, border_w=1.2, radius=12)
    add_text(s, 108, 344, 474, 34, "`if (x = 0)`  →  先把 `0` 塞给 `x`！", size=18.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 108, 382, 474, 34, "表达式本身的结果就是新值 `0`（假）", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 108, 420, 474, 34, "结果：原本 `x == 0` 也不进 `if`，反而进 `else`！", size=17, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右卡：判等 ==
    add_card(s, 654, 148, 562, 344, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_badge_title_row(s, 678, 168, 514, "2", "双个 == ：判等（只看值，绝不改值）", tone="mint", r=17, num_size=16, title_size=21)
    # 图示：天平对比
    add_rect(s, 702, 232, 128, 72, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=12)
    add_text(s, 702, 206, 128, 24, "变量 x 不变", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 702, 238, 128, 60, "0", size=30, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    _pill_label(s, 892, 268, 86, 36, "==", tone="mint", size=22)
    add_rect(s, 956, 232, 128, 72, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=12)
    add_text(s, 956, 206, 128, 24, "目标常量", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 956, 238, 128, 60, "0", size=30, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 1094, 242, 106, 52, "结果\ntrue", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18)

    add_rect(s, 678, 330, 514, 140, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=12)
    add_text(s, 698, 344, 474, 34, "`if (x == 0)`  →  只比较 `x` 与 `0` 是否相等", size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 698, 382, 474, 34, "如果 `x` 原本是 `0`，结果是 `true (1)`", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 698, 420, 474, 34, "如果 `x` 原本是 `3`，结果是 `false (0)` 且仍是 `3`", size=17, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方编译器抓虫提醒条 + 表格
    add_card(s, 64, 510, 1152, 76, tone="white", radius=14)
    add_text(s, 90, 522, 1100, 52, "实用习惯：编译时加上 **`-Wall`** 警告选项！如果误写 `if (x = 5)`，编译器会立刻提示：**suggest parentheses around assignment used as truth value**。", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25)

    add_callout(s, 64, 600, 1152, 54, "读代码口诀：**看到单个 `=` 读“变成”，看到双个 `==` 读“等于”**！", tone="sky", size=20)


def slide_05_chained_ineq(prs):
    s = _new_content(prs, 5, "02 · 关系运算", "连写不等式为什么会翻车？")
    # 上卡：错误求值轨迹图
    add_card(s, 64, 144, 1152, 232, accent_left=T.TONES["pink"]["strong"], radius=14)
    add_chip(s, 90, 162, 168, 32, "错误写法演示", tone="pink", size=16)
    add_text(s, 276, 162, 910, 32, "假设 **`x = 20`**（明显不在 1 到 10 之间），看看 `1 <= x <= 10` 怎么算：", size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 连线底层
    add_arrow(s, 362, 274, 434, 274, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_arrow(s, 720, 274, 792, 274, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_arrow(s, 1020, 274, 1068, 274, color=T.TONES["pink"]["strong"], width_px=2.6)

    # 步骤 1: 左结合
    add_rect(s, 94, 224, 268, 100, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=14)
    add_text(s, 108, 236, 240, 26, "第 1 步：从左到右结合", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 108, 268, 240, 44, "`(1 <= 20) <= 10`", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 步骤 2: 变成 1
    add_rect(s, 438, 224, 282, 100, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=2.0, radius=14)
    add_text(s, 452, 236, 254, 26, "第 2 步：`1 <= 20` 为真 → 1", size=16, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 452, 268, 254, 44, "`1 <= 10`", size=26, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 步骤 3: 恒真
    add_rect(s, 796, 224, 224, 100, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=14)
    add_text(s, 810, 236, 196, 26, "第 3 步：再比一次", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 810, 268, 196, 44, "`true (1)`", size=24, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_text(s, 1074, 234, 126, 80, "爆冷！\n永远为真", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
    add_text(s, 94, 336, 1094, 28, "其实无论 `x` 取多少，`(1 <= x)` 只会产出 `0` 或 `1`，而 **`0 <= 10` 和 `1 <= 10` 全部为真**！", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下卡：正确拆分图
    add_card(s, 64, 396, 1152, 188, accent_left=T.TONES["mint"]["strong"], radius=14)
    add_chip(s, 90, 414, 168, 32, "正确写法演示", tone="mint", size=16)
    add_text(s, 276, 414, 910, 32, "用逻辑“与” **`&&`** 把两段区间拆开判断，同样代入 **`x = 20`**：", size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_flow_node(s, 94, 466, 260, 74, "1 <= 20", "结果：true", tone="sky", title_size=21, sub_size=16.5)
    _pill_label(s, 396, 503, 62, 36, "&&", tone="mint", size=20)
    add_flow_node(s, 438, 466, 260, 74, "20 <= 10", "结果：false", tone="pink", title_size=21, sub_size=16.5)
    add_arrow(s, 710, 503, 790, 503, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 800, 466, 382, 74, "最终结果：false（正确！）", "两侧都为真才算在 [1, 10] 内", tone="mint", title_size=20.5, sub_size=16.5)

    add_callout(s, 64, 600, 1152, 54, "铁律：**C++ 没有连写不等式**！写范围一律拆成 `L <= x && x <= R`（开区间用 `<`）。", tone="mint", size=19.5)


def slide_06_ascii_clean(prs):
    s = _new_content(prs, 6, "02 · 关系运算", "字符也能比大小：ASCII 码序直觉")
    # 顶部 ASCII 数轴条
    add_card(s, 64, 144, 1152, 166, tone="white", radius=14)
    add_text(s, 90, 158, 1100, 28, "每个 `char` 底层都是一个整数编码，以下三段**各自连续且严格递增**（注意中间有符号间隙）：", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_line(s, 102, 234, 1170, 234, color=T.PRIMARY_LIGHT, width_px=3.0)
    add_arrow(s, 1146, 234, 1184, 234, color=T.PRIMARY, width_px=3.0)
    groups = [
        (116, 270, "'0' .. '9'", "编码 48 .. 57", "sky"),
        (466, 282, "'A' .. 'Z'", "编码 65 .. 90", "violet"),
        (828, 282, "'a' .. 'z'", "编码 97 .. 122", "mint"),
    ]
    for gx, gw, lab, sub, tone in groups:
        tn = T.TONES[tone]
        add_rect(s, gx, 206, gw, 56, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=12)
        add_text(s, gx + 10, 214, gw - 20, 40, lab, size=21, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, gx, 268, gw, 26, sub, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    _pill_label(s, 426, 234, 70, 28, "有间隙", tone="pink", size=16)
    _pill_label(s, 788, 234, 70, 28, "有间隙", tone="pink", size=16)

    # 下左：精简核心片段（非完整程序）
    add_card(s, 64, 330, 560, 250, accent_top=T.PRIMARY, radius=14)
    add_text(s, 88, 346, 512, 30, "常用字符范围判断写法（推荐）", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    snippet = [
        "if ('0' <= ch && ch <= '9')",
        "    cout << \"Digit\" << '\\n';",
        "else if ('a' <= ch && ch <= 'z')",
        "    cout << \"Lower\" << '\\n';",
        "else if ('A' <= ch && ch <= 'Z')",
        "    cout << \"Upper\" << '\\n';",
    ]
    add_code_box(s, 84, 386, 520, snippet, title="char_range.cpp", hl_lines=[1, 3, 5], size_px=17.5, line_h_px=24.0, head_h=30, pad_y=8, show_ln=False, title_size=15.5)

    # 下右：3 个高频提醒
    add_card(s, 644, 330, 572, 250, accent_top=T.TONES["amber"]["strong"], radius=14)
    add_text(s, 668, 346, 524, 30, "零基础最容易踩的 3 个字符坑", size=20.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 668, 386, 524, 178, [
        "**别死背 48 / 65 / 97**：直接写 `'0'`、`'A'`、`'a'`。",
        "**数字字符转整数**：`'7' - '0'` 得到整数 `7`。",
        "**`'A' <= ch && ch <= 'z'` 错**：中间夹 6 个标点！",
    ], size=18, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 600, 1152, 54, "判断字母务必写成 **`('A' <= ch && ch <= 'Z') || ('a' <= ch && ch <= 'z')`**，绝不要跨越间隙。", tone="mint", size=18.5)


def slide_07_bool(prs):
    s = _new_content(prs, 7, "03 · 布尔逻辑", "bool 类型：真假两值与“非零即真”")
    # 左侧：开关示意图（非零即真）
    add_card(s, 64, 148, 592, 434, accent_top=T.TONES["violet"]["strong"], radius=14)
    add_text(s, 90, 166, 540, 30, "C++ 怎么把任意数值看成“真”或“假”？", size=21.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 分流箭头
    add_arrow(s, 306, 266, 408, 266, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_arrow(s, 306, 368, 408, 368, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 306, 434, 408, 400, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 306, 500, 408, 430, color=T.TONES["mint"]["strong"], width_px=2.6)
    inputs = [
        ("0", 266, "pink"),
        ("1", 368, "mint"),
        ("-5", 434, "mint"),
        ("'a' (97)", 500, "mint"),
    ]
    for lab, cy, tone in inputs:
        add_flow_node(s, 96, cy - 26, 206, 52, lab, tone=tone, title_size=19)
    add_flow_node(s, 416, 232, 210, 68, "false (0)", "唯一判定为假", tone="pink", title_size=21, sub_size=16)
    add_flow_node(s, 416, 358, 210, 114, "true (1)", "负数也是真！\n非零即真", tone="mint", title_size=22, sub_size=16.5)
    add_text(s, 96, 310, 206, 26, "↓ 只要不是 0 ↓", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右侧：bool 变量声明表 + 常见缩写
    add_card(s, 676, 148, 540, 224, accent_top=T.PRIMARY, radius=14)
    add_text(s, 700, 166, 492, 30, "定义与输出规则", size=21.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 700, 206, 492, 154, [
        "`bool ok = true;` 占 1 字节，只存 `0` 或 `1`。",
        "`cout << (5 > 3)` 直接输出 **`1`**，不是文字 `true`。",
        "给 `bool` 赋 `-5` 时，存进去的是 **`1`**（真）。",
    ], size=18.5, space_after=10, line_spacing=1.34)

    add_card(s, 676, 390, 540, 192, accent_top=T.TONES["amber"]["strong"], radius=14)
    add_text(s, 700, 408, 492, 30, "竞赛常见简写（能看懂、会判断）", size=21, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 700, 448, 492, 118,
        ["简写", "等价写法"],
        [["if (x)", "if (x != 0)"], ["if (!x)", "if (x == 0)"]],
        col_widths=[180, 312], header_size=17.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER], col_code=[True, True],
    )

    add_callout(s, 64, 600, 1152, 54, "千万记住：**`-1` 在 C++ 里也是真（true）**！只有 `0`（和空字符 `'\\0'`）是假。", tone="pink", size=19.5)


def slide_08_truth_table(prs):
    s = _new_content(prs, 8, "03 · 布尔逻辑", "三大逻辑运算符：与、或、非真值表")
    headers = ["条件 A", "条件 B", "A && B（与）", "A || B（或）", "!A（非）"]
    rows = [
        ["false (0)", "false (0)", "false (0)", "false (0)", "true (1)"],
        ["false (0)", "true (1)", "false (0)", "true (1)", "true (1)"],
        ["true (1)", "false (0)", "false (0)", "true (1)", "false (0)"],
        ["true (1)", "true (1)", "true (1)", "true (1)", "false (0)"],
    ]
    add_table(
        s, 64, 146, 1152, 240, headers, rows,
        col_widths=[180, 180, 272, 272, 248],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER] * 5,
        col_code=[True] * 5,
    )

    # 下方三张电路直觉图卡
    cards = [
        ("&& 与（串联开关）", "两个开关都闭合才亮灯", "sky", "&&"),
        ("|| 或（并联开关）", "任意一个闭合就能亮灯", "mint", "||"),
        ("! 非（反相器）", "真变假、假变真", "pink", "!"),
    ]
    gap = 18
    cw = (1152 - 2 * gap) / 3.0
    for i, (title, sub, tone, sym) in enumerate(cards):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        add_card(s, cx, 404, cw, 180, accent_top=tn["strong"], radius=14)
        add_text(s, cx + 18, 420, cw - 36, 30, title, size=20.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        # 简易电路示意图（与标题留足间距）
        cy = 502
        add_line(s, cx + 30, cy, cx + cw - 30, cy, color=T.CARD_BORDER, width_px=2.4)
        if sym == "&&":
            add_rect(s, cx + 72, cy - 20, 86, 40, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=10)
            add_text(s, cx + 72, cy - 20, 86, 40, "A", size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            add_rect(s, cx + cw - 158, cy - 20, 86, 40, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=10)
            add_text(s, cx + cw - 158, cy - 20, 86, 40, "B", size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        elif sym == "||":
            add_rect(s, cx + 84, cy - 26, cw - 168, 52, fill=T.BG, border=tn["strong"], border_w=2.0, radius=10)
            add_rect(s, cx + cw / 2 - 46, cy - 40, 92, 28, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=8)
            add_text(s, cx + cw / 2 - 46, cy - 40, 92, 28, "A", size=17.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            add_rect(s, cx + cw / 2 - 46, cy + 12, 92, 28, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=8)
            add_text(s, cx + cw / 2 - 46, cy + 12, 92, 28, "B", size=17.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        else:
            add_circle(s, cx + cw / 2, cy, 24, fill=tn["fill"], border=tn["strong"], border_w=2.2)
            add_text(s, cx + cw / 2 - 24, cy - 24, 48, 48, "!A", size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx + 18, 550, cw - 36, 26, sub, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "口诀：**一假则假（`&&`），一真则真（`||`），真假互换（`!`）**。别少打一个 `&` 或 `|`！", tone="sky", size=19.5)


def slide_09_demorgan(prs):
    s = _new_content(prs, 9, "03 · 布尔逻辑", "德摩根律：把取反“推”进括号里")
    # 两条规则大卡
    rules = [
        (64, "sky", "!(A && B)", "!A || !B", "不是“既 A 又 B”", "等价于“非 A 或 非 B”", "只要**至少破掉一个**条件就成立"),
        (652, "violet", "!(A || B)", "!A && !B", "不是“A 或 B 任一”", "等价于“既非 A 且 非 B”", "必须**两个条件同时不满足**"),
    ]
    for rx, tone, lhs, rhs, sub1, sub2, tip in rules:
        tn = T.TONES[tone]
        add_card(s, rx, 148, 564, 248, accent_top=tn["strong"], radius=14)
        add_flow_node(s, rx + 28, 178, 210, 62, lhs, sub1, tone="pink", title_size=22, sub_size=16)
        _pill_label(s, rx + 282, 209, 68, 34, "等价", tone=tone, size=16)
        add_flow_node(s, rx + 326, 178, 210, 62, rhs, sub2, tone="mint", title_size=22, sub_size=16)
        # 4 种 (A, B) 组合真假条（100% 精确无歧义）
        add_rect(s, rx + 28, 260, 508, 72, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=12)
        combos = (
            [("T, T", False), ("T, F", True), ("F, T", True), ("F, F", True)]
            if tone == "sky"
            else [("T, T", False), ("T, F", False), ("F, T", False), ("F, F", True)]
        )
        add_text(s, rx + 40, 272, 108, 48, "(A, B)\n结果：", size=16, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18)
        for ci, (clab, is_true) in enumerate(combos):
            ct = "mint" if is_true else "pink"
            ctn = T.TONES[ct]
            bx = rx + 154 + ci * 92
            add_rect(s, bx, 272, 84, 48, fill=ctn["fill"], border=ctn["strong"], border_w=1.6, radius=9)
            add_text(s, bx, 275, 84, 20, clab, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            add_text(s, bx, 297, 84, 20, "√ 真" if is_true else "× 假", size=16, color=ctn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, rx + 28, 344, 508, 34, tip, size=18, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方实战反演表
    headers = ["原条件（想取反）", "直接套 ! 写法", "德摩根化简后（更直观）"]
    rows = [
        ["x 在 [1, 10] 内", "!(1 <= x && x <= 10)", "x < 1 || x > 10"],
        ["是零或负数", "!(x == 0 || x < 0)", "x > 0（等价 x != 0 && x >= 0）"],
        ["能被 2 且 3 整除", "!(x % 2 == 0 && x % 3 == 0)", "x % 2 != 0 || x % 3 != 0"],
    ]
    add_table(
        s, 64, 416, 1152, 168, headers, rows,
        col_widths=[280, 420, 452], header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[False, True, True],
    )
    add_callout(s, 64, 600, 1152, 54, "记忆口诀：**拆括号，逐项反，中间 `&&` 与 `||` 互换**！（越界判断 `x < L || x > R` 每天必用）", tone="amber", size=19)


def slide_10_short_circuit_clean(prs):
    s = _new_content(prs, 10, "03 · 布尔逻辑", "短路求值：从左到右“够用就停”")
    # 顶部核心图示：b != 0 && a / b > 2 短路保护链
    add_card(s, 64, 146, 1152, 258, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_text(s, 90, 162, 1100, 28, "护盾机制：`b != 0 && a / b > 2` —— 当 **`b = 0`** 时，右半边**根本不会被执行**！", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 底层连线箭头
    add_arrow(s, 232, 266, 304, 266, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 558, 266, 690, 266, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_line(s, 430, 306, 430, 356, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_arrow(s, 430, 356, 690, 356, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_arrow(s, 934, 266, 1004, 266, color=T.PRIMARY, width_px=2.6)
    # 前景节点
    add_flow_node(s, 94, 232, 138, 68, "输入 b", "设 b = 0", tone="slate", title_size=18.5, sub_size=16)
    add_flow_node(s, 306, 226, 252, 80, "第 1 关：b != 0", "0 != 0 → false", tone="sky", title_size=19, sub_size=16.5)
    _pill_label(s, 624, 266, 98, 30, "true 才进", tone="mint", size=16)
    add_flow_node(s, 692, 232, 242, 68, "第 2 关：a / b > 2", "此时 b 必不为 0", tone="mint", title_size=18, sub_size=16)
    add_flow_node(s, 1006, 232, 180, 68, "安全判断", "绝不除零 RE", tone="sky", title_size=18.5, sub_size=16)
    _pill_label(s, 560, 356, 180, 30, "false 直接跳过", tone="pink", size=16)
    add_flow_node(s, 692, 330, 494, 52, "直接返回 false（跳过 a / b，不崩！）", tone="pink", title_size=17.5)

    # 下方双卡：左右对比 + || 短路
    add_card(s, 64, 422, 562, 160, accent_left=T.TONES["pink"]["strong"], radius=14)
    add_text(s, 90, 438, 512, 30, "反例：顺序写反照样崩！", size=20.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 90, 476, 512, 92, [
        "`a / b > 2 && b != 0`：先算除零，当场 **RE**！",
        "数组越界同理：先写 **`i >= 0 && a[i] == 1`**。",
    ], size=18, bullet_color=T.TONES["pink"]["strong"], space_after=8, line_spacing=1.34)

    add_card(s, 654, 422, 562, 160, accent_left=T.PRIMARY, radius=14)
    add_text(s, 680, 438, 512, 30, "`||` 也有短路：左真直接停！", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 680, 476, 512, 92, [
        "`b == 0 || a / b <= 2`：`b == 0` 为真立刻结束。",
        "左假时才计算右半边，同样起到**防除零保护**。",
    ], size=18, space_after=8, line_spacing=1.34)

    add_callout(s, 64, 600, 1152, 54, "黄金法则：**“保命检查放左边，危险操作放右边”**（除零、取模零、下标越界都靠它！）", tone="mint", size=19.5)


def slide_11_precedence(prs):
    s = _new_content(prs, 11, "03 · 布尔逻辑", "运算符优先级与“加括号保平安”")
    headers = ["优先级", "运算符", "记忆类别", "常见例子"]
    rows = [
        ["1（最高）", "( )、!", "括号与取反", "!(a == b)"],
        ["2", "*、/、%  高于  +、-", "算术运算", "a + b * c"],
        ["3", "<、<=、>、>=  高于  ==、!=", "关系比较", "x + 1 <= n"],
        ["4", "&&  高于  ||", "逻辑运算（与先或后）", "a || b && c"],
        ["5（最低）", "=、+=、-=", "赋值运算", "ok = x > 0"],
    ]
    add_table(
        s, 64, 146, 1152, 268, headers, rows,
        col_widths=[148, 340, 294, 370],
        header_size=19, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[False, True, False, True],
    )

    # 下方左右对比卡
    add_card(s, 64, 434, 562, 148, accent_left=T.TONES["pink"]["strong"], radius=14)
    add_text(s, 90, 448, 512, 30, "容易看走眼的默认结合", size=20.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 90, 486, 512, 84, [
        "`A || B && C` 实际等于 **`A || (B && C)`**。",
        "`!x == 0` 实际等于 **`(!x) == 0`**，不是 `!(x == 0)`！",
    ], size=17.5, bullet_color=T.TONES["pink"]["strong"], space_after=8, line_spacing=1.32)

    add_card(s, 654, 434, 562, 148, accent_left=T.TONES["mint"]["strong"], radius=14)
    add_text(s, 680, 448, 512, 30, "考场零成本保险写法", size=20.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 680, 486, 512, 84, [
        "`(A || B) && C`：想先算哪块就老老实实**加括号**。",
        "括号不会拖慢程序运行速度，却能救命防 WA！",
    ], size=17.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.32)

    add_callout(s, 64, 600, 1152, 54, "只要表达式同时出现 **`&&` 和 `||`**（或 `!` 配 `==`），**一律加括号**，自己与队友都秒懂。", tone="sky", size=19)


def slide_12_compound(prs):
    s = _new_content(prs, 12, "03 · 布尔逻辑", "复合条件翻译实战：自然语言到代码")
    add_code_box(
        s, 64, 146, 610, COMPOUND_CHECK_CODE,
        title="compound_check.cpp", hl_lines=[7, 8, 9],
        size_px=17.5, line_h_px=27.5, head_h=CB_HEAD, pad_y=CB_PAD, show_ln=True, title_size=CB_TIT,
    )
    rx = 694
    rw = 522
    add_card(s, rx, 146, rw, 232, accent_top=T.PRIMARY, radius=14)
    add_text(s, rx + 22, 162, rw - 44, 30, "拆成有名字的 bool 变量", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, rx + 22, 200, rw - 44, 164, [
        "第 7 行：`ok` 表示“是不是两位正整数”。",
        "第 8 行：`odd` 表示“是不是奇数”。",
        "第 9 行：`if (ok && odd)` 一眼读懂题意！",
        "**长条件拆两步**，调试时能分别打印核对。",
    ], size=17.5, space_after=8, line_spacing=1.32)

    add_card(s, rx, 396, rw, 194, accent_top=T.TONES["amber"]["strong"], radius=14)
    add_text(s, rx + 22, 412, rw - 44, 30, "负数取模小坑：n % 2 != 0", size=20.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, rx + 22, 450, rw - 44, 128, [
        "在 C++ 中 **`(-3) % 2 == -1`**，不是 `1`！",
        "判奇数永远写 **`n % 2 != 0`**，别写 `n % 2 == 1`。",
        "本题 `ok` 已限制 `n >= 10`，养成习惯更稳。",
    ], size=17.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.30)

    add_callout(s, 64, 606, 1152, 50, "样例核对：`15 → YES`｜`16 → NO`｜`9 → NO`｜`-15 → NO`｜`100 → NO`", tone="mint", size=18.5)


def slide_13_branch_overview(prs):
    s = _new_content(prs, 13, "04 · 分支结构", "分支结构全景：程序的三条岔路口")
    cols = [
        ("1", "单分支 if", "sky", "满足就多做一步"),
        ("2", "双分支 if / else", "mint", "二选一，必走其一"),
        ("3", "多分支 else if", "violet", "按顺序进第一个抽屉"),
    ]
    gap = 20
    cw = (1152 - 2 * gap) / 3.0
    for i, (num, title, tone, note) in enumerate(cols):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        mid = cx + cw / 2
        add_card(s, cx, 146, cw, 434, accent_top=tn["strong"], radius=14)
        add_badge_title_row(s, cx + 22, 166, cw - 44, num, title, tone=tone, r=16, num_size=16, title_size=21)
        if i == 0:
            add_arrow(s, mid, 286, mid, 336, color=T.TONES["mint"]["strong"], width_px=2.4)
            add_arrow(s, mid, 386, mid, 444, color=T.PRIMARY, width_px=2.4)
            add_line(s, mid + 92, 250, mid + 126, 250, color=T.TONES["pink"]["strong"], width_px=2.2)
            add_line(s, mid + 126, 250, mid + 126, 468, color=T.TONES["pink"]["strong"], width_px=2.2)
            add_arrow(s, mid + 126, 468, mid + 78, 468, color=T.TONES["pink"]["strong"], width_px=2.2)
            _add_diamond(s, mid, 250, 184, 72, "条件 ?", tone="sky", size=17)
            _pill_label(s, mid, 308, 60, 24, "真", tone="mint", size=16)
            _pill_label(s, mid + 126, 356, 44, 26, "假", tone="pink", size=16)
            add_flow_node(s, mid - 86, 338, 172, 48, "执行语句 A", tone="mint", title_size=17.5)
            add_flow_node(s, mid - 76, 446, 152, 44, "继续往下", tone="slate", title_size=17)
        elif i == 1:
            add_line(s, mid - 82, 250, mid - 98, 250, color=T.TONES["mint"]["strong"], width_px=2.2)
            add_arrow(s, mid - 98, 250, mid - 98, 338, color=T.TONES["mint"]["strong"], width_px=2.2)
            add_line(s, mid + 82, 250, mid + 98, 250, color=T.TONES["pink"]["strong"], width_px=2.2)
            add_arrow(s, mid + 98, 250, mid + 98, 338, color=T.TONES["pink"]["strong"], width_px=2.2)
            add_line(s, mid - 98, 390, mid - 98, 468, color=T.PRIMARY_LIGHT, width_px=2.2)
            add_line(s, mid + 98, 390, mid + 98, 468, color=T.PRIMARY_LIGHT, width_px=2.2)
            add_arrow(s, mid - 98, 468, mid - 72, 468, color=T.PRIMARY_LIGHT, width_px=2.2)
            add_arrow(s, mid + 98, 468, mid + 72, 468, color=T.PRIMARY_LIGHT, width_px=2.2)
            _add_diamond(s, mid, 250, 168, 72, "条件 ?", tone="mint", size=17)
            _pill_label(s, mid - 98, 294, 46, 26, "真", tone="mint", size=16)
            _pill_label(s, mid + 98, 294, 46, 26, "假", tone="pink", size=16)
            add_flow_node(s, mid - 160, 340, 128, 50, "语句 A", tone="mint", title_size=17.5)
            add_flow_node(s, mid + 32, 340, 128, 50, "语句 B", tone="pink", title_size=17.5)
            add_flow_node(s, mid - 70, 446, 140, 44, "汇合继续", tone="slate", title_size=17)
        else:
            add_arrow(s, mid, 268, mid, 292, color=T.PRIMARY, width_px=2.2)
            add_arrow(s, mid, 340, mid, 364, color=T.PRIMARY, width_px=2.2)
            add_arrow(s, mid, 412, mid, 438, color=T.PRIMARY, width_px=2.2)
            add_flow_node(s, mid - 142, 220, 284, 48, "if (条件 1) → A", tone="sky", title_size=17.5)
            add_flow_node(s, mid - 142, 292, 284, 48, "else if (条件 2) → B", tone="violet", title_size=17.5)
            add_flow_node(s, mid - 142, 364, 284, 48, "else if (条件 3) → C", tone="amber", title_size=17.5)
            add_flow_node(s, mid - 142, 438, 284, 48, "else（兜底）→ D", tone="slate", title_size=17.5)
        add_text(s, cx + 20, 520, cw - 40, 40, note, size=18, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "关键区别：**连续写多个独立 `if`** 会全部检查一遍；**`if / else if / else`** 一旦命中就立刻跳出！", tone="amber", size=19)


def slide_14_drawer_axis(prs):
    s = _new_content(prs, 14, "04 · 分支结构", "数轴抽屉直觉：不重不漏切分区间")
    # 顶部数轴分段图：成绩 [0, 100]
    add_card(s, 64, 146, 1152, 228, accent_top=T.PRIMARY, radius=14)
    add_text(s, 90, 162, 1100, 28, "示例：把分数 `s` 在 `[0, 100]` 精准切进 4 个**互斥且完备**的抽屉：", size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 数轴基准 x=114..1166 -> 宽 1052，按 0..100 严格等比例！1 分 = 10.52 px
    ax0 = 114.0
    scale = 10.52
    drawers = [
        (0, 60, "D：不及格", "[0, 60)", "pink"),
        (60, 80, "C：良好", "[60, 80)", "amber"),
        (80, 90, "B：优良", "[80, 90)", "sky"),
        (90, 100, "A", "[90, 100]", "mint"),
    ]
    for lo, hi, lab, rng, tone in drawers:
        dx = ax0 + lo * scale
        dw = (hi - lo) * scale - 4
        tn = T.TONES[tone]
        add_rect(s, dx + 2, 212, dw, 66, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=10)
        add_text(s, dx + 6, 218, dw - 8, 30, lab, size=18, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, dx + 4, 248, dw - 4, 26, rng, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 刻度线与端点圆点
    add_line(s, ax0, 298, ax0 + 100 * scale, 298, color=T.TEXT_SUB, width_px=2.2)
    for tval in (0, 60, 80, 90, 100):
        tx = ax0 + tval * scale
        add_line(s, tx, 290, tx, 306, color=T.TEXT, width_px=2.0)
        add_circle(s, tx, 298, 5, fill=T.PRIMARY, border=T.WHITE, border_w=1.5)
        add_text(s, tx - 26, 310, 52, 26, str(tval), size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 90, 340, 1100, 26, "检查端点归属：**`60` 归 C**（不归 D），**`80` 归 B**，**`90` 归 A** —— 每个整数恰好只落进 1 个抽屉！", size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方左右对比：从高到低正确 vs 从低到高吞掉 95
    add_card(s, 64, 392, 562, 190, accent_left=T.TONES["mint"]["strong"], radius=14)
    add_text(s, 90, 406, 512, 28, "正确顺序：严格从高到低剥离", size=20, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    good_code = [
        "if (s >= 90) cout << 'A';",
        "else if (s >= 80) cout << 'B';",
        "else if (s >= 60) cout << 'C';",
        "else cout << 'D';",
    ]
    add_code_box(s, 88, 440, 516, good_code, title="good_order.cpp", hl_lines=[1, 2], size_px=17.5, line_h_px=24.0, head_h=28, pad_y=6, show_ln=False, title_size=15.5)

    add_card(s, 654, 392, 562, 190, accent_left=T.TONES["pink"]["strong"], radius=14)
    add_text(s, 680, 406, 512, 28, "翻车顺序：`s = 95` 被第一条吞掉！", size=20, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    bad_code = [
        "if (s >= 60) cout << 'C';  // 95 命中!",
        "else if (s >= 80) cout << 'B'; // 死代码",
        "else if (s >= 90) cout << 'A'; // 死代码",
        "else cout << 'D';",
    ]
    add_code_box(s, 678, 440, 516, bad_code, title="bad_order.cpp", hl_lines=[1], size_px=17.5, line_h_px=24.0, head_h=28, pad_y=6, show_ln=False, title_size=15.5)

    add_callout(s, 64, 600, 1152, 54, "写 `else if` 链的秘诀：**从窄到宽、从高到低**（或给每段写清完整区间），并重点测分界点！", tone="mint", size=19)


def slide_15_dangling_else(prs):
    s = _new_content(prs, 15, "04 · 分支结构", "悬挂 else：else 到底跟谁配对？")
    # 左卡：无花括号（缩进骗人！）
    add_card(s, 64, 148, 562, 434, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_chip(s, 88, 166, 204, 32, "危险：缩进欺骗人眼", tone="pink", size=16)
    dang = [
        "if (a > 0)",
        "    if (b > 0)",
        "        ans = 1;",
        "else          // 看着对齐外层!",
        "    ans = -1; // 实际归属内层!",
    ]
    add_code_box(s, 88, 212, 514, dang, title="dangling.cpp", hl_lines=[2, 4], size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10, show_ln=True, title_size=15.5)
    # 配对括号标注
    add_rect(s, 88, 424, 514, 136, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.2, radius=12)
    add_text(s, 108, 438, 474, 28, "编译器铁律：**`else` 只找最近未配对的 `if`！**", size=18.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 108, 474, 474, 72, "当 `a = -5, b = 10` 时：\n外层 `a > 0` 为假，整块内层被跳过，\n`ans` 根本**不会**被设成 `-1`！", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34)

    # 右卡：Allman 大括号彻底消除歧义
    add_card(s, 654, 148, 562, 434, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_chip(s, 678, 166, 232, 32, "安全：Allman 花括号锁定", tone="mint", size=16)
    safe = [
        "if (a > 0)",
        "{",
        "    if (b > 0)",
        "        ans = 1;",
        "}",
        "else",
        "    ans = -1; // 明确配对外层!",
    ]
    add_code_box(s, 678, 212, 514, safe, title="safe_allman.cpp", hl_lines=[2, 5, 6], size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10, show_ln=True, title_size=15.5)
    add_rect(s, 678, 476, 514, 84, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=12)
    add_text(s, 698, 488, 474, 60, "当 `a = -5, b = 10` 时：\n明确走进外层 `else`，得到 **`ans = -1`**，意图 100% 清晰！", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(s, 64, 600, 1152, 54, "代码规范：只要 **`if` 里还嵌套 `if / else`**，外层**必须加 Allman `{}`**，绝不靠缩进赌运气！", tone="sky", size=19)


def slide_16_switch_intro(prs):
    s = _new_content(prs, 16, "04 · 分支结构", "switch-case：等值分派的整齐清单")
    # 左：标准模板代码
    sw_code = [
        "switch (op)",
        "{",
        "    case '+':",
        "        cout << a + b << '\\n';",
        "        break;",
        "    case '-':",
        "        cout << a - b << '\\n';",
        "        break;",
        "    default:",
        "        cout << \"Unknown\" << '\\n';",
        "        break;",
        "}",
    ]
    add_code_box(s, 64, 146, 560, sw_code, title="switch_demo.cpp", hl_lines=[1, 3, 5, 9], size_px=17.5, line_h_px=27.5, head_h=CB_HEAD, pad_y=CB_PAD, show_ln=True, title_size=CB_TIT)

    # 右上：执行流程小图
    add_card(s, 644, 146, 572, 200, accent_top=T.PRIMARY, radius=14)
    add_text(s, 668, 160, 524, 28, "执行三步走（类似跳到指定楼层）", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_arrow(s, 812, 250, 838, 250, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, 1018, 250, 1044, 250, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 662, 212, 148, 76, "计算 op", "只算 1 次", tone="sky", title_size=18, sub_size=16)
    add_flow_node(s, 840, 212, 176, 76, "匹配 case", "未中走 default", tone="violet", title_size=18, sub_size=16)
    add_flow_node(s, 1046, 212, 152, 76, "遇 break", "立刻跳出", tone="mint", title_size=18, sub_size=16)
    add_text(s, 668, 302, 524, 28, "提示：`case` 后面只能跟**编译期整型/字符常量**，不能写区间！", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右下：能用 / 不能用对照表
    add_table(
        s, 644, 366, 572, 198,
        ["表达式类型", "能否用于 switch", "替代方案"],
        [
            ["int / ll / char", "√ 完全支持", "首选"],
            ["double / float", "× 报错", "用 if + fabs"],
            ["string", "× 报错", "用 if / else if"],
            ["区间 x > 10", "× 不支持", "用 else if 抽屉"],
        ],
        col_widths=[180, 192, 200],
        header_size=17.5, cell_size=17,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    add_callout(s, 64, 600, 1152, 54, "`switch` 擅长处理**有限个精确等值菜单/运算符/月份**；涉及大小比较或范围一律用 `if / else if`。", tone="sky", size=19)


def slide_17_switch_fallthrough(prs):
    s = _new_content(prs, 17, "04 · 分支结构", "漏写 break 会怎样？穿透过程图解")
    # 左卡：意外穿透翻车图
    add_card(s, 64, 146, 562, 436, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_chip(s, 88, 164, 238, 32, "翻车演示：假设 x = 2", tone="pink", size=16)
    # 垂直穿透链箭头
    cx_l = 345
    add_arrow(s, cx_l, 272, cx_l, 304, color=T.TEXT_MUTED, width_px=2.2)
    add_arrow(s, cx_l, 358, cx_l, 392, color=T.TONES["pink"]["strong"], width_px=2.8)
    add_arrow(s, cx_l, 446, cx_l, 480, color=T.TONES["pink"]["strong"], width_px=2.8)
    add_flow_node(s, 112, 218, 466, 54, "case 1: cout << 'A';  （跳过）", tone="slate", title_size=17.5)
    add_flow_node(s, 112, 304, 466, 54, "case 2: cout << 'B';  ← 入口！无 break", tone="pink", title_size=17.5)
    add_flow_node(s, 112, 392, 466, 54, "case 3: cout << 'C';  ← 被穿透执行！", tone="pink", title_size=17.5)
    add_flow_node(s, 112, 480, 466, 54, "default: cout << 'D'; ← 继续穿透！", tone="pink", title_size=17.5)
    add_text(s, 90, 544, 510, 26, "实际输出：**`BCD`**（不是预期的 `B`！）", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右卡：合理利用穿透（合并多个 case）
    add_card(s, 654, 146, 562, 436, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_chip(s, 678, 164, 266, 32, "正确玩法：故意合并同类项", tone="mint", size=16)
    merge_code = [
        "switch (day)",
        "{",
        "    case 1: case 2: case 3:",
        "    case 4: case 5:",
        "        cout << \"Workday\" << '\\n';",
        "        break;",
        "    case 6: case 7:",
        "        cout << \"Weekend\" << '\\n';",
        "        break;",
        "}",
    ]
    add_code_box(s, 678, 212, 514, merge_code, title="merge_case.cpp", hl_lines=[3, 4, 6, 7, 9], size_px=17.5, line_h_px=26.5, head_h=32, pad_y=10, show_ln=True, title_size=15.5)
    add_text(s, 678, 536, 514, 30, "同类分支共用同一段代码，末尾稳稳放一个 **`break;`**。", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "口诀：**`case` 是入口不是围墙，没有 `break` 就会一路向下“掉穿”！**（例题 4 会实战合并月份）", tone="amber", size=19)


def slide_18_ternary(prs):
    s = _new_content(prs, 18, "04 · 分支结构", "三目运算符与 min / max：化繁为简")
    # 顶部图示：cond ? A : B
    add_card(s, 64, 140, 1152, 116, accent_top=T.PRIMARY, radius=14)
    add_text(s, 90, 148, 1100, 24, "三目运算符 `条件 ? 表达式 A : 表达式 B` —— 把简单二选一赋值浓缩成清晰一行：", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_arrow(s, 366, 212, 466, 212, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_arrow(s, 728, 212, 828, 212, color=T.TONES["pink"]["strong"], width_px=2.4)
    add_flow_node(s, 98, 182, 266, 60, "cond（布尔条件）", "如 a > b", tone="sky", title_size=18, sub_size=16)
    _pill_label(s, 416, 212, 74, 28, "? 真", tone="mint", size=16)
    add_flow_node(s, 468, 182, 258, 60, "取值 A", "如 a", tone="mint", title_size=18, sub_size=16)
    _pill_label(s, 778, 212, 74, 28, ": 假", tone="pink", size=16)
    add_flow_node(s, 830, 182, 354, 60, "取值 B", "如 b（两侧类型须一致）", tone="pink", title_size=18, sub_size=16)

    # 下方左：完整程序三数排序（留足垂直呼吸空间），右：可读性提醒
    add_code_box(
        s, 64, 268, 668, TERNARY_SORT3_CODE,
        title="sort3_minmax.cpp", hl_lines=[8, 9, 10],
        size_px=17.5, line_h_px=21.6, head_h=28, pad_y=6, show_ln=True, title_size=CB_TIT,
    )
    add_card(s, 752, 268, 464, 320, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_text(s, 776, 286, 416, 30, "什么时候用 `min / max` 和 `?:`？", size=20.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 776, 326, 416, 244, [
        "求最值用 **`min` / `max`**，替代多层 `if`。",
        "中间值 = `a + b + c - mn - mx`（开 `ll`）。",
        "**别多层嵌套三目**：可读性暴跌，易错括号。",
        "C++17 可写 **`min({a, b, c})`** 一次比较。",
    ], size=17.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.34)

    add_callout(s, 64, 602, 1152, 52, "简洁不等于炫技：**一行的 `?:` 很优雅，三层嵌套的 `?:` 是调试噩梦**！", tone="amber", size=19)


def slide_19_branch_choose(prs):
    s = _new_content(prs, 19, "04 · 分支结构", "分支选型速查：什么时候用哪种写法")
    headers = ["写法", "最适合的场景", "典型例子", "核心注意"]
    rows = [
        ["if / else if / else", "区间范围、大小比较、复杂复合条件", "成绩分档、阶梯水费", "条件顺序要互斥，防高覆盖低"],
        ["switch-case", "有限个精确整数 / 字符等值分派", "月份天数、运算符菜单", "分支带 break，留 default"],
        ["三目运算符 ?:", "简单二选一赋值或直接输出", "isLeap(y) ? 29 : 28", "两侧类型一致，禁止多层嵌套"],
        ["min / max / swap", "求极值、钳制范围、两数排大小", "if (a > b) swap(a, b);", "比赛里少写重复 if，少犯低级错"],
    ]
    add_table(
        s, 64, 150, 1152, 316, headers, rows,
        col_widths=[236, 336, 286, 294],
        header_size=19, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, False, True, False],
    )

    add_card(s, 64, 486, 1152, 96, tone="white", radius=14)
    add_text(s, 92, 502, 1096, 64, "排错黄金顺序：先画**流程图 / 数轴** → 选**最朴素的分支** → 查 **`{}`、`break`、端点** → 再考虑 `?:` 或 `min / max`。", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "代码是写给人看的，**先写对、写清楚**，永远比“少写两行”更重要！", tone="sky", size=20)


def slide_20_float_why(prs):
    s = _new_content(prs, 20, "05 · 误差与边界", "浮点数为什么算不准？0.1 + 0.2 的真相")
    # 顶部对比卡片：十进制 vs 二进制
    add_card(s, 64, 146, 1152, 198, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_text(s, 90, 162, 1100, 28, "类比：十进制写不尽 `1 / 3 = 0.3333...`，**二进制也写不尽 `0.1` 和 `0.2`**！", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 90, 208, 520, 110, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.3, radius=12)
    add_text(s, 110, 222, 480, 28, "十进制里的无限循环小数", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 110, 258, 480, 42, "1 / 3 = 0.333333...（只能截断）", size=19, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_rect(s, 668, 208, 520, 110, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=12)
    add_text(s, 688, 222, 480, 28, "计算机二进制里的无限循环小数", size=18, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 688, 258, 480, 42, "0.1 = (0.0001100110011...)_{2}", size=19, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方可视化条：实际内存值偏差放大展示
    add_card(s, 64, 364, 1152, 218, accent_top=T.TONES["amber"]["strong"], radius=14)
    add_text(s, 90, 380, 1100, 28, "放大看 `double` 里的真实数值（精度截断到 53 位有效二进制位后）：", size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 两条等高对比条 + 末端放大红块
    add_text(s, 90, 434, 168, 42, "0.1 + 0.2", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_rect(s, 276, 434, 520, 42, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.6, radius=8)
    add_text(s, 288, 434, 496, 42, "0.3000000000000000", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_rect(s, 800, 434, 108, 42, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=8)
    add_text(s, 804, 434, 100, 42, "4", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 922, 434, 260, 42, "← 多出约 5.5 × 10^{-17}!", size=17.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_text(s, 90, 496, 168, 42, "0.3", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_rect(s, 276, 496, 520, 42, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.6, radius=8)
    add_text(s, 288, 496, 496, 42, "0.3000000000000000", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 816, 496, 360, 42, "直接比较 `(0.1 + 0.2 == 0.3)` → **false!**", size=18, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "结论：小数能**转成整数算**就转整数（比如元转角/分）；必须用 `double` 时，**绝对不能直接写 `==`**！", tone="pink", size=18.5)


def slide_21_float_eps_clean(prs):
    s = _new_content(prs, 21, "05 · 误差与边界", "浮点安全判等：引入极小误差容限")
    # 顶部数轴容限带图示
    add_card(s, 64, 146, 1152, 166, tone="white", radius=14)
    add_text(s, 90, 160, 1100, 26, "把“严格相等”放宽为“落入以 `b` 为中心、半宽 `EPS = 1e-9` 的安全带内”：", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_line(s, 116, 244, 1164, 244, color=T.TEXT_SUB, width_px=2.2)
    add_rect(s, 412, 218, 456, 52, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_circle(s, 640, 244, 7, fill=T.PRIMARY_DARK, border=T.WHITE, border_w=1.8)
    add_circle(s, 728, 244, 7, fill=T.TONES["mint"]["strong"], border=T.WHITE, border_w=1.8)
    add_circle(s, 980, 244, 7, fill=T.TONES["pink"]["strong"], border=T.WHITE, border_w=1.8)
    add_text(s, 360, 276, 108, 26, "b - EPS", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 610, 276, 60, 26, "b", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 812, 276, 108, 26, "b + EPS", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 668, 190, 124, 24, "落带内：相等 √", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 916, 208, 130, 24, "在带外：不等 ×", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方左右双卡：左安全写法表 + 右常用 EPS 经验值（保留完整 FLOAT_EQ_CODE 在单独编译区并展示核心行）
    add_card(s, 64, 330, 620, 250, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_text(s, 88, 344, 572, 28, "浮点安全比较标准模板（必背）", size=20.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 88, 382, 572, 180,
        ["想判断的关系", "安全写法（设 EPS = 1e-9）"],
        [
            ["a == b", "fabs(a - b) < EPS"],
            ["a < b", "a < b - EPS"],
            ["a <= b", "a < b + EPS"],
        ],
        col_widths=[190, 382], header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER], col_code=[True, True],
    )

    add_card(s, 704, 330, 512, 250, accent_top=T.PRIMARY, radius=14)
    add_text(s, 728, 344, 464, 28, "EPS 怎么选？注意用 fabs！", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 728, 386, 464, 178, [
        "**`fabs`** 专门求小数绝对值，别误用整数版 `abs`！",
        "一般题目选 **`1e-9`**（小数点后 9 位）稳妥可靠。",
        "若要求精度 `10^{-6}`，EPS 可取 `1e-8` 或 `1e-9`。",
        "金额题强烈建议**全部乘 100 变整数**算分！",
    ], size=17.5, space_after=9, line_spacing=1.32)

    add_callout(s, 64, 600, 1152, 54, "提示：`#include <bits/stdc++.h>` 已包含 `fabs`，完整演示程序：`const double EPS = 1e-9; if (fabs(a - b) < EPS)`。", tone="sky", size=18)


def slide_22_edge_cases(prs):
    s = _new_content(prs, 22, "05 · 误差与边界", "边界思维：OI 丢分的头号隐形杀手")
    items = [
        ("1", "端点值", "范围 `1..100`：\n必测 `1` 与 `100`，\n`<` 错成 `<=`\n差一就直接 WA！", "sky"),
        ("2", "零值与负数", "除数为 `0` 会 RE；\n`(-3) % 2 == -1`；\n空输入 `n = 0`\n别忘提前特判。", "pink"),
        ("3", "退化情况", "三点共线不围圈；\n`a + b == c`；\n起终点重合时\n平局谁优先？", "amber"),
        ("4", "最大值溢出", "`int` 上限 `2.1×10^{9}`；\n`a * a` 到 `10^{5}` 炸；\n提前开 **`ll`**\n稳稳防溢出。", "violet"),
        ("5", "特殊规律", "世纪年 `1900/2000`；\n等边也是等腰；\n阶梯跨档临界点\n逐一测一遍。", "mint"),
    ]
    gap = 14
    cw = (1152 - 4 * gap) / 5.0
    for i, (num, title, desc, tone) in enumerate(items):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        add_card(s, cx, 152, cw, 286, accent_top=tn["strong"], radius=14)
        add_badge_num(s, cx + cw / 2, 198, num, tone=tone, r=20, size=18)
        add_text(s, cx + 10, 232, cw - 20, 32, title, size=20.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx + 12, 276, cw - 24, 140, desc, size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    # 下方 OI 分值影响条
    add_card(s, 64, 460, 1152, 120, tone="white", radius=14)
    add_text(s, 92, 476, 300, 88, "真实赛场痛点\n10% – 20% 分数", size=24, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)
    add_line(s, 412, 478, 412, 562, color=T.LINE, width_px=2.0)
    add_text(s, 438, 478, 744, 84, "出题人几乎**一定会专门放 1–2 个边界测试点**！\n样例往往只测普通数据（比如 2024 年、普通锐角三角形）；\n只过样例不测边界，常从 **100 分直接掉到 80 分**，甚至在 OI 赛制错失一等奖。", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_callout(s, 64, 600, 1152, 54, "高手习惯：样例过了只是开始，**自己动手造“刁钻小数据”跑一遍**，才敢点提交！", tone="amber", size=19.5)


def slide_23_self_test(prs):
    s = _new_content(prs, 23, "05 · 误差与边界", "手算自测五步法：提交前 60 秒体检")
    steps = [
        ("1", "样例数据", "核对题意理解\n与输出格式", "slate"),
        ("2", "最小 / 零值", "x = 0、1\n是否 RE 或错判", "sky"),
        ("3", "分界端点", "刚好卡在\n< 与 <= 边缘", "amber"),
        ("4", "退化 / 平局", "a + b == c\n或两数相等", "pink"),
        ("5", "极限大数", "代入 10^{9}\n检查是否爆 int", "mint"),
    ]
    gap = 28
    cw = (1152 - 4 * gap) / 5.0
    for i, (num, title, desc, tone) in enumerate(steps):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        if i < 4:
            add_arrow(s, cx + cw + 4, 266, cx + cw + gap - 4, 266, color=T.PRIMARY, width_px=2.6)
        add_card(s, cx, 168, cw, 198, accent_top=tn["strong"], radius=14)
        add_badge_num(s, cx + cw / 2, 212, num, tone=tone, r=19, size=17)
        add_text(s, cx + 10, 244, cw - 20, 32, title, size=20, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx + 10, 286, cw - 20, 62, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34)

    add_card(s, 64, 396, 1152, 184, accent_left=T.PRIMARY, radius=14)
    add_text(s, 92, 412, 1096, 30, "顺手核查数据范围（养成肌肉记忆）", size=21, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 92, 452, 1096, 112,
        ["变量类型", "约略安全范围", "危险操作举例"],
        [
            ["int（32 位）", "-2.1 × 10^{9}  到  2.1 × 10^{9}", "10^{5} × 10^{5} 平方、10^{9} + 2 × 10^{9}"],
            ["ll（64 位）", "-9.2 × 10^{18}  到  9.2 × 10^{18}", "10^{10} × 10^{10} 会爆 ll！"],
        ],
        col_widths=[220, 416, 460],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    add_callout(s, 64, 600, 1152, 54, "马上进入 **4 道完整 C++17 例题**，把以上全部知识融会贯通！", tone="sky", size=20)


def slide_24_leap_tree(prs):
    s = _new_content(prs, 24, "06 · 例题 1 闰年", "例题 1 · 闰年判定：规则与原生决策树")
    # 题面卡
    add_rect(s, 64, 142, 1152, 46, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)
    add_text(s, 84, 146, 1112, 38, "题意：输入年份 `y`（`1 <= y <= 10000`），输出 `YES`（闰年）或 `NO`（平年）。规则：**400 倍闰，100 倍平，4 倍闰，其余平**。", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 决策树（居中严格对称，底层先画箭线再画节点！）
    add_card(s, 64, 202, 1152, 382, tone="white", radius=14)
    # 3 个菱形坐标
    d1 = (240, 290)
    d2 = (552, 378)
    d3 = (852, 456)
    # 箭头（Z 序底层）
    add_arrow(s, d1[0], d1[1] + 44, d1[0], 502, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_line(s, d1[0] + 104, d1[1], d2[0], d1[1], color=T.TONES["pink"]["strong"], width_px=2.4)
    add_arrow(s, d2[0], d1[1], d2[0], d2[1] - 44, color=T.TONES["pink"]["strong"], width_px=2.4)

    add_arrow(s, d2[0], d2[1] + 44, d2[0], 502, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_line(s, d2[0] + 104, d2[1], d3[0], d2[1], color=T.TONES["pink"]["strong"], width_px=2.4)
    add_arrow(s, d3[0], d2[1], d3[0], d3[1] - 42, color=T.TONES["pink"]["strong"], width_px=2.4)

    add_arrow(s, d3[0] + 102, d3[1], 1030, d3[1], color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, d3[0], d3[1] + 42, d3[0], 538, color=T.TONES["slate"]["strong"], width_px=2.4)

    # 菱形节点
    _add_diamond(s, d1[0], d1[1], 208, 88, "y % 400 == 0 ?", tone="sky", size=17)
    _add_diamond(s, d2[0], d2[1], 208, 88, "y % 100 == 0 ?", tone="sky", size=17)
    _add_diamond(s, d3[0], d3[1], 204, 84, "y % 4 == 0 ?", tone="sky", size=17)

    # 分支标签胶囊
    _pill_label(s, d1[0], 418, 56, 26, "是", tone="mint", size=16)
    _pill_label(s, 396, d1[1], 56, 26, "否", tone="pink", size=16)
    _pill_label(s, d2[0], 462, 56, 26, "是", tone="amber", size=16)
    _pill_label(s, 702, d2[1], 56, 26, "否", tone="pink", size=16)
    _pill_label(s, 990, d3[1], 44, 24, "是", tone="mint", size=16)
    _pill_label(s, d3[0], 516, 44, 24, "否", tone="slate", size=16)

    # 叶子结果节点
    add_flow_node(s, 134, 504, 212, 62, "闰年 YES", "例：2000", tone="mint", title_size=19, sub_size=16)
    add_flow_node(s, 446, 504, 212, 62, "平年 NO", "例：1900（世纪坑！）", tone="amber", title_size=19, sub_size=16)
    add_flow_node(s, 1034, 425, 158, 62, "闰年 YES", "例：2024", tone="mint", title_size=18.5, sub_size=16)
    add_flow_node(s, 756, 540, 192, 36, "平年 NO（2025）", tone="slate", title_size=16.5)

    # 右上角说明
    add_rect(s, 804, 222, 386, 112, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=12)
    add_text(s, 822, 236, 350, 28, "为什么这棵树最稳？", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 822, 270, 350, 52, "**最特殊规则放最前**（400 → 100 → 4）\n每一步都把例外干净过滤掉。", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30)

    add_callout(s, 64, 600, 1152, 54, "四大必测年份：**`1900 → NO`｜`2000 → YES`｜`2024 → YES`｜`2025 → NO`**（四个叶子各测一遍！）", tone="mint", size=19)


def slide_25_leap_code(prs):
    s = _new_content(prs, 25, "06 · 例题 1 闰年", "例题 1 · 闰年判定：完整 C++17 代码")
    _draw_code_plus_cards(
        s, LEAP_YEAR_CODE, "leap_year.cpp", [7, 9, 11, 13], 1,
        "逐行解读（一一对应决策树）",
        [
            "第 7 行：能被 **400** 整除 → 直接闰年。",
            "第 9 行：否则能被 **100** 整除 → 世纪平年。",
            "第 11 行：否则能被 **4** 整除 → 普通闰年。",
            "第 13 行：其余全部归入平年兜底。",
        ],
        "4 个关键年份核验",
        [
            "`y = 2000`：命中第 7 行 → **`YES`**。",
            "`y = 1900`：跳过 7，命中 9 → **`NO`**。",
            "`y = 2024`：跳过 7、9，命中 11 → **`YES`**。",
            "`y = 2025`：全部跳过，进 13 → **`NO`**。",
        ],
        code_w=640, size_px=17.5, line_h_px=27.0, top_tone="sky", bot_tone="mint", top_h=244,
    )


def slide_26_leap_order(prs):
    s = _new_content(prs, 26, "06 · 例题 1 闰年", "例题 1 · 为什么条件顺序不能乱放？")
    # 左卡：顺序写反
    add_card(s, 64, 148, 562, 316, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_chip(s, 88, 166, 210, 32, "翻车写法：4 放最前", tone="pink", size=16)
    bad_leap = [
        "if (y % 4 == 0)",
        "    cout << \"YES\" << '\\n';",
        "else if (y % 100 == 0)",
        "    cout << \"NO\" << '\\n';",
        "else if (y % 400 == 0)",
        "    cout << \"YES\" << '\\n';",
    ]
    add_code_box(s, 88, 210, 514, bad_leap, title="wrong_leap.cpp", hl_lines=[1, 3], size_px=17.5, line_h_px=25.5, head_h=30, pad_y=8, show_ln=False, title_size=15.5)
    add_text(s, 88, 422, 514, 30, "代入 **`y = 1900`**：`1900 % 4 == 0` 直接命中，错判 `YES`！", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右卡：等价一行复合布尔式（完全无关顺序！）
    add_card(s, 654, 148, 562, 316, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_chip(s, 678, 166, 238, 32, "进阶写法：一行布尔表达式", tone="mint", size=16)
    one_leap = [
        "bool ok = (y % 400 == 0)",
        "    || (y % 4 == 0 && y % 100 != 0);",
        "if (ok)",
        "    cout << \"YES\" << '\\n';",
        "else",
        "    cout << \"NO\" << '\\n';",
    ]
    add_code_box(s, 678, 210, 514, one_leap, title="bool_leap.cpp", hl_lines=[1, 2], size_px=17.5, line_h_px=25.5, head_h=30, pad_y=8, show_ln=False, title_size=15.5)
    add_text(s, 678, 422, 514, 30, "用括号锁定条件，**两边逻辑独立、互不覆盖**！", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方集合包容直觉条
    add_card(s, 64, 482, 1152, 98, tone="white", radius=14)
    add_text(s, 92, 496, 240, 70, "集合包含关系：\n**先判小集合！**", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)
    add_rect(s, 360, 498, 826, 66, fill=T.SKY_TINT, border=T.TONES["sky"]["strong"], border_w=1.6, radius=33)
    add_text(s, 384, 514, 240, 34, "4 的倍数（最大范围）", size=17, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 640, 505, 534, 52, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.6, radius=26)
    add_text(s, 660, 514, 210, 34, "100 的倍数（中）", size=16.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 896, 512, 266, 38, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=19)
    add_text(s, 906, 514, 246, 34, "400 的倍数（最小，最先判）", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "普适规律：`else if` 链条里**范围越小的特例越要放前面**，否则会被大范围提前吞掉！", tone="sky", size=19.5)


def slide_27_water_diagram(prs):
    s = _new_content(prs, 27, "06 · 例题 2 水电费", "例题 2 · 阶梯水费：数轴分段累加图")
    add_rect(s, 64, 142, 1152, 46, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)
    add_text(s, 84, 146, 1112, 38, "题意：输入整数用水量 `w`（`0 <= w <= 10^{9}` 吨）。**0–15 吨每吨 2 元**；**16–25 吨每吨 3 元**；**超 25 吨每吨 5 元**。", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 上方阶梯柱状累加图（以 w = 30 为例）
    add_card(s, 64, 204, 1152, 376, tone="white", radius=14)
    add_text(s, 90, 220, 1100, 28, "以 **`w = 30` 吨**为例：每一档只算**本档内那几吨**，最后三段相加！", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 等宽示意：每 1 吨 = 30 px -> 30 吨 = 900 px (x = 120..1020)
    x0 = 120
    # 档 1: 0..15 (450 px), h=92
    add_rect(s, x0, 386, 446, 92, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=10)
    add_text(s, x0 + 10, 398, 426, 32, "第 1 档：15 吨 × 2 元 = 30 元", size=19, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, x0 + 10, 434, 426, 28, "区间 [0, 15]", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 档 2: 15..25 (300 px), h=132
    add_rect(s, x0 + 450, 346, 296, 132, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=2.0, radius=10)
    add_text(s, x0 + 460, 376, 276, 32, "第 2 档：10 吨 × 3 元", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, x0 + 460, 412, 276, 28, "= 30 元（区间 (15, 25]）", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 档 3: 25..30 (150 px), h=196
    add_rect(s, x0 + 750, 282, 196, 196, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=10)
    add_text(s, x0 + 758, 336, 180, 30, "第 3 档：5 × 5", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, x0 + 758, 370, 180, 28, "= 25 元", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, x0 + 758, 404, 180, 26, "(25, 30]", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 底部数轴刻度
    add_line(s, x0, 496, x0 + 954, 496, color=T.TEXT_SUB, width_px=2.2)
    for tx, tlab in ((x0, "0"), (x0 + 448, "15"), (x0 + 748, "25"), (x0 + 946, "30 吨")):
        add_line(s, tx, 488, tx, 504, color=T.TEXT, width_px=2.0)
        add_text(s, tx - 38, 508, 76, 26, tlab, size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右上总计卡片
    add_rect(s, 1082, 282, 108, 196, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=12)
    add_text(s, 1088, 314, 96, 130, "总计\n30\n+ 30\n+ 25\n= 85", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)

    add_text(s, 90, 540, 1100, 28, "公式：超 25 吨时，`cost = 15 × 2 + 10 × 3 + (w - 25) × 5`（前两档满额固定 **30 + 30 = 60 元**）", size=18, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_callout(s, 64, 600, 1152, 54, "范围提醒：题目允许 `w <= 10^{9}`，费用可达 **`5 × 10^{9}`**，必须开 **`typedef long long ll;`**！", tone="amber", size=19.5)


def slide_28_water_code(prs):
    s = _new_content(prs, 28, "06 · 例题 2 水电费", "例题 2 · 阶梯水费：完整 C++17 代码")
    _draw_code_plus_cards(
        s, TIERED_WATER_CODE, "tiered_water.cpp", [6, 8, 10, 12], 1,
        "逐行要点解析",
        [
            "第 6 行：`ll` 防止大水量费用溢出 `int`。",
            "第 8 行：档 1 覆盖 `w <= 15`（含边界）。",
            "第 10 行：隐含 `w > 15`，直接算第 2 档。",
            "第 12 行：隐含 `w > 25`，加上前两档。",
        ],
        "边界点逐一核验",
        [
            "`w = 0` → `0` 元；`w = 15` → **`30`** 元。",
            "`w = 16` → `30 + 3 = 33` 元（跨档 +3 元）。",
            "`w = 25` → **`60`** 元；`w = 26` → `65` 元。",
            "`w = 10^{9}` → `4999999935`（`ll` 稳接！）。",
        ],
        code_w=714, size_px=17.5, line_h_px=27.0, top_tone="sky", bot_tone="mint", top_h=246,
    )


def slide_29_water_compare(prs):
    s = _new_content(prs, 29, "06 · 例题 2 水电费", "例题 2 · 两种常见写错对比与核验")
    # 左卡：整量按最高价（常见理解错误！）
    add_card(s, 64, 148, 562, 316, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_chip(s, 88, 166, 260, 32, "错法 1：全量都乘最高单价", tone="pink", size=16)
    bad_w = [
        "if (w <= 15) cost = w * 2;",
        "else if (w <= 25) cost = w * 3; // 错!",
        "else cost = w * 5;              // 错!",
    ]
    add_code_box(s, 88, 212, 514, bad_w, title="wrong_all.cpp", hl_lines=[2, 3], size_px=17.5, line_h_px=28.0, head_h=32, pad_y=12, show_ln=False, title_size=15.5)
    add_rect(s, 88, 366, 514, 76, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.2, radius=12)
    add_text(s, 108, 378, 474, 52, "代入 **`w = 16`** 吨：算出 `16 × 3 = 48` 元！\n只多用 1 吨水，水费从 30 元**暴涨 18 元**，明显不对！", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # 右卡：第三档漏写第二档 10 * 3
    add_card(s, 654, 148, 562, 316, accent_top=T.TONES["amber"]["strong"], radius=14)
    add_chip(s, 678, 166, 264, 32, "错法 2：高档漏算低档底费", tone="amber", size=16)
    bad_w2 = [
        "else if (w <= 25)",
        "    cost = 15 * 2 + (w - 15) * 3;",
        "else",
        "    cost = (w - 25) * 5; // 漏 60 元!",
    ]
    add_code_box(s, 678, 212, 514, bad_w2, title="wrong_miss.cpp", hl_lines=[4], size_px=17.5, line_h_px=25.0, head_h=30, pad_y=8, show_ln=False, title_size=15.5)
    add_rect(s, 678, 366, 514, 76, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.2, radius=12)
    add_text(s, 698, 378, 474, 52, "代入 **`w = 26`** 吨：算出 `5` 元，比 `25` 吨还便宜！\n**单调性检验**一眼抓虫：用越多必须越贵。", size=17.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # 底部连续性核验条
    add_card(s, 64, 482, 1152, 98, tone="white", radius=14)
    add_table(
        s, 90, 496, 1100, 70,
        ["用水量 w", "15（档 1 上界）", "16（刚进档 2）", "25（档 2 上界）", "26（刚进档 3）"],
        [["正确费用", "30 元", "33 元（+3 √）", "60 元", "65 元（+5 √）"]],
        col_widths=[180, 230, 230, 230, 230],
        header_size=17, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER] * 5,
    )
    add_callout(s, 64, 600, 1152, 54, "阶梯题万能自检：**紧邻断点两侧相差恰好 1 吨时，费用差必须等于新档位单价！**", tone="mint", size=19)


def slide_30_tri_sort(prs):
    s = _new_content(prs, 30, "06 · 例题 3 三角形", "例题 3 · 三角形判定：排序与退化边界")
    add_rect(s, 64, 142, 1152, 46, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)
    add_text(s, 84, 146, 1112, 38, "题意：输入三条整数边 `a, b, c`（`1 <= a, b, c <= 10^{9}`），判断是否构成三角形，并输出角度与边长类型。", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 左卡：三步 swap 冒泡排成 a <= b <= c
    add_card(s, 64, 206, 610, 374, accent_top=T.PRIMARY, radius=14)
    add_text(s, 88, 222, 562, 28, "技巧：3 次条件 swap，强制 **`a <= b <= c`**", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 3 轮横向条形演示 (5, 3, 4) -> (3, 5, 4) -> (3, 4, 5) -> (3, 4, 5)
    rounds = [
        ("初值", [("5", "pink", 90), ("3", "sky", 54), ("4", "violet", 72)]),
        ("swap(a,b)", [("3", "sky", 54), ("5", "pink", 90), ("4", "violet", 72)]),
        ("swap(b,c)", [("3", "sky", 54), ("4", "violet", 72), ("5", "mint", 90)]),
    ]
    for idx, (lab, bars) in enumerate(rounds):
        ry = 278 + idx * 82
        add_text(s, 86, ry + 14, 128, 30, lab, size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        bx = 236
        for val, tone, bw in bars:
            tn = T.TONES[tone]
            add_rect(s, bx, ry + 10, bw, 40, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=9)
            add_text(s, bx, ry + 10, bw, 40, val, size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            bx += bw + 14
        if idx < 2:
            add_arrow(s, 368, ry + 54, 368, ry + 86, color=T.PRIMARY_LIGHT, width_px=2.2)
    add_text(s, 88, 524, 562, 42, "最后再补一次 `if (a > b) swap(a, b);` 处理 `(5, 4, 3)` 逆序！\n排好后只需检查 **`a + b <= c`**，不必写 3 条不等式。", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30)

    # 右卡：退化三角形图示
    add_card(s, 694, 206, 522, 374, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_text(s, 718, 222, 474, 28, "退化边界：`a + b == c` 压扁成线段！", size=20.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 压扁示意：1 + 2 = 3
    add_rect(s, 738, 288, 140, 32, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=6)
    add_text(s, 738, 288, 140, 32, "a = 1", size=16.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 882, 288, 280, 32, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.8, radius=6)
    add_text(s, 882, 288, 280, 32, "b = 2", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 738, 328, 424, 32, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=6)
    add_text(s, 738, 328, 424, 32, "c = 3（a + b == c，围不成三角形！）", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_rect(s, 720, 392, 470, 162, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=12)
    add_text(s, 740, 408, 430, 30, "构成三角形的充要条件（排好序后）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(s, 740, 446, 430, 98, [
        "非法条件：**`a <= 0 || a + b <= c`**。",
        "容易错写成 `a + b < c`，漏掉 `1, 2, 3` 共线！",
        "先判非法再判类型，避免乱输出 `Obtuse`。",
    ], size=17, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.30)

    add_callout(s, 64, 600, 1152, 54, "为什么用 `a <= b <= c`？**最大值 `c` 固定在右手边**，直角/锐角/钝角也只需要比一次！", tone="sky", size=19)


def slide_31_tri_matrix(prs):
    s = _new_content(prs, 31, "06 · 例题 3 三角形", "例题 3 · 三角形分类：角度与边长矩阵")
    # 顶部：两条独立维度（角度互斥 vs 边长可叠加）
    add_card(s, 64, 148, 562, 326, accent_top=T.PRIMARY, radius=14)
    add_text(s, 88, 164, 514, 30, "维度 A：按角度分类（三选一，互斥！）", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 88, 206, 514, 188,
        ["比较式（a <= b <= c）", "类型", "示例"],
        [
            ["a^{2} + b^{2} == c^{2}", "Right 直角", "3, 4, 5"],
            ["a^{2} + b^{2} > c^{2}", "Acute 锐角", "4, 5, 6"],
            ["a^{2} + b^{2} < c^{2}", "Obtuse 钝角", "2, 3, 4"],
        ],
        col_widths=[246, 152, 116],
        header_size=17.5, cell_size=17,
        aligns=[PP_ALIGN.CENTER] * 3,
    )
    add_text(s, 88, 410, 514, 48, "用 **`if / else if / else`**，保证一定只输出一种角度！\n用整数平方比较，**彻底避开 `acos` 浮点误差**！", size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 654, 148, 562, 326, accent_top=T.TONES["mint"]["strong"], radius=14)
    add_text(s, 678, 164, 514, 30, "维度 B：按边长分类（独立 if，可叠加！）", size=20.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 678, 206, 514, 188,
        ["条件（排好序后）", "类型", "示例"],
        [
            ["a == b || b == c", "Isosceles 等腰", "3, 3, 5"],
            ["a == b && b == c", "Equilateral 等边", "3, 3, 3"],
        ],
        col_widths=[226, 178, 110],
        header_size=17.5, cell_size=17,
        aligns=[PP_ALIGN.CENTER] * 3,
    )
    add_text(s, 678, 410, 514, 48, "注意：**`3, 3, 3` 既是锐角，也是等腰，还是等边**！\n所以边长判断要用**两个独立 `if`**（不能用 `else if`）！", size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 下方防爆 ll 警告条
    add_card(s, 64, 492, 1152, 88, accent_left=T.TONES["violet"]["strong"], radius=14)
    add_text(s, 92, 506, 1096, 60, "**溢出精算**：若边长 `a = b = c = 10^{9}`，则 `a^{2} + b^{2} = 2 × 10^{18}`。\n`int` 上限仅 `2.1 × 10^{9}` 当场炸成负数！而 **`ll` 上限 `9.2 × 10^{18}`**，稳稳装下无压力。", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_callout(s, 64, 600, 1152, 54, "写 `a * a` 前永远问一句：**平方以后会不会超过 `2 × 10^{9}`？会就用 `ll`！**", tone="violet", size=19.5)


def slide_32_tri_code1(prs):
    s = _new_content(prs, 32, "06 · 例题 3 三角形", "例题 3 · 三角形判定：完整代码 (1/2)")
    _draw_code_plus_cards(
        s, TRIANGLE_CODE[:15], "triangle.cpp (1/2)", [3, 8, 10, 12, 14], 1,
        "前 15 行：排序与退化守门",
        [
            "第 3 行：用 `ll` 防止平方溢出 `int`。",
            "第 8–13 行：3 次 `swap` 必得 `a <= b <= c`。",
            "第 14 行：**同时拦截 `a <= 0` 与 `a + b <= c`**。",
            "不构成三角形直接结束，不进后续判断。",
        ],
        "逆序输入 (5, 4, 3) 追踪",
        [
            "第 8 行 `5 > 4` → 交换得 `(4, 5, 3)`。",
            "第 10 行 `5 > 3` → 交换得 `(4, 3, 5)`。",
            "第 12 行 `4 > 3` → 交换得 **`(3, 4, 5)`** √。",
            "验证第 14 行：`3 + 4 <= 5` 为假，放行！",
        ],
        code_w=680, size_px=17.5, line_h_px=27.0, top_tone="sky", bot_tone="mint", top_h=244,
    )


def slide_33_tri_code2(prs):
    s = _new_content(prs, 33, "06 · 例题 3 三角形", "例题 3 · 三角形判定：完整代码 (2/2)")
    _draw_code_plus_cards(
        s, TRIANGLE_CODE[15:], "triangle.cpp (2/2)", [3, 4, 6, 8, 10, 12], 16,
        "后 16 行：角度互斥 + 边长叠加",
        [
            "第 18 行：预存 `lhs`、`rhs`（`ll`），少重复乘。",
            "第 19–24 行：`if / else if` 三选一判角。",
            "第 25、27 行：**独立 `if`**，等边兼出等腰。",
            "第 30 行：显式 `return 0;` 收尾。",
        ],
        "4 组必测边界样例",
        [
            "`1 2 3` → **`Not triangle`**（退化共线）。",
            "`4 5 3` → **`Right`**（乱序直角）。",
            "`3 3 3` → `Acute / Isosceles / Equilateral`。",
            "`10^{9} 10^{9} 10^{9}` → `Acute / Isosceles / Equilateral`。",
        ],
        code_w=680, size_px=17.5, line_h_px=26.8, top_tone="violet", bot_tone="mint", top_h=246,
    )


def slide_34_month_diagram(prs):
    s = _new_content(prs, 34, "06 · 例题 4 月份天数", "例题 4 · 月份天数：合理合并 case 穿透")
    add_rect(s, 64, 142, 1152, 46, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)
    add_text(s, 84, 146, 1112, 38, "题意：输入年份 `y` 与月份 `m`，输出该年该月有多少天；若 `m` 不在 `1..12` 输出 `Invalid`。", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 12 个月日历卡片分组网格
    add_card(s, 64, 206, 1152, 372, tone="white", radius=14)
    add_text(s, 90, 222, 1100, 28, "把 12 个月按天数归成 3 个组，再加上 **`default`** 兜底非法月份：", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 31 天组
    add_rect(s, 92, 268, 520, 186, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=14)
    add_text(s, 112, 280, 480, 30, "大月（31 天）：7 个 case 合并穿透", size=19, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    m31 = [1, 3, 5, 7, 8, 10, 12]
    for i, mv in enumerate(m31):
        row, col = i // 4, i % 4
        mx = 136 + col * 112
        my = 324 + row * 58
        add_rect(s, mx, my, 96, 44, fill=T.WHITE, border=T.TONES["sky"]["strong"], border_w=1.5, radius=10)
        add_text(s, mx, my, 96, 44, f"{mv} 月", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 30 天组
    add_rect(s, 636, 268, 302, 186, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=14)
    add_text(s, 650, 280, 274, 30, "小月（30 天）：4 个合并", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    m30 = [4, 6, 9, 11]
    for i, mv in enumerate(m30):
        row, col = i // 2, i % 2
        mx = 684 + col * 112
        my = 324 + row * 58
        add_rect(s, mx, my, 96, 44, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.5, radius=10)
        add_text(s, mx, my, 96, 44, f"{mv} 月", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 2 月特判
    add_rect(s, 962, 268, 228, 186, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.8, radius=14)
    add_text(s, 974, 280, 204, 30, "2 月（复用闰年）", size=19, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 1020, 324, 112, 44, fill=T.WHITE, border=T.TONES["amber"]["strong"], border_w=1.6, radius=10)
    add_text(s, 1020, 324, 112, 44, "2 月", size=18, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 974, 380, 204, 58, "闰年 → **29 天**\n平年 → **28 天**", size=17.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # default 兜底条
    add_rect(s, 92, 478, 1098, 72, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.6, radius=12)
    add_text(s, 112, 492, 1058, 44, "**`default:`** 拦截所有非法月份（如 `m = 0`、`m = 13`、`m = -2`），标记 `days = -1` 后输出 `Invalid`！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "把**例题 1 的闰年判断抽成 `isLeap(y)` 函数**，主逻辑立刻清爽又好复用！", tone="sky", size=19.5)


def slide_35_month_code1(prs):
    s = _new_content(prs, 35, "06 · 例题 4 月份天数", "例题 4 · 月份天数：完整代码 (1/2)")
    _draw_code_plus_cards(
        s, MONTH_DAYS_CODE[:15], "month_days.cpp (1/2)", [3, 5, 11, 13, 14, 15], 1,
        "前 15 行：闰年函数 + 大月合并",
        [
            "第 3–6 行：`isLeap(y)` 返回 `bool` 真假。",
            "函数与 `main()` 间**零空行**（规范）。",
            "第 11 行：`switch (m)` 跳到对应月份。",
            "第 13–15 行：7 大月穿透共用 `31` 天。",
        ],
        "为什么先写 `isLeap(y)`？",
        [
            "主函数更短、更好读，一眼看懂业务流程。",
            "以后做日期模拟题可以直接整段复用！",
            "注意 `case 1: case 3:` **末尾是冒号 `:`**。",
            "每组收尾必须带 **`break;`** 防掉入下一组。",
        ],
        code_w=726, size_px=17.5, line_h_px=27.0, top_tone="sky", bot_tone="mint", top_h=246,
    )


def slide_36_month_code2(prs):
    s = _new_content(prs, 36, "06 · 例题 4 月份天数", "例题 4 · 月份天数：完整代码 (2/2)")
    _draw_code_plus_cards(
        s, MONTH_DAYS_CODE[15:], "month_days.cpp (2/2)", [1, 2, 4, 6, 7], 16,
        "后 15 行：小月、二月与兜底",
        [
            "第 16–17 行：4 小月合并设 `days = 30`。",
            "第 19 行：三目 `isLeap(y) ? 29 : 28`。",
            "第 21–23 行：`default:` 接住非法月份。",
            "第 25–28 行：统一在 `switch` 外输出。",
        ],
        "5 组必测样例",
        [
            "`2000 2` → **`29`**（400 倍世纪闰年）。",
            "`1900 2` → **`28`**（100 倍世纪平年）。",
            "`2024 7` → **`31`**（大月）。",
            "`2024 4` → **`30`**；`2024 13` → **`Invalid`**。",
        ],
        code_w=710, size_px=17.5, line_h_px=27.0, top_tone="violet", bot_tone="mint", top_h=246,
    )


def slide_37_examples_summary(prs):
    s = _new_content(prs, 37, "06 · 例题总结", "四大例题横评：分支策略怎么选？")
    headers = ["例题", "核心分支工具", "头号易错点", "关键边界测试点"]
    rows = [
        ["1. 闰年判定", "if / else if 决策树", "把 % 4 放最前面错判 1900", "1900 / 2000 / 2024 / 2025"],
        ["2. 阶梯水费", "数轴分段累加 else if", "全量乘高价；漏加前档底费", "0 / 15 / 16 / 25 / 26 / 10^{9}"],
        ["3. 三角形分类", "swap 排序 + 独立 if", "漏测共线、等边漏等腰、炸 int", "1 2 3 / 4 5 3 / 3 3 3 / 10^{9}"],
        ["4. 月份天数", "switch 合并 + 函数复用", "漏写 break 穿透；忘写 default", "1900 2 / 2000 2 / 2024 13"],
    ]
    add_table(
        s, 64, 154, 1152, 326, headers, rows,
        col_widths=[196, 266, 340, 350],
        header_size=19, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 500, 1152, 82, tone="white", radius=14)
    add_text(s, 92, 512, 1096, 58, "通用解题套路：**画图理清抽屉 → 确定变量类型（要不要 `ll`）→ 写最朴素分支 → 拿边界表逐项手测！**", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_callout(s, 64, 600, 1152, 54, "接下来两页是 **4 大经典避坑卡**，考前 3 分钟扫一眼，能救回无数莫名 WA！", tone="amber", size=19.5)


def slide_38_pitfalls_1(prs):
    s = _new_content(prs, 38, "07 · 避坑清单", "避坑卡 (1/2)：判等误写与连写不等式")
    _pitfall_card(
        s, 64, 152, 1152, 232, "1", "把赋值 `=` 误写成判等 `==`（值被悄悄改掉）",
        [
            "手快少打一个等号\nC++ 允许赋值表达式\n直接作为 if 的条件\n且语法上完全合法",
            "`if (x = 0)`\n先改 x 为 0\n条件结果恒为 0\n永远跳过 if 块",
            "`if (x == 0)`\n编译加上 `-Wall`\n编辑器会立刻黄灯警告\n建议把常量放左侧检查",
            "单 `=` 读“变成”\n双 `==` 读“等于”\n提交前通查每个 if\n开了 `-Wall` 少踩一半",
        ],
        tone="pink",
    )
    _pitfall_card(
        s, 64, 404, 1152, 232, "2", "数学连写不等式 `1 <= x <= 10`（永远为真！）",
        [
            "照搬数学课本写法\n忽略 C++ 关系运算符\n从左到右逐个结合\n并产出整数 0 或 1",
            "`if (1 <= x <= 10)`\n当 `x = 20` 时变成\n`1 <= 10` → true\n逻辑彻底失效",
            "`if (1 <= x && x <= 10)`\n拆成两段独立比较\n用逻辑“与”连接\n开区间对应改成 `<`",
            "范围一律拆两边\n中间放上 `&&`\n`x = 20` 手算一遍\n立刻知道有没有错",
        ],
        tone="amber",
    )


def slide_39_pitfalls_2(prs):
    s = _new_content(prs, 39, "07 · 避坑清单", "避坑卡 (2/2)：悬挂 else、穿透与浮点边界")
    _pitfall_card(
        s, 64, 152, 1152, 232, "3", "悬挂 `else` 错配 与 `switch` 漏写 `break`",
        [
            "嵌套 `if` 省了花括号\n只靠缩进猜测归属\n或 `switch` 里每个分支\n顺手忘记补 `break;`",
            "内层 `if` 吞掉外层 `else`\n`case 2:` 执行完\n继续穿透进 `case 3:`\n和 `default:` 输出一串",
            "嵌套 `if` 外层必加 `{}`\n严格用 Allman 换行\n独立 `case` 末尾带 `break;`\n合并 `case` 注明意图",
            "缩进不骗编译器\n花括号才定生死\ncase 是入口不是墙\n出口务必放 `break`",
        ],
        tone="violet",
    )
    _pitfall_card(
        s, 64, 404, 1152, 232, "4", "浮点数直接 `==` 与 忘测退化 / 溢出边界",
        [
            "二进制存不下 0.1、0.2\n小数运算自带微小尾差\n加上只测普通样例\n漏掉共线和 `10^{9}` 大数",
            "`if (0.1 + 0.2 == 0.3)`\n`if (a + b < c)`\n用 `int` 算 `a * a`\n结果直接 WA 或溢出",
            "`fabs(a - b) < 1e-9`\n能转整数就乘 100 算\n退化写 `a + b <= c`\n平方比较开 `ll`",
            "浮点判等找 EPS\n退化共线别漏 `=`\n样例之外造五组\n提交前先查 `int / ll`",
        ],
        tone="pink",
    )


def slide_40_quiz(prs):
    s = _new_content(prs, 40, "08 · 随堂练习", "随堂快测：4 道经典“一眼翻车”题")
    quizzes = [
        ("1", "sky", "预测输出（短路与除零）",
         "int a = 10, b = 0;\nif (b != 0 && a / b > 1)\n    cout << \"A\";\nelse\n    cout << \"B\";",
         "提示：会 RE 还是输出？"),
        ("2", "amber", "预测输出（连写不等式）",
         "int x = 999;\nif (1 <= x <= 10)\n    cout << \"IN\";\nelse\n    cout << \"OUT\";",
         "提示：1 <= 999 等于几？"),
        ("3", "pink", "预测输出（非零即真）",
         "int x = -3;\nif (x)\n    cout << \"T\";\nelse\n    cout << \"F\";",
         "提示：负数算真还是假？"),
        ("4", "mint", "预测输出（switch 穿透）",
         "int k = 1;\nswitch (k) {\n  case 1: cout << 1;\n  case 2: cout << 2; break;\n  default: cout << 3;\n}",
         "提示：case 1 后有 break 吗？"),
    ]
    positions = [(64, 144), (654, 144), (64, 372), (654, 372)]
    for (num, tone, title, code, hint), (qx, qy) in zip(quizzes, positions):
        tn = T.TONES[tone]
        add_card(s, qx, qy, 562, 214, accent_left=tn["strong"], radius=14)
        add_badge_title_row(s, qx + 22, qy + 12, 518, num, title, tone=tone, r=15, num_size=16, title_size=19.5)
        add_rect(s, qx + 22, qy + 54, 518, 124, fill=T.CODE_BG, border=T.CODE_BORDER, border_w=1.2, radius=10)
        add_text(s, qx + 36, qy + 58, 490, 116, code, size=16.0, color=T.CODE_TEXT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.12)
        add_text(s, qx + 22, qy + 183, 518, 24, hint, size=16, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 600, 1152, 54, "参考答案（先思考再看！）：**① `B`（短路护体）｜② `IN`（连写恒真坑）｜③ `T`（非零即真）｜④ `12`（漏 break 穿透）**", tone="sky", size=18)


def slide_41_summary(prs):
    s = _new_content(prs, 41, "09 · 总结清单", "Pre-02 核心知识与考前自检清单")
    cols = [
        ("1", "逻辑与运算", "sky", [
            "6 大关系符：`== != < <= > >=`。",
            "真 `1` 假 `0`，**非零（含负数）即真**。",
            "`&&`、`||` **从左向右短路求值**。",
            "德摩根律拆反，**加括号保优先级**。",
        ]),
        ("2", "分支与选型", "mint", [
            "`else if` 像**数轴抽屉**：不重不漏。",
            "特例小范围放前，避免被大范围吞掉。",
            "嵌套 `if` 必加 **`{}`** 防悬挂 `else`。",
            "`switch` 记得 **`break`** 和 **`default`**。",
        ]),
        ("3", "精度与边界", "amber", [
            "浮点判等用 **`fabs(a - b) < 1e-9`**。",
            "范围判断必拆 `L <= x && x <= R`。",
            "提交前手测：**端点、零、退化、大数**。",
            "平方与阶梯大费提前开 **`ll`**。",
        ]),
    ]
    gap = 18
    cw = (1152 - 2 * gap) / 3.0
    for i, (num, title, tone, items) in enumerate(cols):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        add_card(s, cx, 152, cw, 316, accent_top=tn["strong"], radius=14)
        add_badge_title_row(s, cx + 22, 174, cw - 44, num, title, tone=tone, r=18, num_size=17, title_size=22)
        add_bullets(s, cx + 22, 228, cw - 40, 224, items, size=18, bullet_color=tn["strong"], space_after=12, line_spacing=1.34)

    # 下方 5 项打钩行动条
    add_card(s, 64, 488, 1152, 92, accent_left=T.PRIMARY, radius=14)
    add_text(s, 92, 500, 1096, 26, "课后 5 项必做清单（每项打一个 √）：", size=19, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    chips = ["手写 4 道例题", "自造边界数据", "开启 -Wall 编译", "练熟 Allman {}", "复习德摩根律"]
    for i, ctxt in enumerate(chips):
        add_chip(s, 92 + i * 222, 534, 206, 34, f"√  {ctxt}", tone="sky" if i % 2 == 0 else "mint", size=16)

    add_callout(s, 64, 600, 1152, 54, "只要把**“判断不重不漏 + 边界全测到”**变成习惯，你的代码准确率会立刻上一个台阶！", tone="mint", size=19.5)


def slide_42_next(prs):
    s = _new_content(prs, 42, "09 · 总结清单", "下一讲预告：Pre-03 循环与一维数组")
    # 顶部进度链：Pre-01 -> Pre-02 -> Pre-03
    add_card(s, 64, 152, 1152, 152, tone="white", radius=14)
    add_text(s, 92, 166, 1096, 26, "Stage 0 零基础先导篇路线图：", size=18.5, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_arrow(s, 314, 240, 384, 240, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 644, 240, 714, 240, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 974, 240, 1044, 240, color=T.LINE, width_px=2.6)
    add_flow_node(s, 92, 204, 220, 72, "Pre-01 已完成", "环境、变量与 I/O", tone="slate", title_size=18.5, sub_size=16)
    add_flow_node(s, 386, 204, 256, 72, "Pre-02 当前讲", "分支、逻辑与边界", tone="mint", title_size=19, sub_size=16)
    add_flow_node(s, 716, 204, 256, 72, "Pre-03 下一讲", "循环、嵌套与数组", tone="sky", title_size=19, sub_size=16)
    add_flow_node(s, 1046, 204, 142, 72, "Pre-04+", "函数与进阶", tone="violet", title_size=18, sub_size=16)

    # 下方左右双卡：Pre-03 看点 + 推荐练习
    add_card(s, 64, 326, 636, 256, accent_top=T.PRIMARY, radius=14)
    add_badge_title_row(s, 88, 346, 588, "→", "Pre-03 精彩看点", tone="sky", r=18, num_size=18, title_size=22)
    add_bullets(s, 88, 396, 588, 170, [
        "**`for / while / do-while`** 三种循环的选型与退出。",
        "**`break` 与 `continue`**：精准控制循环节奏。",
        "**嵌套循环枚举**：九九乘法表、图形打印与暴力找解。",
        "**一维数组**基础：下标防越界与前缀统计雏形。",
    ], size=18.5, space_after=10, line_spacing=1.34)

    add_card(s, 720, 326, 496, 256, accent_top=T.TONES["pink"]["strong"], radius=14)
    add_badge_title_row(s, 744, 346, 448, "√", "课后推荐刷题（洛谷入门）", tone="pink", r=18, num_size=18, title_size=22)
    add_bullets(s, 744, 396, 448, 170, [
        "**P5716**《月份天数》— 巩固 `switch` 与闰年。",
        "**P5717**《三角形分类》— 巩固排序与边界。",
        "**P5711**《闰年判断》— 巩固条件顺序。",
        "**P5715**《三位数排序》— 巩固 `swap`。",
    ], size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.34)

    add_callout(s, 64, 600, 1152, 54, "感谢学习 **CinnamoFan · Pre-02 讲**！带着边界思维，我们 **Pre-03 讲**见！", tone="sky", size=20)


# =====================================================================
# 构建入口
# =====================================================================
def build_deck(out_path: str = OUT_PATH):
    prs = new_deck()
    builders = [
        slide_01_cover,
        slide_02_map,
        slide_03_rel_ops,
        slide_04_assign_vs_eq,
        slide_05_chained_ineq,
        slide_06_ascii_clean,
        slide_07_bool,
        slide_08_truth_table,
        slide_09_demorgan,
        slide_10_short_circuit_clean,
        slide_11_precedence,
        slide_12_compound,
        slide_13_branch_overview,
        slide_14_drawer_axis,
        slide_15_dangling_else,
        slide_16_switch_intro,
        slide_17_switch_fallthrough,
        slide_18_ternary,
        slide_19_branch_choose,
        slide_20_float_why,
        slide_21_float_eps_clean,
        slide_22_edge_cases,
        slide_23_self_test,
        slide_24_leap_tree,
        slide_25_leap_code,
        slide_26_leap_order,
        slide_27_water_diagram,
        slide_28_water_code,
        slide_29_water_compare,
        slide_30_tri_sort,
        slide_31_tri_matrix,
        slide_32_tri_code1,
        slide_33_tri_code2,
        slide_34_month_diagram,
        slide_35_month_code1,
        slide_36_month_code2,
        slide_37_examples_summary,
        slide_38_pitfalls_1,
        slide_39_pitfalls_2,
        slide_40_quiz,
        slide_41_summary,
        slide_42_next,
    ]
    assert len(builders) == TOTAL, f"Expected {TOTAL} slides, got {len(builders)}"
    for fn in builders:
        fn(prs)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    prs.save(out_path)
    print(f"[OK] Saved {len(prs.slides)} slides -> {out_path}")


if __name__ == "__main__":
    build_deck()
