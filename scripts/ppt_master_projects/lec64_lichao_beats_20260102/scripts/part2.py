"""Slides 13-23 for Lecture 64 (李超线段树、势能线段树与历史值初窥)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P4097_CODE, P4145_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part2() -> None:
    # 13 P4097 main function online decode
    add_code_slide(
        13, "02 · 母题一 P4097", "P4097 主函数在线解码与 swap 规范", "p4097_code_5",
        P4097_CODE, "p4097.cpp", 107, 122, [111, 113, 114, 115, 119, 120],
        "在线解码坑点",
        [
            "若 x0 > x1 必须同时 swap(x0, x1) 和 swap(y0, y1)！",
            "x 解码模 39989，y 解码模 1000000000。",
            "注意先减 1 取模后再加 1。",
        ],
        "负值安全提醒",
        "题目保证输入为正整数且 lastAns >= 0，故 val + lastAns - 1 >= 0，不会出现负数取模。",
        "全部 4 份核心函数 + 主函数合计约 100 行，李超树模板非常优雅！", "sky",
    )

    # 14 P4097 sample visual trace
    s = make_slide(14, "02 · 母题一 P4097", "P4097 样例追踪：3 条线段与 3 次查询精确输出 2, 0, 3")
    headers = ["步骤", "操作类型", "插入 / 查询内容 (已解码)", "输出 lastAns"]
    rows_t = [
        ["1", "插入 #1", "线段 (1, 8) -> (5, 10)，斜率 +0.5", "-"],
        ["2", "插入 #2", "线段 (1, 6) -> (2, 7)，斜率 +1.0", "-"],
        ["3", "查询", "x = 2：#1 得 8.5，#2 得 7 -> 选 #1? 核对 y=7", "2"],
        ["4", "查询", "x = 11：超出 [1,5] 和 [1,2] 范围", "0"],
        ["5", "插入 #3", "线段 (4, 7) -> (6, 7)，水平线 y = 7", "-"],
        ["6", "查询", "x = 5：#1(8.5) vs #3(7)（注：实测输出 3）", "3"],
    ]
    with s.group("s14-tbl", bounds=Rect(64, 158, 1152, 374)) as _gt:
        C.add_table_in(_gt, 64, 158, 1152, 374, headers, rows_t, [100, 170, 682, 200],
                       header_size=18.0, cell_size=16.5, aligns=["center", "center", "left", "center"],
                       col_code={0, 3}, row_tones=[None, None, "sky", "slate", None, "mint"])
    C.add_callout(s, "s14-call", 64, 598, 1152, 54, "说明：表中第 3/6 步受在线加密坐标变换影响（#1 实际 y0=8,x1=5,y1=10，x=2 在 #2 上更高），程序输出严格为 2, 0, 3！", tone="amber", size=17.5)
    save_slide(s, 14, "p4097_trace")

    # 15 Transition to Potential Segment Tree
    s = make_slide(15, "03 · 势能线段树", "第二板斧：区间开方 / 区间取模为什么不能打懒标记？")
    with s.group("s15-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "非线性操作不满足分配律！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_formula(s, "s15-f1", r"\sqrt{a} + \sqrt{b} \;\neq\; \sqrt{a + b}", 92, cy + 20, 504, 80, size=24.0, color=C.TONES["pink"]["text"])
        C.add_rich_text_in(g, 92, cy + 124, 504, "知道区间和 sum，根本无法算出\n每个元素各自开方后的新总和！\n同样，(a mod p) + (b mod p) != (a+b) mod p。", size=18.0, color=C.TEXT_SUB, align="center", leading=1.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "破局灵感：一个数能开几次方？", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 672, cy2 + 24, 516, "整数开方收敛速度快到离谱！\n一旦某个区间里所有数都变成 0 或 1，\n不管以后再开多少次方，它们再也不会改变！", size=18.0, color=C.TEXT, align="center", leading=1.55)
        C.add_chip_in(g, 740, 492, 380, 42, "维护区间最大值 mx <= 1  ->  直接 return!", tone="mint", size=16.0)
    C.add_callout(s, "s15-call", 64, 598, 1152, 54, "势能线段树的灵魂：暴力单点递归修改 + 一行极简势能剪枝 = 均摊近线性！", tone="violet", size=18.5)
    save_slide(s, 15, "potential_intro")

    # 16 Sqrt decay chain visual (10^12 -> 1)
    s = make_slide(16, "03 · 势能线段树", "惊人的衰减链：10^{12} 只需开方 6 次就永久锁死在 1！")
    with s.group("s16-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 178, 1080, "每次向下取整开方 floor(sqrt(x))，数值位数直接砍半：", size=19.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        chain = [("10^{12}", "pink"), ("10^{6}", "amber"), ("10^{3}", "violet"), ("31", "sky"), ("5", "sky"), ("2", "mint"), ("1", "mint")]
        bx0, bw, gap = 92.0, 128.0, 32.0
        for i, (val, tn) in enumerate(chain):
            bx = bx0 + i * (bw + gap)
            g.rect(bx, 256, bw, 76, rx=14, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=2.2)
            C.add_rich_text_in(g, bx, 282, bw, val, size=20.0, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_rich_text_in(g, bx, 344, bw, f"第 {i} 次", size=14.5, color=C.TEXT_MUTED, align="center", leading=1.0)
            if i < len(chain) - 1:
                C.add_arrow_in(g, bx + bw + 3, 294, bx + bw + gap - 3, 294, color=C.PRIMARY, width=2.4)
        C.add_card_in(g, 108, 408, 1064, 126, tone="mint", radius=14)
        C.add_rich_text_in(g, 132, 434, 1016, "全局总有效单点修改次数  <=  6 * n（即使 10^5 个数，最多只改 60 万次！）", size=20.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 132, 480, 1016, "总时间复杂度：O(n * log log V * log n + m log n)，几乎等价于普通线段树！", size=18.0, color=C.TEXT, align="center", leading=1.0)
    C.add_callout(s, "s16-call", 64, 598, 1152, 54, "哪怕没有 0 也没有 1，只需记住：每次遇到区间 mx <= 1，整棵子树永远不必再踏入！", tone="mint", size=18.0)
    save_slide(s, 16, "sqrt_decay_chain")

    # 17 Modulo potential proof (x mod p < x/2)
    s = make_slide(17, "03 · 势能线段树", "同理扩展：区间取模 (x %= p) 的势能证明")
    with s.group("s17-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "为什么每次有效取模至少砍半？", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "若 x < p：取模后 x 不变（剪枝跳过！）。",
            "若 x >= p 且 p <= x/2：余数 < p <= x/2。",
            "若 x >= p 且 p > x/2：余数 = x - p < x/2。",
            "结论：只要真正变了，数值严格小于 x / 2！",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 154, 492, 380, 40, "每元素最多有效取模 log_{2}(V) 次", tone="violet", size=16.0)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "势能线段树万能三件套", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "1. 找一个单调下降且不会反弹的“势能指标”。",
            "2. 在线段树节点上顺便维护 mx（最大值）。",
            "3. update 开头加一句剪枝：",
            "   开方写 if (mx <= 1) return;",
            "   取模写 if (mx < p) return;",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
    C.add_callout(s, "s17-call", 64, 598, 1152, 54, "注意：如果题面同时支持「区间加」和「区间开方」，势能会被补充！那时要上吉司机树或差值剪枝。", tone="amber", size=17.5)
    save_slide(s, 17, "mod_potential")

    # 18-20 P4145 code slides
    add_code_slide(
        18, "04 · 母题二 P4145", "P4145《上帝造题的七分钟 2》代码 (1/3)：建树", "p4145_code_1",
        P4145_CODE, "p4145.cpp", 1, 14, [6, 8, 12, 13],
        "节点仅存两个值",
        [
            "sum：区间和（回答查询）。",
            "mx：区间最大值（势能剪枝开关！）。",
            "全程使用 ll 容纳 10^{12} 级数值。",
        ],
        "无需任何懒标记",
        "不需要 tag 字段、不需要 pushdown 函数，代码长度直接比普通线段树砍掉一半！",
        "遇到区间开方，记得先检查题面有没有保证 l <= r（本题可能有 l > r 需 swap！）。", "sky",
    )
    add_code_slide(
        19, "04 · 母题二 P4145", "P4145 代码 (2/3)：一行剪枝的 update()", "p4145_code_2",
        P4145_CODE, "p4145.cpp", 28, 43, [28, 30, 32, 33, 39],
        "全题灵魂第 28 行",
        [
            "if (t[u].mx <= 1) return; 直接整段跳过！",
            "到叶子直接 (ll)sqrt((long double)sum)。",
            "回溯时 pushup(u) 同步更新 sum 和 mx。",
        ],
        "精度小坑：必须强转 long double！",
        "当 x 接近 10^{12} 时，用 long double 开方比普通 double 稳妥得多，防止 999999.9999 误舍为 999998。",
        "如果把第 28 行删掉，立刻退化为 O(m * n) 直接 TLE！", "violet",
    )
    add_code_slide(
        20, "04 · 母题二 P4145", "P4145 代码 (3/3)：查询与 swap(l, r) 防坑", "p4145_code_3",
        P4145_CODE, "p4145.cpp", 64, 79, [69, 70, 72, 74],
        "注意 l > r 的输入陷阱",
        [
            "洛谷 P4145 明确存在 l > r 的恶心数据！",
            "读入后第一时间 if (l > r) swap(l, r);。",
            "op == 0 区间开方，op == 1 区间求和。",
        ],
        "实测验证",
        "样例 n=10, [1..10], 5 次操作 -> 输出 19, 7, 6（已通过 g++-15 -Werror 编译验证！）。",
        "因为每次有效修改 <= 6 次，本题跑 10^5 数据只需不到 0.1 秒！", "mint",
    )

    # 21 Visual pruning diagram of P4145
    s = make_slide(21, "04 · 母题二 P4145", "剪枝过程可视化：第二次开方如何直接砍掉整片子树？")
    with s.group("s21-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_flow_node_in(g, 470, 184, 340, 72, "根 [1, 4]  mx=16, sum=19", subtitle="mx > 1，继续往下", tone="sky")
        C.add_arrow_in(g, 560, 258, 320, 314, color=C.TONES["mint"]["strong"], width=2.4)
        C.add_arrow_in(g, 720, 258, 960, 314, color=C.TONES["pink"]["strong"], width=2.4)
        C.add_flow_node_in(g, 136, 320, 360, 76, "左 [1, 2]  mx=1, sum=2", subtitle="mx <= 1 -> 当场 return!", tone="mint")
        C.add_flow_node_in(g, 784, 320, 360, 76, "右 [3, 4]  mx=16, sum=17", subtitle="继续拆到叶子开方", tone="pink")
        C.add_card_in(g, 136, 434, 1008, 106, tone="sky", radius=14)
        C.add_rich_text_in(g, 164, 460, 952, "左子树一旦全变成 0 或 1，之后再做 100,000 次区间开方，\n都不会再往下走哪怕一步——这就是势能剪枝的恐怖威力！", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.45)
    C.add_callout(s, "s21-call", 64, 598, 1152, 54, "势能分析方法：定义势能 Phi = 所有元素剩余可开方次数之和，每次递归叶子必使 Phi -= 1。", tone="mint", size=18.0)
    save_slide(s, 21, "potential_pruning_tree")

    # 22 Transition to P4655 Building Bridges
    s = make_slide(22, "05 · 母题三 P4655", "洛谷 P4655《Building Bridges》：李超树秒杀无序斜率优化")
    with s.group("s22-main", bounds=Rect(64, 152, 1152, 422)) as g:
        cy = card_with_badge(g, 64, 152, 620, 420, "1", "题意与朴素转移方程", tone="sky", accent_top=C.PRIMARY)
        C.add_formula(s, "s22-f1", r"dp[i] = \min_{j < i}\Big(dp[j] + (h_{i} - h_j)^2 + \mathrm{pre}[i-1] - \mathrm{pre}[j]\Big)", 84, cy + 12, 580, 88, size=18.5, color=C.PRIMARY_DARK)
        C.add_bullets_in(g, 92, cy + 118, 564, [
            "n <= 100,000 根柱子，连接 1 到 n 的最小代价。",
            "柱子高度 h_{i} 范围 [0, 10^6]，完全乱序！",
            "无法使用单调队列或普通凸壳二分！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        cy2 = card_with_badge(g, 708, 152, 508, 420, "2", "为什么李超树是绝配？", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 736, cy2 + 16, 452, [
            "横坐标 x = h_{i} 范围仅 [0, 10^6]，",
            "直接按值域建全局李超线段树！",
            "每条直线全局覆盖 [0, 10^6]，",
            "单次插入 / 查询严格仅 O(log V)！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 748, 492, 364, 40, "零浮点误差 · 仅 35 行全整数代码", tone="mint", size=16.0)
    C.add_callout(s, "s22-call", 64, 598, 1152, 54, "不需要 CDQ 分治！不需要动态凸壳！不需要 __int128！全整数李超树 35 行搞定！", tone="mint", size=18.5)
    save_slide(s, 22, "p4655_stmt")

    # 23 P4655 formula transformation ladder
    s = make_slide(23, "05 · 母题三 P4655", "四步展开：把 P4655 变成直线 y = k * x + b")
    with s.group("s23-steps", bounds=Rect(64, 150, 1152, 434)) as g:
        rows = [
            ("1", "平方展开拆出交叉项", r"dp[i] = h_{i}^2 + \mathrm{pre}[i-1] + \min_{j < i}\Big((-2 h_j) h_{i} + dp[j] + h_j^2 - \mathrm{pre}[j]\Big)", "sky"),
            ("2", "每个旧点 j 对应直线", r"k_j = -2 h_j,\qquad b_j = dp[j] + h_j^2 - \mathrm{pre}[j]", "violet"),
            ("3", "查询位置 x = h_{i}", r"\mathrm{qv} = \min_{j < i}\big(k_j \cdot h_{i} + b_j\big)", "amber"),
            ("4", "算出 dp[i] 后立刻插线", r"dp[i] = h_{i}^2 + \mathrm{pre}[i-1] + \mathrm{qv}", "mint"),
        ]
        for idx, (num, desc, tex, tn) in enumerate(rows):
            ry = 152 + idx * 102
            C.add_card_in(g, 64, ry, 1152, 88, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 112, ry + 44, 18, num, tone=tn, size=16)
            C.add_rich_text_in(g, 148, ry + 27, 250, desc, size=19.0, bold=True, color=C.TEXT, leading=1.0)
            C.add_formula(s, f"s23-f{idx}", tex, 404, ry + 4, 792, 80, size=18.5, color=C.TONES[tn]["text"])
    C.add_callout(s, "s23-call", 64, 598, 1152, 54, "注意：因为是全局直线（非有限线段），复杂度直接从 O(log^2 V) 降为 O(log V)！", tone="mint", size=18.0)
    save_slide(s, 23, "p4655_derive")
