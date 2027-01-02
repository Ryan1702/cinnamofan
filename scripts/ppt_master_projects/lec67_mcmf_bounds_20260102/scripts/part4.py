"""Lecture 67 Part 4 (slides 38-50): P2045 K-grid modeling, pitfalls, quiz, homework, cards & next."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s38_p2045_stmt() -> None:
    s = make_slide(38, "费用流建模 · 洛谷 P2045", "方格取数加强版：走 K 次从左上到右下，数只取一次")
    with s.group("s38-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "为什么不能只用普通 DP？", tone="amber", accent_top=AMB)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "走 K = 2 次还能开四维 DP；K = 10 直接维度爆炸！",
            "核心限制：每个格子可经过多次，但权值只拿 1 次",
            "关键建模：把格子拆成 `in` 与 `out` 两个点！",
            "在它们之间连**两条平行边**：得分边 + 免费边！",
        ], size=17.5, bullet_color=AMB, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "双边绝招：第 1 次拿权值，第 2..K 次免费通行", tone="amber", size=14.5)
    with s.group("s38-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=SKY)
        C.add_rich_text_in(g, 672, 174, 520, "单个格子 (i, j) 拆点连边示意图", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_graph_node_in(g, 760, 346, 26, "in", tone="sky", size=18.0)
        C.add_graph_node_in(g, 1100, 346, 26, "out", tone="mint", size=18.0)
        g.path("M 786 332 Q 930 250 1072 332", fill="none", stroke=PINK, stroke_width=3.2, marker_end="arrow")
        g.rect(836, 250, 188, 30, rx=8, fill=C.TONES["pink"]["fill"], stroke=PINK, stroke_width=1.4)
        C.add_rich_text_in(g, 836, 255, 188, "cap=1, cost=-w(i,j)", size=14.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        g.path("M 786 360 Q 930 442 1072 360", fill="none", stroke=SKY, stroke_width=2.8, dash="7 5", marker_end="arrow")
        g.rect(846, 408, 168, 30, rx=8, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.4)
        C.add_rich_text_in(g, 846, 413, 168, "cap=K-1, cost=0", size=14.5, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_chip_in(g, 672, 514, 520, 34, "向右/向下连边：out → 邻格 in (cap=K, cost=0)", tone="mint", size=14.5)
    C.add_callout(s, "s38-call", 64, 594, 1152, 54, "总流限制：源 s → (1,1)_{in} 连容量 K，费用 0；答案 = -mincost！", tone="sky", size=18.0)
    save_slide(s, 38, "p2045_stmt")


def _s39_other_mcmf_models() -> None:
    s = make_slide(39, "建模全景 · 费用流高频套路", "看到这四类题型，立刻联想费用流")
    with s.group("s39-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "带权二分图匹配", "sky", "左部连 s (1, 0)，右部连 t (1, 0)，中间连 (1, -w)。适合 n, m 规模中等且边稀疏。"),
            ("2", "货物运输 / 供需平衡", "mint", "仓库 s→i (库存, 0)，商店 j→t (需求, 0)，路线 i→j (Inf, 运费)。"),
            ("3", "多次走过只算一次", "violet", "拆点连双边：一条 (1, ±w) 拿分，一条 (K-1, 0) 免费重复通过。"),
            ("4", "修车 / 时间递增代价", "amber", "倒数第 k 个修的车产生 k×t 代价 → 工人拆成 n 个位置点，第 k 位费用 k×t！"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 8, 522, txt, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, "核心思想：用费用表达优先级与二次惩罚", tone=tone, size=14.0)
    C.add_callout(s, "s39-call", 64, 594, 1152, 54, "修车模型（P2053）是拆点费用流的巅峰经典，强烈建议课后手画一张 2 车 2 工人图！", tone="violet", size=18.0)
    save_slide(s, 39, "other_mcmf_models")


def _s40_pitfalls_1() -> None:
    s = make_slide(40, "避坑指南 · 费用流红线 (1/2)", "写费用流最容易 WA / TLE 的三大错误")
    with s.group("s40-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("1", "反边忘记设负费 -w", [
                ("触发原因", "照抄最大流加边", "slate"),
                ("错误写法", "cost[tot] = 0;", "pink"),
                ("正确写法", "cost[tot] = -w;", "mint"),
                ("自检口诀", "退流必须同时退钱", "sky"),
            ], "pink"),
            ("2", "DFS 漏写 vis[] 防 0 费环", [
                ("触发原因", "沿用普通 Dinic 习惯", "slate"),
                ("错误写法", "只判 dis[v]==dis[u]+w", "pink"),
                ("正确写法", "vis[u]=1; ... vis[u]=0;", "mint"),
                ("自检口诀", "有 0 费边必加 vis 锁", "sky"),
            ], "amber"),
            ("3", "Primal-Dual 误加 Inf 势能", [
                ("触发原因", "循环无条件更新 h[i]", "slate"),
                ("错误写法", "h[i] += dis[i];", "pink"),
                ("正确写法", "if(dis[i]<Inf) h[i]+=dis[i]", "mint"),
                ("自检口诀", "不可达点别碰势能", "sky"),
            ], "pink"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s40-call", 64, 594, 1152, 54, "写完 SPFA+Dinic 的 dfs 一定确认 `used == limit` 用 `break;` 而非 `return`（防漏恢复 vis）！", tone="pink", size=18.0)
    save_slide(s, 40, "pitfalls_1")


def _s41_pitfalls_2() -> None:
    s = make_slide(41, "避坑指南 · 上下界红线 (2/2)", "写上下界网络流最容易栽的三大坑")
    with s.group("s41-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("4", "bal[u] 流入流出写反", [
                ("触发原因", "正负号记忆混淆", "slate"),
                ("错误写法", "bal[u]+=l; bal[v]-=l;", "pink"),
                ("正确写法", "bal[u]-=l; bal[v]+=l;", "mint"),
                ("自检口诀", "u 流出扣减, v 流入增加", "sky"),
            ], "violet"),
            ("5", "还原流误读正边编号", [
                ("触发原因", "写错 cap 下标", "slate"),
                ("错误写法", "low[i] + cap[eid[i]^1]", "pink"),
                ("正确写法", "low[i] + cap[eid[i]]", "mint"),
                ("自检口诀", "反边容量才是实际流", "sky"),
            ], "sky"),
            ("6", "清零 t→s 前忘存 base", [
                ("触发原因", "顺序写反覆盖答案", "slate"),
                ("错误写法", "cap[backE]=0; base=...", "pink"),
                ("正确写法", "base=cap[backE]; 置零", "mint"),
                ("自检口诀", "先抄账再拆桥", "sky"),
            ], "violet"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s41-call", 64, 594, 1152, 54, "记忆：“先抄账再拆桥”，且无源汇/有源汇都别忘了把数组开到包含虚拟 S', T'！", tone="sky", size=18.0)
    save_slide(s, 41, "pitfalls_2")


def _s42_quiz() -> None:
    s = make_slide(42, "课堂快检 · 当堂巩固", "4 道高频判断题，检验是否真理解而非背模板")
    with s.group("s42-q", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "费用流总费用能用 int 吗？", "pink", "不能。即便单价与容量 <= 10^{4}，总流×单价乘积也极易突破 2^{31}，全程用 long long。"),
            ("2", "为什么 `dis[t] < Inf` 就能停止最大费任意流？", "sky", "取负后最小费等价最大费；一旦 `dis[t] >= 0` 说明继续增广不再增加收益，立刻停。"),
            ("3", "LOJ 115 中 sum bal[i] 一定等于 0 吗？", "mint", "一定！每条边给 u 减 l、给 v 加 l，总和恒为 0，所以正余额总和 = 负余额绝对值总和。"),
            ("4", "LOJ 117 最小流退流时要管 S' / T' 吗？", "violet", "不用管。把 t→s 双边置零后直接 `dinic(t, s)` 即可，S' 出边已满不会再被误走。"),
        ]
        for i, (num, q, tone, ans) in enumerate(items):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, q, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, y + 8, 522, ans, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, "理解不变量 · 考场零失误", tone=tone, size=14.0)
    C.add_callout(s, "s42-call", 64, 594, 1152, 54, "答对第 3 题说明你已彻底吃透上下界平账的守恒本质！", tone="mint", size=18.0)
    save_slide(s, 42, "quiz")


def _s43_homework() -> None:
    s = make_slide(43, "课后演练 · 梯度习题", "把费用流与上下界练成肌肉记忆的 5 道必刷题")
    with s.group("s43-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题号", "题目名称", "核心建模 / 考点", "难度"],
            rows=[
                ["洛谷 P3381", "【模板】最小费用最大流", "SPFA+Dinic 与 Primal-Dual 双写", "★★★"],
                ["LOJ 115", "无源汇有上下界可行流", "bal 平账 + 还原真实流量", "★★★"],
                ["LOJ 116", "有源汇有上下界最大流", "t→s 连 Inf + 二阶段 Dinic", "★★★★"],
                ["LOJ 117", "有源汇有上下界最小流", "t→s 连 Inf + base - dinic(t,s)", "★★★★"],
                ["洛谷 P2045", "方格取数加强版", "拆点双边（得分边 + 免费边）", "★★★★"],
            ],
            col_widths=[180, 320, 480, 172],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s43-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "加练挑战：洛谷 P2053《修车》与 P4015《运输问题》，全面巩固费用流建模手感！", tone="sky", size=15.5)
    C.add_callout(s, "s43-call", 64, 594, 1152, 54, "建议把 P3381 两套模板（SPFA 版与 Primal-Dual 版）相互对拍验证！", tone="sky", size=18.0)
    save_slide(s, 43, "homework")


def _s44_card_mcmf() -> None:
    s = make_slide(44, "速查卡片 · 1 / 3", "最小费用最大流双模板速记")
    with s.group("s44-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "SPFA + Dinic（OI 主力）", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "反边费用设为 -w，容量设为 0",
            "SPFA 严格松弛 dis[v] > dis[u] + cost[i]",
            "DFS 必加 `vis[u]=1 ... vis[u]=0`",
            "每推流 f 累加 `mincost += f * cost[i]`",
        ], size=17.5, bullet_color=SKY, space_after=16)
        C.add_chip_in(g, 88, 514, 512, 34, "优势：短小好写，天然支持初始负边权", tone="sky", size=14.5)
    with s.group("s44-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "Primal-Dual（防卡王牌）", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "重赋权 nw = cost[i] + h[u] - h[v] >= 0",
            "跑小根堆 Dijkstra，每轮仅 O(m log n)",
            "仅可达点更新：if(dis[i]<Inf) h[i]+=dis[i]",
            "推流 f 直接记账：`mc += f * h[t]`",
        ], size=17.5, bullet_color=VIO, space_after=16)
        C.add_chip_in(g, 672, 514, 520, 34, "优势：稳定不炸时间，CF / ICPC 首选", tone="violet", size=14.5)
    C.add_callout(s, "s44-call", 64, 594, 1152, 54, "记住：如果题目求“最大费用流”，只需把建边费用全取反 -w！", tone="mint", size=18.0)
    save_slide(s, 44, "card_mcmf")


def _s45_card_bounds() -> None:
    s = make_slide(45, "速查卡片 · 2 / 3", "上下界网络流三步口诀")
    with s.group("s45-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "强灌拆边", "sky", "bal[u] -= l;\nbal[v] += l;\naddEdge(u, v, r - l);\neid[i] = tot;"),
            ("2", "超级源汇平账", "mint", "bal[i] > 0: S'→i, need+=bal\nbal[i] < 0: i→T' (-bal)\n有源汇: 加 t→s (Inf)\n判 dinic(S',T') == need"),
            ("3", "还原与最值", "violet", "可行流: low[i]+cap[eid[i]]\n先存 base = cap[backE]\n再清零 t→s 正反双边\n最大+dinic(s,t) 最小-t,s"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 36, 324, txt, size=18.5, bold=True, color=C.TEXT, leading=1.88)
            C.add_chip_in(g, x + 22, 514, 324, 34, "先抄账 base，再拆桥置零", tone=tone, size=14.5)
    C.add_callout(s, "s45-call", 64, 594, 1152, 54, "背熟这 3 张卡片，上下界网络流任何题都能 5 分钟搭好完整框架！", tone="violet", size=18.0)
    save_slide(s, 45, "card_bounds")


def _s46_card_keywords() -> None:
    s = make_slide(46, "速查卡片 · 3 / 3", "网络流关键词 → 模型秒选字典")
    with s.group("s46-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题面关键词", "第一反应模型", "核心技巧"],
            rows=[
                ["最多同时 / 最大匹配 / 不相交路径", "普通最大流 Dinic", "二分图 O(m√n)"],
                ["选 A 必选 B / 收益与成本 / 二选一", "最大权闭合子图", "sumPos - minCut"],
                ["最小代价 + 最多流量 / 恰好走 K 次", "最小费用最大流", "SPFA 或 Primal-Dual"],
                ["每个点 / 边至少经过 l 次、最多 r 次", "上下界网络流", "强灌 l + S'/T' 平账"],
                ["走多次但权值只拿一次", "拆点双边费用流", "(1, -w) 与 (K-1, 0)"],
            ],
            col_widths=[430, 320, 402],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s46-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "终极心法：网络流题“建图定生死”，代码永远只是可复用的标准工具箱！", tone="sky", size=15.5)
    C.add_callout(s, "s46-call", 64, 594, 1152, 54, "遇到任何最优化题，只要出现“流量/匹配/二选一/守恒/保底”，先试试画一张网络流图！", tone="sky", size=18.0)
    save_slide(s, 46, "card_keywords")


def _s47_two_lec_wrap() -> None:
    s = make_slide(47, "双讲收官 · 第 66–67 讲", "网络流完整武器库已全部集齐")
    with s.group("s47-wrap", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "最大流引擎", "sky", "反向边 i^1 反悔机制\nDinic 分层 + 多路增广\n当前弧 + 炸点剪枝\n二分图 O(m√n)"),
            ("2", "最小割建模", "pink", "Max-Flow = Min-Cut\ndep != -1 提取 S 侧\n最大权闭合子图 P2762\n黑白染色独立集 P2774"),
            ("3", "费用流双模板", "violet", "反边费用 -w 退费\nSPFA+Dinic (加 vis[])\nPrimal-Dual Johnson 势能\n费用凸性与取负最大费"),
            ("4", "上下界全覆盖", "mint", "强灌保底 l + bal 平账\nLOJ 115 可行流还原\nLOJ 116 上下界最大流\nLOJ 117 上下界最小流"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 294
            y = card_with_badge(g, x, 152, 270, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 20, y + 24, 230, txt, size=17.5, color=C.TEXT, leading=1.78)
            C.add_chip_in(g, x + 20, 514, 230, 32, f"核心模块 {num}/4 已完成", tone=tone, size=14.0)
    C.add_callout(s, "s47-call", 64, 594, 1152, 54, "至此，Stage 5 图论板块最硬核的网络流篇章正式通关！", tone="mint", size=18.5)
    save_slide(s, 47, "two_lec_wrap")


def _s48_debug_checklist() -> None:
    s = make_slide(48, "考场急救 · 调试清单", "网络流 WA / TLE / RE 时按这 6 条逐行排查")
    with s.group("s48-list", bounds=Rect(64, 152, 1152, 418)) as g:
        checks = [
            ("1", "RE（数组越界）", "sky", "检查 Maxm 是否 >= 2*(原边+虚拟边+10)；检查源汇下标是否含 0 和 n+1。"),
            ("2", "WA（结果偏小）", "pink", "检查 tot 是否从 1 开始；检查是否漏开 long long；检查 Inf 是否小于答案。"),
            ("3", "WA（方案还原错）", "amber", "检查上下界是否用 cap[eid[i]]（反边）而非正边；检查 P2762 有没有改坏 dep[]。"),
            ("4", "TLE（跑不动）", "violet", "检查 Dinic 是否写了 int &i = cur[u]；检查 SPFA 是否被卡可换 Primal-Dual。"),
            ("5", "MLE / 栈溢出", "mint", "检查费用流 DFS 是否加了 vis[] 防 0 费环；检查是否忘记 `vis[u] = false;`。"),
            ("6", "多测数据串味", "slate", "检查是否重置 tot = 1 并把 head[0..t] 清零，禁止只清 1..n！"),
        ]
        for i, (num, title, tone, txt) in enumerate(checks):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 142
            y = card_with_badge(g, x, y0, 566, 128, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, y + 4, 522, txt, size=16.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s48-call", 64, 594, 1152, 54, "排查口诀：先查 RE/多测，再查 tot/ll/Inf，最后查 cur 引用与 vis 回溯！", tone="sky", size=18.0)
    save_slide(s, 48, "debug_checklist")


def _s49_self_eval() -> None:
    s = make_slide(49, "掌握度自评 · 达标标准", "达成这四项，网络流就能稳稳上考场！")
    with s.group("s49-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        goals = [
            ("1", "盲写 Dinic", "sky", "10 分钟内无错敲出含当前弧 + 炸点的 P3376 模板。"),
            ("2", "双版费用流", "violet", "能流畅写出 SPFA+Dinic，并能用势能法写 Primal-Dual 过 P3381。"),
            ("3", "上下界三连", "mint", "看到 [l, r] 立刻写出 bal + S'/T'，无痛切换 LOJ 115/116/117。"),
            ("4", "独立建模", "amber", "遇到闭合子图、黑白染色、拆点双边能在纸上独立画图验证。"),
        ]
        for i, (num, title, tone, txt) in enumerate(goals):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=22.0)
            C.add_rich_text_in(g, x + 24, y + 14, 518, txt, size=18.5, color=C.TEXT, leading=1.45)
            C.add_chip_in(g, x + 24, y0 + 146, 518, 30, "达标线：独立 AC 对应模板题", tone=tone, size=14.0)
    C.add_callout(s, "s49-call", 64, 594, 1152, 54, "网络流是回报率极高的赛场神兵——一旦建模成功，往往就是干净利落的满分！", tone="mint", size=18.0)
    save_slide(s, 49, "self_eval")


def _s50_next_lec() -> None:
    s = make_slide(50, "下讲预告 · 第 68 讲", "切入全新宇宙：用全整数叉积消灭一切浮点精度坑！")
    with s.group("s50-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "计算几何 I 核心内容", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "浮点斜率除零炸裂 vs 全整数 + `__int128` 铁律",
            "点积（投影/夹角）与叉积（面积/左右转）几何图解",
            "线段相交：快速排斥实验 + 两次跨立实验",
            "鞋带公式算面积 + Winding Number 判点在多边形内",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "ICPC 区域赛 / WF 必考几何基本功", tone="sky", size=14.5)
    with s.group("s50-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "零误差极角排序", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "告别 `atan2` 浮点误差的纯整数极角排序",
            "上下半平面划分 + 叉积定逆时针顺序",
            "共线点按到原点距离平方 `dist2` 破平局",
            "配套三份全整数 `__int128` 实战模板",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "Stage 5 进度：已完成 17 / 21 讲", tone="mint", size=14.5)
    C.add_callout(s, "s50-call", 64, 594, 1152, 54, "下一讲（第 68 讲）：计算几何 I，只用加减乘就能解决平面几何一切位置关系！", tone="sky", size=18.5)
    save_slide(s, 50, "next_lec")


def build_part4() -> None:
    _s38_p2045_stmt()
    _s39_other_mcmf_models()
    _s40_pitfalls_1()
    _s41_pitfalls_2()
    _s42_quiz()
    _s43_homework()
    _s44_card_mcmf()
    _s45_card_bounds()
    _s46_card_keywords()
    _s47_two_lec_wrap()
    _s48_debug_checklist()
    _s49_self_eval()
    _s50_next_lec()
