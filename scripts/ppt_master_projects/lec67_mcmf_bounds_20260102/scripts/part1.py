"""Lecture 67 Part 1 (slides 1-12): Cover, roadmap, MCMF basics, negative-cost reverse edge, SPFA+Dinic."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import MCMF_CODE, PROJ, TOTAL, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _edge_pill(g, x1, y1, x2, y2, lbl, col, *, dsh=None, off=34.0, pw=52.0):
    dx, dy = x2 - x1, y2 - y1
    d = (dx * dx + dy * dy) ** 0.5
    sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
    ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
    C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=2.8, dash=dsh)
    mx, my = (sx + ex) / 2, (sy + ey) / 2
    nx, ny = -dy / d, dx / d
    px, py = mx + nx * off, my + ny * off
    g.rect(px - pw / 2, py - 11, pw, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
    C.add_rich_text_in(g, px - pw / 2, py - 9, pw, lbl, size=14.0, bold=True, color=C.TEXT, align="center", leading=1.0)


def _s01_cover() -> None:
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip=f"Stage 5 · 第 67 讲 · 共 {TOTAL} 页",
        title_lines=["网络流 II：", "费用流与上下界网络流"],
        subtitle_en="Min-Cost Max-Flow & Circulation Bounds",
        intro="给每条管道贴上单价与保底流量：掌握 SPFA / Primal-Dual 费用流双模板，以及上下界平账万能法。",
        tags=[("退费 -w", "pink"), ("Johnson 势能", "violet"), ("平账 bal", "sky"), ("上下界三题", "mint")],
        title_size=48.0,
        chip_w=308.0,
    )
    try:
        C.add_chip_in(pv, 760, 152, 212, 32, "最大流 50 · 最小费 430", tone="sky", size=14.5)
        C.add_chip_in(pv, 986, 152, 206, 32, "下界强灌 · S'/T' 平账", tone="mint", size=14.0)
        nodes = {"S": (792, 344, "violet"), "A": (976, 250, "sky"), "B": (976, 438, "amber"), "T": (1160, 344, "mint")}
        _edge_pill(pv, 792, 344, 976, 250, "30 / ¥2", SKY, off=-36, pw=62)
        _edge_pill(pv, 792, 344, 976, 438, "20 / ¥3", AMB, off=36, pw=62)
        _edge_pill(pv, 976, 250, 976, 438, "20 / ¥1", VIO, off=44, pw=62)
        _edge_pill(pv, 976, 250, 1160, 344, "30 / ¥9", PINK, off=-36, pw=62)
        _edge_pill(pv, 976, 438, 1160, 344, "40 / ¥5", MINT, off=36, pw=62)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(pv, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(pv, 760, 502, 432, 32, "反边费用取负 -w · 退流同时退回运费", tone="pink", size=14.5)
        C.add_chip_in(pv, 760, 544, 432, 32, "容量 [l, r] 拆为保底 l 与弹性 r - l", tone="mint", size=14.5)
    finally:
        pv.__exit__(None, None, None)
    save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = make_slide(2, "学习路线 · 本讲全景", "费用流双引擎 + 上下界网络流三大模型")
    cols = [
        ("1", "费用流与 SPFA", "sky", "退费反悔", ["最小费用最大流定义", "反向边费用 -w 机制", "SPFA + Dinic 多路增广", "P3381 模板与样例手推"]),
        ("2", "Primal-Dual 势能", "violet", "告别卡 SPFA", ["Johnson 势能重赋权", "w' >= 0 不变量证明", "Dijkstra 堆优化增广", "两版费用流横评与选型"]),
        ("3", "无源汇上下界", "mint", "平账直觉", ["强行灌满保底流量 l", "净余缺 bal[u] 计算", "超级源汇 S', T' 平账", "LOJ 115 还原真实流量"]),
        ("4", "有源汇与建模", "amber", "完全体收官", ["LOJ 116 上下界最大流", "LOJ 117 上下界最小流", "拆点与方格取数 K 次", "避坑红线与速查卡片"]),
    ]
    with s.group("s2-cols", bounds=Rect(64, 152, 1152, 412)) as g:
        for i, (num, title, tone, tag, items) in enumerate(cols):
            x = 64 + i * 294
            y = card_with_badge(g, x, 152, 270, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_chip_in(g, x + 20, y, 134, 30, tag, tone=tone, size=14.5)
            C.add_bullets_in(g, x + 20, y + 48, 230, items, size=16.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            C.add_chip_in(g, x + 20, 514, 230, 32, f"第 {i + 1} 阶段核心模块", tone=tone, size=14.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 54, "核心升级：费用流沿“最便宜增广路”推水；上下界流把保底灌满后交给最大流平账。", tone="sky", size=18.0)
    save_slide(s, 2, "roadmap")


def _s03_mcmf_def() -> None:
    s = make_slide(3, "费用流基础 · 数学定义", "第一优先最大化流量，第二优先最小化总运费")
    with s.group("s3-l", bounds=Rect(64, 152, 588, 418)) as g:
        y = card_with_badge(g, 64, 152, 588, 418, "1", "最小费用最大流（MCMF）", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 6, 540, [
            "每条有向边带双参数：容量 c(u, v) 与单价 w(u, v)",
            "流过 f 单位水产生费用 f × w(u, v)",
            "字典序目标：在所有最大流里，挑总费用最小的那一个",
            "若题目求“最大费用最大流”，只需把边权取负 -w 即可",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 540, 34, "贪心定理：每次沿最小费用路增广，终态必最优", tone="sky", size=15.0)
    with s.group("s3-rc", bounds=Rect(676, 152, 540, 418)) as g:
        C.add_card_in(g, 676, 152, 540, 128, tone="sky", radius=14)
        C.add_card_in(g, 676, 300, 540, 128, tone="mint", radius=14)
        C.add_card_in(g, 676, 448, 540, 122, tone="violet", radius=14)
    C.add_formula(s, "s3-f1", r"\mathrm{cost}(f) = \sum_{(u,v) \in E} f(u, v) \cdot w(u, v)", 692, 168, 508, 96, size=21.0)
    C.add_formula(s, "s3-f2", r"w(v, u) = -w(u, v) \quad (\text{reverse arc})", 692, 316, 508, 96, size=21.0)
    C.add_formula(s, "s3-f3", r"\Delta \mathrm{cost} = f \cdot \mathrm{dis}[t]", 692, 464, 508, 90, size=23.0)
    C.add_callout(s, "s3-call", 64, 594, 1152, 54, "总费用上限可达 (总流量 × 最大单价)，务必全程使用 long long 防爆 int！", tone="amber", size=18.0)
    save_slide(s, 3, "mcmf_def")


def _s04_why_not_bfs() -> None:
    s = make_slide(4, "破局直觉 · 为什么换最短路", "无权 BFS 只看边数最少，可能选到天价冤枉路")
    with s.group("s4-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=PINK)
        C.add_rich_text_in(g, 88, 172, 512, "BFS 选 1 步直达边：费用高达 100！", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        nodes = {"S": (140, 344, "violet"), "M": (344, 250, "sky"), "T": (548, 344, "amber")}
        _edge_pill(g, 140, 344, 548, 344, "1 / ¥100", PINK, off=34, pw=72)
        _edge_pill(g, 140, 344, 344, 250, "1 / ¥2", SKY, off=-36, pw=62)
        _edge_pill(g, 344, 250, 548, 344, "1 / ¥3", SKY, off=-36, pw=62)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 88, 514, 512, 34, "Dinic 的 BFS 分层按“步数”走，完全无视单价", tone="pink", size=15.0)
    with s.group("s4-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 172, 520, "费用最短路选 S → M → T：总费用仅 5！", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        nodes = {"S": (724, 344, "violet"), "M": (932, 250, "mint"), "T": (1140, 344, "amber")}
        _edge_pill(g, 724, 344, 1140, 344, "1 / ¥100", C.TONES["slate"]["strong"], dsh="6 4", off=34, pw=72)
        _edge_pill(g, 724, 344, 932, 250, "1 / ¥2", MINT, off=-36, pw=62)
        _edge_pill(g, 932, 250, 1140, 344, "1 / ¥3", MINT, off=-36, pw=62)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 672, 514, 520, 34, "以边权 cost[i] 为距离跑最短路，每次挑最便宜路径", tone="mint", size=15.0)
    C.add_callout(s, "s4-call", 64, 594, 1152, 54, "只要把 Dinic 里的 BFS 换成最短路，就从“最大流”自然进化为“费用流”！", tone="sky", size=18.0)
    save_slide(s, 4, "why_not_bfs")


def _s05_neg_rev() -> None:
    s = make_slide(5, "核心机制 · 退费反悔边", "反向边为什么要设费用 -w？因为撤销要退钱！")
    with s.group("s5-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=PINK)
        C.add_rich_text_in(g, 88, 174, 1104, "正反边对称记账：正推收钱 +w，反退退钱 -w", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        ux, vx, uy = 260, 980, 326
        C.add_arrow_in(g, ux + 30, uy - 20, vx - 32, uy - 20, color=SKY, width=3.4)
        g.rect(520, uy - 58, 200, 30, rx=8, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.4)
        C.add_rich_text_in(g, 520, uy - 53, 200, "正边: cap=c, cost=+w", size=16.0, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, vx - 30, uy + 22, ux + 32, uy + 22, color=PINK, width=3.0, dash="7 5")
        g.rect(520, uy + 32, 200, 30, rx=8, fill=C.TONES["pink"]["fill"], stroke=PINK, stroke_width=1.4)
        C.add_rich_text_in(g, 520, uy + 37, 200, "反边: cap=0, cost=-w", size=16.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_graph_node_in(g, ux, uy, 26, "u", tone="sky", size=18.5)
        C.add_graph_node_in(g, vx, uy, 26, "v", tone="mint", size=18.5)
        C.add_chip_in(g, 96, 444, 512, 42, "第一次走 u→v 推 1 单位：付钱 +w，给反边充容量 1", tone="sky", size=16.0)
        C.add_chip_in(g, 648, 444, 512, 42, "后续走 v→u 退 1 单位：退钱 -w，总账净费用 = 0！", tone="pink", size=16.0)
        C.add_chip_in(g, 96, 504, 1064, 38, "正因反向边带负权 -w，普通 Dijkstra 不能直接跑在初始图上，必须用 SPFA 或加 Johnson 势能！", tone="amber", size=16.0)
    C.add_callout(s, "s5-call", 64, 594, 1152, 54, "记法：cap[i] 扣掉的每一分流量，都同时带着一张面值为 -cost[i] 的全额退款券。", tone="pink", size=18.0)
    save_slide(s, 5, "neg_rev")


def _s06_neg_cycle() -> None:
    s = make_slide(6, "正确性边界 · 负费环", "为什么只要沿最短路增广，残留图绝不会出现新负环？")
    with s.group("s6-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "归纳不变量（假设初始无负环）", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "初始图所有正边费用 >= 0，显然没有负费环",
            "沿最短路 P 增广后，只新增 P 的反向边",
            "若出现新负环 C，它必含至少一条新反边",
            "把 C 和 P 合并抵消，可得更短的 s→t 路径，矛盾！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "推论：每次增广后的平均单价必单调不降（凸性！）", tone="mint", size=14.5)
    with s.group("s6-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "什么时候会遇到“0 费环”？", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "完全合法！只要有两条费用为 0 的边互指就会成环",
            "若用多路增广 DFS 且不加 `vis[]` 标记",
            "满足 dis[v] == dis[u] + 0 的 DFS 会无限绕圈栈溢出！",
            "加 `vis[u] = true; ... vis[u] = false;` 瞬间彻底免疫",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "红线：SPFA+Dinic 的 DFS 必须维护 vis[] 防 0 费环", tone="pink", size=14.5)
    C.add_callout(s, "s6-call", 64, 594, 1152, 54, "只要存在费用为 0 的边，Dinic 版费用流的 dfs 就一定要加 `vis[]` 回溯锁！", tone="pink", size=18.0)
    save_slide(s, 6, "neg_cycle")


def _s07_spfa_dinic_flow() -> None:
    s = make_slide(7, "引擎 1 · SPFA + Dinic", "把分层图替换成“最短路 DAG”的完整流程图")
    with s.group("s7-flow", bounds=Rect(64, 164, 1152, 168)) as g:
        steps = [
            ("1. SPFA 最短路", "求 dis[1..n] (cap>0)", "sky"),
            ("2. 判达汇点", "dis[t] == Inf 则结束", "violet"),
            ("3. 重置 cur[]", "memcpy(cur, head)", "amber"),
            ("4. DFS 多路增广", "走 dis[v]=dis[u]+w", "mint"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
        g.path("M 1080 294 L 1080 322 L 192 322 L 192 296", fill="none", stroke=SKY, stroke_width=2.4, dash="7 5", marker_end="arrow")
        C.add_chip_in(g, 484, 306, 288, 28, "累计 maxflow 与 mincost", tone="sky", size=14.0)
    with s.group("s7-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=MINT)
        C.add_rich_text_in(g, 88, 376, 1104, "和普通 Dinic 相比，只改动了哪 4 处细节？", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "边结构体增加 cost[] 数组，反边设为 -w",
            "bfs() 替换为 spfa()，松弛条件为 dis[v] > dis[u] + cost[i]",
            "dfs() 的前向边条件改为 dis[v] == dis[u] + cost[i] 且 !vis[v]",
            "每成功推流 f 单位，立即累加 mincost += f * cost[i]",
        ], size=17.5, bullet_color=MINT, space_after=11)
        C.add_chip_in(g, 88, 526, 1104, 30, "代码仅比 Dinic 多 20 行，是 OI / 蓝桥杯最常用的费用流模板", tone="mint", size=14.5)
    C.add_callout(s, "s7-call", 64, 594, 1152, 54, "小细节：dfs 结束回溯时记得写 `vis[u] = false;`，否则别的路径无法再经过 u！", tone="amber", size=18.0)
    save_slide(s, 7, "spfa_dinic_flow")


def _s08_p3381_stmt() -> None:
    s = make_slide(8, "母题实战 · 洛谷 P3381", "【模板】最小费用最大流：范围与样例")
    with s.group("s8-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "题目要求与范围", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "点数 n <= 5000，有向边数 m <= 50000",
            "输出两个整数：最大流量 + 最小总费用",
            "边权容量与单价均非负（无初始负环）",
            "可能存在重边与 0 费边，务必加 `vis[]`",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "数组：Maxn = 5005, Maxm = 100005, Inf = 1e18", tone="sky", size=14.5)
    with s.group("s8-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 172, 520, "样例图（s = 4, t = 3 → 50 280）", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        nodes = {"4": (720, 346, "violet"), "2": (932, 256, "sky"), "1": (932, 436, "mint"), "3": (1140, 346, "amber")}
        _edge_pill(g, 720, 346, 932, 256, "30/¥2", SKY, off=-36, pw=54)
        # 4->3 pill shifted left (t=0.28) below edge; 2->1 pill shifted down (t=0.72) right of edge
        C.add_arrow_in(g, 747, 346, 1111, 346, color=AMB, width=2.8)
        g.rect(790, 360, 54, 22, rx=6, fill="#FFFFFF", stroke=AMB, stroke_width=1.2)
        C.add_rich_text_in(g, 790, 362, 54, "20/¥3", size=14.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        _edge_pill(g, 932, 256, 1140, 346, "20/¥1", MINT, off=-36, pw=54)
        C.add_arrow_in(g, 932, 283, 932, 407, color=VIO, width=2.8)
        g.rect(948, 368, 54, 22, rx=6, fill="#FFFFFF", stroke=VIO, stroke_width=1.2)
        C.add_rich_text_in(g, 948, 370, 54, "30/¥9", size=14.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        _edge_pill(g, 932, 436, 1140, 346, "40/¥5", PINK, off=36, pw=54)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 672, 514, 520, 34, "3 条路径：20×3 + 20×3 + 10×16 = 280", tone="mint", size=14.5)
    C.add_callout(s, "s8-call", 64, 594, 1152, 54, "注意：P3381 样例 s=4, t=3，和 P3376 完全同拓扑，只是多了单价列！", tone="sky", size=18.0)
    save_slide(s, 8, "p3381_stmt")


def _s09_mcmf_code1() -> None:
    add_code_slide(
        9, "代码精讲 · p3381_mcmf.cpp (1/4)", "全局变量与带负费反边的 addEdge",
        "mcmf_code_1", MCMF_CODE, "p3381_mcmf.cpp", 10, 25, [12, 13, 19, 24],
        "关键字段", [
            "tot 初值必须为 1，成对存边",
            "正边费用 w，反边费用必须为 -w",
            "`maxflow` 与 `mincost` 均开 long long",
        ],
        "为什么不用 memset dis？", "long long 的 Inf = 1e18 不能用 memset 0x3f 精确赋值，直接用 for 循环更安全。",
        "记住：反边初始 cap = 0 且 cost = -w，退流时自动扣回原运费。", "sky",
    )


def _s10_mcmf_code2() -> None:
    add_code_slide(
        10, "代码精讲 · p3381_mcmf.cpp (2/4)", "SPFA 求当前残留图上的最小费用路",
        "mcmf_code_2", MCMF_CODE, "p3381_mcmf.cpp", 29, 43, [33, 36, 37, 38],
        "实现细节", [
            "dis[1..n] 初始化为 Inf = 1e18",
            "inq[u] 记录节点当前是否在队列中",
            "每轮入队前清空 inq[u] = false",
        ],
        "边界提醒", "如果源点 s == 0 或汇点 t > n，务必把初始化循环改成 0..t！",
        "SPFA 结束时若 dis[t] < Inf，说明仍存在至少一条可增广的最便宜路径。", "mint",
    )


def _s11_mcmf_code3() -> None:
    add_code_slide(
        11, "代码精讲 · p3381_mcmf.cpp (3/4)", "SPFA 松弛与终止判据（dis[t] < Inf）",
        "mcmf_code_3", MCMF_CODE, "p3381_mcmf.cpp", 44, 59, [47, 49, 52, 58],
        "核心三行", [
            "只有 cap[i] > 0 才能松弛",
            "用 dis[u] + cost[i] 严格更新",
            "返回 dis[t] < Inf 判断是否终止",
        ],
        "为什么不用 <=？", "若改成 >= 或 <=，0 费环会导致 SPFA 永远入队死循环！",
        "严格小于 `dis[v] > dis[u] + cost[i]` 是 SPFA 遇 0 费环不死机的底线。", "violet",
    )


def _s12_mcmf_code4() -> None:
    add_dual_code_slide(
        12, "代码精讲 · p3381_mcmf.cpp (4/4)", "DFS 多路增广（含 `vis[]` 防 0 费环）与主控",
        "mcmf_code_4", MCMF_CODE, "p3381_mcmf.cpp",
        63, 78, [64, 71, 75, 76],
        79, 94, [82, 84, 91, 93],
        "写完必查三件套：`vis[u] = true`、`vis[u] = false`、`if (used == limit) break;`（别提前 return 漏解 vis!）。", "amber",
    )


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_mcmf_def()
    _s04_why_not_bfs()
    _s05_neg_rev()
    _s06_neg_cycle()
    _s07_spfa_dinic_flow()
    _s08_p3381_stmt()
    _s09_mcmf_code1()
    _s10_mcmf_code2()
    _s11_mcmf_code3()
    _s12_mcmf_code4()
