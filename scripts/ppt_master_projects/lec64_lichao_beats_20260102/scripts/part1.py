"""Slides 01-12 for Lecture 64 (李超线段树、势能线段树与历史值初窥)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part1() -> None:
    # 01 Cover
    s = C.new_slide(C.Path(__file__).resolve().parents[1], role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 64 讲",
        title_lines=["李超线段树、势能线段树", "与历史值初窥"],
        subtitle_en="Li Chao Segment Tree, Potential Pruning & Beats",
        intro="让线段树不再只会维护区间和：存直线/线段解无序斜率优化、用势能剪枝秒杀区间开方、初探历史最值双标记。",
        tags=[("李超线段树", "sky"), ("势能开方", "violet"), ("历史值 Beats", "mint")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        title_size=46.0,
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "核心直觉：中点胜出者留守，交点侧递归", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        ox, oy = 786.0, 418.0
        g.line(ox, oy, 1170, oy, stroke=C.TEXT_MUTED, stroke_width=1.6, marker_end="arrow", marker_size="med")
        g.line(ox, oy, ox, 198, stroke=C.TEXT_MUTED, stroke_width=1.6, marker_end="arrow", marker_size="med")
        # Two crossing lines
        g.line(802, 368, 1152, 232, stroke=C.PRIMARY, stroke_width=2.8)
        g.line(802, 252, 1152, 356, stroke=C.TONES["pink"]["strong"], stroke_width=2.6, dash="6 4")
        # Midpoint vertical line
        g.line(977, 206, 977, oy, stroke=C.TONES["mint"]["strong"], stroke_width=2.0, dash="5 4")
        C.add_graph_node_in(g, 977, 300, 14, "M", tone="mint", size=14)
        C.add_chip_in(g, 916, 434, 122, 28, "mid 胜者留守", tone="mint", size=13.5)
        C.add_chip_in(g, 796, 482, 356, 36, "两直线最多 1 个交点 -> 只进一半!", tone="sky", size=15.5)
        C.add_chip_in(g, 836, 534, 276, 34, "O(n log V) 零死角通杀 CHT", tone="violet", size=15.5)
    save_slide(s, 1, "cover")

    # 02 Roadmap
    s = make_slide(2, "01 · 学习地图", "线段树进阶三板斧：函数、势能与历史")
    cols = [
        ("1", "李超线段树", "节点存优势直线/线段，\n中点 PK 后只往交点侧递归。", "P4097 Segment\nP4655 Building Bridges", "sky"),
        ("2", "势能线段树", "区间开方/取模迅速收敛，\n维护 mx <= 1 直接剪枝！", "均摊 O(log log V)\n洛谷 P4145", "violet"),
        ("3", "历史最值 Beats", "吉司机树与双标记直觉，\n理解历史最值如何维护。", "当前值 + 历史峰值\n时间轴图解", "mint"),
    ]
    with s.group("s2-cards", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, head, desc, ex, tn) in enumerate(cols):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 158, 368, 410, tone="white", radius=18, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 222, 26, num, tone=tn, size=20)
            C.add_rich_text_in(g, cx + 24, 268, 320, head, size=23.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 24, 318, 320, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.45)
            C.add_card_in(g, cx + 32, 434, 304, 98, tone=tn, radius=12)
            C.add_rich_text_in(g, cx + 44, 456, 280, ex, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 56, "这一讲直接兑现第 62 讲的承诺：彻底解决「横坐标不单调、斜率也不单调」的斜率优化！", tone="sky", size=18.0)
    save_slide(s, 2, "roadmap")

    # 03 Why CHT fails when unsorted
    s = make_slide(3, "01 · 李超线段树", "为什么普通斜率优化在无序插入/查询时直接阵亡？")
    with s.group("s3-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "普通 CHT（单调队列 / 二分）的死穴", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "单调队列：要求 X_{j} 和 k_{i} 同时单调。",
            "凸壳二分：仍要求插入点 X_{j} 单调！",
            "一旦斜率 k 乱序插入，或只覆盖一段 [L, R]：",
            "凸壳必须上动态 set / CDQ 分治，巨难写！",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "无序线段插查  ->  CHT 无能为力", tone="pink", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "李超线段树：15 行代码的降维打击", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "支持任意顺序插入直线或有限线段 [L, R]。",
            "支持任意顺序单点查询 x 处的最大/最小值。",
            "不需要任何凸壳判断、不需要 __int128 叉积。",
            "零平衡树、零 CDQ，写起来比懒标记还短！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 740, 492, 380, 40, "插入 O(log V) / 线段 O(log^2 V)", tone="mint", size=16.5)
    C.add_callout(s, "s3-call", 64, 598, 1152, 54, "考场铁律：遇到无单调性斜率优化，放弃动态凸壳，直接 15 行李超线段树满分 AC！", tone="mint", size=18.5)
    save_slide(s, 3, "why_lichao")

    # 04 Core idea: midpoint winner + single crossing
    s = make_slide(4, "01 · 李超线段树", "李超树核心直觉：每个区间存“中点最优的那条直线”")
    with s.group("s4-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        # Left: diagram of lines crossing in left half
        g.line(108, 444, 628, 444, stroke=C.TEXT_MUTED, stroke_width=1.8)
        g.line(368, 206, 368, 450, stroke=C.TONES["mint"]["strong"], stroke_width=2.2, dash="5 4")
        C.add_rich_text_in(g, 102, 454, 40, "l", size=16.5, bold=True, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, 348, 454, 40, "mid", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, 608, 454, 40, "r", size=16.5, bold=True, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
        # Blue winner at mid (higher at mid, lower at left)
        g.line(118, 362, 618, 232, stroke=C.PRIMARY, stroke_width=3.0)
        # Pink loser at mid (higher at left, lower at mid)
        g.line(118, 242, 618, 392, stroke=C.TONES["pink"]["strong"], stroke_width=2.6, dash="6 4")
        C.add_graph_node_in(g, 368, 297, 16, "W", tone="sky", size=14)
        C.add_chip_in(g, 128, 202, 196, 30, "交点在左半 -> 仅递归左", tone="pink", size=14.0)
        C.add_chip_in(g, 410, 394, 196, 30, "右半必输 -> 直接丢弃!", tone="slate", size=14.0)
        # Right: rule card
        C.add_card_in(g, 668, 198, 520, 316, tone="sky", radius=14)
        C.add_rich_text_in(g, 696, 224, 464, "标记永久化（不需要 pushdown！）", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 696, 272, 464, [
            "每个节点 u 只保存 1 条优势直线 best[u]。",
            "新线 id 与旧线 cur 在 mid 处 PK：",
            "胜者留在 best[u]，败者只能去争可能赢的那半！",
            "两直线最多 1 个交点，绝不可能同时在左右赢。",
            "查询 x 时，取根到叶子路径上所有 best[u] 最值！",
        ], size=17.0, bullet_color=C.PRIMARY, space_after=11)
    C.add_callout(s, "s4-call", 64, 598, 1152, 54, "因为每次只递归一半区间，插入一条全局直线严格只需要 O(log V) 步！", tone="mint", size=18.5)
    save_slide(s, 4, "lichao_intuition")

    # 05 4-case comparison diagram
    s = make_slide(5, "01 · 李超线段树", "新线与旧线 PK 全情况图解（4 种位置关系）")
    cases = [
        ("1", "新线在 l, mid, r 全赢", "直接换主 best[u] = id\n旧线彻底淘汰，零递归!", "mint", (60, 120, 220, 70), (60, 160, 220, 140)),
        ("2", "新线在 l, mid, r 全输", "旧线稳坐不动\n新线直接丢弃，零递归!", "slate", (60, 160, 220, 140), (60, 120, 220, 70)),
        ("3", "mid 旧赢，左端 l 新赢", "交点在 [l, mid]\n仅递归左子树 upd(ls, id)", "sky", (60, 80, 220, 160), (60, 140, 220, 80)),
        ("4", "mid 旧赢，右端 r 新赢", "交点在 [mid+1, r]\n仅递归右子树 upd(rs, id)", "violet", (60, 160, 220, 80), (60, 80, 220, 140)),
    ]
    with s.group("s5-grid", bounds=Rect(64, 152, 1152, 424)) as g:
        for i, (num, head, desc, tn, lnew, lold) in enumerate(cases):
            col = i % 2
            row = i // 2
            cx = 64 + col * 588
            cy = 152 + row * 218
            C.add_card_in(g, cx, cy, 564, 200, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 44, cy + 44, 17, num, tone=tn, size=15)
            C.add_rich_text_in(g, cx + 76, cy + 28, 250, head, size=18.5, bold=True, color=C.TEXT, leading=1.0)
            C.add_rich_text_in(g, cx + 32, cy + 84, 240, desc, size=16.5, color=C.TEXT_SUB, leading=1.45)
            # Mini graph on right
            gx = cx + 286
            gy = cy + 20
            g.rect(gx, gy, 252, 160, rx=10, fill=C.BG, stroke=C.CARD_BORDER, stroke_width=1.2)
            g.line(gx + 126, gy + 12, gx + 126, gy + 148, stroke=C.CARD_BORDER, stroke_width=1.4, dash="4 3")
            g.line(gx + lold[0] - 32, gy + lold[1] - 28, gx + lold[2] - 32, gy + lold[3] - 28, stroke=C.TEXT_MUTED, stroke_width=2.2)
            g.line(gx + lnew[0] - 32, gy + lnew[1] - 28, gx + lnew[2] - 32, gy + lnew[3] - 28, stroke=C.TONES[tn]["strong"], stroke_width=2.8)
    C.add_callout(s, "s5-call", 64, 598, 1152, 54, "代码技巧：先比 mid，若新线赢则 swap(id, cur)，之后就只需检查 l 和 r 端点，4 种情况合二为一！", tone="sky", size=18.0)
    save_slide(s, 5, "lichao_4_cases")

    # 06 Segment decomposition tree (O(log^2 V))
    s = make_slide(6, "01 · 李超线段树", "插入有限线段 [L, R]：为什么复杂度多一个 log？")
    with s.group("s6-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 174, 1080, "把有限线段 [L, R] 劈成线段树上 O(log V) 个完整覆盖区间，每个区间分别执行 1 次 upd()：", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        C.add_flow_node_in(g, 470, 224, 340, 68, "根节点 [1, 8]", subtitle="未完全覆盖 -> 左右递归", tone="slate")
        C.add_arrow_in(g, 560, 294, 300, 346, color=C.PRIMARY, width=2.2)
        C.add_arrow_in(g, 720, 294, 980, 346, color=C.PRIMARY, width=2.2)
        C.add_flow_node_in(g, 116, 352, 340, 68, "[1, 4]（部分覆盖）", subtitle="拆出 [3, 4] -> 调 upd", tone="sky")
        C.add_flow_node_in(g, 824, 352, 340, 68, "[5, 8]（部分覆盖）", subtitle="拆出 [5, 6] -> 调 upd", tone="sky")
        C.add_card_in(g, 116, 448, 1048, 96, tone="mint", radius=14)
        C.add_formula(s, "s6-f1", r"\underbrace{O(\log V)}_{\text{线段拆成区间}} \times \underbrace{O(\log V)}_{\text{每个区间 } \mathrm{upd}} \;=\; O\!\left(\log^2 V\right)", 160, 460, 960, 72, size=22.0, color=C.TONES["mint"]["text"])
    C.add_callout(s, "s6-call", 64, 598, 1152, 54, "查询依然只需沿着根到 x 的单条链走 O(log V) 个节点取最值，非常快！", tone="mint", size=18.0)
    save_slide(s, 6, "lichao_segment_tree")

    # 07 Query correctness proof
    s = make_slide(7, "01 · 李超线段树", "为什么查询只需沿根到叶子取 max，绝不会漏掉最优线？")
    with s.group("s7-main", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "不变量证明（一句话看穿）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "任何一条能覆盖点 x 的线段 S，",
            "在拆解时一定落在某一个包含 x 的祖先节点 u。",
            "在 u 处：如果 S 留在 best[u]，查询必访问到它！",
            "如果 S 被挤走，它一定被递归下放至包含 x 的儿子！",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "S 绝不会在包含 x 的路径上凭空消失", tone="violet", size=16.0)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "与普通线段树的最大不同", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "没有 pushup！子节点结果不会合并回父节点。",
            "没有 pushdown！优势线标记永久留在节点 u。",
            "查询时必须在「沿途每个节点」都算一次 calc。",
            "写错最常见：忘记在 return 前与 ret 取 better！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 740, 492, 380, 40, "标记永久化  ·  无需 pushup/pushdown", tone="sky", size=16.0)
    C.add_callout(s, "s7-call", 64, 598, 1152, 54, "因为没有 pushdown，李超树甚至天然支持「线段树合并」和「可持久化」！", tone="sky", size=18.0)
    save_slide(s, 7, "lichao_query_proof")

    # 08 Vertical segment edge case
    s = make_slide(8, "01 · 李超线段树", "细节坑：遇到垂直线段 x0 == x1 怎么求斜率？")
    with s.group("s8-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "直接除 (x1 - x0) 直接除以 0！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, cy + 28, 504, "当 x0 == x1 时，线段是一根竖直棒，\n斜率无穷大。\n\n在横坐标 x = x0 处，它真正有意义的\n最大高度就是 max(y0, y1)！", size=18.5, color=C.TEXT, align="center", leading=1.55)
        C.add_chip_in(g, 168, 492, 352, 40, "x1 - x0 == 0  ->  NaN / inf", tone="pink", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "正确写法：特判设为水平线", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 28, 516, "if (x0 == x1)\n{\n    p[cnt].k = 0.0;\n    p[cnt].b = max(y0, y1);\n}\n\n并把该线段只插到单点区间 [x0, x0] 上！", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.5)
        C.add_chip_in(g, 740, 492, 380, 40, "完美避开除零，且最高点精确无误", tone="mint", size=16.5)
    C.add_callout(s, "s8-call", 64, 598, 1152, 54, "同样，题目要求「高度相同时输出编号最小的线段」，比较时务必加 EPS = 1e-9！", tone="amber", size=18.0)
    save_slide(s, 8, "lichao_vertical")

    # 09-12 P4097 code slides
    from common import P4097_CODE, add_code_slide
    add_code_slide(
        9, "02 · 母题一 P4097", "P4097《Segment》代码 (1/4)：直线结构与 EPS 比较", "p4097_code_1",
        P4097_CODE, "p4097.cpp", 1, 16, [5, 10, 12, 14],
        "核心数据结构",
        [
            "MODX = 39989：横坐标值域 1..39989。",
            "struct line 存斜率 k 与截距 b。",
            "best[Maxx << 2] 存该节点优势线段编号。",
        ],
        "EPS 精度设计",
        "两条浮点线段在交点处可能出现 1e-12 误差，统一用 cmp(a, b) 返回 -1 / 0 / 1。",
        "编号 0 的虚拟直线 k=0, b=0，正好对应“空位置输出 0”。", "sky",
    )
    add_code_slide(
        10, "02 · 母题一 P4097", "P4097《Segment》代码 (2/4)：加线段与垂直特判", "p4097_code_2",
        P4097_CODE, "p4097.cpp", 26, 39, [29, 32, 33, 37, 38],
        "addLine() 细节",
        [
            "x0 == x1 特判：k = 0, b = max(y0, y1)。",
            "一般情况先算斜率 k，再反推截距 b = y0 - k*x0。",
            "cnt 自增分配新线段编号。",
        ],
        "为什么先算 k 再算 b？",
        "用 y0 - k * x0 算出截距，保证线段精确经过 (x0, y0) 和 (x1, y1) 两点。",
        "1.0 * (y1 - y0) 强制提升为 double，避免整数除法截断！", "violet",
    )
    add_code_slide(
        11, "02 · 母题一 P4097", "P4097《Segment》代码 (3/4)：核心 upd() 与区间拆解", "p4097_code_3",
        P4097_CODE, "p4097.cpp", 41, 56, [44, 46, 47, 48, 52, 54],
        "李超树最精华 12 行",
        [
            "mid 处 id 更优（或相等但编号更小）则 swap。",
            "检查左端点 l：id 赢才递归左半。",
            "检查右端点 r：id 赢才递归右半。",
        ],
        "为什么不用显式写 if (l == r) return？",
        "当 l == r 时，mid == l == r，swap 后败者在 l 和 r 必定严格更劣（不会触发递归）！",
        "为了极致稳妥（防浮点误差），在整数版（如 P4655）加上 if (l == r) return; 更清晰。", "mint",
    )
    add_code_slide(
        12, "02 · 母题一 P4097", "P4097《Segment》代码 (4/4)：query() 单点查询", "p4097_code_4",
        P4097_CODE, "p4097.cpp", 69, 84, [71, 74, 77, 81, 83],
        "查询逻辑",
        [
            "better(a, b) 先比 y 值，相等取编号更小者。",
            "沿根到 x 的单条链逐层与 best[u] 取 better。",
            "样例 6 次操作输出：2, 0, 3！",
        ],
        "主函数在线解密",
        "本题强制在线：坐标 k/x 需 (val + lastAns - 1) % 39989 + 1，y 需 % 10^9 + 1。",
        "实测已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 编译及官方样例验证！", "amber",
    )
