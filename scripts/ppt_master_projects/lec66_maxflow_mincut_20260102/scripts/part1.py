"""Lecture 66 Part 1 (slides 1-12): Cover, residual network, Max-Flow Min-Cut theorem."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import PROJ, TOTAL, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]
SLATE = C.TONES["slate"]["strong"]


def _s01_cover() -> None:
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip=f"Stage 5 · 第 66 讲 · 共 {TOTAL} 页",
        title_lines=["网络流 I：", "最大流与最小割定理"],
        subtitle_en="Dinic Multi-Path & Max-Flow Min-Cut",
        intro="从反向边“反悔票”直觉出发，彻底讲透 Dinic 分层多路增广、当前弧优化与最小割三大经典建模。",
        tags=[("反向边 i^1", "pink"), ("Dinic 分层", "sky"), ("闭合子图", "mint"), ("方格取数", "violet")],
        title_size=50.0,
        chip_w=308.0,
    )
    try:
        C.add_chip_in(pv, 760, 152, 210, 32, "最大流 = 最小割 = 50", tone="sky", size=14.5)
        C.add_chip_in(pv, 984, 152, 208, 32, "虚线：反悔反向边", tone="pink", size=14.0)
        pv.line(976, 202, 976, 514, stroke=PINK, stroke_width=2.5, dash="8 6")
        C.add_rich_text_in(pv, 984, 204, 110, "最小割线", size=14.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        nodes = {
            "S": (792, 366, "violet"),
            "A": (910, 272, "sky"),
            "B": (910, 460, "sky"),
            "C": (1042, 272, "mint"),
            "D": (1042, 460, "mint"),
            "T": (1160, 366, "amber"),
        }
        edges = [
            ("S", "A", "30", SKY, 3.0),
            ("S", "B", "20", SKY, 2.5),
            ("A", "C", "20", PINK, 3.0),
            ("A", "D", "10", SKY, 2.2),
            ("B", "D", "20", PINK, 3.0),
            ("C", "T", "20", MINT, 2.8),
            ("D", "T", "30", MINT, 3.0),
        ]
        for u, v, lbl, col, sw in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(pv, sx, sy, ex, ey, color=col, width=sw)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            nx, ny = -dy / d, dx / d
            pv.rect(mx + nx * 18 - 17, my + ny * 18 - 11, 34, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
            C.add_rich_text_in(pv, mx + nx * 18 - 17, my + ny * 18 - 9, 34, lbl, size=14.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        pv.path("M 1020 254 Q 976 226 932 254", fill="none", stroke=PINK, stroke_width=2.0, dash="6 4", marker_end="arrow")
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(pv, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(pv, 760, 540, 432, 34, "成对存边 i^1 · 分层多路增广 O(n^{2}m)", tone="mint", size=14.5)
    finally:
        pv.__exit__(None, None, None)
    save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = make_slide(2, "学习路线 · 本讲全景", "从反悔边到最小割建模的完整路径")
    cols = [
        ("1", "流网络与反向边", "sky", "概念与反例", ["流网络三大守恒约束", "贪心找路反例图示", "残留网络与 i^1 反悔边", "割与最大流最小割定理"]),
        ("2", "Dinic 满血实现", "mint", "核心引擎", ["BFS 分层图与多路增广", "当前弧优化 cur[u]", "炸点剪枝 dep[v] = -1", "P3376 代码与样例手推"]),
        ("3", "复杂度与选型", "violet", "理论与工程", ["一般图 O(n^{2}m) 边界", "二分图 O(m√n)", "Dinic vs EK vs ISAP", "卡常与 Inf 防爆技巧"]),
        ("4", "最小割经典建模", "amber", "实战突破", ["最大权闭合子图 P2762", "最小割归属集合判定", "棋盘黑白染色 P2774", "常见最小割套路速查"]),
    ]
    with s.group("s2-cols", bounds=Rect(64, 152, 1152, 412)) as g:
        for i, (num, title, tone, tag, items) in enumerate(cols):
            x = 64 + i * 294
            y = card_with_badge(g, x, 152, 270, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_chip_in(g, x + 20, y, 134, 30, tag, tone=tone, size=14.5)
            C.add_bullets_in(g, x + 20, y + 48, 230, items, size=16.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            C.add_chip_in(g, x + 20, 514, 230, 32, f"第 {i + 1} 阶段核心模块", tone=tone, size=14.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 54, "核心抓手：反向边不是倒着流，而是给后续流量一张撤销并改道的反悔票。", tone="sky", size=18.5)
    save_slide(s, 2, "roadmap")


def _s03_flow_def() -> None:
    s = make_slide(3, "流网络基础 · 数学定义", "有向带权图里的三条硬性守恒约束")
    with s.group("s3-l", bounds=Rect(64, 152, 588, 420)) as g:
        y = card_with_badge(g, 64, 152, 588, 420, "1", "流网络 G = (V, E, c, s, t) 的三条铁律", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 6, 540, [
            "容量限制：每条边流量 f(u, v) 不超过管道上限 c(u, v)",
            "反对称性：反向虚拟流满足 f(v, u) = -f(u, v)",
            "流量守恒：除源 s 和汇 t 外，流入总量 = 流出总量",
            "目标函数：最大化从源点 s 净流出的总水量 |f|",
        ], size=17.5, bullet_color=SKY, space_after=16)
        C.add_chip_in(g, 88, 512, 540, 38, "管道模型：中间路口绝不存水，也不凭空造水", tone="sky", size=16.0)
    with s.group("s3-rcards", bounds=Rect(676, 152, 540, 420)) as g:
        C.add_card_in(g, 676, 152, 540, 108, tone="sky", radius=14)
        C.add_card_in(g, 676, 280, 540, 134, tone="mint", radius=14)
        C.add_card_in(g, 676, 434, 540, 138, tone="violet", radius=14)
    C.add_formula(s, "s3-f1", r"0 \le f(u, v) \le c(u, v)", 692, 166, 508, 80, size=24.0)
    C.add_formula(s, "s3-f2", r"\sum_{u} f(u, v) = \sum_{w} f(v, w), \quad v \notin \{s, t\}", 692, 294, 508, 106, size=19.5)
    C.add_formula(s, "s3-f3", r"|f| = \sum_{(s,v) \in E} f(s, v) - \sum_{(v,s) \in E} f(v, s)", 692, 448, 508, 110, size=19.0)
    C.add_callout(s, "s3-call", 64, 594, 1152, 54, "注意：若图中存在自环 (u, u)，它不改变净流量，建图时可直接忽略。", tone="amber", size=18.0)
    save_slide(s, 3, "flow_def")


def _s04_greedy_fail() -> None:
    s = make_slide(4, "破局直觉 · 反例证伪", "为什么只顺着正边贪心找路一定出错？")
    with s.group("s4-l", bounds=Rect(64, 152, 560, 420)) as g:
        C.add_card_in(g, 64, 152, 560, 420, tone="white", radius=16, accent_top=PINK)
        C.add_rich_text_in(g, 88, 170, 512, "反例：贪心先走中间对角线 S → A → B → T", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        nodes = {"S": (132, 354, "violet"), "A": (344, 254, "sky"), "B": (344, 454, "sky"), "T": (556, 354, "amber")}
        edges = [("S", "A", "1", SKY), ("S", "B", "1", SLATE), ("A", "B", "1", PINK), ("A", "T", "1", SLATE), ("B", "T", "1", SKY)]
        for u, v, lbl, col in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=3.0 if col != SLATE else 2.2)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            nx, ny = -dy / d, dx / d
            g.rect(mx + nx * 18 - 14, my + ny * 18 - 11, 28, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
            C.add_rich_text_in(g, mx + nx * 18 - 14, my + ny * 18 - 9, 28, lbl, size=14.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 88, 514, 512, 36, "S→A→B→T 占满容量 1 后，正边被卡死，总流仅 = 1", tone="pink", size=15.0)
    with s.group("s4-r", bounds=Rect(648, 152, 568, 420)) as g:
        C.add_card_in(g, 648, 152, 568, 420, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 170, 520, "正解：允许“撤销”中间边 A → B，总流翻倍到 2", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        nodes = {"S": (716, 354, "violet"), "A": (928, 254, "mint"), "B": (928, 454, "mint"), "T": (1140, 354, "amber")}
        edges = [("S", "A", "1", MINT, None), ("S", "B", "1", MINT, None), ("B", "A", "1", VIO, "6 4"), ("A", "T", "1", MINT, None), ("B", "T", "1", MINT, None)]
        for u, v, lbl, col, dsh in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=3.0, dash=dsh)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            nx, ny = -dy / d, dx / d
            g.rect(mx + nx * 18 - 14, my + ny * 18 - 11, 28, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
            C.add_rich_text_in(g, mx + nx * 18 - 14, my + ny * 18 - 9, 28, lbl, size=14.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 672, 514, 520, 36, "再走 S→B→A→T 抵消 A→B，等效两条独立满流路径", tone="mint", size=15.0)
    C.add_callout(s, "s4-call", 64, 594, 1152, 54, "破局关键：每走 1 单位正边，就给反向边充入 1 单位“可退票额度”。", tone="mint", size=18.5)
    save_slide(s, 4, "greedy_fail")


def _s05_residual_def() -> None:
    s = make_slide(5, "残留网络 · 核心定义", "剩余容量与反向反悔边的统一数学表达")
    with s.group("s5-fbg", bounds=Rect(64, 152, 1152, 108)) as g:
        C.add_card_in(g, 64, 152, 1152, 108, tone="sky", radius=16)
    C.add_formula(s, "s5-f1", r"c_{f}(u, v) = c(u, v) - f(u, v) \ge 0 \quad (u \to v \text{ remaining})", 88, 164, 1104, 84, size=22.0)
    with s.group("s5-cards", bounds=Rect(64, 284, 1152, 286)) as g:
        y1 = card_with_badge(g, 64, 284, 560, 286, "1", "正向残留边：还能继续加流", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y1 + 4, 512, [
            "初始容量为原边上限 c(u, v)",
            "每次推流 f 后，cap[i] 减少 f",
            "只有 cap[i] > 0 的边才在残留图中可见",
        ], size=17.5, bullet_color=SKY, space_after=14)
        C.add_chip_in(g, 88, 514, 512, 34, "cap[i] -= f;  // 消耗剩余管道额度", tone="sky", size=15.0)
        y2 = card_with_badge(g, 648, 284, 568, 286, "2", "反向残留边：允许反悔撤流", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 672, y2 + 4, 520, [
            "初始容量为 0（还没有流量可退）",
            "正边推流 f 后，反边 cap[i ^ 1] 增加 f",
            "沿反边走 f 单位 = 原正边减少 f 单位流量",
        ], size=17.5, bullet_color=PINK, space_after=14)
        C.add_chip_in(g, 672, 514, 520, 34, "cap[i ^ 1] += f;  // 生成退流反悔票", tone="pink", size=15.0)
    C.add_callout(s, "s5-call", 64, 594, 1152, 54, "不变量：对于每一对正反边，cap[i] + cap[i ^ 1] 始终等于原容量 c(u, v)。", tone="violet", size=18.0)
    save_slide(s, 5, "residual_def")


def _s06_residual_visual() -> None:
    s = make_slide(6, "残留网络 · 推流图解", "单条边推流 3 单位前后的双向容量变化")
    with s.group("s6-vis", bounds=Rect(64, 152, 1152, 420)) as g:
        stages = [
            ("初始态 (已流 0)", 64, "10", "0", "sky"),
            ("正推 3 (已流 3)", 458, "7", "3", "mint"),
            ("反退 2 (等效流 1)", 852, "9", "1", "violet"),
        ]
        for stitle, x, fwd, bwd, tone in stages:
            C.add_card_in(g, x, 152, 364, 420, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_chip_in(g, x + 22, 174, 320, 34, stitle, tone=tone, size=16.5)
            ux, uy = x + 82, 346
            vx, vy = x + 282, 346
            C.add_arrow_in(g, ux + 28, uy - 16, vx - 30, vy - 16, color=SKY, width=3.2)
            g.rect(x + 150, uy - 44, 64, 24, rx=6, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.2)
            C.add_rich_text_in(g, x + 150, uy - 41, 64, f"正 {fwd}", size=14.5, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
            C.add_arrow_in(g, vx - 28, vy + 18, ux + 30, uy + 18, color=PINK, width=2.8, dash="6 4")
            g.rect(x + 150, uy + 24, 64, 24, rx=6, fill=C.TONES["pink"]["fill"], stroke=PINK, stroke_width=1.2)
            C.add_rich_text_in(g, x + 150, uy + 27, 64, f"反 {bwd}", size=14.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
            C.add_graph_node_in(g, ux, uy, 24, "u", tone="sky", size=18.0)
            C.add_graph_node_in(g, vx, vy, 24, "v", tone="mint", size=18.0)
            C.add_rich_text_in(g, x + 22, 444, 320, f"cap[i] + cap[i^1] = {fwd} + {bwd} = 10", size=16.5, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_chip_in(g, x + 22, 502, 320, 36, f"真实流量 = {bwd}，剩余可推 = {fwd}", tone=tone, size=15.0)
        C.add_arrow_in(g, 432, 346, 454, 346, color=C.TEXT, width=2.8)
        C.add_arrow_in(g, 826, 346, 848, 346, color=C.TEXT, width=2.8)
    C.add_callout(s, "s6-call", 64, 594, 1152, 54, "记法：反向边剩余容量 cap[i ^ 1] 的实时值，恰好等于该原边当前实际通过的流量。", tone="sky", size=18.0)
    save_slide(s, 6, "residual_visual")


def _s07_tot_pair() -> None:
    s = make_slide(7, "工程技巧 · 成对编号", "为什么边计数器 tot 必须从 1 开始？")
    with s.group("s7-tbl", bounds=Rect(64, 152, 748, 286)) as g:
        C.add_table_in(
            g, 64, 152, 748, 286,
            headers=["边序号 i", "方向", "i 的二进制", "i ^ 1", "对应配对边"],
            rows=[
                ["2", "u → v (正)", "0010", "3", "v → u (反)"],
                ["3", "v → u (反)", "0011", "2", "u → v (正)"],
                ["4", "a → b (正)", "0100", "5", "b → a (反)"],
                ["5", "b → a (反)", "0101", "4", "a → b (正)"],
            ],
            col_widths=[120, 160, 150, 110, 208],
            row_tones=["sky", "pink", "mint", "pink"],
        )
    with s.group("s7-r", bounds=Rect(832, 152, 384, 286)) as g:
        y = card_with_badge(g, 832, 152, 384, 286, "!", "反例：tot = 0 会出事", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 854, y + 4, 340, [
            "第 1 条边若占下标 1，则 1^1 = 0",
            "而 head[u] 结束哨兵恰好是 0",
            "配对错位成 (0,1)(2,3) 彻底炸裂",
        ], size=16.5, bullet_color=PINK, space_after=12)
        C.add_chip_in(g, 854, 386, 340, 32, "死记：int tot = 1; // 首条正边=2", tone="pink", size=14.5)
    with s.group("s7-bot", bounds=Rect(64, 460, 1152, 110)) as g:
        C.add_card_in(g, 64, 460, 1152, 110, tone="sky", radius=16)
        C.add_rich_text_in(g, 88, 480, 1104, "链式前向星成对加边数组大小红线：", size=18.5, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 514, 1104, "每条有向边插入 2 次（正+反），无向图需 4 倍空间；Maxm 务必至少开 2 * m + 10（并算上 S/T 虚拟边）！", size=17.5, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s7-call", 64, 594, 1152, 54, "口诀：tot 从 1 起，2 配 3、4 配 5，异或 1 秒跳对边，0 号留作链表终止符。", tone="mint", size=18.5)
    save_slide(s, 7, "tot_pair")


def _s08_cut_def() -> None:
    s = make_slide(8, "最小割定理 · 直观图解", "把所有点分成 S 侧和 T 侧，只剪从 S 跨到 T 的边")
    with s.group("s8-l", bounds=Rect(64, 152, 648, 420)) as g:
        C.add_card_in(g, 64, 152, 648, 420, tone="white", radius=16, accent_top=VIO)
        g.rect(86, 178, 286, 314, rx=16, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.8, dash="6 4")
        g.rect(404, 178, 286, 314, rx=16, fill=C.TONES["amber"]["fill"], stroke=AMB, stroke_width=1.8, dash="6 4")
        C.add_rich_text_in(g, 100, 190, 250, "点集 S（含源点 s）", size=16.5, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 418, 190, 250, "点集 T（含汇点 t）", size=16.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        g.line(388, 168, 388, 504, stroke=PINK, stroke_width=3.0, dash="9 6")
        nodes = {"s": (152, 336, "violet"), "a": (306, 266, "sky"), "b": (306, 408, "sky"), "c": (472, 266, "amber"), "d": (472, 408, "amber"), "t": (626, 336, "mint")}
        edges = [("s", "a", "30", SKY, False, 0, -24), ("s", "b", "20", SKY, False, 0, 24), ("a", "c", "20", PINK, True, 0, -24), ("b", "d", "20", PINK, True, 0, 24), ("d", "a", "15", SLATE, False, -24, -22), ("c", "t", "20", AMB, False, 0, -24), ("d", "t", "30", AMB, False, 0, 24)]
        for u, v, lbl, col, is_cut, ox, oy in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=3.4 if is_cut else 2.2, dash="5 4" if u == "d" else None)
            mx, my = (sx + ex) / 2 + ox, (sy + ey) / 2 + oy
            g.rect(mx - 16, my - 11, 32, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
            C.add_rich_text_in(g, mx - 16, my - 9, 32, lbl, size=14.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 88, 514, 600, 36, "割容量仅计 S → T 边（20+20 = 40），不计 T → S 边", tone="pink", size=15.0)
    with s.group("s8-r", bounds=Rect(732, 152, 484, 420)) as g:
        y = card_with_badge(g, 732, 152, 484, 420, "!", "为什么 T → S 边不计入割容量？", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 756, y + 6, 436, [
            "我们关心的是源到汇的最大净流量",
            "任何从 T 流回 S 的水只会抵消净流出",
            "剪断 S → T 边后，水再也无法从 s 到 t",
            "反向边 d → a 在最小割上实际流量为 0",
        ], size=17.5, bullet_color=VIO, space_after=16)
        C.add_chip_in(g, 756, 514, 436, 36, "cap(S, T) = sum c(u, v)  (u in S, v in T)", tone="violet", size=15.0)
    C.add_callout(s, "s8-call", 64, 594, 1152, 54, "最小割 = 找出一种 s in S、t in T 的二分方案，让从 S 跨到 T 的边权之和最小。", tone="violet", size=18.0)
    save_slide(s, 8, "cut_def")


def _s09_mfmc_hero() -> None:
    s = make_slide(9, "核心定理 · 全课灵魂", "最大流最小割定理（Max-Flow Min-Cut Theorem）")
    with s.group("s9-fbg", bounds=Rect(64, 152, 1152, 120)) as g:
        C.add_card_in(g, 64, 152, 1152, 120, tone="sky", radius=16)
    C.add_formula(s, "s9-f1", r"\max_{f} |f| = \min_{(S, T)} \sum_{u \in S,\, v \in T} c(u, v)", 88, 166, 1104, 92, size=26.0)
    with s.group("s9-cards", bounds=Rect(64, 296, 1152, 276)) as g:
        items = [
            ("1", "任意流 <= 任意割", "sky", "弱对偶性", "无论怎么灌水，净流量都不可能超过任何一道把 s 和 t 分开的堤坝总宽度。"),
            ("2", "无增广路则达上界", "mint", "强对偶性", "当残留网络里 s 再也走不到 t 时，可达点设为 S，不可达设为 T，必有 |f| = cap(S,T)。"),
            ("3", "提取最小割点集", "violet", "算法落地", "跑完 Dinic 最后一次失败 BFS 后，dep[u] != -1 是 S 侧，dep[u] == -1 是 T 侧！"),
        ]
        for i, (num, title, tone, tag, desc) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 296, 368, 276, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_chip_in(g, x + 20, y, 130, 30, tag, tone=tone, size=14.5)
            C.add_rich_text_in(g, x + 20, y + 48, 328, desc, size=17.0, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 20, 520, 328, 32, f"定理三等价结论 · 视角 {i + 1}", tone=tone, size=14.0)
    C.add_callout(s, "s9-call", 64, 594, 1152, 54, "这就是为什么所有“选与不选 + 依赖惩罚”的最优化问题都能变成最小割！", tone="sky", size=18.5)
    save_slide(s, 9, "mfmc_hero")


def _s10_proof_ladder() -> None:
    s = make_slide(10, "严谨推导 · 证明阶梯", "四步证明：无增广路时 |f| 恰好等于某个割的容量")
    latex = (
        r"\begin{aligned}"
        r"S &= \{u \mid s \rightsquigarrow u\} \\"
        r"T &= V \setminus S \implies t \in T \\"
        r"c_{f}(u, v) &= 0 \implies f(u, v) = c(u, v) \\"
        r"f(v, u) &= 0 \implies |f| = \mathrm{cap}(S, T)"
        r"\end{aligned}"
    )
    steps = [
        ("1", "定义 S 为残留网络中 s 仍能到达的点集", "sky"),
        ("2", "因已无增广路，t 必在 T 中，构成合法割", "violet"),
        ("3", "正向跨割边全满流，否则 v 可被 S 到达", "mint"),
        ("4", "反向跨割边全为 0，等号成立证毕", "amber"),
    ]
    C.add_derivation_ladder(s, "s10-lad", 64, 152, 1152, 418, latex, steps, formula_size=22.0, left_ratio=0.60, header_title="Max-Flow = Min-Cut 构造性证明")
    C.add_callout(s, "s10-call", 64, 594, 1152, 54, "证明副产品：无需额外代码，最后一次 BFS 的 dep[u] != -1 就是最小割 S 集。", tone="mint", size=18.0)
    save_slide(s, 10, "proof_ladder")


def _s11_cut_extract() -> None:
    s = make_slide(11, "定理落地 · 提取方案", "在残留网络中一眼找出最小割边与 S / T 归属")
    with s.group("s11-vis", bounds=Rect(64, 152, 1152, 420)) as g:
        C.add_card_in(g, 64, 152, 1152, 420, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 88, 172, 1104, "最终残留网络（s → t 已断流）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        g.rect(92, 212, 468, 286, rx=16, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=2.0, dash="6 4")
        g.rect(612, 212, 576, 286, rx=16, fill=C.TONES["amber"]["fill"], stroke=AMB, stroke_width=2.0, dash="6 4")
        C.add_chip_in(g, 112, 228, 228, 32, "S 侧: dep[u] != -1", tone="sky", size=16.0)
        C.add_chip_in(g, 632, 228, 228, 32, "T 侧: dep[u] == -1", tone="amber", size=16.0)
        nodes = {"s": (188, 366, "violet"), "a": (396, 306, "sky"), "b": (396, 434, "sky"), "c": (736, 306, "amber"), "d": (736, 434, "amber"), "t": (1036, 366, "mint")}
        edges = [
            ("s", "a", "残 10", SKY, None, -30),
            ("s", "b", "残 8", SKY, None, 30),
            ("a", "c", "满流 0", PINK, "6 4", -30),
            ("b", "d", "满流 0", PINK, "6 4", 30),
            ("c", "t", "残 5", AMB, None, -30),
            ("d", "t", "残 0", SLATE, "5 4", 30),
        ]
        for u, v, lbl, col, dsh, off in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=2.8, dash=dsh)
            mx, my = (sx + ex) / 2, (sy + ey) / 2 + off
            if u in ("a", "b") and v in ("c", "d"):
                mx = 586
                my = 278 if u == "a" else 462
            g.rect(mx - 34, my - 11, 68, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
            C.add_rich_text_in(g, mx - 34, my - 9, 68, lbl, size=14.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 92, 514, 1096, 38, "判断割边：(u, v) 原为正边，且 dep[u] != -1、dep[v] == -1，同时 cap[e] == 0（P2762 直接用 dep 读答案！）", tone="mint", size=16.0)
    C.add_callout(s, "s11-call", 64, 594, 1152, 54, "易错：满流边不一定是最小割边，必须一端在 S 侧、另一端在 T 侧。", tone="pink", size=18.0)
    save_slide(s, 11, "cut_extract")


def _s12_part1_recap() -> None:
    s = make_slide(12, "阶段小结 · 过渡", "进入 Dinic 算法前必须锁死的四个基石")
    with s.group("s12-grid", bounds=Rect(64, 152, 1152, 412)) as g:
        cards = [
            ("1", "三大约束", "sky", "容量上限、反对称、除 s/t 外流入=流出；最大流 = 从 s 净流出总量。"),
            ("2", "反悔边机制", "pink", "正边推 f、反边加 f；本质是允许后续路径抵消早期错误决策。"),
            ("3", "成对存边 i^1", "mint", "tot 从 1 起步，2 与 3、4 与 5 成对；数组至少开 2m+10。"),
            ("4", "最大流=最小割", "violet", "无增广路时 dep != -1 构成 S 侧，直接定位最小割方案。"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 212
            y = card_with_badge(g, x, y0, 566, 192, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=22.0)
            C.add_rich_text_in(g, x + 22, y + 8, 522, txt, size=18.0, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 144, 522, 30, f"基石 {num} · 后续所有网络流共用", tone=tone, size=14.0)
    C.add_callout(s, "s12-call", 64, 594, 1152, 54, "下一节：既然只需不断找增广路，怎么一次找很多条且绝不绕死？答案就是 Dinic！", tone="sky", size=18.0)
    save_slide(s, 12, "part1_recap")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_flow_def()
    _s04_greedy_fail()
    _s05_residual_def()
    _s06_residual_visual()
    _s07_tot_pair()
    _s08_cut_def()
    _s09_mfmc_hero()
    _s10_proof_ladder()
    _s11_cut_extract()
    _s12_part1_recap()
