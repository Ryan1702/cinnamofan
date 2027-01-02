"""Slides 01-12 for Lecture 65 (虚树与长链剖分)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part1() -> None:
    # 01 Cover
    s = C.new_slide(C.Path(__file__).resolve().parents[1], role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 65 讲",
        title_lines=["虚树与长链剖分"],
        subtitle_en="Virtual Tree & Long-Chain Decomposition",
        intro="把十万点巨树折叠成仅 2k 节点的浓缩虚树，再用长链剖分做到 O(1) k 级祖先与严格 O(n) 指针继承 DP！",
        tags=[("无栈虚树", "sky"), ("O(1) k 级祖先", "violet"), ("指针继承 DP", "mint")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        title_size=54.0,
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "核心直觉：折叠空走廊，只留关键点与 LCA", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        # Left mini original tree (faded intermediate nodes)
        g.line(856, 232, 812, 300, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(812, 300, 790, 368, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(790, 368, 790, 434, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(856, 232, 904, 300, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(904, 300, 926, 368, stroke=C.CARD_BORDER, stroke_width=2.0)
        C.add_graph_node_in(g, 856, 232, 16, "1", tone="sky", size=14)
        C.add_graph_node_in(g, 812, 300, 14, "2", tone="slate", size=14)
        C.add_graph_node_in(g, 790, 368, 14, "3", tone="slate", size=14)
        C.add_graph_node_in(g, 790, 434, 16, "4", tone="mint", size=14)
        C.add_graph_node_in(g, 904, 300, 14, "5", tone="slate", size=14)
        C.add_graph_node_in(g, 926, 368, 16, "6", tone="mint", size=14)
        # Arrow ->
        C.add_arrow_in(g, 954, 326, 1004, 326, color=C.PRIMARY, width=2.8)
        # Right mini virtual tree (compressed)
        g.line(1096, 242, 1044, 386, stroke=C.TONES["mint"]["strong"], stroke_width=2.8)
        g.line(1096, 242, 1148, 386, stroke=C.TONES["mint"]["strong"], stroke_width=2.8)
        C.add_graph_node_in(g, 1096, 242, 18, "1", tone="sky", size=15)
        C.add_graph_node_in(g, 1044, 386, 18, "4", tone="mint", size=15)
        C.add_graph_node_in(g, 1148, 386, 18, "6", tone="mint", size=15)
        C.add_chip_in(g, 816, 488, 320, 36, "节点数 <= 2k  ·  总耗时 O(k log k)", tone="mint", size=15.5)
        C.add_chip_in(g, 816, 536, 320, 32, "二次排序无栈建树，零 Bug 利器", tone="sky", size=15.0)
    save_slide(s, 1, "cover")

    # 02 Roadmap
    s = make_slide(2, "01 · 学习地图", "树上高级双雄：虚树浓缩规模，长链剖分加速查询")
    cols = [
        ("1", "无栈虚树", "仅保留关键点与两两 LCA，\n二次排序 6 行建出浓缩树。", "总规模 sum k <= n\n洛谷 P2495 消耗战", "sky"),
        ("2", "长链剖分 O(1) 祖先", "按子树最大深度选重儿子，\n倍增 + up/down 查表一步达。", "O(n log n) 预处理\n洛谷 P5903 模板", "violet"),
        ("3", "指针继承树形 DP", "长儿子数组直接 O(1) 复用，\n短儿子暴力合并总计 O(n)！", "深度维 DP 降维神器\nCF 1009F", "mint"),
    ]
    with s.group("s2-cards", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, head, desc, ex, tn) in enumerate(cols):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 158, 368, 410, tone="white", radius=18, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 222, 26, num, tone=tn, size=20)
            C.add_rich_text_in(g, cx + 24, 268, 320, head, size=23.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 24, 318, 320, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.45)
            C.add_card_in(g, cx + 32, 434, 304, 98, tone=tn, radius=12)
            C.add_rich_text_in(g, cx + 44, 456, 280, ex, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 56, "这两项技术是省选 / NOI / ICPC 区域赛金奖树论题最常出现的“核心底座”！", tone="sky", size=18.5)
    save_slide(s, 2, "roadmap")

    # 03 Why virtual tree? (sum k <= n)
    s = make_slide(3, "01 · 虚树 Virtual Tree", "多组询问痛点：每次只问几个点，却要 DFS 整棵十万点树？")
    with s.group("s3-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "暴力重跑树形 DP：O(q * n) 直接 TLE", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "树有 n = 250,000 个点，共 q = 50,000 组询问。",
            "每次询问仅给 k 个关键点（但保证 sum k <= 5e5！）。",
            "若每次全树 DFS 一遍，总计 1.25e10 直接爆炸。",
            "绝大部分节点既不是关键点，也不是关键点的分叉口！",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "空走廊浪费了 99.9% 的时间!", tone="pink", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "虚树破局：把空走廊全部折叠起来", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "只保留 3 类点：根 1 + 关键点 + 两两 LCA。",
            "虚树点数严格 <= 2k - 1（极小浓缩版！）。",
            "在虚树上跑 DP 仅耗时 O(k)，而非 O(n)。",
            "总复杂度 O((sum k) * log n)，轻松跑进 1 秒！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 740, 492, 380, 40, "看到“保证 sum k <= 5e5”必想虚树!", tone="mint", size=16.0)
    C.add_callout(s, "s3-call", 64, 598, 1152, 54, "黄金识别信号：只要题面出现「多组询问 + 关键点集合 + sum k <= 10^6」，第一反应就是虚树！", tone="mint", size=18.0)
    save_slide(s, 3, "why_vtree")

    # 04 Full tree vs Virtual tree corridor folding visual
    s = make_slide(4, "01 · 虚树 Virtual Tree", "折叠图解：一棵 9 点树，关键点 {4, 6, 9} 浓缩为 5 点虚树")
    with s.group("s4-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        cy1 = card_with_badge(g, 64, 152, 520, 420, "1", "原树（9 个点，灰点全是空走廊）", tone="slate", accent_top=C.TONES["slate"]["strong"])
        edges1 = [(324, 244, 224, 304), (324, 244, 424, 304), (224, 304, 174, 374), (174, 374, 174, 444),
                  (224, 304, 274, 374), (274, 374, 274, 444), (424, 304, 424, 374), (424, 374, 424, 444)]
        for x1, y1, x2, y2 in edges1:
            g.line(x1, y1, x2, y2, stroke=C.CARD_BORDER, stroke_width=2.4)
        nodes1 = [(324, 244, "1", "sky"), (224, 304, "2", "amber"), (424, 304, "3", "slate"),
                  (174, 374, "5", "slate"), (174, 444, "4", "mint"), (274, 374, "7", "slate"),
                  (274, 444, "6", "mint"), (424, 374, "8", "slate"), (424, 444, "9", "mint")]
        for nx, ny, lbl, tn in nodes1:
            C.add_graph_node_in(g, nx, ny, 19, lbl, tone=tn, size=15)
        C.add_rich_text_in(g, 92, 496, 464, "灰点 3, 5, 7, 8 全是单行道；黄点 2 是 LCA(4, 6)！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.0)

        C.add_arrow_in(g, 594, 358, 666, 358, color=C.TONES["mint"]["strong"], width=3.2)
        C.add_chip_in(g, 596, 316, 68, 28, "折叠!", tone="mint", size=14.5)

        cy2 = card_with_badge(g, 676, 152, 540, 420, "2", "浓缩虚树（仅 5 个点：1, 2, 4, 6, 9）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_arrow_in(g, 932, 266, 876, 319, color=C.PRIMARY, width=2.8)
        C.add_arrow_in(g, 946, 264, 1068, 424, color=C.PRIMARY, width=2.8)
        C.add_arrow_in(g, 856, 344, 790, 424, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_arrow_in(g, 856, 344, 922, 424, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_graph_node_in(g, 946, 248, 22, "1", tone="sky", size=17)
        C.add_graph_node_in(g, 856, 336, 22, "2", tone="amber", size=17)
        C.add_graph_node_in(g, 782, 442, 22, "4", tone="mint", size=17)
        C.add_graph_node_in(g, 930, 442, 22, "6", tone="mint", size=17)
        C.add_graph_node_in(g, 1080, 442, 22, "9", tone="mint", size=17)
        C.add_rich_text_in(g, 704, 496, 484, "拓扑祖先关系 100% 保留，节点数砍半！", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s4-call", 64, 598, 1152, 54, "为什么黄点 2（LCA）一定要保留？因为它是 4 和 6 的共同分叉点，决定是否一次同时切断！", tone="amber", size=18.0)
    save_slide(s, 4, "vtree_folding_visual")

    # 05 2-sort stackless virtual tree 4-step pipeline
    s = make_slide(5, "01 · 虚树 Virtual Tree", "现代最推荐写法：二次排序无栈建虚树（仅 6 行核心！）")
    with s.group("s5-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        steps = [
            ("1", "按 dfn 排序", "将根 1 与 k 个关键点\n按 DFS 序升序排列", "sort(a, cmpDfn)", "sky"),
            ("2", "补相邻 LCA", "对每对相邻点 (a[i], a[i+1])\n把 lca 塞进数组 a", "sz <= 2k", "violet"),
            ("3", "再排 + 去重", "重新按 dfn 排序并去重\n得到全部虚树节点！", "sort + unique", "amber"),
            ("4", "相邻连父边", "对相邻 (a[i], a[i+1])：\nlca 就是 a[i+1] 的父！", "vg[lca].push_back", "mint"),
        ]
        for i, (num, head, desc, chip, tn) in enumerate(steps):
            cx = 64 + i * 294
            C.add_card_in(g, cx, 178, 270, 368, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 135, 240, 24, num, tone=tn, size=19)
            C.add_rich_text_in(g, cx + 18, 286, 234, head, size=20.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 18, 336, 234, desc, size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)
            C.add_chip_in(g, cx + 32, 466, 206, 34, chip, tone=tn, size=15.0)
            if i < 3:
                C.add_arrow_in(g, cx + 274, 360, cx + 290, 360, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s5-call", 64, 598, 1152, 54, "比起老式单调栈建虚树，二次排序法代码短一半、零边界特判、考场几乎不可能写错！", tone="mint", size=18.5)
    save_slide(s, 5, "vtree_2sort_pipeline")

    # 06 Proof why adjacent LCAs are enough
    s = make_slide(6, "01 · 虚树 Virtual Tree", "严谨直觉：为什么只需补“相邻两点的 LCA”就不会漏？")
    with s.group("s6-main", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "DFS 序子树嵌套定理", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "按 dfn 排序后，任意一棵子树都占据连续一段！",
            "假设 x = lca(u, v)，且 u 在左子树、v 在右子树。",
            "在 dfn 顺序中，左子树最右点 p 与右子树最左点 q",
            "一定是相邻的，且 lca(p, q) 恰好就是 x！",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "相邻跨子树边界必精确吐出 x!", tone="violet", size=16.0)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "为什么第 4 步直接连 lca(a[i], a[i+1])？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "此时数组 a 已经包含了所有 LCA 并排好 dfn。",
            "a[i+1] 的虚树父亲 p 必然满足 dfn[p] <= dfn[a[i]]。",
            "所以 a[i] 与 a[i+1] 的 LCA 绝不会低于 p，",
            "且因所有分叉点都在 a 中，不会高于 p——必等于 p！",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 740, 492, 380, 40, "所以 vg[lca(a[i], a[i+1])] 连边必对", tone="sky", size=16.0)
    C.add_callout(s, "s6-call", 64, 598, 1152, 54, "注：第 3 步去重前务必再 sort(a, cmpDfn) 一次，因为新加入的 LCA 打乱了原有顺序！", tone="amber", size=18.0)
    save_slide(s, 6, "vtree_adj_proof")

    # 07 P2495 problem statement
    s = make_slide(7, "02 · 母题一 P2495", "洛谷 P2495《消耗战》：虚树入门第一经典题")
    with s.group("s7-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 616, 420, "1", "题意与关键简化", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 560, [
            "一棵 n <= 250,000 点的带边权树，根为 1。",
            "m 组询问，每组给 k 个资源点（sum k <= 500,000）。",
            "目标：切断一些边，使所有资源点都无法到达根 1，",
            "求切断边权总和的最小值！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 148, 492, 444, 40, "典型特征：多组询问 + sum k <= 5e5", tone="sky", size=16.5)
        cy2 = card_with_badge(g, 704, 152, 512, 420, "2", "预处理神技：mn[u]", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s7-f1", r"\mathrm{mn}[u] = \min_{e \in \mathrm{path}(1 \to u)} w(e)", 724, cy2 + 22, 472, 84, size=20.0, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 732, cy2 + 126, 456, "从根 1 到任意点 u 的路径上，\n只需剪断最便宜的那 1 条边！\n\n虚树上根本不需要再存边权，\n直接用 mn[u] 代表切断 u 上方整条链的代价！", size=17.5, color=C.TEXT_SUB, leading=1.5)
    C.add_callout(s, "s7-call", 64, 598, 1152, 54, "树形 DP 转移瞬间退化成两行代码——关键点返回 mn[u]，普通点返回 min(mn[u], sum)！", tone="mint", size=18.0)
    save_slide(s, 7, "p2495_stmt")

    # 08 P2495 DP transition & used-only cleanup
    s = make_slide(8, "02 · 母题一 P2495", "虚树 DP 转移与“用完即清”防 TLE 铁律")
    with s.group("s8-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "两种节点的转移方程", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s8-f1", r"\mathrm{dp}(u) = \begin{cases} \mathrm{mn}[u], & u \text{ 是关键点} \\ \min(\mathrm{mn}[u],\; \sum_{v \in \mathrm{son}(u)} \mathrm{dp}(v)), & u \text{ 是普通点} \end{cases}", 84, cy + 16, 520, 128, size=18.0, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 92, cy + 166, 504, "直觉：如果 u 本身是关键点，必须切断它头顶那条边\n（mn[u]），下方子树顺带也全断开了，无需再管！", size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "多测清空铁律：绝不准写 memset！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "若每组询问都 memset(isKey) 或清空 1..n：",
            "总复杂度立刻退回 O(m * n) 直接 TLE！",
            "正确做法：在 dp(u) 退出前顺手写：",
            "vg[u].clear();   if (isKey[u]) isKey[u] = false;",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 740, 492, 380, 40, "只清理本轮访问过的虚树节点！", tone="mint", size=16.5)
    C.add_callout(s, "s8-call", 64, 598, 1152, 54, "顺便记得设 mn[1] = INF，确保根节点 1 不会被误判成“可切断头顶边”！", tone="amber", size=18.0)
    save_slide(s, 8, "p2495_dp_cleanup")

    # 09-12 P2495 code slides
    from common import P2495_CODE, add_code_slide
    add_code_slide(
        9, "02 · 母题一 P2495", "P2495 代码 (1/4)：预处理 dfn、倍增 LCA 与 mn[]", "p2495_code_1",
        P2495_CODE, "p2495.cpp", 18, 31, [19, 22, 23, 28],
        "一次 DFS 准备全部信息",
        [
            "dfn[u] 记录 DFS 入栈时间戳。",
            "fa[u][k] 预处理倍增 LCA 祖先。",
            "mn[e.to] = min(mn[u], e.w) 同步算好。",
        ],
        "注意：mn[1] 初值",
        "在 main() 中先设 mn[1] = INF（0x3f3f3f3f3f3f3f3f），保证根的儿子只取真实边权。",
        "如果用 ll 存权值，INF 一定要开 64 位版本！", "sky",
    )
    add_code_slide(
        10, "02 · 母题一 P2495", "P2495 代码 (2/4)：标准倍增 LCA", "p2495_code_2",
        P2495_CODE, "p2495.cpp", 32, 47, [36, 40, 43, 46],
        "复习要点",
        [
            "先对齐深度，再同步向上倍增跳。",
            "若 u == v 直接返回（祖先关系）。",
            "单次 LCA 耗时 O(log n)。",
        ],
        "加速小贴士",
        "若卡常，可将倍增 LCA 替换为欧拉序 ST 表（第 45 讲）或 HLD（第 55 讲），常数更小。",
        "对于 P2495，倍增 LCA 已足够轻松满分 AC。", "violet",
    )
    add_code_slide(
        11, "02 · 母题一 P2495", "P2495 代码 (3/4)：虚树 DP 与随手清空", "p2495_code_3",
        P2495_CODE, "p2495.cpp", 54, 66, [57, 58, 59, 61, 63, 65],
        "仅 12 行的极简 DP",
        [
            "递归累加全部虚树儿子代价 sum。",
            "立刻 vg[u].clear() 清空本轮边表！",
            "关键点清标记返 mn[u]，否则返 min(mn[u], sum)。",
        ],
        "为什么不用判 if (vg[u].empty())？",
        "因为若 u 是普通点且无儿子，sum=0，min(mn[u], 0) = 0；而虚树叶子必然都是关键点！",
        "实测已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 编译验证。", "mint",
    )
    add_code_slide(
        12, "02 · 母题一 P2495", "P2495 代码 (4/4)：二次排序无栈建虚树", "p2495_code_4",
        P2495_CODE, "p2495.cpp", 91, 106, [98, 100, 101, 102, 104, 105],
        "核心 6 行建树",
        [
            "L98：第 1 次按 dfn 排序。",
            "L100：补所有相邻两点的 LCA。",
            "L101–102：第 2 次排序 + 去重。",
            "L104–105：相邻求 LCA 连有向父子边。",
        ],
        "实测输出验证",
        "洛谷 P2495 官方样例 -> 输出 12, 32, 22（100% 精确匹配！）。",
        "背下这 6 行无栈建树，以后遇到任何虚树题都能 2 分钟写完！", "amber",
    )
