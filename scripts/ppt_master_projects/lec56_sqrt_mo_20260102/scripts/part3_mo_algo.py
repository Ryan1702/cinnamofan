"""Part 3 (slides 23-36): Standard Mo's algorithm, odd-even sort, proof & Luogu P1494."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s23_mo_intuition() -> None:
    s = M.make_slide(23, "03 · 普通莫队", "离线魔法：让一对指针 [l, r] 在数组上“走路”")
    with s.group("s23-top", bounds=Rect(64, 154, 1152, 232)) as g:
        C.add_card_in(g, 64, 154, 1152, 232, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "如果我们已知 [l, r] 的答案，就能在 O(1) 移到相邻的四个区间", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        vals = ["1", "2", "3", "3", "3", "2"]
        for i, v in enumerate(vals, start=1):
            cx = 290 + (i - 1) * 116
            in_cur = 2 <= i <= 4
            g.rect(cx, 224, 96, 56, fill="#F5F3FF" if in_cur else "#F8FBFF", stroke=C.TONES["violet"]["strong"] if in_cur else C.CARD_BORDER, stroke_width=2.4 if in_cur else 1.2, rx=10)
            C.add_rich_text_in(g, cx, 239, 96, v, size=20.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, 286, 96, f"i={i}", size=14.5, color=C.TEXT_MUTED, align="center", leading=1.0)
        # Left pointer arrows
        C.add_arrow_in(g, 360, 326, 290, 326, color=C.TONES["mint"]["strong"], width=2.6)
        C.add_chip_in(g, 200, 340, 176, 30, "add(--l) 向左扩", tone="mint", size=14.5)
        C.add_arrow_in(g, 412, 326, 482, 326, color=C.TONES["pink"]["strong"], width=2.6)
        C.add_chip_in(g, 386, 340, 170, 30, "del(l++) 向右缩", tone="pink", size=14.5)
        # Right pointer arrows
        C.add_arrow_in(g, 720, 326, 790, 326, color=C.TONES["mint"]["strong"], width=2.6)
        C.add_chip_in(g, 738, 340, 176, 30, "add(++r) 向右扩", tone="mint", size=14.5)
        C.add_arrow_in(g, 668, 326, 598, 326, color=C.TONES["pink"]["strong"], width=2.6)
        C.add_chip_in(g, 564, 340, 166, 30, "del(r--) 向左缩", tone="pink", size=14.5)
    with s.group("s23-bot", bounds=Rect(64, 408, 1152, 174)) as g:
        C.add_card_in(g, 64, 408, 566, 172, tone="white", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, 426, 514, "直接按输入顺序移动会怎样？", size=19.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_bullets_in(g, 92, 460, 514, [
            "询问反复在 [1, 2] 和 [n-1, n] 之间横跳",
            "总步数退化成 O(n · q)，直接 TLE 爆炸！",
        ], size=17.5, bullet_color=C.TONES["pink"]["strong"], space_after=10)
        C.add_card_in(g, 650, 408, 566, 172, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 678, 426, 514, "莫队的天才想法（离线重排）", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 678, 460, 514, [
            "既然没有修改，就把所有询问先全部读进来！",
            "巧妙排序后再游走，让总步数骤降到 O(n sqrt(q))",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=10)
    C.add_callout(s, "s23-call", 64, 600, 1152, 54, "只要问题能离线 + 没有修改 + 支持 O(1) 增删一个元素，莫队就是降维打击！", tone="violet", size=18.5)
    M.save_slide(s, 23, "mo_intuition")


def _s24_mo_snake() -> None:
    s = M.make_slide(24, "03 · 排序精髓", "二维 (l, r) 平面：普通排序 vs 奇偶蛇形排序")
    # Left panel: standard sort
    with s.group("s24-l", bounds=Rect(64, 154, 562, 424)) as g:
        by = M.card_with_badge(g, 64, 154, 562, 424, "1", "普通块排序：换块必“回跳”", tone="slate", accent_top=C.TEXT_MUTED)
        # Draw 3 vertical block strips
        for bi in range(3):
            bx = 114 + bi * 158
            g.rect(bx, 236, 134, 240, fill="#F8FBFF", stroke=C.CARD_BORDER, stroke_width=1.4, rx=8)
            C.add_rich_text_in(g, bx, 484, 134, f"块 {bi+1}", size=15.0, color=C.TEXT_SUB, align="center", leading=1.0)
        pts_std = [(150, 444), (185, 344), (218, 266), (308, 444), (344, 354), (378, 266), (468, 444), (506, 314)]
        for i in range(len(pts_std) - 1):
            x1, y1 = pts_std[i]
            x2, y2 = pts_std[i + 1]
            is_back = i in (2, 5)
            C.add_arrow_in(g, x1, y1, x2, y2, color=C.TONES["pink"]["strong"] if is_back else C.PRIMARY, width=2.2, dash="5,4" if is_back else None)
        for px, py in pts_std:
            g.circle(px, py, 7, fill=C.PRIMARY, stroke="#FFFFFF", stroke_width=1.8)
        C.add_rich_text_in(g, 92, 514, 506, "每进新块，r 都要从最顶端长途奔袭回到底部（虚线红箭）。", size=16.0, color=C.TONES["pink"]["text"], align="center", leading=1.3)
    # Right panel: odd-even snake sort
    with s.group("s24-r", bounds=Rect(654, 154, 562, 424)) as g:
        by = M.card_with_badge(g, 654, 154, 562, 424, "2", "奇偶排序：蛇形折返提速 30–50%", tone="mint", accent_top=C.TONES["mint"]["strong"])
        for bi in range(3):
            bx = 704 + bi * 158
            g.rect(bx, 236, 134, 240, fill="#ECFDF5" if bi == 1 else "#F8FBFF", stroke=C.TONES["mint"]["strong"] if bi == 1 else C.CARD_BORDER, stroke_width=1.4, rx=8)
            dir_lbl = f"块 {bi+1} ↑" if bi % 2 == 0 else f"块 {bi+1} ↓"
            C.add_rich_text_in(g, bx, 484, 134, dir_lbl, size=15.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        pts_sn = [(740, 444), (775, 344), (808, 266), (898, 266), (934, 354), (968, 444), (1058, 444), (1096, 314)]
        for i in range(len(pts_sn) - 1):
            x1, y1 = pts_sn[i]
            x2, y2 = pts_sn[i + 1]
            C.add_arrow_in(g, x1, y1, x2, y2, color=C.TONES["mint"]["strong"], width=2.6)
        for px, py in pts_sn:
            g.circle(px, py, 7, fill=C.TONES["mint"]["strong"], stroke="#FFFFFF", stroke_width=1.8)
        C.add_rich_text_in(g, 682, 514, 506, "奇块 r 从小到大 ↑，偶块 r 从大到小 ↓，换块零折返！", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.3)
    C.add_callout(s, "s24-call", 64, 600, 1152, 54, "奇偶排序仅 1 行：return (bx & 1) ? x.r < y.r : x.r > y.r; —— 考试白捡近一倍速度！", tone="mint", size=18.5)
    M.save_slide(s, 24, "mo_snake_sort")


def _s25_mo_proof() -> None:
    s = M.make_slide(25, "03 · 复杂度证明", "莫队总移动步数为何是 O(n sqrt(q))？")
    rows = [
        ("1", "左端点每次移动不超过块长 B", r"\Delta l_{\mathrm{total}} \le q \cdot B", "sky"),
        ("2", "每个块内 r 单调最多扫满 n", r"\Delta r_{\mathrm{total}} \le \frac{n}{B} \cdot n = \frac{n^{2}}{B}", "mint"),
        ("3", "均值不等式 AM-GM 求总下界", r"T(B) = qB + \frac{n^{2}}{B} \ge 2n\sqrt{q}", "violet"),
        ("4", "最优块长取 n / sqrt(q)", r"B = \frac{n}{\sqrt{q}} \implies T_{\min} = O(n\sqrt{q})", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s.group(f"s25-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s, f"s25-f{idx}", tex, 504, ry + 2, 692, 72, size=20.0, color=C.TEXT, align="center")
    with s.group("s25-tip", bounds=Rect(64, 522, 1152, 60)) as g:
        C.add_card_in(g, 64, 522, 1152, 58, tone="white", radius=14, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 538, 1096, "当 n = q 时，B = sqrt(n)，总移动步数 O(n sqrt(n))；注意 B = max(1, (int)(n / sqrt(max(1, m)))) 防除零！", size=17.0, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s25-call", 64, 600, 1152, 54, "拆解思路：分别算 l 和 r 的总步数，再一次 AM-GM 直接秒出最优块长！", tone="sky", size=18.5)
    M.save_slide(s, 25, "mo_proof")


def _s26_expand_before_shrink() -> None:
    s = M.make_slide(26, "03 · 致命细节", "铁律：为什么必须“先扩大、后缩小”？")
    with s.group("s26-bad", bounds=Rect(64, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 64, 156, 562, 420, "×", "先缩后扩：发生 l > r 空交叉！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, by, 506, "例：当前 [l, r] = [2, 3]，目标询问 [6, 8]", size=17.0, color=C.TEXT_SUB, leading=1.0)
        steps_b = [
            ("1. 先 while (l < 6) del(l++)", "区间变 [6, 3] —— 越界！", "pink"),
            ("2. 删掉不存在的元素 4, 5", "cnt[c[4]] 变成 -1！", "pink"),
            ("3. 平方 / 计数 / 桶状态全炸", "答案彻底污染，RE / WA！", "pink"),
        ]
        for i, (t1, t2, tn) in enumerate(steps_b):
            yy = 266 + i * 90
            C.add_card_in(g, 92, yy, 506, 72, tone=tn, radius=12)
            C.add_rich_text_in(g, 114, yy + 12, 462, t1, size=17.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 114, yy + 42, 462, t2, size=16.0, color=C.TEXT, leading=1.0)
    with s.group("s26-ok", bounds=Rect(654, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 654, 156, 562, 420, "√", "先扩后缩：全程保证合法非空！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, by, 506, "同样从 [l, r] = [2, 3] 移到目标 [6, 8]", size=17.0, color=C.TEXT_SUB, leading=1.0)
        steps_g = [
            ("1. while (l > ql) add(--l)", "向左扩（此处不执行）", "sky"),
            ("2. while (r < qr) add(++r)", "区间先扩为 [2, 8]（合法！）", "mint"),
            ("3. 再 del(l++), del(r--)", "从 [2, 8] 安全缩到 [6, 8]", "mint"),
        ]
        for i, (t1, t2, tn) in enumerate(steps_g):
            yy = 266 + i * 90
            C.add_card_in(g, 682, yy, 506, 72, tone=tn, radius=12)
            C.add_rich_text_in(g, 704, yy + 12, 462, t1, size=17.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 704, yy + 42, 462, t2, size=16.0, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s26-call", 64, 600, 1152, 54, "背死四行顺序：add(--l) → add(++r) → del(l++) → del(r--)，一辈子不踩负数坑！", tone="amber", size=18.5)
    M.save_slide(s, 26, "expand_before_shrink")


def _s27_p1494_stmt() -> None:
    s = M.make_slide(27, "03 · 母题 P1494", "洛谷 P1494《小 Z 的袜子》：同色抽样概率")
    with s.group("s27-stmt", bounds=Rect(64, 152, 1152, 166)) as g:
        C.add_card_in(g, 64, 152, 1152, 164, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 172, 1096, "题意精简（n, m <= 5 × 10^{4}）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 206, 1096, [
            "n 只袜子排成一列，每只有颜色 c[i]",
            "m 次询问 [l, r]：随机抽 2 只，抽到相同颜色的概率是多少？",
            "以最简分数 p / q 输出；若无法抽两只（l == r），输出 0/1",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=8)
    C.add_formula(s, "s27-f1", r"P([l, r]) = \frac{\sum_{x} \binom{\mathrm{cnt}[x]}{2}}{\binom{\mathrm{len}}{2}} = \frac{\sum_{x} \mathrm{cnt}[x](\mathrm{cnt}[x] - 1)}{\mathrm{len}(\mathrm{len} - 1)}", 64, 342, 1152, 104, size=24.0, color=C.TEXT)
    with s.group("s27-note", bounds=Rect(64, 466, 1152, 114)) as g:
        C.add_card_in(g, 64, 466, 566, 112, tone="sky", radius=14)
        C.add_rich_text_in(g, 90, 484, 514, "为什么用分子“同色无序对数”？", size=18.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 516, 514, "直接维护 cur = sum C(cnt[x], 2)，加减一个数时只需 O(1) 改 cur！", size=16.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 650, 466, 566, 112, tone="pink", radius=14)
        C.add_rich_text_in(g, 676, 484, 514, "易错边界：l == r", size=18.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 676, 516, 514, "当 len = 1 时分母 len*(len-1)/2 = 0，必须直接特判输出 0/1！", size=16.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s27-call", 64, 600, 1152, 54, "分母只跟区间长度 len 有关，莫队只需要死盯分子 cur 即可！", tone="sky", size=18.5)
    M.save_slide(s, 27, "p1494_stmt")


def _s28_p1494_delta() -> None:
    s = M.make_slide(28, "03 · 增量推导", "加减一只袜子时，同色对数 cur 怎么变？")
    rows = [
        ("1", "加入前有 k 只同色袜子，新增 k 对", r"\binom{k + 1}{2} - \binom{k}{2} = k", "mint"),
        ("2", "addPos：先加 cur 后 cnt++", r"\mathrm{cur} \mathrel{+}= \mathrm{cnt}[c[x]], \quad \mathrm{cnt}[c[x]]\text{++}", "sky"),
        ("3", "删除前有 k 只同色袜子，减少 k-1 对", r"\binom{k}{2} - \binom{k - 1}{2} = k - 1", "pink"),
        ("4", "delPos：先 cnt-- 后减 cur", r"\mathrm{cnt}[c[x]]\text{--}, \quad \mathrm{cur} \mathrel{-}= \mathrm{cnt}[c[x]]", "violet"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s.group(f"s28-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 420, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s, f"s28-f{idx}", tex, 514, ry + 2, 682, 72, size=20.0, color=C.TEXT, align="center")
    with s.group("s28-tip", bounds=Rect(64, 518, 1152, 64)) as g:
        C.add_card_in(g, 64, 518, 1152, 62, tone="amber", radius=14)
        C.add_rich_text_in(g, 92, 536, 1096, "直觉秒懂：新来的袜子能和“区间里原本同色的 cnt 只袜子”各配成 1 对，所以刚好增加 cnt 对！", size=18.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
    C.add_callout(s, "s28-call", 64, 600, 1152, 54, "写完 addPos 后，倒过来写就是 delPos：完全对称、绝不会差 1！", tone="mint", size=18.5)
    M.save_slide(s, 28, "p1494_delta")


def _s29_to_s33_code() -> None:
    M.add_code_slide(
        29, "03 · P1494 代码", "小 Z 的袜子 (1/5)：全局变量与查询结构体", "p1494_code_1",
        M.P1494_CODE, "p1494.cpp", 1, 11, [7, 10, 11],
        "防溢出设计",
        ["cur, ansNum, ansDen 全开 ll", "len <= 5 × 10^{4} 时 len^{2} 约 2.5 × 10^{9}", "存下原查询 id，排序后还原输出"],
        "初始指针小巧思",
        "后面设 l = 1, r = 0 代表空区间，第一步扩张会自动正确吃入元素。",
        "只要有区间对数/平方和，先手算最大值再开 long long！", "sky",
    )
    M.add_code_slide(
        30, "03 · P1494 代码", "小 Z 的袜子 (2/5)：奇偶排序比较器 cmp", "p1494_code_2",
        M.P1494_CODE, "p1494.cpp", 12, 21, [14, 15, 19, 20],
        "严格弱序检查",
        ["bx = (x.l - 1) / B 算出左端点块号", "块号不同时按块号升序排列", "奇数块 r 升序、偶数块 r 降序"],
        "提速效果",
        "奇偶排序把换块时 r 的“回头路”直接砍掉一半，洛谷实测快 40%！",
        "cmp 中绝不要写 <= 或 >=，严格 < / > 避免 sort 越界！", "mint",
    )
    M.add_dual_code_slide(
        31, "03 · P1494 代码", "小 Z 的袜子 (3/5)：addPos / delPos / gcd", "p1494_code_3",
        M.P1494_CODE, "p1494.cpp", 22, 31, [24, 25, 29, 30], 32, 41, [34, 36, 37, 38],
        "addPos 先加 cur 再 cnt++；delPos 先 cnt-- 再减 cur；myGcd 迭代约分防 0 除！", "violet",
    )
    M.add_code_slide(
        32, "03 · P1494 代码", "小 Z 的袜子 (4/5)：读入与最优块长设置", "p1494_code_4",
        M.P1494_CODE, "p1494.cpp", 42, 57, [47, 56, 57],
        "主流程初始化",
        ["B = max(1, (int)(n / sqrt(max(1, m))))", "读入袜子颜色 c[1..n]", "记录询问区间并绑定原始编号 id"],
        "为什么要 max(1, ...)？",
        "防止 m = 0 除零或 B = 0 导致 (x.l - 1) / B 运行时错误 (RE)。",
        "离线重排前一定先绑定 q[i].id = i，否则输出顺序全乱！", "sky",
    )
    M.add_code_slide(
        33, "03 · P1494 代码", "小 Z 的袜子 (5/5)：先扩后缩主循环", "p1494_code_5",
        M.P1494_CODE, "p1494.cpp", 58, 72, [60, 66, 68, 70, 72],
        "4 个 while 黄金模板",
        ["开头特判 l == r → 直接记 0/1", "1-2：add(--l), add(++r) 先扩大", "3-4：del(l++), del(r--) 后缩小"],
        "收尾输出",
        "第 73–82 行按 q[i].id 约分后存入 ansNum/ansDen 并顺序打印。",
        "记住这 4 个 while 的自增/自减方向，永远一遍写对！", "mint",
    )


def _s34_p1494_tail_and_trace() -> None:
    s = M.make_slide(34, "03 · 样例手推", "P1494 指针游走跟踪：c = [1, 2, 3, 3, 3, 2]")
    headers = ["查询", "移动过程", "当前 [l, r]", "颜色桶 cnt", "cur / den", "最简分数"]
    rows = [
        ["初始", "空区间", "[1, 0]", "全 0", "0 / 0", "—"],
        ["[1, 3]", "扩 r: 1, 2, 3", "[1, 3]", "1:1, 2:1, 3:1", "0 / 3", "0/1"],
        ["[2, 6]", "扩 r: 4, 5, 6；缩 l: 1", "[2, 6]", "2:2, 3:3", "4 / 10", "2/5"],
        ["[3, 5]", "缩 l: 2；缩 r: 6", "[3, 5]", "3:3", "3 / 3", "1/1"],
        ["[1, 1]", "特判 l == r", "跳过移动", "不变", "0 / 1", "0/1"],
    ]
    with s.group("s34-tbl", bounds=Rect(64, 158, 1152, 336)) as g:
        C.add_table_in(g, 64, 158, 1152, 326, headers, rows, [110, 260, 140, 250, 192, 200], header_size=18.5, cell_size=17.0, row_tones=["slate", "sky", "mint", "violet", "amber"])
    with s.group("s34-box", bounds=Rect(64, 510, 1152, 72)) as g:
        C.add_card_in(g, 64, 510, 1152, 70, tone="white", radius=14, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 528, 1096, "核对 [2, 6]：{2, 3, 3, 3, 2} 中同色对为 (2,2) 共 1 对 + (3,3) 共 3 对 = 4 对；分母 C(5,2)=10；约分得 2/5！", size=17.5, bold=True, color=C.TEXT, leading=1.28)
    C.add_callout(s, "s34-call", 64, 600, 1152, 54, "注意 [1, 1] 特判后，下一次移动仍从上一次真正的 [l, r] = [3, 5] 继续出发！", tone="sky", size=18.5)
    M.save_slide(s, 34, "p1494_trace")


def _s35_p1494_code_end() -> None:
    M.add_code_slide(
        35, "03 · P1494 代码", "小 Z 的袜子 (收尾)：约分与还原输出", "p1494_code_6",
        M.P1494_CODE, "p1494.cpp", 73, 82, [74, 75, 76, 77],
        "约分输出要点",
        ["len = r - l + 1 必须开 ll", "den = len * (len - 1) / 2", "g = myGcd(cur, den) 后同除 g"],
        "拓展思考",
        "把 cur += cnt 改成 cur += 2*cnt + 1 就立刻变成洛谷 P2709《小 B 的询问》（cnt 平方和）！",
        "写完一份莫队模板，几乎所有离线区间计数题都能改 3 行秒切！", "violet",
    )


def _s36_mo_variants() -> None:
    s = M.make_slide(36, "03 · 莫队家族", "遇到新限制怎么办？莫队三大进化分支")
    headers = ["变体", "应对难题", "核心改动", "块长与复杂度"]
    rows = [
        ["普通莫队", "无修改 + 增删 O(1)", "左分块 + 右奇偶排序", "B=n/√q, O(n√q)"],
        ["回滚莫队", "只能增、不能删（如 max）", "右只增，左每问完撤销", "B=√n, O(n√q)"],
        ["带修莫队", "支持单点修改", "加时间维 t，三维排序", "B=n^{2/3}, O(n^{5/3})"],
        ["树上莫队", "树上路径离线查询", "括号欧拉序拍平到数组", "同普通莫队"],
    ]
    with s.group("s36-tbl", bounds=Rect(64, 158, 1152, 310)) as g:
        C.add_table_in(g, 64, 158, 1152, 296, headers, rows, [210, 320, 342, 280], header_size=19.0, cell_size=18.0)
    with s.group("s36-box", bounds=Rect(64, 486, 1152, 94)) as g:
        C.add_card_in(g, 64, 486, 1152, 92, tone="amber", radius=14)
        C.add_rich_text_in(g, 92, 504, 1096, "为什么很多题“删除”很痛苦？", size=19.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 536, 1096, "比如维护区间“最大值 / 最远同色距离”：新增一个元素只需 take max，删掉它却不知道次大值是谁！", size=17.5, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s36-call", 64, 600, 1152, 54, "下一部分 Part 4：用“快照回滚”彻底消灭删除操作 —— 回滚莫队！", tone="amber", size=18.5)
    M.save_slide(s, 36, "mo_variants")


def build_part3() -> None:
    _s23_mo_intuition()
    _s24_mo_snake()
    _s25_mo_proof()
    _s26_expand_before_shrink()
    _s27_p1494_stmt()
    _s28_p1494_delta()
    _s29_to_s33_code()
    _s34_p1494_tail_and_trace()
    _s35_p1494_code_end()
    _s36_mo_variants()
