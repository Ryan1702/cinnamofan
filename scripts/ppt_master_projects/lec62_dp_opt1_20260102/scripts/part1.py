"""Slides 01-13 for Lecture 62 (DP优化I：单调队列、斜率优化与四边形不等式)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P1776_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part1() -> None:
    # 01 Cover
    s = C.new_slide(C.Path(__file__).resolve().parents[1], role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 62 讲",
        title_lines=["DP 优化 I：单调队列、", "斜率优化与四边形不等式"],
        subtitle_en="Monotonic Queue, CHT & Quadrangle Inequality",
        intro="从 O(n^2) 到 O(n)：掌握滑动窗口极值、下凸壳直尺切线与决策单调性三大经典加速引擎。",
        tags=[("单调队列 DP", "sky"), ("斜率优化 CHT", "violet"), ("四边形不等式", "mint")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        title_size=46.0,
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "核心几何直觉：下凸壳 + 斜率 k 直尺", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        # Axes
        ox, oy = 786.0, 418.0
        g.line(ox, oy, 1170, oy, stroke=C.TEXT_MUTED, stroke_width=1.6, marker_end="arrow", marker_size="med")
        g.line(ox, oy, ox, 198, stroke=C.TEXT_MUTED, stroke_width=1.6, marker_end="arrow", marker_size="med")
        # True lower convex hull points (strictly increasing slopes in math Y-up coords)
        pts = [(826, 366), (910, 354), (1000, 314), (1094, 232)]
        for i in range(len(pts) - 1):
            g.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], stroke=C.PRIMARY, stroke_width=2.6)
        # Discarded upper point (clearly above segment 1-3)
        C.add_graph_node_in(g, 922, 244, 12, "x", tone="pink", size=14)
        g.line(826, 366, 922, 244, stroke=C.TONES["pink"]["border"], stroke_width=1.6, dash="5 4")
        g.line(922, 244, 1000, 314, stroke=C.TONES["pink"]["border"], stroke_width=1.6, dash="5 4")
        # Tangent ruler line at pts[1] (910, 354), slope strictly between (1->2) and (2->3)
        g.line(798, 386, 1118, 294, stroke=C.TONES["mint"]["strong"], stroke_width=2.0, dash="6 4")
        for idx, (px, py) in enumerate(pts):
            tn = "mint" if idx == 1 else "sky"
            C.add_graph_node_in(g, px, py, 14, str(idx + 1), tone=tn, size=14)
        C.add_formula(s, "cov-f", r"Y_{j} = k \cdot X_{j} + b \quad\implies\quad O(n^2) \to O(n)", 756, 456, 440, 74, size=20.0, color=C.PRIMARY_DARK)
        C.add_chip_in(g, 826, 542, 300, 34, "最小截距 b = 最优 DP 值", tone="mint", size=16.0)
    save_slide(s, 1, "cover")

    # 02 Roadmap: 3 Pillars
    s = make_slide(2, "01 · 学习地图", "DP 优化三驾马车：认准转移式特征秒选武器")
    pillars = [
        ("1", "单调队列优化", "决策区间是定长滑动窗口，\n代价函数可拆成 f(j) + g(i)。", "O(nW) 多重背包\n洛谷 P1776", "sky"),
        ("2", "斜率优化 (CHT)", "转移含交叉项 a_{i} * b_{j}，\n整理成直线方程维护凸壳。", "玩具装箱\n洛谷 P3195", "violet"),
        ("3", "决策单调性", "满足四边形不等式，\n最优决策点 opt 单调不减。", "石子合并 / 分治\n洛谷 P1880", "mint"),
    ]
    with s.group("s2-cards", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, head, desc, ex, tn) in enumerate(pillars):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 158, 368, 410, tone="white", radius=18, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 222, 26, num, tone=tn, size=20)
            C.add_rich_text_in(g, cx + 24, 268, 320, head, size=23.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 24, 318, 320, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.45)
            C.add_card_in(g, cx + 32, 434, 304, 98, tone=tn, radius=12)
            C.add_rich_text_in(g, cx + 44, 456, 280, ex, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 56, "优化 DP 永远只有一件事：把“重复比较已经淘汰的旧决策”砍掉！", tone="sky", size=18.5)
    save_slide(s, 2, "roadmap")

    # 03 Core view: Decision pruning
    s = make_slide(3, "01 · 优化总纲", "从暴力到加速：先看懂你的 DP 转移式长什么样")
    headers = ["转移式结构特征", "能否拆分 i 与 j?", "对应优化手段", "时间复杂度降幅"]
    rows_t = [
        ["dp[i] = max_{j in [l(i), r(i)]} f(j) + c(i)", "完全可分离", "单调队列优化", "O(n^2)  ->  O(n)"],
        ["dp[i] = min_{j < i} (dp[j] + a(i)*b(j))", "含交叉乘积项", "斜率优化 (CHT)", "O(n^2)  ->  O(n) / O(n log n)"],
        ["opt[i] <= opt[i + 1] (四边形不等式)", "不可分离但单调", "决策单调性 / 分治", "O(n^3)  ->  O(n^2) / O(n log n)"],
        ["交叉项且查询/斜率均无单调性", "无单调性", "李超线段树 (第 64 讲)", "O(n^2)  ->  O(n log V)"],
    ]
    with s.group("s3-tbl", bounds=Rect(64, 162, 1152, 342)) as _gt:
        C.add_table_in(_gt, 64, 162, 1152, 342, headers, rows_t, [410, 200, 270, 272],
                       header_size=18.5, cell_size=17.0, aligns=["left", "center", "center", "center"],
                       col_code={3}, row_tones=["sky", "violet", "mint", "amber"])
    with s.group("s3-note", bounds=Rect(64, 522, 1152, 58)) as g:
        C.add_card_in(g, 64, 522, 1152, 58, tone="sky", radius=12)
        C.add_rich_text_in(g, 92, 539, 1096, "做题第一步：写出朴素方程 -> 划出只与 j 有关的项 -> 划出只与 i 有关的项 -> 看有没有交叉项！", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s3-call", 64, 598, 1152, 54, "千万别死背模板！先用这 4 行特征表对号入座，选对工具事半功倍。", tone="mint", size=18.5)
    save_slide(s, 3, "overview_table")

    # 04 Monotonic queue DP template
    s = make_slide(4, "02 · 单调队列 DP", "单调队列优化核心：定长滑动窗口维护极值")
    with s.group("s4-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 608, 420, "1", "适用条件：决策区间右端与左端同步右移", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s4-f1", r"dp[i] = \max_{i - L \le j \le i - 1} \big\{\, f(j) \,\big\} + g(i)", 88, cy + 8, 560, 84, size=22.0, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 112, 552, [
            "队列里存的是候选下标 j，按时间严格递增。",
            "同时保证队内值 f(j) 严格单调递减。",
            "队头 hh 就是当前窗口的最优决策点！",
            "每个下标最多入队 1 次、出队 1 次，均摊 O(1)。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
        cy2 = card_with_badge(g, 696, 152, 520, 420, "2", "每步固定三动作", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 730, cy2 + 12, 452, 82, "1. 弹队头（过期淘汰）", subtitle="while (q[hh] < i - L) hh++;", tone="pink")
        C.add_arrow_in(g, 956, cy2 + 96, 956, cy2 + 126, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 730, cy2 + 130, 452, 82, "2. 取队头（直接转移）", subtitle="dp[i] = f(q[hh]) + g(i);", tone="mint")
        C.add_arrow_in(g, 956, cy2 + 214, 956, cy2 + 244, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 730, cy2 + 248, 452, 82, "3. 弹队尾并入队（去劣）", subtitle="f(i) >= f(q[tt]) 则踢掉旧弱者", tone="violet")
    C.add_callout(s, "s4-call", 64, 598, 1152, 54, "记忆口诀：头踢过期的，中取最优的，尾踢比我差的——又老又弱直接请走！", tone="mint", size=18.5)
    save_slide(s, 4, "mq_template")

    # 05 P1776 problem statement
    s = make_slide(5, "02 · 单调队列 DP", "母题一：洛谷 P1776《宝物筛选》多重背包满血版")
    with s.group("s5-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 616, 420, "1", "三种写法复杂度正面对比", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 12, 560, [
            "n 种物品，背包容量 W <= 40,000。",
            "第 i 种物品价值 v，重量 w，数量上限 m。",
            "朴素多重背包：O(n * W * m) 直接 TLE。",
            "二进制拆分：O(n * W * log m) 勉强可过。",
            "单调队列优化：O(n * W) 彻底消除 log m！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        cy2 = card_with_badge(g, 704, 152, 512, 420, "2", "朴素转移方程式", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_formula(s, "s5-f1", r"dp[j] = \max_{0 \le c \le m} \big(\, g[j - c w] + c v \,\big)", 724, cy2 + 28, 472, 90, size=20.0, color=C.TONES["violet"]["text"])
        C.add_rich_text_in(g, 732, cy2 + 144, 456, "痛点：j 只从 j, j-w, j-2w, ... 转移而来！\n不同余数 mod w 的容量之间毫无关系。\n\n把它们按余数 r = j % w 分组，每组就是一条独立的定长滑动窗口！", size=17.5, color=C.TEXT_SUB, leading=1.55)
    C.add_callout(s, "s5-call", 64, 598, 1152, 54, "破局关键：用 g[] 保存上一层 dp[] 的快照，否则正序遍历会混入同一件物品的重复更新！", tone="amber", size=18.0)
    save_slide(s, 5, "p1776_stmt")

    # 06 Residue class grouping visual (w=3)
    s = make_slide(6, "02 · 单调队列 DP", "同余分组图解：按 mod w 把容量拆成 w 条独立滑窗")
    with s.group("s6-vis", bounds=Rect(64, 150, 1152, 430)) as g:
        C.add_card_in(g, 64, 150, 1152, 430, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 168, 860, "例：当前物品重量 w = 3，最大容量 W = 11，按 j % 3 拆成 3 条互不干扰的轨道：", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        lanes = [
            ("r = 0", [0, 3, 6, 9], "sky"),
            ("r = 1", [1, 4, 7, 10], "violet"),
            ("r = 2", [2, 5, 8, 11], "mint"),
        ]
        for li, (lbl, vals, tn) in enumerate(lanes):
            ly = 224 + li * 102
            C.add_chip_in(g, 96, ly + 14, 104, 44, lbl, tone=tn, size=17.0)
            for vi, v in enumerate(vals):
                bx = 248 + vi * 224
                g.rect(bx, ly + 4, 128, 62, rx=10, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.8)
                C.add_rich_text_in(g, bx, ly + 22, 128, f"j = {v}", size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
                if vi < 3:
                    C.add_arrow_in(g, bx + 132, ly + 35, bx + 220, ly + 35, color=C.TONES[tn]["strong"], width=2.4)
                    C.add_chip_in(g, bx + 148, ly + 4, 56, 22, "+3", tone=tn, size=13.5)
        C.add_rich_text_in(g, 96, 526, 1088, "同一轨道内，相邻两格相差恰好一个物品重量 w = 3；最多回看 m 格（即 j - k <= m * w）！", size=17.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s6-call", 64, 598, 1152, 54, "虽然外层写了 r=0..w-1，但所有轨道合起来恰好遍历 j=0..W 各 1 次，总复杂度严格 O(W)！", tone="sky", size=18.0)
    save_slide(s, 6, "p1776_residue")

    # 07 Algebraic separation for P1776
    s = make_slide(7, "02 · 单调队列 DP", "代数拆分：消掉转移式中的 j - k，让比较只依赖自身")
    with s.group("s7-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "令 k = j - c * w", r"dp[j] = \max_{k \equiv j \pmod w,\; j - k \le m w} \left( g[k] + \frac{j - k}{w} v \right)", "sky"),
            ("2", "按余数 r 写成 j = p w + r", r"\frac{j - k}{w} v = \frac{j - r}{w} v - \frac{k - r}{w} v", "violet"),
            ("3", "把与 k 无关项提到外面", r"dp[j] = \underbrace{\frac{j - r}{w} v}_{\text{只与 } j \text{ 有关}} + \max_{k} \underbrace{\left( g[k] - \frac{k - r}{w} v \right)}_{\text{放入单调队列比较!}}", "amber"),
            ("4", "入队前的比较值 val(j)", r"\mathrm{val}(j) = g[j] - \frac{j - r}{w} \cdot v", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 88, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 44, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 27, 270, desc, size=19.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s7-f{idx}", tex, 424, ry + 1, 772, 86, size=18.5, color=C.TONES[tn]["text"])
    C.add_callout(s, "s7-call", 64, 598, 1152, 54, "本质理解：减去 (j - r) / w * v 相当于给所有候选者“统一扣除起步补贴”，公平比大小！", tone="mint", size=18.0)
    save_slide(s, 7, "p1776_derive")

    # 08-10 P1776 code slides
    add_code_slide(
        8, "02 · 单调队列 DP", "P1776 代码实现 (1/3)：读入快照与余数枚举", "p1776_code_1",
        P1776_CODE, "p1776_mq.cpp", 1, 16, [4, 15, 16],
        "数组与快照作用",
        [
            "dp[] 是当前层，g[] 保存上一层完整拷贝。",
            "手写数组队列 q[Maxw + 5] 比 deque 更快。",
            "每枚举一种物品先备份 g[j] = dp[j]。",
        ],
        "为什么要备份 g[]？",
        "因为同一条轨道 j 按升序更新 dp[j]，如果不读 g[] 会导致新值立刻被同一物品拿去二次转移。",
        "用 hh = 1, tt = 0 初始化空队列，判空只需 hh <= tt！", "sky",
    )
    add_code_slide(
        9, "02 · 单调队列 DP", "P1776 代码实现 (2/3)：队头淘汰与状态转移", "p1776_code_2",
        P1776_CODE, "p1776_mq.cpp", 17, 31, [20, 22, 23, 27, 28, 29],
        "窗口顺序陷阱",
        [
            "第 23 行：j - q[hh] > m * w 过期则弹出。",
            "先用旧队头更新 cand，再让 j 入队！",
            "注意物品最多选 m 个，故 j - k <= m * w。",
        ],
        "能否允许 c = 0（不选）？",
        "可以！dp[j] 初始已经等于 g[j]，只有 cand > dp[j] 才覆盖，天然保留不选该物品的选项。",
        "如果要允许“刚好选 0 个”从队头转移，也可以把 j 入队提前到更新之前。", "violet",
    )
    add_code_slide(
        10, "02 · 单调队列 DP", "P1776 代码实现 (3/3)：队尾维护单调性", "p1776_code_3",
        P1776_CODE, "p1776_mq.cpp", 33, 48, [34, 35, 36, 37, 42, 46],
        "队列不变量",
        [
            "lhs 为当前 j 的剥离价值，rhs 为队尾 back。",
            "若 lhs >= rhs，说明 j 又新又强，弹出队尾。",
            "最后 q[++tt] = j 压入当前位置。",
        ],
        "实测输出验证",
        "样例 n=4, W=20 -> 输出 47（已通过 g++-15 -Wall -Wextra -Werror 编译验证）。",
        "总时间复杂度严格 O(n * W)，40000 容量下跑得飞快！", "mint",
    )

    # 11 MQ visual trace: sliding window pop
    s = make_slide(11, "02 · 单调队列 DP", "手推快照：队列里的“又老又弱”是如何被淘汰的？")
    with s.group("s11-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 174, 1080, "假设轨道 w=1, m=2，剥离价值 val = [2, 5, 4, 8]，观察队列演变：", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        steps_q = [
            ("j=0", "val=2", "[0]", "入队 0", "sky"),
            ("j=1", "val=5", "[1]", "5 >= 2，踢掉 0 再入 1", "violet"),
            ("j=2", "val=4", "[1, 2]", "4 < 5，保留队尾入 2", "mint"),
            ("j=3", "val=8", "[3]", "1 过期/全被 8 吊打", "amber"),
        ]
        for i, (jv, vv, qstr, note, tn) in enumerate(steps_q):
            rx = 92 + i * 278
            C.add_card_in(g, rx, 224, 256, 260, tone=tn, radius=14)
            C.add_chip_in(g, rx + 64, 244, 128, 34, jv, tone="white", size=17.0)
            C.add_rich_text_in(g, rx + 16, 296, 224, vv, size=20.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, rx + 16, 342, 224, f"队列: {qstr}", size=18.0, bold=True, color=C.TEXT, align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, rx + 16, 396, 224, note, size=16.0, color=C.TEXT_SUB, align="center", leading=1.4)
            if i < 3:
                C.add_arrow_in(g, rx + 260, 354, rx + 275, 354, color=C.PRIMARY, width=2.4)
        C.add_rich_text_in(g, 92, 514, 1088, "核心不变量：队头 q[hh] 永远是当前合法窗口内 val 最大的下标；每个下标最多进出队列各 1 次。", size=17.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s11-call", 64, 598, 1152, 54, "小技巧：若某题要求 val 最小（如最小费用），只需把弹出条件 lhs >= rhs 改为 lhs <= rhs。", tone="sky", size=18.0)
    save_slide(s, 11, "mq_trace")

    # 12 Transition: When does MQ fail? -> CHT
    s = make_slide(12, "03 · 斜率优化 CHT", "单调队列什么时候失效？遇到交叉项 a_{i} * b_{j}！")
    with s.group("s12-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "单调队列舒适区：可分离", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s12-f1", r"dp[i] = \min_{j} \big( f(j) + g(i) \big)", 92, cy + 16, 504, 80, size=23.0, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 92, cy + 124, 504, "不管 i 变成多少，j1 和 j2 谁更优\n只取决于 f(j1) 和 f(j2) 的大小！\n强者永远是强者。", size=18.0, color=C.TEXT_SUB, align="center", leading=1.5)
        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "出现交叉项：优劣随 i 翻转！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_formula(s, "s12-f2", r"dp[i] = \min_{j} \big( f(j) - \textcolor{#BE2E6B}{k_{i} \cdot X_{j}} + g(i) \big)", 668, cy2 + 16, 524, 80, size=21.5, color=C.TONES["pink"]["text"])
        C.add_rich_text_in(g, 672, cy2 + 124, 516, "随着 i 增大，斜率 k_{i} 也在变！\n原本输给 j2 的 j1，可能在更大的 i\n反而反超成为最优决策。", size=18.0, color=C.TEXT_SUB, align="center", leading=1.5)
    C.add_callout(s, "s12-call", 64, 598, 1152, 54, "破局思路：把每个候选决策 j 画成二维平面上的一个点 (X_{j}, Y_{j})，交给几何直尺去裁决！", tone="violet", size=18.5)
    save_slide(s, 12, "when_mq_fails")

    # 13 Slope optimization geometric intuition (ruler tangent)
    s = make_slide(13, "03 · 斜率优化 CHT", "斜率优化几何直觉：拿斜率为 k 的直尺从下往上顶凸包")
    with s.group("s13-vis", bounds=Rect(64, 150, 1152, 430)) as g:
        C.add_card_in(g, 64, 150, 1152, 430, tone="white", radius=16)
        # Left formula mapping
        C.add_rich_text_in(g, 92, 174, 490, "把转移式改写成初中直线方程：", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_formula(s, "s13-f1", r"\underbrace{Y_{j}}_{y} = \underbrace{k_{i}}_{\text{斜率}} \cdot \underbrace{X_{j}}_{x} + \underbrace{b}_{\text{截距!}}", 88, 218, 492, 86, size=22.0, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, 326, 488, [
            "每个旧决策 j 对应固定点 (X_{j}, Y_{j})。",
            "固定 i 时，斜率 k_{i} 是已知常数。",
            "目标：最小化 dp[i] = 最小化 y 轴截距 b！",
            "平行直尺从下往上推，第一个碰到的点就是最优解！",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=11)
        # Right 2D plane diagram
        ox, oy = 636.0, 492.0
        g.line(ox, oy, 1168, oy, stroke=C.TEXT_MUTED, stroke_width=1.8, marker_end="arrow", marker_size="med")
        g.line(ox, oy, ox, 190, stroke=C.TEXT_MUTED, stroke_width=1.8, marker_end="arrow", marker_size="med")
        C.add_rich_text_in(g, 1148, oy + 8, 30, "X", size=16.0, bold=True, color=C.TEXT_MUTED, latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, ox - 24, 182, 24, "Y", size=16.0, bold=True, color=C.TEXT_MUTED, latin_font=C.F_CODE, leading=1.0)
        # True lower convex hull points (math slopes: 0.14 < 0.41 < 0.71, strictly increasing!)
        hp = [(694, 410), (824, 392), (960, 336), (1096, 240)]
        for i in range(len(hp) - 1):
            g.line(hp[i][0], hp[i][1], hp[i + 1][0], hp[i + 1][1], stroke=C.PRIMARY, stroke_width=2.8)
        # Tangent line touching hp[1] (824, 392) with math slope 0.28 (between 0.14 and 0.41)
        g.line(650, 441, 1120, 309, stroke=C.TONES["mint"]["strong"], stroke_width=2.2, dash="6 4")
        C.add_chip_in(g, 646, 450, 128, 28, "最小截距 b", tone="mint", size=14.0)
        for i, (px, py) in enumerate(hp):
            tn = "mint" if i == 1 else "sky"
            C.add_graph_node_in(g, px, py, 16, str(i + 1), tone=tn, size=15)
        C.add_rich_text_in(g, 796, 434, 230, "相邻边斜率严格递增！", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_chip_in(g, 976, 188, 174, 28, "斜率 k 平行上推", tone="mint", size=14.0)
    C.add_callout(s, "s13-call", 64, 598, 1152, 54, "只有位于「下凸壳」上的点才可能被直尺最先碰到；凹进去的点永远没机会出头！", tone="mint", size=18.5)
    save_slide(s, 13, "cht_geometry")
