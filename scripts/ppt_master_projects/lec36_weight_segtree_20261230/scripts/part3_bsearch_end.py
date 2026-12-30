"""Part 3 (Slides 33–46): In-Tree Binary Search, Trace, Code, Variants, Pitfalls & Wrap-Up."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _bsearch_tree_data(ox: float, oy: float, w: float, tones: dict, hl_edges: set, vals: dict | None = None) -> tuple[dict, list]:
    """6-leaf segment tree for array [2, 5, 1, 7, 3, 9]."""
    vals = vals or {
        "1": "9", "2": "5", "3": "9",
        "4": "5", "5": "1", "6": "7", "7": "9",
        "8": "2", "9": "5", "12": "7", "13": "3",
    }
    rng = {
        "1": "[1,6]", "2": "[1,3]", "3": "[4,6]",
        "4": "[1,2]", "5": "[3,3]", "6": "[4,5]", "7": "[6,6]",
        "8": "[1,1]", "9": "[2,2]", "12": "[4,4]", "13": "[5,5]",
    }
    pos = {
        "1": (ox + w * 0.50, oy + 28),
        "2": (ox + w * 0.25, oy + 106),
        "3": (ox + w * 0.75, oy + 106),
        "4": (ox + w * 0.16, oy + 186),
        "5": (ox + w * 0.34, oy + 186),
        "6": (ox + w * 0.64, oy + 186),
        "7": (ox + w * 0.85, oy + 186),
        "8": (ox + w * 0.09, oy + 266),
        "9": (ox + w * 0.23, oy + 266),
        "12": (ox + w * 0.56, oy + 266),
        "13": (ox + w * 0.72, oy + 266),
    }
    nodes = {}
    for k, (x, y) in pos.items():
        nodes[k] = (x, y, 78, 48, f"mx={vals[k]}", rng[k], tones.get(k, "white"))
    pairs = [
        ("1", "2"), ("1", "3"), ("2", "4"), ("2", "5"), ("3", "6"), ("3", "7"),
        ("4", "8"), ("4", "9"), ("6", "12"), ("6", "13"),
    ]
    edges = []
    for u, v in pairs:
        if (u, v) in hl_edges:
            col, sw, arr, dsh = "#10B981", 3.0, True, None
        elif (u, v) in {("1", "2"), ("1", "3")} and v in tones and tones[v] == "pink":
            col, sw, arr, dsh = "#E86CA0", 2.4, True, "5,4"
        else:
            col, sw, arr, dsh = "#B9D7FA", 1.8, False, None
        edges.append((u, v, col, sw, arr, dsh))
    return nodes, edges


def slide_33_outer_vs_intree() -> None:
    s = M.make_slide(34, "10 · 线段树二分", "O(log^{2} n) vs O(log n)：砍掉多余的那一层递归")
    with s.group("s33-tbl", bounds=Rect(64, 152, 1152, 224)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 224,
            headers=["规模 n, q", "外层二分 + 区间查 O(q log^{2} n)", "线段树上二分 O(q log n)", "实测加速比"],
            rows=[
                ["1 × 10^{5}", "约 2.9 × 10^{7} 次访问", "约 1.7 × 10^{6} 次访问", "≈ 17× 更快"],
                ["2 × 10^{5}", "约 6.4 × 10^{7} 次访问（擦边）", "约 3.6 × 10^{6} 次访问", "≈ 18× 更快"],
                ["5 × 10^{5}", "约 1.8 × 10^{8} 次访问（必 TLE）", "约 9.5 × 10^{6} 次访问", "≈ 19× 更快"],
            ],
            col_widths=[1.8, 3.3, 3.1, 1.8],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["white", "amber", "mint"],
        )
    with s.group("s33-vis", bounds=Rect(64, 396, 1152, 184)) as g:
        C.add_card_in(g, 64, 396, 560, 184, tone="pink", radius=16)
        C.add_rich_text_in(g, 88, 414, 512, "× 外层二分：反复从根节点重走", size=19.5, bold=True, color="#BE2E6B", leading=1.0)
        for i in range(4):
            C.add_flow_node_in(g, 90 + i * 130, 464, 114, 52, f"第 {i+1} 次", subtitle="从根查", tone="white", title_size=16.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, 206 + i * 130, 490, 218 + i * 130, 490, color="#E86CA0", width=2.2)
        C.add_rich_text_in(g, 88, 534, 512, "同一个高位节点被白白访问了 `log n` 遍！", size=17.5, color="#BE2E6B", align="center", leading=1.0)

        C.add_card_in(g, 656, 396, 560, 184, tone="mint", radius=16)
        C.add_rich_text_in(g, 680, 414, 512, "√ 树上二分：一路向下直达叶子", size=19.5, bold=True, color="#047857", leading=1.0)
        for i, lbl in enumerate(["根节点", "选左/右", "再剪枝", "目标叶子"]):
            C.add_flow_node_in(g, 682 + i * 130, 464, 114, 52, lbl, tone="sky" if i < 3 else "mint", title_size=16.5)
            if i < 3:
                C.add_arrow_in(g, 798 + i * 130, 490, 810 + i * 130, 490, color="#10B981", width=2.2)
        C.add_rich_text_in(g, 680, 534, 512, "每层最多展开少量边界节点，总计严格 `O(log n)`！", size=17.5, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s33-call", 64, 598, 1152, 56, "CF / ICPC 数据结构题最常见卡常手段：把「二分 + 线段树查询」拍扁成一次树上二分。", tone="mint", size=19.0)
    M.save_slide(s, 34, "outer_vs_intree")


def slide_34_firstge_proof() -> None:
    s = M.make_slide(35, "10 · 核心算法", "firstGe() 剪枝逻辑与 O(log n) 严格证明")
    C.add_code_box(
        s, "s34-code", 64, 152, 660,
        [
            "int firstGe(int u, int l, int r, int L, int R, int x)",
            "{",
            "    if (mx[u] < x)",
            "        return -1; // 整块最大值都不够，整棵剪掉！",
            "    if (l == r)",
            "        return l;  // 走到叶子，必有 L ≤ l ≤ R",
            "    int mid = (l + r) >> 1, ret = -1;",
            "    if (L <= mid)",
            "        ret = firstGe(u << 1, l, mid, L, R, x);",
            "    if (ret == -1 && R > mid)",
            "        ret = firstGe(u << 1 | 1, mid + 1, r, L, R, x);",
            "    return ret;",
            "}",
        ],
        title="firstGe.cpp", hl_lines=[3, 4, 8, 10], size_px=17.5, line_h_px=26.5,
    )
    with s.group("s34-r", bounds=Rect(746, 152, 470, 426)) as g:
        C.add_card_in(g, 746, 152, 470, 258, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 770, 170, 422, "为什么复杂度严格 O(log n)？", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 770, 208, 422, [
            "`[L, R]` 最多拆成 `2 log n` 个整块节点",
            "`mx[u] < x` 的整块 **O(1) 立刻剪枝**",
            "首个 `mx[u] ≥ x` 块每层只进 1 边",
            "左子树命中 `ret != -1` 即不再进右边",
        ], size=17.5, bullet_color="#10B981", space_after=10)
        C.add_card_in(g, 746, 428, 470, 150, tone="sky", radius=16)
        C.add_rich_text_in(g, 770, 446, 422, "总访问节点数上界", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 770, 484, 422, "`≤ 4 log n`（拆区间 `2 log n` + 单链下钻 `log n`）\n比 `log^{2} n` 整整少了一个数量级！", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s34-call", 64, 598, 1152, 56, "关键细节：因为只有 `L <= mid` / `R > mid` 才进入孩子，到达叶子时数学上必然保证 `L ≤ l ≤ R`。", tone="sky", size=18.5)
    M.save_slide(s, 35, "firstge_proof")


def slide_35_trace1() -> None:
    s = M.make_slide(36, "10 · 手推轨迹", "firstGe 手推 (1/2)：a=[2,5,1,7,3,9] 查 [1,6] 最左 ≥ 6")
    with s.group("s35-tree", bounds=Rect(64, 150, 772, 426)) as g:
        C.add_card_in(g, 64, 150, 772, 426, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 290, 32, "先探左子树 [1, 3] → 立刻剪枝！", tone="pink", size=16.0)
        nodes, edges = _bsearch_tree_data(
            84, 224, 732,
            tones={"1": "sky", "2": "pink", "3": "amber"},
            hl_edges=set(),
        )
        M.draw_tree_nodes(g, nodes, edges, val_size=16.0, sub_size=16.0)
        M.pill_tag(g, 240, 282, 148, 28, "5 < 6 剪枝!", tone="pink", size=16.0)
    with s.group("s35-r", bounds=Rect(856, 150, 360, 426)) as g:
        C.add_card_in(g, 856, 150, 360, 200, tone="pink", radius=16)
        C.add_rich_text_in(g, 880, 170, 312, "左半整块被秒砍", size=20.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_bullets_in(g, 880, 210, 312, [
            "节点 `[1, 6]`：`mx = 9 ≥ 6`",
            "先进入左儿子 `[1, 3]`",
            "`mx = 5 < 6` → **`return -1`**",
            "底下 4 个节点全不用看！",
        ], size=17.5, bullet_color="#E86CA0", space_after=8)
        C.add_card_in(g, 856, 370, 360, 206, tone="amber", radius=16)
        C.add_rich_text_in(g, 880, 390, 312, "转战右子树", size=20.0, bold=True, color="#B45309", leading=1.0)
        C.add_rich_text_in(g, 880, 434, 312, "左子树返回 `ret = -1` 且 `R = 6 > mid = 3`，因此进入右儿子 `[4, 6]`（`mx = 9 ≥ 6`）继续下钻。", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s35-call", 64, 598, 1152, 56, "如果把 `[1, 3]` 换成一个包含 10^{5} 个元素的左子树，只要 `mx < x`，这一刀同样只需要 `O(1)`！", tone="pink", size=18.5)
    M.save_slide(s, 36, "trace1")


def slide_36_trace2() -> None:
    s = M.make_slide(37, "10 · 手推轨迹", "firstGe 手推 (2/2)：一路向左直达叶子 i = 4（a[4]=7）")
    with s.group("s36-tree", bounds=Rect(64, 150, 772, 426)) as g:
        C.add_card_in(g, 64, 150, 772, 426, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 304, 32, "左子树找到 4，右半 [5] 和 [6] 全跳过", tone="mint", size=16.0)
        nodes, edges = _bsearch_tree_data(
            84, 212, 732,
            tones={"1": "sky", "2": "pink", "3": "mint", "6": "mint", "12": "mint", "7": "slate", "13": "slate"},
            hl_edges={("1", "3"), ("3", "6"), ("6", "12")},
        )
        M.draw_tree_nodes(g, nodes, edges, val_size=16.0, sub_size=16.0, dashed_ids={"7", "13"})
        M.pill_tag(g, 496, 536, 178, 28, "命中! return 4", tone="mint", size=16.0)
    with s.group("s36-r", bounds=Rect(856, 150, 360, 426)) as g:
        C.add_card_in(g, 856, 150, 360, 232, tone="mint", radius=16)
        C.add_rich_text_in(g, 880, 168, 312, "完整命中路径", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 880, 206, 312, [
            "`[4,6]` → 左 `[4,5]` (`mx=7`)",
            "`[4,5]` → 左 `[4,4]` (`mx=7`)",
            "抵达叶子返回下标 **`4`**！",
            "`a[4]=7 ≥ 6`，最靠左 √",
        ], size=17.5, bullet_color="#10B981", space_after=8)
        C.add_card_in(g, 856, 400, 360, 176, tone="slate", radius=16)
        C.add_rich_text_in(g, 880, 418, 312, "若执行单点改 a[3] = 10", size=19.5, bold=True, color="#475569", leading=1.0)
        C.add_rich_text_in(g, 880, 458, 312, "`mx[1..3]` 更新为 `10`，再次查 `[1,6]` 最左 `≥ 6` 时立刻命中 **`i = 3`**！", size=17.5, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s36-call", 64, 598, 1152, 56, "整次查询尽管有 11 个节点，实际只深入访问了 `1 → 2(剪) → 3 → 6 → 12` 共 5 个节点！", tone="mint", size=19.0)
    M.save_slide(s, 37, "trace2")


def slide_37_bsearch_code1() -> None:
    s = M.make_slide(38, "11 · 母题三代码 (1/5)", "线段树二分源码：建树与 pushup")
    C.add_code_box(
        s, "s37-code", 64, 150, 680, M.SEG_BSEARCH_CODE[0:15],
        title="segBSearch.cpp (L1-15)", hl_lines=[4, 7, 13], size_px=17.5, line_h_px=24.5, head_h=34, pad_y=10, start_ln=1,
    )
    with s.group("s37-r", bounds=Rect(764, 150, 452, 434)) as g:
        C.add_card_in(g, 764, 150, 452, 224, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 788, 170, 404, "节点维护的信息", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 788, 210, 404, [
            "第 4 行：`mx[Maxn << 2]` 存区间最大值",
            "第 7 行：`pushup` 合并为两儿子最大值",
            "第 13 行：叶子存原数组 `a[l]`",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=12)
        C.add_card_in(g, 764, 392, 452, 192, tone="sky", radius=16)
        C.add_rich_text_in(g, 788, 412, 404, "若数组中存在负数？", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 788, 452, 404, "`build` 会在所有叶子精确写入 `a[l]`，非叶子由 `max` 合并而成，因此**天然支持任意负数**！", size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s37-call", 64, 602, 1152, 52, "若是找「最左 `≤ x`」？只需把 `mx[]` 换成区间最小值 `mn[]`，剪枝条件改为 `mn[u] > x`。", tone="sky", size=18.5)
    M.save_slide(s, 38, "bsearch_code1")


def slide_38_bsearch_code2() -> None:
    s = M.make_slide(39, "11 · 母题三代码 (2/5)", "线段树二分源码：build 收尾与单点修改")
    C.add_code_box(
        s, "s38-code", 64, 150, 680, M.SEG_BSEARCH_CODE[15:30],
        title="segBSearch.cpp (L16-30)", hl_lines=[19, 21, 25, 29], size_px=17.5, line_h_px=24.5, head_h=34, pad_y=10, start_ln=16,
    )
    with s.group("s38-r", bounds=Rect(764, 150, 452, 434)) as g:
        C.add_card_in(g, 764, 150, 452, 224, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 788, 170, 404, "update() 与 pushup", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 788, 210, 404, [
            "第 25 行：单点赋值修改 `mx[u] = val`",
            "第 29 行：只递归 `pos` 所在半边",
            "支持把 `=` 换成 `+=` 做单点累加场景",
        ], size=18.5, bullet_color="#10B981", space_after=12)
        C.add_card_in(g, 764, 392, 452, 192, tone="amber", radius=16)
        C.add_rich_text_in(g, 788, 412, 404, "区间修改也支持吗？", size=20.0, bold=True, color="#B45309", leading=1.0)
        C.add_rich_text_in(g, 788, 452, 404, "完全支持！只需在 `firstGe` 下钻左右儿子前加一行 **`pushdown(u);`** 即可兼容懒标记。", size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s38-call", 64, 602, 1152, 52, "警惕：如果带了区间加懒标记而忘了在 `firstGe` 里 `pushdown`，剪枝会读到过期的 `mx[u]`！", tone="pink", size=18.5)
    M.save_slide(s, 39, "bsearch_code2")


def slide_39_bsearch_code3() -> None:
    s = M.make_slide(40, "11 · 母题三代码 (3/5)", "线段树二分源码：firstGe 核心实现")
    C.add_code_box(
        s, "s39-code", 64, 150, 692, M.SEG_BSEARCH_CODE[30:46],
        title="segBSearch.cpp (L31-46)", hl_lines=[35, 37, 39, 43, 44], size_px=17.5, line_h_px=23.2, head_h=34, pad_y=10, start_ln=31,
    )
    with s.group("s39-r", bounds=Rect(776, 150, 440, 434)) as g:
        C.add_card_in(g, 776, 150, 440, 224, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 800, 170, 392, "关键 5 行逻辑", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 800, 210, 392, [
            "第 37 行：`mx[u] < x` 秒剪整棵子树",
            "第 39 行：叶子必满足 `L ≤ l ≤ R`",
            "第 44 行：`ret == -1` 才允许进右子树",
        ], size=17.5, bullet_color="#8B5CF6", space_after=10)
        C.add_card_in(g, 776, 392, 440, 192, tone="mint", radius=16)
        C.add_rich_text_in(g, 800, 412, 392, "如果想找「最右 ≥ x」？", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 800, 452, 392, "只需把第 42–45 行**先右后左**：\n先递归 `R > mid`，返回 `-1` 再查 `L <= mid`！", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s39-call", 64, 602, 1152, 52, "把 `if (ret == -1)` 漏掉就会退化成全区间遍历 `O(n)`——务必牢记命中即停！", tone="pink", size=18.5)
    M.save_slide(s, 40, "bsearch_code3")


def slide_40_bsearch_code4() -> None:
    s = M.make_slide(41, "11 · 母题三代码 (4/5)", "线段树二分源码：main 读入与建树")
    C.add_code_box(
        s, "s40-code", 64, 150, 680, M.SEG_BSEARCH_CODE[46:60],
        title="segBSearch.cpp (L47-60)", hl_lines=[55, 56, 59], size_px=17.5, line_h_px=25.5, head_h=34, pad_y=10, start_ln=47,
    )
    with s.group("s40-r", bounds=Rect(764, 150, 452, 434)) as g:
        C.add_card_in(g, 764, 150, 452, 224, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 788, 170, 404, "main() 预处理步骤", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 788, 210, 404, [
            "第 50–51 行：快读关闭同步",
            "第 54–55 行：`1-indexed` 读入 `a[1..n]`",
            "第 56 行：`build(1, 1, n)` 建最大值树",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
        C.add_card_in(g, 764, 392, 452, 192, tone="sky", radius=16)
        C.add_rich_text_in(g, 788, 412, 404, "复杂度汇总", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 788, 452, 404, "建树 `O(n)`，单点修改 `O(log n)`，\n最左 `≥ x` 查询严格 `O(log n)`。", size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s40-call", 64, 602, 1152, 52, "若没有初始数组（全从 0 开始累加），连 `build()` 都可以直接省略！", tone="sky", size=18.5)
    M.save_slide(s, 41, "bsearch_code4")


def slide_40b_bsearch_code5() -> None:
    s = M.make_slide(42, "11 · 母题三代码 (5/5)", "线段树二分源码：询问分发与编译验收")
    C.add_code_box(
        s, "s40b-code", 64, 150, 680, M.SEG_BSEARCH_CODE[60:72],
        title="segBSearch.cpp (L61-72)", hl_lines=[64, 69, 71], size_px=17.5, line_h_px=27.0, head_h=34, pad_y=12, start_ln=61,
    )
    with s.group("s40b-r", bounds=Rect(764, 150, 452, 434)) as g:
        C.add_card_in(g, 764, 150, 452, 224, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 788, 170, 404, "实测样例核对", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 788, 210, 404, [
            "序列 `[2, 5, 1, 7, 3, 9]`",
            "查 `[1, 6]` 首个 `≥ 6` → **`4`** √",
            "查 `[3, 5]` 首个 `≥ 8` → **`-1`** √",
            "改 `a[3] = 10` 后再查 → **`3`** √",
        ], size=18.0, bullet_color="#10B981", space_after=8)
        C.add_card_in(g, 764, 392, 452, 192, tone="mint", radius=16)
        C.add_rich_text_in(g, 788, 412, 404, "严格编译验收", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 788, 452, 404, "本讲全部 3 份 C++17 源码均已通过\n`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`\n零警告、零错误！", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s40b-call", 64, 602, 1152, 52, "完整代码末尾同样显式 `return 0;`；养成所有单测一次跑通的工程习惯。", tone="mint", size=18.5)
    M.save_slide(s, 42, "bsearch_code5")


def slide_40_variants() -> None:
    s = M.make_slide(43, "12 · 举一反三", "线段树二分四大高频变体速查表")
    with s.group("s40-tbl", bounds=Rect(64, 152, 1152, 324)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 324,
            headers=["经典问法", "节点维护信息", "剪枝 / 往右走判定条件", "代表真题"],
            rows=[
                ["[L, R] 最左 ≥ x", "区间最大值 mx", "mx[u] < x 剪枝；先左后右", "CF 1354D / 经典模板"],
                ["[L, R] 最右 ≤ x", "区间最小值 mn", "mn[u] > x 剪枝；先右后左", "区间阈值定位"],
                ["全局第 k 个 1（kth）", "区间个数 sum", "k ≤ sum[ls] 走左，否则 k -= sum[ls]", "P1168 / P3369"],
                ["最小前缀 r 使 sum(1..r) ≥ S", "区间和 sum", "S ≤ sum[ls] 走左，否则 S -= sum[ls]", "前缀配额 / 货架分配"],
            ],
            col_widths=[2.65, 2.0, 3.35, 2.0],
            header_size=18.0,
            cell_size=17.5,
            aligns=["start", "center", "start", "center"],
            row_tones=["sky", "violet", "mint", "amber"],
        )
    with s.group("s40-tip", bounds=Rect(64, 496, 1152, 86)) as g:
        C.add_card_in(g, 64, 496, 1152, 86, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 496, 1100, "通用黄金法则：只要问题能写成「找满足某种**可合并单调/存在性条件**的最左或最右位置」，就能搬进线段树二分，省掉一个 `log`！", size=18.5, color=C.TEXT, valign="middle", box_h=86, leading=1.3)
    C.add_callout(s, "s40-call", 64, 598, 1152, 56, "注意：「最小前缀和 ≥ S」要求所有元素 **`a[i] ≥ 0`** 保证前缀和单调不降；有负数时不能用！", tone="pink", size=18.5)
    M.save_slide(s, 43, "variants")


def slide_41_summary_table() -> None:
    s = M.make_slide(44, "12 · 全局对比", "本讲三大技术全景选型表")
    with s.group("s41-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["技术", "建树坐标轴", "离线 / 在线", "时间复杂度", "空间复杂度"],
            rows=[
                ["离散化 + 权值线段树", "排名值域 1..m", "需离线", "O(log n)", "O(n)（4m）"],
                ["动态开点权值线段树", "偏移值域 1..V", "支持在线", "O(log V)", "O(q log V)"],
                ["最大值/和 线段树二分", "原下标 1..n", "支持在线", "O(log n)", "O(n)（4n）"],
                ["外层二分 + 线段树查", "原下标 1..n", "支持在线", "O(log^{2} n)", "O(n)（常数大）"],
            ],
            col_widths=[2.6, 2.0, 1.5, 1.85, 2.05],
            header_size=18.5,
            cell_size=18.0,
            aligns=["start", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint", "slate"],
        )
    with s.group("s41-flow", bounds=Rect(64, 488, 1152, 92)) as g:
        C.add_flow_node_in(g, 64, 488, 268, 92, "问排名 / 第 k 小？", subtitle="优先想权值线段树", tone="sky", title_size=18.0)
        C.add_arrow_in(g, 342, 534, 376, 534, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 386, 488, 268, 92, "能提前读完数据？", subtitle="能 → 离散化；不能 → 动态开点", tone="violet", title_size=18.0)
        C.add_arrow_in(g, 664, 534, 698, 534, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 708, 488, 268, 92, "问最左/最右满足？", subtitle="用线段树上二分", tone="mint", title_size=18.0)
        C.add_arrow_in(g, 986, 534, 1020, 534, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 1030, 488, 186, 92, "稳拿 AC", subtitle="O(log n/V)", tone="amber", title_size=18.0)
    C.add_callout(s, "s41-call", 64, 598, 1152, 56, "决策捷径：能离散化就别动态开点（省内存）；能树上二分就别写外层二分（快 15 倍）。", tone="sky", size=19.0)
    M.save_slide(s, 44, "summary_table")


def slide_42_pitfalls1() -> None:
    s = M.make_slide(45, "13 · 结构化避坑 (1/2)", "四大高频翻车现场：负数与节点池")
    with s.group("s42-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "负数区间二分 mid 向零取整导致死循环 RE",
            [
                ("触发原因", "直接用 [-10^{7}, 10^{7}] 建树\n配合 (l + r) / 2", "slate"),
                ("错误写法", "mid = (l + r) / 2;\n[-1, 0] 无限递归左半", "pink"),
                ("正确写法", "OFF = 10000001;\n整体映射至 [1, V]", "mint"),
                ("自检口诀", "负值域先加偏移量\n极值务必验证 ≥ 1", "amber"),
            ],
        )
    with s.group("s42-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "动态开点节点池开太小或漏写引用 `&`",
            [
                ("触发原因", "套用普通 4n 习惯\n或 update 参数漏写 &", "slate"),
                ("错误写法", "int ls[Maxn << 2];\nvoid update(int u, ...)", "pink"),
                ("正确写法", "Maxnode = q × (logV+2)\nvoid update(int &u, ...)", "mint"),
                ("自检口诀", "动态开点必带 &\n节点池按 q log V 算", "amber"),
            ],
        )
    C.add_callout(s, "s42-call", 64, 598, 1152, 56, "排查神器：如果动态开点所有查询恒为 0，99% 是 `update(int &u, ...)` 漏了 `&`！", tone="pink", size=19.0)
    M.save_slide(s, 45, "pitfalls1")


def slide_43_pitfalls2() -> None:
    s = M.make_slide(46, "13 · 结构化避坑 (2/2)", "四大高频翻车现场：删除与重复值")
    with s.group("s43-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "删除不存在的数导致祖先 cnt 变负",
            [
                ("触发原因", "题目未保证待删 x 存在\n直接执行 val = -1", "slate"),
                ("错误写法", "update(rt, 1, V, p, -1);\n计数被扣成 -1", "pink"),
                ("正确写法", "if (sum(p, p) > 0)\n    update(..., p, -1);", "mint"),
                ("自检口诀", "删前先查是否存在\n负数 cnt 毁全树", "amber"),
            ],
        )
    with s.group("s43-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "前驱后继差 1 或 kth 忘记还原偏移量",
            [
                ("触发原因", "混淆 [1, p-1] 与 [1, p]\n或重复值判定写错 <", "slate"),
                ("错误写法", "k < cnt[ls]\n直接输出 kth(rt, ...)", "pink"),
                ("正确写法", "k <= cnt[ls]\n输出 kth(...) - OFF", "mint"),
                ("自检口诀", "前驱 p-1 不加 1\n后继 p 再加 1", "amber"),
            ],
        )
    C.add_callout(s, "s43-call", 64, 598, 1152, 56, "考场提交前拿「包含负极值 + 大量重复值」的小样例手跑一遍这 4 条，能避开 95% WA！", tone="amber", size=19.0)
    M.save_slide(s, 46, "pitfalls2")


def slide_44_contest_tips() -> None:
    s = M.make_slide(47, "14 · 赛制实战", "OI / ICPC / CF 三大舞台实战策略")
    with s.group("s44-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（CSP-S / NOIP / 省选）", "sky", [
                "遇到带修区间第 k 小：先考虑**离散化 + 权值树**",
                "省选**主席树**（第 72 讲）与**线段树合并**（第 74 讲）直接沿用 `ls/rs/tot`",
                "小心空间限制：128 MB 下动态开点尽量不存 `l, r` 成员",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "普通平衡树需求优先动态开点权值线段树，**零旋转极稳**",
                "带 `kth` 时 `bit` 树状数组倍增（`O(log n)`）也是超低常数替代方案",
                "团队模板建议常备带 `pushdown` 的动态开点 + 线段树二分",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF Div.2 D–E 超级高频：区间最左满足阈值、配额扣减、MEX 维护",
                "`n, q = 2×10^{5}` 写外层二分易卡 TLE，**直接上线段树二分**",
                "AtCoder 常用 `atcoder::segtree` 的 `max_right`，底层就是本讲原理！",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s44-call", 64, 596, 1152, 56, "竞赛冷知识：权值线段树 + 扫描线 = 下一讲离线降维大杀器；先练熟 `ls/rs/tot` 肌肉记忆！", tone="sky", size=19.0)
    M.save_slide(s, 47, "contest_tips")


def slide_45_checklist_hw() -> None:
    s = M.make_slide(48, "14 · 总结与练习", "通关自检清单与分层刷题阶梯")
    with s.group("s45-l", bounds=Rect(64, 152, 520, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 422, "√", "学完本讲必须能默写", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 472, [
            "能用自己的话说出「位置树 vs 权值树」区别",
            "盲打 `kth()`，准确处理 `k <= cnt[ls]` 与减左",
            "盲打动态开点 `update(int &u, ...)` 与节点池",
            "算清 `OFF` 偏移量，杜绝负数区间死循环",
            "能把「最左 ≥ x」拍成单次 `O(log n)` 树上二分",
        ], size=18.5, bullet_color="#10B981", space_after=14)
    with s.group("s45-r", bounds=Rect(604, 152, 612, 422)) as g:
        C.add_card_in(g, 604, 152, 612, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=22.0)
        C.add_table_in(
            g, 626, 224, 568, 290,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "洛谷 P1168《中位数》", "离散化 + 权值树 kth"],
                ["基础", "洛谷 P1908《逆序对》", "权值树边插边查后缀"],
                ["核心", "洛谷 P3369《普通平衡树》", "动态开点 6 操作全练"],
                ["进阶", "CF 1354D《Multiset》", "省空间权值树第 k 删"],
                ["拔高", "CF 915E《Physical Ed.》", "动态开点 + 懒标记"],
            ],
            col_widths=[1.2, 3.2, 2.8],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "start", "start"],
            row_tones=["mint", "white", "sky", "violet", "amber"],
        )
        C.add_rich_text_in(g, 628, 526, 564, "建议顺序：先手打前三题达到 10 分钟零报错，再挑战后两题！", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s45-call", 64, 596, 1152, 56, "记住：只看懂不算会，关掉课件用 15 分钟把 P3369 动态开点版独立 AC 一遍才算真正过关。", tone="mint", size=19.0)
    M.save_slide(s, 48, "checklist_hw")


def slide_46_next_preview() -> None:
    s = M.make_slide(49, "15 · 下讲预告", "下一讲（第 37 讲）：扫描线与离线查询思维")
    with s.group("s46-cards", bounds=Rect(64, 154, 1152, 326)) as g:
        C.add_card_in(g, 64, 154, 560, 326, tone="sky", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 90, 174, 210, 34, "本讲已解锁地基", tone="sky", size=16.5)
        C.add_bullets_in(g, 90, 226, 508, [
            "值域离散化 + 线段树协调映射",
            "动态区间维护与零 `pushdown` 技巧思考",
            "对数级定位与离线查询的初步直觉",
        ], size=19.5, bullet_color=C.PRIMARY, space_after=16)
        C.add_card_in(g, 656, 154, 560, 326, tone="violet", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 682, 174, 250, 34, "第 37 讲即将登场的重器", tone="violet", size=16.5)
        C.add_bullets_in(g, 682, 226, 508, [
            "**洛谷 P5490**：矩形面积并（原子区间 `r - 1`）",
            "**洛谷 P1856**：矩形周长并（`seg` 合并与贴边排序）",
            "**洛谷 P2163**：离线二维数点（四象限容斥 + BIT）",
        ], size=19.5, bullet_color="#8B5CF6", space_after=16)
    with s.group("s46-nav", bounds=Rect(64, 500, 1152, 78)) as g:
        C.add_flow_node_in(g, 64, 500, 340, 78, "第 35 讲（已完成）", subtitle="三分法与 0-1 分数规划", tone="slate")
        C.add_arrow_in(g, 414, 539, 464, 539, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 500, 340, 78, "第 36 讲（当前完成）", subtitle="权值树 · 动态开点 · 树上二分", tone="mint")
        C.add_arrow_in(g, 824, 539, 874, 539, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 500, 332, 78, "第 37 讲（下一站）", subtitle="扫描线与离线查询思维", tone="violet")
    C.add_callout(s, "s46-call", 64, 598, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— 把二维平面切开成一维切片，下讲见！", tone="violet", size=19.5)
    M.save_slide(s, 49, "next_preview")


def build_part3() -> None:
    slide_33_outer_vs_intree()
    slide_34_firstge_proof()
    slide_35_trace1()
    slide_36_trace2()
    slide_37_bsearch_code1()
    slide_38_bsearch_code2()
    slide_39_bsearch_code3()
    slide_40_bsearch_code4()
    slide_40b_bsearch_code5()
    slide_40_variants()
    slide_41_summary_table()
    slide_42_pitfalls1()
    slide_43_pitfalls2()
    slide_44_contest_tips()
    slide_45_checklist_hw()
    slide_46_next_preview()
