"""Lecture 55 Part 4 (Slides 36-44): Decision Flowchart, Pitfalls, Contest Tips, Summary & Homework."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s36_decision_tree() -> None:
    s = M.make_slide(38, "07 · 方法选型", "树上统计与维护：一图看懂「什么时候用哪个神器？」")
    with s.group("s36-flow", bounds=Rect(64, 152, 1152, 180)) as g:
        C.add_card_in(g, 64, 152, 1152, 180, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_flow_node_in(g, 84, 210, 206, 66, "带修改吗？", subtitle="边改边查=在线", tone="sky", title_size=16.8, sub_size=14.5)
        # Branch YES (top)
        C.add_arrow_in(g, 294, 224, 386, 198, color=C.PRIMARY, width=2.4)
        C.add_rich_text_in(g, 312, 180, 58, "是", size=15.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_flow_node_in(g, 392, 166, 220, 60, "查路径 or 子树？", subtitle="在线动态维护", tone="amber", title_size=16.2, sub_size=14.2)
        C.add_arrow_in(g, 616, 194, 686, 194, color=C.TONES["sky"]["strong"], width=2.2)
        M.pill_tag(g, 808, 194, 238, 44, "要路径 → HLD 树剖", tone="sky", size=16.0)
        C.add_arrow_in(g, 931, 194, 968, 194, color=C.TONES["mint"]["strong"], width=2.2)
        M.pill_tag(g, 1082, 194, 220, 44, "纯子树 → DFS序", tone="mint", size=16.0)

        # Branch NO (bottom)
        C.add_arrow_in(g, 294, 260, 386, 286, color=C.TONES["violet"]["strong"], width=2.4)
        C.add_rich_text_in(g, 306, 284, 58, "否", size=15.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_flow_node_in(g, 392, 254, 220, 60, "离线统计什么？", subtitle="一次算完答案", tone="violet", title_size=16.2, sub_size=14.2)
        C.add_arrow_in(g, 616, 284, 686, 284, color=C.TONES["violet"]["strong"], width=2.2)
        M.pill_tag(g, 808, 284, 238, 44, "众数 → DSU on Tree", tone="violet", size=15.8)
        C.add_arrow_in(g, 931, 284, 968, 284, color=C.TONES["slate"]["strong"], width=2.2)
        M.pill_tag(g, 1082, 284, 220, 44, "批量加 → 树上差分", tone="slate", size=15.8)

    with s.group("s36-t", bounds=Rect(64, 348, 1152, 226)) as g:
        C.add_table_in(
            g, 64, 348, 1152, 226,
            headers=["神器", "在线/离线", "支持操作", "时间复杂度", "代码量与首选场景"],
            rows=[
                ["树上差分 (第 44 讲)", "离线", "静态批量路径/子树加", "O(n + m)", "极短 · 只在最后查 1 次"],
                ["DFS 序 + BIT/线段树", "在线", "单点/子树修查", "O(log n)", "短 · 不含路径操作"],
                ["重链剖分 HLD (本讲)", "在线", "路径 + 子树双修双查", "O(log^{2} n)", "中 · 通用主力王者"],
                ["DSU on Tree (本讲)", "离线", "无修改子树信息统计", "O(n log n)", "极短 · 众数/颜色种类"],
                ["点分治 (第 58 讲)", "离线", "无修改路径距离统计", "O(n log n)", "较长 · 路径长等于 k"],
            ],
            col_widths=[250, 120, 270, 172, 340],
            header_size=16.8, cell_size=16.2,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["slate", "mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s36-call", 64, 594, 1152, 58, "选型口诀：**纯子树找 DFS 序；要路径找 HLD；离线众数找 DSU on Tree；静态批量找树上差分！**", tone="sky", size=18.0)
    M.save_slide(s, 38, "decision_tree")


def _s37_pitfalls1() -> None:
    s = M.make_slide(39, "08 · 高频易错坑", "避坑清单 (1/2)：重链剖分 HLD")
    with s.group("s37-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "1", "跳重链比了 dep[x] 而非 dep[top[x]]",
            [
                ("触发原因", "少打 top[]", "slate"),
                ("错误写法", "`dep[x] < dep[y]`", "pink"),
                ("正确写法", "`dep[top[x]] < dep[top[y]]`", "mint"),
                ("自检口诀", "跳链看链头深度", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "2", "build 时错用原数组 w[l] 而非 wt[l]",
            [
                ("触发原因", "没映射新点权", "slate"),
                ("错误写法", "`t[u] = {l, r, w[l], 0};`", "pink"),
                ("正确写法", "`t[u] = {l, r, wt[l], 0};`", "mint"),
                ("自检口诀", "线段树只认 dfn 序号", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "3", "dfs2 先递归了轻儿子再递归重儿子",
            [
                ("触发原因", "直接 for 循环全遍历", "slate"),
                ("错误写法", "没优先 dfs2(son[u])", "pink"),
                ("正确写法", "`dfs2(son[u], tp);` 优先", "mint"),
                ("自检口诀", "重链连续全靠先重后轻", "amber"),
            ],
        )
    C.add_callout(s, "s37-call", 64, 596, 1152, 54, "写完 HLD 必查这 3 处：**`dep[top]`、`wt[l]`、`先重儿子`**，保你 10 分钟零 bug AC！", tone="pink", size=18.0)
    M.save_slide(s, 39, "pitfalls1")


def _s38_pitfalls2() -> None:
    s = M.make_slide(40, "08 · 高频易错坑", "避坑清单 (2/2)：DSU on Tree 细节")
    with s.group("s38-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "4", "清空时忘记把 skip 置 0（漏清重儿子）",
            [
                ("触发原因", "复制 add 行忘改参数", "slate"),
                ("错误写法", "`add(u, p, -1, son[u]);`", "pink"),
                ("正确写法", "`add(u, p, -1, 0);`", "mint"),
                ("自检口诀", "加跳过重，清必全清", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "5", "清零 cnt 后忘了重置 mx = sum = 0",
            [
                ("触发原因", "只清空了计数桶", "slate"),
                ("错误写法", "保留了旧 mx 与 sum", "pink"),
                ("正确写法", "`mx = 0; sum = 0;`", "mint"),
                ("自检口诀", "状态变量全部归零", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "6", "CF 600E 答案数组用了 int 溢出",
            [
                ("触发原因", "没算颜色编号之和", "slate"),
                ("错误写法", "`int sum, ans[Maxn];`", "pink"),
                ("正确写法", "`ll sum, ans[Maxn];`", "mint"),
                ("自检口诀", "颜色和可达 5×10^{9}", "amber"),
            ],
        )
    C.add_callout(s, "s38-call", 64, 596, 1152, 54, "写完 DSU on Tree 必测一组**「全不同颜色」树**（检查众数并列求和是否溢出 `int`）！", tone="amber", size=18.0)
    M.save_slide(s, 40, "pitfalls2")


def _s39_contest_tips() -> None:
    s = M.make_slide(41, "09 · 三赛制实战", "OI / ICPC / CF 差异化实战要点")
    cols = [
        ("OI / 省选", "sky", [
            "HLD 是**提高/省选绝对基本功**，后续动态 DP（第 81 讲）直接建在重链剖分之上！",
            "遇到树上颜色/染色段维护，首选 HLD + 线段树（P2486《染色》）。",
            "边权题牢记下放给儿子点，收尾 `dfn[x] + 1`。",
        ]),
        ("ICPC 区域赛", "mint", [
            "团队中至少有 1 位队友能 **10 分钟盲打零 bug 的 HLD 模板**。",
            "DSU on Tree 代码极短，非常适合赛场上快速稳切中等树题。",
            "内存吃紧时，直接用 5 行 HLD 求 LCA 替代倍增表。",
        ]),
        ("CF / AtCoder", "violet", [
            "CF 600E / 570D / 208E / 741D 都是 DSU on Tree 经典刷题系列。",
            "遇到不带修改的子树属性查询，**先问：能不能保留重儿子？**",
            "众数/异或和/深度统计都可套用 `add + query + clear`。",
        ]),
    ]
    cw, gap = 368.0, 24.0
    for i, (ttl, tn, items) in enumerate(cols):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s39-c{i}", bounds=Rect(x, 180, cw, 356)) as g:
            by = M.card_with_badge(g, x, 180, cw, 356, str(i + 1), ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 22, by + 14, cw - 44, items, size=16.8, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s39-call", 64, 594, 1152, 58, "牢记：**HLD 管在线路径修改，DSU on Tree 管离线子树统计**——双星闪耀树上题！", tone="sky", size=18.0)
    M.save_slide(s, 41, "contest_tips")


def _s40_milestone() -> None:
    s = M.make_slide(42, "10 · 阶段里程碑", "Stage 5 前 5 讲（第 51–55 讲）通关地图！")
    items = [
        ("51", "可撤销 DSU + 分治", "sky", "动态加删边离线转时间轴区间"),
        ("52", "Boruvka + 重构树", "mint", "隐式完全图 MST 与瓶颈可达子树"),
        ("53", "Tarjan SCC 缩点", "violet", "有向图缩点 DAG + 逆拓扑 DP"),
        ("54", "割点/双连通/2-SAT", "amber", "无向图桥/割点/圆方树 + 逻辑蕴含图"),
        ("55", "HLD + DSU on Tree", "pink", "重链双修双查 + 树上启发式合并"),
    ]
    cw, gap = 204.0, 33.0
    for i, (num, ttl, tn, desc) in enumerate(items):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s40-c{i}", bounds=Rect(x, 180, cw, 360)) as g:
            C.add_card_in(g, x, 180, cw, 360, tone=tn, radius=16)
            M.pill_tag(g, x + cw / 2.0, 232, 92, 38, f"第 {num} 讲", tone="white", size=16.0)
            C.add_rich_text_in(g, x + 14, 286, cw - 28, ttl, size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.28)
            C.add_rich_text_in(g, x + 14, 392, cw - 28, desc, size=15.4, color=C.TEXT, align="center", leading=1.34)
        if i < 4:
            with s.group(f"s40-arr{i}", bounds=Rect(x + cw, 344, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 360, x + cw + gap - 4, 360, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s40-call", 64, 586, 1152, 60, "累计已建成 **60 讲**课程！你已经正式迈入 **省选省队 / ICPC 区域赛金奖** 战斗序列！", tone="mint", size=18.5)
    M.save_slide(s, 42, "milestone")


def _s41_summary() -> None:
    s = M.make_slide(43, "11 · 本讲总结", "第 55 讲核心收获四句话")
    items = [
        ("01", "先重后轻 dfs2", "sky", "重儿子继承链头并优先递归，保证重链和子树在 `dfn` 序上双双连续。"),
        ("02", "轻边最多 log n", "mint", "跨轻边向上走子树规模至少翻倍，任意路径最多切换 `O(log n)` 条重链。"),
        ("03", "跳链看链头深度", "amber", "循环比较 `dep[top[x]] < dep[top[y]]`；收尾 `x == y` 时边权版需 `dfn[x] + 1`。"),
        ("04", "保留重儿子黑板", "violet", "DSU on Tree 轻清重留，每个点最多被扫 `O(log n)` 次，极简 `O(n log n)`。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s41-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 10, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s41-call", 64, 594, 1152, 58, "把这两套模板敲熟，树上题从此成为你的 **稳拿分提款机**！", tone="sky", size=18.5)
    M.save_slide(s, 43, "summary")


def _s42_homework() -> None:
    s = M.make_slide(44, "12 · 课后巩固", "推荐刷题清单")
    with s.group("s42-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["题号 / 名称", "难度", "考察重点", "通关提示"],
            rows=[
                ["洛谷 P3384《【模板】重链剖分》", "提高+", "路径/子树加与求和", "注意根 r 和 wt[]"],
                ["CF 600E《Lomsat gelral》", "CF 2300", "DSU on Tree 模板", "sum 必开 long long"],
                ["洛谷 P2486《染色》", "省选-", "HLD + 不可交换合并", "维护区间左右端点色"],
                ["CF 570D《Tree Requests》", "CF 2200", "DSU on Tree + 位压缩", "统计奇数频次 <= 1"],
            ],
            col_widths=[360, 150, 322, 320],
            header_size=18.0, cell_size=16.8,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s42-call", 64, 536, 1152, 64, "刷完这 4 题后，**树上题库 80% 的中等难题**都能被你轻松碾压！", tone="mint", size=18.5)
    M.save_slide(s, 44, "homework")


def _s43_checklist() -> None:
    s = M.make_slide(45, "12 · 复盘清单", "本讲代码提交前 4 项自检")
    cards = [
        ("√", "HLD 链头对比", "sky", "跳链判断写的是 `dep[top[x]]` 还是误写成了 `dep[x]`？"),
        ("√", "映射数组 build", "mint", "线段树初始化用的是 `wt[l]` 还是误用原数组 `w[l]`？"),
        ("√", "DSU 清空 skip", "violet", "递归结束 `!keep` 时调用的是 `add(u, p, -1, 0)` 吗？"),
        ("√", "溢出与取模", "amber", "P3384 是否全程 `% MOD`？CF 600E `sum` 是否为 `ll`？"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s43-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s43-call", 64, 594, 1152, 58, "4 项全绿即可自信提交，享受一遍 AC 的快感！", tone="sky", size=18.5)
    M.save_slide(s, 45, "checklist")


def _s44_next_lec() -> None:
    s = M.make_slide(46, "12 · 下一讲预告", "下一讲（第 56 讲）：分块、根号分治与莫队")
    with s.group("s44-l", bounds=Rect(64, 186, 680, 344)) as g:
        C.add_card_in(g, 64, 186, 680, 344, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 218, 624, "既不硬刚 O(n)，也不死磕 O(log n)——优雅的根号哲学！", size=21.5, bold=True, color=C.PRIMARY_DARK, leading=1.2)
        C.add_bullets_in(g, 92, 276, 624, [
            "**优雅暴力分块**：`B = sqrt(n)`，整块打标 + 散块暴力。",
            "**根号分治**：高频/大度数预处理，低频暴力实时算。",
            "**莫队全家桶**：普通莫队奇偶排序提速 40%，还有回滚与带修莫队！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=20)
    with s.group("s44-r", bounds=Rect(768, 186, 448, 344)) as g:
        C.add_card_in(g, 768, 186, 448, 344, tone="sky", radius=18)
        C.add_rich_text_in(g, 796, 222, 392, "前置热身提醒", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        M.pill_tag(g, 992, 304, 320, 48, "复习第 10 讲 · 双指针滑动窗口", tone="white", size=17.0)
        M.pill_tag(g, 992, 374, 320, 48, "复习第 37 讲 · 离线排序思维", tone="white", size=17.0)
        C.add_rich_text_in(g, 796, 464, 392, "下一批 Stage 5 精彩继续！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
    C.add_callout(s, "s44-call", 64, 594, 1152, 58, "感谢学习第 51–55 讲！我们下一讲《分块思想、根号分治与莫队算法》见！", tone="sky", size=18.5)
    M.save_slide(s, 46, "next_lec")


def build_part4() -> None:
    _s36_decision_tree()
    _s37_pitfalls1()
    _s38_pitfalls2()
    _s39_contest_tips()
    _s40_milestone()
    _s41_summary()
    _s42_homework()
    _s43_checklist()
    _s44_next_lec()
