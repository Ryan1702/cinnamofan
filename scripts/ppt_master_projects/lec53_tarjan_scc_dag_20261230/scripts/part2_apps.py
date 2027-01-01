"""Lecture 53 Part 2 (Slides 17-28): P2341 Code, Kosaraju, SCC Applications, Multi-Test & Stack Overflow."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s17_p2341_c1() -> None:
    M.add_code_slide(
        17, "06 · 母题二：P2341", "P2341 代码 (1/2)：Tarjan 统计每个 SCC 的 siz[]", "p2341_c1",
        M.P2341_CODE, "p2341.cpp", 24, 37, [26, 30, 31, 32],
        "只改 1 行代码！",
        [
            "和 P3387 相比，无需累加点权 `val[]`。",
            "弹栈时改为统计分量大小：**`siz[sccCnt]++;`**。",
            "记住 `if (x == u) break;` 保证根 `u` 也被计数！",
        ],
        "无需显式建新图",
        "P2341 只关心每个 SCC 的**出度是否为 0**，所以连 `dag[]` 邻接表都不用开，直接统计 `outDeg[]`！",
        "学会复用同一份 Tarjan 骨架，换个统计量就能秒杀新题！",
        "sky",
    )


def _s18_p2341_c2() -> None:
    M.add_code_slide(
        18, "06 · 母题二：P2341", "P2341 代码 (2/2)：统计 outDeg[] 并判唯一汇点", "p2341_c2",
        M.P2341_CODE, "p2341.cpp", 49, 64, [54, 55, 58, 63],
        "判唯一零出度 SCC",
        [
            "遍历原图所有边 `(u, v)`：若 `scc[u] != scc[v]`，`outDeg[scc[u]]++`。",
            "统计 `outDeg[i] == 0` 的分量个数 `zeroCnt`。",
            "恰有 **`zeroCnt == 1`** 时输出 `siz[i]`，否则输出 `0`！",
        ],
        "自测结果",
        "样例 `3 3 / 1 2 / 2 1 / 2 3` 精确输出 `1`，`g++-15 -Wall -Wextra -Werror` 零警告！",
        "如果图本来就是一个强连通分量（`sccCnt == 1`），`outDeg[1]==0` → 正确输出 `n`！",
        "mint",
    )


def _s19_kosaraju() -> None:
    s = M.make_slide(19, "07 · 备选算法", "Kosaraju 双 DFS：不用 low 数组也能求 SCC！")
    with s.group("s19-l", bounds=Rect(64, 156, 568, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 568, 412, "法", "两遍 DFS + 反图（思维极简！）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_flow_node_in(g, 92, 240, 224, 62, "① 原图 DFS 后序", subtitle="记录完成顺序 order[]", tone="sky", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 320, 271, 372, 271, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 376, 240, 228, 62, "② 反图倒序 DFS", subtitle="每轮搜出 1 个 SCC", tone="mint", title_size=16.0, sub_size=14.0)
        C.add_bullets_in(g, 88, 336, 520, [
            "第 2 遍按 **`order[]` 从后往前**在反图 `rg[]` 上 DFS。",
            "每次搜出的连通块就是一个**完整 SCC**，且编号顺序为**正拓扑序**！",
            "**神奇优势**：在稠密图 / `bitset` 加速时，Kosaraju 可以做到 **`O(n^2 / w)`**！",
        ], size=16.2, bullet_color=C.TONES["violet"]["strong"], space_after=14)

    with s.group("s19-r", bounds=Rect(656, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 656, 156, 560, 412, "比", "Tarjan vs Kosaraju 选型对比", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 678, by + 10, 516, 236,
            headers=["对比项", "Tarjan (主力)", "Kosaraju (备选)"],
            rows=[
                ["DFS 次数", "仅 1 次", "2 次（需建反图）"],
                ["空间开销", "小（无需反图）", "需双倍边表"],
                ["缩点编号", "逆拓扑序", "正拓扑序"],
                ["bitset 加速", "不支持", "极强 O(n^2/w)"],
            ],
            col_widths=[160, 178, 178],
            header_size=16.0, cell_size=15.4,
            aligns=["center"] * 3,
            row_tones=["sky", "mint", "violet", "amber"],
        )
        C.add_rich_text_in(g, 678, 502, 516, "常规竞赛首选 **Tarjan**；遇到 `bitset` 稠密图上 **Kosaraju**！", size=15.6, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)

    C.add_callout(s, "s19-call", 64, 594, 1152, 58, "牢记：**Kosaraju 在 CF bitset 压位图论题里是神技**，平时常规题一律优先 Tarjan！", tone="violet", size=18.0)
    M.save_slide(s, 19, "kosaraju")


def _s20_scc_apps() -> None:
    s = M.make_slide(20, "07 · 经典模型", "缩点后 DAG 上的 4 大高频套路")
    items = [
        ("1", "最长/最短路 DP", "sky", "如 P3387：每个 SCC 权值相加或取 max，沿 `sccCnt → 1` 刷表求最值。"),
        ("2", "最少加几条边变强连通", "mint", "统计 DAG 中零入度点数 `in0` 与零出度点数 `out0`，答案 = **`max(in0, out0)`**（特判 `sccCnt == 1` 输出 `0`！）。"),
        ("3", "零出度汇点 / 零入度源点", "violet", "如 P2341 受欢迎的牛：找唯一能被所有点到达的汇点 `outDeg == 0`。"),
        ("4", "2-SAT 布尔约束判定", "amber", "见第 54 讲：拆点 `2n` 后用 `scc[i] == scc[i+n]` 判无解！"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s20-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=17.4, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s20-call", 64, 594, 1152, 58, "特别牢记公式 2：**`sccCnt == 1` 时必须输出 `0`**，否则 `max(1, 1)` 会误输出 `1`！", tone="mint", size=18.0)
    M.save_slide(s, 20, "scc_apps")


def _s21_add_edges_viz() -> None:
    s = M.make_slide(21, "07 · 经典结论图解", "最少加几条边把 DAG 变成强连通？（max(in0, out0)）")
    with s.group("s21-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "图", "把每个汇点连回一个源点形成大闭环！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "S1": (196, 286, "1", "sky"),
            "S2": (196, 404, "2", "sky"),
            "T1": (492, 286, "3", "amber"),
            "T2": (492, 404, "4", "amber"),
            "T3": (344, 456, "5", "amber"),
        }
        edges = [
            ("S1", "T1", C.PRIMARY, 3.0, None, True),
            ("S1", "T2", C.PRIMARY, 3.0, None, True),
            ("S2", "T3", C.PRIMARY, 3.0, None, True),
            ("T1", "S2", C.TONES["mint"]["strong"], 3.4, "6,4", True),
            ("T2", "S1", C.TONES["mint"]["strong"], 3.4, "6,4", True),
            ("T3", "S1", C.TONES["mint"]["strong"], 3.4, "6,4", True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 88, 502, 512, "底色：蓝=零入度源点(`in0=2`) · 橙=零出度汇点(`out0=3`)", size=14.8, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s21-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "证", "上下界夹逼一步证明", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 676, by + 12, 516, [
            "每个零入度源点至少需 **1 条新入边**；每个零出度汇点至少需 **1 条新出边**。",
            "因此下界至少为 `max(in0, out0)`（`sccCnt >= 2` 时）。",
            "把 `T[i]` 交叉连回 `S[i]` 可恰好达到该下界！",
        ], size=16.6, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 696, 434, 476, 102, tone="mint", radius=14)

    C.add_formula(
        s, "s21-dag-f",
        r"\mathrm{ans} = \begin{cases} 0 & (\mathrm{sccCnt} = 1) \\ \max(\mathrm{in}_0,\; \mathrm{out}_0) & (\mathrm{sccCnt} \ge 2) \end{cases}",
        708, 437, 452, 96, size=17.2, color=C.TONES["mint"]["text"], align="center",
        preview_text="ans = 0 (sccCnt=1) else max(in0, out0)",
    )
    C.add_callout(s, "s21-call", 64, 594, 1152, 58, "经典原题：洛谷 **P2746《校园网 Network of Schools》**，第一问输出 `in0`，第二问输出本公式！", tone="mint", size=18.0)
    M.save_slide(s, 21, "add_edges_viz")


def _s22_dedup_edges() -> None:
    s = M.make_slide(22, "07 · 工程细节", "缩点建 DAG 时：什么时候必须去重重边？")
    with s.group("s22-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "免", "可以不去重重边的题型", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 88, by + 16, 512, [
            "**最长路 / 最短路 DP**（如 P3387）：`max(dp[v], dp[u] + val[v])` 重复松弛结果不变。",
            "**判零出度 / 零入度**（如 P2341）：`outDeg[u] == 0` 只看是否 `> 0`，不受重边影响。",
            "**可达性统计**（`bitset` 或 `bool`）：`or` 运算幂等。",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=16)
    with s.group("s22-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "必", "必须去重重边的题型！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "**统计 DAG 路径条数 / 方案数**（重边会导致方案数翻倍！）。",
            "**精确判断入度 / 出度数值**（如 Kahn 拓扑排序计数前务必去重，或每条边直接 `in[v]++` 与边表同步！）。",
            "**去重写法**：收集所有 `(scc[u], scc[v])` 后 `sort` + `unique`。",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=16)
        M.pill_tag(g, 934, 488, 444, 38, "技巧：用 pair<int,int> 存边再 sort + unique", tone="pink", size=15.0)
    C.add_callout(s, "s22-call", 64, 594, 1152, 58, "最稳习惯：**需要去重时直接用 `vector<pair<int,int>> e; sort + unique` 只要 3 行！**", tone="amber", size=18.0)
    M.save_slide(s, 22, "dedup_edges")


def _s23_multi_test() -> None:
    s = M.make_slide(23, "08 · 工程避坑", "多测清空清单：Tarjan SCC 漏清一个数组就 WA！")
    with s.group("s23-t", bounds=Rect(64, 160, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 344,
            headers=["变量 / 数组", "每组测试前重置为", "忘记清空的灾难"],
            rows=[
                ["dfn[1..n], low[1..n], clk", "0（全部归零）", "上组 dfn 残留导致新节点被跳过"],
                ["top, inStk[1..n]", "top = 0; inStk[i] = false;", "误以为上组残点仍在栈里"],
                ["sccCnt, scc[1..n]", "sccCnt = 0; scc[i] = 0;", "编号越界或新旧 SCC 混在一起"],
                ["val[1..n], dp[1..n], dag[1..n]", "清零 / clear()", "超级点权与 DP 值累加爆炸"],
            ],
            col_widths=[340, 340, 472],
            header_size=18.0, cell_size=16.2,
            aligns=["center"] * 3,
            row_tones=["sky", "mint", "violet", "pink"],
        )
    C.add_callout(s, "s23-call", 64, 536, 1152, 62, "多测题严禁 `memset` 整个 `Maxn` 数组，务必**按 `1..n` 循环清空**防 TLE！", tone="pink", size=18.0)
    M.save_slide(s, 23, "multi_test")


def _s24_stack_size() -> None:
    s = M.make_slide(24, "08 · 工程避坑", "防爆栈指南：10^{5} 长链上递归 Tarjan 会 MLE/RE 吗？")
    with s.group("s24-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "险", "什么时候会爆系统递归栈？", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 16, 512, [
            "Windows 本地默认栈空间只有 **1 MB ~ 8 MB**，一条 `10^{5}` 链直接 RE！",
            "Linux 评测机（洛谷/CF/ICPC）通常将栈限额设为与**内存限制相同**（如 256 MB），一般够用。",
            "但 `n = 10^{6}` 且空间紧张时，深递归依然有爆栈风险！",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=16)
    with s.group("s24-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "解", "3 种零风险防爆栈方案", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "**本地编译开栈**：`g++ -Wl,--stack,268435456`（macOS/Linux 用 `ulimit -s unlimited`）。",
            "**精简局部栈帧**：不要在 `tarjan()` 内定义大局部数组，全部放到全局！",
            "**终极方案**：手写**迭代栈版 Tarjan**（模拟 `(u, idx)`），彻底免疫爆栈！",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=16)
    C.add_callout(s, "s24-call", 64, 594, 1152, 58, "养成好习惯：**递归函数内只放 2-3 个 `int` 局部变量**，省内存又跑得飞快！", tone="mint", size=18.0)
    M.save_slide(s, 24, "stack_size")


def _s25_p3387_trace() -> None:
    s = M.make_slide(25, "05 · 样例手推", "P3387 小样例完整演练（2 个环 + 1 条单向桥）")
    with s.group("s25-l", bounds=Rect(64, 156, 540, 412)) as g:
        C.add_card_in(g, 64, 156, 540, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 500, "原图：环 {1(3), 2(4)} → 环 {3(2), 4(5)}", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "1": (160, 290, "1", "sky"),
            "2": (272, 290, "2", "sky"),
            "3": (396, 290, "3", "mint"),
            "4": (508, 290, "4", "mint"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.2, None, True),
            ("2", "1", C.PRIMARY, 3.2, "6,4", True),
            ("2", "3", C.TONES["amber"]["strong"], 3.6, None, True),
            ("3", "4", C.TONES["mint"]["strong"], 3.2, None, True),
            ("4", "3", C.TONES["mint"]["strong"], 3.2, "6,4", True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        M.pill_tag(g, 216, 356, 150, 28, "SCC 2: val=3+4=7", tone="sky", size=14.0)
        M.pill_tag(g, 452, 356, 150, 28, "SCC 1: val=2+5=7", tone="mint", size=14.0)
        C.add_arrow_in(g, 216, 378, 216, 418, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 452, 378, 452, 418, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_flow_node_in(g, 136, 424, 160, 62, "SCC 2 (val=7)", subtitle="dp[2] = 7", tone="sky", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 300, 455, 368, 455, color=C.TONES["amber"]["strong"], width=2.8)
        C.add_flow_node_in(g, 372, 424, 160, 62, "SCC 1 (val=7)", subtitle="dp[1] = 14!", tone="mint", title_size=16.0, sub_size=14.0)
        C.add_rich_text_in(g, 84, 514, 500, "注意：**SCC 2 先转移 → 更新 SCC 1**（`7 + 7 = 14`）", size=15.4, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)

    with s.group("s25-r", bounds=Rect(628, 156, 588, 412)) as g:
        by = M.card_with_badge(g, 628, 156, 588, 412, "表", "倒序 DP 逐步执行轨迹", tone="amber", accent_top=C.TONES["amber"]["strong"])
        C.add_table_in(
            g, 650, by + 12, 544, 246,
            headers=["步骤", "当前 u", "初始化 dp[u]", "更新后继"],
            rows=[
                ["1", "SCC 2", "dp[2] = 7", "dp[1] = max(0, 7+7) = 14"],
                ["2", "SCC 1", "dp[1] = max(14, 7) = 14", "无出边"],
                ["结果", "—", "max(7, 14) = 14", "精确输出 14!"],
            ],
            col_widths=[90, 100, 184, 170],
            header_size=16.0, cell_size=15.0,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "amber"],
        )
        C.add_rich_text_in(g, 650, 488, 544, "每个环内所有点权只需进入 1 次即可全部收割！", size=16.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)

    C.add_callout(s, "s25-call", 64, 594, 1152, 58, "牢记：缩点把**无限绕圈**变成了**有限 DAG 转移**，这就是 Tarjan 缩点的魅力！", tone="amber", size=18.0)
    M.save_slide(s, 25, "p3387_trace")


def _s26_scc_vs_cc() -> None:
    s = M.make_slide(26, "02 · 概念辨析", "弱连通 / 单向连通 / 强连通：一张图永久区分！")
    with s.group("s26-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["概念", "严格定义", "例子（3 点）", "对应算法"],
            rows=[
                ["弱连通", "忽略所有箭头方向后连通", "1 → 2 ← 3", "并查集 / 无向 DFS"],
                ["单向连通", "任意两点至少有一方向可达", "1 → 2 → 3", "缩点 DAG 是否为链"],
                ["强连通 (SCC)", "任意两点互相可达（双向）", "1 → 2 → 3 → 1", "Tarjan / Kosaraju"],
            ],
            col_widths=[220, 400, 250, 282],
            header_size=18.0, cell_size=16.8,
            aligns=["center"] * 4,
            row_tones=["slate", "sky", "mint"],
        )
    C.add_callout(s, "s26-call", 64, 536, 1152, 62, "记忆：**强连通 → 单向连通 → 弱连通**（条件越强，结构越紧密！）", tone="sky", size=18.0)
    M.save_slide(s, 26, "scc_vs_cc")


def _s27_pitfalls1() -> None:
    s = M.make_slide(27, "09 · 高频易错坑", "避坑清单 (1/2)：Tarjan SCC 核心代码")
    with s.group("s27-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "1", "横叉边忘了判 inStk[v]",
            [
                ("触发原因", "直接写 else 分支", "slate"),
                ("错误写法", "`else low[u]=min(low,dfn)`", "pink"),
                ("正确写法", "`else if (inStk[v]) ...`", "mint"),
                ("自检口诀", "已出栈的点严禁更新", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "2", "忘记外层循环扫全部连通块",
            [
                ("触发原因", "只调了 tarjan(1)", "slate"),
                ("错误写法", "`tarjan(1);`", "pink"),
                ("正确写法", "`for (i=1..n) if(!dfn[i])`", "mint"),
                ("自检口诀", "有向图不一定全连通", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "3", "弹栈时漏清 inStk[x] = false",
            [
                ("触发原因", "只写了 top--", "slate"),
                ("错误写法", "`int x = stk[top--];`", "pink"),
                ("正确写法", "`inStk[x] = false;`", "mint"),
                ("自检口诀", "出栈必立刻标 false", "amber"),
            ],
        )
    C.add_callout(s, "s27-call", 64, 596, 1152, 54, "写完 SCC 必查这 3 处：**`inStk[v]`、`1..n` 外层循环、`inStk[x]=false`**，稳稳一遍 AC！", tone="pink", size=18.0)
    M.save_slide(s, 27, "pitfalls1")


def _s28_pitfalls2() -> None:
    s = M.make_slide(28, "09 · 高频易错坑", "避坑清单 (2/2)：缩点建图与 DAG DP")
    with s.group("s28-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "4", "建 DAG 时忘了判 scc[u] != scc[v]",
            [
                ("触发原因", "直接连 scc[u]→scc[v]", "slate"),
                ("错误写法", "`dag[scc[u]].push_back(...)`", "pink"),
                ("正确写法", "`if (scc[u] != scc[v])`", "mint"),
                ("自检口诀", "同 SCC 连边变自环!", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "5", "DP 循环方向写反（1 → sccCnt）",
            [
                ("触发原因", "误以为小号在前", "slate"),
                ("错误写法", "`for (u=1; u<=sccCnt; u++)`", "pink"),
                ("正确写法", "`for (u=sccCnt; u>=1; u--)`", "mint"),
                ("自检口诀", "Tarjan 编号是逆拓扑", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "6", "最少加边忘特判 sccCnt == 1",
            [
                ("触发原因", "直接输出 max(in0,out0)", "slate"),
                ("错误写法", "`cout << max(in0,out0);`", "pink"),
                ("正确写法", "`sccCnt==1 ? 0 : max(...)`", "mint"),
                ("自检口诀", "已强连通无需加边", "amber"),
            ],
        )
    C.add_callout(s, "s28-call", 64, 596, 1152, 54, "写完缩点 DP 顺手测一组 **`sccCnt == 1` 的单点或单环数据**，零翻车！", tone="amber", size=18.0)
    M.save_slide(s, 28, "pitfalls2")


def build_part2() -> None:
    _s17_p2341_c1()
    _s18_p2341_c2()
    _s19_kosaraju()
    _s20_scc_apps()
    _s21_add_edges_viz()
    _s22_dedup_edges()
    _s23_multi_test()
    _s24_stack_size()
    _s25_p3387_trace()
    _s26_scc_vs_cc()
    _s27_pitfalls1()
    _s28_pitfalls2()
