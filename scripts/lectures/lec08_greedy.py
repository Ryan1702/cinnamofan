"""生成第 8 讲 PPTX：贪心算法（CinnamoFan 天空浅蓝白主题，20 页）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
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

TOTAL = 18
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 8 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "08-贪心算法.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1223_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "typedef long long ll;",
    "struct Person",
    "{",
    "    int id;",
    "    ll t;",
    "} a[Maxn + 5];",
    "bool cmp(const Person &x, const Person &y)",
    "{",
    "    if (x.t != y.t)",
    "        return x.t < y.t;",
    "    return x.id < y.id;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i].t;",
    "        a[i].id = i;",
    "    }",
    "    sort(a + 1, a + n + 1, cmp);",
    "    ll tot = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cout << a[i].id << (i == n ? '\\n' : ' ');",
    "        tot += a[i].t * (n - i);",
    "    }",
    "    cout << fixed << setprecision(2);",
    "    cout << (double)tot / n << '\\n';",
    "    return 0;",
    "}",
]

P1803_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "struct Seg",
    "{",
    "    int l, r;",
    "} s[Maxn + 5];",
    "bool cmp(const Seg &x, const Seg &y)",
    "{",
    "    return x.r < y.r;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    scanf(\"%d\", &n);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d%d\", &s[i].l, &s[i].r);",
    "    sort(s + 1, s + n + 1, cmp);",
    "    int ans = 0, lastR = -1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (s[i].l >= lastR)",
    "        {",
    "            ans++;",
    "            lastR = s[i].r;",
    "        }",
    "    }",
    "    printf(\"%d\\n\", ans);",
    "    return 0;",
    "}",
]

COVER_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "struct Seg",
    "{",
    "    int l, r;",
    "} s[Maxn + 5];",
    "bool cmp(const Seg &x, const Seg &y)",
    "{",
    "    return x.l < y.l;",
    "}",
    "int main()",
    "{",
    "    int n, T;",
    "    cin >> n >> T;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> s[i].l >> s[i].r;",
    "    sort(s + 1, s + n + 1, cmp);",
    "    int cur = 0, i = 1, ans = 0;",
    "    while (cur < T)",
    "    {",
    "        int far = cur;",
    "        while (i <= n && s[i].l <= cur)",
    "        {",
    "            far = max(far, s[i].r);",
    "            i++;",
    "        }",
    "        if (far == cur)",
    "        {",
    "            cout << -1 << '\\n';",
    "            return 0;",
    "        }",
    "        cur = far;",
    "        ans++;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _bar(slide, x, y, w, h, text, tone="sky"):
    tn = T.TONES[tone]
    shp = add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["strong"], border_w=1.6, radius=8)
    add_text(slide, x + 6, y, w - 12, h, text, size=13.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    return shp


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 08 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "贪心算法\n与区间模型", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Greedy Algorithms & Interval Scheduling", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "只看眼前最好的一步，如何保证最后就是全局最优？\n掌握邻项交换证明、反例排查与区间贪心三大模型。", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "邻项交换证明", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "排序贪心模型", tone="mint", size=15)
    add_chip(s, 408, 536, 158, 38, "区间三大模型", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：区间调度甘特图（按右端点排序选出最多 3 个）
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 206, 406, 24, "区间调度：按**右端点升序**，早结束先选！", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 786, 250, 1168, 250, color=T.LINE, width_px=1.6)
    _bar(s, 786, 266, 108, 32, "[0, 2] 选", "mint")
    _bar(s, 840, 308, 128, 32, "[1, 3] 冲突", "pink")
    _bar(s, 898, 350, 112, 32, "[2, 4] 选", "mint")
    _bar(s, 956, 392, 140, 32, "[3, 6] 冲突", "pink")
    _bar(s, 1018, 434, 144, 32, "[4, 7] 选", "mint")

    add_text(s, 774, 478, 406, 24, "最多不相交区间 = **3 个**（绿色互不重叠）", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_chip(s, 788, 518, 378, 38, "配套洛谷：P1223 排队接水 & P1803 线段覆盖", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "贪心直觉与反例思维", "理解“局部最优”何时等于全局最优，\n学会第一时间找反例排雷。", "sky", 64, 158),
        ("02", "邻项交换证明法", "用 2 行不等式推导出排序关键字，\n轻松拿下 P1223 排队接水。", "violet", 656, 158),
        ("03", "区间贪心三大模型", "吃透区间调度（P1803）、区间选点、\n区间覆盖三大高频经典套路。", "mint", 64, 348),
        ("04", "贪心 vs 动态规划", "分清考场上什么时候敢放心写贪心，\n什么时候必须退回 DP 保稳。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "贪心名言：**写代码只需 10 分钟，真正拉开差距的是“想清楚它为什么一定对”！**", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_what_is_greedy(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 贪心本质", "什么是贪心算法？眼前最优，一路不回头")

    steps = [
        ("1", "拆解成多步选择", "每次只做一次决策", "比如每次挑一枚硬币、\n每次选一场比赛来参加。", "sky", 64),
        ("2", "按规则挑眼前最优", "短视但果断", "按某种排序规则（如最早结束、\n耗时最短）立刻选出最好项。", "mint", 460),
        ("3", "选定后绝不反悔", "不回溯、不枚举", "没有递归树，代码极短、\n速度极快（通常 `O(n log n)`）。", "violet", 856),
    ]
    for num, title, q, desc, tone, x in steps:
        add_card(s, x, 164, 360, 272, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, 190, 308, num, title, tone=tone, r=18, num_size=16, title_size=21)
        add_rect(s, x + 26, 250, 308, 42, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 36, 250, 288, 42, q, size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, 314, 308, 92, desc, size=17, color=T.TEXT_SUB, line_spacing=1.55)

    add_card(s, 64, 468, 1152, 160, tone="amber", radius=16)
    add_text(s, 96, 492, 1088, 28, "贪心算法的“双刃剑”特点", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 96, 534, 1088, 72,
        "**优点**：思路清爽、代码 20 行以内、时间复杂度几乎就是一次 `sort`。\n"
        "**风险**：只要某一步的短视决策破坏了全局最优，就会**整题 WA 爆零**！",
        size=17.5, color=T.TEXT, line_spacing=1.55,
    )
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_counterexample(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 贪心直觉与反例", "每步挑眼前最优不回头 —— 但贪心不是万能的！")

    add_card(s, 64, 162, 1152, 110, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 178, 1088, 78, "经典反例：有面额 **`{1 元, 3 元, 4 元}`** 的硬币（每种无限个），要凑出 **`6 元`**，最少需要几枚硬币？", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 306, 560, 214, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 334, 500, 30, "贪心策略：每次挑最大面额", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _bar(s, 148, 386, 160, 50, "4 元", "pink")
    _bar(s, 326, 386, 94, 50, "1 元", "pink")
    _bar(s, 438, 386, 94, 50, "1 元", "pink")
    add_text(s, 94, 456, 500, 36, "共用了 **3 枚**（`4 + 1 + 1 = 6`） → **不是最优！**", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 306, 560, 214, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 334, 500, 30, "全局真正最优解", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _bar(s, 786, 386, 140, 50, "3 元", "mint")
    _bar(s, 948, 386, 140, 50, "3 元", "mint")
    add_text(s, 686, 456, 500, 36, "只需 **2 枚**（`3 + 3 = 6`） → **打脸贪心！**", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 554, 1152, 74, "教训：像 `{1, 3, 4}` 这种任意面额凑钱题，贪心直接阵亡，必须用第 25 讲的**完全背包 DP** 求解！", tone="amber", size=17.5)
    add_footer(s, 3, TOTAL, LABEL)


def slide_05_exchange_arg(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 证明武器一", "邻项交换法：用 2 行代数算出“谁该排在前面”！")

    steps = [
        ("1", "假设已排好序", "取出相邻两项 `A` 和 `B`，\n假设其他人的位置全固定不动。", "sky", 64),
        ("2", "对比两种顺序", "分别写出 **`A` 在前** 和 **`B` 在前**\n对总答案的局部贡献。", "violet", 460),
        ("3", "解出排序条件", "要求 `代价(A, B) < 代价(B, A)`，\n化简出的不等式就是 **`cmp`**！", "mint", 856),
    ]
    for num, title, desc, tone, x in steps:
        add_card(s, x, 168, 360, 214, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, 196, 308, num, title, tone=tone, r=18, num_size=16, title_size=21)
        add_text(s, x + 28, 260, 304, 90, desc, size=17, color=T.TEXT_SUB, line_spacing=1.55)

    add_arrow(s, 428, 275, 456, 275, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 824, 275, 852, 275, color=T.PRIMARY, width_px=2.6)

    add_card(s, 64, 420, 1152, 206, tone="sky", radius=16)
    add_text(s, 96, 446, 1088, 28, "为什么“邻项交换”就能保证全局最优？", size=20, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 96, 490, 1088, 106,
        "如果某个排列**没有**按你推出的规则排好，那它里面就一定存在一对相邻的“逆序对” `(B, A)`。\n"
        "把它们交换成 `(A, B)` 答案一定变得更好（或不变）！一路冒泡交换下去，\n"
        "最终必然收敛到**按你的 `cmp` 规则排好序的序列** —— 这就是数学上无懈可击的证明！",
        size=17, color=T.TEXT, line_spacing=1.58,
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_06_queue_water_proof(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 实战推导", "排队接水：为什么让接水快的人先接？")

    add_card(s, 64, 160, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 188, 500, 30, "方案 1：`A` 在前，`B` 在后", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 236, 500, 186, [
        "`A` 自己不用等（只算两人之间相对等待）。",
        "`B` 要等 `A` 接完：**`t_{A}`**。",
        "排在他们后面的 `k` 个人，都要多等 **`t_{A} + t_{B}`**。",
        "局部总等待 = **`t_{A} + k × (t_{A} + t_{B})`**。",
    ], size=16.5, space_after=12)

    add_card(s, 656, 160, 560, 290, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 686, 188, 500, 30, "方案 2：`B` 在前，`A` 在后", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 686, 236, 500, 186, [
        "`B` 自己不用等。",
        "`A` 要等 `B` 接完：**`t_{B}`**。",
        "排在他们后面的 `k` 个人，同样要多等 **`t_{B} + t_{A}`**。",
        "局部总等待 = **`t_{B} + k × (t_{A} + t_{B})`**。",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_callout(
        s, 64, 488, 1152, 132,
        "两式相减：方案 1 比方案 2 少等 **`t_{B} - t_{A}`**！\n"
        "因此只要 **`t_{A} < t_{B}`**，把 `A` 放前面就**绝对更优** —— 直接按接水时间升序排序！\n"
        "（如果时间一样，题目要求按原来编号升序。）",
        tone="mint", size=18,
    )
    add_footer(s, 5, TOTAL, LABEL)


def slide_07_p1223_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 转化", "洛谷 P1223：排队接水（两个必注意的细节）")

    add_card(s, 64, 160, 560, 286, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目要求（`n ≤ 1000`）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 198, [
        "第 `i` 个人接水时间为 `T_{i}`（时间相等时按编号从小到大排）。",
        "第一行输出**最优排队顺序的原始编号**。",
        "第二行输出**平均等待时间**，精确到小数点后 **2 位**。",
    ], size=17, space_after=14)

    add_card(s, 656, 160, 560, 286, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 184, 504, 30, "算总等待时间的最快公式！", size=20, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 684, 228, 504, 184,
        "排完序后，第 `i` 个人（1-indexed）正在接水时：\n"
        "他后面刚好还站着 **`n - i`** 个人在干等他！\n"
        "所以总等待时间直接累加：\n"
        "**`tot += a[i].t * (n - i);`**\n"
        "（记得 `a[i].t` 和 `tot` 全开 **`long long`**！）",
        size=16.5, color=T.TEXT, line_spacing=1.55,
    )

    add_callout(s, 64, 484, 1152, 126, "C++ 保留 2 位小数固定写法：\n`cout << fixed << setprecision(2) << (double)tot / n << '\\n';`（需要 `<iomanip>` 或万能头 `<bits/stdc++.h>`）", tone="sky", size=17.5)
    add_footer(s, 6, TOTAL, LABEL)


def slide_08_p1223_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "P1223 完整 C++17 代码")

    add_code_box(
        s, 64, 152, 560, P1223_CODE[:16],
        title="p1223_struct.cpp", hl_lines=[5, 10, 13, 14],
        size_px=13.8, line_h_px=21.2, head_h=28, pad_y=10,
    )
    add_code_box(
        s, 648, 152, 568, P1223_CODE[16:],
        title="p1223_main.cpp", hl_lines=[9, 14, 16, 17],
        size_px=13.8, line_h_px=20.0, head_h=28, pad_y=10, start_ln=17,
    )

    add_callout(s, 64, 588, 1152, 56, "样例核对（10 人）：输出 `3 2 7 8 1 4 9 6 10 5` 与 `291.90` （正确）  |  复杂度：`O(n log n)`", tone="mint", size=16.5)
    add_footer(s, 7, TOTAL, LABEL)


def slide_09_interval_wrong(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 区间贪心模型一", "最多不相交区间：为什么按左端点或长度排都是错的？")

    add_card(s, 64, 162, 560, 326, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 188, 500, 30, "错误想法 A：按左端点 `l` 升序选", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    _bar(s, 100, 240, 480, 38, "[1, 10] 超长区间占满整天！（只选了 1 个）", "pink")
    _bar(s, 140, 294, 120, 34, "[2, 4]", "mint")
    _bar(s, 290, 294, 120, 34, "[5, 7]", "mint")
    _bar(s, 440, 294, 120, 34, "[8, 10]", "mint")
    add_text(s, 94, 356, 500, 106, "反例：第一条虽然最早开始，但拖得太久，\n把后面 3 条短区间全挡死了！\n**最优解明明是 3 条，按 `l` 排只选到 1 条！**", size=16.5, color=T.TEXT, line_spacing=1.55)

    add_card(s, 656, 162, 560, 326, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 686, 188, 500, 30, "错误想法 B：按区间长度 `r - l` 升序选", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    _bar(s, 868, 240, 136, 38, "[4, 6] 最短!", "amber")
    _bar(s, 720, 294, 210, 34, "[1, 5] 绿解1", "mint")
    _bar(s, 944, 294, 210, 34, "[5, 9] 绿解2", "mint")
    add_text(s, 686, 356, 500, 106, "反例：最短的 `[4, 6]` 刚好骑在两条大区间\n的接缝正中间，把它选了两条都废掉！\n**最优解是 2 条，按长度排只选到 1 条！**", size=16.5, color=T.TEXT, line_spacing=1.55)

    add_callout(s, 64, 524, 1152, 96, "正确钥匙只有一把：**按右端点 `r` 升序排序！**\n每选一个**结束得最早**的区间，就能给后面留下最大的空闲时间轴！", tone="mint", size=18)
    add_footer(s, 8, TOTAL, LABEL)


def slide_10_interval_proof(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 正确性证明", "为什么按“右端点升序”一定能选出最多？")

    add_card(s, 64, 164, 1152, 260, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 188, 1088, 28, "替换论证：把最优解的第一条，换成结束最早的那一条 `g_{1}`！", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 410, 232, 410, 360, color=T.TONES["mint"]["strong"], width_px=2.2, dash=True)
    _bar(s, 150, 240, 260, 44, "贪心第 1 条 g_{1}（结束最靠左）", "mint")
    _bar(s, 230, 304, 320, 44, "假设某最优解第 1 条 opt_{1}", "violet")
    _bar(s, 584, 304, 210, 44, "opt_{2}", "sky")
    _bar(s, 818, 304, 260, 44, "opt_{3}", "sky")
    add_text(s, 96, 368, 1088, 40, "因为 `g_{1}` 的右端点 `≤ opt_{1}` 的右端点，所以把 `opt_{1}` 替换成 `g_{1}`，**绝不会和 `opt_{2}, opt_{3}` 冲突！**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 456, 1152, 168, tone="sky", radius=16)
    add_text(s, 96, 480, 1088, 28, "数学归纳下去，每一步都不吃亏：", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 96, 520, 1088, 80,
        "1. 选完 `g_{1}` 后，剩下的问题就是“在 `[g_{1}.r, +∞)` 里继续选最多不相交区间” —— 规模变小了，结构一模一样。\n"
        "2. 只要维护一个变量 `lastR` 记录**上一场已选活动的结束时间**，遇 `s[i].l >= lastR` 就立刻选下并更新 `lastR = s[i].r`！",
        size=17, color=T.TEXT, line_spacing=1.55,
    )
    add_footer(s, 9, TOTAL, LABEL)


def slide_11_interval_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 手推全过程", "按右端点排完序后，逐条检查 `l >= lastR`")

    add_table(
        s, 64, 160, 1152, 344,
        headers=["检查序号", "区间 `[l, r]`", "当前 `lastR`", "判断 `l >= lastR`", "决策", "更新后 `lastR` / `ans`"],
        rows=[
            ["1", "`[0, 2]`", "-1", "`0 >= -1` 成立", "**选中！**", "`lastR = 2`, `ans = 1`"],
            ["2", "`[1, 3]`", "2", "`1 >= 2` 不成立", "丢弃（冲突）", "`lastR = 2`, `ans = 1`"],
            ["3", "`[2, 4]`", "2", "`2 >= 2` 成立", "**选中！**", "`lastR = 4`, `ans = 2`"],
            ["4", "`[3, 6]`", "4", "`3 >= 4` 不成立", "丢弃（冲突）", "`lastR = 4`, `ans = 2`"],
            ["5", "`[4, 7]`", "4", "`4 >= 4` 成立", "**选中！**", "`lastR = 7`, `ans = 3`"],
        ],
        col_widths=[120, 160, 160, 220, 190, 302],
        header_size=15.5, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "pink", "mint", "pink", "mint"],
    )

    add_callout(
        s, 64, 536, 1152, 92,
        "审题小提醒：本题允许**端点相接**（上一场 2 点结束，下一场 2 点开始），所以写 **`>=`**；\n"
        "如果某题规定“不能共用端点”，只需把 `>=` 改成严格 **`>`** 即可！",
        tone="amber", size=17.5,
    )
    add_footer(s, 10, TOTAL, LABEL)


def slide_12_p1803_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1803：凌乱的yyy / 线段覆盖 完整代码")

    add_code_box(
        s, 64, 146, 660, P1803_CODE,
        title="p1803_interval.cpp", hl_lines=[10, 18, 19, 22, 25],
        size_px=13.5, line_h_px=15.8, head_h=26, pad_y=8,
    )

    add_card(s, 754, 152, 462, 224, tone="sky", radius=16)
    add_text(s, 784, 178, 402, 28, "为什么 `lastR` 初值设为 `-1`？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 784, 218, 402, 134,
        "比赛时间从 **`0`** 开始，如果 `lastR` 设 `0` 勉强行，\n"
        "但遇到负数坐标区间就会漏选第一条！\n"
        "若坐标可能到 `-10^9`，直接把 `lastR` 设成 `-2e9` 最稳。",
        size=15.8, color=T.TEXT, line_spacing=1.5,
    )

    add_card(s, 754, 398, 462, 224, tone="mint", radius=16)
    add_text(s, 784, 424, 402, 28, "性能 & 数据规模", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 784, 466, 402, 134, [
        "`n ≤ 10^6`，务必使用 `scanf / printf` 加速读入。",
        "时间复杂度：**`O(n log n)`**（排序占主导）。",
        "样例：`[0,2], [2,4], [1,3]` → 输出 **`2`**。",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 11, TOTAL, LABEL)


def slide_13_model2_points(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 区间贪心模型二", "区间选点：最少放几个点，盖住所有区间？")

    add_card(s, 64, 160, 1152, 290, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 184, 1088, 28, "问题：给 `n` 条闭区间，选最少个点，使得**每条区间里至少包含 1 个点**", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 400, 236, 400, 390, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_line(s, 710, 236, 710, 390, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    _bar(s, 160, 238, 240, 36, "区间 1: [1, 4]", "sky")
    _bar(s, 290, 284, 240, 36, "区间 2: [3, 6]（已含点 4！）", "mint")
    _bar(s, 450, 330, 260, 36, "区间 3: [5, 9]", "sky")
    add_circle(s, 400, 256, 10, fill=T.TONES["pink"]["strong"], border=T.WHITE, border_w=2)
    add_text(s, 360, 394, 80, 24, "点 1 = 4", size=13.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_circle(s, 710, 348, 10, fill=T.TONES["pink"]["strong"], border=T.WHITE, border_w=2)
    add_text(s, 670, 394, 80, 24, "点 2 = 9", size=13.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 760, 246, 416, 140, "策略：**同样按右端点 `r` 升序！**\n若当前区间还没被上一个点覆盖（`s[i].l > lastP`），就在它的**最右端 `s[i].r`** 放一个新点！", size=16.5, color=T.TONES["violet"]["text"], bold=True, line_spacing=1.55, valign=MSO_ANCHOR.MIDDLE)

    add_code_box(
        s, 64, 474, 620,
        [
            "sort(s + 1, s + n + 1, cmp); // 按右端点 r 升序",
            "int ans = 0, lastP = -2e9;",
            "for (int i = 1; i <= n; i++)",
            "    if (s[i].l > lastP)      // 还没被点盖住",
            "        ans++, lastP = s[i].r;",
        ],
        title="interval_points.cpp (核心模板)", hl_lines=[4, 5],
        size_px=14.4, line_h_px=22.0, head_h=26, pad_y=9, show_ln=False,
    )
    add_callout(
        s, 712, 474, 504, 152,
        "对偶结论：**最少点数 = 最多不相交区间数！**\n"
        "闭区间端点重合算已覆盖，\n"
        "所以判断只比 P1803 少一个 `=`（**`>`**）！",
        tone="violet", size=16,
    )
    add_footer(s, 12, TOTAL, LABEL)


def slide_14_model3_cover(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 区间贪心模型三", "区间覆盖：用最少区间，严丝合缝盖住 `[0, T]`！")

    add_card(s, 64, 160, 1152, 232, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 96, 182, 1088, 28, "目标轴 `[0, 10]`：从左端 `cur = 0` 出发，每次在能接上的区间里**挑右端点最远 `far` 的！**", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 140, 344, 1140, 344, color=T.TEXT_MUTED, width_px=2.2)
    add_text(s, 120, 352, 40, 24, "0", size=14, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)
    add_text(s, 420, 352, 40, 24, "3", size=14, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)
    add_text(s, 520, 352, 40, 24, "4", size=14, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)
    add_text(s, 820, 352, 40, 24, "7", size=14, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)
    add_text(s, 1120, 352, 40, 24, "10", size=14, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)

    _bar(s, 140, 222, 300, 32, "[0, 3] 短，不选", "slate")
    _bar(s, 140, 262, 400, 32, "第 1 选: [0, 4]（最远！）", "mint")
    _bar(s, 640, 262, 500, 32, "第 3 选: [5, 10]（覆盖到终点！）", "violet")
    _bar(s, 340, 302, 500, 32, "第 2 选: [2, 7]（l ≤ 4 中最远）", "sky")

    add_card(s, 64, 424, 560, 198, tone="amber", radius=16)
    add_text(s, 94, 450, 500, 28, "排序规则和前两个模型相反！", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 492, 500, 110, [
        "区间覆盖必须按**左端点 `l` 升序**排序！",
        "维护已覆盖终点 `cur`，在所有 `l ≤ cur` 里找 `max(r)`。",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 656, 424, 560, 198, tone="pink", radius=16)
    add_text(s, 686, 450, 500, 28, "什么时候判定“无解”？", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 686, 492, 500, 110, [
        "扫完所有接得上的区间，发现 `far == cur`（寸步未进）！",
        "说明中间出现了**断层空隙**，立刻输出 `-1`。",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)
    add_footer(s, 13, TOTAL, LABEL)


def slide_15_cover_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 模型三代码", "连续区间 `[0, T]` 覆盖完整 C++17 模板")

    add_code_box(
        s, 64, 150, 560, COVER_CODE[:19],
        title="cover_init.cpp", hl_lines=[10, 18, 19],
        size_px=13.8, line_h_px=20.0, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 150, 568, COVER_CODE[19:],
        title="cover_greedy.cpp", hl_lines=[4, 6, 9, 14, 15],
        size_px=13.8, line_h_px=20.0, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 594, 1152, 52, "复杂度：双指针 `i` 只往右走不回头 → `while` 循环均摊 `O(n)`，总时间复杂度 **`O(n log n)`**！", tone="mint", size=16.5)
    add_footer(s, 14, TOTAL, LABEL)


def slide_16_three_models_table(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 三大模型速查", "一张表彻底分清“区间贪心三大模型”")

    add_table(
        s, 64, 162, 1152, 336,
        headers=["模型名称", "优化目标", "排序关键字", "核心判断 & 维护变量", "无解判定"],
        rows=[
            ["区间调度 (P1803)", "选最多**互不重叠**区间", "**右端点 `r` 升序**", "`if (l >= lastR)` 选并更新 `lastR = r`", "不会无解"],
            ["区间选点", "选最少点覆盖所有区间", "**右端点 `r` 升序**", "`if (l > lastP)` 放点并更新 `lastP = r`", "不会无解"],
            ["区间覆盖", "选最少区间盖住 `[0, T]`", "**左端点 `l` 升序**", "在 `l ≤ cur` 中挑最大 `r` 推进 `cur`", "`far == cur` → `-1`"],
        ],
        col_widths=[210, 230, 200, 342, 170],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["mint", "violet", "amber"],
    )

    add_callout(
        s, 64, 534, 1152, 92,
        "巧记口诀：**挑互不冲突 / 放最少点 → 按右端点排；拼起来盖满整段 → 按左端点排！**\n"
        "若是整数网格点覆盖（如 `[1, 3]` 与 `[4, 6]` 算无缝衔接），把判断改成 `l <= cur + 1` 即可。",
        tone="sky", size=17,
    )
    add_footer(s, 15, TOTAL, LABEL)


def slide_17_how_to_verify(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 考场实战心法", "怎么判断自己想的贪心对不对？三步排雷！")

    steps = [
        ("1", "找极小反例", "sky", "拿 3~4 个数、刻意构造\n“大数夹小数”“长区间压短区间”\n去狠狠攻击自己的策略！", 64),
        ("2", "尝试证明", "mint", "能不能用**邻项交换**或\n**替换论证**说明“不按我这么选\n只会更差不会更好”？", 460),
        ("3", "小数据暴力对拍", "violet", "如果拿不准，写 15 行暴力\n随机生成 100 组小数据比答案，\n30 秒就能抓出假贪心！", 856),
    ]
    for num, title, tone, desc, x in steps:
        add_card(s, x, 174, 360, 290, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, 202, 308, num, title, tone=tone, r=18, num_size=16, title_size=21)
        add_text(s, x + 26, 274, 308, 152, desc, size=17, color=T.TEXT_SUB, line_spacing=1.6)

    add_callout(s, 64, 502, 1152, 116, "记住：**一个假贪心常常能过题目样例，却在评测机上直接 WA 一片！**\n考场上最值钱的能力，不是写得快，而是**自己能举出反例把假贪心枪毙掉**。", tone="pink", size=17.5)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_greedy_vs_dp(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 选型辨析", "贪心 vs 动态规划 (DP)：考场怎么分？")

    add_table(
        s, 64, 166, 1152, 300,
        headers=["对比维度", "贪心算法", "动态规划（第 24–27 讲）"],
        rows=[
            ["决策方式", "每步直接敲定眼前最优，**不回头**", "综合比较所有可能转移，**全局最优**"],
            ["正确性保障", "需要**局部最优推出全局最优**（易假）", "只要状态转移完整，**一定正确**"],
            ["典型例子", "排队接水、最多不相交区间、合并果子", "任意硬币凑钱、01 背包、带权区间调度"],
            ["时间复杂度", "通常 `O(n)` ~ `O(n log n)`", "通常 `O(n^2)` 或 `O(n × W)`"],
        ],
        col_widths=[200, 476, 476],
        header_size=16.5, cell_size=16,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", None],
    )

    add_callout(s, 64, 504, 1152, 118, "排雷心法：**考场想到贪心先举小反例 / 暴力对拍！** 无权会议靠贪心；每场收益不同的带权区间 → 立刻改用 DP！", tone="violet", size=17)
    add_footer(s, 16, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "贪心算法最常见的 6 个失误")

    pitfalls = [
        ("1", "没验反例就盲写", "看到“最少/最多”就猜贪心，没用 `{1,3,4}` 排雷易 WA。", "pink"),
        ("2", "区间排序键选错", "调度/选点该按 `r` 升序却按 `l` 排；覆盖该按 `l` 排却按 `r` 排。", "amber"),
        ("3", "端点相接符号写错", "看清题目“重合算不算冲突”，仔细决定写 `>=` 还是 `>`。", "pink"),
        ("4", "排完序丢了原编号", "像 P1223 需输出原顺序编号，务必用 `struct` 把 `id` 绑定。", "amber"),
        ("5", "等待时间漏乘 `n - i`", "总等待时间要乘后面等他的人数，且累加必须开 **`long long`**。", "violet"),
        ("6", "区间覆盖漏判无解", "当 `far == cur` 说明有断层，立刻输出 `-1` 防死循环。", "sky"),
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


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 总结与练习", "一页回顾第 8 讲 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲核心笔记", size=21, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**核心警觉**：贪心不是万能的，动笔前先想反例。",
        "**邻项交换**：比较 `(A, B)` 与 `(B, A)` 推出排序 `cmp`。",
        "**区间调度 / 选点**：按右端点 `r` 升序，早结束优先。",
        "**区间覆盖**：按左端点 `l` 升序，在可衔接里挑最远 `r`。",
        "**辨析**：无权区间靠贪心，带权区间靠动态规划。",
    ], size=17, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "洛谷课后必刷题单", size=21, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1223", "排队接水", "邻项交换 + `ll`"],
            ["P1803", "线段覆盖", "区间调度模板"],
            ["P1094", "纪念品分组", "排序 + 首尾配对"],
            ["P2240", "部分背包问题", "性价比降序贪心"],
            ["P1090", "合并果子", "哈夫曼贪心（预告堆）"],
        ],
        col_widths=[96, 198, 210],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 9 讲）：**二分查找与二分答案**", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "口诀：调度选点排右端，覆盖整段排左端；不确定对错先找反例！", tone="mint", size=17)
    add_footer(s, 18, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_04_counterexample,
        slide_05_exchange_arg,
        slide_06_queue_water_proof,
        slide_07_p1223_intro,
        slide_08_p1223_code,
        slide_09_interval_wrong,
        slide_10_interval_proof,
        slide_11_interval_trace,
        slide_12_p1803_code,
        slide_13_model2_points,
        slide_14_model3_cover,
        slide_15_cover_code,
        slide_16_three_models_table,
        slide_18_greedy_vs_dp,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
