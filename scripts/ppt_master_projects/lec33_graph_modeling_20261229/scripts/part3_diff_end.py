"""Lecture 33 Part 3: Difference Constraints / P5960 & Wrap-up (Slides 34-53)."""

from __future__ import annotations

import common as M
import cinnamo_svg as C


def build_part3() -> None:
    # ------------------------------------------------------------------ 34 P5960 Intro
    s = M.base_content(34, "04 · 差分约束系统", "母题三：洛谷 P5960《差分约束模板》题意")
    with s.group("p5960-desc", bounds=C.Rect(64, 154, 650, 412)) as g:
        C.add_card_in(g, 64, 154, 650, 412, tone="white", radius=16, accent_top="#10B981")
        C.add_badge_title_row_in(g, 90, 174, 598, "题", "不等式组求解问题", tone="mint", r=18, title_size=23)
        C.add_bullets_in(g, 90, 232, 598, [
            "有 `n` 个未知数 `x_{1}, x_{2}, ..., x_{n}`",
            "给出 `m` 条**二元差值不等式**：**`x_{c1} - x_{c2} <= y`**",
            "若存在一组整数解，输出**任意一组**满足条件的解",
            "若不等式相互矛盾无解，输出 **`NO`**",
        ], size=19.5, bullet_color="#10B981", space_after=14)
        C.add_callout_in(g, 90, 478, 598, 64, "惊奇视角：题面**一个“图”字都没提**，\n却能 100% 等价转化成**单源最短路 + 判负环**！", tone="mint", size=17.5)

    with s.group("p5960-spec", bounds=C.Rect(738, 154, 478, 412)) as g:
        C.add_card_in(g, 738, 154, 478, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 764, 174, 426, "表", "数据规模与样例", tone="sky", r=18, title_size=23)
        C.add_table_in(
            g, 764, 232, 426, 178,
            ["参数", "范围"],
            [
                ["未知数个数 `n`", "`1 <= n <= 5000`"],
                ["不等式条数 `m`", "`1 <= m <= 5000`"],
                ["常数上界 `|y|`", "`<= 10^{4}`（**可为负!**）"],
                ["样例 `n=3, m=3`", "一组可行解：`0 -2 0`"],
            ],
            [188, 238], header_size=18.0, cell_size=17.0, aligns=["center", "center"],
            row_tones=[None, None, "pink", "mint"],
        )
        C.add_callout_in(g, 764, 434, 426, 108, "样例 3 条不等式：\n`x_{1} - x_{2} <= 3`  ·  `x_{2} - x_{3} <= -2`\n`x_{1} - x_{3} <= 1`", tone="sky", size=17.0)
    C.add_callout(s, "p5960-tip", 64, 592, 1152, 58, "高能预警：因为 `y` 可以是**负数**，差分约束**绝对不能用 Dijkstra**，主力工具是 **SPFA / Bellman-Ford**！", tone="pink", size=18.5)
    M.save_slide(s, 34, "p5960_intro")

    # ------------------------------------------------------------------ 35 Triangle Inequality Mapping
    s = M.base_content(35, "04 · 差分约束系统", "核心映射：三角形不等式与有向边的严密对应")
    with s.group("map-card", bounds=C.Rect(64, 150, 1152, 300)) as g:
        C.add_card_in(g, 64, 150, 1152, 300, tone="white", radius=16, accent_top="#10B981")
        # Left box: inequality
        C.add_flow_node_in(g, 98, 200, 310, 110, "不等式：x_{v} - x_{u} <= w", subtitle="移项：x_{v} <= x_{u} + w", tone="sky", id="m-ineq", title_size=19.5, sub_size=17.5)
        # Middle box: triangle inequality
        C.add_flow_node_in(g, 480, 200, 320, 110, "最短路松弛收敛条件", subtitle="dis[v] <= dis[u] + w", tone="mint", id="m-tri", title_size=19.5, sub_size=17.5)
        g.connect("m-ineq", "m-tri", style="straight", stroke="#10B981", stroke_width=2.8, marker_end="arrow")
        # Right: exact directed edge diagram u -> v (w)
        C.add_card_in(g, 858, 192, 324, 126, tone="amber", radius=14, border_w=1.4)
        g.text(1020, 204, 280, spans=C.parse_spans("连边方向（务必看清!）", size=17.0, color="#B45309", bold=True), size=17.0, align="center", valign="middle", box_h=24, leading=1.0)
        M.rim_line(g, 922, 272, 26, 1118, 272, 26, color="#10B981", width=3.0)
        M.pill_in(g, 1020, 246, "w", w=42, h=26, tone="white", border="#10B981", text_color="#047857", size=16.5)
        C.add_graph_node_in(g, 922, 272, 26, "u", tone="white", size=20)
        C.add_graph_node_in(g, 1118, 272, 26, "v", tone="mint", size=20)
        M.rim_line(g, 802, 255, 0, 856, 255, 0, color="#F59E0B", width=2.8)

        # Bottom golden formula strip
        C.add_callout_in(g, 98, 344, 1084, 82, "记忆铁律：**谁在减号后面（减数 `u`），箭头就从谁出发！**\n读入题目 `c1 c2 y`（代表 `x_{c1} - x_{c2} <= y`） →  必须写 **`add(c2, c1, y);`**（从 `c2` 指向 `c1`）！", tone="mint", size=18.5)

    with s.group("map-l", bounds=C.Rect(64, 474, 564, 174)) as g:
        C.add_card_in(g, 64, 474, 564, 174, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 490, 516, "√", "为何收敛后一定合法？", tone="sky", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 538, 516, "最短路结束时没有任何边能再松弛，\n即每条边 `(u, v, w)` 都有 `dis[v] <= dis[u] + w`，\n令 `x_{i} = dis[i]` 自动同时满足**所有 `m` 条不等式**！", size=17.5, color=C.TEXT_SUB, leading=1.4)
    with s.group("map-r", bounds=C.Rect(652, 474, 564, 174)) as g:
        C.add_card_in(g, 652, 474, 564, 174, tone="white", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 676, 490, 516, "×", "为什么出现负环就无解？", tone="pink", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 538, 516, "沿环将所有不等式相加，左侧 `x_{i}` 全部**抵消为 0**，\n右侧是负环权和 `< 0`，得到矛盾式 **`0 < 0`（无解!）**", size=17.5, color=C.TEXT_SUB, leading=1.4)
    M.save_slide(s, 35, "p5960_mapping")

    # ------------------------------------------------------------------ 36 Standardizing Inequalities
    s = M.base_content(36, "04 · 差分约束系统", "翻译词典：把各种约束全部改写为标准型 <=")
    with s.group("std-tbl", bounds=C.Rect(64, 152, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 344,
            ["题面原始描述", "等价标准不等式 (`x_{v} - x_{u} <= w`)", "有向连边操作"],
            [
                ["`a` 比 `b` 最多多 `w`", "`x_{a} - x_{b} <= w`", "`add(b, a, w)`"],
                ["`a` 比 `b` 至少多 `w`", "`x_{b} - x_{a} <= -w`（两边乘 `-1`）", "`add(a, b, -w)`"],
                ["`a` 与 `b` 恰好差 `w`", "`x_{a}-x_{b} <= w` 且 `x_{b}-x_{a} <= -w`", "连双向：`add(b,a,w)` + `add(a,b,-w)`"],
                ["整数严格小于 `x_{a} < x_{b}`", "`x_{a} - x_{b} <= -1`", "`add(b, a, -1)`"],
                ["`x_{a}` 固定不超过常数 `c`", "`x_{a} - x_{0} <= c`（设 `x_{0}=0`）", "`add(0, a, c)`"],
            ],
            [316, 456, 380],
            header_size=19.0, cell_size=17.0, aligns=["center", "center", "center"],
            row_tones=[None, "sky", "violet", "amber", "mint"],
        )
    C.add_callout(s, "std-tip", 64, 524, 1152, 114, "实战技巧：遇到整数题的严格不等式 **`<`** 或 **`>`**，务必加/减 `1` 转为非严格不等式 **`<=`** 或 **`>=`**。\n遇到等式 **`x_{a} - x_{b} = w`**，拆成两条相反方向、相反权值的边！", tone="sky", size=19.0)
    M.save_slide(s, 36, "p5960_standardize")

    # ------------------------------------------------------------------ 37 Dual Comparison (Max vs Min)
    s = M.base_content(37, "04 · 差分约束系统", "双向对偶：最短路求最大解 vs 最长路求最小解")
    with s.group("dual-tbl", bounds=C.Rect(64, 152, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 344,
            ["核心维度", "最短路方案（求**最大解**）", "最长路方案（求**最小解**）"],
            [
                ["统一不等式形态", "`x_{v} - x_{u} <= w`（即 `x_{v} <= x_{u} + w`）", "`x_{v} - x_{u} >= w`（即 `x_{v} >= x_{u} + w`）"],
                ["有向边连法", "`u → v`，边权 **`w`**", "`u → v`，边权 **`w`**"],
                ["SPFA 松弛条件", "`if (dis[u] + w < dis[v])`", "`if (dis[u] + w > dis[v])`"],
                ["初始化 `dis`", "`dis[s] = 0`，其余 **`+INF`**", "`dis[s] = 0`，其余 **`-INF`**"],
                ["无解判定条件", "存在**负环**", "存在**正环**"],
            ],
            [248, 452, 452],
            header_size=19.0, cell_size=17.5, aligns=["center", "center", "center"],
            row_tones=[None, "sky", "mint", None, "pink"],
        )
    C.add_callout(s, "dual-tip", 64, 524, 1152, 114, "为什么最短路反而给**最大解**？因为每条约束给 `x_{v}` 施加了**上界** `x_{u} + w`；\n最短路把上界压到最紧，得到的是满足全部上界时的**最大可能值**！（如糖果题求“至少几颗”常用最长路！）", tone="violet", size=19.0)
    M.save_slide(s, 37, "p5960_dual")

    # ------------------------------------------------------------------ 38 Super Source 0 Comparison
    s = M.base_content(38, "04 · 差分约束系统", "为什么必须添加超级源点 0 连向所有点？")
    # Left: WITHOUT super source (misses disconnected negative cycle!)
    with s.group("ss-bad", bounds=C.Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_badge_title_row_in(g, 88, 170, 512, "×", "错误：不加超级源点，只从 1 号点跑", tone="pink", r=17, title_size=21)
        # Component 1: isolated 1
        C.add_graph_node_in(g, 166, 336, 28, "1", tone="sky", size=20)
        g.text(166, 378, 120, spans=C.parse_spans("起点出发\n无出边", size=16.0, color=C.TEXT_SUB), size=16.0, align="center", leading=1.25)
        # Dashed separator
        g.line(266, 240, 266, 434, stroke="#CBD5E1", stroke_width=1.8, dash="6,5")
        # Component 2: hidden negative cycle 2 <-> 3
        M.rim_line(g, 356, 336, 28, 520, 336, 28, color="#E86CA0", width=2.8, curve=52)
        M.rim_line(g, 520, 336, 28, 356, 336, 28, color="#E86CA0", width=2.8, curve=52)
        M.pill_in(g, 438, 284, "-1", w=42, h=24, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
        M.pill_in(g, 438, 388, "-1", w=42, h=24, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
        C.add_graph_node_in(g, 356, 336, 28, "2", tone="pink", size=20)
        C.add_graph_node_in(g, 520, 336, 28, "3", tone="pink", size=20)
        M.pill_in(g, 438, 436, "负环和 = -2，漏检！", w=196, h=30, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
        C.add_callout_in(g, 88, 486, 512, 68, "图不连通！从 `1` 根本走不到 `{2, 3}`\n误判“有解”并输出 **`INF`** → 直接 WA！", tone="pink", size=17.0)

    # Right: WITH super source 0
    with s.group("ss-good", bounds=C.Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_badge_title_row_in(g, 680, 170, 512, "√", "正确：建超级源点 0，连 0 → i (权 0)", tone="mint", r=17, title_size=21)
        # Super source 0 at top center
        sx, sy = 936.0, 258.0
        M.rim_line(g, sx, sy, 26, 766, 368, 26, color="#8B5CF6", width=2.3, dash="5,4")
        M.rim_line(g, sx, sy, 26, 936, 368, 26, color="#8B5CF6", width=2.3, dash="5,4")
        M.rim_line(g, sx, sy, 26, 1106, 368, 26, color="#8B5CF6", width=2.3, dash="5,4", curve=-32)
        M.pill_in(g, 832, 304, "0", w=34, h=22, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        M.pill_in(g, 936, 314, "0", w=34, h=22, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        M.pill_in(g, 1054, 294, "0", w=34, h=22, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        # Negative cycle 2 <-> 3
        M.rim_line(g, 936, 368, 26, 1106, 368, 26, color="#E86CA0", width=2.5, curve=42)
        M.rim_line(g, 1106, 368, 26, 936, 368, 26, color="#E86CA0", width=2.5, curve=42)
        M.pill_in(g, 1021, 336, "-1", w=42, h=26, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
        M.pill_in(g, 1021, 404, "-1", w=42, h=26, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
        C.add_graph_node_in(g, sx, sy, 26, "0", tone="violet", size=20)
        C.add_graph_node_in(g, 766, 368, 26, "1", tone="sky", size=20)
        C.add_graph_node_in(g, 936, 368, 26, "2", tone="pink", size=20)
        C.add_graph_node_in(g, 1106, 368, 26, "3", tone="pink", size=20)
        M.pill_in(g, 936, 444, "全图所有点 100% 可达！", w=220, h=30, tone="mint", border="#10B981", text_color="#047857", size=16)
        C.add_callout_in(g, 680, 486, 512, 68, "附加约束 `x_{i} - x_{0} <= 0` 等价于 **`x_{i} <= 0`**，\n不破坏解的存在性，且秒抓隐藏负环！", tone="mint", size=17.0)

    C.add_callout(s, "ss-tip", 64, 594, 1152, 54, "别忘了：**加入 `0` 号点后，全图总点数变成 `n + 1`！** 后面判负环必须写 `>= n + 1`！", tone="amber", size=19.0)
    M.save_slide(s, 38, "p5960_super_source")

    # ------------------------------------------------------------------ 39 P5960 Sample Graph
    s = M.base_content(39, "04 · 差分约束系统", "样例手推 (1/2)：P5960 约束图与松弛结果")
    with s.group("s39-g", bounds=C.Rect(64, 148, 668, 434)) as g:
        C.add_card_in(g, 64, 148, 668, 434, tone="white", radius=16, accent_top="#10B981")
        g.text(90, 166, 616, spans=C.parse_spans("约束：`x_{1}-x_{2}<=3`, `x_{2}-x_{3}<=-2`, `x_{1}-x_{3}<=1`", size=17.5, color=C.TEXT_SUB, bold=True), size=17.5, leading=1.0)
        # Coordinates: super source 0 top-left, 1 top-right, 2 bottom-mid, 3 bottom-left
        p0 = (210.0, 270.0)
        p1 = (570.0, 270.0)
        p2 = (570.0, 470.0)
        p3 = (210.0, 470.0)
        nr = 32.0
        # Super source edges 0 -> 1, 2, 3 (weight 0, dashed violet)
        M.rim_line(g, p0[0], p0[1], nr, p1[0], p1[1], nr, color="#8B5CF6", width=2.2, dash="6,4")
        M.pill_in(g, 390, 248, "0", w=40, h=26, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        M.rim_line(g, p0[0], p0[1], nr, p2[0], p2[1], nr, color="#8B5CF6", width=1.9, dash="6,4", curve=-32)
        M.pill_in(g, 355, 342, "0", w=40, h=26, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        M.rim_line(g, p0[0], p0[1], nr, p3[0], p3[1], nr, color="#8B5CF6", width=2.2, dash="6,4")
        M.pill_in(g, 184, 370, "0", w=40, h=26, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        # Constraint edges:
        # 2 -> 1 (w=3)
        M.rim_line(g, p2[0], p2[1], nr, p1[0], p1[1], nr, color="#2563EB", width=2.8)
        M.pill_in(g, 608, 370, "3", w=38, h=24, tone="sky", border="#2563EB", text_color="#2563EB", size=16)
        # 3 -> 2 (w=-2) — the tightening negative edge!
        M.rim_line(g, p3[0], p3[1], nr, p2[0], p2[1], nr, color="#E86CA0", width=3.2)
        M.pill_in(g, 390, 496, "-2 (关键松弛!)", w=132, h=26, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
        # 3 -> 1 (w=1)
        M.rim_line(g, p3[0], p3[1], nr, p1[0], p1[1], nr, color="#10B981", width=2.6, curve=-32)
        M.pill_in(g, 428, 392, "1", w=38, h=24, tone="mint", border="#10B981", text_color="#047857", size=16)
        # Nodes
        C.add_graph_node_in(g, p0[0], p0[1], nr, "0", tone="violet", size=22)
        C.add_graph_node_in(g, p1[0], p1[1], nr, "1", tone="sky", size=22)
        C.add_graph_node_in(g, p2[0], p2[1], nr, "2", tone="pink", size=22)
        C.add_graph_node_in(g, p3[0], p3[1], nr, "3", tone="mint", size=22)
        # Final dis tags
        M.pill_in(g, p0[0], p0[1] - 48, "dis=0", w=74, h=24, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        M.pill_in(g, p1[0], p1[1] - 48, "dis=0", w=74, h=24, tone="sky", border="#2563EB", text_color="#2563EB", size=16)
        M.pill_in(g, p2[0], p2[1] + 50, "dis=-2", w=80, h=24, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)
        M.pill_in(g, p3[0], p3[1] + 50, "dis=0", w=74, h=24, tone="mint", border="#10B981", text_color="#047857", size=16)

    with s.group("s39-r", bounds=C.Rect(756, 148, 460, 434)) as g:
        C.add_card_in(g, 756, 148, 460, 434, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 780, 168, 412, "推", "SPFA 队列松弛过程", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 780, 222, 412, 236,
            ["出队", "松弛动作", "`dis[1..3]`"],
            [
                ["`0`", "三条 `0` 权边齐更新", "`[0, 0, 0]`"],
                ["`1`", "无出边", "`[0, 0, 0]`"],
                ["`2`", "`2→1`: `0+3 >= 0` 不改", "`[0, 0, 0]`"],
                ["`3`", "`3→2`: `0+(-2) < 0`！", "`[0, -2, 0]`"],
                ["`2`", "`2→1`: `-2+3 >= 0` 结束", "`[0, -2, 0]`"],
            ],
            [72, 212, 128], header_size=17.5, cell_size=16.0, aligns=["center", "center", "center"],
            row_tones=[None, None, None, "pink", "mint"],
        )
        C.add_callout_in(g, 780, 480, 412, 78, "最大 `cnt` 仅 `2 < n + 1 = 4`\n无负环！输出：**`0 -2 0`**", tone="mint", size=17.5)

    C.add_callout(s, "s39-tip", 64, 600, 1152, 52, "看准方向：题面 `1 2 3` 含义是 `x_{1} - x_{2} <= 3`，对应图上边 **`2 → 1 (3)`**（反向画边直接全错！）", tone="amber", size=18.0)
    M.save_slide(s, 39, "p5960_sample_graph")

    # ------------------------------------------------------------------ 40 Verification & Shift Invariance
    s = M.base_content(40, "04 · 差分约束系统", "样例手推 (2/2)：逐条回代验算与解的平移性")
    with s.group("s40-tbl", bounds=C.Rect(64, 152, 1152, 260)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 260,
            ["原始约束", "代入 `x = (0, -2, 0)`", "结果检验", "整体 `+5` 得 `(5, 3, 5)`"],
            [
                ["`x_{1} - x_{2} <= 3`", "`0 - (-2) = 2`", "`2 <= 3`  √ 满足", "`5 - 3 = 2 <= 3`  √"],
                ["`x_{2} - x_{3} <= -2`", "`-2 - 0 = -2`", "`-2 <= -2`  √ 满足", "`3 - 5 = -2 <= -2`  √"],
                ["`x_{1} - x_{3} <= 1`", "`0 - 0 = 0`", "`0 <= 1`  √ 满足", "`5 - 5 = 0 <= 1`  √"],
            ],
            [276, 308, 268, 300],
            header_size=19.0, cell_size=17.5, aligns=["center", "center", "center", "center"],
            row_tones=[None, "mint", None],
        )
    with s.group("s40-l", bounds=C.Rect(64, 438, 564, 140)) as g:
        C.add_card_in(g, 64, 438, 564, 140, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 88, 454, 516, "理", "平移不变性定理", tone="violet", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 502, 516, "因为每个式子都是**两数之差** `x_{v} - x_{u}`，\n把整组解同时加上任意常数 `c`，差值分毫不变！", size=18.0, color=C.TEXT, leading=1.4)
    with s.group("s40-r", bounds=C.Rect(652, 438, 564, 140)) as g:
        C.add_card_in(g, 652, 438, 564, 140, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 676, 454, 516, "!", "为什么答案里常见负数？", tone="sky", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 502, 516, "因为超级源点连 `0 → i (0)` 强制了 `dis[i] <= 0`；\n若题目要求正整数解，全体加上 `1 - min(dis)` 即可！", size=18.0, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s40-tip", 64, 598, 1152, 54, "这也是洛谷 P5960 使用 **Special Judge** 的原因：任意一组满足全部不等式的整数解均判 AC！", tone="mint", size=18.5)
    M.save_slide(s, 40, "p5960_verify")

    # ------------------------------------------------------------------ 41 Pigeonhole & cnt >= n + 1
    s = M.base_content(41, "04 · 差分约束系统", "负环判定原理：为什么必须判断 cnt[v] >= n + 1？")
    with s.group("ph-top", bounds=C.Rect(64, 150, 1152, 260)) as g:
        C.add_card_in(g, 64, 150, 1152, 260, tone="white", radius=16, accent_top="#E86CA0")
        g.text(90, 168, 1080, spans=C.parse_spans("加入超级源点 `0` 后，图里共有 **`V = n + 1`** 个顶点：`{0, 1, 2, ..., n}`！", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Visual chain of n+1 nodes -> n edges
        labels = ["0", "v_{1}", "v_{2}", "...", "v_{n-1}", "v_{n}"]
        cxs = [150.0, 322.0, 494.0, 666.0, 838.0, 1010.0]
        for i in range(5):
            if i == 2 or i == 3:
                M.rim_line(g, cxs[i], 280, 28, cxs[i + 1], 280, 28, color="#94A3B8", width=2.4, dash="5,4")
            else:
                M.rim_line(g, cxs[i], 280, 28, cxs[i + 1], 280, 28, color=C.PRIMARY, width=2.6)
        M.pill_in(g, 236, 250, "边 1", w=54, h=26, tone="sky", border=C.PRIMARY, text_color="#2563EB", size=16)
        M.pill_in(g, 408, 250, "边 2", w=54, h=26, tone="sky", border=C.PRIMARY, text_color="#2563EB", size=16)
        M.pill_in(g, 924, 250, "边 n", w=54, h=26, tone="sky", border=C.PRIMARY, text_color="#2563EB", size=16)
        for i, lbl in enumerate(labels):
            C.add_graph_node_in(g, cxs[i], 280, 28, lbl, tone="violet" if i == 0 else ("slate" if i == 3 else "sky"), size=18)
        # Red extra edge n+1 wrapping back -> pigeonhole!
        M.rim_line(g, 1010, 280, 28, 322, 280, 28, color="#E86CA0", width=2.8, dash="6,4", curve=-82)
        M.pill_in(g, 666, 366, "第 n + 1 条边！必重复访问某点 → 存在负环！", w=396, h=30, tone="pink", border="#E86CA0", text_color="#BE2E6B", size=16)

    with s.group("ph-l", bounds=C.Rect(64, 434, 564, 144)) as g:
        C.add_card_in(g, 64, 434, 564, 144, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 88, 450, 516, "!", "只写 `cnt[v] >= n` 会怎样？", tone="amber", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 498, 516, "如果真有一条经过 `0 → 1 → ... → n` 的**链**，\n最后一点 `cnt[n] = n` 完全合法，却被**误判成 `NO`**！", size=17.5, color=C.TEXT, leading=1.38)
    with s.group("ph-r", bounds=C.Rect(652, 434, 564, 144)) as g:
        C.add_card_in(g, 652, 434, 564, 144, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 450, 516, "√", "记住：按“总点数 `V`”判负环", tone="mint", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 498, 516, "`cnt[v] = cnt[u] + 1` 记录当前最短路边数；\n**无超级源点：`>= n`；有超级源点：`>= n + 1`！**", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "ph-tip", 64, 598, 1152, 54, "鸽巢原理一句话：简单路径最多包含 `V - 1` 条边；一旦 `>= V`，必有重复顶点且总权 `< 0`！", tone="sky", size=18.5)
    M.save_slide(s, 41, "p5960_neg_cycle")

    # ------------------------------------------------------------------ 42 Why not Dijkstra? SPFA vs BF
    s = M.base_content(42, "04 · 差分约束系统", "算法选型：为什么不能用 Dijkstra？")
    with s.group("alg-tbl", bounds=C.Rect(64, 152, 1152, 326)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 326,
            ["算法", "支持负权边？", "能判负环？", "时间复杂度", "差分约束定位"],
            [
                ["Dijkstra", "× 不支持", "× 不能", "`O((n+m) log n)`", "直接 WA！"],
                ["Bellman-Ford", "√ 支持", "√ 支持", "`O(nm)` 稳定", "稳妥保底，代码极短"],
                ["SPFA（队列优化）", "√ 支持", "√ 支持", "均摊快，最坏 `O(nm)`", "模板主力首选"],
                ["Johnson 全源（拓展）", "√ 无负环时", "√ 预处理", "`O(nm log n)`", "无负环全源场景"],
            ],
            [248, 168, 156, 256, 324],
            header_size=19.0, cell_size=17.5, aligns=["center", "center", "center", "center", "center"],
            row_tones=["pink", "sky", "mint", "slate"],
        )
    C.add_callout(s, "alg-tip", 64, 508, 1152, 128, "考场防卡提示：如果题面专门出菊花图 / 网格图卡 SPFA，\n1）改用 **`cnt[v]` 记录最短路边数**（比记录入队次数略稳）或 **`SLF` / 栈优化**（用 `stack` 代替 `queue` 判负环往往快数十倍！）；\n2）无明显卡常时，标准 `queue` 版 SPFA 足够稳过 P5960。", tone="amber", size=18.5)
    M.save_slide(s, 42, "p5960_why_spfa")

    # ------------------------------------------------------------------ 43-47 P5960 Code (5 slides, verbatim 78 lines)
    M.code_walk_slide(
        43, "p5960_code_1", "04 · P5960 代码实现", "P5960 源码 (1/5)：链式前向星数组与 init()",
        M.P5960_CODE[0:15], 1, "p5960.cpp", [2, 3, 7, 8, 13],
        "1", "mint", "容量规划检查",
        [
            "L2：`Maxn = 5000` 兼容 `0..n` 共 `n+1` 点",
            "L3：`Maxm=15000` >= `m + n`",
            "L7–L8：拆分两行避免过长，阅读清晰",
        ],
        "!", "amber", "零冲突避撞名",
        [
            "禁用 `next[]`（防撞 `std::next`）",
            "`init()` 用 `-1` 哨兵初始化 `head`",
            "严格保持函数间零空行排版规范",
        ],
        "容易爆 RE 的点：`Maxm` 忘了加上超级源点的 `n` 条边！至少开 **`m + n + 5`**！",
        "amber", size_px=17.5, line_h_px=27.0,
    )
    M.code_walk_slide(
        44, "p5960_code_2", "04 · P5960 代码实现", "P5960 源码 (2/5)：加边 add() 与 SPFA 初始化",
        M.P5960_CODE[15:31], 16, "p5960.cpp", [16, 18, 25, 29, 30],
        "1", "mint", "标准建边与初始化",
        [
            "L16–L22：经典链式前向星有向加边 `u → v`",
            "L25–L27：清零 `cnt, vis`，`dis` 置为 `INF`",
            "L29–L31：超级源点 `s = 0` 入队，`dis[0] = 0`",
        ],
        "i", "sky", "为何这里 `0x3f` 安全？",
        [
            "`n <= 5000`，`|y| <= 10^{4}`",
            "最长简单路径约 `5 × 10^{7}`",
            "远小于 `0x3f3f3f3f`（约 `1.06 × 10^{9}`）",
        ],
        "注意：若题目边权达到 `10^{9}`，则必须把 `dis` 和 `w` 换成 `typedef long long ll;`！",
        "sky", size_px=17.5, line_h_px=26.8,
    )
    M.code_walk_slide(
        45, "p5960_code_3", "04 · P5960 代码实现", "P5960 源码 (3/5)：SPFA 松弛与 n + 1 判负环",
        M.P5960_CODE[31:45], 32, "p5960.cpp", [40, 42, 43, 44, 45],
        "1", "mint", "核心松弛与负环判断",
        [
            "L40：边权可负，严格按 `<` 执行最短路松弛",
            "L43：`cnt[v] = cnt[u] + 1` 记录路径边数",
            "L44–L45：`cnt[v]>=n+1` 立判负环",
        ],
        "!", "pink", "绝对不能漏掉的 L36",
        [
            "出队后必须写 `vis[u] = false;`！",
            "SPFA 的 `vis` 表示“**当前是否在队列中**”",
            "与 Dijkstra 的“永久锁定”含义相反",
        ],
        "对比牢记：Dijkstra 里 `vis[u]` 设 `true` 后永不改回；SPFA 里 `vis[u]` 出队立刻改回 `false`！",
        "pink", size_px=16.8, line_h_px=23.5,
    )
    M.code_walk_slide(
        46, "p5960_code_4", "04 · P5960 代码实现", "P5960 源码 (4/5)：SPFA 结尾与加边主函数",
        M.P5960_CODE[45:61], 46, "p5960.cpp", [54, 56, 61],
        "1", "mint", "核心建图方向（全讲最易错!）",
        [
            "L64：`c1 c2 y` 即 `x_{c1}-x_{c2}<=y`",
            "L66：**`add(c2, c1, y);`**（减数→被减）",
            "千万别顺手写成 `add(c1, c2, y)`！",
        ],
        "√", "sky", "返回值语义",
        [
            "`spfa(0)` 返回 `false`：存在负环，无解",
            "`spfa(0)` 返回 `true`：全部约束可满足",
            "此时 `dis[1..n]` 就是一组可行解",
        ],
        "自检一秒法：把 `add(u, v, w)` 默念成 **`dis[v] <= dis[u] + w`**，移项即 **`x_{v} - x_{u} <= w`**！",
        "mint", size_px=17.0, line_h_px=24.2,
    )
    s = M.base_content(47, "04 · P5960 代码实现", "P5960 源码 (5/5)：超级源点与结果输出")
    C.add_code_box(
        s, "p5960-c5-l", 64, 148, 564, M.P5960_CODE[61:70],
        title="p5960.cpp (L62-L70)", hl_lines=[66, 69, 70],
        size_px=17.0, line_h_px=27.0, head_h=34.0, pad_y=10.0, start_ln=62,
    )
    C.add_code_box(
        s, "p5960-c5-r", 652, 148, 564, M.P5960_CODE[70:78],
        title="p5960.cpp (L71-L78)", hl_lines=[71, 75],
        size_px=17.0, line_h_px=27.0, head_h=34.0, pad_y=10.0, start_ln=71,
    )
    with s.group("p5960-c5-notes", bounds=C.Rect(64, 466, 1152, 118)) as g:
        C.add_card_in(g, 64, 466, 564, 118, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 88, 480, 516, "L66 **`add(c2, c1, y);`**（减数 → 被减数）；\nL69–L70 超级源点 `0` 连向 `1..n`（权 `0`），`!spfa(0)` 判 `NO`。", size=17.5, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 652, 466, 564, 118, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 676, 480, 516, "实测验收：样例 `3 3` → `0 -2 0`（回代 3 式全满足）；\n负环 & 非连通负环均输出 `NO`（0 警告 0 错误）。", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "p5960-c5-tip", 64, 598, 1152, 54, "提醒：`init()` 必须在读入与加边之前调用！所有 `for` 循环结束显式 `return 0;`。", tone="sky", size=18.5)
    M.save_slide(s, 47, "p5960_code_5")

    # ------------------------------------------------------------------ 48 Diff Constraints Practice
    s = M.base_content(48, "04 · 差分约束系统", "举一反三：前缀和区间与经典实战题")
    with s.group("dc48-tbl", bounds=C.Rect(64, 152, 1152, 336)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 336,
            ["典型题型 / 洛谷题号", "关键隐藏变量", "必加隐含约束"],
            [
                ["P1993《小 K 的农场》", "各农场作物数 `x_{i}`", "标准 `>=`, `<=`, `=` 混合判有解"],
                ["P3275《糖果》", "每人糖果数 `x_{i} >= 1`", "连 `0 → i (1)` 跑**最长路**求最小总和"],
                ["P1250《种树》区间选点", "前缀和 `s_{i}`（前 `i` 坑位）", "**`0 <= s_{i} - s_{i-1} <= 1`**！"],
                ["P2294《狡猾的商人》", "账本前缀和 `s_{i}`", "区间利润 `[l,r]=c` → `s_{r}-s_{l-1}=c`"],
            ],
            [308, 344, 500],
            header_size=19.0, cell_size=17.5, aligns=["center", "center", "center"],
            row_tones=[None, "mint", "amber", "violet"],
        )
    C.add_callout(s, "dc48-tip", 64, 518, 1152, 120, "区间问题必杀技：看到“**第 `l` 到 `r` 个位置的总和至少/最多是 `c`**”，\n立刻引入前缀和 **`s_{i}`**，把区间和写成 **`s_{r} - s_{l-1}`**，再补上相邻约束 `0 <= s_{i} - s_{i-1} <= 1`！", tone="mint", size=19.0)
    M.save_slide(s, 48, "p5960_practice")

    # ------------------------------------------------------------------ 49 Grand Comparison Table
    s = M.base_content(49, "05 · 总结与选型", "三大图论建模扩展：横向对比与速查表")
    with s.group("sum-tbl", bounds=C.Rect(64, 150, 1152, 360)) as g:
        C.add_table_in(
            g, 64, 150, 1152, 360,
            ["建模方法", "题面信号词", "顶点定义", "核心算法", "时间复杂度", "母题"],
            [
                ["分层图最短路", "最多 `k` 次免费/半价", "`(城市 u, 已用 j)`", "Dijkstra", "`O(km log(kn))`", "P4568"],
                ["同余最短路", "`10^{18}` 无限凑数", "`r = 0..x-1`", "Dijkstra", "`O(nx log x)`", "P3403"],
                ["差分约束系统", "`x_{v} - x_{u} <= w`", "未知数 `0..n`", "SPFA 判环", "均摊快 / `O(nm)`", "P5960"],
            ],
            [184, 240, 200, 160, 212, 156],
            header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    C.add_callout(s, "sum-tip", 64, 540, 1152, 100, "三者共同灵魂：**图不是题目给你的，而是你亲手创造的！**\n一旦把“附加状态 / 同余等价类 / 数学不等式”抽象成点与边，老朋友最短路就能爆发惊人威力。", tone="sky", size=19.5)
    M.save_slide(s, 49, "grand_comparison")

    # ------------------------------------------------------------------ 50 4-Step Decision Flowchart
    s = M.base_content(50, "05 · 总结与选型", "考场四步决策流程：拿到陌生题怎么选？")
    steps50 = [
        ("STEP 1", "识别信号", "有限特权/状态 → 分层图\n超大凑数上界 → 同余\n差值不等式组 → 差分约束", "sky"),
        ("STEP 2", "精准定义顶点", "分层图：`(u, j)` 控好维度\n同余：选**最小正数** `x`\n差分：补超级源点 **`0`**", "violet"),
        ("STEP 3", "严核边权与方向", "分层：跨层单向 `j→j+1`\n同余：`u→(u+y)%x` 权 `y`\n差分：减数→被减数", "amber"),
        ("STEP 4", "选算法查边界", "全非负 → Dijkstra\n含负权/判环 → SPFA\n查 `ull` / `n+1` / `min(0..k)`", "mint"),
    ]
    fw, gap = 264.0, 32.0
    with s.group("flow-row", bounds=C.Rect(64, 178, 1152, 316)) as g:
        for i, (st, ttl, body, tone) in enumerate(steps50):
            fx = 64.0 + i * (fw + gap)
            tn = C.TONES[tone]
            C.add_card_in(g, fx, 178, fw, 316, tone="white", radius=16, accent_top=tn["strong"])
            C.add_chip_in(g, fx + 72, 200, 120, 34, st, tone=tone, size=16.0)
            g.text(fx + fw / 2.0, 250, fw - 24, spans=C.parse_spans(ttl, size=21.5, color=C.TEXT, bold=True), size=21.5, align="center", valign="middle", box_h=34, leading=1.0)
            g.rect(fx + 22, 294, fw - 44, 2, fill=C.LINE, stroke="none")
            C.add_rich_text_in(g, fx + 20, 314, fw - 40, body, size=17.0, color=C.TEXT_SUB, leading=1.62, align="center")
            if i < 3:
                g.preset("rightArrow", fx + fw + 6, 322, 20, 28, fill=tn["strong"], stroke="none")
    C.add_callout(s, "fl-tip", 64, 534, 1152, 104, "黄金排查顺序：**建图后先手推 3–4 点小样例，再写代码！**\n80% 的 WA（边方向反 / 忘 `h--` / 少算超级源点）在手推阶段就能当场消灭！", tone="mint", size=19.5)
    M.save_slide(s, 50, "decision_flow")

    # ------------------------------------------------------------------ 51 Pitfall Cards (1/2)
    s = M.base_content(51, "05 · 避坑清单", "高频避坑卡 (1/2)：分层图与同余最短路")
    with s.group("pf-1", bounds=C.Rect(64, 152, 1152, 232)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 232, "1", "分层图只输出 dis[t][k]，漏掉更少次数的最优解",
            [
                ("触发原因", "s 到 t 最短路径\n边数可能小于 k\n或未用完免费券", "slate"),
                ("错误写法", "`cout << dis[t][k];`\n边数 < k 时直接\n输出 INF 惨遭 WA", "pink"),
                ("正确写法", "枚举 `j = 0..k`\n对 `dis[t][j]`\n取全局最小值 `min`", "mint"),
                ("自检口诀", "“最多 k 次”取 min\n“恰好 k 次”取 k\n写前再看一遍题面", "amber"),
            ], badge_tone="pink",
        )
    with s.group("pf-2", bounds=C.Rect(64, 412, 1152, 232)) as g:
        C.add_pitfall_row_in(
            g, 64, 412, 1152, 232, "2", "同余最短路选错模数 / 忘 h-- / memset(0x3f) 小于 h",
            [
                ("触发原因", "1 楼出发但偏移从 0\n且 `h <= 2^{63}-1`\n大于 `0x3f..3f`", "slate"),
                ("错误写法", "直接用最大数建图\n不写 `h--` 多算 1\n`memset(0x3f)` 误判", "pink"),
                ("正确写法", "`x` 取最小正数\n先执行 `h--`\n用 `ull` + `~0ULL`", "mint"),
                ("自检口诀", "先换最小再建边\n1 楼出发减一次\n超 `10^{18}` 必用 `~0ULL`", "amber"),
            ], badge_tone="amber",
        )
    M.save_slide(s, 51, "pitfalls_1")

    # ------------------------------------------------------------------ 52 Pitfall Cards (2/2)
    s = M.base_content(52, "05 · 避坑清单", "高频避坑卡 (2/2)：差分约束与 SPFA 判负环")
    with s.group("pf-3", bounds=C.Rect(64, 152, 1152, 232)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 232, "3", "差分约束边方向连反，把 x_{c1}-x_{c2}<=y 写反",
            [
                ("触发原因", "死背“按输入顺序\n从第一个连向第二”\n混淆被减数与减数", "slate"),
                ("错误写法", "看到 `c1 c2 y` 顺手\n写 `add(c1, c2, y)`\n方向全反直接 WA", "pink"),
                ("正确写法", "`x_{c1} <= x_{c2} + y`\n对照 `dis[v]<=dis[u]+w`\n写 **`add(c2, c1, y)`**", "mint"),
                ("自检口诀", "减数在后是起点\n箭头永远指被减\n样例回代验证一遍", "amber"),
            ], badge_tone="pink",
        )
    with s.group("pf-4", bounds=C.Rect(64, 412, 1152, 232)) as g:
        C.add_pitfall_row_in(
            g, 64, 412, 1152, 232, "4", "超级源点漏算第 n + 1 个点，或忘记开够边数组",
            [
                ("触发原因", "加入 0 号点后总点\n变成 `n + 1`，多加\n`n` 条 0 权有向边", "slate"),
                ("错误写法", "不加超级源点漏环\n仍写 `cnt[v] >= n`\n`Maxm` 仅开 `m+5`", "pink"),
                ("正确写法", "加 `0 → 1..n (0)`\n判 `cnt[v] >= n + 1`\n`Maxm >= m + n + 5`", "mint"),
                ("自检口诀", "加了 0 点记 `+1`\n边数至少 `m + n`\nSPFA 出队清 `vis`", "amber"),
            ], badge_tone="violet",
        )
    M.save_slide(s, 52, "pitfalls_2")

    # ------------------------------------------------------------------ 53 Summary & NOI 2025 Bridge
    s = M.base_content(53, "05 · 总结与进阶", "总结与 NOI 2025《机器人》变形思维衔接")
    with s.group("end-l", bounds=C.Rect(64, 152, 560, 344)) as g:
        C.add_card_in(g, 64, 152, 560, 344, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 174, 512, "√", "本讲三大核心收获", tone="sky", r=18, title_size=22.5)
        C.add_bullets_in(g, 88, 234, 512, [
            "**分层图最短路**：把“特权/状态”扩成层号 `(u, j)`，隐式二维 Dijkstra 又短又稳",
            "**同余最短路**：把 `10^{18}` 凑数折叠为模最小正数 `x` 的残差环，注意 `h--` 与 `~0ULL`",
            "**差分约束系统**：把不等式映射成三角形不等式，加超级源点 `0` 跑 SPFA 判 `n+1`",
        ], size=18.5, space_after=14)

    with s.group("end-r", bounds=C.Rect(656, 152, 560, 344)) as g:
        C.add_card_in(g, 656, 152, 560, 344, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_badge_title_row_in(g, 680, 174, 512, "→", "NOI 2025 与后续进阶视野", tone="violet", r=18, title_size=22.5)
        C.add_bullets_in(g, 680, 234, 512, [
            "**NOI 2025《机器人》变形思维**：状态空间不只是位置，还可以是 `(点, 当前参数/等级)` 动态切换",
            "**下一站 · 第 34 讲**：三分法、0-1 分数规划与负环判最优比率环（如 P3199《最小圈》）",
            "**长期进阶链**：分层图 / 差分约束 → Tarjan 缩点 → 2-SAT → 网络最大流与费用流",
        ], size=18.5, bullet_color="#8B5CF6", space_after=14)

    # Bottom practice checklist strip
    with s.group("end-bot", bounds=C.Rect(64, 522, 1152, 126)) as g:
        C.add_card_in(g, 64, 522, 1152, 126, tone="mint", radius=16, accent_left="#10B981")
        g.icon("tabler-outline/list-check", 92, 568, size=32, fill="#047857", stroke_width=2)
        g.text(138, 538, 520, spans=C.parse_spans("课后 AC 打卡推荐清单", size=20.0, color="#047857", bold=True), size=20.0, leading=1.0)
        chips = [("P4568 飞行路线", "white"), ("P4822 冻结", "white"), ("P3403 跳楼机", "white"), ("P2371 墨墨的等式", "white"), ("P5960 差分约束", "white"), ("P3275 糖果", "white")]
        cx = 138.0
        for label, tone in chips:
            cw = C.est_line_width(label, 16.0) + 26.0
            C.add_chip_in(g, cx, 582, cw, 38, label, tone=tone, size=16.0)
            cx += cw + 12.0
    M.save_slide(s, 53, "summary_noi2025")
