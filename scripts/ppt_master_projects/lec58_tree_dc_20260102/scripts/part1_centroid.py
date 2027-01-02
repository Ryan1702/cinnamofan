"""Part 1 (slides 01-10): Tree centroid intuition, depth proof & totSz bug."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 58 讲",
        title_lines=["树分治：点分治、", "点分树与边分治"],
        subtitle_en="Centroid Decomposition, Centroid Tree & Edge D&C",
        intro="把序列分治搬到树上！每次找“重心”切一刀，最大碎片至少减半，树高稳稳压在 O(log n)。",
        tags=[("静态点分治", "sky"), ("动态点分树", "violet"), ("边分治三度化", "mint")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "9 点树：重心 1 切出 3 棵平衡子树", size=19.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        nodes, edges = M.demo_tree(796, 200, 360, 232)
        C.draw_graph_in(g, nodes, edges, r=20.0, size=16.0)
        C.add_chip_in(g, 774, 434, 126, 28, "子树2: 3点", tone="sky", size=14.0)
        C.add_chip_in(g, 912, 434, 126, 28, "子树3: 2点", tone="mint", size=14.0)
        C.add_chip_in(g, 1050, 434, 126, 28, "子树4: 3点", tone="violet", size=14.0)
        C.add_card_in(g, 766, 476, 420, 96, tone="amber", radius=14)
        C.add_rich_text_in(g, 788, 492, 376, "最大子树 = 3 <= 9 / 2", size=18.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 788, 526, 376, "每切一刀规模减半 → 总层数仅 O(log n)！", size=15.5, color=C.TEXT, align="center", leading=1.0)
    M.save_slide(s, 1, "cover")


def _s02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "树分治三大神技全景路线")
    cards = [
        ("1", "树的重心与层数证明", "sky", ["序列切中点 vs 树上切重心", "最大连通块 <= n / 2 的存在性", "9 节点 getRoot 逐步手推", "totSz 必用当前块大小的血泪坑"]),
        ("2", "静态点分治两大法门", "mint", ["法门 A：逐子树桶匹配 (P3806)", "法门 B：容斥减同子树 (P4178)", "双指针 O(n log n) 统计 <= k", "prec 数组精确清空绝不 memset"]),
        ("3", "动态点分树 (震波)", "violet", ["原树与点分树双图对比", "O(1) 欧拉序 ST 表求距离", "双树状数组 T1 / T2 容斥", "洛谷 P6329 完整 AC 代码"]),
        ("4", "边分治三度化直觉", "amber", ["为什么菊花图会卡死普通边分治", "加 0 权虚点把度数压到 <= 3", "保证每刀切出 [1/3, 2/3] 平衡", "四大树上算法横向选型表"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s.group(f"s2-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=8)
    C.add_callout(s, "s2-call", 64, 600, 1152, 54, "核心直觉：树上任意一条路径，都唯一属于“第一次被重心劈开”的那一层！", tone="sky", size=18.5)
    M.save_slide(s, 2, "learning_map")


def _s03_analogy() -> None:
    s = M.make_slide(3, "01 · 核心直觉", "序列分治切“中点”，树上分治切“重心”！")
    with s.group("s3-l", bounds=Rect(64, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 64, 160, 562, 412, "1", "序列分治：每次切 mid", tone="sky", accent_top=C.PRIMARY)
        for i in range(1, 8):
            cx = 98 + (i - 1) * 72
            is_mid = i == 4
            g.rect(cx, 250, 62, 54, fill="#FFFBEB" if is_mid else "#EBF4FF", stroke=C.TONES["amber"]["strong"] if is_mid else C.PRIMARY, stroke_width=2.2 if is_mid else 1.4, rx=10)
            C.add_rich_text_in(g, cx, 266, 62, str(i), size=18.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 118, 326, 174, 30, "左半: 3 点", tone="sky", size=15.0)
        C.add_chip_in(g, 396, 326, 174, 30, "右半: 3 点", tone="sky", size=15.0)
        C.add_bullets_in(g, 92, 384, 506, [
            "每切一刀，左右规模都 <= n / 2",
            "分治递归树高严格 O(log n)",
            "路径统计：只算“跨过 mid”的区间！",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=12)
    with s.group("s3-r", bounds=Rect(654, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 654, 160, 562, 412, "2", "树上分治：每次切重心 rt", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes, edges = M.demo_tree(730, 218, 410, 152)
        C.draw_graph_in(g, nodes, edges, r=16.0, size=14.0)
        C.add_bullets_in(g, 682, 384, 506, [
            "删除重心 rt 后，每棵子树点数 <= n / 2",
            "分治递归树高同样严格 O(log n)！",
            "路径统计：只算“经过重心 rt”的路径！",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s3-call", 64, 600, 1152, 54, "为什么不能随便选个根？在一条链上随便选端头，层数会退化成 O(n)！", tone="amber", size=18.5)
    M.save_slide(s, 3, "seq_vs_tree")


def _s04_centroid_proof() -> None:
    s = M.make_slide(4, "01 · 重心定理", "为什么任意树必存在重心，且树高 <= ceil(log2 n)？")
    rows = [
        ("1", "定义点 u 的最大连通块大小", r"\mathrm{mx}[u] = \max\!\left(\max_{v \in \mathrm{son}(u)} \mathrm{siz}[v],\; \mathrm{totSz} - \mathrm{siz}[u]\right)", "sky"),
        ("2", "取 mx[u] 最小的点作重心 rt", r"\mathrm{mx}[\mathrm{rt}] \le \left\lfloor \frac{\mathrm{totSz}}{2} \right\rfloor", "mint"),
        ("3", "每递归一层，规模至少减半", r"\mathrm{sz}_{\mathrm{next}} \le \frac{\mathrm{sz}_{\mathrm{cur}}}{2}", "violet"),
        ("4", "总层数与总访问节点数上界", r"\mathrm{depth} \le \lceil \log_2 n \rceil, \quad W_{\mathrm{total}} = O(n \log n)", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s.group(f"s4-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s, f"s4-f{idx}", tex, 504, ry + 4, 692, 66, size=22.0, color=C.TEXT, align="center")
    with s.group("s4-tip", bounds=Rect(64, 520, 1152, 62)) as g:
        C.add_card_in(g, 64, 520, 1152, 60, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 537, 1096, "反证直觉：若 u 的某棵子树 v 大小 > n/2，往 v 走一步，最大连通块只会变得更小！", size=17.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s4-call", 64, 600, 1152, 54, "哪怕整棵树是 10^{5} 个点的长链，点分治也最多切 17 层！", tone="mint", size=18.5)
    M.save_slide(s, 4, "centroid_proof")


def _s05_getroot_trace() -> None:
    s = M.make_slide(5, "01 · 逐步手推", "9 点树找重心：每个节点的 siz 与 mx 一览")
    headers = ["节点 u", "子树 siz[u]", "各儿子子树大小", "上方连通块 totSz - siz[u]", "最大块 mx[u]", "是否重心"]
    rows = [
        ["1", "9", "3, 2, 3", "9 - 9 = 0", "3", "是！(最优)"],
        ["2", "3", "1, 1", "9 - 3 = 6", "6", "否"],
        ["3", "2", "1", "9 - 2 = 7", "7", "否"],
        ["4", "3", "1, 1", "9 - 3 = 6", "6", "否"],
        ["5..9", "1", "无 (叶子)", "9 - 1 = 8", "8", "否"],
    ]
    with s.group("s5-tbl", bounds=Rect(64, 158, 1152, 336)) as g:
        C.add_table_in(g, 64, 158, 1152, 324, headers, rows, [120, 140, 220, 292, 180, 200], header_size=18.0, cell_size=17.5, row_tones=["mint", "white", "slate", "white", "slate"])
    with s.group("s5-box", bounds=Rect(64, 508, 1152, 72)) as g:
        C.add_card_in(g, 64, 508, 1152, 70, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 528, 1096, "小结论：一棵树的重心要么唯一，要么恰好有 2 个（而且这两个重心必然直接相连！）。", size=18.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
    C.add_callout(s, "s5-call", 64, 600, 1152, 54, "getRoot 返回前必须用 vis[v] 屏蔽已删掉的重心，防止穿越到旧连通块！", tone="sky", size=18.5)
    M.save_slide(s, 5, "getroot_trace")


def _s06_totsz_bug() -> None:
    s = M.make_slide(6, "01 · 血泪巨坑", "为什么 totSz 错写成全局 n 会卡成 O(n^{2})？")
    with s.group("s6-bad", bounds=Rect(64, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 64, 160, 562, 412, "×", "错用全局 n：上方大小严重虚高！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, by + 16, 506, "假设全局 n = 1000，当前小连通块只有 10 个点：", size=17.0, color=C.TEXT_SUB, leading=1.0)
        C.add_card_in(g, 92, 276, 506, 98, tone="pink", radius=12)
        C.add_rich_text_in(g, 112, 298, 466, "mx[u] = max(..., 1000 - siz[u]) 永远 ~990", size=18.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 112, 334, 466, "算法几乎随便选了最边上的叶子当重心！", size=16.5, color=C.TEXT, align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 408, 506, "后果：分治树退化成一条链，在链上直接 O(n^{2}) TLE！", size=17.5, bold=True, color=C.TONES["pink"]["text"], leading=1.4)
    with s.group("s6-ok", bounds=Rect(654, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 654, 160, 562, 412, "√", "正确写法：每次重设 totSz = siz[v]", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, by + 16, 506, "进入儿子 v 的连通块前，先更新当前块大小：", size=17.0, color=C.TEXT_SUB, leading=1.0)
        C.add_card_in(g, 682, 276, 506, 98, tone="mint", radius=12)
        C.add_rich_text_in(g, 702, 298, 466, "totSz = siz[v];  rt = 0;  getRoot(v, 0);", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 702, 334, 466, "并且别忘 rt = 0！否则旧重心 mx 更小会卡死", size=16.5, color=C.TEXT, align="center", leading=1.0)
        C.add_rich_text_in(g, 682, 408, 506, "更严谨提醒：某些写法里 siz[v] 可能偏大（若是父方向），再跑一次 dfs 或直接记实际 siz。", size=17.0, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s6-call", 64, 600, 1152, 54, "黄金三连：totSz = siz[v];  rt = 0;  getRoot(v, 0); —— 缺一行就 WA/TLE！", tone="amber", size=18.5)
    M.save_slide(s, 6, "totsz_bug")


def _s07_path_split() -> None:
    s = M.make_slide(7, "01 · 路径分类", "点分治把树上所有路径切成互不重叠的两类")
    with s.group("s7-diag", bounds=Rect(64, 160, 1152, 240)) as g:
        C.add_card_in(g, 64, 160, 1152, 240, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_card_in(g, 110, 214, 480, 134, tone="mint", radius=14)
        C.add_rich_text_in(g, 132, 234, 436, "第 1 类：经过当前重心 rt", size=20.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 132, 272, 436, "包含两类合法拼法：\n① rt 到某个点的单链（dist = d[x]）\n② 不同子树两点的拼接（d[x] + d[y]）", size=16.5, color=C.TEXT, align="center", leading=1.38)
        C.add_card_in(g, 690, 214, 480, 134, tone="sky", radius=14)
        C.add_rich_text_in(g, 712, 234, 436, "第 2 类：完全留在某棵子树内", size=20.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 712, 272, 436, "不经过重心 rt\n标记 vis[rt] = 1 永久删除 rt\n递归去各子树解决！", size=16.5, color=C.TEXT, align="center", leading=1.38)
    with s.group("s7-bot", bounds=Rect(64, 424, 1152, 156)) as g:
        C.add_card_in(g, 64, 424, 1152, 154, tone="pink", radius=14)
        C.add_rich_text_in(g, 92, 446, 1096, "绝对禁止的重复计数错误：同一棵子树内的两点 (x, y)！", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 484, 1096, "x → rt → y 会把 rt 到二者 LCA 那段边来回走两遍，根本不是简单路径！\n所以必须用“逐子树桶匹配”或“容斥法”把同子树对彻底剔除！", size=17.5, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s7-call", 64, 600, 1152, 54, "接下来 Part 2 对比两种最经典的去重统计法：P3806 桶匹配 vs P4178 容斥！", tone="sky", size=18.5)
    M.save_slide(s, 7, "path_split")


def _s08_s09_s10_methods() -> None:
    s1 = M.make_slide(8, "02 · 两大法门", "法门 A（桶匹配）vs 法门 B（容斥双指针）")
    with s1.group("s8-l", bounds=Rect(64, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 64, 160, 562, 412, "A", "逐子树桶匹配（代表题 P3806）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, by + 12, 506, [
            "初始只往桶 exist[] 放入距离 0（重心自己）",
            "每遍历一棵新子树 v：",
            "  ① 先拿 dist[i] 去查旧桶 exist[k - dist[i]]",
            "  ② 全部查完后，再把 dist[i] 放入 exist[]",
            "优点：100% 不碰同子树对，适合查“是否 == k”",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=12)
        C.add_chip_in(g, 92, 508, 280, 34, "rec[] 记录放入值，精准清零", tone="sky", size=15.0)
    with s1.group("s8-r", bounds=Rect(654, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 654, 160, 562, 412, "B", "容斥减同子树（代表题 P4178）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 682, by + 12, 506, [
            "calc(u, initD)：求子树内任意两点距离和 <= k",
            "先加整棵树：ans += calc(rt, 0)",
            "再减每棵儿子子树多算的：ans -= calc(v, w)",
            "排序 dist[] 后用双指针 l, r 一次扫描",
            "优点：代码极短，适合统计“<= k 的对数”",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=12)
        C.add_chip_in(g, 682, 508, 280, 34, "无需大桶数组，不惧超大边权", tone="mint", size=15.0)
    C.add_callout(s1, "s8-call", 64, 600, 1152, 54, "问“存不存在 == k”用桶匹配；问“有多少 <= k”用容斥 + 排序双指针！", tone="mint", size=18.5)
    M.save_slide(s1, 8, "two_methods")

    s2 = M.make_slide(9, "02 · 桶匹配图解", "P3806：先查旧桶、再入新桶，天然杜绝同子树！")
    with s2.group("s9-diag", bounds=Rect(64, 166, 1152, 340)) as g:
        C.add_card_in(g, 64, 166, 1152, 340, tone="white", radius=16, accent_top=C.PRIMARY)
        stages = [
            ("初始", "exist = {0}", "只有重心自己", "slate"),
            ("扫子树 2", "查 {k - d} → 再存", "exist = {0, d2, d5, d6}", "sky"),
            ("扫子树 3", "只跟子树 2 配对！", "exist = {0..d7}", "mint"),
            ("扫子树 4", "只跟子树 2, 3 配对！", "结束按 rec 清空", "violet"),
        ]
        for i, (t1, t2, t3, tn) in enumerate(stages):
            cx = 94 + i * 280
            C.add_card_in(g, cx, 218, 250, 178, tone=tn, radius=14)
            C.add_rich_text_in(g, cx + 12, 238, 226, t1, size=19.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 12, 282, 226, t2, size=16.0, bold=True, color=C.TEXT, align="center", leading=1.3)
            C.add_chip_in(g, cx + 14, 340, 222, 32, t3, tone=tn, size=14.0)
            if i < 3:
                C.add_arrow_in(g, cx + 254, 307, cx + 276, 307, color=C.PRIMARY, width=2.4)
        C.add_rich_text_in(g, 92, 434, 1096, "关键：exist[0] = true 保证“单链（重心到子树某点距离恰等于 k）”也能一次命中！", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s2, "s9-call", 64, 600, 1152, 54, "绝对不能边 dfs 子树边更新 exist[]，必须整棵子树查完再统一入桶！", tone="amber", size=18.5)
    M.save_slide(s2, 9, "bucket_visual")

    s3 = M.make_slide(10, "02 · 容斥图解", "P4178 为什么 ans -= calc(v, w) 刚好减干净？")
    C.add_formula(s3, "s10-f1", r"\mathrm{ans}(u) = \mathrm{calc}(u, 0) - \sum_{v \in \mathrm{son}(u)} \mathrm{calc}(v, w_{u,v})", 64, 162, 1152, 96, size=24.0, color=C.TEXT)
    with s3.group("s10-cards", bounds=Rect(64, 282, 1152, 294)) as g:
        C.add_card_in(g, 64, 282, 562, 292, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 304, 506, "对同一子树 v 内的两点 (x, y)", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 344, 506, "在 calc(u, 0) 中它们凑出的假距离是：\n  (d(x, v) + w) + (d(y, v) + w)\n在 calc(v, w) 中它们凑出的距离恰好一模一样！\n一加一减，误差瞬间归零！", size=17.0, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 92, 514, 290, 34, "同子树假贡献：+1 与 -1 抵消", tone="mint", size=15.0)
        C.add_card_in(g, 654, 282, 562, 292, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 682, 304, 506, "对不同子树的合法两点 (x, y)", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 682, 344, 506, "在 calc(u, 0) 中它们被正确统计了 1 次。\n它们不可能同时落在同一个儿子子树 v 内，\n所以后面任何 calc(v, w) 都绝不会减去它们！", size=17.0, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 682, 514, 290, 34, "合法跨子树：精确保留 1 次", tone="sky", size=15.0)
    C.add_callout(s3, "s10-call", 64, 600, 1152, 54, "数学之美：把“带初始偏移 initD”传进去，一个函数同时干加和减两件事！", tone="sky", size=18.5)
    M.save_slide(s3, 10, "incl_excl_visual")


def build_part1() -> None:
    _s01_cover()
    _s02_map()
    _s03_analogy()
    _s04_centroid_proof()
    _s05_getroot_trace()
    _s06_totsz_bug()
    _s07_path_split()
    _s08_s09_s10_methods()
