"""Part 2 (Slides 13–24): Euler's Totient Function, Linear Sieve, Extended Euler Rho Diagram & P5091."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_13_phi_def() -> None:
    s = M.make_slide(20, "06 · 欧拉函数 φ(n)", "欧拉函数定义与两大黄金计算法")
    with s.group("s13-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "φ", "定义与通项公式", tone="violet", accent_top="#8B5CF6")
        C.add_rich_text_in(g, 88, by + 6, 512, "**`φ(n)`** = `[1, n]` 中与 `n` **互质**的正整数个数", size=19.0, color=C.TEXT, leading=1.3)
        C.add_card_in(g, 88, by + 62, 512, 82, tone="violet", radius=12)
        C.add_bullets_in(g, 88, by + 164, 512, [
            "`φ(1) = 1`；若 `p` 是质数，则 **`φ(p) = p - 1`**",
            "例：`12 = 2^{2} × 3` → `12 × (1/2) × (2/3) = 4`",
            "核对：`{1, 5, 7, 11}` 共 **4 个**数与 12 互质 √",
        ], size=18.0, bullet_color="#8B5CF6", space_after=12)
    C.add_formula(s, "s13-phi-f", r"\varphi(n) = n \prod_{p \mid n} \left(1 - \frac{1}{p}\right)", 96, by + 66, 496, 74, size=21.5, color="#6D28D9")
    with s.group("s13-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "选", "单点 O(√n) vs 线性筛 O(n)", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 680, by + 10, 512, 224,
            headers=["场景", "推荐求法", "复杂度"],
            rows=[
                ["单次大 m (如 m=10^{9})", "试除分解 O(√m)", "O(√m)"],
                ["批量求 φ(1..10^{7})", "欧拉线性筛", "O(n)"],
                ["计算时先除后乘", "ret = ret / p * (p-1)", "防溢出"],
            ],
            col_widths=[2.5, 2.3, 1.4],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "center", "center"],
            row_tones=["mint", "sky", "amber"],
        )
        C.add_rich_text_in(g, 680, 492, 512, "提示：试除结尾千万别漏 **`if (m > 1)`**（处理最后一个大质因子）！", size=17.5, bold=True, color="#BE2E6B", align="center", leading=1.35)
    C.add_callout(s, "s13-call", 64, 598, 1152, 56, "特别性质：欧拉函数是**积性函数** —— 当 `gcd(a, b) == 1` 时，`φ(ab) = φ(a) × φ(b)`。", tone="violet", size=19.0)
    M.save_slide(s, 20, "phi_def")


def slide_14_phi_sieve() -> None:
    s = M.make_slide(22, "06 · 欧拉函数 φ(n)", "线性筛批量求 φ(1..n)（对齐个人模板 `欧拉函数.md`）")
    C.add_code_box(
        s, "s14-code", 64, 152, 620,
        [
            "phi[1] = 1;",
            "for (int i = 2; i <= n; i++)",
            "{",
            "    if (!flag[i])",
            "        ans[++tot] = i, phi[i] = i - 1;",
            "    for (int j = 1; j <= tot && i * ans[j] <= n; j++)",
            "    {",
            "        flag[i * ans[j]] = true;",
            "        if (i % ans[j] == 0)",
            "        {",
            "            phi[i * ans[j]] = phi[i] * ans[j];",
            "            break;",
            "        }",
            "        phi[i * ans[j]] = phi[i] * (ans[j] - 1);",
            "    }",
            "}",
        ],
        title="phi_sieve.cpp", hl_lines=[5, 9, 11, 12, 14], size_px=17.0, line_h_px=23.2, head_h=34, pad_y=10,
    )
    with s.group("s14-r", bounds=Rect(704, 152, 512, 422)) as g:
        C.add_card_in(g, 704, 152, 512, 130, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 730, 170, 464, "① i 本身是质数", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 730, 208, 464, "`1..i-1` 全与 `i` 互质 → **`phi[i] = i - 1`**。", size=17.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 704, 298, 512, 130, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 730, 316, 464, "② i % p == 0（p 已在 i 质因子里）", size=19.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 730, 354, 464, "不新增 `(1 - 1/p)` 因子，仅乘 **`p`**：\n`phi[i * p] = phi[i] * p`，随后 **`break`**！", size=17.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 704, 444, 512, 130, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 730, 462, 464, "③ i % p != 0（p 与 i 互质）", size=19.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 730, 500, 464, "直接用积性性质：`phi[i * p] = phi[i] * phi[p]`\n= **`phi[i] × (p - 1)`**！", size=17.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s14-call", 64, 598, 1152, 56, "顺手防溢出：循环条件 `i * ans[j] <= n` 当 `n = 10^{7}` 时可改写成 `ans[j] <= n / i`。", tone="sky", size=18.5)
    M.save_slide(s, 22, "phi_sieve")


def slide_15_euler_and_fermat() -> None:
    s = M.make_slide(24, "07 · 欧拉定理", "从费马小定理 → 欧拉定理 → 扩展欧拉定理")
    with s.group("s15-cards", bounds=Rect(64, 154, 1152, 316)) as g:
        specs = [
            ("费马小定理（最窄）", "slate", "p 为质数，gcd(a, p) = 1", "a^{p-1} ≡ 1 (mod p)", "指数可对 p - 1 取模"),
            ("欧拉定理（居中）", "sky", "m 任意，但需 gcd(a, m) = 1", "a^{φ(m)} ≡ 1 (mod m)", "指数可对 φ(m) 取模"),
            ("扩展欧拉定理（最强！）", "mint", "m 任意，a 无需与 m 互质！", "b ≥ φ(m) 时：\na^{b} ≡ a^{b%φ(m) + φ(m)}", "通杀所有底数与模数！"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, cond, eq, note) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 154, cw, 316, tone=tn, radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 22, 178, cw - 44, tt, size=20.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x + 22, 222, cw - 44, cond, size=17.0, color=C.TEXT_SUB, align="center", leading=1.2)
            C.add_card_in(g, x + 22, 274, cw - 44, 108, tone="white", radius=12)
            C.add_rich_text_in(g, x + 22, 404, cw - 44, note, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
    for i, (tex, sz, pad) in enumerate([
        (r"a^{p-1} \equiv 1 \pmod p", 20.0, 24),
        (r"a^{\varphi(m)} \equiv 1 \pmod m", 20.0, 24),
        (r"a^b \equiv a^{b \bmod \varphi(m) + \varphi(m)} \pmod m", 15.5, 24),
    ]):
        x = 64 + i * (cw + 18)
        C.add_formula(s, f"s15-eq-{i}", tex, x + pad, 282, cw - 2 * pad, 92, size=sz, color=C.TEXT)
    with s.group("s15-bot", bounds=Rect(64, 490, 1152, 88)) as g:
        C.add_card_in(g, 64, 490, 1152, 88, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 90, 490, 1100, "反例警示：`2^{k} mod 12`（不互质！）：`2^{0}=1, 2^{1}=2, 2^{2}=4, 2^{3}=8, 2^{4}=4...`\n若死套 `b mod φ(12)`：`2^{4} mod 12 = 2^{0} = 1` → **大错特错！（真实值是 `4`）**", size=17.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=88, leading=1.35)
    C.add_callout(s, "s15-call", 64, 598, 1152, 56, "为什么必须「**加一个 `φ(m)`**」？下一页的 ρ 形蝌蚪图让你一眼彻底悟透！", tone="mint", size=19.0)
    M.save_slide(s, 24, "euler_and_fermat")


def slide_16_rho_intuition() -> None:
    s = M.make_slide(27, "07 · ρ 形环图", "一目了然：扩展欧拉定理为什么必须 `+ φ(m)`？")
    with s.group("s16-diag", bounds=Rect(64, 152, 580, 422)) as g:
        C.add_card_in(g, 64, 152, 580, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 172, 376, 32, "a^{k} mod m 的 ρ 形轨迹（2^{k} mod 12）", tone="sky", size=16.0)
        M.draw_rho_diagram(g, 110, 236, compact=False)
        C.add_rich_text_in(g, 88, 496, 532, "只有「**柄部长度 ≤ φ(m)**」且「**环长整除 φ(m)**」\n才能保证 `b ≥ φ(m)` 时一定已经**掉进环里**！", size=17.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.38)
    with s.group("s16-r", bounds=Rect(664, 152, 552, 422)) as g:
        C.add_card_in(g, 664, 152, 552, 198, tone="pink", radius=16, accent_left="#E86CA0")
        C.add_rich_text_in(g, 690, 172, 502, "情况 ①：b < φ(m)（可能还在柄部！）", size=19.5, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 690, 214, 502, "绝不能加 `φ(m)`（一加就跳进环里变错了）！\n原封不动计算 **`qpow(a, b, m)`**。\n例：`2^{1} mod 12 = 2`（若错加 `φ=4` 得 `2^{5}=8` ×）。", size=17.5, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 664, 370, 552, 204, tone="mint", radius=16, accent_left="#10B981")
        C.add_rich_text_in(g, 690, 390, 502, "情况 ②：b ≥ φ(m)（一定已在环内！）", size=19.5, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 690, 432, 502, "先把 `b` 对 `φ(m)` 取余压小，再**多加 1 个 `φ(m)`** 把位置推回环里！\n例：`2^{4} mod 12` → `2^{4%4 + 4} mod 12 = 4` √！\n指数为 `10^{20}` 时 → `2^{0 + 4} mod 12 = 4` √！", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s16-call", 64, 598, 1152, 56, "口诀：**「边读边取模，溢出标 `big = true`；最后 `if (big) b += phi;`」** —— 一行 `if` 解决所有不互质！", tone="mint", size=18.5)
    M.save_slide(s, 27, "rho_intuition")


def slide_17_p5091_stmt() -> None:
    s = M.make_slide(29, "08 · 母题三 P5091", "洛谷 P5091《扩展欧拉定理》：处理千万位指数")
    with s.group("s17-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "求 **`a^{b} mod m`** 的值",
            "`1 ≤ a ≤ 10^{9}`，`1 ≤ m ≤ 10^{8}`",
            "**`1 ≤ b ≤ 10^{20000000}`**（两千万位数字！）",
            "不保证 `a` 与 `m` 互质，也不保证 `m` 是质数",
        ], size=19.0, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "样例 1：`2 7 4` → **`2`** √\n测试 2（不互质）：`2 12 10^{20}` → **`4`** √", size=18.0, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.42)
    with s.group("s17-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "技", "用 string 边读边压扁超大指数", tone="sky", accent_top=C.PRIMARY)
        C.add_code_box_in(
            g, 680, by + 6, 512,
            [
                "ll b = 0;",
                "bool big = false;",
                "for (int i = 0; i < (int)s.size(); i++)",
                "{",
                "    b = b * 10 + (s[i] - '0');",
                "    if (b >= phi)",
                "    {",
                "        big = true;",
                "        b %= phi;",
                "    }",
                "}",
                "if (big)",
                "    b += phi;",
            ],
            title="read_big_exp.cpp", hl_lines=[5, 8, 9, 13], size_px=15.5, line_h_px=19.0, head_h=28, pad_y=6,
        )
        C.add_rich_text_in(g, 680, 516, 512, "注意 **`big` 一旦置 `true` 就永不回 `false`**！", size=17.0, color="#BE2E6B", bold=True, align="center", leading=1.0)
    C.add_callout(s, "s17-call", 64, 598, 1152, 56, "特别边界：当 `m = 1` 时，`qpow` 初始写 `ll ret = 1 % m;`，否则 `b = 0` 会错输出 `1`（应为 `0`）！", tone="pink", size=18.5)
    M.save_slide(s, 29, "p5091_stmt")


def build_part2() -> None:
    slide_13_phi_def()
    slide_14_phi_sieve()
    slide_15_euler_and_fermat()
    slide_16_rho_intuition()
    slide_17_p5091_stmt()
    for idx, (st, en, hl, c1t, c1b, c2t, c2txt, call, tn) in enumerate([
        (1, 15, [4, 7, 11, 13], "试除求 φ(m)", ["只需 `O(√m)` 时间", "每次整除先除后乘防爆", "遇到 `m=10^{9}` 仅 3 万步"], "为什么不直接线性筛？", "本题 `m` 只有一个且最大 `10^{8}`，单点试除 `O(√m)` 只需 0.1ms 且零内存！", "提示：第 12–13 行 `while (m % i == 0) m /= i;` 把重复质因子一次除尽。", "sky"),
        (20, 32, [22, 27, 28], "安全快速幂", ["第 22 行：`ret = 1 % m` 防 `m=1`", "第 27–28 行：`(__int128)` 防爆乘", "返回前确保对 `m` 取模"], "防溢出细节", "`m ≤ 10^{8}` 时 `m * m = 10^{16}` 还在 `ll` 内；强转 `__int128` 连 `m ≤ 10^{18}` 也能秒杀！", "记住：`qpow(a, 0, 1)` 必须返回 `0`，所以初值是 `1 % m`。", "violet"),
        (33, 45, [39, 40, 45], "快读与字符串", ["`m ≤ 10^{8}` 用 `ll` 稳妥", "`string s` 直接吃下千万位指数", "立即算出 `phi = getPhi(m)`"], "为何不写 char[]？", "`string` 自动扩容，不怕 `b` 有 2×10^{7} 位爆静态数组（若卡时可改 `getchar` 边读边模）。", "若题面 `|b| = 2×10^{7}` 且时限紧，用 `getchar()` 省去 20MB 内存！", "sky"),
        (46, 56, [48, 49, 53, 54], "降幂收尾", ["`b >= phi` 时置 `big = true` 并取模", "循环结束后 `if (big) b += phi;`", "最后输出 `qpow(a, b, m)`"], "实测验收结果", "`2 7 4` → **`2`** √\n`2 12 10^{20}` → **`4`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！", "扩展欧拉定理 56 行满血通关！下面进入避坑与 Stage 4 半程总结。", "mint"),
    ]):
        pg = 31 + idx
        s = M.make_slide(pg, f"08 · 母题三代码 ({idx+1}/4)", f"P5091 源码：{'O(√m) 试除求 φ(m)' if idx==0 else ('大质因子收尾与安全快速幂' if idx==1 else ('字符串读入超大指数' if idx==2 else '边读边模与编译验收'))}")
        C.add_code_box(
            s, f"s{pg}-code", 64, 150, 686, M.P5091_CODE[st - 1:en],
            title=f"P5091_extEuler.cpp (L{st}-{en})", hl_lines=hl, size_px=17.5, line_h_px=22.5, head_h=34, pad_y=10, start_ln=st,
        )
        with s.group(f"s{pg}-r", bounds=Rect(770, 150, 446, 434)) as g:
            C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, 794, 170, 398, c1t, size=20.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_bullets_in(g, 794, 210, 398, c1b, size=17.5, bullet_color=C.TONES[tn]["strong"], space_after=10)
            C.add_card_in(g, 770, 392, 446, 192, tone=tn, radius=16)
            C.add_rich_text_in(g, 794, 412, 398, c2t, size=20.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 794, 452, 398, c2txt, size=17.5, color=C.TEXT, leading=1.4)
        C.add_callout(s, f"s{pg}-call", 64, 602, 1152, 52, call, tone=tn, size=18.5)
        M.save_slide(s, pg, f"p5091_code{idx+1}")
