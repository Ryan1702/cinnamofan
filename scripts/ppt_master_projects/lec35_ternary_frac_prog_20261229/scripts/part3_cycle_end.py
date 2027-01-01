"""Part 3 (Slides 34–44): P3199 Minimum Mean Cycle, Selection Table, Pitfalls & Summary."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_34_p3199_problem() -> None:
    s = M.make_slide(34, "09 · 母题三", "洛谷 P3199《最小圈》题意与等价负环变形")
    with s.group("s34-left", bounds=Rect(64, 148, 550, 440)) as g:
        by1 = M.card_with_badge(g, 64, 148, 550, 224, "题", "题目约束摘要（HNOI2009）", tone="sky", accent_top=C.PRIMARY, title_size=21.5)
        C.add_bullets_in(g, 86, by1, 506, [
            "给定有向图 `n ≤ 3000` 点、`m ≤ 10000` 边。",
            "边权 `w_{i}` 为实数，**可以是负数或小数**，`|w_{i}| ≤ 10^{7}`。",
            "求一个简单环，使平均边权 `sum(w_{i}) / k` 最小。",
            "输出保留 **8 位小数**（题目保证至少存在一个环）。",
        ], size=18.0, space_after=8)
        by2 = M.card_with_badge(g, 64, 390, 550, 198, "样", "官方样例 1（双环竞争）", tone="mint", accent_top="#10B981", title_size=21.5)
        C.add_code_box_in(
            g, 86, by2, 506,
            ["4 5", "1 2 5  |  2 3 5  |  3 1 5  // 均权 5.00", "2 4 3  |  4 1 3             // 均权 3.67", "// 输出: 3.66666667"],
            title="sample1.txt", hl_lines=[], size_px=16.5, line_h_px=24.0, head_h=30.0, pad_y=7.0, show_ln=False,
        )
    with s.group("s34-right", bounds=Rect(634, 148, 582, 440)) as g:
        C.add_card_in(g, 634, 148, 582, 440, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 658, 166, 250, 32, "为什么能直接套分数规划？", tone="pink", size=16.5)
        C.add_card_in(g, 668, 222, 514, 72, tone="slate", radius=12, accent_left="#64748B")
        C.add_arrow_in(g, 925, 296, 925, 322, color="#E86CA0", width=2.6)
        C.add_card_in(g, 668, 324, 514, 72, tone="violet", radius=12, accent_left="#8B5CF6")
        C.add_arrow_in(g, 925, 398, 925, 428, color="#10B981", width=2.6)
        C.add_flow_node_in(g, 668, 430, 514, 78, "新图存在负环？", subtitle="有负环 → 说明最小平均权 < mid → r = mid", tone="mint", title_size=20.0, sub_size=16.0)
        C.add_rich_text_in(g, 658, 528, 534, "注：因求**最小值**，二分方向与 P4377 **相反**！", size=17.5, color="#BE2E6B", bold=True, align="center", leading=1.0)
    C.add_formula(s, "s34-f1", r"\frac{1}{k} \sum w_i \le \mathrm{mid}", 686, 226, 478, 64, size=18.0, color=C.TEXT)
    C.add_formula(s, "s34-f2", r"\sum (w_i - \mathrm{mid}) \le 0", 686, 328, 478, 64, size=19.0, color="#6D28D9")
    C.add_callout(s, "s34-call", 64, 606, 1152, 52, "拍案叫绝：把「边权减 mid」之后，求最小平均权环居然瞬间等价为「经典判负环」问题！", tone="sky", size=18.5)
    M.save_slide(s, 34, "p3199_problem")


def slide_35_graph_reweight() -> None:
    s = M.make_slide(35, "09 · 母题三", "4 点图变权演示：mid = 4.0 转负环 vs mid = 3.5 无负环")
    with s.group("s35-graphs", bounds=Rect(64, 148, 1152, 438)) as g:
        cw = (1152 - 36) / 3.0
        specs = [
            ("原图权值 w", "sky", C.PRIMARY, ["5", "5", "5", "3", "3"], set(),
             "环 1→2→3→1：均权 5.00\n环 1→2→4→1：均权 3.67"),
            ("mid = 4.0（w - 4.0）", "pink", "#E86CA0", ["+1", "+1", "+1", "-1", "-1"], {0, 3, 4},
             "环 1→2→3→1：权和 +3.0\n环 1→2→4→1：权和 -1.0（负环！）"),
            ("mid = 3.5（w - 3.5）", "mint", "#10B981", ["+1.5", "+1.5", "+1.5", "-0.5", "-0.5"], set(),
             "环 1→2→3→1：权和 +4.5\n环 1→2→4→1：权和 +0.5（无负环）"),
        ]
        for i, (tt, tn, col, wts, hl, note) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 148, cw, 438, tone="white", radius=16, accent_top=col)
            C.add_chip_in(g, x + 22, 166, cw - 44, 34, tt, tone=tn, size=16.5)
            M.draw_p3199_graph(
                g, x + 20, 214, cw - 40, 276, wts,
                hl_edges=hl, hl_color="#E86CA0",
                edge_tones=(
                    ["white", "white", "white", "white", "white"] if i == 0 else
                    (["pink", "white", "white", "pink", "pink"] if i == 1 else
                     ["mint", "mint", "mint", "amber", "amber"])
                ),
            )
            C.add_card_in(g, x + 18, 502, cw - 36, 68, tone=tn, radius=10, border_w=1.2)
            C.add_rich_text_in(g, x + 26, 510, cw - 52, note, size=16.5, color=C.TEXT, bold=True, align="center", valign="middle", box_h=52, leading=1.26)
            if i < 2:
                C.add_arrow_in(g, x + cw + 1, 352, x + cw + 17, 352, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s35-call", 64, 604, 1152, 54, "答案夹逼：4.0 偏大（有负环 → r = 4.0），3.5 偏小（无负环 → l = 3.5），真答案必在 [3.5, 4.0] 内！", tone="mint", size=18.5)
    M.save_slide(s, 35, "graph_reweight")


def slide_36_dfs_vs_bfs() -> None:
    s = M.make_slide(36, "09 · 母题三", "速度分水岭：为什么 DFS 版 SPFA 比 BFS 快 10 倍？")
    with s.group("s36-left", bounds=Rect(64, 148, 562, 438)) as g:
        C.add_card_in(g, 64, 148, 562, 438, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 86, 166, 296, 32, "BFS 版 SPFA（易超时 TLE）", tone="pink", size=16.5)
        # Visual queue diagram
        C.add_rich_text_in(g, 86, 218, 518, "宽搜队列横向扩散，等到某个点**入队 ≥ n 次**才报警：", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_array_strip_in(g, 86, 268, ["1", "2", "3", "4", "2", "4", "1"], cell_w=62, cell_h=48, gap=6, tones=["slate", "pink", "slate", "pink", "pink", "pink", "pink"], center_in=(86, 518))
        C.add_rich_text_in(g, 86, 330, 518, "cnt[v] 要硬生生累加到 n = 3000 才肯停！", size=17.0, color="#BE2E6B", bold=True, align="center", leading=1.0)
        C.add_bullets_in(g, 86, 382, 518, [
            "负环上可能绕上几千圈才触发 `cnt[v] >= n`。",
            "本讲要跑 **70 轮二分**，每轮慢 10 倍直接超时。",
            "适合求最短路；**不适合**高频反复判负环。",
        ], size=18.0, bullet_color="#E86CA0", space_after=10)
    with s.group("s36-right", bounds=Rect(654, 148, 562, 438)) as g:
        C.add_card_in(g, 654, 148, 562, 438, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 676, 166, 296, 32, "DFS 版 SPFA（P3199 首选）", tone="mint", size=16.5)
        C.add_rich_text_in(g, 676, 218, 518, "深搜沿松弛链一头扎进负环，**撞见栈中点立刻返回**：", size=17.5, color=C.TEXT_SUB, align="center", leading=1.0)
        # Visual DFS chain cycling back immediately
        for i, lbl in enumerate(["1", "2", "4", "1!"]):
            cx = 720 + i * 124
            C.add_graph_node_in(g, cx, 292, 24, lbl, tone="mint" if i < 3 else "pink", size=17.0)
            if i < 3:
                C.add_arrow_in(g, cx + 27, 292, cx + 96, 292, color="#10B981", width=2.6)
        C.add_rich_text_in(g, 676, 330, 518, "仅松弛 **3 条边**，发现 `vis[1] == true` 当场秒报！", size=17.0, color="#047857", bold=True, align="center", leading=1.0)
        C.add_bullets_in(g, 676, 382, 518, [
            "利用递归栈标记 `vis[u]` 实时检测环路。",
            "实际运行中对有负环的 `mid` 几乎 **O(n) 秒停**。",
            "配合 **70 次二分**在 P3199 上轻松百毫秒通过！",
        ], size=18.0, bullet_color="#10B981", space_after=10)
    C.add_callout(s, "s36-call", 64, 604, 1152, 54, "客观提醒：DFS 版最坏理论复杂度仍是指数级（可被特殊卡法构造），但用于判正负环实战远胜 BFS 版！", tone="amber", size=18.5)
    M.save_slide(s, 36, "dfs_vs_bfs")


def slide_37_dfs_details() -> None:
    s = M.make_slide(37, "09 · 母题三", "DFS 判负环三大细节：栈标记、严格不等号与全点出发")
    with s.group("s37-left", bounds=Rect(64, 148, 560, 440)) as g:
        C.add_card_in(g, 64, 148, 560, 440, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 86, 166, 516, "递归栈状态快照（演示 `mid = 4.0` 抓负环过程）", size=19.0, color=C.TEXT, bold=True, align="center", leading=1.0)
        frames = [
            ("调用 dfs(1)", "dis[1]=0.0, vis[1]=true", "sky"),
            ("从点 1 出发", "1→2 (+1): 0 > 0+1 不松弛，回溯", "slate"),
            ("换从点 2 出发", "2→4 (-1): dis[4]=-1.0, vis[4]=true", "violet"),
            ("4→1 (-1)", "dis[1]=-2.0 < 0, vis[1]=true 压入", "violet"),
            ("1→2 (+1)", "dis[2]=-1.0 < 0 且 vis[2]==true → 抓获!", "pink"),
        ]
        fy = 212.0
        for i, (t1, t2, tn) in enumerate(frames):
            C.add_flow_node_in(g, 92, fy, 504, 62, t1 + "  |  " + t2, tone=tn, title_size=16.0)
            if i < len(frames) - 1:
                C.add_arrow_in(g, 344, fy + 63, 344, fy + 75, color=C.PRIMARY, width=2.0)
            fy += 76.0
    with s.group("s37-right", bounds=Rect(644, 148, 572, 440)) as g:
        cards = [
            ("1", "回溯必须清零 vis[u] = false", "sky",
             "`vis[u]` 表示「**当前在递归栈上**」，不是「曾访问过」！\n离开 `u` 不清零，会把正常的菱形交叉误判成负环。"),
            ("2", "松弛必须写严格 dis[v] > dis[u] + nw", "amber",
             "若写成 `>=`，权和恰好为 **0 的零环**也会无限松弛触发误报！\n严格 `>` 确保每绕一圈距离严格变小，只有负环才会撞栈。"),
            ("3", "所有 dis 初值置 0 + 从 1..n 出发", "mint",
             "等价于加一个超级源点 `0` 向所有点连 `0` 权边。\n无论图是否连通，任意位置的负环都会被抓出来！"),
        ]
        cy = 148.0
        for num, tt, tn, body in cards:
            by = M.card_with_badge(g, 644, cy, 572, 134, num, tt, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, 668, by - 2, 524, body, size=17.0, color=C.TEXT_SUB, align="start", leading=1.34)
            cy += 152.0
    C.add_callout(s, "s37-call", 64, 606, 1152, 52, "注意一个小彩蛋：`dfs` 返回 `true` 时直接一路提前退出，无需补清 `vis`，因为下次 `check()` 开头会 `memset`！", tone="sky", size=18.5)
    M.save_slide(s, 37, "dfs_details")


def slide_38_p3199_code1() -> None:
    s = M.make_slide(38, "09 · 母题三", "P3199 完整源码（1/2）：前向星存图与 DFS 判负环")
    with s.group("s38-code", bounds=Rect(64, 148, 548, 498)) as g:
        C.add_code_box_in(
            g, 64, 148, 548, M.P3199_CODE[20:27],
            title="p3199.cpp · dfs() 上", hl_lines=[23, 27], size_px=16.5, line_h_px=21.5, head_h=26.0, pad_y=6.0, start_ln=21,
        )
        C.add_code_box_in(
            g, 64, 370, 548, M.P3199_CODE[27:37],
            title="p3199.cpp · dfs() 下", hl_lines=[28, 31, 35], size_px=16.5, line_h_px=21.5, head_h=26.0, pad_y=6.0, start_ln=28,
        )
    with s.group("s38-side", bounds=Rect(630, 148, 586, 498)) as g:
        C.add_code_box_in(
            g, 630, 148, 586, M.P3199_CODE[:13],
            title="p3199.cpp (1–13)", hl_lines=[7, 8], size_px=16.0, line_h_px=20.0, head_h=28.0, pad_y=6.0, start_ln=1,
        )
        by = M.card_with_badge(g, 630, 462, 586, 184, "1", "代码关键点", tone="pink", accent_top="#E86CA0", title_size=21.0)
        C.add_bullets_in(g, 652, by, 542, [
            "第 27 行：边权实时减 `mid`，不用反复建图！",
            "第 31 行：`vis[v]` 命中直接短路返回 `true`。",
            "第 35 行：回溯务必 `vis[u] = false;`。",
        ], size=17.5, bullet_color="#E86CA0", space_after=8)
    M.save_slide(s, 38, "p3199_code1")


def slide_39_p3199_code2() -> None:
    s = M.make_slide(39, "09 · 母题三", "P3199 完整源码（2/2）：check() 与固定 70 次二分")
    with s.group("s39-code", bounds=Rect(64, 144, 690, 526)) as g:
        # Lines 38..66 (29 lines) won't fit nicely at 17.5px! Split smartly: show main() lines 50..76 (27 lines)? Still tight!
        # Put main() lines 50..75 with 19 lines? Actually P3199_CODE has 76 lines!
        # Let's show check() (lines 38..49, 12 lines) in right-top or side-by-side!
        C.add_code_box_in(
            g, 64, 144, 690, M.P3199_CODE[49:65],
            title="p3199.cpp · main() 上", hl_lines=[63, 64], size_px=16.0, line_h_px=16.0, head_h=24.0, pad_y=6.0, start_ln=50,
        )
        C.add_code_box_in(
            g, 64, 444, 690, M.P3199_CODE[65:],
            title="p3199.cpp · main() 下", hl_lines=[66, 68, 69, 74], size_px=16.0, line_h_px=16.0, head_h=24.0, pad_y=6.0, start_ln=66,
        )
    with s.group("s39-side", bounds=Rect(774, 148, 442, 504)) as g:
        C.add_code_box_in(
            g, 774, 148, 442, M.P3199_CODE[37:49],
            title="p3199.cpp · check()", hl_lines=[42, 45], size_px=16.5, line_h_px=19.2, head_h=28.0, pad_y=6.0, start_ln=38,
        )
        by2 = M.card_with_badge(g, 774, 428, 442, 224, "√", "g++-15 编译测试结果", tone="mint", accent_top="#10B981", title_size=21.0)
        C.add_table_in(
            g, 792, by2, 406, 146,
            headers=["测试用例", "精确输出", "结果"],
            rows=[
                ["官方样本 1", "3.66666667", "√"],
                ["负权样本 2", "-3.00000000", "√"],
                ["自环+不连通", "2.50000000", "√"],
                ["大权 10^{7} 边界", "9999999.66666667", "√"],
            ],
            col_widths=[2.0, 2.2, 0.6],
            header_size=16.0, cell_size=15.5, col_code={1},
        )
    M.save_slide(s, 39, "p3199_code2")


def slide_40_p3199_trace() -> None:
    s = M.make_slide(40, "09 · 母题三", "P3199 样本二分轨迹与精度 / 复杂度剖析")
    with s.group("s40-tbl", bounds=Rect(64, 148, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 148, 1152, 286,
            headers=["轮次", "l", "r", "mid", "最小环新权和 11 - 3·mid", "是否含负环", "更新"],
            rows=[
                ["第 1 轮", "3.0000", "5.0000", "4.0000", "-1.0000", "有负环 √", "r = mid"],
                ["第 2 轮", "3.0000", "4.0000", "3.5000", "+0.5000", "无负环", "l = mid"],
                ["第 3 轮", "3.5000", "4.0000", "3.7500", "-0.2500", "有负环 √", "r = mid"],
                ["第 4 轮", "3.5000", "3.7500", "3.6250", "+0.1250", "无负环", "l = mid"],
                ["第 5 轮", "3.6250", "3.7500", "3.6875", "-0.0625", "有负环 √", "r = mid"],
                ["第 6 轮", "3.6250", "3.6875", "3.6562", "+0.0312", "无负环", "l = mid"],
            ],
            col_widths=[1.1, 1.2, 1.2, 1.2, 2.5, 1.5, 1.3],
            header_size=17.5, cell_size=16.5, col_code={1, 2, 3, 4, 6},
        )
    with s.group("s40-bot", bounds=Rect(64, 452, 1152, 136)) as g:
        C.add_card_in(g, 64, 452, 562, 136, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 88, 466, 514, "**为什么不能写 `while (r - l > 1e-10)`？**\n在 `10^{7}` 处 `double` 的 `ulp` 约 `1.9 × 10^{-9} > 10^{-10}`，\n实测当场死循环！改用固定 **70 次**，大权边界秒过！", size=17.5, color="#BE2E6B", code_color="#BE2E6B", bold=True, align="center", valign="middle", box_h=108, leading=1.34)
        C.add_card_in(g, 654, 452, 562, 136, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 678, 466, 514, "**初始区间收紧小技巧**\n任意环的平均权必在 `[min w_{i}, max w_{i}]` 之间！直接用读入的最小/最大边权当 `l, r`，无需硬编码 `1e7`。", size=17.5, color=C.TEXT, align="center", valign="middle", box_h=108, leading=1.34)
    C.add_callout(s, "s40-call", 64, 606, 1152, 52, "复杂度：`O(70 × T_{check})`；对于 `n ≤ 3000, m ≤ 10000` 的常见图，DFS 判负环通常远低于 1 秒！", tone="mint", size=18.5)
    M.save_slide(s, 40, "p3199_trace")


def slide_41_selection_table() -> None:
    s = M.make_slide(41, "10 · 选型与避坑", "三分法与 0-1 分数规划五大融合模型选型表")
    with s.group("s41-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 424,
            headers=["题型特征", "核心算法模型", "关键判定 / 更新", "精度防坑策略", "代表母题"],
            rows=[
                ["连续区间严格单峰/单谷", "实数三分法", "m1, m2 砍掉更差 1/3", "固定 100 次迭代", "洛谷 P3382"],
                ["离散整数单峰（防平段）", "整数三分 + 暴力", "while (r-l>5) 后枚举", "小区间全扫防误杀", "各类离散凸优"],
                ["选 k 个最大化比值", "分数规划 + 排序贪心", "c_{i} 降序取前 k 大 ≥ 0", "固定 60–70 次", "Dropping Tests"],
                ["总重 ≥ W 最大化比值", "分数规划 + 01 背包", "封顶 dp[min(W, j+w)]", "乘 1000 转整数 ll", "洛谷 P4377"],
                ["有向图最小平均权环", "分数规划 + DFS 负环", "nw = w - mid 判负环", "固定 70 次避 ulp", "洛谷 P3199"],
            ],
            col_widths=[2.4, 2.2, 2.4, 1.8, 1.4],
            header_size=18.0, cell_size=17.0,
            row_tones=["sky", "amber", None, "violet", "pink"],
        )
    C.add_callout(s, "s41-call", 64, 598, 1152, 58, "考场三秒识别：先问「求极值还是判可行？」→ 极值且单峰选**三分**；含分式 `sum(a) / sum(b)` 选**分数规划移项 + 二分**！", tone="sky", size=19.0)
    M.save_slide(s, 41, "selection_table")


def _pitfall_row_roomy(g, x: float, y: float, w: float, h: float, num: str, title: str, cols, *, badge_tone: str = "pink") -> None:
    """Roomier 4-column pitfall card so 2-line body text fits completely inside inner cards."""
    C.add_card_in(g, x, y, w, h, tone="white", radius=14, accent_left=C.TONES[badge_tone]["strong"], border_w=1.4)
    C.add_badge_title_row_in(g, x + 18, y + 6, w - 36, num, title, tone=badge_tone, r=15, num_size=16, title_size=20.5)
    band_y = y + 42
    band_h = h - 50
    gap = 12.0
    n = len(cols)
    cw = (w - 36 - gap * (n - 1)) / n
    cx = x + 18
    for head, body, tone in cols:
        tn = C.TONES[tone]
        g.rect(cx, band_y, cw, band_h, rx=9, fill=tn["fill"], stroke=tn["border"], stroke_width=1.2)
        g.rect(cx + 6, band_y, cw - 12, 24, fill=tn["border"], stroke="none")
        C.add_rich_text_in(g, cx + 6, band_y, cw - 12, head, size=16.0, color=tn["text"], bold=True, leading=1.0, valign="middle", box_h=24, align="center")
        C.add_rich_text_in(g, cx + 8, band_y + 26, cw - 16, body, size=16.0, color=C.TEXT, code_color=tn["text"], leading=1.18, valign="middle", box_h=band_h - 28, align="center")
        cx += cw + gap


def slide_42_pitfalls() -> None:
    s = M.make_slide(42, "10 · 选型与避坑", "四大高频致命坑点排查卡（4 栏结构化避坑）")
    rows = [
        ("1", "while (r - l > eps) 在大坐标/高精度下死循环", "pink", [
            ("触发原因", "double 仅 15–17 位有效数字\n10^{7} 处 ulp 约 1.9 × 10^{-9}", "slate"),
            ("错误写法", "while (r - l > 1e-10)\n{ ... }", "pink"),
            ("正确写法", "for (int i = 1; i <= 100; i++)\n// 三分 100 次 / 二分 70 次", "mint"),
            ("自检口诀", "实数二分三分\n一律固定次数!", "amber"),
        ]),
        ("2", "整数三分遇连续平段误砍峰值", "amber", [
            ("触发原因", "f(m1) == f(m2) 时\n无法区分峰在左/中/右", "slate"),
            ("错误写法", "while (l < r)\n  if (f(m1)<f(m2)) l=m1;", "pink"),
            ("正确写法", "while (r - l > 5) {...}\nfor (i=l; i<=r; i++) 取最优", "mint"),
            ("自检口诀", "整数缩到剩 6 个\n暴力扫描最稳!", "amber"),
        ]),
        ("3", "0-1 分数规划漏验分母 b_{i} > 0", "violet", [
            ("触发原因", "分母 ≤ 0 时同乘移项\n不等号翻转或除零出错", "slate"),
            ("错误写法", "直接默认 sum(a)/sum(b) ≥ mid\n等价于 sum(a-mid·b) ≥ 0", "pink"),
            ("正确写法", "先证 sum(b) > 0（如 k≥1）\n再写判定函数 g(mid)", "mint"),
            ("自检口诀", "移项先看分母\n严格为正才变号!", "amber"),
        ]),
        ("4", "P4377 忘封顶或 P3199 用 BFS SPFA 超时", "sky", [
            ("触发原因", "超重仍需归并到 W；\nBFS 负环判定入队太慢", "slate"),
            ("错误写法", "丢弃 j+w > W 的状态\n或 BFS 判 cnt[v] >= n", "pink"),
            ("正确写法", "nxt = min(W, j + w[i]);\nDFS 版 SPFA 撞栈即退", "mint"),
            ("自检口诀", "≥W 必封顶 -INF\n高频负环用 DFS!", "amber"),
        ]),
    ]
    with s.group("s42-rows", bounds=Rect(64, 142, 1152, 520)) as g:
        ry = 142.0
        for num, tt, bt, cols in rows:
            _pitfall_row_roomy(g, 64, ry, 1152, 122, num, tt, cols, badge_tone=bt)
            ry += 132.0
    M.save_slide(s, 42, "pitfalls")


def slide_43_summary() -> None:
    s = M.make_slide(43, "11 · 总结与练单", "本讲核心知识速记清单与 WF 视野衔接")
    with s.group("s43-cards", bounds=Rect(64, 152, 1152, 314)) as g:
        cw = (1152 - 36) / 3.0
        specs = [
            ("tabler-outline/target", "三分法核心口诀", "sky", [
                "严格单峰找极值：两分点 `m1, m2`。",
                "极大值砍低侧，极小值砍高侧。",
                "实数固定 `100` 次，拒写 `eps` 死循环。",
                "整数缩至 `r - l ≤ 5` 后暴力扫尾。",
            ]),
            ("tabler-outline/trending-up", "凸函数速判法则", "violet", [
                "碗形为凸（弦在上），拱形为凹（弦在下）。",
                "正系数相加、取 `max`、仿射复合保凸。",
                "`|x - a_{i}|` 之和 → 中位数，`(x-a_{i})^{2}` 之和 → 平均数。",
                "为 Stage 6 斜率优化与 WQS 二分打地基。",
            ]),
            ("tabler-outline/scale", "0-1 分数规划三步曲", "mint", [
                "前提：分母 `sum(b) > 0` 严格为正！",
                "变形：移项造新权 `c_{i} = a_{i} - mid·b_{i}`。",
                "整数化乘常数（如 `1000`）彻底免浮点。",
                "结合贪心 / 封顶背包 / DFS 负环判定。",
            ]),
        ]
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 314, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 170, cw - 40, ic, tt, tone=tn, title_size=22.0)
            C.add_bullets_in(g, x + 20, by + 6, cw - 40, items, size=18.0, bullet_color=C.TONES[tn]["strong"], space_after=12)
    with s.group("s43-wf", bounds=Rect(64, 488, 1152, 102)) as g:
        C.add_card_in(g, 64, 488, 1152, 102, tone="amber", radius=16, accent_left="#F59E0B")
        C.add_chip_in(g, 88, 504, 240, 30, "ICPC WF 2024 视野衔接", tone="amber", size=16.0)
        C.add_rich_text_in(
            g, 88, 540, 1104,
            "ICPC World Finals 2024《Billboards》：通过连续几何函数建模与**高精度实数二分/三分数值求解**，把复杂的面积分割博弈\n稳稳落地——实数固定迭代次数与精度边界控制，正是顶尖赛场的基本功！",
            size=17.5, color=C.TEXT, align="start", leading=1.30,
        )
    C.add_callout(s, "s43-call", 64, 606, 1152, 52, "温故知新：下一次碰到「求最优比率」或「极值单峰」，请第一时间画出函数形状并写出移项不等式！", tone="sky", size=18.5)
    M.save_slide(s, 43, "summary")


def slide_44_practice() -> None:
    s = M.make_slide(44, "11 · 总结与练单", "课后分层练习清单与下讲衔接")
    with s.group("s44-tbl", bounds=Rect(64, 152, 1152, 344)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 344,
            headers=["层级", "推荐题号与名称", "核心训练点", "建议目标"],
            rows=[
                ["基础必做", "洛谷 P3382《【模板】三分法》", "秦九韶求值 + 固定 100 次实数三分", "一次 AC（5 位小数）"],
                ["巩固保凸", "洛谷 P1883《【模板】三分 | 函数》", "多个二次函数取 max 仍为凸函数", "独立分析保凸并 AC"],
                ["综合提升", "洛谷 P4377《Talent Show》", "分数规划 + 整数化 + 封顶 01 背包", "注意 -INF 与 ll 防溢出"],
                ["图论融合", "洛谷 P3199《最小圈》", "w - mid 变权 + DFS 版 SPFA 判负环", "8 位小数 + 70 次二分"],
                ["拓展挑战", "洛谷 P3705《新生舞会》", "分数规划 + 二分图最大权匹配", "衔接后续网络流/KM"],
            ],
            col_widths=[1.4, 3.2, 3.3, 2.1],
            header_size=18.5, cell_size=17.5,
            row_tones=["mint", "sky", "violet", "pink", None],
        )
    with s.group("s44-next", bounds=Rect(64, 518, 1152, 134)) as g:
        C.add_card_in(g, 64, 518, 1152, 134, tone="sky", radius=16, accent_left=C.PRIMARY)
        g.circle(122, 585, 34, fill=C.WHITE, stroke=C.PRIMARY, stroke_width=2.0)
        g.icon("tabler-outline/trophy", 104, 567, size=36, fill=C.PRIMARY_DARK, stroke_width=2.0)
        C.add_rich_text_in(g, 178, 540, 1004, "下一讲预告 · 第 36 讲《权值线段树、动态开点与线段树二分》", size=22.0, color=C.PRIMARY_DARK, bold=True, leading=1.0)
        C.add_rich_text_in(g, 178, 578, 1004, "把「值域二分」直接搬进线段树节点，实现单次 `O(log V)` 查询全局第 `k` 小与动态开点省空间！\n完成 P3382 + P4377 + P3199 后，你已具备冲刺 CSP-S 高分与省选入门的建模思维。", size=18.0, color=C.TEXT, leading=1.36)
    M.save_slide(s, 44, "practice")


def build_part3() -> None:
    slide_34_p3199_problem()
    slide_35_graph_reweight()
    slide_36_dfs_vs_bfs()
    slide_37_dfs_details()
    slide_38_p3199_code1()
    slide_39_p3199_code2()
    slide_40_p3199_trace()
    slide_41_selection_table()
    slide_42_pitfalls()
    slide_43_summary()
    slide_44_practice()
