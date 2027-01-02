"""Lecture 66 Part 2 (slides 13-24): Dinic algorithm, cur arc, dead-node pruning, P3376 code & trace."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import P3376_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]
SLATE = C.TONES["slate"]["strong"]


def _s13_ek_bottleneck() -> None:
    s = make_slide(13, "算法演进 · 为什么需要 Dinic", "Edmonds-Karp 每次只找一条最短路，太慢了")
    with s.group("s13-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "EK 算法的瓶颈", tone="amber", accent_top=AMB)
        C.add_bullets_in(g, 88, y + 6, 512, [
            "每轮跑一次完整 BFS 只推 1 条增广路",
            "最坏情况要做 O(nm) 次 BFS，总复杂度 O(nm^{2})",
            "面对 n = 200, m = 5000 极易被卡常 TLE",
            "同一距离层上的很多路径被反复扫描浪费",
        ], size=17.5, bullet_color=AMB, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "痛点：一次 BFS 成本 O(m)，却只换回 1 条路", tone="amber", size=15.0)
    with s.group("s13-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "Dinic 的核心加速", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 6, 520, [
            "1 次 BFS 建出分层图（记录距 s 最短步数 dep）",
            "在分层图上用 DFS 一口气推完所有最短增广路",
            "配当前弧优化：死掉的边本轮绝不再扫第二遍",
            "每轮过后 dep[t] 严格增大，最多只需 n - 1 轮 BFS",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "升级：单轮找完所有阻塞流，最坏 O(n^{2}m)", tone="mint", size=15.0)
    C.add_callout(s, "s13-call", 64, 594, 1152, 54, "直觉：EK 像一次只派一辆卡车探路；Dinic 像先画好单行道地图，一次发满整个车队。", tone="sky", size=18.0)
    save_slide(s, 13, "ek_bottleneck")


def _s14_dinic_pipeline() -> None:
    s = make_slide(14, "Dinic 算法 · 整体流程", "外层循环 BFS 分层，内层 DFS 多路增广")
    with s.group("s14-flow", bounds=Rect(64, 164, 1152, 168)) as g:
        steps = [
            ("1. BFS 分层", "按 cap > 0 建 dep[]", "sky"),
            ("2. 判达汇点", "dep[t] == -1 则结束", "violet"),
            ("3. 重置 cur[]", "memcpy(cur, head)", "amber"),
            ("4. DFS 阻塞流", "只走 dep[v]=dep[u]+1", "mint"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
        g.path("M 1080 294 L 1080 322 L 192 322 L 192 296", fill="none", stroke=SKY, stroke_width=2.4, dash="7 5", marker_end="arrow")
        C.add_chip_in(g, 504, 306, 248, 28, "累计 ans += dfs(s, Inf)", tone="sky", size=14.0)
    with s.group("s14-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=SKY)
        C.add_rich_text_in(g, 88, 376, 1104, "为什么分层图约束 dep[v] == dep[u] + 1 如此关键？", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "彻底杜绝死循环：每走一步 dep 严格 +1，不可能绕圈回到已访问节点",
            "只走当前最短路径：强制所有增广路在 DAG 上向前推进，无多余绕路",
            "保证轮数上界：阻塞流走完后，原距离 dep[t] 的最短路全切断，下轮 dep[t] 必增大",
        ], size=17.5, bullet_color=SKY, space_after=12)
        C.add_chip_in(g, 88, 526, 1104, 30, "单轮时间 O(nm) · 最多 n - 1 轮 · 总时间最坏 O(n^{2}m)（实际远快！）", tone="mint", size=14.5)
    C.add_callout(s, "s14-call", 64, 594, 1152, 54, "写完 Dinic 后只要记住三个词：分层 BFS、多路 DFS、当前弧 cur[]。", tone="mint", size=18.5)
    save_slide(s, 14, "dinic_pipeline")


def _s15_level_graph() -> None:
    s = make_slide(15, "Dinic 可视化 · BFS 分层图", "只保留“层号恰好 +1”的前向有效边")
    with s.group("s15-vis", bounds=Rect(64, 152, 1152, 420)) as g:
        C.add_card_in(g, 64, 152, 1152, 420, tone="white", radius=16, accent_top=SKY)
        bands = [("dep = 0", 112, "sky"), ("dep = 1", 392, "mint"), ("dep = 2", 692, "violet"), ("dep = 3", 972, "amber")]
        for label, bx, tone in bands:
            g.rect(bx, 184, 180, 314, rx=16, fill=C.TONES[tone]["fill"], stroke=C.TONES[tone]["strong"], stroke_width=1.5, dash="6 4")
            C.add_chip_in(g, bx + 28, 198, 124, 30, label, tone=tone, size=14.5)
        nodes = {"s": (202, 356, "violet"), "a": (482, 290, "mint"), "b": (482, 424, "mint"), "c": (782, 290, "violet"), "d": (782, 424, "violet"), "t": (1062, 356, "amber")}
        edges = [
            ("s", "a", "30", SKY, None, -20),
            ("s", "b", "20", SKY, None, 20),
            ("a", "c", "15", MINT, None, -20),
            ("a", "d", "10", MINT, None, -18),
            ("b", "d", "20", MINT, None, 20),
            ("a", "b", "忽略", SLATE, "5 5", 26),
            ("c", "t", "20", VIO, None, -20),
            ("d", "t", "30", VIO, None, 20),
        ]
        for u, v, lbl, col, dsh, off in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=col, width=2.8 if col != SLATE else 1.8, dash=dsh)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            if u == "a" and v == "b":
                mx, my = mx + off, my
            elif u == "a" and v == "d":
                mx, my = sx + (ex - sx) * 0.35 + 18, sy + (ey - sy) * 0.35 - 16
            else:
                my = my + off
            g.rect(mx - 22, my - 11, 44, 22, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.1)
            C.add_rich_text_in(g, mx - 22, my - 9, 44, lbl, size=13.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 112, 514, 1040, 36, "虚线同层边 a → b（dep 均为 1）本轮绝不走，留给后续 dep 变化时自然解锁", tone="sky", size=15.0)
    C.add_callout(s, "s15-call", 64, 594, 1152, 54, "分层图把一般有向图瞬间压成一座“层层向前的 DAG”，DFS 无须打 vis[] 也能安心冲刺。", tone="sky", size=18.0)
    save_slide(s, 15, "level_graph")


def _s16_multipath_trace() -> None:
    s = make_slide(16, "Dinic 可视化 · 多路增广", "dfs(u, limit) 把剩余流量一次性拆分给多个儿子")
    with s.group("s16-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 88, 172, 512, "手推：带着 limit = 30 到达节点 a", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_arrow_in(g, 128, 344, 246, 344, color=SKY, width=3.4)
        g.rect(144, 314, 88, 24, rx=6, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.2)
        C.add_rich_text_in(g, 144, 317, 88, "流入 30", size=14.0, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 304, 326, 480, 260, color=MINT, width=3.2)
        g.rect(340, 246, 98, 24, rx=6, fill=C.TONES["mint"]["fill"], stroke=MINT, stroke_width=1.2)
        C.add_rich_text_in(g, 340, 249, 98, "先推 f1 = 15", size=14.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 304, 362, 480, 428, color=VIO, width=3.0)
        g.rect(340, 418, 98, 24, rx=6, fill=C.TONES["violet"]["fill"], stroke=VIO, stroke_width=1.2)
        C.add_rich_text_in(g, 340, 421, 98, "再推 f2 = 10", size=14.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_graph_node_in(g, 276, 344, 24, "a", tone="mint", size=18.0)
        C.add_graph_node_in(g, 508, 250, 22, "c", tone="mint", size=17.0)
        C.add_graph_node_in(g, 508, 438, 22, "d", tone="violet", size=17.0)
        C.add_chip_in(g, 88, 514, 512, 34, "一次 DFS 返回 used = 15 + 10 = 25（剩 5 退回上游）", tone="mint", size=15.0)
    with s.group("s16-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "多路增广的两条硬规则", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "剩余额度传 min(limit - used, cap[i])，绝不超支",
            "一旦 used == limit 立刻 return used，不浪费后续扫描",
            "边权更新成对执行：cap[i] -= f; cap[i ^ 1] += f;",
            "注意只有当 used == limit 时，当前边 i 才可能没榨干！",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "关键细节：return used 在 cur[u] 自增前触发！", tone="amber", size=15.0)
    C.add_callout(s, "s16-call", 64, 594, 1152, 54, "if (used == limit) return used; 放在 for 循环体内，下次再来 u 还能接着榨干当前边！", tone="amber", size=18.0)
    save_slide(s, 16, "multipath_trace")


def _s17_cur_arc_why() -> None:
    s = make_slide(17, "核心优化 · 当前弧", "不写 int &i = cur[u]，Dinic 会退化成指数级？")
    with s.group("s17-tbl", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 260,
            headers=["实现版本", "单轮最坏复杂度", "是否会重复扫死边", "赛场评测结果"],
            rows=[
                ["无当前弧优化（for int i = head[u]）", "可能指数级 / O(n^{2}m^{2})", "是，反复重扫满流边", "极易 TLE 炸分"],
                ["当前弧优化（for int &i = cur[u]）", "严格保证 O(nm)", "否，每条边最多被推进一次", "稳过 P3376 / 省选标配"],
                ["当前弧 + 炸点剪枝 dep[v] = -1", "仍 O(nm)，常数大幅下降", "否，且彻底跳过废点", "实战速度最优"],
            ],
            col_widths=[360, 260, 290, 242],
            row_tones=["pink", "mint", "sky"],
        )
    with s.group("s17-bot", bounds=Rect(64, 434, 1152, 136)) as g:
        C.add_card_in(g, 64, 434, 1152, 136, tone="sky", radius=16)
        C.add_rich_text_in(g, 88, 454, 1104, "为什么引用符号 & 是生死线？", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 490, 1104, "写 int &i = cur[u] 才能在循环推进 i = nxt[i] 时同步修改数组 cur[u]！少写一个 &，当前弧优化就静默失效，代码能 AC 小样例却在菊花图上直接 TLE。", size=18.0, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s17-call", 64, 594, 1152, 54, "口诀：当前弧必须传引用 &，且每轮 BFS 成功后务必重新 memcpy(cur, head, sizeof(head))。", tone="pink", size=18.0)
    save_slide(s, 17, "cur_arc_why")


def _s18_cur_arc_visual() -> None:
    s = make_slide(18, "当前弧 · 指针图解", "cur[u] 像推土机一样只往前扫，榨干的边永久跳过")
    with s.group("s18-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=SKY)
        C.add_rich_text_in(g, 88, 174, 1104, "节点 u 的出边链表（同一轮分层图 BFS 内）", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        edges = [("边 e1", "已满流 cap=0", "pink"), ("边 e2", "下游无路 dep=-1", "pink"), ("边 e3", "剩 12（当前正推）", "mint"), ("边 e4", "未探索", "sky")]
        for i, (name, st, tone) in enumerate(edges):
            x = 112 + i * 268
            C.add_card_in(g, x, 246, 224, 128, tone=tone, radius=14)
            C.add_rich_text_in(g, x + 16, 274, 192, name, size=20.0, bold=True, color=C.TONES[tone]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x + 16, 314, 192, st, size=15.5, color=C.TEXT, align="center", leading=1.0)
            if i < 3:
                C.add_arrow_in(g, x + 228, 310, x + 264, 310, color=C.TEXT, width=2.4)
        C.add_arrow_in(g, 760, 424, 760, 382, color=MINT, width=3.4)
        C.add_chip_in(g, 672, 432, 176, 34, "cur[u] 指向 e3", tone="mint", size=15.0)
        C.add_chip_in(g, 112, 496, 1028, 42, "左侧 e1 / e2 已被证明本轮绝无流量可榨：无论 u 被再次访问多少次，都从 e3 起步！", tone="sky", size=16.0)
    C.add_callout(s, "s18-call", 64, 594, 1152, 54, "势能分析：若 used == limit 没榨干 e3，则 cur[u] 停留在 e3，下一次还能继续推完它。", tone="mint", size=18.0)
    save_slide(s, 18, "cur_arc_visual")


def _s19_dead_prune() -> None:
    s = make_slide(19, "核心剪枝 · 炸点优化", "发现 v 推不出哪怕 1 单位水，立刻 dep[v] = -1")
    with s.group("s19-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "正确性边界：什么时候能炸点？", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 88, y + 6, 512, [
            "调用 f = dfs(v, min(limit - used, cap[i]))",
            "如果返回 f == 0，说明 v 在本轮分层图上已彻底废掉",
            "写 else dep[v] = -1; 将 v 从当前分层图移除",
            "因为传给 v 的额度 > 0，却连 1 单位也推不到 t",
        ], size=17.5, bullet_color=VIO, space_after=14)
        C.add_chip_in(g, 88, 514, 512, 34, "条件：limit - used > 0 且 cap[i] > 0 且 f == 0", tone="violet", size=14.5)
    with s.group("s19-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "常见错误写法对比", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 672, y + 6, 520, [
            "错误：在 dfs 入口处若 return 0 忘记判 limit == 0",
            "后果：若额度耗尽返回 0，会把还有活路的 v 误杀",
            "正确：for 循环里只在 f == 0 时标记 dep[v] = -1",
            "安全替代：在 dfs 末尾写 if (!used) dep[u] = -1;",
        ], size=17.5, bullet_color=PINK, space_after=14)
        C.add_chip_in(g, 672, 514, 520, 34, "记住：if (!used) dep[u] = -1 更简洁且零误杀！", tone="mint", size=14.5)
    C.add_callout(s, "s19-call", 64, 594, 1152, 54, "炸点剪枝只在“当前这一轮 BFS”内生效，下一轮 BFS 会 memset(dep, -1) 全部重建。", tone="sky", size=18.0)
    save_slide(s, 19, "dead_prune")


def _s20_p3376_stmt() -> None:
    s = make_slide(20, "母题实战 · 洛谷 P3376", "【模板】网络最大流：读入与数据范围分析")
    with s.group("s20-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "题目要素", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "点数 n <= 200，有向边数 m <= 5000",
            "边权容量 0 <= c <= 2^{31} - 1（注意重边！）",
            "总最大流可能超过 int 范围，必须用 long long",
            "源点 s、汇点 t 由输入给出，未必是 1 和 n",
        ], size=17.5, bullet_color=SKY, space_after=16)
        C.add_chip_in(g, 88, 514, 512, 34, "数组：Maxn = 205, Maxm = 10005, ll Inf = 1e18", tone="sky", size=14.5)
    with s.group("s20-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 172, 520, "样例图（s = 4, t = 3, 目标最大流 = 50）", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        nodes = {"4": (716, 346, "violet"), "2": (932, 260, "sky"), "1": (932, 434, "mint"), "3": (1140, 346, "amber")}
        edges = [("4", "2", "30", 0.50, -28), ("4", "3", "20", 0.25, -24), ("2", "3", "20", 0.50, -28), ("2", "1", "30", 0.28, -32), ("1", "3", "40", 0.50, 28)]
        for u, v, lbl, tpos, off in edges:
            x1, y1, _ = nodes[u]
            x2, y2, _ = nodes[v]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            sx, sy = x1 + dx * 27 / d, y1 + dy * 27 / d
            ex, ey = x2 - dx * 29 / d, y2 - dy * 29 / d
            C.add_arrow_in(g, sx, sy, ex, ey, color=SKY, width=2.8)
            mx, my = sx + (ex - sx) * tpos, sy + (ey - sy) * tpos
            if u == "2" and v == "1":
                mx += off
            else:
                my += off
            g.rect(mx - 18, my - 11, 36, 22, rx=6, fill="#FFFFFF", stroke=SKY, stroke_width=1.2)
            C.add_rich_text_in(g, mx - 18, my - 9, 36, lbl, size=14.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        for lbl, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, 24, lbl, tone=tone, size=18.0)
        C.add_chip_in(g, 672, 514, 520, 34, "重边无需手动合并：前向星直接并行插入即可", tone="mint", size=14.5)
    C.add_callout(s, "s20-call", 64, 594, 1152, 54, "看到容量达 2^{31}-1 立刻警觉：cap、used、ans、Inf 全部统一使用 long long！", tone="amber", size=18.0)
    save_slide(s, 20, "p3376_stmt")


def _s21_p3376_code1() -> None:
    add_code_slide(
        21, "代码精讲 · p3376_dinic.cpp (1/3)", "全局数组与成对加边函数 addEdge",
        "p3376_code_1", P3376_CODE, "p3376_dinic.cpp", 11, 25, [13, 15, 20, 22, 23],
        "实现要点", [
            "`tot` 初值必须设为 1",
            "正边容量为 c，反边容量为 0",
            "Maxm 必须开到 2 * m 以上",
        ],
        "防撞名检查", "所有全局数组避开 std::next / std::prev，统一使用 nxt 与 dep。",
        "每次调用 addEdge 同时插入 (2k, 2k+1) 一对边，后续靠 i ^ 1 瞬间定位对边。", "sky",
    )


def _s22_p3376_code2() -> None:
    add_code_slide(
        22, "代码精讲 · p3376_dinic.cpp (2/3)", "BFS 构造分层图（判断是否还存在增广路）",
        "p3376_code_2", P3376_CODE, "p3376_dinic.cpp", 27, 41, [29, 31, 38, 39],
        "核心逻辑", [
            "memset(dep, -1) 每轮清零层号",
            "仅当 cap[i] > 0 且未访问才入队",
            "用 dep[t] != -1 决定是否继续增广",
        ],
        "为什么不用 vis[]？", "dep[v] == -1 已经同时扮演了“未访问”和“不可达”两种角色。",
        "BFS 返回 false 时，此刻的 dep[u] != -1 恰好就是最小割的 S 侧点集。", "mint",
    )


def _s23_p3376_code3() -> None:
    add_dual_code_slide(
        23, "代码精讲 · p3376_dinic.cpp (3/3)", "DFS 多路增广 + 当前弧与 dinic() 主控",
        "p3376_code_3", P3376_CODE, "p3376_dinic.cpp",
        48, 63, [53, 56, 58, 61, 62],
        64, 79, [64, 68, 75, 77, 78],
        "记住 5 行核心：cur[u] 取引用、cap[i] -= f、cap[i^1] += f、满额即 return、废点 dep[v]=-1。", "violet",
    )


def _s24_p3376_trace() -> None:
    s = make_slide(24, "完整手推 · 洛谷 P3376", "样例 4 节点图：2 轮 BFS 推满最大流 = 50")
    with s.group("s24-tbl", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 286,
            headers=["轮次", "BFS 分层 dep[4, 2, 1, 3]", "增广路径与流量", "本轮累计", "剩余关键边容量"],
            rows=[
                ["第 1 轮", "dep = [0, 1, -, 1]", "4 → 3 (直接推流 20)", "20", "cap(4,3)=0, cap(4,2)=30"],
                ["第 1 轮", "同上 (dep[2]=1, dep[3]=1)", "4 → 2 无法走 dep=2", "20", "2→3 为同层边被跳过"],
                ["第 2 轮", "dep = [0, 1, 2, 2]", "4 → 2 → 3 (推流 20)", "40", "cap(4,2)=10, cap(2,3)=0"],
                ["第 2 轮", "同上 (dep[1]=2, dep[3]=2)", "4 → 2 → 1 → 3 (推流 10)", "50", "cap(4,2)=0, cap(2,1)=20"],
                ["第 3 轮", "dep[3] == -1 (终止)", "s 出边容量全为 0", "50", "最终最大流 = 50"],
            ],
            col_widths=[120, 260, 290, 120, 362],
            row_tones=["sky", "amber", "mint", "mint", "violet"],
        )
    with s.group("s24-bot", bounds=Rect(64, 462, 1152, 108)) as g:
        C.add_card_in(g, 64, 462, 1152, 108, tone="mint", radius=16)
        C.add_rich_text_in(g, 88, 480, 1104, "核对最小割：", size=18.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 514, 1104, "终止时 S = {4}，T = {1, 2, 3}；跨割边为 (4, 2) 容量 30 与 (4, 3) 容量 20，最小割 = 30 + 20 = 50 = 最大流！", size=17.5, color=C.TEXT, leading=1.2)
    C.add_callout(s, "s24-call", 64, 594, 1152, 54, "验证习惯：小样例手推完最大流后，顺手找一组等容量最小割，双保险零失误。", tone="mint", size=18.0)
    save_slide(s, 24, "p3376_trace")


def build_part2() -> None:
    _s13_ek_bottleneck()
    _s14_dinic_pipeline()
    _s15_level_graph()
    _s16_multipath_trace()
    _s17_cur_arc_why()
    _s18_cur_arc_visual()
    _s19_dead_prune()
    _s20_p3376_stmt()
    _s21_p3376_code1()
    _s22_p3376_code2()
    _s23_p3376_code3()
    _s24_p3376_trace()
