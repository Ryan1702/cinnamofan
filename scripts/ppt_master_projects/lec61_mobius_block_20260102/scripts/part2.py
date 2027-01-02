"""Slides 13-24 for Lecture 61 (莫比乌斯反演与整除分块)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part2() -> None:
    # 13 2D floor-division blocking visual (n=12, m=18)
    s = make_slide(13, "03 · 二维整除分块", "二维整除分块：两条数轴阶梯取交集")
    with s.group("s13-vis", bounds=Rect(64, 150, 1152, 430)) as g:
        C.add_card_in(g, 64, 150, 1152, 430, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 168, 720, "例：n = 12, m = 18，区间 [1, 12] 上的两套分块对齐", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        x0, uw = 176.0, 82.0
        # Number labels 1..12
        for i in range(1, 13):
            C.add_rich_text_in(g, x0 + (i - 1) * uw, 212, uw, str(i), size=15.0, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
        # Row 1: n=12 blocks
        C.add_rich_text_in(g, 88, 250, 84, "n = 12", size=16.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        b_n = [(1, 1, "12"), (2, 2, "6"), (3, 3, "4"), (4, 4, "3"), (5, 6, "2"), (7, 12, "1")]
        for l_i, r_i, lbl in b_n:
            bx = x0 + (l_i - 1) * uw + 2
            bw = (r_i - l_i + 1) * uw - 4
            g.rect(bx, 240, bw, 46, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["strong"], stroke_width=1.8, rx=8)
            tx = bx + (bw * 0.04 if (l_i, r_i) == (7, 12) else 0)
            tw = bw * 0.42 if (l_i, r_i) == (7, 12) else bw
            C.add_rich_text_in(g, tx, 253, tw, lbl, size=16.5, bold=True, color=C.TONES["sky"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        # Row 2: m=18 blocks
        C.add_rich_text_in(g, 88, 326, 84, "m = 18", size=16.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        b_m = [(1, 1, "18"), (2, 2, "9"), (3, 3, "6"), (4, 4, "4"), (5, 6, "3"), (7, 9, "2"), (10, 12, "1")]
        for l_i, r_i, lbl in b_m:
            bx = x0 + (l_i - 1) * uw + 2
            bw = (r_i - l_i + 1) * uw - 4
            g.rect(bx, 316, bw, 46, fill=C.TONES["violet"]["fill"], stroke=C.TONES["violet"]["strong"], stroke_width=1.8, rx=8)
            C.add_rich_text_in(g, bx, 329, bw, lbl, size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        # Cut line at x=9/10
        cx_cut = x0 + 9 * uw
        g.line(cx_cut, 232, cx_cut, 448, stroke=C.TONES["pink"]["strong"], stroke_width=2.0, dash="6 4")
        C.add_chip_in(g, cx_cut - 66, 456, 132, 30, "必须切开!", tone="pink", size=14.5)
        # Row 3: Intersection blocks
        C.add_rich_text_in(g, 88, 404, 84, "交集块", size=16.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        b_both = [(1, 1, "(12,18)"), (2, 2, "(6,9)"), (3, 3, "(4,6)"), (4, 4, "(3,4)"), (5, 6, "(2,3)"), (7, 9, "(1,2)"), (10, 12, "(1,1)")]
        for l_i, r_i, lbl in b_both:
            bx = x0 + (l_i - 1) * uw + 2
            bw = (r_i - l_i + 1) * uw - 4
            g.rect(bx, 394, bw, 46, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["strong"], stroke_width=1.8, rx=8)
            C.add_rich_text_in(g, bx, 407, bw, lbl, size=14.5, bold=True, color=C.TONES["mint"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, 92, 504, 1080, "核心观察：只有当两个商 floor(n / l) 与 floor(m / l) 同时不变时，这一段才能整体打包——右端点取两者的最小值！", size=17.5, color=C.TEXT_SUB, leading=1.4)
    C.add_callout(s, "s13-call", 64, 598, 1152, 56, "图中 [7, 12] 虽然 n/i 恒为 1，但 m/i 在 x = 9 和 10 之间从 2 掉到 1，所以必须切在 x = 9！", tone="mint", size=18.0)
    save_slide(s, 13, "block_2d_visual")

    # 14 2D formula
    s = make_slide(14, "03 · 二维整除分块", "二维分块公式与块数上界：最多 2(sqrt(n) + sqrt(m)) 段")
    with s.group("s14-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 1152, 178, "1", "通用模板公式（假定 n <= m）", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s14-f1", r"r = \min\!\left(\left\lfloor\frac{n}{\lfloor n/l \rfloor}\right\rfloor,\;\left\lfloor\frac{m}{\lfloor m/l \rfloor}\right\rfloor\right)", 120, cy + 4, 1040, 86, size=19.5, color=C.PRIMARY_DARK)
        cy2 = card_with_badge(g, 64, 352, 560, 222, "2", "为什么总段数仍是 O(sqrt(n))？", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 92, cy2 + 6, 504, [
            "n 的商断点最多 2 sqrt(n) 个。",
            "m 的商断点在 [1, n] 内最多 2 sqrt(m) 个。",
            "合并后总段数不超过 2(sqrt(n) + sqrt(m))。",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=10)
        cy3 = card_with_badge(g, 644, 352, 572, 222, "3", "带系数函数 f(l) 的打包通式", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s14-f2", r"\sum_{i=l}^{r} f(i) \cdot \left\lfloor\frac{n}{i}\right\rfloor \left\lfloor\frac{m}{i}\right\rfloor = (F(r)-F(l-1)) \cdot q_n q_m", 666, cy3 + 12, 528, 86, size=18.5, color=C.TONES["mint"]["text"])
    C.add_callout(s, "s14-call", 64, 596, 1152, 56, "只要能 O(1) 求出系数函数 f 的前缀和 F(r) - F(l - 1)，就能直接上二维整除分块！", tone="sky", size=18.0)
    save_slide(s, 14, "block_2d_formula")

    # 15 Multiplicative functions
    s = make_slide(15, "04 · 狄利克雷卷积", "数论积性函数家族：为什么莫比乌斯函数这么好用")
    with s.group("s15-top", bounds=Rect(64, 150, 1152, 118)) as g:
        C.add_card_in(g, 64, 150, 1152, 112, tone="sky", radius=16)
        C.add_rich_text_in(g, 92, 166, 1096, "积性函数定义：若 gcd(a, b) = 1 时，总有 f(a * b) = f(a) * f(b)，则称 f 为积性函数。", size=20.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 208, 1096, "完全积性函数更强：不需要 gcd(a, b) = 1，对任意正整数 a, b 都成立 f(ab) = f(a) f(b)。", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
    headers = ["函数记号", "定义式", "完全积性?", "常见作用"]
    rows_t = [
        ["e(n)", "[n == 1]", "是", "狄利克雷卷积的单位元"],
        ["1(n)", "恒等于 1", "是", "求和转换器（求约数个数 1 * 1）"],
        ["id(n)", "id(n) = n", "是", "等差/恒等函数（phi * 1 = id）"],
        ["phi(n)", "1..n 中与 n 互质个数", "否（积性）", "欧拉定理、GCD 求和"],
        ["mu(n)", "莫比乌斯函数", "否（积性）", "莫比乌斯反演核心（mu * 1 = e）"],
    ]
    with s.group("s15-tbl", bounds=Rect(64, 286, 1152, 294)) as _gt:
        C.add_table_in(_gt, 64, 286, 1152, 294, headers, rows_t, [160, 320, 170, 502],
                    header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "left"],
                    col_code={0}, row_tones=["mint", None, None, None, "violet"])
    C.add_callout(s, "s15-call", 64, 598, 1152, 56, "记住三个黄金恒等式：e 是单位元、phi * 1 = id、mu * 1 = e！", tone="violet", size=18.5)
    save_slide(s, 15, "mult_func")

    # 16 Dirichlet convolution def
    s = make_slide(16, "04 · 狄利克雷卷积", "狄利克雷卷积定义：按约数乘积把两个函数配对相乘")
    with s.group("s16-main", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 134, tone="white", radius=16, accent_left=C.TONES["violet"]["strong"])
        C.add_formula(s, "s16-f1", r"(f \ast g)(n) = \sum_{d \mid n} f(d)\,g\!\left(\frac{n}{d}\right) = \sum_{xy = n} f(x)\,g(y)", 112, 176, 1056, 86, size=19.5, color=C.TONES["violet"]["text"])
        cy = card_with_badge(g, 64, 310, 560, 262, "1", "为什么叫“卷积”？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 6, 504, [
            "普通序列卷积：下标相加等于 n (i + j = n)。",
            "狄利克雷卷积：约数相乘等于 n (x * y = n)。",
            "把加法换成乘法，就进入了数论的代数世界！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
        cy2 = card_with_badge(g, 644, 310, 572, 262, "2", "两个立竿见影的例子", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 6, 516, [
            "约数个数：d(n) = (1 * 1)(n) = sum_{d|n} 1。",
            "约数和：sigma(n) = (id * 1)(n) = sum_{d|n} d。",
            "积性函数做卷积，结果依然是积性函数！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s16-call", 64, 596, 1152, 56, "狄利克雷卷积最大的威力：把复杂的求和证明变成小学水平的代数移项！", tone="violet", size=18.5)
    save_slide(s, 16, "dirichlet_def")

    # 17 Divisor pairing diagram n=12
    s = make_slide(17, "04 · 狄利克雷卷积", "约数配对图解：计算 (f * g)(12) 的 6 组完整乘积")
    with s.group("s17-vis", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16)
        C.add_rich_text_in(g, 96, 174, 1080, "n = 12 的所有正约数：1, 2, 3, 4, 6, 12（共 6 项，对称配对相乘恒为 12）", size=19.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        divs = [1, 2, 3, 4, 6, 12]
        cx0, dx = 186.0, 176.0
        for i, d in enumerate(divs):
            cx = cx0 + i * dx
            # Top row f(d)
            g.rect(cx - 56, 232, 112, 54, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["strong"], stroke_width=1.8, rx=10)
            C.add_rich_text_in(g, cx - 56, 249, 112, f"f({d})", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", latin_font=C.F_CODE, leading=1.0)
            # Bottom row g(12/d)
            q = 12 // d
            g.rect(cx - 56, 404, 112, 54, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["strong"], stroke_width=1.8, rx=10)
            C.add_rich_text_in(g, cx - 56, 421, 112, f"g({q})", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
            # Vertical arrow unobstructed, label chip right above f(d)
            C.add_arrow_in(g, cx, 290, cx, 398, color=C.TONES["violet"]["strong"], width=2.4)
            C.add_chip_in(g, cx - 44, 200, 88, 24, f"{d}*{q}=12", tone="violet", size=14.0)
        C.add_card_in(g, 112, 488, 1056, 62, tone="amber", radius=12)
        C.add_rich_text_in(g, 132, 506, 1016, "检验 (mu * 1)(12)：mu(1)+mu(2)+mu(3)+mu(4)+mu(6)+mu(12) = 1 + (-1) + (-1) + 0 + 1 + 0 = 0！", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s17-call", 64, 598, 1152, 56, "只需看清上下配对：mu(1)=1, mu(2)=-1, mu(3)=-1, mu(6)=+1，正负完美归零！", tone="mint", size=18.0)
    save_slide(s, 17, "dirichlet_pair")

    # 18 Algebraic laws
    s = make_slide(18, "04 · 狄利克雷卷积", "卷积三大代数律：为什么反演只靠一行乘法")
    laws = [
        ("1", "交换律", r"f \ast g = g \ast f", "xy = yx 对称，顺序随意交换", "sky"),
        ("2", "结合律", r"(f \ast g) \ast h = f \ast (g \ast h)", "先算任意相邻两项，结果相同", "violet"),
        ("3", "单位元律", r"f \ast e = e \ast f = f", "乘单位元 e=[n=1] 等于没乘", "mint"),
    ]
    with s.group("s18-laws", bounds=Rect(64, 152, 1152, 260)) as g:
        for i, (num, head, tex, desc, tn) in enumerate(laws):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 152, 368, 254, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, cx + 20, 170, 328, num, head, tone=tn, r=16, num_size=16, title_size=21.0)
            C.add_formula(s, f"s18-f{i}", tex, cx + 16, 232, 336, 78, size=21.0, color=C.TONES[tn]["text"])
            C.add_rich_text_in(g, cx + 20, 332, 328, desc, size=17.0, color=C.TEXT_SUB, align="center", leading=1.35)
    with s.group("s18-bot", bounds=Rect(64, 434, 1152, 140)) as _gc:
        C.add_card_in(_gc, 64, 434, 1152, 140, tone="amber", radius=16)
    with s.group("lbl-tmp", bounds=Rect(64, 434, 1152, 160)) as _gl:
        C.add_rich_text_in(_gl, 96, 452, 1088, "一行推导莫比乌斯反演（只需知道 mu * 1 = e）", size=19.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
    C.add_formula(s, "s18-inv", r"g = f \ast 1 \implies g \ast \mu = (f \ast 1) \ast \mu = f \ast (1 \ast \mu) = f \ast e = f", 96, 488, 1088, 74, size=22.0, color=C.TEXT)
    C.add_callout(s, "s18-call", 64, 596, 1152, 56, "这就是整个莫比乌斯反演的全部代数本质：两边同时卷一个 mu，把 1 抵消成 e！", tone="mint", size=18.5)
    save_slide(s, 18, "dirichlet_laws")

    # 19 Mobius function definition + values 1..12
    s = make_slide(19, "05 · 莫比乌斯函数", "莫比乌斯函数 mu(n)：三分支定义与前 12 项速查")
    with s.group("s19-def", bounds=Rect(64, 150, 1152, 236)) as g:
        C.add_card_in(g, 64, 150, 1152, 236, tone="white", radius=16, accent_left=C.TONES["violet"]["strong"])
        C.add_formula(s, "s19-f1", r"\mu(n) = \begin{cases} 1, & n = 1 \\ (-1)^k, & n = p_1 p_2 \cdots p_k \text{（各质因子互不相同）} \\ 0, & n \text{ 含有平方质因子 } p^2 \mid n \end{cases}", 104, 168, 1072, 200, size=19.5, color=C.TEXT)
    with s.group("s19-tbl", bounds=Rect(64, 412, 1152, 168)) as g:
        C.add_card_in(g, 64, 412, 1152, 168, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 428, 600, "mu(1) .. mu(12) 精确取值表（容斥符号开关）", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        mu_vals = [(1, 1), (2, -1), (3, -1), (4, 0), (5, -1), (6, 1), (7, -1), (8, 0), (9, 0), (10, 1), (11, -1), (12, 0)]
        bx0, bw, gap = 94.0, 82.0, 8.0
        for i, (n_v, m_v) in enumerate(mu_vals):
            bx = bx0 + i * (bw + gap)
            tn = "mint" if m_v == 1 else ("pink" if m_v == -1 else "slate")
            g.rect(bx, 488, bw, 56, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.6, rx=9)
            C.add_rich_text_in(g, bx, 464, bw, str(n_v), size=14.5, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, bx, 505, bw, str(m_v), size=19.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
    C.add_callout(s, "s19-call", 64, 598, 1152, 56, "口诀记忆：无平方因子看质因子个数奇偶（奇 -1 偶 +1），只要有平方因子直接判 0！", tone="sky", size=18.0)
    save_slide(s, 19, "mu_def")

    # 20 Cancellation diagram sum mu(d) = [n=1]
    s = make_slide(20, "05 · 莫比乌斯函数", "灵魂恒等式：为什么 sum mu(d) 刚好只留下 [n = 1]？")
    with s.group("s20-cards", bounds=Rect(64, 152, 1152, 424)) as g:
        cy = card_with_badge(g, 64, 152, 560, 420, "1", "二项式定理一句话证明", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, cy + 2, 504, "设 n 有 k 个不同的质因子；含平方因子的约数 mu=0 直接忽略：", size=17.0, color=C.TEXT_SUB, leading=1.38)
        C.add_formula(s, "s20-f1", r"\sum_{d \mid n} \mu(d) = \sum_{i=0}^{k} \binom{k}{i} (-1)^i", 88, cy + 68, 512, 84, size=19.5, color=C.TONES["violet"]["text"])
        C.add_formula(s, "s20-f2", r"= (1 - 1)^k = \begin{cases} 1, & k = 0\;(n = 1) \\ 0, & k \ge 1\;(n > 1) \end{cases}", 88, cy + 162, 512, 106, size=19.5, color=C.PRIMARY_DARK)
        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "实例正负抵消天平", tone="mint", accent_top=C.TONES["mint"]["strong"])
        cases = [
            ("n = 1 (k=0)", ["+1"], "sum = 1", "mint"),
            ("n = 6 (k=2)", ["+1", "-1", "-1", "+1"], "sum = 0", "sky"),
            ("n = 12 (k=2)", ["+1", "-1", "-1", "0", "+1", "0"], "sum = 0", "amber"),
        ]
        for ci, (lbl, items, res, tn) in enumerate(cases):
            ry = cy2 + 12 + ci * 108
            g.rect(672, ry, 516, 86, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["border"], stroke_width=1.4, rx=12)
            C.add_rich_text_in(g, 688, ry + 12, 160, lbl, size=16.5, bold=True, color=C.TEXT, latin_font=C.F_CODE, leading=1.0)
            C.add_chip_in(g, 1068, ry + 10, 104, 28, res, tone=tn, size=15.0)
            px = 688.0
            for it in items:
                it_tn = "mint" if it == "+1" else ("pink" if it == "-1" else "slate")
                g.rect(px, ry + 44, 62, 30, fill=C.WHITE, stroke=C.TONES[it_tn]["strong"], stroke_width=1.4, rx=6)
                C.add_rich_text_in(g, px, ry + 51, 62, it, size=15.5, bold=True, color=C.TONES[it_tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
                px += 74
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "正负相消不是巧合，而是「选偶数个质因子」与「选奇数个质因子」数目永远相等！", tone="mint", size=18.0)
    save_slide(s, 20, "mu_cancel")

    # 21 Euler sieve mu 3-branch flowchart
    s = make_slide(21, "05 · 莫比乌斯函数", "欧拉线性筛 O(n) 预处理 mu：三分支精确决策图")
    with s.group("s21-flow", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16)
        # Entry node
        C.add_flow_node_in(g, 96, 294, 232, 84, "枚举 i = 2..n", subtitle="先置 mu[1] = 1", tone="sky")
        # 3 branches
        branches = [
            (184, "分支 1：i 是质数", "isComp[i] == false\nmu[i] = -1，加入 primes", "mint"),
            (294, "分支 2：p 整除 i", "i % p == 0 (含 p^2)\nmu[i * p] = 0，立刻 break!", "pink"),
            (404, "分支 3：p 不整除 i", "p 与 i 互质 (新质因子)\nmu[i * p] = -mu[i]", "violet"),
        ]
        for by, bhead, bsub, tn in branches:
            C.add_arrow_in(g, 330, 336, 444, by + 42, color=C.TONES[tn]["strong"], width=2.4)
            C.add_flow_node_in(g, 450, by, 396, 84, bhead, subtitle=bsub, tone=tn)
            C.add_arrow_in(g, 848, by + 42, 926, 336, color=C.TONES[tn]["strong"], width=2.2)
        C.add_flow_node_in(g, 932, 286, 250, 100, "累加前缀和", subtitle="preMu[i] = preMu[i-1] + mu[i]", tone="amber")
        C.add_rich_text_in(g, 96, 514, 1088, "为什么严格 O(n)？每个合数只会被它的最小质因子 p 筛到恰好 1 次，赋值 mu[i * p] 绝不重复。", size=18.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s21-call", 64, 598, 1152, 56, "特别注意：千万别漏掉最开头的 mu[1] = 1，否则整张表全都是 0！", tone="pink", size=18.5)
    save_slide(s, 21, "mu_sieve_idea")

    # 22 Mobius inversion theorem (2 forms)
    s = make_slide(22, "06 · 莫比乌斯反演", "莫比乌斯反演两大等价形式：约数版与倍数版")
    with s.group("s22-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "形式一：约数反演（最经典）", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s22-f1", r"g(n) = \sum_{d \mid n} f(d)", 92, cy + 16, 504, 78, size=19.5, color=C.TEXT)
        C.add_arrow_in(g, 344, cy + 100, 344, cy + 132, color=C.PRIMARY, width=2.8)
        C.add_formula(s, "s22-f2", r"f(n) = \sum_{d \mid n} \mu(d)\,g\!\left(\frac{n}{d}\right)", 92, cy + 138, 504, 86, size=19.5, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 92, cy + 242, 504, "适用：已知「所有约数之和」好求，\n反求「恰好等于 n」的答案。", size=18.0, color=C.TEXT_SUB, align="center", leading=1.45)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "形式二：倍数反演（OI 最常用）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s22-f3", r"g(n) = \sum_{n \mid d} f(d)", 672, cy2 + 16, 516, 78, size=19.5, color=C.TEXT)
        C.add_arrow_in(g, 930, cy2 + 100, 930, cy2 + 132, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_formula(s, "s22-f4", r"f(n) = \sum_{n \mid d} \mu\!\left(\frac{d}{n}\right)\,g(d)", 672, cy2 + 138, 516, 86, size=19.5, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 672, cy2 + 242, 516, "适用：g(k) = gcd 是 k 的倍数的对数\n（极好算！），反求恰好等于 k。", size=18.0, color=C.TEXT_SUB, align="center", leading=1.45)
    C.add_callout(s, "s22-call", 64, 596, 1152, 56, "实战中甚至不用死背反演定理——直接记住「[gcd = 1] = sum mu(d)」就能现场推出所有公式！", tone="mint", size=18.0)
    save_slide(s, 22, "mu_invert_thm")

    # 23 Prefix sum why
    s = make_slide(23, "06 · 莫比乌斯反演", "为什么每次做莫反都一定要建 preMu 前缀和？")
    with s.group("s23-main", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 198, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 170, 1080, "把每一段商相同的 [l, r] 合并后，整段系数正好是区间和 preMu[r] - preMu[l - 1]：", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        C.add_formula(s, "s23-f1", r"\sum_{d=l}^{r} \mu(d)\cdot \left\lfloor\frac{n}{d}\right\rfloor \left\lfloor\frac{m}{d}\right\rfloor = \big(\mathrm{preMu}[r] - \mathrm{preMu}[l - 1]\big) \cdot q_n q_m", 92, 214, 1096, 86, size=19.5, color=C.PRIMARY_DARK)
        C.add_card_in(g, 64, 376, 560, 196, tone="pink", radius=16)
        C.add_rich_text_in(g, 92, 398, 504, "没有前缀和", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 442, 504, "仍然要从 l 到 r 逐个加 mu[d]，\n单组查询复杂度退回 O(n)，\n分块优化完全白费！", size=18.0, color=C.TEXT, leading=1.45)
        C.add_card_in(g, 644, 376, 572, 196, tone="mint", radius=16)
        C.add_rich_text_in(g, 672, 398, 516, "有了前缀和", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 672, 442, 516, "预处理一次 O(N)，之后每段 O(1) 取出，\n单组查询稳稳 O(sqrt(n))！", size=18.0, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s23-call", 64, 596, 1152, 56, "更复杂的反演（如 P1829）也是同一招：把只跟 d 有关的系数全塞进前缀和数组 pre[]！", tone="sky", size=18.0)
    save_slide(s, 23, "mu_prefix")

    # 24 GCD magic preview
    s = make_slide(24, "06 · 莫比乌斯反演", "万能钥匙：如何把难缠的 [gcd(i, j) = 1] 彻底拆解？")
    with s.group("s24-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_flow_node_in(g, 112, 234, 286, 108, "原始难题", subtitle="i 与 j 强耦合，无法拆开", tone="pink")
        C.add_arrow_in(g, 404, 288, 492, 288, color=C.PRIMARY, width=3.0)
        C.add_chip_in(g, 406, 236, 84, 30, "代入 mu", tone="sky", size=14.5)
        C.add_flow_node_in(g, 498, 234, 286, 108, "拆成倍数条件", subtitle="d|gcd 等价于 d|i 且 d|j", tone="violet")
        C.add_arrow_in(g, 790, 288, 878, 288, color=C.TONES["mint"]["strong"], width=3.0)
        C.add_chip_in(g, 792, 236, 84, 30, "换序!", tone="mint", size=14.5)
        C.add_flow_node_in(g, 884, 234, 286, 108, "完全独立!", subtitle="左右独立: (n/d) * (m/d)", tone="mint")
        C.add_card_in(g, 112, 396, 1058, 134, tone="sky", radius=14)
        C.add_formula(s, "s24-f1", r"\big[\gcd(i, j) = 1\big] = \sum_{d \mid \gcd(i, j)} \mu(d) = \sum_{d \mid i,\; d \mid j} \mu(d)", 136, 420, 1010, 86, size=19.5, color=C.PRIMARY_DARK)
    C.add_callout(s, "s24-call", 64, 598, 1152, 56, "记住这三步变形：代入 mu 恒等式 -> 交换求和顺序 -> 用整除分块收割！", tone="mint", size=18.5)
    save_slide(s, 24, "gcd_magic_intro")
