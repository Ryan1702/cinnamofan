"""Part 2 (slides 13-22): Manacher's algorithm, sentinel trick & Luogu P3805."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part2() -> None:
    s1 = M.make_slide(13, "02 · Manacher", "奇偶回文统一大法：插 '#' + 首尾哨兵 '^' 与 '$'")
    with s1.group("s13-top", bounds=Rect(64, 158, 1152, 232)) as g:
        C.add_card_in(g, 64, 158, 1152, 232, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 180, 1096, "原偶回文 \"abba\"（没有中心字符！）→ 改造后变成奇回文 \" ^ # a # b # b # a # $ \"", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        mchars = list("^#a#b#b#a#$")
        for i, ch in enumerate(mchars):
            cx = 104 + i * 98
            is_sent = ch in ("^", "$")
            is_mid = i == 5
            fill = "#FDF0F6" if is_sent else ("#FFFBEB" if is_mid else ("#EBF4FF" if ch != "#" else "#F8FBFF"))
            bdr = C.TONES["pink"]["strong"] if is_sent else (C.TONES["amber"]["strong"] if is_mid else (C.PRIMARY if ch != "#" else C.CARD_BORDER))
            g.rect(cx, 228, 76, 58, fill=fill, stroke=bdr, stroke_width=2.2 if (is_sent or is_mid) else 1.4, rx=10)
            C.add_rich_text_in(g, cx, 244, 76, ch, size=22.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, 296, 76, str(i), size=14.0, color=C.TEXT_MUTED, align="center", leading=1.0)
        C.add_chip_in(g, 488, 330, 304, 34, "中心 i = 5 ('#')，半径 d[5] = 5", tone="amber", size=15.5)
    with s1.group("s13-bot", bounds=Rect(64, 414, 1152, 164)) as g:
        C.add_card_in(g, 64, 414, 562, 162, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 434, 506, "为什么原回文长度刚好等于 d[i] - 1？", size=18.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 92, 470, 506, "新串回文总长 = 2d[i] - 1，其中一半以上是 '#'。\n去掉 '#' 后原串真实字符数恰为 d[i] - 1！", size=16.5, color=C.TEXT, leading=1.45)
        C.add_card_in(g, 654, 414, 562, 162, tone="pink", radius=14)
        C.add_rich_text_in(g, 682, 434, 506, "首尾哨兵 '^' 和 '$' 的妙用", size=18.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 470, 506, "因为 '^' != '$' 且都不出现在原串中，\nwhile 扩到边界自然停止，彻底免写下标判界！", size=16.5, color=C.TEXT, leading=1.45)
    C.add_callout(s1, "s13-call", 64, 600, 1152, 54, "奇回文以字母为中心，偶回文以 '#' 为中心 —— 一套代码通吃所有回文！", tone="mint", size=18.5)
    M.save_slide(s1, 13, "manacher_sentinel")

    s2 = M.make_slide(14, "02 · 镜像对称", "已知最右回文 [2mid - r, r]：镜像点 j = 2*mid - i")
    with s2.group("s14-diag", bounds=Rect(64, 158, 1152, 240)) as g:
        C.add_card_in(g, 64, 158, 1152, 240, tone="white", radius=16, accent_top=C.PRIMARY)
        g.rect(140, 224, 1000, 56, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=2.2, rx=12)
        C.add_chip_in(g, 116, 294, 150, 30, "L = 2mid - r", tone="slate", size=14.5)
        C.add_chip_in(g, 586, 294, 108, 30, "mid", tone="amber", size=15.0)
        C.add_chip_in(g, 1054, 294, 108, 30, "r (开)", tone="pink", size=14.5)
        g.circle(380, 252, 18, fill="#ECFDF5", stroke=C.TONES["mint"]["strong"], stroke_width=2.4)
        C.add_rich_text_in(g, 362, 240, 36, "j", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        g.circle(640, 252, 18, fill="#FFFBEB", stroke=C.TONES["amber"]["strong"], stroke_width=2.4)
        C.add_rich_text_in(g, 622, 240, 36, "m", size=17.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        g.circle(900, 252, 18, fill="#F5F3FF", stroke=C.TONES["violet"]["strong"], stroke_width=2.4)
        C.add_rich_text_in(g, 882, 240, 36, "i", size=17.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        g.path("M 380 230 Q 640 166 900 230", fill="none", stroke=C.PRIMARY, stroke_width=2.4, dash="5,4", marker_end="arrow", marker_size="med")
        C.add_chip_in(g, 534, 174, 212, 28, "镜像 j = 2 * mid - i", tone="sky", size=14.5)
        C.add_rich_text_in(g, 92, 344, 1096, "因为整段关于 mid 左右完全对称，所以以 i 为中心的回文至少可以复制镜像点 j 的半径，但不能越过 r！", size=17.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_formula(s2, "s14-f1", r"d[i] = \begin{cases} \min(d[2 \cdot \mathrm{mid} - i],\; r - i), & i < r \\ 1, & i \ge r \end{cases}", 64, 418, 1152, 108, size=24.0, color=C.TEXT)
    with s2.group("s14-tip", bounds=Rect(64, 536, 1152, 48)) as g:
        C.add_card_in(g, 64, 536, 1152, 46, tone="mint", radius=10)
        C.add_rich_text_in(g, 92, 549, 1096, "开区间提醒：这里 r = mid + d[mid] 是第一个“不匹配位置”，所以距离上限写 r - i（不加 1）！", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s2, "s14-call", 64, 600, 1152, 54, "背熟 d[i] = min(d[2 * mid - i], r - i)，10 秒手撕 1.1 × 10^{7} 级最长回文！", tone="mint", size=18.5)
    M.save_slide(s2, 14, "manacher_mirror")

    M.add_dual_code_slide(
        15, "02 · P3805 代码", "Manacher (1/2)：插入 '#' 与首尾哨兵", "p3805_c1",
        M.P3805_CODE, "p3805.cpp", 1, 10, [5, 6, 9], 11, 18, [11, 12, 15, 16, 18],
        "原串长 1.1×10^{7}，插入 '#' 后开 2 倍空间 + 10；首尾放不同哨兵 '^' 与 '$'！", "sky",
    )
    M.add_code_slide(
        16, "02 · P3805 代码", "Manacher (2/2)：镜像复用与核心循环", "p3805_c2",
        M.P3805_CODE, "p3805.cpp", 21, 36, [23, 25, 26, 29, 33],
        "极简 16 行算法本体",
        ["i < r 时 min(d[2 * mid - i], r - i)", "i >= r 时保底半径 d[i] = 1（自身字符）", "while 往两边扩直到撞到不同字符或哨兵", "ans = max(ans, d[i] - 1) 还原真实长度"],
        "复杂度保证",
        "每次 while 匹配成功必让 r 右移 1，全程 r 只增不减，严格 O(n)！",
        "完整 AC 代码仅 37 行，堪称字符串算法最优雅模板！", "mint",
    )

    s3 = M.make_slide(17, "02 · 样例手推", "Manacher 跟踪：\"abba\" → 插入 # 与首尾哨兵")
    headers = ["i", "t[i]", "d[i] 初始", "最终 d[i]", "对应原回文", "更新 (mid, r)"]
    rows = [
        ["1", "#", "1", "1", "空", "(1, 2)"],
        ["2", "a", "1", "2", "\"a\" (长 1)", "(2, 4)"],
        ["4", "b", "1", "2", "\"b\" (长 1)", "(4, 6)"],
        ["5", "#", "1", "5", "\"abba\" (长 4)", "(5, 10)"],
        ["6", "b", "min(d[4],4)=2", "2", "\"b\" (长 1)", "(5, 10)"],
    ]
    with s3.group("s17-tbl", bounds=Rect(64, 160, 1152, 336)) as g:
        C.add_table_in(g, 64, 160, 1152, 326, headers, rows, [72, 90, 210, 150, 280, 350], header_size=18.0, cell_size=17.0, row_tones=["slate", "sky", "white", "mint", "amber"])
    with s3.group("s17-box", bounds=Rect(64, 512, 1152, 68)) as g:
        C.add_card_in(g, 64, 512, 1152, 66, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 532, 1096, "看 i = 6：对称点是 2*5 - 6 = 4，直接复用 d[4] = 2，最终答案 max(d[i] - 1) = 4！", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
    C.add_callout(s3, "s17-call", 64, 600, 1152, 54, "小拓展：本质不同的回文子串最多只有 n 个，因为每次只有 r 右移才产生新回文！", tone="sky", size=18.5)
    M.save_slide(s3, 17, "manacher_trace")

    # Slides 18-21: extra intuition on Manacher bounds + transition to ACAM
    s4 = M.make_slide(18, "02 · 常用推导", "怎么用 d[i] 判断原串子串 [L, R] 是不是回文？")
    C.add_formula(s4, "s18-f1", r"\mathrm{center}(L, R) = L + R + 1, \quad \mathrm{isPal}(L, R) \iff d[L + R + 1] - 1 \ge R - L + 1", 64, 170, 1152, 108, size=22.0, color=C.TEXT)
    with s4.group("s18-cards", bounds=Rect(64, 304, 1152, 268)) as g:
        C.add_card_in(g, 64, 304, 562, 266, tone="sky", radius=16)
        C.add_rich_text_in(g, 92, 326, 506, "举例验证：\"abba\" 中 [0, 3] 是 \"abba\"", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 92, 368, 506, "L = 0, R = 3 → 新串下标 2L+2=2, 2R+2=8\n中心 = (2 + 8) / 2 = 5（恰好是中间 '#'）\nL + R + 1 = 4（0-indexed 下对应 t[5]）\nd[5] - 1 = 4 >= 3 - 0 + 1 = 4 → 是回文！", size=17.0, color=C.TEXT, leading=1.5)
        C.add_card_in(g, 654, 304, 562, 266, tone="violet", radius=16)
        C.add_rich_text_in(g, 682, 326, 506, "Manacher 还能做什么？", size=19.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 682, 368, 506, [
            "O(1) 判定任意子串 [L, R] 是否回文",
            "统计回文子串总个数：sum(d[i] / 2)",
            "配合差分数组求每个位置开头/结尾最长回文",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=12)
    C.add_callout(s4, "s18-call", 64, 600, 1152, 54, "记清楚你的原串是 0-indexed 还是 1-indexed，公式差 1 手算一个 \"a\" 立刻验证！", tone="amber", size=18.5)
    M.save_slide(s4, 18, "manacher_query")

    s5 = M.make_slide(19, "02 · 复杂证明", "Manacher 时间复杂度严格 O(n) 证明")
    rows = [
        ("1", "新串长度线性放大", r"n_{\mathrm{new}} = 2n + 1", "sky"),
        ("2", "while 成功必使 r 严格加 1", r"i + d[i] > r \implies r \leftarrow r + 1", "mint"),
        ("3", "r 从 0 单调递增到 2n + 2", r"N_{\mathrm{succ}} \le 2n + 2", "violet"),
        ("4", "每个中心 while 失败恰好 1 次", r"T_{\mathrm{total}} \le 4n + 3 = O(n)", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s5.group(f"s19-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s5, f"s19-f{idx}", tex, 504, ry + 2, 692, 72, size=20.0, color=C.TEXT, align="center")
    C.add_callout(s5, "s19-call", 64, 600, 1152, 54, "虽然代码里有个 while，但它是“用完即弃”的均摊推进，绝不会二次方！", tone="mint", size=18.5)
    M.save_slide(s5, 19, "manacher_proof")

    s6 = M.make_slide(20, "02 · 避坑提示", "Manacher 考场三大高频低级错误")
    cards = [
        ("1", "数组只开 1 倍 Maxn", "pink", "插入 '#' 后长度翻倍为 2n + 3！\n开小直接 RE / 写爆相邻内存。"),
        ("2", "忘了首尾放不同哨兵", "amber", "若首尾都是 '#' 或都是 '\\0'，\nwhile 会一路相等冲出数组边界！"),
        ("3", "i + d[i] > r 写成 >=", "sky", "严格 > r 时才刷新 mid 和 r；\n并且输出的是 d[i] - 1 而非 d[i]！"),
    ]
    for i, (num, tit, tn, txt) in enumerate(cards):
        cx = 64 + i * 392
        with s6.group(f"s20-c{i}", bounds=Rect(cx, 178, 368, 364)) as g:
            by = M.card_with_badge(g, cx, 178, 368, 364, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.5)
            C.add_rich_text_in(g, cx + 24, by + 20, 320, txt, size=18.0, color=C.TEXT, leading=1.55)
            C.add_chip_in(g, cx + 24, 480, 320, 34, "交题前 5 秒必查！", tone=tn, size=15.0)
    C.add_callout(s6, "s20-call", 64, 600, 1152, 54, "只要记住“2 倍空间 + 不同哨兵 + d[i] - 1”，Manacher 稳如泰山！", tone="amber", size=18.5)
    M.save_slide(s6, 20, "manacher_pitfalls")

    s7 = M.make_slide(21, "02 · 本质对比", "从“单模式串”迈向“多模式串”：AC 自动机！")
    with s7.group("s21-main", bounds=Rect(64, 174, 1152, 384)) as g:
        by = M.card_with_badge(g, 64, 174, 530, 380, "1", "KMP：只有 1 个模式串", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, by + 16, 474, [
            "结构：一条直线（单串）",
            "失配指针：next[i] 指向最长真 border",
            "如果有 10^{5} 个模式串，跑 10^{5} 遍 KMP？",
            "总时间 O(k · |T|) —— 直接 TLE 爆炸！",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_arrow_in(g, 604, 364, 676, 364, color=C.TONES["violet"]["strong"], width=3.2)
        by = M.card_with_badge(g, 686, 174, 530, 380, "2", "AC 自动机：同时匹配 10^{5} 个串！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 714, by + 16, 474, [
            "结构：把所有模式串插进一棵 Trie！",
            "失配指针：fail[u] 指向最长的后缀节点",
            "补全缺失边，把 Trie 变成自动机（Trie 图）",
            "文本串只扫 1 遍 → 总时间 O(sum|s| + |T|)！",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
    C.add_callout(s7, "s21-call", 64, 600, 1152, 54, "一句话秒懂 AC 自动机：ACAM = Trie（存词典） + KMP（fail 失配跳棋）！", tone="violet", size=18.5)
    M.save_slide(s7, 21, "bridge_to_acam")

    s8 = M.make_slide(22, "03 · AC 自动机", "AC 自动机构建全过程：三步把词典变成跳棋网")
    steps = [
        ("1", "建 Trie 树", "sky", "把所有模式串依次 insert\n记录 endNode[id] = u\n（支持重复模式串！）"),
        ("2", "BFS 建 fail / Trie 图", "mint", "按深度 BFS 逐层算 fail\n有儿子：连 fail[son]=ch[fail[u]][c]\n无儿子：补虚拟边 ch[u][c]=ch[fail[u]][c]"),
        ("3", "文本扫描 + fail 树汇总", "violet", "扫文本串只执行 cnt[u]++\n绝不暴力跳 fail！\n最后沿 fail 树拓扑序自底向上汇总"),
    ]
    for i, (num, tit, tn, txt) in enumerate(steps):
        cx = 64 + i * 392
        with s8.group(f"s22-s{i}", bounds=Rect(cx, 174, 368, 376)) as g:
            by = M.card_with_badge(g, cx, 174, 368, 376, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, cx + 22, by + 18, 324, txt, size=17.5, color=C.TEXT, leading=1.55)
            C.add_chip_in(g, cx + 22, 488, 324, 34, f"第 {num} 步：严格线性！", tone=tn, size=15.0)
    C.add_callout(s8, "s22-call", 64, 600, 1152, 54, "为什么必须按 BFS 算 fail？因为算儿子 fail 时需要父亲的 fail 已经算完！", tone="sky", size=18.5)
    M.save_slide(s8, 22, "acam_overview")
