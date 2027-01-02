"""Slides 13-24 for Lecture 63 (二分图最大匹配、KM与欧拉回路)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P6577_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part2() -> None:
    # 13 KM slack relaxation diagram
    s = make_slide(13, "03 · KM 算法", "顶标松弛图解：找不到增广路时，精准降低 d = min slack")
    with s.group("s13-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 174, 1080, "把当前的交错树分成四块，观察「左树内」与「右树外」的差值 slack[j] = lx[x] + ly[j] - w[x][j]：", size=18.0, bold=True, color=C.TEXT, leading=1.0)
        # 4 boxes: S (in tree left), T (in tree right), notS, notT
        C.add_flow_node_in(g, 112, 232, 300, 106, "S：交错树内左点", subtitle="顶标统一 -= d", tone="pink")
        C.add_flow_node_in(g, 868, 232, 300, 106, "T：交错树内右点", subtitle="顶标统一 += d", tone="mint")
        C.add_flow_node_in(g, 112, 382, 300, 106, "未进树左点", subtitle="保持不变", tone="slate")
        C.add_flow_node_in(g, 868, 382, 300, 106, "未进树右点", subtitle="slack[j] -= d", tone="sky")
        # Edges with labels
        C.add_arrow_in(g, 416, 285, 862, 285, color=C.TONES["mint"]["strong"], width=2.6)
        C.add_chip_in(g, 536, 242, 208, 30, "(-d) + (+d) = 0 保持不变", tone="mint", size=14.0)
        C.add_arrow_in(g, 416, 306, 862, 422, color=C.PRIMARY, width=2.8, dash="6 4")
        C.add_chip_in(g, 498, 444, 284, 32, "斜线净降 d：新边变相等", tone="sky", size=14.5)
        C.add_rich_text_in(g, 92, 514, 1088, "选 d = min{ slack[j] | j 不在 T 中 }：既不破坏任何不等式，又保证至少有 1 个新右点 j 被拉进交错树！", size=17.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s13-call", 64, 598, 1152, 54, "为什么不会破坏已匹配边？因为已匹配边都在 S-T 内部，顶标一减一加刚好完全抵消！", tone="mint", size=18.0)
    save_slide(s, 13, "km_relax")

    # 14 Why DFS KM is O(n^4) vs BFS KM is O(n^3)
    s = make_slide(14, "03 · KM 算法", "避坑核心：为什么绝不写 DFS 版 KM，必须写 BFS 版？")
    with s.group("s14-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "老旧 DFS 版 KM（最坏 O(n^4) TLE!）", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 12, 504, [
            "每次松弛顶标后，整个 DFS 从头重搜一遍！",
            "每轮最多松弛 n 次，每次重搜遍历 O(n^2) 条边。",
            "n = 500 时最坏 500^4 / 100 仍可能卡死 TLE。",
            "网上大量老博客写的都是这个被卡版本！",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 168, 494, 352, 40, "每次松弛从头来  ->  O(n^4)", tone="pink", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "现代 BFS 迭代版 KM（严格 O(n^3)！）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 12, 516, [
            "用 pre[j] 记录交错树前驱，松弛后原地续接！",
            "每个右部点 j 最多进入交错树 1 次。",
            "n 轮扩增 × 每轮最多 n 次松弛 × n 条边扫描。",
            "零递归、常数极小，P6577 轻松满分 AC！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 748, 494, 364, 40, "保留交错树续扩  ->  严格 O(n^3)", tone="mint", size=16.5)
    C.add_callout(s, "s14-call", 64, 598, 1152, 54, "记死这条：比赛里任何时候写 KM，一律使用 BFS 迭代 + pre[] 回溯模板！", tone="mint", size=18.5)
    save_slide(s, 14, "km_dfs_vs_bfs")

    # 15 BFS alternating tree & pre[y] traceback diagram
    s = make_slide(15, "03 · KM 算法", "交错树与 pre[y] 倒推翻转图解（BFS 版精髓）")
    with s.group("s15-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 176, 1080, "技巧：把新起点 start 临时挂在虚拟右点 0 上（matchR[0] = start），统一循环逻辑！", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = [
            (186, "0", "matchR[0]=start", "slate"),
            (464, "y1", "pre[y1]=0", "sky"),
            (772, "y2", "pre[y2]=y1", "violet"),
            (1050, "y3", "matchR[y3]==0!", "mint"),
        ]
        for i, (cx, lbl, sub, tn) in enumerate(nodes):
            C.add_flow_node_in(g, cx - 96, 250, 192, 86, f"右点 {lbl}", subtitle=sub, tone=tn)
            if i < 3:
                C.add_arrow_in(g, cx + 100, 293, nodes[i + 1][0] - 100, 293, color=C.PRIMARY, width=2.4)
        # Return traceback arrow
        C.add_arrow_in(g, 1050, 358, 186, 358, color=C.TONES["mint"]["strong"], width=2.8, dash="6 4")
        C.add_chip_in(g, 434, 376, 412, 34, "沿 pre[y] 倒推：matchR[y] = matchR[pre[y]]", tone="mint", size=15.5)
        C.add_card_in(g, 112, 438, 1056, 108, tone="amber", radius=14)
        C.add_rich_text_in(g, 136, 460, 1008, "倒推结束后：y3 抢走了 y2 的原配，y2 抢走了 y1 的原配，y1 接走了 start，\n恰好构成一条长度 +1 的完整增广翻转！", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.45)
    C.add_callout(s, "s15-call", 64, 598, 1152, 54, "虚拟节点 0 的妙用：把“第一次选起点”和“后续通过 matchR[y] 跳左点”合并进同一个 while！", tone="sky", size=18.0)
    save_slide(s, 15, "km_bfs_tree")

    # 16-19 P6577 KM code slides
    add_code_slide(
        16, "03 · KM 算法", "P6577 KM 代码 (1/4)：顶标数组与 BFS 初始化", "p6577_code_1",
        P6577_CODE, "p6577.cpp", 1, 16, [7, 8, 9, 10, 15],
        "数组含义速览",
        [
            "w[i][j]：邻接矩阵存最大边权（处理重边）。",
            "slack[j]：未进树右点 j 距相等子图的最小差。",
            "pre[j]：交错树中把 j 拉进来的上一右点。",
        ],
        "为什么要开 long long？",
        "边权可达 +-10^{9}，总权值可达 5e11，全套 w / lx / ly / slack 必须使用 ll 防爆 int！",
        "初始化 slack[j] = INF，并把新起点 start 挂在虚拟右点 0 上。", "sky",
    )
    add_code_slide(
        17, "03 · KM 算法", "P6577 KM 代码 (2/4)：扫描更新 slack 与最小 d", "p6577_code_2",
        P6577_CODE, "p6577.cpp", 21, 34, [18, 21, 22, 28, 30, 31, 35],
        "内层扫描 3 件事",
        [
            "1. 标记当前右点 y 进树，取其配对左点 x。",
            "2. 对未进树右点 j 用 gap 更新 slack[j] 与 pre[j]。",
            "3. 顺手记录全局最小松弛量 d 与对应右点 ny。",
        ],
        "细节防错",
        "注意 ny 在循环内被更新，仅当 j 未访问时才参与比较；gap == 0 也满足更新并直接让 d = 0。",
        "这一层循环严格执行 n 次，因此每轮松弛代价仅 O(n)！", "violet",
    )
    add_code_slide(
        18, "03 · KM 算法", "P6577 KM 代码 (3/4)：批量松弛与 pre[] 翻转", "p6577_code_3",
        P6577_CODE, "p6577.cpp", 41, 55, [41, 43, 44, 47, 50, 54],
        "松弛与退出条件",
        [
            "已访问右点 j：lx[matchR[j]] -= d, ly[j] += d。",
            "未访问右点 j：slack[j] -= d。",
            "若新点 y = ny 未匹配 (matchR[y] == 0)，立刻 break！",
        ],
        "为什么 j 从 0 开始？",
        "因为虚拟节点 0 上挂着当前新起点 start！j = 0 时 lx[matchR[0]] -= d 正好把 start 的顶标也降 d。",
        "第 54 行 while (y) 一路沿 pre[y] 回溯，3 行完成整条增广路翻转！", "mint",
    )
    add_code_slide(
        19, "03 · KM 算法", "P6577 KM 代码 (4/4)：负权处理与主函数", "p6577_code_4",
        P6577_CODE, "p6577.cpp", 62, 77, [66, 68, 73, 74],
        "处理不存在的边与负权",
        [
            "不存在的边设为极小负数 -INF / 4（非 0！）。",
            "重边取 max(w[u][v], c) 保留最大权。",
            "lx[i] 初始设为 -INF，再取该行最大边权。",
        ],
        "实测验证",
        "样例 n=3, m=6 -> 最大权和 10（匹配方案 3 1 2），与枚举全排列最大值完全一致！",
        "提示：如果要求最小权完美匹配，只需把所有边权取负 w[u][v] = -c，最后答案再取负！", "amber",
    )

    # 20 KM non-perfect / negative edge tricks
    s = make_slide(20, "03 · KM 算法", "KM 实战三大变体：重边、非完备图与最小权匹配")
    items = [
        ("1", "存在重边", "邻接矩阵初始化为 -INF / 4，读边时写 w[u][v] = max(w[u][v], c)。", "sky"),
        ("2", "左右点数不等", "补虚点使 n = max(nL, nR)，虚边权设为 0（若允许不匹配）或极小值。", "violet"),
        ("3", "求最小权匹配", "直接把所有边权取负跑最大权 KM，最后输出 -ans 即可！", "mint"),
    ]
    with s.group("s20-list", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, head, desc, tn) in enumerate(items):
            ry = 172 + i * 130
            C.add_card_in(g, 64, ry, 1152, 108, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 118, ry + 54, 21, num, tone=tn, size=18)
            C.add_rich_text_in(g, 162, ry + 36, 220, head, size=21.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 400, ry + 37, 780, desc, size=18.5, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s20-call", 64, 598, 1152, 54, "注意：如果边权存在负值且不允许不匹配，千万别用 0 初始化不存在的边，必须用 -INF / 4！", tone="pink", size=18.0)
    save_slide(s, 20, "km_variants")

    # 21 KM vs MCMF
    s = make_slide(21, "03 · KM 算法", "横向选型：什么时候写 KM，什么时候写费用流 MCMF？")
    headers = ["对比维度", "KM 算法 (BFS 版)", "最小费用最大流 (MCMF)"]
    rows_t = [
        ["适用图规模", "稠密二分图 n <= 500", "稀疏图 / 一般带容量网络"],
        ["时间复杂度", "严格 O(n^3)", "O(n * m * log n) (势能版)"],
        ["能否处理多重匹配", "否（每点容量固定 1）", "是（边设容量即可）"],
        ["代码长度与速度", "约 70 行，常数极小", "约 120 行，较复杂"],
    ]
    with s.group("s21-tbl", bounds=Rect(64, 164, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 164, 1152, 344, headers, rows_t, [260, 446, 446],
                       header_size=19.0, cell_size=17.5, aligns=["center", "center", "center"],
                       row_tones=["sky", "mint", "violet", "amber"])
    C.add_callout(s, "s21-call", 64, 598, 1152, 54, "经验法则：一对一完全/稠密二分图用 KM；带流量上限或稀疏图等第 67 讲费用流！", tone="sky", size=18.0)
    save_slide(s, 21, "km_vs_mcmf")

    # 22 Transition to Eulerian path/circuit
    s = make_slide(22, "04 · 欧拉路径与回路", "一笔画问题：欧拉路径与欧拉回路的定义")
    with s.group("s22-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "欧拉路径 (Eulerian Path)", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "从某个起点出发，",
            "恰好经过图中每一条边 1 次。",
            "允许重复经过同一个顶点！",
            "起点和终点可以不同。",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=16)
        C.add_chip_in(g, 164, 492, 360, 42, "恰好走 m 条边  ->  经过 m+1 个点", tone="sky", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "欧拉回路 (Eulerian Circuit)", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "同样恰好经过每条边 1 次，",
            "且最后必须回到出发点（起点 == 终点）。",
            "可理解为“首尾封闭的一笔画”。",
            "（注意：允许存在孤立度为 0 的点！）",
        ], size=18.5, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        C.add_chip_in(g, 748, 492, 364, 42, "所有有边节点必须相互连通！", tone="mint", size=16.5)
    C.add_callout(s, "s22-call", 64, 598, 1152, 54, "易错区别：哈密顿回路是“每个点一次”（NP 难），欧拉回路是“每条边一次”（线性 O(m)）！", tone="amber", size=18.0)
    save_slide(s, 22, "euler_defs")

    # 23 Degree criteria table (undirected vs directed)
    s = make_slide(23, "04 · 欧拉路径与回路", "欧拉存在性充要条件：一张表背会无向图与有向图")
    headers = ["图类型", "欧拉回路（起点 = 终点）", "欧拉路径（起点 != 终点）", "连通性前提"]
    rows_t = [
        ["无向图", "所有顶点度数 deg 均为偶数", "恰有 2 个奇数度点（作为起终点）", "所有含边点连通"],
        ["有向图", "所有顶点 out[u] == in[u]", "1 个 out-in=1，1 个 in-out=1，余 0", "所有含边点弱连通"],
    ]
    with s.group("s23-tbl", bounds=Rect(64, 174, 1152, 240)) as _gt:
        C.add_table_in(_gt, 64, 174, 1152, 240, headers, rows_t, [180, 320, 360, 292],
                       header_size=18.5, cell_size=17.0, aligns=["center", "center", "center", "center"],
                       row_tones=["sky", "violet"])
    with s.group("s23-tip", bounds=Rect(64, 444, 1152, 128)) as g:
        C.add_card_in(g, 64, 444, 1152, 128, tone="mint", radius=16)
        C.add_rich_text_in(g, 96, 466, 1088, "终极防漏连通判据：不需要单独写并查集或 BFS 判连通！", size=20.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 96, 512, 1088, "跑完 Hierholzer 后直接检查：if (path.size() != m + 1) 输出 No！一步同时抓出不连通与无解。", size=18.0, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s23-call", 64, 598, 1152, 54, "这一条判据 path.size() != m + 1 既优雅又零漏判！", tone="mint", size=18.5)
    save_slide(s, 23, "euler_criteria")

    # 24 Why naive DFS fails on Eulerian circuit
    s = make_slide(24, "04 · 欧拉路径与回路", "为什么不能直接正序记录？会一头扎进死胡同漏掉支环！")
    with s.group("s24-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        # Draw figure-8 style graph with main cycle + side cycle at node 2
        C.add_arrow_in(g, 230, 326, 434, 326, color=C.PRIMARY, width=2.8)
        C.add_arrow_in(g, 476, 310, 626, 224, color=C.TONES["violet"]["strong"], width=2.6)
        C.add_arrow_in(g, 668, 224, 668, 412, color=C.TONES["violet"]["strong"], width=2.6)
        C.add_arrow_in(g, 636, 418, 474, 342, color=C.TONES["violet"]["strong"], width=2.6)
        C.add_arrow_in(g, 438, 348, 228, 348, color=C.TONES["pink"]["strong"], width=2.6, dash="6 4")
        C.add_graph_node_in(g, 206, 336, 24, "1", tone="sky", size=18)
        C.add_graph_node_in(g, 456, 326, 24, "2", tone="amber", size=18)
        C.add_graph_node_in(g, 656, 210, 22, "3", tone="violet", size=17)
        C.add_graph_node_in(g, 656, 432, 22, "4", tone="violet", size=17)
        # Right explanation
        C.add_card_in(g, 744, 198, 444, 312, tone="sky", radius=14)
        C.add_rich_text_in(g, 768, 224, 396, "Hierholzer 倒序入答案思想：", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 768, 266, 396, [
            "从 1 -> 2 直接回 1，先遇到无边可走！",
            "把 1 退栈写进答案末尾。",
            "回到节点 2 时，发现还有支环 2->3->4->2。",
            "先把支环递归走完并压入答案，最后 reverse！",
        ], size=17.0, bullet_color=C.PRIMARY, space_after=11)
        C.add_chip_in(g, 780, 446, 372, 34, "结果: 1 -> 2 -> 3 -> 4 -> 2 -> 1", tone="mint", size=15.0)
    C.add_callout(s, "s24-call", 64, 598, 1152, 54, "本质就是“先走完绕回起点的支环，再接回主干”，后序 push_back + reverse 完美实现！", tone="mint", size=18.0)
    save_slide(s, 24, "hierholzer_intuition")
