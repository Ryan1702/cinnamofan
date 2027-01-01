"""Part 1 (Slides 1–16): Cover, Map, Weight SegTree Intuition, kth Descent & P1168."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _weight_nodes_sample(ox: float, oy: float, w: float, *, hl: set | None = None, vals: dict | None = None, gap_y: float = 82.0, nw: float = 84.0, nh: float = 48.0) -> tuple[dict, list]:
    hl = hl or set()
    vals = vals or {"1": "4", "2": "1", "3": "3", "4": "1", "5": "0", "6": "2", "7": "1"}
    r1y, r2y, r3y = oy + nh / 2.0, oy + nh / 2.0 + gap_y, oy + nh / 2.0 + 2 * gap_y
    cx = ox + w / 2.0
    dx2 = w * 0.25
    dx3 = w * 0.125
    specs = {
        "1": (cx, r1y, "[1,4]", "1"),
        "2": (cx - dx2, r2y, "[1,2]", "2"),
        "3": (cx + dx2, r2y, "[3,4]", "3"),
        "4": (cx - dx2 - dx3, r3y, "v=1", "4"),
        "5": (cx - dx2 + dx3, r3y, "v=2", "5"),
        "6": (cx + dx2 - dx3, r3y, "v=3", "6"),
        "7": (cx + dx2 + dx3, r3y, "v=4", "7"),
    }
    nodes = {}
    for k, (x, y, sub, _) in specs.items():
        tn = "mint" if k in hl else ("sky" if k == "1" and not hl else "white")
        nodes[k] = (x, y, nw, nh, f"cnt={vals[k]}", sub, tn)
    pairs = [("1", "2"), ("1", "3"), ("2", "4"), ("2", "5"), ("3", "6"), ("3", "7")]
    edges = []
    for u, v in pairs:
        is_hl = u in hl and v in hl
        edges.append((u, v, "#10B981" if is_hl else "#B9D7FA", 3.2 if is_hl else 2.0, is_hl, None))
    return nodes, edges


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 36 讲",
        title_lines=["权值线段树、动态开点", "与线段树二分"],
        subtitle_en="Weight SegTree, Dynamic & In-Tree BSearch",
        intro="从「按位置存数」转向「按值域计数」，按需开辟节点池：\n第 k 小、动态平衡树操作、O(log n) 线段树二分一次通关。",
        tags=[("权值线段树", "sky"), ("动态开点", "violet"), ("线段树二分", "mint")],
        title_size=50.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "核心结构预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 246, tone="white", radius=14, border_w=1.2)
    nodes, edges = _weight_nodes_sample(774, 210, 404, hl={"1", "3", "6"}, gap_y=66.0, nw=86.0, nh=46.0)
    M.draw_tree_nodes(pv, nodes, edges, val_size=16.0, sub_size=16.0)
    C.add_rich_text_in(pv, 776, 406, 400, "查询第 3 小：左子树 cnt=1 < 3 → 右钻找第 2 小", size=16.0, color="#047857", bold=True, align="center", leading=1.0)
    C.add_card_in(pv, 764, 456, 424, 52, tone="violet", radius=12, border_w=1.2)
    C.add_rich_text_in(pv, 780, 456, 392, "动态开点空间：q log V  (远小于 4V)", size=17.0, color="#6D28D9", bold=True, align="center", valign="middle", box_h=52, leading=1.0)
    for i, (lbl, tn) in enumerate([("P1168 中位数", "sky"), ("P3369 六操作", "violet"), ("最左 ≥ x", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "本讲三大核心武器与三大配套母题")
    with s.group("s2-cards", bounds=Rect(64, 146, 1152, 224)) as g:
        specs = [
            ("tabler-outline/binary-tree", "主线一 · 权值线段树", "sky",
             ["下标换成**数值**，节点存**频次**", "区间求和 = 值域 `[L, R]` 内个数", "离散化衔接第 05 讲"]),
            ("tabler-outline/layers-linked", "主线二 · 动态开点", "violet",
             ["值域达 `10^{9}` 时绝不开 `4V`", "节点池 `ls / rs / tot` 按需生长", "偏移量 `OFF` 避开负数死循环"]),
            ("tabler-outline/bolt", "主线三 · 线段树二分", "mint",
             ["把外层二分融进递归左右判断", "复杂度 `O(log^{2} n)` → `O(log n)`", "单次定位最左满足 `>= x` 位置"]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 146, cw, 224, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 162, cw - 40, ic, tt, tone=tn, title_size=22.0)
            C.add_bullets_in(g, x + 20, by + 6, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=10)
    with s.group("s2-table", bounds=Rect(64, 390, 1152, 198)) as g:
        C.add_table_in(
            g, 64, 390, 1152, 198,
            headers=["配套母题", "核心数据结构", "关键技巧与边界", "复杂度"],
            rows=[
                ["洛谷 P1168《中位数》", "离散化 + 权值线段树", "奇数前缀第 `(i+1)/2` 小", "O(n log n)"],
                ["洛谷 P3369《普通平衡树》", "动态开点权值线段树", "OFF = 10000001，6 操作全覆盖", "O(q log V)"],
                ["区间首个 ≥ x 下标查询", "最大值线段树上二分", "mx[u] < x 剪枝 + 优先左子树", "O(q log n)"],
            ],
            col_widths=[2.7, 2.5, 3.25, 1.55],
            header_size=18.5,
            cell_size=18.0,
            aligns=["start", "center", "start", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    C.add_callout(s, "s2-call", 64, 604, 1152, 54, "学习目标：不用手写平衡树，仅凭线段树三大变形即可拿下 90% 名次 / 阈值查询题。", tone="sky", size=19.0)
    M.save_slide(s, 2, "map")


def slide_03_why_pos_fails() -> None:
    s = M.make_slide(3, "02 · 破局直觉", "当查询变成「第 k 小」，普通线段树为什么卡住？")
    with s.group("s3-left", bounds=Rect(64, 148, 560, 428)) as g:
        C.add_card_in(g, 64, 148, 560, 428, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 166, 232, 34, "普通位置线段树（第 16 讲）", tone="pink", size=16.0)
        C.add_array_strip_in(g, 88, 250, ["5", "2", "8", "5", "1", "9"], indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]", "a[6]"], cell_w=76, cell_h=52, gap=10, center_in=(84, 520))
        C.add_bullets_in(g, 88, 338, 512, [
            "节点 `[l, r]` 管的是**下标范围**（第 1 到第 6 个）",
            "能快查区间和、区间最大/最小值",
            "但想问「所有数里**第 3 小**是谁？」→ 毫无头绪！",
            "若每次排序：单次 `O(n log n)`，`n = 10^{5}` 直接 TLE",
        ], size=19.0, bullet_color="#E86CA0", space_after=14)
    with s.group("s3-right", bounds=Rect(656, 148, 560, 428)) as g:
        C.add_card_in(g, 656, 148, 560, 428, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 166, 232, 34, "思路翻转：按「值域」建树", tone="mint", size=16.0)
        C.add_array_strip_in(g, 680, 250, ["1", "1", "0", "0", "2", "0"], indices=["v=1", "v=2", "v=3", "v=4", "v=5", "v=6"], cell_w=76, cell_h=52, gap=10, tones=["mint", "mint", "white", "white", "sky", "white"], center_in=(676, 520))
        C.add_bullets_in(g, 680, 338, 512, [
            "数组下标改成**数值 `v`**，格子里存 `v` **出现的次数**",
            "本质就是给**频次桶数组 `cnt[]`** 套上一棵线段树",
            "节点 `[l, r]` 的值 = 落在 `[l, r]` 内的元素总个数",
            "查第 `k` 小 = 在桶前缀和上顺着树往下二分！",
        ], size=19.0, bullet_color="#10B981", space_after=14)
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "核心翻转：普通线段树 = 维护原数组 `a[i]`；权值线段树 = 维护计数桶 `cnt[val]`。", tone="mint", size=19.5)
    M.save_slide(s, 3, "why_pos_fails")


def slide_04_bucket_to_tree() -> None:
    s = M.make_slide(4, "02 · 破局直觉", "从「值域桶」升级为「权值线段树」")
    with s.group("s4-top", bounds=Rect(64, 146, 1152, 142)) as g:
        C.add_card_in(g, 64, 146, 1152, 142, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 160, 1080, "示例集合 S = {1, 3, 3, 4}（共 4 个数，值域为 1..4）", size=20.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_array_strip_in(g, 110, 216, ["1", "0", "2", "1"], indices=["v=1", "v=2", "v=3", "v=4"], tones=["sky", "white", "violet", "mint"], cell_w=108, cell_h=48, gap=24, center_in=(90, 520))
        C.add_arrow_in(g, 650, 240, 720, 240, color=C.PRIMARY, width=3.0)
        C.add_rich_text_in(g, 740, 200, 444, "桶数组只能 `O(V)` 扫前缀求第 `k` 小\n加一层线段树：单点改 / 区间查 / 第 `k` 小全为 **`O(log V)`**！", size=17.5, color=C.TEXT_SUB, leading=1.32)
    with s.group("s4-tree", bounds=Rect(64, 304, 1152, 280)) as g:
        C.add_card_in(g, 64, 304, 1152, 280, tone="white", radius=16)
        C.add_chip_in(g, 88, 318, 194, 32, "对应的权值线段树", tone="sky", size=16.0)
        nodes, edges = _weight_nodes_sample(220, 330, 840, gap_y=74.0, nw=92.0, nh=46.0)
        M.draw_tree_nodes(g, nodes, edges, val_size=17.5, sub_size=16.0)
        C.add_rich_text_in(g, 90, 544, 1100, "每个父节点都满足：`cnt[u] = cnt[u << 1] + cnt[u << 1 | 1]`（区间内总元素个数）", size=18.0, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s4-call", 64, 600, 1152, 56, "小技巧：若需「插入一个数 x」→ 对位置 `x` 加 `1`；「删除一个数 x」→ 对位置 `x` 减 `1`。", tone="sky", size=19.0)
    M.save_slide(s, 4, "bucket_to_tree")


def slide_05_pos_vs_weight() -> None:
    s = M.make_slide(5, "03 · 结构对比", "一张表彻底分清：位置线段树 vs 权值线段树")
    with s.group("s5-tbl", bounds=Rect(64, 150, 1152, 310)) as g:
        C.add_table_in(
            g, 64, 150, 1152, 310,
            headers=["对比维度", "位置线段树（第 16 讲）", "权值线段树（本讲）"],
            rows=[
                ["数组下标含义", "元素在序列里的位置 `i 在 [1, n]`", "元素自身的数值 `v 在 [1, V]`"],
                ["叶子节点存什么", "原数组的值 `a[i]`", "数值 `v` 在当前集合的出现次数 `cnt[v]`"],
                ["区间 `[l, r]` 含义", "序列下标区间 `l..r` 的聚合值", "数值落在 `[l, r]` 内的元素总个数"],
                ["最拿手的查询", "区间和、区间最值、区间修改", "排名、第 `k` 小、前驱、后继"],
                ["值域太大怎么办", "通常 `n ≤ 2×10^{5}` 无需处理", "离线离散化 或 在线动态开点"],
            ],
            col_widths=[2.2, 3.8, 4.0],
            header_size=19.0,
            cell_size=18.5,
            aligns=["center", "start", "start"],
            row_tones=["white", "sky", "white", "mint", "violet"],
        )
    with s.group("s5-bottom", bounds=Rect(64, 480, 1152, 102)) as g:
        C.add_card_in(g, 64, 480, 560, 102, tone="sky", radius=14, border_w=1.3)
        C.add_rich_text_in(g, 88, 496, 512, "口诀一 · 问位置关系", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 88, 528, 512, "「下标 `l` 到 `r` 的和/最值」→ 用位置线段树", size=18.0, color=C.TEXT, leading=1.2)
        C.add_card_in(g, 656, 480, 560, 102, tone="mint", radius=14, border_w=1.3)
        C.add_rich_text_in(g, 680, 496, 512, "口诀二 · 问大小排名", size=19.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 680, 528, 512, "「集合里小于 `x` 的个数 / 第 `k` 小」→ 用权值线段树", size=18.0, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s5-call", 64, 600, 1152, 56, "二者代码几乎完全同源！唯一变化是：你决定拿「位置」还是「数值」作为线段树的坐标轴。", tone="violet", size=19.0)
    M.save_slide(s, 5, "pos_vs_weight")


def slide_06_discretize() -> None:
    s = M.make_slide(6, "03 · 核心技巧", "离线预处理：离散化把 10^{9} 压缩到 1..m")
    with s.group("s6-flow", bounds=Rect(64, 150, 1152, 232)) as g:
        C.add_card_in(g, 64, 150, 1152, 232, tone="white", radius=16)
        C.add_chip_in(g, 88, 166, 200, 32, "离散化三步流水线", tone="sky", size=16.0)
        # Step 1
        C.add_array_strip_in(g, 92, 236, ["10^{9}", "-5", "42", "42"], indices=["a[1]", "a[2]", "a[3]", "a[4]"], cell_w=72, cell_h=48, gap=6, tones=["slate", "slate", "slate", "slate"])
        C.add_rich_text_in(g, 92, 298, 306, "① 拷贝到 `b[]` 并排序", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_arrow_in(g, 408, 260, 444, 260, color=C.PRIMARY, width=2.6)
        # Step 2
        C.add_array_strip_in(g, 456, 236, ["-5", "42", "10^{9}"], indices=["b[1]", "b[2]", "b[3]"], cell_w=82, cell_h=48, gap=8, tones=["violet", "violet", "violet"])
        C.add_rich_text_in(g, 456, 298, 262, "② `unique` 去重得 `m = 3`", size=17.0, color="#6D28D9", align="center", leading=1.0)
        C.add_arrow_in(g, 730, 260, 766, 260, color=C.PRIMARY, width=2.6)
        # Step 3
        C.add_array_strip_in(g, 778, 236, ["3", "1", "2", "2"], indices=["a[1]", "a[2]", "a[3]", "a[4]"], cell_w=72, cell_h=48, gap=6, tones=["mint", "mint", "mint", "mint"])
        C.add_rich_text_in(g, 778, 298, 306, "③ `lower_bound` 映射排名", size=17.0, color="#047857", align="center", leading=1.0)
        C.add_rich_text_in(g, 90, 342, 1100, "查出排名 `p` 后，输出真实原值只需查表 `b[p]`！大小顺序 100% 保持不变。", size=18.0, color=C.TEXT, bold=True, align="center", leading=1.0)
    C.add_code_box(
        s, "s6-code", 64, 398, 700,
        [
            "sort(b + 1, b + n + 1);",
            "int m = unique(b + 1, b + n + 1) - (b + 1);",
            "int pos = lower_bound(b + 1, b + m + 1, a[i]) - b;",
            "update(1, 1, m, pos); // 对排名下标计数 +1",
            "int realVal = b[kth(1, 1, m, k)];",
        ],
        title="discretize.cpp", hl_lines=[2, 3, 5], size_px=18.0, line_h_px=27.5,
    )
    with s.group("s6-note", bounds=Rect(784, 398, 432, 198)) as g:
        C.add_card_in(g, 784, 398, 432, 198, tone="amber", radius=14)
        C.add_rich_text_in(g, 808, 418, 384, "前提与限制", size=20.5, bold=True, color="#B45309", leading=1.0)
        C.add_bullets_in(g, 808, 456, 384, [
            "必须**提前读入所有数值**（离线）",
            "在线强制要求实时处理 → 动态开点",
            "线段树空间只需 `4 * m`（`≤ 4n`）",
        ], size=18.0, bullet_color="#F59E0B", space_after=10)
    C.add_callout(s, "s6-call", 64, 608, 1152, 50, "注意 `1-indexed`：`unique(...) - (b + 1)` 得到元素个数 `m`，`lower_bound(...) - b` 得到 `1..m` 排名。", tone="sky", size=18.0)
    M.save_slide(s, 6, "discretize")


def slide_07_update_and_rank() -> None:
    s = M.make_slide(7, "03 · 基础操作", "单点插入/删除与查排名（完全复用前缀和）")
    with s.group("s7-l", bounds=Rect(64, 150, 616, 424)) as g:
        by = M.card_with_badge(g, 64, 150, 616, 424, "1", "插入 / 删除：无需 pushdown", tone="sky", accent_top=C.PRIMARY)
        C.add_code_box_in(
            g, 82, by + 2, 580,
            [
                "void upd(int u, int l, int r, int p, int v)",
                "{",
                "    cnt[u] += v; // v = +1 插入, -1 删除",
                "    if (l == r)",
                "        return;",
                "    int mid = (l + r) >> 1;",
                "    if (p <= mid)",
                "        upd(u << 1, l, mid, p, v);",
                "    else",
                "        upd(u << 1 | 1, mid + 1, r, p, v);",
                "}",
            ],
            title="update.cpp", hl_lines=[3], size_px=17.0, line_h_px=22.5, head_h=34, pad_y=8,
        )
        C.add_rich_text_in(g, 84, 524, 576, "经过的每个祖先直接 `cnt[u] += v`，连 `pushup` 都可省掉！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s7-r", bounds=Rect(700, 150, 516, 424)) as g:
        by = M.card_with_badge(g, 700, 150, 516, 424, "2", "查排名 rank(x)", tone="violet", accent_top="#8B5CF6")
        C.add_rich_text_in(g, 722, by + 8, 472, "定义：**排名 = 比 `x` 严格小的个数 + 1**", size=19.0, color=C.TEXT, leading=1.2)
        C.add_card_in(g, 722, by + 56, 472, 86, tone="violet", radius=12)
        C.add_rich_text_in(g, 738, by + 56, 440, "rank(x) = querySum(1, x - 1) + 1", size=19.0, color="#6D28D9", bold=True, latin_font=C.F_CODE, align="center", valign="middle", box_h=86, leading=1.0)
        C.add_bullets_in(g, 722, by + 164, 472, [
            "若 `x` 为最小值，区间为空，返回 `0 + 1 = 1`",
            "若存在重复 `x`，所有 `x` 共享最小排名",
            "`x = 1` 时 `L > R`，查询务必返 `0`",
            "时间复杂度：单次 `O(log V)`",
        ], size=18.0, bullet_color="#8B5CF6", space_after=12)
    C.add_callout(s, "s7-call", 64, 598, 1152, 56, "核心认知：`rank(x)` 只是一个普通的区间求和，真正的灵魂在下一节的 `kth(k)`！", tone="sky", size=19.0)
    M.save_slide(s, 7, "update_and_rank")


def slide_08_kth_intuition() -> None:
    s = M.make_slide(8, "04 · 灵魂操作", "kth(k) 树上二分直觉：往左走还是往右走？")
    with s.group("s8-diag", bounds=Rect(64, 150, 1152, 268)) as g:
        C.add_card_in(g, 64, 150, 1152, 268, tone="white", radius=16)
        C.add_flow_node_in(g, 462, 174, 356, 68, "当前节点 [l, r]，找第 k 小", subtitle="先看左儿子总个数 leftCnt = cnt[ls]", tone="sky", title_size=19.0, sub_size=16.0)
        # Branches
        C.add_arrow_in(g, 560, 242, 340, 294, color="#10B981", width=2.8)
        C.add_arrow_in(g, 720, 242, 940, 294, color="#8B5CF6", width=2.8)
        M.pill_tag(g, 286, 260, 146, 30, "k ≤ leftCnt", tone="mint", size=16.0)
        M.pill_tag(g, 994, 260, 146, 30, "k > leftCnt", tone="violet", size=16.0)
        C.add_flow_node_in(g, 112, 298, 456, 94, "答案一定在左子树 [l, mid]", subtitle="递归 kth(ls, l, mid, k)  —  k 保持不变", tone="mint", title_size=19.5, sub_size=16.5)
        C.add_flow_node_in(g, 712, 298, 456, 94, "跳过左边 leftCnt 个数，去右子树", subtitle="递归 kth(rs, mid + 1, r, k - leftCnt)", tone="violet", title_size=19.5, sub_size=16.5)
    with s.group("s8-code", bounds=Rect(64, 434, 680, 152)) as g:
        C.add_code_box_in(
            g, 64, 434, 680,
            [
                "if (l == r) return l; // 抵达叶子就是答案",
                "if (k <= cnt[u << 1])",
                "    return kth(u << 1, l, mid, k);",
                "return kth(u << 1 | 1, mid + 1, r, k - cnt[u << 1]);",
            ],
            title="kth_core.cpp", hl_lines=[2, 4], size_px=18.0, line_h_px=27.0, head_h=34, pad_y=10,
        )
    with s.group("s8-why", bounds=Rect(764, 434, 452, 152)) as g:
        C.add_card_in(g, 764, 434, 452, 152, tone="amber", radius=14)
        C.add_rich_text_in(g, 788, 452, 404, "为什么只需 O(log V)？", size=20.0, bold=True, color="#B45309", leading=1.0)
        C.add_rich_text_in(g, 788, 488, 404, "每层**只进一个儿子**，绝不双边递归！\n路径长度严格等于树高 `ceil(log_{2} V)`。", size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s8-call", 64, 602, 1152, 54, "新手必记：往右子树钻时，**千万别忘了减去左儿子的个数** `k - cnt[ls]`！", tone="pink", size=19.0)
    M.save_slide(s, 8, "kth_intuition")


def slide_09_kth_trace1() -> None:
    s = M.make_slide(9, "04 · 手推演练", "kth 手推 (1/2)：集合 {1, 3, 3, 4} 查第 3 小")
    with s.group("s9-tree", bounds=Rect(64, 150, 720, 424)) as g:
        C.add_card_in(g, 64, 150, 720, 424, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 224, 32, "第 1 步：站在根节点 [1, 4]", tone="sky", size=16.0)
        nodes, edges = _weight_nodes_sample(94, 224, 660, hl={"1", "3"}, gap_y=92.0)
        M.draw_tree_nodes(g, nodes, edges, val_size=17.0, sub_size=16.0)
        M.pill_tag(g, 294, 294, 152, 28, "left=1 < k=3", tone="pink", size=16.0)
        M.pill_tag(g, 558, 294, 152, 28, "k ← 3-1 = 2", tone="mint", size=16.0)
        C.add_rich_text_in(g, 90, 526, 668, "左子树 `[1, 2]` 只有 1 个数，第 3 小不可能在左边！", size=18.0, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s9-side", bounds=Rect(804, 150, 412, 424)) as g:
        C.add_card_in(g, 804, 150, 412, 200, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 828, 170, 364, "当前状态", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 828, 210, 364, [
            "目标：排序后 `[1, 3, 3, 4]` 的第 3 个",
            "节点 `u = 1` 区间 `[1, 4]`，`mid = 2`",
            "`cnt[u<<1] = 1`",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=10)
        C.add_card_in(g, 804, 370, 412, 204, tone="mint", radius=16)
        C.add_rich_text_in(g, 828, 390, 364, "决策结果", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 828, 430, 364, [
            "判断：`3 <= 1` 为 **假**",
            "跳过左半的 1 个元素（即 `v = 1`）",
            "转向右儿子 `u = 3`，新参数 `k = 2`",
        ], size=18.0, bullet_color="#10B981", space_after=10)
    C.add_callout(s, "s9-call", 64, 596, 1152, 56, "直觉验证：把 `[1, 3, 3, 4]` 的第 1 个数划掉，剩下的 `[3, 3, 4]` 中第 2 小仍是原答案！", tone="sky", size=19.0)
    M.save_slide(s, 9, "kth_trace1")


def slide_10_kth_trace2() -> None:
    s = M.make_slide(10, "04 · 手推演练", "kth 手推 (2/2)：右子树定位叶子 v = 3")
    with s.group("s10-tree", bounds=Rect(64, 150, 720, 424)) as g:
        C.add_card_in(g, 64, 150, 720, 424, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 324, 32, "第 2–3 步：进入 [3, 4] → 叶子 3", tone="mint", size=16.0)
        nodes, edges = _weight_nodes_sample(94, 224, 660, hl={"1", "3", "6"}, gap_y=92.0)
        M.draw_tree_nodes(g, nodes, edges, val_size=17.0, sub_size=16.0)
        M.pill_tag(g, 476, 386, 154, 28, "left=2 ≥ k=2", tone="mint", size=16.0)
        C.add_rich_text_in(g, 90, 526, 668, "抵达叶子 `[3, 3]`，立即返回数值 `3` √（与排序 `[1, 3, 3, 4]` 第 3 项一致）", size=18.0, color="#047857", bold=True, align="center", leading=1.0)
    with s.group("s10-side", bounds=Rect(804, 150, 412, 424)) as g:
        C.add_card_in(g, 804, 150, 412, 200, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 828, 170, 364, "步骤记录", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 828, 210, 364, [
            "节点 `u = 3`：`[3, 4]`，`mid = 3`",
            "左儿子 `cnt[6] = 2`，满足 `k=2 ≤ 2`",
            "保持 `k = 2` 走左儿子 `u = 6`",
        ], size=18.0, bullet_color="#10B981", space_after=10)
        C.add_card_in(g, 804, 370, 412, 204, tone="violet", radius=16)
        C.add_rich_text_in(g, 828, 390, 364, "重复值边界", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 828, 430, 364, [
            "若查 `k = 2`：同样落在叶子 `v = 3`",
            "若查 `k = 4`：`4 > 1` → 右子树 `k=3`",
            "再 `3 > 2` → 叶子 `v = 4`",
        ], size=18.0, bullet_color="#8B5CF6", space_after=10)
    C.add_callout(s, "s10-call", 64, 596, 1152, 56, "关键边界：判断条件必须是 **`k <= cnt[ls]`**（含等号），否则重复值第 2 个会被误推去右边！", tone="amber", size=19.0)
    M.save_slide(s, 10, "kth_trace2")


def slide_11_p1168_stmt() -> None:
    s = M.make_slide(11, "05 · 母题一 P1168", "洛谷 P1168《中位数》：题意与破局思路")
    with s.group("s11-l", bounds=Rect(64, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 150, 560, 424, "题", "题目描述与约束", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 6, 512, [
            "给定长度 `n` 的非负整数序列 `a[1..n]`",
            "对每个奇数 `i = 1, 3, 5, ...`：",
            "输出前 `i` 个元素 `a[1..i]` 的**中位数**",
            "数据规模：`n ≤ 10^{5}`，`0 ≤ a[i] ≤ 10^{9}`",
        ], size=19.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 88, 418, 512, 130, tone="slate", radius=12)
        C.add_rich_text_in(g, 110, 434, 468, "样例输入：`7`  /  `1 3 5 7 9 11 6`\n样例输出：`1  3  5  6`", size=18.5, color=C.TEXT, leading=1.55, latin_font=C.F_CODE)
    with s.group("s11-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "解", "暴力瓶颈 vs 权值线段树", tone="mint", accent_top="#10B981")
        C.add_card_in(g, 680, by + 6, 512, 108, tone="pink", radius=12)
        C.add_rich_text_in(g, 702, by + 22, 468, "暴力：每次奇数重排前 `i` 项\n总复杂度 `O(n^{2} log n)` → 10^{10} 必 TLE", size=18.5, color="#BE2E6B", bold=True, leading=1.45)
        C.add_card_in(g, 680, by + 132, 512, 198, tone="mint", radius=12)
        C.add_bullets_in(g, 702, by + 150, 468, [
            "所有 `a[i]` 可提前读入 → **离散化**压到 `1..m`",
            "按 `i = 1..n` 逐个把排名 `pos` 插入权值线段树",
            "当 `i` 为奇数，查询 **`kth(1, 1, m, (i + 1) / 2)`**",
            "总复杂度：**`O(n log n)`**，轻松 50ms AC！",
        ], size=18.5, bullet_color="#10B981", space_after=10)
    C.add_callout(s, "s11-call", 64, 596, 1152, 56, "扩展视野：本题也可以用「对顶堆（大根堆 + 小根堆）」解；但权值线段树可直接支持任意第 `k` 小！", tone="violet", size=19.0)
    M.save_slide(s, 11, "p1168_stmt")


def slide_12_p1168_trace() -> None:
    s = M.make_slide(12, "05 · 母题一 P1168", "样例手推：[1, 3, 5, 7, 9, 11, 6] 动态中位数")
    with s.group("s12-top", bounds=Rect(64, 148, 1152, 92)) as g:
        C.add_card_in(g, 64, 148, 1152, 92, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 88, 160, 260, "离散化字典 `b[]`：", size=18.5, bold=True, color=C.PRIMARY_DARK, leading=1.0, valign="middle", box_h=68)
        C.add_array_strip_in(g, 336, 174, ["1", "3", "5", "6", "7", "9", "11"], indices=["1", "2", "3", "4", "5", "6", "7"], cell_w=92, cell_h=46, gap=14, tones=["sky", "sky", "sky", "mint", "sky", "sky", "sky"])
    with s.group("s12-tbl", bounds=Rect(64, 258, 1152, 322)) as g:
        C.add_table_in(
            g, 64, 258, 1152, 322,
            headers=["轮次 i", "读入 a[i]", "离散化排名 pos", "查询 k = (i+1)/2", "kth 返回排名", "真实输出 b[ans]"],
            rows=[
                ["1（奇）", "1", "1", "k = 1", "1", "1"],
                ["3（奇）", "3, 5", "2, 3", "k = 2", "2", "3"],
                ["5（奇）", "7, 9", "5, 6", "k = 3", "3", "5"],
                ["7（奇）", "11, 6", "7, 4", "k = 4", "4", "6"],
            ],
            col_widths=[1.35, 1.65, 1.9, 1.95, 1.6, 1.55],
            header_size=18.5,
            cell_size=18.5,
            aligns=["center", "center", "center", "center", "center", "center"],
            row_tones=["white", "sky", "white", "mint"],
        )
    C.add_callout(s, "s12-call", 64, 598, 1152, 56, "关键观察：最后插入 `6`（排名 `4`）挤进了有序前 4 位 `[1, 3, 5, 6]`，中位数自然从 `5` 变为 `6`！", tone="mint", size=19.0)
    M.save_slide(s, 12, "p1168_trace")


def slide_13_p1168_code1() -> None:
    s = M.make_slide(13, "05 · 母题一代码 (1/3)", "P1168 源码：头文件、全局数组与 update")
    C.add_code_box(
        s, "s13-code", 64, 150, 680, M.P1168_CODE[0:16],
        title="P1168_median.cpp (L1-16)", hl_lines=[5, 8, 12, 13, 15], size_px=17.5, line_h_px=23.2, head_h=34, pad_y=10, start_ln=1,
    )
    with s.group("s13-r", bounds=Rect(764, 150, 452, 430)) as g:
        C.add_card_in(g, 764, 150, 452, 224, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 788, 170, 404, "逐行要点解析", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 788, 210, 404, [
            "第 5 行：`cnt[Maxn << 2]` 存值域频次",
            "第 8 行：路过祖先直接 `cnt[u]++`",
            "第 12–15 行：只沿 `pos` 所在半边下钻",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=12)
        C.add_card_in(g, 764, 392, 452, 188, tone="sky", radius=16)
        C.add_rich_text_in(g, 788, 412, 404, "空间账本核对", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 788, 452, 404, [
            "去重后值域长度 `m ≤ n ≤ 10^{5}`",
            "`cnt[]` 开 `4 × 10^{5}` 个 `int` 约 **1.6 MB**",
            "极度省内存，零指针开销",
        ], size=18.0, bullet_color=C.PRIMARY_DARK, space_after=10)
    C.add_callout(s, "s13-call", 64, 600, 1152, 54, "对齐 `CPP_STYLE_SPEC.md`：Allman 大括号 + 函数间零空行 + `Maxn << 2` 四倍空间。", tone="sky", size=18.5)
    M.save_slide(s, 13, "p1168_code1")


def slide_14_p1168_code2() -> None:
    s = M.make_slide(14, "05 · 母题一代码 (2/3)", "P1168 源码：kth 树上二分与主函数读入")
    C.add_code_box(
        s, "s14-code", 64, 150, 680, M.P1168_CODE[16:32],
        title="P1168_median.cpp (L17-32)", hl_lines=[22, 23, 24, 28, 29], size_px=17.5, line_h_px=23.2, head_h=34, pad_y=10, start_ln=17,
    )
    with s.group("s14-r", bounds=Rect(764, 150, 452, 430)) as g:
        C.add_card_in(g, 764, 150, 452, 224, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 788, 170, 404, "kth() 三条铁律", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 788, 210, 404, [
            "第 19 行：递归终点 `l == r` 返回排名 `l`",
            "第 22 行：必须 `k <= cnt[u << 1]`",
            "第 24 行：右钻务必减去左子树频次",
        ], size=18.5, bullet_color="#10B981", space_after=12)
        C.add_card_in(g, 764, 392, 452, 188, tone="mint", radius=16)
        C.add_rich_text_in(g, 788, 412, 404, "返回的是什么？", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 788, 454, 404, "`kth()` 返回的是离散化后的**排名下标 `1..m`**，\n真正打印的答案必须再查一次 **`b[...]`**！", size=18.0, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s14-call", 64, 600, 1152, 54, "I/O 提速：`ios::sync_with_stdio(false); cin.tie(0);` 配合 `'\\n'`，杜绝 `endl` 刷新卡时。", tone="mint", size=18.5)
    M.save_slide(s, 14, "p1168_code2")


def slide_15_p1168_code3() -> None:
    s = M.make_slide(15, "05 · 母题一代码 (3/3)", "P1168 源码：离散化去重与奇数输出循环")
    C.add_code_box(
        s, "s15-code", 64, 150, 680, M.P1168_CODE[32:47],
        title="P1168_median.cpp (L33-47)", hl_lines=[37, 38, 41, 43, 44], size_px=17.5, line_h_px=24.2, head_h=34, pad_y=10, start_ln=33,
    )
    with s.group("s15-r", bounds=Rect(764, 150, 452, 430)) as g:
        C.add_card_in(g, 764, 150, 452, 224, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 788, 170, 404, "离散化核对要点", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 788, 210, 404, [
            "第 38 行：`-(b + 1)` 得到唯一元素个数 `m`",
            "第 41 行：`- b` 得到从 `1` 开始的排名",
            "第 43 行：`i & 1` 等价于 `i % 2 == 1`",
        ], size=18.5, bullet_color="#8B5CF6", space_after=12)
        C.add_card_in(g, 764, 392, 452, 188, tone="amber", radius=16)
        C.add_rich_text_in(g, 788, 412, 404, "实测验收结果", size=20.5, bold=True, color="#B45309", leading=1.0)
        C.add_bullets_in(g, 788, 452, 404, [
            "样例 `1 3 5 7 9 11 6` → `1 3 5 6` √",
            "负数重复 `-5 10 -5 -5 10` → `-5 -5 -5` √",
            "`g++-15 -Wall -Wextra -Werror` 零警告",
        ], size=18.0, bullet_color="#F59E0B", space_after=10)
    C.add_callout(s, "s15-call", 64, 600, 1152, 54, "完整源码 47 行即 AC 模板！下一章解锁「无法提前离线读入」的终极解法：动态开点。", tone="violet", size=18.5)
    M.save_slide(s, 15, "p1168_code3")


def slide_16_weight_summary() -> None:
    s = M.make_slide(16, "05 · 阶段小结", "权值线段树小复盘：什么时候它还不够用？")
    with s.group("s16-grid", bounds=Rect(64, 154, 1152, 326)) as g:
        C.add_card_in(g, 64, 154, 558, 326, tone="mint", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 90, 174, 210, 34, "√ 已经轻松解决", tone="mint", size=16.5)
        C.add_bullets_in(g, 90, 226, 506, [
            "给定序列求动态中位数 / 第 `k` 小",
            "支持离线离散化时值域再大（`10^{9}`）也能压到 `n`",
            "逆序对 / 偏序计数（边扫边查值域后缀 `[x+1, m]`）",
            "单点修改 + 区间查询代码简洁稳健",
        ], size=19.0, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 658, 154, 558, 326, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 684, 174, 232, 34, "遭遇新瓶颈（引出下一章）", tone="pink", size=16.5)
        C.add_bullets_in(g, 684, 226, 506, [
            "**强制在线**题（加密异或输入，无法离线读完）",
            "值域 `[-10^{9}, 10^{9}]`，硬开 `4V` 需要 **32 GB 内存**！",
            "不能用 `u << 1` / `u << 1 | 1` 固定编号了",
            "怎么办？→ **用到哪个节点，现场现造哪个节点！**",
        ], size=19.0, bullet_color="#E86CA0", space_after=14)
    with s.group("s16-foot", bounds=Rect(64, 500, 1152, 82)) as g:
        C.add_flow_node_in(g, 64, 500, 338, 82, "静态数组 + 离散化", subtitle="离线值域题首选", tone="sky")
        C.add_arrow_in(g, 412, 541, 466, 541, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 476, 500, 338, 82, "动态开点节点池", subtitle="在线大值域 · 第 17–32 页", tone="violet")
        C.add_arrow_in(g, 824, 541, 878, 541, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 888, 500, 328, 82, "可持久化 / 线段树合并", subtitle="Stage 6（第 72、74 讲）", tone="slate")
    C.add_callout(s, "s16-call", 64, 600, 1152, 54, "动态开点不仅是解题利器，更是第 72 讲「主席树」和第 74 讲「线段树合并」的唯一前置底座！", tone="violet", size=19.0)
    M.save_slide(s, 16, "weight_summary")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_why_pos_fails()
    slide_04_bucket_to_tree()
    slide_05_pos_vs_weight()
    slide_06_discretize()
    slide_07_update_and_rank()
    slide_08_kth_intuition()
    slide_09_kth_trace1()
    slide_10_kth_trace2()
    slide_11_p1168_stmt()
    slide_12_p1168_trace()
    slide_13_p1168_code1()
    slide_14_p1168_code2()
    slide_15_p1168_code3()
    slide_16_weight_summary()
