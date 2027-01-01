"""Lecture 47 Part 1 (Pages 1-12): Cover, ICG, P/N states, Bash, Wythoff, Nim, P2197, P1247."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 47 讲",
        title_lines=["组合博弈论入门：", "PN 态与 SG 定理"],
        subtitle_en="ICG · P/N States · Nim XOR · Sprague-Grundy",
        intro="从零建立必胜/必败态 DAG 直觉，掌握异或定理与 SG 函数合并一切独立子游戏。",
        tags=[("P/N 态逆推", "sky"), ("Nim 异或定理", "mint"), ("SG 打表找规律", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 424, "SG 定理：把子游戏变成异或！", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 764, 184, 424, "G = G_{1} + G_{2} + G_{3}", size=18.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        for bx, tx, name, sgv, tn in [(834, 910, "子游戏 1", "SG = 2", "sky"), (976, 976, "子游戏 2", "SG = 5", "violet"), (1118, 1042, "子游戏 3", "SG = 7", "mint")]:
            M.pill_tag(g, bx, 250, 122, 44, name, tone=tn, size=16.0)
            C.add_arrow_in(g, bx, 274, bx, 314, color=C.TONES[tn]["strong"], width=2.2)
            M.pill_tag(g, bx, 340, 112, 42, sgv, tone=tn, size=16.5)
            C.add_arrow_in(g, bx, 362, tx, 412, color=C.PRIMARY, width=2.0)
        M.pill_tag(g, 976, 438, 300, 48, "2 ^ 5 ^ 7 = 0  →  先手必败 (P)", tone="pink", size=17.0)
        C.add_card_in(g, 768, 484, 416, 88, tone="slate", radius=14)
        C.add_rich_text_in(g, 790, 502, 372, "记忆法则：若 **SG_{总} ≠ 0**，先手必胜 (N)；\n若 **SG_{总} = 0**，先手必败 (P)！", size=16.8, color=C.TEXT, leading=1.38, align="center")
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _slide_02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 47 讲路线：从 P/N 态到打表找规律")
    cards = [
        ("1", "ICG 与 P/N 态", "sky", ["公平组合游戏 5 大公理", "DAG 逆推必胜/必败态", "Bash 巴什博弈模规律", "Wythoff 威佐夫黄金分割"]),
        ("2", "Nim 异或定理", "mint", ["Bouton 定理 3 步证明", "最高位构造必胜走法", "P2197《Nim 游戏》", "P1247《取火柴》"]),
        ("3", "SG 函数与定理", "violet", ["mex 定义与 DAG 标号", "SG 定理双向模拟证明", "记忆化 SG 与分裂子游戏", "母题：P2148《E&D》"]),
        ("4", "CF 实战与变体", "amber", ["打表 → 找规律 → 证结论", "Anti-Nim（SJ 定理）", "阶梯博弈（奇数阶 Nim）", "全景对照表与避坑双页"]),
    ]
    cw, ch, gap = 270.0, 396.0, 24.0
    for idx, (num, title, tone, items) in enumerate(cards):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s2-c{idx}", bounds=Rect(x, 162, cw, ch)) as g:
            by = M.card_with_badge(g, x, 162, cw, ch, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 20, by + 12, cw - 40, items, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            M.pill_tag(g, x + cw / 2.0, 514, 180, 38, ["基础模型", "核心证明", "灵魂定理", "实战跃迁"][idx], tone=tone, size=16.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "博弈题核心心法：**别硬猜！小数据写暴力打 `SG` 表，80% 的 CF 博弈规律一眼现形。**", tone="sky", size=19.0)
    M.save_slide(s, 2, "roadmap")


def _slide_03_icg_axioms() -> None:
    s = M.make_slide(3, "02 · 公平组合游戏", "ICG 五大公理：什么样的游戏能套 SG？")
    axioms = [
        ("1", "双人轮流操作", "sky", "双方完全理性、轮流走步，且没有随机因素（无骰子、无发牌）。"),
        ("2", "信息完全透明", "mint", "棋盘状态对双方 100% 公开（象棋 / Nim 是，德州扑克 / 斗地主不是）。"),
        ("3", "操作完全公平", "violet", "同一局面下双方合法操作集合**完全相同**（黑白棋各自只能动己方子，不是 ICG）。"),
        ("4", "有向无环终止", "amber", "游戏状态构成有限 **DAG**，绝不会无限循环，必在有限步内结束。"),
        ("5", "无法操作者判负", "pink", "正常规则（Normal Play）：轮到自己无合法步即输（反向称为 Anti-ICG）。"),
    ]
    for idx, (num, ttl, tn, desc) in enumerate(axioms):
        y = 148.0 + idx * 86.0
        with s.group(f"s3-a{idx}", bounds=Rect(64, y, 1152, 74)) as g:
            C.add_card_in(g, 64, y, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 88, y + 17, 290, num, ttl, tone=tn, r=16.0, num_size=16.0, title_size=20.0)
            C.add_rich_text_in(g, 396, y, 792, desc, size=17.5, color=C.TEXT, leading=1.0, valign="middle", box_h=74)
    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "判断技巧：只要满足“**无平局、无环、规则对称、无随机、动不了就输**”，立刻能用 P/N 态与 SG 定理！", tone="sky", size=18.5)
    M.save_slide(s, 3, "icg_axioms")


def _slide_04_pn_dag() -> None:
    s = M.make_slide(4, "02 · 公平组合游戏", "P 态与 N 态：在 DAG 上从终点逆推胜负")
    with s.group("s4-viz", bounds=Rect(64, 152, 620, 424)) as g:
        C.add_card_in(g, 64, 152, 620, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 174, 568, "逆推示例：每次可取 1 或 2 颗石子（n = 0..5）", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        # 6 nodes: 0(P), 1(N), 2(N), 3(P), 4(N), 5(N)
        xs = [120, 222, 324, 426, 528, 630]
        nodes = {
            "0": (xs[0], 320, "0\nP", "pink"),
            "1": (xs[1], 320, "1\nN", "mint"),
            "2": (xs[2], 320, "2\nN", "mint"),
            "3": (xs[3], 320, "3\nP", "pink"),
            "4": (xs[4], 320, "4\nN", "mint"),
            "5": (xs[5], 320, "5\nN", "mint"),
        }
        edges = [
            ("1", "0", C.TONES["mint"]["strong"], 2.2, None, True),
            ("2", "1", C.TEXT_MUTED, 1.8, "4,4", True),
            ("2", "0", C.TONES["mint"]["strong"], 2.2, None, True),
            ("3", "2", C.TONES["pink"]["strong"], 2.0, None, True),
            ("3", "1", C.TONES["pink"]["strong"], 2.0, None, True),
            ("4", "3", C.TONES["mint"]["strong"], 2.2, None, True),
            ("5", "4", C.TEXT_MUTED, 1.8, "4,4", True),
            ("5", "3", C.TONES["mint"]["strong"], 2.2, None, True),
        ]
        # Draw shifted nicely inside card x=64..684
        adj_nodes = {k: (v[0] - 2, v[1], v[2], v[3]) for k, v in nodes.items()}
        for u, v, col, sw, dsh, arr in edges:
            x1, y1, _, _ = adj_nodes[u]
            x2, y2, _, _ = adj_nodes[v]
            if int(u) - int(v) == 2:
                # Curved arc above/below for jump-2 edge with crisp arrowhead backed off from circle rim
                import math
                midx = (x1 + x2) / 2.0
                top = (int(u) % 2 == 0)
                ay = 236.0 if top else 404.0
                a1 = math.atan2(ay - y1, midx - x1)
                a2 = math.atan2(ay - y2, midx - x2)
                sx = x1 + math.cos(a1) * 29.0
                sy = y1 + math.sin(a1) * 29.0
                ex = x2 + math.cos(a2) * (26.0 + 6.0 + sw)
                ey = y2 + math.sin(a2) * (26.0 + 6.0 + sw)
                g.path(
                    f"M {sx:.1f} {sy:.1f} Q {midx:.1f} {ay:.1f} {ex:.1f} {ey:.1f}",
                    fill="none", stroke=col, stroke_width=sw, dash=dsh,
                    marker_end="arrow", marker_size="med",
                )
            else:
                C.add_arrow_in(g, x1 - 27, y1, x2 + 29, y2, color=col, width=sw, dash=dsh)
        for _, (cx, cy, lbl, tn) in adj_nodes.items():
            g.circle(cx, cy, 26, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=2.4)
            C.add_rich_text_in(g, cx - 22, cy - 22, 44, lbl, size=14.5, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=44, leading=1.08)
        C.add_card_in(g, 90, 444, 568, 108, tone="slate", radius=12)
        C.add_rich_text_in(g, 112, 462, 524, "图例：**绿底 N（Next）**= 至少有一条路指向 P，先手赢；\n**粉底 P（Previous）**= 所有出边全指向 N，先手必输！\n规律：**3 的倍数全为 P 态**。", size=16.5, color=C.TEXT, leading=1.42)

    with s.group("s4-rhs", bounds=Rect(708, 152, 508, 424)) as g:
        C.add_card_in(g, 708, 152, 508, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 734, 174, 456, "P / N 态三条充要铁律", size=21.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 734, 224, 456, [
            "**终点公理**：没有合法后继局面的终局一定是 **P 态**（当前走不动的人输）。",
            "**N 态判定**：只要**存在一个**后继状态是 P 态，当前就是 **N 态**（走那一步坑对手！）。",
            "**P 态判定**：如果**所有**后继状态全是 N 态，当前就是 **P 态**（怎么走都送对手赢）。",
            "**DP 写法**：按拓扑逆序计算，本质就是最基础的布尔 DP！",
        ], size=17.8, bullet_color=C.TONES["mint"]["strong"], space_after=15)
    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "P = Previous player wins（上一步玩家赢 = 先手必败）；N = Next player wins（当前玩家赢 = 先手必胜）。", tone="sky", size=18.0)
    M.save_slide(s, 4, "pn_dag")


def _slide_05_bash() -> None:
    s = M.make_slide(7, "03 · 三大经典博弈", "巴什博弈（Bash Game）：模 (m + 1) 的配对哲学")
    with s.group("s5-left", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "1", "规则与结论", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by + 6, 512, "只有 **1 堆 `n` 颗石子**，两人轮流取 **`1..m` 颗**，取光最后一颗者胜。", size=18.5, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 88, 296, 512, 110, tone="mint", radius=14)
        C.add_rich_text_in(g, 110, 314, 468, "充要结论", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 110, 348, 468, "**n % (m + 1) == 0  →  先手必败 (P)**", size=21.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_bullets_in(g, 88, 428, 512, [
            "若 `n = k(m+1)`：先手拿 `x`，后手必拿 **`m + 1 - x`**，死守倍数！",
            "若 `n = k(m+1) + r` (`1 <= r <= m`)：先手首步拿 `r`，反客为主！",
        ], size=17.5, space_after=12)

    with s.group("s5-right", bounds=Rect(656, 152, 560, 424)) as g:
        C.add_card_in(g, 656, 152, 560, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 682, 174, 508, "分组配对图解（m = 3，每组 m+1 = 4）", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        for row, label, cols, tn in [
            (0, "n = 12（P 态）", ["先1 + 后3", "先2 + 后2", "先4-x + 后x"], "pink"),
            (1, "n = 10（N 态）", ["先手先拿 2", "剩 4", "剩 4"], "mint"),
        ]:
            y = 240.0 + row * 124.0
            C.add_rich_text_in(g, 682, y, 508, label, size=18.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_array_strip_in(g, 682, y + 34, cols, cell_w=156, cell_h=54, gap=14, tones=[tn, tn, tn], val_size=16.5)
        C.add_card_in(g, 682, 472, 508, 86, tone="amber", radius=12)
        C.add_rich_text_in(g, 704, 488, 464, "**变体**：若改为“拿到最后一颗反而**输**”（Misere），\n只需判断 **`(n - 1) % (m + 1) == 0`**！", size=16.2, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "核心思想叫做“**模仿配对（Copycat / Pairing）**”：不管对手怎么动，我都把局面补回安全不变量！", tone="sky", size=18.5)
    M.save_slide(s, 7, "bash_game")


def _slide_06_wythoff() -> None:
    s = M.make_slide(8, "03 · 三大经典博弈", "威佐夫博弈（Wythoff）：黄金分割奇异局势")
    with s.group("s6-left", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "2", "规则与黄金分割结论", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 88, by + 6, 512, "有 **2 堆石子 `(a, b)`**（设 `a <= b`），每次可从一堆取任意颗，**或两堆同时取相同颗**。", size=18.0, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 88, 294, 512, 122, tone="violet", radius=14)
        C.add_rich_text_in(g, 110, 304, 468, "Beatty 序列黄金分割闭式解（`a <= b`）：", size=16.8, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 434, 512, [
            "奇异局势 `(a_{k}, b_{k})` 满足 `b_{k} - a_{k} = k`。",
            "每个正整数在所有奇异局势中**恰好出现一次**！",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=12)

    with s.group("s6-right", bounds=Rect(656, 152, 560, 424)) as g:
        C.add_card_in(g, 656, 152, 560, 424, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 174, 508, "前 6 个奇异局势（P 态）速查表", size=20.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_table_in(
            g, 682, 214, 508, 250,
            headers=["差值 k", "a_{k} = mex{前}", "b_{k} = a_{k} + k", "验证 int(k·φ)"],
            rows=[
                ["0", "0", "0", "0"],
                ["1", "1", "2", "1.618 → 1"],
                ["2", "3", "5", "3.236 → 3"],
                ["3", "4", "7", "4.854 → 4"],
                ["4", "6", "10", "6.472 → 6"],
                ["5", "8", "13", "8.090 → 8"],
            ],
            col_widths=[96, 142, 130, 140],
            header_size=16.5, cell_size=16.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "white", "sky", "white", "sky", "white"],
        )
        C.add_rich_text_in(g, 682, 486, 508, "高精度提示：用 `long double` 计算 `sqrtl(5.0L)`；若 `a, b` 达 `10^{18}` 需防浮点精度丢失！", size=16.2, color=C.TEXT_SUB, leading=1.35)
    C.add_formula(
        s, "s6-wythoff-f",
        r"a = \left\lfloor (b - a) \cdot \frac{1 + \sqrt{5}}{2} \right\rfloor",
        104, 336, 480, 74, size=21.5, color=C.TEXT, align="center",
        preview_text="a = floor((b - a) * (1 + sqrt(5)) / 2)",
    )
    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "记住 `a_{k} = mex` 的构造法：考场上忘了黄金分割，3 秒手算前 5 组也能想起 **`(0,0), (1,2), (3,5), (4,7)`**！", tone="amber", size=18.0)
    M.save_slide(s, 8, "wythoff")


def _slide_07_nim_theorem() -> None:
    s = M.make_slide(9, "03 · 三大经典博弈", "Nim 游戏与 Bouton 异或定理（3 步完美证明）")
    with s.group("s7-def", bounds=Rect(64, 150, 1152, 100)) as g:
        C.add_card_in(g, 64, 150, 1152, 100, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 168, 1096, "**Nim 规则**：有 `n` 堆石子 `a[1..n]`，每次选**恰好一堆**取走任意正整数颗，取光者胜。", size=19.0, color=C.TEXT, leading=1.1)
        C.add_rich_text_in(g, 92, 208, 1096, "**Bouton 定理（1901）**：记 `S = a[1] ^ a[2] ^ ... ^ a[n]`。**S == 0 为 P 态（必败）；S ≠ 0 为 N 态（必胜）！**", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)

    steps = [
        ("1", "终局条件成立", "slate", "所有堆全空：\na[1]=...=a[n]=0\n异或和 S = 0\n确实是 P 态！"),
        ("2", "S = 0 无路留零", "pink", "任选堆 i 改小为 a'[i] < a[i]。\n若新异或和仍为 0，\n则 a'[i] = a[i]，矛盾！\n故 S = 0 只能走向 S' ≠ 0。"),
        ("3", "S ≠ 0 必能归零", "mint", "设 S 的最高位 1 在第 h 位。\n必有某堆 a[i] 的第 h 位是 1！\n令 a'[i] = a[i] ^ S：\n第 h 位 1→0，必有 a'[i] < a[i]！"),
    ]
    cw, gap = 368.0, 24.0
    for idx, (num, ttl, tn, body) in enumerate(steps):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s7-s{idx}", bounds=Rect(x, 272, cw, 300)) as g:
            by = M.card_with_badge(g, x, 272, cw, 300, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.5)
            C.add_card_in(g, x + 18, by + 10, cw - 36, 198, tone=tn, radius=12)
            C.add_rich_text_in(g, x + 32, by + 32, cw - 64, body, size=17.5, color=C.TEXT, leading=1.52)
    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "三步刚好对应 P/N 态三条公理：**终局归零 + 零只能变非零 + 非零必能变零**，严丝合缝！", tone="mint", size=18.5)
    M.save_slide(s, 9, "nim_theorem")


def _slide_08_nim_construct() -> None:
    s = M.make_slide(11, "03 · 三大经典博弈", "图解 Nim 最高位构造：怎么找到那一步？")
    with s.group("s8-viz", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_card_in(g, 64, 152, 1152, 286, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "实例：`a = [3, 6, 9]` → 写成 4 位二进制对齐，逐位异或", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_table_in(
            g, 92, 218, 700, 196,
            headers=["堆编号 / 数值", "bit 3 (8)", "bit 2 (4)", "bit 1 (2)", "bit 0 (1)"],
            rows=[
                ["a[1] = 3", "0", "0", "1", "1"],
                ["a[2] = 6", "0", "1", "1", "0"],
                ["a[3] = 9  (选中!)", "1", "0", "0", "1"],
                ["异或和 S = 12", "1 (最高!)", "1", "0", "0"],
            ],
            col_widths=[212, 122, 122, 122, 122],
            header_size=16.5, cell_size=17.0,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["white", "white", "mint", "amber"],
        )
        C.add_card_in(g, 822, 218, 366, 196, tone="sky", radius=14)
        C.add_rich_text_in(g, 846, 238, 318, "构造新值：只需改堆 3！", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 846, 276, 318, "`a[3] ^ S = 1001 ^ 1100`\n`= 0101 = 5`\n\n取走颗数：`9 - 5 = 4`！", size=18.0, color=C.TEXT, leading=1.42)
    with s.group("s8-check", bounds=Rect(64, 460, 1152, 116)) as g:
        C.add_card_in(g, 64, 460, 1152, 116, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 480, 1096, "**校验新局面 `[3, 6, 5]`**：`3 ^ 6 ^ 5 = 5 ^ 5 = 0`！且 **`5 < 9`** 合法！", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 522, 1096, "代码小技巧：无需手动找最高位 `h`，直接枚举 `i = 1..n` 判断 **`(a[i] ^ S) < a[i]`** 即可（必然等价于第 `h` 位为 1！）。", size=17.5, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s8-call", 64, 594, 1152, 58, "记住这一行神判定：**`if ((a[i] ^ xs) < a[i])`** —— 简洁、零位运算 bug、直接满足字典序最小！", tone="amber", size=18.5)
    M.save_slide(s, 11, "nim_construct")


def _slide_09_p2197_code() -> None:
    M.add_code_slide(
        12, "04 · 母题一：P2197", "洛谷 P2197 核心代码（L10-25）：多测异或", "p2197_code",
        M.P2197_CODE, "p2197.cpp", 10, 25, [12, 17, 19, 20, 22],
        "核心要点",
        [
            "`L1-9` 为标准头文件与 `cin >> T; while (T--)`。",
            "每组必须重置 **`xs = 0`**，边读边异或。",
            "`xs != 0` 输出 `Yes`，否则输出 `No`（注意大小写！）。",
        ],
        "测试验收",
        "用例 1：`[1, 1]` → `1 ^ 1 = 0` → `No`；\n用例 2：`[1, 2]` → `1 ^ 2 = 3` → `Yes`。\n时间 `O(n)`，空间 `O(1)`。",
        "交题提醒：不同 OJ 大小写不同（P2197 是 `Yes/No`，P2148 是 `YES/NO`），务必核对输出格式！",
        "sky",
    )


def _slide_10_p1247_stmt() -> None:
    s = M.make_slide(13, "05 · 母题二：P1247", "洛谷 P1247《取火柴游戏》：构造字典序首步")
    with s.group("s10-left", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目要求", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "经典 Nim 游戏，共 `n` 堆火柴（`n <= 5 × 10^{5}`）。",
            "若先手必败，输出 **`lose`**。",
            "若先手必胜，输出**第一步方案**：取走颗数 `take` 与堆号 `pos`。",
            "第二行输出操作后的全部 `n` 堆火柴；多解取最小 `pos`。",
        ], size=18.0, space_after=14)
        C.add_card_in(g, 88, 456, 532, 96, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 474, 488, "**最优性保证**\n从 `i = 1` 到 `n` 找到的**第一个**满足 `(a[i] ^ xs) < a[i]` 的下标就是最小 `pos`！", size=16.8, color=C.TEXT, leading=1.35)

    with s.group("s10-right", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "样例追踪：`a = [3, 5, 9, 10]`", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 694, 214, 496, "全局异或和：`xs = 3 ^ 5 ^ 9 ^ 10 = 5`", size=18.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_table_in(
            g, 694, 254, 496, 188,
            headers=["堆 i", "原值 a[i]", "a[i] ^ 5", "< a[i] ?"],
            rows=[
                ["i = 1", "3", "3 ^ 5 = 6", "否（变大）"],
                ["i = 2", "5", "5 ^ 5 = 0", "是！取 5"],
                ["i = 3", "9", "9 ^ 5 = 12", "否"],
                ["i = 4", "10", "10 ^ 5 = 15", "否"],
            ],
            col_widths=[90, 120, 146, 140],
            header_size=16.5, cell_size=16.2,
            aligns=["center", "center", "center", "center"],
            row_tones=["white", "mint", "slate", "slate"],
        )
        C.add_card_in(g, 694, 464, 496, 86, tone="sky", radius=12)
        C.add_rich_text_in(g, 716, 480, 452, "输出第 1 行：`5 2`（从第 2 堆取走 5 根）\n输出第 2 行：`3 0 9 10`（异或和 = 0！）", size=17.0, bold=True, color=C.PRIMARY_DARK, leading=1.38)
    C.add_callout(s, "s10-call", 64, 594, 1152, 58, "提醒：**异或优先级很低**！`a[i] ^ xs < a[i]` 会被 C++ 解析为 `a[i] ^ (xs < a[i])`，必须加括号！", tone="pink", size=18.0)
    M.save_slide(s, 13, "p1247_stmt")


def _slide_11_p1247_code1() -> None:
    M.add_code_slide(
        14, "05 · 母题二：P1247", "P1247 完整代码（1/4）：全局数组与读入", "p1247_code1_p1",
        M.P1247_CODE, "p1247.cpp", 1, 10, [2, 4, 9],
        "定义与读入",
        [
            "数组开 `#define Maxn 500000` + `a[Maxn + 5]`。",
            "`cin.tie(0)` 加速读入 `5 × 10^{5}` 个整数。",
            "`xs` 初始为 `0`，用于累计全局异或和。",
        ],
        "为何用 int 不用 ll？",
        "每堆火柴数在 `int` 范围内，\n按位异或永远不进位、不溢出，\n用 `int` 省内存且更快！",
        "输出换行一律用 `'\\n'`，严禁 `endl` 反复刷缓冲区。",
        "sky",
    )
    M.add_code_slide(
        15, "05 · 母题二：P1247", "P1247 完整代码（2/4）：异或统计与必败特判", "p1247_code1_p2",
        M.P1247_CODE, "p1247.cpp", 11, 20, [13, 14, 16, 18, 19],
        "核心逻辑",
        [
            "边读入 `a[i]` 边累计 `xs ^= a[i]`。",
            "若 `xs == 0`，先手必败，直接输出 `lose`。",
            "提前 `return 0;` 结束程序，无需包裹 `else`。",
        ],
        "边界检查",
        "全 0 或 `[1, 2, 3]` 均满足 `xs == 0`，\n第 18 行当场输出 `lose` 并退出，\n绝不会继续寻找 `pos`！",
        "记住：判断必败后提前 `return 0;`，代码缩进更干净。",
        "sky",
    )


def _slide_12_p1247_code2() -> None:
    M.add_code_slide(
        16, "05 · 母题二：P1247", "P1247 完整代码（3/4）：定位最小字典序堆", "p1247_code2_p1",
        M.P1247_CODE, "p1247.cpp", 21, 31, [24, 30, 31],
        "构造细节",
        [
            "从 `i = 1` 起找第一个 **`(a[i] ^ xs) < a[i]`**。",
            "括号**绝对不能省略**（`<` 优先级高于 `^`）。",
            "先存 `take = a[pos] - (a[pos] ^ xs)` 再改 `a[pos]`。",
        ],
        "为何一定找得到？",
        "`xs != 0` 时其最高位 1 必在某堆为 1，\n异或 `xs` 会令该高位 1→0，\n结果**严格小于**原堆！",
        "记住：`a[pos] ^= xs;` 之后，新数组异或和严格为 `0`。",
        "violet",
    )
    M.add_code_slide(
        17, "05 · 母题二：P1247", "P1247 完整代码（4/4）：规范输出新局面", "p1247_code2_p2",
        M.P1247_CODE, "p1247.cpp", 32, 41, [32],
        "输出格式",
        [
            "第 1 行输出 `take` 与 `pos`（空格隔开）。",
            "第 2 行用 `if (i > 1) cout << ' ';` 防行末空格。",
            "末尾显式 `return 0;`，符合全部赛场规范。",
        ],
        "测试验收结果",
        "`[3, 6, 9]` → `4 3` / `3 6 5`；\n`[3, 5, 9, 10]` → `5 2` / `3 0 9 10`；\n`[1, 2, 3]` → `lose`。",
        "三组样例全部通过 `g++-15 -O2 -Wall -Wextra -Werror` 零警告。",
        "mint",
    )


def _slide_04b_pn_backprop_f1() -> None:
    s = M.make_slide(5, "02 · P/N 逆推 (1/2)", "第 1 帧：终态全标 P（必败），顺着入边找直达 P 的点")
    with s.group("s5v-l", bounds=Rect(64, 156, 616, 412)) as g:
        C.add_card_in(g, 64, 156, 616, 412, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        nodes = {"T": (560, 360, "P", "pink"), "D": (420, 270, "N", "mint"), "E": (420, 446, "N", "mint"), "B": (268, 250, "?", "slate"), "C": (268, 404, "?", "slate"), "A": (132, 330, "?", "slate")}
        edges = [("D", "T", C.TONES["mint"]["strong"], 3.2, None, True), ("E", "T", C.TONES["mint"]["strong"], 3.2, None, True), ("B", "D", C.TEXT_MUTED, 2.2, None, True), ("C", "D", C.TEXT_MUTED, 2.2, None, True), ("C", "E", C.TEXT_MUTED, 2.2, None, True), ("A", "B", C.TEXT_MUTED, 2.2, None, True), ("A", "C", C.TEXT_MUTED, 2.2, None, True)]
        M.draw_graph(g, nodes, edges, r=24, size=18.5)
        C.add_rich_text_in(g, 84, 514, 576, "底色语义：**粉=P 态（必败）** · **绿=N 态（必胜）** · 灰=待推导", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s5v-r", bounds=Rect(704, 156, 512, 412)) as g:
        by = M.card_with_badge(g, 704, 156, 512, 412, "1", "第一步：标记终局与直达点", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 728, by + 16, 464, [
            "终点 `T` 无路可走 → 直接标为 **`P`（必败态）**。",
            "点 `D` 和点 `E` 均可一步走到 **`P` 态 `T`**。",
            "先手只要一步把对手踢进 `T`，自己立即获胜 → **`D, E` 全标 `N`！**",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=16)
        M.pill_tag(g, 960, 496, 420, 38, "口诀：能走到至少一个 P，就是 N！", tone="mint", size=15.0)
    C.add_callout(s, "s5v-call", 64, 594, 1152, 58, "先标终局 `P`，再按**拓扑逆序**一层层往回推，每个状态只需判断 1 次！", tone="pink", size=18.0)
    M.save_slide(s, 5, "pn_backprop_f1")


def _slide_04c_pn_backprop_f2() -> None:
    s = M.make_slide(6, "02 · P/N 逆推 (2/2)", "第 2 帧：推回起点 A——所有后继全为 N 则标 P！")
    with s.group("s6v-l", bounds=Rect(64, 156, 616, 412)) as g:
        C.add_card_in(g, 64, 156, 616, 412, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        nodes = {"T": (560, 360, "P", "pink"), "D": (420, 270, "N", "mint"), "E": (420, 446, "N", "mint"), "B": (268, 250, "P", "pink"), "C": (268, 404, "P", "pink"), "A": (132, 330, "N", "mint")}
        edges = [("D", "T", C.TONES["mint"]["strong"], 2.8, None, True), ("E", "T", C.TONES["mint"]["strong"], 2.8, None, True), ("B", "D", C.TONES["pink"]["strong"], 2.6, None, True), ("C", "D", C.TONES["pink"]["strong"], 2.6, None, True), ("C", "E", C.TONES["pink"]["strong"], 2.6, None, True), ("A", "B", C.TONES["mint"]["strong"], 3.4, None, True), ("A", "C", C.TONES["mint"]["strong"], 3.4, None, True)]
        M.draw_graph(g, nodes, edges, r=24, size=18.5)
        C.add_rich_text_in(g, 84, 514, 576, "所有状态推导完成：起点 **`A` 为 `N` 态（先手必胜！）**", size=15.4, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    with s.group("s6v-r", bounds=Rect(704, 156, 512, 412)) as g:
        by = M.card_with_badge(g, 704, 156, 512, 412, "2", "第二步：完成逆推收敛", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 728, by + 16, 464, [
            "`B` 只能走到 `D(N)`；`C` 只能走到 `D(N), E(N)`。",
            "无论怎么走都会把必胜权交给对手 → **`B, C` 全标 `P`！**",
            "起点 `A` 可以走向 `B(P)` 或 `C(P)` → **`A` 为 `N`（先手必胜）！**",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 960, 496, 420, 38, "口诀：所有后继全为 N，才是 P！", tone="pink", size=15.0)
    C.add_callout(s, "s6v-call", 64, 594, 1152, 58, "学会这 2 帧逆推图，就等于掌握了所有 ICG 公平组合博弈的底层灵魂！", tone="mint", size=18.0)
    M.save_slide(s, 6, "pn_backprop_f2")


def _slide_07b_nim_binary_xor_viz() -> None:
    s = M.make_slide(10, "03 · Nim 二进制图解", "二进制位对齐：为什么 (3, 5, 6) 必败而 (3, 5, 7) 必胜？")
    with s.group("s10v-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "败", "(3, 5, 6) 各列 1 的个数全为偶数", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_table_in(
            g, 88, by + 14, 512, 236,
            headers=["堆", "数值", "4 位", "2 位", "1 位"],
            rows=[
                ["第 1 堆", "3", "0", "1", "1"],
                ["第 2 堆", "5", "1", "0", "1"],
                ["第 3 堆", "6", "1", "1", "0"],
                ["XOR 和", "0", "0", "0", "0"],
            ],
            col_widths=[120, 92, 100, 100, 100],
            header_size=16.5, cell_size=17.0,
            aligns=["center"] * 5,
            row_tones=["white", "white", "white", "pink"],
        )
        C.add_rich_text_in(g, 88, 496, 512, "任意改一堆，至少 1 位从偶变奇 → 必送对手 `XOR != 0`！", size=15.6, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
    with s.group("s10v-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "胜", "(3, 5, 7) 构造必胜：第 3 堆 7 → 6！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_table_in(
            g, 676, by + 14, 516, 236,
            headers=["堆", "数值", "4 位", "2 位", "1 位"],
            rows=[
                ["第 1 堆", "3", "0", "1", "1"],
                ["第 2 堆", "5", "1", "0", "1"],
                ["第 3 堆", "7 → 6", "1", "1", "1 → 0"],
                ["XOR 和", "1 → 0", "0", "0", "1 → 0"],
            ],
            col_widths=[120, 108, 96, 96, 96],
            header_size=16.5, cell_size=16.5,
            aligns=["center"] * 5,
            row_tones=["white", "white", "amber", "mint"],
        )
        C.add_rich_text_in(g, 676, 496, 516, "看 `xs = 1` 最高位是 `1` 位：找该位为 1 的堆 **`7 ^ 1 = 6 < 7`**！", size=15.4, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s10v-call", 64, 594, 1152, 58, "永远记住：Nim 游戏就是**每一列二进制 1 的个数是否全为偶数（配对消消乐）！**", tone="sky", size=18.0)
    M.save_slide(s, 10, "nim_binary_xor_viz")


def build_part1() -> None:
    _slide_01_cover()
    _slide_02_roadmap()
    _slide_03_icg_axioms()
    _slide_04_pn_dag()
    _slide_04b_pn_backprop_f1()
    _slide_04c_pn_backprop_f2()
    _slide_05_bash()
    _slide_06_wythoff()
    _slide_07_nim_theorem()
    _slide_07b_nim_binary_xor_viz()
    _slide_08_nim_construct()
    _slide_09_p2197_code()
    _slide_10_p1247_stmt()
    _slide_11_p1247_code1()
    _slide_12_p1247_code2()
