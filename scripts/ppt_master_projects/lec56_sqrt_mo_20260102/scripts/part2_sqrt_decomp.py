"""Part 2 (slides 14-22): Sqrt decomposition (threshold B) & Luogu P3396."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s14_threshold() -> None:
    s = M.make_slide(14, "02 · 根号分治", "核心直觉：用阈值 B 把问题切给两种最擅长的方法")
    with s.group("s14-top", bounds=Rect(64, 154, 1152, 232)) as g:
        C.add_card_in(g, 64, 154, 1152, 232, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "面对一个参数 p（模数、度数、串长、步长）：小 p 与大 p 各有弱点", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        # Left zone: p <= B
        C.add_card_in(g, 100, 224, 480, 130, tone="sky", radius=14)
        C.add_rich_text_in(g, 124, 240, 432, "小参数区域：p <= B", size=20.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 124, 276, 432, "种类数少，适合提前建表预处理\n单次查询 O(1)，修改枚举所有 p <= B", size=16.5, color=C.TEXT, align="center", leading=1.42)
        # Divider pill
        C.add_card_in(g, 602, 250, 76, 78, tone="amber", radius=14, border_w=2.0)
        C.add_rich_text_in(g, 602, 266, 76, "阈值\nB", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.18)
        # Right zone: p > B
        C.add_card_in(g, 700, 224, 480, 130, tone="mint", radius=14)
        C.add_rich_text_in(g, 724, 240, 432, "大参数区域：p > B", size=20.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 724, 276, 432, "单次跨度大，暴力枚举步数 <= n / B\n零预处理开销，直接扫原数组即可！", size=16.5, color=C.TEXT, align="center", leading=1.42)
    # Bottom contrast
    with s.group("s14-bot", bounds=Rect(64, 408, 1152, 174)) as g:
        C.add_card_in(g, 64, 408, 566, 172, tone="white", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, 426, 514, "为什么单一暴力会 TLE？", size=19.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_bullets_in(g, 92, 460, 514, [
            "全预处理：p 有 n 种，空间与修改都爆 O(n^{2})",
            "全暴力：若反复查 p = 1，单次就要扫满 n 个数",
        ], size=17.5, bullet_color=C.TONES["pink"]["strong"], space_after=10)
        C.add_card_in(g, 650, 408, 566, 172, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 678, 426, 514, "根号分治的奇迹", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 678, 460, 514, [
            "预处理 / 修改成本被 B 封顶：<= O(B)",
            "暴力枚举成本被 n / B 封顶：<= O(n / B)",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=10)
    C.add_callout(s, "s14-call", 64, 600, 1152, 54, "根号分治本质：两套暴力拼在一起，各自只处理自己最擅长的那一半！", tone="mint", size=18.5)
    M.save_slide(s, 14, "sqrt_threshold")


def _s15_p3396_stmt() -> None:
    s = M.make_slide(15, "02 · 母题 P3396", "洛谷 P3396《哈希冲突》：按模数跳步求和")
    with s.group("s15-stmt", bounds=Rect(64, 152, 1152, 170)) as g:
        C.add_card_in(g, 64, 152, 1152, 168, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 172, 1096, "题意精简（n, m <= 1.5 × 10^{5}）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 206, 1096, [
            "维护数组 a[1..n]，支持 m 次操作（在线强制实时回答）",
            "操作 A x y：求所有满足 i mod x == y 的下标对应的 a[i] 之和",
            "操作 C x y：将 a[x] 修改为 y（单点赋值）",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=8)
    with s.group("s15-jump", bounds=Rect(64, 342, 1152, 240)) as g:
        C.add_card_in(g, 64, 342, 1152, 240, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 362, 1096, "可视化：查询 A 3 1（即下标 i mod 3 == 1）的跳步轨迹", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        xs = []
        for i in range(1, 10):
            cx = 114 + (i - 1) * 116
            xs.append(cx + 42)
            hit = (i % 3 == 1)
            g.rect(cx, 412, 84, 58, fill="#EBF4FF" if hit else "#F8FBFF", stroke=C.PRIMARY if hit else C.CARD_BORDER, stroke_width=2.4 if hit else 1.2, rx=10)
            C.add_rich_text_in(g, cx, 428, 84, f"a[{i}]", size=18.0, bold=hit, color=C.PRIMARY_DARK if hit else C.TEXT_SUB, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, 480, 84, f"%3={i%3}", size=14.5, color=C.PRIMARY_DARK if hit else C.TEXT_MUTED, align="center", leading=1.0)
        # Curved jump arrows between i=1->4 and 4->7
        for a_idx, b_idx in [(0, 3), (3, 6)]:
            x1, x2 = xs[a_idx], xs[b_idx]
            xm = (x1 + x2) / 2.0
            g.path(f"M {x1} 504 Q {xm} 556 {x2} 504", fill="none", stroke=C.PRIMARY, stroke_width=2.6, marker_end="arrow", marker_size="med")
            C.add_chip_in(g, xm - 34, 532, 68, 26, "+3", tone="sky", size=14.0)
    C.add_callout(s, "s15-call", 64, 600, 1152, 54, "如果 x 很小（如 x = 1, 2），跳步太多；如果 x 很大（如 x = 1000），跳步极少！", tone="sky", size=18.5)
    M.save_slide(s, 15, "p3396_stmt")


def _s16_p3396_visual() -> None:
    s = M.make_slide(16, "02 · 双表设计", "p <= B 预处理二维表 f[p][y] vs p > B 暴力跳步")
    with s.group("s16-left", bounds=Rect(64, 154, 562, 424)) as g:
        by = M.card_with_badge(g, 64, 154, 562, 424, "1", "小模数 p <= B：维护二维余数表", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by, 514, "f[p][y] = 所有 i % p == y 的 a[i] 之和（n = 5）", size=16.5, color=C.TEXT_SUB, leading=1.0)
        headers = ["p \\ y", "y = 0", "y = 1", "y = 2"]
        rows = [
            ["p = 1", "a1+..+a5", "—", "—"],
            ["p = 2", "a2 + a4", "a1+a3+a5", "—"],
            ["p = 3", "a3", "a1 + a4", "a2 + a5"],
        ]
        C.add_table_in(g, 88, 248, 514, 198, headers, rows, [100, 138, 138, 138], header_size=17.0, cell_size=16.0)
        C.add_bullets_in(g, 88, 466, 514, [
            "查询 A p y：直接输出 f[p][y]，O(1)！",
            "修改 C x y：枚举 p = 1..B 更新 f[p][x%p]",
        ], size=17.0, bullet_color=C.PRIMARY, space_after=8)
    with s.group("s16-right", bounds=Rect(654, 154, 562, 424)) as g:
        by = M.card_with_badge(g, 654, 154, 562, 424, "2", "大模数 p > B：当场跳步累加", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 678, by, 514, "例：n = 150000, B = 387, 查 p = 40000, y = 5", size=16.5, color=C.TEXT_SUB, leading=1.0)
        # 4 boxes showing jumps
        jvals = ["5", "40005", "80005", "120005"]
        for i, jv in enumerate(jvals):
            bx = 682 + i * 130
            g.rect(bx, 272, 102, 54, fill="#ECFDF5", stroke=C.TONES["mint"]["strong"], stroke_width=2.0, rx=10)
            C.add_rich_text_in(g, bx, 286, 102, jv, size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
            if i < 3:
                C.add_arrow_in(g, bx + 104, 299, bx + 128, 299, color=C.TONES["mint"]["strong"], width=2.2)
        C.add_chip_in(g, 796, 356, 278, 34, "整段数组只跳了 4 次！", tone="mint", size=16.0)
        C.add_bullets_in(g, 678, 420, 514, [
            "最坏跳步次数 <= n / B < sqrt(n)",
            "不占额外空间，不花预处理时间",
            "修改时只需更新 a[x] = y（已含在上面）",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=8)
    C.add_callout(s, "s16-call", 64, 600, 1152, 54, "空间复杂度仅 O(B^{2}) = O(n)：n = 1.5 × 10^{5} 时 B = 387，f 数组才 1.2 MB！", tone="mint", size=18.5)
    M.save_slide(s, 16, "p3396_visual")


def _s17_p3396_complexity() -> None:
    s = M.make_slide(17, "02 · 复杂度推导", "P3396 根号分治时间与空间严谨证明")
    rows = [
        ("1", "预处理每个元素对 p <= B 的贡献", r"T_{\mathrm{init}} = \sum_{i=1}^{n} \sum_{p=1}^{B} 1 = O(nB)", "sky"),
        ("2", "单次修改 O(B)，大模数查询 O(n/B)", r"T_{\mathrm{upd}} = O(B), \quad T_{\mathrm{qry}} = O\!\left(\frac{n}{B}\right)", "mint"),
        ("3", "平衡阈值取根号得到总复杂度", r"B = \sqrt{n} \implies T_{\mathrm{total}} = O((n + m)\sqrt{n})", "violet"),
        ("4", "二维余数表空间仅 O(n)", r"S = B^{2} = O(n)", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 148 + idx * 94
        with s.group(f"s17-r{idx}", bounds=Rect(64, ry, 1152, 88)) as g:
            C.add_card_in(g, 64, ry, 1152, 86, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 24, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s, f"s17-f{idx}", tex, 504, ry + 2, 692, 82, size=20.0, color=C.TEXT, align="center")
    with s.group("s17-tip", bounds=Rect(64, 528, 1152, 58)) as g:
        C.add_card_in(g, 64, 528, 1152, 56, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 543, 1096, "思考：如果题目允许修改远多于查询（例如 Q 次查询、U 次修改），B 应如何调整？令 UB = Q(n/B) 得 B = sqrt(Qn/U)！", size=17.0, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s17-call", 64, 600, 1152, 54, "根号分治高级心法：操作不均衡时，动态设 B 让“总修改代价 = 总查询代价”！", tone="sky", size=18.5)
    M.save_slide(s, 17, "p3396_complexity")


def _s18_to_s20_code() -> None:
    M.add_code_slide(
        18, "02 · P3396 代码", "哈希冲突 (1/3)：全局定义与预处理", "p3396_code_1",
        M.P3396_CODE, "p3396.cpp", 1, 15, [8, 14, 15],
        "数组规模核算",
        ["sqrt(150000) 约 387.3，取 Maxb = 400", "f[p][y] 开 ll 防 1.5 × 10^{5} 项累加溢出", "B = max(1, (int)sqrt(n)) 防止 B 为 0"],
        "一个小细节",
        "cin 读入 n = 150000 时，预处理循环内层 1..B 共 5.8 × 10^{7} 次加法，O2 下仅 ~0.04s。",
        "二维数组大小 B × B 恰为 O(n)，不会爆内存！", "sky",
    )
    M.add_dual_code_slide(
        19, "02 · P3396 代码", "哈希冲突 (2/3)：初始化与分类查询", "p3396_code_2",
        M.P3396_CODE, "p3396.cpp", 16, 24, [19], 25, 37, [28, 29, 32],
        "p <= B 直接 O(1) 查 f[x][y]；p > B 从 y 开始每次 +x 跳步累加！", "mint",
    )
    M.add_code_slide(
        20, "02 · P3396 代码", "哈希冲突 (3/3)：单点修改增量更新", "p3396_code_3",
        M.P3396_CODE, "p3396.cpp", 38, 47, [39, 41, 42],
        "差值 delta 更新",
        ["先算 delta = y - a[x]，避免重复减加", "枚举所有 p = 1..B 同步更新余数桶", "最后再把 a[x] 覆盖为新值 y"],
        "易错点提醒",
        "千万别把 a[x] = y 写在 delta = y - a[x] 前面，否则 delta 恒为 0！",
        "完整 AC 代码仅 47 行，堪称根号分治最佳入门模板！", "violet",
    )


def _s21_p3396_trace() -> None:
    s = M.make_slide(21, "02 · 样例手推", "P3396 样例逐步跟踪：a = [1, 2, 3, 4, 5], B = 2")
    headers = ["步骤", "指令", "走哪条分支？", "核心操作", "输出结果 / 状态变化"]
    rows = [
        ["初始", "读入 a[1..5]", "预处理 p = 1, 2", "f[1][0]=15; f[2][0]=6, f[2][1]=9", "建表完毕"],
        ["1", "A 2 1", "p=2 <= B 查表", "直接读 f[2][1]", "输出 9"],
        ["2", "A 4 1", "p=4 > B 跳步", "i = 1, 5 → a[1] + a[5]", "输出 6"],
        ["3", "C 1 10", "修改 delta = 9", "f[1][0]+=9, f[2][1]+=9, a[1]=10", "f[2][1] 变为 18"],
        ["4", "A 2 1", "p=2 <= B 查表", "直接读 f[2][1]", "输出 18"],
    ]
    with s.group("s21-tbl", bounds=Rect(64, 160, 1152, 344)) as g:
        C.add_table_in(g, 64, 160, 1152, 330, headers, rows, [90, 150, 210, 382, 320], header_size=18.5, cell_size=17.5, row_tones=["slate", "sky", "mint", "amber", "sky"])
    with s.group("s21-box", bounds=Rect(64, 514, 1152, 68)) as g:
        C.add_card_in(g, 64, 514, 1152, 66, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 534, 1096, "核对：若第 2 步之后再查 A 4 1，会跳 i = 1, 5 得 10 + 5 = 15，无需重新建表！", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
    C.add_callout(s, "s21-call", 64, 600, 1152, 54, "小模数靠 f 表秒答，大模数靠步长秒跳，两种世界无缝协同！", tone="sky", size=18.5)
    M.save_slide(s, 21, "p3396_trace")


def _s22_sqrt_patterns() -> None:
    s = M.make_slide(22, "02 · 高频变形", "考场常见三大根号分治场景速查")
    cards = [
        ("1", "图上度数根号分治", "sky", [
            "设阈值 B = sqrt(m)",
            "大点（deg > B）：个数 <= 2m / B = O(sqrt(m))",
            "小点（deg <= B）：暴力枚举全部邻点",
            "代表题：无向图三元环计数、动态图邻居统计",
        ]),
        ("2", "字符串长度根号分治", "mint", [
            "设阈值 B = sqrt(总串长 S)",
            "长串（|s| > B）：个数 <= O(sqrt(S))",
            "短串（|s| <= B）：总长短，可暴力哈希/KMP",
            "代表题：多模式串长度分组查询",
        ]),
        ("3", "集合大小 / 频次分治", "violet", [
            "设阈值 B = sqrt(n)",
            "大集合（|S| > B）：预处理两两交集答案",
            "小集合（|S| <= B）：查询时暴力扫元素",
            "代表题：P3396 哈希冲突、颜色频次查询",
        ]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        cx = 64 + i * 392
        with s.group(f"s22-c{i}", bounds=Rect(cx, 158, 368, 418)) as g:
            by = M.card_with_badge(g, cx, 158, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 20, by + 6, 328, items, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=14)
            C.add_chip_in(g, cx + 20, 514, 328, 34, "时间均稳控在 O(n sqrt(n))", tone=tone, size=15.0)
    C.add_callout(s, "s22-call", 64, 600, 1152, 54, "看到“总量固定”（度数和 2m、串长和 S），立刻联想：大对象不超过 sqrt 个！", tone="amber", size=18.5)
    M.save_slide(s, 22, "sqrt_patterns")


def build_part2() -> None:
    _s14_threshold()
    _s15_p3396_stmt()
    _s16_p3396_visual()
    _s17_p3396_complexity()
    _s18_to_s20_code()
    _s21_p3396_trace()
    _s22_sqrt_patterns()
