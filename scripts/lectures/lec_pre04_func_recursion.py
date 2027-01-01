"""生成 Stage 0 先导第 4 讲 PPTX：Pre-04 函数封装、作用域与递归初体验（41 页投影大字精讲版）."""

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
LABEL = "CinnamoFan · C++ 算法竞赛课程 · Pre-04 讲"
OUT_PATH = os.path.join(
    ROOT, "docs", "teaching", "courseware", "Pre-04-函数封装、作用域与递归初体验.pptx"
)
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

HDR_KICKER = 18
HDR_TITLE = 38
FTR_SIZE = 15
CODE_TITLE_SZ = 15.5

# =====================================================================
# 5 个完整独立 C++17 例题程序（严格遵循 CPP_STYLE_SPEC.md）
# Allman 大括号、4 空格缩进、Vim = 空格、函数间零空行、显式 return 0;
# =====================================================================

# 例题 1：区间回文质数（拆成两页展示：辅助函数 + main）
EX1_PART1 = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "bool isPrime(int x)",
    "{",
    "    if (x < 2)",
    "        return false;",
    "    for (int i = 2; i * i <= x; i++)",
    "        if (x % i == 0)",
    "            return false;",
    "    return true;",
    "}",
    "bool isPal(int x)",
    "{",
    "    int raw = x, rev = 0;",
    "    while (x > 0)",
    "    {",
    "        rev = rev * 10 + x % 10;",
    "        x /= 10;",
    "    }",
    "    return rev == raw;",
    "}",
]
# 为了每框 <= 16 行且不截断，将例题 1 拆为 isPrime(11 行) + isPal(10 行) + main(14 行) 展示
EX1_ISPRIME = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "bool isPrime(int x)",
    "{",
    "    if (x < 2)",
    "        return false;",
    "    for (int i = 2; i * i <= x; i++)",
    "        if (x % i == 0)",
    "            return false;",
    "    return true;",
    "}",
]
EX1_ISPAL = [
    "bool isPal(int x)",
    "{",
    "    int raw = x, rev = 0;",
    "    while (x > 0)",
    "    {",
    "        rev = rev * 10 + x % 10;",
    "        x /= 10;",
    "    }",
    "    return rev == raw;",
    "}",
]
EX1_MAIN = [
    "int main()",
    "{",
    "    int l, r, cnt = 0;",
    "    cin >> l >> r;",
    "    for (int i = l; i <= r; i++)",
    "    {",
    "        if (isPrime(i) && isPal(i))",
    "            cnt++;",
    "    }",
    "    cout << cnt << '\\n';",
    "    return 0;",
    "}",
]

# 例题 2：引用交换 mySwap + 数组统计 calcStats
EX2_FUNCS = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "void mySwap(int &x, int &y)",
    "{",
    "    int tmp = x;",
    "    x = y;",
    "    y = tmp;",
    "}",
    "void calcStats(int arr[], int n, int &mx, int &mn, int &sum)",
    "{",
    "    mx = arr[1]; mn = arr[1]; sum = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (arr[i] > mx) mx = arr[i];",
    "        if (arr[i] < mn) mn = arr[i];",
    "        sum += arr[i];",
    "    }",
    "}",
]
# 拆成 mySwap(10 行) 和 calcStats(13 行) 以及 main(15 行) — 严格遵守 <= 16 行 & Allman 规范
EX2_SWAP = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "void mySwap(int &x, int &y)",
    "{",
    "    int tmp = x;",
    "    x = y;",
    "    y = tmp;",
    "}",
]
EX2_STATS = [
    "void calcStats(int n, int &mx, int &mn, int &sum)",
    "{",
    "    mx = a[1];",
    "    mn = a[1];",
    "    sum = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (a[i] > mx)",
    "            mx = a[i];",
    "        if (a[i] < mn)",
    "            mn = a[i];",
    "        sum += a[i];",
    "    }",
    "}",
]
EX2_MAIN = [
    "int main()",
    "{",
    "    int n, mx, mn, sum;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    mySwap(a[1], a[n]);",
    "    calcStats(n, mx, mn, sum);",
    "    cout << mx << ' ' << mn << ' ' << sum << '\\n';",
    "    cout << a[1] << ' ' << a[n] << '\\n';",
    "    return 0;",
    "}",
]

# 例题 3：递归求阶乘 fact(n)
EX3_FACT = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll fact(int n)",
    "{",
    "    if (n <= 1)",
    "        return 1;",
    "    return n * fact(n - 1);",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    cout << fact(n) << '\\n';",
    "    return 0;",
    "}",
]

# 例题 4：汉诺塔
EX4_HANOI = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "void hanoi(int n, char src, char aux, char dst)",
    "{",
    "    if (n == 0)",
    "        return;",
    "    hanoi(n - 1, src, dst, aux);",
    "    cout << n << \": \" << src << \" -> \" << dst << '\\n';",
    "    hanoi(n - 1, aux, src, dst);",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    hanoi(n, 'A', 'B', 'C');",
    "    return 0;",
    "}",
]
# 17 行 -> 拆成 hanoi 函数与 main，或去掉 n == 0 改为 if (n == 1) 直接输出？保持 n == 0 且放进 16 行? No, 16 lines max per code box!
# So we can write n == 0 return on one clean line or put hanoi(10 lines) + main(6 lines) side-by-side or stacked! Actually stacked or hanoi box + main box is super clear!
EX4_HANOI_FN = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "void hanoi(int n, char src, char aux, char dst)",
    "{",
    "    if (n == 0)",
    "        return;",
    "    hanoi(n - 1, src, dst, aux);",
    "    cout << n << \": \" << src << \" -> \" << dst << '\\n';",
    "    hanoi(n - 1, aux, src, dst);",
    "}",
]
EX4_HANOI_MAIN = [
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    hanoi(n, 'A', 'B', 'C');",
    "    return 0;",
    "}",
]

# 例题 5：欧几里得 gcd & lcm
EX5_GCD = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll gcd(ll a, ll b)",
    "{",
    "    if (b == 0)",
    "        return a;",
    "    return gcd(b, a % b);",
    "}",
    "ll lcm(ll a, ll b)",
    "{",
    "    return a / gcd(a, b) * b;",
    "}",
]
EX5_MAIN = [
    "int main()",
    "{",
    "    ll a, b;",
    "    cin >> a >> b;",
    "    cout << gcd(a, b) << ' ' << lcm(a, b) << '\\n';",
    "    return 0;",
    "}",
]


# =====================================================================
# 局部辅助绘图组件
# =====================================================================

def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SIZE)


def _draw_pitfall_four_col(s, y, h, num, title, trigger, bad, good, motto, tone="pink"):
    """严格对齐 PPTX_DESIGN_SPEC §7.7：四栏等高结构化避坑卡."""
    add_card(s, 64, y, 1152, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(s, 86, y + 10, 1100, num, title, tone=tone, r=16, num_size=16, title_size=21.5)

    band_y = y + 54
    band_h = h - 68
    gap = 12
    inner_w = 1152 - 44  # x: 86..1194
    col_w = (inner_w - gap * 3) / 4.0

    cols = [
        ("触发原因", trigger, "slate", False),
        ("错误写法", bad, "pink", True),
        ("正确写法", good, "mint", True),
        ("自检口诀", motto, "amber", False),
    ]
    hdr_h = 30
    for idx, (lbl, body, tkey, is_code) in enumerate(cols):
        cx = 86 + idx * (col_w + gap)
        tn = T.TONES[tkey]
        # 子卡外框
        add_rect(s, cx, band_y, col_w, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        # 列头色带（顶圆角 + 底部补直角）
        add_rect(s, cx + 1, band_y + 1, col_w - 2, hdr_h, fill=tn["border"], border=None, radius=9)
        add_rect(s, cx + 1, band_y + hdr_h - 8, col_w - 2, 9, fill=tn["border"], border=None)
        add_text(
            s, cx + 6, band_y + 1, col_w - 12, hdr_h, lbl,
            size=16, color=tn["text"], bold=True, align=PP_ALIGN.CENTER,
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        # 列体文字
        add_text(
            s, cx + 10, band_y + hdr_h + 6, col_w - 20, band_h - hdr_h - 12, body,
            size=16.0, color=tn["text"], bold=False, align=PP_ALIGN.CENTER,
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.20,
            latin_family=T.F_CODE if is_code else T.F_CN,
            code_color=tn["text"],
        )


def _draw_mem_cell(s, x, y, w, h, addr, label, val, tone="sky", extra_label=None):
    """内存格子可视化组件：左上地址标签、上方变量名、中心大号数值."""
    tn = T.TONES[tone]
    # 地址胶囊（放宽避免换行溢出）
    add_text(s, x - 36, y - 28, w + 72, 22, addr, size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    # 格子本体
    add_rect(s, x, y, w, h, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=12)
    add_text(s, x + 6, y + 6, w - 12, h - 12, val, size=32, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    # 下方变量标签
    add_chip(s, x + (w - 94) / 2, y + h + 10, 94, 30, label, tone=tone, size=16)
    if extra_label:
        add_chip(s, x + (w - 112) / 2, y + h + 46, 112, 30, extra_label, tone="amber", size=16)


def _draw_hanoi_mini(s, x, y, w, h, pegs, title, step_tag=None, highlight_peg=None):
    """绘制三柱汉诺塔盘子状态（pegs 为长度 3 的列表，底到顶，数字 1/2/3）."""
    add_rect(s, x, y, w, h, fill=T.WHITE, border=T.CARD_BORDER, border_w=1.4, radius=14)
    # 顶部标题与步骤标签
    if step_tag:
        add_chip(s, x + 12, y + 10, 92, 28, step_tag, tone="sky", size=16)
        add_text(s, x + 110, y + 10, w - 122, 28, title, size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    else:
        add_text(s, x + 10, y + 10, w - 20, 28, title, size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    base_y = y + h - 42
    pole_top = y + 58
    pole_h = base_y - pole_top
    # 底座横板
    add_rect(s, x + 18, base_y, w - 36, 9, fill="#CBD5E1", border=None, radius=4)

    names = ["A", "B", "C"]
    disk_colors = {
        1: ("#FDF0F6", "#E86CA0", "#BE2E6B"),
        2: ("#FFFBEB", "#F59E0B", "#B45309"),
        3: ("#EBF4FF", "#4A90E2", "#2563EB"),
    }
    seg_w = (w - 36) / 3.0
    max_disk_w = seg_w - 14
    disk_h = 24
    for pi in range(3):
        px = x + 18 + seg_w * (pi + 0.5)
        # 柱子竖杆（先画杆，后画盘，保证 Z 序正确）
        p_col = T.PRIMARY if highlight_peg == pi else "#94A3B8"
        add_rect(s, px - 3.5, pole_top, 7, pole_h, fill=p_col, border=None, radius=3)
        # 柱子字母
        add_text(s, px - 18, base_y + 11, 36, 24, names[pi], size=16.5, color=T.PRIMARY_DARK if highlight_peg == pi else T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        # 盘子（从底到顶）
        for di, dsize in enumerate(pegs[pi]):
            dw = max_disk_w * (0.48 + 0.26 * (dsize - 1))
            dy = base_y - (di + 1) * (disk_h + 3) + 1
            dfill, dstroke, dtxt = disk_colors[dsize]
            shp = add_rect(s, px - dw / 2, dy, dw, disk_h, fill=dfill, border=dstroke, border_w=1.8, radius=6)
            tf = shp.text_frame
            tf.word_wrap = False
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
            add_text(s, px - dw / 2, dy, dw, disk_h, str(dsize), size=16, color=dtxt, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)


# =====================================================================
# 41 页幻灯片内容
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · Pre-04 讲", tone="sky", size=17)

    add_text(
        s, 72, 200, 640, 148,
        "函数封装、作用域\n与递归初体验",
        size=54, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 368, 636, 36,
        "Functions, Scope & First Look at Recursion",
        size=20.5, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 420, 118, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 626, 72,
        "学会把大任务拆成可复用的小助手，看懂值传递与\n引用 `&` 的内存差别，用调用栈直觉走进递归世界。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.50,
    )

    add_chip(s, 72, 542, 164, 42, "函数封装", tone="sky", size=16.5)
    add_chip(s, 250, 542, 178, 42, "引用与作用域", tone="mint", size=16.5)
    add_chip(s, 442, 542, 170, 42, "递归调用栈", tone="violet", size=16.5)

    add_text(
        s, 72, 640, 640, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )

    # 右侧预览卡：三大核心能力层级图
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 770, 160, 412, 34, "本讲三大核心心法预览", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_flow_node(s, 778, 220, 396, 76, "1. 黑盒小助手（函数）", "输入实参 → 独立计算 → return 结果", tone="sky", title_size=20, sub_size=16)
    add_arrow(s, 976, 298, 976, 330, color=T.PRIMARY, width_px=2.4)
    add_flow_node(s, 778, 334, 396, 76, "2. 内存与寿命（& 与作用域）", "值复制 vs 引用改原格 · 防遮蔽与脏值", tone="mint", title_size=20, sub_size=16)
    add_arrow(s, 976, 412, 976, 444, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 778, 448, 396, 76, "3. 调用栈与自相似（递归）", "fact(4) · 汉诺塔 · gcd(48, 18)", tone="violet", title_size=20, sub_size=16)
    add_callout(s, 778, 540, 396, 42, "5 道完整可编译 C++17 例题", tone="amber", size=16.5)


def slide_02_map(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "本讲学习路线：从写大段代码到拆解递归")

    # 顶部前置衔接条
    add_rect(s, 64, 146, 1152, 46, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=12)
    add_text(
        s, 86, 146, 1108, 46,
        "前置基础（Pre-01 至 Pre-03）：掌握变量、分支、`for`/`while` 循环与一维数组 → 今天把重复逻辑打包成**函数**！",
        size=18.5, color=T.TONES["slate"]["text"], valign=MSO_ANCHOR.MIDDLE,
    )

    # 4 大模块卡片
    mods = [
        ("01", "函数封装", "sky", "黑盒模型 · 返回与 `void`\n形参 vs 实参 · 前向声明\n拆函数降 Bug 率"),
        ("02", "参数传递", "mint", "值传递复制副本图\n引用 `&` 直改原格\n`const vector<int> &v`"),
        ("03", "作用域寿命", "amber", "全局变量 vs 局部变量\n同名变量遮蔽嵌套图\n大数组放全局防爆栈"),
        ("04", "递归初体验", "violet", "最小出口 + 缩小规模\n`fact(4)` 压栈弹栈图\n汉诺塔与 `gcd` 轨迹"),
    ]
    cw = 270
    gap = 24
    for i, (num, title, tone, desc) in enumerate(mods):
        cx = 64 + i * (cw + gap)
        add_card(s, cx, 214, cw, 240, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 18, 238, cw - 36, num, title, tone=tone, r=18, num_size=16.5, title_size=22)
        add_text(s, cx + 20, 296, cw - 40, 134, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.55)
        if i < 3:
            add_arrow(s, cx + cw + 4, 334, cx + cw + gap - 4, 334, color=T.TONES[tone]["strong"], width_px=2.2)

    # 底部 5 道完整例题一览
    add_card(s, 64, 478, 1152, 174, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 496, 1100, 32, "本讲 5 道完整独立 C++17 例题（全部通过 `g++-15` 严格编译自测）", size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    chips = [
        ("例 1：回文质数", "sky", 204),
        ("例 2：引用交换与统计", "mint", 224),
        ("例 3：递归求阶乘", "violet", 204),
        ("例 4：汉诺塔 n = 3", "amber", 214),
        ("例 5：欧几里得 gcd", "pink", 208),
    ]
    tx = 90
    for txt, tone, w in chips:
        add_chip(s, tx, 546, w, 40, txt, tone=tone, size=16.5)
        tx += w + 13
    add_text(s, 90, 600, 1100, 34, "配套 4 张四栏结构化避坑卡 + 3 道读代码自测题，学完即可平滑进入 **Pre-05（结构体、二维数组与调试心法）**。", size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 2)


def slide_03_why_func(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 函数封装", "为什么需要函数：把大任务拆成打包小助手")

    # 左：没有函数（面条代码）
    add_card(s, 64, 150, 560, 412, tone="white", radius=14, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 172, 512, "×", "全部挤在 main 里（面条代码）", tone="pink", r=18, num_size=18, title_size=22)
    add_rect(s, 88, 226, 512, 236, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=12)
    blocks = [
        (112, 246, 464, 52, "读入数据 + 写 20 行判断质数逻辑"),
        (112, 312, 464, 52, "又嵌套 18 行翻转数字判断回文逻辑"),
        (112, 378, 464, 62, "别处还要判质数？再复制粘贴一遍…"),
    ]
    for bx, by, bw, bh, txt in blocks:
        add_rect(s, bx, by, bw, bh, fill=T.WHITE, border=T.TONES["pink"]["strong"], border_w=1.3, radius=8)
        add_text(s, bx + 12, by, bw - 24, bh, txt, size=18, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 88, 478, 512, 74, [
        "变量名容易撞车（`i`、`j`、`cnt`、`flag` 满天飞）",
        "改一处边界要找遍整个文件，极易漏改",
    ], size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=6, line_spacing=1.3)

    # 右：函数拆解（清晰模块）
    add_card(s, 656, 150, 560, 412, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 172, 512, "√", "按职责拆成小助手（清晰好改）", tone="mint", r=18, num_size=18, title_size=22)
    add_flow_node(s, 816, 230, 240, 58, "main() 总指挥", "只负责读入与协调", tone="sky", title_size=19.5, sub_size=16)
    add_arrow(s, 880, 290, 796, 338, color=T.TONES["mint"]["strong"], width_px=2.3)
    add_arrow(s, 992, 290, 1076, 338, color=T.TONES["mint"]["strong"], width_px=2.3)
    add_flow_node(s, 682, 342, 232, 86, "isPrime(x)", "专注判断是不是质数", tone="mint", title_size=19.5, sub_size=16)
    add_flow_node(s, 958, 342, 232, 86, "isPal(x)", "专注判断是不是回文", tone="violet", title_size=19.5, sub_size=16)
    add_bullets(s, 680, 456, 512, 92, [
        "**写一次，到处用**：调用一行抵二十行",
        "**名字即注释**：读 `main()` 就像读中文提纲",
        "**独立排错**：哪步算错只查对应小函数",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.3)

    add_callout(s, 64, 582, 1152, 62, "核心直觉：一个好函数只做**一件明确的小事**，让 `main()` 清爽得像目录。", tone="sky", size=20)
    _ftr(s, 3)


def slide_04_blackbox(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 函数封装", "函数的黑盒模型：输入、处理与输出")

    # 顶层背景容器
    add_card(s, 64, 152, 1152, 310, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 174, 1100, 32, "以「求两数之和 `add(3, 5)`」为例：调用者只需要关心**喂进去什么**和**吐出来什么**", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 左侧：输入实参
    add_flow_node(s, 102, 250, 210, 116, "输入（实参）", "a = 3,  b = 5", tone="mint", title_size=21, sub_size=18.5)
    add_arrow(s, 318, 308, 434, 308, color=T.PRIMARY, width_px=3.0)
    add_chip(s, 326, 264, 100, 32, "传递参数", tone="sky", size=16)

    # 中央：黑盒机器
    add_rect(s, 440, 224, 400, 172, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=2.4, radius=18)
    add_rect(s, 456, 240, 368, 40, fill=T.PRIMARY, border=None, radius=10)
    add_text(s, 456, 240, 368, 40, "函数黑盒：int add(int x, int y)", size=18.5, color=T.WHITE, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 466, 296, 348, 36, "内部执行：int s = x + y;", size=19, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 466, 340, 348, 36, "执行出口：return s;", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 右侧：输出返回值
    add_arrow(s, 846, 308, 962, 308, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_chip(s, 854, 264, 100, 32, "返回结果", tone="violet", size=16)
    add_flow_node(s, 968, 250, 210, 116, "输出（返回值）", "int 结果 = 8", tone="violet", title_size=21, sub_size=18.5)

    # 下方三张小卡片
    items = [
        ("1. 可输入 0 到多个", "也可以完全不传参，例如 `void init()` 清空数组。", "sky"),
        ("2. 内部细节可隐藏", "就像微波炉：按下“加热 1 分钟”，不必懂内部电路。", "mint"),
        ("3. 最多返回 1 个值", "用 `return` 送回；想带回多个结果请用引用 `&`。", "amber"),
    ]
    cw = 368
    gap = 24
    for i, (t, d, tone) in enumerate(items):
        cx = 64 + i * (cw + gap)
        add_card(s, cx, 488, cw, 160, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_text(s, cx + 24, 510, cw - 40, 34, t, size=21, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, cx + 24, 554, cw - 40, 78, d, size=18.5, color=T.TEXT_SUB, line_spacing=1.42)
    _ftr(s, 4)


def slide_05_syntax(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 函数封装", "函数定义五要素与调用执行流程")

    # 顶部解剖卡
    add_card(s, 64, 150, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 170, 1100, 32, "一行行看懂函数长什么样（遵循 Allman 大括号：左 `{` 单独占一行）", size=19.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    # 五个色块拼成完整函数头
    parts = [
        ("int", "① 返回类型", "sky", 120),
        ("square", "② 函数名", "mint", 156),
        ("(int x)", "③ 形参列表", "violet", 176),
        ("{ return x * x; }", "④ 函数体 + ⑤ 出口", "amber", 340),
    ]
    px = 96
    for code, lbl, tone, pw in parts:
        tn = T.TONES[tone]
        add_rect(s, px, 224, pw, 62, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=10)
        add_text(s, px + 6, 224, pw - 12, 62, code, size=21, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_arrow(s, px + pw / 2, 290, px + pw / 2, 316, color=tn["strong"], width_px=2.0)
        add_chip(s, px + 4, 322, pw - 8, 34, lbl, tone=tone, size=16)
        px += pw + 22

    # 补充小贴士在右侧空位
    add_rect(s, 962, 222, 224, 146, fill=T.CODE_BG, border=T.CODE_BORDER, border_w=1.4, radius=12)
    add_text(s, 978, 232, 192, 28, "Allman 规范写法", size=16.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 978, 266, 192, 92, "int square(int x)\n{\n    return x * x;\n}", size=16.0, color=T.CODE_TEXT, latin_family=T.F_CODE, line_spacing=1.25)

    # 下方：调用时 CPU 执行顺序流程图
    add_card(s, 64, 404, 1152, 248, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 90, 424, 1100, 32, "当 `main()` 里写下 `int ans = square(6);` 时，电脑按以下 4 步跳来跳去：", size=20, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    steps = [
        ("1. 暂停 main", "记住下一行位置", "slate"),
        ("2. 传入参数", "把 6 复制给 x", "sky"),
        ("3. 计算返回", "算出 36 并 return", "mint"),
        ("4. 回到 main", "ans 接住 36 继续跑", "violet"),
    ]
    sw = 240
    sg = 46
    for i, (st, sd, tone) in enumerate(steps):
        sx = 90 + i * (sw + sg)
        add_flow_node(s, sx, 480, sw, 92, st, sd, tone=tone, title_size=19.5, sub_size=16.5)
        if i < 3:
            add_arrow(s, sx + sw + 6, 526, sx + sw + sg - 6, 526, color=T.PRIMARY, width_px=2.4)
    add_text(s, 90, 594, 1100, 34, "重要：**`return` 一执行，函数立刻结束**，写在 `return` 后面的语句不会被运行到！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 5)


def slide_06_void_vs_ret(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 函数封装", "有返回值函数 vs void 无返回值函数")

    # 左卡：有返回值
    add_card(s, 64, 144, 560, 232, tone="white", radius=14, accent_top=T.PRIMARY)
    add_badge_title_row(s, 86, 162, 516, "1", "有返回值（int / ll / bool / double）", tone="sky", r=17, num_size=16, title_size=21)
    add_code_box(s, 86, 208, 516, [
        "int getMax(int a, int b)",
        "{",
        "    if (a > b) return a;",
        "    return b;",
        "}",
    ], title="with_return.cpp", size_px=17.5, line_h_px=21.5, head_h=30, pad_y=6, show_ln=False, title_size=15.5)

    # 右卡：void 无返回值
    add_card(s, 656, 144, 560, 232, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 162, 516, "2", "void 无返回值（只做事，不吐结果）", tone="mint", r=17, num_size=16, title_size=21)
    add_code_box(s, 678, 208, 516, [
        "void printLine(int n)",
        "{",
        "    while (n--) cout << '-';",
        "    cout << '\\n';",
        "}",
    ], title="void_demo.cpp", size_px=17.5, line_h_px=21.5, head_h=30, pad_y=6, show_ln=False, title_size=15.5)

    # 底部对比表格（4 行）
    add_table(
        s, 64, 398, 1152, 248,
        headers=["对比维度", "有返回值函数（如 `int` / `bool`）", "`void` 无返回值函数"],
        rows=[
            ["典型用途", "算出结果、判断真假（`isPrime`、`gcd`）", "打印输出、初始化数组、修改引用参数"],
            ["`return` 写法", "每条分支必须写 `return 表达式;`", "可以不写；需要提前退出时写 `return;`"],
            ["调用方式", "`int x = getMax(a, b);` 或写进 `if` 里", "单独占一行：`printLine(10);`"],
            ["常见报错", "某条分支漏写 `return`（未定义行为）", "误写 `cout << printLine(5);`（编译报错）"],
        ],
        col_widths=[216, 468, 468],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    _ftr(s, 6)


def slide_07_param_arg(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 函数封装", "形参 vs 实参：模板占位符与真实数据")

    # 顶部配对流程图
    add_card(s, 64, 150, 1152, 286, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 90, 170, 1100, 32, "调用时按**从左到右的位置**一一对号入座（变量名字完全不必相同！）", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 调用端（实参）
    add_rect(s, 118, 224, 420, 108, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=14)
    add_text(s, 134, 234, 388, 28, "调用处：实参（真实递过去的数据）", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_chip(s, 160, 272, 156, 42, "a = 12", tone="white", size=18.5)
    add_chip(s, 340, 272, 156, 42, "b = 5", tone="white", size=18.5)

    # 定义端（形参）
    add_rect(s, 742, 224, 420, 108, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=14)
    add_text(s, 758, 234, 388, 28, "定义处：形参（接数据的形式占位符）", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_chip(s, 784, 272, 156, 42, "int x", tone="white", size=18.5)
    add_chip(s, 964, 272, 156, 42, "int y", tone="white", size=18.5)

    # 配对箭头（两条清晰平行箭头 + 标签）
    add_arrow(s, 544, 260, 736, 260, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 544, 300, 736, 300, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_chip(s, 578, 240, 124, 28, "第 1 个 → x", tone="sky", size=16)
    add_chip(s, 578, 308, 124, 28, "第 2 个 → y", tone="violet", size=16)

    add_text(s, 118, 360, 1044, 54, "调用表达式 `int diff = sub(a, b);`  →  执行 `int sub(int x, int y)` 得到 `x = 12, y = 5`  →  返回 `7`", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 底部三条核心规则
    cards = [
        ("个数必须一致", "定义 2 个形参，调用时就必须传 2 个实参（少一个直接 CE）。", "sky"),
        ("顺序决定配对", "`sub(b, a)` 会把 `5` 给 `x`、`12` 给 `y`，算出 `-7` 而不是 `7`。", "amber"),
        ("类型尽量匹配", "传 `int` 给 `double` 会隐式转换，传 `double` 给 `int` 会丢小数！", "pink"),
    ]
    cw = 368
    for i, (t, d, tone) in enumerate(cards):
        cx = 64 + i * (cw + 24)
        add_card(s, cx, 460, cw, 186, tone="white", radius=14, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 22, 484, cw - 44, str(i + 1), t, tone=tone, r=17, num_size=16, title_size=21)
        add_text(s, cx + 22, 540, cw - 44, 88, d, size=18.5, color=T.TEXT_SUB, line_spacing=1.45)
    _ftr(s, 7)


def slide_08_forward_decl(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 函数封装", "前向声明与竞赛中“先写辅助再写 main”")

    # 左卡：推荐方式（辅助函数放上面）
    add_card(s, 64, 146, 560, 424, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 86, 168, 516, "√", "推荐：先写辅助函数，最后写 main", tone="mint", r=17, num_size=17, title_size=21)
    add_code_box(s, 86, 218, 516, [
        "#include <bits/stdc++.h>",
        "using namespace std;",
        "int square(int x)    // 先定义",
        "{",
        "    return x * x;",
        "}",
        "int main()           // 再调用",
        "{",
        "    cout << square(5) << '\\n';",
        "    return 0;",
        "}",
    ], title="recommended.cpp", hl_lines=[3, 9], size_px=17.5, line_h_px=25.2, head_h=34, pad_y=8, show_ln=True, title_size=15.5)

    # 右卡：前向声明（互相调用必备）
    add_card(s, 656, 146, 560, 424, tone="white", radius=14, accent_top=T.PRIMARY)
    add_badge_title_row(s, 678, 168, 516, "i", "需要互调时：在顶部补一行前向声明", tone="sky", r=17, num_size=17, title_size=21)
    add_code_box(s, 678, 218, 516, [
        "#include <bits/stdc++.h>",
        "using namespace std;",
        "int square(int x);   // 前向声明（带分号）",
        "int main()",
        "{",
        "    cout << square(5) << '\\n';",
        "    return 0;",
        "}",
        "int square(int x)    // 真正实现",
        "{",
        "    return x * x;",
        "}",
    ], title="forward_decl.cpp", hl_lines=[3, 9], size_px=17.5, line_h_px=23.4, head_h=34, pad_y=6, show_ln=True, title_size=15.5)

    add_callout(s, 64, 584, 1152, 62, "编译器从上往下读代码！函数 A 调用函数 B 时，**B 必须已经在上面出现过**（定义或声明均可）。", tone="amber", size=19.5)
    _ftr(s, 8)


def slide_09_debug_benefit(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 函数封装", "小函数如何降低 Bug 率与调试成本")

    cards = [
        ("01", "单独测一个函数", "sky", "程序 WA 时，先在 `main()` 里只喂一个数给 `isPrime(9)` 打印结果。\n5 秒内就能锁定是哪个小助手算错了！"),
        ("02", "逻辑边界更清晰", "mint", "把复杂嵌套循环拆平：外层枚举、内层调用函数。\n缩进最多 2 层，不再看漏花括号。"),
        ("03", "一处修复处处生效", "violet", "比如发现判质数漏了 `x < 2`，只要改 `isPrime` 里的一行，\n全程序 5 个调用点同时变正确。"),
    ]
    cw = 368
    for i, (num, title, tone, desc) in enumerate(cards):
        cx = 64 + i * (cw + 24)
        add_card(s, cx, 156, cw, 250, tone="white", radius=14, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 22, 182, cw - 44, num, title, tone=tone, r=18, num_size=16.5, title_size=21.5)
        add_text(s, cx + 22, 240, cw - 44, 146, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.52)

    # 底部：竞赛排查故障三步流水线
    add_card(s, 64, 434, 1152, 212, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 456, 1100, 32, "考场“分块排错”三步法：比从头到尾盯 80 行代码快 5 倍", size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    steps = [
        ("Step 1：看函数名", "哪部分输出不对，先找负责它的函数", "sky"),
        ("Step 2：打桩测试", "在函数首尾打印输入参数与返回值", "amber"),
        ("Step 3：缩小修补", "只修这 10 行，重新跑全部样例", "mint"),
    ]
    sw = 322
    sg = 64
    for i, (st, sd, tone) in enumerate(steps):
        sx = 90 + i * (sw + sg)
        add_flow_node(s, sx, 506, sw, 106, st, sd, tone=tone, title_size=20, sub_size=16.5)
        if i < 2:
            add_arrow(s, sx + sw + 8, 559, sx + sw + sg - 8, 559, color=T.PRIMARY, width_px=2.6)
    _ftr(s, 9)


def slide_10_ex1_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1：回文质数", "题目拆解：用两个小函数串联流水线")

    # 题目卡
    add_card(s, 64, 148, 1152, 106, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 162, 1100, 28, "题目描述：统计区间 [l, r] 内有多少个「回文质数」（1 ≤ l ≤ r ≤ 10^{5}）", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 90, 198, 1100, 42, "定义：一个正整数**既是质数**，又**正读反读完全一样**（如 2, 11, 101, 131）。样例：输入 `1 20` → 输出 `5`。", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    # 流水线流程图
    add_card(s, 64, 274, 1152, 160, tone="white", radius=14)
    add_text(s, 90, 290, 1100, 28, "双函数流水线：利用 `&&` 短路，先筛质数（或回文），两关都过才 `cnt++`", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    nodes = [
        ("枚举整数 i", "i = l .. r", "slate"),
        ("isPrime(i)", "i ≥ 2 且无因子", "sky"),
        ("isPal(i)", "翻转 rev == raw", "violet"),
        ("cnt++", "答案加 1", "mint"),
    ]
    nw = 224
    ng = 68
    for i, (nt, ns, tone) in enumerate(nodes):
        nx = 90 + i * (nw + ng)
        add_flow_node(s, nx, 332, nw, 80, nt, ns, tone=tone, title_size=20, sub_size=16)
        if i < 3:
            add_arrow(s, nx + nw + 8, 372, nx + nw + ng - 8, 372, color=T.PRIMARY, width_px=2.4)
            add_text(s, nx + nw + 4, 336, ng - 8, 28, "是" if i > 0 else "进入", size=16, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 样例 [1, 20] 中候选质数筛选数组条
    add_card(s, 64, 456, 1152, 196, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 90, 474, 1100, 30, "样例手算核验：[1, 20] 中特判 1 与所有质数筛选结果（绿色 = 回文质数，共 5 个）", size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 90, 536,
        items=["1", "2", "3", "5", "7", "11", "13", "17", "19"],
        indices=["非质", "回文", "回文", "回文", "回文", "回文", "13≠31", "17≠71", "19≠91"],
        tones=["slate", "mint", "mint", "mint", "mint", "mint", "pink", "pink", "pink"],
        cell_w=108, cell_h=52, gap=12, size=20, index_size=16, center_in=(64, 1152),
    )
    add_text(s, 90, 606, 1100, 30, "答案计数：`2, 3, 5, 7, 11` 共 **5** 个（注意特判 `1` 不是质数！）。", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 10)


def slide_11_ex1_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1：回文质数", "代码实现（1/2）：编写两个独立判断函数")

    # 左右并排两个代码框（isPrime + isPal），宽敞不拥挤
    add_code_box(s, 64, 148, 564, EX1_ISPRIME, title="palindrome_prime.cpp (1/3)", hl_lines=[5, 7], size_px=17.5, line_h_px=26.0, head_h=34, pad_y=8, show_ln=True, start_ln=1, title_size=15.5)
    add_code_box(s, 652, 148, 564, EX1_ISPAL, title="palindrome_prime.cpp (2/3)", hl_lines=[3, 6, 9], size_px=17.5, line_h_px=26.0, head_h=34, pad_y=8, show_ln=True, start_ln=12, title_size=15.5)

    # 下左：要点解析
    add_card(s, 64, 504, 564, 150, tone="white", radius=14, accent_left=T.PRIMARY)
    add_badge_title_row(s, 86, 518, 520, "1", "设计要点（必记两件事）", tone="sky", r=16, num_size=16, title_size=20)
    add_bullets(s, 86, 558, 520, 88, [
        "`x < 2` 直接 `return false;`；枚举因子到 `i * i <= x`",
        "`raw = x` 备份原值，否则翻转结束后 `x` 会变成 `0`！",
    ], size=17.0, space_after=6, line_spacing=1.30)

    # 下右：x = 131 翻转手推表
    add_card(s, 652, 504, 564, 150, tone="white", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 676, 516, 516, 26, "手推 `isPal(131)`：3 轮后 `rev == raw`（131 == 131）", size=17.0, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 674, 552, 520, 84,
        headers=["轮次", "x % 10", "新 rev", "新 x"],
        rows=[
            ["第 1→2→3 轮", "1, 3, 1", "1, 13, 131", "13, 1, 0"],
        ],
        col_widths=[146, 114, 146, 114],
        header_size=16, cell_size=16,
        aligns=[PP_ALIGN.CENTER] * 4,
        col_code=[False, True, True, True],
    )
    _ftr(s, 11)


def slide_12_ex1_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1：回文质数", "代码实现（2/2）：主函数调用与边界核验")

    add_code_box(s, 64, 152, 692, EX1_MAIN, title="palindrome_prime.cpp (3/3)", hl_lines=[7, 8], size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, show_ln=True, start_ln=22, title_size=15.5)

    # 右上：边界提醒
    add_card(s, 780, 152, 436, 224, tone="white", radius=14, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 802, 174, 392, "!", "易错边界提醒", tone="amber", r=17, num_size=17, title_size=21)
    add_bullets(s, 802, 226, 392, 134, [
        "**短路顺序**：`isPrime(i) && isPal(i)` 中若前为假，跳过后一个函数",
        "**提速技巧**：更大数据可先判回文再判质数",
        "**防溢出**：`x` 到 10^{5} 时，`i` 仅跑到约 `316`",
    ], size=18.0, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.32)

    # 右下：实测样例核验表
    add_card(s, 780, 396, 436, 232, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 802, 414, 392, 30, "样例与边界实测结果", size=19.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 802, 452, 392, 160,
        headers=["输入 l r", "输出", "命中的数（部分）"],
        rows=[
            ["1 20", "5", "2, 3, 5, 7, 11"],
            ["10 150", "3", "11, 101, 131"],
            ["1 1", "0", "特判 1 非质数"],
        ],
        col_widths=[116, 76, 200],
        header_size=16.5, cell_size=16.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
    )
    add_callout(s, 64, 578, 692, 62, "完整程序 = 第 11 页两函数 + 本页 `main()`，已编译通过。", tone="mint", size=18.5)
    _ftr(s, 12)


def slide_13_val_vs_ref(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 参数传递", "值传递 vs 引用传递 `&`：双栏内存格子图")

    # 左栏：值传递（复制副本）
    add_card(s, 64, 148, 560, 424, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 86, 170, 516, "A", "值传递：`void addOne(int a)`", tone="pink", r=17, num_size=16, title_size=21.5)
    add_text(s, 86, 214, 516, 30, "传参时**复制一份新副本**，改的是新格子，原变量纹丝不动！", size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    _draw_mem_cell(s, 116, 290, 144, 96, "地址 0x10", "main 的 x", "5", tone="slate")
    add_arrow(s, 272, 338, 392, 338, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_chip(s, 282, 296, 100, 30, "复制一份", tone="pink", size=16)
    _draw_mem_cell(s, 404, 290, 144, 96, "地址 0x20", "形参 a", "5→6", tone="pink")

    add_rect(s, 90, 452, 508, 104, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=12)
    add_text(s, 108, 460, 472, 88, "执行 `a++;` 后：\n`0x20` 变成 `6`，但函数结束就销毁！\n回到 `main()` 打印 `x` → 仍然是 **`5`**。", size=17.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 右栏：引用传递（贴第二张标签）
    add_card(s, 656, 148, 560, 424, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 170, 516, "B", "引用传递：`void addOne(int &a)`", tone="mint", r=17, num_size=16, title_size=21.5)
    add_text(s, 678, 214, 516, 30, "加了 **`&`** 后不新建格子，而是给原格子**贴第二张名字标签**！", size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    _draw_mem_cell(s, 780, 282, 168, 98, "地址 0x10（同一格）", "main 的 x", "5→6", tone="mint", extra_label="别名 &a")
    # 右侧解释小卡
    add_rect(s, 976, 286, 216, 94, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 990, 294, 188, 78, "不申请新内存\n不复制数据\n`a` 就是 `x` 本人", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)
    add_arrow(s, 972, 333, 954, 333, color=T.TONES["mint"]["strong"], width_px=2.2)

    add_rect(s, 682, 452, 508, 104, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 700, 460, 472, 88, "执行 `a++;` 后：\n直接修改地址 `0x10` 里的内容！\n回到 `main()` 打印 `x` → 真的变成 **`6`**。", size=17.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(s, 64, 590, 1152, 58, "一句话秒记：无 `&` 是**复印件**（改不回原件）；有 `&` 是**真身别名**（一改全改）。", tone="sky", size=19.5)
    _ftr(s, 13)


def slide_14_pass_guide(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 参数传递", "选型速查：什么时候用值、引用或常量引用")

    add_table(
        s, 64, 160, 1152, 332,
        headers=["参数写法", "是否拷贝", "能否改原变量", "最适合的场景"],
        rows=[
            ["int x / ll x", "拷贝 4–8 B", "不能", "普通小整数、小数、字符，只需读取数值"],
            ["int &x", "零拷贝", "能", "交换两数、通过参数带回多个计算结果"],
            ["const vector<int> &v", "零拷贝", "不能（只读保护）", "传大数组、`string`、`vector` 只读取不修改"],
            ["vector<int> &v", "零拷贝", "能", "在函数里原地排序、插入或修改大容器"],
        ],
        col_widths=[292, 174, 210, 476],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["white", "mint", "sky", "amber"],
        col_code=[True, False, False, False],
    )

    add_card(s, 64, 514, 1152, 138, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 534, 1100, 32, "`const` 就像一道透明玻璃罩：", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 90, 574, 1100, 66, [
        "加上 `const` 后，既享受 **`&` 零拷贝的极速**，又让编译器帮你拦住“手滑改错数据”的 Bug！",
    ], size=19, space_after=4, line_spacing=1.35)
    _ftr(s, 14)


def slide_15_array_vector_tle(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 参数传递", "数组参数退化与 vector 按值拷贝 TLE 警报")

    # 上卡：传统 C 数组参数退化
    add_card(s, 64, 148, 1152, 224, tone="white", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 86, 168, 1100, "1", "C 数组传参会“退化”成首地址：不自带长度，所以要多传一个 `n`", tone="amber", r=17, num_size=16, title_size=21)
    add_array_strip(
        s, 90, 246, ["12", "5", "29", "8", "16"],
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["sky", "white", "white", "white", "white"],
        cell_w=78, cell_h=48, gap=8, size=18.5, index_size=16,
    )
    add_arrow(s, 130, 330, 130, 300, color=T.PRIMARY, width_px=2.2)
    add_text(s, 86, 332, 340, 28, "仅传首地址（不复制元素！）", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_code_box(s, 558, 220, 634, [
        "void work(int arr[], int n) // 必须多传 n",
        "{",
        "    arr[1] = 99; // 直接改原数组！",
        "}",
    ], title="array_decay.cpp", size_px=17.5, line_h_px=24.5, head_h=34, pad_y=6, show_ln=False, title_size=15.5)

    # 下卡：vector 按值拷贝导致 TLE
    add_card(s, 64, 396, 1152, 256, tone="white", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 86, 416, 1100, "2", "头号性能陷阱：把大 `vector<int>` 按值传进循环或递归 → 直接 TLE！", tone="pink", r=17, num_size=16, title_size=21)

    # 左右对比：拷贝 vs 引用
    add_rect(s, 86, 472, 540, 116, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.5, radius=12)
    add_text(s, 108, 484, 496, 30, "错误：`int getSum(vector<int> v)`", size=18.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 108, 520, 496, 56, "每次调用都复制 10^{5} 个整数！\n调用 10^{4} 次 → 执行 10^{9} 次拷贝 → **必 TLE**", size=17.5, color=T.TONES["pink"]["text"], line_spacing=1.35)

    add_rect(s, 650, 472, 542, 116, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.5, radius=12)
    add_text(s, 672, 484, 498, 30, "正确：`int getSum(const vector<int> &v)`", size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 672, 520, 498, 56, "只传递一个引用标签，**零拷贝 `O(1)`**！\n调用 10^{4} 次瞬间完成，还防误改原容器", size=17.5, color=T.TONES["mint"]["text"], line_spacing=1.35)

    add_text(s, 86, 604, 1106, 30, "竞赛铁律：传 `string`、`vector`、`map` 等容器进函数，**顺手写 `const 类型 &名字`**！", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 15)


def slide_16_ex2_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2：引用交换与统计", "题目拆解：用引用参数同时带回多个结果")

    add_card(s, 64, 148, 1152, 108, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 162, 1100, 28, "任务描述：读入长度为 `n` 的数组 `a[1..n]`，先交换首尾元素，再统计最大、最小、总和", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 90, 198, 1100, 42, "痛点：普通 `return` 一次只能返回一个值！利用**引用参数 `int &mx, int &mn, int &sum`**，一次遍历同时带回 3 个答案。", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    # 数据流图
    add_card(s, 64, 278, 1152, 368, tone="white", radius=14)
    add_text(s, 90, 298, 1100, 30, "样例输入：`n = 5`，`a = [12, 5, 29, 8, 16]`", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_array_strip(
        s, 90, 366, ["12", "5", "29", "8", "16"],
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["amber", "white", "white", "white", "amber"],
        cell_w=92, cell_h=54, gap=14, size=20, index_size=16, center_in=(64, 520),
    )
    add_arrow(s, 588, 393, 668, 393, color=T.PRIMARY, width_px=2.8)
    add_chip(s, 586, 350, 84, 30, "mySwap", tone="sky", size=16)

    add_array_strip(
        s, 680, 366, ["16", "5", "29", "8", "12"],
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["mint", "white", "white", "white", "mint"],
        cell_w=92, cell_h=54, gap=14, size=20, index_size=16, center_in=(676, 520),
    )

    # 清晰的 S 形数据流：左数组 -> mySwap -> 右数组 -> calcStats -> 三个返回值
    add_arrow(s, 936, 430, 936, 476, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 796, 484, 360, 116, "calcStats(n, mx, mn, sum)", "引用参数直接写回 main 变量", tone="violet", title_size=20, sub_size=16.5)
    add_arrow(s, 788, 542, 722, 542, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 110, 484, 184, 116, "mx = 29", "最大值", tone="mint", title_size=22, sub_size=16.5)
    add_flow_node(s, 314, 484, 184, 116, "mn = 5", "最小值", tone="sky", title_size=22, sub_size=16.5)
    add_flow_node(s, 518, 484, 196, 116, "sum = 70", "总和", tone="amber", title_size=22, sub_size=16.5)
    _ftr(s, 16)


def slide_17_ex2_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2：引用交换与统计", "代码实现（1/2）：mySwap 与 calcStats")

    # 左右并排：左边 mySwap(10 行)，右边 calcStats(14 行)
    add_code_box(s, 64, 148, 502, EX2_SWAP, title="swap_stats.cpp (1/3)", hl_lines=[5, 7, 8, 9], size_px=17.5, line_h_px=25.0, head_h=34, pad_y=8, show_ln=True, start_ln=1, title_size=15.5)
    add_code_box(s, 586, 148, 630, EX2_STATS, title="swap_stats.cpp (2/3)", hl_lines=[1, 3, 4, 5], size_px=17.5, line_h_px=24.0, head_h=34, pad_y=6, show_ln=True, start_ln=11, title_size=15.5)

    # 下左：tmp 三步交换水平图（使用 Hiragino 避开 Menlo 缺 ①②③）
    add_card(s, 64, 540, 584, 114, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 86, 550, 540, 24, "三步交换原理（两杯水互换）", size=17.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    steps = [
        ("1. tmp = x", "存 12", "slate"),
        ("2. x = y", "x 变 16", "sky"),
        ("3. y = tmp", "y 变 12", "mint"),
    ]
    for i, (st, sd, tone) in enumerate(steps):
        sx = 86 + i * 184
        tn = T.TONES[tone]
        add_rect(s, sx, 582, 168, 58, fill=tn["fill"], border=tn["strong"], border_w=1.5, radius=10)
        add_text(s, sx + 6, 586, 156, 26, st, size=16.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, sx + 6, 612, 156, 22, sd, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        if i < 2:
            add_arrow(s, sx + 170, 611, sx + 182, 611, color=T.PRIMARY, width_px=2.0)

    # 下右：初值为什么不能写 0
    add_card(s, 668, 540, 548, 114, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 690, 552, 504, "!", "为什么初值必须写 `a[1]` 而非 `0`？", tone="mint", r=15, num_size=15, title_size=18.5)
    add_text(s, 690, 590, 504, 52, "若数组全是负数，把 `mx` 初值设为 `0` 会误输出 `0`！\n初始化为 `a[1]` 对正数、负数、全相等都绝对正确。", size=16.5, color=T.TEXT_SUB, line_spacing=1.28)
    _ftr(s, 17)


def slide_18_ex2_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2：引用交换与统计", "代码实现（2/2）：主函数调用与输出核验")

    add_code_box(s, 64, 152, 692, EX2_MAIN, title="swap_stats.cpp (3/3)", hl_lines=[7, 8], size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, show_ln=True, start_ln=25, title_size=15.5)

    add_card(s, 780, 152, 436, 258, tone="white", radius=14, accent_top=T.TONES["sky"]["strong"])
    add_badge_title_row(s, 802, 172, 392, "√", "样例完整输出追踪", tone="sky", r=17, num_size=17, title_size=21)
    add_rect(s, 802, 222, 392, 66, fill=T.CODE_BG, border=T.CODE_BORDER, radius=10)
    add_text(s, 818, 228, 360, 54, "输入：\n5 / 12 5 29 8 16", size=17, color=T.CODE_TEXT, latin_family=T.F_CODE, line_spacing=1.2)
    add_rect(s, 802, 300, 392, 92, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 818, 308, 360, 76, "输出：\n29 5 70\n16 12", size=17, color=T.TONES["mint"]["text"], bold=True, latin_family=T.F_CODE, line_spacing=1.22)

    add_card(s, 780, 428, 436, 212, tone="white", radius=14, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 802, 448, 392, "i", "考场实战小贴士", tone="amber", r=17, num_size=16, title_size=21)
    add_bullets(s, 802, 498, 392, 126, [
        "C++ 标准库已经内置 `swap(x, y)`，内部同样用的是引用 `&`！",
        "写 `mySwap` 是为了亲手验证引用传递怎么改写外部变量。",
    ], size=18.0, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.35)
    add_callout(s, 64, 578, 692, 62, "留意 `mx, mn, sum` 在调用前无需赋值，由函数内部负责初始化。", tone="sky", size=18.5)
    _ftr(s, 18)


def slide_19_scope_life(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 作用域与生命周期", "全局变量 vs 局部变量：可见范围与寿命")

    # 双栏内存图示
    add_card(s, 64, 148, 560, 224, tone="white", radius=14, accent_top=T.PRIMARY)
    add_badge_title_row(s, 86, 168, 516, "G", "全局变量（写在所有函数外）", tone="sky", r=17, num_size=16, title_size=21.5)
    add_rect(s, 86, 218, 516, 132, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=1.6, radius=12)
    add_text(s, 108, 228, 472, 32, "`int g = 0;  int a[Maxn + 5];`", size=18.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_bullets(s, 108, 264, 472, 82, [
        "存放于全局数据区，**空间大**（几十 MB 轻松开）",
        "程序启动自动**清零 `0`**，退出时才销毁",
    ], size=18, space_after=6, line_spacing=1.3)

    add_card(s, 656, 148, 560, 224, tone="white", radius=14, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 678, 168, 516, "L", "局部变量（写在函数或 `{}` 内）", tone="amber", r=17, num_size=16, title_size=21.5)
    add_rect(s, 678, 218, 516, 132, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.6, radius=12)
    add_text(s, 700, 228, 472, 32, "`int cnt;  // 危险：未初始化脏值！`", size=18.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_bullets(s, 700, 264, 472, 82, [
        "存放于栈区，**空间小**（默认常只有几 MB）",
        "进入函数创建，离开 `}` 立刻**销毁**，初值随机！",
    ], size=18, bullet_color=T.TONES["amber"]["strong"], space_after=6, line_spacing=1.3)

    add_table(
        s, 64, 396, 1152, 246,
        headers=["对比项目", "全局变量", "局部变量"],
        rows=[
            ["定义位置", "所有函数（含 `main`）外面", "某个函数、`for`、`if` 的 `{}` 内部"],
            ["可见范围（作用域）", "从定义处到文件末尾，任意函数可读写", "只在定义它的那一对 `{}` 里面有效"],
            ["默认初始值", "**自动清零 `0`**（安全）", "**随机脏值**（不赋值直接读 = UB / WA）"],
            ["适合存放什么", "大数组、`n`、`m`、全局计数器", "循环变量 `i, j`、临时值 `tmp`、函数结果 `ret`"],
        ],
        col_widths=[240, 456, 456],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    _ftr(s, 19)


def slide_20_shadowing(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 作用域与生命周期", "同名变量遮蔽：作用域嵌套框图")

    # 左侧：三层嵌套框（直观呈现 Shadowing！）
    # 外层：全局作用域
    add_rect(s, 64, 152, 700, 424, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=2.2, radius=16)
    add_text(s, 86, 166, 360, 32, "① 全局作用域   `int x = 10;`", size=19, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 578, 166, 164, 30, "这里看到 x = 10", tone="white", size=16)

    # 中层：main() 作用域
    add_rect(s, 108, 224, 612, 320, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=2.2, radius=14)
    add_text(s, 130, 238, 360, 32, "② main() 作用域   `int x = 20;`", size=19, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 534, 238, 164, 30, "遮蔽全局！x = 20", tone="white", size=16)

    # 内层：if 语句块作用域
    add_rect(s, 156, 298, 516, 146, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.2, radius=12)
    add_text(s, 178, 314, 340, 32, "③ if 代码块   `int x = 30;`", size=19, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 178, 360, 470, 62, "`cout << x;`  →  打印 **`30`**\n（最近的 `x` 盖住了外层两个 `x`！）", size=18.5, color=T.TONES["pink"]["text"], line_spacing=1.35)

    # 离开 if 块后回到 main
    add_text(s, 156, 474, 520, 48, "离开 `if` 的 `}` 后，内层 `x = 30` 被销毁：\n`cout << x;`  →  恢复看到 **`20`**（仍不是全局 `10`！）", size=18.5, color=T.TONES["amber"]["text"], bold=True, line_spacing=1.35)

    # 右侧：遮蔽规则解析卡 + 竞赛建议
    add_card(s, 792, 152, 424, 250, tone="white", radius=14, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 814, 174, 380, "!", "什么是“遮蔽”？", tone="pink", r=17, num_size=17, title_size=21)
    add_bullets(s, 814, 226, 380, 160, [
        "内存里其实同时存在 **3 个不同的 `x`**",
        "就近原则：永远读写**最内层**那个",
        "最坑的是：`int n;` 写进 `main()` 会遮蔽全局 `n`，导致辅助函数读到的 `n` 一直是 **`0`**！",
    ], size=18.0, bullet_color=T.TONES["pink"]["strong"], space_after=8, line_spacing=1.32)

    add_card(s, 792, 424, 424, 152, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 814, 444, 380, 30, "竞赛黄金防坑建议", size=20, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 814, 482, 380, 74, "同一份代码里**尽量不要重名**！\n读入全局 `n` 后，函数内就别再写 `int n;`。", size=18.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(s, 64, 594, 1152, 56, "口诀：全局和局部一旦撞名，**局部赢，全局变隐身**——最容易引发神秘 WA！", tone="pink", size=19)
    _ftr(s, 20)


def slide_21_scope_tips(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 作用域与生命周期", "大数组放哪儿？竞赛作用域三条好习惯")

    add_card(s, 64, 148, 560, 326, tone="white", radius=14, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 86, 168, 516, "×", "千万别把大数组塞进 main()！", tone="pink", r=17, num_size=17, title_size=21.5)
    add_code_box(s, 86, 216, 516, [
        "int main()",
        "{",
        "    int a[1000000]; // 4 MB 局部栈空间",
        "    // 极易直接爆栈 RE（段错误）！",
        "    return 0;",
        "}",
    ], title="bad_local_array.cpp", hl_lines=[3], size_px=17.5, line_h_px=24.5, head_h=34, pad_y=6, show_ln=False, title_size=15.5)
    add_text(s, 86, 426, 516, 30, "并且局部数组里装满垃圾值，不手动清零必 WA。", size=17.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 656, 148, 560, 326, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 168, 516, "√", "大数组统一声明在全局 + Maxn + 5", tone="mint", r=17, num_size=17, title_size=21.5)
    add_code_box(s, 678, 216, 516, [
        "#define Maxn 1000000",
        "int a[Maxn + 5]; // 全局区：自动清零！",
        "int main()",
        "{",
        "    // 安全、高速、不爆栈",
        "    return 0;",
        "}",
    ], title="good_global_array.cpp", hl_lines=[1, 2], size_px=17.5, line_h_px=22.0, head_h=32, pad_y=5, show_ln=False, title_size=15.5)
    add_text(s, 678, 426, 516, 30, "多留 `+ 5` 缓冲，避免下标从 1 开始时越界。", size=17.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 底部三条总结
    add_card(s, 64, 492, 1152, 160, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 508, 1100, 30, "写代码前 10 秒检查：三条作用域习惯", size=20.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    chips = [
        ("1. 大数组放全局", "防爆栈 + 自动清零", "sky"),
        ("2. 循环变量写局部", "`for (int i = 1; ...)`", "mint"),
        ("3. 局部不与全局重名", "杜绝隐身遮蔽 Bug", "violet"),
    ]
    for i, (t, s_txt, tone) in enumerate(chips):
        cx = 90 + i * 376
        tn = T.TONES[tone]
        add_rect(s, cx, 550, 352, 82, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=12)
        add_text(s, cx + 16, 560, 320, 30, t, size=18.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, cx + 16, 594, 320, 28, s_txt, size=17, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 21)


def slide_22_rec_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 递归初体验", "什么是递归：函数在内部调用自己")

    # 左侧：同心俄罗斯套娃原生矢量图
    add_card(s, 64, 150, 520, 418, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 86, 170, 476, 30, "直觉类比：一层层打开俄罗斯套娃", size=20, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 4 层同心圆角矩形模拟套娃
    layers = [
        (106, 224, 436, 286, "sky", "fact(4)  =  4 × fact(3)"),
        (146, 274, 356, 216, "violet", "fact(3)  =  3 × fact(2)"),
        (178, 324, 292, 146, "amber", "fact(2)  =  2 × fact(1)"),
        (244, 376, 160, 74, "mint", "fact(1) = 1"),
    ]
    for lx, ly, lw, lh, tone, lbl in layers:
        tn = T.TONES[tone]
        add_rect(s, lx, ly, lw, lh, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=18)
        if lw == 160:
            add_text(s, lx + 8, ly + 10, lw - 16, lh - 20, lbl, size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        else:
            add_text(s, lx + 12, ly + 10, lw - 24, 30, lbl, size=18, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_text(s, 86, 524, 476, 28, "拆到最小一只娃娃（`n = 1`），就不能再拆了！", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：数学递推式到代码
    add_card(s, 616, 150, 600, 418, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 642, 174, 548, 32, "从阶乘定义直接翻译成 C++ 函数", size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 642, 220, 548, 86, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 662, 228, 508, 70, "当 n ≤ 1：  fact(n) = 1\n当 n > 1：  fact(n) = n × fact(n - 1)", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.42)

    add_arrow(s, 916, 312, 916, 358, color=T.PRIMARY, width_px=2.6)
    add_chip(s, 938, 320, 156, 28, "几乎逐字翻译", tone="mint", size=16)

    add_code_box(s, 642, 366, 548, [
        "ll fact(int n)",
        "{",
        "    if (n <= 1) return 1;",
        "    return n * fact(n - 1);",
        "}",
    ], title="recursion_intro.cpp", hl_lines=[3, 4], size_px=18.0, line_h_px=26.5, head_h=34, pad_y=8, show_ln=True, title_size=15.5)

    add_callout(s, 64, 588, 1152, 58, "核心心态：写递归时**相信子函数已经能算对**！你只管算当前这一步怎么接上去。", tone="violet", size=19.5)
    _ftr(s, 22)


def slide_23_two_elements(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 递归初体验", "递归的两大要素：缺一不可")

    # 要素 1：最小出口
    add_card(s, 64, 156, 558, 312, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 184, 506, "1", "最小出口（Base Case）", tone="mint", r=20, num_size=18, title_size=24)
    add_rect(s, 90, 246, 506, 74, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 108, 246, 470, 74, "`if (n <= 1) return 1;`", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_bullets(s, 90, 340, 506, 112, [
        "回答问题：**最小到哪一步直接给答案，不再往下叫自己？**",
        "缺失后果：永远停不下来，瞬间爆栈 **RE**！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.38)

    # 中间加号徽标
    add_badge_num_local = add_rect(s, 628, 290, 24, 44, fill=None, border=None)
    add_text(s, 622, 290, 36, 44, "+", size=34, color=T.PRIMARY, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 要素 2：缩小规模
    add_card(s, 660, 156, 556, 312, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 686, 184, 504, "2", "缩小规模（向出口靠近）", tone="sky", r=20, num_size=18, title_size=24)
    add_rect(s, 686, 246, 504, 74, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 704, 246, 468, 74, "`return n * fact(n - 1);`", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_bullets(s, 686, 340, 504, 112, [
        "回答问题：**怎么把大问题变成严格更小的同类问题？**",
        "注意：`n` 必须越来越接近 `1`（别写 `fact(n)` 或 `fact(n + 1)`！）",
    ], size=19, space_after=10, line_spacing=1.38)

    # 底部检查流程条
    add_card(s, 64, 496, 1152, 154, tone="white", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 90, 514, 1100, 30, "写每个递归函数前的两秒自检：", size=20.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_flow_node(s, 90, 558, 300, 68, "① 最小情况是什么？", "先写 if 出口 return", tone="mint", title_size=18.5, sub_size=16)
    add_arrow(s, 400, 592, 466, 592, color=T.PRIMARY, width_px=2.4)
    add_flow_node(s, 474, 558, 300, 68, "② 参数有没有变小？", "n → n - 1 或 b → b / 2", tone="sky", title_size=18.5, sub_size=16)
    add_arrow(s, 784, 592, 850, 592, color=T.PRIMARY, width_px=2.4)
    add_flow_node(s, 858, 558, 326, 68, "③ 子答案怎么拼回？", "n × 子答案 / 先左再中再右", tone="violet", title_size=18.5, sub_size=16)
    _ftr(s, 23)


def slide_24_stack_push(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 递归初体验", "fact(4) 调用栈（1/2）：逐层压栈与触底")

    add_text(s, 64, 142, 1152, 34, "计算机用**调用栈（Call Stack）**管理函数：像叠盘子一样，**后进去的先出来（LIFO）**！", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 4 个时间快照：T1 -> T2 -> T3 -> T4（触底）
    cols = [
        ("时刻 1：调用 fact(4)", [("main()", "slate", "等待返回值"), ("fact(4)", "sky", "要算 4 × fact(3)")]),
        ("时刻 2：调用 fact(3)", [("main()", "slate", "等待"), ("fact(4)", "sky", "等 fact(3)"), ("fact(3)", "sky", "要算 3 × fact(2)")]),
        ("时刻 3：调用 fact(2)", [("main()", "slate", "等待"), ("fact(4)", "sky", "等 fact(3)"), ("fact(3)", "sky", "等 fact(2)"), ("fact(2)", "amber", "要算 2 × fact(1)")]),
        ("时刻 4：触底 fact(1)!", [("main()", "slate", "等待"), ("fact(4)", "sky", "等 fact(3)"), ("fact(3)", "sky", "等 fact(2)"), ("fact(2)", "amber", "等 fact(1)"), ("fact(1)", "mint", "出口! 返回 1")]),
    ]
    cw = 266
    gap = 29
    base_y = 552
    frame_h = 54
    frame_gap = 6
    for ci, (ctitle, frames) in enumerate(cols):
        cx = 64 + ci * (cw + gap)
        add_card(s, cx, 190, cw, 386, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"] if ci == 3 else T.PRIMARY)
        add_text(s, cx + 10, 204, cw - 20, 28, ctitle, size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        # 栈底横线
        add_rect(s, cx + 18, base_y + 4, cw - 36, 6, fill="#94A3B8", border=None, radius=3)
        for fi, (fn_name, tone, note) in enumerate(frames):
            fy = base_y - (fi + 1) * frame_h - fi * frame_gap
            tn = T.TONES[tone]
            add_rect(s, cx + 18, fy, cw - 36, frame_h, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=10)
            add_text(s, cx + 26, fy + 4, cw - 52, 24, fn_name, size=17.0, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            add_text(s, cx + 26, fy + 28, cw - 52, 22, note, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        if ci < 3:
            add_arrow(s, cx + cw + 4, 380, cx + cw + gap - 4, 380, color=T.PRIMARY, width_px=2.4)

    add_callout(s, 64, 594, 1152, 56, "关键观察：压栈阶段**还没有算出最终答案**，每一层都在耐心等待下一层把结果交回来！", tone="sky", size=19)
    _ftr(s, 24)


def slide_25_stack_pop(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 递归初体验", "fact(4) 调用栈（2/2）：逐层弹栈与返回")

    add_text(s, 64, 142, 1152, 34, "触底后开始**逐层弹栈**：每弹出一层，就把算好的返回值交给下面那一层！", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 左侧：精确弹栈返回值链（从顶到底）
    steps = [
        ("fact(1)", "触发出口", "返回 1", "mint"),
        ("fact(2)", "2 × 1", "返回 2", "sky"),
        ("fact(3)", "3 × 2", "返回 6", "violet"),
        ("fact(4)", "4 × 6", "返回 24", "amber"),
        ("main()", "接住 ans = 24", "输出 24", "slate"),
    ]
    sw = 200
    sg = 38
    for i, (fn_name, calc, ret, tone) in enumerate(steps):
        sx = 64 + i * (sw + sg)
        tn = T.TONES[tone]
        add_rect(s, sx, 214, sw, 148, fill=tn["fill"], border=tn["strong"], border_w=2.2, radius=16)
        add_rect(s, sx + 10, 224, sw - 20, 36, fill=tn["border"], border=None, radius=8)
        add_text(s, sx + 10, 224, sw - 20, 36, fn_name, size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, sx + 10, 272, sw - 20, 34, calc, size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_chip(s, sx + 22, 314, sw - 44, 34, ret, tone="white", size=17)
        if i < 4:
            add_arrow(s, sx + sw + 4, 288, sx + sw + sg - 4, 288, color=T.PRIMARY, width_px=2.6)

    # 下方：压栈方向 vs 弹栈方向双轨总结图
    add_card(s, 64, 396, 1152, 180, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 416, 1100, 30, "一张图看清完整往返轨迹（递去 → 触底 → 归来）", size=20.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    # 上轨：递去
    add_text(s, 90, 466, 130, 32, "递去（压栈）", size=17.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    go_labels = ["fact(4)", "fact(3)", "fact(2)", "fact(1)"]
    for i, gl in enumerate(go_labels):
        gx = 236 + i * 240
        add_chip(s, gx, 464, 150, 36, gl, tone="sky" if i < 3 else "mint", size=17)
        if i < 3:
            add_arrow(s, gx + 158, 482, gx + 232, 482, color=T.PRIMARY, width_px=2.2)

    # 下轨：归来
    add_text(s, 90, 520, 130, 32, "归来（弹栈）", size=17.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    bk_labels = ["24", "6", "2", "1"]
    for i, bl in enumerate(bk_labels):
        bx = 236 + i * 240
        add_chip(s, bx, 518, 150, 36, f"返回 {bl}", tone="amber" if i == 0 else "mint", size=17)
        if i < 3:
            add_arrow(s, bx + 232, 536, bx + 158, 536, color=T.TONES["mint"]["strong"], width_px=2.2)

    add_callout(s, 64, 594, 1152, 56, "核对数学结果：`1 → 2 → 6 → 24`，恰好等于 `4! = 4 × 3 × 2 × 1 = 24`！", tone="mint", size=19.5)
    _ftr(s, 25)


def slide_26_ex3_fact(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 递归初体验", "例题 3：递归求阶乘完整代码与边界")

    add_code_box(s, 64, 150, 692, EX3_FACT, title="factorial_rec.cpp", hl_lines=[6, 7, 8], size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, show_ln=True, title_size=15.5)

    # 右上：边界与数据类型
    add_card(s, 780, 148, 436, 284, tone="white", radius=14, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 802, 166, 392, "!", "为什么必须用 `long long`？", tone="amber", r=17, num_size=17, title_size=21)
    add_table(
        s, 796, 212, 404, 206,
        headers=["n", "n!", "能否存进 int"],
        rows=[
            ["0, 1", "1", "能（出口）"],
            ["12", "479001600", "能"],
            ["13", "6227020800", "溢出! 用 ll"],
            ["20", "2432902008176640000", "ll 刚好装下"],
        ],
        col_widths=[68, 210, 126],
        header_size=16, cell_size=16,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["white", "white", "pink", "mint"],
        col_code=[True, True, False],
    )

    # 右下：复杂度分析
    add_card(s, 780, 450, 436, 194, tone="white", radius=14, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 802, 468, 392, "i", "时间与栈空间复杂度", tone="violet", r=17, num_size=16, title_size=21)
    add_bullets(s, 802, 516, 392, 114, [
        "**时间复杂度**：`O(n)`（一共调用 `n` 层）",
        "**额外栈空间**：`O(n)`（同时最多压 `n` 帧）",
        "`n = 0` 时返回 `1`，与数学 `0! = 1` 一致！",
    ], size=17.5, bullet_color=T.TONES["violet"]["strong"], space_after=6, line_spacing=1.28)
    _ftr(s, 26)


def slide_27_stack_overflow(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 递归初体验", "缺少出口的灾难：无限递归与爆栈 RE")

    # 左侧：爆栈示意图
    add_card(s, 64, 150, 470, 430, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 86, 170, 426, 30, "没有出口时：调用栈冲破内存顶盖！", size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 红色栈顶警戒线
    add_line(s, 96, 232, 502, 232, color=T.TONES["pink"]["strong"], width_px=2.8, dash=True)
    add_chip(s, 214, 216, 190, 30, "栈空间上限（~MB）", tone="pink", size=16)

    # 无限向上堆积的栈帧
    frames = [
        ("bad(0) → 调用 bad(-1)", 486, "slate"),
        ("bad(-1) → 调用 bad(-2)", 424, "amber"),
        ("bad(-2) → 调用 bad(-3)", 362, "pink"),
        ("bad(-99999) → 爆栈!", 298, "pink"),
    ]
    for lbl, fy, tone in frames:
        tn = T.TONES[tone]
        add_rect(s, 128, fy, 342, 48, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=10)
        add_text(s, 138, fy, 322, 48, lbl, size=17, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_arrow(s, 299, 292, 299, 248, color=T.TONES["pink"]["strong"], width_px=3.0)
    add_text(s, 128, 540, 342, 28, "评测机报错：**RE (Stack Overflow)**", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：3 种常见死递归写法 + 错误代码
    add_card(s, 560, 150, 656, 430, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 586, 174, 604, 30, "三种最常见的“停不下来”写法", size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    bad_cases = [
        ("1. 忘写 if 出口", "void boom(int n) { boom(n - 1); }", "永远往下减，冲进负数深渊"),
        ("2. 出口条件太窄", "if (n == 0) return; // 但传入 n = -1", "改写为 if (n <= 0) return; 更稳"),
        ("3. 规模没有变小", "return fact(n); // 漏写 - 1", "原地踏步，自己叫自己无限次"),
    ]
    for i, (t, code, fix) in enumerate(bad_cases):
        by = 224 + i * 112
        add_rect(s, 586, by, 604, 96, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=12)
        add_text(s, 606, by + 10, 564, 26, t, size=18.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, 606, by + 40, 564, 24, code, size=16.5, color=T.CODE_TEXT, latin_family=T.F_CODE, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, 606, by + 66, 564, 24, f"修复：{fix}", size=16.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 598, 1152, 52, "即使出口正确，递归深度超过约 10^{5} 层也可能爆栈！此时优先改写为循环递推。", tone="amber", size=18.5)
    _ftr(s, 27)


def slide_28_hanoi_rule(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 4：汉诺塔", "游戏规则与三柱 A / B / C 递归拆解图")

    # 规则条
    add_card(s, 64, 146, 1152, 72, tone="sky", radius=12, accent_left=T.PRIMARY)
    add_text(s, 88, 156, 1104, 52, "**规则**：有 `A / B / C` 三根柱子，`A` 上有 `n` 个从下到上越来越小的盘子。目标全部搬到 `C`；\n每次只能搬最顶上 **1** 个盘，且**大盘绝不能压在小盘上面**！", size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 核心三步拆解图示
    add_card(s, 64, 238, 1152, 326, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 90, 256, 1100, 30, "把「搬 `n` 个盘：A → C（借 B）」拆成 3 个超级清晰的步骤", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    _draw_hanoi_mini(s, 94, 302, 316, 236, [[3, 2, 1], [], []], "① 上 n-1 盘：A → B", step_tag="第 1 步", highlight_peg=1)
    add_arrow(s, 418, 420, 474, 420, color=T.PRIMARY, width_px=2.8)
    _draw_hanoi_mini(s, 482, 302, 316, 236, [[3], [2, 1], []], "② 最大盘 n：A → C", step_tag="第 2 步", highlight_peg=2)
    add_arrow(s, 806, 420, 862, 420, color=T.TONES["mint"]["strong"], width_px=2.8)
    _draw_hanoi_mini(s, 870, 302, 316, 236, [[], [2, 1], [3]], "③ 上 n-1 盘：B → C", step_tag="第 3 步", highlight_peg=2)

    # 底部递归公式
    add_callout(s, 64, 584, 1152, 64, "终点完成：`A=[] , B=[] , C=[3,2,1]`！总最少步数递推：**`f(n) = 2 × f(n - 1) + 1 = 2^{n} - 1`**", tone="mint", size=19.5)
    _ftr(s, 28)


def slide_29_hanoi_steps1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 4：汉诺塔", "n = 3 完整 7 步轨迹（1/2）：前 4 步")

    add_text(s, 64, 140, 1152, 32, "从初态 `A=[3,2,1]` 出发，逐手核验每一步起终柱——绝不出现大盘压小盘！", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 上排：初态 + 第 1 步 + 第 2 步（3 张宽敞三柱图）
    _draw_hanoi_mini(s, 64, 184, 356, 224, [[3, 2, 1], [], []], "初始状态", step_tag="初态")
    add_arrow(s, 426, 296, 456, 296, color=T.PRIMARY, width_px=2.6)
    _draw_hanoi_mini(s, 462, 184, 356, 224, [[3, 2], [], [1]], "1: A → C", step_tag="第 1 步", highlight_peg=2)
    add_arrow(s, 824, 296, 854, 296, color=T.PRIMARY, width_px=2.6)
    _draw_hanoi_mini(s, 860, 184, 356, 224, [[3], [2], [1]], "2: A → B", step_tag="第 2 步", highlight_peg=1)

    # 下排：第 3 步 + 第 4 步 + 阶段里程碑说明卡
    _draw_hanoi_mini(s, 64, 430, 356, 224, [[3], [2, 1], []], "3: C → B", step_tag="第 3 步", highlight_peg=1)
    add_arrow(s, 426, 542, 456, 542, color=T.TONES["mint"]["strong"], width_px=2.6)
    _draw_hanoi_mini(s, 462, 430, 356, 224, [[], [2, 1], [3]], "4: A → C", step_tag="第 4 步", highlight_peg=2)

    add_card(s, 860, 430, 356, 224, tone="amber", radius=14, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 884, 448, 308, 30, "中场里程碑（步 4 完成）", size=20, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 884, 488, 308, 152, [
        "前 3 步 = `hanoi(2, A, C, B)`",
        "第 4 步把**最大盘 3** 放上 `C` 柱底",
        "接下来只需把 `B` 上两盘搬回 `C`",
    ], size=17.0, bullet_color=T.TONES["amber"]["strong"], space_after=6, line_spacing=1.28)
    _ftr(s, 29)


def slide_30_hanoi_steps2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 4：汉诺塔", "n = 3 完整 7 步轨迹（2/2）：后 3 步与规律")

    add_text(s, 64, 140, 1152, 32, "后 3 步本质是 `hanoi(2, B, A, C)`：借空柱 `A` 把 `[2, 1]` 从 `B` 移到 `C`。", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 3 张三柱小图
    _draw_hanoi_mini(s, 64, 188, 356, 240, [[1], [2], [3]], "5: B → A", step_tag="第 5 步", highlight_peg=0)
    add_arrow(s, 426, 308, 456, 308, color=T.PRIMARY, width_px=2.6)
    _draw_hanoi_mini(s, 462, 188, 356, 240, [[1], [], [3, 2]], "6: B → C", step_tag="第 6 步", highlight_peg=2)
    add_arrow(s, 824, 308, 854, 308, color=T.TONES["mint"]["strong"], width_px=2.6)
    _draw_hanoi_mini(s, 860, 188, 356, 240, [[], [], [3, 2, 1]], "7: A → C 完成!", step_tag="第 7 步", highlight_peg=2)

    # 步数增长表
    add_card(s, 64, 452, 1152, 198, tone="white", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 90, 470, 1100, 30, "总步数指数爆炸：`f(n) = 2 × f(n - 1) + 1 = 2^{n} - 1`", size=20.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 90, 510, 1100, 120,
        headers=["盘子数 n", "1", "2", "3", "4", "10", "20", "64（传说）"],
        rows=[
            ["最少步数", "1", "3", "7", "15", "1023", "1048575", "约 1.84 × 10^{19}"],
        ],
        col_widths=[160, 96, 96, 96, 96, 120, 146, 290],
        header_size=17.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER] * 8,
        col_code=[False, True, True, True, True, True, True, True],
    )
    _ftr(s, 30)


def slide_31_ex4_hanoi_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 4：汉诺塔", "代码实现：短短 8 行解决千古谜题")

    add_code_box(s, 64, 148, 692, EX4_HANOI_FN, title="hanoi.cpp (1/2)", hl_lines=[5, 6, 7, 8, 9], size_px=17.5, line_h_px=25.5, head_h=34, pad_y=8, show_ln=True, start_ln=1, title_size=15.5)
    add_code_box(s, 64, 466, 692, EX4_HANOI_MAIN, title="hanoi.cpp (2/2)", hl_lines=[5], size_px=17.5, line_h_px=22.0, head_h=32, pad_y=6, show_ln=True, start_ln=11, title_size=15.5)

    # 右上：n = 3 精确输出列表
    add_card(s, 780, 148, 436, 272, tone="white", radius=14, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 802, 168, 392, 30, "输入 `3` 实测完整输出（共 7 行）", size=19.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 802, 208, 392, 194, fill=T.CODE_BG, border=T.CODE_BORDER, radius=10)
    add_text(s, 834, 218, 328, 174, "1: A -> C\n2: A -> B\n1: C -> B\n3: A -> C\n1: B -> A\n2: B -> C\n1: A -> C", size=17.5, color=T.CODE_TEXT, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.22)

    # 右下：形参角色互换提示
    add_card(s, 780, 440, 436, 212, tone="white", radius=14, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 802, 462, 392, "!", "看懂参数位置互换", tone="amber", r=17, num_size=17, title_size=21)
    add_bullets(s, 802, 514, 392, 120, [
        "第 1 次：`hanoi(n-1, src, dst, aux)` —— 起点 `src`，借 `dst`，去 `aux`",
        "第 2 次：`hanoi(n-1, aux, src, dst)` —— 起点 `aux`，借 `src`，去 `dst`",
    ], size=17.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.32)
    _ftr(s, 31)


def slide_32_gcd_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 例题 5：欧几里得 gcd", "几何直觉：用最大正方形铺满 48 × 18 矩形")

    # 左侧：48 x 18 精确比例几何切割图（scale: 1 unit = 12 px -> 576 x 216 px）
    add_card(s, 64, 150, 1152, 316, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 168, 1100, 30, "求 `gcd(48, 18)` = 找到能**严丝合缝铺满** 48 × 18 长方形的最大正方形边长", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    rx, ry = 180, 214
    unit = 16.0  # 48*16=768, 18*16=288? Too tall! Use 12 px -> 48*12=576, 18*12=216! Center in 1152: x = 64 + (1152-576)/2 = 352!
    # Wait: let's make it larger & clearer! unit = 13.5 -> w=648, h=243. Wait card bottom is 466, top of rect y=206 -> 206+243=449!
    unit = 12.5  # 48*12.5=600, 18*12.5=225 -> y=210..435! Put legend on the right!
    rx, ry = 112, 214
    # 2 个 18×18
    for i in range(2):
        add_rect(s, rx + i * 18 * unit, ry, 18 * unit, 18 * unit, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=2.0, radius=6)
        add_text(s, rx + i * 18 * unit, ry, 18 * unit, 18 * unit, "18 × 18", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    # 剩余 12×18 -> 上面切 1 个 12×12
    x2 = rx + 36 * unit
    add_rect(s, x2, ry, 12 * unit, 12 * unit, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=6)
    add_text(s, x2, ry, 12 * unit, 12 * unit, "12 × 12", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    # 剩余 12×6 -> 左右切 2 个 6×6
    y3 = ry + 12 * unit
    for i in range(2):
        add_rect(s, x2 + i * 6 * unit, y3, 6 * unit, 6 * unit, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=5)
        add_text(s, x2 + i * 6 * unit, y3, 6 * unit, 6 * unit, "6×6", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 右侧步骤说明（面积精确核对：2×324 + 144 + 2×36 = 864 = 48×18）
    add_bullets(s, 756, 224, 434, 210, [
        "先切 2 个 **18 × 18**，剩 12 × 18\n（因为 `48 % 18 = 12`）",
        "再切 1 个 **12 × 12**，剩 12 × 6\n（因为 `18 % 12 = 6`）",
        "最后切 2 个 **6 × 6**，**正好铺满**！\n（因为 `12 % 6 = 0`）",
    ], size=18.5, space_after=12, line_spacing=1.35)

    # 下方数学核心定理
    add_card(s, 64, 490, 1152, 160, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 90, 508, 1100, 34, "欧几里得算法（辗转相除法）核心公式：", size=20.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 90, 550, 540, 74, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 108, 550, 504, 74, "gcd(a, b) = gcd(b, a % b)", size=24, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 654, 550, 536, 74, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 672, 550, 500, 74, "出口：当 b == 0 时，答案就是 a", size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 32)


def slide_33_gcd_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 例题 5：欧几里得 gcd", "gcd(48, 18) 辗转相除完整轨迹图")

    add_card(s, 64, 152, 1152, 260, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 174, 1100, 30, "每一次递归，右边那个数自动换到左边，余数 `a % b` 站到右边：", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    nodes = [
        ("gcd(48, 18)", "a=48, b=18", "sky"),
        ("gcd(18, 12)", "a=18, b=12", "sky"),
        ("gcd(12, 6)", "a=12, b=6", "violet"),
        ("gcd(6, 0)", "b == 0 触底!", "mint"),
        ("6", "最终答案", "amber"),
    ]
    edge_labels = ["48 % 18 = 12", "18 % 12 = 6", "12 % 6 = 0", "返回 a"]
    nw = 166
    ng = 68
    for i, (t, sub, tone) in enumerate(nodes):
        nx = 90 + i * (nw + ng)
        add_flow_node(s, nx, 254, nw, 100, t, sub, tone=tone, title_size=20 if i < 4 else 30, sub_size=16)
        if i < 4:
            add_arrow(s, nx + nw + 4, 304, nx + nw + ng - 4, 304, color=T.PRIMARY if i < 3 else T.TONES["mint"]["strong"], width_px=2.6)
            add_chip(s, nx + nw + ng / 2 - 70, 212, 140, 32, edge_labels[i], tone="white" if i < 3 else "mint", size=16)

    # 下方：回传双轨说明 + 速度优势
    add_card(s, 64, 438, 1152, 212, tone="white", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 90, 458, 1100, 30, "为什么每一步都极其快？", size=20.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 90, 502, 660, 124, [
        "余数 `a % b` 至少会缩小一半（每 2 步缩小 `>= 2` 倍）",
        "即使 `a, b` 大到 **10^{18}**，最多只需约 **90 次**递归就能出答案！",
        "时间复杂度：**`O(log_{2}(min(a, b)))`**，在竞赛里几乎视为常数时间。",
    ], size=18.5, bullet_color=T.TONES["violet"]["strong"], space_after=8, line_spacing=1.35)

    add_rect(s, 780, 496, 408, 126, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 800, 510, 368, 30, "自动处理 `a < b` 的情况！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 800, 548, 368, 60, "例如 `gcd(18, 48)`：\n`18 % 48 = 18` → 下一步变 `gcd(48, 18)`\n无需手写 `if (a < b) swap(a, b)`！", size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)
    _ftr(s, 33)


def slide_34_ex5_gcd_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 例题 5：欧几里得 gcd", "代码实现：gcd 与防溢出 lcm 完整模板")

    # 上左：gcd + lcm（13 行），上右：main（6 行）+ 防溢出对比卡
    add_code_box(s, 64, 148, 524, EX5_GCD, title="gcd_lcm.cpp (1/2)", hl_lines=[6, 7, 8, 12], size_px=17.5, line_h_px=24.6, head_h=32, pad_y=6, show_ln=True, start_ln=1, title_size=15.5)
    add_code_box(s, 608, 148, 608, EX5_MAIN, title="gcd_lcm.cpp (2/2)", hl_lines=[5], size_px=17.5, line_h_px=22.5, head_h=30, pad_y=6, show_ln=True, start_ln=14, title_size=15.5)

    # 中右：防溢出警告
    add_card(s, 608, 344, 608, 168, tone="white", radius=14, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 630, 362, 564, "!", "lcm 务必先除后乘防溢出", tone="pink", r=16, num_size=16, title_size=20)
    add_rect(s, 630, 412, 272, 74, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=10)
    add_text(s, 638, 412, 256, 74, "易爆\na * b / gcd(a, b)", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.22)
    add_rect(s, 922, 412, 272, 74, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 930, 412, 256, 74, "安全\na / gcd(a, b) * b", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.22)

    # 下方全宽：4 组实测样例横条
    add_card(s, 64, 534, 1152, 118, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 546, 1100, 26, "样例与边界实测核验（全部通过 `g++-15` 编译测试）", size=17.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    cases = [
        ("48, 18", "gcd=6  lcm=144", "sky"),
        ("18, 48", "gcd=6  lcm=144", "mint"),
        ("7, 13", "gcd=1  lcm=91", "violet"),
        ("0, 5", "gcd=5  lcm=0", "amber"),
    ]
    for i, (inp, out, tone) in enumerate(cases):
        cx = 90 + i * 282
        tn = T.TONES[tone]
        add_rect(s, cx, 580, 260, 58, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=10)
        add_text(s, cx + 8, 584, 244, 24, f"输入 ({inp})", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx + 8, 610, 244, 24, out, size=16, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    _ftr(s, 34)


def slide_35_iter_vs_rec(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 进阶对比", "递推（循环）vs 递归：写题时怎么选？")

    add_table(
        s, 64, 158, 1152, 316,
        headers=["对比维度", "循环 / 递推写法", "递归写法"],
        rows=[
            ["思考方向", "从小到大推：1 → 2 → 3 → n", "从大到小拆：n → n-1 → ... → 1"],
            ["额外内存", "通常 **`O(1)`**（不占用调用栈）", "每层压一帧，至少 **`O(深度)`**"],
            ["运行速度", "快（无函数调用压栈/弹栈开销）", "略慢，深度超 10^{5} 有爆栈 RE 风险"],
            ["最擅长场景", "阶乘、前缀和、线性 DP、常规计数", "汉诺塔、树/图 DFS、分治、回溯搜索"],
        ],
        col_widths=[220, 466, 466],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["white", "sky", "white", "mint"],
    )

    add_card(s, 64, 500, 1152, 150, tone="white", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 90, 520, 1100, 32, "选型黄金法则 + 后续课程预告", size=21, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 90, 560, 1100, 78, [
        "能一眼写出简单 `for` 循环的（如阶乘、`fib`），竞赛中优先写**循环**更稳更快！",
        "遇上天然**树形分叉**（如汉诺塔、迷宫、二叉树），递归几行代码比循环清爽十倍（正课 **第 06 讲** 再学记忆化与快速幂）。",
    ], size=18.5, bullet_color=T.TONES["violet"]["strong"], space_after=6, line_spacing=1.34)
    _ftr(s, 35)


def slide_36_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 常见避坑", "四栏避坑卡（1/2）：参数传递与变量遮蔽")

    _draw_pitfall_four_col(
        s, 156, 232, "1", "值传递改不了外部变量（忘了加 &）",
        trigger="希望函数修改实参值\n或交换两个数，\n但形参没加引用 `&`。",
        bad="void addOne(int x)\n{\n    x++;\n}",
        good="void addOne(int &x)\n{\n    x++;\n}",
        motto="要改原变量，\n形参必加 `&`！\n不加只改复印件。",
        tone="pink",
    )

    _draw_pitfall_four_col(
        s, 412, 232, "2", "局部变量遮蔽全局变量（隐身 Bug）",
        trigger="函数或 `main` 内\n写了与全局变量\n同名的 `int n;`。",
        bad="int n;\nint main()\n{\n    int n; cin >> n;\n}",
        good="int n;\nint main()\n{\n    cin >> n;\n}",
        motto="全局读入变量\n绝不再加类型前缀，\n防止全局变隐身 0。",
        tone="amber",
    )
    _ftr(s, 36)


def slide_37_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 常见避坑", "四栏避坑卡（2/2）：漏写 return 与爆栈 RE")

    _draw_pitfall_four_col(
        s, 152, 240, "3", "非 void 函数漏写 return（未定义行为）",
        trigger="函数声明为 `int` 或\n`bool`，但某条分支\n走到 `}` 没返回值。",
        bad="int f(int x)\n{\n    if (x > 0) return x;\n    // 漏了 else!\n}",
        good="int f(int x)\n{\n    if (x > 0) return x;\n    return 0;\n}",
        motto="开 `-Wall` 编译，\n见 `non-void` 警告\n立刻补齐默认返回。",
        tone="pink",
    )

    _draw_pitfall_four_col(
        s, 410, 240, "4", "递归缺少出口或未缩小规模（爆栈 RE）",
        trigger="忘写 `if` 退出条件、\n边界只判 `==` 或\n参数没有严格变小。",
        bad="ll f(int n)\n{\n    return n * f(n);\n}",
        good="ll f(int n)\n{\n    if (n <= 1) return 1;\n    return n * f(n - 1);\n}",
        motto="递归先写出口，\n条件用 `<=` 更稳，\n保证一步步逼近出口。",
        tone="violet",
    )
    _ftr(s, 37)


def slide_38_quiz(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 巩固与自测", "动手自测：不运行程序，你能预测输出吗？")

    quizzes = [
        ("1", "值传递 vs 引用混用", "sky", [
            "void f(int x, int &y)",
            "{",
            "    x += 5; y += 5;",
            "}",
            "int a = 1, b = 1;",
            "f(a, b);",
            "cout << a << ' ' << b;",
        ]),
        ("2", "三层作用域遮蔽", "amber", [
            "int x = 10;",
            "int main() {",
            "    int x = 20;",
            "    if (true) {",
            "        int x = 30;",
            "        cout << x << ' ';",
            "    } cout << x;",
        ]),
        ("3", "递归打印顺序", "violet", [
            "void pr(int n)",
            "{",
            "    if (n == 0) return;",
            "    pr(n - 1);",
            "    cout << n << ' ';",
            "}",
            "pr(3);",
        ]),
    ]
    cw = 368
    for i, (num, title, tone, lines) in enumerate(quizzes):
        cx = 64 + i * (cw + 24)
        add_card(s, cx, 152, cw, 354, tone="white", radius=14, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 18, 174, cw - 36, num, title, tone=tone, r=17, num_size=16, title_size=20.5)
        add_code_box(s, cx + 18, 228, cw - 36, lines, title=f"quiz_{i + 1}.cpp", size_px=16.5, line_h_px=25.5, head_h=32, pad_y=8, show_ln=False, title_size=15.0)
        add_text(s, cx + 18, 466, cw - 36, 26, "思考 10 秒再看下方答案 →", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 底部答案核对条
    add_card(s, 64, 528, 1152, 122, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 90, 542, 1100, 28, "答案揭晓（先独立手推再核对！）：", size=19, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    ans_items = [
        ("题 1：`1 6`", "x 是副本，y 是 b 的别名"),
        ("题 2：`30 20`", "离开 if 后恢复看到 20"),
        ("题 3：`1 2 3`", "先递归到底，弹栈时打印"),
    ]
    for i, (a_t, a_n) in enumerate(ans_items):
        ax = 90 + i * 374
        add_text(s, ax, 578, 350, 28, a_t, size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, ax, 610, 350, 26, a_n, size=16.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 38)


def slide_39_practice(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 巩固与自测", "推荐练习路线：从封装练习到递归入门")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["训练阶梯", "推荐题目 / 练习主题", "核心考察点", "建议难度"],
        rows=[
            ["阶梯 1 · 封装", "封装 `isPrime` / `isLeapYear` / 质数筛", "函数定义、返回值与 `main()` 分工", "入门"],
            ["阶梯 2 · 引用", "手动实现 `mySwap` 与多值统计函数", "引用 `&` 与 `const vector<int> &v`", "入门"],
            ["阶梯 3 · 递归", "递归阶乘、求和、逆序输出、汉诺塔", "两要素（出口 + 缩小规模）与调用栈", "普及-"],
            ["阶梯 4 · 数论", "欧几里得 `gcd`、最小公倍数 `lcm`", "辗转相除轨迹与先除后乘防溢出", "普及-"],
        ],
        col_widths=[204, 424, 384, 140],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["white", "sky", "mint", "violet"],
    )

    add_card(s, 64, 518, 1152, 134, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 534, 1100, 30, "零基础练习小技巧：", size=20, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 90, 572, 1100, 64, "拿到任何新题目，先问自己一句：**「哪一步可以抽成一个 10 行以内的小函数？」**\n坚持两周，你的代码会比同龄初学者整洁一个档次。", size=18.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.40)
    _ftr(s, 39)


def slide_40_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "13 · 总结与衔接", "本讲核心知识点核对清单")

    quads = [
        ("01", "函数封装", "sky", [
            "一个函数只做一件明确的小事",
            "无返回值写 `void`，有返回值全分支必 `return`",
            "竞赛习惯：**先写辅助函数，最后写 `main()`**",
        ]),
        ("02", "参数传递", "mint", [
            "值传递复制副本，**引用 `&`** 直改原变量",
            "大容器只读传 **`const vector<int> &v`** 防 TLE",
            "C 数组传参只传首地址，必须额外传长度 `n`",
        ]),
        ("03", "作用域与寿命", "amber", [
            "大数组放全局（防爆栈 + 自动清零 `0`）",
            "局部变量离开 `{}` 销毁，未初始化是脏值",
            "绝不让局部与全局重名，杜绝遮蔽 Bug",
        ]),
        ("04", "递归初体验", "violet", [
            "两要素：**最小出口（Base Case）+ 缩小规模**",
            "理解压栈等待、触底返回、逐层弹栈",
            "会手推 `fact(4)`、汉诺塔 `n=3` 与 `gcd(48, 18)`",
        ]),
    ]
    qw = 562
    qh = 232
    for idx, (num, title, tone, items) in enumerate(quads):
        col = idx % 2
        row = idx // 2
        qx = 64 + col * (qw + 28)
        qy = 152 + row * (qh + 24)
        add_card(s, qx, qy, qw, qh, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, qx + 24, qy + 20, qw - 48, num, title, tone=tone, r=18, num_size=16.5, title_size=22)
        add_bullets(s, qx + 24, qy + 72, qw - 44, 144, items, size=18.5, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.34)
    _ftr(s, 40)


def slide_41_next(prs):
    s = add_blank_slide(prs)
    _hdr(s, "13 · 总结与衔接", "衔接 Pre-05：结构体、二维数组与调试心法")

    # 左侧：Stage 0 路线节点图
    add_card(s, 64, 154, 520, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 178, 472, 32, "Stage 0 零基础先导路线图", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    route = [
        ("Pre-01 至 Pre-03", "语法、循环与一维数组（已完成）", "slate"),
        ("Pre-04（本讲 √）", "函数封装、作用域与递归初体验", "mint"),
        ("Pre-05（下一讲）", "结构体、二维数组与零基础调试心法", "sky"),
        ("正课第 01 讲", "正式起航：复杂度与基础模拟", "violet"),
    ]
    for i, (t, sub, tone) in enumerate(route):
        ry = 232 + i * 82
        add_flow_node(s, 114, ry, 420, 62, t, sub, tone=tone, title_size=18.5, sub_size=16)
        if i < 3:
            add_arrow(s, 324, ry + 64, 324, ry + 80, color=T.PRIMARY, width_px=2.2)

    # 右侧：Pre-05 三大预告卡片
    add_card(s, 614, 154, 602, 412, tone="white", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 640, 178, 550, 32, "下一讲 `Pre-05` 精彩预告（先导收官）", size=21.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)

    previews = [
        ("1", "结构体 `struct`", "把姓名、语文、数学、总分打包成一份学生档案！", "sky"),
        ("2", "二维数组与矩阵", "棋盘、迷宫、表格的行列遍历与方向数组模板。", "mint"),
        ("3", "零基础调试心法", "读懂 CE/WA/TLE/RE，1 分钟定位并修复 Bug。", "amber"),
    ]
    for i, (num, title, desc, tone) in enumerate(previews):
        py = 234 + i * 106
        tn = T.TONES[tone]
        add_rect(s, 640, py, 550, 88, fill=tn["fill"], border=tn["border"], border_w=1.4, radius=12)
        add_badge_title_row(s, 660, py + 12, 510, num, title, tone=tone, r=16, num_size=16, title_size=20)
        add_text(s, 706, py + 48, 464, 30, desc, size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 588, 1152, 60, "CinnamoFan · Pre-04 讲完结！动手敲一遍 5 个例题，我们 **Pre-05** 见！", tone="sky", size=20.5)
    _ftr(s, 41)


# =====================================================================
# 入口：构建全讲 41 页并导出
# =====================================================================

def build():
    prs = new_deck()
    builders = [
        slide_01_cover,
        slide_02_map,
        slide_03_why_func,
        slide_04_blackbox,
        slide_05_syntax,
        slide_06_void_vs_ret,
        slide_07_param_arg,
        slide_08_forward_decl,
        slide_09_debug_benefit,
        slide_10_ex1_idea,
        slide_11_ex1_code1,
        slide_12_ex1_code2,
        slide_13_val_vs_ref,
        slide_14_pass_guide,
        slide_15_array_vector_tle,
        slide_16_ex2_idea,
        slide_17_ex2_code1,
        slide_18_ex2_code2,
        slide_19_scope_life,
        slide_20_shadowing,
        slide_21_scope_tips,
        slide_22_rec_intro,
        slide_23_two_elements,
        slide_24_stack_push,
        slide_25_stack_pop,
        slide_26_ex3_fact,
        slide_27_stack_overflow,
        slide_28_hanoi_rule,
        slide_29_hanoi_steps1,
        slide_30_hanoi_steps2,
        slide_31_ex4_hanoi_code,
        slide_32_gcd_intuition,
        slide_33_gcd_trace,
        slide_34_ex5_gcd_code,
        slide_35_iter_vs_rec,
        slide_36_pitfalls_1,
        slide_37_pitfalls_2,
        slide_38_quiz,
        slide_39_practice,
        slide_40_summary,
        slide_41_next,
    ]
    assert len(builders) == TOTAL, f"Expected {TOTAL} slides, got {len(builders)}"
    for fn in builders:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved {len(prs.slides)} slides -> {OUT_PATH}")


if __name__ == "__main__":
    build()
