"""Part 3 (slides 25-35): Real Gauss-Jordan elimination & Luogu P3389."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part3() -> None:
    s1 = M.make_slide(25, "03 · 高斯-约旦消元", "把线性方程组写成增广矩阵，一步消成单位阵！")
    with s1.group("s25-top", bounds=Rect(64, 158, 1152, 232)) as g:
        C.add_card_in(g, 64, 158, 1152, 232, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 178, 1096, "增广矩阵消元前后对比（每列对应一个未知数 x_{1}, x_{2}, x_{3}）", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        C.add_card_in(g, 110, 224, 420, 140, tone="slate", radius=14)
        C.add_rich_text_in(g, 126, 240, 388, "消元前：耦合在一起", size=17.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
        C.add_rich_text_in(g, 126, 272, 388, "1   3   4  |  5\n1   4   7  |  3\n9   3   2  |  2", size=19.0, bold=True, color=C.TEXT, align="center", leading=1.42)
        C.add_arrow_in(g, 550, 294, 730, 294, color=C.TONES["violet"]["strong"], width=3.2)
        C.add_chip_in(g, 560, 250, 160, 32, "选主元 + 消上下", tone="violet", size=14.5)
        C.add_card_in(g, 750, 224, 420, 140, tone="mint", radius=14)
        C.add_rich_text_in(g, 766, 240, 388, "消元后：对角单位阵！", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 766, 272, 388, "1   0   0  | -0.97\n0   1   0  |  5.18\n0   0   1  | -2.39", size=19.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.42)
    with s1.group("s25-bot", bounds=Rect(64, 414, 1152, 164)) as g:
        C.add_card_in(g, 64, 414, 562, 162, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 434, 506, "高斯-约旦 vs 普通高斯消元", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 92, 470, 506, "普通高斯只消下方，还要倒序回代；\n高斯-约旦连上方也顺手消干净，直接读答案！", size=17.0, color=C.TEXT, leading=1.45)
        C.add_card_in(g, 654, 414, 562, 162, tone="amber", radius=14)
        C.add_rich_text_in(g, 682, 434, 506, "为什么必须“选列主元”？", size=19.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 470, 506, "选当前列绝对值最大的一行换上来作主元，\n避免除以极小数（如 10^{-15}）炸掉浮点精度！", size=17.0, color=C.TEXT, leading=1.45)
    C.add_callout(s1, "s25-call", 64, 600, 1152, 54, "时间复杂度严格 O(n^{3})：n = 100 时约 10^{6} 次浮点运算，瞬间出解！", tone="violet", size=18.5)
    M.save_slide(s1, 25, "gauss_matrix")

    s2 = M.make_slide(26, "03 · 三种解态", "消元结束后，如何 1 秒判定唯一解 / 无解 / 无穷解？")
    cards = [
        ("1", "唯一解", "mint", "row == n + 1（满秩）\n每一列都找到了非零主元\n直接输出 a[i][n + 1] 即可！"),
        ("2", "无解", "pink", "row <= n 且存在某行 i >= row\n左边系数全 0，但右边常数 != 0\n出现矛盾方程 0 = 5 → 无解！"),
        ("3", "无穷多解", "amber", "row <= n 且右边常数全 0\n出现恒等式 0 = 0（有自由元）\n（P3389 统一输出 No Solution）"),
    ]
    for i, (num, tit, tn, txt) in enumerate(cards):
        cx = 64 + i * 392
        with s2.group(f"s26-c{i}", bounds=Rect(cx, 174, 368, 376)) as g:
            by = M.card_with_badge(g, cx, 174, 368, 376, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_rich_text_in(g, cx + 22, by + 20, 324, txt, size=18.0, color=C.TEXT, leading=1.55)
            C.add_chip_in(g, cx + 22, 488, 324, 34, "判零必用 fabs(x) < 1e-8！", tone=tn, size=15.0)
    C.add_callout(s2, "s26-call", 64, 600, 1152, 54, "浮点消元严禁写 a[i][j] == 0！必须定义 const double Eps = 1e-8！", tone="amber", size=18.5)
    M.save_slide(s2, 26, "gauss_three_states")

    # P3389 code (56 lines -> 4 clean slides: 27-30)
    M.add_code_slide(
        27, "03 · P3389 代码", "高斯消元 (1/4)：读入与选列主元", "p3389_c1",
        M.P3389_CODE, "p3389.cpp", 1, 16, [4, 15, 16],
        "数组与精度常量",
        ["Eps = 1e-8 用于浮点判零", "a[i][1..n+1] 存增广矩阵（第 n+1 列是常数项）", "row 记录当前待填入的主元行号"],
        "为何用独立变量 row？",
        "因为某列可能全 0（自由元列），此时 row 不加 1，继续处理下一列！",
        "用 row 和 col 双变量分离，是处理任意秩矩阵的标准写法！", "sky",
    )
    M.add_code_slide(
        28, "03 · P3389 代码", "高斯消元 (2/4)：交换主元行与归一化", "p3389_c2",
        M.P3389_CODE, "p3389.cpp", 17, 30, [21, 24, 26, 29],
        "两步稳定浮点精度",
        ["在 i = row..n 中找 |a[i][col]| 最大行 piv", "若最大值 < Eps，说明该列无主元直接 continue", "swap(a[row], a[piv]) 整行交换（O(1) 交换指针！）", "整行同除 div = a[row][col]，使主元变成 1.0"],
        "易错细节",
        "一定要先保存 double div = a[row][col]！绝不能循环里直接除以 a[row][col]！",
        "先存 div 再整行除，否则第 1 次就把 a[row][col] 改成 1 了！", "mint",
    )
    M.add_code_slide(
        29, "03 · P3389 代码", "高斯消元 (3/4)：上下全消（约旦精髓）", "p3389_c3",
        M.P3389_CODE, "p3389.cpp", 31, 39, [33, 35, 37, 38],
        "上下全部清零",
        ["for (i = 1..n) 扫除了 row 外的所有行", "保存倍数 f = a[i][col]", "a[i][j] -= f * a[row][j] 把该列其它项全变 0"],
        "为什么不用回代？",
        "循环完后系数矩阵已经变成了单位阵 I，第 n+1 列直接就是解！",
        "短短 9 行完成全部消元，干净清爽到极致！", "violet",
    )
    M.add_code_slide(
        30, "03 · P3389 代码", "高斯消元 (4/4)：判解与保留两位小数输出", "p3389_c4",
        M.P3389_CODE, "p3389.cpp", 40, 55, [44, 48, 54],
        "收尾判解",
        ["row <= n 说明存在自由元或矛盾方程", "P3389 题目要求无解或无穷解均输出 No Solution", "唯一解时 printf(\"%.2f\\n\", a[i][n + 1])"],
        "避开 -0.00 小彩蛋",
        "若某题嫌弃 -0.00，输出前加一句 if (fabs(ans) < 1e-6) ans = 0; 即可！",
        "完整 56 行 AC 代码，覆盖一切实数线性方程组！", "amber",
    )

    # 31-35 Modular & theory extensions
    s3 = M.make_slide(31, "03 · 模意义消元", "如果在 mod p 意义下解方程组呢？")
    with s3.group("s31-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, 212, 1096, [
            "完全相同的框架！只需把 3 处实数运算换成模 p 运算：",
            "  ① 判零：fabs(x) < Eps  →  x == 0（零误差！）",
            "  ② 归一化除以 div  →  乘以逆元 qpow(div, p - 2, p)",
            "  ③ 减法消元：a[i][j] = (a[i][j] - f * a[row][j] % p + p) % p",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=18)
        C.add_chip_in(g, 336, 480, 480, 38, "典型应用：随机游走 / 期望 DP 含环方程组！", tone="sky", size=16.0)
    C.add_callout(s3, "s31-call", 64, 600, 1152, 54, "期望 DP 遇到图上有环转移不出来？列方程上模意义高斯消元秒杀！", tone="sky", size=18.5)
    M.save_slide(s3, 31, "gauss_mod")

    s4 = M.make_slide(32, "03 · 复杂度分析", "高斯消元的时间瓶颈在哪？为什么需要 bitset？")
    rows = [
        ("1", "实数高斯-约旦消元", r"T_{\mathrm{real}} = O(n^{3}), \quad n \le 400", "sky"),
        ("2", "GF(2) 异或方程组（朴素）", r"T_{\mathrm{xor}} = O(n^{3}), \quad n \le 400", "mint"),
        ("3", "GF(2) + bitset（64 位并行）", r"T_{\mathrm{bitset}} = O\!\left(\frac{n^{3}}{64}\right), \quad n \le 2000", "violet"),
        ("4", "带自由元方案数（自由元 f 个）", r"\mathrm{ways} = 2^{f} \pmod{M}", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s4.group(f"s32-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 420, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s4, f"s32-f{idx}", tex, 514, ry + 2, 682, 72, size=20.0, color=C.TEXT, align="center")
    C.add_callout(s4, "s32-call", 64, 600, 1152, 54, "一个 int 64 位寄存器同时异或 64 列！n = 2000 只需 0.05 秒！", tone="violet", size=18.5)
    M.save_slide(s4, 32, "gauss_complexity")

    s5 = M.make_slide(33, "03 · 常见场景", "竞赛中哪些怪题背后其实藏着高斯消元？")
    rows = [
        ["开关灯 / 翻转棋盘", "每次按开关翻转邻格", "GF(2) 异或方程组 + bitset"],
        ["期望 DP 有环转移", "E[u] = 1 + avg(E[v])", "实数 / mod p 高斯消元"],
        ["求矩阵行列式 det", "上三角主对角线连乘", "消元时记交换次数符号"],
        ["求矩阵逆 A^{-1}", "增广 [A | I] 消成 [I | A^{-1}]", "高斯-约旦直接读右半"],
    ]
    with s5.group("s33-tbl", bounds=Rect(64, 166, 1152, 330)) as g:
        C.add_table_in(g, 64, 166, 1152, 316, ["题型表象", "数学建模", "解法"], rows, [320, 422, 410], header_size=19.0, cell_size=18.0)
    C.add_callout(s5, "s33-call", 64, 600, 1152, 54, "高斯消元是线性代数的瑞士军刀：解方程、求逆、求秩、算行列式全靠它！", tone="mint", size=18.5)
    M.save_slide(s5, 33, "gauss_apps")

    s6 = M.make_slide(34, "03 · 概念联通", "震撼一刻：线性基其实只是“简化版 GF(2) 高斯消元”！")
    with s6.group("s34-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 92, 212, 1096, [
            "线性基每插入一个 long long，就是往 0/1 矩阵底部追加 1 行（最多 60 列）",
            "if (!p[i]) p[i] = x; 就是“找到了第 i 列的主元行并固定住”",
            "x ^= p[i]; 就是“用主元行消掉当前行的第 i 列”",
            "buildRREF() 就是“高斯-约旦消元的向上回消步骤”！",
        ], size=18.5, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        C.add_chip_in(g, 336, 464, 480, 42, "本质完全一致：异或消元 = 模 2 高斯消元", tone="mint", size=16.5)
    C.add_callout(s6, "s34-call", 64, 600, 1152, 54, "把这两个知识点融会贯通，你的代数直觉就迈上了省选金奖台阶！", tone="mint", size=18.5)
    M.save_slide(s6, 34, "basis_eq_gauss")

    s7 = M.make_slide(35, "03 · 母题 P2447", "洛谷 P2447《外星千足虫》：bitset 加速实战")
    with s7.group("s35-stmt", bounds=Rect(64, 166, 1152, 384)) as g:
        C.add_card_in(g, 64, 166, 1152, 382, tone="white", radius=16, accent_left=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 92, 198, 1096, "题意精简（n <= 1000 只虫子，m <= 2000 条称量记录）", size=20.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_bullets_in(g, 92, 248, 1096, [
            "每只虫子只有 2 种类别：Earth (0) 或 ?y7M# (1)",
            "每条记录给出一个 0/1 向量，表示选中的虫子类别异或和等于 res (0/1)",
            "问最少用到前多少条记录（ans = max(ans, piv)）就能唯一确定所有 n 只虫子？",
            "如果所有 m 条记录仍无法唯一确定，输出 Cannot Determine！",
        ], size=18.0, bullet_color=C.TONES["amber"]["strong"], space_after=16)
    C.add_callout(s7, "s35-call", 64, 600, 1152, 54, "关键妙处：只允许往下选主元行，记录用到的最大行号 piv 的最大值即答案！", tone="amber", size=18.5)
    M.save_slide(s7, 35, "p2447_stmt")
