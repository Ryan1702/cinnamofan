"""Slides 36-47 for Lecture 65 (虚树与长链剖分)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part4() -> None:
    # 36 Summary of all 3 core algorithms
    s = make_slide(36, "09 · 知识总复盘", "虚树与长链剖分三大核心模板全景表")
    headers = ["技术", "预处理", "单次询问 / 总时间", "核心技巧", "模板题"]
    rows_t = [
        ["二次排序无栈虚树", "O(n log n)", "O(k log k)", "两排一去一连边 + 随手清", "P2495"],
        ["长链剖分 k 级祖先", "O(n log n)", "O(1)!", "2^r 跳 + 链头 up/down", "P5903"],
        ["长链剖分指针 DP", "O(n)", "严格 O(n)!", "f[son] = f[u] + 1 零拷贝", "CF 1009F"],
    ]
    with s.group("s36-tbl", bounds=Rect(64, 174, 1152, 290)) as _gt:
        C.add_table_in(_gt, 64, 174, 1152, 290, headers, rows_t, [250, 180, 220, 322, 180],
                       header_size=18.5, cell_size=17.0, aligns=["center", "center", "center", "center", "center"],
                       col_code={1, 2, 4}, row_tones=["sky", "violet", "mint"])
    with s.group("s36-note", bounds=Rect(64, 488, 1152, 82)) as g:
        C.add_card_in(g, 64, 488, 1152, 82, tone="sky", radius=14)
        C.add_rich_text_in(g, 96, 514, 1088, "全部 3 份 C++17 代码均已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 严格验证！", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    C.add_callout(s, "s36-call", 64, 598, 1152, 54, "本批 5 讲（61–65）已全面打通数论反演、DP 优化、匹配欧拉、高级线段树与高级树论！", tone="mint", size=18.0)
    save_slide(s, 36, "summary_table")

    # 37 Long-chain decomposition advanced application preview (CF 1009F -> BZOJ 4543 Hotel)
    s = make_slide(37, "09 · 进阶视野", "长链剖分还能干什么？树上三元组计数（经典 Hotel 题）")
    with s.group("s37-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "经典进阶题：选 3 个点两两距离相等", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "设 f[u][d]：u 子树内距 u 为 d 的点数。",
            "设 g[u][d]：u 子树内满足“还差 d 步就能凑齐",
            "等距三元组”的二元组数量！",
            "f 往后平移 1 格 (f[u]+1)，g 往前平移 1 格 (g[u]-1)！",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "一正一反双指针同步 O(1) 继承!", tone="violet", size=16.0)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "同样是严格 O(n) 解决！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 24, 516, "注意：如果存在 g[son] = g[u] - 1 这种\n向左平移指针的做法，记得在内存池\n每条长链两侧各多预留 len 格缓冲，\n防止 g[u] 访问到负数越界！", size=18.0, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 740, 492, 380, 40, "数组 pool 多开一倍防负下标越界", tone="mint", size=16.0)
    C.add_callout(s, "s37-call", 64, 598, 1152, 54, "长链剖分正反平移指针是 NOI / 省选树形 DP 压轴题的常见神来之笔！", tone="violet", size=18.0)
    save_slide(s, 37, "hotel_preview")

    # 38 Virtual tree checklist
    s = make_slide(38, "09 · 自检清单", "写完虚树提交前，15 秒快速核对这 5 条")
    checks = [
        ("1", "是否把根节点 1 放进了关键点数组 a（并设 mn[1] = INF）？", "sky"),
        ("2", "是否执行了「sort -> 补相邻 LCA -> 再 sort -> unique」？", "violet"),
        ("3", "建边时是否使用 vg[lca(a[i], a[i+1])].push_back(a[i+1])？", "amber"),
        ("4", "DP 退出前是否顺手 vg[u].clear() 并重置 isKey[u] = false？", "pink"),
        ("5", "需要真实边长时，是否把边权设为 dep[v] - dep[u]？", "mint"),
    ]
    with s.group("s38-list", bounds=Rect(64, 152, 1152, 422)) as g:
        for i, (num, txt, tn) in enumerate(checks):
            ry = 158 + i * 82
            C.add_card_in(g, 64, ry, 1152, 70, tone="white", radius=12, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 110, ry + 35, 17, num, tone=tn, size=15)
            C.add_rich_text_in(g, 148, ry + 20, 1040, txt, size=18.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s38-call", 64, 598, 1152, 54, "5 条全勾上，虚树题基本一次提交稳稳 AC！", tone="mint", size=18.5)
    save_slide(s, 38, "vtree_checklist")

    # 39 Long-chain checklist
    s = make_slide(39, "09 · 自检清单", "写完长链剖分提交前，15 秒快速核对这 5 条")
    checks_l = [
        ("1", "长儿子判断依据是子树最大深度 mxDep / len（不是 siz）？", "sky"),
        ("2", "O(1) k 级祖先是否预处理了整数 lg[] 表（零浮点 log2）？", "violet"),
        ("3", "查询 k == 0 时是否直接返回 x（防 lg[0] 越界）？", "amber"),
        ("4", "up/down 表是否仅在链头 t == u 时构建（保证总空间 O(n)）？", "pink"),
        ("5", "指针继承 DP 是否先递归长儿子，再分配并合并短儿子？", "mint"),
    ]
    with s.group("s39-list", bounds=Rect(64, 152, 1152, 422)) as g:
        for i, (num, txt, tn) in enumerate(checks_l):
            ry = 158 + i * 82
            C.add_card_in(g, 64, ry, 1152, 70, tone="white", radius=12, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 110, ry + 35, 17, num, tone=tn, size=15)
            C.add_rich_text_in(g, 148, ry + 20, 1040, txt, size=18.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s39-call", 64, 598, 1152, 54, "特别警惕 k == 0 的边界——lg[0] 未定义且无需跳跃，开头必写 if (k == 0) return x;！", tone="amber", size=18.0)
    save_slide(s, 39, "lcd_checklist")

    # 40 Contest tips
    s = make_slide(40, "10 · 赛制实战", "OI / ICPC / CF 怎么用好虚树与长链剖分？")
    cols = [
        ("1", "OI / 省选", "虚树与长链剖分是省选\n真题常客，必须练到\n10 分钟盲打无 Bug。", "sky"),
        ("2", "ICPC 区域赛", "无栈虚树代码极短，\n非常适合比赛高压下\n快速敲完一次 AC。", "violet"),
        ("3", "Codeforces", "CF 1009F 类深度 DP\n遇到 n=10^6 时别写\nDSU，直接长链剖分！", "mint"),
    ]
    with s.group("s40-cards", bounds=Rect(64, 168, 1152, 398)) as g:
        for i, (num, head, desc, tn) in enumerate(cols):
            cx = 64 + i * 392
            C.add_card_in(g, cx, 168, 368, 396, tone="white", radius=18, accent_top=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, cx + 184, 232, 24, num, tone=tn, size=19)
            C.add_rich_text_in(g, cx + 20, 282, 328, head, size=22.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 26, 336, 316, desc, size=18.0, color=C.TEXT_SUB, align="center", leading=1.55)
    C.add_callout(s, "s40-call", 64, 598, 1152, 54, "树上问题一旦卡在“O(n log n) 擦边 TLE”，长链剖分常常是救命绝招！", tone="mint", size=18.0)
    save_slide(s, 40, "contest_tips")

    # 41 Quiz
    s = make_slide(41, "10 · 随堂快问", "3 道快问快答：检验虚树与长链剖分的理解深度")
    qs = [
        ("1", "一组询问给 k = 5 个关键点（不含根 1），虚树最多有多少个节点？", "答：含根 1 最多 2k = 10 个节点（实际上至多 5 个关键点 + 4 个 LCA + 根 1）。", "sky"),
        ("2", "如果一棵树是一条 10^5 的链，用长链剖分求 k 级祖先最坏跳几步？", "答：还是严格 O(1)！因为整条链就是 1 条长链，up/down 表一步查出！", "mint"),
        ("3", "CF 1009F 中若某个短儿子子树深度为 3，它合并进父亲需要循环几次？", "答：仅 3 次（j = 1..3），绝不会遍历短儿子子树里的全部节点！", "violet"),
    ]
    with s.group("s41-qs", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, q, a, tn) in enumerate(qs):
            ry = 166 + i * 132
            C.add_card_in(g, 64, ry, 1152, 112, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 56, 20, num, tone=tn, size=17)
            C.add_rich_text_in(g, 152, ry + 20, 1020, q, size=19.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_rich_text_in(g, 152, ry + 62, 1020, a, size=17.5, color=C.TONES[tn]["text"], leading=1.0)
    C.add_callout(s, "s41-call", 64, 598, 1152, 54, "三题全秒答，恭喜你彻底拿下了虚树与长链剖分！", tone="mint", size=18.5)
    save_slide(s, 41, "mini_quiz")

    # 42 Complexity snapshot (Batch 61-65 review)
    s = make_slide(42, "11 · 五讲大复盘", "Stage 5 黄金五讲（61–65）完整能力地图")
    headers = ["讲次", "主题", "最核心破局思想", "代表母题"]
    rows_t = [
        ["第 61 讲", "莫比乌斯反演与整除分块", "mu 拆互质 + 商相同打包", "P2261, P2522, P1829"],
        ["第 62 讲", "DP 优化 I（MQ/CHT/四边形）", "单调队列 / 下凸壳 / opt 夹逼", "P1776, P3195, P1880"],
        ["第 63 讲", "二分图匹配、KM 与欧拉路", "增广翻转 + 顶标松弛 + 当前弧", "P3386, P6577, P7771"],
        ["第 64 讲", "李超树、势能树与 Beats", "中点留守 + mx<=1 剪枝", "P4097, P4145, P4655"],
        ["第 65 讲", "虚树与长链剖分", "两排无栈折树 + 指针零拷贝", "P2495, P5903, CF1009F"],
    ]
    with s.group("s42-tbl", bounds=Rect(64, 158, 1152, 376)) as _gt:
        C.add_table_in(_gt, 64, 158, 1152, 376, headers, rows_t, [130, 340, 410, 272],
                       header_size=18.5, cell_size=16.5, aligns=["center", "left", "left", "center"],
                       col_code={0, 3}, row_tones=["sky", "violet", "mint", "amber", "pink"])
    C.add_callout(s, "s42-call", 64, 598, 1152, 54, "这 5 讲合计 16 份经 g++-15 -Werror 编译验证的完整 C++17 源码，即拿即用！", tone="sky", size=18.0)
    save_slide(s, 42, "batch_review")

    # 43 Homework
    s = make_slide(43, "11 · 课后训练", "精选巩固题单（虚树 + 长链剖分）")
    with s.group("s43-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "必做模板三连", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "洛谷 P2495《消耗战》（二次排序无栈虚树）。",
            "洛谷 P5903《树上 k 级祖先》（长链剖分 O(1)）。",
            "CF 1009F《Dominant Indices》（指针继承 DP）。",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=16)
        C.add_chip_in(g, 128, 492, 432, 42, "目标：全部 1A 且零调试", tone="sky", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "省选进阶题", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "洛谷 P4103《大工程》（虚树三大路径统计）。",
            "洛谷 P3233《世界树》（虚树 + 归属划分）。",
            "洛谷 P5904《Hotel 加强版》（长链正反双指针）。",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=16)
        C.add_chip_in(g, 728, 492, 404, 42, "稳冲省选树论高分", tone="violet", size=16.5)
    C.add_callout(s, "s43-call", 64, 598, 1152, 54, "完成 P2495、P5903 与 CF 1009F，本讲内容就真正吃透了！", tone="mint", size=18.5)
    save_slide(s, 43, "homework")

    # 44-46 Key visual recaps (Memory layout, Recursion order, Error traps)
    s = make_slide(44, "12 · 速查卡片", "虚树与长链剖分：3 张核心记忆卡 (1/3)")
    with s.group("s44-main", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 396, tone="sky", radius=18)
        C.add_rich_text_in(g, 112, 224, 1056, "无栈虚树 6 行黄金口诀", size=26.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 112, 304, 1056, "1. 把根 1 塞进关键点数组 a\n2. 第一次 sort(a, cmpDfn)\n3. 循环补相邻 lca(a[i], a[i + 1])\n4. 第二次 sort(a, cmpDfn) + unique 去重\n5. 相邻连边 vg[lca(a[i], a[i+1])].push_back(a[i+1])\n6. DP 回溯顺手 vg[u].clear() + isKey[u] = false", size=21.0, color=C.TEXT, align="center", leading=1.55)
    C.add_callout(s, "s44-call", 64, 598, 1152, 54, "这 6 行堪称竞赛圈最优雅的代码模板之一！", tone="sky", size=18.5)
    save_slide(s, 44, "card_vtree")

    s = make_slide(45, "12 · 速查卡片", "虚树与长链剖分：3 张核心记忆卡 (2/3)")
    with s.group("s45-main", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 396, tone="violet", radius=18)
        C.add_rich_text_in(g, 112, 224, 1056, "O(1) k 级祖先三步公式", size=26.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 112, 316, 1056, "第一步：r = lg[k];  x = fa[x][r];  k -= (1 << r);\n第二步：k -= dep[x] - dep[top[x]];  x = top[x];\n第三步：return k >= 0 ? up[x][k] : down[x][-k];", size=22.0, bold=True, color=C.TEXT, align="center", leading=1.8, latin_font=C.F_CODE)
    C.add_callout(s, "s45-call", 64, 598, 1152, 54, "先用 2^r 确保链长 >= 剩余 k，再在链头 O(1) 查表，逻辑滴水不漏！", tone="violet", size=18.5)
    save_slide(s, 45, "card_kth_anc")

    s = make_slide(46, "12 · 速查卡片", "虚树与长链剖分：3 张核心记忆卡 (3/3)")
    with s.group("s46-main", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 396, tone="mint", radius=18)
        C.add_rich_text_in(g, 112, 224, 1056, "指针继承 DP 零拷贝口诀", size=26.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 112, 316, 1056, "1. 长儿子共享：f[son[u]] = f[u] + 1;\n2. 短儿子开池：f[v] = cur;  cur += len[v];\n3. 暴力合并：for (int j = 1; j <= len[v]; j++) f[u][j] += f[v][j-1];", size=21.0, bold=True, color=C.TEXT, align="center", leading=1.8, latin_font=C.F_CODE)
    C.add_callout(s, "s46-call", 64, 598, 1152, 54, "仅需 O(n) 空间与 O(n) 时间，轻松秒杀深度维百万级树形 DP！", tone="mint", size=18.5)
    save_slide(s, 46, "card_ptr_dp")

    # 47 Next lecture preview (Network Flow I!)
    s = make_slide(47, "12 · 下批预告", "下一批预告：第 66–70 讲《网络流、计算几何与期望进阶》")
    with s.group("s47-main", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 396, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 112, 206, 1056, "Stage 5 省选金牌武器库的下一站重头戏：", size=22.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        cards = [
            ("66", "网络流 I", "Dinic 最大流与最小割\n最大权闭合子图", "sky"),
            ("67", "网络流 II", "费用流 Primal-Dual\n上下界网络流", "violet"),
            ("68", "计算几何", "向量叉积、凸包\n与半平面交", "mint"),
        ]
        for i, (num, head, sub, tn) in enumerate(cards):
            cx = 104 + i * 364
            C.add_card_in(g, cx, 274, 340, 232, tone=tn, radius=16)
            C.add_graph_node_in(g, cx + 170, 330, 24, num, tone="white", size=17)
            C.add_rich_text_in(g, cx + 20, 372, 300, head, size=21.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 20, 418, 300, sub, size=17.0, color=C.TEXT_SUB, align="center", leading=1.45)
    C.add_callout(s, "s47-call", 64, 598, 1152, 54, "感谢坚持学完第 61–65 讲！准备好迎接网络流与计算几何的精彩世界吧！", tone="sky", size=18.5)
    save_slide(s, 47, "next_batch")
