"""Lecture 49 Part 2 (Pages 15-24): Stirling 1 & 2, IE formula, falling power, derangements, 12-fold."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_15_stirling1() -> None:
    s = M.make_slide(20, "05 · 斯特林数", "第一类斯特林数 s(n, k)：把 n 人排成 k 个圆环")
    with s.group("s18-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "1", "组合意义与递推公式", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by + 6, 532, "**无符号第一类斯特林数 `s(n, k)`**（常记作 `[n, k]`）：\n把 **`n` 个不同元素**划分成 **`k` 个非空圆排列（轮换）**的方案数。", size=17.8, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 88, 308, 532, 86, tone="sky", radius=14)
        C.add_rich_text_in(g, 110, 326, 488, "**s(n, k) = s(n - 1, k - 1) + (n - 1) × s(n - 1, k)**", size=19.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=50, leading=1.0)
        C.add_bullets_in(g, 88, 412, 532, [
            "初值：`s(0, 0) = 1`；`s(n, 0) = 0 (n > 0)`。",
            "边界：`s(n, 1) = (n - 1)!`，`s(n, n) = 1`。",
            "行和：`sum s(n, k) = n!`（置换按环分解！）。",
        ], size=17.0, space_after=10)

    with s.group("s18-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "图解第 n 个人入座的两种选择", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_card_in(g, 694, 224, 496, 136, tone="mint", radius=14)
        C.add_rich_text_in(g, 718, 242, 448, "**选择 A：自己单独开一张新圆桌**", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 718, 280, 448, "前 `n - 1` 人已构成 `k - 1` 个圆环，\n第 `n` 人自成 1 环 → **`s(n - 1, k - 1)`**。", size=16.8, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 694, 382, 496, 168, tone="violet", radius=14)
        C.add_rich_text_in(g, 718, 400, 448, "**选择 B：插到某个已坐好的人左边！**", size=18.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 718, 438, 448, "前 `n - 1` 人已在 `k` 个圆环上就座，\n共有 **`n - 1` 个不同的“某人左侧”位置**可插 → **`(n - 1) · s(n - 1, k)`**！", size=16.8, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s18-call", 64, 594, 1152, 58, "和普通排列的区别：圆排列旋转同构，所以只有 **`n - 1`** 个位置可插（记 `s(n,k)` 是“圆桌”）！", tone="sky", size=18.0)
    M.save_slide(s, 20, "stirling1")


def _slide_16_stirling2() -> None:
    s = M.make_slide(21, "05 · 斯特林数", "第二类斯特林数 S(n, k)：n 个球分进 k 个同盒")
    with s.group("s19-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "2", "组合意义与递推公式", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 88, by + 6, 532, "**第二类斯特林数 `S(n, k)`**（常记作 `{n, k}`）：\n把 **`n` 个不同球**放进 **`k` 个完全相同、非空的盒子**的方案数。", size=17.8, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 88, 308, 532, 86, tone="mint", radius=14)
        C.add_rich_text_in(g, 110, 326, 488, "**S(n, k) = S(n - 1, k - 1) + k × S(n - 1, k)**", size=19.0, bold=True, color=C.TONES["mint"]["text"], align="center", valign="middle", box_h=50, leading=1.0)
        C.add_bullets_in(g, 88, 412, 532, [
            "初值：`S(0, 0) = 1`；`S(n, 0) = 0 (n > 0)`。",
            "边界：`S(n, 1) = 1`，`S(n, n) = 1`。",
            "行和：`sum S(n, k) = B_{n}`（**贝尔数** Bell Number）。",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=10)

    with s.group("s19-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "图解第 n 个球的两种放法", size=20.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_card_in(g, 694, 224, 496, 136, tone="sky", radius=14)
        C.add_rich_text_in(g, 718, 242, 448, "**放法 A：独占一个新空盒**", size=18.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 718, 280, 448, "前 `n - 1` 个球先分好 `k - 1` 个非空盒，\n第 `n` 球单开 1 盒 → **`S(n - 1, k - 1)`**。", size=16.8, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 694, 382, 496, 168, tone="amber", radius=14)
        C.add_rich_text_in(g, 718, 400, 448, "**放法 B：丢进已有 k 个盒子中的任意一个**", size=18.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 718, 438, 448, "此时这 `k` 个非空盒里**球各不相同**，\n因此 `k` 个盒彼此可区分 → **`k · S(n - 1, k)`**！", size=16.8, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s19-call", 64, 594, 1152, 58, "若题面说“盒子**不同**且非空”，只需在 `S(n, k)` 后面乘上 **`k!`** 即可！", tone="mint", size=18.5)
    M.save_slide(s, 21, "stirling2")


def _slide_17_stirling_cmp() -> None:
    s = M.make_slide(23, "05 · 斯特林数", "两类斯特林数一表分清（绝不混淆系数！）")
    with s.group("s20-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["对比维度", "第一类 s(n, k) · 轮换", "第二类 S(n, k) · 子集划分"],
            rows=[
                ["组合故事", "n 个人排成 k 张无序圆桌", "n 个不同球放入 k 个相同非空盒"],
                ["核心递推系数", "s(n-1, k-1) + (n - 1)·s(n-1, k)", "S(n-1, k-1) + k·S(n-1, k)"],
                ["n = 4, k = 2 举例", "s(4, 2) = 11", "S(4, 2) = 7"],
                ["第 n 行求和", "n!（所有排列按环分解）", "B_{n}（贝尔数：所有划分）"],
                ["生成函数 / 多项式", "上升幂 x^{(n)} = sum s(n, k)·x^{k}", "普通幂 x^{n} = sum S(n, k)·x_{↓k}"],
            ],
            col_widths=[240, 430, 430],
            header_size=17.5, cell_size=16.5,
            aligns=["center", "center", "center"],
            row_tones=["white", "sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s20-call", 64, 594, 1152, 58, "速记法：**第一类插人头（`n - 1` 个空位），第二类扔盒子（`k` 个盒子）**，一辈子不会混！", tone="sky", size=18.5)
    M.save_slide(s, 23, "stirling_cmp")


def _slide_18_stirling2_ie() -> None:
    s = M.make_slide(24, "05 · 斯特林数", "第二类斯特林数容斥通项：O(k log n) 直算 S(n, k)")
    with s.group("s21-top", bounds=Rect(64, 150, 1152, 162)) as g:
        C.add_card_in(g, 64, 150, 1152, 162, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 166, 1096, "不想写 `O(nk)` 二维 DP？直接对“至少空出 `i` 个盒子”做容斥，再除以 `k!` 消除盒子编号：", size=18.2, color=C.TEXT, leading=1.1)
        C.add_card_in(g, 160, 204, 960, 94, tone="white", radius=14)
    C.add_formula(
        s, "s21-stirling-f",
        r"S(n, k) = \frac{1}{k!} \sum_{j=0}^{k} (-1)^{k-j} \binom{k}{j} j^{n}",
        172, 208, 936, 86, size=22.0, color=C.TEXT, align="center",
        preview_text="S(n, k) = (1/k!) sum (-1)^(k-j) C(k, j) j^n",
    )

    with s.group("s21-bot", bounds=Rect(64, 330, 1152, 246)) as g:
        C.add_card_in(g, 64, 330, 560, 246, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 352, 510, "把阶乘约分！瞬间变成超级好写形式", size=19.8, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 396, 510, "把 `C(k, j) / k!` 约分后直接 `O(k log n)` 计算：", size=17.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_rich_text_in(g, 90, 516, 510, "时间复杂度：仅 **`O(k log n)`**（甚至 `n = 10^{18}` 也能算！）。", size=16.5, color=C.TEXT_SUB, leading=1.0)

        C.add_card_in(g, 656, 330, 560, 246, tone="violet", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 682, 352, 510, "手算验证 `S(4, 2)` 与 `S(5, 3)`", size=19.8, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 398, 510, "`S(4, 2) = (1/2!) · (0 - 2·1^{4} + 1·2^{4})`\n`= (16 - 2) / 2 =` **`7`**！\n\n`S(5, 3) = (1/6) · (0 + 3·1^{5} - 3·2^{5} + 3^{5})`\n`= (3 - 96 + 243) / 6 = 150 / 6 =` **`25`**！", size=16.8, color=C.TEXT, leading=1.42)
    C.add_formula(s, "s21-simp-f", r"S(n, k) = \sum_{j=0}^{k} (-1)^{k-j} \frac{j^n}{j!\,(k-j)!}", 84, 424, 520, 76, size=18.5, color=C.TEXT)
    C.add_callout(s, "s21-call", 64, 594, 1152, 58, "如果题目要一次求出**整行 `S(n, 0..n)`**，直接把它看成卷积，上 **NTT**（第 98 讲）仅需 **`O(n log n)`**！", tone="violet", size=18.0)
    M.save_slide(s, 24, "stirling2_ie")


def _slide_19_power_falling() -> None:
    s = M.make_slide(25, "05 · 斯特林数", "省选神技：普通幂转下降幂（拆 i^{k} · C(n, i)）")
    with s.group("s22-top", bounds=Rect(64, 150, 1152, 156)) as g:
        C.add_card_in(g, 64, 150, 1152, 156, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 166, 1096, "记下降阶乘幂：`x_{↓j} = x(x - 1)...(x - j + 1) = C(x, j) · j!`", size=19.2, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_card_in(g, 200, 204, 880, 88, tone="mint", radius=14)
    C.add_formula(
        s, "s22-fall-f",
        r"x^{k} = \sum_{j=0}^{k} S(k, j) \binom{x}{j} j!",
        212, 208, 856, 80, size=19.8, color=C.TONES["mint"]["text"], align="center",
        preview_text="x^k = sum S(k, j) C(x, j) j!",
    )

    with s.group("s22-bot", bounds=Rect(64, 322, 1152, 254)) as g:
        C.add_card_in(g, 64, 322, 560, 254, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 90, 344, 510, "组合意义一眼证明（零代数演算）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 90, 388, 510, "把 **`k` 个不同球**放进 **`x` 个不同盒子**（可空）：\n• **左边**：每个球随意挑 1 个盒，共 **`x^{k}`** 种。\n• **右边**：枚举**恰好用了 `j` 个非空盒**：\n  ① 挑出这 `j` 个盒：`C(x, j)`；\n  ② 把 `k` 球分入 `j` 个同盒：`S(k, j)`；\n  ③ 给 `j` 个盒贴标签排序：`j!`！", size=16.8, color=C.TEXT, leading=1.44)

        C.add_card_in(g, 656, 322, 560, 254, tone="amber", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 344, 510, "典型应用（CF 932E / 省选常见）", size=20.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 388, 510, "CF 932E：把 `i^{k}` 展开为下降幂并交换求和，\n复杂度从 `O(n)` 瞬间降到 **`O(k^{2})`**！", size=16.8, color=C.TEXT, leading=1.40)
    C.add_formula(s, "s22-cf-f", r"\sum_{i=0}^{n} \binom{n}{i} i^k = \sum_{j=0}^{k} S(k, j)\, j!\, \binom{n}{j} 2^{n-j}", 674, 452, 524, 86, size=15.5, color=C.TEXT)
    C.add_callout(s, "s22-call", 64, 594, 1152, 58, "只要看到**“组合数里面乘上 `i^{k}`”**，立刻把 `i^{k}` 展开成下降幂，利用 **`C(n, i)·C(i, j) = C(n, j)·C(n-j, i-j)`** 吞掉！", tone="amber", size=17.5)
    M.save_slide(s, 25, "power_falling")


def _slide_20_stirling2_c1() -> None:
    M.add_code_slide(
        26, "05 · 代码实现", "第二类斯特林数（1/4）：模数与快速幂", "stirling2_c1_p1",
        M.STIRLING2_CODE, "stirling2.cpp", 1, 14, [2, 3],
        "核心要点",
        [
            "模数 `#define Mod 1000000007`（质数）。",
            "`inv[i]` 仍采用倒推预处理 `O(k)`。",
            "`qpow(a, b)` 对 `a = 0, b = 0` 返回 `1`，对 `a = 0, b > 0` 返回 `0`。",
        ],
        "注意 `k <= 10^{6}`",
        "若 `n <= 10^{18}` 而 `k` 只有 `10^{6}`，`init(k)` 只预处理到 `k`，内存仅约 `16 MB`、时间 `< 0.05s`，非常省空间！注意 `fac[0] = inv[0] = 1`。",
        "若题目要求整行 `S(n, 0..n)`，需用到第 98 讲的 NTT 卷积模板。",
        "sky",
    )
    M.add_code_slide(
        27, "05 · 代码实现", "第二类斯特林数（2/4）：阶乘逆元预处理", "stirling2_c1_p2",
        M.STIRLING2_CODE, "stirling2.cpp", 15, 28, [22, 24, 26],
        "核心要点",
        [
            "模数 `#define Mod 1000000007`（质数）。",
            "`inv[i]` 仍采用倒推预处理 `O(k)`。",
            "`qpow(a, b)` 对 `a = 0, b = 0` 返回 `1`，对 `a = 0, b > 0` 返回 `0`。",
        ],
        "注意 `k <= 10^{6}`",
        "若 `n <= 10^{18}` 而 `k` 只有 `10^{6}`，`init(k)` 只预处理到 `k`，内存仅约 `16 MB`、时间 `< 0.05s`，非常省空间！注意 `fac[0] = inv[0] = 1`。",
        "若题目要求整行 `S(n, 0..n)`，需用到第 98 讲的 NTT 卷积模板。",
        "sky",
    )


def _slide_21_stirling2_c2() -> None:
    M.add_code_slide(
        28, "05 · 代码实现", "第二类斯特林数（3/4）：容斥通项求和", "stirling2_c2_p1",
        M.STIRLING2_CODE, "stirling2.cpp", 29, 43, [31, 32, 38, 40],
        "核心要点",
        [
            "特判 `k < 0 || k > n` 返回 `0`，`k == 0` 仅 `n == 0` 返 `1`。",
            "奇偶符号：`(k - j) & 1` 时减，否则加，**减法必 `+ Mod`**！",
            "约分后无需额外 `C(k, j)` 与 `inv[k]`，极其简洁。",
        ],
        "测试验收结果",
        "`S(0, 0) = 1`；`S(4, 2) = 7`；\n`S(5, 3) = 25`；`S(10, 4) = 34105`！\n复杂度 `O(k log n)`。",
        "这 54 行就是你在考场手算任意单点 `S(n, k)` 的最稳神器！",
        "mint",
    )
    M.add_code_slide(
        29, "05 · 代码实现", "第二类斯特林数（4/4）：主函数与验收", "stirling2_c2_p2",
        M.STIRLING2_CODE, "stirling2.cpp", 44, 54, [52],
        "核心要点",
        [
            "特判 `k < 0 || k > n` 返回 `0`，`k == 0` 仅 `n == 0` 返 `1`。",
            "奇偶符号：`(k - j) & 1` 时减，否则加，**减法必 `+ Mod`**！",
            "约分后无需额外 `C(k, j)` 与 `inv[k]`，极其简洁。",
        ],
        "测试验收结果",
        "`S(0, 0) = 1`；`S(4, 2) = 7`；\n`S(5, 3) = 25`；`S(10, 4) = 34105`！\n复杂度 `O(k log n)`。",
        "这 54 行就是你在考场手算任意单点 `S(n, k)` 的最稳神器！",
        "mint",
    )


def _slide_22_derange() -> None:
    s = M.make_slide(30, "06 · 错排与十二重计数", "错位排列 D_{n}：没有一封信装进自己信封")
    with s.group("s27-l", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "D", "双分支递推推导", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 88, by + 4, 512, "把第 `n` 封信放进前 `n - 1` 个信封之一（设选了 **`k` 号**，共 `n - 1` 种）：", size=17.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 88, 290, 512, 92, tone="sky", radius=12)
        C.add_rich_text_in(g, 110, 306, 468, "**分支 1：第 `k` 封信恰好装回 `n` 号信封**\n`n` 与 `k` 互换完毕，剩下 `n - 2` 封继续错排 → **`D_{n-2}`**。", size=16.5, color=C.TEXT, leading=1.36)
        C.add_card_in(g, 88, 398, 512, 92, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 414, 468, "**分支 2：第 `k` 封信不能装回 `n` 号信封**\n把 `n` 号当成 `k` 号的禁区，等价 `n - 1` 封错排 → **`D_{n-1}`**。", size=16.5, color=C.TEXT, leading=1.36)
        C.add_rich_text_in(g, 88, 512, 512, "**D_{n} = (n - 1) × (D_{n-1} + D_{n-2})**", size=20.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)

    with s.group("s27-r", bounds=Rect(656, 152, 560, 424)) as g:
        C.add_card_in(g, 656, 152, 560, 424, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 174, 508, "前 7 项速查 + 容斥通项", size=20.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_array_strip_in(
            g, 682, 238, ["1", "0", "1", "2", "9", "44", "265"],
            cell_w=64, cell_h=52, gap=10,
            tones=["slate", "pink", "sky", "sky", "mint", "mint", "violet"],
            indices=["n=0", "n=1", "n=2", "n=3", "n=4", "n=5", "n=6"],
            val_size=18.5,
        )
        C.add_card_in(g, 682, 326, 508, 108, tone="amber", radius=14)
        C.add_rich_text_in(g, 704, 344, 464, "容斥通项公式：\n**D_{n} = n! · (1 - 1/1! + 1/2! - ... + (-1)^{n}/n!)**", size=17.0, bold=True, color=C.TEXT, align="center", leading=1.42)
        C.add_card_in(g, 682, 456, 508, 96, tone="sky", radius=12)
        C.add_rich_text_in(g, 704, 474, 464, "**概率彩蛋（呼应第 46 讲）**\n随机排列完全无不动点的概率 `D_{n} / n! → 1 / e` 约 `0.3679`！", size=16.5, color=C.PRIMARY_DARK, leading=1.36)
    C.add_callout(s, "s27-call", 64, 594, 1152, 58, "常见题型“恰好 `k` 个人坐回原位” = **`C(n, k) × D_{n - k}`**（洛谷 P4071《排列计数》秒杀！）。", tone="violet", size=18.0)
    M.save_slide(s, 30, "derange")


def _slide_23_twelvefold() -> None:
    s = M.make_slide(31, "06 · 错排与十二重计数", "十二重计数法入门：放球模型 8 格速查地图")
    with s.group("s28-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["球是否不同", "盒是否不同", "无限制（可空）", "每盒至少 1 个（非空）"],
            rows=[
                ["不同", "不同", "k^{n}", "k! · S(n, k)"],
                ["不同", "相同", "sum S(n, i)", "S(n, k)"],
                ["相同", "不同", "C(n + k - 1, k - 1)（隔板）", "C(n - 1, k - 1)（隔板）"],
                ["相同", "相同", "整数拆分 p(n, <=k)", "整数拆分 p(n - k, <=k)"],
            ],
            col_widths=[160, 160, 390, 390],
            header_size=17.5, cell_size=16.8,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s28-call", 64, 594, 1152, 58, "其余 4 格（每盒至多 1 个）：球同盒不同 `C(k,n)`，球同盒同 `[n<=k]`，球异盒同 `[n<=k]`，球异盒异 `A(k,n)`！", tone="sky", size=17.2)
    M.save_slide(s, 31, "twelvefold")


def _slide_24_small_table() -> None:
    s = M.make_slide(32, "06 · 错排与十二重计数", "三大数列手算对照表（考场识别神表）")
    with s.group("s29-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["n", "卡特兰 C_{n}", "错排 D_{n}", "贝尔数 B_{n} = sum S(n, k)", "阶乘 n!"],
            rows=[
                ["1", "1", "0", "1", "1"],
                ["2", "2", "1", "2", "2"],
                ["3", "5", "2", "5", "6"],
                ["4", "14", "9", "15", "24"],
                ["5", "42", "44", "52", "120"],
            ],
            col_widths=[120, 230, 230, 290, 230],
            header_size=17.5, cell_size=18.0,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["white", "sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s29-call", 64, 594, 1152, 58, "特别警觉：`n = 1, 2, 3` 时 **卡特兰和贝尔数全是 `1, 2, 5`**，**必须多算到 `n = 4`（14 vs 15）才能区分！**", tone="pink", size=18.0)
    M.save_slide(s, 32, "small_table")


def _slide_16b_stirling_ball_box_viz() -> None:
    s = M.make_slide(22, "05 · 斯特林图解", "n = 4, k = 2 可视化对比：圆排列 s(4, 2) vs 子集 S(4, 2)")
    with s.group("s22v-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "一", "第一类 s(4, 2) = 11：4 人围成 2 个圆桌", tone="violet", accent_top=C.TONES["violet"]["strong"])
        nodes_l = {"1": (196, 266, "1", "violet"), "2": (270, 326, "2", "violet"), "3": (196, 386, "3", "violet"), "4": (436, 326, "4", "sky")}
        edges_l = [("1", "2", C.TONES["violet"]["strong"], 2.8, None, True), ("2", "3", C.TONES["violet"]["strong"], 2.8, None, True), ("3", "1", C.TONES["violet"]["strong"], 2.8, None, True)]
        M.draw_graph(g, nodes_l, edges_l, r=20, size=16.5)
        C.add_bullets_in(g, 88, 434, 512, [
            "同组顺序**有区别**：`(1→2→3)` ≠ `(1→3→2)`！",
            "拆法：`4×2 = 8`（3+1 圆桌）+ `3`（2+2 圆桌）= **`11`**。",
        ], size=16.4, bullet_color=C.TONES["violet"]["strong"], space_after=14)
    with s.group("s22v-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "二", "第二类 S(4, 2) = 7：4 球分成 2 个非空无序堆", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_card_in(g, 706, 250, 224, 152, tone="mint", radius=16)
        C.add_rich_text_in(g, 720, 268, 196, "集合 A", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_array_strip_in(g, 730, 316, ["1", "2", "3"], cell_w=52, cell_h=48, gap=10, tones=["white", "white", "white"], val_size=18.5, center_in=(718, 200))
        C.add_card_in(g, 964, 250, 198, 152, tone="sky", radius=16)
        C.add_rich_text_in(g, 978, 268, 170, "集合 B", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_array_strip_in(g, 1036, 316, ["4"], cell_w=54, cell_h=48, gap=0, tones=["white"], val_size=18.5, center_in=(976, 174))
        C.add_bullets_in(g, 676, 434, 516, [
            "同组顺序**无区别**：`{1, 2, 3}` 就是同一个集合！",
            "拆法：`4`（3+1 分法）+ `3`（2+2 分法）= **`7`**。",
        ], size=16.4, bullet_color=C.TONES["mint"]["strong"], space_after=14)
    C.add_callout(s, "s22v-call", 64, 594, 1152, 58, "一眼分清：**圆排列（有向环，乘 `n-1`）用第一类；集合划分（无序堆，乘 `k`）用第二类！**", tone="violet", size=18.0)
    M.save_slide(s, 22, "stirling_ball_box_viz")


def build_part2() -> None:
    _slide_15_stirling1()
    _slide_16_stirling2()
    _slide_16b_stirling_ball_box_viz()
    _slide_17_stirling_cmp()
    _slide_18_stirling2_ie()
    _slide_19_power_falling()
    _slide_20_stirling2_c1()
    _slide_21_stirling2_c2()
    _slide_22_derange()
    _slide_23_twelvefold()
    _slide_24_small_table()
