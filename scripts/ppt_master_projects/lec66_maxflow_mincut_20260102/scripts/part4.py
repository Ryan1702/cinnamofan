"""Lecture 66 Part 4 (slides 37-48): P2774 grid min-cut, cheat sheets, pitfalls, quiz & next."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import P2774_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s37_p2774_stmt() -> None:
    s = make_slide(37, "经典模型 · 洛谷 P2774", "方格取数：相邻格子不能同时选，最大化总和")
    with s.group("s37-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "棋盘黑白染色转换", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 6, 512, [
            "网格中所有上下左右相邻格子，(i+j) 奇偶性一定相反",
            "因此网格天然是一张无奇环的二分图！",
            "问题等价于：在二分图上求“最大权独立集”",
            "最大权独立集 = 总权值 - 最小权点覆盖 = total - minCut",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "关键等式：最大权独立集 = 总点权 - 最小割", tone="sky", size=15.0)
    with s.group("s37-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 174, 520, "3 × 3 棋盘样例（黑白染色）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        vals = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        for r in range(3):
            for c in range(3):
                is_even = (r + c) % 2 == 0
                x = 766 + c * 112
                y0 = 224 + r * 86
                fill = C.TONES["sky"]["fill"] if is_even else C.TONES["amber"]["fill"]
                stroke = SKY if is_even else AMB
                g.rect(x, y0, 96, 72, rx=12, fill=fill, stroke=stroke, stroke_width=2.0)
                C.add_rich_text_in(g, x, y0 + 18, 96, str(vals[r][c]), size=26.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 672, 514, 520, 34, "选全部蓝格 1+3+5+7+9 = 25（总权 45 - 最小割 20）", tone="mint", size=14.5)
    C.add_callout(s, "s37-call", 64, 594, 1152, 54, "为什么不能直接暴力枚举？n, m <= 100 时共有 10^{4} 个格子，指数搜索秒炸，网络流轻松秒杀！", tone="sky", size=18.0)
    save_slide(s, 37, "p2774_stmt")


def _s38_p2774_graph() -> None:
    s = make_slide(38, "建图可视化 · 洛谷 P2774", "为什么偶格连 s、奇格连 t、相邻连 Inf 就能防冲突？")
    with s.group("s38-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=VIO)
        nodes = {"s": (160, 340, "violet"), "E1": (448, 260, "sky"), "E2": (448, 420, "sky"), "O1": (792, 260, "amber"), "O2": (792, 420, "amber"), "t": (1080, 340, "mint")}
        edges = [
            ("s", "E1", "w_{e1}", SKY, 0.50),
            ("s", "E2", "w_{e2}", SKY, 0.50),
            ("E1", "O1", "Inf", PINK, 0.50),
            ("E1", "O2", "Inf", PINK, 0.30),
            ("E2", "O1", "Inf", PINK, 0.30),
            ("O1", "t", "w_{o1}", AMB, 0.50),
            ("O2", "t", "w_{o2}", AMB, 0.50),
        ]
        for u, v, lbl, col, tpos in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=2.8)
            mx, my = sx + (ex - sx) * tpos, sy + (ey - sy) * tpos
            nx, ny = -dy / d, dx / d
            g.rect(mx + nx * 28 - 24, my + ny * 28 - 11, 48, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.1)
            C.add_rich_text_in(g, mx + nx * 28 - 24, my + ny * 28 - 9, 48, lbl, size=13.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=16.5)
        C.add_chip_in(g, 92, 502, 1088, 42, "若相邻偶格 E1 与奇格 O1 都被选中，则 E1→O1 之间必须断流；因为它是 Inf，只能至少放弃其一！", tone="violet", size=15.0)
    C.add_callout(s, "s38-call", 64, 594, 1152, 54, "小细节：Inf 边只需从“偶格 → 奇格”单向连即可，千万不要无脑双向各连一次。", tone="amber", size=18.0)
    save_slide(s, 38, "p2774_graph")


def _s39_p2774_code1() -> None:
    add_code_slide(
        39, "代码精讲 · p2774_grid.cpp (1/2)", "二维坐标映射到一维节点编号 + 奇偶分流建图",
        "p2774_code_1", P2774_CODE, "p2774_grid.cpp", 91, 105, [95, 97, 101, 102, 104],
        "核心步骤", [
            "id(i, j) = (i - 1) * m + j",
            "(i + j) % 2 == 0 的偶格连 (s, u, w)",
            "dx / dy 遍历 4 邻居连 Inf 冲突边",
        ],
        "空间估算", "100x100 棋盘共 10002 个点，约 30000 条正反边，数组开足 Maxm = 100005。",
        "所有方向数组 dx/dy 越界检查必须写全 ni < 1 || ni > n || nj < 1 || nj > m。", "sky",
    )


def _s40_p2774_code2() -> None:
    add_code_slide(
        40, "代码精讲 · p2774_grid.cpp (2/2)", "奇格连汇点 + 一行出答案（total - dinic()）",
        "p2774_code_2", P2774_CODE, "p2774_grid.cpp", 105, 119, [109, 112, 115, 117],
        "核心收尾", [
            "奇格 (i+j)%2==1 连边 (u, t, w)",
            "偶格向四个合法邻居连 Inf 边",
            "total - dinic() 即最大权独立集",
        ],
        "高度复用", "addEdge / bfs / dfs / dinic 原封不动复用，只需改动 main() 建图。",
        "最小割套路的高度复用：所有精力只需聚焦在建图等价性与边界检查！", "mint",
    )


def _s41_patterns_table() -> None:
    s = make_slide(41, "建模全景 · 最小割套路库", "赛场遇到这五类关键词，立刻映射对应建图")
    with s.group("s41-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题目特征 / 关键词", "对应经典模型", "建图核心边", "最终答案公式"],
            rows=[
                ["删最少数边断开 s, t", "最小边割", "原边容量设为 1", "dinic()"],
                ["删最少权点断开 s, t", "最小点割（拆点）", "v_{in} → v_{out} 容量 w_{v}", "dinic()"],
                ["选 A 必须选 B，收益/成本", "最大权闭合子图", "s→正, 负→t, 依赖 Inf", "sumPos - dinic()"],
                ["二分图互斥选最大权", "最大权独立集", "左→右 Inf, s→左, 右→t", "total - dinic()"],
                ["二选一 + 同选额外奖惩", "二者选其一模型", "s→u(a), u→t(b), u<->v(c)", "total - dinic()"],
            ],
            col_widths=[270, 240, 350, 292],
            row_tones=["sky", "violet", "mint", "amber", "pink"],
        )
    with s.group("s41-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "建图自检铁律：先枚举 S/T 归属的每一种可能，核对割边总权是否严格等于题意代价！", tone="sky", size=15.5)
    C.add_callout(s, "s41-call", 64, 594, 1152, 54, "网络流 90% 的分在“建图等价性”，每次敲代码前必在草稿纸画最小 2 节点验证表。", tone="mint", size=18.0)
    save_slide(s, 41, "patterns_table")


def _s42_pitfalls_1() -> None:
    s = make_slide(42, "避坑指南 · 工程红线 (1/2)", "网络流最常见的三大 WA / RE 致命失误")
    with s.group("s42-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("1", "tot 写成 0 或 Maxm 开小", [
                ("触发原因", "习惯从 0 计数 / 漏算反边", "slate"),
                ("错误写法", "tot = 0; Maxm = m + 5;", "pink"),
                ("正确写法", "tot = 1; Maxm = 2*m + 2n;", "mint"),
                ("自检口诀", "2 配 3, 有向×2 无向×4", "sky"),
            ], "pink"),
            ("2", "Inf 太小或相加溢出", [
                ("触发原因", "边权达 2^{31}-1 且累加", "slate"),
                ("错误写法", "Inf = 1e9 / LLONG_MAX", "pink"),
                ("正确写法", "const ll Inf = 1e18;", "mint"),
                ("自检口诀", "大于总权且留加法余量", "sky"),
            ], "amber"),
            ("3", "忘开 long long", [
                ("触发原因", "仅看单边容量范围", "slate"),
                ("错误写法", "int cap[], used, ans;", "pink"),
                ("正确写法", "ll cap[], used, ans;", "mint"),
                ("自检口诀", "流值容量返回值全开 ll", "sky"),
            ], "pink"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s42-call", 64, 594, 1152, 54, "养成肌肉记忆：写完 addEdge 立刻低头看两眼 tot = 1 和 Maxm！", tone="pink", size=18.0)
    save_slide(s, 42, "pitfalls_1")


def _s43_pitfalls_2() -> None:
    s = make_slide(43, "避坑指南 · 工程红线 (2/2)", "Dinic 性能与多测清空陷阱")
    with s.group("s43-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("4", "cur[u] 忘写引用 &", [
                ("触发原因", "手滑漏写引用符号", "slate"),
                ("错误写法", "for (int i = cur[u]; ...)", "pink"),
                ("正确写法", "for (int &i = cur[u]; ...)", "mint"),
                ("自检口诀", "无 & 优化失效直接 TLE", "sky"),
            ], "violet"),
            ("5", "多测漏清 head[0] 与 tot", [
                ("触发原因", "源点 s 常设为 0", "slate"),
                ("错误写法", "for (i = 1..n) head[i]=0", "pink"),
                ("正确写法", "tot = 1; 清零 0..t", "mint"),
                ("自检口诀", "从 0 清到汇点 t", "sky"),
            ], "sky"),
            ("6", "炸点误杀或误判割边", [
                ("触发原因", "额度 0 返回 / 只看满流", "slate"),
                ("错误写法", "cap[e] == 0 即割边", "pink"),
                ("正确写法", "if(!used) dep[u]=-1", "mint"),
                ("自检口诀", "跨 S→T 且满流才算割", "sky"),
            ], "violet"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s43-call", 64, 594, 1152, 54, "多测题写 reset() 时，记住源点常常是 0、汇点常常是 n+1，循环范围 0..t！", tone="sky", size=18.0)
    save_slide(s, 43, "pitfalls_2")


def _s44_quiz() -> None:
    s = make_slide(44, "课堂快检 · 当堂巩固", "4 道高频概念判断题，10 秒内秒答")
    with s.group("s44-q", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "最大流唯一吗？最小割呢？", "sky", "最大流的流量值唯一，但具体流量分配方案和最小割切法通常都不唯一。"),
            ("2", "无向图怎么建网络流边？", "mint", "连两条正边 (u→v, c) 与 (v→u, c)，或者优化为正边容量 c、反边初始容量也为 c！"),
            ("3", "P2762 里依赖边能用 1e9 吗？", "amber", "若所有正权总和 <= 1e8 可以，否则可能小于总收益导致误割；安全写法用 1e15。"),
            ("4", "Dinic 跑完后如何判割边？", "violet", "看最后一次失败 BFS 的 dep：从 dep != -1 指向 dep == -1 的原正边就是最小割边。"),
        ]
        for i, (num, q, tone, ans) in enumerate(items):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, q, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, y + 8, 522, ans, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, "考点核验 · 理解本质不背诵", tone=tone, size=14.0)
    C.add_callout(s, "s44-call", 64, 594, 1152, 54, "答对第 2 题省一半边数！无向边 (u, v, c) 等价于一条 cap=c 且反边 cap=c 的单对边。", tone="mint", size=18.0)
    save_slide(s, 44, "quiz")


def _s45_homework() -> None:
    s = make_slide(45, "课后演练 · 梯度习题", "从模板手写到建模变形的 5 道必刷题")
    with s.group("s45-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题号", "题目名称", "核心建模 / 考点", "难度"],
            rows=[
                ["洛谷 P3376", "【模板】网络最大流", "手敲 Dinic（当前弧 + 炸点）", "★★★"],
                ["洛谷 P2762", "太空飞行计划问题", "最大权闭合子图 + 方案输出", "★★★★"],
                ["洛谷 P2774", "方格取数问题", "黑白染色二分图最大权独立集", "★★★★"],
                ["洛谷 P2763", "试题库问题", "经典二分图多重匹配最大流", "★★★"],
                ["洛谷 P1345", "奶牛的电信", "最小点割（拆点限流）巩固", "★★★★"],
            ],
            col_widths=[180, 320, 480, 172],
            row_tones=["sky", "mint", "violet", "sky", "amber"],
        )
    with s.group("s45-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "刷题顺序：先盲敲 P3376 做到 10 分钟 0 bug，再依次攻克 P2762 / P2774 / P1345！", tone="sky", size=15.5)
    C.add_callout(s, "s45-call", 64, 594, 1152, 54, "卡住时先检查：是否多测没清零？s/t 有没有连错？Inf 会不会不够大？", tone="sky", size=18.0)
    save_slide(s, 45, "homework")


def _s46_card_dinic() -> None:
    s = make_slide(46, "速查卡片 · 1 / 3", "Dinic 最大流核心骨架速记")
    with s.group("s46-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "三个关键不变量", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "tot = 1：保证正反边满足 2^1=3, 4^1=5",
            "cap[i] + cap[i^1] = 原容量 c(u, v) 恒成立",
            "每轮 BFS 后 dep[t] 严格递增，最多 n - 1 轮",
            "最后一次失败 BFS 的 dep[u] != -1 是 S 侧点集",
        ], size=17.5, bullet_color=SKY, space_after=16)
        C.add_chip_in(g, 88, 514, 512, 34, "复杂度：一般图 O(n^{2}m) · 二分图 O(m√n)", tone="sky", size=14.5)
    with s.group("s46-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "手写自检 4 步", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "addEdge 是否成对插入 (u,v,c) 与 (v,u,0)",
            "bfs 是否只走 cap[i] > 0 && dep[v] == -1",
            "dfs 是否写 int &i = cur[u] 取引用",
            "是否用 long long 防止总流溢出 32 位",
        ], size=17.5, bullet_color=MINT, space_after=16)
        C.add_chip_in(g, 672, 514, 520, 34, "模板稳健性：零 STL 容器依赖，拷贝即用", tone="mint", size=14.5)
    C.add_callout(s, "s46-call", 64, 594, 1152, 54, "考前 5 分钟默写一遍 addEdge + bfs + dfs + dinic，网络流基本盘就稳了。", tone="mint", size=18.0)
    save_slide(s, 46, "card_dinic")


def _s47_card_mincut() -> None:
    s = make_slide(47, "速查卡片 · 2 / 3", "最小割建图三板斧速查")
    with s.group("s47-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "闭合子图", "sky", "s → 正权(w)\n负权 → t(|w|)\n依赖边 → Inf\nans = sumPos - flow"),
            ("2", "点割拆点", "violet", "入边连 v\n出边从 v+n 出发\n内部连 (v, v+n, w)\n点数翻倍开 2n"),
            ("3", "黑白染色", "amber", "(i+j)%2==0 连 s\n(i+j)%2==1 连 t\n相邻偶→奇连 Inf\nans = total - flow"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=22.0)
            C.add_rich_text_in(g, x + 24, y + 36, 320, txt, size=19.5, bold=True, color=C.TEXT, leading=1.85)
            C.add_chip_in(g, x + 24, 514, 320, 34, "最小割核心：让 Inf 边永不可割", tone=tone, size=14.5)
    C.add_callout(s, "s47-call", 64, 594, 1152, 54, "所有最小割建图都在用同一句话：把不能同时发生的两个状态用 Inf 边死死锁住。", tone="violet", size=18.0)
    save_slide(s, 47, "card_mincut")


def _s48_next_lec() -> None:
    s = make_slide(48, "下讲预告 · 第 67 讲", "给每条水管贴上“单价”，再给它加上“保底流量”！")
    with s.group("s48-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "最小费用最大流（MCMF）", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "每条边既有容量 f，也有单位运费 w",
            "反向边费用必须取负 -w（退流同时退钱！）",
            "SPFA + Dinic 多路增广与 vis[] 防 0 费环",
            "Primal-Dual Dijkstra 势能法告别卡 SPFA",
        ], size=17.5, bullet_color=SKY, space_after=16)
        C.add_chip_in(g, 88, 514, 512, 34, "洛谷 P3381《最小费用最大流》双模板", tone="sky", size=14.5)
    with s.group("s48-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "上下界网络流（LOJ 115–117）", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "每条管子要求流量必须在区间 [l, r] 内",
            "先把下界 l 强行灌满，统计节点余缺 bal[u]",
            "新建超级源汇 S', T' 平账判定可行流",
            "有源汇最大流 / 最小流统一套用 t→s 边转换",
        ], size=17.5, bullet_color=MINT, space_after=16)
        C.add_chip_in(g, 672, 514, 520, 34, "Stage 5 进度：已完成 16 / 21 讲", tone="mint", size=14.5)
    C.add_callout(s, "s48-call", 64, 594, 1152, 54, "下一讲（第 67 讲）：费用流与上下界网络流，把最大流引擎升级到完全体！", tone="sky", size=18.5)
    save_slide(s, 48, "next_lec")


def build_part4() -> None:
    _s37_p2774_stmt()
    _s38_p2774_graph()
    _s39_p2774_code1()
    _s40_p2774_code2()
    _s41_patterns_table()
    _s42_pitfalls_1()
    _s43_pitfalls_2()
    _s44_quiz()
    _s45_homework()
    _s46_card_dinic()
    _s47_card_mincut()
    _s48_next_lec()
