"""Lecture 54 Part 2 (Slides 17-28): 2-SAT Implication Graph, Contradiction, Topo Order, P4782 & Prefix Opt."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s17_2sat_intro() -> None:
    s = M.make_slide(19, "06 · 2-SAT 建模", "布尔二选一：把逻辑「如果…那么…」画成有向图！")
    with s.group("s17-l", bounds=Rect(64, 156, 568, 412)) as g:
        C.add_card_in(g, 64, 156, 568, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 174, 528, "每个变量拆成 2 个点：`i` (选 0/假) 与 `i+n` (选 1/真)", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes = {
            "x0": (176, 290, "x", "pink"),
            "x1": (176, 408, "x'", "mint"),
            "y0": (512, 290, "y", "pink"),
            "y1": (512, 408, "y'", "mint"),
        }
        edges = [
            ("x0", "y1", C.PRIMARY, 3.4, None, True),
            ("y0", "x1", C.TONES["violet"]["strong"], 3.4, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=24, size=17.0)
        M.pill_tag(g, 344, 240, 176, 28, "约束: x=1 OR y=1", tone="sky", size=14.0)
        C.add_rich_text_in(g, 84, 466, 528, "含义：不选 `x` 就必选 `y'`；不选 `y` 就必选 `x'`！\n底色：粉=`0/假` 节点 · 绿=`1/真` 节点（`x'=x+n`）", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.35)

    with s.group("s17-r", bounds=Rect(656, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 656, 156, 560, 412, "规", "2-SAT 建图铁律：逆否命题成对出现！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 680, by + 12, 512, [
            "任何一条逻辑蕴含 **`A → B`** 都等价于它的逆否命题 **`!B → !A`**。",
            "因此在有向图中连边时，**必须同时连两条对称边！**",
            "一旦 **`x` 和 `x+n`** 互相可达（落入同一个 **SCC**），就会推出 `x → !x → x` 自相矛盾 → **无解！**",
        ], size=16.6, bullet_color=C.TONES["violet"]["strong"], space_after=16)
        M.pill_tag(g, 936, 496, 448, 42, "口诀：连边必须对称成对，自矛盾即无解", tone="violet", size=15.5)

    C.add_callout(s, "s17-call", 64, 594, 1152, 58, "牢记：**如果题目说“每个变量只有两种状态，且任意限制只涉及两个变量” → 99% 是 2-SAT！**", tone="sky", size=18.0)
    M.save_slide(s, 19, "2sat_intro")


def _s18_2sat_edges_table() -> None:
    s = M.make_slide(20, "06 · 2-SAT 建模", "万能连边对照表：常见 6 种逻辑限制一键建图")
    with s.group("s18-t", bounds=Rect(64, 156, 1152, 408)) as g:
        C.add_table_in(
            g, 64, 156, 1152, 408,
            headers=["题目语义限制", "布尔表达式", "需要连的有向边（对称成对）", "记忆口诀"],
            rows=[
                ["x 与 y 至少一个为真", "x = 1 OR y = 1", "!x → y   且   !y → x", "一个假必推另一个真"],
                ["x 与 y 不能同时为真", "!(x = 1 AND y = 1)", "x → !y   且   y → !x", "一个真必推另一个假"],
                ["x 与 y 不能同时为假", "x = 1 OR y = 1", "!x → y   且   !y → x", "等价至少一个为真"],
                ["x 与 y 必须相同", "x == y", "x → y, y → x, !x → !y, !y → !x", "双向等价 4 条边"],
                ["x 与 y 必须不同", "x != y", "x → !y, !y → x, !x → y, y → !x", "双向互斥 4 条边"],
                ["强制 x 必须为真", "x = 1", "!x → x  (单边自矛盾)", "假设假就必推到真"],
            ],
            col_widths=[250, 222, 400, 280],
            header_size=17.5, cell_size=16.2,
            aligns=["center"] * 4,
            row_tones=["sky", "pink", "sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s18-call", 64, 594, 1152, 58, "提示：洛谷 P4782 的统一公式 **`x 为 a 或 y 为 b`** 直接写：`add(x + n*(1-a), y + n*b)` 与其对称边！", tone="mint", size=18.0)
    M.save_slide(s, 20, "2sat_edges_table")


def _s19_2sat_contradiction() -> None:
    s = M.make_slide(21, "06 · 判定无解", "一图看懂：为什么同一个 SCC 会推出无解矛盾？")
    with s.group("s19-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "×", "无解：x 与 x' 落入同一个 SCC 环！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        nodes = {
            "x": (200, 344, "x", "pink"),
            "y": (344, 260, "y", "slate"),
            "x1": (488, 344, "x'", "pink"),
            "z": (344, 428, "z", "slate"),
        }
        edges = [
            ("x", "y", C.TONES["pink"]["strong"], 3.4, None, True),
            ("y", "x1", C.TONES["pink"]["strong"], 3.4, None, True),
            ("x1", "z", C.TONES["pink"]["strong"], 3.4, None, True),
            ("z", "x", C.TONES["pink"]["strong"], 3.4, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.0)
        C.add_rich_text_in(g, 88, 480, 512, "无论选 `x` 还是选 `x'`，沿蕴含边都会推导出自己的**反面**！\n→ **`scc[i] == scc[i + n]` 立刻输出 IMPOSSIBLE！**", size=16.2, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.36)

    with s.group("s19-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "√", "有解：单向链 x → x' 并不矛盾！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "x": (786, 344, "x", "slate"),
            "y": (934, 344, "y", "slate"),
            "x1": (1082, 344, "x'", "mint"),
        }
        edges = [
            ("x", "y", C.TONES["mint"]["strong"], 3.4, None, True),
            ("y", "x1", C.TONES["mint"]["strong"], 3.4, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.0)
        M.pill_tag(g, 1082, 276, 134, 28, "scc 更小 (选它!)", tone="mint", size=14.0)
        C.add_rich_text_in(g, 676, 480, 516, "只要**不选 `x`**、老老实实选 **`x'`**，蕴含关系完全成立！\n→ `x'` 没有往外推出 `x`，**零矛盾，合法！**", size=16.2, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.36)

    C.add_callout(s, "s19-call", 64, 594, 1152, 58, "牢记：**单向 `x → x'` 合法（选 `x'`），双向 `x` 与 `x'` 互相可达才矛盾（无解）！**", tone="amber", size=18.0)
    M.save_slide(s, 21, "2sat_contradiction")


def _s20_2sat_why_smaller() -> None:
    s = M.make_slide(22, "06 · 构造合法解", "为什么输出时必须选 scc[] 编号「更小」的那个取值？")
    with s.group("s20-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "图", "Tarjan 缩点编号 = 逆拓扑序！", tone="sky", accent_top=C.PRIMARY)
        nodes = {
            "A": (176, 326, "A", "slate"),
            "B": (344, 326, "B", "sky"),
            "C": (512, 326, "C", "mint"),
        }
        edges = [
            ("A", "B", C.PRIMARY, 3.6, None, True),
            ("B", "C", C.TONES["mint"]["strong"], 3.6, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=24, size=18.0)
        M.pill_tag(g, 176, 266, 98, 28, "scc = 3", tone="slate", size=14.0)
        M.pill_tag(g, 344, 266, 98, 28, "scc = 2", tone="sky", size=14.0)
        M.pill_tag(g, 512, 266, 98, 28, "scc = 1", tone="mint", size=14.0)
        C.add_rich_text_in(g, 88, 412, 512, "Tarjan **先弹出没有出边的终点 `C`（给最小号 1）**！\n因此若存在蕴含边 `u → v`，必有 **`scc[u] > scc[v]`**！", size=16.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.42)
        C.add_card_in(g, 108, 488, 472, 54, tone="sky", radius=12)

    with s.group("s20-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "证", "绝不出错的贪心赋值法则", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 12, 516, [
            "如果选了**拓扑靠前**的点 `u`（`scc` 大），就必须连带选它后面推导出的所有 `v`（可能误撞到 `!u`）。",
            "如果每次都选**拓扑靠后**的点（**`scc` 编号更小**），它**绝不可能顺着箭头推回到反面**！",
            "代码仅需一行：**`ans[i] = (scc[i + n] < scc[i]);`**",
        ], size=16.6, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 934, 496, 448, 42, "铁律：永远选 scc 编号更小的那个取值！", tone="mint", size=15.5)

    C.add_formula(
        s, "s20-scc-f",
        r"u \to v \implies \mathrm{scc}[u] > \mathrm{scc}[v]",
        120, 492, 448, 46, size=20.0, color=C.PRIMARY_DARK, align="center",
        preview_text="u -> v => scc[u] > scc[v]",
    )
    C.add_callout(s, "s20-call", 64, 594, 1152, 58, "一句话：**Tarjan 弹栈给号是「逆拓扑序」，所以 2-SAT 永远选 `scc` 号更小的那个点！**", tone="mint", size=18.0)
    M.save_slide(s, 22, "2sat_why_smaller")


def _s21_p4782_c1() -> None:
    M.add_code_slide(
        23, "07 · 模板三：P4782", "P4782 代码 (1/3)：Tarjan 求 SCC（栈与 inStk）", "p4782_c1",
        M.P4782_CODE, "p4782.cpp", 8, 23, [10, 11, 12, 19, 21, 22],
        "数组全部开 2 倍！",
        [
            "共 `2n` 个点：`1..n` 代表 `0`，`n+1..2n` 代表 `1`。",
            "`dfn, low, stk, inStk, scc` 全部开 **`2 × Maxn + 5`**。",
            "非树边必须判 `else if (inStk[v])` 再更新 `low[u]`！",
        ],
        "易错提醒",
        "这里的 Tarjan 是第 53 讲**有向图 SCC**，和刚才的无向图割点/求桥不同，**必须维护 `inStk[]`！**",
        "牢记：拆点后**所有数组大小、外层循环上限全部乘 2！**",
        "sky",
    )


def _s22_p4782_c2() -> None:
    M.add_code_slide(
        24, "07 · 模板三：P4782", "P4782 代码 (2/3)：弹栈给每个点标 scc 编号", "p4782_c2",
        M.P4782_CODE, "p4782.cpp", 24, 36, [24, 26, 29, 30, 31],
        "弹出完整强连通分量",
        [
            "当 `dfn[u] == low[u]` 时，`u` 是该 SCC 的根。",
            "不断弹栈直到 `x == u`，同步清 `inStk[x] = false`。",
            "最先弹出的终点 SCC 得到最小编号 **`1`**。",
        ],
        "为什么不用显式缩点？",
        "2-SAT 只关心两件事：① `scc[i] == scc[i+n]` 是否成立；② 谁的 `scc` 更小。**根本不用建缩点 DAG！**",
        "代码极其清爽，跑完 Tarjan 就能直接出答案！",
        "mint",
    )


def _s23_p4782_c3a() -> None:
    M.add_code_slide(
        25, "07 · 模板三：P4782", "P4782 代码 (3/4)：main() 对称建边与 Tarjan", "p4782_c3a",
        M.P4782_CODE, "p4782.cpp", 37, 51, [46, 47, 50, 51],
        "万能对称建边",
        [
            "`x = a OR y = b` 转化为两条蕴含边：",
            "`x + n * (1 - a) → y + n * b`",
            "`y + n * (1 - b) → x + n * a`",
            "外层 `tarjan` 循环务必跑满 `1..2 * n`！",
        ],
        "编号约定",
        "`1..n` 表示 `x[i] = 0`（假），`n + 1..2n` 表示 `x[i] = 1`（真），一眼不混！",
        "记住：任何布尔约束都能拆成两条对称逆否蕴含边！",
        "violet",
    )


def _s23_p4782_c3b() -> None:
    M.add_code_slide(
        26, "07 · 模板三：P4782", "P4782 代码 (4/4)：判无解与输出构造解", "p4782_c3b",
        M.P4782_CODE, "p4782.cpp", 52, 62, [53, 55, 58, 60],
        "判无解与取拓扑靠后者",
        [
            "若 `scc[i] == scc[i + n]`：`x[i]` 与 `非 x[i]` 互相推导 → 直接输出 **`IMPOSSIBLE`**！",
            "否则取 Tarjan **`scc` 编号更小**的一侧（逆拓扑序靠后，绝无矛盾）！",
        ],
        "自测结果与验证",
        "样例 `3 1 / 1 1 3 0` 输出 `POSSIBLE` 和 `0 0 0`（满足 `x[3] = 0`），零警告通过！建议考场顺手代回所有约束验证一遍。",
        "写完 2-SAT 后顺手把 `ans[]` 代回所有约束暴力 check 一遍，稳稳一遍 AC！",
        "violet",
    )


def _s24_2sat_prefix() -> None:
    s = M.make_slide(27, "07 · 进阶技巧", "2-SAT 前缀优化建图：把 O(k^2) 互斥边降到 O(k)！")
    with s.group("s24-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "痛", "组内「至多选 1 个」暴力建边爆炸", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 12, 512, [
            "若一个集合里有 `k` 个变量，要求**至多选 1 个为真**。",
            "暴力两两互斥连边 `x[i] → !x[j]`，边数高达 **`k(k-1)` = `O(k^{2})`**！",
            "`k = 10^{5}` 直接爆内存 MLE + TLE！",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=16)
        M.pill_tag(g, 344, 492, 420, 40, "痛点：O(k^{2}) 边数 → MLE / TLE", tone="pink", size=15.5)

    with s.group("s24-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "巧", "引入前缀虚点 p[i]（表示前 i 个有无选真）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 684, 240, 128, 54, "p[i-1]", subtitle="前缀态", tone="slate", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 816, 267, 868, 267, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 872, 240, 128, 54, "p[i]", subtitle="继承前缀", tone="sky", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 1004, 267, 1056, 267, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 1060, 240, 128, 54, "p[i+1]", subtitle="仅 O(k) 边", tone="mint", title_size=16.0, sub_size=14.0)
        C.add_bullets_in(g, 676, 326, 516, [
            "`x[i] → p[i]` 且 `!p[i] → !x[i]`（选了 `i` 则前缀必真）",
            "`p[i-1] → p[i]`（前缀单调传递）",
            "`p[i-1] → !x[i]` 且 `x[i] → !p[i-1]`（前面选过则 `i` 必假！）",
        ], size=15.8, bullet_color=C.TONES["mint"]["strong"], space_after=13)

    C.add_callout(s, "s24-call", 64, 594, 1152, 58, "牢记：**「至多选 1 个」前缀优化仅需 `O(k)` 点和边**，是 NOI / ICPC 压轴 2-SAT 标配！", tone="mint", size=18.0)
    M.save_slide(s, 27, "2sat_prefix")


def _s25_compare_tarjan() -> None:
    s = M.make_slide(28, "08 · 全家桶总览", "四大 Tarjan 算法横向对照（一张表永久分清！）")
    with s.group("s25-t", bounds=Rect(64, 160, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 344,
            headers=["目标", "图类型", "核心判定条件", "非树边写法", "重边 / 栈要求"],
            rows=[
                ["SCC 强连通 (53讲)", "有向图", "low[u] == dfn[u] 弹栈", "inStk[v] 用 dfn[v]", "需要栈 + inStk"],
                ["割点 (54讲)", "无向图", "非根 >= ；根 child >= 2", "直接用 dfn[v]", "无需栈/重边处理"],
                ["割边 / 边双 (54讲)", "无向图", "严格 low[v] > dfn[u]", "e != (inEdge^1) 用 dfn", "tot=1 异或 1 防重边"],
                ["点双 / 圆方树 (54讲)", "无向图", "low[v] >= dfn[u] 弹到 v", "直接用 dfn[v]", "需要栈（u 不出栈）"],
            ],
            col_widths=[210, 120, 310, 262, 250],
            header_size=17.5, cell_size=16.2,
            aligns=["center"] * 5,
            row_tones=["violet", "sky", "mint", "amber"],
        )
    C.add_callout(s, "s25-call", 64, 536, 1152, 62, "终极统一口诀：**有向看 `inStk`，无向防 `^1`；割点 `>=` 桥 `>`；非树边永远用 `dfn[v]`！**", tone="sky", size=18.0)
    M.save_slide(s, 28, "compare_tarjan")


def _s26_robbins() -> None:
    s = M.make_slide(29, "08 · 经典定理", "Robbins 定理：无桥无向图如何一键定向成强连通图？")
    with s.group("s26-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "图", "DFS 树定向法则", tone="mint", accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "1": (344, 262, "1", "sky"),
            "2": (220, 376, "2", "sky"),
            "3": (468, 376, "3", "sky"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.6, None, True),
            ("2", "3", C.PRIMARY, 3.6, None, True),
            ("3", "1", C.TONES["mint"]["strong"], 3.6, "6,4", True),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.5)
        M.pill_tag(g, 198, 290, 114, 28, "树边: 向下", tone="sky", size=14.0)
        M.pill_tag(g, 490, 290, 114, 28, "返祖边: 向上", tone="mint", size=14.0)
        C.add_rich_text_in(g, 88, 446, 512, "每条树边从父→子，每条返祖边从子→祖先，\n天然形成闭合环路！", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.38)

    with s.group("s26-r", bounds=Rect(648, 166, 568, 384)) as g:
        by = M.card_with_badge(g, 648, 166, 568, 384, "定", "Robbins 定理充要条件", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 672, by + 12, 520, [
            "连通无向图能定向为**强连通有向图**，**当且仅当图中没有任何桥**（边双连通图）。",
            "如果图中有桥：无论桥怎么定向，总有一侧再也回不去！",
            "遇到 CF 构造题「给无向边定向」，先判无桥再跑 DFS 即可 5 分钟 AC！",
        ], size=16.8, bullet_color=C.PRIMARY, space_after=16)

    C.add_callout(s, "s26-call", 64, 594, 1152, 58, "牢记：**边双 + DFS 树定向** = 解决无向图强连通定向构造题的万能公式！", tone="mint", size=18.0)
    M.save_slide(s, 29, "robbins")


def _s27_template_map() -> None:
    s = M.make_slide(30, "08 · 模板速查", "三大模板代码行级差异一览")
    with s.group("s27-t", bounds=Rect(64, 160, 1152, 336)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 336,
            headers=["模板", "存图方式", "Tarjan 核心差异", "总代码量"],
            rows=[
                ["P3388 割点", "vector 邻接表", "u!=rt && low[v]>=dfn[u]；根 child>=2", "约 50 行"],
                ["P8436 边双", "链式前向星 tot=1", "if (e==(inEdge^1)) continue; 避桥 DFS", "约 68 行"],
                ["P4782 2-SAT", "vector 邻接表 (2n)", "拆点 + 对称蕴含边 + scc[i+n]<scc[i]", "约 62 行"],
            ],
            col_widths=[220, 240, 492, 200],
            header_size=18.5, cell_size=16.8,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "violet"],
        )
    C.add_callout(s, "s27-call", 64, 534, 1152, 62, "三套代码已永久保存于 `lec54/code/`，全部通过 `g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 验证！", tone="sky", size=18.0)
    M.save_slide(s, 30, "template_map")


def _s28_2sat_checklist() -> None:
    s = M.make_slide(31, "08 · 建模速查", "2-SAT 考场写题 4 步检查清单")
    cards = [
        ("1", "定义 0/1 语义", "sky", "明确写出：`i` 代表什么（0），`i + n` 代表什么（1）。"),
        ("2", "列出对称蕴含边", "mint", "检查每条约束是否同时连了 `!A → B` 和逆否边 `!B → A`。"),
        ("3", "确认无自矛盾", "violet", "跑满 `1..2n` 后，先判 `scc[i] == scc[i + n]` 是否无解。"),
        ("4", "代回原约束自检", "amber", "写 5 行校验确认输出的 `0/1` 序列满足每一条输入限制。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s28-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s28-call", 64, 594, 1152, 58, "只要漏连了逆否边，2-SAT 就会出现假可行解——**对称性是 2-SAT 的生命线！**", tone="violet", size=18.0)
    M.save_slide(s, 31, "2sat_checklist")


def build_part2() -> None:
    _s17_2sat_intro()
    _s18_2sat_edges_table()
    _s19_2sat_contradiction()
    _s20_2sat_why_smaller()
    _s21_p4782_c1()
    _s22_p4782_c2()
    _s23_p4782_c3a()
    _s23_p4782_c3b()
    _s24_2sat_prefix()
    _s25_compare_tarjan()
    _s26_robbins()
    _s27_template_map()
    _s28_2sat_checklist()
