"""Lecture 52 Part 2 (Slides 17-28): P4768 Code, Strict 2nd MST, Applications & Pitfalls."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s17_p4768_c2() -> None:
    M.add_code_slide(
        19, "05 · 母题二：P4768", "P4768 代码 (2/3)：dfs() 预处理倍增与子树 minDis", "p4768_c2",
        M.P4768_CODE, "p4768.cpp", 65, 77, [67, 69, 70, 75],
        "叶子与虚点初值",
        [
            "原图点（`u <= n`）初值为 **`dis[u]`**。",
            "虚点（`u > n`）初值为 **`INT_MAX`**，仅从子树向上取 `min`。",
            "倍增表 `up[u][j]` 维护第 `2^{j}` 级祖先。",
        ],
        "别忘根参数",
        "调用时从重构树总根 **`dfs(nodeCnt, 0)`** 启动，切勿错传 `dfs(1, 0)`！",
        "预处理 `O(n log n)` 搞定倍增表与所有子树的最小步行距离！",
        "mint",
    )


def _s18_p4768_c3() -> None:
    M.add_code_slide(
        20, "05 · 母题二：P4768", "P4768 代码 (3/3)：query() 倍增上跳 O(log n) 回答", "p4768_c3",
        M.P4768_CODE, "p4768.cpp", 78, 84, [80, 81, 82, 83],
        "极简 5 行查询",
        [
            "从高位 `j = 19 → 0` 尝试往上跳。",
            "条件：`up[v][j]` 存在 **且 `val[up[v][j]] > p`**。",
            "跳到最高合法祖先后直接返回 `minDis[v]`！",
        ],
        "自测结果",
        "样例 `4 3` 水位 `p=1` 时从点 `4` 出发返回 `200`，`g++-15 -Wall -Wextra -Werror` 零警告！",
        "严格 `>` 与 `>=` 一定要看清题意（本题高于水位才能通行，故 `>`）！",
        "violet",
    )


def _s19_mst_second() -> None:
    s = M.make_slide(21, "06 · MST 高级变形", "严格次小生成树（P4180）：加 1 条非树边换掉 1 条树边！")
    with s.group("s19-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "图", "非树边 (u,v,w) 插入后形成唯一环！", tone="amber", accent_top=C.TONES["amber"]["strong"])
        nodes = {
            "u": (196, 396, "u", "sky"),
            "L": (344, 266, "L", "violet"),
            "v": (492, 396, "v", "sky"),
        }
        edges = [
            ("u", "L", C.PRIMARY, 3.6, None, False),
            ("L", "v", C.PRIMARY, 3.6, None, False),
            ("u", "v", C.TONES["amber"]["strong"], 3.8, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.5)
        M.pill_tag(g, 344, 444, 168, 28, "非树边权值 = w", tone="amber", size=14.0)
        C.add_rich_text_in(g, 88, 488, 512, "必须删掉环上 **`u → L → v` 路径里的一条旧边**！\n要**严格更大**，若 `mx1 == w` 就改删次大边 **`mx2`**！", size=15.6, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.36)

    with s.group("s19-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "解", "倍增同步维护 mx1 与严格次大 mx2", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 676, by + 14, 516, [
            "设 MST 总权为 `mst`，路径 `(u, v)` 树边**最大值 `mx1`**、**严格次大值 `mx2`**。",
            "若 `w > mx1`：候选答案 = `mst - mx1 + w`。",
            "若 `w == mx1` 且 `mx2 != -1`：候选答案 = `mst - mx2 + w`！",
        ], size=16.6, bullet_color=C.PRIMARY, space_after=16)
        M.pill_tag(g, 934, 492, 464, 40, "提醒：严禁把 mx2 与 mx1 相等！必须是严格次大！", tone="pink", size=14.8)

    C.add_callout(s, "s19-call", 64, 594, 1152, 58, "定理：任意**严格次小生成树**都可以通过 MST **恰好替换 1 条边**得到！", tone="amber", size=18.0)
    M.save_slide(s, 21, "mst_second")


def _s20_krt_apps() -> None:
    s = M.make_slide(22, "06 · MST 高级变形", "Kruskal 重构树还能秒杀哪些经典题？")
    items = [
        ("1", "瓶颈路 max / min 边权", "sky", "升序建树查两点间路径**最大边权最小值** = `val[LCA(u, v)]`！"),
        ("2", "可达点集第 k 大权值", "mint", "把子树叶子按 **DFS 序拍平**，转化为区间第 k 大（主席树模板！）。"),
        ("3", "边权带限连通块大小", "violet", "如 AGC 002D：二分答案 + 重构树倍增上跳，直接读 `siz[x]`！"),
        ("4", "带删边/水位查询", "amber", "如 P4768 归程：提前预处理 `minDis[u]`，在线 `O(log n)` 回答！"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s20-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=17.6, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s20-call", 64, 594, 1152, 58, "核心口诀：**Kruskal 重构树 + DFS 序 = 把「图上瓶颈可达集」变成「数组连续区间」！**", tone="violet", size=18.0)
    M.save_slide(s, 22, "krt_apps")


def _s21_boruvka_template() -> None:
    s = M.make_slide(23, "06 · 通用模板", "Boruvka 通用框架：只需把「找最小出边」替换成数据结构")
    with s.group("s21-l", bounds=Rect(64, 156, 616, 412)) as g:
        C.add_code_box_in(
            g, 64, 156, 616,
            [
                "while (comps > 1)",
                "{",
                "    // best[c] = (min_w, to_node) 初始化为 INF",
                "    for (each edge (u, v, w))",
                "        if (find(u) != find(v))",
                "            update(best[find(u)], best[find(v)]);",
                "    for (each component c)",
                "        if (best[c] valid && merge(c, best[c].to))",
                "            ans += best[c].w, comps--;",
                "}",
            ],
            title="boruvka_skeleton.cpp", hl_lines=[1, 5, 8, 9],
            size_px=16.5, line_h_px=27.0, head_h=34, pad_y=12, show_ln=False,
        )
    with s.group("s21-r", bounds=Rect(704, 156, 512, 412)) as g:
        by = M.card_with_badge(g, 704, 156, 512, 412, "替", "三种高频「查最小出边」插件", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 728, by + 16, 464, [
            "**异或边权**：`0-1 Trie`（删除本块 → 查最小异或 → 插回本块）。",
            "**曼哈顿距离**：维护前 2 大/最小不同颜色块的点。",
            "**区间连边**：线段树维护区间最小且 `belong != c` 的点。",
        ], size=16.6, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 960, 492, 430, 40, "口诀：只需把「找最小出边」插件化！", tone="mint", size=15.0)
    C.add_callout(s, "s21-call", 64, 594, 1152, 58, "只要每轮**能保证不选同块边且按 `(w, id)` 取最小**，外层最多跑 18 轮！", tone="mint", size=18.0)
    M.save_slide(s, 23, "boruvka_template")


def _s22_two_best_trick() -> None:
    s = M.make_slide(24, "06 · 神级技巧", "异色最值神技：只需维护前 2 名（Top-2）！", title_size=36.0)
    with s.group("s22-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "思", "为什么不需要删除同块元素？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 16, 512, [
            "在数据结构里，只要同时维护全局 **`best1 = (val1, color1)`** 与 **`best2 = (val2, color2)`**（要求 **`color1 != color2`**！）。",
            "查询点 `u`（颜色 `c`）的异色最小边时：",
            "① 若 `color1 != c` → 直接用 **`val1`**！",
            "② 否则 → 直接用 **`val2`**！",
        ], size=16.8, bullet_color=C.PRIMARY, space_after=15)
    with s.group("s22-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "例", "应用场景一目了然", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_array_strip_in(
            g, 696, 286, ["v1 (红)", "v2 (蓝)"],
            cell_w=192, cell_h=58, gap=28,
            tones=["pink", "sky"],
            indices=["全局第 1 名", "异色第 2 名"],
            index_size=14.5, val_size=18.0, center_in=(676, 516),
        )
        C.add_rich_text_in(g, 676, 386, 516, "无论问红色还是蓝色节点，\n**`v1` 和 `v2` 里必定有一个不是它的颜色！**", size=16.6, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.38)
        M.pill_tag(g, 934, 488, 444, 38, "代表题：CF 1550F / 各种平面 Boruvka 神题！", tone="violet", size=15.0)
    C.add_callout(s, "s22-call", 64, 594, 1152, 58, "牢记：**「异色最值」永远只需维护来自两个不同颜色的 Top-2！**", tone="sky", size=18.0)
    M.save_slide(s, 24, "two_best_trick")


def _s23_pitfalls1() -> None:
    s = M.make_slide(25, "07 · 高频易错坑", "避坑清单 (1/2)：Boruvka 与 CF 888G")
    with s.group("s23-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "1", "同权边未判重导致多算环边",
            [
                ("触发原因", "直接 ans += best.w", "slate"),
                ("错误写法", "`merge(u, v);` 无判重直接加 `w`", "pink"),
                ("正确写法", "先判重再 `merge` 和 `ans += w`", "mint"),
                ("自检口诀", "合并成功才累加权值", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "2", "CF 888G 答案用了 int 溢出",
            [
                ("触发原因", "n=2e5, a<=2^{30}", "slate"),
                ("错误写法", "`int ans = 0;`", "pink"),
                ("正确写法", "`long long ans = 0;`", "mint"),
                ("自检口诀", "异或总和远超 2^{31}", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "3", "queryMin 错从全局根 1 开始查",
            [
                ("触发原因", "忘传右子树根 rs", "slate"),
                ("错误写法", "`queryMin(1, a[i], bit)`", "pink"),
                ("正确写法", "`queryMin(rs, a[i], b-1)`", "mint"),
                ("自检口诀", "必须限定在异侧子树", "amber"),
            ],
        )
    C.add_callout(s, "s23-call", 64, 596, 1152, 54, "写完 CF 888G 必测 `1 2 3 4 5` → **精确输出 `8`**（不是 `10` 或 `12`）！", tone="pink", size=18.0)
    M.save_slide(s, 25, "pitfalls1")


def _s24_pitfalls2() -> None:
    s = M.make_slide(26, "07 · 高频易错坑", "避坑清单 (2/2)：Kruskal 重构树与严格次小")
    with s.group("s24-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "4", "重构树数组只开了 n（忘了 2n）",
            [
                ("触发原因", "忽略虚点占 n-1 个", "slate"),
                ("错误写法", "`int val[Maxn + 5];`", "pink"),
                ("正确写法", "`int val[2*Maxn + 5];`", "mint"),
                ("自检口诀", "重构树总点数 2n-1", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "5", "DFS 错从 1 号叶点启动",
            [
                ("触发原因", "习惯性写 dfs(1, 0)", "slate"),
                ("错误写法", "`dfs(1, 0);`", "pink"),
                ("正确写法", "`dfs(nodeCnt, 0);`", "mint"),
                ("自检口诀", "最后新建的才是总根", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "6", "次小生成树 mx2 没判严格小于",
            [
                ("触发原因", "照搬最大值合并", "slate"),
                ("错误写法", "直接取第二大边", "pink"),
                ("正确写法", "`if (x < mx1 && x > mx2)`", "mint"),
                ("自检口诀", "严格次小必须 x < mx1", "amber"),
            ],
        )
    C.add_callout(s, "s24-call", 64, 596, 1152, 54, "写完 P4768 务必检查：`2*n` 空间、排序方向、`dfs(nodeCnt, 0)`、`>` vs `>=`！", tone="amber", size=18.0)
    M.save_slide(s, 26, "pitfalls2")


def _s25_contest_tips() -> None:
    s = M.make_slide(27, "08 · 三赛制实战", "OI / ICPC / CF 差异化实战要点")
    cols = [
        ("OI / 省选", "sky", [
            "Kruskal 重构树是省选高频利器，常配合 **DFS 序 + 主席树** 出场。",
            "严禁在正权最短路题里写 SPFA，一律上堆优化 Dijkstra。",
            "严格次小生成树需牢记倍增维护 `mx1 / mx2`。",
        ]),
        ("ICPC 区域赛", "mint", [
            "遇完全图异或/位运算/几何距离 MST，第一时间想到 **Boruvka**。",
            "牢记「异色 Top-2」技巧，省掉大量删除操作。",
            "重构树代码极短，5 分钟就能敲完稳切中等图论题。",
        ]),
        ("CF / AtCoder", "violet", [
            "CF 888G、AGC 002D、CF 1550F 都是本讲绝佳巩固题。",
            "遇到“只走权值 `<= k` 的边能到多少点”，直接重构树倍增上跳。",
            "注意 `long long` 溢出风险。",
        ]),
    ]
    cw, gap = 368.0, 24.0
    for i, (ttl, tn, items) in enumerate(cols):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s25-c{i}", bounds=Rect(x, 180, cw, 356)) as g:
            by = M.card_with_badge(g, x, 180, cw, 356, str(i + 1), ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 22, by + 14, cw - 44, items, size=16.8, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s25-call", 64, 594, 1152, 58, "牢记：**Boruvka 破完全图，重构树破瓶颈查询**——MST 双剑合璧！", tone="sky", size=18.0)
    M.save_slide(s, 27, "contest_tips")


def _s26_krt_forest() -> None:
    s = M.make_slide(28, "08 · 边界提醒", "如果原图不连通，Kruskal 重构树会变成「重构森林」！")
    with s.group("s26-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "坑", "不连通图直接 dfs(nodeCnt, 0) 会漏块！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 16, 512, [
            "原图若有 `k` 个连通块，重构后会形成 **`k` 棵独立的树**（总点数 `2n - k`）。",
            "此时如果只调 `dfs(nodeCnt, 0)`，其余 `k - 1` 棵树的 `up[][]` 和 `minDis[]` **全是 0！**",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=16)
        M.pill_tag(g, 344, 488, 444, 40, "隐患：不连通图会导致 LCA / 上跳全部失效！", tone="pink", size=15.0)
    with s.group("s26-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "解", "1 行循环免疫不连通！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_code_box_in(
            g, 676, by + 20, 516,
            [
                "for (int i = nodeCnt; i >= 1; i--)",
                "    if (findFa(i) == i)",
                "        dfs(i, 0);",
            ],
            title="krt_forest.cpp", hl_lines=[2, 3],
            size_px=17.0, line_h_px=31.0, head_h=34, pad_y=14, show_ln=False,
        )
        C.add_rich_text_in(g, 676, 466, 516, "顺便检查：`u, v` 是否连通只需判 **`findFa(u) == findFa(v)`**！", size=15.6, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.2)
    C.add_callout(s, "s26-call", 64, 594, 1152, 58, "牢记这个防 WA 小习惯：多跑一个 `if (findFa(i) == i)`，连通/不连通通吃！", tone="mint", size=18.0)
    M.save_slide(s, 28, "krt_forest")


def _s27_krt_vs_dsu() -> None:
    s = M.make_slide(29, "08 · 方法对比", "Kruskal 重构树 vs 离线并查集（什么时候选谁？）")
    with s.group("s27-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["维度", "离线排序 + 并查集", "Kruskal 重构树 (KRT)"],
            rows=[
                ["在线 / 离线", "仅限离线（需对询问排序）", "天然支持强制在线（如 P4768）"],
                ["代码长度", "极短（~25 行）", "较短（~40 行）"],
                ["子树区间查询", "需结合其他数据结构", "天然 DFS 序连区间 → 主席树"],
                ["典型场景", "无强制在线的阈值连通性", "强制在线 / 瓶颈路 / 第 k 大"],
            ],
            col_widths=[240, 440, 472],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 3,
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s27-call", 64, 536, 1152, 62, "口诀：**能离线排就写并查集，强制在线或要查子树第 k 大就上 Kruskal 重构树！**", tone="sky", size=18.0)
    M.save_slide(s, 29, "krt_vs_dsu")


def _s28_summary_mini() -> None:
    s = M.make_slide(30, "09 · 知识串讲", "本讲四大核心武器一图速记")
    cards = [
        ("1", "Boruvka 合并", "sky", "每轮各块选最小出边，批量合并，最多 `ceil(log2 n)` 轮。"),
        ("2", "0-1 Trie 分治", "mint", "按位拆左右子树，跨子树查最小异或，秒杀完全图 Xor-MST。"),
        ("3", "Kruskal 重构树", "violet", "边权变虚点点权，单调堆序 + 倍增跳点锁可达叶子树。"),
        ("4", "严格次小 MST", "amber", "非树边成环，倍增维护路径 `mx1` 与严格次大 `mx2`。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s28-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s28-call", 64, 594, 1152, 58, "学会这 4 招，MST 从普及组板子瞬间升级为 **省选 / ICPC 金牌武器！**", tone="sky", size=18.0)
    M.save_slide(s, 30, "summary_mini")


def build_part2() -> None:
    _s17_p4768_c2()
    _s18_p4768_c3()
    _s19_mst_second()
    _s20_krt_apps()
    _s21_boruvka_template()
    _s22_two_best_trick()
    _s23_pitfalls1()
    _s24_pitfalls2()
    _s25_contest_tips()
    _s26_krt_forest()
    _s27_krt_vs_dsu()
    _s28_summary_mini()
