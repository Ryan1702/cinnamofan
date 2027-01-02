"""Part 1 (slides 01-16): XOR linear basis, bit-grid trace, RREF & P3812."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part1() -> None:
    # 01 Cover
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 60 讲",
        title_lines=["线性基 (XOR Basis)", "与高斯消元"],
        subtitle_en="XOR Linear Basis & Gaussian-Jordan Elimination",
        intro="线性代数双王：把 10^{5} 个数压缩成 60 个异或基向量，并用 bitset 64 倍加速解异或方程组！",
        tags=[("异或线性基", "sky"), ("图上最大 XOR", "mint"), ("高斯消元 bitset", "violet")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "上三角异或基（{13, 11, 6} 插入结果）", size=19.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        # Bit grid 3 rows x 4 cols
        rows_b = [
            ("p[3] = 13", ["1", "1", "0", "1"], "sky"),
            ("p[2] =  6", ["0", "1", "1", "0"], "mint"),
            ("p[1] =  0", ["0", "0", "0", "0"], "slate"),
        ]
        for ri, (lbl, bits, tn) in enumerate(rows_b):
            yy = 202 + ri * 72
            C.add_rich_text_in(g, 768, yy + 14, 126, lbl, size=16.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            for ci, b in enumerate(bits):
                bx = 908 + ci * 68
                piv = (ri == 0 and ci == 0) or (ri == 1 and ci == 1)
                g.rect(bx, yy, 54, 48, fill="#FFFBEB" if piv else C.TONES[tn]["fill"], stroke=C.TONES["amber"]["strong"] if piv else C.TONES[tn]["strong"], stroke_width=2.2 if piv else 1.4, rx=8)
                C.add_rich_text_in(g, bx, yy + 13, 54, b, size=19.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_card_in(g, 766, 434, 420, 134, tone="amber", radius=14)
        C.add_rich_text_in(g, 788, 452, 376, "惊人事实：6 = 13 ^ 11 被消成了 0！", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 788, 488, 376, "说明 {13, 11, 6} 线性相关！zero 标记置 true，\n只需 2 个基向量就能拼出全部 4 种异或和：\n{0, 6, 11, 13}，最大异或和 = 13！", size=15.0, color=C.TEXT, align="center", leading=1.42)
    M.save_slide(s, 1, "cover")

    # 02 Learning map
    s = M.make_slide(2, "01 · 学习地图", "线性代数竞赛兵器谱：四大模块全景")
    cards = [
        ("1", "异或线性基核心", "sky", ["GF(2) 向量空间直觉", "insert() 逐步位矩阵图解", "贪心求最大异或和", "最简行阶梯形 RREF 求第 k 小"]),
        ("2", "图上最大 XOR 路径", "mint", ["任意路径 = 基础路径 XOR 简单环", "往返走同一条边 w ^ w = 0 抵消", "DFS 树回边提取全部基环", "洛谷 P4151 完整 AC 代码"]),
        ("3", "实数高斯-约旦消元", "violet", ["3 × 3 增广矩阵消元全流程", "列主元选最大减少精度误差", "唯一解 / 无解 / 无穷解三态", "洛谷 P3389 完整 AC 代码"]),
        ("4", "GF(2) 与 bitset 加速", "amber", ["异或方程组消元只需 XOR 整行", "bitset 一次打包 64 位提速 64 倍", "洛谷 P2447 外星千足虫模板", "考场 4 大高频避坑清单"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s.group(f"s2-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=8)
    C.add_callout(s, "s2-call", 64, 600, 1152, 54, "异或本质 = 模 2 意义下的向量加法！学会线性基，就等于提前学会 GF(2) 高斯消元！", tone="sky", size=18.5)
    M.save_slide(s, 2, "learning_map")

    # 03 GF(2) intuition
    s = M.make_slide(3, "01 · 核心直觉", "什么是异或线性基？最多 60 个数代表整个异或宇宙")
    with s.group("s3-l", bounds=Rect(64, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 64, 160, 562, 412, "1", "三大核心性质（与原集合等价）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, by + 16, 506, [
            "能张成完全相同的异或和集合",
            "线性无关：没有任何非空子集异或和为 0",
            "每个基向量 p[i] 的最高二进制位恰好是第 i 位",
            "基向量总数严格 <= 60（long long 最多 60 位）！",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 134, 496, 380, 36, "极小空间却等价于整个异或宇宙", tone="sky", size=15.5)
    with s.group("s3-r", bounds=Rect(654, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 654, 160, 562, 412, "2", "为什么插入 10^{5} 个数也不慢？", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 682, by + 16, 506, [
            "每次 insert(x) 从高位 i = 60 往低位 0 扫",
            "若第 i 位是 1 且 p[i] 空：直接入住 p[i] = x",
            "若第 i 位是 1 且 p[i] 满：x ^= p[i] 消掉最高位！",
            "如果 x 最终变 0：说明可被已有基表出，置 zero=true",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 724, 496, 380, 36, "单次插入最多 61 次位运算", tone="mint", size=15.5)
    C.add_callout(s, "s3-call", 64, 600, 1152, 54, "时间复杂度极其暴爽：插入一个数最多 60 次异或，O(n log V) 轻松秒杀！", tone="mint", size=18.5)
    M.save_slide(s, 3, "xor_basis_props")

    # 04 Step-by-step insert trace for {13, 11, 6}
    s = M.make_slide(4, "01 · 逐步手推", "insert() 跟踪：把 {13, 11, 6} 依次插进线性基")
    headers = ["插入 x", "二进制", "最高位检查", "消元过程", "最终结果"]
    rows = [
        ["13", "1101", "i = 3: p[3] 为空", "直接存入", "p[3] = 13 (1101)"],
        ["11", "1011", "i = 3: p[3] 已占", "x = 11 ^ 13 = 6 (0110)", "i = 2 空 → p[2] = 6"],
        ["6", "0110", "i = 2: p[2] 已占", "x = 6 ^ 6 = 0 (归零!)", "线性相关 → zero = true"],
    ]
    with s.group("s4-tbl", bounds=Rect(64, 166, 1152, 290)) as g:
        C.add_table_in(g, 64, 166, 1152, 276, headers, rows, [130, 140, 260, 322, 300], header_size=18.5, cell_size=17.5, row_tones=["sky", "mint", "amber"])
    with s.group("s4-bot", bounds=Rect(64, 478, 1152, 102)) as g:
        C.add_card_in(g, 64, 478, 1152, 100, tone="violet", radius=14)
        C.add_rich_text_in(g, 92, 498, 1096, "核对：原集合 {13, 11, 6} 的非空子集异或和共 7 个：{13, 11, 6, 6, 11, 13, 0} → 去重后恰为 {0, 6, 11, 13}！", size=17.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 534, 1096, "线性基 {p[3]=13, p[2]=6} 加上 zero=true 同样精确生成 {0, 6, 11, 13}（13 ^ 6 = 11）！", size=17.0, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s4-call", 64, 600, 1152, 54, "本质就是把原数列当成 0/1 矩阵做高斯消元，化成了漂亮的阶梯形！", tone="sky", size=18.5)
    M.save_slide(s, 4, "insert_trace")

    # 05 Greedy max XOR
    s = M.make_slide(5, "01 · 最大异或和", "为什么从高位往低位贪心一定能拿到最大 XOR？")
    with s.group("s5-c", bounds=Rect(64, 166, 1152, 404)) as g:
        C.add_card_in(g, 64, 166, 1152, 400, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 194, 1096, "贪心代码：for (int i = 60; i >= 0; i--)  if ((ret ^ p[i]) > ret)  ret ^= p[i];", size=18.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_card_in(g, 92, 248, 520, 270, tone="sky", radius=14)
        C.add_rich_text_in(g, 116, 272, 472, "二进制权重铁律", size=19.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 116, 316, 472, "第 i 位一个 1 的价值 = 2^{i}\n\n后面所有低位 (i-1 .. 0) 全是 1 加起来也只有：\n2^{i} - 1 < 2^{i}！", size=17.5, color=C.TEXT, align="center", leading=1.55)
        C.add_card_in(g, 668, 248, 520, 270, tone="mint", radius=14)
        C.add_rich_text_in(g, 692, 272, 472, "并且 p[i] 绝不会影响更高的位！", size=19.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 692, 316, 472, "因为 p[i] 的最高位就是第 i 位，\n它更高的位 (60 .. i+1) 全都是 0！\n\n所以选不选 p[i] 只会改变第 i 位和更低位！", size=17.5, color=C.TEXT, align="center", leading=1.55)
    C.add_callout(s, "s5-call", 64, 600, 1152, 54, "只要异或 p[i] 能让 ret 变大，就果断异或上 —— 数学上 100% 全局最优！", tone="mint", size=18.5)
    M.save_slide(s, 5, "greedy_max_xor")

    # 06 RREF & kth smallest
    s = M.make_slide(6, "01 · 第 k 小异或", "最简行阶梯形 RREF：求第 k 小异或和必做一步！")
    C.add_formula(s, "s6-f1", r"\mathrm{total\ distinct\ XORs} = \begin{cases} 2^{|\mathrm{base}|}, & \mathrm{zero} = \mathrm{true} \\ 2^{|\mathrm{base}|} - 1, & \mathrm{zero} = \mathrm{false} \end{cases}", 64, 158, 1152, 108, size=22.0, color=C.TEXT)
    with s.group("s6-c", bounds=Rect(64, 288, 1152, 286)) as g:
        C.add_card_in(g, 64, 288, 562, 284, tone="white", radius=16, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 312, 506, "为什么要消成最简行阶梯形？", size=19.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 352, 506, "普通线性基：p[3]=1101, p[2]=0110\n第 2 位在 p[3] 里还是 1，选 p[3] 会把第 2 位翻掉！\n\n消元后：p[3] ^= p[2] → p[3]=1011, p[2]=0110\n每个主元位在别的基向量里全都是 0！", size=16.5, color=C.TEXT, leading=1.55)
        C.add_card_in(g, 654, 288, 562, 284, tone="white", radius=16, accent_left=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 682, 312, 506, "求第 k 小：直接按 k 的二进制拼！", size=19.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_bullets_in(g, 682, 354, 506, [
            "若 zero == true：最小异或和是 0，先 k--",
            "若 k == 0：直接返回 0",
            "若 k >= 2^{sz}：不存在，返回 -1",
            "否则按 k 的第 i 位是否为 1，异或上 base[i]！",
        ], size=16.5, bullet_color=C.TONES["amber"]["strong"], space_after=10)
    C.add_callout(s, "s6-call", 64, 600, 1152, 54, "千万别漏 zero 特判！如果原集合线性相关，0 也是合法的第 1 小异或和！", tone="amber", size=18.5)
    M.save_slide(s, 6, "rref_kth")

    # 07-11 P3812 code slides (81 lines -> 5 clean slides)
    M.add_code_slide(
        7, "01 · P3812 代码", "线性基模板 (1/5)：insert() 插入与 zero 标记", "p3812_c1",
        M.P3812_CODE, "p3812.cpp", 8, 22, [10, 12, 16, 19, 21],
        "极简 15 行插入函数",
        ["务必写 1LL << i（或 (x >> i) & 1LL）", "从 60 往 0 降序扫描最高位", "p[i] 空则入住 return；满则 x ^= p[i]", "走出循环说明 x 已被消成 0，置 zero=true"],
        "为何用 (x >> i) & 1LL？",
        "写 1 << i 默认是 32 位 int，i >= 31 会发生未定义行为 (UB)！",
        "这是线性基最经典的 WA 陷阱：全代码一律用 1LL！", "sky",
    )
    M.add_code_slide(
        8, "01 · P3812 代码", "线性基模板 (2/5)：queryMax() 贪心最大异或", "p3812_c2",
        M.P3812_CODE, "p3812.cpp", 23, 32, [26, 28, 29],
        "仅 10 行求全局最大 XOR",
        ["ret 初始设为 0", "从高位 60 到低位 0 逐个尝试 p[i]", "只要 (ret ^ p[i]) > ret 就异或上去"],
        "如果要查询“最小非零异或和”？",
        "如果 zero == true 直接答 0；否则返回最小的非零 p[i]！",
        "学会这 10 行，洛谷 P3812 模板题就已经 AC 了！", "mint",
    )
    M.add_code_slide(
        9, "01 · P3812 代码", "线性基模板 (3/5)：buildRREF() 消最简行阶梯", "p3812_c3",
        M.P3812_CODE, "p3812.cpp", 33, 48, [39, 40, 46, 47],
        "把上三角基进一步消干净",
        ["对每个 p[i]，用更低的 p[j] (j < i) 消掉第 j 位", "消完后把所有非零 p[i] 升序收集到 base[]", "base[] 中任意两个基向量主元位互不干扰"],
        "常见用法",
        "只有“求第 k 小异或和”才需要调 buildRREF()，只求最大值不用调！",
        "消完之后 base[0] < base[1] < ... < base[sz-1]，单调性完美！", "violet",
    )
    M.add_code_slide(
        10, "01 · P3812 代码", "线性基模板 (4/5)：queryKth() 求第 k 小", "p3812_c4",
        M.P3812_CODE, "p3812.cpp", 51, 66, [53, 54, 58, 63, 64],
        "第 k 小异或和四步曲",
        ["1. 若 zero == true，k-- 把 0 排第 1", "2. 若 k == 0，直接返回 0", "3. 若 sz < 61 && k >= (1LL << sz)，返回 -1", "4. 按 k 的二进制位选出 base[i] 异或"],
        "防移位溢出",
        "先判 sz < 61 再算 1LL << sz，避免 64 位有符号整数移位溢出！",
        "这一函数同时解决 HDU 3949《XOR》第 k 小经典题！", "amber",
    )
    M.add_dual_code_slide(
        11, "01 · P3812 代码", "线性基模板 (5/5)：主函数完整入口", "p3812_c5",
        M.P3812_CODE, "p3812.cpp", 1, 7, [4, 6, 7], 68, 81, [76, 79, 80],
        "完整 81 行包含：插入 + 最大值 + RREF + 第 k 小全套武功！", "sky",
    )

    # 12-16 Linear basis extras
    s = M.make_slide(12, "01 · 常用操作", "线性基的合并与“能否表出 x”判定")
    with s.group("s12-l", bounds=Rect(64, 166, 562, 404)) as g:
        by = M.card_with_badge(g, 64, 166, 562, 404, "1", "判定 x 能否被异或表出", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, by + 20, 506, "把 x 模拟插一遍（但不修改 p[]）：\n\nfor (i = 60..0)\n    if ((x >> i) & 1LL)\n        x ^= p[i];\nreturn (x == 0);", size=17.5, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 134, 496, 380, 36, "返回 true 等价于 x 在线性张成内！", tone="sky", size=15.5)
    with s.group("s12-r", bounds=Rect(654, 166, 562, 404)) as g:
        by = M.card_with_badge(g, 654, 166, 562, 404, "2", "两份线性基合并：O(log^{2} V)", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, by + 20, 506, "把 B 的最多 60 个基向量逐个插进 A：\n\nfor (i = 0..60)\n    if (B.p[i])\n        A.insert(B.p[i]);", size=17.5, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 724, 496, 380, 36, "可挂在线段树 / ST 表 / 树剖上！", tone="mint", size=15.5)
    C.add_callout(s, "s12-call", 64, 600, 1152, 54, "因为合并仅 O(60^{2})，线性基可以轻松塞进线段树做静态区间最大异或和！", tone="mint", size=18.5)
    M.save_slide(s, 12, "basis_merge_check")

    s = M.make_slide(13, "01 · 进阶技巧", "前缀线性基：如何 O(log V) 回答任意区间 [l, r]？")
    with s.group("s13-c", bounds=Rect(64, 168, 1152, 396)) as g:
        C.add_card_in(g, 64, 168, 1152, 394, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 200, 1096, "核心巧思：插入时多维护一个“来源下标 pos[i]”，永远保留最靠右的基向量！", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 92, 252, 1096, [
            "建前缀基 B[1..n]：B[r] 是 B[r-1] 拷贝后新插入 (a[r], pos=r)",
            "当第 i 位冲突且 curPos > pos[i] 时：swap(x, p[i]) 并 swap(curPos, pos[i])，把更靠右的留下！",
            "查询区间 [l, r] 最大异或和：只需在 B[r] 中贪心挑选满足 pos[i] >= l 的基向量！",
            "时间：预处理 O(n log V)，每次查询仅 O(log V)（比线段树快一个量级！）",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=16)
    C.add_callout(s, "s13-call", 64, 600, 1152, 54, "为什么贪心换掉旧基不会丢空间？因为被换出的旧基会被继续往下插入！", tone="violet", size=18.5)
    M.save_slide(s, 13, "prefix_basis")

    s = M.make_slide(14, "01 · 常见题型", "竞赛中什么时候该亮出“异或线性基”？")
    rows = [
        ["选子集使异或和最大", "直接 insert + queryMax()", "洛谷 P3812"],
        ["求第 k 小异或和", "insert + buildRREF + queryKth", "HDU 3949"],
        ["图上 1→n 最大 XOR 路径", "DFS 任意路径 + 所有环入基", "洛谷 P4151"],
        ["带权子集最大异或（贪心）", "按权值降序，能插入线性基就选", "洛谷 P4570（拟阵！）"],
    ]
    with s.group("s14-tbl", bounds=Rect(64, 166, 1152, 330)) as g:
        C.add_table_in(g, 64, 166, 1152, 316, ["题型特征", "破局方法", "代表母题"], rows, [340, 502, 310], header_size=19.0, cell_size=18.0)
    C.add_callout(s, "s14-call", 64, 600, 1152, 54, "看到“子集异或 / 异或和最大 / 选出线性无关组”，第一时间想到线性基！", tone="sky", size=18.5)
    M.save_slide(s, 14, "basis_patterns")

    s = M.make_slide(15, "01 · 复杂度总览", "异或线性基全套操作时间与空间一览")
    rows = [
        ("1", "单个数插入 insert(x)", r"T_{\mathrm{ins}} = O(\log V) \le 61", "sky"),
        ("2", "最大 / 最小 / 判表出", r"T_{\mathrm{qry}} = O(\log V) \le 61", "mint"),
        ("3", "消成最简行阶梯形 RREF", r"T_{\mathrm{rref}} = O(\log^{2} V)", "violet"),
        ("4", "仅需 1 个 p[65] 数组", r"S = O(\log V) \approx 520\text{ Bytes}", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s.group(f"s15-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s, f"s15-f{idx}", tex, 504, ry + 2, 692, 72, size=20.0, color=C.TEXT, align="center")
    C.add_callout(s, "s15-call", 64, 600, 1152, 54, "只要 520 字节内存就能装下整个 10^{18} 值域的异或空间，堪称奇迹！", tone="mint", size=18.5)
    M.save_slide(s, 15, "basis_complexity")

    s = M.make_slide(16, "01 · 思维桥接", "从“挑子集 XOR”到“在无向图里挑路径 XOR”！")
    with s.group("s16-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 204, 1096, "洛谷 P4151《最大 XOR 和路径》：允许重复走边和重复走点！", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_bullets_in(g, 110, 260, 1060, [
            "因为允许重复走同一条边，我们可以从路径上任意一点出发，走去某个环绕一圈再原路退回！",
            "去和回两次走过同一段引线边：w ^ w = 0 —— 引线边完全抵消！",
            "净效果：给当前路径异或上了“任意一个环的异或权值”！",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=18)
        C.add_chip_in(g, 336, 480, 480, 38, "终极结论：任意路径 = 任意一条 1→n 路径 ^ 若干环！", tone="mint", size=16.5)
    C.add_callout(s, "s16-call", 64, 600, 1152, 54, "接下来 Part 2 图解 P4151：只需 1 次 DFS + 1 个线性基，62 行秒杀紫题！", tone="mint", size=18.5)
    M.save_slide(s, 16, "bridge_p4151")
