"""Slides 37-46 for Lecture 61 (莫比乌斯反演与整除分块)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P1829_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part4() -> None:
    # 37 P1829 derivation 1/2
    s = make_slide(37, "09 · 母题三 P1829", "P1829 推导 (1/2)：提出 gcd(i, j) = d")
    with s.group("s37-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "lcm 改写为 gcd", r"\sum_{i=1}^{n}\sum_{j=1}^{m} \frac{i \cdot j}{\gcd(i, j)}", "sky"),
            ("2", "按 d = gcd(i, j) 分类", r"= \sum_{d=1}^{\min(n,m)} \sum_{i=1}^{n}\sum_{j=1}^{m} \frac{i \cdot j}{d} \, [\gcd(i,j)=d]", "violet"),
            ("3", "令 i = d i', j = d j'", r"= \sum_{d=1}^{\min(n,m)} d \sum_{i'=1}^{\lfloor n/d \rfloor}\sum_{j'=1}^{\lfloor m/d \rfloor} i' j' \, [\gcd(i',j')=1]", "amber"),
            ("4", "定义内层子问题 F", r"= \sum_{d=1}^{\min(n,m)} d \cdot F\!\left(\left\lfloor\frac{n}{d}\right\rfloor,\left\lfloor\frac{m}{d}\right\rfloor\right)", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 88, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 44, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 27, 270, desc, size=19.5, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s37-f{idx}", tex, 424, ry + 4, 772, 80, size=20.0, color=C.TONES[tn]["text"])
    C.add_callout(s, "s37-call", 64, 598, 1152, 56, "这一步最关键：i*j/d 代入 (d*i')*(d*j')/d 后恰好只剩一个 d 提在最外层！", tone="sky", size=18.0)
    save_slide(s, 37, "p1829_derive_1")

    # 38 P1829 derivation 2/2
    s = make_slide(38, "09 · 母题三 P1829", "P1829 推导 (2/2)：内层 F(n', m') 的莫反化简")
    with s.group("s38-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "代入互质莫反公式", r"F(n', m') = \sum_{i=1}^{n'}\sum_{j=1}^{m'} i j \sum_{k \mid \gcd(i,j)} \mu(k)", "sky"),
            ("2", "提 k 并令 i=ka, j=kb", r"= \sum_{k=1}^{\min(n',m')} \mu(k) \cdot k^2 \sum_{a=1}^{\lfloor n'/k \rfloor} a \sum_{b=1}^{\lfloor m'/k \rfloor} b", "violet"),
            ("3", "记 S(x) = x(x+1)/2", r"= \sum_{k=1}^{\min(n',m')} \big(k^2 \mu(k)\big) \cdot S\!\left(\left\lfloor\frac{n'}{k}\right\rfloor\right) S\!\left(\left\lfloor\frac{m'}{k}\right\rfloor\right)", "amber"),
            ("4", "预处理前缀和 pre[k]", r"\mathrm{pre}[r] = \sum_{k=1}^{r} k^2 \mu(k) \pmod{\mathrm{MOD}}", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 88, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 44, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 27, 270, desc, size=19.5, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s38-f{idx}", tex, 424, ry + 4, 772, 80, size=19.5, color=C.TONES[tn]["text"])
    C.add_callout(s, "s38-call", 64, 598, 1152, 56, "注意细节：i=ka, j=kb 相乘产生一个 k^2，所以前缀和数组存的是 k^2 * mu(k)！", tone="mint", size=18.0)
    save_slide(s, 38, "p1829_derive_2")

    # 39 Two-layer blocking diagram
    s = make_slide(39, "09 · 母题三 P1829", "双层整除分块架构图：外层 O(sqrt(n)) × 内层 O(sqrt(n/d))")
    with s.group("s39-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_flow_node_in(g, 100, 214, 290, 116, "预处理 O(n)", subtitle="筛 mu 并算 i^2 mu(i) 前缀", tone="violet")
        C.add_arrow_in(g, 396, 272, 466, 272, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 472, 214, 310, 116, "外层整除分块", subtitle="枚举 d 段 * calcF(qn, qm)", tone="sky")
        C.add_arrow_in(g, 788, 272, 858, 272, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_flow_node_in(g, 864, 214, 316, 116, "内层整除分块 calcF", subtitle="枚举 k 段 * S(qn) * S(qm)", tone="mint")
        C.add_card_in(g, 100, 382, 1080, 150, tone="amber", radius=14)
        C.add_rich_text_in(g, 128, 404, 1024, "复杂度积分估算：两层整除分块竟然也是线性以内！", size=19.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_formula(s, "s39-f1", r"\sum_{l} \sqrt{\frac{n}{l}} \;\approx\; O\!\left(n^{3/4}\right) \;\ll\; O(n)", 200, 446, 880, 72, size=19.5, color=C.TEXT)
    C.add_callout(s, "s39-call", 64, 598, 1152, 56, "对于 n = 10^{7}，n^{3/4} 仅约 1.7e5，真正的瓶颈其实只有欧拉筛的 O(n) 预处理！", tone="mint", size=18.0)
    save_slide(s, 39, "p1829_two_layer")

    # 40-42 P1829 code slides (dual + single)
    add_dual_code_slide(
        40, "09 · 母题三 P1829", "P1829 代码实现 (1/3)：欧拉筛与加权前缀和", "p1829_code_1",
        P1829_CODE, "p1829.cpp", 1, 12, [5, 10, 12],
        20, 32, [25, 29, 31],
        "数组空间估算：Maxn = 10^{7} 下 isComp 10MB、mu 40MB、pre 40MB，primes 约 4MB，总计约 94MB。", "violet",
    )
    add_dual_code_slide(
        41, "09 · 母题三 P1829", "P1829 代码实现 (2/3)：加权前缀与 calcF()", "p1829_code_2",
        P1829_CODE, "p1829.cpp", 34, 44, [36, 37, 38, 43],
        45, 58, [51, 53, 54, 55],
        "写模意义减法永远记得 + MOD 后再 % MOD，防止 (pre[r] - pre[l - 1]) 出现负数！", "sky",
    )
    add_code_slide(
        42, "09 · 母题三 P1829", "P1829 代码实现 (3/3)：主函数与外层整除分块", "p1829_code_3",
        P1829_CODE, "p1829.cpp", 63, 78, [68, 69, 71, 73, 75, 76],
        "主函数核对",
        [
            "交换保证 n <= m，仅筛到 n 节省时间！",
            "sumSeq(r) - sumSeq(l - 1) 算出本段 d 之和。",
            "乘 calcF(qn, qm) 并即时取模。",
        ],
        "实测验证",
        "输入 4 5，输出 122（与 4x5 LCM 矩阵全部 20 格之和 122 完全一致！）。",
        "注意：(mu[i] + MOD) % MOD 让 mu[i] = -1 在取模域里变成 MOD - 1，避免负数污染。", "mint",
    )

    # 43 Pitfalls 1/2 (h=192, 2 spacious rows)
    s = make_slide(43, "10 · 易错避坑", "莫反与整除分块四大坑 (1/2)：除零与负数取模")
    with s.group("s43-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "1", "l 大于 k 时商 q = 0，直接除零 RE",
            [
                ("触发原因", "n > k 时仍继续跑\n到 l = k + 1", "slate"),
                ("错误写法", "for (l = 1; l <= n;)\n  r = k / (k / l);", "pink"),
                ("正确写法", "lim = min(n, k);\nr = min(lim, k / q);", "mint"),
                ("自检口诀", "先定 lim 防除零，\nr 再取 min 防越界", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "2", "模意义前缀和相减出现负数",
            [
                ("触发原因", "mu[i] 含 -1，\npre[r] < pre[l-1]", "slate"),
                ("错误写法", "s = (pre[r] -\n  pre[l - 1]) % MOD;", "pink"),
                ("正确写法", "s = (pre[r] -\n  pre[l-1] + MOD) % MOD;", "mint"),
                ("自检口诀", "C++ 取模保留负号，\n相减必加 MOD", "amber"),
            ],
        )
    C.add_callout(s, "s43-call", 64, 598, 1152, 56, "这两条占据了莫反题考场 WA / RE 的七成以上，写完代码第一时间核查！", tone="pink", size=18.5)
    save_slide(s, 43, "pitfalls_1")

    # 44 Pitfalls 2/2 (h=192, 2 spacious rows)
    s = make_slide(44, "10 · 易错避坑", "莫反与整除分块四大坑 (2/2)：溢出与欧拉筛")
    with s.group("s44-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "3", "int 相乘直接溢出（尤其是 i * i * mu[i]）",
            [
                ("触发原因", "i 达 10^{7} 时\ni * i 爆 int / ll", "slate"),
                ("错误写法", "pre[i] = pre[i-1]\n  + i * i * mu[i];", "pink"),
                ("正确写法", "1LL * i * i % MOD\n  * (mu[i] + MOD) % MOD", "mint"),
                ("自检口诀", "每乘一步立刻取模，\n开头必挂 1LL", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "4", "欧拉筛漏写 mu[1] = 1 或 i % p == 0 漏 break",
            [
                ("触发原因", "漏初值全表为 0；\n漏 break 复杂度退化", "slate"),
                ("错误写法", "if (i % p == 0)\n  mu[i * p] = 0;", "pink"),
                ("正确写法", "mu[1] = 1;\nif (i % p == 0) { ... break; }", "mint"),
                ("自检口诀", "初值 mu[1]=1，\n整除赋 0 立刻 break", "amber"),
            ],
        )
    C.add_callout(s, "s44-call", 64, 598, 1152, 56, "多测前务必先算清最大数据范围，把 1LL、% MOD 和边界 0 一次性检查到位。", tone="amber", size=18.5)
    save_slide(s, 44, "pitfalls_2")

    # 45 Summary matrix
    s = make_slide(45, "11 · 知识总复盘", "莫比乌斯反演 × 整除分块 实战决策速查表")
    headers = ["题目特征", "首选变形公式", "前缀和预处理", "单组时间"]
    rows_t = [
        ["sum floor(n / i) 或 k % i", "r = min(lim, k / (k / l))", "无（等差求和）", "O(sqrt(n))"],
        ["sum [gcd(i, j) = k]", "calc(n / k, m / k)", "preMu[i] = sum mu[i]", "O(sqrt(n))"],
        ["sum [a..b]x[c..d] 互质", "4 次二维前缀矩形容斥", "preMu[i] = sum mu[i]", "O(sqrt(n))"],
        ["sum lcm(i, j)", "提 d + 内层 k^2 mu(k)", "pre[i] = sum i^2 mu[i]", "O(n^{3/4})"],
    ]
    with s.group("s45-tbl", bounds=Rect(64, 158, 1152, 316)) as _gt:
        C.add_table_in(_gt, 64, 158, 1152, 316, headers, rows_t, [290, 360, 310, 192],
                    header_size=19.0, cell_size=17.5, aligns=["left", "center", "center", "center"],
                    col_code={1, 2, 3}, row_tones=["sky", "mint", None, "violet"])
    with s.group("s45-bot", bounds=Rect(64, 496, 1152, 82)) as _gc:
        C.add_card_in(_gc, 64, 496, 1152, 82, tone="sky", radius=14)
    with s.group("lbl-tmp", bounds=Rect(64, 434, 1152, 160)) as _gl:
        C.add_rich_text_in(_gl, 96, 514, 1088, "万能解题四步：1. 写暴力求和式  ->  2. 代入 [gcd=1] = sum mu(d)  ->  3. 交换求和提变量  ->  4. 前缀和 + 整除分块", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s45-call", 64, 598, 1152, 56, "这一讲打通了省选数论的第一道大门，后续杜教筛与 Min25 筛都是在此基础上的亚线性扩展。", tone="mint", size=18.0)
    save_slide(s, 45, "summary")

    # 46 Homework & next lecture
    s = make_slide(46, "12 · 课后训练", "推荐巩固题单与下一讲预告")
    with s.group("s46-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "阶梯练习题单（从易到难）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 10, 504, [
            "入门：洛谷 P2261《余数求和》（1D 整除分块）。",
            "巩固：洛谷 P2522《Problem b》（2D 容斥 + 分块）。",
            "进阶：洛谷 P3455《ZAP-Queries》（互质对）。",
            "挑战：洛谷 P1829《Crash 的数字表格》（LCM）。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 118, 488, 452, 46, "必做目标：手写闭眼默写出整除分块", tone="sky", size=16.5)
        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "下一讲预告：第 62 讲", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 12, 516, "DP 优化 I：\n单调队列、斜率优化与四边形不等式", size=22.0, bold=True, color=C.TONES["violet"]["text"], leading=1.45)
        C.add_bullets_in(g, 672, cy2 + 114, 516, [
            "多重背包 O(nW) 单调队列满血优化。",
            "斜率优化 CHT 与凸包直尺几何直觉。",
            "决策单调性、四边形不等式与分治求解。",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=12)
    C.add_callout(s, "s46-call", 64, 598, 1152, 56, "学完本讲建议立刻手打一遍 P2261 与 P2522，把整除分块模板练成肌肉记忆！", tone="mint", size=18.5)
    save_slide(s, 46, "homework")
