"""Lecture 50 Part 1 (Pages 1-12): Cover, Fubini, 4 carriers, CF817D, complement, bitwise."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 50 讲",
        title_lines=["贡献法、等价转化", "与正难则反"],
        subtitle_en="Double Counting · Time Reversal · 0/1 Binarization",
        intro="Stage 4 收官核心课：别盯着每个区间找答案，倒过来问每个元素贡献了多少次！",
        tags=[("拆贡献思维", "sky"), ("时间倒流", "mint"), ("值域 0/1 化", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 424, "元思维视角切换：从正向到反向", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        pairs = [
            ("逐个区间求极值", "拆成元素管辖次数", "sky", "CF 817D"),
            ("动态删边维护连通", "时间倒流变成加边", "mint", "P1197"),
            ("直接求最大中位数", "二分 + 值域 0/1 化", "violet", "CF 1486D"),
        ]
        for i, (old, new, tn, tag) in enumerate(pairs):
            yy = 216.0 + i * 102.0
            C.add_card_in(g, 764, yy, 180, 68, tone="slate", radius=12)
            C.add_rich_text_in(g, 774, yy, 160, old, size=15.5, color=C.TEXT_SUB, align="center", valign="middle", box_h=68, leading=1.18)
            C.add_arrow_in(g, 950, yy + 34, 986, yy + 34, color=C.TONES[tn]["strong"], width=2.8)
            C.add_card_in(g, 992, yy, 196, 68, tone=tn, radius=12)
            C.add_rich_text_in(g, 1002, yy + 8, 176, new, size=16.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.1)
            C.add_rich_text_in(g, 1002, yy + 38, 176, tag, size=14.0, color=C.TEXT_MUTED, align="center", leading=1.0)
        M.pill_tag(g, 976, 546, 360, 42, "NOIP 省一 → 省队 / CF Master 跃迁课", tone="amber", size=16.0)
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _slide_02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 50 讲路线：四大破局元思维与三大母题")
    cards = [
        ("1", "算两次与拆贡献", "sky", ["Fubini 交换求和顺序", "贡献法 4 大高频载体", "等值去重铁律（< vs <=）", "母题：CF 817D"]),
        ("2", "正难则反与补集", "pink", ["全集 - 非法集秒杀难题", "按位拆贡献降维异或/与", "从“至少一次”转“零次”", "补集转换通用自检"]),
        ("3", "时间/空间倒流", "mint", ["删边难、加边易（并查集）", "倒序复活所有被毁结点", "动态连通块数 O(α(n))", "母题：P1197《星球大战》"]),
        ("4", "值域 0/1 化", "violet", ["二分答案转判定问题", "大于等于 x 记 +1 否则 -1", "前缀和差 > 0 瞬间判定", "母题：CF 1486D"]),
    ]
    cw, ch, gap = 270.0, 396.0, 24.0
    for idx, (num, title, tone, items) in enumerate(cards):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s2-c{idx}", bounds=Rect(x, 162, cw, ch)) as g:
            by = M.card_with_badge(g, x, 162, cw, ch, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.5)
            C.add_bullets_in(g, x + 20, by + 12, cw - 40, items, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            M.pill_tag(g, x + cw / 2.0, 514, 180, 38, ["转换视角", "反面突破", "时空反转", "信息压缩"][idx], tone=tone, size=16.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "算法竞赛分水岭：**技巧决定下限，等价转化的元思维决定上限！** 本讲为你补齐最后一块拼图。", tone="sky", size=18.5)
    M.save_slide(s, 2, "roadmap")


def _slide_03_fubini() -> None:
    s = M.make_slide(3, "02 · 贡献法", "Fubini 算两次：横着加难，竖着加秒出！")
    with s.group("s3-viz", bounds=Rect(64, 152, 600, 424)) as g:
        C.add_card_in(g, 64, 152, 600, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 174, 548, "0/1 贡献矩阵（行 = 所有子问题，列 = 单个元素）", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        # 4x5 matrix showing 1 where element j contributes to subarray i
        ox, oy, cw, ch, gap = 178.0, 232.0, 74.0, 46.0, 10.0
        for c in range(5):
            C.add_rich_text_in(g, ox + c * (cw + gap), oy - 26, cw, f"e_{{{c+1}}}", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        mat = [
            [1, 1, 0, 0, 0],
            [0, 1, 1, 1, 0],
            [0, 0, 1, 1, 1],
            [1, 1, 1, 1, 0],
        ]
        rnames = ["区间 S_{1}", "区间 S_{2}", "区间 S_{3}", "区间 S_{4}"]
        for r in range(4):
            C.add_rich_text_in(g, 82, oy + r * (ch + gap), 88, rnames[r], size=15.5, bold=True, color=C.PRIMARY_DARK, align="right", valign="middle", box_h=ch, leading=1.0)
            for c in range(5):
                v = mat[r][c]
                tn = "mint" if v else "slate"
                g.rect(ox + c * (cw + gap), oy + r * (ch + gap), cw, ch, rx=8, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["border"], stroke_width=1.4)
                C.add_rich_text_in(g, ox + c * (cw + gap), oy + r * (ch + gap), cw, str(v), size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=ch, leading=1.0)
        C.add_card_in(g, 90, 470, 548, 88, tone="sky", radius=12)
        C.add_rich_text_in(g, 110, 486, 508, "**横着加（按区间）** = `2+3+3+4 = 12`（需枚举 O(n^{2}) 区间）\n**竖着加（按元素）** = `2+3+3+3+1 = 12`（只算每列几次！）", size=16.0, bold=True, color=C.TEXT, leading=1.34)

    with s.group("s3-rhs", bounds=Rect(688, 152, 528, 424)) as g:
        C.add_card_in(g, 688, 152, 528, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 714, 174, 476, "交换求和顺序（Fubini 原理）", size=21.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_card_in(g, 712, 212, 480, 86, tone="mint", radius=14)
        C.add_bullets_in(g, 714, 316, 476, [
            "**本质**：同一张表格里的 1，先按行加与先按列加，**总和永远相等！**",
            "**降维原因**：区间有 `O(n^{2})` 个，而元素只有 **`n` 个**！",
            "**套路**：反问“**第 `e` 个对象能躺进多少个区间里？**”",
        ], size=17.4, bullet_color=C.TONES["mint"]["strong"], space_after=14)
    C.add_formula(
        s, "s3-fubini-f",
        r"\sum_{S} \sum_{e \in S} w(e) = \sum_{e} w(e) \cdot \mathrm{cnt}(e)",
        720, 220, 464, 70, size=19.8, color=C.TONES["mint"]["text"], align="center",
        preview_text="sum_S sum_{e in S} w(e) = sum_e w(e) * cnt(e)",
    )
    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "别盯着“**每个区间里有什么**”，倒过来问“**每个元素能统治多少个区间**”——这就是拆贡献！", tone="mint", size=18.5)
    M.save_slide(s, 3, "fubini")


def _slide_04_four_carriers() -> None:
    s = M.make_slide(4, "02 · 贡献法", "拆贡献四大高频载体：万物皆可算次数")
    carriers = [
        ("1", "子数组元素贡献", "sky", "元素 `a[i]` 在所有包含它的子数组中的出现次数：\n**`i × (n - i + 1)`**！\n进阶：配合单调栈求它作为 max / min 的次数（CF 817D）。"),
        ("2", "数对 (i, j) 贡献", "mint", "如“所有子数组中的逆序对总数”：\n对每对 `i < j` 且 `a[i] > a[j]`，\n它被 **`i × (n - j + 1)`** 个子数组同时包含！"),
        ("3", "树边 (u, v) 贡献", "violet", "如“所有点对最短路径长度之和”：\n切开边 `(u, v)`，左边 `siz[v]` 点，右边 `n - siz[v]` 点，\n该边被经过 **`siz[v] × (n - siz[v])`** 次！"),
        ("4", "二进制位 (bit k) 贡献", "amber", "遇到 XOR / AND / OR 求和，**按 0..30 位完全独立拆开**！\n每位只剩 0 和 1，组合计数轻松得出该位贡献 `cnt × 2^{k}`！"),
    ]
    cw, ch, gx, gy = 564.0, 196.0, 24.0, 24.0
    for idx, (num, ttl, tn, body) in enumerate(carriers):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s4-c{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.5)
            C.add_rich_text_in(g, x + 22, by + 6, cw - 44, body, size=16.8, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "记住这四大载体：**元素、数对、树边、二进制位**——看到求和题先在这四个抽屉里挑一个！", tone="sky", size=18.5)
    M.save_slide(s, 4, "four_carriers")


def _slide_05_cf817d_stmt() -> None:
    s = M.make_slide(5, "03 · 母题一：CF 817D", "CF 817D《Imbalanced Array》：极差之和")
    with s.group("s5-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "给定长度 `n` 的数组 `a[1..n]`（`n <= 10^{6}, a[i] <= 10^{6}`）。",
            "求**所有非空连续子数组** `a[l..r]` 的极差总和。",
            "提示：答案最大约 `5 × 10^{17}`，**必须用 `long long`！**",
        ], size=18.0, space_after=16)
        C.add_card_in(g, 88, 434, 532, 118, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 444, 488, "**第一步线性拆开（分别独立计算再相减！）**", size=17.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)

    with s.group("s5-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "样例核对：`a = [1, 4, 1]`（n = 3）", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_table_in(
            g, 694, 214, 496, 224,
            headers=["子数组", "max", "min", "max - min"],
            rows=[
                ["[1], [4], [1] (长 1)", "1+4+1=6", "1+4+1=6", "0"],
                ["[1, 4]", "4", "1", "3"],
                ["[4, 1]", "4", "1", "3"],
                ["[1, 4, 1]", "4", "1", "3"],
                ["总计", "18", "9", "18 - 9 = 9"],
            ],
            col_widths=[186, 100, 100, 110],
            header_size=16.5, cell_size=16.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["white", "sky", "sky", "sky", "mint"],
        )
        C.add_rich_text_in(g, 694, 462, 496, "看第 2 个元素 **`4`**：左边选法 `2`（l = 1, 2），右边选法 `2`（r = 2, 3）→ 作为 max 出现 **`2 × 2 = 4`** 次，单独贡献 `4 × 4 = 16`！", size=16.5, color=C.TEXT_SUB, leading=1.38)
    C.add_formula(
        s, "s5-range-f",
        r"\sum_{l \le r} \bigl(\max a[l..r] - \min a[l..r]\bigr)",
        98, 466, 512, 74, size=20.0, color=C.TONES["mint"]["text"], align="center",
        preview_text="sum (max - min) = sum max - sum min",
    )
    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "核心公式：元素 `a[i]` 的最大贡献 = **`a[i] × (i - L[i]) × (R[i] - i)`**（单调栈 `O(n)` 求 `L, R`！）。", tone="sky", size=18.0)
    M.save_slide(s, 5, "cf817d_stmt")


def _slide_06_span_viz() -> None:
    s = M.make_slide(6, "03 · 母题一：CF 817D", "图解单调栈管辖区间：(L[i], R[i]) 与乘法计数")
    with s.group("s6-viz", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "如何确定 `a[i]` 能当“老大（max）”的最大合法边界？", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_array_strip_in(
            g, 168, 250, ["7", "2", "5", "3", "4", "8"],
            cell_w=138, cell_h=58, gap=14,
            tones=["pink", "sky", "mint", "sky", "sky", "pink"],
            indices=["1 (L[3])", "2", "3 (当前 i)", "4", "5", "6 (R[3])"],
            val_size=20.0,
        )
        # Bracket for valid choices
        g.rect(318, 326, 598, 12, rx=6, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["strong"], stroke_width=1.4)
        C.add_rich_text_in(g, 290, 346, 290, "l 可选 2, 3（共 i-L[i] = 2）", size=15.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 600, 346, 330, "r 可选 3, 4, 5（共 R[i]-i = 3）", size=15.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 384, 1096, "元素 `a[3] = 5` 作为最大值的子数组个数 = `2 × 3 = 6` 个 → 贡献 **`5 × 6 = 30`**！", size=17.2, bold=True, color=C.TEXT, align="center", leading=1.0)

    with s.group("s6-bot", bounds=Rect(64, 434, 1152, 142)) as g:
        C.add_card_in(g, 64, 434, 560, 142, tone="sky", radius=16)
        C.add_rich_text_in(g, 90, 456, 510, "找不到边界怎么办？设哨兵！", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 496, 510, "左边无更大元素 → **`L[i] = 0`**（`l` 可从 `1` 开始）；\n右边无更大元素 → **`R[i] = n + 1`**（`r` 可到 `n`）。", size=17.0, color=C.TEXT, leading=1.4)
        C.add_card_in(g, 656, 434, 560, 142, tone="violet", radius=16)
        C.add_rich_text_in(g, 682, 456, 510, "复杂度与单调栈性质", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 496, 510, "每个下标最多入栈 1 次、出栈 1 次，\n求全数组 `L[], R[]` 仅需严格 **`O(n)`**（回顾第 15 讲）！", size=17.0, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "防溢出提醒：写 `1LL * a[i] * (i - L[i]) * (R[i] - i)`，绝不能等三个 `int` 乘完再赋值 `ll`！", tone="pink", size=18.0)
    M.save_slide(s, 6, "span_viz")


def _slide_07_tie_break() -> None:
    s = M.make_slide(7, "03 · 母题一：CF 817D", "最隐蔽大坑：重复元素必须一侧 <=、一侧 <！")
    with s.group("s7-bad", bounds=Rect(64, 152, 560, 424)) as g:
        M.card_with_badge(g, 64, 152, 560, 424, "×", "错误：两边都写严格 <（重复统计！）", tone="pink", accent_top=C.TONES["pink"]["strong"], title_size=19.5)
        C.add_rich_text_in(g, 88, 224, 512, "测试数组 **`a = [5, 5, 1]`**（注意！别只测 `[5,5,5]`，对称 Bug 在 `max - min` 会抵消！）", size=16.2, bold=True, color=C.TONES["pink"]["text"], leading=1.35)
        C.add_bullets_in(g, 88, 290, 512, [
            "第 1 个 `5`（L=0,R=4）：`[5],[5,5],[5,5,1]`（3 个→15）。",
            "第 2 个 `5`（L=0,R=4）：`[5],[5,5],[5,1],[5,5,1]`（重复2个，共4→20）。",
            "元素 `1`（L=2,R=4）：`[1]`（1 个→1），错得 `sumMax=36`！",
        ], size=16.2, bullet_color=C.TONES["pink"]["strong"], space_after=11)
        C.add_card_in(g, 88, 476, 512, 76, tone="pink", radius=12)
        C.add_rich_text_in(g, 104, 490, 480, "错算 `36 - 23 = 13`\n正解 **`26 - 18 = 8`**，直接 WA！", size=16.2, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.32)

    with s.group("s7-ok", bounds=Rect(656, 152, 560, 424)) as g:
        M.card_with_badge(g, 656, 152, 560, 424, "√", "正确：左 <= 找严格大于，右 < 找 >= ", tone="mint", accent_top=C.TONES["mint"]["strong"], title_size=19.5)
        C.add_rich_text_in(g, 680, 224, 512, "约定**最大值相同时，只让最靠右（或最靠左）的那个认领**！", size=16.5, bold=True, color=C.TONES["mint"]["text"], leading=1.35)
        C.add_bullets_in(g, 680, 290, 512, [
            "第 1 个 `5`（L=0,R=2）：只认 `[5]`（1 个→5）。",
            "第 2 个 `5`（L=0,R=4）：`[5],[5,5],[5,1],[5,5,1]`（4 个→20）。",
            "元素 `1`（L=2,R=4）：认 `[1]`（1 个→1），得 `sumMax=26`！",
        ], size=16.2, bullet_color=C.TONES["mint"]["strong"], space_after=11)
        C.add_card_in(g, 680, 476, 512, 76, tone="mint", radius=12)
        C.add_rich_text_in(g, 696, 490, 480, "`sumMax = 26，sumMin = 18`\n**`26 - 18 = 8`**，分毫不差！", size=16.2, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.32)
    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "自检铁律：**测试重复值必用 `[5, 5, 1]` 并单独检查 `sumMax = 26`**（绝不能只看 `[5, 5, 5]`）！", tone="amber", size=18.0)
    M.save_slide(s, 7, "tie_break")


def _slide_08_cf817d_c1() -> None:
    M.add_code_slide(
        8, "03 · 母题一：CF 817D", "CF 817D 完整代码：sumMax 单调栈（续 1/2）", "cf817d_c1_p1",
        M.CF817D_CODE, "cf817d.cpp", 1, 15, [11, 13],
        "核心要点",
        [
            "求 `L[i]` 时弹出 `<= a[i]`（找**严格大于**）。",
            "求 `R[i]` 时弹出 `< a[i]`（找**大于等于**）。",
            "两个单调栈严格互补，每个子数组最大值被**恰好 1 人认领**！",
        ],
        "为什么手写数组栈 st[]？",
        "比 `std::stack` 更轻量、无动态分配，\n在 `n = 10^{6}` 下跑得飞快，\n且 `top = 0` 重置零开销！",
        "注意：`1LL * a[i] * (i - L[i]) * (R[i] - i)` 先乘 `1LL` 防止溢出！",
        "sky",
    )
    M.add_code_slide(
        9, "03 · 母题一：CF 817D", "CF 817D 完整代码：sumMax 单调栈（续 2/2）", "cf817d_c1_p2",
        M.CF817D_CODE, "cf817d.cpp", 16, 28, [19, 21, 26],
        "核心要点",
        [
            "求 `L[i]` 时弹出 `<= a[i]`（找**严格大于**）。",
            "求 `R[i]` 时弹出 `< a[i]`（找**大于等于**）。",
            "两个单调栈严格互补，每个子数组最大值被**恰好 1 人认领**！",
        ],
        "为什么手写数组栈 st[]？",
        "比 `std::stack` 更轻量、无动态分配，\n在 `n = 10^{6}` 下跑得飞快，\n且 `top = 0` 重置零开销！",
        "注意：`1LL * a[i] * (i - L[i]) * (R[i] - i)` 先乘 `1LL` 防止溢出！",
        "sky",
    )


def _slide_09_cf817d_c2() -> None:
    M.add_code_slide(
        10, "03 · 母题一：CF 817D", "CF 817D 完整代码：sumMin 与主函数（续 1/3）", "cf817d_c2_p1",
        M.CF817D_CODE, "cf817d.cpp", 29, 39, [34],
        "核心要点",
        [
            "`sumMin()` 完全对称：左 `>=`，右 `>`。",
            "`main()` 最终直接输出 `sumMax() - sumMin()`。",
            "总体时间复杂度 `O(n)`，空间复杂度 `O(n)`。",
        ],
        "测试验收结果",
        "`[1, 4, 1]` → `9`；`[5, 5, 5]` → `0`；\n`[5, 5, 1]` → `8`；\n`[1, 2, 3, 4, 5]` → `20`！",
        "写完单调栈贡献题，务必拿含重复值的 **`[5, 5, 1]`** 验算！",
        "mint",
    )
    M.add_code_slide(
        11, "03 · 母题一：CF 817D", "CF 817D 完整代码：sumMin 与主函数（续 2/3）", "cf817d_c2_p2",
        M.CF817D_CODE, "cf817d.cpp", 40, 51, [42, 49],
        "核心要点",
        [
            "`sumMin()` 完全对称：左 `>=`，右 `>`。",
            "`main()` 最终直接输出 `sumMax() - sumMin()`。",
            "总体时间复杂度 `O(n)`，空间复杂度 `O(n)`。",
        ],
        "测试验收结果",
        "`[1, 4, 1]` → `9`；`[5, 5, 5]` → `0`；\n`[5, 5, 1]` → `8`；\n`[1, 2, 3, 4, 5]` → `20`！",
        "写完单调栈贡献题，务必拿含重复值的 **`[5, 5, 1]`** 验算！",
        "mint",
    )
    M.add_code_slide(
        12, "03 · 母题一：CF 817D", "CF 817D 完整代码：sumMin 与主函数（续 3/3）", "cf817d_c2_p3",
        M.CF817D_CODE, "cf817d.cpp", 52, 61, [59],
        "核心要点",
        [
            "`sumMin()` 完全对称：左 `>=`，右 `>`。",
            "`main()` 最终直接输出 `sumMax() - sumMin()`。",
            "总体时间复杂度 `O(n)`，空间复杂度 `O(n)`。",
        ],
        "测试验收结果",
        "`[1, 4, 1]` → `9`；`[5, 5, 5]` → `0`；\n`[5, 5, 1]` → `8`；\n`[1, 2, 3, 4, 5]` → `20`！",
        "写完单调栈贡献题，务必拿含重复值的 **`[5, 5, 1]`** 验算！",
        "mint",
    )


def _slide_10_complement() -> None:
    s = M.make_slide(13, "04 · 正难则反", "补集转化：正面分类 100 种，反面只有 1 种！")
    with s.group("s13-top", bounds=Rect(64, 152, 1152, 126)) as g:
        C.add_card_in(g, 64, 152, 1152, 126, tone="pink", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "**核心公式**：**`|合法集 A| = |全集 U| - |非法补集 A'|`**  （概率版：`P(A) = 1 - P(A')`）", size=21.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 224, 1096, "什么时候触发？只要题面出现：**“至少包含 1 个” / “不完全相同” / “存在一对” / “最大/最小不越界”**！", size=18.0, color=C.TEXT, leading=1.0)

    cases = [
        ("1", "至少 1 次发生", "sky", "正面：1次 + 2次 + ... + n次（一堆容斥）\n反面：**0 次发生**（往往只有 1 项！）\n例：至少撞生日 = `1 - A(365, n) / 365^{n}`。"),
        ("2", "存在两个相等元素", "mint", "正面：枚举哪些位置相等（重复难去）\n反面：**所有元素互不相同**（直接排列 / `n!`）\n例：长度为 k 含重复串 = `26^{k} - A(26, k)`。"),
        ("3", "区间内 max - min > K", "violet", "正面：跨过阈值不好统计\n反面：**所有元素落进长度 K 滑窗**（双指针 O(n)）\n常与折线翻折 / 容斥强强联合！"),
    ]
    cw, gap = 368.0, 24.0
    for idx, (num, ttl, tn, body) in enumerate(cases):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s13-c{idx}", bounds=Rect(x, 302, cw, 274)) as g:
            by = M.card_with_badge(g, x, 302, cw, 274, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_card_in(g, x + 18, by + 10, cw - 36, 178, tone=tn, radius=12)
            C.add_rich_text_in(g, x + 32, by + 26, cw - 64, body, size=16.5, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s13-call", 64, 594, 1152, 58, "记住：当你写正面转移写了 5 行容斥还在怀疑人生时，**停下来花 10 秒看一眼反面！**", tone="pink", size=18.5)
    M.save_slide(s, 13, "complement")


def _slide_11_bitwise() -> None:
    s = M.make_slide(14, "04 · 正难则反", "按位拆贡献：彻底消灭 XOR / AND / OR 的耦合")
    with s.group("s14-l", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "位", "经典模板：所有数对 XOR 之和", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 88, by + 6, 512, "求所有点对 `(i < j)` 的 `a[i] ^ a[j]` 总和（`n <= 10^{5}`）", size=18.0, bold=True, color=C.TEXT, leading=1.2)
        C.add_bullets_in(g, 88, by + 60, 512, [
            "位运算**不同比特之间绝对互不进位**！",
            "枚举第 `k = 0..30` 位：统计有多少个数第 `k` 位为 `1`（记 **`c1`**），为 `0`（记 **`c0 = n - c1`**）。",
            "只有 `(0, 1)` 配对才会贡献 `1`！",
            "第 `k` 位总贡献 = **`c0 × c1 × 2^{k}`**！",
        ], size=17.4, bullet_color=C.TONES["violet"]["strong"], space_after=13)
        C.add_card_in(g, 88, 468, 512, 84, tone="violet", radius=12)
        C.add_rich_text_in(g, 110, 468, 468, "时间从 `O(n^{2})` 暴降为 **`O(n log V)`**！", size=18.5, bold=True, color=C.TONES["violet"]["text"], align="center", valign="middle", box_h=84, leading=1.0)

    with s.group("s14-r", bounds=Rect(656, 152, 560, 424)) as g:
        C.add_card_in(g, 656, 152, 560, 424, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 174, 508, "三种位运算的 0/1 配对贡献速查", size=20.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_table_in(
            g, 682, 224, 508, 220,
            headers=["运算", "何种数对产生 1", "第 k 位配对数"],
            rows=[
                ["XOR (^)", "一位 0、一位 1", "c0 × c1"],
                ["AND (&)", "两位都是 1", "c1 × (c1 - 1) / 2"],
                ["OR (|)", "不全是 0（正难则反!）", "n(n-1)/2 - c0(c0-1)/2"],
            ],
            col_widths=[120, 198, 190],
            header_size=16.5, cell_size=16.0,
            aligns=["center", "center", "center"],
            row_tones=["violet", "sky", "mint"],
        )
        C.add_rich_text_in(g, 682, 468, 508, "进阶：求“**所有子数组** XOR 之和”？转成前缀异或 `pre[i] ^ pre[j]`，瞬间套回上面的 **`c0 × c1 × 2^{k}`**！", size=16.5, color=C.TEXT_SUB, leading=1.38)
    C.add_callout(s, "s14-call", 64, 594, 1152, 58, "特别提醒：**`OR` 就是“按位拆贡献 + 正难则反”的完美结合**，减去全是 `0` 的配对即可！", tone="amber", size=18.0)
    M.save_slide(s, 14, "bitwise")


def _slide_12_contrib_wrap() -> None:
    s = M.make_slide(15, "04 · 阶段小结", "前半程小结：拆贡献三步标准化思维动作")
    steps = [
        ("1", "找原子对象", "sky", "把复杂的“全局答案”拆成独立小砖头：元素 / 数对 / 树边 / 二进制位。"),
        ("2", "写计数规则", "mint", "问自己：“满足什么条件时，这个原子恰好贡献 1 次？”务必检查重复值去重！"),
        ("3", "防溢出求和", "amber", "用乘法原理算出 `count(e)`，强转 `1LL` 后乘权值累加，必要时取模。"),
    ]
    cw, gap = 368.0, 24.0
    for idx, (num, ttl, tn, body) in enumerate(steps):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s15-s{idx}", bounds=Rect(x, 212, cw, 224)) as g:
            by = M.card_with_badge(g, x, 212, cw, 224, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, by + 16, cw - 44, body, size=18.2, color=C.TEXT, leading=1.46)
            if idx < 2:
                C.add_arrow_in(g, x + cw + 2, 324, x + cw + gap - 2, 324, color=C.PRIMARY, width=2.6)
    with s.group("s15-mid", bounds=Rect(64, 504, 1152, 72)) as g:
        C.add_card_in(g, 64, 504, 1152, 72, tone="violet", radius=14, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 504, 1096, "下半程预告：当“时间方向”或“值域形态”卡死我们时，祭出 **时间倒流（P1197）** 与 **值域 0/1 化（CF 1486D）**！", size=18.0, bold=True, color=C.TONES["violet"]["text"], valign="middle", box_h=72, leading=1.0)
    C.add_callout(s, "s15-call", 64, 594, 1152, 58, "记住：拆贡献不仅适用于计数与求和，也适用于**期望线性性（第 46 讲）**！知识网正在闭合！", tone="sky", size=18.0)
    M.save_slide(s, 15, "contrib_wrap")


def build_part1() -> None:
    _slide_01_cover()
    _slide_02_roadmap()
    _slide_03_fubini()
    _slide_04_four_carriers()
    _slide_05_cf817d_stmt()
    _slide_06_span_viz()
    _slide_07_tie_break()
    _slide_08_cf817d_c1()
    _slide_09_cf817d_c2()
    _slide_10_complement()
    _slide_11_bitwise()
    _slide_12_contrib_wrap()
