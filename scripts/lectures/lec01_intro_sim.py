"""生成第 1 讲 PPTX：算法入门、复杂度与模拟（CinnamoFan 天空浅蓝白主题，36 页大字教室投影版）."""

import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from ppt_kit import theme as T
from ppt_kit.components import (
    _set_line_spacing,
    _set_run_font,
    _set_space_after,
    add_arrow,
    add_badge_num,
    add_badge_title_row,
    add_blank_slide,
    add_callout,
    add_card,
    add_chip,
    add_circle,
    add_code_box,
    add_flow_node,
    add_footer,
    add_grid,
    add_header,
    add_mixed_runs,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 36
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 01 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "01-算法入门、复杂度与模拟.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# 教室投影统一字号快捷参数
HDR_KICK = 18
HDR_TIT = 38
FTR_SZ = 15
CB_HEAD = 36
CB_PAD = 12
CB_TIT = 16

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循个人模板风格：Allman 花括号、单语句不加括号、4 空格缩进、函数间不空行
# =====================================================================
SKELETON_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, a[Maxn + 5];   // 全局变量自动清零",
    "int main()",
    "{",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    cout << a[1] << '\\n';",
    "    return 0;",
    "}",
]

SLOW_SUM_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll n, sum = 0;",
    "    cin >> n;",
    "    for (ll i = 1; i <= n; i++)",
    "        sum += i;",
    "    cout << sum << '\\n';",
    "    return 0;",
    "}",
]

FAST_SUM_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll n;",
    "    cin >> n;",
    "    ll sum = n * (n + 1) / 2;",
    "    cout << sum << '\\n';",
    "    return 0;",
    "}",
]

FAST_IO_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, x;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> x;",
    "        cout << x << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

MULTI_TEST_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int cnt[Maxn + 5];",
    "int main()",
    "{",
    "    int T;",
    "    cin >> T;",
    "    while (T--)",
    "    {",
    "        int n, x;",
    "        cin >> n;",
    "        for (int i = 1; i <= n; i++)",
    "            cnt[i] = 0;   // 仅清用到的范围",
    "        for (int i = 1; i <= n; i++)",
    "        {",
    "            cin >> x;",
    "            cnt[x]++;",
    "        }",
    "        cout << cnt[1] << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

SAFE_MOD_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int n, pos, step;",
    "    cin >> n >> pos >> step;",
    "    int back = (pos - step % n + n) % n;",
    "    int fwd = (pos + step) % n;",
    "    cout << back << ' ' << fwd << '\\n';",
    "    return 0;",
    "}",
]

P1563_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int face[Maxn + 5];",
    "string name[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 0; i < n; i++)",
    "        cin >> face[i] >> name[i];",
    "    int pos = 0;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int dir, step;",
    "        cin >> dir >> step;",
    "        if (face[pos] == dir)",
    "            pos = (pos - step % n + n) % n;",
    "        else",
    "            pos = (pos + step) % n;",
    "    }",
    "    cout << name[pos] << '\\n';",
    "    return 0;",
    "}",
]

P2670_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "int n, m;",
    "char g[Maxn + 5][Maxn + 5];",
    "int dx[8] = {-1, -1, -1, 0, 0, 1, 1, 1};",
    "int dy[8] = {-1, 0, 1, -1, 1, -1, 0, 1};",
    "int countMine(int x, int y)",
    "{",
    "    int cnt = 0;",
    "    for (int k = 0; k < 8; k++)",
    "        if (g[x + dx[k]][y + dy[k]] == '*')",
    "            cnt++;",
    "    return cnt;",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> g[i][j];",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        for (int j = 1; j <= m; j++)",
    "            if (g[i][j] == '*')",
    "                cout << '*';",
    "            else",
    "                cout << countMine(i, j);",
    "        cout << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

TURN_DIR_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int dx[4] = {-1, 0, 1, 0};  // 0上 1右 2下 3左",
    "int dy[4] = {0, 1, 0, -1};",
    "int main()",
    "{",
    "    int x = 0, y = 0, dir = 0;  // 初始朝上",
    "    string ops;",
    "    cin >> ops;",
    "    for (char c : ops)",
    "        if (c == 'R')",
    "            dir = (dir + 1) % 4;",
    "        else if (c == 'L')",
    "            dir = (dir + 3) % 4;",
    "        else",
    "            x += dx[dir], y += dy[dir];",
    "    cout << x << ' ' << y << '\\n';",
    "    return 0;",
    "}",
]

TIME_SIM_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int h, m, add;",
    "    cin >> h >> m >> add;",
    "    while (add--)",
    "    {",
    "        m++;",
    "        if (m == 60)",
    "        {",
    "            m = 0;",
    "            h++;",
    "            if (h == 24)",
    "                h = 0;",
    "        }",
    "    }",
    "    cout << h << ' ' << m << '\\n';",
    "    return 0;",
    "}",
]


def _bullets(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    items,
    size: float = 20,
    color: str = T.TEXT,
    bullet_color: str = T.PRIMARY,
    space_after: float = 10,
    line_spacing: float = 1.42,
):
    """零 Tab 跳动列表：使用普通空格 + 悬挂缩进，macOS PowerPoint 与 LibreOffice 渲染一致."""
    tb = slide.shapes.add_textbox(T.px(x), T.px(y), T.px(w), T.px(h))
    tf = tb.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = True
    tf.margin_left = T.px(0)
    tf.margin_right = T.px(0)
    tf.margin_top = T.px(0)
    tf.margin_bottom = T.px(0)
    mar_l_px = size * 0.78
    first_para = True
    for item in items:
        sublines = item.split("\n")
        for s_idx, sub in enumerate(sublines):
            p = tf.paragraphs[0] if first_para else tf.add_paragraph()
            first_para = False
            p.alignment = PP_ALIGN.LEFT
            _set_line_spacing(p, line_spacing)
            is_last_sub = s_idx == len(sublines) - 1
            _set_space_after(p, space_after if is_last_sub else max(2.0, space_after * 0.25))
            pPr = p._p.get_or_add_pPr()
            for old_tl in pPr.findall(qn("a:tabLst")):
                pPr.remove(old_tl)
            if s_idx == 0:
                pPr.set("marL", str(int(round(mar_l_px * T.EMU_PER_PX))))
                pPr.set("indent", str(int(round(-mar_l_px * T.EMU_PER_PX))))
                rb = p.add_run()
                rb.text = "• "
                _set_run_font(rb, T.F_CODE, size, bullet_color, bold=True)
            else:
                pPr.set("marL", str(int(round(mar_l_px * T.EMU_PER_PX))))
                pPr.set("indent", "0")
            add_mixed_runs(p, sub, size_px=size, color=color, bold=False)
    return tb


def _draw_ring(
    slide,
    cx: float,
    cy: float,
    radius: float,
    labels,
    active_idx=0,
    arrow_note=None,
    node_tones=None,
    node_r: float = 46,
    label_size: float = 16.5,
    note_size: float = 16,
):
    """画一个 4 节点环形示意图（先画环线，再画前景节点确保正确 z-order）."""
    add_circle(slide, cx, cy, radius, fill=None, border=T.PRIMARY_LIGHT, border_w=2.8)
    if arrow_note:
        add_text(
            slide, cx - 80, cy - 34, 160, 68, arrow_note,
            size=note_size, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            line_spacing=1.32,
        )
    angles = [90, 0, -90, 180]  # 屏幕坐标系：0 在下、逆时针 1 右、2 上、3 左
    for i, (ang, txt) in enumerate(zip(angles, labels)):
        rad = math.radians(ang)
        nx = cx + radius * math.cos(rad)
        ny = cy + radius * math.sin(rad)
        if node_tones and node_tones[i]:
            tn = T.TONES[node_tones[i]]
            fill_c, bord_c, txt_c, bw, is_b = tn["fill"], tn["strong"], tn["text"], 2.8, True
        elif i == active_idx:
            fill_c, bord_c, txt_c, bw, is_b = "#EBF4FF", T.PRIMARY, T.PRIMARY_DARK, 2.8, True
        else:
            fill_c, bord_c, txt_c, bw, is_b = T.WHITE, T.CARD_BORDER, T.TEXT, 1.8, False
        rr = node_r + (2 if i == active_idx else 0)
        add_circle(slide, nx, ny, rr, fill=fill_c, border=bord_c, border_w=bw)
        add_text(
            slide, nx - rr + 4, ny - rr + 12, 2 * rr - 8, 2 * rr - 24, txt,
            size=label_size, color=txt_c, bold=is_b,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24,
        )


def _draw_arrow_grid(
    slide,
    x0: float,
    y0: float,
    dirs,
    cell_size: float = 48,
    gap: float = 5,
    tone: str = "mint",
    arrow_len: float = 20.0,
    width_px: float = 2.4,
):
    """用矢量 add_arrow 绘制 3x3 方向网，保证全部 4/8 个方向长度、线宽、箭头 100% 一致."""
    highlights = {(1, 1): "sky"}
    for dr, dc in dirs:
        highlights[(1 + dr, 1 + dc)] = tone
    add_grid(
        slide, x0, y0,
        [["", "", ""], ["", "中", ""], ["", "", ""]],
        cell_size=cell_size, gap=gap,
        highlights=highlights, font_size=19,
    )
    half = arrow_len / 2.0
    col = T.TONES[tone]["text"]
    for dr, dc in dirs:
        r = 1 + dr
        c = 1 + dc
        cx = x0 + c * (cell_size + gap) + cell_size / 2.0
        cy = y0 + r * (cell_size + gap) + cell_size / 2.0
        norm = math.hypot(dc, dr)
        ux, uy = dc / norm, dr / norm
        add_arrow(
            slide,
            cx - ux * half, cy - uy * half,
            cx + ux * half, cy + uy * half,
            col, width_px,
        )


def _draw_hdr(slide, kicker: str, title: str):
    add_header(slide, kicker, title, kicker_size=HDR_KICK, title_size=HDR_TIT)


def _draw_ftr(slide, page_no: int):
    add_footer(slide, page_no, TOTAL, LABEL, size=FTR_SZ)


def _mini_code_strip(slide, x, y, w, h, text, tone="white", size=18):
    """卡片内部单行代码条（无标题栏，高对比、大字号、零 CJK-in-Menlo）."""
    tn = T.TONES[tone]
    shp = add_rect(
        slide, x, y, w, h,
        fill=tn["fill"], border=tn["border"], border_w=1.4, radius=9,
    )
    add_text(
        slide, x + 14, y + 2, w - 28, h - 4, text,
        size=size, color=tn["text"], bold=False,
        valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, code_color=tn["text"],
    )
    return shp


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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 01 讲", tone="sky", size=17)

    add_text(
        s, 72, 206, 650, 144,
        "算法入门、复杂度\n与模拟",
        size=54, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 370, 630, 36,
        "Algorithm Basics, Complexity & Simulation",
        size=21, color=T.PRIMARY, bold=False, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 422, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 636, 72,
        "学会看数据范围选算法，稳稳写出零出错的模拟程序。\n大字清朗、步步拆解，零基础也能一眼读懂。",
        size=21, color=T.TEXT_SUB, line_spacing=1.52,
    )

    add_chip(s, 72, 546, 174, 42, "10^{8} 时间规则", tone="sky", size=17)
    add_chip(s, 260, 546, 174, 42, "环形安全取模", tone="mint", size=17)
    add_chip(s, 448, 546, 174, 42, "方向数组网格", tone="violet", size=17)

    add_text(
        s, 72, 640, 640, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )

    # 右侧主题模型预览卡
    add_card(s, 742, 136, 470, 456, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(
        s, 774, 162, 406, 32, "本讲核心模型预览",
        size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 箭头先画、节点后画
    add_arrow(s, 894, 245, 916, 245, T.PRIMARY, 2.4)
    add_arrow(s, 1038, 245, 1060, 245, T.PRIMARY, 2.4)
    add_flow_node(s, 772, 210, 120, 70, "输入", "数据范围", tone="sky", title_size=19, sub_size=16)
    add_flow_node(s, 917, 210, 120, 70, "算法", "估算步数", tone="violet", title_size=19, sub_size=16)
    add_flow_node(s, 1062, 210, 120, 70, "输出", "稳过 AC", tone="mint", title_size=19, sub_size=16)

    add_text(
        s, 774, 306, 406, 28, "二维网格 + 8 方向扫描",
        size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_grid(
        s, 884, 344,
        [["*", "1", "0"], ["2", "2", "1"], ["1", "*", "1"]],
        cell_size=58, gap=6,
        highlights={(0, 0): "pink", (1, 1): "sky", (2, 1): "pink"},
        font_size=22,
    )
    add_chip(s, 788, 536, 378, 38, "配套洛谷经典：P1563 & P2670", tone="amber", size=16.5)


# =====================================================================
# Slide 02 · 本讲学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "认识算法与 OJ 评测", "理解标准程序骨架、隐藏测试点，\n熟记 AC / WA / TLE / MLE / RE 排查。", "sky", 64, 152),
        ("02", "估算时间与空间复杂度", "掌握大 O 记号与 10^{8} 黄金法则，\n会算内存上限、防爆 int 与多测清零。", "violet", 656, 152),
        ("03", "环形编号与安全取模", "处理圆桌、转圈类移动问题，\n用万能公式避开 C++ 负数取模坑。", "mint", 64, 348),
        ("04", "二维网格与方向数组", "掌握 `g[i][j]` 坐标系与 `dx / dy`，\n还能举一反三做转向与时间进位模拟。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 170, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 26, 508, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_text(
            s, x + 78, y + 26 + rh + 12, 456, 76, desc,
            size=20.5, color=T.TEXT_SUB, line_spacing=1.46,
        )

    add_callout(
        s, 64, 548, T.CONTENT_W, 96,
        "两道配套实战例题：洛谷 P1563《玩具谜题》（环形模拟）  +  P2670《扫雷游戏》（网格模拟）\n"
        "目标：从零看懂题面、选对复杂度，亲手写出零 Bug 的 C++17 代码。",
        tone="sky", size=20,
    )
    _draw_ftr(s, 2)


# =====================================================================
# Slide 03 · 什么是算法？生活直觉与五大特征
# =====================================================================
def slide_03_algo_features(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "02 · 认识算法", "什么是算法？生活直觉与五大特征")

    add_callout(
        s, 64, 148, T.CONTENT_W, 66,
        "生活直觉：算法就像一份「绝对精确的菜谱」—— 给定食材，按步骤做完必出结果。",
        tone="sky", size=20.5,
    )

    feats = [
        ("01", "有穷性", "必须在**有限步内**停下来，绝不能变成死循环。", "sky", 64, 240),
        ("02", "确定性", "每一步指令**唯一清晰**，不能写「适量」「看着办」。", "violet", 458, 240),
        ("03", "可行性", "每一步都能在电脑里用**基本运算**实际执行完成。", "mint", 852, 240),
        ("04", "输入", "有 **0 个或多个**外部输入（例如题目给出的 `n`）。", "amber", 64, 424),
        ("05", "输出", "至少产生 **1 个**明确输出（必须严格按题目格式）。", "pink", 458, 424),
    ]
    for num, title, desc, tone, x, y in feats:
        add_card(s, x, y, 364, 160, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 24, y + 24, 316, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_text(
            s, x + 26, y + 24 + rh + 12, 312, 74, desc,
            size=20, color=T.TEXT_SUB, line_spacing=1.44,
        )

    add_card(s, 852, 424, 364, 160, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 876, 448, 316, 36, "经典公式",
        size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s, 876, 496, 316, 68, "程序 = 数据结构 + 算法\n怎么存数据 + 怎么算答案",
        size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45,
    )

    add_text(
        s, 64, 610, T.CONTENT_W, 34,
        "写代码前先用大白话把「步骤」理清，保证有限步、无歧义，再动手翻译成 C++17。",
        size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _draw_ftr(s, 3)


# =====================================================================
# Slide 04 · C++17 竞赛标准程序骨架
# =====================================================================
def slide_04_cpp_skeleton(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "02 · 程序骨架", "C++17 竞赛标准模板：每行都在帮你避坑")

    add_code_box(
        s, 64, 152, 680, SKELETON_CODE,
        title="template.cpp", hl_lines=[1, 2, 5, 11],
        size_px=18.5, line_h_px=29.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )

    add_card(s, 772, 152, 444, 376, title="逐行看懂这 4 个习惯", tone="white", accent_top=T.PRIMARY, title_size=23)
    _bullets(
        s, 796, 212, 396, 300,
        [
            "**第 1 行万能头**：一次引入常用库，比赛省时不易漏。",
            "**第 2 行 `#define Maxn`**：统一上限，开数组写 `[Maxn + 5]` 防越界。",
            "**第 5 行放全局**：**自动清零**，且走静态区绝不爆栈！",
            "**第 11 行用 `'\\n'`**：比 `endl` 少刷新缓冲区，速度更快。",
        ],
        size=19.5, space_after=14, line_spacing=1.40,
    )

    add_card(s, 772, 544, 444, 108, title="新手起手口诀", tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"], title_size=21)
    add_text(
        s, 798, 592, 394, 44,
        "每道题先抄骨架，再改 `Maxn` 和主逻辑！",
        size=18.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 604, 680, 48,
        "注：若本机 macOS 无 `bits/stdc++.h`，可改写具体头文件或自建 shim。",
        tone="slate", size=16.5, bold=False,
    )
    _draw_ftr(s, 4)


# =====================================================================
# Slide 05 · OJ 评测机制
# =====================================================================
def slide_05_oj_mechanism(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "02 · 评测机制", "OJ 怎么判题？编译、隐藏测试点与标准 I/O")

    # 箭头先画
    add_arrow(s, 314, 210, 358, 210, T.PRIMARY, 2.8)
    add_arrow(s, 618, 210, 662, 210, T.PRIMARY, 2.8)
    add_arrow(s, 922, 210, 966, 210, T.PRIMARY, 2.8)

    add_flow_node(s, 64, 160, 248, 100, "1. 提交源码", "粘贴 C++17 代码", tone="sky", title_size=22, sub_size=17)
    add_flow_node(s, 362, 160, 254, 100, "2. 编译程序", "报错则直接 CE", tone="violet", title_size=22, sub_size=17)
    add_flow_node(s, 666, 160, 254, 100, "3. 隐藏测试点", "多组输入逐个运行", tone="amber", title_size=22, sub_size=17)
    add_flow_node(s, 970, 160, 246, 100, "4. 逐字符比对", "全过才算 AC！", tone="mint", title_size=22, sub_size=17)

    # 左下：隐藏测试点
    add_card(s, 64, 294, 560, 344, title="什么是「多组隐藏测试点」？", tone="white", accent_top=T.TONES["amber"]["strong"], title_size=23)
    _bullets(
        s, 90, 354, 508, 256,
        [
            "题面样例**只是 1~2 组小数据**，用来帮你理解题意。",
            "后台通常有 **10~20 组**你看不到的测试数据。",
            "专门卡：**极小边界**（`n=1`）、**满数据**与特殊情况。",
            "样例过 ≠ 一定 AC，写完必须自己想极端数据！",
        ],
        size=20.5, space_after=16, line_spacing=1.42,
    )

    # 右下：标准 I/O 铁律
    add_card(s, 656, 294, 560, 344, title="标准 I/O 铁律：绝不输出提示文字！", tone="white", accent_top=T.TONES["pink"]["strong"], title_size=23)
    add_text(s, 682, 356, 508, 30, "错误写法（会直接判 WA！）：", size=19, color=T.TONES["pink"]["text"], bold=True)
    _mini_code_strip(s, 682, 392, 508, 48, 'cout << "请输入 n: ";', tone="pink", size=18.5)
    add_text(s, 682, 464, 508, 30, "正确写法（只输出题目要求的答案）：", size=19, color=T.TONES["mint"]["text"], bold=True)
    _mini_code_strip(s, 682, 500, 508, 48, "cout << ans << '\\n';", tone="mint", size=18.5)
    add_text(
        s, 682, 566, 508, 48,
        "OJ 是机器人按字符比对输出，多一个字都会错。",
        size=19.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE,
    )
    _draw_ftr(s, 5)


# =====================================================================
# Slide 06 · 常见评测结果 (1/2)：AC / WA / TLE
# =====================================================================
def slide_06_verdicts_1(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "02 · 评测结果 (1/2)", "高频评测结果：AC / WA / TLE 含义与排查")

    add_table(
        s, 64, 156, T.CONTENT_W, 250,
        ["缩写", "英文全称", "中文含义", "核心判断标准"],
        [
            ["AC", "Accepted", "答案正确", "所有测试点均在时限与内存内通过"],
            ["WA", "Wrong Answer", "答案错误", "输出内容或格式与标准答案不一致"],
            ["TLE", "Time Limit Exceeded", "运行超时", "运行时间超过题面限制（常见 1 秒）"],
        ],
        col_widths=[120, 310, 190, 532],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "pink", "amber"],
        col_code=[True, False, False, False],
    )

    cards = [
        ("AC", "通过后三步复盘", "1. 看一眼耗时与内存\n2. 想想有没有更简写法\n3. 记下本题核心套路", "mint", 64),
        ("WA", "三步快速排查", "1. 查读题和输出格式\n2. 查 `n=1` 等边界\n3. 查 `int` 是否溢出", "pink", 458),
        ("TLE", "三步快速排查", "1. 是否写了死循环？\n2. 复杂度超 `10^{8}` 吗？\n3. 是否用了 `endl`？", "amber", 852),
    ]
    for code, tit, desc, tone, x in cards:
        add_card(s, x, 434, 364, 210, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 22, 456, 320, code, tit,
            tone=tone, r=21, num_size=16, title_size=22,
        )
        add_text(
            s, x + 26, 456 + rh + 14, 312, 108, desc,
            size=20, color=T.TEXT_SUB, line_spacing=1.45,
        )
    _draw_ftr(s, 6)


# =====================================================================
# Slide 07 · 常见评测结果 (2/2)：MLE / RE / CE / PE + 排查指南
# =====================================================================
def slide_07_verdicts_2(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "02 · 评测结果 (2/2)", "其他评测结果：MLE / RE / CE / PE 与排查")

    add_table(
        s, 64, 148, T.CONTENT_W, 240,
        ["缩写", "英文全称", "中文含义", "最常见原因"],
        [
            ["MLE", "Memory Limit Exceeded", "内存超限", "数组开太大，或递归太深撑爆内存"],
            ["RE", "Runtime Error", "运行错误", "数组越界、除以 0、栈溢出"],
            ["CE", "Compile Error", "编译错误", "语法写错：漏分号、少括号、拼错变量名"],
            ["PE", "Presentation Error", "格式错误", "数字全对，但多/少了空格或换行"],
        ],
        col_widths=[120, 310, 175, 547],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["violet", "pink", "slate", "sky"],
        col_code=[True, False, False, False],
    )

    add_text(s, 64, 404, 650, 30, "新手最常踩的 3 种 RE 触发反例：", size=21, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 64, 440, 640,
        [
            "int a[10];",
            "cout << a[100] << '\\n';   // 1. 下标越界！",
            "int x = 10 / 0;           // 2. 除以 0！",
            "void f() { f(); }         // 3. 无限递归爆栈！",
        ],
        title="re_bad.cpp", hl_lines=[2, 3, 4],
        size_px=18.0, line_h_px=32.0, head_h=CB_HEAD, pad_y=14, title_size=CB_TIT, h=206,
    )

    add_card(s, 728, 404, 488, 242, title="CE / RE / MLE / PE 排查清单", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=22)
    _bullets(
        s, 754, 456, 440, 178,
        [
            "**CE**：只看编译器报的**第一条**错误行号（常漏 `;`）。",
            "**RE**：查数组大小、负数下标 `[-1]` 与除数 `0`。",
            "**MLE**：算 `n × 字节`；大数组放全局静态区。",
            "**PE**：逐字核对行末空格、空行与大小写。",
        ],
        size=18.5, space_after=10, line_spacing=1.34,
    )
    _draw_ftr(s, 7)


# =====================================================================
# Slide 08 · 为什么要学时间复杂度？
# =====================================================================
def slide_08_why_complexity(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 时间复杂度", "为什么要学复杂度？慢写法和快写法差十亿倍")

    add_callout(
        s, 64, 146, T.CONTENT_W, 56,
        "问题：求 `1 + 2 + 3 + ... + n`，其中 `n = 10^{9}`（10 亿），时间限制 `1 秒`。",
        tone="sky", size=20.5,
    )

    add_card(s, 64, 218, 562, 434, title="写法一：循环相加  ·  O(n)  TLE", tone="white", accent_top=T.TONES["pink"]["strong"], title_size=22.5)
    add_code_box(
        s, 82, 270, 526, SLOW_SUM_CODE,
        title="slow.cpp", hl_lines=[8, 9],
        size_px=18.0, line_h_px=24.0, head_h=34, pad_y=8, title_size=CB_TIT, h=332,
    )
    _mini_code_strip(s, 82, 610, 526, 34, "n = 10^{9} 时循环 10 亿次 → 必然 TLE!", tone="pink", size=17)

    add_card(s, 654, 218, 562, 434, title="写法二：求和公式  ·  O(1)  AC", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22.5)
    add_code_box(
        s, 672, 270, 526, FAST_SUM_CODE,
        title="fast.cpp", hl_lines=[8],
        size_px=18.0, line_h_px=24.0, head_h=34, pad_y=8, title_size=CB_TIT, h=332,
    )
    _mini_code_strip(s, 672, 610, 526, 34, "只需 3 次运算 (乘/加/除) → 0.001 秒 AC!", tone="mint", size=17)
    _draw_ftr(s, 8)


# =====================================================================
# Slide 09 · 如何算时间复杂度 (1/2)：顺序与嵌套循环
# =====================================================================
def slide_09_calc_complexity_1(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 计算复杂度 (1/2)", "看循环结构算复杂度：顺序、单循环与嵌套")

    rows = [
        (
            "01", "单循环（顺序累加）", "O(n)", "sky",
            [
                "for (int i = 1; i <= n; i++)",
                "    sum += a[i];",
            ],
            "循环体执行 **n 次**，每次做常数次运算。\n连续写两个单循环仍是 `O(n + n) = O(n)`。",
            152,
        ),
        (
            "02", "独立二重嵌套循环", "O(nm)", "violet",
            [
                "for (int i = 1; i <= n; i++)",
                "    for (int j = 1; j <= m; j++)",
                "        cin >> g[i][j];",
            ],
            "外层 **n 次** × 内层 **m 次**，相互独立。\n当 `n = m` 时就是 `O(n^{2})`。",
            314,
        ),
        (
            "03", "依赖二重嵌套循环", "O(n^{2})", "amber",
            [
                "for (int i = 1; i <= n; i++)",
                "    for (int j = i; j <= n; j++)",
                "        cnt++;",
            ],
            "总次数 = `n + (n-1) + ... + 1 = n(n+1)/2`。\n去掉系数 1/2 和低次项，依然是 **`O(n^{2})`**！",
            496,
        ),
    ]
    for num, tit, bigo, tone, code_lines, desc, y in rows:
        bh = 142 if len(code_lines) == 2 else 160
        add_card(s, 64, y, T.CONTENT_W, bh, tone="white", radius=15, accent_left=T.TONES[tone]["strong"])
        add_code_box(
            s, 88, y + 18, 520, code_lines,
            title=f"case_{num}.cpp", size_px=18.0, line_h_px=27.0,
            head_h=34, pad_y=10, show_ln=False, title_size=CB_TIT, h=bh - 36,
        )
        add_chip(s, 636, y + 20, 148, 38, bigo, tone=tone, size=18.5)
        add_text(
            s, 798, y + 20, 388, 38, tit,
            size=22.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE,
        )
        add_text(
            s, 636, y + 66, 556, bh - 76, desc,
            size=20, color=T.TEXT_SUB, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE,
        )
    _draw_ftr(s, 9)


# =====================================================================
# Slide 10 · 如何算时间复杂度 (2/2)：折半 O(log n) 与根号 O(√n)
# =====================================================================
def slide_10_calc_complexity_2(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 计算复杂度 (2/2)", "高频高效循环：折半 O(log n) 与根号 O(√n)")

    add_card(s, 64, 152, 560, 488, title="折半 / 倍增循环  ·  O(log n)", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_code_box(
        s, 88, 212, 512,
        [
            "int x = n, cnt = 0;",
            "while (x > 1)",
            "{",
            "    x /= 2;      // 每次规模砍一半",
            "    cnt++;",
            "}",
        ],
        title="log_demo.cpp", hl_lines=[4],
        size_px=18.0, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    _bullets(
        s, 88, 444, 512, 180,
        [
            "`n = 10^{9}` 只需砍 **30 次**就能降到 1！",
            "为何**省略底数**？换底公式使 `log_{2} n` 与 `log_{k} n` 只差固定常数。",
            "常见于：二分查找、快速幂、倍增。",
        ],
        size=19.5, space_after=14, line_spacing=1.42,
    )

    add_card(s, 656, 152, 560, 488, title="枚举因数 / 判质数  ·  O(√n)", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=23)
    add_code_box(
        s, 680, 212, 512,
        [
            "bool isPrime = true;",
            "for (ll i = 2; i * i <= n; i++)",
            "    if (n % i == 0)",
            "    {",
            "        isPrime = false;",
            "        break;",
            "    }",
        ],
        title="sqrt_demo.cpp", hl_lines=[2],
        size_px=18.0, line_h_px=24.5, head_h=34, pad_y=8, title_size=CB_TIT,
    )
    _bullets(
        s, 680, 456, 512, 168,
        [
            "技巧：用 `i * i <= n` 代替 `sqrt(n)`，避免浮点精度误差。",
            "**防溢出**：变量 `i` 用 `ll`（否则 `n` 近 `10^{9}` 时 `i * i` 爆 `int`！）。",
            "`n = 10^{12}` 只需循环 **10^{6} 次**。",
        ],
        size=19.5, space_after=10, line_spacing=1.38,
    )
    _draw_ftr(s, 10)


# =====================================================================
# Slide 11 · 大 O 记号三大化简法则
# =====================================================================
def slide_11_big_o_rules(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 大 O 记号", "只看增长趋势：大 O 化简三大法则")

    rules = [
        (
            "01", "去掉低次项，只留最高次", "n^{2} + 50n + 100  →  O(n^{2})",
            "当 `n = 1000` 时，`n^{2} = 10^{6}` 远大于 `50n = 5×10^{4}`，决定运行时间的是**增长最快的那一项**。",
            "sky", 156,
        ),
        (
            "02", "去掉固定常数系数", "3n + 10  →  O(n)  |  100 次加法  →  O(1)",
            "常数系数不改变数量级；只要运行步数不随 `n` 变大而增长，统统记为 **`O(1)`**。",
            "violet", 296,
        ),
        (
            "03", "默认看最坏情况保障", "最坏需 n 次比较  →  O(n)",
            "OJ 会构造最刁钻的测试点，所以评判算法能不能 AC，必须按**最坏情况**的步数来算！",
            "mint", 436,
        ),
    ]
    for num, tit, eq, desc, tone, y in rules:
        add_card(s, 64, y, T.CONTENT_W, 122, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            s, 92, y + 18, 480, num, tit,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_chip(s, 600, y + 16, 586, 42, eq, tone=tone, size=18.5)
        add_text(
            s, 146, y + 66, 1040, 44, desc,
            size=20, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
        )

    add_callout(
        s, 64, 582, T.CONTENT_W, 68,
        "常见增长快慢排序：`O(1) < O(log n) < O(√n) < O(n) < O(n log n) < O(n^{2}) < O(2^{n})`",
        tone="amber", size=20.5,
    )
    _draw_ftr(s, 11)


# =====================================================================
# Slide 12 · 【新增】复杂度实战小测：4 段易错循环代码对照
# =====================================================================
def slide_12_complexity_quiz(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 实战小测", "复杂度快问快答：4 段新手最易错的循环")

    quizzes = [
        (
            "Q1", "双变量独立嵌套", "O(n × m)", "sky", 64, 150,
            [
                "for (int i = 1; i <= n; i++)",
                "    for (int j = 1; j <= m; j++)",
                "        sum += g[i][j];",
            ],
            "别随手写成 `O(n^{2})`！两维上限可能完全不同。",
        ),
        (
            "Q2", "内层起点依赖外层", "O(n^{2})", "amber", 656, 150,
            [
                "for (int i = 1; i <= n; i++)",
                "    for (int j = i; j <= n; j++)",
                "        cnt++;",
            ],
            "执行 `n(n+1)/2` 次，去常数 `1/2` 仍是 `O(n^{2})`！",
        ),
        (
            "Q3", "倍增步长循环", "O(log n)", "mint", 64, 398,
            [
                "for (int i = 1; i <= n; i *= 2)",
                "    cnt++;",
                "// 2^k <= n  ->  最多跑 log2(n) + 1 轮",
            ],
            "`i *= 2` 和 `x /= 2` 一样快，`n = 10^{9}` 仅约 30 次！",
        ),
        (
            "Q4", "外层线性 × 内层倍增", "O(n log n)", "violet", 656, 398,
            [
                "for (int i = 1; i <= n; i++)",
                "    for (int j = 1; j <= n; j *= 2)",
                "        cnt++;",
            ],
            "外层 `n` 次 × 内层 `log n` 次，与 `sort` 同级！",
        ),
    ]
    for qid, tit, ans, tone, x, y, code_lines, reason in quizzes:
        add_card(s, x, y, 560, 226, tone="white", radius=15, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(
            s, x + 22, y + 14, 340, qid, tit,
            tone=tone, r=17, num_size=16, title_size=21,
        )
        add_chip(s, x + 382, y + 15, 156, 34, ans, tone=tone, size=17.5)
        add_code_box(
            s, x + 22, y + 58, 516, code_lines,
            title=f"{qid.lower()}.cpp", size_px=17.5, line_h_px=24.0,
            head_h=30, pad_y=8, show_ln=False, title_size=15, h=116,
        )
        add_rect(s, x + 22, y + 182, 516, 34, fill=T.TONES[tone]["fill"], border=None, radius=8)
        add_text(
            s, x + 34, y + 182, 492, 34, reason,
            size=17, color=T.TONES[tone]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
    _draw_ftr(s, 12)


# =====================================================================
# Slide 13 · 增长速度数值对比表 & 10^8 黄金法则
# =====================================================================
def slide_13_growth_table(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 10^{8} 黄金法则", "增长速度数值对比 & 1 秒能跑多少次？")

    add_table(
        s, 64, 152, T.CONTENT_W, 332,
        ["复杂度", "n = 10", "n = 1,000", "n = 10^{5}", "典型对应操作"],
        [
            ["O(log n)", "约 3", "约 10", "约 17", "二分查找、快速幂"],
            ["O(n)", "10", "10^{3}", "10^{5}", "遍历一遍数组"],
            ["O(n log n)", "约 33", "约 10^{4}", "约 1.7×10^{6}", "排序 sort、堆操作"],
            ["O(n^{2})", "100", "10^{6}", "10^{10}（超时!）", "二重循环枚举"],
            ["O(2^{n})", "1,024", "天文数字", "无法完成", "子集 DFS 暴力"],
        ],
        col_widths=[180, 140, 190, 230, 412],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "sky", "sky", "amber", "pink"],
        col_code=[True, False, False, False, False],
    )

    add_card(s, 64, 510, 720, 134, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(
        s, 92, 522, 666, 36, "10^{8} 黄金法则（必须刻在脑子里）",
        size=22.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s, 92, 562, 666, 68,
        "C++ 在 1 秒时限内，总运算次数控制在 `10^{7} ~ 10^{8}` 以内最稳。\n注：`O(1)` 无论 `n` 多大都只算 1 次，永远秒过！",
        size=20, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 810, 510, 406, 134, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(
        s, 836, 522, 356, 36, "为什么不是正好 10^{9}？",
        size=22, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s, 836, 562, 356, 68,
        "取模、乘法、读写内存\n都比单纯加法慢好几倍！",
        size=20, color=T.TEXT, line_spacing=1.42,
    )
    _draw_ftr(s, 13)


# =====================================================================
# Slide 14 · 看数据范围反推算法速查表
# =====================================================================
def slide_14_range_cheat(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 实战第一招", "看数据范围反推算法速查表")

    add_callout(
        s, 64, 148, T.CONTENT_W, 56,
        "做题第一反应：先拉到题面末尾看「数据范围」，再决定写什么复杂度！",
        tone="sky", size=20.5,
    )

    add_table(
        s, 64, 228, 560, 326,
        ["数据范围 n", "安全复杂度", "常见对应算法"],
        [
            ["n ≤ 20", "O(2^{n}) / O(n!)", "DFS 爆搜、全排列"],
            ["n ≤ 100", "O(n^{3}) / O(n^{4})", "三重循环、区间 DP"],
            ["n ≤ 500", "O(n^{3})", "Floyd、矩阵计算"],
            ["n ≤ 5,000", "O(n^{2})", "二重循环、基础 DP"],
        ],
        col_widths=[160, 180, 220],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
    )

    add_table(
        s, 656, 228, 560, 326,
        ["数据范围 n", "安全复杂度", "常见对应算法"],
        [
            ["n ≤ 2×10^{5}", "O(n log n)", "排序、二分、线段树"],
            ["n ≤ 10^{6}", "O(n)", "前缀和、差分、双指针"],
            ["n ≤ 10^{7}", "O(n)", "线性筛、桶计数"],
            ["n ≤ 10^{18}", "O(log n) / O(1)", "数学公式、快速幂"],
        ],
        col_widths=[160, 186, 214],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
    )

    add_card(s, 64, 578, T.CONTENT_W, 66, tone="mint", radius=12, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 92, 588, 1096, 46,
        "小口诀：`20` 爆搜、`500` 三方、`5000` 平方、`10^{5}` 排序、`10^{6}` 线性、`10^{18}` 数学或二分！",
        size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _draw_ftr(s, 14)


# =====================================================================
# Slide 15 · 空间复杂度与内存手算
# =====================================================================
def slide_15_space_memory(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 空间与内存", "空间复杂度手算：128 MB 到底能开多大数组？")

    add_callout(
        s, 64, 148, T.CONTENT_W, 62,
        "手算公式：`128 MB` 约 `1.28 × 10^{8} 字节  ÷  4 字节/int` 约 `3 × 10^{7} 个 int`（注意预留其他开销！）",
        tone="sky", size=20,
    )

    add_text(s, 64, 232, 560, 30, "常见数组大小占内存对照（int 类型）", size=22, color=T.TEXT, bold=True)
    add_table(
        s, 64, 272, 560, 306,
        ["数组声明", "元素个数", "约占内存", "结论"],
        [
            ["a[100005]", "10^{5}", "0.4 MB", "非常安全"],
            ["a[10000005]", "10^{7}", "40 MB", "安全"],
            ["a[5005][5005]", "2.5×10^{7}", "100 MB", "危险边缘"],
            ["a[10005][10005]", "10^{8}", "400 MB", "必炸 MLE!"],
        ],
        col_widths=[192, 126, 114, 128],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", "amber", "pink"],
        col_code=[True, False, False, False],
    )

    add_card(s, 656, 232, 560, 346, title="为什么大数组必须开在全局？", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=23)
    _bullets(
        s, 682, 286, 508, 174,
        [
            "**局部数组**在**栈区**（常仅 `1~8 MB`），开 `10^{6}` 直接爆栈 RE！",
            "**全局数组**在**静态区**，吃满题目 `128 MB+` 内存上限。",
            "全局数组默认**自动清零**，省去手写 `memset`。",
        ],
        size=19.0, space_after=10, line_spacing=1.34,
    )
    add_code_box(
        s, 682, 462, 508,
        [
            "#define Maxn 1000000",
            "int a[Maxn + 5];   // 全局静态区，稳！",
        ],
        title="global.cpp", size_px=18.0, line_h_px=26.0,
        head_h=32, pad_y=10, show_ln=False, title_size=15.5,
    )

    add_text(
        s, 64, 606, T.CONTENT_W, 34,
        "小技巧：`long long` 占 8 字节，同等内存只能开 `int` 的一半数量（约 `1.5 × 10^{7}` 个）。",
        size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _draw_ftr(s, 15)


# =====================================================================
# Slide 16 · 数据类型范围表与防爆 int 铁律
# =====================================================================
def slide_16_types_overflow(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 数据类型", "数据类型范围表与「防爆 int」铁律")

    add_text(s, 64, 152, 560, 30, "C++ 最常用数据类型安全范围", size=22, color=T.TEXT, bold=True)
    add_table(
        s, 64, 194, 560, 326,
        ["类型", "字节", "安全数值范围"],
        [
            ["int", "4 B", "-2×10^{9} ~ 2×10^{9}（约 21 亿）"],
            ["long long", "8 B", "-9×10^{18} ~ 9×10^{18}"],
            ["double", "8 B", "小数，约 15 位有效数字"],
            ["char / bool", "1 B", "单个字符 / 真或假"],
        ],
        col_widths=[146, 86, 328],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
    )

    add_callout(
        s, 64, 548, 560, 92,
        "经验：题目里出现 `10^{9}`、`10^{12}`、\n或者累加/乘积可能超 20 亿，直接用 `ll`！",
        tone="amber", size=20,
    )

    add_card(s, 656, 152, 560, 488, title="超级隐蔽的陷阱：中间过程溢出！", tone="white", accent_top=T.TONES["pink"]["strong"], title_size=23)
    add_text(
        s, 682, 210, 508, 56,
        "设 `int a = 100000;`（`10^{5}`），想算它的平方 `10^{10}`：",
        size=20, color=T.TEXT, line_spacing=1.4,
    )

    add_text(s, 682, 272, 508, 28, "错误：右边先按 int 乘，早已溢出截断！", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 682, 306, 508,
        ["long long s = a * a;  // 变 1410065408"],
        title="overflow_bad.cpp", size_px=17.5, line_h_px=27.0,
        head_h=34, pad_y=10, show_ln=False, title_size=CB_TIT,
    )

    add_text(s, 682, 404, 508, 28, "正解：乘 `1LL` 提前转成 long long！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 682, 438, 508,
        ["long long s = 1LL * a * a; // 10000000000"],
        title="overflow_ok.cpp", size_px=17.5, line_h_px=27.0,
        head_h=34, pad_y=10, show_ln=False, title_size=CB_TIT,
    )

    add_callout(
        s, 682, 540, 508, 76,
        "记住：左边类型救不了右边已经爆掉的 `int * int`！\n更省心：直接把 `a` 也定义成 `ll`。",
        tone="mint", size=18.5,
    )
    _draw_ftr(s, 16)


# =====================================================================
# Slide 17 · 读入输出提速模板
# =====================================================================
def slide_17_fast_io(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · IO 提速", "大数据不超时：`cin / cout` 快速读写模板")

    add_code_box(
        s, 64, 152, 626, FAST_IO_CODE,
        title="fast_io.cpp", hl_lines=[5, 6, 12],
        size_px=18.5, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )

    add_card(s, 718, 152, 498, 308, title="这 3 处到底加速了什么？", tone="white", accent_top=T.PRIMARY, title_size=23)
    _bullets(
        s, 744, 214, 446, 224,
        [
            "**`sync_with_stdio(false)`**：解除 C++ 流和 C 标准流的同步，读入提速数倍。",
            "**`cin.tie(0)`**：不再每次 `cin` 前强行刷新 `cout`。",
            "**`'\\n'` 代替 `endl`**：`endl` 每次输出都刷新缓冲区，大数据会慢 **10 倍**！",
        ],
        size=19.5, space_after=14, line_spacing=1.40,
    )

    add_card(s, 718, 480, 498, 156, title="红线警告：严禁混用！", tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"], title_size=22)
    add_text(
        s, 744, 534, 448, 86,
        "写了 `sync_with_stdio(false)` 后，\n**绝不能**再混用 `scanf / printf`！\n否则输出顺序会错乱导致 WA。",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )
    _draw_ftr(s, 17)


# =====================================================================
# Slide 18 · 【新增】多组测试数据 while (T--) 与数组清零铁律
# =====================================================================
def slide_18_multi_test(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "03 · 多测与清零", "多组测试数据 `while (T--)` 与数组清零铁律")

    add_code_box(
        s, 64, 150, 586, MULTI_TEST_CODE,
        title="multi_test.cpp", hl_lines=[4, 9, 13, 14],
        size_px=16.5, line_h_px=19.6, head_h=34, pad_y=8, title_size=15.5, h=500,
    )

    # 右上：memset 按字节填充规则表
    add_card(s, 676, 150, 540, 272, title="`memset` 铁律：按字节赋值！", tone="white", accent_top=T.TONES["amber"]["strong"], title_size=22)
    add_table(
        s, 694, 204, 504, 196,
        ["写法", "每格实际值", "结论"],
        [
            ["memset(a, 0, sizeof a)", "0", "安全清零"],
            ["memset(a, -1, sizeof a)", "-1", "安全初始化"],
            ["memset(a, 0x3f, sizeof a)", "1061109567", "常用无穷大"],
            ["memset(a, 1, sizeof a)", "16843009", "大坑！禁用"],
        ],
        col_widths=[274, 124, 106],
        header_size=17.5, cell_size=16,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "sky", "pink"],
        col_code=[True, True, False],
    )

    # 右下：脏数据 & 防 TLE 铁律
    add_card(s, 676, 442, 540, 204, title="为什么必须清零？又怎么防 TLE？", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=21.5)
    _bullets(
        s, 700, 494, 492, 140,
        [
            "全局数组只在**程序启动时**清零一次，上一组数据会**残留污染**下一组！",
            "若 `T = 10^{4}` 且 `sum n <= 10^{6}`，严禁每组 `memset` 整数组，**只清 `0..n` 才不超时**！",
        ],
        size=18.5, space_after=12, line_spacing=1.36,
    )
    _draw_ftr(s, 18)


# =====================================================================
# Slide 19 · 模拟算法核心心法
# =====================================================================
def slide_19_sim_mindset(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "04 · 模拟入门", "模拟算法核心心法：题目怎么说，代码就怎么做")

    add_text(
        s, 64, 148, T.CONTENT_W, 34,
        "模拟没有神秘公式，比拼的是「把文字规则无偏差翻译成代码」的基本功。",
        size=21, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_arrow(s, 322, 266, 360, 266, T.PRIMARY, 3.0)
    add_arrow(s, 622, 266, 660, 266, T.PRIMARY, 3.0)
    add_arrow(s, 922, 266, 960, 266, T.PRIMARY, 3.0)

    add_flow_node(s, 64, 206, 256, 120, "1. 读题", "圈出规则与数据范围", tone="sky", title_size=23, sub_size=17)
    add_flow_node(s, 364, 206, 256, 120, "2. 抽象状态", "选变量 / 数组存状态", tone="violet", title_size=23, sub_size=17)
    add_flow_node(s, 664, 206, 256, 120, "3. 按步更新", "逐步执行每条操作", tone="amber", title_size=23, sub_size=17)
    add_flow_node(s, 964, 206, 252, 120, "4. 查边界", "越界、负数与覆盖", tone="mint", title_size=23, sub_size=17)

    add_card(s, 64, 364, 560, 272, title="什么时候可以直接模拟？", tone="white", accent_left=T.TONES["mint"]["strong"], title_size=23)
    _bullets(
        s, 90, 424, 508, 190,
        [
            "题面给出**清晰、确定**的操作规则。",
            "按规则跑一遍满足 **`10^{8}` 黄金法则**。",
            "高频题型：环形报数、机器人、棋盘、日程。",
        ],
        size=20.5, space_after=18, line_spacing=1.42,
    )

    add_card(s, 656, 364, 560, 272, title="本讲重点拿下的两个利器", tone="white", accent_left=T.PRIMARY, title_size=23)
    rh1 = add_badge_title_row(
        s, 684, 428, 504, "1", "环形编号与安全取模",
        tone="sky", r=19, num_size=17, title_size=22.5,
    )
    add_text(s, 736, 428 + rh1 + 6, 452, 34, "应对圆桌、钟表转圈（例题 P1563）", size=19.5, color=T.TEXT_SUB)
    rh2 = add_badge_title_row(
        s, 684, 524, 504, "2", "二维网格与方向数组",
        tone="violet", r=19, num_size=17, title_size=22.5,
    )
    add_text(s, 736, 524 + rh2 + 6, 452, 34, "应对地图、邻居统计（例题 P2670）", size=19.5, color=T.TEXT_SUB)
    _draw_ftr(s, 19)


# =====================================================================
# Slide 20 · 模拟技巧一：环形编号与 C++ 负数取模陷阱
# =====================================================================
def slide_20_ring_trap(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "04 · 模拟技巧一", "环形编号与陷阱：C++ 里负数取模还是负数！")

    add_card(s, 64, 152, 500, 488, title="把 n 个位置编成 0 ~ n-1", tone="white", accent_top=T.PRIMARY, title_size=23)
    _draw_ring(
        s, 314, 384, 134,
        ["0 号\n(起点)", "1 号", "2 号", "3 号\n(目标!)"],
        active_idx=0,
        node_tones=["sky", None, None, "mint"],
        arrow_note="n = 4\n往回退 1 步",
        node_r=48, label_size=16.5, note_size=16.5,
    )
    add_chip(s, 100, 574, 428, 42, "期望：从 0 号退 1 步 → 应该到 3 号!", tone="mint", size=17)

    add_card(s, 594, 152, 622, 224, title="向前走（+step）很安全", tone="white", accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_code_box(
        s, 620, 214, 570,
        [
            "pos = (pos + step) % n;  // 非负直接取模",
            "// 例：pos = 3, step = 1 -> (3+1)%4 = 0",
        ],
        title="forward.cpp", size_px=18.0, line_h_px=28.0,
        head_h=34, pad_y=12, show_ln=False, title_size=CB_TIT,
    )

    add_card(s, 594, 398, 622, 242, title="大坑：向后走（-step）直接取模会炸 RE！", tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_code_box(
        s, 620, 458, 570,
        [
            "cout << (-1) % 4 << '\\n';  // 输出 -1, 不是 3!",
            "cout << name[-1];          // 下标 -1 越界 RE!",
        ],
        title="neg_mod_trap.cpp", hl_lines=[1, 2],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, show_ln=False, title_size=CB_TIT,
    )
    add_text(
        s, 620, 584, 570, 36,
        "原因：C++ 的 `%` 保留被除数符号，负数余数仍为负。",
        size=19, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE,
    )
    _draw_ftr(s, 20)


# =====================================================================
# Slide 21 · 安全取模公式原理与完整模板
# =====================================================================
def slide_21_safe_mod(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "04 · 安全取模公式", "万能模板：`(pos - step % n + n) % n` 拆解")

    steps = [
        ("1", "先 `s = step % n`", "不管 `step` 多大（哪怕百圈），\n先压到 `0 ~ n-1` 之间。", "sky", 64),
        ("2", "再 `+ n`", "`pos - s >= -(n-1)`，\n加 `n` 后一定 **>= 1**（正数！）。", "violet", 458),
        ("3", "最后 `% n`", "把可能超出 `n-1` 的正数，\n稳稳折回到 **`0 ~ n-1`**！", "mint", 852),
    ]
    for num, tit, desc, tone, x in steps:
        add_card(s, x, 144, 364, 140, tone="white", radius=14, accent_top=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 22, 160, 320, num, tit,
            tone=tone, r=18, num_size=16.5, title_size=22,
        )
        add_text(s, x + 24, 160 + rh + 8, 316, 70, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.38)

    add_text(s, 64, 302, 560, 28, "手算核对表（固定圈长 n = 4）", size=21.5, color=T.TEXT, bold=True)
    add_table(
        s, 64, 338, 560, 312,
        ["pos", "step", "step % 4", "pos - s + 4", "结果 % 4"],
        [
            ["0", "1", "1", "3", "3"],
            ["0", "5", "1", "3", "3"],
            ["1", "9", "1", "4", "0"],
            ["2", "4", "0", "6", "2"],
        ],
        col_widths=[90, 90, 120, 145, 115],
        header_size=18.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER] * 5,
        col_code=[True] * 5,
    )

    add_text(s, 656, 302, 560, 28, "完整安全取模模板（可直接套用）", size=21.5, color=T.TEXT, bold=True)
    add_code_box(
        s, 656, 338, 560, SAFE_MOD_CODE,
        title="safe_mod.cpp", hl_lines=[7, 8],
        size_px=18.0, line_h_px=24.0, head_h=32, pad_y=8, title_size=CB_TIT, h=312,
    )
    _draw_ftr(s, 21)


# =====================================================================
# Slide 22 · 例题一 · 题面：洛谷 P1563《玩具谜题》
# =====================================================================
def slide_22_p1563_problem(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "05 · 例题一 · 题面", "洛谷 P1563《玩具谜题》（先读题思考）")

    add_card(s, 64, 152, 650, 488, title="题目描述", tone="white", accent_top=T.PRIMARY, title_size=23)
    _bullets(
        s, 90, 214, 598, 252,
        [
            "`n` 个小人按**逆时针**编号 `0 ~ n-1` 围成圆圈，每人**朝圈内（0）**或**朝圈外（1）**，各有职业名。",
            "给出 `m` 条指令：方向 `dir`（`0` 向左，`1` 向右）与步数 `step`。",
            "从 `0 号` 出发依次执行全部指令，问**最后停在谁身上**？",
        ],
        size=20, space_after=18, line_spacing=1.45,
    )
    add_callout(
        s, 90, 482, 598, 56,
        "数据范围：`1 ≤ n, m ≤ 10^{5}`，`1 ≤ step < n`",
        tone="amber", size=19.5,
    )
    add_text(
        s, 90, 558, 598, 62,
        "思考：同样是「向左数」，朝内与朝外的人\n沿着圆圈走的方向为什么刚好相反？",
        size=20, color=T.PRIMARY_DARK, bold=True, line_spacing=1.42,
    )

    add_card(s, 742, 152, 474, 488, title="4 人小样例示意", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=23)
    _draw_ring(
        s, 979, 348, 104,
        ["0: 内\nzhao", "1: 外\nqian", "2: 外\nsun", "3: 内\nli"],
        active_idx=0,
        arrow_note="逆时针编号\n0→1→2→3",
        node_r=41, label_size=16, note_size=16,
    )
    add_card(s, 766, 516, 426, 106, tone="sky", radius=12)
    add_text(
        s, 784, 524, 390, 90,
        "演示指令（从 `0` 出发）：\n① `dir=0, step=1`   ② `dir=1, step=2`\n③ `dir=0, step=3`",
        size=16.5, color=T.TEXT, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE,
    )
    _draw_ftr(s, 22)


# =====================================================================
# Slide 23 · 例题一 · 思路拆解：2×2 真值表 + 手推 3 步
# =====================================================================
def slide_23_p1563_idea(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "05 · 例题一 · 思路拆解", "一张 2×2 表压缩成 1 个 if + 手推 3 步")

    add_table(
        s, 64, 150, T.CONTENT_W, 224,
        ["朝向 face", "指令 dir", "实际绕圈方向（逆时针编号）", "下标 pos 变化"],
        [
            ["0（朝圈内）", "0（向左数）", "顺时针（右手边才是逆时针）", "pos - step"],
            ["0（朝圈内）", "1（向右数）", "逆时针（与编号增大同向）", "pos + step"],
            ["1（朝圈外）", "0（向左数）", "逆时针（转身，左右对调!）", "pos + step"],
            ["1（朝圈外）", "1（向右数）", "顺时针（转身，左右对调!）", "pos - step"],
        ],
        col_widths=[200, 200, 502, 250],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["pink", "mint", "mint", "pink"],
        col_code=[False, False, False, True],
    )

    add_card(s, 64, 396, 514, 246, title="神来之笔：看 face 和 dir 相不相同！", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=22)
    rh1 = add_badge_title_row(
        s, 90, 460, 466, "-", "`face[pos] == dir`（同向）",
        tone="pink", r=18, num_size=18, title_size=20.5,
    )
    add_text(s, 140, 460 + rh1 + 4, 412, 34, "顺时针走：减步数（安全取模!）", size=19.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    rh2 = add_badge_title_row(
        s, 90, 548, 466, "+", "`face[pos] != dir`（异向）",
        tone="mint", r=18, num_size=18, title_size=20.5,
    )
    add_text(s, 140, 548 + rh2 + 4, 412, 34, "逆时针走：加步数（直接 `% n`）", size=19.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 608, 396, 608, 246, title="手推上页小样例 3 步（n = 4，起点 0）", tone="white", radius=14, accent_left=T.TONES["mint"]["strong"], title_size=22)
    traces = [
        ("1", "`0:内, dir=0, step=1` 同向 → `(0-1+4)%4 = 3` (`li`)", "pink", 458),
        ("2", "`3:内, dir=1, step=2` 异向 → `(3+2)%4 = 1` (`qian`)", "mint", 516),
        ("3", "`1:外, dir=0, step=3` 异向 → `(1+3)%4 = 0` (`zhao`)", "sky", 574),
    ]
    for num, txt, tone, yy in traces:
        add_badge_num(s, 650, yy + 20, num, tone=tone, r=16, size=16)
        add_text(s, 680, yy, 514, 40, txt, size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)
    _draw_ftr(s, 23)


# =====================================================================
# Slide 24 · 例题一 · 完整代码 (1/2)：存数据与初始化（双卡均衡）
# =====================================================================
def slide_24_p1563_code_1(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "05 · 例题一 · 完整代码 (1/2)", "P1563 玩具谜题：存数据与初始化")

    add_code_box(
        s, 64, 152, 728, P1563_CODE[:12],
        title="P1563.cpp  (1/2)", hl_lines=[2, 4, 5, 10, 12],
        size_px=18.5, line_h_px=31.0, head_h=CB_HEAD, pad_y=CB_PAD,
        start_ln=1, title_size=CB_TIT, h=430,
    )

    add_card(s, 816, 152, 400, 224, title="前半段逐行解析", tone="white", accent_top=T.PRIMARY, title_size=22)
    _bullets(
        s, 840, 204, 352, 162,
        [
            "**第 2~5 行**：全局数组存 `face`、`name`。",
            "**第 10 行**：用 **`0 ~ n-1` 下标**，契合取模。",
            "**第 12 行**：初始站在 `pos = 0` 号。",
        ],
        size=18.5, space_after=8, line_spacing=1.30,
    )

    add_card(s, 816, 390, 400, 192, title="读入后变量快照（4 人样例）", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=20.5)
    add_table(
        s, 836, 438, 360, 130,
        ["下标 i", "0", "1", "2", "3"],
        [
            ["face[i]", "0", "1", "1", "0"],
            ["name[i]", "zhao", "qian", "sun", "li"],
        ],
        col_widths=[92, 67, 67, 67, 67],
        header_size=16.5, cell_size=16,
        aligns=[PP_ALIGN.CENTER] * 5,
        col_code=[True] * 5,
    )

    add_callout(
        s, 64, 602, T.CONTENT_W, 50,
        "提示：紧接下一张幻灯片第 13 行，函数内部无缝衔接（`pos` 当前为 `0`）。",
        tone="slate", size=18.5, bold=False,
    )
    _draw_ftr(s, 24)


# =====================================================================
# Slide 25 · 例题一 · 完整代码 (2/2)：安全取模更新与复杂度（双卡均衡）
# =====================================================================
def slide_25_p1563_code_2(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "05 · 例题一 · 完整代码 (2/2)", "P1563 玩具谜题：安全取模与复杂度")

    add_code_box(
        s, 64, 152, 728, P1563_CODE[12:],
        title="P1563.cpp  (2/2)", hl_lines=[5, 6, 8, 10],
        size_px=18.5, line_h_px=31.0, head_h=CB_HEAD, pad_y=CB_PAD,
        start_ln=13, title_size=CB_TIT, h=430,
    )

    add_card(s, 816, 152, 400, 200, title="关键行要点解析", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22)
    _bullets(
        s, 840, 208, 352, 134,
        [
            "**第 17~18 行**：同向顺时针减步，必套 `(pos - step % n + n) % n`。",
            "**第 19~20 行**：异向逆时针加步，直接 `% n` 即可。",
        ],
        size=18.5, space_after=12, line_spacing=1.36,
    )

    add_card(s, 816, 368, 400, 214, title="复杂度与样例核对", tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"], title_size=21.5)
    _bullets(
        s, 840, 422, 352, 148,
        [
            "时间：`O(n + m)`，空间：`O(n)`。",
            "官方样例 `7 3` 输出：`writer`。",
            "极限 `n, m = 10^{5}` 时约 `2×10^{5}` 步，毫秒级 AC！",
        ],
        size=18.5, space_after=10, line_spacing=1.34,
    )

    add_callout(
        s, 64, 602, T.CONTENT_W, 50,
        "自检：把 `step` 改成 `step = 10^{9}` 时，因为先 `step % n`，公式依然不会出负数！",
        tone="sky", size=18.5,
    )
    _draw_ftr(s, 25)


# =====================================================================
# Slide 26 · 模拟技巧二：二维网格坐标系 + 统一矢量箭头
# =====================================================================
def slide_26_2d_grid(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "06 · 模拟技巧二", "二维网格坐标系：行向下 i、列向右 j")

    add_card(s, 64, 152, 560, 488, title="数组 `g[i][j]` 的真实方向", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_grid(
        s, 116, 224,
        [
            ["(1,1)", "(1,2)", "(1,3)", "(1,4)"],
            ["(2,1)", "(2,2)", "(2,3)", "(2,4)"],
            ["(3,1)", "(3,2)", "(3,3)", "(3,4)"],
        ],
        cell_size=84, gap=8,
        highlights={(1, 1): "sky", (0, 1): "mint", (2, 1): "mint", (1, 0): "mint", (1, 2): "mint"},
        row_labels=["i=1", "i=2", "i=3"],
        col_labels=["j=1", "j=2", "j=3", "j=4"],
        font_size=18, label_size=16,
    )
    add_callout(
        s, 90, 540, 508, 78,
        "切记：`g[行][列]`！向下是 `i+1`，向右是 `j+1`，\n别和数学平面直角坐标 `(x, y)` 搞混！",
        tone="pink", size=18.5,
    )

    add_card(s, 656, 152, 560, 228, title="为什么推荐 1-indexed（从 1 开始）？", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=22)
    _bullets(
        s, 682, 212, 508, 152,
        [
            "题面常说「第 1 行第 1 列」，下标**完全一致**。",
            "天然留出第 0 行/第 0 列，可当**安全护城河**！",
            "`Maxn + 5` 空间充裕，绝不浪费。",
        ],
        size=19.5, space_after=12, line_spacing=1.38,
    )

    # 统一矢量箭头（精确欧氏长度 L=20px、线宽 2.4px、同款三角箭头）
    add_card(s, 656, 400, 268, 240, title="4 方向（十字）", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=20.5)
    _draw_arrow_grid(
        s, 714, 456,
        [(-1, 0), (1, 0), (0, -1), (0, 1)],
        cell_size=48, gap=5, tone="mint", arrow_len=20.0, width_px=2.4,
    )

    add_card(s, 948, 400, 268, 240, title="8 方向（九宫）", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=20.5)
    _draw_arrow_grid(
        s, 1006, 456,
        [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)],
        cell_size=48, gap=5, tone="violet", arrow_len=20.0, width_px=2.4,
    )
    _draw_ftr(s, 26)


# =====================================================================
# Slide 27 · 方向数组 dx[] / dy[] 原理与 4/8 方向模板
# =====================================================================
def slide_27_dir_array(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "06 · 方向数组", "方向数组 `dx[] / dy[]`：4 方向与 8 方向模板")

    add_card(s, 64, 152, 650, 226, title="4 方向模板（上下左右，迷宫/BFS 常备）", tone="white", accent_left=T.TONES["mint"]["strong"], title_size=22)
    add_code_box(
        s, 88, 212, 602,
        [
            "int dx[4] = {-1, 1, 0, 0};  // 上、下、左、右",
            "int dy[4] = {0, 0, -1, 1};",
            "for (int k = 0; k < 4; k++)",
            "    int nx = x + dx[k], ny = y + dy[k];",
        ],
        title="dir4.cpp", hl_lines=[1, 2],
        size_px=18.0, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=CB_TIT,
    )

    add_card(s, 64, 400, 650, 238, title="8 方向模板（含四个斜角，扫雷/水坑常备）", tone="white", accent_left=T.TONES["violet"]["strong"], title_size=22)
    add_code_box(
        s, 88, 460, 602,
        [
            "int dx[8] = {-1, -1, -1, 0, 0, 1, 1, 1};",
            "int dy[8] = {-1, 0, 1, -1, 1, -1, 0, 1};",
            "for (int k = 0; k < 8; k++)",
            "    int nx = x + dx[k], ny = y + dy[k];",
        ],
        title="dir8.cpp", hl_lines=[1, 2],
        size_px=18.0, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=CB_TIT,
    )

    add_card(s, 742, 152, 474, 486, title="(dx[k], dy[k]) 偏移对照", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_chip(s, 772, 204, 414, 34, "dx 管上下（行）  ·  dy 管左右（列）", tone="sky", size=16.5)
    offsets = [
        [("k=0", "(-1,-1)"), ("k=1", "(-1, 0)"), ("k=2", "(-1,+1)")],
        [("k=3", "( 0,-1)"), ("起点", "(x, y)"), ("k=4", "( 0,+1)")],
        [("k=5", "(+1,-1)"), ("k=6", "(+1, 0)"), ("k=7", "(+1,+1)")],
    ]
    for r, row in enumerate(offsets):
        for c, (klbl, val) in enumerate(row):
            cx = 772 + c * 142
            ry = 258 + r * 84
            is_mid = r == 1 and c == 1
            add_rect(
                s, cx, ry, 130, 72,
                fill=T.SKY_TINT if is_mid else "#F4F8FE",
                border=T.PRIMARY if is_mid else T.CARD_BORDER,
                border_w=2.0 if is_mid else 1.4, radius=10,
            )
            add_text(
                s, cx + 6, ry + 8, 118, 22, klbl,
                size=16, color=T.PRIMARY_DARK if is_mid else T.TEXT_MUTED,
                bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            )
            add_text(
                s, cx + 6, ry + 32, 118, 30, val,
                size=17, color=T.PRIMARY_DARK if is_mid else T.TEXT,
                bold=is_mid, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE,
            )
    add_callout(
        s, 772, 524, 414, 88,
        "告别容易抄错的 8 个 if！\n以后学 DFS / BFS 全靠这两行。",
        tone="sky", size=19,
    )
    _draw_ftr(s, 27)


# =====================================================================
# Slide 28 · 网格越界防护两种标准写法
# =====================================================================
def slide_28_bounds(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "06 · 越界防护", "网格不越界的两种零出错写法")

    add_card(s, 64, 152, 560, 488, title="写法一：`inGrid` 边界函数（最通用）", tone="white", accent_top=T.PRIMARY, title_size=22.5)
    add_code_box(
        s, 86, 212, 516,
        [
            "bool inGrid(int x, int y)",
            "{",
            "    return x >= 1 && x <= n",
            "        && y >= 1 && y <= m;",
            "}",
            "if (inGrid(nx, ny) && g[nx][ny] == '*')",
            "    cnt++;",
        ],
        title="in_grid.cpp", hl_lines=[3, 4, 6],
        size_px=18.0, line_h_px=27.5, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )
    _bullets(
        s, 88, 466, 512, 156,
        [
            "**短路保护**：`inGrid` 必须写在 `g[nx][ny]` **前面**！",
            "**适用最广**：迷宫、DFS、BFS、需区分墙与出界的题。",
            "**千万别写反**：先访问 `g[nx][ny]` 会直接越界 RE！",
        ],
        size=18.5, space_after=10, line_spacing=1.35,
    )

    add_card(s, 656, 152, 560, 488, title="写法二：1-indexed + 外围护城河", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22.5)
    add_text(
        s, 682, 208, 508, 30,
        "全局数组自动为 `'\\0'`，绝不等于 `'*'`！",
        size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_grid(
        s, 792, 248,
        [
            ["0", "0", "0", "0", "0"],
            ["0", "*", "?", "?", "0"],
            ["0", "?", "*", "?", "0"],
            ["0", "?", "?", "?", "0"],
            ["0", "0", "0", "0", "0"],
        ],
        cell_size=52, gap=6,
        highlights={
            (0, 0): "slate", (0, 1): "slate", (0, 2): "slate", (0, 3): "slate", (0, 4): "slate",
            (4, 0): "slate", (4, 1): "slate", (4, 2): "slate", (4, 3): "slate", (4, 4): "slate",
            (1, 0): "slate", (2, 0): "slate", (3, 0): "slate",
            (1, 4): "slate", (2, 4): "slate", (3, 4): "slate",
            (1, 1): "pink", (2, 2): "pink",
        },
        font_size=18,
    )
    add_callout(
        s, 682, 542, 508, 76,
        "真实数据放 `1..n, 1..m`，四周自动留一圈缓冲，\n直接查 `g[nx][ny]` 也不用写边界判断！",
        tone="mint", size=18.5,
    )
    _draw_ftr(s, 28)


# =====================================================================
# Slide 29 · 例题二 · 题面：洛谷 P2670《扫雷游戏》
# =====================================================================
def slide_29_p2670_problem(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "07 · 例题二 · 题面", "洛谷 P2670《扫雷游戏》（先读题思考）")

    add_card(s, 64, 152, 578, 488, title="题目描述", tone="white", accent_top=T.PRIMARY, title_size=23)
    _bullets(
        s, 90, 214, 526, 252,
        [
            "给定 `n` 行 `m` 列的雷区，仅含两种字符：",
            "`*` 表示该格子是**地雷**；`?` 表示**非地雷**。",
            "输出同等大小地图：地雷格仍输出 `*`；非地雷格输出**周围 8 格地雷数**（0~8）。",
        ],
        size=20.5, space_after=18, line_spacing=1.45,
    )
    add_callout(
        s, 90, 482, 526, 56,
        "数据范围：`1 ≤ n, m ≤ 100`",
        tone="amber", size=20,
    )
    add_text(
        s, 90, 558, 526, 58,
        "思考：原地把 `?` 改成数字，会不会影响\n后面格子的地雷统计？",
        size=19.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.42,
    )

    add_card(s, 672, 152, 544, 488, title="样例输入 → 输出（3 × 3）", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_arrow(s, 912, 344, 976, 344, T.PRIMARY, 3.0)
    add_text(s, 710, 216, 186, 30, "输入地图 g", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 710, 254,
        [["*", "?", "?"], ["?", "?", "?"], ["?", "*", "?"]],
        cell_size=58, gap=6,
        highlights={(0, 0): "pink", (2, 1): "pink"},
        font_size=24,
    )
    add_text(s, 988, 216, 186, 30, "输出答案", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 988, 254,
        [["*", "1", "0"], ["2", "2", "1"], ["1", "*", "1"]],
        cell_size=58, gap=6,
        highlights={
            (0, 0): "pink", (2, 1): "pink", (0, 1): "mint", (0, 2): "mint",
            (1, 0): "mint", (1, 1): "mint", (1, 2): "mint", (2, 0): "mint", (2, 2): "mint",
        },
        font_size=24,
    )
    add_card(s, 700, 476, 488, 134, title="格式提醒", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=20.5)
    _bullets(
        s, 726, 524, 440, 74,
        [
            "每行字符之间**没有空格**",
            "`cin >> g[i][j]` 自动跳过换行符",
        ],
        size=18.5, space_after=8, line_spacing=1.35,
    )
    _draw_ftr(s, 29)


# =====================================================================
# Slide 30 · 例题二 · 手推演练 (2, 2) 8 邻域 + 拆分 countMine
# =====================================================================
def slide_30_p2670_trace(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "07 · 例题二 · 手推演练", "中心格 (2, 2) 怎么算出 2？拆分 `countMine`")

    steps = [
        ("STEP 1 · 判断自身", "sky", "(2, 2) 是 `?`，不是地雷\n准备统计周围 8 个邻居"),
        ("STEP 2 · 扫描 8 邻域", "amber", "命中左上 `(1, 1)` 和正下 `(3, 2)`\n两颗地雷，`cnt = 2`"),
        ("STEP 3 · 直接输出", "mint", "直接 `cout << 2`\n绝不改写原数组 `g[][]`！"),
    ]
    for idx, (st_title, tone, desc) in enumerate(steps):
        x = 64 + idx * 394
        add_card(s, x, 152, 366, 386, title=st_title, tone="white", accent_top=T.TONES[tone]["strong"], title_size=21.5)
        if idx == 0:
            hl = {(1, 1): "sky", (0, 0): "pink", (2, 1): "pink"}
            vals = [["*", "?", "?"], ["?", "?", "?"], ["?", "*", "?"]]
        elif idx == 1:
            hl = {
                (0, 0): "pink", (0, 1): "amber", (0, 2): "amber",
                (1, 0): "amber", (1, 1): "sky", (1, 2): "amber",
                (2, 0): "amber", (2, 1): "pink", (2, 2): "amber",
            }
            vals = [["*", "?", "?"], ["?", "?", "?"], ["?", "*", "?"]]
        else:
            hl = {(0, 0): "pink", (2, 1): "pink", (1, 1): "mint"}
            vals = [["*", "1", "0"], ["2", "2", "1"], ["1", "*", "1"]]
        add_grid(
            s, x + 40, 214, vals,
            cell_size=62, gap=6, highlights=hl,
            row_labels=["1", "2", "3"], col_labels=["1", "2", "3"],
            font_size=22, label_size=16,
        )
        add_text(
            s, x + 22, 452, 322, 72, desc,
            size=19, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.40,
        )

    add_callout(
        s, 64, 566, T.CONTENT_W, 80,
        "设计思路：把「数周围 8 格雷数」拆成独立函数 `countMine(x, y)`，主函数清爽好查错！\n"
        "全程只**读**原图 `g[][]`、边算边打印，零原地修改污染。",
        tone="mint", size=19.5,
    )
    _draw_ftr(s, 30)


# =====================================================================
# Slide 31 · 例题二 · 完整代码 (1/2)：方向数组与 countMine（双卡均衡）
# =====================================================================
def slide_31_p2670_code_1(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "07 · 例题二 · 完整代码 (1/2)", "P2670 扫雷游戏：方向数组与 `countMine`")

    add_code_box(
        s, 64, 152, 740, P2670_CODE[:15],
        title="P2670.cpp  (1/2)", hl_lines=[6, 7, 12],
        size_px=18.5, line_h_px=28.0, head_h=CB_HEAD, pad_y=CB_PAD,
        start_ln=1, title_size=CB_TIT, h=486,
    )

    add_card(s, 828, 152, 388, 256, title="前半段逐行解析", tone="white", accent_top=T.PRIMARY, title_size=22)
    _bullets(
        s, 852, 204, 340, 192,
        [
            "**第 5 行**：全局 `char` 数组自动清零，自带护城河！",
            "**第 6~7 行**：8 方向偏移表 `dx/dy`。",
            "**第 8~15 行**：`countMine` 扫 8 邻域计数。",
        ],
        size=18.5, space_after=10, line_spacing=1.34,
    )

    add_card(s, 828, 424, 388, 214, title="`countMine(2, 2)` 命中快照", tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"], title_size=20.5)
    add_table(
        s, 844, 474, 356, 146,
        ["k", "偏移", "坐标", "格"],
        [
            ["0", "(-1,-1)", "(1,1)", "* +1"],
            ["6", "(+1,0)", "(3,2)", "* +1"],
            ["其余6", "见上表", "邻居", "? +0"],
        ],
        col_widths=[76, 108, 88, 84],
        header_size=16, cell_size=16,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["pink", "pink", "slate"],
        col_code=[False, True, True, False],
    )
    _draw_ftr(s, 31)


# =====================================================================
# Slide 32 · 例题二 · 完整代码 (2/2)：护城河读入与输出（修复溢出！）
# =====================================================================
def slide_32_p2670_code_2(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "07 · 例题二 · 完整代码 (2/2)", "P2670 扫雷游戏：护城河读入与输出")

    add_code_box(
        s, 64, 150, 740, P2670_CODE[15:],
        title="P2670.cpp  (2/2)", hl_lines=[6, 10, 11, 13],
        size_px=18.0, line_h_px=26.2, head_h=CB_HEAD, pad_y=CB_PAD,
        start_ln=16, title_size=CB_TIT, h=496,
    )

    add_card(s, 828, 150, 388, 260, title="后半段逐行解析", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22)
    _bullets(
        s, 852, 206, 340, 192,
        [
            "**第 19~21 行**：严格从 `1..n, 1..m` 读入，外圈留 `0`。",
            "**第 25~28 行**：是雷直接打 `*`，否则调 `countMine`。",
            "**第 29 行**：每行结束打 `'\\n'`。",
        ],
        size=18.5, space_after=12, line_spacing=1.36,
    )

    add_card(s, 828, 428, 388, 218, title="复杂度与样例核对", tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"], title_size=21.5)
    _bullets(
        s, 852, 482, 340, 148,
        [
            "时间：`O(nm)`（每格查 8 次）",
            "空间：`O(nm)`（`105 × 105`）",
            "`n, m ≤ 100`，毫秒级 AC！",
        ],
        size=18.5, space_after=12, line_spacing=1.36,
    )
    _draw_ftr(s, 32)


# =====================================================================
# Slide 33 · 【新增】模拟题高频拓展：方向转向与时间进位模拟
# =====================================================================
def slide_33_sim_extensions(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "07 · 举一反三", "模拟题高频拓展：方向转向与时间进位模拟")

    # 左：机器人方向转向
    add_card(s, 64, 144, 562, 512, title="拓展一：机器人转向  ·  顺时针取模", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=21.5)
    add_text(
        s, 86, 190, 518, 28,
        "右转 `(dir+1)%4` · 左转 `(dir+3)%4` · 掉头 `(dir+2)%4`",
        size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_code_box(
        s, 86, 224, 518, TURN_DIR_CODE,
        title="turn_dir.cpp", hl_lines=[3, 4, 12, 14],
        size_px=16.0, line_h_px=18.2, head_h=28, pad_y=6, title_size=15.5, h=386,
    )
    add_rect(s, 86, 616, 518, 32, fill=T.TONES["violet"]["fill"], border=None, radius=7)
    add_text(
        s, 98, 616, 494, 32,
        "左转 `(dir + 3) % 4` 等价于 `(dir - 1 + 4) % 4`！",
        size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    # 右：24 小时制分钟进位
    add_card(s, 654, 144, 562, 512, title="拓展二：24 小时制 / 时间进位模拟", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=21.5)
    add_text(
        s, 676, 190, 518, 28,
        "逐分钟累加：满 60 进小时 · 满 24 归零（日期同理）",
        size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    add_code_box(
        s, 676, 224, 518, TIME_SIM_CODE,
        title="time_sim.cpp", hl_lines=[10, 14, 15],
        size_px=16.0, line_h_px=17.2, head_h=28, pad_y=6, title_size=15.5, h=386,
    )
    add_rect(s, 676, 616, 518, 32, fill=T.TONES["mint"]["fill"], border=None, radius=7)
    add_text(
        s, 688, 616, 494, 32,
        "若 `add` 达 `10^{9}`，改用 `(h*60+m+add) % 1440`！",
        size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    _draw_ftr(s, 33)


# =====================================================================
# Slide 34 · 模拟避坑清单 (1/2)：前 3 大高频坑
# =====================================================================
def slide_34_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "08 · 避坑清单 (1/2)", "模拟题前 3 大高频坑：反例 vs 正解")

    pits = [
        (
            "01", "数组开小 / 越界访问", "pink",
            "int a[100];  cin >> a[100];   // 越界 RE!",
            "int a[Maxn + 5];  // 多开 5 格，访问前判边界",
            "原因与自检：下标 `0..99`，统一 `#define Maxn` 多开 5 格。",
            154,
        ),
        (
            "02", "C++ 负数取模陷阱", "amber",
            "pos = (pos - step) % n;       // 可能为负!",
            "pos = (pos - step % n + n) % n;  // 永远非负",
            "原因与自检：出现减法取模，必先 `% n` 再 `+ n`！",
            326,
        ),
        (
            "03", "二维行列下标写反", "violet",
            "cin >> g[j][i];   // n!=m 时直接越界或 WA!",
            "cin >> g[i][j];   // 外层 i=1..n，内层 j=1..m",
            "原因与自检：牢记 `g[行][列]`，别与数学 `(x, y)` 混淆。",
            498,
        ),
    ]
    for num, tit, tone, bad_code, good_code, tip, y in pits:
        add_card(s, 64, y, T.CONTENT_W, 152, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            s, 90, y + 18, 420, num, tit,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_chip(s, 526, y + 20, 74, 34, "反例", tone="pink", size=17)
        _mini_code_strip(s, 610, y + 16, 580, 44, bad_code, tone="pink", size=18)
        add_chip(s, 526, y + 86, 74, 34, "正解", tone="mint", size=17)
        _mini_code_strip(s, 610, y + 82, 580, 44, good_code, tone="mint", size=18)
        add_text(
            s, 94, y + 72, 416, 62, tip,
            size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
        )
    _draw_ftr(s, 34)


# =====================================================================
# Slide 35 · 模拟避坑清单 (2/2)：后 3 大高频坑
# =====================================================================
def slide_35_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "08 · 避坑清单 (2/2)", "模拟题后 3 大高频坑：反例 vs 正解")

    pits = [
        (
            "04", "乘法中间过程爆 int", "pink",
            "long long s = a * a;          // 右边已溢出!",
            "long long s = 1LL * a * a;    // 提前升位",
            "原因与自检：乘积或累加超 20 亿，直接把变量开成 `ll`。",
            154,
        ),
        (
            "05", "字符读入吞换行 / 乱打印", "sky",
            'cout << "ans=";  scanf("%c", &ch);',
            "cin >> ch;  cout << ans << '\\n';  // 自动跳空白",
            "原因与自检：绝不输出提示文字，读字符优先用 `cin`。",
            326,
        ),
        (
            "06", "边遍历边原地修改数组", "mint",
            "g[i][j] = countMine(i, j);    // 污染邻居!",
            "直接 cout 输出，或另开 nxt[][] 存新状态",
            "原因与自检：新值依赖旧邻居时，绝不能原地覆盖原图。",
            498,
        ),
    ]
    for num, tit, tone, bad_code, good_code, tip, y in pits:
        add_card(s, 64, y, T.CONTENT_W, 152, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            s, 90, y + 18, 420, num, tit,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_chip(s, 526, y + 20, 74, 34, "反例", tone="pink", size=17)
        _mini_code_strip(s, 610, y + 16, 580, 44, bad_code, tone="pink", size=18)
        add_chip(s, 526, y + 86, 74, 34, "正解", tone="mint", size=17)
        _mini_code_strip(s, 610, y + 82, 580, 44, good_code, tone="mint", size=18)
        add_text(
            s, 94, y + 72, 416, 62, tip,
            size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
        )
    _draw_ftr(s, 35)


# =====================================================================
# Slide 36 · 本讲核心复盘 & 课后阶梯刷题清单
# =====================================================================
def slide_36_summary(prs):
    s = add_blank_slide(prs)
    _draw_hdr(s, "09 · 总结与练习", "本讲核心复盘 & 课后阶梯刷题清单")

    add_card(s, 64, 154, 560, 400, title="一定要带走的 3 件事", tone="white", accent_left=T.PRIMARY, title_size=23)
    takeaways = [
        ("01", "先看数据范围再敲代码", "牢记 `10^{8}` 法则、`128 MB` 手算与多测清零。", "sky"),
        ("02", "环形移动记住安全取模", "`(pos - step % n + n) % n`，告别负数越界。", "mint"),
        ("03", "二维网格必用方向数组", "`dx/dy` + `inGrid` 或护城河，直通 BFS/DFS。", "violet"),
    ]
    for idx, (num, tit, desc, tone) in enumerate(takeaways):
        yy = 216 + idx * 108
        rh = add_badge_title_row(
            s, 90, yy, 508, num, tit,
            tone=tone, r=19, num_size=17, title_size=22,
        )
        add_text(s, 142, yy + rh + 6, 456, 48, desc, size=19, color=T.TEXT_SUB, line_spacing=1.38)

    add_card(s, 656, 154, 560, 400, title="课后阶梯刷题（洛谷）", tone="white", accent_left=T.TONES["amber"]["strong"], title_size=23)
    add_table(
        s, 680, 214, 512, 314,
        ["题号", "题目名称", "巩固重点"],
        [
            ["P1563", "玩具谜题", "本讲例题 · 环形安全取模"],
            ["P2670", "扫雷游戏", "本讲例题 · 8 方向数组"],
            ["P5731", "蛇形方阵", "进阶 · 二维网格填数"],
            ["P1540", "机器翻译", "拓展 · 状态模拟入门"],
        ],
        col_widths=[108, 148, 256],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )

    add_callout(
        s, 64, 580, T.CONTENT_W, 68,
        "下讲预告 · 第 2 讲《字符串处理与进制转换》：ASCII 与字符桶计数 · `string` 操作 · 任意进制互转",
        tone="sky", size=20,
    )
    _draw_ftr(s, 36)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    slide_01_cover(prs)
    slide_02_roadmap(prs)
    slide_03_algo_features(prs)
    slide_04_cpp_skeleton(prs)
    slide_05_oj_mechanism(prs)
    slide_06_verdicts_1(prs)
    slide_07_verdicts_2(prs)
    slide_08_why_complexity(prs)
    slide_09_calc_complexity_1(prs)
    slide_10_calc_complexity_2(prs)
    slide_11_big_o_rules(prs)
    slide_12_complexity_quiz(prs)
    slide_13_growth_table(prs)
    slide_14_range_cheat(prs)
    slide_15_space_memory(prs)
    slide_16_types_overflow(prs)
    slide_17_fast_io(prs)
    slide_18_multi_test(prs)
    slide_19_sim_mindset(prs)
    slide_20_ring_trap(prs)
    slide_21_safe_mod(prs)
    slide_22_p1563_problem(prs)
    slide_23_p1563_idea(prs)
    slide_24_p1563_code_1(prs)
    slide_25_p1563_code_2(prs)
    slide_26_2d_grid(prs)
    slide_27_dir_array(prs)
    slide_28_bounds(prs)
    slide_29_p2670_problem(prs)
    slide_30_p2670_trace(prs)
    slide_31_p2670_code_1(prs)
    slide_32_p2670_code_2(prs)
    slide_33_sim_extensions(prs)
    slide_34_pitfalls_1(prs)
    slide_35_pitfalls_2(prs)
    slide_36_summary(prs)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
