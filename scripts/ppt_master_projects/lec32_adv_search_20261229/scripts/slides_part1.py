"""Slides 01-15 for Lecture 32: Intro, Meet-in-the-Middle (P4799), Bi-BFS intro."""

from common_lec32 import C, OUT, P4799_CODE, PROJ, TOTAL, FOOTER_LABEL, code_slide_full


def slide_01_cover():
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 32 讲",
        title_lines=["搜索进阶：", "折半搜索、双向 BFS 与 IDA*"],
        subtitle_en="Meet-in-the-Middle, Bi-BFS & IDA*",
        intro="当暴力搜到 2^{40} 彻底卡死，换个视角就能开根号：\n从两端同时迎击、把指数劈成两半、用乐观估价剪掉废枝，\n一举攻克三大经典搜索难题。",
        tags=[("折半搜索", "sky"), ("双向 BFS", "violet"), ("IDA* 估价", "mint")],
        title_size=42.0,
    )
    # Right preview card: 736..1216, 128..602
    pv.text(
        736 + 480 / 2.0, 154, 430,
        spans=C.parse_spans("核心魔法：把指数砍成一半", size=20.0, color=C.TEXT, bold=True),
        size=20.0, leading=1.0, valign="middle", box_h=30, align="center",
    )
    # Bar comparison inside preview
    pv.text(772, 206, 200, spans=C.parse_spans("暴力枚举 `2^{40}`", size=17.0, color="#BE2E6B", bold=True), size=17.0, leading=1.0)
    pv.rect(772, 236, 408, 30, rx=8, fill="#FDF0F6", stroke="#E86CA0", stroke_width=1.6)
    pv.rect(772, 236, 408, 30, rx=8, fill="#E86CA0", stroke="none")
    pv.text(772 + 204, 236, 400, spans=C.parse_spans("1.1 × 10^{12} 必爆 TLE", size=16.5, color="#FFFFFF", bold=True), size=16.5, leading=1.0, valign="middle", box_h=30, align="center")

    pv.text(772, 286, 260, spans=C.parse_spans("折半搜索 `2 × 2^{20}`", size=17.0, color="#047857", bold=True), size=17.0, leading=1.0)
    pv.rect(772, 316, 408, 30, rx=8, fill="#ECFDF5", stroke="#10B981", stroke_width=1.4)
    pv.rect(772, 316, 36, 30, rx=8, fill="#10B981", stroke="none")
    pv.text(818, 316, 340, spans=C.parse_spans("约 2.1 × 10^{6}  瞬间通过！", size=16.5, color="#047857", bold=True), size=16.5, leading=1.0, valign="middle", box_h=30, align="start")

    # Three mini badges for the 3 methods
    C.add_flow_node_in(pv, 768, 376, 130, 82, "折半", subtitle="劈半枚举", tone="sky", title_size=19, sub_size=16)
    C.add_flow_node_in(pv, 911, 376, 130, 82, "双向", subtitle="迎击相遇", tone="violet", title_size=19, sub_size=16)
    C.add_flow_node_in(pv, 1054, 376, 130, 82, "IDA*", subtitle="估价剪枝", tone="mint", title_size=19, sub_size=16)

    C.add_callout_in(pv, 766, 492, 420, 78, "洛谷 P4799 · 洛谷 P1379 · 洛谷 P2324\n3 大经典母题 + 3 份零警告 C++17 源码", tone="sky", size=16.5, bold=True)
    pv.__exit__(None, None, None)
    s.save(OUT / "01_cover.svg", force=True)


def slide_02_roadmap():
    s = C.new_slide(PROJ)
    C.add_header(s, "01 · 导学地图", "三大进阶搜索路线：给指数级暴搜装上涡轮")
    cards = [
        ("1", "sky", "劈半 · Meet-in-the-Middle", "把规模 `n` 对半拆成左右两组各自枚举，\n再排序配对，将 `2^{n}` 压到 `2^{n/2}`。", "tabler-outline/arrows-diff", "代表：P4799 世界冰球锦标赛"),
        ("2", "violet", "迎击 · 双向 BFS", "起点与终点同时向外扩层，小队列优先，\n把半径 `d` 的大圆拆成两个半径 `d/2` 的小圆。", "tabler-outline/graph", "代表：P1379 八数码难题"),
        ("3", "mint", "剪枝 · IDDFS 与 IDA*", "用 `f(x) = g(x) + h(x)` 乐观估价，\n超出深度上限 `lim` 直接剪掉废枝。", "tabler-outline/target", "代表：P2324 骑士精神"),
        ("4", "amber", "收官 · 选型与避坑", "梳理四类进阶搜索横向对比表、考场决策树，\n以及 4 个最容易丢最优或超时的坑点。", "tabler-outline/list-check", "产出：可迁移模板 + 练单"),
    ]
    cw, ch, gx, gy = 564.0, 198.0, 24.0, 22.0
    for idx, (num, tone, title, desc, icon_name, foot) in enumerate(cards):
        col, row = idx % 2, idx // 2
        cx = C.MARGIN_X + col * (cw + gx)
        cy = 152.0 + row * (ch + gy)
        with s.group(f"rm-{num}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=16, accent_left=C.TONES[tone]["strong"])
            g.icon(icon_name, cx + cw - 52, cy + 20, size=28, fill=C.TONES[tone]["strong"], stroke_width=2)
            C.add_badge_title_row_in(g, cx + 24, cy + 20, cw - 92, num, title, tone=tone, r=18, title_size=22.0)
            C.add_rich_text_in(g, cx + 24, cy + 72, cw - 48, desc, size=19.0, color=C.TEXT_SUB, leading=1.38)
            C.add_chip_in(g, cx + 24, cy + 148, 286, 34, foot, tone=tone, size=16.0)
    C.add_callout(s, "rm-co", 64, 594, 1152, 56, "核心心法：暴搜慢是因为**分支指数爆炸**；三大武器分别从“拆分、会合、估价”三个方向削平指数！", tone="sky", size=19.0)
    C.add_footer(s, 2, TOTAL, FOOTER_LABEL)
    s.save(OUT / "02_roadmap.svg", force=True)


def slide_03_exp_explosion():
    s = C.new_slide(PROJ)
    C.add_header(s, "01 · 破局直觉", "为什么 n = 40 是暴力搜索与折半搜索的分水岭？")
    with s.group("exp-chart", bounds=C.Rect(64, 152, 1152, 318)) as g:
        C.add_card_in(g, 64, 152, 1152, 318, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(92, 170, 620, spans=C.parse_spans("状态规模对比（按对数刻度绘制，`10^{8}` 约 1 秒估算线）", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Log scale x: 10^0 -> 286, 10^13 -> 910 (width 624 => 48.0 px per decade)
        base_x, span_w = 286.0, 624.0
        def lx(exp10: float) -> float:
            return base_x + (exp10 / 13.0) * span_w
        # TLE reference line at 10^8 (drawn behind white-backed pills)
        tx = lx(8.0)
        g.line(tx, 210, tx, 424, stroke="#E86CA0", stroke_width=2.2, dash="6,4")
        C.add_chip_in(g, tx - 86, 426, 172, 32, "约 1 秒红线 10^{8}", tone="pink", size=16.0)
        rows = [
            ("暴力 `2^{20}`", 6.02, "约 1.0 × 10^{6}", "mint", "稳过"),
            ("暴力 `2^{30}`", 9.03, "约 1.1 × 10^{9}", "amber", "超时边缘"),
            ("暴力 `2^{40}`", 12.04, "约 1.1 × 10^{12}", "pink", "运行数小时！"),
            ("折半 `2 × 2^{20}`", 6.32, "约 2.1 × 10^{6}", "sky", "毫秒级秒过！"),
        ]
        for idx, (label, exp10, num_txt, tone, tag) in enumerate(rows):
            ry = 216.0 + idx * 52.0
            g.text(284, ry, 190, spans=C.parse_spans(label, size=18.5, color=C.TEXT, bold=True), size=18.5, leading=1.0, valign="middle", box_h=34, align="end")
            bw = max(24.0, lx(exp10) - base_x)
            tn = C.TONES[tone]
            g.rect(base_x, ry + 3, bw, 28, rx=8, fill=tn["strong"], stroke="none")
            lbl_s = f"{num_txt}（{tag}）"
            lbl_x = base_x + bw + 14.0
            lw = min(296.0, max(130.0, C.est_line_width(lbl_s, 16.5) + 18.0))
            if base_x + bw + 10 < tx + 4 and lbl_x + lw > tx - 4:
                lbl_x = tx + 14.0
            g.text(lbl_x, ry, 286, spans=C.parse_spans(lbl_s, size=16.5, color=tn["text"], bold=True), size=16.5, leading=1.0, valign="middle", box_h=34, align="start")
    with s.group("exp-l", bounds=C.Rect(64, 492, 564, 152)) as g:
        C.add_card_in(g, 64, 492, 564, 152, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 508, 516, "A", "指数减半 = 规模直接开根号", tone="sky", r=17, title_size=21.0)
        C.add_rich_text_in(g, 88, 558, 512, "`sqrt(2^{40}) = 2^{20}`。只要把问题拆成两半独立求解，\n再合并结果，**算力瞬间提升 50 万倍**。", size=18.5, color=C.TEXT_SUB, leading=1.42)
    with s.group("exp-r", bounds=C.Rect(652, 492, 564, 152)) as g:
        C.add_card_in(g, 652, 492, 564, 152, tone="white", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 508, 516, "B", "看到 `n <= 40` 的第一条件反射", tone="mint", r=17, title_size=21.0)
        C.add_rich_text_in(g, 676, 558, 512, "背包值域太大（`10^{18}`）无法 DP，而 `n <= 40` 恰好满足 `2^{n/2} <= 10^{6}` —— 立刻想到**折半搜索**！", size=18.5, color=C.TEXT_SUB, leading=1.42)
    C.add_footer(s, 3, TOTAL, FOOTER_LABEL)
    s.save(OUT / "03_exp_explosion.svg", force=True)


def slide_04_mitm_idea():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 折半搜索", "Meet-in-the-Middle：把一棵巨树劈成两棵小树")
    with s.group("mitm-flow", bounds=C.Rect(64, 156, 1152, 260)) as g:
        C.add_card_in(g, 64, 156, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_flow_node_in(g, 96, 232, 210, 96, "原问题 n 个元素", subtitle="直接搜索 `O(2^{n})`", tone="pink", id="mf-0", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 396, 184, 240, 82, "前半 `[1, mid]`", subtitle="枚举集合 `A`，`O(2^{n/2})`", tone="sky", id="mf-a", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 396, 294, 240, 82, "后半 `[mid+1, n]`", subtitle="枚举集合 `B`，`O(2^{n/2})`", tone="violet", id="mf-b", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 722, 232, 224, 96, "排序 + 快速配对", subtitle="二分 / 双指针合并", tone="amber", id="mf-m", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 1018, 232, 168, 96, "全局答案", subtitle="合法组合总数", tone="mint", id="mf-ans", title_size=19, sub_size=16)
        C.add_arrow_in(g, 306, 264, 394, 226, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 306, 296, 394, 334, color="#8B5CF6", width=2.4)
        C.add_arrow_in(g, 636, 226, 720, 264, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 636, 334, 720, 296, color="#8B5CF6", width=2.4)
        C.add_arrow_in(g, 946, 280, 1016, 280, color="#10B981", width=2.6)
        g.text(96, 384, 1080, spans=C.parse_spans("时间代价：枚举 `2 × 2^{n/2}` + 排序 `O((n/2) · 2^{n/2})` + 配对 `O(2^{n/2})` = **`O(n · 2^{n/2})`**", size=18.0, color=C.TEXT_SUB), size=18.0, leading=1.0, valign="middle", box_h=24, align="start")
    steps = [
        ("1", "sky", "Step 1 · 对半切分", "取 `mid = n >> 1`，两半互不影响，\n各自包含最多 `20` 个元素。"),
        ("2", "violet", "Step 2 · 独立收集", "分别 DFS 出左半合法和 `A`\n与右半合法和 `B`，超限直接剪枝。"),
        ("3", "mint", "Step 3 · 排序统计", "把 `B` 排序后，枚举 `a` 在 `A` 中，\n二分或双指针统计 `b <= M - a`。"),
    ]
    cw = 368.0
    for i, (num, tone, head, body) in enumerate(steps):
        cx = 64.0 + i * (cw + 24.0)
        with s.group(f"mitm-s-{i}", bounds=C.Rect(cx, 442, cw, 204)) as g:
            C.add_card_in(g, cx, 442, cw, 204, tone="white", radius=14, accent_left=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 20, 462, cw - 40, num, head, tone=tone, r=17, title_size=21.0)
            C.add_rich_text_in(g, cx + 20, 518, cw - 40, body, size=18.5, color=C.TEXT_SUB, leading=1.45)
    C.add_footer(s, 4, TOTAL, FOOTER_LABEL)
    s.save(OUT / "04_mitm_idea.svg", force=True)


def slide_05_mitm_when():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 折半搜索", "判断铁律：满足哪三个条件才能使用折半？")
    with s.group("when-l", bounds=C.Rect(64, 154, 564, 412)) as g:
        C.add_card_in(g, 64, 154, 564, 412, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 88, 174, 516, "√", "适用折半的三个黄金条件", tone="mint", r=18, title_size=22.0)
        items = [
            "**目标可合并**：满足结合律，如相加、\n异或 `a ^ b` 或取模相加 `(a + b) mod P`。",
            "**左右相互独立**：选左边某个元素，不会限制右边哪些元素能不能选。",
            "**状态能高效匹配**：已知左边值 `a` 后，能用二分、`unordered_map` 或双指针在 `O(log |B|)` 或 `O(1)` 内查右边。",
            "**规模恰在甜点区**：`n` 通常 `<= 40`（每侧 `<= 2^{20}`），且单向 DP 因值域过大而失效。",
        ]
        C.add_bullets_in(g, 88, 232, 516, items, size=18.5, space_after=16.0, bullet_color="#10B981")
    with s.group("when-r", bounds=C.Rect(652, 154, 564, 412)) as g:
        C.add_card_in(g, 652, 154, 564, 412, tone="white", radius=16, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 676, 174, 516, "!", "不适合直接折半的信号", tone="pink", r=18, title_size=22.0)
        bad = [
            "**强顺序耦合**：例如需要知道两半合并后的复杂全局排列、路径不可交叉。",
            "**`n` 仍太大**：如果 `n = 80`，折半后 `2^{40}` 依旧必炸，需考虑 DP / 贪心 / 构造。",
            "**值域很小能直接 DP**：比如 `M <= 10^{4}` 且 `n = 40`，0/1 背包 `O(nM)` 仅 `4 × 10^{5}`，比折半更快！",
            "**空间吃紧**：`2^{20}` 个 `ll` 约占 `8 MB`，注意两份数组共 `16 MB`；若每半 `2^{23}` 就可能 MLE。",
        ]
        C.add_bullets_in(g, 676, 232, 516, bad, size=18.5, space_after=16.0, bullet_color="#E86CA0")
    C.add_callout(s, "when-co", 64, 592, 1152, 58, "一句话口诀：**能拆分、可合并、能查表，且 `2^{n/2}` 装得下内存** → 果断折半！", tone="sky", size=19.5)
    C.add_footer(s, 5, TOTAL, FOOTER_LABEL)
    s.save(OUT / "05_mitm_when.svg", force=True)


def slide_06_p4799_prob():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 母题一 P4799", "洛谷 P4799《世界冰球锦标赛》题意拆解")
    with s.group("p4799-desc", bounds=C.Rect(64, 152, 1152, 168)) as g:
        C.add_card_in(g, 64, 152, 1152, 168, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 90, 168, 1080, "题", "题目大意（CEOI 2015 Day 2）", tone="sky", r=18, title_size=22.0)
        C.add_rich_text_in(
            g, 90, 222, 1096,
            "有 `n` 场比赛，第 `i` 场门票价格为 `a_{i}`。你共有预算 `m` 元，每场比赛最多买 1 张票。\n求有多少种**买票方案**（含 1 张也不买的空方案），使总花费 **不超过 `m`**。",
            size=20.0, color=C.TEXT, leading=1.46,
        )
    metrics = [
        ("n ≤ 40", "场次规模", "暴力枚举 `2^{40}` 必超时\n折半每侧仅 `2^{20}`", "sky"),
        ("m ≤ 10^{18}", "预算上限", "不能开 `dp[m]` 数组\n全程必须用 `long long`", "pink"),
        ("ans ≤ 2^{40}", "答案上限", "`1.1 × 10^{12}` 超 `int`！\n累加变量 `ans` 须用 `ll`", "amber"),
    ]
    cw = 368.0
    for i, (big, sub, note, tone) in enumerate(metrics):
        cx = 64.0 + i * (cw + 24.0)
        tn = C.TONES[tone]
        with s.group(f"pm-{i}", bounds=C.Rect(cx, 344, cw, 212)) as g:
            C.add_card_in(g, cx, 344, cw, 212, tone="white", radius=14, accent_top=tn["strong"])
            C.add_chip_in(g, cx + 22, 368, 130, 32, sub, tone=tone, size=16.0)
            g.text(cx + cw / 2.0, 412, cw - 36, spans=C.parse_spans(big, size=34.0, color=tn["text"], bold=True), size=34.0, leading=1.0, valign="middle", box_h=46, align="center")
            C.add_rich_text_in(g, cx + 22, 470, cw - 44, note, size=18.0, color=C.TEXT_SUB, leading=1.38, align="center")
    C.add_callout(s, "p4799-s", 64, 582, 1152, 68, "官方样例：`n = 5, m = 1000, a = {100, 1500, 500, 500, 1000}`  →  输出 **`8`**\n（其中 `1500 > m` 在 DFS 中会立刻被 `a[l] <= m - sum` 剪掉！）", tone="mint", size=18.5)
    C.add_footer(s, 6, TOTAL, FOOTER_LABEL)
    s.save(OUT / "06_p4799_prob.svg", force=True)


def slide_07_p4799_split():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 母题一 P4799", "小样例手推（1/3）：左右子集枚举树")
    # Mini sample: n=4, M=10, w={2, 3, 5, 7}
    with s.group("mini-hdr", bounds=C.Rect(64, 146, 1152, 48)) as g:
        C.add_callout_in(g, 64, 146, 1152, 48, "教学小样例：`n = 4, M = 10, w = {2, 3, 5, 7}`  →  劈为左半 `{2, 3}` 与右半 `{5, 7}`", tone="sky", size=19.0)

    def draw_half_tree(g, x0: float, w_card: float, title: str, tone: str, item1: str, item2: str, l1_vals, l2_vals, pruned_idx=None):
        tn = C.TONES[tone]
        C.add_card_in(g, x0, 214, w_card, 376, tone="white", radius=16, accent_top=tn["strong"])
        g.text(x0 + w_card / 2.0, 232, w_card - 40, spans=C.parse_spans(title, size=21.0, color=tn["text"], bold=True), size=21.0, leading=1.0, valign="middle", box_h=30, align="center")
        cx = x0 + w_card / 2.0
        # Level 0 root
        root_y, l1_y, l2_y = 294.0, 386.0, 486.0
        l1_xs = [cx - 140.0, cx + 140.0]
        l2_xs = [cx - 210.0, cx - 70.0, cx + 70.0, cx + 210.0]
        # Draw edges first (strict z-order)
        for i, lx in enumerate(l1_xs):
            g.line(cx, root_y + 22, lx, l1_y - 22, stroke=tn["strong"], stroke_width=2.2)
            lbl = f"不选 {item1}" if i == 0 else f"选 {item1}"
            mx = (cx + lx) / 2.0 + (-44 if i == 0 else 44)
            g.text(mx, (root_y + l1_y) / 2.0 - 12, 90, spans=C.parse_spans(lbl, size=16.0, color=C.TEXT_SUB), size=16.0, leading=1.0, align="center")
        for i, lx in enumerate(l2_xs):
            px = l1_xs[i // 2]
            is_p = (pruned_idx is not None and i == pruned_idx)
            g.line(px, l1_y + 22, lx, l2_y - 24, stroke="#E86CA0" if is_p else tn["strong"], stroke_width=2.0, dash="5,4" if is_p else None)
            lbl = "不选" if i % 2 == 0 else f"+{item2}"
            mx = (px + lx) / 2.0 + (-26 if i % 2 == 0 else 28)
            g.text(mx, (l1_y + l2_y) / 2.0 - 14, 56, spans=C.parse_spans(lbl, size=16.0, color="#BE2E6B" if is_p else C.TEXT_SUB), size=16.0, leading=1.0, align="center")
        # Draw nodes on top
        C.add_graph_node_in(g, cx, root_y, 24, "0", tone=tone, size=19.0)
        for lx, val in zip(l1_xs, l1_vals):
            C.add_graph_node_in(g, lx, l1_y, 24, val, tone=tone, size=19.0)
        for i, (lx, val) in enumerate(zip(l2_xs, l2_vals)):
            is_p = (pruned_idx is not None and i == pruned_idx)
            C.add_graph_node_in(g, lx, l2_y, 25, val, tone="pink" if is_p else "mint", size=19.0)
            if is_p:
                g.text(lx, l2_y + 34, 96, spans=C.parse_spans("超限剪掉", size=16.0, color="#BE2E6B", bold=True), size=16.0, leading=1.0, align="center")
        # Result summary strip
        res = "集合 `A = {0, 2, 3, 5}`" if pruned_idx is None else "集合 `B = {0, 5, 7}`（剪去 12）"
        C.add_chip_in(g, x0 + 96, 542, w_card - 192, 36, res, tone=tone, size=17.5)

    with s.group("tree-l", bounds=C.Rect(64, 214, 564, 376)) as g:
        draw_half_tree(g, 64, 564, "左半子集枚举：`{2, 3}`", "sky", "2", "3", ["0", "2"], ["0", "3", "2", "5"])
    with s.group("tree-r", bounds=C.Rect(652, 214, 564, 376)) as g:
        draw_half_tree(g, 652, 564, "右半子集枚举：`{5, 7}`", "violet", "5", "7", ["0", "5"], ["0", "7", "5", "12"], pruned_idx=3)
    C.add_callout(s, "sp-co", 64, 608, 1152, 48, "每个子集对应从根到叶子的一条路径；`sum > M`（如 `12 > 10`）当场剪枝，不进入 `B`。", tone="amber", size=18.5)
    C.add_footer(s, 7, TOTAL, FOOTER_LABEL)
    s.save(OUT / "07_p4799_split.svg", force=True)


def slide_08_p4799_match():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 母题一 P4799", "小样例手推（2/3）：排序后用 `upper_bound` 配对")
    with s.group("match-card", bounds=C.Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16, accent_top="#10B981")
        g.text(92, 172, 1080, spans=C.parse_spans("将右半排序得 **`B = [0, 5, 7]`**，依次枚举 `A = [0, 2, 3, 5]` 中的 `a`，统计 `b <= M - a` 的个数：", size=20.0, color=C.TEXT), size=20.0, leading=1.0)
        # Header badges
        g.text(170, 224, 120, spans=C.parse_spans("左半 `a`", size=18.0, color=C.PRIMARY_DARK, bold=True), size=18.0, leading=1.0, align="center")
        g.text(350, 224, 140, spans=C.parse_spans("剩余 `M - a`", size=18.0, color=C.TEXT_SUB, bold=True), size=18.0, leading=1.0, align="center")
        g.text(645, 224, 300, spans=C.parse_spans("`B = [0, 5, 7]` 命中绿色格", size=18.0, color="#047857", bold=True), size=18.0, leading=1.0, align="center")
        g.text(1045, 224, 150, spans=C.parse_spans("本行贡献", size=18.0, color="#B45309", bold=True), size=18.0, leading=1.0, align="center")
        rows = [
            ("a = 0", "rem = 10", ["mint", "mint", "mint"], "+3 个"),
            ("a = 2", "rem = 8", ["mint", "mint", "mint"], "+3 个"),
            ("a = 3", "rem = 7", ["mint", "mint", "mint"], "+3 个"),
            ("a = 5", "rem = 5", ["mint", "mint", "slate"], "+2 个"),
        ]
        for idx, (a_txt, rem_txt, tones, cnt_txt) in enumerate(rows):
            ry = 264.0 + idx * 72.0
            g.rect(92, ry - 4, 1096, 62, rx=10, fill="#F8FBFF" if idx % 2 == 0 else "#F4F8FE", stroke="#DFECFB", stroke_width=1.0)
            C.add_chip_in(g, 114, ry + 8, 112, 38, a_txt, tone="sky", size=18.0)
            C.add_arrow_in(g, 236, ry + 27, 278, ry + 27, color=C.PRIMARY, width=2.0)
            C.add_chip_in(g, 286, ry + 8, 128, 38, rem_txt, tone="white", size=17.5)
            C.add_arrow_in(g, 424, ry + 27, 470, ry + 27, color="#10B981", width=2.0)
            C.add_array_strip_in(g, 486, ry + 4, ["0", "5", "7"], cell_w=96, cell_h=46, gap=14, tones=tones, val_size=19.0)
            C.add_chip_in(g, 976, ry + 8, 138, 38, cnt_txt, tone="amber", size=18.0)
    C.add_callout(s, "m-co", 64, 594, 1152, 58, "最终答案：`3 + 3 + 3 + 2` = **`11` 种方案**（包含空集 `0 + 0`，每次 `upper_bound` 返回首个 `> rem` 的下标，正好等于个数！）", tone="mint", size=18.5)
    C.add_footer(s, 8, TOTAL, FOOTER_LABEL)
    s.save(OUT / "08_p4799_match.svg", force=True)


def slide_09_p4799_twoptr():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 母题一 P4799", "小样例手推（3/3）：二分 `upper_bound` vs 双指针")
    with s.group("tp-diag", bounds=C.Rect(64, 152, 1152, 240)) as g:
        C.add_card_in(g, 64, 152, 1152, 240, tone="white", radius=16, accent_top="#8B5CF6")
        g.text(92, 170, 900, spans=C.parse_spans("若把 `A` 和 `B` **同时升序排序**，就能用对撞双指针一次线性扫完：", size=20.0, color=C.TEXT), size=20.0, leading=1.0)
        # Array A
        g.text(184, 246, 98, spans=C.parse_spans("`A` 升序", size=18.5, color=C.PRIMARY_DARK, bold=True), size=18.5, leading=1.0, valign="middle", box_h=48, align="end")
        C.add_array_strip_in(g, 196, 246, ["0", "2", "3", "5"], cell_w=88, cell_h=48, gap=10, tones=["sky", "sky", "sky", "amber"], val_size=19.0)
        g.text(240, 206, 80, spans=C.parse_spans("`i` →", size=17.5, color=C.PRIMARY_DARK, bold=True), size=17.5, leading=1.0, align="center")
        C.add_arrow_in(g, 240, 226, 240, 244, color=C.PRIMARY, width=2.2)

        # Array B
        g.text(792, 246, 98, spans=C.parse_spans("`B` 升序", size=18.5, color="#6D28D9", bold=True), size=18.5, leading=1.0, valign="middle", box_h=48, align="end")
        C.add_array_strip_in(g, 804, 246, ["0", "5", "7"], cell_w=88, cell_h=48, gap=10, tones=["mint", "mint", "slate"], val_size=19.0)
        g.text(944, 206, 80, spans=C.parse_spans("← `j`", size=17.5, color="#BE2E6B", bold=True), size=17.5, leading=1.0, align="center")
        C.add_arrow_in(g, 944, 226, 944, 244, color="#E86CA0", width=2.2)

        C.add_callout_in(g, 108, 316, 1064, 54, "单调性：当 `i` 右移使 `A[i]` 变大时，最大的合法 `j` 只会**单调左移** → `ans += j + 1`（总步数 `O(|A| + |B|)`）", tone="violet", size=18.0)

    with s.group("tp-l", bounds=C.Rect(64, 416, 564, 174)) as g:
        C.add_card_in(g, 64, 416, 564, 174, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 434, 516, "A", "做法 1：排序 `B` + `upper_bound`", tone="sky", r=17, title_size=20.5)
        C.add_bullets_in(g, 88, 482, 512, ["只需排序 `B`，代码 3 行极难写错", "配对耗时 `O(|A| log |B|) = O(n · 2^{n/2})`", "本讲完整源码采用此法，稳妥清晰"], size=17.5, space_after=8)
    with s.group("tp-r", bounds=C.Rect(652, 416, 564, 174)) as g:
        C.add_card_in(g, 652, 416, 564, 174, tone="white", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 434, 516, "B", "做法 2：双排序 + 双指针扫描", tone="mint", r=17, title_size=20.5)
        C.add_bullets_in(g, 676, 482, 512, ["`A, B` 都升序，配对本身降到线性 `O(2^{n/2})`", "总体瓶颈仍在 `sort`，同样是 `O(n · 2^{n/2})`", "卡常题中双指针常数略优于二分"], size=17.5, space_after=8)
    C.add_callout(s, "tp-co", 64, 608, 1152, 48, "工程小贴士：把 `a` 从小到大/大到小排序或先做 `a[i] > m` 过滤，还能进一步减少 `va/vb` 长度！", tone="amber", size=18.0)
    C.add_footer(s, 9, TOTAL, FOOTER_LABEL)
    s.save(OUT / "09_p4799_twoptr.svg", force=True)


def slide_10_p4799_overflow():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 母题一 P4799", "写对折半搜索的两个细节：防溢出与剪枝位置")
    with s.group("ov-l", bounds=C.Rect(64, 156, 564, 396)) as g:
        C.add_card_in(g, 64, 156, 564, 396, tone="white", radius=16, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 176, 516, "!", "易错写法：先加再判会爆 `ll`", tone="pink", r=18, title_size=21.5)
        C.add_code_box_in(g, 88, 232, 516, [
            "if (sum > m)",
            "    return;",
            "dfs(l + 1, r, sum, v);",
            "// 危险: sum + a[l] 可能溢出",
            "dfs(l + 1, r, sum + a[l], v);",
        ], title="risky.cpp", hl_lines=[5], size_px=17.0, line_h_px=24.0)
        C.add_bullets_in(g, 88, 412, 512, [
            "若题目允许 `a_{i} <= 10^{18}` 且 `m <= 10^{18}`，",
            "`sum + a[l]` 最坏可超 `9.22 × 10^{18}` 变负数！",
            "负数反而绕过 `sum > m` 导致错误答案。",
        ], size=18.0, space_after=10.0, bullet_color="#E86CA0")
    with s.group("ov-r", bounds=C.Rect(652, 156, 564, 396)) as g:
        C.add_card_in(g, 652, 156, 564, 396, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 176, 516, "√", "安全写法：移项减法 + 提前剪枝", tone="mint", r=18, title_size=21.5)
        C.add_code_box_in(g, 676, 232, 516, [
            "if (sum > m)",
            "    return;",
            "dfs(l + 1, r, sum, v);",
            "if (a[l] <= m - sum)",
            "    dfs(l + 1, r, sum + a[l], v);",
        ], title="safe.cpp", hl_lines=[4, 5], size_px=17.0, line_h_px=24.0)
        C.add_bullets_in(g, 676, 412, 512, [
            "已知 `sum <= m`，则 `m - sum >= 0` 永不溢出！",
            "先比较再递归，还省下大量无效叶子调用。",
            "同样，统计 `ans` 时务必用 `typedef long long ll;`。",
        ], size=18.0, space_after=10.0, bullet_color="#10B981")
    C.add_callout(s, "ov-co", 64, 578, 1152, 68, "关于 `mid = n >> 1` 边界：左半 `[1, mid]`、右半 `[mid + 1, n]`。\n即使 `n = 1`（`mid = 0`），左半也会安全推入空集 `{0}`，右半枚举 `{0, a[1]}`，**无需特判！**", tone="sky", size=18.5)
    C.add_footer(s, 10, TOTAL, FOOTER_LABEL)
    s.save(OUT / "10_p4799_overflow.svg", force=True)


def slide_11_p4799_code1():
    code_slide_full(
        "11_p4799_code1.svg", 11,
        "02 · 母题一 P4799",
        "P4799 完整 C++17 源码（1/4）：全局框架与 `dfs` 剪枝",
        P4799_CODE[0:11],
        code_title="p4799_part1.cpp",
        start_ln=1, hl_lines=[2, 4, 8, 10],
        left_title="全局结构与类型",
        left_bullets=[
            "`#define Maxn 40` 预留 `+ 5` 安全余量",
            "`va, vb` 分别存左半与右半所有合法子集和",
            "`m`、`a[]`、`sum` 全部使用 `ll` 防溢出",
        ],
        right_title="提前剪枝设计",
        right_bullets=[
            "第 10 行：`sum > m` 提前 return 止损",
            "函数定义与顶层声明之间保持零空行",
            "严守 Allman 独立左大括号排版",
        ],
        right_tone="amber",
        line_h_px=26.5,
    )


def slide_12_p4799_code2():
    code_slide_full(
        "12_p4799_code2.svg", 12,
        "02 · 母题一 P4799",
        "P4799 完整 C++17 源码（2/4）：叶子收集与分支递归",
        P4799_CODE[11:20],
        code_title="p4799_part2.cpp",
        start_ln=12, hl_lines=[12, 14, 17, 18, 19],
        left_title="递归出口与空集",
        left_bullets=[
            "第 12–16 行：`l > r` 到达叶子才入队",
            "全不选的路径自然压入 `0`（计入空集）",
            "引用参数 `&v` 避免每次复制 `vector`",
        ],
        right_title="防溢出分支写法",
        right_bullets=[
            "第 17 行：不选 `a[l]`，总和不变",
            "第 18–19 行：移项判 `a[l] <= m - sum`",
            "绝不先加后判，杜绝 `ll` 加法溢出",
        ],
        right_tone="mint",
        line_h_px=26.5,
    )


def slide_13_p4799_code3():
    code_slide_full(
        "13_p4799_code3.svg", 13,
        "02 · 母题一 P4799",
        "P4799 完整 C++17 源码（3/4）：读入与对半搜索",
        P4799_CODE[20:30],
        code_title="p4799_part3.cpp",
        start_ln=21, hl_lines=[23, 24, 28, 29, 30],
        left_title="高速流 I/O 习惯",
        left_bullets=[
            "第 23–24 行：解绑同步流加速读写",
            "全程统一 `cin / cout` 与 `'\\n'` 换行",
            "1-indexed 读入 `a[1..n]` 清晰直观",
        ],
        right_title="对称劈半调用",
        right_bullets=[
            "第 28 行：`mid = n >> 1` 平分两半",
            "左半 `[1, mid]` 收集到 `va`",
            "右半 `[mid + 1, n]` 收集到 `vb`",
        ],
        right_tone="sky",
        line_h_px=26.5,
    )


def slide_14_p4799_code4():
    code_slide_full(
        "14_p4799_code4.svg", 14,
        "02 · 母题一 P4799",
        "P4799 完整 C++17 源码（4/4）：排序与二分统计",
        P4799_CODE[30:40],
        code_title="p4799_part4.cpp",
        start_ln=31, hl_lines=[31, 32, 35, 36],
        left_title="核心合并统计",
        left_bullets=[
            "第 31 行：只需升序排序右半 `vb`",
            "第 35 行：`rem = m - va[i]` 剩余预算",
            "第 36 行：`upper_bound` 统计 `<= rem` 个数",
        ],
        right_title="编译与实测核验",
        right_bullets=[
            "`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`",
            "样例 `5 1000` → **`8`**；小样例 → **`11`**",
            "极限 `n = 40, m = 10^{18}` → **`41`** 秒过",
        ],
        right_tone="mint",
        line_h_px=26.5,
    )


def slide_15_p4799_summary():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 母题一 P4799", "折半搜索家族：同一个套路还能解哪些题？")
    with s.group("mitm-tbl", bounds=C.Rect(64, 154, 1152, 328)) as g:
        C.add_table_in(
            g, 64, 154, 1152, 328,
            ["常见变式题型", "经典例题", "合并查表工具", "关键转化点", "复杂度"],
            [
                ["子集和计数", "洛谷 P4799 世界冰球锦标赛", "排序 + `upper_bound`", "统计 `a + b <= M`", "O(n · 2^{n/2})"],
                ["最接近目标和", "洛谷 P10484 送礼物", "排序 + `upper_bound`", "找最大 `<= M - a`", "O(n · 2^{n/2})"],
                ["网格异或路径", "CF 1006F Xor-Paths", "对角线 + `map` 统计", "沿主/副对角线会合", "O(C(n+m,n))"],
                ["开关灯最少步", "洛谷 P2962 Lights G", "状态压 `ll` + `map`", "保留最小翻转次数", "O(n · 2^{n/2})"],
            ],
            [184, 290, 224, 266, 188],
            header_size=19.0, cell_size=18.0,
            aligns=["center", "start", "center", "center", "center"],
            row_tones=[None, None, None, "sky"],
            col_code={4},
        )
    C.add_callout(s, "ms-co", 64, 514, 1152, 116, "折半搜索本质上是一种**“分治 + 查表”**思想，远不止于 1D 数组！\n只要前半集合 `A` 与后半集合 `B` 能在中间截面拼接（子集、路径或方程组 `ax^{3}+bx^{3}=0`），就能把指数砍半。", tone="sky", size=19.0)
    C.add_footer(s, 15, TOTAL, FOOTER_LABEL)
    s.save(OUT / "15_p4799_summary.svg", force=True)


def slide_16_bibfs_idea():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 双向 BFS", "单向 BFS 面积爆炸 vs 双向 BFS 迎击省大半")
    # Left card: single BFS big circle
    with s.group("bi-l", bounds=C.Rect(64, 154, 564, 412)) as g:
        C.add_card_in(g, 64, 154, 564, 412, tone="white", radius=16, accent_top="#E86CA0")
        g.text(346, 174, 480, spans=C.parse_spans("单向 BFS：从起点盲目扩完半径 `d`", size=21.0, color="#BE2E6B", bold=True), size=21.0, leading=1.0, valign="middle", box_h=30, align="center")
        # Big pink circle centered at (346, 368), r=128
        g.circle(346, 368, 128, fill="#FDF0F6", stroke="#E86CA0", stroke_width=2.2, dash="6,4")
        g.circle(346, 368, 78, fill="#FCE4F0", stroke="#F5B7D2", stroke_width=1.4)
        C.add_graph_node_in(g, 346, 368, 22, "S", tone="pink", size=19.0)
        C.add_graph_node_in(g, 474, 368, 20, "T", tone="mint", size=18.0)
        g.text(346, 514, 480, spans=C.parse_spans("搜索量约 **`O(b^{d})`**（覆盖整片巨圆）", size=19.0, color="#BE2E6B", bold=True), size=19.0, leading=1.0, valign="middle", box_h=30, align="center")

    # Right card: bidirectional BFS two small circles
    with s.group("bi-r", bounds=C.Rect(652, 154, 564, 412)) as g:
        C.add_card_in(g, 652, 154, 564, 412, tone="white", radius=16, accent_top="#10B981")
        g.text(934, 174, 480, spans=C.parse_spans("双向 BFS：各自扩半径 `d / 2` 相遇", size=21.0, color="#047857", bold=True), size=21.0, leading=1.0, valign="middle", box_h=30, align="center")
        # Two small circles r=66
        g.circle(864, 368, 68, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=2.2)
        g.circle(1004, 368, 68, fill="#FDF0F6", stroke="#E86CA0", stroke_width=2.2)
        # Overlap highlight pill
        C.add_chip_in(g, 894, 350, 80, 34, "相遇!", tone="mint", size=16.0)
        C.add_graph_node_in(g, 816, 368, 22, "S", tone="sky", size=19.0)
        C.add_graph_node_in(g, 1052, 368, 22, "T", tone="pink", size=19.0)
        g.text(934, 456, 480, spans=C.parse_spans("蓝区（正向 `vis=1`） + 粉区（反向 `vis=2`）", size=16.5, color=C.TEXT_SUB), size=16.5, leading=1.0, align="center")
        g.text(934, 514, 480, spans=C.parse_spans("搜索量约 **`2 × O(b^{d/2})`**（体积骤降！）", size=19.0, color="#047857", bold=True), size=19.0, leading=1.0, valign="middle", box_h=30, align="center")

    C.add_callout(s, "bi-co", 64, 592, 1152, 58, "几何直觉：假设分支因子 `b = 3, d = 14`，单向要扩 `3^{14}` 约 `478 万`，双向只需 `2 × 3^{7}` 约 `4374` —— **快 1000 倍！**", tone="mint", size=19.0)
    C.add_footer(s, 16, TOTAL, FOOTER_LABEL)
    s.save(OUT / "16_bibfs_idea.svg", force=True)


def build_part1():
    slide_01_cover()
    slide_02_roadmap()
    slide_03_exp_explosion()
    slide_04_mitm_idea()
    slide_05_mitm_when()
    slide_06_p4799_prob()
    slide_07_p4799_split()
    slide_08_p4799_match()
    slide_09_p4799_twoptr()
    slide_10_p4799_overflow()
    slide_11_p4799_code1()
    slide_12_p4799_code2()
    slide_13_p4799_code3()
    slide_14_p4799_code4()
    slide_15_p4799_summary()
    slide_16_bibfs_idea()
