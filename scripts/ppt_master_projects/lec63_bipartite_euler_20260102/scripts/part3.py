"""Slides 25-35 for Lecture 63 (二分图最大匹配、KM与欧拉回路)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P7771_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part3() -> None:
    # 25 Hierholzer stack splicing trace
    s = make_slide(25, "04 · 欧拉路径与回路", "Hierholzer 退栈拼接图解：主干与支环自动无缝缝合")
    with s.group("s25-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        steps = [
            ("1", "一路走到死胡同", "路径: 1 -> 2 -> 1\n1 无剩余出边", "path = [1]", "sky"),
            ("2", "回溯到节点 2", "发现未走支环:\n2 -> 3 -> 4 -> 2", "进入支环 DFS", "violet"),
            ("3", "支环退栈压入", "依次压入:\n2, 4, 3, 2", "path = [1,2,4,3,2]", "amber"),
            ("4", "回到起点 1 并反转", "压入 1 后 reverse\n得到合法字典序!", "1->2->3->4->2->1", "mint"),
        ]
        for i, (num, head, desc, chip, tn) in enumerate(steps):
            cx = 92 + i * 278
            C.add_card_in(g, cx, 198, 256, 300, tone=tn, radius=14)
            C.add_graph_node_in(g, cx + 128, 248, 22, num, tone="white", size=18)
            C.add_rich_text_in(g, cx + 16, 288, 224, head, size=18.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 16, 334, 224, desc, size=16.5, color=C.TEXT_SUB, align="center", leading=1.42)
            C.add_chip_in(g, cx + 18, 434, 220, 34, chip, tone="white", size=14.0)
            if i < 3:
                C.add_arrow_in(g, cx + 260, 348, cx + 275, 348, color=C.PRIMARY, width=2.4)
        C.add_rich_text_in(g, 92, 524, 1088, "注意：若要输出字典序最小的欧拉路径，建图后对每个 g[u] 从小到大 sort 一次即可！", size=17.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s25-call", 64, 598, 1152, 54, "为什么必须先排 g[u] 升序再做后序？因为递归最先探索小编号边，反序后它正好落在最前面！", tone="sky", size=18.0)
    save_slide(s, 25, "hierholzer_trace")

    # 26 Current-arc optimization diagram
    s = make_slide(26, "04 · 欧拉路径与回路", "当前弧优化 cur[u]：防止重边和菊花图把你卡成 O(m^2)！")
    with s.group("s26-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        cy1 = card_with_badge(g, 64, 152, 560, 420, "1", "没有当前弧（重复扫描废边）", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, cy1 + 12, 504, "每次回到节点 u，都傻傻从 i = 0 重新扫描：", size=17.5, color=C.TEXT_SUB, leading=1.0)
        for i in range(6):
            bx = 100 + i * 82
            used = i < 4
            tn = "pink" if used else "sky"
            g.rect(bx, cy1 + 66, 72, 48, rx=8, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.6)
            C.add_rich_text_in(g, bx, cy1 + 81, 72, "已走" if used else f"e{i}", size=14.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 92, cy1 + 148, 504, "若节点 u 有 10 万个自环/重边，\n每次回来都要从 0 扫到末尾，\n总复杂度退化成 O(m^2) 直接 TLE！", size=18.0, color=C.TEXT, align="center", leading=1.5)

        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "加当前弧 cur[u]（严格 O(m)）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 12, 516, "指针 cur[u] 只向右推进，永不回头：", size=17.5, color=C.TEXT_SUB, leading=1.0)
        for i in range(6):
            bx = 682 + i * 84
            used = i < 4
            tn = "slate" if used else "mint"
            g.rect(bx, cy2 + 66, 74, 48, rx=8, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.6)
            C.add_rich_text_in(g, bx, cy2 + 81, 74, "跳过" if used else f"e{i}", size=14.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 682 + 4 * 84 + 37, cy2 + 150, 682 + 4 * 84 + 37, cy2 + 118, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_chip_in(g, 682 + 4 * 84 - 16, cy2 + 154, 108, 28, "cur[u] = 4", tone="mint", size=14.0)
        C.add_rich_text_in(g, 672, cy2 + 206, 516, "每条边只被访问恰好 1 次，\n总复杂度严格 O(n + m log m)！", size=18.0, color=C.TEXT, align="center", leading=1.5)
    C.add_callout(s, "s26-call", 64, 598, 1152, 54, "记牢：有向图用 cur[u]++ 一行搞定；无向图要额外开 usedEdge[id] 同时标记正反两条半边！", tone="mint", size=18.0)
    save_slide(s, 26, "current_arc_visual")

    # 27-30 P7771 code slides
    add_code_slide(
        27, "04 · 欧拉路径与回路", "P7771 代码实现 (1/4)：当前弧 dfs() 核心", "p7771_code_1",
        P7771_CODE, "p7771.cpp", 1, 16, [5, 10, 12, 13, 14],
        "仅 8 行的神级 DFS",
        [
            "cur[u] 记录节点 u 下一条要走的边下标。",
            "先 cur[u]++ 再递归 dfs(v)，防重入死循环！",
            "全部出边走完后才 path.push_back(u)。",
        ],
        "无向图怎么改？",
        "改存 pair<int, int> (v, edgeId)，并用 bool visE[Maxm + 5] 在进入时跳过已走过的无向边。",
        "必须先递增 cur[u] 再递归，否则从环回到 u 时还会重走同一条边！", "sky",
    )
    add_code_slide(
        28, "04 · 欧拉路径与回路", "P7771 代码实现 (2/4)：建图排序与入出度统计", "p7771_code_2",
        P7771_CODE, "p7771.cpp", 19, 34, [28, 29, 30, 33, 34],
        "准备步骤",
        [
            "读入有向边时同步统计 outdeg[u] 和 indeg[v]。",
            "对每个 g[i] 升序排序以保证字典序最小。",
            "默认起点 st = 1（针对欧拉回路情况）。",
        ],
        "若所有点孤立或起点非 1？",
        "题目保证存在解时若有欧拉路径，起点必为 out-in == 1 的唯一节点；若是回路，题目要求从 1 出发。",
        "排序耗时 O(m log m)，是整个程序唯一的 log 因子。", "violet",
    )
    add_code_slide(
        29, "04 · 欧拉路径与回路", "P7771 代码实现 (3/4)：度数充要条件判无解", "p7771_code_3",
        P7771_CODE, "p7771.cpp", 35, 50, [37, 38, 40, 43, 45],
        "精确度数扫描",
        [
            "diff = outdeg[i] - indeg[i]。",
            "diff == 1：唯一合法起点 st = i，cntOut++。",
            "diff == -1：唯一合法终点，cntIn++。",
            "其他非零 diff 直接输出 No 并退出！",
        ],
        "双检查逻辑",
        "只允许两种合法组合：(0, 0) 欧拉回路，或 (1, 1) 欧拉路径。",
        "任何 2 个以上奇点或 |diff| >= 2 都直接判无解 No！", "amber",
    )
    add_code_slide(
        30, "04 · 欧拉路径与回路", "P7771 代码实现 (4/4)：连通校验与逆序输出", "p7771_code_4",
        P7771_CODE, "p7771.cpp", 52, 67, [57, 58, 63, 64],
        "最终防线",
        [
            "调用 dfs(st) 开始一笔画回溯。",
            "若 path.size() != m + 1 说明图不连通！",
            "最后 reverse(path) 得到正向字典序最小路径。",
        ],
        "实测验证",
        "样例 n=4, m=6 -> 输出 1 2 1 3 3 4 2（恰好遍历全部 6 条边且字典序最小！）。",
        "注意：若 m 极大导致递归层数 10^5 爆栈，可改成显式 stack<int> 迭代版本！", "mint",
    )

    # 31 Explicit stack vs recursive stack note
    s = make_slide(31, "04 · 欧拉路径与回路", "工程提醒：递归爆栈时，6 行代码改写显式栈 Hierholzer")
    with s.group("s31-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 560, 420, "1", "何时需要改写显式栈？", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "CF / AtCoder 默认栈空间大，通常递归安全。",
            "某些老 OJ / 省选 Linux 栈可能限制 8–64 MB。",
            "一条 m = 2e5 的长链 DFS 深度达 2e5，",
            "有爆栈 RE 风险！",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "大链图优先使用显式 stack", tone="pink", size=16.5)
        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "显式栈等价模板（零递归）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        code_lines = [
            "stack<int> stk;",
            "stk.push(st);",
            "while (!stk.empty())",
            "{",
            "    int u = stk.top();",
            "    if (cur[u] < (int)g[u].size())",
            "        stk.push(g[u][cur[u]++]);",
            "    else",
            "    {",
            "        path.push_back(u);",
            "        stk.pop();",
            "    }",
            "}",
        ]
        C.add_code_box(s, "s31-stk", 672, cy2 + 6, 516, code_lines, title="iterative.cpp", hl_lines=[6, 7, 10], size_px=16.0, line_h_px=22.8, head_h=30, pad_y=8, start_ln=1)
    C.add_callout(s, "s31-call", 64, 598, 1152, 54, "显式栈版本与递归版本输出完全逐字一致，同时彻底免疫任何栈溢出 RE！", tone="mint", size=18.0)
    save_slide(s, 31, "hierholzer_iterative")

    # 32 Modeling example: word chaining
    s = make_slide(32, "05 · 欧拉建模", "经典建模：单词接龙 / 多米诺骨牌怎么变成欧拉路？")
    with s.group("s32-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 560, 420, "1", "千万别把“单词”当成点！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "如果单词是点、可拼接是边：",
            "最多会造出 O(m^2) 条边，变成 NP 难哈密顿路！",
            "完全走入死胡同。",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=16)
        C.add_chip_in(g, 148, 492, 392, 40, "错误建模：边数爆炸 O(m^2)", tone="pink", size=16.5)
        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "正确建模：字母是点，单词是有向边！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_arrow_in(g, 774, cy2 + 76, 1068, cy2 + 76, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_chip_in(g, 856, cy2 + 34, 128, 30, "\"apple\"", tone="sky", size=15.0)
        C.add_graph_node_in(g, 750, cy2 + 76, 22, "a", tone="sky", size=17)
        C.add_graph_node_in(g, 1092, cy2 + 76, 22, "e", tone="mint", size=17)
        C.add_bullets_in(g, 672, cy2 + 132, 516, [
            "点数瞬间从 10^5 暴降到仅 26 个字母！",
            "每个单词 (首字母 -> 末字母) 是一条有向边。",
            "能否全部接龙  <==>  是否存在欧拉路径！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
    C.add_callout(s, "s32-call", 64, 598, 1152, 54, "黄金转换心法：要求“每张牌/每个词恰好用一次”时，优先把它们建成边而不是点！", tone="sky", size=18.0)
    save_slide(s, 32, "euler_modeling")

    # 33 Undirected Eulerian self-loop & parallel edges
    s = make_slide(33, "05 · 欧拉建模", "无向图欧拉路两大细节：自环度数与成对删边")
    with s.group("s33-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "无向图自环：度数贡献 +2", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "一条自环 (u, u) 的两个端点都在 u 上。",
            "所以 deg[u] += 2（偶度不变）。",
            "用 usedEdge[id] 标记即可防重走！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 154, 492, 380, 42, "不要误判 u == v 就跳过自环", tone="sky", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "无向图成对标记边 id", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "若用 vector<pair<int, int>> 存 (v, id)：",
            "从 u 走 id 到达 v 时置 visE[id] = true。",
            "回到 v 看到反向边时发现 visE[id] 已 true。",
            "注意：不要按节点号标记，必须按边编号！",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 742, 492, 376, 42, "按边 id 标记，天然兼容重边！", tone="violet", size=16.5)
    C.add_callout(s, "s33-call", 64, 598, 1152, 54, "重边在欧拉路中非常常见，存 edgeId 或用链式前向星 e ^ 1 都能完美处理！", tone="violet", size=18.0)
    save_slide(s, 33, "euler_undirected")

    # 34 Pitfalls 1/2
    s = make_slide(34, "06 · 易错避坑", "二分图与欧拉回路四大坑 (1/2)：KM 复杂度与负边权")
    with s.group("s34-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "1", "套用老旧 DFS 版 KM 导致 TLE",
            [
                ("触发原因", "每次松弛后 DFS\n从头重搜整张图", "slate"),
                ("错误写法", "while (!dfs(i))\n  adjust(); // O(n^4)", "pink"),
                ("正确写法", "使用 BFS 迭代 +\npre[] 原地续扩", "mint"),
                ("自检口诀", "KM 必写 BFS 版，\n稳稳 O(n^3) 零 TLE", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "2", "KM 不存在边误初始化为 0（遇负权 WA）",
            [
                ("触发原因", "真实边权全为负数时\n误选不存在的 0 权边", "slate"),
                ("错误写法", "memset(w, 0,\n  sizeof(w));", "pink"),
                ("正确写法", "w[i][j] = -INF / 4;\n读边取 max(w, c)", "mint"),
                ("自检口诀", "KM 缺边填极小负，\n重边永远取 max", "amber"),
            ],
        )
    C.add_callout(s, "s34-call", 64, 598, 1152, 54, "KM 的这两条坑是洛谷 P6577 模板区最高频的 WA / TLE 来源！", tone="pink", size=18.5)
    save_slide(s, 34, "pitfalls_1")

    # 35 Pitfalls 2/2
    s = make_slide(35, "06 · 易错避坑", "二分图与欧拉回路四大坑 (2/2)：当前弧与连通判据")
    with s.group("s35-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "3", "Hierholzer 漏当前弧或先递归后加 cur[u]",
            [
                ("触发原因", "重边卡成 O(m^2)\n或原地无限递归 RE", "slate"),
                ("错误写法", "for (int v : g[u])\n  dfs(v);", "pink"),
                ("正确写法", "int v = g[u][cur[u]];\ncur[u]++; dfs(v);", "mint"),
                ("自检口诀", "先推指针再递归，\n每条边只走 1 次", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "4", "欧拉路只查度数，忘记检查图是否连通",
            [
                ("触发原因", "存在两个互不连通的\n偶度环（各自合法）", "slate"),
                ("错误写法", "度数合格后直接\nreverse 并输出 path", "pink"),
                ("正确写法", "if (path.size() !=\n  m + 1) cout << No;", "mint"),
                ("自检口诀", "走完必查 m + 1，\n一步抓住不连通", "amber"),
            ],
        )
    C.add_callout(s, "s35-call", 64, 598, 1152, 54, "写完欧拉路一定自造一组“两个分离三角形”的数据测试，秒测连通判断！", tone="amber", size=18.5)
    save_slide(s, 35, "pitfalls_2")
