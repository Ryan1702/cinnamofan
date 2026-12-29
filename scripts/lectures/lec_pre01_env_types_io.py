"""生成 Stage 0 先导第 1 讲 PPTX：编程环境、变量类型与输入输出（CinnamoFan 天空浅蓝白，42 页零基础投影版）."""

import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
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
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 42
LABEL = "CinnamoFan · C++ 算法竞赛课程 · Pre-01 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "Pre-01-编程环境、变量类型与输入输出.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

HDR_KICK = 18
HDR_TIT = 38
FTR_SZ = 15
CB_HEAD = 36
CB_PAD = 12
CB_TIT = 16

# =====================================================================
# 完整独立可编译 C++17 示例程序（严格遵循 CPP_STYLE_SPEC.md）
# Allman 花括号 / 4 空格 / Vim `=` 空格 / 显式 return 0 / 禁用 endl
# =====================================================================
HELLO_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    '    cout << "Hello, World!" << \'\\n\';',
    "    return 0;",
    "}",
]

SKELETON_CODE = [
    "#include <bits/stdc++.h>  // 万能头文件",
    "using namespace std;      // 使用标准空间",
    "int main()                // 程序总入口",
    "{",
    "    // 这里写你的每一步指令",
    '    cout << "Hi!" << \'\\n\';',
    "    return 0;             // 正常结束标志",
    "}",
]

AB_LL_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll a, b;",
    "    cin >> a >> b;",
    "    ll sum = a + b;",
    "    cout << sum << '\\n';",
    "    return 0;",
    "}",
]

AB_T_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    int T;",
    "    cin >> T;",
    "    while (T--)",
    "    {",
    "        ll a, b;",
    "        cin >> a >> b;",
    "        cout << a + b << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

AB_EOF_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll a, b;",
    "    while (cin >> a >> b)",
    "        cout << a + b << '\\n';",
    "    return 0;",
    "}",
]

FREOPEN_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    '    freopen("sum.in", "r", stdin);',
    '    freopen("sum.out", "w", stdout);',
    "    int a, b;",
    "    cin >> a >> b;",
    "    cout << a + b << '\\n';",
    "    return 0;",
    "}",
]

TEMP_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    double f;",
    "    cin >> f;",
    "    double c = 5.0 / 9 * (f - 32);",
    "    cout << fixed << setprecision(2);",
    "    cout << c << '\\n';",
    "    return 0;",
    "}",
]

REV3_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int x;",
    "    cin >> x;",
    "    int b = x / 100;       // 百位",
    "    int s = x / 10 % 10;   // 十位",
    "    int g = x % 10;        // 个位",
    "    int rev = g * 100 + s * 10 + b;",
    "    cout << rev << '\\n';  // 去前导零",
    "    return 0;",
    "}",
]

FMT_IO_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int id;",
    "    double price;",
    "    char grade;",
    '    scanf("%d %lf %c", &id, &price, &grade);',
    '    printf("ID:%04d\\n", id);',
    '    printf("P:%8.2f\\n", price);',
    '    printf("G:%-4c|\\n", grade);',
    "    return 0;",
    "}",
]

CODE_REGISTRY = {
    "hello": HELLO_CODE,
    "ab_ll": AB_LL_CODE,
    "ab_t": AB_T_CODE,
    "ab_eof": AB_EOF_CODE,
    "freopen_demo": FREOPEN_CODE,
    "temp": TEMP_CODE,
    "rev3": REV3_CODE,
    "fmt_io": FMT_IO_CODE,
}


# =====================================================================
# 讲次局部视觉辅助组件（复用 ppt_kit，绝不修改原库）
# =====================================================================
def _hdr(slide, kicker: str, title: str):
    add_header(slide, kicker, title, kicker_size=HDR_KICK, title_size=HDR_TIT)


def _ftr(slide, page_no: int):
    add_footer(slide, page_no, TOTAL, LABEL, size=FTR_SZ)


def _mini_code_strip(slide, x, y, w, h, text, tone="white", size=18):
    tn = T.TONES[tone]
    add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=10)
    add_text(
        slide, x + 14, y, w - 28, h, text,
        size=size, color=tn["text"] if tone != "white" else T.TEXT,
        valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


def _mem_box(slide, x, y, w, h, label, value, tone="sky", sub=None, val_size=24, lbl_size=17):
    """贴标签的内存小格子：上方标签胶囊 + 中间数值方格 + 可选字节角标."""
    tn = T.TONES[tone]
    # 格子本体
    add_rect(slide, x, y + 22, w, h - 22, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=12)
    # 顶部标签贴纸
    lbl_w = min(w - 16, max(74, len(label) * 11 + 28))
    add_rect(slide, x + (w - lbl_w) / 2, y + 6, lbl_w, 28, fill=T.WHITE, border=tn["strong"], border_w=1.5, radius=14)
    add_text(
        slide, x + (w - lbl_w) / 2 + 4, y + 6, lbl_w - 8, 28, label,
        size=lbl_size, color=tn["text"], bold=True, align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
    )
    # 格内数值
    add_text(
        slide, x + 8, y + 36, w - 16, h - 46 - (18 if sub else 0), str(value),
        size=val_size, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
    )
    if sub:
        add_text(
            slide, x + 8, y + h - 26, w - 16, 22, sub,
            size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER,
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )


def _dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec):
    """代码页右侧上下堆叠双卡片."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(
            slide, x + 24, cy + 62, w - 44, h1 - 74, items,
            size=18.5, bullet_color=T.TONES[tone]["strong"], space_after=6, line_spacing=1.26,
        )


def _pitfall_card(slide, x, y, w, h, num, title, trigger, wrong, right, motto, tone="pink"):
    """结构化四栏避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 8, w - 44, num, title, tone=tone, r=16, num_size=16, title_size=21.5)

    band_y = y + 48
    band_h = h - 58
    specs = [
        ("触发原因", trigger, "slate", 252),
        ("错误写法", wrong, "pink", 268),
        ("正确写法", right, "mint", 316),
        ("自检口诀", motto, "amber", 232),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(slide, cx, band_y, bw, 26, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 14, bw, 12, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 26, label,
            size=16, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 8, band_y + 28, bw - 16, band_h - 32, body,
            size=16, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.18,
            code_color=tn["text"],
        )
        cx += bw + gap


def _char_ruler_row(slide, x, y, prefix, cells, cell_tones, cell_w=38, cell_h=38, gap=4):
    """格式化输出字符尺子：逐格展示空格、补零与对齐."""
    add_text(
        slide, x, y, 126, cell_h, prefix,
        size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
    )
    sx = x + 138
    for i, ch in enumerate(cells):
        tkey = cell_tones[i]
        tn = T.TONES[tkey]
        cx = sx + i * (cell_w + gap)
        add_rect(slide, cx, y, cell_w, cell_h, fill=tn["fill"], border=tn["strong"], border_w=1.5, radius=7)
        add_text(
            slide, cx, y, cell_w, cell_h, ch,
            size=18, color=tn["text"], bold=True, align=PP_ALIGN.CENTER,
            valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
        )


# =====================================================================
# Slide 01 · 封面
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · Pre-01 讲", tone="sky", size=17)

    add_text(
        s, 72, 204, 650, 146,
        "编程环境、变量类型\n与输入输出",
        size=54, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 370, 636, 36,
        "Environment, Data Types & Standard I/O",
        size=20.5, color=T.PRIMARY, bold=False, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 422, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 636, 76,
        "零基础第一课：亲手跑通第一个 C++17 程序，\n看懂内存格子、数值溢出与标准读写规则。",
        size=21, color=T.TEXT_SUB, line_spacing=1.50,
    )

    add_chip(s, 72, 546, 178, 42, "编译运行全流程", tone="sky", size=17)
    add_chip(s, 264, 546, 178, 42, "五大类型与溢出", tone="violet", size=17)
    add_chip(s, 456, 546, 178, 42, "标准输入与输出", tone="mint", size=17)

    add_text(
        s, 72, 640, 640, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )

    # 右侧核心模型预览卡
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(
        s, 764, 156, 424, 32, "本讲核心模型预览",
        size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_arrow(s, 888, 240, 912, 240, T.PRIMARY, 2.4)
    add_arrow(s, 1040, 240, 1064, 240, T.PRIMARY, 2.4)
    add_flow_node(s, 762, 204, 124, 72, ".cpp", "源代码", tone="sky", title_size=19, sub_size=16)
    add_flow_node(s, 914, 204, 124, 72, "g++", "编译链接", tone="violet", title_size=19, sub_size=16)
    add_flow_node(s, 1066, 204, 124, 72, "运行", "标准输出", tone="mint", title_size=19, sub_size=16)

    add_line(s, 768, 304, 1184, 304, T.LINE, 1.4)
    add_text(
        s, 764, 320, 424, 28, "变量 = 贴标签的内存小格子",
        size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _mem_box(s, 772, 360, 122, 124, "int a", "42", tone="sky", sub="4 字节", val_size=26)
    _mem_box(s, 914, 360, 124, 124, "double", "3.14", tone="violet", sub="8 字节", val_size=24)
    _mem_box(s, 1058, 360, 122, 124, "char", "'A'", tone="mint", sub="1 字节", val_size=26)

    add_chip(s, 774, 522, 404, 42, "4 大完整 C++17 例题  +  6 大避坑清单", tone="amber", size=16.5)


# =====================================================================
# Slide 02 · 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "编译运行与程序骨架", "看懂代码如何变成可执行文件，\n拆解 g++ 参数与 Hello World 每一行。", "sky", 64, 152),
        ("02", "变量与内存小格子", "分清数学等号与编程赋值 =，\n理解初始化、自增自减与命名规则。", "violet", 656, 152),
        ("03", "数据类型、溢出与取模", "掌握五大基础类型与 int 溢出回绕，\n学会防爆乘法、整数截断与数位拆解。", "mint", 64, 348),
        ("04", "标准输入输出实战", "熟练运用 cin/cout 与 scanf/printf，\n掌握保留小数、多组输入与 freopen。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 172, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 24, 508, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_text(
            s, x + 78, y + 24 + rh + 14, 456, 78, desc,
            size=20.5, color=T.TEXT_SUB, line_spacing=1.46,
        )

    add_callout(
        s, 64, 548, T.CONTENT_W, 98,
        "四大完整独立例题：A+B 防爆与多组输入  ·  华氏转摄氏温度  ·  三位数逆序拆解  ·  格式化对齐读写\n"
        "目标：从零亲手写出 0 警告、0 错误、可直接提交评测的 C++17 程序。",
        tone="sky", size=20,
    )
    _ftr(s, 2)


# =====================================================================
# Slide 03 · 什么是编程与编译器
# =====================================================================
def slide_03_compile_pipeline(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 编译与骨架", "从写下代码到屏幕输出，中间发生了什么？")

    add_card(s, 64, 152, T.CONTENT_W, 224, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 90, 170, 1100, 32, "C++ 编译与运行全流程（编译器 = 帮人类翻译给 CPU 的“翻译官”）",
        size=21, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    # 先画连接箭头，再画前景节点
    xs = [88, 304, 520, 736, 952]
    node_w, node_h, ny = 180, 96, 224
    for i in range(4):
        add_arrow(s, xs[i] + node_w + 2, ny + node_h / 2, xs[i + 1] - 2, ny + node_h / 2, T.PRIMARY, 2.6)

    nodes = [
        ("main.cpp", "人类可读源代码", "sky"),
        ("预处理", "展开头文件与宏", "violet"),
        ("编译与汇编", "翻译成 0/1 机器指令", "amber"),
        ("链接", "接上输入输出等库", "slate"),
        ("./main", "可执行程序运行", "mint"),
    ]
    for i, (t, sub, tn) in enumerate(nodes):
        add_flow_node(s, xs[i], ny, node_w, node_h, t, sub, tone=tn, title_size=20, sub_size=16)

    # 底部步骤标签
    labels = ["1. 写代码", "2. 拼文本", "3. 译机器码", "4. 装零件", "5. 得结果"]
    for i, lb in enumerate(labels):
        add_text(
            s, xs[i], 332, node_w, 26, lb,
            size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        )

    # 下半部分 3 栏对照
    cols = [
        ("01", "编写（Edit）", ["你在编辑器里写 `.cpp` 文件", "此时电脑还**不会直接执行**它", "语法写错如少分号，暂未报错"], "sky"),
        ("02", "编译（Compile）", ["`g++` 把 `.cpp` 翻译为程序", "有错当场报红字，必须修干净", "通过后生成同名可执行文件"], "violet"),
        ("03", "运行（Run）", ["真正让 CPU 按指令逐行执行", "等待你从键盘输入数据", "在终端打印结果并退出"], "mint"),
    ]
    cw = 368
    for idx, (num, tit, items, tn) in enumerate(cols):
        cx = 64 + idx * (cw + 24)
        add_card(s, cx, 400, cw, 244, tone="white", radius=16, accent_left=T.TONES[tn]["strong"])
        add_badge_title_row(s, cx + 20, 420, cw - 36, num, tit, tone=tn, r=18, num_size=16, title_size=22)
        add_bullets(s, cx + 22, 474, cw - 40, 152, items, size=19, bullet_color=T.TONES[tn]["strong"], space_after=10, line_spacing=1.34)
    _ftr(s, 3)


# =====================================================================
# Slide 04 · 命令行编译命令全解剖
# =====================================================================
def slide_04_gpp_flags(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 编译与骨架", "读懂一条黄金编译命令的每个参数")

    add_card(s, 64, 152, T.CONTENT_W, 134, tone="white", radius=16, accent_top=T.PRIMARY)
    tokens = [
        ("g++", 104, "sky"),
        ("-std=c++17", 190, "violet"),
        ("-O2", 90, "mint"),
        ("-Wall -Wextra", 222, "amber"),
        ("main.cpp", 156, "slate"),
        ("-o main", 142, "pink"),
    ]
    tx = 128
    ty = 190
    centers = []
    for txt, tw, tn in tokens:
        add_chip(s, tx, ty, tw, 56, txt, tone=tn, size=18.5)
        centers.append((tx + tw / 2, tn))
        tx += tw + 18

    # 向下连线到下方 6 格卡片（2 行 x 3 列）
    exps = [
        ("g++", "GNU C++ 编译器本体", "macOS 可用 `g++-15`\n把源码翻译成机器码", "sky"),
        ("-std=c++17", "指定 C++17 标准", "与 CSP / NOIP / 洛谷\n主流评测标准保持一致", "violet"),
        ("-O2", "开启 2 级运行优化", "让程序跑得更快\n竞赛与正式评测常用", "mint"),
        ("-Wall -Wextra", "开启严格警告检查", "把潜在低级错误\n提前揪出来提醒你", "amber"),
        ("main.cpp", "输入的源文件名称", "确保终端当前目录\n里确实有这个文件", "slate"),
        ("-o main", "指定输出程序名", "Windows 生成 `main.exe`\n不写则默认叫 `a.out`", "pink"),
    ]
    cw, ch = 368, 134
    for i, (flag, title, desc, tn) in enumerate(exps):
        col, row = i % 3, i // 3
        cx = 64 + col * (cw + 24)
        cy = 310 + row * (ch + 18)
        add_card(s, cx, cy, cw, ch, tone="white", radius=14, accent_left=T.TONES[tn]["strong"])
        add_chip(s, cx + 18, cy + 16, min(176, max(82, len(flag) * 11 + 30)), 32, flag, tone=tn, size=16)
        add_text(s, cx + 20, cy + 54, cw - 36, 26, title, size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx + 20, cy + 82, cw - 36, 44, desc, size=16.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)

    add_callout(
        s, 64, 604, T.CONTENT_W, 54,
        "编译零报错后运行：macOS / Linux 输入 `./main`  ·  Windows PowerShell 输入 `.\\main.exe`",
        tone="mint", size=19,
    )
    _ftr(s, 4)


# =====================================================================
# Slide 05 · 推荐环境与三步自测法
# =====================================================================
def slide_05_env_setup(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 编译与骨架", "新手推荐编程环境与三步工作流")

    envs = [
        ("01", "Windows 电脑", "Dev-C++ / VS Code", [
            "入门最省心：小熊猫 Dev-C++",
            "一键编译运行，自带 `g++`",
            "考场环境贴近 CSP-J/S",
            "进阶推荐：VS Code + MinGW",
        ], "sky"),
        ("02", "macOS 电脑", "Homebrew + VS Code", [
            "终端安装：`brew install gcc`",
            "支持完整 `<bits/stdc++.h>`",
            "编译命令用 `g++-15`",
            "勿混淆苹果自带 `clang++`",
        ], "violet"),
        ("03", "暂不安装环境", "洛谷 / 在线 IDE", [
            "打开浏览器就能写代码",
            "适合第一周先建立手感",
            "直接点击提交看评测结果",
            "长期练习仍建议本地编译",
        ], "mint"),
    ]
    cw = 368
    for idx, (num, tit, sub, items, tn) in enumerate(envs):
        cx = 64 + idx * (cw + 24)
        add_card(s, cx, 154, cw, 314, tone="white", radius=16, accent_top=T.TONES[tn]["strong"])
        add_badge_title_row(s, cx + 22, 178, cw - 40, num, tit, tone=tn, r=19, num_size=17, title_size=23)
        add_chip(s, cx + 22, 230, cw - 44, 34, sub, tone=tn, size=16.5)
        add_bullets(s, cx + 22, 282, cw - 40, 166, items, size=19, bullet_color=T.TONES[tn]["strong"], space_after=10, line_spacing=1.34)

    # 下方三步终端自测流
    add_card(s, 64, 494, T.CONTENT_W, 154, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 92, 510, 400, 30, "每次做题的黄金三步自测法", size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_arrow(s, 398, 590, 444, 590, T.PRIMARY, 2.6)
    add_arrow(s, 780, 590, 826, 590, T.PRIMARY, 2.6)
    add_flow_node(s, 92, 550, 302, 78, "1. 写完先保存", "检查括号配对与分号（Ctrl/Cmd+S）", tone="sky", title_size=19, sub_size=16)
    add_flow_node(s, 448, 550, 328, 78, "2. 编译清零警告", "出现 error/warning 先逐条修完", tone="amber", title_size=19, sub_size=16)
    add_flow_node(s, 830, 550, 358, 78, "3. 运行测样例 + 边界", "多试 0、负数、最大值后再提交", tone="mint", title_size=19, sub_size=16)
    _ftr(s, 5)


# =====================================================================
# Slide 06 · 最小 C++ 程序：Hello World
# =====================================================================
def slide_06_hello_world(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 编译与骨架", "第一个程序：亲手跑通 Hello World")

    cb_h = add_code_box(
        s, 64, 156, 680, HELLO_CODE,
        title="hello.cpp", hl_lines=[5],
        size_px=19.0, line_h_px=30.0, head_h=CB_HEAD, pad_y=14, title_size=CB_TIT,
    )

    term_y = 156 + cb_h + 18
    term_card_h = 644 - term_y
    add_card(s, 64, term_y, 680, term_card_h, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 90, term_y + 14, 628, 28, "终端实操命令与运行结果", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_code_box(
        s, 88, term_y + 50, 632,
        ["g++-15 -std=c++17 -O2 -Wall -Wextra hello.cpp -o hello", "./hello", "Hello, World!"],
        title="terminal", hl_lines=[3],
        size_px=17.5, line_h_px=26.5, head_h=30, pad_y=9, show_ln=False, title_size=15.5,
    )

    _dual_cards(
        s, 768, 156, 448, 488, 20,
        ("01", "先注意 3 个细节", [
            "所有标点必须是**英文半角**",
            "每条语句末尾都要加分号 `;`",
            "C++ **严格区分大小写**",
            "`cout` 不能写成 `Cout`",
        ], "sky"),
        ("02", "这一页只要记住", [
            "第 5 行把引号内文字打印出来",
            "`'\\n'` 表示**换到下一行**",
            "先跑通这 7 行，就迈过第一步",
            "改引号里的字，试试打印你的名字",
        ], "mint"),
    )
    _ftr(s, 6)


# =====================================================================
# Slide 07 · 逐行解剖最小程序骨架
# =====================================================================
def slide_07_skeleton_anatomy(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 编译与骨架", "逐行解剖：最小 C++ 程序由哪 5 块组成？")

    add_code_box(
        s, 64, 160, 560, SKELETON_CODE,
        title="skeleton.cpp", hl_lines=[1, 2, 3, 7],
        size_px=18.0, line_h_px=31.0, head_h=CB_HEAD, pad_y=16, title_size=CB_TIT,
    )
    add_callout(
        s, 64, 496, 560, 128,
        "书写风格约定（全课程统一）\n"
        "左大括号 `{` 另起一行（Allman 风格）\n"
        "大括号内统一缩进 4 个半角空格",
        tone="violet", size=19, align=PP_ALIGN.CENTER,
    )

    add_table(
        s, 648, 160, 568, 464,
        ["代码片段", "通俗作用"],
        [
            ["#include <bits/stdc++.h>", "竞赛万能头文件，\n常用输入输出与工具一次拿齐"],
            ["using namespace std;", "默认使用标准库名字，\n不必总写 std::cout"],
            ["int main()", "程序的唯一起点，\n运行后从这里开始执行"],
            ["{ ... }", "把 main 的指令打包起来，\n左右大括号必须成对出现"],
            ["return 0;", "告诉系统“正常结束”，\n缺省或非 0 可能报错"],
        ],
        col_widths=[288, 280],
        header_size=19, cell_size=17,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False],
    )
    _ftr(s, 7)


# =====================================================================
# Slide 08 · 变量：贴标签的内存小格子
# =====================================================================
def slide_08_var_boxes(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 变量与赋值", "变量是什么？贴上标签的内存小格子")

    add_card(s, 64, 152, T.CONTENT_W, 246, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 92, 170, 1080, 32, "电脑内存（RAM）就像一排带编号的储物柜，声明变量 = 申请格子 + 贴标签",
        size=21, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    _mem_box(s, 102, 224, 186, 146, "int score", "95", tone="sky", sub="地址示例 0x100", val_size=34)
    _mem_box(s, 336, 224, 186, 146, "int hp", "100", tone="mint", sub="地址示例 0x104", val_size=34)
    _mem_box(s, 570, 224, 186, 146, "double pi", "3.14", tone="violet", sub="地址示例 0x108", val_size=30)
    _mem_box(s, 804, 224, 186, 146, "char ch", "'A'", tone="amber", sub="地址示例 0x110", val_size=34)
    _mem_box(s, 1038, 224, 138, 146, "未分配", "…", tone="slate", sub="空闲格子", val_size=30)

    # 下半部分 3 个核心要素
    items = [
        ("01", "类型（格子多大）", "`int` 占 4 格整数空间，\n`double` 能装小数，\n`char` 专门装单个字符。", "sky"),
        ("02", "名字（贴纸标签）", "以后不用背复杂地址，\n直接喊 `score` 就能找到\n里面存放的数值。", "violet"),
        ("03", "值（格内物品）", "变量叫“变”量，\n就是里面的东西\n**随时可以换成新值**。", "mint"),
    ]
    cw = 368
    for idx, (num, tit, desc, tn) in enumerate(items):
        cx = 64 + idx * (cw + 24)
        add_card(s, cx, 420, cw, 168, tone="white", radius=16, accent_left=T.TONES[tn]["strong"])
        add_badge_title_row(s, cx + 20, 434, cw - 36, num, tit, tone=tn, r=18, num_size=16, title_size=21.5)
        add_text(s, cx + 24, 480, cw - 44, 96, desc, size=18.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.26)

    add_callout(
        s, 64, 604, T.CONTENT_W, 54,
        "先声明、后使用：变量必须先写出类型与名字（如 `int a = 0;`），编译器才知道给它留多大的格子。",
        tone="sky", size=19,
    )
    _ftr(s, 8)


# =====================================================================
# Slide 09 · 声明、初始化与未初始化脏值
# =====================================================================
def slide_09_init_garbage(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 变量与赋值", "声明 vs 初始化：小心格子里残留的脏值！")

    cards = [
        ("局部未初始化", "int x;", "???", "pink", "函数内申请格子但没清空\n里面残留随机垃圾值！\n直接参与计算必出玄学错误"),
        ("局部显式初始化", "int x = 0;", "0", "mint", "申请格子的同时立刻放进 0\n干净、确定、随时放心累加\n好习惯：`int sum = 0;`"),
        ("全局变量默认清零", "int g;  // main 外", "0", "sky", "写在 `main()` 外面的全局变量\n系统启动时自动全部置为 0\n竞赛开大数组常用此特性"),
    ]
    cw = 368
    for idx, (tit, code_line, val, tn, desc) in enumerate(cards):
        cx = 64 + idx * (cw + 24)
        add_card(s, cx, 154, cw, 316, tone="white", radius=16, accent_top=T.TONES[tn]["strong"])
        add_chip(s, cx + 22, 174, cw - 44, 34, tit, tone=tn, size=17)
        _mini_code_strip(s, cx + 22, 222, cw - 44, 42, code_line, tone=tn, size=18)
        _mem_box(s, cx + 96, 270, 176, 94, "x" if idx < 2 else "g", val, tone=tn, val_size=30)
        add_text(s, cx + 20, 372, cw - 40, 88, desc, size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    add_table(
        s, 64, 494, T.CONTENT_W, 152,
        ["声明位置", "不写初值时里面是什么？", "建议写法"],
        [
            ["`main()` 或函数内部（局部）", "未确定的随机脏值（使用它属于未定义行为）", "养成习惯直接写 `= 0` 或 `= 1`"],
            ["`main()` 外部（全局）", "系统自动清零（整数 0 / 小数 0.0 / 布尔 false）", "大数组放全局：不爆栈、自动清零"],
        ],
        col_widths=[340, 444, 368],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    _ftr(s, 9)


# =====================================================================
# Slide 10 · 赋值 `=` 不是数学等号！
# =====================================================================
def slide_10_assignment(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 变量与赋值", "赋值 `=` 不是数学等号：先算右边，再覆盖左边")

    steps = [
        ("第 1 步", "int x = 3;", "3", "—", "sky", "申请 x，放入 3"),
        ("第 2 步", "x = x + 2;", "5", "—", "violet", "先算 3+2=5\n再覆盖回 x"),
        ("第 3 步", "int y = x;", "5", "5", "mint", "把 x 的值\n复印一份给 y"),
        ("第 4 步", "x = 10;", "10", "5", "amber", "x 换成 10\ny 仍是独立的 5"),
    ]
    cw = 264
    gap = 32
    for i in range(3):
        ax1 = 64 + i * (cw + gap) + cw + 2
        ax2 = ax1 + gap - 4
        add_arrow(s, ax1, 316, ax2, 316, T.PRIMARY, 2.6)

    for i, (st, code, xv, yv, tn, note) in enumerate(steps):
        cx = 64 + i * (cw + gap)
        add_card(s, cx, 156, cw, 318, tone="white", radius=16, accent_top=T.TONES[tn]["strong"])
        add_chip(s, cx + 18, 174, 96, 30, st, tone=tn, size=16)
        _mini_code_strip(s, cx + 18, 214, cw - 36, 40, code, tone=tn, size=17.5)
        _mem_box(s, cx + 18, 266, 108, 114, "x", xv, tone=tn if i != 2 else "slate", val_size=28)
        _mem_box(s, cx + 138, 266, 108, 114, "y", yv, tone="mint" if i >= 2 else "slate", val_size=28)
        add_text(s, cx + 14, 396, cw - 28, 66, note, size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # 底部强对比：= 与 ==
    add_card(s, 64, 502, 560, 146, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 518, 510, 32, "`=`  赋值运算符（动手的动作）", size=21, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 92, 556, 510, 74, "读作“把右边的值放进左边格子里”。\n`x = x + 1` 在数学里无解，在 C++ 里非常合法！", size=18.5, color=T.TEXT, line_spacing=1.34)

    add_card(s, 656, 502, 560, 146, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 518, 510, 32, "`==`  相等比较符（提问的问题）", size=21, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 684, 556, 510, 74, "读作“左边和右边是不是一样大？”，不改变任何格子。\n下一讲 `Pre-02` 的 `if` 判断会天天用到它！", size=18.5, color=T.TEXT, line_spacing=1.34)
    _ftr(s, 10)


# =====================================================================
# Slide 11 · 复合赋值与自增自减
# =====================================================================
def slide_11_compound_inc(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 变量与赋值", "让代码更简洁：复合赋值与自增自减")

    add_table(
        s, 64, 156, 552, 344,
        ["简写", "完全等价于", "若 x 原为 10"],
        [
            ["x += 5", "x = x + 5", "x 变为 15"],
            ["x -= 3", "x = x - 3", "x 变为 7"],
            ["x *= 2", "x = x * 2", "x 变为 20"],
            ["x /= 4", "x = x / 4", "x 变为 2（截断）"],
            ["x %= 3", "x = x % 3", "x 变为 1"],
        ],
        col_widths=[146, 206, 200],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, True, False],
    )
    add_callout(
        s, 64, 522, 552, 122,
        "小贴士：`x *= a + b;` 等价于 `x = x * (a + b);`\n右边整个表达式会先算完，再与左边相乘！",
        tone="amber", size=18.5, align=PP_ALIGN.CENTER,
    )

    # 右侧：i++ 与 ++i 对比过程图
    add_card(s, 640, 156, 576, 488, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 668, 174, 520, 32, "`i++` 与 `++i` 到底有什么区别？（初始 `i = 5`）", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 卡片 A: 后置 i++
    add_card(s, 664, 222, 528, 174, tone="sky", radius=14)
    add_chip(s, 682, 236, 178, 32, "a = i++;  先用后加", tone="sky", size=16.5)
    add_arrow(s, 846, 326, 872, 326, T.PRIMARY, 2.2)
    add_flow_node(s, 682, 286, 162, 80, "1. 交出旧值", "a 收到 5", tone="white", title_size=18, sub_size=16)
    add_flow_node(s, 876, 286, 146, 80, "2. i 加 1", "i 变成 6", tone="white", title_size=18, sub_size=16)
    _mem_box(s, 1038, 266, 138, 106, "结果", "a=5, i=6", tone="sky", val_size=20)

    # 卡片 B: 前置 ++i
    add_card(s, 664, 412, 528, 174, tone="violet", radius=14)
    add_chip(s, 682, 426, 178, 32, "a = ++i;  先加后用", tone="violet", size=16.5)
    add_arrow(s, 846, 516, 872, 516, T.TONES["violet"]["strong"], 2.2)
    add_flow_node(s, 682, 476, 162, 80, "1. i 先加 1", "i 变成 6", tone="white", title_size=18, sub_size=16)
    add_flow_node(s, 876, 476, 146, 80, "2. 交出新值", "a 收到 6", tone="white", title_size=18, sub_size=16)
    _mem_box(s, 1038, 456, 138, 106, "结果", "a=6, i=6", tone="violet", val_size=20)

    add_text(
        s, 666, 602, 524, 30,
        "单独写一行时效果相同；本课程循环增量统一写 `i++`。",
        size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    _ftr(s, 11)


# =====================================================================
# Slide 12 · 命名规则与常见关键字
# =====================================================================
def slide_12_naming_rules(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 变量与赋值", "起名有规矩：合法标识符与竞赛命名习惯")

    add_card(s, 64, 154, 560, 492, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 176, 512, "01", "C++ 变量命名 4 条铁律", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(
        s, 90, 232, 506, 178,
        [
            "只能含**英文字母、数字、下划线**",
            "**不能以数字开头**（如 `2a` 报错）",
            "**严格区分大小写**（`n` 与 `N` 不同）",
            "**不能撞上关键字**（如 `int`、`return`）",
        ],
        size=19.5, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.32,
    )
    add_table(
        s, 88, 412, 512, 212,
        ["示例", "合法?", "原因说明"],
        [
            ["score1", "√", "字母开头 + 数字"],
            ["2score", "×", "不能以数字开头"],
            ["my score", "×", "不能包含空格"],
            ["double", "×", "语言保留关键字"],
        ],
        col_widths=[146, 86, 280],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "pink", "pink", "pink"],
        col_code=[True, False, False],
    )

    add_card(s, 656, 154, 560, 492, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 176, 512, "02", "竞赛常用命名与防撞名表", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(
        s, 682, 232, 506, 166,
        [
            "常用变量：`ans` 答案、`cnt` 计数、`sum` 总和",
            "临时交换用 `tmp`，规模上限用 `Maxn`",
            "尽量见名知意，别全篇 `a, b, c, d`",
            "小心与 `std` 库重名导致编译失败！",
        ],
        size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.32,
    )
    add_table(
        s, 680, 412, 512, 212,
        ["容易撞名", "冲突来源", "推荐改名"],
        [
            ["find", "标准函数 std::find", "Find"],
            ["next", "标准函数 std::next", "nex / nx"],
            ["y1", "数学库函数", "yy1 / row1"],
            ["hash", "标准模板 std::hash", "hs / h"],
        ],
        col_widths=[126, 224, 162],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        col_code=[True, False, True],
    )
    _ftr(s, 12)


# =====================================================================
# Slide 13 · 五大基础数据类型总览表
# =====================================================================
def slide_13_five_types(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 数据类型", "五大基础数据类型总览：选对盒子才不出错")

    add_table(
        s, 64, 158, T.CONTENT_W, 356,
        ["类型名", "字节", "范围 / 精度（约）", "字面量示例", "典型用途"],
        [
            ["int", "4", "-2.1 × 10^{9} 到 2.1 × 10^{9}", "42, -7, 0", "常规计数、下标、小整数"],
            ["long long", "8", "-9.2 × 10^{18} 到 9.2 × 10^{18}", "10000000000LL", "大数累加、乘法防溢出"],
            ["double", "8", "约 15 到 16 位有效数字", "3.14, 5.0", "小数、除法、温度与几何"],
            ["char", "1", "1 个 ASCII 字符（小整数）", "'A', '0', '\\n'", "单个字母、数字字符、符号"],
            ["bool", "1", "只有 true(1) 与 false(0)", "true, false", "判断条件、标记开关"],
        ],
        col_widths=[160, 88, 358, 226, 320],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, False, False, True, False],
    )

    add_card(s, 64, 536, 560, 110, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 92, 550, 510, 28, "竞赛常用简写：typedef long long ll;", size=19.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 92, 584, 510, 48, "写完这一行，后面就能用简短的 `ll` 代替 `long long`！", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25)

    add_card(s, 656, 536, 560, 110, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 684, 550, 510, 28, "一眼选型经验法则", size=19.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 684, 584, 510, 48, "结果可能超过 `2 × 10^{9}`？别犹豫，直接上 `ll`！", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25)
    _ftr(s, 13)


# =====================================================================
# Slide 14 · 整数与小数在内存里占多少字节？
# =====================================================================
def slide_14_memory_layout(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 数据类型", "内存字节直观对比：为什么范围差这么多？")

    add_card(s, 64, 154, T.CONTENT_W, 424, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 172, 1080, 30, "1 字节（Byte）= 8 个二进制位（bit），每多 1 位，能表示的状态数就翻 1 倍！", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    def _byte_row(y, name, count, tone, note, sub_labels=None):
        add_text(s, 92, y, 168, 56, name, size=21, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        sx = 282
        bw, gap = 72, 8
        for i in range(count):
            tkey = tone[i] if isinstance(tone, list) else tone
            tn = T.TONES[tkey]
            cx = sx + i * (bw + gap)
            add_rect(s, cx, y, bw, 56, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=10)
            txt = sub_labels[i] if sub_labels else f"B{i + 1}"
            add_text(s, cx, y, bw, 56, txt, size=16.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, 934, y, 256, 56, note, size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)

    _byte_row(228, "char / bool", 1, "mint", "1 字节 = 8 位\n2^{8} = 256 种状态")
    _byte_row(308, "int", 4, "sky", "4 字节 = 32 位\n1 符号位 + 31 数值位")
    _byte_row(388, "long long", 8, "violet", "8 字节 = 64 位\n1 符号位 + 63 数值位")
    _byte_row(
        468, "double", 8,
        ["pink", "amber", "amber", "sky", "sky", "sky", "sky", "sky"],
        "8 字节（IEEE 754 示意）\n符号 + 指数 + 尾数",
        ["符号", "指数", "指数", "尾数", "尾数", "尾数", "尾数", "尾数"],
    )

    add_text(
        s, 282, 536, 780, 26,
        "注：double 实际为 1 位符号 + 11 位指数 + 52 位尾数（上图按结构示意）",
        size=16, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    add_callout(
        s, 64, 598, T.CONTENT_W, 56,
        "`int` 最大值是 `2^{31} - 1 = 2147483647`（约 21 亿）；`long long` 最大值是 `2^{63} - 1`（约 9.2 × 10^{18}）",
        tone="sky", size=19,
    )
    _ftr(s, 14)


# =====================================================================
# Slide 15 · int 溢出回绕圆环图（核心原生矢量图）
# =====================================================================
def slide_15_int_overflow_ring(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 数据类型", "int 溢出回绕：当 21 亿“里程表”再加 1")

    add_card(s, 64, 152, 608, 496, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 168, 552, 30, "32 位有符号 int 数值圆环示意（补码常见回绕行为）", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    cx, cy, R = 368, 434, 136
    # 底环
    add_circle(s, cx, cy, R, fill=None, border=T.PRIMARY_LIGHT, border_w=10.0)
    # 顶部红线裂口标记（溢出边界）
    add_line(s, cx, cy - R - 20, cx, cy - R + 22, T.TONES["pink"]["strong"], 4.2, dash=True)
    # +1 箭头提示（从右上 INT_MAX 跨向左上 INT_MIN）
    add_arrow(s, cx + 44, cy - R - 28, cx - 44, cy - R - 28, T.TONES["pink"]["strong"], 3.0)
    add_chip(s, cx - 56, cy - R - 68, 112, 30, "+1 跨界!", tone="pink", size=16)

    # 圆环节点（先底后顶，严格对称）
    pts = [
        (cx, cy + R, "0", "mint", 34),
        (cx + R * 0.87, cy + R * 0.5, "1, 2, ...", "sky", 36),
        (cx + R * 0.96, cy - R * 0.30, "10^{9}", "sky", 34),
        (cx + 86, cy - R + 22, "INT_MAX", "amber", 44),
        (cx - 86, cy - R + 22, "INT_MIN", "pink", 44),
        (cx - R * 0.96, cy - R * 0.30, "-10^{9}", "slate", 34),
        (cx - R * 0.87, cy + R * 0.5, "-2, -1", "slate", 36),
    ]
    for nx, ny, lbl, tn, nr in pts:
        add_circle(s, nx, ny, nr, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=2.2)
        add_text(s, nx - nr, ny - nr, 2 * nr, 2 * nr, lbl, size=16, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 环内核心等式
    add_text(s, cx - 108, cy - 36, 216, 76, "2147483647\n+ 1  →\n-2147483648", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.22)

    # 右侧解释双卡
    _dual_cards(
        s, 696, 152, 520, 496, 18,
        ("01", "为什么会从最大变成最小负数？", [
            "`int` 只有 32 个二进制位，装不下 `2^{31}`",
            "常见补码机器下最高位翻转成**符号位 1**",
            "2147483647 的二进制加 1 后直接跨过边界",
            "注意：C++ 中有符号溢出属**未定义行为 (UB)**",
        ], "pink"),
        ("02", "比赛里怎么一眼避开溢出？", [
            "看见题目范围 `10^{9}` 相加/相乘，直接开 `ll`",
            "累加和超过 `2 × 10^{9}`，累加器必须用 `ll`",
            "`int` 最大 `2.1 × 10^{9}`，记住这个**红线**",
            "更极端（超 `9 × 10^{18}`）需高精度或 `__int128`",
        ], "mint"),
    )
    _ftr(s, 15)


# =====================================================================
# Slide 16 · 乘法先爆 int 再赋 ll 的隐蔽陷阱
# =====================================================================
def slide_16_mult_overflow(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 数据类型", "隐蔽大坑：int 相乘先爆掉，再赋给 long long！")

    # 上方错误管道图
    add_card(s, 64, 156, T.CONTENT_W, 188, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_chip(s, 92, 174, 344, 34, "× 错误写法：ll ans = a * b;", tone="pink", size=17)
    add_arrow(s, 294, 266, 336, 266, T.TONES["pink"]["strong"], 2.6)
    add_arrow(s, 578, 266, 620, 266, T.TONES["pink"]["strong"], 2.6)
    add_arrow(s, 862, 266, 904, 266, T.TONES["pink"]["strong"], 2.6)
    add_flow_node(s, 92, 224, 198, 86, "a = 10^{5}, b = 10^{5}", "两个 int 盒子", tone="white", title_size=18, sub_size=16)
    add_flow_node(s, 340, 224, 234, 86, "先按 32 位计算", "10^{10} 塞不进 int!", tone="pink", title_size=18.5, sub_size=16)
    add_flow_node(s, 624, 224, 234, 86, "中间值已损坏", "变为 1410065408", tone="pink", title_size=18.5, sub_size=16)
    add_flow_node(s, 908, 224, 276, 86, "再装进 ll 盒子", "太晚了！错值进 ans", tone="white", title_size=18.5, sub_size=16)

    # 下方正确管道图
    add_card(s, 64, 364, T.CONTENT_W, 188, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_chip(s, 92, 382, 420, 34, "√ 正确写法：ll ans = 1LL * a * b;", tone="mint", size=17)
    add_arrow(s, 294, 474, 336, 474, T.TONES["mint"]["strong"], 2.6)
    add_arrow(s, 578, 474, 620, 474, T.TONES["mint"]["strong"], 2.6)
    add_arrow(s, 862, 474, 904, 474, T.TONES["mint"]["strong"], 2.6)
    add_flow_node(s, 92, 432, 198, 86, "1LL (64 位)", "从左往右先升位", tone="white", title_size=18, sub_size=16)
    add_flow_node(s, 340, 432, 234, 86, "1LL * a → ll", "拓宽成 64 位通道", tone="mint", title_size=18.5, sub_size=16)
    add_flow_node(s, 624, 432, 234, 86, "(1LL * a) * b", "精确算出 10^{10}", tone="mint", title_size=18.5, sub_size=16)
    add_flow_node(s, 908, 432, 276, 86, "安全存入 ans", "ans = 10000000000", tone="white", title_size=18.5, sub_size=16)

    add_callout(
        s, 64, 574, T.CONTENT_W, 74,
        "口诀：表达式**先看自身类型算完，最后才赋值**！\n"
        "也可以写成 `(ll)a * b`，或更省心——直接把 `a, b` 本身就声明成 `ll`！",
        tone="amber", size=19,
    )
    _ftr(s, 16)


# =====================================================================
# Slide 17 · double 浮点数与 bool 布尔值
# =====================================================================
def slide_17_double_bool(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 数据类型", "小数与真假：double 精度误差与 bool 规则")

    add_card(s, 64, 154, 560, 492, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 88, 176, 512, "01", "double：能存小数但有舍入误差", tone="violet", r=19, num_size=17, title_size=22.5)
    add_bullets(
        s, 90, 232, 506, 176,
        [
            "占 8 字节，约 **15–16 位有效数字**",
            "日常小数首选 `double`，少用 `float`",
            "二进制存不住 `0.1`，会带极小误差",
            "别直接用 `==` 比较两个小数！",
        ],
        size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.34,
    )
    _mini_code_strip(s, 90, 424, 508, 48, "0.1 + 0.2 == 0.30000000000000004", tone="pink", size=17)
    add_text(s, 90, 482, 508, 28, "（直接判 `0.1 + 0.2 == 0.3` 结果竟然是假！）", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _mini_code_strip(s, 90, 526, 508, 48, "fabs(a - b) < 1e-9   // 安全判等", tone="mint", size=17.5)
    add_text(s, 90, 586, 508, 38, "差值小于 `10^{-9}`（十亿分之一），就认为它俩相等。", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 154, 560, 492, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 176, 512, "02", "bool：非零即真，零即为假", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(
        s, 682, 232, 506, 156,
        [
            "只有两个值：`true`（真）和 `false`（假）",
            "输出时：`true` 打出 `1`，`false` 打出 `0`",
            "任何**非 0 数**转 `bool` 都是 `true`",
            "只有 **`0`** 转 `bool` 才是 `false`",
        ],
        size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34,
    )
    add_table(
        s, 682, 406, 508, 204,
        ["写法", "实际存入的值", "数字输出"],
        [
            ["bool f = true;", "true", "1"],
            ["bool g = 0;", "false", "0"],
            ["bool h = -5;", "true（非零!）", "1"],
            ["bool k = (3 > 5);", "false", "0"],
        ],
        col_widths=[206, 162, 140],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, False, True],
    )
    _ftr(s, 17)


# =====================================================================
# Slide 18 · char 字符与 ASCII 码初窥
# =====================================================================
def slide_18_char_ascii(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 数据类型", "char 字符的秘密：电脑只存它的 ASCII 编号")

    add_card(s, 64, 154, T.CONTENT_W, 186, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 170, 1080, 30, "必背 3 段连续的 ASCII 码表（字符本质上就是 1 个小整数！）", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    blocks = [
        ("数字字符", "'0' → '9'", "48 → 57", "sky", "共 10 个连续"),
        ("大写字母", "'A' → 'Z'", "65 → 90", "violet", "共 26 个连续"),
        ("小写字母", "'a' → 'z'", "97 → 122", "mint", "共 26 个连续"),
        ("常见空白", "' ' / '\\n'", "32 / 10", "amber", "空格与换行符"),
    ]
    bw = 256
    for i, (tit, rng, code, tn, sub) in enumerate(blocks):
        bx = 92 + i * (bw + 24)
        add_card(s, bx, 212, bw, 110, tone=tn, radius=12)
        add_text(s, bx + 12, 222, bw - 24, 24, tit, size=16.5, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, bx + 12, 250, bw - 24, 34, f"{rng}  ({code})", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, bx + 12, 288, bw - 24, 24, sub, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方左右双卡：字符算术 + 单双引号区别
    add_card(s, 64, 366, 560, 276, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 386, 512, "01", "字符加减法 3 个神技", tone="mint", r=18, num_size=16, title_size=22)
    add_table(
        s, 88, 438, 512, 184,
        ["表达式", "计算过程", "结果"],
        [
            ["'7' - '0'", "55 - 48", "整数 7"],
            ["'a' - 'A'", "97 - 65", "差值 32"],
            ["char('A' + 3)", "65 + 3 = 68", "字符 'D'"],
        ],
        col_widths=[186, 176, 150],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, False, False],
    )

    add_card(s, 656, 366, 560, 276, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 386, 512, "02", "单引号 'A' vs 双引号 \"A\"", tone="pink", r=18, num_size=16, title_size=22)
    add_bullets(
        s, 682, 444, 506, 172,
        [
            "`'A'`：用**单引号**，是单个 `char` 字符",
            "`\"A\"`：用**双引号**，是字符串（含结束符 `'\\0'`）",
            "`char c = 'A';` 正确；`char c = \"A\";` 报错！",
            "空字符 `'\\0'` 的 ASCII 码是 `0`",
        ],
        size=19, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.34,
    )
    _ftr(s, 18)


# =====================================================================
# Slide 19 · 五大算术运算符与优先级
# =====================================================================
def slide_19_operators_prec(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 运算与取模", "五大算术运算符与优先级阶梯")

    add_table(
        s, 64, 156, 616, 390,
        ["符号", "含义", "示例", "结果"],
        [
            ["+", "加法", "7 + 3", "10"],
            ["-", "减法", "7 - 3", "4"],
            ["*", "乘法（星号）", "7 * 3", "21"],
            ["/", "除法（见下页）", "7 / 3", "2"],
            ["%", "取模（求余数）", "7 % 3", "1"],
        ],
        col_widths=[90, 200, 176, 150],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, False, True, True],
    )

    add_callout(
        s, 64, 570, 616, 74,
        "特别提醒：C++ 里**没有**乘方运算符 `^`！\n"
        "平方写 `x * x`，幂次用 `pow` 或循环（`^` 是按位异或）。",
        tone="pink", size=18.5,
    )

    # 右侧优先级阶梯（自上而下从高到低）
    add_card(s, 704, 156, 512, 488, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 728, 174, 464, 30, "运算优先级阶梯（越靠上越先算）", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    rungs = [
        ("第 1 级（最高）", "( )", "圆括号最优先", "sky"),
        ("第 2 级", "+ - ++ --", "正负号与自增自减", "violet"),
        ("第 3 级", "* / %", "乘除取模（左→右）", "mint"),
        ("第 4 级", "+ -", "加减（左→右）", "amber"),
        ("第 5 级（最低）", "= += -=", "最后才把结果存进去", "slate"),
    ]
    for i, (lv, ops, desc, tn) in enumerate(rungs):
        ry = 222 + i * 74
        add_card(s, 730, ry, 460, 60, tone=tn, radius=10)
        add_text(s, 744, ry, 136, 60, lv, size=16.5, color=T.TONES[tn]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, 882, ry, 132, 60, ops, size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, 1014, ry, 166, 60, desc, size=16, color=T.TEXT_SUB, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15)

    add_text(s, 728, 598, 464, 30, "不确定先算谁？直接套上圆括号 `()`，零失误！", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    _ftr(s, 19)


# =====================================================================
# Slide 20 · 整数除法截断 vs 实数除法
# =====================================================================
def slide_20_div_trunc(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 运算与取模", "整数除法向零截断：为什么 5 / 9 等于 0？")

    # 上方数轴可视化：向零截断
    add_card(s, 64, 152, T.CONTENT_W, 212, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 168, 1096, 30, "C++ 整数除法规则：**直接砍掉小数部分（向 0 截断）**，不是四舍五入，也不是向下取整！", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 数轴主线
    y_ax = 278
    add_arrow(s, 130, y_ax, 1150, y_ax, T.TEXT_MUTED, 2.4)
    # 刻度 -4 .. 4
    vals = [-4, -3, -2, -1, 0, 1, 2, 3, 4]
    x0, step = 188, 113
    for i, v in enumerate(vals):
        vx = x0 + i * step
        add_line(s, vx, y_ax - 9, vx, y_ax + 9, T.TEXT_MUTED, 2.0)
        add_text(s, vx - 20, y_ax + 14, 40, 24, str(v), size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 3 个跳跃标记：-7/2 (-3.5 -> -3), 5/9 (0.56 -> 0), 7/2 (3.5 -> 3)
    markers = [
        (-3.5, -3, "-7 / 2 = -3", "pink"),
        (0.556, 0, "5 / 9 = 0", "amber"),
        (3.5, 3, "7 / 2 = 3", "sky"),
    ]
    for real_v, trunc_v, lbl, tn in markers:
        rx = x0 + (real_v + 4) * step
        tx = x0 + (trunc_v + 4) * step
        add_circle(s, rx, y_ax, 7, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=2.0)
        add_circle(s, tx, y_ax, 8.5, fill=T.TONES[tn]["strong"], border=T.WHITE, border_w=1.8)
        add_arrow(s, rx, y_ax - 22, tx, y_ax - 22, T.TONES[tn]["strong"], 2.4)
        add_chip(s, (rx + tx) / 2 - 72, y_ax - 62, 144, 30, lbl, tone=tn, size=16)

    # 下方左右双卡对比
    add_card(s, 64, 386, 560, 260, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 406, 512, "×", "两边都是整数 → 整除截断", tone="pink", r=18, num_size=18, title_size=22)
    add_table(
        s, 88, 456, 512, 166,
        ["表达式", "结果", "说明"],
        [
            ["5 / 9", "0", "直接砍掉小数变 0"],
            ["double x = 7 / 2;", "3.0", "先整除得 3，再转小数!"],
            ["5 / 9 * 100", "0", "第一步已经归零"],
        ],
        col_widths=[220, 86, 206],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
    )

    add_card(s, 656, 386, 560, 260, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 406, 512, "√", "至少一边是小数 → 实数除法", tone="mint", r=18, num_size=18, title_size=22)
    add_table(
        s, 680, 456, 512, 166,
        ["表达式", "结果", "推荐写法"],
        [
            ["5.0 / 9", "0.5556", "字面量直接带 .0"],
            ["1.0 * a / b", "a/b 小数", "变量前乘 1.0 升位"],
            ["(double)a / b", "a/b 小数", "显式强转其中一方"],
        ],
        col_widths=[206, 118, 188],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )
    _ftr(s, 20)


# =====================================================================
# Slide 21 · 取模运算 `%`：求余数与常见用途
# =====================================================================
def slide_21_modulo(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 运算与取模", "取模 `%`：专门抓“除完剩下的余数”")

    # 上方直观等式拆解卡
    add_card(s, 64, 154, T.CONTENT_W, 178, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 172, 1096, 30, "17 颗糖分给 5 个小朋友：每人分 3 颗（商），还剩 2 颗（余数）", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    parts = [
        ("17", "被除数", "slate", 120),
        ("=", "", None, 40),
        ("5", "除数", "sky", 110),
        ("×", "", None, 40),
        ("3", "商：17 / 5", "violet", 160),
        ("+", "", None, 40),
        ("2", "余数：17 % 5", "mint", 180),
    ]
    px = 266
    for val, lbl, tn, pw in parts:
        if tn is None:
            add_text(s, px, 224, pw, 62, val, size=32, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        else:
            add_rect(s, px, 222, pw, 66, fill=T.TONES[tn]["fill"], border=T.TONES[tn]["strong"], border_w=2.0, radius=12)
            add_text(s, px, 222, pw, 66, val, size=30, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            add_text(s, px - 10, 294, pw + 20, 24, lbl, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        px += pw + 10

    # 下方三大用途 + 负数余数提示
    uses = [
        ("01", "判断奇偶", "x % 2 == 0", "余 0 是偶数，\n非 0 是奇数（负数也适用\n注意写 `!= 0`）。", "sky"),
        ("02", "截取末尾数位", "x % 10", "除以 10 的余数\n恰好就是个位数字；\n`x % 100` 取后两位。", "violet"),
        ("03", "周期循环", "(d + k) % 7", "星期几、钟表转圈\n每满 7 或 24 就\n自动回到起点 0。", "mint"),
    ]
    cw = 368
    for idx, (num, tit, expr, desc, tn) in enumerate(uses):
        cx = 64 + idx * (cw + 24)
        add_card(s, cx, 356, cw, 212, tone="white", radius=16, accent_left=T.TONES[tn]["strong"])
        add_badge_title_row(s, cx + 20, 376, cw - 36, num, tit, tone=tn, r=18, num_size=16, title_size=22)
        _mini_code_strip(s, cx + 20, 426, cw - 40, 40, expr, tone=tn, size=18)
        add_text(s, cx + 20, 476, cw - 40, 78, desc, size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.30)

    add_callout(
        s, 64, 590, T.CONTENT_W, 58,
        "两条红线：`%` 只能用于**整数**（不能写 `5.0 % 2`），且除数不能为 0；C++ 中 `-7 % 3 = -1`（符号跟被除数）。",
        tone="pink", size=18.5,
    )
    _ftr(s, 21)


# =====================================================================
# Slide 22 · 过程图：三位数拆解百、十、个位
# =====================================================================
def slide_22_digit_flow(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 运算与取模", "过程图：用 `/` 和 `%` 拆解三位数的每一位")

    # 左侧大输入节点
    add_card(s, 64, 154, T.CONTENT_W, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 170, 1096, 30, "核心思想：`/` 砍掉右边低位，`%` 留下右边低位（以 `x = 385` 为例）", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 先画分支箭头
    add_arrow(s, 272, 342, 340, 260, T.TONES["sky"]["strong"], 2.6)
    add_arrow(s, 272, 366, 340, 366, T.TONES["violet"]["strong"], 2.6)
    add_arrow(s, 272, 390, 340, 472, T.TONES["mint"]["strong"], 2.6)

    # 输入节点
    _mem_box(s, 96, 294, 174, 144, "int x", "385", tone="amber", sub="三位数输入", val_size=36)

    # 行 1：百位
    add_arrow(s, 588, 258, 920, 258, T.TONES["sky"]["strong"], 2.4)
    add_flow_node(s, 344, 222, 240, 72, "x / 100", "385 / 100 → 砍掉后 2 位", tone="sky", title_size=20, sub_size=16)
    _mem_box(s, 926, 212, 198, 90, "百位 b", "3", tone="sky", val_size=30)

    # 行 2：十位（两步）
    add_arrow(s, 588, 366, 636, 366, T.TONES["violet"]["strong"], 2.4)
    add_arrow(s, 868, 366, 920, 366, T.TONES["violet"]["strong"], 2.4)
    add_flow_node(s, 344, 330, 240, 72, "x / 10", "385 / 10 = 38（去个位）", tone="violet", title_size=20, sub_size=16)
    add_flow_node(s, 640, 330, 224, 72, "再 % 10", "38 % 10 → 取新末位", tone="violet", title_size=20, sub_size=16)
    _mem_box(s, 926, 320, 198, 90, "十位 s", "8", tone="violet", val_size=30)

    # 行 3：个位
    add_arrow(s, 588, 474, 920, 474, T.TONES["mint"]["strong"], 2.4)
    add_flow_node(s, 344, 438, 240, 72, "x % 10", "385 % 10 → 取最末 1 位", tone="mint", title_size=20, sub_size=16)
    _mem_box(s, 926, 428, 198, 90, "个位 g", "5", tone="mint", val_size=30)

    # 底部重组公式条
    add_callout(
        s, 64, 562, T.CONTENT_W, 84,
        "倒序拼回整数：`rev = g * 100 + s * 10 + b`  →  `5 × 100 + 8 × 10 + 3 = 583`\n"
        "想一想：如果输入是 `120`，`rev` 得到 `21`；若要保留前导零打印 `021`，怎么办？见例题 3！",
        tone="mint", size=19,
    )
    _ftr(s, 22)


# =====================================================================
# Slide 23 · 算术与类型转换小测验
# =====================================================================
def slide_23_expr_quiz(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 运算与取模", "随堂小测：6 个最易手滑的表达式")

    add_table(
        s, 64, 158, T.CONTENT_W, 386,
        ["表达式", "结果类型", "最终结果", "一句话解析"],
        [
            ["7 / 2", "int", "3", "两边都是整数，直接砍掉 .5"],
            ["7 / 2.0", "double", "3.5", "右侧有小数点，触发实数除法"],
            ["5 / 9 * 9", "int", "0", "从左到右先算 5 / 9 = 0，再乘 9 仍是 0"],
            ["10 % 3", "int", "1", "10 = 3 × 3 + 1，余数为 1"],
            ["-7 / 2", "int", "-3", "向 0 截断，不是向下取整到 -4"],
            ["'b' - 'a' + 1", "int", "2", "98 - 97 + 1 = 2（字母表第 2 个）"],
        ],
        col_widths=[220, 150, 156, 626],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, True, False],
    )

    add_callout(
        s, 64, 570, T.CONTENT_W, 74,
        "自检方法：先自己心算每一行，再敲进 `cout` 里验证；\n"
        "遇到错题，回头看一遍第 16、20、21 页——彻底搞懂为什么！",
        tone="sky", size=19,
    )
    _ftr(s, 23)


# =====================================================================
# Slide 24 · cin / cout：零基础最顺手的 I/O
# =====================================================================
def slide_24_cin_cout(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 输入输出", "标准流 cin / cout：看箭头方向就永不写反")

    # 数据流动管道图
    add_card(s, 64, 154, T.CONTENT_W, 206, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 170, 1096, 30, "口诀：箭头指哪边，数据就往哪边流！（`cin >> x` 进变量，`cout << x` 出屏幕）", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    xs = [92, 344, 620, 896]
    ws = [196, 220, 220, 292]
    for i in range(3):
        add_arrow(s, xs[i] + ws[i] + 4, 272, xs[i + 1] - 4, 272, T.PRIMARY if i < 1 else (T.TONES["violet"]["strong"] if i == 1 else T.TONES["mint"]["strong"]), 2.8)
    add_flow_node(s, xs[0], 226, ws[0], 92, "键盘 / 文件", "输入缓冲 `3 5`", tone="slate", title_size=19, sub_size=16)
    add_flow_node(s, xs[1], 226, ws[1], 92, "cin >> a >> b;", "自动跳过空格与换行", tone="sky", title_size=18.5, sub_size=16)
    add_flow_node(s, xs[2], 226, ws[2], 92, "计算与存储", "a=3, b=5, sum=8", tone="violet", title_size=19, sub_size=16)
    add_flow_node(s, xs[3], 226, ws[3], 92, "cout << sum << '\\n';", "打印到屏幕并换行", tone="mint", title_size=18.5, sub_size=16)

    # 下方左右对比：为什么严禁 endl
    add_card(s, 64, 384, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 404, 512, "01", "cin / cout 3 个贴心特点", tone="sky", r=18, num_size=16, title_size=22)
    add_bullets(
        s, 90, 456, 506, 168,
        [
            "**自动识别类型**，不用记 `%d` / `%lld`",
            "`cin` 会自动忽略空格、Tab 和回车",
            "可连续写 `cin >> a >> b >> c;`",
            "输出结果**严格按题面**，绝不加多余提示语",
        ],
        size=19, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.34,
    )

    add_card(s, 656, 384, 560, 260, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 404, 512, "02", "换行一律用 '\\n'，严禁 endl！", tone="pink", r=18, num_size=16, title_size=22)
    _mini_code_strip(s, 680, 460, 512, 46, "cout << ans << endl;   // × 慢!", tone="pink", size=18)
    _mini_code_strip(s, 680, 518, 512, 46, "cout << ans << '\\n';  // √ 快!", tone="mint", size=18)
    add_text(
        s, 680, 576, 512, 52,
        "`endl` 每次换行都强制刷新输出缓冲区；\n输出 10^{5} 行时容易从 AC 变成超时 TLE！",
        size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28,
    )
    _ftr(s, 24)


# =====================================================================
# Slide 25 · cout 小数精度控制与 ios 加速
# =====================================================================
def slide_25_cout_precision_fast(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 输入输出", "控制小数位数与解锁 cin / cout 加速开关")

    add_card(s, 64, 154, 560, 492, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 88, 176, 512, "01", "保留固定小数位（高频必会）", tone="violet", r=19, num_size=17, title_size=22.5)
    _mini_code_strip(s, 88, 232, 512, 46, "cout << fixed << setprecision(2);", tone="violet", size=18)
    add_bullets(
        s, 90, 294, 506, 126,
        [
            "设置一次，后面所有小数输出**持续生效**",
            "必须搭配 `fixed`，才是“小数点后 2 位”",
            "不加 `fixed` 则是“总共 2 位有效数字”",
        ],
        size=19, bullet_color=T.TONES["violet"]["strong"], space_after=8, line_spacing=1.32,
    )
    add_table(
        s, 88, 434, 512, 184,
        ["原数", "无 fixed (2)", "有 fixed (2)"],
        [
            ["3.14159", "3.1", "3.14"],
            ["2.5", "2.5", "2.50"],
            ["123.456", "1.2e+02", "123.46"],
        ],
        col_widths=[168, 172, 172],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, True, True],
    )

    add_card(s, 656, 154, 560, 492, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 680, 176, 512, "02", "大数据量加速两行模板", tone="sky", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 680, 232, 512,
        [
            "int main()",
            "{",
            "    ios::sync_with_stdio(false);",
            "    cin.tie(0);",
            "    // 接下来放心用 cin / cout",
            "    return 0;",
            "}",
        ],
        title="fast_io.cpp", hl_lines=[3, 4],
        size_px=17.5, line_h_px=27.0, head_h=32, pad_y=10, title_size=15.5,
    )
    add_callout(
        s, 680, 494, 512, 124,
        "开启加速后的铁律\n"
        "切勿再混用 `scanf` / `printf`！\n"
        "否则输入输出顺序会彻底错乱。",
        tone="pink", size=18.5, align=PP_ALIGN.CENTER,
    )
    _ftr(s, 25)


# =====================================================================
# Slide 26 · scanf / printf 格式占位符总表
# =====================================================================
def slide_26_scanf_printf(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 输入输出", "scanf / printf 格式占位符总表")

    add_table(
        s, 64, 156, T.CONTENT_W, 336,
        ["占位符", "对应类型", "scanf 读入写法", "printf 常见格式"],
        [
            ["%d", "int", 'scanf("%d", &x);', '%d（原样）、%04d（宽4补零）'],
            ["%lld", "long long", 'scanf("%lld", &x);', '%lld（必须配 ll 变量）'],
            ["%lf", "double", 'scanf("%lf", &x);', '%.2f 或 %.2lf（保留2位）'],
            ["%c", "char", 'scanf(" %c", &ch);', '%c（原样输出单个字符）'],
            ["%s", "char 数组", 'scanf("%s", str);', '%s（数组名本身不加 &）'],
        ],
        col_widths=[126, 166, 330, 530],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, True, True, False],
    )

    add_card(s, 64, 516, 560, 128, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 92, 530, 510, 28, "scanf 最易错：`&` 取地址符号", size=19.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 92, 564, 510, 66, "读普通变量时**必须写 `&x`**，漏掉 `&` 会直接崩掉 RE！\n`printf` 输出变量时则**不要写 `&`**。", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30)

    add_card(s, 656, 516, 560, 128, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 684, 530, 510, 28, "格式宽度实用三招", size=19.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 684, 564, 510, 66, "`%04d` → 7 打出 `0007`；`%5d` → 7 右对齐占 5 格；\n`%-5d` → 7 左对齐占 5 格；`%.3f` → 保留 3 位小数。", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30)
    _ftr(s, 26)


# =====================================================================
# Slide 27 · 多组输入的两种标准写法
# =====================================================================
def slide_27_multi_input(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 输入输出", "题目不止一组数据？两种多组输入模板")

    add_card(s, 64, 154, 560, 492, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 176, 512, "01", "已知组数 T：while (T--)", tone="sky", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 88, 228, 512,
        [
            "int T;",
            "cin >> T;",
            "while (T--)",
            "{",
            "    // 每次读 1 组并重置临时变量",
            "    int ans = 0;",
            "}",
        ],
        title="mode_t.cpp", hl_lines=[3, 6],
        size_px=17.5, line_h_px=27.0, head_h=32, pad_y=10, title_size=15.5,
    )
    add_text(s, 88, 480, 512, 28, "执行追踪（若初始输入 `T = 3`）：", size=18, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_flow_node(s, 88, 516, 114, 56, "T=3→2", "第 1 组", tone="sky", title_size=17, sub_size=16)
    add_arrow(s, 204, 544, 218, 544, T.PRIMARY, 2.0)
    add_flow_node(s, 220, 516, 114, 56, "T=2→1", "第 2 组", tone="sky", title_size=17, sub_size=16)
    add_arrow(s, 336, 544, 350, 544, T.PRIMARY, 2.0)
    add_flow_node(s, 352, 516, 114, 56, "T=1→0", "第 3 组", tone="sky", title_size=17, sub_size=16)
    add_arrow(s, 468, 544, 482, 544, T.TONES["pink"]["strong"], 2.0)
    add_flow_node(s, 484, 516, 114, 56, "T=0", "结束循环", tone="slate", title_size=17, sub_size=16)
    add_text(s, 88, 590, 512, 40, "提示：循环里若用到累加器，必须在**每组开头归零**！", size=17.5, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 656, 154, 560, 492, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 176, 512, "02", "未知组数直到末尾：EOF 循环", tone="mint", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 680, 228, 512,
        [
            "int a, b;",
            "while (cin >> a >> b)",
            "{",
            "    cout << a + b << '\\n';",
            "}",
            "// 等价写法:",
            '// while (scanf("%d%d", &a, &b) != EOF)',
        ],
        title="mode_eof.cpp", hl_lines=[2],
        size_px=17.5, line_h_px=27.0, head_h=32, pad_y=10, title_size=15.5,
    )
    add_bullets(
        s, 682, 484, 506, 142,
        [
            "读到有效数据 → 条件为真，继续算",
            "到达文件末尾（EOF）→ 自动停止退出",
            "本地终端手动发送 EOF 结束测试：",
            "macOS/Linux 按 `Ctrl+D`；Windows 按 `Ctrl+Z`",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.30,
    )
    _ftr(s, 27)


# =====================================================================
# Slide 28 · 文件重定向 freopen 概念预热
# =====================================================================
def slide_28_freopen(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 输入输出", "线下比赛预热：freopen 文件读写重定向")

    # 顶部重定向开关图
    add_card(s, 64, 150, T.CONTENT_W, 122, tone="white", radius=16, accent_top=T.PRIMARY)
    add_arrow(s, 336, 211, 434, 211, T.PRIMARY, 2.6)
    add_arrow(s, 844, 211, 942, 211, T.TONES["mint"]["strong"], 2.6)
    add_flow_node(s, 96, 174, 236, 74, "sum.in 输入文件", "替代键盘读入 stdin", tone="sky", title_size=19, sub_size=16)
    add_flow_node(s, 438, 168, 402, 86, "你的程序（代码逻辑不变!）", "仍旧照常写 cin >> / cout <<", tone="violet", title_size=19.5, sub_size=16.5)
    add_flow_node(s, 946, 174, 236, 74, "sum.out 输出文件", "替代屏幕输出 stdout", tone="mint", title_size=19, sub_size=16)

    add_code_box(
        s, 64, 290, 636, FREOPEN_CODE,
        title="freopen_demo.cpp", hl_lines=[5, 6],
        size_px=18.0, line_h_px=27.0, head_h=34, pad_y=12, title_size=CB_TIT,
    )

    _dual_cards(
        s, 724, 290, 492, 360, 16,
        ("01", "什么时候需要写它？", [
            "CSP/NOIP 等**线下文件评测**",
            "`\"r\"` 只读输入，`\"w\"` 写入输出",
            "务必核对文件名（区分大小写）",
        ], "sky"),
        ("02", "线上 OJ 提交必查！", [
            "洛谷、CF 等大多用**标准流**",
            "提交前务必**注释或删掉**两行",
            "否则读不到文件，必拿 WA/RE",
        ], "amber"),
    )
    _ftr(s, 28)


# =====================================================================
# Slide 29 · 例题 1：A+B 问题（long long 防爆版）
# =====================================================================
def slide_29_ex1_ab_ll(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 1 · A+B", "经典起手式：A+B 问题（long long 防爆版）")

    add_card(s, 64, 152, T.CONTENT_W, 74, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 92, 162, 1096, 54,
        "**题目简述**：读入两个整数 `a` 和 `b`（`|a|, |b| ≤ 10^{18}`），输出它们的和 `a + b`。（对应洛谷 P1001 加强版）",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22,
    )

    add_code_box(
        s, 64, 248, 632, AB_LL_CODE,
        title="ab_ll.cpp", hl_lines=[3, 6, 8],
        size_px=18.5, line_h_px=31.0, head_h=CB_HEAD, pad_y=14, title_size=CB_TIT,
    )

    _dual_cards(
        s, 720, 248, 496, 404, 18,
        ("01", "为什么要升级成 `ll`？", [
            "`|a|, |b| ≤ 10^{9}` 时 `int` 勉强够用",
            "一旦到 `10^{18}`，`int` 直接溢出变负",
            "大数一律用 `typedef long long ll;`",
        ], "violet"),
        ("02", "样例与边界测试", [
            "输入 `20 30` → 输出 `50`",
            "输入 `-10 10` → 输出 `0`",
            "`10^{12}` + `2 × 10^{12}` → `3 × 10^{12}`",
        ], "mint"),
    )
    _ftr(s, 29)


# =====================================================================
# Slide 30 · 例题 1 变体：多组输入 A+B
# =====================================================================
def slide_30_ex1_variants(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 1 · A+B", "举一反三：A+B 的两种多组输入完整代码")

    add_code_box(
        s, 64, 156, 560, AB_T_CODE,
        title="ab_t.cpp  (已知组数 T)", hl_lines=[6, 8],
        size_px=17.5, line_h_px=25.0, head_h=34, pad_y=10, title_size=15.5,
    )

    add_code_box(
        s, 656, 156, 560, AB_EOF_CODE,
        title="ab_eof.cpp  (直到文件末尾)", hl_lines=[7],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=12, title_size=15.5,
    )
    add_card(s, 656, 520, 560, 62, tone="mint", radius=12, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 682, 526, 514, 50, "两行输入 `2 3` 与 `10 20` → 依次输出 `5` 与 `30`（遇 EOF 停止）", size=16.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(
        s, 64, 598, T.CONTENT_W, 56,
        "怎么选？题面第一行给了组数 `T` 用左版；题面只说“多组测试，直到文件结束”用右版！",
        tone="sky", size=19,
    )
    _ftr(s, 30)


# =====================================================================
# Slide 31 · 例题 2：温度转换思路与常见错解
# =====================================================================
def slide_31_ex2_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 2 · 温度转换", "华氏温度转摄氏温度：小心 5 / 9 的静默陷阱")

    add_card(s, 64, 152, T.CONTENT_W, 114, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 92, 166, 1096, 36,
        "题目：读入华氏温度 `F`（实数），输出对应的摄氏温度 `C`，**保留 2 位小数**。",
        size=20.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_chip(s, 456, 212, 368, 38, "物理公式：C = 5 × (F - 32) / 9", tone="sky", size=18)

    # 错误追踪 vs 正确追踪（F = 100）
    add_card(s, 64, 290, 560, 276, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_chip(s, 88, 310, 232, 34, "× 错误：5 / 9 * (f - 32)", tone="pink", size=17)
    add_arrow(s, 234, 412, 266, 412, T.TONES["pink"]["strong"], 2.4)
    add_arrow(s, 424, 412, 456, 412, T.TONES["pink"]["strong"], 2.4)
    add_flow_node(s, 88, 370, 142, 84, "5 / 9", "两整数相除!", tone="white", title_size=19, sub_size=16)
    add_flow_node(s, 270, 370, 150, 84, "得到 0", "小数被砍光", tone="white", title_size=19, sub_size=16)
    add_flow_node(s, 460, 370, 140, 84, "0 × 68", "输出 0.00", tone="pink", title_size=19, sub_size=16)
    add_text(s, 88, 480, 512, 62, "以 `F = 100` 为例：不论输入多少华氏度，\n程序竟然永远输出冷冰冰的 `0.00`！", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 656, 290, 560, 276, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_chip(s, 680, 310, 260, 34, "√ 正确：5.0 / 9 * (f - 32)", tone="mint", size=17)
    add_arrow(s, 826, 412, 858, 412, T.TONES["mint"]["strong"], 2.4)
    add_arrow(s, 1016, 412, 1048, 412, T.TONES["mint"]["strong"], 2.4)
    add_flow_node(s, 680, 370, 142, 84, "5.0 / 9", "实数除法", tone="white", title_size=19, sub_size=16)
    add_flow_node(s, 862, 370, 150, 84, "0.5556...", "保留精度", tone="white", title_size=19, sub_size=16)
    add_flow_node(s, 1052, 370, 140, 84, "× 68", "37.78", tone="mint", title_size=19, sub_size=16)
    add_text(s, 680, 480, 512, 62, "只要把 `5` 写成 `5.0`，\n或者改写为 `5 * (f - 32) / 9`，都能保住小数！", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(
        s, 64, 588, T.CONTENT_W, 58,
        "编译不会为 `5 / 9` 报错！这类“能跑但逻辑错”的截断陷阱，必须靠手算样例主动排查。",
        tone="amber", size=19,
    )
    _ftr(s, 31)


# =====================================================================
# Slide 32 · 例题 2：温度转换完整 C++17 代码
# =====================================================================
def slide_32_ex2_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 2 · 温度转换", "完整 C++17 代码与多组边界样例核对")

    add_code_box(
        s, 64, 160, 644, TEMP_CODE,
        title="temp.cpp", hl_lines=[7, 8],
        size_px=18.5, line_h_px=31.0, head_h=CB_HEAD, pad_y=14, title_size=CB_TIT,
    )
    add_callout(
        s, 64, 560, 644, 82,
        "等价改写：`printf(\"%.2f\\n\", c);`\n"
        "注意同一程序里若用 `cout`，就别再混用 `printf`。",
        tone="sky", size=18.5,
    )

    add_card(s, 732, 160, 484, 482, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 756, 182, 436, "01", "逐行要点", tone="mint", r=18, num_size=16, title_size=22)
    add_bullets(
        s, 758, 232, 432, 136,
        [
            "输入用 `double f;` 支持小数温度",
            "第 7 行 `5.0 / 9` 强制实数除法",
            "第 8 行 `fixed << setprecision(2)`",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.30,
    )
    add_text(s, 758, 376, 432, 28, "边界样例手算核对表：", size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 756, 412, 436, 206,
        ["输入 F", "输出 C", "物理意义"],
        [
            ["32", "0.00", "冰点"],
            ["100", "37.78", "日常高温"],
            ["212", "100.00", "沸点"],
            ["-40", "-40.00", "唯一重合点"],
        ],
        col_widths=[112, 128, 196],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
    )
    _ftr(s, 32)


# =====================================================================
# Slide 33 · 例题 3：数位拆解与逆序思路
# =====================================================================
def slide_33_ex3_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 · 数位逆序", "三位数逆序：千万看清要不要保留末尾 0！")

    add_card(s, 64, 152, T.CONTENT_W, 82, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 92, 162, 1096, 62,
        "**题目**：读入一个正三位数 `x`（`100 ≤ x ≤ 999`），拆出百、十、个位并逆序输出。\n"
        "常见两种题面要求：**去前导零**（如 `120 → 21`） vs **保留前导零**（如洛谷 B2028：`100 → 001`）。",
        size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    add_table(
        s, 64, 258, T.CONTENT_W, 256,
        ["输入 x", "百位 b (x/100)", "十位 s (x/10%10)", "个位 g (x%10)", "整数拼回 rev", "逐位打印 g s b"],
        [
            ["385", "3", "8", "5", "583", "583"],
            ["120", "1", "2", "0", "21（去零）", "021（留零）"],
            ["100", "1", "0", "0", "1（去零）", "001（留零）"],
            ["707", "7", "0", "7", "707", "707"],
        ],
        col_widths=[136, 200, 224, 196, 196, 200],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 6,
        col_code=[True, True, True, True, True, True],
        row_tones=[None, "amber", "amber", None],
    )

    add_card(s, 64, 538, 560, 108, tone="violet", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 550, 510, 28, "方案 A：拼成整数（自动去前导零）", size=19, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 92, 584, 510, 48, "`int rev = g * 100 + s * 10 + b;`\n`cout << rev << '\\n';`  → `120` 输出 `21`", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)

    add_card(s, 656, 538, 560, 108, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 550, 510, 28, "方案 B：挨个打印（保留前导零）", size=19, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 684, 584, 510, 48, "`cout << g << s << b << '\\n';`\n`120` 输出 `021`，`100` 输出 `001`", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)
    _ftr(s, 33)


# =====================================================================
# Slide 34 · 例题 3：数位逆序完整 C++17 代码
# =====================================================================
def slide_34_ex3_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 · 数位逆序", "完整 C++17 代码与逐行验证")

    add_code_box(
        s, 64, 158, 656, REV3_CODE,
        title="rev3.cpp", hl_lines=[7, 8, 9, 10],
        size_px=18.5, line_h_px=30.0, head_h=CB_HEAD, pad_y=14, title_size=CB_TIT,
    )

    _dual_cards(
        s, 744, 158, 472, 484, 20,
        ("01", "手算核对：`x = 409`", [
            "`b = 409 / 100 = 4`",
            "`s = 409 / 10 % 10 = 40 % 10 = 0`",
            "`g = 409 % 10 = 9`",
            "`rev = 900 + 0 + 4 = 904`",
        ], "sky"),
        ("02", "拓展到任意位数？", [
            "十位也可用 `x % 100 / 10`",
            "先取后两位再砍个位，结果相同",
            "如果位数不固定（如 8 位数）？",
            "`Pre-03` 学完 `while` 循环轻松搞定！",
        ], "violet"),
    )
    _ftr(s, 34)


# =====================================================================
# Slide 35 · 例题 4：格式化读写任务与 `%c` 空格陷阱
# =====================================================================
def slide_35_ex4_task(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 4 · 格式化读写", "scanf / printf 实战：混读字符的头号陷阱")

    add_card(s, 64, 152, T.CONTENT_W, 92, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 92, 162, 1096, 72,
        "**任务**：同一行读入商品编号 `id`（整数）、单价 `price`（小数）、等级 `grade`（大写字母），例如 `42 19.5 A`。\n"
        "按格式输出 3 行：`ID:` 后占 4 位补零；`P:` 后占 8 位保留 2 位小数右对齐；`G:` 后占 4 位左对齐并加竖线 `|`。",
        size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
    )

    # 陷阱可视化：无空格 vs 有空格
    add_card(s, 64, 268, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_chip(s, 88, 288, 354, 34, '× scanf("%d%lf%c", &id, &price, &g);', tone="pink", size=16.5)
    add_text(s, 88, 340, 512, 26, "输入缓冲区字符流（`␣` 代表空格）：", size=17, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    _char_ruler_row(s, 68, 378, "缓冲区", ["4", "2", "␣", "1", "9", ".", "5", "␣", "A"], ["slate", "slate", "slate", "slate", "slate", "slate", "slate", "pink", "white"], cell_w=38, cell_h=38)
    add_arrow(s, 502, 454, 502, 422, T.TONES["pink"]["strong"], 2.4)
    add_text(s, 88, 462, 512, 74, "`%c` 不会跳过空白！\n它把 `19.5` 后面的**空格 `␣`** 当成字符吞掉了！\n结果 `grade` 变成了 `' '`，而不是 `'A'`！", size=18, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30)

    add_card(s, 656, 268, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_chip(s, 680, 288, 376, 34, '√ scanf("%d %lf %c", &id, &price, &g);', tone="mint", size=16.5)
    add_text(s, 680, 340, 512, 26, "`%c` 前面加一个空格 → 吃掉任意个空白：", size=17, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    _char_ruler_row(s, 660, 378, "缓冲区", ["4", "2", "␣", "1", "9", ".", "5", "␣", "A"], ["slate", "slate", "slate", "slate", "slate", "slate", "slate", "amber", "mint"], cell_w=38, cell_h=38)
    add_arrow(s, 1136, 454, 1136, 422, T.TONES["mint"]["strong"], 2.4)
    add_text(s, 680, 462, 512, 74, "格式串里的空格会跳过所有空格、Tab 和回车，\n直到遇见第一个可见字符 `'A'` 才稳稳读入！\n（如果改用 `cin >> grade;`，它天生就自动跳空白。）", size=18, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30)

    add_callout(
        s, 64, 580, T.CONTENT_W, 64,
        "记忆锚点：`%d` / `%lf` / `%s` 天生跳空白，唯独 `%c` 老实巴交——连空格和换行都要读！",
        tone="amber", size=19,
    )
    _ftr(s, 35)


# =====================================================================
# Slide 36 · 例题 4：格式化实战代码（第 1/2 段 · 读取与类型）
# =====================================================================
def slide_36_ex4_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 4 · 格式化读写", "完整程序拆解 (1/2)：变量声明与安全读取")

    add_code_box(
        s, 64, 160, 690, FMT_IO_CODE[:8],
        title="fmt_io.cpp  (第 1–8 行)", hl_lines=[5, 6, 7, 8],
        size_px=18.5, line_h_px=31.0, head_h=CB_HEAD, pad_y=14, start_ln=1, title_size=CB_TIT,
    )
    add_card(s, 64, 486, 690, 158, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 502, 634, 28, "逐项对照占位符与变量类型", size=20, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 90, 540, 638, 88,
        ["%d  →  &id", "%lf  →  &price", "%c 前加空格 → &grade"],
        [["int（整数）", "double（双精度）", "跳过空白读字符"]],
        col_widths=[186, 206, 246],
        header_size=17.5, cell_size=17,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    _dual_cards(
        s, 778, 160, 438, 484, 20,
        ("01", "读入 3 项自检", [
            "每个变量前是否都加了 `&`？",
            "`double` 是否用了 `%lf`？",
            "`%c` 前是否加了空格？",
        ], "sky"),
        ("02", "为什么不写 & 会炸？", [
            "`scanf` 要知道格子的**地址**",
            "才能把键盘读到的值放进去",
            "漏写 `&` 会往错误地址乱写导致 RE",
        ], "pink"),
    )
    _ftr(s, 36)


# =====================================================================
# Slide 37 · 例题 4：格式化实战代码（第 2/2 段 · 对齐尺子图）
# =====================================================================
def slide_37_ex4_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 4 · 格式化读写", "完整程序拆解 (2/2)：对齐补零与输出尺子图")

    add_code_box(
        s, 64, 158, 620, FMT_IO_CODE[8:],
        title="fmt_io.cpp  (第 9–13 行)", hl_lines=[1, 2, 3],
        size_px=18.5, line_h_px=31.0, head_h=CB_HEAD, pad_y=14, start_ln=9, title_size=CB_TIT,
    )

    add_card(s, 708, 158, 508, 222, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 732, 178, 460, "01", "三条 printf 规则解读", tone="mint", r=18, num_size=16, title_size=22)
    add_bullets(
        s, 734, 228, 456, 136,
        [
            "`%04d`：宽 4 格，不足左侧补 **0**",
            "`%8.2f`：总宽 8 格（含小数点），右对齐",
            "`%-4c`：负号 `-` 表示**左对齐**，右补空格",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.30,
    )

    # 下方全宽字符尺子可视化（输入: 42 19.5 A）
    add_card(s, 64, 404, T.CONTENT_W, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 420, 1096, 30, "输入 `42 19.5 A` 时的逐格输出尺子图（`␣` 代表真实空格，每格恰占 1 个字符宽度）", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    _char_ruler_row(
        s, 108, 464, "ID:%04d",
        ["I", "D", ":", "0", "0", "4", "2"],
        ["slate", "slate", "slate", "amber", "amber", "sky", "sky"],
        cell_w=44, cell_h=42, gap=5,
    )
    add_text(s, 774, 464, 410, 42, "左侧自动补两个 `0`，凑够 4 位宽度", size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    _char_ruler_row(
        s, 108, 520, "P:%8.2f",
        ["P", ":", "␣", "␣", "␣", "1", "9", ".", "5", "0"],
        ["slate", "slate", "amber", "amber", "amber", "mint", "mint", "mint", "mint", "mint"],
        cell_w=44, cell_h=42, gap=5,
    )
    add_text(s, 774, 520, 410, 42, "`19.50` 占 5 格 → 左补 3 格空格", size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    _char_ruler_row(
        s, 108, 576, "G:%-4c|",
        ["G", ":", "A", "␣", "␣", "␣", "|"],
        ["slate", "slate", "violet", "amber", "amber", "amber", "slate"],
        cell_w=44, cell_h=42, gap=5,
    )
    add_text(s, 774, 576, 410, 42, "`A` 贴左边，右边补 3 格空格再画 `|`", size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 37)


# =====================================================================
# Slide 38 · 四栏结构化避坑卡 (1/2)：变量与运算三大坑
# =====================================================================
def slide_38_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单 (1/2)", "变量与运算 3 大高频坑：对照自查")

    _pitfall_card(
        s, 64, 148, T.CONTENT_W, 158,
        "01", "局部变量未初始化读到随机脏值",
        "在 main() 内写了 `int sum;`，直接做 `sum += x;` 累加。",
        "int sum;\ncin >> x;\nsum += x;",
        "int sum = 0;\ncin >> x;\nsum += x;",
        "只要准备累加或计数，声明时顺手写 `= 0`！",
        tone="pink",
    )
    _pitfall_card(
        s, 64, 320, T.CONTENT_W, 158,
        "02", "int 相乘先爆掉，再赋给 long long",
        "两数都是 `int`，相乘超 `2.1 × 10^{9}` 后才转成 `ll`。",
        "int a = 100000;\nint b = 100000;\nll s = a * b;",
        "int a = 100000;\nint b = 100000;\nll s = 1LL * a * b;",
        "看见乘法怕爆 int？最前面乘 `1LL` 或直接开 `ll`！",
        tone="amber",
    )
    _pitfall_card(
        s, 64, 492, T.CONTENT_W, 158,
        "03", "5 / 9 整数除法截断成 0",
        "除号两侧都是整数，\n小数部分直接丢弃。",
        "double c;\nc = 5 / 9 * (f - 32);",
        "double c;\nc = 5.0 / 9 * (f - 32);",
        "想得到小数结果，\n除号两侧至少一边带 `.0`！",
        tone="violet",
    )
    _ftr(s, 38)


# =====================================================================
# Slide 39 · 四栏结构化避坑卡 (2/2)：输入输出三大坑
# =====================================================================
def slide_39_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单 (2/2)", "输入输出 3 大高频坑：对照自查")

    _pitfall_card(
        s, 64, 148, T.CONTENT_W, 158,
        "04", "多余提示文字、空格或错用 endl",
        "向评测机输出提示语，\n或反复用 `endl` 刷新。",
        'cout << "ans=" << s\n     << endl;',
        "cout << s << '\\n';",
        "评测只比对纯数据：\n零提示语、换行用 `'\\n'`！",
        tone="pink",
    )
    _pitfall_card(
        s, 64, 320, T.CONTENT_W, 158,
        "05", "scanf 漏写 & 或解绑后混用流",
        "漏写取地址 `&`，\n或关同步后混写两套 I/O。",
        'scanf("%d", n);\n// 或关同步后混用\nscanf("%d", &m);',
        'scanf("%d", &n);\n// 全 cin 或全 scanf',
        "读数必加 `&`（数组除外）\n一套 I/O 用到底！",
        tone="sky",
    )
    _pitfall_card(
        s, 64, 492, T.CONTENT_W, 158,
        "06", "多组测试忘记重置累加器 / 状态",
        "`sum = 0` 写在循环外，\n上一组结果会残留！",
        "int sum = 0; // 循环外\nwhile (T--)\n    sum += x;",
        "// 放在 while (T--) 内\nint sum = 0;\nsum += x;",
        "多组输入先画横线：临时变量尽量放循环里面！",
        tone="mint",
    )
    _ftr(s, 39)


# =====================================================================
# Slide 40 · 零基础 1 分钟速查卡
# =====================================================================
def slide_40_cheatsheet(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 总结与衔接", "收藏这张图：零基础 1 分钟速查卡")

    quads = [
        ("01", "类型选择口诀", [
            "小整数（`≤ 10^{9}`）→ `int`",
            "大整数 / 累加 / 乘法 → `ll`",
            "小数 / 除法 / 保留位数 → `double`",
            "单字符 → `char`；真假 → `bool`",
        ], "sky", 64, 154),
        ("02", "运算与防爆口诀", [
            "`=` 是赋值覆盖，`==` 才是判相等",
            "乘法先升位：`1LL * a * b`",
            "实数除法至少一边小数：`5.0 / 9`",
            "拆数位：`x / 10` 去末位，`x % 10` 取末位",
        ], "violet", 656, 154),
        ("03", "I/O 格式速查", [
            "日常首选 `cin / cout` + `'\\n'`",
            "小数固定位数：`fixed << setprecision(k)`",
            "`scanf`：`%d / %lld / %lf /  %c`",
            "`printf`：`%04d` 补零，`%.2f` 两位小数",
        ], "mint", 64, 410),
        ("04", "提交前 4 秒必查", [
            "1. 局部变量都初始化了吗？",
            "2. 有没有 `int * int` 或 `5 / 9`？",
            "3. 有没有删掉提示语和 `freopen`？",
            "4. 编译有 0 警告且测过边界值了吗？",
        ], "amber", 656, 410),
    ]
    for num, tit, items, tn, x, y in quads:
        add_card(s, x, y, 560, 232, tone="white", radius=16, accent_left=T.TONES[tn]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 512, num, tit, tone=tn, r=18, num_size=16, title_size=22.5)
        add_bullets(s, x + 24, y + 70, 508, 148, items, size=18.5, bullet_color=T.TONES[tn]["strong"], space_after=8, line_spacing=1.30)
    _ftr(s, 40)


# =====================================================================
# Slide 41 · 本讲核心复盘与课后小练
# =====================================================================
def slide_41_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 总结与衔接", "本讲核心复盘 & 课后入门小练（洛谷）")

    add_card(s, 64, 154, 560, 412, title="本讲一定要带走的 4 件事", tone="white", accent_left=T.PRIMARY, title_size=23)
    takeaways = [
        ("01", "编译运行全链路", "会用 `g++ -std=c++17 -O2 -Wall -Wextra`。", "sky"),
        ("02", "变量是内存小格子", "先初始化再使用，区分 `=` 与 `==`。", "violet"),
        ("03", "类型与运算不踩坑", "会防 `int` 溢出、整除截断，会拆数位。", "mint"),
        ("04", "读写格式严丝合缝", "`'\\n'` 不写 `endl`，`%c` 前留空格。", "amber"),
    ]
    for idx, (num, tit, desc, tn) in enumerate(takeaways):
        yy = 216 + idx * 84
        rh = add_badge_title_row(s, 90, yy, 508, num, tit, tone=tn, r=18, num_size=16, title_size=21)
        add_text(s, 140, yy + rh + 2, 456, 30, desc, size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 656, 154, 560, 412, title="课后顺序结构刷题清单", tone="white", accent_left=T.TONES["amber"]["strong"], title_size=23)
    add_table(
        s, 680, 214, 512, 324,
        ["题号", "题目名称", "巩固重点"],
        [
            ["B2002", "Hello,World!", "最小骨架与原样输出"],
            ["P1001", "A+B Problem", "变量声明与标准读写"],
            ["B2028", "反向输出一个三位数", "数位拆解与保留前导零"],
            ["B2023", "空格分隔输出", "多类型格式化输出"],
        ],
        col_widths=[102, 206, 204],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )

    add_callout(
        s, 64, 590, T.CONTENT_W, 56,
        "小目标：把以上 4 道入门题亲手敲一遍、零警告编译、在洛谷全部拿到绿色 **AC**！",
        tone="mint", size=19,
    )
    _ftr(s, 41)


# =====================================================================
# Slide 42 · 衔接下一讲：Pre-02 预告
# =====================================================================
def slide_42_next_pre02(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 总结与衔接", "下一站：Pre-02《分支判断、布尔逻辑与边界思维》")

    # Stage 0 五讲路线图
    add_card(s, 64, 154, T.CONTENT_W, 184, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 170, 1096, 28, "Stage 0 · 纯零基础 C++ 语法筑基路线（共 5 讲）", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    st_nodes = [
        ("Pre-01 √", "环境 / 类型 / I/O", "mint"),
        ("Pre-02 →", "分支与布尔逻辑", "sky"),
        ("Pre-03", "循环与一维数组", "slate"),
        ("Pre-04", "函数与递归初体验", "slate"),
        ("Pre-05", "结构体与调试心法", "slate"),
    ]
    sw, sh, sgap = 196, 86, 26
    sx0 = 96
    for i in range(4):
        ax = sx0 + i * (sw + sgap) + sw + 2
        add_arrow(s, ax, 261, ax + sgap - 4, 261, T.PRIMARY if i == 0 else T.TEXT_MUTED, 2.4)
    for i, (t, sub, tn) in enumerate(st_nodes):
        add_flow_node(s, sx0 + i * (sw + sgap), 218, sw, sh, t, sub, tone=tn, title_size=19, sub_size=16)

    # Pre-02 四大剧透卡片
    previews = [
        ("01", "关系与布尔逻辑", "比较大小（`< > <= >= == !=`）、\n`&&` 与 `||` 与 `!` 短路求值规则。", "sky"),
        ("02", "if / else if / else", "让程序学会“看情况办事”，\n避开悬空 `else` 与重叠条件坑。", "violet"),
        ("03", "switch 与三目运算符", "多分支等值匹配清晰排版，\n`a > b ? a : b` 简写二选一。", "mint"),
        ("04", "经典边界思维实战", "闰年判断、三角形分类、\n分段水电计费与浮点数判等。", "amber"),
    ]
    cw = 560
    for i, (num, tit, desc, tn) in enumerate(previews):
        col, row = i % 2, i // 2
        cx = 64 + col * (cw + 32)
        cy = 366 + row * 124
        add_card(s, cx, cy, cw, 108, tone="white", radius=14, accent_left=T.TONES[tn]["strong"])
        add_badge_title_row(s, cx + 22, cy + 16, cw - 40, num, tit, tone=tn, r=17, num_size=16, title_size=21)
        add_text(s, cx + 72, cy + 54, cw - 92, 46, desc, size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)

    add_callout(
        s, 64, 604, T.CONTENT_W, 54,
        "课前小思考：怎么用一行逻辑条件判断“某一年是不是闰年”？我们 `Pre-02` 见！",
        tone="sky", size=19,
    )
    _ftr(s, 42)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_compile_pipeline,
        slide_04_gpp_flags,
        slide_05_env_setup,
        slide_06_hello_world,
        slide_07_skeleton_anatomy,
        slide_08_var_boxes,
        slide_09_init_garbage,
        slide_10_assignment,
        slide_11_compound_inc,
        slide_12_naming_rules,
        slide_13_five_types,
        slide_14_memory_layout,
        slide_15_int_overflow_ring,
        slide_16_mult_overflow,
        slide_17_double_bool,
        slide_18_char_ascii,
        slide_19_operators_prec,
        slide_20_div_trunc,
        slide_21_modulo,
        slide_22_digit_flow,
        slide_23_expr_quiz,
        slide_24_cin_cout,
        slide_25_cout_precision_fast,
        slide_26_scanf_printf,
        slide_27_multi_input,
        slide_28_freopen,
        slide_29_ex1_ab_ll,
        slide_30_ex1_variants,
        slide_31_ex2_idea,
        slide_32_ex2_code,
        slide_33_ex3_idea,
        slide_34_ex3_code,
        slide_35_ex4_task,
        slide_36_ex4_code_1,
        slide_37_ex4_code_2,
        slide_38_pitfalls_1,
        slide_39_pitfalls_2,
        slide_40_cheatsheet,
        slide_41_summary,
        slide_42_next_pre02,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    prs.save(OUT_PATH)
    print(f"Saved {len(prs.slides)} slides -> {OUT_PATH}")


if __name__ == "__main__":
    main()
