"""生成 Stage 0 先导第 3 讲 PPTX：循环结构、嵌套枚举与一维数组（CinnamoFan 天空浅蓝白，42 页大字投影版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_array_strip,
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
    add_grid,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 42
LABEL = "CinnamoFan · C++ 算法竞赛课程 · Pre-03 讲"
OUT_PATH = os.path.join(
    ROOT, "docs", "teaching", "courseware", "Pre-03-循环结构、嵌套枚举与一维数组.pptx"
)
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

HDR_KICK = 18
HDR_TIT = 38
FTR_SZ = 15
CB_HEAD = 36
CB_PAD = 12
CB_TIT = 15.5

# =====================================================================
# 完整独立 C++17 例题代码（严格遵循 CPP_STYLE_SPEC.md）
# 全部将在 scratch 目录用 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 自测
# =====================================================================
STATS_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    ll sum = a[1], mx = a[1], mn = a[1];",
    "    int cnt = (a[1] >= 0 ? 1 : 0);",
]
STATS_P2 = [
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        sum += a[i];",
    "        if (a[i] >= 0)",
    "            cnt++;",
    "        if (a[i] > mx)",
    "            mx = a[i];",
    "        if (a[i] < mn)",
    "            mn = a[i];",
    "    }",
    "    cout << sum << ' ' << cnt << '\\n';",
    "    cout << mx << ' ' << mn << '\\n';",
    "    return 0;",
    "}",
]

DIAMOND_P1 = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n; // n 为正奇数",
    "    int mid = (n + 1) / 2;",
    "    for (int i = 1; i <= mid; i++)",
    "    {",
    "        for (int j = 1; j <= mid - i; j++)",
    "            cout << ' ';",
    "        for (int j = 1; j <= 2 * i - 1; j++)",
    "            cout << '*';",
    "        cout << '\\n';",
    "    }",
]
DIAMOND_P2 = [
    "    for (int i = mid - 1; i >= 1; i--)",
    "    {",
    "        for (int j = 1; j <= mid - i; j++)",
    "            cout << ' ';",
    "        for (int j = 1; j <= 2 * i - 1; j++)",
    "            cout << '*';",
    "        cout << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

MUL99_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    for (int i = 1; i <= 9; i++)",
    "    {",
    "        for (int j = 1; j <= i; j++)",
    "        {",
    "            if (j > 1)",
    "                cout << ' ';",
    "            cout << j << '*' << i << '=' << j * i;",
    "        }",
    "        cout << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

BUCKET_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "int cnt[Maxn + 5]; // 全局自动清零",
    "int main()",
    "{",
    "    int n, x;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> x;",
    "        cnt[x]++;",
    "    }",
]
BUCKET_P2 = [
    "    int bestVal = 1, bestCnt = cnt[1];",
    "    for (int v = 2; v <= Maxn; v++)",
    "    {",
    "        if (cnt[v] > bestCnt)",
    "        {",
    "            bestCnt = cnt[v];",
    "            bestVal = v;",
    "        }",
    "    }",
    "    cout << bestVal << ' ' << bestCnt << '\\n';",
    "    return 0;",
    "}",
]

REVERSE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    for (int l = 1, r = n; l < r; l++, r--)",
    "        swap(a[l], a[r]);",
    "    for (int i = 1; i <= n; i++)",
    "        cout << a[i] << (i == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

DEDUP_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    if (n == 0)",
    "        return 0;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
]
DEDUP_P2 = [
    "    int k = 1;",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        if (a[i] != a[k])",
    "        {",
    "            k++;",
    "            a[k] = a[i];",
    "        }",
    "    }",
    "    for (int i = 1; i <= k; i++)",
    "        cout << a[i] << (i == k ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

# 多测清零演示代码（完整可编译）
MULTITEST_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5], cnt[Maxn + 5];",
    "int main()",
    "{",
    "    int T, n;",
    "    cin >> T;",
    "    while (T--)",
    "    {",
    "        cin >> n;",
    "        for (int i = 1; i <= n; i++)",
    "            cin >> a[i], cnt[a[i]]++;",
    "        cout << cnt[1] << '\\n';",
    "        for (int i = 1; i <= n; i++)",
    "            cnt[a[i]] = 0; // 用完即清",
    "    }",
    "    return 0;",
    "}",
]


def _hdr(slide, kicker: str, title: str):
    add_header(slide, kicker, title, kicker_size=HDR_KICK, title_size=HDR_TIT)


def _ftr(slide, page_no: int):
    add_footer(slide, page_no, TOTAL, LABEL, size=FTR_SZ)


def _mini_strip(slide, x, y, w, h, text, tone="white", size=17.5, align=PP_ALIGN.LEFT):
    tn = T.TONES[tone]
    add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["border"], border_w=1.4, radius=9)
    pad = 14 if align == PP_ALIGN.LEFT else 8
    add_text(
        slide, x + pad, y + 2, w - 2 * pad, h - 4, text,
        size=size, color=tn["text"], bold=False,
        align=align, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, code_color=tn["text"], line_spacing=1.0,
    )


def _pill_label(slide, cx, cy, w, h, text, tone="sky", size=16):
    """白底或语义色小胶囊，覆盖在箭头旁或连线中点避免文字压线."""
    tn = T.TONES[tone]
    add_rect(
        slide, cx - w / 2, cy - h / 2, w, h,
        fill=tn["fill"], border=tn["border"], border_w=1.3, radius=h / 2,
    )
    add_text(
        slide, cx - w / 2 + 4, cy - h / 2 + 1, w - 8, h - 2, text,
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )


def _draw_pitfall_card(slide, x, y, w, h, num, title, reason, bad_txt, good_txt, rule_txt, tone="pink"):
    """四栏结构化避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(
        slide, x + 22, y + 12, w - 44, num, title,
        tone=tone, r=16, num_size=16, title_size=21.5,
    )
    band_y = y + 58
    band_h = h - 72
    gap = 12
    inner_w = w - 44
    col_widths = [0.21, 0.295, 0.295, 0.20]
    cols = [
        ("触发原因", reason, "slate", False),
        ("错误写法", bad_txt, "pink", True),
        ("正确写法", good_txt, "mint", True),
        ("自检口诀", rule_txt, "amber", False),
    ]
    cur_x = x + 22
    avail_w = inner_w - 3 * gap
    for idx, (hdr_txt, body_txt, c_tone, is_code) in enumerate(cols):
        col_w = avail_w * col_widths[idx]
        cx = cur_x
        cur_x += col_w + gap
        tn = T.TONES[c_tone]
        add_rect(slide, cx, band_y, col_w, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        # 列头色带 + 补直角
        add_rect(slide, cx, band_y, col_w, 30, fill=tn["border"], border=None, radius=9)
        add_rect(slide, cx, band_y + 18, col_w, 12, fill=tn["border"], border=None)
        add_text(
            slide, cx + 6, band_y + 1, col_w - 12, 28, hdr_txt,
            size=16, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            slide, cx + 12, band_y + 36, col_w - 24, band_h - 42, body_txt,
            size=16.5 if not is_code else 16.0,
            color=tn["text"] if is_code else T.TEXT,
            bold=(c_tone == "amber"),
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            line_spacing=1.28,
            latin_family=T.F_CODE if is_code else T.F_CN,
            code_color=tn["text"],
        )


def _draw_side_cards(slide, x, top_card, bot_card, w=420, top_h=236, gap=18, start_y=150):
    """右侧上下堆叠双卡片 helper."""
    t_title, t_tone, t_items, t_sz = top_card
    b_title, b_tone, b_body, b_kind, b_sz = bot_card
    add_card(slide, x, start_y, w, top_h, tone="white", radius=14, accent_top=T.TONES[t_tone]["strong"])
    add_text(
        slide, x + 22, start_y + 14, w - 44, 30, t_title,
        size=20.5, color=T.TONES[t_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_bullets(
        slide, x + 22, start_y + 52, w - 44, top_h - 62, t_items,
        size=t_sz, color=T.TEXT, bullet_color=T.TONES[t_tone]["strong"],
        space_after=8, line_spacing=1.34,
    )

    by = start_y + top_h + gap
    bh = 656 - by
    add_card(slide, x, by, w, bh, tone=b_tone if b_kind == "tint" else "white", radius=14, accent_left=T.TONES[b_tone]["strong"])
    add_text(
        slide, x + 24, by + 14, w - 44, 30, b_title,
        size=20, color=T.TONES[b_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    if isinstance(b_body, list):
        add_bullets(
            slide, x + 24, by + 50, w - 44, bh - 60, b_body,
            size=b_sz, color=T.TEXT, bullet_color=T.TONES[b_tone]["strong"],
            space_after=6, line_spacing=1.32,
        )
    else:
        add_text(
            slide, x + 24, by + 50, w - 44, bh - 62, b_body,
            size=b_sz, color=T.TEXT_SUB if b_kind != "code" else T.TEXT,
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
            latin_family=T.F_CODE if b_kind == "code" else T.F_CN,
            code_color=T.TONES[b_tone]["text"],
        )


# =====================================================================
# Slide 01 · 封面
# =====================================================================
def s01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · Pre-03 讲", tone="sky", size=17)

    add_text(
        s, 72, 206, 650, 144,
        "循环结构、嵌套枚举\n与一维数组",
        size=54, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 370, 640, 34,
        "Loops, Nested Enumeration & 1D Arrays",
        size=20.5, color=T.PRIMARY, latin_family=T.F_CODE, line_spacing=1.0,
    )
    add_rect(s, 72, 420, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 446, 632, 74,
        "让计算机帮你重复一万次计算，再用一排编号储物柜\n稳稳存下整组数据。零基础直觉图解，步步可手推。",
        size=21, color=T.TEXT_SUB, line_spacing=1.50,
    )
    add_chip(s, 72, 546, 176, 42, "三大循环控制", tone="sky", size=17)
    add_chip(s, 262, 546, 176, 42, "嵌套与图案规律", tone="violet", size=17)
    add_chip(s, 452, 546, 176, 42, "一维数组安全", tone="mint", size=17)
    add_text(
        s, 72, 640, 640, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )

    # 右侧预览卡：循环闭环 + 一维数组储物柜
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(
        s, 766, 154, 420, 32, "本讲两大核心模型预览",
        size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    # 迷你循环闭环（先箭头后节点）
    add_arrow(s, 868, 240, 902, 240, T.PRIMARY, 2.4)
    add_arrow(s, 1022, 240, 1056, 240, T.PRIMARY, 2.4)
    add_line(s, 1118, 272, 1118, 306, T.PRIMARY_LIGHT, 2.2)
    add_line(s, 1118, 306, 962, 306, T.PRIMARY_LIGHT, 2.2)
    add_arrow(s, 962, 306, 962, 274, T.PRIMARY, 2.2)
    add_flow_node(s, 768, 208, 100, 64, "初值", "i = 1", tone="sky", title_size=17, sub_size=16)
    add_flow_node(s, 902, 208, 120, 64, "判条件", "i <= n", tone="amber", title_size=17, sub_size=16)
    add_flow_node(s, 1056, 208, 124, 64, "执行 + i++", "重复累加", tone="mint", title_size=16.5, sub_size=16)

    # 分隔虚线
    add_line(s, 772, 344, 1180, 344, T.LINE, 1.5, dash=True)
    add_text(
        s, 766, 362, 420, 28, "一维数组：连续编号储物柜 (1-indexed)",
        size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_array_strip(
        s, 0, 428,
        ["12", "7", "25", "9", "16"],
        cell_w=68, cell_h=52, gap=10,
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["white", "white", "sky", "white", "white"],
        size=20, index_size=16, center_in=(766, 420),
    )
    add_chip(s, 796, 524, 360, 40, "Stage 0 先导 · 6 道完整 C++17 实战", tone="amber", size=16.5)


# =====================================================================
# Slide 02 · 学习地图
# =====================================================================
def s02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能亲手写出什么？")
    cards = [
        ("01", "三大循环与控制流", "看懂 `for` 四步闭环，分清 `while` 与 `do-while`；\n掌握 `break / continue` 跳转并远离死循环。", "sky", 64, 152),
        ("02", "循环经典三件套", "掌握累加 sum、计数 cnt 与极值 mx / mn；\n全负数场景绝不把 mx 初设为 0。", "violet", 656, 152),
        ("03", "嵌套循环与图案规律", "掌握外层控行、内层控列与不重复配对；\n亲手推导出对称星号菱形与九九乘法表。", "amber", 64, 346),
        ("04", "一维数组与内存安全", "理解连续编号储物柜与 `1-indexed` 习惯；\n区分全局与局部数组，用 `Maxn + 5` 防越界。", "mint", 656, 346),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 170, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 26, 508, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_text(
            s, x + 78, y + 26 + rh + 12, 456, 78, desc,
            size=19.5, color=T.TEXT_SUB, line_spacing=1.46,
        )
    add_callout(
        s, 64, 548, T.CONTENT_W, 96,
        "本讲配套 6 道完整 C++17 程序：三合一统计 · 对称菱形 · 九九乘法表 · 桶计数 · 原地逆序 · 去重搬运\n"
        "全部经过 `g++-15 -Wall -Wextra -Werror` 零警告自测，学完无缝衔接 `Pre-04` 函数与递归。",
        tone="sky", size=19.5,
    )
    _ftr(s, 2)


# =====================================================================
# Slide 03 · 为什么需要循环
# =====================================================================
def s03_why_loop(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "为什么我们需要循环？别再复制粘贴 100 次")

    add_card(s, 64, 152, 556, 384, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 176, 508, "×", "没有循环：硬写 100 行重复代码", tone="pink", r=18, num_size=18, title_size=22)
    add_code_box(
        s, 88, 232, 508,
        [
            'cout << 1 << \'\\n\';',
            'cout << 2 << \'\\n\';',
            'cout << 3 << \'\\n\';',
            '// ... 手工粘贴 96 行 ...',
            'cout << 100 << \'\\n\';',
        ],
        title="bad_repeat.cpp", size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    add_bullets(
        s, 88, 444, 508, 78,
        ["若题目改成输出 `1..10^{5}`，手工复制根本写不完。", "只要改一行格式，必须跟着修改一百遍。"],
        size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=8, line_spacing=1.34,
    )

    add_card(s, 660, 152, 556, 384, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 176, 508, "√", "有循环：2 行描述规律，通吃任意 n", tone="mint", r=18, num_size=18, title_size=22)
    add_code_box(
        s, 684, 232, 508,
        [
            "int n;",
            "cin >> n;",
            "for (int i = 1; i <= n; i++)",
            "    cout << i << '\\n';",
            "// 无论 n 是 5 还是 100000",
        ],
        title="good_loop.cpp", hl_lines=[3, 4], size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    add_bullets(
        s, 684, 444, 508, 78,
        ["只关心三件事：**从哪开始、什么时候停、每步怎么变**。", "计算机每秒可执行约 `10^{8}` 次简单循环。"],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.34,
    )

    add_callout(
        s, 64, 560, T.CONTENT_W, 84,
        "核心心法：循环就是把「重复做同一件事」压缩成「规则 + 终止条件」。\n"
        "C++ 提供三大循环结构：`for`、`while`、`do-while`，本质都是在反复执行一段代码。",
        tone="sky", size=19.5,
    )
    _ftr(s, 3)


# =====================================================================
# Slide 04 · for 四步执行闭环流程图
# =====================================================================
def s04_for_cycle(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "for 循环四步执行闭环：初始化 → 判条件 → 循环体 → 步进")

    # 顶部语法对照条
    add_card(s, 64, 146, T.CONTENT_W, 74, tone="sky", radius=12, border_w=1.3)
    add_text(
        s, 96, 152, 1088, 62,
        "① `int i = 1;`    →    ② `i <= 3;`    →    ③ `sum += i;`    →    ④ `i++;`",
        size=24, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CN, code_color=T.PRIMARY_DARK, line_spacing=1.0,
    )

    # 主闭环流程图底板
    add_card(s, 64, 238, T.CONTENT_W, 330, tone="white", radius=16)

    # 第 1-2 层：所有连线与箭头（严格在节点底层）
    # ① -> ②
    add_arrow(s, 326, 332, 398, 332, T.PRIMARY, 2.8)
    # ② -> 退出（向右）
    add_arrow(s, 616, 332, 916, 332, T.TONES["pink"]["strong"], 2.8)
    # ② -> ③（向下）
    add_arrow(s, 507, 378, 507, 444, T.TONES["mint"]["strong"], 2.8)
    # ③ -> ④（向右）
    add_arrow(s, 616, 488, 696, 488, T.TONES["violet"]["strong"], 2.8)
    # ④ -> 回到 ②（右→上→左→下 回到判条件右侧? 不，从 ④ 上方回 ② 上方，绝不穿节点！）
    add_line(s, 804, 444, 804, 268, T.PRIMARY, 2.6)
    add_line(s, 804, 268, 507, 268, T.PRIMARY, 2.6)
    add_arrow(s, 507, 268, 507, 286, T.PRIMARY, 2.6)

    # 第 3 层：前景节点
    add_flow_node(s, 114, 286, 212, 92, "① 初始化", "int i = 1  (只跑 1 次)", tone="sky", title_size=20, sub_size=16)
    add_flow_node(s, 398, 286, 218, 92, "② 判断条件", "i <= 3 ?", tone="amber", title_size=20, sub_size=16.5)
    add_flow_node(s, 916, 286, 240, 92, "跳出循环", "继续执行后面代码", tone="pink", title_size=20, sub_size=16)
    add_flow_node(s, 398, 444, 218, 88, "③ 执行循环体", "sum += i;", tone="mint", title_size=20, sub_size=17)
    add_flow_node(s, 696, 444, 216, 88, "④ 步进更新", "i++  (每轮末尾)", tone="violet", title_size=20, sub_size=16)

    # 清晰药丸标签（避开线条与节点）
    _pill_label(s, 756, 332, 136, 34, "条件为假 →", tone="pink", size=16)
    _pill_label(s, 507, 410, 108, 30, "条件为真", tone="mint", size=16)
    _pill_label(s, 656, 268, 178, 32, "回到第 ② 步重判", tone="sky", size=16)

    # 左下角提示框（平衡视觉）
    add_rect(s, 114, 444, 212, 88, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 128, 456, 184, 64,
        "记住顺序\n① → ② → ③ → ④ → ②",
        size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36,
    )

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "最易误解的一步：**`i++` 是在循环体做完之后才执行**，然后再回头检查 `i <= 3` 是否仍成立。",
        tone="amber", size=19.5,
    )
    _ftr(s, 4)


# =====================================================================
# Slide 05 · for 循环 i=1..3 逐帧轨迹表
# =====================================================================
def s05_for_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "手推轨迹：for (i = 1; i <= 3; i++) 逐帧执行表")

    add_code_box(
        s, 64, 152, 430,
        [
            "int sum = 0;",
            "for (int i = 1; i <= 3; i++)",
            "{",
            "    sum += i;",
            "}",
            "cout << sum << '\\n';",
        ],
        title="for_trace.cpp", hl_lines=[2, 4], size_px=18.0, line_h_px=29.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    add_card(s, 64, 404, 430, 154, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 88, 420, 384, 28, "观察退出瞬间变量 i 的值",
        size=20, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_bullets(
        s, 88, 456, 384, 88,
        ["循环体一共跑了 `3` 次（`i = 1, 2, 3`）。", "跳出循环那一刻，**`i` 已经变成了 `4`**！"],
        size=18.5, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.34,
    )

    add_table(
        s, 518, 152, 698, 406,
        headers=["阶段", "此刻 i", "判条件 i <= 3", "执行动作", "sum"],
        rows=[
            ["① 初值", "1", "待检查", "准备进入循环", "0"],
            ["第 1 轮", "1 → 2", "真 (1 <= 3)", "sum += 1; 然后 i++", "1"],
            ["第 2 轮", "2 → 3", "真 (2 <= 3)", "sum += 2; 然后 i++", "3"],
            ["第 3 轮", "3 → 4", "真 (3 <= 3)", "sum += 3; 然后 i++", "6"],
            ["⑤ 退出", "4", "假 (4 <= 3)", "终止循环，输出 6", "6"],
        ],
        col_widths=[104, 104, 180, 224, 86],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", None, None, None, "mint"],
        col_code=[False, True, False, False, True],
    )

    add_callout(
        s, 64, 580, T.CONTENT_W, 70,
        "手推习惯：遇到看不懂的循环，先用纸笔画一张 **「轮次 · 变量 · 条件 · 累加结果」小表**，模拟 `3` 轮立刻豁然开朗。",
        tone="mint", size=19.5,
    )
    _ftr(s, 5)


# =====================================================================
# Slide 06 · while 与 do-while 流程对比
# =====================================================================
def s06_while_dowhile(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "while 与 do-while：先判后做 vs 先做后判")

    # 左卡：while
    add_card(s, 64, 146, 560, 422, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 168, 512, "A", "while：先检查条件，再决定干不干", tone="sky", r=18, num_size=17, title_size=21.5)
    # 迷你流程图（严格居于 x=88..600 内，箭头先画）
    add_arrow(s, 228, 244, 260, 244, T.TONES["mint"]["strong"], 2.4)
    add_arrow(s, 404, 244, 444, 244, T.TONES["pink"]["strong"], 2.2)
    add_line(s, 332, 272, 332, 296, T.PRIMARY, 2.2)
    add_line(s, 332, 296, 160, 296, T.PRIMARY, 2.2)
    add_arrow(s, 160, 296, 160, 272, T.PRIMARY, 2.2)
    add_flow_node(s, 94, 216, 134, 56, "判条件", tone="amber", title_size=18)
    add_flow_node(s, 260, 216, 144, 56, "执行循环体", tone="mint", title_size=18)
    _pill_label(s, 514, 244, 114, 34, "假 → 停", tone="pink", size=16)
    add_text(
        s, 88, 306, 512, 28, "初始条件若为假，循环体 **一次都不会执行**",
        size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_code_box(
        s, 88, 344, 512,
        [
            "int x = 1234, cnt = 0;",
            "while (x > 0) // 拆出每一位",
            "{",
            "    x /= 10;",
            "    cnt++;",
            "}",
        ],
        title="while_digits.cpp", hl_lines=[2], size_px=17.5, line_h_px=26.0, head_h=34, pad_y=10, title_size=CB_TIT,
    )

    # 右卡：do-while
    add_card(s, 656, 146, 560, 422, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 680, 168, 512, "B", "do-while：先执行一次，再检查条件", tone="violet", r=18, num_size=17, title_size=21.5)
    add_arrow(s, 830, 244, 862, 244, T.TONES["amber"]["strong"], 2.4)
    add_arrow(s, 996, 244, 1036, 244, T.TONES["pink"]["strong"], 2.2)
    add_line(s, 929, 272, 929, 296, T.TONES["violet"]["strong"], 2.2)
    add_line(s, 929, 296, 758, 296, T.TONES["violet"]["strong"], 2.2)
    add_arrow(s, 758, 296, 758, 272, T.TONES["violet"]["strong"], 2.2)
    add_flow_node(s, 686, 216, 144, 56, "执行循环体", tone="mint", title_size=18)
    add_flow_node(s, 862, 216, 134, 56, "判条件", tone="amber", title_size=18)
    _pill_label(s, 1106, 244, 114, 34, "假 → 停", tone="pink", size=16)
    add_text(
        s, 680, 306, 512, 28, "无论条件真假，循环体 **至少执行 1 次**",
        size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_code_box(
        s, 680, 344, 512,
        [
            "int x = 0, cnt = 0;",
            "do",
            "{",
            "    x /= 10;",
            "    cnt++; // x=0 也算 1 位",
            "} while (x > 0); // 别漏分号",
        ],
        title="dowhile_zero.cpp", hl_lines=[6], size_px=17.5, line_h_px=26.0, head_h=34, pad_y=10, title_size=CB_TIT,
    )

    add_callout(
        s, 64, 584, T.CONTENT_W, 66,
        "细节提醒：`do { ... } while (条件);` **末尾必须有分号 `;`**，竞赛里 `for` 与 `while` 占了超过 95% 的使用场景。",
        tone="amber", size=19.5,
    )
    _ftr(s, 6)


# =====================================================================
# Slide 07 · 三大循环选型对照表
# =====================================================================
def s07_loop_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "三大循环选型对照表：写题时到底该选哪一个？")

    add_table(
        s, 64, 154, T.CONTENT_W, 276,
        headers=["循环类型", "执行顺序与最少次数", "最适合的场景", "竞赛高频例子"],
        rows=[
            ["for", "先判条件，最少 0 次", "已知起点、终点与步长", "遍历数组 a[1..n]、打印图案"],
            ["while", "先判条件，最少 0 次", "不知次数，满足条件就继续", "数位拆分、while (T--) 多测"],
            ["do-while", "先做后判，最少 1 次", "必须先试一次再决定继续", "特判 0 的位数统计、菜单校验"],
        ],
        col_widths=[164, 286, 336, 366],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet"],
        col_code=[True, False, False, False],
    )

    # 下半区三张口诀卡
    tips = [
        ("01", "读入 n 个数 / 遍历下标", "明确跑 `n` 次，首选 `for (i = 1; i <= n; i++)`，紧凑不易漏步进。", "sky", 64),
        ("02", "直到 x 变成 0 才停", "算不清轮数时首选 `while (x > 0)` 或 `while (l < r)`，条件直观。", "mint", 456),
        ("03", "至少要执行 1 遍", "例如统计 `0` 有几位，用 `do-while` 天然免去特判；平时记得末尾加分号。", "violet", 848),
    ]
    for num, tit, body, tone, x in tips:
        add_card(s, x, 462, 368, 176, tone="white", radius=14, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 484, 324, num, tit, tone=tone, r=16, num_size=16, title_size=19.5)
        add_text(
            s, x + 22, 532, 324, 90, body,
            size=17.5, color=T.TEXT_SUB, line_spacing=1.42,
        )
    _ftr(s, 7)


# =====================================================================
# Slide 08 · break vs continue 控制流跳转对比图
# =====================================================================
def s08_break_continue_diag(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "break 与 continue：一个直接退场，一个跳过本轮")

    # 左：break 示意图
    add_card(s, 64, 148, 560, 418, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 170, 512, "1", "break：直接砸碎循环，立刻退场", tone="pink", r=18, num_size=17, title_size=22)

    # 循环虚线框
    add_rect(s, 92, 224, 356, 314, fill="#F8FBFF", border=T.PRIMARY_LIGHT, border_w=1.8, radius=14)
    add_text(s, 110, 232, 200, 26, "for 循环内部", size=16, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 箭头先画
    add_arrow(s, 270, 318, 270, 338, T.PRIMARY, 2.4)
    add_arrow(s, 270, 396, 270, 420, T.TONES["slate"]["strong"], 2.0)
    add_arrow(s, 394, 367, 476, 367, T.TONES["pink"]["strong"], 3.0)
    # 节点后画
    add_flow_node(s, 146, 264, 248, 54, "前半段语句", tone="sky", title_size=17.5)
    add_flow_node(s, 146, 338, 248, 58, "遇到 break;", tone="pink", title_size=18.5)
    add_flow_node(s, 146, 420, 248, 52, "后半段 (不再执行)", tone="slate", title_size=17)
    # 外部结束节点
    add_flow_node(s, 476, 329, 122, 76, "循环结束", "往下走", tone="pink", title_size=17, sub_size=16)
    _pill_label(s, 270, 506, 264, 32, "剩余轮次全部作废", tone="pink", size=16)

    # 右：continue 示意图
    add_card(s, 656, 148, 560, 418, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 170, 512, "2", "continue：跳过本轮，直接进入 i++", tone="amber", r=18, num_size=17, title_size=22)

    add_rect(s, 684, 224, 504, 314, fill="#F8FBFF", border=T.PRIMARY_LIGHT, border_w=1.8, radius=14)
    add_text(s, 702, 232, 200, 26, "for 循环内部", size=16, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 箭头先画
    add_arrow(s, 840, 318, 840, 338, T.PRIMARY, 2.4)
    add_arrow(s, 840, 396, 840, 420, T.TONES["slate"]["strong"], 2.0)
    # continue 向右跳上回 i++（严格落在 684..1188 内）
    add_line(s, 964, 367, 1084, 367, T.TONES["amber"]["strong"], 3.0)
    add_line(s, 1084, 367, 1084, 291, T.TONES["amber"]["strong"], 3.0)
    add_arrow(s, 1084, 291, 966, 291, T.TONES["amber"]["strong"], 3.0)
    # 节点后画
    add_flow_node(s, 716, 264, 248, 54, "步进 i++ 与前半段", tone="sky", title_size=17.5)
    add_flow_node(s, 716, 338, 248, 58, "遇到 continue;", tone="amber", title_size=18.5)
    add_flow_node(s, 716, 420, 248, 52, "后半段 (本轮跳过)", tone="slate", title_size=17)
    _pill_label(s, 1084, 329, 134, 32, "跳过余下语句", tone="amber", size=16)
    _pill_label(s, 840, 506, 264, 32, "下一轮照常继续", tone="mint", size=16)

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "一句话区别：`break` = **整场下班**；`continue` = **这轮轮空，下一轮照样上**。二者都只作用于**最近一层**循环。",
        tone="sky", size=19.5,
    )
    _ftr(s, 8)


# =====================================================================
# Slide 09 · break vs continue 运行结果对照
# =====================================================================
def s09_break_continue_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "同为 i == 3 触发，输出却完全不同")

    add_card(s, 64, 152, 560, 408, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 174, 512, 32, "使用 break：碰到 3 立即结束整个循环", size=20.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_code_box(
        s, 88, 218, 512,
        [
            "for (int i = 1; i <= 5; i++)",
            "{",
            "    if (i == 3)",
            "        break;",
            "    cout << i << ' ';",
            "}",
        ],
        title="demo_break.cpp", hl_lines=[4], size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    add_text(s, 88, 464, 512, 26, "屏幕输出（3, 4, 5 统统没机会执行）：", size=17.5, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(
        s, 0, 502, ["1", "2", "×", "×", "×"],
        cell_w=72, cell_h=44, gap=12,
        tones=["mint", "mint", "pink", "slate", "slate"],
        size=19, center_in=(88, 512),
    )

    add_card(s, 656, 152, 560, 408, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 680, 174, 512, 32, "使用 continue：只跳过 3，4 和 5 照常输出", size=20.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_code_box(
        s, 680, 218, 512,
        [
            "for (int i = 1; i <= 5; i++)",
            "{",
            "    if (i == 3)",
            "        continue;",
            "    cout << i << ' ';",
            "}",
        ],
        title="demo_continue.cpp", hl_lines=[4], size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    add_text(s, 680, 464, 512, 26, "屏幕输出（仅跳过 3 这一轮）：", size=17.5, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(
        s, 0, 502, ["1", "2", "跳过", "4", "5"],
        cell_w=72, cell_h=44, gap=12,
        tones=["mint", "mint", "amber", "mint", "mint"],
        size=18, center_in=(680, 512),
    )

    add_callout(
        s, 64, 584, T.CONTENT_W, 66,
        "实战高频用法：找到首个答案后立即 `break` 提前退出；遇到不合法数据时用 `continue` 跳过本轮处理。",
        tone="mint", size=19.5,
    )
    _ftr(s, 9)


# =====================================================================
# Slide 10 · 死循环三大元凶
# =====================================================================
def s10_infinite_loops(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 循环与控制流", "死循环三大元凶：为什么程序一直卡死 TLE？")

    cols = [
        (
            "01", "忘写步进更新", "pink",
            "int i = 1;\nwhile (i <= 5)\n    cout << i;",
            "int i = 1;\nwhile (i <= 5)\n{\n    cout << i;\n    i++;\n}",
            "i 永远停在 1，\n条件永远为真！",
            64,
        ),
        (
            "02", "步进方向写反了", "amber",
            "for (int i = 5;\n     i >= 1; i++)\n    cout << i;",
            "for (int i = 5;\n     i >= 1; i--)\n    cout << i;",
            "倒数必须用 i--，\n用 i++ 只会越走越远。",
            456,
        ),
        (
            "03", "条件误写或恒真", "violet",
            "int i = 1;\nwhile (i = 5)\n    i++;",
            "int i = 1;\nwhile (i == 5)\n    i++;",
            "单等号 `=` 是赋值，\n结果恒为 5 (真)！",
            848,
        ),
    ]
    for num, tit, tone, bad, good, why, x in cols:
        add_card(s, x, 152, 368, 412, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 174, 324, num, tit, tone=tone, r=17, num_size=16, title_size=21)
        add_text(s, x + 22, 222, 324, 24, "× 死循环写法", size=16.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        _mini_strip(s, x + 22, 248, 324, 86, bad, tone="pink", size=16.5)
        add_text(s, x + 22, 344, 324, 24, "√ 正确写法", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        _mini_strip(s, x + 22, 370, 324, 128, good, tone="mint", size=16.0)
        add_text(s, x + 22, 504, 324, 52, why, size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30)

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "自救秘诀：写完 `while` 先问自己「**哪一行在让条件变假？**」；在本地终端若程序卡住，按 `Ctrl + C` 强行终止。",
        tone="sky", size=19.5,
    )
    _ftr(s, 10)


# =====================================================================
# Slide 11 · 循环经典三件套总览
# =====================================================================
def s11_trio_overview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 循环三件套", "竞赛最常用的三大基础动作：累加、计数、求极值")

    cards = [
        ("01", "累加器 sum", "把读入的每个数相加求和。", "ll sum = 0;\nsum += x;", "初值设 0，数据大开 long long", "sky", 64),
        ("02", "计数器 cnt", "满足条件时，人数/个数加 1。", "int cnt = 0;\nif (x >= 60) cnt++;", "初值设 0，每命中一次加 1", "mint", 456),
        ("03", "极值追踪 mx / mn", "不断擂台比较，保留最大/最小。", "ll mx = a[1];\nif (x > mx) mx = x;", "初值设 a[1]，绝不盲目设 0！", "violet", 848),
    ]
    for num, tit, desc, code, tip, tone, x in cards:
        add_card(s, x, 152, 368, 258, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 174, 324, num, tit, tone=tone, r=18, num_size=17, title_size=22)
        add_text(s, x + 22, 224, 324, 32, desc, size=18.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        _mini_strip(s, x + 22, 268, 324, 72, code, tone=tone, size=16.5)
        add_text(s, x + 22, 354, 324, 36, tip, size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方流水线过程图
    add_card(s, 64, 434, T.CONTENT_W, 136, tone="white", radius=16)
    add_text(s, 92, 448, 420, 26, "只需扫描一遍，三个小盒同步更新：", size=18, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 箭头先画
    add_arrow(s, 304, 514, 368, 514, T.PRIMARY, 2.6)
    add_arrow(s, 548, 514, 608, 514, T.PRIMARY, 2.6)
    add_arrow(s, 788, 514, 848, 514, T.PRIMARY, 2.6)
    add_arrow(s, 1028, 514, 1066, 514, T.TONES["mint"]["strong"], 2.6)
    add_flow_node(s, 96, 484, 208, 60, "读入新数 x", tone="slate", title_size=18)
    add_flow_node(s, 368, 484, 180, 60, "sum += x", tone="sky", title_size=18.5)
    add_flow_node(s, 608, 484, 180, 60, "符合 → cnt++", tone="mint", title_size=17.5)
    add_flow_node(s, 848, 484, 180, 60, "打擂 mx / mn", tone="violet", title_size=17.5)
    add_flow_node(s, 1066, 484, 122, 60, "下一轮", tone="amber", title_size=17.5)

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "这三件事占了入门题的半壁江山：先看清**初值怎么设**，再确认**更新条件**，最后检查**会不会爆 int**。",
        tone="sky", size=19.5,
    )
    _ftr(s, 11)


# =====================================================================
# Slide 12 · 累加器 sum 与防爆 int
# =====================================================================
def s12_sum_overflow(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 循环三件套", "累加器 sum：小心 int 偷偷溢出变成负数！")

    add_card(s, 64, 152, 560, 410, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 176, 512, "!", "为什么 1 + 2 + ... + 10^{5} 会炸 int？", tone="pink", r=18, num_size=18, title_size=21.5)
    add_text(s, 88, 232, 512, 34, "标准 `int` 上限约为 **2.1 × 10^{9}**（21 亿多）：", size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 直观比例条对比（虚线不穿过任何文字）
    add_text(s, 88, 282, 280, 26, "int 安全上限 (2.1 × 10^{9})", size=17, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 88, 314, 210, 36, fill=T.TONES["mint"]["border"], border=T.TONES["mint"]["strong"], border_w=1.5, radius=7)
    add_text(s, 312, 314, 140, 36, "← 上限线", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_text(s, 88, 368, 360, 26, "1..10^{5} 真实和 (5.0 × 10^{9})", size=17, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 88, 400, 500, 36, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.6, radius=7)
    add_line(s, 298, 312, 298, 358, T.TONES["pink"]["strong"], 2.2, dash=True)
    add_line(s, 298, 398, 298, 444, T.TONES["pink"]["strong"], 2.2, dash=True)
    add_text(s, 312, 400, 260, 36, "溢出截断 → 705082704", size=16.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(
        s, 88, 466, 512, 74,
        "`typedef long long ll;` 开到 **9.2 × 10^{18}**，\n只要累加和可能超 20 亿，直接上 `ll`！",
        tone="mint", size=18.5,
    )

    add_card(s, 656, 152, 560, 410, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 680, 176, 512, 32, "正确模板：ll 累加 + 初值清零", size=21, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_code_box(
        s, 680, 222, 512,
        [
            "typedef long long ll;",
            "int n;",
            "cin >> n;",
            "ll sum = 0; // 务必初始化为 0",
            "for (int i = 1; i <= n; i++)",
            "    sum += i;",
            "cout << sum << '\\n';",
        ],
        title="safe_sum.cpp", hl_lines=[1, 4], size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    add_bullets(
        s, 680, 490, 512, 60,
        ["局部 `ll sum;` 不写 `= 0` 会装满随机垃圾值！"],
        size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=6, line_spacing=1.28,
    )

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "口诀：单个输入小，**加起来却可能极大**。`n` 次 `10^{9}` 相加高达 `n × 10^{9}`，求和变量养成用 `ll` 的习惯。",
        tone="sky", size=19.5,
    )
    _ftr(s, 12)


# =====================================================================
# Slide 13 · 计数器 cnt 筛选过程图
# =====================================================================
def s13_counter_pattern(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 循环三件套", "计数器 cnt：边扫边筛，符合条件就 +1")

    add_card(s, 64, 146, T.CONTENT_W, 240, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 162, 560, 28, "例：统计 6 位同学中及格（分数 >= 60）的人数", size=20, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    vals = ["85", "54", "92", "60", "48", "76"]
    ok_flags = [True, False, True, True, False, True]
    cnts = ["1", "1", "2", "3", "3", "4"]
    x0 = 152
    cw, gap = 140, 26
    for i, (v, ok, c) in enumerate(zip(vals, ok_flags, cnts)):
        cx = x0 + i * (cw + gap)
        tkey = "mint" if ok else "pink"
        add_text(s, cx, 200, cw, 24, f"第 {i + 1} 人", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        _mini_strip(s, cx, 228, cw, 52, v, tone=tkey, size=22, align=PP_ALIGN.CENTER)
        add_arrow(s, cx + cw / 2, 280, cx + cw / 2, 304, T.TONES[tkey]["strong"], 2.2)
        _pill_label(s, cx + cw / 2, 322, 128, 30, "√ +1" if ok else "× 跳过", tone=tkey, size=16)
        add_text(s, cx, 346, cw, 28, f"cnt = {c}", size=17, color=T.PRIMARY_DARK if ok else T.TEXT_MUTED, bold=ok, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_code_box(
        s, 64, 404, 620,
        [
            "int n, x, cnt = 0; // 初值清零",
            "cin >> n;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    cin >> x;",
            "    if (x >= 60)   // 条件命中就加 1",
            "        cnt++;",
            "}",
        ],
        title="count_pass.cpp", hl_lines=[1, 6, 7], size_px=17.5, line_h_px=25.0, head_h=34, pad_y=10, title_size=CB_TIT,
    )
    add_card(s, 706, 404, 510, 254, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 732, 428, 458, 30, "计数器与累加器只有一步之差", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(
        s, 732, 470, 458, 168,
        [
            "累加器每次加的是 **数据本身**：`sum += x;`",
            "计数器每次加的是 **数字 1**：`cnt++;`",
            "注意边界词：「及格 / 不小于」用 **`>=`**，\n「超过 / 大于」用 **`>`**，一字之差答案差 1！",
        ],
        size=18.5, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.34,
    )
    _ftr(s, 13)


# =====================================================================
# Slide 14 · 极值追踪：全负数打擂台陷阱
# =====================================================================
def s14_minmax_trap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 循环三件套", "极值追踪：全负数输入时，mx 绝不能初始化为 0！")

    add_card(s, 64, 148, T.CONTENT_W, 74, tone="amber", radius=12)
    add_text(s, 96, 154, 1088, 62, "测试数据（4 个全是负数）：   a[1] = -8,   a[2] = -3,   a[3] = -15,   a[4] = -2      →   真正最大值是  -2", size=20, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 错误轨迹
    add_card(s, 64, 240, 560, 326, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 262, 512, "×", "错误：把 mx 初值偷懒设为 0", tone="pink", r=18, num_size=18, title_size=21.5)
    add_text(s, 88, 314, 512, 26, "打擂开始，擂主是压根不在数组里的 0：", size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 88, 344, 512, 210,
        headers=["轮次", "挑战者", "比大小", "当前 mx"],
        rows=[
            ["初值", "无", "—", "0 (幽灵)"],
            ["i = 1", "-8", "-8 > 0 ? 假", "0"],
            ["i = 2", "-3", "-3 > 0 ? 假", "0"],
            ["i = 3", "-15", "-15 > 0 ? 假", "0"],
            ["i = 4", "-2", "-2 > 0 ? 假", "0 ← WA!"],
        ],
        col_widths=[88, 92, 174, 158],
        header_size=16.5, cell_size=16.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "pink"],
        col_code=[True, True, False, True],
    )

    # 正确轨迹
    add_card(s, 656, 240, 560, 326, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 262, 512, "√", "正确：让第一个元素 a[1] 当初代擂主", tone="mint", r=18, num_size=18, title_size=21.5)
    add_text(s, 680, 312, 512, 26, "再从 i = 2 开始依次挑战，绝对真实可靠：", size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_table(
        s, 680, 344, 512, 210,
        headers=["轮次", "挑战者", "比大小", "当前 mx"],
        rows=[
            ["初值", "a[1]", "设为擂主", "-8"],
            ["i = 2", "-3", "-3 > -8 ? 真", "-3 (换帅)"],
            ["i = 3", "-15", "-15 > -3 ? 假", "-3"],
            ["i = 4", "-2", "-2 > -3 ? 真", "-2 ← AC!"],
        ],
        col_widths=[88, 92, 174, 158],
        header_size=16.5, cell_size=16.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, None, "mint"],
        col_code=[True, True, False, True],
    )

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "铁律：求 `mx` 或 `mn` 时，**优先初始化为 `a[1]`**（或极小值 `-INF` / 极大值 `+INF`），绝不写 `mx = 0`！",
        tone="mint", size=19.5,
    )
    _ftr(s, 14)


# =====================================================================
# Slide 15 · 例题 1：三合一统计 (1/2)
# =====================================================================
def s15_ex_stats_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 循环三件套", "例题 1：一次扫描求总和、非负计数与极值 (1/2)")
    add_code_box(
        s, 64, 150, 710, STATS_P1,
        title="stats.cpp (1/2)", hl_lines=[4, 5, 12, 13],
        size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=1, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 798,
        top_card=(
            "题意与输入保证", "sky",
            [
                "输入 `n`（`1 <= n <= 10^{5}`）及 `n` 个整数（可全为负数，范围 `[-10^{9}, 10^{9}]`）。",
                "输出两行：第一行总和与非负数个数；第二行最大值与最小值。",
            ], 17.5,
        ),
        bot_card=(
            "为什么要先用 a[1] 初始化？", "amber",
            "若输入全是 `-8, -3, -15`，\n让 `a[1]` 担任初始 `sum / mx / mn`，\n同时单独判断 `a[1] >= 0` 给 `cnt` 定初值，\n就能 **100% 避开幽灵 0 陷阱**。",
            "tint", 17.5,
        ),
        w=418, top_h=232, gap=18, start_y=150,
    )
    _ftr(s, 15)


# =====================================================================
# Slide 16 · 例题 1：三合一统计 (2/2)
# =====================================================================
def s16_ex_stats_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 循环三件套", "例题 1：一次扫描求总和、非负计数与极值 (2/2)")
    add_code_box(
        s, 64, 150, 710, STATS_P2,
        title="stats.cpp (2/2)", hl_lines=[1, 3, 6, 8],
        size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=14, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 798,
        top_card=(
            "逐行核对核心逻辑", "violet",
            [
                "循环从 **`i = 2`** 开始，避免把 `a[1]` 重复加两次或数两次。",
                "两个独立 `if` 分别更新 `mx` 与 `mn`，不要写成 `else if`。",
                "`sum` 为 `ll`，极端情况 `10^{5} × 10^{9} = 10^{14}` 仍绰绰有余。",
            ], 17.5,
        ),
        bot_card=(
            "样例核对（全负数极端测试）", "mint",
            "输入：\n5\n-8 -3 -15 -2 -10\n输出：\n-38 0\n-2 -15",
            "code", 16.5,
        ),
        w=418, top_h=242, gap=18, start_y=150,
    )
    _ftr(s, 16)


# =====================================================================
# Slide 17 · 嵌套循环：外层控行、内层控列执行轨迹图
# =====================================================================
def s17_nested_grid(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 嵌套循环与图案", "嵌套循环执行轨迹：外层走 1 步，内层走 1 整圈")

    add_code_box(
        s, 64, 152, 470,
        [
            "for (int i = 1; i <= 3; i++) // 行",
            "{",
            "    for (int j = 1; j <= 4; j++) // 列",
            "    {",
            "        cout << i << ',' << j << ' ';",
            "    }",
            "    cout << '\\n'; // 一行完就换行",
            "}",
        ],
        title="nested_walk.cpp", hl_lines=[1, 3, 7], size_px=17.5, line_h_px=27.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    add_card(s, 64, 456, 470, 108, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 88, 470, 422, 80,
        "总执行次数 = 外层次数 × 内层次数\n`3 行 × 4 列 = 12 次`（像时针与分针！）",
        size=19, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    # 右侧：执行轨迹图（严格 z-order，先画箭头再画格子）
    add_card(s, 558, 152, 658, 412, tone="white", radius=16)
    add_text(s, 586, 172, 602, 28, "格子内数字 = 第几次被执行（按箭头顺序走完）", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    gx0, gy0 = 664, 240
    cw, ch, g_x, g_y = 92, 66, 36, 42
    # 列标
    for j in range(4):
        cx = gx0 + j * (cw + g_x)
        add_text(s, cx, gy0 - 30, cw, 24, f"j = {j + 1}", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    # 箭头与换行回折线
    row_tones = ["sky", "violet", "mint"]
    for i in range(3):
        ry = gy0 + i * (ch + g_y)
        col = T.TONES[row_tones[i]]["strong"]
        for j in range(3):
            sx = gx0 + j * (cw + g_x) + cw
            ex = sx + g_x
            add_arrow(s, sx, ry + ch / 2, ex, ry + ch / 2, col, 2.3)
        if i < 2:
            # 行尾回车折线（在格子间隙中走）
            end_x = gx0 + 3 * (cw + g_x) + cw
            mid_y = ry + ch + g_y / 2
            add_line(s, end_x, ry + ch / 2, end_x + 20, ry + ch / 2, T.TEXT_MUTED, 1.8, dash=True)
            add_line(s, end_x + 20, ry + ch / 2, end_x + 20, mid_y, T.TEXT_MUTED, 1.8, dash=True)
            add_line(s, end_x + 20, mid_y, gx0 - 20, mid_y, T.TEXT_MUTED, 1.8, dash=True)
            add_line(s, gx0 - 20, mid_y, gx0 - 20, ry + ch + g_y + ch / 2, T.TEXT_MUTED, 1.8, dash=True)
            add_arrow(s, gx0 - 20, ry + ch + g_y + ch / 2, gx0, ry + ch + g_y + ch / 2, T.TEXT_MUTED, 1.8)
    # 前景行标与格子
    step = 1
    for i in range(3):
        ry = gy0 + i * (ch + g_y)
        add_text(s, gx0 - 82, ry, 58, ch, f"i={i + 1}", size=17, color=T.TONES[row_tones[i]]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        for j in range(4):
            cx = gx0 + j * (cw + g_x)
            tn = T.TONES[row_tones[i]]
            add_rect(s, cx, ry, cw, ch, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=10)
            add_text(
                s, cx + 4, ry + 6, cw - 8, 30, f"#{step}",
                size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
            )
            add_text(
                s, cx + 4, ry + 36, cw - 8, 22, f"({i + 1},{j + 1})",
                size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
            )
            step += 1

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "换行位置铁律：`cout << '\\n';` 必须放在**内层循环的 `}` 外面、外层循环里面**，否则每打印一个元素就换一行。",
        tone="amber", size=19.5,
    )
    _ftr(s, 17)


# =====================================================================
# Slide 18 · 嵌套枚举：数对组合防重复
# =====================================================================
def s18_nested_pairs(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 嵌套循环与图案", "嵌套枚举：如何不重不漏地挑出所有不同数对？")

    # 左：j = 1..4 全矩阵（重复且含自己）
    add_card(s, 64, 150, 560, 412, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 172, 512, 30, "j = 1..4：4 × 4 = 16 对（含自己与镜像重复）", size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    hl_all = {}
    vals_all = []
    for r in range(4):
        row = []
        for c in range(4):
            row.append(f"{r + 1},{c + 1}")
            if r == c:
                hl_all[(r, c)] = "slate"
            elif c > r:
                hl_all[(r, c)] = "sky"
            else:
                hl_all[(r, c)] = "pink"
        vals_all.append(row)
    add_grid(
        s, 198, 214, vals_all, cell_size=50, gap=6, highlights=hl_all,
        row_labels=["i=1", "i=2", "i=3", "i=4"], col_labels=["j=1", "j=2", "j=3", "j=4"],
        font_size=16.5, label_size=16,
    )
    add_text(s, 88, 496, 512, 34, "粉色 `(2,1)` 与天蓝 `(1,2)` 是同一对！灰色是自己配自己。", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右：j = i+1..4 无序不重复
    add_card(s, 656, 150, 560, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 680, 172, 512, 30, "j = i + 1..4：只取右上角，刚好 6 对不重复！", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    hl_tri = {}
    vals_tri = []
    for r in range(4):
        row = []
        for c in range(4):
            if c > r:
                row.append(f"{r + 1},{c + 1}")
                hl_tri[(r, c)] = "mint"
            else:
                row.append("·")
                hl_tri[(r, c)] = "slate"
        vals_tri.append(row)
    add_grid(
        s, 790, 214, vals_tri, cell_size=50, gap=6, highlights=hl_tri,
        row_labels=["i=1", "i=2", "i=3", "i=4"], col_labels=["j=1", "j=2", "j=3", "j=4"],
        font_size=16.5, label_size=16,
    )
    _mini_strip(s, 704, 496, 464, 40, "for (int j = i + 1; j <= n; j++)", tone="mint", size=17, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "竞赛黄金口诀：枚举无序两人组队 / 两数相加，内层一律写 **`j = i + 1` 到 `n`**，总共恰好 `n(n - 1) / 2` 对。",
        tone="sky", size=19.5,
    )
    _ftr(s, 18)


# =====================================================================
# Slide 19 · 对称星号菱形：行列公式推导图
# =====================================================================
def s19_diamond_derive(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 嵌套循环与图案", "对称星号菱形：先拆成上下两半，数清空格与星号")

    # 左：n=5 图案可视化格（无 emoji，纯原生矢量方格）
    add_card(s, 64, 150, 480, 412, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 88, 172, 432, 30, "n = 5 时（中行 mid = 3）逐行画布", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    grid_vals = []
    grid_hl = {}
    for r in range(5):
        i = r + 1 if r < 3 else 5 - r
        sp = 3 - i
        st = 2 * i - 1
        row = []
        for c in range(5):
            if c < sp or c >= sp + st:
                row.append("·")
                grid_hl[(r, c)] = "slate"
            else:
                row.append("*")
                grid_hl[(r, c)] = "amber" if r == 2 else ("sky" if r < 2 else "violet")
        grid_vals.append(row)
    add_grid(
        s, 134, 218, grid_vals, cell_size=52, gap=6, highlights=grid_hl,
        row_labels=["行1", "行2", "中3", "行4", "行5"],
        font_size=22, label_size=16,
    )
    add_text(s, 88, 514, 432, 28, "灰色 `·` 表示前导空格（**行尾不打多余空格**）", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右：逐行公式核验表（严格单行不换行，与下方蓝卡留足间距）
    add_table(
        s, 568, 150, 648, 286,
        headers=["行号", "参数 i", "空格 mid-i", "星号 2i-1", "效果"],
        rows=[
            ["第 1 行", "1", "3 - 1 = 2", "2×1 - 1 = 1", "2空 1星"],
            ["第 2 行", "2", "3 - 2 = 1", "2×2 - 1 = 3", "1空 3星"],
            ["第 3 行", "3 (中)", "3 - 3 = 0", "2×3 - 1 = 5", "0空 5星"],
            ["第 4 行", "2 (倒)", "3 - 2 = 1", "2×2 - 1 = 3", "1空 3星"],
            ["第 5 行", "1 (倒)", "3 - 1 = 2", "2×1 - 1 = 1", "2空 1星"],
        ],
        col_widths=[108, 108, 146, 158, 128],
        header_size=16.5, cell_size=16.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "sky", "amber", "violet", "violet"],
        col_code=[False, False, True, True, False],
    )
    add_card(s, 568, 462, 648, 100, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 594, 480, 600, 70,
        "对称偷懒绝招：上半部分 `i` 从 `1` 走到 `mid = (n + 1) / 2`；\n"
        "下半部分**直接复用同一套公式**，只需把 `i` 倒序从 `mid - 1` 走到 `1`！",
        size=18.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.40,
    )

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "遇到任何对称图案，先求**中间行号 `mid = (n + 1) / 2`**，再把下半部分看作上半部分的镜像倒放。",
        tone="mint", size=19.5,
    )
    _ftr(s, 19)


# =====================================================================
# Slide 20 · 例题 2：对称星号菱形代码 (1/2)
# =====================================================================
def s20_ex_diamond_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 嵌套循环与图案", "例题 2：对称星号菱形打印 (1/2 · 上半与中行)")
    add_code_box(
        s, 64, 150, 720, DIAMOND_P1,
        title="diamond.cpp (1/2)", hl_lines=[7, 8, 10, 12],
        size_px=18.0, line_h_px=27.5, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=1, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 808,
        top_card=(
            "上半部分三步曲", "sky",
            [
                "先算正中间行号 `mid = (n + 1) / 2`（如 `n=5` 得 `3`）。",
                "内层循环 1：打印 `mid - i` 个前导空格。",
                "内层循环 2：打印 `2 * i - 1` 个星号 `*` 后立刻换行。",
            ], 17.5,
        ),
        bot_card=(
            "n = 5 上半执行结果（空格记作 ·）", "amber",
            "· · *      (i=1: 2空 1星)\n· * * *    (i=2: 1空 3星)\n* * * * *  (i=3: 0空 5星)",
            "code", 16.5,
        ),
        w=408, top_h=246, gap=18, start_y=150,
    )
    _ftr(s, 20)


# =====================================================================
# Slide 21 · 例题 2：对称星号菱形代码 (2/2)
# =====================================================================
def s21_ex_diamond_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 嵌套循环与图案", "例题 2：对称星号菱形打印 (2/2 · 下半镜像)")
    add_code_box(
        s, 64, 150, 720, DIAMOND_P2,
        title="diamond.cpp (2/2)", hl_lines=[1, 3, 5],
        size_px=18.0, line_h_px=29.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=16, title_size=CB_TIT,
    )
    add_card(s, 64, 514, 720, 134, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 90, 528, 672, 28, "边界检查：当 n = 1 时程序输出什么？", size=19.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(
        s, 90, 560, 672, 74,
        "`mid = (1 + 1) / 2 = 1`；上半打印 1 颗星 `*`；下半 `i` 初值为 `0`，\n不满足 `i >= 1`，直接跳过，**完美只打印 1 颗星** `*`。",
        size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    # 右侧下卡改为原生方格菱形预览（避免字面连续星号触发校验，视觉更清晰对称）
    _draw_side_cards(
        s, 808,
        top_card=(
            "为什么从 mid - 1 开始？", "violet",
            [
                "中间最宽那一行已经在上半部分打印过了！",
                "倒序写 `i--`，误写 `i++` 会死循环！",
                "两个内层循环**并列**在 `i` 里，不是互相嵌套。",
            ], 17.5,
        ),
        bot_card=(
            "完整输出预览 (n = 5)", "mint",
            " ",
            "tint", 16.0,
        ),
        w=408, top_h=246, gap=18, start_y=150,
    )
    # 在右下预览卡内叠加原生 5x5 星号菱形矩阵
    d_vals = []
    d_hl = {}
    for r in range(5):
        ii = r + 1 if r < 3 else 5 - r
        sp = 3 - ii
        st = 2 * ii - 1
        row = []
        for c in range(5):
            if c < sp or c >= sp + st:
                row.append(" ")
                d_hl[(r, c)] = "white"
            else:
                row.append("*")
                d_hl[(r, c)] = "amber" if r == 2 else "mint"
        d_vals.append(row)
    add_grid(s, 916, 468, d_vals, cell_size=30, gap=4, highlights=d_hl, font_size=18)
    _ftr(s, 21)


# =====================================================================
# Slide 22 · 九九乘法表：下三角遍历范围图
# =====================================================================
def s22_mul99_tri(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 嵌套循环与图案", "九九乘法表：用 j <= i 只遍历左下三角形")

    # 左：5x5 示意矩阵
    add_card(s, 64, 150, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 170, 512, 28, "以 1..5 示意（9×9 同理）：内层只跑到 j = i", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    tri_vals = []
    tri_hl = {}
    for r in range(5):
        row = []
        for c in range(5):
            i, j = r + 1, c + 1
            if j <= i:
                row.append(f"{j}×{i}")
                tri_hl[(r, c)] = "mint" if j == i else "sky"
            else:
                row.append("跳过")
                tri_hl[(r, c)] = "slate"
        tri_vals.append(row)
    add_grid(
        s, 158, 214, tri_vals, cell_size=54, gap=5, highlights=tri_hl,
        row_labels=["i=1", "i=2", "i=3", "i=4", "i=5"],
        col_labels=["j=1", "j=2", "j=3", "j=4", "j=5"],
        font_size=16, label_size=16,
    )

    # 右：三条规律卡
    add_card(s, 656, 150, 560, 412, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 176, 508, "√", "写好九九乘法表只需看清 3 个细节", tone="mint", r=18, num_size=18, title_size=21.5)
    add_bullets(
        s, 682, 232, 508, 224,
        [
            "**控制范围**：第 `i` 行恰好有 `i` 个式子，\n所以内层写 `for (int j = 1; j <= i; j++)`。",
            "**乘数顺序**：小在前大在后，输出 `j*i=j*i`（如 `1*3=3 2*3=6 3*3=9`）。",
            "**零行尾空格**：把空格打在式子**前面**！\n`if (j > 1) cout << ' ';` 永远不会多出末尾空格。",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.38,
    )
    add_rect(s, 682, 474, 508, 66, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=10)
    add_text(
        s, 698, 480, 476, 54,
        "小提示：绿色对角格就是每行最后一个式子 (`j == i`)，\n后面紧接着 `cout << '\\n';` 换行。",
        size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "判题小贴士：很多初学者因行尾多了一个空格拿到 `PE / WA`；学会「**`j > 1` 才在前面打空格**」，受用整个竞赛生涯。",
        tone="sky", size=19.5,
    )
    _ftr(s, 22)


# =====================================================================
# Slide 23 · 例题 3：九九乘法表规范输出
# =====================================================================
def s23_ex_mul99(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 嵌套循环与图案", "例题 3：九九乘法表完整规范输出（无行尾空格）")
    add_code_box(
        s, 64, 150, 720, MUL99_CODE,
        title="mul99.cpp", hl_lines=[5, 7, 9, 10, 11],
        size_px=18.0, line_h_px=27.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=1, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 808,
        top_card=(
            "为什么这 16 行是范本？", "sky",
            [
                "一共执行 `1 + 2 + ... + 9 = 45` 个乘法式子。",
                "`if (j > 1)` 确保式子之间**恰有 1 个空格**，首尾零多余空格。",
                "乘积直接输出 `j * i`，无需临时变量。",
            ], 17.5,
        ),
        bot_card=(
            "前 4 行真实输出预览", "mint",
            "1*1=1\n1*2=2 2*2=4\n1*3=3 2*3=6 3*3=9\n1*4=4 2*4=8 3*4=12 4*4=16",
            "code", 16.0,
        ),
        w=408, top_h=246, gap=18, start_y=150,
    )
    _ftr(s, 23)


# =====================================================================
# Slide 24 · 一维数组：连续编号储物柜可视化图
# =====================================================================
def s24_array_lockers(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 一维数组与内存安全", "一维数组：一整排连续编号的储物柜")

    add_card(s, 64, 150, T.CONTENT_W, 274, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 168, 560, 28, "声明 `int a[6];` 后，内存为你划出连续的 6 个格子：", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 顶部编号 + 中间柜子 + 底部偏移地址
    x0 = 138
    cw, ch, gap = 148, 86, 18
    vals = ["(闲置)", "12", "7", "25", "9", "16"]
    idxs = ["a[0]", "a[1]", "a[2]", "a[3]", "a[4]", "a[5]"]
    addrs = ["+0 B", "+4 B", "+8 B", "+12 B", "+16 B", "+20 B"]
    tones = ["slate", "white", "white", "sky", "white", "white"]
    for i in range(6):
        cx = x0 + i * (cw + gap)
        tn = T.TONES[tones[i]]
        add_text(s, cx, 212, cw, 26, idxs[i], size=18, color=T.PRIMARY_DARK if i == 3 else T.TEXT_MUTED, bold=(i == 3), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_rect(s, cx, 244, cw, ch, fill=tn["fill"], border=tn["strong"] if i == 3 else tn["border"], border_w=2.4 if i == 3 else 1.5, radius=12)
        add_text(s, cx + 4, 248, cw - 8, ch - 8, vals[i], size=22 if i > 0 else 17, color=tn["text"] if i in (0, 3) else T.TEXT, bold=(i == 3), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE if i > 0 else T.F_CN, line_spacing=1.0)
        add_text(s, cx, 338, cw, 24, addrs[i], size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 92, 376, 1096, 32, "每个 `int` 固定占 **4 字节** → 想要 `a[3]` 直接算 `首地址 + 3 × 4 B`，**一步直达 `O(1)`！**", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 下方左右对比
    add_card(s, 64, 444, 560, 124, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 90, 458, 512, 28, "× 笨办法：手写 100 个变量", size=19, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 90, 492, 512, 60, "`int a1, a2, a3, ..., a100;`\n根本没法放进 `for` 循环里批量读写！", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_card(s, 656, 444, 560, 124, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 682, 458, 512, 28, "√ 好办法：一个数组配一个循环", size=19, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 682, 492, 512, 60, "`for (int i = 1; i <= n; i++) cin >> a[i];`\n两行代码轻松读入 `10^{5}` 个数！", size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "核心提醒：`int a[n]` 合法下标是 **`0..n-1`**；若想用到 `a[n]`，容量至少开 `n + 1`（推荐 `Maxn + 5`）。",
        tone="amber", size=19.0,
    )
    _ftr(s, 24)


# =====================================================================
# Slide 25 · 1-indexed vs 0-indexed 下标习惯
# =====================================================================
def s25_index_habit(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 一维数组与内存安全", "下标习惯：竞赛首选 1-indexed，同一数组绝不混用")

    add_card(s, 64, 150, 560, 396, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 174, 512, "√", "推荐主力：1-indexed（从 1 开始）", tone="mint", r=18, num_size=18, title_size=21.5)
    add_array_strip(
        s, 0, 266, ["·", "80", "95", "70", "88"],
        cell_w=82, cell_h=54, gap=12,
        indices=["a[0]", "a[1]", "a[2]", "a[3]", "a[4]"],
        tones=["slate", "mint", "mint", "mint", "mint"],
        size=20, index_size=16, center_in=(88, 512),
    )
    add_bullets(
        s, 88, 344, 512, 180,
        [
            "题面说「第 `i` 个数」就是 **`a[i]`**，不必反复减 1。",
            "访问前一个 `a[i - 1]` 时不易变成负数 `a[-1]`。",
            "遍历统一写：`for (int i = 1; i <= n; i++)`。",
            "配合 `int a[Maxn + 5];`，右侧永远留有安全余量。",
        ],
        size=18, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.34,
    )

    add_card(s, 656, 150, 560, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 680, 174, 512, "C", "特定场景：0-indexed（从 0 开始）", tone="sky", r=18, num_size=17, title_size=21.5)
    add_array_strip(
        s, 0, 266, ["h", "e", "l", "l", "o"],
        cell_w=82, cell_h=54, gap=12,
        indices=["s[0]", "s[1]", "s[2]", "s[3]", "s[4]"],
        tones=["sky", "sky", "sky", "sky", "sky"],
        size=21, index_size=16, center_in=(680, 512),
    )
    add_bullets(
        s, 680, 344, 512, 180,
        [
            "C++ 字符串 `string s` 与 `vector` 天生从 `0` 开始。",
            "遍历统一写：`for (int i = 0; i < n; i++)`。",
            "**切忌**用 `<= n`，否则一定会访问到不存在的 `s[n]`。",
            "一个数组定好起点后，读入、处理、输出保持一致。",
        ],
        size=18, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.34,
    )

    add_callout(
        s, 64, 576, T.CONTENT_W, 74,
        "读入用 `0..n-1`，计算却用 `1..n` 是初学者最隐蔽的 WA 来源。\n"
        "本课程规范：**普通数组默认 `1-indexed`，字符串 `string` 默认 `0-indexed`**。",
        tone="sky", size=19.5,
    )
    _ftr(s, 25)


# =====================================================================
# Slide 26 · 全局数组 vs 局部数组：内存分区对比图
# =====================================================================
def s26_memory_zones(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 一维数组与内存安全", "全局静态数组 vs 局部数组：千万别把大数组开在 main() 里")

    # 左：全局静态区
    add_card(s, 64, 150, 560, 416, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_chip(s, 88, 174, 240, 34, "推荐：写在 main() 外面", tone="mint", size=16.5)
    add_text(s, 342, 174, 258, 34, "静态存储区 (BSS)", size=17, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 内存示意图
    add_rect(s, 88, 224, 512, 134, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=12)
    add_text(s, 108, 236, 472, 28, "容量宽敞（通常 128 MB ~ 512 MB）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(
        s, 0, 294, ["0", "0", "0", "0", "0", "0"],
        cell_w=64, cell_h=44, gap=10,
        tones=["white", "white", "white", "white", "white", "white"],
        size=19, center_in=(108, 472),
    )
    add_text(s, 88, 366, 512, 24, "系统启动时自动全部清零，不用手动写 memset！", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    _mini_strip(s, 88, 404, 512, 86, "#define Maxn 100000\nint a[Maxn + 5]; // 安全、自动清零\nint main() { ... }", tone="mint", size=16.5)
    add_text(s, 88, 504, 512, 46, "√ 可轻松开下 `10^{6}` ~ `10^{7}` 级大数组，稳稳不爆栈", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右：函数栈区
    add_card(s, 656, 150, 560, 416, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_chip(s, 680, 174, 240, 34, "危险：写在 main() 里面", tone="pink", size=16.5)
    add_text(s, 934, 174, 258, 34, "函数栈区 (Stack)", size=17, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 680, 224, 512, 134, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=12)
    add_text(s, 700, 236, 472, 28, "空间狭小（常仅 1 ~ 8 MB，很容易撑爆！）", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(
        s, 0, 294, ["?", "327", "-98", "41", "?", "512"],
        cell_w=64, cell_h=44, gap=10,
        tones=["white", "white", "white", "white", "white", "white"],
        size=16.5, center_in=(700, 472),
    )
    add_text(s, 680, 366, 512, 24, "未初始化时全是上次残留的随机垃圾脏值！", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    _mini_strip(s, 680, 404, 512, 86, "int main()\n{\n    int a[10000000]; // 直接爆栈 RE!\n}", tone="pink", size=16.5)
    add_text(s, 680, 504, 512, 46, "× 一旦超过栈上限（约 `2 × 10^{6}` 个 `int`），直接崩溃 RE", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "算法竞赛黄金习惯：**只要是数组，统统开在 `main()` 外面作为全局静态数组**，又快又大又自动清零。",
        tone="sky", size=19.5,
    )
    _ftr(s, 26)


# =====================================================================
# Slide 27 · Maxn + 5 护城河与下标越界 UB 警示
# =====================================================================
def s27_maxn_guard(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 一维数组与内存安全", "#define Maxn 与 +5 护城河：严防下标越界 UB")

    add_card(s, 64, 148, T.CONTENT_W, 256, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 168, 1096, 30, "数组容量统一写成 `Maxn + 5` 的内存安全布局：", size=19.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 护城河分区条
    zones = [
        (96, 228, 104, 86, "a[0]\n闲置格", "slate"),
        (212, 228, 496, 86, "a[1]  ..  a[Maxn]\n有效数据区（严格按题目上限）", "sky"),
        (720, 228, 228, 86, "a[Maxn+1..+5]\n+5 安全缓冲带", "amber"),
        (960, 228, 224, 86, "越界红区！\n未知内存 (UB / RE)", "pink"),
    ]
    for zx, zy, zw, zh, txt, tone in zones:
        tn = T.TONES[tone]
        add_rect(s, zx, zy, zw, zh, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=12)
        add_text(s, zx + 8, zy + 8, zw - 16, zh - 16, txt, size=17.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_text(
        s, 96, 336, 1088, 48,
        "即使某行代码不小心多碰了一下 `a[n + 1]`，有 **`+5` 缓冲带**兜底也不会立刻篡改隔壁变量；\n"
        "但一旦冲进**红色越界区**（如访问 `a[-1]` 或 `a[1000000]`），就会引发 C++ 最可怕的 **UB（未定义行为）**。",
        size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.40,
    )

    # 下方左右两卡：标准写法 vs UB 三大症状
    add_card(s, 64, 424, 560, 146, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 90, 438, 512, 28, "√ 标准定义骨架（严禁魔法数字）", size=19, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    _mini_strip(s, 90, 474, 512, 74, "#define Maxn 100000   // 改上限只改 1 处\nint a[Maxn + 5];      // 统一预留 +5 缓冲", tone="white", size=16.5)

    add_card(s, 656, 424, 560, 146, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 682, 438, 512, 28, "× 越界 UB 的三大诡异症状", size=19, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_bullets(
        s, 682, 474, 512, 82,
        ["本地运行好好的，一交 OJ 就 **RE / WA**。", "循环变量 `n` 或 `i` 没改却莫名被清零。"],
        size=17.5, bullet_color=T.TONES["pink"]["strong"], space_after=6, line_spacing=1.34,
    )

    add_callout(
        s, 64, 590, T.CONTENT_W, 62,
        "遇到「结果莫名其妙乱跳」，第一秒就检查：**有没有数组开小了？有没有 `a[0]` / `a[-1]` / `a[n+1]` 越界？**",
        tone="sky", size=19,
    )
    _ftr(s, 27)


# =====================================================================
# Slide 28 · 桶计数直觉：用数值当数组下标
# =====================================================================
def s28_bucket_visual(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "桶计数打表：直接把数值当下标，数一数出现了几次")

    add_card(s, 64, 150, T.CONTENT_W, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 170, 1096, 30, "输入 6 个编号 `[3, 1, 3, 2, 3, 1]` → 每读入一个 `x`，就把 `cnt[x]` 号桶加 1：", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 上排输入流
    in_vals = ["3", "1", "3", "2", "3", "1"]
    in_tones = ["mint", "sky", "mint", "violet", "mint", "sky"]
    ix0, icw, igap = 224, 96, 48
    for i, (v, tk) in enumerate(zip(in_vals, in_tones)):
        cx = ix0 + i * (icw + igap)
        add_text(s, cx, 214, icw, 22, f"第 {i + 1} 个", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        _mini_strip(s, cx, 240, icw, 48, f"x = {v}", tone=tk, size=18.5, align=PP_ALIGN.CENTER)

    # 桶数组位置（先画连线箭头，再画桶格）
    bx0, bcw, bgap = 224, 148, 80
    by = 384
    b_targets = {1: bx0 + bcw / 2, 2: bx0 + (bcw + bgap) + bcw / 2, 3: bx0 + 2 * (bcw + bgap) + bcw / 2}
    for i, (v, tk) in enumerate(zip(in_vals, in_tones)):
        sx = ix0 + i * (icw + igap) + icw / 2
        tx = b_targets[int(v)]
        add_arrow(s, sx, 288, tx, by - 28, T.TONES[tk]["strong"], 2.0)

    b_info = [
        ("cnt[1]", "2 次", "sky", 76),
        ("cnt[2]", "1 次", "violet", 42),
        ("cnt[3]", "3 次", "mint", 110),
        ("cnt[4]", "0 次", "slate", 0),
    ]
    for bi, (label, val_txt, tk, bh) in enumerate(b_info):
        cx = bx0 + bi * (bcw + bgap)
        tn = T.TONES[tk]
        # 桶底框
        add_rect(s, cx, by, bcw, 128, fill="#F8FBFF", border=tn["strong"], border_w=2.0, radius=10)
        # 桶内计数柱（count=0 时不画假柱体，保持科学严谨）
        if bh > 0:
            add_rect(s, cx + 14, by + 128 - bh - 6, bcw - 28, bh, fill=tn["border"], border=None, radius=6)
        add_text(s, cx + 8, by + 10, bcw - 16, 28, val_txt, size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx, by - 28, bcw, 24, label, size=17.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    _pill_label(s, bx0 + 2 * (bcw + bgap) + bcw / 2, 534, 160, 32, "最高频：编号 3", tone="mint", size=16)

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "核心要求：**数值范围要够小**（如 `1..100` 或 `1..10^{5}`）才能当桶下标；若数值大到 `10^{9}` 则需后续讲次的离散化或 `map`。",
        tone="amber", size=19,
    )
    _ftr(s, 28)


# =====================================================================
# Slide 29 · 例题 4：桶计数求最高频数 (1/2)
# =====================================================================
def s29_ex_bucket_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "例题 4：桶计数求出现次数最多的编号 (1/2)")
    add_code_box(
        s, 64, 150, 710, BUCKET_P1,
        title="bucket.cpp (1/2)", hl_lines=[2, 4, 12],
        size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=1, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 798,
        top_card=(
            "题意与约束条件", "sky",
            [
                "输入 `n`（`1 <= n <= 10^{5}`）个编号，每个编号满足 `1 <= x <= 100`。",
                "输出出现次数最多的编号和它的次数；若出现平票，输出**编号最小**的那个。",
            ], 17.5,
        ),
        bot_card=(
            "为何只需一行 cnt[x]++？", "mint",
            "全局数组 `cnt[Maxn + 5]` 启动时自动全 `0`。\n每次读到 `x` 不需要保存整个原数组，\n直接给对应编号的桶加 `1` 即可！",
            "tint", 17.5,
        ),
        w=418, top_h=236, gap=18, start_y=150,
    )
    _ftr(s, 29)


# =====================================================================
# Slide 30 · 例题 4：桶计数求最高频数 (2/2)
# =====================================================================
def s30_ex_bucket_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "例题 4：桶计数求出现次数最多的编号 (2/2)")
    add_code_box(
        s, 64, 150, 710, BUCKET_P2,
        title="bucket.cpp (2/2)", hl_lines=[1, 4, 6, 7],
        size_px=18.0, line_h_px=29.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=14, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 798,
        top_card=(
            "平票取小的关键细节", "violet",
            [
                "从 `v = 1` 到 `100` 升序扫描，用**严格大于 `>`** 才更新冠军。",
                "如果误写成 `>=`，平票时会覆盖成较大的编号。",
                "初始化 `bestVal = 1, bestCnt = cnt[1]` 稳妥可靠。",
            ], 17.5,
        ),
        bot_card=(
            "样例与平票测试核验", "mint",
            "样例 1：6 / 3 1 3 2 3 1  →  3 3\n样例 2：4 / 5 2 5 2      →  2 2\n(编号 2 与 5 均 2 次，输出较小者 2)",
            "code", 16.0,
        ),
        w=418, top_h=246, gap=18, start_y=150,
    )
    _ftr(s, 30)


# =====================================================================
# Slide 31 · 数组原地逆序：双下标相向交换过程图
# =====================================================================
def s31_reverse_visual(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "数组原地逆序：左右双下标相向走，遇面就停")

    steps = [
        ("初始 / 第 1 轮", ["10", "20", "30", "40", "50"], ["sky", "white", "white", "white", "pink"], "l=1", "r=5", "互换 a[1] 与 a[5]  →  10 和 50 交换位置", 156, "sky"),
        ("第 2 轮", ["50", "20", "30", "40", "10"], ["mint", "sky", "white", "pink", "mint"], "l=2", "r=4", "互换 a[2] 与 a[4]  →  20 和 40 交换位置", 300, "violet"),
        ("结束 (l == r)", ["50", "40", "30", "20", "10"], ["mint", "mint", "amber", "mint", "mint"], "l=3", "r=3", "l < r 不再成立，停止！中间 30 无需移动", 444, "mint"),
    ]
    for title, vals, tones, ltxt, rtxt, desc, y, acc in steps:
        add_card(s, 64, y, T.CONTENT_W, 126, tone="white", radius=14, accent_left=T.TONES[acc]["strong"])
        add_text(s, 90, y + 18, 176, 32, title, size=19, color=T.TONES[acc]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        _pill_label(s, 178, y + 82, 146, 32, f"{ltxt}  |  {rtxt}", tone=acc, size=16.5)

        add_array_strip(
            s, 304, y + 48, vals,
            cell_w=78, cell_h=50, gap=12,
            indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
            tones=tones, size=20, index_size=16,
        )
        add_text(s, 774, y + 32, 418, 62, desc, size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "原地逆序**不需要开第二个数组**，只用 `swap(a[l], a[r])` 互换 `n / 2` 次；若误把 `l < r` 写成 `i <= n`，会换两次又变回原样！",
        tone="amber", size=19,
    )
    _ftr(s, 31)


# =====================================================================
# Slide 32 · 例题 5：数组原地逆序代码
# =====================================================================
def s32_ex_reverse(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "例题 5：数组原地逆序（双下标模板）")
    add_code_box(
        s, 64, 150, 720, REVERSE_CODE,
        title="reverse.cpp", hl_lines=[11, 12, 14],
        size_px=18.0, line_h_px=27.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=1, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 808,
        top_card=(
            "核心语句拆解", "sky",
            [
                "同时定义左指针 `l = 1` 与右指针 `r = n`，每轮 `l++, r--` 靠拢。",
                "直接调用 `<algorithm>` 里的 **`swap(a[l], a[r])`** 互换。",
                "末尾 `(i == n ? '\\n' : ' ')` 优雅实现**零行尾空格**。",
            ], 17.5,
        ),
        bot_card=(
            "奇偶长度与单元素测试", "mint",
            "n=5: 10 20 30 40 50\n  → 50 40 30 20 10\nn=4: 1 2 3 4 → 4 3 2 1\nn=1: 7 → 7 (0 次交换)",
            "code", 16.0,
        ),
        w=408, top_h=246, gap=18, start_y=150,
    )
    _ftr(s, 32)


# =====================================================================
# Slide 33 · 去重搬运：读写双下标过程图
# =====================================================================
def s33_dedup_visual(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "有序数组原地去重：读指针 i 扫全场，写指针 k 留新值")

    snaps = [
        ("起点初始化", ["2", "2", "5", "5", "5", "8", "9", "9"], ["mint", "white", "white", "white", "white", "white", "white", "white"], "k = 1（已保留 [2]）", 152, "sky"),
        ("i = 2 遇到 2", ["2", "2", "5", "5", "5", "8", "9", "9"], ["mint", "slate", "white", "white", "white", "white", "white", "white"], "a[2] == a[k]，跳过！", 260, "slate"),
        ("i = 3 遇到 5", ["2", "5", "5", "5", "5", "8", "9", "9"], ["mint", "mint", "sky", "white", "white", "white", "white", "white"], "新值！k++ → a[2] = 5", 368, "amber"),
        ("扫描结束", ["2", "5", "8", "9", "5", "8", "9", "9"], ["mint", "mint", "mint", "mint", "slate", "slate", "slate", "slate"], "有效区间 a[1..k]，k = 4", 476, "mint"),
    ]
    for title, vals, tones, note, y, acc in snaps:
        add_card(s, 64, y, T.CONTENT_W, 92, tone="white", radius=13, accent_left=T.TONES[acc]["strong"])
        add_text(s, 88, y + 18, 162, 56, title, size=18.5, color=T.TONES[acc]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.2)
        add_array_strip(
            s, 266, y + 34, vals,
            cell_w=64, cell_h=44, gap=8,
            indices=["1", "2", "3", "4", "5", "6", "7", "8"],
            tones=tones, size=19, index_size=16,
        )
        add_text(s, 864, y + 18, 330, 56, note, size=17.5, color=T.TEXT_SUB, bold=(acc in ("amber", "mint")), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "核心不变量：任意时刻，`a[1..k]` 都是**前 `i` 个元素中不重复的有序结果**，且写指针 `k <= i` 永不覆盖未读数据！",
        tone="sky", size=19,
    )
    _ftr(s, 33)


# =====================================================================
# Slide 34 · 例题 6：有序数组原地去重 (1/2)
# =====================================================================
def s34_ex_dedup_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "例题 6：有序数组原地去重搬运 (1/2)")
    add_code_box(
        s, 64, 150, 710, DEDUP_P1,
        title="dedup.cpp (1/2)", hl_lines=[4, 9, 10],
        size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=1, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 798,
        top_card=(
            "题意与前提条件", "sky",
            [
                "给定一个**已从小到大排好序**的数组（长度 `0 <= n <= 10^{5}`）。",
                "原地去掉重复元素，只输出不重复的那些数，顺序保持不变。",
            ], 17.5,
        ),
        bot_card=(
            "为什么先写 if (n == 0)？", "amber",
            "空数组里一个元素都没有！\n如果不先特判 `return 0;`，\n后面硬把 `k` 设成 `1` 并输出 `a[1]`，\n就会多吐出一个幽灵 `0`！",
            "tint", 17.5,
        ),
        w=418, top_h=232, gap=18, start_y=150,
    )
    _ftr(s, 34)


# =====================================================================
# Slide 35 · 例题 6：有序数组原地去重 (2/2)
# =====================================================================
def s35_ex_dedup_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 数组实战例题", "例题 6：有序数组原地去重搬运 (2/2)")
    add_code_box(
        s, 64, 150, 710, DEDUP_P2,
        title="dedup.cpp (2/2)", hl_lines=[1, 4, 6, 7, 10],
        size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=13, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 798,
        top_card=(
            "逐行核对两句关键代码", "violet",
            [
                "判断与**最后一个已留元素 `a[k]`** 是否不同。",
                "顺序不能反：**先 `k++` 挪出空位，再 `a[k] = a[i]` 写入**。",
                "输出范围是 **`a[1..k]`**，不是 `a[1..n]`！",
            ], 17.5,
        ),
        bot_card=(
            "样例与边界测试核验", "mint",
            "输入：8 / 2 2 5 5 5 8 9 9\n输出：2 5 8 9\n\n全相同：3 / 7 7 7  →  7\n未排序怎么办？后续学 sort() 先排再搬！",
            "code", 16.0,
        ),
        w=418, top_h=246, gap=18, start_y=150,
    )
    _ftr(s, 35)


# =====================================================================
# Slide 36 · 避坑卡 (1/2)：差一错误与大数组爆栈
# =====================================================================
def s36_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 四大常见避坑", "避坑卡 (1/2)：差一错误与局部大数组爆栈 RE")

    _draw_pitfall_card(
        s, 64, 154, T.CONTENT_W, 232,
        "01", "差一错误：`<` 与 `<=` 搞混导致多跑或漏跑一格",
        "1 起步误写成 < n，\n或 0 起步误写成 <= n。",
        "for (int i = 1; i < n; i++)\n    cin >> a[i];\n// 漏读了 a[n]!",
        "for (int i = 1; i <= n; i++)\n    cin >> a[i];\n// 完整读满 n 个",
        "1 起步配 <= n，\n0 起步配 < n，\n代入 n = 1 心算一遍！",
        tone="pink",
    )
    _draw_pitfall_card(
        s, 64, 412, T.CONTENT_W, 232,
        "02", "大数组开在 `main()` 内部：随机脏值 + 爆栈 RE",
        "函数栈仅 1~8 MB，\n且局部变量不会自动清零。",
        "int main()\n{\n    int a[5000000];\n}",
        "#define Maxn 5000000\nint a[Maxn + 5];\nint main() { ... }",
        "见到数组就往外放！\n全局区又大又干净，\n默认全部初始化为 0。",
        tone="amber",
    )
    _ftr(s, 36)


# =====================================================================
# Slide 37 · 避坑卡 (2/2)：极值误设 0 与越界脏数据
# =====================================================================
def s37_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 四大常见避坑", "避坑卡 (2/2)：极值初值误设 0 与下标越界 / 多测污染")

    _draw_pitfall_card(
        s, 64, 154, T.CONTENT_W, 232,
        "03", "求最大值把 `mx` 初值误设为 `0`：全负数直接 WA",
        "误以为所有输入都是正数，\n忘了题面允许负数。",
        "int mx = 0;\nfor (int i = 1; i <= n; i++)\n    mx = max(mx, a[i]);",
        "int mx = a[1];\nfor (int i = 2; i <= n; i++)\n    mx = max(mx, a[i]);",
        "擂主必须来自输入！\n首元素 a[1] 最安全，\n或者用极大极小值。",
        tone="violet",
    )
    _draw_pitfall_card(
        s, 64, 412, T.CONTENT_W, 232,
        "04", "数组越界 UB 与多测忘清零：答案随机乱跳",
        "开小数组或未清理\n上一组测试留下的计数。",
        "int a[1000];\ncin >> a[1000]; // 越界!\n// 多测未清 cnt[]",
        "#define Maxn 1000\nint a[Maxn + 5];\n// 每组只清用过的下标",
        "容量永远加 +5 缓冲，\n多测谁改过就清谁，\n绝不留上一组残留！",
        tone="pink",
    )
    _ftr(s, 37)


# =====================================================================
# Slide 38 · 多测清零的正确姿势
# =====================================================================
def s38_multitest_clean(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 四大常见避坑", "多组测试数据 `while (T--)`：谁改过，用完就清谁")

    add_code_box(
        s, 64, 150, 720, MULTITEST_CODE,
        title="multitest.cpp", hl_lines=[9, 13, 15, 16],
        size_px=17.5, line_h_px=24.0, head_h=34, pad_y=8, start_ln=1, title_size=CB_TIT,
    )
    _draw_side_cards(
        s, 808,
        top_card=(
            "为什么不直接 memset 整表？", "pink",
            [
                "若 `T = 10^{5}` 组且每组 `n = 2`，反复 `memset` 整张 `10^{5}` 表会跑 **`10^{10}` 次直接 TLE**！",
                "按 `a[1..n]` 记录改过的桶，用完只清这 `n` 个位置，总操作数仅 `sum(n)`。",
            ], 17.5,
        ),
        bot_card=(
            "多测三大必查变量", "mint",
            "1. 累加器 `sum`、计数器 `cnt` 是否放进 `while (T--)` 里重设？\n2. 桶数组是否精准清空了本组改过的下标？\n3. 样例只跑 1 组时容易漏测，**自己把样例复制两遍测一次！**",
            "tint", 16.5,
        ),
        w=408, top_h=242, gap=18, start_y=150,
    )
    _ftr(s, 38)


# =====================================================================
# Slide 39 · 循环次数与复杂度直觉初探
# =====================================================================
def s39_perf_preview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 性能与总结", "循环次数直觉：计算机 1 秒约跑 10^{8} 次简单操作")

    add_card(s, 64, 152, T.CONTENT_W, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 1096, 28, "不同循环层数在 OJ 1 秒时限下的表现对比（按数量级对数尺度绘制）：", size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 对数柱状对比（最大宽度 720 对应 10^10）
    bars = [
        ("单层循环 (n = 10^{3})", 216, "10^{3} 次", "瞬时 AC", "mint"),
        ("单层循环 (n = 10^{5})", 360, "10^{5} 次", "瞬时 AC", "mint"),
        ("双层嵌套 (n = 10^{3})", 432, "10^{6} 次", "轻松 AC", "sky"),
        ("双层嵌套 (n = 10^{4})", 576, "10^{8} 次", "擦边危险", "amber"),
        ("双层嵌套 (n = 10^{5})", 720, "10^{10} 次", "必然 TLE!", "pink"),
    ]
    y0 = 228
    # 10^8 警戒虚线（x = 340 + 576 = 916）
    warn_x = 340 + 576
    add_line(s, warn_x, 214, warn_x, 510, T.TONES["pink"]["strong"], 2.2, dash=True)
    add_text(s, warn_x - 86, 512, 172, 26, "1 秒警戒线 10^{8}", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    for idx, (label, bw, ops, verdict, tk) in enumerate(bars):
        ry = y0 + idx * 56
        tn = T.TONES[tk]
        add_text(s, 92, ry, 236, 38, label, size=17.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_rect(s, 340, ry + 4, bw, 30, fill=tn["border"], border=tn["strong"], border_w=1.5, radius=7)
        add_text(s, 354, ry + 4, bw - 20, 30, ops, size=16.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_chip(s, 1084, ry + 3, 108, 32, verdict, tone=tk, size=16)

    add_callout(
        s, 64, 566, T.CONTENT_W, 84,
        "写完嵌套循环先乘一下上限：外层 10^{5} × 内层 10^{5} = **10^{10}**，等一分钟也跑不完！\n"
        "正课 `01` 讲起会系统学习 **大 O 复杂度**，学会一秒判断能不能交双层循环。",
        tone="sky", size=19.5,
    )
    _ftr(s, 39)


# =====================================================================
# Slide 40 · 交题前 5 秒自检表
# =====================================================================
def s40_checklist_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 性能与总结", "交题前 5 秒自检表：把 90% 低级失误挡在评测机外")

    add_table(
        s, 64, 156, T.CONTENT_W, 386,
        headers=["检查维度", "常见错误信号", "5 秒快速核验动作", "对应避坑"],
        rows=[
            ["循环边界", "少算最后一项 / 多跑一次越界", "1 起步核 `<= n`，0 起步核 `< n`", "坑 01"],
            ["变量初值", "全负数输出 0 / 结果随机", "`sum = cnt = 0`，`mx = mn = a[1]`", "坑 03"],
            ["数组位置与大小", "大样例直接 RE / 数值乱跳", "移出 `main()`，写成 `a[Maxn + 5]`", "坑 02 / 04"],
            ["输出格式", "PE / WA（多空格或忘换行）", "行尾用 `j > 1` 前置空格或三目", "例题 3 / 5"],
            ["多测与超时", "单测对、多测 WA 或 TLE", "只清用过的桶，乘一下总步数 `<= 10^{8}`", "坑 04"],
        ],
        col_widths=[200, 316, 466, 170],
        header_size=19, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "amber", None, "sky", "mint"],
    )

    add_callout(
        s, 64, 574, T.CONTENT_W, 72,
        "编译习惯：平时本地用 **`g++ -std=c++17 -O2 -Wall -Wextra`** 编译，编译器会提前揪出未初始化和 `=` 误写！",
        tone="mint", size=19,
    )
    _ftr(s, 40)


# =====================================================================
# Slide 41 · 本讲知识点通关清单
# =====================================================================
def s41_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 性能与总结", "Pre-03 知识点通关清单：四大核心模块一览")

    items = [
        ("√", "三大循环与控制流", "熟记 `for` 闭环、`while` 先判与 `do-while` 先做；\n分清 `break` 退出与 `continue` 跳轮，远离死循环。", "sky", 64, 154),
        ("√", "累加 · 计数 · 极值", "`sum` 防爆用 `ll`；`cnt` 区分 `>` 与 `>=`；极值 `mx / mn` 用 `a[1]` 初始化，绝不偷懒写 `0`。", "violet", 656, 154),
        ("√", "嵌套循环与图案规律", "外层控行、内层控列，配对枚举用 `j = i + 1`；对称菱形拆上下两半，乘法表用 `j <= i` 且零行尾空格。", "amber", 64, 348),
        ("√", "一维数组与内存安全", "默认 `1-indexed`；数组一律放全局静态区并开 `Maxn + 5`；掌握桶计数、双下标原地逆序与去重搬运。", "mint", 656, 348),
    ]
    for sym, tit, body, tone, x, y in items:
        add_card(s, x, y, 560, 170, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(s, x + 26, y + 24, 508, sym, tit, tone=tone, r=19, num_size=18, title_size=22.5)
        add_text(s, x + 78, y + 24 + rh + 10, 456, 82, body, size=18.5, color=T.TEXT_SUB, line_spacing=1.44)

    add_callout(
        s, 64, 548, T.CONTENT_W, 96,
        "通关挑战：合上课件，用 15 分钟独立默写出「桶计数 + 原地逆序 + 星号菱形」三个完整程序。\n"
        "能一次编译 0 警告并跑通全负数 / `n = 1` / 平票边界，你就真正拿下 `Pre-03` 了！",
        tone="sky", size=19.5,
    )
    _ftr(s, 41)


# =====================================================================
# Slide 42 · 下讲预告：衔接 Pre-04
# =====================================================================
def s42_next_pre04(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 性能与总结", "下讲预告：Pre-04 函数封装、作用域与递归初体验")

    # 顶部进度条（先画连线后画节点）
    add_card(s, 64, 154, T.CONTENT_W, 134, tone="white", radius=16)
    add_text(s, 92, 168, 420, 26, "Stage 0 先导篇学习路线", size=18, color=T.TEXT_MUTED, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_arrow(s, 326, 236, 368, 236, T.PRIMARY_LIGHT, 2.4)
    add_arrow(s, 588, 236, 630, 236, T.PRIMARY_LIGHT, 2.4)
    add_arrow(s, 850, 236, 892, 236, T.PRIMARY, 2.8)
    add_flow_node(s, 106, 206, 220, 60, "Pre-01", "输入输出与类型", tone="slate", title_size=17, sub_size=16)
    add_flow_node(s, 368, 206, 220, 60, "Pre-02", "分支与逻辑判断", tone="slate", title_size=17, sub_size=16)
    add_flow_node(s, 630, 206, 220, 60, "Pre-03 √ 本讲", "循环与一维数组", tone="mint", title_size=17, sub_size=16)
    add_flow_node(s, 892, 206, 282, 60, "Pre-04 下一讲", "函数 · 作用域 · 递归", tone="sky", title_size=17, sub_size=16)

    # 下方三大剧透卡
    previews = [
        ("01", "把重复逻辑包成函数", "告别把所有代码塞进 `main()`！学会参数传递、返回值与 `void`，让程序像搭积木一样清晰。", "sky", 64),
        ("02", "看清变量作用域", "彻底分清全局变量与局部变量谁看得见谁、为什么同名变量会「遮蔽」外层值。", "violet", 456),
        ("03", "递归初体验", "当一个函数「自己调用自己」，配好终止条件就能优雅解决阶乘、斐波那契与汉诺塔！", "amber", 848),
    ]
    for num, tit, body, tone, x in previews:
        add_card(s, x, 314, 368, 224, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 338, 324, num, tit, tone=tone, r=18, num_size=17, title_size=21)
        add_text(s, x + 22, 392, 324, 124, body, size=18.5, color=T.TEXT_SUB, line_spacing=1.46)

    add_callout(
        s, 64, 566, T.CONTENT_W, 80,
        "课前小思考：如果把「打印菱形第 `i` 行」单独写成函数 `printRow(int space, int star)`，\n"
        "主函数会变得多简洁？带着这个问题进入 **`Pre-04`** 吧！",
        tone="sky", size=19.5,
    )
    _ftr(s, 42)


BUILDERS = [
    s01_cover,
    s02_roadmap,
    s03_why_loop,
    s04_for_cycle,
    s05_for_trace,
    s06_while_dowhile,
    s07_loop_table,
    s08_break_continue_diag,
    s09_break_continue_code,
    s10_infinite_loops,
    s11_trio_overview,
    s12_sum_overflow,
    s13_counter_pattern,
    s14_minmax_trap,
    s15_ex_stats_1,
    s16_ex_stats_2,
    s17_nested_grid,
    s18_nested_pairs,
    s19_diamond_derive,
    s20_ex_diamond_1,
    s21_ex_diamond_2,
    s22_mul99_tri,
    s23_ex_mul99,
    s24_array_lockers,
    s25_index_habit,
    s26_memory_zones,
    s27_maxn_guard,
    s28_bucket_visual,
    s29_ex_bucket_1,
    s30_ex_bucket_2,
    s31_reverse_visual,
    s32_ex_reverse,
    s33_dedup_visual,
    s34_ex_dedup_1,
    s35_ex_dedup_2,
    s36_pitfalls_1,
    s37_pitfalls_2,
    s38_multitest_clean,
    s39_perf_preview,
    s40_checklist_table,
    s41_summary,
    s42_next_pre04,
]


def build():
    assert len(BUILDERS) == TOTAL, f"Expected {TOTAL} slides, got {len(BUILDERS)}"
    prs = new_deck()
    for fn in BUILDERS:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved {len(prs.slides)} slides to {OUT_PATH}")


if __name__ == "__main__":
    build()
