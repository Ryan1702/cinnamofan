"""Lecture 70 Part 2 (slides 13-24): p3232 code & tree random walk O(n) linear elimination."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import P3232_CODE, TREE_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s13_p3232_code1() -> None:
    add_code_slide(
        13, "代码精讲 · p3232_walk.cpp (1/3)", "列主元高斯-约当消元（L12-27）",
        "p3232_code_1", P3232_CODE, "p3232_walk.cpp", 12, 27, [16, 18, 20, 22, 23],
        "实现细节", [
            "选绝对值最大行作为主元 piv",
            "swap(mat[i], mat[piv]) 整行交换",
            "整行除以主元 div，归一化为 1",
        ],
        "零除安全", "连通图保证矩阵满秩，每列主元 div 绝对不会是 0！",
        "这一段 gauss() 直接复用第 60 讲的标准模板，无需任何改动。", "sky",
    )


def _s14_p3232_code2() -> None:
    add_code_slide(
        14, "代码精讲 · p3232_walk.cpp (2/3)", "构造点期望矩阵 mat[1..sz][1..sz+1]（L51-65）",
        "p3232_code_2", P3232_CODE, "p3232_walk.cpp", 51, 65, [51, 54, 58, 59, 61, 64],
        "关键三行", [
            "sz = n - 1，跳过终点 n",
            "v != n 时 mat[u][v] -= 1.0 / deg[v]",
            "u == 1 时右侧增广列 mat[u][sz+1] = 1.0",
        ],
        "边界提示", "mat 数组要至少开到 Maxn × (Maxn + 2) 以容纳增广列。",
        "写完建矩阵后，可以用 3 点完全图样例手算对照 mat 的前 2 行！", "mint",
    )


def _s15_p3232_code3() -> None:
    add_code_slide(
        15, "代码精讲 · p3232_walk.cpp (3/3)", "计算边期望 + 降序贪心分配编号（L66-81）",
        "p3232_code_3", P3232_CODE, "p3232_walk.cpp", 66, 81, [70, 72, 76, 79, 80],
        "核心逻辑", [
            "两端点分别判 != n 后累加 val/deg",
            "greater<double>() 降序排序",
            "期望最大的边配编号 1，最小配 m",
        ],
        "输出精度", "题目要求保留 3 位小数，用 fixed << setprecision(3)。",
        "样例 3 点完全图实测输出：3.333（与手推 10/3 完全一致）！", "violet",
    )


def _s16_tree_walk_intro() -> None:
    s = make_slide(16, "降维神技 · 树上随机游走", "如果图是一棵树，根本不用 O(n^{3}) 高斯消元！")
    with s.group("s16-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "问题定义（经典母题）", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "给定一棵 n <= 10^{5} 的树与指定终点 root",
            "从节点 u 出发，等概率随机走到它的某个邻居",
            "求：从每个点 u 出发，**第一次到达 root** 的期望步数 f[u]",
            "显然 f[root] = 0",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "n = 10^{5}：高斯消元直接 10^{15} 爆炸！", tone="pink", size=14.5)
    with s.group("s16-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "树结构的神奇礼物：待定系数法", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "树上每个非根节点 u 的方程，只涉及父亲 fa 和儿子 v",
            "从叶子开始，f[leaf] = 1 + f[fa]（严格线性！）",
            "数学归纳：每个点都能写成 `f[u] = k[u] * f[fa] + b[u]`",
            "从根到叶再跑第 2 遍 DFS，直接把 f[u] 全算出来！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "复杂度从 O(n^{3}) 暴降到 O(n)！", tone="mint", size=15.0)
    C.add_callout(s, "s16-call", 64, 594, 1152, 54, "本质：树上待定系数法就是利用树形拓扑序进行的“无矩阵版高斯消元”！", tone="mint", size=18.0)
    save_slide(s, 16, "tree_walk_intro")


def _s17_tree_derivation() -> None:
    s = make_slide(17, "严谨推导 · 待定系数消元", "5 行初中代数，把儿子变量 v 彻底消成父亲变量 fa！")
    rows = [
        (r"f_{u} = 1 + (f_{p} + \sum f_{v}) / d", "1. 等概率走一步：1 父 + 所有儿子", "sky"),
        (r"d \cdot f_{u} = d + f_{p} + S_{k} f_{u} + S_{b}", "2. 代入归纳假设 f_{v} = k_{v} f_{u} + b_{v}", "violet"),
        (r"(d - S_{k}) f_{u} = f_{p} + (d + S_{b})", "3. 把含 f_{u} 项合并到等号左边", "mint"),
        (r"k_{u} = \frac{1}{d - S_{k}}, \quad b_{u} = \frac{d + S_{b}}{d - S_{k}}", "4. 同除 denom = d - S_{k} 得递推！", "amber"),
    ]
    with s.group("s17-bg", bounds=Rect(64, 152, 1152, 418)) as g:
        for i, (_, note, tone) in enumerate(rows):
            y = 152 + i * 106
            C.add_card_in(g, 64, y, 700, 92, tone="white", radius=14, accent_left=C.TONES[tone]["strong"])
            C.add_card_in(g, 782, y, 434, 92, tone=tone, radius=14)
            C.add_rich_text_in(g, 804, y + 8, 390, note, size=18.0, bold=True, color=C.TONES[tone]["text"], valign="middle", box_h=76, leading=1.25)
    for i, (tex, _, _) in enumerate(rows):
        y = 152 + i * 106
        C.add_formula(s, f"s17-f{i}", tex, 84, y + 6, 660, 80, size=20.0 if i < 3 else 18.5)
    C.add_callout(s, "s17-call", 64, 594, 1152, 54, "检验叶子节点：d = 1, S_{k} = 0, S_{b} = 0 → k = 1, b = 1 → f[leaf] = f[fa] + 1，完美！", tone="mint", size=18.0)
    save_slide(s, 17, "tree_derivation")


def _s18_tree_elim_visual() -> None:
    s = make_slide(18, "流程可视化 · 两遍 DFS", "第 1 遍自底向上消元算 (k, b)，第 2 遍自顶向下回代 f[]")
    with s.group("s18-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=SKY)
        C.add_chip_in(g, 88, 174, 512, 36, "DFS 1（后序）：叶子 → 根，消去儿子未知数", tone="sky", size=16.0)
        C.add_graph_node_in(g, 344, 260, 22, "r", tone="amber", size=17.5)
        C.add_graph_node_in(g, 240, 360, 22, "u", tone="sky", size=17.5)
        C.add_graph_node_in(g, 448, 360, 22, "w", tone="sky", size=17.5)
        C.add_graph_node_in(g, 240, 456, 22, "v", tone="mint", size=17.5)
        C.add_arrow_in(g, 240, 430, 240, 386, color=SKY, width=3.0)
        C.add_arrow_in(g, 260, 342, 326, 278, color=SKY, width=3.0)
        C.add_arrow_in(g, 428, 342, 362, 278, color=SKY, width=3.0)
        C.add_chip_in(g, 88, 514, 512, 36, "上传 (k[v], b[v]) → 算出 (k[u], b[u])", tone="sky", size=16.0)
    with s.group("s18-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_chip_in(g, 672, 174, 520, 36, "DFS 2（先序）：根 → 叶子，代入 f[root] = 0", tone="mint", size=16.0)
        C.add_graph_node_in(g, 932, 260, 22, "r", tone="amber", size=17.5)
        C.add_graph_node_in(g, 828, 360, 22, "u", tone="mint", size=17.5)
        C.add_graph_node_in(g, 1036, 360, 22, "w", tone="mint", size=17.5)
        C.add_graph_node_in(g, 828, 456, 22, "v", tone="violet", size=17.5)
        C.add_arrow_in(g, 914, 278, 848, 342, color=MINT, width=3.0)
        C.add_arrow_in(g, 950, 278, 1016, 342, color=MINT, width=3.0)
        C.add_arrow_in(g, 828, 386, 828, 430, color=MINT, width=3.0)
        C.add_chip_in(g, 672, 514, 520, 36, "下推：f[u] = k[u] * f[fa] + b[u] 秒出答案！", tone="mint", size=16.0)
    C.add_callout(s, "s18-call", 64, 594, 1152, 54, "为什么分母 denom = deg - sumK 一定 > 0？因为每个非根子树 0 < k[v] <= 1，且至少有一条父边！", tone="violet", size=18.0)
    save_slide(s, 18, "tree_elim_visual")


def _s19_tree_code1() -> None:
    add_code_slide(
        19, "代码精讲 · tree_walk_dp.cpp (1/2)", "dfs1 自底向上消元计算 k[u], b[u]（L9-24）",
        "tree_code_1", TREE_CODE, "tree_walk_dp.cpp", 9, 24, [11, 12, 19, 20, 22, 23, 24],
        "核心三行", [
            "deg 是 u 在无根树里的总度数（含父边）",
            "denom = deg - sumK 严格 > 0",
            "k[u] = 1/denom, b[u] = (deg+sumB)/denom",
        ],
        "根的 k[root] 呢？", "dfs2 中直接设 f[root] = 0.0，根本不会读取 k[root] 和 b[root]！",
        "仅 16 行代码，就把 O(n^{3}) 方程组压缩成了毫秒级 O(n) 树形 DP。", "sky",
    )


def _s20_tree_code2() -> None:
    add_code_slide(
        20, "代码精讲 · tree_walk_dp.cpp (2/2)", "dfs2 自顶向下回代所有节点期望步数（L26-39）",
        "tree_code_2", TREE_CODE, "tree_walk_dp.cpp", 26, 39, [28, 29, 31, 37],
        "回代步骤", [
            "根结点边界：f[root] = 0.0",
            "其余点：f[u] = k[u] * f[fa] + b[u]",
            "递归向所有儿子传播",
        ],
        "样例验证", "3 点链 1-2-3 以 2 为根：输出 `1.000000 0.000000 1.000000`！",
        "如果题目要求对**任意点到任意点**求期望，只需套用树上距离或倍增 LCA 即可！", "mint",
    )


def _s21_tree_vs_gauss() -> None:
    s = make_slide(21, "对比总结 · 一般图 vs 树", "为什么见到“树上随机游走”绝对不能傻傻高斯消元？")
    with s.group("s21-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["方法", "时间复杂度", "空间复杂度", "支持最大 n", "适用拓扑"],
            rows=[
                ["高斯-约当消元", "O(n^{3})", "O(n^{2})", "n <= 500", "任意一般有向/无向图"],
                ["待定系数两遍 DFS", "O(n)", "O(n)", "n <= 5 × 10^{5}", "树（及基环树特化！）"],
            ],
            col_widths=[260, 190, 190, 210, 302],
            row_tones=["amber", "mint"],
        )
    with s.group("s21-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="violet", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "进阶延伸：如果是“基环树”上的随机游走？", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 506, 1104, "每棵挂在环上的子树先用 O(n) 待定系数压成 1 条关于环点 x 的方程，再对环上点单独消元！", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s21-call", 64, 594, 1152, 54, "树上待定系数法的通用性极强：加边权、加传送门、改概率分布，只需微调分子分母！", tone="violet", size=18.0)
    save_slide(s, 21, "tree_vs_gauss")


def _s22_tree_3node_trace() -> None:
    s = make_slide(22, "样例手推 · 3 点链 1-2-3", "以 1 为根（目标到达 1），手算 f[2] 与 f[3]")
    with s.group("s22-tbl", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 286,
            headers=["阶段", "节点 u", "度数 deg", "sumK / sumB", "算得 k[u], b[u] / f[u]"],
            rows=[
                ["DFS 1 (叶)", "3", "1", "0 / 0", "k[3] = 1, b[3] = 1"],
                ["DFS 1 (中)", "2", "2", "1 / 1", "denom = 1 → k[2] = 1, b[2] = 3"],
                ["DFS 2 (根)", "1", "-", "-", "f[1] = 0"],
                ["DFS 2 (中)", "2", "-", "-", "f[2] = 1×0 + 3 = 3"],
                ["DFS 2 (叶)", "3", "-", "-", "f[3] = 1×3 + 1 = 4"],
            ],
            col_widths=[180, 140, 150, 220, 462],
            row_tones=["sky", "sky", "mint", "mint", "violet"],
        )
    with s.group("s22-bot", bounds=Rect(64, 462, 1152, 108)) as g:
        C.add_card_in(g, 64, 462, 1152, 108, tone="mint", radius=16)
        C.add_rich_text_in(g, 88, 480, 1104, "直觉验证（经典常识）：", size=18.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 514, 1104, "在长度为 L 的链上从 1 走到另一端 L 的期望步数是 (L - 1)^{2}！这里 L = 3，(3-1)^{2} = 4，分毫不差！", size=17.5, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s22-call", 64, 594, 1152, 54, "看到“从 2 出发到 1 需要 3 步”别惊讶——因为有 1/2 概率先误走到 3 再绕回来！", tone="sky", size=18.0)
    save_slide(s, 22, "tree_3node_trace")


def _s23_part2_recap() -> None:
    s = make_slide(23, "阶段小结 · 过渡", "下一站：树上换根概率期望（洛谷 P4284 概率充电器）")
    with s.group("s23-cards", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "正着算太难！", "pink", "一个元件可能被自己、左子树、右子树、父亲同时供电，正面容斥写到天亮！"),
            ("2", "正难则反转化", "mint", "P(至少 1 个来源通电) = 1 - P(自己不通电) × prod  P(每个邻边不送电)！"),
            ("3", "两遍 DFS 换根", "sky", "DFS 1 算子树内不通电 down[u]；DFS 2 算子树外不通电 up[v]，答案 = sum (1 - down[i]·up[i])！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["正面容斥爆炸", "反面连乘超爽", "两遍 DFS 通关"][i], tone=tone, size=14.5)
    C.add_callout(s, "s23-call", 64, 594, 1152, 54, "记法：只要出现“至少一个独立事件发生”，条件反射改成 `1 - 全部不发生`！", tone="mint", size=18.0)
    save_slide(s, 23, "part2_recap")


def _s24_p4284_stmt() -> None:
    s = make_slide(24, "换根概率 DP · 洛谷 P4284", "《概率充电器》：求最终通电元件个数的期望")
    with s.group("s24-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "题目要素", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "n <= 5 × 10^{5} 个元件连成一棵树",
            "每个元件自身直接通电的概率为 q[i]（百分数输入）",
            "每条导线导电的概率为 w（百分数输入）",
            "所有事件独立，求最终通电元件个数的期望值",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "期望线性性：总期望 = sum  P(元件 i 最终通电)", tone="sky", size=14.5)
    with s.group("s24-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "单条边“不通电”概率怎么写？", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "边 (u, v) 不给 u 传电，有且仅有两种互斥可能：",
            "① 导线本身断了：概率 1 - w",
            "② 导线通了，但 v 没电：概率 w × off[v]",
            "合起来：`1 - w + w * off[v]`（记住这个因子！）",
        ], size=17.5, bullet_color=VIO, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "核心因子：child = 1 - w + w * down[v]", tone="violet", size=15.0)
    C.add_callout(s, "s24-call", 64, 594, 1152, 54, "输入陷阱：所有概率以 0..100 的整数百分数给出，读入后务必除以 `100.0`！", tone="amber", size=18.0)
    save_slide(s, 24, "p4284_stmt")


def build_part2() -> None:
    _s13_p3232_code1()
    _s14_p3232_code2()
    _s15_p3232_code3()
    _s16_tree_walk_intro()
    _s17_tree_derivation()
    _s18_tree_elim_visual()
    _s19_tree_code1()
    _s20_tree_code2()
    _s21_tree_vs_gauss()
    _s22_tree_3node_trace()
    _s23_part2_recap()
    _s24_p4284_stmt()
