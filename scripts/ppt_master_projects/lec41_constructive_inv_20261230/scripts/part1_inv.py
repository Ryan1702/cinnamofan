"""Part 1 (Slides 1–9): Cover, Map, Invariants, Monovariant, Small-n Gadgets & Parity Permutation."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 41 讲",
        title_lines=["构造算法、不变量", "与极端原理"],
        subtitle_en="Constructive, Invariants & Extremal Principle",
        intro="从奇偶与染色「体检指标」到双端展开极端原理，\n再用 SPJ 校验器闭环验证构造答案 —— CF 破壁核心！",
        tags=[("不变量", "sky"), ("极端原理", "violet"), ("SPJ 校验", "mint")],
        title_size=48.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "核心模型预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 240, tone="white", radius=14, border_w=1.2)
    C.add_array_strip_in(
        pv, 788, 224, ["2", "4", "1", "3", "5"],
        indices=["偶", "偶", "奇", "奇", "奇"],
        tones=["sky", "sky", "mint", "mint", "mint"],
        cell_w=64, cell_h=52, gap=12, center_in=(788, 376), val_size=20.0,
    )
    C.add_rich_text_in(pv, 780, 322, 392, "相邻差：2, 3, 2, 2（全部 ≥ 2）√", size=17.5, bold=True, color="#047857", align="center", leading=1.0)
    C.add_card_in(pv, 788, 362, 376, 56, tone="sky", radius=12)
    C.add_rich_text_in(pv, 800, 362, 352, "偶组内部差 2 · 奇组内部差 2 · 接缝 4→1 差 3", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=56, leading=1.0)
    C.add_card_in(pv, 764, 454, 424, 52, tone="violet", radius=12)
    C.add_rich_text_in(pv, 780, 454, 392, "不变量对 → 构造可行 | 不变量错 → NO", size=16.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=52, leading=1.0)
    for i, (lbl, tn) in enumerate([("奇偶分组", "sky"), ("CF 1339B", "violet"), ("checker", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "构造题三大支柱：体检 · 极值 · 校验闭环")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 224)) as g:
        specs = [
            ("1", "不变量与单调量", "sky", "永远不变的体检指标", "奇偶性、交替和、黑白染色判无解；\n能量函数证明过程必然停机。"),
            ("2", "极端原理与展开", "violet", "盯住最大与最小", "排序后双端交替取数，\n秒杀 CF 1339B 相邻差递增构造。"),
            ("3", "打表归纳与 SPJ", "mint", "多解必须配校验器", "小规模手判可行性 + Gadgets 拼装，\n手写 checker.cpp 自动验收。"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (num, tt, tn, sub, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            by = M.card_with_badge(g, x, 148, cw, 224, num, tt, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_chip_in(g, x + 20, by + 4, 210, 28, sub, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, by + 46, cw - 40, desc, size=17.5, color=C.TEXT_SUB, leading=1.42)
    with s.group("s2-flow", bounds=Rect(64, 404, 1152, 148)) as g:
        C.add_card_in(g, 64, 404, 1152, 148, tone="white", radius=16)
        C.add_chip_in(g, 88, 422, 216, 28, "考场构造四步标准流", tone="sky", size=16.0)
        steps = [
            ("判可行性", "算不变量筛 NO", "pink"),
            ("探小样例", "n = 1..5 打表", "sky"),
            ("找简单解", "极端/分组/拼装", "violet"),
            ("写校验器", "checker 对拍验收", "mint"),
        ]
        nw, gap = 242, 34
        for i, (t1, t2, tn) in enumerate(steps):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 462, nw, 70, t1, subtitle=t2, tone=tn, title_size=18.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 497, x + nw + gap - 4, 497, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "CF / AtCoder 铁律：构造题往往有**无穷多组答案**，我们要的不是最巧妙的解，而是**最容易写对与证明**的解！", tone="sky", size=18.5)
    M.save_slide(s, 2, "map")


def slide_03_mindset() -> None:
    s = M.make_slide(3, "02 · 思维切换", "构造题 vs 最优化题：不要穷举，要造出规则")
    with s.group("s3-cols", bounds=Rect(64, 152, 1152, 310)) as g:
        C.add_card_in(g, 64, 152, 560, 310, tone="white", radius=16, accent_top="#64748B")
        C.add_chip_in(g, 88, 174, 240, 32, "传统求值 / 最优化题", tone="slate", size=16.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "答案唯一（一个数值或最优解）",
            "核心任务：剪枝、DP、数据结构不漏算",
            "核对方式：直接 `diff` 比对标准输出",
            "瓶颈常在时间复杂度卡常",
        ], size=18.5, bullet_color="#64748B", space_after=15)
        C.add_card_in(g, 656, 152, 560, 310, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 680, 174, 252, 32, "构造题（Constructive）", tone="sky", size=16.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "满足全部约束的**任意合法解**均 AC",
            "核心任务：**人为强化约束**换取规律对称",
            "核对方式：无法用 `diff`，必须写 **SPJ `checker`**",
            "瓶颈常在找不变量与边界特判",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=15)
    with s.group("s3-bot", bounds=Rect(64, 482, 1152, 92)) as g:
        C.add_card_in(g, 64, 482, 1152, 92, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 90, 482, 1100, "黄金心法：**主动加限制**！题目只要求「差 ≥ 2」，我们就直接让组内**差全等于 2**；\n题目允许任意排列，我们就直接按**奇偶分两半**或**排序后双端展开**！", size=18.5, color=C.TEXT, valign="middle", box_h=92, leading=1.35)
    C.add_callout(s, "s3-call", 64, 596, 1152, 56, "顺手提醒：如果题面允许输出任意合法方案，千万别怕自己答案和样例不一样 —— 用 `checker` 验！", tone="mint", size=18.5)
    M.save_slide(s, 3, "mindset")


def slide_04_invariants() -> None:
    s = M.make_slide(5, "02 · 不变量体检", "四大高频不变量：一眼判死不可能的操作")
    with s.group("s4-grid", bounds=Rect(64, 152, 1152, 424)) as g:
        cards = [
            ("奇偶性 Parity", "sky", "每次操作同时给两个数各 `+1` 或各 `-1` → **总和奇偶性不变**。\n判死：初末状态总和奇偶不同直接 `NO`！"),
            ("模同余 Modulo", "violet", "每次把一个数 `±k` → **`sum mod k` 恒定不变**。\n扩展：矩阵每行/列同时操作，查行列余数！"),
            ("交替和 Alt-Sum", "mint", "相邻两数同加 `1` → **`a[1] - a[2] + a[3] - ...` 恒定**！\n等效于给位置黑白染色，黑和减白和不变。"),
            ("黑白染色 Coloring", "pink", "棋盘缺掉两个**同色角**后，能否用 `1 × 2` 骨牌铺满？\n每张骨牌必盖 `1 黑 + 1 白` → 黑白数不等直接无解！"),
        ]
        cw, ch = 564, 200
        for i, (tt, tn, body) in enumerate(cards):
            x = 64 + (i % 2) * (cw + 24)
            y = 152 + (i // 2) * (ch + 24)
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=16, accent_left=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 24, y + 18, 224, 30, tt, tone=tn, size=16.5)
            C.add_rich_text_in(g, x + 24, y + 66, cw - 48, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "考场直觉：看到「可以执行任意次某操作」，第一反应就是找一个**操作前 = 操作后**的体检指标！", tone="violet", size=18.5)
    M.save_slide(s, 5, "invariants")


def slide_05_monovariant() -> None:
    s = M.make_slide(7, "02 · 单调量证明", "单调量（Monovariant）：证明算法一定停机")
    with s.group("s5-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "势", "什么是单调量？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "不变量：`f(S') = f(S)`（始终相等）",
            "单调量：`f(S') < f(S)`（每步**严格变小**）",
            "若 `f(S)` 是**非负整数**，则最多走 `f(S0)` 步必然停机！",
            "常见势函数：**逆序对数**、总距离和、势能（如平方和）",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 88, 446, 512, 102, tone="sky", radius=12)
        C.add_rich_text_in(g, 108, 454, 472, "例：每次消 1 个逆序对，最多 `n(n-1)/2` 步停机", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_formula(s, "s5-mono-f", r"\Phi(S') < \Phi(S),\quad \Phi(S) = \sum_{i=1}^{n} a_i^2 \ge 0", 98, 480, 492, 64, size=17.0, color=C.PRIMARY_DARK)
    with s.group("s5-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "图", "势能下降楼梯（不可逆）", tone="mint", accent_top="#10B981")
        heights = [190, 146, 108, 68, 34]
        labels = ["S0: 9", "S1: 6", "S2: 4", "S3: 2", "终态: 0"]
        bw, gap = 82, 16
        base_y = 486
        for i, (hh, lbl) in enumerate(zip(heights, labels)):
            bx = 696 + i * (bw + gap)
            tn = "mint" if i == 4 else "sky"
            C.add_card_in(g, bx, base_y - hh, bw, hh, tone=tn, radius=10)
            C.add_rich_text_in(g, bx, base_y - hh + 8, bw, str(lbl.split(": ")[1]), size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx - 6, base_y + 10, bw + 12, lbl.split(": ")[0], size=16.0, color=C.TEXT_SUB, align="center", leading=1.0)
            if i < 4:
                C.add_arrow_in(g, bx + bw + 2, base_y - hh + 24, bx + bw + gap - 2, base_y - heights[i + 1] + 24, color="#10B981", width=2.2)
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "很多看似会无限循环的局部调整（如边交换边去交叉），找准一个严格下降的势函数就能瞬间证明 `AC`！", tone="mint", size=18.5)
    M.save_slide(s, 7, "monovariant")


def slide_06_small_n() -> None:
    s = M.make_slide(10, "03 · 打表与归纳", "小规模探路：相邻差 ≥ 2 的排列怎么造？")
    with s.group("s6-tbl", bounds=Rect(64, 152, 1152, 314)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 314,
            headers=["规模 n", "是否存在解", "典型构造", "规律观察"],
            rows=[
                ["n = 1", "有解", "1", "无相邻对，天然合法"],
                ["n = 2", "无解", "NO SOLUTION", "唯一差值 |1 - 2| = 1 < 2"],
                ["n = 3", "无解", "NO SOLUTION", "2 与 1、3 均相邻，无处安放"],
                ["n = 4", "有解", "2 4 1 3", "接缝 |4 - 1| = 3 ≥ 2！"],
                ["n ≥ 5", "有解", "偶数升序 + 奇数升序", "接缝最大偶数减 1 恒 ≥ 3！"],
            ],
            col_widths=[1.3, 1.5, 2.8, 4.4],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "start"],
            row_tones=["mint", "pink", "pink", "sky", "sky"],
        )
    with s.group("s6-tip", bounds=Rect(64, 486, 1152, 88)) as g:
        C.add_card_in(g, 64, 486, 1152, 88, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 486, 690, "偶先奇后保证 `n = 4`（`2 4 1 3`）也合法，一般 `n ≥ 4` 接缝恒满足：", size=18.0, color=C.TEXT, valign="middle", box_h=88, leading=1.0)
    C.add_formula(s, "s6-seam-f", r"|2\lfloor n/2 \rfloor - 1| \ge 3", 788, 496, 404, 68, size=22.0, color="#6D28D9")
    C.add_callout(s, "s6-call", 64, 596, 1152, 56, "血泪经验：构造题 **先手推 `n = 1, 2, 3, 4`**，90% 的边界坑都藏在接缝处！", tone="amber", size=19.0)
    M.save_slide(s, 10, "small_n")


def slide_07_parity_trace() -> None:
    s = M.make_slide(11, "03 · 母题一图解", "偶先奇后分组法：n = 6 与 n = 7 零翻车演示")
    with s.group("s7-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "偶", "n = 6 构造与核对", tone="sky", accent_top=C.PRIMARY)
        C.add_array_strip_in(g, 88, by + 26, ["2", "4", "6", "1", "3", "5"], indices=["1", "2", "3", "4", "5", "6"], tones=["sky", "sky", "sky", "mint", "mint", "mint"], cell_w=72, cell_h=54, gap=12, center_in=(88, 512), val_size=20.0)
        C.add_bullets_in(g, 88, by + 132, 512, [
            "偶组内部：`2→4`（差 2），`4→6`（差 2）",
            "接缝位置：**`6→1`（差 5 ≥ 2）√**",
            "奇组内部：`1→3`（差 2），`3→5`（差 2）",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 88, 466, 512, 74, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 466, 472, "时间 O(n) · 空间 O(n)（可边算边印 O(1)）", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=74, leading=1.0)
    with s.group("s7-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "奇", "n = 7 构造与核对", tone="violet", accent_top="#8B5CF6")
        C.add_array_strip_in(g, 676, by + 26, ["2", "4", "6", "1", "3", "5", "7"], indices=["1", "2", "3", "4", "5", "6", "7"], tones=["sky", "sky", "sky", "mint", "mint", "mint", "mint"], cell_w=64, cell_h=52, gap=10, center_in=(676, 520), val_size=19.5)
        C.add_bullets_in(g, 680, by + 132, 512, [
            "偶组末尾仍为 `6`，奇组开头仍为 `1`",
            "接缝位置：**`6→1`（差 5 ≥ 2）√**",
            "奇组多一个 `7`，与 `5` 相差 `2` √",
        ], size=18.5, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 680, 466, 512, 74, tone="violet", radius=12)
        C.add_rich_text_in(g, 700, 466, 472, "反例检验：`n = 4` → `2 4 1 3`（接缝 `4→1` 差 `3`）√", size=17.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=74, leading=1.0)
    C.add_callout(s, "s7-call", 64, 598, 1152, 56, "证明三行写完：偶内差 2、奇内差 2、当 `n ≥ 4` 时偶末 ≥ 4 且奇首 = 1，故接缝差 ≥ 3！", tone="sky", size=18.5)
    M.save_slide(s, 11, "parity_trace")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_mindset()
    slide_04_invariants()
    slide_05_monovariant()
    slide_06_small_n()
    slide_07_parity_trace()
    M.add_code_slide(
        12, "03 · 母题一代码 (1/2)", "奇偶分组构造：全局数组与输入框架", "parity_code1",
        M.PARITY_CODE, "parity_perm.cpp", 1, 10, [4, 9, 10],
        "先拦住无解边界", ["教学示例数组开 `10^{5}`（CSES 原题开 `10^{6}`）", "读入 `n` 后立即检查无解边界 `n == 2, 3`", "`n == 1` 会放行并在后段输出 `1`"],
        "为何用 NO SOLUTION？", "本题对应 CSES《Permutations》官方要求：仅 `n = 2, 3` 无解，其余全部构造成功。",
        "写构造题第一步：永远把已知无解分支放在 `main()` 最开头立即返回！", "pink",
    )
    M.add_code_slide(
        13, "03 · 母题一代码 (2/2)", "奇偶分组构造：特判无解与偶先奇后", "parity_code2",
        M.PARITY_CODE, "parity_perm.cpp", 11, 24, [13, 17, 18, 19, 20],
        "核心构造 4 行", ["第 11–14 行：`n == 2 || n == 3` 判无解", "第 17–18 行：按 `i += 2` 填偶数 `2, 4, ...`", "第 19–20 行：按 `i += 2` 填奇数 `1, 3, ...`"],
        "实测验收结果", "`n = 5` → `2 4 1 3 5`（过 `checker` → **`AC`**）√\n`n = 3` → **`NO SOLUTION`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "24 行极简满分！下面进入构造第二大杀器：极端原理。", "mint",
    )
