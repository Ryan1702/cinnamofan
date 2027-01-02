"""Slides 13-24 for Lecture 65 (虚树与长链剖分)."""

from __future__ import annotations

import cinnamo_svg as C
from common import card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part2() -> None:
    # 13 Virtual tree double-check: why unique matters
    s = make_slide(13, "02 · 母题一 P2495", "细节防错：二次排序去重时为什么必须再排一次？")
    with s.group("s13-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "容易踩中的 Bug", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "a.erase(unique(a.begin(), a.end()), a.end())",
            "只去掉“相邻重复”的元素！",
            "而且新加入的 LCA 排在末尾，并不按 dfn 有序。",
            "如果不先 sort 再 unique，会残留重复节点与自环！",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "unique 前必须先按 dfn 排序!", tone="pink", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "正确写法（绝不混用）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 24, 516, "sort(a.begin(), a.end(), cmpDfn);\na.erase(unique(a.begin(), a.end()), a.end());\n\n注：不同节点 dfn 互不相同，\n所以按 dfn 排好序后相同编号必相邻，\nunique() 用默认的 == 即可精确去重！", size=17.5, bold=True, color=C.TONES["mint"]["text"], leading=1.55)
        C.add_chip_in(g, 740, 492, 380, 40, "且保证 a[0] 永远是根节点 1！", tone="mint", size=16.5)
    C.add_callout(s, "s13-call", 64, 598, 1152, 54, "小细节：若题目允许关键点包含根节点 1，不要忘记 unique 会帮你自动合并重复的 1！", tone="sky", size=18.0)
    save_slide(s, 13, "vtree_unique_pitfall")

    # 14 Transition to Long-Chain Decomposition
    s = make_slide(14, "03 · 长链剖分", "从重链剖分到长链剖分：只改了“选儿子”的一行标准！")
    headers = ["对比维度", "重链剖分 (HLD · 第 55 讲)", "长链剖分 (LCD · 本讲)"]
    rows_t = [
        ["重儿子 / 长儿子标准", "子树节点数 siz[v] 最大", "子树最大深度 len[v] 最大"],
        ["任意路径跳链次数", "最多 O(log n) 条重链", "可能 O(sqrt(n)) 条长链"],
        ["所有链长之和 sum len", "等于总点数 n", "等于总点数 n（核心！）"],
        ["最杀手锏应用", "路径修改查询（套线段树）", "O(1) k 级祖先 + 深度维 DP"],
    ]
    with s.group("s14-tbl", bounds=Rect(64, 162, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 162, 1152, 344, headers, rows_t, [290, 420, 442],
                       header_size=18.5, cell_size=17.5, aligns=["center", "center", "center"],
                       row_tones=["sky", "pink", "mint", "violet"])
    C.add_callout(s, "s14-call", 64, 598, 1152, 54, "把 siz 换成 len，就解锁了两个神级黑科技：O(1) 求 k 级祖先 和 O(n) 深度统计 DP！", tone="violet", size=18.5)
    save_slide(s, 14, "hld_vs_lcd")

    # 15 Side-by-side HLD vs LCD visual diagram
    s = make_slide(15, "03 · 长链剖分", "直观对比图：胖子树 (HLD) vs 深长腿 (LCD)")
    with s.group("s15-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        cy1 = card_with_badge(g, 64, 152, 560, 420, "1", "重链剖分：偏向“节点多”的左子树", tone="sky", accent_top=C.PRIMARY)
        g.line(344, 240, 224, 312, stroke=C.PRIMARY, stroke_width=3.6)
        g.line(224, 312, 160, 392, stroke=C.PRIMARY, stroke_width=3.6)
        g.line(224, 312, 288, 392, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(344, 240, 464, 312, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(464, 312, 464, 392, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(464, 392, 464, 468, stroke=C.CARD_BORDER, stroke_width=2.0)
        for nx, ny, lbl, tn in [(344, 240, "1", "sky"), (224, 312, "2", "sky"), (160, 392, "4", "sky"),
                                (288, 392, "5", "slate"), (464, 312, "3", "slate"), (464, 392, "6", "slate"), (464, 468, "7", "slate")]:
            C.add_graph_node_in(g, nx, ny, 19, lbl, tone=tn, size=15)
        C.add_rich_text_in(g, 92, 504, 504, "两子树 siz 均为 3，按先遍历选左重儿子！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.0)

        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "长链剖分：偏向“深度大”的右子树", tone="mint", accent_top=C.TONES["mint"]["strong"])
        g.line(930, 240, 810, 312, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(810, 312, 746, 392, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(810, 312, 874, 392, stroke=C.CARD_BORDER, stroke_width=2.0)
        g.line(930, 240, 1050, 312, stroke=C.TONES["mint"]["strong"], stroke_width=3.6)
        g.line(1050, 312, 1050, 392, stroke=C.TONES["mint"]["strong"], stroke_width=3.6)
        g.line(1050, 392, 1050, 468, stroke=C.TONES["mint"]["strong"], stroke_width=3.6)
        for nx, ny, lbl, tn in [(930, 240, "1", "mint"), (810, 312, "2", "slate"), (746, 392, "4", "slate"),
                                (874, 392, "5", "slate"), (1050, 312, "3", "mint"), (1050, 392, "6", "mint"), (1050, 468, "7", "mint")]:
            C.add_graph_node_in(g, nx, ny, 19, lbl, tone=tn, size=15)
        C.add_rich_text_in(g, 672, 504, 516, "右子树 len=3 > 左子树 len=2，整条长链被选中！", size=16.5, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s15-call", 64, 598, 1152, 54, "黄金性质：任意点 x 的 k 级祖先所在的链，其链长 len 一定 >= k！（否则它早就更深了！）", tone="mint", size=18.0)
    save_slide(s, 15, "hld_vs_lcd_visual")

    # 16 O(1) k-th ancestor theorem & 3-step jump diagram
    s = make_slide(16, "04 · O(1) k 级祖先", "长链剖分三步跳祖先：为什么查询只需 O(1) 时间？")
    with s.group("s16-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        steps = [
            ("1", "跳最大 2 的幂", "r = lg[k]\nx = fa[x][r]\nk -= (1 << r)", "剩余 k < 2^r", "sky"),
            ("2", "跳到链头 top[x]", "x 所在链长必 >= 2^r!\nk -= dep[x]-dep[top]\nx = top[x]", "一步直达链头", "violet"),
            ("3", "up/down 查表", "k >= 0: return up[x][k]\nk < 0: return down[x][-k]", "严格 O(1)!", "mint"),
        ]
        for i, (num, head, body, chip, tn) in enumerate(steps):
            cx = 92 + i * 378
            C.add_card_in(g, cx, 198, 340, 294, tone=tn, radius=16)
            C.add_graph_node_in(g, cx + 170, 248, 22, num, tone="white", size=18)
            C.add_rich_text_in(g, cx + 20, 286, 300, head, size=20.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 20, 328, 300, body, size=16.5, color=C.TEXT, align="center", leading=1.45, latin_font=C.F_CODE)
            C.add_chip_in(g, cx + 70, 434, 200, 34, chip, tone="white", size=15.0)
            if i < 2:
                C.add_arrow_in(g, cx + 344, 345, cx + 374, 345, color=C.PRIMARY, width=2.8)
        C.add_rich_text_in(g, 92, 520, 1088, "核心不等式证明：跳了 2^r 步后，新点子树高度 >= 2^r，所以它所在长链长度 >= 2^r > 剩余 k！", size=17.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s16-call", 64, 598, 1152, 54, "因为每条长链只在链头存 len 个 up 和 len 个 down，总预处理空间严格仅 O(n)！", tone="mint", size=18.0)
    save_slide(s, 16, "kth_anc_3steps")

    # 17-20 P5903 code slides
    from common import P5903_CODE, add_code_slide
    add_code_slide(
        17, "04 · O(1) k 级祖先", "P5903 代码 (1/4)：dfs1() 倍增与长儿子", "p5903_code_1",
        P5903_CODE, "p5903.cpp", 8, 23, [10, 11, 13, 19, 21, 22],
        "dfs1 三项任务",
        [
            "算深度 dep[u] 与最大深度 mxDep[u]。",
            "预处理倍增表 fa[u][0..19]。",
            "选 mxDep[v] 最大的儿子作为长儿子 son[u]。",
        ],
        "与 HLD 的唯一区别",
        "把 HLD 里的 if (siz[v] > siz[u]) 换成 if (mxDep[v] > mxDep[u])，仅改动 1 个变量名！",
        "预处理倍增表耗时 O(n log n)，之后每次查询严格 O(1)！", "sky",
    )
    add_code_slide(
        18, "04 · O(1) k 级祖先", "P5903 代码 (2/4)：dfs2() 链头 up/down 表", "p5903_code_2",
        P5903_CODE, "p5903.cpp", 27, 40, [29, 31, 35, 40],
        "仅在链头 t == u 时建表",
        [
            "len = mxDep[u] - dep[u]（该长链边数）。",
            "up[u][i]：从链头 u 向上走 i 步的祖先。",
            "down[u][i]：从链头 u 向下沿长儿子走 i 步。",
        ],
        "空间核对",
        "所有长链的 len 之和不超过 n，因此全部 up[] + down[] 总元素数严格 <= 2n！",
        "O(n) 空间换取 O(1) 在线跳任意 k 级祖先，性价比拉满！", "violet",
    )
    add_code_slide(
        19, "04 · O(1) k 级祖先", "P5903 代码 (3/4)：query(x, k) 极简 10 行", "p5903_code_3",
        P5903_CODE, "p5903.cpp", 54, 66, [56, 58, 59, 61, 63, 65],
        "全题最惊艳的 10 行",
        [
            "特判 k == 0 直接返回 x。",
            "跳最高位 2^{lg[k]} 一步到位。",
            "再跳到链头，按剩余 k 正负查 up 或 down！",
        ],
        "负号方向核对",
        "若 k < 0，说明目标在链头之下、当前 x 之上的长链内部，直接查 down[x][-k]！",
        "因为 k < 0 必有 -k < dep[x] - dep[top[x]] <= len，绝不会数组越界！", "mint",
    )
    add_code_slide(
        20, "04 · O(1) k 级祖先", "P5903 代码 (4/4)：主函数与 lg[] 预处理", "p5903_code_4",
        P5903_CODE, "p5903.cpp", 81, 94, [82, 84, 85, 91],
        "预处理与验证",
        [
            "O(n) 预处理 lg[i] = lg[i >> 1] + 1。",
            "切勿在 query() 里调浮点 log2() 拖慢常数！",
            "样例 n=5, q=3 -> 输出 2, 2, 0。",
        ],
        "实测核对",
        "树 1-2-3, 2-4-5：3 的 1 级祖先=2；5 的 2 级祖先=2；4 的 3 级祖先=0（超出根）。",
        "已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 严格编译验证！", "amber",
    )

    # 21 Complexity comparison: Binary Lifting vs Long-Chain
    s = make_slide(21, "04 · O(1) k 级祖先", "百万级询问提速对比：倍增 vs 长链剖分")
    headers = ["算法", "预处理时间", "单次查询", "空间复杂度", "适用场景"]
    rows_t = [
        ["倍增祖先", "O(n log n)", "O(log n)", "O(n log n)", "n, q <= 2e5"],
        ["长链剖分", "O(n log n)", "O(1)!", "O(n log n)", "q >= 10^6 海量询问"],
    ]
    with s.group("s21-tbl", bounds=Rect(64, 174, 1152, 240)) as _gt:
        C.add_table_in(_gt, 64, 174, 1152, 240, headers, rows_t, [210, 220, 200, 220, 302],
                       header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "center", "center"],
                       col_code={1, 2, 3}, row_tones=["sky", "mint"])
    with s.group("s21-note", bounds=Rect(64, 444, 1152, 128)) as g:
        C.add_card_in(g, 64, 444, 1152, 128, tone="sky", radius=16)
        C.add_rich_text_in(g, 96, 470, 1088, "P5903 原题有多达 5,000,000 次询问（强制在线 XOR 解码）！", size=20.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 96, 514, 1088, "普通倍增 5e6 * 20 = 1e8 容易擦边超时，长链剖分 O(1) 查询跑得稳如泰山！", size=18.0, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s21-call", 64, 598, 1152, 54, "记牢：一旦遇到 q >= 10^6 的 k 级祖先查询，直接长链剖分起飞！", tone="mint", size=18.0)
    save_slide(s, 21, "kth_anc_compare")

    # 22 Transition to Pointer-Shift Long-Chain DP
    s = make_slide(22, "05 · 指针继承 DP", "第二黑科技：长链剖分优化“以深度为下标”的树形 DP")
    with s.group("s22-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "暴力 DP 的痛点（O(n^2)）", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, cy + 16, 504, "CF 1009F《Dominant Indices》：\n求每个点 u 的子树中，节点数最多的相对深度 d！\n\n朴素转移：\nf[u][d] = sum f[v][d - 1]\n一条长链每次都要把数组平移 1 格拷贝，O(n^2)！", size=17.5, color=C.TEXT, leading=1.55)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "长链剖分的魔法：O(1) 指针平移！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s22-f1", r"f[\mathrm{son}[u]] \;=\; f[u] + 1", 672, cy2 + 16, 516, 80, size=24.0, color=C.TONES["mint"]["text"])
        C.add_bullets_in(g, 672, cy2 + 114, 516, [
            "让长儿子直接共享父亲 f[u] 往后偏移 1 格的内存！",
            "长儿子计算完，父亲天然就已经继承了全部数值。",
            "其余短儿子各自暴力合并到 f[u] 上。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s22-call", 64, 598, 1152, 54, "为什么总复杂度是严格 O(n)？因为每个短儿子只在其链头被合并 1 次，而所有链长之和 = n！", tone="mint", size=18.0)
    save_slide(s, 22, "ptr_dp_intro")

    # 23 Memory pool pointer-shift diagram
    s = make_slide(23, "05 · 指针继承 DP", "内存池图解：为什么 f[son] = f[u] + 1 实现零拷贝？")
    with s.group("s23-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 174, 1080, "静态内存池 buf[] 中，给整条长链 1 -> 2 -> 3 -> 4 分配同一段连续空间：", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        # Memory pool array cells
        bx0, bw, gap = 148.0, 128.0, 10.0
        labels = ["buf[0]", "buf[1]", "buf[2]", "buf[3]", "buf[4]", "buf[5]", "buf[6]"]
        owners = ["f[1][0]", "f[1][1]=f[2][0]", "f[1][2]=f[3][0]", "f[1][3]=f[4][0]", "短链 v1", "短链 v2", "空闲..."]
        tones = ["sky", "mint", "mint", "mint", "violet", "violet", "slate"]
        for i in range(7):
            bx = bx0 + i * (bw + gap)
            tn = tones[i]
            g.rect(bx, 266, bw, 74, rx=10, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=1.8)
            C.add_rich_text_in(g, bx, 236, bw, labels[i], size=14.5, color=C.TEXT_MUTED, align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, bx, 294, bw, owners[i], size=13.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
        # Pointer labels below
        C.add_arrow_in(g, bx0 + 64, 392, bx0 + 64, 346, color=C.PRIMARY, width=2.4)
        C.add_chip_in(g, bx0 + 14, 396, 100, 30, "f[1]", tone="sky", size=15.0)
        C.add_arrow_in(g, bx0 + bw + gap + 64, 392, bx0 + bw + gap + 64, 346, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_chip_in(g, bx0 + bw + gap + 4, 396, 120, 30, "f[2]=f[1]+1", tone="mint", size=14.0)
        C.add_arrow_in(g, bx0 + 4 * (bw + gap) + 64, 392, bx0 + 4 * (bw + gap) + 64, 346, color=C.TONES["violet"]["strong"], width=2.4)
        C.add_chip_in(g, bx0 + 4 * (bw + gap) + 14, 396, 100, 30, "cur 指针", tone="violet", size=14.5)
        C.add_card_in(g, 112, 456, 1056, 86, tone="amber", radius=14)
        C.add_rich_text_in(g, 136, 486, 1008, "长儿子算完 f[2][j]，父亲眼里自动就成了 f[1][j+1] —— 0 次循环、0 次拷贝！", size=19.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s23-call", 64, 598, 1152, 54, "空间铁律：整个 buf 数组只需开 Maxn + 5（恰好所有长链长度总和 = n）！", tone="mint", size=18.0)
    save_slide(s, 23, "mem_pool_visual")

    # 24 Strict O(n) amortized proof
    s = make_slide(24, "05 · 指针继承 DP", "严格证明：为什么长链剖分 DP 总复杂度是 O(n)？")
    with s.group("s24-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "和 DSU on Tree 的本质对比", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "DSU on Tree（重链）：合并轻儿子整个子树 siz[v]，",
            "每个点被合并 O(log n) 次 -> 总计 O(n log n)。",
            "长链剖分（深度维）：合并短儿子仅扫 len[v] 个深度！",
            "每个点只在其所在长链的“链头”被合并恰好 1 次！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "少掉一个 log：O(n log n) -> O(n)", tone="sky", size=16.0)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "一行求和封神", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s24-f1", r"\sum_{v \text{ 是短链链头}} \mathrm{len}[v] \;\le\; \sum_{\text{所有长链 } C} |C| \;=\; n", 668, cy2 + 28, 524, 92, size=19.5, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 672, cy2 + 150, 516, "所有长链把整棵树的 n 个节点互不重叠地瓜分完毕，\n因此所有短链的长度总和严格 < n！", size=18.0, color=C.TEXT, align="center", leading=1.5)
    C.add_callout(s, "s24-call", 64, 598, 1152, 54, "前提条件：仅适用于「DP 状态下标只与子树深度有关」的树形 DP！", tone="amber", size=18.0)
    save_slide(s, 24, "lcd_on_proof")
