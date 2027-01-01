"""Visual teaching slides added to Lecture 40 (14 slides -> total 40)."""

from __future__ import annotations

import math

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _draw_nodes(g, nodes, *, r: float = 26.0, size: float = 20.0) -> None:
    for nid, (cx, cy, lbl, tn) in nodes.items():
        t = C.TONES[tn]
        g.circle(cx, cy, r, fill=t["fill"], stroke=t["strong"], stroke_width=2.4)
        C.add_rich_text_in(g, cx - r, cy - r, r * 2, lbl, size=size, bold=True, color=t["text"], align="center", valign="middle", box_h=r * 2, leading=1.0)


def _curved_arrow(g, x1: float, y1: float, cx: float, cy: float, x2: float, y2: float, *, color: str, sw: float = 2.6, r: float = 22.0) -> None:
    dx1, dy1 = cx - x1, cy - y1
    l1 = math.hypot(dx1, dy1) or 1.0
    sx, sy = x1 + dx1 / l1 * (r + 3.0), y1 + dy1 / l1 * (r + 3.0)
    dx2, dy2 = x2 - cx, y2 - cy
    l2 = math.hypot(dx2, dy2) or 1.0
    ex, ey = x2 - dx2 / l2 * (r + 6.0 + sw), y2 - dy2 / l2 * (r + 6.0 + sw)
    g.path(f"M {sx:.1f},{sy:.1f} Q {cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}", fill="none", stroke=color, stroke_width=sw, marker_end="arrow", marker_size="med")


def slide_04_crt_clock_bijection_viz() -> None:
    s = M.make_slide(4, "02 · CRT 双射直觉", "3×5 网格双射：0..14 中每个数都有唯一余数坐标！")
    with s.group("s4v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 320, 30, "行 = x mod 3，列 = x mod 5", tone="sky", size=16.0)
        C.add_table_in(
            g, 88, 222, 512, 260,
            headers=["mod 3 \\ 5", "0", "1", "2", "3", "4"],
            rows=[
                ["0", "0", "6", "12", "3", "9"],
                ["1", "10", "1", "7", "13", "4"],
                ["2", "5", "11", "2", "8", "14"],
            ],
            col_widths=[1.4, 0.9, 0.9, 0.9, 0.9, 0.9],
            header_size=16.5, cell_size=17.5,
            aligns=["center"] * 6,
            row_tones=["white", "sky", "mint"],
        )
        C.add_rich_text_in(g, 88, 502, 512, "gcd(3, 5) = 1 → 0..14 恰好填满 15 格，不重不漏！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    with s.group("s4v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "唯", "CRT 唯一性定理几何意义", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 680, by + 18, 512, [
            "每个整数 `x` 在 `[0, M-1]` 中对应唯一的余数元组 `(x%m1, x%m2, ...)`",
            "反之，给定任意合法余数元组，在 `[0, M-1]` 内**必有且仅有 1 个**解",
            "例如查 `(mod 3=2, mod 5=3)` → 直接定位 **`x = 8`**！",
        ], size=18.0, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 680, 456, 512, 86, tone="violet", radius=12)
        C.add_rich_text_in(g, 700, 456, 472, "所有通解集合：`x = x0 + k · M`（周期恰好为 M = 15）", size=17.0, bold=True, color="#6D28D9", align="center", valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s4v-call", 64, 598, 1152, 56, "只有当模数两两互质时，这个余数网格才会严格形成「一一对应（双射）」！", tone="sky", size=18.5)
    M.save_slide(s, 4, "crt_clock_bijection_viz")


def slide_05_crt_basis_construction_viz() -> None:
    s = M.make_slide(5, "02 · 正交基表", "CRT Kronecker 正交表：为什么三块积木互不干扰？")
    with s.group("s5v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_table_in(
            g, 96, 190, 1088, 250,
            headers=["基向量 e_{i} = M_{i}·t_{i}", "对 m1=3 取模", "对 m2=5 取模", "对 m3=7 取模", "乘上余数 r_{i}"],
            rows=[
                ["e1 = 35 × 2 = 70", "1（亮灯）", "0（静音）", "0（静音）", "2 × 70 = 140"],
                ["e2 = 21 × 1 = 21", "0（静音）", "1（亮灯）", "0（静音）", "3 × 21 = 63"],
                ["e3 = 15 × 1 = 15", "0（静音）", "0（静音）", "1（亮灯）", "2 × 15 = 30"],
            ],
            col_widths=[2.6, 1.8, 1.8, 1.8, 2.2],
            header_size=17.5, cell_size=17.0,
            aligns=["center"] * 5,
            row_tones=["sky", "violet", "mint"],
        )
        C.add_card_in(g, 96, 466, 1088, 76, tone="mint", radius=12)
        C.add_rich_text_in(g, 120, 466, 1040, "对角线全是 1，其余全是 0！相加 140+63+30 = 233，对 105 取模得 23 √", size=18.5, bold=True, color="#047857", align="center", valign="middle", box_h=76, leading=1.0)
    C.add_callout(s, "s5v-call", 64, 598, 1152, 56, "正交思维在线性代数与数论里一脉相承：就像标准基 `(1,0,0), (0,1,0), (0,0,1)`！", tone="violet", size=18.5)
    M.save_slide(s, 5, "crt_basis_construction_viz")


def slide_07_crt_example_trace_viz() -> None:
    s = M.make_slide(7, "02 · 验算卡", "手算核验 x = 23：每一步都清清楚楚！")
    with s.group("s7v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#10B981")
        specs = [
            ("mod 3 = 2", "23 = 7 × 3 + 2", "目标余数 2 → √", "sky"),
            ("mod 5 = 3", "23 = 4 × 5 + 3", "目标余数 3 → √", "violet"),
            ("mod 7 = 2", "23 = 3 × 7 + 2", "目标余数 2 → √", "mint"),
        ]
        cw = 340
        for i, (tt, eq, ok, tn) in enumerate(specs):
            x = 104 + i * (cw + 26)
            C.add_card_in(g, x, 206, cw, 224, tone=tn, radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 20, 232, cw - 40, tt, size=22.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x + 20, 294, cw - 40, eq, size=19.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_chip_in(g, x + 60, 356, cw - 120, 36, ok, tone="white", size=16.5)
        C.add_card_in(g, 104, 466, 1072, 76, tone="slate", radius=12)
        C.add_rich_text_in(g, 128, 466, 1024, "所有合法整数解：23, 128, 233, 338, ...（相邻差 M = 3 × 5 × 7 = 105）", size=18.5, bold=True, color=C.TEXT, align="center", valign="middle", box_h=76, leading=1.0)
    C.add_callout(s, "s7v-call", 64, 598, 1152, 56, "注意取正：C++ 负数 `% M` 仍是负数，最终输出必写 `(ans % prod + prod) % prod`！", tone="mint", size=18.5)
    M.save_slide(s, 7, "crt_example_trace_viz")


def slide_10_excrt_merge_geom_viz() -> None:
    s = M.make_slide(10, "03 · 合并几何图", "exCRT 合并两方程：新周期为什么恰好是 lcm(m1, m2)？")
    with s.group("s10v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 174, 340, 30, "例：x mod 4 = 1 与 x mod 6 = 3", tone="violet", size=16.0)
        C.add_array_strip_in(g, 112, 230, ["1", "5", "9", "13", "17", "21", "25"], indices=["+4", "+4", "+4", "+4", "+4", "+4", "+4"], tones=["sky", "slate", "slate", "mint", "slate", "slate", "mint"], cell_w=120, cell_h=52, gap=16, center_in=(112, 1056), val_size=20.0)
        C.add_array_strip_in(g, 112, 326, ["3", "9", "15", "21", "27"], indices=["+6", "+6", "+6", "+6", "+6"], tones=["slate", "mint", "slate", "mint", "slate"], cell_w=120, cell_h=52, gap=16, center_in=(112, 1056), val_size=20.0)
        C.add_card_in(g, 112, 424, 1056, 110, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 144, 424, 992, "共同落点（绿色高亮）：**9, 21, 33, ...**  →  合成为 **`x mod 12 = 9`**！\n其中新模数 `12 = lcm(4, 6) = 4 / gcd(4, 6) × 6`（先除后乘防溢出！）", size=18.5, bold=True, color="#047857", align="center", valign="middle", box_h=110, leading=1.42)
    C.add_callout(s, "s10v-call", 64, 598, 1152, 56, "合并一次的时间复杂度仅 `O(log(min(mod, m)))`，就是调用一次 `exgcd`！", tone="violet", size=18.5)
    M.save_slide(s, 10, "excrt_merge_geom_viz")


def slide_11_excrt_no_solution_viz() -> None:
    s = M.make_slide(11, "03 · 无解判据图", "平行永不相交：为什么 gcd(m1, m2) 不整除 r2 - r1 必无解？")
    with s.group("s11v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 290, 30, "√ 有解：x%4=1 与 x%6=3", tone="mint", size=16.0)
        C.add_rich_text_in(g, 88, 232, 512, "gcd(4, 6) = 2，差值 r2 - r1 = 2\n2 能被 2 整除 → **奇偶一致！**", size=18.5, bold=True, color="#047857", align="center", leading=1.45)
        C.add_array_strip_in(g, 116, 336, ["1", "5", "9*", "13", "17"], tones=["slate", "slate", "mint", "slate", "slate"], cell_w=78, cell_h=52, gap=10, center_in=(116, 456))
        C.add_array_strip_in(g, 116, 412, ["3", "9*", "15", "21", "27"], tones=["slate", "mint", "slate", "slate", "slate"], cell_w=78, cell_h=52, gap=10, center_in=(116, 456))
        C.add_rich_text_in(g, 88, 496, 512, "存在交点 x = 9（及每隔 12 出现一次）√", size=17.5, bold=True, color="#047857", align="center", leading=1.0)
    with s.group("s11v-r", bounds=Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 680, 170, 290, 30, "× 无解：x%4=1 与 x%6=2", tone="pink", size=16.0)
        C.add_rich_text_in(g, 680, 232, 512, "gcd(4, 6) = 2，差值 r2 - r1 = 1\n1 不能被 2 整除 → **奇偶矛盾！**", size=18.5, bold=True, color="#BE2E6B", align="center", leading=1.45)
        C.add_array_strip_in(g, 708, 336, ["1", "5", "9", "13", "17"], tones=["sky"] * 5, cell_w=78, cell_h=52, gap=10, center_in=(708, 456))
        C.add_array_strip_in(g, 708, 412, ["2", "8", "14", "20", "26"], tones=["pink"] * 5, cell_w=78, cell_h=52, gap=10, center_in=(708, 456))
        C.add_rich_text_in(g, 680, 496, 512, "上排全奇数、下排全偶数 → 永远无交点 → 输出 -1！", size=17.5, bold=True, color="#BE2E6B", align="center", leading=1.0)
    C.add_callout(s, "s11v-call", 64, 598, 1152, 56, "这就是裴蜀定理：线性方程 `mod·k1 - m·k2 = c` 有整数解的充要条件是 **`gcd(mod, m) | c`**！", tone="pink", size=18.5)
    M.save_slide(s, 11, "excrt_no_solution_viz")


def slide_12_excrt_chain_flow_viz() -> None:
    s = M.make_slide(12, "03 · O(1) 折叠流", "n 条方程怎么滚动合并？只需维持一对变量 (ans, mod)")
    with s.group("s12v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        nodes = [
            ("初值", "ans=0, mod=1", "slate"),
            ("读 eq1", "合成为 (r1, m1)", "sky"),
            ("读 eq2", "合成为 (ans2, lcm)", "violet"),
            ("读 eqN", "输出最终 ans", "mint"),
        ]
        nw, gap = 240, 36
        for i, (t1, t2, tn) in enumerate(nodes):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 224, nw, 84, t1, subtitle=t2, tone=tn, title_size=19.0, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 266, x + nw + gap - 4, 266, color=C.PRIMARY, width=2.8)
        C.add_card_in(g, 88, 362, 1072, 166, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_bullets_in(g, 118, 386, 1012, [
            "**第 1 步**：先判 `c % g != 0`（无解立即 `cout << -1; return 0;`），**绝不先做除法**！",
            "**第 2 步**：`k1 = (ll)((__int128)k1 * (c / g) % step)`，并转正 `(k1 % step + step) % step`。",
            "**第 3 步**：更新 `ans += k1 * mod; mod = mod / g * m; ans = (ans % mod + mod) % mod;`。",
        ], size=18.0, bullet_color="#F59E0B", space_after=12)
    C.add_callout(s, "s12v-call", 64, 598, 1152, 56, "优势：不需要开方程组数组，空间 `O(1)`，且同时兼容互质与非互质模数！", tone="sky", size=18.5)
    M.save_slide(s, 12, "excrt_chain_flow_viz")


def slide_19_overflow_guard_viz() -> None:
    s = M.make_slide(19, "05 · 防爆红线", "为什么 CRT / exCRT 中间连乘必上 __int128？")
    with s.group("s19v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#E86CA0")
        C.add_table_in(
            g, 96, 196, 1088, 224,
            headers=["数据类型", "最大正整数", "安全场景", "在 P1495 / P4777 表现"],
            rows=[
                ["int (32 位)", "2.1 × 10^{9}", "小计数 / 下标", "必溢出（WA）"],
                ["long long (64 位)", "9.2 × 10^{18}", "最终答案 ans 与 mod", "两数相乘 10^{36} 必爆！"],
                ["__int128 (128 位)", "1.7 × 10^{38}", "中间乘法 + 立刻取模", "稳稳 AC √（64 位 GCC）"],
            ],
            col_widths=[2.4, 2.2, 2.5, 3.0],
            header_size=18.0, cell_size=17.5,
            aligns=["center"] * 4,
            row_tones=["pink", "amber", "mint"],
        )
        C.add_card_in(g, 96, 452, 1088, 86, tone="sky", radius=12)
        C.add_rich_text_in(g, 120, 452, 1040, "记住：求 lcm 永远先除后乘 `mod / g * m`；中间乘法强转 `(__int128)` 后立刻 `% mod` 转回 `ll`！", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s19v-call", 64, 598, 1152, 56, "注意：`cin/cout` 不能直接读写 `__int128`，它只用来包裹中间乘法表达式再转回 `ll`！", tone="amber", size=18.5)
    M.save_slide(s, 19, "overflow_guard_viz")


def slide_21_phi_coprime_circle_viz() -> None:
    s = M.make_slide(21, "06 · 缩系直观图", "1..12 中谁和 12 互质？恰好 {1, 5, 7, 11} 四个数！")
    with s.group("s21v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 174, 340, 30, "绿色 = 与 12 互质（共 φ(12) = 4 个）", tone="mint", size=16.0)
        coprime = {1, 5, 7, 11}
        nums = [str(i) for i in range(1, 13)]
        tones = ["mint" if i in coprime else "slate" for i in range(1, 13)]
        C.add_array_strip_in(g, 88, 240, nums, tones=tones, cell_w=76, cell_h=62, gap=14, center_in=(88, 1104), val_size=21.0)
        C.add_card_in(g, 88, 354, 1080, 174, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_bullets_in(g, 118, 382, 1020, [
            "选任意与 12 互质的数 `a = 5`，把 `{1, 5, 7, 11}` 全体乘 `5 mod 12`：",
            "得到 `{5, 1, 11, 7}` —— **还是原来的 4 个数，只是换了个顺序！**",
            "全部相乘两边消去公共因子 `1·5·7·11` → 立刻得到 `5^{4} mod 12 = 1`（欧拉定理证明！）",
        ], size=18.5, bullet_color="#8B5CF6", space_after=14)
    C.add_callout(s, "s21v-call", 64, 598, 1152, 56, "欧拉定理一句话本质：**互质缩系乘上 a 只是做了个洗牌，积不变故 `a^{φ(m)} mod m = 1`！**", tone="violet", size=18.5)
    M.save_slide(s, 21, "phi_coprime_circle_viz")


def slide_23_phi_formula_sieve_viz() -> None:
    s = M.make_slide(23, "06 · 容斥比例条", "φ(12) = 12 × (1-1/2) × (1-1/3) = 4 的容斥削减过程")
    with s.group("s23v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        steps = [
            ("初始全集 1..12", "12 个数", 960, "slate"),
            ("去掉 2 的倍数（× 1/2）", "剩 6 个：{1,3,5,7,9,11}", 480, "sky"),
            ("再去掉 3 的倍数（× 2/3）", "剩 4 个：{1,5,7,11} √", 320, "mint"),
        ]
        for i, (tt, desc, bw, tn) in enumerate(steps):
            y = 198 + i * 116
            C.add_rich_text_in(g, 108, y, 520, tt, size=19.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_card_in(g, 108, y + 36, bw, 46, tone=tn, radius=10)
            C.add_rich_text_in(g, 128, y + 36, bw - 32, desc, size=17.0, bold=True, color=C.TONES[tn]["text"], valign="middle", box_h=46, leading=1.0)
    C.add_callout(s, "s23v-call", 64, 598, 1152, 56, "代码写法永远是**先除后乘** `ret = ret / p * (p - 1)`，保证中间过程绝不溢出！", tone="sky", size=18.5)
    M.save_slide(s, 23, "phi_formula_sieve_viz")


def slide_25_euler_cycle_viz() -> None:
    s = M.make_slide(25, "07 · 互质纯环图", "当 gcd(a, m) = 1：2^{k} mod 5 没有尾巴，纯环回到 1！")
    with s.group("s25v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 340, 30, "a = 2, m = 5, φ(5) = 4（纯环无柄）", tone="mint", size=16.0)
        nodes = {
            "1": (390, 290, "1", "mint"),
            "2": (640, 290, "2", "sky"),
            "4": (640, 446, "4", "sky"),
            "3": (390, 446, "3", "sky"),
        }
        _draw_nodes(g, nodes, r=26.0, size=20.0)
        _curved_arrow(g, 390, 290, 515, 250, 640, 290, color="#10B981", sw=2.8, r=26.0)
        _curved_arrow(g, 640, 290, 690, 368, 640, 446, color="#10B981", sw=2.8, r=26.0)
        _curved_arrow(g, 640, 446, 515, 486, 390, 446, color="#10B981", sw=2.8, r=26.0)
        _curved_arrow(g, 390, 446, 340, 368, 390, 290, color="#10B981", sw=2.8, r=26.0)
        M.pill_tag(g, 515, 232, 86, 24, "×2", tone="mint", size=14.0)
        C.add_card_in(g, 760, 254, 412, 224, tone="mint", radius=14, accent_top="#10B981")
        C.add_rich_text_in(g, 788, 280, 356, "互质情况无需担心柄部！", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 788, 326, 356, [
            "`2^{0} = 1 → 2 → 4 → 3 → 1`",
            "周期直接整除 `φ(5) = 4`",
            "所以 `2^{b} mod 5 = 2^{b % 4} mod 5`",
        ], size=18.0, bullet_color="#10B981", space_after=12)
    C.add_callout(s, "s25v-call", 64, 598, 1152, 56, "只有当 `gcd(a, m) > 1` 时，才可能走不回 `1`，变成下一页的 **ρ 形带柄环**！", tone="mint", size=18.5)
    M.save_slide(s, 25, "euler_cycle_viz")


def slide_26_fermat_vs_euler_compare() -> None:
    s = M.make_slide(26, "07 · 三定理横评", "费马小定理 vs 欧拉定理 vs 扩展欧拉定理")
    with s.group("s26v-tbl", bounds=Rect(64, 152, 1152, 420)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 420,
            headers=["定理名称", "对模数 m 的要求", "对底数 a 的要求", "降幂公式", "是否需要 big 标记"],
            rows=[
                ["费马小定理", "m 必须是质数", "a 不是 m 倍数", "b mod (m - 1)", "否"],
                ["欧拉定理", "m 任意正整数", "gcd(a, m) = 1", "b mod φ(m)", "否"],
                ["扩展欧拉定理", "m 任意正整数", "无要求（任意 a）", "b % φ(m) + φ(m)", "是（b ≥ φ(m)）"],
            ],
            col_widths=[2.0, 2.0, 2.0, 2.4, 1.8],
            header_size=17.5, cell_size=17.0,
            aligns=["center"] * 5,
            row_tones=["slate", "sky", "mint"],
        )
    C.add_callout(s, "s26v-call", 64, 598, 1152, 56, "考场偷懒法：只要拿不准 `gcd(a, m)` 是不是 1，直接写**扩展欧拉定理**永远没错！", tone="sky", size=18.5)
    M.save_slide(s, 26, "fermat_vs_euler_compare")


def slide_28_ex_euler_rho_viz() -> None:
    s = M.make_slide(28, "07 · 带柄环 ρ 图解", "2^{k} mod 12（不互质）：先走尾巴 1→2，再困在环 4→8→4！")
    with s.group("s28v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#E86CA0")
        nodes = {
            "1": (180, 356, "1", "pink"),
            "2": (360, 356, "2", "pink"),
            "4": (560, 356, "4", "mint"),
            "8": (760, 356, "8", "mint"),
        }
        _draw_nodes(g, nodes, r=26.0, size=20.0)
        C.add_arrow_in(g, 210, 356, 326, 356, color="#E86CA0", width=2.8)
        C.add_arrow_in(g, 390, 356, 526, 356, color="#E86CA0", width=2.8)
        _curved_arrow(g, 560, 356, 660, 270, 760, 356, color="#10B981", sw=2.8, r=26.0)
        _curved_arrow(g, 760, 356, 660, 442, 560, 356, color="#10B981", sw=2.8, r=26.0)
        M.pill_tag(g, 270, 412, 160, 26, "柄部（永不回来）", tone="pink", size=14.0)
        M.pill_tag(g, 660, 248, 126, 26, "×2（进环）", tone="mint", size=14.0)
        M.pill_tag(g, 660, 464, 126, 26, "×2（循环）", tone="mint", size=14.0)
        C.add_card_in(g, 840, 244, 340, 224, tone="violet", radius=14, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 864, 270, 292, "为什么加 φ(12) = 4？", size=19.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 864, 316, 292, "只要指数 `b ≥ φ(12) = 4`，就一定已经掉进绿色环里了！\n取模 `b % 4` 后再 **`+ 4`**，恰好把落点推回环内！", size=17.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s28v-call", 64, 598, 1152, 56, "例：`2^{4} mod 12 = 2^{0+4} mod 12 = 4` √（若漏 `+4` 会得到柄部的 `2^{0}=1` ×！）", tone="pink", size=18.5)
    M.save_slide(s, 28, "ex_euler_rho_viz")


def slide_30_ex_euler_big_exp_viz() -> None:
    s = M.make_slide(30, "08 · 超大指数流式处理", "两千万位数字 b 怎么读？边扫字符边模 φ(m)！")
    with s.group("s30v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_array_strip_in(g, 136, 220, ["1", "0", "0", "0", "...", "0"], indices=["i=0", "i=1", "i=2", "i=3", "千万位", "末位"], tones=["sky", "sky", "violet", "violet", "slate", "mint"], cell_w=120, cell_h=54, gap=16, center_in=(136, 1008), val_size=20.0)
        C.add_flow_node_in(g, 136, 336, 300, 88, "b = b * 10 + digit", subtitle="每来一位更新一次", tone="sky", title_size=18.0, sub_size=15.5)
        C.add_arrow_in(g, 444, 380, 488, 380, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 496, 336, 300, 88, "若 b >= phi", subtitle="big = true; b %= phi", tone="pink", title_size=18.0, sub_size=15.5)
        C.add_arrow_in(g, 804, 380, 848, 380, color="#10B981", width=2.8)
        C.add_flow_node_in(g, 856, 336, 290, 88, "读完若 big == true", subtitle="b += phi; 再跑 qpow", tone="mint", title_size=18.0, sub_size=15.5)
        C.add_rich_text_in(g, 112, 478, 1056, "关键保证：big 一旦变成 true 就永远不会变回 false，哪怕后续 b % phi 等于 0！", size=18.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
    C.add_callout(s, "s30v-call", 64, 598, 1152, 56, "复杂度：`O(√m + |b|)`，两千万位字符串仅需扫一遍（若卡内存可改用 `getchar()` 流式读取）！", tone="sky", size=18.5)
    M.save_slide(s, 30, "ex_euler_big_exp_viz")


def slide_35_nt_congruence_decision_flow() -> None:
    s = M.make_slide(35, "09 · 数论决策图", "考场遇到同余 / 大幂次题：3 秒选中唯一正解！")
    with s.group("s35v-flow", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16)
        C.add_flow_node_in(g, 436, 178, 408, 66, "读题：解同余方程组还是算大幂次？", subtitle="先分「方程合并」vs「指数降幂」", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 520, 244, 290, 300, color="#4A90E2", width=2.8)
        C.add_arrow_in(g, 760, 244, 990, 300, color="#10B981", width=2.8)
        M.pill_tag(g, 234, 268, 126, 26, "同余方程组", tone="sky", size=14.5)
        M.pill_tag(g, 1046, 268, 126, 26, "超大指数幂", tone="mint", size=14.5)
        C.add_flow_node_in(g, 108, 306, 364, 72, "所有模数 m[i] 两两互质吗？", subtitle="不确定就直接默认不互质！", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_flow_node_in(g, 808, 306, 364, 72, "底数 a 与模数 m 互质吗？", subtitle="不确定就直接用扩展欧拉！", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 210, 378, 200, 444, color="#4A90E2", width=2.6)
        C.add_arrow_in(g, 370, 378, 460, 444, color="#8B5CF6", width=2.6)
        C.add_arrow_in(g, 900, 378, 780, 444, color="#F59E0B", width=2.6)
        C.add_arrow_in(g, 1080, 378, 1090, 444, color="#10B981", width=2.6)
        C.add_flow_node_in(g, 88, 452, 236, 80, "标准 CRT", subtitle="正交基 + __int128", tone="sky", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 344, 452, 236, 80, "exCRT（首选）", subtitle="exgcd 滚动合并", tone="violet", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 628, 452, 260, 80, "费马 / 欧拉定理", subtitle="b % φ(m) 后快速幂", tone="amber", title_size=16.5, sub_size=15.0)
        C.add_flow_node_in(g, 908, 452, 282, 80, "扩展欧拉（首选）", subtitle="big 标记 + φ(m)", tone="mint", title_size=16.5, sub_size=15.0)
    C.add_callout(s, "s35v-call", 64, 598, 1152, 56, "省心总结：模板库里备好 **exCRT** 与 **扩展欧拉** 两个万能件，几乎通杀所有提高/省选同余题！", tone="violet", size=18.5)
    M.save_slide(s, 35, "nt_congruence_decision_flow")


def build_vis() -> None:
    slide_04_crt_clock_bijection_viz()
    slide_05_crt_basis_construction_viz()
    slide_07_crt_example_trace_viz()
    slide_10_excrt_merge_geom_viz()
    slide_11_excrt_no_solution_viz()
    slide_12_excrt_chain_flow_viz()
    slide_19_overflow_guard_viz()
    slide_21_phi_coprime_circle_viz()
    slide_23_phi_formula_sieve_viz()
    slide_25_euler_cycle_viz()
    slide_26_fermat_vs_euler_compare()
    slide_28_ex_euler_rho_viz()
    slide_30_ex_euler_big_exp_viz()
    slide_35_nt_congruence_decision_flow()
