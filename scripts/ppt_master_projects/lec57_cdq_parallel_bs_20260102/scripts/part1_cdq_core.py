"""Part 1 (slides 01-11): CDQ divide-and-conquer core, dimension reduction & proof."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 57 讲",
        title_lines=["CDQ 分治与", "整体二分"],
        subtitle_en="CDQ Divide-and-Conquer & Parallel Binary Search",
        intro="高维离线降维双壁：用归并顺路打 BIT 消去一维，把 Q 次独立二分答案合并成一次分治！",
        tags=[("三维偏序降维", "sky"), ("CDQ 优化 DP", "violet"), ("整体二分神技", "mint")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "CDQ 核心：左半贡献顺路喂右半", size=19.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_card_in(g, 766, 198, 196, 114, tone="sky", radius=14)
        C.add_rich_text_in(g, 780, 214, 168, "左半 [l, mid]", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 780, 248, 168, "按 b 升序\na 值天然更小\nadd(c, w) → BIT", size=15.0, color=C.TEXT, align="center", leading=1.35)
        C.add_arrow_in(g, 966, 255, 988, 255, color=C.PRIMARY, width=2.8)
        C.add_card_in(g, 992, 198, 196, 114, tone="mint", radius=14)
        C.add_rich_text_in(g, 1006, 214, 168, "右半 [mid+1, r]", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 1006, 248, 168, "按 b 升序\n只查左半贡献\nask(c) → res", size=15.0, color=C.TEXT, align="center", leading=1.35)
        # Arrow down to BIT bar
        C.add_arrow_in(g, 864, 316, 940, 356, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 1090, 316, 1014, 356, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_card_in(g, 796, 362, 360, 74, tone="violet", radius=12)
        C.add_rich_text_in(g, 814, 376, 324, "树状数组 BIT 维护第三维 c", size=17.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 814, 404, 324, "算完逐项撤回：add(c, -w) 零 memset！", size=15.0, color=C.TEXT, align="center", leading=1.0)
        # Bottom pill
        C.add_card_in(g, 766, 456, 420, 120, tone="amber", radius=14)
        C.add_rich_text_in(g, 788, 474, 376, "一句话抓本质", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 780, 506, 392, "CDQ 切“下标 / 时间”，整体二分切“值域”\n两者都用分治替代昂贵的在线树套树！", size=15.0, color=C.TEXT, align="center", leading=1.35)
    M.save_slide(s, 1, "cover")


def _s02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "离线分治双雄：四大模块全景路线")
    cards = [
        ("1", "CDQ 分治核心", "sky", ["1D → 2D → 3D 逐步降维直觉", "分治递归树与左喂右不变量", "树状数组逐项撤回绝不 memset", "完全相同三元组必须先去重合并"]),
        ("2", "三维偏序与 CDQ-DP", "mint", ["洛谷 P3810 陌上花开完整代码", "中序 vs 后序遍历顺序铁律", "CDQ 解决带斜率/三维约束 DP", "主定理证明 O(n log^{2} n)"]),
        ("3", "整体二分核心", "violet", ["把 Q 次独立二分合并成一次分治", "solve(vl, vr, ql, qr) 事件拆分", "母题 P3527 陨石雨环形差分", "母题 P2617 动态区间第 k 小"]),
        ("4", "选型与避坑清单", "amber", ["CDQ vs 整体二分 vs 树套树 vs 主席树", "防溢出截断与值域负号边界", "严禁 memset 与漏算重复点", "考场 10 秒决策口诀"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s.group(f"s2-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=8)
    C.add_callout(s, "s2-call", 64, 600, 1152, 54, "离线题两大神器：CDQ 消一维偏序，整体二分并多询问二分！", tone="sky", size=18.5)
    M.save_slide(s, 2, "learning_map")


def _s03_dim_reduction() -> None:
    s = M.make_slide(3, "01 · 降维直觉", "偏序问题进化史：如何一步步消去维度？")
    cols = [
        ("1", "一维偏序", "a_{i} <= a_{j}", "直接 sort 排序\n复杂度 O(n log n)", "slate", "消第 1 维"),
        ("2", "二维偏序（逆序对）", "a_{i}<=a_{j} 且 b_{i}<=b_{j}", "sort 消 a，BIT 维护 b\n（或归并排序计数）", "sky", "消第 2 维"),
        ("3", "三维偏序", "a, b, c 三维全 <=", "sort 消 a → CDQ 归并消 b\n→ BIT 统计第三维 c！", "mint", "CDQ 登场！"),
    ]
    for i, (num, tit, cond, sol, tn, badge) in enumerate(cols):
        cx = 64 + i * 392
        with s.group(f"s3-c{i}", bounds=Rect(cx, 158, 368, 290)) as g:
            by = M.card_with_badge(g, cx, 158, 368, 290, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, cx + 24, by, 320, 36, cond, tone=tn, size=16.5)
            C.add_rich_text_in(g, cx + 24, by + 56, 320, sol, size=17.5, color=C.TEXT, align="center", leading=1.42)
            C.add_chip_in(g, cx + 88, 396, 192, 32, badge, tone=tn, size=15.0)
        if i < 2:
            C.add_arrow_in(s.group(f"s3-a{i}", bounds=Rect(cx + 370, 290, 20, 20)).__enter__() or None, cx + 370, 300, cx + 390, 300, color=C.PRIMARY, width=2.6) if False else None
    with s.group("s3-arrows", bounds=Rect(64, 286, 1152, 30)) as g:
        C.add_arrow_in(g, 434, 300, 454, 300, color=C.PRIMARY, width=2.8)
        C.add_arrow_in(g, 826, 300, 846, 300, color=C.TONES["mint"]["strong"], width=2.8)
    with s.group("s3-bot", bounds=Rect(64, 474, 1152, 108)) as g:
        C.add_card_in(g, 64, 474, 1152, 106, tone="violet", radius=14)
        C.add_rich_text_in(g, 92, 492, 1096, "CDQ 的本质：用“分治递归”替换掉外层数据结构！", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 526, 1096, "在线三维偏序需要树状数组套线段树（代码 180 行 + 大常数）；CDQ 离线只需 1 个归并 + 1 个 BIT（代码 90 行）！", size=17.5, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s3-call", 64, 600, 1152, 54, "每升一维只要套一层 CDQ 或一个 BIT：三维 = sort + CDQ + BIT，四维 = sort + CDQ + CDQ + BIT！", tone="sky", size=18.5)
    M.save_slide(s, 3, "dim_reduction")


def _s04_cdq_tree() -> None:
    s = M.make_slide(4, "01 · 递归结构", "CDQ 分治递归树：把所有跨界点对 (i, j) 一网打尽")
    with s.group("s4-tree", bounds=Rect(64, 154, 1152, 286)) as g:
        C.add_card_in(g, 64, 154, 1152, 286, tone="white", radius=16, accent_top=C.PRIMARY)
        # Level 0
        C.add_card_in(g, 480, 178, 320, 50, tone="sky", radius=10, border_w=1.8)
        C.add_rich_text_in(g, 480, 192, 320, "[1, 8]  跨界 1..4 → 5..8", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        # Level 1
        C.add_card_in(g, 200, 266, 260, 48, tone="mint", radius=10, border_w=1.6)
        C.add_rich_text_in(g, 200, 279, 260, "[1, 4]  1..2 → 3..4", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_card_in(g, 820, 266, 260, 48, tone="mint", radius=10, border_w=1.6)
        C.add_rich_text_in(g, 820, 279, 260, "[5, 8]  5..6 → 7..8", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 560, 230, 380, 264, color=C.PRIMARY, width=2.2)
        C.add_arrow_in(g, 720, 230, 900, 264, color=C.PRIMARY, width=2.2)
        # Level 2
        l2 = [(104, "[1, 2]"), (314, "[3, 4]"), (724, "[5, 6]"), (934, "[7, 8]")]
        parents = [330, 330, 950, 950]
        for i, (lx, lbl) in enumerate(l2):
            C.add_card_in(g, lx, 356, 200, 46, tone="violet", radius=10)
            C.add_rich_text_in(g, lx, 369, 200, lbl, size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
            C.add_arrow_in(g, parents[i], 316, lx + 100, 354, color=C.TONES["mint"]["strong"], width=2.0)
        C.add_rich_text_in(g, 92, 412, 1096, "每一对满足 i < j 的点对，都唯一对应一棵以 LCA 为节点的分治区间（i 在左半，j 在右半）！", size=17.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s4-3", bounds=Rect(64, 460, 1152, 122)) as g:
        items = [
            ("1", "左半内部", "sky", "由递归 cdq(l, mid) 解决"),
            ("2", "右半内部", "mint", "由递归 cdq(mid+1, r) 解决"),
            ("3", "跨过 mid", "amber", "合并时用双指针 + BIT 解决"),
        ]
        for i, (num, tit, tn, txt) in enumerate(items):
            cx = 64 + i * 392
            by = M.card_with_badge(g, cx, 460, 368, 120, num, tit, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=19.0)
            C.add_rich_text_in(g, cx + 22, by - 4, 324, txt, size=17.0, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s4-call", 64, 600, 1152, 54, "无重无漏！每对 (i, j) 恰在“第一次被 mid 分开”的那一层被统计一次！", tone="mint", size=18.5)
    M.save_slide(s, 4, "cdq_tree")


def _s05_invariant() -> None:
    s = M.make_slide(5, "01 · 核心不变量", "跨界合并时，为什么三维偏序条件自动全部满足？")
    cards = [
        ("a", "第一维 a：分治保证", "sky", "进入 cdq(l, r) 前已按 a 全局升序排列。\n所以左半任意 i 的 a[i] 一定 <= 右半任意 j 的 a[j]！"),
        ("b", "第二维 b：归并双指针", "mint", "递归返回后，左半和右半各自已按 b 升序。\n只要 q[i].b <= q[j].b，就把左边元素加入 BIT！"),
        ("c", "第三维 c：树状数组查", "violet", "查询右半元素 q[j] 时，BIT 里恰好装着\n“所有在左半且 b <= q[j].b”的点！\n直接 ask(q[j].c) 即得合法个数！"),
    ]
    for i, (num, tit, tn, txt) in enumerate(cards):
        cx = 64 + i * 392
        with s.group(f"s5-c{i}", bounds=Rect(cx, 160, 368, 300)) as g:
            by = M.card_with_badge(g, cx, 160, 368, 300, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, cx + 22, by + 12, 324, txt, size=17.5, color=C.TEXT, leading=1.48)
            C.add_chip_in(g, cx + 22, 404, 324, 34, "严格保持三条件同时成立", tone=tn, size=15.0)
    with s.group("s5-bot", bounds=Rect(64, 484, 1152, 96)) as g:
        C.add_card_in(g, 64, 484, 1152, 94, tone="amber", radius=14)
        C.add_rich_text_in(g, 92, 502, 1096, "致命顺序检查：合并结束前必须“按本轮左半修改逐项撤回”！", size=19.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 534, 1096, "for (int x = l; x <= mid; x++) add(q[x].c, -q[x].w);   ——   严禁 memset(tr, 0, sizeof(tr))！", size=17.0, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s5-call", 64, 600, 1152, 54, "三个维度分工极其优雅：sort 管 a，归并管 b，树状数组管 c，撤回管清空！", tone="sky", size=18.5)
    M.save_slide(s, 5, "cdq_invariant")


def _s06_merge_trace() -> None:
    s = M.make_slide(6, "01 · 逐步手推", "归并双指针 + BIT 实操跟踪（4 个元素跨界合并）")
    headers = ["步", "左指针 i (b, c, w)", "右指针 j (b, c)", "比较 q[i].b <= q[j].b", "动作", "BIT 中的 c"]
    rows = [
        ["初始", "L=[(1,3,1),(4,1,1)]", "R=[(2,3),(5,2)]", "—", "准备归并", "空"],
        ["1", "(1, 3, w=1)", "(2, 3)", "1 <= 2 (真)", "add(3, 1); i++", "{3: 1}"],
        ["2", "(4, 1, w=1)", "(2, 3)", "4 <= 2 (假)", "res[j] += ask(3)=1; j++", "{3: 1}"],
        ["3", "(4, 1, w=1)", "(5, 2)", "4 <= 5 (真)", "add(1, 1); i++", "{1: 1, 3: 1}"],
        ["4", "越界", "(5, 2)", "收尾右半", "res[j] += ask(2)=1; j++", "{1: 1, 3: 1}"],
    ]
    with s.group("s6-tbl", bounds=Rect(64, 158, 1152, 342)) as g:
        C.add_table_in(g, 64, 158, 1152, 330, headers, rows, [72, 224, 180, 214, 272, 190], header_size=18.0, cell_size=16.5, row_tones=["slate", "sky", "mint", "sky", "mint"])
    with s.group("s6-box", bounds=Rect(64, 514, 1152, 68)) as g:
        C.add_card_in(g, 64, 514, 1152, 66, tone="violet", radius=14)
        C.add_rich_text_in(g, 92, 534, 1096, "合并后别忘撤回：对左半每个点执行 add(3, -1), add(1, -1)，BIT 瞬间恢复全 0！", size=17.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
    C.add_callout(s, "s6-call", 64, 600, 1152, 54, "只有右半元素会累加 res；左半元素只负责往 BIT 里放贡献，绝不查 BIT！", tone="mint", size=18.5)
    M.save_slide(s, 6, "merge_trace")


def _s07_dedup_bug() -> None:
    s = M.make_slide(7, "01 · 必踩巨坑", "完全相同的三元组不去重，会直接漏算答案！")
    with s.group("s7-bad", bounds=Rect(64, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 64, 156, 562, 420, "×", "不去重：右半永远算不到左半", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_card_in(g, 92, by + 12, 226, 84, tone="pink", radius=12)
        C.add_rich_text_in(g, 104, by + 28, 202, "点 1 (左半)\n(2, 2, 2)", size=17.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.35)
        C.add_arrow_in(g, 324, by + 54, 358, by + 54, color=C.TONES["pink"]["strong"], width=2.4)
        C.add_card_in(g, 364, by + 12, 226, 84, tone="slate", radius=12)
        C.add_rich_text_in(g, 376, by + 28, 202, "点 2 (右半)\n(2, 2, 2)", size=17.0, bold=True, color=C.TEXT, align="center", leading=1.35)
        C.add_bullets_in(g, 92, by + 122, 506, [
            "点 1 确实满足 <= 点 2，所以点 2 能看到点 1",
            "但点 2 在右半，点 1 在左半：点 1 永远看不到点 2！",
            "题目要求 i != j 且三元组 <=，点 1 少算了 1 次！",
        ], size=17.0, bullet_color=C.TONES["pink"]["strong"], space_after=12)
    with s.group("s7-ok", bounds=Rect(654, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 654, 156, 562, 420, "√", "先去重合并权值 w：100% 严谨！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_card_in(g, 740, by + 12, 390, 84, tone="mint", radius=12)
        C.add_rich_text_in(g, 756, by + 28, 358, "合并为唯一点：(2, 2, 2, w = 2)", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_bullets_in(g, 682, by + 122, 506, [
            "完全相同的点合并为一个节点，权值 w 记出现次数",
            "CDQ 算完它的 res 后，内部互相还有 w - 1 个",
            "最终记入 ans[res + w - 1] += w，一个不漏！",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s7-call", 64, 600, 1152, 54, "记死：三维偏序只要允许重复元素，第一步必须排序去重并加上 w - 1！", tone="amber", size=18.5)
    M.save_slide(s, 7, "dedup_bug")


def _s08_cdq_complexity() -> None:
    s = M.make_slide(8, "01 · 复杂度证明", "CDQ 分治为何是 O(n log^{2} n) 且空间 O(n)？")
    rows = [
        ("1", "递归树深度仅 O(log n)", r"T(n) = 2T\!\left(\frac{n}{2}\right) + O(n \log n)", "sky"),
        ("2", "每层归并总长 n，每次操作 BIT", r"W_{\mathrm{level}} = n \cdot O(\log k) = O(n \log k)", "mint"),
        ("3", "乘上分治树总层数 O(log n)", r"T(n) = O(n \log n \cdot \log k) = O(n \log^{2} n)", "violet"),
        ("4", "只需全局数组 q, tmp, tr", r"S = O(n + k)", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s.group(f"s8-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s, f"s8-f{idx}", tex, 504, ry + 4, 692, 66, size=22.0, color=C.TEXT, align="center")
    with s.group("s8-tip", bounds=Rect(64, 520, 1152, 62)) as g:
        C.add_card_in(g, 64, 520, 1152, 60, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 537, 1096, "为什么比树套树快 5–10 倍？因为归并是连续内存顺序扫描，CPU 缓存命中率极高！", size=17.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s8-call", 64, 600, 1152, 54, "如果 k 值域高达 10^{9}，只需提前把第三维 c 离散化，空间立刻降到 O(n)！", tone="sky", size=18.5)
    M.save_slide(s, 8, "cdq_complexity")


def _s09_cdq_template_flow() -> None:
    s = M.make_slide(9, "01 · 模板骨架", "写对任意 CDQ 分治题的五步标准流程")
    steps = [
        ("1", "排序定第一维", "sky", "按 a, b, c 三关键字排序\n消除第一维偏序约束"),
        ("2", "去重合并权值", "mint", "相同三元组压成一个点\n权值 w 记重复次数"),
        ("3", "后序递归左右", "violet", "先 cdq(l, mid)\n再 cdq(mid+1, r)"),
        ("4", "双指针 + BIT", "amber", "按 b 归并，左进 BIT\n右查前缀和累加 res"),
        ("5", "逐项撤回回写", "pink", "左半 add(c, -w) 复原\ntmp 拷回原数组 q"),
    ]
    for i, (num, tit, tn, txt) in enumerate(steps):
        cx = 64 + i * 234
        with s.group(f"s9-s{i}", bounds=Rect(cx, 178, 214, 290)) as g:
            C.add_card_in(g, cx, 178, 214, 290, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 198, 178, num, f"步骤 {num}", tone=tn, r=18.0, num_size=16.5, title_size=17.0)
            C.add_rich_text_in(g, cx + 14, 250, 186, tit, size=19.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.2)
            C.add_rich_text_in(g, cx + 14, 304, 186, txt, size=16.0, color=C.TEXT, align="center", leading=1.45)
        if i < 4:
            with s.group(f"s9-a{i}", bounds=Rect(cx + 216, 310, 18, 20)) as g:
                C.add_arrow_in(g, cx + 216, 320, cx + 232, 320, color=C.PRIMARY, width=2.4)
    with s.group("s9-bot", bounds=Rect(64, 494, 1152, 86)) as g:
        C.add_card_in(g, 64, 494, 1152, 84, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 514, 1096, "记住一个核心变化：若用来做 CDQ 优化 DP，步骤 3 必须改成“中序遍历”！（后面 Part 2 详讲）", size=18.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
    C.add_callout(s, "s9-call", 64, 600, 1152, 54, "背下这 5 步框架，P3810 与一切三维偏序变题都能 10 分钟盲打 AC！", tone="mint", size=18.5)
    M.save_slide(s, 9, "cdq_flow")


def _s10_why_not_memset() -> None:
    s = M.make_slide(10, "01 · 性能死穴", "为什么 CDQ 清空 BIT 绝对不能写 memset？")
    with s.group("s10-l", bounds=Rect(64, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 64, 160, 562, 412, "×", "写 memset：直接退化 O(n^{2})！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, by + 16, 506, "递归树共有 n 个叶子与内部区间\n哪怕区间长度只有 2，memset 也要清满 2 × 10^{5} 格！", size=17.5, color=C.TEXT, leading=1.45)
        C.add_card_in(g, 92, 344, 506, 98, tone="pink", radius=12)
        C.add_rich_text_in(g, 112, 366, 466, "总清零次数 = O(n · k) 约 2 × 10^{10}", size=19.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 112, 402, 466, "运行时间：直接 TLE 爆炸！", size=16.5, color=C.TEXT, align="center", leading=1.0)
    with s.group("s10-r", bounds=Rect(654, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 654, 160, 562, 412, "√", "逐项撤回：严格保持 O(n log^{2} n)", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, by + 16, 506, "本轮只往 BIT 里放进了左半 (mid - l + 1) 个点\n结束时原路执行 add(q[x].c, -q[x].w) 即可！", size=17.5, color=C.TEXT, leading=1.45)
        C.add_card_in(g, 682, 344, 506, 98, tone="mint", radius=12)
        C.add_rich_text_in(g, 702, 366, 466, "总撤回次数 = O(n log n · log k)", size=19.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 702, 402, 466, "如果维护 max（不可减）：直接清 tr[i] = 0", size=16.5, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s10-call", 64, 600, 1152, 54, "黄金铁律：在一切分治算法中，只撤销自己修改过的节点，绝不 memset 全局数组！", tone="amber", size=18.5)
    M.save_slide(s, 10, "why_not_memset")


def _s11_p3810_stmt() -> None:
    s = M.make_slide(11, "01 · 母题 P3810", "洛谷 P3810《陌上花开》：三维偏序经典模板")
    with s.group("s11-stmt", bounds=Rect(64, 154, 1152, 184)) as g:
        C.add_card_in(g, 64, 154, 1152, 182, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "题意精简（n <= 10^{5}，k <= 2 × 10^{5}）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 208, 1096, [
            "有 n 朵花，每朵有三个属性 (a_{i}, b_{i}, c_{i})，值域在 [1, k]",
            "定义 f(i) = 满足 j != i 且 a_{j} <= a_{i}, b_{j} <= b_{i}, c_{j} <= c_{i} 的花朵数量",
            "对于每个 d = 0, 1, ..., n - 1，输出有多少朵花满足 f(i) == d",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=9)
    with s.group("s11-ex", bounds=Rect(64, 360, 1152, 218)) as g:
        C.add_card_in(g, 64, 360, 1152, 216, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 380, 1096, "输出数组 ans[0..n-1] 的统计公式", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        C.add_card_in(g, 110, 422, 1060, 74, tone="mint", radius=12)
        C.add_rich_text_in(g, 136, 444, 1008, "for (int i = 1; i <= m; i++)   ans[q[i].res + q[i].w - 1] += q[i].w;", size=19.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 110, 514, 1060, "解释：这组相同的花共有 w 朵，每朵花的 f(i) 都等于“严格在它前面的 res 朵” + “同组其余 w - 1 朵”！", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s11-call", 64, 600, 1152, 54, "接下来 Part 2 逐行拆解 P3810 完整 AC 代码，再升级到 CDQ 优化 DP！", tone="sky", size=18.5)
    M.save_slide(s, 11, "p3810_stmt")


def build_part1() -> None:
    _s01_cover()
    _s02_map()
    _s03_dim_reduction()
    _s04_cdq_tree()
    _s05_invariant()
    _s06_merge_trace()
    _s07_dedup_bug()
    _s08_cdq_complexity()
    _s09_cdq_template_flow()
    _s10_why_not_memset()
    _s11_p3810_stmt()
