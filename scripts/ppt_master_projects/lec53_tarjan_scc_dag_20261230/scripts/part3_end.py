"""Lecture 53 Part 3 (Slides 29-40): Contest Tips, Self-Test, Summary, Homework, Checklist & Next Lecture."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s29_contest_tips() -> None:
    s = M.make_slide(29, "09 · 三赛制实战", "OI / ICPC / CF 差异化实战要点")
    cols = [
        ("OI / 省选", "sky", [
            "Tarjan SCC 是提高组绝对必考板子，常与 **DAG DP / 2-SAT** 组合出场。",
            "遇到“可重复走但点权只计 1 次”，第一时间想到缩点。",
            "多测题务必按 `1..n` 逐项清空，别用 `memset`。",
        ]),
        ("ICPC 区域赛", "mint", [
            "团队至少 1 人能 **5 分钟零 bug 盲打** Tarjan + 缩点。",
            "遇“有向图所有点可达谁”，直接缩点找零出度汇点。",
            "稠密图可达性直接上 `Kosaraju + bitset`。",
        ]),
        ("CF / AtCoder", "violet", [
            "CF 1000E / 1900E / 1986F 都是连通分量好题。",
            "记住：`max(in0, out0)`（特判 `sccCnt == 1`）是加边构造神公式。",
            "输出路径方案数时别忘了对 DAG 重边去重。",
        ]),
    ]
    cw, gap = 368.0, 24.0
    for i, (ttl, tn, items) in enumerate(cols):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s29-c{i}", bounds=Rect(x, 180, cw, 356)) as g:
            by = M.card_with_badge(g, x, 180, cw, 356, str(i + 1), ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 22, by + 14, cw - 44, items, size=16.8, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s29-call", 64, 594, 1152, 58, "牢记：**Tarjan 缩点 = 有向图去环钥匙**，打开 DAG DP 与 2-SAT 两大宝库！", tone="sky", size=18.0)
    M.save_slide(s, 29, "contest_tips")


def _s30_self_test() -> None:
    s = M.make_slide(30, "10 · 随堂快问", "3 道灵魂快问检验是否真懂")
    cards = [
        ("1", "缩点后还会有环吗？", "sky", "绝对不会！如果缩点后还有环，说明环上几个 SCC 互可达，违反**极大性**，它们本该是同一个 SCC。"),
        ("2", "Tarjan 编号啥顺序？", "mint", "**逆拓扑序**！最先弹出的是没有出路的终点 SCC（得编号 1），因此 DAG DP 要倒序 `sccCnt → 1`。"),
        ("3", "为什么必须判 inStk？", "pink", "因为横叉边可能指向**已经出栈**的另一个 SCC，若不判 `inStk[v]` 会把两个无关 SCC 误粘在一起。"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s30-c{i}", bounds=Rect(x, 224, cw, 250)) as g:
            by = M.card_with_badge(g, x, 224, cw, 250, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 20, cw - 44, body, size=18.0, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s30-call", 64, 594, 1152, 58, "三题全秒答 → 立刻动手刷 P3387《缩点》与 P2341《受欢迎的牛》！", tone="mint", size=18.0)
    M.save_slide(s, 30, "self_test")


def _s31_scc_pipeline() -> None:
    s = M.make_slide(31, "10 · 盲打总图", "Tarjan SCC 缩点 DP 四步流水线")
    stages = [
        ("1", "tarjan(u)", "sky", ["`dfn=low=++clk`", "入栈标 `inStk=true`", "树边回溯取 `low[v]`", "非树边判 `inStk[v]`"]),
        ("2", "弹栈成块", "mint", ["判 `dfn[u]==low[u]`", "`sccCnt++`", "弹到 `x==u` 止", "累加 `val`/`siz`"]),
        ("3", "建新 DAG", "violet", ["扫原图所有边 `(u,v)`", "判 `scc[u]!=scc[v]`", "方案数需去重重边", "或统计 `outDeg[]`"]),
        ("4", "倒序 DP", "amber", ["`u = sccCnt → 1`", "先初始化 `val[u]`", "刷表更新后继 `v`", "扫全图取 `max`"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s31-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.5)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.2, bullet_color=C.TONES[tn]["strong"], space_after=15)
        if i < 3:
            with s.group(f"s31-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("铁律 1", "横叉边必须判 inStk[v]", "pink"),
        ("铁律 2", "非树边统一用 dfn[v] 更新", "sky"),
        ("铁律 3", "Tarjan 编号为逆拓扑序", "violet"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s31-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s31-call", 64, 594, 1152, 58, "先背这 4 步职责，考场 5 分钟零 bug 盲打 P3387 毫不费力！", tone="sky", size=18.0)
    M.save_slide(s, 31, "scc_pipeline")


def _s32_template_diff() -> None:
    s = M.make_slide(32, "10 · 模板对照", "两道母题代码核心差异一览")
    with s.group("s32-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["维度", "P3387《缩点》", "P2341《受欢迎的牛》"],
            rows=[
                ["弹栈统计量", "val[sccCnt] += a[x];（点权和）", "siz[sccCnt]++;（节点个数）"],
                ["是否建新 DAG", "是，dag[scc[u]].push_back(scc[v])", "否，只需 outDeg[scc[u]]++"],
                ["核心答案逻辑", "倒序 sccCnt→1 做最长路 DP", "唯一 outDeg==0 则 siz[i] else 0"],
                ["代码总行数", "74 行（含完整 DP）", "65 行（极简清爽）"],
            ],
            col_widths=[240, 456, 456],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 3,
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s32-call", 64, 536, 1152, 62, "两套代码已永久保存于 `lec53/code/`，全部通过 `g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`！", tone="sky", size=18.0)
    M.save_slide(s, 32, "template_diff")


def _s33_debug_tips() -> None:
    s = M.make_slide(33, "10 · 调试心法", "Tarjan SCC 30 秒定位 Bug 秘籍")
    cards = [
        ("1", "打印每个 SCC 成员", "sky", "跑完 Tarjan 立刻打印 `sccCnt` 和每个 `scc[i]`，肉眼检查有没有把不该合的点合在一起！"),
        ("2", "手测横叉边小图", "pink", "固定测 `1→2, 1→3, 3→2` 三点图：正确结果必是 3 个独立 SCC（抓 `inStk` bug 神器）。"),
        ("3", "单环 + 多汇点特判", "mint", "测一个纯环图（`sccCnt=1`）和两个零出度汇点图，确保边界特判 100% 稳固。"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s33-c{i}", bounds=Rect(x, 224, cw, 250)) as g:
            by = M.card_with_badge(g, x, 224, cw, 250, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 20, cw - 44, body, size=18.0, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s33-call", 64, 594, 1152, 58, "学会用 **`1→2, 1→3, 3→2` 三点图** 自测，从此告别横叉边 WA！", tone="mint", size=18.0)
    M.save_slide(s, 33, "debug_tips")


def _s34_dp_variants() -> None:
    s = M.make_slide(34, "10 · 拓展思路", "缩点后的 DAG 还能跑哪些 DP？")
    items = [
        ("1", "最长路径 + 方案数", "sky", "维护 `dp[u]` 与 `cnt[u]`，记得提前对 `dag[]` 的重边去重！"),
        ("2", "点权和 / 边权和", "mint", "如果环内部有**正边权**，SCC 内部边权也要全部累加进 `val[sccCnt]`。"),
        ("3", "必经点 / 可达点数", "violet", "反图 + `bitset<Maxn>` 沿拓扑序 `or` 传递，轻松解决可达点统计。"),
        ("4", "带一次逆行机会", "amber", "结合第 33 讲分层图：开 2 层图缩点，或正反各跑一次最长路枚举逆行边！"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s34-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=17.6, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s34-call", 64, 594, 1152, 58, "牢记：缩点 + **分层图 / bitset** = 省选图论综合题最爱套路！", tone="violet", size=18.0)
    M.save_slide(s, 34, "dp_variants")


def _s35_edge_in_scc() -> None:
    s = M.make_slide(35, "10 · 常见陷阱", "有向边权题：SCC 内部边权别忘了加进去！")
    with s.group("s35-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "坑", "点权题 vs 边权题累加差异", tone="amber", accent_top=C.TONES["amber"]["strong"])
        C.add_bullets_in(g, 88, by + 16, 512, [
            "**点权题（P3387）**：弹栈时把点权 `a[x]` 累加进 `val[sccCnt]`。",
            "**边权题（如 P3119 / P2656 采蘑菇）**：每条边 `(u, v, w)` 满足 **`scc[u] == scc[v]`** 时，说明它在环内部，要把边权收益累加进 `val[scc[u]]`！",
            "只有 `scc[u] != scc[v]` 的边才加入 `dag[]`！",
        ], size=16.8, bullet_color=C.TONES["amber"]["strong"], space_after=16)
    with s.group("s35-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "码", "两行代码区分环内/环间边", tone="sky", accent_top=C.PRIMARY)
        C.add_code_box_in(
            g, 676, by + 14, 516,
            [
                "if (scc[u] == scc[v])",
                "    val[scc[u]] += gain(w);",
                "else",
                "    dag[scc[u]].push_back({scc[v], w});",
            ],
            title="scc_edge.cpp", hl_lines=[2, 4],
            size_px=16.5, line_h_px=29.0, head_h=34, pad_y=12, show_ln=False,
        )
        C.add_rich_text_in(g, 676, 464, 516, "记住：**环内边收割成超级点权，环间边保留为 DAG 有向边！**", size=15.6, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
    C.add_callout(s, "s35-call", 64, 594, 1152, 58, "采蘑菇 P2656 就是用这 4 行代码，搭配反复采摘衰减公式直接秒杀！", tone="amber", size=18.0)
    M.save_slide(s, 35, "edge_in_scc")


def _s36_summary() -> None:
    s = M.make_slide(36, "11 · 本讲总结", "第 53 讲核心收获四句话")
    items = [
        ("01", "强连通缩成点", "sky", "极大互达子图合并为一个超级点，有向图立刻变成无环 DAG。"),
        ("02", "inStk 保平安", "pink", "有向图 Tarjan 的横叉边必须判 `else if (inStk[v])`，出栈立刻置 `false`。"),
        ("03", "天然逆拓扑序", "violet", "最先弹出的终点得最小号 `1`，因此 DAG DP 直接倒序 `sccCnt → 1`。"),
        ("04", "汇点与加边公式", "mint", "P2341 数唯一零出度汇点；变强连通最少加 `max(in0, out0)`（特判 1）。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s36-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s36-call", 64, 594, 1152, 58, "把这 4 句话记牢，下一讲（第 54 讲）无向图割点、边双与 2-SAT 一通百通！", tone="sky", size=18.5)
    M.save_slide(s, 36, "summary")


def _s37_checklist() -> None:
    s = M.make_slide(37, "11 · 提交自检", "SCC 缩点代码提交前 4 项自检")
    cards = [
        ("√", "判 inStk[v]", "pink", "非树边分支是否严格写了 `else if (inStk[v])`？"),
        ("√", "全图循环", "sky", "主函数是否用 `for (i=1..n) if (!dfn[i]) tarjan(i);`？"),
        ("√", "消除自环", "violet", "建 DAG 或算 `outDeg` 时是否判了 `scc[u] != scc[v]`？"),
        ("√", "逆序 DP", "mint", "DP 循环方向是 `for (u = sccCnt; u >= 1; u--)` 吗？"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s37-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s37-call", 64, 594, 1152, 58, "4 项全绿即可自信提交，享受一遍 AC 的快感！", tone="sky", size=18.5)
    M.save_slide(s, 37, "checklist")


def _s38_homework() -> None:
    s = M.make_slide(38, "12 · 课后巩固", "推荐刷题清单")
    with s.group("s38-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["题号 / 名称", "难度", "考察重点", "通关提示"],
            rows=[
                ["洛谷 P3387《【模板】缩点》", "普及+/提高", "Tarjan SCC + DAG 最长路", "逆编号 DP 初始化 val"],
                ["洛谷 P2341《受欢迎的牛》", "提高", "零出度汇点计数", "outDeg==0 仅允许 1 个"],
                ["洛谷 P2746《校园网》", "提高", "min(in0) 与 max(in0,out0)", "特判 sccCnt == 1 → 0"],
                ["洛谷 P2656《采蘑菇》", "提高+", "环内边权收益累加", "边权题把同环边加进 val"],
            ],
            col_widths=[340, 170, 322, 320],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s38-call", 64, 536, 1152, 64, "刷完这 4 题后，**有向图强连通缩点**从此变成你的绝对舒适区！", tone="mint", size=18.5)
    M.save_slide(s, 38, "homework")


def _s39_bridge_to_54() -> None:
    s = M.make_slide(39, "12 · 知识衔接", "从第 53 讲（有向 SCC）走向第 54 讲（无向双连通）")
    with s.group("s39-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["对比项", "本讲：有向图 SCC", "下一讲：割点/割边/双连通"],
            rows=[
                ["要防的坑", "横叉边必须判 inStk[v]", "非树边必写 dfn[v]、重边 ^1"],
                ["缩点产物", "有向无环图 (DAG)", "树 (边双) / 圆方树 (点双)"],
                ["典型应用", "DAG DP、唯一汇点、2-SAT", "删点/删边断连、Robbins 定向"],
            ],
            col_widths=[240, 456, 456],
            header_size=18.0, cell_size=16.8,
            aligns=["center"] * 3,
            row_tones=["sky", "mint", "violet"],
        )
    C.add_callout(s, "s39-call", 64, 536, 1152, 64, "同一个 `dfn / low` 灵魂，只需要改 3 行就能横扫整个 Tarjan 家族！", tone="violet", size=18.5)
    M.save_slide(s, 39, "bridge_to_54")


def _s40_next_lec() -> None:
    s = M.make_slide(40, "12 · 下一讲预告", "下一讲（第 54 讲）：割点、割边、双连通与 2-SAT")
    with s.group("s40-l", bounds=Rect(64, 186, 680, 344)) as g:
        C.add_card_in(g, 64, 186, 680, 344, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 218, 624, "从有向环走向无向枢纽，再解锁布尔二选一神技！", size=21.5, bold=True, color=C.PRIMARY_DARK, leading=1.2)
        C.add_bullets_in(g, 92, 276, 624, [
            "**P3388 割点 & P8436 边双**：双条件判定 + `tot=1` 防重边。",
            "**圆方树（Block-Cut Tree）**：把任意无向图彻底树化。",
            "**P4782 2-SAT**：拆点蕴含图，直接复用本讲 Tarjan SCC！",
        ], size=17.8, bullet_color=C.PRIMARY, space_after=19)
    with s.group("s40-r", bounds=Rect(768, 186, 448, 344)) as g:
        C.add_card_in(g, 768, 186, 448, 344, tone="sky", radius=18)
        C.add_rich_text_in(g, 796, 222, 392, "前置热身提醒", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        M.pill_tag(g, 992, 304, 320, 48, "复习本讲 · dfn/low/stk 模板", tone="white", size=17.0)
        M.pill_tag(g, 992, 374, 320, 48, "复习逆拓扑序 · scc[u] > scc[v]", tone="white", size=17.0)
        C.add_rich_text_in(g, 796, 464, 392, "Stage 5 精彩继续！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
    C.add_callout(s, "s40-call", 64, 594, 1152, 58, "感谢学习第 53 讲！我们第 54 讲《割点、割边、双连通分量与 2-SAT》见！", tone="sky", size=18.5)
    M.save_slide(s, 40, "next_lec")


def build_part3() -> None:
    _s29_contest_tips()
    _s30_self_test()
    _s31_scc_pipeline()
    _s32_template_diff()
    _s33_debug_tips()
    _s34_dp_variants()
    _s35_edge_in_scc()
    _s36_summary()
    _s37_checklist()
    _s38_homework()
    _s39_bridge_to_54()
    _s40_next_lec()
