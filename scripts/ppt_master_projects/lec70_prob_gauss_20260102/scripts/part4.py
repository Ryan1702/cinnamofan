"""Lecture 70 Part 4 (slides 37-46): Cheat sheets, mod-prime hint, batch milestone & next lecture."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s37_mod_gauss() -> None:
    s = make_slide(37, "赛场延伸 · 取模高斯消元", "如果期望要求对 998244353 取模怎么办？")
    with s.group("s37-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "把浮点数换成费马逆元", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "除法 `/ div` 全部改成乘逆元 `* qpow(div, Mod - 2)`",
            "选主元不再比 fabs 最大，只要找非零 `mat[r][i] != 0`",
            "全程整数运算，**彻底消灭浮点精度误差**！",
            "注意每次加减乘后立刻 `% Mod` 并防负数 `(x + Mod) % Mod`",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "CF / AtCoder 期望题标配：模 998244353！", tone="sky", size=14.5)
    with s.group("s37-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "树上待定系数也能取模！", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "把 `1.0 / denom` 换成 `qpow(denom, Mod - 2)`",
            "P4284 中的 `child` 因子同理在模意义下算逆元",
            "特判依然生效：若 `child % Mod == 0` 直接跳过",
            "同样严格 O(n log Mod) 或预处理逆元 O(n)！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "一通百通：浮点版与取模版逻辑 100% 相同", tone="mint", size=14.5)
    C.add_callout(s, "s37-call", 64, 594, 1152, 54, "小贴士：在模质数 P 下，只要分母不等于 0 (mod P)，就能用快速幂轻松求逆元！", tone="mint", size=18.0)
    save_slide(s, 37, "mod_gauss")


def _s38_card_p3232() -> None:
    s = make_slide(38, "速查卡片 · 1 / 3", "一般图游走与高斯消元核心骨架")
    with s.group("s38-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "建矩阵 4 行口诀", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "sz = n - 1（终点 n 不建方程）",
            "mat[u][u] = 1.0;",
            "if (v != n) mat[u][v] -= 1.0 / deg[v];",
            "if (u == 1) mat[u][sz + 1] = 1.0;",
        ], size=17.5, bullet_color=SKY, space_after=16)
        C.add_chip_in(g, 88, 514, 512, 34, "记得用 -= 兼容重边！", tone="sky", size=15.0)
    with s.group("s38-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "算边期望与贪心", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "高斯-约当消元直接得 val[1..n-1]",
            "ev += (u!=n ? val[u]/deg[u] : 0)",
            "ev += (v!=n ? val[v]/deg[v] : 0)",
            "降序排 ev 后乘 1, 2, ..., m 求和",
        ], size=17.5, bullet_color=VIO, space_after=16)
        C.add_chip_in(g, 672, 514, 520, 34, "复杂度 O(n^{3}) · 稳过 n <= 500", tone="violet", size=14.5)
    C.add_callout(s, "s38-call", 64, 594, 1152, 54, "浮点消元必须选列主元（fabs 最大），模质数消元选非零主元即可！", tone="violet", size=18.0)
    save_slide(s, 38, "card_p3232")


def _s39_card_tree() -> None:
    s = make_slide(39, "速查卡片 · 2 / 3", "树上随机游走 O(n) 待定系数速记")
    with s.group("s39-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "线性假设", "sky", "设 f[u] = k[u]·f[fa] + b[u]\n终点根 f[root] = 0\n每步等概率走任一邻边\n包含向上父边（deg=size）"),
            ("2", "DFS 1（自底向上）", "mint", "sumK = sum k[v]\nsumB = sum b[v]\ndenom = deg - sumK\nk = 1/denom, b = (d+sumB)/denom"),
            ("3", "DFS 2（自顶向下）", "amber", "if u == root: f[u] = 0\nelse:\n  f[u] = k[u]*f[fa] + b[u]\n递归所有儿子 v != fa"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 36, 324, txt, size=18.0, bold=True, color=C.TEXT, leading=1.9)
            C.add_chip_in(g, x + 22, 514, 324, 34, "复杂度 O(n) · 树上神器", tone=tone, size=14.5)
    C.add_callout(s, "s39-call", 64, 594, 1152, 54, "背牢这两行：`k = 1 / (deg - sumK)`，`b = (deg + sumB) / (deg - sumK)`！", tone="mint", size=18.0)
    save_slide(s, 39, "card_tree")


def _s40_card_reroot() -> None:
    s = make_slide(40, "速查卡片 · 3 / 3", "换根概率 DP（P4284）三步口诀")
    with s.group("s40-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "正难则反", "pink", "至少 1 个通电\n= 1 - 全部不通电\n单边不通因子:\n1 - w + w * off[v]"),
            ("2", "DFS 1 求 down", "sky", "down[u] = 1 - q[u]\n遍历儿子 v != fa:\n  dfs1(v, u)\n  down[u] *= factor(v)"),
            ("3", "DFS 2 求 up", "mint", "up[1] = 1.0\nif child < Eps: up[v]=1\nelse rest=up[u]*down[u]/child\nup[v] = 1 - w + w*rest"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 36, 324, txt, size=18.0, bold=True, color=C.TEXT, leading=1.9)
            C.add_chip_in(g, x + 22, 514, 324, 34, "ans += 1 - down[i]*up[i]", tone=tone, size=14.5)
    C.add_callout(s, "s40-call", 64, 594, 1152, 54, "记法：反面连乘最清爽，剥离儿子时先判 `child < Eps` 防除零 NaN！", tone="sky", size=18.0)
    save_slide(s, 40, "card_reroot")


def _s41_debug_checklist() -> None:
    s = make_slide(41, "考场急救 · 期望调试清单", "期望/概率题 WA 或输出 nan 时按这 6 条排查")
    with s.group("s41-list", bounds=Rect(64, 152, 1152, 418)) as g:
        checks = [
            ("1", "输出 nan / inf", "pink", "检查除法分母是否可能为 0（P4284 child）；检查高斯消元是否选主元。"),
            ("2", "整数除法变 0", "amber", "检查 `p / 100.0` 是否漏掉 `.0`；检查 `1.0 / deg[v]`。"),
            ("3", "结果整体偏大/偏小", "sky", "检查 P3232 终点 n 是否跳过；检查起点右侧常数是否填 1.0。"),
            ("4", "重边数据 WA", "violet", "检查建矩阵是否写成 `mat[u][v] -= ...` 而不是 `=`。"),
            ("5", "树上期待值错", "mint", "检查 deg 是否含向上父边；检查根结点是否设 f[root] = 0。"),
            ("6", "精度不够差 1e-6", "slate", "把 double 升级为 long double，输出前用 fixed << setprecision。"),
        ]
        for i, (num, title, tone, txt) in enumerate(checks):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 142
            y = card_with_badge(g, x, y0, 566, 128, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, y + 4, 522, txt, size=16.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s41-call", 64, 594, 1152, 54, "黄金习惯：期望题写完先用 2~3 个节点手算分数答案，对照程序输出小数！", tone="sky", size=18.0)
    save_slide(s, 41, "debug_checklist")


def _s42_batch_summary() -> None:
    s = make_slide(42, "本批总结 · 第 66–70 讲", "五大硬核专题全部打通，Stage 5 进度达 20 / 21！")
    with s.group("s42-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["讲次", "核心主题", "代表模板 / 母题", "核心直觉"],
            rows=[
                ["第 66 讲", "最大流与最小割定理", "P3376 / P2762 / P2774", "反向边反悔票 + Inf 绑定"],
                ["第 67 讲", "费用流与上下界网络流", "P3381 / LOJ 115 / 116", "退费 -w + 势能 + S'/T' 平账"],
                ["第 68 讲", "计算几何 I（精确整数）", "线段相交 / 鞋带 / 极角序", "__int128 叉积零误差"],
                ["第 69 讲", "计算几何 II（凸包与 HPI）", "P2742 / P1452 / P4196", "左转单调栈 + 先尾后头闭环"],
                ["第 70 讲", "概率期望与线性方程组", "P3232 / treeWalk / P4284", "有环消元 + 树上待定系数"],
            ],
            col_widths=[140, 320, 330, 362],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s42-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "全批配套 16 份 C++17 源码均已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 零警告验证！", tone="mint", size=15.0)
    C.add_callout(s, "s42-call", 64, 594, 1152, 54, "祝贺！Stage 5（省选与 ICPC 区域赛金奖武器库）已经完成 20 / 21 讲！", tone="mint", size=18.5)
    save_slide(s, 42, "batch_summary")


def _s43_review_map() -> None:
    s = make_slide(43, "知识图谱 · 依赖闭环", "看看第 70 讲如何串联起前面学过的三大板块")
    with s.group("s43-vis", bounds=Rect(64, 168, 1152, 340)) as g:
        C.add_card_in(g, 64, 168, 1152, 340, tone="white", radius=16, accent_top=SKY)
        C.add_flow_node_in(g, 110, 214, 240, 96, "第 46 讲", subtitle="期望基础与线性性", tone="sky")
        C.add_flow_node_in(g, 110, 356, 240, 96, "第 60 讲", subtitle="高斯消元模板", tone="violet")
        C.add_arrow_in(g, 354, 262, 516, 316, color=SKY, width=3.0)
        C.add_arrow_in(g, 354, 404, 516, 348, color=VIO, width=3.0)
        C.add_flow_node_in(g, 520, 282, 260, 102, "第 70 讲", subtitle="有环期望 / 树上消元", tone="mint")
        C.add_arrow_in(g, 784, 333, 916, 333, color=MINT, width=3.2)
        C.add_flow_node_in(g, 920, 282, 250, 102, "第 71 讲", subtitle="Min-Max 容斥进阶", tone="amber")
    with s.group("s43-bot", bounds=Rect(64, 524, 1152, 46)) as g:
        C.add_chip_in(g, 64, 524, 1152, 36, "课程总规划严格遵循 DAG 拓扑序：零超前引用、每讲都能直接复用前讲工具！", tone="sky", size=15.0)
    C.add_callout(s, "s43-call", 64, 594, 1152, 54, "下一讲（第 71 讲）将正式完成 Stage 5 收官，随后迈入 NOI 金牌 / ICPC WF 阶段（Stage 6）！", tone="sky", size=18.0)
    save_slide(s, 43, "review_map")


def _s44_self_eval() -> None:
    s = make_slide(44, "掌握度自评 · 达标标准", "达成这四项，期望 DP 与线性方程组彻底通关")
    with s.group("s44-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        goals = [
            ("1", "能识别有环期望", "sky", "一眼分清 DAG 递推、一般图方程组与树上待定系数三种场景。"),
            ("2", "稳写 P3232", "violet", "独立列出 1..n-1 方程、选主元高斯消元并正确贪心编边。"),
            ("3", "精通树上 O(n)", "mint", "能不查资料默写出 k = 1/(deg-sumK) 与 b = (deg+sumB)/(deg-sumK)。"),
            ("4", "掌握换根概率", "amber", "熟练运用“1 - 全不通电”反面转化并加上除零保护。"),
        ]
        for i, (num, title, tone, txt) in enumerate(goals):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=22.0)
            C.add_rich_text_in(g, x + 24, y + 14, 518, txt, size=18.5, color=C.TEXT, leading=1.45)
            C.add_chip_in(g, x + 24, y0 + 146, 518, 30, "达标线：独立 AC 对应模板题", tone=tone, size=14.0)
    C.add_callout(s, "s44-call", 64, 594, 1152, 54, "恭喜坚持到这里！你已经具备了省队 / ICPC 区域赛金奖级别的完整算法武器库。", tone="mint", size=18.0)
    save_slide(s, 44, "self_eval")


def _s45_contest_tips() -> None:
    s = make_slide(45, "全赛制实战提示 · OI / ICPC / CF", "同一套知识在不同赛制里的取分策略")
    with s.group("s45-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "OI / 省选", "sky", "遇期望题先写小数据暴搜 / 高斯消元拿 30–50 分，再尝试观察树形/链式线性结构冲满分！"),
            ("2", "ICPC 区域赛", "mint", "把高精度高斯消元（含取模版）与换根模板放进队伍模板书，遇到概率题 15 分钟稳敲。"),
            ("3", "Codeforces", "violet", "CF 最爱考“期望线性性 + 模 998244353”，看到 10^{5} 树上期望先想待定系数与换根！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["部分分+对拍", "模板书速敲", "模质数线性性"][i], tone=tone, size=14.5)
    C.add_callout(s, "s45-call", 64, 594, 1152, 54, "永远记住：在有环期望题上，小样例手推方程 + 小规模高斯消元对拍是最强护城河！", tone="sky", size=18.0)
    save_slide(s, 45, "contest_tips")


def _s46_next_lec() -> None:
    s = make_slide(46, "下讲预告 · 第 71 讲（Stage 5 收官）", "进阶数论与组合 II：原根、BSGS、exLucas 与 Min-Max 容斥")
    with s.group("s46-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "数论高阶三剑客", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "阶与原根（打通后续 NTT 模数理解）",
            "BSGS 与 exBSGS（大步小步求离散对数）",
            "exLucas（非质数模数大组合数）",
            "洛谷 P3846《BSGS》与 P4720《exLucas》",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "Stage 5 最终压轴讲次！", tone="sky", size=14.5)
    with s.group("s46-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "Min-Max 容斥神技", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "把“全部集齐期望”转化为“任意一个先出现期望”",
            "扩展 k-th Min-Max 容斥公式与推导",
            "洛谷 P3175《按位或》与 P4707《重返现世》",
            "配合 SOS DP 秒杀集邮类概率压轴题",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "即将解锁 Stage 6（主席树 / 平衡树 / SAM）！", tone="mint", size=14.5)
    C.add_callout(s, "s46-call", 64, 594, 1152, 54, "下一讲（第 71 讲）：Stage 5 圆满收官，向 NOI 金牌与 ICPC WF 全速进发！", tone="sky", size=18.5)
    save_slide(s, 46, "next_lec")


def build_part4() -> None:
    _s37_mod_gauss()
    _s38_card_p3232()
    _s39_card_tree()
    _s40_card_reroot()
    _s41_debug_checklist()
    _s42_batch_summary()
    _s43_review_map()
    _s44_self_eval()
    _s45_contest_tips()
    _s46_next_lec()
