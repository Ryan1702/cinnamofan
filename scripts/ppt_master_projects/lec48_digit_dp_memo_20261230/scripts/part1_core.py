"""Lecture 48 Part 1 (Pages 1-11): Cover, diff, digit Trie, 4 params, memo rule, lead, P2602."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 48 讲",
        title_lines=["数位 DP 与", "状态记忆化模板"],
        subtitle_en="Digit DP · Memoized DFS · limit & lead",
        intro="把区间 [0, R] 看成按十进制位生长的字典树——未贴上界的子树算一次全部复用。",
        tags=[("差分前缀和", "sky"), ("四参记忆化", "mint"), ("前导零处理", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 424, "核心直觉：R = 327 的自由子树复用", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        nodes = {
            "root": (976, 224, "根", "slate"),
            "0": (810, 314, "0..", "mint"),
            "1": (920, 314, "1..", "mint"),
            "2": (1030, 314, "2..", "mint"),
            "3": (1140, 314, "3..", "pink"),
            "f0": (810, 404, "00-99", "sky"),
            "f1": (920, 404, "00-99", "sky"),
            "f2": (1030, 404, "00-99", "sky"),
            "t3": (1140, 404, "<=27", "pink"),
        }
        M.draw_graph(g, nodes, [
            ("root", "0", C.TONES["mint"]["strong"], 2.2, None, True),
            ("root", "1", C.TONES["mint"]["strong"], 2.2, None, True),
            ("root", "2", C.TONES["mint"]["strong"], 2.2, None, True),
            ("root", "3", C.TONES["pink"]["strong"], 2.2, None, True),
            ("0", "f0", C.PRIMARY, 2.0, "4,4", True),
            ("1", "f1", C.PRIMARY, 2.0, "4,4", True),
            ("2", "f2", C.PRIMARY, 2.0, "4,4", True),
            ("3", "t3", C.TONES["pink"]["strong"], 2.2, None, True),
        ], r=27, size=14.0)
        C.add_card_in(g, 768, 456, 416, 114, tone="sky", radius=14)
        C.add_rich_text_in(g, 790, 474, 372, "**绿/蓝子树：`!lim && !lead` 全部复用 `dp[]`！**\n**粉色分支：`lim = 1` 贴着上界 3，**\n单独沿边界深搜；原本 `10^{18}` 降为 **`O(位数×状态×10)`**！", size=15.6, color=C.TEXT, leading=1.42, align="center")
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _slide_02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 48 讲路线：一套模板吃透所有数位统计")
    cards = [
        ("1", "核心框架", "sky", ["区间差分 solve(R)-solve(L-1)", "数位 Trie 复用直觉", "pos / state / lim / lead", "何时能读/写 dp[] 铁律"]),
        ("2", "母题一：P2602", "mint", ["《数字计数》统计 0..9", "前导零对数字 0 的坑", "两套代码思路对比", "10^{12} 范围瞬过"]),
        ("3", "母题二：P2657", "violet", ["《windy 数》差 >= 2", "lead 决定能否跳过差限制", "为什么多测不用 memset", "2×10^{9} 实测验收"]),
        ("4", "母题三与进阶", "amber", ["P4124《手机号码》6 维", "h4 && h8 提前剪枝", "超大字符串免减 1 妙招", "高维变形与避坑双页"]),
    ]
    cw, ch, gap = 270.0, 396.0, 24.0
    for idx, (num, title, tone, items) in enumerate(cards):
        x = 64.0 + idx * (cw + gap)
        with s.group(f"s2-c{idx}", bounds=Rect(x, 162, cw, ch)) as g:
            by = M.card_with_badge(g, x, 162, cw, ch, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 20, by + 12, cw - 40, items, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            M.pill_tag(g, x + cw / 2.0, 514, 180, 38, ["心法地基", "前导零坑", "相邻约束", "综合大成"][idx], tone=tone, size=16.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "数位 DP 是竞赛里**性价比最高的模板之一**：记住 25 行记忆化 DFS 骨架，换个 `state` 就能通杀！", tone="sky", size=18.5)
    M.save_slide(s, 2, "roadmap")


def _slide_03_diff_intro() -> None:
    s = M.make_slide(3, "02 · 核心框架", "题型信号与区间差分：solve(R) - solve(L - 1)")
    with s.group("s3-left", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "1", "三大典型题面信号", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "区间 **`[L, R]` 极大**（通常 `10^{9}`、`10^{12}`、`10^{18}` 甚至 `10^{1000}` 位大整数）。",
            "问区间内满足**“数字自身属性”**的数的个数或权值和（与数本身顺序无关）。",
            "属性只依赖：**当前位、前几位、出现频次、数位和、模余数**。",
        ], size=18.0, space_after=16)
        C.add_card_in(g, 88, 452, 512, 100, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 470, 468, "**一招降维：把双边界 `[L, R]` 变成单上界 `[0, x]`**\n`ans(L, R) = solve(R) - solve(L - 1)`", size=17.8, bold=True, color=C.TONES["mint"]["text"], leading=1.38)

    with s.group("s3-right", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "2", "数轴拆解与 L = 0 边界防护", tone="amber", accent_top=C.TONES["amber"]["strong"])
        # Number line visual
        g.line(704, 286, 1164, 286, stroke=C.TEXT_MUTED, stroke_width=2.5)
        g.rect(704, 272, 460, 28, rx=6, fill=C.TONES["sky"]["fill"], stroke=C.PRIMARY, stroke_width=1.4)
        g.rect(704, 272, 196, 28, rx=6, fill=C.TONES["pink"]["fill"], stroke=C.TONES["pink"]["strong"], stroke_width=1.4)
        M.pill_tag(g, 802, 238, 168, 34, "减去 [0, L - 1]", tone="pink", size=15.5)
        M.pill_tag(g, 1032, 238, 178, 34, "保留 [L, R]", tone="mint", size=15.5)
        C.add_rich_text_in(g, 690, 312, 40, "0", size=17.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_rich_text_in(g, 834, 312, 66, "L - 1", size=16.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 906, 312, 36, "L", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 1146, 312, 36, "R", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_bullets_in(g, 680, 376, 512, [
            "**拆分写法**：`while (x > 0) { dig[++len] = x % 10; x /= 10; }`，从高位 `len` 往低位 `1` 搜。",
            "**`L = 0` 防护**：`solve(x)` 开头特判 `if (x < 0) return 0;`（否则 `L-1 = -1` 出错！）。",
            "**特例 `x = 0`**：`0` 是否合法？按题意决定返回 `0` 还是 `1`。",
        ], size=17.0, bullet_color=C.TONES["amber"]["strong"], space_after=11)
    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "如果 `L` 是 `10^{1000}` 的字符串怎么办？直接算 **`solve(R) - solve(L) + check(L)`**，彻底告别高精度减 1！", tone="violet", size=18.0)
    M.save_slide(s, 3, "diff_intro")


def _slide_04_trie_reuse() -> None:
    s = M.make_slide(4, "02 · 核心框架", "破局直觉：数位字典树上的“自由子树”复用")
    with s.group("s4-viz", bounds=Rect(64, 152, 1152, 294)) as g:
        C.add_card_in(g, 64, 152, 1152, 294, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "以统计 [0, 327] 为例：百位选完后，剩下的两位数子树结构完全一样！", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        # 4 subtrees side-by-side
        subtrees = [
            (108, "百位 = 0", "00..99（前导零!）", "lead = 1→0", "amber"),
            (378, "百位 = 1", "00..99（全自由!）", "dp[2][state] 算", "mint"),
            (648, "百位 = 2", "00..99（全自由!）", "dp[2][state] 复用!", "sky"),
            (918, "百位 = 3", "00..27（受上界卡!）", "lim = 1 不可复用", "pink"),
        ]
        for i, (x, top, mid, bot, tn) in enumerate(subtrees):
            M.pill_tag(g, x + 112, 240, 180, 42, top, tone=tn, size=17.0)
            C.add_arrow_in(g, x + 112, 263, x + 112, 296, color=C.TONES[tn]["strong"], width=2.4)
            C.add_card_in(g, x, 300, 224, 120, tone=tn, radius=14)
            C.add_rich_text_in(g, x + 12, 318, 200, mid, size=16.5, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, x + 12, 362, 200, bot, size=16.2, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            if i == 2:
                C.add_arrow_in(g, 608, 360, 642, 360, color=C.PRIMARY, width=2.6)
    with s.group("s4-bot", bounds=Rect(64, 466, 1152, 110)) as g:
        C.add_card_in(g, 64, 466, 1152, 110, tone="slate", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 488, 1096, "**为什么这样就飞快了？**\n18 位数总共最多 `10^{18}` 个数，但剥去受 `lim` 限制的唯一 1 条主干路径，其余全是**标准 0..9 自由满十叉树**。\n每对 `(pos, state)` 最多被真正计算 **1 次**，总状态数只有 **`位数 × 状态数`**，毫秒级通关！", size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "记住：如果前导位全是 `0`，低位可能受“前导零规则”影响，所以通常要求 **`!lim && !lead`** 才读写 `dp`！", tone="mint", size=18.0)
    M.save_slide(s, 4, "trie_reuse")


def _slide_05_four_params() -> None:
    s = M.make_slide(5, "02 · 核心框架", "万能 dfs 四大参数解剖：pos / state / lim / lead")
    params = [
        ("pos", "剩余位数 / 当前位", "sky", "从最高位 `len` 往下递减到 `0`。\n`pos == 0` 是递归终点，返回 `1`（合法）或累计值（如 `cnt`）。"),
        ("state", "题目关心的历史状态", "violet", "比如上一位数字 `pre`、当前目标出现次数 `cnt`、是否有三连 `tri`、余数 `rem`。\n**绝不能把无关历史塞进 state！**"),
        ("lim", "是否紧贴上界（0 / 1）", "pink", "`lim = 1` 表示前面高位**全都选了上界 `dig[]`**。\n决定本位枚举上界：`int up = lim ? dig[pos] : 9;`。\n下一层：`lim && (d == up)`。"),
        ("lead", "是否仍在前导零（0 / 1）", "amber", "`lead = 1` 表示前面高位**全都选了 `0`**（数字尚未真正开始）。\n下一层：`lead && (d == 0)`。\n决定 `0` 是否算数、能否跳过相邻限制。"),
    ]
    cw, ch, gx, gy = 564.0, 196.0, 24.0, 24.0
    for idx, (p, ttl, tn, body) in enumerate(params):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s5-p{idx}", bounds=Rect(x, y, cw, ch)) as g:
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=16, accent_left=C.TONES[tn]["strong"])
            M.pill_tag(g, x + 78, y + 40, 108, 40, p, tone=tn, size=18.5)
            C.add_rich_text_in(g, x + 148, y + 20, cw - 170, ttl, size=20.0, bold=True, color=C.TEXT, valign="middle", box_h=40, leading=1.0)
            C.add_rich_text_in(g, x + 26, y + 76, cw - 52, body, size=16.8, color=C.TEXT_SUB, leading=1.42)
    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "固定位长题目（如 `P4124` 11 位手机号，首位 >= 1）天然无前导零，可直接省掉 `lead` 参数！", tone="sky", size=18.5)
    M.save_slide(s, 5, "four_params")


def _slide_06_memo_rule() -> None:
    s = M.make_slide(6, "02 · 核心框架", "记忆化读写铁律：多测为什么可以不清空 dp？")
    with s.group("s6-code", bounds=Rect(64, 152, 616, 424)) as g:
        code = [
            'll dfs(int pos, int st, int lim, int lead)',
            '{',
            '    if (pos == 0)',
            '        return check(st, lead);',
            '    if (!lim && !lead && dp[pos][st] != -1)',
            '        return dp[pos][st];',
            '    int up = lim ? dig[pos] : 9;',
            '    ll ret = 0;',
            '    for (int d = 0; d <= up; d++)',
            '    {',
            '        int nlead = lead && (d == 0);',
            '        ret += dfs(pos - 1, nxt(st, d, nlead),',
            '                   lim && (d == up), nlead);',
            '    }',
            '    if (!lim && !lead)',
            '        dp[pos][st] = ret;',
            '    return ret;',
            '}',
        ]
        # Wait: 18 lines, trim to 16 crisp lines so line height stays generous!
        code14 = [
            'll dfs(int pos, int st, int lim, int lead)',
            '{',
            '    if (pos == 0)',
            '        return check(st, lead);',
            '    if (!lim && !lead && dp[pos][st] != -1)',
            '        return dp[pos][st];',
            '    int up = lim ? dig[pos] : 9;',
            '    ll ret = 0;',
            '    for (int d = 0; d <= up; d++)',
            '        ret += dfs(pos - 1, nxt(st, d),',
            '                   lim && (d == up), lead && (d == 0));',
            '    if (!lim && !lead)',
            '        dp[pos][st] = ret;',
            '    return ret;',
            '}',
        ]
        C.add_code_box_in(g, 64, 152, 616, code14, title="digit_dp_template.cpp", hl_lines=[3, 5, 6, 12, 13], size_px=16.5, line_h_px=24.4, head_h=34, pad_y=8)

    with s.group("s6-rhs", bounds=Rect(704, 152, 512, 424)) as g:
        C.add_card_in(g, 704, 152, 512, 212, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 730, 174, 460, "为什么 `dp` 可以跨 `R` 与多测复用？", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 730, 214, 460, "当 **`!lim && !lead`** 时，剩余 `pos` 位自由填入 `0..9`，**与上界 `R` 和高位无关！**", size=16.5, color=C.TEXT, leading=1.38)
        C.add_bullets_in(g, 730, 274, 460, [
            "`solve(R)` 与 `solve(L - 1)` 共用一张 `dp` 表！",
            "多组测试只要规则不变，**`memset` 放 `main` 开头一次即可！**",
        ], size=16.2, bullet_color=C.TONES["mint"]["strong"], space_after=10)

        C.add_card_in(g, 704, 384, 512, 192, tone="pink", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 730, 406, 460, "何时**必须**清空 `dp`？", size=19.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_bullets_in(g, 730, 444, 460, [
            "外层枚举了**未放入 `dp` 维度的参数**（如 P2602 的目标数字 `tar`！）。",
            "多测每次的**题目约束不同**（如输入的模数 `mod` 或禁用数字变了）。",
        ], size=16.6, bullet_color=C.TONES["pink"]["strong"], space_after=10)
    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "黄金自检：**读和写 `dp[]` 的 `if` 条件必须 100% 一模一样**——若不清空，就确保规则全局唯一！", tone="amber", size=18.0)
    M.save_slide(s, 6, "memo_rule")


def _slide_07_lead_faces() -> None:
    s = M.make_slide(8, "02 · 核心框架", "前导零的两副面孔：最容易写错的 1 行代码")
    with s.group("s7-l", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "A", "面孔一：计数前导零本身（P2602）", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by + 6, 512, "数字 **`007`** 实际是 **`7`**，前面的两个 `0` **不能计入数字 0 的出现次数！**", size=18.0, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 88, 300, 512, 120, tone="sky", radius=14)
        C.add_rich_text_in(g, 110, 322, 468, "正确判断：**先算 `nlead = lead && (d == 0)`**\n`if (!nlead && d == tar) ncnt++;`", size=17.5, bold=True, color=C.PRIMARY_DARK, leading=1.42)
        C.add_rich_text_in(g, 88, 444, 512, "一旦遇到第一个非零位，`lead` 永久变成 `0`，此后再出现的 `0`（如 `105` 中间的 `0`）都会被**正常计数**！", size=17.0, color=C.TEXT_SUB, leading=1.38)

    with s.group("s7-r", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "B", "面孔二：前导零不受相邻约束（P2657）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 680, by + 6, 512, "数字 **`007`** 实际是一位数 `7`，**不能要求 `|7 - 0| >= 2`**——因为 `0` 不是真实的前一位！", size=18.0, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 680, 300, 512, 120, tone="violet", radius=14)
        C.add_rich_text_in(g, 702, 322, 468, "正确判断：**`if (!lead && abs(d - pre) < 2)`**\n`    continue;`", size=17.5, bold=True, color=C.TONES["violet"]["text"], leading=1.42)
        C.add_rich_text_in(g, 680, 444, 512, "例：`001` 也是合法 windy 数！因为填入 `1` 时 `lead` 仍是 `1`，直接跳过相邻差检查，然后 `nlead = 0`。", size=17.0, color=C.TEXT_SUB, leading=1.38)
    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "细节对比：**计数用 `!nlead`（填完当前位后），相邻比较用 `!lead`（填当前位前）**——记死这一句！", tone="pink", size=18.0)
    M.save_slide(s, 8, "lead_faces")


def _slide_08_p2602_stmt() -> None:
    s = M.make_slide(11, "03 · 母题一：P2602", "洛谷 P2602《数字计数》：统计 0..9 出现次数")
    with s.group("s8-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "给定正整数区间 **`[a, b]`**（`1 <= a <= b <= 10^{12}`）。",
            "求区间内所有整数写成十进制（**无前导零**）后，数码 **`0, 1, 2, ..., 9`** 各自出现了多少次。",
            "输出 10 个整数，空格隔开。",
        ], size=18.2, space_after=16)
        C.add_card_in(g, 88, 426, 532, 126, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 444, 488, "**样例核对：`[1, 99]`**\n数码 `1..9`：每个出现 **`20`** 次（个位 10 + 十位 10）；\n数码 `0`：仅出现 **`9`** 次（10, 20, ..., 90）！", size=17.0, color=C.TEXT, leading=1.42)

    with s.group("s8-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "状态设计与复杂度分析", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 694, 224, 496, [
            "外层循环枚举目标数码 **`tar = 0..9`**。",
            "状态 `dfs(pos, cnt, tar, lim, lead)`：`cnt` = 前面已出现 `tar` 的次数。",
            "记忆化数组：`dp[15][15]`（每次换 `tar` 必 `memset(-1)`！）。",
            "终点 `pos == 0` 直接返回 **`cnt`**！",
        ], size=17.8, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_card_in(g, 694, 448, 496, 104, tone="sky", radius=12)
        C.add_rich_text_in(g, 716, 466, 452, "**时间复杂度**\n`10 × 13 × 13 × 10` 约 `1.7 × 10^{4}` 次运算！\n**比暴力扫 `10^{12}` 快一亿倍！**", size=17.0, bold=True, color=C.PRIMARY_DARK, leading=1.38)
    C.add_callout(s, "s8-call", 64, 594, 1152, 58, "提醒：答案最大可达 `1.2 × 10^{12}`（`1..10^{12}`），必须使用 **`typedef long long ll;`**！", tone="amber", size=18.5)
    M.save_slide(s, 11, "p2602_stmt")


def _slide_09_p2602_trace() -> None:
    s = M.make_slide(12, "03 · 母题一：P2602", "图解数码 0 的前导零轨迹：为什么 005 得 0 而 105 得 1？")
    with s.group("s9-t1", bounds=Rect(64, 152, 560, 424)) as g:
        M.card_with_badge(g, 64, 152, 560, 424, "A", "数字 005（实际为 5，tar = 0）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        rows_a = [
            ("百位 d = 0", "lead=1 → nlead=1", "跳过! cnt=0", "slate"),
            ("十位 d = 0", "lead=1 → nlead=1", "跳过! cnt=0", "slate"),
            ("个位 d = 5", "lead=1 → nlead=0", "d≠0, cnt=0", "mint"),
        ]
        for i, (pos, st, res, tn) in enumerate(rows_a):
            yy = 236.0 + i * 94.0
            C.add_card_in(g, 92, yy, 504, 74, tone=tn, radius=12)
            C.add_rich_text_in(g, 114, yy, 140, pos, size=17.5, bold=True, color=C.TEXT, valign="middle", box_h=74, leading=1.0)
            C.add_rich_text_in(g, 256, yy, 190, st, size=16.0, color=C.TEXT_SUB, valign="middle", box_h=74, leading=1.0)
            C.add_rich_text_in(g, 450, yy, 134, res, size=16.5, bold=True, color=C.TONES[tn]["text"], align="right", valign="middle", box_h=74, leading=1.0)
        C.add_rich_text_in(g, 92, 520, 504, "最终返回 **`cnt = 0`**（完美忽略前导零！）", size=17.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)

    with s.group("s9-t2", bounds=Rect(656, 152, 560, 424)) as g:
        M.card_with_badge(g, 656, 152, 560, 424, "B", "数字 105（中间有 0，tar = 0）", tone="sky", accent_top=C.PRIMARY)
        rows_b = [
            ("百位 d = 1", "lead=1 → nlead=0", "破冰! cnt=0", "sky"),
            ("十位 d = 0", "lead=0 → nlead=0", "计入! cnt=1", "mint"),
            ("个位 d = 5", "lead=0 → nlead=0", "d≠0, cnt=1", "slate"),
        ]
        for i, (pos, st, res, tn) in enumerate(rows_b):
            yy = 236.0 + i * 94.0
            C.add_card_in(g, 684, yy, 504, 74, tone=tn, radius=12)
            C.add_rich_text_in(g, 706, yy, 140, pos, size=17.5, bold=True, color=C.TEXT, valign="middle", box_h=74, leading=1.0)
            C.add_rich_text_in(g, 848, yy, 190, st, size=16.0, color=C.TEXT_SUB, valign="middle", box_h=74, leading=1.0)
            C.add_rich_text_in(g, 1042, yy, 134, res, size=16.5, bold=True, color=C.TONES[tn]["text"], align="right", valign="middle", box_h=74, leading=1.0)
        C.add_rich_text_in(g, 684, 520, 504, "最终返回 **`cnt = 1`**（中间的 0 准确计入！）", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s9-call", 64, 594, 1152, 58, "特别核对 `x = 1, tar = 0`：`solve(1, 0) = 0`, `solve(0, 0) = 0`，差为 **`0`**，与样例 `[1, 1]` 完全一致！", tone="sky", size=18.0)
    M.save_slide(s, 12, "p2602_trace")


def _slide_10_p2602_code1() -> None:
    M.add_code_slide(
        13, "03 · 母题一：P2602", "P2602 完整代码：核心记忆化 dfs（续 1/2）", "p2602_code1_p1",
        M.P2602_CODE, "p2602.cpp", 1, 13, [9],
        "核心要点",
        [
            "`dp[pos][cnt]` 仅在 `!lim && !lead` 读写。",
            "先更新 `nlead = lead && (d == 0)`，再判 `!nlead && d == tar`。",
            "注意 `tar` 不在 `dp` 下标中，因此**换 `tar` 时必须清空 `dp`**。",
        ],
        "为什么不用把 `tar` 放进 dp？",
        "不放进去只需在 `solve()` 中\n`memset(dp, -1)` 清零，\n仅占 `225` 格、省空间更好记！",
        "切记 `pos == 0` 返回 `cnt`，它已经累计了整条路径上的目标数码个数。",
        "sky",
    )
    M.add_code_slide(
        14, "03 · 母题一：P2602", "P2602 完整代码：核心记忆化 dfs（续 2/2）", "p2602_code1_p2",
        M.P2602_CODE, "p2602.cpp", 14, 25, [17, 18, 19, 20, 22],
        "核心要点",
        [
            "`dp[pos][cnt]` 仅在 `!lim && !lead` 读写。",
            "先更新 `nlead = lead && (d == 0)`，再判 `!nlead && d == tar`。",
            "注意 `tar` 不在 `dp` 下标中，因此**换 `tar` 时必须清空 `dp`**。",
        ],
        "为什么不用把 `tar` 放进 dp？",
        "不放进去只需在 `solve()` 中\n`memset(dp, -1)` 清零，\n仅占 `225` 格、省空间更好记！",
        "切记 `pos == 0` 返回 `cnt`，它已经累计了整条路径上的目标数码个数。",
        "sky",
    )


def _slide_11_p2602_code2() -> None:
    M.add_code_slide(
        15, "03 · 母题一：P2602", "P2602 完整代码：拆位 solve 与主函数（续 1/2）", "p2602_code2_p1",
        M.P2602_CODE, "p2602.cpp", 26, 38, [28, 36, 37],
        "核心要点",
        [
            "`if (x <= 0) return 0;` 稳防 `l = 1` 时\n`l - 1 = 0` 的边界情况。",
            "`dig[++len] = x % 10;` 高位在 `dig[len]`，低位在 `dig[1]`。",
            "输出严格 `10` 个数字，无行末多余空格。",
        ],
        "测试验收结果",
        "`[1, 99]` → `9 20 20 20 20 20 20 20 20 20`；\n`[1, 1]` → `0 1 0 0 0 0 0 0 0 0`；\n`[1, 10^{12}]` → `0` 为 `1088888888901`，`1` 为 `1200000000001`！",
        "注意：`solve(r, d)` 和 `solve(l - 1, d)` 内部各 `memset` 一次，总共只执行 20 次 `225` 格清零。",
        "mint",
    )
    M.add_code_slide(
        16, "03 · 母题一：P2602", "P2602 完整代码：拆位 solve 与主函数（续 2/2）", "p2602_code2_p2",
        M.P2602_CODE, "p2602.cpp", 39, 51, [46, 47],
        "核心要点",
        [
            "`if (x <= 0) return 0;` 稳防 `l = 1` 时\n`l - 1 = 0` 的边界情况。",
            "`dig[++len] = x % 10;` 高位在 `dig[len]`，低位在 `dig[1]`。",
            "输出严格 `10` 个数字，无行末多余空格。",
        ],
        "测试验收结果",
        "`[1, 99]` → `9 20 20 20 20 20 20 20 20 20`；\n`[1, 1]` → `0 1 0 0 0 0 0 0 0 0`；\n`[1, 10^{12}]` → `0` 为 `1088888888901`，`1` 为 `1200000000001`！",
        "注意：`solve(r, d)` 和 `solve(l - 1, d)` 内部各 `memset` 一次，总共只执行 20 次 `225` 格清零。",
        "mint",
    )


def _slide_06b_digit_tree_lim() -> None:
    s = M.make_slide(7, "02 · 搜索树图解", "DFS 填数树可视化：上界 N = 235 的紧绷主干与自由子树")
    with s.group("s7v-l", bounds=Rect(64, 156, 668, 412)) as g:
        C.add_card_in(g, 64, 156, 668, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 628, "逐位填写 3 位数 `<= 235`（`pos = 3 → 2 → 1`）", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "r": (398, 240, "根", "slate"),
            "0": (176, 336, "0", "mint"),
            "1": (398, 336, "1", "mint"),
            "2": (608, 336, "2", "pink"),
            "0x": (176, 444, "自", "mint"),
            "1x": (398, 444, "自", "mint"),
            "22": (526, 444, "0..2", "mint"),
            "23": (668, 444, "3", "pink"),
        }
        edges = [
            ("r", "0", C.TONES["mint"]["strong"], 2.8, None, False),
            ("r", "1", C.TONES["mint"]["strong"], 2.8, None, False),
            ("r", "2", C.TONES["pink"]["strong"], 3.4, None, False),
            ("0", "0x", C.TONES["mint"]["strong"], 2.6, None, False),
            ("1", "1x", C.TONES["mint"]["strong"], 2.6, None, False),
            ("2", "22", C.TONES["mint"]["strong"], 2.6, None, False),
            ("2", "23", C.TONES["pink"]["strong"], 3.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=24, size=14.5)
        C.add_rich_text_in(g, 84, 514, 628, "颜色语义：红=**紧贴上界 `lim = 1`（不可记忆化）** · 绿「自」=**自由 `lim = 0`（复用 `dp[]`）**", size=14.6, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s7v-r", bounds=Rect(756, 156, 460, 412)) as g:
        by = M.card_with_badge(g, 756, 156, 460, 412, "悟", "为何时间复杂度骤降？", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 780, by + 14, 412, [
            "红色 `lim = 1` 路径整棵树**只有 1 条链**（长度最多 18）！",
            "其余所有绿色分支均是自由填写 `0..9` 的**完整十叉子树**。",
            "只要 `dp[pos][st]` 算过 1 次，后续千万条同状态分支**`O(1)` 直接命中返回！**",
        ], size=16.5, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 986, 496, 360, 38, "这就是数位 DP 快十万亿倍的秘密！", tone="mint", size=14.8)
    C.add_callout(s, "s7v-call", 64, 594, 1152, 58, "牢记：**紧贴上界永远只有一条窄脊柱；真正占满 99.99% 的自由子树全靠 `dp[]` 秒杀！**", tone="sky", size=18.0)
    M.save_slide(s, 7, "digit_tree_lim")


def _slide_07b_lead_zero_contrast() -> None:
    s = M.make_slide(9, "02 · 前导零反例", "直观对比：007（前导零）vs 107（真实零）")
    with s.group("s9v-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "假", "实际数字 7（补位写作 007）", tone="amber", accent_top=C.TONES["amber"]["strong"])
        C.add_array_strip_in(g, 146, 252, ["0", "0", "7"], cell_w=92, cell_h=60, gap=24, tones=["amber", "amber", "sky"], indices=["lead=1", "lead=1", "lead=0"], index_size=14.5, val_size=24.0, center_in=(88, 512))
        C.add_bullets_in(g, 88, 362, 512, [
            "前两位 `0` 只是**占位符**，根本不是数字 `0`！",
            "**计数题**：`nlead = 1` 时绝不能把 `0` 计入出现次数！",
            "**相邻差题 (P2657)**：`lead = 1` 时 `7` 是首位，无需和前面的 `0` 比 `|7 - 0| >= 2`！",
        ], size=16.2, bullet_color=C.TONES["amber"]["strong"], space_after=14)
    with s.group("s9v-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "真", "实际数字 107（中间的 0 是真数字）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_array_strip_in(g, 738, 252, ["1", "0", "7"], cell_w=92, cell_h=60, gap=24, tones=["sky", "mint", "sky"], indices=["lead=0", "lead=0", "lead=0"], index_size=14.5, val_size=24.0, center_in=(676, 516))
        C.add_bullets_in(g, 676, 362, 516, [
            "首位填了 `1` 之后，**`lead` 永久变成 `0`**！",
            "**计数题**：中间的 `0` 是货真价实的 `0`，必须正常计数 `+1`！",
            "**相邻差题 (P2657)**：必须检查 `|1 - 0| = 1 < 2`，因此 **`107` 不是 Windy 数！**",
        ], size=16.2, bullet_color=C.TONES["mint"]["strong"], space_after=14)
    C.add_callout(s, "s9v-call", 64, 594, 1152, 58, "一眼分清：`lead` 状态迁移只需 1 行 **`int nlead = lead && (d == 0);`**——一旦非零，永不回头！", tone="amber", size=18.0)
    M.save_slide(s, 9, "lead_zero_contrast")


def _slide_07c_memo_hit_viz() -> None:
    s = M.make_slide(10, "02 · 记忆化命中", "为什么 0xx 和 1xx 可以共享同一份 dp[2][st]？")
    with s.group("s10v-top", bounds=Rect(64, 166, 1152, 396)) as g:
        C.add_card_in(g, 64, 166, 1152, 396, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_flow_node_in(g, 112, 232, 280, 74, "分支 A：1xx", subtitle="pos=2, lim=0, lead=0", tone="sky", title_size=18.5, sub_size=14.5)
        C.add_flow_node_in(g, 112, 368, 280, 74, "分支 B：0xx（无前导零约束）", subtitle="pos=2, lim=0, lead=0", tone="mint", title_size=17.5, sub_size=14.5)
        C.add_arrow_in(g, 396, 269, 496, 326, color=C.PRIMARY, width=3.0)
        C.add_arrow_in(g, 396, 405, 496, 348, color=C.TONES["mint"]["strong"], width=3.0)
        C.add_card_in(g, 502, 272, 290, 130, tone="violet", radius=16)
        C.add_rich_text_in(g, 522, 296, 250, "共享缓存格\n**dp[2][st]**", size=20.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.35)
        C.add_rich_text_in(g, 522, 366, 250, "剩余 2 位任选 00..99", size=14.5, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_arrow_in(g, 796, 337, 868, 337, color=C.TONES["violet"]["strong"], width=3.0)
        C.add_flow_node_in(g, 874, 240, 296, 72, "首次访问 → 算并写入", subtitle="保存进 dp[2][st]", tone="mint", title_size=17.5, sub_size=14.0)
        C.add_flow_node_in(g, 874, 362, 296, 72, "再次访问 → O(1) 返回", subtitle="直接跳过 100 种组合！", tone="amber", title_size=17.5, sub_size=14.0)
        C.add_rich_text_in(g, 92, 488, 1096, "注意：若 `2xx` 紧贴上界 `235`（`lim = 1`），剩余 2 位只能选 **`00..35`**，因此**绝不能读写 `dp[2][st]`**！", size=17.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.2)
    C.add_callout(s, "s10v-call", 64, 594, 1152, 58, "只要剩余位不受上界与前导零约束，合法方案数就只取决于 **`(pos, st)`**——这正是无后效性！", tone="violet", size=18.0)
    M.save_slide(s, 10, "memo_hit_viz")


def build_part1() -> None:
    _slide_01_cover()
    _slide_02_roadmap()
    _slide_03_diff_intro()
    _slide_04_trie_reuse()
    _slide_05_four_params()
    _slide_06_memo_rule()
    _slide_06b_digit_tree_lim()
    _slide_07_lead_faces()
    _slide_07b_lead_zero_contrast()
    _slide_07c_memo_hit_viz()
    _slide_08_p2602_stmt()
    _slide_09_p2602_trace()
    _slide_10_p2602_code1()
    _slide_11_p2602_code2()
