"""Part 1 (Slides 1–12): Cover, Map, CRT Blocks, exCRT Merge & P1495 Code."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _p1495_code(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "sky") -> None:
    s = M.make_slide(page, f"04 · 母题一代码 ({part})", title)
    wide = (page == 9)
    cw = 796 if wide else 686
    rx = cw + 84
    rw = 1216 - rx
    sz = 16.0 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P1495_CODE[start - 1:end],
        title=f"P1495_crt.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=25.0, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, c1b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p1495_code{part[0]}")


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 40 讲",
        title_lines=["中国剩余定理、exCRT", "与欧拉定理"],
        subtitle_en="CRT, exCRT & Extended Euler's Theorem",
        intro="从「物不知数」正交积木到非互质方程合并，\n再用 ρ 形环图秒懂大指数降幂，圆满达成 Stage 4 半程碑！",
        tags=[("CRT / exCRT", "sky"), ("欧拉函数", "violet"), ("扩展欧拉降幂", "mint")],
        title_size=48.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "核心模型预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 240, tone="white", radius=14, border_w=1.2)
    M.draw_rho_diagram(pv, 796, 224, compact=True)
    C.add_rich_text_in(pv, 780, 404, 392, "2^{k} mod 12：柄 1→2，环 4→8→4 永循环", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_card_in(pv, 764, 454, 424, 52, tone="violet", radius=12)
    C.add_rich_text_in(pv, 780, 454, 392, "a^{b} ≡ a^{b mod φ(m) + φ(m)}  (b ≥ φ(m))", size=16.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=52, leading=1.0)
    for i, (lbl, tn) in enumerate([("P1495 CRT", "sky"), ("P4777 exCRT", "violet"), ("P5091 降幂", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "同余体系终极拼图：三大定理与三大母题")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 220)) as g:
        specs = [
            ("tabler-outline/layers-linked", "主线一 · CRT 构造", "sky", [
                "模数**两两互质**的同余方程组",
                "正交积木法 `M_{i} · t_{i} ≡ 1 (mod m_{i})`",
                "直接累加，**`__int128`** 防爆乘",
            ]),
            ("tabler-outline/arrows-diff", "主线二 · exCRT 合并", "violet", [
                "模数**不互质**时 CRT 彻底失效",
                "用 `exgcd` **两两联立**成新方程",
                "`c % g != 0` 立即判无解",
            ]),
            ("tabler-outline/refresh", "主线三 · 欧拉函数与降幂", "mint", [
                "`φ(n)` 线性筛与 `O(√n)` 试除",
                "扩展欧拉定理通杀**任意底数**",
                "`ρ` 形环图彻底理解 `+ φ(m)`",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 148, cw, 220, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 166, cw - 40, ic, tt, tone=tn, title_size=21.5)
            C.add_bullets_in(g, x + 20, by + 6, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=10)
    with s.group("s2-tbl", bounds=Rect(64, 388, 1152, 198)) as g:
        C.add_table_in(
            g, 64, 388, 1152, 198,
            headers=["配套母题", "核心算法", "最容易翻车的细节", "复杂度"],
            rows=[
                ["洛谷 P1495《曹冲养猪》", "标准 CRT + 个人模板", "三项连乘爆 ll → __int128", "O(n log M)"],
                ["洛谷 P4777《EXCRT》", "exgcd 逐条合并同余式", "先算 c%g 判无解，再乘 __int128", "O(n log M)"],
                ["洛谷 P5091《扩展欧拉定理》", "边读边模 φ(m) + 快速幂", "只有 b ≥ φ(m) 才加 φ(m)", "O(√m + |b|)"],
            ],
            col_widths=[2.7, 2.55, 3.25, 1.5],
            header_size=18.5,
            cell_size=18.0,
            aligns=["start", "center", "start", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    C.add_callout(s, "s2-call", 64, 602, 1152, 54, "Stage 4 半程碑：学完第 40 讲，基础到提高级数论（筛法 / 扩欧 / 逆元 / CRT / 欧拉）全部闭环！", tone="sky", size=19.0)
    M.save_slide(s, 2, "map")


def slide_03_crt_intuition() -> None:
    s = M.make_slide(3, "02 · CRT 构造直觉", "《孙子算经》物不知数：三枚「正交单位积木」")
    with s.group("s3-top", bounds=Rect(64, 152, 1152, 108)) as g:
        C.add_card_in(g, 64, 152, 1152, 108, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 170, 1100, "经典问题：找最小非负整数 `x`，满足 `x ≡ 2 (mod 3)`、`x ≡ 3 (mod 5)`、`x ≡ 2 (mod 7)`。", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 210, 1100, "破局天才想法：**造出 3 块互相不打架的积木** —— 每块积木在自己那家余 `1`，在别家全余 `0`！", size=18.5, color=C.TEXT, leading=1.0)
    with s.group("s3-blocks", bounds=Rect(64, 280, 1152, 224)) as g:
        blocks = [
            ("积木 1：70", "sky", "5 × 7 × 2 = 70", "mod 3 ≡ **1**\nmod 5 ≡ 0\nmod 7 ≡ 0", "× 2 份 → 140"),
            ("积木 2：21", "violet", "3 × 7 × 1 = 21", "mod 3 ≡ 0\nmod 5 ≡ **1**\nmod 7 ≡ 0", "× 3 份 → 63"),
            ("积木 3：15", "mint", "3 × 5 × 1 = 15", "mod 3 ≡ 0\nmod 5 ≡ 0\nmod 7 ≡ **1**", "× 2 份 → 30"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, expr, mods, mult) in enumerate(blocks):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 280, cw, 224, tone=tn, radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 20, 298, cw - 40, tt, size=21.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x + 20, 334, cw - 40, expr, size=16.5, color=C.TEXT_SUB, latin_font=C.F_CODE, align="center", leading=1.0)
            C.add_card_in(g, x + 24, 366, cw - 48, 86, tone="white", radius=10)
            C.add_rich_text_in(g, x + 36, 366, cw - 72, mods, size=16.5, color=C.TEXT, align="center", valign="middle", box_h=86, leading=1.22)
            C.add_rich_text_in(g, x + 20, 464, cw - 40, mult, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
    with s.group("s3-ans", bounds=Rect(64, 520, 1152, 60)) as g:
        C.add_card_in(g, 64, 520, 1152, 60, tone="mint", radius=12)
        C.add_rich_text_in(g, 88, 520, 1104, "相加取模：`140 + 63 + 30 = 233`　→　`233 mod (3×5×7=105) =` **`23`** √！", size=20.0, bold=True, color="#047857", align="center", valign="middle", box_h=60, leading=1.0)
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "为什么积木一定造得出来？因为 `m_{i}` 两两互质 → `M_{i} = M / m_{i}` 与 `m_{i}` 互质 → 逆元 `t_{i}` 必存在！", tone="sky", size=18.5)
    M.save_slide(s, 3, "crt_intuition")


def slide_04_crt_formula() -> None:
    s = M.make_slide(4, "02 · CRT 构造直觉", "标准中国剩余定理（CRT）公式与个人模板对照")
    with s.group("s4-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "式", "四步构造算法", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 8, 512, [
            "① 计算总模数乘积 `M = m_{1} × m_{2} × ... × m_{n}`",
            "② 对每个方程算出 `M_{i} = M / m_{i}`",
            "③ 用 **`exgcd`** 求逆元 `s_{i} = inv(M_{i}, m_{i})`（注意 `m_{i}` 未必是质数，不能用费马小定理！）",
            "④ 累加 `ans = ∑ (r_{i} × s_{i} × M_{i}) mod M`",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 88, 466, 512, 76, tone="mint", radius=12)
        C.add_rich_text_in(g, 102, 466, 484, "通解：`x = (ans mod M + M) mod M + k × M`", size=18.0, bold=True, color="#047857", align="center", valign="middle", box_h=76, leading=1.0)
    with s.group("s4-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "!", "CRT 的两大硬性限制", tone="pink", accent_top="#E86CA0")
        C.add_bullets_in(g, 680, by + 12, 512, [
            "**限制一**：必须保证所有 `m_{i}` **两两互质**（只要有一对 `gcd > 1`，逆元不存在，CRT 直接报废！）",
            "**限制二**：连乘 `yu[i] * s[i] * (M / m[i])` 极易高达 `10^{36}` → **务必强制转 `(__int128)`**！",
        ], size=18.5, bullet_color="#E86CA0", space_after=18)
        C.add_card_in(g, 680, 430, 512, 112, tone="violet", radius=12)
        C.add_rich_text_in(g, 700, 430, 472, "本讲代码直接沿用你的个人模板 `中国剩余定理.md`（仅清理未用变量 `d` 以通过 `-Werror` 零警告验收）。", size=17.5, color="#6D28D9", align="center", valign="middle", box_h=112, leading=1.38)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "顺便记住：**即使考试只学一个模板，也建议把下一章的 exCRT 练成肌肉记忆**——因为它同时通杀互质与非互质！", tone="violet", size=18.5)
    M.save_slide(s, 4, "crt_formula")


def slide_05_crt_vs_excrt() -> None:
    s = M.make_slide(5, "03 · exCRT 合并", "CRT vs exCRT：从「一次性拼积木」到「两两滚雪球」")
    with s.group("s5-flow", bounds=Rect(64, 152, 1152, 176)) as g:
        C.add_card_in(g, 64, 152, 1152, 176, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 224, 32, "exCRT 阶梯合并流水线", tone="violet", size=16.0)
        nodes = [
            (88, 224, 210, 76, "初始状态", "ans = 0, mod = 1", "slate"),
            (358, 224, 230, 76, "合并方程 1", "x ≡ r1 (mod m1)", "sky"),
            (648, 224, 230, 76, "合并方程 2", "x ≡ r2 (mod m2)", "violet"),
            (938, 224, 250, 76, "新总方程", "x ≡ ans (mod lcm)", "mint"),
        ]
        for x, y, w, h, tt, sub, tn in nodes:
            C.add_flow_node_in(g, x, y, w, h, tt, subtitle=sub, tone=tn, title_size=18.0, sub_size=16.0)
        for ax in (306, 596, 886):
            C.add_arrow_in(g, ax, 262, ax + 44, 262, color="#8B5CF6", width=2.8)
    with s.group("s5-der", bounds=Rect(64, 348, 1152, 230)) as g:
        C.add_card_in(g, 64, 348, 650, 230, tone="white", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 368, 600, "两方程合并的代数推演（就 4 行！）", size=20.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 90, 410, 600, [
            "已合解：`x = ans + k_{1} × mod`；新约束：`x = r + k_{2} × m`",
            "联立相减：**`mod × k_{1} - m × k_{2} = r - ans`**（设 `c = r - ans`）",
            "调用 `g = exgcd(mod, m, k1, k2)`",
            "若 **`c % g != 0`** → 裴蜀定理判**无解（输出 -1）**！",
        ], size=17.5, bullet_color="#8B5CF6", space_after=8)
        C.add_card_in(g, 736, 348, 480, 230, tone="mint", radius=16, accent_left="#10B981")
        C.add_rich_text_in(g, 762, 368, 430, "更新通解三行式", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 762, 414, 430, "`step = m / g`\n`k1 = ((__int128)k1 * (c / g)) % step`\n`ans += k1 * mod`\n**`mod = mod / g × m`**（即 `lcm`！）", size=17.5, bold=True, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "防溢出三连：先除后乘 `mod / g * m`；先取正 `c = ((r - ans) % m + m) % m`；`k1` 乘法强转 `__int128`！", tone="amber", size=18.5)
    M.save_slide(s, 5, "crt_vs_excrt")


def slide_06_excrt_trace() -> None:
    s = M.make_slide(6, "03 · 样例手推", "exCRT 合并追踪：有解样例 809 与无解反例 -1")
    with s.group("s6-tbl", bounds=Rect(64, 152, 1152, 272)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 272,
            headers=["步骤", "并入方程", "g = gcd(mod, m)", "c = (r-ans) mod m", "合并后 (ans, mod)"],
            rows=[
                ["第 1 步", "x ≡ 6 (mod 11)", "gcd(1, 11) = 1", "6 (k1 = 6)", "(6, 11)"],
                ["第 2 步", "x ≡ 9 (mod 25)", "gcd(11, 25) = 1", "3 (k1 = 23)", "(259, 275)"],
                ["第 3 步", "x ≡ 17 (mod 33)", "gcd(275, 33) = 11", "22 (k1 = 2)", "(809, 825) √"],
            ],
            col_widths=[1.35, 2.2, 2.2, 2.25, 2.0],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["white", "sky", "mint"],
        )
    with s.group("s6-fix", bounds=Rect(64, 444, 1152, 134)) as g:
        C.add_card_in(g, 64, 444, 560, 134, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 88, 464, 512, "√ 逐项验算最终解 x = 809", size=19.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 88, 502, 512, "`259 + 2 × 275 = 809`（`mod = lcm(275, 33) = 825`）\n`809%11=6` √，`809%25=9` √，`809%33=17` √！", size=17.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 656, 444, 560, 134, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 680, 464, 512, "× 无解反例：x ≡ 1 (mod 4), x ≡ 2 (mod 6)", size=19.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 680, 502, 512, "`g = gcd(4, 6) = 2`，而 `c = 2 - 1 = 1`；\n`1 % 2 != 0` → 奇偶矛盾，立刻输出 **`-1`**！", size=17.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s6-call", 64, 598, 1152, 56, "注意第 3 步：虽然 `gcd(275, 33) = 11 > 1` 不互质，但 `22 % 11 == 0`，exCRT 依然完美合并！", tone="mint", size=18.5)
    M.save_slide(s, 6, "excrt_trace")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_crt_intuition()
    slide_04_crt_formula()
    slide_05_crt_vs_excrt()
    slide_06_excrt_trace()
    _p1495_code(
        7, "1/3", "P1495 源码：exgcd 模板（对齐个人代码）", 1, 15, [7, 9, 10, 11, 14, 15],
        "模板传承", ["直接沿用 `中国剩余定理.md`", "`yu[], m[], s[]` 命名一致", "返回值 `d` 为最大公约数"],
        "为何改用 __int128？", "在 P1495 中，所有模数乘积可达 `10^{18}`，三项相乘可达 `10^{36}`，普通 `ll` 必然溢出 WA！",
        "记住：本讲已把个人模板里未使用的变量 `d` 清理掉，通过 `-Werror` 零警告！", "sky",
    )
    _p1495_code(
        8, "2/3", "P1495 源码：exgcd 逆元与读入模数乘积", 16, 30, [16, 20, 23, 24],
        "逆元实现", ["`inv(a, b)` 内部调 `exgcd`", "`(x % b + b) % b` 保证正逆元", "仅需 `gcd(a, b) == 1` 无需质数"],
        "千万别用费马小定理！", "P1495 模数只保证「两两互质」，可能是 `4, 9, 25` 等合数，用费马小定理必 WA！",
        "牢记：`inv(M / m[i], m[i])` 求的是模 `m[i]` 下的逆元。", "violet",
    )
    _p1495_code(
        9, "3/3", "P1495 源码：__int128 累加与实测验收", 31, 44, [36, 38, 41, 42],
        "关键 3 行", ["第 38 行：`s[i] = inv(prod/m[i], m[i])`", "第 41 行：`(__int128)` 强转防爆乘", "第 42 行：转正输出最小非负解"],
        "实测验收结果", "物不知数 `(3,2)(5,3)(7,2)` → **`23`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "CRT 完整 44 行通关！接着看通杀非互质模数的 exCRT 源码。", "mint",
    )
    # exCRT 3 code slides
    for idx, (st, en, hl, c1t, c1b, c2t, c2txt, call, tn) in enumerate([
        (1, 15, [4, 6, 7, 13, 14], "复用 exgcd", ["无需 `Maxn` 数组，边读边合！", "空间复杂度直接降为 **`O(1)`**", "仍保持 `swap(x, y)` 简洁写法"], "无需存方程组", "exCRT 滚动合并只需要维护当前总方程 `(ans, mod)`，读一条并一条，超省内存！", "初值设为 `ans = 0, mod = 1`（代表所有整数 `x ≡ 0 (mod 1)`）。", "violet"),
        (16, 30, [23, 28, 30], "判无解与 c 转正", ["第 28 行：`c = ((r-ans)%m + m) % m`", "第 30 行：`g = exgcd(mod, m, k1, k2)`", "第 31 行：`c % g != 0` 直接 `-1`"], "为什么要先取 c >= 0？", "防止 `r - ans` 是大负数导致后续取模出现负余数，稳稳保证 `0 ≤ c < m`。", "记住：无解条件 `c % g != 0` 必须放在除法 `c / g` 之前！", "pink"),
        (31, 45, [31, 36, 37, 39, 40], "更新通解三行", ["第 36 行：`step = m / g`", "第 37 行：`(__int128)` 防爆 `ll`", "第 40 行：`mod = mod / g * m`"], "实测验收结果", "有解 `(11,6)(25,9)(33,17)` → **`809`** √\n无解 `(4,1)(6,2)` → **`-1`** √\n零警告编译通过！", "仅 45 行通杀互质与非互质同余方程组！接下来进入欧拉定理。", "mint"),
    ]):
        pg = 10 + idx
        s = M.make_slide(pg, f"05 · 母题二代码 ({idx+1}/3)", f"P4777 exCRT 源码：{'exgcd 与 O(1) 状态' if idx==0 else ('判无解与正余数处理' if idx==1 else '合并更新与编译验收')}")
        C.add_code_box(
            s, f"s{pg}-code", 64, 150, 686, M.P4777_CODE[st - 1:en],
            title=f"P4777_excrt.cpp (L{st}-{en})", hl_lines=hl, size_px=17.5, line_h_px=24.5, head_h=34, pad_y=10, start_ln=st,
        )
        with s.group(f"s{pg}-r", bounds=Rect(770, 150, 446, 434)) as g:
            C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, 794, 170, 398, c1t, size=20.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_bullets_in(g, 794, 210, 398, c1b, size=17.5, bullet_color=C.TONES[tn]["strong"], space_after=10)
            C.add_card_in(g, 770, 392, 446, 192, tone=tn, radius=16)
            C.add_rich_text_in(g, 794, 412, 398, c2t, size=20.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 794, 452, 398, c2txt, size=17.5, color=C.TEXT, leading=1.4)
        C.add_callout(s, f"s{pg}-call", 64, 602, 1152, 52, call, tone=tn, size=18.5)
        M.save_slide(s, pg, f"p4777_code{idx+1}")
