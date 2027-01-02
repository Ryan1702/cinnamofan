"""Lecture 67 Part 3 (slides 25-37): Lower/upper bound circulation (LOJ 115) & s-t max flow (LOJ 116)."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import LOJ115_CODE, LOJ116_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s25_bounds_intro() -> None:
    s = make_slide(25, "上下界网络流 · 问题引入", "每条管道既要不超过 r，还必须至少流过 l")
    with s.group("s25-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "生活中的上下界问题", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "排班表：每个员工每天至少工作 l 小时、最多 r 小时",
            "供水网：主干道必须保持保底流量 l，防管道冻裂",
            "矩阵填数：每行每列和被限制在 [L, R] 区间内",
            "所有约束统一写成：l(u, v) <= f(u, v) <= r(u, v)",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "目标分解：可行流 → 最大流 → 最小流", tone="sky", size=15.0)
    with s.group("s25-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 174, 520, "核心拆解：把每条边劈成两份！", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_card_in(g, 682, 240, 500, 96, tone="amber", radius=14)
        C.add_rich_text_in(g, 702, 260, 460, "保底流量 l(u, v)（死账：先强行灌满！）", size=18.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 702, 294, 460, "导致节点 u 少 l，节点 v 多 l", size=16.0, color=C.TEXT, align="center", leading=1.0)
        C.add_rich_text_in(g, 932, 348, 40, "+", size=28.0, bold=True, color=MINT, align="center", leading=1.0)
        C.add_card_in(g, 682, 392, 500, 96, tone="mint", radius=14)
        C.add_rich_text_in(g, 702, 412, 460, "弹性流量 f'(u, v) in [0, r - l]", size=18.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 702, 446, 460, "普通网络流边容量设为 r - l，用来平账！", size=16.0, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 682, 514, 500, 34, "还原真实流：f(u, v) = l(u, v) + f'(u, v)", tone="mint", size=15.0)
    C.add_callout(s, "s25-call", 64, 594, 1152, 54, "破局一句话：强行灌满保底 l 之后，问题瞬间退化成最普通的最大流平账！", tone="mint", size=18.0)
    save_slide(s, 25, "bounds_intro")


def _s26_bal_formula() -> None:
    s = make_slide(26, "无源汇可行流 · 余额记账", "每个节点的“净余缺” bal[u] = 流入下界 - 流出下界")
    with s.group("s26-fbg", bounds=Rect(64, 152, 1152, 114)) as g:
        C.add_card_in(g, 64, 152, 1152, 114, tone="sky", radius=16)
    C.add_formula(s, "s26-f1", r"\mathrm{bal}[u] = \sum_{(x,u)} l(x, u) - \sum_{(u,y)} l(u, y)", 88, 166, 1104, 86, size=24.0)
    with s.group("s26-cards", bounds=Rect(64, 290, 1152, 280)) as g:
        cards = [
            ("1", "bal[u] > 0（水多了！）", "mint", "超级源点 S' → u", "因为强制灌入的下界 > 流出下界，u 手里凭空多出 bal[u] 单位水，需要从 S' 注入并让它沿弹性边流出去！"),
            ("2", "bal[u] < 0（水少了！）", "pink", "u → 超级汇点 T'", "因为强制流出的下界 > 流入下界，u 欠了 |bal[u]| 单位水，需要沿弹性边收水后交给 T' 核销平账！"),
            ("3", "bal[u] == 0（刚好平！）", "slate", "无需连 S' 或 T'", "该节点保底流入恰好等于保底流出，什么额外边都不用连，只需保留普通弹性边 r - l 即可。"),
        ]
        for i, (num, title, tone, tag, desc) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 290, 368, 280, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=19.5)
            C.add_chip_in(g, x + 20, y, 220, 30, tag, tone=tone, size=14.5)
            C.add_rich_text_in(g, x + 20, y + 48, 328, desc, size=17.0, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 20, 520, 328, 30, "代码：bal[u] -= l; bal[v] += l;", tone=tone, size=14.0)
    C.add_callout(s, "s26-call", 64, 594, 1152, 54, "记忆绝招：正数说明“欠它流出去”（S' 补水给它），负数说明“需要流进来”（连向 T' 抽水）！", tone="sky", size=18.0)
    save_slide(s, 26, "bal_formula")


def _s27_ss_tt_visual() -> None:
    s = make_slide(27, "平账可视化 · LOJ 115", "超级源汇 S', T' 把所有余缺边全部“满流”才叫可行")
    with s.group("s27-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=MINT)
        C.add_chip_in(g, 92, 174, 460, 34, "左侧：S' 向 bal > 0 的点注入多余水量", tone="mint", size=16.0)
        C.add_chip_in(g, 728, 174, 460, 34, "右侧：bal < 0 的点向 T' 归还亏欠水量", tone="pink", size=16.0)
        nodes = {"S'": (180, 344, "violet"), "u": (468, 268, "mint"), "v": (468, 420, "sky"), "x": (808, 268, "pink"), "y": (808, 420, "amber"), "T'": (1096, 344, "violet")}
        def ep(u, v, lbl, col, off):
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=2.8)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            nx, ny = -dy / d, dx / d
            px, py = mx + nx * off, my + ny * off
            g.rect(px - 36, py - 11, 72, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
            C.add_rich_text_in(g, px - 36, py - 9, 72, lbl, size=13.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        ep("S'", "u", "+bal[u]", MINT, -38)
        ep("S'", "v", "+bal[v]", MINT, 38)
        ep("u", "x", "r - l", SKY, -34)
        ep("v", "y", "r - l", SKY, 34)
        ep("x", "T'", "-bal[x]", PINK, -38)
        ep("y", "T'", "-bal[y]", PINK, 38)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=17.0)
        C.add_chip_in(g, 92, 514, 1088, 38, "判定充要条件：dinic(S', T') == need（其中 need = 所有正 bal[i] 之和，因总账 sum bal = 0）！", tone="violet", size=16.0)
    C.add_callout(s, "s27-call", 64, 594, 1152, 54, "只要有一条 S' 出边或 T' 入边没跑满，就说明保底流量无论如何也凑不平 → 输出 NO！", tone="pink", size=18.0)
    save_slide(s, 27, "ss_tt_visual")


def _s28_restore_flow() -> None:
    s = make_slide(28, "方案还原 · 真实流量", "怎么输出每条边的真实合法流量 f(u, v)？")
    with s.group("s28-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "记住反向边编号 eid[i]", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "建普通弹性边 addEdge(u, v, r - l) 后",
            "此时 tot 恰好指向刚才插入的那条反向边！",
            "保存 `eid[i] = tot;` 与 `low[i] = l;`",
            "跑完 dinic 后，cap[eid[i]] 就是弹性流量 f'！",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "真实流量 = `low[i]` + `cap[eid[i]]`", tone="sky", size=15.5)
    with s.group("s28-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "正确性三秒核验", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "因为 0 <= cap[eid[i]] <= r - l 恒成立",
            "加上 l 后必满足 l <= low[i] + cap[eid[i]] <= r",
            "因为 S' 与 T' 全满流，每个点净流入 = 净流出",
            "因此所有边既满足上下界又严格流量守恒！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "双检：在范围 [l, r] 内 + 每个点流入等于流出", tone="mint", size=15.0)
    C.add_callout(s, "s28-call", 64, 594, 1152, 54, "千万别写成 cap[eid[i] ^ 1]！正边剩余容量是 (r-l)-f'，反边才是真实弹性流 f'！", tone="pink", size=18.0)
    save_slide(s, 28, "restore_flow")


def _s29_loj115_code1() -> None:
    add_code_slide(
        29, "代码精讲 · loj115_bound_circ.cpp (1/2)", "记录下界 `low[i]`、净余缺 `bal[]` 与反边号 `eid[i]`",
        "loj115_code_1", LOJ115_CODE, "loj115_bound_circ.cpp", 84, 99, [93, 94, 95, 96, 97],
        "核心四行", [
            "low[i] = l; 保存保底流量",
            "bal[u] -= l; bal[v] += l;",
            "addEdge(u, v, r - l); 弹性边",
            "eid[i] = tot; 记录反边编号",
        ],
        "边界检查", "如果存在输入 l > r，显然无解，可直接输出 NO 返回。",
        "无源汇网络只有虚拟源汇 ss = 0 与 tt = n + 1，无原图 s/t。", "sky",
    )


def _s30_loj115_code2() -> None:
    add_dual_code_slide(
        30, "代码精讲 · loj115_bound_circ.cpp (2/2)", "连接 S'/T' 平账边、判可行并还原真实流量",
        "loj115_code_2", LOJ115_CODE, "loj115_bound_circ.cpp",
        101, 111, [104, 106, 107, 110],
        112, 121, [112, 114, 119, 120],
        "判据只有一行：if (dinic() != need) 输出 NO，否则输出 low[i] + cap[eid[i]]！", "mint",
    )


def _s31_st_feasible() -> None:
    s = make_slide(31, "模型升级 · 有源汇可行流", "多了原图源汇 s, t 怎么办？连一条 (t, s, Inf) 边！")
    with s.group("s31-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=VIO)
        C.add_rich_text_in(g, 88, 174, 1104, "闭环魔法：加一条 (t → s, 容量 Inf) 把有源汇变成无源汇！", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_card_in(g, 168, 250, 944, 176, tone="sky", radius=18)
        C.add_rich_text_in(g, 380, 316, 520, "原图所有 [l, r] 管道（弹性容量 r - l）", size=19.0, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_graph_node_in(g, 240, 338, 26, "s", tone="mint", size=19.0)
        C.add_graph_node_in(g, 1040, 338, 26, "t", tone="amber", size=19.0)
        g.path("M 1040 368 L 1040 462 L 240 462 L 240 370", fill="none", stroke=PINK, stroke_width=3.2, dash="8 5", marker_end="arrow")
        g.rect(476, 444, 328, 34, rx=8, fill="#FFFFFF", stroke=PINK, stroke_width=1.5)
        C.add_rich_text_in(g, 476, 449, 328, "新增边 (t → s, 容量 Inf)", size=15.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_chip_in(g, 112, 508, 1056, 38, "此时 s 和 t 也满足流量守恒！而 (t → s) 边上流过的实际流量，恰好等于原图从 s 到 t 的总流量！", tone="violet", size=15.0)
    C.add_callout(s, "s31-call", 64, 594, 1152, 54, "记住：加完 (t, s, Inf) 并跑通 dinic(S', T') == need 后，反边 cap[backE] 就是基础可行流 base！", tone="violet", size=18.0)
    save_slide(s, 31, "st_feasible")


def _s32_st_maxflow() -> None:
    s = make_slide(32, "有源汇上下界最大流 · LOJ 116", "两阶段 Dinic：先找可行流，再沿残量图榨干 s → t")
    with s.group("s32-flow", bounds=Rect(64, 168, 1152, 160)) as g:
        steps = [
            ("1. 加 t→s (Inf)", "转为无源汇图", "sky"),
            ("2. dinic(S', T')", "满流则存在可行流", "violet"),
            ("3. 删 t→s 双边", "记 base=cap[backE]", "pink"),
            ("4. dinic(s, t)", "答案 = base + 增量", "mint"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
    with s.group("s32-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=MINT)
        C.add_rich_text_in(g, 88, 376, 1104, "为什么删边时只需把 t→s 正反容量设为 0，不用管 S'/T'？", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "第一阶段结束时，S' 出边已全部满流（cap = 0），根本走不进去",
            "T' 没有出边且与 T' 相连的反向边不会破坏 s→t 流量守恒",
            "因此只需把 `cap[backE] = 0; cap[backE ^ 1] = 0;` 彻底切断回边",
            "随后再跑一次普通 `dinic(s, t)`，直接榨干所有剩余弹性空间！",
        ], size=17.5, bullet_color=MINT, space_after=11)
        C.add_chip_in(g, 88, 526, 1104, 30, "注意：`dinic(s, t)` 若写死全局 s/t 容易出错，传参 `dinic(src, snk)` 最清爽！", tone="sky", size=14.5)
    C.add_callout(s, "s32-call", 64, 594, 1152, 54, "千万别忘了把 base 存下来再清零 `cap[backE]`！先后顺序写反直接输出 0。", tone="pink", size=18.0)
    save_slide(s, 32, "st_maxflow")


def _s33_loj116_code1() -> None:
    add_code_slide(
        33, "代码精讲 · loj116_bound_maxflow.cpp (1/2)", "参数化 Dinic 支持两次不同源汇调用",
        "loj116_code_1", LOJ116_CODE, "loj116_bound_maxflow.cpp", 25, 40, [25, 29, 30, 38],
        "重构技巧", [
            "`bfs(int src, int snk)` 传参源汇",
            "`dfs(int u, int snk, ll limit)` 同理",
            "`dinic(src, snk)` 一份代码跑两阶段",
        ],
        "防 bug 检查", "第一次调用 `dinic(ss, tt)`，第二次调用 `dinic(s, t)`，绝对不会串用源汇！",
        "相比全局写死 s/t 来回备份还原，参数化只需多打 2 个变量，安全十倍。", "sky",
    )


def _s34_loj116_code2() -> None:
    add_dual_code_slide(
        34, "代码精讲 · loj116_bound_maxflow.cpp (2/2)", "加 t→s 边判可行 + 删边后二次榨干最大流",
        "loj116_code_2", LOJ116_CODE, "loj116_bound_maxflow.cpp",
        91, 105, [95, 96, 97, 103],
        106, 120, [106, 107, 113, 114, 115, 116],
        "LOJ 116 核心 5 行：记 `backE=tot` → 判 `dinic(ss,tt)==need` → 存 base → 置零双边 → `base + dinic(s,t)`！", "mint",
    )


def _s35_st_minflow() -> None:
    s = make_slide(35, "有源汇上下界最小流 · LOJ 117", "把最大流最后一行改成“从 t 向 s 退流”！")
    with s.group("s35-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "最大流 vs 最小流只差一个方向", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "前半段 100% 相同：加 t→s (Inf)，跑 dinic(ss, tt)",
            "同样取出 `base = cap[backE]` 并置零 t→s 双边",
            "最大流：尽可能多送水，跑 `base + dinic(s, t)`",
            "最小流：尽可能退回多余水，跑 `base - dinic(t, s)`！",
        ], size=17.5, bullet_color=VIO, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "对称美学：从 t 往 s 走反边 = 把多余流量倒回 s！", tone="violet", size=14.5)
    with s.group("s35-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "为什么 `base - dinic(t, s)` 必合法？", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "残留图中 t → s 的每条边都是原图的有效弹性边/反边",
            "沿 t → s 推 1 单位，等价于减少 1 单位 s→t 净流量",
            "绝不会跌破任何边的下界 l（因为保底 l 不在残量图里）",
            "退到再也退不动时，剩下的净流量就是全局最小流！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "注意：LOJ 117 数据较大，尽量开足 ll 与快读", tone="amber", size=14.5)
    C.add_callout(s, "s35-call", 64, 594, 1152, 54, "一个模板通吃 LOJ 115 / 116 / 117：可行流看 need，最大流 +dinic(s,t)，最小流 -dinic(t,s)！", tone="mint", size=18.0)
    save_slide(s, 35, "st_minflow")


def _s36_bounds_table() -> None:
    s = make_slide(36, "全景总表 · 上下界家族", "四类上下界网络流解法一表打尽")
    with s.group("s36-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["问题类型", "额外加边", "第一阶段", "第二阶段 / 答案公式"],
            rows=[
                ["无源汇可行流 (LOJ 115)", "无", "dinic(S', T') == need", "low[i] + cap[eid[i]]"],
                ["有源汇可行流", "t → s (Inf)", "dinic(S', T') == need", "base = cap[backE]"],
                ["有源汇最大流 (LOJ 116)", "t → s (Inf)", "判可行并删 t→s 双边", "base + dinic(s, t)"],
                ["有源汇最小流 (LOJ 117)", "t → s (Inf)", "判可行并删 t→s 双边", "base - dinic(t, s)"],
                ["无源汇最小费用可行流", "按 [l, r, w] 拆", "mcmf(S', T') == need", "sum  l*w + mincost"],
            ],
            col_widths=[290, 200, 320, 342],
            row_tones=["sky", "slate", "mint", "violet", "amber"],
        )
    with s.group("s36-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "记住：如果还有费用，只需要把所有 `dinic` 换成 `mcmf`，并在开头提前累加保底费用 sum  l * w！", tone="sky", size=15.5)
    C.add_callout(s, "s36-call", 64, 594, 1152, 54, "考场遇“有费用且每条边至少走 1 次”的题，先强灌保底 l=1 记入答案，剩下的交给费用流！", tone="sky", size=18.0)
    save_slide(s, 36, "bounds_table")


def _s37_p3381_summary() -> None:
    s = make_slide(37, "建模提示 · 负费用下界技巧", "上下界 + 费用流的必杀套路：遇到负权边怎么先灌满？")
    with s.group("s37-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "直接强灌负费用边", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "若边 (u, v) 容量为 [0, c] 且费用 w < 0",
            "想直接套用不含负边的 Dijkstra 势能费用流？",
            "技巧：强行把这条边流满 c！先收下费用 c * w",
            "然后只保留它的反向边 (v → u, c, -w > 0)！",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "转化：把负权边 [0, c, w] 换成正权反边 [0, c, -w]", tone="sky", size=14.5)
    with s.group("s37-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "配合 S'/T' 平账完美收官", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "强灌后同样更新 bal[u] -= c; bal[v] += c;",
            "最后用 S'/T' 连 0 费平账边跑一次费用流",
            "连初始负边权都能彻底消除！",
            "彻底免去处理负费环的烦恼（但仍需无原始负环）",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "高阶模板：支持任意负权边的有源汇费用流！", tone="mint", size=14.5)
    C.add_callout(s, "s37-call", 64, 594, 1152, 54, "记法：负权边贪心先流满，再给反边正费用，不合适的话流量自己会退回来。", tone="violet", size=18.0)
    save_slide(s, 37, "neg_cost_bounds")


def build_part3() -> None:
    _s25_bounds_intro()
    _s26_bal_formula()
    _s27_ss_tt_visual()
    _s28_restore_flow()
    _s29_loj115_code1()
    _s30_loj115_code2()
    _s31_st_feasible()
    _s32_st_maxflow()
    _s33_loj116_code1()
    _s34_loj116_code2()
    _s35_st_minflow()
    _s36_bounds_table()
    _s37_p3381_summary()
