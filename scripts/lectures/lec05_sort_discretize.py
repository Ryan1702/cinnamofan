"""生成第 5 讲 PPTX：排序算法、自定义规则与离散化（CinnamoFan 天空浅蓝白主题，20 页）."""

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

TOTAL = 21
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 5 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "05-排序算法、自定义规则与离散化.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1908_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 500000",
    "using namespace std;",
    "typedef long long ll;",
    "int a[Maxn + 5], tmp[Maxn + 5];",
    "ll ans = 0;",
    "void msort(int l, int r)",
    "{",
    "    if (l >= r)",
    "        return;",
    "    int mid = (l + r) >> 1;",
    "    msort(l, mid);",
    "    msort(mid + 1, r);",
    "    int i = l, j = mid + 1, k = l;",
    "    while (i <= mid && j <= r)",
    "    {",
    "        if (a[i] <= a[j])",
    "            tmp[k++] = a[i++];",
    "        else",
    "        {",
    "            tmp[k++] = a[j++];",
    "            ans += mid - i + 1;",
    "        }",
    "    }",
    "    while (i <= mid)",
    "        tmp[k++] = a[i++];",
    "    while (j <= r)",
    "        tmp[k++] = a[j++];",
    "    for (int t = l; t <= r; t++)",
    "        a[t] = tmp[t];",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    scanf(\"%d\", &n);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &a[i]);",
    "    msort(1, n);",
    "    printf(\"%lld\\n\", ans);",
    "    return 0;",
    "}",
]

QSORT_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "void qsort(int l, int r)",
    "{",
    "    if (l >= r)",
    "        return;",
    "    int x = a[(l + r) >> 1];",
    "    int i = l - 1, j = r + 1;",
    "    while (i < j)",
    "    {",
    "        do",
    "            i++;",
    "        while (a[i] < x);",
    "        do",
    "            j--;",
    "        while (a[j] > x);",
    "        if (i < j)",
    "            swap(a[i], a[j]);",
    "    }",
    "    qsort(l, j);",
    "    qsort(j + 1, r);",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    scanf(\"%d\", &n);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &a[i]);",
    "    qsort(1, n);",
    "    for (int i = 1; i <= n; i++)",
    "        printf(\"%d%c\", a[i], i == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

P1093_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 305",
    "using namespace std;",
    "struct Stu",
    "{",
    "    int id, ch, ma, en, tot;",
    "} s[Maxn + 5];",
    "bool cmp(const Stu &x, const Stu &y)",
    "{",
    "    if (x.tot != y.tot)",
    "        return x.tot > y.tot;",
    "    if (x.ch != y.ch)",
    "        return x.ch > y.ch;",
    "    return x.id < y.id;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> s[i].ch >> s[i].ma >> s[i].en;",
    "        s[i].id = i;",
    "        s[i].tot = s[i].ch + s[i].ma + s[i].en;",
    "    }",
    "    sort(s + 1, s + n + 1, cmp);",
    "    for (int i = 1; i <= 5; i++)",
    "        cout << s[i].id << ' ' << s[i].tot << '\\n';",
    "    return 0;",
    "}",
]

DISCRETIZE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5], b[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        b[i] = a[i];",
    "    }",
    "    sort(b + 1, b + n + 1);",
    "    int m = unique(b + 1, b + n + 1) - (b + 1);",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int id = lower_bound(b + 1, b + m + 1, a[i]) - b;",
    "        cout << id << (i == n ? '\\n' : ' ');",
    "    }",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 05 讲", tone="sky", size=15)

    add_text(
        s, 72, 208, 660, 134,
        "排序算法、自定义\n规则与离散化",
        size=48, color=T.TEXT, bold=True, line_spacing=1.24,
    )
    add_text(
        s, 72, 368, 620, 34,
        "Sorting, Custom Comparators & Discretization",
        size=19.5, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 64,
        "从朴素排序到归并逆序对与快排分治，掌握考场神器\n`std::sort`、`cmp` 规则，以及压缩大值域的离散化。",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.55,
    )

    add_chip(s, 72, 536, 152, 38, "归并与逆序对", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "快排与 sort", tone="mint", size=15)
    add_chip(s, 408, 536, 158, 38, "坐标离散化", tone="violet", size=15)

    add_text(
        s, 72, 642, 600, 30,
        "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)",
        size=15, color=T.TEXT_MUTED,
    )

    # 右侧预览卡：排序 + 离散化映射
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 774, 210, 406, 24, "归并排序：`O(n log n)` 顺手数逆序对", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 260, ["5", "4", "2", "6", "3", "1"],
        cell_w=54, cell_h=44, gap=8,
        tones=["pink", "pink", "white", "amber", "white", "white"], size=18,
        center_in=(742, 470),
    )
    add_text(s, 774, 314, 406, 24, "↓  排序后，相对大小完全不变", size=14.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 348, ["1", "2", "3", "4", "5", "6"],
        cell_w=54, cell_h=44, gap=8,
        tones=["mint", "mint", "mint", "mint", "mint", "mint"], size=18,
        center_in=(742, 470),
    )

    add_rect(s, 782, 416, 390, 74, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 794, 424, 366, 58, "离散化：`-500, 20, 10^9` → `1, 2, 3`\n把 10^9 范围压缩进 `1..n` 下标！", size=15.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_chip(s, 804, 516, 346, 38, "配套洛谷：P1908 逆序对 & P1093 奖学金", tone="amber", size=14.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "朴素排序与桶排序", "分清冒泡、选择、插入的直觉，\n理解值域小时桶排序为何能做到 `O(n + V)`。", "sky", 64, 158),
        ("02", "归并排序与逆序对", "学会“拆 → 排 → 合”分治思想，\n用 1 行代码顺手统计逆序对（P1908）。", "violet", 656, 158),
        ("03", "快排与 `sort` 自定义规则", "掌握 Hoare 双指针快排模板，\n避开 `cmp` 写 `<=` 导致 RE 的致命陷阱。", "mint", 64, 348),
        ("04", "坐标离散化三步曲", "用 `sort + unique + lower_bound`\n把 `[-10^9, 10^9]` 压缩成连续小下标。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(
        s, 64, 550, 1152, 72,
        "排序是算法竞赛的“瑞士军刀”：二分、贪心、双指针、Kruskal、离散化，背后全靠它打底！",
        tone="sky", size=18,
    )
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_why_sort(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 认识排序", "排好序之后，难题往往瞬间变简单")

    items = [
        ("去重变简单", "相同数挨在一起，\n扫一遍 `a[i]!=a[i-1]`。", "sky", 64),
        ("找第 k 大", "升序后读 `a[n-k+1]`，\nO(1) 回答任何排名。", "mint", 358),
        ("解锁高级算法", "二分查找、贪心调度、双指针、\n离散化全部要求序列先有序！", "violet", 652),
        ("什么叫稳定性？", "两个值相等的元素，排序后\n**先后顺序不变**就叫“稳定”。", "amber", 946),
    ]
    for title, desc, tone, x in items:
        add_card(s, x, 168, 270, 232, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 22, 194, 226, 36, title, tone=tone, size=16)
        add_text(s, x + 24, 254, 222, 120, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.55)

    # 稳定性图解
    add_card(s, 64, 434, 1152, 196, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 456, 1088, 28, "直观理解“稳定性”：按成绩升序排，同为 90 分的小明和小红顺序变不变？", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 514, ["90明", "80刚", "90红"],
        cell_w=108, cell_h=52, gap=14,
        tones=["sky", "white", "violet"], size=18,
        center_in=(110, 420),
    )
    add_arrow(s, 540, 540, 616, 540, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_text(s, 526, 502, 106, 24, "稳定排序", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 514, ["80刚", "90明", "90红"],
        cell_w=108, cell_h=52, gap=14,
        tones=["white", "sky", "violet"], size=18,
        center_in=(636, 420),
    )
    add_text(s, 1056, 510, 140, 60, "明仍在红前\n（稳定！）", size=15.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_naive_sorts(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 朴素排序", "三大 O(n^2) 排序直觉对比（适用 n ≤ 5000）")

    cards = [
        ("冒泡排序", "Bubble Sort", "sky", "每轮从头比相邻两格，\n逆序就交换，把最大值\n像气泡一样“浮”到最右。", "稳定  ·  可提前结束"),
        ("选择排序", "Selection Sort", "pink", "每轮扫一遍未排序区间，\n找到最小值的下标 `pos`，\n和最前面只交换 1 次。", "不稳定  ·  交换次数最少"),
        ("插入排序", "Insertion Sort", "mint", "像打扑克理牌：拿新牌\n从右往左比，腾出空位\n插到有序区间正确位置。", "稳定  ·  近乎有序时极快"),
    ]
    xs = [64, 460, 856]
    for (cn, en, tone, desc, tag), x in zip(cards, xs):
        add_card(s, x, 162, 360, 344, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 28, 192, 304, 34, cn, size=24, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 28, 228, 304, 24, en, size=14.5, color=T.TONES[tone]["text"], align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
        add_line(s, x + 48, 266, x + 312, 266, color=T.LINE, width_px=1.5)
        add_text(s, x + 30, 290, 300, 118, desc, size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.58)
        add_chip(s, x + 46, 434, 268, 38, tag, tone=tone, size=14.5)

    add_callout(
        s, 64, 540, 1152, 86,
        "为什么必须再学更快的排序？\n当 `n = 10^5` 时，`O(n^2) = 10^{10}` 必然超时；而 `O(n log n) ≈ 1.7 × 10^6`，只要 0.02 秒！",
        tone="amber", size=17.5,
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_bucket_sort(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 桶排序 / 计数排序", "值域小时，不用比较也能 O(n + V)！")

    add_card(s, 64, 158, 1152, 264, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 180, 1088, 28, "输入：`[3, 1, 3, 2, 1, 3]`（所有数都在 `0 ~ 5` 之间）→ 直接数每个数出现几次！", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 118, 250, 160, 44, "桶下标 `x`", size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 248, ["0", "2", "1", "3", "0", "0"],
        cell_w=92, cell_h=52, gap=14,
        indices=["x=0", "x=1", "x=2", "x=3", "x=4", "x=5"],
        tones=["white", "sky", "mint", "violet", "white", "white"], size=22,
        center_in=(290, 740),
    )
    add_text(s, 118, 326, 160, 44, "按桶倒出", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 326, ["1", "1", "2", "3", "3", "3"],
        cell_w=92, cell_h=48, gap=14,
        tones=["sky", "sky", "mint", "violet", "violet", "violet"], size=20,
        center_in=(290, 740),
    )
    add_text(s, 96, 386, 1088, 26, "只需两层极简循环：`for (x = 0..V) while (cnt[x]--) cout << x << ' ';`", size=15.5, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER)

    add_card(s, 64, 452, 560, 178, tone="mint", radius=16)
    add_text(s, 94, 476, 500, 28, "优点（什么时候好用？）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 94, 516, 500, 96, [
        "代码不到 10 行，还能顺手完成**去重和词频统计**。",
        "适合成绩 `0..100`、字母 `a..z` 等小值域问题。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 452, 560, 178, tone="pink", radius=16)
    add_text(s, 686, 476, 500, 28, "致命局限（为什么引出离散化？）", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 686, 516, 500, 96, [
        "如果数字高达 `10^9` 或出现负数，根本开不下 `cnt[]`！",
        "后面第 16 页的**离散化**正是专门治这个痛点。",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_naive_bucket_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 核心模板代码", "插入排序 & 桶排序：两段超简洁的核心循环")

    add_code_box(
        s, 64, 158, 560,
        [
            "for (int i = 2; i <= n; i++)",
            "{",
            "    int key = a[i], j = i - 1;",
            "    while (j >= 1 && a[j] > key)",
            "    {",
            "        a[j + 1] = a[j]; // 右移腾空位",
            "        j--;",
            "    }",
            "    a[j + 1] = key;      // 插到正确位置",
            "}",
        ],
        title="insertion_sort.cpp (O(n^2))", hl_lines=[4, 6, 9],
        size_px=14.6, line_h_px=25.0, head_h=30, pad_y=12, show_ln=False,
    )
    add_code_box(
        s, 656, 158, 560,
        [
            "int cnt[105] = {0}; // 假设值域 0~100",
            "for (int i = 1; i <= n; i++)",
            "    cnt[a[i]]++;    // 投进对应编号的桶",
            "for (int v = 0; v <= 100; v++)",
            "{",
            "    while (cnt[v] > 0)",
            "    {",
            "        cout << v << ' ';",
            "        cnt[v]--;",
            "    }",
            "}",
        ],
        title="bucket_sort.cpp (O(n + V))", hl_lines=[3, 6],
        size_px=14.6, line_h_px=22.8, head_h=30, pad_y=12, show_ln=False,
    )

    add_card(s, 64, 494, 1152, 134, tone="sky", radius=16)
    add_text(
        s, 96, 512, 1088, 98,
        "**教学小贴士（为什么在概念页先看核心片段？）**\n"
        "• 插入排序的“**右移腾空位**”思想，正是 `std::sort` 在小区间（≤16 元素）里的真实收尾写法！\n"
        "• 桶排序连一次“谁大谁小”的比较都没做，只靠**数组下标天然有序**就能完成排序！",
        size=16.5, color=T.PRIMARY_DARK, line_spacing=1.55, valign=MSO_ANCHOR.MIDDLE,
    )
    add_footer(s, 6, TOTAL, LABEL)


def slide_06_merge_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 归并排序直觉", "分治三步曲：拆成单个 → 两两有序合并")

    # 顶层：[5, 4, 2, 1]
    add_array_strip(s, 0, 176, ["5", "4", "2", "1"], cell_w=64, cell_h=44, gap=8, tones=["sky"] * 4, size=19, center_in=(64, 1152))
    add_text(s, 840, 184, 340, 28, "第 1 层：拆成左右两半", size=15.5, color=T.TEXT_SUB, bold=True)
    add_arrow(s, 560, 224, 390, 266, color=T.PRIMARY)
    add_arrow(s, 720, 224, 890, 266, color=T.PRIMARY)

    # 第二层：[5, 4] | [2, 1]
    add_array_strip(s, 0, 272, ["5", "4"], cell_w=64, cell_h=44, gap=8, tones=["violet"] * 2, size=19, center_in=(200, 360))
    add_array_strip(s, 0, 272, ["2", "1"], cell_w=64, cell_h=44, gap=8, tones=["violet"] * 2, size=19, center_in=(720, 360))
    add_arrow(s, 330, 320, 280, 360, color=T.TONES["violet"]["strong"])
    add_arrow(s, 430, 320, 480, 360, color=T.TONES["violet"]["strong"])
    add_arrow(s, 850, 320, 800, 360, color=T.TONES["violet"]["strong"])
    add_arrow(s, 950, 320, 1000, 360, color=T.TONES["violet"]["strong"])

    # 第三层：单个有序
    for cx, v in [(270, "5"), (490, "4"), (790, "2"), (1010, "1")]:
        add_array_strip(s, 0, 366, [v], cell_w=60, cell_h=42, gap=0, tones=["amber"], size=19, center_in=(cx - 50, 100))

    # 回合箭头 -> 合并层
    add_arrow(s, 280, 412, 340, 452, color=T.TONES["mint"]["strong"])
    add_arrow(s, 480, 412, 420, 452, color=T.TONES["mint"]["strong"])
    add_arrow(s, 800, 412, 860, 452, color=T.TONES["mint"]["strong"])
    add_arrow(s, 1000, 412, 940, 452, color=T.TONES["mint"]["strong"])

    add_array_strip(s, 0, 458, ["4", "5"], cell_w=64, cell_h=44, gap=8, tones=["mint"] * 2, size=19, center_in=(200, 360))
    add_array_strip(s, 0, 458, ["1", "2"], cell_w=64, cell_h=44, gap=8, tones=["mint"] * 2, size=19, center_in=(720, 360))
    add_arrow(s, 420, 506, 560, 540, color=T.TONES["mint"]["strong"])
    add_arrow(s, 860, 506, 720, 540, color=T.TONES["mint"]["strong"])

    add_array_strip(s, 0, 544, ["1", "2", "4", "5"], cell_w=68, cell_h=46, gap=8, tones=["mint"] * 4, size=20, center_in=(64, 1152))
    add_text(s, 840, 554, 360, 28, "双指针合并每层 O(n)，共 log n 层！", size=15.5, color=T.TONES["mint"]["text"], bold=True)

    add_text(s, 64, 616, 1152, 32, "时间复杂度：永远稳定在 **`O(n log n)`**（没有最坏退化），且归并是**稳定排序**；需要 `O(n)` 辅助数组 `tmp[]`。", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 7, TOTAL, LABEL)


def slide_07_inversions(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 逆序对原理", "归并合并时，为什么只需加一句 `ans += mid - i + 1`？")

    add_card(s, 64, 156, 1152, 314, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 180, 1088, 30, "定义：下标 `p < q` 且值 `a[p] > a[q]` 的数对，叫一个**逆序对**。", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 左半有序区 & 右半有序区
    add_text(s, 170, 232, 320, 26, "左半区（已升序）", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 288, ["2", "4", "5", "8"],
        cell_w=78, cell_h=54, gap=10,
        indices=["0", "i=1", "2", "mid=3"],
        tones=["white", "pink", "pink", "pink"], size=22,
        center_in=(120, 440),
    )

    add_text(s, 720, 232, 320, 26, "右半区（已升序）", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 288, ["3", "6", "7"],
        cell_w=78, cell_h=54, gap=10,
        indices=["j=4", "5", "r=6"],
        tones=["amber", "white", "white"], size=22,
        center_in=(670, 380),
    )

    add_rect(s, 176, 366, 928, 78, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=12)
    add_text(
        s, 198, 376, 884, 58,
        "此时比较 `a[i] = 4` 与 `a[j] = 3`：发现 `4 > 3`！\n"
        "因为左半区已经升序，所以 **`i..mid` 里的 `[4, 5, 8]` 全都大于 `3`** → 一次性多出 `mid - i + 1 = 3` 个逆序对！",
        size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48,
    )

    add_card(s, 64, 498, 560, 134, tone="sky", radius=14)
    add_text(s, 92, 514, 504, 102, "为什么要写 **`a[i] <= a[j]`**（带等号）？\n相等的两个数**不算**逆序对！带等号时先放左边，\n不会误计 `mid - i + 1`。", size=16.5, color=T.PRIMARY_DARK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 656, 498, 560, 134, tone="amber", radius=14)
    add_text(s, 684, 514, 504, 102, "为什么 `ans` 必须开 **`long long`**？\n当 `n = 5 × 10^5` 全倒序时，逆序对有\n`n(n - 1) / 2 ≈ 1.25 × 10^{11}`，爆 `int`！", size=16.5, color=T.TONES["amber"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)
    add_footer(s, 8, TOTAL, LABEL)


def slide_08_p1908_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "洛谷 P1908：逆序对 完整 C++17 代码")

    add_code_box(
        s, 64, 150, 568, P1908_CODE[:24],
        title="p1908_msort1.cpp", hl_lines=[6, 17, 22],
        size_px=13.5, line_h_px=17.8, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 652, 150, 564, P1908_CODE[24:],
        title="p1908_msort2.cpp", hl_lines=[12, 14, 15],
        size_px=13.5, line_h_px=18.2, head_h=28, pad_y=8, start_ln=25,
    )

    add_card(s, 652, 516, 564, 118, tone="mint", radius=14)
    add_text(
        s, 680, 530, 508, 90,
        "样例：`n = 6`, `a = [5, 4, 2, 6, 3, 1]`\n"
        "输出：**`11`**   |   注意 `n = 5 × 10^5` 用 `scanf / printf`\n"
        "时间复杂度：`O(n log n)`  ·  空间复杂度：`O(n)`",
        size=15.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5,
    )
    add_footer(s, 9, TOTAL, LABEL)


def slide_09_qsort_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 快速排序直觉", "选一个枢轴 `x`：小的放左边，大的放右边")

    add_card(s, 64, 158, 1152, 266, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 180, 1088, 28, "Hoare 双指针分区：选中间值 `x = a[(l + r) >> 1]` 作为分界标准", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 250, ["5", "4", "2", "6", "3", "1"],
        cell_w=82, cell_h=52, gap=12,
        indices=["l", "", "x=2", "", "", "r"],
        tones=["sky", "white", "amber", "white", "white", "pink"], size=22,
        center_in=(64, 1152),
    )
    add_text(s, 96, 316, 1088, 26, "`i` 从左找 `≥ 2` 停在 `5`，`j` 从右找 `≤ 2` 停在 `1` → 交换 `5` 和 `1`！", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 354, ["1", "2", "2", "6", "3", "5"],
        cell_w=82, cell_h=50, gap=12,
        tones=["mint", "mint", "mint", "violet", "violet", "violet"], size=21,
        center_in=(64, 1152),
    )

    add_card(s, 64, 454, 560, 176, tone="mint", radius=16)
    add_text(s, 94, 476, 500, 28, "平均性能极强", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 94, 516, 500, 96, [
        "原地交换，不需要额外 `tmp[]` 数组，常数非常小。",
        "平均时间复杂度 **`O(n log n)`**。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 454, 560, 176, tone="amber", radius=16)
    add_text(s, 686, 476, 500, 28, "为什么要取中间 `a[(l + r) >> 1]`？", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 686, 514, 500, 102, [
        "若固定选左端点 `a[l]`，遇**已排序**数据退化 `O(n^2)`！",
        "取中点可避开卡常，考场更推荐 `std::sort`。",
    ], size=15.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.35)
    add_footer(s, 10, TOTAL, LABEL)


def slide_10_qsort_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 快速排序模板", "经典 Hoare 双指针快排模板（务必记住递归边界）")

    add_code_box(
        s, 64, 150, 564, QSORT_CODE[:23],
        title="qsort_func.cpp", hl_lines=[9, 10, 19, 20, 21, 22],
        size_px=13.8, line_h_px=19.2, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 652, 150, 564, QSORT_CODE[23:],
        title="qsort_main.cpp", hl_lines=[7, 9],
        size_px=13.8, line_h_px=19.0, head_h=28, pad_y=8, start_ln=24,
    )

    add_card(s, 652, 434, 564, 110, tone="pink", radius=14)
    add_text(
        s, 680, 444, 508, 90,
        "边界铁律：选 `x = a[(l + r) >> 1]` 时，\n"
        "递归**只能**写 `qsort(l, j)` 和 `qsort(j + 1, r)`！\n"
        "误写 `(l, i - 1)` 遇 `[1, 2]` 会无限递归爆栈。",
        size=15, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_card(s, 652, 558, 564, 86, tone="sky", radius=14)
    add_text(
        s, 680, 568, 508, 66,
        "`do ... while` 保证每次至少前进 1 格，遇全相等数组也不死循环。",
        size=15, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_footer(s, 11, TOTAL, LABEL)


def slide_11_sort_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 横向对比", "五大排序算法对比表：考场到底用哪一个？")

    add_table(
        s, 64, 162, 1152, 370,
        headers=["算法", "平均时间", "最坏时间", "额外空间", "稳定性", "考场定位"],
        rows=[
            ["冒泡 / 选择 / 插入", "`O(n^2)`", "`O(n^2)`", "`O(1)`", "冒泡/插入稳定", "理解原理；`n ≤ 5000` 可用"],
            ["桶排序 / 计数排序", "`O(n + V)`", "`O(n + V)`", "`O(V)`", "可做到稳定", "值域小（`V ≤ 10^6`）神器"],
            ["归并排序", "`O(n log n)`", "`O(n log n)`", "`O(n)`", "**稳定**", "数逆序对 / 要求稳定排序"],
            ["快速排序（手写）", "`O(n log n)`", "`O(n^2)`", "`O(log n)`", "不稳定", "面试常考、理解分治思想"],
            ["**`std::sort`**（STL）", "`O(n log n)`", "**`O(n log n)`**", "`O(log n)`", "不稳定", "**99% 竞赛题直接用！**"],
        ],
        col_widths=[230, 150, 150, 140, 180, 302],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=[None, None, "violet", None, "mint"],
    )

    add_callout(
        s, 64, 562, 1152, 70,
        "底层知识：`std::sort` 是内省排序（快排 + 堆排 + 插入混合），**最坏也是 `O(n log n)`**，不会被卡死！如需稳定排序可用 `stable_sort`。",
        tone="sky", size=17,
    )
    add_footer(s, 12, TOTAL, LABEL)


def slide_12_std_sort(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · std::sort 与 cmp", "左闭右开区间 + 严格弱序铁律")

    add_card(s, 64, 158, 560, 212, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 28, "常用调用方式（记住是左闭右开！）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 222, 504,
        [
            "sort(a, a + n);             // 0-indexed",
            "sort(a + 1, a + n + 1);     // 1-indexed",
            "sort(a + 1, a + n + 1, cmp);// 自定义规则",
        ],
        title="sort_usage.cpp", hl_lines=[2, 3],
        size_px=14.2, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_card(s, 656, 158, 560, 212, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 182, 504, 28, "自定义 `cmp` 的头号铁律！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(
        s, 684, 222, 504, 134,
        "含义：**当 `x` 必须排在 `y` 前面时返回 `true`**。\n"
        "**相等时必须返回 `false`！**\n"
        "写成 `<=` 或 `>=`，大数据会直接段错误（RE）！",
        size=15.8, color=T.TEXT, line_spacing=1.55,
    )

    add_card(s, 64, 400, 1152, 232, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 424, 1088, 28, "多关键字排序标准模板：先比第一关键字，不同就立刻 `return`！", size=18.5, color=T.TEXT, bold=True)
    add_code_box(
        s, 96, 466, 610,
        [
            "bool cmp(const Stu &x, const Stu &y)",
            "{",
            "    if (x.tot != y.tot) return x.tot > y.tot;",
            "    if (x.ch != y.ch) return x.ch > y.ch;",
            "    return x.id < y.id;",
            "}",
        ],
        title="multi_key_cmp.cpp", hl_lines=[3, 4, 5],
        size_px=14.8, line_h_px=20.0, head_h=28, pad_y=8, show_ln=False,
    )
    add_bullets(s, 738, 474, 444, 134, [
        "加 `const Stu &` 传引用，避免拷贝结构体更快。",
        "想降序写 `>`，想升序写 `<`。",
        "绝不在最后兜底 `return true;`。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)
    add_footer(s, 13, TOTAL, LABEL)


def slide_13_p1093_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 转化", "洛谷 P1093：奖学金（结构体多关键字排序）")

    add_card(s, 64, 160, 560, 314, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目要求", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 232, 504, 212, [
        "共 `n` 名学生（`6 ≤ n ≤ 300`），学号依次为 `1~n`。",
        "读入每位同学的语文、数学、英语成绩，算出总分 `tot`。",
        "选出**前 5 名**发奖学金，按顺序输出 `学号 总分`。",
        "排序优先级：总分高者在前 → 总分相同语文高者在前 → 仍相同学号小者在前。",
    ], size=17, space_after=12)

    add_card(s, 656, 160, 560, 314, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "三步建好结构体模型", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_flow_node(s, 690, 238, 492, 58, "1. 捆绑信息：`struct Stu { id, ch, ma, en, tot; }`", tone="sky", title_size=16)
    add_arrow(s, 936, 298, 936, 318, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 690, 320, 492, 58, "2. 按 3 级优先级写出 `cmp`（严格 `<` / `>`）", tone="violet", title_size=16)
    add_arrow(s, 936, 380, 936, 400, color=T.TONES["mint"]["strong"])
    add_flow_node(s, 690, 402, 492, 52, "3. `sort(s + 1, s + n + 1, cmp)` 输出前 5 个", tone="mint", title_size=16)

    add_callout(
        s, 64, 508, 1152, 116,
        "思考：为什么一定要用 `struct` 把 `id` 和成绩捆在一起？\n"
        "因为如果只排分数数组，排完后你就**彻底找不到它原来是几号同学**了！把相关属性打包进结构体是竞赛铁律。",
        tone="amber", size=17.5,
    )
    add_footer(s, 14, TOTAL, LABEL)


def slide_14_p1093_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "P1093 完整 C++17 代码")

    add_code_box(
        s, 64, 152, 560, P1093_CODE[:15],
        title="p1093_struct_cmp.cpp", hl_lines=[4, 6, 10, 12, 14],
        size_px=13.8, line_h_px=21.0, head_h=28, pad_y=10,
    )
    add_code_box(
        s, 648, 152, 568, P1093_CODE[15:],
        title="p1093_main.cpp", hl_lines=[11, 13],
        size_px=13.8, line_h_px=21.0, head_h=28, pad_y=10, start_ln=16,
    )

    add_card(s, 64, 532, 680, 110, tone="sky", radius=14)
    add_text(
        s, 92, 544, 624, 86,
        "样例（6 人）：`90 67 80` (237) / `87 66 91` (244) / `78 89 91` (258)\n"
        "`88 99 77` (264) / `67 89 64` (220) / `78 89 98` (265)\n"
        "输出前 5：`6 265`, `4 264`, `3 258`, `2 244`, `1 237`",
        size=14.8, color=T.PRIMARY_DARK, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 768, 532, 448, 110, tone="mint", radius=14)
    add_text(
        s, 796, 544, 392, 86,
        "把 `i <= 5` 改成 `i <= n` 即可输出全部排名。\n"
        "复杂度：`O(n log n)`，`n = 300` 瞬间完成。",
        size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48,
    )
    add_footer(s, 15, TOTAL, LABEL)


def slide_15_disc_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 坐标离散化", "数字高达 `10^9` 开不下数组？只保留排名就行！")

    add_card(s, 64, 158, 1152, 218, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 180, 1088, 28, "假设有 `n = 5` 个大数，我们只关心“谁大谁小、谁和谁相等”：", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 240, ["10^9", "-500", "20", "10^9", "20"],
        cell_w=120, cell_h=48, gap=18,
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["pink", "sky", "amber", "pink", "amber"], size=18,
        center_in=(64, 1152),
    )
    add_text(s, 96, 300, 1088, 24, "↓  压缩成连续的 `1 ~ 3`（值域从 `2 × 10^9` 缩到 `3`！）", size=15.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 328, ["3", "1", "2", "3", "2"],
        cell_w=120, cell_h=38, gap=18,
        tones=["pink", "sky", "amber", "pink", "amber"], size=19,
        center_in=(64, 1152),
    )

    add_card(s, 64, 404, 560, 224, tone="sky", radius=16)
    add_text(s, 94, 428, 500, 28, "离散化的核心本质", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 470, 500, 138, [
        "虽然值域高达 `[-10^9, 10^9]`，但**真正出现的数最多只有 `n` 个**。",
        "用它们在排完序、去完重后的**排名（1~m）**代替原数值。",
        "原本的大小关系、相等关系**100% 保持不变**！",
    ], size=16.5, space_after=10)

    add_card(s, 656, 404, 560, 224, tone="mint", radius=16)
    add_text(s, 686, 428, 500, 28, "以后哪些专题天天用它？", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 470, 500, 138, [
        "树状数组 / 线段树处理大值域逆序对或计数。",
        "区间染色、扫描线把 `10^9` 坐标压成 `10^5` 个区间。",
        "前缀和与差分处理稀疏大坐标。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 16, TOTAL, LABEL)


def slide_16_disc_steps(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 离散化三步曲", "复制排序 → `unique` 去重 → `lower_bound` 查编号")

    steps = [
        ("1", "拷贝一份并排序", "sky", "保留原数组 `a[1..n]` 不动，\n拷贝进 `b[1..n]` 并排序：\n`sort(b + 1, b + n + 1);`", "[-500, 20, 20, 10^9, 10^9]"),
        ("2", "原地去重算长度", "violet", "把重复元素挤到末尾，\n算出不同元素的个数 `m`：\n`unique(...) - (b + 1)`", "b[1..3] = [-500, 20, 10^9]\nm = 3"),
        ("3", "二分查询新编号", "mint", "对每个原数 `a[i]` 查排名：\n`lower_bound(b+1, b+m+1, a[i]) - b`\n得到 `1 ~ m` 的新下标！", "a[1]=10^9 → id=3\na[2]=-500 → id=1"),
    ]
    xs = [64, 460, 856]
    for (num, title, tone, desc, ex), x in zip(steps, xs):
        add_card(s, x, 162, 360, 326, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 188, 312, num, title, tone=tone, r=17, num_size=15, title_size=20)
        add_text(s, x + 24, 248, 312, 126, desc, size=15.5, color=T.TEXT, line_spacing=1.55)
        add_rect(s, x + 20, 392, 320, 74, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 28, 398, 304, 62, ex, size=14.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_arrow(s, 428, 325, 456, 325, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 824, 325, 852, 325, color=T.PRIMARY, width_px=2.6)

    add_callout(
        s, 64, 524, 1152, 106,
        "想把新编号 `id` **还原回原来的大数**怎么办？超级简单：**`b[id]`** 就是原值！\n"
        "因为 `b[1..m]` 已经按升序存好了所有不重复的原数值。",
        tone="amber", size=17.5,
    )
    add_footer(s, 17, TOTAL, LABEL)


def slide_17_disc_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 离散化模板", "可直接背诵的离散化完整 C++17 代码")

    add_code_box(
        s, 64, 152, 720, DISCRETIZE_CODE,
        title="discretize.cpp", hl_lines=[14, 15, 18],
        size_px=13.5, line_h_px=18.2, head_h=28, pad_y=8,
    )

    add_card(s, 812, 152, 404, 232, tone="violet", radius=16)
    add_text(s, 840, 174, 348, 28, "输入输出演示", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(
        s, 840, 212, 348, 152,
        "输入：\n`5`\n`1000000000 -500 20 1000000000 20`\n输出：**`3 1 2 3 2`**",
        size=15.2, color=T.TEXT, line_spacing=1.52, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 812, 406, 404, 218, tone="sky", radius=16)
    add_text(s, 840, 430, 348, 28, "复杂度 & 小提醒", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 840, 470, 348, 140, [
        "总时间复杂度：**`O(n log n)`**。",
        "减 `b` 得 `1 ~ m`（1-indexed）。",
        "0-indexed 写法减 `b` 得 `0 ~ m-1`。",
    ], size=15.0, space_after=10, line_spacing=1.35)
    add_footer(s, 18, TOTAL, LABEL)


def slide_18_stl_detail(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 原理揭秘", "看懂 `unique` 和 `lower_bound` 到底返回了什么")

    add_card(s, 64, 160, 560, 460, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 188, 504, 30, "`unique(b + 1, b + n + 1)` 揭秘", size=20, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 92, 234, 504, 154, [
        "它**不会真的删掉内存**，只是把不重复的元素挪到前面。",
        "返回值是指向**最后一个不重复元素的下一格**的指针。",
        "只对**相邻重复元素**去重，所以**必须先 `sort`！**",
    ], size=16.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)
    add_array_strip(
        s, 0, 424, ["-500", "20", "10^9", "?", "?"],
        cell_w=78, cell_h=46, gap=10,
        indices=["b[1]", "b[2]", "b[3]", "end", ""],
        tones=["mint", "mint", "mint", "slate", "slate"], size=16,
        center_in=(64, 560),
    )
    add_text(s, 92, 500, 504, 92, "返回指针指向 `b + 4`\n所以 `(b + 4) - (b + 1) = 3` → 共有 `m = 3` 个不同值！", size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_card(s, 656, 160, 560, 460, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 188, 504, 30, "`lower_bound` vs `upper_bound`", size=20, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 244, 504, 196,
        headers=["函数", "在有序数组中查找", "返回值"],
        rows=[
            ["`lower_bound`", "第一个 **`≥ x`** 的位置", "指向该元素的指针"],
            ["`upper_bound`", "第一个 **`> x`** 的位置", "指向该元素的指针"],
        ],
        col_widths=[160, 184, 160],
        header_size=15, cell_size=14.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_rect(s, 684, 466, 504, 124, fill=T.SKY_TINT, border=T.CARD_BORDER, radius=12)
    add_text(
        s, 704, 480, 464, 96,
        "因为 `b[1..m]` 已经**排序且无重复**，`a[i]` 一定存在，\n"
        "所以 `lower_bound(...) - b` 正好等于它的唯一排名 `1 ~ m`！\n"
        "（指针相减会自动按元素个数计算，不用除以 4！）",
        size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48,
    )
    add_footer(s, 19, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "排序与离散化最常见的 6 个翻车点")

    pitfalls = [
        ("1", "`sort` 漏排最后一个", "1-indexed 写成 `sort(a + 1, a + n)` 会漏掉 `a[n]`！记住右端点永远是 **`+ n + 1`**。", "pink"),
        ("2", "`cmp` 写成 `<=` 或 `>=`", "违背严格弱序规则！当两个元素相等时，STL 内部越界崩成 RE。", "pink"),
        ("3", "逆序对 `ans` 爆 `int`", "`n = 5 × 10^5` 最大逆序对达 `1.25 × 10^{11}`，务必开 `long long`。", "amber"),
        ("4", "快排递归边界写错", "枢轴取 `a[(l + r) >> 1]` 时必须配 `(l, j)` 和 `(j + 1, r)`，否则 `[1, 2]` 死循环。", "amber"),
        ("5", "离散化忘了先 `sort`", "`unique` 只去**相邻**重复项，没排序直接 `unique` 会漏掉大量重复值。", "violet"),
        ("6", "`unique` 减错基准地址", "1-indexed 计算长度 `m` 要减 `(b + 1)`，而 `lower_bound` 求 `1~m` 编号要减 `b`。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 20, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 总结与练习", "一页回顾第 5 讲 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲核心笔记", size=21, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**朴素与桶排**：小数据理解直觉，值域小用桶排序 `O(n + V)`。",
        "**归并排序**：稳定 `O(n log n)`；`a[i] > a[j]` 时 `ans += mid - i + 1` 求逆序对。",
        "**快排**：Hoare 双指针原地分区，取中点避开有序数据退化。",
        "**`std::sort` + `cmp`**：左闭右开，多关键字判断相等绝不返回 `true`。",
        "**离散化**：`sort` → `unique` → `lower_bound` 三步压大值域。",
    ], size=17, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "洛谷课后必刷题单", size=21, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1177", "【模板】排序", "手写快排 / 归并测速"],
            ["P1093", "奖学金", "结构体 + 多关键字 `cmp`"],
            ["P1908", "逆序对", "归并排序 + `ll` 计数"],
            ["P1059", "明明的随机数", "`sort` + `unique` 去重"],
            ["P1955", "程序自动分析", "离散化实战铺垫"],
        ],
        col_widths=[90, 192, 222],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "模块二即将开启（第 6 讲）：**递推、递归与快速幂**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "至此完成模块一（第 1–5 讲）！掌握模拟、字符串、位运算、高精、排序，算法地基已牢固打下。", tone="mint", size=17)
    add_footer(s, 21, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_why_sort,
        slide_04_naive_sorts,
        slide_05_bucket_sort,
        slide_06_naive_bucket_code,
        slide_06_merge_intuition,
        slide_07_inversions,
        slide_08_p1908_code,
        slide_09_qsort_intuition,
        slide_10_qsort_code,
        slide_11_sort_compare,
        slide_12_std_sort,
        slide_13_p1093_intro,
        slide_14_p1093_code,
        slide_15_disc_why,
        slide_16_disc_steps,
        slide_17_disc_code,
        slide_18_stl_detail,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
