"""Lecture 48 Part 2 (Pages 12-22): P2657 windy, P4124 phone, extensions, no-minus-1 trick."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_12_p2657_stmt() -> None:
    s = M.make_slide(17, "04 · 母题二：P2657", "洛谷 P2657《windy 数》：相邻数码差 >= 2")
    with s.group("s14-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "**windy 数定义**：不含前导零、且**相邻两位数之差 `>= 2`** 的正整数。",
            "注：所有 1 位正整数（`1..9`）均视为 windy 数。",
            "给定 `[a, b]`（`1 <= a <= b <= 2 × 10^{9}`），求区间内 windy 数个数。",
        ], size=18.2, space_after=16)
        C.add_card_in(g, 88, 434, 532, 118, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 452, 488, "**小样例快速判断**\n合法：`7`、`13`、`25`、`408`、`975`；\n非法：`10`（`|1-0|=1`）、`12`（差 1）、`33`（差 0）！", size=17.0, color=C.TEXT, leading=1.42)

    with s.group("s14-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "关键设计：只需记住上一位 `pre`！", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 694, 224, 496, [
            "马尔可夫性：第 `pos` 位能否合法，**只依赖前一位 `pre`**！",
            "状态 `dfs(pos, pre, lim, lead)`。",
            "转移过滤：`if (!lead && abs(d - pre) < 2) continue;`",
            "终点 `pos == 0` 返回 **`lead ? 0 : 1`**（排除全 `0`）。",
        ], size=17.8, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_card_in(g, 694, 448, 496, 104, tone="sky", radius=12)
        C.add_rich_text_in(g, 716, 466, 452, "**本次 `dp[15][15]` 全局只清零 1 次！**\n因为“相邻差 >= 2”是不依赖 `R` 的永恒规则，\n`solve(R)` 与 `solve(L - 1)` 完美共享同一张表！", size=16.6, color=C.TEXT, leading=1.36)
    C.add_callout(s, "s14-call", 64, 594, 1152, 58, "验证 `2 × 10^{9}`：状态仅 `10 × 10 = 100` 个，总运行时间 `< 1 ms`！", tone="mint", size=18.5)
    M.save_slide(s, 17, "p2657_stmt")


def _slide_13_p2657_lead() -> None:
    s = M.make_slide(18, "04 · 母题二：P2657", "对比图示：有 `!lead` vs 漏写 `!lead` 的灾难差异")
    with s.group("s15-ok", bounds=Rect(64, 152, 560, 424)) as g:
        M.card_with_badge(g, 64, 152, 560, 424, "1", "正确写法：if (!lead && abs(d-pre)<2)", tone="mint", accent_top=C.TONES["mint"]["strong"], title_size=19.5)
        C.add_rich_text_in(g, 90, 232, 508, "以 `[0, 100]` 中的 **2 位数 `013`（实际 13）** 与 **1 位数 `001`（实际 1）** 为例：", size=16.5, color=C.TEXT_SUB, leading=1.3)
        C.add_array_strip_in(g, 114, 294, ["d=0", "d=1", "d=3"], cell_w=132, cell_h=54, gap=24, tones=["amber", "mint", "mint"], val_size=18.0)
        C.add_rich_text_in(g, 90, 368, 508, "百位 `d=0`：`lead=1` → 保持 `nlead=1`\n十位 `d=1`：**因为 `lead=1`，跳过 `|1-0|<2` 检查！**\n个位 `d=3`：`lead=0`，检验 `|3-1|=2 >= 2` 通过！", size=16.8, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 90, 488, 508, 64, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 488, 468, "1..9 与所有 `13..19` 全部正确统计！", size=17.5, bold=True, color=C.TONES["mint"]["text"], align="center", valign="middle", box_h=64, leading=1.0)

    with s.group("s15-bad", bounds=Rect(656, 152, 560, 424)) as g:
        M.card_with_badge(g, 656, 152, 560, 424, "2", "错误写法：漏判 !lead（当成 013）", tone="pink", accent_top=C.TONES["pink"]["strong"], title_size=19.5)
        C.add_rich_text_in(g, 682, 232, 508, "如果漏了 `!lead`，前导零 `0` 会被误认为真实百位数 `0`：", size=16.5, color=C.TEXT_SUB, leading=1.3)
        C.add_array_strip_in(g, 706, 294, ["d=0", "d=1 (×)", "—"], cell_w=132, cell_h=54, gap=24, tones=["slate", "pink", "slate"], val_size=18.0)
        C.add_rich_text_in(g, 682, 368, 508, "百位 `d=0`：令 `pre = 0`\n十位 `d=1`：**错误检验 `|1-0| = 1 < 2` 被直接拦杀！**\n整批 **`1` 和 `13..19`（甚至 `0..09`）全部蒸发！**", size=16.8, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 682, 488, 508, 64, tone="pink", radius=12)
        C.add_rich_text_in(g, 702, 488, 468, "不仅丢掉 `1`，所有以 `1` 开头的短数全 WA！", size=17.5, bold=True, color=C.TONES["pink"]["text"], align="center", valign="middle", box_h=64, leading=1.0)
    C.add_callout(s, "s15-call", 64, 594, 1152, 58, "只要题目涉及**“相邻位关系”**或**“不能有连续某模式”**，第一时间检查前导零会不会伪装成首位 `0`！", tone="pink", size=18.0)
    M.save_slide(s, 18, "p2657_lead")


def _slide_14_p2657_verify() -> None:
    s = M.make_slide(19, "04 · 母题二：P2657", "手算验证区间 [25, 50]：逐十位统计核对 = 20")
    with s.group("s16-tbl", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 174, 1100, "把 `[25, 50]` 按十位拆成 4 组，肉眼即可逐一验证：", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_table_in(
            g, 90, 214, 1100, 180,
            headers=["十位区间", "合法 windy 数列表", "被剔除的非法数", "个数"],
            rows=[
                ["25..29", "25, 26, 27, 28, 29", "（无）", "5"],
                ["30..39", "30, 31, 35, 36, 37, 38, 39", "32, 33, 34", "7"],
                ["40..49", "40, 41, 42, 46, 47, 48, 49", "43, 44, 45", "7"],
                ["50..50", "50", "（无）", "1"],
            ],
            col_widths=[160, 490, 300, 150],
            header_size=17.0, cell_size=16.5,
            aligns=["center", "left", "center", "center"],
            row_tones=["white", "sky", "sky", "mint"],
        )
    with s.group("s16-sum", bounds=Rect(64, 434, 1152, 142)) as g:
        C.add_card_in(g, 64, 434, 1152, 142, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 458, 1096, "**合计验证：`5 + 7 + 7 + 1 = 20`** —— 与我们的 C++17 程序及 Python 暴力完全一致！", size=21.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 504, 1096, "额外实测：`[1, 10]` → **`9`**（1..9 全合法，10 差 1 非法）；`[1, 2000000000]` → **`127322182`**。", size=18.0, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s16-call", 64, 594, 1152, 58, "考场习惯：数位 DP 提交前，一定写一个 5 行暴力 `for (x = L; x <= R; x++)` 对拍小区间！", tone="sky", size=18.5)
    M.save_slide(s, 19, "p2657_verify")


def _slide_15_p2657_code1() -> None:
    M.add_code_slide(
        20, "04 · 母题二：P2657", "P2657 完整代码：核心记忆化 dfs（续 1/2）", "p2657_code1_p1",
        M.P2657_CODE, "p2657.cpp", 1, 12, [8, 9],
        "核心要点",
        [
            "`pos == 0` 返回 `lead ? 0 : 1`，排除全 0 情况。",
            "`if (!lead && abs(d - pre) < 2) continue;` 核心约束。",
            "`dp[pos][pre]` 在 `!lim && !lead` 时读写。",
        ],
        "为什么 pre 初值传 0 安全？",
        "因为进入最高位时 `lead = 1`，\n`!lead` 为假，**根本不会读取 `pre`**！\n待首个非零位填入后，`pre` 已被覆盖。",
        "如果为了极端安心，也可把 `pre` 初值传 `-2` 或 `10`（记得 `dp` 第二维开够）。",
        "sky",
    )
    M.add_code_slide(
        21, "04 · 母题二：P2657", "P2657 完整代码：核心记忆化 dfs（续 2/2）", "p2657_code1_p2",
        M.P2657_CODE, "p2657.cpp", 13, 23, [16, 17, 18, 21],
        "核心要点",
        [
            "`pos == 0` 返回 `lead ? 0 : 1`，排除全 0 情况。",
            "`if (!lead && abs(d - pre) < 2) continue;` 核心约束。",
            "`dp[pos][pre]` 在 `!lim && !lead` 时读写。",
        ],
        "为什么 pre 初值传 0 安全？",
        "因为进入最高位时 `lead = 1`，\n`!lead` 为假，**根本不会读取 `pre`**！\n待首个非零位填入后，`pre` 已被覆盖。",
        "如果为了极端安心，也可把 `pre` 初值传 `-2` 或 `10`（记得 `dp` 第二维开够）。",
        "sky",
    )


def _slide_16_p2657_code2() -> None:
    M.add_code_slide(
        22, "04 · 母题二：P2657", "P2657 完整代码：单次清空 dp 与主函数（续 1/2）", "p2657_code2_p1",
        M.P2657_CODE, "p2657.cpp", 25, 36, [27, 28, 35],
        "核心要点",
        [
            "`memset(dp, -1, sizeof(dp));` **放 `main()` 首行一次！**",
            "`solve(x)` 内部无清零，多组询问直接秒答。",
            "`l, r` 开 `ll`（其实 `2 × 10^{9}` 在 `int` 边缘，用 `ll` 更稳）。",
        ],
        "测试验收结果",
        "`[1, 10]` → `9`；\n`[25, 50]` → `20`；\n`[1, 2000000000]` → `127322182`。",
        "全段 44 行极简模板，也是学习数位 DP 最推荐背诵的黄金母本！",
        "mint",
    )
    M.add_code_slide(
        23, "04 · 母题二：P2657", "P2657 完整代码：单次清空 dp 与主函数（续 2/2）", "p2657_code2_p2",
        M.P2657_CODE, "p2657.cpp", 37, 44, [39, 42],
        "核心要点",
        [
            "`memset(dp, -1, sizeof(dp));` **放 `main()` 首行一次！**",
            "`solve(x)` 内部无清零，多组询问直接秒答。",
            "`l, r` 开 `ll`（其实 `2 × 10^{9}` 在 `int` 边缘，用 `ll` 更稳）。",
        ],
        "测试验收结果",
        "`[1, 10]` → `9`；\n`[25, 50]` → `20`；\n`[1, 2000000000]` → `127322182`。",
        "全段 44 行极简模板，也是学习数位 DP 最推荐背诵的黄金母本！",
        "mint",
    )


def _slide_17_p4124_stmt() -> None:
    s = M.make_slide(24, "05 · 母题三：P4124", "洛谷 P4124《手机号码》：多维约束与剪枝")
    with s.group("s21-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "区间 `[L, R]` 保证是 **11 位手机号码**（`10^{10} <= L <= R < 10^{11}`）。",
            "**条件 1**：号码中至少有 **3 个相邻且相同**的数字（如 `...777...`）。",
            "**条件 2**：**不能同时出现 `4` 和 `8`**（单出现 4 或 8 均可）。",
            "求 `[L, R]` 内合法号码总数。",
        ], size=17.8, space_after=14)
        C.add_card_in(g, 88, 464, 532, 88, tone="pink", radius=12)
        C.add_rich_text_in(g, 110, 480, 488, "**边界大坑：`L = 10^{10}` 时 `L - 1 = 9999999999` 只有 10 位！**\n必须在 `solve(x)` 开头特判：`if (x < 10000000000LL) return 0;`！", size=16.2, bold=True, color=C.TONES["pink"]["text"], leading=1.35)

    with s.group("s21-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "好消息：固定 11 位，不需要 `lead`！", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 694, 224, 496, [
            "最高位（`pos == 11`）直接枚举 **`low = 1..up`**！",
            "其他位（`pos < 11`）正常枚举 **`low = 0..up`**。",
            "全程无前导零，**记忆化条件简化为 `if (!lim)`**！",
            "早剪枝：**`if (h4 && h8) return 0;`**（放首行）。",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_card_in(g, 694, 448, 496, 104, tone="mint", radius=12)
        C.add_rich_text_in(g, 716, 466, 452, "**状态数估算**：`15 × 11 × 11 × 2 × 2 × 2 = 14,520`\n内存仅 **`116 KB`**，运行时间 **`< 1 ms`**！", size=16.8, bold=True, color=C.TONES["mint"]["text"], leading=1.36)
    C.add_callout(s, "s21-call", 64, 594, 1152, 58, "只要题目规定“**恰好 k 位、无前导零**”，最高位下界设为 `1` 即可彻底省掉 `lead` 参数！", tone="sky", size=18.5)
    M.save_slide(s, 24, "p4124_stmt")


def _slide_18_p4124_state() -> None:
    s = M.make_slide(25, "05 · 母题三：P4124", "6 维状态设计详解：用 p1, p2 优雅捕获三连")
    rows = [
        ("pos", "1..11", "剩余待填位数（从 11 递减到 0）。", "sky"),
        ("p1, p2", "0..10", "倒数第 2 位 `p1` 与上一位 `p2`；初值设为哨兵 **`10`**（绝不等于 `0..9`）。", "violet"),
        ("tri", "0 / 1", "是否已经出现三连：`ntri = tri || (d == p1 && d == p2)`。", "mint"),
        ("h4, h8", "0 / 1", "是否已出现过 `4` / `8`；一旦 **`h4 && h8`** 立刻剪枝返回 `0`。", "pink"),
        ("lim", "0 / 1", "是否贴合上界；**不存入 `dp`**，仅作记忆化开关 `if (!lim)`。", "amber"),
    ]
    for i, (nm, rng, desc, tn) in enumerate(rows):
        y = 152.0 + i * 86.0
        with s.group(f"s22-r{i}", bounds=Rect(64, y, 1152, 74)) as g:
            C.add_card_in(g, 64, y, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            M.pill_tag(g, 146, y + 37, 116, 40, nm, tone=tn, size=17.5)
            M.pill_tag(g, 266, y + 37, 96, 36, rng, tone="slate", size=15.5)
            C.add_rich_text_in(g, 336, y, 854, desc, size=17.2, color=C.TEXT, valign="middle", box_h=74, leading=1.0)
    C.add_callout(s, "s22-call", 64, 594, 1152, 58, "哨兵巧思：把 `p1, p2` 初始化为 `10` 而非 `0`——否则前两位若为 `00` 会误判为三连！", tone="amber", size=18.0)
    M.save_slide(s, 25, "p4124_state")


def _slide_19_p4124_code1() -> None:
    M.add_code_slide(
        26, "05 · 母题三：P4124", "P4124 完整代码：6 维 dfs 与提前剪枝（续 1/2）", "p4124_code1_p1",
        M.P4124_CODE, "p4124.cpp", 1, 14, [9, 10],
        "核心要点",
        [
            "第 1 行先判 `if (h4 && h8) return 0;`，比在终点判快一倍！",
            "`low = (pos == 11 ? 1 : 0)` 保证 11 位首位非零。",
            "滚动更新前两位：下一层传 `(p2, d)`。",
        ],
        "一个小细节检查",
        "写 `dp` 前算一算总大小：\n`15×11×11×2×2×2 = 14,520` 个 `ll`，\n仅 **`116 KB`**，完全不爆内存！",
        "提醒：`ntri` 只要出现一次就永久为 `1`，不会因为后续不同数字被覆盖。",
        "sky",
    )
    M.add_code_slide(
        27, "05 · 母题三：P4124", "P4124 完整代码：6 维 dfs 与提前剪枝（续 2/2）", "p4124_code1_p2",
        M.P4124_CODE, "p4124.cpp", 15, 28, [16, 20, 21, 25],
        "核心要点",
        [
            "第 1 行先判 `if (h4 && h8) return 0;`，比在终点判快一倍！",
            "`low = (pos == 11 ? 1 : 0)` 保证 11 位首位非零。",
            "滚动更新前两位：下一层传 `(p2, d)`。",
        ],
        "一个小细节检查",
        "写 `dp` 前算一算总大小：\n`15×11×11×2×2×2 = 14,520` 个 `ll`，\n仅 **`116 KB`**，完全不爆内存！",
        "提醒：`ntri` 只要出现一次就永久为 `1`，不会因为后续不同数字被覆盖。",
        "sky",
    )


def _slide_20_p4124_code2() -> None:
    M.add_code_slide(
        28, "05 · 母题三：P4124", "P4124 完整代码：solve 边界与主函数（续 1/2）", "p4124_code2_p1",
        M.P4124_CODE, "p4124.cpp", 29, 39, [31, 32, 38],
        "核心要点",
        [
            "`if (x < 10000000000LL) return 0;` 拦截 `L = 10^{10}` 减 1 后的 10 位数！",
            "长整型字面量加 `LL` 后缀，避免 32 位截断。",
            "同样 `memset(dp, -1)` 只需在 `main` 中执行一次。",
        ],
        "测试验收结果",
        "`[10^{10}, 10^{10}+999]` → `946`；\n`[12121284000, 12121285556]` → **`10`**\n（与 Python 对拍 100% 吻合！）；\n`[10^{10}, 10^{11}-1]` → `4532148848`。",
        "注意全区间合法数高达 `4.5 × 10^{9}`，必须用 `long long` 储存答案！",
        "mint",
    )
    M.add_code_slide(
        29, "05 · 母题三：P4124", "P4124 完整代码：solve 边界与主函数（续 2/2）", "p4124_code2_p2",
        M.P4124_CODE, "p4124.cpp", 40, 47, [42, 45],
        "核心要点",
        [
            "`if (x < 10000000000LL) return 0;` 拦截 `L = 10^{10}` 减 1 后的 10 位数！",
            "长整型字面量加 `LL` 后缀，避免 32 位截断。",
            "同样 `memset(dp, -1)` 只需在 `main` 中执行一次。",
        ],
        "测试验收结果",
        "`[10^{10}, 10^{10}+999]` → `946`；\n`[12121284000, 12121285556]` → **`10`**\n（与 Python 对拍 100% 吻合！）；\n`[10^{10}, 10^{11}-1]` → `4532148848`。",
        "注意全区间合法数高达 `4.5 × 10^{9}`，必须用 `long long` 储存答案！",
        "mint",
    )


def _slide_21_extensions() -> None:
    s = M.make_slide(30, "06 · 进阶变形", "数位 DP 四大进阶变形：换个壳子仍是同一套！")
    cards = [
        ("1", "二进制 / k 进制数位 DP", "sky", "只需把 `x % 10, x /= 10, up = 9` 改成 **`x % k, x /= k, up = k - 1`**。\n如“二进制中 1 的个数 >= 0 的个数”，模板原封不动！"),
        ("2", "整除 / 数位和取模", "mint", "要求“能被自己的**数位和 `S`** 整除”？\n外层枚举目标数位和 `S = 1..162`，状态记录 `(pos, curSum, curVal % S)`！"),
        ("3", "数位 DP + 期望 / 平方和", "violet", "不止统计**个数 `cnt`**，还可以返回一个结构体 `{cnt, sum, sumSq}`：\n用二项式展开把高一位 `d · 10^{pos-1}` 合并进子树！"),
        ("4", "数位 DP + AC 自动机", "amber", "要求“不含任何给定的禁止数字串集合”？\n把 `state` 换成 **AC 自动机结点编号 `u`**（详见第 59 讲）！"),
    ]
    cw, ch, gx, gy = 564.0, 196.0, 24.0, 24.0
    for idx, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s27-c{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 6, cw - 44, body, size=16.8, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s27-call", 64, 594, 1152, 58, "核心思想：**能影响未来合法性的最小信息量就是 `state`**——学会压缩状态，就学会了高阶数位 DP。", tone="violet", size=18.0)
    M.save_slide(s, 30, "extensions")


def _slide_22_no_minus1() -> None:
    s = M.make_slide(31, "06 · 进阶变形", "赛场妙招：超大数字符串免减 1 差分公式")
    with s.group("s28-top", bounds=Rect(64, 152, 1152, 180)) as g:
        C.add_card_in(g, 64, 152, 1152, 180, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "当 `L, R` 是长达 `1000` 位的字符串时，写高精度 `L - 1` 容易出借位 Bug！", size=20.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        M.pill_tag(g, 640, 258, 660, 56, "ans(L, R) = solve(R) - solve(L) + check(L)", tone="mint", size=22.0)

    with s.group("s28-bot", bounds=Rect(64, 356, 1152, 220)) as g:
        C.add_card_in(g, 64, 356, 560, 220, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 378, 510, "妙招 1：零借位、零负数风险", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 90, 418, 510, [
            "直接按字符转数字读入 `dig[]`（无需高精度减法）。",
            "`check(L)` 只需线性扫一遍判断 `L` 本身是否合法（返回 `0` 或 `1`）。",
            "**顺便完美避开 `L = 0` 时变成 `-1` 的尴尬！**",
        ], size=17.0, space_after=10)

        C.add_card_in(g, 656, 356, 560, 220, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 378, 510, "妙招 2：有取模时别忘加 Mod！", size=19.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 422, 510, "如果答案对 `10^{9} + 7` 取模：\n`ans = (solve(R) - solve(L) + check(L) + Mod) % Mod;`\n\n因为 `solve(R) % Mod` 可能小于 `solve(L) % Mod`，**漏 `+ Mod` 会输出负数 WA！**", size=16.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s28-call", 64, 594, 1152, 58, "自从学会 **`solve(R) - solve(L) + check(L)`**，大整数数位 DP 的边界 bug 直接归零！", tone="mint", size=18.5)
    M.save_slide(s, 31, "no_minus1")


def build_part2() -> None:
    _slide_12_p2657_stmt()
    _slide_13_p2657_lead()
    _slide_14_p2657_verify()
    _slide_15_p2657_code1()
    _slide_16_p2657_code2()
    _slide_17_p4124_stmt()
    _slide_18_p4124_state()
    _slide_19_p4124_code1()
    _slide_20_p4124_code2()
    _slide_21_extensions()
    _slide_22_no_minus1()
