"""Lecture 46 Part 2 (Pages 12-23): Expected DP DAG, self-loop, P4550, P1850."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_12_fwd_vs_bwd() -> None:
    s = M.make_slide(12, "05 · 期望 DP 铁律", "概率 DP 正推，期望 DP 倒推：为什么？")
    with s.group("s12-top", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "正", "概率 DP 多正推（起点 → 终点）", tone="sky", accent_top=C.PRIMARY)
        nodes1 = {"s": (146, 286, "S", "sky"), "a": (334, 246, "A", "white"), "b": (334, 326, "B", "white"), "t": (522, 286, "T", "mint")}
        M.draw_graph(g, nodes1, [
            ("s", "a", C.PRIMARY, 2.4, None, True), ("s", "b", C.PRIMARY, 2.4, None, True),
            ("a", "t", C.TONES["mint"]["strong"], 2.4, None, True), ("b", "t", C.TONES["mint"]["strong"], 2.4, None, True),
        ], r=22, size=17.0)
        C.add_rich_text_in(g, 204, 232, 70, "p_{1}", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 204, 314, 70, "p_{2}", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_bullets_in(g, 88, 382, 512, [
            "初值：`prob[S] = 1`（确定从起点出发）。",
            "转移：`prob[v] += prob[u] · p(u → v)`。",
            "终点各状态概率直接相加就是答案。",
            "若硬用正推算期望，需同时维护“到达概率”与“条件期望”。",
        ], size=17.5, space_after=11)

    with s.group("s12-rhs", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "倒", "期望 DP 多倒推（终点 → 起点）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes2 = {"s": (738, 286, "S", "mint"), "a": (926, 246, "A", "white"), "b": (926, 326, "B", "white"), "t": (1114, 286, "T", "sky")}
        M.draw_graph(g, nodes2, [
            ("t", "a", C.TONES["mint"]["strong"], 2.4, None, True), ("t", "b", C.TONES["mint"]["strong"], 2.4, None, True),
            ("a", "s", C.PRIMARY, 2.4, None, True), ("b", "s", C.PRIMARY, 2.4, None, True),
        ], r=22, size=17.0)
        C.add_rich_text_in(g, 796, 232, 70, "p_{1}", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 796, 314, 70, "p_{2}", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_bullets_in(g, 680, 382, 512, [
            "初值：`dp[T] = 0`（到达终点后剩余代价为 0）。",
            "转移：`dp[u] = Σ p(u → v) · (dp[v] + cost)`。",
            "每个出边概率和天然为 1，**无需担心分母归一化**！",
            "最终直接输出 `dp[S]`，干净利落。",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=11)
    C.add_callout(s, "s12-call", 64, 594, 1152, 58, "一句话记住区别：**正推算“走到这里的概率”，倒推算“从这里走到终点的期望代价”。**", tone="sky", size=18.5)
    M.save_slide(s, 12, "fwd_vs_bwd")


def _slide_13_self_loop() -> None:
    s = M.make_slide(13, "05 · 期望 DP 铁律", "带自环的转移方程：三步移项消元法")
    with s.group("s13-top", bounds=Rect(64, 152, 600, 424)) as g:
        C.add_card_in(g, 64, 152, 600, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 90, 174, 548, "状态转移图（存在原地踏步自环）", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        # Self loop arc drawn above node u
        g.circle(236, 286, 46, fill="none", stroke=C.TONES["pink"]["strong"], stroke_width=2.6, dash="6,4")
        C.add_arrow_in(g, 200, 314, 214, 326, color=C.TONES["pink"]["strong"], width=2.4)
        M.pill_tag(g, 236, 212, 166, 34, "自环：prob = p", tone="pink", size=15.5)
        nodes = {"u": (236, 354, "u", "violet"), "v": (506, 354, "u+1", "mint")}
        M.draw_graph(g, nodes, [("u", "v", C.TONES["mint"]["strong"], 2.8, None, True)], r=34, size=18.0)
        C.add_rich_text_in(g, 294, 318, 160, "推进：1 - p", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_card_in(g, 90, 434, 548, 118, tone="slate", radius=12)
        C.add_rich_text_in(g, 112, 452, 504, "为什么不能直接写递归/DP？\n因为 `f[u]` 的右边又出现了 `f[u]`，直接算会无限循环！\n**解法：把它当成初中一元一次方程，移项把 `f[u]` 解出来！**", size=16.8, color=C.TEXT, leading=1.42)

    with s.group("s13-rhs", bounds=Rect(688, 152, 528, 424)) as g:
        steps = [
            ("1", "列全概率期望方程", "sky", "f[u] = p · (f[u] + 1) + (1 - p) · (f[u+1] + 1)"),
            ("2", "含 f[u] 的项移到左边", "amber", "(1 - p) · f[u] = (1 - p) · f[u+1] + 1"),
            ("3", "两边同除以 (1 - p)", "mint", "f[u] = f[u+1] + 1 / (1 - p)"),
        ]
        for idx, (num, title, tn, eq) in enumerate(steps):
            y = 152.0 + idx * 144.0
            C.add_card_in(g, 688, y, 528, 126, tone="white", radius=16, accent_left=C.TONES[tn]["strong"])
            rh = C.add_badge_title_row_in(g, 712, y + 14, 480, num, title, tone=tn, r=15.0, num_size=15.5, title_size=19.5)
            M.pill_tag(g, 952, y + 14 + rh + 32, 464, 46, eq, tone=tn, size=17.0)
            if idx < 2:
                C.add_arrow_in(g, 952, y + 128, 952, y + 142, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s13-call", 64, 594, 1152, 58, "几何分布直觉：每次成功率 `1 - p`，平均要抽 **`1 / (1 - p)`** 次才能推进——与移项结果分毫不差！", tone="mint", size=18.5)
    M.save_slide(s, 13, "self_loop")


def _slide_14_p4550_stmt() -> None:
    s = M.make_slide(14, "06 · 母题二：P4550", "洛谷 P4550《收集邮票》：递增价格双层模型")
    with s.group("s14-left", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "共有 `n` 种不同的邮票（`n <= 10^{4}`）。",
            "每次**等概率随机**抽到 1 种邮票（可重复）。",
            "**第 k 次抽取需要花费 k 元**（1, 2, 3, ... 递增！）。",
            "求集齐全部 `n` 种邮票的**期望总花费**（保留 2 位小数）。",
        ], size=18.5, space_after=15)
        C.add_card_in(g, 88, 456, 532, 96, tone="pink", radius=12)
        C.add_rich_text_in(g, 110, 474, 488, "**经典踩坑：以为答案 = E[T]·(E[T]+1)/2**\n错！因为 `E[T^{2}] ≠ E[T]^{2}`，必须把“期望次数”和“期望花费”拆成两层 DP！", size=16.8, color=C.TONES["pink"]["text"], leading=1.36)

    with s.group("s14-right", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "价格平移技巧：为什么能倒推？", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 694, 214, 496, "假设后续还需抽 `T` 次，原本若从第 1 元算起：\n`cost = 1 + 2 + ... + T`。", size=17.5, color=C.TEXT, leading=1.38)
        C.add_array_strip_in(g, 710, 294, ["1元", "2元", "3元", "...", "T元"], cell_w=82, cell_h=46, gap=10, tones=["sky", "sky", "sky", "slate", "sky"], val_size=16.5)
        C.add_arrow_in(g, 942, 344, 942, 378, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_rich_text_in(g, 694, 382, 496, "先再抽 1 次（花 1 元），后续每次价格**集体 +1**：", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_array_strip_in(g, 710, 416, ["1元", "1+1", "2+1", "...", "T+1"], cell_w=82, cell_h=46, gap=10, tones=["amber", "mint", "mint", "slate", "mint"], val_size=16.0)
        C.add_card_in(g, 694, 474, 496, 84, tone="amber", radius=12)
        C.add_rich_text_in(g, 716, 488, 452, "总变化：`新花费 = 本次 1 元 + 以后花费 + 以后次数`，\n即多出的价差刚好等于**后续期望次数 `f`**！", size=16.0, color=C.TEXT, leading=1.32)
    C.add_callout(s, "s14-call", 64, 594, 1152, 58, "价格平移是解决“**第 k 次操作代价递增为 k**”型期望题的万能杀手锏！", tone="sky", size=18.5)
    M.save_slide(s, 14, "p4550_stmt")


def _slide_15_p4550_derive() -> None:
    s = M.make_slide(15, "06 · 母题二：P4550", "双层倒推推导：先解次数 f[i]，再解花费 g[i]")
    with s.group("s15-f", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "1", "第一层：剩余期望次数 f[i]", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by + 6, 512, "定义：`f[i]` 表示已有 `i` 种邮票，集齐 `n` 种还需抽几次。", size=17.5, color=C.TEXT_SUB, leading=1.3)
        C.add_bullets_in(g, 88, by + 58, 512, [
            "终点初值：`f[n] = 0`。",
            "抽到已有（`i/n`）：停 `i`，贡献 `f[i] + 1`。",
            "抽到新种（`(n-i)/n`）：去 `i+1`，贡献 `f[i+1] + 1`。",
        ], size=17.0, space_after=10)
        C.add_card_in(g, 88, 392, 512, 156, tone="sky", radius=14)
        C.add_rich_text_in(g, 110, 412, 468, "移项消元（自环解）：", size=18.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 110, 452, 468, "f[i] = f[i+1] + n / (n - i)", size=22.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_rich_text_in(g, 110, 502, 468, "其实这就是经典的**赠券收集问题（Coupon Collector）**！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s15-g", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "2", "第二层：剩余期望花费 g[i]", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 680, by + 6, 512, "定义：`g[i]` 表示从 `i` 种起，后续每次收费 1,2,3... 的总期望。", size=17.2, color=C.TEXT_SUB, leading=1.3)
        C.add_bullets_in(g, 680, by + 66, 512, [
            "终点初值：`g[n] = 0`。",
            "停在 `i`：`g[i] + f[i] + 1`（价格整体 +1，多出 `f[i]`）。",
            "去到 `i+1`：`g[i+1] + f[i+1] + 1`。",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=12)
        C.add_card_in(g, 680, 392, 512, 156, tone="mint", radius=14)
        C.add_rich_text_in(g, 702, 410, 468, "把 `g[i]` 移项整理（用 `p = n / (n - i)`）：", size=17.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 696, 450, 480, "g[i] = g[i+1] + f[i+1] + i/(n-i)·f[i] + p", size=18.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_rich_text_in(g, 702, 502, 468, "注意这里用到的 `f[i]` **必须在上一行先算出来**！", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s15-call", 64, 594, 1152, 58, "自检顺序：循环必须 **`i = n - 1` 倒推到 `0`**，且同一轮内**先更新 `f[i]` 再更新 `g[i]`**。", tone="amber", size=18.5)
    M.save_slide(s, 15, "p4550_derive")


def _slide_16_p4550_table() -> None:
    s = M.make_slide(16, "06 · 母题二：P4550", "手算核对表：n = 3 时的逐层倒推轨迹")
    with s.group("s16-tbl", bounds=Rect(64, 154, 1152, 260)) as g:
        C.add_card_in(g, 64, 154, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 174, 1100, "n = 3 倒推演练（每步精确计算，无舍入误差）", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_table_in(
            g, 90, 214, 1100, 180,
            headers=["状态 i", "推进步数 p = 3/(3-i)", "剩余次数 f[i]", "自环附加项 i/(3-i)·f[i]", "剩余花费 g[i]"],
            rows=[
                ["i = 3（终点）", "—", "0.00", "—", "0.00"],
                ["i = 2", "3 / 1 = 3.00", "0 + 3 = 3.00", "(2/1) × 3 = 6.00", "0 + 0 + 6 + 3 = 9.00"],
                ["i = 1", "3 / 2 = 1.50", "3 + 1.5 = 4.50", "(1/2) × 4.5 = 2.25", "9 + 3 + 2.25 + 1.5 = 15.75"],
                ["i = 0（起点）", "3 / 3 = 1.00", "4.5 + 1 = 5.50", "0", "15.75 + 4.5 + 0 + 1 = 21.25"],
            ],
            col_widths=[170, 210, 200, 240, 280],
            header_size=17.0, cell_size=16.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["slate", "white", "sky", "mint"],
        )
    with s.group("s16-check", bounds=Rect(64, 434, 1152, 142)) as g:
        C.add_card_in(g, 64, 434, 560, 142, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 90, 456, 510, "用方差公式交叉验证 i = 2", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 90, 496, 510, "`T ~ Geom(1/3)` → `E[T] = 3`，`Var(T) = 6`，\n故 `E[T^{2}] = 15`，`E[T(T+1)/2] = (15 + 3) / 2 = 9.00`！", size=16.8, color=C.TEXT, leading=1.38)

        C.add_card_in(g, 656, 434, 560, 142, tone="white", radius=16, accent_left=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 456, 510, "与错误公式对比（差别巨大）", size=19.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 496, 510, "若误算 `f[0]·(f[0]+1)/2 = 5.5 × 6.5 / 2 = 17.875`，\n比正确值 **21.25** 足足少了 `3.375`！", size=16.8, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s16-call", 64, 594, 1152, 58, "考试写完期望题后，强烈建议手算 **`n = 2` 或 `n = 3`** 的小用例，10 秒即可揪出系数错位！", tone="sky", size=18.5)
    M.save_slide(s, 16, "p4550_table")


def _slide_17_p4550_code() -> None:
    M.add_code_slide(
        17, "06 · 母题二：P4550", "P4550 完整代码（1/2）：声明与终点初始化", "p4550_code_p1",
        M.P4550_CODE, "p4550.cpp", 1, 10, [4, 9, 10],
        "声明与初值",
        [
            "开 `double f[Maxn + 5], g[Maxn + 5]` 全局数组。",
            "终点 `i = n` 已集齐全部邮票，剩余次数 `f[n] = 0`。",
            "终点剩余花费同样为 `g[n] = 0.0`。",
        ],
        "精度与类型提示",
        "本题 `n <= 10^{4}`，双精度 `double` 有 15 位\n有效数字，满足 `%.2f` 误差 `< 10^{-2}` 绰绰有余！",
        "倒推期望 DP 的第一步永远是先写好终点 `f[n] = g[n] = 0.0`。",
        "sky",
    )
    M.add_code_slide(
        18, "06 · 母题二：P4550", "P4550 完整代码（2/2）：双层倒推与输出", "p4550_code_p2",
        M.P4550_CODE, "p4550.cpp", 11, 20, [13, 14, 15, 16],
        "转移顺序铁律",
        [
            "循环必须从 `i = n - 1` 倒推到 `0`。",
            "`(double)n / (n - i)` 强转防整数截断。",
            "先更新 `f[i]`，下一行立刻用它更新 `g[i]`。",
        ],
        "实测验证（全部通过）",
        "`n = 1` → `1.00`；`n = 2` → `7.00`；\n`n = 3` → `21.25`；`n = 10` → `506.43`。\n复杂度：`O(n)` 时间，`O(n)` 空间。",
        "若 `n` 达 `10^{6}` 且要求取模，只需把除法换成预处理逆元即可。",
        "mint",
    )


def _slide_18_p1850_stmt() -> None:
    s = M.make_slide(19, "07 · 母题三：P1850", "洛谷 P1850《换教室》：Floyd + 期望 DP 建模")
    with s.group("s19-left", bounds=Rect(64, 152, 570, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 570, 424, "题", "题意与关键参数", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 8, 522, [
            "共 `n` 节课（`n <= 2000`），最多提交 **`m` 次**换教室申请。",
            "第 i 节原在 `c[i]`，备选在 `d[i]`，申请成功概率 **`k[i]`**。",
            "校园共 `v` 栋楼（`v <= 300`），`e` 条无向边（**有重边！**）。",
            "求合理选择最多 `m` 节课申请，使总路程**期望最小**。",
        ], size=18.0, space_after=14)
        C.add_card_in(g, 88, 456, 522, 96, tone="amber", radius=12)
        C.add_rich_text_in(g, 110, 474, 478, "**第 1 步（别忘重边）**：先用 `O(v^{3})` **Floyd** 求任意两点最短路，读边必取 `min`。", size=16.6, color=C.TEXT, leading=1.36)

    with s.group("s19-right", bounds=Rect(658, 152, 558, 424)) as g:
        C.add_card_in(g, 658, 152, 558, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 684, 174, 506, "样例校园图（v=3, e=3）与最短路 Trap", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        nodes = {"1": (786, 290, "1", "sky"), "2": (1086, 290, "2", "sky"), "3": (936, 422, "3", "mint")}
        M.draw_graph(g, nodes, [
            ("1", "2", C.TONES["pink"]["strong"], 2.4, "6,4", False),
            ("1", "3", C.TONES["mint"]["strong"], 3.0, None, False),
            ("2", "3", C.TONES["mint"]["strong"], 3.0, None, False),
        ], r=28, size=19.0)
        M.pill_tag(g, 936, 268, 140, 32, "直连边权 = 5", tone="pink", size=15.5)
        M.pill_tag(g, 816, 376, 86, 32, "权 = 3", tone="mint", size=15.5)
        M.pill_tag(g, 1056, 376, 86, 32, "权 = 1", tone="mint", size=15.5)
        C.add_card_in(g, 684, 476, 506, 76, tone="mint", radius=12)
        C.add_rich_text_in(g, 706, 492, 462, "经 Floyd 松弛：`dis[1][2] = min(5, 3 + 1) = 4`！\n不跑 Floyd 直接查邻接矩阵会直接 WA。", size=16.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s19-call", 64, 594, 1152, 58, "为什么可以正推 DP？因为“**申请是否提交**”是决策，转移概率只依赖 `k[i-1]` 与 `k[i]`，用线性性直接加期望路程！", tone="sky", size=18.0)
    M.save_slide(s, 19, "p1850_stmt")


def _slide_19_p1850_dp() -> None:
    s = M.make_slide(20, "07 · 母题三：P1850", "状态设计与四分支转移矩阵（第 i-1 节 → 第 i 节）")
    with s.group("s20-def", bounds=Rect(64, 150, 1152, 106)) as g:
        C.add_card_in(g, 64, 150, 1152, 106, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 168, 1096, "**状态定义**：`dp[i][j][0/1]` = 前 `i` 节课、已提交 **`j` 次**申请、第 `i` 节不申请(`0`) / 申请(`1`) 的最小期望总路程。", size=19.0, color=C.TEXT, leading=1.2)
        C.add_rich_text_in(g, 92, 210, 1096, "**空间优化**：第 `i` 层只依赖第 `i - 1` 层，滚动数组 `dp[2][Maxn + 5][2]` 仅需 `< 1 MB`！记 `p = k[i-1], q = k[i]`。", size=17.5, color=C.TEXT_SUB, leading=1.0)

    # 2x2 transition grid
    cells = [
        (64, 276, "0 → 0（都不申请）", "slate", "确定路线：`c0 → c1`\n增量：`dis[c0][c1]`\n申请数：`j` 不变"),
        (656, 276, "1 → 0（前申，后不申）", "sky", "概率 `p`：`d0 → c1`\n概率 `1 - p`：`c0 → c1`\n申请数：`j` 不变"),
        (64, 434, "0 → 1（前不申，后申）", "violet", "概率 `q`：`c0 → d1`\n概率 `1 - q`：`c0 → c1`\n申请数：`j - 1 → j`（需 `j >= 1`）"),
        (656, 434, "1 → 1（都申请 · 4 种组合）", "mint", "`pq·dis[d0][d1] + p(1-q)·dis[d0][c1]`\n`+ (1-p)q·dis[c0][d1] + (1-p)(1-q)·dis[c0][c1]`\n申请数：`j - 1 → j`（需 `j >= 1`）"),
    ]
    for idx, (x, y, ttl, tn, body) in enumerate(cells):
        with s.group(f"s20-c{idx}", bounds=Rect(x, y, 560, 140)) as g:
            C.add_card_in(g, x, y, 560, 140, tone="white", radius=16, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 24, y + 14, 512, ttl, size=19.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, x + 24, y + 50, 512, body, size=16.5, color=C.TEXT, leading=1.36)
    C.add_callout(s, "s20-call", 64, 594, 1152, 58, "别漏边界：初值 `dp[1][0][0] = 0`，**只有 `m >= 1` 时**才置 `dp[1][1][1] = 0`（防 `m = 0` 时越权申请！）。", tone="pink", size=18.0)
    M.save_slide(s, 20, "p1850_dp")


def _slide_20_p1850_trace() -> None:
    s = M.make_slide(21, "07 · 母题三：P1850", "样例手算追踪：为什么最优策略是申请第 1、3 节？")
    with s.group("s21-top", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 172, 1100, "输入：`n=3, m=2`，`c=[2,1,2]`，`d=[1,2,1]`，`k=[0.8, 0.2, 0.5]`，最短路 `dis(1,2)=4`", size=18.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_table_in(
            g, 90, 212, 1100, 180,
            headers=["申请方案（0/1）", "第 1 → 2 节期望路程", "第 2 → 3 节期望路程", "总期望路程"],
            rows=[
                ["(0, 0, 0) · 0 次", "dis[2][1] = 4.00", "dis[1][2] = 4.00", "8.00"],
                ["(1, 0, 0) · 1 次", "0.8×0 + 0.2×4 = 0.80", "dis[1][2] = 4.00", "4.80"],
                ["(1, 1, 0) · 2 次", "0.8×0.2×4 + 0.2×0.8×4 = 1.28", "0.2×0 + 0.8×4 = 3.20", "4.48"],
                ["(1, 0, 1) · 2 次", "0.8×0 + 0.2×4 = 0.80", "0.5×0 + 0.5×4 = 2.00", "2.80（最优！）"],
            ],
            col_widths=[240, 330, 310, 220],
            header_size=17.0, cell_size=16.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "white", "white", "mint"],
        )
    with s.group("s21-bot", bounds=Rect(64, 432, 1152, 144)) as g:
        C.add_card_in(g, 64, 432, 560, 144, tone="violet", radius=16)
        C.add_rich_text_in(g, 90, 454, 510, "直觉验证：为什么 `(1, 0, 1)` 完胜？", size=19.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 90, 492, 510, "第 2 节本来就在楼 1（且 `k[2]=0.2` 很低），\n换第 1、3 节把三节课全凑到楼 1，**收益远高于换第 2 节**！", size=16.8, color=C.TEXT, leading=1.38)

        C.add_card_in(g, 656, 432, 560, 144, tone="amber", radius=16)
        C.add_rich_text_in(g, 682, 454, 510, "独立边界测试用例", size=19.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 492, 510, "同一张图把 `m` 改为 `0` → 只能走 `(0,0,0)` = **`8.00`**；\n重边 `(1,2,10)` 与 `(1,2,4)` → 取 min 后 = **`4.00`**。", size=16.8, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s21-call", 64, 594, 1152, 58, "核心洞察：**概率之间不独立没关系，因为相邻两节的期望费用只看局部 2×2 联合概率。**", tone="mint", size=18.5)
    M.save_slide(s, 21, "p1850_trace")


def _slide_21_p1850_code1() -> None:
    M.add_code_slide(
        22, "07 · 母题三：P1850", "P1850 核心代码（1/4）：Floyd 最短路预处理", "p1850_code1",
        M.P1850_CODE, "p1850.cpp", 19, 33, [21, 26, 27, 29],
        "Floyd 预处理要点",
        [
            "`L1-18` 为标准头文件、全局数组与 `scanf` 读入。",
            "对角线 `dis[i][i] = 0`，防原地不动加出 `INF`。",
            "无向图读边取 `min`，稳防**重边覆盖**。",
        ],
        "防溢出提醒",
        "`0x3f3f3f3f ≈ 1.06 × 10^{9}`，\n两倍相加 `< INT_MAX`，\n`dis[i][t] + dis[t][j]` 绝不会溢出！",
        "中转点 `t` 必须在最外层；本题 `v <= 300`，`300^{3}` 运算瞬过。",
        "sky",
    )


def _slide_22_p1850_code2() -> None:
    M.add_code_slide(
        23, "07 · 母题三：P1850", "P1850 核心代码（2/4）：滚动初值与 0 态转移", "p1850_code2",
        M.P1850_CODE, "p1850.cpp", 34, 48, [36, 37, 38, 41, 47],
        "滚动数组要点",
        [
            "`m >= 1` 才置 `dp[1][1][1] = 0.0`（防 `m = 0` 越权）。",
            "`cur = i & 1, pre = cur ^ 1` 仅占 `< 1 MB`。",
            "每进入新层 `i`，先把 `dp[cur]` 全重置为 `1e18`。",
        ],
        "别名提速技巧",
        "提前取出 `p, q, c0, d0, c1, d1`，\n让后续 4 分支期望转移一目了然、\n绝不抄错下标！",
        "别忘了 `lim = min(i, m)`，前 `i` 节课最多申请 `i` 次。",
        "violet",
    )


def _slide_23_p1850_code3() -> None:
    M.add_code_slide(
        24, "07 · 母题三：P1850", "P1850 核心代码（3/4）：4 分支期望转移", "p1850_code3_p1",
        M.P1850_CODE, "p1850.cpp", 49, 62, [53, 55, 58],
        "4 分支精读",
        [
            "`v00`、`v10` 无需消耗本节申请，`j` 保持不变。",
            "`v01`、`v11` 仅在 **`j >= 1`** 时计算，防下标 `-1`。",
            "4 项概率系数和严格等于 `1`！",
        ],
        "对照校验",
        "当 `p = 1, q = 1` 时，`v11` 退化为\n`dis[d0][d1]`（100% 走备选教室），\n心算 2 秒即可确认无误！",
        "拆分 `v00/v10/v01/v11` 四个临时变量，可读性与调错效率拉满。",
        "sky",
    )
    M.add_code_slide(
        25, "07 · 母题三：P1850", "P1850 核心代码（4/4）：汇合状态与答案输出", "p1850_code3_p2",
        M.P1850_CODE, "p1850.cpp", 63, 73, [63, 68, 70],
        "答案汇总要点",
        [
            "`dp[cur][j][1] = min(v01, v11)` 收尾本轮 `j`。",
            "`last = n & 1` 定位最后一层滚动下标。",
            "题意是**至多** `m` 次，必须枚举 `j = 0..m` 取 `min`！",
        ],
        "实测验证（全部通过）",
        "官方样例 → **`2.80`**；\n`m = 0` → **`8.00`**；\n重边 `(1,2,10)/(1,2,4)` → **`4.00`**。",
        "交题前核对输出格式 `printf(\"%.2f\\n\", ans);`，保留 2 位小数。",
        "mint",
    )


def build_part2() -> None:
    _slide_12_fwd_vs_bwd()
    _slide_13_self_loop()
    _slide_14_p4550_stmt()
    _slide_15_p4550_derive()
    _slide_16_p4550_table()
    _slide_17_p4550_code()
    _slide_18_p1850_stmt()
    _slide_19_p1850_dp()
    _slide_20_p1850_trace()
    _slide_21_p1850_code1()
    _slide_22_p1850_code2()
    _slide_23_p1850_code3()
