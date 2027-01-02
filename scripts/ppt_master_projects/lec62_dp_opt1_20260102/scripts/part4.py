"""Slides 38-49 for Lecture 62 (DP优化I：单调队列、斜率优化与四边形不等式)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part4() -> None:
    # 38 Binary-search + monotonic stack (1D1D online decision monotonicity)
    s = make_slide(38, "08 · 进阶拓展", "同层依赖怎么办？1D1D 决策单调性的“二分队列”直觉")
    with s.group("s38-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 608, 420, "1", "为什么分治法不能直接做同层转移？", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 14, 552, [
            "分治法假设“所有 f[k] 都已经算完了”。",
            "同层 DP：dp[i] 依赖 dp[k] (k < i)，必须按序计算。",
            "解药：用单调队列维护若干“决策统治区间”！",
            "每段 (j, l, r) 表示区间 [l, r] 当前都由 j 统治。",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 156, 494, 424, 40, "核心：队列维护单调的统治区间段", tone="pink", size=16.5)
        cy2 = card_with_badge(g, 696, 152, 520, 420, "2", "三步维护统治区间", tone="sky", accent_top=C.PRIMARY)
        C.add_flow_node_in(g, 728, cy2 + 12, 456, 82, "1. 队头弹出已过期的区间", subtitle="if (q[hh].r < i) hh++;", tone="slate")
        C.add_arrow_in(g, 956, cy2 + 96, 956, cy2 + 126, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 728, cy2 + 130, 456, 82, "2. 队头 j 算出 dp[i]", subtitle="dp[i] = val(q[hh].j, i)", tone="mint")
        C.add_arrow_in(g, 956, cy2 + 214, 956, cy2 + 244, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 728, cy2 + 248, 456, 82, "3. 队尾比较 + 二分找反超点", subtitle="把 i 的新统治区间接在末尾", tone="violet")
    C.add_callout(s, "s38-call", 64, 598, 1152, 54, "二分队列时间复杂度严格 O(n log n)，能轻松处理含根号、幂函数等非直线代价的同层 DP！", tone="sky", size=18.0)
    save_slide(s, 38, "monotone_queue_1d1d")

    # 39 Visual of dominance intervals
    s = make_slide(39, "08 · 进阶拓展", "统治区间图解：新决策 i 如何从右往左覆盖旧决策？")
    with s.group("s39-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 96, 178, 1080, "插入新决策 i 前后的数轴 [1..n] 划分：", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        # Before
        C.add_chip_in(g, 96, 232, 112, 34, "插入前", tone="slate", size=16.0)
        g.rect(236, 224, 240, 52, rx=9, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["strong"], stroke_width=1.8)
        C.add_rich_text_in(g, 236, 241, 240, "j1 统治 [1..4]", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        g.rect(484, 224, 280, 52, rx=9, fill=C.TONES["violet"]["fill"], stroke=C.TONES["violet"]["strong"], stroke_width=1.8)
        C.add_rich_text_in(g, 484, 241, 280, "j2 统治 [5..9]", size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        g.rect(772, 224, 380, 52, rx=9, fill=C.TONES["pink"]["fill"], stroke=C.TONES["pink"]["strong"], stroke_width=1.8)
        C.add_rich_text_in(g, 772, 241, 380, "j3 统治 [10..n] (队尾被击败)", size=16.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        # Down arrow
        C.add_arrow_in(g, 640, 290, 640, 336, color=C.TONES["mint"]["strong"], width=3.0)
        C.add_chip_in(g, 660, 298, 220, 28, "i 击败 j3，在 x=7 反超 j2", tone="mint", size=14.0)
        # After
        C.add_chip_in(g, 96, 358, 112, 34, "插入后", tone="mint", size=16.0)
        g.rect(236, 350, 240, 52, rx=9, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["strong"], stroke_width=1.8)
        C.add_rich_text_in(g, 236, 367, 240, "j1 统治 [1..4]", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        g.rect(484, 350, 140, 52, rx=9, fill=C.TONES["violet"]["fill"], stroke=C.TONES["violet"]["strong"], stroke_width=1.8)
        C.add_rich_text_in(g, 484, 367, 140, "j2 [5..6]", size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        g.rect(632, 350, 520, 52, rx=9, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["strong"], stroke_width=2.2)
        C.add_rich_text_in(g, 632, 367, 520, "新决策 i 统治 [7..n]", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 96, 456, 1080, "关键性质：如果 i 在 j3 的左端点就已经更优，直接把 j3 整段弹出；\n否则在队尾区间内二分找到第一个 i 比旧决策更优的位置 x！", size=18.0, color=C.TEXT_SUB, align="center", leading=1.5)
    C.add_callout(s, "s39-call", 64, 598, 1152, 54, "每段决策一旦被后来者彻底覆盖就会永久弹出，总二分次数不超过 n 次！", tone="mint", size=18.0)
    save_slide(s, 39, "dominance_intervals")

    # 40 Case study: Special Squad (P3628) quick formula
    s = make_slide(40, "08 · 进阶拓展", "快速演练：洛谷 P3628《特别行动队》斜率化简")
    with s.group("s40-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "二次收益转移式", r"dp[i] = \max_{j < i}\Big(dp[j] + a(s_{i} - s_{j})^2 + b(s_{i} - s_{j}) + c\Big)", "sky"),
            ("2", "展开并分离 i 与 j", r"= a s_{i}^2 + b s_{i} + c + \max_{j < i}\Big(\underbrace{dp[j] + a s_{j}^2 - b s_{j}}_{Y_{j}} - \underbrace{2 a s_{i}}_{k_{i}} \cdot \underbrace{s_{j}}_{X_{j}}\Big)", "violet"),
            ("3", "注意 a < 0 的符号!", r"a < 0 \implies k_{i} = 2 a s_{i} \text{ 严格递减!}", "amber"),
            ("4", "维护上凸壳即 O(n)", r"\text{slope}(A, B) \le \text{slope}(B, C) \implies \text{弹出 } B", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 88, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 44, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 27, 240, desc, size=19.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s40-f{idx}", tex, 396, ry + 4, 800, 80, size=18.5, color=C.TONES[tn]["text"])
    C.add_callout(s, "s40-call", 64, 598, 1152, 54, "看到任何二次函数代价 (s_{i} - s_{j})^2，立刻条件反射套「P3195 平方展开模板」！", tone="sky", size=18.0)
    save_slide(s, 40, "p3628_practice")

    # 41 Complexity comparison chart
    s = make_slide(41, "09 · 性能全景", "n = 50,000 时的真实运算量级震撼对比")
    with s.group("s41-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        bars = [
            ("朴素转移 O(n^2)", "2.5 x 10^{9}  (TLE 25s+)", 840, "pink"),
            ("凸壳二分 O(n log n)", "8.0 x 10^{5}  (~0.03s)", 340, "violet"),
            ("分治决策 O(n log n)", "8.0 x 10^{5}  (~0.04s)", 340, "amber"),
            ("单调队列/CHT O(n)", "5.0 x 10^{4}  (~0.002s)", 140, "mint"),
        ]
        for i, (lbl, txt, bw, tn) in enumerate(bars):
            by = 198 + i * 86
            C.add_rich_text_in(g, 96, by + 12, 230, lbl, size=17.5, bold=True, color=C.TEXT, leading=1.0)
            g.rect(340, by, bw, 46, rx=10, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.8)
            C.add_rich_text_in(g, 356, by + 13, max(bw - 32, 260), txt, size=16.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
        C.add_rich_text_in(g, 96, 534, 1080, "注：条形长度按对数视觉缩放，真实 O(n^2) 与 O(n) 之间相差整整 50,000 倍！", size=16.5, color=C.TEXT_MUTED, align="center", leading=1.0)
    C.add_callout(s, "s41-call", 64, 598, 1152, 54, "DP 优化是省选与 ICPC 区域赛银/金奖之间最硬核的分水岭之一。", tone="mint", size=18.5)
    save_slide(s, 41, "perf_chart")

    # 42 Debug strategy: verify optimization against brute force
    s = make_slide(42, "09 · 实战心法", "考场不翻车铁律：先写 O(n^2) 暴力，再对拍优化版！")
    with s.group("s42-flow", bounds=Rect(64, 152, 1152, 422)) as g:
        steps = [
            ("1", "写出暴力 DP", "n=20 时绝对正确的\n基准程序 brute.cpp", "slate"),
            ("2", "打印 opt[i]", "观察决策点是否单调\n以及 X_{j} 是否有重", "sky"),
            ("3", "替换优化引擎", "套用 MQ / CHT / 分治\n保留相同边界初始化", "violet"),
            ("4", "千组随机对拍", "重点测 C_{t}=0 重复值、\n大数值溢出与负数", "mint"),
        ]
        for i, (num, head, desc, tn) in enumerate(steps):
            cx = 64 + i * 294
            C.add_card_in(g, cx, 198, 270, 316, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 135, 258, 24, num, tone=tn, size=19)
            C.add_rich_text_in(g, cx + 18, 306, 234, head, size=21.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 22, 356, 226, desc, size=17.5, color=C.TEXT_SUB, align="center", leading=1.45)
            if i < 3:
                C.add_arrow_in(g, cx + 274, 356, cx + 290, 356, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s42-call", 64, 598, 1152, 54, "优化代码只花 5 分钟，但省下 1 小时肉眼查 WA 的时间——对拍永远是第一生产力！", tone="amber", size=18.0)
    save_slide(s, 42, "debug_workflow")

    # 43 Pitfalls 1/2
    s = make_slide(43, "10 · 易错避坑", "DP 优化四大坑 (1/2)：斜率精度与队头双元素")
    with s.group("s43-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "1", "斜率优化直接用 double 除法导致 WA / NaN",
            [
                ("触发原因", "Y 值达 10^{18}，\n或存在 X_{2} == X_{1}", "slate"),
                ("错误写法", "(y2 - y1) / (x2 - x1)\n<= (double)k", "pink"),
                ("正确写法", "(i128)(y2 - y1)\n<= (i128)k * (x2 - x1)", "mint"),
                ("自检口诀", "整数交叉相乘，\n大数必挂 __int128", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "2", "凸壳弹出循环误写 hh <= tt 越界读取",
            [
                ("触发原因", "弹队头/尾需要相邻\n两个点同时存在", "slate"),
                ("错误写法", "while (hh <= tt &&\n  popFront(hh, hh+1))", "pink"),
                ("正确写法", "while (hh < tt &&\n  popFront(hh, hh+1))", "mint"),
                ("自检口诀", "两点比较必写 <，\n单点淘汰才写 <=", "amber"),
            ],
        )
    C.add_callout(s, "s43-call", 64, 598, 1152, 54, "斜率优化里 80% 的莫名 WA 都藏在浮点精度、dx=0 和 hh < tt 这三处！", tone="pink", size=18.5)
    save_slide(s, 43, "pitfalls_1")

    # 44 Pitfalls 2/2
    s = make_slide(44, "10 · 易错避坑", "DP 优化四大坑 (2/2)：多重背包快照与虚拟原点")
    with s.group("s44-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "3", "单调队列多重背包忘记备份上一层 g[]",
            [
                ("触发原因", "正序更新 dp[j] 会\n污染同层后续状态", "slate"),
                ("错误写法", "直接从 dp[k] 读取\n再写回 dp[j]", "pink"),
                ("正确写法", "每件物品前备份 g[]\n队列只读取 g[k]", "mint"),
                ("自检口诀", "读写分离保层净，\n先备 g 再跑余数", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "4", "斜率优化漏压入初始决策点 0",
            [
                ("触发原因", "忘记前 i 项自成\n一段需从 0 转移", "slate"),
                ("错误写法", "hh = 1; tt = 0;\n(队列初始为空)", "pink"),
                ("正确写法", "hh = 1; tt = 1;\nq[1] = 0;", "mint"),
                ("自检口诀", "凸壳起点必放 0，\n防首项无处转移", "amber"),
            ],
        )
    C.add_callout(s, "s44-call", 64, 598, 1152, 54, "写完立刻核查 4 个关键字：g[] 快照、q[1]=0、hh < tt、__int128！", tone="amber", size=18.5)
    save_slide(s, 44, "pitfalls_2")

    # 45 Edge case: X_{j} duplicate coordinates
    s = make_slide(45, "10 · 易错避坑", "隐藏 Boss：斜率优化遇到 X_{j} 相等（dx == 0）怎么办？")
    with s.group("s45-main", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "什么时候会出现 dx == 0？", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 12, 504, [
            "题目允许权重/长度 C_{i} = 0（前缀和不变）！",
            "此时新点 j2 与旧点 j1 拥有相同的 X 坐标。",
            "如果直接用 y1 * x2 >= y2 * x1，",
            "会产生 0 >= 0 误判或斜率无穷大！",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 494, 392, 40, "先判 x1 == x2 再做交叉相乘", tone="pink", size=16.5)
        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "标准 2 行特判（下凸壳求 min）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 18, 516, "垂直连线 x1 == x2 时，只需比谁的 Y 更低：\n\nif (x2 == x1) return y2 <= y1 ? +INF : -INF;", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.55)
        C.add_bullets_in(g, 672, cy2 + 140, 516, [
            "若新点 Y 更小（在正下方）：直接弹出旧点！",
            "若新点 Y 更大（在正上方）：直接忽略新点！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s45-call", 64, 598, 1152, 54, "记牢：交叉相乘 y1*x2 >= y2*x1 仅在 x1 > 0 且 x2 > 0 时严格等价于斜率比较！", tone="amber", size=18.0)
    save_slide(s, 45, "cht_dx_zero")

    # 46 Quick decision flowchart
    s = make_slide(46, "11 · 知识总复盘", "考场 10 秒决策树：拿到一道慢 DP 该用哪一招？")
    with s.group("s46-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_flow_node_in(g, 92, 294, 244, 88, "有交叉项 a_{i}*b_{j}?", subtitle="能否拆成直线方程", tone="sky")
        # Yes -> CHT
        C.add_arrow_in(g, 338, 316, 464, 232, color=C.TONES["violet"]["strong"], width=2.4)
        C.add_chip_in(g, 342, 210, 56, 26, "是", tone="violet", size=14.0)
        C.add_flow_node_in(g, 470, 184, 320, 88, "X_{j} 是否单调?", subtitle="单调->队列/二分", tone="violet")
        C.add_arrow_in(g, 792, 228, 868, 228, color=C.TONES["amber"]["strong"], width=2.4)
        C.add_flow_node_in(g, 874, 184, 306, 88, "否 -> 李超线段树", subtitle="第 64 讲零死角通杀", tone="amber")
        # No -> MQ / Quad
        C.add_arrow_in(g, 338, 358, 464, 444, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_chip_in(g, 342, 434, 56, 26, "否", tone="mint", size=14.0)
        C.add_flow_node_in(g, 470, 400, 320, 88, "是定长滑动窗口?", subtitle="是 -> 单调队列 O(n)", tone="mint")
        C.add_arrow_in(g, 792, 444, 868, 444, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 874, 400, 306, 88, "否 -> 测决策单调性", subtitle="四边形不等式 / 分治 DP", tone="sky")
    C.add_callout(s, "s46-call", 64, 598, 1152, 54, "这一张决策树覆盖了 95% 的竞赛一维/区间 DP 加速问题！", tone="mint", size=18.5)
    save_slide(s, 46, "decision_tree")

    # 47 Summary table
    s = make_slide(47, "11 · 知识总复盘", "DP 优化 I 核心公式速查表")
    headers = ["算法", "核心不变量 / 公式", "单次维护", "典型母题"]
    rows_t = [
        ["单调队列 DP", "val(j) = g[j] - (j-r)/w * v", "均摊 O(1)", "P1776 多重背包"],
        ["斜率优化 CHT", "Y_{j} = k_{i} * X_{j} + b (下凸壳)", "O(1) / O(log n)", "P3195 玩具装箱"],
        ["四边形不等式", "opt[l][r-1] <= opt[l][r] <= opt[l+1][r]", "均摊 O(1)", "P1880 石子合并"],
        ["分治决策单调性", "solve(l, mid-1, optL, pos)", "每层 O(n log n)", "分段平方和 DP"],
    ]
    with s.group("s47-tbl", bounds=Rect(64, 162, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 162, 1152, 344, headers, rows_t, [230, 440, 210, 272],
                       header_size=18.5, cell_size=17.0, aligns=["center", "center", "center", "center"],
                       col_code={1, 2}, row_tones=["sky", "violet", "mint", "amber"])
    C.add_callout(s, "s47-call", 64, 598, 1152, 54, "本讲所有 4 份代码均已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 严格验证。", tone="sky", size=18.0)
    save_slide(s, 47, "summary_table")

    # 48 Practice roadmap
    s = make_slide(48, "12 · 课后训练", "阶梯刷题路线：把三大优化真正练成肌肉记忆")
    with s.group("s48-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "必做基础题（1:1 对应本讲）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 12, 504, [
            "洛谷 P1776《宝物筛选》（单调队列多重背包）。",
            "洛谷 P3195《玩具装箱》（斜率优化 + __int128）。",
            "洛谷 P3628《特别行动队》（上凸壳练习）。",
            "洛谷 P1880《石子合并》（四边形不等式验证）。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 128, 492, 432, 42, "建议每题先写暴力再对拍 AC", tone="sky", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "省选进阶挑战", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 12, 516, [
            "CF 868F《Yet Another Minimization Problem》\n（分治决策单调性 + 双指针维护区间代价）。",
            "洛谷 P4767《邮局》（加强版四边形不等式）。",
            "洛谷 P4655《Building Bridges》（衔接第 64 讲李超树）。",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 728, 492, 404, 42, "冲击 CF 2200–2500 的必修关", tone="violet", size=16.5)
    C.add_callout(s, "s48-call", 64, 598, 1152, 54, "只要独立写通 P1776、P3195 与 CF 868F 这三题，DP 优化 I 就彻底过关！", tone="mint", size=18.0)
    save_slide(s, 48, "homework")

    # 49 Next lecture preview
    s = make_slide(49, "12 · 下讲预告", "下一讲：第 63 讲《二分图最大匹配、KM 与欧拉回路》")
    with s.group("s49-main", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 396, tone="white", radius=18, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 112, 206, 1056, "从优化转移式，回到经典的图论匹配与一笔画世界：", size=22.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        cards = [
            ("1", "匈牙利算法", "增广交错路翻转 +1\nKonig 定理与最小路径覆盖", "sky"),
            ("2", "KM 最大权匹配", "O(n^3) BFS 迭代版\n顶标松弛与相等子图", "violet"),
            ("3", "Hierholzer 欧拉路", "一笔画度数判据\n当前弧优化防卡常", "mint"),
        ]
        for i, (num, head, sub, tn) in enumerate(cards):
            cx = 104 + i * 364
            C.add_card_in(g, cx, 274, 340, 232, tone=tn, radius=16)
            C.add_graph_node_in(g, cx + 170, 330, 22, num, tone="white", size=18)
            C.add_rich_text_in(g, cx + 20, 372, 300, head, size=21.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 20, 418, 300, sub, size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)
    C.add_callout(s, "s49-call", 64, 598, 1152, 54, "我们下一讲继续用大量图解，把二分图匹配、KM 和欧拉回路一次彻底讲透！", tone="violet", size=18.5)
    save_slide(s, 49, "next_lecture")
