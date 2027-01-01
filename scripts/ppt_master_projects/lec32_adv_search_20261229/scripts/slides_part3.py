"""Slides 31-48 for Lecture 32: Overestimation counterexample, P2324 (IDA*), compare, pitfalls, summary."""

from common_lec32 import (
    C, OUT, P2324_CODE, PROJ, TOTAL, FOOTER_LABEL,
    code_slide_split, draw_board_5x5,
)

GOAL_5 = ["11111", "01111", "00*11", "00001", "00000"]
SAMP1_5 = ["10110", "01*11", "10111", "01001", "00000"]
ONE_STEP_5 = ["1*111", "01111", "00111", "00001", "00000"]


def slide_32_overest_counter():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · A* 与 IDA*", "反例警示：一旦 `h(x)` 高估，立刻丢掉最优解！")
    with s.group("oe-graph", bounds=C.Rect(64, 154, 1152, 336)) as g:
        C.add_card_in(g, 64, 154, 1152, 336, tone="white", radius=16, accent_top="#E86CA0")
        g.text(640, 174, 1080, spans=C.parse_spans("带权图反例：真实最优路是上支（总长 **4**），却被高估剪枝迫使选了下支（总长 **6**）", size=19.5, color=C.TEXT, bold=True), size=19.5, leading=1.0, align="center")
        # Nodes: S(180, 322), A(580, 248), B(580, 404), T(1040, 322)
        sx, sy = 180.0, 326.0
        ax, ay = 580.0, 268.0
        bx, by = 580.0, 398.0
        tx, ty = 1040.0, 326.0
        # Edges first (strict z-order)
        C.add_arrow_in(g, sx + 28, sy - 6, ax - 32, ay + 6, color="#10B981", width=2.8)
        C.add_arrow_in(g, ax + 32, ay + 6, tx - 28, ty - 6, color="#10B981", width=2.8)
        C.add_arrow_in(g, sx + 28, sy + 6, bx - 32, by - 6, color="#E86CA0", width=2.8)
        C.add_arrow_in(g, bx + 32, by - 6, tx - 28, ty + 6, color="#E86CA0", width=2.8)
        # Edge weight pills
        C.add_chip_in(g, 338, 250, 82, 30, "边权 2", tone="mint", size=16.0)
        C.add_chip_in(g, 774, 250, 82, 30, "边权 2", tone="mint", size=16.0)
        C.add_chip_in(g, 338, 372, 82, 30, "边权 3", tone="pink", size=16.0)
        C.add_chip_in(g, 774, 372, 82, 30, "边权 3", tone="pink", size=16.0)
        # Nodes
        C.add_graph_node_in(g, sx, sy, 28, "S", tone="sky", size=21.0)
        C.add_graph_node_in(g, ax, ay, 28, "A", tone="mint", size=21.0)
        C.add_graph_node_in(g, bx, by, 28, "B", tone="pink", size=21.0)
        C.add_graph_node_in(g, tx, ty, 28, "T", tone="sky", size=21.0)
        # Callout annotations directly above A and below B
        C.add_chip_in(g, 382, 204, 396, 32, "`h(A) = 5 > h*(A) = 2` → `f(A) = 7`", tone="pink", size=16.0)
        C.add_chip_in(g, 382, 438, 396, 32, "`h(B) = 0 <= h*(B) = 3` → `f(B) = 3`", tone="mint", size=16.0)
        g.text(1040, 362, 140, spans=C.parse_spans("目标 `T`", size=16.5, color=C.PRIMARY_DARK, bold=True), size=16.5, leading=1.0, align="center")

    with s.group("oe-l", bounds=C.Rect(64, 514, 564, 136)) as g:
        C.add_card_in(g, 64, 514, 564, 136, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 530, 516, "×", "IDA* 上限 `lim = 6` 时发生灾难", tone="pink", r=16, title_size=20.0)
        C.add_rich_text_in(g, 88, 574, 512, "到达 `A` 时 `f(A) = 2 + 5 = 7 > 6`，真最优路径被一刀剪掉；随后沿着 `B` 找到代价为 **6** 的次优解！", size=17.5, color=C.TEXT, leading=1.38)
    with s.group("oe-r", bounds=C.Rect(652, 514, 564, 136)) as g:
        C.add_card_in(g, 652, 514, 564, 136, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 530, 516, "√", "为什么宁可估小，绝不估大？", tone="mint", r=16, title_size=20.0)
        C.add_rich_text_in(g, 676, 574, 512, "估小（如少算 1 步）只会多搜一点分支；**只要高估哪怕 1 步，正确性立刻崩塌！**", size=17.5, color=C.TEXT, leading=1.38)
    C.add_footer(s, 33, TOTAL, FOOTER_LABEL)
    s.save(OUT / "33_overest_counter.svg", force=True)


def slide_33_astar_to_idastar():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · A* 与 IDA*", "从 A* 进化到 IDA*：扔掉爆内存的大堆")
    with s.group("ai-l", bounds=C.Rect(64, 156, 564, 412)) as g:
        C.add_card_in(g, 64, 156, 564, 412, tone="white", radius=16, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 88, 176, 516, "A", "A*（优先队列 + 判重表）", tone="violet", r=18, title_size=22.0)
        C.add_bullets_in(g, 88, 236, 512, [
            "核心容器：`priority_queue` 小根堆 + `unordered_map`",
            "每次弹出 `f(x) = g(x) + h(x)` 最小的状态扩展。",
            "**优点**：避免重复搜同一状态，图环多时很稳。",
            "**致命短板**：状态暴增时堆和哈希表瞬间 **MLE**！",
        ], size=18.5, space_after=16.0, bullet_color="#8B5CF6")
        C.add_chip_in(g, 88, 502, 430, 38, "典型题：P1379 八数码、P2901 k 短路", tone="violet", size=16.0)
    with s.group("ai-r", bounds=C.Rect(652, 156, 564, 412)) as g:
        C.add_card_in(g, 652, 156, 564, 412, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 176, 516, "I", "IDA*（IDDFS + 乐观估价剪枝）", tone="mint", r=18, title_size=22.0)
        C.add_bullets_in(g, 676, 236, 512, [
            "核心容器：**不需要堆、不需要哈希表**，只用递归栈！",
            "外层递增上限 `lim`，内层只要 `step + h > lim` 就剪。",
            "**优点**：空间仅 `O(d)`，代码通常比 A* 短一半。",
            "**适用前提**：答案深度较浅（如 `<= 15~25` 步）。",
        ], size=18.5, space_after=16.0, bullet_color="#10B981")
        C.add_chip_in(g, 676, 502, 430, 38, "典型题：P2324 骑士精神、P2534 铁盘", tone="mint", size=16.0)
    C.add_callout(s, "ai-co", 64, 594, 1152, 56, "考场黄金口诀：状态装得下堆用 A*（或双向 BFS）；状态爆内存、步数不算深用 IDA*！", tone="sky", size=19.0)
    C.add_footer(s, 34, TOTAL, FOOTER_LABEL)
    s.save(OUT / "34_astar_to_idastar.svg", force=True)


def slide_34_p2324_prob():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P2324", "洛谷 P2324《骑士精神》：5×5 棋盘与目标格局")
    with s.group("p2324-b", bounds=C.Rect(64, 154, 520, 412)) as g:
        C.add_card_in(g, 64, 154, 520, 412, tone="white", radius=16, accent_top="#10B981")
        g.text(324, 174, 460, spans=C.parse_spans("目标状态 `goal[5]`（1=黑，0=白，*=空格）", size=19.0, color="#047857", bold=True), size=19.0, leading=1.0, align="center")
        draw_board_5x5(g, 196, 238, GOAL_5, cell=50, gap=5, star_tone="amber", val_size=20.0, show_rc=True)
        C.add_chip_in(g, 140, 518, 368, 34, "主对角线右上全 `1`，左下全 `0`，正中 `*`", tone="mint", size=16.0)
    with s.group("p2324-r", bounds=C.Rect(608, 154, 608, 412)) as g:
        C.add_card_in(g, 608, 154, 608, 412, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 634, 174, 550, "题", "题目规则与约束（SCOI 2005）", tone="sky", r=18, title_size=22.0)
        C.add_bullets_in(g, 634, 232, 556, [
            "棋盘固定 `5 × 5`，12 黑骑 (`'1'`)、12 白骑 (`'0'`)、1 空格 (`'*'`)。",
            "每次选一个骑士按**“日”字跳入空格**（等价于空格按“日”字跳到骑士处交换）。",
            "询问最少需要多少步到达目标格局；若超过 **15 步** 则输出 **`-1`**。",
            "最多 `T <= 10` 组数据；纯 BFS 状态量 `C(25,12) × 13` 约 `6.7 × 10^{7}` 易 MLE/TLE！",
        ], size=18.5, space_after=16.0)
    C.add_callout(s, "p2324-co", 64, 592, 1152, 58, "核心突破口：题目明确给出深度上限 **`lim <= 15`** + 完美乐观估价 → 为 IDA* 量身定做！", tone="sky", size=19.0)
    C.add_footer(s, 35, TOTAL, FOOTER_LABEL)
    s.save(OUT / "35_p2324_prob.svg", force=True)


def slide_35_p2324_knight():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P2324", "“日”字 8 方向原生等长矢量图")
    with s.group("kn-board", bounds=C.Rect(64, 154, 560, 492)) as g:
        C.add_card_in(g, 64, 154, 560, 492, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(344, 174, 480, spans=C.parse_spans("空格 `(*)` 在 `(2, 2)` 时的 8 个合法落点", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0, align="center")
        bx0, by0, cell, gap = 160.0, 238.0, 68.0, 6.0
        # Draw 5x5 grid background first (strict z-order)
        dirs = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
        target_set = {(2 + dr, 2 + dc) for dr, dc in dirs}
        for r in range(5):
            for c in range(5):
                cx = bx0 + c * (cell + gap)
                cy = by0 + r * (cell + gap)
                if (r, c) == (2, 2):
                    g.rect(cx, cy, cell, cell, rx=10, fill="#FFFBEB", stroke="#F59E0B", stroke_width=2.2)
                elif (r, c) in target_set:
                    g.rect(cx, cy, cell, cell, rx=10, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=2.0)
                else:
                    g.rect(cx, cy, cell, cell, rx=10, fill="#F8FBFF", stroke="#DFECFB", stroke_width=1.2)
        # Draw 8 strictly equal-length, equal-width native vector arrows!
        ccx = bx0 + 2 * (cell + gap) + cell / 2.0
        ccy = by0 + 2 * (cell + gap) + cell / 2.0
        import math
        for dr, dc in dirs:
            tcx = bx0 + (2 + dc) * (cell + gap) + cell / 2.0
            tcy = by0 + (2 + dr) * (cell + gap) + cell / 2.0
            vx, vy = tcx - ccx, tcy - ccy
            dist = math.hypot(vx, vy)
            ux, uy = vx / dist, vy / dist
            # Start 20px outside center badge, end 26px before target center
            C.add_arrow_in(g, ccx + ux * 20.0, ccy + uy * 20.0, tcx - ux * 26.0, tcy - uy * 26.0, color=C.PRIMARY, width=2.6)
        # Foreground center star and target coordinate labels
        g.text(ccx, ccy - 18, 36, spans=C._split_cjk_spans("*", size=30, color="#B45309", bold=True, latin_font=C.F_CODE), size=30, leading=1.0, valign="middle", box_h=36, align="center")
        for idx, (dr, dc) in enumerate(dirs, 1):
            tcx = bx0 + (2 + dc) * (cell + gap) + cell / 2.0
            tcy = by0 + (2 + dr) * (cell + gap) + cell / 2.0
            g.circle(tcx, tcy, 22, fill="#FFFFFF", stroke=C.PRIMARY, stroke_width=1.8)
            g.text(tcx, tcy - 18, 44, spans=C._split_cjk_spans(str(idx), size=18.0, color=C.PRIMARY_DARK, bold=True, latin_font=C.F_CODE), size=18.0, leading=1.0, valign="middle", box_h=36, align="center")
        g.text(344, 616, 480, spans=C.parse_spans("8 条向量欧氏长度完全相等：`sqrt(1^{2} + 2^{2}) = sqrt(5)` 格", size=16.5, color=C.TEXT_SUB), size=16.5, leading=1.0, align="center")

    with s.group("kn-tbl", bounds=C.Rect(648, 154, 568, 316)) as g:
        C.add_card_in(g, 648, 154, 568, 316, tone="white", radius=16, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 672, 174, 520, "码", "方向偏移数组（0-indexed）", tone="violet", r=18, title_size=21.0)
        C.add_code_box_in(g, 672, 230, 520, [
            "int dx[8] = {-2, -2, -1, -1,",
            "              1,  1,  2,  2};",
            "int dy[8] = {-1,  1, -2,  2,",
            "             -2,  2, -1,  1};",
        ], title="knight_dirs.cpp", hl_lines=[1, 3], size_px=17.5, line_h_px=27.0)
        C.add_rich_text_in(g, 672, 404, 516, "边界检查：`nx < 0 || nx >= 5 || ny < 0 || ny >= 5`。", size=17.5, color=C.TEXT_SUB)

    with s.group("kn-tip", bounds=C.Rect(648, 492, 568, 154)) as g:
        C.add_card_in(g, 648, 492, 568, 154, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 672, 510, 520, "!", "为什么让“空格跳”比“找骑士跳”好写？", tone="amber", r=17, title_size=20.5)
        C.add_rich_text_in(g, 672, 558, 520, "全盘只有 **1 个空格**，枚举它周围的 8 个落点最多只有 8 种转移；而枚举 24 个骑士却还要反过来判断是否落在空格！", size=17.5, color=C.TEXT, leading=1.4)
    C.add_footer(s, 36, TOTAL, FOOTER_LABEL)
    s.save(OUT / "36_p2324_knight.svg", force=True)


def slide_36_p2324_heur():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P2324", "乐观估价 `h(x)`：数出不在目标位的**非空**棋子数")
    wrong_s1 = {(0, 1), (0, 4), (2, 0), (2, 2), (3, 1)}
    with s.group("hs-board", bounds=C.Rect(64, 154, 520, 412)) as g:
        C.add_card_in(g, 64, 154, 520, 412, tone="white", radius=16, accent_top="#E86CA0")
        g.text(324, 174, 460, spans=C.parse_spans("样例 1 初始格局（粉框 = 与目标不同）", size=19.0, color="#BE2E6B", bold=True), size=19.0, leading=1.0, align="center")
        draw_board_5x5(g, 196, 238, SAMP1_5, cell=50, gap=5, wrong_set=wrong_s1, star_tone="amber", val_size=20.0, show_rc=True)
        C.add_chip_in(g, 128, 518, 392, 34, "粉框共 **5 个**：不包括琥珀色空格 `*`！", tone="pink", size=16.0)
    with s.group("hs-r", bounds=C.Rect(608, 154, 608, 412)) as g:
        C.add_card_in(g, 608, 154, 608, 412, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 634, 174, 550, "h", "精确估价计算与核对", tone="mint", r=18, title_size=22.0)
        C.add_code_box_in(g, 634, 218, 556, [
            "int cal()",
            "{",
            "    int cnt = 0;",
            "    for (int i = 0; i < 5; i++)",
            "        for (int j = 0; j < 5; j++)",
            "            if (a[i][j] != '*' &&",
            "                a[i][j] != goal[i][j])",
            "                cnt++;",
            "    return cnt;",
            "}",
        ], title="heuristic.cpp", hl_lines=[6, 7], size_px=17.5, line_h_px=21.0, head_h=28.0, pad_y=6.0)
        C.add_bullets_in(g, 634, 488, 552, [
            "错位非空：`(0,1) (0,4) (2,0) (2,2) (3,1)`",
            "估价 **`h = 5`**，最优 `h* = 7` → `5 <= 7`！",
        ], size=17.5, space_after=8.0, bullet_color="#10B981")
    C.add_callout(s, "hs-co", 64, 592, 1152, 58, "核心判断：`a[i][j] != '*'` **绝不能漏写**！下一页我们用反例证明漏写的严重后果。", tone="amber", size=19.0)
    C.add_footer(s, 37, TOTAL, FOOTER_LABEL)
    s.save(OUT / "37_p2324_heur.svg", force=True)


def slide_37_p2324_heur_proof():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P2324", "严谨证明：为什么必须排除空格 `*`？")
    with s.group("hp-l", bounds=C.Rect(64, 154, 564, 412)) as g:
        C.add_card_in(g, 64, 154, 564, 412, tone="white", radius=16, accent_top="#E86CA0")
        g.text(346, 174, 500, spans=C.parse_spans("反例：离目标仅 **1 步** 的棋盘", size=20.0, color="#BE2E6B", bold=True), size=20.0, leading=1.0, align="center")
        draw_board_5x5(g, 212, 224, ONE_STEP_5, cell=48, gap=5, wrong_set={(2, 2)}, star_tone="pink", val_size=19.0)
        C.add_callout_in(g, 88, 500, 516, 48, "错把 `*` 也计入：`(0,1)` + `(2,2)` → **`2 > 1` 高估！**", tone="pink", size=16.5)

    with s.group("hp-r", bounds=C.Rect(652, 154, 564, 412)) as g:
        C.add_card_in(g, 652, 154, 564, 412, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 174, 516, "√", "正确版本的可采纳性两行证明", tone="mint", r=18, title_size=21.5)
        C.add_bullets_in(g, 676, 234, 512, [
            "**定义**：`h(x)` = 满足 `a[i][j] != '*'` 且 `a[i][j] != goal[i][j]` 的格数。",
            "**单步最多减 1**：每次跳跃只移动 **1 个骑士**，其余 23 个骑士位置不动，故 `h(x)` 每步最多减少 `1`！",
            "**终态唯一**：若 24 个非空骑士全归位，剩下 1 格必为 `*` 在 `(2, 2)`，即 `h(x) = 0` 当且仅当到达目标！",
            "**归纳结论**：因此任意状态恒满足 `h(x) <= h*(x)`，绝不丢最优！",
        ], size=17.5, space_after=14.0, bullet_color="#10B981")

    C.add_callout(s, "hp-co", 64, 592, 1152, 58, "对比常见写法：`diffAll - 1` 在 `*` 已在正中时会比本写法**白白少估 1**；直接排除 `*` 既严谨又更紧！", tone="sky", size=18.5)
    C.add_footer(s, 38, TOTAL, FOOTER_LABEL)
    s.save(OUT / "38_p2324_heur_proof.svg", force=True)


def slide_38_p2324_prune():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P2324", "两大提速剪枝：估价截断 + 禁止立刻回头跳")
    with s.group("pr-top", bounds=C.Rect(64, 156, 1152, 240)) as g:
        C.add_card_in(g, 64, 156, 1152, 240, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(640, 178, 1080, spans=C.parse_spans("在 `dfs(step, x, y, px, py)` 中连续设三道关卡：", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0, align="center")
        C.add_flow_node_in(g, 92, 232, 240, 96, "进入当前状态", subtitle="已跳 `step` 步，计算 `h`", tone="sky", title_size=18.5, sub_size=16)
        C.add_flow_node_in(g, 390, 232, 230, 96, "关卡 1 · 命中目标", subtitle="`if (h == 0)` 标记 `ok`", tone="mint", title_size=18.5, sub_size=16)
        C.add_flow_node_in(g, 678, 232, 250, 96, "关卡 2 · 估价截断", subtitle="`step + h > lim` 秒剪!", tone="pink", title_size=18.5, sub_size=16)
        C.add_flow_node_in(g, 986, 232, 200, 96, "关卡 3 · 禁回头", subtitle="`(nx,ny) != (px,py)`", tone="amber", title_size=18.5, sub_size=16)
        C.add_arrow_in(g, 332, 280, 388, 280, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 620, 280, 676, 280, color="#10B981", width=2.4)
        C.add_arrow_in(g, 928, 280, 984, 280, color="#E86CA0", width=2.4)
        g.text(640, 354, 1080, spans=C.parse_spans("注意顺序：**先判 `h == 0` 再判 `step + h > lim`**（其实 `step <= lim` 时二者等价，先判更直观）。", size=18.0, color=C.TEXT_SUB), size=18.0, leading=1.0, align="center")

    with s.group("pr-l", bounds=C.Rect(64, 420, 564, 224)) as g:
        C.add_card_in(g, 64, 420, 564, 224, tone="white", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 440, 516, "1", "回溯现场别忘了“二次交换”", tone="pink", r=17, title_size=21.0)
        C.add_bullets_in(g, 88, 492, 512, [
            "`swap(a[x][y], a[nx][ny]);`",
            "`dfs(step + 1, nx, ny, x, y);`",
            "`swap(a[x][y], a[nx][ny]);`（务必还原！）",
        ], size=17.5, space_after=10.0, bullet_color="#E86CA0")
    with s.group("pr-r", bounds=C.Rect(652, 420, 564, 224)) as g:
        C.add_card_in(g, 652, 420, 564, 224, tone="white", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 676, 440, 516, "2", "禁回头步把分支因子从 8 降到 7", tone="amber", r=17, title_size=21.0)
        C.add_bullets_in(g, 676, 492, 512, [
            "刚从 `(px, py)` 跳过来，立刻跳回去纯属浪费 2 步。",
            "在深度 `15` 时，`7^{15}` 比 `8^{15}` 小整整 **7.4 倍**！",
            "还能在找到 `ok = true` 后**立刻 `return`** 止损。",
        ], size=17.5, space_after=10.0, bullet_color="#F59E0B")
    C.add_footer(s, 39, TOTAL, FOOTER_LABEL)
    s.save(OUT / "39_p2324_prune.svg", force=True)


def slide_39_p2324_code1():
    code_slide_split(
        "40_p2324_code1.svg", 40,
        "05 · 母题三 P2324",
        "P2324 完整 C++17 源码（1/6）：目标盘与方向数组",
        P2324_CODE[0:14],
        code_title="p2324_part1.cpp",
        start_ln=1, hl_lines=[3, 6, 11, 12],
        top_title="棋盘与目标态存储",
        top_bullets=[
            "`goal[5]` 用 `string` 数组直观排版",
            "`a[5][6]` 预留末尾 `'\\0'` 字符串结束符",
            "全局变量 `lim`（上限）与 `ok`（命中标志）",
        ],
        bot_title="8 个“日”字方向",
        bot_bullets=[
            "`dx/dy` 一一配对，覆盖全部 8 方向",
            "所有偏移均满足 `|dx| + |dy| = 3`",
            "且 `dx != 0`、`dy != 0`",
        ],
        bot_tone="sky",
        line_h_px=27.0,
    )


def slide_40_p2324_code2():
    code_slide_split(
        "41_p2324_code2.svg", 41,
        "05 · 母题三 P2324",
        "P2324 完整 C++17 源码（2/6）：乐观估价函数 `cal()`",
        P2324_CODE[14:27],
        code_title="p2324_part2.cpp",
        start_ln=15, hl_lines=[15, 22, 23],
        top_title="估价逻辑核心",
        top_bullets=[
            "双层 `0..4` 循环扫描全部 25 格",
            "第 22 行：排除 `'*'`，只数错位骑士",
            "严格满足 `h(x) <= h*(x)` 可采纳性",
        ],
        bot_title="参数设计说明",
        bot_bullets=[
            "`step`: 已走步数；`(x, y)`: 空格坐标",
            "`(px, py)`: 上一步空格坐标（防回头）",
            "入口先查 `if (ok) return;` 快速退栈",
        ],
        bot_tone="mint",
        line_h_px=27.0,
    )


def slide_41_p2324_code3():
    code_slide_split(
        "42_p2324_code3.svg", 42,
        "05 · 母题三 P2324",
        "P2324 完整 C++17 源码（3/6）：估价剪枝与方向枚举",
        P2324_CODE[27:43],
        code_title="p2324_part3.cpp",
        start_ln=28, hl_lines=[32, 33, 38],
        top_title="剪枝双关卡",
        top_bullets=[
            "第 33 行：`h == 0` 意味所有棋子归位",
            "第 38 行：`step + h > lim` 立刻回溯",
            "第 44 行：过滤越出 `5 × 5` 的非法落点",
        ],
        bot_title="为什么不把 `cal()` 增量维护？",
        bot_bullets=[
            "25 格扫描极小，代码清爽零 bug",
            "若卡常可在 `swap` 前后 `O(1)` 更新 `h`",
            "竞赛优先“一次写对、不丢最优”",
        ],
        bot_tone="amber",
        line_h_px=27.0,
    )


def slide_42_p2324_code4():
    code_slide_split(
        "43_p2324_code4.svg", 43,
        "05 · 母题三 P2324",
        "P2324 完整 C++17 源码（4/6）：回溯交换与快速返回",
        P2324_CODE[43:59],
        code_title="p2324_part4.cpp",
        start_ln=44, hl_lines=[46, 48, 49, 50, 51],
        top_title="回溯三件套",
        top_bullets=[
            "第 46 行：跳过上一步刚来的 `(px, py)`",
            "第 48/50 行：成对 `swap` 还原棋盘",
            "第 51 行：发现答案立即 `return` 止损",
        ],
        bot_title="多测读入准备",
        bot_bullets=[
            "解绑 `ios::sync_with_stdio(false)`",
            "`cin.tie(0)` 加速 `cin / cout`",
            "每组测试独立读取 `5 × 5` 字符盘面",
        ],
        bot_tone="sky",
        line_h_px=27.0,
    )


def slide_43_p2324_code5():
    code_slide_split(
        "44_p2324_code5.svg", 44,
        "05 · 母题三 P2324",
        "P2324 完整 C++17 源码（5/6）：读入与定位空格",
        P2324_CODE[59:75],
        code_title="p2324_part5.cpp",
        start_ln=60, hl_lines=[63, 66, 69, 71, 72],
        top_title="读入技巧",
        top_bullets=[
            "`cin >> a[i]` 自动跳过换行与空格",
            "同步记录空格坐标 `(sx, sy)`",
            "每组数据自动覆盖 `a[]`，无需清空",
        ],
        bot_title="初始参数细节",
        bot_bullets=[
            "首次调用传入 `px = -1, py = -1`",
            "确保第 0 步 8 个合法方向均不被屏蔽",
            "`sx, sy` 初始为 0 防编译未初始化警告",
        ],
        bot_tone="amber",
        line_h_px=27.0,
    )


def slide_44_p2324_code6():
    code_slide_split(
        "45_p2324_code6.svg", 45,
        "05 · 母题三 P2324",
        "P2324 完整 C++17 源码（6/6）：`lim = 0..15` 迭代加深",
        P2324_CODE[75:90],
        code_title="p2324_part6.cpp",
        start_ln=76, hl_lines=[77, 79, 80, 81, 83],
        top_title="迭代加深主循环",
        top_bullets=[
            "`ans = -1` 默认处理超 15 步无解情况",
            "`lim` 从 `0` 枚举到 `15`（含已在目标态 `0`）",
            "首次 `ok = true` 立刻 `break` 保证最小",
        ],
        bot_title="编译与实测核验",
        bot_bullets=[
            "`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`",
            "官方样例 2 组输出：**`7`** 与 **`-1`**",
            "已在目标态边界用例输出：**`0`**",
        ],
        bot_tone="mint",
        line_h_px=27.0,
    )


def slide_45_p2324_design_h():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P2324", "估价函数 `h(x)` 怎么设计？三大可迁移套路")
    cards = [
        ("1", "sky", "错位元素计数", "数出多少个元素还没站到目标位置。\n若每步最多让 `k` 个元素归位，\n下界就是 **`ceil(错位数 / k)`**！", "例：P2324 骑士精神 (k=1)"),
        ("2", "violet", "曼哈顿 / 切比雪夫距离之和", "网格移动题中，求每个棋子到\n目标格的距离总和。\n若一次挪多格则除以最大跨度。", "例：15 数码问题"),
        ("3", "mint", "忽略约束放松下界", "删掉某条讨厌的限制（如不可碰撞、\n只能单向走），算出的理想最少步数\n天然 **`<=` 真实最优步数**！", "例：P2534 铁盘整理"),
    ]
    cw = 368.0
    for i, (num, tone, title, body, ex) in enumerate(cards):
        cx = 64.0 + i * (cw + 24.0)
        with s.group(f"dh-{num}", bounds=C.Rect(cx, 158, cw, 396)) as g:
            C.add_card_in(g, cx, 158, cw, 396, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 22, 182, cw - 44, num, title, tone=tone, r=18, title_size=20.5)
            C.add_rich_text_in(g, cx + 22, 248, cw - 44, body, size=18.5, color=C.TEXT_SUB, leading=1.48)
            C.add_chip_in(g, cx + 24, 486, cw - 48, 38, ex, tone=tone, size=16.5)
    C.add_callout(s, "dh-co", 64, 582, 1152, 68, "写完 `h(x)` 必做两问自检：**① 单步最多能把 `h` 减小多少？② `h == 0` 是否等价于到达终点？**\n这两条一旦验证通过，可采纳性就稳如泰山！", tone="amber", size=18.5)
    C.add_footer(s, 46, TOTAL, FOOTER_LABEL)
    s.save(OUT / "46_p2324_design_h.svg", force=True)


def slide_46_compare_table():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 全局选型", "四大进阶搜索横向对比选型表")
    with s.group("cmp-tbl", bounds=C.Rect(64, 154, 1152, 362)) as g:
        C.add_table_in(
            g, 64, 154, 1152, 362,
            ["搜索技术", "核心加速原理", "空间复杂度", "最常见适用信号", "本讲/经典代表"],
            [
                ["折半搜索\nMeet-in-the-Middle", "规模对半拆分\n排序/哈希合并", "O(2^{n/2})", "n <= 40、值域大\n左右相互独立", "P4799 世界冰球\nP10484 送礼物"],
                ["双向 BFS", "首尾两队迎击\n小队整层扩展", "O(b^{d/2})", "首尾已知、边权=1\n转移规则可逆", "P1379 八数码\nP1032 字串变换"],
                ["A* 搜索", "优先队列按\nf = g + h 弹出", "较大\n(堆+哈希)", "有可采纳 h(x)\n环多且状态可存", "P1379 八数码\nP2901 k 短路"],
                ["IDA* 搜索", "IDDFS + 乐观\n估价 f > lim 剪", "O(d)\n极小!", "步数较浅、空间紧\n易构造下界 h(x)", "P2324 骑士精神\nP2534 铁盘整理"],
            ],
            [216, 224, 150, 276, 286],
            header_size=18.5, cell_size=17.0,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "amber", "mint"],
            col_code={2},
            head_h=46.0,
        )
    C.add_callout(s, "cmp-co", 64, 548, 1152, 96, "四大技术不是竞争关系，而是**互补工具箱**：\n**拆分合并**看折半，**两端对称**看双向，**有下界又装得下**用 A*，**有下界但怕 MLE** 用 IDA*！", tone="sky", size=19.5)
    C.add_footer(s, 47, TOTAL, FOOTER_LABEL)
    s.save(OUT / "47_compare_table.svg", force=True)


def slide_47_decision_tree():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 全局选型", "考场 10 秒选型决策树：一眼锁定最优武器")
    with s.group("dt-card", bounds=C.Rect(64, 154, 1152, 492)) as g:
        C.add_card_in(g, 64, 154, 1152, 492, tone="white", radius=16, accent_top=C.PRIMARY)
        # Level 1 -> L2: avoid text overlap
        C.add_flow_node_in(g, 430, 178, 420, 64, "拿到搜索题：暴力已确认 TLE/MLE", subtitle="先问第 1 题：能否对半独立拆分？", tone="sky", title_size=18.0, sub_size=16.0)
        C.add_arrow_in(g, 520, 242, 232, 304, color=C.PRIMARY, width=2.4)
        C.add_chip_in(g, 252, 238, 96, 28, "能!", tone="sky", size=16.0)
        C.add_flow_node_in(g, 92, 306, 280, 76, "折半搜索 MitM", subtitle="`n <= 40` → `2 × 2^{n/2}`", tone="sky", title_size=19.0, sub_size=16.0)

        C.add_arrow_in(g, 760, 242, 820, 304, color="#8B5CF6", width=2.4)
        C.add_chip_in(g, 814, 244, 108, 28, "不能", tone="slate", size=16.0)
        C.add_flow_node_in(g, 610, 306, 420, 72, "起点与终点都已知、且可逆？", subtitle="边权均为 1（求最少步数）", tone="violet", title_size=18.0, sub_size=16.0)

        # Branches L2 -> L3
        C.add_arrow_in(g, 700, 378, 520, 444, color="#8B5CF6", width=2.4)
        C.add_chip_in(g, 504, 378, 76, 28, "是", tone="violet", size=16.0)
        C.add_flow_node_in(g, 360, 446, 290, 76, "双向 BFS", subtitle="小队优先 + 整层扩展", tone="violet", title_size=19.0, sub_size=16.0)

        C.add_arrow_in(g, 930, 378, 950, 444, color="#10B981", width=2.4)
        C.add_chip_in(g, 960, 392, 136, 28, "否 / 有下界", tone="mint", size=16.0)
        C.add_flow_node_in(g, 760, 446, 396, 72, "内存紧张 / 步数上限浅？", subtitle="前提：已证 `h(x) <= h*(x)`", tone="amber", title_size=18.0, sub_size=16.0)

        # Branches L3 -> L4
        C.add_arrow_in(g, 860, 518, 790, 560, color="#10B981", width=2.4)
        C.add_chip_in(g, 744, 522, 68, 26, "是", tone="mint", size=16.0)
        C.add_chip_in(g, 668, 564, 240, 50, "首选 IDA*（空间 O(d)）", tone="mint", size=17.5)

        C.add_arrow_in(g, 1056, 518, 1074, 560, color="#F59E0B", width=2.4)
        C.add_chip_in(g, 1076, 522, 68, 26, "否", tone="amber", size=16.0)
        C.add_chip_in(g, 944, 564, 242, 50, "首选 A*（优先队列）", tone="amber", size=17.5)

        # Mini reminder on bottom-left
        C.add_callout_in(g, 92, 446, 236, 168, "写前 3 秒检查：\n\n1. `ll` 防溢出\n2. 判重与清零\n3. 边界 `st == ed`", tone="sky", size=16.5, align="start")
    C.add_footer(s, 48, TOTAL, FOOTER_LABEL)
    s.save(OUT / "48_decision_tree.svg", force=True)


def slide_48_pitfalls_1():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 高频避坑", "高频避坑对照卡（1/2）：折半搜索与双向 BFS")
    rows = [
        ("1", "折半搜索忘排序或 `int` 溢出", [
            ("触发原因", "直接二分未排序数组，\n或 `sum / ans` 误用 `int`", "slate"),
            ("错误写法", "`int ans = 0;`\n`upper_bound(vb.begin()...)`", "pink"),
            ("正确写法", "`sort(vb.begin(), vb.end());`\n`ll ans = 0;` + 移项判防溢", "mint"),
            ("自检口诀", "右半必先排序；\n答案上限 `2^{40}` 必须用 `ll`", "amber"),
        ], "pink"),
        ("2", "双向 BFS 未按小队列整层扩展", [
            ("触发原因", "机械交替扩队列，或每次\n只弹单点导致跨层命中", "slate"),
            ("错误写法", "交替扩 `qa, qb` 且不锁\n本层大小 `sz = q.size()`", "pink"),
            ("正确写法", "`qa.size() <= qb.size()`\n`int sz = q.size();`\n`while (sz--)`", "mint"),
            ("自检口诀", "小队列决定扩哪一边；\n整层扩展保证首碰必最优", "amber"),
        ], "violet"),
    ]
    ry = 160.0
    for num, title, cols, btone in rows:
        with s.group(f"pf-r-{num}", bounds=C.Rect(64, ry, 1152, 200)) as g:
            C.add_pitfall_row_in(g, 64, ry, 1152, 200, num, title, cols, badge_tone=btone)
        ry += 224.0
    C.add_callout(s, "pf1-co", 64, 606, 1152, 46, "提交前 5 秒必查：折半看 **`sort` 与 `ll`**，双向 BFS 看 **`qa.size() <= qb.size()` 与整层 `sz`**！", tone="sky", size=18.0)
    C.add_footer(s, 49, TOTAL, FOOTER_LABEL)
    s.save(OUT / "49_pitfalls_1.svg", force=True)


def slide_49_pitfalls_2():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 高频避坑", "高频避坑对照卡（2/2）：IDA* 估价与 P2324 细节")
    rows = [
        ("3", "IDA* 估价函数高估丢掉最优解", [
            ("触发原因", "凭直觉拼凑 `h(x)`，\n未验证 `h(x) <= h*(x)`", "slate"),
            ("错误写法", "某步可使 `h` 减少 `>= 2`，\n却直接返回原始错位数", "pink"),
            ("正确写法", "严格取理论下界，\n如 `ceil(错位数 / k)`\n（`k` 为单步最大改善）", "mint"),
            ("自检口诀", "宁可估小多搜几枝；\n绝不高估 1 步丢掉最优", "amber"),
        ], "amber"),
        ("4", "P2324 把空格 `*` 算进错位计数", [
            ("触发原因", "漏写 `a[i][j] != '*'`，\n导致离目标 1 步时算成 2", "slate"),
            ("错误写法", "`if (a[i][j] != goal[i][j])`\n`    cnt++;`", "pink"),
            ("正确写法", "`if (a[i][j] != '*' &&`\n`    a[i][j] != goal[i][j]) cnt++;`", "mint"),
            ("自检口诀", "最后一步同时归位双格；\n排除空格 `*` 才严格可采纳", "amber"),
        ], "sky"),
    ]
    ry = 160.0
    for num, title, cols, btone in rows:
        with s.group(f"pf-r-{num}", bounds=C.Rect(64, ry, 1152, 200)) as g:
            C.add_pitfall_row_in(g, 64, ry, 1152, 200, num, title, cols, badge_tone=btone)
        ry += 224.0
    C.add_callout(s, "pf2-co", 64, 606, 1152, 46, "写出 `h(x)` 后必问两句：① 单步最多把 `h` 减多少？② `h == 0` 是否等价于到达终点？", tone="mint", size=18.0)
    C.add_footer(s, 50, TOTAL, FOOTER_LABEL)
    s.save(OUT / "50_pitfalls_2.svg", force=True)


def slide_50_summary():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 总结与练单", "本讲回顾与课后分阶强化练单")
    with s.group("sum-l", bounds=C.Rect(64, 154, 520, 424)) as g:
        C.add_card_in(g, 64, 154, 520, 424, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 174, 472, "总", "三大核心心法带走", tone="sky", r=18, title_size=22.0)
        C.add_bullets_in(g, 88, 232, 472, [
            "**折半搜索**：把 `2^{n}` 劈成两份 `2^{n/2}`，配合排序二分 / 双指针合并（防 `ll` 溢出）。",
            "**双向 BFS**：已知首尾且转移可逆时，小队列 + 整层扩展把体积压成两团小圆。",
            "IDA* 剪枝：用 `O(d)` 栈空间 + 可采纳 `h(x) <= h*(x)` 实现不爆内存的最优搜索。",
            "**代码铁律**：考场三大模板均已通过 `g++-15 -Wall -Wextra -Werror` 严格核验。",
        ], size=18.5, space_after=18.0)

    with s.group("sum-r", bounds=C.Rect(608, 154, 608, 424)) as g:
        C.add_card_in(g, 608, 154, 608, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_badge_title_row_in(g, 634, 174, 550, "练", "推荐分层练习题单（洛谷 / CF）", tone="mint", r=18, title_size=22.0)
        C.add_table_in(
            g, 634, 232, 556, 322,
            ["难度", "题号与题目", "训练核心"],
            [
                ["基础", "P4799 世界冰球锦标赛", "折半 + 二分"],
                ["基础", "P1379 八数码难题", "双向 BFS"],
                ["进阶", "P10484 送礼物", "折半 + 剪枝"],
                ["进阶", "P2324 骑士精神", "IDA* 估价"],
                ["挑战", "CF 1006F / P2534 铁盘", "对角线 / 放松下界"],
            ],
            [92, 266, 198],
            header_size=17.5, cell_size=16.5,
            aligns=["center", "start", "center"],
            row_tones=["mint", "mint", "sky", "sky", "violet"],
            head_h=44.0,
        )

    C.add_callout(s, "sum-co", 64, 598, 1152, 54, "下一站预告：学会“减指数”后，我们将进入更系统的高级数据结构与优化世界 — **课后先把 3 道母题独立 AC！**", tone="mint", size=18.5)
    C.add_footer(s, 51, TOTAL, FOOTER_LABEL)
    s.save(OUT / "51_summary.svg", force=True)


def build_part3():
    slide_32_overest_counter()
    slide_33_astar_to_idastar()
    slide_34_p2324_prob()
    slide_35_p2324_knight()
    slide_36_p2324_heur()
    slide_37_p2324_heur_proof()
    slide_38_p2324_prune()
    slide_39_p2324_code1()
    slide_40_p2324_code2()
    slide_41_p2324_code3()
    slide_42_p2324_code4()
    slide_43_p2324_code5()
    slide_44_p2324_code6()
    slide_45_p2324_design_h()
    slide_46_compare_table()
    slide_47_decision_tree()
    slide_48_pitfalls_1()
    slide_49_pitfalls_2()
    slide_50_summary()
