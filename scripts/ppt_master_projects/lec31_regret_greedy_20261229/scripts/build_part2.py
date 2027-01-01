"""Lecture 31 SVG builders — Part 2 (Slides 25-42): P1484, Summary, Pitfalls, MCMF, Homework."""

from __future__ import annotations

import math

from build_common import C, FOOTER_LABEL, OUT, P1484_CODE, PROJ, TOTAL
from build_part1 import _code_slide, _save


# ---------------------------------------------------------------------------
# Section 4: 母题三 P1484《种树》(Slides 25-36)
# ---------------------------------------------------------------------------
def s25_p1484_stmt():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P1484", "洛谷 P1484《种树》题意与约束")
    with s.group("p14-st-l", bounds=C.Rect(64, 152, 680, 422)) as g:
        C.add_card_in(g, 64, 152, 680, 422, tone="white", radius=16, accent_top="#10B981")
        C.add_badge_title_row_in(g, 88, 174, 632, "题", "问题简述（相邻互斥选 k）", tone="mint", r=18, title_size=22.5)
        C.add_bullets_in(g, 88, 232, 632, [
            "一条直线排有 **`n`** 个树坑，第 `i` 个树坑的获利为 **`a_{i}`**。",
            "最多只能种 **`k`** 棵树（**允许种不满，甚至一棵不种**！）。",
            "任意两棵树**不能种在相邻的两个树坑**。",
            "`a_{i}` **可以为负数**，求能获得的最大总获利。",
        ], size=19.5, space_after=14)
        chips = [("n ≤ 5 × 10^{5}", "mint"), ("|a_{i}| ≤ 10^{6}", "amber"), ("最多选 k 棵", "sky"), ("可有负数", "pink")]
        cx = 88.0
        for label, tone in chips:
            C.add_chip_in(g, cx, 496, 148, 40, label, tone=tone, size=16.5)
            cx += 160.0

    with s.group("p14-st-r", bounds=C.Rect(768, 152, 448, 422)) as g:
        C.add_card_in(g, 768, 152, 448, 422, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 792, 174, 400, "例", "样例对比（n = 5, k = 2）", tone="sky", r=18, title_size=22.0)
        C.add_array_strip_in(g, 792, 250, ["7", "10", "8", "1", "2"], cell_w=68, cell_h=50, gap=12, tones=["mint", "pink", "mint", "slate", "slate"], indices=["1", "2", "3", "4", "5"], val_size=19.0, center_in=(792, 400))
        C.add_callout_in(g, 792, 336, 400, 92, "直觉拿最大值 `10` 再拿 `2`：\n总获利 = **`12`**（错失更优解！）", tone="pink", size=17.5, bold=False, align="start")
        C.add_callout_in(g, 792, 448, 400, 92, "最优选择坑位 `1` 与 `3`：\n总获利 = `7 + 8` = **`15`**（√）", tone="mint", size=17.5, bold=False, align="start")

    C.add_callout(s, "p14-st-tip", 64, 598, 1152, 54, "为什么不能 DP？朴素状态 `dp[n][k]` 复杂度 **`O(nk)`** 约 `10^{11}`，必 TLE / MLE！", tone="pink", size=19.5)
    C.add_footer(s, 25, TOTAL, FOOTER_LABEL)
    _save(s, "25_p1484_stmt.svg")


def s26_p1484_fail():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P1484", "直接选最大为什么会翻车？怎么给它“反悔键”？")
    # Visual top comparison on [7, 10, 8, 1, 2], k=2
    with s.group("p14-fail-top", bounds=C.Rect(64, 152, 1152, 232)) as g:
        C.add_card_in(g, 64, 152, 1152, 232, tone="white", radius=16, accent_top="#E86CA0")
        g.text(90, 170, 900, spans=C.parse_spans("数组 `[7, 10, 8, 1, 2]`，最多选 `k = 2` 个不相邻坑位：", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Row 1: naive
        C.add_chip_in(g, 90, 230, 168, 38, "直接选最大 ×", tone="pink", size=16.5)
        C.add_array_strip_in(g, 286, 224, ["7", "10", "8", "1", "2"], cell_w=82, cell_h=48, gap=14, tones=["slate", "pink", "slate", "slate", "pink"], val_size=19.0)
        g.text(790, 232, 390, spans=C.parse_spans("封死左右 `7, 8` → `10 + 2 = 12`", size=19.0, color="#BE2E6B", bold=True), size=19.0, leading=1.0)
        # Row 2: regret
        C.add_chip_in(g, 90, 308, 168, 38, "同时换左右 √", tone="mint", size=16.5)
        C.add_array_strip_in(g, 286, 302, ["7", "10", "8", "1", "2"], cell_w=82, cell_h=48, gap=14, tones=["mint", "slate", "mint", "slate", "slate"], val_size=19.0)
        g.text(790, 310, 390, spans=C.parse_spans("弃 `10` 换 `7 + 8` → **`15`（+3！）**", size=19.0, color="#047857", bold=True), size=19.0, leading=1.0)

    # Bottom dual insight cards
    with s.group("p14-fail-l", bounds=C.Rect(64, 408, 564, 168)) as g:
        C.add_card_in(g, 64, 408, 564, 168, tone="white", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 88, 426, 516, "?", "关键性质：要么选 `x`，要么同选 `L, R`", tone="amber", r=16, title_size=20.0)
        C.add_rich_text_in(g, 88, 474, 516, "选了 `x` 就堵死 `L` 和 `R`。如果以后发现**不选 `x` 更好**，\n那就一定是因为同时选了 `L` 和 `R` 来替换掉 `x`！\n（不可能只选 `L` 不选 `x`——因为 `x ≥ L`！）", size=17.5, color=C.TEXT_SUB, leading=1.36)
    with s.group("p14-fail-r", bounds=C.Rect(652, 408, 564, 168)) as g:
        C.add_card_in(g, 652, 408, 564, 168, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 676, 426, 516, "!", "反悔价格：把 `L, x, R` 打包成 1 个新点", tone="violet", r=16, title_size=20.0)
        C.add_rich_text_in(g, 676, 474, 516, "新节点的价值 = **`a[L] + a[R] - a[x]`**！\n在样例里：`7 + 8 - 10 = 5`！\n之后堆顶比较 `5` 和 `2`，**果断选 `5` 完成反悔**！", size=17.5, color=C.TEXT, leading=1.36)
    C.add_callout(s, "p14-fail-tip", 64, 598, 1152, 54, "天才构想：**双向链表维护相邻关系**，把相邻 3 个点原地合并成一个“反悔超级节点”！", tone="mint", size=19.0)
    C.add_footer(s, 26, TOTAL, FOOTER_LABEL)
    _save(s, "26_p1484_fail.svg")


def s27_p1484_merge_topo():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P1484", "核心拓扑变化：`L - x - R` 合并为新节点")
    with s.group("topo-before", bounds=C.Rect(64, 150, 1152, 186)) as g:
        C.add_card_in(g, 64, 150, 1152, 186, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 168, 156, 32, "合并前 · 双向链表", tone="sky", size=16.0)
        # Nodes: preL -- L -- x -- R -- nexR
        xs = [170, 396, 640, 884, 1110]
        labels = ["pre_{L}", "L", "x", "R", "nex_{R}"]
        subs = ["前驱邻点", "左邻 w_{L}", "本次选中 w_{x}", "右邻 w_{R}", "后继邻点"]
        tones = ["slate", "amber", "sky", "amber", "slate"]
        ids = ["tb0", "tb1", "tb2", "tb3", "tb4"]
        # Draw doubly-linked arrows FIRST (Z-order behind circles!)
        for i in range(4):
            x1, x2 = xs[i] + 42, xs[i + 1] - 42
            g.line(x1, 236, x2, 236, stroke="#64748B", stroke_width=2.2, marker_end="arrow")
            g.line(x2, 250, x1, 250, stroke="#94A3B8", stroke_width=2.0, marker_end="arrow")
        # Draw dashed highlight box around L - x - R (wraps nodes AND labels cleanly!)
        g.rect(334, 192, 612, 126, rx=14, fill="none", stroke="#8B5CF6", stroke_width=2.0, dash="6,5")
        for cx, lb, sub, tn, nid in zip(xs, labels, subs, tones, ids):
            C.add_graph_node_in(g, cx, 243, 40, lb, tone=tn, size=18.5, id=nid)
            g.text(cx, 294, 150, spans=C.parse_spans(sub, size=15.5, color=C.TEXT_SUB, bold=(tn == "sky")), size=15.5, leading=1.0, align="center")

    # Down arrow between BEFORE and AFTER
    with s.group("topo-mid", bounds=C.Rect(64, 342, 1152, 46)) as g:
        C.add_arrow_in(g, 640, 344, 640, 386, color="#8B5CF6", width=3.0)
        C.add_chip_in(g, 668, 347, 412, 34, "删除 L, R（vis=true）· 原地改写 x 权值与指针", tone="violet", size=16.0)

    with s.group("topo-after", bounds=C.Rect(64, 394, 1152, 188)) as g:
        C.add_card_in(g, 64, 394, 1152, 188, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 412, 176, 32, "合并后 · 指针重连", tone="violet", size=16.0)
        # Double arrows directly between preL(170) -- x'(640) -- nexR(1110)
        g.line(212, 480, 502, 480, stroke="#8B5CF6", stroke_width=2.6, marker_end="arrow")
        g.line(502, 494, 212, 494, stroke="#8B5CF6", stroke_width=2.2, marker_end="arrow")
        g.line(778, 480, 1068, 480, stroke="#8B5CF6", stroke_width=2.6, marker_end="arrow")
        g.line(1068, 494, 778, 494, stroke="#8B5CF6", stroke_width=2.2, marker_end="arrow")
        # Deleted tombstones (subtle below line)
        C.add_chip_in(g, 300, 526, 118, 30, "L 已删 vis", tone="slate", size=15.0)
        C.add_chip_in(g, 862, 526, 118, 30, "R 已删 vis", tone="slate", size=15.0)
        # Active nodes
        C.add_graph_node_in(g, 170, 487, 40, "pre_{L}", tone="slate", size=18.0)
        C.add_flow_node_in(g, 504, 446, 272, 82, "新节点 x'", subtitle="权值 = w_{L} + w_{R} - w_{x}", tone="violet", title_size=20.0, sub_size=17.0)
        C.add_graph_node_in(g, 1110, 487, 40, "nex_{R}", tone="slate", size=18.0)
        # Pointer update captions
        g.text(356, 448, 220, spans=C.parse_spans("`pre[x] = pre[L]`", size=16.0, color="#6D28D9"), size=16.0, leading=1.0, align="center")
        g.text(924, 448, 220, spans=C.parse_spans("`nex[x] = nex[R]`", size=16.0, color="#6D28D9"), size=16.0, leading=1.0, align="center")

    C.add_callout(s, "topo-tip", 64, 598, 1152, 54, "千万别漏反向指针！重连 4 步：`pre[x]=pre[L]`、`nex[x]=nex[R]`、`nex[pre[x]]=x`、`pre[nex[x]]=x`。", tone="amber", size=18.0)
    C.add_footer(s, 27, TOTAL, FOOTER_LABEL)
    _save(s, "27_p1484_merge_topo.svg")


def s28_p1484_proof():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P1484", "严谨证明：选新点 = 撤回 `x` 并同时选 `L` 与 `R`")
    cards = [
        ("1", "sky", "收益恒等式（代数精确）", "第 1 次选 `x` 已计入：`+w_{x}`。\n若之后又选中合并点 `x'`：`+(w_{L} + w_{R} - w_{x})`。\n两笔相加：\n**`w_{x} + (w_{L} + w_{R} - w_{x}) = w_{L} + w_{R}`**！"),
        ("2", "mint", "树的数量严格匹配", "撤销了 `x`（`-1` 棵），同时新种了 `L` 和 `R`（`+2` 棵）。\n净增棵数 = **`-1 + 2 = +1`** 棵！\n恰好对应循环 `cnt++` 加 1 步！"),
        ("3", "violet", "相邻互斥自动保持", "合并点 `x'` 的新邻居是 **`pre_{L}` 与 `nex_{R}`**。\n• 不选 `x'`：禁 `L, R`（等同只选 `x`）\n• 选了 `x'`：禁 `pre_{L}, nex_{R}`\n**新旧互斥边界完全一致！**"),
    ]
    cw = 368.0
    for i, (num, tone, title, body) in enumerate(cards):
        cx = 64 + i * (cw + 24)
        with s.group(f"p14-pf-{num}", bounds=C.Rect(cx, 154, cw, 294)) as g:
            C.add_card_in(g, cx, 154, cw, 294, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 176, cw - 36, num, title, tone=tone, r=17, title_size=20.0)
            C.add_rich_text_in(g, cx + 18, 232, cw - 36, body, size=18.0, color=C.TEXT_SUB, leading=1.42)

    # Bottom inductive note
    with s.group("p14-pf-bot", bounds=C.Rect(64, 470, 1152, 112)) as g:
        C.add_card_in(g, 64, 470, 1152, 112, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 88, 486, 1100, "!", "那如果“反悔的反悔”发生了呢？（连续合并）", tone="amber", r=16, title_size=20.0)
        C.add_rich_text_in(g, 88, 532, 1100, "完全照常成立！每选一次新合并点，等价于把奇偶交错的一整段区间 `[l, r]` 全部**反转选中状态**（选 → 不选，不选 → 选），\n选中棵数永远净增 `+1`，**无需任何递归或特判！**", size=17.5, color=C.TEXT, leading=1.34)
    C.add_callout(s, "p14-pf-tip", 64, 598, 1152, 54, "这就是反悔贪心最迷人的地方：**一个公式同时完成“撤销、选双邻、维持互斥”三件事！**", tone="violet", size=19.0)
    C.add_footer(s, 28, TOTAL, FOOTER_LABEL)
    _save(s, "28_p1484_proof.svg")


def s29_p1484_trace_step():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P1484", "分步手推：`[7, 10, 8, 1, 2], k = 2` 全程演化")
    steps = [
        ("0", "slate", "初始状态（cnt = 0）", "链表：`7 - 10 - 8 - 1 - 2`", ["7", "10", "8", "1", "2"], ["white", "sky", "white", "white", "white"], "大根堆顶 = `10`（id=2）\n当前 `ans = 0`"),
        ("1", "sky", "第 1 轮（cnt = 1）：选 10", "删 `7, 8`；合并 `7+8-10 = 5`", ["5", "1", "2"], ["violet", "white", "white"], "链表：`5 - 1 - 2`（id=2 变 5）\n`ans = 10`"),
        ("2", "mint", "第 2 轮（cnt = 2）：选 5", "堆顶 `5 > 2 > 1`，直接反悔！", ["5", "1", "2"], ["mint", "white", "white"], "等价撤 `10`、改选 `7` 和 `8`\n**最终 `ans = 15` √**"),
    ]
    cw = 368.0
    for i, (num, tone, head, sub, arr, atones, foot) in enumerate(steps):
        cx = 64 + i * (cw + 24)
        with s.group(f"p14-tr-{num}", bounds=C.Rect(cx, 156, cw, 356)) as g:
            C.add_card_in(g, cx, 156, cw, 356, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 176, cw - 36, num, head, tone=tone, r=16, title_size=19.0)
            C.add_rich_text_in(g, cx + 18, 228, cw - 36, sub, size=17.5, color=C.TEXT_SUB, align="center")
            g.text(cx + cw / 2.0, 272, cw - 36, spans=C.parse_spans("当前有效链表节点", size=15.5, color=C.TEXT_MUTED), size=15.5, leading=1.0, align="center")
            bw = 54.0 if len(arr) == 5 else 78.0
            bgap = 8.0 if len(arr) == 5 else 16.0
            C.add_array_strip_in(g, cx, 306, arr, cell_w=bw, cell_h=50, gap=bgap, tones=atones, val_size=19.0, center_in=(cx, cw))
            C.add_callout_in(g, cx + 18, 392, cw - 36, 98, foot, tone=tone, size=17.5, bold=False)

    # Bottom check line: what happened to vis[]
    C.add_callout(s, "p14-tr-tip", 64, 536, 1152, 116, "追踪墓碑 `vis[]` 与复用下标的小技巧：\n第 1 轮把 `id=1 (7)` 与 `id=3 (8)` 标记为 `vis=true`（它们留在堆里的旧副本以后弹出时直接跳过）；\n**新节点直接复用下标 `x = 2`**，覆盖 `a[2] = 5` 并重新 `q.push({5, 2})`！不用额外申请新节点编号，省内存又零冲突！", tone="sky", size=18.0)
    C.add_footer(s, 29, TOTAL, FOOTER_LABEL)
    _save(s, "29_p1484_trace_step.svg")


def s30_p1484_lazy_stop():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P1484", "三大工程护航：懒惰删除、负数早停与哨兵")
    cards = [
        ("1", "sky", "懒惰删除 `vis[]`", "C++ `priority_queue` 不支持任意位置删除。\n删除邻点 `L, R` 时只打标记：\n`vis[L] = vis[R] = true;`\n每次取堆顶前先清墓碑：\n`while (!q.empty() && vis[q.top().id])`\n`    q.pop();`", "核心：每个节点最多进堆 2 次，均摊 `O(log n)`。"),
        ("2", "pink", "负数收益早停", "题目要求“**最多**种 `k` 棵树”，\n并不是必须凑满 `k` 棵！\n清完墓碑后立刻检查：\n`if (q.empty() || q.top().val <= 0)`\n`    break;`\n再选下去只会拉低总收益！", "特例：若全为负数，直接输出 `0`！"),
        ("3", "amber", "哨兵防越界 `-INF`", "如果 `x = 1` 或 `x = n` 在边界，\n`L = 0` 或 `R = n + 1` 没有真实树坑。\n初始化哨兵：\n`a[0] = a[n + 1] = -INF;`\n`pre[0] = 0; nex[n + 1] = n + 1;`\n合并后变为巨负，触发早停！", "设 `INF = 10^{15}`，两数相加\n绝不爆 `long long`！"),
    ]
    cw = 368.0
    for i, (num, tone, title, body, tip) in enumerate(cards):
        cx = 64 + i * (cw + 24)
        with s.group(f"p14-ls-{num}", bounds=C.Rect(cx, 152, cw, 424)) as g:
            C.add_card_in(g, cx, 152, cw, 424, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 174, cw - 36, num, title, tone=tone, r=17, title_size=20.5)
            C.add_rich_text_in(g, cx + 18, 228, cw - 36, body, size=17.0, color=C.TEXT, leading=1.42)
            C.add_callout_in(g, cx + 18, 472, cw - 36, 84, tip, tone=tone, size=16.5, bold=False)

    C.add_callout(s, "p14-ls-tip", 64, 598, 1152, 54, "为什么 `-INF` 别乱写 `-LLONG_MAX`？因为 `a[L] + a[R]` 会**负溢出回绕成正数**（超大坑！）", tone="pink", size=18.5)
    C.add_footer(s, 30, TOTAL, FOOTER_LABEL)
    _save(s, "30_p1484_lazy_stop.svg")


def s31_p1484_ring():
    s = C.new_slide(PROJ)
    C.add_header(s, "05 · 母题三 P1484", "变形对比：链状 P1484 vs 环状 P1792《种树》")
    # Left: Linear P1484
    with s.group("ring-l", bounds=C.Rect(64, 152, 564, 422)) as g:
        C.add_card_in(g, 64, 152, 564, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 174, 516, "链", "链状版：洛谷 P1484《种树》", tone="sky", r=18, title_size=21.5)
        # Linear diagram with sentinels
        xs = [122, 232, 346, 460, 570]
        for i in range(4):
            g.line(xs[i] + 28, 286, xs[i + 1] - 28, 286, stroke="#64748B", stroke_width=2.0)
        for cx, lb, tn in zip(xs, ["0", "1", "2", "...", "n+1"], ["pink", "sky", "sky", "slate", "pink"]):
            C.add_graph_node_in(g, cx, 286, 26, lb, tone=tn, size=15.0)
        C.add_bullets_in(g, 88, 348, 516, [
            "头尾不是邻居，需要 **`a[0] = a[n + 1] = -INF`** 哨兵",
            "题目问“**最多**选 `k` 棵”，遇 `val ≤ 0` 立刻 `break`",
            "最大可选数量 `ceil(n / 2)`，无需特判无解",
        ], size=18.0, space_after=12)

    # Right: Ring P1792
    with s.group("ring-r", bounds=C.Rect(652, 152, 564, 422)) as g:
        C.add_card_in(g, 652, 152, 564, 422, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_badge_title_row_in(g, 676, 174, 516, "环", "环状版：洛谷 P1792《种树》", tone="violet", r=18, title_size=21.5)
        # Circular 6-node diagram (cx=934, cy=288, R=46)
        rcx, rcy, rr = 934.0, 288.0, 46.0
        pts = [(rcx + rr * math.cos(math.radians(-90 + i * 60)), rcy + rr * math.sin(math.radians(-90 + i * 60))) for i in range(6)]
        for i in range(6):
            p1, p2 = pts[i], pts[(i + 1) % 6]
            g.line(p1[0], p1[1], p2[0], p2[1], stroke="#8B5CF6", stroke_width=2.2)
        for i, (px, py) in enumerate(pts):
            lbl = "n" if i == 5 else str(i + 1)
            C.add_graph_node_in(g, px, py, 18, lbl, tone="violet" if i in (0, 5) else "sky", size=15.0)
        C.add_bullets_in(g, 676, 376, 516, [
            "只需改 2 行：**`pre[1] = n; nex[n] = 1;`**（免哨兵！）",
            "题目要求“**恰好**种 `k` 棵”，去掉 `val ≤ 0` 早停",
            "开头加特判：**`if (k > n / 2)` 输出 `Error!`**",
        ], size=18.0, space_after=10)

    C.add_callout(s, "ring-tip", 64, 598, 1152, 54, "一题通两题：掌握 P1484 的链表合并后，**环状 P1792 只需改动 3 行就能轻松拿下！**", tone="violet", size=19.0)
    C.add_footer(s, 31, TOTAL, FOOTER_LABEL)
    _save(s, "31_p1484_ring.svg")


def s32_p1484_code_1():
    _code_slide(
        32, "32_p1484_code_1.svg",
        "05 · 母题三 P1484", "P1484 完整 C++17 源码（1/5）：结构体与堆比较",
        P1484_CODE[0:14],
        code_title="p1484.cpp (1/5)", start_ln=1, hl_lines=[3, 10, 12],
        top_title="哨兵常量与大根堆结点",
        top_bullets=[
            "第 2–3 行：`Maxn = 500000`，`INF = 10^{15}`",
            "第 6–9 行：`node` 绑住权值 `val` 和坑位 `id`",
            "第 10–13 行：`val < b.val` 构造**大根堆**",
        ],
        bot_title="为什么存 `val` 不直接查 `a[id]`？",
        bot_bullets=[
            "`a[id]` 在合并时会被原地改写",
            "旧副本仍在堆中，必须自带当时 `val` 对比",
            "出堆时靠 `vis[id]` 判断是不是过期墓碑",
        ],
        callout="避坑：在 `struct node` 中写 `operator <` 时，末尾别忘加 `const` 修饰符！",
        callout_tone="sky", size_px=17.5, line_h_px=27.0,
    )


def s33_p1484_code_2():
    _code_slide(
        33, "33_p1484_code_2.svg",
        "05 · 母题三 P1484", "P1484 完整 C++17 源码（2/5）：数组与避撞名",
        P1484_CODE[14:24],
        code_title="p1484.cpp (2/5)", start_ln=15, hl_lines=[16, 17, 24],
        top_title="全局静态数组清单",
        top_bullets=[
            "第 15 行：`a[]` 存当前有效节点权值（`ll`）",
            "第 16 行：`pre[]` 与 `nex[]` 维护双向链表",
            "第 17 行：`vis[]` 标记已删除墓碑节点",
        ],
        bot_title="防撞名规范提醒",
        bot_bullets=[
            "严禁写成 `next[]`！会撞上 `std::next`",
            "按 `CPP_STYLE_SPEC.md` 统一命名为 **`nex[]`**",
            "全局静态数组自动清零，`vis[]` 初始全 `false`",
        ],
        callout="细节：`using namespace std;` 下，`nex` 是最安全顺手的前向/后继数组名。",
        callout_tone="amber", size_px=18.0, line_h_px=29.5,
    )


def s34_p1484_code_3():
    _code_slide(
        34, "34_p1484_code_3.svg",
        "05 · 母题三 P1484", "P1484 完整 C++17 源码（3/5）：建链与哨兵",
        P1484_CODE[24:36],
        code_title="p1484.cpp (3/5)", start_ln=25, hl_lines=[28, 29, 32, 33],
        top_title="初始化双向链表",
        top_bullets=[
            "第 28–29 行：`pre[i] = i - 1; nex[i] = i + 1;`",
            "第 30 行：初始 `n` 个坑位全部压入大根堆",
            "第 32–35 行：左右边界 `0` 和 `n + 1` 置 `-INF`",
        ],
        bot_title="哨兵自环妙用",
        bot_bullets=[
            "`pre[0] = 0; nex[n + 1] = n + 1;`",
            "后续哪怕连续修改指针也不会越界访问数组",
            "想改环状 P1792：替换 32–35 行为 `pre[1]=n; nex[n]=1;`",
        ],
        callout="时间复杂度：建链 + 初始 `n` 次 `push`，耗时 `O(n log n)`。",
        callout_tone="mint", size_px=18.0, line_h_px=28.0,
    )


def s35_p1484_code_4():
    _code_slide(
        35, "35_p1484_code_4.svg",
        "05 · 母题三 P1484", "P1484 完整 C++17 源码（4/5）：懒删与早停",
        P1484_CODE[36:46],
        code_title="p1484.cpp (4/5)", start_ln=37, hl_lines=[39, 41, 46],
        top_title="每轮取最优 4 步曲",
        top_bullets=[
            "第 39–40 行：循环弹出 `vis[id] == true` 的墓碑",
            "第 41–42 行：堆空或 `val ≤ 0` 立刻早停 `break`",
            "第 43–46 行：确认有效正收益，累加进 `ans`",
        ],
        bot_title="容易忽略的 Bug",
        bot_bullets=[
            "第 39 行必须写 **`while`**，绝不能写成 `if`！",
            "因为堆顶可能连续堆着好几个过期墓碑",
            "清完墓碑再判断 `q.empty()`，顺序不可颠倒",
        ],
        callout="安全防线：每次 `q.top()` 前都有 `!q.empty()` 兜底，绝对不会段错误 RE。",
        callout_tone="pink", size_px=17.5, line_h_px=29.5,
    )


def s36_p1484_code_5():
    _code_slide(
        36, "36_p1484_code_5.svg",
        "05 · 母题三 P1484", "P1484 完整 C++17 源码（5/5）：合并与重连",
        P1484_CODE[46:58],
        code_title="p1484.cpp (5/5)", start_ln=47, hl_lines=[48, 49, 50, 51, 52, 53, 54],
        top_title="合并 7 行核心代码",
        top_bullets=[
            "第 47–48 行：原地把 `a[x]` 改成 `a[L] + a[R] - a[x]`",
            "第 49 行：同步把左右邻 `L, R` 标为已删除",
            "第 50–54 行：重连 4 条指针，压回新节点",
        ],
        bot_title="编译与实测结果",
        bot_bullets=[
            "`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`",
            "0 警告 0 错误，通过 200 组随机 DP 对拍",
            "演示 `[7,10,8,1,2], k=2` → 输出 **`15`**",
        ],
        callout="收官总结：P1484 全文仅 58 行，稳拿 `5 × 10^{5}` 满分开销（约 120 ms）！",
        callout_tone="mint", size_px=17.5, line_h_px=28.0,
    )


# ---------------------------------------------------------------------------
# Section 5: 收尾、选型、避坑与进阶 (Slides 37-42)
# ---------------------------------------------------------------------------
def s37_compare_table():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 综合选型", "三大反悔贪心母题选型表与识别信号")
    with s.group("cmp-tbl", bounds=C.Rect(64, 152, 1152, 356)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 356,
            ["母题 / 变形", "考场识别信号", "预处理 / 结构", "堆类型", "反悔核心操作"],
            [
                ["P2949\nWork Scheduling", "单机单位耗时\n带截止时间求最大利", "按截止 `d` 升序", "小根堆", "满载且新利大：\n退堆顶、压新利"],
                ["CF 865D\nBuy Low Sell High", "每日限买/卖 1 股\n可持多股求最大差价", "在线扫描无需数组", "小根堆", "若 `p > top`：\n弹 1 次、压 2 次 `p`"],
                ["P1484\n种树（链状）", "一维序列选至多 `k`\n相邻互斥且有负数", "双向链表 + `-INF` 哨兵\n`vis[]` 懒惰删除", "大根堆", "遇正合并新点：\n`a[L]+a[R]-a[x]`"],
                ["P1792\n种树（环状）", "环形序列恰好选 `k`\n相邻互斥", "环形链表 `pre[1]=n`\n特判 `k > n/2`", "大根堆", "同 P1484 合并，\n去掉 `≤ 0` 早停"],
            ],
            [208, 250, 232, 126, 336],
            header_size=18.0, cell_size=16.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=[None, "sky", "mint", "violet"],
            head_h=46.0,
        )
    C.add_callout(s, "cmp-tip", 64, 536, 1152, 108, "一秒选型口诀：\n**有截止时间 → 排 `d` + 直接替换堆**；**跨天买低卖高 → 假卖出压两张票**；**相邻互斥选 `k` → 链表合并 `L+R-x`**！\n所有母题时间复杂度全部统一在 **`O(n log n)`**！", tone="sky", size=19.0)
    C.add_footer(s, 37, TOTAL, FOOTER_LABEL)
    _save(s, "37_compare_table.svg")


def s38_pitfalls_1():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 避坑指南", "考场高频踩坑 4 连击（1/2）：P2949 与 CF 865D")
    with s.group("pf-1", bounds=C.Rect(64, 154, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 154, 1152, 206, "1", "P2949 排序方向错（直接 WA）",
            [
                ("触发原因", "误以为按利润降序\n或截止时间降序排", "slate"),
                ("错误写法", "`return x.p > y.p;`\n不查空槽直接对比堆顶", "pink"),
                ("正确写法", "`return x.d < y.d;`\n严格按截止时间升序", "mint"),
                ("自检口诀", "先排早截止，\n再比小根堆！", "amber"),
            ],
            badge_tone="pink",
        )
    with s.group("pf-2", bounds=C.Rect(64, 380, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 380, 1152, 206, "2", "CF 865D 少压一次 `p`（漏配对）",
            [
                ("触发原因", "卖出 `p` 后只把 `p`\n当成反悔票压了 1 次", "slate"),
                ("错误写法", "`if (p > q.top())`\n`  { pop(); push(p); }`", "pink"),
                ("正确写法", "分支内 `q.push(p);`\n分支外**再 `q.push(p);`**", "mint"),
                ("自检口诀", "一张反悔票，\n一张新买点！", "amber"),
            ],
            badge_tone="pink",
        )
    C.add_callout(s, "pf1-tip", 64, 604, 1152, 48, "考场 10 秒检查：CF 865D 运行 `[1, 2, 10, 12]` 必须输出 **`19`**（少压一次会错成 `11`）！", tone="amber", size=18.5)
    C.add_footer(s, 38, TOTAL, FOOTER_LABEL)
    _save(s, "38_pitfalls_1.svg")


def s39_pitfalls_2():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 避坑指南", "考场高频踩坑 4 连击（2/2）：溢出与链表")
    with s.group("pf-3", bounds=C.Rect(64, 154, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 154, 1152, 206, "3", "忘开 `long long`（大数据爆 `int`）",
            [
                ("触发原因", "总利润 / 权值累加\n远超 `2.14 × 10^{9}`", "slate"),
                ("错误写法", "`int ans = 0;`\n`priority_queue<int>`", "pink"),
                ("正确写法", "`typedef long long ll;`\n答案与堆统一用 `ll`", "mint"),
                ("自检口诀", "看见 `n·p ≥ 10^{9}`\n闭眼直接开 `ll`！", "amber"),
            ],
            badge_tone="pink",
        )
    with s.group("pf-4", bounds=C.Rect(64, 380, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 380, 1152, 206, "4", "P1484 忘删邻点与越界哨兵",
            [
                ("触发原因", "漏打 `vis[L]=vis[R]=true`\n或边界 `0, n+1` 默认是 0", "slate"),
                ("错误写法", "只改 `pre/nex` 指针\n不设 `a[0], a[n+1]`", "pink"),
                ("正确写法", "`vis[L] = vis[R] = true;`\n`a[0]=a[n+1]=-INF;`", "mint"),
                ("自检口诀", "删双邻、设巨负，\n`while` 弹墓碑！", "amber"),
            ],
            badge_tone="pink",
        )
    C.add_callout(s, "pf2-tip", 64, 604, 1152, 48, "附加提醒：P1484 的 `-INF` 设 `10^{15}`，切勿设 `-LLONG_MAX` 以防相加负溢出！", tone="pink", size=18.5)
    C.add_footer(s, 39, TOTAL, FOOTER_LABEL)
    _save(s, "39_pitfalls_2.svg")


def s40_sim_cost_flow():
    s = C.new_slide(PROJ)
    C.add_header(s, "06 · 进阶衔接", "进阶视野：反悔贪心 = 模拟费用流的特例")
    with s.group("mcmf-viz", bounds=C.Rect(64, 152, 1152, 248)) as g:
        C.add_card_in(g, 64, 152, 1152, 248, tone="white", radius=16, accent_top="#8B5CF6")
        g.text(90, 170, 960, spans=C.parse_spans("网络流里最小费用最大流每次找最短增广路，通过**反向负权残量边**实现退流反悔：", size=19.5, color=C.TEXT, bold=True), size=19.5, leading=1.0)
        C.add_flow_node_in(g, 92, 232, 286, 86, "直接替换堆（P2949）", subtitle="退掉最便宜旧任务", tone="sky", id="m1", title_size=18.5, sub_size=16)
        C.add_flow_node_in(g, 92, 326, 286, 56, "假卖出 / 链表合并", subtitle="", tone="mint", id="m2", title_size=18.5)
        C.add_flow_node_in(g, 466, 254, 320, 96, "本质统一：反向残量边", subtitle="负代价票退流 · 堆加速找最值", tone="violet", id="m-mid", title_size=19.5, sub_size=16.5)
        C.add_flow_node_in(g, 874, 254, 308, 96, "模拟费用流（NOI 级）", subtitle="简单图上的 O(n log n) 费用流", tone="amber", id="m-end", title_size=19.5, sub_size=16.5)
        g.connect("m1", "m-mid", style="elbow", stroke=C.PRIMARY, stroke_width=2.4, marker_end="arrow")
        g.connect("m2", "m-mid", style="elbow", stroke="#10B981", stroke_width=2.4, marker_end="arrow")
        g.connect("m-mid", "m-end", style="straight", stroke="#F59E0B", stroke_width=2.6, marker_end="arrow")

    # 3 classic next-level problems
    nexts = [
        ("1", "sky", "洛谷 P4053《建筑抢修》", "P2949 对偶题：尽量修更多建筑，改用**大根堆**退掉耗时最长的旧建筑。"),
        ("2", "mint", "洛谷 P3620《数据备份》", "选 `k` 对相邻办公楼连线使总长最小，差分数组转化后就是**最小和版 P1484**！"),
        ("3", "violet", "CF 730I《双组分配》", "编程组 + 体育组双集合分配，维护 **3 个堆**协同反悔跨组调整。"),
    ]
    cw = 368.0
    for i, (num, tone, title, desc) in enumerate(nexts):
        cx = 64 + i * (cw + 24)
        with s.group(f"mcmf-n{num}", bounds=C.Rect(cx, 424, cw, 152)) as g:
            C.add_card_in(g, cx, 424, cw, 152, tone="white", radius=14, accent_left=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 440, cw - 36, num, title, tone=tone, r=15, title_size=18.5)
            C.add_rich_text_in(g, cx + 18, 488, cw - 36, desc, size=17.0, color=C.TEXT_SUB, leading=1.36)

    C.add_callout(s, "mcmf-tip", 64, 598, 1152, 54, "长线收获：今天打下的反悔直觉，正是未来省选/NOI **模拟费用流（如《老鼠进洞》《雪地》）** 的敲门砖！", tone="violet", size=18.5)
    C.add_footer(s, 40, TOTAL, FOOTER_LABEL)
    _save(s, "40_sim_cost_flow.svg")


def s41_summary_checklist():
    s = C.new_slide(PROJ)
    C.add_header(s, "07 · 总结回顾", "本讲核心收获与考场反悔自检清单")
    cards = [
        ("1", "sky", "核心心法：可撤回发票", "先大胆占位；撞上容量或互斥瓶颈时，用堆弹出最亏旧决策、换进更优新决策。"),
        ("2", "amber", "P2949 直接替换堆", "截止时间升序排列 + 小根堆保大；`q.size()` 即已占小时数，替旧换新永不超截止。"),
        ("3", "violet", "CF 865D 差值回推", "`p > q.top()` 时假卖出赚差价，压入 **2 个 `p`**（反悔票+新买点），裂项相消。"),
        ("4", "mint", "P1484 链表合并反悔", "`L-x-R` 合并为 `a[L]+a[R]-a[x]`；配 `vis[]` 懒删、`≤ 0` 早停与 `-INF` 哨兵。"),
    ]
    cw, ch, gx, gy = 564.0, 148.0, 24.0, 20.0
    for idx, (num, tone, title, desc) in enumerate(cards):
        col, row = idx % 2, idx // 2
        cx = C.MARGIN_X + col * (cw + gx)
        cy = 152.0 + row * (ch + gy)
        with s.group(f"sum-c{num}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=14, accent_left=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 20, cy + 16, cw - 40, num, title, tone=tone, r=16, title_size=21.0)
            C.add_rich_text_in(g, cx + 20, cy + 68, cw - 40, desc, size=18.0, color=C.TEXT_SUB, leading=1.38)

    with s.group("sum-chk", bounds=C.Rect(64, 492, 1152, 160)) as g:
        C.add_card_in(g, 64, 492, 1152, 160, tone="sky", radius=16, accent_top=C.PRIMARY)
        g.icon("tabler-outline/list-check", 1164, 510, size=28, fill=C.PRIMARY, stroke_width=2)
        C.add_badge_title_row_in(g, 88, 508, 900, "√", "考场 3 步反悔贪心自检清单", tone="sky", r=16, title_size=20.5)
        C.add_bullets_in(g, 88, 554, 1080, [
            "**Step 1 判信号**：写不出 `O(n log n)` DP，且出现“截止时间 / 最多 k 次 / 相邻互斥”时立刻试反悔。",
            "**Step 2 造发票**：明确“退旧换新”或“合并新点”的代数差值，手推 2 组小反例确认不破约束。",
            "**Step 3 查实现**：`long long` 开没开？堆大小根方向对不对？`!q.empty()` / `vis[]` / `-INF` 哨兵齐没齐？",
        ], size=17.5, space_after=6)
    C.add_footer(s, 41, TOTAL, FOOTER_LABEL)
    _save(s, "41_summary_checklist.svg")


def s42_homework():
    s = C.new_slide(PROJ)
    C.add_header(s, "07 · 课后练单", "分层课后练单：从母题巩固到进阶挑战")
    with s.group("hw-tbl", bounds=C.Rect(64, 154, 1152, 356)) as g:
        C.add_table_in(
            g, 64, 154, 1152, 356,
            ["难度分层", "题号与题目", "对应母题范式", "核心考察点与提示"],
            [
                ["基础巩固", "洛谷 P2949《Work Scheduling》", "直接替换小根堆", "独立默写，注意 `ll` 与截止时间升序"],
                ["基础巩固", "洛谷 P4053《建筑抢修》", "直接替换大根堆", "P2949 对偶变形：换掉耗时最长建筑"],
                ["进阶强化", "CF 865D《Buy Low Sell High》", "假卖出差值回推", "默写 26 行版，解释为何压入 2 次 `p`"],
                ["进阶强化", "洛谷 P1484《种树》", "双向链表 + 大根堆", "手动调试 `vis[]`、早停与 `-INF` 哨兵"],
                ["拔高挑战", "洛谷 P1792 / P3620", "环状合并 / 差分转换", "环状去哨兵；相邻差值转种树最小值"],
            ],
            [156, 336, 234, 426],
            header_size=18.5, cell_size=17.5,
            aligns=["center", "start", "center", "start"],
            row_tones=[None, None, "sky", "mint", "violet"],
            head_h=46.0,
        )
    C.add_callout(s, "hw-tip", 64, 536, 1152, 108, "建议节奏：**先脱离题解独立写出 3 道母题 AC**，再用 P4053 和 P1792 检验是否真正融会贯通。\n下一讲预告：**第 32 讲 · 贪心综合与二分答案结合** — 把“判定 + 最优化”融为一体！", tone="mint", size=19.0)
    C.add_footer(s, 42, TOTAL, FOOTER_LABEL)
    _save(s, "42_homework.svg")


def build_part2() -> None:
    for fn in [
        s25_p1484_stmt, s26_p1484_fail, s27_p1484_merge_topo, s28_p1484_proof,
        s29_p1484_trace_step, s30_p1484_lazy_stop, s31_p1484_ring,
        s32_p1484_code_1, s33_p1484_code_2, s34_p1484_code_3, s35_p1484_code_4, s36_p1484_code_5,
        s37_compare_table, s38_pitfalls_1, s39_pitfalls_2, s40_sim_cost_flow,
        s41_summary_checklist, s42_homework,
    ]:
        fn()
