"""Visual teaching slides added to Lecture 43 (10 slides -> total 40)."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _draw_domino_grid(g, ox: float, oy: float, cs: float, state_grid: list[list[tuple[str, str]]], contour_pts: list[tuple[int, int]]) -> None:
    gap = 4.0
    for r, row in enumerate(state_grid):
        for c, (lbl, tn) in enumerate(row):
            x = ox + c * (cs + gap)
            y = oy + r * (cs + gap)
            C.add_card_in(g, x, y, cs, cs, tone=tn, radius=7)
            C.add_rich_text_in(g, x, y, cs, lbl, size=15.5, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=cs, leading=1.0)
    if contour_pts:
        d = "M " + " L ".join(f"{ox + c * (cs + gap) - 2:.1f},{oy + r * (cs + gap) - 2:.1f}" for r, c in contour_pts)
        g.path(d, fill="none", stroke="#E86CA0", stroke_width=4.0)


def slide_03_bitmask_ops_cheat_viz() -> None:
    s = M.make_slide(3, "02 · 位运算速查图", "一行二进制条带秒懂状压 4 大高频位操作")
    with s.group("s3v-top", bounds=Rect(64, 150, 1152, 212)) as g:
        C.add_card_in(g, 64, 150, 1152, 212, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 290, 30, "示例状态 mask = 10101 (2) = 21", tone="sky", size=16.0)
        C.add_array_strip_in(
            g, 118, 224, ["1", "0", "1", "0", "1"],
            indices=["bit 4", "bit 3", "bit 2", "bit 1", "bit 0"],
            tones=["sky", "slate", "sky", "slate", "sky"],
            cell_w=112, cell_h=54, gap=14, center_in=(118, 620), val_size=21.0,
        )
        C.add_rich_text_in(g, 760, 218, 430, "移位后错开 1 位：`mask << 1 = 101010`\n逐位 `&` 全是 `0` → **无相邻的 1** √", size=17.5, bold=True, color="#047857", leading=1.42)
        C.add_rich_text_in(g, 88, 320, 1104, "第 i 位 = 1 表示选中该元素/格子；第 i 位 = 0 表示空置或未访问。", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s3v-cards", bounds=Rect(64, 384, 1152, 190)) as g:
        specs = [
            ("查询第 i 位", "mask & (1 << i)", "非 0 表示已选", "sky"),
            ("置位（选 i）", "mask | (1 << i)", "确保第 i 位变 1", "mint"),
            ("翻转（切换 i）", "mask ^ (1 << i)", "0 变 1，1 变 0", "violet"),
            ("相邻冲突检测", "mask & (mask << 1)", "== 0 才无相邻", "pink"),
        ]
        cw = (1152 - 54) / 4.0
        for i, (tt, expr, desc, tn) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 384, cw, 190, tone="white", radius=14, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 16, 404, cw - 32, 28, tt, tone=tn, size=15.5)
            C.add_rich_text_in(g, x + 12, 456, cw - 24, f"`{expr}`", size=16.5, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, x + 12, 510, cw - 24, desc, size=16.0, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s3v-call", 64, 598, 1152, 56, "肌肉记忆：C++ 里 `==` 和 `!=` 优先级高于 `&`，**判 0 永远写成 `(mask & x) == 0`！**", tone="pink", size=18.5)
    M.save_slide(s, 3, "bitmask_ops_cheat_viz")


def slide_05_subset_enum_3n_viz() -> None:
    s = M.make_slide(5, "02 · O(3^{n}) 图解", "每位独立 3 选 1：直观秒懂为什么总枚举量是 3^{n}")
    with s.group("s5v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 310, 30, "枚举 m = 1011 的所有非空子集 s", tone="sky", size=16.0)
        C.add_table_in(
            g, 88, 222, 512, 260,
            headers=["子集 s（二进制）", "下一步 (s-1) & m", "补集 m ^ s"],
            rows=[
                ["1011", "1010 & 1011 = 1010", "0000"],
                ["1010", "1001 & 1011 = 1001", "0001"],
                ["1001", "1000 & 1011 = 1000", "0010"],
                ["1000", "0111 & 1011 = 0011", "0011"],
                ["0011 → 0010 → 0001", "每次严格变小不漏项", "一一对应"],
            ],
            col_widths=[2.0, 2.5, 1.5],
            header_size=16.0, cell_size=16.0,
            aligns=["center", "center", "center"],
            row_tones=["sky", "white", "sky", "white", "mint"],
        )
        C.add_rich_text_in(g, 88, 502, 512, "m 有 k=3 个 1，恰好产生 `2^{3} - 1 = 7` 个非空子集！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    with s.group("s5v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "3", "对每一位，只有 3 种归属状态", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 680, by + 18, 512, 220,
            headers=["状态编号", "在 m 里吗？", "在子集 s 里吗？", "颜色标记"],
            rows=[
                ["0", "不在", "不在", "灰（忽略）"],
                ["1", "在", "不在（留给补集）", "蓝（m^s）"],
                ["2", "在", "在（选进子集）", "绿（s）"],
            ],
            col_widths=[1.1, 1.4, 2.0, 1.5],
            header_size=16.5, cell_size=16.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "sky", "mint"],
        )
        C.add_card_in(g, 680, 444, 512, 98, tone="violet", radius=12)
        C.add_rich_text_in(g, 700, 444, 472, "n 位独立 3 选 1 → 总 pair `(m, s)` 数精确等于 **`3^{n}`**\n（不是 `2^{n} × 2^{n} = 4^{n}`！）", size=17.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=98, leading=1.4)
    C.add_callout(s, "s5v-call", 64, 598, 1152, 56, "结论：当 `n ≤ 15` 时 `3^{15} = 1.43 × 10^{7}` 可 0.1s 跑完；`n = 16` 约 `4.3 × 10^{7}` 需谨慎卡常！", tone="mint", size=18.5)
    M.save_slide(s, 5, "subset_enum_3n_viz")


def slide_18_row_vs_profile_compare() -> None:
    s = M.make_slide(18, "05 · 维度对比图", "逐行枚举 vs 轮廓线逐格：省掉的那一维到底去哪了？")
    with s.group("s18v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 170, 290, 30, "逐行状压：一次跳一整行", tone="pink", size=16.0)
        C.add_array_strip_in(g, 116, 224, ["a", "b", "c", "d", "e"], tones=["pink"] * 5, cell_w=78, cell_h=52, gap=8, center_in=(116, 456))
        C.add_arrow_in(g, 344, 286, 344, 336, color="#E86CA0", width=3.0)
        M.pill_tag(g, 444, 311, 148, 26, "枚举 2^{m} 次", tone="pink", size=14.5)
        C.add_array_strip_in(g, 116, 346, ["x", "y", "z", "w", "t"], tones=["slate"] * 5, cell_w=78, cell_h=52, gap=8, center_in=(116, 456))
        C.add_rich_text_in(g, 88, 438, 512, "每行必须两两配对 `(prev, cur)`\n状态转移边数：`O(n × 4^{m})`", size=18.0, bold=True, color="#BE2E6B", align="center", leading=1.42)
        C.add_chip_in(g, 144, 516, 400, 34, "m = 11 时约 4.6 × 10^{7} 次/行 → 太慢", tone="pink", size=15.5)
    with s.group("s18v-r", bounds=Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 170, 290, 30, "轮廓线 DP：每次只推 1 格", tone="mint", size=16.0)
        grid = [
            [("1", "sky"), ("1", "sky"), ("上", "sky"), ("1", "violet"), ("0", "violet")],
            [("0", "amber"), ("左", "pink"), ("?", "mint"), ("·", "white"), ("·", "white")],
        ]
        _draw_domino_grid(g, 766, 232, 64, grid, [(2, 0), (2, 2), (1, 2), (1, 5)])
        C.add_rich_text_in(g, 680, 408, 512, "每个状态只需尝试 **3 种局部摆法**\n（竖放 / 留空 / 横放），单格 `O(1)` 转移！\n总复杂度骤降至 **`O(n × m × 2^{m})`**", size=18.0, bold=True, color="#047857", align="center", leading=1.42)
        C.add_chip_in(g, 736, 516, 400, 34, "m = 11 时仅约 2.5 × 10^{5} → 快 180×", tone="mint", size=15.5)
    C.add_callout(s, "s18v-call", 64, 598, 1152, 56, "省维本质：把「整行同步变化」拆成「锯齿轮廓线一次挪 1 格」，指数底数从 4 降到 2！", tone="mint", size=18.5)
    M.save_slide(s, 18, "row_vs_profile_compare")


def slide_21_profile_step_f1() -> None:
    s = M.make_slide(21, "05 · 骨牌三帧 (1/3)", "帧 1：正上方为空 (bit j = 0) → 必须竖放填坑！")
    with s.group("s21v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 170, 290, 30, "决策前：上方 (i-1, j) 是空的 0", tone="pink", size=16.0)
        grid = [
            [("1", "sky"), ("1", "sky"), ("0!", "pink"), ("1", "violet")],
            [("1", "amber"), ("1", "amber"), ("?", "mint"), ("·", "white")],
        ]
        _draw_domino_grid(g, 198, 240, 74, grid, [(2, 0), (2, 2), (1, 2), (1, 4)])
        C.add_rich_text_in(g, 88, 434, 512, "一旦错过 `(i, j)`，再也没有别的骨牌能盖住正上方那个 `0` 了！", size=17.5, color="#BE2E6B", bold=True, align="center", leading=1.4)
    with s.group("s21v-r", bounds=Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 170, 290, 30, "动作：竖放 1×2 骨牌 → bit j 置 1", tone="mint", size=16.0)
        grid2 = [
            [("1", "sky"), ("1", "sky"), ("竖", "pink"), ("1", "violet")],
            [("1", "amber"), ("1", "amber"), ("竖", "pink"), ("·", "white")],
        ]
        _draw_domino_grid(g, 790, 240, 74, grid2, [(2, 0), (2, 3), (1, 3), (1, 4)])
        C.add_card_in(g, 680, 434, 512, 92, tone="pink", radius=12)
        C.add_rich_text_in(g, 700, 434, 472, "唯一转移：`dp[cur][s | (1 << j)] += v;`\n轮廓线向右推进 1 格，上方空洞彻底补齐！", size=17.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=92, leading=1.4)
    C.add_callout(s, "s21v-call", 64, 598, 1152, 56, "口诀：**「上空必竖放」**——没有任何选择余地，直接 `s | (1 << j)`！", tone="pink", size=18.5)
    M.save_slide(s, 21, "profile_step_f1")


def slide_22_profile_step_f2() -> None:
    s = M.make_slide(22, "05 · 骨牌三帧 (2/3)", "帧 2：正上方已满 (bit j = 1) → 选择留空不放！")
    with s.group("s22v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 290, 30, "决策前：上方 (i-1, j) 已覆盖 1", tone="sky", size=16.0)
        grid = [
            [("1", "sky"), ("1", "sky"), ("1", "sky"), ("1", "violet")],
            [("1", "amber"), ("1", "amber"), ("?", "mint"), ("·", "white")],
        ]
        _draw_domino_grid(g, 198, 240, 74, grid, [(2, 0), (2, 2), (1, 2), (1, 4)])
        C.add_rich_text_in(g, 88, 434, 512, "上方已安全封口，当前格 `(i, j)` 可以先空着，等后面的格子来补！", size=17.5, color=C.PRIMARY_DARK, bold=True, align="center", leading=1.4)
    with s.group("s22v-r", bounds=Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 680, 170, 290, 30, "动作：不放骨牌 → bit j 翻为 0", tone="sky", size=16.0)
        grid2 = [
            [("1", "sky"), ("1", "sky"), ("1", "sky"), ("1", "violet")],
            [("1", "amber"), ("1", "amber"), ("0", "white"), ("·", "white")],
        ]
        _draw_domino_grid(g, 790, 240, 74, grid2, [(2, 0), (2, 3), (1, 3), (1, 4)])
        C.add_card_in(g, 680, 434, 512, 92, tone="sky", radius=12)
        C.add_rich_text_in(g, 700, 434, 472, "转移：`dp[cur][s ^ (1 << j)] += v;`\n（把本是 `1` 的第 `j` 位翻成 `0`，留待后续横/竖补！）", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=92, leading=1.4)
    C.add_callout(s, "s22v-call", 64, 598, 1152, 56, "注意：只有正上方是 `1` 时才允许留空，因此 `s ^ (1 << j)` 等价于清零 bit `j`！", tone="sky", size=18.5)
    M.save_slide(s, 22, "profile_step_f2")


def slide_23_profile_step_f3() -> None:
    s = M.make_slide(23, "05 · 骨牌三帧 (3/3)", "帧 3：上满且左空 → 横放 1×2 骨牌一次填平两格！")
    with s.group("s23v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 310, 30, "条件：j>0 且 上=1 且 左=0", tone="mint", size=16.0)
        grid = [
            [("1", "sky"), ("1", "sky"), ("1", "sky"), ("1", "violet")],
            [("1", "amber"), ("0!", "pink"), ("?", "mint"), ("·", "white")],
        ]
        _draw_domino_grid(g, 198, 240, 74, grid, [(2, 0), (2, 2), (1, 2), (1, 4)])
        C.add_rich_text_in(g, 88, 434, 512, "左邻 `(i, j-1)` 正空着！横放一块 `1×2` 骨牌刚好同时填满左格与当前格！", size=17.5, color="#047857", bold=True, align="center", leading=1.4)
    with s.group("s23v-r", bounds=Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 170, 310, 30, "动作：横放骨牌 → bit j-1 置 1", tone="mint", size=16.0)
        grid2 = [
            [("1", "sky"), ("1", "sky"), ("1", "sky"), ("1", "violet")],
            [("1", "amber"), ("横", "mint"), ("横", "mint"), ("·", "white")],
        ]
        _draw_domino_grid(g, 790, 240, 74, grid2, [(2, 0), (2, 3), (1, 3), (1, 4)])
        C.add_card_in(g, 680, 434, 512, 92, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, 434, 472, "转移：`dp[cur][s | (1 << (j - 1))] += v;`\n（bit `j` 本来就是 `1`，两位同时变 `1`！）", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=92, leading=1.4)
    C.add_callout(s, "s23v-call", 64, 598, 1152, 56, "三帧合璧：竖放 / 留空 / 横放 100% 互斥且穷尽，绝不重复、绝不遗漏！", tone="mint", size=18.5)
    M.save_slide(s, 23, "profile_step_f3")


def slide_24_rolling_array_viz() -> None:
    s = M.make_slide(24, "05 · 滚动数组图解", "cur ^= 1 双行缓冲：32 KB 装下整个 100×11 棋盘！")
    with s.group("s24v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 174, 320, 30, "只需两行交替读写（pre = cur ^ 1）", tone="violet", size=16.0)
        C.add_card_in(g, 116, 240, 440, 110, tone="sky", radius=14, border_w=2.0)
        C.add_rich_text_in(g, 140, 256, 392, "dp[0][0 .. full - 1]", size=20.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 140, 294, 392, "上一格（只读）：提供所有合法来源状态 v", size=16.5, color=C.TEXT, align="center", leading=1.0)
        C.add_arrow_in(g, 568, 276, 712, 276, color="#8B5CF6", width=3.0)
        M.pill_tag(g, 640, 250, 112, 26, "转移写入", tone="violet", size=14.5)
        C.add_arrow_in(g, 712, 316, 568, 316, color="#10B981", width=3.0)
        M.pill_tag(g, 640, 344, 112, 26, "cur ^= 1", tone="mint", size=14.5)
        C.add_card_in(g, 724, 240, 440, 110, tone="mint", radius=14, border_w=2.0)
        C.add_rich_text_in(g, 748, 256, 392, "dp[1][0 .. full - 1]", size=20.0, bold=True, color="#047857", align="center", leading=1.0)
        C.add_rich_text_in(g, 748, 294, 392, "当前格（先 memset 清零，再累加转移）", size=16.5, color=C.TEXT, align="center", leading=1.0)
        C.add_card_in(g, 116, 404, 1048, 134, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_bullets_in(g, 144, 422, 992, [
            "内存对比：三维 `dp[100][2048]` = 1.6 MB → 滚动 `dp[2][2048]` = **32 KB（常驻 CPU L1 缓存）**",
            "铁律：每进入新状态层先 **`cur ^= 1; memset(dp[cur], 0, sizeof(dp[cur]));`**，防止旧层残余值污染！",
        ], size=18.0, bullet_color="#F59E0B", space_after=14)
    C.add_callout(s, "s24v-call", 64, 598, 1152, 56, "顺手养成习惯：凡是只依赖上一层 / 上两层的状压 DP，无脑用 `cur ^= 1` 滚动压维！", tone="violet", size=18.5)
    M.save_slide(s, 24, "rolling_array_viz")


def slide_32_sos_dp_cube_viz() -> None:
    s = M.make_slide(32, "06 · 进阶拓展", "SOS DP 高维前缀和：3 位超立方体逐维累加直觉")
    with s.group("s32v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 170, 290, 30, "n = 3 位掩码构成一个立方体", tone="violet", size=16.0)
        nodes = {
            "000": (210, 444, "0", "slate"),
            "001": (390, 444, "1", "sky"),
            "010": (210, 304, "2", "sky"),
            "011": (390, 304, "3", "mint"),
            "100": (274, 384, "4", "sky"),
            "101": (454, 384, "5", "mint"),
            "110": (274, 244, "6", "mint"),
            "111": (454, 244, "7", "violet"),
        }
        edges = [
            ("000", "001", "#4A90E2", 2.0, None, False),
            ("000", "010", "#4A90E2", 2.0, None, False),
            ("001", "011", "#10B981", 2.0, None, False),
            ("010", "011", "#10B981", 2.0, None, False),
            ("100", "101", "#10B981", 2.0, None, False),
            ("100", "110", "#10B981", 2.0, None, False),
            ("101", "111", "#8B5CF6", 2.2, None, False),
            ("110", "111", "#8B5CF6", 2.2, None, False),
            ("000", "100", "#CBD5E1", 1.8, "4,4", False),
            ("001", "101", "#CBD5E1", 1.8, "4,4", False),
            ("010", "110", "#CBD5E1", 1.8, "4,4", False),
            ("011", "111", "#CBD5E1", 1.8, "4,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=20.0, size=16.0)
        C.add_rich_text_in(g, 88, 504, 512, "数字代表二进制状态 0..7（如 7 = 111 包含所有子集）", size=16.5, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s32v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "高", "4 行代码求全部子集和 O(n · 2^{n})", tone="mint", accent_top="#10B981")
        C.add_code_box_in(
            g, 680, by + 16, 512,
            [
                "for (int i = 0; i < n; i++)",
                "{",
                "    for (int m = 0; m < (1 << n); m++)",
                "    {",
                "        if (m & (1 << i))",
                "            f[m] += f[m ^ (1 << i)];",
                "    }",
                "}",
            ],
            title="sos_dp.cpp", hl_lines=[5, 6], size_px=16.0, line_h_px=22.0,
        )
        C.add_rich_text_in(g, 680, 466, 512, "当 `n = 20` 时，`O(3^{n})` 会超时爆炸，\n而 **SOS DP 仅需 `20 × 2^{20} = 2×10^{7}`**！", size=17.5, bold=True, color="#047857", align="center", leading=1.4)
    C.add_callout(s, "s32v-call", 64, 598, 1152, 56, "理解诀窍：把每位看成一维坐标轴，SOS DP 就是做 `n` 遍一维前缀和！", tone="violet", size=18.5)
    M.save_slide(s, 32, "sos_dp_cube_viz")


def slide_33_bitmask_complexity_map() -> None:
    s = M.make_slide(33, "06 · 规模标尺", "一张视觉标尺：看到数据范围 n，立刻锁定状压级别！")
    with s.group("s33v-ruler", bounds=Rect(64, 156, 1152, 412)) as g:
        C.add_card_in(g, 64, 156, 1152, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        bands = [
            ("n ≤ 10", "全排列 / 暴搜", "n! = 3.6×10^{6}", "slate", 180),
            ("n ≤ 12", "逐行状压（过滤合法集）", "cnt ≤ 377", "sky", 240),
            ("n ≤ 15", "枚举子集 O(3^{n})", "3^{15} = 1.4×10^{7}", "violet", 310),
            ("n ≤ 20", "标准状压 / SOS DP", "n·2^{n} = 2×10^{7}", "mint", 390),
            ("n ≤ 40", "折半搜索 Meet-in-the-Middle", "2^{20} = 10^{6}", "amber", 480),
        ]
        for i, (rng, alg, ops, tn, bw) in enumerate(bands):
            y = 192 + i * 68
            C.add_chip_in(g, 92, y + 6, 126, 36, rng, tone=tn, size=16.5)
            C.add_card_in(g, 240, y + 6, bw, 36, tone=tn, radius=8)
            C.add_rich_text_in(g, 256, y + 6, bw - 24, alg, size=16.5, bold=True, color=C.TONES[tn]["text"], valign="middle", box_h=36, leading=1.0)
            C.add_rich_text_in(g, 240 + bw + 20, y + 6, 320, f"量级：{ops}", size=16.5, color=C.TEXT_SUB, valign="middle", box_h=36, leading=1.0)
    C.add_callout(s, "s33v-call", 64, 598, 1152, 56, "考场习惯：读题先圈出**最小的维度**——如果 `m ≤ 12` 而 `n ≤ 100`，果断把 `m` 当二进制位宽！", tone="sky", size=18.5)
    M.save_slide(s, 33, "bitmask_complexity_map")


def slide_36_bitmask_decision_flow() -> None:
    s = M.make_slide(36, "07 · 题型决策图", "考场遇到小数据范围 DP：3 秒选定状压流派！")
    with s.group("s36v-flow", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16)
        C.add_flow_node_in(g, 436, 178, 408, 66, "读题：需要维护「子集 / 棋盘状态」？", subtitle="n ≤ 20 或棋盘短边 m ≤ 15", tone="sky", title_size=18.0, sub_size=15.5)
        C.add_arrow_in(g, 520, 244, 290, 300, color="#4A90E2", width=2.8)
        C.add_arrow_in(g, 760, 244, 990, 300, color="#10B981", width=2.8)
        M.pill_tag(g, 234, 268, 126, 26, "集合 / 枚举", tone="sky", size=14.5)
        M.pill_tag(g, 1046, 268, 126, 26, "二维棋盘网格", tone="mint", size=14.5)
        C.add_flow_node_in(g, 108, 306, 364, 72, "需要枚举子集转移还是求子集和？", subtitle="区分 O(3^{n}) 枚举 vs SOS DP", tone="sky", title_size=17.0, sub_size=15.5)
        C.add_flow_node_in(g, 808, 306, 364, 72, "整行限制松还是紧（铺砖 / 染色）？", subtitle="看是否能逐格只依赖上、左 2 格", tone="mint", title_size=17.0, sub_size=15.5)
        C.add_arrow_in(g, 210, 378, 200, 444, color="#4A90E2", width=2.6)
        C.add_arrow_in(g, 370, 378, 460, 444, color="#8B5CF6", width=2.6)
        C.add_arrow_in(g, 900, 378, 780, 444, color="#F59E0B", width=2.6)
        C.add_arrow_in(g, 1080, 378, 1090, 444, color="#10B981", width=2.6)
        C.add_flow_node_in(g, 88, 452, 236, 80, "枚举子集 O(3^{n})", subtitle="n ≤ 15：(s-1)&m", tone="sky", title_size=16.5, sub_size=15.0)
        C.add_flow_node_in(g, 344, 452, 236, 80, "SOS DP", subtitle="n ≤ 20：逐维前缀和", tone="violet", title_size=16.5, sub_size=15.0)
        C.add_flow_node_in(g, 628, 452, 260, 80, "逐行 + 合法状态过滤", subtitle="P1879 / P2704", tone="amber", title_size=16.5, sub_size=15.0)
        C.add_flow_node_in(g, 908, 452, 282, 80, "轮廓线 DP（滚动）", subtitle="POJ 2411：O(nm·2^{m})", tone="mint", title_size=16.5, sub_size=15.0)
    C.add_callout(s, "s36v-call", 64, 598, 1152, 56, "记住：如果连「连通块配对」都要维护，再往上升级到第 65 讲的「插头 DP」！", tone="violet", size=18.5)
    M.save_slide(s, 36, "bitmask_decision_flow")


def build_vis() -> None:
    slide_03_bitmask_ops_cheat_viz()
    slide_05_subset_enum_3n_viz()
    slide_18_row_vs_profile_compare()
    slide_21_profile_step_f1()
    slide_22_profile_step_f2()
    slide_23_profile_step_f3()
    slide_24_rolling_array_viz()
    slide_32_sos_dp_cube_viz()
    slide_33_bitmask_complexity_map()
    slide_36_bitmask_decision_flow()
