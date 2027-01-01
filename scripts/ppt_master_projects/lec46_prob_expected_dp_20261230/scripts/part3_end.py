"""Lecture 46 Part 3 (Pages 24-32): Modular expectation, graphs, tables, pitfalls, summary."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_24_mod_expect() -> None:
    s = M.make_slide(31, "08 · 赛场进阶", "模意义下的期望：分数 p/q mod M 怎么算？")
    with s.group("s26-top", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "1", "为什么不输出小数而要取模？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 8, 512, [
            "常见模数：`998244353` 或 `10^{9} + 7`。",
            "期望必为**有理数 `p / q`**（线性运算）。",
            "输出 **`p · q^{-1} mod M`**，用费马小定理求逆。",
            "只要 `gcd(q, M) = 1`，**分数可当整数加减乘！**",
        ], size=18.0, space_after=14)
        C.add_card_in(g, 88, 450, 512, 104, tone="sky", radius=12)
        C.add_rich_text_in(g, 110, 460, 468, "**核心等式（逆元把除法变乘法）**", size=17.2, bold=True, color=C.PRIMARY_DARK, leading=1.0)

    with s.group("s26-rhs", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "2", "什么时候能用逆元？与取 max/min 的禁区", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 680, by + 8, 512, [
            "**可以取模**：加、减、乘、除以非零常数（线性组合）。",
            "**绝对禁止**：在取模整数上直接比较大小 **`min / max`**！",
            "如《换教室》含 `min` 决策，必须用 `double` 实数输出。",
            "小技巧：最终统一除以总方案数时，只在最后乘一次 `inv(total)`。",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_card_in(g, 680, 456, 512, 96, tone="mint", radius=12)
        C.add_rich_text_in(g, 702, 474, 468, "**高频模数提醒**\n`998244353` 与 `10^{9} + 7` 均为质数，逆元直接用快速幂即可（详见第 29 讲）。", size=16.8, color=C.TEXT, leading=1.35)
    C.add_formula(
        s, "s26-mod-f",
        r"\frac{a}{b} + \frac{c}{d} \equiv a \cdot b^{-1} + c \cdot d^{-1} \pmod{M}",
        94, 486, 500, 64, size=20.5, color=C.TEXT, align="center",
        preview_text="a/b + c/d == a*inv(b) + c*inv(d) (mod M)",
    )
    C.add_callout(s, "s26-call", 64, 594, 1152, 58, "铁律：**有加减乘除就能直接取模；一旦出现 `max / min` 决策，就必须先用浮点数比较大小！**", tone="amber", size=18.5)
    M.save_slide(s, 31, "mod_expect")


def _slide_25_graph_walk() -> None:
    s = M.make_slide(32, "08 · 赛场进阶", "有环图与树上的随机游走：从消元到换根")
    with s.group("s27-left", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "图", "一般有向图（可能带环）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        nodes = {"1": (162, 298, "1", "sky"), "2": (344, 236, "2", "white"), "3": (526, 298, "3", "mint"), "4": (344, 360, "4", "amber")}
        M.draw_graph(g, nodes, [
            ("1", "2", C.PRIMARY, 2.4, None, True), ("2", "1", C.TONES["pink"]["strong"], 2.2, "5,4", True),
            ("2", "3", C.TONES["mint"]["strong"], 2.4, None, True), ("1", "4", C.PRIMARY, 2.4, None, True),
            ("4", "3", C.TONES["mint"]["strong"], 2.4, None, True), ("4", "2", C.TONES["amber"]["strong"], 2.2, "5,4", True),
        ], r=21, size=17.0)
        C.add_card_in(g, 88, 402, 512, 70, tone="violet", radius=12)
        C.add_bullets_in(g, 88, 484, 512, [
            "双向边 `1-2` 已自动弧线分离，箭头互不遮挡。",
            "列 `n` 个方程套**高斯消元**（`O(n^{3})`），设 `E[T] = 0`。",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=8)

    with s.group("s27-right", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "树", "树上随机游走（经典线性套路）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes2 = {"r": (936, 238, "fa", "sky"), "u": (936, 306, "u", "mint"), "c1": (826, 360, "v1", "white"), "c2": (1046, 360, "v2", "white")}
        M.draw_graph(g, nodes2, [
            ("r", "u", C.PRIMARY, 2.4, None, False),
            ("u", "c1", C.TONES["mint"]["strong"], 2.4, None, False),
            ("u", "c2", C.TONES["mint"]["strong"], 2.4, None, False),
        ], r=21, size=15.5)
        C.add_card_in(g, 680, 402, 512, 70, tone="mint", radius=12)
        C.add_bullets_in(g, 680, 484, 512, [
            "自底向上消掉所有儿子，根处 `E[fa] = 0` 得解！",
            "仅需 **`O(n)`**（经典如 `CF 1823F` / NOIP / 省选）。",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=8)

    C.add_formula(
        s, "s27-graph-f",
        r"E[u] = 1 + \frac{1}{\mathrm{outdeg}(u)} \sum_{(u,v) \in E} E[v]",
        94, 404, 500, 66, size=19.8, color=C.TEXT, align="center",
        preview_text="E[u] = 1 + (1/outdeg) sum E[v]",
    )
    C.add_formula(
        s, "s27-tree-f",
        r"E[u] = A[u] \cdot E[\mathrm{fa}_u] + B[u]",
        686, 404, 500, 66, size=21.5, color=C.TEXT, align="center",
        preview_text="E[u] = A[u] * E[fa_u] + B[u]",
    )
    C.add_callout(s, "s27-call", 64, 594, 1152, 58, "总结：DAG 按拓扑倒推，**带自环移项**，**树上待定系数 `A·E[fa]+B`**，**一般强连通图高斯消元**！", tone="sky", size=18.0)
    M.save_slide(s, 32, "graph_walk")


def _slide_26_selection_tbl() -> None:
    s = M.make_slide(33, "09 · 实战选型", "三维建模选型表：看到题面立刻锁定套路")
    with s.group("s28-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["题面特征 / 关键词", "首选方法", "状态 / 方程骨架", "复杂度 / 注意事项"],
            rows=[
                ["求期望个数 / 总和，局部易判", "线性性 + 0/1 指示变量", "各指示变量 P(I_{i} = 1) 之和", "O(n) 或 O(n^{2})，无需独立"],
                ["求某终态发生概率", "概率 DP（正推）", "p[v] += p[u] · w(u → v)", "初值 p[起点] = 1"],
                ["求到达终点期望步数 / 代价", "期望 DP（倒推）", "各出边 p·(f[v]+cost) 加权和", "初值 f[终点] = 0"],
                ["当前状态会原地停留 / 退回", "自环移项消元", "(1 - p)·f[u] = ... → 除以 (1-p)", "先算 f 再算高阶 g"],
                ["操作有环（一般图 / 树）", "高斯消元 / 树上消元", "E[u] = A[u]·E[fa] + B[u]", "图 O(n^{3})；树 O(n)"],
            ],
            col_widths=[290, 240, 310, 260],
            header_size=17.5, cell_size=16.5,
            aligns=["left", "center", "center", "left"],
            row_tones=["mint", "sky", "violet", "amber", "slate"],
        )
    C.add_callout(s, "s28-call", 64, 594, 1152, 58, "考场 10 秒决策法：先问“**能拆贡献吗？**”不能再问“**有没有环？**”最后才写 DP 转移。", tone="mint", size=18.5)
    M.save_slide(s, 33, "selection_tbl")


def _slide_27_pitfalls1() -> None:
    s = M.make_slide(34, "10 · 避坑指南", "期望与概率高频易错点（1/2）")
    with s.group("s29-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "1", "误把 E[X^{2}] 写成 E[X]^{2}",
            [
                ("触发原因", "把线性性误推广到\n平方或乘积上", "slate"),
                ("错误写法", "g[0] = f[0]·(f[0]+1)/2\n（P4550 得 17.88）", "pink"),
                ("正确写法", "单独维护二阶期望 g[i]\n（P4550 得 21.25）", "mint"),
                ("自检口诀", "加减随便拆\n平方必分层", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "2", "整数除法截断导致期望归零",
            [
                ("触发原因", "C++ 整数相除\n1 / a[i] 自动向下取整", "slate"),
                ("错误写法", "ans += 1 / max(x, y);\n（当 max >= 2 全为 0）", "pink"),
                ("正确写法", "ans += 1.0 / max(x, y);\n或 (double)n / (n - i)", "mint"),
                ("自检口诀", "浮点写 1.0\n强转放分子", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "3", "带自环 DP 忘记移项或漏除 (1 - p)",
            [
                ("触发原因", "直接按全概率式子\n顺序赋值覆盖自己", "slate"),
                ("错误写法", "f[i] = p·f[i] + ...\n（右边读到未算的 0）", "pink"),
                ("正确写法", "移项整理后再写：\nf[i] = f[i+1] + 1/(1-p)", "mint"),
                ("自检口诀", "右边见自己\n先移项再写", "amber"),
            ],
        )
    C.add_callout(s, "s29-call", 64, 598, 1152, 54, "写完期望 DP 先用 **n = 2 或 n = 3** 手算一次，这 3 个坑 100% 当场现形！", tone="pink", size=18.0)
    M.save_slide(s, 34, "pitfalls1")


def _slide_28_pitfalls2() -> None:
    s = M.make_slide(35, "10 · 避坑指南", "期望与概率高频易错点（2/2）")
    with s.group("s30-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "4", "多维期望 DP 漏设边界（如 m = 0）",
            [
                ("触发原因", "未判断可用次数就\n给非法状态赋 0", "slate"),
                ("错误写法", "dp[1][1][1] = 0.0;\n（m=0 越权写/查错）", "pink"),
                ("正确写法", "if (m >= 1)\n    dp[1][1][1] = 0.0;", "mint"),
                ("自检口诀", "申请先判 m\n转移先判 j", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "5", "图上重边/自环未预处理 min 与 0",
            [
                ("触发原因", "邻接矩阵直接赋值\n覆盖更短的边权", "slate"),
                ("错误写法", "dis[x][y] = z;\n（重边覆盖或漏 i=i）", "pink"),
                ("正确写法", "dis[i][i] = 0;\ndis[x][y] = min(..., z);", "mint"),
                ("自检口诀", "对角线归零\n读边必取 min", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "6", "在模意义下直接比较 max / min",
            [
                ("触发原因", "模数截断彻底破坏\n数值真实大小关系", "slate"),
                ("错误写法", "ans = max(ans, dp[i]);\n（dp[i] 已 mod 1e9+7）", "pink"),
                ("正确写法", "含最值决策用 double\n仅线性求和时用取模", "mint"),
                ("自检口诀", "有最值实数\n纯线性取模", "amber"),
            ],
        )
    C.add_callout(s, "s30-call", 64, 598, 1152, 54, "浮点输出精度提示：交题前核对 `%.2f` / `%.3f` / `%.6f`，并确认未发生 `1e18 + INF` 精度丢失。", tone="amber", size=18.0)
    M.save_slide(s, 35, "pitfalls2")


def _slide_29_cheatsheet() -> None:
    s = M.make_slide(36, "11 · 速查卡片", "本讲核心公式一页速查表")
    items = [
        ("条件概率", r"P(A \mid B) = \frac{P(A \cap B)}{P(B)}", "P(A|B) = P(A&B)/P(B)", "sky"),
        ("全概率公式", r"P(A) = \sum_{i=1}^{k} P(B_i) \cdot P(A \mid B_i)", "P(A) = sum P(B_i) P(A|B_i)", "sky"),
        ("期望线性性", r"E[aX + bY] = a \cdot E[X] + b \cdot E[Y]", "E[aX+bY] = aE[X]+bE[Y]", "mint"),
        ("指示变量", r"E[I_A] = P(A),\quad I_A \in \{0, 1\}", "E[I_A] = P(A), I_A in {0,1}", "mint"),
        ("几何分布期望", r"T \sim \mathrm{Geom}(p) \implies E[T] = \frac{1}{p}", "E[T] = 1 / p", "violet"),
        ("赠券收集期望", r"E[T] = n \sum_{i=1}^{n} \frac{1}{i}", "E[T] = n * H_n", "violet"),
        ("单选错位", r"E[X] = \sum_{i=1}^{n} \frac{1}{\max(a_i, a_{\mathrm{pre}})}", "sum 1 / max(a_i, a_pre)", "amber"),
        ("模意义期望", r"\frac{p}{q} \equiv p \cdot q^{M-2} \pmod{M}", "p * q^(M-2) mod M", "amber"),
    ]
    cw, ch, gx, gy = 564.0, 102.0, 24.0, 12.0
    for idx, (ttl, latex, ptxt, tn) in enumerate(items):
        col = idx % 2
        row = idx // 2
        x = 64.0 + col * (cw + gx)
        y = 148.0 + row * (ch + gy)
        with s.group(f"s31-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 22, y + 10, cw - 44, ttl, size=17.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
        C.add_formula(
            s, f"s31-f{idx}", latex,
            x + 22, y + 26, cw - 44, 72, size=18.8 if idx == 1 else 20.0, color=C.TEXT, align="center",
            preview_text=ptxt,
        )
    C.add_callout(s, "s31-call", 64, 604, 1152, 50, "收藏这一页：考前 3 分钟扫一遍，80% 的概率期望基础题公式全在这里！", tone="sky", size=18.0)
    M.save_slide(s, 36, "cheatsheet")


def _slide_30_summary() -> None:
    s = M.make_slide(38, "11 · 总结清单", "第 46 讲通关自检清单（6 条必会）")
    items = [
        ("1", "能区分互斥与独立", "记住 P(A), P(B) > 0 时互斥和独立绝对不可能同时成立。", "sky"),
        ("2", "能无痛使用期望线性性", "把总贡献拆成 0/1 指示变量之和，彻底无视事件间相关性。", "mint"),
        ("3", "能说出正推与倒推适用场景", "概率多正推（初值起点=1），期望多倒推（初值终点=0）。", "violet"),
        ("4", "会解带自环的期望方程", "移项合并同类项后同除 (1 - p)，避免无穷递归。", "amber"),
        ("5", "会维护高阶期望（如 E[X^{2}]）", "绝不误写 E[X^{2}] = E[X]^{2}，掌握 P4550 双层倒推。", "pink"),
        ("6", "熟悉 Floyd+DP 与浮点/取模边界", "重边取 min、m=0 判界、有 max/min 决策绝不取模。", "sky"),
    ]
    cw, ch, gx, gy = 564.0, 128.0, 24.0, 20.0
    for idx, (num, ttl, desc, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s32-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, by + 2, cw - 44, desc, size=16.5, color=C.TEXT_SUB, leading=1.34)
    C.add_callout(s, "s32-call", 64, 596, 1152, 56, "自测标准：合上讲义，独立在 30 分钟内写出 **P1297 + P4550 + P1850** 全部一次性 AC。", tone="mint", size=18.5)
    M.save_slide(s, 38, "summary")


def _slide_31_homework() -> None:
    s = M.make_slide(39, "12 · 精选训练", "课后分级刷题单（从稳拿分到冲省选）")
    with s.group("s33-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["层级", "题号 / 名称", "核心考查点", "过关提示"],
            rows=[
                ["★ 基础", "洛谷 P1297 · 单选错位", "期望线性性 + 环形边界", "1.0 / max(a[i], a[pre])"],
                ["★★ 进阶", "洛谷 P4550 · 收集邮票", "双层倒推 + 自环消元", "先算 f[i] 再算 g[i]"],
                ["★★ 进阶", "洛谷 P1365 · WJMZBMR打osu!", "线性性维护连续长度", "增量 (2·len + 1)"],
                ["★★★ 省选", "洛谷 P1850 · 换教室", "Floyd + 期望 DP 4 分支", "重边取 min，判 m=0"],
                ["★★★ 扩展", "洛谷 P1654 · OSU!", "三次方期望 E[len^{3}]", "同时维护 1/2/3 次方"],
            ],
            col_widths=[140, 350, 320, 290],
            header_size=17.5, cell_size=16.8,
            aligns=["center", "left", "left", "left"],
            row_tones=["mint", "sky", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s33-call", 64, 594, 1152, 58, "强烈建议先做 **P1365** 再做 **P1654**：你会彻底悟透“高阶期望逐层维护”的威力！", tone="sky", size=18.5)
    M.save_slide(s, 39, "homework")


def _slide_32_next() -> None:
    s = M.make_slide(40, "12 · 结语与预告", "掌握随机的期望，下一讲走进确定的博弈")
    with s.group("s34-main", bounds=Rect(64, 168, 1152, 404)) as g:
        C.add_card_in(g, 64, 168, 550, 404, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 198, 494, "本讲核心收获回顾", size=23.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 248, 494, [
            "**把大问题拆小**：期望线性性 + 指示变量。",
            "**把未知变已知**：倒推期望 DP + 自环移项。",
            "**把图变成距离**：Floyd 预处理 + 决策 DP。",
            "**把小数与取模分清**：有最值就用 `double`。",
        ], size=19.0, space_after=18)
        M.pill_tag(g, 339, 514, 290, 46, "Stage 4 · 第 16 / 20 讲达成", tone="mint", size=17.5)

        C.add_card_in(g, 666, 168, 550, 404, tone="sky", radius=18, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 198, 494, "下一讲预告：第 47 讲", size=23.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 694, 248, 494, "**组合博弈论入门：PN 态与 SG 定理**", size=21.0, bold=True, color=C.TEXT, leading=1.2)
        C.add_bullets_in(g, 694, 304, 494, [
            "ICG 公平组合游戏与必胜/必败态逆推。",
            "Bash、Wythoff、Nim 异或定理 3 步证明。",
            "Sprague-Grundy (SG) 定理合并独立子游戏。",
            "母题：P2197 / P1247 / P2148《E&D》。",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        M.pill_tag(g, 941, 514, 260, 46, "敬请期待 · Lecture 47", tone="violet", size=17.5)
    C.add_callout(s, "s34-call", 64, 594, 1152, 58, "CinnamoFan · C++ 算法竞赛课程：理解原理、手算验证、规范写码，稳步向省一与区域赛迈进！", tone="mint", size=18.5)
    M.save_slide(s, 40, "next_lec")


def _slide_29b_expect_decision_flow() -> None:
    s = M.make_slide(37, "10 · 决策总图", "考场概率期望题 4 步破题流程图")
    stages = [
        ("1", "能拆成独立贡献?", "sky", ["总和型期望首选", "**期望线性性**", "拆 0/1 指示变量", "如 P1297 直接求和"]),
        ("2", "无环 DAG 转移?", "mint", ["期望 DP **倒推**", "终点初值设为 0", "按拓扑逆序汇总", "如 P1850 滚动 DP"]),
        ("3", "只有原地自环?", "violet", ["列出全概率方程", "把 `dp[u]` 移左边", "同除 `(1 - p)` 消环", "如 P4550 集邮票"]),
        ("4", "一般有向环?", "amber", ["状态数 `n <= 500`", "把 `dp[u]` 看作未知数", "列出 `n` 个线性方程", "**高斯消元** O(n^{3})"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s37e-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.0, bullet_color=C.TONES[tn]["strong"], space_after=14)
        if i < 3:
            with s.group(f"s37e-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("优先顺序", "线性拆 > 倒推 DP > 消自环 > 高斯", "sky"),
        ("浮点精度", "大概率乘除小心 double 精度与 inf", "mint"),
        ("取模铁律", "含 max/min 决策的期望绝不取模", "pink"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s37e-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=15.8, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s37e-call", 64, 594, 1152, 58, "记住这个优先级：**能用线性性拆开的题，绝不硬写三维 DP！**", tone="sky", size=18.0)
    M.save_slide(s, 37, "expect_decision_flow")


def build_part3() -> None:
    _slide_24_mod_expect()
    _slide_25_graph_walk()
    _slide_26_selection_tbl()
    _slide_27_pitfalls1()
    _slide_28_pitfalls2()
    _slide_29_cheatsheet()
    _slide_29b_expect_decision_flow()
    _slide_30_summary()
    _slide_31_homework()
    _slide_32_next()
