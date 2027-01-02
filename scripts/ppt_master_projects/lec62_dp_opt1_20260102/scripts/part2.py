"""Slides 14-25 for Lecture 62 (DP优化I：单调队列、斜率优化与四边形不等式)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P3195_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part2() -> None:
    # 14 Upper point elimination diagram (A, B, C)
    s = make_slide(14, "03 · 斜率优化 CHT", "删点条件图解：为什么凹点 B 必须立刻从凸壳踢掉？")
    with s.group("s14-vis", bounds=Rect(64, 152, 1152, 424)) as g:
        cy1 = card_with_badge(g, 64, 152, 560, 420, "1", "凹形（必须删 B）：slope(A,B) >= slope(B,C)", tone="pink", accent_top=C.TONES["pink"]["strong"])
        # Triangle A, B(high), C
        ax, ay = 144, 420
        bx, by = 334, 282
        cx, cy_p = 524, 344
        g.line(ax, ay, bx, by, stroke=C.TONES["pink"]["strong"], stroke_width=2.4)
        g.line(bx, by, cx, cy_p, stroke=C.TONES["pink"]["strong"], stroke_width=2.4)
        g.line(ax, ay, cx, cy_p, stroke=C.TONES["mint"]["strong"], stroke_width=2.4, dash="6 4")
        C.add_graph_node_in(g, ax, ay, 18, "A", tone="sky", size=16)
        C.add_graph_node_in(g, bx, by, 18, "B", tone="pink", size=16)
        C.add_graph_node_in(g, cx, cy_p, 18, "C", tone="sky", size=16)
        C.add_chip_in(g, 260, 444, 152, 30, "B 被压在 AC 上方!", tone="pink", size=14.5)
        C.add_rich_text_in(g, 92, 492, 504, "不管直尺斜率是多少，它一定会先碰到 A 或 C，\n绝不可能先碰到 B——直接弹出队尾 B！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.42)

        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "下凸（保留 B）：slope(A,B) < slope(B,C)", tone="mint", accent_top=C.TONES["mint"]["strong"])
        ax2, ay2 = 724, 408
        bx2, by2 = 918, 392
        cx2, cy2_p = 1112, 278
        g.line(ax2, ay2, bx2, by2, stroke=C.TONES["mint"]["strong"], stroke_width=2.6)
        g.line(bx2, by2, cx2, cy2_p, stroke=C.TONES["mint"]["strong"], stroke_width=2.6)
        C.add_graph_node_in(g, ax2, ay2, 18, "A", tone="sky", size=16)
        C.add_graph_node_in(g, bx2, by2, 18, "B", tone="mint", size=16)
        C.add_graph_node_in(g, cx2, cy2_p, 18, "C", tone="sky", size=16)
        C.add_chip_in(g, 838, 444, 160, 30, "B 突出在 AC 下方", tone="mint", size=14.5)
        C.add_rich_text_in(g, 672, 492, 516, "当斜率 k 落在 (slope(AB), slope(BC)) 之间时，\n直尺最先命中的恰恰就是 B！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.42)
    C.add_callout(s, "s14-call", 64, 598, 1152, 54, "写代码千万别用除法算斜率！统一交叉相乘：(yB - yA) * (xC - xB) >= (yC - yB) * (xB - xA)！", tone="amber", size=18.0)
    save_slide(s, 14, "cht_pop_back")

    # 15 Pop front vs binary search
    s = make_slide(15, "03 · 斜率优化 CHT", "查最优点的两种情况：单调队列 vs 凸壳二分")
    with s.group("s15-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "斜率 k_{i} 单调递增（如 P3195）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 92, cy + 12, 504, [
            "若 slope(q[hh], q[hh+1]) <= k_{i}：",
            "以后 k 只会更大，q[hh] 永远落后于 q[hh+1]。",
            "直接 hh++ 永久弹出队头！",
            "总复杂度：严格 O(n)。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 168, 494, 352, 42, "单调队列版  ·  均摊 O(1)", tone="mint", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "横坐标 X_{j} 单调，但斜率 k_{i} 不单调", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 12, 516, [
            "队头不能永久删除（未来 k 可能变小）。",
            "但下凸壳斜率本身依然严格递增！",
            "直接在队列数组上二分首个 slope > k_{i} 的边。",
            "总复杂度：O(n log n)。",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 754, 494, 352, 42, "凸壳二分版  ·  每次 O(log n)", tone="violet", size=16.5)
    C.add_callout(s, "s15-call", 64, 598, 1152, 54, "如果连横坐标 X_{j} 都不单调怎么办？第 64 讲《李超线段树》一招通杀！", tone="sky", size=18.5)
    save_slide(s, 15, "cht_front_vs_bs")

    # 16 P3195 statement
    s = make_slide(16, "04 · 母题二 P3195", "洛谷 P3195《玩具装箱》：斜率优化第一神题")
    with s.group("s16-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 620, 420, "1", "题目定义与数据范围", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s16-f1", r"\mathrm{cost}(j+1, i) = \left(i - j - 1 + \sum_{t=j+1}^{i} C_{t} - L\right)^2", 88, cy + 12, 572, 92, size=19.0, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 122, 564, [
            "n <= 50,000 个玩具按顺序分组装箱，求最小总费用。",
            "朴素 DP：dp[i] = min(dp[j] + cost(j+1, i))，O(n^2) 超时。",
            "数值可达 10^{18}，交叉相乘必用 __int128！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        cy2 = card_with_badge(g, 708, 152, 508, 420, "2", "化繁为简的换元魔法", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s16-f2", r"\mathrm{pre}[i] = \sum_{t=1}^{i}(C_{t} + 1),\quad C = L + 1", 728, cy2 + 22, 468, 86, size=19.5, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 732, cy2 + 128, 460, "把“+1”直接塞进前缀和 pre[i] 里！\n于是一整段费用瞬间瘦身成：\n\ncost(j+1, i) = (pre[i] - pre[j] - C)^2", size=18.0, color=C.TEXT, leading=1.55)
    C.add_callout(s, "s16-call", 64, 598, 1152, 54, "好习惯：写斜率优化前先做干净换元，少一个括号就少一半推导错误！", tone="mint", size=18.5)
    save_slide(s, 16, "p3195_stmt")

    # 17 P3195 4-step algebraic derivation
    s = make_slide(17, "04 · 母题二 P3195", "四步展开：一眼看穿 X_{j}、Y_{j} 与斜率 k_{i}")
    with s.group("s17-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "令 a = pre[i] - C", r"dp[i] = \min_{j < i}\Big(dp[j] + \big(a - \mathrm{pre}[j]\big)^2\Big)", "sky"),
            ("2", "平方展开拆出交叉项", r"= a^2 + \min_{j < i}\Big(\underbrace{dp[j] + \mathrm{pre}[j]^2}_{Y_{j}} - \underbrace{2a}_{k_{i}} \cdot \underbrace{\mathrm{pre}[j]}_{X_{j}}\Big)", "violet"),
            ("3", "整理为直线 y = kx + b", r"Y_{j} = 2a \cdot X_{j} + \big(dp[i] - a^2\big)", "amber"),
            ("4", "单调性双重确认", r"X_{j} = \mathrm{pre}[j] \uparrow \quad\text{且}\quad k_{i} = 2(\mathrm{pre}[i] - C) \uparrow", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 88, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 44, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 27, 260, desc, size=19.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s17-f{idx}", tex, 416, ry + 4, 780, 80, size=19.5, color=C.TONES[tn]["text"])
    C.add_callout(s, "s17-call", 64, 598, 1152, 54, "因为 C_{t} >= 1，pre[i] 严格递增 -> X_{j} 和 k_{i} 同时递增，直接上 O(n) 单调队列维护下凸壳！", tone="mint", size=18.0)
    save_slide(s, 17, "p3195_derive")

    # 18 __int128 cross-multiplication anti-overflow
    s = make_slide(18, "04 · 母题二 P3195", "避坑神技：交叉相乘 + __int128 彻底告别精度炸裂")
    with s.group("s18-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "为什么严禁写 double 除法？", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 12, 504, [
            "double 只有 53 位有效尾数（约 15 位十进制）。",
            "Y_{j} = dp[j] + pre[j]^2 可达 10^{18}，",
            "相减再相除时末位精度直接丢失。",
            "更危险：x2 == x1 时除法直接产生 NaN / inf！",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 494, 392, 40, "绝对禁止在凸壳判据中写除法", tone="pink", size=16.5)
        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "零误差终极写法（__int128）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s18-f1", r"\frac{y_1}{x_1} \ge \frac{y_2}{x_2} \iff y_1 \cdot x_2 \ge y_2 \cdot x_1", 672, cy2 + 12, 516, 80, size=22.0, color=C.TONES["mint"]["text"])
        C.add_bullets_in(g, 672, cy2 + 112, 516, [
            "前提：分母 x1, x2 > 0（保证移项不变号！）。",
            "用 __int128 容纳 10^{18} * 10^{9} = 10^{27}。",
            "100% 整数精确比较，零浮点误差、零除零。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s18-call", 64, 598, 1152, 54, "若某题允许横坐标相等（x1 == 0），需单独判 y1 >= 0 并直接保留纵坐标更小的那个点！", tone="amber", size=18.0)
    save_slide(s, 18, "cht_overflow")

    # 19-21 P3195 code slides
    add_dual_code_slide(
        19, "04 · 母题二 P3195", "P3195 代码实现 (1/3)：坐标函数与防溢出判据", "p3195_code_1",
        P3195_CODE, "p3195.cpp", 1, 15, [5, 8, 12],
        16, 29, [18, 20, 21, 29],
        "把 getX / getY / popFront / popBack 拆成纯函数，代码清晰度瞬间提升十倍且极难写错！", "sky",
    )
    add_code_slide(
        20, "04 · 母题二 P3195", "P3195 代码实现 (2/3)：预处理与初始决策点 0", "p3195_code_2",
        P3195_CODE, "p3195.cpp", 31, 46, [37, 42, 44, 45],
        "初始化易错点",
        [
            "C = L + 1 与 pre[i] = pre[i-1] + x + 1 配套。",
            "必须先把虚拟原点 0 压入队列：q[1] = 0！",
            "hh = 1, tt = 1 表示队列含 1 个元素（非空）。",
        ],
        "为什么不能漏掉 q[1] = 0？",
        "因为 0 代表“前 i 个玩具全部放进第 1 个箱子”的合法转移，漏掉它 dp[i] 就会无决策可取！",
        "注意 pre[0] = 0, dp[0] = 0，因此点 0 对应原点 (0, 0)。", "violet",
    )
    add_code_slide(
        21, "04 · 母题二 P3195", "P3195 代码实现 (3/3)：主循环 O(n) 转移", "p3195_code_3",
        P3195_CODE, "p3195.cpp", 47, 61, [50, 51, 53, 55, 57, 58],
        "主循环三步曲",
        [
            "1. popFront 淘汰斜率过缓的过期队头。",
            "2. 用最优队头 j = q[hh] 直接 O(1) 算出 dp[i]。",
            "3. popBack 踢掉凹点后把 i 压入队尾。",
        ],
        "实测验证",
        "样例 n=5, L=4, C=[3,4,2,1,4] -> 输出 1（与题目标准样例完全一致！）。",
        "注意 while 条件是 hh < tt（不是 hh <= tt），因为需要同时取出相邻两个点！", "mint",
    )

    # 22 P3195 trace on sample
    s = make_slide(22, "04 · 母题二 P3195", "样例手推：n=5, L=4, C=[3,4,2,1,4] 逐步入壳")
    headers = ["i", "pre[i]", "k = 2*(pre[i]-5)", "队头选择 j", "dp[i]", "入壳后队列 q"]
    rows_t = [
        ["0", "0", "-", "-", "0", "[0]"],
        ["1", "4", "-2", "j = 0", "(4-0-5)^2 = 1", "[0, 1]"],
        ["2", "9", "8", "j = 1", "1+(9-4-5)^2 = 1", "[1, 2]"],
        ["3", "12", "14", "j = 1", "1+(12-4-5)^2 = 10", "[1, 2, 3]"],
        ["4", "14", "18", "j = 2", "1+(14-9-5)^2 = 1", "[2, 4]"],
        ["5", "19", "28", "j = 4", "1+(19-14-5)^2 = 1", "[4, 5]"],
    ]
    with s.group("s22-tbl", bounds=Rect(64, 158, 1152, 374)) as _gt:
        C.add_table_in(_gt, 64, 158, 1152, 374, headers, rows_t, [90, 120, 220, 170, 290, 262],
                       header_size=18.0, cell_size=17.0, aligns=["center", "center", "center", "center", "center", "center"],
                       col_code={0, 1, 2, 4, 5}, row_tones=[None, None, None, None, "sky", "mint"])
    C.add_callout(s, "s22-call", 64, 598, 1152, 54, "最终答案 dp[5] = 1：分组为 [1]、[2]、[3, 4]、[5]，仅第 1 组差 1 罚分 1^2 = 1！", tone="mint", size=18.0)
    save_slide(s, 22, "p3195_trace")

    # 23 CHT checklist
    s = make_slide(23, "04 · 母题二 P3195", "写斜率优化的 4 步肌肉记忆（考场零失误清单）")
    items = [
        ("1", "化简展开", "把 dp[i] 写成 Y_{j} - k_{i} * X_{j} + const，标出 X_{j}, Y_{j}, k_{i}。", "sky"),
        ("2", "判定凸性", "求 min 维护下凸壳（slope 递增）；求 max 维护上凸壳（slope 递减）。", "violet"),
        ("3", "选维护法", "X_{j}, k_{i} 全单调用队列；仅 X_{j} 单调用二分；都不单调用李超树。", "amber"),
        ("4", "锁死精度", "交叉相乘替代除法，确认 dx 符号，必要时上 __int128。", "mint"),
    ]
    with s.group("s23-list", bounds=Rect(64, 154, 1152, 418)) as g:
        for i, (num, head, desc, tn) in enumerate(items):
            ry = 158 + i * 102
            C.add_card_in(g, 64, ry, 1152, 86, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 114, ry + 43, 19, num, tone=tn, size=17)
            C.add_rich_text_in(g, 154, ry + 26, 200, head, size=21.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 376, ry + 27, 810, desc, size=19.0, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s23-call", 64, 598, 1152, 54, "只要这 4 步核对清楚，斜率优化就是赛场送分题！", tone="mint", size=18.5)
    save_slide(s, 23, "cht_checklist")

    # 24 CHT variants comparison
    s = make_slide(24, "04 · 母题二 P3195", "横向对比：求最小值 vs 求最大值的符号镜像")
    headers = ["目标", "凸壳形状", "队尾删除条件 (A, B, C)", "队头弹出条件 (k 递增时)"]
    rows_t = [
        ["求 min (dp[i])", "下凸壳（斜率递增）", "slope(A,B) >= slope(B,C)", "slope(hh, hh+1) <= k_{i}"],
        ["求 max (dp[i])", "上凸壳（斜率递减）", "slope(A,B) <= slope(B,C)", "slope(hh, hh+1) >= k_{i}"],
    ]
    with s.group("s24-tbl", bounds=Rect(64, 168, 1152, 224)) as _gt:
        C.add_table_in(_gt, 64, 168, 1152, 224, headers, rows_t, [200, 250, 350, 352],
                       header_size=19.0, cell_size=18.0, aligns=["center", "center", "center", "center"],
                       col_code={2, 3}, row_tones=["sky", "violet"])
    with s.group("s24-tip", bounds=Rect(64, 424, 1152, 148)) as g:
        C.add_card_in(g, 64, 424, 1152, 148, tone="amber", radius=16)
        C.add_rich_text_in(g, 96, 448, 1088, "最稳偷懒技巧：如果题目要求 max，直接把目标函数取负转成 min！", size=20.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 96, 496, 1088, "一辈子只需要熟记「求 min + 下凸壳」一套符号，再也不怕考场把 >= 和 <= 写反！", size=18.0, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s24-call", 64, 598, 1152, 54, "统一模板是降低赛场 Bug 率的第一准则。", tone="amber", size=18.5)
    save_slide(s, 24, "cht_min_vs_max")

    # 25 Transition to Quadrangle Inequality
    s = make_slide(25, "05 · 四边形不等式", "第三驾马车：决策单调性与四边形不等式直觉")
    with s.group("s25-main", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 144, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_formula(s, "s25-f1", r"a \le b \le c \le d \implies \underbrace{w(a, d) + w(b, c)}_{\text{包含（外大内小）}} \;\ge\; \underbrace{w(a, c) + w(b, d)}_{\text{交叉（半重叠）}}", 100, 178, 1080, 92, size=22.0, color=C.TEXT)
        cy = card_with_badge(g, 64, 320, 560, 254, "1", "记忆口诀：交叉小于包含", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, cy + 12, 504, "这是求 min 时的四边形不等式：\n区间交错重叠的总代价，\n不超过完全嵌套包含的总代价！", size=18.0, color=C.TEXT_SUB, align="center", leading=1.5)
        cy2 = card_with_badge(g, 644, 320, 572, 254, "2", "它带来的黄金推论", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 12, 516, "一旦代价 w 满足四边形不等式，\n最优分割点 opt[l][r] 必定被夹在：\nopt[l][r - 1] <= opt[l][r] <= opt[l + 1][r]！", size=18.0, color=C.TEXT_SUB, align="center", leading=1.5)
    C.add_callout(s, "s25-call", 64, 598, 1152, 54, "下一页我们直接画“包含 vs 交叉”区间对比图，一眼彻底看穿这个不等式！", tone="mint", size=18.5)
    save_slide(s, 25, "quad_intro")
