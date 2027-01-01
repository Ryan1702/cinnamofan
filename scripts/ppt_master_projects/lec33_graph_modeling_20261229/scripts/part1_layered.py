"""Lecture 33 Part 1: Cover, Roadmap, Intuition & Layered Graph (Slides 01-18)."""

from __future__ import annotations

import common as M
import cinnamo_svg as C


def build_part1() -> None:
    # ------------------------------------------------------------------ 01 Cover
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 33 讲",
        title_lines=["图论建模扩展：", "分层图、同余与差分约束"],
        subtitle_en="Layered Graph, Mod SP & Diff Constraints",
        intro="打破“点就是城市”的思维定式：\n把状态、余数、不等式全部变成图上的点与边，\n一次掌握三大省选与 NOI 高频图论建模。",
        tags=[("分层图", "sky"), ("同余最短路", "violet"), ("差分约束", "mint")],
        title_size=48.0,
    )
    pv.text(
        976, 152, 428,
        spans=C.parse_spans("三大建模：统一归约为最短路", size=20.0, color=C.TEXT, bold=True),
        size=20.0, leading=1.0, valign="middle", box_h=30, align="center",
    )
    # Mini layered graph preview (top row)
    C.add_card_in(pv, 764, 200, 424, 90, tone="sky", radius=12, border_w=1.2)
    pv.text(782, 210, 150, spans=C.parse_spans("分层图", size=17.5, color="#2563EB", bold=True), size=17.5, leading=1.0)
    pv.text(782, 240, 160, spans=C.parse_spans("位置 × 已用次数", size=16.0, color=C.TEXT_SUB), size=16.0, leading=1.0)
    # 2x2 mini dots with cross-layer dashed arrow
    M.rim_line(pv, 998, 226, 15, 1084, 226, 15, color="#4A90E2", width=2.0, arrow=False)
    M.rim_line(pv, 998, 266, 15, 1084, 266, 15, color="#4A90E2", width=2.0, arrow=False)
    M.rim_line(pv, 998, 226, 15, 1084, 266, 15, color="#E86CA0", width=2.0, dash="4,3")
    C.add_graph_node_in(pv, 998, 226, 15, "u", tone="white", size=16)
    C.add_graph_node_in(pv, 1084, 226, 15, "v", tone="white", size=16)
    C.add_graph_node_in(pv, 998, 266, 15, "u'", tone="pink", size=16)
    C.add_graph_node_in(pv, 1084, 266, 15, "v'", tone="pink", size=16)
    pv.text(1140, 229, 64, spans=C.parse_spans("w=0", size=16.0, color="#BE2E6B", bold=True, latin_font=C.F_CODE), size=16.0, align="center", valign="middle", box_h=28, leading=1.0)

    # Mini congruence ring preview (mid row)
    C.add_card_in(pv, 764, 306, 424, 90, tone="violet", radius=12, border_w=1.2)
    pv.text(782, 316, 150, spans=C.parse_spans("同余最短路", size=17.5, color="#6D28D9", bold=True), size=17.5, leading=1.0)
    pv.text(782, 346, 175, spans=C.parse_spans("mod x 残差环", size=16.0, color=C.TEXT_SUB), size=16.0, leading=1.0)
    pts = [(1035, 326), (1085, 351), (1035, 376), (985, 351)]
    for i in range(4):
        p1, p2 = pts[i], pts[(i + 1) % 4]
        M.rim_line(pv, p1[0], p1[1], 13, p2[0], p2[1], 13, color="#8B5CF6", width=1.9, curve=-8)
    for i, (px, py) in enumerate(pts):
        C.add_graph_node_in(pv, px, py, 13, str(i), tone="white" if i else "violet", size=16)
    pv.text(1144, 336, 72, spans=C.parse_spans("+y,+z", size=16.0, color="#6D28D9", bold=True, latin_font=C.F_CODE), size=16.0, align="center", valign="middle", box_h=28, leading=1.0)

    # Mini diff constraint preview (bot row)
    C.add_card_in(pv, 764, 412, 424, 90, tone="mint", radius=12, border_w=1.2)
    pv.text(782, 422, 150, spans=C.parse_spans("差分约束", size=17.5, color="#047857", bold=True), size=17.5, leading=1.0)
    pv.text(782, 452, 185, spans=C.parse_spans("x_{v} - x_{u} <= w", size=16.0, color=C.TEXT_SUB), size=16.0, leading=1.0)
    M.rim_line(pv, 998, 457, 17, 1118, 457, 17, color="#10B981", width=2.3)
    C.add_graph_node_in(pv, 998, 457, 17, "u", tone="white", size=16)
    C.add_graph_node_in(pv, 1118, 457, 17, "v", tone="mint", size=16)
    M.pill_in(pv, 1058, 434, "w", w=34, h=22, tone="white", border="#10B981", text_color="#047857", size=16)

    C.add_callout_in(
        pv, 764, 518, 424, 62,
        "P4568 · P3403 · P5960\n3 大母题 + 3 份零警告 C++17 源码",
        tone="sky", size=16.5, bold=True,
    )
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")

    # ------------------------------------------------------------------ 02 Roadmap
    s = M.base_content(2, "01 · 导学地图", "本讲路线：从“城市编号”跃迁到“广义状态图”")
    cards = [
        ("1", "sky", "破局直觉", "为什么“一个点”不够用？\n理解“位置 × 状态”拆点与三大建模桥梁。", "tabler-outline/bulb"),
        ("2", "amber", "分层图最短路", "洛谷 P4568《飞行路线》：\n用 k + 1 层副本处理“最多免费 k 条边”。", "tabler-outline/layers-linked"),
        ("3", "violet", "同余最短路", "洛谷 P3403《跳楼机》：\n把 10^{18} 凑数空间折叠到模 x 残差环上。", "tabler-outline/refresh"),
        ("4", "mint", "差分约束系统", "洛谷 P5960《差分约束模板》：\n把不等式 x_{v} - x_{u} <= w 变成有向边。", "tabler-outline/arrows-diff"),
    ]
    cw, ch, gx, gy = 564.0, 198.0, 24.0, 22.0
    for idx, (num, tone, title, desc, icon_name) in enumerate(cards):
        col, row = idx % 2, idx // 2
        cx = C.MARGIN_X + col * (cw + gx)
        cy = 152.0 + row * (ch + gy)
        with s.group(f"rm-{num}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=16, accent_left=C.TONES[tone]["strong"])
            g.icon(icon_name, cx + cw - 52, cy + 20, size=28, fill=C.TONES[tone]["strong"], stroke_width=2)
            C.add_badge_title_row_in(g, cx + 24, cy + 22, cw - 92, num, title, tone=tone, r=19, title_size=24)
            C.add_rich_text_in(g, cx + 24, cy + 84, cw - 48, desc, size=20.0, color=C.TEXT_SUB, leading=1.45)
    C.add_callout(s, "rm-tip", 64, 592, 1152, 58, "共同本质：算法代码几乎还是熟悉的 **Dijkstra / SPFA**，真正的胜负手在**怎么建图**！", tone="sky", size=19.5)
    M.save_slide(s, 2, "roadmap")

    # ------------------------------------------------------------------ 03 Intuition
    s = M.base_content(3, "01 · 破局直觉", "顶点不只是城市编号，而是“位置 × 状态”")
    with s.group("int-left", bounds=C.Rect(64, 154, 540, 412)) as g:
        C.add_card_in(g, 64, 154, 540, 412, tone="white", radius=16, accent_top="#64748B")
        C.add_badge_title_row_in(g, 90, 174, 488, "旧", "普通最短路思维", tone="slate", r=18, title_size=23)
        C.add_bullets_in(g, 90, 232, 488, [
            "每个点只存一个信息：**城市编号 `u`**",
            "状态数组是一维的：`dis[u]`",
            "假设走到 `u` 后，**未来规则完全相同**",
            "一旦出现“剩几张券 / 余数 / 约束”，直接失效",
        ], size=19.5, bullet_color="#64748B", space_after=14)
        C.add_callout_in(g, 90, 476, 488, 66, "局限：无法区分\n“花 0 张券到 `u`”与“花 3 张券到 `u`”", tone="pink", size=17.5)

    # Center arrow bridge
    with s.group("int-mid", bounds=C.Rect(610, 326, 60, 68)) as g:
        g.preset("rightArrow", 614, 336, 52, 48, fill=C.PRIMARY, stroke="none")

    with s.group("int-right", bounds=C.Rect(676, 154, 540, 412)) as g:
        C.add_card_in(g, 676, 154, 540, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 702, 174, 488, "新", "图论扩展建模思维", tone="sky", r=18, title_size=23)
        C.add_bullets_in(g, 702, 232, 488, [
            "顶点是二元组：**`(位置, 状态)`**",
            "只要求满足**无后效性**即可套最短路",
            "数值太大？**按同余类合并**成 `mod x` 点",
            "没有显式道路？**从不等式反推出有向边**",
        ], size=19.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_callout_in(g, 702, 476, 488, 66, "升级：一个图论算法\n就能解决看似与图无关的优化与判定问题", tone="mint", size=17.5)

    C.add_callout(s, "int-bot", 64, 592, 1152, 58, "记住这句话：**能用最短路解决的前提，是把决策历史压缩进“顶点定义”里。**", tone="sky", size=19.5)
    M.save_slide(s, 3, "intuition")

    # ------------------------------------------------------------------ 04 3-Bridge Overview
    s = M.base_content(4, "01 · 全局桥梁", "三大建模桥梁：从题面信号直达图模型")
    bridges = [
        ("分层图最短路", "sky", "题目信号", "有 k 次免费 / 半价 / 特权\n或有限步状态切换", "建图翻译", "拆出 k + 1 层副本\n跨层边权设为特权代价", "核心算法", "Dijkstra · O(km log(kn))"),
        ("同余最短路", "violet", "题目信号", "h 高达 10^{18}，问用\n若干正数能凑出多少值", "建图翻译", "选最小正数 x 作模数\n建 0..x-1 残差转移图", "核心算法", "Dijkstra · O(nx log x)"),
        ("差分约束系统", "mint", "题目信号", "给出 m 条形如\nx_{v} - x_{u} <= w 的不等式", "建图翻译", "视作 dis[v] <= dis[u] + w\n连 u → v 边 + 超级源点 0", "核心算法", "SPFA · 判负环 cnt >= n+1"),
    ]
    row_y = 152.0
    row_h = 136.0
    gap_y = 18.0
    for bi, (name, tone, l1, t1, l2, t2, l3, t3) in enumerate(bridges):
        y = row_y + bi * (row_h + gap_y)
        tn = C.TONES[tone]
        with s.group(f"bridge-{bi}", bounds=C.Rect(64, y, 1152, row_h)) as g:
            C.add_card_in(g, 64, y, 1152, row_h, tone="white", radius=16, accent_left=tn["strong"])
            C.add_chip_in(g, 90, y + 48, 174, 40, name, tone=tone, size=18.0)
            C.add_flow_node_in(g, 294, y + 22, 260, 92, l1, subtitle=t1, tone="slate", id=f"b{bi}-1", title_size=16.5, sub_size=16.0)
            C.add_flow_node_in(g, 608, y + 22, 276, 92, l2, subtitle=t2, tone=tone, id=f"b{bi}-2", title_size=16.5, sub_size=16.0)
            C.add_flow_node_in(g, 938, y + 22, 254, 92, l3, subtitle=t3, tone="white", id=f"b{bi}-3", title_size=16.5, sub_size=16.0)
            g.connect(f"b{bi}-1", f"b{bi}-2", style="straight", stroke=tn["strong"], stroke_width=2.6, marker_end="arrow")
            g.connect(f"b{bi}-2", f"b{bi}-3", style="straight", stroke=tn["strong"], stroke_width=2.6, marker_end="arrow")
    C.add_callout(s, "br-tip", 64, 604, 1152, 52, "接下来按 **“直观破局 → 矢量建图 → 样例手推 → 完整 C++17 代码”** 逐一击破！", tone="amber", size=19.0)
    M.save_slide(s, 4, "three_bridges")

    # ------------------------------------------------------------------ 05 P4568 Intro
    s = M.base_content(5, "02 · 分层图最短路", "母题一：洛谷 P4568《飞行路线》题意分析")
    with s.group("p4568-desc", bounds=C.Rect(64, 154, 660, 412)) as g:
        C.add_card_in(g, 64, 154, 660, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 90, 174, 608, "题", "核心题目要求", tone="sky", r=18, title_size=23)
        C.add_bullets_in(g, 90, 232, 608, [
            "共有 `n` 座城市（**编号 `0` 到 `n - 1`**），`m` 条**无向**航线",
            "每条航线连接 `u, v`，机票价格为非负整数 `w`",
            "手头有 **`k` 次免费乘机机会**（单条航线价格变 `0`）",
            "求从起点 `s` 到终点 `t` 的**最小总花费**",
        ], size=19.5, space_after=14)
        C.add_callout_in(g, 90, 478, 608, 64, "关键特征：没有要求必须用完 `k` 次免费机会！\n只要“**不超过 `k` 次**”均合法。", tone="amber", size=18.0)

    with s.group("p4568-spec", bounds=C.Rect(748, 154, 468, 412)) as g:
        C.add_card_in(g, 748, 154, 468, 412, tone="white", radius=16, accent_top="#10B981")
        C.add_badge_title_row_in(g, 774, 174, 416, "表", "数据规模与样例", tone="mint", r=18, title_size=23)
        C.add_table_in(
            g, 774, 232, 416, 178,
            ["参数", "范围"],
            [
                ["城市数 `n`", "`2 <= n <= 10^{4}`"],
                ["航线数 `m`", "`1 <= m <= 5 × 10^{4}`"],
                ["免费次数 `k`", "`0 <= k <= 10`"],
                ["单程票价 `w`", "`0 <= w <= 10^{3}`"],
            ],
            [176, 240], header_size=18.0, cell_size=17.5, aligns=["center", "center"],
        )
        C.add_callout_in(g, 774, 434, 416, 108, "样例：`n=5, m=6, k=1, s=0, t=4`\n最优：`0 → 2`（免费）`→ 3 → 4`\n总花费 = **`0 + 3 + 5 = 8`**", tone="sky", size=17.5)
    C.add_callout(s, "p4568-tip", 64, 592, 1152, 58, "观察信号：`k <= 10` 非常小！把 `k` 放进状态维度，总点数 `(k + 1) × n <= 1.1 × 10^{5}` 毫无压力。", tone="sky", size=19.0)
    M.save_slide(s, 5, "p4568_intro")

    # ------------------------------------------------------------------ 06 Greedy Counterexample
    s = M.base_content(6, "02 · 分层图最短路", "为什么“选最贵边免费”的贪心会出错？")
    with s.group("ce-graph", bounds=C.Rect(64, 154, 1152, 244)) as g:
        C.add_card_in(g, 64, 154, 1152, 244, tone="white", radius=16, accent_top="#E86CA0")
        g.text(90, 172, 620, spans=C.parse_spans("反例（`k = 1`，从 `0` 到 `3`）：两条互不干扰的路线", size=20.5, color=C.TEXT, bold=True), size=20.5, leading=1.0)
        # Top path: 0 -> 1 -> 3 (10 + 1 = 11, free on 10 -> 1!)
        M.rim_line(g, 190, 276, 26, 490, 224, 26, color="#10B981", width=3.0)
        M.rim_line(g, 490, 224, 26, 790, 276, 26, color="#10B981", width=3.0)
        # Bottom path: 0 -> 2 -> 3 (8 + 8 = 16, greedy might pick 0->1->3? Make bottom 9+9=18 vs 8+2=10!)
        # Actually BETTER counterexample: path A is 0 -> 1 -> 3 (6 + 6 = 12, free -> 6)
        # Path B is 0 -> 2 -> 3 (10 + 5 = 15, free -> 5!!), wait that says pick max edge (10) works!
        # Classic counterexample to "shortest path first, then free its max edge":
        # Path A (normal shortest): 0 -> 1 -> 3 (5 + 5 = 10), free max edge -> 5!
        # Path B (looks longer!):   0 -> 2 -> 3 (100 + 1 = 101), free max edge 100 -> 1!!
        M.rim_line(g, 190, 276, 26, 490, 336, 26, color="#94A3B8", width=2.4)
        M.rim_line(g, 490, 336, 26, 790, 276, 26, color="#94A3B8", width=2.4)
        C.add_graph_node_in(g, 190, 276, 26, "0", tone="sky", size=20)
        C.add_graph_node_in(g, 490, 224, 26, "2", tone="mint", size=20)
        C.add_graph_node_in(g, 490, 336, 26, "1", tone="slate", size=20)
        C.add_graph_node_in(g, 790, 276, 26, "3", tone="sky", size=20)
        M.pill_in(g, 336, 218, "100 (免费!)", w=116, h=28, tone="mint", border="#10B981", text_color="#047857", size=16)
        M.pill_in(g, 642, 206, "1", w=46, h=28, tone="mint", border="#10B981", text_color="#047857", size=16)
        M.pill_in(g, 336, 344, "5", w=46, h=28, tone="white", border="#94A3B8", text_color="#475569", size=16)
        M.pill_in(g, 642, 344, "5", w=46, h=28, tone="white", border="#94A3B8", text_color="#475569", size=16)
        # Summary badges on right
        C.add_callout_in(g, 868, 206, 320, 72, "错误贪心（先求最短路）\n`0→1→3` 总价 10，减 5 = **5**", tone="pink", size=16.5)
        C.add_callout_in(g, 868, 294, 320, 72, "真正最优（免掉最重边）\n`0→2→3` 免 100 留 1 = **1**", tone="mint", size=16.5)

    with s.group("ce-bot-l", bounds=C.Rect(64, 422, 564, 146)) as g:
        C.add_card_in(g, 64, 422, 564, 146, tone="white", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 438, 516, "×", "为什么“先算最短路再免边”必错？", tone="pink", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 488, 516, "含高价边 `100` 的路径，在不使用特权时被直接剪掉；\n但免费券恰好能把这颗“炸弹边”归零，逆转局势。", size=18.0, color=C.TEXT_SUB, leading=1.4)

    with s.group("ce-bot-r", bounds=C.Rect(652, 422, 564, 146)) as g:
        C.add_card_in(g, 652, 422, 564, 146, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 676, 438, 516, "√", "正确思路：同时保留“用了几次”", tone="sky", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 488, 516, "不能只比 `dis[u]` 谁小，必须同时记录已用次数 `j`：\n**`(0, 0) → (2, 1)` 代价为 `0`**，不会被 `(1, 0)` 掩盖！", size=18.0, color=C.TEXT_SUB, leading=1.4)

    C.add_callout(s, "ce-tip", 64, 594, 1152, 54, "这就是分层图的诞生原因：把“免了哪条边”升级为“**当前处于第 `j` 层平行世界**”。", tone="sky", size=19.0)
    M.save_slide(s, 6, "p4568_greedy_fail")

    # ------------------------------------------------------------------ 07 Three-Layer Diagram
    s = M.base_content(7, "02 · 分层图最短路", "核心建模：拆出 k + 1 层平行世界图（k = 2 示例）")
    with s.group("layer-card", bounds=C.Rect(64, 146, 1152, 434)) as g:
        C.add_card_in(g, 64, 146, 1152, 434, tone="white", radius=16, accent_top=C.PRIMARY)
        layer_ys = [232.0, 366.0, 500.0]
        xs = [340.0, 600.0, 860.0]
        layer_tones = ["sky", "violet", "mint"]
        layer_labels = ["第 0 层：已免费 0 次", "第 1 层：已免费 1 次", "第 2 层：已免费 2 次"]
        # Z-layer 1: soft layer background bands
        for li, ly in enumerate(layer_ys):
            tn = C.TONES[layer_tones[li]]
            g.rect(86, ly - 52, 856, 102, rx=14, fill=tn["fill"], stroke=tn["border"], stroke_width=1.2)
            C.add_chip_in(g, 104, ly - 18, 186, 36, layer_labels[li], tone="white", size=16.0)
        # Z-layer 2: same-layer edges (solid, bidirectional) & cross-layer free edges (dashed pink, downward)
        # Cross-layer first so same-layer & nodes sit cleanly
        for li in range(2):
            y1, y2 = layer_ys[li], layer_ys[li + 1]
            gy_mid = (y1 + y2) / 2.0
            # 0 -> 1' (free)
            mx, my = M.rim_line(g, xs[0], y1, 24, xs[1], y2, 24, color="#E86CA0", width=2.4, dash="6,4")
            M.pill_in(g, mx - 58, gy_mid, "w=0", w=48, h=26, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
            # 1 -> 2' (free)
            mx2, my2 = M.rim_line(g, xs[1], y1, 24, xs[2], y2, 24, color="#E86CA0", width=2.4, dash="6,4")
            M.pill_in(g, mx2 + 58, gy_mid, "w=0", w=48, h=26, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
            # 1 -> 0' (reverse free example subtle dashed)
            M.rim_line(g, xs[1], y1, 24, xs[0], y2, 24, color="#F497BE", width=1.6, dash="4,4")
            M.rim_line(g, xs[2], y1, 24, xs[1], y2, 24, color="#F497BE", width=1.6, dash="4,4")
        # Same-layer edges
        for li, ly in enumerate(layer_ys):
            col = C.TONES[layer_tones[li]]["strong"]
            m1x, m1y = M.rim_line(g, xs[0], ly, 24, xs[1], ly, 24, color=col, width=2.6, arrow=False)
            M.pill_in(g, m1x, m1y - 22, "w=5", w=48, h=26, tone="white", border=col, text_color=C.TONES[layer_tones[li]]["text"], size=16)
            m2x, m2y = M.rim_line(g, xs[1], ly, 24, xs[2], ly, 24, color=col, width=2.6, arrow=False)
            M.pill_in(g, m2x, m2y - 22, "w=4", w=48, h=26, tone="white", border=col, text_color=C.TONES[layer_tones[li]]["text"], size=16)
            # Top arc 0 -- 2 (w=12), curved cleanly above middle node (1, li)
            ax, ay = M.rim_line(g, xs[0], ly, 24, xs[2], ly, 24, color=col, width=1.9, arrow=True, curve=-76)
            M.pill_in(g, ax, ay - 20, "w=12", w=54, h=26, tone="white", border=col, text_color=C.TONES[layer_tones[li]]["text"], size=16)
        # Z-layer 3: Nodes
        for li, ly in enumerate(layer_ys):
            for ni, nx in enumerate(xs):
                lbl = str(ni)
                C.add_graph_node_in(g, nx, ly, 24, lbl, tone="white", size=17)
        # Right legend box
        C.add_card_in(g, 956, 186, 194, 344, tone="white", radius=12, border_w=1.3)
        g.text(974, 200, 158, spans=C.parse_spans("图例说明", size=18.5, color=C.TEXT, bold=True), size=18.5, leading=1.0)
        g.line(974, 250, 1020, 250, stroke=C.PRIMARY, stroke_width=3.0)
        g.text(1030, 236, 114, spans=C.parse_spans("同层双向\n付费 w", size=16.0, color=C.TEXT_SUB), size=16.0, leading=1.25)
        g.line(974, 326, 1020, 326, stroke="#E86CA0", stroke_width=2.6, dash="6,4", marker_end="arrow", marker_size="med")
        g.text(1030, 312, 114, spans=C.parse_spans("跨层单向\n免费 0", size=16.0, color="#BE2E6B"), size=16.0, leading=1.25)
        C.add_rich_text_in(g, 974, 386, 158, "起点：`(s, 0)`\n终点：第 `0..k` 层\n中任意 `(t, j)`\n不可逆回到上层！", size=16.0, color=C.TEXT_SUB, leading=1.42)

    C.add_callout(s, "l7-tip", 64, 598, 1152, 54, "跨层边永远是**单向向下**（`j → j + 1`），代表免费次数只减不增；整个大图无负权，**直接跑 Dijkstra**！", tone="mint", size=18.5)
    M.save_slide(s, 7, "p4568_three_layers")

    # ------------------------------------------------------------------ 08 State & Edge Rules Table
    s = M.base_content(8, "02 · 分层图最短路", "状态定义与连边规则精确对照表")
    with s.group("rule-tbl", bounds=C.Rect(64, 154, 1152, 324)) as g:
        C.add_table_in(
            g, 64, 154, 1152, 324,
            ["建模要素", "数学表示", "建图 / 代码操作", "核心含义"],
            [
                ["顶点状态", "`(u, j)`", "`dis[u][j]`（`0 <= j <= k`）", "到城市 `u` 且已用 `j` 张券"],
                ["同层正常边", "`(u, j) - (v, j)` 权 `w`", "`dis[u][j] + w < dis[v][j]`", "付费飞过原航线，层号不变"],
                ["跨层免费边", "`(u, j) → (v, j + 1)` 权 `0`", "`dis[u][j] < dis[v][j + 1]`", "花掉 1 张券，单向降到下一层"],
                ["起点初始化", "`(s, 0)`", "`dis[s][0] = 0`", "出发时 0 张券已用，花费 0"],
                ["答案收集", "`min_{0<=j<=k} dis[t][j]`", "枚举 `j = 0..k` 取最小值", "到达 `t` 时用掉几张都合法"],
            ],
            [188, 286, 336, 342],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=[None, None, "pink", None, "mint"],
        )
    with s.group("rule-note-l", bounds=C.Rect(64, 504, 564, 146)) as g:
        C.add_card_in(g, 64, 504, 564, 146, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 88, 520, 516, "!", "为什么跨层边不能是双向的？", tone="amber", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 568, 516, "若双向，就能从 `j+1` 免费飞回 `j` 白嫖无限次！\n单向 `j → j + 1` 保证整张图最多只免 `k` 次。", size=17.5, color=C.TEXT, leading=1.38)
    with s.group("rule-note-r", bounds=C.Rect(652, 504, 564, 146)) as g:
        C.add_card_in(g, 652, 504, 564, 146, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 676, 520, 516, "i", "无向图注意两个方向都能免费", tone="sky", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 568, 516, "原边 `(u, v, w)` 既允许 `(u, j) → (v, j+1)`，\n也允许 `(v, j) → (u, j+1)`（存双向邻接表自动包含）。", size=17.5, color=C.TEXT, leading=1.38)
    M.save_slide(s, 8, "p4568_rules")

    # ------------------------------------------------------------------ 09 P4568 Sample Graph
    s = M.base_content(9, "02 · 分层图最短路", "样例手推 (1/2)：P4568 双层全图与最优路线")
    with s.group("s9-card", bounds=C.Rect(64, 146, 1152, 434)) as g:
        C.add_card_in(g, 64, 146, 1152, 434, tone="white", radius=16, accent_top="#10B981")
        g.text(90, 162, 1080, spans=C.parse_spans("样例：`n=5, m=6, k=1, s=0, t=4` | 边：`(0,1,5) (1,2,5) (2,3,5) (3,4,5) (2,3,3) (0,2,100)`", size=17.5, color=C.TEXT_SUB, bold=True), size=17.5, leading=1.0)
        xs = [250.0, 445.0, 640.0, 835.0, 1030.0]
        y0, y1 = 278.0, 476.0
        # Soft bands
        g.rect(86, y0 - 66, 1094, 134, rx=14, fill="#EBF4FF", stroke="#B9D7FA", stroke_width=1.2)
        g.rect(86, y1 - 66, 1094, 134, rx=14, fill="#ECFDF5", stroke="#A7F3D0", stroke_width=1.2)
        C.add_chip_in(g, 98, y0 - 18, 104, 36, "第 0 层", tone="sky", size=16.5)
        C.add_chip_in(g, 98, y1 - 18, 104, 36, "第 1 层", tone="mint", size=16.5)

        # Background same-layer edges (dimmed)
        for ly in (y0, y1):
            for a, b, wlbl in [(0, 1, "5"), (1, 2, "5"), (2, 3, "3/5"), (3, 4, "5")]:
                if ly == y1 and (a, b) in ((2, 3), (3, 4)):
                    continue
                mx, my = M.rim_line(g, xs[a], ly, 24, xs[b], ly, 24, color="#94A3B8", width=2.0, arrow=False)
                M.pill_in(g, mx, my - 22, wlbl, w=48 if "/" in wlbl else 36, h=26, tone="white", border="#CBD5E1", text_color="#64748B", size=16)
            # Long arc 0-2 (w=100)
            curve = 78 if ly == y0 else -78
            ax, ay = M.rim_line(g, xs[0], ly, 24, xs[2], ly, 24, color="#CBD5E1", width=1.8, arrow=True, curve=curve)
            M.pill_in(g, (ax + 54) if ly == y0 else (ax - 160), 362 if ly == y0 else 394, "100", w=46, h=26, tone="white", border="#CBD5E1", text_color="#64748B", size=16)

        # Key cross-layer non-optimal free edges (subtle)
        M.rim_line(g, xs[0], y0, 24, xs[1], y1, 24, color="#F497BE", width=1.7, dash="5,4")
        M.rim_line(g, xs[1], y0, 24, xs[2], y1, 24, color="#F497BE", width=1.7, dash="5,4")
        M.rim_line(g, xs[2], y0, 24, xs[3], y1, 24, color="#F497BE", width=1.7, dash="5,4")
        M.rim_line(g, xs[3], y0, 24, xs[4], y1, 24, color="#F497BE", width=1.7, dash="5,4")

        # OPTIMAL PATH: (0,0) --[0, free]--> (2,1) --[3]--> (3,1) --[5]--> (4,1)
        ox, oy = M.rim_line(g, xs[0], y0, 24, xs[2], y1, 24, color="#10B981", width=3.4, dash="7,4")
        M.pill_in(g, ox - 74, oy + 10, "免 100→0", w=92, h=26, tone="mint", border="#10B981", text_color="#047857", size=16)
        m23x, m23y = M.rim_line(g, xs[2], y1, 24, xs[3], y1, 24, color="#10B981", width=3.4)
        M.pill_in(g, m23x, m23y - 24, "3", w=36, h=26, tone="mint", border="#10B981", text_color="#047857", size=16)
        m34x, m34y = M.rim_line(g, xs[3], y1, 24, xs[4], y1, 24, color="#10B981", width=3.4)
        M.pill_in(g, m34x, m34y - 24, "5", w=36, h=26, tone="mint", border="#10B981", text_color="#047857", size=16)

        # Nodes
        for i in range(5):
            t0 = "sky" if i == 0 else "white"
            t1 = "mint" if i in (2, 3, 4) else "white"
            C.add_graph_node_in(g, xs[i], y0, 24, f"{i},0", tone=t0, size=16)
            C.add_graph_node_in(g, xs[i], y1, 24, f"{i},1", tone=t1, size=16)
        # Cost tags above/below nodes
        d0 = ["0", "5", "10", "13", "18"]
        d1 = ["0", "0", "0", "3", "8"]
        for i in range(5):
            g.text(xs[i], y0 - 52, 68, spans=C.parse_spans(f"d={d0[i]}", size=16.0, color="#2563EB", bold=True, latin_font=C.F_CODE), size=16.0, align="center", valign="middle", box_h=22, leading=1.0)
            g.text(xs[i], y1 + 30, 68, spans=C.parse_spans(f"d={d1[i]}", size=16.0, color="#047857", bold=True, latin_font=C.F_CODE), size=16.0, align="center", valign="middle", box_h=22, leading=1.0)

    C.add_callout(s, "s9-tip", 64, 598, 1152, 54, "重边 `(2,3,5)` 与 `(2,3,3)` 自动被松弛筛选出 `3`；终点取 `min(dis[4][0], dis[4][1]) = min(18, 8) =` **`8`**！", tone="mint", size=18.5)
    M.save_slide(s, 9, "p4568_sample_graph")

    # ------------------------------------------------------------------ 10 P4568 Trace Table
    s = M.base_content(10, "02 · 分层图最短路", "样例手推 (2/2)：优先队列关键弹出轨迹")
    with s.group("s10-tbl", bounds=C.Rect(64, 150, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 150, 1152, 344,
            ["阶段", "弹出状态 `(u, j, d)`", "核心松弛更新", "为何关键"],
            [
                ["1", "`(0, 0, 0)`", "`(1,0)=5, (1,1)=0, (2,1)=0`", "免费直达第 1 层 `(2,1)`"],
                ["2", "`(2, 1, 0)`", "`(3,1)=3`（选重边权 3）", "已用完券，后续只能同层走"],
                ["3", "`(1, 1, 0)`", "`(0,1)=0, (2,1)` 不变", "无法比 `dis[2][1]=0` 更小"],
                ["4", "`(3, 1, 3)`", "`(4,1)=3+5=8`", "首次抵达第 1 层终点！"],
                ["5", "`(4, 1, 8)`", "全局最小终点已确定", "比 `(4,0)=18` 小 10，定案 8"],
            ],
            [92, 260, 412, 388],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=[None, "mint", None, None, "sky"],
        )
    with s.group("s10-bot", bounds=C.Rect(64, 518, 1152, 130)) as g:
        C.add_card_in(g, 64, 518, 1152, 130, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 534, 1080, "√", "Dijkstra 贪心性质依然成立！", tone="sky", r=16, title_size=21.5)
        C.add_rich_text_in(g, 88, 582, 1090, "所有边权（同层 `w >= 0`，跨层 `0`）均非负。因此每个状态 `(u, j)` **第一次从堆顶弹出时，`dis[u][j]` 必然已是全局最小值**，可以直接 `vis[u][j] = true` 锁定跳过。", size=18.5, color=C.TEXT_SUB, leading=1.35)
    M.save_slide(s, 10, "p4568_trace")

    # ------------------------------------------------------------------ 11 Explicit vs Implicit
    s = M.base_content(11, "02 · 分层图最短路", "实现对比：显式建 (k+1)n 个点 vs 隐式二维 Dijkstra")
    with s.group("cmp-tbl", bounds=C.Rect(64, 152, 1152, 324)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 324,
            ["对比维度", "显式建图（真建 `(k+1)n` 个点）", "隐式二维 `dis[u][j]`（推荐）"],
            [
                ["存边空间", "需开 `O(km)` 条边，容易忘倍增数组爆 RE", "只存原图 `O(m)` 条边，极度省内存"],
                ["编号映射", "需手写 `id = j * n + u`，下标极易错位", "直接用二元组 `(u, j)`，所见即所得"],
                ["建图代码", "外层循环 `k` 次加边 + 加 `k` 层跨层边", "原图读入一次，转移时写两个 `if`"],
                ["时间复杂度", "`O(km log(kn))`", "`O(km log(kn))`（常数更小，Cache 友好）"],
                ["适用场景", "模板套旧单源 `dij()` 不想改结构时", "考场主力：更短、更不易写错"],
            ],
            [216, 468, 468],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "center", "center"],
            row_tones=[None, None, "mint", None, "sky"],
        )
    with s.group("cmp-l", bounds=C.Rect(64, 502, 564, 148)) as g:
        C.add_card_in(g, 64, 502, 564, 148, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 518, 516, "×", "显式建图常见爆空间翻车", tone="pink", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 566, 516, "无向图 `m = 5 × 10^{4}`、`k = 10` 时，总边数达：\n`2 × 11 × m + 2 × 10 × m = 2.1 × 10^{6}` 条！", size=17.5, color=C.TEXT, leading=1.38)
    with s.group("cmp-r", bounds=C.Rect(652, 502, 564, 148)) as g:
        C.add_card_in(g, 652, 502, 564, 148, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 518, 516, "√", "隐式二维转移，清晰零负担", tone="mint", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 566, 516, "只存 `2m = 10^{5}` 条原边，状态空间 `11 × 10^{4}`\n不到 1 MB 内存，考场 3 分钟一次写对！", size=17.5, color=C.TEXT, leading=1.38)
    M.save_slide(s, 11, "p4568_explicit_vs_implicit")

    # ------------------------------------------------------------------ 12 Edge Case: min(0..k)
    s = M.base_content(12, "02 · 分层图最短路", "细节易错点：为什么答案不是 dis[t][k]？")
    with s.group("e12-top", bounds=C.Rect(64, 150, 1152, 304)) as g:
        C.add_card_in(g, 64, 150, 1152, 304, tone="white", radius=16, accent_top="#E86CA0")
        g.text(90, 168, 700, spans=C.parse_spans("极简反例：`n = 2, m = 1, k = 5, s = 0, t = 1`，唯一边 `(0, 1, 100)`", size=19.5, color=C.TEXT, bold=True), size=19.5, leading=1.0)
        # Draw 4 layers: 0, 1, ..., 5
        ly_list = [234.0, 294.0, 354.0, 414.0]
        l_names = ["j = 0", "j = 1", "j = 2..4", "j = 5"]
        l_t_vals = ["dis = 100", "dis = 0 (最优!)", "dis = INF", "dis = INF (陷阱!)"]
        l_tones = ["white", "mint", "slate", "pink"]
        M.rim_line(g, 290, 234, 20, 620, 234, 20, color="#94A3B8", width=2.2, arrow=False)
        M.rim_line(g, 290, 234, 20, 620, 294, 20, color="#10B981", width=3.0, dash="6,4")
        for li, ly in enumerate(ly_list):
            C.add_chip_in(g, 102, ly - 16, 118, 32, l_names[li], tone=l_tones[li], size=16.0)
            C.add_graph_node_in(g, 290, ly, 20, "0", tone="sky" if li == 0 else "slate", size=16)
            C.add_graph_node_in(g, 620, ly, 20, "1", tone=l_tones[li], size=16)
            C.add_chip_in(g, 710, ly - 16, 200, 32, l_t_vals[li], tone=l_tones[li], size=16.0)
            if li == 2:
                g.text(455, ly - 14, 120, spans=C.parse_spans("...", size=20.0, color="#94A3B8", bold=True, latin_font=C.F_CODE), size=20.0, align="center", valign="middle", box_h=28, leading=1.0)
        C.add_callout_in(g, 944, 244, 242, 152, "只有 1 条边！\n永远走不到第 5 层\n输出 `dis[1][5]`\n将惨遭 **`INF`** WA！", tone="pink", size=17.0)

    with s.group("e12-bot-l", bounds=C.Rect(64, 478, 564, 102)) as g:
        C.add_card_in(g, 64, 478, 564, 102, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_rich_text_in(g, 88, 496, 516, "还有一种等价技巧：在所有 `t` 之间连竖直边\n`(t, j) → (t, j + 1)` 权 `0`，此时才可取 `dis[t][k]`。", size=17.5, color=C.TEXT, leading=1.42)
    with s.group("e12-bot-r", bounds=C.Rect(652, 478, 564, 102)) as g:
        C.add_card_in(g, 652, 478, 564, 102, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 676, 496, 516, "更简洁稳妥的做法：**直接循环 `j = 0..k` 取 `min`**！\n哪怕 `s == t` 或边数 `< k`，答案也 100% 精确。", size=17.5, color=C.TEXT, leading=1.42)

    C.add_callout(s, "e12-tip", 64, 598, 1152, 54, "审题必看：题目写“**最多**使用 `k` 次” → 取 `min(0..k)`；写“**恰好**使用 `k` 次” → 才取 `dis[t][k]`！", tone="sky", size=18.5)
    M.save_slide(s, 12, "p4568_min_layers")

    # ------------------------------------------------------------------ 13-17 P4568 Code (5 slides, verbatim 71 lines)
    M.code_walk_slide(
        13, "p4568_code_1", "02 · P4568 代码实现", "P4568 源码 (1/5)：结构体与状态字段",
        M.P4568_CODE[0:12], 1, "p4568.cpp", [2, 3, 10, 12],
        "1", "sky", "关键定义解析",
        [
            "L2–L3：`Maxn = 10000`, `Maxk = 10`",
            "L6–L9：`node` 存原图邻接边 `(to, w)`",
            "L10–L12：`state` 存 `(u, used, d)` 三元组",
        ],
        "!", "amber", "风格与安全提醒",
        [
            "严格遵循 Allman、4 空格、无 lambda",
            "不用 `auto [..]`，结构体字段一目了然",
            "`Maxk + 5` 预留缓冲，防越界访问",
        ],
        "小根堆口诀：`priority_queue` 默认是大根堆，下一页 `operator <` 写 **`return d > o.d;`**！",
        "sky", size_px=17.5, line_h_px=28.0,
    )
    M.code_walk_slide(
        14, "p4568_code_2", "02 · P4568 代码实现", "P4568 源码 (2/5)：比较器与 Dijkstra 初始化",
        M.P4568_CODE[12:28], 13, "p4568.cpp", [15, 19, 20, 24, 27, 28],
        "1", "sky", "初始化逐句看",
        [
            "L18：仅开 `g[Maxn + 5]`，不存 `(k+1)` 倍边",
            "L19–L20：`dis` 与 `vis` 扩充为二维 `[u][j]`",
            "L24：赋初值约 `1.06 × 10^{9}`",
        ],
        "i", "mint", "为何 `INF` 不会溢出？",
        [
            "最多 `10^{4}` 条边 × `10^{3}` = `10^{7}`",
            "远小于 `0x3f3f3f3f`（约 `1.06 × 10^{9}`）",
            "两个 `INF` 相加约 `2.12 × 10^{9}`，未超 `int`！",
        ],
        "起点初始化：出发时在第 `0` 层，故 `dis[s][0] = 0` 并压入 `{s, 0, 0}`。",
        "mint", size_px=16.8, line_h_px=24.0,
    )
    M.code_walk_slide(
        15, "p4568_code_3", "02 · P4568 代码实现", "P4568 源码 (3/5)：出队判重与同层松弛",
        M.P4568_CODE[28:44], 29, "p4568.cpp", [34, 36, 40, 42, 43],
        "1", "sky", "同层松弛（不消耗券）",
        [
            "L34–L36：标准惰性删除，`vis[u][j]` 已确定直接跳过",
            "L39：取出原图邻居 `v` 和票价 `w`",
            "L40–L43：同层付费转移，层号保持 `j` 不变",
        ],
        "!", "amber", "易漏细节提醒",
        [
            "`vis` 必须是二维 `vis[u][j]`！",
            "写成一维 `vis[u]` 会直接漏掉更低层的解",
            "L37 显式转 `(int)`，保证 `-Wall -Wextra` 零警告",
        ],
        "同层转移永远合法：哪怕 `j == k`（免费券已耗尽），仍然可以继续在当前层付费飞行！",
        "sky", size_px=16.8, line_h_px=24.0,
    )
    M.code_walk_slide(
        16, "p4568_code_4", "02 · P4568 代码实现", "P4568 源码 (4/5)：跨层免费转移与主函数入口",
        M.P4568_CODE[44:57], 45, "p4568.cpp", [45, 47, 48, 57],
        "1", "mint", "跨层松弛（消耗 1 张券）",
        [
            "L45：**先判 `j < k`**，防越界访问",
            "L47：免费飞 `(v, j+1)`，权 `dis[u][j]`",
            "L48：压入新状态 `{v, j+1, d}`",
        ],
        "√", "sky", "两条转移的对称美",
        [
            "同层：`(u, j) → (v, j)`，权 `+w`",
            "跨层：`(u, j) → (v, j + 1)`，权 `+0`",
            "核心逻辑浓缩在这几行，极易默写！",
        ],
        "若题目改为“**机票半价**”，只需把 L45–L47 的 `dis[u][j]` 改成 `dis[u][j] + w / 2` 即可！",
        "mint", size_px=17.5, line_h_px=27.5,
    )
    M.code_walk_slide(
        17, "p4568_code_5", "02 · P4568 代码实现", "P4568 源码 (5/5)：读入建图与层最小值输出",
        M.P4568_CODE[57:71], 58, "p4568.cpp", [62, 63, 67, 68],
        "1", "sky", "主函数流程",
        [
            "L60–L61：读入每条无向航线 `(u, v, w)`",
            "L62–L63：无向航线，双向 `push_back`",
            "L66–L68：枚举 `0..k` 取 `min` 零漏解",
        ],
        "√", "mint", "实测验收结果",
        [
            "`g++-15 -std=c++17 -O2 -Werror`",
            "样例输出：`8`（0 警告 0 错误）",
            "边界：`s=t`、`k=0`、边`<k` 全通过",
        ],
        "记住：P4568 城市编号是 **`0..n-1`**，但本题没用下标 1 循环读边，直接用 `u, v` 即可无缝兼容！",
        "sky", size_px=17.0, line_h_px=26.5,
    )

    # ------------------------------------------------------------------ 18 Layered Graph Variants
    s = M.base_content(18, "02 · 分层图最短路", "举一反三：分层图四大高频变形")
    with s.group("var-tbl", bounds=C.Rect(64, 152, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 344,
            ["变形类型", "跨层转移改法", "答案取法", "典型例题"],
            [
                ["最多免费 `k` 条边", "`(u, j) → (v, j+1)` 权 `0`", "`min(dis[t][0..k])`", "P4568 飞行路线"],
                ["最多半价 `k` 条边", "`(u, j) → (v, j+1)` 权 `w / 2`", "`min(dis[t][0..k])`", "P2939 / P4822 冻结"],
                ["恰好免费 `k` 条边", "`(u, j) → (v, j+1)` 权 `0`", "仅取 `dis[t][k]`", "限步 / 恰用 k 次变形"],
                ["双状态切换（如方向）", "2 层图，切换状态加惩罚边", "`min(dis[t][0], dis[t][1])`", "P4568 拓展 / 红绿灯"],
            ],
            [228, 336, 316, 272],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=[None, "sky", "amber", "violet"],
        )
    C.add_callout(s, "var-tip", 64, 526, 1152, 112, "分层图高阶心法：凡是发现 **DP 转移有环**（无向图可以来回走），但额外状态维度很小（如 `k <= 20` 或布尔标志），\n就不要硬写 DP —— **把状态拆成层，直接上 Dijkstra！**", tone="sky", size=19.5)
    M.save_slide(s, 18, "p4568_variants")
