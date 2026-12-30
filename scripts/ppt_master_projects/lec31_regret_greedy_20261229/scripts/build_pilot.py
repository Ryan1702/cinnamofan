"""5-slide pilot test for CinnamoFan x PPT-Master integration (Lecture 31)."""

import sys
from pathlib import Path

PROJECTS_ROOT = Path(__file__).resolve().parents[2]
PROJ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECTS_ROOT))

import cinnamo_svg as C  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 5
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 31 讲"


def slide_01_cover():
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 31 讲",
        title_lines=["进阶贪心：", "反悔贪心与优先队列"],
        subtitle_en="Regret Greedy & Priority Queue",
        intro="给贪心发一张“可撤回发票”：\n先大胆选，撞上瓶颈时用堆吐出最亏的一笔，\n一举打通任务调度、买低卖高与相邻互斥三类母题。",
        tags=[("反悔堆", "sky"), ("差值回推", "violet"), ("相邻反悔", "mint")],
    )
    # Flagship preview diagram inside cover card (736..1216, 128..602)
    pv.text(
        762 + 428 / 2.0, 152, 428,
        spans=C.parse_spans("反悔堆核心心法：可撤回决策", size=20.0, color=C.TEXT, bold=True),
        size=20.0, leading=1.0, valign="middle", box_h=30, align="center",
    )
    # Small-heap visual boxes
    C.add_flow_node_in(pv, 774, 210, 170, 68, "新任务收益 7", subtitle="截止时间已满", tone="sky", id="pv-new", title_size=18, sub_size=16)
    C.add_flow_node_in(pv, 1008, 210, 170, 68, "堆顶最差 3", subtitle="min-heap 最小值", tone="pink", id="pv-top", title_size=18, sub_size=16)
    pv.connect("pv-new", "pv-top", style="straight", stroke=C.PRIMARY, stroke_width=2.4, marker_end="arrow")
    # Comparison chip
    C.add_chip_in(pv, 868, 308, 216, 36, "7 > 3 → 退货换新！", tone="amber", size=16.5)
    # Down arrow
    C.add_arrow_in(pv, 976, 352, 976, 392, color="#10B981", width=2.8)
    # Result bar
    C.add_flow_node_in(pv, 804, 400, 344, 72, "净收益 +4 · 总个数不变", subtitle="弹出 3，压入 7，耗时 O(log n)", tone="mint", title_size=19, sub_size=16)
    C.add_callout_in(pv, 766, 502, 420, 74, "洛谷 P2949 · CF 865D · 洛谷 P1484\n3 大母题 + 3 份零警告 C++17 源码", tone="sky", size=16.5, bold=True)
    pv.__exit__(None, None, None)
    s.save(OUT / "01_cover.svg", force=True)


def slide_02_roadmap():
    s = C.new_slide(PROJ)
    C.add_header(s, "01 · 导学地图", "本讲路线：从“不敢回头”到“优雅反悔”")
    cards = [
        ("1", "sky", "反悔直觉与判定", "为什么要留“撤回发票”？\n对比普通贪心失效反例与反悔堆合法性条件。"),
        ("2", "amber", "直接替换反悔堆", "洛谷 P2949《Work Scheduling》：\n按截止时间排序，用小根堆退掉最便宜任务。"),
        ("3", "violet", "差值回推反悔", "CF 865D《Buy Low Sell High》：\n假卖出再塞回一次同价“买回权”，合并利润。"),
        ("4", "mint", "双向链表相邻反悔", "洛谷 P1484《种树》：\n把选 x 改成合并新点 w[L]+w[R]-w[x]。"),
    ]
    cw, ch, gx, gy = 564.0, 198.0, 24.0, 22.0
    for idx, (num, tone, title, desc) in enumerate(cards):
        col, row = idx % 2, idx // 2
        cx = C.MARGIN_X + col * (cw + gx)
        cy = 152.0 + row * (ch + gy)
        with s.group(f"roadmap-card-{num}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=16, accent_left=C.TONES[tone]["strong"])
            g.icon(
                ["tabler-outline/bulb", "tabler-outline/clock", "tabler-outline/arrows-diff", "tabler-outline/layers-linked"][idx],
                cx + cw - 52, cy + 20, size=28, fill=C.TONES[tone]["strong"], stroke_width=2,
            )
            C.add_badge_title_row_in(g, cx + 24, cy + 22, cw - 92, num, title, tone=tone, r=19, title_size=23.5)
            C.add_rich_text_in(g, cx + 24, cy + 82, cw - 48, desc, size=20.0, color=C.TEXT_SUB, leading=1.42)
    C.add_callout(s, "roadmap-tip", C.MARGIN_X, 594, C.CONTENT_W, 56, "核心认知跃迁：普通贪心 = 不可逆单行道；反悔贪心 = **优先队列驱动的可撤回最优解**", tone="sky", size=19.5)
    C.add_footer(s, 2, TOTAL, FOOTER_LABEL)
    s.save(OUT / "02_roadmap.svg", force=True)


def slide_03_diagram():
    s = C.new_slide(PROJ)
    C.add_header(s, "02 · 模型图解", "CF 865D：假卖出如何用“反悔票”接力赚差价")
    with s.group("price-chain", bounds=C.Rect(64, 152, 1152, 236)) as g:
        C.add_card_in(g, 64, 152, 1152, 236, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(90, 170, 500, spans=C.parse_spans("股价序列 `[1, 2, 10]`：从第 1 天到第 3 天", size=21, color=C.TEXT, bold=True), size=21, leading=1.0)
        C.add_flow_node_in(g, 110, 236, 200, 74, "Day 1 · 价格 1", subtitle="买入并入堆 `{1}`", tone="sky", id="d1", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 430, 236, 210, 74, "Day 2 · 价格 2", subtitle="假卖出赚 +1", tone="amber", id="d2", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 760, 236, 210, 74, "Day 3 · 价格 10", subtitle="用反悔票 2 再卖", tone="mint", id="d3", title_size=19, sub_size=16)
        g.connect("d1", "d2", style="straight", stroke=C.PRIMARY, stroke_width=2.6, marker_end="arrow")
        g.connect("d2", "d3", style="straight", stroke="#10B981", stroke_width=2.6, marker_end="arrow")
        # Preset block chevron badge showing total profit
        g.preset("homePlate", 1012, 240, 172, 66, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=1.6, adjust={"adj": "24%"})
        g.text(1014 + 152 / 2.0, 240, 152, spans=C.parse_spans("净赚 +9", size=22, color=C.PRIMARY_DARK, bold=True), size=22, leading=1.0, valign="middle", box_h=66, align="center")
        g.text(110, 330, 880, spans=C.parse_spans("等价公式：**(2 - 1) + (10 - 2) = 10 - 1 = 9**（中转价格 2 自动抵消！）", size=19.5, color=C.TEXT_SUB), size=19.5, leading=1.0)

    # Bottom dual cards
    with s.group("dual-left", bounds=C.Rect(64, 412, 564, 166)) as g:
        C.add_card_in(g, 64, 412, 564, 166, tone="white", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 88, 428, 516, "A", "为什么要塞入 **2 次** 当前价格 `p`？", tone="amber", r=17, title_size=21)
        C.add_bullets_in(g, 88, 476, 512, ["第 1 个 `p`：反悔今天的“假卖出”，转为持有", "第 2 个 `p`：今天本身也可以当作全新的买入"], size=18.5, space_after=8)
    with s.group("dual-right", bounds=C.Rect(652, 412, 564, 166)) as g:
        C.add_card_in(g, 652, 412, 564, 166, tone="white", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 428, 516, "B", "堆内只弹不赚亏：仅当 `p > q.top()`", tone="mint", r=17, title_size=21)
        C.add_bullets_in(g, 676, 476, 512, ["如果堆顶 >= `p`，卖出无利可图，仅压入 1 个 `p`", "时间复杂度 `O(n log n)`，空间 `O(n)`"], size=18.5, space_after=8)
    C.add_callout(s, "d3-tip", 64, 598, 1152, 54, "注意：答案上限可达 `n × 10^{9}` ≈ `3 × 10^{14}`，必须使用 `long long`！", tone="pink", size=19.0)
    C.add_footer(s, 3, TOTAL, FOOTER_LABEL)
    s.save(OUT / "03_diagram.svg", force=True)


def slide_04_table_math():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 模型选型", "三大反悔贪心母题速查与复杂度对比")
    with s.group("model-table", bounds=C.Rect(64, 152, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 344,
            ["母题模型", "典型例题", "数据结构", "反悔操作公式", "复杂度"],
            [
                ["截止时间调度", "P2949 Work Scheduling", "小根堆", "利润 > 堆顶则退旧换新", "O(n log n)"],
                ["买卖股票接力", "CF 865D Buy Low Sell High", "小根堆", "弹出 `x` 再压入两个 `p`", "O(n log n)"],
                ["相邻互斥选 k", "P1484 种树", "大根堆 + 双向链表", "新权 `w_{L} + w_{R} - w_{x}`", "O(n log n)"],
                ["通用本质对照", "模拟费用流入门", "可撤销优先队列", "退回差值等价于增广路", "视结构而定"],
            ],
            [196, 280, 196, 304, 176],
            header_size=19.0, cell_size=18.0,
            aligns=["center", "start", "center", "center", "center"],
            row_tones=[None, None, None, "sky"],
            col_code={4},
        )
    C.add_callout(s, "t4-tip", 64, 526, 1152, 110, "口诀：**选了后悔能退单，差值回推换更赚**。\n凡是涉及“最多选 k 个 / 有截止时间 / 选了相邻不能选”且暴力 DP 会超 `O(n^{2})` 时，\n优先排查是否能构造出带反悔机制的堆贪心。", tone="sky", size=19.5)
    C.add_footer(s, 4, TOTAL, FOOTER_LABEL)
    s.save(OUT / "04_table_math.svg", force=True)


def slide_05_code():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · 代码实现", "CF 865D：仅 26 行的反悔贪心核心代码（1/2）")
    code = [
        "#include <bits/stdc++.h>",
        "using namespace std;",
        "typedef long long ll;",
        "int main()",
        "{",
        "    ios::sync_with_stdio(false);",
        "    cin.tie(0);",
        "    int n;",
        "    cin >> n;",
        "    priority_queue<ll, vector<ll>, greater<ll>> q;",
        "    ll ans = 0;",
        "    for (int i = 1; i <= n; i++)",
        "    {",
        "        ll p;",
        "        cin >> p;",
        "        if (!q.empty() && p > q.top()) // 发现更优差价",
        "        {",
        "            ans += p - q.top();",
        "            q.pop();",
        "            q.push(p); // 反悔票",
        "        }",
        "        q.push(p); // 当作新买点",
        "    }",
        "    cout << ans << '\\n';",
        "    return 0;",
        "}",
    ]
    # Golden layout: 720px left code panel + 408px right dual stacked cards
    C.add_code_box(s, "code-main", 64, 148, 720, code[11:25], title="cf865d_core.cpp", hl_lines=[16, 18, 20, 22], size_px=17.5, line_h_px=27.5, start_ln=12)
    with s.group("right-top", bounds=C.Rect(808, 148, 408, 224)) as g:
        C.add_card_in(g, 808, 148, 408, 224, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 830, 166, 364, "1", "核心三行逐句解析", tone="sky", r=17, title_size=21)
        C.add_bullets_in(g, 830, 214, 362, [
            "第 16 行：仅当 `p > q.top()` 才产生正利润",
            "第 20 行：压入“反悔票”，允许以后再改卖",
            "第 22 行：无论盈亏，今天都能当新买点",
        ], size=17.5, space_after=10)
    with s.group("right-bot", bounds=C.Rect(808, 392, 408, 202)) as g:
        C.add_card_in(g, 808, 392, 408, 202, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 830, 410, 364, "!", "样例 `[1, 2, 10]` 快照", tone="amber", r=17, title_size=21)
        C.add_bullets_in(g, 830, 458, 362, [
            "Day 1 (`p=1`): `q = {1}`, `ans = 0`",
            "Day 2 (`p=2`): `q = {2, 2}`, `ans = 1`",
            "Day 3 (`p=10`): `q={2,10,10}`, `ans=9`",
        ], size=17.0, space_after=10, code_color="#B45309")
    C.add_callout(s, "code-tip", 64, 614, 1152, 46, "严格遵循 `CPP_STYLE_SPEC.md`：Allman 大括号 · 4 空格 · Vim `=` 空格 · `long long` 防溢出", tone="mint", size=18.0)
    C.add_footer(s, 5, TOTAL, FOOTER_LABEL)
    s.save(OUT / "05_code.svg", force=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    slide_01_cover()
    slide_02_roadmap()
    slide_03_diagram()
    slide_04_table_math()
    slide_05_code()
    print("Generated 5 pilot SVGs in", OUT)


if __name__ == "__main__":
    main()
