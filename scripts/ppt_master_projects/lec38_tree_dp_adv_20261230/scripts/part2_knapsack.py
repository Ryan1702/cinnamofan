"""Part 2 (Slides 13–24): Tree Knapsack, Virtual Root 0, O(nm) Proof & P2014."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "violet") -> None:
    s = M.make_slide(page, f"06 · 母题二代码 ({part})", title)
    wide = (page == 21)
    cw = 796 if wide else 686
    rx = cw + 84
    rw = 1216 - rx
    sz = 16.0 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P2014_CODE[start - 1:end],
        title=f"P2014_courses.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=24.5, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, c1b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p2014_code{part[0]}")


def slide_13_p2014_motiv() -> None:
    s = M.make_slide(15, "05 · 树上背包", "洛谷 P2014《选课》：有先修依赖的背包问题")
    with s.group("s13-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与约束", tone="violet", accent_top="#8B5CF6")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "共有 `n` 门课，选满 `m` 门课求**学分总和最大**",
            "每门课至多有 **1 门先修课** `k_{i}`（`k_{i} = 0` 表示无先修）",
            "只有先修了 `k_{i}` 才能选课 `i`",
            "数据规模：`1 ≤ n, m ≤ 300`（拔高题可到 `3000`！）",
        ], size=19.0, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "每门课的依赖构成一片**森林**（多棵树）；\n把无先修课全挂在 **`0` 号虚拟根**下即合为一棵树！", size=18.0, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.35)
    with s.group("s13-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 680, 172, 240, 32, "虚拟根 0 合并森林示例", tone="sky", size=16.0)
        nodes = {
            "0": (936, 232, "0*", "amber"),
            "2": (796, 314, "2", "sky"),
            "3": (1076, 314, "3", "sky"),
            "1": (726, 400, "1", "white"),
            "4": (796, 400, "4", "white"),
            "7": (866, 400, "7", "white"),
            "5": (812, 480, "5", "mint"),
            "6": (920, 480, "6", "mint"),
        }
        edges = [
            ("0", "2", "#F59E0B", 2.4, "5,4", False),
            ("0", "3", "#F59E0B", 2.4, "5,4", False),
            ("2", "1", "#B9D7FA", 2.2, None, False),
            ("2", "4", "#B9D7FA", 2.2, None, False),
            ("2", "7", "#B9D7FA", 2.2, None, False),
            ("7", "5", "#A7F3D0", 2.2, None, False),
            ("7", "6", "#A7F3D0", 2.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=20.0, size=17.5)
        M.pill_tag(g, 936, 540, 312, 28, "虚根必选 → 总容量改为 m + 1", tone="amber", size=16.0)
    C.add_callout(s, "s13-call", 64, 598, 1152, 56, "关键技巧：给 `0` 号虚根赋学分 `w[0] = 0` 且必选，最后答案直接输出 **`dp[0][m + 1]`**！", tone="violet", size=19.0)
    M.save_slide(s, 15, "p2014_motiv")


def slide_14_dp_def() -> None:
    s = M.make_slide(16, "05 · 树上背包", "状态定义与转移方程：把每个儿子当成一组物品")
    with s.group("s14-top", bounds=Rect(64, 152, 1152, 128)) as g:
        C.add_card_in(g, 64, 152, 1152, 128, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 170, 1096, "状态定义：`dp[u][k]` = 在 **`u` 的子树中**、**必选 `u` 自身**、恰好选 `k` 门课的最大总学分", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 92, 214, 1096, "初始化：`siz[u] = 1; dp[u][1] = w[u];`（因为想选 `u` 子树里任何其他课，都必须先选 `u`！）", size=18.5, color=C.TEXT, leading=1.0)
    with s.group("s14-mid", bounds=Rect(64, 300, 1152, 276)) as g:
        C.add_card_in(g, 64, 300, 560, 276, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 88, 320, 512, "分组背包视角（核心转移）", size=20.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_card_in(g, 88, 366, 512, 74, tone="violet", radius=12)
        C.add_rich_text_in(g, 94, 366, 500, "tmp[i + j] = max(tmp[i + j], dp[u][i] + dp[v][j])", size=16.0, bold=True, color="#6D28D9", latin_font=C.F_CODE, align="center", valign="middle", box_h=74, leading=1.0)
        C.add_rich_text_in(g, 88, 458, 512, "每合并一个儿子 `v`：\n• 旧前缀 `u` 占 `i` 个名额（`i ≥ 1` 含根 `u`）\n• 新儿子 `v` 选 `j` 个名额（`j = 0` 表示不选该分支）", size=17.5, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 656, 300, 560, 276, tone="mint", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 680, 320, 512, "为什么不能直接原地改 dp[u][i+j]？", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 680, 368, 512, [
            "若**正序**直接改 `dp[u][i + j]`",
            "同一个儿子 `v` 的状态会被**重复累加多次**！",
            "用临时数组 **`tmp[]`** 存新结果再拷回 `dp[u]`",
            "彻底杜绝同层污染，且逻辑比倒序枚举更直观！",
        ], size=18.0, bullet_color="#10B981", space_after=12)
    C.add_callout(s, "s14-call", 64, 598, 1152, 56, "特别注意：`i` 必须从 **`1`** 开始（保证必选根 `u`），而 `j` 从 **`0`** 开始（允许整棵子树 `v` 一门都不选）！", tone="amber", size=18.5)
    M.save_slide(s, 16, "dp_def")


def slide_15_complexity_proof() -> None:
    s = M.make_slide(17, "05 · 严谨证明", "树上背包复杂度：为什么严格卡上下界就是 O(n m)？")
    with s.group("s15-diag", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 172, 308, 32, "每对点只在 LCA 处配对 1 次", tone="mint", size=16.0)
        nodes = {
            "u": (344, 248, "LCA", "amber"),
            "p": (214, 336, "A", "sky"),
            "v": (474, 336, "v", "violet"),
            "x": (154, 434, "x", "sky"),
            "x2": (274, 434, "·", "sky"),
            "y": (424, 434, "·", "violet"),
            "y2": (534, 434, "y", "violet"),
        }
        edges = [
            ("u", "p", "#4A90E2", 2.4, None, False),
            ("u", "v", "#8B5CF6", 2.4, None, False),
            ("p", "x", "#B9D7FA", 2.0, None, False),
            ("p", "x2", "#B9D7FA", 2.0, None, False),
            ("v", "y", "#DDD6FE", 2.0, None, False),
            ("v", "y2", "#DDD6FE", 2.0, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=27.0, size=16.0)
        # Pairing arc between x and y
        g.path("M 154,458 Q 344,548 534,458", fill="none", stroke="#10B981", stroke_width=2.6, dash="6,4")
        M.pill_tag(g, 344, 514, 260, 28, "(x, y) 全局仅在此处相乘 1 次", tone="mint", size=16.0)
    with s.group("s15-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 200, tone="pink", radius=16, accent_left="#E86CA0")
        C.add_rich_text_in(g, 682, 172, 508, "× 懒惰写法：假 O(n m^{2})", size=20.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 682, 214, 508, "把内层循环直接写死成 `i <= m; j <= m;`：\n哪怕某子树只有 1 个点，仍空转 `300 × 300` 次！\n`n = 3000, m = 3000` → **`2.7×10^{10}` 必 TLE**。", size=17.5, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 656, 372, 560, 202, tone="mint", radius=16, accent_left="#10B981")
        C.add_rich_text_in(g, 682, 392, 508, "√ 严格卡死上下界：真 O(n m)", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 682, 434, 508, "`i <= min(m + 1, siz[u])`\n`j <= min(m + 1, siz[v])` 且 `i + j <= m + 1`\n• 若 `m = n`：全局总配对数 `= C(n, 2) = O(n^{2})`\n• 一般 `m`：任意 DFS 序中距离 `≤ m` 点对数 **`≤ O(n m)`**！", size=17.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s15-call", 64, 598, 1152, 56, "特别提醒：**先算完本轮 `tmp[]` 再执行 `siz[u] += siz[v]`**！提前加会让 `limU` 虚胖而退化 TLE！", tone="pink", size=18.5)
    M.save_slide(s, 17, "complexity_proof")


def slide_16_p2014_trace() -> None:
    s = M.make_slide(19, "05 · 样例手推", "P2014 样例核对（n = 7, m = 4 → 容量 5）")
    with s.group("s16-tbl", bounds=Rect(64, 152, 1152, 294)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 294,
            headers=["合并阶段（节点 u）", "当前 siz[u]", "dp[u][1..5] 最优学分", "最优选课方案直觉"],
            rows=[
                ["叶子 1, 4, 5, 6", "1", "dp[1][1]=2, [4][1]=1, [5][1]=1, [6][1]=6", "仅选自己"],
                ["节点 7 (含儿子 5, 6)", "3", "dp[7][1]=2, [2]=8, [3]=9", "选 7→6 得 8，全选 9"],
                ["节点 2 (含 1, 4, 7)", "6", "dp[2][1]=1, [2]=3, [3]=9, [4]=11", "选 2→7→6 得 9"],
                ["虚根 0 (合并 2 与 3)", "8", "dp[0][5] = max(0+4, 9+4, ...) = 13", "选 {3, 2, 7, 6} 共 4 门"],
            ],
            col_widths=[2.6, 1.3, 3.6, 2.5],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "sky", "violet", "mint"],
        )
    with s.group("s16-bot", bounds=Rect(64, 466, 1152, 114)) as g:
        C.add_card_in(g, 64, 466, 1152, 114, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 90, 486, 1100, "验算最优解：`{3(4分), 2(1分), 7(2分), 6(6分)}` — 满足先修 `0→3`、`0→2→7→6`，总课数 `4`，总学分 `4+1+2+6 = 13` √！", size=18.5, bold=True, color="#047857", leading=1.3)
        C.add_rich_text_in(g, 90, 534, 1100, "（加上虚根 `0` 共选 `4 + 1 = 5` 个节点，因此答案在 **`dp[0][m + 1] = dp[0][5]`**！）", size=17.5, color=C.TEXT_SUB, leading=1.0)
    C.add_callout(s, "s16-call", 64, 598, 1152, 56, "顺便思考：如果题面还允许「负学分课程」怎么办？必须把 `dp[][]` 初始化为 `-INF` 并判可达！", tone="sky", size=18.5)
    M.save_slide(s, 19, "p2014_trace")


def slide_20_knapsack_note() -> None:
    s = M.make_slide(23, "06 · 进阶视野", "树上背包另一派写法：DFS 序跳子树（防卡常数）")
    with s.group("s20-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 174, 240, 32, "传统合并写法（本讲）", tone="violet", size=16.0)
        C.add_bullets_in(g, 88, 228, 512, [
            "逻辑极其清晰，状态就是子树选 `k` 个",
            "卡死 `siz[u]` / `siz[v]` 后严格 `O(n m)`",
            "能轻松通过 `n, m ≤ 3000` 绝大多数赛题",
            "推荐 NOIP / ICPC 常规树背包首选！",
        ], size=18.5, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 88, 464, 512, 82, tone="violet", radius=12)
        C.add_rich_text_in(g, 108, 464, 472, "推荐场景：首选合并写法，逻辑最直觉、\n写完只需核对 `tmp[]` 与 `siz[u] += siz[v]`。", size=17.0, bold=True, color="#6D28D9", align="center", valign="middle", box_h=82, leading=1.35)
    with s.group("s20-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 680, 174, 260, 32, "DFS 序写法（第 44 讲伏笔）", tone="sky", size=16.0)
        C.add_bullets_in(g, 680, 228, 512, [
            "把树拉平成先序序列 `ord[1..n]`，**倒着 DP**",
            "选 `u` → 转移到 `i + 1`（接着选它的儿子）",
            "不选 `u` → 直接跳过整棵子树 `i + siz[u]`！",
            "彻底干掉 `tmp[]` 和三维递归栈，常数极小",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 680, 464, 512, 82, tone="sky", radius=12)
        C.add_rich_text_in(g, 700, 464, 472, "进阶场景：若遇到 `n, m = 5000` 极端卡常，\n改用 DFS 序倒推可提速约 **2–3 倍**！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=82, leading=1.35)
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "先掌握透本讲合并写法，等第 44 讲学完 DFS 序再回头看「不选跳子树」，会有豁然开朗之感！", tone="sky", size=18.5)
    M.save_slide(s, 23, "knapsack_note")


def build_part2() -> None:
    slide_13_p2014_motiv()
    slide_14_dp_def()
    slide_15_complexity_proof()
    slide_16_p2014_trace()
    _code_slide(
        20, "1/3", "P2014 源码：声明与树上背包循环上下界", 1, 15, [5, 9, 10, 15],
        "严格初始化", ["第 9–10 行：仅自己占 1 门课", "第 15–16 行：卡死 `limU` / `limV`", "防 `m` 过大时无意义空转"],
        "为何用 vector 存图？", "`n ≤ 300` 且是有向先修树（父 → 子），`vector<int> g[]` 最清爽，甚至无需判 `fa`！",
        "注意第 15–16 行：`limU` 与 `limV` 必须在 `siz[u] += siz[v]` 之前计算。", "violet",
    )
    _code_slide(
        21, "2/3", "P2014 源码：tmp[] 防污染与状态转移", 16, 29, [19, 20, 22, 23, 26],
        "核心转移 6 行", ["第 18–19 行：清空 `tmp[1..lim]`", "第 20 行：`i` 从 `1` 起保必选 `u`", "第 22 行：`j` 从 `0` 起容不选 `v`"],
        "防遗漏提示", "合并完 `tmp[]` 必须立刻拷回 `dp[u][1..lim]`，并更新 **`siz[u] += siz[v]`**！",
        "如果把 `tmp[]` 初始化漏掉，上一轮残留的较大旧值会污染本轮。", "sky",
    )
    _code_slide(
        22, "3/3", "P2014 源码：虚根 0 建树与主函数验收", 30, 44, [37, 38, 41, 42],
        "虚根 0 天然生效", ["无先修课 `k = 0` 直接 `g[0].push_back(i)`", "`w[0]` 全局默认 `0`", "答案取 `dp[0][m + 1]`"],
        "实测验收结果", "官方 7 课选 4 样例 → **`13`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "仅 44 行就写出严格 `O(n m)` 的树上依赖背包满分模板！", "mint",
    )
    slide_20_knapsack_note()
