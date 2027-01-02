"""Slides 26-37 for Lecture 62 (DP优化I：单调队列、斜率优化与四边形不等式)."""

from __future__ import annotations

import cinnamo_svg as C
from common import DIVDC_CODE, P1880_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part3() -> None:
    # 26 Nested vs Crossing interval diagram
    s = make_slide(26, "05 · 四边形不等式", "几何图解：包含 [a,d]+[b,c] vs 交叉 [a,c]+[b,d]")
    with s.group("s26-vis", bounds=Rect(64, 152, 1152, 424)) as g:
        cy1 = card_with_badge(g, 64, 152, 560, 420, "1", "包含（外大内小）：w(a,d) + w(b,c)", tone="pink", accent_top=C.TONES["pink"]["strong"])
        # Number line
        g.line(108, 360, 580, 360, stroke=C.TEXT_MUTED, stroke_width=1.8)
        pts = [(136, "a"), (272, "b"), (416, "c"), (552, "d")]
        for px, lbl in pts:
            g.circle(px, 360, 6, fill=C.TEXT, stroke="none")
            C.add_rich_text_in(g, px - 12, 374, 24, lbl, size=16.5, bold=True, color=C.TEXT, align="center", latin_font=C.F_CODE, leading=1.0)
        # Outer [a,d]
        g.rect(136, 260, 416, 28, rx=8, fill=C.TONES["pink"]["fill"], stroke=C.TONES["pink"]["strong"], stroke_width=2.0)
        C.add_rich_text_in(g, 136, 266, 416, "[a, d]  (最大区间)", size=14.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        # Inner [b,c]
        g.rect(272, 306, 144, 28, rx=8, fill=C.TONES["amber"]["fill"], stroke=C.TONES["amber"]["strong"], stroke_width=2.0)
        C.add_rich_text_in(g, 272, 312, 144, "[b, c]", size=14.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 434, 504, "例：平方代价 (sum)^2：\n大区间的平方非常巨大，\n使得 (a..d)^2 + (b..c)^2 远大于交叉和！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.5)

        cy2 = card_with_badge(g, 644, 152, 572, 420, "2", "交叉（半重叠）：w(a,c) + w(b,d)", tone="mint", accent_top=C.TONES["mint"]["strong"])
        g.line(688, 360, 1172, 360, stroke=C.TEXT_MUTED, stroke_width=1.8)
        pts2 = [(716, "a"), (856, "b"), (1000, "c"), (1144, "d")]
        for px, lbl in pts2:
            g.circle(px, 360, 6, fill=C.TEXT, stroke="none")
            C.add_rich_text_in(g, px - 12, 374, 24, lbl, size=16.5, bold=True, color=C.TEXT, align="center", latin_font=C.F_CODE, leading=1.0)
        # [a,c]
        g.rect(716, 260, 284, 28, rx=8, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["strong"], stroke_width=2.0)
        C.add_rich_text_in(g, 716, 266, 284, "[a, c]", size=14.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        # [b,d]
        g.rect(856, 306, 288, 28, rx=8, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["strong"], stroke_width=2.0)
        C.add_rich_text_in(g, 856, 312, 288, "[b, d]", size=14.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 672, 434, 516, "两段区间长度更均衡，\n平方之和严格 <= 包含之和！\n验证：(1+2+3)^2+2^2=40 >= (1+2)^2+(2+3)^2=34。", size=17.0, color=C.TEXT_SUB, align="center", leading=1.5)
    C.add_callout(s, "s26-call", 64, 598, 1152, 54, "考场最强玄学技巧：写不出证明？写个 10 行 Python/C++ 脚本打表验证 opt[l][r] 是否单调！", tone="amber", size=18.0)
    save_slide(s, 26, "quad_visual")

    # 27 opt[l][r] upper-triangle monotonicity matrix
    s = make_slide(27, "05 · 四边形不等式", "opt[l][r] 夹逼矩阵：为什么 O(n^3) 瞬间塌缩成 O(n^2)？")
    with s.group("s27-vis", bounds=Rect(64, 150, 1152, 430)) as g:
        cy1 = card_with_badge(g, 64, 150, 560, 428, "1", "夹逼搜索范围：向左和向下看两个邻居", tone="sky", accent_top=C.PRIMARY)
        # 5x5 upper triangle grid illustration
        gx0, gy0, cs, gap = 176.0, cy1 + 14, 54.0, 7.0
        for r in range(5):
            for c in range(5):
                if c < r:
                    continue
                bx = gx0 + c * (cs + gap)
                by = gy0 + r * (cs + gap)
                if (r, c) == (1, 3):
                    tn, lbl = "mint", "opt"
                elif (r, c) == (1, 2):
                    tn, lbl = "violet", "L"
                elif (r, c) == (2, 3):
                    tn, lbl = "amber", "R"
                elif r == c:
                    tn, lbl = "slate", str(r + 1)
                else:
                    tn, lbl = "white", ""
                g.rect(bx, by, cs, cs, rx=8, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=(2.4 if (r, c) == (1, 3) else 1.4))
                if lbl:
                    C.add_rich_text_in(g, bx, by + 20, cs, lbl, size=17.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        
        

        cy2 = card_with_badge(g, 644, 150, 572, 428, "2", "复杂度望远镜求和证明", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_formula(s, "s27-f1", r"\mathrm{opt}[l][r-1] \;\le\; \mathrm{opt}[l][r] \;\le\; \mathrm{opt}[l+1][r]", 668, cy2 + 12, 524, 76, size=20.0, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 672, cy2 + 104, 516, "把同一条对角线（相同长度 len）的搜索区间全加起来：", size=17.5, color=C.TEXT_SUB, leading=1.4)
        C.add_formula(s, "s27-f2", r"\sum_{l} \big(\mathrm{opt}[l+1][r] - \mathrm{opt}[l][r-1] + 1\big) \;\le\; 2n", 664, cy2 + 160, 532, 80, size=18.5, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 672, cy2 + 262, 516, "相邻格子的区间端点首尾相消，\n每条对角线总工作量仅为 O(n)！\n共有 n 条对角线 -> 总复杂度 O(n^2)！", size=18.0, color=C.TEXT, align="center", leading=1.45)
    C.add_callout(s, "s27-call", 64, 598, 1152, 54, "记法：枚举 k 时只从 opt[l][r-1] 到 opt[l+1][r]，记得初始化对角线 opt[i][i] = i！", tone="mint", size=18.0)
    save_slide(s, 27, "quad_matrix")

    # 28 Sufficient condition for w(l, r)
    s = make_slide(28, "05 · 四边形不等式", "判定技巧：满足“区间单调 + 四边形不等式”即可放心优化")
    with s.group("s28-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "两大经典成立家族", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 92, cy + 12, 504, [
            "石子合并：w(l, r) = sum a[l..r]，\n满足交叉等于包含（等号成立！）。",
            "分段平方：w(l, r) = (pre[r] - pre[l-1])^2。",
            "凸函数复合：任意凸函数 f(sum a[l..r])。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        C.add_chip_in(g, 148, 496, 392, 40, "验证小数据 opt 单调最靠谱", tone="mint", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "高能预警：求 max 的石子合并不能用！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 12, 516, [
            "求 max 时不等号方向反转，\n四边形不等式不再导出区间夹逼！",
            "但求 max 的石子合并有更强的结论：",
            "最优断点一定在左端点 l 或右端点 r - 1！",
            "（dpMax[l][r] = max(dpMax[l][r-1], dpMax[l+1][r]) + sum）",
        ], size=17.5, bullet_color=C.TONES["pink"]["strong"], space_after=12)
        C.add_chip_in(g, 740, 496, 380, 40, "min 用四边形 · max 看两端", tone="pink", size=16.5)
    C.add_callout(s, "s28-call", 64, 598, 1152, 54, "千万不要把四边形不等式无脑套在 dpMax 上——先确认方向和性质！", tone="pink", size=18.5)
    save_slide(s, 28, "quad_condition")

    # 29-31 P1880 quad code slides
    add_code_slide(
        29, "06 · 母题三 P1880", "P1880 四边形不等式 (1/3)：破环成链与初始化", "p1880_code_1",
        P1880_CODE, "p1880_quad.cpp", 1, 14, [5, 6, 7, 13],
        "双倍长度与配列",
        [
            "数组开 2 * n（Maxn = 200）。",
            "opt[l][r] 存区间 [l, r] 的最优切点 k。",
            "a[i + n] = a[i] 破环成链。",
        ],
        "与第 26 讲的对比",
        "区间 DP 骨架完全相同，只需额外多开一个 opt[][] 记录每次最优分割位置。",
        "数组空间 O(n^2)，时间复杂度从 O(n^3) 降到 O(n^2)！", "sky",
    )
    add_code_slide(
        30, "06 · 母题三 P1880", "P1880 四边形不等式 (2/3)：对角线与夹逼循环", "p1880_code_2",
        P1880_CODE, "p1880_quad.cpp", 17, 32, [21, 24, 29, 30, 31],
        "最关键 3 行",
        [
            "第 21 行：opt[i][i] = i 是递推起点。",
            "第 29-30 行：st = opt[l][r-1], ed = opt[l+1][r]。",
            "因为 len 从 2 递增，这两个邻居一定已算完！",
        ],
        "k 的越界保护",
        "循环条件写 k <= ed && k < r，防止 k 等于 r 导致右子区间 [k+1, r] 越界成空。",
        "这里因为 len 从小到大推进，依赖顺序天然满足拓扑序！", "violet",
    )
    add_code_slide(
        31, "06 · 母题三 P1880", "P1880 四边形不等式 (3/3)：更新 opt 与取答案", "p1880_code_3",
        P1880_CODE, "p1880_quad.cpp", 34, 49, [35, 36, 39, 46, 47],
        "更新与验证",
        [
            "发现更小 val 时同步更新 dpMin 和 opt。",
            "枚举起点 i = 1..n 取长度为 n 的最小环。",
            "样例 n=4, a=[4,5,9,4] -> 输出 43！",
        ],
        "复杂度对比",
        "n = 200 时普通区间 DP 约 4e6 次转移；四边形不等式优化后仅约 4e4 次转移，提速百倍！",
        "同样适用于最优二叉搜索树（Knuth Optimization）等区间合并 DP！", "mint",
    )

    # 32 Divide-and-Conquer DP (decision monotonicity) intro
    s = make_slide(32, "07 · 分治决策单调性", "分层 DP 神器：solve(l, r, optL, optR) 分治优化")
    with s.group("s32-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 608, 420, "1", "适用场景：把序列分成 m 段最小代价", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s32-f1", r"g[i] = \min_{k < i} \big(\, f[k] + \mathrm{cost}(k+1, i) \,\big)", 88, cy + 12, 560, 84, size=21.5, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 114, 552, [
            "f[] 是上一层完整 DP 数组（与 g[] 分离）。",
            "满足决策单调性：i1 < i2  =>  opt(i1) <= opt(i2)。",
            "每层朴素 O(n^2)，m 层总计 O(m * n^2)。",
            "分治优化后每层 O(n log n)，总计 O(m * n log n)！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
        cy2 = card_with_badge(g, 696, 152, 520, 420, "2", "分治递归核心三行", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 728, cy2 + 12, 456, 82, "1. 求中点 mid 最优决策 pos", subtitle="只在 [optL, min(mid-1, optR)] 扫", tone="sky")
        C.add_arrow_in(g, 956, cy2 + 96, 956, cy2 + 126, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 728, cy2 + 130, 456, 82, "2. 递归左半区间", subtitle="solve(l, mid - 1, optL, pos)", tone="violet")
        C.add_arrow_in(g, 956, cy2 + 214, 956, cy2 + 244, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 728, cy2 + 248, 456, 82, "3. 递归右半区间", subtitle="solve(mid + 1, r, pos, optR)", tone="mint")
    C.add_callout(s, "s32-call", 64, 598, 1152, 54, "为什么快？每一层递归树所有节点扫描的 [optL, optR] 总长度不超过 2n，共 log n 层！", tone="mint", size=18.0)
    save_slide(s, 32, "dc_dp_intro")

    # 33 D&C recursion split tree diagram
    s = make_slide(33, "07 · 分治决策单调性", "分治递归树图解：中点 pos 一刀劈开所有后续决策")
    with s.group("s33-vis", bounds=Rect(64, 150, 1152, 430)) as g:
        C.add_card_in(g, 64, 150, 1152, 430, tone="white", radius=16)
        # Level 0 root
        C.add_flow_node_in(g, 430, 184, 420, 82, "solve(1, 8,  optL=1, optR=7)", subtitle="算出 mid = 4 的最优决策 pos = 3", tone="sky")
        # Arrows to Level 1
        C.add_arrow_in(g, 540, 268, 300, 326, color=C.TONES["violet"]["strong"], width=2.6)
        C.add_arrow_in(g, 740, 268, 980, 326, color=C.TONES["mint"]["strong"], width=2.6)
        C.add_chip_in(g, 200, 268, 132, 26, "右界锁死 pos=3", tone="violet", size=13.5)
        C.add_chip_in(g, 948, 268, 132, 26, "左界锁死 pos=3", tone="mint", size=13.5)
        # Level 1 nodes
        C.add_flow_node_in(g, 112, 332, 386, 82, "solve(1, 3,  1, 3)", subtitle="k 仅在 [1, 3] 内枚举 (共 3 次)", tone="violet")
        C.add_flow_node_in(g, 782, 332, 386, 82, "solve(5, 8,  3, 7)", subtitle="k 仅在 [3, 7] 内枚举 (共 5 次)", tone="mint")
        # Complexity bar
        C.add_card_in(g, 112, 448, 1056, 98, tone="amber", radius=14)
        C.add_rich_text_in(g, 136, 468, 1008, "同一深度所有节点的候选 k 区间相加 = [1, 3] + [3, 7] = n + 1（重叠边界仅 1 个！）", size=18.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 136, 506, 1008, "递归深度严格 ceil(log_{2} n) 层，因此单层总工作量严格 O(n log n)！", size=17.5, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s33-call", 64, 598, 1152, 54, "代码仅 20 行，无需任何队列/栈/凸壳，是考场遇到分段 DP 的性价比之王！", tone="sky", size=18.5)
    save_slide(s, 33, "dc_dp_tree")

    # 34-36 D&C DP code slides
    add_code_slide(
        34, "07 · 分治决策单调性", "分治决策单调性代码 (1/3)：代价函数与边界", "dc_code_1",
        DIVDC_CODE, "div_dc_dp.cpp", 1, 16, [5, 6, 7, 10, 12, 14],
        "模板结构",
        [
            "f[] 上一层，g[] 当前层，避免同层覆盖。",
            "cost(l, r) 返回区间 [l, r] 的平方和代价。",
            "l > r 是分治递归出口。",
        ],
        "如何更换其他题目代价？",
        "只要 cost(l, r) 支持 O(1) 查询（或用类似莫队的双指针滑窗维护区间信息），就能直接套入！",
        "即使 cost(l, r) 不能 O(1) 算，用双指针移动维护在分治树上总移动量也只有 O(n log n)！", "sky",
    )
    add_code_slide(
        35, "07 · 分治决策单调性", "分治决策单调性代码 (2/3)：核心 solve() 递归", "dc_code_2",
        DIVDC_CODE, "div_dc_dp.cpp", 17, 32, [19, 20, 22, 29, 30, 31],
        "细节核对",
        [
            "lim = min(mid - 1, optR) 确保每段非空。",
            "算出最优 pos 后立刻记录 g[mid] = best。",
            "左递归传 [optL, pos]，右递归传 [pos, optR]。",
        ],
        "能处理非空约束吗？",
        "能！第 layer 层从 layer 开始，决策点至少为 layer - 1，保证前 layer - 1 段每段至少 1 个元素。",
        "记住：两边都可以取到 pos（闭区间），不要误写成 pos - 1 或 pos + 1！", "violet",
    )
    add_code_slide(
        36, "07 · 分治决策单调性", "分治决策单调性代码 (3/3)：逐层推进主函数", "dc_code_3",
        DIVDC_CODE, "div_dc_dp.cpp", 40, 55, [44, 46, 48, 50, 51, 53],
        "实测验证",
        [
            "第 1 层初始化 f[i] = cost(1, i)。",
            "逐层调用 solve 并拷贝 g[i] 回 f[i]。",
            "样例 n=5, m=2, [1,2,3,4,5] -> 117。",
        ],
        "手工核对答案 117",
        "分成 [1,2,3] (和 6, 平方 36) 与 [4,5] (和 9, 平方 81)，36 + 81 = 117，为全局最优！",
        "总复杂度 O(m * n log n)，对于 n <= 5000, m <= 500 轻松 AC。", "mint",
    )

    # 37 When D&C DP vs CHT vs Quad
    s = make_slide(37, "07 · 分治决策单调性", "三者横向比较：什么时候用分治 DP，什么时候用 CHT？")
    headers = ["优化方法", "依赖关系", "适用 DP 形式", "代码难度 / 稳定性"]
    rows_t = [
        ["单调队列", "同层 / 滚动", "定长滑窗 + 可分离", "极低 / 稳"],
        ["斜率优化 CHT", "同层可在线", "线性交叉项 a_{i} * b_{j}", "中 / 注意精度"],
        ["四边形不等式", "区间 DP 二维", "合并区间 dp[l][r]", "极低 / 需证单调"],
        ["分治决策单调性", "必须分层离线", "g[i] 仅依赖上一层 f[k]", "极低 / 极稳"],
    ]
    with s.group("s37-tbl", bounds=Rect(64, 162, 1152, 342)) as _gt:
        C.add_table_in(_gt, 64, 162, 1152, 342, headers, rows_t, [230, 220, 390, 312],
                       header_size=18.5, cell_size=17.5, aligns=["center", "center", "left", "center"],
                       row_tones=["sky", "violet", "mint", "amber"])
    C.add_callout(s, "s37-call", 64, 598, 1152, 54, "黄金法则：分层 DP 且怀疑决策单调时，优先写分治 DP——比斜率优化少 90% 的边界 Bug！", tone="mint", size=18.0)
    save_slide(s, 37, "compare_methods")
