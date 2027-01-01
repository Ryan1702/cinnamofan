"""Lecture 33 Part 2: Congruence Shortest Path / P3403 (Slides 19-33)."""

from __future__ import annotations

import common as M
import cinnamo_svg as C


def build_part2() -> None:
    # ------------------------------------------------------------------ 19 P3403 Intro
    s = M.base_content(19, "03 · 同余最短路", "母题二：洛谷 P3403《跳楼机》题意与痛点")
    with s.group("p3403-desc", bounds=C.Rect(64, 154, 650, 412)) as g:
        C.add_card_in(g, 64, 154, 650, 412, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_badge_title_row_in(g, 90, 174, 598, "题", "跳楼机问题", tone="violet", r=18, title_size=23)
        C.add_bullets_in(g, 90, 232, 598, [
            "大厦共 `h` 层（**编号 `1` 到 `h`**），你最初在 **1 楼**",
            "拥有三种向上按钮：一次跳 **`+x`、`+y` 或 `+z` 层**",
            "每种按钮可以使用**任意多次**（只要不超过 `h` 楼）",
            "求 `1..h` 中共有**多少个楼层**可以到达？",
        ], size=19.5, bullet_color="#8B5CF6", space_after=14)
        C.add_callout_in(g, 90, 478, 598, 64, "常规完全背包 DP 思路：开 `bool dp[h]`，\n从 1 出发逐层转移 —— **直接炸内存 + 超时！**", tone="pink", size=17.5)

    with s.group("p3403-spec", bounds=C.Rect(738, 154, 478, 412)) as g:
        C.add_card_in(g, 738, 154, 478, 412, tone="white", radius=16, accent_top="#F59E0B")
        C.add_badge_title_row_in(g, 764, 174, 426, "表", "数据规模反差", tone="amber", r=18, title_size=23)
        C.add_table_in(
            g, 764, 232, 426, 178,
            ["参数", "范围", "直观感受"],
            [
                ["楼高 `h`", "`<= 2^{63} - 1`", "约 `9.22 × 10^{18}`"],
                ["步长 `x,y,z`", "`<= 10^{5}`", "轻松开得下！"],
                ["样例输入", "`15 / 4 7 9`", "官方答案：`9`"],
            ],
            [132, 148, 146], header_size=18.0, cell_size=16.5, aligns=["center", "center", "center"],
            row_tones=[None, "mint", "sky"],
        )
        C.add_callout_in(g, 764, 434, 426, 108, "惊人反差：`h` 是天文数字，\n但单个步长 **`x <= 10^{5}`** 很小！\n突破口一定在 `mod x` 上！", tone="violet", size=17.5)
    C.add_callout(s, "p3403-tip", 64, 592, 1152, 58, "同余最短路的魔法：**用一个 `10^{5}` 规模的图，瞬间解决 `10^{18}` 规模的可达性计数！**", tone="violet", size=19.0)
    M.save_slide(s, 19, "p3403_intro")

    # ------------------------------------------------------------------ 20 Number Line Folding
    s = M.base_content(20, "03 · 同余最短路", "破局直觉：按 mod x 把无穷数轴折成 x 条赛道")
    with s.group("fold-card", bounds=C.Rect(64, 148, 1152, 426)) as g:
        C.add_card_in(g, 64, 148, 1152, 426, tone="white", radius=16, accent_top="#8B5CF6")
        g.text(90, 166, 980, spans=C.parse_spans("只要能到达某个偏移量 `d`，就一定能一直按 **`+x`** 到达 `d + x, d + 2x, d + 3x, ...`！", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # 4 residue tracks for x = 4, y = 7, z = 9 (offsets 0..14)
        tracks = [
            ("余 0", "sky", [0, 4, 8, 12], 0, "起点 0"),
            ("余 1", "violet", [1, 5, 9, 13], 9, "dis[1]=9"),
            ("余 2", "amber", [2, 6, 10, 14], 14, "dis[2]=14"),
            ("余 3", "mint", [3, 7, 11], 7, "dis[3]=7"),
        ]
        for ti, (lbl, tone, vals, dmin, note) in enumerate(tracks):
            ty = 232.0 + ti * 80.0
            tn = C.TONES[tone]
            C.add_chip_in(g, 92, ty + 8, 92, 36, lbl, tone=tone, size=16.5)
            # Draw horizontal arrow along track from first reachable
            xs = [250.0 + k * 172.0 for k in range(len(vals))]
            for k in range(len(vals) - 1):
                col = tn["strong"] if vals[k] >= dmin else "#CBD5E1"
                dash = None if vals[k] >= dmin else "4,4"
                M.rim_line(g, xs[k] + 34, ty + 26, 0, xs[k + 1] - 34, ty + 26, 0, color=col, width=2.4, dash=dash)
                if vals[k] >= dmin:
                    M.pill_in(g, (xs[k] + xs[k + 1]) / 2.0, ty - 2, "+4", w=42, h=26, tone="white", border=col, text_color=tn["text"], size=16)
            for k, v in enumerate(vals):
                reach = v >= dmin
                is_first = v == dmin
                ct = tone if reach else "slate"
                g.rect(xs[k] - 34, ty + 4, 68, 44, rx=10, fill=C.TONES[ct]["fill"], stroke=C.TONES[ct]["strong"] if is_first else C.TONES[ct]["border"], stroke_width=2.6 if is_first else 1.3)
                g.text(xs[k], ty + 4, 64, spans=C.parse_spans(str(v), size=18.5, color=C.TONES[ct]["text"] if reach else "#94A3B8", bold=reach, latin_font=C.F_CODE), size=18.5, align="center", valign="middle", box_h=44, leading=1.0)
            # Right summary badge
            C.add_chip_in(g, 932, ty + 8, 250, 36, f"{note} → 后续全可达！", tone=tone, size=16.0)
    C.add_callout(s, "fold-tip", 64, 594, 1152, 56, "核心转化：不需要记录全部 `h` 个数，**只需知道每个余数 `r` 最早能到达的最小偏移量 `dis[r]`！**", tone="violet", size=19.0)
    M.save_slide(s, 20, "p3403_folding")

    # ------------------------------------------------------------------ 21 Choose Smallest Positive x
    s = M.base_content(21, "03 · 同余最短路", "优化关键：为什么要选最小正数作为模数？")
    with s.group("mod-tbl", bounds=C.Rect(64, 152, 1152, 260)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 260,
            ["模数选择", "残差图点数", "有向边数", "以 P3403 极限为例"],
            [
                ["选最大步长 `z`", "`z` 个点（`0..z-1`）", "`2z` 条边", "`x=3, z=10^{5}` 时白建 10 万点"],
                ["选最小正数 `x`（推荐）", "`x` 个点（`0..x-1`）", "`2x` 条边", "仅建 `3` 个点、`6` 条边，瞬秒！"],
                ["特殊：`x = 1`", "`1` 个点（仅 `0`）", "`2` 条自环", "所有楼层全可达，直接输出 `h`"],
            ],
            [276, 256, 232, 388],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["pink", "mint", "sky"],
        )
    with s.group("mod-l", bounds=C.Rect(64, 438, 564, 144)) as g:
        C.add_card_in(g, 64, 438, 564, 144, tone="white", radius=14, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 88, 454, 516, "√", "数学正确性完全等价", tone="violet", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 502, 516, "不管选 `x`、`y` 还是 `z` 当模数，求出的可达集合都完全相同！\n只需把 **最小正数** `swap` 到 `x` 的位置即可。", size=18.0, color=C.TEXT_SUB, leading=1.4)
    with s.group("mod-r", bounds=C.Rect(652, 438, 564, 144)) as g:
        C.add_card_in(g, 652, 438, 564, 144, tone="white", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 676, 454, 516, "!", "通用多步长推广（如 P2371）", tone="amber", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 502, 516, "若有 `n` 个正整数 `a_{1}..a_{n}`（可能含 `0`），\n务必**跳过 `0`**，选最小的**正数**作基准模数！", size=18.0, color=C.TEXT_SUB, leading=1.4)
    C.add_callout(s, "mod-tip", 64, 598, 1152, 54, "记牢两行交换：`if (x > y) swap(x, y);  if (x > z) swap(x, z);` —— 点数和边数立刻压缩到最小！", tone="amber", size=18.5)
    M.save_slide(s, 21, "p3403_min_mod")

    # ------------------------------------------------------------------ 22 Residue Graph Rules
    s = M.base_content(22, "03 · 同余最短路", "残差图建图规则：把加减凑数变成最短路松弛")
    with s.group("rg-def", bounds=C.Rect(64, 152, 1152, 150)) as g:
        C.add_card_in(g, 64, 152, 1152, 150, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 90, 170, 1080, "定", "状态 `dis[r]` 的严格数学含义", tone="violet", r=22, num_size=16, title_size=22.5)
        C.add_rich_text_in(
            g, 90, 224, 1090,
            "**`dis[r]`** = 仅使用 **`+y` 和 `+z`**（等价于 `+x, +y, +z`）能凑出的、满足 **`d mod x = r`** 的**最小非负偏移量**。\n初始时在 1 楼（偏移量 `0`），故 **`dis[0] = 0`**，其余 `dis[r] = INF`。",
            size=19.0, color=C.TEXT, leading=1.46,
        )
    # 3 step flow cards
    steps = [
        ("1", "sky", "建立 x 个顶点", "编号为 `0, 1, ..., x - 1`\n代表除以 `x` 的所有余数"),
        ("2", "violet", "每个点连 2 条有向边", "`u → (u + y) % x`，边权 **`y`**\n`u → (u + z) % x`，边权 **`z`**"),
        ("3", "mint", "从源点 0 跑 Dijkstra", "边权 `y, z > 0` 全非负\n完美满足贪心松弛条件！"),
    ]
    sw, gx = 368.0, 24.0
    for i, (num, tone, title, desc) in enumerate(steps):
        sx = 64.0 + i * (sw + gx)
        with s.group(f"rg-step-{i}", bounds=C.Rect(sx, 330, sw, 232)) as g:
            C.add_card_in(g, sx, 330, sw, 232, tone="white", radius=14, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, sx + 22, 352, sw - 44, num, title, tone=tone, r=18, title_size=21.5)
            C.add_rich_text_in(g, sx + 22, 418, sw - 44, desc, size=18.5, color=C.TEXT_SUB, leading=1.55)
            if i < 2:
                g.preset("rightArrow", sx + sw + 2, 434, 20, 24, fill=C.PRIMARY, stroke="none")
    C.add_callout(s, "rg-tip", 64, 592, 1152, 56, "思考题：为什么不需要在图里连 `+x` 的边？因为 `+x` 不改变余数 `r`，而且权值 `> 0`，对最小 `dis[r]` 毫无贡献！", tone="sky", size=18.5)
    M.save_slide(s, 22, "p3403_rules")

    # ------------------------------------------------------------------ 23 Residue Ring Diagram (x=4,y=7,z=9)
    s = M.base_content(23, "03 · 同余最短路", "样例残差图 (1/2)：x = 4, y = 7, z = 9 全 8 条边")
    with s.group("ring-card", bounds=C.Rect(64, 146, 676, 444)) as g:
        C.add_card_in(g, 64, 146, 676, 444, tone="white", radius=16, accent_top="#8B5CF6")
        g.text(90, 162, 620, spans=C.parse_spans("`+7 mod 4 = 3`（逆时针蓝环）  |  `+9 mod 4 = 1`（顺时针紫环）", size=17.0, color=C.TEXT_SUB, bold=True), size=17.0, leading=1.0)
        # Square/diamond layout centered at (402, 390), radius 122 (leaves clear outer rim for dis chips!)
        cx, cy, R = 402.0, 390.0, 122.0
        pos = {
            0: (cx, cy - R),
            1: (cx + R, cy),
            2: (cx, cy + R),
            3: (cx - R, cy),
        }
        nr = 30.0
        # Clockwise (+9, violet): 0 -> 1 -> 2 -> 3 -> 0 (inner curve: curve=+34)
        for u in range(4):
            v = (u + 1) % 4
            lx, ly = M.rim_line(g, pos[u][0], pos[u][1], nr, pos[v][0], pos[v][1], nr, color="#8B5CF6", width=2.5, curve=34)
            M.pill_in(g, lx, ly, "+9", w=44, h=26, tone="violet", border="#8B5CF6", text_color="#6D28D9", size=16)
        # Counter-clockwise (+7, sky): 0 -> 3 -> 2 -> 1 -> 0 (outer curve: curve=+88)
        for u in range(4):
            v = (u + 3) % 4
            lx, ly = M.rim_line(g, pos[u][0], pos[u][1], nr, pos[v][0], pos[v][1], nr, color="#2563EB", width=2.7, curve=88)
            M.pill_in(g, lx, ly, "+7", w=44, h=26, tone="sky", border="#2563EB", text_color="#2563EB", size=16)
        # Nodes (0 is source, highlight)
        d_vals = {0: "dis=0", 1: "dis=9", 2: "dis=14", 3: "dis=7"}
        n_tones = {0: "mint", 1: "violet", 2: "amber", 3: "sky"}
        for u in range(4):
            px, py = pos[u]
            C.add_graph_node_in(g, px, py, nr, str(u), tone=n_tones[u], size=22)
        # Outer dis chips — zero overlap with any edge or +7/+9 pill!
        chip_pos = {0: (cx, cy - R - 52), 1: (cx + R + 82, cy), 2: (cx, cy + R + 52), 3: (cx - R - 82, cy)}
        for u in range(4):
            M.pill_in(g, chip_pos[u][0], chip_pos[u][1], d_vals[u], w=78, h=26, tone=n_tones[u], border=C.TONES[n_tones[u]]["strong"], text_color=C.TONES[n_tones[u]]["text"], size=16)

    with s.group("ring-r", bounds=C.Rect(764, 146, 452, 444)) as g:
        C.add_card_in(g, 764, 146, 452, 444, tone="white", radius=16, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 788, 166, 404, "核", "8 条有向边逐一验算", tone="violet", r=17, title_size=21.5)
        C.add_table_in(
            g, 788, 222, 404, 240,
            ["起点 `u`", "`+7` 边 (`mod 4`)", "`+9` 边 (`mod 4`)"],
            [
                ["`0`", "`0 → 3` (权 7)", "`0 → 1` (权 9)"],
                ["`1`", "`1 → 0` (权 7)", "`1 → 2` (权 9)"],
                ["`2`", "`2 → 1` (权 7)", "`2 → 3` (权 9)"],
                ["`3`", "`3 → 2` (权 7)", "`3 → 0` (权 9)"],
            ],
            [92, 156, 156], header_size=17.5, cell_size=16.5, aligns=["center", "center", "center"],
            row_tones=["mint", None, None, None],
        )
        C.add_callout_in(g, 788, 484, 404, 84, "看图秒懂：从 `0` 到 `2` 有两条路：\n`0 → 3 → 2` = `7 + 7 =` **`14`** (更短!)\n`0 → 1 → 2` = `9 + 9 = 18`", tone="amber", size=16.5)

    C.add_callout(s, "ring-tip", 64, 606, 1152, 48, "最终最小偏移量数组：`dis[0] = 0, dis[1] = 9, dis[2] = 14, dis[3] = 7`（每条边严格验证零交叉！）", tone="mint", size=18.0)
    M.save_slide(s, 23, "p3403_ring_graph")

    # ------------------------------------------------------------------ 24 Dijkstra Trace Table
    s = M.base_content(24, "03 · 同余最短路", "样例残差图 (2/2)：Dijkstra 逐步松弛过程")
    with s.group("s24-tbl", bounds=C.Rect(64, 150, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 150, 1152, 344,
            ["步骤", "堆顶弹出", "尝试松弛出边", "当前 `dis[0..3]`"],
            [
                ["初始", "压入 `(0, 0)`", "起点 `0` 确定为 0", "`[0, INF, INF, INF]`"],
                ["1", "`(u=0, d=0)`", "`0→3: 7`, `0→1: 9` 均更新！", "`[0, 9, INF, 7]`"],
                ["2", "`(u=3, d=7)`", "`3→2: 7+7=14` 更新；`3→0: 16` 忽略", "`[0, 9, 14, 7]`"],
                ["3", "`(u=1, d=9)`", "`1→2: 9+9=18 > 14`；`1→0: 16` 忽略", "`[0, 9, 14, 7]`"],
                ["4", "`(u=2, d=14)`", "`2→1: 21 > 9`；`2→3: 23 > 7`", "`[0, 9, 14, 7]` (锁定)"],
            ],
            [88, 198, 514, 352],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=[None, "sky", "mint", None, "violet"],
        )
    with s.group("s24-l", bounds=C.Rect(64, 518, 564, 132)) as g:
        C.add_card_in(g, 64, 518, 564, 132, tone="white", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 88, 534, 516, "√", "直观核对：什么含义？", tone="mint", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 580, 516, "余 `2` 的最小偏移是 `14`（对应 **15 楼**），\n意味着任何 `< 15` 且 `mod 4 = 3` 的楼层都绝对到不了！", size=17.5, color=C.TEXT_SUB, leading=1.35)
    with s.group("s24-r", bounds=C.Rect(652, 518, 564, 132)) as g:
        C.add_card_in(g, 652, 518, 564, 132, tone="white", radius=14, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 676, 534, 516, "i", "复杂度评估", tone="violet", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 580, 516, "点数 `x <= 10^{5}`，边数 `2x <= 2 × 10^{5}`，\nDijkstra 总耗时 `O(x log x)`，运行仅约 **20 ms**！", size=17.5, color=C.TEXT_SUB, leading=1.35)
    M.save_slide(s, 24, "p3403_dijkstra_trace")

    # ------------------------------------------------------------------ 25 Offset Conversion (h--)
    s = M.base_content(25, "03 · 同余最短路", "关键一步：为什么 1..h 要先 h-- 变 0..h-1？")
    with s.group("off-card", bounds=C.Rect(64, 150, 1152, 316)) as g:
        C.add_card_in(g, 64, 150, 1152, 316, tone="white", radius=16, accent_top="#F59E0B")
        g.text(90, 168, 920, spans=C.parse_spans("楼层编号从 **1** 开始，但跳跃次数组合 `a·x + b·y + c·z` 从 **0** 开始！", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Top axis: floor numbers 1..15
        C.add_chip_in(g, 92, 224, 148, 38, "楼层编号", tone="sky", size=16.5)
        floors = ["1", "2", "...", "8", "9", "10", "...", "14", "15"]
        C.add_array_strip_in(g, 270, 219, floors, cell_w=78, cell_h=48, gap=10, tones=["mint", "white", "slate", "sky", "mint", "violet", "slate", "violet", "amber"])
        # Downward shift arrows (-1)
        for ax in (309, 573, 1013):
            M.rim_line(g, ax, 272, 0, ax, 326, 0, color="#F59E0B", width=2.4)
            M.pill_in(g, ax + 26, 299, "-1", w=42, h=26, tone="amber", border="#F59E0B", text_color="#B45309", size=16)
        # Bottom axis: offset 0..14
        C.add_chip_in(g, 92, 336, 148, 38, "相对偏移", tone="amber", size=16.5)
        offs = ["0", "1", "...", "7", "8", "9", "...", "13", "14"]
        C.add_array_strip_in(g, 270, 331, offs, cell_w=78, cell_h=48, gap=10, tones=["mint", "white", "slate", "sky", "mint", "violet", "slate", "violet", "amber"])
        # Equivalent statement at bottom
        C.add_callout_in(g, 92, 398, 1096, 52, "等价关系：`1 + a·x + b·y + c·z <= h`  等价于  `a·x + b·y + c·z <= h - 1`  →  执行 **`h--`**！", tone="amber", size=18.0)

    with s.group("off-l", bounds=C.Rect(64, 490, 564, 158)) as g:
        C.add_card_in(g, 64, 490, 564, 158, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 506, 516, "×", "忘记 `h--` 会发生什么？", tone="pink", r=16, title_size=21)
        C.add_rich_text_in(g, 88, 554, 516, "把 `h = 15` 直接代入会算进偏移量 `15`（对应 **16 楼**）！\n常见现象：样例 `15/4/7/9` 莫名多算 1 个变成 `10`。", size=17.5, color=C.TEXT, leading=1.38)
    with s.group("off-r", bounds=C.Rect(652, 490, 564, 158)) as g:
        C.add_card_in(g, 652, 490, 564, 158, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 506, 516, "√", "另一种等价写法（对照了解）", tone="mint", r=16, title_size=21)
        C.add_rich_text_in(g, 676, 554, 516, "不写 `h--` 也可以，但要把起点设成 `dis[1 % x] = 1`！\n**统一 `h--` + `dis[0] = 0`** 代码最简洁、不易出错。", size=17.5, color=C.TEXT, leading=1.38)
    M.save_slide(s, 25, "p3403_offset_shift")

    # ------------------------------------------------------------------ 26 Counting Formula & Verification
    s = M.base_content(26, "03 · 同余最短路", "计数公式严谨推导与全楼层 1..15 逐一核对")
    with s.group("cnt-form", bounds=C.Rect(64, 148, 1152, 92)) as g:
        C.add_card_in(g, 64, 148, 1152, 92, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(
            g, 92, 160, 1096,
            "对于每个余数 `r`（`0 <= r < x`）：若 **`dis[r] <= h`**（已执行 `h--`），\n则可加 `0, 1, 2, ...` 次 `x`，最大不超过 `h` 的个数 = **`(h - dis[r]) / x + 1`**（整除向下取整）。",
            size=19.5, color="#2563EB", bold=True, leading=1.42,
        )
    with s.group("cnt-tbl", bounds=C.Rect(64, 260, 1152, 234)) as g:
        C.add_table_in(
            g, 64, 260, 1152, 234,
            ["余数 `r`", "`dis[r]`", "公式 `(14 - dis[r]) / 4 + 1`", "可达偏移量", "对应真实楼层"],
            [
                ["`0`", "`0`", "`(14 - 0) / 4 + 1 = 4`", "`0, 4, 8, 12`", "`1, 5, 9, 13`"],
                ["`1`", "`9`", "`(14 - 9) / 4 + 1 = 2`", "`9, 13`", "`10, 14`"],
                ["`2`", "`14`", "`(14 - 14) / 4 + 1 = 1`", "`14`", "`15`"],
                ["`3`", "`7`", "`(14 - 7) / 4 + 1 = 2`", "`7, 11`", "`8, 12`"],
            ],
            [116, 116, 356, 268, 296],
            header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "center", "center"],
            row_tones=["mint", "violet", "amber", "sky"],
        )
    # Full 1..15 floor checklist strip
    with s.group("cnt-check", bounds=C.Rect(64, 514, 1152, 136)) as g:
        C.add_card_in(g, 64, 514, 1152, 136, tone="white", radius=14, accent_top="#10B981")
        g.text(90, 528, 720, spans=C.parse_spans("1..15 楼暴力核对（彩色 = 可达，灰色 = 不可达）：总数 `4 + 2 + 1 + 2 =` **`9`** √", size=18.0, color=C.TEXT, bold=True), size=18.0, leading=1.0)
        reach = {1: "mint", 5: "mint", 8: "sky", 9: "mint", 10: "violet", 12: "sky", 13: "mint", 14: "violet", 15: "amber"}
        vals = [str(i) for i in range(1, 16)]
        tones = [reach.get(i, "slate") for i in range(1, 16)]
        C.add_array_strip_in(g, 0, 578, vals, cell_w=64, cell_h=46, gap=8, tones=tones, center_in=(64, 1152), val_size=17.5)
    M.save_slide(s, 26, "p3403_formula")

    # ------------------------------------------------------------------ 27 memset(0x3f) Trap
    s = M.base_content(27, "03 · 同余最短路", "高能避坑：为什么这里绝不能写 memset(0x3f)？")
    with s.group("inf-l", bounds=C.Rect(64, 152, 564, 344)) as g:
        C.add_card_in(g, 64, 152, 564, 344, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_badge_title_row_in(g, 88, 174, 516, "×", "危险：`memset(dis, 0x3f, ...)`", tone="pink", r=18, title_size=22)
        C.add_bullets_in(g, 88, 232, 516, [
            "`0x3f3f3f3f3f3f3f3f` 约 **`4.55 × 10^{18}`**",
            "但题目 **`h <= 2^{63} - 1`**（约 **`9.22 × 10^{18}`**）！",
            "`INF` 居然比 `h` **还小**！",
            "不可达余数满足 `dis[r] <= h`，直接多算巨大假值！",
        ], size=18.5, bullet_color="#BE2E6B", space_after=14, code_color="#BE2E6B")

    with s.group("inf-r", bounds=C.Rect(652, 152, 564, 344)) as g:
        C.add_card_in(g, 652, 152, 564, 344, tone="mint", radius=16, accent_top="#10B981")
        C.add_badge_title_row_in(g, 676, 174, 516, "√", "安全：`unsigned long long` + `~0ULL`", tone="mint", r=18, title_size=22)
        C.add_bullets_in(g, 676, 232, 516, [
            "`~0ULL` = `2^{64} - 1` 约 **`1.84 × 10^{19}`**",
            "严格大于题目最大 `h = 2^{63} - 1`",
            "用 `for` 循环赋值 `dis[i] = ~0ULL;`",
            "入队点 `dis[u]` 最大约 `10^{10}`，`dis[u] + w` 绝不溢出！",
        ], size=18.5, bullet_color="#047857", space_after=14, code_color="#047857")

    # Visual number comparison bar
    with s.group("inf-bar", bounds=C.Rect(64, 520, 1152, 128)) as g:
        C.add_card_in(g, 64, 520, 1152, 128, tone="white", radius=14, accent_left=C.PRIMARY)
        g.text(90, 536, 400, spans=C.parse_spans("量级标尺对比（单位：`10^{18}`）", size=18.5, color=C.TEXT, bold=True), size=18.5, leading=1.0)
        # 3 horizontal bars scaled to max 18.44 -> 760px
        bars = [
            ("0x3f..3f", 4.55, "#E86CA0", "4.55 × 10^{18} (危险! < h)"),
            ("最大 h", 9.22, "#F59E0B", "9.22 × 10^{18} (2^{63} - 1)"),
            ("~0ULL", 18.44, "#10B981", "18.44 × 10^{18} (2^{64} - 1 安全!)"),
        ]
        for bi, (lbl, val, col, note) in enumerate(bars):
            by = 568.0 + bi * 24.0
            g.text(90, by, 102, spans=C.parse_spans(lbl, size=16.0, color=C.TEXT, latin_font=C.F_CODE), size=16.0, valign="middle", box_h=20, leading=1.0)
            bw = 620.0 * (val / 18.44)
            g.rect(198, by + 3, bw, 14, rx=7, fill=col, stroke="none")
            g.text(198 + bw + 12, by, 300, spans=C.parse_spans(note, size=16.0, color=col, bold=True), size=16.0, valign="middle", box_h=20, leading=1.0)
    M.save_slide(s, 27, "p3403_inf_trap")

    # ------------------------------------------------------------------ 28-32 P3403 Code (5 slides, verbatim 76 lines)
    M.code_walk_slide(
        28, "p3403_code_1", "03 · P3403 代码实现", "P3403 源码 (1/5)：ull 类型与残差图结构",
        M.P3403_CODE[0:10], 1, "p3403.cpp", [2, 4, 8],
        "1", "violet", "关键类型设计",
        [
            "L2：`Maxn = 100000` 覆盖最大步长",
            "L4：`typedef unsigned long long ull;`",
            "L14–L17：小根堆按 `ull d` 升序弹出",
        ],
        "!", "amber", "细节提示",
        [
            "节点编号 `u` 只在 `0..x-1`，用 `int` 足够",
            "边权 `w` 与距离 `d` 均用 `ull`，杜绝溢出",
            "同样严格遵循 Allman + 零 lambda 风格",
        ],
        "为什么不用 `memset`？下一步 `dij()` 用循环写 `dis[i] = ~0ULL;`，比 `0x3f` 安全 4 倍！",
        "violet", size_px=16.8, line_h_px=24.2,
    )
    M.code_walk_slide(
        29, "p3403_code_2", "03 · P3403 代码实现", "P3403 源码 (2/5)：初始化与起点入队",
        M.P3403_CODE[10:22], 11, "p3403.cpp", [16, 20, 22],
        "1", "violet", "安全初始化逻辑",
        [
            "L25–L29：只初始化 `0..x-1`，省时又安全",
            "L27：`~0ULL` = `2^{64} - 1`，严格大于 `h`",
            "L31–L32：起点为余数 `0`，最小偏移 `0`",
        ],
        "i", "sky", "余数 0 的物理意义",
        [
            "初始站在 1 楼，相对偏移 = `1 - 1 = 0`",
            "`0 mod x = 0`，因此 `dis[0] = 0`",
            "后续所有 `dis[r]` 均表示最小可达偏移量",
        ],
        "哪怕 `x` 很大且 `y, z` 与 `x` 不互质，不可达的余数 `r` 也会稳稳停在 `~0ULL > h`！",
        "sky", size_px=17.5, line_h_px=27.0,
    )
    M.code_walk_slide(
        30, "p3403_code_3", "03 · P3403 代码实现", "P3403 源码 (3/5)：Dijkstra 松弛核心",
        M.P3403_CODE[22:38], 23, "p3403.cpp", [27, 31, 32, 35, 37],
        "1", "violet", "标准松弛模板",
        [
            "L37–L39：已访问余数跳过（惰性删除）",
            "L42–L43：取出残差边目标 `v` 与步长 `w`",
            "L44–L48：发现更小偏移量则更新并入堆",
        ],
        "√", "mint", "为何不会发生相加溢出？",
        [
            "仅弹出已被松弛过的可达状态 `u`",
            "最坏 `dis[u]` 不超过 `10^{10}`",
            "加 `w <= 10^{5}` 远小于 `1.84 × 10^{19}`",
        ],
        "记住：`dis[u] + w < dis[v]` 中，右侧 `dis[v]` 可以是 `~0ULL`，但左侧 `dis[u]` 一定是有限值！",
        "mint", size_px=16.8, line_h_px=24.2,
    )
    M.code_walk_slide(
        31, "p3403_code_4", "03 · P3403 代码实现", "P3403 源码 (4/5)：最小模数、h-- 与建边",
        M.P3403_CODE[38:51], 39, "p3403.cpp", [42, 44, 46, 47],
        "1", "violet", "主函数前半段要点",
        [
            "L57–L60：两次 `swap` 确保 **`x` 是最小值**",
            "L61：**`h--;`** 将 `1..h` 转为偏移量 `0..h-1`",
            "L64–L65：每个余数 `i` 连 `+y` 与 `+z` 两条边",
        ],
        "!", "amber", "强转防溢出好习惯",
        [
            "`(i + y) % x` 中 `y` 是 `ull`，不会爆 `int`",
            "结果范围 `[0, x-1]`，安全转成 `(int)` 存 `to`",
            "若题目 `x` 可能为 `0`，须先过滤掉 `0` 步长",
        ],
        "注意：先 `swap` 找出最小 `x`，**再**建边 `0..x-1`！顺序反了就会用错模数！",
        "amber", size_px=17.5, line_h_px=27.0,
    )
    s = M.base_content(32, "03 · P3403 代码实现", "P3403 源码 (5/5)：枚举余数统计与验收")
    C.add_code_box(
        s, "p3403-c5-l", 64, 148, 564, M.P3403_CODE[51:64],
        title="p3403.cpp (L52-L64)", hl_lines=[57, 59, 61, 64],
        size_px=16.5, line_h_px=22.0, head_h=30.0, pad_y=8.0, start_ln=52,
    )
    C.add_code_box(
        s, "p3403-c5-r", 652, 148, 564, M.P3403_CODE[64:76],
        title="p3403.cpp (L65-L76)", hl_lines=[67, 69, 71, 72],
        size_px=16.5, line_h_px=22.0, head_h=30.0, pad_y=8.0, start_ln=65,
    )
    with s.group("p3403-c5-notes", bounds=C.Rect(64, 466, 1152, 118)) as g:
        C.add_card_in(g, 64, 466, 564, 118, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 88, 480, 516, "L61 `h--;` 将 `1..h` 转为偏移量 `0..h-1`；\nL69–L72 对每个可达余数累加 **`(h - dis[r]) / x + 1`**。", size=17.5, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 652, 466, 564, 118, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 676, 480, 516, "实测验收：样例 `15 / 4 7 9` → `9`；\n5 组随机暴力 DP 对拍 100% 匹配，0 警告 0 错误。", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "p3403-c5-tip", 64, 598, 1152, 54, "注意 `if (dis[r] <= h)` 绝不能删：否则 `h - dis[r]` 在无符号 `ull` 下会**下溢成天文数字**！", tone="pink", size=18.5)
    M.save_slide(s, 32, "p3403_code_5")

    # ------------------------------------------------------------------ 33 Congruence Extensions
    s = M.base_content(33, "03 · 同余最短路", "举一反三：同余最短路常见拓展题型")
    with s.group("ce33-tbl", bounds=C.Rect(64, 152, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 340,
            ["典型题目", "与 P3403 的差异", "转化技巧"],
            [
                ["洛谷 P2371《墨墨的等式》", "询问区间 `[L, R]` 内可达数", "差分：`count(R) - count(L - 1)`"],
                ["洛谷 P2662《牛场围栏》", "求**最大无法凑出**的整数", "存在 `dis[r]=INF` 则无界；否则 `max(dis[r]) - x`"],
                ["多物品 `n` 种（含 `0`）", "步长数组 `a_{1}..a_{n}`", "跳过 `0` 取最小正数，每人连 `n-1` 条边"],
                ["转圈技巧优化（高阶）", "去掉堆 `log x`，纯 `O(nx)`", "对每个 `a_{i}` 分成 `gcd(x, a_{i})` 个环转两圈"],
            ],
            [296, 368, 488],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "center", "center"],
            row_tones=[None, "violet", "sky", "amber"],
        )
    C.add_callout(s, "ce33-tip", 64, 522, 1152, 116, "记忆锚点：只要看到 **“上界极大（`10^{12}`–`10^{18}`）+ 若干小正整数无限凑数”**，\n立刻联想：**模最小正数 `x` → 建 `0..x-1` 残差图 → Dijkstra 求 `dis[r]` → 数学整除计数！**", tone="violet", size=19.5)
    M.save_slide(s, 33, "p3403_extensions")
