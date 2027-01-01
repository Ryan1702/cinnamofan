"""Visual teaching slides added to Lecture 41 (14 slides -> total 40)."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_04_chessboard_parity_viz() -> None:
    s = M.make_slide(4, "02 · 黑白染色经典", "残缺棋盘铺骨牌：4×4 缺两同色角为什么无解？")
    with s.group("s4v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 170, 290, 30, "删去左上 (0,0) 与右下 (3,3)", tone="pink", size=16.0)
        ox, oy, cs, gap = 204, 224, 64, 6
        for r in range(4):
            for c in range(4):
                removed = (r == 0 and c == 0) or (r == 3 and c == 3)
                is_black = (r + c) % 2 == 0
                tn = "pink" if removed else ("sky" if is_black else "white")
                C.add_card_in(g, ox + c * (cs + gap), oy + r * (cs + gap), cs, cs, tone=tn, radius=8)
                lbl = "×" if removed else ("黑" if is_black else "白")
                C.add_rich_text_in(g, ox + c * (cs + gap), oy + r * (cs + gap), cs, lbl, size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=cs, leading=1.0)
        C.add_rich_text_in(g, 88, 514, 512, "剩下：黑格 **6 个** vs 白格 **8 个**（不相等！）", size=17.5, bold=True, color="#BE2E6B", align="center", leading=1.0)
    with s.group("s4v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "证", "三行染色证明法", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 680, by + 18, 512, [
            "任意一块 `1×2` 骨牌无论横放竖放，**必盖 1 黑 + 1 白**",
            "若能放 `k` 块骨牌，则黑格数 = 白格数 = `k`",
            "但缺两同色角后 `黑(6) != 白(8)` → **直接反证无解！**",
        ], size=18.5, bullet_color="#10B981", space_after=18)
        C.add_card_in(g, 680, 446, 512, 92, tone="sky", radius=12)
        C.add_rich_text_in(g, 700, 446, 472, "染色不变量：`#(黑) - #(白)` 每放一块骨牌恒不变！\n（初始为 `-2`，目标为 `0`，永远不可达）", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s4v-call", 64, 598, 1152, 56, "拓展：如果删掉的是一黑一白两个角，就满足 `7 黑 = 7 白`，一定能铺满（Gomory 定理）！", tone="pink", size=18.5)
    M.save_slide(s, 4, "chessboard_parity_viz")


def slide_06_invariant_state_space_viz() -> None:
    s = M.make_slide(6, "02 · 状态空间视角", "不变量把状态宇宙切成互不连通的孤岛！")
    with s.group("s6v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_card_in(g, 112, 206, 440, 290, tone="sky", radius=18, border_w=2.2)
        C.add_chip_in(g, 140, 228, 220, 30, "孤岛 A：I(S) = 偶数", tone="sky", size=16.0)
        nodes_a = {"s0": (220, 344, "S0", "sky"), "s1": (420, 324, "S1", "sky"), "s2": (320, 428, "S2", "sky")}
        M.draw_graph(g, nodes_a, [("s0", "s1", "#4A90E2", 2.4, None, False), ("s1", "s2", "#4A90E2", 2.4, None, False), ("s0", "s2", "#4A90E2", 2.4, None, False)], r=24.0, size=16.5)
        g.line(640, 204, 640, 328, stroke="#E86CA0", stroke_width=3.2, dash="8,6")
        g.line(640, 376, 640, 502, stroke="#E86CA0", stroke_width=3.2, dash="8,6")
        M.pill_tag(g, 640, 352, 136, 30, "× 永不可跨越", tone="pink", size=14.5)
        C.add_card_in(g, 728, 206, 440, 290, tone="mint", radius=18, border_w=2.2)
        C.add_chip_in(g, 756, 228, 220, 30, "孤岛 B：I(S) = 奇数", tone="mint", size=16.0)
        nodes_b = {"t0": (848, 336, "T0", "mint"), "t1": (1048, 336, "T1", "mint"), "t2": (948, 434, "T*", "mint")}
        M.draw_graph(g, nodes_b, [("t0", "t1", "#10B981", 2.4, None, False), ("t1", "t2", "#10B981", 2.4, None, False)], r=24.0, size=16.5)
        C.add_rich_text_in(g, 112, 514, 1056, "只要起点 S0 与终点 T* 的不变量值不同（I(S0) != I(T*)），无论操作多少亿次都绝对到不了！", size=18.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
    C.add_callout(s, "s6v-call", 64, 598, 1152, 56, "注意区分：`I(S0) != I(T*)` 一定无解（必要）；但 `I(S0) == I(T*)` 仍需构造法证明充分！", tone="violet", size=18.5)
    M.save_slide(s, 6, "invariant_state_space_viz")


def slide_08_monovariant_potential_viz() -> None:
    s = M.make_slide(8, "02 · 单调量势函数", "给局面算一个非负能量 Φ(S)：每步掉 1 必停机！")
    with s.group("s8v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 340, 30, "例：数组逆序对个数 Φ = inv(a)", tone="mint", size=16.0)
        vals = [("t=0", 18, 210), ("t=1", 14, 168), ("t=2", 9, 122), ("t=3", 4, 72), ("t=4", 0, 28)]
        for i, (lbl, v, h) in enumerate(vals):
            x = 136 + i * 212
            tn = "mint" if v == 0 else "sky"
            C.add_card_in(g, x, 472 - h, 124, h, tone=tn, radius=10)
            C.add_rich_text_in(g, x, 472 - h - 30, 124, f"Φ = {v}", size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x, 484, 124, lbl, size=16.5, color=C.TEXT_SUB, align="center", leading=1.0)
            if i < 4:
                C.add_arrow_in(g, x + 132, 472 - h + 16, x + 204, 472 - vals[i + 1][2] + 16, color="#10B981", width=2.8)
        C.add_rich_text_in(g, 88, 524, 1104, "每次交换一对逆序相邻元素：逆序对严格减 1（Φ' = Φ - 1 ≥ 0）→ 最多 n(n-1)/2 步必排好序！", size=18.0, bold=True, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s8v-call", 64, 598, 1152, 56, "常用单调量三件套：① 逆序对个数　② 坐标/权值总和（或平方和）　③ 未归位元素个数！", tone="mint", size=18.5)
    M.save_slide(s, 8, "monovariant_potential_viz")


def slide_09_xor_sum_invariant_viz() -> None:
    s = M.make_slide(9, "02 · 异或与模不变量", "条带追踪：为什么每次给相邻两数异或 k 后总异或不变？")
    with s.group("s9v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 376, 32, "操作前：XOR = 3 ^ 5 ^ 6 ^ 2 = 2", tone="sky", size=15.5)
        C.add_array_strip_in(g, 136, 240, ["3", "5", "6", "2"], indices=["a[1]", "a[2]", "a[3]", "a[4]"], tones=["slate", "sky", "sky", "slate"], cell_w=136, cell_h=54, gap=24, center_in=(136, 616), val_size=21.0)
        C.add_arrow_in(g, 444, 314, 444, 360, color="#8B5CF6", width=3.0)
        M.pill_tag(g, 620, 336, 260, 28, "同时对 a[2], a[3] 异或 k = 4", tone="violet", size=14.5)
        C.add_array_strip_in(g, 136, 396, ["3", "1", "2", "2"], indices=["不变", "异或得1", "异或得2", "不变"], tones=["slate", "mint", "mint", "slate"], cell_w=136, cell_h=54, gap=24, center_in=(136, 616), val_size=21.0)
        C.add_card_in(g, 816, 224, 360, 186, tone="mint", radius=14, accent_top="#10B981")
        C.add_rich_text_in(g, 840, 248, 312, "操作后总异或", size=20.0, bold=True, color="#047857", align="center", leading=1.0)
        C.add_rich_text_in(g, 840, 296, 312, "3 ^ 1 ^ 2 ^ 2 = 2 √\n（因为 k ^ k = 0 彻底抵消！）", size=18.0, bold=True, color=C.TEXT, align="center", leading=1.45)
        C.add_rich_text_in(g, 88, 492, 1104, "同理：每次同时给两数 +1/-1 → 交替和不变；每次把一数拆成两半相加 → 总和不变！", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s9v-call", 64, 598, 1152, 56, "考场神技：只要操作是**成对**作用在元素上，第一秒就检查「**总异或 / 奇偶 / 交替和**」！", tone="sky", size=18.5)
    M.save_slide(s, 9, "xor_sum_invariant_viz")


def slide_14_small_n_bruteforce_viz() -> None:
    s = M.make_slide(14, "03 · 打表探索法", "卡壳 10 分钟别硬想：四步小规模打表秒破构造！")
    with s.group("s14v-flow", bounds=Rect(64, 168, 1152, 224)) as g:
        C.add_card_in(g, 64, 168, 1152, 224, tone="white", radius=16)
        steps = [
            ("1. 写爆搜", "跑出 n = 1..6 合法解", "slate"),
            ("2. 找规律", "看奇偶 / 对称 / 分组", "sky"),
            ("3. 证充分", "检查接缝与大 n 归纳", "violet"),
            ("4. 写 O(n)", "配 checker 测 1000 组", "mint"),
        ]
        nw, gap = 242, 34
        for i, (t1, t2, tn) in enumerate(steps):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 238, nw, 88, t1, subtitle=t2, tone=tn, title_size=19.0, sub_size=15.5)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 282, x + nw + gap - 4, 282, color=C.PRIMARY, width=2.8)
    with s.group("s14v-bot", bounds=Rect(64, 418, 1152, 156)) as g:
        C.add_card_in(g, 64, 418, 1152, 156, tone="amber", radius=16, accent_left="#F59E0B")
        C.add_rich_text_in(g, 92, 444, 1096, "实战秘诀：很多 Div.2 C/D 构造题的题解看起来像「神仙灵感」，其实作者自己也是在草稿纸上枚举了 `n = 2, 3, 4, 5` 的结果后，一眼看到「偶数放左边、奇数放右边」的！", size=18.5, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s14v-call", 64, 598, 1152, 56, "特别提醒：打表发现 `n = 2, 3` 无解时，别忘了给程序加上特判 `if (n == 2 || n == 3) ...`！", tone="amber", size=18.5)
    M.save_slide(s, 14, "small_n_bruteforce_viz")


def slide_15_split_even_odd_viz() -> None:
    s = M.make_slide(15, "03 · 分组配对模式", "三大零脑筋构造模板：偶奇分组 · 首尾配对 · 正负抵消")
    with s.group("s15v-cards", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("模板 1 · 奇偶分两半", "sky", "2 4 6 | 1 3 5", "内部相邻差恒为 2，\n只需检查中间接缝（n≥4 差≥3）。", "适用：相邻差 ≥ 2 / 奇偶隔离"),
            ("模板 2 · 首尾对称配对", "violet", "(1, n), (2, n-1), ...", "每对之和恒等于 n + 1！\n构造定和 / 等差极其省心。", "适用：均值固定 / 双人博弈对称"),
            ("模板 3 · 正负零和块", "mint", "1, -1, 2, -2, ...", "前缀波幅极小且总和恒为 0，\n奇数长度末尾补一个 0。", "适用：总和为 0 / 互异序列构造"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, ex, body, tag) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 20, 178, 224, 30, tt, tone=tn, size=16.0)
            C.add_card_in(g, x + 20, 232, cw - 40, 62, tone=tn, radius=10)
            C.add_rich_text_in(g, x + 28, 232, cw - 56, ex, size=18.5, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=62, leading=1.0)
            C.add_rich_text_in(g, x + 20, 326, cw - 40, body, size=18.0, color=C.TEXT, leading=1.45)
            C.add_card_in(g, x + 20, 474, cw - 40, 68, tone="slate", radius=10)
            C.add_rich_text_in(g, x + 28, 474, cw - 56, tag, size=16.0, bold=True, color=C.TEXT_SUB, align="center", valign="middle", box_h=68, leading=1.2)
    C.add_callout(s, "s15v-call", 64, 598, 1152, 56, "考场三连试：构造题没有头绪时，依次试「奇偶分半 → 首尾配对 → 正负抵消」，命中率超高！", tone="sky", size=18.5)
    M.save_slide(s, 15, "split_even_odd_viz")


def slide_17_extremal_max_elem_viz() -> None:
    s = M.make_slide(17, "04 · 极端原理图解", "先钉住全局最大 a[n] 和最小 a[1]：问题瞬间降维成 n-2！")
    with s.group("s17v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_array_strip_in(
            g, 148, 212, ["min (a[1])", "...", "内层子问题 (n-2 个数)", "...", "max (a[n])"],
            tones=["pink", "slate", "mint", "slate", "sky"],
            cell_w=172, cell_h=62, gap=14, center_in=(148, 980), val_size=16.5,
        )
        C.add_arrow_in(g, 640, 294, 640, 356, color="#8B5CF6", width=3.2)
        M.pill_tag(g, 790, 325, 224, 28, "摘下最大最小放最右端", tone="violet", size=14.5)
        C.add_array_strip_in(
            g, 148, 368, ["内层子问题 (同构递归)", "a[1]", "a[n]"],
            tones=["mint", "pink", "sky"],
            cell_w=276, cell_h=62, gap=24, center_in=(148, 980), val_size=18.0,
        )
        C.add_rich_text_in(g, 112, 476, 1056, "最后一个相邻差 |a[n] - a[1]| 必是全局最大值，内层任何一对差都不可能超过它！", size=18.5, bold=True, color="#6D28D9", align="center", leading=1.0)
    C.add_callout(s, "s17v-call", 64, 598, 1152, 56, "这就是极端原理的威力：**把最极端的 1~2 个元素提前安置到边界**，剩下的自然递归！", tone="violet", size=18.5)
    M.save_slide(s, 17, "extremal_max_elem_viz")


def slide_18_extremal_diameter_viz() -> None:
    s = M.make_slide(18, "04 · 树上极端元素", "树上构造从「叶子」剥起：度 = 1 的点最听话！")
    with s.group("s18v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 290, 30, "绿色叶子：只连 1 条边，无副作用", tone="mint", size=16.0)
        nodes = {
            "1": (344, 250, "1", "violet"),
            "2": (214, 348, "2", "sky"),
            "3": (474, 348, "3", "mint"),
            "4": (144, 466, "4", "mint"),
            "5": (284, 466, "5", "mint"),
        }
        edges = [
            ("1", "2", "#4A90E2", 2.8, None, False),
            ("1", "3", "#10B981", 2.8, None, False),
            ("2", "4", "#10B981", 2.8, None, False),
            ("2", "5", "#10B981", 2.8, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22.0, size=17.5)
        M.pill_tag(g, 344, 524, 320, 26, "剥叶顺序：4, 5, 3 → 2 → 1", tone="mint", size=14.5)
    with s.group("s18v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "剥", "为什么树上构造最爱拓扑剥叶？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 680, by + 16, 512, [
            "中间节点同时连着多条边，改它牵一发动全身",
            "叶子只有 **唯一一条父边**，可以直接唯一确定边权 / 状态！",
            "确定完后把叶子「剪掉」，**新露出的节点又变成叶子**",
            "用队列 / DFS 后序 `O(n)` 一遍完成整棵树构造",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 680, 456, 512, 92, tone="sky", radius=12)
        C.add_rich_text_in(g, 700, 456, 472, "树上无环 → 按拓扑剥叶顺序定值，\n**永远不会发生前后冲突或回环矛盾！**", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s18v-call", 64, 598, 1152, 56, "记住：树上没有环，所以**只要从叶子往根定值，永远不会发生矛盾回环！**", tone="mint", size=18.5)
    M.save_slide(s, 18, "extremal_diameter_viz")


def slide_23_greedy_constructive_trace() -> None:
    s = M.make_slide(23, "04 · 贪心交换验算", "双端展开 vs 邻项交换：为什么相邻差绝不会倒退？")
    with s.group("s23v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 96, 186, 1088, 280,
            headers=["位置对", "取值", "相邻差", "与右侧差比较"],
            rows=[
                ["(ans[5], ans[6])", "(-2, 8)", "10", "全局最大 = a[6] - a[1]"],
                ["(ans[4], ans[5])", "(6, -2)", "8", "8 ≤ 10（因为 6 ≤ 8）√"],
                ["(ans[3], ans[4])", "(4, 6)", "2", "2 ≤ 8（因为 4 ≥ -2）√"],
                ["(ans[2], ans[3])", "(5, 4)", "1", "1 ≤ 2（因为 5 ≤ 6）√"],
                ["(ans[1], ans[2])", "(5, 5)", "0", "0 ≤ 1（因为 5 ≥ 4）√"],
            ],
            col_widths=[2.2, 1.8, 1.5, 3.8],
            header_size=17.5, cell_size=17.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint", "amber", "slate"],
        )
        C.add_rich_text_in(g, 96, 496, 1088, "从右向左读差值：10 ≥ 8 ≥ 2 ≥ 1 ≥ 0  →  从左向右正好单调不降！", size=18.5, bold=True, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s23v-call", 64, 598, 1152, 56, "证明方法叫「**逐对放缩**」：每往左退一步，要么大端变小，要么小端变大，差值必不增！", tone="sky", size=18.5)
    M.save_slide(s, 23, "greedy_constructive_trace")


def slide_25_inductive_build_f1() -> None:
    s = M.make_slide(25, "05 · 归纳积木 (1/2)", "帧 1：先锁死最小合法底座 n = 4（2 4 1 3）")
    with s.group("s25v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 290, 30, "最小合法规模：n = 4 底座", tone="mint", size=16.0)
        C.add_array_strip_in(g, 240, 250, ["2", "4", "1", "3"], indices=["偶", "偶末", "奇首", "奇"], tones=["sky", "sky", "mint", "mint"], cell_w=172, cell_h=72, gap=24, center_in=(240, 800), val_size=26.0)
        C.add_card_in(g, 136, 376, 1008, 152, tone="mint", radius=14, accent_left="#10B981")
        C.add_bullets_in(g, 168, 398, 944, [
            "偶组内差 `|4 - 2| = 2 ≥ 2` √　｜　奇组内差 `|3 - 1| = 2 ≥ 2` √",
            "唯一接缝 `|4 - 1| = 3 ≥ 2` √（以后**永远不再破坏**这个接缝！）",
            "关键接口：左偶组末尾是当前最大偶数；右奇组末尾是当前最大奇数！",
        ], size=18.5, bullet_color="#10B981", space_after=14)
    C.add_callout(s, "s25v-call", 64, 598, 1152, 56, "归纳构造秘诀：**把底座的「边界接口」设计好，后面扩增就只需往两边无脑贴积木！**", tone="mint", size=18.5)
    M.save_slide(s, 25, "inductive_build_f1")


def slide_26_inductive_build_f2() -> None:
    s = M.make_slide(26, "05 · 归纳积木 (2/2)", "帧 2：n → n+2 扩增，直接把 6 和 5 贴进各自组尾！")
    with s.group("s26v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 174, 340, 30, "n = 4 → n = 6：只在组尾各贴 1 个数", tone="sky", size=16.0)
        C.add_array_strip_in(g, 148, 250, ["2", "4", "+6", "1", "3", "+5"], indices=["旧", "旧", "新偶", "旧", "旧", "新奇"], tones=["sky", "sky", "violet", "mint", "mint", "amber"], cell_w=146, cell_h=72, gap=16, center_in=(148, 984), val_size=24.0)
        C.add_card_in(g, 136, 376, 1008, 152, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_bullets_in(g, 168, 398, 944, [
            "新偶 `6` 贴在 `4` 后：差 `|6 - 4| = 2` √，且接缝变为 **`|6 - 1| = 5`**（更安全！）",
            "新奇 `5` 贴在 `3` 后：差 `|5 - 3| = 2` √，与左半边完全互不干扰！",
            "归纳成立：任意 `n ≥ 4` 均 100% 合法！",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
    C.add_callout(s, "s26v-call", 64, 598, 1152, 56, "归纳两步曲：**验证小底座 + 证明扩展一步不破不变量** → 任意大 n 全部稳稳 AC！", tone="sky", size=18.5)
    M.save_slide(s, 26, "inductive_build_f2")


def slide_31_spj_checker_arch_viz() -> None:
    s = M.make_slide(31, "06 · SPJ 流水线图", "独立校验器 checker.cpp 的三层拦截网")
    with s.group("s31v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_flow_node_in(g, 96, 212, 224, 92, "输入 + 用户输出", subtitle="n 与 p[1..n]", tone="slate", title_size=18.0, sub_size=15.5)
        C.add_arrow_in(g, 326, 258, 368, 258, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 376, 212, 224, 92, "第 1 网：格式长度", subtitle="不够长 → WA: short", tone="sky", title_size=17.5, sub_size=15.0)
        C.add_arrow_in(g, 606, 258, 648, 258, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 656, 212, 224, 92, "第 2 网：合法排列", subtitle="越界/重复 → WA: perm", tone="violet", title_size=17.5, sub_size=15.0)
        C.add_arrow_in(g, 886, 258, 928, 258, color="#10B981", width=2.8)
        C.add_flow_node_in(g, 936, 212, 232, 92, "第 3 网：题目约束", subtitle="差 < 2 → WA: adj", tone="mint", title_size=17.5, sub_size=15.0)
        C.add_card_in(g, 96, 364, 1072, 156, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 128, 392, 1008, "写出 checker 后的必做动作：**故意喂 2 组错解！**\n① 喂 `5 1 2 3 4 5` → 确认报 `WA: adj`\n② 喂 `5 1 1 3 5 2` → 确认报 `WA: perm`\n只有真能抓出错解的校验器，才值得拿去跑 1000 组随机对拍！", size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s31v-call", 64, 598, 1152, 56, "顺手注意：`used[p[i]]` 判断前**必须先验 `1 <= p[i] && p[i] <= n`**，防止 checker 自己数组越界！", tone="pink", size=18.5)
    M.save_slide(s, 31, "spj_checker_arch_viz")


def slide_34_constructive_pitfalls_viz() -> None:
    s = M.make_slide(34, "08 · 提交前四宫格", "构造题终测被 Hack 的四大头号死因")
    with s.group("s34v-grid", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("1 · 漏特判 n = 1, 2, 3", "公式只在 n ≥ 4 成立，\n提交前忘测最小 4 个规模！\n→ 手推 n=1..5 再敲代码", "pink"),
            ("2 · 错把必要当充分", "奇偶对了就以为一定有解，\n忽略了额外连通/度数限制！\n→ 必要判无解 + 给出构造", "amber"),
            ("3 · 重复元素/负数", "以为输入互异或全正整数，\n排序/去重逻辑意外崩盘！\n→ 专门测全相同与负数", "violet"),
            ("4 · 整数溢出 / 精度", "构造出的数超出 10^{18}，\n或没按题目要求取模！\n→ 全程核对值域上界", "sky"),
        ]
        cw, ch = 564, 198
        for idx, (tt, body, tn) in enumerate(specs):
            x = 64 + (idx % 2) * (cw + 24)
            y = 152 + (idx // 2) * (ch + 26)
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=16, accent_left=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 24, y + 18, 240, 30, tt, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 24, y + 66, cw - 48, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s34v-call", 64, 598, 1152, 56, "四条全部用 `checker.cpp` 扫一遍，你的 CF Constructive 题通过率会直接起飞！", tone="mint", size=18.5)
    M.save_slide(s, 34, "constructive_pitfalls_viz")


def slide_35_constructive_decision_flow() -> None:
    s = M.make_slide(35, "08 · 破题决策图", "考场遇到构造题：3 秒选中最顺手的破局武器！")
    with s.group("s35v-flow", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16)
        C.add_flow_node_in(g, 436, 178, 408, 66, "读题：先找「操作前后不变」的量", subtitle="奇偶 / 模余数 / 异或 / 黑白染色", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 520, 244, 290, 300, color="#E86CA0", width=2.8)
        C.add_arrow_in(g, 760, 244, 990, 300, color="#10B981", width=2.8)
        M.pill_tag(g, 234, 268, 126, 26, "指标不匹配", tone="pink", size=14.5)
        M.pill_tag(g, 1046, 268, 126, 26, "可能有解", tone="mint", size=14.5)
        C.add_flow_node_in(g, 108, 306, 364, 72, "直接证明并输出 NO", subtitle="同时验证无解条件是否完全充要", tone="pink", title_size=17.5, sub_size=15.5)
        C.add_flow_node_in(g, 808, 306, 364, 72, "尝试三大构造主武器", subtitle="极端原理 / 分组配对 / 归纳积木", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 900, 378, 760, 444, color="#8B5CF6", width=2.6)
        C.add_arrow_in(g, 1080, 378, 1090, 444, color="#F59E0B", width=2.6)
        C.add_flow_node_in(g, 108, 452, 364, 80, "小规模打表 n = 1..5", subtitle="没灵感时爆搜看规律", tone="slate", title_size=17.0, sub_size=15.5)
        C.add_flow_node_in(g, 560, 452, 300, 80, "极值钉边界 + 递归缩维", subtitle="排序双端 / 树上剥叶", tone="violet", title_size=16.5, sub_size=15.5)
        C.add_flow_node_in(g, 892, 452, 286, 80, "写 checker.cpp 对拍", subtitle="随机 1000 组零 WA", tone="amber", title_size=17.0, sub_size=15.5)
    C.add_callout(s, "s35v-call", 64, 598, 1152, 56, "口诀：**「先判死、再打表、抓极端、配校验！」** —— 掌握这八字，CF 构造题再不发怵。", tone="sky", size=18.5)
    M.save_slide(s, 35, "constructive_decision_flow")


def build_vis() -> None:
    slide_04_chessboard_parity_viz()
    slide_06_invariant_state_space_viz()
    slide_08_monovariant_potential_viz()
    slide_09_xor_sum_invariant_viz()
    slide_14_small_n_bruteforce_viz()
    slide_15_split_even_odd_viz()
    slide_17_extremal_max_elem_viz()
    slide_18_extremal_diameter_viz()
    slide_23_greedy_constructive_trace()
    slide_25_inductive_build_f1()
    slide_26_inductive_build_f2()
    slide_31_spj_checker_arch_viz()
    slide_34_constructive_pitfalls_viz()
    slide_35_constructive_decision_flow()
