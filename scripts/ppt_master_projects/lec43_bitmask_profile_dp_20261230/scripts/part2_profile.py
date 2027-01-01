"""Part 2 (Slides 10–23): P2704 Artillery & Broken-Profile DP (POJ 2411)."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_10_p2704_stmt() -> None:
    s = M.make_slide(12, "04 · 母题二 P2704", "洛谷 P2704《炮兵阵地》：两行冲突与状态瘦身")
    with s.group("s10-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="violet", accent_top="#8B5CF6")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "`N × M` 网格（`N ≤ 100`，`M ≤ 10`）",
            "`P` 平原可放炮，`H` 山地禁放炮",
            "炮台十字攻击范围左右各 **2 格**、上下各 **2 格**",
            "求互不攻击前提下**最多能放置多少门炮兵**",
        ], size=18.5, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "官方样例：`5 4`（含 `P/H` 地图）\n答案：**`6`** 门炮兵 √", size=18.0, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.42)
    with s.group("s10-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "维", "三维滚动 DP 状态设计", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 680, by + 12, 512, [
            "因为影响距离 **2 行**，必须同时记**第 `i` 与 `i - 1` 行**！",
            "`dp[i][a][b]` = 前 `i` 行、当前行状态 `a`、上一行状态 `b` 的最大炮数",
            "转移枚举第 `i - 2` 行状态 `c`：",
            "要求 **`(a & b) == 0`、`(a & c) == 0`、`(b & c) == 0`**",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 680, 452, 512, 92, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, 452, 472, "滚动压缩：`dp[2][65][65]` 仅占 **33 KB**！\n（相比朴素 `dp[100][1024][1024]` 节省 **12000×**！）", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s10-call", 64, 598, 1152, 56, "这就是状态过滤的威力：`m = 10` 时合法单行最多只有 **`60` 个**，直接把不可能的三维数组变成 33 KB！", tone="violet", size=18.5)
    M.save_slide(s, 12, "p2704_stmt")


def slide_15_p2704_mem() -> None:
    s = M.make_slide(17, "04 · 复杂度核对", "P2704 滚动数组与 __builtin_popcount 细节")
    with s.group("s15-cols", bounds=Rect(64, 152, 1152, 314)) as g:
        C.add_card_in(g, 64, 152, 560, 314, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 240, 32, "为什么每轮必须 memset？", tone="mint", size=16.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "`dp[cur]` 在滚动复用 **`i - 2` 行**的旧值！",
            "如果遇到地形不匹配 `continue`，旧值会残留污染！",
            "每进入新一行必须立即 **`memset(dp[cur], 0, ...)`**",
            "仅 33 KB，清空 100 次耗时不足 0.1 ms！",
        ], size=18.0, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 656, 152, 560, 314, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 680, 174, 248, 32, "GCC 内置 popcount 神器", tone="violet", size=16.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "`__builtin_popcount(s)` 硬件指令级统计 `1` 的个数",
            "预存入 `num[cnt]` 数组，DP 循环零开销查表",
            "注意：`long long` 版本是 `__builtin_popcountll(s)`",
            "最坏 `100 × 60^{3}` 约 `2.16 × 10^{7}`，加 `continue` 后远小于此！",
        ], size=18.0, bullet_color="#8B5CF6", space_after=14)
    with s.group("s15-bot", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "优化小彩蛋：若提前验证 `st[b]` 是否满足 `g[i-1]`、`st[c]` 是否满足 `g[i-2]`，还能再快 **5 倍**！", size=18.5, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s15-call", 64, 598, 1152, 56, "注意细节：因为 `i = 1` 时 `dp[pre]` 全为 `0`，所以第 1、2 行的地形与冲突也能**无需特判**自然兼容！", tone="amber", size=18.5)
    M.save_slide(s, 17, "p2704_mem")


def slide_16_why_profile() -> None:
    s = M.make_slide(19, "05 · 轮廓线 DP 登场", "为什么骨牌铺砖要从「逐行」改成「逐格」？")
    with s.group("s16-cols", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_card_in(g, 64, 152, 560, 316, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 174, 240, 32, "传统逐行转移（太慢）", tone="pink", size=16.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "一次决定整行 `m` 个格子的所有摆法",
            "需要枚举 `prev`（`2^{m}`）× `cur`（`2^{m}`）",
            "总复杂度：**`O(n × 4^{m})`**",
            "当 `m = 11` 时 `4^{11}` 约 `4.2 × 10^{6}` / 行 → 极慢！",
        ], size=18.5, bullet_color="#E86CA0", space_after=14)
        C.add_card_in(g, 656, 152, 560, 316, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 248, 32, "轮廓线逐格推进（飞快！）", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "按从上到下、从左到右**一格一格推进** `(i, j)`",
            "决策只依赖**正上方**与**正左方**两个紧邻位！",
            "状态仍仅 **`2^{m}`**，但每格只需 **`O(1)` 次转移**",
            "总复杂度：**`O(n × m × 2^{m})`**（`m = 11` 快 **180 倍**！）",
        ], size=18.5, bullet_color="#10B981", space_after=14)
    with s.group("s16-bot", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 488, 560, "逐行改逐格：每次只看正上与正左 2 格！", size=19.0, bold=True, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_formula(s, "s16-cmp-f", r"O(n \cdot 4^m) \longrightarrow O(n \cdot m \cdot 2^m)", 664, 498, 524, 66, size=20.5, color="#6D28D9")
    C.add_callout(s, "s16-call", 64, 598, 1152, 56, "口诀：**「逐行 `4^{m}` 改逐格 `m × 2^{m}`，只要多滚动一维，指数底数瞬间减半！」**", tone="mint", size=19.0)
    M.save_slide(s, 19, "why_profile")


def slide_17_profile_visual() -> None:
    s = M.make_slide(20, "05 · 几何直觉", "轮廓线二进制掩码 s：每一位到底代表哪一格？")
    with s.group("s17-diag", bounds=Rect(64, 152, 580, 422)) as g:
        C.add_card_in(g, 64, 152, 580, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 174, 304, 30, "当前正准备决策格子 (i, j) = (1, 2)", tone="sky", size=16.0)
        gx, gy, cs = 128, 228, 84
        labels = [
            ["已决策", "已决策", "bit 2(上)", "bit 3", "bit 4"],
            ["bit 0", "bit 1(左)", "(i, j)", "未到", "未到"],
        ]
        tones = [
            ["slate", "slate", "sky", "violet", "violet"],
            ["amber", "pink", "mint", "white", "white"],
        ]
        for r in range(2):
            for c in range(5):
                C.add_card_in(g, gx + c * (cs + 6), gy + r * (cs + 6), cs, cs, tone=tones[r][c], radius=10)
                C.add_rich_text_in(g, gx + c * (cs + 6), gy + r * (cs + 6), cs, labels[r][c], size=16.0, bold=True, color=C.TONES[tones[r][c]]["text"], align="center", valign="middle", box_h=cs, leading=1.0)
        # Broken profile line separating already-decided prefix from frontier
        g.path(f"M {gx},{gy + 2 * (cs + 6) - 3} L {gx + 2 * (cs + 6) - 3},{gy + 2 * (cs + 6) - 3} L {gx + 2 * (cs + 6) - 3},{gy + (cs + 6) - 3} L {gx + 5 * (cs + 6) - 6},{gy + (cs + 6) - 3}", fill="none", stroke="#E86CA0", stroke_width=4.0)
        C.add_rich_text_in(g, 88, 434, 532, "第 `j` 位 = **正上方 `(i-1, j)`** 是否已被覆盖（`1` = 已填，`0` = 空）\n第 `j-1` 位 = **正左方 `(i, j-1)`** 是否已被覆盖！\n其它 `m - 2` 位原封不动抄到下一个状态！", size=17.0, color=C.TEXT, leading=1.42)
    with s.group("s17-r", bounds=Rect(664, 152, 552, 422)) as g:
        by = M.card_with_badge(g, 664, 152, 552, 422, "妙", "为什么初始和终态都是 full - 1？", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 688, by + 14, 504, [
            "开局第 `0` 行上面「假想一整行全部填满」，所以 **`dp[0][full - 1] = 1`**（绝不允许向上凸出！）",
            "每走过一行末尾，最后一列右边界**自然对齐**，无需额外操作",
            "走完所有 `n × m` 格后，要求最后一行**全部填满无漏洞** → 读取 **`dp[cur][full - 1]`**！",
        ], size=18.0, bullet_color="#10B981", space_after=16)
    C.add_callout(s, "s17-call", 64, 598, 1152, 56, "极简美学：整个棋盘的边界封口竟然只需要**开局与结尾都用 `full - 1`** 一行搞定！", tone="mint", size=18.5)
    M.save_slide(s, 20, "profile_visual")


def slide_18_transitions() -> None:
    s = M.make_slide(25, "05 · 三种转移", "站在 (i, j) 面前，只有 3 种合法骨牌放法！")
    with s.group("s18-cards", bounds=Rect(64, 152, 1152, 316)) as g:
        specs = [
            ("情况 1 · 竖放填坑", "pink", "正上方 bit j == 0", "s | (1 << j)", "上方 `(i-1, j)` 还是空的！唯一合法动作就是**竖放骨牌**把上方填满，顺带填上 `(i, j)` → bit `j` 变 `1`！"),
            ("情况 2 · 留空等待", "sky", "正上方 bit j == 1", "s ^ (1 << j)", "上方已填好！可选择**不放 `(i, j)`**（留给下面竖着补）→ 位 `j` 变 **`0`**！"),
            ("情况 3 · 横放骨牌", "mint", "上满(1) 且 左空(0)", "s | (1 << (j-1))", "上方已填好，且**左邻 `(i, j-1)` 是空的**（需 `j > 0`）！横放覆盖它俩 → 左位变 `1`、位 `j` 保持 `1`！"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, cond, nxt, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 316, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 20, 176, 224, 30, tt, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, 222, cw - 40, f"条件：{cond}", size=17.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_card_in(g, x + 20, 258, cw - 40, 54, tone=tn, radius=10)
            C.add_rich_text_in(g, x + 20, 326, cw - 40, desc, size=17.0, color=C.TEXT, leading=1.38)
    for i, (tn, tex) in enumerate([
        ("pink", r"s' = s \mid 2^j"),
        ("sky", r"s' = s \oplus 2^j"),
        ("mint", r"s' = s \mid 2^{j-1}"),
    ]):
        x = 64 + i * (cw + 18)
        C.add_formula(s, f"s18-tr-{i}", tex, x + 24, 260, cw - 48, 50, size=20.0, color=C.TONES[tn]["text"])
    with s.group("s18-tip", bounds=Rect(64, 490, 1152, 84)) as g:
        C.add_card_in(g, 64, 490, 1152, 84, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_rich_text_in(g, 90, 490, 1100, "注意：**三种放法彼此完全互斥且不漏任何合法覆盖**，所以可以直接累加 `+= v`，最后答案**绝不会重复计数**！", size=18.5, color=C.TEXT, valign="middle", box_h=84, leading=1.0)
    C.add_callout(s, "s18-call", 64, 598, 1152, 56, "顺手核对：第 3 种横放时 **`bit j` 本来就是 `1`**，所以 `s | (1 << (j - 1))` 自动把两位全置为 `1`！", tone="mint", size=18.5)
    M.save_slide(s, 25, "transitions")


def slide_19_poj2411_stmt() -> None:
    s = M.make_slide(26, "05 · 母题三 POJ 2411", "Mondriaan's Dream：1×2 骨牌铺满 n×m 棋盘")
    with s.group("s19-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "多组输入 `n, m`（`1 ≤ n, m ≤ 11`），以 `0 0` 结束",
            "用 `1 × 2` 骨牌（可横可竖）不重叠铺满整个 `n × m` 棋盘",
            "求**合法铺法总数**（务必开 **`long long`**！）",
            "剪枝：若 `n × m` 为**奇数**，直接输出 `0`！",
        ], size=18.5, bullet_color="#10B981", space_after=15)
        C.add_card_in(g, 88, 446, 512, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 446, 472, "时间复杂度：`O(n × m × 2^{m})`\n空间（滚动）：`dp[2][2048]` 仅 **32 KB**", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s19-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "√", "官方样例实测对照", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 680, by + 16, 512, 232,
            headers=["输入 (n, m)", "面积奇偶", "合法方案数", "备注"],
            rows=[
                ["(2, 4)", "偶数 8", "**5**", "斐波那契 F5"],
                ["(2, 3)", "偶数 6", "**3**", "斐波那契 F4"],
                ["(4, 11)", "偶数 44", "**51205**", "官样核对基准"],
                ["(1, 3)", "奇数 3", "**0**", "直接剪枝返回"],
            ],
            col_widths=[1.8, 1.8, 1.8, 2.0],
            header_size=17.5,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "sky", "violet", "pink"],
        )
        C.add_rich_text_in(g, 680, 466, 512, "提示：若 `n < m`，可顺手 `swap(n, m)` 让较小边做位宽 `m`，再提速数倍！", size=17.5, color=C.PRIMARY_DARK, bold=True, align="center", leading=1.35)
    C.add_callout(s, "s19-call", 64, 598, 1152, 56, "`8 × 11` 已达 `8.94 × 10^{9}`，`10 × 11` 更达 **`3.85 × 10^{12}`**，用 `int` 必爆 WA！", tone="pink", size=18.5)
    M.save_slide(s, 26, "poj2411_stmt")


def build_part2() -> None:
    slide_10_p2704_stmt()
    M.add_code_slide(
        13, "04 · 母题二代码 (1/4)", "P2704 源码：地图读入与二维滚动声明", "p2704_code1",
        M.P2704_CODE, "p2704_artillery.cpp", 1, 14, [4, 5, 11],
        "数组精巧尺寸", ["`st[65]`：10 列合法状态最多 60", "`num[65]`：预存每个状态炮兵数", "`dp[2][65][65]`：仅占 33 KB"],
        "为何用 string 读地图？", "本题每行是紧挨的 `P/H` 字符串，用 `string s` 比 `char` 跳过换行更安全！",
        "写 `st[65]` 前务必确认 `m ≤ 10` 时合法状态确实只有 `60` 个。", "violet",
    )
    M.add_code_slide(
        14, "04 · 母题二代码 (2/4)", "P2704 源码：两格间距预处理与 popcount", "p2704_code2",
        M.P2704_CODE, "p2704_artillery.cpp", 15, 27, [17, 22, 24, 25],
        "两格不冲突检查", ["第 17 行：`P` 记为 `1`，`H` 记为 `0`", "第 22 行：同时判 `<< 1` 与 `<< 2`", "第 25 行：`__builtin_popcount(s)`"],
        "为什么不用查右移？", "`(s & (s << 1))` 与 `(s & (s >> 1))` 完全对称，只需检查一个方向！",
        "多一行地形编码，后面所有合法判断都只需一条 `&`！", "sky",
    )
    M.add_code_slide(
        15, "04 · 母题二代码 (3/4)", "P2704 源码：滚动清空与前两层枚举", "p2704_code3",
        M.P2704_CODE, "p2704_artillery.cpp", 28, 40, [30, 31, 34, 38],
        "滚动数组黄金写法", ["第 30 行：`cur = i & 1, pre = cur ^ 1`", "第 31 行：**每行必 `memset(dp[cur], 0)`**", "第 38 行：`st[a] & st[b]` 防相邻行冲突"],
        "为什么第 1 行不会出问题？", "`dp[pre]` 全局默认全 `0`，第 1 行只能从 `0` 转移上来并加上 `num[a]`。",
        "写滚动数组永远盯紧这两行：`cur/pre` 交替 + `memset(dp[cur], 0)`！", "amber",
    )
    M.add_code_slide(
        16, "04 · 母题二代码 (4/4)", "P2704 源码：三行互斥转移与实测验收", "p2704_code4",
        M.P2704_CODE, "p2704_artillery.cpp", 41, 54, [43, 45, 47, 48],
        "三行两两不相交", ["第 43 行：`a` 与 `c`、`b` 与 `c` 均互斥", "第 47 行：`best + num[a]` 更新状态", "第 48 行：随时维护全局最大 `ans`"],
        "实测验收结果", "官方样例 `5 4`（含 `P/H` 地图）→ **`6`** √\n`-Wall -Wextra -Werror` 零警告！",
        "54 行优雅通关经典提高/省选状压 P2704！下面进入轮廓线 DP。", "mint",
    )
    slide_15_p2704_mem()
    slide_16_why_profile()
    slide_17_profile_visual()
    slide_18_transitions()
    slide_19_poj2411_stmt()
    M.add_code_slide(
        27, "05 · 轮廓线代码 (1/4)", "POJ 2411 源码：多测框架与奇数剪枝", "poj2411_code1",
        M.POJ2411_CODE, "poj2411_profile.cpp", 1, 16, [4, 10, 12],
        "防爆与多测", ["第 4 行：`ll dp[2][2048]`（`2^{11}=2048`）", "第 10 行：读到 `0 0` 结束", "第 12 行：奇数面积直接输出 `0`"],
        "为何用 long long？", "`10 × 11` 方案数达 `3.85 × 10^{12}`，远超 32 位 `int` 上限！",
        "铺砖问题第一反射：先判面积是不是偶数，不是直接 `0`！", "sky",
    )
    M.add_code_slide(
        28, "05 · 轮廓线代码 (2/4)", "POJ 2411 源码：初始化与双层逐格循环", "poj2411_code2",
        M.POJ2411_CODE, "poj2411_profile.cpp", 17, 26, [20, 25, 26],
        "滚动推进框架", ["第 20 行：`dp[cur][full - 1] = 1` 封顶", "第 25 行：每进入一格 **`cur ^= 1`**", "第 26 行：立即清空新一层 `dp[cur]`"],
        "只有 32 KB 内存！", "`2 × 2048 × 8B = 32 KB`，完全常驻 CPU L1 缓存，运行飞快！",
        "切记 `dp[cur][full - 1] = 1` 前要先清空 `dp[cur]`（多测防残留）！", "violet",
    )
    M.add_code_slide(
        29, "05 · 轮廓线代码 (3/4)", "POJ 2411 源码：三种互斥转移核心", "poj2411_code3",
        M.POJ2411_CODE, "poj2411_profile.cpp", 27, 37, [30, 32, 34, 35, 36],
        "灵魂 6 行代码", ["第 30 行：`!v` 跳过空状态省一半时间", "第 34 行：上方已满 → 留空（`s ^ (1<<j)`）", "第 35–36 行：左空 → 横放两格置 `1`"],
        "为什么不用担心 j-1 越界？", "第 35 行显式判断了 **`j > 0`**，第 0 列左侧是棋盘外墙绝不横放！",
        "逐格转移只有 `3` 个分支，代码甚至比逐行 DFS 还要短一半！", "mint",
    )
    M.add_code_slide(
        30, "05 · 轮廓线代码 (4/4)", "POJ 2411 源码：竖放填坑与实测验收", "poj2411_code4",
        M.POJ2411_CODE, "poj2411_profile.cpp", 38, 46, [39, 43],
        "收尾与答案", ["第 39 行：上方空 → 竖放（`s | (1<<j)`）", "第 43 行：输出全满封底 **`dp[cur][full-1]`**", "整段程序仅 **46 行**！"],
        "实测验收结果", "`(2,4)→5`, `(2,3)→3`, `(4,11)→51205`, `(1,3)→0` √\n`-Wall -Wextra -Werror` 零警告！",
        "轮廓线 DP 仅 46 行通关 POJ 2411，也是第 65 讲插头 DP 的绝佳跳板！", "mint",
    )
