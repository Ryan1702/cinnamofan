"""Visual teaching slides added to Lecture 42 (14 slides -> total 40)."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_04_io_buffer_deadlock_viz() -> None:
    s = M.make_slide(4, "02 · 死锁时序图", "一图看懂 ILE 死锁：消息卡在 OS 管道缓冲区里！")
    with s.group("s4v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_flow_node_in(g, 110, 196, 220, 68, "你的程序", subtitle="sol.cpp", tone="sky", title_size=18.5, sub_size=15.5)
        C.add_flow_node_in(g, 530, 196, 220, 68, "OS 输出缓冲区", subtitle="默认暂存不发出", tone="amber", title_size=18.0, sub_size=15.5)
        C.add_flow_node_in(g, 950, 196, 220, 68, "评测器", subtitle="judge.cpp", tone="violet", title_size=18.5, sub_size=15.5)
        # Step 1: write without flush
        C.add_arrow_in(g, 336, 294, 524, 294, color="#E86CA0", width=2.8)
        M.pill_tag(g, 430, 268, 176, 26, "cout << '? 1 5\\n'", tone="pink", size=14.0)
        C.add_card_in(g, 530, 276, 220, 42, tone="pink", radius=8)
        C.add_rich_text_in(g, 540, 276, 200, "滞留！未送达评测器", size=15.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=42, leading=1.0)
        # Deadlock wait
        C.add_card_in(g, 110, 344, 220, 54, tone="slate", radius=10)
        C.add_rich_text_in(g, 120, 344, 200, "cin >> res;（死等）", size=16.0, bold=True, color=C.TEXT, align="center", valign="middle", box_h=54, leading=1.0)
        C.add_card_in(g, 950, 344, 220, 54, tone="slate", radius=10)
        C.add_rich_text_in(g, 960, 344, 200, "cin >> op;（死等）", size=16.0, bold=True, color=C.TEXT, align="center", valign="middle", box_h=54, leading=1.0)
        # Solution row
        C.add_arrow_in(g, 336, 466, 944, 466, color="#10B981", width=3.4)
        M.pill_tag(g, 640, 438, 300, 28, "加 endl / cout.flush() → 瞬间送达！", tone="mint", size=15.0)
        C.add_rich_text_in(g, 110, 496, 1060, "每次提问后立刻 flush，评测器瞬间收到并回传答案 → 零死锁 AC √", size=18.0, bold=True, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s4v-call", 64, 598, 1152, 56, "记住：判题机显示 **Idleness Limit Exceeded**，99% 就是你漏掉了 `endl` 或 `fflush(stdout)`！", tone="pink", size=18.5)
    M.save_slide(s, 4, "io_buffer_deadlock_viz")


def slide_06_adversary_interactor_viz() -> None:
    s = M.make_slide(6, "02 · 对抗视角", "自适应评测机怎么「耍赖」？永远保留更大候选集！")
    with s.group("s6v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 260, 30, "当前候选区间 [1 .. 100]", tone="sky", size=16.0)
        C.add_flow_node_in(g, 116, 224, 456, 62, "你偏心提问：x >= 20 吗？", subtitle="试图碰运气直接砍掉 80 个数", tone="amber", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 264, 286, 196, 344, color="#CBD5E1", width=2.4)
        C.add_arrow_in(g, 424, 286, 492, 344, color="#E86CA0", width=3.2)
        C.add_flow_node_in(g, 92, 350, 208, 72, "回答「否」", subtitle="剩 19 个（不利于它）", tone="slate", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 388, 350, 208, 72, "回答「是」√", subtitle="剩 81 个（它选这边！）", tone="pink", title_size=17.0, sub_size=15.0)
        C.add_rich_text_in(g, 88, 464, 512, "自适应评测机会**永远选更大的集合**回应你！\n偏心提问只会白白浪费询问次数！", size=17.5, bold=True, color="#BE2E6B", align="center", leading=1.42)
    with s.group("s6v-r", bounds=Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 170, 260, 30, "最优策略：正中切半 mid = 50", tone="mint", size=16.0)
        C.add_flow_node_in(g, 708, 224, 456, 62, "平衡提问：x >= 50 吗？", subtitle="两侧规模几乎完全相等", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 856, 286, 788, 344, color="#10B981", width=2.8)
        C.add_arrow_in(g, 1016, 286, 1084, 344, color="#10B981", width=2.8)
        C.add_flow_node_in(g, 684, 350, 208, 72, "回答「否」", subtitle="最多剩 49 个", tone="mint", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 980, 350, 208, 72, "回答「是」", subtitle="最多剩 51 个", tone="mint", title_size=17.0, sub_size=15.0)
        C.add_rich_text_in(g, 680, 464, 512, "无论评测机怎么耍赖，**最坏剩余都严格 ≤ 半数**！\n这就是对抗最坏情况下的信息论最优解。", size=17.5, bold=True, color="#047857", align="center", leading=1.42)
    C.add_callout(s, "s6v-call", 64, 598, 1152, 56, "口诀：**「设计交互询问时，把两侧可能返回的结果尽量切匀，才能让最坏次数最小！」**", tone="mint", size=18.5)
    M.save_slide(s, 6, "adversary_interactor_viz")


def slide_08_decision_tree_entropy_viz() -> None:
    s = M.make_slide(8, "02 · 决策树证明", "为什么高度 h 的二叉决策树最多区分 2^{h} 个答案？")
    with s.group("s8v-tree", bounds=Rect(64, 150, 620, 424)) as g:
        C.add_card_in(g, 64, 150, 620, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 170, 290, 30, "h = 2 次提问 → 最多 4 个叶子", tone="violet", size=16.0)
        nodes = {
            "q1": (374, 240, "Q1", "violet"),
            "q2": (234, 338, "Q2", "sky"),
            "q3": (514, 338, "Q2", "sky"),
            "a1": (154, 452, "A", "mint"),
            "a2": (314, 452, "B", "mint"),
            "a3": (434, 452, "C", "mint"),
            "a4": (594, 452, "D", "mint"),
        }
        edges = [
            ("q1", "q2", "#8B5CF6", 2.4, None, False),
            ("q1", "q3", "#8B5CF6", 2.4, None, False),
            ("q2", "a1", "#4A90E2", 2.2, None, False),
            ("q2", "a2", "#4A90E2", 2.2, None, False),
            ("q3", "a3", "#4A90E2", 2.2, None, False),
            ("q3", "a4", "#4A90E2", 2.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22.0, size=16.5)
        C.add_rich_text_in(g, 88, 506, 572, "每次「是/否」最多把分支数翻倍：1 → 2 → 4 → ... → 2^{h}", size=17.0, bold=True, color="#6D28D9", align="center", leading=1.0)
    with s.group("s8v-r", bounds=Rect(704, 150, 512, 424)) as g:
        by = M.card_with_badge(g, 704, 150, 512, 424, "查", "常见宇宙规模与下界速查", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 728, by + 18, 464, 240,
            headers=["候选答案数 |Ω|", "K = 2（是非）", "K = 3（三叉）"],
            rows=[
                ["100", "7 次", "5 次"],
                ["1,000", "10 次", "7 次"],
                ["100,000", "17 次", "11 次"],
                ["1,000,000", "20 次", "13 次"],
            ],
            col_widths=[2.0, 1.5, 1.5],
            header_size=16.5, cell_size=16.5,
            aligns=["center", "center", "center"],
            row_tones=["white", "sky", "white", "mint"],
        )
        C.add_rich_text_in(g, 728, 476, 464, "若题目给的预算 **恰等于** `ceil(log_{K}|Ω|)`，\n说明几乎**一次废问都不能有**！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.38)
    C.add_callout(s, "s8v-call", 64, 598, 1152, 56, "如果每次提问能返回 3 种结果（如天平左倾/右倾/平衡），下界立刻降为 `ceil(log_{3}|Ω|)`！", tone="violet", size=18.5)
    M.save_slide(s, 8, "decision_tree_entropy_viz")


def slide_12_binary_narrowing_f1() -> None:
    s = M.make_slide(12, "03 · 二分帧追踪 (1/2)", "区间收窄帧 1：隐藏数 73，从 [1, 100] 问到 mid = 51")
    with s.group("s12v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 174, 320, 30, "第 1 问：l=1, r=100 → mid = 51", tone="sky", size=16.0)
        g.rect(108, 250, 1064, 48, rx=10, fill="#F1F5F9", stroke="#94A3B8", stroke_width=1.6)
        g.rect(640, 250, 532, 48, rx=10, fill="#DCFCE7", stroke="#10B981", stroke_width=2.6)
        C.add_rich_text_in(g, 108, 250, 532, "淘汰 [1 .. 50]", size=18.0, bold=True, color="#64748B", align="center", valign="middle", box_h=48, leading=1.0)
        C.add_rich_text_in(g, 640, 250, 532, "保留 [51 .. 100]（含 73）", size=18.0, bold=True, color="#047857", align="center", valign="middle", box_h=48, leading=1.0)
        C.add_card_in(g, 108, 344, 1064, 180, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_bullets_in(g, 136, 368, 1008, [
            "输出 `51` + `endl` → 评测器返回 `>=`（因为 `73 >= 51`）",
            "更新左端点：`l = mid = 51`，区间长度从 `100` 骤减到 **`50`**（+1 bit 信息！）",
            "下一问继续在 `[51, 100]` 里取 `mid = (51 + 100 + 1) >> 1 = 76`",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
    C.add_callout(s, "s12v-call", 64, 598, 1152, 56, "每次提问都精确榨出 **1 bit** 信息：100 → 50 → 25 → 13 → 7 → 4 → 2 → 1（仅 7 次）！", tone="sky", size=18.5)
    M.save_slide(s, 12, "binary_narrowing_f1")


def slide_13_binary_narrowing_f2() -> None:
    s = M.make_slide(13, "03 · 二分帧追踪 (2/2)", "区间收窄帧 2：mid = 76 返回 <，保留 [51, 75]！")
    with s.group("s13v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 320, 30, "第 2 问：l=51, r=100 → mid = 76", tone="mint", size=16.0)
        g.rect(108, 250, 1064, 48, rx=10, fill="#F1F5F9", stroke="#CBD5E1", stroke_width=1.4)
        g.rect(640, 250, 266, 48, rx=10, fill="#DCFCE7", stroke="#10B981", stroke_width=2.6)
        C.add_rich_text_in(g, 108, 250, 532, "已淘汰 [1..50]", size=17.0, color="#94A3B8", align="center", valign="middle", box_h=48, leading=1.0)
        C.add_rich_text_in(g, 640, 250, 266, "保留 [51..75]", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=48, leading=1.0)
        C.add_rich_text_in(g, 906, 250, 266, "淘汰 [76..100]", size=17.0, bold=True, color="#64748B", align="center", valign="middle", box_h=48, leading=1.0)
        C.add_card_in(g, 108, 344, 1064, 180, tone="mint", radius=14, accent_left="#10B981")
        C.add_bullets_in(g, 136, 368, 1008, [
            "输出 `76` + `endl` → 评测器返回 `<`（因为 `73 < 76`）",
            "更新右端点：`r = mid - 1 = 75`，候选区间再砍一半到 **`25`**！",
            "收官条件：`while (l < r)` 结束时必有 `l == r == x`，输出 `! l` 并 `endl`！",
        ], size=18.5, bullet_color="#10B981", space_after=14)
    C.add_callout(s, "s13v-call", 64, 598, 1152, 56, "注意细节：每次返回 `<` 都是 `r = mid - 1`；返回 `>=` 都是 `l = mid`（配 `+1` 向上取整）！", tone="mint", size=18.5)
    M.save_slide(s, 13, "binary_narrowing_f2")


def slide_16_cf1486_case_split_viz() -> None:
    s = M.make_slide(16, "04 · 方向判定图", "CF 1486C2 破局一问：s = ask(1, n) 后怎么判左右？")
    with s.group("s16v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_array_strip_in(
            g, 128, 206, ["3", "1", "7", "4", "9(max)", "2", "8(s)", "5"],
            indices=["1", "2", "3", "4", "5", "6", "7", "8"],
            tones=["slate", "slate", "slate", "slate", "mint", "slate", "violet", "slate"],
            cell_w=112, cell_h=58, gap=14, center_in=(128, 1024), val_size=17.0,
        )
        g.rect(144, 294, 868, 10, rx=5, fill="#4A90E2")
        C.add_rich_text_in(g, 144, 310, 868, "第 2 问：ask(1, s=7) → 同时包含 9(max) 和 8(s)，所以必返回 7 (s)！", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_card_in(g, 128, 368, 496, 156, tone="mint", radius=14, accent_top="#10B981")
        C.add_rich_text_in(g, 152, 392, 448, "情况 A：s != 1 且 ask(1, s) == s", size=18.5, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 152, 434, 448, "说明最大值 `p` 必藏在左侧 **`[1, s - 1]`**！\n随后在左侧做「靠右端固定 `s`」二分。", size=17.5, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 656, 368, 496, 156, tone="violet", radius=14, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 680, 392, 448, "情况 B：s == 1 或 ask(1, s) != s", size=18.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 680, 434, 448, "说明最大值 `p` 必藏在右侧 **`[s + 1, n]`**！\n随后在右侧做「靠左端固定 `s`」二分。", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s16v-call", 64, 598, 1152, 56, "仅仅 2 次询问就彻底锁定了方向，剩下 `10^{5}` 规模只需最多 **17 次**二分！", tone="violet", size=18.5)
    M.save_slide(s, 16, "cf1486_case_split_viz")


def slide_17_cf1486_left_trace() -> None:
    s = M.make_slide(17, "04 · 左侧二分轨迹", "固定右端 s = 7：逐步锁定最大值下标 p = 5！")
    with s.group("s17v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 96, 186, 1088, 286,
            headers=["轮次", "当前区间 [l, r]", "mid=(l+r+1)/2", "询问 ask(mid, 7)", "返回值", "区间更新"],
            rows=[
                ["1", "[1, 6]", "4", "ask(4, 7)", "7 (== s!)", "含 max → l = 4"],
                ["2", "[4, 6]", "5", "ask(5, 7)", "7 (== s!)", "含 max → l = 5"],
                ["3", "[5, 6]", "6", "ask(6, 7)", "6 (!= s)", "不含 max → r = 5"],
                ["终", "[5, 5]", "—", "结束循环！", "—", "答案 p = 5 √"],
            ],
            col_widths=[0.9, 1.8, 1.8, 2.0, 1.6, 2.4],
            header_size=17.0, cell_size=17.0,
            aligns=["center", "center", "center", "center", "center", "center"],
            row_tones=["sky", "sky", "pink", "mint"],
        )
        C.add_rich_text_in(g, 96, 498, 1088, "加上开局 `ask(1, 8)` 和判向 `ask(1, 7)`，总计仅 **5 次询问** 精准锁定下标 `5`（值 `9`）！", size=18.0, bold=True, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s17v-call", 64, 598, 1152, 56, "关键不变量：任何时刻区间 `[l, r]` 都保证包含全局最大值 `p`！", tone="sky", size=18.5)
    M.save_slide(s, 17, "cf1486_left_trace")


def slide_18_cf1486_right_trace() -> None:
    s = M.make_slide(18, "04 · 右侧二分镜像", "固定左端 s：右侧分支 [s+1, n] 怎么镜像二分？")
    with s.group("s18v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_array_strip_in(
            g, 160, 210, ["s(次大)", "...", "mid", "...", "p(最大)", "...", "n"],
            tones=["violet", "slate", "sky", "mint", "mint", "slate", "slate"],
            cell_w=122, cell_h=56, gap=14, center_in=(160, 960), val_size=17.0,
        )
        C.add_card_in(g, 128, 304, 496, 224, tone="mint", radius=14, accent_top="#10B981")
        C.add_rich_text_in(g, 152, 328, 448, "当 ask(s, mid) == s", size=19.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 152, 376, 448, "说明 `[s, mid]` 已经包住了最大 `p`！\n→ **`r = mid`**（向右端收紧）\n\n配合：`mid = (l + r) >> 1;`（向下取整）", size=17.5, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 656, 304, 496, 224, tone="pink", radius=14, accent_top="#E86CA0")
        C.add_rich_text_in(g, 680, 328, 448, "当 ask(s, mid) != s", size=19.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 680, 376, 448, "说明 `p` 还在 `mid` 的更右边！\n→ **`l = mid + 1`**（向右跳过）\n\n保障：`s < l ≤ mid ≤ r` 绝不问 `(s, s)`！", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s18v-call", 64, 598, 1152, 56, "左右两分支完全对称：左靠 `r = s-1` 找**最右**含 `p` 点；右靠 `l = s+1` 找**最左**含 `p` 点！", tone="violet", size=18.5)
    M.save_slide(s, 18, "cf1486_right_trace")


def slide_24_xor_query_graph_viz() -> None:
    s = M.make_slide(24, "05 · 常用交互模型", "异或 / 加法恢复隐藏数组：星形生成树只需 n-1 问！")
    with s.group("s24v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 290, 30, "以节点 1 为根的星形询问树", tone="mint", size=16.0)
        nodes = {
            "1": (344, 344, "1", "violet"),
            "2": (184, 256, "2", "sky"),
            "3": (504, 256, "3", "sky"),
            "4": (184, 444, "4", "sky"),
            "5": (504, 444, "5", "sky"),
        }
        edges = [
            ("1", "2", "#10B981", 2.8, None, False),
            ("1", "3", "#10B981", 2.8, None, False),
            ("1", "4", "#10B981", 2.8, None, False),
            ("1", "5", "#10B981", 2.8, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=24.0, size=18.0)
        M.pill_tag(g, 344, 514, 320, 28, "问 (1,2), (1,3), (1,4), (1,5) 共 n-1 次", tone="mint", size=14.5)
    with s.group("s24v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "解", "再多 1 问或利用排列性质定根！", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 680, by + 16, 512, [
            "问 `x[i] = a[1] ^ a[i]`（共 `n - 1` 次）",
            "一旦知道 `a[1]`，其余全为 **`a[i] = a[1] ^ x[i]`**",
            "若题目还允许问 `a[2] ^ a[3]` 或 `a[1] + a[2]`，联立即可解出全部 `a[i]`！",
            "图论直觉：只要询问边连成一棵**生成树**，所有点权相对值全部锁定！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=15)
    C.add_callout(s, "s24v-call", 64, 598, 1152, 56, "拓展：如果是「给 `a[i] + a[j]` 恢复 3 个数」，只需 `n` 次询问：`(1,2), (2,3), (1,3)` 解方程定 `a[1]`！", tone="mint", size=18.0)
    M.save_slide(s, 24, "xor_query_graph_viz")


def slide_30_local_pipe_arch_viz() -> None:
    s = M.make_slide(30, "05 · 联调架构图", "双向管道数据流：为什么必须用 stderr 打印判决？")
    with s.group("s30v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_flow_node_in(g, 110, 232, 260, 112, "sol.cpp", subtitle="读 stdin · 写 stdout", tone="sky", title_size=21.0, sub_size=16.5)
        C.add_flow_node_in(g, 510, 232, 260, 112, "管道转发脚本", subtitle="逐行转发 + 立即 flush", tone="amber", title_size=19.5, sub_size=16.0)
        C.add_flow_node_in(g, 910, 232, 260, 112, "judge.cpp", subtitle="验合法性 · 计次数", tone="violet", title_size=21.0, sub_size=16.5)
        C.add_arrow_in(g, 376, 264, 504, 264, color=C.PRIMARY, width=2.8)
        C.add_arrow_in(g, 776, 264, 904, 264, color=C.PRIMARY, width=2.8)
        M.pill_tag(g, 640, 200, 180, 26, "提问：? l r", tone="sky", size=14.5)
        C.add_arrow_in(g, 904, 314, 776, 314, color="#8B5CF6", width=2.8)
        C.add_arrow_in(g, 504, 314, 376, 314, color="#8B5CF6", width=2.8)
        M.pill_tag(g, 640, 368, 180, 26, "回答：pos", tone="violet", size=14.5)
        C.add_arrow_in(g, 1040, 350, 1040, 428, color="#10B981", width=3.0)
        C.add_card_in(g, 760, 434, 410, 96, tone="mint", radius=14)
        C.add_rich_text_in(g, 780, 434, 370, "终端屏幕（独立 stderr 通道）\nAC in 5 queries / WA: bad query", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=96, leading=1.38)
        C.add_card_in(g, 110, 434, 600, 96, tone="slate", radius=14)
        C.add_rich_text_in(g, 134, 434, 552, "stdout 与 stdin 已互相接通，只有把调试信息与判决\n输出到 `cerr`（stderr），才不会污染交互协议！", size=17.0, color=C.TEXT, align="center", valign="middle", box_h=96, leading=1.38)
    C.add_callout(s, "s30v-call", 64, 598, 1152, 56, "省时技巧：提交到 CF 前记得把自己的 `cerr` 调试输出注释掉，避免输出过大拖慢运行！", tone="amber", size=18.5)
    M.save_slide(s, 30, "local_pipe_arch_viz")


def slide_32_query_budget_table_viz() -> None:
    s = M.make_slide(32, "06 · 预算反推表", "考场看询问上限，一秒猜出命题人的标准做法！")
    with s.group("s32v-tbl", bounds=Rect(64, 152, 1152, 420)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 420,
            headers=["题目给的询问上限 Q", "强力信号与算法提示", "典型例题方向"],
            rows=[
                ["Q ≤ ceil(log_{2} n)", "纯二分查找，每问必须精准切半", "猜数、找零点、单峰二分"],
                ["Q ≤ 2 · ceil(log_{2} n)", "两阶段二分（如先定区间再定位）", "CF 1486C1 宽松版"],
                ["Q = n - 1", "线性扫描 / 星形生成树（如 xor 1..i）", "逐个测相对关系恢复数组"],
                ["Q = 2n", "每个元素正反各问一次或成对淘汰", "找最大值 + 最小值、构造"],
                ["Q = ceil(log_{3} n)", "三叉分组（每次区分 3 种返回状态）", "天平称假币、三分定位"],
            ],
            col_widths=[2.6, 4.2, 3.2],
            header_size=18.0, cell_size=17.5,
            aligns=["center", "start", "start"],
            row_tones=["sky", "violet", "mint", "amber", "pink"],
        )
    C.add_callout(s, "s32v-call", 64, 598, 1152, 56, "做交互题第一习惯：把询问上限 `Q` 用红笔圈出来，它就是命题人白送给你的最大提示！", tone="sky", size=18.5)
    M.save_slide(s, 32, "query_budget_table_viz")


def slide_33_interactive_pitfalls_viz() -> None:
    s = M.make_slide(33, "06 · 四大陷阱总览", "提交前 10 秒必查：交互题零低级失误四宫格")
    with s.group("s33v-grid", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("1 · 忘记 flush", "只写 '\\n' 不刷缓冲区\n必触发 ILE 死锁！\n→ 改用 endl / flush", "pink"),
            ("2 · 混用两套流", "关同步后混用 printf/cin\n导致输入输出顺序错乱！\n→ 全程纯 cin/cout", "amber"),
            ("3 · 漏判超限 -1", "收到评测机 -1 仍继续循环\n导致超时或运行时错误！\n→ 收到 -1 立刻 exit(0)", "violet"),
            ("4 · 答完不退出", "输出 ! ans 后未 return 0\n多余输出被判定为 WA！\n→ 回答后立刻终止", "sky"),
        ]
        cw, ch = 564, 198
        for idx, (tt, body, tn) in enumerate(specs):
            x = 64 + (idx % 2) * (cw + 24)
            y = 152 + (idx // 2) * (ch + 26)
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=16, accent_left=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 24, y + 18, 224, 30, tt, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 24, y + 66, cw - 48, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s33v-call", 64, 598, 1152, 56, "四条全部勾选绿色 √ 再点击 Submit，交互题一次 AC 率直接拉满！", tone="mint", size=18.5)
    M.save_slide(s, 33, "interactive_pitfalls_viz")


def slide_34_tree_interactive_centroid_viz() -> None:
    s = M.make_slide(34, "06 · 树上交互直觉", "进阶预告：在隐藏的树上怎样 O(log n) 找特殊点？")
    with s.group("s34v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 170, 290, 30, "找重心 c：每问至少砍掉一半节点", tone="violet", size=16.0)
        nodes = {
            "c": (344, 316, "c", "violet"),
            "1": (194, 244, "1", "slate"),
            "2": (494, 244, "2", "slate"),
            "3": (204, 418, "3", "mint"),
            "4": (484, 418, "4", "slate"),
            "5": (134, 502, "5", "mint"),
            "6": (274, 502, "6", "mint"),
        }
        edges = [
            ("c", "1", "#CBD5E1", 2.4, None, False),
            ("c", "2", "#CBD5E1", 2.4, None, False),
            ("c", "3", "#10B981", 3.2, None, False),
            ("c", "4", "#CBD5E1", 2.4, None, False),
            ("3", "5", "#10B981", 3.0, None, False),
            ("3", "6", "#10B981", 3.0, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=20.0, size=16.5)
    with s.group("s34v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "树", "树上「切半」的两大经典套路", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 680, by + 16, 512, [
            "**距离询问 `dist(u, v)`**：先问任意点最远点找直径端点，再按深度定位！",
            "**重心点分交互**：选当前连通块重心 `c`，每问一次砍掉 ≥ `n/2` 节点！",
            "**总询问轮次**：严格 ≤ `ceil(log_{2} n)` 次（与数组二分完全同构！）",
        ], size=18.0, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 680, 448, 512, 92, tone="sky", radius=12)
        C.add_rich_text_in(g, 700, 448, 472, "数组上二分找 `mid`；树上二分找**重心 `c`**！\n核心思想永远是「让最坏子问题缩半」。", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s34v-call", 64, 598, 1152, 56, "从数组二分到树上重心二分，本质都是同一条信息论公理：**最大化单问最坏信息增益！**", tone="violet", size=18.5)
    M.save_slide(s, 34, "tree_interactive_centroid_viz")


def slide_35_interactive_decision_flow() -> None:
    s = M.make_slide(35, "06 · 策略决策图", "考场拿到交互题：3 秒选中切半武器与调试方案！")
    with s.group("s35v-flow", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16)
        C.add_flow_node_in(g, 436, 178, 408, 66, "读题：上限 Q 是 log 级还是线性 n 级？", subtitle="先用 ceil(log_{K}|Ω|) 核对紧度", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 520, 244, 290, 300, color="#4A90E2", width=2.8)
        C.add_arrow_in(g, 760, 244, 990, 300, color="#10B981", width=2.8)
        M.pill_tag(g, 234, 268, 126, 26, "Q 为 log n 级", tone="sky", size=14.5)
        M.pill_tag(g, 1046, 268, 126, 26, "Q 为 n 或 2n", tone="mint", size=14.5)
        C.add_flow_node_in(g, 108, 306, 364, 72, "二分 / 三分 / 树重心切半", subtitle="保证每问最坏情况缩小一半", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_flow_node_in(g, 808, 306, 364, 72, "差分 / 异或生成树恢复", subtitle="固定基准点问 n-1 条星形边", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 290, 378, 290, 444, color="#4A90E2", width=2.6)
        C.add_arrow_in(g, 990, 378, 990, 444, color="#10B981", width=2.6)
        C.add_flow_node_in(g, 108, 452, 364, 80, "核对 mid 取整与边界", subtitle="l=mid 配 +1 · 防 ask(s, s)", tone="violet", title_size=17.0, sub_size=15.5)
        C.add_flow_node_in(g, 808, 452, 364, 80, "本机 judge.cpp + Python 管道", subtitle="测完边界 s=1, s=n, n=2 再交", tone="amber", title_size=17.0, sub_size=15.5)
    C.add_callout(s, "s35v-call", 64, 598, 1152, 56, "交互题铁律：写好 `ask()`、配好 `endl`、测过 `judge.cpp` —— 三步保你稳稳零罚时 AC！", tone="mint", size=18.5)
    M.save_slide(s, 35, "interactive_decision_flow")


def build_vis() -> None:
    slide_04_io_buffer_deadlock_viz()
    slide_06_adversary_interactor_viz()
    slide_08_decision_tree_entropy_viz()
    slide_12_binary_narrowing_f1()
    slide_13_binary_narrowing_f2()
    slide_16_cf1486_case_split_viz()
    slide_17_cf1486_left_trace()
    slide_18_cf1486_right_trace()
    slide_24_xor_query_graph_viz()
    slide_30_local_pipe_arch_viz()
    slide_32_query_budget_table_viz()
    slide_33_interactive_pitfalls_viz()
    slide_34_tree_interactive_centroid_viz()
    slide_35_interactive_decision_flow()
