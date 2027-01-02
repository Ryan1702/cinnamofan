"""Slides 25-36 for Lecture 61 (莫比乌斯反演与整除分块)."""

from __future__ import annotations

import math

import cinnamo_svg as C
from common import P2522_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part3() -> None:
    # 25 4-step GCD inversion derivation ladder
    s = make_slide(25, "07 · GCD 求和套路", "四步核心推导：把互质数对计数压到 O(sqrt(n))")
    with s.group("s25-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "代入莫比乌斯恒等式", r"\sum_{i=1}^{n}\sum_{j=1}^{m} [\gcd(i,j)=1] = \sum_{i=1}^{n}\sum_{j=1}^{m}\sum_{d \mid \gcd(i,j)} \mu(d)", "sky"),
            ("2", "交换求和顺序提 d", r"= \sum_{d=1}^{\min(n,m)} \mu(d) \sum_{i=1}^{n}[d \mid i] \sum_{j=1}^{m}[d \mid j]", "violet"),
            ("3", "数出 1..n 中 d 的倍数", r"= \sum_{d=1}^{\min(n,m)} \mu(d) \cdot \left\lfloor\frac{n}{d}\right\rfloor \cdot \left\lfloor\frac{m}{d}\right\rfloor", "amber"),
            ("4", "套二维整除分块 + 前缀和", r"= \sum_{[l,r]} \big(\mathrm{preMu}[r]-\mathrm{preMu}[l-1]\big) \cdot q_n q_m", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 88, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 44, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 27, 290, desc, size=19.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s25-f{idx}", tex, 444, ry + 4, 752, 80, size=19.5, color=C.TONES[tn]["text"])
    C.add_callout(s, "s25-call", 64, 598, 1152, 56, "这是莫比乌斯反演出现频率最高的“母模板”，几乎所有 GCD 题都从这 4 行出发！", tone="mint", size=18.5)
    save_slide(s, 25, "gcd_ladder")

    # 26 Generalizing to gcd(i, j) = k
    s = make_slide(26, "07 · GCD 求和套路", "推广到 [gcd(i, j) = k]：两边同除 k 秒回互质模型")
    with s.group("s26-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 550, 240, "1", "等价替换 i = k*i', j = k*j'", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s26-f1", r"\gcd(i, j) = k \iff \gcd(i', j') = 1", 86, cy + 12, 506, 76, size=21.0, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 92, cy + 102, 496, "新范围：1 <= i' <= floor(n/k)，1 <= j' <= floor(m/k)", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_arrow_in(g, 620, 272, 658, 272, color=C.TONES["mint"]["strong"], width=3.0)
        cy2 = card_with_badge(g, 664, 152, 552, 240, "2", "直接复用互质计算函数 calc()", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s26-f2", r"\sum_{i=1}^{n}\sum_{j=1}^{m}[\gcd(i,j)=k] = \mathrm{calc}\!\left(\left\lfloor\frac{n}{k}\right\rfloor,\left\lfloor\frac{m}{k}\right\rfloor\right)", 684, cy2 + 10, 512, 86, size=18.0, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 692, cy2 + 108, 496, "只需把上下界分别整除 k，一行代码不用改！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_card_in(g, 64, 418, 1152, 152, tone="amber", radius=16)
        C.add_rich_text_in(g, 96, 442, 1088, "边界检查：当 k > min(n, m) 或 floor(n / k) == 0 时，直接返回 0！", size=19.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 96, 492, 1088, "例如 P2522 中若 a = 1，则 (a - 1) / k = 0，必须在 calc(n, m) 开头写 if (n <= 0 || m <= 0) return 0;", size=18.0, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s26-call", 64, 598, 1152, 56, "口诀：遇 gcd = k 先同除 k，一切立刻退化为 gcd = 1 的标准题。", tone="sky", size=18.5)
    save_slide(s, 26, "gcd_k_general")

    # 27 Coprime grid visual n=6, m=6
    s = make_slide(27, "07 · GCD 求和套路", "点阵可视化：n = 6, m = 6 中互质点与倍数覆盖")
    with s.group("s27-vis", bounds=Rect(64, 150, 1152, 430)) as g:
        # Left grid: exact gcd == 1
        cy1 = card_with_badge(g, 64, 150, 560, 428, "1", "绿点：gcd(i, j) = 1（共 23 个）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        gx0, gy0, cs, gap = 166.0, cy1 + 28, 48.0, 6.0
        for r in range(1, 7):
            C.add_rich_text_in(g, gx0 - 30, gy0 + (r - 1) * (cs + gap) + 14, 24, str(r), size=14.5, color=C.TEXT_MUTED, align="right", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, gx0 + (r - 1) * (cs + gap), gy0 - 22, cs, str(r), size=14.5, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
            for c in range(1, 7):
                gv = math.gcd(r, c)
                tn = "mint" if gv == 1 else "slate"
                bx = gx0 + (c - 1) * (cs + gap)
                by = gy0 + (r - 1) * (cs + gap)
                g.rect(bx, by, cs, cs, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.4, rx=7)
                C.add_rich_text_in(g, bx, by + 14, cs, str(gv), size=16.0, bold=(gv == 1), color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        # Right summary of inclusion-exclusion contribution
        cy2 = card_with_badge(g, 644, 150, 572, 428, "2", "莫反公式逐项核对：总计 = 23！", tone="sky", accent_top=C.PRIMARY)
        items = [
            ("d = 1", "mu=+1", "6 * 6 = 36", "+36", "mint"),
            ("d = 2", "mu=-1", "3 * 3 = 9", "-9", "pink"),
            ("d = 3", "mu=-1", "2 * 2 = 4", "-4", "pink"),
            ("d = 4", "mu=0", "1 * 1 = 1", "0", "slate"),
            ("d = 5", "mu=-1", "1 * 1 = 1", "-1", "pink"),
            ("d = 6", "mu=+1", "1 * 1 = 1", "+1", "mint"),
        ]
        for idx, (dv, mv, sq, contrib, tn) in enumerate(items):
            ry = cy2 + 6 + idx * 54
            g.rect(672, ry, 516, 44, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["border"], stroke_width=1.2, rx=9)
            C.add_rich_text_in(g, 688, ry + 12, 84, dv, size=16.0, bold=True, color=C.TEXT, latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, 774, ry + 12, 108, mv, size=15.5, color=C.TONES[tn]["text"], latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, 888, ry + 12, 148, sq, size=15.5, color=C.TEXT_SUB, latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, 1068, ry + 12, 100, contrib, size=16.5, bold=True, color=C.TONES[tn]["text"], align="right", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, 672, cy2 + 336, 516, "合计：36 - 9 - 4 + 0 - 1 + 1 = 23（完全精确！）", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s27-call", 64, 598, 1152, 56, "直观理解：先加全盘 36 点，扣掉 2 和 3 的倍数后，6 的倍数被多扣了一次，再由 mu(6)=+1 加回！", tone="sky", size=18.0)
    save_slide(s, 27, "gcd_grid_visual")

    # 28 P2522 statement
    s = make_slide(28, "08 · 母题二 P2522", "洛谷 P2522《Problem b》：二维矩形内多组互质查询")
    with s.group("s28-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 620, 420, "1", "题目要求与规模", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s28-f1", r"\sum_{x=a}^{b}\sum_{y=c}^{d} \big[\gcd(x, y) = k\big]", 92, cy + 12, 564, 86, size=19.5, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 116, 564, [
            "多组查询：T <= 50,000。",
            "坐标范围：1 <= a <= b <= 50,000，1 <= c <= d <= 50,000。",
            "目标最大公约数：1 <= k <= 50,000。",
            "直接二维循环每次 2.5e9，必须预处理 + O(sqrt(n)) 查询。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
        cy2 = card_with_badge(g, 708, 152, 508, 420, "2", "破局两板斧", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 742, cy2 + 24, 440, 88, "第一斧：二维容斥拆矩形", subtitle="拆成 4 个 (1,1) 前缀矩形", tone="violet")
        C.add_arrow_in(g, 962, cy2 + 116, 962, cy2 + 150, color=C.TONES["mint"]["strong"], width=2.6)
        C.add_flow_node_in(g, 742, cy2 + 156, 440, 88, "第二斧：同除 k + 整除分块", subtitle="4 次 calc()，各约 440 段", tone="mint")
        C.add_rich_text_in(g, 742, cy2 + 272, 440, "50000 * 4 * 400 约 8e7 级别，\n轻松稳过 1 秒时限。", size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)
    C.add_callout(s, "s28-call", 64, 596, 1152, 56, "注意边界：如果 a - 1 或 c - 1 小于 k，整数除法自动得 0，calc 直接返回 0。", tone="amber", size=18.0)
    save_slide(s, 28, "p2522_stmt")

    # 29 P2522 2D Inclusion-Exclusion diagram
    s = make_slide(29, "08 · 母题二 P2522", "二维前缀和容斥图解：四象限加减精确还原 [a,b] x [c,d]")
    with s.group("s29-vis", bounds=Rect(64, 150, 1152, 430)) as g:
        C.add_card_in(g, 64, 150, 1152, 430, tone="white", radius=16)
        # Disjoint 4-quadrant diagram (zero partial overlaps)
        ox, oy, rw, rh = 116.0, 210.0, 380.0, 280.0
        # Top-left strip (subtracted once)
        g.rect(ox, oy, 140, 172, fill=C.TONES["pink"]["fill"], stroke=C.TONES["pink"]["strong"], stroke_width=1.6, rx=2)
        # Bottom-right strip (subtracted once)
        g.rect(ox + 140, oy + 172, 240, 108, fill=C.TONES["pink"]["fill"], stroke=C.TONES["pink"]["strong"], stroke_width=1.6, rx=2)
        # Bottom-left overlap (added back once)
        g.rect(ox, oy + 172, 140, 108, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["strong"], stroke_width=2.0, rx=2)
        # Top-right target box [a,b]x[c,d]
        g.rect(ox + 140, oy, 240, 172, fill=C.TONES["violet"]["fill"], stroke=C.TONES["violet"]["strong"], stroke_width=2.8, rx=2)
        C.add_rich_text_in(g, ox + 150, oy + 68, 220, "目标区\n[a, b] x [c, d]", size=19.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.3)
        C.add_rich_text_in(g, ox + 10, oy + 76, 120, "- calc(n0, m1)", size=14.5, bold=True, color=C.TONES["pink"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, ox + 150, oy + 218, 220, "- calc(n1, m0)", size=15.0, bold=True, color=C.TONES["pink"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, ox + 4, oy + 218, 132, "+ calc(n0, m0)", size=14.0, bold=True, color=C.TONES["mint"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, ox + 130, oy - 26, 20, "a", size=15.0, bold=True, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, ox + 370, oy - 26, 20, "b", size=15.0, bold=True, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, ox - 28, oy + 162, 22, "c", size=15.0, bold=True, color=C.TEXT_MUTED, align="right", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, ox - 28, oy + 2, 22, "d", size=15.0, bold=True, color=C.TEXT_MUTED, align="right", latin_font=C.F_CODE, leading=1.0)
        # Right formula breakdown
        C.add_rich_text_in(g, 552, 202, 624, "先除 k 得到四个边界坐标：", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_formula(s, "s29-f1", r"n_1 = \lfloor b/k \rfloor,\; m_1 = \lfloor d/k \rfloor,\; n_0 = \lfloor (a-1)/k \rfloor,\; m_0 = \lfloor (c-1)/k \rfloor", 548, 244, 640, 74, size=18.5, color=C.PRIMARY_DARK)
        C.add_formula(s, "s29-f2", r"\mathrm{ans} = \mathrm{calc}(n_1, m_1) - \mathrm{calc}(n_0, m_1) - \mathrm{calc}(n_1, m_0) + \mathrm{calc}(n_0, m_0)", 548, 340, 640, 76, size=17.5, color=C.TONES["mint"]["text"])
        C.add_card_in(g, 552, 438, 628, 102, tone="amber", radius=12)
        C.add_rich_text_in(g, 574, 456, 584, "易错警告：一定是 (a - 1) / k 而不是 a / k - 1！\n例：a = 2, k = 1 时 (2-1)/1 = 1；若写成 a=1, k=2 则 a/k-1 = -1 直接出错！", size=16.5, color=C.TONES["amber"]["text"], leading=1.45)
    C.add_callout(s, "s29-call", 64, 598, 1152, 56, "左下角 (n0, m0) 被减了两次，最后必须加回来一次——与二维前缀和完全同构！", tone="sky", size=18.5)
    save_slide(s, 29, "p2522_ie_visual")

    # 30-33 P2522 code slides (4 crisp pages)
    add_code_slide(
        30, "08 · 母题二 P2522", "P2522 代码实现 (1/4)：头文件与欧拉筛前半段", "p2522_code_1",
        P2522_CODE, "p2522.cpp", 1, 16, [8, 10, 13, 15, 16],
        "初始化要点",
        [
            "Maxn 设为 50000，全局静态数组自动清零。",
            "mu[1] = 1 是整个莫比乌斯函数的递归起点。",
            "遇到未标记合数即为质数，mu[i] = -1。",
        ],
        "为什么不用埃氏筛？",
        "埃氏筛会对同一个合数重复赋值，而欧拉筛确保每个合数仅由最小质因子访问恰好 1 次，严格 O(n)。",
        "把筛法封装成独立函数 sieve(Maxn)，所有多测共享同一张 preMu 前缀和表。", "sky",
    )
    add_code_slide(
        31, "08 · 母题二 P2522", "P2522 代码实现 (2/4)：欧拉筛三分支与前缀和", "p2522_code_2",
        P2522_CODE, "p2522.cpp", 18, 33, [21, 23, 24, 26, 28, 33],
        "三分支逻辑核对",
        [
            "i * p > n 立刻 break，防止数组越界。",
            "i % p == 0 说明 p 至少出现两次：mu = 0 并 break。",
            "否则 p 是新质因子：mu[i * p] = -mu[i]。",
            "最后一行累加 preMu[i] 供分块 O(1) 查询。",
        ],
        "防溢出提示",
        "此处 n = 50000，i * p 最大仅 50000 级（break 拦住）；若 n 更大可写 if (1LL * i * p > n) break;。",
        "记住口诀：整除给 0 快 break，互质取负继续筛！", "violet",
    )
    add_code_slide(
        32, "08 · 母题二 P2522", "P2522 代码实现 (3/4)：二维整除分块 calc()", "p2522_code_3",
        P2522_CODE, "p2522.cpp", 35, 50, [37, 39, 42, 44, 45, 47],
        "二维分块 4 行核心",
        [
            "先判 n <= 0 || m <= 0 直接返回 0。",
            "交换保证 n <= m，简化循环上界。",
            "r = min(n / qn, m / qm) 精确取交集右端。",
            "s * qn * qm 必须先升为 ll 防溢出！",
        ],
        "类型提升细节",
        "s 声明为 ll，故 s * qn * qm 从左到右按 64 位乘法计算，n=m=50000 时最大 2.5e9 安全。",
        "若把 qn * qm 放在前面且二者为 int，当 n=m=50000 时仍易在更大范围题目爆 int！", "mint",
    )
    add_code_slide(
        33, "08 · 母题二 P2522", "P2522 代码实现 (4/4)：多测主函数与四象限容斥", "p2522_code_4",
        P2522_CODE, "p2522.cpp", 53, 68, [54, 60, 61, 62, 63],
        "主流程核对",
        [
            "开头只调用 1 次 sieve(Maxn)。",
            "每组询问先除 k 得到 n1, m1, n0, m0。",
            "一行二维容斥加减得出最终答案。",
        ],
        "实测结果",
        "样例 (2,5,1,5,1) 输出 14；(1,5,1,5,2) 输出 3。与 Python 暴力双重循环完全一致！",
        "使用 ios::sync_with_stdio(false) + '\\n'，避免 50000 组 I/O 超时。", "amber",
    )

    # 34 P2522 trace
    s = make_slide(34, "08 · 母题二 P2522", "样例手推：a=2, b=5, c=1, d=5, k=1 -> 输出 14")
    headers = ["调用项", "参数 (n, m)", "分块计算明细 (preMu[r]-preMu[l-1]) * qn * qm", "返回值"]
    rows_t = [
        ["+ calc(n1, m1)", "(5, 5)", "1*25 + (-1)*4 + (-1)*1 + (-1)*1", "19"],
        ["- calc(n0, m1)", "(1, 5)", "l=1: mu(1)=1, qn=1, qm=5 -> 1*1*5", "5"],
        ["- calc(n1, m0)", "(5, 0)", "m <= 0 直接返回 0", "0"],
        ["+ calc(n0, m0)", "(1, 0)", "m <= 0 直接返回 0", "0"],
    ]
    with s.group("s34-tbl", bounds=Rect(64, 158, 1152, 268)) as _gt:
        C.add_table_in(_gt, 64, 158, 1152, 268, headers, rows_t, [220, 170, 602, 160],
                    header_size=18.5, cell_size=17.5, aligns=["center", "center", "left", "center"],
                    col_code={0, 1, 3}, row_tones=["mint", "pink", None, None])
    with s.group("s34-box", bounds=Rect(64, 448, 1152, 128)) as g:
        C.add_card_in(g, 64, 448, 1152, 128, tone="mint", radius=16)
        C.add_rich_text_in(g, 92, 470, 1096, "最终容斥：ans = 19 - 5 - 0 + 0 = 14", size=22.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 514, 1096, "注：calc(5, 5) 中 d=1 贡献 +25，d=2 贡献 -4，d=3 贡献 -1，d=4 贡献 0，d=5 贡献 -1，共 19。", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s34-call", 64, 598, 1152, 56, "手推小技巧：写完代码一定拿 5x5 网格手算一次，立刻能抓出 (a-1)/k 和符号正负错！", tone="mint", size=18.0)
    save_slide(s, 34, "p2522_trace")

    # 35 P2522 complexity
    s = make_slide(35, "08 · 母题二 P2522", "P2522 复杂度账本：为什么 50,000 组查询稳过？")
    with s.group("s35-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "时间复杂度拆分", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s35-f1", r"O(N) + O\!\left(T \cdot \sqrt{\min(b, d)}\right)", 92, cy + 16, 504, 84, size=22.0, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 118, 504, [
            "预处理 N = 50,000，仅需 ~0.001 秒。",
            "单次 calc(50000, 50000) 至多约 440 段。",
            "最坏情况 T=50,000, k=1 时总循环次数可控。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "空间与进阶优化", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 12, 516, [
            "空间仅 4 个长度为 50,005 的 int/bool 数组（< 1 MB）。",
            "若题目询问固定 k = 1 且多测，",
            "还可提前把常用块结果缓存加速。",
            "本题用 int preMu 即可，不会爆 32 位！",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 710, 488, 440, 46, "内存占用 < 1 MB  ·  50,000 组稳过", tone="violet", size=16.5)
    C.add_callout(s, "s35-call", 64, 596, 1152, 56, "注意：若 T 很大且值域达 10^{7}，循环内应避免 64 位除法（改用 unsigned 或预处理）。", tone="amber", size=18.0)
    save_slide(s, 35, "p2522_complexity")

    # 36 P1829 statement
    s = make_slide(36, "09 · 母题三 P1829", "洛谷 P1829《Crash 的数字表格》：LCM 求和反演")
    with s.group("s36-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 620, 420, "1", "题目要求（答案对 20101009 取模）", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s36-f1", r"\sum_{i=1}^{n}\sum_{j=1}^{m} \mathrm{lcm}(i, j) \pmod{20101009}", 88, cy + 12, 572, 86, size=19.5, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 118, 564, [
            "数据规模：1 <= n, m <= 10^{7}（单组询问）。",
            "核心突破口：lcm(i, j) = i * j / gcd(i, j)。",
            "模数 20101009 是质数，取模减法记得 + MOD！",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        cy2 = card_with_badge(g, 708, 152, 508, 420, "2", "样例 n = 4, m = 5 手核", tone="mint", accent_top=C.TONES["mint"]["strong"])
        gx0, gy0, cs, gap = 758.0, cy2 + 28, 60.0, 6.0
        for r in range(1, 5):
            C.add_rich_text_in(g, gx0 - 28, gy0 + (r - 1) * (cs - 8 + gap) + 14, 22, str(r), size=14.5, color=C.TEXT_MUTED, align="right", latin_font=C.F_CODE, leading=1.0)
            for c in range(1, 6):
                if r == 1:
                    C.add_rich_text_in(g, gx0 + (c - 1) * (cs + gap), gy0 - 22, cs, str(c), size=14.5, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
                lv = math.lcm(r, c)
                bx = gx0 + (c - 1) * (cs + gap)
                by = gy0 + (r - 1) * (cs - 8 + gap)
                g.rect(bx, by, cs, cs - 8, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["border"], stroke_width=1.4, rx=7)
                C.add_rich_text_in(g, bx, by + 16, cs, str(lv), size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, 736, gy0 + 242, 452, "全部 20 格之和 = 122", size=18.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s36-call", 64, 598, 1152, 56, "看到 lcm(i, j) 第一步永远是写成 i * j / gcd(i, j)，再枚举 d = gcd(i, j)！", tone="violet", size=18.5)
    save_slide(s, 36, "p1829_stmt")
