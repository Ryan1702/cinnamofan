"""Lecture 67 Part 2 (slides 13-24): P3381 trace, Primal-Dual Johnson potential, Dijkstra MCMF."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import PD_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s13_p3381_trace() -> None:
    s = make_slide(13, "完整手推 · 洛谷 P3381", "3 轮最短路增广：最大流 50，最小总费用 280")
    with s.group("s13-tbl", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 286,
            headers=["轮次", "最便宜路径", "单位费用", "推流 f", "本轮增加费用", "累计 (流 / 费)"],
            rows=[
                ["第 1 轮", "4 → 2 → 3", "2 + 1 = 3", "20", "20 × 3 = 60", "20 / 60"],
                ["第 1 轮 (同费)", "4 → 3", "3", "20", "20 × 3 = 60", "40 / 120"],
                ["第 2 轮", "4 → 2 → 1 → 3", "2 + 9 + 5 = 16", "10", "10 × 16 = 160", "50 / 280"],
                ["第 3 轮", "无可达路径", "Inf", "0", "0", "50 / 280 (结束)"],
            ],
            col_widths=[160, 240, 180, 120, 220, 232],
            row_tones=["sky", "mint", "violet", "amber"],
        )
    with s.group("s13-bot", bounds=Rect(64, 462, 1152, 108)) as g:
        C.add_card_in(g, 64, 462, 1152, 108, tone="mint", radius=16)
        C.add_rich_text_in(g, 88, 480, 1104, "观察单调性（凸性）！", size=18.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 514, 1104, "增广路径的单位费用序列为：3 → 3 → 16，严格单调不降！若题目问“费用不超过 K 最多流多少”，只要按顺序推到超预算为止即可。", size=17.5, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s13-call", 64, 594, 1152, 54, "同费路径 4→2→3 与 4→3 在 SPFA+Dinic 的同一轮 DFS 中一次性就全推完了！", tone="sky", size=18.0)
    save_slide(s, 13, "p3381_trace")


def _s14_spfa_hack() -> None:
    s = make_slide(14, "引擎 2 · 为什么学 Primal-Dual", "SPFA 最坏 O(nm) 会被卡成超时，Dijkstra 稳如磐石")
    with s.group("s14-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "SPFA 的致命弱点", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "最坏时间 O(nm)，构造网格图即可卡满",
            "在 CF / ICPC / 省选里常出现专门针对 SPFA 的 hack",
            "但因为反向边带负权 -w，Dijkstra 不能直接用",
            "破局问题：能不能把所有边权安全地变成 >= 0？",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "目标：引入势能 h[]，让 Dijkstra 合法起飞！", tone="pink", size=15.0)
    with s.group("s14-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "Johnson 势能重赋权直觉", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "给每个点贴一个“海拔高度”势能 h[u]",
            "把边 (u, v) 的新费用改成：w' = w + h[u] - h[v]",
            "任何从 s 到 t 的路径总费用只增加 h[s] - h[t]（常数！）",
            "因此新图上的最短路 = 原图上的最短路！",
        ], size=17.5, bullet_color=VIO, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "中间点势能全部一正一负抵消：+h[u] - h[u] = 0", tone="violet", size=14.5)
    C.add_callout(s, "s14-call", 64, 594, 1152, 54, "这叫原始对偶（Primal-Dual）算法：每次用 O(m log n) 的 Dijkstra 彻底告别被卡 SPFA！", tone="violet", size=18.0)
    save_slide(s, 14, "spfa_hack")


def _s15_johnson_hero() -> None:
    s = make_slide(15, "势能重赋权 · 核心公式", "一条公式把所有负权边永久变成非负边")
    with s.group("s15-fbg", bounds=Rect(64, 152, 1152, 120)) as g:
        C.add_card_in(g, 64, 152, 1152, 120, tone="violet", radius=16)
    C.add_formula(s, "s15-f1", r"w'(u, v) = w(u, v) + h[u] - h[v] \ge 0", 88, 166, 1104, 92, size=27.0)
    with s.group("s15-cards", bounds=Rect(64, 296, 1152, 276)) as g:
        items = [
            ("1", "初始势能 h[i]", "sky", "若初始边权全 >= 0，直接设 h[i] = 0 即可！若存在初始负权边，只需开局跑 1 次 SPFA 赋值 h[i] = dis[i]。"),
            ("2", "每轮更新势能", "mint", "跑完 Dijkstra 得到新图最短路 dis[] 后，对所有可达点执行 h[i] += dis[i]；此时 h[t] 正好等于原图最短路真实费用！"),
            ("3", "累计总费用", "amber", "无需再沿路径逐边相加 cost[i]：沿着前驱增广 f 单位流量时，只需一句 `mc += f * h[t]`！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 296, 368, 276, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 10, 324, txt, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, 520, 324, 30, f"Primal-Dual 三大支柱 · {num}/3", tone=tone, size=14.0)
    C.add_callout(s, "s15-call", 64, 594, 1152, 54, "为什么每轮 h[i] += dis[i] 就能一直维持 w' >= 0？下一页用三行不等式直接证死！", tone="sky", size=18.0)
    save_slide(s, 15, "johnson_hero")


def _s16_pd_proof() -> None:
    s = make_slide(16, "严谨推导 · 非负不变量", "四步证明：增广与新增反向边后，新边权仍 >= 0")
    latex = (
        r"\begin{aligned}"
        r"d[v] &\le d[u] + w + h[u] - h[v] \\"
        r"h'[u] &= h[u] + d[u] \\"
        r"w' &= w + h'[u] - h'[v] \ge 0 \\"
        r"\text{tight} &\implies w'_{rev} = 0"
        r"\end{aligned}"
    )
    steps = [
        ("1", "由 Dijkstra 三角不等式得第一行", "sky"),
        ("2", "定义更新后的新势能 h'[u] = h[u] + d[u]", "violet"),
        ("3", "移项整理：所有原有残留边新权仍 >= 0", "mint"),
        ("4", "最短路上的边紧绷，其新反边费用恰好为 0！", "amber"),
    ]
    C.add_derivation_ladder(s, "s16-lad", 64, 152, 1152, 418, latex, steps, formula_size=22.0, left_ratio=0.60, header_title="Johnson 势能非负性数学归纳证明")
    C.add_callout(s, "s16-call", 64, 594, 1152, 54, "太优雅了：新生成的反边虽然原费用是负数 -w，但加上势能差后正好变成 0！", tone="mint", size=18.0)
    save_slide(s, 16, "pd_proof")


def _s17_pd_visual() -> None:
    s = make_slide(17, "势能图解 · 一眼看懂", "增广后 h[u] 更新，让负权反边自动归零")
    with s.group("s17-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=VIO)
        C.add_rich_text_in(g, 88, 174, 1104, "沿边 u → v (原费 +5) 增广后，势能差如何消除反边 -5？", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_card_in(g, 102, 232, 340, 236, tone="sky", radius=16)
        C.add_rich_text_in(g, 126, 252, 292, "增广前（h = 0）", size=19.0, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 126, 300, 292, "u 的最短路 dis[u] = 2\nv 的最短路 dis[v] = 7\n正边原权 = +5\n反边尚未出现", size=17.5, color=C.TEXT, leading=1.55)
        C.add_arrow_in(g, 452, 350, 504, 350, color=VIO, width=3.2)
        C.add_card_in(g, 514, 232, 340, 236, tone="violet", radius=16)
        C.add_rich_text_in(g, 538, 252, 292, "势能更新 h += dis", size=19.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 538, 300, 292, "h'[u] = 0 + 2 = 2\nh'[v] = 0 + 7 = 7\n势能差:\nh'[v] - h'[u] = +5", size=17.5, color=C.TEXT, leading=1.55)
        C.add_arrow_in(g, 864, 350, 916, 350, color=MINT, width=3.2)
        C.add_card_in(g, 926, 232, 254, 236, tone="mint", radius=16)
        C.add_rich_text_in(g, 944, 252, 218, "反边重赋权", size=19.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 944, 300, 218, "原反费 = -5\n加 h'[v]-h'[u]\n= -5 + 5\n= 0 (>= 0!)", size=17.5, bold=True, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 102, 502, 1078, 38, "这就是 Dijkstra 永远合法的核心魔术：反边的 -w 恰好被新势能差 +w 精准抵消成 0！", tone="mint", size=15.5)
    C.add_callout(s, "s17-call", 64, 594, 1152, 54, "写完 Primal-Dual 若想验算势能是否正确，可断言 `assert(nw >= 0);` 一测即知！", tone="violet", size=18.0)
    save_slide(s, 17, "pd_visual")


def _s18_pd_code1() -> None:
    add_code_slide(
        18, "代码精讲 · p3381_pd.cpp (1/4)", "数据结构与带势能 `nw` 的 Dijkstra 入口",
        "pd_code_1", PD_CODE, "p3381_pd.cpp", 11, 26, [13, 15, 22, 23],
        "与 SPFA 版对比", [
            "增加 `preV[]`, `preE[]` 记录增广前驱",
            "增加 `h[]` 势能数组（初始为 0）",
            "边结构与 `addEdge` 完全一致",
        ],
        "注意防撞名", "用 `preV` / `preE` 避开 `std::prev` 冲突；用 `pli` 简写 `pair<ll, int>`。",
        "如果图里初始存在负边权，只需在 while(dijkstra()) 前先跑一次 SPFA 初始化 h[]。", "sky",
    )


def _s19_pd_code2() -> None:
    add_code_slide(
        19, "代码精讲 · p3381_pd.cpp (2/4)", "小根堆 Dijkstra 与非负重赋权松弛",
        "pd_code_2", PD_CODE, "p3381_pd.cpp", 34, 48, [36, 42, 46, 47],
        "核心三行", [
            "if (d > dis[u]) continue; 跳过陈旧堆顶",
            "nw = cost[i] + h[u] - h[v] 必 >= 0",
            "顺手记录前驱 `preV[v]` 与 `preE[v]`",
        ],
        "为什么不用 vis[]？", "Dijkstra 配合 `if (d > dis[u]) continue;` 更短更稳且速度极快。",
        "注意 `dis[v]` 和 `d` 全程用 long long，防止势能叠加溢出 int。", "mint",
    )


def _s20_pd_code3() -> None:
    add_code_slide(
        20, "代码精讲 · p3381_pd.cpp (3/4)", "松弛收尾与 `dijkstra()` 返回判据",
        "pd_code_3", PD_CODE, "p3381_pd.cpp", 46, 58, [47, 49, 50, 57],
        "实现细节", [
            "只在 cap[i] > 0 的残留边上松弛",
            "记录到达 v 的那条边号 `preE[v]`",
            "返回 dis[t] < Inf 决定是否继续",
        ],
        "不可达点怎么办？", "更新 h[i] 时必须加 `if (dis[i] < Inf)`，绝不能把 Inf 加进势能！",
        "这一步漏判 `dis[i] < Inf` 会让势能变成垃圾值，后续 `h[u] - h[v]` 彻底炸裂。", "pink",
    )


def _s21_pd_code4() -> None:
    add_dual_code_slide(
        21, "代码精讲 · p3381_pd.cpp (4/4)", "更新势能 h[]、找瓶颈 f 与回溯推流",
        "pd_code_4", PD_CODE, "p3381_pd.cpp",
        59, 73, [65, 67, 69, 71],
        70, 81, [71, 72, 76, 77],
        "亮点：`mc += f * h[t];` 一行算出本轮费用，因为 h[t] 已累计为当前原图 s→t 最短路！", "violet",
    )


def _s22_mcmf_compare() -> None:
    s = make_slide(22, "引擎选型 · 横向对比", "SPFA + Dinic vs Primal-Dual：怎么选？")
    with s.group("s22-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["版本", "单轮找路复杂度", "支持初始负边权", "防卡能力", "适用场景"],
            rows=[
                ["SPFA + Dinic", "均摊快，最坏 O(nm)", "天然支持", "网格图易被 hack", "普通 OI / 蓝桥 / 大量同费边"],
                ["Primal-Dual (单路)", "稳定 O(m log n)", "开局加 1 次 SPFA", "绝对不怕卡", "CF / ICPC / 边权复杂题"],
                ["Primal-Dual + Dinic", "稳定 O(m log n) + 多路", "开局加 1 次 SPFA", "最稳最快", "省选 / WF 终极模板"],
            ],
            col_widths=[240, 220, 200, 200, 292],
            row_tones=["amber", "sky", "mint"],
        )
    with s.group("s22-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="sky", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "什么时候需要 Primal-Dual + 多路 Dinic？", size=19.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 506, 1104, "只需把 `dijkstra()` 后的回溯推流换成走 `cost[i] + h[u] - h[v] == 0` 零费边的 Dinic DFS（同样加 `vis[]` 防 0 费环），既有 Dijkstra 的稳，又有多路增广的快！", size=17.0, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s22-call", 64, 594, 1152, 54, "考场口诀：无卡常先写 SPFA+Dinic，遇 CF/ICPC 或大流量图直接切 Primal-Dual！", tone="mint", size=18.0)
    save_slide(s, 22, "mcmf_compare")


def _s23_maxcost_convex() -> None:
    s = make_slide(23, "变形拓展 · 费用流特性", "最大费用流取负 + “最小费用流函数是凸函数”")
    with s.group("s23-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "最大费用最大流（取负法）", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "建边时把单价取反：addEdge(u, v, cap, -w)",
            "最小费用求出 mincost 后，取反输出 -mincost",
            "注意此时初始有负边权，Primal-Dual 须先跑 SPFA",
            "若是“最大费用任意流”，当 dis[t] >= 0 立刻停止！",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "关键区别：只要再增广会亏钱 (dis[t] > 0) 就停", tone="sky", size=14.5)
    with s.group("s23-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=VIO)
        C.add_rich_text_in(g, 672, 172, 520, "费用函数 C(f)：斜率单调不降（下凸折线）", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        # Convex curve plot
        g.line(716, 464, 1148, 464, stroke=C.TEXT, width=2.2)
        g.line(716, 464, 716, 226, stroke=C.TEXT, width=2.2)
        pts = [(716, 464), (826, 442), (946, 396), (1056, 322), (1126, 238)]
        for i in range(len(pts) - 1):
            g.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], stroke=VIO, width=3.2)
        for px, py in pts:
            g.circle(px, py, 5.5, fill="#FFFFFF", stroke=VIO, stroke_width=2.2)
        C.add_rich_text_in(g, 1080, 470, 72, "流量 f", size=15.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_rich_text_in(g, 668, 212, 86, "费用 C(f)", size=14.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_chip_in(g, 672, 514, 520, 34, "边际成本递增 → 这也是后续 WQS 二分的理论基础！", tone="violet", size=14.5)
    C.add_callout(s, "s23-call", 64, 594, 1152, 54, "看到“最大费用流”和“恰好选 K 次”，立刻联想到：取负费用流 + 费用凸性！", tone="violet", size=18.0)
    save_slide(s, 23, "maxcost_convex")


def _s24_part2_recap() -> None:
    s = make_slide(24, "阶段小结 · 过渡", "下半场开启：每条边要求流量必须在区间 [l, r] 内！")
    with s.group("s24-cards", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "费用流已满血", "sky", "掌握了 SPFA+Dinic 与 Primal-Dual 势能法双模板，能处理最大流、最小费、最大费与任意流。"),
            ("2", "新挑战：下界 l", "mint", "如果每条水管不但有上限 r，还强制要求至少流过 l 单位水（即 l <= f <= r），怎么办？"),
            ("3", "平账破局法", "violet", "把每条边拆成“强行灌满 l”+“可自由调配 r - l”，再用超级源汇 S', T' 补齐路口亏欠！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["前半场核心已闭环", "上下界三大模板预警", "只用普通 Dinic 就能解！"][i], tone=tone, size=14.5)
    C.add_callout(s, "s24-call", 64, 594, 1152, 54, "惊喜：上下界网络流不需要写任何新流算法，100% 复用第 66 讲的 Dinic！", tone="mint", size=18.0)
    save_slide(s, 24, "part2_recap")


def build_part2() -> None:
    _s13_p3381_trace()
    _s14_spfa_hack()
    _s15_johnson_hero()
    _s16_pd_proof()
    _s17_pd_visual()
    _s18_pd_code1()
    _s19_pd_code2()
    _s20_pd_code3()
    _s21_pd_code4()
    _s22_mcmf_compare()
    _s23_maxcost_convex()
    _s24_part2_recap()
