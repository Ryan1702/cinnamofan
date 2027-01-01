"""Lecture 52 Part 1 (Slides 1-16): Cover, Roadmap, Boruvka Analogy, 2-Round Merge Trace, Tie-Breaking & CF 888G."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 52 讲",
        title_lines=["Boruvka 算法与", "MST 高级变形"],
        subtitle_en="Boruvka MST · 0-1 Trie Xor-MST · Kruskal Reconstruction Tree",
        intro="每个连通块同时找自己最便宜的出边修桥！每轮连通块数量至少减半，再解锁隐式完全图 MST 与 Kruskal 重构树。",
        tags=[("Boruvka 算法", "sky"), ("Xor-MST / Trie", "mint"), ("Kruskal 重构树", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 428, "每轮并购：6 块 → 3 块 → 1 块（最多 log n 轮）", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_flow_node_in(g, 796, 210, 168, 56, "第 1 轮：6 块", subtitle="各自选最小出边", tone="sky", title_size=16.5, sub_size=14.0)
        C.add_arrow_in(g, 968, 238, 1018, 238, color=C.PRIMARY, width=2.6)
        C.add_flow_node_in(g, 1022, 210, 146, 56, "剩余 <= 3 块", subtitle="规模直接减半!", tone="mint", title_size=16.5, sub_size=14.0)
        nodes = {
            "V": (978, 344, "8", "violet"),
            "L": (886, 428, "5", "sky"),
            "R": (1070, 428, "3", "mint"),
            "1": (836, 502, "1", "slate"),
            "2": (936, 502, "2", "slate"),
            "3": (1020, 502, "3", "slate"),
            "4": (1120, 502, "4", "slate"),
        }
        edges = [
            ("V", "L", C.TONES["violet"]["strong"], 3.0, None, False),
            ("V", "R", C.TONES["violet"]["strong"], 3.0, None, False),
            ("L", "1", C.PRIMARY, 2.6, None, False),
            ("L", "2", C.PRIMARY, 2.6, None, False),
            ("R", "3", C.TONES["mint"]["strong"], 2.6, None, False),
            ("R", "4", C.TONES["mint"]["strong"], 2.6, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=18, size=15.0)
        C.add_rich_text_in(g, 764, 540, 428, "Kruskal 重构树：虚点点权 = 边权（天然大根/小根堆）", size=14.6, bold=True, color=C.TEXT, align="center", leading=1.0)
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 52 讲路线：Boruvka、Xor-MST 与重构树")
    cards = [
        ("1", "Boruvka 核心", "sky", ["多岛同时修桥类比", "2 轮合并逐帧动画", "O(log n) 轮数证明", "同权环防成环反例"]),
        ("2", "CF 888G Xor-MST", "mint", ["完全图 O(n^2) 痛点", "0-1 Trie 按位分治", "跨子树求最小异或", "69 行 verified 代码"]),
        ("3", "Kruskal 重构树", "violet", ["边权变虚点点权", "堆序单调性魔法", "倍增跳点锁可达子树", "P4768 归程完整实现"]),
        ("4", "高级变形与总结", "amber", ["严格次小生成树", "三 MST 算法选型", "6 大高频避坑清单", "课后巩固与预告"]),
    ]
    cw, ch, gap = 264.0, 344.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s2-c{i}", bounds=Rect(x, 188, cw, ch)) as g:
            by = M.card_with_badge(g, x, 188, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_bullets_in(g, x + 18, by + 18, cw - 36, items, size=17.0, bullet_color=C.TONES[tn]["strong"], space_after=19)
            M.pill_tag(g, x + cw / 2.0, 490, 174, 36, ["第 3-7 页", "第 8-14 页", "第 15-24 页", "第 25-40 页"][i], tone=tn, size=15.0)
        if i < 3:
            with s.group(f"s2-arr{i}", bounds=Rect(x + cw, 344, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 360, x + cw + gap - 4, 360, color=C.PRIMARY, width=2.8)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "前置衔接：第 21 讲 Kruskal / Prim + 第 39 讲 0-1 Trie → 彻底打通高级 MST 全家桶！", tone="sky", size=18.0)
    M.save_slide(s, 2, "roadmap")


def _s03_analogy() -> None:
    s = M.make_slide(3, "02 · 直观类比", "Boruvka = 群岛“每轮同时建最短跨岛桥”！")
    with s.group("s3-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "痛", "Kruskal 与 Prim 在隐式完全图面前吃瘪", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 12, 512, [
            "假如题目给你 `n = 2 × 10^{5}` 个点，任意两点 `(i, j)` 之间都有边，边权 = `a[i] ^ a[j]`（或 `|x[i] - x[j]|`）。",
            "总边数高达 **`n(n-1)/2` ~ `2 × 10^{10}`**！",
            "连边表都存不下，Kruskal / Prim **直接 MLE + TLE！**",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=15)
        M.pill_tag(g, 344, 496, 420, 40, "破局：绝不枚举全部边，只查「每个块的最小出边」！", tone="pink", size=15.0)

    with s.group("s3-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "巧", "Boruvka 两步循环（天然并行！）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 696, 250, 476, 66, "① 为每个连通块找最便宜的跨块边", subtitle="用 Trie / 线段树 / 排序快速查询", tone="sky", title_size=16.2, sub_size=14.0)
        C.add_arrow_in(g, 934, 318, 934, 350, color=C.PRIMARY, width=2.6)
        C.add_flow_node_in(g, 696, 354, 476, 66, "② 并查集批量合并所有选中边", subtitle="连通块数量至少砍半！", tone="mint", title_size=16.2, sub_size=14.0)
        C.add_card_in(g, 718, 456, 432, 74, tone="mint", radius=14)

    C.add_formula(
        s, "s3-round-f",
        r"\mathrm{rounds} \le \lceil \log_2 n \rceil \approx 18",
        730, 466, 408, 54, size=20.0, color=C.TONES["mint"]["text"], align="center",
        preview_text="rounds <= ceil(log2 n) ~ 18",
    )
    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "牢记：**只要能用数据结构快速查「块外最小边」，Boruvka 就能把 `O(n^2)` 降成 `O(n log^2 n)`！**", tone="mint", size=18.0)
    M.save_slide(s, 3, "analogy")


def _s04_round1() -> None:
    s = M.make_slide(4, "02 · 两轮演练 (1/2)", "第 1 轮：6 个独立点各自选出最小出边并合并！")
    with s.group("s4-l", bounds=Rect(64, 156, 560, 412)) as g:
        C.add_card_in(g, 64, 156, 560, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 520, "6 个连通块同时寻找各自最小出边（蓝实线=选中）", size=16.6, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "1": (160, 276, "1", "sky"),
            "2": (160, 412, "2", "sky"),
            "3": (344, 276, "3", "mint"),
            "4": (344, 412, "4", "mint"),
            "5": (528, 276, "5", "violet"),
            "6": (528, 412, "6", "violet"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 4.0, None, False),
            ("3", "4", C.TONES["mint"]["strong"], 4.0, None, False),
            ("5", "6", C.TONES["violet"]["strong"], 4.0, None, False),
            ("1", "3", C.TEXT_MUTED, 2.0, "6,4", False),
            ("4", "6", C.TEXT_MUTED, 2.0, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 84, 492, 520, "底色：蓝/绿/紫 = 第 1 轮合并后的 3 个新连通块", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s4-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "1", "第 1 轮各块最优出边账本", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 676, by + 12, 516, 232,
            headers=["连通块", "最小出边", "边权", "合并结果"],
            rows=[
                ["{1} / {2}", "(1, 2)", "1", "蓝块 {1, 2}"],
                ["{3} / {4}", "(3, 4)", "2", "绿块 {3, 4}"],
                ["{5} / {6}", "(5, 6)", "1", "紫块 {5, 6}"],
            ],
            col_widths=[132, 126, 94, 164],
            header_size=16.5, cell_size=15.8,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "violet"],
        )
        M.pill_tag(g, 934, 492, 464, 40, "6 块 → 仅剩 3 块！（即使最坏互指两两合并也必减半）", tone="mint", size=15.0)

    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "牢记：**本轮所有块选边全部互不干扰**，每块只管贪心挑自己最便宜的那条桥！", tone="sky", size=18.0)
    M.save_slide(s, 4, "round1")


def _s05_round2() -> None:
    s = M.make_slide(5, "02 · 两轮演练 (2/2)", "第 2 轮：3 块再选跨块边 → 直接合并成唯一 MST！")
    with s.group("s5-l", bounds=Rect(64, 156, 560, 412)) as g:
        C.add_card_in(g, 64, 156, 560, 412, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 84, 174, 520, "第 2 轮选中 `(1,3)` 和 `(4,6)` → 全部连通！", size=16.6, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        nodes = {
            "A": (176, 336, "A", "sky"),
            "B": (344, 336, "B", "mint"),
            "C": (512, 336, "C", "violet"),
        }
        edges = [
            ("A", "B", C.TONES["amber"]["strong"], 4.2, None, False),
            ("B", "C", C.TONES["amber"]["strong"], 4.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=26, size=18.0)
        M.pill_tag(g, 260, 276, 78, 26, "w = 4", tone="amber", size=14.0)
        M.pill_tag(g, 428, 276, 78, 26, "w = 5", tone="amber", size=14.0)
        C.add_rich_text_in(g, 84, 434, 520, "MST 总权值 = `(1 + 2 + 1) + (4 + 5) = 13`！\n此时仅剩 `1` 个连通块，算法立刻终止！", size=16.2, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.38)

    with s.group("s5-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "证", "为什么最多只要 ceil(log2 n) 轮？", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "最坏情况是所有连通块**恰好两两互选**（如 A-B、C-D）。",
            "即便如此，每轮连通块总数 `k` 也至少变成 **`floor(k / 2)`**！",
            "`n = 2 × 10^{5}` 时最多 **`18` 轮**必然收工！",
        ], size=16.8, bullet_color=C.TONES["violet"]["strong"], space_after=16)
        M.pill_tag(g, 934, 492, 448, 40, "工程提示：合并前再判 if (find(u) != find(v)) 防重复计!", tone="amber", size=14.8)

    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "记住：同一轮里 A 选了 B 且 B 也选了 A，**并查集判重合并后边权只加 1 次！**", tone="mint", size=18.0)
    M.save_slide(s, 5, "round2")


def _s06_tie_breaking() -> None:
    s = M.make_slide(6, "02 · 致命反例", "同权环反例：如果不统一比较 (w, edgeId)，会选出环！")
    with s.group("s6-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "错法：等权边随便挑 → 三角形选成环！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        nodes = {
            "1": (344, 260, "1", "pink"),
            "2": (214, 392, "2", "pink"),
            "3": (474, 392, "3", "pink"),
        }
        edges = [
            ("1", "2", C.TONES["pink"]["strong"], 3.6, None, True),
            ("2", "3", C.TONES["pink"]["strong"], 3.6, None, True),
            ("3", "1", C.TONES["pink"]["strong"], 3.6, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 88, 452, 512, "三条边权值全是 `5`：1 选 2、2 选 3、3 选 1 → **形成环！**\n如果没判 `find(u) != find(v)`，总权值多算一条 `5`！", size=15.8, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.38)

    with s.group("s6-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "正法：严格全序 (w, id) + 合并判重", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 14, 516, [
            "比较两条候选边时，用二元组 **`(w, id)`** 打破平局（所有块用同一把尺子，绝对不会形成等权环！）。",
            "同时在合并阶段**必加保险**：先判 `if (find(u) != find(v))`，再分别执行 `merge(u, v)` 与 `ans += w`。",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        M.pill_tag(g, 934, 488, 444, 40, "双重保险：全序 (w, id) + 并查集判重 = 零 bug！", tone="mint", size=15.0)

    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "牢记：**Boruvka 遇到相同边权时，二元组比较 `(w, id)` 是铁律！**", tone="amber", size=18.0)
    M.save_slide(s, 6, "tie_breaking")


def _s07_mst_compare() -> None:
    s = M.make_slide(7, "02 · 三强对比", "Kruskal / Prim / Boruvka 横向选型总表")
    with s.group("s7-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["算法", "时间复杂度", "最擅长图型", "典型代表题"],
            rows=[
                ["Kruskal", "O(m log m)", "稀疏图、需构造重构树", "模板 MST / P4768 归程"],
                ["Prim (堆优化)", "O(m log n) / O(n^2)", "边极其稠密的显式完全图", "平面坐标欧氏 MST"],
                ["Boruvka", "O((n + m) log n)", "边权有公式的隐式完全图", "CF 888G Xor-MST"],
            ],
            col_widths=[220, 260, 360, 312],
            header_size=18.0, cell_size=16.8,
            aligns=["center"] * 4,
            row_tones=["sky", "violet", "mint"],
        )
    C.add_callout(s, "s7-call", 64, 536, 1152, 62, "选型口诀：**稀疏用 Kruskal；显式稠密用 Prim；隐式边权公式（异或/曼哈顿）上 Boruvka！**", tone="sky", size=18.0)
    M.save_slide(s, 7, "mst_compare")


def _s08_cf888g_stmt() -> None:
    s = M.make_slide(8, "03 · 母题一：CF 888G", "CF 888G《Xor-MST》：用 0-1 Trie 按位分治！")
    with s.group("s8-l", bounds=Rect(64, 156, 568, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 568, 412, "图", "在 0-1 Trie 上自顶向下切分左右子树！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "u": (348, 250, "u", "violet"),
            "0": (214, 356, "0", "sky"),
            "1": (482, 356, "1", "mint"),
        }
        edges = [
            ("u", "0", C.PRIMARY, 3.6, None, False),
            ("u", "1", C.TONES["mint"]["strong"], 3.6, None, False),
            ("0", "1", C.TONES["amber"]["strong"], 3.4, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.5)
        M.pill_tag(g, 348, 396, 198, 28, "仅需 1 条最小跨子树边!", tone="amber", size=14.0)
        C.add_rich_text_in(g, 88, 456, 520, "左子树最高位全 `0`，右子树最高位全 `1`：\n**同子树内部边权 `< 2^{bit}`，一定先于跨边合并！**", size=15.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.38)

    with s.group("s8-r", bounds=Rect(656, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 656, 156, 560, 412, "巧", "为什么总复杂度只有 O(n log^2 V)？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 680, by + 12, 512, [
            "数组 `a[1..n]` **排序后**，同一个 Trie 节点里的数占据**连续区间 `[L[u], R[u]]`**！",
            "在节点 `u` 处，枚举左子树每个 `a[i]` 去右子树 `rs` 查最小异或。",
            "每个数在 Trie 每一层最多被查 `1` 次 → 总查询次数 **`<= n log V`**！",
        ], size=16.4, bullet_color=C.PRIMARY, space_after=15)
        M.pill_tag(g, 936, 496, 444, 40, "提示：按小子树枚举可进一步压常数！", tone="sky", size=15.0)

    C.add_callout(s, "s8-call", 64, 594, 1152, 58, "牢记：**CF 888G 是「Boruvka 思想 + 0-1 Trie 分治」的教科书级神题！**", tone="mint", size=18.0)
    M.save_slide(s, 8, "cf888g_stmt")


def _s09_cf888g_c1() -> None:
    M.add_code_slide(
        9, "03 · 母题一：CF 888G", "CF 888G 代码 (1/3)：insert() 记录连续区间 [L, R]", "cf888g_c1",
        M.CF888G_CODE, "cf888g.cpp", 7, 21, [13, 15, 16, 19],
        "排序带来的神级性质",
        [
            "插入前先执行 `sort(a + 1, a + n + 1)`。",
            "首次创建节点 `tot` 时记录 **`L[tot] = idx`**。",
            "每次经过节点 `u` 都更新 **`R[u] = idx`**。",
        ],
        "注意空间",
        "`n <= 2e5, 30 位` → Trie 节点最多 `30 * n`，开 `Maxn * 30 + 5`；`ans` 必开 **`long long`！**",
        "每个 Trie 子树直接对应原数组里的一个连续下标区间！",
        "sky",
    )


def _s10_cf888g_c2() -> None:
    M.add_code_slide(
        10, "03 · 母题一：CF 888G", "CF 888G 代码 (2/3)：queryMin() 在右子树找最小异或", "cf888g_c2",
        M.CF888G_CODE, "cf888g.cpp", 22, 37, [25, 28, 29, 32, 33],
        "贪心走同位",
        [
            "从第 `bit` 位往下走：**优先走与 `x` 当前位相同的分支 `b`**（异或贡献为 `0`）。",
            "无路可走时被迫走 `b ^ 1`，将答案 `res |= (1 << i)`。",
        ],
        "易错细节",
        "传入的 `u` 必须是**当前层的右子树根 `rs`**（`bit - 1`），绝不能从全局根 `1` 重新开始！注意每层返回后仍需继续递归 `solve(ls)` 与 `solve(rs)`。",
        "记住：这正是第 39 讲 0-1 Trie 贪心的经典复用！",
        "mint",
    )


def _s11_cf888g_c3a() -> None:
    M.add_code_slide(
        11, "03 · 母题一：CF 888G", "CF 888G 代码 (3/4)：solve() 递归入口与判双子树", "cf888g_c3a",
        M.CF888G_CODE, "cf888g.cpp", 38, 45, [40, 42, 43],
        "按位分治前半段",
        [
            "边界：`!u || bit < 0` 时直接返回。",
            "取出当前节点 `u` 的左右儿子 `ls = ch[u][0]` 与 `rs = ch[u][1]`。",
            "只有当 `ls && rs` 同时存在时，才需要找跨位桥边！",
        ],
        "拆分展示更清晰",
        "Allman 多行展开、字号加大，一眼看清分治边界与双子树判断！",
        "宁可多拆 1 页，也绝不把整个分治函数挤在一个小框里！",
        "violet",
    )


def _s12_cf888g_c3b() -> None:
    M.add_code_slide(
        12, "03 · 母题一：CF 888G", "CF 888G 代码 (4/4)：solve() 枚举跨边与子问题", "cf888g_c3b",
        M.CF888G_CODE, "cf888g.cpp", 46, 55, [48, 49, 51, 53, 54],
        "按位分治后半段",
        [
            "枚举 `L[ls]..R[ls]` 在 `rs` 中找最小异或，加上当前位 `(1 << bit)`。",
            "累加最小跨边 `ans += best;`。",
            "最后递归 `solve(ls, bit - 1)` 与 `solve(rs, bit - 1)`。",
        ],
        "自测结果",
        "样例 `5 / 1 2 3 4 5` 精确输出 **`8`**（`2^3=1, 1^3=2, 4^5=1, 1^5=4`），零警告通过！",
        "恭喜！这份 69 行代码把 `2 × 10^{10}` 条边的完全图 MST 秒杀至 0.2s！",
        "violet",
    )


def _s12_krt_idea() -> None:
    s = M.make_slide(13, "04 · Kruskal 重构树", "把「边权」变成「虚点点权」：解锁路径瓶颈子树！")
    with s.group("s12-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "法", "边 (u, v, w) 变身虚点 p (val = w)", tone="violet", accent_top=C.TONES["violet"]["strong"])
        nodes_l = {"u": (152, 304, "u", "sky"), "v": (268, 304, "v", "sky")}
        M.draw_graph(g, nodes_l, [("u", "v", C.TONES["violet"]["strong"], 3.4, None, False)], r=20, size=16.5)
        M.pill_tag(g, 210, 260, 64, 24, "w", tone="violet", size=14.0)
        C.add_arrow_in(g, 302, 304, 358, 304, color=C.TONES["violet"]["strong"], width=3.0)
        nodes_r = {"p": (462, 266, "w", "violet"), "ul": (404, 344, "u", "sky"), "vr": (520, 344, "v", "sky")}
        M.draw_graph(g, nodes_r, [("p", "ul", C.PRIMARY, 2.8, None, False), ("p", "vr", C.PRIMARY, 2.8, None, False)], r=20, size=16.5)
        C.add_bullets_in(g, 88, 386, 512, [
            "合并 `fu, fv` 时新建虚点 `++nodeCnt`，记 `val[nodeCnt] = w`。",
            "令 **`fa[fu] = fa[fv] = nodeCnt`**，原图点全为叶子！",
        ], size=16.0, bullet_color=C.TONES["violet"]["strong"], space_after=12)
        M.pill_tag(g, 344, 502, 444, 38, "结论：总点数恰好 2n - 1，原图点全是叶子！", tone="violet", size=15.0)

    with s.group("s12-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "神", "三大逆天性质（秒杀 NOI 题！）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 676, by + 12, 516, [
            "**二叉堆单调性**：从叶子往上走，虚点点权严格单调（降序建树 → 越往上越小！）。",
            "**瓶颈即 LCA**：原图 `u → v` 路径最大/最小边权 = **`val[LCA(u, v)]`**！",
            "**可达即子树**：从 `v` 出发只走海拔 `> p` 的边能到达的**所有点**，恰好是倍增最高祖先的**整棵子树！**",
        ], size=16.4, bullet_color=C.PRIMARY, space_after=15)

    C.add_callout(s, "s12-call", 64, 594, 1152, 58, "牢记：**遇「只走边权 `> p` 或 `<= p` 的边能到达的点集查询」→ 无脑上 Kruskal 重构树！**", tone="violet", size=18.0)
    M.save_slide(s, 13, "krt_idea")


def _s13_krt_f1() -> None:
    s = M.make_slide(14, "04 · 两帧动画 (1/2)", "第 1 帧：原图按海拔降序排序（10 → 6 → 3）")
    with s.group("s13-l", bounds=Rect(64, 156, 560, 412)) as g:
        C.add_card_in(g, 64, 156, 560, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 520, "原带海拔无向图（数字 = 海拔限制 a）", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "1": (196, 286, "1", "sky"),
            "2": (492, 286, "2", "sky"),
            "3": (196, 428, "3", "mint"),
            "4": (492, 428, "4", "amber"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.8, None, False),
            ("2", "4", C.TONES["amber"]["strong"], 3.4, None, False),
            ("1", "3", C.TONES["mint"]["strong"], 3.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.5)
        M.pill_tag(g, 344, 246, 86, 26, "a = 10", tone="sky", size=14.0)
        M.pill_tag(g, 130, 356, 78, 26, "a = 6", tone="mint", size=14.0)
        M.pill_tag(g, 554, 356, 78, 26, "a = 3", tone="amber", size=14.0)
        C.add_rich_text_in(g, 84, 502, 520, "降序合并顺序：**`(1,2)[10]` → `(1,3)[6]` → `(2,4)[3]`**", size=15.6, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)

    with s.group("s13-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "建", "每次合并新建 1 个虚点", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_table_in(
            g, 676, by + 12, 516, 240,
            headers=["虚点编号", "合并边", "点权 val", "左右儿子"],
            rows=[
                ["5", "(1, 2)", "10", "1, 2"],
                ["6", "(1, 3)", "6", "5, 3"],
                ["7 (根)", "(2, 4)", "3", "6, 4"],
            ],
            col_widths=[120, 128, 120, 148],
            header_size=17.0, cell_size=16.4,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "amber"],
        )
        C.add_rich_text_in(g, 676, 488, 516, "观察：`val[7]=3 < val[6]=6 < val[5]=10`（越往上越严格递减！）", size=16.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)

    C.add_callout(s, "s13-call", 64, 594, 1152, 58, "牢记：**原图节点编号 `1..n` 全在叶子；虚点 `n+1..2n-1` 全是内部节点！**", tone="sky", size=18.0)
    M.save_slide(s, 14, "krt_f1")


def _s14_krt_f2() -> None:
    s = M.make_slide(15, "04 · 两帧动画 (2/2)", "第 2 帧：查询水位 p = 5 从点 1 出发能到哪些点？")
    with s.group("s14-l", bounds=Rect(64, 156, 560, 412)) as g:
        C.add_card_in(g, 64, 156, 560, 412, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 84, 174, 520, "Kruskal 重构树（圈内 = 虚点权值 val / 叶节点号）", size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        nodes = {
            "7": (344, 240, "3", "slate"),
            "6": (244, 326, "6", "mint"),
            "4": (444, 326, "4", "slate"),
            "5": (184, 412, "10", "mint"),
            "3": (304, 412, "3", "mint"),
            "1": (134, 492, "1", "mint"),
            "2": (234, 492, "2", "mint"),
        }
        edges = [
            ("7", "6", C.TEXT_MUTED, 2.4, "6,4", False),
            ("7", "4", C.TEXT_MUTED, 2.4, "6,4", False),
            ("6", "5", C.TONES["mint"]["strong"], 3.4, None, False),
            ("6", "3", C.TONES["mint"]["strong"], 3.4, None, False),
            ("5", "1", C.TONES["mint"]["strong"], 3.4, None, False),
            ("5", "2", C.TONES["mint"]["strong"], 3.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=19, size=15.5)
        C.add_rich_text_in(g, 84, 528, 520, "绿色子树 = 从点 `1` 只走 `a > 5` 可到达的全部点 **`{1, 2, 3}`**！", size=14.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)

    with s.group("s14-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "跳", "倍增往上跳到最高满足 val > p 的祖先！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "从叶点 `1` 往上倍增：看父虚点 `5`（`val=10 > 5`）→ 可跳！",
            "再看父虚点 `6`（`val=6 > 5`）→ 可跳！",
            "再看根虚点 `7`（`val=3 <= 5`）→ **停在点 `6`！**",
            "最终答案直接返回预处理好的 **`minDis[6]`**（`O(log n)` 回答！）",
        ], size=16.6, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        M.pill_tag(g, 934, 492, 464, 40, "关键：倍增从高位 j = 19 往下枚举尝试上跳！", tone="mint", size=15.0)

    C.add_callout(s, "s14-call", 64, 594, 1152, 58, "这就是 **NOI 2018《归程》** 的全部核心！只需 **`Dijkstra + buildKRT + 倍增`**！", tone="mint", size=18.0)
    M.save_slide(s, 15, "krt_f2")


def _s15_p4768_stmt() -> None:
    s = M.make_slide(16, "05 · 母题二：P4768", "洛谷 P4768《归程》：开车免步行 + 强制在线！")
    with s.group("s15-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "题", "题意拆解", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 16, 512, [
            "每条边有 **长度 `l`** 与 **海拔 `a`**；水位线 `p` 以下的边会积水（不能开车，只能步行）。",
            "每次从起点 `v` 出发：先开车走海拔 `> p` 的边到达某个点 `x`，再步行回 `1` 号点。",
            "求**最小步行距离 `dis[x]`**（强制在线，需记 `lastAns`）。",
        ], size=16.8, bullet_color=C.PRIMARY, space_after=16)

    with s.group("s15-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "步", "3 步满分流水线", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_flow_node_in(g, 696, 250, 476, 58, "① 从 1 号点跑 Dijkstra", subtitle="预处理 dis[1..n] 步行最短路", tone="sky", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 934, 310, 934, 336, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 696, 340, 476, 58, "② 按海拔降序建 Kruskal 重构树", subtitle="DFS 维护子树最小 minDis[u]", tone="violet", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 934, 400, 934, 426, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 696, 430, 476, 58, "③ 每次询问倍增上跳", subtitle="val[up[v][j]] > p → 查 minDis[v]", tone="mint", title_size=16.0, sub_size=14.0)

    C.add_callout(s, "s15-call", 64, 594, 1152, 58, "千万记住：NOI2018 当年著名的 **「关于 SPFA，它死了」**——本讲一律用堆优化 **Dijkstra**！", tone="pink", size=18.0)
    M.save_slide(s, 16, "p4768_stmt")


def _s16_p4768_c1a() -> None:
    M.add_code_slide(
        17, "05 · 母题二：P4768", "P4768 代码 (1/4)：buildKRT() 排序与初始化", "p4768_c1a",
        M.P4768_CODE, "p4768.cpp", 47, 57, [49, 50, 52, 55, 56],
        "重构树数组开 2 倍！",
        [
            "共 `2n - 1` 个节点，`fa, val, up, minDis, krt` 全开 **`2n`**！",
            "`sort(e+1, e+m+1)` 按海拔 `a` **降序**排列。",
            "多测 `T` 组时，按 `1..2*n` 清空 `krt[i]` 并初始化 `fa[i] = i`。",
        ],
        "判同块跳过",
        "若 `findFa(u) == findFa(v)` 直接 `continue`，保证重构树一定是二叉树森林！",
        "拆页后每页仅 7–11 行代码，讲课和复习都轻松很多！",
        "sky",
    )


def _s16_p4768_c1b() -> None:
    M.add_code_slide(
        18, "05 · 母题二：P4768", "P4768 代码 (2/4)：buildKRT() 新建虚点与连边", "p4768_c1b",
        M.P4768_CODE, "p4768.cpp", 58, 64, [58, 59, 60, 61, 62],
        "核心 5 行连边",
        [
            "新建虚点编号 `++nodeCnt`，把当前边海拔写入 **`val[nodeCnt] = e[i].a`**。",
            "让两个旧根都挂在 `nodeCnt` 下：`fa[fu] = fa[fv] = nodeCnt`。",
            "向 `krt[nodeCnt]` 加入左右儿子 `fu, fv`。",
        ],
        "根在哪里？",
        "图连通时，循环结束后 **`nodeCnt`**（最大编号）就是重构树的**唯一根节点**！",
        "牢记：**`fa[fu] = fa[fv] = nodeCnt`**，合并方向绝不能写反！",
        "sky",
    )


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_analogy()
    _s04_round1()
    _s05_round2()
    _s06_tie_breaking()
    _s07_mst_compare()
    _s08_cf888g_stmt()
    _s09_cf888g_c1()
    _s10_cf888g_c2()
    _s11_cf888g_c3a()
    _s12_cf888g_c3b()
    _s12_krt_idea()
    _s13_krt_f1()
    _s14_krt_f2()
    _s15_p4768_stmt()
    _s16_p4768_c1a()
    _s16_p4768_c1b()
