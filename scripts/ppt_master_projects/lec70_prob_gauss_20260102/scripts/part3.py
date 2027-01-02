"""Lecture 70 Part 3 (slides 25-36): P4284 rerooting derivation, zero-div guard, code & trace."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import P4284_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s25_p4284_formula() -> None:
    s = make_slide(25, "状态定义 · 洛谷 P4284", "把“不被任何电到”拆成子树内 down[u] 与子树外 up[u]")
    latex = (
        r"\begin{aligned}"
        r"d_{u} &= (1 - q_{u}) \prod c_{v} \\"
        r"r &= (u_{u} \cdot d_{u}) / c_{v} \\"
        r"u_{v} &= 1 - w + w \cdot r \\"
        r"P(u) &= 1 - d_{u} \cdot u_{u}"
        r"\end{aligned}"
    )
    steps = [
        ("1", "d_{u} 不通电，记 c_{v}=1-w+w·d_{v}", "sky"),
        ("2", "除以 v 贡献，剥离出 u 其余方向", "violet"),
        ("3", "乘以边 (u, v) 不导电概率得 up[v]", "mint"),
        ("4", "正难则反：1 - 全不通电 = 通电概率", "amber"),
    ]
    C.add_derivation_ladder(s, "s25-lad", 64, 152, 1152, 418, latex, steps, formula_size=21.0, left_ratio=0.62, header_title="换根概率 DP 四行核心方程")
    C.add_callout(s, "s25-call", 64, 594, 1152, 54, "根结点 1 没有上方子树，因此初始化 `up[1] = 1.0`（上方必然不送电）！", tone="sky", size=18.0)
    save_slide(s, 25, "p4284_formula")


def _s26_p4284_zerodiv() -> None:
    s = make_slide(26, "致命边界 · 除零保护", "如果某个儿子 v 的贡献因子 child == 0 怎么办？")
    with s.group("s26-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "!", "什么时候会发生 child == 0？", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "child = 1 - w + w * down[v]",
            "当导线 100% 导电 (w = 1) 且 v 100% 有电 (down[v] = 0)",
            "此时 child 严格等于 0！",
            "直接做 `selfOff / child` 会算出 0 / 0 = NaN 炸全题！",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "NaN 一旦出现，最终答案直接打印 nan 0 分！", tone="pink", size=15.0)
    with s.group("s26-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "对", "物理直觉 + 零误差特判", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "child == 0 意味着儿子 v **本来就 100% 通电**！",
            "那么无论父亲 u 是否通电，v 的总概率早就是 1！",
            "所以 `if (child < Eps) up[v] = 1.0;`（任意值皆可）",
            "最终 `down[v] * up[v] = 0 * 1 = 0`，1 - 0 = 1.0 精确！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "也可以用前后缀积避免除法，但特判更短更稳！", tone="mint", size=14.5)
    C.add_callout(s, "s26-call", 64, 594, 1152, 54, "写完 `p4284_charger.cpp` 必测样例：边权 100%，某点自电 100%（就是我们刚才验过的样本）！", tone="mint", size=18.0)
    save_slide(s, 26, "p4284_zerodiv")


def _s27_p4284_code1() -> None:
    add_code_slide(
        27, "代码精讲 · p4284_charger.cpp (1/3)", "dfs1 自底向上求子树不通电概率 down[]（L11-23）",
        "p4284_code_1", P4284_CODE, "p4284_charger.cpp", 11, 23, [13, 20, 21],
        "核心两行", [
            "初始 down[u] = 1.0 - q[u]（自己没电）",
            "逐个累乘 (1.0 - w + w * down[v])",
            "所有事件独立直接连乘",
        ],
        "复杂度", "整遍 DFS 仅访问每条边一次，严格 O(n)！",
        "用 `pair<int, double>` 存邻居与导电概率，代码清爽易读。", "sky",
    )


def _s28_p4284_code2() -> None:
    add_code_slide(
        28, "代码精讲 · p4284_charger.cpp (2/3)", "dfs2 换根剥离 + 除零特判（L24-39）",
        "p4284_code_2", P4284_CODE, "p4284_charger.cpp", 24, 39, [31, 32, 33, 34, 37, 38],
        "核心四行", [
            "selfOff = up[u] * down[u]（u 全不通电）",
            "child = 1 - w + w * down[v]",
            "child < Eps 时直接 up[v] = 1.0",
            "否则 rest = selfOff / child",
        ],
        "注意顺序", "必须先算出 up[v]，再递归调用 `dfs2(v, u)`！",
        "为什么不用担心 `selfOff / child` 算错？因为 v 刚好只是 u 众多独立邻居中的 1 个。", "mint",
    )


def _s29_p4284_code3() -> None:
    add_dual_code_slide(
        29, "代码精讲 · p4284_charger.cpp (3/3)", "读入百分数、初始化 up[1] 与汇总答案",
        "p4284_code_3", P4284_CODE, "p4284_charger.cpp",
        47, 61, [52, 53, 61],
        61, 71, [63, 64, 67, 69],
        "输出 6 位小数 `fixed << setprecision(6)`，n = 5×10^{5} 建议关同步流。", "violet",
    )


def _s30_p4284_trace() -> None:
    s = make_slide(30, "样例手推 · 洛谷 P4284", "3 点树：1 连 2(50%)、1 连 3(50%)，仅 1 自电 50%")
    with s.group("s30-tbl", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 286,
            headers=["节点 i", "down[i]（子树不通）", "up[i]（子树外不通）", "P(i 通电) = 1 - d·u"],
            rows=[
                ["1（根）", "0.5 × 1 × 1 = 0.5", "1.0", "1 - 0.5 = 0.50"],
                ["2（叶）", "1.0（自身 0%）", "1 - 0.5 + 0.5×0.5 = 0.75", "1 - 0.75 = 0.25"],
                ["3（叶）", "1.0（自身 0%）", "1 - 0.5 + 0.5×0.5 = 0.75", "1 - 0.75 = 0.25"],
            ],
            col_widths=[180, 320, 340, 312],
            row_tones=["sky", "mint", "violet"],
        )
    with s.group("s30-bot", bounds=Rect(64, 462, 1152, 108)) as g:
        C.add_card_in(g, 64, 462, 1152, 108, tone="mint", radius=16)
        C.add_rich_text_in(g, 88, 480, 1104, "最终期望总数：", size=18.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 514, 1104, "0.50 + 0.25 + 0.25 = 1.000000（与刚才 g++-15 实测输出完全一致！）", size=17.5, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s30-call", 64, 594, 1152, 54, "验证技巧：对称节点 2 和 3 的概率必须严格相等，手推时顺手检查对称性！", tone="mint", size=18.0)
    save_slide(s, 30, "p4284_trace")


def _s31_markov_stopping() -> None:
    s = make_slide(31, "思维拓展 · 马氏链与停时", "碰到“直到出现某模式就停”的题，也可以列期望方程")
    with s.group("s31-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "无记忆性", "sky", "马氏链只看当前状态，不管过去怎么走到这里——这正是设 E[u] 为未知数的合法前提！"),
            ("2", "连续抛硬币", "mint", "求第一次出现连续 k 个正面的期望次数：按已匹配前缀 0..k 建链，列出仅 k+1 条线性方程！"),
            ("3", "停时直觉", "violet", "状态走到终止集就立刻吸收停止（E[stop] = 0），其余状态贡献 +1 步转移。"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.0, color=C.TEXT, leading=1.48)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["状态无后效", "自动机建链", "吸收态=0"][i], tone=tone, size=14.5)
    C.add_callout(s, "s31-call", 64, 594, 1152, 54, "提示：连续抛硬币出现某串还可以用 KMP 自动机建状态转移图，甚至推导出闭式解！", tone="violet", size=18.0)
    save_slide(s, 31, "markov_stopping")


def _s32_model_table() -> None:
    s = make_slide(32, "选型总表 · 概率期望四大路线", "看到期望题，0.5 秒对号入座")
    with s.group("s32-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题目结构特征", "首选武器", "时间复杂度", "典型例题"],
            rows=[
                ["转移无环（DAG / 序列）", "逆序期望 DP", "O(V + E)", "洛谷 P1850 换教室"],
                ["可拆成独立指标变量", "期望线性性 sum  E[X_{i}]", "O(n)", "洛谷 P1297 单选错位"],
                ["一般有环图（n <= 500）", "列方程 + 高斯消元", "O(n^{3})", "洛谷 P3232 游走"],
                ["树上随机游走（n <= 10^{5}）", "待定系数两遍 DFS", "O(n)", "treeWalk / CF 1823F"],
                ["树上独立事件至少一个", "反面转化 + 换根 DP", "O(n)", "洛谷 P4284 概率充电器"],
            ],
            col_widths=[300, 290, 200, 362],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s32-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "终极心法：先试期望线性性拆解，拆不开看有没有环，有环再上消元！", tone="sky", size=15.5)
    C.add_callout(s, "s32-call", 64, 594, 1152, 54, "本表直接打通了第 46 讲（期望基础）与第 70 讲（有环消元与换根）！", tone="sky", size=18.0)
    save_slide(s, 32, "model_table")


def _s33_pitfalls_1() -> None:
    s = make_slide(33, "避坑指南 · 高斯消元红线 (1/2)", "写 P3232 等有环期望题最容易栽的三大坑")
    with s.group("s33-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("1", "忘记跳过终点 n", [
                ("触发原因", "照抄普通邻居循环", "slate"),
                ("错误写法", "mat[u][v] -= 1.0/deg[v]", "pink"),
                ("正确写法", "if (v != n) mat[u][v] -= ...", "mint"),
                ("自检口诀", "到达终点不再出发", "sky"),
            ], "pink"),
            ("2", "起点右侧忘记 +1", [
                ("触发原因", "只写了邻居转移项", "slate"),
                ("错误写法", "mat[1][sz+1] = 0.0;", "pink"),
                ("正确写法", "mat[1][sz+1] = 1.0;", "mint"),
                ("自检口诀", "起点第 0 步已访问", "sky"),
            ], "amber"),
            ("3", "不选列主元导致误差炸", [
                ("触发原因", "省事直接拿 mat[i][i]", "slate"),
                ("错误写法", "div = mat[i][i];", "pink"),
                ("正确写法", "挑 fabs 最大行 swap", "mint"),
                ("自检口诀", "浮点消元必选主元", "sky"),
            ], "pink"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s33-call", 64, 594, 1152, 54, "写完 P3232 立刻拿 3 点完全图验证：结果必须恰好是 3.333！", tone="pink", size=18.0)
    save_slide(s, 33, "pitfalls_1")


def _s34_pitfalls_2() -> None:
    s = make_slide(34, "避坑指南 · 树上概率红线 (2/2)", "写树上消元与换根概率 DP 的三大坑")
    with s.group("s34-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("4", "P4284 除零输出 NaN", [
                ("触发原因", "某儿子 w=1 且 down=0", "slate"),
                ("错误写法", "rest = selfOff / child;", "pink"),
                ("正确写法", "if (child < Eps) up[v]=1", "mint"),
                ("自检口诀", "除法之前必查 Eps", "sky"),
            ], "violet"),
            ("5", "树上度数少算父边", [
                ("触发原因", "把 deg 写成儿子个数", "slate"),
                ("错误写法", "deg = childCount;", "pink"),
                ("正确写法", "deg = adj[u].size();", "mint"),
                ("自检口诀", "总度数含向上父边", "sky"),
            ], "sky"),
            ("6", "整数百分数忘除 100.0", [
                ("触发原因", "整数除法截断成 0", "slate"),
                ("错误写法", "double w = p / 100;", "pink"),
                ("正确写法", "double w = p / 100.0;", "mint"),
                ("自检口诀", "加 .0 保浮点除", "sky"),
            ], "violet"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s34-call", 64, 594, 1152, 54, "一个细节就能救命：C++ 中 `50 / 100` 等于 `0`，必须写 `50 / 100.0`！", tone="sky", size=18.0)
    save_slide(s, 34, "pitfalls_2")


def _s35_quiz() -> None:
    s = make_slide(35, "课堂快检 · 当堂巩固", "4 道期望与消元直觉题，秒答检验掌握")
    with s.group("s35-q", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "P3232 为什么终点 n 的贡献是 0？", "pink", "走到 n 就立即结束游戏，不会再从 n 踏出任何一步，所以任何相邻边都吃不到 n 的流出。"),
            ("2", "树上叶子节点的 (k, b) 是多少？", "mint", "deg = 1 且无儿子（sumK = sumB = 0），故 k = 1, b = 1，即 f[leaf] = f[fa] + 1。"),
            ("3", "P4284 根结点的 up[1] 初值是什么？", "sky", "1.0！因为根没有上方节点，来自上方的概率是 0，即“不通电概率”为 1.0。"),
            ("4", "概率 DP 的期望可以用 int 吗？", "amber", "不行，期望值普遍是小数（如 10/3 = 3.333），需全程使用 double / long double。"),
        ]
        for i, (num, q, tone, ans) in enumerate(items):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, q, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, y + 8, 522, ans, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, "吃透原理 · 告别背公式", tone=tone, size=14.0)
    C.add_callout(s, "s35-call", 64, 594, 1152, 54, "答对全部 4 题，说明你已经打通了从“无环 DP”到“有环方程组”的全部关卡！", tone="mint", size=18.0)
    save_slide(s, 35, "quiz")


def _s36_homework() -> None:
    s = make_slide(36, "课后演练 · 梯度习题", "把期望 DP 与线性消元练成看家本领")
    with s.group("s36-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题号 / 平台", "题目名称", "核心建模 / 考点", "难度"],
            rows=[
                ["洛谷 P3232", "游走", "一般图期望方程 + 高斯消元 + 贪心", "★★★★"],
                ["洛谷 P4284", "概率充电器", "反面转化 + 换根概率 DP + 除零特判", "★★★★"],
                ["洛谷 P6835", "线形生物", "链上带返祖边期望前缀和优化", "★★★"],
                ["CF 1823F", "Random Walk", "树上随机游走 O(n) 待定系数实战", "★★★★"],
                ["洛谷 P2973", "赶小猪", "带吸收概率的随机游走高斯消元", "★★★★"],
            ],
            col_widths=[180, 300, 500, 172],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s36-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "推荐顺序：先独立 AC P3232 与 P4284，再挑战 CF 1823F 与 P6835！", tone="sky", size=15.5)
    C.add_callout(s, "s36-call", 64, 594, 1152, 54, "小提示：做期望题时多用手算 2~3 个点的小样例验证方程正负号，准确率 100%！", tone="sky", size=18.0)
    save_slide(s, 36, "homework")


def build_part3() -> None:
    _s25_p4284_formula()
    _s26_p4284_zerodiv()
    _s27_p4284_code1()
    _s28_p4284_code2()
    _s29_p4284_code3()
    _s30_p4284_trace()
    _s31_markov_stopping()
    _s32_model_table()
    _s33_pitfalls_1()
    _s34_pitfalls_2()
    _s35_quiz()
    _s36_homework()
