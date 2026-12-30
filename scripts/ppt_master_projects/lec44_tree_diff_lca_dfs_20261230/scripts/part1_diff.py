"""Part 1 (Slides 1–10): Cover, Map, Tree Point/Edge Diff & Luogu P3128."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 44 讲",
        title_lines=["树上差分、离线 LCA", "与 DFS 序"],
        subtitle_en="Tree Diff, Tarjan Offline LCA & DFS Order",
        intro="把序列差分与树状数组原封不动搬到树上！\n掌握 4 端点树上差分、并查集离线 LCA 与 DFS 序拉平子树。",
        tags=[("点/边差分", "sky"), ("Tarjan LCA", "violet"), ("DFS 序 + BIT", "mint")],
        title_size=48.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "核心结构预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 240, tone="white", radius=14, border_w=1.2)
    nodes = {
        "1": (976, 232, "1", "sky"),
        "2": (886, 304, "2", "mint"),
        "3": (1066, 304, "3", "violet"),
        "4": (836, 378, "4", "mint"),
        "5": (936, 378, "5", "mint"),
    }
    edges = [
        ("1", "2", "#4A90E2", 2.4, None, False),
        ("1", "3", "#8B5CF6", 2.4, None, False),
        ("2", "4", "#10B981", 2.4, None, False),
        ("2", "5", "#10B981", 2.4, None, False),
    ]
    M.draw_graph(pv, nodes, edges, r=20.0, size=17.0)
    M.pill_tag(pv, 976, 428, 276, 26, "子树(2) = 区间 [dfn 2 .. out 4]", tone="mint", size=16.0)
    C.add_card_in(pv, 764, 454, 424, 52, tone="violet", radius=12)
    C.add_rich_text_in(pv, 780, 454, 392, "d[u]++  d[v]++  d[lca]--  d[fa[lca]]--", size=16.0, bold=True, color="#6D28D9", latin_font=C.F_CODE, align="center", valign="middle", box_h=52, leading=1.0)
    for i, (lbl, tn) in enumerate([("P3128 差分", "sky"), ("Tarjan LCA", "violet"), ("DFS 序 BIT", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "树上三大高频利器：离线差分 · 离线 LCA · 子树拉平")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 224)) as g:
        specs = [
            ("1", "树上点/边差分", "sky", "O(1) 路径标记", "4 个端点加减代替整条路径暴力加；\n一遍 DFS 子树求和还原全树。"),
            ("2", "Tarjan 离线 LCA", "violet", "O(n + q × α(n))", "DFS + 并查集一次遍历答齐所有询问，\n极简常数、无需倍增 ST 表。"),
            ("3", "DFS 序 + 树状数组", "mint", "子树变连续区间", "进出时间戳 [dfn[u], out[u]] 拍平子树，\n单点改 + 子树查直接套 BIT！"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (num, tt, tn, sub, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            by = M.card_with_badge(g, x, 148, cw, 224, num, tt, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_chip_in(g, x + 20, by + 4, 196, 28, sub, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, by + 46, cw - 40, desc, size=17.5, color=C.TEXT_SUB, leading=1.42)
    with s.group("s2-flow", bounds=Rect(64, 404, 1152, 148)) as g:
        C.add_card_in(g, 64, 404, 1152, 148, tone="white", radius=16)
        C.add_chip_in(g, 88, 422, 224, 28, "树上问题降维全景路线", tone="sky", size=16.0)
        steps = [
            ("静态路径加", "树上点/边差分", "sky"),
            ("批量求 LCA", "Tarjan 离线", "violet"),
            ("动态子树查", "DFS 序 + BIT", "mint"),
            ("动态路径改", "重链剖分(第53讲)", "amber"),
        ]
        nw, gap = 242, 34
        for i, (t1, t2, tn) in enumerate(steps):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 462, nw, 70, t1, subtitle=t2, tone=tn, title_size=18.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 497, x + nw + gap - 4, 497, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "核心思想：树上没有下标顺序，我们就靠 **LCA 拆分路径**、靠 **DFS 时间戳强造区间顺序**！", tone="sky", size=18.5)
    M.save_slide(s, 2, "map")


def slide_03_diff_intuition() -> None:
    s = M.make_slide(3, "02 · 树上点差分", "4 个端点标记怎么等价于路径 (u, v) 全体 +1？")
    with s.group("s3-diag", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 174, 286, 30, "自底向上求子树和，标记自动抵消", tone="sky", size=16.0)
        nodes = {
            "f": (344, 240, "fa", "pink"),
            "w": (344, 326, "lca", "violet"),
            "u": (214, 426, "u", "mint"),
            "v": (474, 426, "v", "mint"),
        }
        edges = [
            ("f", "w", "#E86CA0", 2.6, "5,4", False),
            ("w", "u", "#10B981", 3.4, None, False),
            ("w", "v", "#10B981", 3.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=24.0, size=17.0)
        M.pill_tag(g, 412, 240, 62, 26, "-1", tone="pink", size=16.0)
        M.pill_tag(g, 412, 326, 62, 26, "-1", tone="violet", size=16.0)
        M.pill_tag(g, 152, 426, 62, 26, "+1", tone="mint", size=16.0)
        M.pill_tag(g, 536, 426, 62, 26, "+1", tone="mint", size=16.0)
        C.add_rich_text_in(g, 88, 494, 512, "合并到 `lca`：`+1 + 1 - 1 = +1` √\n再往上到 `fa[lca]`：`+1 - 1 = 0` √（完美归零！）", size=17.5, bold=True, color="#047857", align="center", leading=1.38)
    with s.group("s3-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "推", "一步步验算每个节点收到的增量", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 680, by + 14, 512, [
            "路径 `u → lca`（不含 `lca`）：只含 `u` → **净 `+1`**",
            "路径 `v → lca`（不含 `lca`）：只含 `v` → **净 `+1`**",
            "`w = lca`：左右 `+1, +1` 再 `d[w]--` → **净得 `+1`**！",
            "`fa[w]` 及更高祖先：再 `d[fa[w]]--` → **净得 `0`**！",
        ], size=18.0, bullet_color="#10B981", space_after=15)
        C.add_card_in(g, 680, 466, 512, 76, tone="sky", radius=12)
        C.add_rich_text_in(g, 696, 466, 480, "前提：`fa[root][0] = 0`（数组下标 0 合法）！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=76, leading=1.0)
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "口诀：**「点差分 4 笔：`u+1, v+1, lca-1, fa[lca]-1`，最后一遍 DFS 自底向上加！」**", tone="mint", size=18.5)
    M.save_slide(s, 3, "diff_intuition")


def slide_04_point_vs_edge() -> None:
    s = M.make_slide(4, "02 · 点差分 vs 边差分", "一字之差极易写错：边差分必须把边权下放给儿子！")
    with s.group("s4-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["对比维度", "树上点差分", "树上边差分"],
            rows=[
                ["修改对象", "路径 `u → v` 上全部**节点**", "路径 `u → v` 上全部**边**"],
                ["信息存放位置", "直接存在节点 `u` 自身", "**下放给边更深的儿子节点**"],
                ["4 / 3 笔标记", "`d[u]++, d[v]++, d[w]--, d[fa[w]]--`", "`d[u]++, d[v]++, d[w] -= 2`"],
                ["是否覆盖 lca 自身？", "**是**（净得 +1）", "**否**（lca 上方的边不算！）"],
                ["还原方式", "一遍 DFS 后序累加 `d[u] += d[v]`", "一遍 DFS 后序累加 `d[u] += d[v]`"],
            ],
            col_widths=[2.2, 3.9, 3.9],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center"],
            row_tones=["slate", "sky", "violet", "pink", "mint"],
        )
    with s.group("s4-tip", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_rich_text_in(g, 90, 488, 1100, "记忆窍门：边差分时，**节点 `u` 代表「`u` 到 `fa[u]` 的那条头顶边」**，所以 `lca` 头顶的边根本不在路径内 → 直接减 2 彻底归零！", size=18.0, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "顺手核对：求完边差分后，根节点 `1` 的 `d[1]` 恒为 `0`（因为根节点没有头顶边）！", tone="amber", size=18.5)
    M.save_slide(s, 4, "point_vs_edge")


def slide_05_p3128_stmt() -> None:
    s = M.make_slide(5, "03 · 母题一 P3128", "洛谷 P3128《Max Flow P》：树上点差分模板")
    with s.group("s5-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "一棵 `n` 个节点的树（`n ≤ 5 × 10^{4}`）",
            "`m` 条牛奶运输路径 `(u, v)`（`m ≤ 10^{5}`）",
            "每条路径给经过的所有节点压力 **`+1`**",
            "求全树所有节点中的**最大压力值**",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 88, 444, 512, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "实测样例（`5` 点 `10` 条路径，边 `3-4,1-5,4-2,5-4`）：\n节点 `4` 被经过最多 → 输出 **`9`** √", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.42)
    with s.group("s5-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "步", "三步离线通关法", tone="violet", accent_top="#8B5CF6")
        steps = [
            ("Step 1 · 预处理倍增", "一次 `dfs1(1, 0)` 建 `dep[]` 和 `fa[][17]`", "sky"),
            ("Step 2 · O(m log n) 差分", "每条 `(u, v)` 算 `w = lca(u, v)` 打 4 标记", "violet"),
            ("Step 3 · O(n) 还原答案", "`dfs2(1, 0)` 后序累加取 `max(ans, d[u])`", "mint"),
        ]
        for i, (t1, t2, tn) in enumerate(steps):
            cy = by + 20 + i * 88
            C.add_card_in(g, 680, cy, 512, 72, tone=tn, radius=12)
            C.add_rich_text_in(g, 700, cy + 12, 472, t1, size=18.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 700, cy + 40, 472, t2, size=16.5, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "复杂度：`O((n + m) log n)`，相比暴力跳路径 `O(n m)` 快了整整**几千倍**！", tone="sky", size=19.0)
    M.save_slide(s, 5, "p3128_stmt")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_diff_intuition()
    slide_04_point_vs_edge()
    slide_05_p3128_stmt()
    M.add_code_slide(
        6, "03 · 母题一代码 (1/5)", "P3128 源码：链式前向星与倍增数组", "p3128_code1",
        M.P3128_CODE, "p3128_diff.cpp", 1, 15, [4, 5, 14, 15],
        "极简存图", ["无向树边数组开 `Maxn * 2 + 5`", "`fa[Maxn+5][17]`（`2^{16} = 65536 > 50000`）", "`d[]` 全局默认 `0` 免清空"],
        "为何用 fa[u][0] = f？", "第 `15` 行存直接父亲，后面 `d[fa[w][0]]--` 遇到 `w = 1` 时刚好访问 `d[0]` 安全无越界！",
        "记住：`n = 50000` 时倍增上界 `16` 足够，省内存又快。", "sky",
    )
    M.add_code_slide(
        7, "03 · 母题一代码 (2/5)", "P3128 源码：dfs1 预处理倍增与 lca()", "p3128_code2",
        M.P3128_CODE, "p3128_diff.cpp", 16, 30, [17, 26, 27, 28, 29, 30],
        "倍增 LCA 上半", ["第 17 行：`fa[u][k] = fa[fa[u][k-1]][k-1]`", "第 26–28 行：深点 `u` 上跳至同深度", "第 29–30 行：若 `u == v` 直接返回"],
        "为何先跳 depth？", "因为只有两人站到同一层后，同步按 `2^{k}` 往上跳才不会错过公共祖先！",
        "复习第 19 讲：`dep[0] == 0`，跳出根会停在 `0` 绝不会过头！", "violet",
    )
    M.add_code_slide(
        8, "03 · 母题一代码 (3/5)", "P3128 源码：lca() 结尾与 dfs2() 还原", "p3128_code3",
        M.P3128_CODE, "p3128_diff.cpp", 31, 45, [32, 33, 43, 44],
        "后序累加是关键", ["第 32–33 行：不相等就一起跳", "第 43 行：**先递归完所有儿子** `dfs2(v, u)`", "第 44 行：再执行 `d[u] += d[v]`"],
        "千万别写反顺序！", "如果把 `d[u] += d[v]` 写在递归前面，儿子还没算完子树和，父亲就会全漏加！",
        "口诀：**「先深挖儿子，再收割汇总！」**", "mint",
    )
    M.add_code_slide(
        9, "03 · 母题一代码 (4/5)", "P3128 源码：读树与初始化", "p3128_code4",
        M.P3128_CODE, "p3128_diff.cpp", 46, 60, [46, 54, 58, 59],
        "标准建树框架", ["第 46 行：回溯完儿子立即更新 `ans`", "第 54 行：读入 `n - 1` 条无向边", "第 58–59 行：双向 `add(u,v)` 与 `add(v,u)`"],
        "为什么不用 memset(head, -1)？", "边编号 `tot` 从 `1` 开始（`++tot`），所以 `0` 天然就是空指针，循环写 `for (i = head[u]; i; i = nex[i])`！",
        "这种 `0` 作空指针的链式前向星写法更短、更不易忘 `init()`！", "sky",
    )
    M.add_code_slide(
        10, "03 · 母题一代码 (5/5)", "P3128 源码：四笔差分标记与实测验收", "p3128_code5",
        M.P3128_CODE, "p3128_diff.cpp", 61, 75, [66, 67, 68, 69, 70],
        "灵魂 5 行", ["第 66 行：`int w = lca(u, v);`", "第 67–68 行：`d[u]++; d[v]++;`", "第 69–70 行：`d[w]--; d[fa[w][0]]--;`"],
        "实测验收结果", "测试样例（`5 10`）→ **`9`** √\n`-Wall -Wextra -Werror` 零警告！",
        "P3128 树上点差分满分通关！下面学习无需倍增 ST 表的 Tarjan 离线 LCA。", "mint",
    )
