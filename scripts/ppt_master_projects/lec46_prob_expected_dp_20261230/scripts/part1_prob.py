"""Lecture 46 Part 1 (Pages 1-11): Cover, probability axioms, linearity, P1297."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 46 讲",
        title_lines=["概率论基础、", "期望 DP 与线性性"],
        subtitle_en="Probability · Linearity of Expectation · Expected DP",
        intro="先用期望线性性把难题拆成小砖头，再用倒推 DP 与自环消元稳吃省选期望题。",
        tags=[("期望线性性", "sky"), ("自环消元法", "mint"), ("正推与倒推", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 144, 424, "核心直觉：拆成砖头再相加", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        # Visual probability tree / brick decomposition (roomy spacing, zero overlap with hero formula!)
        M.pill_tag(g, 976, 274, 178, 38, "复杂随机变量 X", tone="violet", size=16.5)
        for idx, (bx, lbl, tn) in enumerate([(830, "砖头 I_{1}", "sky"), (976, "砖头 I_{2}", "mint"), (1122, "砖头 I_{3}", "amber")], 1):
            C.add_arrow_in(g, 976, 294, bx, 320, color=C.PRIMARY, width=2.2)
            M.pill_tag(g, bx, 342, 124, 40, lbl, tone=tn, size=16.5)
            C.add_arrow_in(g, bx, 364, bx, 394, color=C.TONES[tn]["strong"], width=2.2)
            C.add_rich_text_in(g, bx - 62, 400, 124, f"P(I_{{{idx}}} = 1)", size=16.0, color=C.TEXT_SUB, align="center", leading=1.0)
        # Expected DP mini bar
        C.add_card_in(g, 768, 442, 416, 134, tone="sky", radius=14)
        C.add_rich_text_in(g, 790, 456, 372, "期望 DP 黄金法则", size=17.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        # Backward chain: Start <- ... <- End
        nodes = {
            "0": (836, 534, "0", "sky"),
            "i": (976, 534, "i", "violet"),
            "n": (1116, 534, "n", "mint"),
        }
        M.draw_graph(g, nodes, [("n", "i", C.TONES["mint"]["strong"], 2.4, None, True), ("i", "0", C.TONES["violet"]["strong"], 2.4, None, True)], r=24, size=17.0)
        C.add_rich_text_in(g, 892, 488, 168, "倒推：已知终点推起点", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    finally:
        g.__exit__(None, None, None)
    C.add_formula(
        s, "s1-hero-f",
        r"E\left[\sum_{i=1}^{n} X_i\right] = \sum_{i=1}^{n} E[X_i]",
        764, 172, 424, 74, size=19.0, color=C.TEXT, align="center",
        preview_text="E[sum X_i] = sum E[X_i]",
    )
    M.save_slide(s, 1, "cover")


def _slide_02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 46 讲路线：从公理到三大母题")
    cards = [
        ("1", "概率基石", "sky", ["样本空间与互斥事件", "条件概率与独立性", "全概率公式：按原因拆分", "常见误区：独立 ≠ 互斥"]),
        ("2", "线性性神技", "mint", ["E[X + Y] = E[X] + E[Y]", "无需事件相互独立", "指示随机变量 0/1 拆解", "P1297《单选错位》"]),
        ("3", "期望 DP 铁律", "violet", ["正推概率 vs 倒推期望", "带自环方程移项消元", "P4550《收集邮票》", "P1850《换教室》"]),
        ("4", "赛场进阶", "amber", ["模意义期望与逆元", "树/图上随机游走方程", "三维建模选型对照表", "避坑双页与精选训练单"]),
    ]
    cw, ch, gap = 270.0, 396.0, 24.0
    for idx, (num, title, tone, items) in enumerate(cards):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s2-c{idx}", bounds=Rect(x, 162, cw, ch)) as g:
            by = M.card_with_badge(g, x, 162, cw, ch, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 20, by + 12, cw - 40, items, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            # Bottom difficulty badge
            M.pill_tag(g, x + cw / 2.0, 514, 180, 38, ["基础热身", "核心破局", "建模核心", "综合验收"][idx], tone=tone, size=16.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "核心节奏：**能用线性性拆开，绝不硬算全路径；必须写 DP 时，先问能不能从终点倒推！**", tone="sky", size=19.0)
    M.save_slide(s, 2, "roadmap")


def _slide_03_prob_basics() -> None:
    s = M.make_slide(3, "02 · 概率基础", "样本空间、古典概型与三大基本性质")
    with s.group("s3-left", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "1", "三大概率公理", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 86, by + 6, 516, [
            "**非负性**：对任意事件 A，都有 `0 <= P(A) <= 1`。",
            "**规范性**：全空间概率恒为 `1`，空事件概率恒为 `0`。",
            "**可加性**：互斥事件（交集为空）概率直接相加。",
            "**补事件**：`P(A') = 1 - P(A)`，正难则反第一步。",
        ], size=18.5, space_after=14)
        C.add_card_in(g, 88, 452, 512, 102, tone="amber", radius=12)
        C.add_rich_text_in(g, 110, 460, 468, "**一般容斥（不要求互斥）**", size=17.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
    with s.group("s3-right", bounds=Rect(652, 152, 564, 424)) as g:
        by = M.card_with_badge(g, 652, 152, 564, 424, "2", "古典概型与几何直觉", tone="mint", accent_top=C.TONES["mint"]["strong"])
        # Venn diagram drawn with translucent overlapping circles
        g.rect(692, 232, 484, 186, rx=14, fill="#F4F8FE", stroke=C.CARD_BORDER, stroke_width=1.4)
        C.add_rich_text_in(g, 708, 242, 80, "全空间 Ω", size=16.0, color=C.TEXT_MUTED, leading=1.0)
        g.circle(878, 326, 68, fill="#DCEBFF", fill_opacity=0.72, stroke=C.PRIMARY, stroke_width=2.0)
        g.circle(974, 326, 68, fill="#FCE7F3", fill_opacity=0.72, stroke="#E86CA0", stroke_width=2.0)
        C.add_rich_text_in(g, 826, 314, 52, "A", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 974, 314, 52, "B", size=21.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
        C.add_rich_text_in(g, 896, 314, 60, "A&B", size=16.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_bullets_in(g, 676, 496, 516, [
            "计数与概率一体两面：能算方案数就能求概率。",
            "例：两枚骰子点数和为 7 的概率 = `6 / 36 = 1/6`。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=8)
    C.add_formula(
        s, "s3-ie-f",
        r"P(A \cup B) = P(A) + P(B) - P(A \cap B)",
        102, 484, 484, 64, size=22.0, color=C.TEXT, align="center",
        preview_text="P(A U B) = P(A) + P(B) - P(A & B)",
    )
    C.add_formula(
        s, "s3-cls-f",
        r"P(A) = \frac{|A|}{|\Omega|}",
        676, 424, 516, 66, size=23.0, color=C.TONES["mint"]["text"], align="center",
        preview_text="P(A) = |A| / |Omega|",
    )
    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "先看清**样本空间是否等可能**：例如掷两枚硬币，出现“一正一反”的概率是 1/2 而非 1/3。", tone="sky", size=18.5)
    M.save_slide(s, 3, "prob_basics")


def _slide_04_cond_indep() -> None:
    s = M.make_slide(4, "02 · 概率基础", "条件概率、乘法公式与独立事件")
    with s.group("s4-top", bounds=Rect(64, 150, 1152, 190)) as g:
        C.add_card_in(g, 64, 150, 560, 190, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 166, 510, "条件概率 P(A | B)", size=22.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 204, 510, "已知事件 B 发生时，A 发生的概率（要求 P(B) > 0）：", size=17.8, color=C.TEXT_SUB, leading=1.1)
        C.add_card_in(g, 106, 244, 476, 76, tone="sky", radius=14)

        C.add_card_in(g, 656, 150, 560, 190, tone="white", radius=16, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 682, 166, 510, "乘法公式与独立性", size=22.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 204, 510, "两事件同时发生 = 先 B 后 A|B，独立时简化为：", size=17.8, color=C.TEXT_SUB, leading=1.1)
        C.add_card_in(g, 698, 244, 476, 76, tone="violet", radius=14)

    C.add_formula(
        s, "s4-cond-f",
        r"P(A \mid B) = \frac{P(A \cap B)}{P(B)}",
        114, 246, 460, 72, size=24.0, color=C.PRIMARY_DARK, align="center",
        preview_text="P(A | B) = P(A & B) / P(B)",
    )
    C.add_formula(
        s, "s4-indep-f",
        r"P(A \cap B) = P(A) \cdot P(B)",
        706, 246, 460, 72, size=24.0, color=C.TONES["violet"]["text"], align="center",
        preview_text="P(A & B) = P(A) * P(B)",
    )

    with s.group("s4-bot", bounds=Rect(64, 360, 1152, 216)) as g:
        C.add_card_in(g, 64, 360, 1152, 216, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 90, 380, 1100, "最常混淆概念辨析：互斥（Mutually Exclusive） vs 独立（Independent）", size=21.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_table_in(
            g, 90, 420, 1100, 136,
            headers=["概念", "核心判定条件", "直观含义", "若 P(A), P(B) > 0 能否同时成立"],
            rows=[
                ["互斥", "P(A 与 B 同时发生) = 0", "你发生我就绝不能发生", "不能（互斥反而强相关）"],
                ["独立", "P(A 与 B 同时发生) = P(A)·P(B)", "你发不发生完全不影响我", "能（此时 P(A)·P(B) > 0 合法）"],
            ],
            col_widths=[130, 310, 310, 350],
            header_size=17.5, cell_size=16.8,
            aligns=["center", "center", "left", "left"],
            row_tones=["pink", "mint"],
        )
    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "缩空间直觉：条件概率 `P(A | B)` 本质是把全空间从 `Ω` 缩小成 `B`，再看交集占 `B` 的比例。", tone="sky", size=18.5)
    M.save_slide(s, 4, "cond_indep")


def _slide_05_total_prob() -> None:
    s = M.make_slide(5, "02 · 概率基础", "全概率公式与贝叶斯：按原因拆分")
    with s.group("s5-viz", bounds=Rect(64, 152, 620, 424)) as g:
        C.add_card_in(g, 64, 152, 620, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 174, 560, "决策树视角：起点分叉为互斥完备的 B_{1}, B_{2}, B_{3}", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        # Tree diagram
        M.pill_tag(g, 146, 354, 96, 48, "起点", tone="slate", size=17.0)
        for by, bname, p1, p2, tn, ly_off in [
            (256, "B_{1}", "P(B_{1})", "P(A|B_{1})", "sky", -30),
            (354, "B_{2}", "P(B_{2})", "P(A|B_{2})", "mint", -26),
            (452, "B_{3}", "P(B_{3})", "P(A|B_{3})", "violet", 12),
        ]:
            C.add_arrow_in(g, 196, 354, 294, by, color=C.TONES[tn]["strong"], width=2.4)
            M.pill_tag(g, 336, by, 76, 42, bname, tone=tn, size=17.0)
            C.add_rich_text_in(g, 198, (354 + by) / 2 + ly_off, 78, p1, size=14.8, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_arrow_in(g, 376, by, 496, by, color=C.TONES[tn]["strong"], width=2.4)
            C.add_rich_text_in(g, 386, by - 28, 100, p2, size=15.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            M.pill_tag(g, 558, by, 114, 42, "达成 A", tone="amber", size=16.5)
        C.add_rich_text_in(g, 90, 514, 568, "每条路径乘起来，再把所有通往 A 的分支加起来！", size=17.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s5-rhs", bounds=Rect(708, 152, 508, 424)) as g:
        C.add_card_in(g, 708, 152, 508, 198, tone="sky", radius=16)
        C.add_rich_text_in(g, 732, 168, 460, "全概率公式（正推常用）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 732, 278, 460, "只要 B_{1}..B_{k} **两两互斥**且并集覆盖全空间 Ω，\n即可把复杂事件 A 拆成 k 个简单分支。", size=17.2, color=C.TEXT_SUB, leading=1.38)

        C.add_card_in(g, 708, 372, 508, 204, tone="violet", radius=16)
        C.add_rich_text_in(g, 732, 388, 460, "贝叶斯公式（由果溯因）", size=20.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 732, 498, 460, "分子是第 i 条分支贡献，分母是所有分支之和。\n竞赛中常用于后验概率更新与分类判定。", size=17.2, color=C.TEXT_SUB, leading=1.38)
    C.add_formula(
        s, "s5-total-f",
        r"P(A) = \sum_{i=1}^{k} P(B_i) \cdot P(A \mid B_i)",
        720, 196, 484, 78, size=19.5, color=C.TEXT, align="center",
        preview_text="P(A) = sum P(B_i) * P(A | B_i)",
    )
    C.add_formula(
        s, "s5-bayes-f",
        r"P(B_i \mid A) = \frac{P(B_i) \cdot P(A \mid B_i)}{P(A)}",
        720, 418, 484, 74, size=22.0, color=C.TEXT, align="center",
        preview_text="P(B_i | A) = P(B_i) P(A | B_i) / P(A)",
    )
    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "全概率公式就是 **期望 DP 与概率 DP 状态转移的数学骨架**——把上一层互斥决策全部加权求和。", tone="mint", size=18.5)
    M.save_slide(s, 5, "total_prob")


def _slide_06_expect_linearity() -> None:
    s = M.make_slide(6, "03 · 线性性神技", "期望定义与线性性：无需独立的魔法")
    with s.group("s6-top", bounds=Rect(64, 152, 1152, 154)) as g:
        C.add_card_in(g, 64, 152, 560, 154, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 168, 510, "数学期望定义（加权平均）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 266, 510, "直觉：重复做一万次实验，结果的长期平均值。", size=16.8, color=C.TEXT_SUB, leading=1.0)

        C.add_card_in(g, 656, 152, 560, 154, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, 168, 510, "期望的线性性（竞赛第一神技）", size=20.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 266, 510, "**无论 X 与 Y 是否独立，永远严格成立！**", size=17.2, bold=True, color=C.TONES["mint"]["text"], leading=1.0)

    with s.group("s6-bot", bounds=Rect(64, 330, 1152, 246)) as g:
        C.add_card_in(g, 64, 330, 560, 246, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 90, 350, 510, "为什么不独立也能相加？（3 行等号对齐证明）", size=19.8, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 90, 534, 510, "全程只用分配律与加法交换律，从未假设独立性。", size=16.5, color=C.TEXT_SUB, leading=1.0)

        C.add_card_in(g, 656, 330, 560, 246, tone="pink", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 682, 350, 510, "反例警示：乘法必须要求独立！", size=19.8, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_bullets_in(g, 682, 444, 510, [
            "仅当 X 与 Y 相互独立时，乘法公式才成立。",
            "典型反例：求 `E[X^{2}]`，`X` 与自己绝不独立。",
            "掷骰子：`E[X]^{2} = 12.25`，但 `E[X^{2}] = 15.17`！",
        ], size=17.8, bullet_color=C.TONES["pink"]["strong"], space_after=10)

    C.add_formula(
        s, "s6-def-f",
        r"E[X] = \sum_{i} x_i \cdot P(X = x_i)",
        90, 194, 508, 68, size=23.0, color=C.TEXT, align="center",
        preview_text="E[X] = sum x_i * P(X = x_i)",
    )
    C.add_formula(
        s, "s6-lin-f",
        r"E[aX + bY] = a \cdot E[X] + b \cdot E[Y]",
        682, 196, 508, 64, size=23.5, color=C.TEXT, align="center",
        preview_text="E[aX + bY] = a E[X] + b E[Y]",
    )
    C.add_formula(
        s, "s6-proof-f",
        r"\begin{aligned} E[X+Y] &= \sum_{\omega} (x(\omega) + y(\omega)) P(\omega) \\ &= \sum_{\omega} x(\omega) P(\omega) + \sum_{\omega} y(\omega) P(\omega) \\ &= \textcolor{#047857}{E[X] + E[Y]} \end{aligned}",
        80, 380, 528, 148, size=19.5, color=C.TEXT, align="center",
        preview_text="E[X+Y] = sum (x+y)P = E[X] + E[Y]",
    )
    C.add_formula(
        s, "s6-neq-f",
        r"E[X \cdot Y] \neq E[X] \cdot E[Y]",
        682, 382, 508, 52, size=23.0, color=C.TONES["pink"]["text"], align="center",
        preview_text="E[X * Y] != E[X] * E[Y]",
    )
    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "牢记：**加减永远随意拆，平方/乘积绝不能直接拆**——求 `E[X^{2}]` 时要多维护一层 `E[X]`！", tone="amber", size=18.5)
    M.save_slide(s, 6, "expect_linearity")


def _slide_07_indicator() -> None:
    s = M.make_slide(8, "03 · 线性性神技", "指示随机变量：把计数变成概率求和")
    with s.group("s7-top", bounds=Rect(64, 150, 1152, 158)) as g:
        C.add_card_in(g, 64, 150, 1152, 158, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 168, 1096, "什么是 0/1 指示随机变量（Indicator Random Variable）？", size=21.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 92, 202, 1096, "定义：`I_{A} = 1`（事件 A 发生）或 `0`（不发生）。把总分拆成若干个 0/1 指示变量之和，即可立刻转化为概率求和：", size=18.0, color=C.TEXT, leading=1.15)
    C.add_formula(
        s, "s7-ind-f",
        r"E[I_A] = 1 \cdot P(A) + 0 \cdot P(\overline{A}) = P(A),\qquad E[X] = \sum_{i=1}^{n} P(I_i = 1)",
        92, 228, 1096, 76, size=19.8, color=C.PRIMARY_DARK, align="center",
        preview_text="E[I_A] = P(A), E[X] = sum P(I_i = 1)",
    )

    cases = [
        ("1", "随机排列不动点", "sky", "1..n 随机排列中，a[i]=i 的期望个数？", "设 `I_{i} = [a[i] = i]`。\n每个位置 `P(I_{i} = 1) = 1/n`。\n不独立也能相加：**n · (1/n) = 1**！"),
        ("2", "随机排列逆序对", "mint", "1..n 随机排列中，逆序对期望总数？", "每对 `(i < j)` 设 `I_{i,j} = [a[i]>a[j]]`。\n对称性得 `P(I_{i,j} = 1) = 1/2`。\n共 `n(n-1)/2` 对，答：**n(n-1)/4**！"),
        ("3", "区间覆盖/染色期望", "violet", "随机选 k 次（单格不被染概率 q），求被染格数？", "对每格 i 设 `I_{i} = [被染到]`。\n单格不被染概率 `q^{k}`，\n故 `P(I_{i}=1) = 1 - q^{k}`，相加！"),
    ]
    cw, gap = 368.0, 24.0
    for idx, (num, title, tone, q, ans) in enumerate(cases):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s7-c{idx}", bounds=Rect(x, 328, cw, 248)) as g:
            by = M.card_with_badge(g, x, 328, cw, 248, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 20, by + 4, cw - 40, q, size=17.2, bold=True, color=C.TONES[tone]["text"], leading=1.3)
            C.add_card_in(g, x + 18, by + 64, cw - 36, 118, tone=tone, radius=12)
            C.add_rich_text_in(g, x + 32, by + 76, cw - 64, ans, size=17.2, color=C.TEXT, leading=1.36)
    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "破局口诀：看到“求期望个数/期望和”，第一反应不是算总方案，而是问“**单个小元素贡献的概率是多少？**”", tone="mint", size=18.5)
    M.save_slide(s, 8, "indicator")


def _slide_08_p1297_stmt() -> None:
    s = M.make_slide(9, "04 · 母题一：P1297", "洛谷 P1297《单选错位》：题意与数据生成")
    with s.group("s8-left", bounds=Rect(64, 152, 590, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 590, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 8, 542, [
            "共 n 道单选题（`n <= 10^{7}`），第 i 题有 `a[i]` 个选项。",
            "考生把第 i 题的答案抄到了**第 `(i mod n) + 1` 题**上（整体右移一格，第 n 题抄到第 1 题）。",
            "每题真实答案在 `1..a[i]` 中**独立等概率随机**。",
            "求期望做对的题数，保留 **3 位小数**。",
        ], size=18.5, space_after=15)
        C.add_card_in(g, 88, 456, 542, 96, tone="pink", radius=12)
        C.add_rich_text_in(g, 110, 474, 498, "**难点警示**\n`n <= 10^{7}`，绝不能做 `O(n^{2})` DP，必须 `O(n)` 一次扫完！", size=17.5, color=C.TONES["pink"]["text"], leading=1.35)

    with s.group("s8-right", bounds=Rect(678, 152, 538, 424)) as g:
        C.add_card_in(g, 678, 152, 538, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 704, 174, 486, "错位示意图（n = 4）", size=20.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 704, 224, 486, "抄来答案范围（1..a[pre]）：", size=17.0, color=C.TEXT_SUB, leading=1.0)
        C.add_array_strip_in(g, 738, 256, ["a[4]", "a[1]", "a[2]", "a[3]"], cell_w=96, cell_h=48, gap=14, tones=["amber", "sky", "sky", "sky"], val_size=17.0)
        for cx in [786, 896, 1006, 1116]:
            C.add_arrow_in(g, cx, 308, cx, 354, color=C.PRIMARY, width=2.4)
        C.add_rich_text_in(g, 704, 362, 486, "填入题号（i）：", size=17.0, color=C.TEXT_SUB, leading=1.0)
        C.add_array_strip_in(g, 738, 394, ["题 1", "题 2", "题 3", "题 4"], cell_w=96, cell_h=48, gap=14, tones=["mint", "mint", "mint", "mint"], val_size=17.0)
        C.add_card_in(g, 704, 472, 486, 80, tone="slate", radius=12)
        C.add_rich_text_in(g, 724, 488, 446, "生成公式：`a[i] = (1LL·a[i-1]·A + B) % 100000001`\n最后统一：`a[i] = a[i] % C + 1`（**防 32 位溢出**）", size=16.0, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s8-call", 64, 594, 1152, 58, "先想：第 i 题做对和第 `i+1` 题做对**显然不独立**（共用 `a[i]`）——但期望线性性根本不在乎！", tone="sky", size=18.5)
    M.save_slide(s, 9, "p1297_stmt")


def _slide_09_p1297_derive() -> None:
    s = M.make_slide(10, "04 · 母题一：P1297", "单题做对概率推导：分两种大小关系讨论")
    with s.group("s9-cases", bounds=Rect(64, 152, 1152, 260)) as g:
        # Case 1: a[pre] <= a[i]
        C.add_card_in(g, 64, 152, 560, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 174, 510, "情形 1：`a[pre] <= a[i]`（选项变多了）", size=20.8, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 214, 510, "抄来的答案 `x` 一定落在 `1..a[i]` 的范围内。\n无论 `x` 取何值，真实答案 `y` 撞上 `x` 的概率都是：", size=18.2, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 110, 304, 468, 86, tone="sky", radius=14)

        # Case 2: a[pre] > a[i]
        C.add_card_in(g, 656, 152, 560, 260, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, 174, 510, "情形 2：`a[pre] > a[i]`（选项变少了）", size=20.8, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 214, 510, "先要求抄来的 `x` 落在 `1..a[i]`（概率 `a[i]/a[pre]`），\n再要求真实答案 `y` 刚好等于 `x`（概率 `1/a[i]`）：", size=18.2, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 702, 304, 468, 86, tone="mint", radius=14)

    with s.group("s9-merge", bounds=Rect(64, 434, 1152, 144)) as g:
        C.add_card_in(g, 64, 434, 1152, 144, tone="violet", radius=16)
        C.add_rich_text_in(g, 92, 452, 1096, "两种情形惊人统一 + 样例手算验证（`n=3, A=1, B=1, C=2, a[1]=1`）", size=19.8, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 614, 492, 568, "mod 2 后 `a = [2, 1, 2]` → `1/2 + 1/2 + 1/2 = 1.500`", size=18.2, bold=True, color=C.TEXT, leading=1.0)
        C.add_rich_text_in(g, 614, 532, 568, "重合区间 `min(a[i], a[pre])` 除以 `a[i]·a[pre]` 约分即得！", size=17.2, color=C.TEXT_SUB, leading=1.0)

    C.add_formula(
        s, "s9-c1-f",
        r"P(y = x) = \frac{1}{a_i}",
        118, 310, 452, 74, size=26.0, color=C.PRIMARY_DARK, align="center",
        preview_text="P(y = x) = 1 / a_i",
    )
    C.add_formula(
        s, "s9-c2-f",
        r"\frac{a_i}{a_{\mathrm{pre}}} \cdot \frac{1}{a_i} = \frac{1}{a_{\mathrm{pre}}}",
        710, 310, 452, 74, size=24.0, color=C.TONES["mint"]["text"], align="center",
        preview_text="(a_i / a_pre) * (1 / a_i) = 1 / a_pre",
    )
    C.add_formula(
        s, "s9-all-f",
        r"E[X] = \sum_{i=1}^{n} \frac{1}{\max(a_i, a_{\mathrm{pre}})}",
        90, 476, 506, 86, size=23.5, color=C.TEXT, align="center",
        preview_text="E[X] = sum 1 / max(a_i, a_pre)",
    )
    C.add_callout(s, "s9-call", 64, 594, 1152, 58, "特别注意环边界：第 1 题对应的前驱是 `pre = n`（若 `n = 1`，则 `pre = 1`，答案 `1 / a[1]`）。", tone="amber", size=18.5)
    M.save_slide(s, 10, "p1297_derive")


def _slide_10_p1297_code1() -> None:
    M.add_code_slide(
        11, "04 · 母题一：P1297", "P1297 完整代码（1/2）：读入与防溢出生成", "p1297_code1",
        M.P1297_CODE, "p1297.cpp", 1, 11, [10, 11],
        "核心要点",
        [
            "开 `int a[Maxn + 5]`，`10^{7}` 个 `int` 仅占约 `40 MB`。",
            "先在 `100000001` 模意义下递推，**全部生成完**再 `% C + 1`。",
            "`(ll)a[i - 1] * A + B` 强转 64 位，防止 `10^{16}` 溢出。",
        ],
        "常见 WA 陷阱",
        "若一边递推一边做 `a[i] = a[i] % C + 1`，会破坏后续 `a[i + 1]` 的递推种子！\n**必须分两个 for 循环**。",
        "严格遵循 `CPP_STYLE_SPEC.md`：Allman 大括号、`scanf` 高速读入、`Maxn + 5` 全局静态数组。",
        "sky",
    )


def _slide_11_p1297_code2() -> None:
    M.add_code_slide(
        12, "04 · 母题一：P1297", "P1297 完整代码（2/2）：线性性累加输出", "p1297_code2",
        M.P1297_CODE, "p1297.cpp", 12, 22, [13, 17, 18],
        "核心要点",
        [
            "第 2 个循环再做 `% C + 1`，与递推完全解耦。",
            "`pre = (i == 1 ? n : i - 1)` 优雅处理环边界。",
            "`1.0 / max(a[i], a[pre])` 确保浮点除法。",
        ],
        "测试验收结果",
        "样例 `3 1 1 2 1` → 输出 `1.500`；\n边界 `n = 1` (`1 0 0 1 0`) → 输出 `1.000`。\n`g++-15 -O2 -Wall -Wextra -Werror` 零警告。",
        "遇到 `10^{7}` 数据量用 `scanf/printf` 稳健不超时，输出精度 `%.3f` 严格对齐题意。",
        "mint",
    )


def _slide_06b_linearity_dice_viz() -> None:
    s = M.make_slide(7, "03 · 线性性图解", "直观验证：相关变量也能直接拆！E[X + Y] = E[X] + E[Y]")
    with s.group("s7v-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "例", "抛 1 枚骰子：X = 点数奇偶，Y = 点数>=4", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 88, by + 12, 512, 232,
            headers=["点数", "1", "2", "3", "4", "5", "6"],
            rows=[
                ["X (奇数)", "1", "0", "1", "0", "1", "0"],
                ["Y (>=4)", "0", "0", "0", "1", "1", "1"],
                ["X + Y", "1", "0", "1", "1", "2", "1"],
            ],
            col_widths=[122, 65, 65, 65, 65, 65, 65],
            header_size=16.0, cell_size=16.8,
            aligns=["center"] * 7,
            row_tones=["sky", "mint", "violet"],
        )
        C.add_rich_text_in(g, 88, 496, 512, "分别算：**`E[X] = 3/6 = 0.5`**，**`E[Y] = 3/6 = 0.5`**", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    with s.group("s7v-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "神", "不用管 X 和 Y 是否独立！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 696, 238, 476, 66, "直接按结果算：E[X + Y]", subtitle="(1+0+1+1+2+1) / 6 = 6 / 6 = 1.0", tone="violet", title_size=18.0, sub_size=14.5)
        C.add_arrow_in(g, 934, 306, 934, 336, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_flow_node_in(g, 696, 338, 476, 66, "拆开分别算：E[X] + E[Y]", subtitle="0.5 + 0.5 = 1.0（分毫不差！）", tone="mint", title_size=18.0, sub_size=14.5)
        C.add_card_in(g, 696, 434, 476, 96, tone="pink", radius=14)
        C.add_rich_text_in(g, 718, 452, 432, "警告：**`E[X × Y] = E[X] × E[Y]`** 必须独立！\n**`E[X + Y] = E[X] + E[Y]`** 永远成立！", size=16.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.38)
    C.add_callout(s, "s7v-call", 64, 594, 1152, 58, "牢记竞赛第一神技：**求和期望拆成单个指示变量期望之和，永远不用管它们是否相关！**", tone="mint", size=18.0)
    M.save_slide(s, 7, "linearity_dice_viz")


def build_part1() -> None:
    _slide_01_cover()
    _slide_02_roadmap()
    _slide_03_prob_basics()
    _slide_04_cond_indep()
    _slide_05_total_prob()
    _slide_06_expect_linearity()
    _slide_06b_linearity_dice_viz()
    _slide_07_indicator()
    _slide_08_p1297_stmt()
    _slide_09_p1297_derive()
    _slide_10_p1297_code1()
    _slide_11_p1297_code2()
