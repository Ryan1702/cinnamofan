"""生成第 5 讲 PPTX：排序算法、自定义规则与离散化（CinnamoFan 天空浅蓝白主题，44 页大字教室投影版）."""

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

TOTAL = 44
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 05 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "05-排序算法、自定义规则与离散化.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
BUBBLE_CORE = [
    "for (int i = 1; i < n; i++)",
    "{",
    "    bool swp = false;",
    "    for (int j = 1; j <= n - i; j++)",
    "        if (a[j] > a[j + 1])",
    "        {",
    "            swap(a[j], a[j + 1]);",
    "            swp = true;",
    "        }",
    "    if (!swp)",
    "        break;",
    "}",
]

SELECT_CORE = [
    "for (int i = 1; i < n; i++)",
    "{",
    "    int pos = i;",
    "    for (int j = i + 1; j <= n; j++)",
    "        if (a[j] < a[pos])",
    "            pos = j;",
    "    if (pos != i)",
    "        swap(a[i], a[pos]);",
    "}",
]

INSERT_CORE = [
    "for (int i = 2; i <= n; i++)",
    "{",
    "    int key = a[i];",
    "    int j = i - 1;",
    "    while (j >= 1 && a[j] > key)",
    "    {",
    "        a[j + 1] = a[j];",
    "        j--;",
    "    }",
    "    a[j + 1] = key;",
    "}",
]

BUCKET_CORE = [
    "int cnt[Maxv + 5];",
    "int n, x;",
    "cin >> n;",
    "for (int i = 1; i <= n; i++)",
    "{",
    "    cin >> x;",
    "    cnt[x]++;",
    "}",
    "for (int v = 0; v <= Maxv; v++)",
    "    while (cnt[v]--)",
    "        cout << v << ' ';",
    "cout << '\\n';",
]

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

P1177_CODE = [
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


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


def _draw_pitfall_card(s, y, num, title, tone, reason, wrong, right, check):
    """结构化 4 要素避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    tn = T.TONES[tone]
    add_card(s, 64, y, 1152, 152, tone="white", radius=14, accent_left=tn["strong"])
    add_badge_title_row(s, 88, y + 10, 1080, num, title, tone=tone, r=18, num_size=16, title_size=22)

    # 第一行：触发原因 | 自检口诀
    add_rect(s, 88, y + 54, 540, 42, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.0, radius=8)
    add_text(s, 102, y + 56, 512, 38, f"**原因：**{reason}", size=17, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_rect(s, 648, y + 54, 542, 42, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.0, radius=8)
    add_text(s, 662, y + 56, 514, 38, f"**口诀：**{check}", size=17, color=T.TONES["amber"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 第二行：错误写法 | 正确写法
    add_rect(s, 88, y + 102, 540, 40, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.0, radius=8)
    add_text(s, 102, y + 104, 512, 36, f"**错误：**{wrong}", size=17, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0, code_color=T.TONES["pink"]["text"])
    add_rect(s, 648, y + 102, 542, 40, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.0, radius=8)
    add_text(s, 662, y + 104, 514, 36, f"**正确：**{right}", size=17, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0, code_color=T.TONES["mint"]["text"])


def _draw_code_right_stack(s, x, w, top_title, top_tone, top_bullets, bot_title, bot_tone, bot_text, top_h=274, y_start=152, gap=18, bot_h=204):
    """分栏代码页右侧双卡：逐行要点解析 + 状态快照/样例/边界提醒."""
    add_card(s, x, y_start, w, top_h, tone="white", radius=16, accent_top=T.TONES[top_tone]["strong"])
    add_text(s, x + 24, y_start + 18, w - 48, 32, top_title, size=23, color=T.TONES[top_tone]["text"], bold=True)
    add_bullets(
        s, x + 24, y_start + 62, w - 48, top_h - 76,
        top_bullets, size=19, bullet_color=T.TONES[top_tone]["strong"],
        space_after=10, line_spacing=1.34,
    )

    by = y_start + top_h + gap
    add_card(s, x, by, w, bot_h, tone=bot_tone, radius=16)
    add_text(s, x + 24, by + 18, w - 48, 32, bot_title, size=22, color=T.TONES[bot_tone]["text"], bold=True)
    add_text(
        s, x + 24, by + 58, w - 48, bot_h - 74,
        bot_text, size=18.5, color=T.TONES[bot_tone]["text"],
        line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES[bot_tone]["text"],
    )


# =====================================================================
# 封面 & 学习地图（Slide 1–2）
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 05 讲", tone="sky", size=17)

    add_text(
        s, 72, 198, 660, 146,
        "排序算法、自定义\n规则与离散化",
        size=52, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 366, 620, 36,
        "Sorting, Custom Comparators & Discretization",
        size=21, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 418, 118, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 628, 72,
        "从朴素排序与桶排，到归并逆序对与快排分治，掌握考场神器\n`std::sort`、`cmp` 规则，以及压缩大值域的离散化。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.5,
    )

    add_chip(s, 72, 540, 164, 42, "归并与逆序对", tone="sky", size=17)
    add_chip(s, 250, 540, 162, 42, "快排与 sort", tone="mint", size=17)
    add_chip(s, 426, 540, 164, 42, "坐标离散化", tone="violet", size=17)

    add_text(
        s, 72, 642, 620, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16, color=T.TEXT_MUTED,
    )

    add_card(s, 742, 134, 474, 456, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 770, 160, 418, 32, "本讲核心模型预览", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 770, 206, 418, 28, "归并排序：`O(n log n)` 顺手数逆序对", size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 250, ["5", "4", "2", "6", "3", "1"],
        cell_w=56, cell_h=46, gap=8,
        tones=["pink", "pink", "white", "amber", "white", "white"], size=20,
        center_in=(742, 474),
    )
    add_text(s, 770, 308, 418, 26, "↓  排序后，相对大小完全保持", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 344, ["1", "2", "3", "4", "5", "6"],
        cell_w=56, cell_h=46, gap=8,
        tones=["mint"] * 6, size=20,
        center_in=(742, 474),
    )

    add_rect(s, 778, 414, 402, 82, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(
        s, 792, 422, 374, 66,
        "离散化：`-500, 20, 10^9` → `1, 2, 3`\n把 `10^9` 范围压缩进 `1..n` 下标！",
        size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_chip(s, 782, 520, 394, 42, "配套洛谷：P1908 · P1177 · P1093", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "朴素排序与桶排序", "手推冒泡、选择、插入的每一轮，\n理解值域小时桶排如何做到 `O(n + V)`。", "sky", 64, 156),
        ("02", "归并排序与逆序对", "画懂分治树与双指针合并动画，\n用 1 行代码顺手统计逆序对（P1908）。", "violet", 656, 156),
        ("03", "快排与 `std::sort`", "掌握 Hoare 双指针分区与防退化取中点，\n理解严格弱序避开 `cmp` 写 `<=` 的 RE。", "mint", 64, 348),
        ("04", "坐标离散化三步曲", "用 `sort -> unique -> lower_bound`\n把 `[-10^9, 10^9]` 压缩成连续小下标。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 168, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 508, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 78, 456, 74, desc, size=20, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 548, 1152, 82,
        "排序是算法竞赛的“瑞士军刀”：二分、贪心、双指针、最小生成树、离散化，背后全靠它打底！",
        tone="sky", size=21,
    )
    _ftr(s, 2)


# =====================================================================
# 模块 02：排序的意义、稳定性与三大朴素排序（Slide 3–10）
# =====================================================================
def slide_03_why_sort(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 认识排序", "排好序之后，难题往往瞬间变简单")

    items = [
        ("去重变简单", "相同数紧挨一起，\n扫一遍判断\n`a[i] != a[i-1]`。", "sky", 64),
        ("秒找第 k 大", "升序排好后直接读\n`a[n - k + 1]`，\n`O(1)` 回答排名。", "mint", 358),
        ("解锁高级算法", "二分查找、贪心调度、\n双指针、离散化，\n全部要求先有序！", "violet", 652),
        ("看清相对顺序", "值相等的元素排序后，\n**先后次序变不变**？\n这就是“稳定性”。", "amber", 946),
    ]
    for title, desc, tone, x in items:
        add_card(s, x, 160, 270, 278, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 22, 188, 226, 42, title, tone=tone, size=18.5)
        add_text(s, x + 22, 256, 226, 152, desc, size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_card(s, 64, 466, 1152, 164, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 486, 1088, 34, "一句话总结：排序不是目的，而是给数据建立“秩序”的预处理武器", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 96, 532, 1088, 86, [
        "花一次 **`O(n log n)`** 整理数据，后续查询就能从 **`O(n)`** 降到 **`O(log n)`** 甚至 **`O(1)`**！",
        "选排序算法前先问两个问题：**数据规模 `n` 多大？** 以及 **值域 `V` 多大？**",
    ], size=20, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.32)
    _ftr(s, 3)


def slide_04_stability(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 稳定性详解", "什么是稳定排序？相等元素的先后次序变不变")

    # 稳定排序行
    add_card(s, 64, 158, 1152, 168, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 174, 1088, 30, "稳定排序（冒泡 / 插入 / 归并 / `stable_sort`）：同为 90 分，小明仍在小红前面", size=21, color=T.TONES["mint"]["text"], bold=True)
    add_arrow(s, 540, 260, 622, 260, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_text(s, 526, 224, 110, 28, "稳定排序", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(s, 0, 232, ["90明", "80刚", "90红"], cell_w=118, cell_h=58, gap=14, tones=["sky", "white", "violet"], size=21, center_in=(100, 424))
    add_array_strip(s, 0, 232, ["80刚", "90明", "90红"], cell_w=118, cell_h=58, gap=14, tones=["white", "sky", "violet"], size=21, center_in=(638, 424))
    add_chip(s, 1072, 240, 118, 42, "顺序保留", tone="mint", size=17)

    # 不稳定排序行
    add_card(s, 64, 346, 1152, 168, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 362, 1088, 30, "不稳定排序（选择 / 快排 / `std::sort`）：相等元素的相对位置可能被调换", size=21, color=T.TONES["pink"]["text"], bold=True)
    add_arrow(s, 540, 448, 622, 448, color=T.TONES["pink"]["strong"], width_px=3.0)
    add_text(s, 520, 412, 122, 28, "不稳定排序", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(s, 0, 420, ["90明", "80刚", "90红"], cell_w=118, cell_h=58, gap=14, tones=["sky", "white", "violet"], size=21, center_in=(100, 424))
    add_array_strip(s, 0, 420, ["80刚", "90红", "90明"], cell_w=118, cell_h=58, gap=14, tones=["white", "violet", "sky"], size=21, center_in=(638, 424))
    add_chip(s, 1072, 428, 118, 42, "顺序打乱", tone="pink", size=17)

    add_callout(
        s, 64, 538, 1152, 92,
        "什么时候必须关心稳定性？① 题目要求“同分按原输入顺序输出”；② 基数排序等依赖前序结果的场景。\n"
        "如果只是排纯整数，稳定不稳定没有区别；结构体排序也可以把 `id` 作为最后关键字来保证顺序！",
        tone="amber", size=19.5,
    )
    _ftr(s, 4)


def slide_05_bubble_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 冒泡排序原理", "每轮两两相邻比较，把最大值“浮”到最右端")

    add_card(s, 64, 152, 1152, 344, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 170, 1088, 30, "手推第 1 轮（`i = 1`）：输入 `[5, 3, 4, 1]`，依次比较相邻两格并交换逆序对", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    rows = [
        ("初始", ["5", "3", "4", "1"], ["sky", "sky", "white", "white"], "比 5 和 3 → 5 > 3，交换！", 214),
        ("j = 1 后", ["3", "5", "4", "1"], ["white", "sky", "sky", "white"], "比 5 和 4 → 5 > 4，交换！", 282),
        ("j = 2 后", ["3", "4", "5", "1"], ["white", "white", "sky", "sky"], "比 5 和 1 → 5 > 1，交换！", 350),
        ("j = 3 后", ["3", "4", "1", "5"], ["white", "white", "white", "mint"], "5 已浮到末尾，下一轮不再看它！", 418),
    ]
    for label, vals, tones, note, ry in rows:
        add_chip(s, 98, ry + 6, 118, 38, label, tone="slate" if label != "j = 3 后" else "mint", size=17)
        add_array_strip(s, 246, ry, vals, cell_w=84, cell_h=48, gap=12, tones=tones, size=22)
        add_text(s, 660, ry + 4, 520, 40, note, size=20, color=T.PRIMARY_DARK if label != "j = 3 后" else T.TONES["mint"]["text"], bold=(label == "j = 3 后"), valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 518, 560, 114, tone="mint", radius=14)
    add_text(s, 92, 532, 504, 86, "**提前结束优化**：如果一整轮 `swp == false`（零交换），\n说明数组已经完全有序，直接 **`break`**！", size=19.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4)

    add_card(s, 656, 518, 560, 114, tone="sky", radius=14)
    add_text(s, 684, 532, 504, 86, "性质：只在 **`a[j] > a[j+1]`**（严格大于）时交换，\n所以冒泡排序是 **稳定排序**，最坏 `O(n^2)`。", size=19.5, color=T.PRIMARY_DARK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4)
    _ftr(s, 5)


def slide_06_select_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 选择排序原理", "每轮只记最小值下标 `pos`，最后仅交换 1 次")

    add_card(s, 64, 152, 1152, 266, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 170, 1088, 30, "手推选择排序：输入 `[5, 3, 4, 1]`（第 `i` 轮在 `i..n` 里找最小值下标 `pos`）", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    rows = [
        ("i = 1", ["5", "3", "4", "1"], ["amber", "white", "white", "pink"], "最小是 1 (pos=4) → 换 a[1] 与 a[4]", 216),
        ("i = 2", ["1", "3", "4", "5"], ["mint", "amber", "white", "white"], "最小是 3 (pos=2) → 已在原位不动", 282),
        ("i = 3", ["1", "3", "4", "5"], ["mint", "mint", "amber", "white"], "最小是 4 (pos=3) → 全部排好序！", 348),
    ]
    for label, vals, tones, note, ry in rows:
        add_chip(s, 98, ry + 6, 106, 38, label, tone="sky", size=17)
        add_array_strip(s, 232, ry, vals, cell_w=82, cell_h=48, gap=12, tones=tones, size=22)
        add_text(s, 636, ry + 4, 548, 40, note, size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    # 不稳定反例
    add_card(s, 64, 444, 1152, 188, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 464, 1088, 32, "为什么选择排序 **不稳定**？看这个 3 元素反例！", size=22, color=T.TONES["pink"]["text"], bold=True)
    add_arrow(s, 456, 550, 540, 550, color=T.TONES["pink"]["strong"], width_px=2.8)
    add_text(s, 428, 512, 140, 28, "交换 1 与 3", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(s, 112, 522, ["2a", "2b", "1"], cell_w=96, cell_h=54, gap=14, tones=["sky", "violet", "pink"], size=21)
    add_array_strip(s, 566, 522, ["1", "2b", "2a"], cell_w=96, cell_h=54, gap=14, tones=["mint", "violet", "sky"], size=21)
    add_text(s, 906, 514, 290, 80, "`2a` 被长距离甩到 `2b` 后面！\n优点：全过程最多换 `n - 1` 次。", size=19, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)
    _ftr(s, 6)


def slide_07_insert_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 插入排序原理", "像打扑克理牌：比 `key` 大的右移，腾出空位插入")

    add_card(s, 64, 152, 1152, 316, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 170, 1088, 30, "当前前缀 `[1, 3, 5]` 已有序，现在拿起新牌 **`key = a[4] = 2`** 往左插入：", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    rows = [
        ("拿新牌", ["1", "3", "5", "2"], ["mint", "mint", "mint", "amber"], "保存 key = 2，从 j = 3 开始向左比", 216),
        ("j = 3", ["1", "3", "_", "5"], ["mint", "mint", "slate", "sky"], "5 > 2 → 5 右移一格腾出空位", 278),
        ("j = 2", ["1", "_", "3", "5"], ["mint", "slate", "sky", "mint"], "3 > 2 → 3 继续右移一格", 340),
        ("插入", ["1", "2", "3", "5"], ["mint", "amber", "mint", "mint"], "1 <= 2 停下！写入 a[j + 1] = 2", 402),
    ]
    for label, vals, tones, note, ry in rows:
        add_chip(s, 98, ry + 5, 108, 38, label, tone="amber" if label in ("拿新牌", "插入") else "sky", size=17)
        add_array_strip(s, 234, ry, vals, cell_w=82, cell_h=46, gap=12, tones=tones, size=22)
        add_text(s, 636, ry + 3, 548, 40, note, size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 496, 560, 134, tone="mint", radius=14)
    add_text(s, 92, 512, 504, 102, "**近乎有序时飞快**：若数组已基本有序，内层\n`while` 几乎不移动，退化成接近 **`O(n)`**！", size=20, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 656, 496, 560, 134, tone="violet", radius=14)
    add_text(s, 684, 512, 504, 102, "**大厂真实应用**：C++ 的 `std::sort` 在元素个数\n`≤ 16` 的小区间里，正是切回**插入排序**收尾！", size=20, color=T.TONES["violet"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
    _ftr(s, 7)


def slide_08_bubble_select_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 朴素排序代码", "冒泡排序 & 选择排序核心循环（1-indexed）")

    add_code_box(
        s, 64, 152, 564, BUBBLE_CORE,
        title="bubble_sort.cpp", hl_lines=[3, 5, 7, 10],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, title_size=16,
    )
    add_code_box(
        s, 652, 152, 564, SELECT_CORE,
        title="selection_sort.cpp", hl_lines=[3, 5, 8],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, title_size=16,
    )

    add_card(s, 64, 540, 564, 96, tone="sky", radius=14)
    add_text(s, 90, 550, 512, 76, "冒泡内层上界是 **`n - i`**，因末尾 `i - 1` 格已就位；\n`swp` 检查可让有序输入只需 1 轮 **`O(n)`**。", size=18.5, color=T.PRIMARY_DARK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_card(s, 652, 540, 564, 96, tone="pink", radius=14)
    add_text(s, 678, 550, 512, 76, "选择排序只更新 **`pos`**，内层结束才交换一次；\n全过程最多 `n - 1` 次交换，但**不稳定**。", size=18.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)
    _ftr(s, 8)


def slide_09_insert_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 插入排序代码", "右移腾空位的核心循环 & 算力账本")

    add_code_box(
        s, 64, 152, 660, INSERT_CORE,
        title="insertion_sort.cpp", hl_lines=[3, 5, 7, 10],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, title_size=16,
    )
    add_callout(
        s, 64, 556, 660, 72,
        "细节：`j >= 1` 须写在 `a[j] > key` 左边，防短路越界读 `a[0]`！",
        tone="amber", size=18.5,
    )

    _draw_code_right_stack(
        s, 750, 466,
        top_title="逐行要点解析", top_tone="mint",
        top_bullets=[
            "从 **`i = 2`** 开始，因 `a[1]` 天然有序。",
            "先存 **`key = a[i]`**，否则右移会覆盖它。",
            "条件写严格 `>`，相等不右移，**稳定**！",
        ],
        bot_title="为什么必须学更快的排序？", bot_tone="pink",
        bot_text=(
            "1 秒约算 `10^8` 次简单操作：\n"
            "• `n = 5000`：`n^2` 约 `2.5 × 10^7`（能过）\n"
            "• `n = 10^5`：`n^2 = 10^{10}`（**必 TLE**！）\n"
            "• `O(n log n)` 约 `1.7 × 10^6`（仅 0.02s）"
        ),
        top_h=240, y_start=152, gap=18, bot_h=224,
    )
    _ftr(s, 9)


def slide_10_naive_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 朴素排序小结", "三大 `O(n^2)` 排序横向比较（适用 `n ≤ 5000`）")

    add_table(
        s, 64, 162, 1152, 326,
        headers=["算法", "最好 / 最坏时间", "交换次数", "稳定性", "一句话记忆"],
        rows=[
            ["**冒泡排序**", "`O(n)` / `O(n^2)`", "最多 `n(n-1)/2`", "**稳定**", "相邻比逆序，最大值冒到右边"],
            ["**选择排序**", "`O(n^2)` / `O(n^2)`", "**最多 `n - 1`**", "不稳定", "每轮记最小值下标，只换一次"],
            ["**插入排序**", "`O(n)` / `O(n^2)`", "右移替代交换", "**稳定**", "像理扑克牌，近乎有序时极快"],
        ],
        col_widths=[180, 218, 204, 140, 410],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "pink", "mint"],
    )

    add_callout(
        s, 64, 526, 1152, 102,
        "遇到 `n ≥ 10^5` 怎么办？两条突围路线：\n"
        "① 值域 `V` 很小 → 用**桶排序**做到 `O(n + V)`！   ② 值域很大 → 用**归并 / 快排 / `std::sort`** 做到 `O(n log n)`！",
        tone="amber", size=20.5,
    )
    _ftr(s, 10)


# =====================================================================
# 模块 03：桶排序 / 计数排序与值域局限（Slide 11–13）
# =====================================================================
def slide_11_bucket_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 桶排序原理", "值域小时，不用比较也能 `O(n + V)`！")

    add_card(s, 64, 152, 1152, 314, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "输入：`[3, 1, 3, 2, 1, 3]`（值域 `0 ~ 5`）→ 把每个数扔进对应编号的桶里计频！", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 96, 256, 168, 54, "桶 `cnt[x]`", size=19, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 254, ["0", "2", "1", "3", "0", "0"],
        cell_w=104, cell_h=58, gap=14,
        indices=["x=0", "x=1", "x=2", "x=3", "x=4", "x=5"],
        tones=["white", "sky", "mint", "violet", "white", "white"], size=24,
        center_in=(284, 820), index_size=16,
    )
    add_text(s, 96, 354, 168, 52, "按桶倒出", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 352, ["1", "1", "2", "3", "3", "3"],
        cell_w=104, cell_h=52, gap=14,
        tones=["sky", "sky", "mint", "violet", "violet", "violet"], size=22,
        center_in=(284, 820),
    )
    add_text(s, 96, 422, 1088, 30, "一次“谁大谁小”的比较都没做，只靠**数组下标天然有序**完成排序！", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 64, 496, 560, 134, tone="mint", radius=14)
    add_text(s, 92, 512, 504, 102, "**时间复杂度**：`O(n + V)`（`n` 投桶 + `V` 扫桶）。\n值域 `V ≤ 10^6` 且 `n = 10^6` 时比 `sort` 更快！", size=19.5, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 656, 496, 560, 134, tone="sky", radius=14)
    add_text(s, 684, 512, 504, 102, "**典型场景**：考试成绩 `0..100`、小写字母 `'a'..'z'`、\n明明的随机数（P1059，值域 `1..1000`）。", size=19.5, color=T.PRIMARY_DARK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
    _ftr(s, 11)


def slide_12_bucket_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 桶排序代码", "计数排序核心代码 & 一行改写为去重排序")

    add_code_box(
        s, 64, 152, 650, BUCKET_CORE,
        title="bucket_sort_core.cpp", hl_lines=[1, 7, 10],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, title_size=16,
    )
    add_callout(
        s, 64, 568, 650, 68,
        "去重改写（P1059）：第 10 行 **`while`** 改 **`if (cnt[v])`** 即可！",
        tone="mint", size=18.5,
    )

    _draw_code_right_stack(
        s, 740, 476,
        top_title="逐行要点解析", top_tone="sky",
        top_bullets=[
            "`cnt[]` 开在全局区，自动全部清零。",
            "读到 `x` 就给 **`cnt[x]++`**，不存原数组。",
            "按 `v = 0..Maxv` 从小到大吐出 `cnt[v]` 次。",
        ],
        bot_title="样例核对（Maxv = 100）", bot_tone="violet",
        bot_text=(
            "输入：`6` / `3 1 3 2 1 3`\n"
            "桶统计：`cnt[1]=2, cnt[2]=1, cnt[3]=3`\n"
            "输出：**`1 1 2 3 3 3`**（空间仅需 `O(V)`）"
        ),
        top_h=242, y_start=152, gap=18, bot_h=226,
    )
    _ftr(s, 12)


def slide_13_bucket_limits(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 值域局限", "桶排序很香，但遇到这 3 种数据会直接爆炸！")

    cards = [
        ("01", "值域太大爆内存", "pink", "若输入高达 **`10^9`**，\n开 `int cnt[10^9]` 需要\n**4 GB 内存**，直接 MLE！", "解法：先学离散化压坐标"),
        ("02", "负数不能当下标", "amber", "出现 `-500` 时写 `cnt[-500]`\n会**非法访问内存 RE**！\n（除非全体加偏移量）", "解法：偏移量或改用 sort"),
        ("03", "值域大但 `n` 很小", "violet", "哪怕只有 5 个数，如果范围是\n`0..10^8`，扫桶也要 **`10^8` 次**\n白白浪费时间 TLE！", "解法：比较排序 O(n log n)"),
    ]
    xs = [64, 460, 856]
    for (num, title, tone, desc, fix), x in zip(cards, xs):
        add_card(s, x, 158, 360, 352, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 184, 312, num, title, tone=tone, r=18, num_size=16, title_size=22)
        add_line(s, x + 36, 240, x + 324, 240, color=T.LINE, width_px=1.5)
        add_text(s, x + 28, 260, 304, 150, desc, size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)
        add_chip(s, x + 34, 434, 292, 46, fix, tone=tone, size=17.5)

    add_callout(
        s, 64, 540, 1152, 92,
        "总结：桶排序是“特种兵”，只在 **`0 ≤ a[i] ≤ 10^6`** 时出击！\n"
        "面对任意大整数和负数，我们需要**永远靠谱的通用高手** → 下一站：**归并排序 & 快速排序**。",
        tone="sky", size=20,
    )
    _ftr(s, 13)


# =====================================================================
# 模块 04：归并排序与逆序对 P1908（Slide 14–21）
# =====================================================================
def slide_14_merge_tree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 归并分治树", "拆成单个天然有序 → 自底向上两两合并")

    # 背景箭头先画，避免压住前景方块
    add_arrow(s, 560, 212, 384, 268, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, 720, 212, 896, 268, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, 332, 316, 272, 362, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 428, 316, 488, 362, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 852, 316, 792, 362, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 948, 316, 1008, 362, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 272, 412, 332, 456, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 488, 412, 428, 456, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 792, 412, 852, 456, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 1008, 412, 948, 456, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 420, 506, 560, 548, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_arrow(s, 860, 506, 720, 548, color=T.TONES["mint"]["strong"], width_px=2.4)

    # 顶层
    add_array_strip(s, 0, 162, ["5", "4", "2", "1"], cell_w=70, cell_h=48, gap=10, tones=["sky"] * 4, size=22, center_in=(64, 1152))
    add_text(s, 856, 170, 340, 34, "拆成左右两半（共 log n 层）", size=19, color=T.PRIMARY_DARK, bold=True)

    # 第二层
    add_array_strip(s, 0, 266, ["5", "4"], cell_w=70, cell_h=48, gap=10, tones=["violet"] * 2, size=22, center_in=(200, 360))
    add_array_strip(s, 0, 266, ["2", "1"], cell_w=70, cell_h=48, gap=10, tones=["violet"] * 2, size=22, center_in=(720, 360))

    # 第三层：单个有序
    for cx, v in [(270, "5"), (490, "4"), (790, "2"), (1010, "1")]:
        add_array_strip(s, 0, 364, [v], cell_w=68, cell_h=46, gap=0, tones=["amber"], size=22, center_in=(cx - 50, 100))
    add_text(s, 52, 372, 166, 32, "长度=1 天然有序", size=17, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.RIGHT)

    # 第四层：两两有序合并
    add_array_strip(s, 0, 456, ["4", "5"], cell_w=70, cell_h=48, gap=10, tones=["mint"] * 2, size=22, center_in=(200, 360))
    add_array_strip(s, 0, 456, ["1", "2"], cell_w=70, cell_h=48, gap=10, tones=["mint"] * 2, size=22, center_in=(720, 360))

    # 底层：合并完毕
    add_array_strip(s, 0, 542, ["1", "2", "4", "5"], cell_w=74, cell_h=50, gap=10, tones=["mint"] * 4, size=23, center_in=(64, 1152))
    add_text(s, 860, 550, 356, 34, "每层合并 O(n)，总计 O(n log n)！", size=19, color=T.TONES["mint"]["text"], bold=True)

    add_callout(
        s, 64, 608, 1152, 50,
        "核心优势：无论什么数据，**最坏也是 `O(n log n)`** 且**稳定**；代价是额外需要 `O(n)` 临时数组 `tmp[]`。",
        tone="sky", size=19,
    )
    _ftr(s, 14)


def slide_15_merge_anim1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 合并双指针 (1/2)", "两段已升序，用 `i`、`j` 谁小就先拿谁进 `tmp[]`")

    frames = [
        ("帧 1", ["2", "5", "8"], ["sky", "white", "white"], ["i=1", "", ""],
         ["3", "6", "7"], ["amber", "white", "white"], ["j=1", "", ""],
         ["2", "_", "_", "_", "_", "_"], ["mint", "slate", "slate", "slate", "slate", "slate"],
         "`a[i]=2 ≤ a[j]=3` → 拿 `2` 进 `tmp[1]`，`i++`"),
        ("帧 2", ["2", "5", "8"], ["slate", "sky", "white"], ["", "i=2", ""],
         ["3", "6", "7"], ["amber", "white", "white"], ["j=1", "", ""],
         ["2", "3", "_", "_", "_", "_"], ["mint", "mint", "slate", "slate", "slate", "slate"],
         "`a[i]=5 > a[j]=3` → 拿 `3` 进 `tmp[2]`，`j++`"),
    ]
    ys = [158, 404]
    for (tag, lvals, ltones, lidx, rvals, rtones, ridx, tvals, ttones, desc), fy in zip(frames, ys):
        add_card(s, 64, fy, 1152, 224, tone="white", radius=16, accent_left=T.PRIMARY)
        add_chip(s, 92, fy + 18, 92, 38, tag, tone="sky", size=17.5)
        add_text(s, 200, fy + 20, 980, 34, desc, size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

        add_text(s, 92, fy + 72, 240, 26, "左半区（已升序）", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
        add_array_strip(s, 92, fy + 128, lvals, cell_w=74, cell_h=50, gap=10, indices=lidx, tones=ltones, size=22, index_size=16)

        add_text(s, 376, fy + 72, 240, 26, "右半区（已升序）", size=17, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_array_strip(s, 376, fy + 128, rvals, cell_w=74, cell_h=50, gap=10, indices=ridx, tones=rtones, size=22, index_size=16)

        add_arrow(s, 636, fy + 153, 686, fy + 153, color=T.TONES["mint"]["strong"], width_px=2.8)
        add_text(s, 698, fy + 72, 480, 26, "临时数组 `tmp[l..r]`（指针 `k` 写入）", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_array_strip(s, 704, fy + 128, tvals, cell_w=70, cell_h=50, gap=9, tones=ttones, size=21)
    _ftr(s, 15)


def slide_16_merge_anim2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 合并双指针 (2/2)", "右半提前耗尽时，把左半剩余直接搬运回写")

    add_card(s, 64, 154, 1152, 218, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_chip(s, 92, 174, 92, 38, "帧 3", tone="mint", size=17.5)
    add_text(s, 200, 176, 980, 34, "比较到 `j = 4 > r` 右半已空！执行 `while (i <= mid)` 把 `8` 抄进去", size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 92, 228, 240, 26, "左半区剩余 `8`", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(s, 92, 284, ["2", "5", "8"], cell_w=74, cell_h=50, gap=10, indices=["", "", "i=3"], tones=["slate", "slate", "sky"], size=22, index_size=16)

    add_text(s, 376, 228, 240, 26, "右半区（已空）", size=17, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(s, 376, 284, ["3", "6", "7"], cell_w=74, cell_h=50, gap=10, indices=["", "", ""], tones=["slate", "slate", "slate"], size=22, index_size=16)

    add_arrow(s, 636, 309, 686, 309, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_text(s, 698, 228, 480, 26, "合并完成！拷贝回 `a[l..r]`", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(s, 704, 284, ["2", "3", "5", "6", "7", "8"], cell_w=70, cell_h=50, gap=9, tones=["mint"] * 6, size=21)

    add_card(s, 64, 398, 560, 234, tone="sky", radius=16)
    add_text(s, 92, 420, 504, 32, "为什么这一步只花 `O(r - l + 1)`？", size=22, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 464, 504, 148, [
        "每次循环要么 `i++`，要么 `j++`，**绝不回头**。",
        "两个收尾 `while` 只把没扫完的一边抄进 `tmp`。",
        "末尾把 `tmp[l..r]` 拷回 `a[l..r]`。",
    ], size=19, space_after=10, line_spacing=1.34)

    add_card(s, 656, 398, 560, 234, tone="violet", radius=16)
    add_text(s, 684, 420, 504, 32, "为什么不能漏掉 `tmp[]` 回写？", size=22, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 684, 464, 504, 148, [
        "`tmp[]` 只是**草稿纸**，上层递归只读 `a[]`！",
        "不写回 `a[l..r]`，上一层合并的还是乱序旧数据。",
        "技巧：`tmp[]` 开在全局区，绝不在函数里反复申请！",
    ], size=19, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.34)
    _ftr(s, 16)


def slide_17_p1908_define(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 逆序对定义", "洛谷 P1908：什么是逆序对？一起手数样例")

    add_card(s, 64, 154, 1152, 128, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 174, 1088, 34, "定义：下标 **`p < q`** 且数值 **`a[p] > a[q]`** 的数对 `(a[p], a[q])`，叫一个**逆序对**。", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 96, 222, 1088, 34, "暴力两层循环枚举 `(p, q)` 是 `O(n^2)`；而 `n ≤ 5 × 10^5` 必须做到 **`O(n log n)`**！", size=20, color=T.TONES["pink"]["text"], align=PP_ALIGN.CENTER)

    add_card(s, 64, 306, 1152, 326, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 326, 1088, 30, "手数样例：`a = [5, 4, 2, 6, 3, 1]`（按右端点 `a[q]` 统计前面有几个比它大）", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 96, 372, 1088, 198,
        headers=["右端点 `a[q]`", "4", "2", "6", "3", "1"],
        rows=[
            ["前面更大的数", "5", "5, 4", "无", "5, 4, 6", "5, 4, 2, 6, 3"],
            ["新增逆序对数", "**1**", "**2**", "**0**", "**3**", "**5**"],
        ],
        col_widths=[200, 126, 150, 100, 192, 320],
        header_size=19, cell_size=19,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=[None, "mint"],
    )
    add_text(s, 96, 584, 1088, 32, "总数 = `1 + 2 + 0 + 3 + 5` = **`11`** ！下一步：如何用归并排序 1 行代码算出来？", size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _ftr(s, 17)


def slide_18_p1908_formula(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 逆序对推导", "为什么归并时只需加一句 `ans += mid - i + 1`？")

    add_card(s, 64, 154, 1152, 294, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 110, 176, 440, 28, "左半区（已升序，`l..mid`）", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 240, ["2", "4", "5", "8"],
        cell_w=86, cell_h=58, gap=12,
        indices=["l=0", "i=1", "2", "mid=3"],
        tones=["white", "pink", "pink", "pink"], size=24,
        center_in=(110, 440), index_size=16,
    )

    add_text(s, 690, 176, 420, 28, "右半区（已升序，`mid+1..r`）", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 240, ["3", "6", "7"],
        cell_w=86, cell_h=58, gap=12,
        indices=["j=4", "5", "r=6"],
        tones=["amber", "white", "white"], size=24,
        center_in=(690, 420), index_size=16,
    )

    add_rect(s, 112, 326, 1056, 98, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 136, 336, 1008, 78,
        "发现 **`a[i] = 4 > a[j] = 3`**：因为左半区已经升序，所以 **`i..mid` 里的 `[4, 5, 8]` 全都大于 `3`**！\n"
        "一次就贡献 **`mid - i + 1 = 3 - 1 + 1 = 3`** 个逆序对，且以后 `3` 移出，绝不重复计数！",
        size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 64, 474, 560, 158, tone="sky", radius=16)
    add_text(s, 92, 492, 504, 32, "为什么必须写 `a[i] <= a[j]`？", size=22, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 532, 504, 86, "相等的两个数**不算**逆序对！\n带等号时先放左边 `a[i]`，既保证归并**稳定**，又不会误加 `mid - i + 1`。", size=19, color=T.PRIMARY_DARK, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 474, 560, 158, tone="amber", radius=16)
    add_text(s, 684, 492, 504, 32, "为什么 `ans` 必须开 `long long`？", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 684, 532, 504, 86, "`n = 5 × 10^5` 全倒序时，逆序对总数是\n`n(n - 1) / 2` 约 `1.25 × 10^{11}`，远超 `int` 上限 `2.1 × 10^9`！", size=19, color=T.TONES["amber"]["text"], line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 18)


def slide_19_p1908_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · P1908 完整代码 (1/3)", "逆序对：全局声明与递归拆分左右半区")

    add_code_box(
        s, 64, 152, 720, P1908_CODE[:13],
        title="p1908_inversions.cpp (1/3)", hl_lines=[4, 6, 11, 12, 13],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    add_callout(
        s, 64, 594, 720, 56,
        "数据范围 `n ≤ 5 × 10^5`，数组开 `Maxn + 5` 留足安全余量。",
        tone="sky", size=18.5,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="sky",
        top_bullets=[
            "`ll ans = 0;` 64 位防溢出。",
            "`tmp[]` 开在全局，避免反复建数组。",
            "`(l + r) >> 1` 等价 `(l + r) / 2`。",
        ],
        bot_title="递归树执行顺序", bot_tone="violet",
        bot_text=(
            "先递归完左半 `msort(l, mid)` 与右半 `msort(mid + 1, r)`；\n"
            "返回到本层时，**两段各自已经升序**，准备合并并计数！"
        ),
        top_h=274, y_start=152, gap=18, bot_h=206,
    )
    _ftr(s, 19)


def slide_20_p1908_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · P1908 完整代码 (2/3)", "逆序对：双指针合并与核心计数行")

    add_code_box(
        s, 64, 152, 720, P1908_CODE[13:28],
        title="p1908_inversions.cpp (2/3)", hl_lines=[4, 9],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="pink",
        top_bullets=[
            "第 17 行 `<=`，相等不算逆序。",
            "第 22 行：**`ans += mid - i + 1;`**",
            "两句 `while` 抄完剩余元素。",
        ],
        bot_title="状态快照（关键瞬间）", bot_tone="amber",
        bot_text=(
            "左 `[2,4,5,8]` (`i=1, mid=3`)\n"
            "右 `[3,6,7]` (`j=4`)\n"
            "走 `else`：填 `3`，`ans += 3`！"
        ),
        top_h=264, y_start=152, gap=18, bot_h=190,
    )
    _ftr(s, 20)


def slide_21_p1908_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · P1908 完整代码 (3/3)", "逆序对：回写数组与 `main` 主函数")

    add_code_box(
        s, 64, 152, 720, P1908_CODE[28:],
        title="p1908_inversions.cpp (3/3)", hl_lines=[2, 10, 11],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=29, title_size=16,
    )
    add_callout(
        s, 64, 594, 720, 56,
        "`n = 5 × 10^5` 读入量大，用 **`scanf / printf`** 防止 `cin/cout` 慢 I/O 超时！",
        tone="amber", size=18.5,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="mint",
        top_bullets=[
            "第 29–30 行把 `tmp` 拷回 **`a[]`**。",
            "第 38 行调 `msort(1, n)` 排序。",
            "第 39 行用 **`%lld`** 打印 `ll`。",
        ],
        bot_title="样例核对 & 复杂度", bot_tone="mint",
        bot_text=(
            "输入：`6` / `5 4 2 6 3 1`\n"
            "输出：**`11`**\n"
            "时间：`O(n log n)`  ·  空间：`O(n)`"
        ),
        top_h=274, y_start=152, gap=18, bot_h=206,
    )
    _ftr(s, 21)


# =====================================================================
# 模块 05：快速排序 Hoare 双指针 P1177（Slide 22–27）
# =====================================================================
def slide_22_qsort_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 快排分区直觉", "选一个枢轴 `x`：小的放左边，大的放右边")

    add_card(s, 64, 154, 1152, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 176, 1088, 30, "Hoare 双指针分区：选中间元素 **`x = a[(l + r) >> 1]`** 作为分界枢轴", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 254, ["5", "4", "2", "6", "3", "1"],
        cell_w=92, cell_h=56, gap=14,
        indices=["l=1", "2", "mid=3", "4", "5", "r=6"],
        tones=["sky", "white", "amber", "white", "white", "pink"], size=24,
        center_in=(64, 1152), index_size=16,
    )
    add_rect(s, 112, 336, 1056, 84, fill=T.SKY_TINT, border=T.CARD_BORDER, radius=12)
    add_text(
        s, 136, 344, 1008, 68,
        "• 左指针 **`i`** 从左往右找 **`≥ x`** 的数（遇到 `< x` 就继续走），停在 `a[1] = 5`\n"
        "• 右指针 **`j`** 从右往左找 **`≤ x`** 的数（遇到 `> x` 就继续走），停在 `a[6] = 1` → **立刻交换！**",
        size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 64, 470, 560, 160, tone="mint", radius=16)
    add_text(s, 92, 492, 504, 30, "原地分区，常数极小", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 92, 532, 504, 86, [
        "不需要额外 `tmp[]` 数组，空间仅递归栈 `O(log n)`。",
        "平均时间 **`O(n log n)`**，实际跑得比归并更快。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_card(s, 656, 470, 560, 160, tone="pink", radius=16)
    add_text(s, 684, 492, 504, 30, "与归并排序的核心区别", size=22, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 532, 504, 86, [
        "归并是**先递归再合并**；快排是**先分区再递归**。",
        "快排会跨元素交换，所以它是**不稳定排序**。",
    ], size=19, bullet_color=T.TONES["pink"]["strong"], space_after=8)
    _ftr(s, 22)


def slide_23_hoare_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · Hoare 过程手推", "一轮分区全追踪：`[5, 4, 2, 6, 3, 1]`（选 `x = 2`）")

    add_card(s, 64, 152, 1152, 366, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    rows = [
        ("第 1 步", ["5", "4", "2", "6", "3", "1"], ["sky", "white", "amber", "white", "white", "pink"], "`i=1(5), j=6(1)` → `i < j`，交换！", 182),
        ("第 2 步", ["1", "4", "2", "6", "3", "5"], ["mint", "sky", "pink", "white", "white", "violet"], "`i=2(4), j=3(2)` → `i < j`，交换！", 262),
        ("第 3 步", ["1", "2", "4", "6", "3", "5"], ["mint", "pink", "sky", "white", "white", "violet"], "`i=3(4), j=2(2)` → `i >= j`，停止！", 342),
        ("结果", ["1", "2", "4", "6", "3", "5"], ["mint", "mint", "violet", "violet", "violet", "violet"], "递归 `qsort(1, 2)` 和 `qsort(3, 6)`", 422),
    ]
    for tag, vals, tones, note, ry in rows:
        add_chip(s, 92, ry + 8, 108, 38, tag, tone="mint" if tag == "结果" else "sky", size=17)
        add_array_strip(s, 224, ry, vals, cell_w=72, cell_h=52, gap=10, tones=tones, size=22)
        add_text(s, 728, ry + 6, 466, 40, note, size=19, color=T.TEXT if tag != "结果" else T.TONES["mint"]["text"], bold=(tag == "结果"), valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 542, 1152, 90,
        "**分区不变量**：`while (i < j)` 结束时，一定满足 **`a[l..j] ≤ x`** 且 **`a[j+1..r] ≥ x`**。\n"
        "因此左、右两边只需要各自再排序，**合并步骤完全不需要**！",
        tone="mint", size=20,
    )
    _ftr(s, 23)


def slide_24_qsort_guards(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 快排两大生死线", "为什么取中点？为什么只能写 `(l, j)` 和 `(j + 1, r)`？")

    add_card(s, 64, 156, 560, 474, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 184, 504, 34, "① 防有序退化：必须取中点！", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_rect(s, 92, 234, 504, 128, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=12)
    add_text(
        s, 112, 246, 464, 104,
        "如果固定选左端点 **`x = a[l]`**：\n"
        "遇到 `[1, 2, 3, ..., n]`（已排序），每次只分出 1 个元素，递归深度变成 `n`，时间退化 **`O(n^2)`** TLE！",
        size=19, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_bullets(s, 92, 386, 504, 212, [
        "取 **`x = a[(l + r) >> 1]`** 可打破有序/倒序规律。",
        "考场极恶题仍可能卡掉固定中点快排！",
        "所以实战做排序题，优先用 **`std::sort`**（不会退化）。",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.38)

    add_card(s, 656, 156, 560, 474, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 184, 504, 34, "② 递归边界：为什么配 `j`？", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_rect(s, 684, 234, 504, 128, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(
        s, 704, 246, 464, 104,
        "用 **`[1, 2]`** 反证（`l=1, r=2, mid=1, x=1`）：\n"
        "结束时 **`i = 1, j = 1`**！若错写 `qsort(i, r)` 即 **`qsort(1, 2)`**，自己调自己，**无限递归爆栈 RE**！",
        size=19, color=T.PRIMARY_DARK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_bullets(s, 684, 386, 504, 212, [
        "记死黄金搭配：`mid = (l + r) >> 1` **向下取整** → 配 **`(l, j)` 和 `(j + 1, r)`**。",
        "因为向下取整保证 **`j < r`** 恒成立，区间严格变小！",
        "（口诀：**左中配 `j`，右中配 `i`**）",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.38)
    _ftr(s, 24)


def slide_25_p1177_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1177 完整代码 (1/3)", "Hoare 快排：枢轴选择与哨兵指针初始化")

    add_code_box(
        s, 64, 152, 720, P1177_CODE[:12],
        title="p1177_qsort.cpp (1/3)", hl_lines=[9, 10, 11],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    add_callout(
        s, 64, 580, 720, 62,
        "注意：先用局部变量 `x` 存住**值**，而不是存下标！因交换会改变中点里的数。",
        tone="amber", size=18.5,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="sky",
        top_bullets=[
            "第 7 行 `l >= r`：单元素返回。",
            "第 9 行取中点值 `x` 防退化。",
            "第 10 行哨兵放区间**外侧一格**。",
        ],
        bot_title="哨兵初值为何放外侧？", bot_tone="violet",
        bot_text=(
            "`i = l - 1, j = r + 1`，因内层\n"
            "用 **`do ... while`** 先走再比，\n"
            "首次正好落在 `a[l]` 和 `a[r]`！"
        ),
        top_h=274, y_start=152, gap=18, bot_h=198,
    )
    _ftr(s, 25)


def slide_26_p1177_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1177 完整代码 (2/3)", "Hoare 快排：双指针推进、交换与递归")

    add_code_box(
        s, 64, 152, 720, P1177_CODE[12:24],
        title="p1177_qsort.cpp (2/3)", hl_lines=[3, 6, 7, 8, 10, 11],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=13, title_size=16,
    )
    add_callout(
        s, 64, 580, 720, 62,
        "绝不能把 `< x` 和 `> x` 改成 `<=` / `>=`！否则遇全相等数组直接**越界死循环**。",
        tone="pink", size=18.5,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="pink",
        top_bullets=[
            "`do i++` 保证每次至少前进 1 格。",
            "遇全相等数组，交换后仍停中间。",
            "递归固定：**`(l, j)`** 与 **`(j+1, r)`**。",
        ],
        bot_title="为什么 `x` 在中间不会越界？", bot_tone="mint",
        bot_text=(
            "因为 `a[l..r]` 里**一定存在等于 `x` 的元素**！\n"
            "`i` 与 `j` 遇到它一定会停下，起到天然哨兵作用。"
        ),
        top_h=274, y_start=152, gap=18, bot_h=198,
    )
    _ftr(s, 26)


def slide_27_p1177_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1177 完整代码 (3/3)", "Hoare 快排：主函数读入与规范输出")

    add_code_box(
        s, 64, 152, 720, P1177_CODE[24:],
        title="p1177_qsort.cpp (3/3)", hl_lines=[7, 9],
        size_px=18.5, line_h_px=27.5, head_h=36, pad_y=12, start_ln=25, title_size=16,
    )
    add_card(s, 64, 536, 720, 106, tone="sky", radius=14)
    add_text(
        s, 92, 546, 664, 86,
        "**样例验证（P1177）**：输入 `5` / `4 2 4 5 1` → 输出 **`1 2 4 4 5`**。\n"
        "第 33 行用三目 `i == n ? '\\n' : ' '` 避免行末多余空格！",
        size=19, color=T.PRIMARY_DARK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="mint",
        top_bullets=[
            "读入 `n ≤ 10^5` 用 `scanf` 更稳更快。",
            "调用 `qsort(1, n)` 对闭区间排序。",
            "输出时末尾自动换行。",
        ],
        bot_title="考场实战建议", bot_tone="amber",
        bot_text=(
            "P1177 专门卡纯手写朴素快排！\n"
            "理解原理必会手写，但正式比赛直接上 **`std::sort`**！"
        ),
        top_h=274, y_start=152, gap=18, bot_h=194,
    )
    _ftr(s, 27)


# =====================================================================
# 模块 06：std::sort、严格弱序与 P1093 奖学金（Slide 28–34）
# =====================================================================
def slide_28_std_sort_range(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · std::sort 用法", "记住左闭右开区间：`[a + 1, a + n + 1)`")

    add_card(s, 64, 152, 1152, 266, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "传给 `std::sort(first, last)` 的两个指针：**包含 `first`，不包含 `last`！**", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 250, ["?", "5", "2", "8", "1", "4", "?"],
        cell_w=108, cell_h=56, gap=14,
        indices=["a+0", "a+1 (含)", "a+2", "a+3", "a+4", "a+5 (含)", "a+6 (不含)"],
        tones=["slate", "mint", "mint", "mint", "mint", "mint", "pink"], size=22,
        center_in=(64, 1152), index_size=16,
    )
    add_rect(s, 112, 332, 1056, 60, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(
        s, 128, 338, 1024, 48,
        "1-indexed 存 `a[1..n]` → 必写 **`sort(a + 1, a + n + 1);`**（写 `a + n` 会漏排 `a[n]`！）",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_code_box(
        s, 64, 444, 1152,
        [
            "sort(a, a + n);                          // 0-indexed：排 a[0..n-1]（默认升序）",
            "sort(a + 1, a + n + 1);                  // 1-indexed：排 a[1..n]（最常用）",
            "sort(a + 1, a + n + 1, greater<int>());  // 内置降序规则（排 int 无需手写 cmp）",
            "sort(a + 1, a + n + 1, cmp);             // 自定义规则（结构体 / 多关键字）",
        ],
        title="sort_usage.cpp", hl_lines=[2, 4],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, show_ln=False, title_size=16,
    )
    _ftr(s, 28)


def slide_29_introsort(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · std::sort 底层", "内省排序（Introsort）：集齐三大排序优点")

    cards = [
        ("快排打头阵", "sky", "绝大多数时候走快排，\n利用超小常数和缓存友好，\n**速度全竞赛最快**。"),
        ("堆排兜底线", "violet", "一旦递归太深（超过 `2 log n`），\n立刻切换为堆排序，\n保证**最坏也是 `O(n log n)`**！"),
        ("插入收小尾", "mint", "当子区间长度 **`≤ 16`** 时，\n切回插入排序收尾，\n减少递归调用开销。"),
    ]
    xs = [64, 460, 856]
    for (title, tone, desc), x in zip(cards, xs):
        add_card(s, x, 160, 360, 260, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 52, 188, 256, 44, title, tone=tone, size=19.5)
        add_text(s, x + 28, 258, 304, 134, desc, size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48)

    add_card(s, 64, 448, 1152, 184, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 470, 1088, 34, "`std::sort` vs `std::stable_sort` 怎么选？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 96, 514, 1088, 100,
        headers=["函数", "底层算法", "稳定性", "适用场景"],
        rows=[
            ["**`std::sort`**", "内省排序（快+堆+插）", "不稳定", "99% 竞赛题默认首选"],
            ["**`std::stable_sort`**", "归并排序", "**稳定**", "要求相等元素保持原顺序"],
        ],
        col_widths=[250, 290, 148, 400],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=[None, "mint"],
    )
    _ftr(s, 29)


def slide_30_strict_weak_order(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 严格弱序铁律", "自定义 `cmp` 时，相等绝不能返回 `true`！")

    add_card(s, 64, 152, 560, 314, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 34, "`cmp(x, y)` 的唯一含义", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 212, [
        "回答：“**`x` 是否必须排在 `y` 前面？**”",
        "**反自反**：`cmp(x, x)` 必须返回 **`false`**。",
        "**反对称**：若 `cmp(x, y)` 为真，`cmp(y, x)` 必假。",
        "**传递性**：`x` 在 `y` 前、`y` 在 `z` 前 → `x` 在 `z` 前。",
    ], size=19.5, space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 314, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 34, "写成 `<=` / `>=` 会发生什么？", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 684, 222, 504,
        [
            "bool bad(int x, int y)",
            "{",
            "    return x <= y; // 致命错误！",
            "}",
        ],
        title="danger_cmp.cpp", hl_lines=[3],
        size_px=18.0, line_h_px=25.0, head_h=32, pad_y=8, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 684, 386, 504, 66,
        "STL 内部用 `while (cmp(*i, pivot)) i++;` 扫描。\n全相等时 `cmp(x, x)` 恒真 → 指针**狂飙越界 RE**！",
        size=18.5, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.38, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 498, 1152, 130,
        "黄金记忆法：`cmp` 只用 **`<`**（升序）或 **`>`**（降序），**绝不带等号 `=`**！\n"
        "遇到所有关键字都相等时，函数走到底返回 **`false`**（两个相等谁在前都行，别打架！）。",
        tone="mint", size=20.5,
    )
    _ftr(s, 30)


def slide_31_multi_key_cmp(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 多关键字排序", "先比主关键字，不同就立刻 `return`！")

    add_code_box(
        s, 64, 154, 668,
        [
            "bool cmp(const Stu &x, const Stu &y)",
            "{",
            "    if (x.tot != y.tot)",
            "        return x.tot > y.tot; // 总分降序",
            "    if (x.ch != y.ch)",
            "        return x.ch > y.ch;   // 语文降序",
            "    return x.id < y.id;       // 学号升序",
            "}",
        ],
        title="multi_key_cmp.cpp", hl_lines=[4, 6, 7],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=16,
    )

    _draw_code_right_stack(
        s, 756, 460,
        top_title="三步写作模板", top_tone="sky",
        top_bullets=[
            "先判断 **`!=`**，不同就直接比大小返回。",
            "想**降序**写 `>`，想**升序**写 `<`。",
            "参数加 **`const Stu &`** 避免整块拷贝。",
        ],
        bot_title="如果 `id` 也可能相等？", bot_tone="amber",
        bot_text=(
            "最后一行仍然写 `return x.id < y.id;`！\n"
            "因为相等时 `<` 自然返回 **`false`**，\n"
            "**绝不要**在末尾兜底 `return true;`！"
        ),
        top_h=236, y_start=154, gap=18, bot_h=176,
    )

    add_card(s, 64, 480, 668, 152, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 498, 612, 30, "常见错误：忘记 `if (x.tot != y.tot)` 直接 `return`", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_text(
        s, 92, 536, 612, 82,
        "若总分相等直接 `return x.tot > y.tot;`，会立刻返回 `false`，\n"
        "**后面比语文和学号的代码根本没机会执行**！",
        size=18.5, color=T.TEXT, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 31)


def slide_32_p1093_model(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题 P1093 建模", "洛谷 P1093：奖学金（结构体多关键字）")

    add_card(s, 64, 156, 560, 326, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 34, "题目规则（`6 ≤ n ≤ 300`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 232, 504, 224, [
        "学号依次为 `1 ~ n`，读入语文、数学、英语成绩。",
        "计算总分 **`tot = ch + ma + en`**。",
        "规则：① 总分高者在前；② 总分相同语文高者在前；③ 仍相同学号小者在前。",
        "输出前 **5** 名同学的 `学号 总分`。",
    ], size=19.5, space_after=12, line_spacing=1.34)

    add_card(s, 656, 156, 560, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 34, "三步建好结构体模型", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_flow_node(s, 688, 236, 496, 62, "1. 捆绑 `id, ch, ma, en, tot` 进 `Stu`", tone="sky", title_size=18)
    add_arrow(s, 936, 300, 936, 322, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 688, 324, 496, 62, "2. 按 3 级优先级写严格 `<` / `>` 的 `cmp`", tone="violet", title_size=18)
    add_arrow(s, 936, 388, 936, 410, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 688, 412, 496, 54, "3. `sort(s + 1, s + n + 1, cmp)` 输出前 5", tone="mint", title_size=18)

    add_callout(
        s, 64, 512, 1152, 116,
        "思考：为什么必须用 `struct` 把 **`id`** 和三科成绩捆在一起？\n"
        "因为如果只排总分数组，排完后你就**彻底找不到它原来是几号同学、语文考了多少分**了！",
        tone="amber", size=20.5,
    )
    _ftr(s, 32)


def slide_33_p1093_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P1093 完整代码 (1/2)", "奖学金：结构体定义与三级 `cmp` 函数")

    add_code_box(
        s, 64, 152, 720, P1093_CODE[:15],
        title="p1093_scholarship.cpp (1/2)", hl_lines=[6, 10, 11, 12, 13, 14],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="sky",
        top_bullets=[
            "`s[Maxn + 5]` 开在全局结构体数组。",
            "`tot` 提前算好，避免 `cmp` 重复加法。",
            "三级 `cmp` 严格按题意顺序判断。",
        ],
        bot_title="严格弱序自检", bot_tone="mint",
        bot_text=(
            "全代码只用了 **`>`** 和 **`<`**，没有任何等号！\n"
            "总分相同看语文；语文再相同，学号各不相同，**必有唯一顺序**。"
        ),
        top_h=264, y_start=152, gap=18, bot_h=190,
    )
    _ftr(s, 33)


def slide_34_p1093_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P1093 完整代码 (2/2)", "奖学金：读入排序、输出前 5 与样例核对")

    add_code_box(
        s, 64, 152, 720, P1093_CODE[15:],
        title="p1093_scholarship.cpp (2/2)", hl_lines=[11, 12, 13],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=16, title_size=16,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="mint",
        top_bullets=[
            "第 23 行别漏 **`s[i].id = i`**！",
            "第 26 行右端点是 **`s + n + 1`**。",
            "第 27 行题目只需输出前 **5** 名。",
        ],
        bot_title="官方样例核对（6 人）", bot_tone="amber",
        bot_text=(
            "6号 `265` > 4号 `264` > 3号 `258`\n"
            "> 2号 `244` > 1号 `237`（淘汰 5号）\n"
            "`O(n log n)`，`n = 300` 秒过！"
        ),
        top_h=242, y_start=152, gap=18, bot_h=212,
    )
    _ftr(s, 34)


# =====================================================================
# 模块 07：坐标离散化三步曲（Slide 35–40）
# =====================================================================
def slide_35_disc_why(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 坐标离散化", "数字高达 `10^9` 开不下数组？只保留排名就行！")

    add_card(s, 64, 152, 1152, 232, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 174, 1088, 30, "只关心“谁大谁小、谁和谁相等”时，把大值域压进 **`1 ~ m`**！", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 236, ["10^9", "-500", "20", "10^9", "20"],
        cell_w=134, cell_h=50, gap=18,
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["pink", "sky", "amber", "pink", "amber"], size=21,
        center_in=(64, 1152), index_size=16,
    )
    add_text(s, 96, 294, 1088, 28, "↓  压缩后（值域从 `2 × 10^9` 缩成 `3`！）", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 326, ["3", "1", "2", "3", "2"],
        cell_w=134, cell_h=44, gap=18,
        tones=["pink", "sky", "amber", "pink", "amber"], size=22,
        center_in=(64, 1152),
    )

    add_card(s, 64, 412, 560, 222, tone="sky", radius=16)
    add_text(s, 92, 434, 504, 32, "离散化的核心本质", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 478, 504, 138, [
        "值域虽有 `[-10^9, 10^9]`，但**出现的数最多 `n` 个**。",
        "用排序去重后的**名次（`1 ~ m`）**代替原值。",
        "原本的大小关系、相等关系 **100% 不变**！",
    ], size=19, space_after=8, line_spacing=1.34)

    add_card(s, 656, 412, 560, 222, tone="mint", radius=16)
    add_text(s, 684, 434, 504, 32, "以后哪些专题天天用它？", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 478, 504, 138, [
        "树状数组 / 线段树处理大值域逆序对或计数。",
        "区间染色、扫描线把 `10^9` 压成 `10^5` 段。",
        "前缀和与差分处理稀疏大坐标。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.34)
    _ftr(s, 35)


def slide_36_disc_steps(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 离散化三步曲", "复制排序 → `unique` 去重 → `lower_bound` 查编号")

    add_arrow(s, 428, 322, 456, 322, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 824, 322, 852, 322, color=T.PRIMARY, width_px=3.0)

    steps = [
        ("1", "拷贝并排序", "sky", "保留原数组 `a[1..n]` 不动，\n拷贝进 `b[1..n]` 并排序：\n`sort(b + 1, b + n + 1);`", "[-500, 20, 20, 10^9, 10^9]"),
        ("2", "原地去重算 `m`", "violet", "把重复值挤到末尾，\n算出不同元素个数 **`m`**：\n`unique(...) - (b + 1)`", "b[1..3] = [-500, 20, 10^9]\nm = 3"),
        ("3", "二分查新编号", "mint", "对每个 `a[i]` 查排名：\n`lower_bound(...) - b`\n得到 **`1 ~ m`** 的新下标！", "a[1]=10^9 → id=3\na[2]=-500 → id=1"),
    ]
    xs = [64, 460, 856]
    for (num, title, tone, desc, ex), x in zip(steps, xs):
        add_card(s, x, 158, 360, 336, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 184, 316, num, title, tone=tone, r=19, num_size=17, title_size=22)
        add_text(s, x + 22, 246, 316, 128, desc, size=18.5, color=T.TEXT, line_spacing=1.46, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, x + 18, 392, 324, 80, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 26, 398, 308, 68, ex, size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_callout(
        s, 64, 524, 1152, 104,
        "如何把新编号 `id` **还原回原来的大数**？超级简单：直接查 **`b[id]`** 就是原值！\n"
        "因为 `b[1..m]` 已经按升序存好了全部不重复的原数值（如 `b[3] = 10^9`）。",
        tone="amber", size=20,
    )
    _ftr(s, 36)


def slide_37_disc_hand_12(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 手推 Step 1–2", "`sort` 与 `unique` 到底把数组变成了什么？")

    add_card(s, 64, 154, 1152, 200, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 174, 1092, 30, "Step 1：拷贝到 `b[]` 后执行 **`sort(b + 1, b + n + 1);`**（`unique` 必须先排序！）", size=21, color=T.PRIMARY_DARK, bold=True)
    add_array_strip(
        s, 0, 246, ["-500", "20", "20", "10^9", "10^9"],
        cell_w=134, cell_h=54, gap=16,
        indices=["b[1]", "b[2]", "b[3]", "b[4]", "b[5]"],
        tones=["sky", "amber", "amber", "pink", "pink"], size=21,
        center_in=(64, 1152), index_size=16,
    )
    add_text(s, 94, 312, 1092, 28, "此时相同的数已经紧挨在一起，`unique` 才能把它们去重！", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_card(s, 64, 380, 1152, 250, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 94, 400, 1092, 30, "Step 2：**`int m = unique(b + 1, b + n + 1) - (b + 1);`**（只去**相邻**重复！）", size=21, color=T.TONES["violet"]["text"], bold=True)
    add_array_strip(
        s, 0, 472, ["-500", "20", "10^9", "?", "?"],
        cell_w=134, cell_h=54, gap=16,
        indices=["b[1]", "b[2]", "b[3]", "b+4 (返回)", "b+5"],
        tones=["mint", "mint", "mint", "slate", "slate"], size=21,
        center_in=(64, 1152), index_size=16,
    )
    add_rect(s, 112, 546, 1056, 62, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=12)
    add_text(
        s, 136, 552, 1008, 50,
        "`unique` **不会释放内存**，只是把不重复元素移到前面，返回尾后指针 **`b + 4`** → `m = (b + 4) - (b + 1) = 3`！",
        size=19.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 37)


def slide_38_disc_hand_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 手推 Step 3", "`lower_bound` 二分查找：得到唯一排名 `1 ~ m`")

    add_table(
        s, 64, 156, 1152, 166,
        headers=["STL 二分函数", "在有序数组 `b[1..m]` 中找什么？", "返回值（减 `b` 得下标）"],
        rows=[
            ["**`lower_bound`**", "第一个 **`≥ x`** 的元素位置", "存在时正好是它的排名 `1..m`"],
            ["**`upper_bound`**", "第一个 **`> x`** 的元素位置", "可用于统计 `≤ x` 的元素个数"],
        ],
        col_widths=[250, 452, 450],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", None],
    )

    add_card(s, 64, 348, 1152, 200, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 368, 1088, 30, "逐个查询 `a[i]` 在 `b[1..3] = [-500, 20, 10^9]` 中的排名：`lower_bound(b + 1, b + m + 1, a[i]) - b`", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 96, 412, 1088, 116,
        headers=["原数组", "`a[1] = 10^9`", "`a[2] = -500`", "`a[3] = 20`", "`a[4] = 10^9`", "`a[5] = 20`"],
        rows=[
            ["新编号 `id`", "**3**", "**1**", "**2**", "**3**", "**2**"],
        ],
        col_widths=[188, 180, 180, 180, 180, 180],
        header_size=18.5, cell_size=21,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=["sky"],
    )

    add_callout(
        s, 64, 574, 1152, 66,
        "小提醒：C++ 指针相减**自动按元素个数计算**（不用除以 `sizeof(int)`）；`m` 减 `b + 1`，排名 `id` 减 **`b`**！",
        tone="amber", size=19,
    )
    _ftr(s, 38)


def slide_39_disc_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 离散化模板 (1/2)", "完整可编译模板：保留原数组与排序副本")

    add_code_box(
        s, 64, 152, 720, DISCRETIZE_CODE[:13],
        title="discretize.cpp (1/2)", hl_lines=[4, 12],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    add_callout(
        s, 64, 594, 720, 56,
        "小技巧：也可以用 `vector<int>` 存 `b`，但竞赛里静态数组速度更快、写法直观。",
        tone="sky", size=18.5,
    )
    _draw_code_right_stack(
        s, 808, 408,
        top_title="逐行要点解析", top_tone="sky",
        top_bullets=[
            "`a[]` 存原序列，全程**绝不排序它**！",
            "`b[]` 作为副本，专门用于排序和去重。",
            "第 12 行拷贝一份 `b[i] = a[i]`。",
        ],
        bot_title="为什么不能只开一个数组？", bot_tone="pink",
        bot_text=(
            "如果直接在 `a[]` 上排序去重，原来第 `i` 个位置的数是几就**彻底丢失**了！\n"
            "必须用 `a[i]` 去查 `b[]` 中的排名。"
        ),
        top_h=274, y_start=152, gap=18, bot_h=206,
    )
    _ftr(s, 39)


def slide_40_disc_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 离散化模板 (2/2)", "完整可编译模板：去重与 `lower_bound` 映射")

    add_code_box(
        s, 64, 152, 736, DISCRETIZE_CODE[13:],
        title="discretize.cpp (2/2)", hl_lines=[1, 2, 5],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    add_card(s, 64, 480, 736, 160, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 496, 680, 30, "样例输出演示（总时间复杂度 `O(n log n)`）", size=21, color=T.TONES["violet"]["text"], bold=True)
    add_array_strip(s, 92, 538, ["10^9", "-500", "20", "10^9", "20"], cell_w=108, cell_h=44, gap=10, tones=["pink", "sky", "amber", "pink", "amber"], size=18.5)
    add_text(s, 92, 594, 680, 32, "输出：**`3 1 2 3 2`**   |   用 `b[id]` 可随时还原原值（如 `b[1] = -500`）！", size=18.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    _draw_code_right_stack(
        s, 824, 392,
        top_title="逐行要点解析", top_tone="mint",
        top_bullets=[
            "第 14–15 行：先 `sort` 再 `unique`。",
            "算长度 `m` 减 **`(b + 1)`**。",
            "查 1-indexed 排名减 **`b`**。",
        ],
        bot_title="0-indexed 写法对照", bot_tone="amber",
        bot_text=(
            "`sort(b, b + n);`\n"
            "`m = unique(b, b + n) - b;`\n"
            "`lower_bound(b, b+m, a[i]) - b;`\n"
            "得到的是 **`0 ~ m - 1`**。"
        ),
        top_h=248, y_start=152, gap=18, bot_h=222,
    )
    _ftr(s, 40)


# =====================================================================
# 模块 08：全景选型表、结构化避坑卡与总结（Slide 41–44）
# =====================================================================
def slide_41_panorama_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 全景选型表", "五大排序算法对比：考场到底用哪一个？")

    add_table(
        s, 64, 156, 1152, 376,
        headers=["算法", "平均 / 最坏时间", "额外空间", "稳定性", "考场定位"],
        rows=[
            ["冒泡 / 选择 / 插入", "`O(n^2)` / `O(n^2)`", "`O(1)`", "冒泡·插入稳定", "理解原理；`n ≤ 5000` 可用"],
            ["桶排序 / 计数排序", "`O(n + V)` / `O(n + V)`", "`O(V)`", "可做到稳定", "非负小值域（`V ≤ 10^6`）神器"],
            ["归并排序", "`O(n log n)` / `O(n log n)`", "`O(n)`", "**稳定**", "数逆序对 / 要求稳定排序"],
            ["快速排序（手写）", "`O(n log n)` / `O(n^2)`", "`O(log n)`", "不稳定", "面试常考、理解 Hoare 分治"],
            ["**`std::sort`**（STL）", "`O(n log n)` / **`O(n log n)`**", "`O(log n)`", "不稳定", "**99% 竞赛题默认直接用！**"],
        ],
        col_widths=[236, 260, 140, 178, 338],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=[None, None, "violet", None, "mint"],
    )

    add_callout(
        s, 64, 558, 1152, 78,
        "选型口诀：普通排序 **`std::sort`**；要稳定 **`stable_sort`**；数逆序对 **归并**；值域小 **桶排**；值域大 **先离散化**！",
        tone="sky", size=20,
    )
    _ftr(s, 41)


def slide_42_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单 (1/2)", "排序、`cmp` 与逆序对最常见的 3 个翻车点")

    _draw_pitfall_card(
        s, 152, "1", "`std::sort` 右端点漏加 1（漏排最后一个数）", "pink",
        "把闭区间习惯带入左闭右开",
        "`sort(a + 1, a + n);`",
        "`sort(a + 1, a + n + 1);`",
        "1-indexed 尾指针永远 `+ n + 1`",
    )
    _draw_pitfall_card(
        s, 322, "2", "`cmp` 写成 `<=` 或 `>=` 导致程序崩溃 RE", "pink",
        "违背严格弱序，相等时返回 `true`",
        "`return x.val <= y.val;`",
        "`return x.val < y.val;`",
        "cmp 只用 `<` / `>`，绝不带等号",
    )
    _draw_pitfall_card(
        s, 492, "3", "逆序对计数器 `ans` 开成 `int` 导致溢出 WA", "amber",
        "`n=5×10^5` 全倒序约 `1.25×10^{11}`",
        "`int ans = 0;`",
        "`typedef long long ll; ll ans = 0;`",
        "见“对数 / 总和”先算 `n^2 / 2`",
    )
    _ftr(s, 42)


def slide_43_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单 (2/2)", "快排边界与离散化最常见的 3 个翻车点")

    _draw_pitfall_card(
        s, 152, "4", "手写快排递归边界配错，遇 `[1, 2]` 死循环爆栈", "amber",
        "中点下取整却用 `i` 分区导致原地递归",
        "`qsort(l, i - 1); qsort(i, r);`",
        "`qsort(l, j); qsort(j + 1, r);`",
        "中点下取整，递归永远配 `j`",
    )
    _draw_pitfall_card(
        s, 322, "5", "离散化忘了先 `sort` 就直接调用 `unique`", "violet",
        "`unique` 只删除相邻重复元素",
        "`int m = unique(b+1, b+n+1)-(b+1);`",
        "先 `sort(b+1, b+n+1);` 再 `unique`",
        "sort -> unique -> lower_bound",
    )
    _draw_pitfall_card(
        s, 492, "6", "`unique` 求 `m` 与 `lower_bound` 减错基准地址", "sky",
        "混淆“元素个数”与“1-indexed 排名”",
        "`m = unique(...) - b;`（多算 1）",
        "长度减 **`(b + 1)`**，排名减 **`b`**",
        "1-indexed：长减 b+1，号减 b",
    )
    _ftr(s, 43)


def slide_44_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 总结与练习", "一页回顾第 5 讲 & 洛谷课后必刷题单")

    add_card(s, 64, 156, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 34, "本讲核心笔记", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 238, 504, 312, [
        "**朴素与桶排**：懂稳定性，小值域用 `O(n+V)`。",
        "**归并排序**：稳定 `O(n log n)`；`ans += mid-i+1`。",
        "**快速排序**：Hoare 双指针，中点配 `(l, j)`。",
        "**`std::sort` + `cmp`**：左闭右开，禁写 `<=`。",
        "**离散化**：`sort->unique->lower_bound` 压值域。",
    ], size=19, space_after=24, line_spacing=1.34)

    add_card(s, 656, 156, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 34, "洛谷课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 228, 504, 272,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1177", "【模板】排序", "快排 / 归并 / sort"],
            ["P1093", "奖学金", "结构体 + 多关键字 cmp"],
            ["P1908", "逆序对", "归并 + ll 防溢出"],
            ["P1059", "明明的随机数", "桶排或 sort + unique"],
            ["P1955", "程序自动分析", "离散化实战铺垫"],
        ],
        col_widths=[88, 174, 242],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 514, 504, 42, "下一讲预告（第 6 讲）：**递推、递归与快速幂**", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 592, 1152, 60, "至此完成模块一（第 1–5 讲）！模拟、字符串、位运算、高精、排序五大基石已全部通关。", tone="mint", size=19.5)
    _ftr(s, 44)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_why_sort,
        slide_04_stability,
        slide_05_bubble_trace,
        slide_06_select_trace,
        slide_07_insert_trace,
        slide_08_bubble_select_code,
        slide_09_insert_code,
        slide_10_naive_summary,
        slide_11_bucket_intuition,
        slide_12_bucket_code,
        slide_13_bucket_limits,
        slide_14_merge_tree,
        slide_15_merge_anim1,
        slide_16_merge_anim2,
        slide_17_p1908_define,
        slide_18_p1908_formula,
        slide_19_p1908_code1,
        slide_20_p1908_code2,
        slide_21_p1908_code3,
        slide_22_qsort_intuition,
        slide_23_hoare_trace,
        slide_24_qsort_guards,
        slide_25_p1177_code1,
        slide_26_p1177_code2,
        slide_27_p1177_code3,
        slide_28_std_sort_range,
        slide_29_introsort,
        slide_30_strict_weak_order,
        slide_31_multi_key_cmp,
        slide_32_p1093_model,
        slide_33_p1093_code1,
        slide_34_p1093_code2,
        slide_35_disc_why,
        slide_36_disc_steps,
        slide_37_disc_hand_12,
        slide_38_disc_hand_3,
        slide_39_disc_code1,
        slide_40_disc_code2,
        slide_41_panorama_compare,
        slide_42_pitfalls_1,
        slide_43_pitfalls_2,
        slide_44_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
