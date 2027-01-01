"""Visual teaching slides added to Lecture 38 (5 slides -> total 40)."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_05_reroot_shift_viz() -> None:
    s = M.make_slide(5, "02 · 换根差量对比", "一图秒懂：根从 u 移向儿子 v 时，两侧贡献相反！")
    with s.group("s5v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_card_in(g, 112, 212, 460, 212, tone="mint", radius=16, border_w=2.0)
        C.add_rich_text_in(g, 140, 240, 404, "v 子树内部（共 siz[v] 个点）", size=20.0, bold=True, color="#047857", align="center", leading=1.0)
        C.add_rich_text_in(g, 140, 294, 404, "每个点到新根 v 的距离全部 **-1**\n总变化量 = **`-siz[v]`**", size=18.5, color=C.TEXT, align="center", leading=1.45)
        C.add_card_in(g, 708, 212, 460, 212, tone="pink", radius=16, border_w=2.0)
        C.add_rich_text_in(g, 736, 240, 404, "v 子树外部（共 n - siz[v] 个点）", size=20.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
        C.add_rich_text_in(g, 736, 294, 404, "每个点到新根 v 的距离全部 **+1**\n总变化量 = **`+(n - siz[v])`**", size=18.5, color=C.TEXT, align="center", leading=1.45)
        C.add_card_in(g, 112, 456, 1056, 86, tone="sky", radius=14)
        C.add_rich_text_in(g, 140, 456, 1000, "合并净变化：`Δ = (n - siz[v]) - siz[v] = n - 2 × siz[v]`  →  `f[v] = f[u] + n - 2LL × siz[v]`", size=19.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s5v-call", 64, 598, 1152, 56, "口诀：**「换根一步只动边两侧：子树内减 siz，子树外加 n-siz！」**", tone="sky", size=18.5)
    M.save_slide(s, 5, "reroot_shift_viz")


def slide_07_reroot_2pass_flow_viz() -> None:
    s = M.make_slide(7, "03 · 二次扫描时序", "dfs1 后序汇总 vs dfs2 先序换根：顺序绝对不能写反！")
    with s.group("s7v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_flow_node_in(g, 112, 212, 310, 108, "第 1 遍：dfs1 (后序)", subtitle="先递归儿子 → 回溯算 siz[u] 和 f[1]", tone="sky", title_size=18.5, sub_size=15.5)
        C.add_arrow_in(g, 430, 266, 476, 266, color="#8B5CF6", width=3.0)
        C.add_flow_node_in(g, 484, 212, 310, 108, "第 2 遍：dfs2 (先序)", subtitle="先由 f[u] 算 f[v] → 再递归儿子 v", tone="violet", title_size=18.5, sub_size=15.5)
        C.add_arrow_in(g, 802, 266, 848, 266, color="#10B981", width=3.0)
        C.add_flow_node_in(g, 856, 212, 310, 108, "扫一遍 f[1..n]", subtitle="取 max 且平局保留最小编号", tone="mint", title_size=18.5, sub_size=15.5)
        C.add_card_in(g, 112, 368, 1054, 156, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 144, 398, 990, "高频翻车对比：\n• `dfs1` 必须在递归 **之后** 执行 `siz[u] += siz[v]`（自底向上收账）\n• `dfs2` 必须在递归 **之前** 执行 `f[v] = f[u] + ...`（自顶向下发答案）", size=18.5, bold=True, color="#BE2E6B", leading=1.45)
    C.add_callout(s, "s7v-call", 64, 598, 1152, 56, "记牢「**先收后发**」四个字，两遍 DFS 绝不会再把前后顺序写反！", tone="violet", size=18.5)
    M.save_slide(s, 7, "reroot_2pass_flow_viz")


def slide_18_knapsack_lca_o_nm_viz() -> None:
    s = M.make_slide(18, "05 · O(nm) 直观图", "为什么树上背包不是 O(nm^{2})？每对点只在 LCA 相遇 1 次！")
    with s.group("s18v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_table_in(
            g, 96, 196, 1088, 224,
            headers=["内层循环写法", "n=3000, m=3000 计算量", "真实复杂度", "评测结果"],
            rows=[
                ["写死 for i=1..m; for j=0..m", "2.7 × 10^{10}", "O(n m^{2})", "必 TLE！"],
                ["卡死 min(m+1, siz[u]) 与 siz[v]", "约 4.5 × 10^{6}", "真 O(n m)", "毫秒级 AC √"],
            ],
            col_widths=[3.2, 2.4, 2.0, 2.0],
            header_size=18.0, cell_size=17.5,
            aligns=["center"] * 4,
            row_tones=["pink", "mint"],
        )
        C.add_card_in(g, 96, 452, 1088, 86, tone="mint", radius=12)
        C.add_rich_text_in(g, 120, 452, 1040, "黄金顺序：先算 `limU / limV` → 转移到 `tmp[]` → 拷回 `dp[u]` → **最后才执行 `siz[u] += siz[v]`**！", size=18.0, bold=True, color="#047857", align="center", valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s18v-call", 64, 598, 1152, 56, "证明核心：任意一对来自不同子树的节点 `(x, y)`，全局只在它们唯一的 `LCA(x, y)` 处配对 1 次！", tone="mint", size=18.5)
    M.save_slide(s, 18, "knapsack_lca_o_nm_viz")


def slide_26_pseudotree_cut_edge_viz() -> None:
    s = M.make_slide(26, "07 · 断环示意卡", "基环树剪开唯一环边 (rt1, rt2)：秒变普通树跑两次 DP！")
    with s.group("s26v-main", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_flow_node_in(g, 112, 212, 290, 96, "基环树连通块", subtitle="n 个点、n 条边（含 1 个环）", tone="amber", title_size=18.5, sub_size=15.5)
        C.add_arrow_in(g, 410, 260, 470, 260, color="#E86CA0", width=3.0)
        M.pill_tag(g, 440, 188, 92, 24, "banEdge", tone="pink", size=13.5)
        C.add_flow_node_in(g, 478, 212, 290, 96, "屏蔽 (rt1, rt2) 双向", subtitle="同时拦住 banEdge 与 ^1", tone="pink", title_size=18.0, sub_size=15.5)
        C.add_arrow_in(g, 776, 260, 836, 260, color="#10B981", width=3.0)
        C.add_flow_node_in(g, 844, 212, 322, 96, "max(dp[rt1][0], dp[rt2][0])", subtitle="覆盖全部 3 种合法选法", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_card_in(g, 112, 368, 1054, 154, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_bullets_in(g, 144, 396, 990, [
            "**为什么必须 `tot = 1`？** 边从 `2` 开始编号，反向边永远是 `i ^ 1`，彻底免疫二元环重边陷阱！",
            "**为什么外层循环 `1..n`？** 题目给的是基环树**森林**，必须把每个未访问的连通块答案全部累加！",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
    C.add_callout(s, "s26v-call", 64, 598, 1152, 56, "这一招「**断 1 边 + 强行不选两端取 max**」是所有基环树最大独立集题的终极通用解法！", tone="violet", size=18.5)
    M.save_slide(s, 26, "pseudotree_cut_edge_viz")


def slide_36_tree_dp_decision_flow() -> None:
    s = M.make_slide(36, "09 · 树形 DP 决策图", "考场拿到树 / 基环树 DP 题：3 秒选中唯一正解！")
    with s.group("s36v-flow", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16)
        C.add_flow_node_in(g, 436, 178, 408, 66, "读题：图的边数等于 n - 1 还是 n？", subtitle="先区分「普通树」vs「基环树森林」", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 520, 244, 290, 300, color="#4A90E2", width=2.8)
        C.add_arrow_in(g, 760, 244, 990, 300, color="#10B981", width=2.8)
        M.pill_tag(g, 234, 268, 126, 26, "普通树 (n-1)", tone="sky", size=14.5)
        M.pill_tag(g, 1046, 268, 126, 26, "基环树 (n)", tone="mint", size=14.5)
        C.add_flow_node_in(g, 108, 306, 364, 72, "是全点当根还是有容量 k 限制？", subtitle="决定换根 vs 树上背包", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_flow_node_in(g, 808, 306, 364, 72, "基环树断环边 DP（tot = 1）", subtitle="banEdge 与 ^1 双向屏蔽", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 210, 378, 200, 444, color="#4A90E2", width=2.6)
        C.add_arrow_in(g, 370, 378, 460, 444, color="#8B5CF6", width=2.6)
        C.add_arrow_in(g, 990, 378, 990, 444, color="#10B981", width=2.6)
        C.add_flow_node_in(g, 88, 452, 236, 80, "换根 DP", subtitle="dfs1 后序 + dfs2 先序", tone="sky", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 344, 452, 236, 80, "树上背包 O(nm)", subtitle="tmp[] + 卡死 siz 上界", tone="violet", title_size=17.0, sub_size=15.0)
        C.add_flow_node_in(g, 760, 452, 412, 80, "max(dp[rt1][0], dp[rt2][0])", subtitle="外层扫 1..n 防漏孤立环 · 免疫二元环", tone="mint", title_size=17.0, sub_size=15.0)
    C.add_callout(s, "s36v-call", 64, 598, 1152, 56, "掌握这四条分支，第 26 讲 + 第 38 讲已覆盖竞赛中几乎全部常规树形 DP 考题！", tone="sky", size=18.5)
    M.save_slide(s, 36, "tree_dp_decision_flow")


def build_vis() -> None:
    slide_05_reroot_shift_viz()
    slide_07_reroot_2pass_flow_viz()
    slide_18_knapsack_lca_o_nm_viz()
    slide_26_pseudotree_cut_edge_viz()
    slide_36_tree_dp_decision_flow()
