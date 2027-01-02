"""Lecture 70 Part 1 (slides 1-12): Cover, roadmap, cyclic DP vs Gauss, P3232 walk."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import PROJ, TOTAL, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s01_cover() -> None:
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip=f"Stage 5 · 第 70 讲 · 共 {TOTAL} 页",
        title_lines=["概率期望进阶：", "期望 DP 与线性方程组"],
        subtitle_en="Cyclic Expectation DP, Gauss & Tree Walks",
        intro="当期望转移出现环、无法拓扑递推时：列方程组丢高斯消元；在树上直接 O(n) 待定系数秒杀！",
        tags=[("有环期望", "pink"), ("高斯消元", "sky"), ("树上 O(n)", "mint"), ("换根概率", "violet")],
        title_size=48.0,
        chip_w=308.0,
    )
    try:
        C.add_chip_in(pv, 760, 152, 212, 32, "有环图 → Ax = b 求解", tone="sky", size=14.5)
        C.add_chip_in(pv, 986, 152, 206, 32, "树上 → k[u]·f[fa]+b[u]", tone="mint", size=14.0)
        # Graph with 1 <-> 2 cycle and absorbing endpoint 3 (no outgoing edge from 3)
        nodes = {"1": (850, 270, "sky"), "2": (1100, 270, "violet"), "3": (975, 424, "amber")}
        for u, v, col in [("1", "2", SKY), ("2", "3", AMB), ("1", "3", MINT)]:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            C.add_arrow_in(pv, x1 + dx * 27 / d, y1 + dy * 27 / d, x2 - dx * 29 / d, y2 - dy * 29 / d, color=col, width=3.0)
        pv.path("M 1076 254 Q 975 212 874 254", fill="none", stroke=PINK, stroke_width=2.4, dash="6 4", marker_end="arrow")
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(pv, cx, cy, 24, lbl, tone=tone, size=18.5)
        C.add_chip_in(pv, 796, 476, 360, 32, "终点 3 不再出发 · 仅设 1..n-1 未知数", tone="amber", size=14.5)
        C.add_chip_in(pv, 760, 540, 432, 34, "P3232 游走 · 树上随机游走 · P4284 概率充电器", tone="mint", size=14.5)
    finally:
        pv.__exit__(None, None, None)
    save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = make_slide(2, "学习路线 · 本讲全景", "从一般图高斯消元到树上 O(n) 线性消元与换根")
    cols = [
        ("1", "有环期望破局", "sky", "列方程组", ["DAG 期望 DP 回顾", "环状依赖为何死锁", "P3232 游走建方程", "排序不等式贪心编边"]),
        ("2", "高斯消元实战", "violet", "一般图 O(n^{3})", ["列主元防浮点爆炸", "P3232 完整代码讲解", "3 点完全图样例手推", "n <= 500 复杂度边界"]),
        ("3", "树上 O(n) 消元", "mint", "待定系数", ["f[u] = k[u]·f[fa]+b[u]", "叶到根代数消元图解", "treeWalk 代码精讲", "比高斯消元快 10^{6} 倍"]),
        ("4", "换根期望 DP", "amber", "正难则反", ["P4284 概率充电器", "1 - 全不通电转化", "两遍 DFS 信息流", "零除特判与避坑速查"]),
    ]
    with s.group("s2-cols", bounds=Rect(64, 152, 1152, 412)) as g:
        for i, (num, title, tone, tag, items) in enumerate(cols):
            x = 64 + i * 294
            y = card_with_badge(g, x, 152, 270, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_chip_in(g, x + 20, y, 134, 30, tag, tone=tone, size=14.5)
            C.add_bullets_in(g, x + 20, y + 48, 230, items, size=16.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            C.add_chip_in(g, x + 20, 514, 230, 32, f"第 {i + 1} 阶段核心模块", tone=tone, size=14.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 54, "破局一句话：算不出来就设为未知数 x_{i}——一般图丢高斯消元，树上自底向上线性消元！", tone="sky", size=18.0)
    save_slide(s, 2, "roadmap")


def _s03_dag_review() -> None:
    s = make_slide(3, "温故知新 · DAG 期望 DP", "无环图上按拓扑逆序递推，一切顺理成章")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "DAG 期望 DP 的舒适区", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "终点状态确定：dp[t] = 0",
            "无环保证：计算 dp[u] 时，所有后继 dp[v] 已算好",
            "转移式：dp[u] = sum  (dp[v] + w) / outdeg[u]",
            "时间复杂度极优：只需 O(V + E) 一次拓扑序",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "关键前提：状态转移图必须是 DAG（无环）", tone="mint", size=15.0)
    with s.group("s3-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=SKY)
        C.add_rich_text_in(g, 672, 174, 520, "DAG 顺序：从右往左一步到位", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        nodes = [("1", 726, "sky"), ("2", 866, "sky"), ("3", 1006, "mint"), ("n", 1146, "amber")]
        for i in range(3):
            C.add_arrow_in(g, nodes[i][1] + 27, 346, nodes[i + 1][1] - 29, 346, color=SKY, width=3.0)
        for lbl, cx, tone in nodes:
            C.add_graph_node_in(g, cx, 346, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 672, 514, 520, 34, "只要边全是单向无环，线性 DP 轻松秒杀！", tone="sky", size=15.0)
    C.add_callout(s, "s3-call", 64, 594, 1152, 54, "一旦出现一条双向边 u — v，dp[u] 依赖 dp[v] 同时 dp[v] 又依赖 dp[u]，DP 直接卡死！", tone="pink", size=18.0)
    save_slide(s, 3, "dag_review")


def _s04_cycle_deadlock() -> None:
    s = make_slide(4, "痛点直击 · 有环依赖", "双向图上的随机游走：你等我、我等你，永远算不出")
    with s.group("s4-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=PINK)
        C.add_rich_text_in(g, 88, 174, 512, "循环依赖示意图（u 和 v 互相转移）", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_graph_node_in(g, 196, 336, 26, "u", tone="sky", size=19.0)
        C.add_graph_node_in(g, 488, 336, 26, "v", tone="violet", size=19.0)
        g.path("M 222 318 Q 342 250 462 318", fill="none", stroke=PINK, stroke_width=3.2, marker_end="arrow")
        g.path("M 462 354 Q 342 422 222 354", fill="none", stroke=VIO, stroke_width=3.2, marker_end="arrow")
        C.add_chip_in(g, 240, 224, 204, 30, "E[u] 需要 E[v]", tone="pink", size=14.5)
        C.add_chip_in(g, 240, 412, 204, 30, "E[v] 又需要 E[u]", tone="violet", size=14.5)
        C.add_chip_in(g, 88, 514, 512, 34, "普通记忆化 DFS 也会无限递归栈溢出！", tone="pink", size=15.0)
    with s.group("s4-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "!", "破局关键：把“递推”改写成“方程”！", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "别急着立刻算出数值，先把每个 E[u] 当成未知数",
            "每个点写一条线性方程，n 个点就有 n 条方程",
            "一般无向图：丢给第 60 讲的**高斯消元** O(n^{3})",
            "如果图恰好是一棵树：自底向上线性消元 O(n)！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "本质：概率期望方程天然是线性的！", tone="mint", size=15.0)
    C.add_callout(s, "s4-call", 64, 594, 1152, 54, "记法：无环做 DP（递推），有环解方程（消元），树上做待定系数！", tone="sky", size=18.5)
    save_slide(s, 4, "cycle_deadlock")


def _s05_markov_intro() -> None:
    s = make_slide(5, "数学语言 · 线性方程组", "把每个状态看作未知数 x_{i}，整理成标准形式 Ax = b")
    with s.group("s5-fbg", bounds=Rect(64, 152, 1152, 114)) as g:
        C.add_card_in(g, 64, 152, 1152, 114, tone="sky", radius=16)
    C.add_formula(s, "s5-f1", r"x_{u} = \sum_{(v, u) \in E,\, v \neq n} \frac{x_{v}}{\deg[v]} + [u = 1]", 88, 166, 1104, 86, size=23.0)
    with s.group("s5-cards", bounds=Rect(64, 290, 1152, 280)) as g:
        items = [
            ("1", "为什么要移项？", "sky", "高斯消元要求所有未知数全部移到等号左边，常数全部留在等号右边（增广矩阵最后一列）。"),
            ("2", "为什么终点 n 不写方程？", "amber", "题意一旦到达 n 立刻结束游走，不再向外出发，因此终点 n 对任何邻居的转移贡献都是 0！"),
            ("3", "为什么 + [u == 1]？", "mint", "因为游戏起点就是 1 号点，第 0 步已经凭空“访问”了 1 号点 1 次，所以它要额外 +1！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 290, 368, 280, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, y + 12, 324, txt, size=17.5, color=C.TEXT, leading=1.45)
            C.add_chip_in(g, x + 22, 520, 324, 30, f"建模核心 · {num}/3", tone=tone, size=14.0)
    C.add_callout(s, "s5-call", 64, 594, 1152, 54, "移项结果：对角线 `mat[u][u] = 1.0`，邻居 `mat[u][v] -= 1.0 / deg[v]`，起点常数项 `= 1.0`！", tone="violet", size=18.0)
    save_slide(s, 5, "markov_intro")


def _s06_p3232_stmt() -> None:
    s = make_slide(6, "母题实战 · 洛谷 P3232", "《游走》：给 m 条边编 1..m 的号，最小化期望总分")
    with s.group("s6-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "题目要求与范围", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "无向简单连通图：n <= 500，m <= 125000",
            "从 1 号点出发，等概率随机选邻边走，到 n 停止",
            "每条边分配互不相同的编号 1..m",
            "最小化到达 n 时所走过边编号总和的期望值",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "关键：利用期望线性性拆分到每条边！", tone="sky", size=15.0)
    with s.group("s6-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "两步降维转化", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "总期望 = sum  边 e 的期望经过次数 × 它的编号",
            "边 e=(u, v) 的期望次数仅由点期望 val[u], val[v] 决定",
            "排序不等式：期望次数越大的边，配越小的编号 1, 2..",
            "只需解一个 (n - 1) × (n - 1) 的线性方程组！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "复杂度 O(n^{3})：500^{3} 约  1.25×10^{8} 稳过！", tone="mint", size=14.5)
    C.add_callout(s, "s6-call", 64, 594, 1152, 54, "为什么不直接对 m 条边列方程？m 可达 1.25×10^{5} 直接爆炸；转成 n 个点瞬间降维！", tone="mint", size=18.0)
    save_slide(s, 6, "p3232_stmt")


def _s07_edge_exp() -> None:
    s = make_slide(7, "期望拆解 · 点期望 → 边期望", "一条无向边 (u, v) 被走过多少次？只看两端点！")
    with s.group("s7-fbg", bounds=Rect(64, 152, 1152, 114)) as g:
        C.add_card_in(g, 64, 152, 1152, 114, tone="mint", radius=16)
    C.add_formula(s, "s7-f1", r"E[\text{edge}(u, v)] = [u \neq n]\frac{\mathrm{val}[u]}{\deg[u]} + [v \neq n]\frac{\mathrm{val}[v]}{\deg[v]}", 88, 166, 1104, 86, size=22.0)
    with s.group("s7-vis", bounds=Rect(64, 290, 1152, 280)) as g:
        C.add_card_in(g, 64, 290, 1152, 280, tone="white", radius=16, accent_top=SKY)
        C.add_graph_node_in(g, 280, 412, 28, "u", tone="sky", size=20.0)
        C.add_graph_node_in(g, 980, 412, 28, "v", tone="amber", size=20.0)
        C.add_arrow_in(g, 314, 396, 944, 396, color=SKY, width=3.2)
        C.add_arrow_in(g, 944, 428, 314, 428, color=AMB, width=3.2)
        C.add_chip_in(g, 468, 344, 324, 34, "从 u 走过去：val[u] / deg[u]", tone="sky", size=15.0)
        C.add_chip_in(g, 468, 448, 324, 34, "从 v 走回来：val[v] / deg[v]", tone="amber", size=15.0)
        C.add_chip_in(g, 96, 514, 1060, 34, "若其中一端是终点 n，则那一项贡献为 0（因为到达 n 后绝不再走回头路！）", tone="pink", size=15.0)
    C.add_callout(s, "s7-call", 64, 594, 1152, 54, "小细节：在计算边期望前，用 `sort(ev, greater<double>())` 降序排列再乘 `1, 2, ..., m`！", tone="sky", size=18.0)
    save_slide(s, 7, "edge_exp")


def _s08_p3232_trace() -> None:
    s = make_slide(8, "完整手推 · P3232 三点完全图", "n = 3, m = 3（两两相连），手算精确答案 3.333")
    latex = (
        r"\begin{aligned}"
        r"x_{1} - x_{2} / 2 &= 1 \\"
        r"-x_{1} / 2 + x_{2} &= 0 \\"
        r"3 x_{1} / 4 &= 1 \implies x_{1} = 4/3 \\"
        r"x_{2} &= 2/3"
        r"\end{aligned}"
    )
    steps = [
        ("1", "点 1：来自点 2 一半 + 起点 1", "sky"),
        ("2", "点 2：来自点 1 一半（终点 3 不出）", "violet"),
        ("3", "消元解出点 1 期望经过 4/3 次", "mint"),
        ("4", "代回得点 2 期望经过 2/3 次", "amber"),
    ]
    C.add_derivation_ladder(s, "s8-lad", 64, 152, 1152, 418, latex, steps, formula_size=22.0, left_ratio=0.58, header_title="3 节点完全图增广矩阵消元手推")
    C.add_callout(s, "s8-call", 64, 594, 1152, 54, "代算 3 条边期望：(1,2)=1，(1,3)=2/3，(2,3)=1/3 → 贪心：1×1 + 2×(2/3) + 3×(1/3) = 10/3 约  3.333！", tone="mint", size=17.5)
    save_slide(s, 8, "p3232_trace")


def _s09_matrix_build() -> None:
    s = make_slide(9, "高斯消元 · 矩阵构造细节", "每个变量怎么填进 mat[Maxn][Maxn] 才不会错？")
    with s.group("s9-tbl", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 286,
            headers=["位置", "赋值表达式", "数学含义"],
            rows=[
                ["对角线 mat[u][u]", "1.0", "方程左侧自身未知数 x_{u}"],
                ["非终点邻居 mat[u][v]", "-= 1.0 / deg[v]", "移项后来自邻居 v 的转移概率"],
                ["终点邻居 v == n", "跳过不填！", "到达 n 后停止，绝不再发出转移"],
                ["增广列 mat[u][sz + 1]", "u == 1 ? 1.0 : 0.0", "起点第 0 步自带的 1 次访问"],
            ],
            col_widths=[300, 320, 532],
            row_tones=["sky", "mint", "pink", "amber"],
        )
    with s.group("s9-bot", bounds=Rect(64, 462, 1152, 108)) as g:
        C.add_card_in(g, 64, 462, 1152, 108, tone="violet", radius=16)
        C.add_rich_text_in(g, 88, 480, 1104, "为什么写成 `mat[u][v] -= 1.0 / deg[v]` 而不是 `=`？", size=18.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 514, 1104, "使用 `-=` 可以天然兼容存在重边的情况！养成习惯写 `-=`，永远少一个坑。", size=17.5, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s9-call", 64, 594, 1152, 54, "矩阵大小：sz = n - 1，增广列在下标 `sz + 1`，循环边界写清 `<= sz + 1`！", tone="sky", size=18.0)
    save_slide(s, 9, "matrix_build")


def _s10_gauss_pivot() -> None:
    s = make_slide(10, "数值稳定 · 列主元消元", "每列挑绝对值最大的行换上来，防止除以极小数！")
    with s.group("s10-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "高斯-约当消元（一步到位）", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "找第 i 列中 `fabs(mat[r][i])` 最大的行 piv",
            "交换第 i 行与第 piv 行：`swap(mat[i], mat[piv])`",
            "把主元行归一化：整行除以 `mat[i][i]`",
            "消掉除 i 以外**所有行**（上方+下方）的第 i 列！",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "省去回代步：结束时最后一列直接就是解 val[i]！", tone="sky", size=14.5)
    with s.group("s10-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "为什么本题方程组一定有唯一解？", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "图连通，任意点都有正概率最终走到终点 n",
            "矩阵严格满足对角占优（或不可约对角占优）",
            "因此矩阵行列式必非零，方程组必有唯一实数解",
            "无须写复杂的自由元判定（但在一般题目仍应留心）",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "时间复杂度严格 O(n^{3})，空间 O(n^{2})", tone="mint", size=15.0)
    C.add_callout(s, "s10-call", 64, 594, 1152, 54, "小技巧：若 `mat` 是二维数组，C++ 中 `swap(mat[i], mat[piv])` 直接支持整行交换！", tone="mint", size=18.0)
    save_slide(s, 10, "gauss_pivot")


def _s11_p3232_check() -> None:
    s = make_slide(11, "复杂度评估 · 什么时候会炸？", "O(n^{3}) 是悬崖：n <= 500 稳过，n = 5000 秒炸！")
    with s.group("s11-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["图的规模 n", "高斯消元 O(n^{3})", "树上线性消元 O(n)", "推荐策略"],
            rows=[
                ["n <= 400", "约  6 × 10^{7} (0.1s)", "忽略不计", "放心写高斯消元"],
                ["n = 500", "约  1.25 × 10^{8} (0.3s)", "忽略不计", "O2 + 列主元稳过"],
                ["n = 10^{5}（树！）", "10^{15}（绝对 TLE）", "10^{5}（0.02s）", "必须用树上待定系数！"],
            ],
            col_widths=[250, 300, 300, 302],
            row_tones=["mint", "amber", "pink"],
        )
    with s.group("s11-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="sky", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "遇到网格图或带状矩阵怎么办？", size=19.5, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 506, 1104, "高阶技巧叫“主元消元法”（只把第一行/第一列设为主元），可将网格图随机游走从 O((nm)^{3}) 压到 O(n^{3})！", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s11-call", 64, 594, 1152, 54, "马上进入代码精讲，然后直奔令人惊艳的树上 O(n) 线性消元！", tone="sky", size=18.0)
    save_slide(s, 11, "p3232_check")


def _s12_part1_recap() -> None:
    s = make_slide(12, "阶段小结 · 过渡", "P3232 的完整解题闭环：三步拿下满分")
    with s.group("s12-cards", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "列点期望方程", "sky", "除终点 n 外，为 1..n-1 列线性方程 Ax = b，起点右侧填 1.0。"),
            ("2", "高斯消元求解", "violet", "用列主元高斯-约当消元解出每个点的期望经过次数 val[u]。"),
            ("3", "算边期望贪心", "mint", "ev = val[u]/deg[u] + val[v]/deg[v]，降序乘 1, 2, ..., m 输出。"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, f"P3232 第 {num} 步", tone=tone, size=15.0)
    C.add_callout(s, "s12-call", 64, 594, 1152, 54, "下一页：逐行精讲 `p3232_walk.cpp` 核心代码！", tone="sky", size=18.0)
    save_slide(s, 12, "part1_recap")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_dag_review()
    _s04_cycle_deadlock()
    _s05_markov_intro()
    _s06_p3232_stmt()
    _s07_edge_exp()
    _s08_p3232_trace()
    _s09_matrix_build()
    _s10_gauss_pivot()
    _s11_p3232_check()
    _s12_part1_recap()
