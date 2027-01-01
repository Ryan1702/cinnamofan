"""Lecture 55 Part 1 (Slides 1-13): Cover, Roadmap, HLD Intuition, Visual Traces & Proofs."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 55 讲",
        title_lines=["树链剖分 (HLD) 与", "DSU on Tree"],
        subtitle_en="Heavy-Light Decomposition · Tree Heuristic Merging",
        intro="给最胖的儿子铺一条高速公路（重链）！任意树上路径最多换乘 log n 趟快车，离线子树统计优雅降维 O(n log n)！",
        tags=[("重链剖分 HLD", "sky"), ("路径/子树双修", "mint"), ("DSU on Tree", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 148, 428, "重链 = 高速公路，轻边 = 规模减半", size=19.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes, edges = M.hld_tree(816, 208, 336, 296)
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        M.pill_tag(g, 838, 208, 146, 30, "重链1 · top=1", tone="sky", size=14.0)
        M.pill_tag(g, 914, 394, 78, 28, "重链2", tone="mint", size=14.0)
        M.pill_tag(g, 1154, 320, 78, 28, "重链3", tone="violet", size=14.0)
        C.add_rich_text_in(g, 760, 538, 440, "粗实线 = **重链（dfn连续）**   灰虚线 = **轻边（跨链）**", size=14.8, bold=True, color=C.TEXT, align="center", leading=1.0)
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 55 讲路线：从直观图解到双模板实战")
    cards = [
        ("1", "HLD 直观图解", "sky", ["重链高速路类比", "dfs1 / dfs2 逐帧 trace", "反例拆解 dep[top]", "边权下放与 LCA"]),
        ("2", "P3384 树剖模板", "mint", ["路径/子树双修操作", "映射数组 wt[] 图解", "完整线段树联动代码", "盲打架构总图"]),
        ("3", "DSU on Tree", "violet", ["擦黑板神级类比", "3 帧动态演化手推", "O(n log n) 势能证明", "CF 600E 模板代码"]),
        ("4", "选型与避坑", "amber", ["五神器决策流程图", "6 大高频致命坑", "变体: CF570D/异或", "阶段里程碑总结"]),
    ]
    cw, ch, gap = 264.0, 344.0, 32.0
    for i, (num, title, tn, items) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s2-c{i}", bounds=Rect(x, 188, cw, ch)) as g:
            by = M.card_with_badge(g, x, 188, cw, ch, num, title, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_bullets_in(g, x + 18, by + 18, cw - 36, items, size=17.0, bullet_color=C.TONES[tn]["strong"], space_after=19)
            M.pill_tag(g, x + cw / 2.0, 490, 174, 36, ["第 3-15 页", "第 16-23 页", "第 24-35 页", "第 36-44 页"][i], tone=tn, size=15.0)
        if i < 3:
            with s.group(f"s2-arr{i}", bounds=Rect(x + cw, 340, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 356, x + cw + gap - 4, 356, color=C.PRIMARY, width=2.8)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "前置衔接：第 16 讲线段树 + 第 19 讲 LCA + 第 44 讲 DFS 序 → 一气呵成打通树上维护！", tone="sky", size=18.0)
    M.save_slide(s, 2, "roadmap")


def _s03_motivation() -> None:
    s = M.make_slide(3, "02 · 为什么要重链剖分", "痛点：普通树上路径在数组里是碎的，怎么连成整段？")
    with s.group("s3-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "痛", "普通 DFS 序：路径 7 → 6 支离破碎", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 88, by + 2, 512, "随意 DFS 后，路径上的点散落在数组各处：", size=16.5, color=C.TEXT_SUB, leading=1.2)
        C.add_array_strip_in(
            g, 88, by + 76, ["1", "2", "4", "7", "5", "8", "9", "3", "6"],
            cell_w=51, cell_h=48, gap=6,
            tones=["pink", "pink", "pink", "pink", "white", "white", "white", "pink", "pink"],
            indices=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
            index_size=14.0, val_size=17.0, center_in=(84, 520),
        )
        C.add_rich_text_in(g, 88, by + 148, 512, "普通线段树只能管**连续区间**，遇到跳跃的 `7→4→2→1→3→6`：\n必须拆成很多小碎片，最坏退化成 **`O(n)` 次单点操作！**", size=16.4, color=C.TEXT, leading=1.42)
        M.pill_tag(g, 344, 512, 460, 40, "痛点：一次路径修改变成 O(n) 碎片 → 必然 TLE", tone="pink", size=15.5)

    with s.group("s3-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "巧", "类比：给「最胖分支」修高速公路！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        # Mini highway diagram
        C.add_flow_node_in(g, 684, by + 24, 154, 62, "重链 1", subtitle="dfn 连续快车道", tone="sky", title_size=16.5, sub_size=13.5)
        C.add_arrow_in(g, 842, by + 55, 888, by + 55, color=C.TONES["amber"]["strong"], width=2.6, dash="5,3")
        C.add_flow_node_in(g, 892, by + 24, 134, 62, "重链 2", subtitle="规模翻倍!", tone="mint", title_size=16.5, sub_size=13.5)
        C.add_arrow_in(g, 1030, by + 55, 1072, by + 55, color=C.TONES["amber"]["strong"], width=2.6, dash="5,3")
        C.add_flow_node_in(g, 1076, by + 24, 114, 62, "重链 3", subtitle="再翻倍!", tone="violet", title_size=16.5, sub_size=13.5)
        C.add_bullets_in(g, 678, by + 112, 512, [
            "**重链 = 高速公路**：每条重链内 `dfn` 严格连续，一段线段树搞定！",
            "**轻边 = 换乘匝道**：每换乘 1 次，子树人数**至少翻倍**！",
            "因此全国树上任意两城间，**最多换乘 `log n` 趟快车！**",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        M.pill_tag(g, 934, 512, 470, 40, "收益：树上路径 → 最多 O(log n) 段连续区间！", tone="mint", size=15.5)

    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "一句话直觉：树链剖分 = **把最胖的儿子优先排在 DFS 序前面**，让长链在数组里紧紧挨在一起！", tone="sky", size=18.0)
    M.save_slide(s, 3, "motivation")


def _s04_hld_defs_visual() -> None:
    s = M.make_slide(4, "02 · 重链剖分 HLD", "一图看懂四大核心概念：重儿子、重/轻边、重链、链头")
    with s.group("s4-l", bounds=Rect(64, 154, 570, 416)) as g:
        C.add_card_in(g, 64, 154, 570, 416, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, 170, 522, "9 点示例树（三条彩色重链 + 两条灰虚线轻边）", size=17.2, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes, edges = M.hld_tree(112, 224, 460, 290)
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        # Callout labels next to chain heads
        M.pill_tag(g, 250, 222, 112, 28, "top[1]=1", tone="sky", size=14.5)
        M.pill_tag(g, 132, 326, 112, 28, "top[4]=4", tone="mint", size=14.5)
        M.pill_tag(g, 558, 256, 112, 28, "top[3]=3", tone="violet", size=14.5)
        C.add_rich_text_in(g, 80, 538, 538, "粗实线：**重边**（`1-2-5-8-9`, `4-7`, `3-6`）   灰虚线：**轻边**（`1-3`, `2-4`）", size=15.0, color=C.TEXT_SUB, align="center", leading=1.0)

    defs = [
        ("1", "重儿子 son[u]", "sky", "子树 `siz[v]` 最大的儿子（并列任取）。例：`son[2] = 5`。"),
        ("2", "重边 与 轻边", "mint", "连向重儿子的叫**重边**（粗实线），其余叫**轻边**（虚线）。"),
        ("3", "重链", "violet", "连续重边串成的极长路径。本图 3 条：`1-2-5-8-9`, `4-7`, `3-6`。"),
        ("4", "链头 top[u]", "amber", "所在重链深度最浅的点。例：`top[9]=1`, `top[7]=4`, `top[6]=3`。"),
    ]
    for i, (num, ttl, tn, txt) in enumerate(defs):
        y = 154.0 + i * 106.0
        with s.group(f"s4-d{i}", bounds=Rect(658, y, 558, 96)) as g:
            C.add_card_in(g, 658, y, 558, 96, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 676, y + 10, 520, num, ttl, tone=tn, r=14.0, num_size=14.5, title_size=19.0)
            C.add_rich_text_in(g, 718, y + 46, 482, txt, size=16.2, color=C.TEXT, leading=1.22)

    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "判断口诀：每条轻边都会开启一条**新重链**；`top[u]` 就是你沿着当前重链一直往上走能到达的终点！", tone="sky", size=18.0)
    M.save_slide(s, 4, "hld_defs_visual")


def _s05_pipeline() -> None:
    s = M.make_slide(5, "02 · 重链剖分 HLD", "整体流水线：两次 DFS 把树「压扁」进一维线段树")
    boxes = [
        (64, "原树结构", "邻接表 + 点权 w[]", "slate"),
        (356, "dfs1 (找重儿子)", "算 fa / dep / siz / son", "sky"),
        (648, "dfs2 (铺重链)", "算 top / dfn / wt", "mint"),
        (940, "一维线段树", "维护 wt[1..n] 区间", "violet"),
    ]
    with s.group("s5-flow", bounds=Rect(64, 174, 1152, 110)) as g:
        for i, (bx, ttl, sub, tn) in enumerate(boxes):
            C.add_flow_node_in(g, bx, 184, 240, 88, ttl, subtitle=sub, tone=tn, title_size=19.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, bx + 244, 228, boxes[i + 1][0] - 6, 228, color=C.PRIMARY, width=3.0)

    with s.group("s5-tbl", bounds=Rect(64, 304, 1152, 266)) as g:
        C.add_table_in(
            g, 64, 304, 1152, 266,
            headers=["数组名", "在哪次 DFS 计算", "核心含义", "常见踩坑提醒"],
            rows=[
                ["fa[u], dep[u]", "dfs1", "父节点与深度（根 dep=1）", "别忘了 fa[top[x]] 会跳出链头"],
                ["siz[u], son[u]", "dfs1", "子树大小与重儿子编号", "siz[0]=0，首子自动成为 son"],
                ["top[u]", "dfs2", "u 所在重链最浅顶点（链头）", "重儿子继承 tp；轻儿子传 v"],
                ["dfn[u], wt[k]", "dfs2", "新时间戳与映射点权 wt[dfn[u]]=w[u]", "SegTree build 必用 wt[l]!"],
            ],
            col_widths=[180, 176, 408, 388],
            header_size=17.5, cell_size=16.6,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "sky", "mint", "amber"],
        )
    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "牢记：**线段树完全不知道「树」的存在**——两次 DFS 的唯一使命就是把树翻译成 `wt[1..n]`！", tone="mint", size=18.0)
    M.save_slide(s, 5, "pipeline")


def _s06_dfs1_trace() -> None:
    s = M.make_slide(6, "02 · 分步演练", "dfs1 逐点手模：从叶子回溯统计 siz 与重儿子 son")
    with s.group("s6-l", bounds=Rect(64, 154, 516, 416)) as g:
        C.add_card_in(g, 64, 154, 516, 416, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 168, 476, "节点旁边标注子树大小 `siz[u]`", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes, edges = M.hld_tree(106, 224, 420, 290)
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        # siz labels positioned cleanly with zero overlap
        siz_pos = [
            ("1", 342, 212, "siz=9"),
            ("2", 162, 286, "siz=6"),
            ("3", 476, 286, "siz=2"),
            ("4", 82, 358, "siz=2"),
            ("5", 336, 358, "siz=3"),
            ("6", 476, 358, "siz=1"),
            ("7", 82, 430, "siz=1"),
            ("8", 336, 430, "siz=2"),
            ("9", 336, 504, "siz=1"),
        ]
        for k, lx, ly, txt in siz_pos:
            col = C.PRIMARY_DARK if k in ("1", "2", "5", "8", "9") else C.TEXT_SUB
            C.add_rich_text_in(g, lx, ly, 68, txt, size=14.0, bold=(k in ("1", "2", "5")), color=col, leading=1.0)
        C.add_rich_text_in(g, 84, 540, 476, "点 2 比较：儿子 5(siz=3) > 儿子 4(siz=2) → `son[2] = 5`", size=14.8, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)

    with s.group("s6-r", bounds=Rect(602, 154, 614, 416)) as g:
        C.add_card_in(g, 602, 154, 614, 416, tone="white", radius=16, accent_top=C.TONES["sky"]["strong"])
        C.add_rich_text_in(g, 624, 168, 570, "dfs1 完整结果表（共 9 点）", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        rows = []
        for k in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            m = M.HLD_META[k]
            rows.append([k, str(m["fa"]), str(m["dep"]), str(m["siz"]), str(m["son"]) if m["son"] else "0 (叶)"])
        C.add_table_in(
            g, 626, 204, 566, 344,
            headers=["u", "fa[u]", "dep[u]", "siz[u]", "son[u]"],
            rows=rows,
            col_widths=[76, 100, 104, 108, 178],
            header_size=16.5, cell_size=15.0,
            aligns=["center"] * 5,
            row_tones=["sky", "sky", "violet", "mint", "sky", "violet", "mint", "sky", "sky"],
        )
    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "dfs1 本质是一次普通的**后序遍历**：先递归所有儿子，回来时顺便累加 `siz` 并打擂台挑出最大儿子 `son`。", tone="sky", size=18.0)
    M.save_slide(s, 6, "dfs1_trace")


def _s07_dfs2_trace() -> None:
    s = M.make_slide(7, "02 · 分步演练", "dfs2 奇迹：树上的重链与子树在 dfn 数组里双双连续！")
    with s.group("s7-l", bounds=Rect(64, 154, 492, 416)) as g:
        C.add_card_in(g, 64, 154, 492, 416, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 84, 168, 452, "圆内 = `节点号` · 旁标 = `dfn 序号`", size=16.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        nodes, edges = M.hld_tree(104, 224, 400, 290)
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        dfn_pos = [
            ("1", 328, 212, "dfn=1", "sky"),
            ("2", 150, 286, "dfn=2", "sky"),
            ("3", 456, 286, "dfn=8", "violet"),
            ("4", 78, 358, "d=6", "mint"),
            ("5", 320, 358, "dfn=3", "sky"),
            ("6", 456, 358, "dfn=9", "violet"),
            ("7", 78, 430, "d=7", "mint"),
            ("8", 320, 430, "dfn=4", "sky"),
            ("9", 320, 504, "dfn=5", "sky"),
        ]
        for k, lx, ly, txt, tn in dfn_pos:
            C.add_rich_text_in(g, lx, ly, 66, txt, size=14.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)

    with s.group("s7-r", bounds=Rect(578, 154, 638, 416)) as g:
        C.add_card_in(g, 578, 154, 638, 416, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 602, 174, 590, "重儿子优先展开后的 1D 数组（下标 = dfn）", size=18.2, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_array_strip_in(
            g, 604, 248, ["1", "2", "5", "8", "9", "4", "7", "3", "6"],
            cell_w=58, cell_h=54, gap=7,
            tones=["sky", "sky", "sky", "sky", "sky", "mint", "mint", "violet", "violet"],
            indices=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
            index_size=14.5, val_size=18.0, center_in=(592, 610),
        )
        # Bracket-style colored bars under the strip showing chains
        g.rect(606, 320, 318, 10, rx=5, fill=C.TONES["sky"]["strong"])
        C.add_rich_text_in(g, 606, 336, 318, "重链 1：[1..5] (top=1)", size=14.5, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        g.rect(931, 320, 123, 10, rx=5, fill=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 926, 336, 132, "重链 2：[6..7]", size=14.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        g.rect(1061, 320, 123, 10, rx=5, fill=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 1058, 336, 130, "重链 3：[8..9]", size=14.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)

        # Subtree(2) highlight bar
        g.rect(671, 382, 383, 10, rx=5, fill=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 671, 398, 383, "Subtree(2) = {2,5,8,9,4,7} → 连续区间 [2..7] !", size=15.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)

        M.pill_tag(g, 897, 474, 540, 44, "公式：Subtree(x) = [dfn[x], dfn[x] + siz[x] - 1]", tone="mint", size=16.5)
        C.add_rich_text_in(g, 604, 514, 586, "1 份 DFS 序 → 同时支持 **重链路径查询** + **子树查询**！", size=15.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)

    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "牢记：**`dfn` 的本质是重新给节点编号**，重链与子树双双变成线段树最爱的连续闭区间！", tone="mint", size=18.0)
    M.save_slide(s, 7, "dfs2_trace")


def _s08_wrong_vs_right_dfs2() -> None:
    s = M.make_slide(8, "02 · 对比辨析", "为什么 dfs2 必须「先重后轻」？反例一看就懂！")
    with s.group("s8-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "错误：普通循环先搜轻儿子 4、3", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 88, by + 6, 512, "假设 2 先搜轻儿子 4(7)，再搜重儿子 5(8-9)：", size=16.4, color=C.TEXT_SUB, leading=1.2)
        C.add_array_strip_in(
            g, 88, by + 76, ["1", "2", "4", "7", "5", "8", "9", "3", "6"],
            cell_w=51, cell_h=48, gap=6,
            tones=["sky", "sky", "white", "white", "sky", "sky", "sky", "white", "white"],
            indices=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
            index_size=14.0, val_size=17.0, center_in=(84, 520),
        )
        C.add_rich_text_in(g, 88, by + 148, 512, "重链 `1-2-5-8-9` 的 `dfn` 被插队撕碎成：\n**`[1, 2]`** 和 **`[5, 6, 7]`** —— 中间塞进了轻子树 `{4, 7}`！", size=16.6, color=C.TONES["pink"]["text"], leading=1.42)
        M.pill_tag(g, 344, 508, 456, 42, "灾难：update(dfn[1], dfn[9]) 会误伤轻子树!", tone="pink", size=15.5)

    with s.group("s8-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "正确：先递归重儿子，再扫轻儿子", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 676, by + 6, 516, "严格执行 `if (son[u]) dfs2(son[u], tp);` 优先：", size=16.4, color=C.TEXT_SUB, leading=1.2)
        C.add_array_strip_in(
            g, 676, by + 76, ["1", "2", "5", "8", "9", "4", "7", "3", "6"],
            cell_w=51, cell_h=48, gap=6,
            tones=["sky", "sky", "sky", "sky", "sky", "white", "white", "white", "white"],
            indices=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
            index_size=14.0, val_size=17.0, center_in=(672, 524),
        )
        C.add_rich_text_in(g, 676, by + 148, 516, "重链 `1-2-5-8-9` 严丝合缝占据 **`[1, 2, 3, 4, 5]`**！\n整条链一次 `update(1, 1, 5, v)` 搞定，绝不波及无关点！", size=16.6, color=C.TONES["mint"]["text"], leading=1.42)
        M.pill_tag(g, 934, 508, 456, 42, "口诀：先重儿子继承 tp，再轻儿子自开新链", tone="mint", size=15.5)

    C.add_callout(s, "s8-call", 64, 594, 1152, 58, "核心不变量：**任意一条重链内部，节点 `dfn` 递增且公差恒为 1**——前提永远是 `dfs2` 先重后轻！", tone="amber", size=18.0)
    M.save_slide(s, 8, "wrong_vs_right_dfs2")


def _s09_logn_proof() -> None:
    s = M.make_slide(9, "02 · 复杂度证明", "为什么任意路径最多经过 O(log n) 条轻边与重链？")
    with s.group("s9-l", bounds=Rect(64, 154, 586, 416)) as g:
        by = M.card_with_badge(g, 64, 154, 586, 416, "证", "跨轻边一次，子树规模至少翻倍！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        # Doubling visual diagram
        nodes = {
            "p": (356, 250, "p", "violet"),
            "u": (228, 362, "u", "pink"),
            "s": (484, 362, "s", "sky"),
        }
        edges = [
            ("p", "u", C.TONES["pink"]["strong"], 2.8, "6,4", False),
            ("p", "s", C.PRIMARY, 4.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=25, size=18.5)
        M.pill_tag(g, 228, 410, 138, 30, "轻儿子 siz[u]", tone="pink", size=14.2)
        M.pill_tag(g, 484, 410, 198, 30, "重儿子 siz[s] >= siz[u]", tone="sky", size=14.2)
        C.add_rich_text_in(g, 256, 286, 62, "轻边", size=14.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 416, 286, 62, "重边", size=14.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_card_in(g, 88, 444, 538, 102, tone="violet", radius=14)

    with s.group("s9-r", bounds=Rect(674, 154, 542, 416)) as g:
        by = M.card_with_badge(g, 674, 154, 542, 416, "表", "操作总复杂度账本", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 696, by + 10, 498, 236,
            headers=["操作", "线段树调用", "总复杂度"],
            rows=[
                ["dfs1 + dfs2 + build", "建树 1 次", "O(n)"],
                ["路径修改 / 查询", "最多 2 log n 段", "O(log^{2} n)"],
                ["子树修改 / 查询", "恰好 1 段", "O(log n)"],
                ["HLD 求 LCA", "不用线段树", "O(log n)"],
            ],
            col_widths=[196, 158, 144],
            header_size=16.5, cell_size=15.5,
            aligns=["center", "center", "center"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
        C.add_bullets_in(g, 698, 466, 494, [
            "每多 1 次换链 = 多跨 1 条轻边。",
            "根到任意点 `x` 至多 `log_{2} n` 条轻边。",
        ], size=16.2, bullet_color=C.PRIMARY, space_after=10)

    C.add_formula(
        s, "s9-hld-f",
        r"\mathrm{siz}[p] \ge \mathrm{siz}[u] + \mathrm{siz}[s] + 1 > 2\,\mathrm{siz}[u] \implies h_{\mathrm{light}} \le \lfloor \log_2 n \rfloor",
        94, 456, 526, 78, size=17.6, color=C.TONES["violet"]["text"], align="center",
        preview_text="siz[p] > 2 siz[u] => light <= floor(log2 n)",
    )
    C.add_callout(s, "s9-call", 64, 594, 1152, 58, "实际竞赛中 HLD 常数极小：**`n = m = 10^{5}` 跑 `O(n log^{2} n)` 往往比很多理论单 log 结构还快！**", tone="sky", size=18.0)
    M.save_slide(s, 9, "logn_proof")


def _s10_jump_trace() -> None:
    s = M.make_slide(10, "02 · 分步演练", "路径跳链手模：从 x = 7 走到 y = 6 共换乘 3 段！")
    with s.group("s10-l", bounds=Rect(64, 154, 476, 416)) as g:
        C.add_card_in(g, 64, 154, 476, 416, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 84, 168, 436, "路径 `7 → 4 → 2 → 1 → 3 → 6`", size=17.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        nodes, edges = M.hld_tree(96, 224, 396, 290, tone_override={"7": "amber", "4": "amber", "6": "violet", "3": "violet", "2": "sky", "1": "sky", "5": "slate", "8": "slate", "9": "slate"})
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        M.pill_tag(g, 92, 340, 32, 26, "1", tone="amber", size=14.0)
        M.pill_tag(g, 464, 290, 32, 26, "2", tone="violet", size=14.0)
        M.pill_tag(g, 240, 212, 32, 26, "3", tone="sky", size=14.0)
        C.add_rich_text_in(g, 84, 540, 436, "圈内数字 = 每次调用线段树的先后顺序", size=14.5, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s10-r", bounds=Rect(562, 154, 654, 416)) as g:
        steps = [
            ("1", "dep[top[7]]=3 > dep[top[6]]=2 → 跳 x=7", "处理重链段 **`[dfn[4], dfn[7]] = [6..7]`**，然后 `x = fa[4] = 2`", "amber"),
            ("2", "dep[top[6]]=2 > dep[top[2]]=1 → 跳 y=6", "处理重链段 **`[dfn[3], dfn[6]] = [8..9]`**，然后 `y = fa[3] = 1`", "violet"),
            ("3", "top[2] == top[1] == 1 → 同链收尾！", "此时 `dep[1] < dep[2]`，处理 **`[dfn[1], dfn[2]] = [1..2]`**，结束！", "sky"),
        ]
        for i, (num, hd, desc, tn) in enumerate(steps):
            sy = 154.0 + i * 92.0
            C.add_card_in(g, 562, sy, 654, 82, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 580, sy + 8, 616, num, hd, tone=tn, r=13.5, num_size=14.0, title_size=16.2)
            C.add_rich_text_in(g, 620, sy + 42, 578, desc, size=15.0, color=C.TEXT, leading=1.2)

        C.add_card_in(g, 562, 432, 654, 138, tone="white", radius=14, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 584, 444, 610, "线段树上点亮的全部区间（刚好覆盖 6 个点，零遗漏！）", size=15.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_array_strip_in(
            g, 588, 496, ["1", "2", "5", "8", "9", "4", "7", "3", "6"],
            cell_w=59, cell_h=48, gap=7,
            tones=["sky", "sky", "white", "white", "white", "amber", "amber", "violet", "violet"],
            indices=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
            index_size=13.5, val_size=16.5, center_in=(574, 630),
        )

    C.add_callout(s, "s10-call", 64, 594, 1152, 58, "验证：`[1..2]` (`1,2`) + `[6..7]` (`4,7`) + `[8..9]` (`3,6`) = **{1, 2, 3, 4, 6, 7}**，分毫不差！", tone="mint", size=18.0)
    M.save_slide(s, 10, "jump_trace")


def _s11_jump_code_flow() -> None:
    s = M.make_slide(11, "02 · 重链剖分 HLD", "跳链代码与决策流程图：谁的链头更深，就跳谁！")
    with s.group("s11-l", bounds=Rect(64, 156, 616, 412)) as g:
        C.add_code_box_in(
            g, 64, 156, 616,
            [
                "while (top[x] != top[y])",
                "{",
                "    if (dep[top[x]] < dep[top[y]])",
                "        swap(x, y);",
                "    // 处理重链段 [dfn[top[x]], dfn[x]]",
                "    update(1, dfn[top[x]], dfn[x], v);",
                "    x = fa[top[x]];",
                "}",
                "if (dep[x] > dep[y])",
                "    swap(x, y);",
                "update(1, dfn[x], dfn[y], v);",
            ],
            title="hld_jump.cpp", hl_lines=[3, 6, 7, 11],
            size_px=16.8, line_h_px=25.0, head_h=34, pad_y=10, show_ln=False,
        )
    with s.group("s11-r", bounds=Rect(704, 156, 512, 412)) as g:
        C.add_card_in(g, 704, 156, 512, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 728, 172, 464, "四步循环状态机", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_flow_node_in(g, 756, 210, 408, 60, "① 判同链：top[x] != top[y] ?", subtitle="不同链就必须继续换乘", tone="sky", title_size=16.5, sub_size=13.5)
        C.add_arrow_in(g, 960, 272, 960, 294, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 756, 296, 408, 60, "② 保证 x 链头更深", subtitle="比 dep[top[x]] 与 dep[top[y]]", tone="amber", title_size=16.5, sub_size=13.5)
        C.add_arrow_in(g, 960, 358, 960, 380, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 756, 382, 408, 60, "③ 维护 [dfn[top[x]], dfn[x]]", subtitle="再执行 x = fa[top[x]] 上跳", tone="violet", title_size=16.5, sub_size=13.5)
        C.add_arrow_in(g, 960, 444, 960, 466, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_flow_node_in(g, 756, 468, 408, 60, "④ 同链收尾 [dfn[x], dfn[y]]", subtitle="按 dep[x] <= dep[y] 排序", tone="mint", title_size=16.5, sub_size=13.5)
    C.add_callout(s, "s11-call", 64, 594, 1152, 58, "牢记：**while 内比 `dep[top]`，while 外同链收尾比 `dep`**——这两处绝对不能混！", tone="amber", size=18.5)
    M.save_slide(s, 11, "jump_code_flow")


def _s12_counterexample() -> None:
    s = M.make_slide(12, "02 · 高频反例", "反例打脸：如果误比 dep[x] < dep[y]，一步跳过 LCA！")
    with s.group("s12-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "错写：if (dep[x] < dep[y]) swap(x, y);", tone="pink", accent_top=C.TONES["pink"]["strong"])
        nodes, edges = M.hld_tree(112, 224, 430, 246, tone_override={"7": "amber", "9": "pink", "1": "pink", "2": "sky", "3": "slate", "4": "slate", "5": "slate", "6": "slate", "8": "slate"})
        M.draw_graph(g, nodes, edges, r=19, size=16.0)
        M.pill_tag(g, 155, 456, 130, 28, "x=7 (dep=4)", tone="amber", size=14.0)
        M.pill_tag(g, 416, 470, 134, 28, "y=9 (dep=5)", tone="pink", size=14.0)
        C.add_rich_text_in(g, 84, 502, 520, "y 更深 → 误跳到 **`fa[top[9]] = fa[1] = 0`！**\n飞出根节点，**彻底错过真正的 LCA = 2！**", size=16.2, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.3)

    with s.group("s12-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "正写：if (dep[top[x]] < dep[top[y]])", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes, edges = M.hld_tree(702, 224, 430, 246, tone_override={"7": "amber", "4": "amber", "2": "mint", "9": "sky", "1": "sky", "3": "slate", "5": "slate", "6": "slate", "8": "slate"})
        M.draw_graph(g, nodes, edges, r=19, size=16.0)
        M.pill_tag(g, 748, 466, 146, 28, "top[7]=4 (dep=3)", tone="amber", size=14.0)
        M.pill_tag(g, 1020, 224, 146, 28, "top[9]=1 (dep=1)", tone="sky", size=14.0)
        C.add_rich_text_in(g, 672, 502, 524, "`dep[4]=3 > dep[1]=1` → 先跳 x=7 到 **`fa[4] = 2`！**\n与 `y=9` 会师重链 1，精准找到 **`LCA = 2`！**", size=16.2, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.3)

    C.add_callout(s, "s12-call", 64, 594, 1152, 58, "牢记这个血泪反例：**长重链底部的点 `dep` 很深，但它的链头 `top` 可能就是树根 `1`！**", tone="pink", size=18.0)
    M.save_slide(s, 12, "counterexample")


def _s13_edge_to_node() -> None:
    s = M.make_slide(13, "02 · 进阶技巧", "边权树怎么用树剖维护？图解「边权下放 + 跳过 LCA」！")
    with s.group("s13-l", bounds=Rect(64, 156, 540, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 540, 412, "图", "每条边唯一绑定到更深的儿子节点", tone="sky", accent_top=C.PRIMARY)
        nodes = {
            "r": (334, 246, "1", "slate"),
            "2": (214, 354, "2", "sky"),
            "3": (454, 354, "3", "sky"),
            "4": (154, 466, "4", "mint"),
            "5": (274, 466, "5", "mint"),
        }
        edges = [
            ("r", "2", C.TONES["pink"]["strong"], 2.8, "6,4", False),
            ("r", "3", C.CARD_BORDER, 2.4, None, False),
            ("2", "4", C.PRIMARY, 3.8, None, False),
            ("2", "5", C.PRIMARY, 3.8, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.5)
        M.pill_tag(g, 174, 286, 146, 28, "× 不算这条父边", tone="pink", size=14.0)
        M.pill_tag(g, 114, 412, 68, 26, "w=5", tone="mint", size=14.0)
        M.pill_tag(g, 314, 412, 68, 26, "w=8", tone="mint", size=14.0)
        C.add_rich_text_in(g, 88, 506, 492, "路径 `4 → 2 → 5` 的边权 = **`w[4] + w[5]`**，\n**绝不包含 `LCA=2` 头顶的父边 `w[2]`！**", size=15.6, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.34)

    with s.group("s13-r", bounds=Rect(628, 156, 588, 412)) as g:
        by = M.card_with_badge(g, 628, 156, 588, 412, "改", "点权 vs 边权：唯一要改的一行！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_card_in(g, 654, by + 18, 536, 98, tone="slate", radius=14)
        C.add_rich_text_in(g, 674, by + 32, 496, "**点权版**（包含 `LCA` 本身）：", size=16.5, bold=True, color=C.TEXT_SUB, leading=1.0)
        C.add_rich_text_in(g, 674, by + 64, 496, "`update(1, dfn[x], dfn[y], v);`", size=18.0, bold=True, color=C.TEXT, leading=1.0)

        C.add_card_in(g, 654, by + 136, 536, 114, tone="mint", radius=14)
        C.add_rich_text_in(g, 674, by + 152, 496, "**边权版**（跳过 `LCA` 自身，特判 `x == y`）：", size=16.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 674, by + 188, 496, "`if (x != y) update(1, dfn[x] + 1, dfn[y], v);`", size=17.4, bold=True, color=C.TONES["mint"]["text"], leading=1.0)

        C.add_rich_text_in(g, 654, 496, 536, "小提醒：求边权路径 `max` 时初值设为 `-INF`，且 `x == y` 直接返回 `0`（空路径）！", size=15.6, color=C.TEXT_SUB, align="center", leading=1.3)

    C.add_callout(s, "s13-call", 64, 594, 1152, 58, "牢记：**`dfn[x] + 1`** 刚好跳过 `LCA(x, y)` 头顶那条多余父边，其余代码一行都不用改！", tone="mint", size=18.0)
    M.save_slide(s, 13, "edge_to_node")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_motivation()
    _s04_hld_defs_visual()
    _s05_pipeline()
    _s06_dfs1_trace()
    _s07_dfs2_trace()
    _s08_wrong_vs_right_dfs2()
    _s09_logn_proof()
    _s10_jump_trace()
    _s11_jump_code_flow()
    _s12_counterexample()
    _s13_edge_to_node()
