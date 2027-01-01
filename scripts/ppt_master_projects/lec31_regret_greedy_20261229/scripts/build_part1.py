"""Lecture 31 SVG builders — Part 1 (Slides 1-24): Cover, Theory, P2949, CF 865D."""

from __future__ import annotations

from build_common import C, CF865D_CODE, FOOTER_LABEL, OUT, P2949_CODE, PROJ, TOTAL


def _save(s, name: str) -> None:
    s.save(OUT / name, force=True)


def _code_slide(
    page_no: int,
    filename: str,
    kicker: str,
    title: str,
    lines: list[str],
    *,
    code_title: str,
    start_ln: int,
    hl_lines: list[int],
    top_title: str,
    top_bullets: list[str],
    bot_title: str,
    bot_bullets: list[str],
    callout: str,
    callout_tone: str = "mint",
    top_tone: str = "sky",
    bot_tone: str = "amber",
    size_px: float = 17.5,
    line_h_px: float = 26.8,
) -> None:
    s = C.new_slide(PROJ)
    C.add_header(s, kicker, title, title_size=36.0)
    C.add_code_box(
        s, f"code-{page_no}", 64, 146, 720, lines,
        title=code_title, hl_lines=hl_lines, size_px=size_px,
        line_h_px=line_h_px, start_ln=start_ln, pad_y=10.0,
    )
    with s.group(f"side-top-{page_no}", bounds=C.Rect(808, 146, 408, 224)) as g:
        C.add_card_in(g, 808, 146, 408, 224, tone="white", radius=14, accent_left=C.TONES[top_tone]["strong"])
        C.add_badge_title_row_in(g, 830, 162, 364, "1", top_title, tone=top_tone, r=16, title_size=20.5)
        C.add_bullets_in(g, 830, 208, 364, top_bullets, size=17.5, space_after=8)
    with s.group(f"side-bot-{page_no}", bounds=C.Rect(808, 386, 408, 206)) as g:
        C.add_card_in(g, 808, 386, 408, 206, tone=bot_tone, radius=14, accent_left=C.TONES[bot_tone]["strong"])
        C.add_badge_title_row_in(g, 830, 402, 364, "!", bot_title, tone=bot_tone, r=16, title_size=20.5)
        C.add_bullets_in(g, 830, 448, 364, bot_bullets, size=17.0, space_after=8, code_color=C.TONES[bot_tone]["text"])
    C.add_callout(s, f"call-{page_no}", 64, 608, 1152, 48, callout, tone=callout_tone, size=18.0)
    C.add_footer(s, page_no, TOTAL, FOOTER_LABEL)
    _save(s, filename)


# ---------------------------------------------------------------------------
# Section 0: Cover & Roadmap (Slides 1-2)
# ---------------------------------------------------------------------------
def s01_cover():
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 31 讲",
        title_lines=["进阶贪心：", "反悔贪心与优先队列"],
        subtitle_en="Regret Greedy & Priority Queue",
        intro="给贪心发一张“可撤回发票”：\n先大胆选，撞上瓶颈时用堆吐出最亏的一笔，\n一举打通任务调度、买低卖高与相邻互斥三类母题。",
        tags=[("反悔堆", "sky"), ("差值回推", "violet"), ("相邻反悔", "mint")],
    )
    pv.text(
        976, 152, 428,
        spans=C.parse_spans("反悔堆核心心法：可撤回决策", size=20.0, color=C.TEXT, bold=True),
        size=20.0, leading=1.0, valign="middle", box_h=30, align="center",
    )
    C.add_flow_node_in(pv, 774, 210, 170, 68, "新任务收益 7", subtitle="截止时间已满", tone="sky", id="pv-new", title_size=18, sub_size=16)
    C.add_flow_node_in(pv, 1008, 210, 170, 68, "堆顶最差 3", subtitle="小根堆最小值", tone="pink", id="pv-top", title_size=18, sub_size=16)
    pv.connect("pv-new", "pv-top", style="straight", stroke=C.PRIMARY, stroke_width=2.4, marker_end="arrow")
    C.add_chip_in(pv, 864, 308, 224, 38, "7 > 3 → 退货换新！", tone="amber", size=16.5)
    C.add_arrow_in(pv, 976, 354, 976, 392, color="#10B981", width=2.8)
    C.add_flow_node_in(pv, 804, 400, 344, 72, "净收益 +4 · 总个数不变", subtitle="弹出 3，压入 7，耗时 O(log n)", tone="mint", title_size=19, sub_size=16)
    C.add_callout_in(pv, 766, 502, 420, 74, "洛谷 P2949 · CF 865D · 洛谷 P1484\n3 大母题 + 3 份零警告 C++17 源码", tone="sky", size=16.5, bold=True)
    pv.__exit__(None, None, None)
    _save(s, "01_cover.svg")


def s02_roadmap():
    s = C.new_slide(PROJ)
    C.add_header(s, "01 · 学习地图", "本讲路线：从“不敢回头”到“优雅反悔”")
    cards = [
        ("1", "sky", "反悔直觉与两大范式", "为什么普通贪心会“一错到底”？\n建立可撤回发票模型，区分直接替换与差值回推。", "tabler-outline/bulb"),
        ("2", "amber", "截止时间任务调度 P2949", "按截止时间升序，用小根堆维护已选任务利润，\n超限时对比堆顶退旧换新。", "tabler-outline/clock"),
        ("3", "violet", "买低卖高接力 CF 865D", "假卖出赚差价并压入 2 次当前价 `p`，\n中转价自动抵消，合并成全局最长盈利链。", "tabler-outline/arrows-diff"),
        ("4", "mint", "双向链表相邻反悔 P1484", "把 `L - x - R` 合并成新点 `w_{L} + w_{R} - w_{x}`，\n配合懒惰删除与负数早停。", "tabler-outline/layers-linked"),
    ]
    cw, ch, gx, gy = 564.0, 200.0, 24.0, 22.0
    for idx, (num, tone, title, desc, icon) in enumerate(cards):
        col, row = idx % 2, idx // 2
        cx = C.MARGIN_X + col * (cw + gx)
        cy = 152.0 + row * (ch + gy)
        with s.group(f"roadmap-card-{num}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=16, accent_left=C.TONES[tone]["strong"])
            g.icon(icon, cx + cw - 52, cy + 20, size=28, fill=C.TONES[tone]["strong"], stroke_width=2)
            C.add_badge_title_row_in(g, cx + 24, cy + 22, cw - 92, num, title, tone=tone, r=19, title_size=22.5)
            C.add_rich_text_in(g, cx + 24, cy + 84, cw - 48, desc, size=19.5, color=C.TEXT_SUB, leading=1.42)
    C.add_callout(s, "roadmap-tip", 64, 598, 1152, 54, "核心认知跃迁：普通贪心 = 不可逆单行道；反悔贪心 = **优先队列驱动的可撤回最优解**", tone="sky", size=19.5)
    C.add_footer(s, 2, TOTAL, FOOTER_LABEL)
    _save(s, "02_roadmap.svg")


# ---------------------------------------------------------------------------
# Section 1: 直觉与理论破壁 (Slides 3-7)
# ---------------------------------------------------------------------------
def s03_greedy_fail():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 问题引入", "普通贪心为什么会“一错到底”？")
    # Left card: Coin change {1, 3, 4} -> 6
    with s.group("fail-coin", bounds=C.Rect(64, 152, 564, 422)) as g:
        C.add_card_in(g, 64, 152, 564, 422, tone="white", radius=16, accent_top="#E86CA0")
        C.add_badge_title_row_in(g, 88, 174, 516, "1", "反例 A：硬币凑钱 `{1, 3, 4}` 凑 `6`", tone="pink", r=18, title_size=22.0)
        C.add_rich_text_in(g, 88, 228, 516, "贪心策略：每次挑不超过剩余金额的最大面值。", size=19.0, color=C.TEXT_SUB)
        # Naive path
        C.add_chip_in(g, 88, 278, 130, 36, "普通贪心 ×", tone="pink", size=16.5)
        C.add_array_strip_in(g, 236, 272, ["4", "1", "1"], cell_w=64, cell_h=48, gap=10, tones=["pink", "pink", "pink"], val_size=20)
        C.add_rich_text_in(g, 466, 281, 140, "共 **3 枚**", size=19.5, color="#BE2E6B", bold=True)
        # Optimal path
        C.add_chip_in(g, 88, 358, 130, 36, "全局最优 √", tone="mint", size=16.5)
        C.add_array_strip_in(g, 236, 352, ["3", "3"], cell_w=64, cell_h=48, gap=10, tones=["mint", "mint"], val_size=20)
        C.add_rich_text_in(g, 396, 361, 180, "仅 **2 枚**", size=19.5, color="#047857", bold=True)
        C.add_callout_in(g, 88, 434, 516, 114, "病根：拿了面值 `4` 后剩余 `2`，\n局部看着赚了，却**堵死了 `3 + 3` 的更优组合**。\n没有撤回机制，就再也回不了头。", tone="slate", size=18.5, bold=False, align="start")

    # Right card: Deadline scheduling
    with s.group("fail-job", bounds=C.Rect(652, 152, 564, 422)) as g:
        C.add_card_in(g, 652, 152, 564, 422, tone="white", radius=16, accent_top="#F59E0B")
        C.add_badge_title_row_in(g, 676, 174, 516, "2", "反例 B：带截止时间的任务调度", tone="amber", r=18, title_size=22.0)
        C.add_table_in(
            g, 676, 226, 516, 136,
            ["任务", "截止 d", "利润 p", "顺序直选"],
            [
                ["J1", "1", "5", "占第 1 天 √"],
                ["J2", "2", "20", "占第 2 天 √"],
                ["J3", "2", "18", "没位置，丢弃！"],
            ],
            [108, 108, 108, 192],
            header_size=17.5, cell_size=17.5,
            row_tones=[None, None, "pink"],
        )
        C.add_rich_text_in(g, 676, 378, 516, "顺序直选收益：`5 + 20 = 25`（亏大了！）", size=19.0, color="#BE2E6B", bold=True)
        C.add_callout_in(g, 676, 434, 516, 114, "反悔救场：看到 `J3` 收益 `18 > J1` 的 `5`，\n立刻**退掉 `J1`、改选 `J3`**！\n最终排班 `J2 + J3` → 收益跃升到 **`38`**。", tone="mint", size=18.5, bold=False, align="start")

    C.add_callout(s, "fail-tip", 64, 598, 1152, 54, "破局关键：与其追求“第一步永远不错”，不如允许**先占位、遇更优时有代价地反悔**。", tone="sky", size=19.5)
    C.add_footer(s, 3, TOTAL, FOOTER_LABEL)
    _save(s, "03_greedy_fail.svg")


def s04_invoice_model():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 核心模型", "“可撤回发票”模型：先大胆选，撞墙再退单")
    with s.group("invoice-flow", bounds=C.Rect(64, 150, 1152, 316)) as g:
        C.add_card_in(g, 64, 150, 1152, 316, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(90, 168, 600, spans=C.parse_spans("每做一个决定，都把它的**成本/收益**存进优先队列当作“发票”", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Flowchart nodes
        C.add_flow_node_in(g, 92, 248, 188, 76, "新元素到达", subtitle="按顺序扫描", tone="sky", id="inv-in", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 336, 248, 200, 76, "还有剩余容量？", subtitle="如时间/名额够用", tone="amber", id="inv-cap", title_size=19, sub_size=16)
        # Top branch: direct accept
        C.add_flow_node_in(g, 610, 208, 250, 68, "直接入堆 · 开新发票", subtitle="`ans += val; q.push(val)`", tone="mint", id="inv-yes", title_size=18, sub_size=16)
        # Bottom branch: compare & regret
        C.add_flow_node_in(g, 610, 312, 250, 68, "对比堆顶最差发票", subtitle="`val > q.top()`？", tone="pink", id="inv-no", title_size=18, sub_size=16)
        # Final merge node
        C.add_flow_node_in(g, 928, 254, 256, 86, "退旧换新 · 差额入账", subtitle="弹旧压新 · ans += 差值", tone="violet", id="inv-swap", title_size=18.5, sub_size=16.0)
        g.connect("inv-in", "inv-cap", style="straight", stroke=C.PRIMARY, stroke_width=2.4, marker_end="arrow")
        g.connect("inv-cap", "inv-yes", style="elbow", stroke="#10B981", stroke_width=2.4, marker_end="arrow")
        g.connect("inv-cap", "inv-no", style="elbow", stroke="#E86CA0", stroke_width=2.4, marker_end="arrow")
        g.connect("inv-no", "inv-swap", style="elbow", stroke="#8B5CF6", stroke_width=2.4, marker_end="arrow")
        # Branch labels
        C.add_chip_in(g, 540, 210, 56, 26, "是", tone="mint", size=16.0)
        C.add_chip_in(g, 540, 344, 56, 26, "否", tone="pink", size=16.0)
        # Footer note inside card
        g.text(92, 412, 1080, spans=C.parse_spans("注：如果 `val ≤ q.top()`，说明退掉旧票反而亏钱，**直接放弃新元素**，保持堆中发票最优。", size=18.5, color=C.TEXT_SUB), size=18.5, leading=1.0)

    # Bottom 3 mini cards: 3 properties of the invoice
    infos = [
        ("1", "sky", "O(1) 查看最亏一笔", "堆顶永远是目前已选集合里“最值得被退掉”的那一张票。"),
        ("2", "amber", "O(log n) 退单与换票", "每次弹出旧票 + 压入新票，均摊只花一次对数时间。"),
        ("3", "mint", "总规模不变量稳固", "一次反悔总是一退一进，不会破坏容量上限或互斥限制。"),
    ]
    cw = 368.0
    for i, (num, tone, t, desc) in enumerate(infos):
        cx = 64 + i * (cw + 24)
        with s.group(f"inv-prop-{num}", bounds=C.Rect(cx, 490, cw, 162)) as g:
            C.add_card_in(g, cx, 490, cw, 162, tone="white", radius=14, accent_left=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 506, cw - 36, num, t, tone=tone, r=16, title_size=20.0)
            C.add_rich_text_in(g, cx + 18, 558, cw - 36, desc, size=18.0, color=C.TEXT_SUB, leading=1.38)
    C.add_footer(s, 4, TOTAL, FOOTER_LABEL)
    _save(s, "04_invoice_model.svg")


def s05_two_paradigms():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 两大范式", "反悔贪心的两种核心范式对比")
    # Paradigm A
    with s.group("para-a", bounds=C.Rect(64, 152, 564, 422)) as g:
        C.add_card_in(g, 64, 152, 564, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 174, 516, "A", "范式一：直接替换堆（退旧换新）", tone="sky", r=18, title_size=22.5)
        C.add_chip_in(g, 88, 228, 290, 34, "代表题：洛谷 P2949 / P4053", tone="sky", size=16.0)
        C.add_bullets_in(g, 88, 282, 516, [
            "堆里存**已选元素的真实收益**（或耗时）",
            "容量够用时直接入堆，计数加 `1`",
            "容量满时比较新元素与堆顶最差元素",
            "更优则**弹出旧值、压入新值**，净增差额",
        ], size=19.0, space_after=12)
        C.add_callout_in(g, 88, 476, 516, 74, "状态变换：`q = q - {old} + {new}`\n答案增量：`ans += new - old`", tone="sky", size=18.0)

    # Paradigm B
    with s.group("para-b", bounds=C.Rect(652, 152, 564, 422)) as g:
        C.add_card_in(g, 652, 152, 564, 422, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_badge_title_row_in(g, 676, 174, 516, "B", "范式二：差值回推 / 合并反悔票", tone="violet", r=18, title_size=22.5)
        C.add_chip_in(g, 676, 228, 290, 34, "代表题：CF 865D / 洛谷 P1484", tone="violet", size=16.0)
        C.add_bullets_in(g, 676, 282, 516, [
            "堆里放的是**虚拟“反悔选项”的差值**",
            "选中该虚拟选项，等价于“撤销前一次决定”",
            "CF 865D：卖完再塞回同价 `p` 允许改卖",
            "P1484：选 `x` 后压入 `w_{L} + w_{R} - w_{x}`",
        ], size=19.0, space_after=12)
        C.add_callout_in(g, 676, 476, 516, 74, "本质：把“撤销 + 新选”的净收益提前算好\n塞回堆里，**后续无需特殊特判**！", tone="violet", size=18.0)

    C.add_callout(s, "para-tip", 64, 598, 1152, 54, "统一视角：两种范式都在维护一个**支持 `O(log n)` 撤销最差决策的优先队列**。", tone="mint", size=19.5)
    C.add_footer(s, 5, TOTAL, FOOTER_LABEL)
    _save(s, "05_two_paradigms.svg")


def s06_when_valid():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 适用判定", "什么时候反悔贪心才是真正确？")
    cards = [
        ("1", "sky", "不变量可保持（合法替换）", "退掉堆顶旧决策、换成新决策后，**剩余约束仍然全部成立**。\n例如 P2949：新任务截止时间 `d_{new} ≥ d_{old}`，替换一定塞得下。"),
        ("2", "mint", "收益可叠加（线性差值）", "每次反悔的总变化可以写成 **`新收益 - 旧收益`**。\n只要差值 `> 0`，就严格让全局目标变好，不会出现“越换越绕”。"),
        ("3", "violet", "选择对象单一可比", "堆里能定义唯一的偏序：谁最亏就先退谁。\n如果存在多维耦合约束（如硬币整除/容量背包），单堆无法刻画。"),
    ]
    cw = 368.0
    for i, (num, tone, title, body) in enumerate(cards):
        cx = 64 + i * (cw + 24)
        with s.group(f"valid-{num}", bounds=C.Rect(cx, 154, cw, 286)) as g:
            C.add_card_in(g, cx, 154, cw, 286, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 20, 178, cw - 40, num, title, tone=tone, r=18, title_size=20.0)
            C.add_rich_text_in(g, cx + 20, 236, cw - 40, body, size=18.5, color=C.TEXT_SUB, leading=1.42)
    # Comparison banner: What works vs what doesn't
    with s.group("valid-check", bounds=C.Rect(64, 466, 1152, 112)) as g:
        C.add_card_in(g, 64, 466, 1152, 112, tone="white", radius=14, accent_left="#E86CA0")
        C.add_chip_in(g, 88, 488, 198, 34, "适合反悔贪心 √", tone="mint", size=16.5)
        C.add_rich_text_in(g, 304, 492, 880, "单位耗时任务调度（P2949）、最多 k 笔买卖/配对（CF 865D）、相邻互斥选 k（P1484）", size=18.5, color=C.TEXT)
        C.add_chip_in(g, 88, 532, 198, 34, "需改用 DP / 搜索 ×", tone="pink", size=16.5)
        C.add_rich_text_in(g, 304, 536, 880, "一般硬币凑钱 `{1, 3, 4}`、0-1 背包（物品体积不同，退 1 件未必放得下 1 件新物品）", size=18.5, color=C.TEXT_SUB)
    C.add_callout(s, "valid-tip", 64, 598, 1152, 54, "考场口诀：**能一换一、或二换一且不破约束 → 想反悔贪心；体积/状态耦合严重 → 老实写 DP。**", tone="amber", size=19.0)
    C.add_footer(s, 6, TOTAL, FOOTER_LABEL)
    _save(s, "06_when_valid.svg")


def s07_heap_review():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 工具回顾", "`priority_queue` 速查：大根堆与小根堆")
    with s.group("pq-table", bounds=C.Rect(64, 152, 1152, 290)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 290,
            ["堆类型", "C++17 标准写法", "堆顶 `q.top()`", "常用场景"],
            [
                ["大根堆（默认）", "`priority_queue<ll> q;`", "当前最大值", "P1484 每次挑最大收益"],
                ["小根堆（最常用）", "`priority_queue<ll, vector<ll>, greater<ll>> q;`", "当前最小值", "P2949 / CF 865D 退最差"],
                ["结构体大根堆", "`priority_queue<node> q;`（重载 `<`）", "按 `val` 最大", "P1484 同时带 `val` 与 `id`"],
            ],
            [200, 480, 196, 276],
            header_size=19.0, cell_size=17.5,
            aligns=["center", "start", "center", "center"],
            row_tones=[None, "sky", "violet"],
        )
    # Two bottom cards: complexity & operator< pitfall
    with s.group("pq-left", bounds=C.Rect(64, 468, 564, 114)) as g:
        C.add_card_in(g, 64, 468, 564, 114, tone="white", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 86, 484, 520, "O", "单次操作时间复杂度", tone="mint", r=16, title_size=20.0)
        C.add_rich_text_in(g, 86, 530, 520, "`push` / `pop` 均为 **`O(log n)`**；`top` / `size` / `empty` 为 **`O(1)`**。", size=18.0, color=C.TEXT_SUB)
    with s.group("pq-right", bounds=C.Rect(652, 468, 564, 114)) as g:
        C.add_card_in(g, 652, 468, 564, 114, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 674, 484, 520, "!", "自定义 `operator <` 别写反！", tone="amber", r=16, title_size=20.0)
        C.add_rich_text_in(g, 674, 530, 520, "返回 `val < b.val` 是**大根堆**；想做小根堆必须写 `val > b.val`。", size=18.0, color=C.TEXT)
    C.add_callout(s, "pq-tip", 64, 600, 1152, 52, "养成习惯：调用 `q.top()` 或 `q.pop()` 前，**永远确认 `!q.empty()`**（防 RE 段错误）。", tone="pink", size=19.0)
    C.add_footer(s, 7, TOTAL, FOOTER_LABEL)
    _save(s, "07_heap_review.svg")


# ---------------------------------------------------------------------------
# Section 2: 母题一 P2949《Work Scheduling》(Slides 8-16)
# ---------------------------------------------------------------------------
def s08_p2949_stmt():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题一 P2949", "洛谷 P2949《Work Scheduling》题意与约束")
    with s.group("p2949-st-l", bounds=C.Rect(64, 152, 680, 422)) as g:
        C.add_card_in(g, 64, 152, 680, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 174, 632, "题", "问题简述（USACO09OPEN）", tone="sky", r=18, title_size=22.5)
        C.add_bullets_in(g, 88, 232, 632, [
            "一共有 **`n`** 项任务，每项任务恰好需要 **`1` 单位时间**。",
            "第 `i` 项任务有截止时间 **`D_{i}`** 和完成利润 **`P_{i}`**。",
            "只有在时间区间 **`[1, D_{i}]`** 内完成该任务，才能获得利润 `P_{i}`。",
            "同一时间只能做 **1 项任务**，求能获得的**最大总利润**。",
        ], size=19.5, space_after=14)
        # Constraint chips
        chips = [("n ≤ 10^{5}", "sky"), ("D_{i} ≤ 10^{9}", "amber"), ("P_{i} ≤ 10^{9}", "pink"), ("总利润需 ll", "violet")]
        cx = 88.0
        for label, tone in chips:
            C.add_chip_in(g, cx, 496, 148, 40, label, tone=tone, size=16.5)
            cx += 160.0

    with s.group("p2949-st-r", bounds=C.Rect(768, 152, 448, 422)) as g:
        C.add_card_in(g, 768, 152, 448, 422, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 792, 174, 400, "例", "样例演示（n = 3）", tone="mint", r=18, title_size=22.0)
        C.add_table_in(
            g, 792, 230, 400, 144,
            ["任务", "截止 D_{i}", "利润 P_{i}"],
            [["1", "2", "10"], ["2", "1", "7"], ["3", "1", "5"]],
            [110, 145, 145],
            header_size=18.0, cell_size=18.0,
        )
        C.add_callout_in(g, 792, 398, 400, 144, "最优安排：\n• 第 1 小时做任务 2（收益 `7`）\n• 第 2 小时做任务 1（收益 `10`）\n**输出答案：`17`**", tone="mint", size=18.0, bold=False, align="start")

    C.add_callout(s, "p2949-st-tip", 64, 598, 1152, 54, "第一眼陷阱：`D_{i}` 高达 **`10^{9}`**，绝不能开 `used[D_{i}]` 数组模拟时间槽！", tone="pink", size=19.5)
    C.add_footer(s, 8, TOTAL, FOOTER_LABEL)
    _save(s, "08_p2949_stmt.svg")


def s09_p2949_strategy():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题一 P2949", "核心策略：按截止时间升序 + 小根堆保大")
    # Comparison cards
    with s.group("p2949-old", bounds=C.Rect(64, 154, 564, 240)) as g:
        C.add_card_in(g, 64, 154, 564, 240, tone="white", radius=16, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 174, 516, "×", "朴素思路：按利润降序 + 向前找空槽", tone="pink", r=17, title_size=21.0)
        C.add_bullets_in(g, 88, 226, 516, [
            "要找 `≤ D_{i}` 的最晚空槽",
            "普通循环最坏退化到 **`O(n^{2})`** 直接 TLE",
            "虽然可用并查集优化，但还要离线离散化 `D_{i}`",
        ], size=18.5, space_after=10)
    with s.group("p2949-new", bounds=C.Rect(652, 154, 564, 240)) as g:
        C.add_card_in(g, 652, 154, 564, 240, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 174, 516, "√", "反悔思路：按 `d` 升序 + 小根堆维护利润", tone="mint", r=17, title_size=21.0)
        C.add_bullets_in(g, 676, 226, 516, [
            "根本不用记录每个任务排在第几小时！",
            "只需维护 **`q.size() ≤ d`（已选任务数不超当前截止）**",
            "代码仅需 1 个 `sort` + 1 个小根堆，极短极稳",
        ], size=18.5, space_after=10)

    # Bottom decision strip
    with s.group("p2949-rule", bounds=C.Rect(64, 418, 1152, 156)) as g:
        C.add_card_in(g, 64, 418, 1152, 156, tone="sky", radius=16, accent_top=C.PRIMARY)
        C.add_flow_node_in(g, 92, 456, 270, 78, "1. 按 `a[i].d` 升序排序", subtitle="截止早的任务先看", tone="white", id="st-s1", title_size=18.5, sub_size=16)
        C.add_flow_node_in(g, 424, 456, 336, 78, "2. 若 `q.size() < a[i].d`", subtitle="直接 `push(p)`，`ans += p`", tone="mint", id="st-s2", title_size=18.5, sub_size=16)
        C.add_flow_node_in(g, 822, 456, 366, 78, "3. 否则若 `a[i].p > q.top()`", subtitle="退掉堆顶，压入 `p`，加差值", tone="amber", id="st-s3", title_size=18.5, sub_size=16)
        g.connect("st-s1", "st-s2", style="straight", stroke=C.PRIMARY, stroke_width=2.4, marker_end="arrow")
        g.connect("st-s2", "st-s3", style="straight", stroke="#F59E0B", stroke_width=2.4, marker_end="arrow")

    C.add_callout(s, "p2949-str-tip", 64, 598, 1152, 54, "核心直觉：**`q.size()` 就是目前已经占用的小时数**；时间上永远靠左紧凑排列！", tone="sky", size=19.5)
    C.add_footer(s, 9, TOTAL, FOOTER_LABEL)
    _save(s, "09_p2949_strategy.svg")


def s10_p2949_proof():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题一 P2949", "退旧换新为什么不会破坏截止时间？")
    with s.group("proof-viz", bounds=C.Rect(64, 152, 1152, 282)) as g:
        C.add_card_in(g, 64, 152, 1152, 282, tone="white", radius=16, accent_top="#8B5CF6")
        g.text(90, 164, 800, spans=C.parse_spans("替换前：已选 `k` 个任务都能塞进 `[1, d_{old}]`（满载状态 `k = d_{old}`）", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Before slots
        g.text(90, 240, 120, spans=C.parse_spans("替换前", size=18.5, color=C.TEXT_SUB, bold=True), size=18.5, leading=1.0)
        C.add_array_strip_in(g, 190, 226, ["J_{a}", "J_{min}", "J_{b}", "J_{c}"], cell_w=96, cell_h=48, gap=12, tones=["sky", "pink", "sky", "sky"], indices=["t=1", "t=2", "t=3", "t=4"], val_size=18.5)
        g.text(640, 240, 520, spans=C.parse_spans("`J_{min}` 占了某个空位 `t_{0} ≤ d_{old}`", size=18.5, color="#BE2E6B", bold=True), size=18.5, leading=1.0)
        # Arrow down
        C.add_arrow_in(g, 396, 280, 396, 330, color="#8B5CF6", width=2.8)
        C.add_chip_in(g, 424, 288, 376, 32, "退掉 J_{min}，把 J_{new} 放进空位 t_{0}！", tone="violet", size=16.0)
        # After slots
        g.text(90, 378, 120, spans=C.parse_spans("替换后", size=18.5, color=C.TEXT_SUB, bold=True), size=18.5, leading=1.0)
        C.add_array_strip_in(g, 190, 364, ["J_{a}", "J_{new}", "J_{b}", "J_{c}"], cell_w=96, cell_h=48, gap=12, tones=["sky", "mint", "sky", "sky"], indices=["t=1", "t=2", "t=3", "t=4"], val_size=18.5)
        g.text(640, 378, 520, spans=C.parse_spans("因为 **`d_{new} ≥ d_{old} ≥ t_{0}`**，新任务必合法！", size=18.5, color="#047857", bold=True), size=18.5, leading=1.0)

    # Bottom dual cards: proof summary
    with s.group("proof-l", bounds=C.Rect(64, 452, 564, 128)) as g:
        C.add_card_in(g, 64, 452, 564, 128, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 468, 520, "1", "可行性不变量", tone="sky", r=16, title_size=20.0)
        C.add_rich_text_in(g, 86, 514, 520, "按 `d` 升序保证了 **新任务比所有旧任务都更宽裕**，可以直接顶替任意一个旧槽位。", size=18.0, color=C.TEXT_SUB, leading=1.34)
    with s.group("proof-r", bounds=C.Rect(652, 452, 564, 128)) as g:
        C.add_card_in(g, 652, 452, 564, 128, tone="white", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 674, 468, 520, "2", "最优性（交换论证）", tone="mint", r=16, title_size=20.0)
        C.add_rich_text_in(g, 674, 514, 520, "总任务数 `k` 不变时，退掉利润最小的 `q.top()` 换进更大的 `p`，总利润严格最大化。", size=18.0, color=C.TEXT_SUB, leading=1.34)
    C.add_callout(s, "proof-tip", 64, 598, 1152, 54, "数学保证：因为始终按 `d` 升序扫，**`q.size()` 永远等于目前可同时排下的最多任务数**！", tone="violet", size=19.0)
    C.add_footer(s, 10, TOTAL, FOOTER_LABEL)
    _save(s, "10_p2949_proof.svg")


def s11_p2949_trace_1():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题一 P2949", "6 任务堆演化分步图解（1/2）：前 3 个任务")
    # Input strip
    with s.group("tr1-in", bounds=C.Rect(64, 148, 1152, 92)) as g:
        C.add_card_in(g, 64, 148, 1152, 92, tone="white", radius=14, accent_left=C.PRIMARY)
        g.text(88, 162, 320, spans=C.parse_spans("排序后任务列表 `(d, p)`：", size=18.5, color=C.TEXT, bold=True), size=18.5, leading=1.0)
        C.add_array_strip_in(
            g, 336, 174,
            ["(1, 5)", "(2, 3)", "(2, 8)", "(2, 6)", "(3, 2)", "(3, 9)"],
            cell_w=122, cell_h=46, gap=14,
            tones=["sky", "sky", "amber", "slate", "slate", "slate"],
            indices=["J1", "J2", "J3", "J4", "J5", "J6"],
            val_size=17.5, index_size=15.5,
        )
    # 3 step cards
    steps = [
        ("1", "sky", "处理 J1: `(d=1, p=5)`", "判定：`q.size()=0 < 1`", "动作：**直接入堆** `push(5)`", ["5"], ["mint"], "当前 `ans = 5`"),
        ("2", "sky", "处理 J2: `(d=2, p=3)`", "判定：`q.size()=1 < 2`", "动作：**直接入堆** `push(3)`", ["3", "5"], ["pink", "mint"], "当前 `ans = 8`"),
        ("3", "amber", "处理 J3: `(d=2, p=8)`", "判定：`size=2 == 2`，`8 > 3`", "动作：**退 `3` 换 `8`**（反悔！）", ["5", "8"], ["mint", "amber"], "`ans = 8+(8-3) = 13`"),
    ]
    cw = 368.0
    for i, (num, tone, head, cond, act, heap, htones, ans_txt) in enumerate(steps):
        cx = 64 + i * (cw + 24)
        with s.group(f"tr1-s{num}", bounds=C.Rect(cx, 260, cw, 318)) as g:
            C.add_card_in(g, cx, 260, cw, 318, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 278, cw - 36, num, head, tone=tone, r=16, title_size=19.0)
            C.add_rich_text_in(g, cx + 20, 330, cw - 40, cond, size=17.5, color=C.TEXT_SUB)
            C.add_rich_text_in(g, cx + 20, 364, cw - 40, act, size=18.0, color=C.TEXT)
            g.text(cx + cw / 2.0, 412, cw - 40, spans=C.parse_spans("小根堆 `q`（左为堆顶）", size=16.0, color=C.TEXT_MUTED), size=16.0, leading=1.0, align="center")
            C.add_array_strip_in(g, cx, 444, heap, cell_w=76, cell_h=48, gap=14, tones=htones, val_size=20.0, center_in=(cx, cw))
            C.add_callout_in(g, cx + 18, 514, cw - 36, 46, ans_txt, tone=tone, size=17.5)
    C.add_callout(s, "tr1-tip", 64, 598, 1152, 54, "第 3 步是第一次反悔：`J2(2, 3)` 被弹出，小根堆始终保持 **截止 `2` 内最赚的 2 个任务 `{5, 8}`**。", tone="amber", size=19.0)
    C.add_footer(s, 11, TOTAL, FOOTER_LABEL)
    _save(s, "11_p2949_trace_1.svg")


def s12_p2949_trace_2():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题一 P2949", "6 任务堆演化分步图解（2/2）：后 3 个任务")
    with s.group("tr2-in", bounds=C.Rect(64, 148, 1152, 92)) as g:
        C.add_card_in(g, 64, 148, 1152, 92, tone="white", radius=14, accent_left="#10B981")
        g.text(88, 162, 320, spans=C.parse_spans("继续扫描后 3 个任务：", size=18.5, color=C.TEXT, bold=True), size=18.5, leading=1.0)
        C.add_array_strip_in(
            g, 336, 174,
            ["(1, 5)", "(2, 3)", "(2, 8)", "(2, 6)", "(3, 2)", "(3, 9)"],
            cell_w=122, cell_h=46, gap=14,
            tones=["slate", "slate", "slate", "amber", "sky", "mint"],
            indices=["J1", "J2", "J3", "J4", "J5", "J6"],
            val_size=17.5, index_size=15.5,
        )
    steps = [
        ("4", "amber", "处理 J4: `(d=2, p=6)`", "判定：`size=2 == 2`，`6 > 5`", "动作：**退 `5` 换 `6`**（反悔！）", ["6", "8"], ["amber", "sky"], "`ans = 13+(6-5) = 14`"),
        ("5", "sky", "处理 J5: `(d=3, p=2)`", "判定：`q.size()=2 < 3`", "动作：**有空位，直接 `push(2)`**", ["2", "6", "8"], ["pink", "sky", "sky"], "`ans = 14+2 = 16`"),
        ("6", "mint", "处理 J6: `(d=3, p=9)`", "判定：`size=3 == 3`，`9 > 2`", "动作：**退 `2` 换 `9`**（再反悔！）", ["6", "8", "9"], ["mint", "mint", "mint"], "最终 `ans = 23`"),
    ]
    cw = 368.0
    for i, (num, tone, head, cond, act, heap, htones, ans_txt) in enumerate(steps):
        cx = 64 + i * (cw + 24)
        with s.group(f"tr2-s{num}", bounds=C.Rect(cx, 260, cw, 318)) as g:
            C.add_card_in(g, cx, 260, cw, 318, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 278, cw - 36, num, head, tone=tone, r=16, title_size=19.0)
            C.add_rich_text_in(g, cx + 20, 330, cw - 40, cond, size=17.5, color=C.TEXT_SUB)
            C.add_rich_text_in(g, cx + 20, 364, cw - 40, act, size=18.0, color=C.TEXT)
            g.text(cx + cw / 2.0, 412, cw - 40, spans=C.parse_spans("小根堆 `q`（左为堆顶）", size=16.0, color=C.TEXT_MUTED), size=16.0, leading=1.0, align="center")
            C.add_array_strip_in(g, cx, 444, heap, cell_w=76, cell_h=48, gap=14, tones=htones, val_size=20.0, center_in=(cx, cw))
            C.add_callout_in(g, cx + 18, 514, cw - 36, 46, ans_txt, tone=tone, size=17.5)
    C.add_callout(s, "tr2-tip", 64, 598, 1152, 54, "细品第 5 步：哪怕 `J5` 利润只有 `2`，只要 **`q.size() < d`** 也要先收下——多做总比空着强！", tone="mint", size=19.0)
    C.add_footer(s, 12, TOTAL, FOOTER_LABEL)
    _save(s, "12_p2949_trace_2.svg")


def s13_p2949_schedule_check():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题一 P2949", "核对最终排班表：真的不超截止时间吗？")
    with s.group("sched-axis", bounds=C.Rect(64, 154, 1152, 260)) as g:
        C.add_card_in(g, 64, 154, 1152, 260, tone="white", radius=16, accent_top="#10B981")
        g.text(90, 174, 800, spans=C.parse_spans("把最终堆 `{6, 8, 9}` 对应的任务 `J4, J3, J6` 按截止时间放进时间轴：", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Time axis line behind boxes
        g.line(120, 356, 1140, 356, stroke=C.PRIMARY, stroke_width=3.0, marker_end="arrow")
        # 3 slot boxes
        slots = [
            (180, "第 1 小时 (t=1)", "J4：利润 6", "截止 d = 2 ≥ 1 √", "sky"),
            (504, "第 2 小时 (t=2)", "J3：利润 8", "截止 d = 2 ≥ 2 √", "mint"),
            (828, "第 3 小时 (t=3)", "J6：利润 9", "截止 d = 3 ≥ 3 √", "violet"),
        ]
        for sx, lbl, main, sub, tone in slots:
            C.add_flow_node_in(g, sx, 232, 260, 88, main, subtitle=sub, tone=tone, title_size=21.0, sub_size=16.5)
            g.circle(sx + 130, 356, 7.5, fill=C.TONES[tone]["strong"], stroke=C.WHITE, stroke_width=2.0)
            g.text(sx + 130, 372, 220, spans=C.parse_spans(lbl, size=16.5, color=C.TEXT_SUB, bold=True), size=16.5, leading=1.0, align="center")

    with s.group("sched-l", bounds=C.Rect(64, 438, 564, 140)) as g:
        C.add_card_in(g, 64, 438, 564, 140, tone="white", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 456, 516, "×", "被退掉的 3 个任务", tone="pink", r=16, title_size=20.0)
        C.add_bullets_in(g, 88, 504, 516, [
            "`J1(1, 5)`、`J2(2, 3)`：因利润偏低被反悔退单",
            "`J5(3, 2)`：先占位，最后被 `J6(3, 9)` 挤掉",
        ], size=17.5, space_after=8)
    with s.group("sched-r", bounds=C.Rect(652, 438, 564, 140)) as g:
        C.add_card_in(g, 652, 438, 564, 140, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 456, 516, "√", "总收益核对与复杂度", tone="mint", r=16, title_size=20.0)
        C.add_bullets_in(g, 676, 504, 516, [
            "总收益：`6 + 8 + 9 = 23`（与算法输出一致！）",
            "时间 **`O(n log n)`**（排序 + 堆），空间 **`O(n)`**",
        ], size=17.5, space_after=8, code_color="#047857")
    C.add_callout(s, "sched-tip", 64, 598, 1152, 54, "惊喜发现：算法全程**无需真正排出每个任务在第几小时做**，只要知道能合法排下就够了！", tone="sky", size=19.0)
    C.add_footer(s, 13, TOTAL, FOOTER_LABEL)
    _save(s, "13_p2949_schedule_check.svg")


def s14_p2949_code_1():
    _code_slide(
        14, "14_p2949_code_1.svg",
        "03 · 母题一 P2949", "P2949 完整 C++17 源码（1/3）：结构体与排序",
        P2949_CODE[0:12],
        code_title="p2949.cpp (1/3)", start_ln=1, hl_lines=[4, 7, 11],
        top_title="数据结构与排序设计",
        top_bullets=[
            "第 4 行：`typedef long long ll;` 防总利润溢出",
            "第 5–8 行：`node` 保存截止时间 `d` 与利润 `p`",
            "第 9–12 行：普通 `cmp` 函数按 `d` 升序排列",
        ],
        bot_title="为什么不用 lambda？",
        bot_bullets=[
            "按 `CPP_STYLE_SPEC.md` 写朴素 `cmp` 函数",
            "考场易读、零语法歧义，支持直接改写双关键字",
            "数组开 `Maxn + 5`，使用 `1-indexed` 下标",
        ],
        callout="细节核对：`D_{i} ≤ 10^{9}`、`P_{i} ≤ 10^{9}`，`n` 个任务之和高达 `10^{14}`，必须用 `ll`。",
        callout_tone="sky", size_px=18.0, line_h_px=28.5,
    )


def s15_p2949_code_2():
    _code_slide(
        15, "15_p2949_code_2.svg",
        "03 · 母题一 P2949", "P2949 完整 C++17 源码（2/3）：读入与建堆",
        P2949_CODE[12:28],
        code_title="p2949.cpp (2/3)", start_ln=13, hl_lines=[21, 22, 26, 28],
        top_title="初始化关键行",
        top_bullets=[
            "第 15–16 行：解除流同步，防 `10^{5}` 读入超时",
            "第 21 行：`sort(a + 1, a + n + 1, cmp)`",
            "第 22 行：声明**小根堆** `greater<ll>`",
        ],
        bot_title="常见笔误预警",
        bot_bullets=[
            "解绑后严禁混用 `cin` 与 `scanf`",
            "`sort` 右端点是 `a + n + 1`（左闭右开）",
            "堆里存 `ll`，别误写成默认大根堆",
        ],
        callout="牢记：`greater<ll>` 必须配 `vector<ll>` 一起写，缺一不可。",
        callout_tone="amber", size_px=17.0, line_h_px=24.0,
    )


def s16_p2949_code_3():
    _code_slide(
        16, "16_p2949_code_3.svg",
        "03 · 母题一 P2949", "P2949 完整 C++17 源码（3/3）：反悔核心循环",
        P2949_CODE[28:40],
        code_title="p2949.cpp (3/3)", start_ln=29, hl_lines=[31, 33, 34, 35],
        top_title="双分支逐句解读",
        top_bullets=[
            "第 26 行：`(ll)q.size() < a[i].d` 避免无符号比较警告",
            "第 31 行：加 `!q.empty()` 防极端 `d = 0` 崩堆",
            "第 33–35 行：只加差值 `p - q.top()`，退旧换新",
        ],
        bot_title="编译与实测结果",
        bot_bullets=[
            "`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`",
            "0 警告 0 错误，通过 120 组随机 DP 对拍",
            "样例 `n=3` 输出 `17`；6 任务演示输出 `23`",
        ],
        callout="迁移练习：洛谷 P4053《建筑抢修》（先按截止时间排序，用大根堆退掉**耗时最长**的建筑）。",
        callout_tone="mint", size_px=17.5, line_h_px=26.2,
    )


# ---------------------------------------------------------------------------
# Section 3: 母题二 CF 865D《Buy Low Sell High》(Slides 17-24)
# ---------------------------------------------------------------------------
def s17_cf865d_stmt():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · 母题二 CF 865D", "CF 865D《Buy Low Sell High》题意与约束")
    with s.group("cf-st-l", bounds=C.Rect(64, 152, 680, 422)) as g:
        C.add_card_in(g, 64, 152, 680, 422, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_badge_title_row_in(g, 88, 174, 632, "题", "股票交易规则", tone="violet", r=18, title_size=22.5)
        C.add_bullets_in(g, 88, 232, 632, [
            "已知未来 **`n`** 天某股票每天的价格 **`p_{1}, p_{2}, ..., p_{n}`**。",
            "每天只能选择以下 **3 种操作之一**：",
            "买入 **1 股**（花 `p_{i}`）/ 卖出 **1 股**（赚 `p_{i}`）/ 什么都不做。",
            "初始持有 `0` 股且资金无限，求第 `n` 天结束时的**最大净利润**。",
        ], size=19.5, space_after=14)
        chips = [("n ≤ 3 × 10^{5}", "violet"), ("1 ≤ p_{i} ≤ 10^{6}", "sky"), ("答案可达 1.5 × 10^{11}", "pink")]
        cx = 88.0
        for label, tone in chips:
            tw = 216.0 if "1.5" in label else 182.0
            C.add_chip_in(g, cx, 496, tw, 40, label, tone=tone, size=16.5)
            cx += tw + 14.0

    with s.group("cf-st-r", bounds=C.Rect(768, 152, 448, 422)) as g:
        C.add_card_in(g, 768, 152, 448, 422, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 792, 174, 400, "例", "官方样例（n = 9）", tone="sky", r=18, title_size=22.0)
        C.add_array_strip_in(g, 792, 240, ["10", "5", "4", "7", "9"], cell_w=68, cell_h=44, gap=10, tones=["slate", "sky", "sky", "slate", "mint"], indices=["1", "2", "3", "4", "5"], val_size=17.0)
        C.add_array_strip_in(g, 792, 322, ["12", "6", "2", "10"], cell_w=68, cell_h=44, gap=10, tones=["mint", "slate", "sky", "mint"], indices=["6", "7", "8", "9"], val_size=17.0)
        C.add_callout_in(g, 792, 396, 400, 146, "最优 3 组配对：\n• `4 → 12`（赚 `+8`）\n• `5 → 9`（赚 `+4`）\n• `2 → 10`（赚 `+8`）\n**总利润 = `20`**", tone="mint", size=17.5, bold=False, align="start")

    C.add_callout(s, "cf-st-tip", 64, 598, 1152, 54, "为什么难？你可以同时持有**多股**，且卖出的股票必须在更早的日子买入（经典贪心题）。", tone="violet", size=19.0)
    C.add_footer(s, 17, TOTAL, FOOTER_LABEL)
    _save(s, "17_cf865d_stmt.svg")


def s18_cf865d_intuition():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · 母题二 CF 865D", "为什么“见高就卖”会卖飞？差值如何接力？")
    with s.group("int-chain", bounds=C.Rect(64, 152, 1152, 232)) as g:
        C.add_card_in(g, 64, 152, 1152, 232, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(90, 170, 700, spans=C.parse_spans("最简反例：股价 `[1, 2, 10]`（共 3 天）", size=20.5, color=C.TEXT, bold=True), size=20.5, leading=1.0)
        C.add_flow_node_in(g, 108, 224, 198, 76, "Day 1 · 价格 1", subtitle="买入 1 股", tone="sky", id="i-d1", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 434, 224, 212, 76, "Day 2 · 价格 2", subtitle="假卖出！赚 +1", tone="amber", id="i-d2", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 774, 224, 212, 76, "Day 3 · 价格 10", subtitle="反悔改卖！再赚 +8", tone="mint", id="i-d3", title_size=19, sub_size=16)
        g.connect("i-d1", "i-d2", style="straight", stroke=C.PRIMARY, stroke_width=2.6, marker_end="arrow")
        g.connect("i-d2", "i-d3", style="straight", stroke="#10B981", stroke_width=2.6, marker_end="arrow")
        g.preset("homePlate", 1020, 228, 168, 68, fill="#ECFDF5", stroke="#10B981", stroke_width=1.6, adjust={"adj": "24%"})
        g.text(1096, 228, 148, spans=C.parse_spans("总赚 +9", size=21, color="#047857", bold=True), size=21, leading=1.0, valign="middle", box_h=68, align="center")
        g.text(108, 326, 980, spans=C.parse_spans("裂项相消恒等式：**`(2 - 1) + (10 - 2) = 10 - 1 = 9`**（中转价 `2` 一正一负完美抵消！）", size=20.0, color=C.TEXT_SUB), size=20.0, leading=1.0)

    # Bottom dual cards
    with s.group("int-l", bounds=C.Rect(64, 408, 564, 166)) as g:
        C.add_card_in(g, 64, 408, 564, 166, tone="white", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 426, 516, "×", "普通贪心：见涨就落袋", tone="pink", r=17, title_size=21.0)
        C.add_bullets_in(g, 88, 474, 516, [
            "第 2 天 `2 > 1` 直接卖掉，利润锁死 `+1`",
            "错过第 3 天的 `10`，痛失 `+8` 大行情",
        ], size=18.5, space_after=8)
    with s.group("int-r", bounds=C.Rect(652, 408, 564, 166)) as g:
        C.add_card_in(g, 652, 408, 564, 166, tone="white", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 426, 516, "√", "反悔贪心：假卖 + 留反悔票", tone="mint", r=17, title_size=21.0)
        C.add_bullets_in(g, 676, 474, 516, [
            "第 2 天先赚 `2 - 1 = 1`，把 `2` 当反悔票塞回堆",
            "第 3 天买回 `2` 再卖 `10`，相当于**从未在第 2 天卖**",
        ], size=18.5, space_after=8)
    C.add_callout(s, "int-tip", 64, 598, 1152, 54, "精髓：**把“卖飞后后悔”改写成“以昨天的卖价 `2` 零成本接回，今天继续卖 `10`”！**", tone="amber", size=19.0)
    C.add_footer(s, 18, TOTAL, FOOTER_LABEL)
    _save(s, "18_cf865d_intuition.svg")


def s19_cf865d_chain_1210():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · 母题二 CF 865D", "手推图解：价格链 `[1, 2, 10]` 堆状态演化")
    steps = [
        ("1", "sky", "Day 1 · 价格 p = 1", "堆为空，无法卖出", ["只压入新买点 `1`"], ["1"], ["sky"], "ans = 0"),
        ("2", "amber", "Day 2 · 价格 p = 2", "`2 > q.top() = 1`！", ["`ans += 2 - 1 = 1`", "弹出 `1`", "压入 **2 个 `2`**"], ["2", "2"], ["violet", "sky"], "ans = 1"),
        ("3", "mint", "Day 3 · 价格 p = 10", "`10 > q.top() = 2`！", ["`ans += 10 - 2 = 8`", "弹出 1 个 `2`", "压入 **2 个 `10`**"], ["2", "10", "10"], ["sky", "violet", "sky"], "ans = 9"),
    ]
    cw = 368.0
    for i, (num, tone, head, cond, acts, heap, htones, ans_txt) in enumerate(steps):
        cx = 64 + i * (cw + 24)
        with s.group(f"c1210-s{num}", bounds=C.Rect(cx, 154, cw, 376)) as g:
            C.add_card_in(g, cx, 154, cw, 376, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 174, cw - 36, num, head, tone=tone, r=16, title_size=20.0)
            C.add_chip_in(g, cx + 18, 224, cw - 36, 34, cond, tone=tone, size=16.5)
            C.add_bullets_in(g, cx + 20, 274, cw - 40, acts, size=17.5, space_after=8)
            g.text(cx + cw / 2.0, 396, cw - 40, spans=C.parse_spans("小根堆 `q`（紫 = 反悔票，蓝 = 新买点）", size=15.5, color=C.TEXT_MUTED), size=15.5, leading=1.0, align="center")
            C.add_array_strip_in(g, cx, 424, heap, cell_w=72, cell_h=46, gap=12, tones=htones, val_size=19.0, center_in=(cx, cw))
            C.add_callout_in(g, cx + 18, 482, cw - 36, 34, ans_txt, tone=tone, size=17.5)

    # Legend / interpretation bar
    C.add_callout(s, "c1210-bot", 64, 554, 1152, 98, "观察堆大小变化：第 1 天 1 个元素 → 第 2 天 2 个元素 → 第 3 天 3 个元素。\n每次操作无论是“只压 1 次”还是“弹 1 压 2”，**堆大小每天固定 `+1`**！\n`[1, 2, 10]` 的紫色反悔票 `2` 被第 3 天成功兑现，合并成单笔交易 `1 → 10`，净赚 `9`。", tone="sky", size=18.0)
    C.add_footer(s, 19, TOTAL, FOOTER_LABEL)
    _save(s, "19_cf865d_chain_1210.svg")


def s20_cf865d_chain_1538():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · 母题二 CF 865D", "手推图解：价格链 `[1, 5, 3, 8]` 的并行交易")
    steps = [
        ("1", "sky", "Day 1: p = 1", "堆空", "压入 `1`", ["1"], ["sky"], "ans = 0"),
        ("2", "amber", "Day 2: p = 5", "`5 > 1` 假卖", "弹 `1` 压 `5, 5`", ["5", "5"], ["violet", "sky"], "ans = 4"),
        ("3", "slate", "Day 3: p = 3", "`3 < 5` 不卖", "只压入 `3`", ["3", "5", "5"], ["sky", "violet", "sky"], "ans = 4"),
        ("4", "mint", "Day 4: p = 8", "`8 > 3` 配低价!", "弹 `3` 压 `8, 8`", ["5", "5", "8", "8"], ["violet", "sky", "violet", "sky"], "ans = 9"),
    ]
    cw = 270.0
    for i, (num, tone, head, cond, act, heap, htones, ans_txt) in enumerate(steps):
        cx = 64 + i * (cw + 24)
        with s.group(f"c1538-s{num}", bounds=C.Rect(cx, 156, cw, 344)) as g:
            C.add_card_in(g, cx, 156, cw, 344, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 14, 174, cw - 28, num, head, tone=tone, r=15, title_size=18.5)
            C.add_chip_in(g, cx + 16, 224, cw - 32, 34, cond, tone=tone, size=16.0)
            C.add_rich_text_in(g, cx + 16, 278, cw - 32, act, size=17.5, color=C.TEXT, align="center")
            g.text(cx + cw / 2.0, 326, cw - 20, spans=C.parse_spans("小根堆 `q`", size=15.5, color=C.TEXT_MUTED), size=15.5, leading=1.0, align="center")
            bw = 48.0 if len(heap) == 4 else 58.0
            bgap = 8.0 if len(heap) == 4 else 10.0
            C.add_array_strip_in(g, cx, 358, heap, cell_w=bw, cell_h=46, gap=bgap, tones=htones, val_size=17.5, center_in=(cx, cw))
            C.add_callout_in(g, cx + 16, 434, cw - 32, 46, ans_txt, tone=tone, size=17.5)

    # Bottom takeaway: two disjoint trades
    with s.group("c1538-bot", bounds=C.Rect(64, 524, 1152, 128)) as g:
        C.add_card_in(g, 64, 524, 1152, 128, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 88, 540, 1100, "!", "为什么第 4 天选 `3` 而不是反悔票 `5`？", tone="mint", r=16, title_size=20.0)
        C.add_rich_text_in(g, 88, 586, 1100, "因为 `3 < 5`！`8 - 3 = 5` 比 `8 - 5 = 3` 更赚。算法自动形成**两笔独立交易：`(1 → 5)` 赚 `4` + `(3 → 8)` 赚 `5` = `9`**！\n紫色的反悔票 `5` 永远安安静静躺在堆里等待；只要后面没更便宜的买点，它就会接力；有更便宜的，小根堆自然先配低价！", size=17.5, color=C.TEXT, leading=1.36)
    C.add_footer(s, 20, TOTAL, FOOTER_LABEL)
    _save(s, "20_cf865d_chain_1538.svg")


def s21_cf865d_why_twice():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · 母题二 CF 865D", "灵魂拷问：为什么 `p > q.top()` 要压入 2 次 `p`？")
    with s.group("twice-diag", bounds=C.Rect(64, 152, 1152, 240)) as g:
        C.add_card_in(g, 64, 152, 1152, 240, tone="white", radius=16, accent_top="#8B5CF6")
        g.text(90, 170, 900, spans=C.parse_spans("当天价格 `p` 触发了假卖出（`p > q.top()`），此时今天同时扮演**两个完全不同的角色**：", size=19.5, color=C.TEXT, bold=True), size=19.5, leading=1.0)
        C.add_flow_node_in(g, 108, 242, 232, 82, "今天触发卖出 `p`", subtitle="先兑现 `p - q.top()`", tone="amber", id="tw-src", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 456, 214, 320, 68, "第 1 个 `p`（反悔票）", subtitle="取消今天的卖出，改去未来卖", tone="violet", id="tw-1", title_size=18.5, sub_size=15.5)
        C.add_flow_node_in(g, 456, 302, 320, 68, "第 2 个 `p`（新买点）", subtitle="今天新掏钱再买 1 股全新股票", tone="sky", id="tw-2", title_size=18.5, sub_size=15.5)
        C.add_flow_node_in(g, 876, 242, 296, 82, "两张票彼此独立！", subtitle="后续可分别被两个更高价配对", tone="mint", id="tw-end", title_size=18.5, sub_size=15.5)
        g.connect("tw-src", "tw-1", style="elbow", stroke="#8B5CF6", stroke_width=2.4, marker_end="arrow")
        g.connect("tw-src", "tw-2", style="elbow", stroke=C.PRIMARY, stroke_width=2.4, marker_end="arrow")
        g.connect("tw-1", "tw-end", style="elbow", stroke="#10B981", stroke_width=2.4, marker_end="arrow")
        g.connect("tw-2", "tw-end", style="elbow", stroke="#10B981", stroke_width=2.4, marker_end="arrow")

    # Right vs Wrong on [1, 2, 10, 12]
    with s.group("tw-bad", bounds=C.Rect(64, 416, 564, 162)) as g:
        C.add_card_in(g, 64, 416, 564, 162, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 88, 434, 516, "×", "如果少压 1 次 `p`（反例 `[1, 2, 10, 12]`）", tone="pink", r=16, title_size=19.5)
        C.add_rich_text_in(g, 88, 480, 516, "Day 1: `{1}` → Day 2: `{2}` (`ans=1`) → Day 3: `{10}` (`ans=9`) → Day 4: `{12}` (`ans=11`)\n**漏掉了 `(2 → 10)` 这笔买低卖高！**", size=17.5, color=C.TEXT, leading=1.38)
    with s.group("tw-good", bounds=C.Rect(652, 416, 564, 162)) as g:
        C.add_card_in(g, 652, 416, 564, 162, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 434, 516, "√", "压入 2 次 `p` 的正确答案", tone="mint", r=16, title_size=19.5)
        C.add_rich_text_in(g, 676, 480, 516, "Day 2 压 `{2, 2}`（反悔票 + 新买点），Day 3 配走 `2` 得 `+8`，Day 4 配走另一个 `2` 得 `+10`！\n**总利润 `(12-1) + (10-2) = 19`**（完美满分！）", size=17.5, color=C.TEXT, leading=1.38)

    C.add_callout(s, "tw-tip", 64, 598, 1152, 54, "记法最简：`if (!q.empty() && p > q.top()) { ans += p - q.top(); q.pop(); q.push(p); }` 后**无条件再来一句 `q.push(p);`**！", tone="amber", size=17.5)
    C.add_footer(s, 21, TOTAL, FOOTER_LABEL)
    _save(s, "21_cf865d_why_twice.svg")


def s22_cf865d_overflow():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · 母题二 CF 865D", "边界与精度：`long long` 与时间复杂度分析")
    with s.group("ov-cards", bounds=C.Rect(64, 152, 1152, 250)) as g:
        cards = [
            ("1", "pink", "为什么 `long long` 必开？", "最坏情况：前 `1.5 × 10^{5}` 天价格 `1`，后 `1.5 × 10^{5}` 天价格 `10^{6}`。\n利润 = `1.5 × 10^{5} × (10^{6} - 1)` 约 `1.5 × 10^{11}`！\n远超 32 位 `int` 上限 `2.14 × 10^{9}`。"),
            ("2", "sky", "堆元素上限是多少？", "第 1 天 `1` 个；之后每天要么 `push` 1 次，要么 `pop` 1 次再 `push` 2 次。\n所以第 `i` 天结束时 **`q.size()` 恒等于 `i`**！\n空间严格 **`O(n)`**。"),
            ("3", "mint", "时间和空间复杂度", "循环 `n` 次，每次至多 1 次 `pop` 和 2 次 `push`。\n总时间 **`O(n log n)`**（`n = 3 × 10^{5}` 约 50 ms）。\n总空间 **`O(n)`**。"),
        ]
        cw = 368.0
        for i, (num, tone, title, desc) in enumerate(cards):
            cx = 64 + i * (cw + 24)
            C.add_card_in(g, cx, 152, cw, 250, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 174, cw - 36, num, title, tone=tone, r=17, title_size=20.0)
            C.add_rich_text_in(g, cx + 18, 228, cw - 36, desc, size=18.0, color=C.TEXT_SUB, leading=1.42)

    with s.group("ov-edge", bounds=C.Rect(64, 428, 1152, 150)) as g:
        C.add_card_in(g, 64, 428, 1152, 150, tone="white", radius=14, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 88, 444, 1100, "!", "极端边界快速手检（3 秒排除 BUG）", tone="violet", r=16, title_size=20.0)
        C.add_table_in(
            g, 88, 488, 1100, 78,
            ["单调递减 `[9, 7, 5, 1]`", "全部相等 `[5, 5, 5, 5]`", "只有 1 天 `[100]`", "严格单调递增 `[1, 4, 9]`"],
            [["均不满足 `p > q.top()` → **`0`**", "等号不触发卖出 → **`0`**", "循环结束直接输出 → **`0`**", "接力合并 `9 - 1` → **`8`**"]],
            [275, 275, 275, 275],
            header_size=16.5, cell_size=16.5,
        )

    C.add_callout(s, "ov-tip", 64, 598, 1152, 54, "黄金习惯：凡是涉及价格、利润、权值求和的贪心题，**变量和堆一律直接开 `ll`！**", tone="pink", size=19.0)
    C.add_footer(s, 22, TOTAL, FOOTER_LABEL)
    _save(s, "22_cf865d_overflow.svg")


def s23_cf865d_code_1():
    _code_slide(
        23, "23_cf865d_code_1.svg",
        "04 · 母题二 CF 865D", "CF 865D 完整 C++17 源码（1/2）：框架与建堆",
        CF865D_CODE[0:11],
        code_title="cf865d.cpp (1/2)", start_ln=1, hl_lines=[3, 10, 11],
        top_title="精简零多余数组",
        top_bullets=[
            "在线处理！根本不用开 `a[Maxn]` 存股价",
            "第 3 行：`typedef long long ll;` 必开",
            "第 10 行：小根堆 `greater<ll>` 维护买点与反悔票",
        ],
        bot_title="为什么不用 `scanf`？",
        bot_bullets=[
            "`n ≤ 3 × 10^{5}`，加上第 6–7 行快读即可轻松 AC",
            "搭配 `'\\n'` 换行，严禁使用 `endl`",
            "零全局数组，全程序仅 26 行！",
        ],
        callout="惊艳对比：这道 Codeforces 2400 分的经典名题，核心代码其实不到 **10 行**！",
        callout_tone="violet", size_px=18.0, line_h_px=29.0,
    )


def s24_cf865d_code_2():
    _code_slide(
        24, "24_cf865d_code_2.svg",
        "04 · 母题二 CF 865D", "CF 865D 完整 C++17 源码（2/2）：反悔核心循环",
        CF865D_CODE[11:26],
        code_title="cf865d.cpp (2/2)", start_ln=12, hl_lines=[16, 18, 19, 20, 22],
        top_title="关键 5 行逐句解析",
        top_bullets=[
            "第 16 行：`p > q.top()` 严格大于才赚钱",
            "第 18–19 行：赚取差价并弹出最便宜买点/反悔票",
            "第 20 & 22 行：**两张 `p`** 分别充当反悔票与新买点",
        ],
        bot_title="编译与实测结果",
        bot_bullets=[
            "`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`",
            "0 警告 0 错误，通过 120 组随机 DP 对拍",
            "样例 1 输出 **`20`**；样例 2 输出 **`41`**",
        ],
        callout="口诀：弹出更小赚差价，**反悔压一次，买点再压一次！**",
        callout_tone="mint", size_px=18.0, line_h_px=26.5,
    )


def build_part1() -> None:
    for fn in [
        s01_cover, s02_roadmap,
        s03_greedy_fail, s04_invoice_model, s05_two_paradigms, s06_when_valid, s07_heap_review,
        s08_p2949_stmt, s09_p2949_strategy, s10_p2949_proof,
        s11_p2949_trace_1, s12_p2949_trace_2, s13_p2949_schedule_check,
        s14_p2949_code_1, s15_p2949_code_2, s16_p2949_code_3,
        s17_cf865d_stmt, s18_cf865d_intuition, s19_cf865d_chain_1210, s20_cf865d_chain_1538,
        s21_cf865d_why_twice, s22_cf865d_overflow, s23_cf865d_code_1, s24_cf865d_code_2,
    ]:
        fn()
