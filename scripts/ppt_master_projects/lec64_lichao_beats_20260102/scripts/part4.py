"""Slides 35-44 for Lecture 64 (李超线段树、势能线段树与历史值初窥)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part4() -> None:
    # 35 When Li Chao merges (tree DP!)
    s = make_slide(35, "08 · 拓展延伸", "李超树合并直觉：10 行代码搞定树上斜率优化 DP")
    with s.group("s35-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_flow_node_in(g, 112, 232, 300, 106, "merge(u, v, l, r)", subtitle="任意一侧为空直接返回另一侧", tone="sky")
        C.add_arrow_in(g, 418, 285, 484, 285, color=C.PRIMARY, width=2.6)
        C.add_flow_node_in(g, 490, 232, 300, 106, "递归合并左右儿子", subtitle="ls[u] = merge(ls[u], ls[v])", tone="violet")
        C.add_arrow_in(g, 796, 285, 862, 285, color=C.TONES["mint"]["strong"], width=2.6)
        C.add_flow_node_in(g, 868, 232, 300, 106, "把 best[v] 插回 u", subtitle="insert(u, l, r, best[v])", tone="mint")
        C.add_card_in(g, 112, 392, 1056, 132, tone="amber", radius=14)
        C.add_rich_text_in(g, 136, 422, 1008, "均摊复杂度证明：每条直线在合并过程中每次被重新 insert，深度至少 +1！", size=19.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 136, 466, 1008, "每条直线最多只下降 O(log V) 层，因此总复杂度严格 O(n log V)！（见 CF 932F）", size=17.5, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s35-call", 64, 598, 1152, 54, "因为李超树没有 pushdown，merge 竟然天然成立且只需 8 行代码！", tone="mint", size=18.5)
    save_slide(s, 35, "lichao_merge")

    # 36 Potential segment tree family
    s = make_slide(36, "08 · 拓展延伸", "势能线段树全家桶：哪些操作都可以用同一套思想？")
    headers = ["区间操作", "势能指标", "剪枝条件", "单元素最多有效修改"]
    rows_t = [
        ["区间向下开方 floor(sqrt(x))", "位数 log log x", "mx <= 1", "约 6 次 (V <= 10^{12})"],
        ["区间对 p 取模 x %= p", "log_{2} x", "mx < p", "O(log V)"],
        ["区间除 k 向下取整", "log_{k} x", "mx == 0", "O(log V)"],
        ["区间按位与 / 或", "特定 0/1 位计数", "tag 不改变区间掩码", "O(log V)"],
    ]
    with s.group("s36-tbl", bounds=Rect(64, 162, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 162, 1152, 344, headers, rows_t, [340, 260, 270, 282],
                       header_size=18.5, cell_size=17.0, aligns=["left", "center", "center", "center"],
                       col_code={2, 3}, row_tones=["sky", "violet", "mint", "amber"])
    C.add_callout(s, "s36-call", 64, 598, 1152, 54, "只要操作让势能单调锐减且可快速判定“整段无变化”，就能秒变势能线段树！", tone="sky", size=18.0)
    save_slide(s, 36, "potential_family")

    # 37 Summary decision table
    s = make_slide(37, "09 · 知识总复盘", "线段树进阶三大工具速查表")
    headers = ["工具", "核心节点信息", "时间复杂度", "典型母题"]
    rows_t = [
        ["李超线段树", "优势直线编号 best[u]", "O(log V) / O(log^2 V)", "P4097, P4655"],
        ["势能线段树", "sum + mx（剪枝开关）", "均摊 O(log log V * log n)", "P4145 区间开方"],
        ["历史最值 Beats", "curMx, hisMx + 双标记", "O(log n) 均摊", "区间加 + 历史最大"],
    ]
    with s.group("s37-tbl", bounds=Rect(64, 174, 1152, 290)) as _gt:
        C.add_table_in(_gt, 64, 174, 1152, 290, headers, rows_t, [250, 340, 312, 250],
                       header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "center"],
                       col_code={2, 3}, row_tones=["sky", "violet", "mint"])
    with s.group("s37-note", bounds=Rect(64, 488, 1152, 82)) as g:
        C.add_card_in(g, 64, 488, 1152, 82, tone="sky", radius=14)
        C.add_rich_text_in(g, 96, 514, 1088, "全部 3 份代码均已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 编译及官方样例验证！", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s37-call", 64, 598, 1152, 54, "把今天这 3 招加入你的数据结构兵器库，省选线段树题直接降维打击！", tone="mint", size=18.0)
    save_slide(s, 37, "summary_table")

    # 38-41 Checklists, Quiz, Contest tips
    s = make_slide(38, "09 · 自检清单", "写完李超线段树提交前，核对这 4 条铁律")
    checks = [
        ("1", "求 max 空节点返回 -INF，求 min 空节点返回 +INF。", "sky"),
        ("2", "insert / upd 里：先比 mid 并 swap，再分别检查 l 和 r 端点。", "violet"),
        ("3", "query 必须沿着根到 x 的整条路径逐层取 better！", "mint"),
        ("4", "遇浮点线段加 EPS = 1e-9，且特判竖直线 x0 == x1。", "amber"),
    ]
    with s.group("s38-list", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, txt, tn) in enumerate(checks):
            ry = 166 + i * 100
            C.add_card_in(g, 64, ry, 1152, 84, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 42, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 152, ry + 26, 1020, txt, size=19.0, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s38-call", 64, 598, 1152, 54, "4 条全勾上，李超树模板基本 1A！", tone="mint", size=18.5)
    save_slide(s, 38, "lichao_checklist")

    s = make_slide(39, "09 · 赛制实战", "OI / ICPC / CF 怎么用好本讲三大工具？")
    cols = [
        ("1", "OI / 省选", "李超树和历史最值 Beats\n是省选/NOI 常见压轴部件，\n务必做到零 Bug 熟练。", "sky"),
        ("2", "ICPC 区域赛", "遇到无序凸壳 DP 别硬刚\nCDQ 分治，直接贴李超树\n省出 25 分钟调下一题！", "violet"),
        ("3", "Codeforces", "势能开方 / 取模 / 除 k\n是 Div.2 D–E 高频常客，\n一眼认出剪枝即秒杀。", "mint"),
    ]
    with s.group("s39-cards", bounds=Rect(64, 168, 1152, 398)) as g:
        for i, (num, head, desc, tn) in enumerate(cols):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 168, 368, 396, tone="white", radius=18, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 232, 24, num, tone=tn, size=19)
            C.add_rich_text_in(g, cx + 20, 282, 328, head, size=22.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 26, 336, 316, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.55)
    C.add_callout(s, "s39-call", 64, 598, 1152, 54, "工具越顺手，考场心态越稳！", tone="sky", size=18.5)
    save_slide(s, 39, "contest_tips")

    s = make_slide(40, "10 · 随堂快问", "3 道快问快答：秒测掌握程度")
    qs = [
        ("1", "李超线段树插入一条全局直线时，最多同时递归左子树和右子树吗？", "答：绝不可能！因为两直线最多只有 1 个交点，交点不可能同时在左和右。", "mint"),
        ("2", "如果题目同时有“区间加”和“区间开方”，只判 mx <= 1 还能保证复杂度吗？", "答：不能！区间加会把 1 重新抬高补充势能，必须改用差值剪枝。", "pink"),
        ("3", "历史最大值下放标记时，应该先更新 curMx 还是先更新 hisMx？", "答：必须先用旧 curMx + 父 hisAdd 更新 hisMx，再用父 add 更新 curMx！", "sky"),
    ]
    with s.group("s40-qs", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, q, a, tn) in enumerate(qs):
            ry = 166 + i * 132
            C.add_card_in(g, 64, ry, 1152, 112, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 56, 20, num, tone=tn, size=17)
            C.add_rich_text_in(g, 152, ry + 20, 1020, q, size=19.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_rich_text_in(g, 152, ry + 62, 1020, a, size=17.5, color=C.TONES[tn]["text"], leading=1.0)
    C.add_callout(s, "s40-call", 64, 598, 1152, 54, "三题全答对，证明你已经彻底吃透本讲本质！", tone="mint", size=18.5)
    save_slide(s, 40, "mini_quiz")

    # 41 Complexity table for operations
    s = make_slide(41, "10 · 复杂度汇总", "不同李超树变体的操作时间与空间账本")
    headers = ["李超树变体", "插入时间", "单点查询", "空间复杂度"]
    rows_t = [
        ["全局直线（静态值域）", "O(log V)", "O(log V)", "O(V)"],
        ["有限线段 [L, R]（静态值域）", "O(log^2 V)", "O(log V)", "O(V)"],
        ["动态开点（巨大值域 10^9）", "O(log V)", "O(log V)", "O(n log V)"],
        ["树上合并（CF 932F）", "均摊 O(log V)", "O(log V)", "O(n log V)"],
    ]
    with s.group("s41-tbl", bounds=Rect(64, 164, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 164, 1152, 344, headers, rows_t, [420, 240, 240, 252],
                       header_size=18.5, cell_size=17.5, aligns=["left", "center", "center", "center"],
                       col_code={1, 2, 3}, row_tones=["sky", "violet", "mint", "amber"])
    C.add_callout(s, "s41-call", 64, 598, 1152, 54, "写完题先对照这张表算清时间与内存预算，绝不爆 MLE / TLE！", tone="sky", size=18.0)
    save_slide(s, 41, "lichao_complexity")

    # 42 Why no pushdown makes Li Chao clean
    s = make_slide(42, "10 · 深度思考", "再回味一次：为什么标记永久化让代码少了一半？")
    with s.group("s42-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "传统懒标记（需要 pushdown）", tone="slate", accent_top=C.TONES["slate"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "修改时必须先清旧标记。",
            "查询时也要调用 pushdown。",
            "合并/持久化时会破坏历史节点！",
        ], size=18.5, bullet_color=C.TONES["slate"]["strong"], space_after=16)
        C.add_chip_in(g, 148, 492, 392, 40, "节点状态随查询而改变", tone="slate", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "李超树标记永久化", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "查询操作完全只读（const），零修改！",
            "优势直线永远停在当前最优节点。",
            "天然兼容动态开点、持久化与合并！",
        ], size=18.5, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        C.add_chip_in(g, 740, 492, 380, 40, "极简、优雅、可扩展性拉满", tone="mint", size=16.5)
    C.add_callout(s, "s42-call", 64, 598, 1152, 54, "这种“只读查询 + 永久标记”的思想，将在 Stage 6 主席树中再次大放异彩！", tone="mint", size=18.0)
    save_slide(s, 42, "permanent_tag_insight")

    # 43 Homework
    s = make_slide(43, "11 · 课后训练", "精选巩固题单（从李超树到 Beats）")
    with s.group("s43-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "必做模板题", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "洛谷 P4097《Segment》（李超树线段板子）。",
            "洛谷 P4145《上帝造题的七分钟 2》（势能开方）。",
            "洛谷 P4655《Building Bridges》（李超树 DP）。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=16)
        C.add_chip_in(g, 128, 492, 432, 42, "目标：全部 1A 且零调试", tone="sky", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "省选挑战题", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "CF 932F《Escape Through Leaf》（李超树合并）。",
            "CF 438D《The Child and Sequence》（势能取模）。",
            "洛谷 P4314《CPU 监控》（历史最值双标记）。",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=16)
        C.add_chip_in(g, 728, 492, 404, 42, "冲刺省队 / ICPC 金牌必刷", tone="violet", size=16.5)
    C.add_callout(s, "s43-call", 64, 598, 1152, 54, "刷通这 6 题，高级线段树模块就真正融会贯通了！", tone="mint", size=18.5)
    save_slide(s, 43, "homework")

    # 44 Next lecture
    s = make_slide(44, "11 · 下讲预告", "下一讲：第 65 讲《虚树与长链剖分》")
    with s.group("s44-main", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 396, tone="white", radius=18, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 112, 206, 1056, "把十万个点的巨树折叠成 5 个点的微型树，再用长链剖分做到 O(1) 跳祖先：", size=21.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        cards = [
            ("1", "无栈虚树", "二次排序 + 相邻 LCA\n把空走廊全部折叠", "sky"),
            ("2", "O(1) k 级祖先", "长链剖分倍增跳链头\nup/down 查表一步到位", "violet"),
            ("3", "指针继承 DP", "f[son] = f[u] + 1\n把 O(n^2) 压成严格 O(n)", "mint"),
        ]
        for i, (num, head, sub, tn) in enumerate(cards):
            cx = 104 + i * 364
            C.add_card_in(g, cx, 274, 340, 232, tone=tn, radius=16)
            C.add_graph_node_in(g, cx + 170, 330, 22, num, tone="white", size=18)
            C.add_rich_text_in(g, cx + 20, 372, 300, head, size=21.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 20, 418, 300, sub, size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)
    C.add_callout(s, "s44-call", 64, 598, 1152, 54, "下一讲是本批 5 讲压轴收官，精彩图解管够！", tone="violet", size=18.5)
    save_slide(s, 44, "next_lecture")
