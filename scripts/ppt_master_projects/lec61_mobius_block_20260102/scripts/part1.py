"""Slides 01-12 for Lecture 61 (莫比乌斯反演与整除分块)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P2261_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part1() -> None:
    # 01 Cover
    s = C.new_slide(C.Path(__file__).resolve().parents[1], role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 61 讲",
        title_lines=["莫比乌斯反演", "与整除分块"],
        subtitle_en="Mobius Inversion & Floor-Division Blocking",
        intro="从 floor(n / i) 的阶梯直觉出发，掌握狄利克雷卷积、欧拉筛预处理与经典 GCD/LCM 反演套路。",
        tags=[("整除分块", "sky"), ("狄利克雷卷积", "violet"), ("莫比乌斯反演", "mint")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        title_size=54.0,
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "核心直觉：n = 20 时的 floor(n / x) 阶梯", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        bars = [(1, 20), (2, 10), (3, 6), (4, 5), (5, 4), (6, 3), (7, 2), (8, 2), (9, 2), (10, 2)]
        bx0, by0, bw, gap = 772.0, 412.0, 32.0, 8.0
        for idx, (xv, qv) in enumerate(bars):
            bh = qv * 9.8
            bx = bx0 + idx * (bw + gap)
            tone = "sky" if qv >= 5 else ("mint" if qv >= 3 else "violet")
            g.rect(bx, by0 - bh, bw, bh, fill=C.TONES[tone]["fill"], stroke=C.TONES[tone]["strong"], stroke_width=1.4, rx=4)
            C.add_rich_text_in(g, bx, by0 + 8, bw, str(xv), size=14.0, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
            if idx in (0, 1, 2, 3, 4, 5, 8):
                C.add_rich_text_in(g, bx - 4, by0 - bh - 22, bw + 8, str(qv), size=14.0, bold=True, color=C.TONES[tone]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        g.line(762, by0, 1184, by0, stroke=C.CARD_BORDER, stroke_width=1.6)
        C.add_formula(s, "cov-f", r"\sum_{i=1}^{n}\left\lfloor\frac{n}{i}\right\rfloor \;\longrightarrow\; O(\sqrt{n}) \text{ 段}", 756, 464, 440, 74, size=19.5, color=C.PRIMARY_DARK)
        C.add_chip_in(g, 836, 548, 280, 34, "O(n)  ->  O(sqrt(n))", tone="mint", size=16.0)
    save_slide(s, 1, "cover")

    # 02 Roadmap
    s = make_slide(2, "01 · 学习地图", "本讲四步主线：从数论阶梯到 GCD/LCM 反演")
    steps = [
        ("1", "整除分块", "发现 floor(n/i) 至多\n2 sqrt(n) 段常数区间，\n把线性求和压到根号级。", "sky", "P2261 余数求和"),
        ("2", "卷积与性质", "理解积性函数、狄利克雷\n卷积与单位元配对法则。", "violet", "约数配对图解"),
        ("3", "莫比乌斯函数", "掌握 mu 三分支定义、\n欧拉线性筛与抵消恒等式。", "amber", "O(n) 预处理"),
        ("4", "经典反演实战", "拆解 [gcd(i,j)=k] 与\nlcm(i,j) 两大高频母题。", "mint", "P2522 / P1829"),
    ]
    cw, gap, x0 = 270.0, 24.0, 64.0
    with s.group("s2-cards", bounds=Rect(64, 174, 1152, 390)) as g:
        for i, (num, head, desc, tone, chip) in enumerate(steps):
            cx = x0 + i * (cw + gap)
            C.add_card_in(g, cx, 174, cw, 386, tone="white", radius=18, accent_top=C.TONES[tone]["strong"])
            C.add_graph_node_in(g, cx + cw / 2, 232, 24, num, tone=tone, size=20)
            C.add_rich_text_in(g, cx + 18, 276, cw - 36, head, size=23.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 22, 322, cw - 44, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.42)
            C.add_chip_in(g, cx + 38, 486, cw - 76, 38, chip, tone=tone, size=16.0)
            if i < 3:
                C.add_arrow_in(g, cx + cw + 3, 366, cx + cw + gap - 3, 366, color=C.PRIMARY, width=2.6)
    C.add_callout(s, "s2-call", 64, 592, 1152, 58, "先学会用整除分块“打包求和”，再用莫比乌斯反演把互质条件变成“可以打包的形式”。", tone="sky", size=18.5)
    save_slide(s, 2, "roadmap")

    # 03 Why slow
    s = make_slide(3, "01 · 整除分块", "暴力求和为什么死？同样的值被反复加了几百万次")
    with s.group("s3-main", bounds=Rect(64, 152, 1152, 424)) as g:
        cy = card_with_badge(g, 64, 152, 556, 420, "1", "暴力枚举：一亿次毫无意义的重复", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_formula(s, "s3-f1", r"\sum_{i=1}^{10^{9}} \left\lfloor\frac{10^{9}}{i}\right\rfloor", 96, cy + 2, 492, 102, size=19.5, color=C.TONES["pink"]["text"])
        C.add_bullets_in(g, 92, cy + 114, 496, [
            "单次循环 10^{9} 步，远超 1 秒 10^{8} 预算。",
            "当 i 落在 [500000001, 1000000000] 时，",
            "商全部等于 1，却傻傻加了 5 亿次！",
            "多组查询时更是直接乘 T 爆炸。",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=12)
        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "整除分块：按“商相同”整段打包", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s3-f2", r"\sum_{l\text{ 段}} q \cdot (r - l + 1)", 684, cy2 + 8, 492, 84, size=19.5, color=C.TONES["mint"]["text"])
        C.add_bullets_in(g, 672, cy2 + 114, 516, [
            "相同商 q 必定占据一段连续区间 [l, r]。",
            "整段对答案的贡献只需 1 次乘法。",
            "n = 10^{9} 时，总段数不超过 63,245 段！",
            "1 秒可轻松处理上千组大数据查询。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s3-call", 64, 596, 1152, 56, "核心思想：不要逐个问“这个 i 的商是多少”，而是直接问“这个商能连续管辖到哪里”。", tone="mint", size=18.5)
    save_slide(s, 3, "why_slow")

    # 04 Exact step function diagram n=20 (8 blocks)
    s4 = make_slide(4, "01 · 整除分块", "直观阶梯图：n = 20 时所有商仅分为 8 段")
    with s4.group("s4-chart", bounds=Rect(64, 148, 1152, 434)) as g:
        C.add_card_in(g, 64, 148, 1152, 434, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 166, 620, "每个 x 的值 floor(20 / x)（同色表示同一常数块）", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_chip_in(g, 944, 162, 240, 32, "共 20 项  ->  8 段", tone="sky", size=16.0)
        vals = [20 // x for x in range(1, 21)]
        seg_colors = ["sky", "violet", "mint", "amber", "pink", "sky", "mint", "slate"]
        seg_of = {}
        sid = 0
        for i in range(20):
            if i > 0 and vals[i] != vals[i - 1]:
                sid += 1
            seg_of[i] = sid
        x_start, y_base, bw, gap = 104.0, 488.0, 46.0, 8.0
        for i, qv in enumerate(vals):
            bh = qv * 12.6
            bx = x_start + i * (bw + gap)
            tn = seg_colors[seg_of[i]]
            g.rect(bx, y_base - bh, bw, bh, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.6, rx=5)
            C.add_rich_text_in(g, bx, y_base + 10, bw, str(i + 1), size=15.0, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, bx, y_base - bh - 22, bw, str(qv), size=15.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        g.line(90, y_base, 1188, y_base, stroke=C.TEXT_MUTED, stroke_width=1.8)
        brackets = [(0, 5, "6 个独立小块 [1..6]", "sky"), (6, 9, "q=2 [7..10]", "mint"), (10, 19, "q=1 [11..20]", "slate")]
        for l_i, r_i, lbl, tn in brackets:
            lx = x_start + l_i * (bw + gap) + 2
            rx = x_start + r_i * (bw + gap) + bw - 2
            by = 524.0
            g.line(lx, by, rx, by, stroke=C.TONES[tn]["strong"], stroke_width=2.6)
            g.line(lx, by - 5, lx, by + 5, stroke=C.TONES[tn]["strong"], stroke_width=2.0)
            g.line(rx, by - 5, rx, by + 5, stroke=C.TONES[tn]["strong"], stroke_width=2.0)
            C.add_rich_text_in(g, lx, by + 8, rx - lx, lbl, size=15.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
    C.add_callout(s4, "s4-call", 64, 600, 1152, 54, "观察规律：左侧 x 小、商跳得快；右侧 x 大、商变化慢——这就是 2 sqrt(n) 上界的几何根源！", tone="amber", size=18.0)
    save_slide(s4, 4, "step_visual")

    # 05 Block count proof (2 sqrt n)
    s = make_slide(5, "01 · 整除分块", "严格证明：floor(n / i) 最多只有 2 sqrt(n) 个取值")
    with s.group("s5-cards", bounds=Rect(64, 154, 1152, 318)) as g:
        cy1 = card_with_badge(g, 64, 154, 560, 312, "1", "左半区：x 不超过 sqrt(n)", tone="sky", accent_top=C.TONES["sky"]["strong"])
        C.add_formula(s, "s5-f1", r"1 \le i \le \lfloor\sqrt{n}\rfloor \implies \text{最多 } \lfloor\sqrt{n}\rfloor \text{ 个 } i", 88, cy1 + 6, 512, 78, size=20.0, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy1 + 102, 504, [
            "下标本身只有 sqrt(n) 个不同取值。",
            "就算每个 i 的商全都不一样，",
            "这一段也最多贡献 sqrt(n) 个商。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=10)
        cy2 = card_with_badge(g, 644, 154, 572, 312, "2", "右半区：x 大于 sqrt(n)", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_formula(s, "s5-f2", r"i > \sqrt{n} \implies \left\lfloor\frac{n}{i}\right\rfloor < \sqrt{n}", 668, cy2 + 6, 524, 78, size=19.5, color=C.TONES["violet"]["text"])
        C.add_bullets_in(g, 672, cy2 + 102, 516, [
            "此时商的值域被死死压在 [1, sqrt(n) - 1]。",
            "商是整数，值域大小不超过 sqrt(n)。",
            "无论 n 有多大，这一段也最多 sqrt(n) 个商。",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=10)
    with s.group("s5-sum", bounds=Rect(64, 492, 1152, 86)) as _gc:
        C.add_card_in(_gc, 64, 492, 1152, 86, tone="mint", radius=16)
    C.add_formula(s, "s5-f3", r"\left|\left\{\left\lfloor\frac{n}{i}\right\rfloor : 1 \le i \le n\right\}\right| \;\le\; 2\lfloor\sqrt{n}\rfloor", 140, 498, 1000, 74, size=19.5, color=C.TONES["mint"]["text"])
    C.add_callout(s, "s5-call", 64, 600, 1152, 54, "按 i 的数量切左半，按商的值域切右半，两边相加严格不超过 2 sqrt(n)。", tone="mint", size=18.0)
    save_slide(s, 5, "block_count")

    # 06 Right endpoint formula
    s = make_slide(6, "01 · 整除分块", "核心公式：给定左端点 l，如何一步算出右端点 r？")
    with s.group("s6-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "令当前块的商为 q", r"q = \left\lfloor\frac{n}{l}\right\rfloor", "sky"),
            ("2", "要求 x 满足相同的商", r"\left\lfloor\frac{n}{x}\right\rfloor = q \iff q \le \frac{n}{x} < q + 1", "violet"),
            ("3", "解出 x 的最大整数上界", r"qx \le n \implies x \le \left\lfloor\frac{n}{q}\right\rfloor", "amber"),
            ("4", "得到本块精确右端点", r"r = \left\lfloor\frac{n}{\lfloor n / l \rfloor}\right\rfloor", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 86, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 43, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 26, 300, desc, size=20.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s6-f{idx}", tex, 464, ry + 6, 720, 74, size=22.0, color=C.TONES[tn]["text"])
    C.add_callout(s, "s6-call", 64, 598, 1152, 56, "口诀：q = n / l，r = n / q，下一轮直接 l = r + 1。注意防 q = 0 除零！", tone="sky", size=18.5)
    save_slide(s, 6, "block_right")

    # 07 Trace table n=20
    s = make_slide(7, "01 · 整除分块", "手推追踪：n = 20 整除分块的完整 8 步跳转")
    headers = ["轮次", "左端点 l", "商 q = 20 / l", "右端点 r = 20 / q", "块长 len", "本段贡献 q * len"]
    rows_t = [
        ["1", "1", "20", "20 / 20 = 1", "1", "20"],
        ["2", "2", "10", "20 / 10 = 2", "1", "10"],
        ["3", "3", "6", "20 / 6 = 3", "1", "6"],
        ["4", "4 .. 6", "5 / 4 / 3", "各自 length = 1", "各 1", "5 + 4 + 3 = 12"],
        ["5", "7", "2", "20 / 2 = 10", "4", "8"],
        ["6", "11", "1", "20 / 1 = 20", "10", "10"],
    ]
    with s.group("s7-tbl", bounds=Rect(64, 158, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 158, 1152, 344, headers, rows_t, [100, 150, 180, 240, 150, 332],
                    header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "center", "center", "center"],
                    col_code={1, 2, 3, 4}, row_tones=[None, None, None, None, "mint", "sky"])
    with s.group("s7-sum", bounds=Rect(64, 522, 1152, 62)) as g:
        C.add_card_in(g, 64, 522, 1152, 62, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 538, 1096, "总和核对：20 + 10 + 6 + 12 + 8 + 10 = 66  （与逐项循环 20 次相加完全一致！）", size=19.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s7-call", 64, 600, 1152, 54, "实操提醒：若外层循环只跑到 lim = min(n, k)，必须写 r = min(lim, k / q) 防止越界！", tone="amber", size=18.0)
    save_slide(s, 7, "block_1d_trace")

    # 08 P2261 statement
    s = make_slide(8, "02 · 母题一 P2261", "洛谷 P2261《余数求和》：一行公式直达核心")
    with s.group("s8-main", bounds=Rect(64, 152, 1152, 424)) as g:
        cy = card_with_badge(g, 64, 152, 610, 420, "1", "题目要求与数据规模", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s8-f1", r"G(n, k) = \sum_{i=1}^{n} (k \bmod i)", 96, cy + 6, 546, 86, size=19.5, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 114, 554, [
            "给定两个正整数 n 和 k。",
            "数据范围：1 <= n, k <= 10^{9}。",
            "答案可能达到 10^{18}，必须使用 long long。",
            "O(n) 循环必 TLE，需要 O(sqrt(k)) 解法。",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        cy2 = card_with_badge(g, 698, 152, 518, 420, "2", "样例直观感受：n = 10, k = 5", tone="violet", accent_top=C.TONES["violet"]["strong"])
        vals_mod = [5 % i for i in range(1, 11)]
        bx0, by0, bw, gap = 724.0, cy2 + 64, 42.0, 5.0
        for i, mv in enumerate(vals_mod):
            bx = bx0 + i * (bw + gap)
            tn = "mint" if i >= 5 else "sky"
            g.rect(bx, by0, bw, 46, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.4, rx=7)
            C.add_rich_text_in(g, bx, by0 - 24, bw, str(i + 1), size=14.0, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, bx, by0 + 13, bw, str(mv), size=17.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, 724, by0 + 70, 466, "当 i > 5 时，5 % i 全部恒等于 5！\n前 5 项：0 + 1 + 2 + 1 + 0 = 4\n后 5 项：5 + 5 + 5 + 5 + 5 = 25\n总和：4 + 25 = 29", size=17.5, color=C.TEXT, leading=1.55)
    C.add_callout(s, "s8-call", 64, 598, 1152, 56, "看到取模求和，第一反应永远是拆成「k - i * floor(k / i)」！", tone="sky", size=18.5)
    save_slide(s, 8, "p2261_stmt")

    # 09 P2261 derivation ladder
    s = make_slide(9, "02 · 母题一 P2261", "四步代数化简：把取模求和变成整除分块 + 等差数列")
    with s.group("s9-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        drows = [
            ("1", "用余数定义展开", r"k \bmod i = k - i \cdot \left\lfloor\frac{k}{i}\right\rfloor", "sky"),
            ("2", "拆开求和号并提常数", r"G(n, k) = n \cdot k - \sum_{i=1}^{n} i \cdot \left\lfloor\frac{k}{i}\right\rfloor", "violet"),
            ("3", "截断零商并按块分组", r"= n \cdot k - \sum_{[l, r]} q \cdot \sum_{i=l}^{r} i", "amber"),
            ("4", "代等差数列求和公式", r"= n \cdot k - \sum_{[l, r]} q \cdot \frac{(l + r)(r - l + 1)}{2}", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(drows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 86, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 43, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 26, 286, desc, size=20.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s9-f{idx}", tex, 444, ry + 1, 744, 84, size=19.0, color=C.TONES[tn]["text"])
    C.add_callout(s, "s9-call", 64, 598, 1152, 56, "关键技巧：先用 n * k 初始化 ans，循环内每段直接减去 q * sumIdx 即可！", tone="mint", size=18.5)
    save_slide(s, 9, "p2261_derive")

    # 10 P2261 boundary
    s = make_slide(10, "02 · 母题一 P2261", "高频爆零坑：为什么必须截断 lim = min(n, k)？")
    with s.group("s10-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "不截断的后果：直接 Floating Point Exception", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 12, 504, [
            "假设 n = 10, k = 5，当 l = 6 时：",
            "商 q = k / l = 5 / 6 = 0。",
            "下一步计算 r = k / q 时触发除以 0！",
            "OJ 评测机立刻返回 RE (SIGFPE)。",
        ], size=18.5, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 168, 496, 352, 42, "q == 0  ->  r = k / 0  (RE!)", tone="pink", size=17.0)
        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "正确写法：双保险截断", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 12, 516, [
            "外层上界：lim = min(n, k)。",
            "i > k 的所有项商都是 0，减 0 对答案无影响。",
            "块内右端：r = min(lim, k / q)。",
            "防止 n < k 时最后一段 r 跑出 n 之外！",
        ], size=18.5, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 742, 496, 376, 42, "r = min(lim, k / (k / l))", tone="mint", size=17.0)
    C.add_callout(s, "s10-call", 64, 596, 1152, 56, "另一隐患：若 n, k = 10^{9}，(l + r) * len 在 long long 下最大约 10^{18}，恰好安全不溢出！", tone="amber", size=18.0)
    save_slide(s, 10, "p2261_boundary")

    # 11 P2261 code 1
    add_code_slide(
        11, "02 · 母题一 P2261", "P2261 代码实现 (1/2)：完整主循环", "p2261_code_1",
        P2261_CODE, "p2261.cpp", 1, 16, [10, 11, 12, 14, 15],
        "关键语句拆解",
        [
            "第 10 行：ans 初值直接置 n * k。",
            "第 11 行：lim = min(n, k) 阻断除零。",
            "第 12 行：标准整除分块循环头。",
            "第 15 行：r 同时与 lim 取小防越界。",
        ],
        "类型安全检查",
        "n, k, l, r, q, len, sumIdx 全部使用 typedef long long ll，杜绝中间乘法溢出 32 位 int。",
        "整除分块全部核心代码只有 7 行，却把 10^{9} 运算量直接砍到 6 万步以内！", "sky",
    )

    # 12 P2261 code 2
    add_code_slide(
        12, "02 · 母题一 P2261", "P2261 代码实现 (2/2)：等差累加与验证", "p2261_code_2",
        P2261_CODE, "p2261.cpp", 13, 22, [16, 17, 18, 20],
        "样例 (10, 5) 逐步核对",
        [
            "初始 ans = 50, lim = 5。",
            "l=1: q=5, r=1 -> 减 5 * 1 = 5 (45)。",
            "l=2: q=2, r=2 -> 减 2 * 2 = 4 (41)。",
            "l=3..5: 分别减 3, 4, 5 -> 29。",
        ],
        "时间与空间复杂度",
        "时间复杂度 O(sqrt(min(n, k)))，空间复杂度 O(1)。实测已通过 g++-15 -Wall -Wextra -Werror 编译验证。",
        "验证输出：29（与暴力逐项求和 0+1+2+1+0+5+5+5+5+5 = 29 完全一致！）", "mint",
    )
