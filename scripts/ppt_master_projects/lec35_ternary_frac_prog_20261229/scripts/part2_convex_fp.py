"""Part 2 (Slides 19–33): Convexity Intuition, 0-1 Fractional Programming & P4377."""

from __future__ import annotations

import math

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_19_convex_vs_concave() -> None:
    s = M.make_slide(19, "06 · 凸函数直觉", "凸函数 vs 凹函数：看弦在曲线上方还是下方")
    with s.group("s19-left", bounds=Rect(64, 146, 562, 438)) as g:
        C.add_card_in(g, 64, 146, 562, 438, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 86, 162, 236, 32, "凸函数（碗形 · 下凸）", tone="sky", size=16.5)
        pb = M.PlotBox(108, 234, 474, 228, 0.0, 1.0, 0.0, 4.6)
        pb.draw_axes(g, xlabel="x", ylabel="f(x)")
        fn_c = lambda x: 0.6 + 13.0 * ((x - 0.5) ** 2)
        pb.draw_curve(g, fn_c, color=C.PRIMARY, width=3.4)
        # Chord between x1=0.14 and x2=0.86
        x1, x2 = 0.14, 0.86
        xm = 0.5 * x1 + 0.5 * x2
        ym_line = 0.5 * fn_c(x1) + 0.5 * fn_c(x2)
        g.line(pb.sx(x1), pb.sy(fn_c(x1)), pb.sx(x2), pb.sy(fn_c(x2)), stroke="#E86CA0", stroke_width=2.4, dash="6,4")
        pb.dot(g, x1, fn_c(x1), r=6, stroke=C.PRIMARY_DARK)
        pb.dot(g, x2, fn_c(x2), r=6, stroke=C.PRIMARY_DARK)
        pb.dot(g, xm, ym_line, r=6, fill="#FCEFF6", stroke="#E86CA0")
        pb.dot(g, xm, fn_c(xm), r=6, fill="#ECFDF5", stroke="#10B981")
        g.line(pb.sx(xm), pb.sy(fn_c(xm)) - 6, pb.sx(xm), pb.sy(ym_line) + 6, stroke="#10B981", stroke_width=2.0)
        M.pill_tag(g, pb.sx(xm), pb.sy(ym_line) - 22, 160, 26, "弦在中点上方", tone="pink", size=16.0)
        M.pill_tag(g, pb.sx(xm), pb.sy(fn_c(xm)) + 26, 120, 26, "谷底求极小", tone="mint", size=16.0)
        C.add_rich_text_in(g, 86, 496, 518, "`f(λx + (1-λ)y) ≤ λf(x) + (1-λ)f(y)`\n斜率随 `x` 单调递增 → **可直接三分求极小值**", size=18.0, color=C.TEXT_SUB, align="center", leading=1.35)
    with s.group("s19-right", bounds=Rect(654, 146, 562, 438)) as g:
        C.add_card_in(g, 654, 146, 562, 438, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 676, 162, 236, 32, "凹函数（拱形 · 上凸）", tone="violet", size=16.5)
        pb = M.PlotBox(698, 234, 474, 228, 0.0, 1.0, 0.0, 4.6)
        pb.draw_axes(g, xlabel="x", ylabel="f(x)")
        fn_v = lambda x: 3.9 - 13.0 * ((x - 0.5) ** 2)
        pb.draw_curve(g, fn_v, color="#8B5CF6", width=3.4)
        x1, x2 = 0.14, 0.86
        xm = 0.5
        ym_line = 0.5 * fn_v(x1) + 0.5 * fn_v(x2)
        g.line(pb.sx(x1), pb.sy(fn_v(x1)), pb.sx(x2), pb.sy(fn_v(x2)), stroke="#E86CA0", stroke_width=2.4, dash="6,4")
        pb.dot(g, x1, fn_v(x1), r=6, stroke="#6D28D9")
        pb.dot(g, x2, fn_v(x2), r=6, stroke="#6D28D9")
        pb.dot(g, xm, ym_line, r=6, fill="#FCEFF6", stroke="#E86CA0")
        pb.dot(g, xm, fn_v(xm), r=6, fill="#ECFDF5", stroke="#10B981")
        g.line(pb.sx(xm), pb.sy(ym_line) - 6, pb.sx(xm), pb.sy(fn_v(xm)) + 6, stroke="#10B981", stroke_width=2.0)
        M.pill_tag(g, pb.sx(xm), pb.sy(fn_v(xm)) - 22, 120, 26, "峰顶求极大", tone="mint", size=16.0)
        M.pill_tag(g, pb.sx(xm), pb.sy(ym_line) + 24, 160, 26, "弦在中点下方", tone="pink", size=16.0)
        C.add_rich_text_in(g, 676, 496, 518, "`f(λx + (1-λ)y) ≥ λf(x) + (1-λ)f(y)`\n斜率随 `x` 单调递减 → **可直接三分求极大值**", size=18.0, color=C.TEXT_SUB, align="center", leading=1.35)
    C.add_callout(s, "s19-call", 64, 602, 1152, 54, "速记口诀：凸函数「碗能盛水」（弦在上方）；凹函数「拱桥挡雨」（弦在下方）。（严格凸/凹无平段！）", tone="amber", size=18.5)
    M.save_slide(s, 19, "convex_vs_concave")


def slide_20_convex_rules() -> None:
    s = M.make_slide(20, "06 · 凸函数直觉", "四大保凸操作与竞赛常见凸函数速查表")
    with s.group("s20-tbl", bounds=Rect(64, 148, 1152, 366)) as g:
        C.add_table_in(
            g, 64, 148, 1152, 366,
            headers=["原型 / 保凸规则", "数学形式", "直观几何含义", "竞赛典型出现场景"],
            rows=[
                ["非负线性组合", "α·f(x) + β·g(x) (α, β ≥ 0)", "碗形加碗形，越加越深仍是碗", "多点总代价/总距离求和"],
                ["逐点取最大值", "max(f_{1}(x), ..., f_{m}(x))", "多条曲线的上包络仍是下凸", "洛谷 P1883《函数》"],
                ["仿射复合保凸", "f(ax + b) 仍为凸函数", "横向平移/缩放/翻转不改弯曲方向", "变量替换、坐标变换"],
                ["绝对值距离函数", "w_{i}·|x - a_{i}| (w_{i} > 0)", "V 形折线在 a_{i} 处折弯（非严格凸）", "货仓选址（加权中位数）"],
                ["二次函数原型", "ax^{2} + bx + c (a > 0)", "开口向上的光滑抛物线（严格凸）", "方差最小、能量与代价"],
            ],
            col_widths=[2.1, 2.9, 2.9, 2.1],
            header_size=18.5, cell_size=17.5,
            row_tones=[None, "sky", None, "amber", "mint"],
        )
    with s.group("s20-warn", bounds=Rect(64, 532, 1152, 58)) as g:
        C.add_card_in(g, 64, 532, 1152, 58, tone="pink", radius=12, accent_left="#E86CA0")
        C.add_rich_text_in(g, 88, 540, 1104, "注意反例：**min(f(x), g(x))** 与 **f(x) - g(x)** 通常**不保凸**！遇到相减或取 `min` 必须画图重判！", size=18.5, color="#BE2E6B", code_color="#BE2E6B", bold=True, align="center", valign="middle", box_h=42, leading=1.0)
    C.add_callout(s, "s20-call", 64, 606, 1152, 52, "解题武器：只要能把目标函数拆成「若干凸函数相加或取 max」，就立刻获得了三分法的使用许可证！", tone="sky", size=18.5)
    M.save_slide(s, 20, "convex_rules")


def slide_21_sum_examples() -> None:
    s = M.make_slide(21, "06 · 凸函数直觉", "曲线叠加实证：距离和与平方和为何必单谷？")
    with s.group("s21-left", bounds=Rect(64, 146, 562, 438)) as g:
        C.add_card_in(g, 64, 146, 562, 438, tone="white", radius=16, accent_top="#F59E0B")
        C.add_chip_in(g, 86, 162, 336, 32, "分段线性：|x - a_{i}| 之和 (1, 3, 6)", tone="amber", size=16.0)
        pb = M.PlotBox(106, 236, 478, 232, 0.0, 7.0, 0.0, 13.0)
        pb.draw_axes(g, xlabel="x", ylabel="y")
        # Draw individual components dashed
        for ai, col in [(1.0, "#CBD5E1"), (3.0, "#CBD5E1"), (6.0, "#CBD5E1")]:
            pb.draw_curve(g, lambda x, a=ai: abs(x - a), color=col, width=1.8, dash="5,4", samples=80)
        fn_abs = lambda x: abs(x - 1.0) + abs(x - 3.0) + abs(x - 6.0)
        pb.draw_curve(g, fn_abs, color="#F59E0B", width=3.6, samples=140)
        pb.dot(g, 3.0, fn_abs(3.0), r=7, fill="#10B981", stroke="#047857")
        M.pill_tag(g, pb.sx(3.0), pb.sy(fn_abs(3.0)) - 26, 218, 28, "极小值 x = 3 (中位数)", tone="mint", size=16.0)
        C.add_rich_text_in(g, 86, 498, 518, "三条折线叠加后仍呈「下凸碗形」\n（偶数个点时中间 `[a_{k}, a_{k+1}]` 为**水平平段**，直接取中位数！）", size=17.5, color=C.TEXT_SUB, align="center", leading=1.34)
    with s.group("s21-right", bounds=Rect(654, 146, 562, 438)) as g:
        C.add_card_in(g, 654, 146, 562, 438, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 676, 162, 356, 32, "光滑抛物线：(x - a_{i})^{2} 之和 (1, 3, 6)", tone="sky", size=16.0)
        pb = M.PlotBox(696, 236, 478, 232, 0.0, 7.0, 0.0, 56.0)
        pb.draw_axes(g, xlabel="x", ylabel="y")
        for ai in (1.0, 3.0, 6.0):
            pb.draw_curve(g, lambda x, a=ai: (x - a) ** 2, color="#CBD5E1", width=1.8, dash="5,4", samples=80)
        fn_sq = lambda x: (x - 1.0) ** 2 + (x - 3.0) ** 2 + (x - 6.0) ** 2
        pb.draw_curve(g, fn_sq, color=C.PRIMARY, width=3.6, samples=140)
        x_avg = (1.0 + 3.0 + 6.0) / 3.0
        pb.dot(g, x_avg, fn_sq(x_avg), r=7, fill="#10B981", stroke="#047857")
        M.pill_tag(g, pb.sx(x_avg), pb.sy(fn_sq(x_avg)) - 26, 248, 28, "极小值 x = 3.33 (平均数)", tone="mint", size=16.0)
        C.add_rich_text_in(g, 676, 498, 518, "三条抛物线叠加仍是**严格凸抛物线**，\n且极小值恰好落在算术平均数（无平段，放心三分！）", size=17.5, color=C.TEXT_SUB, align="center", leading=1.34)
    C.add_callout(s, "s21-call", 64, 602, 1152, 54, "竞赛妙用：识别出 `|x - a_{i}|` 之和直接中位数 `O(n log n)`；复杂凸函数才祭出三分法！", tone="mint", size=18.5)
    M.save_slide(s, 21, "sum_examples")


def slide_22_stage_preview() -> None:
    s = M.make_slide(22, "06 · 凸函数直觉", "视野拉远：凸性直觉如何贯穿 Stage 5 与 Stage 6？")
    with s.group("s22-flow", bounds=Rect(64, 152, 1152, 336)) as g:
        specs = [
            ("本讲 · 第 35 讲", "单峰 / 凸函数三分", "sky", C.PRIMARY,
             "直接对自变量 x 三等分，\n100 轮精准锁定唯一极值点。",
             lambda x: 0.9 + 2.8 * ((x - 0.5) ** 2) * 3.8),
            ("进阶 · Stage 6", "斜率优化 DP", "violet", "#8B5CF6",
             "维护决策点下凸壳，\n用斜率单调的直线切出最优转移。",
             lambda x: 0.7 + 3.0 * (x ** 2)),
            ("进阶 · Stage 6", "WQS 二分（带权二分）", "mint", "#10B981",
             "恰好选 k 个的函数 g(k) 是凸的：\n二分惩罚斜率 λ 去「切」g(k)！",
             lambda x: 3.8 - 10.0 * ((x - 0.55) ** 2)),
        ]
        cw = (1152 - 64) / 3.0
        for i, (tag, tt, tn, col, desc, fn) in enumerate(specs):
            x = 64 + i * (cw + 32)
            C.add_card_in(g, x, 152, cw, 336, tone="white", radius=16, accent_top=col)
            C.add_chip_in(g, x + 22, 170, 176, 30, tag, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 22, 212, cw - 44, tt, size=22.0, color=C.TEXT, bold=True, align="center", leading=1.0)
            # Mini plot
            pb = M.PlotBox(x + 44, 256, cw - 88, 126, 0.0, 1.0, 0.2, 4.4)
            pb.draw_axes(g, xlabel="", ylabel="", show_grid=True)
            pb.draw_curve(g, fn, color=col, width=3.0)
            if i == 1:
                g.line(pb.sx(0.15), pb.sy(0.85), pb.sx(0.95), pb.sy(3.15), stroke="#E86CA0", stroke_width=2.2, dash="5,4")
                pb.dot(g, 0.48, fn(0.48), r=5.5, stroke="#E86CA0")
            elif i == 2:
                g.line(pb.sx(0.12), pb.sy(2.40), pb.sx(0.95), pb.sy(4.25), stroke="#E86CA0", stroke_width=2.2, dash="5,4")
                pb.dot(g, 0.66, fn(0.66), r=5.5, stroke="#E86CA0")
            else:
                pb.dot(g, 0.50, fn(0.50), r=5.5, fill="#10B981", stroke="#047857")
            C.add_rich_text_in(g, x + 22, 404, cw - 44, desc, size=17.5, color=C.TEXT_SUB, align="center", leading=1.36)
            if i < 2:
                C.add_arrow_in(g, x + cw + 4, 320, x + cw + 28, 320, color=C.PRIMARY, width=2.8)
    with s.group("s22-note", bounds=Rect(64, 510, 1152, 76)) as g:
        C.add_card_in(g, 64, 510, 1152, 76, tone="slate", radius=14, accent_left="#64748B")
        C.add_rich_text_in(g, 88, 520, 1104, "共同灵魂：**凸函数的导数（斜率）单调！**\n现在先把「看形状、找切点、证单调」的直觉练熟，将来学到 Stage 6 就能一眼看穿 DP 优化本质。", size=18.5, color=C.TEXT, align="center", valign="middle", box_h=56, leading=1.32)
    C.add_callout(s, "s22-call", 64, 604, 1152, 54, "下一节切换主线：如何优化「sum(a) / sum(b)」这类无法直接贪心或 DP 的比值目标？", tone="mint", size=19.0)
    M.save_slide(s, 22, "stage_preview")


def slide_23_why_ratio_fails() -> None:
    s = M.make_slide(23, "07 · 0-1分数规划", "破局追问：为什么比值最值不能直接贪心或 DP？")
    with s.group("s23-top", bounds=Rect(64, 148, 1152, 232)) as g:
        C.add_card_in(g, 64, 148, 1152, 232, tone="white", radius=16, accent_top="#E86CA0")
        C.add_rich_text_in(g, 88, 166, 1104, "反例：从下列 3 个物品中**恰好选 2 个**，最大化 `sum(a) / sum(b)`", size=20.0, color=C.TEXT, bold=True, align="center", leading=1.0)
        C.add_table_in(
            g, 114, 214, 1052, 142,
            headers=["物品", "分子 a_{i}", "分母 b_{i}", "单项比值 a_{i} / b_{i}", "直觉排名"],
            rows=[
                ["物品 1", "10", "10", "1.00", "第 2 名"],
                ["物品 2", "100", "1000", "0.10", "第 3 名（看似很差）"],
                ["物品 3", "2", "1", "2.00", "第 1 名"],
            ],
            col_widths=[1.8, 1.5, 1.5, 2.4, 2.8],
            header_size=18.0, cell_size=17.5, col_code={1, 2, 3},
            row_tones=[None, "pink", "mint"],
        )
    with s.group("s23-bot", bounds=Rect(64, 400, 1152, 188)) as g:
        C.add_card_in(g, 64, 400, 562, 188, tone="mint", radius=16, accent_left="#10B981")
        C.add_chip_in(g, 88, 418, 286, 32, "选物品 1 + 3（按比值贪心）", tone="mint", size=16.0)
        C.add_rich_text_in(g, 88, 466, 514, "`(10 + 2) / (10 + 1) = 12 / 11` 约 `1.09`", size=22.0, color="#047857", bold=True, align="center", leading=1.0)
        C.add_rich_text_in(g, 88, 512, 514, "但把物品 1 换成 `(a=5, b=2)` 呢？比值 **2.5**；\n换成 **`(a=10, b=10)` vs `(a=100, b=101)`**：分母权重不同！", size=17.0, color=C.TEXT_SUB, align="center", leading=1.32)
        C.add_card_in(g, 654, 400, 562, 188, tone="pink", radius=16, accent_left="#E86CA0")
        C.add_chip_in(g, 678, 418, 286, 32, "为什么「分母不同」会翻车？", tone="pink", size=16.0)
        C.add_rich_text_in(g, 678, 466, 514, "**反例：再加物品 4 `(a=15, b=10)` vs `(a=16, b=11)`**", size=18.0, color="#BE2E6B", bold=True, align="center", leading=1.0)
        C.add_rich_text_in(g, 678, 506, 514, "`15/10 = 1.50 > 16/11 = 1.45`（单项 4 更优），\n可配物品 3 `(2, 1)` 后：`17/11 = 1.545 > 18/12 = 1.50`；\n若配 `(20, 100)` 则 `35/110 = 0.318 < 36/111 = 0.324`！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.28)
    C.add_callout(s, "s23-call", 64, 606, 1152, 52, "本质症结：分子与分母同时相加，局部最优比值会随已有分母大小翻转——没有独立可加性！", tone="amber", size=18.5)
    M.save_slide(s, 23, "why_ratio_fails")


def slide_24_fp_algebra() -> None:
    s = M.make_slide(24, "07 · 0-1分数规划", "核心等价变形：一步移项消灭分数线！")
    with s.group("s24-chain", bounds=Rect(64, 152, 740, 434)) as g:
        C.add_card_in(g, 64, 152, 740, 434, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 170, 688, "目标：是否存在一种选法 `x_{i}` 取 `{0, 1}`，使总比值达到 `mid`？", size=19.5, color=C.TEXT, bold=True, align="center", leading=1.0)
        labels = [
            ("① 判定目标", "slate"),
            ("② 乘正分母", "sky"),
            ("③ 移项合并", "violet"),
            ("④ 独立新权", "mint"),
        ]
        sy = 214.0
        for i, (lbl, tn) in enumerate(labels):
            C.add_card_in(g, 96, sy, 676, 70, tone=tn, radius=12, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, 118, sy, 146, lbl, size=17.5, bold=True, color=C.TONES[tn]["text"], valign="middle", box_h=70, leading=1.0)
            if i < 3:
                C.add_arrow_in(g, 434, sy + 72, 434, sy + 92, color=C.PRIMARY, width=2.4)
            sy += 94.0
    for i, (tex, tn, sz) in enumerate([
        (r"\frac{\sum a_i x_i}{\sum b_i x_i} \ge \mathrm{mid}", "slate", 16.5),
        (r"\sum a_i x_i \ge \mathrm{mid} \cdot \sum b_i x_i", "sky", 18.0),
        (r"\sum (a_i - \mathrm{mid} \cdot b_i) x_i \ge 0", "violet", 18.0),
        (r"\max \sum c_i x_i \ge 0,\quad c_i = a_i - \mathrm{mid} \cdot b_i", "mint", 17.5),
    ]):
        C.add_formula(s, f"s24-f{i}", tex, 268, 218 + i * 94.0, 492, 62, size=sz, color=C.TONES[tn]["text"])
    with s.group("s24-warn", bounds=Rect(826, 152, 390, 434)) as g:
        by1 = M.card_with_badge(g, 826, 152, 390, 214, "!", "第一生死前提", tone="pink", accent_top="#E86CA0", title_size=22.0)
        C.add_rich_text_in(
            g, 848, by1 + 2, 346,
            "分母必须严格为正：",
            size=18.0, color="#BE2E6B", bold=True, align="center", leading=1.0,
        )
        C.add_rich_text_in(
            g, 848, by1 + 98, 346,
            "若分母可能为负，乘过去不等号必须翻转；若为 0 则无意义！",
            size=16.5, color=C.TEXT_SUB, align="center", leading=1.30,
        )
        by2 = M.card_with_badge(g, 826, 386, 390, 200, "√", "最小值对称变形", tone="mint", accent_top="#10B981", title_size=22.0)
        C.add_rich_text_in(
            g, 848, by2 + 8, 346,
            "求**最小比值**时对称变形为：",
            size=18.0, color="#047857", bold=True, align="center", leading=1.0,
        )
    C.add_formula(s, "s24-pos-f", r"\sum b_i x_i > 0", 848, by1 + 32, 346, 62, size=20.0, color="#BE2E6B")
    C.add_formula(s, "s24-min-f", r"\min \sum (a_i - \mathrm{mid} \cdot b_i) \le 0", 840, by2 + 44, 362, 66, size=16.5, color="#047857")
    C.add_callout(s, "s24-call", 64, 606, 1152, 52, "魔法发生：移项之后，`mid` 是固定常数，新权 `c_{i}` 完全独立可加——贪心、背包、负环全部复活！", tone="mint", size=18.5)
    M.save_slide(s, 24, "fp_algebra")


def slide_25_g_monotonicity() -> None:
    s = M.make_slide(25, "07 · 0-1分数规划", "单调性证明：为什么 g(mid) 一定可以二分？")
    with s.group("s25-left", bounds=Rect(64, 146, 670, 442)) as g:
        C.add_card_in(g, 64, 146, 670, 442, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, 164, 622, "定义函数 `g(mid)`：随 `mid` 增大严格递减", size=19.5, color=C.TEXT, bold=True, align="center", leading=1.0)
        pb = M.PlotBox(118, 228, 562, 264, 0.0, 2.5, -2.5, 5.6)
        pb.draw_axes(g, xlabel="mid", ylabel="g(mid)", y_zero_axis=True)
        # g(mid) = max over several feasible subsets, piecewise linear strictly decreasing!
        subsets = [(4.0, 3.0), (5.0, 4.5), (3.0, 1.5)]  # (sum a, sum b) -> line a - b*mid
        for sa, sb in subsets:
            pb.draw_curve(g, lambda m, a=sa, b=sb: a - b * m, color="#CBD5E1", width=1.8, dash="5,4")
        fn_g = lambda m: max(a - b * m for a, b in subsets)
        pb.shade_x(g, 0.0, 2.0, fill="#A7F3D0", opacity=0.22)
        pb.shade_x(g, 2.0, 2.5, fill="#F5B7D2", opacity=0.22)
        pb.draw_curve(g, fn_g, color=C.PRIMARY_DARK, width=3.6, samples=120)
        pb.dot(g, 2.0, 0.0, r=7.5, fill="#10B981", stroke="#047857")
        M.pill_tag(g, pb.sx(0.95), pb.sy(2.4) - 24, 184, 28, "g(mid) ≥ 0：可行", tone="mint", size=16.0)
        M.pill_tag(g, pb.sx(2.28), pb.sy(-1.95), 118, 28, "不可行", tone="pink", size=16.0)
        M.pill_tag(g, pb.sx(1.38), pb.sy(0.0) + 34, 168, 28, "唯一零点 = 最优解", tone="sky", size=16.0)
        C.add_rich_text_in(g, 88, 520, 622, "每一种选法对应一条直线 `y = sum(a) - sum(b)·mid`，斜率 **`-sum(b) < 0`**！", size=18.0, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s25-right", bounds=Rect(754, 146, 462, 442)) as g:
        by1 = M.card_with_badge(g, 754, 146, 462, 214, "1", "严格递减两行证明", tone="sky", accent_top=C.PRIMARY, title_size=21.5)
        C.add_bullets_in(g, 776, by1, 418, [
            "因为每条直线斜率 `-sum(b) < 0`，随 `mid` 增大必严格下降。",
            "多个严格递减函数取 `max`，结果 `g(mid)` **仍严格递减**！",
        ], size=18.0, space_after=10)
        by2 = M.card_with_badge(g, 754, 378, 462, 210, "2", "同时顺带白嫖「凸性」", tone="violet", accent_top="#8B5CF6", title_size=21.5)
        C.add_bullets_in(g, 776, by2, 418, [
            "直线是凸函数，取 `max` 保凸，所以 `g(mid)` 还是**分段线性凸函数**。",
            "且它与 x 轴**有且仅有 1 个零点**，恰好等于最大比值 `ans`！",
        ], size=18.0, bullet_color="#8B5CF6", space_after=10)
    C.add_callout(s, "s25-call", 64, 606, 1152, 52, "二分开方向：若 `g(mid) ≥ 0` 说明还能更高 → `l = mid`；否则 `r = mid`！（最小值题则相反）", tone="sky", size=18.5)
    M.save_slide(s, 25, "g_monotonicity")


def slide_26_fp_template() -> None:
    s = M.make_slide(26, "07 · 0-1分数规划", "0-1 分数规划三步通用模板与子问题映射表")
    with s.group("s26-flow", bounds=Rect(64, 148, 1152, 126)) as g:
        C.add_flow_node_in(g, 64, 152, 344, 112, "步骤 ① 二分猜测答案 mid", subtitle="实数固定 60–70 次 / 整数防死循环", tone="sky", title_size=20.0, sub_size=16.5)
        C.add_arrow_in(g, 416, 208, 460, 208, color=C.PRIMARY, width=3.0)
        C.add_flow_node_in(g, 468, 152, 344, 112, "步骤 ② 重赋独立新权", subtitle="c_{i} = a_{i} - mid × b_{i}", tone="violet", title_size=20.0, sub_size=17.0)
        C.add_arrow_in(g, 820, 208, 864, 208, color=C.PRIMARY, width=3.0)
        C.add_flow_node_in(g, 872, 152, 344, 112, "步骤 ③ 判定最优解符号", subtitle="极大判 max ≥ 0 · 极小判 min ≤ 0", tone="mint", title_size=20.0, sub_size=16.5)
    with s.group("s26-tbl", bounds=Rect(64, 296, 1152, 294)) as g:
        C.add_table_in(
            g, 64, 296, 1152, 294,
            headers=["附加约束条件", "check(mid) 判定子问题", "单次判定复杂度", "经典代表题目"],
            rows=[
                ["恰好选 k 个物品", "新权 c_{i} 降序排序，取前 k 大求和", "O(n log n)", "Dropping Tests"],
                ["总重量 sum(w) ≥ W", "01 背包（超重状态封顶到 dp[W]）", "O(nW)", "洛谷 P4377《Talent Show》"],
                ["有向图中找一个环", "DFS 版 SPFA 判是否存在负环", "O(nm) 最坏（极快）", "洛谷 P3199《最小圈》"],
                ["选一棵生成树", "Kruskal / Prim 求最小生成树", "O(m log m)", "最优比率生成树"],
            ],
            col_widths=[2.3, 3.2, 2.0, 2.5],
            header_size=18.5, cell_size=17.5,
            row_tones=[None, "violet", "pink", None],
        )
    C.add_callout(s, "s26-call", 64, 606, 1152, 52, "万能心法：分数规划本身只是「外层壳」，真正决定难度的是约束对应的 `check(mid)` 子问题！", tone="amber", size=18.5)
    M.save_slide(s, 26, "fp_template")


def slide_27_p4377_problem() -> None:
    s = M.make_slide(27, "08 · 母题二", "洛谷 P4377《Talent Show》题意与整数化变形")
    with s.group("s27-left", bounds=Rect(64, 148, 562, 438)) as g:
        by1 = M.card_with_badge(g, 64, 148, 562, 224, "题", "题目约束摘要（USACO18OPEN G）", tone="sky", accent_top=C.PRIMARY, title_size=21.5)
        C.add_bullets_in(g, 86, by1, 518, [
            "共 `n ≤ 250` 头奶牛，每头有重量 `w_{i}` 与才艺 `t_{i}`。",
            "挑选一个子集，要求总重量 **`sum(w) ≥ W`**（`W ≤ 1000`）。",
            "最大化 **`floor(1000 × sum(t) / sum(w))`**。",
            "数据范围：`1 ≤ w_{i} ≤ 10^{6}`，`1 ≤ t_{i} ≤ 1000`。",
        ], size=18.0, space_after=8)
        by2 = M.card_with_badge(g, 64, 392, 562, 194, "样", "官方样例", tone="mint", accent_top="#10B981", title_size=21.5)
        C.add_code_box_in(
            g, 86, by2, 518,
            ["3 15", "20 21   // 牛1", "10 11   // 牛2", "30 31   // 牛3  → 选牛1+2 输出 1066"],
            title="sample.txt", hl_lines=[2, 3], size_px=16.5, line_h_px=21.5, head_h=28.0, pad_y=5.0, show_ln=False,
        )
    with s.group("s27-right", bounds=Rect(654, 148, 562, 438)) as g:
        C.add_card_in(g, 654, 148, 562, 438, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 678, 166, 260, 32, "为什么推荐「整数二分」？", tone="violet", size=16.5)
        C.add_card_in(g, 682, 218, 506, 72, tone="sky", radius=12, accent_left=C.PRIMARY)
        C.add_arrow_in(g, 935, 292, 935, 314, color="#8B5CF6", width=2.4)
        C.add_card_in(g, 682, 316, 506, 72, tone="mint", radius=12, accent_left="#10B981")
        C.add_card_in(g, 682, 412, 506, 152, tone="amber", radius=12, border_w=1.3)
        C.add_rich_text_in(g, 704, 424, 462, "**防溢出估算（必须养成习惯）**", size=18.0, color="#B45309", bold=True, align="center", leading=1.0)
        C.add_bullets_in(g, 704, 456, 462, [
            "`mid ≤ 10^{6}`，`w_{i} ≤ 10^{6}` → 单项绝对值 `≤ 10^{12}`。",
            "最多 `250` 项相加 → 总和 `≤ 2.5 × 10^{14}`。",
            "`long long` 上限约 `9.2 × 10^{18}` → **安全留余 3 万倍！**",
        ], size=17.0, bullet_color="#F59E0B", space_after=6)
    C.add_formula(s, "s27-f1", r"\frac{1000 \sum t_i}{\sum w_i} \ge \mathrm{mid}", 698, 222, 474, 64, size=17.0, color=C.PRIMARY_DARK)
    C.add_formula(s, "s27-f2", r"\sum (1000 t_i - \mathrm{mid} \cdot w_i) \ge 0", 698, 320, 474, 64, size=18.0, color="#047857")
    C.add_callout(s, "s27-call", 64, 606, 1152, 52, "关键转化：新价值 `val = 1000LL * t[i] - mid * w[i]`（可能是负数！），再做「重量 ≥ W」的 01 背包！", tone="sky", size=18.5)
    M.save_slide(s, 27, "p4377_problem")


def slide_28_knapsack_cap() -> None:
    s = M.make_slide(28, "08 · 母题二", "核心难点：为什么超重状态要封顶归并到 dp[W]？")
    with s.group("s28-diag", bounds=Rect(64, 148, 1152, 294)) as g:
        C.add_card_in(g, 64, 148, 1152, 294, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 88, 166, 1104, "样例演示：设目标阈值 **`W = 15`**，当前考虑物品 `i`（重量 **`w = 12`**，新权 `val`）", size=19.5, color=C.TEXT, bold=True, align="center", leading=1.0)
        # Array strip dp[0..15] represented compactly with key slots
        labels = ["0", "3", "5", "8", "10", "12", "14", "15(≥W)"]
        vals = ["0", "...", "dp[5]", "dp[8]", "dp[10]", "dp[12]", "dp[14]", "dp[15]"]
        tones = ["sky", "slate", "white", "white", "amber", "white", "white", "mint"]
        cw, gap = 112.0, 20.0
        sx = 64 + (1152 - (8 * cw + 7 * gap)) / 2.0
        ay = 278.0
        for idx in range(8):
            cx = sx + idx * (cw + gap)
            tn = C.TONES[tones[idx]]
            g.rect(cx, ay, cw, 58, rx=10, fill=tn["fill"], stroke=tn["strong"] if tones[idx] != "white" else tn["border"], stroke_width=2.0 if idx in (4, 7) else 1.3)
            C.add_rich_text_in(g, cx, ay, cw, vals[idx], size=17.5, color=tn["text"], bold=(idx in (0, 4, 7)), latin_font=C.F_CODE, align="center", valign="middle", box_h=58, leading=1.0)
            C.add_rich_text_in(g, cx, ay + 64, cw, f"j = {labels[idx]}", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
        # Curved arc arrow from j=10 (idx 4) -> j=15 (idx 7)
        x_src = sx + 4 * (cw + gap) + cw / 2.0
        x_dst = sx + 7 * (cw + gap) + cw / 2.0
        d_arc = f"M {x_src:.1f},{ay - 4:.1f} Q {(x_src + x_dst) / 2.0:.1f},{ay - 86:.1f} {x_dst:.1f},{ay - 6:.1f}"
        g.path(d_arc, fill="none", stroke="#8B5CF6", stroke_width=3.0, marker_end="arrow", marker_size="med")
        M.pill_tag(g, (x_src + x_dst) / 2.0, ay - 56, 368, 30, "10 + 12 = 22 > 15 → 封顶到 dp[15]!", tone="violet", size=16.0)
        # Also show j=0 -> j=12
        x_s0 = sx + 0 * (cw + gap) + cw / 2.0
        x_d5 = sx + 5 * (cw + gap) + cw / 2.0
        d_arc0 = f"M {x_s0:.1f},{ay - 4:.1f} Q {(x_s0 + x_d5) / 2.0:.1f},{ay - 62:.1f} {x_d5:.1f},{ay - 6:.1f}"
        g.path(d_arc0, fill="none", stroke=C.PRIMARY, stroke_width=2.2, dash="5,4", marker_end="arrow", marker_size="med")
        M.pill_tag(g, (x_s0 + x_d5) / 2.0, ay - 50, 240, 28, "0 + 12 = 12 ≤ 15 (正常)", tone="sky", size=16.0)
        # Bottom formula note
        C.add_rich_text_in(g, 88, 386, 1104, "`nxt = min(W, j + w[i])`     →     `dp[nxt] = max(dp[nxt], dp[j] + val)`", size=19.5, color=C.PRIMARY_DARK, bold=True, align="center", leading=1.0)
    with s.group("s28-bot", bounds=Rect(64, 462, 1152, 126)) as g:
        C.add_card_in(g, 64, 462, 562, 126, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 88, 474, 514, "**为什么可以无损合并？**\n题目只要求「总重 ≥ W」，不管 15 还是 22 甚至 10^{6}，都已经**满足门槛**，只需保留最大新权和！", size=17.5, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.36)
        C.add_card_in(g, 654, 462, 562, 126, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 678, 474, 514, "**若直接开 `dp[sum(w)]` 会怎样？**\n`sum(w)` 最大 `2.5 × 10^{8}`，数组**当场爆内存 + 超时**！封顶到 `W = 1000` 空间仅需 8 KB！", size=17.5, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.36)
    C.add_callout(s, "s28-call", 64, 606, 1152, 52, "注意不可达哨兵：由于 `val` 可能为负数，所有未达到状态必须初始化为 **`-INF`**（不能初始化为 0）！", tone="amber", size=18.5)
    M.save_slide(s, 28, "knapsack_cap")


def slide_29_reverse_order() -> None:
    s = M.make_slide(29, "08 · 母题二", "倒序转移核验：j = W 先访问会不会重复选物品？")
    with s.group("s29-left", bounds=Rect(64, 148, 668, 440)) as g:
        C.add_card_in(g, 64, 148, 668, 440, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, 166, 620, "第 `i` 轮倒序扫描 `for (int j = W; j >= 0; j--)` 状态读写图", size=19.0, color=C.TEXT, bold=True, align="center", leading=1.0)
        # Draw two horizontal strips: before (i-1) and after (i)
        C.add_rich_text_in(g, 114, 224, 118, "① `j = W`", size=18.0, color=C.PRIMARY_DARK, bold=True, valign="middle", box_h=48, leading=1.0)
        C.add_flow_node_in(g, 240, 224, 178, 48, "读 dp[W] (旧)", tone="sky", title_size=17.0)
        C.add_arrow_in(g, 424, 248, 474, 248, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 480, 224, 220, 48, "写 dp[W] (含 i)", tone="mint", title_size=17.0)

        C.add_rich_text_in(g, 114, 314, 118, "② `j < W`", size=18.0, color="#6D28D9", bold=True, valign="middle", box_h=48, leading=1.0)
        C.add_flow_node_in(g, 240, 314, 178, 48, "读 dp[j] (旧)", tone="violet", title_size=17.0)
        C.add_arrow_in(g, 424, 338, 474, 338, color="#8B5CF6", width=2.4)
        C.add_flow_node_in(g, 480, 314, 220, 48, "写 dp[nxt] (nxt > j)", tone="amber", title_size=17.0)

        C.add_card_in(g, 88, 404, 616, 158, tone="sky", radius=12, border_w=1.2)
        C.add_rich_text_in(
            g, 110, 418, 572,
            "**数学不变量（因为 `w[i] ≥ 1` 严格成立）：**\n• `j = W` 最先被访问，读取的一定是第 `i - 1` 轮旧值。\n• 对于任意 `j < W`，目标下标 `nxt = min(W, j + w[i]) > j`。\n• 而下标 `> j` 的格子在倒序扫描中**再也不会被读取**！",
            size=17.5, color=C.TEXT, align="start", leading=1.42,
        )
    with s.group("s29-right", bounds=Rect(752, 148, 464, 440)) as g:
        by1 = M.card_with_badge(g, 752, 148, 464, 212, "×", "若改成正序 j = 0..W 会怎样？", tone="pink", accent_top="#E86CA0", title_size=21.0)
        C.add_bullets_in(g, 774, by1, 420, [
            "刚更新了 `dp[nxt]`，后面又会读到它！",
            "变成**完全背包**，一头奶牛被无限重复计入。",
            "一旦某头牛 `val > 0`，答案立刻炸飞到错误值！",
        ], size=17.5, bullet_color="#E86CA0", space_after=8)
        by2 = M.card_with_badge(g, 752, 378, 464, 210, "!", "为什么特判 dp[j] == -INF", tone="amber", accent_top="#F59E0B", title_size=21.0)
        C.add_bullets_in(g, 774, by2, 420, [
            "若不跳过，`-INF + (-10^{12})` 会更负甚至**下溢**！",
            "`if (dp[j] == -INF) continue;` 既安全又提速。",
            "保证只从「真正合法可达」的重量转移。",
        ], size=17.5, bullet_color="#F59E0B", space_after=8)
    C.add_callout(s, "s29-call", 64, 606, 1152, 52, "细节满分：若某些变式题目允许重量 `w[i] = 0`，只需先处理 `dp[nxt]` 或开滚动数组即可杜绝自转移！", tone="mint", size=18.5)
    M.save_slide(s, 29, "reverse_order")


def slide_30_p4377_trace() -> None:
    s = M.make_slide(30, "08 · 母题二", "P4377 官方样本手推：mid = 1066 vs mid = 1067")
    with s.group("s30-left", bounds=Rect(64, 148, 562, 440)) as g:
        C.add_card_in(g, 64, 148, 562, 440, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 86, 164, 306, 32, "判定 mid = 1066（预期可行）", tone="mint", size=16.5)
        C.add_table_in(
            g, 86, 212, 518, 250,
            headers=["加入物品", "新权 val", "dp[0]", "dp[10]", "dp[15]"],
            rows=[
                ["初始状态", "-", "0", "-∞", "-∞"],
                ["牛 1 (20, 21)", "-320", "0", "-∞", "-320"],
                ["牛 2 (10, 11)", "+340", "0", "340", "+20"],
                ["牛 3 (30, 31)", "-980", "0", "340", "+20"],
            ],
            col_widths=[2.3, 1.4, 1.0, 1.1, 1.2],
            header_size=17.0, cell_size=16.5, col_code={1, 2, 3, 4},
            row_tones=[None, None, "mint", None],
        )
        C.add_card_in(g, 86, 482, 518, 86, tone="mint", radius=12, border_w=1.3)
        C.add_rich_text_in(g, 108, 494, 474, "`dp[15] = +20 ≥ 0`  →  **返回 true！**\n（牛 1+2：`1000×(21+11) - 1066×(20+10) = +20`）\n继续往右试：`l = 1066`", size=17.0, color="#047857", bold=True, align="center", valign="middle", box_h=62, leading=1.28)
    with s.group("s30-right", bounds=Rect(654, 148, 562, 440)) as g:
        C.add_card_in(g, 654, 148, 562, 440, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 676, 164, 306, 32, "判定 mid = 1067（预期不可行）", tone="pink", size=16.5)
        C.add_table_in(
            g, 676, 212, 518, 250,
            headers=["加入物品", "新权 val", "dp[0]", "dp[10]", "dp[15]"],
            rows=[
                ["初始状态", "-", "0", "-∞", "-∞"],
                ["牛 1 (20, 21)", "-340", "0", "-∞", "-340"],
                ["牛 2 (10, 11)", "+330", "0", "330", "-10"],
                ["牛 3 (30, 31)", "-1010", "0", "330", "-10"],
            ],
            col_widths=[2.3, 1.4, 1.0, 1.1, 1.2],
            header_size=17.0, cell_size=16.5, col_code={1, 2, 3, 4},
            row_tones=[None, None, "pink", None],
        )
        C.add_card_in(g, 676, 482, 518, 86, tone="pink", radius=12, border_w=1.3)
        C.add_rich_text_in(g, 698, 494, 474, "`dp[15] = -10 < 0`  →  **返回 false！**\n（牛 1+2：`1000×32 - 1067×30 = -10`）\n往左收缩：`r = 1066`", size=17.0, color="#BE2E6B", bold=True, align="center", valign="middle", box_h=62, leading=1.28)
    C.add_callout(s, "s30-call", 64, 606, 1152, 52, "牛 2 虽然单项比值高达 1100，但总重 10 < W = 15 无法单选；必须搭配牛 1 凑够重量 → 最终输出 `1066`！", tone="sky", size=18.5)
    M.save_slide(s, 30, "p4377_trace")


def slide_31_p4377_code1_clean() -> None:
    s = M.make_slide(31, "08 · 母题二", "P4377 完整源码（1/2）：声明与封顶背包 check()")
    with s.group("s31-code", bounds=Rect(64, 148, 706, 496)) as g:
        C.add_code_box_in(
            g, 64, 148, 706, M.P4377_CODE[9:18],
            title="p4377.cpp · check() 上", hl_lines=[17], size_px=16.5, line_h_px=21.5, head_h=26.0, pad_y=6.0, start_ln=10,
        )
        C.add_code_box_in(
            g, 64, 396, 706, M.P4377_CODE[18:27],
            title="p4377.cpp · check() 下", hl_lines=[22, 23, 26], size_px=16.5, line_h_px=21.5, head_h=26.0, pad_y=6.0, start_ln=19,
        )
    with s.group("s31-side", bounds=Rect(788, 148, 428, 496)) as g:
        C.add_code_box_in(
            g, 788, 148, 428, M.P4377_CODE[:9],
            title="p4377.cpp (1–9)", hl_lines=[4, 6], size_px=16.5, line_h_px=22.0, head_h=30.0, pad_y=7.0, start_ln=1,
        )
        by = M.card_with_badge(g, 788, 398, 428, 246, "1", "核心亮点与防坑", tone="violet", accent_top="#8B5CF6", title_size=21.0)
        C.add_bullets_in(g, 810, by, 384, [
            "`INF = 0x3f3f3f3f3f3f3f3f` 远大于 `2.5 × 10^{14}`。",
            "第 22 行用三目运算防 `j + w[i]` 越界溢出。",
            "倒序 `j = W..0` 保证每头牛最多选一次。",
            "第 26 行只需检验 `dp[W] >= 0`！",
        ], size=17.0, bullet_color="#8B5CF6", space_after=8)
    M.save_slide(s, 31, "p4377_code1")


def slide_32_p4377_code2() -> None:
    s = M.make_slide(32, "08 · 母题二", "P4377 完整源码（2/2）：上界收紧与整数二分")
    with s.group("s32-code", bounds=Rect(64, 146, 690, 516)) as g:
        C.add_code_box_in(
            g, 64, 146, 690, M.P4377_CODE[27:39],
            title="p4377.cpp · main() 上", hl_lines=[37], size_px=16.5, line_h_px=18.2, head_h=25.0, pad_y=5.0, start_ln=28,
        )
        C.add_code_box_in(
            g, 64, 412, 690, M.P4377_CODE[39:],
            title="p4377.cpp · main() 下", hl_lines=[42, 43, 44, 46], size_px=16.5, line_h_px=18.2, head_h=25.0, pad_y=5.0, start_ln=40,
        )
    with s.group("s32-side", bounds=Rect(774, 148, 442, 508)) as g:
        by1 = M.card_with_badge(g, 774, 148, 442, 232, "1", "二分边界与上取整", tone="sky", accent_top=C.PRIMARY, title_size=21.5)
        C.add_bullets_in(g, 796, by1, 398, [
            "第 37 行：合集比值 ≤ 单项最大比值，故 `r = max(1000*t/w)` 合法。",
            "第 42 行：找最大可行 `mid`，必须 **`(l + r + 1) >> 1`** 上取整！",
            "否则 `r = l + 1` 时若 `check(l)` 为真，`l = mid = l` 会死循环。",
        ], size=17.5, space_after=8)
        by2 = M.card_with_badge(g, 774, 398, 442, 258, "√", "g++-15 编译测试结果", tone="mint", accent_top="#10B981", title_size=21.5)
        C.add_table_in(
            g, 792, by2, 406, 174,
            headers=["测试用例", "输出", "结果"],
            rows=[
                ["官方样本 3 15", "1066", "√"],
                ["大重量 w=10^{6} 极值", "0", "√"],
                ["精确凑满 W=10", "2500", "√"],
            ],
            col_widths=[2.5, 1.3, 0.8],
            header_size=16.5, cell_size=16.5, col_code={1},
        )
    M.save_slide(s, 32, "p4377_code2")


def slide_33_p4377_variants() -> None:
    s = M.make_slide(33, "08 · 母题二", "模型迁移：如果重量限制换成「= W」或「≤ W」？")
    with s.group("s33-cards", bounds=Rect(64, 152, 1152, 344)) as g:
        cw = (1152 - 36) / 3.0
        specs = [
            ("总重量 ≥ W（本母题）", "封顶归并", "mint", "#10B981",
             ["超重状态全部压进 `dp[W]`。", "`nxt = min(W, j + w[i])`。", "返回 `dp[W] >= 0`。", "代表：洛谷 P4377。"]),
            ("总重量 == W（恰好）", "严禁封顶", "amber", "#F59E0B",
             ["超重状态直接丢弃跳过。", "`if (j + w[i] <= W)` 才转移。", "返回 `dp[W] >= 0`。", "注意初值仍为 `-INF`！"]),
            ("总重量 ≤ W（不超过）", "全域取最大", "sky", C.PRIMARY,
             ["`j + w[i] > W` 直接丢弃。", "需保证至少选 1 个（禁空集）！", "返回 `max(dp[1..W]) >= 0`。", "若可取空集 `dp[0]=0` 永远成立！"]),
        ]
        for i, (tt, chip, tn, col, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 344, tone="white", radius=16, accent_top=col)
            C.add_chip_in(g, x + 22, 170, 128, 32, chip, tone=tn, size=16.5)
            C.add_rich_text_in(g, x + 22, 218, cw - 44, tt, size=21.5, color=C.TEXT, bold=True, align="start", leading=1.0)
            C.add_bullets_in(g, x + 22, 266, cw - 44, items, size=18.0, bullet_color=col, space_after=12)
    with s.group("s33-bot", bounds=Rect(64, 514, 1152, 74)) as g:
        C.add_card_in(g, 64, 514, 1152, 74, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 88, 524, 1104, "高频小坑：**「≤ W」题型千万别把空集算成合法解！**\n因为空集总和 = 0 会让所有 `mid` 误判 `dp[0] >= 0`；可多开一维 `0/1` 或单调特判！", size=18.0, color="#BE2E6B", bold=True, align="center", valign="middle", box_h=54, leading=1.30)
    C.add_callout(s, "s33-call", 64, 606, 1152, 52, "举一反三：把「背包」换成「图上找环」，就自然过渡到下一节母题三——最小圈问题！", tone="violet", size=18.5)
    M.save_slide(s, 33, "p4377_variants")


def build_part2() -> None:
    slide_19_convex_vs_concave()
    slide_20_convex_rules()
    slide_21_sum_examples()
    slide_22_stage_preview()
    slide_23_why_ratio_fails()
    slide_24_fp_algebra()
    slide_25_g_monotonicity()
    slide_26_fp_template()
    slide_27_p4377_problem()
    slide_28_knapsack_cap()
    slide_29_reverse_order()
    slide_30_p4377_trace()
    slide_31_p4377_code1_clean()
    slide_32_p4377_code2()
    slide_33_p4377_variants()
