"""Part 4 (slides 37-48): Rollback Mo (P5906), Mo with updates, comparison & pitfalls."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s37_rollback_idea() -> None:
    s = M.make_slide(37, "04 · 回滚莫队", "不删除莫队：右端点只增不删，左端点临时扩完回滚！")
    with s.group("s37-diag", bounds=Rect(64, 154, 1152, 260)) as g:
        C.add_card_in(g, 64, 154, 1152, 260, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "处理左端点同属第 k 块（右边界 br）的所有询问（已按 r 升序）", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        # Number line with block k
        g.rect(120, 232, 340, 62, fill="#FFFBEB", stroke=C.TONES["amber"]["strong"], stroke_width=2.2, rx=10)
        C.add_rich_text_in(g, 120, 250, 340, "第 k 块 [bl, br]", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        g.rect(468, 232, 620, 62, fill="#ECFDF5", stroke=C.TONES["mint"]["strong"], stroke_width=2.2, rx=10)
        C.add_rich_text_in(g, 468, 250, 620, "右侧区域 [br + 1, r]（单调右扩，绝不删除）", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        # Left temp expand arrow & rollback arrow
        C.add_arrow_in(g, 456, 326, 236, 326, color=C.TONES["amber"]["strong"], width=2.8)
        C.add_chip_in(g, 252, 340, 200, 28, "① 临时向左扩到 ql", tone="amber", size=14.5)
        g.path("M 236 312 Q 346 284 456 312", fill="none", stroke=C.TONES["pink"]["strong"], stroke_width=2.4, dash="5,4", marker_end="arrow", marker_size="med")
        C.add_chip_in(g, 252, 374, 200, 28, "③ 回滚到 br 快照", tone="pink", size=14.5)
        # Right monotonic arrow
        C.add_arrow_in(g, 476, 326, 980, 326, color=C.TONES["mint"]["strong"], width=3.0)
        C.add_chip_in(g, 600, 344, 260, 30, "② r 持续右移，保存 save = cur", tone="mint", size=15.0)
    with s.group("s37-3", bounds=Rect(64, 434, 1152, 146)) as g:
        cards = [
            ("1", "同块查询", "slate", "ql, qr 同在第 k 块\n直接 O(B) 暴力求解后清空"),
            ("2", "右端点持久推进", "mint", "因为 r 升序，右侧只加不删\n每次增量永久留在 mn/mx 中"),
            ("3", "左端点即用即撤", "amber", "用 tmpMx 临时记左段最远位置\n答完立刻清 tmpMx，恢复 save"),
        ]
        for i, (num, tit, tn, txt) in enumerate(cards):
            cx = 64 + i * 392
            by = M.card_with_badge(g, cx, 434, 368, 146, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_rich_text_in(g, cx + 22, by - 4, 324, txt, size=16.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s37-call", 64, 600, 1152, 54, "回滚莫队禁止使用奇偶排序！同一块内必须保证 r 严格升序！", tone="pink", size=18.5)
    M.save_slide(s, 37, "rollback_idea")


def _s38_p5906_stmt() -> None:
    s = M.make_slide(38, "04 · 母题 P5906", "洛谷 P5906《回滚莫队》：区间最远同色距离")
    with s.group("s38-stmt", bounds=Rect(64, 154, 1152, 174)) as g:
        C.add_card_in(g, 64, 154, 1152, 172, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "题意精简（n, m <= 2 × 10^{5}）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 208, 1096, [
            "给定序列 a[1..n]（值域可达 10^{9}，必须先离散化！）",
            "每次查询 [l, r]：找到两个下标 i, j in [l, r] 满足 a[i] = a[j]，使 j - i 最大",
            "若区间内所有元素互不相同，答案为 0",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=8)
    with s.group("s38-ex", bounds=Rect(64, 348, 1152, 232)) as g:
        C.add_card_in(g, 64, 348, 1152, 232, tone="white", radius=16, accent_top=C.TONES["sky"]["strong"])
        C.add_rich_text_in(g, 92, 368, 1096, "示例：a = [1, 2, 1, 3, 2, 1, 3]，查询 [1, 6]", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        vals = ["1", "2", "1", "3", "2", "1", "3"]
        for i, v in enumerate(vals, start=1):
            cx = 160 + (i - 1) * 140
            hi = i in (1, 6)
            g.rect(cx, 412, 110, 58, fill="#EBF4FF" if hi else ("#F8FBFF" if i <= 6 else "#F1F5F9"), stroke=C.PRIMARY if hi else C.CARD_BORDER, stroke_width=2.6 if hi else 1.2, rx=10)
            C.add_rich_text_in(g, cx, 428, 110, v, size=20.0, bold=True, color=C.PRIMARY_DARK if hi else C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, 476, 110, f"i={i}", size=14.5, color=C.TEXT_MUTED, align="center", leading=1.0)
        g.path("M 215 502 Q 565 558 915 502", fill="none", stroke=C.PRIMARY, stroke_width=2.8, marker_end="arrow", marker_size="lg")
        C.add_chip_in(g, 480, 526, 170, 30, "距离 6 - 1 = 5", tone="sky", size=15.5)
    C.add_callout(s, "s38-call", 64, 600, 1152, 54, "为什么普通莫队不行？因为删除某个最右的 1 时，不知道次右的 1 在哪！", tone="amber", size=18.5)
    M.save_slide(s, 38, "p5906_stmt")


def _s39_to_s43_code() -> None:
    M.add_dual_code_slide(
        39, "04 · P5906 代码", "回滚莫队 (1/5)：数据结构与升序比较", "p5906_code_1",
        M.P5906_CODE, "p5906.cpp", 1, 9, [6, 7, 8], 10, 18, [16, 17],
        "mn/mx 只存右侧持久区；rec/top 换块精准清零（严禁 memset）；同一块严格 x.r < y.r！", "sky",
    )
    M.add_code_slide(
        40, "04 · P5906 代码", "回滚莫队 (2/5)：同块暴力函数 brute()", "p5906_code_2",
        M.P5906_CODE, "p5906.cpp", 19, 32, [25, 26, 27, 30],
        "同块 O(B) 轻松求解",
        ["第一次遇到 v 时记下最左位置 tmpMn[v]", "每次更新 ret = max(ret, i - tmpMn[v])", "函数结束前把碰过的位置全清零"],
        "复杂度核对",
        "每次同块查询长度 <= B，m 次查询总耗时 <= O(mB)。",
        "暴力函数退出前一定顺手清零 tmpMn，保证下一问干净！", "mint",
    )
    M.add_dual_code_slide(
        41, "04 · P5906 代码", "回滚莫队 (3/5)：块初始化与同块分流", "p5906_code_3",
        M.P5906_CODE, "p5906.cpp", 33, 41, [38, 39, 40], 42, 50, [44, 46, 47],
        "每进新块设 r = br、cur = 0、top = 0；ql/qr 同块直接 brute() 并 continue！", "violet",
    )
    M.add_code_slide(
        42, "04 · P5906 代码", "回滚莫队 (4/5)：右扩、左临时扩与精准回滚", "p5906_code_4",
        M.P5906_CODE, "p5906.cpp", 51, 66, [55, 57, 60, 61],
        "最核心的 16 行",
        ["右扩时首次出现 v 记入 rec[++top] = v", "右扩同时更新 mn[v], mx[v], cur", "用 save = cur 拍照存下右侧答案"],
        "左右如何拼接？",
        "左段元素 j 倒序扫 br..ql：若右侧有 v，距离为 mx[v] - j；否则为 tmpMx[v] - j！",
        "倒序扫 j = br..ql：先遇到的是右侧更大的位置，tmpMx[v] 天然最右！", "amber",
    )
    M.add_dual_code_slide(
        43, "04 · P5906 代码", "回滚莫队 (5/5)：左段回滚、清空与离散化主函数", "p5906_code_5",
        M.P5906_CODE, "p5906.cpp", 67, 81, [70, 72, 74, 78], 84, 97, [89, 95, 96, 97],
        "第 98–111 行读入询问、按 cmp 排序、调用 solve() 并输出答案，完整程序零压缩！", "mint",
    )


def _s44_p5906_tail_and_trace() -> None:
    s = M.make_slide(44, "04 · 样例手推", "P5906 回滚全流程跟踪：a = [1, 2, 1, 3, 2, 1, 3], B = 3")
    headers = ["阶段", "询问", "右持久区 [4, r]", "左临时区 [ql, 3]", "save 结果", "回滚动作"]
    rows = [
        ["块 1 初始化", "—", "空 (r = 3, cur = 0)", "空", "—", "top = 0"],
        ["第 1 问", "[1, 3]", "同块！", "brute(1, 3) → 2", "ans = 2", "清 tmpMn"],
        ["第 2 问", "[2, 4]", "r=4: {3: [4,4]}, cur=0", "j=3..2: 无匹配", "ans = 0", "清 tmpMx"],
        ["第 3 问", "[1, 6]", "r=6: {1:[6,6], 2:[5,5], 3:[4,4]}", "j=3..1: v=1 得 6-1=5", "ans = 5", "清 tmpMx"],
        ["块 1 结束", "—", "按 rec 清零 mn/mx", "—", "—", "准备进块 2"],
    ]
    with s.group("s44-tbl", bounds=Rect(64, 158, 1152, 342)) as g:
        C.add_table_in(g, 64, 158, 1152, 330, headers, rows, [140, 110, 310, 260, 152, 180], header_size=18.0, cell_size=16.5, row_tones=["slate", "amber", "sky", "mint", "violet"])
    with s.group("s44-box", bounds=Rect(64, 514, 1152, 68)) as g:
        C.add_card_in(g, 64, 514, 1152, 66, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 534, 1096, "关键体会：第 3 问 [1, 6] 直接复用了第 2 问的右指针 r = 4，没有回头重算，只补扫了 5 和 6！", size=17.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
    C.add_callout(s, "s44-call", 64, 600, 1152, 54, "回滚莫队不仅支持“max”，还支持“只增不删”的任何信息（如区间 MEX 也可做）！", tone="sky", size=18.5)
    M.save_slide(s, 44, "p5906_trace")


def _s45_mo_with_updates() -> None:
    s = M.make_slide(45, "04 · 带修莫队", "带单点修改怎么办？加一维时间 t 变三维莫队！")
    with s.group("s45-top", bounds=Rect(64, 154, 1152, 238)) as g:
        C.add_card_in(g, 64, 154, 1152, 238, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "每个询问扩展为三元组 (l, r, t)：第 t 次修改之后的 [l, r] 状态", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        # 3 pointer tracks
        tracks = [
            ("l 指针", "按 bel[l] 升序", "sky"),
            ("r 指针", "按 bel[r] 升序", "mint"),
            ("t 时间轴", "按 t 升序（可执行/撤销修改）", "violet"),
        ]
        for i, (nm, desc, tn) in enumerate(tracks):
            yy = 222 + i * 52
            C.add_chip_in(g, 110, yy, 160, 36, nm, tone=tn, size=16.5)
            C.add_arrow_in(g, 286, yy + 18, 690, yy + 18, color=C.TONES[tn]["strong"], width=2.6)
            C.add_rich_text_in(g, 718, yy + 6, 460, desc, size=17.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
    C.add_formula(s, "s45-f1", r"B = n^{2/3} \implies T = O\!\left(n B + \frac{n^{3}}{B^{2}}\right) = O\!\left(n^{5/3}\right)", 64, 412, 1152, 86, size=24.0, color=C.TONES["violet"]["text"])
    with s.group("s45-tip", bounds=Rect(64, 514, 1152, 68)) as g:
        C.add_card_in(g, 64, 514, 1152, 66, tone="white", radius=14, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 534, 1096, "执行修改的小绝招：swap(a[pos], mod[t].val) —— 下次撤销再 swap 回来，写 1 个函数正反通用！", size=17.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s45-call", 64, 600, 1152, 54, "记忆锚点：普通莫队 B = n^{1/2} 复杂度 n^{3/2}；带修莫队 B = n^{2/3} 复杂度 n^{5/3}！", tone="violet", size=18.5)
    M.save_slide(s, 45, "mo_with_updates")


def _s46_compare_table() -> None:
    s = M.make_slide(46, "04 · 选型总表", "五大概根号利器横向选型对比")
    headers = ["算法", "支持修改？", "是否离线？", "典型复杂度", "经典适用题"]
    rows = [
        ["普通分块", "支持（区间）", "在线", "O(n sqrt(n))", "区间加/求和/排名"],
        ["根号分治", "支持（单点）", "在线", "O(n sqrt(n))", "P3396 哈希冲突"],
        ["普通莫队", "不支持", "离线", "O(n sqrt(q))", "P1494 / P2709"],
        ["回滚莫队", "不支持", "离线", "O(n sqrt(q))", "P5906 最远距离"],
        ["带修莫队", "支持（单点）", "离线", "O(n^{5/3})", "数颜色带修改"],
    ]
    with s.group("s46-tbl", bounds=Rect(64, 158, 1152, 344)) as g:
        C.add_table_in(g, 64, 158, 1152, 330, headers, rows, [210, 210, 170, 240, 322], header_size=19.0, cell_size=18.0)
    with s.group("s46-tip", bounds=Rect(64, 518, 1152, 64)) as g:
        C.add_card_in(g, 64, 518, 1152, 62, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 536, 1096, "考场决策链：强制在线 → 分块 / 根号分治；可离线无修改 → 莫队（难删除则用回滚）；可离线带单修 → 带修莫队！", size=17.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
    C.add_callout(s, "s46-call", 64, 600, 1152, 54, "别盲目上数据结构：n <= 10^{5} 且 2s 时限，优雅的根号往往比树套树好写 5 倍！", tone="mint", size=18.5)
    M.save_slide(s, 46, "compare_table")


def _s47_pitfalls() -> None:
    s1 = M.make_slide(47, "04 · 避坑清单", "根号家族高频陷阱 (1/2)：分块与普通莫队")
    p1 = [
        ("1", "分块漏判同块", "bl == br 时走跨块代码", "a[i] 重复修改两遍", "开头先判 if (bl == br)", "做完即 return"),
        ("2", "莫队先缩后扩", "先 while (l < ql) del()", "区间交叉 cnt 变负数", "add(--l), add(++r) 在前", "先扩后缩记牢"),
    ]
    with s1.group("s47-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, title, reason, bad, good, tip) in enumerate(p1):
            cols = [
                ("触发原因", reason, "slate"),
                ("错误写法", bad, "pink"),
                ("正确写法", good, "mint"),
                ("自检口诀", tip, "amber"),
            ]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, title, cols)
    C.add_callout(s1, "s47-call", 64, 600, 1152, 54, "分块先判同块，莫队先扩后缩 —— 两条铁律帮你拦下 80% 莫名其妙的 WA！", tone="amber", size=18.5)
    M.save_slide(s1, 47, "pitfalls_1")

    s2 = M.make_slide(48, "04 · 避坑清单", "根号家族高频陷阱 (2/2)：回滚与带修莫队")
    p2 = [
        ("3", "回滚误用奇偶排序", "奇偶排序混进回滚莫队", "r 非单调导致漏删元素", "同一块内严格 x.r < y.r", "换块 rec 精准清零"),
        ("4", "带修块长错写 sqrt", "带修莫队仍用 B = sqrt(n)", "复杂度直接飙到 O(n^{2})", "设 B = pow(n, 2.0 / 3.0)", "t 轴别忘 swap 回滚"),
    ]
    with s2.group("s48-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, title, reason, bad, good, tip) in enumerate(p2):
            cols = [
                ("触发原因", reason, "slate"),
                ("错误写法", bad, "pink"),
                ("正确写法", good, "mint"),
                ("自检口诀", tip, "amber"),
            ]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, title, cols)
    C.add_callout(s2, "s48-call", 64, 600, 1152, 54, "交题前 10 秒速查：long long、B >= 1、同块特判、先扩后缩、rec 清零！", tone="amber", size=18.5)
    M.save_slide(s2, 48, "pitfalls_2")


def _s49_summary() -> None:
    s = M.make_slide(49, "04 · 本讲总结", "第 56 讲核心收获与下一讲预告")
    cards = [
        ("1", "分块：数组上的懒标记", "sky", ["三数组 bel / L / R，最后一块取 min(n, kB)", "散块暴力 + 整块 tag，B = sqrt(n) 最优", "真实值永远等于 a[i] + tag[bel[i]]"]),
        ("2", "根号分治：按阈值切两半", "mint", ["小参数预处理查表，大参数直接暴力枚举", "总和受限问题中，大对象个数不超过 sqrt", "母题 P3396 空间 O(n)，时间 O((n+m)√n)"]),
        ("3", "莫队：离线游走的艺术", "violet", ["普通莫队：奇偶排序 + 先扩后缩 + 约分", "回滚莫队：r 只增不删 + 左段快照回滚", "带修莫队：加时间轴 t，B = n^{2/3}"]),
        ("4", "下一讲：第 57 讲预告", "amber", ["CDQ 分治与整体二分（高维偏序降维！）", "把三维偏序 (a, b, c) 拍扁成归并 + BIT", "把 Q 个独立二分答案合并成一次分治"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s.group(f"s49-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
    C.add_callout(s, "s49-call", 64, 600, 1152, 54, "课后推荐独立 AC：洛谷 P3396 → P1494 → P2709 → P5906（四连必过！）", tone="mint", size=18.5)
    M.save_slide(s, 49, "summary")


def build_part4() -> None:
    _s37_rollback_idea()
    _s38_p5906_stmt()
    _s39_to_s43_code()
    _s44_p5906_tail_and_trace()
    _s45_mo_with_updates()
    _s46_compare_table()
    _s47_pitfalls()
    _s49_summary()
