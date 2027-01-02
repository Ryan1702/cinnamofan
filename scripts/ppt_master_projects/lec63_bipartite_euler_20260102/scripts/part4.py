"""Slides 36-45 for Lecture 63 (二分图最大匹配、KM与欧拉回路)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part4() -> None:
    # 36 Bipartite vs general graph matching note
    s = make_slide(36, "07 · 视野拓展", "知识边界：为什么一般图不能直接跑匈牙利算法？")
    with s.group("s36-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "奇环打破“交替染色”秩序", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_arrow_in(g, 190, 290, 326, 290, color=C.TONES["pink"]["strong"], width=2.4)
        C.add_arrow_in(g, 360, 304, 272, 396, color=C.TONES["pink"]["strong"], width=2.4)
        C.add_arrow_in(g, 246, 396, 174, 306, color=C.TONES["pink"]["strong"], width=2.4)
        C.add_graph_node_in(g, 168, 290, 20, "1", tone="sky", size=16)
        C.add_graph_node_in(g, 348, 290, 20, "2", tone="violet", size=16)
        C.add_graph_node_in(g, 258, 410, 20, "3", tone="pink", size=16)
        C.add_rich_text_in(g, 92, 456, 504, "在奇环里，同一个点既能当“偶位置”又能当“奇位置”，\n普通 vis[] 会错误地拦住合法增广路！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.42)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "一般图最大匹配：带花树（Edmonds）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "遇到奇环时把它缩成一朵“花”（Blossom）。",
            "缩花后继续跑 BFS 寻找增广路，找到再展开！",
            "复杂度：O(V^3)（在 Stage 7 进阶专题讲授）。",
            "提醒：比赛先判是不是二分图，别盲目写匈牙利！",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 748, 492, 364, 40, "一般图匹配需缩奇环（带花树）", tone="violet", size=16.0)
    C.add_callout(s, "s36-call", 64, 598, 1152, 54, "看到无向图匹配先黑白染色检查有无奇环——无奇环放心用匈牙利 / Dinic！", tone="violet", size=18.0)
    save_slide(s, 36, "blossom_preview")

    # 37 Mixed graph / Chinese postman intuition
    s = make_slide(37, "07 · 视野拓展", "欧拉回路进阶预告：混合图欧拉与网络流定向")
    with s.group("s37-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 616, 420, "1", "混合图欧拉回路（有向 + 无向边共存）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 560, [
            "先给每条无向边随便定一个方向。",
            "检查每个点的 (out - in)：若有奇数则直接无解！",
            "若全为偶数，转化为最大流判断是否能翻转部分边，",
            "使得所有点恰好满足 out == in。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 154, 492, 420, 40, "无向边定价 -> 最大流定向", tone="sky", size=16.5)
        cy2 = card_with_badge(g, 704, 152, 512, 420, "2", "为第 66 讲网络流埋下伏笔", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 732, cy2 + 24, 456, "今天学的两个核心概念，会在网络流中全面升维：\n\n1. 匈牙利增广路  ->  Dinic 分层多路增广\n2. KM 顶标松弛  ->  Primal-Dual 势能费用流", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.65)
        C.add_chip_in(g, 774, 492, 368, 40, "下一站：第 66–67 讲网络流", tone="mint", size=16.5)
    C.add_callout(s, "s37-call", 64, 598, 1152, 54, "图论算法从来不是孤立的，匹配、欧拉、网络流本质上共享同一套“增广与势能”语言！", tone="sky", size=18.0)
    save_slide(s, 37, "euler_mixed_preview")

    # 38 Matching problem patterns
    s = make_slide(38, "08 · 建模套路", "看见这 5 种题意描述，立刻联想到二分图匹配")
    patterns = [
        ("1", "“两两配对，最多能凑几对”", "直接建二分图求最大匹配 M", "sky"),
        ("2", "“选最少点/行/列，盖住全部目标”", "Konig 定理：最小点覆盖 = M", "violet"),
        ("3", "“选最多元素，任意两个不冲突”", "最大独立集 = V - M", "mint"),
        ("4", "“最少几个人走完 DAG 所有任务”", "拆点二分图：n - M", "amber"),
        ("5", "“一对一分配，使总收益/效率最大”", "KM 最大权完美匹配 (O(n^3))", "pink"),
    ]
    with s.group("s38-list", bounds=Rect(64, 152, 1152, 422)) as g:
        for i, (num, p_txt, ans, tn) in enumerate(patterns):
            ry = 158 + i * 82
            C.add_card_in(g, 64, ry, 1152, 70, tone="white", radius=12, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 110, ry + 35, 17, num, tone=tn, size=15)
            C.add_rich_text_in(g, 148, ry + 20, 490, p_txt, size=18.5, bold=True, color=C.TEXT, leading=1.0)
            C.add_arrow_in(g, 648, ry + 35, 704, ry + 35, color=C.TONES[tn]["strong"], width=2.2)
            C.add_chip_in(g, 718, ry + 16, 468, 38, ans, tone=tn, size=16.5)
    C.add_callout(s, "s38-call", 64, 598, 1152, 54, "考场识别模型的能力，往往比背模板本身更重要十倍！", tone="mint", size=18.5)
    save_slide(s, 38, "matching_patterns")

    # 39 Complete complexity summary
    s = make_slide(39, "09 · 知识总复盘", "本讲三大核心算法复杂度与模板全景表")
    headers = ["算法", "时间复杂度", "空间复杂度", "核心数据结构", "模板题"]
    rows_t = [
        ["匈牙利算法", "O(n * m)", "O(n + m)", "matchR + stamp vis", "P3386"],
        ["KM (BFS 迭代版)", "O(n^3)", "O(n^2)", "lx, ly, slack, pre", "P6577"],
        ["Hierholzer 欧拉路", "O(n + m log m)", "O(n + m)", "cur[] + 后序 reverse", "P7771"],
    ]
    with s.group("s39-tbl", bounds=Rect(64, 174, 1152, 290)) as _gt:
        C.add_table_in(_gt, 64, 174, 1152, 290, headers, rows_t, [250, 220, 190, 312, 180],
                       header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "center", "center"],
                       col_code={1, 2, 4}, row_tones=["sky", "violet", "mint"])
    with s.group("s39-tip", bounds=Rect(64, 488, 1152, 82)) as g:
        C.add_card_in(g, 64, 488, 1152, 82, tone="sky", radius=14)
        C.add_rich_text_in(g, 96, 514, 1088, "全部 3 份代码均已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 编译及样例验证！", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s39-call", 64, 598, 1152, 54, "建议把 P3386、P6577、P7771 收入你的比赛模板库（板子页），随时直接调用！", tone="sky", size=18.0)
    save_slide(s, 39, "summary_table")

    # 40 OI / ICPC / CF tips
    s = make_slide(40, "09 · 赛制实战", "OI / ICPC / CF 差异化拿分建议")
    cols = [
        ("1", "OI / 省选", "KM 必背 BFS 迭代版防卡；\n欧拉回路大链注意改写显式栈\n防止爆系统递归栈。", "sky"),
        ("2", "ICPC 区域赛", "二分图建模极其高频，\n团队模板库必须备齐：\n匈牙利 + KM + Dinic。", "violet"),
        ("3", "Codeforces", "欧拉路常伪装成构造题\n（重排字符串 / 翻转区间），\n遇到奇度数先判 NO！", "mint"),
    ]
    with s.group("s40-cards", bounds=Rect(64, 168, 1152, 398)) as g:
        for i, (num, head, desc, tn) in enumerate(cols):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 168, 368, 396, tone="white", radius=18, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 232, 24, num, tone=tn, size=19)
            C.add_rich_text_in(g, cx + 20, 282, 328, head, size=22.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 26, 336, 316, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.55)
    C.add_callout(s, "s40-call", 64, 598, 1152, 54, "匹配 + 欧拉是 ICPC 区域赛铜冲银、银冲金最容易稳拿的“图论套路题”！", tone="mint", size=18.0)
    save_slide(s, 40, "contest_tips")

    # 41 Step-by-step self-check for KM
    s = make_slide(41, "09 · 自检清单", "写完 KM 算法提交前，花 15 秒核对这 5 条")
    checks = [
        ("1", "所有权值与顶标数组是否全用 long long（防 5e11 溢出）？", "sky"),
        ("2", "不存在的边是否初始化为 -INF / 4，且重边取 max？", "violet"),
        ("3", "slack[] 是否在每轮 bfs(start) 开头重新设为 INF？", "amber"),
        ("4", "松弛循环 j 是否从 0 开始（包含虚拟右点 matchR[0]=start）？", "pink"),
        ("5", "输出匹配方案时注意题目问的是「左配右」还是「右配左」！", "mint"),
    ]
    with s.group("s41-list", bounds=Rect(64, 152, 1152, 422)) as g:
        for i, (num, txt, tn) in enumerate(checks):
            ry = 158 + i * 82
            C.add_card_in(g, 64, ry, 1152, 70, tone="white", radius=12, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 110, ry + 35, 17, num, tone=tn, size=15)
            C.add_rich_text_in(g, 148, ry + 20, 1040, txt, size=18.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s41-call", 64, 598, 1152, 54, "P6577 输出的是 matchR[1..n]（每个右点匹配的左点），读题一定看清下标顺序！", tone="amber", size=18.0)
    save_slide(s, 41, "km_checklist")

    # 42 Step-by-step self-check for Euler
    s = make_slide(42, "09 · 自检清单", "写完欧拉路径/回路提交前，花 15 秒核对这 5 条")
    checks_e = [
        ("1", "无向图与有向图度数判据是否没有混用？", "sky"),
        ("2", "要求字典序最小时，是否提前对每个 g[i] 升序排序？", "violet"),
        ("3", "是否在递归 dfs(v) 之前就执行 cur[u]++？", "amber"),
        ("4", "无向图是否按边编号 edgeId 标记已走，兼容重边和自环？", "pink"),
        ("5", "输出前是否校验 path.size() == m + 1 且执行 reverse？", "mint"),
    ]
    with s.group("s42-list", bounds=Rect(64, 152, 1152, 422)) as g:
        for i, (num, txt, tn) in enumerate(checks_e):
            ry = 158 + i * 82
            C.add_card_in(g, 64, ry, 1152, 70, tone="white", radius=12, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 110, ry + 35, 17, num, tone=tn, size=15)
            C.add_rich_text_in(g, 148, ry + 20, 1040, txt, size=18.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s42-call", 64, 598, 1152, 54, "这 5 条检查完，欧拉路基本一次提交 1A 稳过！", tone="mint", size=18.5)
    save_slide(s, 42, "euler_checklist")

    # 43 Mini quiz
    s = make_slide(43, "10 · 随堂快问", "3 道快问快答：检验你是否真的听懂了")
    qs = [
        ("1", "一个 4 个点的完全图 K4 是否存在欧拉回路？", "答：否！每个点度数为 3（奇数），共 4 个奇点，连欧拉路径也不存在。", "pink"),
        ("2", "DAG 共有 6 个点，拆点二分图最大匹配为 4，最少几条路径覆盖？", "答：n - M = 6 - 4 = 2 条路径！", "mint"),
        ("3", "KM 某轮松弛 d 后，已匹配的边还是相等子图的边吗？", "答：是的！端点在 S 和 T 内，(-d) + (+d) = 0 完全不变。", "sky"),
    ]
    with s.group("s43-qs", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, q, a, tn) in enumerate(qs):
            ry = 166 + i * 132
            C.add_card_in(g, 64, ry, 1152, 112, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 56, 20, num, tone=tn, size=17)
            C.add_rich_text_in(g, 152, ry + 20, 1020, q, size=19.5, bold=True, color=C.TEXT, leading=1.0)
            C.add_rich_text_in(g, 152, ry + 62, 1020, a, size=17.5, color=C.TONES[tn]["text"], leading=1.0)
    C.add_callout(s, "s43-call", 64, 598, 1152, 54, "三题全秒答说明核心直觉已经建立起来了！", tone="mint", size=18.5)
    save_slide(s, 43, "mini_quiz")

    # 44 Homework
    s = make_slide(44, "11 · 课后训练", "精选巩固题单（从模板到建模）")
    with s.group("s44-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "模板三连（必打）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "洛谷 P3386《二分图最大匹配》（匈牙利）。",
            "洛谷 P6577《二分图最大权完美匹配》（KM）。",
            "洛谷 P7771《欧拉路径》（Hierholzer）。",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=18)
        C.add_chip_in(g, 128, 492, 432, 42, "目标：全部 1A 且零调试", tone="sky", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "建模进阶题", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "洛谷 P1093 / P2055《假期的宿舍》（建模）。",
            "洛谷 P2764《最小路径覆盖问题》（拆点）。",
            "洛谷 P1341《无序字母对》（无向图欧拉路）。",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=18)
        C.add_chip_in(g, 728, 492, 404, 42, "把黑白染色与拆点练透", tone="violet", size=16.5)
    C.add_callout(s, "s44-call", 64, 598, 1152, 54, "完成 P3386 + P6577 + P7771 后，本讲知识就彻底落地了！", tone="mint", size=18.5)
    save_slide(s, 44, "homework")

    # 45 Next lecture
    s = make_slide(45, "11 · 下讲预告", "下一讲：第 64 讲《李超线段树、势能线段树与历史值初窥》")
    with s.group("s45-main", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 396, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 112, 206, 1056, "线段树不再只会维护区间和——让线段树存函数、剪势能、记历史：", size=21.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        cards = [
            ("1", "李超线段树", "中点优势线保留\n一招通杀无序斜率优化", "sky"),
            ("2", "势能线段树", "区间开方/取模\nmx <= 1 均摊剪枝", "violet"),
            ("3", "历史值双标记", "吉司机树 Beats 直觉\n历史最值时间轴", "mint"),
        ]
        for i, (num, head, sub, tn) in enumerate(cards):
            cx = 104 + i * 364
            C.add_card_in(g, cx, 274, 340, 232, tone=tn, radius=16)
            C.add_graph_node_in(g, cx + 170, 330, 22, num, tone="white", size=18)
            C.add_rich_text_in(g, cx + 20, 372, 300, head, size=21.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 20, 418, 300, sub, size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)
    C.add_callout(s, "s45-call", 64, 598, 1152, 54, "马上揭秘第 62 讲留下的悬念：无序斜率优化如何被李超线段树优雅秒杀！", tone="sky", size=18.5)
    save_slide(s, 45, "next_lecture")
