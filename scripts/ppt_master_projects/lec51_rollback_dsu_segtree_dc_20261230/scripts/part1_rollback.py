"""Lecture 51 Part 1 (Slides 1-16): Cover, Roadmap, Rollback DSU, Timeline Segment Tree D&C & P5787."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 51 讲",
        title_lines=["可撤销并查集与", "离线线段树分治"],
        subtitle_en="Rollback DSU · Union by Size · Offline Segment Tree D&C",
        intro="并查集只会“加边”不会“删边”？把每条边的存活时间挂到时间轴线段树上，DFS 进门 merge、出门 Ctrl+Z 撤销！",
        tags=[("可撤销并查集", "sky"), ("时间轴线段树分治", "mint"), ("扩展域判二分图", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 428, "时间轴线段树：进门加边，出门撤销！", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "r": (978, 232, "1..4", "sky"),
            "l": (878, 326, "1..2", "mint"),
            "ri": (1078, 326, "3..4", "mint"),
            "1": (826, 424, "1", "slate"),
            "2": (930, 424, "2", "slate"),
            "3": (1026, 424, "3", "slate"),
            "4": (1130, 424, "4", "slate"),
        }
        edges = [
            ("r", "l", C.PRIMARY, 3.2, None, False),
            ("r", "ri", C.PRIMARY, 3.2, None, False),
            ("l", "1", C.TONES["mint"]["strong"], 2.8, None, False),
            ("l", "2", C.TONES["mint"]["strong"], 2.8, None, False),
            ("ri", "3", C.TONES["mint"]["strong"], 2.8, None, False),
            ("ri", "4", C.TONES["mint"]["strong"], 2.8, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=14.0)
        M.pill_tag(g, 978, 488, 320, 32, "边 [1, 3] → 挂在 [1..2] 与 [3]", tone="amber", size=14.2)
        C.add_rich_text_in(g, 764, 536, 428, "只需“加边 + 撤销”，彻底绕开在线删边难题！", size=14.8, bold=True, color=C.TEXT, align="center", leading=1.0)
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 51 讲路线：动态加删边如何优雅降维？")
    cards = [
        ("1", "可撤销并查集", "sky", ["为何禁用路径压缩", "按秩/按大小合并", "快照栈 Ctrl+Z 撤销", "2 帧演练 merge/undo"]),
        ("2", "线段树分治", "mint", ["边存活期 [L, R] 拆分", "DFS 进门加出门撤", "复杂度 log T log n", "免删边通用框架"]),
        ("3", "P5787 二分图", "violet", ["扩展域并查集 u 与 u+n", "同域即现奇环 → No", "半开区间 [l+1, r]", "94 行 verified 代码"]),
        ("4", "P5227 连通图", "amber", ["删边时刻转存活补集", "comps 计数随撤恢复", "高频避坑与自检", "Stage 5 启程预告"]),
    ]
    cw, ch, gap = 264.0, 344.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s2-c{i}", bounds=Rect(x, 188, cw, ch)) as g:
            by = M.card_with_badge(g, x, 188, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_bullets_in(g, x + 18, by + 18, cw - 36, items, size=17.0, bullet_color=C.TONES[tn]["strong"], space_after=19)
            M.pill_tag(g, x + cw / 2.0, 490, 174, 36, ["第 3-7 页", "第 8-12 页", "第 13-22 页", "第 23-42 页"][i], tone=tn, size=15.0)
        if i < 3:
            with s.group(f"s2-arr{i}", bounds=Rect(x + cw, 344, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 360, x + cw + gap - 4, 360, color=C.PRIMARY, width=2.8)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "前置衔接：第 14 讲并查集 + 第 16 讲线段树 → 正式开启 **Stage 5 省选 / ICPC 金牌进阶篇！**", tone="sky", size=18.0)
    M.save_slide(s, 2, "roadmap")


def _s03_why_no_compress() -> None:
    s = M.make_slide(3, "02 · 核心原理", "为什么可撤销并查集「严禁」路径压缩？")
    with s.group("s3-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "错法：路径压缩把树拍扁，无法撤销！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 12, 512, [
            "一次 `find(x)` 可能同时修改了 **几十个 `fa[i]` 指针**。",
            "如果全记录进栈：均摊复杂度瞬间崩坏，空间和常数直接爆炸！",
            "一旦拍扁了树结构，**再也退不回合并前的原貌！**",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=15)
        M.pill_tag(g, 344, 492, 420, 40, "铁律：find(x) 绝不能改 fa[x]！", tone="pink", size=15.5)

    with s.group("s3-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "正法：只用「按大小合并」稳守 O(log n) 树高！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 12, 516, [
            "每次 `merge(u, v)`：把**小树根 `u` 挂到大树根 `v`** 下（`if (siz[u] > siz[v]) swap(u, v);`）。",
            "严格树高上限：**`height <= floor(log2 n)`** → `find` 稳定 **`O(log n)`**！",
            "每次合并**只改了 1 条边** → 栈里只需存 **`(u, v)`** 一对整数！",
        ], size=16.6, bullet_color=C.TONES["mint"]["strong"], space_after=15)
        M.pill_tag(g, 934, 492, 444, 40, "撤销操作：只需 2 行 fa[u] = u; siz[v] -= siz[u];", tone="mint", size=15.0)

    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "牢记：**路径压缩是均摊优化（会破坏撤销），按大小合并是最坏 `O(log n)`（天然可撤销）！**", tone="mint", size=18.0)
    M.save_slide(s, 3, "why_no_compress")


def _s04_rollback_f1() -> None:
    s = M.make_slide(4, "02 · 两帧动画 (1/2)", "第 1 帧：merge(u, v) 记录快照并把小树挂到大树下")
    with s.group("s4-l", bounds=Rect(64, 156, 560, 412)) as g:
        C.add_card_in(g, 64, 156, 560, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 520, "小树 `{1, 2}` (siz=2) 合并进大树 `{3, 4, 5}` (siz=3)", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "3": (412, 260, "3", "mint"),
            "4": (356, 368, "4", "mint"),
            "5": (468, 368, "5", "mint"),
            "1": (212, 314, "1", "sky"),
            "2": (212, 424, "2", "sky"),
        }
        edges = [
            ("3", "4", C.TONES["mint"]["strong"], 3.2, None, False),
            ("3", "5", C.TONES["mint"]["strong"], 3.2, None, False),
            ("1", "2", C.PRIMARY, 3.2, None, False),
            ("1", "3", C.TONES["amber"]["strong"], 3.6, "6,4", True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 84, 492, 520, "橙虚线：新加指针 **`fa[1] = 3`**，`siz[3]` 从 `3` 变为 `5`", size=15.4, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)

    with s.group("s4-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "栈", "合并快照栈 stk[] 入栈", tone="sky", accent_top=C.PRIMARY)
        C.add_array_strip_in(
            g, 696, 276, ["(1, 3)", "—"],
            cell_w=192, cell_h=58, gap=24,
            tones=["amber", "white"],
            indices=["stk[1] 刚入栈", "stk[2] 空"],
            index_size=14.5, val_size=19.0, center_in=(676, 516),
        )
        C.add_bullets_in(g, 676, 376, 516, [
            "进入分支前先拍快照：**`int snap = top;`**（这里是 `0`）。",
            "执行 `merge(1, 2)` 时，将 **`(u=1, v=3)`** 压栈。",
        ], size=16.6, bullet_color=C.PRIMARY, space_after=14)
        M.pill_tag(g, 934, 492, 420, 38, "重要：u == v（已在同块）时千万不要压栈！", tone="pink", size=14.8)

    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "牢记：**合并前记录 `snap = top`，只有 `u != v` 真正发生合并时才压栈！**", tone="sky", size=18.0)
    M.save_slide(s, 4, "rollback_f1")


def _s05_rollback_f2() -> None:
    s = M.make_slide(5, "02 · 两帧动画 (2/2)", "第 2 帧：rollback(snap) 倒序弹栈，一键 Ctrl+Z！")
    with s.group("s5-l", bounds=Rect(64, 156, 560, 412)) as g:
        C.add_card_in(g, 64, 156, 560, 412, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 84, 174, 520, "恢复现场：切断 `1 → 3`，两棵树完好如初！", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        nodes = {
            "3": (412, 260, "3", "mint"),
            "4": (356, 368, "4", "mint"),
            "5": (468, 368, "5", "mint"),
            "1": (212, 314, "1", "sky"),
            "2": (212, 424, "2", "sky"),
        }
        edges = [
            ("3", "4", C.TONES["mint"]["strong"], 3.2, None, False),
            ("3", "5", C.TONES["mint"]["strong"], 3.2, None, False),
            ("1", "2", C.PRIMARY, 3.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 84, 492, 520, "执行 **`siz[3] -= siz[1]`** (`5→3`) 与 **`fa[1] = 1`**！", size=15.4, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)

    with s.group("s5-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "撤", "注意：撤销必须严格「后进先出 LIFO」！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_code_box_in(
            g, 676, by + 12, 516,
            [
                "void rollback(int snap)",
                "{",
                "    while (top > snap)",
                "    {",
                "        int u = stk[top].first;",
                "        int v = stk[top].second;",
                "        top--;",
                "        siz[v] -= siz[u];",
                "        fa[u] = u;",
                "    }",
                "}",
            ],
            title="rollback.cpp", hl_lines=[3, 8, 9],
            size_px=16.0, line_h_px=24.0, head_h=34, pad_y=10, show_ln=False,
        )

    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "若同时维护 `comps` 连通块数：合并成功 `comps--`，**撤销时同步 `comps++`**！", tone="mint", size=18.0)
    M.save_slide(s, 5, "rollback_f2")


def _s06_timeline_dc() -> None:
    s = M.make_slide(6, "03 · 线段树分治", "把每条边的存活期 [L, R] 挂到时间轴线段树上！")
    with s.group("s6-l", bounds=Rect(64, 156, 628, 412)) as g:
        C.add_card_in(g, 64, 156, 628, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 588, "时间轴 `1..4` 上的线段树（边 e 存活在 [1, 3]）", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "r": (378, 250, "1..4", "slate"),
            "l": (228, 344, "1..2", "mint"),
            "ri": (528, 344, "3..4", "slate"),
            "1": (154, 444, "1", "sky"),
            "2": (302, 444, "2", "sky"),
            "3": (454, 444, "3", "mint"),
            "4": (602, 444, "4", "slate"),
        }
        edges = [
            ("r", "l", C.TEXT_MUTED, 2.8, None, False),
            ("r", "ri", C.TEXT_MUTED, 2.8, None, False),
            ("l", "1", C.PRIMARY, 2.8, None, False),
            ("l", "2", C.PRIMARY, 2.8, None, False),
            ("ri", "3", C.TONES["mint"]["strong"], 2.8, None, False),
            ("ri", "4", C.TEXT_MUTED, 2.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=25, size=14.5)
        C.add_rich_text_in(g, 84, 502, 588, "底色：绿=**边 e 挂载的 `O(log T)` 个节点** · 蓝=叶查询时刻", size=14.8, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s6-r", bounds=Rect(716, 156, 500, 412)) as g:
        by = M.card_with_badge(g, 716, 156, 500, 412, "法", "进门 merge，到叶回答，出门 rollback！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 740, by + 12, 452, [
            "每条边最多被拆分挂进 **`2 log T`** 个线段树节点。",
            "DFS 遍历整棵时间轴线段树时，**从根到叶子的路径上挂着的边，恰好就是当前时刻存活的全部边！**",
        ], size=16.4, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_card_in(g, 744, 424, 444, 102, tone="violet", radius=14)

    C.add_formula(
        s, "s6-comp-f",
        r"O(m \log T \cdot \log n)",
        756, 442, 420, 66, size=22.0, color=C.TONES["violet"]["text"], align="center",
        preview_text="O(m log T log n)",
    )
    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "核心升华：**线段树分治 = 用 `O(log T)` 倍空间与时间，彻底消灭任何“删除操作”！**", tone="violet", size=18.0)
    M.save_slide(s, 6, "timeline_dc")


def _s07_bipartite_dsu() -> None:
    s = M.make_slide(7, "04 · 母题一：P5787", "扩展域并查集判二分图：每个人拆成「朋友」和「敌人」！")
    with s.group("s7-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "域", "节点 u 拆成 u (同侧) 与 u+n (对侧)", tone="sky", accent_top=C.PRIMARY)
        nodes = {
            "x": (196, 286, "x", "sky"),
            "xn": (196, 408, "x+n", "amber"),
            "y": (492, 286, "y", "sky"),
            "yn": (492, 408, "y+n", "amber"),
        }
        edges = [
            ("x", "yn", C.PRIMARY, 3.4, None, False),
            ("y", "xn", C.TONES["amber"]["strong"], 3.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=23, size=14.0)
        C.add_rich_text_in(g, 88, 472, 512, "加边 `(x, y)` 等价于连 **`(x, y+n)`** 和 **`(y, x+n)`**！\n只要 **`find(x) == find(y)`** 就说明出现了**奇环（非二分图）！**", size=15.4, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.36)

    with s.group("s7-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "题", "P5787《二分图》题意与时间区间坑！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "共 `k` 个时间单位，每条边 `(x, y)` 在 **`[l, r)`** 存在（第 `l+1` 到第 `r` 时刻！）。",
            "问：每个时刻图是不是**二分图**（输出 `Yes / No`）。",
            "**超级大坑**：输入区间必须写成 **`addEdge(..., l + 1, r, x, y)`**（若 `l == r` 直接跳过！）",
        ], size=16.6, bullet_color=C.TONES["pink"]["strong"], space_after=16)
        M.pill_tag(g, 934, 496, 444, 40, "提示：发现奇环可整段输出 No 并剪枝返回！", tone="pink", size=15.0)

    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "剪枝爽点：如果在某个节点已经发现**奇环**，整棵子树 **`[l..r]` 全输出 `No` 后立刻 `return`！**", tone="mint", size=18.0)
    M.save_slide(s, 7, "bipartite_dsu")


def _s08_p5787_c1a() -> None:
    M.add_code_slide(
        8, "04 · 母题一：P5787", "P5787 代码 (1/6)：findFa() 迭代找根（禁压缩）", "p5787_c1a",
        M.P5787_CODE, "p5787.cpp", 8, 13, [10, 11],
        "绝不写路径压缩！",
        [
            "严格用 `while` 迭代向上走，绝不改动任何 `fa[x]`。",
            "每次找根只做读操作，因此栈里无需记录路径压缩历史。",
            "搭配按大小合并，树高严格不超过 `log2(2n)`。",
        ],
        "代码规范与防呆",
        "Allman 独立大括号、严格 4 空格缩进、一条语句独占一行。即使在 `2 × 10^{5}` 规模下，最坏跳步也不超过 `18` 次！",
        "宁可多拆 1 页放大字号，也绝不把整个函数压成一行！",
        "sky",
    )


def _s09_p5787_c1b() -> None:
    M.add_code_slide(
        9, "04 · 母题一：P5787", "P5787 代码 (2/6)：mergeNode() 按大小合并并压栈", "p5787_c1b",
        M.P5787_CODE, "p5787.cpp", 14, 25, [18, 20, 22, 23],
        "极简可撤销合并",
        [
            "合并前判 `if (u == v) return;` 防假压栈。",
            "`siz[u] > siz[v]` 时交换，保证小树挂大树！",
            "只修改 `fa[u]` 和 `siz[v]` 两个数组，压栈 1 个 `pair`。",
        ],
        "记住数组大小",
        "扩展域并查集有 `2n` 个点，因此 `fa, siz, stk` 全部开 `Maxn * 2 + 5`！",
        "这 12 行就是可撤销并查集的终极标准合并模板！",
        "sky",
    )


def _s10_p5787_c2() -> None:
    M.add_code_slide(
        10, "04 · 母题一：P5787", "P5787 代码 (3/6)：rollback() 快照回滚", "p5787_c2",
        M.P5787_CODE, "p5787.cpp", 26, 35, [28, 30, 32, 33],
        "撤销顺序铁律",
        [
            "严格按栈顶往回弹：`while (top > snap)`。",
            "先减 `siz[v] -= siz[u]`，再断 `fa[u] = u`。",
            "若维护 `comps`，同步执行 `comps++`。",
        ],
        "常数极小",
        "没有任何动态内存分配，一次撤销仅 4 条 CPU 指令！在 `2e5` 规模下几乎不占耗时。",
        "养成肌肉记忆：**进门 `snap = top`，出门 `rollback(snap)`！**",
        "mint",
    )


def _s11_p5787_c3() -> None:
    M.add_code_slide(
        11, "04 · 母题一：P5787", "P5787 代码 (4/6)：addEdge() 把边挂入时间树", "p5787_c3",
        M.P5787_CODE, "p5787.cpp", 36, 48, [38, 40, 44, 46],
        "不需要 pushdown！",
        [
            "时间轴线段树只有**区间插入**（`vector.push_back`），从不做 `pushup / pushdown`！",
            "每条边最多被挂进 `O(log k)` 个节点的 `seg[u]` 里。",
        ],
        "空间核算",
        "`m = 2e5, k = 1e5` 时，总 `push_back` 次数约 `2m log k`，预留 `seg[Maxn << 2]` 轻松通过！",
        "线段树分治是最好写的线段树——甚至连懒标记都不用！",
        "violet",
    )


def _s12_p5787_c4a() -> None:
    M.add_code_slide(
        12, "04 · 母题一：P5787", "P5787 代码 (5/6)：solve() 拍快照与奇环剪枝", "p5787_c4a",
        M.P5787_CODE, "p5787.cpp", 49, 62, [51, 56, 59, 61],
        "DFS 前半段",
        [
            "① 拍快照：`int snap = top;`。",
            "② 枚举 `seg[u]`：若 `findFa(x) == findFa(y)`，说明出现奇环！",
            "③ 整段 `[l..r]` 全输出 `No`，置 `ok = false` 并 `break`！",
        ],
        "千万别直接 return",
        "发现奇环后只能 **`break`** 退出循环，绝不能直接 `return`，否则漏掉回滚！",
        "拆页展示后字号更大、行距更舒展，每一步逻辑一目了然！",
        "amber",
    )


def _s13_p5787_c4b() -> None:
    M.add_code_slide(
        13, "04 · 母题一：P5787", "P5787 代码 (6/6)：solve() 合并、递归与回滚", "p5787_c4b",
        M.P5787_CODE, "p5787.cpp", 63, 78, [63, 64, 69, 77],
        "DFS 后半段",
        [
            "无冲突时执行扩展域合并 `(x, y+n)` 与 `(y, x+n)`。",
            "若 `ok == true`：叶节点输出 `Yes`，非叶节点递归左右子树。",
            "离开函数前**无条件执行 `rollback(snap)`**！",
        ],
        "自测结果",
        "样例 `3 3 3` 精确输出 `Yes / No / Yes`，`g++-15 -Wall -Wextra -Werror` 零警告！",
        "切记：就算提前发现 `No` 了，离开当前节点前**也必须执行 `rollback(snap)`！**",
        "amber",
    )


def _s14_p5227_complement() -> None:
    s = M.make_slide(14, "05 · 母题二：P5227", "删边转加边：把「删除时刻」反写成「存活补集区间」！")
    with s.group("s12-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "法", "时间轴补集拆分演示（k = 7）", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by + 16, 512, "假设某条边在时刻 **`2`** 和 **`5`** 被删除：", size=16.5, color=C.TEXT_SUB, leading=1.2)
        C.add_array_strip_in(
            g, 92, 304, ["活", "删", "活", "活", "删", "活", "活"],
            cell_w=62, cell_h=52, gap=8,
            tones=["mint", "pink", "mint", "mint", "pink", "mint", "mint"],
            indices=["1", "2", "3", "4", "5", "6", "7"],
            index_size=14.5, val_size=17.0, center_in=(84, 520),
        )
        C.add_rich_text_in(g, 88, 396, 512, "补集存活区间：**`[1, 1]`**、**`[3, 4]`**、**`[6, 7]`**！", size=16.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        M.pill_tag(g, 344, 480, 444, 40, "技巧：双指针 last 扫一遍 delT[i] 只要 6 行！", tone="sky", size=15.0)

    with s.group("s12-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "数", "连通性判断：只需多维护 1 个变量 comps！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "初始连通块个数 **`comps = n`**。",
            "`mergeEdge` 真正合并两块时：**`comps--`**。",
            "`rollback` 撤销一条边时：**`comps++`**！",
            "到达叶时刻 `l == r`：**`comps == 1`** 即 `Connected`！",
        ], size=16.6, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        M.pill_tag(g, 934, 488, 444, 40, "铁律：只有真合并 u != v 才改 comps！", tone="mint", size=15.0)

    C.add_callout(s, "s12-call", 64, 594, 1152, 58, "注意：若 `delT[i]` 是乱序给出的，先 `sort` 再求补集；本题按 `i=1..k` 读入天然有序！", tone="mint", size=18.0)
    M.save_slide(s, 14, "p5227_complement")


def _s15_p5227_c1() -> None:
    M.add_code_slide(
        15, "05 · 母题二：P5227", "P5227 代码 (1/3)：mergeEdge() 同步维护 comps--", "p5227_c1",
        M.P5227_CODE, "p5227.cpp", 15, 26, [18, 22, 24, 25],
        "只多 2 行代码！",
        [
            "合并成功：`comps--;`。",
            "撤销恢复：`comps++;`。",
            "不用扩展域，所有数组只需开 `n`（`stk` 开 `m`）！",
        ],
        "防呆提醒",
        "只有 `if (u == v) return;` 之后才减 `comps`，确保**连通块数绝对不会多减**！",
        "学会把全局状态 `comps` 和撤销栈严格绑定，永不错乱！",
        "sky",
    )


def _s16_p5227_c2() -> None:
    M.add_code_slide(
        16, "05 · 母题二：P5227", "P5227 代码 (2/3)：solve() 叶节点判 comps == 1", "p5227_c2",
        M.P5227_CODE, "p5227.cpp", 53, 67, [55, 57, 59, 66],
        "清爽的叶节点输出",
        [
            "每进一个节点拍快照 `snap = top;`。",
            "到达叶时刻 `l == r`，一行三目输出 `Connected / Disconnected`。",
            "返回前 `rollback(snap)` 恢复上一层状态。",
        ],
        "自测结果",
        "样例 `4 5` 精确输出 `Connected / Disconnected / Connected`，零警告通过！",
        "如果题目还要查**某个点的连通块大小**，直接读 `siz[findFa(x)]` 即可！",
        "mint",
    )


def _s17_p5227_c3() -> None:
    M.add_code_slide(
        17, "05 · 母题二：P5227", "P5227 代码 (3/3)：main() 删边转存活补集区间", "p5227_c3",
        M.P5227_CODE, "p5227.cpp", 92, 102, [94, 97, 98, 100],
        "补集转换 6 行模板",
        [
            "初值 `last = 1`。",
            "每遇一个删除时刻 `t`：挂入 `[last, t - 1]`，然后 `last = t + 1`。",
            "循环结束别忘了补最后一段 **`[last, k]`**！",
        ],
        "边界安全",
        "`addInt()` 开头写了 **`if (ql > qr) return;`**，相邻两次删边自动跳过空区间！",
        "记牢这段 6 行补集转换，以后任何“临时删边”题都能 10 秒套用！",
        "violet",
    )


def _s18_when_segtree_dc() -> None:
    s = M.make_slide(18, "06 · 适用场景", "什么时候想到「离线线段树分治 + 可撤销结构」？")
    items = [
        ("1", "允许离线", "sky", "题目不强制在线（没有 `lastAns` 加密），可以提前读完所有操作。"),
        ("2", "加易删难", "mint", "数据结构**非常容易插入/合并**（并查集、线性基、背包 DP），但**极难删除**！"),
        ("3", "支持撤销", "violet", "每次插入只修改少量位置，可以用一个栈记录旧值做到 **`O(1)` 或 `O(log n)` 撤销**。"),
        ("4", "带存活区间", "amber", "每个元素只在时间段 `[l, r]` 生效（包括删边转补集）。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s18-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s18-call", 64, 594, 1152, 58, "只要凑齐这 4 条特征，**线段树分治**就是最稳、最优雅、最好写的正解！", tone="violet", size=18.0)
    M.save_slide(s, 18, "when_segtree_dc")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_why_no_compress()
    _s04_rollback_f1()
    _s05_rollback_f2()
    _s06_timeline_dc()
    _s07_bipartite_dsu()
    _s08_p5787_c1a()
    _s09_p5787_c1b()
    _s10_p5787_c2()
    _s11_p5787_c3()
    _s12_p5787_c4a()
    _s13_p5787_c4b()
    _s14_p5227_complement()
    _s15_p5227_c1()
    _s16_p5227_c2()
    _s17_p5227_c3()
    _s18_when_segtree_dc()
