"""Lecture 54 Part 3 (Slides 29-42): Pitfalls, Contest Tips, Review, Summary, Homework & Next Lecture."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s29_pitfalls1() -> None:
    s = M.make_slide(32, "09 · 高频易错坑", "避坑清单 (1/2)：割点、割边与边双")
    with s.group("s29-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "1", "割点非树边错写成 low[v]",
            [
                ("触发原因", "照抄树边语句", "slate"),
                ("错误写法", "`low[u]=min(low[u],low[v])`", "pink"),
                ("正确写法", "`low[u]=min(low[u],dfn[v])`", "mint"),
                ("自检口诀", "非树边永远用 dfn[v]", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "2", "有重边时用 v == fa 跳过父边",
            [
                ("触发原因", "没用入边编号", "slate"),
                ("错误写法", "`if (v == fa) continue;`", "pink"),
                ("正确写法", "`tot=1; e!=(inEdge^1)`", "mint"),
                ("自检口诀", "边双桥必用异或 1", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "3", "根节点割点漏判 child >= 2",
            [
                ("触发原因", "统一用 >= 判定", "slate"),
                ("错误写法", "`if (low[v] >= dfn[u])`", "pink"),
                ("正确写法", "`u==rt && child>=2`", "mint"),
                ("自检口诀", "单儿根绝不是割点", "amber"),
            ],
        )
    C.add_callout(s, "s29-call", 64, 596, 1152, 54, "写边双时必测一组含重边的数据：`1-2, 1-2, 2-3` → **必须输出 2 个边双！**", tone="pink", size=18.0)
    M.save_slide(s, 32, "pitfalls1")


def _s30_pitfalls2() -> None:
    s = M.make_slide(33, "09 · 高频易错坑", "避坑清单 (2/2)：2-SAT 建图与输出")
    with s.group("s30-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "4", "2-SAT 有数组忘了开 2n",
            [
                ("触发原因", "习惯性写 Maxn", "slate"),
                ("错误写法", "`int dfn[Maxn + 5];`", "pink"),
                ("正确写法", "`int dfn[2*Maxn + 5];`", "mint"),
                ("自检口诀", "拆点后所有数组乘 2", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "5", "忘记跑满 1..2n 全部点",
            [
                ("触发原因", "循环只跑到 n", "slate"),
                ("错误写法", "`for (i=1; i<=n; i++)`", "pink"),
                ("正确写法", "`for (i=1; i<=2*n; i++)`", "mint"),
                ("自检口诀", "外层循环也必须 2n", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "6", "强约束方向写反（A→!A）",
            [
                ("触发原因", "语义直觉混淆", "slate"),
                ("错误写法", "强制 A 真连 A → !A", "pink"),
                ("正确写法", "强制 A 真连 !A → A", "mint"),
                ("自检口诀", "假设错了就必推到对", "amber"),
            ],
        )
    C.add_callout(s, "s30-call", 64, 596, 1152, 54, "写完 2-SAT 后，把输出的解代回所有约束暴力 check 一遍，**5 行校验保你零 WA！**", tone="amber", size=18.0)
    M.save_slide(s, 33, "pitfalls2")


def _s31_contest_tips() -> None:
    s = M.make_slide(34, "09 · 三赛制实战", "OI / ICPC / CF 差异化实战要点")
    cols = [
        ("OI / 省选", "sky", [
            "圆方树是省选/NOI 常客，务必在学完本讲后补做 P4630《铁人两项》。",
            "2-SAT 常结合 **二分答案 + 前缀优化建图** 压轴出场。",
            "多测务必清空 `head[]` 与重置 `tot = 1`！",
        ]),
        ("ICPC 区域赛", "mint", [
            "遇到“每项决策只有 2 种选法”的限制题，**立刻检查能不能写成 2-SAT**！",
            "P8436 边双缩点树适合与树上 LCA / 差分结合。",
            "模板精简，建议两人赛前互相核对 `^1` 与 `2n`。",
        ]),
        ("CF / AtCoder", "violet", [
            "CF 1438C / 1215F / 568C 都是经典 2-SAT 变形。",
            "无向边定向成强连通图构造题，必用 Robbins 桥判定！",
            "遇“删边连通度”优先想到边双缩点树叶子公式。",
        ]),
    ]
    cw, gap = 368.0, 24.0
    for i, (ttl, tn, items) in enumerate(cols):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s31-c{i}", bounds=Rect(x, 180, cw, 356)) as g:
            by = M.card_with_badge(g, x, 180, cw, 356, str(i + 1), ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 22, by + 14, cw - 44, items, size=16.8, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s31-call", 64, 594, 1152, 58, "定理速记：**无向连通图能定向为强连通有向图，当且仅当图中没有任何桥！**（Robbins 定理）", tone="sky", size=18.0)
    M.save_slide(s, 34, "contest_tips")


def _s32_graph_map() -> None:
    s = M.make_slide(35, "10 · 阶段回顾", "连通性知识树（第 51–54 讲串联）")
    cards = [
        ("51", "可撤销 DSU + 分治", "sky", "动态加删边、离线时间轴维护二分图与连通块。"),
        ("52", "Boruvka + 重构树", "mint", "隐式完全图 MST 与路径瓶颈权值子树查询。"),
        ("53", "Tarjan SCC 缩点", "violet", "有向图强连通环缩成 DAG，开启拓扑 DP。"),
        ("54", "割点/双连通/2-SAT", "amber", "无向图防断连 + 布尔二选一逻辑蕴含图。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s32-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s32-call", 64, 594, 1152, 58, "4 讲连续攻坚，你已经拥有了**省选 / ICPC 金牌级图论连通性全套装备**！", tone="sky", size=18.5)
    M.save_slide(s, 35, "graph_map")


def _s33_self_test() -> None:
    s = M.make_slide(36, "10 · 随堂快问", "3 道灵魂快问检验是否真懂")
    cards = [
        ("1", "边双缩点后是什么图？", "sky", "一定是**一棵树（或森林）**，每条树边恰好对应原图中的一条桥！删任意一条树边都会断连。"),
        ("2", "2-SAT 为什么用 SCC？", "pink", "因为存在环时 `x` 与 `!x` 的相互可达关系需要强连通等价类判断，**SCC 是唯一线性正解**。"),
        ("3", "割点可在几个点双？", "mint", "任意多个！只要删掉 `u` 能分成多个连通块，它就同时连接了对应数量的多个点双分量。"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s33-c{i}", bounds=Rect(x, 224, cw, 250)) as g:
            by = M.card_with_badge(g, x, 224, cw, 250, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 20, cw - 44, body, size=18.0, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s33-call", 64, 594, 1152, 58, "三题全秒答 → 立刻动手刷 P3388 / P8436 / P4782 三模板！", tone="mint", size=18.0)
    M.save_slide(s, 36, "self_test")


def _s34_icpc_model() -> None:
    s = M.make_slide(37, "10 · 实战建模", "怎么一眼看出「这是一道 2-SAT 题」？")
    items = [
        ("1", "二选一信号", "sky", "每件物品/每人/每条边只有 2 种状态（开/关、红/蓝、正/反、横/竖）。"),
        ("2", "成对互斥信号", "pink", "限制形如「A 和 B 不能同时发生」「如果选 A 就必须选 B」。"),
        ("3", "最值二分信号", "mint", "问「最小间距最大是多少？」→ 二分答案 `mid`，距离 `< mid` 的点对连互斥边！"),
        ("4", "输出任意解", "amber", "题目要求 `YES/NO` 并输出**任意一组合法方案**（若是求最优解则多为 DP/网络流）。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s34-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=17.8, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s34-call", 64, 594, 1152, 58, "牢记：**「二选一 + 成对限制 + 输出任意解」= 2-SAT 三连特征！**", tone="violet", size=18.0)
    M.save_slide(s, 37, "icpc_model")


def _s35_edge_add_proof() -> None:
    s = M.make_slide(38, "10 · 经典结论", "至少加几条边把连通图变成边双？（缩点树叶子公式）")
    with s.group("s35-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "图", "配对叶子，一条新边消除 2 个叶子！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "r": (344, 260, "R", "sky"),
            "1": (196, 368, "1", "mint"),
            "2": (344, 368, "2", "mint"),
            "3": (492, 368, "3", "mint"),
        }
        edges = [
            ("r", "1", C.TEXT_MUTED, 2.8, None, False),
            ("r", "2", C.TEXT_MUTED, 2.8, None, False),
            ("r", "3", C.TEXT_MUTED, 2.8, None, False),
            ("1", "3", C.TONES["mint"]["strong"], 3.6, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=17.0)
        C.add_rich_text_in(g, 88, 404, 512, "3 个叶子至少需要 **2 条新边**才能全部并入环中！", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.2)
        C.add_card_in(g, 114, 434, 460, 102, tone="mint", radius=12)

    with s.group("s35-r", bounds=Rect(648, 166, 568, 384)) as g:
        by = M.card_with_badge(g, 648, 166, 568, 384, "证", "POJ 3177 经典结论与特判", tone="amber", accent_top=C.TONES["amber"]["strong"])
        C.add_bullets_in(g, 672, by + 12, 520, [
            "**下界**：每个叶子至少需要连出 1 条新边，否则原父边仍是桥，故至少 `ceil(L / 2)` 条。",
            "**构造**：按 DFS 序给叶子编号 `1..L`，把第 `i` 个与第 `i + L/2` 个配对相连。",
            "**特判**：若 `L == 1`（整图本身已是一个边双），答案是 **`0`**（不是 `1`）！",
        ], size=16.8, bullet_color=C.TONES["amber"]["strong"], space_after=16)

    C.add_formula(
        s, "s35-leaf-f",
        r"\mathrm{ans} = \begin{cases} 0 & (L = 1) \\ \lceil L / 2 \rceil & (L \ge 2) \end{cases}",
        134, 436, 420, 98, size=18.0, color=C.TONES["mint"]["text"], align="center",
        preview_text="ans = 0 (L=1) else ceil(L/2)",
    )
    C.add_callout(s, "s35-call", 64, 594, 1152, 58, "牢记：**先特判 `L == 1`（已是边双则无需加边）**，再输出 `(L + 1) / 2`！", tone="amber", size=18.0)
    M.save_slide(s, 38, "edge_add_proof")


def _s36_multi_test_reset() -> None:
    s = M.make_slide(39, "10 · 工程避坑", "多测清空清单：Tarjan 全家桶最怕脏残留！")
    with s.group("s36-t", bounds=Rect(64, 160, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 344,
            headers=["数组 / 变量", "必须重置为什么", "忘记清空的后果"],
            rows=[
                ["head[1..n], tot", "head[i] = 0; tot = 1;", "tot=0 导致 e^1 全部错位，桥全判错"],
                ["dfn[1..n], low[1..n], clk", "全部归 0；clk = 0;", "上组 dfn 残留导致节点被跳过"],
                ["isCut[1..n], isBridge[2..tot]", "全部置 false", "上组割点/桥污染本组输出"],
                ["stk, top, inStk, scc, sccCnt", "top = sccCnt = 0; 清零", "2-SAT 误判 scc[i]==scc[i+n]"],
            ],
            col_widths=[340, 340, 472],
            header_size=18.0, cell_size=16.2,
            aligns=["center"] * 3,
            row_tones=["pink", "sky", "mint", "violet"],
        )
    C.add_callout(s, "s36-call", 64, 536, 1152, 62, "多测题严禁 `memset(head, 0, sizeof(head))`，必须按 **`1..n` 逐项清空** 防止 TLE！", tone="pink", size=18.0)
    M.save_slide(s, 39, "multi_test_reset")


def _s37_summary_p1() -> None:
    s = M.make_slide(40, "11 · 本讲总结", "第 54 讲核心收获四句话")
    items = [
        ("01", "割点双条件", "sky", "非根 `low[v] >= dfn[u]`，根节点需 `>= 2` 儿子；非树边永远用 `dfn[v]`。"),
        ("02", "边双防重边", "mint", "链式前向星 `tot = 1` 成对编号，跳过 `e == (inEdge ^ 1)`。"),
        ("03", "点双与圆方树", "violet", "割点属于多个点双，建方点连圆点把仙人掌/一般图树化。"),
        ("04", "2-SAT 蕴含图", "amber", "二选一拆点连对称蕴含边，`scc[i]==scc[i+n]` 无解，选 `scc` 小的取值。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s37-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s37-call", 64, 594, 1152, 58, "准备好了吗？下一讲迎接 **树上数据结构终极利器——重链剖分与 DSU on Tree**！", tone="sky", size=18.5)
    M.save_slide(s, 40, "summary")


def _s38_debug_tips() -> None:
    s = M.make_slide(41, "11 · 调试心法", "2-SAT 与双连通：30 秒定位 Bug 秘籍")
    cards = [
        ("1", "打印 dfn / low 表", "sky", "造一个 5-6 点小图，直接打印每个点的 `dfn[u], low[u]` 手算核对，10 秒锁定错哪条边。"),
        ("2", "重边 + 自环专测", "mint", "求桥/边双提交前固定测 `1-2, 1-2, 2-3`（重边）和 `1-1`（自环）两组极端用例。"),
        ("3", "2-SAT 代回自检", "violet", "把输出的 `ans[1..n]` 代回原输入每条 `(x, a, y, b)` 断言检查，立刻找出建边写反！"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s38-c{i}", bounds=Rect(x, 224, cw, 250)) as g:
            by = M.card_with_badge(g, x, 224, cw, 250, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 20, cw - 44, body, size=18.0, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s38-call", 64, 594, 1152, 58, "图论题不用瞪眼查代码——**打表 + 极端小图 + 解代回校验**，稳稳一遍 AC！", tone="mint", size=18.0)
    M.save_slide(s, 41, "debug_tips")


def _s39_checklist() -> None:
    s = M.make_slide(42, "11 · 提交自检", "代码提交前 4 项必查清单")
    cards = [
        ("√", "非树边 dfn[v]", "sky", "割点/求桥/点双的非树边写的是 `dfn[v]` 而非 `low[v]` 吗？"),
        ("√", "tot=1 异或 1", "mint", "边双/求桥是否双向标桥且跳过 `e == (inEdge ^ 1)`？"),
        ("√", "数组开 2 倍", "violet", "2-SAT 所有数组与外层 `for` 循环是否全部跑到 `2*n`？"),
        ("√", "多连通块遍历", "amber", "主函数是否对所有 `1..n` 未访问点都启动了 `tarjan`？"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s39-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s39-call", 64, 594, 1152, 58, "4 项全绿即可自信提交，享受一遍 AC 的快感！", tone="sky", size=18.5)
    M.save_slide(s, 42, "checklist")


def _s40_homework() -> None:
    s = M.make_slide(43, "12 · 课后巩固", "推荐刷题清单")
    with s.group("s40-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["题号 / 名称", "难度", "考察重点", "通关提示"],
            rows=[
                ["洛谷 P3388《【模板】割点》", "提高+", "Tarjan 割点双条件", "布尔数组防重复计"],
                ["洛谷 P8436《【模板】边双》", "提高+", "tot=1 + inEdge^1", "忽略自环防重边"],
                ["洛谷 P4782《【模板】2-SAT》", "提高+", "拆点 2n + 蕴含图", "选 scc 更小的状态"],
                ["洛谷 P4630《铁人两项》", "省选", "圆方树入门必做", "方点点权设点双大小"],
            ],
            col_widths=[360, 150, 322, 320],
            header_size=18.0, cell_size=16.8,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s40-call", 64, 536, 1152, 64, "前三题模板一遍默写 AC 后，再攻克 **P4630 圆方树**，成就感爆棚！", tone="mint", size=18.5)
    M.save_slide(s, 43, "homework")


def _s41_compare_53_54() -> None:
    s = M.make_slide(44, "12 · 串联对比", "第 53 讲（有向） vs 第 54 讲（无向 / 逻辑）")
    with s.group("s41-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["维度", "第 53 讲：有向图 SCC", "第 54 讲：割点/边双/2-SAT"],
            rows=[
                ["缩点后结构", "DAG（有向无环图）", "边双 → 树；点双 → 圆方树"],
                ["后续算法", "拓扑序 DP / 零出度汇点", "LCA / 树上差分 / Robbins 定向"],
                ["核心陷阱", "横叉边必须判 inStk[v]", "重边 ^1、根 child>=2、2-SAT 2n"],
                ["代表母题", "P3387 / P2341", "P3388 / P8436 / P4782"],
            ],
            col_widths=[240, 440, 472],
            header_size=18.0, cell_size=16.8,
            aligns=["center"] * 3,
            row_tones=["violet", "sky", "pink", "mint"],
        )
    C.add_callout(s, "s41-call", 64, 536, 1152, 64, "把第 53 讲和第 54 讲合起来，Tarjan 家族你就彻底毕业了！", tone="sky", size=18.5)
    M.save_slide(s, 44, "compare_53_54")


def _s42_next_lec() -> None:
    s = M.make_slide(45, "12 · 下一讲预告", "下一讲（第 55 讲）：树链剖分与 DSU on Tree")
    with s.group("s42-l", bounds=Rect(64, 186, 680, 344)) as g:
        C.add_card_in(g, 64, 186, 680, 344, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 218, 624, "把整棵树拍平成数组，路径与子树双修双查！", size=21.5, bold=True, color=C.PRIMARY_DARK, leading=1.2)
        C.add_bullets_in(g, 92, 276, 624, [
            "**重链剖分（HLD）**：两次 DFS 建高速公路，路径最多跳 `O(log n)` 条重链！",
            "**洛谷 P3384**：树剖 + 线段树完整模板实现。",
            "**DSU on Tree（CF 600E）**：轻清重留，轻松 `O(n log n)` 统计子树众数！",
        ], size=17.8, bullet_color=C.PRIMARY, space_after=19)
    with s.group("s42-r", bounds=Rect(768, 186, 448, 344)) as g:
        C.add_card_in(g, 768, 186, 448, 344, tone="sky", radius=18)
        C.add_rich_text_in(g, 796, 214, 392, "前置热身提醒", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        M.pill_tag(g, 992, 286, 320, 44, "复习第 16 讲 · 线段树懒标记", tone="white", size=16.5)
        M.pill_tag(g, 992, 346, 320, 44, "复习第 19 讲 · 树与 LCA", tone="white", size=16.5)
        M.pill_tag(g, 992, 406, 320, 44, "复习第 44 讲 · DFS 序", tone="white", size=16.5)
        C.add_rich_text_in(g, 796, 466, 392, "本批最后压轴讲次，不见不散！", size=16.8, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
    C.add_callout(s, "s42-call", 64, 594, 1152, 58, "感谢学习第 54 讲！我们第 55 讲《树链剖分（HLD）与 DSU on Tree》见！", tone="sky", size=18.5)
    M.save_slide(s, 45, "next_lec")


def build_part3() -> None:
    _s29_pitfalls1()
    _s30_pitfalls2()
    _s31_contest_tips()
    _s32_graph_map()
    _s33_self_test()
    _s34_icpc_model()
    _s35_edge_add_proof()
    _s36_multi_test_reset()
    _s37_summary_p1()
    _s38_debug_tips()
    _s39_checklist()
    _s40_homework()
    _s41_compare_53_54()
    _s42_next_lec()
