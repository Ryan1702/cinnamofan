"""生成第 13 讲 PPTX：单调栈与单调队列（CinnamoFan 天空浅蓝白主题，34 页投影大字版）."""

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
    add_footer,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 34
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 13 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "13-单调栈与单调队列.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片分栏展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P5788_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 3000000",
    "using namespace std;",
    "int n, a[Maxn + 5], st[Maxn + 5], ans[Maxn + 5];",
    "void solve()",
    "{",
    "    int top = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        while (top > 0 && a[st[top]] < a[i])",
    "            ans[st[top--]] = i;",
    "        st[++top] = i;",
    "    }",
    "}",
    "int main()",
    "{",
    "    scanf(\"%d\", &n);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &a[i]);",
    "    solve();",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (i > 1)",
    "            printf(\" \");",
    "        printf(\"%d\", ans[i]);",
    "    }",
    "    printf(\"\\n\");",
    "    return 0;",
    "}",
]

HIST_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, h[Maxn + 5], st[Maxn + 5];",
    "int main()",
    "{",
    "    scanf(\"%d\", &n);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &h[i]);",
    "    h[n + 1] = 0;",
    "    int top = 0;",
    "    ll ans = 0;",
    "    for (int i = 1; i <= n + 1; i++)",
    "    {",
    "        while (top > 0 && h[st[top]] >= h[i])",
    "        {",
    "            int ht = h[st[top]];",
    "            top--;",
    "            int w = top > 0 ? i - st[top] - 1 : i - 1;",
    "            ans = max(ans, 1LL * ht * w);",
    "        }",
    "        st[++top] = i;",
    "    }",
    "    printf(\"%lld\\n\", ans);",
    "    return 0;",
    "}",
]

P1886_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, k, q[Maxn + 5];",
    "ll a[Maxn + 5];",
    "void solve(int flag)",
    "{",
    "    int hh = 1, tt = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        while (hh <= tt && q[hh] <= i - k)",
    "            hh++;",
    "        if (flag == 0)",
    "            while (hh <= tt && a[q[tt]] >= a[i])",
    "                tt--;",
    "        else",
    "            while (hh <= tt && a[q[tt]] <= a[i])",
    "                tt--;",
    "        q[++tt] = i;",
    "        if (i >= k)",
    "        {",
    "            if (i > k)",
    "                printf(\" \");",
    "            printf(\"%lld\", a[q[hh]]);",
    "        }",
    "    }",
    "    printf(\"\\n\");",
    "}",
    "int main()",
    "{",
    "    scanf(\"%d %d\", &n, &k);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%lld\", &a[i]);",
    "    solve(0);",
    "    solve(1);",
    "    return 0;",
    "}",
]


def _add_pitfall_card(s, x, y, w, num, title, tone, cause, wrong, right, check):
    """结构化 4 段避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(s, x, y, w, 502, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
    add_badge_title_row(s, x + 18, y + 18, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22)

    bands = [
        ("触发原因", cause, "amber", 74, 98),
        ("错误写法", wrong, "pink", 184, 94),
        ("正确写法", right, "mint", 290, 94),
        ("自检口诀", check, "sky", 396, 90),
    ]
    for label, body, btone, dy, bh in bands:
        tn = T.TONES[btone]
        add_rect(s, x + 16, y + dy, w - 32, bh, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_text(s, x + 28, y + dy + 8, w - 56, 22, label, size=16.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, x + 28, y + dy + 32, w - 56, bh - 38, body, size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.26, code_color=tn["text"])


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


# =====================================================================
# Slide 01: 封面
# =====================================================================
def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(94), height=T.px(94))
    add_chip(s, 180, 110, 276, 40, "CinnamoFan · 第 13 讲", tone="sky", size=17.5)

    add_text(s, 72, 200, 620, 152, "单调栈与\n单调队列", size=58, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 600, 38, "Monotonic Stack & Queue", size=22, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 448, 620, 74, "主动淘汰“永远不会成为答案”的元素，\n把最近界与滑动窗口最值压到 **`O(n)`**！", size=21.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_chip(s, 72, 548, 178, 44, "最近更大/更小", tone="sky", size=17)
    add_chip(s, 266, 548, 176, 44, "滑动窗口最值", tone="mint", size=17)
    add_chip(s, 458, 548, 182, 44, "摊还 O(n) 证明", tone="violet", size=17)

    add_text(s, 72, 642, 620, 32, "C++ 算法零基础课程  ·  Wu Youfan (Ryan1702)", size=17, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 726, 122, 490, 492, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 754, 152, 434, 34, "本讲两大核心模型预览", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 754, 198, 434, 30, "滑窗 `k = 3`：队头判过期，队尾判压制", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_array_strip(
        s, 0, 276, ["1", "3", "-1", "-3", "5", "3"],
        cell_w=62, cell_h=54, gap=8,
        indices=["", "", "hh", "tt", "", ""],
        tones=["slate", "slate", "mint", "sky", "white", "white"],
        size=20, index_size=16, center_in=(726, 490),
    )
    add_text(s, 754, 350, 434, 34, "每个下标最多进 1 次、出 1 次", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_rect(s, 760, 404, 422, 118, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.4, radius=14)
    add_text(s, 778, 416, 386, 94, "单调栈：只动栈顶 `top`，找最近界\n单调队列：队头 `hh++` 过期\n队尾 `tt--` 压制淘汰", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34)

    add_chip(s, 762, 548, 418, 44, "洛谷 P5788 · LC 84 · 洛谷 P1886", tone="amber", size=17.5)


# =====================================================================
# Slide 02: 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "单调栈与 4 种变体", "看穿“被挡住永不出头”的规律，\n打通左/右 × 更小/更大全部写法。", "sky", 64, 154),
        ("02", "存下标与摊还 O(n) 证明", "牢记为什么栈/队列必须存下标，\n用记账法证明双重循环仍是线性。", "violet", 656, 154),
        ("03", "直方图与贡献法视野", "掌握最大矩形面积（LC 84）代码，\n建立子数组贡献去重的基本直觉。", "amber", 64, 344),
        ("04", "单调队列与滑动窗口", "分清队头过期与队尾压制两大动作，\n手推并 AC 洛谷 P5788 与 P1886。", "mint", 656, 344),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 168, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 508, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 76, 456, 74, desc, size=20, color=T.TEXT_SUB, line_spacing=1.36)

    add_callout(s, 64, 548, 1152, 86, "衔接第 11 讲：普通栈和队列加上**单调性约束**，\n就能把许多看似 `O(n^{2})`、`O(nk)` 的最值查询压成 **`O(n)`**！", tone="sky", size=21)
    _ftr(s, 2)


# =====================================================================
# Slide 03: 单调栈直觉-问题引入
# =====================================================================
def slide_03_ms_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单调栈直觉", "什么是“最近更大元素”？—— 排队看前方")

    add_card(s, 64, 152, 560, 232, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 174, 504, 32, "暴力做法：每个人都向右扫一遍", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 218, 504, 150, [
        "给定 `a[1..n]`，求右侧首个大于 `a[i]` 的下标。",
        "外层 `i`、内层 `j = i+1..n` 逐个比。",
        "时间 **`O(n^{2})`**，`n = 3 × 10^{6}` 直接超时！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 152, 560, 232, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 32, "单调栈：矮的遇高的，当场记账退场", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 218, 504, 150, [
        "还没找到答案的下标，留在栈 `st` 里等。",
        "新来 `a[i]`：栈顶只要比它矮，答案就是 `i`。",
        "记录后立刻 `top--`，不再参加后续比较！",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 64, 408, 1152, 240, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 424, 620, 32, "示例 `[1, 4, 2, 3, 5]`：谁被谁弹走？", size=22, color=T.PRIMARY_DARK, bold=True)

    base_y = 594
    add_line(s, 108, base_y, 706, base_y, color=T.TEXT_MUTED, width_px=1.8)
    bars = [
        ("1", 34, "slate", "被4弹"),
        ("4", 94, "sky", "被5弹"),
        ("2", 52, "mint", "被3弹"),
        ("3", 74, "amber", "被5弹"),
        ("5", 116, "pink", "留栈=0"),
    ]
    for idx, (val, bh, tone, note) in enumerate(bars):
        bx = 138 + idx * 112
        tn = T.TONES[tone]
        add_rect(s, bx, base_y - bh, 64, bh, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=6)
        add_text(s, bx, base_y - bh + 2, 64, min(bh, 30), val, size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, bx - 16, base_y + 8, 96, 26, note, size=16.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_rect(s, 742, 444, 444, 174, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=14)
    add_text(s, 764, 464, 400, 134, "单调不变量（底 → 顶）：\n每次弹走比 `a[i]` 小的元素后，\n栈内数值永远非严格递减：\n**`a[st[1]] ≥ ... ≥ a[st[top]]`**", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4)
    _ftr(s, 3)


# =====================================================================
# Slide 04: 单调栈直觉-核心不变量
# =====================================================================
def slide_04_ms_dominance(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单调栈直觉", "为什么“被更高挡住”就永不出头？")

    add_card(s, 64, 152, 636, 336, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 176, 576, 32, "挡住示意：右侧的人只看得见“近且高”", size=23, color=T.PRIMARY_DARK, bold=True)

    # 先画基准线和视线箭头，再画柱子
    base_y = 428
    add_line(s, 102, base_y, 654, base_y, color=T.TEXT_MUTED, width_px=1.8)
    add_arrow(s, 540, 294, 420, 294, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_text(s, 412, 258, 140, 30, "向左看被挡!", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    pillars = [
        ("j:3", 78, "slate", "被挡住"),
        ("i:8", 162, "sky", "更高更近"),
        ("k:5", 112, "mint", "右侧来者"),
    ]
    for idx, (lbl, bh, tone, note) in enumerate(pillars):
        px = 160 + idx * 174
        tn = T.TONES[tone]
        add_rect(s, px, base_y - bh, 82, bh, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=8)
        add_text(s, px, base_y - bh + 8, 82, 32, lbl, size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, px - 18, base_y + 10, 118, 28, note, size=17, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 728, 152, 488, 336, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 758, 176, 428, 32, "淘汰逻辑（只要两条同时成立）", size=23, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 758, 224, 428, 240, [
        "**更远**：下标 `j < i`，离未来的 `k` 更远。",
        "**更矮**：值 `a[j] ≤ a[i]`，实力不如 `i`。",
        "只要 `i` 还在，未来的 `k` 往左找更大值时，一定会先撞上 **`i`**！",
        "所以 `j` **永久失去资格**，放心弹栈！",
    ], size=20, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_callout(s, 64, 520, 1152, 114, "双向通用法则：无论是**向左找**还是**向右找**，\n一旦某元素同时“位置更劣”且“数值更劣”，它就**永远不会再成为答案**！", tone="mint", size=21)
    _ftr(s, 4)


# =====================================================================
# Slide 05: 单调栈模板与存下标
# =====================================================================
def slide_05_ms_template(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心模板", "单调栈模板：为什么必须存下标？")

    add_code_box(
        s, 64, 154, 676,
        [
            "int st[Maxn + 5], top = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    while (top > 0 && a[st[top]] < a[i])",
            "    {",
            "        ans[st[top]] = i;",
            "        top--;",
            "    }",
            "    st[++top] = i; // 存下标，绝不存 a[i]",
            "}",
            "// 栈中剩余下标无更大值，ans 保持 0",
        ],
        title="mono_stack.cpp", hl_lines=[4, 6, 9],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=14, title_size=15.5,
    )

    add_card(s, 768, 154, 448, 224, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 796, 176, 392, 32, "铁律：栈和队列一律存下标！", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 796, 220, 392, 148, [
        "有下标就能查值：`a[st[top]]`。",
        "只存值就丢了位置，填不了 `ans[pos]`。",
        "也算不出宽度 `R - L - 1` 与滑窗过期！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 768, 400, 448, 240, tone="sky", radius=16)
    add_text(s, 794, 418, 396, 30, "栈内状态（底 → 顶非严格递减）", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_arrow(s, 1084, 616, 1084, 472, color=T.PRIMARY, width_px=2.6)
    add_text(s, 1100, 472, 104, 140, "越靠顶\n值越小\n\n`top` 在\n最上方", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    slots = [("st[1] = 2", "a = 4", "sky"), ("st[2] = 4", "a = 3", "mint"), ("st[3] = 6", "a = 2", "amber")]
    for idx, (lbl, val, tone) in enumerate(slots):
        sy = 576 - idx * 54
        tn = T.TONES[tone]
        add_rect(s, 794, sy, 266, 44, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=9)
        add_text(s, 804, sy, 246, 44, f"{lbl}  →  {val}", size=18, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_callout(s, 64, 560, 676, 80, "核心动作只有两步：**先弹掉被击败的栈顶，再把 `i` 压入栈**！", tone="amber", size=20)
    _ftr(s, 5)


# =====================================================================
# Slide 06: 4 种单调栈变体总表
# =====================================================================
def slide_06_four_variants(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 一通百通", "4 种单调栈变体总表（左/右 × 更小/更大）")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["要找的目标", "查答案时机", "`while` 弹栈条件", "栈内单调性", "代表题"],
        rows=[
            ["右侧首个**更大** (`>`)", "弹栈时填 `ans[st[top]]=i`", "`a[st[top]] < a[i]`", "非严格递减 (`≥`)", "P5788"],
            ["右侧首个**更小** (`<`)", "弹栈时填 `ans[st[top]]=i`", "`a[st[top]] > a[i]`", "非严格递增 (`≤`)", "商品折扣"],
            ["左侧首个**更大** (`>`)", "弹完取新栈顶 `st[top]`", "`a[st[top]] <= a[i]`", "严格递减 (`>`)", "发射站"],
            ["左侧首个**更小** (`<`)", "弹完取新栈顶 `st[top]`", "`a[st[top]] >= a[i]`", "严格递增 (`<`)", "LC 84"],
        ],
        col_widths=[274, 294, 244, 210, 130],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", None],
    )

    add_callout(s, 64, 534, 1152, 106, "记忆口诀：**找谁就维护反方向单调**！找更大维护**递减栈**，找更小维护**递增栈**；\n查左边看**弹完的新栈顶**，查右边在**被弹出那一刻**记账！", tone="violet", size=20.5)
    _ftr(s, 6)


# =====================================================================
# Slide 07: 查左边 vs 查右边 & 严格 vs 非严格
# =====================================================================
def slide_07_left_right_tips(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 一通百通", "查左边 vs 查右边，以及 `<` 与 `<=` 怎么选？")

    add_card(s, 64, 152, 560, 260, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 504, 32, "正序 1 → n 找“左侧第一个更小”", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 220, 504, 176, [
        "弹栈：`while (top && a[st[top]] >= a[i]) top--;`",
        "弹完后：栈非空则 **`L[i] = st[top]`**，否则 `0`。",
        "为什么用 `>=`？相等元素不满足“严格更小”，必须一起弹走！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 656, 152, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 32, "正序 1 → n 找“右侧第一个更大”", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 220, 504, 176, [
        "弹栈：`while (top && a[st[top]] < a[i])`",
        "被弹出者找到答案：**`ans[st[top]] = i`**。",
        "为什么用 `<`？遇到相等的值不算严格更大，不能弹出！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_table(
        s, 64, 438, 1152, 198,
        headers=["常见写法", "遇到 `[2, 2]` 时怎么处理？", "适用场景"],
        rows=[
            ["**严格**（`<` / `>`）", "第二个 `2` **不弹**第一个 `2`", "右侧首个严格更大（P5788）"],
            ["**非严格**（`<=` / `>=`）", "第二个 `2` **弹掉**第一个 `2`", "左侧首个严格更小（LC 84）"],
        ],
        col_widths=[280, 412, 460],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["amber", "violet"],
    )
    _ftr(s, 7)


# =====================================================================
# Slide 08: 摊还 O(n) 严格证明-记账法
# =====================================================================
def slide_08_amortized_proof(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 复杂度证明", "摊还 O(n) 证明：for 套 while 为何是线性？")

    add_arrow(s, 404, 268, 460, 268, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 800, 268, 856, 268, color=T.TONES["mint"]["strong"], width_px=3.0)

    steps = [
        ("入栈总次数", "= n", "每个下标 `1..n` 只在循环末尾\n执行 1 次 **`st[++top] = i`**", "sky", 64),
        ("出栈总次数", "≤ n", "只有已在栈内的下标能被弹；\n弹出后**永久离开**不回头", "mint", 460),
        ("总操作次数", "≤ 2n", "内层 `while` 每转一圈就弹 1 个，\n均摊每个元素 **`O(1)`**", "violet", 856),
    ]
    for title, big, desc, tone, x in steps:
        tn = T.TONES[tone]
        add_card(s, x, 156, 340, 232, tone="white", radius=16, accent_top=tn["strong"])
        add_text(s, x + 16, 178, 308, 30, title, size=21, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
        add_text(s, x + 16, 218, 308, 66, big, size=46, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, x + 16, 294, 308, 76, desc, size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 64, 422, 1152, 218, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 444, 1092, 34, "势能 / 存钱罐严格论证（Amortized Analysis）", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 490, 1092, 134, [
        "定义势能 `P` = 当前栈中元素个数（初始 `P_{0} = 0`，始终 **`P_{i} ≥ 0`**）。",
        "每步压入 1 个元素：存 1 枚金币（`+1`）；每弹出 1 个元素：花掉 1 枚金币（`-1`）。",
        "总弹出次数 = `n - P_{n} ≤ n`，所以 **`Σ`（内层 `while` 执行次数）`≤ n`**，总时间严格 **`O(n)`**！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    _ftr(s, 8)


# =====================================================================
# Slide 09: 摊还 O(n) 最坏演示
# =====================================================================
def slide_09_amortized_demo(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 复杂度证明", "单步暴弹也怕不了：最坏样例 `[9, 8, 7, 6, 10]`")

    add_card(s, 64, 152, 540, 354, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 484, 30, "单步弹出数：前面全攒着，最后一次花", size=21.5, color=T.PRIMARY_DARK, bold=True)
    base_y = 412
    add_line(s, 96, base_y, 568, base_y, color=T.TEXT_MUTED, width_px=1.8)
    bars = [
        ("i=1", 9, "弹0", 24, "sky"),
        ("i=2", 8, "弹0", 24, "sky"),
        ("i=3", 7, "弹0", 24, "sky"),
        ("i=4", 6, "弹0", 24, "sky"),
        ("i=5", 10, "弹4!", 136, "pink"),
    ]
    for idx, (ilbl, _, note, bh, tone) in enumerate(bars):
        bx = 114 + idx * 88
        tn = T.TONES[tone]
        add_rect(s, bx, base_y - bh, 58, bh, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=6)
        add_text(s, bx - 10, base_y - bh - 30, 78, 26, note, size=17, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, bx - 10, base_y + 8, 78, 26, ilbl, size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_text(s, 92, 462, 484, 30, "累计：入栈 5 次 + 出栈 4 次 = **`9 ≤ 2n`**", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_table(
        s, 632, 152, 584, 354,
        headers=["`i`", "`a[i]`", "入栈", "本步弹栈", "栈长 `top`"],
        rows=[
            ["1", "9", "+1", "0", "1"],
            ["2", "8", "+1", "0", "2"],
            ["3", "7", "+1", "0", "3"],
            ["4", "6", "+1", "0", "4"],
            ["5", "10", "+1", "**4**", "1"],
        ],
        col_widths=[74, 96, 98, 156, 160],
        header_size=19, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "pink"],
    )

    add_callout(s, 64, 538, 1152, 98, "千万别用“单步最多 `O(n)` × 共 `n` 步 = `O(n^{2})`”去吓唬自己！\n**单步高昂是因为前面全免费** —— 总操作数永远被 **`2n`** 死死封顶！", tone="mint", size=21)
    _ftr(s, 9)


# =====================================================================
# Slide 10: P5788 题目转化
# =====================================================================
def slide_10_p5788_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 P5788", "洛谷 P5788：【模板】单调栈")

    add_card(s, 64, 154, 620, 240, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 560, 32, "题目要求与数据规模", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 94, 224, 560, 156, [
        "给出 `n` 个正整数 `a[1..n]`（`1 ≤ n ≤ 3 × 10^{6}`）。",
        "求每个 `i` **之后首个严格大于 `a[i]`** 的下标 `f(i)`。",
        "右侧不存在更大元素时，规定 `f(i) = 0`。",
    ], size=20, space_after=12)

    add_card(s, 712, 154, 504, 240, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 742, 178, 444, 32, "大规模卡常与内存估算", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 742, 224, 444, 156, [
        "读入和输出各 300 万个整数，必须用 `scanf/printf`。",
        "`a, st, ans` 各约 12 MB，总计约 **36 MB**。",
        "务必开在**全局区**，严禁开在 `main` 里爆栈！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 64, 422, 1152, 218, tone="sky", radius=16)
    add_text(s, 94, 442, 1092, 32, "官方样例：`n = 5`  |  输入 `1 4 2 3 5`  →  输出 **`2 5 4 5 0`**", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_array_strip(
        s, 0, 514, ["1", "4", "2", "3", "5"],
        cell_w=120, cell_h=54, gap=28,
        indices=["i=1 → 2", "i=2 → 5", "i=3 → 4", "i=4 → 5", "i=5 → 0"],
        tones=["white", "sky", "mint", "amber", "pink"],
        size=24, index_size=17, center_in=(64, 1152),
    )
    add_text(s, 94, 586, 1092, 32, "易错提醒：相同的值不算“大于”！`[2, 2, 3]` 的答案是 **`3 3 0`**", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    _ftr(s, 10)


# =====================================================================
# Slide 11: P5788 完整手推 (1/2)
# =====================================================================
def slide_11_p5788_trace1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 手推", "P5788 手推 (1/2)：i = 1 到 3 追踪")

    cards = [
        ("1", "i = 1, a[1] = 1", "slate", [
            "栈空，无元素可比",
            "直接压入下标 **`1`**",
            "栈 `st = [1]`",
            "值 `[1]`",
        ], 64),
        ("2", "i = 2, a[2] = 4", "sky", [
            "`a[1]=1 < 4` → 弹出 `1`",
            "记账 **`ans[1] = 2`**",
            "栈空停止，压入 `2`",
            "栈 `st = [2]`（值 `[4]`）",
        ], 460),
        ("3", "i = 3, a[3] = 2", "mint", [
            "`a[2]=4 < 2` 不成立",
            "直接停止，不弹栈",
            "压入下标 `3`",
            "栈 `[2, 3]`（值 `[4, 2]`）",
        ], 856),
    ]
    for num, title, tone, items, x in cards:
        tn = T.TONES[tone]
        add_card(s, x, 160, 360, 336, tone="white", radius=16, accent_top=tn["strong"])
        add_badge_title_row(s, x + 22, 184, 316, num, title, tone=tone, r=18, num_size=16.5, title_size=22)
        add_bullets(s, x + 24, 244, 312, 224, items, size=19.5, bullet_color=tn["strong"], space_after=14)

    add_arrow(s, 424, 328, 460, 328, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 820, 328, 856, 328, color=T.TONES["mint"]["strong"], width_px=2.8)

    add_callout(s, 64, 530, 1152, 108, "到 `i = 3` 结束：栈里存着下标 `[2, 3]`，对应数值 **`[4, 2]`** 保持**非严格递减**！\n已锁定答案：`ans[1] = 2`；下标 `2` 和 `3` 还在等右侧更高的数。", tone="sky", size=20.5)
    _ftr(s, 11)


# =====================================================================
# Slide 12: P5788 完整手推 (2/2)
# =====================================================================
def slide_12_p5788_trace2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 手推", "P5788 手推 (2/2)：i = 4 到 5 与汇总")

    add_table(
        s, 64, 158, 1152, 340,
        headers=["`i`", "`a[i]`", "比较与弹栈过程", "记下答案", "操作后 `st`（值）"],
        rows=[
            ["1~3", "—", "（承接上页）", "`ans[1]=2`", "`[2, 3]` (`[4, 2]`)"],
            ["4", "`3`", "`a[3]=2 < 3` 弹 `3`；`4 < 3` 停", "**`ans[3]=4`**", "`[2, 4]` (`[4, 3]`)"],
            ["5", "`5`", "先弹 `4` (`3<5`)，再弹 `2` (`4<5`)", "**`ans[4]=5, ans[2]=5`**", "`[5]` (`[5]`)"],
            ["结束", "—", "栈内仅剩下标 `5`", "`ans[5]=0`", "`[5]` (`[5]`)"],
        ],
        col_widths=[90, 96, 404, 282, 280],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "amber", "pink"],
    )

    add_callout(s, 64, 530, 1152, 108, "最终答案汇总：`ans[1..5]` = **`2 5 4 5 0`**（与样例完全一致）！\n注意第 5 步连弹两次：因为栈内是递减的，新来的 `5` 把比它矮的全部清算！", tone="mint", size=20.5)
    _ftr(s, 12)


# =====================================================================
# Slide 13: P5788 完整代码 (1/2)
# =====================================================================
def slide_13_p5788_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 代码", "P5788 完整代码 (1/2)：全局数组与单调栈")

    add_code_box(
        s, 64, 152, 720, P5788_CODE[:14],
        title="p5788_part1.cpp (1/2)", hl_lines=[4, 10, 11, 12],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=14, title_size=15.5,
    )

    add_card(s, 812, 152, 404, 224, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 838, 174, 352, 32, "为什么写 `<` 不写 `<=`？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 838, 218, 352, 134, "题目要求“**严格大于** `a[i]`”。\n若错写成 `<=`，遇到 `[2, 2]`\n会误把第二个 `2` 当成答案！", size=19.5, color=T.TEXT, line_spacing=1.36)

    add_card(s, 812, 396, 404, 226, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 838, 418, 352, 32, "拆解 `ans[st[top--]] = i;`", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 838, 462, 352, 136, "它等价于两句话：\n1. **`ans[st[top]] = i;`**\n2. **`top--;`**（后自减）", size=19.5, color=T.TEXT, line_spacing=1.38)
    _ftr(s, 13)


# =====================================================================
# Slide 14: P5788 完整代码 (2/2)
# =====================================================================
def slide_14_p5788_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 代码", "P5788 完整代码 (2/2)：读入与规范输出")

    add_code_box(
        s, 64, 152, 720, P5788_CODE[14:],
        title="p5788_part2.cpp (2/2)", hl_lines=[3, 6, 10, 11],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=14, title_size=15.5, start_ln=15,
    )

    add_card(s, 812, 152, 404, 236, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 838, 174, 352, 32, "剩余元素无需手动赋 0", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 838, 218, 352, 140, "`ans[]` 开在全局区，默认全 `0`。\n结束后仍在栈里的下标，\n天然保持为 **`0`**！", size=19.5, color=T.TEXT, line_spacing=1.38)

    add_card(s, 812, 408, 404, 242, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 838, 430, 352, 32, "格式控制与时空复杂度", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 838, 474, 352, 146, [
        "`if (i > 1)` 防行末多余空格。",
        "时间：**`O(n)`**（最多 `2n` 次）。",
        "空间：**`O(n)`**（约 36 MB）。",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)
    _ftr(s, 14)


# =====================================================================
# Slide 15: 拓展 1 直方图最大矩形直觉
# =====================================================================
def slide_15_hist_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 经典拓展", "直方图最大矩形（LC 84）：每根柱子能撑多宽？")

    add_card(s, 64, 152, 668, 358, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 174, 608, 30, "示例 `[2, 1, 5, 6, 2, 3]`：以 `h[3] = 5` 为高向右扩展", size=21, color=T.PRIMARY_DARK, bold=True)

    # 先画基准线和矩形框背景，再画柱子
    base_y = 450
    add_line(s, 102, base_y, 690, base_y, color=T.TEXT_MUTED, width_px=1.8)
    # 高亮 5x2 的最大矩形（柱子 3 和 4，左右对称留 4px）
    add_rect(s, 302, base_y - 160, 164, 160, fill="#DBEAFE", border=T.PRIMARY_DARK, border_w=2.4, radius=4)

    hs = [2, 1, 5, 6, 2, 3]
    tones = ["slate", "pink", "sky", "sky", "pink", "slate"]
    tags = ["", "L[3]=2", "i=3", "可并入", "R[3]=5", ""]
    for idx, (hv, tn_k, tg) in enumerate(zip(hs, tones, tags)):
        bx = 122 + idx * 92
        bh = hv * 32
        tn = T.TONES[tn_k]
        add_rect(s, bx, base_y - bh, 64, bh, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=5)
        add_text(s, bx, base_y - bh + 4, 64, min(bh, 28), str(hv), size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        if tg:
            add_text(s, bx - 14, base_y + 10, 92, 26, tg, size=16.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 760, 152, 456, 358, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 788, 176, 400, 32, "转化为“两侧首个更矮柱子”", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 788, 224, 400, 264, [
        "枚举每根柱子 `i` 作为矩形的**最低高度**。",
        "向左停在首个更矮 **`L[i]`**（无则 `0`）。",
        "向右停在首个更矮 **`R[i]`**（无则 `n+1`）。",
        "可撑开的宽度是 **`R[i] - L[i] - 1`**。",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=14)

    add_callout(s, 64, 538, 1152, 98, "面积公式：**`area(i) = h[i] × (R[i] - L[i] - 1)`**！\n图例中 `i = 3`：`h = 5, L = 2, R = 5` → 宽 `5 - 2 - 1 = 2` → 面积 **`5 × 2 = 10`**（最优）！", tone="sky", size=20.5)
    _ftr(s, 15)


# =====================================================================
# Slide 16: 直方图单遍哨兵法思路
# =====================================================================
def slide_16_hist_sentinel(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 经典拓展", "只扫一遍 + 哨兵 `h[n+1] = 0` 的妙招")

    add_table(
        s, 64, 156, 1152, 344,
        headers=["`i`", "`h[i]`", "触发弹栈时结算的柱子", "新栈顶 `L`", "宽 `w` & 面积"],
        rows=[
            ["2", "1", "弹 `1` (`ht=2`)，栈变空", "`0`", "`w=2-1=1`, area=`2`"],
            ["5", "2", "弹 `4` (`ht=6`)，新栈顶 `3`", "`3`", "`w=5-3-1=1`, area=`6`"],
            ["5", "2", "弹 `3` (`ht=5`)，新栈顶 `2`", "`2`", "`w=5-2-1=2`, area=**`10`**"],
            ["7 (哨兵)", "0", "依次弹 `6, 5, 2` 全部结清", "`5, 2, 0`", "面积 `3, 8, 6`"],
        ],
        col_widths=[126, 98, 376, 166, 386],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", "amber"],
    )

    add_callout(s, 64, 532, 1152, 106, "维护**严格递增栈**时，一旦 `h[st[top]] >= h[i]` 弹出某柱 `ht`：\n它的**右边界就是 `i`**，**左边界就是弹出后的新栈顶 `st[top]`**！加 `h[n+1] = 0` 确保全部弹完！", tone="violet", size=20)
    _ftr(s, 16)


# =====================================================================
# Slide 17: 直方图最大矩形代码 (1/2)
# =====================================================================
def slide_17_hist_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 拓展代码", "直方图最大矩形代码 (1/2)：读入与哨兵")

    add_code_box(
        s, 64, 152, 720, HIST_CODE[:13],
        title="hist_part1.cpp (1/2)", hl_lines=[4, 11, 13],
        size_px=18.2, line_h_px=29.5, head_h=36, pad_y=14, title_size=15.5,
    )

    add_card(s, 812, 152, 404, 218, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 838, 174, 352, 32, "为什么 `ans` 开 `long long`？", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 838, 218, 352, 130, "若 `n = 10^{5}`、`h[i] = 10^{9}`，\n最大面积可达 **`10^{14}`**，\n`int` 会直接溢出 WA！", size=19.5, color=T.TEXT, line_spacing=1.36)

    add_card(s, 812, 382, 404, 218, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 838, 404, 352, 32, "哨兵 `h[n + 1] = 0` 的作用", size=22, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 838, 448, 352, 134, "柱高均非负，末尾放 `0` 即可迫使\n**所有剩余柱子**全部弹栈结算，\n省掉循环后的补算代码！", size=19.2, color=T.TEXT, line_spacing=1.34)
    _ftr(s, 17)


# =====================================================================
# Slide 18: 直方图最大矩形代码 (2/2)
# =====================================================================
def slide_18_hist_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 拓展代码", "直方图最大矩形代码 (2/2)：弹栈算面积")

    add_code_box(
        s, 64, 152, 720, HIST_CODE[13:],
        title="hist_part2.cpp (2/2)", hl_lines=[3, 7, 8, 10],
        size_px=17.8, line_h_px=28.5, head_h=36, pad_y=12, title_size=15.5, start_ln=14,
    )

    add_card(s, 812, 152, 404, 222, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 838, 174, 352, 32, "宽度公式的两种情况", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 838, 218, 352, 140, [
        "弹完栈非空：`i - st[top] - 1`。",
        "弹完栈变空：左界为 `0`，宽 **`i - 1`**。",
        "算面积务必写 `1LL * ht * w` 防溢出！",
    ], size=19.2, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 812, 394, 404, 222, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 838, 416, 352, 32, "等高柱子会被算错吗？", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 838, 460, 352, 134, "不会！虽然前一根等高柱会提前被弹，但**最右边那根等高柱**最后结算时，一定能撑到完整总宽度！", size=19.2, color=T.TEXT, line_spacing=1.34)
    _ftr(s, 18)


# =====================================================================
# Slide 19: 拓展 2 贡献法直觉
# =====================================================================
def slide_19_contribution(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 进阶视野", "贡献法求和：每个元素能当几次最小值？")

    add_card(s, 64, 154, 560, 272, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 176, 500, 32, "从“枚举区间”反转成“算贡献”", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 218, 500, 192, [
        "问题：求所有子数组最小值之和。",
        "求每个 `a[i]` 的左侧界 `L[i]`、右侧界 `R[i]`。",
        "左选 `(i - L[i])` 种，右选 `(R[i] - i)` 种。",
        "贡献：`a[i] × (i - L[i]) × (R[i] - i)`。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 656, 154, 560, 272, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 686, 176, 500, 32, "去重铁律：一侧严格，一侧非严格！", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 686, 218, 500, 192, [
        "若数组有重复值 `[2, 2]`，两侧都用 `<` 会**重复算两次** `[2, 2]`！",
        "两侧都用 `<=` 又会**漏算** `[2, 2]`！",
        "标准解法：左侧找 **`<`**（严格），右侧找 **`<=`**（非严格）。",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_callout(s, 64, 456, 1152, 176, "看 `[2, 2]` 的归属（下标 1 和 2）：\n• `i = 1`（`L[1] = 0, R[1] = 2`）：只负责子数组 **`[2]`**（`[1..1]`）\n• `i = 2`（`L[2] = 0, R[2] = 3`）：负责 **`[2]`**（`[2..2]`）与 **`[2, 2]`**（`[1..2]`）→ 不重不漏！", tone="violet", size=19.8, align=PP_ALIGN.LEFT)
    _ftr(s, 19)


# =====================================================================
# Slide 20: 单调队列直觉
# =====================================================================
def slide_20_mq_intuition(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 单调队列直觉", "滑动窗口最值：淘汰“又老又弱”的人")

    add_card(s, 64, 154, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 178, 500, 32, "只用一个 `minVal` 变量为何不行？", size=23, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 224, 500, 166, [
        "窗口 `[i - k + 1, i]` 滑动时，旧元素从左端掉出。",
        "若掉出去的恰好是 `minVal`，你不知道**第二小是谁**！",
        "重新扫窗口？每步 `O(k)`，总体 **`O(nk)`** 超时！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 154, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 178, 500, 32, "黄金法则：比我老还比我弱，直接出局", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 224, 500, 166, [
        "求**窗口最小值**，新来一个更小的 `a[i]`。",
        "队列里下标 `< i` 且值 **`≥ a[i]`** 的元素……",
        "现在和未来都不再是最小！**从队尾永久踢出！**",
    ], size=19.8, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 452, 1152, 180, "单调队列 = **双端都能出队的候选人名单**（存下标！）\n• **队头 `hh`**：负责**过期淘汰** — 滑出窗口 `[i - k + 1, i]` 就踢走；查最值直接取 `a[q[hh]]`！\n• **队尾 `tt`**：负责**实力压制** — 被新来的 `a[i]` 比下去的弱者当场踢走！", tone="sky", size=20.2, align=PP_ALIGN.LEFT)
    _ftr(s, 20)


# =====================================================================
# Slide 21: 双端队列两大动作可视化
# =====================================================================
def slide_21_mq_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 单调队列直觉", "两大核心动作：队头过期 vs 队尾压制")

    add_card(s, 64, 154, 1152, 232, tone="white", radius=18, accent_top=T.PRIMARY)
    # 先画左右箭头，再画数组strip与两侧标签
    add_arrow(s, 392, 274, 272, 274, color=T.TONES["pink"]["strong"], width_px=3.2)
    add_arrow(s, 888, 274, 1008, 274, color=T.TONES["mint"]["strong"], width_px=3.2)

    add_rect(s, 84, 206, 184, 136, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.8, radius=12)
    add_text(s, 92, 218, 168, 112, "**队头过期**\n`q[hh]<=i-k`\n`hh++`", size=18.0, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3)

    add_rect(s, 1012, 206, 184, 136, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=12)
    add_text(s, 1020, 218, 168, 112, "**队尾压制**\n`a[q[tt]]>=a[i]`\n`tt--`", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3)

    add_array_strip(
        s, 0, 248, ["q[hh]", "…", "…", "q[tt]"],
        cell_w=108, cell_h=56, gap=12,
        indices=["最老·最小", "递增", "递增", "最新·最大"],
        tones=["pink", "sky", "sky", "mint"],
        size=18.5, index_size=16, center_in=(392, 496),
    )

    add_card(s, 64, 418, 560, 216, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 440, 500, 32, "为什么过期条件是 `q[hh] <= i - k`？", size=22.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 486, 500, 132, [
        "当前窗口覆盖 **`[i - k + 1, i]`** 共 `k` 个下标。",
        "左边界是 `i - k + 1`，所以 `≤ i - k` 已经滑出！",
        "如 `k = 3, i = 7`：窗口 `[5..7]`，下标 `4` 过期。",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=8)

    add_card(s, 656, 418, 560, 216, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 686, 440, 500, 32, "空队列初值：`hh = 1, tt = 0`", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 686, 486, 500, 132, [
        "队列有效区间是闭区间 **`[hh, tt]`**。",
        "`hh > tt` 代表空队；非空条件永远写 **`hh <= tt`**。",
        "首次入队 `q[++tt] = 1` 后变为 `[1, 1]`！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=8)
    _ftr(s, 21)


# =====================================================================
# Slide 22: 单调队列标准模板
# =====================================================================
def slide_22_mq_template(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 单调队列模板", "单调递增队列标准写法（求窗口最小值）")

    add_code_box(
        s, 64, 152, 710,
        [
            "int hh = 1, tt = 0; // 空队列 hh > tt",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    while (hh <= tt && q[hh] <= i - k)",
            "        hh++;              // 1. 队头过期",
            "    while (hh <= tt && a[q[tt]] >= a[i])",
            "        tt--;              // 2. 队尾压制",
            "    q[++tt] = i;           // 3. 下标入队",
            "    if (i >= k)            // 4. 窗口已满",
            "        ans[i] = a[q[hh]];",
            "}",
        ],
        title="mono_queue_min.cpp", hl_lines=[4, 6, 8, 10],
        size_px=18.0, line_h_px=29.5, head_h=36, pad_y=14, title_size=15.5,
    )

    add_card(s, 802, 152, 414, 232, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 828, 174, 362, 32, "求最大值只需改一个符号！", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 828, 214, 362, 158, [
        "最小（递增）：`a[q[tt]] >= a[i]`",
        "最大（递减）：`a[q[tt]] <= a[i]`",
        "其余过期、入队、输出完全相同！",
    ], size=18.8, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 802, 402, 414, 224, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 828, 422, 362, 32, "为什么 4 步顺序不能乱？", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 828, 464, 362, 148, [
        "先入队再弹尾，会把自己弹走！",
        "未满 `k` 也要入队，只跳过输出。",
        "每下标最多进出各 1 次 → `O(n)`。",
    ], size=18.8, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_callout(s, 64, 558, 710, 68, "写代码前默念：**先过期 → 再压制 → 后入队 → 满 `k` 查头**！", tone="sky", size=19.2)
    _ftr(s, 22)


# =====================================================================
# Slide 23: 单调栈 vs 单调队列对比
# =====================================================================
def slide_23_stack_vs_queue(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 本质对比", "单调栈 vs 单调队列：一表看清区别与共性")

    add_table(
        s, 64, 156, 1152, 344,
        headers=["对比维度", "单调栈 `st[1..top]`", "单调队列 `q[hh..tt]`"],
        rows=[
            ["操作端点", "仅**栈顶 `top`** 进出", "**队头 `hh`** 过期 + **队尾 `tt`** 压制"],
            ["窗口形态", "不固定，关心**最近**更大/更小界", "**固定长度 `k`**（左界递增）"],
            ["存什么？", "一律存**下标 `i`**", "一律存**下标 `i`**"],
            ["均摊时间", "最多进/出各 1 次 → **`O(n)`**", "最多进/出各 1 次 → **`O(n)`**"],
            ["代表题目", "P5788、LC 84、贡献法", "P1886、单调队列优化 DP"],
        ],
        col_widths=[188, 470, 494],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", None, "violet"],
    )

    add_callout(s, 64, 530, 1152, 108, "竞赛工程建议：**优先手写数组 `st[] / q[]` 而非 STL `deque`**！\n连续内存比 `deque` 快 2~5 倍，轻松通吃 `n ≤ 3 × 10^{6}`；记得数组开 **`Maxn + 5`** 且放全局区！", tone="amber", size=20)
    _ftr(s, 23)


# =====================================================================
# Slide 24: P1886 题目转化
# =====================================================================
def slide_24_p1886_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 P1886", "洛谷 P1886：滑动窗口 /【模板】单调队列")

    add_card(s, 64, 154, 620, 232, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 178, 560, 32, "题目要求（`1 ≤ k ≤ n ≤ 10^{6}`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 94, 222, 560, 152, [
        "给出序列 `a[1..n]`（含**负数**）与窗口宽度 `k`。",
        "窗口从左到右滑动，共 `n - k + 1` 个窗口。",
        "第 1 行输出各窗口**最小值**，第 2 行输出**最大值**。",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 712, 154, 504, 232, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 742, 178, 444, 32, "零出错写法：封装函数跑两遍", size=23, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 742, 222, 444, 152, [
        "第 1 遍 `solve(0)` 递增队列求最小值。",
        "第 2 遍 `solve(1)` 递减队列求最大值。",
        "每次进函数重置 **`hh = 1, tt = 0`**！",
    ], size=19.8, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 64, 412, 1152, 230, tone="sky", radius=16)
    add_text(s, 94, 430, 1092, 30, "官方样例：`n = 8, k = 3`  |  序列 `1 3 -1 -3 5 3 6 7`", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_array_strip(
        s, 0, 496, ["1", "3", "-1", "-3", "5", "3", "6", "7"],
        cell_w=92, cell_h=50, gap=16,
        indices=["1", "2", "3", "4", "5", "6", "7", "8"],
        tones=["sky", "sky", "sky", "white", "white", "white", "white", "white"],
        size=22, index_size=16, center_in=(64, 1152),
    )
    add_text(s, 94, 562, 1092, 66, "最小值输出：**`-1 -3 -3 -3 3 3`**\n最大值输出：**`3 3 5 5 6 7`**", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34)
    _ftr(s, 24)


# =====================================================================
# Slide 25: P1886 最小值追踪 (1/2)
# =====================================================================
def slide_25_p1886_trace1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 手推", "P1886 最小值追踪 (1/2)：i = 1 到 4")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["`i`", "`a[i]`", "窗口", "队头过期？", "队尾压制", "队列 `q` (下标:值)", "输出 min"],
        rows=[
            ["1", "`1`", "未满", "否", "—", "`[1:1]`", "—"],
            ["2", "`3`", "未满", "否", "`1<3` 停", "`[1:1, 2:3]`", "—"],
            ["3", "`-1`", "`[1..3]`", "否", "弹 `2, 1`", "`[3:-1]`", "**`-1`**"],
            ["4", "`-3`", "`[2..4]`", "否", "弹 `3`", "`[4:-3]`", "**`-3`**"],
        ],
        col_widths=[64, 86, 126, 146, 180, 386, 164],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, None, "mint", "mint"],
    )

    add_callout(s, 64, 534, 1152, 102, "看 **`i = 3`** 与 **`i = 4`**：`-1` 和 `-3` 依次到来，把前面又老又大的数**一扫而空**！\n队列里只留下当下最强的候选人。", tone="sky", size=20.5)
    _ftr(s, 25)


# =====================================================================
# Slide 26: P1886 最小值追踪 (2/2)
# =====================================================================
def slide_26_p1886_trace2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 手推", "P1886 最小值追踪 (2/2)：i = 5 到 8")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["`i`", "`a[i]`", "窗口", "队头过期？", "队尾压制", "队列 `q` (下标:值)", "输出 min"],
        rows=[
            ["5", "`5`", "`[3..5]`", "否 (`4>2`)", "`-3<5` 停", "`[4:-3, 5:5]`", "**`-3`**"],
            ["6", "`3`", "`[4..6]`", "否 (`4>3`)", "弹 `5`", "`[4:-3, 6:3]`", "**`-3`**"],
            ["7", "`6`", "`[5..7]`", "**踢 `4` (`4≤4`)**", "`3<6` 停", "`[6:3, 7:6]`", "**`3`**"],
            ["8", "`7`", "`[6..8]`", "否 (`6>5`)", "`6<7` 停", "`[6:3, 7:6, 8:7]`", "**`3`**"],
        ],
        col_widths=[64, 86, 126, 174, 170, 382, 150],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "amber", "mint"],
    )

    add_callout(s, 64, 534, 1152, 102, "最精彩的一步在 **`i = 7`**：`-3`（下标 `4`）终于过期被踢走，**排第二的 `3`（下标 `6`）顺位接班成队头！**\n最小值序列汇总：**`-1 -3 -3 -3 3 3`**", tone="amber", size=20)
    _ftr(s, 26)


# =====================================================================
# Slide 27: P1886 最大值追踪
# =====================================================================
def slide_27_p1886_max_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 手推", "P1886 最大值追踪：改为递减队列求 max")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["关键步 `i`", "`a[i]`", "窗口", "队头/队尾动作", "操作后 `q` (下标:值)", "输出 max"],
        rows=[
            ["3", "`-1`", "`[1..3]`", "`1` 已于 `i=2` 被 `3` 弹", "`[2:3, 3:-1]`", "**`3`**"],
            ["4", "`-3`", "`[2..4]`", "队头 `2` 未过期", "`[2:3, 3:-1, 4:-3]`", "**`3`**"],
            ["5", "`5`", "`[3..5]`", "踢 `2`，弹 `4, 3`", "`[5:5]`", "**`5`**"],
            ["6~8", "`3,6,7`", "`[4..8]`", "`6` 弹 `3,5`；`7` 弹 `6`", "`[5:5,6:3]`→`[7:6]`→`[8:7]`", "**`5, 6, 7`**"],
        ],
        col_widths=[126, 98, 128, 286, 360, 154],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "violet", "mint"],
    )

    add_callout(s, 64, 534, 1152, 102, "只需把队尾条件改成 **`a[q[tt]] <= a[i]`**（维护单调递减队列），\n最大值输出：**`3 3 5 5 6 7`**（与官方样例完全一致）！", tone="violet", size=20.5)
    _ftr(s, 27)


# =====================================================================
# Slide 28: P1886 完整代码 (1/3)
# =====================================================================
def slide_28_p1886_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 代码", "P1886 代码 (1/3)：全局定义与队头过期")

    add_code_box(
        s, 64, 152, 720, P1886_CODE[:13],
        title="p1886_part1.cpp (1/3)", hl_lines=[5, 6, 9, 12],
        size_px=18.0, line_h_px=29.5, head_h=36, pad_y=14, title_size=15.5,
    )

    add_card(s, 812, 152, 404, 218, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 838, 174, 352, 32, "`ll a[]` 而 `int q[]`", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 838, 218, 352, 130, "数组值可能很大（甚至有负数），开 **`ll`** 防溢出；队列里只存**下标**（`≤ 10^{6}`），开 `int` 更省内存！", size=19.2, color=T.TEXT, line_spacing=1.34)

    add_card(s, 812, 382, 404, 218, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 838, 404, 352, 32, "过期判 `while` 还是 `if`？", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 838, 448, 352, 134, "滑动步长为 1 时每次最多过期 1 个，用 `if` 也行；养成写 **`while`** 的习惯，变长左界题也能通吃！", size=19.2, color=T.TEXT, line_spacing=1.34)
    _ftr(s, 28)


# =====================================================================
# Slide 29: P1886 完整代码 (2/3)
# =====================================================================
def slide_29_p1886_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 代码", "P1886 代码 (2/3)：队尾压制与窗口输出")

    add_code_box(
        s, 64, 152, 720, P1886_CODE[13:26],
        title="p1886_part2.cpp (2/3)", hl_lines=[2, 5, 7, 8],
        size_px=17.8, line_h_px=29.5, head_h=36, pad_y=14, title_size=15.5, start_ln=14,
    )

    add_card(s, 812, 152, 404, 218, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 838, 174, 352, 32, "`flag` 控制最小 / 最大", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 838, 218, 352, 134, [
        "`flag == 0`：用 `>=` 求**最小值**。",
        "`flag == 1`：用 `<=` 求**最大值**。",
        "逻辑直白，零三目运算符负担。",
    ], size=19.2, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_card(s, 812, 382, 404, 218, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 838, 404, 352, 32, "为什么加 `if (i >= k)`？", size=22.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 838, 448, 352, 134, "当 `i < k` 时窗口元素不足 `k` 个，必须继续维护队列，但**绝不能提前输出答案**！", size=19.2, color=T.TEXT, line_spacing=1.34)
    _ftr(s, 29)


# =====================================================================
# Slide 30: P1886 完整代码 (3/3)
# =====================================================================
def slide_30_p1886_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 代码", "P1886 代码 (3/3)：main 两次调用 AC")

    add_code_box(
        s, 64, 152, 720, P1886_CODE[26:],
        title="p1886_part3.cpp (3/3)", hl_lines=[6, 7, 9, 10],
        size_px=18.2, line_h_px=32.5, head_h=36, pad_y=14, title_size=15.5, start_ln=27,
    )

    add_card(s, 812, 152, 404, 218, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 838, 174, 352, 32, "重置 `hh, tt` 无需清空 `q[]`", size=22, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 838, 218, 352, 136, "第 2 遍调用 `solve(1)` 时，局部变量 **`hh = 1, tt = 0`** 会自动重新定义有效区间，旧数据全被覆盖！", size=19.2, color=T.TEXT, line_spacing=1.34)

    add_card(s, 812, 390, 404, 216, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 838, 412, 352, 32, "复杂度与内存验收", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 838, 456, 352, 134, [
        "时间：**`O(n)`**（两遍均摊线性）。",
        "空间：**`O(n)`**（仅约 12 MB）。",
        "输出行末用 `if (i > k)` 控制空格。",
    ], size=19.2, bullet_color=T.TONES["mint"]["strong"], space_after=8)
    _ftr(s, 30)


# =====================================================================
# Slide 31: 单调队列优化 DP 视野
# =====================================================================
def slide_31_mq_dp(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 进阶视野", "单调队列优化 DP：从 O(nk) 压到 O(n)")

    add_card(s, 64, 152, 1152, 156, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 172, 1088, 32, "典型转移方程（区间最值型 DP）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 96, 214, 1088, 44, "**`dp[i] = min{ dp[j] } + w[i]`**    （其中 `j` 满足 `i - k ≤ j ≤ i - 1`）", size=24, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 96, 264, 1088, 28, "直接暴力枚举 `j` 是 `O(nk)`；注意到 `[i - k, i - 1]` 正好是一个向右滑动的固定窗口！", size=19, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    steps = [
        ("1", "队头判过期", "移除 **`q[hh] < i - k`** 的\n旧状态，保证候选下标合法。", "pink", 64),
        ("2", "队头直接转移", "最小 `dp[j]` 就是队头：\n**`dp[i] = dp[q[hh]] + w[i]`**", "mint", 460),
        ("3", "队尾压制并入队", "弹掉 **`dp[q[tt]] >= dp[i]`**\n的劣状态，再把 `i` 入队。", "violet", 856),
    ]
    for num, title, desc, tone, x in steps:
        tn = T.TONES[tone]
        add_card(s, x, 338, 360, 186, tone="white", radius=16, accent_top=tn["strong"])
        add_badge_title_row(s, x + 22, 362, 316, num, title, tone=tone, r=18, num_size=16.5, title_size=22)
        add_text(s, x + 24, 418, 312, 88, desc, size=19, color=T.TEXT_SUB, line_spacing=1.36)

    add_callout(s, 64, 552, 1152, 86, "只要看到转移窗口**左右边界都单调递增**、且只依赖窗口内的 `min / max`，\n立刻想到用单调队列把复杂度砍掉一个维度 `k`！（如烽火传递、最大子段和限制长度）", tone="amber", size=20)
    _ftr(s, 31)


# =====================================================================
# Slide 32: 结构化避坑卡 (1/2)
# =====================================================================
def slide_32_pitfalls1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑指南", "结构化避坑卡 (1/2)：存值、判空与初值")

    _add_pitfall_card(
        s, 64, 152, 368, "1", "存值不存下标", "pink",
        "只关注比较大小，\n忘了后面要位置或判过期。",
        "`st[++top] = a[i];`\n无法填 `ans[idx]`",
        "`st[++top] = i;`\n取值用 `a[st[top]]`",
        "栈队存下标，查值加 `a[]`",
    )
    _add_pitfall_card(
        s, 456, 152, 368, "2", "漏判栈空 / 队空", "amber",
        "直接读 `st[top]` 或 `q[hh]`，\n空栈空队时越界 UB。",
        "`a[st[top]] < a[i]`\n`q[hh] <= i - k`",
        "`top > 0 && a[...]`\n`hh <= tt && q[...]`",
        "访问头尾顶，先写判空前",
    )
    _add_pitfall_card(
        s, 848, 152, 368, "3", "队列初值写错", "violet",
        "把 1-based 闭区间队列\n误初始化为 `hh=0, tt=0`。",
        "`hh = 0, tt = 0;`\n`while (hh != tt)`",
        "`hh = 1, tt = 0;`\n`while (hh <= tt)`",
        "头一尾零空，非空小于等",
    )
    _ftr(s, 32)


# =====================================================================
# Slide 33: 结构化避坑卡 (2/2)
# =====================================================================
def slide_33_pitfalls2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑指南", "结构化避坑卡 (2/2)：顺序、等号与未满")

    _add_pitfall_card(
        s, 64, 152, 368, "4", "入队与弹尾反序", "pink",
        "先把 `i` 塞进队尾，再执行压制淘汰循环。",
        "`q[++tt] = i;`\n`while (...>=a[i])`",
        "先 `while` 弹尾\n最后 `q[++tt] = i;`",
        "先清理弱者，最后请自己",
    )
    _add_pitfall_card(
        s, 456, 152, 368, "5", "`<` 与 `<=` 混淆", "amber",
        "没分清题目要“严格大于”\n还是“大于等于”。",
        "P5788 错写成：\n`a[st[top]] <= a[i]`",
        "严格更大用 **`<`**\n去重/求界用 **`>=`**",
        "相等算不算？先看题意判",
    )
    _add_pitfall_card(
        s, 848, 152, 368, "6", "窗口未满就输出", "sky",
        "在 `i < k` 阶段就把队头\n当作窗口最值直接打印。",
        "无判断直接输出\n`printf(a[q[hh]])`",
        "`if (i >= k)`\n才输出 `a[q[hh]]`",
        "前 k-1 维护，满 k 再输出",
    )
    _ftr(s, 33)


# =====================================================================
# Slide 34: 本讲总结与课后必刷题单
# =====================================================================
def slide_34_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 总结与练习", "一页回顾第 13 讲要点 & 课后必刷题单")

    add_card(s, 64, 154, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 178, 500, 32, "本讲必须带走的 5 条铁律", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 226, 500, 316, [
        "**一律存下标**：既能查 `a[idx]`，又能算距离与过期。",
        "**单调栈**：弹栈记账找右侧界，弹完看顶找左侧界。",
        "**单调队列**：先判队头过期 `q[hh] <= i-k`，再判队尾。",
        "**摊还 `O(n)`**：最多进 1 次出 1 次，总操作 `≤ 2n`。",
        "**工程习惯**：手写全局数组，`n ≥ 10^{6}` 用 `scanf`。",
    ], size=20, space_after=14)

    add_card(s, 656, 154, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 178, 500, 32, "第 13 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 682, 224, 508, 268,
        headers=["题号", "题目", "重点"],
        rows=[
            ["P5788", "【模板】单调栈", "右侧首个更大"],
            ["P1886", "滑动窗口", "过期 + 压制"],
            ["P1901", "发射站", "双向单调栈"],
            ["P2866", "Bad Hair Day", "可见数量统计"],
            ["P1440", "m 区间最小值", "单调队列变体"],
        ],
        col_widths=[98, 206, 204],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 686, 508, 500, 36, "下讲预告（第 14 讲）：**并查集（DSU）**", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 588, 1152, 64, "主动淘汰不可能的候选人，就是单调结构能做到线性 `O(n)` 的全部秘密！", tone="mint", size=21)
    _ftr(s, 34)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_ms_intro,
        slide_04_ms_dominance,
        slide_05_ms_template,
        slide_06_four_variants,
        slide_07_left_right_tips,
        slide_08_amortized_proof,
        slide_09_amortized_demo,
        slide_10_p5788_intro,
        slide_11_p5788_trace1,
        slide_12_p5788_trace2,
        slide_13_p5788_code1,
        slide_14_p5788_code2,
        slide_15_hist_intuition,
        slide_16_hist_sentinel,
        slide_17_hist_code1,
        slide_18_hist_code2,
        slide_19_contribution,
        slide_20_mq_intuition,
        slide_21_mq_diagram,
        slide_22_mq_template,
        slide_23_stack_vs_queue,
        slide_24_p1886_intro,
        slide_25_p1886_trace1,
        slide_26_p1886_trace2,
        slide_27_p1886_max_trace,
        slide_28_p1886_code1,
        slide_29_p1886_code2,
        slide_30_p1886_code3,
        slide_31_mq_dp,
        slide_32_pitfalls1,
        slide_33_pitfalls2,
        slide_34_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
