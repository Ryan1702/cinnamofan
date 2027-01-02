"""Lecture 66 Part 3 (slides 25-36): Complexity, bipartite O(m sqrt n), min-cut & P2762 closure."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import P2762_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]
SLATE = C.TONES["slate"]["strong"]


def _s25_complexity() -> None:
    s = make_slide(25, "复杂度分析 · 实战天花板", "Dinic 在三类典型图上的时间上界")
    with s.group("s25-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["图的类型", "最坏时间复杂度", "为什么这么快？", "典型题目"],
            rows=[
                ["一般有向图", "O(n^{2} m)", "最多 n-1 轮，每轮 DFS 最多 O(nm)", "P3376 最大流模板"],
                ["单位容量图", "O(m · min(n^{2/3}, m^{1/2}))", "满流边瞬间饱和消失", "边不相交路径"],
                ["二分图（单位边权）", "O(m√n)", "Hopcroft-Karp 等价！", "P3386 最大匹配加速"],
            ],
            col_widths=[240, 290, 340, 282],
            row_tones=["sky", "mint", "violet"],
        )
    with s.group("s25-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="amber", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "实战经验法则（O(n^{2}m) 远比看上去宽裕）", size=19.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 508, 1104, "在非刻意卡 Dinic 的题目里，n <= 2000、m <= 20000 通常几十毫秒就能跑完；只有面对 n = 10^{5} 的二分图匹配才需要注意单位容量复杂度优势。", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s25-call", 64, 594, 1152, 54, "遇到“看似很大但结构分层/单位容量”的图，放心先写 Dinic！", tone="sky", size=18.0)
    save_slide(s, 25, "complexity")


def _s26_bipartite_proof() -> None:
    s = make_slide(26, "理论进阶 · 二分图特化", "为什么二分图跑 Dinic 只需 O(m√n)？")
    latex = (
        r"\begin{aligned}"
        r"\text{Rounds } 1..\sqrt{n} &: O(m\sqrt{n}) \\"
        r"\text{Path len} &\ge \sqrt{n} \\"
        r"\text{Flow left} &\le n / \sqrt{n} = \sqrt{n} \\"
        r"\text{Phase 2} &: O(m\sqrt{n})"
        r"\end{aligned}"
    )
    steps = [
        ("1", "前 √n 轮每轮仅 O(m)，累计耗时 O(m√n)", "sky"),
        ("2", "此后每条增广路长度至少为 √n", "violet"),
        ("3", "点不重复，剩余未匹配流量 <= √n", "mint"),
        ("4", "每推 1 流量最多花 O(m)，总计 O(m√n)", "amber"),
    ]
    C.add_derivation_ladder(s, "s26-lad", 64, 152, 1152, 418, latex, steps, formula_size=22.0, left_ratio=0.58, header_title="二分图单位容量 Dinic 复杂度证明")
    C.add_callout(s, "s26-call", 64, 594, 1152, 54, "结论：当二分图点数达 10^{5} 时，用 Dinic 可以直接吊打 O(nm) 的匈牙利算法！", tone="mint", size=18.0)
    save_slide(s, 26, "bipartite_proof")


def _s27_algo_compare() -> None:
    s = make_slide(27, "算法选型 · 横向对比", "EK vs Dinic vs ISAP：赛场只背哪一个？")
    with s.group("s27-tbl", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 286,
            headers=["算法", "理论复杂度", "代码量", "优势 / 劣势", "推荐指数"],
            rows=[
                ["EK (BFS)", "O(n m^{2})", "约 40 行", "好写但慢，易 TLE", "一般不推荐"],
                ["Dinic", "O(n^{2} m)", "约 55 行", "最稳、易扩展费用流与最小割", "主力必背"],
                ["ISAP", "O(n^{2} m)", "约 65 行", "只跑 1 次 BFS + gap 优化", "卡常备选"],
                ["HLPP", "O(n^{2}√m)", "约 120 行", "理论最快，但代码长易写挂", "极少用到"],
            ],
            col_widths=[160, 190, 130, 442, 230],
            row_tones=["pink", "mint", "sky", "amber"],
        )
    with s.group("s27-bot", bounds=Rect(64, 462, 1152, 108)) as g:
        C.add_card_in(g, 64, 462, 1152, 108, tone="sky", radius=16)
        C.add_rich_text_in(g, 88, 480, 1104, "ISAP 的 gap 优化一句话理解：", size=18.5, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 514, 1104, "维护每一层点数 gap[dep]；一旦某层点数掉成 0，说明源汇之间出现“断层”，立刻终止整个算法！", size=17.5, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s27-call", 64, 594, 1152, 54, "策略：99% 的比赛题目用 Dinic（当前弧+炸点）就能稳拿满分，把精力留给建图！", tone="mint", size=18.0)
    save_slide(s, 27, "algo_compare")


def _s28_mincut_mindset() -> None:
    s = make_slide(28, "最小割建模 · 思维跃迁", "如何把“选或不选”翻译成一张最小割网络？")
    with s.group("s28-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "S 侧 = 选 / 方案 A", "sky", "源点 s 代表选择集合 S。给节点 u 连边 (s, u, w) 表示：若 u 最终落入 T 侧，就要割掉这条边付出代价 w。"),
            ("2", "T 侧 = 不选 / 方案 B", "amber", "汇点 t 代表不选集合 T。给节点 u 连边 (u, t, c) 表示：若 u 最终落入 S 侧，就要割掉这条边付出代价 c。"),
            ("3", "Inf 边 = 绑定依赖", "pink", "连边 (u, v, Inf) 表示禁止出现 u in S 且 v in T！因为一旦违反就会被迫割掉无穷大边，绝不是最小割。"),
        ]
        for i, (num, title, tone, desc) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, y + 18, 324, desc, size=18.0, color=C.TEXT, leading=1.48)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["割 (s,u) = 放弃 u", "割 (u,t) = 为 u 付费", "u→v(Inf) = 选 u 必选 v"][i], tone=tone, size=14.5)
    C.add_callout(s, "s28-call", 64, 594, 1152, 54, "万能公式：最大收益 = 所有正收益总和 - 最小割（被迫放弃的收益 + 必须支付的成本）。", tone="sky", size=18.0)
    save_slide(s, 28, "mincut_mindset")


def _s29_vertex_split() -> None:
    s = make_slide(29, "建模技巧 · 拆点限流", "割边只能限制边？把点拆成“入点 + 出点”！")
    with s.group("s29-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=VIO)
        C.add_rich_text_in(g, 88, 174, 1104, "节点容量限制 / 点割：把点 v 拆成 v_{in} 与 v_{out}", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_arrow_in(g, 166, 300, 382, 336, color=SLATE, width=2.8)
        C.add_arrow_in(g, 166, 396, 382, 356, color=SLATE, width=2.8)
        C.add_arrow_in(g, 444, 346, 734, 346, color=PINK, width=3.8)
        g.rect(532, 310, 120, 28, rx=8, fill=C.TONES["pink"]["fill"], stroke=PINK, stroke_width=1.5)
        C.add_rich_text_in(g, 532, 314, 120, "容量 cap(v)", size=15.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 796, 336, 1016, 300, color=SLATE, width=2.8)
        C.add_arrow_in(g, 796, 356, 1016, 396, color=SLATE, width=2.8)
        C.add_graph_node_in(g, 140, 294, 22, "a", tone="sky", size=17.0)
        C.add_graph_node_in(g, 140, 402, 22, "b", tone="sky", size=17.0)
        C.add_graph_node_in(g, 414, 346, 26, "v1", tone="violet", size=16.5)
        C.add_graph_node_in(g, 768, 346, 26, "v2", tone="violet", size=16.5)
        C.add_graph_node_in(g, 1046, 294, 22, "c", tone="mint", size=17.0)
        C.add_graph_node_in(g, 1046, 402, 22, "d", tone="mint", size=17.0)
        C.add_chip_in(g, 92, 470, 500, 38, "所有原入边连到 v_{in}（代码里写 id = v）", tone="sky", size=15.0)
        C.add_chip_in(g, 622, 470, 530, 38, "所有原出边从 v_{out} 出发（代码里写 id = v + n）", tone="mint", size=15.0)
        C.add_chip_in(g, 92, 518, 1060, 34, "割掉中间红边 (v_{in}, v_{out}) 等价于删除节点 v！点数翻倍为 2n，数组开足！", tone="pink", size=14.5)
    C.add_callout(s, "s29-call", 64, 594, 1152, 54, "拆点口诀：入边进 v，出边出 v+n，内部连 (v, v+n, 点权)；若 s/t 不能被割则设为 Inf。", tone="violet", size=18.0)
    save_slide(s, 29, "vertex_split")


def _s30_closure_def() -> None:
    s = make_slide(30, "经典模型 · 最大权闭合子图", "选一个实验，就必须同时买齐它依赖的所有仪器")
    with s.group("s30-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "什么叫闭合子图？", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 6, 512, [
            "给定有向图，每个点有实数权 w_{i}（可正可负）",
            "选出一个点集 U，从 U 出发的所有边终点仍在 U 内",
            "通俗版：做了某实验，它需要的所有前置仪器必须全买",
            "目标：最大化选中点集的权值之和 sum w_{u}",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "正权 = 收益（实验），负权 = 成本（仪器）", tone="sky", size=15.0)
    with s.group("s30-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "标准三步建图法", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 6, 520, [
            "若 w_{u} > 0：连边 (s, u, w_{u})，记入 `sumPos`",
            "若 w_{u} < 0：连边 (u, t, -w_{u})（取绝对值！）",
            "原图每条依赖边 u → v：连边 (u, v, Inf)",
            "答案 = `sumPos` - dinic(s, t)！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "S 侧点集（dep != -1）即为最优选择方案！", tone="mint", size=15.0)
    C.add_callout(s, "s30-call", 64, 594, 1152, 54, "只要题意出现“做 A 必须先做 B，A 给奖励 B 收费用”，条件反射最大权闭合子图！", tone="mint", size=18.0)
    save_slide(s, 30, "closure_def")


def _s31_p2762_visual() -> None:
    s = make_slide(31, "母题图解 · 洛谷 P2762", "太空飞行计划样例：2 个实验 + 3 台仪器")
    with s.group("s31-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=SKY)
        C.add_chip_in(g, 92, 174, 340, 34, "`sumPos` = 10 + 25 = 35", tone="sky", size=16.0)
        C.add_chip_in(g, 456, 174, 340, 34, "最小割 = 5 + 6 + 7 = 18", tone="pink", size=16.0)
        C.add_chip_in(g, 820, 174, 360, 34, "最大净赚 = 35 - 18 = 17", tone="mint", size=16.0)
        nodes = {
            "s": (152, 354, "violet"),
            "E1": (440, 290, "sky"), "E2": (440, 420, "sky"),
            "I1": (790, 250, "amber"), "I2": (790, 354, "amber"), "I3": (790, 458, "amber"),
            "t": (1088, 354, "mint"),
        }
        edges = [
            ("s", "E1", "10", SKY, None), ("s", "E2", "25", SKY, None),
            ("E1", "I1", "Inf", VIO, None), ("E1", "I2", "Inf", VIO, None),
            ("E2", "I2", "Inf", VIO, None), ("E2", "I3", "Inf", VIO, None),
            ("I1", "t", "5", PINK, "6 4"), ("I2", "t", "6", PINK, "6 4"), ("I3", "t", "7", PINK, "6 4"),
        ]
        for u, v, lbl, col, dsh in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=2.8, dash=dsh)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            nx, ny = -dy / d, dx / d
            g.rect(mx + nx * 28 - 20, my + ny * 28 - 11, 40, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.1)
            C.add_rich_text_in(g, mx + nx * 28 - 20, my + ny * 28 - 9, 40, lbl, size=13.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=17.0)
        C.add_chip_in(g, 92, 514, 1088, 36, "红虚线 (I1→t, I2→t, I3→t) 总割权 18 < 放弃实验 35，因此全选实验 1,2 与仪器 1,2,3！", tone="mint", size=16.0)
    C.add_callout(s, "s31-call", 64, 594, 1152, 54, "输入陷阱：P2762 每行实验的仪器个数不固定，必须用 getline + stringstream 读入！", tone="amber", size=18.0)
    save_slide(s, 31, "p2762_visual")


def _s32_closure_proof() -> None:
    s = make_slide(32, "严谨推导 · 最小割等价性", "四行公式证明：`sumPos` - `minCut` = 最大闭合子图")
    latex = (
        r"\begin{aligned}"
        r"\text{Finite cut} &\implies S \text{ closed} \\"
        r"\mathrm{cap}(S, T) &= \sum_{u \in T^{+}} w_{u} + \sum_{v \in S^{-}} |w_{v}| \\"
        r"W^{+} - \mathrm{cap}(S, T) &= \sum_{u \in S^{+}} w_{u} - \sum_{v \in S^{-}} |w_{v}| \\"
        r"\max \mathrm{profit}(S) &= W^{+} - \min \mathrm{cap}(S, T)"
        r"\end{aligned}"
    )
    steps = [
        ("1", "有限割绝不剪 Inf 边，故 S 必然闭合", "sky"),
        ("2", "割边只含未选正权与已选负权绝对值", "pink"),
        ("3", "总正权 W^{+} 减未选正权，得已选正权", "violet"),
        ("4", "最小化割容量 = 最大化净收益！", "mint"),
    ]
    C.add_derivation_ladder(s, "s32-lad", 64, 152, 1152, 418, latex, steps, formula_size=19.5, header_title="闭合子图与最小割等价推导", preview_text="max profit(S) = W+ - min cap(S, T)")
    C.add_callout(s, "s32-call", 64, 594, 1152, 54, "记住：这套“先全拿正权，再用最小割扣掉放弃与成本”的推导通用于所有收益/惩罚题！", tone="mint", size=18.0)
    save_slide(s, 32, "closure_proof")


def _s33_p2762_code1() -> None:
    add_code_slide(
        33, "代码精讲 · p2762_closure.cpp (1/3)", "使用 getline + stringstream 解析不定长依赖",
        "p2762_code_1", P2762_CODE, "p2762_closure.cpp", 84, 99, [88, 92, 96, 97],
        "读入细节", [
            "cin >> m >> n 后先吃掉当前行换行符",
            "getline(cin, line) 读取完整一行实验",
            "ss >> w 读收益，while(ss >> x) 读仪器",
        ],
        "编号规划", "源 s = 0，实验 1..m，仪器 m+1..m+n，汇 t = m+n+1。",
        "如果实验收益可能 <= 0，应先判断 if (w > 0) 才连边并累入 `sumPos`。", "sky",
    )


def _s34_p2762_code2() -> None:
    add_code_slide(
        34, "代码精讲 · p2762_closure.cpp (2/3)", "连入依赖 Inf 边与仪器成本边，计算答案",
        "p2762_code_2", P2762_CODE, "p2762_closure.cpp", 97, 112, [99, 100, 106, 109],
        "建图核对", [
            "依赖边 (i, m+x, Inf) 绑定实验与仪器",
            "仪器边 (m+j, t, cost) 表示购买费用",
            "ans = `sumPos` - dinic() 直接得最大净利",
        ],
        "Inf 选型", "本例 Inf = 1e15，足够大且不会在累加时溢出 long long。",
        "注意把实验收益、仪器费用与 dinic() 全部设为 long long，防止爆 int。", "mint",
    )


def _s35_p2762_code3() -> None:
    add_dual_code_slide(
        35, "代码精讲 · p2762_closure.cpp (3/3)", "从最后一次 BFS 的 dep[] 提取最优实验与仪器",
        "p2762_code_3", P2762_CODE, "p2762_closure.cpp",
        110, 122, [112, 115, 117],
        123, 134, [125, 127, 132],
        "跑完 dinic() 后不要再改 dep[]：dep[u] != -1 恰好就是最大权闭合子图的全部节点！", "violet",
    )


def _s36_p2762_summary() -> None:
    s = make_slide(36, "模型迁移 · 闭合子图家族", "哪些看似无关的题其实是同一张闭合子图？")
    with s.group("s36-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "最大获利 (NOI 2006)", "sky", "建通信站花成本，服务某用户获收益且需建齐两端站 → 用户连向两站 (Inf)。"),
            ("2", "文理分科 (二选一收益)", "mint", "建额外组合虚拟点表示“全选文 / 全选理”的额外奖金，绑向对应同学 (Inf)。"),
            ("3", "寿司餐厅 (NOI 2017)", "violet", "区间 [l,r] 依赖 [l+1,r] 与 [l,r-1]；单点向种类负权点连 Inf。"),
            ("4", "工程选择 / 课程先修", "amber", "选课有学分奖惩且存在先修 DAG 依赖 → 直接套用 s→正权、负权→t、依赖 Inf。"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 8, 522, txt, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, "统一骨架：`sumPos` - `minCut`", tone=tone, size=14.0)
    C.add_callout(s, "s36-call", 64, 594, 1152, 54, "高级技巧：遇到“同时选 A 和 B 才奖励”就新建一个虚拟正权点，分别向 A 和 B 连 Inf！", tone="sky", size=18.0)
    save_slide(s, 36, "p2762_summary")


def build_part3() -> None:
    _s25_complexity()
    _s26_bipartite_proof()
    _s27_algo_compare()
    _s28_mincut_mindset()
    _s29_vertex_split()
    _s30_closure_def()
    _s31_p2762_visual()
    _s32_closure_proof()
    _s33_p2762_code1()
    _s34_p2762_code2()
    _s35_p2762_code3()
    _s36_p2762_summary()
