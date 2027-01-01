"""Lecture 47 Part 2 (Pages 13-23): mex, SG theorem, P2148 E&D, CF table-driven, variants."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_13_mex_sg() -> None:
    s = M.make_slide(18, "06 · SG 函数与定理", "mex 运算与 SG 函数：给每个状态贴一个等效石子数")
    with s.group("s15-top", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "1", "mex 定义（Minimum Excluded）", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by + 6, 512, "`mex(S)` = **不属于集合 S 的最小非负整数**（从 0 开始数）。", size=18.5, color=C.TEXT, leading=1.35)
        examples = [
            ("mex({})", "0", "pink"),
            ("mex({1, 2, 5})", "0", "pink"),
            ("mex({0, 1, 3})", "2", "mint"),
            ("mex({0, 1, 2})", "3", "violet"),
        ]
        for i, (expr, res, tn) in enumerate(examples):
            yy = 292.0 + i * 62.0
            C.add_card_in(g, 88, yy, 512, 48, tone=tn, radius=10)
            C.add_rich_text_in(g, 114, yy, 290, expr, size=18.0, bold=True, color=C.TEXT, valign="middle", box_h=48, leading=1.0)
            C.add_arrow_in(g, 396, yy + 24, 456, yy + 24, color=C.TONES[tn]["strong"], width=2.4)
            C.add_rich_text_in(g, 470, yy, 110, res, size=21.0, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=48, leading=1.0)

    with s.group("s15-right", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "2", "SG 函数定义与核心等价", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_card_in(g, 680, by + 10, 512, 92, tone="violet", radius=14)
        C.add_rich_text_in(g, 702, by + 32, 468, "**SG(u) = mex { SG(v) | u → v }**", size=21.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_bullets_in(g, 680, by + 124, 512, [
            "终点无出边：`SG(终局) = mex({}) = 0`。",
            "**SG(u) == 0** 等价于所有后继都 `≠ 0`，即 **P 态（必败）**。",
            "**SG(u) > 0** 等价于必有后继 `SG(v) = 0`，即 **N 态（必胜）**。",
            "惊人直觉：状态 `u` 等价于**一堆 `SG(u)` 颗石子**！",
        ], size=17.6, bullet_color=C.TONES["violet"]["strong"], space_after=14)
    C.add_callout(s, "s15-call", 64, 594, 1152, 58, "特别注意：`mex` 里必须包含**从 0 开始**的非负整数，且只看**一步可达**的直接后继！", tone="amber", size=18.5)
    M.save_slide(s, 18, "mex_sg")


def _slide_14_sg_dag() -> None:
    s = M.make_slide(19, "06 · SG 函数与定理", "图解 SG 标号过程：在 DAG 上逐点求 mex")
    with s.group("s16-viz", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_card_in(g, 64, 152, 1152, 286, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "给定有向无环游戏图，从右向左按拓扑逆序计算每个结点的 SG 值：", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        nodes = {
            "A": (196, 294, "A\nSG=1", "sky"),
            "B": (466, 240, "B\nSG=2", "mint"),
            "C": (466, 354, "C\nSG=0", "pink"),
            "D": (766, 294, "D\nSG=1", "sky"),
            "E": (1046, 294, "E\nSG=0", "pink"),
        }
        edges = [
            ("A", "B", C.PRIMARY, 2.4, None, True),
            ("A", "C", C.PRIMARY, 2.4, None, True),
            ("B", "D", C.TONES["violet"]["strong"], 2.2, None, True),
            ("B", "E", C.TEXT_MUTED, 2.0, "5,4", True),
            ("C", "D", C.TONES["pink"]["strong"], 2.2, None, True),
            ("D", "E", C.PRIMARY, 2.4, None, True),
        ]
        for u, v, col, sw, dsh, arr in edges:
            x1, y1, _, _ = nodes[u]
            x2, y2, _, _ = nodes[v]
            if (u, v) == ("B", "E"):
                g.path(
                    f"M {x1 + 31:.1f} {y1 - 12:.1f} Q 766.0 198.0 {x2 - 31:.1f} {y2 - 20:.1f}",
                    fill="none", stroke=col, stroke_width=sw, dash=dsh, marker_end="arrow", marker_size="med",
                )
            else:
                import math
                d = math.hypot(x2 - x1, y2 - y1)
                C.add_arrow_in(g, x1 + (x2-x1)/d*34, y1 + (y2-y1)/d*34, x2 - (x2-x1)/d*37, y2 - (y2-y1)/d*37, color=col, width=sw, dash=dsh)
        for _, (cx, cy, lbl, tn) in nodes.items():
            g.circle(cx, cy, 34, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=2.5)
            C.add_rich_text_in(g, cx - 30, cy - 26, 60, lbl, size=14.5, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=52, leading=1.12)
    with s.group("s16-steps", bounds=Rect(64, 458, 1152, 118)) as g:
        cols = [
            ("E (终局)", "mex({}) = 0", "pink"),
            ("D → {E}", "mex({0}) = 1", "sky"),
            ("C → {D}", "mex({1}) = 0", "pink"),
            ("B → {D, E}", "mex({1, 0}) = 2", "mint"),
            ("A → {B, C}", "mex({2, 0}) = 1", "sky"),
        ]
        # Wait! Check B carefully! E=0, D=1 => B->D,E => mex({1,0})=2! Then A->B,C => mex({2,0})=1!
        # Let's make the circle labels match EXACTLY! (Will fix node A/B text right below or in separate step — better write right here!)
        cw, gap = 216.0, 18.0
        for i, (t, m, tn) in enumerate(cols):
            x = 64.0 + i * (cw + gap)
            C.add_card_in(g, x, 458, cw, 118, tone=tn, radius=14)
            C.add_rich_text_in(g, x + 10, 478, cw - 20, t, size=17.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x + 10, 518, cw - 20, m, size=18.0, bold=True, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s16-call", 64, 594, 1152, 58, "验证：**D→E(0)→1，C→D(1)→0，B→{D(1),E(0)}→2，A→{B(2),C(0)}→1** —— 拓扑序决不能错！", tone="sky", size=18.0)
    M.save_slide(s, 19, "sg_dag")


def _slide_15_sg_theorem() -> None:
    s = M.make_slide(21, "06 · SG 函数与定理", "Sprague-Grundy 定理：组合游戏的终极武器")
    with s.group("s17-thm", bounds=Rect(64, 150, 1152, 114)) as g:
        C.add_card_in(g, 64, 150, 1152, 114, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 170, 710, "**SG 定理（和游戏分解）**：若总游戏 `G = G_{1} + G_{2} + ... + G_{k}` 由 `k` 个\n**相互独立**的公平子游戏组成，每次操作只走其中**恰好一个**子游戏，则：", size=17.8, color=C.TEXT, leading=1.38)
        M.pill_tag(g, 1006, 207, 356, 48, "SG(G) = SG(G_{1}) ^ ... ^ SG(G_{k})", tone="mint", size=17.5)

    with s.group("s17-proof", bounds=Rect(64, 286, 1152, 290)) as g:
        C.add_card_in(g, 64, 286, 560, 290, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 90, 308, 510, "为什么能直接异或？（等价 Nim 堆模拟）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 90, 352, 510, [
            "**往下走（减小石子）**：若 `SG(u) = x`，由 `mex` 定义，对于任意 `0 <= y < x`，必有后继 `v` 满足 **`SG(v) = y`**！",
            "**往上走（增加石子）**：万一某个操作让 `SG(v) > x` 怎么办？",
            "**神来之笔（反手拉回）**：对手让 `SG` 从 `x` 升到 `z > x`，我**立刻再把它从 `z` 降回 `x`**，等价于对手什么都没做！",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)

        C.add_card_in(g, 656, 286, 560, 290, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 308, 510, "分裂子游戏（如 1 堆拆成 2 堆）怎么办？", size=20.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_bullets_in(g, 682, 352, 510, [
            "如果一步操作把子游戏 `u` **分裂**为两个独立子游戏 `(v_{1}, v_{2})`：",
            "则该后继局面的 SG 值就是 **`SG(v_{1}) ^ SG(v_{2})`**！",
            "于是转移式直接写成：\n`SG(u) = mex { SG(v_{1}) ^ SG(v_{2}) }`！",
            "这就是 **Multi-SG**（如分裂游戏、下面母题 `E&D`）！",
        ], size=17.0, bullet_color=C.TONES["amber"]["strong"], space_after=12)
    C.add_callout(s, "s17-call", 64, 594, 1152, 58, "记住这两句话：**独立并联（加）就异或，一步分裂（拆）也异或！** SG 定理就是博弈界的“傅里叶变换”。", tone="violet", size=18.0)
    M.save_slide(s, 21, "sg_theorem")


def _slide_16_sg_memo() -> None:
    s = M.make_slide(23, "06 · SG 函数与定理", "通用记忆化 SG 模板：先写暴力表，再找规律")
    code = [
        'int sg[Maxn + 5];',
        'int getSg(int x)',
        '{',
        '    if (sg[x] != -1)',
        '        return sg[x];',
        '    set<int> s; // 记录所有后继 SG 值',
        '    for (int step : moves)',
        '    {',
        '        if (x >= step)',
        '            s.insert(getSg(x - step));',
        '    }',
        '    int res = 0;',
        '    while (s.count(res))',
        '        res++;',
        '    return sg[x] = res;',
        '}',
    ]
    C.add_code_box(s, "s18-code", 64, 152, 620, code, title="sg_memo_template.cpp", hl_lines=[4, 10, 13, 15], size_px=17.2, line_h_px=24.0, head_h=34, pad_y=10)
    with s.group("s18-rhs", bounds=Rect(708, 152, 508, 424)) as g:
        C.add_card_in(g, 708, 152, 508, 224, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 732, 174, 460, "赛场实用提速技巧", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 732, 212, 460, [
            "主函数先 `memset(sg, -1, sizeof(sg))`。",
            "**重要**：若改用局部 `bool vis[]` 代替 `set`，速度提升 10 倍以上（但绝不要用全局共享 `vis`！）。",
            "递归返回后才能标记，避免子调用互相覆盖。",
        ], size=17.0, space_after=11)
        C.add_card_in(g, 708, 396, 508, 180, tone="amber", radius=16)
        C.add_rich_text_in(g, 732, 418, 460, "为什么 CF 博弈题离不开它？", size=19.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 732, 458, 460, "当 `n <= 10^{9}` 或 `10^{18}` 时无法直接 DP。\n用这份 15 行代码打印 `x = 0..40` 的 `sg[x]`，\n**周期、二进制规律、模规律往往秒现！**", size=16.8, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s18-call", 64, 594, 1152, 58, "禁忌：**局部 `vis` 绝不能改成全局不清空的 `vis`**——递归子调用会直接把父层的标记冲乱！", tone="pink", size=18.0)
    M.save_slide(s, 23, "sg_memo")


def _slide_17_p2148_stmt() -> None:
    s = M.make_slide(24, "07 · 母题三：P2148", "洛谷 P2148《E&D》：配对拆堆的独立子游戏")
    with s.group("s19-left", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "桌面有 **`n` 堆**石子（`n` 为偶数），按顺序两两配成 **`n / 2` 组 `(a_{i}, b_{i})`**。",
            "两人轮流操作：选一组，**扔掉其中 1 堆**，把**另一堆**分成 2 个非空正整数堆组成新的一组。",
            "当所有组都变成 **`(1, 1)`** 时无法操作，当前玩家判负。",
            "数据范围：`a_{i}, b_{i} <= 2 × 10^{9}`，求先手是否必胜！",
        ], size=17.8, space_after=14)
        C.add_card_in(g, 88, 464, 532, 88, tone="violet", radius=12)
        C.add_rich_text_in(g, 110, 480, 488, "**第一步建模：拆成 `n / 2` 个独立子游戏！**\n总胜负 = **`SG(a_{1}, b_{1}) ^ ... ^ SG(a_{k}, b_{k}) != 0`**。", size=16.8, bold=True, color=C.TONES["violet"]["text"], leading=1.34)

    with s.group("s19-right", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "单个子游戏 (a, b) 的转移示意", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        M.pill_tag(g, 942, 248, 180, 48, "当前状态 (2, 4)", tone="sky", size=18.5)
        C.add_arrow_in(g, 896, 274, 796, 336, color=C.TONES["pink"]["strong"], width=2.2)
        C.add_arrow_in(g, 942, 274, 942, 336, color=C.TONES["pink"]["strong"], width=2.2)
        C.add_arrow_in(g, 988, 274, 1088, 336, color=C.PRIMARY, width=2.2)
        M.pill_tag(g, 796, 362, 146, 44, "删 4 → (1,1) SG=0", tone="pink", size=14.0)
        M.pill_tag(g, 942, 362, 144, 44, "删 2 → (1,3) SG=0", tone="pink", size=14.0)
        M.pill_tag(g, 1088, 362, 144, 44, "删 2 → (2,2) SG=1", tone="sky", size=14.0)
        C.add_card_in(g, 694, 424, 496, 128, tone="amber", radius=12)
        C.add_rich_text_in(g, 716, 442, 452, "数据高达 **`2 × 10^{9}`**，不可能真的写二维 DP！\n怎么办？**立刻写暴力打 8×8 的 `SG(a, b)` 表找规律！**", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s19-call", 64, 594, 1152, 58, "记住：本题**每一步都不会改变组的总数**，所以每一组 `(a, b)` 都是完全独立的子游戏！", tone="sky", size=18.5)
    M.save_slide(s, 24, "p2148_stmt")


def _slide_18_p2148_table() -> None:
    s = M.make_slide(25, "07 · 母题三：P2148", "实测打表：8×8 的 SG(a, b) 藏着惊天规律！")
    with s.group("s20-tbl", bounds=Rect(64, 152, 680, 424)) as g:
        C.add_card_in(g, 64, 152, 680, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 172, 628, "暴力 `mex` 实测 SG(a, b) 矩阵（已 Python 全格验证）", size=18.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        vals = [
            ["0", "1", "0", "2", "0", "1", "0", "3"],
            ["1", "1", "2", "2", "1", "1", "3", "3"],
            ["0", "2", "0", "2", "0", "3", "0", "3"],
            ["2", "2", "2", "2", "3", "3", "3", "3"],
            ["0", "1", "0", "3", "0", "1", "0", "3"],
            ["1", "1", "3", "3", "1", "1", "3", "3"],
            ["0", "3", "0", "3", "0", "3", "0", "3"],
            ["3", "3", "3", "3", "3", "3", "3", "3"],
        ]
        # Grid drawing for clean color-coding by SG value
        tone_map = {"0": "pink", "1": "sky", "2": "mint", "3": "violet"}
        ox, oy, cw, ch, gap = 114.0, 224.0, 68.0, 36.0, 6.0
        for c in range(8):
            C.add_rich_text_in(g, ox + c * (cw + gap), oy - 24, cw, f"b={c+1}", size=14.0, color=C.TEXT_MUTED, align="center", leading=1.0)
        for r in range(8):
            C.add_rich_text_in(g, ox - 42, oy + r * (ch + gap), 38, f"a={r+1}", size=14.0, color=C.TEXT_MUTED, align="right", valign="middle", box_h=ch, leading=1.0)
            for c in range(8):
                v = vals[r][c]
                tn = tone_map[v]
                gx = ox + c * (cw + gap)
                gy = oy + r * (ch + gap)
                g.rect(gx, gy, cw, ch, rx=7, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["border"], stroke_width=1.2)
                C.add_rich_text_in(g, gx, gy, cw, v, size=17.0, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=ch, leading=1.0)

    with s.group("s20-obs", bounds=Rect(768, 152, 448, 424)) as g:
        C.add_card_in(g, 768, 152, 448, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 792, 174, 400, "三眼看穿二进制结构！", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 792, 220, 400, [
            "**观察 1（粉色 0）**：当 `a` 和 `b` **全是奇数**时，`SG` 永远是 **`0`**！",
            "**观察 2（减 1 看奇偶）**：令 `x = a-1, y = b-1`，全偶（最低位皆 0）→ `SG = 0`。",
            "**观察 3（按 2 的幂分块）**：前 4×4 块第 4 行/列全 2，8×8 块第 8 行/列全 3！",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_card_in(g, 792, 442, 400, 110, tone="amber", radius=12)
        C.add_rich_text_in(g, 808, 462, 368, "终极猜想：**SG(a, b)**\n= `(a-1) | (b-1)` 末尾连 1 个数！", size=17.2, bold=True, color=C.TEXT, leading=1.42, align="center")
    C.add_callout(s, "s20-call", 64, 594, 1152, 58, "先减 1 转 0-indexed，**`SG(a, b) = 0` 恰好对应 `(a-1) | (b-1)` 最低位是 0**！下一页给出严谨证明。", tone="sky", size=18.0)
    M.save_slide(s, 25, "p2148_table")


def _slide_19_p2148_proof() -> None:
    s = M.make_slide(26, "07 · 母题三：P2148", "公式证明：SG(a, b) = 末尾连续 1 的个数")
    with s.group("s21-top", bounds=Rect(64, 152, 1152, 146)) as g:
        C.add_card_in(g, 64, 152, 1152, 146, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 172, 1096, "令 `x = a - 1, y = b - 1`（范围 `>= 0`）。则操作变为：丢掉一个数，把另一个数 `z` 拆成 **`u + v = z - 1`**。", size=19.0, color=C.TEXT, leading=1.2)
        C.add_rich_text_in(g, 92, 214, 1096, "记 `f(x, y)` = **`(x | y)` 二进制末尾连续 `1` 的个数**（即最低位 `0` 的下标 `k`）。\n只需验证：**① `f(x, y) = 0` 时无法留 0？ ② `f(x, y) = k` 时能走到所有 `0..k-1` 且绝走不到 `k`！**", size=17.5, color=C.TEXT_SUB, leading=1.35)

    with s.group("s21-p", bounds=Rect(64, 320, 1152, 256)) as g:
        C.add_card_in(g, 64, 320, 560, 256, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 90, 342, 510, "① 证明：走不到同值 k（无自环）", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_bullets_in(g, 90, 384, 510, [
            "`f(x, y) = k` 意味着最低 `k` 位（`0..k-1`）在 `x | y` 中全是 `1`，第 `k` 位全是 `0`。",
            "任选 `z`（`x` 或 `y`）拆成 `u + v = z - 1`，**`u, v` 必均 `< z`**。",
            "反证：若 `f(u, v) = k`，则 `u, v mod 2^{k+1}` 均在 `[0, 2^{k} - 1]` 且 `u | v = 2^{k} - 1`；则 `z = u + v + 1 = (u | v) + (u & v) + 1` 第 `k` 位必为 `1`，矛盾！",
        ], size=16.5, bullet_color=C.TONES["pink"]["strong"], space_after=9)

        C.add_card_in(g, 656, 320, 560, 256, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, 342, 510, "② 证明：能走到任意 t（0 <= t <= k - 1）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 682, 384, 510, [
            "因为 `x | y` 第 `t` 位为 `1`，必有某堆 `z` 第 `t` 位是 `1`。",
            "目标让 `u | v` 的**最低 `t` 位全 1、第 `t` 位为 0**。",
            "取 `v = 2^{t} - 1`（低 `t` 位全 1），则 `u = (z - 1) - (2^{t} - 1) = z - 2^{t}`（恰好把 `z` 的第 `t` 位从 1 清 0）！",
        ], size=16.5, bullet_color=C.TONES["mint"]["strong"], space_after=9)
    C.add_callout(s, "s21-call", 64, 594, 1152, 58, "简直是艺术品！**`u = z - 2^{t}`，`v = 2^{t} - 1`** 一行构造秒杀整个证明，单次查询仅 **`O(log V)`**！", tone="mint", size=18.0)
    M.save_slide(s, 26, "p2148_proof")


def _slide_20_p2148_code1() -> None:
    M.add_code_slide(
        27, "07 · 母题三：P2148", "P2148 完整代码（1/3）：计算单个 SG 函数", "p2148_code1",
        M.P2148_CODE, "p2148.cpp", 1, 14, [4, 6, 8, 10, 11],
        "核心要点",
        [
            "使用 `typedef long long ll;` 防止 `a, b = 2 × 10^{9}` 边界溢出。",
            "`x = (a - 1) | (b - 1)` 一步合并两堆奇偶位。",
            "`while (x & 1)` 统计末尾连续 `1` 的个数，最多循环 31 次。",
        ],
        "等价位运算写法",
        "本 `while` 循环写法比\n`__builtin_ctzll(~x)` 更朴素直观、\n且**无全 1 位（`~x == 0`）未定义风险**！",
        "本题每组 `SG` 值不超过 `31`，所以异或和 `xs` 用普通 `int` 即可。",
        "sky",
    )


def _slide_21_p2148_code2() -> None:
    M.add_code_slide(
        28, "07 · 母题三：P2148", "P2148 完整代码（2/3）：多测读入与配对异或", "p2148_code2_p1",
        M.P2148_CODE, "p2148.cpp", 15, 27, [23, 25],
        "读入与配对",
        [
            "每组测试重置 `int xs = 0;` 防跨组污染。",
            "`for (int i = 1; i <= n; i += 2)` 每次取一对。",
            "数据高达 `2 × 10^{9}`，用 `ll a, b;` 读入。",
        ],
        "小技巧",
        "题目保证 `n` 为偶数，步长 `+= 2` 恰读取 `n / 2` 组独立子游戏；每组之间完全互不影响，直接累加异或！",
        "每组 `(a, b)` 的 `SG` 相互独立，直接全部异或即可。",
        "sky",
    )
    M.add_code_slide(
        29, "07 · 母题三：P2148", "P2148 完整代码（3/3）：汇总 SG 并输出", "p2148_code2_p2",
        M.P2148_CODE, "p2148.cpp", 28, 37, [29, 31, 34],
        "输出与验收",
        [
            "全部 `n / 2` 组的 `calcSg(a, b)` 异或进 `xs`。",
            "注意本题输出为全大写 **`YES` / `NO`**！",
            "时间 `O(T · n · log V)`，轻松通过。",
        ],
        "测试验收结果",
        "用例 1：`n=2, (1, 2)` → `SG=1` → **`YES`**；\n用例 2：`n=4, (1,1),(1,3)` → `0 ^ 0 = 0` → **`NO`**；\n8×8 全 64 格与暴力 `mex` 100% 吻合！",
        "异或符号两侧务必留空格（`0 ^ 0 = 0`），既防误认上标也符合代码规范！",
        "mint",
    )


def _slide_22_cf_method() -> None:
    s = M.make_slide(30, "08 · CF 实战与变体", "CF 博弈题通关四步法：打表找规律标准化流程")
    steps = [
        ("1", "确认 ICG 写暴力", "sky", "10 分钟内写出记忆化 `dfs/getSg`，不考虑复杂度，只求 100% 符合题意。"),
        ("2", "打印小表观察特征", "violet", "打印 `n = 0..40`（二维打 `8×8`）。重点看：**① 是否周期循环 ② 0 出现在哪 ③ 是否与二进制有关**。"),
        ("3", "提出猜想并扩大对拍", "amber", "写出猜想 `fastSg(x)`，跟暴力 `getSg(x)` 对拍到 `x = 200`，零差异才算初步过关。"),
        ("4", "验证两条充要性", "mint", "快速口头证明：① 猜想为 0 的局面无路回 0；② 猜想 > 0 的局面总有一步归 0！"),
    ]
    cw, gap = 270.0, 24.0
    for idx, (num, ttl, tn, desc) in enumerate(steps):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s25-s{idx}", bounds=Rect(x, 184, cw, 256)) as g:
            by = M.card_with_badge(g, x, 184, cw, 256, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_rich_text_in(g, x + 20, by + 16, cw - 40, desc, size=17.0, color=C.TEXT, leading=1.44)
            if idx < 3:
                C.add_arrow_in(g, x + cw + 2, 312, x + cw + gap - 2, 312, color=C.PRIMARY, width=2.4)
    with s.group("s25-tip", bounds=Rect(64, 502, 1152, 74)) as g:
        C.add_card_in(g, 64, 502, 1152, 74, tone="slate", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 502, 1100, "**常见规律清单**：取模周期（Bash/CF 取石子）、`n` 的二进制 `ctz`/`popcount`、质因子指数和（变成 Nim 堆！）、黄金分割。", size=17.5, color=C.TEXT, valign="middle", box_h=74, leading=1.0)
    C.add_callout(s, "s25-call", 64, 594, 1152, 58, "特别提醒：**打表绝不是瞎蒙**——猜中规律后只需验证“0→非0”和“非0→0”，省去想复杂 `mex` 的痛苦！", tone="sky", size=18.0)
    M.save_slide(s, 30, "cf_method")


def _slide_23_variants() -> None:
    s = M.make_slide(32, "08 · CF 实战与变体", "两大高频变形：Anti-Nim 与阶梯博弈")
    with s.group("s26-left", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "反", "Anti-Nim（取走最后一颗反而输）", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 88, by + 4, 512, "**SJ 定理**（记 `xs = XOR(a[i])`，`all1` = 全堆均为 1）：", size=17.5, bold=True, color=C.TONES["pink"]["text"], leading=1.2)
        C.add_card_in(g, 88, 286, 512, 138, tone="pink", radius=14)
        C.add_bullets_in(g, 110, 304, 468, [
            "**情况 A（全为 1）**：有**偶数**堆则先手必胜。",
            "**情况 B（至少一堆 `>= 2`）**：`xs != 0` 则先手必胜。",
            "合并一行：`(all1 && n % 2 == 0) || (!all1 && xs != 0)`！",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=10)
        C.add_rich_text_in(g, 88, 444, 512, "核心直觉：只要还有大堆，先手就掌控“最后剩**奇数还是偶数**个 1”的决定权！", size=16.8, color=C.TEXT_SUB, leading=1.38)

    with s.group("s26-right", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "阶", "阶梯博弈（Staircase Nim）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 680, by + 4, 512, "阶梯 `0..n` 上有石子，每次把某阶若干颗**往下一阶移动**，移到阶梯 `0` 结束。", size=17.2, color=C.TEXT, leading=1.32)
        # Staircase mini visual
        for i in range(4):
            sx = 708.0 + i * 112.0
            sy = 374.0 - i * 24.0
            g.rect(sx, sy, 108, 40 + i * 24, rx=6, fill=C.TONES["mint" if i % 2 == 1 else "slate"]["fill"], stroke=C.TONES["mint" if i % 2 == 1 else "slate"]["border"], stroke_width=1.4)
            C.add_rich_text_in(g, sx, sy + 8, 108, f"阶 {i}" + ("★" if i % 2 == 1 else ""), size=16.0, bold=True, color=C.TONES["mint" if i % 2 == 1 else "slate"]["text"], align="center", leading=1.0)
        C.add_card_in(g, 680, 434, 512, 114, tone="mint", radius=14)
        C.add_rich_text_in(g, 702, 452, 468, "**神结论：只看奇数阶做普通 Nim！**\n原因：对手若动偶数阶 `2k → 2k-1`，我原样把这批石子从 `2k-1 → 2k-2`，奇数阶异或和**分毫不差**！", size=16.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s26-call", 64, 594, 1152, 58, "牢记：**Anti-Nim 绝不能直接用 SG 异或判胜负**（因为终局从必败翻成了必胜），必须特判全 1！", tone="amber", size=18.0)
    M.save_slide(s, 32, "variants")


def _slide_14b_sg_mex_trace_viz() -> None:
    s = M.make_slide(20, "06 · SG 表手推", "每次只能取 {1, 2, 4} 个石子：SG[0..7] 完整计算表")
    with s.group("s20v-t", bounds=Rect(64, 160, 1152, 232)) as g:
        C.add_card_in(g, 64, 160, 1152, 232, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 182, 1096, "规则：`SG[x] = mex { SG[x - 1], SG[x - 2], SG[x - 4] }`（未出现的最小非负整数）", size=18.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_array_strip_in(g, 116, 242, ["0", "1", "2", "0", "1", "2", "0", "1"], cell_w=112, cell_h=64, gap=18, tones=["pink", "mint", "sky", "pink", "mint", "sky", "pink", "mint"], indices=["x=0", "x=1", "x=2", "x=3", "x=4", "x=5", "x=6", "x=7"], index_size=15.0, val_size=24.0, center_in=(92, 1096))
        C.add_rich_text_in(g, 92, 342, 1096, "瞬间发现规律：**`SG[x] = x % 3`**！（红=必败态 `SG = 0`）", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    with s.group("s20v-b", bounds=Rect(64, 418, 1152, 152)) as g:
        C.add_card_in(g, 64, 418, 1152, 152, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 438, 1096, "以 `x = 5` 为例验证一步：`5 - 1 = 4 (SG=1)`，`5 - 2 = 3 (SG=0)`，`5 - 4 = 1 (SG=1)`\n后继集合 = **`{0, 1}`** → 最小缺失非负整数 **`mex{0, 1} = 2`！**", size=18.0, color=C.TEXT, leading=1.45, align="center")
    C.add_callout(s, "s20v-call", 64, 594, 1152, 58, "先用暴力打小表 `0..7`，3 秒就能看穿周期规律，再口头验证充要性即可稳 AC！", tone="violet", size=18.0)
    M.save_slide(s, 20, "sg_mex_trace_viz")


def _slide_15b_sg_subgame_xor_viz() -> None:
    s = M.make_slide(22, "06 · SG 定理图解", "Sprague-Grundy 定理：把任意子游戏和变成 Nim 异或！")
    with s.group("s22v-g", bounds=Rect(64, 166, 1152, 396)) as g:
        C.add_card_in(g, 64, 166, 1152, 396, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_flow_node_in(g, 112, 224, 240, 72, "子游戏 G1", subtitle="如：Bash 取石子", tone="sky", title_size=18.5, sub_size=14.5)
        C.add_flow_node_in(g, 112, 326, 240, 72, "子游戏 G2", subtitle="如：树上删边", tone="mint", title_size=18.5, sub_size=14.5)
        C.add_flow_node_in(g, 112, 428, 240, 72, "子游戏 G3", subtitle="如：翻硬币", tone="violet", title_size=18.5, sub_size=14.5)
        C.add_arrow_in(g, 358, 260, 444, 260, color=C.PRIMARY, width=2.8)
        C.add_arrow_in(g, 358, 362, 444, 362, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_arrow_in(g, 358, 464, 444, 464, color=C.TONES["violet"]["strong"], width=2.8)
        C.add_flow_node_in(g, 450, 224, 210, 72, "等价 Nim 堆", subtitle="SG(G1) 颗石子", tone="sky", title_size=17.5, sub_size=14.5)
        C.add_flow_node_in(g, 450, 326, 210, 72, "等价 Nim 堆", subtitle="SG(G2) 颗石子", tone="mint", title_size=17.5, sub_size=14.5)
        C.add_flow_node_in(g, 450, 428, 210, 72, "等价 Nim 堆", subtitle="SG(G3) 颗石子", tone="violet", title_size=17.5, sub_size=14.5)
        C.add_arrow_in(g, 666, 260, 770, 344, color=C.PRIMARY, width=2.8)
        C.add_arrow_in(g, 666, 362, 770, 362, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_arrow_in(g, 666, 464, 770, 380, color=C.TONES["violet"]["strong"], width=2.8)
        C.add_card_in(g, 778, 272, 392, 180, tone="amber", radius=16)
        C.add_rich_text_in(g, 800, 304, 348, "总局面异或和\n**SG(G) = SG(G1) ^ SG(G2) ^ SG(G3)**\n!= 0 → 先手必胜！", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.42)
    C.add_callout(s, "s22v-call", 64, 594, 1152, 58, "牢记：多个**相互独立**、每次只能选一个子游戏走一步的总局面，直接把各子游戏 `SG` 异或！", tone="sky", size=18.0)
    M.save_slide(s, 22, "sg_subgame_xor_viz")


def _slide_22b_anti_nim_sj_viz() -> None:
    s = M.make_slide(31, "08 · Anti-Nim 图解", "SJ 定理决策树：取走最后一颗反而输怎么判？")
    with s.group("s31v-t", bounds=Rect(64, 166, 1152, 396)) as g:
        C.add_card_in(g, 64, 166, 1152, 396, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_flow_node_in(g, 430, 200, 420, 68, "检查所有堆是否全部 <= 1 ?", subtitle="count(a[i] >= 2) == 0 ?", tone="sky", title_size=18.5, sub_size=14.5)
        C.add_arrow_in(g, 520, 270, 340, 336, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_arrow_in(g, 760, 270, 940, 336, color=C.TONES["pink"]["strong"], width=2.8)
        C.add_card_in(g, 116, 342, 448, 176, tone="mint", radius=16)
        C.add_rich_text_in(g, 138, 366, 404, "**是（全是 1 颗孤堆）**\n先手必胜 等价于 **堆数为偶数**（`xs == 0`）\n奇数个 1 堆谁拿谁吃最后一个！", size=17.5, color=C.TONES["mint"]["text"], align="center", leading=1.45)
        C.add_card_in(g, 716, 342, 448, 176, tone="pink", radius=16)
        C.add_rich_text_in(g, 738, 366, 404, "**否（至少有一堆 >= 2）**\n先手必胜 等价于 **`xs != 0`**（同普通 Nim！）\n总能掌控最后 1 堆拿走 1 颗还是全拿！", size=17.5, color=C.TONES["pink"]["text"], align="center", leading=1.45)
    C.add_callout(s, "s31v-call", 64, 594, 1152, 58, "SJ 定理两行代码：**`(allLe1 && xs == 0) || (!allLe1 && xs != 0)`** → 先手必胜！", tone="pink", size=18.0)
    M.save_slide(s, 31, "anti_nim_sj_viz")


def build_part2() -> None:
    _slide_13_mex_sg()
    _slide_14_sg_dag()
    _slide_14b_sg_mex_trace_viz()
    _slide_15_sg_theorem()
    _slide_15b_sg_subgame_xor_viz()
    _slide_16_sg_memo()
    _slide_17_p2148_stmt()
    _slide_18_p2148_table()
    _slide_19_p2148_proof()
    _slide_20_p2148_code1()
    _slide_21_p2148_code2()
    _slide_22_cf_method()
    _slide_22b_anti_nim_sj_viz()
    _slide_23_variants()
