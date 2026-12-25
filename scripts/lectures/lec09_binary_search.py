"""生成第 9 讲 PPTX：二分查找与二分答案（CinnamoFan 天空浅蓝白主题，20 页）."""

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
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 18
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 9 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "09-二分查找与二分答案.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P2249_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    scanf(\"%d%d\", &n, &m);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &a[i]);",
    "    while (m--)",
    "    {",
    "        int q;",
    "        scanf(\"%d\", &q);",
    "        int l = 1, r = n, best = -1;",
    "        while (l <= r)",
    "        {",
    "            int mid = l + (r - l) / 2;",
    "            if (a[mid] >= q)",
    "            {",
    "                best = mid;",
    "                r = mid - 1;",
    "            }",
    "            else",
    "                l = mid + 1;",
    "        }",
    "        if (best != -1 && a[best] == q)",
    "            printf(\"%d%c\", best, m ? ' ' : '\\n');",
    "        else",
    "            printf(\"-1%c\", m ? ' ' : '\\n');",
    "    }",
    "    return 0;",
    "}",
]

P1873_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "typedef long long ll;",
    "int n;",
    "ll m, h[Maxn + 5];",
    "bool check(ll mid)",
    "{",
    "    ll sum = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        if (h[i] > mid)",
    "            sum += h[i] - mid;",
    "    return sum >= m;",
    "}",
    "int main()",
    "{",
    "    scanf(\"%d%lld\", &n, &m);",
    "    ll maxH = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        scanf(\"%lld\", &h[i]);",
    "        maxH = max(maxH, h[i]);",
    "    }",
    "    ll l = 0, r = maxH, best = 0;",
    "    while (l <= r)",
    "    {",
    "        ll mid = l + (r - l) / 2;",
    "        if (check(mid))",
    "        {",
    "            best = mid;",
    "            l = mid + 1;",
    "        }",
    "        else",
    "            r = mid - 1;",
    "    }",
    "    printf(\"%lld\\n\", best);",
    "    return 0;",
    "}",
]

ROPE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10005",
    "using namespace std;",
    "int n, k;",
    "double a[Maxn + 5];",
    "bool check(double len)",
    "{",
    "    if (len == 0)",
    "        return true;",
    "    long long cnt = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        cnt += (long long)(a[i] / len);",
    "    return cnt >= k;",
    "}",
    "int main()",
    "{",
    "    cin >> n >> k;",
    "    double maxL = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        maxL = max(maxL, a[i]);",
    "    }",
    "    double l = 0, r = maxL;",
    "    for (int t = 0; t < 100; t++)",
    "    {",
    "        double mid = (l + r) / 2.0;",
    "        if (check(mid))",
    "            l = mid;",
    "        else",
    "            r = mid;",
    "    }",
    "    cout << fixed << setprecision(2) << l << '\\n';",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 09 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "二分查找与\n二分答案", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Binary Search & Binary Search on Answer", size=19.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "一套永不死循环的 `while (l <= r) + best` 万能模板，\n从查有序数组一路飞跃到“把答案猜出来验证”！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "单调性本质", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "二分答案四步", tone="mint", size=15)
    add_chip(s, 408, 536, 158, 38, "实数 100 次", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：0 0 0 1 1 1 1 单调判定条
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 212, 406, 24, "找到 `0` 和 `1` 之间的唯一分界点！", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 272, ["0", "0", "0", "1", "1", "1", "1"],
        cell_w=48, cell_h=50, gap=8,
        indices=["", "", "", "best", "", "", ""],
        tones=["pink", "pink", "pink", "mint", "sky", "sky", "sky"], size=20,
        center_in=(742, 470),
    )
    add_text(s, 774, 340, 406, 26, "每次切中点 `mid`，**瞬间扔掉一半不可能区域！**", size=15, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 388, 390, 92, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.3, radius=14)
    add_text(s, 796, 398, 362, 72, "`while (l <= r)` 严格收缩\n`best = mid; r = mid - 1;` → **绝不死循环！**", size=15, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_chip(s, 796, 514, 362, 38, "配套洛谷：P2249 查找 · P1873 砍树 · 切绳子", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "单调性的真正本质", "明白二分不止能查有序数组，\n只要满足“左假右真 / 左真右假”都能用！", "sky", 64, 158),
        ("02", "永不死循环统一模板", "彻底告别 `l = mid` 死循环噩梦，\n背熟一套 `while (l <= r)` + `best`。", "violet", 656, 158),
        ("03", "二分答案（重点！）", "把“求最大/最小”变成“猜一个值判定行不行”，\n拿下经典的 P1873 砍树。", "mint", 64, 348),
        ("04", "实数二分固定 100 次", "绕开浮点误差死循环陷阱，\n优雅解决切绳子等小数答案题。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "竞赛名言：**二分的难度不在模板，而在于看出“这题答案居然可以二分”！**", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_guess_number(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 二分直觉", "从猜数字到 `O(log n)`：10 亿个数只需猜 30 次！")

    add_card(s, 64, 162, 1152, 198, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 188, 1088, 28, "游戏：我心里想了一个 `1 ~ 100` 的整数，每次你猜一个，我告诉你“大了 / 小了 / 对了”", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    boxes = [
        ("第 1 猜：50", "大了 → 扔掉 50~100", "剩 49 个", "sky", 110),
        ("第 2 猜：25", "小了 → 扔掉 1~25", "剩 24 个", "violet", 404),
        ("第 3 猜：37", "小了 → 扔掉 26~37", "剩 12 个", "mint", 698),
        ("最多 7 猜", "2^7 = 128 > 100", "必中答案！", "amber", 992),
    ]
    for title, desc, rem, tone, x in boxes:
        add_rect(s, x, 240, 210, 92, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=12)
        add_text(s, x + 8, 248, 194, 28, title, size=16.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 8, 278, 194, 24, desc, size=13.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
        add_text(s, x + 8, 302, 194, 24, rem, size=13.8, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_arrow(s, 326, 286, 398, 286, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 620, 286, 692, 286, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 914, 286, 986, 286, color=T.PRIMARY, width_px=2.2)

    add_table(
        s, 64, 392, 1152, 152,
        headers=["问题规模 `n`", "`100`", "`10^5`", "`10^9`", "`10^{18}`"],
        rows=[
            ["顺序暴力查找（最坏）", "`100` 次", "`10^5` 次", "`10^9` 次（TLE！）", "算到天荒地老"],
            ["二分查找（最坏）", "**`7` 次**", "**`17` 次**", "**`30` 次**", "**`60` 次**"],
        ],
        col_widths=[312, 210, 210, 210, 210],
        header_size=16, cell_size=16,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "mint"],
    )

    add_callout(s, 64, 574, 1152, 58, "核心威力：每次把搜索范围**除以 2**，哪怕范围扩大一亿倍，二分也只多猜二十几次！", tone="sky", size=17)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_monotonicity(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 二分前提", "真正的前提不是“数组有序”，而是**单调性**！")

    add_card(s, 64, 162, 560, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 188, 504, 28, "形态 A：左 `0` 右 `1`（求**最小**的合法 `1`）", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 242, ["0", "0", "0", "1", "1", "1"],
        cell_w=66, cell_h=48, gap=10,
        indices=["", "", "", "答案", "", ""],
        tones=["slate", "slate", "slate", "mint", "sky", "sky"], size=20,
        center_in=(64, 560),
    )
    add_text(s, 92, 316, 504, 62, "例：有序数组里找**第一个 `≥ q`** 的位置、\n“至少需要多少天”完成任务。", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_card(s, 656, 162, 560, 240, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 188, 504, 28, "形态 B：左 `1` 右 `0`（求**最大**的合法 `1`）", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 242, ["1", "1", "1", "0", "0", "0"],
        cell_w=66, cell_h=48, gap=10,
        indices=["", "", "答案", "", "", ""],
        tones=["sky", "sky", "mint", "slate", "slate", "slate"], size=20,
        center_in=(656, 560),
    )
    add_text(s, 684, 316, 504, 62, "例：P1873 砍树锯片**最高**设多少、\n切绳子每段**最长**切多少。", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_card(s, 64, 434, 1152, 192, tone="pink", radius=16)
    add_text(s, 96, 460, 1088, 28, "反例：什么时候**不能**二分？", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 96, 502, 1088, 30, "如果判定结果像 **`[1, 0, 1, 0, 1]`** 或 **`[0, 1, 0, 1]`** 这样来回震荡：", size=17, color=T.TEXT)
    add_text(s, 96, 540, 1088, 60, "看到 `mid` 是 `0` 时，你根本不知道答案在左边还是右边，**无法安全扔掉任何一半！**", size=17, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_why_loop(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 告别死循环", "为什么新手写二分，十次有八次会死循环？")

    add_card(s, 64, 164, 560, 326, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 190, 504, 30, "常见翻车写法：`while (l < r)` + `l = mid`", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 92, 236, 504,
        [
            "while (l < r)",
            "{",
            "    int mid = (l + r) / 2; // 向下取整!",
            "    if (check(mid)) l = mid;",
            "    else r = mid - 1;",
            "}",
        ],
        title="infinite_loop_bug.cpp", hl_lines=[3, 4],
        size_px=14.4, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )
    add_text(s, 92, 422, 504, 52, "当 `l = 4, r = 5` 时，`mid = 4`！\n若 `check(4)` 为真，**`l` 还是 `4`，原地死循环！**", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 656, 164, 560, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 190, 504, 30, "推荐零失误写法：`while (l <= r)` + `best`", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 236, 504,
        [
            "while (l <= r)",
            "{",
            "    int mid = l + (r - l) / 2;",
            "    if (check(mid)) { best = mid; l = mid + 1; }",
            "    else r = mid - 1;",
            "}",
        ],
        title="safe_binary_search.cpp", hl_lines=[4, 5],
        size_px=14.0, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )
    add_text(s, 684, 422, 504, 52, "无论走哪条分支，区间长度**严格至少减 1**！\n**数学上 100% 不可能死循环！**", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_callout(s, 64, 524, 1152, 96, "额外好处：不用纠结最后该输出 `l` 还是 `r` 还是 `l - 1` —— **答案永远稳稳躺在 `best` 里！**\n而且 `l + (r - l) / 2` 还能顺手防止 `l + r` 溢出 `int`！", tone="sky", size=17.5)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_unified_template(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 万能双模板", "只需记住一句话：合法就存 `best`，然后往更好的方向挤！")

    add_card(s, 64, 162, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_chip(s, 92, 188, 250, 32, "模板 1：找最小合法值", tone="sky", size=15)
    add_text(s, 356, 188, 240, 32, "0 0 0 [1] 1 1", size=15.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_code_box(
        s, 92, 238, 504,
        [
            "int best = -1; // 无解哨兵",
            "while (l <= r)",
            "{",
            "    int mid = l + (r - l) / 2;",
            "    if (check(mid))",
            "    {",
            "        best = mid;   // 记下可行解",
            "        r = mid - 1;  // 往左挤找更小",
            "    }",
            "    else",
            "        l = mid + 1;",
            "}",
        ],
        title="find_first_true.cpp", hl_lines=[7, 8],
        size_px=14.4, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_card(s, 656, 162, 560, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_chip(s, 684, 188, 250, 32, "模板 2：找最大合法值", tone="mint", size=15)
    add_text(s, 948, 188, 240, 32, "1 1 [1] 0 0 0", size=15.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_code_box(
        s, 684, 238, 504,
        [
            "int best = -1; // 无解哨兵",
            "while (l <= r)",
            "{",
            "    int mid = l + (r - l) / 2;",
            "    if (check(mid))",
            "    {",
            "        best = mid;   // 记下可行解",
            "        l = mid + 1;  // 往右挤找更大",
            "    }",
            "    else",
            "        r = mid - 1;",
            "}",
        ],
        title="find_last_true.cpp", hl_lines=[7, 8],
        size_px=14.4, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 594, 1152, 52, "看出来了吗？两个模板**只差一行**：想找更小就 **`r = mid - 1`**，想找更大就 **`l = mid + 1`**！", tone="amber", size=17)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 手推二分过程", "在 `[1, 3, 3, 3, 5, 7]` 中找第一个 `≥ 3` 的下标")

    add_array_strip(
        s, 0, 186, ["1", "3", "3", "3", "5", "7"],
        cell_w=92, cell_h=48, gap=14,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6"],
        tones=["slate", "mint", "sky", "sky", "sky", "sky"], size=21,
        center_in=(64, 1152),
    )

    add_table(
        s, 64, 260, 1152, 268,
        headers=["轮次", "区间 `[l, r]`", "`mid`", "`a[mid]`", "`a[mid] >= 3`?", "动作 & 最新 `best`"],
        rows=[
            ["第 1 轮", "`[1, 6]`", "3", "3", "**是**", "`best = 3`，往左挤 `r = 2`"],
            ["第 2 轮", "`[1, 2]`", "1", "1", "否", "往右找 `l = 2`"],
            ["第 3 轮", "`[2, 2]`", "2", "3", "**是**", "`best = 2`，往左挤 `r = 1`"],
            ["结束", "`[2, 1]`", "-", "-", "`l > r` 退出", "返回 **`best = 2`** （正确）"],
        ],
        col_widths=[120, 160, 110, 130, 190, 442],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", "amber"],
    )

    add_callout(s, 64, 558, 1152, 68, "关键细节：当 `q = 6`（数组里**没有** 6）时，`best` 会停在 `5`（`a[5] = 7 ≥ 6`），所以最后必须检查 **`a[best] == q`**！", tone="pink", size=16.5)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p2249_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P2249：【深基13.例1】查找 完整代码")

    add_code_box(
        s, 64, 150, 560, P2249_CODE[:16],
        title="p2249_input.cpp", hl_lines=[8, 15, 16],
        size_px=13.8, line_h_px=20.6, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 150, 568, P2249_CODE[16:],
        title="p2249_search.cpp", hl_lines=[2, 5, 6, 11],
        size_px=13.8, line_h_px=19.8, head_h=28, pad_y=8, start_ln=17,
    )

    add_callout(s, 64, 588, 1152, 54, "`n ≤ 10^6, m ≤ 10^5` → 用 `scanf / printf`，总时间 **`O(m log n)`**！样例：`1 3 6` → 输出 **`1 2 -1`**。", tone="mint", size=16.5)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_stl_bounds(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · STL 快捷工具", "考场偷懒：`lower_bound` 与 `upper_bound`")

    add_table(
        s, 64, 164, 1152, 234,
        headers=["函数调用（1-indexed 有序数组 `a[1..n]`）", "返回位置含义", "示例（`a = [1, 3, 3, 3, 5]`，`q = 3`）"],
        rows=[
            ["`lower_bound(a + 1, a + n + 1, q) - a`", "第一个 **`≥ q`** 的下标", "返回 **`2`**（找不到返回 `n + 1`）"],
            ["`upper_bound(a + 1, a + n + 1, q) - a`", "第一个 **`> q`** 的下标", "返回 **`5`**（找不到返回 `n + 1`）"],
            ["`upper_bound - lower_bound`", "等于 **`q`** 的元素个数！", "`5 - 2 =` **`3`** 个！"],
        ],
        col_widths=[450, 320, 382],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "violet", "mint"],
    )

    add_card(s, 64, 434, 560, 186, tone="amber", radius=16)
    add_text(s, 94, 460, 500, 28, "使用前必查 2 件事", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 502, 500, 100, [
        "数组必须**升序排列**，否则结果完全错乱。",
        "查“是否真等于 `q`”：务必判 **`pos <= n && a[pos] == q`**！",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 656, 434, 560, 186, tone="sky", radius=16)
    add_text(s, 686, 460, 500, 28, "那为什么还要学手写模板？", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 686, 502, 500, 100, [
        "`lower_bound` 只能查**现成的数组**！",
        "碰到没有数组的**“二分答案”**，必须手写 `while (l <= r)`！",
    ], size=16.5, space_after=10)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_bs_answer_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 二分答案（核心飞跃）", "直接求太难？那就**猜一个答案 `mid`** 来验证！")

    add_card(s, 64, 162, 1152, 178, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 184, 1088, 28, "识别信号：题目一旦出现这三类问法，立刻警铃大作——**十有八九是二分答案！**", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_chip(s, 96, 232, 320, 48, "1. 求“最大的最小值”", tone="sky", size=17)
    add_chip(s, 460, 232, 320, 48, "2. 求“最小的最大值”", tone="mint", size=17)
    add_chip(s, 824, 232, 356, 48, "3. 求“至少/至多需要多少 X”", tone="amber", size=17)
    add_text(s, 96, 294, 1088, 28, "经典思路反转：“最优解 `X` 到底是多少？” → **“假设答案是 `mid`，请问能不能做到？”**", size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 解题四步法
    steps = [
        ("1", "定范围 `[l, r]`", "答案最小和最大\n可能到多少？", "sky", 64),
        ("2", "验单调性", "是不是一边全行、\n一边全不行？", "violet", 358),
        ("3", "写 `check(mid)`", "假设答案是 `mid`，\nO(n) 判合不合法。", "mint", 652),
        ("4", "套 `best` 模板", "找最大就 `l=mid+1`，\n找最小就 `r=mid-1`。", "amber", 946),
    ]
    for num, title, desc, tone, x in steps:
        add_card(s, x, 376, 270, 240, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 404, 226, num, title, tone=tone, r=16, num_size=14.5, title_size=18.5)
        add_text(s, x + 24, 468, 222, 114, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.55)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p1873_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 转化", "洛谷 P1873：砍树（最经典的二分答案入门题）")

    add_card(s, 64, 158, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 30, "题目描述（`n ≤ 10^6, m ≤ 2 × 10^9`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 174, [
        "有 `n` 棵树，高度为 `h[1..n]`。",
        "设定一个锯片高度 `H`，所有比 `H` 高的树会砍掉超过 `H` 的部分。",
        "要至少拿到 **`m` 米**木头，求锯片 **`H` 最高能设多少**？",
    ], size=16.5, space_after=12)

    add_card(s, 656, 158, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 30, "单调性分析（为什么能二分？）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 684, 228, 504, 92, "• 锯片 `mid` **越低** → 砍到的木头越多 → 更容易 `≥ m`（`1`）\n• 锯片 `mid` **越高** → 砍到的木头越少 → 更难 `≥ m`（`0`）", size=16, color=T.TEXT, line_spacing=1.62)
    add_array_strip(
        s, 0, 336, ["1", "1", "1", "0", "0", "0"],
        cell_w=64, cell_h=44, gap=8,
        tones=["sky", "sky", "mint", "slate", "slate", "slate"], size=18,
        center_in=(656, 560),
    )

    add_card(s, 64, 452, 560, 166, tone="sky", radius=14)
    add_text(
        s, 88, 464, 512, 142,
        "套入四步法：\n"
        "1. 范围：`l = 0, r = max(h[i])`\n"
        "2. `check(mid)` 判总木头 `≥ m`（`sum` 开 `ll`）\n"
        "3. `111000` 找最大 → `best = mid; l = mid + 1;`",
        size=16, color=T.PRIMARY_DARK, bold=True, line_spacing=1.52, valign=MSO_ANCHOR.MIDDLE,
    )
    add_code_box(
        s, 656, 452, 560,
        [
            "bool check(ll mid)",
            "{",
            "    ll sum = 0;",
            "    for (int i = 1; i <= n; i++)",
            "        if (h[i] > mid) sum += h[i] - mid;",
            "    return sum >= m;",
            "}",
        ],
        title="p1873_check_core.cpp", hl_lines=[5, 6],
        size_px=13.8, line_h_px=17.4, head_h=24, pad_y=6, show_ln=False,
    )
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p1873_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "P1873 砍树完整 C++17 代码")

    add_code_box(
        s, 64, 144, 560, P1873_CODE[:16],
        title="p1873_check.cpp", hl_lines=[7, 9, 13],
        size_px=13.8, line_h_px=20.4, head_h=26, pad_y=8,
    )
    add_code_box(
        s, 648, 144, 568, P1873_CODE[16:],
        title="p1873_main.cpp", hl_lines=[8, 12, 14, 15],
        size_px=13.8, line_h_px=18.2, head_h=26, pad_y=8, start_ln=17,
    )

    add_callout(s, 64, 602, 1152, 48, "样例验算：`n = 4, m = 7`, `h = [20, 15, 10, 17]` → 设 `H = 15` 得 `5 + 0 + 0 + 2 = 7` → 输出 **`15`** （正确）！", tone="mint", size=16.5)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_real_bs(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 实数二分", "没有 `+ 1 / - 1` 的小数二分，怎么保证永不死循环？")

    add_card(s, 64, 164, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 192, 500, 30, "容易卡死：`while (r - l > 1e-8)`", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 240, 500, 180, [
        "`double` 只有约 15 位有效数字！",
        "如果答案本身达到 `10^9`，相邻两个 `double` 间距已经 `> 10^{-8}`！",
        "此时 `(l + r) / 2` 永远等于 `l` 或 `r` → **当场死循环 TLE！**",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 164, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 192, 500, 30, "考场神技：固定循环 **100 次**！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 238, 500,
        [
            "for (int t = 0; t < 100; t++)",
            "{",
            "    double mid = (l + r) / 2.0;",
            "    if (check(mid)) l = mid;",
            "    else r = mid;",
            "}",
        ],
        title="real_binary_search.cpp", hl_lines=[1, 4, 5],
        size_px=14.6, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 492, 1152, 126, "算一笔账：每循环 1 次区间缩小一半；循环 **100 次** 后区间宽度缩到原来的 **`1 / 2^{100} ≈ 10^{-30}`**！\n精度比任何题目的要求都高一万倍，而且**绝对不会死循环！**", tone="sky", size=18)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_rope_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 转化", "经典实数二分：切绳子（保留 2 位小数）")

    add_card(s, 64, 160, 560, 286, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目描述", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 198, [
        "有 `n` 条绳子，长度分别为 `a[1..n]`（小数）。",
        "需要从中切出 **`k` 条等长**的绳子（不能拼接）。",
        "求每条绳子**最长**能有多长？（样例：`4 11`，`8.02 7.43 4.57 5.39` → **`2.00`**）",
    ], size=16.5, space_after=12)

    add_card(s, 656, 160, 560, 286, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 184, 504, 30, "`check(len)` 怎么写？", size=20, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 684, 228, 504, 198, [
        "每根绳子能切出 `floor(a[i] / len)` 段完整绳子。",
        "累加总段数 `cnt += (long long)(a[i] / len);`。",
        "判断 **`cnt >= k`**！越短切出的越多 → 单调性成立（`111000`）。",
    ], size=16.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_callout(s, 64, 484, 1152, 126, "细节提醒：二分结束时 `l` 与 `r` 几乎相等，注意 **`check(0)`** 要特判防除零；\n若某题（如 POJ 1064）严格要求“向下截断”而非四舍五入，可输出 `floor(l * 100) / 100`。", tone="amber", size=17)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_rope_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 代码", "切绳子（实数二分 100 次）完整 C++17 代码")

    add_code_box(
        s, 64, 150, 560, ROPE_CODE[:16],
        title="rope_check.cpp", hl_lines=[6, 8, 12, 13],
        size_px=13.8, line_h_px=20.6, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 150, 568, ROPE_CODE[16:],
        title="rope_main.cpp", hl_lines=[9, 11, 13, 15],
        size_px=13.8, line_h_px=20.0, head_h=28, pad_y=8, start_ln=17,
    )

    add_callout(s, 64, 594, 1152, 52, "时间复杂度：`O(100 × n)`（常数很小，万条绳子不到 1ms）  |  样例输出：**`2.00`**", tone="mint", size=16.5)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_three_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 全景对比表", "整数二分 vs 二分答案 vs 实数二分")

    add_table(
        s, 64, 162, 1152, 344,
        headers=["类型", "二分对象", "循环写法", "边界更新", "代表例题"],
        rows=[
            ["整数二分查找", "有序数组下标 `[1, n]`", "`while (l <= r)` + `best`", "`mid ± 1`（绝不死循环）", "P2249 查找"],
            ["二分答案（整数）", "答案值域 `[lo, hi]`", "`while (l <= r)` + `best`", "`mid ± 1` + `check(mid)`", "P1873 砍树"],
            ["实数二分", "连续区间 `[l, r]`", "`for (t = 0; t < 100; t++)`", "`l = mid` 或 `r = mid`", "切绳子 / 方程求根"],
        ],
        col_widths=[210, 240, 280, 252, 170],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet"],
    )

    add_callout(s, 64, 536, 1152, 92, "黄金法则：整数二分一律 **`± 1` + `best`**，实数二分一律**固定 100 次**！\n定界**宁宽勿窄**（`r = 10^{12}` 也只需 40 步），中点一律写 **`l + (r - l) / 2`** 防溢出！", tone="sky", size=17)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_bs_flow(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 进阶题型", "二分答案最爱考的三大经典套路")

    cards = [
        ("最小值最大化", "如 **P2678 跳石头**", "移走不超过 `M` 块石头，\n让最短跳跃距离**尽可能大**。\n\n`check(d)`：贪心数需要\n移走几块石头，`cnt ≤ M`？", "sky", 64),
        ("最大值最小化", "如 **P1182 数列分段**", "把数组分成不超过 `M` 段，\n让每段和的最大值**尽可能小**。\n\n`check(S)`：贪心往一段里\n塞数，超 `S` 就新开一段！", "mint", 460),
        ("满足条件的最值", "如 **P2440 木材加工**", "把 `n` 根木头切成至少 `k` 段\n等长小段，求**最长**每段长度。\n\n`check(L)`：累加 `a[i] / L`\n判断总段数是否 `≥ k`。", "violet", 856),
    ]
    for title, ex, desc, tone, x in cards:
        add_card(s, x, 164, 360, 344, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 36, 192, 288, 38, title, tone=tone, size=16.5)
        add_text(s, x + 28, 244, 304, 28, ex, size=16, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 28, 290, 304, 186, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.5)

    add_callout(s, 64, 540, 1152, 86, "发现黄金搭档了吗？**“二分答案 + 贪心 `check`”** 是 CSP-J / NOIP 提高组最常出现的组合拳！", tone="amber", size=17.5)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_bounds_design(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 定界技巧", "`l` 和 `r` 的初值怎么定，才不会漏掉答案？")

    add_card(s, 64, 168, 560, 296, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 196, 500, 30, "定 `l`（下界）和 `r`（上界）的黄金法则", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 246, 500, 196, [
        "**宁可宽一点，绝不窄一点！**",
        "因为 `O(log r)` 极慢：`r = 10^9` 只要 **30 步**，`r = 10^{12}` 也只要 **40 步**！",
        "只多 10 次循环，却换来 100% 不漏掉边界答案的安全感！",
    ], size=17, space_after=14)

    add_card(s, 656, 168, 560, 296, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 196, 500, 30, "常见 `r` 设错案例", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 686, 246, 500, 196, [
        "数列分段：最大段和可达 **`n × max(a[i])`**，别只设 `max(a[i])`！",
        "切绳子：答案不会超过最长绳子 `maxL`，别错设成 `minL`（最长那根自己可以切很多段！）。",
        "同时记得 `l` 别设 `1` 如果 **`0`** 也可能是答案（如 P1873）。",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(s, 64, 502, 1152, 116, "顺手防溢出：`int mid = l + (r - l) / 2;` —— 即使 `l = 1.5 × 10^9, r = 2 × 10^9`，也绝不会爆 `int`！", tone="mint", size=18)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "二分查找与二分答案最常见的 6 个坑")

    pitfalls = [
        ("1", "`l = mid` 导致死循环", "用 `while (l <= r)` + `best` 模板，每次 `l = mid + 1` 或 `r = mid - 1`。", "pink"),
        ("2", "`(l + r) / 2` 溢出 `int`", "改成 **`l + (r - l) / 2`** 或直接把 `l, r, mid` 开 `long long`。", "amber"),
        ("3", "右边界 `r` 设得太小", "真正最优解落在了 `r` 外面，导致永远搜不到！宁宽勿窄。", "pink"),
        ("4", "`check` 里累加和爆 `int`", "如 P1873 砍下的木头总量高达 `10^{15}`，`sum` 务必开 `ll`。", "amber"),
        ("5", "实数二分用 `while (r-l>eps)`", "遇到大数精度极限会死循环！改用固定 **`for (t = 0; t < 100; t++)`**。", "violet"),
        ("6", "查存在性忘核对 `a[best]==q`", "二分找到的是第一个 `≥ q` 的位置，不一定等于 `q`，记得核对！", "sky"),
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
    add_header(s, "09 · 总结与练习", "一页回顾第 9 讲 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲核心笔记", size=21, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**前提**：不是“有序”，而是存在 `000111` / `111000` 单调性。",
        "**万能模板**：`while (l <= r)` + `best` + `mid ± 1`，零死循环。",
        "**二分答案**：把最优化变成判定 `check(mid)`，宁宽勿窄。",
        "**实数二分**：固定 100 次循环，精度 `10^{-30}` 绝不卡死。",
        "**STL**：`lower_bound` 找 `≥ q`，`upper_bound` 找 `> q`。",
    ], size=17, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "洛谷课后必刷题单", size=21, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P2249", "查找", "整数二分模板"],
            ["P1873", "砍树", "二分答案入门"],
            ["P2440", "木材加工", "整数版切绳子"],
            ["P1182", "数列分段 II", "最大值最小化"],
            ["P2678", "跳石头", "最小值最大化"],
        ],
        col_widths=[96, 198, 210],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 10 讲）：**双指针与滑动窗口**", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "口诀：见“最大最小”想二分，见“有序单调”用 `best`，实数循环一百次！", tone="mint", size=17)
    add_footer(s, 18, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_guess_number,
        slide_04_monotonicity,
        slide_05_why_loop,
        slide_06_unified_template,
        slide_07_trace,
        slide_08_p2249_code,
        slide_09_stl_bounds,
        slide_10_bs_answer_intro,
        slide_11_p1873_intro,
        slide_12_p1873_code,
        slide_13_real_bs,
        slide_14_rope_intro,
        slide_15_rope_code,
        slide_16_three_compare,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
