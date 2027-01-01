"""Part 3 (Slides 21–44): Wait—Slides 21–35? Let's keep TOTAL=35 or 44! Wait: let's add rich visual slides!"""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "mint") -> None:
    s = M.make_slide(page, f"08 · 母题三代码 ({part})", title)
    wide = page in (30, 32)
    cw = 796 if wide else 686
    rx = cw + 84
    rw = 1216 - rx
    sz = 16.0 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P2607_CODE[start - 1:end],
        title=f"P2607_knight.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=24.5, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, c1b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p2607_code{part[0]}")


def slide_21_pseudo_intro() -> None:
    s = M.make_slide(24, "07 · 基环树入门", "什么是基环树（Pseudotree）？多出 1 条边的树")
    with s.group("s21-diag", bounds=Rect(64, 152, 620, 422)) as g:
        C.add_card_in(g, 64, 152, 620, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 172, 240, 32, "n 个点、n 条边的连通图", tone="mint", size=16.0)
        nodes = {
            "a": (314, 276, "a", "amber"),
            "b": (456, 276, "b", "amber"),
            "c": (385, 386, "c", "amber"),
            "t1": (196, 250, "·", "sky"),
            "t2": (196, 336, "·", "sky"),
            "t3": (566, 250, "·", "sky"),
            "t4": (330, 488, "·", "sky"),
            "t5": (440, 488, "·", "sky"),
        }
        edges = [
            ("a", "b", "#F59E0B", 3.2, None, False),
            ("b", "c", "#F59E0B", 3.2, None, False),
            ("c", "a", "#E86CA0", 3.4, "6,4", False),
            ("a", "t1", "#B9D7FA", 2.2, None, False),
            ("a", "t2", "#B9D7FA", 2.2, None, False),
            ("b", "t3", "#B9D7FA", 2.2, None, False),
            ("c", "t4", "#B9D7FA", 2.2, None, False),
            ("c", "t5", "#B9D7FA", 2.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=21.0, size=17.0)
        M.pill_tag(g, 250, 412, 120, 28, "唯一环边", tone="pink", size=15.5)
        C.add_rich_text_in(g, 88, 526, 572, "结构本质：**1 个唯一简单环** + 环上每个点挂着 1 棵普通子树", size=18.0, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s21-r", bounds=Rect(704, 152, 512, 422)) as g:
        by = M.card_with_badge(g, 704, 152, 512, 422, "!", "为什么每个连通块都是基环树？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 728, by + 10, 464, [
            "只要题意给出「每个点恰有 1 条出边 `i → f[i]`」",
            "整个图必是若干**互不连通的基环树森林**！",
            "常见题型：P2607《骑士》、P1453《城市环路》",
            "可能包含**二元环**（`1 <-> 2`），是最致命陷阱！",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 728, 434, 464, 108, tone="mint", radius=12)
        C.add_rich_text_in(g, 744, 434, 432, "两大通用解题流派：\n① **断环边做 2 次树 DP**（独立集最香）\n② **拆环成链跑环形 DP**（最长路/直径）", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=108, leading=1.35)
    C.add_callout(s, "s21-call", 64, 598, 1152, 56, "看见「`n` 个点每人讨厌/喜欢恰好 1 个人」→ 秒认基环树森林，别忘了外层循环遍历每个未访问连通块！", tone="mint", size=18.5)
    M.save_slide(s, 24, "pseudo_intro")


def slide_22_break_cycle() -> None:
    s = M.make_slide(25, "07 · 断环破局", "核心等价定理：断开环边 (rt1, rt2) 为什么只需 2 次 DP？")
    with s.group("s22-top", bounds=Rect(64, 152, 1152, 198)) as g:
        C.add_card_in(g, 64, 152, 1152, 198, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 90, 170, 1100, "最大权独立集约束：相邻两人不能同时选！对环边 `(rt1, rt2)` 而言，只存在 3 种合法状态：", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_flow_node_in(g, 90, 224, 326, 98, "情况 ①：不选 rt1，选 rt2", subtitle="覆盖于 dp[rt1][0]", tone="sky", title_size=18.5, sub_size=16.5)
        C.add_flow_node_in(g, 476, 224, 326, 98, "情况 ②：不选 rt1，不选 rt2", subtitle="两边 dp[rt1][0] 与 dp[rt2][0] 均包含", tone="violet", title_size=18.5, sub_size=16.5)
        C.add_flow_node_in(g, 862, 224, 326, 98, "情况 ③：选 rt1，不选 rt2", subtitle="覆盖于 dp[rt2][0]", tone="mint", title_size=18.5, sub_size=16.5)
    with s.group("s22-bot", bounds=Rect(64, 370, 1152, 206)) as g:
        C.add_card_in(g, 64, 370, 1152, 206, tone="mint", radius=16, accent_left="#10B981")
        C.add_rich_text_in(g, 92, 392, 1096, "终极绝妙结论（只需把边 `(rt1, rt2)` 物理屏蔽）", size=21.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 92, 434, 1096, [
            "① 以 `rt1` 为根跑一遍树形独立集 DP，强行要求**不选 `rt1`** → 得到 **`dp[rt1][0]`**（已覆盖情况 ①、②）",
            "② 以 `rt2` 为根再跑一遍树形独立集 DP，强行要求**不选 `rt2`** → 得到 **`dp[rt2][0]`**（已覆盖情况 ②、③）",
            "本连通块最优解 = **`max(dp[rt1][0], dp[rt2][0])`**（完美不重不漏且绝不违背 `rt1–rt2` 互斥！）",
        ], size=18.5, bullet_color="#10B981", space_after=12)
    C.add_callout(s, "s22-call", 64, 598, 1152, 56, "无需真的把整条环找出来跑环形 DP——屏蔽任意一条环边，做两次普通树形 DP 即可满分 AC！", tone="mint", size=19.0)
    M.save_slide(s, 25, "break_cycle")


def slide_23_two_cycle_trap() -> None:
    s = M.make_slide(27, "07 · 致命陷阱", "二元环陷阱：为何不能用 `v == fa` 而必须用 `e ^ 1`？")
    with s.group("s23-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 174, 316, 32, "× 错误写法：if (v == fa) continue;", tone="pink", size=16.0)
        # Draw 2-cycle with 2 parallel edges
        g.path("M 236,294 Q 344,234 452,294", fill="none", stroke="#E86CA0", stroke_width=3.0, marker_end="arrow", marker_size="med")
        g.path("M 452,314 Q 344,374 236,314", fill="none", stroke="#4A90E2", stroke_width=3.0, marker_end="arrow", marker_size="med")
        C.add_graph_node_in(g, 214, 304, 24, "1", tone="pink", size=19.0)
        C.add_graph_node_in(g, 474, 304, 24, "2", tone="sky", size=19.0)
        M.pill_tag(g, 344, 250, 128, 26, "边 2 / 3", tone="pink", size=16.0)
        M.pill_tag(g, 344, 360, 128, 26, "边 4 / 5", tone="sky", size=16.0)
        C.add_rich_text_in(g, 88, 408, 512, "两人互相讨厌（`1→2` 且 `2→1`）时：\n建无向边产生了**两条平行重边**！\n用 `v == fa` 会把第二条边也当父边跳过 →\n**根本找不到环！`banEdge = 0` 直接 WA/RE！**", size=18.0, color="#BE2E6B", align="center", leading=1.42)
    with s.group("s23-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="mint", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 344, 32, "√ 正确：边从 2 编号 + inEdge ^ 1", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 232, 512, [
            "初始化 **`tot = 1`**（不是 `0`，且 `head` 默认 0 哨兵）",
            "第 1 条无向边占编号 **`2` 和 `3`**（`2 ^ 1 = 3`）",
            "第 2 条无向边占编号 **`4` 和 `5`**（`4 ^ 1 = 5`）",
            "从边 `2` 走到点 `2` 后，只屏蔽 **`2 ^ 1 = 3`**",
            "回边 **`5`** 不等于 `3`，立刻揪出二元环 `(1, 2)`！",
        ], size=18.5, bullet_color="#10B981", space_after=12)
    C.add_callout(s, "s23-call", 64, 598, 1152, 56, "顺便预告：第 54 讲求**边双连通分量 / 桥**遇到重边时，用的也是完全一模一样的 `e ^ 1` 绝招！", tone="sky", size=18.5)
    M.save_slide(s, 27, "two_cycle_trap")


def slide_24_p2607_stmt() -> None:
    s = M.make_slide(28, "08 · 母题三 P2607", "洛谷 P2607《骑士》：题意与完整流程")
    with s.group("s24-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与约束", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "有 `n` 名骑士（`n ≤ 10^{6}`），各有战斗力 `w[i]`",
            "每人**恰有 1 位**最恨的骑士（不能同时出征）",
            "选出一个合法出征集合，使**总战斗力最大**",
            "注：数据可能不连通（**基环树森林**），且 `ans` 超 `int`！",
        ], size=19.0, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "3 骑士互恨样例：`w = [10, 20, 30]` → **`30`** √\n2 骑士二元环样例：`w = [10, 25]` → **`25`** √", size=18.0, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s24-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "流", "单连通块 4 步处理流水线", tone="sky", accent_top=C.PRIMARY)
        steps = [
            ("1. 外层枚举未访问点 i", "跳过已 `vis[i]` 的连通块", "slate"),
            ("2. findCycle(i, 0) 找环边", "记录 `(rt1, rt2, banEdge)`", "amber"),
            ("3. 屏蔽 banEdge 与 ^1 跑两次 DP", "分别得 `dp[rt1][0]` 与 `dp[rt2][0]`", "violet"),
            ("4. 累加较大值到 ans (ll)", "绝不遗漏任意一个孤立环！", "mint"),
        ]
        y = by + 6
        for tt, sub, tn in steps:
            C.add_flow_node_in(g, 680, y, 512, 62, tt, subtitle=sub, tone=tn, title_size=17.5, sub_size=16.0)
            y += 74
    C.add_callout(s, "s24-call", 64, 598, 1152, 56, "特别提醒：为什么 `findCycle` 里 `vis[v]` 命中时要连同 `banEdge` 一起更新？因为每个连通块只有 1 个环！", tone="sky", size=18.5)
    M.save_slide(s, 28, "p2607_stmt")


def slide_25_cycle_trace() -> None:
    s = M.make_slide(29, "08 · 手推演练", "P2607 样例手推：3 节点环 w=[10, 20, 30]")
    with s.group("s25-diag", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 172, 240, 32, "断开环边 (1, 3) 变普通链", tone="mint", size=16.0)
        nodes = {
            "1": (200, 320, "1", "sky"),
            "2": (344, 240, "2", "violet"),
            "3": (488, 320, "3", "mint"),
        }
        edges = [
            ("1", "2", "#4A90E2", 2.8, None, False),
            ("2", "3", "#4A90E2", 2.8, None, False),
            ("1", "3", "#E86CA0", 2.8, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=24.0, size=18.0)
        M.pill_tag(g, 128, 320, 74, 26, "w=10", tone="sky", size=15.0)
        M.pill_tag(g, 416, 240, 74, 26, "w=20", tone="violet", size=15.0)
        M.pill_tag(g, 560, 320, 74, 26, "w=30", tone="mint", size=15.0)
        M.pill_tag(g, 344, 348, 156, 28, "banEdge (1, 3)", tone="pink", size=16.0)
        C.add_rich_text_in(g, 88, 434, 512, "屏蔽 `(1, 3)` 后只剩链 `1 — 2 — 3`，\n可放心跑标准「没有上司的舞会」树形独立集！", size=18.0, color=C.TEXT_SUB, align="center", leading=1.4)
    with s.group("s25-tbl", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "√", "两次独立集 DP 状态表", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 678, by + 6, 516, 232,
            headers=["执行轮次", "节点 3", "节点 2", "节点 1 (根)"],
            rows=[
                ["轮 1：根=1 (ban)", "[0]=0, [1]=30", "[0]=30, [1]=20", "dp[1][0]=30 √"],
                ["轮 2：根=3 (ban)", "dp[3][0]=20 √", "[0]=10, [1]=20", "[0]=0, [1]=10"],
            ],
            col_widths=[2.5, 2.35, 2.15, 2.4],
            header_size=17.0,
            cell_size=16.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "sky"],
        )
        C.add_card_in(g, 678, 462, 516, 86, tone="mint", radius=12)
        C.add_rich_text_in(g, 694, 462, 484, "最终答案：`max(dp[1][0], dp[3][0]) = max(30, 20) = 30` √！", size=18.5, bold=True, color="#047857", align="center", valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s25-call", 64, 598, 1152, 56, "注意细节：两次 `dfs` 共用同一个 `dp[][]`，但每次 `dfs` 开头会重置 `dp[u][0]=0, dp[u][1]=w[u]`，无需 `memset`！", tone="sky", size=18.5)
    M.save_slide(s, 29, "cycle_trace")


def slide_31_all_compare() -> None:
    s = M.make_slide(35, "09 · 全景对比", "树形 DP 进阶三大武器横评")
    with s.group("s31-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["技术模型", "典型图结构", "核心技巧", "时间复杂度", "头号易错点"],
            rows=[
                ["换根 DP", "无根树全点求值", "dfs1 上推 + dfs2 先序下推", "O(n)", "f[] 溢出 / 先递归后算"],
                ["树上依赖背包", "森林 + 先修依赖", "虚根 0 + tmp[] + 上下界", "O(n m)", "siz 提前加退化 TLE"],
                ["基环树独立集", "n 点 n 边单环森林", "`e ^ 1` 找环 + 断环 2 次 DP", "O(n)", "v==fa 漏掉二元环"],
            ],
            col_widths=[1.85, 2.05, 2.85, 1.3, 1.95],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    with s.group("s31-tip", bounds=Rect(64, 488, 1152, 92)) as g:
        C.add_card_in(g, 64, 488, 1152, 92, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "识别信号一句话：**「每个点都当根」→ 换根 DP；「选子必选父 + 限 k 个」→ 树上背包；「每人恰 1 条边」→ 基环树！**", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=92, leading=1.2)
    C.add_callout(s, "s31-call", 64, 598, 1152, 56, "从第 26 讲到第 38 讲，常规竞赛 95% 的树形 DP 题型已全部纳入你的武器库！", tone="mint", size=19.0)
    M.save_slide(s, 35, "all_compare")


def slide_32_pitfalls1() -> None:
    s = M.make_slide(37, "10 · 结构化避坑 (1/2)", "四大高频翻车现场：换根溢出与树背包退化")
    with s.group("s32-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "换根 DP 爆 int 或 dfs2 写反先后序",
            [
                ("触发原因", "n=10^{6} 链深度和 5×10^{11}\n或先调 dfs2 再改 f[v]", "slate"),
                ("错误写法", "int f[Maxn + 5];\ndfs2(v, u); f[v]=...;", "pink"),
                ("正确写法", "ll f[Maxn + 5];\nf[v]=...; dfs2(v, u);", "mint"),
                ("自检口诀", "距离和必开 ll\n换根先改再递归", "amber"),
            ],
        )
    with s.group("s32-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "树上背包原地覆盖或提前加 siz[u] 退化 TLE",
            [
                ("触发原因", "未开 tmp[] 备份\n或循环直接写到 m", "slate"),
                ("错误写法", "dp[u][i+j] = max(...);\nfor (i = 1; i <= m; i++)", "pink"),
                ("正确写法", "先算 tmp[] 再拷回\ni<=min(m+1,siz[u])", "mint"),
                ("自检口诀", "先备份、卡上下界\n最后才加 siz[u]", "amber"),
            ],
        )
    C.add_callout(s, "s32-call", 64, 598, 1152, 56, "若树背包交上去 TLE，第一步先检查是不是把 `siz[u] += siz[v]` 写在了循环外面上面！", tone="pink", size=19.0)
    M.save_slide(s, 37, "pitfalls1")


def slide_33_pitfalls2() -> None:
    s = M.make_slide(38, "10 · 结构化避坑 (2/2)", "四大高频翻车现场：二元环与孤立连通块")
    with s.group("s33-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "基环树用 v == fa 跳过导致漏判二元环",
            [
                ("触发原因", "2 节点互相指产生重边\n双向 edge 被一并忽略", "slate"),
                ("错误写法", "if (v == fa) continue;\n(tot 从 0 起无成对号)", "pink"),
                ("正确写法", "tot = 1; // 边 2,3 成对\nif (i==(inEdge ^ 1)) continue;", "mint"),
                ("自检口诀", "基环边从 2 开始\ninEdge 异或 1 防回头", "amber"),
            ],
        )
    with s.group("s33-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "基环树森林只从 1 号点出发漏掉其他环",
            [
                ("触发原因", "默认整图连通\n未遍历 1..n 未访问点", "slate"),
                ("错误写法", "findCycle(1, 0);\n只算一个连通块", "pink"),
                ("正确写法", "for (i=1; i<=n; i++)\n  if (!vis[i]) ...", "mint"),
                ("自检口诀", "基环树常是森林\n外层必扫 1..n", "amber"),
            ],
        )
    C.add_callout(s, "s33-call", 64, 598, 1152, 56, "考场交 P2607 前，自己手写一组 `2 / 10 2 / 25 1` 的二元环小样例测一遍，稳拿满分！", tone="amber", size=19.0)
    M.save_slide(s, 38, "pitfalls2")


def slide_34_contest_tips() -> None:
    s = M.make_slide(39, "11 · 赛制实战", "OI / ICPC / CF 三大舞台实战策略")
    with s.group("s34-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（CSP-S / NOIP / 省选）", "sky", [
                "NOIP 高频稳分题！换根与树背包几乎隔年必考",
                "遇到带模数乘法不可逆的换根题，**立刻上前后缀积**",
                "`n = 10^{6}` 基环树务必用前向星并检查 `long long`",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "基环树可配「断环成链 + 单调队列」求直径",
                "树上背包常作为 DP 子过程出现在计数题中",
                "注意 32 位/64 位栈限制，深递归树必要时写迭代 BFS",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF Div.2 C–E 与 ABC E 超级爱考简洁换根 DP",
                "AtCoder 题解常用「**Rerooting 抽象模板**」合并前后缀",
                "遇 `sum of f(u)` 题先问能否只算 `1` 当根再换根推全图！",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s34-call", 64, 596, 1152, 56, "顺手预告：本讲的树上背包与基环树思想，也是第 65 讲「虚树」与第 75 讲树上合并的直接基础。", tone="sky", size=19.0)
    M.save_slide(s, 39, "contest_tips")


def slide_35_hw_next() -> None:
    s = M.make_slide(40, "12 · 总结与预告", "通关自检清单 · 分层刷题 · 下讲预告")
    with s.group("s35-l", bounds=Rect(64, 152, 520, 326)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 326, "√", "学完必须能默写", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 8, 472, [
            "两阶段换根公式 `f[u] + n - 2*siz[v]`",
            "树上背包虚根 `0` + `tmp[]` + 严格上下界",
            "解释为什么 `e ^ 1` 能防二元环失误",
            "基环树断环边跑两次 `dp[rt][0]` 取最大",
        ], size=18.5, bullet_color="#10B981", space_after=12)
    with s.group("s35-r", bounds=Rect(604, 152, 612, 326)) as g:
        C.add_card_in(g, 604, 152, 612, 326, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 626, 222, 568, 240,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "洛谷 P3478《STA-Station》", "换根 DP 入门模板"],
                ["核心", "洛谷 P2014《选课》", "严格 O(n m) 树背包"],
                ["核心", "洛谷 P2607《骑士》", "基环树森林独立集"],
                ["进阶", "洛谷 P2986《Great Cow》", "带点权换根 DP"],
            ],
            col_widths=[1.2, 3.25, 2.75],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    with s.group("s35-nav", bounds=Rect(64, 498, 1152, 78)) as g:
        C.add_flow_node_in(g, 64, 498, 340, 78, "第 37 讲（已完成）", subtitle="扫描线与离线查询思维", tone="slate")
        C.add_arrow_in(g, 414, 537, 464, 537, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 498, 340, 78, "第 38 讲（当前完成）", subtitle="换根 DP · 树背包 · 基环树", tone="mint")
        C.add_arrow_in(g, 824, 537, 874, 537, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 498, 332, 78, "第 39 讲（下一站）", subtitle="0-1 Trie 与位运算综合", tone="violet")
    C.add_callout(s, "s35-call", 64, 598, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— 下讲走进高位贪心「往相反树枝钻」的 0-1 Trie 世界！", tone="violet", size=19.0)
    M.save_slide(s, 40, "hw_next")


def build_part3() -> None:
    slide_21_pseudo_intro()
    slide_22_break_cycle()
    slide_23_two_cycle_trap()
    slide_24_p2607_stmt()
    slide_25_cycle_trace()
    _code_slide(
        30, "1/5", "P2607 源码：成对前向星 tot = 1", 1, 14, [5, 6, 8, 9],
        "关键细节", ["第 5 行：**`tot = 1`**（不是 `0`！）", "第 6 行：`dp[][2]` 全开 `ll`", "第 9 行：`add()` 无须 `-1` 哨兵"],
        "为何不调 memset(-1)？", "`head[]` 全局默认 0 作为结束哨兵，省去初始化且边号刚好从 `2` 开始（`2 ^ 1 = 3`）。",
        "记住：成对存边 `2,3 / 4,5` 永远从 **`tot = 1`** 起步！", "mint",
    )
    _code_slide(
        31, "2/5", "P2607 源码：findCycle() 揪出唯一环边", 15, 30, [20, 23, 27, 29],
        "防二元环关键", ["第 20 行：**`i == (inEdge ^ 1)`**", "只跳过刚刚走过来的反向边", "遇 `vis[v]` 即记录 `(rt1, rt2, banEdge)`"],
        "会不会找到同一条边两次？", "会！但正反两次记录的是同一条环边，只覆盖一次毫无副作用。",
        "如果把 `inEdge ^ 1` 错写成 `v == fa`，二元环测试用例立即阵亡！", "amber",
    )
    _code_slide(
        32, "3/5", "P2607 源码：dfs() 屏蔽环边跑独立集", 33, 46, [35, 36, 39, 43, 44],
        "树形独立集", ["第 35–36 行：每次覆盖式初始化", "第 39 行：屏蔽 `banEdge` 与 `^ 1`", "第 43–44 行：经典不选/选转移"],
        "为何两个方向都要屏蔽？", "因为无向边存成一对编号，从 `rt1` 看是 `banEdge`，从 `rt2` 看则是 `banEdge ^ 1`！",
        "少屏蔽 `banEdge ^ 1` 会让第二次 `dfs(rt2)` 悄悄穿回环里死循环！", "pink",
    )
    _code_slide(
        33, "4/5", "P2607 源码：建图与森林外层枚举", 47, 60, [56, 57, 60],
        "建图核对", ["第 56–57 行：双向 `add(i, x)`", "第 60 行：外层枚举 `1..n`", "已访问连通块立刻 `continue`"],
        "单向输入为何建无向边？", "「`i` 恨 `x`」意味着 `(i, x)` 二者**相互排斥**，对称关系必须建无向边！",
        "漏扫非连通块会直接丢掉其余环的战斗力！", "sky",
    )
    _code_slide(
        34, "5/5", "P2607 源码：两次 DP 取较大值与验收", 61, 74, [64, 65, 67, 69, 70],
        "最后 14 行收官", ["先 `findCycle(i, 0)` 定环边", "以 `rt1`、`rt2` 各跑一次取 `dp[][0]`", "累加 `max(best1, best2)`"],
        "实测验收结果", "3 节点环样例 → **`30`** √\n2 节点二元环样例 → **`25`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "基环树森林模板 74 行满血 AC！接下来做全讲横评与避坑。", "mint",
    )
    slide_31_all_compare()
    slide_32_pitfalls1()
    slide_33_pitfalls2()
    slide_34_contest_tips()
    slide_35_hw_next()
