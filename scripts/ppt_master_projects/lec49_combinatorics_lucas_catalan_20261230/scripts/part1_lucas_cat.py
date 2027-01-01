"""Lecture 49 Part 1 (Pages 1-14): Cover, Lucas theorem, P3807, Catalan, reflection, P1641."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 49 讲",
        title_lines=["Lucas 定理、卡特兰", "与斯特林数"],
        subtitle_en="Lucas · Catalan · Stirling · Derangement",
        intro="把大组合数拆进 p 进制，用折线翻折一眼看穿卡特兰，再用斯特林数统一划分子集。",
        tags=[("Lucas 定理", "sky"), ("折线翻折法", "mint"), ("斯特林与错排", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 424, "核心视觉：卡特兰折线翻折双射", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        # Complete n=4 reflection path shifted cleanly inside 5x5 grid
        ox, oy, step = 842.0, 206.0, 48.0
        for i in range(6):
            g.line(ox + i * step, oy, ox + i * step, oy + 5 * step, stroke=C.LINE, stroke_width=1.2)
            g.line(ox, oy + i * step, ox + 5 * step, oy + i * step, stroke=C.LINE, stroke_width=1.2)
        def gp2(gx: float, gy: float) -> tuple[float, float]:
            return ox + gx * step, oy + (5 - gy) * step
        g.line(gp2(0,0)[0], gp2(0,0)[1], gp2(4,4)[0], gp2(4,4)[1], stroke=C.PRIMARY, stroke_width=1.8, dash="5,4")
        g.line(gp2(0,1)[0], gp2(0,1)[1], gp2(4,5)[0], gp2(4,5)[1], stroke=C.TONES["pink"]["strong"], stroke_width=2.2)
        pre = [gp2(0,0), gp2(1,0), gp2(1,1), gp2(1,2)]
        tail = [gp2(1,2), gp2(2,2), gp2(3,2), gp2(3,3), gp2(3,4), gp2(4,4)]
        ref = [gp2(1,2), gp2(1,3), gp2(1,4), gp2(2,4), gp2(3,4), gp2(3,5)]
        for i in range(len(pre)-1):
            g.line(pre[i][0], pre[i][1], pre[i+1][0], pre[i+1][1], stroke=C.TONES["pink"]["strong"], stroke_width=2.8)
        for i in range(len(tail)-1):
            g.line(tail[i][0], tail[i][1], tail[i+1][0], tail[i+1][1], stroke=C.TONES["amber"]["strong"], stroke_width=2.4, dash="5,4")
        for i in range(len(ref)-1):
            g.line(ref[i][0], ref[i][1], ref[i+1][0], ref[i+1][1], stroke=C.TONES["mint"]["strong"], stroke_width=2.8)
        g.circle(gp2(0,0)[0], gp2(0,0)[1], 4.5, fill=C.PRIMARY, stroke="#FFFFFF", stroke_width=1.2)
        g.circle(gp2(1,2)[0], gp2(1,2)[1], 5.5, fill=C.TONES["pink"]["strong"], stroke="#FFFFFF", stroke_width=1.5)
        g.circle(gp2(4,4)[0], gp2(4,4)[1], 4.5, fill=C.TONES["amber"]["strong"], stroke="#FFFFFF", stroke_width=1.2)
        g.circle(gp2(3,5)[0], gp2(3,5)[1], 4.5, fill=C.TONES["mint"]["strong"], stroke="#FFFFFF", stroke_width=1.2)
        C.add_rich_text_in(g, gp2(4,4)[0]+8, gp2(4,4)[1]-10, 56, "(n,n)", size=13.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, gp2(3,5)[0]+8, gp2(3,5)[1]-12, 92, "(n-1,n+1)", size=13.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, gp2(0,1)[0]-64, gp2(0,1)[1]-10, 62, "y=x+1", size=13.5, bold=True, color=C.TONES["pink"]["text"], align="right", leading=1.0)
        C.add_rich_text_in(g, 836, 466, 280, "越界尾巴镜像翻到 y = x + 1 另一侧", size=15.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_card_in(g, 768, 496, 416, 76, tone="sky", radius=14)
        C.add_rich_text_in(g, 778, 514, 396, "**C_{n} = C(2n,n) - C(2n,n-1) = C(2n,n)/(n+1)**", size=15.5, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=40, leading=1.0)
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _slide_02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 49 讲路线：组合计数四大核心工具")
    cards = [
        ("1", "Lucas 定理", "sky", ["小质数 p 阶乘逆元失效", "p 进制拆分组合数直觉", "二项式定理严格证明", "母题：P3807《Lucas》"]),
        ("2", "卡特兰数", "mint", ["三大等价公式与数列", "网格折线翻折几何双射", "5 大经典等价模型", "母题：P1641《生成串》"]),
        ("3", "斯特林数", "violet", ["第一类：圆排列/轮换", "第二类：非空子集划分", "容斥 O(k log n) 通项", "幂转下降幂恒等式"]),
        ("4", "错排与全局", "amber", ["错位排列 D_{n} 双分支", "十二重计数法 8 格地图", "大模数实战路线总览", "避坑双页与手算小表"]),
    ]
    cw, ch, gap = 270.0, 396.0, 24.0
    for idx, (num, title, tone, items) in enumerate(cards):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s2-c{idx}", bounds=Rect(x, 162, cw, ch)) as g:
            by = M.card_with_badge(g, x, 162, cw, ch, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 20, by + 12, cw - 40, items, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            M.pill_tag(g, x + cw / 2.0, 514, 180, 38, ["大数取模", "几何双射", "集合划分", "全景串联"][idx], tone=tone, size=16.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "学组合数不靠死背：**每个公式背后都有一个能画在草稿纸上的几何故事！**", tone="sky", size=19.0)
    M.save_slide(s, 2, "roadmap")


def _slide_03_inv_fail() -> None:
    s = M.make_slide(3, "02 · Lucas 定理", "为什么常规阶乘逆元会失效？")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "×", "常规方法：`fac[n] · inv[m] · inv[n-m]`", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 10, 512, [
            "前提 1：`n` 要能存进数组（如 `n <= 10^{6}`）。",
            "前提 2：分母 `m!(n-m)!` **不能被模数 `p` 整除**！",
            "一旦 **`n >= p`**（哪怕 `p = 5`）：\n`fac[5] = 120 == 0 (mod 5)` → **逆元根本不存在！**",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=15)
        C.add_card_in(g, 88, 450, 512, 102, tone="pink", radius=12)
        C.add_rich_text_in(g, 110, 468, 468, "**反例**：算 `C(6, 2) mod 5 = 15 mod 5 = 0`；\n`C(5, 5) mod 5 = 1`，但 `fac[5] % 5 == 0`，分子分母的 `5` **必须先约掉！**", size=16.5, color=C.TONES["pink"]["text"], leading=1.38)

    with s.group("s3-r", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "√", "Lucas 定理适用场景（`n` 大 `p` 小质数）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 680, by + 10, 512, [
            "`n, m` 可达 **`10^{18}`**，远超数组容量。",
            "模数 `p` 是**较小质数**（通常 `p <= 10^{5}`，能预处理 `fac[0..p-1]`）。",
            "把 `n, m` 按 `p` 进制逐位拆开，**每一位都在 `[0, p - 1]` 范围内**，逆元 100% 存在！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=15)
        C.add_card_in(g, 680, 450, 512, 102, tone="sky", radius=12)
        C.add_rich_text_in(g, 702, 468, 468, "**顺便预告**：若 `p` 是**合数**怎么办？\n请见第 71 讲 **exLucas（扩展卢卡斯）**（CRT + 剥离素因子幂 p1^{c1}）。", size=16.5, color=C.PRIMARY_DARK, leading=1.38)
    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "判断标准：**`n < p`** 直接阶乘逆元；**`n >= p` 且 `p` 为小质数** 立刻上 Lucas！", tone="sky", size=18.5)
    M.save_slide(s, 3, "inv_fail")


def _slide_04_lucas_intuit() -> None:
    s = M.make_slide(4, "02 · Lucas 定理", "Lucas 定理：把大组合数拆成 p 进制各位相乘")
    with s.group("s4-top", bounds=Rect(64, 150, 1152, 156)) as g:
        C.add_card_in(g, 64, 150, 1152, 156, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 166, 1096, "**Lucas 定理**（设 `p` 为质数，非负整数 `n, m`）：", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_card_in(g, 160, 204, 960, 88, tone="mint", radius=14)
    C.add_formula(
        s, "s4-lucas-f",
        r"\binom{n}{m} \equiv \binom{n \bmod p}{m \bmod p} \cdot \binom{\lfloor n / p \rfloor}{\lfloor m / p \rfloor} \pmod{p}",
        172, 208, 936, 80, size=22.5, color=C.TONES["mint"]["text"], align="center",
        preview_text="C(n, m) == C(n mod p, m mod p) * C(n/p, m/p) (mod p)",
    )

    with s.group("s4-viz", bounds=Rect(64, 322, 1152, 254)) as g:
        C.add_card_in(g, 64, 322, 1152, 254, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 344, 1096, "例子：`C(13, 6) mod 5` → 先把 13 与 6 写成 **5 进制**！", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_array_strip_in(g, 130, 404, ["2", "3"], cell_w=86, cell_h=50, gap=14, tones=["sky", "sky"], indices=["×5", "×1"], val_size=20.0)
        C.add_rich_text_in(g, 104, 464, 240, "n = 13 = (23)_{5}", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_array_strip_in(g, 410, 404, ["1", "1"], cell_w=86, cell_h=50, gap=14, tones=["violet", "violet"], indices=["×5", "×1"], val_size=20.0)
        C.add_rich_text_in(g, 384, 464, 240, "m = 6 = (11)_{5}", size=17.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 622, 429, 678, 429, color=C.PRIMARY, width=2.6)
        C.add_card_in(g, 694, 392, 496, 152, tone="mint", radius=14)
        C.add_rich_text_in(g, 718, 408, 448, "逐位算组合数相乘并验算（`1716 mod 5 = 1`）：", size=16.8, bold=True, color=C.TEXT, align="center", leading=1.0)
    C.add_formula(s, "s4-ex-f", r"\binom{13}{6} \equiv \binom{2}{1}\binom{3}{1} = 6 \equiv 1 \pmod 5", 704, 446, 476, 84, size=18.0, color=C.TEXT)
    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "漂亮推论：**只要 `m` 的某一位 `p` 进制大于 `n` 的对应位，整个 `C(n, m) == 0 (mod p)`**（`C(a, b) = 0`）！", tone="amber", size=18.0)
    M.save_slide(s, 4, "lucas_intuit")


def _slide_05_lucas_proof() -> None:
    s = M.make_slide(5, "02 · Lucas 定理", "3 步严格证明：全靠质数下的“新生之梦”")
    steps = [
        ("1", "质数二项式展开", "sky", "质数 `p` 满足 `p | C(p, i)`（`1 ≤ i ≤ p-1`），\n二项式中间项全部 `mod p` 归零：", r"(1 + x)^p \equiv 1 + x^p \pmod p", 18.0, 82),
        ("2", "按 p 进制拆分 n", "violet", "记 `n = q·p + r`（`0 ≤ r < p`），\n代入上式把幂次拆成高低两段：", r"\begin{aligned}(1+x)^n &\equiv (1+x^p)^q (1+x)^r \\ &= \sum \binom{q}{a} x^{ap} \sum \binom{r}{b} x^b\end{aligned}", 15.0, 136),
        ("3", "对比 x^{m} 系数", "mint", "令 `m = s·p + t`（`0 ≤ t < p`），\n因 `0 ≤ b < p` 唯一对应 `a=s, b=t`：", r"\binom{n}{m} \equiv \binom{q}{s}\binom{r}{t} \pmod p", 18.0, 86),
    ]
    cw, gap = 368.0, 24.0
    for idx, (num, ttl, tn, desc, tex, fsz, fh) in enumerate(steps):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s5-s{idx}", bounds=Rect(x, 162, cw, 396)) as g:
            by = M.card_with_badge(g, x, 162, cw, 396, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.5)
            C.add_card_in(g, x + 18, by + 16, cw - 36, 268, tone=tn, radius=14)
            C.add_rich_text_in(g, x + 30, by + 34, cw - 60, desc, size=16.8, color=C.TEXT, leading=1.45)
            if idx < 2:
                C.add_arrow_in(g, x + cw + 2, 360, x + cw + gap - 2, 360, color=C.PRIMARY, width=2.4)
        fy = by + 126 + (142 - fh) / 2.0
        pv = "(1+x)^n = (1+x^p)^q (1+x)^r" if idx == 1 else None
        C.add_formula(s, f"s5-pf-{idx}", tex, x + 22, fy, cw - 44, fh, size=fsz, color=C.TEXT, preview_text=pv)
    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "记住这个神恒等式：在质数 `p` 下，**`(a + b)^{p} ≡ a^{p} + b^{p} (mod p)`**（Frobenius 自同态）！".replace("≡", "同余"), tone="mint", size=18.5)
    M.save_slide(s, 5, "lucas_proof")


def _slide_06_p3807_c1() -> None:
    M.add_code_slide(
        7, "02 · 母题一：P3807", "P3807 完整代码（1/4）：快速幂 qpow", "p3807_c1_p1",
        M.P3807_CODE, "p3807.cpp", 1, 14, [6, 10, 12],
        "快速幂要点",
        [
            "开 `#define Maxn 100000` 覆盖 `p <= 10^{5}`。",
            "`ret = 1 % mod` 顺手兼容极端的 `p = 1`。",
            "每次乘法先 `% mod` 防止 64 位中间溢出。",
        ],
        "为何先取模再乘？",
        "因为传入 `a` 可能大于 `mod`，\n开头 `a %= mod;` 确保后续\n`a * a < 10^{10} < LLONG_MAX`！",
        "快速幂是数论/组合取模题的基本功，复杂度 `O(log mod)`。",
        "sky",
    )
    M.add_code_slide(
        8, "02 · 母题一：P3807", "P3807 完整代码（2/4）：线性预处理阶乘逆元", "p3807_c1_p2",
        M.P3807_CODE, "p3807.cpp", 15, 27, [23, 25],
        "逆元倒推要点",
        [
            "仅需预处理 `0..p-1` 的 `fac[]` 与 `inv[]`。",
            "只对 **`fac[p - 1]`** 做一次快速幂求逆元！",
            "`inv[i] = inv[i + 1] * (i + 1) % p` 倒推 `O(p)`。",
        ],
        "为何只算到 p - 1？",
        "Lucas 递归传入 `C()` 前都已经 `% p`，\n所以分子分母下标永远 `< p`，\n**逆元 100% 存在！**",
        "线性倒推逆元比逐个快速幂快约 20 倍。",
        "sky",
    )


def _slide_07_p3807_c2() -> None:
    M.add_code_slide(
        9, "02 · 母题一：P3807", "P3807 完整代码（3/4）：Lucas 递归函数", "p3807_c2_p1",
        M.P3807_CODE, "p3807.cpp", 28, 41, [30, 36, 38, 40],
        "Lucas 递归要点",
        [
            "递归基：`m == 0` 返 `1`；`n < m` 返 `0`。",
            "`C(n%p, m%p, p) * lucas(n/p, m/p, p) % p`。",
            "遇到 `n % p < m % p` 时，`C()` 直接返回 `0`。",
        ],
        "测试验收结果",
        "`(1, 2, 5)` → `C(3, 1) = 3`；\n`(2, 1, 5)` → `C(3, 2) = 3`；\n`(5, 5, 2)` → `C(10, 5) = 252 == 0 (mod 2)`！",
        "复杂度：`O(p + log_{p} n)` 每次询问，轻松秒杀多测！",
        "mint",
    )
    M.add_code_slide(
        10, "02 · 母题一：P3807", "P3807 完整代码（4/4）：主函数与多测验收", "p3807_c2_p2",
        M.P3807_CODE, "p3807.cpp", 42, 56, [52],
        "主函数与验收",
        [
            "每组先 `init(p)` 预处理，再算 **`lucas(n + m, n, p)`**。",
            "注意别误写成 `lucas(n, m, p)`！",
            "`n, m, p` 全用 `ll` 读入，安全防溢出。",
        ],
        "测试验收结果",
        "`(1, 2, 5)` → `C(3, 1) = 3`；\n`(2, 1, 5)` → `C(3, 2) = 3`；\n`(5, 5, 2)` → `C(10, 5) = 252 == 0 (mod 2)`！",
        "复杂度：`O(p + log_{p} n)` 每次询问，轻松秒杀多测！",
        "mint",
    )


def _slide_08_cat_formulas() -> None:
    s = M.make_slide(11, "03 · 卡特兰数", "卡特兰数（Catalan）：三大公式与前 9 项")
    with s.group("s10-f", bounds=Rect(64, 152, 1152, 224)) as g:
        fs = [
            ("1", "组合差公式（折线翻折）", "sky", r"C_n = \binom{2n}{n} - \binom{2n}{n-1}", 17.5, "最常用，适合模数下 O(n) 直算"),
            ("2", "化简闭式公式", "mint", r"C_n = \frac{1}{n+1}\binom{2n}{n}", 18.5, "质数模数下乘 inv(n + 1)"),
            ("3", "卷积递推公式", "violet", r"C_n = \sum_{i=0}^{n-1} C_i C_{n-1-i}", 17.5, "体现“根劈成左右两子树”"),
        ]
        cw, gap = 368.0, 24.0
        for idx, (num, ttl, tn, eq, fsz, note) in enumerate(fs):
            x = 64.0 + idx * (cw + gap)
            by = M.card_with_badge(g, x, 152, cw, 224, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_card_in(g, x + 16, by + 12, cw - 32, 74, tone=tn, radius=12)
            C.add_rich_text_in(g, x + 20, by + 98, cw - 40, note, size=16.2, color=C.TEXT_SUB, align="center", leading=1.2)
    for idx, (_, _, tn, eq, fsz, _) in enumerate(fs):
        x = 64.0 + idx * (cw + gap)
        C.add_formula(s, f"s10-eq-{idx}", eq, x + 22, by + 16, cw - 44, 66, size=fsz, color=C.TONES[tn]["text"])
    with s.group("s10-tbl", bounds=Rect(64, 400, 1152, 176)) as g:
        C.add_card_in(g, 64, 400, 1152, 176, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 92, 420, 1096, "强烈建议背熟 **`C_{0}..C_{6}`**：比赛打表看到 **`1, 1, 2, 5, 14, 42, 132`** 立刻条件反射！", size=19.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_array_strip_in(
            g, 114, 480, ["1", "1", "2", "5", "14", "42", "132", "429", "1430"],
            cell_w=104, cell_h=54, gap=14,
            tones=["slate", "sky", "sky", "mint", "mint", "violet", "violet", "amber", "amber"],
            indices=["n=0", "n=1", "n=2", "n=3", "n=4", "n=5", "n=6", "n=7", "n=8"],
            val_size=19.5,
        )
    C.add_callout(s, "s10-call", 64, 594, 1152, 58, "线性递推补充：`C_{n} = C_{n-1} × (4n - 2) / (n + 1)`（若不取模需防大整数，取模用逆元即可）。", tone="sky", size=18.0)
    M.save_slide(s, 11, "cat_formulas")


def _slide_09_cat_reflect() -> None:
    s = M.make_slide(12, "03 · 卡特兰数", "几何神证：网格折线翻折法（Reflection Principle）")
    with s.group("s11-viz", bounds=Rect(64, 152, 620, 424)) as g:
        C.add_card_in(g, 64, 152, 620, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 580, "(0,0) → (n,n)，向右(+1,0) / 向上(0,+1)，禁触 y = x + 1", size=16.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        ox, oy, st = 148.0, 224.0, 60.0
        for i in range(6):
            g.line(ox + i * st, oy, ox + i * st, oy + 5 * st, stroke=C.LINE, stroke_width=1.4)
        for j in range(6):
            g.line(ox, oy + j * st, ox + 5 * st, oy + j * st, stroke=C.LINE, stroke_width=1.4)
        def p(gx: float, gy: float) -> tuple[float, float]:
            return ox + gx * st, oy + (5 - gy) * st
        # Safe diagonal y=x
        a, b = p(0, 0), p(4, 4)
        g.line(a[0], a[1], b[0], b[1], stroke=C.PRIMARY, stroke_width=2.0, dash="5,4")
        # Bad line y=x+1
        c, d = p(0, 1), p(4, 5)
        g.line(c[0], c[1], d[0], d[1], stroke=C.TONES["pink"]["strong"], stroke_width=2.5)
        # Example bad path from (0,0) to (4,4) hitting (1,2)
        bad_pre = [p(0, 0), p(1, 0), p(1, 1), p(1, 2)]
        bad_tail = [p(1, 2), p(2, 2), p(3, 2), p(3, 3), p(3, 4), p(4, 4)]
        ref_tail = [p(1, 2), p(1, 3), p(1, 4), p(2, 4), p(3, 4), p(3, 5)]
        for i in range(len(bad_pre) - 1):
            g.line(bad_pre[i][0], bad_pre[i][1], bad_pre[i+1][0], bad_pre[i+1][1], stroke=C.TONES["pink"]["strong"], stroke_width=3.2)
        for i in range(len(bad_tail) - 1):
            g.line(bad_tail[i][0], bad_tail[i][1], bad_tail[i+1][0], bad_tail[i+1][1], stroke=C.TONES["amber"]["strong"], stroke_width=2.6, dash="6,4")
        for i in range(len(ref_tail) - 1):
            g.line(ref_tail[i][0], ref_tail[i][1], ref_tail[i+1][0], ref_tail[i+1][1], stroke=C.TONES["mint"]["strong"], stroke_width=3.2)
        hp = p(1, 2)
        g.circle(p(0,0)[0], p(0,0)[1], 5.5, fill=C.PRIMARY, stroke="#FFFFFF", stroke_width=1.5)
        g.circle(hp[0], hp[1], 7, fill=C.TONES["pink"]["strong"], stroke="#FFFFFF", stroke_width=2.0)
        g.circle(p(4,4)[0], p(4,4)[1], 5.5, fill=C.TONES["amber"]["strong"], stroke="#FFFFFF", stroke_width=1.5)
        g.circle(p(3,5)[0], p(3,5)[1], 5.5, fill=C.TONES["mint"]["strong"], stroke="#FFFFFF", stroke_width=1.5)
        M.pill_tag(g, p(4, 4)[0] + 58, p(4, 4)[1], 88, 30, "(n, n)", tone="sky", size=14.5)
        M.pill_tag(g, p(3, 5)[0] + 108, p(3, 5)[1] + 6, 124, 30, "(n-1, n+1)", tone="mint", size=14.5)
        M.pill_tag(g, p(0, 1)[0] - 28, p(0, 1)[1] - 12, 84, 28, "y=x+1", tone="pink", size=13.5)
        C.add_rich_text_in(g, p(2, 2)[0] + 14, p(2, 2)[1] + 8, 66, "y = x", size=14.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)

    with s.group("s11-rhs", bounds=Rect(708, 152, 508, 424)) as g:
        C.add_card_in(g, 708, 152, 508, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 734, 174, 456, "完美的一一双射（3 句话秒懂）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 734, 224, 456, [
            "**总路径数**：共 `2n` 步选 `n` 步向上 = **`C(2n, n)`**。",
            "**非法路径**：必至少**第一次**触碰红线 `y = x + 1`（图中红点）。",
            "**镜像翻折**：把红点之后的**尾巴**（黄虚线）沿 `y = x + 1` 翻折（向右与向上互换），终点必精确落到 **`(n - 1, n + 1)`**！",
            "**反过来**：任何到 `(n-1, n+1)` 的路径必穿过红线，翻回即得非法路径！",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=13)
        C.add_card_in(g, 734, 476, 456, 78, tone="mint", radius=12)
        C.add_rich_text_in(g, 756, 492, 412, "非法数 = **`C(2n, n + 1) = C(2n, n - 1)`**\n合法数 = **`C(2n, n) - C(2n, n - 1)`**！", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.35)
    C.add_callout(s, "s11-call", 64, 594, 1152, 58, "验证 `n = 4`：`C(8, 4) - C(8, 3) = 70 - 56 = 14`，与卡特兰表 `C_{4} = 14` 分毫不差！", tone="mint", size=18.5)
    M.save_slide(s, 12, "cat_reflect")


def _slide_10_cat_5models() -> None:
    s = M.make_slide(14, "03 · 卡特兰数", "卡特兰数五大经典等价模型全景图")
    models = [
        ("1", "合法括号序列", "sky", "n 对 `()` 匹配，任意前缀 `#( >= #)`。"),
        ("2", "出栈顺序总数", "mint", "`1..n` 依次入栈，不同的出栈排列数（洛谷 P1044）。"),
        ("3", "n 结点二叉树形态", "violet", "无标号有根二叉树形态总数（左 i 个，右 n-1-i 个）。"),
        ("4", "凸多边形三角剖分", "amber", "凸 `n + 2` 边形用不相交对角线切成三角形的方案数。"),
        ("5", "不越对角线网格路径", "pink", "`n × n` 网格从 `(0,0)` 到 `(n,n)` 且恒满足 `y <= x`。"),
    ]
    for i, (num, ttl, tn, desc) in enumerate(models):
        y = 148.0 + i * 86.0
        with s.group(f"s12-m{i}", bounds=Rect(64, y, 1152, 74)) as g:
            C.add_card_in(g, 64, y, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 88, y + 17, 300, num, ttl, tone=tn, r=16.0, num_size=16.0, title_size=20.0)
            C.add_rich_text_in(g, 404, y, 784, desc, size=17.5, color=C.TEXT, valign="middle", box_h=74, leading=1.0)
    C.add_callout(s, "s12-call", 64, 594, 1152, 58, "只要发现题面满足“**任意时刻左 >= 右**”或“**选一个根把问题劈成独立左右两半**”，直接联想卡特兰！", tone="sky", size=18.0)
    M.save_slide(s, 14, "cat_5models")


def _slide_11_p1641_stmt() -> None:
    s = M.make_slide(15, "04 · 母题二：P1641", "洛谷 P1641《生成字符串》：一般矩形的翻折")
    with s.group("s13-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述（SCOI2010）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "将 **`n` 个 `1`** 和 **`m` 个 `0`** 排成长度为 `n + m` 的字符串。",
            "要求在**任意前缀**中，`1` 的个数都 **`>=` `0` 的个数**。",
            "数据范围：`1 <= m <= n <= 10^{6}`。",
            "答案对质数 **`20100403`** 取模。",
        ], size=18.0, space_after=15)
        C.add_card_in(g, 88, 456, 532, 96, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 474, 488, "**与标准卡特兰的唯一区别**：\n终点不是正方形 `(n, n)`，而是长方形 **`(n, m)`**！", size=17.2, bold=True, color=C.TONES["mint"]["text"], leading=1.35)

    with s.group("s13-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "同一招翻折：直接套到长方形 `(n, m)`！", size=19.8, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 694, 224, 496, [
            "`1` 视为向右 `(+1, 0)`，`0` 视为向上 `(0, +1)`。",
            "总路径数：从 `(0, 0)` 到 `(n, m)` = **`C(n + m, m)`**。",
            "非法路径：首次触碰 `y = x + 1`，把尾巴翻折后终点必落到 **`(m - 1, n + 1)`**！",
            "非法路径数 = **`C(n + m, m - 1)`**（注意 `m - 1 + n + 1 = n + m`！）。",
        ], size=17.2, bullet_color=C.TONES["violet"]["strong"], space_after=13)
        C.add_card_in(g, 694, 466, 496, 86, tone="sky", radius=12)
        C.add_rich_text_in(g, 706, 484, 472, "终极公式：\n**ans = (C(n+m, m) - C(n+m, m-1) + Mod) % Mod**", size=15.8, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.35)
    C.add_callout(s, "s13-call", 64, 594, 1152, 58, "验证退化情形：令 `m = n`，立刻变回 **`C(2n, n) - C(2n, n - 1)`** = 标准卡特兰数 `C_{n}`！", tone="mint", size=18.5)
    M.save_slide(s, 15, "p1641_stmt")


def _slide_12_p1641_trace() -> None:
    s = M.make_slide(16, "04 · 母题二：P1641", "样例验算：当 n = 5, m = 2（为什么答案 = 14？）")
    with s.group("s14-top", bounds=Rect(64, 152, 1152, 236)) as g:
        C.add_card_in(g, 64, 152, 1152, 236, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "用公式计算：`C(7, 2) - C(7, 1) = 21 - 7 = 14`", size=21.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_table_in(
            g, 92, 218, 1096, 150,
            headers=["非法路径类型（至少有 1 个前缀 #0 > #1）", "对应的 7 位串（共 7 个！）", "个数"],
            rows=[
                ["第 1 位就是 0（立刻 #0 > #1）", "0111110, 0111101, 0111011, 0110111, 0101111, 0011111", "6"],
                ["前 2 位为 10，第 3 位为 0", "1001111", "1"],
                ["其他任何位置（2 个 0 最多把差拉到 -1）", "（不可能首次越界！）", "0"],
            ],
            col_widths=[360, 626, 110],
            header_size=16.5, cell_size=16.2,
            aligns=["left", "left", "center"],
            row_tones=["pink", "amber", "slate"],
        )
    with s.group("s14-bot", bounds=Rect(64, 412, 1152, 164)) as g:
        C.add_card_in(g, 64, 412, 560, 164, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 90, 434, 510, "双射一一对应核对", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 90, 474, 510, "总串数 `C(7, 2) = 21`，非法串恰好 **`6 + 1 = 7 = C(7, 1)`**！\n合法串个数 = **`21 - 7 = 14`**，分毫不差。", size=17.5, color=C.TEXT, leading=1.42)

        C.add_card_in(g, 656, 412, 560, 164, tone="amber", radius=16, accent_left=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 434, 510, "特别注意数组容量", size=19.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 474, 510, "`n, m <= 10^{6}` → **`n + m` 最大达 `2 × 10^{6}`**！\n所以 `#define Maxn 2000000`，少开一倍直接 RE！", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s14-call", 64, 594, 1152, 58, "翻折法的通用推广：只要禁止线是 `y = x + k`，就把终点 `(n, m)` 关于 `y = x + k` 镜像为 **`(m - k, n + k)`**！", tone="violet", size=18.0)
    M.save_slide(s, 16, "p1641_trace")


def _slide_13_p1641_c1() -> None:
    M.add_code_slide(
        17, "04 · 母题二：P1641", "P1641 完整代码（1/3）：宏定义与快速幂", "p1641_c1_p1",
        M.P1641_CODE, "p1641.cpp", 1, 14, [2, 3],
        "核心要点",
        [
            "`#define Maxn 2000000` 覆盖 `n + m` 上界。",
            "`#define Mod 20100403` 是**质数**，可用费马小定理求逆元。",
            "同样仅对 `fac[n]` 做 1 次快速幂，再倒推 `inv[]`。",
        ],
        "空间与时间",
        "两个 `ll` 数组约 `32 MB`；\n线性预处理 `2 × 10^{6}` 约 `25 ms`，\n轻松通过本题限制。",
        "写题前顺手确认题目模数是不是质数（`20100403` 确实是质数）。",
        "sky",
    )
    M.add_code_slide(
        18, "04 · 母题二：P1641", "P1641 完整代码（2/3）：阶乘与逆元预处理", "p1641_c1_p2",
        M.P1641_CODE, "p1641.cpp", 15, 28, [22, 24, 26],
        "核心要点",
        [
            "`#define Maxn 2000000` 覆盖 `n + m` 上界。",
            "`#define Mod 20100403` 是**质数**，可用费马小定理求逆元。",
            "同样仅对 `fac[n]` 做 1 次快速幂，再倒推 `inv[]`。",
        ],
        "空间与时间",
        "两个 `ll` 数组约 `32 MB`；\n线性预处理 `2 × 10^{6}` 约 `25 ms`，\n轻松通过本题限制。",
        "写题前顺手确认题目模数是不是质数（`20100403` 确实是质数）。",
        "sky",
    )


def _slide_14_p1641_c2() -> None:
    M.add_code_slide(
        19, "04 · 母题二：P1641", "P1641 完整代码（3/3）：组合差与防负取模", "p1641_c2",
        M.P1641_CODE, "p1641.cpp", 29, 43, [31, 38, 40],
        "核心要点",
        [
            "`C(n, m)` 开头判 `if (m < 0 || m > n) return 0;` 稳防 `m = 0`。",
            "`(C(n + m, m) - C(n + m, m - 1) + Mod) % Mod` **必加 `+ Mod`**。",
            "代码共 43 行，朴素干净、无任何冗余。",
        ],
        "测试验收结果",
        "`(2, 2)` → `2` (`C_{2}`)；\n`(3, 3)` → `5` (`C_{3}`)；\n`(5, 2)` → `14`（与手算表 100% 吻合！）。",
        "记得：`m = 0` 时 `C(n, -1) = 0`，输出 `1`（全 1 串只有 1 种），逻辑完全自洽！",
        "mint",
    )


def _slide_05b_lucas_base_p_viz() -> None:
    s = M.make_slide(6, "02 · Lucas 图解", "一图看懂 p 进制按位拆解：C(13, 7) mod 5")
    with s.group("s6v-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "拆", "把 n = 13, m = 7 写成 5 进制对齐！", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, by + 18, 504, "`n = 13 = 2 × 5 + 3`（高位 `2`，低位 `3`）", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
        C.add_array_strip_in(
            g, 196, 274, ["2", "3"],
            cell_w=110, cell_h=58, gap=48,
            tones=["violet", "sky"],
            indices=["×5 高位", "个位"],
            index_size=14.5, val_size=24.0, center_in=(92, 504),
        )
        C.add_rich_text_in(g, 92, 356, 504, "`m = 7 = 1 × 5 + 2`（高位 `1`，低位 `2`）", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.2)
        C.add_array_strip_in(
            g, 196, 404, ["1", "2"],
            cell_w=110, cell_h=58, gap=48,
            tones=["violet", "sky"],
            indices=["×5 高位", "个位"],
            index_size=14.5, val_size=24.0, center_in=(92, 504),
        )
        C.add_rich_text_in(g, 92, 496, 504, "对应位各自求组合数：**同色配对相乘！**", size=16.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s6v-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "算", "逐位计算并连乘取模", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 696, 236, 476, 62, "高位：C(2, 1) = 2", subtitle="紫色位配对", tone="violet", title_size=18.0, sub_size=14.0)
        C.add_arrow_in(g, 934, 300, 934, 326, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 696, 328, 476, 62, "低位：C(3, 2) = 3", subtitle="蓝色位配对", tone="sky", title_size=18.0, sub_size=14.0)
        C.add_arrow_in(g, 934, 392, 934, 418, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_flow_node_in(g, 696, 420, 476, 68, "答案：2 × 3 mod 5 = 1", subtitle="验算：C(13, 7) = 1716 mod 5 = 1！", tone="mint", title_size=18.5, sub_size=14.5)
    C.add_callout(s, "s6v-call", 64, 594, 1152, 58, "只要某一位出现 `m_{i} > n_{i}`，立刻得 `C(n_{i}, m_{i}) = 0`，整个大组合数直接判 **0**！", tone="amber", size=18.0)
    M.save_slide(s, 6, "lucas_base_p_viz")


def _slide_09b_cat_grid_walk() -> None:
    s = M.make_slide(13, "03 · 卡特兰图解", "n = 3 实例对比：合法折线 vs 翻折后的非法折线")
    with s.group("s13v-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "√", "合法路径：全程不越过 y = x", tone="mint", accent_top=C.TONES["mint"]["strong"])
        ox, oy, st = 192.0, 240.0, 68.0
        for i in range(4):
            g.line(ox + i * st, oy, ox + i * st, oy + 3 * st, stroke=C.LINE, stroke_width=1.4)
            g.line(ox, oy + i * st, ox + 3 * st, oy + i * st, stroke=C.LINE, stroke_width=1.4)
        g.line(ox, oy + 3 * st, ox + 3 * st, oy, stroke=C.PRIMARY, stroke_width=2.0, dash="5,4")
        pts = [(ox, oy + 3 * st), (ox + st, oy + 3 * st), (ox + st, oy + 2 * st), (ox + 2 * st, oy + 2 * st), (ox + 3 * st, oy + 2 * st), (ox + 3 * st, oy + st), (ox + 3 * st, oy)]
        for i in range(len(pts) - 1):
            g.line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], stroke=C.TONES["mint"]["strong"], stroke_width=4.0)
        g.circle(pts[0][0], pts[0][1], 5.5, fill=C.PRIMARY, stroke="#FFFFFF", stroke_width=1.5)
        g.circle(pts[-1][0], pts[-1][1], 5.5, fill=C.TONES["mint"]["strong"], stroke="#FFFFFF", stroke_width=1.5)
        C.add_rich_text_in(g, 88, 466, 512, "对应括号序列：**`() (())`** · 任意前缀 **`#左 >= #右`**！", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.2)
        M.pill_tag(g, 344, 516, 360, 34, "n = 3 共有 C_{3} = 5 条合法路径", tone="mint", size=14.8)
    with s.group("s13v-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "×", "非法路径：首触 y = x + 1 即翻折！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        ox, oy, st = 796.0, 236.0, 52.0
        for i in range(4):
            g.line(ox + i * st, oy, ox + i * st, oy + 4 * st, stroke=C.LINE, stroke_width=1.3)
        for j in range(5):
            g.line(ox, oy + j * st, ox + 3 * st, oy + j * st, stroke=C.LINE, stroke_width=1.3)
        def p(gx: float, gy: float) -> tuple[float, float]:
            return ox + gx * st, oy + (4 - gy) * st
        g.line(p(0, 1)[0], p(0, 1)[1], p(3, 4)[0], p(3, 4)[1], stroke=C.TONES["pink"]["strong"], stroke_width=2.2, dash="5,4")
        pre = [p(0, 0), p(0, 1)]
        tail = [p(0, 1), p(1, 1), p(2, 1), p(2, 2), p(2, 3), p(3, 3)]
        ref = [p(0, 1), p(0, 2), p(0, 3), p(1, 3), p(2, 3), p(2, 4)]
        for i in range(len(pre) - 1):
            g.line(pre[i][0], pre[i][1], pre[i+1][0], pre[i+1][1], stroke=C.TONES["pink"]["strong"], stroke_width=3.6)
        for i in range(len(tail) - 1):
            g.line(tail[i][0], tail[i][1], tail[i+1][0], tail[i+1][1], stroke=C.TONES["amber"]["strong"], stroke_width=2.6, dash="5,4")
        for i in range(len(ref) - 1):
            g.line(ref[i][0], ref[i][1], ref[i+1][0], ref[i+1][1], stroke=C.PRIMARY, stroke_width=3.6)
        g.circle(p(0, 1)[0], p(0, 1)[1], 6.0, fill=C.TONES["pink"]["strong"], stroke="#FFFFFF", stroke_width=1.6)
        g.circle(p(3, 3)[0], p(3, 3)[1], 5.5, fill=C.TONES["amber"]["strong"], stroke="#FFFFFF", stroke_width=1.5)
        g.circle(p(2, 4)[0], p(2, 4)[1], 5.5, fill=C.PRIMARY, stroke="#FFFFFF", stroke_width=1.5)
        C.add_rich_text_in(g, 676, 466, 516, "终点 `(3, 3)` 翻折后必落到 **`(2, 4)`**（即 `C(6, 2) = 15`）！", size=16.2, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
        M.pill_tag(g, 934, 516, 360, 34, "合法 = C(6,3) - C(6,2) = 20 - 15 = 5", tone="sky", size=14.8)
    C.add_callout(s, "s13v-call", 64, 594, 1152, 58, "颜色语义：绿=合法折线，黄虚线=原非法尾巴，蓝实线=沿 `y = x + 1` 翻折后的镜像尾巴！", tone="sky", size=18.0)
    M.save_slide(s, 13, "cat_grid_walk")


def build_part1() -> None:
    _slide_01_cover()
    _slide_02_roadmap()
    _slide_03_inv_fail()
    _slide_04_lucas_intuit()
    _slide_05_lucas_proof()
    _slide_05b_lucas_base_p_viz()
    _slide_06_p3807_c1()
    _slide_07_p3807_c2()
    _slide_08_cat_formulas()
    _slide_09_cat_reflect()
    _slide_09b_cat_grid_walk()
    _slide_10_cat_5models()
    _slide_11_p1641_stmt()
    _slide_12_p1641_trace()
    _slide_13_p1641_c1()
    _slide_14_p1641_c2()
