"""Lecture 54 Part 1 (Slides 1-16): Cover, Roadmap, Cut Vertices, Bridges, eBCC, vBCC & Visual Traces."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    g = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 54 讲",
        title_lines=["割点、割边、双连通", "分量与 2-SAT"],
        subtitle_en="Articulation Points · Bridges · BCC · 2-SAT",
        intro="从无向图“删谁会断连”到布尔二选一逻辑蕴含图！一份 Tarjan 模板通杀无向连通性与 2-SAT 经典建模。",
        tags=[("割点 / 割边", "sky"), ("边双 / 圆方树", "mint"), ("2-SAT 建模", "violet")],
    )
    try:
        C.add_rich_text_in(g, 764, 152, 428, "7 点无向图：红点=割点，红虚线=桥", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes, edges = M.bcc_graph(804, 232, 348, 250)
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        M.pill_tag(g, 978, 212, 128, 30, "割点: 3, 4, 6", tone="pink", size=14.2)
        M.pill_tag(g, 978, 502, 168, 30, "桥: (3,4) 与 (6,7)", tone="amber", size=14.2)
        C.add_rich_text_in(g, 764, 540, 428, "底色：粉=割点 · 蓝/绿=双连通环 · 橙=桥端叶点", size=14.6, bold=True, color=C.TEXT, align="center", leading=1.0)
    finally:
        g.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = M.make_slide(2, "01 · 学习地图", "第 54 讲路线：无向双连通与逻辑蕴含图")
    cards = [
        ("1", "割点与桥直觉", "sky", ["枢纽/独木桥类比", "dfn/low 两帧手推", "重边反例与 ^1 技巧", "P3388 割点模板"]),
        ("2", "边双 eBCC", "mint", ["删桥后剩连通块", "缩点必为一棵树", "P8436 完整代码", "Robbins 强连通定向"]),
        ("3", "点双与圆方树", "violet", ["割点归属多个点双", "圆点+方点树化结构", "与边双写法 3 行差", "P4630 铁人两项思路"]),
        ("4", "2-SAT 建模", "amber", ["x 与 !x 拆点蕴含", "对称逆否边与矛盾环", "scc 小=拓扑靠后", "P4782 与前缀优化"]),
    ]
    cw, ch, gap = 264.0, 344.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s2-c{i}", bounds=Rect(x, 188, cw, ch)) as g:
            by = M.card_with_badge(g, x, 188, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_bullets_in(g, x + 18, by + 18, cw - 36, items, size=17.0, bullet_color=C.TONES[tn]["strong"], space_after=19)
            M.pill_tag(g, x + cw / 2.0, 490, 174, 36, ["第 3-10 页", "第 11-16 页", "第 17-19 页", "第 20-33 页"][i], tone=tn, size=15.0)
        if i < 3:
            with s.group(f"s2-arr{i}", bounds=Rect(x + cw, 344, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 360, x + cw + gap - 4, 360, color=C.PRIMARY, width=2.8)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "前置衔接：第 53 讲 Tarjan SCC → 同一个 `dfn / low` 骨架升级解决无向连通性与 2-SAT！", tone="sky", size=18.0)
    M.save_slide(s, 2, "roadmap")


def _s03_analogy() -> None:
    s = M.make_slide(3, "02 · 直观类比", "删掉谁会断路？交通枢纽（割点）vs 独木桥（割边）")
    with s.group("s3-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "点", "割点 = 唯一的交通枢纽城市", tone="pink", accent_top=C.TONES["pink"]["strong"])
        nodes = {
            "a": (176, 300, "1", "sky"),
            "b": (176, 408, "2", "sky"),
            "c": (344, 354, "3", "pink"),
            "d": (512, 300, "4", "mint"),
            "e": (512, 408, "5", "mint"),
        }
        edges = [
            ("a", "b", C.PRIMARY, 3.2, None, False),
            ("a", "c", C.PRIMARY, 3.2, None, False),
            ("b", "c", C.PRIMARY, 3.2, None, False),
            ("c", "d", C.TONES["mint"]["strong"], 3.2, None, False),
            ("c", "e", C.TONES["mint"]["strong"], 3.2, None, False),
            ("d", "e", C.TONES["mint"]["strong"], 3.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        M.pill_tag(g, 344, 290, 126, 28, "删掉点 3 → 断!", tone="pink", size=14.0)
        C.add_rich_text_in(g, 88, 466, 512, "删掉点 `3` 及其连边后，左右两个环彻底失联！\n**注意**：图中没有任何一条单独的边是割边！", size=16.4, color=C.TEXT, align="center", leading=1.42)

    with s.group("s3-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "边", "割边（桥）= 两岸之间唯一的独木桥", tone="amber", accent_top=C.TONES["amber"]["strong"])
        nodes = {
            "a": (764, 300, "1", "sky"),
            "b": (764, 408, "2", "sky"),
            "c": (874, 354, "3", "sky"),
            "d": (994, 354, "4", "mint"),
            "e": (1104, 300, "5", "mint"),
            "f": (1104, 408, "6", "mint"),
        }
        edges = [
            ("a", "b", C.PRIMARY, 3.2, None, False),
            ("a", "c", C.PRIMARY, 3.2, None, False),
            ("b", "c", C.PRIMARY, 3.2, None, False),
            ("c", "d", C.TONES["amber"]["strong"], 4.2, "6,4", False),
            ("d", "e", C.TONES["mint"]["strong"], 3.2, None, False),
            ("d", "f", C.TONES["mint"]["strong"], 3.2, None, False),
            ("e", "f", C.TONES["mint"]["strong"], 3.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        M.pill_tag(g, 934, 290, 128, 28, "炸掉桥 (3,4)", tone="amber", size=14.0)
        C.add_rich_text_in(g, 676, 466, 516, "炸掉独木桥 `(3, 4)` 后图立刻裂成 2 块！\n**重要关系**：有桥不一定两侧端点都是割点（如叶点）。", size=16.4, color=C.TEXT, align="center", leading=1.42)

    C.add_callout(s, "s3-call", 64, 594, 1152, 58, "牢记核心直觉：**割点看 `v` 能不能绕过 `u` 回到 `u` 上面；桥看 `v` 能不能绕回 `u` 或 `u` 上面！**", tone="sky", size=18.0)
    M.save_slide(s, 3, "analogy")


def _s04_cut_cond() -> None:
    s = M.make_slide(4, "02 · 割点判定", "Tarjan 割点双条件：非根 >=，根节点 child >= 2！")
    with s.group("s4-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "非", "非根节点 u：至少一个儿子回不去", tone="sky", accent_top=C.PRIMARY)
        nodes = {
            "p": (344, 250, "p", "slate"),
            "u": (344, 344, "u", "pink"),
            "v": (236, 438, "v", "sky"),
            "w": (452, 438, "w", "mint"),
        }
        edges = [
            ("p", "u", C.TEXT_MUTED, 2.8, None, False),
            ("u", "v", C.PRIMARY, 3.6, None, False),
            ("u", "w", C.TONES["mint"]["strong"], 3.6, None, False),
            ("w", "p", C.TONES["mint"]["strong"], 2.8, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 88, 488, 512, "儿子 `v` 最高只能回到 `u` 自己（**`low[v] >= dfn[u]`**）\n→ 删掉 `u` 后 `v` 彻底回不到祖先 `p`，**`u` 是割点！**", size=15.8, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.36)

    with s.group("s4-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "根", "根节点 rt：看 DFS 树亲儿子个数", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "r1": (792, 270, "r", "slate"),
            "a": (792, 376, "a", "sky"),
            "r2": (1060, 270, "r", "pink"),
            "b": (984, 376, "b", "mint"),
            "c": (1136, 376, "c", "mint"),
        }
        edges = [
            ("r1", "a", C.PRIMARY, 3.4, None, False),
            ("r2", "b", C.TONES["mint"]["strong"], 3.4, None, False),
            ("r2", "c", C.TONES["mint"]["strong"], 3.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        M.pill_tag(g, 792, 434, 156, 28, "child=1 → 非割点", tone="slate", size=14.0)
        M.pill_tag(g, 1060, 434, 156, 28, "child=2 → 是割点", tone="pink", size=14.0)
        C.add_rich_text_in(g, 676, 488, 516, "根没有祖先，任意儿子都有 `low[v] >= dfn[rt]`！\n**必须判 `child >= 2`（在 DFS 树里的独立分支数）！**", size=15.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.36)

    C.add_callout(s, "s4-call", 64, 594, 1152, 58, "牢记：**用布尔数组 `isCut[u] = true` 记录割点**，避免同一个割点因多个儿子满足条件被重复计入！", tone="sky", size=18.0)
    M.save_slide(s, 4, "cut_cond")


def _s05_trace_frame1() -> None:
    s = M.make_slide(5, "02 · 两帧手推 (1/2)", "第 1 帧：DFS 深入并标记 dfn / low 时间戳")
    with s.group("s5-l", bounds=Rect(64, 154, 560, 416)) as g:
        C.add_card_in(g, 64, 154, 560, 416, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 170, 520, "从点 1 出发 DFS：`1 → 2 → 3 → 4 → 5 → 6 → 7`", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes, edges = M.bcc_graph(116, 232, 444, 260, tone_override={"1": "sky", "2": "sky", "3": "sky", "4": "mint", "5": "mint", "6": "mint", "7": "amber"})
        M.draw_graph(g, nodes, edges, r=21, size=16.5)
        C.add_rich_text_in(g, 84, 524, 520, "底色：蓝=第 1 个环 · 绿=第 2 个环 · 橙=孤立叶点", size=14.6, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s5-r", bounds=Rect(648, 154, 568, 416)) as g:
        C.add_card_in(g, 648, 154, 568, 416, tone="white", radius=16, accent_top=C.TONES["sky"]["strong"])
        C.add_rich_text_in(g, 672, 170, 520, "刚访问完所有点时的初始 dfn[] 与返祖边更新", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_table_in(
            g, 672, 210, 520, 290,
            headers=["节点 u", "dfn[u]", "触发的返祖边", "初始 low[u]"],
            rows=[
                ["1", "1", "—", "1"],
                ["2", "2", "—", "2"],
                ["3", "3", "3 → 1 (dfn=1)", "1"],
                ["4", "4", "—", "4"],
                ["5", "5", "—", "5"],
                ["6", "6", "6 → 4 (dfn=4)", "4"],
                ["7", "7", "—", "7"],
            ],
            col_widths=[100, 100, 190, 130],
            header_size=16.0, cell_size=15.0,
            aligns=["center"] * 4,
            row_tones=["sky", "sky", "sky", "mint", "mint", "mint", "amber"],
        )
        C.add_rich_text_in(g, 672, 520, 520, "关键：非树边 `3→1` 和 `6→4` 用 **`dfn[v]`** 拉低 `low`！", size=15.6, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)

    C.add_callout(s, "s5-call", 64, 594, 1152, 58, "回溯前，每个点只靠**自己的返祖边**拉低了 `low`；下一步回溯上传 `low[v]`！", tone="sky", size=18.0)
    M.save_slide(s, 5, "trace_frame1")


def _s06_trace_frame2() -> None:
    s = M.make_slide(6, "02 · 两帧手推 (2/2)", "第 2 帧：回溯上传 low[v]，割点与桥同时现形！")
    with s.group("s6-l", bounds=Rect(64, 154, 560, 416)) as g:
        C.add_card_in(g, 64, 154, 560, 416, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 84, 170, 520, "最终结果：红点 = 割点 {3, 4, 6}，虚线 = 桥", size=16.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        nodes, edges = M.bcc_graph(116, 232, 444, 260)
        M.draw_graph(g, nodes, edges, r=21, size=16.5)
        C.add_rich_text_in(g, 84, 524, 520, "底色：粉=割点 · 蓝/绿=环上普通点 · 橙=桥端叶点", size=14.6, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s6-r", bounds=Rect(648, 154, 568, 416)) as g:
        C.add_card_in(g, 648, 154, 568, 416, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, 170, 520, "回溯判定表（每条树边 u → v 逐一检查）", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_table_in(
            g, 672, 210, 520, 290,
            headers=["树边 u→v", "dfn[u]", "low[v]", "割点 / 桥判定"],
            rows=[
                ["6 → 7", "6", "7", "7 > 6：6割点 + 桥!"],
                ["5 → 6", "5", "4", "4 < 5：都不是"],
                ["4 → 5", "4", "4", "4 = 4：4是割点"],
                ["3 → 4", "3", "4", "4 > 3：3割点 + 桥!"],
                ["2 → 3", "2", "1", "1 < 2：都不是"],
                ["1 → 2", "1", "1", "根 child=1：非割点"],
            ],
            col_widths=[118, 86, 86, 230],
            header_size=16.0, cell_size=15.0,
            aligns=["center"] * 4,
            row_tones=["pink", "mint", "pink", "pink", "sky", "slate"],
        )
        C.add_rich_text_in(g, 672, 520, 520, "对比一目了然：**桥是严格 `>`**，**割点是 `>=`**！", size=16.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)

    C.add_callout(s, "s6-call", 64, 594, 1152, 58, "记住：点 1 虽然满足 `low[2] >= dfn[1]`，但它是**根且只有一个亲儿子 `child=1`**，不是割点！", tone="pink", size=18.0)
    M.save_slide(s, 6, "trace_frame2")


def _s07_cut_why_dfn() -> None:
    s = M.make_slide(7, "02 · 高频灵魂拷问", "为什么非树边必须写 dfn[v]，而不能写 low[v]？")
    with s.group("s7-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "错写：low[u] = min(low[u], low[v])", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 10, 512, [
            "设想两个环在**割点 `u`** 处相接（如 `1-2-3-1` 与 `3-4-5-3`）。",
            "点 `5` 通过返祖边连向割点 `3` 时，**`low[3]` 已经被点 1 拉成 `1`**！",
            "若错用 `low[v]`，`low[5]` 会误以为自己能“**瞬移穿过割点 3**”到达点 1！",
            "结果：**点 3 被漏判成非割点，整题直接 WA！**",
        ], size=16.6, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        M.pill_tag(g, 344, 496, 448, 42, "危害：错用 low[v] 会穿透割点 → 必 WA！", tone="pink", size=15.5)

    with s.group("s7-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "正写：low[u] = min(low[u], dfn[v])", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 10, 516, [
            "`low[u]` 的严格定义：**最多走一条非树边**能回到的最小 `dfn`。",
            "走非树边 `(u, v)` 时，**不能再借道 `v` 的其他路径**继续往上跳！",
            "求 **SCC（第 53 讲）**时，恰好碰巧用 `low[v]` 也能 AC；但求**割点 / 点双**时，**用 `low[v]` 必错无疑！**",
        ], size=16.6, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 934, 496, 460, 42, "铁律：无论 SCC 还是割点，非树边一律写 dfn[v]！", tone="mint", size=15.5)

    C.add_callout(s, "s7-call", 64, 594, 1152, 58, "养成肌肉记忆：**树边用 `low[v]`，非树边用 `dfn[v]`**——一辈子不踩坑！", tone="mint", size=18.0)
    M.save_slide(s, 7, "cut_why_dfn")


def _s08_p3388_c1a() -> None:
    M.add_code_slide(
        8, "03 · 模板一：P3388", "P3388 代码 (1/4)：Tarjan 求割点入口与树边递归", "p3388_c1a",
        M.P3388_CODE, "p3388.cpp", 7, 16, [9, 10, 14, 16],
        "割点 DFS 前半段",
        [
            "入口打戳：`dfn[u] = low[u] = ++clk;`。",
            "局部变量 `child` 只统计 **DFS 搜索树上的独立儿子数**（根节点用）。",
            "遇到未访问邻点 `v`，递归 `tarjan(v, rt)`。",
        ],
        "拆页展示更清爽",
        "每页严格 `<= 15` 行代码，字号更大、行距更疏朗，讲课与复习都能一眼看清！",
        "宁可多拆 1 页，也绝不把 20 行代码挤在一个框里！",
        "sky",
    )


def _s08_p3388_c1b() -> None:
    M.add_code_slide(
        9, "03 · 模板一：P3388", "P3388 代码 (2/4)：low 更新与双判据标割点", "p3388_c1b",
        M.P3388_CODE, "p3388.cpp", 17, 28, [17, 18, 20, 24, 26],
        "割点核心双判据",
        [
            "树边回溯：`low[u] = min(low[u], low[v]);`。",
            "非根判据：`low[v] >= dfn[u] && u != rt` → 标记割点。",
            "根节点判据：独立分支数 **`child >= 2`** → 标记割点！",
        ],
        "去重技巧",
        "用布尔数组 `isCut[u] = true` 自动去重——同一个割点可能被多个儿子重复触发！",
        "割点不需要栈，也不需要管重边（重边不影响删点后的连通性）！",
        "sky",
    )


def _s09_p3388_c2a() -> None:
    M.add_code_slide(
        10, "03 · 模板一：P3388", "P3388 代码 (3/4)：main() 建图与多连通块 DFS", "p3388_c2a",
        M.P3388_CODE, "p3388.cpp", 29, 43, [38, 39, 41, 43],
        "无向图建图与启动",
        [
            "每条无向边双向加入 `g[u]`、`g[v]`。",
            "原图**可能不连通**！必须循环 `1..n`，遇未访问点就以它为根启动 `tarjan(i, i)`。",
        ],
        "关同步加速与提醒",
        "数据量较大时加上 `ios::sync_with_stdio(false); cin.tie(0);` 防止 I/O 拖慢；切记每次启动的第二个参数是当前树根 `rt = i`！",
        "牢记：每次启动 `tarjan(i, i)` 的第二个参数是当前连通块的**树根 `rt = i`**！",
        "mint",
    )


def _s09_p3388_c2b() -> None:
    M.add_code_slide(
        11, "03 · 模板一：P3388", "P3388 代码 (4/4)：收集割点与升序输出", "p3388_c2b",
        M.P3388_CODE, "p3388.cpp", 44, 52, [46, 47, 48, 50],
        "自动升序输出",
        [
            "按 `1..n` 顺序把所有 `isCut[i] == true` 的编号 push 进 `ans`。",
            "无需额外 `sort`，天然满足题目要求的升序输出。",
            "末尾显式写出 `return 0;`！",
        ],
        "自测结果",
        "样例 `6 7` 精准输出割点 `5`（共 `1` 个），`g++-15 -Wall -Wextra -Werror` 零警告通过！",
        "这份 P3388 模板共 52 行，清爽通透，考场 3 分钟盲打零 bug！",
        "mint",
    )


def _s10_parallel_edge() -> None:
    s = M.make_slide(12, "04 · 高频反例", "重边反例：为什么求桥不能写 if (v == fa) continue？")
    with s.group("s10-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "错写：跳过所有指向父亲的边", tone="pink", accent_top=C.TONES["pink"]["strong"])
        nodes = {
            "1": (200, 326, "1", "sky"),
            "2": (488, 326, "2", "sky"),
        }
        edges = [
            ("1", "2", C.TONES["pink"]["strong"], 3.6, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=24, size=18.0)
        M.pill_tag(g, 344, 276, 174, 30, "第 1 条边 (1-2) 树边", tone="sky", size=14.0)
        M.pill_tag(g, 344, 376, 174, 30, "第 2 条边 (1-2) 重边!", tone="pink", size=14.0)
        C.add_rich_text_in(g, 88, 444, 512, "若写 `if (v == fa) continue;`：\n第 2 条重边也被**误跳过** → `low[2]=2 > dfn[1]=1`\n**错把重边判成了桥！**", size=15.8, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.38)

    with s.group("s10-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "正写：链式前向星 tot = 1 + 异或 1", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_array_strip_in(
            g, 696, 268, ["2", "3", "4", "5"],
            cell_w=104, cell_h=54, gap=14,
            tones=["sky", "sky", "mint", "mint"],
            indices=["正边1", "反边1", "正边2", "反边2"],
            index_size=14.5, val_size=19.0, center_in=(676, 516),
        )
        C.add_bullets_in(g, 676, 356, 516, [
            "从 **`tot = 1`** 开始，第 1 条无向边编号为 **`(2, 3)`**。",
            "正反边互为 **`e ^ 1`**：`2^1=3, 3^1=2, 4^1=5`！",
            "只跳过真正走来的那条边：**`else if (e != (inEdge ^ 1))`**，第 2 条重边正常更新 `low`！",
        ], size=16.0, bullet_color=C.TONES["mint"]["strong"], space_after=13)

    C.add_callout(s, "s10-call", 64, 594, 1152, 58, "牢记：**边双/求桥遇到重边，必须用 `tot = 1` 成对编号 + `e != (inEdge ^ 1)`！**", tone="amber", size=18.0)
    M.save_slide(s, 12, "parallel_edge")


def _s11_bridge_ebcc() -> None:
    s = M.make_slide(13, "04 · 边双连通分量", "边双 eBCC 与缩点树：删掉所有桥后剩下的就是树！")
    with s.group("s11-l", bounds=Rect(64, 156, 576, 412)) as g:
        C.add_card_in(g, 64, 156, 576, 412, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 84, 174, 536, "原图 → 删桥标记 → 缩成一棵树（森林）", size=17.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        nodes = {
            "A": (176, 336, "A", "sky"),
            "B": (352, 336, "B", "mint"),
            "C": (528, 336, "C", "amber"),
        }
        edges = [
            ("A", "B", C.TONES["pink"]["strong"], 3.6, "6,4", False),
            ("B", "C", C.TONES["pink"]["strong"], 3.6, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=28, size=19.0)
        M.pill_tag(g, 176, 396, 128, 28, "环 {1, 2, 3}", tone="sky", size=14.0)
        M.pill_tag(g, 352, 396, 128, 28, "环 {4, 5, 6}", tone="mint", size=14.0)
        M.pill_tag(g, 528, 396, 108, 28, "叶 {7}", tone="amber", size=14.0)
        C.add_rich_text_in(g, 84, 466, 536, "桥 `(3,4)` 和 `(6,7)` 变成树边，**绝对不会再有环！**\n缩点树可以直接接 **LCA、树上差分、树的直径**！", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.38)

    with s.group("s11-r", bounds=Rect(664, 156, 552, 412)) as g:
        by = M.card_with_badge(g, 664, 156, 552, 412, "法", "两步 DFS 秒求所有边双分量", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 688, by + 12, 504, [
            "**第 1 步（Tarjan 标桥）**：当 `low[v] > dfn[u]` 时，标记 `isBridge[e] = isBridge[e ^ 1] = true`。",
            "**第 2 步（避桥 DFS）**：从每个未访问点出发，只走 `!isBridge[e]` 的边，搜出的每个连通块就是一个 **eBCC**！",
            "**优势**：逻辑极其直观，不需要维护栈，零 bug 风险！",
        ], size=16.6, bullet_color=C.PRIMARY, space_after=16)
        M.pill_tag(g, 940, 496, 448, 42, "复杂度：两步 DFS 严格线性 O(n + m)", tone="sky", size=15.5)

    C.add_callout(s, "s11-call", 64, 594, 1152, 58, "定理：**至少加几条边能让整图变成边双？** 答案 = `ceil(缩点树叶子数 / 2)`！", tone="mint", size=18.0)
    M.save_slide(s, 13, "bridge_ebcc")


def _s12_p8436_c1() -> None:
    M.add_code_slide(
        14, "04 · 模板二：P8436", "P8436 代码 (1/3)：链式前向星成对建边", "p8436_c1",
        M.P8436_CODE, "p8436.cpp", 5, 14, [5, 11, 12, 13],
        "为什么 tot 从 1 开始？",
        [
            "第 1 次 `++tot` 得到 `2`，第 2 次得到 `3`。",
            "`2` 和 `3` 二进制只差最后一位，天然满足 `e ^ 1` 互指！",
            "数组 `to/nxt/isBridge` 必须开 `Maxm * 2 + 5`！",
        ],
        "提醒自环",
        "本题数据可能含自环 `u == v`，自环不会成为桥，且 `tot = 1` + `e ^ 1` 天然兼容重边。",
        "牢记：**只要写无向图求桥/边双，先写 `tot = 1`！**",
        "sky",
    )


def _s13_p8436_c2() -> None:
    M.add_code_slide(
        15, "04 · 模板二：P8436", "P8436 代码 (2/3)：Tarjan 标记所有桥", "p8436_c2",
        M.P8436_CODE, "p8436.cpp", 15, 30, [17, 23, 25, 28],
        "求桥 3 行核心",
        [
            "入参传**入边编号 `inEdge`**（根传 `0`）。",
            "树边回溯：严格 **`low[v] > dfn[u]`** 时双向标桥。",
            "非树边：严格 **`e != (inEdge ^ 1)`** 才用 `dfn[v]` 更新！",
        ],
        "易错细节",
        "标桥时务必同时标 **`isBridge[e]` 和 `isBridge[e ^ 1]`**，否则第 2 步避桥 DFS 会从反方向偷渡过桥！",
        "记住：**严格 `>` 才是桥**（`=` 说明 `v` 还能绕回 `u`，那条边在环上！）。",
        "mint",
    )


def _s14_p8436_c3() -> None:
    M.add_code_slide(
        16, "04 · 模板二：P8436", "P8436 代码 (3/3)：避桥 DFS 收集边双分量", "p8436_c3",
        M.P8436_CODE, "p8436.cpp", 32, 42, [34, 35, 39, 40],
        "清爽的避桥收集",
        [
            "把所有桥想象成已经被炸断。",
            "对每个未访问点跑普通 DFS，跳过 `isBridge[e]`。",
            "一次 DFS 收集到的 `cur` 就是一个完整的边双连通分量！",
        ],
        "自测结果",
        "样例 `5 5` 输出 3 个边双：`{1, 3, 2}`、`{4}`、`{5}`，`g++-15 -Wall -Wextra -Werror` 零警告！",
        "P8436 的 `n` 可达 `5e5`，两步 DFS 线性 `O(n + m)` 轻松通过！",
        "violet",
    )


def _s15_vbcc_bct() -> None:
    s = M.make_slide(17, "05 · 点双与圆方树", "圆方树（Block-Cut Tree）：把任意无向图彻底树化！")
    with s.group("s15-l", bounds=Rect(64, 156, 568, 412)) as g:
        C.add_card_in(g, 64, 156, 568, 412, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 84, 174, 528, "每个点双建一个「方点」，连向它包含的所有「圆点」", size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        nodes = {
            "1": (160, 276, "1", "sky"),
            "2": (160, 412, "2", "sky"),
            "S1": (272, 344, "A", "violet"),
            "3": (384, 344, "3", "pink"),
            "S2": (496, 344, "B", "violet"),
            "4": (568, 276, "4", "mint"),
            "5": (568, 412, "5", "mint"),
        }
        edges = [
            ("1", "S1", C.TONES["violet"]["strong"], 2.8, None, False),
            ("2", "S1", C.TONES["violet"]["strong"], 2.8, None, False),
            ("3", "S1", C.TONES["violet"]["strong"], 2.8, None, False),
            ("3", "S2", C.TONES["violet"]["strong"], 2.8, None, False),
            ("4", "S2", C.TONES["violet"]["strong"], 2.8, None, False),
            ("5", "S2", C.TONES["violet"]["strong"], 2.8, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=20, size=16.0)
        C.add_rich_text_in(g, 84, 480, 528, "底色：蓝/绿=普通圆点 · 粉=割点圆点 · **紫=方点(代表点双)**", size=14.6, bold=True, color=C.TEXT_SUB, align="center", leading=1.2)
        C.add_rich_text_in(g, 84, 514, 528, "割点 `3` 同时连着方点 `A` 和 `B` → **圆方交替构成一棵树！**", size=15.4, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)

    with s.group("s15-r", bounds=Rect(656, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 656, 156, 560, 412, "神", "为什么省选爱考圆方树？", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 680, by + 12, 512, [
            "**点数可控**：总点数最多 `< 2n`，依然是线性大小！",
            "**核心性质**：原图两点间「所有简单路径的并集」，恰好就是圆方树上对应路径经过的**所有方点覆盖的点**！",
            "**经典题 P4630《铁人两项》**：方点权值设为 `点双大小`，圆点权值设为 `-1`，转化为树上路径和问题！",
        ], size=16.6, bullet_color=C.TONES["violet"]["strong"], space_after=16)
        M.pill_tag(g, 936, 496, 448, 42, "建模技巧：方点权值 = +siz，圆点权值 = -1", tone="violet", size=15.5)

    C.add_callout(s, "s15-call", 64, 594, 1152, 58, "牢记：**遇「简单路径经过的所有点」或「仙人掌图」→ 立刻想到圆方树！**", tone="violet", size=18.0)
    M.save_slide(s, 17, "vbcc_bct")


def _s16_vbcc_diff() -> None:
    s = M.make_slide(18, "05 · 点双 vs 边双", "点双 P8435 与边双 P8436 写法核心 3 行差异")
    with s.group("s16-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "边", "边双 eBCC（P8436）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 88, by + 14, 512, [
            "判定位置：标记 `isBridge[e]` 后单独再跑一次 DFS。",
            "判定条件：**严格 `low[v] > dfn[u]`**。",
            "重边处理：**必须** `tot = 1` + `e != (inEdge ^ 1)`。",
            "特点：每个**点**只属于**恰好 1 个**边双。",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=16)
    with s.group("s16-r", bounds=Rect(648, 166, 568, 384)) as g:
        by = M.card_with_badge(g, 648, 166, 568, 384, "点", "点双 vBCC（P8435）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, by + 14, 520, [
            "判定位置：递归儿子 `tarjan(v)` **返回后立刻**弹栈。",
            "判定条件：**`low[v] >= dfn[u]`**。",
            "弹栈终点：弹到 **`x == v`**，再手动把 **`u` 也加入**（不出栈！）。",
            "特点：**割点**会同时属于多个点双；孤立点单独成点双。",
        ], size=17.0, bullet_color=C.TONES["violet"]["strong"], space_after=16)
    C.add_callout(s, "s16-call", 64, 594, 1152, 58, "记住：**边双按点划分互不相交；点双按边划分，割点可以身兼多职！**", tone="violet", size=18.0)
    M.save_slide(s, 18, "vbcc_diff")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_analogy()
    _s04_cut_cond()
    _s05_trace_frame1()
    _s06_trace_frame2()
    _s07_cut_why_dfn()
    _s08_p3388_c1a()
    _s08_p3388_c1b()
    _s09_p3388_c2a()
    _s09_p3388_c2b()
    _s10_parallel_edge()
    _s11_bridge_ebcc()
    _s12_p8436_c1()
    _s13_p8436_c2()
    _s14_p8436_c3()
    _s15_vbcc_bct()
    _s16_vbcc_diff()
