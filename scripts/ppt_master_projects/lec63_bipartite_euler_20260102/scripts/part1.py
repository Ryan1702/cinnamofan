"""Slides 01-12 for Lecture 63 (二分图最大匹配、KM与欧拉回路)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P3386_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part1() -> None:
    # 01 Cover
    s = C.new_slide(C.Path(__file__).resolve().parents[1], role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 63 讲",
        title_lines=["二分图最大匹配、", "KM 与欧拉回路"],
        subtitle_en="Bipartite Matching, Hungarian, KM & Eulerian Circuit",
        intro="从增广交错路翻转 +1 到 O(n^3) BFS 版 KM 最大权匹配，再到 Hierholzer 一笔画回溯与当前弧优化。",
        tags=[("匈牙利算法", "sky"), ("KM 最大权", "violet"), ("欧拉回路", "mint")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        title_size=50.0,
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "核心直觉：增广交错路翻转，匹配数 +1", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        ly = [232, 316, 400]
        # Edges: augmenting path has 3 dashed unmatched edges (1-1, 2-2, 3-3) & 2 solid matched edges (2-1, 3-2)
        g.line(836, ly[0], 1112, ly[0], stroke=C.PRIMARY, stroke_width=2.4, dash="6 4")
        g.line(836, ly[1], 1112, ly[0], stroke=C.TONES["mint"]["strong"], stroke_width=3.0)
        g.line(836, ly[1], 1112, ly[1], stroke=C.PRIMARY, stroke_width=2.4, dash="6 4")
        g.line(836, ly[2], 1112, ly[1], stroke=C.TONES["mint"]["strong"], stroke_width=3.0)
        g.line(836, ly[2], 1112, ly[2], stroke=C.PRIMARY, stroke_width=2.4, dash="6 4")
        for i, yy in enumerate(ly):
            C.add_graph_node_in(g, 836, yy, 22, str(i + 1), tone="sky", size=17)
            C.add_graph_node_in(g, 1112, yy, 22, str(i + 1), tone="violet", size=17)
        C.add_chip_in(g, 846, 466, 260, 36, "虚边 3 条 · 实边 2 条", tone="sky", size=16.0)
        C.add_chip_in(g, 846, 518, 260, 36, "翻转后：匹配数 2 -> 3!", tone="mint", size=16.0)
    save_slide(s, 1, "cover")

    # 02 Roadmap
    s = make_slide(2, "01 · 学习地图", "本讲三大图论神器：匹配、权匹配与一笔画")
    cols = [
        ("1", "二分图最大匹配", "交错路与增广路定理、\n匈牙利 DFS + 时间戳 vis。", "Konig / 最小路径覆盖\n洛谷 P3386", "sky"),
        ("2", "KM 最大权匹配", "顶标 + 相等子图 + 松弛 d，\nO(n^3) BFS 迭代模板。", "绝不写易卡死 DFS 版\n洛谷 P6577", "violet"),
        ("3", "欧拉路径 / 回路", "无向/有向度数充要判据，\nHierholzer + 当前弧优化。", "字典序最小一笔画\n洛谷 P7771", "mint"),
    ]
    with s.group("s2-cards", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, head, desc, ex, tn) in enumerate(cols):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 158, 368, 410, tone="white", radius=18, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 222, 26, num, tone=tn, size=20)
            C.add_rich_text_in(g, cx + 24, 268, 320, head, size=23.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 24, 318, 320, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.45)
            C.add_card_in(g, cx + 32, 434, 304, 98, tone=tn, radius=12)
            C.add_rich_text_in(g, cx + 44, 456, 280, ex, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 56, "这一讲既打通了二分图建模，也为第 66 讲《网络流 Dinic》打下最坚实的增广路直觉！", tone="sky", size=18.5)
    save_slide(s, 2, "roadmap")

    # 03 Bipartite matching basic defs
    s = make_slide(3, "01 · 匈牙利算法", "基本概念：什么是匹配、最大匹配与增广路？")
    with s.group("s3-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        items = [
            ("1", "匹配 (Matching)", "任意两条被选中的边，\n都没有公共端点（一对一配对）。", "sky"),
            ("2", "交错路", "非匹配边与已匹配边\n严格交替出现的一条路径。", "violet"),
            ("3", "增广路 (核心!)", "起点与终点都尚未匹配的交错路。\n非匹配边必比匹配边多 1 条！", "mint"),
        ]
        for i, (num, head, desc, tn) in enumerate(items):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 154, 368, 258, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 212, 22, num, tone=tn, size=18)
            C.add_rich_text_in(g, cx + 20, 254, 328, head, size=21.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 24, 300, 320, desc, size=17.5, color=C.TEXT_SUB, align="center", leading=1.45)
        C.add_card_in(g, 64, 438, 1152, 132, tone="amber", radius=16)
        C.add_rich_text_in(g, 96, 464, 1088, "Berge 定理：当前匹配是最大匹配  <==>  图中再也找不到任何一条增广路！", size=20.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 96, 514, 1088, "因此只要不断找增广路并“非匹配变匹配、匹配变非匹配”，每次匹配数恰好 +1。", size=18.0, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s3-call", 64, 596, 1152, 56, "口诀记忆：有对象就让它“挪一挪腾位置”，只要能链式腾出空位，就成功多配对 1 组！", tone="mint", size=18.5)
    save_slide(s, 3, "matching_defs")

    # 04 Augmenting path flip diagram (Before -> After)
    s = make_slide(4, "01 · 匈牙利算法", "增广路翻转图解：为什么一次取反必定让匹配数 +1？")
    with s.group("s4-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        # Left: Before
        cy1 = card_with_badge(g, 64, 152, 520, 420, "1", "翻转前：1 条已匹配（实），2 条未匹配（虚）", tone="pink", accent_top=C.TONES["pink"]["strong"])
        xs1 = [132, 260, 388, 516]
        g.line(xs1[0] + 22, 326, xs1[1] - 22, 326, stroke=C.TEXT_MUTED, stroke_width=2.6, dash="6 4")
        g.line(xs1[1] + 22, 326, xs1[2] - 22, 326, stroke=C.TONES["pink"]["strong"], stroke_width=3.8)
        g.line(xs1[2] + 22, 326, xs1[3] - 22, 326, stroke=C.TEXT_MUTED, stroke_width=2.6, dash="6 4")
        for i, px in enumerate(xs1):
            tn = "amber" if i in (0, 3) else "sky"
            C.add_graph_node_in(g, px, 326, 22, str(i + 1), tone=tn, size=17)
        C.add_chip_in(g, 194, 384, 260, 36, "匹配边数 = 1", tone="pink", size=16.5)
        C.add_rich_text_in(g, 92, 444, 464, "两端节点 1 和 4 都空闲。\n路径：虚 -> 实 -> 虚（共 3 条边）。", size=17.5, color=C.TEXT_SUB, align="center", leading=1.45)

        C.add_arrow_in(g, 594, 358, 666, 358, color=C.TONES["mint"]["strong"], width=3.4)
        C.add_chip_in(g, 596, 316, 68, 28, "取反!", tone="mint", size=14.5)

        # Right: After
        cy2 = card_with_badge(g, 676, 152, 540, 420, "2", "翻转后：2 条已匹配（绿实），1 条释放（虚）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        xs2 = [752, 882, 1012, 1142]
        g.line(xs2[0] + 22, 326, xs2[1] - 22, 326, stroke=C.TONES["mint"]["strong"], stroke_width=3.8)
        g.line(xs2[1] + 22, 326, xs2[2] - 22, 326, stroke=C.TEXT_MUTED, stroke_width=2.6, dash="6 4")
        g.line(xs2[2] + 22, 326, xs2[3] - 22, 326, stroke=C.TONES["mint"]["strong"], stroke_width=3.8)
        for i, px in enumerate(xs2):
            C.add_graph_node_in(g, px, 326, 22, str(i + 1), tone="mint", size=17)
        C.add_chip_in(g, 816, 384, 260, 36, "匹配边数 = 2  (+1!)", tone="mint", size=16.5)
        C.add_rich_text_in(g, 704, 444, 484, "中间节点 2 和 3 的匹配度不变（仍是 1），\n两端 1 和 4 变为已匹配！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.45)
    C.add_callout(s, "s4-call", 64, 598, 1152, 54, "已经配对的左部点绝不会再变回空闲——这就是匈牙利算法循环完 1..n 必得最大匹配的根基！", tone="mint", size=18.0)
    save_slide(s, 4, "augmenting_flip")

    # 05 Hungarian step-by-step trace
    s = make_slide(5, "01 · 匈牙利算法", "匈牙利算法逐点推进：让“已占座的人”帮我们腾位置")
    with s.group("s5-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        steps = [
            ("1", "左 1 找对象", "试连右 1，右 1 空闲\n直接 matchR[1] = 1", "匹配数 = 1", "sky"),
            ("2", "左 2 找对象", "试连右 1，已被左 1 占\n问左 1 能否改选右 2？", "递归 dfs(1)", "violet"),
            ("3", "左 1 成功改道", "左 1 改选空闲的右 2\n把右 1 让给左 2！", "匹配数 = 2", "mint"),
            ("4", "时间戳防死循环", "本轮已问过右 1 则跳过\n免去反复 memset(vis)", "stamp++", "amber"),
        ]
        for i, (num, head, desc, chip, tn) in enumerate(steps):
            cx = 64 + i * 294
            C.add_card_in(g, cx, 178, 270, 368, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 135, 240, 24, num, tone=tn, size=19)
            C.add_rich_text_in(g, cx + 18, 286, 234, head, size=20.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 18, 336, 234, desc, size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)
            C.add_chip_in(g, cx + 48, 466, 174, 34, chip, tone=tn, size=15.5)
            if i < 3:
                C.add_arrow_in(g, cx + 274, 360, cx + 290, 360, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s5-call", 64, 598, 1152, 54, "复杂度：最多 n 轮 DFS，每轮遍历 m 条边 -> 严格 O(n * m)（稀疏二分图跑得非常快！）。", tone="sky", size=18.0)
    save_slide(s, 5, "hungarian_trace")

    # 06-08 P3386 code slides
    add_code_slide(
        6, "01 · 匈牙利算法", "P3386 代码实现 (1/3)：存图与 dfs() 增广", "p3386_code_1",
        P3386_CODE, "p3386.cpp", 1, 16, [5, 6, 11, 13, 14, 15],
        "核心数据结构",
        [
            "matchR[v]：右部点 v 当前配对的左部点。",
            "vis[v] == stamp：本轮 DFS 已试过 v。",
            "用 stamp++ 代替 memset(vis, 0) 更省时！",
        ],
        "注意：千万别误存双向边",
        "匈牙利算法只需从左部向右边建单向边 g[u].push_back(v)，左部 1..n 与右部 1..m 编号互不冲突！",
        "若 v 没人要 (!matchR[v]) 或原配能换座 (dfs(matchR[v]))，就直接匹配 matchR[v] = u。", "sky",
    )
    add_code_slide(
        7, "01 · 匈牙利算法", "P3386 代码实现 (2/3)：回溯与主函数", "p3386_code_2",
        P3386_CODE, "p3386.cpp", 17, 32, [17, 18, 22, 29, 30],
        "读取与单向建边",
        [
            "输入左点数 n、右点数 m、边数 e。",
            "每条边只加进左部邻接表 g[u]。",
            "自动兼容重边（vis[v] == stamp 跳过）。",
        ],
        "为什么要从少边的一侧枚举？",
        "复杂度为 O(nL * m)。若左部点数远小于右部，把较小的一侧放在外层循环可显著加速！",
        "匈牙利算法核心函数不到 15 行，考场建议练到 2 分钟盲打零 bug！", "violet",
    )
    add_code_slide(
        8, "01 · 匈牙利算法", "P3386 代码实现 (3/3)：时间戳推进与验证", "p3386_code_3",
        P3386_CODE, "p3386.cpp", 34, 43, [35, 37, 38, 39],
        "样例运行核对",
        [
            "输入 n=4, m=2, e=7。",
            "4 轮 stamp++ 后输出最大匹配数 2。",
            "右部只有 2 个点，故 2 必为上界！",
        ],
        "匈牙利 vs Dinic 怎么选？",
        "n <= 500 写匈牙利（超短）；n <= 10^5 必须用 Dinic 网络流（O(m sqrt(n))，第 66 讲）。",
        "实测已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 编译验证。", "mint",
    )

    # 09 Konig theorem & 3 corollaries
    s = make_slide(9, "02 · 二分图四大定理", "二分图建模神器：Konig 定理与三大黄金推论")
    headers = ["经典问题", "数学等价公式", "直觉理解"]
    rows_t = [
        ["最小点覆盖", "= 最大匹配 M", "每条匹配边至少要选 1 个端点"],
        ["最大独立集", "= 总点数 V - M", "把最小点覆盖全部删掉，剩下图无边"],
        ["最小边覆盖", "= 总点数 V - M", "（无孤立点）匹配边每条盖 2 点，余下各补 1 边"],
        ["DAG 最小路径覆盖", "= 原点数 n - 拆点最大匹配 M", "每条匹配边把两条路径首尾拼成 1 条"],
    ]
    with s.group("s9-tbl", bounds=Rect(64, 162, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 162, 1152, 344, headers, rows_t, [260, 380, 512],
                       header_size=19.0, cell_size=17.5, aligns=["center", "center", "left"],
                       col_code={1}, row_tones=["sky", "mint", "violet", "amber"])
    C.add_callout(s, "s9-call", 64, 598, 1152, 54, "看到「棋盘黑白染色 / 两两互斥选最多 / 用最少机器人走完 DAG」，立刻想到这 4 条公式！", tone="sky", size=18.0)
    save_slide(s, 9, "konig_theorems")

    # 10 DAG minimum path cover split-vertex diagram
    s = make_slide(10, "02 · 二分图四大定理", "拆点建模图解：DAG 最小路径覆盖 -> 二分图匹配")
    with s.group("s10-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        cy1 = card_with_badge(g, 64, 152, 520, 420, "1", "原 DAG（n = 4 个点，2 条路径）", tone="sky", accent_top=C.PRIMARY)
        C.add_arrow_in(g, 194, 272, 316, 272, color=C.PRIMARY, width=2.6)
        C.add_arrow_in(g, 360, 272, 476, 272, color=C.PRIMARY, width=2.6)
        C.add_arrow_in(g, 194, 290, 318, 392, color=C.TEXT_MUTED, width=2.2, dash="5 4")
        C.add_graph_node_in(g, 172, 272, 22, "1", tone="sky", size=17)
        C.add_graph_node_in(g, 338, 272, 22, "2", tone="sky", size=17)
        C.add_graph_node_in(g, 498, 272, 22, "3", tone="sky", size=17)
        C.add_graph_node_in(g, 338, 412, 22, "4", tone="amber", size=17)
        C.add_rich_text_in(g, 92, 474, 464, "初始 4 条孤立路径：{1}, {2}, {3}, {4}\n合并 1->2 和 2->3 后，只剩 2 条路径！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.45)

        C.add_arrow_in(g, 594, 358, 666, 358, color=C.TONES["mint"]["strong"], width=3.2)
        C.add_chip_in(g, 596, 316, 68, 28, "拆点!", tone="mint", size=14.5)

        cy2 = card_with_badge(g, 676, 152, 540, 420, "2", "拆点二分图：u -> u'（匹配 M = 2）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        ys = [242, 304, 366, 428]
        # Edges
        g.line(810, ys[0], 1074, ys[1], stroke=C.TONES["mint"]["strong"], stroke_width=3.2)
        g.line(810, ys[1], 1074, ys[2], stroke=C.TONES["mint"]["strong"], stroke_width=3.2)
        g.line(810, ys[0], 1074, ys[3], stroke=C.TEXT_MUTED, stroke_width=1.8, dash="5 4")
        for i, yy in enumerate(ys):
            C.add_graph_node_in(g, 810, yy, 20, str(i + 1), tone="sky", size=16)
            C.add_graph_node_in(g, 1074, yy, 20, str(i + 1), tone="violet", size=16)
        C.add_rich_text_in(g, 704, 478, 484, "最小路径覆盖数 = n - M = 4 - 2 = 2！\n（若允许路径交叉，先跑 Floyd 传递闭包再拆点）", size=17.0, color=C.TEXT_SUB, align="center", leading=1.42)
    C.add_callout(s, "s10-call", 64, 598, 1152, 54, "拆点本质：左部 u 代表“出度 <= 1”，右部 v' 代表“入度 <= 1”，每匹配 1 条就合并 2 条路径！", tone="mint", size=18.0)
    save_slide(s, 10, "dag_path_cover")

    # 11 Grid chessboard coloring
    s = make_slide(11, "02 · 二分图四大定理", "棋盘染色建模：为什么相邻格冲突天然是二分图？")
    with s.group("s11-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        cy1 = card_with_badge(g, 64, 152, 560, 420, "1", "按 (r + c) % 2 黑白染色", tone="sky", accent_top=C.PRIMARY)
        gx0, gy0, cs, gap = 198.0, cy1 + 26, 66.0, 8.0
        for r in range(4):
            for c in range(4):
                tn = "sky" if (r + c) % 2 == 0 else "pink"
                bx = gx0 + c * (cs + gap)
                by = gy0 + r * (cs + gap)
                g.rect(bx, by, cs, cs, rx=9, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.6)
                lbl = "L" if (r + c) % 2 == 0 else "R"
                C.add_rich_text_in(g, bx, by + 22, cs, lbl, size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "三类典型棋盘题一网打尽", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "多米诺骨牌覆盖：每个骨牌占 1 蓝 1 粉 ->\n问能否完全覆盖 = 最大匹配是否等于格数/2。",
            "最多放互不攻击的马（日字步奇偶必变！）->\n最大独立集 = 总空位数 - 最大匹配。",
            "最少放多少个点看管全部边 -> 最小点覆盖 = 最大匹配。",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=16)
        C.add_chip_in(g, 748, 492, 364, 40, "奇偶染色 -> 秒建二分图", tone="violet", size=16.5)
    C.add_callout(s, "s11-call", 64, 598, 1152, 54, "只要每次移动都会翻转坐标和 (r + c) 的奇偶性，整张网格图就一定是合法二分图！", tone="sky", size=18.0)
    save_slide(s, 11, "chessboard_model")

    # 12 Transition to KM
    s = make_slide(12, "03 · KM 算法", "从最大匹配到最大权匹配：KM 算法的“彩礼顶标”直觉")
    with s.group("s12-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 560, 420, "1", "KM 顶标不等式（全局可行约束）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_formula(s, "s12-f1", r"\forall i, j:\quad lx[i] + ly[j] \;\ge\; w[i][j]", 92, cy + 16, 504, 80, size=22.0, color=C.TONES["violet"]["text"])
        C.add_bullets_in(g, 92, cy + 114, 504, [
            "左部点 i 期望底价 lx[i]，右部点 j 期望底价 ly[j]。",
            "任意一边 (i, j) 必须满足“总期望 >= 边权”。",
            "初始：lx[i] = max w[i][j]，ly[j] = 0。",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=12)
        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "相等子图与完美匹配定理", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s12-f2", r"lx[i] + ly[j] = w[i][j] \;\implies\; \sum w = \sum (lx + ly)", 668, cy2 + 16, 524, 80, size=18.5, color=C.TONES["mint"]["text"])
        C.add_bullets_in(g, 672, cy2 + 114, 516, [
            "仅保留满足等号的边，组成「相等子图」。",
            "因为任意匹配边权 <= lx + ly，",
            "一旦相等子图存在完备匹配，总权必为全局最大！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s12-call", 64, 598, 1152, 54, "KM 的全部工作就是：在维持 lx+ly >= w 的前提下，不断调整顶标让更多边进入相等子图！", tone="violet", size=18.0)
    save_slide(s, 12, "km_intro")
