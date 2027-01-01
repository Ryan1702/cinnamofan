"""Lecture 53 Part 1 (Slides 1-16): Cover, Roadmap, DFS Edges, 3-Frame Tarjan Stack Trace, Counterexample & P3387."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 53 讲",
        title_lines=["强连通分量 (SCC)", "与缩点 DAG"],
        subtitle_en="Tarjan Algorithm · Condensed DAG · Topological DP",
        intro="把有向图中互可达的环“捏”成一个超级点！一旦环消失，整张图立刻变成支持拓扑 DP 的有向无环图（DAG）。",
        tags=[("Tarjan SCC", "sky"), ("缩点 DAG", "mint"), ("逆拓扑 DP", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 428, "缩点魔法：每个强连通环 → 1 个超级点", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "1": (826, 286, "1", "sky"),
            "2": (920, 224, "2", "sky"),
            "3": (920, 348, "3", "sky"),
            "4": (1046, 286, "4", "mint"),
            "5": (1142, 286, "5", "violet"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.2, None, True),
            ("2", "3", C.PRIMARY, 3.2, None, True),
            ("3", "1", C.PRIMARY, 3.2, None, True),
            ("3", "4", C.TONES["mint"]["strong"], 3.2, None, True),
            ("4", "5", C.TONES["violet"]["strong"], 3.2, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        M.pill_tag(g, 892, 404, 174, 30, "环 {1,2,3} → SCC 3", tone="sky", size=14.0)
        M.pill_tag(g, 1086, 404, 178, 30, "4(SCC 2) → 5(SCC 1)", tone="mint", size=14.0)
        C.add_flow_node_in(g, 814, 456, 108, 52, "SCC 3", subtitle="w1+w2+w3", tone="sky", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 926, 482, 956, 482, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 960, 456, 98, 52, "SCC 2", subtitle="w4", tone="mint", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 1062, 482, 1092, 482, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 1096, 456, 98, 52, "SCC 1", subtitle="w5", tone="violet", title_size=16.0, sub_size=14.0)
        C.add_rich_text_in(g, 764, 536, 428, "底色：蓝/绿/紫 = 3 个不同的强连通分量", size=14.8, bold=True, color=C.TEXT, align="center", leading=1.0)
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 53 讲路线：从单行道城市群到缩点 DAG DP")
    cards = [
        ("1", "概念与 DFS 边", "sky", ["单行道城市群类比", "强连通定义与性质", "有向图 4 类 DFS 边", "dfn / low 严格定义"]),
        ("2", "Tarjan 三帧动画", "mint", ["入栈标时间戳演练", "返祖边更新 low", "弹栈成块出 SCC", "横叉边 inStk 反例"]),
        ("3", "P3387 缩点 DP", "violet", ["逆拓扑序本质证明", "缩点建 DAG 技巧", "最长路转移与代码", "重边去重与多测"]),
        ("4", "P2341 与拓展", "amber", ["零出度汇点可视化", "1 汇点 vs 2 汇点", "Kosaraju 双 DFS", "高频避坑与总结"]),
    ]
    cw, ch, gap = 264.0, 344.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s2-c{i}", bounds=Rect(x, 188, cw, ch)) as g:
            by = M.card_with_badge(g, x, 188, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_bullets_in(g, x + 18, by + 18, cw - 36, items, size=17.0, bullet_color=C.TONES[tn]["strong"], space_after=19)
            M.pill_tag(g, x + cw / 2.0, 490, 174, 36, ["第 3-5 页", "第 6-11 页", "第 12-20 页", "第 21-40 页"][i], tone=tn, size=15.0)
        if i < 3:
            with s.group(f"s2-arr{i}", bounds=Rect(x + cw, 344, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 360, x + cw + gap - 4, 360, color=C.PRIMARY, width=2.8)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "前置衔接：第 18 讲拓扑排序 + DFS → 本讲让你把**任何有环有向图**一键变成 DAG！", tone="sky", size=18.0)
    M.save_slide(s, 2, "roadmap")


def _s03_analogy() -> None:
    s = M.make_slide(3, "02 · 直观类比", "强连通分量 = 单行道城市群里的「闭环片区」")
    with s.group("s3-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "图", "环内任意两点都能互达（双向通行）", tone="sky", accent_top=C.PRIMARY)
        nodes = {
            "1": (200, 290, "1", "sky"),
            "2": (488, 290, "2", "sky"),
            "3": (344, 420, "3", "sky"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.6, None, True),
            ("2", "3", C.PRIMARY, 3.6, None, True),
            ("3", "1", C.PRIMARY, 3.6, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=24, size=18.0)
        M.pill_tag(g, 344, 492, 420, 38, "在 1, 2, 3 里随便选起点终点，都能兜圈到达！", tone="sky", size=15.0)

    with s.group("s3-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "意", "为什么竞赛题最爱先「缩点」？", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 14, 516, [
            "**痛点**：原图有环时，直接跑 DP 会陷入**无限绕圈**，没有合法转移顺序！",
            "**破局**：同一个强连通分量（SCC）内的点**能重复互达**——求最长路/可达性时可以直接合并成一个超级点！",
            "**奇迹**：把每个 SCC 缩成一个点后，**新图一定是 DAG（有向无环图）！**",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 934, 492, 444, 38, "核心公式：有向图  --缩点-->  DAG + 拓扑 DP", tone="mint", size=15.5)

    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "牢记：**强连通分量（SCC）是极大互达子图**；不同 SCC 之间绝对不会再形成大环！", tone="sky", size=18.0)
    M.save_slide(s, 3, "analogy")


def _s04_dfs_edges() -> None:
    s = M.make_slide(4, "02 · DFS 搜索树", "一图分清有向图 DFS 的 4 类边")
    with s.group("s4-l", bounds=Rect(64, 156, 568, 412)) as g:
        C.add_card_in(g, 64, 156, 568, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 528, "从点 1 出发 DFS 的 4 类边（颜色语义图例）", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "1": (348, 244, "1", "sky"),
            "2": (214, 344, "2", "sky"),
            "3": (482, 344, "3", "mint"),
            "4": (214, 456, "4", "sky"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.6, None, True),
            ("2", "4", C.PRIMARY, 3.6, None, True),
            ("1", "3", C.PRIMARY, 3.6, None, True),
            ("4", "1", C.TONES["pink"]["strong"], 3.4, "6,4", True),
            ("3", "4", C.TONES["amber"]["strong"], 3.2, "6,4", True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        M.pill_tag(g, 224, 244, 108, 26, "返祖: 4→1", tone="pink", size=13.5)
        M.pill_tag(g, 368, 434, 108, 26, "横叉: 3→4", tone="amber", size=13.5)
        C.add_rich_text_in(g, 84, 520, 528, "蓝实线=**树边** · 粉虚线=**返祖边** · 橙虚线=**横叉边**", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s4-r", bounds=Rect(656, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 656, 156, 560, 412, "类", "只有返祖边 & 栈内横叉边能成环！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 680, by + 10, 512, [
            "**树边（蓝）**：首次访问新节点 `v`，递归 `tarjan(v)` 后用 `low[v]` 更新。",
            "**返祖边（粉）**：指向**祖先**（必在栈内），直接形成环，用 `dfn[v]` 更新！",
            "**横叉边（橙）**：指向另一分支，**只有当 `inStk[v]` 为真**时才属同一 SCC！",
            "**前向边**：指向子孙（已在栈内或已弹出），对 `low` 无新贡献，忽略即可。",
        ], size=16.2, bullet_color=C.TONES["violet"]["strong"], space_after=13)

    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "Tarjan 的全部秘密就一句话：**维护一个栈 `stk[]`，精准判断 `v` 还能不能回到 `u`！**", tone="violet", size=18.0)
    M.save_slide(s, 4, "dfs_edges")


def _s05_dfn_low() -> None:
    s = M.make_slide(5, "02 · 核心数组", "dfn 与 low 的精确含义：用两个整数抓住所有环")
    with s.group("s5-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "1", "dfn[u]：时间戳（访问顺序）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 16, 512, [
            "节点 `u` **第一次被 DFS 访问到**时的编号 `++clk`。",
            "一经赋值，**永远不变**。",
            "越早访问（越靠上），`dfn` 越小。",
        ], size=17.4, bullet_color=C.PRIMARY, space_after=18)
        M.pill_tag(g, 344, 486, 420, 40, "作用：唯一标记谁是「更早的祖先」", tone="sky", size=15.5)

    with s.group("s5-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "2", "low[u]：能回溯到的最小 dfn", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "从 `u` 的子树出发，通过**栈内非树边**能到达的**最小 `dfn`**。",
            "初始时 `low[u] = dfn[u]`（至少能回到自己）。",
            "如果结束时 **`low[u] == dfn[u]`**：`u` 是整个 SCC 最靠上的根！",
        ], size=17.4, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        M.pill_tag(g, 934, 486, 420, 40, "判据：dfn[u] == low[u] → 立刻弹栈出 SCC!", tone="mint", size=15.5)

    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "牢记：**每当 `low[u] == dfn[u]`，从栈顶一直弹到 `u` 为止，弹出的点恰好构成 1 个完整 SCC！**", tone="mint", size=18.0)
    M.save_slide(s, 5, "dfn_low")


def _s06_stack_f1() -> None:
    s = M.make_slide(6, "03 · 三帧动画 (1/3)", "第 1 帧：DFS 深入 1 → 2 → 3，依次入栈标 dfn/low")
    with s.group("s6-l", bounds=Rect(64, 156, 536, 412)) as g:
        C.add_card_in(g, 64, 156, 536, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 496, "正在深入访问：`1 → 2 → 3`（均在栈内）", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "1": (184, 290, "1", "sky"),
            "2": (332, 232, "2", "sky"),
            "3": (332, 356, "3", "sky"),
            "4": (482, 290, "4", "slate"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.6, None, True),
            ("2", "3", C.PRIMARY, 3.6, None, True),
            ("3", "1", C.TEXT_MUTED, 2.6, "6,4", True),
            ("3", "4", C.TEXT_MUTED, 2.6, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 84, 444, 496, "底色：蓝=**在栈内（inStk=true）** · 灰=**未访问**", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.2)
        C.add_rich_text_in(g, 84, 488, 496, "初始：`dfn=[1,2,3,-]` · `low=[1,2,3,-]`", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)

    with s.group("s6-r", bounds=Rect(624, 156, 592, 412)) as g:
        by = M.card_with_badge(g, 624, 156, 592, 412, "栈", "当前维护的全局栈 stk[]（从底到顶）", tone="sky", accent_top=C.PRIMARY)
        C.add_array_strip_in(
            g, 692, 276, ["1", "2", "3", "—"],
            cell_w=104, cell_h=58, gap=14,
            tones=["sky", "sky", "sky", "white"],
            indices=["stk[1]", "stk[2]", "stk[3]顶", "空"],
            index_size=14.5, val_size=20.0, center_in=(644, 552),
        )
        C.add_bullets_in(g, 650, 380, 540, [
            "每进入一个新点，立刻执行 **`stk[++top] = u; inStk[u] = true;`**",
            "此时点 `3` 即将扫描它的出边 `3 → 1` 和 `3 → 4`。",
        ], size=16.6, bullet_color=C.PRIMARY, space_after=14)
        M.pill_tag(g, 920, 504, 440, 38, "下一步：发现返祖边 3 → 1（点 1 在栈内!）", tone="amber", size=15.0)

    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "牢记：只有刚入栈、**`inStk[v] == true`** 的节点，才有资格通过非树边拉低 `low[u]`！", tone="sky", size=18.0)
    M.save_slide(s, 6, "stack_f1")


def _s07_stack_f2() -> None:
    s = M.make_slide(7, "03 · 三帧动画 (2/3)", "第 2 帧：遇到返祖边 3 → 1，low[3] 被拉低为 1！")
    with s.group("s7-l", bounds=Rect(64, 156, 536, 412)) as g:
        C.add_card_in(g, 64, 156, 536, 412, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 84, 174, 496, "点 3 发现边 `3 → 1` 且 `inStk[1] == true`", size=17.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        nodes = {
            "1": (184, 290, "1", "amber"),
            "2": (332, 232, "2", "sky"),
            "3": (332, 356, "3", "amber"),
            "4": (482, 290, "4", "slate"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.6, None, True),
            ("2", "3", C.PRIMARY, 3.6, None, True),
            ("3", "1", C.TONES["amber"]["strong"], 4.2, "6,4", True),
            ("3", "4", C.TEXT_MUTED, 2.6, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 84, 444, 496, "底色：橙=**正在触发返祖边更新** · 蓝=在栈内 · 灰=未访", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.2)
        C.add_rich_text_in(g, 84, 488, 496, "`low[3] = min(3, dfn[1]) = 1`！", size=16.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)

    with s.group("s7-r", bounds=Rect(624, 156, 592, 412)) as g:
        by = M.card_with_badge(g, 624, 156, 592, 412, "栈", "此时 stk[] 变化：点 4 访问完先独自弹栈！", tone="amber", accent_top=C.TONES["amber"]["strong"])
        C.add_array_strip_in(
            g, 692, 276, ["1", "2", "3", "4"],
            cell_w=104, cell_h=58, gap=14,
            tones=["amber", "sky", "amber", "mint"],
            indices=["low=1", "low=2", "low=1", "low=4(根!)"],
            index_size=14.2, val_size=20.0, center_in=(644, 552),
        )
        C.add_bullets_in(g, 650, 380, 540, [
            "接着从 `3` 走入 `4`：`4` 无出边，满足 **`dfn[4] == low[4] == 4`**！",
            "于是 **`4` 第一个被弹出**，成为 **`SCC 1`**（终点最先得小号！）。",
        ], size=16.6, bullet_color=C.TONES["amber"]["strong"], space_after=14)
        M.pill_tag(g, 920, 504, 440, 38, "注意：弹出 4 后清 inStk[4] = false！", tone="mint", size=15.0)

    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "牢记：**先弹出没有出路的 `4`（给编号 `SCC 1`）**，这就是 Tarjan 天然逆拓扑序的来源！", tone="amber", size=18.0)
    M.save_slide(s, 7, "stack_f2")


def _s08_stack_f3() -> None:
    s = M.make_slide(8, "03 · 三帧动画 (3/3)", "第 3 帧：回溯到点 1，dfn[1]==low[1] 一次弹空整个环！")
    with s.group("s8-l", bounds=Rect(64, 156, 536, 412)) as g:
        C.add_card_in(g, 64, 156, 536, 412, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 84, 174, 496, "回溯上传：`low[2] = 1`、`low[1] = 1`", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        nodes = {
            "1": (184, 290, "1", "mint"),
            "2": (332, 232, "2", "mint"),
            "3": (332, 356, "3", "mint"),
            "4": (482, 290, "4", "violet"),
        }
        edges = [
            ("1", "2", C.TONES["mint"]["strong"], 3.6, None, True),
            ("2", "3", C.TONES["mint"]["strong"], 3.6, None, True),
            ("3", "1", C.TONES["mint"]["strong"], 3.6, None, True),
            ("3", "4", C.TEXT_MUTED, 2.6, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 84, 444, 496, "底色：绿=**SCC 2 {1,2,3}** · 紫=**SCC 1 {4}（已出栈）**", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.2)
        C.add_rich_text_in(g, 84, 488, 496, "点 1 触发 `dfn[1]==low[1]==1` → 弹栈直到 `x==1`！", size=15.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)

    with s.group("s8-r", bounds=Rect(624, 156, 592, 412)) as g:
        by = M.card_with_badge(g, 624, 156, 592, 412, "出", "一次性弹出 3 → 2 → 1 组成 SCC 2！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_array_strip_in(
            g, 692, 276, ["3", "2", "1", "—"],
            cell_w=104, cell_h=58, gap=14,
            tones=["mint", "mint", "mint", "white"],
            indices=["弹第1个", "弹第2个", "x==u停!", "栈空"],
            index_size=14.2, val_size=20.0, center_in=(644, 552),
        )
        C.add_bullets_in(g, 650, 380, 540, [
            "点 `3` 和点 `2` 因为 `low=1 < dfn`，**留在栈里没弹**。",
            "直到回到环顶 `1`，才把整个闭环 **`{1, 2, 3}`** 打包成 **`SCC 2`**！",
        ], size=16.6, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        M.pill_tag(g, 920, 504, 440, 38, "验证：边 SCC2 → SCC1，满足编号 2 > 1！", tone="sky", size=15.0)

    C.add_callout(s, "s8-call", 64, 594, 1152, 58, "看懂这 3 帧就彻底悟了！**每个点入栈 1 次、出栈 1 次，总时间严格 `O(n + m)`！**", tone="mint", size=18.0)
    M.save_slide(s, 8, "stack_f3")


def _s09_instack_bug() -> None:
    s = M.make_slide(9, "03 · 致命反例", "反例打脸：为什么横叉边忘了判 inStk[v] 会全错？")
    with s.group("s9-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "错写：else low[u] = min(low[u], dfn[v]);", tone="pink", accent_top=C.TONES["pink"]["strong"])
        nodes = {
            "1": (212, 266, "1", "slate"),
            "2": (212, 390, "2", "violet"),
            "3": (472, 390, "3", "pink"),
        }
        edges = [
            ("1", "2", C.TEXT_MUTED, 3.0, None, True),
            ("1", "3", C.TEXT_MUTED, 3.0, None, True),
            ("3", "2", C.TONES["pink"]["strong"], 3.8, "6,4", True),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.0)
        M.pill_tag(g, 344, 430, 210, 28, "横叉边 3 → 2 (已弹出!)", tone="pink", size=14.0)
        C.add_rich_text_in(g, 88, 464, 512, "点 `2` 早就**出栈**成 SCC 1 了！\n若不判 `inStk[2]`，`low[3]` 会被误拉成 `dfn[2]=2 < dfn[3]=3`\n**错把 `{1, 3}` 和 `{2}` 强行粘成一个假 SCC！**", size=15.6, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.34)

    with s.group("s9-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "正写：else if (inStk[v]) low[u]=min(..., dfn[v]);", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "点 `2` 弹出时已经执行 **`inStk[2] = false`**！",
            "点 `3` 走到横叉边 `3 → 2` 时，**`inStk[2]` 为假**，直接忽略！",
            "于是 `low[3] == dfn[3] == 3`，点 `3` 正确单独弹出成为 SCC 2！",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        M.pill_tag(g, 934, 496, 448, 42, "铁律：有向图 Tarjan 的 else 后必须跟 if (inStk[v])！", tone="mint", size=15.5)

    C.add_callout(s, "s9-call", 64, 594, 1152, 58, "记住：这是有向图 SCC **排名第 1 的致命 bug**，写代码时请默念三遍 `inStk[v]`！", tone="pink", size=18.0)
    M.save_slide(s, 9, "instack_bug")


def _s10_reverse_topo() -> None:
    s = M.make_slide(10, "04 · 缩点 DAG", "Tarjan 缩点编号天然是「逆拓扑序」，省掉拓扑排序！")
    with s.group("s10-l", bounds=Rect(64, 156, 584, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 584, 412, "图", "从大到小枚举 scc = sccCnt → 1 就是正拓扑序！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_flow_node_in(g, 92, 268, 128, 64, "SCC 3", subtitle="val = 6", tone="sky", title_size=17.0, sub_size=14.5)
        C.add_arrow_in(g, 224, 300, 276, 300, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 280, 268, 128, 64, "SCC 2", subtitle="val = 4", tone="mint", title_size=17.0, sub_size=14.5)
        C.add_arrow_in(g, 412, 300, 464, 300, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 468, 268, 128, 64, "SCC 1", subtitle="val = 5", tone="violet", title_size=17.0, sub_size=14.5)
        C.add_rich_text_in(g, 92, 372, 520, "转移顺序：**`for (int u = sccCnt; u >= 1; u--)`**", size=16.8, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_card_in(g, 108, 424, 496, 86, tone="violet", radius=14)

    with s.group("s10-r", bounds=Rect(672, 156, 544, 412)) as g:
        by = M.card_with_badge(g, 672, 156, 544, 412, "省", "缩点建 DAG 只需 4 行代码", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 696, by + 16, 496, [
            "遍历原图所有有向边 `(u, v)`。",
            "只要 **`scc[u] != scc[v]`**，就在新图里加边 `dag[scc[u]].push_back(scc[v])`。",
            "无需再写 `queue` 跑 Kahn 拓扑排序，直接倒序循环 `sccCnt → 1` 做 DP！",
        ], size=16.8, bullet_color=C.PRIMARY, space_after=16)
        M.pill_tag(g, 944, 496, 444, 40, "提醒：求「路径条数」需去重重边；求 max 不用！", tone="amber", size=14.8)

    C.add_formula(
        s, "s10-dp-f",
        r"\mathrm{dp}[v] = \max(\mathrm{dp}[v],\; \mathrm{dp}[u] + \mathrm{val}[v])",
        118, 440, 476, 54, size=19.2, color=C.TONES["violet"]["text"], align="center",
        preview_text="dp[v] = max(dp[v], dp[u] + val[v])",
    )
    C.add_callout(s, "s10-call", 64, 594, 1152, 58, "牢记：**`dp` 转移前别忘了初始化 `dp[u] = max(dp[u], val[u])`**（允许以任意 SCC 为起点）！", tone="violet", size=18.0)
    M.save_slide(s, 10, "reverse_topo")


def _s11_p3387_stmt() -> None:
    s = M.make_slide(11, "05 · 母题一：P3387", "洛谷 P3387《【模板】缩点》：点权可重复走的最长路径")
    with s.group("s11-l", bounds=Rect(64, 160, 560, 396)) as g:
        by = M.card_with_badge(g, 64, 160, 560, 396, "题", "题意与关键转化", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 16, 512, [
            "给定 `n <= 10^{4}` 点、`m <= 10^{5}` 边的有向图，每点有权值 `a[i]`。",
            "找一条路径使**经过的点权之和最大**（点/边可重复走，但**点权只算 1 次**！）。",
            "**转化**：一旦进入某个 SCC，必可走遍里面**所有点** → 超级点权 **`val[k] = sum(a[x])`**！",
        ], size=16.8, bullet_color=C.PRIMARY, space_after=16)

    with s.group("s11-r", bounds=Rect(652, 160, 564, 396)) as g:
        by = M.card_with_badge(g, 652, 160, 564, 396, "步", "3 步 AC 流水线", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 696, 250, 476, 62, "① Tarjan 求 scc[1..n] 并累加 val[sccCnt]", subtitle="同一 SCC 点权全部合并", tone="sky", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 934, 314, 934, 342, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 696, 346, 476, 62, "② 跨 SCC 连边建 dag[]", subtitle="if (scc[u] != scc[v]) 连边", tone="mint", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 934, 410, 934, 438, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 696, 442, 476, 62, "③ 倒序 sccCnt → 1 做 DAG DP", subtitle="ans = max(dp[1..sccCnt])", tone="violet", title_size=16.0, sub_size=14.0)

    C.add_callout(s, "s11-call", 64, 594, 1152, 58, "只要题目出现「**可重复经过但权值只计一次**」的有向图，秒选 Tarjan 缩点！", tone="sky", size=18.0)
    M.save_slide(s, 11, "p3387_stmt")


def _s12_p3387_c1() -> None:
    M.add_code_slide(
        12, "05 · 母题一：P3387", "P3387 代码 (1/4)：Tarjan 前半（入栈与递归）", "p3387_c1",
        M.P3387_CODE, "p3387.cpp", 8, 23, [10, 11, 12, 19, 21, 22],
        "Tarjan 入口 3 行",
        [
            "`dfn[u] = low[u] = ++clk;`",
            "`stk[++top] = u; inStk[u] = true;`",
            "非树边必判 `else if (inStk[v])` 再更新 `low[u]`！",
        ],
        "数组空间",
        "`n <= 10^{4}`，所有节点数组开 `Maxn + 5` 即可。",
        "有向图 Tarjan 的核心就是 `stk` + `inStk` 双件套！",
        "sky",
    )


def _s13_p3387_c2() -> None:
    M.add_code_slide(
        13, "05 · 母题一：P3387", "P3387 代码 (2/4)：弹栈标记 SCC 并累加点权", "p3387_c2",
        M.P3387_CODE, "p3387.cpp", 24, 37, [24, 26, 30, 31, 32],
        "弹栈 4 步曲",
        [
            "`sccCnt++` 分配新超级点编号。",
            "弹出 `x = stk[top--]` 并清 **`inStk[x] = false`**。",
            "记录归属 `scc[x] = sccCnt` 并累加 `val[sccCnt] += a[x]`。",
        ],
        "边界检查",
        "`if (x == u) break;` 放在最后，确保 **SCC 根节点 `u` 自己也被弹出并计入 `val[]`！**",
        "记住：`val[]` 累加的是原图点权 **`a[x]`**，不要误写成 `a[u]`！",
        "mint",
    )


def _s14_p3387_c3() -> None:
    M.add_code_slide(
        14, "05 · 母题一：P3387", "P3387 代码 (3/4)：缩点构建新 DAG", "p3387_c3",
        M.P3387_CODE, "p3387.cpp", 51, 60, [52, 53, 58, 59],
        "建新图 2 大细节",
        [
            "外层 `for (i = 1..n)` 保证不连通图也能全部跑到！",
            "只有 **`scc[u] != scc[v]`** 才连边，彻底消除自环。",
        ],
        "重边需要去吗？",
        "求**最长路 `max`** 时重边不影响答案；若求**路径条数/方案数**，则必须排序去重或用 `unordered_set`！",
        "记住：**永远不要忘了多连通块外层循环 `if (!dfn[i]) tarjan(i);`！**",
        "violet",
    )


def _s15_p3387_c4() -> None:
    M.add_code_slide(
        15, "05 · 母题一：P3387", "P3387 代码 (4/4)：逆编号 DAG DP 求最长路", "p3387_c4",
        M.P3387_CODE, "p3387.cpp", 61, 74, [62, 64, 68, 70],
        "倒序遍历 sccCnt → 1",
        [
            "先用 `dp[u] = max(dp[u], val[u])` 允许以 `u` 为起点。",
            "再向每个后继 `v` 刷表：`dp[v] = max(dp[v], dp[u] + val[v])`。",
            "答案取所有 `dp[u]` 最大值（不一定是最后一个点！）。",
        ],
        "自测结果",
        "样例 `2 2 / 1 1 / 1 2 / 2 1` 精确输出 `2`，`g++-15 -Wall -Wextra -Werror` 零警告！",
        "恭喜！这份 74 行代码就是竞赛史上最高频的 SCC 缩点 DP 模板！",
        "amber",
    )


def _s16_p2341_stmt() -> None:
    s = M.make_slide(16, "06 · 母题二：P2341", "洛谷 P2341《受欢迎的牛》：缩点后数零出度汇点！")
    with s.group("s16-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "√", "恰有 1 个零出度 SCC → 答案 = siz[汇点]", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "A": (196, 290, "A", "sky"),
            "B": (196, 404, "B", "sky"),
            "C": (464, 348, "C", "mint"),
        }
        edges = [
            ("A", "C", C.PRIMARY, 3.4, None, True),
            ("B", "C", C.PRIMARY, 3.4, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=23, size=18.0)
        M.pill_tag(g, 464, 412, 134, 28, "out=0 (唯一汇!)", tone="mint", size=14.0)
        C.add_rich_text_in(g, 88, 466, 512, "所有其他 SCC 都能顺着边走到 `C` → **`C` 内每头牛都是明星！**", size=15.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.2)

    with s.group("s16-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "×", "有 >= 2 个零出度 SCC → 答案 = 0！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        nodes = {
            "A": (934, 276, "A", "sky"),
            "B": (792, 386, "B", "pink"),
            "C": (1076, 386, "C", "pink"),
        }
        edges = [
            ("A", "B", C.PRIMARY, 3.4, None, True),
            ("A", "C", C.PRIMARY, 3.4, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=23, size=18.0)
        M.pill_tag(g, 792, 444, 108, 26, "out = 0", tone="pink", size=13.5)
        M.pill_tag(g, 1076, 444, 108, 26, "out = 0", tone="pink", size=13.5)
        C.add_rich_text_in(g, 676, 480, 516, "`B` 和 `C` 互相看不上 → **没有任何一头牛被所有人喜欢！**", size=15.8, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.2)

    C.add_callout(s, "s16-call", 64, 594, 1152, 58, "核心定理：**DAG 中所有点都能到达某个点 `x`，当且仅当 `x` 是唯一的零出度汇点！**", tone="mint", size=18.0)
    M.save_slide(s, 16, "p2341_stmt")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_analogy()
    _s04_dfs_edges()
    _s05_dfn_low()
    _s06_stack_f1()
    _s07_stack_f2()
    _s08_stack_f3()
    _s09_instack_bug()
    _s10_reverse_topo()
    _s11_p3387_stmt()
    _s12_p3387_c1()
    _s13_p3387_c2()
    _s14_p3387_c3()
    _s15_p3387_c4()
    _s16_p2341_stmt()
