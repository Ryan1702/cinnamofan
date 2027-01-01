"""Part 1 (Slides 1–18): Cover, Map, Binary vs Ternary Intuition, Real/Integer Ternary & P3382."""

from __future__ import annotations

import math

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _f_unimodal(x: float) -> float:
    return 1.0 + 3.1 * math.exp(-((x - 0.56) ** 2) / 0.14)


def _f_valley(x: float) -> float:
    return 4.0 - 2.9 * math.exp(-((x - 0.44) ** 2) / 0.14)


def _f_p3382(x: float) -> float:
    return x ** 3 - 3.0 * x ** 2 - 3.0 * x + 1.0


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 35 讲",
        title_lines=["三分法、凸函数直觉", "与 0-1 分数规划"],
        subtitle_en="Ternary Search, Convexity & 0-1 FP",
        intro="从单峰极值定位到比值最优化移项变形：\n三等分、凸性速判、背包与负环三大母题一次讲透。",
        tags=[("实数/整数三分", "sky"), ("凸性速判", "violet"), ("0-1 分数规划", "mint")],
        title_size=52.0,
    )
    # Right preview card content (736, 128, 480, 474)
    C.add_chip_in(pv, 764, 154, 180, 32, "核心模型预览", tone="sky", size=16.0)
    # Top plotted unimodal curve
    C.add_card_in(pv, 764, 198, 424, 178, tone="white", radius=14, border_w=1.2)
    pb = M.PlotBox(794, 226, 364, 118, 0.0, 1.0, 0.4, 4.6)
    pb.shade_x(pv, 0.0, 1.0 / 3.0, fill="#F5B7D2", opacity=0.32)
    pb.shade_x(pv, 1.0 / 3.0, 1.0, fill="#B9D7FA", opacity=0.28)
    pb.draw_axes(pv, xlabel="", ylabel="", show_grid=True)
    pb.draw_curve(pv, _f_unimodal, color=C.PRIMARY, width=3.2)
    m1, m2 = 1.0 / 3.0, 2.0 / 3.0
    pb.vline(pv, m1, _f_unimodal(m1), color="#E86CA0", dash="4,4", width=1.8)
    pb.vline(pv, m2, _f_unimodal(m2), color=C.PRIMARY_DARK, dash="4,4", width=1.8)
    pb.dot(pv, m1, _f_unimodal(m1), r=5.5, fill=C.WHITE, stroke="#E86CA0", width=2.4)
    pb.dot(pv, m2, _f_unimodal(m2), r=5.5, fill=C.WHITE, stroke=C.PRIMARY_DARK, width=2.4)
    pb.dot(pv, 0.56, _f_unimodal(0.56), r=5.5, fill="#10B981", stroke="#047857", width=1.8)
    C.add_rich_text_in(pv, 794, 346, 100, "l", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="start", leading=1.0)
    C.add_rich_text_in(pv, 882, 346, 68, "m1", size=16.0, color="#BE2E6B", bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
    C.add_rich_text_in(pv, 1004, 346, 68, "m2", size=16.0, color=C.PRIMARY_DARK, bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
    C.add_rich_text_in(pv, 1094, 346, 64, "r", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="end", leading=1.0)
    C.add_rich_text_in(pv, 928, 204, 158, "f(m1) < f(m2)", size=16.0, color=C.PRIMARY_DARK, bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
    # Bottom formula box
    C.add_card_in(pv, 764, 386, 424, 108, tone="mint", radius=14, border_w=1.3)
    C.add_rich_text_in(pv, 782, 394, 388, "0-1 分数规划等价移项 (b_{i} > 0)", size=16.0, color="#047857", bold=True, align="center", leading=1.0)
    # 3 problem pills
    for i, (lbl, tn) in enumerate([("P3382 三分", "sky"), ("P4377 背包", "violet"), ("P3199 负环", "pink")]):
        C.add_chip_in(pv, 764 + i * 145, 512, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 560, 424, "3 份完整 C++17 源码已通过 g++-15 零警告编译验证", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    C.add_formula(s, "s1-fp-f", r"\frac{\sum a_i}{\sum b_i} \ge \mathrm{mid} \iff \sum (a_i - \mathrm{mid} \cdot b_i) \ge 0", 772, 422, 408, 66, size=14.5, color="#047857")
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "本讲三条主线与三大经典母题")
    with s.group("s2-cards", bounds=Rect(64, 146, 1152, 224)) as g:
        specs = [
            ("tabler-outline/graph", "主线一 · 三分法", "sky",
             ["单调二分 vs 单峰三分本质差异", "实数固定 `100` 次迭代防死循环", "整数三分平段反例与收尾模板"]),
            ("tabler-outline/math-function", "主线二 · 凸函数直觉", "violet",
             ["凸/凹几何定义与弦的位置关系", "四大保凸操作速判复杂函数", "衔接斜率优化与 WQS 二分"]),
            ("tabler-outline/scale", "主线三 · 0-1 分数规划", "mint",
             ["比值最值移项：`b_{i} > 0` 前提", "三步通用判定二分框架", "融合排序贪心、背包与负环"]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 146, cw, 224, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 162, cw - 40, ic, tt, tone=tn, title_size=22.0)
            C.add_bullets_in(g, x + 20, by + 4, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=10)
    with s.group("s2-table", bounds=Rect(64, 390, 1152, 198)) as g:
        C.add_table_in(
            g, 64, 390, 1152, 198,
            headers=["母题", "核心算法模型", "关键技巧与易错点", "输出要求"],
            rows=[
                ["洛谷 P3382《三分法》", "实数三分 + 秦九韶求值", "固定 100 次迭代，比 eps 更稳", "5 位小数"],
                ["洛谷 P4377《Talent Show》", "分数规划 + 01 背包", "乘 1000 整数化，重量封顶 min(W, j+w)", "向下取整整数"],
                ["洛谷 P3199《最小圈》", "分数规划 + DFS 判负环", "w - mid 变权，栈标记回溯清零", "8 位小数"],
            ],
            col_widths=[2.75, 2.35, 3.45, 1.45],
            header_size=18.5,
            cell_size=18.0,
            aligns=["start", "center", "start", "center"],
            row_tones=["sky", "violet", "pink"],
        )
    C.add_callout(s, "s2-call", 64, 604, 1152, 54, "学习目标：看到「单峰极值」立刻想到三分，看到「比值最值」立刻想到移项二分。", tone="sky", size=19.0)
    M.save_slide(s, 2, "map")


def slide_03_mono_vs_unimodal() -> None:
    s = M.make_slide(3, "02 · 破局直觉", "单调 vs 单峰：两种截然不同的函数曲线")
    with s.group("s3-left", bounds=Rect(64, 146, 562, 434)) as g:
        C.add_card_in(g, 64, 146, 562, 434, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 162, 518, "1", "严格单调函数 → 二分法", tone="sky", r=17, title_size=22.5)
        pb = M.PlotBox(108, 240, 474, 234, 0.0, 1.0, 0.0, 5.0)
        pb.draw_axes(g, xlabel="", ylabel="f(x)")
        C.add_rich_text_in(g, pb.px + pb.pw + 18, pb.py + pb.ph - 12, 26, "x", size=16.0, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle")
        fn_m = lambda x: 0.5 + 4.0 * (x ** 1.25)
        pb.draw_curve(g, fn_m, color=C.PRIMARY, width=3.4)
        # Target line y = 2.6
        ty = 2.6
        tx = ((ty - 0.5) / 4.0) ** (1.0 / 1.25)
        g.line(pb.px, pb.sy(ty), pb.px + pb.pw, pb.sy(ty), stroke="#10B981", stroke_width=1.8, dash="6,4")
        M.pill_tag(g, pb.px + 84, pb.sy(ty) - 24, 158, 28, "目标值 target", tone="mint", size=16.0)
        pb.vline(g, 0.35, fn_m(0.35), color="#E86CA0", dash="4,4")
        pb.dot(g, 0.35, fn_m(0.35), r=6, stroke="#E86CA0")
        M.pill_tag(g, pb.sx(0.35), pb.py + pb.ph - 22, 168, 28, "f(mid) < target", tone="pink", size=16.0)
        pb.dot(g, tx, ty, r=6.5, fill="#10B981", stroke="#047857")
        C.add_rich_text_in(g, 86, 510, 518, "一个中点 `mid` 即可唯一判断答案在左还是在右：\n若 `f(mid) < target`，左侧全都不够大，直接砍左半！", size=18.5, color=C.TEXT_SUB, align="center", leading=1.35)
    with s.group("s3-right", bounds=Rect(654, 146, 562, 434)) as g:
        C.add_card_in(g, 654, 146, 562, 434, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_badge_title_row_in(g, 676, 162, 518, "2", "严格单峰函数 → 三分法", tone="violet", r=17, title_size=22.5)
        pb = M.PlotBox(698, 240, 474, 234, 0.0, 1.0, 0.5, 4.7)
        pb.draw_axes(g, xlabel="", ylabel="f(x)")
        C.add_rich_text_in(g, pb.px + pb.pw + 18, pb.py + pb.ph - 12, 26, "x", size=16.0, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle")
        pb.draw_curve(g, _f_unimodal, color="#8B5CF6", width=3.4)
        pb.vline(g, 0.56, _f_unimodal(0.56), color="#10B981", dash="5,4", width=2.0)
        pb.dot(g, 0.56, _f_unimodal(0.56), r=7, fill="#10B981", stroke="#047857")
        M.pill_tag(g, pb.sx(0.56), pb.sy(_f_unimodal(0.56)) - 24, 148, 28, "唯一极大值 x*", tone="mint", size=16.0)
        C.add_rich_text_in(g, 704, 326, 108, "严格递增", size=16.5, color=C.PRIMARY_DARK, bold=True, align="center", leading=1.0)
        C.add_rich_text_in(g, 1044, 326, 108, "严格递减", size=16.5, color="#BE2E6B", bold=True, align="center", leading=1.0)
        C.add_rich_text_in(g, 676, 510, 518, "先严格递增、后严格递减，存在唯一极大值 `x*`。\n只测一个点时，根本不知道自己站在上坡还是下坡！", size=18.5, color=C.TEXT_SUB, align="center", leading=1.35)
    C.add_callout(s, "s3-call", 64, 600, 1152, 56, "核心区分：二分法找「某个值/边界」，三分法找「单峰函数的极值点」（单谷对称）。", tone="violet", size=19.0)
    M.save_slide(s, 3, "mono_vs_unimodal")


def slide_04_why_one_mid_fails() -> None:
    s = M.make_slide(4, "02 · 破局直觉", "为什么只测一个中点 mid 无法判断方向？")
    with s.group("s4-left", bounds=Rect(64, 146, 562, 434)) as g:
        C.add_card_in(g, 64, 146, 562, 434, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 86, 164, 200, 34, "可能 A：峰值在左侧", tone="pink", size=16.5)
        pb = M.PlotBox(108, 240, 474, 234, 0.0, 1.0, 0.4, 4.6)
        pb.draw_axes(g, xlabel="", ylabel="f(x)")
        C.add_rich_text_in(g, pb.px + pb.pw + 18, pb.py + pb.ph - 12, 26, "x", size=16.0, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle")
        fn_a = lambda x: 0.9 + 3.1 * math.exp(-((x - 0.30) ** 2) / 0.14)
        pb.draw_curve(g, fn_a, color="#E86CA0", width=3.2)
        pb.vline(g, 0.50, fn_a(0.50), color=C.PRIMARY_DARK, dash="5,4", width=2.0)
        pb.dot(g, 0.50, fn_a(0.50), r=6.5, fill=C.WHITE, stroke=C.PRIMARY_DARK, width=2.5)
        pb.dot(g, 0.30, fn_a(0.30), r=6.5, fill="#E86CA0", stroke="#BE2E6B")
        M.pill_tag(g, pb.sx(0.30), pb.sy(fn_a(0.30)) - 22, 92, 26, "x* < mid", tone="pink", size=16.0)
        M.pill_tag(g, pb.sx(0.50) + 74, pb.sy(fn_a(0.50)) - 8, 128, 26, "f(0.5) = 3.23", tone="sky", size=16.0)
        C.add_rich_text_in(g, 86, 512, 518, "中点处 `f(mid) = 3.23`，此时位于**下坡**，\n应当舍弃右区间 `[mid, r]`，往左找峰值。", size=18.5, color=C.TEXT_SUB, align="center", leading=1.35)
    with s.group("s4-right", bounds=Rect(654, 146, 562, 434)) as g:
        C.add_card_in(g, 654, 146, 562, 434, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 676, 164, 200, 34, "可能 B：峰值在右侧", tone="mint", size=16.5)
        pb = M.PlotBox(698, 240, 474, 234, 0.0, 1.0, 0.4, 4.6)
        pb.draw_axes(g, xlabel="", ylabel="f(x)")
        C.add_rich_text_in(g, pb.px + pb.pw + 18, pb.py + pb.ph - 12, 26, "x", size=16.0, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle")
        fn_b = lambda x: 0.9 + 3.1 * math.exp(-((x - 0.70) ** 2) / 0.14)
        pb.draw_curve(g, fn_b, color="#10B981", width=3.2)
        pb.vline(g, 0.50, fn_b(0.50), color=C.PRIMARY_DARK, dash="5,4", width=2.0)
        pb.dot(g, 0.50, fn_b(0.50), r=6.5, fill=C.WHITE, stroke=C.PRIMARY_DARK, width=2.5)
        pb.dot(g, 0.70, fn_b(0.70), r=6.5, fill="#10B981", stroke="#047857")
        M.pill_tag(g, pb.sx(0.70), pb.sy(fn_b(0.70)) - 22, 92, 26, "x* > mid", tone="mint", size=16.0)
        M.pill_tag(g, pb.sx(0.50) - 74, pb.sy(fn_b(0.50)) - 8, 128, 26, "f(0.5) = 3.23", tone="sky", size=16.0)
        C.add_rich_text_in(g, 676, 512, 518, "中点处**同样是 `f(mid) = 3.23`**，却位于**上坡**，\n应当舍弃左区间 `[l, mid]`，往右找峰值。", size=18.5, color=C.TEXT_SUB, align="center", leading=1.35)
    C.add_callout(s, "s4-call", 64, 600, 1152, 56, "破局启发：必须多测一个点！通过比较两点的相对高低，才能确定哪一侧「绝无可能」存在峰值。", tone="amber", size=19.0)
    M.save_slide(s, 4, "why_one_mid_fails")


def slide_05_ternary_split() -> None:
    s = M.make_slide(5, "02 · 破局直觉", "三等分破局：用 m1、m2 每次安全砍掉 1/3 区间")
    with s.group("s5-plot", bounds=Rect(64, 146, 1152, 344)) as g:
        C.add_card_in(g, 64, 146, 1152, 344, tone="white", radius=16, accent_top=C.PRIMARY)
        pb = M.PlotBox(132, 188, 1016, 240, 0.0, 1.0, 0.4, 4.6)
        m1, m2 = 1.0 / 3.0, 2.0 / 3.0
        # Shaded regions
        pb.shade_x(g, 0.0, m1, fill="#F5B7D2", opacity=0.35)
        pb.shade_x(g, m1, 1.0, fill="#B9D7FA", opacity=0.25)
        pb.draw_axes(g, xlabel="", ylabel="f(x)")
        C.add_rich_text_in(g, pb.px + pb.pw + 18, pb.py + pb.ph - 12, 26, "x", size=16.0, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle")
        pb.draw_curve(g, _f_unimodal, color=C.PRIMARY, width=3.6)
        # Drop lines
        pb.vline(g, m1, _f_unimodal(m1), color="#E86CA0", dash="5,4", width=2.2)
        pb.vline(g, m2, _f_unimodal(m2), color=C.PRIMARY_DARK, dash="5,4", width=2.2)
        pb.vline(g, 0.56, _f_unimodal(0.56), color="#10B981", dash="4,4", width=1.8)
        # Compare horizontal dashed bar
        g.line(pb.sx(m1), pb.sy(_f_unimodal(m1)), pb.sx(m2), pb.sy(_f_unimodal(m1)), stroke="#E86CA0", stroke_width=1.4, dash="3,3")
        # Dots
        pb.dot(g, m1, _f_unimodal(m1), r=7.5, fill=C.WHITE, stroke="#E86CA0", width=2.8)
        pb.dot(g, m2, _f_unimodal(m2), r=7.5, fill=C.WHITE, stroke=C.PRIMARY_DARK, width=2.8)
        pb.dot(g, 0.56, _f_unimodal(0.56), r=7.5, fill="#10B981", stroke="#047857", width=2.2)
        # Labels cleanly placed
        M.pill_tag(g, pb.sx(0.165), pb.py + 20, 186, 30, "安全舍弃 [l, m1]", tone="pink", size=16.0)
        M.pill_tag(g, pb.sx(0.80), pb.py + 20, 232, 30, "保留候选区间 [m1, r]", tone="sky", size=16.0)
        M.pill_tag(g, pb.sx(m1) - 78, pb.sy(_f_unimodal(m1)) - 22, 138, 28, "f(m1) = 2.91", tone="pink", size=16.0)
        M.pill_tag(g, pb.sx(m2) + 84, pb.sy(_f_unimodal(m2)) + 34, 138, 28, "f(m2) = 3.86", tone="sky", size=16.0)
        M.pill_tag(g, pb.sx(0.56), pb.sy(_f_unimodal(0.56)) - 28, 152, 28, "峰值 x* = 0.56", tone="mint", size=16.0)
        # Axis markers
        C.add_rich_text_in(g, pb.sx(0.0) - 20, 444, 40, "l", size=17.0, color=C.TEXT, bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
        C.add_rich_text_in(g, pb.sx(m1) - 70, 444, 140, "m1 = l + (r-l)/3", size=16.0, color="#BE2E6B", bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
        C.add_rich_text_in(g, pb.sx(m2) - 70, 444, 140, "m2 = r - (r-l)/3", size=16.0, color=C.PRIMARY_DARK, bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
        C.add_rich_text_in(g, pb.sx(1.0) - 20, 444, 40, "r", size=17.0, color=C.TEXT, bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
    with s.group("s5-bot", bounds=Rect(64, 510, 1152, 86)) as g:
        C.add_card_in(g, 64, 510, 562, 86, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 88, 522, 514, "当前比较：`f(m1) = 2.91 < f(m2) = 3.86`\n结论：峰值必不在 `[l, m1]` 内 → **执行 `l = m1`**！", size=18.5, color=C.TEXT, align="center", valign="middle", box_h=62, leading=1.32)
        C.add_card_in(g, 654, 510, 562, 86, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 678, 522, 514, "新区间长度 = `(2/3) × (r - l)`\n经过 `k` 轮后仅剩 **`(2/3)^{k} × (r - l)`**！", size=18.5, color=C.TEXT, align="center", valign="middle", box_h=62, leading=1.32)
    C.add_callout(s, "s5-call", 64, 610, 1152, 48, "记法口诀：求极大值时，哪一侧点函数值「更低」，就砍掉哪一侧外围 1/3！", tone="mint", size=18.5)
    M.save_slide(s, 5, "ternary_split")


def slide_06_symmetry_valley() -> None:
    s = M.make_slide(6, "02 · 破局直觉", "对称情形与单谷（求极小值）快速迁移")
    with s.group("s6-plots", bounds=Rect(64, 146, 1152, 232)) as g:
        # Left: f(m1) >= f(m2) discard right
        C.add_card_in(g, 64, 146, 562, 232, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 84, 160, 240, 30, "求极大值：f(m1) ≥ f(m2)", tone="pink", size=16.0)
        pb1 = M.PlotBox(102, 206, 486, 136, 0.0, 1.0, 0.5, 4.7)
        fn_l = lambda x: 1.0 + 3.1 * math.exp(-((x - 0.36) ** 2) / 0.14)
        pb1.shade_x(g, 2.0 / 3.0, 1.0, fill="#F5B7D2", opacity=0.35)
        pb1.draw_axes(g, xlabel="", ylabel="", show_grid=True)
        pb1.draw_curve(g, fn_l, color=C.PRIMARY, width=3.0)
        pb1.vline(g, 1.0 / 3.0, fn_l(1.0 / 3.0), color=C.PRIMARY_DARK)
        pb1.vline(g, 2.0 / 3.0, fn_l(2.0 / 3.0), color="#E86CA0")
        pb1.dot(g, 1.0 / 3.0, fn_l(1.0 / 3.0), r=5.5, stroke=C.PRIMARY_DARK)
        pb1.dot(g, 2.0 / 3.0, fn_l(2.0 / 3.0), r=5.5, stroke="#E86CA0")
        M.pill_tag(g, pb1.sx(0.83), pb1.py + 22, 134, 24, "舍弃 [m2, r]", tone="pink", size=16.0)
        C.add_rich_text_in(g, 84, 348, 522, "执行 `r = m2`，峰值保留在 `[l, m2]` 中", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
        # Right: Valley (minimize)
        C.add_card_in(g, 654, 146, 562, 232, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 674, 160, 240, 30, "求极小值：f(m1) > f(m2)", tone="mint", size=16.0)
        pb2 = M.PlotBox(692, 206, 486, 136, 0.0, 1.0, 0.6, 4.5)
        pb2.shade_x(g, 0.0, 1.0 / 3.0, fill="#F5B7D2", opacity=0.35)
        pb2.draw_axes(g, xlabel="", ylabel="", show_grid=True)
        pb2.draw_curve(g, _f_valley, color="#10B981", width=3.0)
        pb2.vline(g, 1.0 / 3.0, _f_valley(1.0 / 3.0), color="#E86CA0")
        pb2.vline(g, 2.0 / 3.0, _f_valley(2.0 / 3.0), color="#047857")
        pb2.dot(g, 1.0 / 3.0, _f_valley(1.0 / 3.0), r=5.5, stroke="#E86CA0")
        pb2.dot(g, 2.0 / 3.0, _f_valley(2.0 / 3.0), r=5.5, stroke="#047857")
        M.pill_tag(g, pb2.sx(0.17), pb2.py + 22, 134, 24, "舍弃 [l, m1]", tone="pink", size=16.0)
        C.add_rich_text_in(g, 674, 348, 522, "执行 `l = m1`，谷底保留在 `[m1, r]` 中", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s6-tbl", bounds=Rect(64, 398, 1152, 200)) as g:
        C.add_table_in(
            g, 64, 398, 1152, 200,
            headers=["函数形态", "目标", "比较条件", "区间更新", "保留侧直观含义"],
            rows=[
                ["单峰（先升后降）", "极大值", "f(m1) < f(m2)", "l = m1", "m1 更低，丢弃左侧 [l, m1]"],
                ["单峰（先升后降）", "极大值", "f(m1) ≥ f(m2)", "r = m2", "m2 不高于 m1，丢弃右侧 [m2, r]"],
                ["单谷（先降后升）", "极小值", "f(m1) > f(m2)", "l = m1", "m1 更高，丢弃左侧 [l, m1]"],
                ["单谷（先降后升）", "极小值", "f(m1) ≤ f(m2)", "r = m2", "m2 不低于 m1，丢弃右侧 [m2, r]"],
            ],
            col_widths=[2.2, 1.1, 1.9, 1.3, 3.5],
            header_size=18.5,
            cell_size=17.5,
            col_code={2, 3},
            aligns=["center", "center", "center", "center", "start"],
        )
    C.add_callout(s, "s6-call", 64, 610, 1152, 48, "工程小技巧：若不想背两套符号，求 f(x) 的极小值等价于求 -f(x) 的极大值！", tone="sky", size=18.5)
    M.save_slide(s, 6, "symmetry_valley")


def slide_07_proof() -> None:
    s = M.make_slide(7, "02 · 破局直觉", "反证法证明：为什么绝不会误杀极值点 x*？")
    with s.group("s7-left", bounds=Rect(64, 146, 590, 444)) as g:
        C.add_card_in(g, 64, 146, 590, 444, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 86, 164, 290, 32, "反设：f(m1) < f(m2) 但 x* < m1", tone="pink", size=16.0)
        pb = M.PlotBox(112, 240, 492, 244, 0.0, 1.0, 0.5, 4.6)
        pb.draw_axes(g, xlabel="", ylabel="f(x)")
        C.add_rich_text_in(g, pb.px + pb.pw + 18, pb.py + pb.ph - 12, 26, "x", size=16.0, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0, box_h=22, valign="middle")
        # Impossible double-bump curve!
        fn_bad = lambda x: 1.3 + 2.6 * math.exp(-((x - 0.19) ** 2) / 0.015) + 2.5 * math.exp(-((x - 0.72) ** 2) / 0.045)
        pb.draw_curve(g, fn_bad, color="#E86CA0", width=3.2, dash="8,4")
        pb.vline(g, 0.19, fn_bad(0.19), color="#047857", dash="4,4")
        pb.vline(g, 0.36, fn_bad(0.36), color=C.PRIMARY_DARK, dash="4,4")
        pb.vline(g, 0.68, fn_bad(0.68), color=C.PRIMARY_DARK, dash="4,4")
        pb.dot(g, 0.19, fn_bad(0.19), r=6.5, fill="#10B981", stroke="#047857")
        pb.dot(g, 0.36, fn_bad(0.36), r=6.5, stroke=C.PRIMARY_DARK)
        pb.dot(g, 0.68, fn_bad(0.68), r=6.5, stroke=C.PRIMARY_DARK)
        M.pill_tag(g, pb.sx(0.19) + 12, pb.sy(fn_bad(0.19)) - 22, 86, 26, "假想 x*", tone="mint", size=16.0)
        M.pill_tag(g, pb.sx(0.36) + 2, pb.sy(fn_bad(0.36)) + 26, 62, 24, "m1", tone="sky", size=16.0)
        M.pill_tag(g, pb.sx(0.68) + 4, pb.sy(fn_bad(0.68)) - 22, 62, 24, "m2", tone="sky", size=16.0)
        # Arrow highlighting forbidden rise
        C.add_arrow_in(g, pb.sx(0.40), pb.sy(1.70), pb.sx(0.63), pb.sy(3.10), color="#BE2E6B", width=2.8)
        M.pill_tag(g, pb.sx(0.51) + 64, pb.sy(2.40) + 52, 146, 28, "被迫再次上升!", tone="pink", size=16.0)
        C.add_rich_text_in(g, 86, 514, 546, "图中在 `x*` 右侧竟然又升起了第二座山峰，\n直接违背「严格单峰」的定义！", size=18.5, color="#BE2E6B", bold=True, align="center", leading=1.35)
    with s.group("s7-right", bounds=Rect(674, 146, 542, 444)) as g:
        by = M.card_with_badge(g, 674, 146, 542, 212, "1", "严格单峰的三步反证", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(
            g, 696, by, 498,
            [
                "已知条件：`f(m1) < f(m2)` 且 `m1 < m2`。",
                "反设峰值 `x* < m1`，则 `x* < m1 < m2`。",
                "单峰要求 `x*` 右侧严格递减，应有 `f(m1) > f(m2)`。",
            ],
            size=19.0, space_after=10,
        )
        by2 = M.card_with_badge(g, 674, 376, 542, 214, "2", "矛盾收束与安全边界", tone="mint", accent_top="#10B981")
        C.add_bullets_in(
            g, 696, by2, 498,
            [
                "结论与已知 `f(m1) < f(m2)` 矛盾，故 `x* ≥ m1`。",
                "同理：若 `f(m1) ≥ f(m2)`，反设 `x* > m2` 亦矛盾。",
                "注意：若存在**水平平段**，等号成立时可能误杀！",
            ],
            size=19.0, bullet_color="#10B981", space_after=10,
        )
    C.add_callout(s, "s7-call", 64, 606, 1152, 52, "关键前提：上述证明依赖「严格单峰」（无平段）；整数平段的处理将在第 11–12 页专门击破！", tone="amber", size=18.5)
    M.save_slide(s, 7, "proof")


def slide_08_two_split_methods() -> None:
    s = M.make_slide(8, "03 · 实数三分", "两种取点法对比：三等分点 vs 中点微偏 mid ± eps")
    with s.group("s8-left", bounds=Rect(64, 146, 562, 442)) as g:
        C.add_card_in(g, 64, 146, 562, 442, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 162, 518, "A", "经典三等分点（推荐稳妥）", tone="sky", r=17, title_size=22.0)
        C.add_code_box_in(
            g, 86, 212, 518,
            ["double m1 = l + (r - l) / 3.0;", "double m2 = r - (r - l) / 3.0;", "if (f(m1) < f(m2))", "    l = m1;", "else", "    r = m2;"],
            title="trisect.cpp", size_px=16.5, line_h_px=20.0, head_h=28.0, pad_y=7.0, show_ln=False,
        )
        C.add_bullets_in(
            g, 86, 382, 518,
            [
                "单轮收敛倍率：`2/3` 约 `0.667`。",
                "两点间隔始终为 `(r-l)/3`，不易撞精度。",
                "迭代 **100 次**后宽度仅剩 `2.46 × 10^{-18}`。",
            ],
            size=18.5, space_after=10,
        )
        C.add_badge_title_row_in(g, 86, 520, 518, "B", "中点微偏法（理论更快但有坑）", tone="violet", r=17, title_size=21.0)
        C.add_rich_text_in(g, 134, 558, 470, "`m1 = mid - eps, m2 = mid + eps`，单轮 × `1/2`", size=17.0, color=C.TEXT_SUB, leading=1.0)
    with s.group("s8-right", bounds=Rect(654, 146, 562, 442)) as g:
        C.add_card_in(g, 654, 146, 562, 442, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 678, 164, 514, "剩余区间比率随迭代次数 k 的缩小曲线（-log_{10} 精度位数）", size=18.0, color=C.TEXT, bold=True, align="center", leading=1.0)
        # Clean horizontal bar chart comparing digits of precision gained
        rows = [
            ("k = 10", 1.76, 3.01, "1.73e-2", "9.77e-4"),
            ("k = 20", 3.52, 6.02, "3.01e-4", "9.54e-7"),
            ("k = 40", 7.04, 12.04, "9.04e-8", "9.09e-13"),
            ("k = 60", 10.57, 18.06, "2.72e-11", "8.67e-19"),
            ("k = 100", 17.61, 30.10, "2.46e-18", "7.89e-31"),
        ]
        # Legend
        g.rect(748, 206, 18, 12, rx=3, fill=C.PRIMARY, stroke="none")
        C.add_rich_text_in(g, 772, 200, 172, "三等分 (2/3)^{k}", size=16.0, color=C.PRIMARY_DARK, bold=True, leading=1.0, valign="middle", box_h=24)
        g.rect(968, 206, 18, 12, rx=3, fill="#8B5CF6", stroke="none")
        C.add_rich_text_in(g, 992, 200, 172, "中点微偏 (1/2)^{k}", size=16.0, color="#6D28D9", bold=True, leading=1.0, valign="middle", box_h=24)
        max_bar = 310.0
        for idx, (klbl, d3, d2, s3, s2) in enumerate(rows):
            ry = 242 + idx * 62
            C.add_rich_text_in(g, 678, ry + 8, 76, klbl, size=16.0, color=C.TEXT, bold=True, latin_font=C.F_CODE, align="end", valign="middle", box_h=30, leading=1.0)
            w3 = max(12.0, d3 / 31.0 * max_bar)
            w2 = max(12.0, d2 / 31.0 * max_bar)
            g.rect(766, ry + 2, w3, 18, rx=4, fill=C.PRIMARY, stroke="none")
            C.add_rich_text_in(g, 772 + w3, ry, 108, s3, size=16.0, color=C.PRIMARY_DARK, latin_font=C.F_CODE, valign="middle", box_h=22, leading=1.0)
            g.rect(766, ry + 24, w2, 18, rx=4, fill="#8B5CF6", stroke="none")
            C.add_rich_text_in(g, 772 + w2, ry + 22, 108, s2, size=16.0, color="#6D28D9", latin_font=C.F_CODE, valign="middle", box_h=22, leading=1.0)
        C.add_rich_text_in(g, 678, 554, 514, "注：双精度 `double` 约仅 15–17 位有效数字", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    C.add_callout(s, "s8-call", 64, 604, 1152, 54, "考场结论：三等分点写 100 次仅需微秒级时间，完全没必要为省 30 次循环去冒 mid ± eps 的精度风险！", tone="mint", size=18.5)
    M.save_slide(s, 8, "two_split_methods")


def slide_09_double_precision_trap() -> None:
    s = M.make_slide(9, "03 · 实数三分", "mid ± eps 的致命陷阱：double 有效数字吞没")
    with s.group("s9-top", bounds=Rect(64, 146, 1152, 232)) as g:
        C.add_card_in(g, 64, 146, 1152, 232, tone="white", radius=16, accent_top="#E86CA0")
        C.add_rich_text_in(g, 88, 164, 1104, "IEEE 754 `double` 仅保留 **53 位二进制尾数（约 15–17 位十进制有效数字）**", size=20.0, color=C.TEXT, bold=True, align="center", leading=1.0)
        # Visual 64-bit mantissa bar
        g.rect(120, 210, 110, 48, rx=8, fill="#FCEFF6", stroke="#E86CA0", stroke_width=1.6)
        C.add_rich_text_in(g, 120, 210, 110, "1 位符号", size=16.5, color="#BE2E6B", bold=True, align="center", valign="middle", box_h=48, leading=1.0)
        g.rect(240, 210, 220, 48, rx=8, fill="#FFFBEB", stroke="#F59E0B", stroke_width=1.6)
        C.add_rich_text_in(g, 240, 210, 220, "11 位指数（量级）", size=16.5, color="#B45309", bold=True, align="center", valign="middle", box_h=48, leading=1.0)
        g.rect(470, 210, 690, 48, rx=8, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=1.6)
        C.add_rich_text_in(g, 470, 210, 690, "52 位显式尾数（含隐含位共 53 位精度，超出直接舍入！）", size=17.0, color=C.PRIMARY_DARK, bold=True, align="center", valign="middle", box_h=48, leading=1.0)
        # Example number line showing absorption
        C.add_card_in(g, 120, 278, 1040, 78, tone="pink", radius=12, border_w=1.3)
        C.add_rich_text_in(
            g, 146, 288, 988,
            "灾难现场：当答案 `mid = 10^{7}` 且 `eps = 10^{-10}` 时，`mid + eps` 需要 18 位有效数字，\n被 `double` 强行舍入回 `mid`！于是 **`m1 == m2 == mid` → `f(m1) == f(m2)` → 永远执行 `r = m2`**！",
            size=18.5, color="#BE2E6B", bold=True, align="center", valign="middle", box_h=58, leading=1.34,
        )
    with s.group("s9-bot", bounds=Rect(64, 398, 1152, 194)) as g:
        C.add_card_in(g, 64, 398, 562, 194, tone="white", radius=16, accent_left="#E86CA0")
        by1 = M.card_with_badge(g, 64, 398, 562, 194, "×", "mid ± eps 常见翻车量级", tone="pink", accent_left="#E86CA0", title_size=21.0)
        C.add_bullets_in(g, 88, by1, 514, [
            "`|x| = 10^{6}`：相邻浮点数间隔 `ulp` 约 `1.2 × 10^{-10}`。",
            "`|x| = 10^{7}`：相邻浮点数间隔 `ulp` 约 `1.9 × 10^{-9}`。",
            "`|x| = 10^{9}`：相邻浮点数间隔 `ulp` 约 `1.2 × 10^{-7}`。",
        ], size=18.0, bullet_color="#E86CA0", space_after=8)
        C.add_card_in(g, 654, 398, 562, 194, tone="white", radius=16, accent_left="#10B981")
        by2 = M.card_with_badge(g, 654, 398, 562, 194, "√", "三等分点为何天然安全", tone="mint", accent_left="#10B981", title_size=21.0)
        C.add_bullets_in(g, 678, by2, 514, [
            "区间宽时 `m1, m2` 间距是 **`(r-l)/3`**，绝不相等。",
            "固定跑 `100` 次后，`m1` 与 `m2` 都会停在极限精度处。",
            "无需手猜 `eps`，大坐标与小坐标一套代码通吃！",
        ], size=18.0, bullet_color="#10B981", space_after=8)
    C.add_callout(s, "s9-call", 64, 608, 1152, 50, "铁律：若非要写 mid ± eps，eps 必须随量级放大；不如直接用三等分点 + 固定次数！", tone="sky", size=18.5)
    M.save_slide(s, 9, "double_precision_trap")


def slide_10_fixed_iters() -> None:
    s = M.make_slide(10, "03 · 实数三分", "为什么固定 100 次迭代比 while (r - l > eps) 更稳？")
    with s.group("s10-tbl", bounds=Rect(64, 148, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 148, 1152, 276,
            headers=["对比维度", "while (r - l > 1e-10)", "for (int i = 1; i <= 100; i++)"],
            rows=[
                ["大坐标 x = 10^{9}", "死循环（r - l 卡在 1.2 × 10^{-7}）", "稳定结束，精确到 double 极限"],
                ["函数求值次数", "不确定，甚至超时 TLE", "严格固定 200 次，耗时可预测"],
                ["相对/绝对精度", "需要随答案量级调整 eps", "无论 [0, 1] 还是 [-10^{9}, 10^{9}] 都通吃"],
                ["可读性与调试", "易因边界判断写反卡死", "一行循环，考场零心理负担"],
            ],
            col_widths=[2.2, 3.9, 3.9],
            header_size=19.0,
            cell_size=18.0,
            row_tones=[None, None, None, None],
            aligns=["center", "center", "center"],
        )
    with s.group("s10-strip", bounds=Rect(64, 444, 1152, 140)) as g:
        C.add_card_in(g, 64, 444, 1152, 140, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 88, 458, 1104, "100 次迭代的威力验证（假设初始区间 `[l, r] = [-10^{9}, 10^{9}]`，总长 `2 × 10^{9}`）", size=19.0, color=C.TEXT, bold=True, align="center", leading=1.0)
        steps = [
            ("初始宽度", "2 × 10^{9}", "slate"),
            ("30 轮后", "1.0 × 10^{4}", "sky"),
            ("60 轮后", "5.4 × 10^{-2}", "sky"),
            ("80 轮后", "1.6 × 10^{-5}", "violet"),
            ("100 轮后", "4.9 × 10^{-9}", "mint"),
        ]
        bw = 188.0
        gap = 38.0
        sx = 88.0
        for i, (t1, t2, tn) in enumerate(steps):
            x = sx + i * (bw + gap)
            C.add_flow_node_in(g, x, 498, bw, 68, t2, subtitle=t1, tone=tn, title_size=18.5, sub_size=16.0)
            if i < len(steps) - 1:
                C.add_arrow_in(g, x + bw + 4, 532, x + bw + gap - 4, 532, color=C.PRIMARY, width=2.2)
    C.add_callout(s, "s10-call", 64, 602, 1152, 54, "经验数值：三分法写 100 次迭代、二分法写 60–70 次迭代，几乎永不死循环！（若单次 check 很贵则按时间卡上限）", tone="mint", size=18.5)
    M.save_slide(s, 10, "fixed_iters")


def slide_11_int_plateau_trap() -> None:
    s = M.make_slide(11, "04 · 整数三分", "整数三分致命反例：连续平台 f(m1) == f(m2)")
    with s.group("s11-left", bounds=Rect(64, 146, 562, 356)) as g:
        C.add_card_in(g, 64, 146, 562, 356, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 86, 162, 312, 30, "例 1：[2, 2, 2, 3, 2, 2] 平台居中", tone="pink", size=16.0)
        vals1 = [2, 2, 2, 3, 2, 2]
        bx0, by_base, bw, gap = 104.0, 412.0, 62.0, 22.0
        g.line(88, by_base, 600, by_base, stroke=C.TEXT_SUB, stroke_width=1.6)
        for i, v in enumerate(vals1):
            bh = 100.0 if v == 2 else 158.0
            cx = bx0 + i * (bw + gap)
            col = "#ECFDF5" if i == 3 else ("#FDF0F6" if i in (1, 4) else "#EBF4FF")
            bd = "#10B981" if i == 3 else ("#E86CA0" if i in (1, 4) else "#B9D7FA")
            g.rect(cx, by_base - bh, bw, bh, rx=8, fill=col, stroke=bd, stroke_width=2.0 if i in (1, 3, 4) else 1.3)
            C.add_rich_text_in(g, cx, by_base - bh + 8, bw, str(v), size=20.0, color=C.TEXT, bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, by_base + 8, bw, str(i), size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
        # Level line between m1=1 and m2=4
        g.line(bx0 + 1 * (bw + gap) + bw / 2, by_base - 100, bx0 + 4 * (bw + gap) + bw / 2, by_base - 100, stroke="#BE2E6B", stroke_width=1.8, dash="4,4")
        M.pill_tag(g, bx0 + 1 * (bw + gap) + bw / 2, by_base - 122, 68, 26, "m1=1", tone="pink", size=16.0)
        M.pill_tag(g, bx0 + 4 * (bw + gap) + bw / 2, by_base - 122, 68, 26, "m2=4", tone="pink", size=16.0)
        M.pill_tag(g, bx0 + 3 * (bw + gap) + bw / 2, by_base - 180, 96, 26, "峰值 i=3", tone="mint", size=16.0)
        C.add_rich_text_in(g, 86, 444, 518, "`f(1) == f(4) == 2`！平台内盲目写 `r = m1` 或 `l = m2`，\n都会**当场砍掉真正峰值 `i = 3`**！", size=17.5, color="#BE2E6B", bold=True, align="center", leading=1.30)
    with s.group("s11-right", bounds=Rect(654, 146, 562, 356)) as g:
        C.add_card_in(g, 654, 146, 562, 356, tone="white", radius=16, accent_top="#F59E0B")
        C.add_chip_in(g, 676, 162, 312, 30, "例 2：[2, 2, 2, 2, 2, 3] 平台偏右", tone="amber", size=16.0)
        vals2 = [2, 2, 2, 2, 2, 3]
        bx0, by_base, bw, gap = 694.0, 412.0, 62.0, 22.0
        g.line(678, by_base, 1190, by_base, stroke=C.TEXT_SUB, stroke_width=1.6)
        for i, v in enumerate(vals2):
            bh = 100.0 if v == 2 else 158.0
            cx = bx0 + i * (bw + gap)
            col = "#ECFDF5" if i == 5 else ("#FFFBEB" if i in (1, 4) else "#EBF4FF")
            bd = "#10B981" if i == 5 else ("#F59E0B" if i in (1, 4) else "#B9D7FA")
            g.rect(cx, by_base - bh, bw, bh, rx=8, fill=col, stroke=bd, stroke_width=2.0 if i in (1, 4, 5) else 1.3)
            C.add_rich_text_in(g, cx, by_base - bh + 8, bw, str(v), size=20.0, color=C.TEXT, bold=True, latin_font=C.F_CODE, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, by_base + 8, bw, str(i), size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
        # Cut shade over index 5
        g.rect(bx0 + 5 * (bw + gap) - 6, by_base - 192, bw + 12, 194, rx=8, fill="#F5B7D2", fill_opacity=0.22, stroke="#E86CA0", stroke_width=1.6, dash="5,4")
        M.pill_tag(g, bx0 + 1 * (bw + gap) + bw / 2, by_base - 122, 68, 26, "m1=1", tone="amber", size=16.0)
        M.pill_tag(g, bx0 + 4 * (bw + gap) + bw / 2, by_base - 122, 68, 26, "m2=4", tone="amber", size=16.0)
        M.pill_tag(g, bx0 + 5 * (bw + gap) + bw / 2, by_base - 180, 92, 26, "被误砍!", tone="pink", size=16.0)
        C.add_rich_text_in(g, 676, 444, 518, "`f(1) == f(4) == 2`！即使标准写 `else r = m2`，\n也会把右侧峰值 `i = 5` **整段误删**！", size=17.5, color="#B45309", bold=True, align="center", leading=1.30)
    with s.group("s11-bot", bounds=Rect(64, 520, 1152, 74)) as g:
        C.add_card_in(g, 64, 520, 1152, 74, tone="slate", radius=14, accent_left="#64748B")
        C.add_rich_text_in(g, 88, 530, 1104, "为什么会这样？**整数域取整 + 平段**破坏了「严格单峰」前提！\n当 `f(m1) == f(m2)` 且 `r - l` 很小时，仅凭两个等值点根本**无法判定平台外侧是否还藏着更高峰**。", size=18.5, color=C.TEXT, align="center", valign="middle", box_h=54, leading=1.30)
    C.add_callout(s, "s11-call", 64, 608, 1152, 50, "防坑原则：整数三分不要硬缩到 l == r！小区间直接暴力枚举，大平段问题改用二分导数/前缀和！", tone="sky", size=18.5)
    M.save_slide(s, 11, "int_plateau_trap")


def slide_12_int_template() -> None:
    s = M.make_slide(12, "04 · 整数三分", "整数三分黄金模板：while (r - l > 5) 暴力收尾")
    with s.group("s12-left", bounds=Rect(64, 148, 560, 440)) as g:
        C.add_card_in(g, 64, 148, 560, 440, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 164, 516, "1", "两阶段收束策略", tone="sky", r=17, title_size=22.0)
        # Visual 3-stage vertical flow
        C.add_flow_node_in(g, 112, 224, 464, 78, "阶段一：区间长度 r - l > 5", subtitle="整数三分快速缩小，每轮砍掉约 1/3", tone="sky", title_size=19.0, sub_size=16.5)
        C.add_arrow_in(g, 344, 304, 344, 338, color=C.PRIMARY, width=2.6)
        C.add_flow_node_in(g, 112, 340, 464, 78, "阶段二：剩余候选点 ≤ 6 个", subtitle="彻底规避 m1 == m2 无限死循环", tone="amber", title_size=19.0, sub_size=16.5)
        C.add_arrow_in(g, 344, 420, 344, 454, color="#10B981", width=2.6)
        C.add_flow_node_in(g, 112, 456, 464, 78, "阶段三：for 循环暴力扫 [l, r]", subtitle="逐一比较 f(i)，绝对不会漏掉最优点", tone="mint", title_size=19.0, sub_size=16.5)
        # Small strip showing l..r <= 6 slots
        C.add_rich_text_in(g, 86, 548, 516, "时间开销：多扫 5 次 `f(i)`，换来考场 **100% 不卡死**！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s12-right", bounds=Rect(644, 148, 572, 440)) as g:
        C.add_code_box_in(
            g, 644, 148, 572, M.INT_TERNARY_SNIPPET,
            title="int_ternary.cpp", hl_lines=[1, 10, 11, 12, 13], size_px=17.5, line_h_px=24.0, head_h=34.0, pad_y=9.0,
        )
        C.add_card_in(g, 644, 526, 572, 62, tone="mint", radius=12, accent_left="#10B981")
        C.add_rich_text_in(g, 668, 534, 524, "若存在**任意长度**的水平平台（如非严格单峰），三分本身已失效，须先分析单调性改写**二分**！", size=16.5, color="#047857", bold=True, align="center", valign="middle", box_h=46, leading=1.24)
    C.add_callout(s, "s12-call", 64, 606, 1152, 52, "整数三分防死循环三件套：① while (r - l > 5)  ② 整数下取整不越界  ③ 最后 [l, r] 暴力取最优。", tone="sky", size=18.5)
    M.save_slide(s, 12, "int_template")


def slide_13_p3382_problem() -> None:
    s = M.make_slide(13, "05 · 母题一", "洛谷 P3382《【模板】三分法》题意与样本曲线")
    with s.group("s13-left", bounds=Rect(64, 148, 490, 440)) as g:
        by = M.card_with_badge(g, 64, 148, 490, 214, "题", "题目条件摘要", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 86, by, 446, [
            "给定一个 `n` 次多项式（`6 ≤ n ≤ 13`）。",
            "按**从高次到低次**给出 `n + 1` 个系数 `a_{n}..a_{0}`。",
            "保证在 `[l, r]` 内严格单峰，求极大值点 `x*`。",
            "输出保留 **5 位小数**（误差 ≤ `10^{-5}`）。",
        ], size=18.0, space_after=8)
        by2 = M.card_with_badge(g, 64, 380, 490, 208, "样", "官方样例", tone="mint", accent_top="#10B981")
        C.add_code_box_in(
            g, 86, by2, 446,
            ["3 -0.9981 0.5", "1 -3 -3 1", "// 输出: -0.41421"],
            title="sample.txt", hl_lines=[], size_px=17.5, line_h_px=27.0, show_ln=False,
        )
    with s.group("s13-right", bounds=Rect(574, 148, 642, 440)) as g:
        C.add_card_in(g, 574, 148, 642, 440, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 598, 166, 594, "样本曲线：`f(x) = x^{3} - 3x^{2} - 3x + 1`（`[-0.9981, 0.5]`）", size=17.5, color=C.TEXT, bold=True, align="center", leading=1.0)
        pb = M.PlotBox(624, 238, 542, 258, -1.05, 0.55, -1.35, 2.05)
        pb.draw_axes(g, xlabel="x", ylabel="f(x)", y_zero_axis=True, x_zero_axis=True)
        pb.draw_curve(g, _f_p3382, x0=-0.9981, x1=0.5, color="#8B5CF6", width=3.6, samples=100)
        px_star = 1.0 - math.sqrt(2.0)
        py_star = _f_p3382(px_star)
        pb.vline(g, px_star, py_star, color="#10B981", dash="5,4", width=2.0, y_bot=0.0)
        pb.dot(g, px_star, py_star, r=7.5, fill="#10B981", stroke="#047857")
        pb.dot(g, -0.9981, _f_p3382(-0.9981), r=5.5, stroke="#E86CA0")
        pb.dot(g, 0.5, _f_p3382(0.5), r=5.5, stroke="#E86CA0")
        M.pill_tag(g, pb.sx(px_star) + 4, pb.sy(py_star) - 26, 266, 28, "极大值 (-0.41421, 1.65685)", tone="mint", size=16.0)
        M.pill_tag(g, pb.sx(-0.9981) + 74, pb.sy(0.0114) + 28, 134, 26, "l = -0.9981", tone="pink", size=16.0)
        M.pill_tag(g, pb.sx(0.5) - 48, pb.sy(-1.125) - 24, 92, 26, "r = 0.5", tone="pink", size=16.0)
        C.add_rich_text_in(g, 598, 526, 594, "求导验证：`f'(x) = 3x^{2} - 6x - 3 = 0` → `x* = 1 - √2` 约 `-0.41421`", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s13-call", 64, 606, 1152, 52, "注意输出格式：题目要求输出的是极大值点的横坐标 `x*`，不是最大函数值 `f(x*)`！", tone="amber", size=18.5)
    M.save_slide(s, 13, "p3382_problem")


def slide_14_horner() -> None:
    s = M.make_slide(14, "05 · 母题一", "秦九韶算法（Horner）：O(n) 稳定计算多项式")
    with s.group("s14-top", bounds=Rect(64, 148, 1152, 206)) as g:
        C.add_card_in(g, 64, 148, 1152, 206, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, 166, 1104, "把幂次展开改写成**由内向外逐层乘 `x` 再加系数**：", size=20.0, color=C.TEXT, bold=True, align="center", leading=1.0)
        # Step transformation chain
        C.add_flow_node_in(g, 92, 214, 480, 74, "a_{3}x^{3} + a_{2}x^{2} + a_{1}x + a_{0}", subtitle="朴素写法：反复调用 pow(x, i)", tone="pink", title_size=20.0, sub_size=16.0)
        C.add_arrow_in(g, 582, 251, 636, 251, color=C.PRIMARY, width=3.0)
        C.add_flow_node_in(g, 646, 214, 542, 74, "((a_{3} × x + a_{2}) × x + a_{1}) × x + a_{0}", subtitle="秦九韶写法：每轮仅 1 次乘法 + 1 次加法", tone="mint", title_size=19.5, sub_size=16.0)
        C.add_rich_text_in(g, 88, 308, 1104, "样本 `x^{3} - 3x^{2} - 3x + 1`：`ret = 0 → 1 → (x - 3) → (x^{2} - 3x - 3) → (x^{3} - 3x^{2} - 3x + 1)`", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s14-bot", bounds=Rect(64, 374, 1152, 214)) as g:
        C.add_table_in(
            g, 64, 374, 650, 214,
            headers=["计算方法", "乘法次数", "数值误差", "推荐度"],
            rows=[
                ["逐项 pow(x, i)", "O(n^{2}) 次 / 调用", "浮点幂误差累积", "不推荐"],
                ["秦九韶算法", "严格 n 次 / 调用", "极小、高速稳定", "强烈推荐"],
            ],
            col_widths=[2.4, 2.3, 2.6, 1.7],
            header_size=18.5, cell_size=18.0,
            row_tones=["pink", "mint"],
        )
        C.add_code_box_in(
            g, 734, 374, 482,
            ["double f(double x)", "{", "    double ret = 0;", "    for (int i = n; i >= 0; i--)", "        ret = ret * x + a[i];", "    return ret;", "}"],
            title="horner.cpp", hl_lines=[4, 5], size_px=17.5, line_h_px=23.5, head_h=32.0, pad_y=8.0, show_ln=False,
        )
    C.add_callout(s, "s14-call", 64, 606, 1152, 52, "读入陷阱：P3382 系数按高次到低次输入，所以读入循环与求值循环都是 `for (int i = n; i >= 0; i--)`！", tone="sky", size=18.5)
    M.save_slide(s, 14, "horner")


def slide_15_p3382_trace() -> None:
    s = M.make_slide(15, "05 · 母题一", "P3382 官方样本手推：前 5 轮三分迭代轨迹")
    with s.group("s15-tbl", bounds=Rect(64, 148, 1152, 266)) as g:
        C.add_table_in(
            g, 64, 148, 1152, 266,
            headers=["轮次", "l", "m1", "m2", "r", "f(m1)", "f(m2)", "区间更新"],
            rows=[
                ["第 1 轮", "-0.9981", "-0.4987", "0.0006", "0.5000", "1.6259", "0.9981", "r = m2"],
                ["第 2 轮", "-0.9981", "-0.6652", "-0.3323", "0.0006", "1.3738", "1.6289", "l = m1"],
                ["第 3 轮", "-0.6652", "-0.4432", "-0.2213", "0.0006", "1.6533", "1.5062", "r = m2"],
                ["第 4 轮", "-0.6652", "-0.5172", "-0.3693", "-0.2213", "1.6107", "1.6484", "l = m1"],
                ["第 5 轮", "-0.5172", "-0.4186", "-0.3199", "-0.2213", "1.6568", "1.6200", "r = m2"],
            ],
            col_widths=[1.1, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.3],
            header_size=18.0, cell_size=17.0, col_code={1, 2, 3, 4, 5, 6, 7},
        )
    # Visual shrinking interval bars
    with s.group("s15-bars", bounds=Rect(64, 434, 1152, 158)) as g:
        C.add_card_in(g, 64, 434, 1152, 158, tone="white", radius=16, accent_left=C.PRIMARY)
        pb_x0, pb_w = 180.0, 960.0
        def mapx(v: float) -> float:
            return pb_x0 + (v - (-1.0)) / (0.55 - (-1.0)) * pb_w
        # True peak vertical line
        px_true = mapx(-0.41421)
        g.line(px_true, 456, px_true, 558, stroke="#10B981", stroke_width=2.2, dash="5,4")
        M.pill_tag(g, px_true, 456, 152, 26, "x* = -0.41421", tone="mint", size=16.0)
        intervals = [
            ("初始", -0.9981, 0.5000, "#CBD5E1"),
            ("第 1 轮后", -0.9981, 0.0006, "#93C5FD"),
            ("第 2 轮后", -0.6652, 0.0006, "#60A5FA"),
            ("第 3 轮后", -0.6652, -0.2213, "#3B82F6"),
            ("第 5 轮后", -0.5172, -0.3199, "#10B981"),
        ]
        for idx, (lbl, lv, rv, col) in enumerate(intervals):
            ry = 464 + idx * 19
            C.add_rich_text_in(g, 82, ry - 2, 90, lbl, size=16.0, color=C.TEXT_SUB, align="end", valign="middle", box_h=18, leading=1.0)
            g.rect(mapx(lv), ry + 2, max(6.0, mapx(rv) - mapx(lv)), 11, rx=4, fill=col, stroke="none")
        C.add_rich_text_in(g, 180, 566, 960, "仅 5 轮区间宽度就从 1.4981 缩小至 0.1973，始终牢牢夹住真实极大值 `x* = -0.41421`！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s15-call", 64, 608, 1152, 50, "继续执行 100 轮后，l 与 r 在前 15 位小数上完全重合，直接输出 `l` 即可精确 AC！", tone="mint", size=18.5)
    M.save_slide(s, 15, "p3382_trace")


def slide_16_p3382_code1() -> None:
    s = M.make_slide(16, "05 · 母题一", "P3382 完整源码（1/2）：声明与秦九韶求值函数")
    with s.group("s16-code", bounds=Rect(64, 148, 690, 440)) as g:
        C.add_code_box_in(
            g, 64, 148, 690, M.P3382_CODE[:12],
            title="p3382.cpp (1/2)", hl_lines=[6, 9, 10], size_px=18.5, line_h_px=29.0, start_ln=1,
        )
    with s.group("s16-side", bounds=Rect(774, 148, 442, 440)) as g:
        by1 = M.card_with_badge(g, 774, 148, 442, 210, "1", "代码结构要点", tone="sky", accent_top=C.PRIMARY, title_size=21.5)
        C.add_bullets_in(g, 796, by1, 398, [
            "全局数组 `a[Maxn + 5]` 预留 5 位缓冲。",
            "`f(x)` 用秦九韶算法 `O(n)` 稳定求值。",
            "全程使用 `double` 避免 `float` 精度不够。",
        ], size=18.0, space_after=10)
        by2 = M.card_with_badge(g, 774, 378, 442, 210, "2", "系数下标约定", tone="amber", accent_top="#F59E0B", title_size=21.5)
        C.add_bullets_in(g, 796, by2, 398, [
            "`a[n]` 存最高次 `x^{n}` 系数，`a[0]` 存常数项。",
            "读入与求值循环同为 `i = n` 倒序到 `0`。",
            "这样 `ret = ret * x + a[i]` 天然对齐！",
        ], size=18.0, bullet_color="#F59E0B", space_after=10)
    C.add_callout(s, "s16-call", 64, 606, 1152, 52, "严格遵循 C++17 教学规范：Allman 独立大括号、4 空格缩进、函数之间零空行。", tone="slate", size=18.5)
    M.save_slide(s, 16, "p3382_code1")


def slide_17_p3382_code2() -> None:
    s = M.make_slide(17, "05 · 母题一", "P3382 完整源码（2/2）：100 次三分与输出")
    with s.group("s17-code", bounds=Rect(64, 148, 690, 506)) as g:
        C.add_code_box_in(
            g, 64, 148, 690, M.P3382_CODE[12:20],
            title="p3382.cpp (2/2 · 读入)", hl_lines=[18, 20], size_px=16.5, line_h_px=20.2, head_h=26.0, pad_y=6.0, start_ln=13,
        )
        C.add_code_box_in(
            g, 64, 376, 690, M.P3382_CODE[20:32],
            title="p3382.cpp (2/2 · 循环)", hl_lines=[21, 23, 24, 25, 26, 28], size_px=16.5, line_h_px=19.8, head_h=26.0, pad_y=6.0, start_ln=21,
        )
    with s.group("s17-side", bounds=Rect(774, 148, 442, 502)) as g:
        by1 = M.card_with_badge(g, 774, 148, 442, 242, "1", "核心逻辑解析", tone="sky", accent_top=C.PRIMARY, title_size=21.5)
        C.add_bullets_in(g, 796, by1, 398, [
            "第 21 行：固定 `100` 次，杜绝死循环。",
            "第 23–24 行：三等分点 `l+(r-l)/3` 与 `r-(r-l)/3`。",
            "第 25–28 行：哪侧更低，就砍掉哪侧 1/3。",
            "第 30 行：`setprecision(5)` 输出 5 位小数。",
        ], size=17.0, space_after=7)
        by2 = M.card_with_badge(g, 774, 408, 442, 246, "√", "g++-15 编译测试结果", tone="mint", accent_top="#10B981", title_size=21.5)
        C.add_table_in(
            g, 792, by2, 406, 164,
            headers=["测试用例", "实际输出", "结果"],
            rows=[
                ["官方样本 P3382", "-0.41421", "√"],
                ["二次峰值 x = 3.5", "3.50000", "√"],
                ["右边界单调递增", "2.00000", "√"],
            ],
            col_widths=[2.4, 1.5, 0.7],
            header_size=16.5, cell_size=16.5, col_code={1},
            row_tones=[None, None, None],
        )
    M.save_slide(s, 17, "p3382_code2")


def slide_18_pseudo_unimodal() -> None:
    s = M.make_slide(18, "05 · 母题一", "适用边界速判：三类函数到底能不能直接三分？")
    with s.group("s18-cards", bounds=Rect(64, 148, 1152, 434)) as g:
        cw = (1152 - 36) / 3.0
        specs = [
            ("严格单峰 / 单谷", "√ 可直接三分", "mint", "#10B981",
             lambda x: 0.9 + 3.2 * math.exp(-((x - 0.5) ** 2) / 0.10),
             "全程唯一极值，两侧严格单调，\n反证法 100% 保证不会误杀。"),
            ("含连续水平平台", "× 可能误杀极值", "amber", "#F59E0B",
             lambda x: 1.0 + 1.8 * x * 3 if x < 0.25 else (2.35 if x < 0.65 else (3.7 if x < 0.75 else 2.35 - (x - 0.75) * 4)),
             "平段内 `f(m1) == f(m2)`，\n无法判断更高峰藏在平台哪一侧！"),
            ("多峰 / 震荡函数", "× 极易陷入局部峰", "pink", "#E86CA0",
             lambda x: 2.3 + 1.4 * math.sin(x * 13.0) + 0.5 * math.cos(x * 5.0),
             "存在多个局部极大值，\n三分只能收敛到其中某一个，漏掉全局最优。"),
        ]
        for i, (tt, badge, tn, col, fn, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 148, cw, 434, tone="white", radius=16, accent_top=col)
            C.add_chip_in(g, x + 24, 166, 178, 34, badge, tone=tn, size=16.5)
            C.add_rich_text_in(g, x + 24, 212, cw - 48, tt, size=22.0, color=C.TEXT, bold=True, align="center", leading=1.0)
            pb = M.PlotBox(x + 36, 260, cw - 72, 198, 0.0, 1.0, 0.4, 4.4)
            pb.draw_axes(g, xlabel="", ylabel="", show_grid=True)
            pb.draw_curve(g, fn, samples=120, color=col, width=3.2)
            C.add_rich_text_in(g, x + 24, 480, cw - 48, desc, size=17.5, color=C.TEXT_SUB, align="center", leading=1.36)
    C.add_callout(s, "s18-call", 64, 602, 1152, 54, "动笔前必问一句：这道题的函数为什么「严格单峰」？最稳妥的证据就是下一节的「凸函数性质」！", tone="violet", size=18.5)
    M.save_slide(s, 18, "pseudo_unimodal")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_mono_vs_unimodal()
    slide_04_why_one_mid_fails()
    slide_05_ternary_split()
    slide_06_symmetry_valley()
    slide_07_proof()
    slide_08_two_split_methods()
    slide_09_double_precision_trap()
    slide_10_fixed_iters()
    slide_11_int_plateau_trap()
    slide_12_int_template()
    slide_13_p3382_problem()
    slide_14_horner()
    slide_15_p3382_trace()
    slide_16_p3382_code1()
    slide_17_p3382_code2()
    slide_18_pseudo_unimodal()
