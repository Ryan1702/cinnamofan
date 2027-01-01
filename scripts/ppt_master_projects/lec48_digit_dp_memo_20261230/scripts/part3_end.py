"""Lecture 48 Part 3 (Pages 23-30): Table, pitfalls, memory calc, cheatsheet, summary, next."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_23_state_tbl() -> None:
    s = M.make_slide(32, "07 · 选型对照", "五大经典数位 DP 状态设计对照表")
    with s.group("s29-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["经典题目", "核心状态 state", "是否需要 lead", "dp 数组是否跨 R 清空"],
            rows=[
                ["P2602 · 数字计数", "(pos, cnt) + 外层枚举 tar", "需要（防前导零计入 0）", "换 tar 必清空"],
                ["P2657 · windy 数", "(pos, pre) 上一位数字", "需要（防 |d-0|<2 误杀）", "全局清 1 次即可"],
                ["P4124 · 手机号码", "(pos, p1, p2, tri, h4, h8)", "不需要（首位>=1）", "全局清 1 次即可"],
                ["HDU 2089 · 不要 62", "(pos, preIs6) 是否前位为 6", "不需要（0 不影响 62）", "全局清 1 次即可"],
                ["整除数位和", "(pos, sum, rem) + 外层 S", "不需要（0 不改变和与余）", "换 S 必清空"],
            ],
            col_widths=[250, 330, 290, 230],
            header_size=17.0, cell_size=16.2,
            aligns=["left", "left", "center", "center"],
            row_tones=["sky", "mint", "violet", "amber", "slate"],
        )
    C.add_callout(s, "s29-call", 64, 594, 1152, 58, "规律一眼看清：**只有当 `0` 会破坏计数或破坏合法性时，才需要 `lead` 参数！**", tone="sky", size=18.5)
    M.save_slide(s, 32, "state_tbl")


def _slide_24_pitfalls1() -> None:
    s = M.make_slide(33, "08 · 避坑指南", "数位 DP 高频易错点（1/2）")
    with s.group("s30-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "1", "受限状态（lim = 1）也写入 dp 数组",
            [
                ("触发原因", "忘记判断 !lim 就\n缓存/读取记忆化表", "slate"),
                ("错误写法", "if (dp[pos][st] != -1)\n    return dp[pos][st];", "pink"),
                ("正确写法", "if (!lim && !lead &&\n    dp[pos][st] != -1)", "mint"),
                ("自检口诀", "读写条件对称\n无界才存表", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "2", "外层参数变了却忘记清空 dp",
            [
                ("触发原因", "tar/mod 未入 dp 维\n却复用上一轮结果", "slate"),
                ("错误写法", "for tar=0..9 直接\nsolve(r, tar) 不清", "pink"),
                ("正确写法", "要么清空 dp，要么\n把参数放进 dp 维度", "mint"),
                ("自检口诀", "表外有变量\n必清不可省", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "3", "用 0 作为 dp 的“未访问”标记",
            [
                ("触发原因", "合法方案数本来就\n可能是 0（如死分支）", "slate"),
                ("错误写法", "if (dp[pos][st]) \n    return dp[pos][st];", "pink"),
                ("正确写法", "memset(dp, -1, ...);\n判 dp[pos][st] != -1", "mint"),
                ("自检口诀", "未算一律 -1\n零值也算算完", "amber"),
            ],
        )
    C.add_callout(s, "s30-call", 64, 598, 1152, 54, "尤其坑 #3：如果某状态答案刚好是 `0`，用 `0` 判未访问会让记忆化**完全退化为指数级 TLE**！", tone="pink", size=18.0)
    M.save_slide(s, 33, "pitfalls1")


def _slide_25_pitfalls2() -> None:
    s = M.make_slide(34, "08 · 避坑指南", "数位 DP 高频易错点（2/2）")
    with s.group("s31-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "4", "差分边界 L = 0 或固定位长 L - 1 降位",
            [
                ("触发原因", "未处理 x < 0 或像\nP4124 少了一位", "slate"),
                ("错误写法", "L = 1e10 直接把\n9999999999 当 11 位", "pink"),
                ("正确写法", "solve 中特判位数/\n改用 -solve(L)+chk", "mint"),
                ("自检口诀", "左界测极小\n防负数防降位", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "5", "前导零计数与相邻比较混用 lead / nlead",
            [
                ("触发原因", "统计 0 时误用 !lead\n或比较时误用 !nlead", "slate"),
                ("错误写法", "if (!lead && d==tar)\n（第一个非零位漏算?）", "pink"),
                ("正确写法", "计数看 !nlead\n相邻比较看 !lead", "mint"),
                ("自检口诀", "计数填后判\n相邻填前判", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "6", "大整数差分取模忘记 + Mod",
            [
                ("触发原因", "取模后 solve(R)\n可能小于 solve(L-1)", "slate"),
                ("错误写法", "(solve(R)-solve(L-1))\n% Mod（出负数!）", "pink"),
                ("正确写法", "(solve(R)-solve(L-1)\n+ Mod) % Mod", "mint"),
                ("自检口诀", "取模遇减法\n顺手加个 Mod", "amber"),
            ],
        )
    C.add_callout(s, "s31-call", 64, 598, 1152, 54, "交题前自检三步：**① `L = min` 边界 ② 小区间暴力对拍 ③ 极限 `R` 防 `int` 溢出！**", tone="amber", size=18.0)
    M.save_slide(s, 34, "pitfalls2")


def _slide_26_dp_sizing() -> None:
    s = M.make_slide(35, "09 · 工程技巧", "如何估算 dp 数组大小与时间复杂度？")
    with s.group("s32-l", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "1", "万能公式：状态数 × 转移数", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "**总状态数** = `len × |state|`（例如 `19 × 10 = 190`）。",
            "**单状态转移** = 进制 `B`（十进制就是 `10`，二进制就是 `2`）。",
            "**总运算量** 约 `len × |state| × B`。",
            "提示：记住**不要把 `lim` 和 `lead` 当数组下标**，几乎所有题都只在 `!lim && !lead` 时缓存！",
        ], size=17.8, space_after=14)
        C.add_card_in(g, 88, 452, 512, 100, tone="sky", radius=12)
        C.add_rich_text_in(g, 110, 470, 468, "**常见上界参考**\n`10^{18}` 共 **19 位** → 数组第 1 维开 **`21`**；\n`10^{12}` 共 **13 位** → 数组第 1 维开 **`15`**。", size=16.8, color=C.PRIMARY_DARK, leading=1.36)

    with s.group("s32-r", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "2", "什么情况下要“状态压缩”？", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 680, by + 10, 512, [
            "只问“出现过哪些数字”，用 **10 位 bitmask**\n（共 `1024` 种状态）。",
            "如果问“是否有连续 3 个相同”，只记 `(p1, p2, tri)` 而非整个串！",
            "如果 `dp` 超过 `10^{7}`，说明**你多存了可以合并或提前剪枝的维度**！",
        ], size=17.8, bullet_color=C.TONES["violet"]["strong"], space_after=15)
        C.add_card_in(g, 680, 452, 512, 100, tone="mint", radius=12)
        C.add_rich_text_in(g, 702, 470, 468, "**多测不清空的加速奇迹**\n`T = 10^{5}` 组询问 × 19 位 约 `10^{7}` 次运算，\n**只要不 `memset(dp)` 就能稳过！**", size=16.8, bold=True, color=C.TONES["mint"]["text"], leading=1.36)
    C.add_callout(s, "s32-call", 64, 594, 1152, 58, "记住：多测题如果 `T` 很大（如 `10^{4}`+），**把 `memset(dp, -1)` 放进 `while (T--)` 几乎必定 TLE！**", tone="pink", size=18.0)
    M.save_slide(s, 35, "dp_sizing")


def _slide_27_cheatsheet() -> None:
    s = M.make_slide(36, "10 · 速查卡片", "第 48 讲数位 DP 核心口诀一页速查")
    items = [
        ("差分公式", "solve(R) - solve(L - 1)", "sky"),
        ("免减 1 妙招", "solve(R) - solve(L) + check(L)", "mint"),
        ("拆位模板", "while (x > 0) dig[++len] = x % 10, x /= 10", "sky"),
        ("上界计算", "int up = lim ? dig[pos] : 9;", "violet"),
        ("下一层标志", "nlim = lim && (d == up); nlead = lead && !d;", "amber"),
        ("缓存读写", "if (!lim && !lead && dp[pos][st] != -1)", "mint"),
        ("前导零口诀", "计数看 !nlead；相邻约束看 !lead", "pink"),
        ("取模防负", "(ansR - ansL + Mod) % Mod", "violet"),
    ]
    cw, ch, gx, gy = 564.0, 96.0, 24.0, 18.0
    for idx, (ttl, eq, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s33-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 22, y + 14, cw - 44, ttl, size=17.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, x + 22, y + 48, cw - 44, eq, size=18.0, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s33-call", 64, 600, 1152, 52, "把这 8 行背进肌肉记忆：考场写任意数位 DP 基本 5 分钟一遍过！", tone="sky", size=18.0)
    M.save_slide(s, 36, "cheatsheet")


def _slide_28_summary() -> None:
    s = M.make_slide(38, "10 · 总结清单", "第 48 讲通关自检清单（6 条必会）")
    items = [
        ("1", "能画出数位 Trie 复用直觉", "清楚解释为什么只有 `!lim && !lead` 才能读写 `dp[]`。", "sky"),
        ("2", "能默写四参记忆化 dfs 骨架", "包括终点、查表、`up`、转移、回写 5 个部件。", "mint"),
        ("3", "能精准处理两类前导零场景", "计数用 `!nlead`（P2602），相邻差用 `!lead`（P2657）。", "violet"),
        ("4", "知道何时可以不清空 dp", "规则不变则 `main` 清 1 次；表外有变量则换轮必清。", "amber"),
        ("5", "掌握固定位长剪枝与边界", "P4124 省掉 `lead`、早剪 `h4 && h8`、特判 `x < 10^{10}`。", "pink"),
        ("6", "会用免减 1 技巧应对大整数", "`solve(R) - solve(L) + check(L)` 零借位、零负数。", "sky"),
    ]
    cw, ch, gx, gy = 564.0, 128.0, 24.0, 20.0
    for idx, (num, ttl, desc, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s34-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, by + 2, cw - 44, desc, size=16.5, color=C.TEXT_SUB, leading=1.34)
    C.add_callout(s, "s34-call", 64, 596, 1152, 56, "自测目标：合上课件，独立 30 分钟内完成 **P2602 + P2657 + P4124** 三连 AC！", tone="mint", size=18.5)
    M.save_slide(s, 38, "summary")


def _slide_29_homework() -> None:
    s = M.make_slide(39, "11 · 精选训练", "课后分级刷题单（数位 DP 实战阶梯）")
    with s.group("s35-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["层级", "题号 / 名称", "核心考查点", "过关提示"],
            rows=[
                ["★ 基础", "洛谷 P2657 · windy 数", "最干净模板 + lead", "dp 全局清 1 次"],
                ["★ 基础", "洛谷 P2602 · 数字计数", "前导零计数坑", "换 tar 必清空 dp"],
                ["★★ 进阶", "洛谷 P4124 · 手机号码", "多维状态 + 早剪枝", "x < 10^{10} 返 0"],
                ["★★ 进阶", "洛谷 P4999 · 烦人的数学作业", "数位和统计 + 取模", "注意 Mod 防负数"],
                ["★★★ 省选", "洛谷 P4127 · 同类分布", "外层枚举目标数位和 S", "(rem*10+d) mod S"],
            ],
            col_widths=[140, 340, 320, 300],
            header_size=17.5, cell_size=16.8,
            aligns=["center", "left", "left", "left"],
            row_tones=["mint", "sky", "violet", "sky", "amber"],
        )
    C.add_callout(s, "s35-call", 64, 594, 1152, 58, "加练挑战：**CF 628D《Magic Numbers》**（大整数字符串 + 免减 1 + 模余数，完美验收！）。", tone="sky", size=18.5)
    M.save_slide(s, 39, "homework")


def _slide_30_next() -> None:
    s = M.make_slide(40, "11 · 结语与预告", "掌握数位的拆解，下一讲进阶组合计数三巨头")
    with s.group("s36-main", bounds=Rect(64, 168, 1152, 404)) as g:
        C.add_card_in(g, 64, 168, 550, 404, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 198, 494, "本讲核心收获回顾", size=23.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 248, 494, [
            "**化区间为前缀**：`solve(R) - solve(L - 1)`。",
            "**化枚举为子树**：自由子树复用 `dp[]`。",
            "**看穿前导零**：计数 `!nlead`、相邻 `!lead`。",
            "**一套万能模板**：通杀十进制/多进制/取模。",
        ], size=19.0, space_after=18)
        M.pill_tag(g, 339, 514, 290, 46, "Stage 4 · 第 18 / 20 讲达成", tone="mint", size=17.5)

        C.add_card_in(g, 666, 168, 550, 404, tone="sky", radius=18, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 198, 494, "下一讲预告：第 49 讲", size=23.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 694, 248, 494, "**Lucas 定理、卡特兰与斯特林数**", size=21.0, bold=True, color=C.TEXT, leading=1.2)
        C.add_bullets_in(g, 694, 304, 494, [
            "Lucas 定理：`p` 进制拆分大组合数（P3807）。",
            "卡特兰数：折线翻折几何双射证明（P1641）。",
            "第一/二类斯特林数、错位排列与十二重计数。",
            "彻底打通省选组合数学工具箱！",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        M.pill_tag(g, 941, 514, 260, 46, "敬请期待 · Lecture 49", tone="violet", size=17.5)
    C.add_callout(s, "s36-call", 64, 594, 1152, 58, "CinnamoFan · C++ 算法竞赛课程：把抽象的计数变成清晰的字典树，代码自然水到渠成！", tone="mint", size=18.5)
    M.save_slide(s, 40, "next_lec")


def _slide_27b_digit_dp_pipeline() -> None:
    s = M.make_slide(37, "09 · 万能流水线", "数位 DP 四步盲打流水线")
    stages = [
        ("1", "区间差分", "sky", ["求 `[L, R]` 合法数", "转 `solve(R) - solve(L-1)`", "特判 `x <= 0` 或位数", "防止 `L = 0` 下溢"]),
        ("2", "拆位进数组", "mint", ["`dig[++len] = x % B;`", "`x /= B;` 倒序拆位", "从最高位 `len` 往下搜", "十进制 `B = 10`"]),
        ("3", "设计最小状态", "violet", ["只保留影响未来的信息", "如 `pre / cnt / sum / mod`", "禁把无用历史塞进 `dp`", "算清数组维度乘积"]),
        ("4", "记忆化 DFS", "amber", ["读写条件**完全一致**", "`!lim && !lead`", "出口 `pos == 0` 判合法", "规则不变只清空 1 次"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s37f-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.0, bullet_color=C.TONES[tn]["strong"], space_after=14)
        if i < 3:
            with s.group(f"s37f-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("铁律 1", "读写 dp 必须同为 !lim && !lead", "mint"),
        ("铁律 2", "多测规则变或未入维参数必清空", "pink"),
        ("铁律 3", "大答案一律开 long long", "sky"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s37f-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s37f-call", 64, 594, 1152, 58, "背熟这 4 步流水线，95% 的数位 DP 考场 6 分钟就能稳定一遍 AC！", tone="sky", size=18.0)
    M.save_slide(s, 37, "digit_dp_pipeline")


def build_part3() -> None:
    _slide_23_state_tbl()
    _slide_24_pitfalls1()
    _slide_25_pitfalls2()
    _slide_26_dp_sizing()
    _slide_27_cheatsheet()
    _slide_27b_digit_dp_pipeline()
    _slide_28_summary()
    _slide_29_homework()
    _slide_30_next()
