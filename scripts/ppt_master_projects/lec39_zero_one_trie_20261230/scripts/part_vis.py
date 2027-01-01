"""Visual teaching slides added to Lecture 39 (8 slides -> total 40)."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_04_bit_align_31_viz() -> None:
    s = M.make_slide(4, "02 · 二进制对齐", "为什么所有整数都要从最高位 i = 30 补零对齐？")
    with s.group("s4v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 174, 340, 30, "示例：用 4 位定长展示 3, 5, 6", tone="sky", size=16.0)
        rows = [
            ("3", ["0", "0", "1", "1"], "sky"),
            ("5", ["0", "1", "0", "1"], "violet"),
            ("6", ["0", "1", "1", "0"], "mint"),
        ]
        for r_i, (val, bits, tn) in enumerate(rows):
            y = 232 + r_i * 76
            C.add_chip_in(g, 112, y + 6, 86, 40, f"x = {val}", tone=tn, size=17.0)
            C.add_array_strip_in(g, 240, y, bits, tones=[tn] * 4, cell_w=120, cell_h=50, gap=18, center_in=(240, 560), val_size=21.0)
            C.add_rich_text_in(g, 828, y, 336, "高位在前，低位在后 → 树等深！", size=16.5, color=C.TEXT_SUB, valign="middle", box_h=50, leading=1.0)
        C.add_card_in(g, 112, 470, 1056, 72, tone="amber", radius=12)
        C.add_rich_text_in(g, 136, 470, 1008, "最高位权重 2^{k} > 后面所有低位之和 (2^{k} - 1) → 只要高位能凑出 1，低位全输也稳赚！", size=18.0, bold=True, color="#B45309", align="center", valign="middle", box_h=72, leading=1.0)
    C.add_callout(s, "s4v-call", 64, 598, 1152, 56, "口诀：**「0-1 Trie 从高位往低位建，遇反位就钻，凑出 1 稳赚不赔！」**", tone="sky", size=18.5)
    M.save_slide(s, 4, "bit_align_31_viz")


def slide_06_trie_insert_trace_viz() -> None:
    s = M.make_slide(6, "02 · 插入过程图", "逐个插入 3(011), 5(101), 6(110)：节点编号怎么分配？")
    with s.group("s6v-l", bounds=Rect(64, 150, 580, 424)) as g:
        C.add_card_in(g, 64, 150, 580, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 290, 30, "插入完毕后的 3 位 0-1 Trie", tone="sky", size=16.0)
        M.draw_trie_356(g, 92, 214, step_y=80.0, r=19.0)
    with s.group("s6v-r", bounds=Rect(664, 150, 552, 424)) as g:
        by = M.card_with_badge(g, 664, 150, 552, 424, "插", "节点池 tot 分配轨迹", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 688, by + 18, 504, 240,
            headers=["插入数", "二进制串", "新建节点", "tot 变化"],
            rows=[
                ["3", "0 1 1", "0 → 1 → 2", "0 → 3"],
                ["5", "1 0 1", "1 → 0 → 1", "3 → 6"],
                ["6", "1 1 0", "复用 1，建 1 → 0", "6 → 8"],
            ],
            col_widths=[1.2, 1.5, 2.2, 1.4],
            header_size=16.5, cell_size=16.5,
            aligns=["center"] * 4,
            row_tones=["sky", "violet", "mint"],
        )
        C.add_rich_text_in(g, 688, 476, 504, "共享公共前缀时直接走已有分支，\n绝不重复申请节点！", size=17.5, bold=True, color="#047857", align="center", leading=1.4)
    C.add_callout(s, "s6v-call", 64, 598, 1152, 56, "最多新开 `位宽 × n` 个节点；`int` 范围建议开 `ch[Maxn * 31 + 5][2]`。", tone="mint", size=18.5)
    M.save_slide(s, 6, "trie_insert_trace_viz")


def slide_07_trie_greedy_xor_viz() -> None:
    s = M.make_slide(7, "02 · 查询高亮图", "query(5=101)：绿色箭头一路挑反位，命中 3(011)！")
    with s.group("s7v-l", bounds=Rect(64, 150, 580, 424)) as g:
        C.add_card_in(g, 64, 150, 580, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 310, 30, "颜色图例：绿 = 贪心命中路径", tone="mint", size=16.0)
        M.draw_trie_356(g, 92, 214, hl_edges={("r", "0"), ("0", "01"), ("01", "011")}, step_y=80.0, r=19.0)
    with s.group("s7v-r", bounds=Rect(664, 150, 552, 424)) as g:
        by = M.card_with_badge(g, 664, 150, 552, 424, "贪", "每层唯一规则：优先走 !b", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 688, by + 18, 504, [
            "第 2 位 `b = 1` → 期望 `0`（有！）→ **累加 +4**",
            "第 1 位 `b = 0` → 期望 `1`（有！）→ **累加 +2**",
            "第 0 位 `b = 1` → 期望 `0`（无！）→ 被迫走 `1`（+0）",
        ], size=18.0, bullet_color="#10B981", space_after=18)
        C.add_card_in(g, 688, 444, 504, 92, tone="mint", radius=12)
        C.add_rich_text_in(g, 708, 444, 464, "最终答案：`4 + 2 + 0 = 6`\n（验证：`5 ^ 3 = 6` 为全场最大 √）", size=18.0, bold=True, color="#047857", align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s7v-call", 64, 598, 1152, 56, "如果改为求**最小异或对**，只需把贪心规则反过来：优先走同位 `b`，没有才走 `!b`！", tone="sky", size=18.5)
    M.save_slide(s, 7, "trie_greedy_xor_viz")


def slide_16_tree_xor_lca_cancel_viz() -> None:
    s = M.make_slide(16, "05 · 抵消动画图", "为什么 treePathXor(u, v) 永远等于 d[u] ^ d[v]？")
    with s.group("s16v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_flow_node_in(g, 112, 224, 240, 82, "d[u]（根到 u）", subtitle="= (根→lca) ^ (lca→u)", tone="sky", title_size=18.0, sub_size=15.0)
        C.add_flow_node_in(g, 430, 224, 60, 82, "^", subtitle="", tone="violet", title_size=26.0, sub_size=12.0)
        C.add_flow_node_in(g, 568, 224, 240, 82, "d[v]（根到 v）", subtitle="= (根→lca) ^ (lca→v)", tone="sky", title_size=18.0, sub_size=15.0)
        C.add_arrow_in(g, 816, 265, 868, 265, color="#10B981", width=3.2)
        C.add_flow_node_in(g, 876, 224, 290, 82, "path(u, v)", subtitle="= (lca→u) ^ (lca→v)", tone="mint", title_size=19.0, sub_size=15.5)
        C.add_card_in(g, 112, 366, 1054, 160, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 144, 398, 990, "公共前缀 `(根 → lca)` 被异或了 **整整 2 次**，利用异或自反律 **`P ^ P = 0`** 彻底蒸发！\n因此我们根本不需要写倍增 LCA 或 Tarjan —— 一遍 DFS 算出 `d[1..n]` 直接丢进 P10471 模板！", size=18.5, bold=True, color="#BE2E6B", align="center", leading=1.45)
    C.add_callout(s, "s16v-call", 64, 598, 1152, 56, "顺手记牢：根 `1` 的 `d[1] = 0` 自动被放进 Trie，天然兼容「起点就是根」的路径！", tone="violet", size=18.5)
    M.save_slide(s, 16, "tree_xor_lca_cancel_viz")


def slide_25_dynamic_trie_cnt_f1() -> None:
    s = M.make_slide(25, "07 · 引用计数 (1/2)", "帧 1：插入 3, 5, 6 时沿途每个节点 cnt++")
    with s.group("s25v-l", bounds=Rect(64, 150, 580, 424)) as g:
        C.add_card_in(g, 64, 150, 580, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 310, 30, "存活计数 cnt：当前经过它的数个数", tone="mint", size=16.0)
        M.draw_trie_356(g, 92, 214, show_cnt=True, dead_5=False, step_y=80.0, r=19.0)
    with s.group("s25v-r", bounds=Rect(664, 150, 552, 424)) as g:
        by = M.card_with_badge(g, 664, 150, 552, 424, "1", "插入 update(x, +1)", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 688, by + 18, 504, [
            "节点 `1` 下面挂着 `5` 和 `6`，所以 **`c = 2`**",
            "节点 `0` 下面只挂着 `3`，所以 **`c = 1`**",
            "删除时不需要 free 内存或断开指针！",
            "只要给 `update(x, -1)` 沿途减 1 即可",
        ], size=18.0, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 688, 456, 504, 86, tone="sky", radius=12)
        C.add_rich_text_in(g, 708, 456, 464, "同一份 `update(x, delta)` 同时负责插入 (+1) 与删除 (-1)！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s25v-call", 64, 598, 1152, 56, "核心优势：逻辑删除完全不需要处理复杂的树指针回收，常数极小、零 Bug！", tone="mint", size=18.5)
    M.save_slide(s, 25, "dynamic_trie_cnt_f1")


def slide_26_dynamic_trie_cnt_f2() -> None:
    s = M.make_slide(26, "07 · 引用计数 (2/2)", "帧 2：删除 5 后，灰色虚线分支 cnt=0 自动屏蔽！")
    with s.group("s26v-l", bounds=Rect(64, 150, 580, 424)) as g:
        C.add_card_in(g, 64, 150, 580, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 170, 310, 30, "虚线 = cnt==0（已逻辑删除）", tone="pink", size=16.0)
        M.draw_trie_356(g, 92, 214, hl_edges={("r", "1"), ("1", "11"), ("11", "110")}, show_cnt=True, dead_5=True, step_y=80.0, r=19.0)
    with s.group("s26v-r", bounds=Rect(664, 150, 552, 424)) as g:
        by = M.card_with_badge(g, 664, 150, 552, 424, "2", "query() 生死线判活", tone="pink", accent_top="#E86CA0")
        C.add_bullets_in(g, 688, by + 18, 504, [
            "节点 `1` 的 `cnt` 从 `2` 降为 `1`（因为 `6` 还活着）",
            "节点 `10` 的 `cnt` 变成 **`0`**（已彻底删光）",
            "查反位前必写：`if (ch[p][!b] && cnt[ch[p][!b]] > 0)`",
            "若只写 `if (ch[p][!b])` 会误撞已删的 `5` → WA！",
        ], size=18.0, bullet_color="#E86CA0", space_after=15)
    C.add_callout(s, "s26v-call", 64, 598, 1152, 56, "顺手牢记：CF 706D 集合永远自带 `0`，开局必写 `update(0, 1);` 防止空查询出错！", tone="pink", size=18.5)
    M.save_slide(s, 26, "dynamic_trie_cnt_f2")


def slide_33_trie_memory_calc_viz() -> None:
    s = M.make_slide(33, "09 · 内存预算卡", "考场不踩 MLE：3 秒算清 0-1 Trie 到底吃多少 MB？")
    with s.group("s33v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#F59E0B")
        C.add_table_in(
            g, 96, 194, 1088, 232,
            headers=["题型规模", "单数位宽 B", "数组元素数 n×B", "ch[][2]+cnt[] 内存"],
            rows=[
                ["n = 10^{5}, int", "31 位", "3.1 × 10^{6}", "约 25 MB（无 cnt）/ 37 MB"],
                ["n = 2×10^{5}, int", "30 位", "6.0 × 10^{6}", "约 48 MB / 72 MB"],
                ["n = 10^{5}, long long", "60 位", "6.0 × 10^{6}", "约 48 MB / 72 MB"],
            ],
            col_widths=[2.4, 1.8, 2.5, 3.3],
            header_size=18.0, cell_size=17.5,
            aligns=["center"] * 4,
            row_tones=["mint", "sky", "amber"],
        )
        C.add_card_in(g, 96, 458, 1088, 82, tone="amber", radius=12)
        C.add_rich_text_in(g, 120, 458, 1040, "内存公式：`节点池上限 × (8 字节 ch[][2] + 4 字节 cnt[])`；多测清零只清 `0..tot`，绝不 `memset` 全数组！", size=18.0, bold=True, color="#B45309", align="center", valign="middle", box_h=82, leading=1.0)
    C.add_callout(s, "s33v-call", 64, 598, 1152, 56, "如果题目有 `128 MB` 紧限制且含 `q = 3×10^{5}`，把 `31` 精确缩到题目值域对应的最小位宽 `B`！", tone="amber", size=18.5)
    M.save_slide(s, 33, "trie_memory_calc_viz")


def slide_34_bit_ds_decision_flow() -> None:
    s = M.make_slide(34, "09 · 位运算决策图", "看到异或最值 / 计数题：3 秒选中唯一正确工具！")
    with s.group("s34v-flow", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16)
        C.add_flow_node_in(g, 436, 178, 408, 66, "读题：挑「2 个数」异或还是「任意子集」？", subtitle="先区分两数配对 vs 线性张成", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 520, 244, 290, 300, color="#10B981", width=2.8)
        C.add_arrow_in(g, 760, 244, 990, 300, color="#8B5CF6", width=2.8)
        M.pill_tag(g, 234, 268, 126, 26, "两数配对 / 路径", tone="mint", size=14.5)
        M.pill_tag(g, 1046, 268, 126, 26, "任意子集异或", tone="violet", size=14.5)
        C.add_flow_node_in(g, 108, 306, 364, 72, "是静态全局还是区间 / 动态？", subtitle="决定是否加 cnt[] 或可持久化", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_flow_node_in(g, 808, 306, 364, 72, "异或线性基（XOR Basis）", subtitle="第 60 讲：60 个基底搞定子集最值", tone="violet", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 210, 378, 200, 444, color="#4A90E2", width=2.6)
        C.add_arrow_in(g, 370, 378, 460, 444, color="#F59E0B", width=2.6)
        C.add_flow_node_in(g, 88, 452, 236, 80, "静态 0-1 Trie", subtitle="P10471 / P4551", tone="sky", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 344, 452, 236, 80, "动态 cnt[] Trie", subtitle="CF 706D 逻辑删除", tone="amber", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 628, 452, 260, 80, "可持久化 0-1 Trie", subtitle="第 72 讲：区间 [l, r]", tone="mint", title_size=16.5, sub_size=15.0)
        C.add_flow_node_in(g, 908, 452, 282, 80, "Boruvka + 0-1 Trie", subtitle="第 52 讲：异或完全图 MST", tone="violet", title_size=16.5, sub_size=15.0)
    C.add_callout(s, "s34v-call", 64, 598, 1152, 56, "区分口诀：**「两数配对找 0-1 Trie，任意子集找线性基，区间查询上可持久化！」**", tone="sky", size=18.5)
    M.save_slide(s, 34, "bit_ds_decision_flow")


def build_vis() -> None:
    slide_04_bit_align_31_viz()
    slide_06_trie_insert_trace_viz()
    slide_07_trie_greedy_xor_viz()
    slide_16_tree_xor_lca_cancel_viz()
    slide_25_dynamic_trie_cnt_f1()
    slide_26_dynamic_trie_cnt_f2()
    slide_33_trie_memory_calc_viz()
    slide_34_bit_ds_decision_flow()
