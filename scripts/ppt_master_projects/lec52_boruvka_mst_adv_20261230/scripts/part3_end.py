"""Lecture 52 Part 3 (Slides 29-40): Self-Test, Blind-Code Map, Debug, Summary, Homework & Next Lecture."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s29_self_test() -> None:
    s = M.make_slide(31, "09 · 随堂快问", "3 道灵魂快问检验是否真懂")
    cards = [
        ("1", "Boruvka 最多几轮？", "sky", "最多 `ceil(log2 n)` 轮！因为最坏情况下连通块两两互指合并，总数至少减半。"),
        ("2", "为何必须 (w, id) 比较？", "pink", "避免等权三角形互相指向形成环；再配合并查集合并时判重，双重保险零 bug 稳过！"),
        ("3", "重构树为何能锁子树？", "violet", "排序建树赋予虚点严格单调的堆序，倍增跳到最高 `val > p` 的祖先即覆盖全部可达叶点。"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s29-c{i}", bounds=Rect(x, 224, cw, 250)) as g:
            by = M.card_with_badge(g, x, 224, cw, 250, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 20, cw - 44, body, size=18.0, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s29-call", 64, 594, 1152, 58, "三题全秒答 → 立刻动手刷 CF 888G、P4768《归程》与 P4180《严格次小生成树》！", tone="mint", size=18.0)
    M.save_slide(s, 31, "self_test")


def _s30_krt_pipeline() -> None:
    s = M.make_slide(32, "09 · 盲打总图", "Kruskal 重构树 + P4768 四步流水线")
    stages = [
        ("1", "dijkstra()", "sky", ["从终点 `1` 出发", "堆优化求 `dis[]`", "严禁用 SPFA", "`O(m log n)`"]),
        ("2", "buildKRT()", "violet", ["边权降序排序", "新建虚点 `++cnt`", "`val[cnt]=w`", "`fa[fu]=fa[fv]=cnt`"]),
        ("3", "dfs(cnt, 0)", "mint", ["填倍增表 `up[][]`", "叶点取 `dis[u]`", "虚点取子树 `min`", "不连通逐根启动"]),
        ("4", "query(v, p)", "amber", ["从 `19 → 0` 上跳", "`val[up]>p` 才跳", "返回 `minDis[v]`", "单次 `O(log n)`"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s30-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.5)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.2, bullet_color=C.TONES[tn]["strong"], space_after=15)
        if i < 3:
            with s.group(f"s30-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("铁律 1", "虚点数组全开 2 × Maxn", "violet"),
        ("铁律 2", "原图点全在叶，虚点在内部", "sky"),
        ("铁律 3", "严格 > 与 >= 看清题意", "amber"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s30-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s30-call", 64, 594, 1152, 58, "掌握这 4 步模板，NOI 2018《归程》在你手里就是 15 分钟送分题！", tone="violet", size=18.0)
    M.save_slide(s, 32, "krt_pipeline")


def _s31_trie_complexity() -> None:
    s = M.make_slide(33, "09 · 复杂度账本", "CF 888G 复杂度与空间精确核算")
    with s.group("s31-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["步骤", "时间复杂度", "空间开销", "注意事项"],
            rows=[
                ["sort + insert()", "O(n log V)", "30 × n × 2 int", "V < 2^{30}，bit 从 29 开始"],
                ["solve() 跨边查询", "O(n log^2 V)", "O(n) 区间 [L, R]", "每次传 rs 与 bit - 1"],
                ["答案累加 ans", "O(1) / 层", "long long (64 位)", "绝不能用 int"],
            ],
            col_widths=[240, 240, 280, 392],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "amber"],
        )
    C.add_callout(s, "s31-call", 64, 536, 1152, 62, "提示：如果在 `solve()` 中**枚举 `[L[ls], R[ls]]` 与 `[L[rs], R[rs]]` 里较小的那一边**，还能再提速一倍！", tone="sky", size=18.0)
    M.save_slide(s, 33, "trie_complexity")


def _s32_template_summary() -> None:
    s = M.make_slide(34, "09 · 模板速查", "本讲两份 verified C++17 代码一览")
    with s.group("s32-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["文件名", "对应题目", "总行数", "核心亮点"],
            rows=[
                ["cf888g.cpp", "CF 888G《Xor-MST》", "69 行", "排序 + Trie 连续区间 [L, R] + 跨子树分治"],
                ["p4768.cpp", "洛谷 P4768《归程》", "117 行", "堆优化 Dijkstra + 降序重构树 + 倍增查询"],
            ],
            col_widths=[220, 300, 140, 492],
            header_size=18.0, cell_size=16.8,
            aligns=["center"] * 4,
            row_tones=["mint", "violet"],
        )
    C.add_callout(s, "s32-call", 64, 536, 1152, 62, "两份代码已永久保存于 `lec52/code/`，全部通过 `g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 与样例自测！", tone="mint", size=18.0)
    M.save_slide(s, 34, "template_summary")


def _s33_debug_tips() -> None:
    s = M.make_slide(35, "09 · 调试心法", "Boruvka / 重构树：30 秒定位 Bug 秘籍")
    cards = [
        ("1", "暴力对拍小数据", "sky", "CF 888G 用 `n = 8` 随机数组写个 `O(n^2)` Kruskal 对拍，1 秒抓出 Trie 分治错位！"),
        ("2", "打印重构树父子边", "violet", "在 `buildKRT()` 里打印每条 `(nodeCnt, val, fu, fv)`，肉眼核对点权是否严格单调。"),
        ("3", "测不连通 + 多测", "mint", "构造 2 个独立连通块与 `T=2` 多测数据，确保 `fa[]`/`krt[]`/`dis[]` 全部重置干净。"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s33-c{i}", bounds=Rect(x, 224, cw, 250)) as g:
            by = M.card_with_badge(g, x, 224, cw, 250, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 20, cw - 44, body, size=18.0, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s33-call", 64, 594, 1152, 58, "学会用 **`n=8` 随机对拍**，再复杂的隐式 MST 也能 100% 稳过！", tone="mint", size=18.0)
    M.save_slide(s, 35, "debug_tips")


def _s34_krt_lca_prop() -> None:
    s = M.make_slide(36, "10 · 进阶性质", "一图记住：重构树的「升序 vs 降序」与瓶颈性质")
    with s.group("s34-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["排序方向", "重构树形态", "val[LCA(u, v)] 含义", "可达子树条件"],
            rows=[
                ["边权升序 (小→大)", "大根堆（越往上越大）", "u→v 路径上最大边权的最小值", "val[x] <= p（所有边 <= p）"],
                ["边权降序 (大→小)", "小根堆（越往上越小）", "u→v 路径上最小边权的最大值", "val[x] > p（P4768 归程!）"],
            ],
            col_widths=[240, 270, 340, 302],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 4,
            row_tones=["sky", "violet"],
        )
    C.add_callout(s, "s34-call", 64, 536, 1152, 62, "记忆口诀：**想最大化瓶颈就降序建小根堆；想最小化瓶颈就升序建大根堆！**", tone="violet", size=18.0)
    M.save_slide(s, 36, "krt_lca_prop")


def _s35_dup_values_note() -> None:
    s = M.make_slide(37, "10 · 细节补充", "CF 888G 有重复元素怎么办？")
    with s.group("s35-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "好", "重复元素天然零影响！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 88, by + 16, 512, [
            "如果 `a[i] == a[j]`，它们之间的边权是 **`a[i] ^ a[j] = 0`**！",
            "在 Trie 最底层它们处于同一个叶子节点，自动合并且贡献 **`0`**，不会多算也不会出错！",
            "甚至还可以提前 `unique` 去重缩小常数，结果完全不变！",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 344, 488, 420, 40, "结论：相同权值天然 0 贡献，零副作用！", tone="mint", size=15.0)
    with s.group("s35-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "注", "注意 `L[tot] / R[u]` 顺序", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 676, by + 16, 516, [
            "因为插入前已经执行了 **`sort(a + 1, a + n + 1)`**。",
            "所以重复元素必然**紧挨在一起**，依然满足 `[L[u], R[u]]` 是严格连续区间！",
            "切记：**不要忘了 `sort`**，否则区间 `[L, R]` 会混入无关数字！",
        ], size=16.8, bullet_color=C.PRIMARY, space_after=16)
        M.pill_tag(g, 934, 488, 420, 40, "铁律：sort 必须在所有 insert() 之前！", tone="sky", size=15.0)
    C.add_callout(s, "s35-call", 64, 594, 1152, 58, "牢记：只要写 CF 888G，`sort(a+1, a+n+1)` 必须在 `insert()` 之前！", tone="sky", size=18.0)
    M.save_slide(s, 37, "dup_values_note")


def _s36_summary() -> None:
    s = M.make_slide(38, "11 · 本讲总结", "第 52 讲核心收获四句话")
    items = [
        ("01", "Boruvka 砍半合并", "sky", "每块同时找最小跨块出边批量合并，最多 `ceil(log2 n)` 轮收敛。"),
        ("02", "全序与 Trie 分治", "mint", "等权边必用 `(w, id)` 防环；CF 888G 用 0-1 Trie 按位分治秒杀完全图。"),
        ("03", "重构树堆序魔法", "violet", "边权变虚点点权，倍增上跳锁住整个可达叶点子树（P4768 归程）。"),
        ("04", "严格次小 MST", "amber", "非树边成环替换，倍增维护路径 `mx1` 与严格次大 `mx2`。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s36-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s36-call", 64, 594, 1152, 58, "准备好了吗？下一讲（第 53 讲）进入 **有向图强连通分量 Tarjan SCC 与缩点 DAG！**", tone="sky", size=18.5)
    M.save_slide(s, 38, "summary")


def _s37_checklist() -> None:
    s = M.make_slide(39, "11 · 提交自检", "本讲代码提交前 4 项自检")
    cards = [
        ("√", "Boruvka 判重", "sky", "合并前是否判了 `find(u) != find(v)` 且比较用了 `(w, id)`？"),
        ("√", "CF 888G 溢出", "mint", "`ans` 是否开了 `long long`？插入前是否先 `sort`？"),
        ("√", "重构树 2n 空间", "violet", "`fa/val/up/minDis/krt` 是否全部开了 `2 * Maxn`？"),
        ("√", "排序与严格号", "amber", "P4768 是否按海拔降序且查询判 `val > p`？"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s37-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s37-call", 64, 594, 1152, 58, "4 项全绿即可自信提交，享受一遍 AC 的快感！", tone="sky", size=18.5)
    M.save_slide(s, 39, "checklist")


def _s38_homework() -> None:
    s = M.make_slide(40, "12 · 课后巩固", "推荐刷题清单")
    with s.group("s38-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["题号 / 名称", "难度", "考察重点", "通关提示"],
            rows=[
                ["CF 888G《Xor-MST》", "CF 2300", "Boruvka + 0-1 Trie 分治", "sort 后连续区间 [L, R]"],
                ["洛谷 P4768《归程》", "NOI / 省选", "Dijkstra + Kruskal 重构树", "数组 2n + 降序建树"],
                ["洛谷 P4180《严格次小》", "提高+", "MST + 倍增 mx1 / mx2", "严格次大必须 x < mx1"],
                ["AtCoder AGC 002D", "2400", "重构树 + 二分 + siz", "合并判断两块连通"],
            ],
            col_widths=[320, 160, 342, 330],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 4,
            row_tones=["mint", "violet", "sky", "amber"],
        )
    C.add_callout(s, "s38-call", 64, 536, 1152, 64, "刷完这 4 题后，MST 专题在省选 / ICPC 区域赛里基本无敌！", tone="mint", size=18.5)
    M.save_slide(s, 40, "homework")


def _s39_mst_decision() -> None:
    s = M.make_slide(41, "12 · 选型决策", "一图秒定：遇到 MST 题该用哪种变形？")
    with s.group("s39-flow", bounds=Rect(64, 174, 1152, 360)) as g:
        C.add_card_in(g, 64, 174, 1152, 360, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_flow_node_in(g, 92, 232, 240, 72, "边数 m 能不能存下？", subtitle="n^2 完全图存不下", tone="sky", title_size=16.5, sub_size=14.2)
        C.add_arrow_in(g, 336, 268, 412, 224, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_flow_node_in(g, 416, 196, 310, 58, "存不下 → Boruvka + 数据结构", subtitle="例：CF 888G 异或 Trie", tone="mint", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 336, 286, 412, 312, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 416, 284, 310, 58, "存得下 → 问：查瓶颈/在线？", subtitle="普通 MST 直接 Kruskal", tone="amber", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 730, 312, 804, 312, color=C.TONES["violet"]["strong"], width=2.4)
        C.add_flow_node_in(g, 808, 284, 376, 58, "是 → Kruskal 重构树 (KRT)", subtitle="例：P4768 归程 / AGC 002D", tone="violet", title_size=16.0, sub_size=14.0)
        C.add_flow_node_in(g, 416, 378, 768, 60, "要严格次小 MST → Kruskal + 倍增维护 mx1 / mx2 (P4180)", subtitle="非树边成环替换唯一最大/次大树边", tone="sky", title_size=16.2, sub_size=14.2)
        C.add_rich_text_in(g, 92, 474, 1096, "记住这 4 条路径，赛场上 3 秒锁定最优 MST 算法！", size=16.8, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s39-call", 64, 594, 1152, 58, "Stage 5 的每一讲都在教你：**用更聪明的结构降维打击暴力复杂度！**", tone="sky", size=18.0)
    M.save_slide(s, 41, "mst_decision")


def _s40_next_lec() -> None:
    s = M.make_slide(42, "12 · 下一讲预告", "下一讲（第 53 讲）：强连通分量与缩点 DAG")
    with s.group("s40-l", bounds=Rect(64, 186, 680, 344)) as g:
        C.add_card_in(g, 64, 186, 680, 344, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 218, 624, "把有向图中互可达的环“捏”成一个超级点！", size=21.5, bold=True, color=C.PRIMARY_DARK, leading=1.2)
        C.add_bullets_in(g, 92, 276, 624, [
            "**Tarjan 三帧动画**：`dfn / low / stk` 逐帧演示弹栈成块。",
            "**P3387《缩点》**：天然逆拓扑序 + DAG 最长路 DP。",
            "**P2341《受欢迎的牛》**：零出度汇点判定神技。",
        ], size=17.8, bullet_color=C.PRIMARY, space_after=19)
    with s.group("s40-r", bounds=Rect(768, 186, 448, 344)) as g:
        C.add_card_in(g, 768, 186, 448, 344, tone="sky", radius=18)
        C.add_rich_text_in(g, 796, 222, 392, "前置热身提醒", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        M.pill_tag(g, 992, 304, 320, 48, "复习第 18 讲 · 拓扑排序与 DAG", tone="white", size=17.0)
        M.pill_tag(g, 992, 374, 320, 48, "复习 DFS 树 · 返祖边与横叉边", tone="white", size=17.0)
        C.add_rich_text_in(g, 796, 464, 392, "Stage 5 精彩继续！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
    C.add_callout(s, "s40-call", 64, 594, 1152, 58, "感谢学习第 52 讲！我们第 53 讲《强连通分量与缩点 DAG》见！", tone="sky", size=18.5)
    M.save_slide(s, 42, "next_lec")


def build_part3() -> None:
    _s29_self_test()
    _s30_krt_pipeline()
    _s31_trie_complexity()
    _s32_template_summary()
    _s33_debug_tips()
    _s34_krt_lca_prop()
    _s35_dup_values_note()
    _s36_summary()
    _s37_checklist()
    _s38_homework()
    _s39_mst_decision()
    _s40_next_lec()
