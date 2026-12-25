"""生成第 10 讲 PPTX：双指针与滑动窗口（CinnamoFan 天空浅蓝白主题，20 页）."""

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
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 10 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "10-双指针与滑动窗口.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
TWO_SUM_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, target;",
    "    cin >> n >> target;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int l = 1, r = n;",
    "    while (l < r)",
    "    {",
    "        int sum = a[l] + a[r];",
    "        if (sum == target)",
    "        {",
    "            cout << l << ' ' << r << '\\n';",
    "            return 0;",
    "        }",
    "        if (sum < target)",
    "            l++;",
    "        else",
    "            r--;",
    "    }",
    "    cout << -1 << '\\n';",
    "    return 0;",
    "}",
]

LONGEST_SUB_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int cnt[128];",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    int l = 0, ans = 0;",
    "    for (int r = 0; r < (int)s.size(); r++)",
    "    {",
    "        int ch = s[r];",
    "        cnt[ch]++;",
    "        while (cnt[ch] > 1)",
    "        {",
    "            cnt[(int)s[l]]--;",
    "            l++;",
    "        }",
    "        ans = max(ans, r - l + 1);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1638_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "#define Maxm 2005",
    "using namespace std;",
    "int a[Maxn + 5], cnt[Maxm + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int l = 1, have = 0;",
    "    int bestLen = n + 1, ansL = 1, ansR = n;",
    "    for (int r = 1; r <= n; r++)",
    "    {",
    "        if (cnt[a[r]] == 0)",
    "            have++;",
    "        cnt[a[r]]++;",
    "        while (have == m)",
    "        {",
    "            if (r - l + 1 < bestLen)",
    "            {",
    "                bestLen = r - l + 1;",
    "                ansL = l;",
    "                ansR = r;",
    "            }",
    "            cnt[a[l]]--;",
    "            if (cnt[a[l]] == 0)",
    "                have--;",
    "            l++;",
    "        }",
    "    }",
    "    cout << ansL << ' ' << ansR << '\\n';",
    "    return 0;",
    "}",
]

P1102_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    ll c;",
    "    cin >> n >> c;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    sort(a + 1, a + n + 1);",
    "    int L = 1, R = 1;",
    "    ll ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll target = a[i] + c;",
    "        while (L <= n && a[L] < target)",
    "            L++;",
    "        while (R <= n && a[R] <= target)",
    "            R++;",
    "        ans += R - L;",
    "    }",
    "    cout << ans << '\\n';",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 10 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "双指针与\n滑动窗口", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Two Pointers & Sliding Window", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "让两个下标“只前进不回头”，把 `O(n^2)` 暴力\n两重循环压成丝滑的均摊 `O(n)`！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "相向双指针", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "同向滑动窗口", tone="mint", size=15)
    add_chip(s, 408, 536, 158, 38, "快慢与相等段", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：滑动窗口 [l..r]
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 210, 406, 24, "滑动窗口：右端 `r` 扩进来，左端 `l` 弹出去", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 272, ["2", "5", "3", "1", "3", "2", "4"],
        cell_w=48, cell_h=50, gap=8,
        indices=["", "l", "", "", "", "r", ""],
        tones=["slate", "mint", "sky", "sky", "sky", "mint", "slate"], size=19,
        center_in=(742, 470),
    )
    add_text(s, 774, 338, 406, 26, "两个指针总移动次数 `≤ 2n` → **均摊 `O(n)`！**", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 388, 390, 92, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 398, 362, 72, "最长合法：冲突时 `while` 收缩，循环外更新\n最短达标：满足时 `while` 里边更新边收缩！", size=14.8, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_chip(s, 790, 514, 374, 38, "配套：LC 3 · 洛谷 P1638 逛画展 & P1102", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "均摊 O(n) 的本质", "看懂为什么两层循环（`for` 套 `while`）\n竟然只跑了 `≤ 2n` 次！", "sky", 64, 158),
        ("02", "相向双指针夹逼", "有序数组两数之和，每次一步\n排除掉一整行/一整列无效组合。", "violet", 656, 158),
        ("03", "同向滑动窗口两大模板", "彻底区分“最长合法”与“最短达标”：\nLC 3 无重复子串 & P1638 逛画展。", "mint", 64, 348),
        ("04", "快慢指针与相等段计数", "原地去重 + 洛谷 P1102 A-B 数对，\n学会识别双指针失效的反例（负数）！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "本讲也是**模块二（第 6–10 讲 核心基础算法）**的收官之战，学完就能进入数据结构与 STL！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_why_on(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 核心直觉", "为什么 `for` 里套个 `while`，总复杂度却只是 `O(n)`？")

    add_card(s, 64, 162, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 190, 500, 30, "暴力两重循环：每次都“从头重扫”", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 240, 500, 160, [
        "枚举左端点 `l` 后，右端点 `r` **每次都重置回 `l`**。",
        "重复看了无数遍已经看过的区间。",
        "总操作次数 = **`O(n^2)`**（`n = 10^5` 必超时）。",
    ], size=17, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 162, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 190, 500, 30, "双指针：两个下标**只向右走，永不回头！**", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 240, 500, 160, [
        "外层 `for` 让 **`r` 从 `1` 走到 `n`**：最多加 `n` 次。",
        "内层 `while` 让 **`l` 从 `1` 走到 `n`**：最多加 `n` 次！",
        "加起来总移动次数 **`≤ 2n` → 均摊 `O(n)`！**",
    ], size=17, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 464, 1152, 152, "看穿本质：**复杂度的关键不是“有几层循环”，而是“每个变量总共最多走几步”！**\n就像两条毛毛虫在长度 `n` 的树枝上爬，不管怎么交替挪动，只要都不往回爬，总步数永远不超过 `2n`！", tone="sky", size=18)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_three_forms(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 三大形态", "双指针家族全景图：一眼认出该用哪一种")

    cards = [
        ("相向双指针", "l →  ...  ← r", "sky", "从数组**两头往中间**夹逼。\n典型题：有序两数之和、\n盛最多水的容器、判断回文。", "前提：序列有序或对称"),
        ("同向滑动窗口", "l → ... r →", "mint", "维护连续子区间 `[l, r]`，\n右端扩张、左端按需收缩。\n典型题：LC 3、P1638 逛画展。", "前提：窗口性质有单调性"),
        ("快慢指针 / 相等段", "slow / fast", "violet", "两个指针同向不同速前进，\n原地去重、链表找环、\n统计相等段个数（P1102）。", "优点：零额外空间 O(1)"),
    ]
    xs = [64, 460, 856]
    for (title, arrow_txt, tone, desc, tag), x in zip(cards, xs):
        add_card(s, x, 166, 360, 356, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 24, 196, 312, 32, title, size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
        add_rect(s, x + 36, 244, 288, 42, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 44, 244, 272, 42, arrow_txt, size=18, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, x + 28, 308, 304, 126, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.55)
        add_chip(s, x + 38, 456, 284, 38, tag, tone=tone, size=14.5)

    add_callout(s, 64, 556, 1152, 68, "接下来我们逐个击破这三大形态，每个都配极小手推例子和可 AC 的完整 C++17 代码！", tone="amber", size=17)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_opposite_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 形态一：相向双指针", "有序数组找 `a[l] + a[r] == 10`：步步夹逼命中！")

    add_card(s, 64, 160, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_array_strip(
        s, 0, 210, ["1", "3", "4", "6", "8", "11"],
        cell_w=96, cell_h=52, gap=14,
        indices=["l=1", "2", "3", "4", "5", "r=6"],
        tones=["sky", "white", "white", "white", "white", "pink"], size=22,
        center_in=(64, 1152),
    )
    add_text(s, 96, 288, 1088, 86, "为什么 `sum = 1 + 11 = 12 > 10` 时，可以放心 **`r--`** 永不回头？\n因为数组升序！连**最小**的 `a[1] = 1` 配 `a[6] = 11` 都太大了，那 `a[2..5]` 配 `a[6]` 只会更大，**`a[6]` 彻底出局！**\n同理：若 `sum < target`，连**最大**的 `a[r]` 都救不了 `a[l]`，放心 **`l++`**！", size=16.2, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_table(
        s, 64, 412, 1152, 232,
        headers=["步骤", "`l`", "`r`", "`a[l] + a[r]`", "与 `target = 10` 比较", "动作"],
        rows=[
            ["第 1 步", "1", "6", "`1 + 11 = 12`", "`12 > 10`（太大）", "`r--` → `r = 5`"],
            ["第 2 步", "1", "5", "`1 + 8 = 9`", "`9 < 10`（太小）", "`l++` → `l = 2`"],
            ["第 3 步", "2", "5", "`3 + 8 = 11`", "`11 > 10`（太大）", "`r--` → `r = 4`"],
            ["第 4 步", "2", "4", "`3 + 6 = 9`", "`9 < 10`（太小）", "`l++` → `l = 3`"],
            ["第 5 步", "3", "4", "`4 + 6 = 10`", "`10 == 10`（相等）", "**命中！输出 `3 4`**"],
        ],
        col_widths=[120, 90, 90, 260, 280, 312],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "mint"],
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_06_two_sum_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 形态一代码", "有序两数之和（相向双指针）完整 C++17 代码")

    add_code_box(
        s, 64, 152, 650, TWO_SUM_CODE,
        title="two_sum.cpp", hl_lines=[11, 12, 20, 21, 23],
        size_px=13.6, line_h_px=16.8, head_h=26, pad_y=8,
    )

    add_card(s, 744, 152, 472, 224, tone="sky", radius=16)
    add_text(s, 774, 178, 412, 28, "为什么循环写 `l < r` 不写 `l <= r`？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 774, 218, 412, 134, "题目要求找**两个不同位置**的数。\n如果写成 `l <= r`，就会把同一个元素\n`a[l] + a[l]` 当成一对误输出！", size=16.5, color=T.TEXT, line_spacing=1.55)

    add_card(s, 744, 398, 472, 224, tone="mint", radius=16)
    add_text(s, 774, 424, 412, 28, "进阶：三数之和怎么办？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 774, 466, 412, 134, [
        "先 `sort` 排序，外层固定第 1 个数 `a[i]`。",
        "内层用相向双指针找 **`target - a[i]`**！",
        "复杂度从 **`O(n^3)`** 降为 **`O(n^2)`**！",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 5, TOTAL, LABEL)


def slide_07_window_framework(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 形态二：滑动窗口", "同向滑动窗口固定 4 步骨架")

    add_code_box(
        s, 64, 162, 650,
        [
            "int l = 1;",
            "for (int r = 1; r <= n; r++)",
            "{",
            "    // 1. 把新元素 a[r] 拉进窗口（更新 cnt/sum）",
            "    while (l <= r && 需要收缩窗口)",
            "    {",
            "        // 2. 可选：在这里更新【最短】答案",
            "        // 3. 把左端 a[l] 移出窗口，l++",
            "        l++;",
            "    }",
            "    // 4. 在这里更新【最长】答案（r - l + 1）",
            "}",
        ],
        title="sliding_window_template.cpp", hl_lines=[2, 5, 8, 9, 11],
        size_px=14.6, line_h_px=26.0, head_h=30, pad_y=12,
    )

    add_card(s, 744, 162, 472, 434, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 774, 190, 412, 30, "像一只可以伸缩的“毛毛虫”", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 774, 240, 412, 326, [
        "**伸头（`r++`）**：每次循环无条件吞入新元素 `a[r]`。",
        "**维护状态**：用 `cnt[]` 或 `sum` 增量更新当前窗口信息（O(1)！）。",
        "**缩尾（`l++`）**：如果冲突了（最长题）或已经达标了（最短题），就不断吐出 `a[l]`。",
        "**窗口长度**：闭区间 `[l, r]` 永远是 **`r - l + 1`**，千万别漏 `+ 1`！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=16)
    add_footer(s, 6, TOTAL, LABEL)


def slide_08_lc3_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 滑窗手推 1", "无重复字符的最长子串（LC 3）：追踪 `s = \"abcabcbb\"`")

    add_array_strip(
        s, 0, 184, ["a", "b", "c", "a", "b", "c", "b", "b"],
        cell_w=82, cell_h=46, gap=12,
        indices=["0", "1", "2", "3", "4", "5", "6", "7"],
        tones=["sky", "sky", "sky", "amber", "white", "white", "white", "white"], size=20,
        center_in=(64, 1152),
    )

    add_table(
        s, 64, 256, 1152, 286,
        headers=["`r`", "吸纳字符", "是否冲突 (`cnt[ch] > 1`)?", "收缩 `l` 动作", "当前合法窗口", "最新 `ans`"],
        rows=[
            ["0~2", "`a, b, c`", "否（各 1 次）", "不动 (`l = 0`)", "`\"abc\"` [0..2]", "**3**"],
            ["3", "`a`", "**是！`cnt['a'] = 2`**", "删 `s[0]='a'` → `l = 1`", "`\"bca\"` [1..3]", "3"],
            ["4", "`b`", "**是！`cnt['b'] = 2`**", "删 `s[1]='b'` → `l = 2`", "`\"cab\"` [2..4]", "3"],
            ["5", "`c`", "**是！`cnt['c'] = 2`**", "删 `s[2]='c'` → `l = 3`", "`\"abc\"` [3..5]", "3"],
            ["6", "`b`", "**是！`cnt['b'] = 2`**", "连删 `a, b` → `l = 5`", "`\"cb\"` [5..6]", "3"],
        ],
        col_widths=[90, 150, 260, 280, 232, 140],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, None, None, "amber"],
    )

    add_callout(s, 64, 572, 1152, 60, "看 `r = 6` 那一行：遇到新 `'b'`，必须用 **`while`** 连续吐掉 `'a'` 和旧 `'b'`，直到 `cnt['b']` 降回 `1`！", tone="sky", size=16.5)
    add_footer(s, 7, TOTAL, LABEL)


def slide_09_lc3_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "无重复字符的最长子串（LC 3）完整 C++17 代码")

    add_code_box(
        s, 64, 152, 650, LONGEST_SUB_CODE,
        title="longest_substring.cpp", hl_lines=[12, 13, 15, 16, 18],
        size_px=13.8, line_h_px=19.2, head_h=28, pad_y=8,
    )

    add_card(s, 744, 152, 472, 224, tone="violet", radius=16)
    add_text(s, 774, 178, 412, 28, "为什么开 `int cnt[128]`？", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 774, 220, 412, 134, [
        "标准 ASCII 字符编码范围正好是 `0 ~ 127`。",
        "直接拿字符当数组下标计数，**无需 `map` 或哈希**，速度最快！",
    ], size=16.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 744, 398, 472, 224, tone="mint", radius=16)
    add_text(s, 774, 424, 412, 28, "三组自测样例", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 774, 466, 412, 130, "`abcabcbb` → **`3`** (`\"abc\"`)\n`bbbbb` → **`1`** (`\"b\"`)\n`pwwkew` → **`3`** (`\"wke\"`)\n时间 **`O(n)`** · 空间 **`O(1)`**", size=16.5, color=T.TEXT, line_spacing=1.5)
    add_footer(s, 8, TOTAL, LABEL)


def slide_10_longest_vs_shortest(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 关键区分", "滑动窗口两大问法：**求最长** vs **求最短**，更新位置完全不同！")

    add_card(s, 64, 166, 560, 356, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 194, 500, 30, "求【最长】合法窗口（如 LC 3）", size=20, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 94, 244, 500,
        [
            "// 1. 吞进 a[r]",
            "while (窗口不合法)",
            "    吐出 a[l], l++;",
            "// 2. 此时刚好恢复合法!",
            "ans = max(ans, r - l + 1);",
        ],
        title="longest_window.cpp", hl_lines=[2, 5],
        size_px=15.0, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 94, 444, 500, 56, "**在 `while` 循环外面**更新答案！\n（因为进 `while` 时是不合法的，出循环才合法）", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 656, 166, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 194, 500, 30, "求【最短】达标窗口（如 P1638）", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 244, 500,
        [
            "// 1. 吞进 a[r]",
            "while (窗口已经达标)",
            "{",
            "    ans = min(ans, r - l + 1);",
            "    吐出 a[l], l++;",
            "}",
        ],
        title="shortest_window.cpp", hl_lines=[2, 4],
        size_px=15.0, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )
    add_text(s, 686, 444, 500, 56, "**在 `while` 循环里面**更新答案！\n（趁着还没丢掉达标资格，能缩多短记多短）", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_callout(s, 64, 552, 1152, 74, "记忆口诀：**最长在“外”修合法，最短在“内”榨极致！** 写滑窗前先问自己这题是求最长还是最短！", tone="amber", size=17.5)
    add_footer(s, 9, TOTAL, LABEL)


def slide_11_p1638_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 转化", "洛谷 P1638：逛画展（最短达标窗口经典）")

    add_card(s, 64, 160, 560, 286, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目描述（`n ≤ 10^6, m ≤ 2000`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 198, [
        "画展有 `n` 幅画排成一排，第 `i` 幅是大师 `a[i]` 的作品（编号 `1 ~ m`）。",
        "选出一段连续区间 `[ansL, ansR]`，要求包含**全部 `m` 位大师**的画。",
        "求**最短**区间长度；一样短时选**左端点最小**的。",
    ], size=16.5, space_after=12)

    add_card(s, 656, 160, 560, 286, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "如何 `O(1)` 判断窗口凑齐 `m` 种画？", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 228, 504, 198, [
        "维护桶 `cnt[x]` = 窗口内大师 `x` 的画有几幅。",
        "维护计数器 **`have`** = 当前窗口里有**几种**不同的大师！",
        "加入时：`cnt[x]` 从 `0 → 1`，`have++`。",
        "弹出时：`cnt[x]` 从 `1 → 0`，`have--`。",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(s, 64, 484, 1152, 126, "等价转化：P1638 就是标准的“求**最短**窗口使 `have == m`”！\n遇到一样短的区间要求选左端点最小的，只需把更新条件写成**严格 `<`**（`r - l + 1 < bestLen`）！", tone="sky", size=17.5)
    add_footer(s, 10, TOTAL, LABEL)


def slide_12_p1638_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 手推", "追踪官方样例：`n = 12, m = 5` 找到最短 `[2, 7]`")

    add_array_strip(
        s, 0, 186, ["2", "5", "3", "1", "3", "2", "4", "1", "1", "5", "4", "3"],
        cell_w=64, cell_h=44, gap=8,
        indices=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],
        tones=["slate", "mint", "sky", "sky", "sky", "sky", "mint", "white", "white", "white", "white", "white"], size=18,
        center_in=(64, 1152),
    )

    add_table(
        s, 64, 258, 1152, 266,
        headers=["关键时刻 `r`", "首次/再次凑齐 `have == 5`", "收缩 `l` 过程", "更新后最优答案"],
        rows=[
            ["`r = 7`（遇到画 4）", "窗口 `[1, 7]` 凑齐 `1..5`", "记 `[1, 7]`(长 7) → 吐 `a[1]=2`（仍有 `a[6]=2`）→ 记 **`[2, 7]`(长 6)**\n再吐 `a[2]=5` 后 `have=4`，停在 `l=3`！", "**`[2, 7]` (长 6)**"],
            ["`r = 10`（遇到画 5）", "窗口 `[3, 10]` 再次齐 5 种", "吐 `a[3]=3`、`a[4]=1` 后缩到 `[5, 10]`(长 6)，不小于 6！\n再吐 `a[5]=3` 后 `have=4`，停在 `l=6`！", "仍 **`[2, 7]` (长 6)**"],
        ],
        col_widths=[186, 266, 520, 180],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_callout(s, 64, 554, 1152, 78, "看 `r = 10` 缩到 **`[5, 10] = [3, 2, 4, 1, 1, 5]`** 同样长度是 **6**！\n因为题目要求“长度一样短时选左端点最小”，我们用严格 **`<`** 更新，所以稳稳保留 **`[2, 7]`** （正确）！", tone="mint", size=16.5)
    add_footer(s, 11, TOTAL, LABEL)


def slide_13_p1638_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1638：逛画展 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, P1638_CODE[:19],
        title="p1638_part1.cpp", hl_lines=[8, 9, 14, 18, 19],
        size_px=13.6, line_h_px=19.8, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1638_CODE[19:],
        title="p1638_part2.cpp", hl_lines=[2, 4, 10, 11, 12],
        size_px=13.6, line_h_px=20.0, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 594, 1152, 54, "`n ≤ 10^6` → 务必加 `ios::sync_with_stdio(false); cin.tie(0);`  |  总时间 **`O(n)`** · 样例输出 **`2 7`**", tone="mint", size=16.5)
    add_footer(s, 12, TOTAL, LABEL)


def slide_14_fast_slow_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 形态三：快慢指针与相等段", "原地去重 & 统计 `a[j] - a[i] == C` 的全部数对")

    add_card(s, 64, 162, 560, 290, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 94, 188, 500, 30, "快慢指针：原地给有序数组去重", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_code_box(
        s, 94, 234, 500,
        [
            "int slow = 1;",
            "for (int fast = 2; fast <= n; fast++)",
            "    if (a[fast] != a[slow])",
            "        a[++slow] = a[fast];",
            "// 去重后有效长度就是 slow!",
        ],
        title="dedup_inplace.cpp", hl_lines=[3, 4],
        size_px=14.6, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 656, 162, 560, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 686, 188, 500, 30, "同向双指针：`[L, R)` 框住相等段！", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 686, 238, 500, 188, [
        "假设数组已升序排好，固定 `a[i]`。",
        "用 `L` 停在**第一个 `≥ a[i] + C`** 的位置。",
        "用 `R` 停在**第一个 `> a[i] + C`** 的位置。",
        "等于 `a[i] + C` 的个数正好就是 **`R - L`**！",
    ], size=16.5, space_after=12)

    add_callout(s, 64, 488, 1152, 126, "惊喜发现：因为 `a[i]` 越来越大，`target = a[i] + C` 也单调变大！\n所以 **`L` 和 `R` 都不用重置回 1**，跟着 `i` 一路向右滑即可 —— 复杂度从 `O(n log n)` 二分直接降成滑窗 `O(n)`！", tone="sky", size=17.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_15_p1102_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 转化", "洛谷 P1102：A - B 数对（`n ≤ 2 × 10^5`）")

    add_card(s, 64, 162, 1152, 236, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 96, 184, 1088, 28, "题意：给定 `n` 个整数和 `C`（`C ≥ 1`），求满足 `A - B = C`（即 **`A = B + C`**）的数对总数（同值不同位算不同对）", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 250, ["1", "3", "3", "5", "5"],
        cell_w=104, cell_h=50, gap=14,
        indices=["i=1 (B=1)", "L=2 (3)", "3 (3)", "R=4 (5)", "5"],
        tones=["amber", "mint", "mint", "pink", "white"], size=21,
        center_in=(64, 1152),
    )
    add_text(s, 96, 326, 1088, 52, "样例 `n = 5, C = 2`, 排序后 `[1, 3, 3, 5, 5]`：\n• `i=1` (`B=1, target=3`)：`[L=2, R=4)` → `R-L = 2` 对   |   • `i=2, 3` (`B=3, target=5`)：各有 `2` 对   → 共 **`6`** 对 （正确）！", size=15.8, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_card(s, 64, 428, 560, 192, tone="pink", radius=16)
    add_text(s, 94, 454, 500, 28, "最容易爆 `int` 的两处！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 494, 500, 106, [
        "答案 `ans` 最多可达 `n^2 / 4 ≈ 10^{10}` → **开 `ll`！**",
        "`a[i] + c` 也可能超过 `2.1 × 10^9` → **`target` 开 `ll`！**",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 428, 560, 192, tone="mint", radius=16)
    add_text(s, 686, 454, 500, 28, "这题还能怎么写？（三种解法）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 494, 500, 106, [
        "解法 1：排序 + 双指针 `[L, R)`（本页，极快！）。",
        "解法 2：排序 + `upper_bound - lower_bound`。",
        "解法 3：`map<ll, ll>` 哈希桶计数（第 12 讲 STL）。",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.32)
    add_footer(s, 14, TOTAL, LABEL)


def slide_16_p1102_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 代码", "洛谷 P1102：A - B 数对 完整 C++17 代码")

    add_code_box(
        s, 64, 152, 650, P1102_CODE,
        title="p1102_pairs.cpp", hl_lines=[13, 14, 18, 19, 20, 21, 22, 23],
        size_px=13.6, line_h_px=17.4, head_h=26, pad_y=8,
    )

    add_card(s, 744, 152, 472, 218, tone="sky", radius=16)
    add_text(s, 774, 178, 412, 28, "分清 `<` 和 `<=`！", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 774, 218, 412, 130, "`while (L <= n && a[L] < target) L++;`\n→ `L` 停在**第一个 `≥ target`**。\n`while (R <= n && a[R] <= target) R++;`\n→ `R` 停在**第一个 `> target`**。\n所以 `[L, R)` 里全是 `target`！", size=15, color=T.TEXT, line_spacing=1.5)

    add_card(s, 744, 392, 472, 232, tone="amber", radius=16)
    add_text(s, 774, 418, 412, 28, "复杂度 & 样例", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 774, 460, 412, 140, [
        "排序 `O(n log n)` + 双指针 `O(n)`。",
        "样例 1：`4 1` / `1 1 2 3` → **`3`** （正确）。",
        "样例 2：`5 2` / `1 3 3 5 5` → **`6`** （正确）。",
    ], size=16, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, 15, TOTAL, LABEL)


def slide_17_when_fails(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 失效反例", "双指针什么时候**绝对不能用**？—— 负数！", )

    add_card(s, 64, 164, 1152, 236, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 188, 1088, 28, "反例问题：数组里**有负数**，求有多少个连续子数组的和等于 `K = 3`", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 248, ["2", "4", "-3", "0", "3"],
        cell_w=112, cell_h=52, gap=16,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5"],
        tones=["sky", "amber", "pink", "white", "mint"], size=22,
        center_in=(64, 1152),
    )
    add_text(s, 96, 326, 1088, 56, "当窗口 `[1, 2]` 的和为 `2 + 4 = 6 > 3` 时，你敢把 `l` 往右移扔掉 `2` 吗？\n**不敢！** 因为后面紧跟着 **`-3`**，`[1, 3]` 的和 **`2 + 4 + (-3) = 3`** 恰好就是合法答案！", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_callout(s, 64, 440, 1152, 174, "根本原因：滑动窗口能安全收缩的前提是**“右扩必不减，左缩必不增”**（单调性）！\n一旦数组出现**负数**，扩张和收缩对窗口和的影响不再单调，双指针立刻失效！\n正确替代方案：**前缀和 + `map` 哈希统计 `s[r] - s[l - 1] == K`**（第 7 讲 + 第 12 讲联动）！", tone="sky", size=17.5)
    add_footer(s, 16, TOTAL, LABEL)


def slide_18_bs_vs_tp(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 两大线性利器对比", "二分 vs 双指针：同样利用单调性，怎么选？")

    add_table(
        s, 64, 166, 1152, 316,
        headers=["对比维度", "二分查找 / 二分答案（第 9 讲）", "双指针 / 滑动窗口（第 10 讲）"],
        rows=[
            ["单调性用法", "对单个目标做**折半跳步**", "两指针协同**连续滑动不回头**"],
            ["典型时间复杂度", "`O(n log n)`", "**`O(n)`**（排序后则是 `O(n log n)`）"],
            ["是否要求区间性质", "只需单点可判定 `check(mid)`", "必须能增量 `O(1)` 增删窗口端点"],
            ["适合什么题？", "求最大最小值、无连续窗口约束", "最长/最短连续子串、两数和、数对"],
        ],
        col_widths=[230, 461, 461],
        header_size=16, cell_size=15.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "violet"],
    )

    add_callout(s, 64, 518, 1152, 102, "黄金经验：遇到连续区间问题且有单调性，**优先试双指针（更短更快 `O(n)`）**；\n遇到“最大最小值”或单点判定更容易写，**果断上二分答案！**", tone="mint", size=17.5)
    add_footer(s, 17, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "双指针与滑动窗口最常见的 6 个低级 Bug")

    pitfalls = [
        ("1", "长度漏写 `+ 1`", "闭区间 `[l, r]` 的元素个数永远是 **`r - l + 1`**，不是 `r - l`！", "pink"),
        ("2", "`while` 漏判越界", "务必写 **`while (L <= n && ...)`**，防冲出数组 RE。", "amber"),
        ("3", "最长/最短更新放错", "最长合法在 `while` **外**更新；最短达标在 `while` **内**更新。", "pink"),
        ("4", "含负数强行用滑窗", "失去单调性直接漏解 WA，含负数区间和请改前缀和 + `map`。", "amber"),
        ("5", "`P1102` 忘开 `long long`", "数对个数可达 `10^{10}`、`a[i] + c` 可爆 `int`，务必全开 `ll`。", "violet"),
        ("6", "`P1638` 忘加速读入", "`n = 10^6` 不加 `ios::sync_with_stdio(false); cin.tie(0);` 易超时！", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 18, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 总结与模块二收官", "一页回顾第 10 讲 & 第 6–10 讲核心算法串联")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "模块二（第 6–10 讲）五大基石", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**第 6 讲 递推/递归/快速幂**：状态递推 + `O(log b)`。",
        "**第 7 讲 前缀和与差分**：静态 `O(1)` 区间查改。",
        "**第 8 讲 贪心**：邻项交换 + 区间调度/选点/覆盖。",
        "**第 9 讲 二分**：`while (l<=r) + best` + 实数 100 次。",
        "**第 10 讲 双指针**：相向夹逼 + 滑窗均摊 `O(n)`。",
    ], size=16.8, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 10 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["LC 3", "无重复字符最长子串", "最长合法滑窗模板"],
            ["P1638", "逛画展", "最短达标滑窗 + `have`"],
            ["P1102", "A-B 数对", "相等段双指针 + `ll`"],
            ["P1147", "连续自然数和", "正整数滑窗入门"],
            ["P1115", "最大子段和", "衔接第 24 讲线性 DP"],
        ],
        col_widths=[96, 200, 208],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "模块三即将开启（第 11 讲）：**链表、栈与队列**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "恭喜完成前 10 讲！从零基础到掌握五大核心基础算法，你已经能横扫绝大多数普及组好题！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_why_on,
        slide_05_opposite_intro,
        slide_06_two_sum_code,
        slide_07_window_framework,
        slide_08_lc3_trace,
        slide_09_lc3_code,
        slide_10_longest_vs_shortest,
        slide_11_p1638_intro,
        slide_12_p1638_trace,
        slide_13_p1638_code,
        slide_14_fast_slow_intro,
        slide_15_p1102_intro,
        slide_16_p1102_code,
        slide_17_when_fails,
        slide_18_bs_vs_tp,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
