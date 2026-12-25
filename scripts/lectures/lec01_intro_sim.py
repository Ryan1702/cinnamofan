"""生成第 1 讲 PPTX：算法入门、复杂度与模拟（CinnamoFan 天空浅蓝白主题，20 页）."""

import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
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

TOTAL = 20
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 1 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "01-算法入门、复杂度与模拟.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++ 代码（用于幻灯片展示 + 独立提取编译自测）
# =====================================================================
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
    "    int pos = 0;                 // 初始站在 0 号",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int dir, step;",
    "        cin >> dir >> step;",
    "        if (face[pos] == dir)    // 同向为顺时针",
    "            pos = (pos - step % n + n) % n;",
    "        else                     // 异向为逆时针",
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
    "    {",
    "        int nx = x + dx[k], ny = y + dy[k];",
    "        if (g[nx][ny] == '*')",
    "            cnt++;",
    "    }",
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
    "        {",
    "            if (g[i][j] == '*')",
    "                cout << '*';",
    "            else",
    "                cout << countMine(i, j);",
    "        }",
    "        cout << '\\n';",
    "    }",
    "    return 0;",
    "}",
]


def _draw_ring(slide, cx: float, cy: float, radius: float, labels, active_idx=0, arrow_note=None):
    """画一个 4 节点环形示意图（用于取模与 P1563）."""
    # 背景环
    add_circle(slide, cx, cy, radius, fill=None, border=T.PRIMARY_LIGHT, border_w=2.4)
    # 中心文字
    if arrow_note:
        add_text(
            slide, cx - 72, cy - 28, 144, 56, arrow_note,
            size=15, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            line_spacing=1.3,
        )
    # 节点坐标：0 在下、逆时针 1 右、2 上、3 左（或自定义角度）
    angles = [90, 0, -90, 180]  # 屏幕坐标系：+y 向下
    for i, (ang, txt) in enumerate(zip(angles, labels)):
        rad = math.radians(ang)
        nx = cx + radius * math.cos(rad)
        ny = cy + radius * math.sin(rad)
        is_act = (i == active_idx)
        add_circle(
            slide, nx, ny, 42 if is_act else 40,
            fill="#EBF4FF" if is_act else T.WHITE,
            border=T.PRIMARY if is_act else T.CARD_BORDER,
            border_w=2.6 if is_act else 1.6,
        )
        add_text(
            slide, nx - 38, ny - 26, 76, 52, txt,
            size=14.5, color=T.PRIMARY_DARK if is_act else T.TEXT,
            bold=is_act, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            line_spacing=1.22,
        )


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    # 柔和天蓝/柔粉装饰背景圆
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    # 顶部双色细条
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    # 左侧品牌徽标与标题
    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 01 讲", tone="sky", size=15)

    add_text(
        s, 72, 208, 660, 134,
        "算法入门、复杂度\n与模拟",
        size=52, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 366, 620, 34,
        "Algorithm Basics, Complexity & Simulation",
        size=20, color=T.PRIMARY, bold=False, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 64,
        "学会看数据范围选算法，稳稳写出零出错的模拟程序。\n代码风格朴素直观，零基础也能一眼读懂。",
        size=19, color=T.TEXT_SUB, line_spacing=1.55,
    )

    # 3 个关键词胶囊
    add_chip(s, 72, 536, 152, 38, "10^8 时间规则", tone="sky", size=15)
    add_chip(s, 238, 536, 152, 38, "环形安全取模", tone="mint", size=15)
    add_chip(s, 404, 536, 168, 38, "方向数组网格", tone="violet", size=15)

    add_text(
        s, 72, 642, 600, 30,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=15, color=T.TEXT_MUTED,
    )

    # 右侧主题示意图卡片（输入 -> 算法 -> 输出 + 迷你网格）
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 小流程条（总宽 118*3 + 26*2 = 406，居中于 977 -> x=774）
    add_flow_node(s, 774, 210, 118, 62, "输入", "数据范围", tone="sky", title_size=17, sub_size=13.5)
    add_arrow(s, 894, 241, 916, 241, T.PRIMARY, 2.2)
    add_flow_node(s, 918, 210, 118, 62, "算法", "复杂度评估", tone="violet", title_size=17, sub_size=13.5)
    add_arrow(s, 1038, 241, 1060, 241, T.PRIMARY, 2.2)
    add_flow_node(s, 1062, 210, 118, 62, "输出", "稳过 AC", tone="mint", title_size=17, sub_size=13.5)

    # 迷你扫雷网格示意（3*56 + 2*6 = 180，居中于 977 -> x=887）
    add_text(s, 774, 300, 406, 26, "二维网格 + 8 方向扫描", size=15.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 887, 336,
        [["*", "1", "0"], ["2", "2", "1"], ["1", "*", "1"]],
        cell_size=56, gap=6,
        highlights={(0, 0): "pink", (1, 1): "sky", (2, 1): "pink"},
        font_size=20,
    )
    add_chip(s, 804, 528, 346, 36, "配套两道洛谷经典：P1563 & P2670", tone="amber", size=14.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "认识算法与 OJ", "明白评测流程与 AC / WA / TLE / MLE / RE\n这 5 种常见结果及排查方向。", "sky", 64, 158),
        ("02", "学会估算复杂度", "掌握大 O 记号与 10^8 黄金法则，\n看到数据范围就知道哪种做法能过。", "violet", 656, 158),
        ("03", "环形与安全取模", "处理圆桌、转圈类移动问题，\n用万能公式避开 C++ 负数取模大坑。", "mint", 64, 348),
        ("04", "网格与方向数组", "掌握 `g[行][列]` 坐标系与 `dx[] / dy[]`，\n优雅遍历上下左右和八方向邻居。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 26, 512, num, title,
            tone=tone, r=20, num_size=16, title_size=22,
        )
        add_text(s, x + 80, y + 26 + rh + 10, 452, 68, desc, size=18, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(
        s, 64, 548, T.CONTENT_W, 86,
        "两道配套实战例题：洛谷 P1563《玩具谜题》（环形模拟）  +  洛谷 P2670《扫雷游戏》（二维网格模拟）\n"
        "目标：不仅能看懂代码，更能自己从零把题目翻译成零出错的 C++ 程序。",
        tone="sky", size=17.5,
    )
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_algo_oj(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 算法与评测", "什么是算法？OJ 又是怎么判题的？")

    # 上方流程：算法就像菜谱
    add_text(s, 64, 146, 500, 28, "算法 = 解决问题的一套清晰步骤（像菜谱一样）", size=18, color=T.TEXT, bold=True)
    add_flow_node(s, 64, 188, 250, 74, "输入 Input", "按题目要求读入数据", tone="sky")
    add_arrow(s, 320, 225, 368, 225, T.PRIMARY, 2.5)
    add_flow_node(s, 374, 188, 270, 74, "算法 Algorithm", "有限步、无歧义的计算", tone="violet")
    add_arrow(s, 650, 225, 698, 225, T.PRIMARY, 2.5)
    add_flow_node(s, 704, 188, 250, 74, "输出 Output", "严格按格式打印答案", tone="mint")
    add_arrow(s, 960, 225, 1004, 225, T.PRIMARY, 2.5)
    add_flow_node(s, 1010, 188, 206, 74, "OJ 评测", "多组测试点比对", tone="amber")

    # 下方五态表
    add_text(s, 64, 292, 500, 28, "交题后最常见的 5 种评测结果", size=18, color=T.TEXT, bold=True)
    add_table(
        s, 64, 330, T.CONTENT_W, 250,
        ["缩写", "英文全称", "中文含义", "最常见原因与排查方向"],
        [
            ["AC", "Accepted", "答案正确", "所有测试点均通过，太棒了！"],
            ["WA", "Wrong Answer", "答案错误", "思路有漏洞、漏判边界、输出格式多/少空格"],
            ["TLE", "Time Limit Exceeded", "运行超时", "算法太慢（复杂度过高），或写成了死循环"],
            ["MLE", "Memory Limit Exceeded", "内存超限", "数组开得过大，或递归层数过深爆栈"],
            ["RE", "Runtime Error", "运行错误", "数组越界、除以 0、空指针或栈溢出"],
        ],
        col_widths=[120, 280, 180, 572],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "pink", "amber", "violet", "slate"],
        col_code=[True, False, False, False],
    )
    add_callout(
        s, 64, 602, T.CONTENT_W, 50,
        "小贴士：样例通过 ≠ 一定 AC，OJ 会用你看不到的边界数据和大数据测试你的代码。",
        tone="sky", size=16.5,
    )
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_why_complexity(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 为什么要学复杂度", "同一道题，慢写法和快写法能差出十亿倍")

    add_callout(
        s, 64, 146, T.CONTENT_W, 56,
        "例子：求 `1 + 2 + 3 + ... + n` 的和，其中 `n = 10^9`（10 亿），时间限制 `1 秒`。",
        tone="sky", size=18,
    )

    # 左栏：慢写法 TLE（左右代码框严格等高 h=198）
    add_card(s, 64, 222, 560, 422, title="写法一：老老实实循环相加  ·  TLE", tone="white", accent_top=T.TONES["pink"]["strong"])
    add_code_box(
        s, 84, 274, 520,
        [
            "long long n, sum = 0;",
            "cin >> n;",
            "for (long long i = 1; i <= n; i++)",
            "    sum += i;",
            "cout << sum << '\\n';",
        ],
        title="slow.cpp", hl_lines=[3, 4], size_px=16.5, line_h_px=27, h=198,
    )
    add_card(s, 84, 490, 520, 134, tone="pink", radius=12)
    add_text(s, 106, 504, 476, 32, "操作次数：约 1,000,000,000 次（10^9）", size=18, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 106, 542, 476, 68, "1 秒评测机大约只跑得动 10^8 次简单运算。\n循环 10 亿次需要好几秒 → 必然超时 TLE！", size=16.5, color=T.TEXT, line_spacing=1.5)

    # 右栏：快写法 AC
    add_card(s, 656, 222, 560, 422, title="写法二：等差数列求和公式  ·  AC", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_code_box(
        s, 676, 274, 520,
        [
            "long long n;",
            "cin >> n;",
            "long long sum = n * (n + 1) / 2;",
            "cout << sum << '\\n';",
        ],
        title="fast.cpp", hl_lines=[3], size_px=16.5, line_h_px=27, h=198,
    )
    add_card(s, 676, 490, 520, 134, tone="mint", radius=12)
    add_text(s, 698, 504, 476, 32, "操作次数：只需 3 次（乘、加、除）", size=18, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 698, 542, 476, 68, "不管 n 是 100 还是 10^9，都只算一次。\n耗时不到 0.001 秒 → 稳稳通过 AC！", size=16.5, color=T.TEXT, line_spacing=1.5)

    add_footer(s, 4, TOTAL, LABEL)


def slide_05_big_o(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 大 O 记号", "只看增长趋势：去掉常数与低次项")

    # 左侧：3 个化简卡片
    add_text(s, 64, 146, 460, 28, "大 O 化简三步直觉", size=18, color=T.TEXT, bold=True)
    examples = [
        ("例 1：去掉固定常数", "`3n + 10`  →  `O(n)`", "n 很大时，多出来的 +10 和系数 3 不改变增长量级。", "sky"),
        ("例 2：只留最高次项", "`n^2 + 50n`  →  `O(n^2)`", "n = 1000 时，n^2 = 10^6 远大于 50n = 5×10^4。", "violet"),
        ("例 3：常数量级记 O(1)", "`100 次加法`  →  `O(1)`", "只要运行步数不随 n 变大而增加，都是 O(1)。", "mint"),
    ]
    for idx, (tit, eq, desc, tone) in enumerate(examples):
        y = 186 + idx * 124
        add_card(s, 64, y, 472, 108, tone="white", radius=13, accent_left=T.TONES[tone]["strong"])
        add_text(s, 86, y + 12, 430, 26, tit, size=16.5, color=T.TONES[tone]["text"], bold=True)
        add_text(s, 86, y + 40, 430, 28, eq, size=19, color=T.TEXT, bold=True)
        add_text(s, 86, y + 72, 430, 26, desc, size=14.5, color=T.TEXT_SUB)

    # 右侧：增长对比表
    add_text(s, 566, 146, 600, 28, "常见复杂度在不同 n 下的操作次数对比", size=18, color=T.TEXT, bold=True)
    add_table(
        s, 566, 186, 650, 356,
        ["复杂度", "n = 10", "n = 1,000", "n = 10^5", "典型对应操作"],
        [
            ["O(1)", "1", "1", "1", "公式计算、下标访问"],
            ["O(log n)", "≈ 3", "≈ 10", "≈ 17", "二分查找、快速幂"],
            ["O(n)", "10", "10^3", "10^5", "遍历一遍数组"],
            ["O(n log n)", "≈ 33", "≈ 10^4", "≈ 1.7×10^6", "排序 sort、堆"],
            ["O(n^2)", "100", "10^6", "10^{10}（炸）", "二重循环枚举"],
            ["O(2^n)", "1,024", "天文数字", "无法完成", "子集 DFS 暴力"],
        ],
        col_widths=[122, 92, 114, 132, 190],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "mint", "sky", "sky", "amber", "pink"],
        col_code=[True, False, False, False, False],
        cell_size=15.5,
    )

    add_callout(
        s, 64, 578, T.CONTENT_W, 64,
        "记住增长快慢排序：`O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(n^3) < O(2^n)`",
        tone="sky", size=18,
    )
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_1e8_rule(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 实战第一招", "黄金法则：10^8 规则与「看数据范围猜算法」")

    add_callout(
        s, 64, 146, T.CONTENT_W, 56,
        "经验法则：C++ 在 1 秒时限内，总运算次数控制在 `10^7 ~ 10^8` 以内最稳妥。",
        tone="amber", size=18.5,
    )

    add_table(
        s, 64, 224, T.CONTENT_W, 386,
        ["题目数据范围 n", "1 秒内安全复杂度", "常见对应算法 / 技巧"],
        [
            ["n ≤ 20", "O(2^n) 或 O(n!)", "DFS 暴力搜索、全排列、子集枚举"],
            ["n ≤ 100", "O(n^3) / O(n^4)", "三重循环、Floyd 最短路、简单区间 DP"],
            ["n ≤ 500", "O(n^3)", "Floyd、高斯消元、矩阵类算法"],
            ["n ≤ 5,000", "O(n^2)", "二重循环、简单 DP、枚举区间"],
            ["n ≤ 10^5 ~ 2×10^5", "O(n log n)", "排序、二分、双指针、线段树、堆优化 Dijkstra"],
            ["n ≤ 10^6 ~ 10^7", "O(n)", "前缀和、差分、单调栈/队列、线性筛"],
            ["n ≥ 10^9 ~ 10^{18}", "O(log n) 或 O(1)", "数学公式、二分答案、快速幂"],
        ],
        col_widths=[250, 270, 632],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
        header_size=17,
        cell_size=16.5,
    )

    add_text(
        s, 64, 626, T.CONTENT_W, 30,
        "以后每做一道题，第一件事不是急着敲代码，而是先看题面末尾的「数据范围」再决定写什么复杂度。",
        size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER,
    )
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_space_types(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 空间与数据类型", "算清内存、防爆 int，是稳过题的基本功")

    # 左栏：空间估算
    add_card(s, 64, 152, 560, 274, title="内存上限怎么算？（以 128 MB 为例）", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 86, 206, 516, 206,
        [
            "一个 `int` 占 **4 字节**（约 4B）",
            "`1 MB ≈ 10^6 字节`  →  可存约 **25 万个** `int`",
            "`128 MB` 最多约 **3×10^7 个** `int`",
            "安全建议：二维数组 `a[5000][5000]` 约占 **100 MB**，再多就会 MLE！",
        ],
        size=17.5, space_after=12,
    )

    # 右栏：常见数据类型
    add_card(s, 656, 152, 560, 274, title="最常用数据类型与安全范围", tone="white", accent_top=T.TONES["violet"]["strong"])
    add_table(
        s, 678, 204, 516, 200,
        ["类型", "字节", "大约数值范围"],
        [
            ["int", "4", "−2×10^9 ~ 2×10^9（21 亿）"],
            ["long long", "8", "−9×10^{18} ~ 9×10^{18}"],
            ["double", "8", "小数，约 15 位有效数字"],
            ["char / bool", "1", "单个字符 / 真或假"],
        ],
        col_widths=[136, 76, 304],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        col_code=[True, True, False],
        cell_size=15.5,
    )

    # 下方两个实战习惯卡
    add_card(s, 64, 452, 560, 186, title="好习惯 1：大数组放全局 + 多开 5 格", tone="sky", radius=14)
    add_code_box(
        s, 86, 502, 516,
        [
            "#define Maxn 100000",
            "int a[Maxn + 5];    // 自动清零 + 防越界",
        ],
        title="global_array.cpp", size_px=15.5, line_h_px=26, head_h=30, pad_y=12, show_ln=False,
    )

    add_card(s, 656, 452, 560, 186, title="好习惯 2：乘法/累加随时防爆 int", tone="pink", radius=14)
    add_text(
        s, 678, 506, 516, 114,
        "两个 `10^5` 相乘就达到 `10^{10}`，已超 `int` 上限（约 `2×10^9`）！\n"
        "只要答案可能超过 20 亿，统一写 `typedef long long ll;`。",
        size=17, color=T.TEXT, line_spacing=1.58,
    )
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_simulation(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 模拟算法入门", "什么是模拟？—— 题目怎么说，代码就怎么做")

    add_text(
        s, 64, 148, T.CONTENT_W, 34,
        "模拟没有神秘的数学定理，核心考验的是「把文字规则精准翻译成无 Bug 代码」的能力。",
        size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER,
    )

    # 三步流程图
    add_flow_node(s, 64, 210, 344, 126, "第 1 步：抽象状态", "用什么变量/数组记录世界？\n（如位置 `pos`、棋盘 `g[][]`）", tone="sky", title_size=21, sub_size=15.5)
    add_arrow(s, 418, 273, 458, 273, T.PRIMARY, 3.0)
    add_flow_node(s, 468, 210, 344, 126, "第 2 步：按指令更新", "读入每一步操作后\n哪些状态发生变化？怎么算？", tone="violet", title_size=21, sub_size=15.5)
    add_arrow(s, 822, 273, 862, 273, T.PRIMARY, 3.0)
    add_flow_node(s, 872, 210, 344, 126, "第 3 步：处理边界", "绕圈越界怎么办？\n二维出界、负数取模怎么办？", tone="mint", title_size=21, sub_size=15.5)

    # 下面两张对比卡
    add_card(s, 64, 382, 560, 232, title="适合直接模拟的信号", tone="white", accent_left=T.TONES["mint"]["strong"])
    add_bullets(
        s, 88, 434, 512, 162,
        [
            "题面给出**明确的操作规则或流程**",
            "数据范围不大，按规则跑一遍满足 `10^8` 规则",
            "常见题型：环形报数、机器人行走、棋盘、日程计算",
        ],
        size=17.5, space_after=14,
    )

    add_card(s, 656, 382, 560, 232, title="本讲重点掌握的两个模拟利器", tone="white", accent_left=T.PRIMARY)
    rh1 = add_badge_title_row(
        s, 686, 442, 506, "1", "技巧一：环形编号与安全取模",
        tone="sky", r=16, num_size=14.5, title_size=17.5,
    )
    add_text(s, 732, 442 + rh1 + 3, 460, 28, "应对圆桌、钟表、顺/逆时针转圈（例题 P1563）", size=15.5, color=T.TEXT_SUB)
    rh2 = add_badge_title_row(
        s, 686, 524, 506, "2", "技巧二：二维网格与方向数组 `dx[] / dy[]`",
        tone="violet", r=16, num_size=14.5, title_size=17.5,
    )
    add_text(s, 732, 524 + rh2 + 3, 460, 28, "应对棋盘、地图、邻居统计（例题 P2670）", size=15.5, color=T.TEXT_SUB)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_ring_mod(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 模拟技巧一", "环形编号与安全取模：别被负数坑了")

    # 左侧圆环图
    add_card(s, 64, 152, 480, 488, title="把 n 个位置编成 0 ~ n−1", tone="white", accent_top=T.PRIMARY)
    _draw_ring(
        s, 304, 382, 134,
        ["0 号", "1 号", "2 号", "3 号"],
        active_idx=0,
        arrow_note="n = 4\n绕一圈回到 0",
    )
    add_chip(s, 114, 574, 380, 38, "向前走 +1：3 → (3 + 1) % 4 = 0", tone="mint", size=15)

    # 右侧：规则 + 坑 + 万能公式
    add_card(s, 574, 152, 642, 152, title="向右（+step）走很直观", tone="white", accent_left=T.TONES["mint"]["strong"])
    add_code_box(
        s, 598, 202, 594,
        ["pos = (pos + step) % n;   // 只要 pos 与 step 非负，直接取模"],
        title="forward.cpp", size_px=15.5, line_h_px=26, head_h=30, pad_y=12, show_ln=False,
    )

    add_card(s, 574, 326, 642, 152, title="坑点：C++ 里负数取模结果还是负数！", tone="pink", radius=14)
    add_text(
        s, 598, 376, 594, 86,
        "站在 `0 号` 往回退 `1 步`：`(0 - 1) % 4 = -1`（不是 `3`！），\n"
        "紧接着访问 `name[-1]` 就会发生 **数组越界 / RE**！",
        size=17.5, color=T.TEXT, line_spacing=1.55,
    )

    add_card(s, 574, 500, 642, 140, title="零出错万能安全取模公式", tone="sky", radius=14)
    add_code_box(
        s, 598, 548, 594,
        ["pos = (pos - step % n + n) % n;  // 先压到 0~n-1 再加 n"],
        title="safe_mod.cpp", hl_lines=[1], size_px=14.8, line_h_px=26, head_h=28, pad_y=12, show_ln=False,
    )
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_p1563_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题一 · 题面", "洛谷 P1563 · 玩具谜题（先读题思考）")

    # 左侧：简明题面 + 数据范围
    add_card(s, 64, 152, 650, 488, title="题目描述", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 206, 602, 240,
        [
            "有 `n` 个玩具小人围成一个圆圈（按**逆时针**编号 `0 ~ n−1`），每个小人要么**朝向圈内（0）**，要么**朝向圈外（1）**，并有一个职业名称。",
            "接下来有 `m` 条指令，每条给出方向 `dir`（`0` 表示向左数，`1` 表示向右数）和步数 `step`。",
            "从 `0 号` 小人出发，按顺序执行全部指令，问**最后停在哪个小人**身上？",
        ],
        size=17.5, space_after=14, line_spacing=1.5,
    )
    add_callout(
        s, 88, 466, 602, 66,
        "数据范围：`1 ≤ n, m ≤ 10^5`，`1 ≤ step < n`（仍建议先 `% n` 防多圈）",
        tone="amber", size=15.5,
    )
    add_text(
        s, 88, 558, 602, 58,
        "思考 1 分钟：\n为什么同样是「向左数」，朝内和朝外的人走的方向不一样？",
        size=17.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.5,
    )

    # 右侧：简化样例环形示意图（逆时针编号 0~3）
    add_card(s, 744, 152, 472, 488, title="小样例示意（4 人围圈）", tone="white", accent_top=T.TONES["mint"]["strong"])
    _draw_ring(
        s, 980, 368, 114,
        ["0: 内\nzhao", "1: 外\nqian", "2: 外\nsun", "3: 内\nli"],
        active_idx=0,
        arrow_note="逆时针编号\n0→1→2→3",
    )
    add_card(s, 770, 534, 420, 88, tone="sky", radius=12)
    add_text(
        s, 790, 543, 380, 70,
        "样例指令：从 `0`（朝内）出发\n"
        "第 1 步：`dir=0（左）, step=1` → 往哪走？\n"
        "第 2 步：`dir=1（右）, step=2` → 最终到谁？",
        size=15, color=T.TEXT, line_spacing=1.42,
    )
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p1563_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题一 · 思路拆解", "一张 2×2 表，把 4 种情况压缩成 1 个判断")

    add_text(s, 64, 146, 700, 28, "设小人按「逆时针」编号 0, 1, ..., n−1：", size=18, color=T.TEXT, bold=True)
    add_table(
        s, 64, 180, 1152, 214,
        ["当前小人朝向 face", "指令方向 dir", "实际沿着圈怎么走", "下标 pos 变化"],
        [
            ["0（朝圈内）", "0（向左数）", "顺时针（看表盘：右边是逆时针）", "pos − step"],
            ["0（朝圈内）", "1（向右数）", "逆时针（和编号增长方向一致）", "pos + step"],
            ["1（朝圈外）", "0（向左数）", "逆时针（转身了，左右对调！）", "pos + step"],
            ["1（朝圈外）", "1（向右数）", "顺时针（转身了，左右对调！）", "pos − step"],
        ],
        col_widths=[250, 220, 442, 240],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["pink", "mint", "mint", "pink"],
        col_code=[False, False, False, True],
        cell_size=16.5,
    )

    # 下方两张严格等高卡片（y=418, h=226 -> 底边 644，留 28px 余量，左右徽标行完全对称）
    add_card(s, 64, 418, 550, 226, title="一眼发现规律！", tone="sky", radius=14, accent_left=T.PRIMARY)
    rh_l1 = add_badge_title_row(
        s, 90, 470, 502, "−", "当 `face == dir`（都是 0 或都是 1）",
        tone="pink", r=15, num_size=15, title_size=16.5,
    )
    add_text(s, 134, 470 + rh_l1 + 2, 458, 30, "顺时针走：**下标减小**（`pos - step`）", size=16.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    rh_l2 = add_badge_title_row(
        s, 90, 550, 502, "+", "当 `face != dir`（一个 0 一个 1）",
        tone="mint", r=15, num_size=15, title_size=16.5,
    )
    add_text(s, 134, 550 + rh_l2 + 2, 458, 30, "逆时针走：**下标增大**（`pos + step`）", size=16.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 644, 418, 572, 226, title="手推上页小样例（n = 4）", tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    rh_r1 = add_badge_title_row(
        s, 670, 470, 524, "1", "`pos=0, face=0, dir=0`（相同，减！）",
        tone="pink", r=15, num_size=14, title_size=16.5,
    )
    add_text(s, 714, 470 + rh_r1 + 2, 480, 30, "`pos = (0 - 1 + 4) % 4 = 3`（到达 `li`）", size=16.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    rh_r2 = add_badge_title_row(
        s, 670, 550, 524, "2", "`pos=3, face=0, dir=1`（不同，加！）",
        tone="mint", r=15, num_size=14, title_size=16.5,
    )
    add_text(s, 714, 550 + rh_r2 + 2, 480, 30, "`pos = (3 + 2) % 4 = 1`（最终到达 `qian`）", size=16.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p1563_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题一 · 完整代码", "P1563 玩具谜题：朴素可提交 C++17 代码")

    add_code_box(
        s, 64, 144, 738, P1563_CODE,
        title="P1563.cpp", hl_lines=[17, 18, 20], size_px=14.4, line_h_px=19.6, head_h=28, pad_y=9,
    )

    # 右侧要点卡片（底边与左代码框对齐到 y=652）
    add_card(s, 830, 144, 386, 148, title="复杂度分析", tone="mint", radius=14)
    add_bullets(
        s, 852, 192, 342, 88,
        [
            "时间复杂度：`O(n + m)`",
            "空间复杂度：`O(n)`",
            "`n, m ≤ 10^5`，稳稳 1 秒内 AC",
        ],
        size=15.5, space_after=7,
    )

    add_card(s, 830, 310, 386, 212, title="读代码时注意这 3 点", tone="white", accent_left=T.PRIMARY)
    add_bullets(
        s, 852, 360, 342, 150,
        [
            "下标从 `0` 开始，恰好匹配**取模结果 `0 ~ n−1`**",
            "第 18 行先 `step % n` 再 `+ n`，结果永远非负",
            "用 `'\\n'` 换行比 `endl` 更快",
        ],
        size=15.0, space_after=10, line_spacing=1.38,
    )

    add_callout(
        s, 830, 540, 386, 120,
        "小提示：本题 `n, m ≤ 10^5`，普通 `cin` 够用；若遇 `10^6` 级读入可加快速 IO。",
        tone="amber", size=15.0, bold=False, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_2d_grid(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 模拟技巧二", "二维网格坐标系：行向下 i、列向右 j")

    # 左：3x4 网格坐标示意图
    add_card(s, 64, 152, 540, 480, title="二维数组 `g[i][j]` 的真实摆放方向", tone="white", accent_top=T.PRIMARY)
    add_grid(
        s, 128, 232,
        [
            ["(1,1)", "(1,2)", "(1,3)", "(1,4)"],
            ["(2,1)", "(2,2)", "(2,3)", "(2,4)"],
            ["(3,1)", "(3,2)", "(3,3)", "(3,4)"],
        ],
        cell_size=82, gap=8,
        highlights={(1, 1): "sky", (0, 1): "mint", (2, 1): "mint", (1, 0): "mint", (1, 2): "mint"},
        row_labels=["i=1", "i=2", "i=3"],
        col_labels=["j=1", "j=2", "j=3", "j=4"],
        font_size=16, label_size=13.5,
    )
    add_callout(
        s, 94, 546, 480, 62,
        "易错：`g[行][列]`！向下是 `i+1`，向右是 `j+1`，\n**千万不要和数学里的 (x, y) 平面直角坐标搞混！**",
        tone="pink", size=15,
    )

    # 右：四方向 vs 八方向
    add_card(s, 636, 152, 580, 230, title="四方向邻居（上下左右）", tone="white", accent_left=T.TONES["mint"]["strong"])
    add_grid(
        s, 666, 206,
        [["", "↑", ""], ["←", "中", "→"], ["", "↓", ""]],
        cell_size=46, gap=5,
        highlights={(1, 1): "sky", (0, 1): "mint", (2, 1): "mint", (1, 0): "mint", (1, 2): "mint"},
        font_size=18,
    )
    add_text(
        s, 846, 218, 344, 134,
        "迷宫行走、洪水填充、\n上下左右相邻统计。\n\n邻居坐标：\n`(i−1,j) (i+1,j) (i,j−1) (i,j+1)`",
        size=16, color=T.TEXT_SUB, line_spacing=1.45,
    )

    add_card(s, 636, 402, 580, 230, title="八方向邻居（含四个斜角）", tone="white", accent_left=T.TONES["violet"]["strong"])
    add_grid(
        s, 666, 456,
        [["↖", "↑", "↗"], ["←", "中", "→"], ["↙", "↓", "↘"]],
        cell_size=46, gap=5,
        highlights={(1, 1): "sky", (0, 0): "violet", (0, 1): "violet", (0, 2): "violet",
                    (1, 0): "violet", (1, 2): "violet", (2, 0): "violet", (2, 1): "violet", (2, 2): "violet"},
        font_size=18,
    )
    add_text(
        s, 846, 470, 344, 130,
        "扫雷周围统计、八方向水坑、\n国王走棋等题目。\n\n写 8 个 if 太容易漏抄！\n下一页看优雅写法 →",
        size=16, color=T.TEXT_SUB, line_spacing=1.45,
    )
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_dir_array(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 方向数组", "用 `dx[] / dy[]` 代替 8 个容易写错的 if")

    # 左栏：笨办法（左右代码框严格等高 h=264）
    add_card(s, 64, 152, 520, 486, title="笨办法：手写 8 个 if（容易漏/写反）", tone="white", accent_top=T.TONES["pink"]["strong"])
    add_code_box(
        s, 84, 204, 480,
        [
            "if (g[i - 1][j - 1] == '*') cnt++;",
            "if (g[i - 1][j] == '*') cnt++;",
            "if (g[i - 1][j + 1] == '*') cnt++;",
            "if (g[i][j - 1] == '*') cnt++;",
            "if (g[i][j + 1] == '*') cnt++;",
            "if (g[i + 1][j - 1] == '*') cnt++;",
            "if (g[i + 1][j] == '*') cnt++;",
            "if (g[i + 1][j + 1] == '*') cnt++;",
        ],
        title="messy.cpp", size_px=15.0, line_h_px=26, head_h=32, pad_y=12, h=264,
    )
    add_callout(
        s, 84, 496, 480, 114,
        "一旦题目改成「还要判断越界」或「马走日 8 个方向」，\n手写 8 个分支会变得又长又难查错！",
        tone="pink", size=16.5,
    )

    # 右栏：方向数组 + 3x3 偏移图
    add_card(s, 616, 152, 600, 486, title="好办法：定义方向数组 `dx[] / dy[]`", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_code_box(
        s, 636, 204, 560,
        [
            "int dx[8] = {-1, -1, -1, 0, 0, 1, 1, 1};",
            "int dy[8] = {-1, 0, 1, -1, 1, -1, 0, 1};",
            "for (int k = 0; k < 8; k++)",
            "{",
            "    int nx = x + dx[k], ny = y + dy[k];",
            "    if (g[nx][ny] == '*')",
            "        cnt++;",
            "}",
        ],
        title="direction.cpp", hl_lines=[1, 2, 5], size_px=15.0, line_h_px=26, head_h=32, pad_y=12, h=264,
    )
    # 偏移九宫格（左侧说明严格对齐第 1 行与第 2~3 行）
    add_text(s, 636, 482, 198, 39, "8 个 (dx, dy) 一一对应：", size=15.0, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    for r, row in enumerate([
        ["(-1,-1)", "(-1, 0)", "(-1,+1)"],
        ["( 0,-1)", "中心", "( 0,+1)"],
        ["(+1,-1)", "(+1, 0)", "(+1,+1)"],
    ]):
        for c, val in enumerate(row):
            cx = 842 + c * 118
            ry = 482 + r * 46
            is_mid = (r == 1 and c == 1)
            shp = add_rect(
                s, cx, ry, 108, 39,
                fill=T.SKY_TINT if is_mid else "#F4F8FE",
                border=T.PRIMARY if is_mid else T.CARD_BORDER,
                border_w=1.8 if is_mid else 1.2, radius=8,
            )
            tf = shp.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            from ppt_kit.components import add_mixed_runs
            add_mixed_runs(p, val, size_px=14.5, color=T.PRIMARY_DARK if is_mid else T.TEXT, bold=is_mid, latin_family=T.F_CODE)
    add_text(s, 636, 528, 198, 85, "循环 k = 0..7\n每次只改一处\n以后 BFS/DFS 全靠它！", size=15, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_bounds(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 边界防护", "网格不越界的两种零出错写法")

    # 左栏：显式边界判断
    add_card(s, 64, 152, 560, 480, title="写法一：显式判断边界（最通用，推荐必会）", tone="white", accent_top=T.PRIMARY)
    add_code_box(
        s, 84, 206, 520,
        [
            "int nx = x + dx[k], ny = y + dy[k];",
            "if (nx < 1 || nx > n || ny < 1 || ny > m)",
            "    continue;   // 走出地图了，直接跳过",
            "if (g[nx][ny] == '*')",
            "    cnt++;",
        ],
        title="check_bound.cpp", hl_lines=[2, 3], size_px=15.5, line_h_px=27,
    )
    add_bullets(
        s, 86, 404, 516, 198,
        [
            "**适用场景**：迷宫寻路、DFS、BFS、任何需要严格区分「墙」和「出界」的题",
            "**写反风险提醒**：先写 `nx` 对照行数 `n`，`ny` 对照列数 `m`",
            "**注意短路顺序**：一定要把越界判断写在访问 `g[nx][ny]` 的**前面**",
        ],
        size=16.5, space_after=14, line_spacing=1.45,
    )

    # 右栏：护城河技巧
    add_card(s, 656, 152, 560, 480, title="写法二：1-indexed + 一圈「护城河」", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_text(s, 680, 202, 512, 28, "全局数组自动初始化为 0（字符 `'\\0'`，不等于 `'*'`）", size=15.5, color=T.TEXT_SUB)
    add_grid(
        s, 806, 240,
        [
            ["0", "0", "0", "0", "0"],
            ["0", "*", "?", "?", "0"],
            ["0", "?", "*", "?", "0"],
            ["0", "?", "?", "?", "0"],
            ["0", "0", "0", "0", "0"],
        ],
        cell_size=48, gap=5,
        highlights={
            (0, 0): "slate", (0, 1): "slate", (0, 2): "slate", (0, 3): "slate", (0, 4): "slate",
            (4, 0): "slate", (4, 1): "slate", (4, 2): "slate", (4, 3): "slate", (4, 4): "slate",
            (1, 0): "slate", (2, 0): "slate", (3, 0): "slate",
            (1, 4): "slate", (2, 4): "slate", (3, 4): "slate",
            (1, 1): "pink", (2, 2): "pink",
        },
        font_size=16,
    )
    add_callout(
        s, 680, 520, 512, 88,
        "真实数据放在 `1..n, 1..m`，外围多留一圈安全缓冲，\n直接访问 `g[nx][ny]` 也绝不越界！",
        tone="mint", size=16.0,
    )
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_p2670_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题二 · 题面", "洛谷 P2670 · 扫雷游戏（先读题思考）")

    # 左侧：题面
    add_card(s, 64, 152, 578, 480, title="题目描述", tone="white", accent_top=T.PRIMARY)
    add_bullets(
        s, 88, 206, 530, 250,
        [
            "给定一个 `n` 行 `m` 列的雷区地图，仅包含两种字符：",
            "`*` 表示该格子**是地雷**；",
            "`?` 表示该格子**不是地雷**。",
            "请输出同等大小的雷区结果：地雷格仍输出 `*`；非地雷格输出它**周围 8 个格子中地雷的数量**（0~8）。",
        ],
        size=17.5, space_after=14, line_spacing=1.5,
    )
    add_callout(
        s, 88, 488, 530, 62,
        "数据范围：`1 ≤ n, m ≤ 100`",
        tone="amber", size=17,
    )
    add_text(
        s, 88, 566, 530, 44,
        "思考：如果原地把 `?` 改成数字，会影响后续格子的统计吗？",
        size=16, color=T.PRIMARY_DARK, bold=True,
    )

    # 右侧：样例输入 -> 输出网格对照（对称居中于右卡 center=944）
    add_card(s, 672, 152, 544, 480, title="样例输入  →  样例输出（3 × 3）", tone="white", accent_top=T.TONES["mint"]["strong"])
    add_text(s, 716, 214, 180, 26, "输入地图 g", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 716, 250,
        [["*", "?", "?"], ["?", "?", "?"], ["?", "*", "?"]],
        cell_size=56, gap=6,
        highlights={(0, 0): "pink", (2, 1): "pink"},
        font_size=22,
    )
    add_arrow(s, 912, 340, 976, 340, T.PRIMARY, 3.0)
    add_text(s, 992, 214, 180, 26, "输出答案", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 992, 250,
        [["*", "1", "0"], ["2", "2", "1"], ["1", "*", "1"]],
        cell_size=56, gap=6,
        highlights={(0, 0): "pink", (2, 1): "pink", (0, 1): "mint", (0, 2): "mint",
                    (1, 0): "mint", (1, 1): "mint", (1, 2): "mint", (2, 0): "mint", (2, 2): "mint"},
        font_size=22,
    )
    add_card(s, 700, 476, 488, 128, title="格式注意", tone="sky", radius=14, accent_left=T.PRIMARY, title_size=17)
    add_bullets(
        s, 724, 520, 444, 74,
        [
            "输入和输出每行字符之间都**没有空格**",
            "用 `char g[i][j]` 读入，`cin` 会自动跳过换行符",
        ],
        size=15.0, space_after=8, line_spacing=1.35,
    )
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p2670_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题二 · 手推演练", "逐格扫描：看看中心格 (2, 2) 怎么算出 2")

    # 3 步快照卡片
    steps = [
        ("STEP 1 · 判断自身", (1, 1), "sky", "中心 `(2, 2)` 是 `?`\n不是地雷 → 开始数周围 8 格"),
        ("STEP 2 · 扫描 8 个邻居", (1, 1), "amber", "命中两个地雷：\n左上 `(1, 1)` 和 正下 `(3, 2)`"),
        ("STEP 3 · 直接输出答案", (1, 1), "mint", "`cnt = 2` → 直接 `cout << 2`\n不修改原数组 `g[][]`！"),
    ]
    for idx, (st_title, focus, tone, desc) in enumerate(steps):
        x = 64 + idx * 394
        add_card(s, x, 158, 366, 378, title=st_title, tone="white", accent_top=T.TONES[tone]["strong"])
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
        # 网格总宽 = 46(row label) + 3*62 + 2*6 = 244；卡宽 366 -> 视觉居中偏移 x+46
        add_grid(
            s, x + 46, 224, vals,
            cell_size=62, gap=6, highlights=hl,
            row_labels=["1", "2", "3"], col_labels=["1", "2", "3"],
            font_size=22, label_size=13.5,
        )
        add_text(
            s, x + 22, 456, 322, 64, desc,
            size=16, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
        )

    add_callout(
        s, 64, 566, T.CONTENT_W, 74,
        "为什么不用再开一个答案数组？因为我们只在 `g[][]` 上**读**，算出 `cnt` 后直接打印，\n原地图从头到尾没被改过，完全不存在「原地修改污染」问题！",
        tone="mint", size=17.5,
    )
    add_footer(s, 17, TOTAL, LABEL)


def build_slide_18_p2670_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题二 · 完整代码", "P2670 扫雷游戏：函数拆分 + 护城河写法")

    left_lines = P2670_CODE[:18]   # 头文件、全局变量、dx/dy、countMine
    right_lines = P2670_CODE[18:]  # main（无缝接在 countMine 之后，函数间不空行）

    add_text(s, 64, 140, 560, 24, "前半段：全局地图、方向数组与 countMine 函数", size=15.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 64, 168, 562, left_lines,
        title="P2670.cpp  (1/2)", hl_lines=[6, 7, 13, 14, 15],
        size_px=14.5, line_h_px=19.8, head_h=28, pad_y=9, start_ln=1, h=408,
    )

    add_text(s, 656, 140, 560, 24, "后半段：主函数 main（紧接上面，函数间不空行）", size=15.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 656, 168, 560, right_lines,
        title="P2670.cpp  (2/2)", hl_lines=[11, 12, 13, 14],
        size_px=14.5, line_h_px=19.1, head_h=28, pad_y=8, start_ln=19, h=408,
    )

    # 下方复杂度与要点条
    add_callout(
        s, 64, 594, 562, 60,
        "复杂度：每个格子最多查 8 个邻居 → 时间 `O(nm)`，空间 `O(nm)`",
        tone="mint", size=15.5,
    )
    add_callout(
        s, 656, 594, 560, 60,
        "把「数雷」拆成独立函数 `countMine(x, y)`，逻辑更清爽、好查错！",
        tone="sky", size=15.5,
    )
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "模拟题最容易丢分的 6 个坑，交题前逐条自检")

    pitfalls = [
        ("01", "数组越界 / 开小", "全局数组统一开 `[Maxn + 5]`；访问 `g[nx][ny]` 前先确认下标合法。", "pink"),
        ("02", "C++ 负数取模", "`(-1) % n` 结果是 `-1` 不是 `n−1`！后退一律写 `(pos - step % n + n) % n`。", "amber"),
        ("03", "行列下标写反", "二维数组永远是 `g[行][列]`，对应 `n` 行 `m` 列，别和数学 `(x, y)` 混。", "violet"),
        ("04", "整数乘法爆 int", "`int` 上限约 `2×10^9`；涉及累加、面积、乘积时果断用 `long long`。", "pink"),
        ("05", "字符读入吞空格/换行", "用 `cin >> ch` 会自动跳过空格和换行；只有需要读空格本身时才用 `getline`。", "sky"),
        ("06", "边遍历边原地修改", "如果新值依赖邻居的旧值（如生命游戏），要另开新数组存结果，不能边算边覆盖。", "mint"),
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
            tone=tone, r=18, num_size=15.5, title_size=19,
        )
        add_text(s, x + 24, y + 26 + rh + 14, cw - 48, 96, desc, size=16.5, color=T.TEXT_SUB, line_spacing=1.52)

    add_text(
        s, 64, 622, T.CONTENT_W, 30,
        "遇到 WA / RE 不要慌：拿一个 3×3 的极小样例在草稿纸上手跑一遍，90% 的 Bug 立马现形！",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER,
    )
    add_footer(s, 19, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 总结与练习", "本讲小结 & 课后巩固刷题清单")

    # 左栏：3 条核心带走
    add_card(s, 64, 158, 560, 396, title="这一讲一定要带走的 3 件事", tone="white", accent_left=T.PRIMARY)
    takeaways = [
        ("01", "先看数据范围再写代码", "牢记 1 秒 `10^8` 规则和 `int / long long` 边界，养成算完复杂度再动手的习惯。", "sky"),
        ("02", "环形移动记住安全取模", "`(pos - step % n + n) % n`，彻底告别负数下标越界。", "mint"),
        ("03", "二维网格必用方向数组", "`dx[] / dy[]` + 边界判断或护城河，代码更短、更稳、直接衔接后续 BFS/DFS。", "violet"),
    ]
    for idx, (num, tit, desc, tone) in enumerate(takeaways):
        yy = 216 + idx * 108
        rh = add_badge_title_row(
            s, 90, yy, 508, num, tit,
            tone=tone, r=18, num_size=15, title_size=18.5,
        )
        add_text(s, 140, yy + rh + 4, 458, 56, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.42)

    # 右栏：课后巩固题单
    add_card(s, 656, 158, 560, 396, title="课后推荐刷题（洛谷）", tone="white", accent_left=T.TONES["amber"]["strong"])
    add_table(
        s, 680, 212, 512, 314,
        ["题号", "题目名称", "巩固重点"],
        [
            ["P1563", "玩具谜题", "本讲例题 · 环形安全取模"],
            ["P2670", "扫雷游戏", "本讲例题 · 8 方向数组"],
            ["P5731", "蛇形方阵", "二维网格填数模拟"],
            ["P1540", "机器翻译", "队列与状态模拟入门"],
        ],
        col_widths=[110, 156, 246],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
        cell_size=16,
    )

    # 底部下讲预告
    add_callout(
        s, 64, 580, T.CONTENT_W, 66,
        "下一讲预告 · 第 2 讲《字符串处理与进制转换》：ASCII 与字符桶计数 · `string` 常用操作 · 任意进制互转",
        tone="sky", size=17.5,
    )
    add_footer(s, 20, TOTAL, LABEL)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    slide_01_cover(prs)
    slide_02_roadmap(prs)
    slide_03_algo_oj(prs)
    slide_04_why_complexity(prs)
    slide_05_big_o(prs)
    slide_06_1e8_rule(prs)
    slide_07_space_types(prs)
    slide_08_simulation(prs)
    slide_09_ring_mod(prs)
    slide_10_p1563_problem(prs)
    slide_11_p1563_idea(prs)
    slide_12_p1563_code(prs)
    slide_13_2d_grid(prs)
    slide_14_dir_array(prs)
    slide_15_bounds(prs)
    slide_16_p2670_problem(prs)
    slide_17_p2670_trace(prs)
    build_slide_18_p2670_code(prs)
    slide_19_pitfalls(prs)
    slide_20_summary(prs)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
