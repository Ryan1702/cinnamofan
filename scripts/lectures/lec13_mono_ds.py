"""生成第 13 讲 PPTX：单调栈与单调队列（CinnamoFan 天空浅蓝白主题，19 页）."""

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

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 13 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "13-单调栈与单调队列.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P5788_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 3000000",
    "using namespace std;",
    "int a[Maxn + 5], st[Maxn + 5], ans[Maxn + 5];",
    "int main()",
    "{",
    "    int n, top = 0;",
    "    scanf(\"%d\", &n);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &a[i]);",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        while (top > 0 && a[st[top]] < a[i])",
    "        {",
    "            ans[st[top]] = i;",
    "            top--;",
    "        }",
    "        st[++top] = i;",
    "    }",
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

P1886_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "int q[Maxn + 5];",
    "int main()",
    "{",
    "    int n, k;",
    "    scanf(\"%d %d\", &n, &k);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%lld\", &a[i]);",
    "    int hh = 1, tt = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        while (hh <= tt && q[hh] <= i - k)",
    "            hh++;",
    "        while (hh <= tt && a[q[tt]] >= a[i])",
    "            tt--;",
    "        q[++tt] = i;",
    "        if (i >= k)",
    "        {",
    "            if (i > k)",
    "                printf(\" \");",
    "            printf(\"%lld\", a[q[hh]]);",
    "        }",
    "    }",
    "    printf(\"\\n\");",
    "    hh = 1, tt = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        while (hh <= tt && q[hh] <= i - k)",
    "            hh++;",
    "        while (hh <= tt && a[q[tt]] <= a[i])",
    "            tt--;",
    "        q[++tt] = i;",
    "        if (i >= k)",
    "        {",
    "            if (i > k)",
    "                printf(\" \");",
    "            printf(\"%lld\", a[q[hh]]);",
    "        }",
    "    }",
    "    printf(\"\\n\");",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 13 讲", tone="sky", size=15)

    add_text(s, 72, 208, 650, 134, "单调栈与\n单调队列", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Monotonic Stack & Monotonic Queue", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "主动淘汰“永远不可能成为答案”的元素，\n把最近更大值与滑动窗口最值双双压到 **`O(n)`**！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "最近更大/更小", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "滑动窗口最值", tone="mint", size=15)
    add_chip(s, 408, 536, 148, 38, "摊还 O(n) 证明", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：单调栈 + 滑动窗口队头队尾
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 206, 406, 24, "滑动窗口 `k = 3`：队头过期出队，队尾压制出队", size=14.8, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 266, ["1", "3", "-1", "-3", "5", "3"],
        cell_w=56, cell_h=48, gap=8,
        indices=["", "", "hh", "tt", "", ""],
        tones=["slate", "slate", "mint", "sky", "white", "white"], size=18,
        center_in=(742, 470),
    )
    add_text(s, 774, 330, 406, 26, "每个下标**最多入队 1 次、出队 1 次** → **摊还 `O(n)`**", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 382, 390, 96, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 392, 362, 76, "单调栈：只动栈顶 `top`，求最近更大/更小\n单调队列：队头判过期 `hh++`，队尾判压制 `tt--`", size=14.6, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55)

    add_chip(s, 786, 514, 382, 38, "配套：洛谷 P5788 单调栈 & P1886 滑动窗口", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "单调栈直觉与不变量", "理解“为什么被挡住的元素永远用不上”，\n学会用栈维护单调序列求最近更大/更小值。", "sky", 64, 158),
        ("02", "存下标与摊还 O(n) 证明", "掌握为什么栈/队列必须**存下标而非数值**，\n用入栈出栈次数看穿 `for` 套 `while` 的线性本质。", "violet", 656, 158),
        ("03", "单调队列维护窗口最值", "彻底分清**队头过期**（`q[hh] <= i - k`）与\n**队尾压制**（`a[q[tt]] >= a[i]`）两个动作。", "mint", 64, 348),
        ("04", "两大模板 AC 与避坑", "手推并写出 P5788（`n ≤ 3×10^{6}`）与\nP1886（`n ≤ 10^{6}`）的完整高速 C++17 代码。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=16.5, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "衔接提示：第 11 讲学了普通栈和队列，本讲给它们装上**“单调性约束”**，就能解锁线性最值神器！", tone="sky", size=17.5)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_monostack_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 单调栈直觉", "什么是“最近更大元素”？—— 排队看前方更高的人")

    add_card(s, 64, 160, 560, 266, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 188, 500, 30, "暴力做法：每个人都向右傻傻找一遍", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 236, 500, 168, [
        "给定数组 `a[1..n]`，对每个 `i` 求右侧第一个**大于 `a[i]`** 的下标。",
        "暴力二重循环：外层 `i`，内层 `j = i + 1 .. n` 逐个比。",
        "复杂度 **`O(n^{2})`**。当 `n = 3 × 10^{6}` 时直接超时！",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 160, 560, 266, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 188, 500, 30, "单调栈核心思想：矮的遇到高的，当场记账退场！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 236, 500, 168, [
        "还没找到“右边更高的人”的下标，暂时站在**等待栈 `st`** 里。",
        "新来一个元素 `a[i]`：栈顶只要比 `a[i]` **矮**，它的答案就一定是 `i`！",
        "把答案记录下来后立刻 `top--` 弹栈，**它再也不需要参与后续比较！**",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    # 底部小图：柱状示意图（先画水平基准线，再画柱子）
    add_card(s, 64, 452, 1152, 190, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 466, 540, 26, "示例数组 `[1, 4, 2, 3, 5]`：谁先被弹栈？", size=17, color=T.PRIMARY_DARK, bold=True)
    base_y = 602
    add_line(s, 110, base_y, 700, base_y, color=T.TEXT_MUTED, width_px=1.6)
    bars = [("1", 28, "slate", "被4弹"), ("4", 84, "sky", "被5弹"), ("2", 48, "mint", "被3弹"), ("3", 66, "amber", "被5弹"), ("5", 102, "pink", "留栈=0")]
    for idx, (val, bh, tone, note) in enumerate(bars):
        bx = 148 + idx * 108
        tn = T.TONES[tone]
        add_rect(s, bx, base_y - bh, 58, bh, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=6)
        add_text(s, bx, base_y - bh + 2, 58, min(bh, 26), val, size=14.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, bx - 14, base_y + 6, 86, 22, note, size=14, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 742, 480, 444, 134, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 764, 494, 400, 106, "观察一个**神奇不变量**：\n因为每个比 `a[i]` 小的都被弹走了，\n栈里从栈底到栈顶的**数值**永远保持：\n**`a[st[1]] ≥ a[st[2]] ≥ ... ≥ a[st[top]]`**", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_monostack_template(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 核心模板与存下标", "单调栈标准写法：为什么**必须存下标**？")

    add_code_box(
        s, 64, 158, 610,
        [
            "int st[Maxn + 5], top = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    // 栈顶元素比当前值小 → 找到右侧首个更大值",
            "    while (top > 0 && a[st[top]] < a[i])",
            "    {",
            "        ans[st[top]] = i;",
            "        top--;",
            "    }",
            "    st[++top] = i; // 压入下标，不是 a[i]!",
            "}",
            "// 栈中剩余元素右侧无更大值，ans 保持 0",
        ],
        title="mono_stack_template.cpp", hl_lines=[5, 7, 10],
        size_px=14.4, line_h_px=27.0, head_h=30, pad_y=12,
    )

    add_card(s, 704, 152, 512, 260, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 734, 174, 452, 28, "铁律：栈和队列里一律**存下标 `i`**！", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 734, 214, 452, 186, [
        "**拿到下标就能查值**：`a[st[top]]` 随时取出数值，零额外成本！",
        "**反过来不行**：只存值 `a[i]` 就丢掉了位置，既填不了 `ans[pos] = i`，也算不出距离 `i - pos`！",
        "单调队列同理：只存下标才能判断 **`q[hh] <= i - k`** 是否滑出窗口！",
    ], size=15.0, bullet_color=T.TONES["violet"]["strong"], space_after=8, line_spacing=1.36)

    # 右下：栈内单调递减示意（竖向叠放）
    add_card(s, 704, 428, 512, 212, tone="sky", radius=16)
    add_text(s, 734, 442, 452, 26, "栈内状态（从底到顶非严格递减）", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    slots = [("下标 2", "a[2] = 4", "sky"), ("下标 4", "a[4] = 3", "mint"), ("下标 6", "a[6] = 2", "amber")]
    for idx, (lbl, val, tone) in enumerate(slots):
        sy = 578 - idx * 42
        add_rect(s, 760, sy, 230, 34, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=8)
        add_text(s, 772, sy, 206, 34, f"{lbl}  →  {val}", size=15, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_arrow(s, 1020, 590, 1020, 496, color=T.PRIMARY, width_px=2.4)
    add_text(s, 1034, 492, 160, 100, "越靠栈顶\n数值越小\n\n`top` 指向\n最新待匹配项", size=14.2, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_amortized_proof(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 复杂度证明", "为什么 `for` 里套 `while`，总时间依然只是 **`O(n)`**？")

    # 顶部三步记账卡片 + 箭头（先画箭头）
    add_arrow(s, 408, 268, 456, 268, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 804, 268, 852, 268, color=T.TONES["mint"]["strong"], width_px=3.0)

    steps = [
        ("入栈总次数", "= n", "每个下标 `1..n` 只在 `for` 循环末尾\n执行一次 **`st[++top] = i`**。", "sky", 64),
        ("出栈总次数", "≤ n", "只有**已经在栈里**的下标才能被弹出；\n弹出后永久离开，绝不重新入栈！", "mint", 460),
        ("总操作次数", "≤ 2n", "内层 `while` 每转一圈就少一个元素，\n均摊每个元素耗时 **`O(1)`** → 总 **`O(n)`**！", "violet", 856),
    ]
    for title, big, desc, tone, x in steps:
        add_card(s, x, 164, 340, 212, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 20, 184, 300, 26, title, size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 20, 216, 300, 56, big, size=40, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, x + 20, 286, 300, 74, desc, size=15, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_card(s, 64, 412, 1152, 224, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 434, 1088, 30, "别被“单次最多弹 `n` 个”吓到！—— 这叫**摊还分析（Amortized Analysis）**", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 480, 1088, 134, [
        "确实可能在某一步（如 `a = [9, 8, 7, 6, 10]` 走到 `10` 时），内层 `while` 一次性弹掉 4 个元素。",
        "但那意味着前 4 步里 `while` **一次都没执行**！所有步骤加起来，**总弹出数绝不超过总入栈数 `n`**。",
        "类比存钱罐：每入栈 1 个元素就往里存 1 枚金币，每次弹栈花掉 1 枚金币，总共只存了 `n` 枚，**最多花 `n` 次！**",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_four_variants(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 一通百通", "单调栈 4 种常见问法速查表（只需改 2 个地方）")

    add_table(
        s, 64, 166, 1152, 330,
        headers=["要找的目标", "遍历方向", "`while` 弹栈条件", "栈内单调性（底 → 顶）", "典型题目"],
        rows=[
            ["右侧第一个**更大** (`>`)", "正序 `1 → n`", "`a[st[top]] < a[i]`", "非严格递减 (`≥`)", "**洛谷 P5788**"],
            ["右侧第一个**更小** (`<`)", "正序 `1 → n`", "`a[st[top]] > a[i]`", "非严格递增 (`≤`)", "商品折扣 / 下一个更小"],
            ["左侧第一个**更大** (`>`)", "正序边弹边查", "`a[st[top]] <= a[i]`", "严格递减 (`>`)", "视野问题 / 接雨水"],
            ["左侧第一个**更小** (`<`)", "正序边弹边查", "`a[st[top]] >= a[i]`", "严格递增 (`<`)", "最大矩形面积 (LC 84)"],
        ],
        col_widths=[250, 175, 250, 237, 240],
        header_size=15.8, cell_size=15.2,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", None],
    )

    add_callout(s, 64, 528, 1152, 108, "看懂“**查左边**”的小技巧：正序遍历时，**先弹掉不符合条件的栈顶**，\n此时**新的栈顶 `st[top]`**（若非空）就是左侧第一个满足条件的位置！最后再压入 `i`！", tone="violet", size=17)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_p5788_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 转化", "洛谷 P5788：【模板】单调栈（`n ≤ 3 × 10^{6}`）")

    add_card(s, 64, 158, 620, 250, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 564, 30, "题目描述与数据范围", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 564, 166, [
        "给出项数为 `n` 的整数数列 `a[1..n]`（`1 ≤ n ≤ 3 × 10^{6}`，`1 ≤ a[i] ≤ 10^{9}`）。",
        "定义 `f(i)` 为第 `i` 个元素**之后第一个严格大于 `a[i]`** 的元素下标。",
        "若右侧不存在这样的元素，则 `f(i) = 0`。",
    ], size=16.5, space_after=12)

    add_card(s, 712, 158, 504, 250, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 740, 182, 448, 30, "卡常提醒：`n = 3 × 10^{6}`！", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 740, 226, 448, 166, [
        "读入/输出各 300 万个整数！",
        "强烈建议用 **`scanf / printf`**，速度稳过。",
        "全局数组 `a, st, ans` 各约 12 MB，总计约 36 MB（开在全局区不爆栈）。",
    ], size=16, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 64, 434, 1152, 206, tone="sky", radius=16)
    add_text(s, 94, 452, 1088, 28, "官方样例：`n = 5`  |  输入：`1 4 2 3 5`  →  预期输出：**`2 5 4 5 0`**", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 514, ["1", "4", "2", "3", "5"],
        cell_w=108, cell_h=48, gap=24,
        indices=["i=1 → ans=2", "i=2 → ans=5", "i=3 → ans=4", "i=4 → ans=5", "i=5 → ans=0"],
        tones=["white", "sky", "mint", "amber", "pink"], size=21,
        center_in=(64, 1152),
    )
    add_text(s, 94, 578, 1088, 32, "特别注意：**相同的值不算“大于”**！若 `a = [2, 2, 3]`，前两个 `2` 的答案都是 **`3`**！", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p5788_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 手推", "单调栈逐步追踪：`a = [1, 4, 2, 3, 5]`")

    add_table(
        s, 64, 162, 1152, 360,
        headers=["`i`", "`a[i]`", "与栈顶比较 & 弹栈动作", "记录的答案", "入栈后 `st`（下标）", "对应数值"],
        rows=[
            ["1", "`1`", "栈空，直接入栈", "—", "`[1]`", "`[1]`"],
            ["2", "`4`", "`a[1]=1 < 4` → 弹出 `1`", "**`ans[1] = 2`**", "`[2]`", "`[4]`"],
            ["3", "`2`", "`a[2]=4 < 2` 不成立，停止", "—", "`[2, 3]`", "`[4, 2]`"],
            ["4", "`3`", "`a[3]=2 < 3` → 弹出 `3`；`4 < 3` 否", "**`ans[3] = 4`**", "`[2, 4]`", "`[4, 3]`"],
            ["5", "`5`", "`a[4]=3 < 5` 弹 `4`；`a[2]=4 < 5` 弹 `2`", "**`ans[4]=5, ans[2]=5`**", "`[5]`", "`[5]`"],
            ["结束", "—", "栈中剩余下标 `5`，右侧无更大值", "`ans[5] = 0`", "`[5]`", "`[5]`"],
        ],
        col_widths=[74, 80, 384, 232, 198, 184],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", None, "mint", "amber", "pink"],
    )

    add_callout(s, 64, 554, 1152, 82, "最终汇总 `ans[1..5]` = **`2 5 4 5 0`**（与样例完全一致）！\n注意每行最后一列对应数值：`[1]`, `[4]`, `[4, 2]`, `[4, 3]`, `[5]` —— 时刻保持**非严格递减**！", tone="mint", size=17)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_p5788_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P5788：【模板】单调栈 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 650, P5788_CODE,
        title="p5788_monostack.cpp", hl_lines=[13, 15, 16, 18],
        size_px=13.6, line_h_px=16.5, head_h=24, pad_y=6,
    )

    add_card(s, 742, 148, 474, 166, tone="sky", radius=16)
    add_text(s, 770, 170, 418, 28, "第 13 行为什么写 `<` 不写 `<=`？", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 770, 206, 418, 92, "题目要求“**严格大于** `a[i]`”。\n若写成 `<=`，遇到 `[2, 2]` 会误把第二个 `2` 当成第一个 `2` 的答案！", size=15.5, color=T.TEXT, line_spacing=1.5)

    add_card(s, 742, 334, 474, 144, tone="mint", radius=16)
    add_text(s, 770, 356, 418, 28, "剩余元素不用手动清零！", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 770, 392, 418, 70, "`ans[]` 开在**全局区**，默认全为 `0`；\n循环结束后仍留在栈里的下标自动输出 `0`！", size=15.5, color=T.TEXT, line_spacing=1.5)

    add_card(s, 742, 498, 474, 144, tone="amber", radius=16)
    add_text(s, 770, 520, 418, 28, "性能与复杂度", size=18.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 770, 554, 418, 76, [
        "时间：**`O(n)`** · 空间：**`O(n)`**（约 36 MB）",
        "输出行末控制空格：`if (i > 1) printf(\" \");`",
    ], size=15, bullet_color=T.TONES["amber"]["strong"], space_after=6)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_monoqueue_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 单调队列直觉", "固定长度滑动窗口最值：淘汰“又老又弱”的人！")

    add_card(s, 64, 158, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 184, 500, 30, "为什么只用一个 `minVal` 变量不行？", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 232, 500, 166, [
        "窗口 `[i - k + 1, i]` 向右滑动时，旧元素会从**左端掉出窗口**。",
        "如果掉出去的恰巧是最小值 `minVal`，你完全不知道“**第二小的是谁**”！",
        "暴力重新扫一遍窗口？每步 `O(k)`，总体 **`O(nk)`** 直接超时！",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 158, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 184, 500, 30, "黄金法则：如果你比我老，还没我强，你永无出头之日！", size=18.2, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 232, 500, 166, [
        "以求**窗口最小值**为例，新来一个更小的数 `a[i]`。",
        "队列里排在前面、下标比 `i` 小（**更老，更早过期**）、值还 **`≥ a[i]`**（**更弱**）的元素……",
        "**现在不是最小，以后也不会再是最小！** 直接从队尾永久踢出！",
    ], size=16.2, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 456, 1152, 164, "单调队列（Monotonic Queue）= **两端都能出队的候选人名单**\n• **队头 `hh`（最老且最强）**：负责**过期淘汰** — 滑出窗口 `[i - k + 1, i]` 就踢走；查完最值它就是答案！\n• **队尾 `tt`（最新加入）**：负责**实力压制** — 被新来的 `a[i]` 比下去的弱者当场踢走！", tone="sky", size=17.2)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_monoqueue_template(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 单调队列模板", "两大出队动作 + 双指针数组模拟骨架")

    # 顶部可视化：双端队列示意图（先画箭头再画框）
    add_card(s, 64, 152, 1152, 134, tone="white", radius=16, accent_top=T.PRIMARY)
    add_arrow(s, 360, 222, 236, 222, color=T.TONES["pink"]["strong"], width_px=2.8)
    add_arrow(s, 916, 222, 1044, 222, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_text(s, 92, 184, 146, 74, "**队头过期**\n`q[hh] <= i-k`\n`hh++`", size=14.2, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)
    add_text(s, 1048, 184, 150, 74, "**队尾压制**\n`a[q[tt]] >= a[i]`\n`tt--`", size=14.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_array_strip(
        s, 0, 202, ["q[hh]", "…", "…", "q[tt]"],
        cell_w=122, cell_h=46, gap=14,
        indices=["最老·最小", "递增", "递增", "最新·最大"],
        tones=["pink", "sky", "sky", "mint"], size=16,
        center_in=(360, 556),
    )

    # 左下：模板代码
    add_code_box(
        s, 64, 312, 650,
        [
            "int hh = 1, tt = 0; // 空队列：hh > tt",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    // 1. 队头过期检查（用 if 或 while 均可）",
            "    while (hh <= tt && q[hh] <= i - k)",
            "        hh++;",
            "    // 2. 队尾压制淘汰（求最小用 >=，最大用 <=）",
            "    while (hh <= tt && a[q[tt]] >= a[i])",
            "        tt--;",
            "    q[++tt] = i; // 3. 当前下标入队",
            "    if (i >= k)  // 4. 窗口满 k 个才输出",
            "        ans[i] = a[q[hh]];",
            "}",
        ],
        title="mono_queue_min.cpp", hl_lines=[5, 8, 10, 12],
        size_px=14.0, line_h_px=21.0, head_h=28, pad_y=8,
    )

    # 右下：细节提醒
    add_card(s, 742, 312, 474, 330, tone="amber", radius=16)
    add_text(s, 770, 336, 418, 28, "写错一处就全 WA 的 3 个细节", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 770, 380, 418, 240, [
        "**初始状态**：`hh = 1, tt = 0`（而非 `0, 0`）。判空永远是 **`hh <= tt`**！",
        "**过期条件**：窗口 `[i - k + 1, i]` 左边界是 `i - k + 1`，所以 `q[hh] <= i - k` 即为滑出！",
        "**顺序别反**：一定要先淘汰队尾、再把 `i` 入队，否则 `a[i]` 会把自己当弱者弹出！",
        "**窗口未满**：`i < k` 时也要正常维护队列，只是**不输出答案**！",
    ], size=15.4, bullet_color=T.TONES["amber"]["strong"], space_after=11)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_stack_vs_queue(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 本质对比", "单调栈 vs 单调队列：一表看清区别与共性")

    add_table(
        s, 64, 166, 1152, 332,
        headers=["对比维度", "单调栈（`st[1..top]`）", "单调队列（`q[hh..tt]`）"],
        rows=[
            ["操作端点", "仅**栈顶 `top`** 进出（LIFO）", "**队头 `hh`** 过期出队 + **队尾 `tt`** 进出（Deque）"],
            ["窗口长度", "不固定，关心**最近**更大/更小的位置", "**固定长度 `k`**（或左边界单调递增区间）"],
            ["存什么？", "一律存**下标 `i`**", "一律存**下标 `i`**"],
            ["均摊复杂度", "每个元素最多进/出各 1 次 → **`O(n)`**", "每个元素最多进/出各 1 次 → **`O(n)`**"],
            ["经典代表题", "洛谷 P5788、最大矩形、接雨水", "洛谷 P1886、滑动窗口 DP 优化"],
        ],
        col_widths=[196, 468, 488],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", None, "violet"],
    )

    add_callout(s, 64, 530, 1152, 102, "共同灵魂：它们都不是在“暴力存储全部历史”，而是在维护一份**精简的候选人集合**！\n只要满足“一旦某元素失去竞争资格，它就**永远不会再成为答案**”，就可以放心弹出做到 **`O(n)`**！", tone="sky", size=17.2)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_p1886_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 转化", "洛谷 P1886：滑动窗口 /【模板】单调队列")

    add_card(s, 64, 158, 620, 232, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 182, 564, 30, "题目描述（`1 ≤ k ≤ n ≤ 10^{6}`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 564, 150, [
        "给定长为 `n` 的序列 `a[1..n]` 和窗口宽度 `k`（元素可能为**负数**）。",
        "窗口从左向右滑动共 `n - k + 1` 个位置。",
        "第 1 行输出每个窗口的**最小值**；第 2 行输出每个窗口的**最大值**。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=11)

    add_card(s, 712, 158, 504, 232, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 740, 182, 448, 30, "怎么同时求最小值和最大值？", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 740, 224, 448, 150, [
        "最清爽零出错写法：**跑两遍单调队列**！",
        "第 1 遍用 `a[q[tt]] >= a[i]`（递增队列）直接输出最小值。",
        "第 2 遍重置 `hh = 1, tt = 0`，改 `<=`（递减队列）输出最大值。",
    ], size=15.8, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 64, 418, 1152, 222, tone="sky", radius=16)
    add_text(s, 94, 436, 1088, 28, "官方样例：`n = 8, k = 3`  |  序列：`1 3 -1 -3 5 3 6 7`", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 496, ["1", "3", "-1", "-3", "5", "3", "6", "7"],
        cell_w=82, cell_h=46, gap=14,
        indices=["1", "2", "3", "4", "5", "6", "7", "8"],
        tones=["sky", "sky", "sky", "white", "white", "white", "white", "white"], size=20,
        center_in=(64, 1152),
    )
    add_text(s, 94, 560, 1088, 60, "输出第 1 行（最小值）：**`-1 -3 -3 -3 3 3`**\n输出第 2 行（最大值）：**`3 3 5 5 6 7`**", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_p1886_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 手推", "单调递增队列追踪（求窗口最小值，`k = 3`）")

    add_table(
        s, 64, 152, 1152, 424,
        headers=["`i`", "`a[i]`", "窗口范围", "队头过期？", "队尾压制动作", "操作后 `q`（下标:值）", "输出 min"],
        rows=[
            ["1", "`1`", "未满", "否", "—", "`[1:1]`", "—"],
            ["2", "`3`", "未满", "否", "`1 < 3` 停", "`[1:1, 2:3]`", "—"],
            ["3", "`-1`", "`[1..3]`", "否", "弹 `2, 1`", "`[3:-1]`", "**`-1`**"],
            ["4", "`-3`", "`[2..4]`", "否", "弹 `3`", "`[4:-3]`", "**`-3`**"],
            ["5", "`5`", "`[3..5]`", "否 (`4>2`)", "`-3 < 5` 停", "`[4:-3, 5:5]`", "**`-3`**"],
            ["6", "`3`", "`[4..6]`", "否 (`4>3`)", "弹 `5`", "`[4:-3, 6:3]`", "**`-3`**"],
            ["7", "`6`", "`[5..7]`", "**踢 `4` (`4≤4`)**", "`3 < 6` 停", "`[6:3, 7:6]`", "**`3`**"],
            ["8", "`7`", "`[6..8]`", "否 (`6>5`)", "`6 < 7` 停", "`[6:3, 7:6, 8:7]`", "**`3`**"],
        ],
        col_widths=[56, 74, 128, 166, 178, 398, 152],
        header_size=15, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, None, "mint", "mint", "mint", "mint", "amber", "mint"],
    )

    add_callout(s, 64, 594, 1152, 54, "看 **`i = 7`** 那一行：最小值 `-3`（下标 `4`）终于过期被踢走，**排第二的 `3`（下标 `6`）顺位接班成队头！**", tone="amber", size=16.2)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_p1886_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码", "洛谷 P1886：滑动窗口 /【模板】单调队列 完整 C++17 代码")

    add_code_box(
        s, 64, 146, 560, P1886_CODE[:28],
        title="p1886_part1.cpp (1/2 · 最小值)", hl_lines=[13, 16, 18, 20],
        size_px=13.6, line_h_px=14.6, head_h=24, pad_y=8,
    )
    add_code_box(
        s, 648, 146, 568, P1886_CODE[28:],
        title="p1886_part2.cpp (2/2 · 最大值)", hl_lines=[1, 4, 6, 8],
        size_px=13.6, line_h_px=19.8, head_h=24, pad_y=10, start_ln=29,
    )

    add_callout(s, 64, 606, 1152, 50, "总时间 **`O(n)`**（两遍均摊线性） · 仅用 `ll a[]` + `int q[]`（约 12 MB） · 样例输出 **`-1 -3 -3 -3 3 3`** / **`3 3 5 5 6 7`**", tone="mint", size=15.8)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_array_vs_stl(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 工程选型", "手写数组模拟 vs STL `stack` / `deque`：比赛里用哪个？")

    add_table(
        s, 64, 166, 1152, 316,
        headers=["维度", "手写数组 `st[]` / `q[]`（本讲推荐）", "STL `stack<int>` / `deque<int>`"],
        rows=[
            ["运行速度", "**极快！** 连续数组零动态内存分配", "`deque` 分段存储，常数略大 2~5 倍"],
            ["适用规模", "通吃 `n ≤ 3 × 10^{6}`（如 P5788）", "`n ≤ 5 × 10^{5}` 稳过，极大范围可能卡常"],
            ["调试便利度", "`st[1..top]` / `q[hh..tt]` 可直接循环打印", "无法用下标遍历 `stack`"],
            ["代码长度", "约 6 行核心逻辑，极其简洁", "需调用 `push_back` / `pop_front` / `empty`"],
        ],
        col_widths=[204, 480, 468],
        header_size=16, cell_size=15.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "sky", None, None],
    )

    add_callout(s, 64, 518, 1152, 108, "实用建议：平时写单调栈/单调队列**优先背手写数组版**（模板短、常数极小、零边界惊喜）！\n注意数组大小一定要开到 **`Maxn + 5`**，并且把 `st[] / q[]` 放在全局区！", tone="sky", size=17)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "单调栈与单调队列最常见的 6 个低级 Bug")

    pitfalls = [
        ("1", "栈/队列里存值不存下标", "存了 `a[i]` 就填不了 `ans[idx]`，\n也无法判 `q[hh] <= i - k` 是否过期！", "pink"),
        ("2", "漏判栈空 / 队空", "每次访问 `st[top]` 或 `q[hh]/q[tt]` 前，必须先写 **`top > 0`** 或 **`hh <= tt`**。", "amber"),
        ("3", "队列初值写错", "下标从 1 开始写 **`hh = 1, tt = 0`**；判空条件是 `hh > tt`，切勿写成 `hh == tt`！", "violet"),
        ("4", "入队与弹尾顺序写反", "先 `while` 弹出劣于 `a[i]` 的队尾，**最后**再 `q[++tt] = i`。", "pink"),
        ("5", "`<` 与 `<=` 混淆", "求**严格**更大用 `a[st[top]] < a[i]`；允许相等时才改成 `<=`！", "amber"),
        ("6", "`i < k` 就急着输出", "前 `k - 1` 步窗口还没满，必须加 **`if (i >= k)`** 保护再输出 `a[q[hh]]`。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_applications(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 进阶视野", "学会这两个结构，还能打穿哪些经典题型？")

    cards = [
        ("直方图最大矩形", "LC 84 · 洛谷 P1950", "对每根柱子 `i`，用单调栈同时求出\n**左右第一个更矮柱子 `L[i], R[i]`**，\n最大面积：\n`h[i] × (R[i] - L[i] - 1)`", "sky"),
        ("贡献法求和", "子数组最值之和", "算每个 `a[i]` 能作为多少个子数组的\n最小值，用单调栈定边界（注意一侧\n用 `<`、另一侧用 `<=` 防重复计数）。", "violet"),
        ("单调队列优化 DP", "普及+/提高 常见", "当转移方程形如：\n`dp[i] = min(dp[j]) + w[i]`\n且 `j ∈ [i - k, i - 1]`，\n套单调队列从 `O(nk)` 降为 **`O(n)`**！", "mint"),
    ]
    for idx, (title, sub, desc, tone) in enumerate(cards):
        x = 64 + idx * 396
        add_card(s, x, 168, 360, 326, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 24, 198, 312, 32, title, size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
        add_chip(s, x + 56, 246, 248, 34, sub, tone=tone, size=14)
        add_text(s, x + 26, 304, 308, 160, desc, size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55)

    add_callout(s, 64, 532, 1152, 92, "现在记住核心口诀就好：**单调栈记账最近界，单调队列滑窗保最值；**\n**存下标、保单调、判空先，摊还线性 `O(n)` 稳拿满！**", tone="amber", size=17.5)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 总结与练习", "一页回顾第 13 讲核心要点 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲必须带走的 5 条铁律", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 316, [
        "**一律存下标**：既能取 `a[idx]`，又能算位置和过期。",
        "**单调栈**：`top > 0 && a[st[top]] < a[i]` 弹栈记答案。",
        "**单调队列**：先判队头过期 `q[hh] <= i - k`，再判队尾压制。",
        "**摊还 `O(n)`**：每个元素最多进 1 次、出 1 次，总操作 `≤ 2n`。",
        "**大范围 I/O**：`n ≥ 10^{6}` 果断用 `scanf / printf`。",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 13 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P5788", "【模板】单调栈", "右侧首个更大下标"],
            ["P1886", "滑动窗口", "队头过期 + 队尾压制"],
            ["P1901", "发射站", "左右双向单调栈"],
            ["P2866", "Bad Hair Day", "单调栈统计可见数量"],
            ["P1440", "求 m 区间内最小值", "单调队列变体入门"],
        ],
        col_widths=[96, 200, 208],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 14 讲）：**并查集（DSU）**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "从普通栈/队列迈向单调结构，你已经掌握了竞赛中最锋利的线性优化武器之一！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_monostack_intuition,
        slide_04_monostack_template,
        slide_05_amortized_proof,
        slide_06_four_variants,
        slide_07_p5788_intro,
        slide_08_p5788_trace,
        slide_09_p5788_code,
        slide_10_monoqueue_intuition,
        slide_11_monoqueue_template,
        slide_12_stack_vs_queue,
        slide_13_p1886_intro,
        slide_14_p1886_trace,
        slide_15_p1886_code,
        slide_16_array_vs_stl,
        slide_17_pitfalls,
        slide_18_applications,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
