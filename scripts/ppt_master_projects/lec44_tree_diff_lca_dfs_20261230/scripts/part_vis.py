"""Visual teaching slides added to Lecture 44 (pages 4, 6, 14, 15, 24, 36)."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_04_node_diff_cancel_viz() -> None:
    s = M.make_slide(4, "02 · 点差分图解", "自底向上汇总动画：4 笔标记怎样在全树精确抵消？")
    with s.group("s4v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 290, 30, "Step 1：只打 4 个差分标记 d[]", tone="sky", size=16.0)
        nodes = {
            "1": (344, 236, "1", "pink"),
            "2": (344, 326, "2", "violet"),
            "3": (214, 424, "3", "mint"),
            "4": (474, 424, "4", "mint"),
            "5": (154, 514, "5", "slate"),
        }
        edges = [
            ("1", "2", "#E86CA0", 2.6, "5,4", False),
            ("2", "3", "#10B981", 3.4, None, False),
            ("2", "4", "#10B981", 3.4, None, False),
            ("3", "5", "#CBD5E1", 2.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22.0, size=17.0)
        M.pill_tag(g, 416, 236, 86, 26, "d = -1", tone="pink", size=14.5)
        M.pill_tag(g, 416, 326, 86, 26, "d = -1", tone="violet", size=14.5)
        M.pill_tag(g, 142, 424, 86, 26, "d = +1", tone="mint", size=14.5)
        M.pill_tag(g, 546, 424, 86, 26, "d = +1", tone="mint", size=14.5)
        M.pill_tag(g, 224, 514, 82, 26, "d = 0", tone="slate", size=14.5)
    with s.group("s4v-r", bounds=Rect(656, 150, 560, 424)) as g:
        C.add_card_in(g, 656, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 170, 320, 30, "Step 2：后序累加后的真实值 val[]", tone="mint", size=16.0)
        nodes2 = {
            "1": (936, 236, "1", "slate"),
            "2": (936, 326, "2", "mint"),
            "3": (806, 424, "3", "mint"),
            "4": (1066, 424, "4", "mint"),
            "5": (746, 514, "5", "slate"),
        }
        edges2 = [
            ("1", "2", "#CBD5E1", 2.4, None, False),
            ("2", "3", "#10B981", 3.4, None, False),
            ("2", "4", "#10B981", 3.4, None, False),
            ("3", "5", "#CBD5E1", 2.2, None, False),
        ]
        M.draw_graph(g, nodes2, edges2, r=22.0, size=17.0)
        M.pill_tag(g, 1008, 236, 86, 26, "val = 0", tone="slate", size=14.5)
        M.pill_tag(g, 1008, 326, 86, 26, "val = 1", tone="mint", size=14.5)
        M.pill_tag(g, 734, 424, 86, 26, "val = 1", tone="mint", size=14.5)
        M.pill_tag(g, 1138, 424, 86, 26, "val = 1", tone="mint", size=14.5)
        M.pill_tag(g, 816, 514, 82, 26, "val = 0", tone="slate", size=14.5)
    C.add_callout(s, "s4v-call", 64, 598, 1152, 56, "颜色图例：绿色 = 路径 (3, 4) 净增 +1；灰/粉 = 路径外归零（lca=2 恰好 +1，fa[2]=1 归 0）！", tone="mint", size=18.5)
    M.save_slide(s, 4, "node_diff_cancel_viz")


def slide_06_edge_diff_pushdown_viz() -> None:
    s = M.make_slide(6, "02 · 边差分图解", "把边权下放给更深儿子：为何只需 3 笔标记？")
    with s.group("s6v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 170, 310, 30, "每个节点代表它头顶的那条父边", tone="violet", size=16.0)
        nodes = {
            "1": (344, 244, "1", "slate"),
            "2": (344, 336, "2", "violet"),
            "3": (214, 434, "3", "mint"),
            "4": (474, 434, "4", "mint"),
        }
        edges = [
            ("1", "2", "#CBD5E1", 2.4, "5,4", False),
            ("2", "3", "#10B981", 3.8, None, False),
            ("2", "4", "#10B981", 3.8, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22.0, size=17.0)
        M.pill_tag(g, 434, 244, 108, 26, "无头顶边", tone="slate", size=14.5)
        M.pill_tag(g, 424, 336, 92, 26, "d = -2", tone="violet", size=14.5)
        M.pill_tag(g, 138, 434, 88, 26, "d = +1", tone="mint", size=14.5)
        M.pill_tag(g, 550, 434, 88, 26, "d = +1", tone="mint", size=14.5)
        C.add_rich_text_in(g, 88, 504, 512, "合并到 lca=2：`+1 + 1 - 2 = 0`（头顶边 (1,2) 不算！）", size=17.5, bold=True, color="#6D28D9", align="center", leading=1.0)
    with s.group("s6v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "比", "点差分 vs 边差分一图速判", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 680, by + 16, 512, 224,
            headers=["场景", "打标记", "lca 节点值"],
            rows=[
                ["点差分", "u+1, v+1, w-1, fa-1", "1（计入）"],
                ["边差分", "u+1, v+1, w-2", "0（排除）"],
            ],
            col_widths=[1.4, 2.8, 1.8],
            header_size=17.5, cell_size=17.0,
            aligns=["center", "center", "center"],
            row_tones=["sky", "violet"],
        )
        C.add_card_in(g, 680, 456, 512, 92, tone="amber", radius=12)
        C.add_rich_text_in(g, 700, 456, 472, "自检铁律：边差分还原后，根 `1` 的 `d[1]` 必恒为 `0`！\n若非 `0`，说明某条路径漏减或 `lca` 算错。", size=17.5, bold=True, color="#B45309", align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s6v-call", 64, 598, 1152, 56, "口诀：**「边权下放给儿子，lca 头顶不算数，直接 `d[w] -= 2` 归零！」**", tone="violet", size=18.5)
    M.save_slide(s, 6, "edge_diff_pushdown_viz")


def slide_14_tarjan_3color_f1() -> None:
    s = M.make_slide(14, "04 · 三色追踪 (1/2)", "Tarjan 帧 1：深搜到节点 5，3 已退出并挂向 1")
    with s.group("s14v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 170, 290, 30, "此时：处理节点 5 的询问 (3, 5)", tone="sky", size=16.0)
        nodes = {
            "4": (344, 248, "4", "sky"),
            "1": (234, 348, "1", "sky"),
            "2": (454, 348, "2", "slate"),
            "3": (154, 458, "3", "mint"),
            "5": (314, 458, "5", "sky"),
        }
        edges = [
            ("4", "1", "#4A90E2", 3.0, None, False),
            ("4", "2", "#CBD5E1", 2.2, "5,4", False),
            ("1", "3", "#10B981", 3.0, None, False),
            ("1", "5", "#4A90E2", 3.0, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22.0, size=17.5)
        M.pill_tag(g, 154, 514, 108, 26, "p[3] = 1", tone="mint", size=14.5)
        M.pill_tag(g, 454, 404, 102, 26, "vis = 0", tone="slate", size=14.5)
    with s.group("s14v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "1", "此刻三色图例与并查集状态", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 680, by + 10, 512, [
            "蓝色 `vis=1`：`{4, 1, 5}`（当前递归栈上）",
            "绿色 `vis=2`：`{3}`（已退出，执行过 `p[3]=1`）",
            "灰色 `vis=0`：`{2}`（尚未访问，跳过相关询问）",
            "在 `5` 查 `(3, 5)`：`vis[3] == 2` → **`findFa(3) = 1` √**",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 680, 454, 512, 92, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, 454, 472, "询问 `(3, 5)` 立即得出正确答案：`lca = 1`！\n此时 `(3, 2)` 因 `vis[2] == 0` 暂不处理。", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s14v-call", 64, 598, 1152, 56, "关键保证：只要 `3` 已经退出而 `5` 还在栈上，`findFa(3)` 一定会停在两者最近的公共祖先！", tone="sky", size=18.5)
    M.save_slide(s, 14, "tarjan_3color_f1")


def slide_15_tarjan_3color_f2() -> None:
    s = M.make_slide(15, "04 · 三色追踪 (2/2)", "Tarjan 帧 2：整棵子树 1 退出并挂向 4，答出 (3, 2)")
    with s.group("s15v-l", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 290, 30, "此时：处理节点 2 的询问 (3, 2)", tone="mint", size=16.0)
        nodes = {
            "4": (344, 248, "4", "sky"),
            "1": (234, 348, "1", "mint"),
            "2": (454, 348, "2", "sky"),
            "3": (154, 458, "3", "mint"),
            "5": (314, 458, "5", "mint"),
        }
        edges = [
            ("4", "1", "#10B981", 3.0, None, False),
            ("4", "2", "#4A90E2", 3.0, None, False),
            ("1", "3", "#10B981", 3.0, None, False),
            ("1", "5", "#10B981", 3.0, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22.0, size=17.5)
        M.pill_tag(g, 146, 348, 92, 26, "p[1] = 4", tone="mint", size=14.5)
        M.pill_tag(g, 154, 514, 96, 26, "p[3] = 1", tone="mint", size=14.5)
    with s.group("s15v-r", bounds=Rect(656, 150, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 424, "2", "路径压缩顺势指向根 4", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 680, by + 10, 512, [
            "子树 `1` 全绿退出，执行 `p[1] = 4`",
            "DFS 进入节点 `2`（`vis[2] = 1` 蓝点）",
            "检查询问 `(3, 2)`：`vis[3] == 2` 已绿！",
            "`findFa(3)`：`3 → 1 → 4`，顺便把 `p[3]` 压成 `4`！",
        ], size=18.0, bullet_color="#10B981", space_after=15)
        C.add_card_in(g, 680, 454, 512, 92, tone="violet", radius=12)
        C.add_rich_text_in(g, 700, 454, 472, "所有树边只走 1 次 + 并查集均摊 `O(α(n))`\n总时间复杂度：**`O(n + q · α(n))`**", size=17.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=92, leading=1.38)
    C.add_callout(s, "s15v-call", 64, 598, 1152, 56, "正因合并严格满足 `p[v] = u`（儿指父），才能在任何时刻保证并查集根仍在递归栈上！", tone="mint", size=18.5)
    M.save_slide(s, 15, "tarjan_3color_f2")


def slide_24_dfn_subtree_interval_viz() -> None:
    s = M.make_slide(24, "05 · DFS 序图解", "子树拍平实证：每棵子树都严丝合缝占满一段连续下标")
    with s.group("s24v-top", bounds=Rect(64, 150, 1152, 240)) as g:
        C.add_card_in(g, 64, 150, 1152, 240, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 170, 320, 30, "拉平后的时间戳序列（按 dfn 1..7）", tone="mint", size=16.0)
        C.add_array_strip_in(
            g, 118, 224, ["1", "2", "4", "5", "3", "6", "7"],
            indices=["t=1", "t=2", "t=3", "t=4", "t=5", "t=6", "t=7"],
            tones=["sky", "mint", "mint", "mint", "violet", "violet", "violet"],
            cell_w=120, cell_h=58, gap=14, center_in=(118, 1044), val_size=21.0,
        )
        # Bracket bars for subtree 2 and subtree 3
        g.rect(252, 314, 388, 10, rx=5, fill="#10B981")
        C.add_rich_text_in(g, 252, 330, 388, "子树(2) = [2, 4]（长度 = sz[2] = 3）", size=16.5, bold=True, color="#047857", align="center", leading=1.0)
        g.rect(654, 314, 388, 10, rx=5, fill="#8B5CF6")
        C.add_rich_text_in(g, 654, 330, 388, "子树(3) = [5, 7]（长度 = sz[3] = 3）", size=16.5, bold=True, color="#6D28D9", align="center", leading=1.0)
    with s.group("s24v-bot", bounds=Rect(64, 412, 1152, 162)) as g:
        specs = [
            ("子问题 1 · 单点改 + 子树和", "BIT 维护 dfn[]：upd(dfn[u], x)\n查 qry(out[u]) - qry(dfn[u]-1)", "mint"),
            ("子问题 2 · 子树加 + 单点查", "差分 BIT：add(dfn[u], x)\nadd(out[u]+1, -x)，查 qry(dfn[u])", "sky"),
            ("子问题 3 · 判 v 是否在 u 子树内", "O(1) 一次区间判断：\ndfn[u] <= dfn[v] && dfn[v] <= out[u]", "violet"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, desc, tn) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 412, cw, 162, tone=tn, radius=14, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 20, 434, cw - 40, tt, size=18.0, bold=True, color=C.TONES[tn]["text"], leading=1.1)
            C.add_rich_text_in(g, x + 20, 476, cw - 40, desc, size=16.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s24v-call", 64, 598, 1152, 56, "关键公式：`out[u] = dfn[u] + sz[u] - 1`，DFS 序里绝不需要再给 `out[u]` 执行 `++tim`！", tone="mint", size=18.5)
    M.save_slide(s, 24, "dfn_subtree_interval_viz")


def slide_36_tree_query_decision_flow() -> None:
    s = M.make_slide(36, "08 · 题型决策图", "考场拿到树上维护题：3 秒选中最短、最稳武器！")
    with s.group("s36v-flow", bounds=Rect(64, 150, 1152, 424)) as g:
        C.add_card_in(g, 64, 150, 1152, 424, tone="white", radius=16)
        C.add_flow_node_in(g, 436, 178, 408, 66, "读题：需要在线修改 + 查询吗？", subtitle="先分「离线静态」vs「在线动态」", tone="sky", title_size=18.5, sub_size=16.0)
        C.add_arrow_in(g, 520, 244, 290, 300, color="#10B981", width=2.8)
        C.add_arrow_in(g, 760, 244, 990, 300, color="#8B5CF6", width=2.8)
        M.pill_tag(g, 240, 268, 116, 26, "否（离线）", tone="mint", size=14.5)
        M.pill_tag(g, 1040, 268, 116, 26, "是（在线）", tone="violet", size=14.5)
        C.add_flow_node_in(g, 108, 306, 364, 72, "批量路径加减 / 统计经过次数", subtitle="树上点差分（4 笔）或边差分（3 笔）", tone="mint", title_size=17.5, sub_size=15.5)
        C.add_flow_node_in(g, 808, 306, 364, 72, "在线修改 / 查询的对象是谁？", subtitle="看是「子树」还是「任意路径」", tone="violet", title_size=17.5, sub_size=15.5)
        C.add_arrow_in(g, 290, 378, 290, 444, color="#10B981", width=2.6)
        C.add_arrow_in(g, 910, 378, 760, 444, color="#4A90E2", width=2.6)
        C.add_arrow_in(g, 1070, 378, 1090, 444, color="#F59E0B", width=2.6)
        C.add_flow_node_in(g, 108, 452, 364, 80, "搭配 Tarjan 离线 LCA", subtitle="O(n + q · α(n)) 常数极优省内存", tone="sky", title_size=17.5, sub_size=15.5)
        C.add_flow_node_in(g, 560, 452, 300, 80, "只动子树：DFS 序 + BIT", subtitle="66 行代码，O(log n) 稳拿满分", tone="mint", title_size=17.0, sub_size=15.5)
        C.add_flow_node_in(g, 892, 452, 286, 80, "动任意路径：重链剖分", subtitle="第 55 讲：O(log^{2} n) 通解", tone="amber", title_size=17.0, sub_size=15.5)
    C.add_callout(s, "s36v-call", 64, 598, 1152, 56, "考场黄金原则：**能用树上差分别用 DFS 序，能用 DFS 序别写重链剖分！** 代码越短越稳。", tone="sky", size=18.5)
    M.save_slide(s, 36, "tree_query_decision_flow")


def build_vis() -> None:
    slide_04_node_diff_cancel_viz()
    slide_06_edge_diff_pushdown_viz()
    slide_14_tarjan_3color_f1()
    slide_15_tarjan_3color_f2()
    slide_24_dfn_subtree_interval_viz()
    slide_36_tree_query_decision_flow()
