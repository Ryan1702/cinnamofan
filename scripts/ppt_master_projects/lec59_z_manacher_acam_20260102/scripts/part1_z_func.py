"""Part 1 (slides 01-12): Z function (extended KMP), Z-Box 2 cases, proof & P5410."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 59 讲",
        title_lines=["扩展 KMP、Manacher", "与 AC 自动机"],
        title_size=46.0,
        subtitle_en="Z-Function, Manacher & Aho-Corasick Automaton",
        intro="三大 O(n) 线性字符串神器：用最右边界盒复用历史匹配，用 fail 树把多模式串织成跳棋网！",
        tags=[("Z 函数 Z-Box", "sky"), ("Manacher 回文", "mint"), ("AC 自动机拓扑", "violet")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "“最右边界盒 [l, r]”一招通吃双线性算法", size=19.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_card_in(g, 766, 198, 420, 112, tone="sky", radius=14)
        C.add_rich_text_in(g, 784, 214, 384, "Z 函数（s = abacaba）", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        chars = list("abacaba")
        zs = ["7", "0", "1", "0", "3", "0", "1"]
        for i, (ch, zv) in enumerate(zip(chars, zs)):
            cx = 786 + i * 55
            hi = i >= 4
            g.rect(cx, 246, 46, 32, fill="#FFFFFF", stroke=C.PRIMARY if hi else C.CARD_BORDER, stroke_width=2.0 if hi else 1.2, rx=6)
            C.add_rich_text_in(g, cx, 252, 46, ch, size=15.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, 284, 46, f"z={zv}", size=13.5, bold=hi, color=C.PRIMARY_DARK if hi else C.TEXT_MUTED, align="center", leading=1.0)
        C.add_card_in(g, 766, 330, 420, 108, tone="mint", radius=14)
        C.add_rich_text_in(g, 784, 346, 384, "Manacher 统一奇偶回文", size=17.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        mchars = list("^#a#b#b#a#$")
        for i, ch in enumerate(mchars):
            cx = 774 + i * 37
            hi = ch in ("a", "b")
            g.rect(cx, 380, 32, 36, fill="#FFFFFF" if hi else "#ECFDF5", stroke=C.TONES["mint"]["strong"] if hi else C.CARD_BORDER, stroke_width=1.6, rx=6)
            C.add_rich_text_in(g, cx, 388, 32, ch, size=15.0, bold=hi, color=C.TONES["mint"]["text"] if hi else C.TEXT_MUTED, align="center", leading=1.0)
        C.add_card_in(g, 766, 458, 420, 112, tone="violet", radius=14)
        C.add_rich_text_in(g, 784, 476, 384, "AC 自动机：Trie + fail 树拓扑汇总", size=17.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 784, 512, 384, "文本串只扫一遍！绝不暴力跳 fail！\n拓扑序自底向上累加出现次数，稳稳 O(n)！", size=15.5, color=C.TEXT, align="center", leading=1.42)
    M.save_slide(s, 1, "cover")


def _s02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "三大线性字符串神器全景路线")
    cards = [
        ("1", "扩展 KMP（Z 函数）", "sky", ["z[i] = 后缀 i 与整个串的 LCP", "Z-Box [l, r] 两种继承情况图解", "均摊 O(n) 证明：r 只右移不回头", "母题：洛谷 P5410 完整代码"]),
        ("2", "Manacher 最长回文", "mint", ["插入 # 与哨兵 ^/$ 统一奇偶", "镜像点 j = 2*mid - i 对称复用", "d[i] - 1 恰等于原串最长回文长", "母题：洛谷 P3805 完整代码"]),
        ("3", "AC 自动机（多模式）", "violet", ["Trie + BFS 构建失配指针 fail", "补全缺失边变成 Trie 图", "aaa... 退化 O(n^{2}) 陷阱揭秘", "fail 树拓扑汇总 P5357 完整代码"]),
        ("4", "全景对比与避坑", "amber", ["KMP / Z / Manacher / Hash / ACAM", "z[0] 特判、哨兵防越界", "多模式重串 endNode[id] 映射", "考场 10 秒选型口诀"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s.group(f"s2-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=8)
    C.add_callout(s, "s2-call", 64, 600, 1152, 54, "共同灵魂：永远不要浪费已经比对过的字符！把已知窗口向右推到底！", tone="sky", size=18.5)
    M.save_slide(s, 2, "learning_map")


def _s03_z_def() -> None:
    s = M.make_slide(3, "01 · Z 函数定义", "z[i] 到底是什么？拿 abacaba 一眼看懂！")
    with s.group("s3-top", bounds=Rect(64, 154, 1152, 232)) as g:
        C.add_card_in(g, 64, 154, 1152, 232, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "定义：z[i] = 字符串 s 与后缀 s[i..m-1] 的最长公共前缀（LCP）长度", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        chars = list("abacaba")
        zs = ["7", "0", "1", "0", "3", "0", "1"]
        for i, (ch, zv) in enumerate(zip(chars, zs)):
            cx = 160 + i * 140
            hi = i == 4
            g.rect(cx, 224, 108, 58, fill="#EBF4FF" if hi else "#F8FBFF", stroke=C.PRIMARY if hi else C.CARD_BORDER, stroke_width=2.6 if hi else 1.4, rx=10)
            C.add_rich_text_in(g, cx, 240, 108, ch, size=22.0, bold=True, color=C.PRIMARY_DARK if hi else C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, cx, 290, 108, f"i = {i}", size=14.5, color=C.TEXT_MUTED, align="center", leading=1.0)
            C.add_chip_in(g, cx + 10, 318, 88, 30, f"z={zv}", tone="mint" if zv in ("3", "7") else "slate", size=15.0)
        C.add_rich_text_in(g, 92, 358, 1096, "高亮 i = 4：后缀 \"aba\" 与前缀 \"aba\" 完全相等，长度为 3，所以 z[4] = 3！（Z-Box 为 [4, 6]）", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    with s.group("s3-bot", bounds=Rect(64, 410, 1152, 168)) as g:
        C.add_card_in(g, 64, 410, 562, 166, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 430, 506, "Z 函数和 KMP 有什么区别？", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 92, 466, 506, "KMP 的 next[i] 是“以 i 结尾”的最长前后缀；\nZ 函数的 z[i] 是“以 i 开头”的 LCP 长度！", size=17.0, color=C.TEXT, leading=1.45)
        C.add_card_in(g, 654, 410, 562, 166, tone="mint", radius=14)
        C.add_rich_text_in(g, 682, 430, 506, "扩展 KMP 阵营的两个数组", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 466, 506, "z[i]：模式串 b 自己跟自己匹配\np[i]：文本串 a 的每个后缀跟 b 匹配！", size=17.0, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s3-call", 64, 600, 1152, 54, "z[0] = m（整个串与自己匹配），算完 z 后再用完全相同套路算出 p！", tone="sky", size=18.5)
    M.save_slide(s, 3, "z_def")


def _s04_zbox_cases() -> None:
    s = M.make_slide(4, "01 · Z-Box 图解", "维护最右匹配盒 [l, r]：i <= r 时的两种情况")
    with s.group("s4-l", bounds=Rect(64, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 64, 156, 562, 420, "1", "情况 A：z[i - l] < r - i + 1", tone="mint", accent_top=C.TONES["mint"]["strong"])
        g.rect(92, by + 18, 506, 52, fill="#ECFDF5", stroke=C.TONES["mint"]["strong"], stroke_width=2.0, rx=10)
        C.add_rich_text_in(g, 92, by + 32, 506, "窗口 [l, r] 完全与前缀 [0, r - l] 相等", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        g.rect(190, by + 92, 220, 44, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=2.0, rx=8)
        C.add_rich_text_in(g, 190, by + 105, 220, "i .. (严格在 r 内!)", size=15.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_bullets_in(g, 92, by + 162, 506, [
            "s[i..r] 等于前缀 s[i-l .. r-l]",
            "因为失配点严格落在 r 内部，\n  右侧字符也完全相同，不可能再往后扩！",
            "直接赋值 z[i] = z[i - l]，O(1) 秒答！",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    with s.group("s4-r", bounds=Rect(654, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 654, 156, 562, 420, "2", "情况 B：z[i - l] >= r - i + 1", tone="amber", accent_top=C.TONES["amber"]["strong"])
        g.rect(682, by + 18, 506, 52, fill="#FFFBEB", stroke=C.TONES["amber"]["strong"], stroke_width=2.0, rx=10)
        C.add_rich_text_in(g, 682, by + 32, 506, "先保底 r - i + 1，超出 r 的部分未看过！", size=16.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        g.rect(920, by + 92, 230, 44, fill="#FDF0F6", stroke=C.TONES["pink"]["strong"], stroke_width=2.0, rx=8)
        C.add_rich_text_in(g, 920, by + 105, 230, "r+1 起未知 → while 扩", size=15.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_bullets_in(g, 682, by + 162, 506, [
            "至少能保证 z[i] >= r - i + 1",
            "超过 r 的位置以前从没比对过",
            "直接用 while 暴力往右扩，扩完更新 l, r！",
        ], size=17.0, bullet_color=C.TONES["amber"]["strong"], space_after=12)
    C.add_callout(s, "s4-call", 64, 600, 1152, 54, "合并成一句神级代码：if (i <= r) z[i] = min(r - i + 1, z[i - l]);！", tone="sky", size=18.5)
    M.save_slide(s, 4, "zbox_cases")


def _s05_z_proof() -> None:
    s = M.make_slide(5, "01 · 复杂度证明", "有 while 循环，为什么 Z 函数依然是严格 O(n)？")
    rows = [
        ("1", "每次 while 匹配成功必推进 i + z[i]", r"i + z[i] - 1 > r \implies r \leftarrow r + \Delta", "sky"),
        ("2", "右边界 r 在整个算法中单调不减", r"0 \le r_0 \le r_1 \le \dots \le r_{m-1} < m", "mint"),
        ("3", "while 失败最多发生 1 次/每个 i", r"N_{\mathrm{fail}} \le m", "violet"),
        ("4", "总字符比较次数严格线性", r"T_{\mathrm{total}} = N_{\mathrm{succ}} + N_{\mathrm{fail}} \le 2m = O(m)", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s.group(f"s5-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s, f"s5-f{idx}", tex, 504, ry + 2, 692, 72, size=20.0, color=C.TEXT, align="center")
    with s.group("s5-tip", bounds=Rect(64, 520, 1152, 62)) as g:
        C.add_card_in(g, 64, 520, 1152, 60, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 537, 1096, "均摊分析精髓：r 最多从 0 涨到 m - 1，绝不回头，所以 while 成功次数合计不超过 m！", size=17.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s5-call", 64, 600, 1152, 54, "只要看右端点 r 是否单调右移，一秒就能证明 Z 函数和 Manacher 都是 O(n)！", tone="mint", size=18.5)
    M.save_slide(s, 5, "z_proof")


def _s06_p5410_stmt_and_code() -> None:
    s = M.make_slide(6, "01 · 母题 P5410", "洛谷 P5410《扩展 KMP（Z 函数）》题意与输出")
    with s.group("s6-stmt", bounds=Rect(64, 158, 1152, 200)) as g:
        C.add_card_in(g, 64, 158, 1152, 198, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 180, 1096, "题意精简（|a|, |b| <= 2 × 10^{7}，卡 O(n) 线性）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 218, 1096, [
            "给定两个字符串 a（文本串，长 n）和 b（模式串，长 m）",
            "求 b 的 Z 函数数组 z[0..m-1]（其中 z[0] = m）",
            "求 a 的每个后缀与 b 的最长公共前缀 p[0..n-1]",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=10)
    with s.group("s6-hash", bounds=Rect(64, 382, 1152, 196)) as g:
        C.add_card_in(g, 64, 382, 1152, 194, tone="violet", radius=16)
        C.add_rich_text_in(g, 92, 404, 1096, "注意洛谷输出压缩格式（防 2 × 10^{7} 个数字 I/O 超时！）", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 444, 1096, "ansZ = XOR_{i=0..m-1}  (i + 1) * (z[i] + 1)\nansP = XOR_{i=0..n-1}  (i + 1) * (p[i] + 1)", size=19.0, bold=True, color=C.TEXT, align="center", leading=1.55)
        C.add_rich_text_in(g, 92, 524, 1096, "务必强转 (ll)(i + 1) * (z[i] + 1)，否则 10^{7} × 10^{7} 会直接爆 int！", size=16.5, color=C.TONES["pink"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s6-call", 64, 600, 1152, 54, "buildZ() 和 buildP() 几乎一模一样，唯一区别是 p[] 从 i = 0 开始且 r = -1！", tone="sky", size=18.5)
    M.save_slide(s, 6, "p5410_stmt")

    M.add_code_slide(
        7, "01 · P5410 代码", "扩展 KMP (1/4)：buildZ() 核心 16 行", "p5410_c1",
        M.P5410_CODE, "p5410.cpp", 8, 23, [10, 15, 17, 21, 22],
        "Z-Box 四步曲",
        ["z[0] = m 特判，从 i = 1 开始循环", "i <= r 时 min(r - i + 1, z[i - l]) 继承", "while 往右暴力扩展匹配字符", "若右端点 i + z[i] - 1 > r，更新 l, r"],
        "为何 l = 0, r = 0 初始安全？",
        "因为循环从 i = 1 开始，第 1 步必然 i > r，自动跳过继承！",
        "短短 16 行代码，零依赖、零取模、严格 O(m)！", "sky",
    )
    M.add_code_slide(
        8, "01 · P5410 代码", "扩展 KMP (2/4)：buildP() 匹配文本串", "p5410_c2",
        M.P5410_CODE, "p5410.cpp", 25, 40, [27, 31, 33, 38, 39],
        "对比 buildZ() 的 3 处微调",
        ["初始设 r = -1，从 i = 0 开始匹配", "while 多加一句 p[i] < m 防 b 越界", "比较的是 a[i + p[i]] 与 b[p[i]]"],
        "复用已算好的 z[]",
        "因为窗口 [l, r] 内的字符与 b[0..r-l] 完全一致，直接查 z[i - l]！",
        "p[i] == m 的位置就是模式串 b 在文本串 a 中完整出现的位置！", "mint",
    )
    M.add_code_slide(
        9, "01 · P5410 代码", "扩展 KMP (3/4)：主函数与 XOR 哈希输出", "p5410_c3",
        M.P5410_CODE, "p5410.cpp", 42, 57, [49, 50, 53, 55],
        "收尾防坑核对",
        ["ansZ, ansP 全开 long long", "(ll)(i + 1) * (z[i] + 1) 强转防溢出", "关闭 sync_with_stdio 加速读入"],
        "完整代码仅 58 行",
        "支持单串自匹配、双串模式匹配、周期判定等超多竞赛题型！",
        "提醒：若题面 |a|, |b| 到 2 × 10^{7}，记得把 Maxn 开到 20000005！", "violet",
    )


def _s10_to_s12_z_bonus() -> None:
    s1 = M.make_slide(10, "01 · Z 函数应用", "不用 KMP 也能找全部匹配？拼接串技巧！")
    with s1.group("s10-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 200, 1096, "把模式串 P 和文本串 T 拼成：  S = P + '#' + T", size=22.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_card_in(g, 110, 258, 300, 100, tone="sky", radius=12)
        C.add_rich_text_in(g, 110, 294, 300, "P（长 m）", size=20.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_card_in(g, 434, 258, 100, 100, tone="amber", radius=12)
        C.add_rich_text_in(g, 434, 294, 100, "'#'", size=22.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_card_in(g, 558, 258, 612, 100, tone="mint", radius=12)
        C.add_rich_text_in(g, 558, 294, 612, "T（长 n）", size=20.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 404, 1096, "对 S 跑一次 buildZ()：凡是 i > m 且 z[i] == m 的位置，就是 P 在 T 中完整出现的地方！", size=18.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 452, 1096, "注意分隔符 '#' 必须不在原字符集内，强行截断跨界匹配！", size=16.5, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s1, "s10-call", 64, 600, 1152, 54, "考场偷懒绝技：背熟 buildZ() 一份代码，拼 '#' 直接顶替 KMP 模式匹配！", tone="mint", size=18.5)
    M.save_slide(s1, 10, "z_concat_trick")

    s2 = M.make_slide(11, "01 · 样例手推", "跟踪 buildZ(\"abacaba\") 的 Z-Box 演化")
    headers = ["i", "继承条件 i <= r", "z[i] 初始", "while 匹配字符", "最终 z[i]", "新 [l, r]"]
    rows = [
        ["0", "特判", "7", "—", "7", "[0, 0]"],
        ["1", "1 > 0", "0", "'b'!='a' 停", "0", "[0, 0]"],
        ["2", "2 > 0", "0", "'a'=='a', 'c'!='b'", "1", "[2, 2]"],
        ["4", "4 > 2", "0", "'aba'=='aba' 扩 3", "3", "[4, 6]"],
        ["6", "6 <= 6 命中!", "min(1, z[2])=1", "已到末尾停", "1", "[4, 6]"],
    ]
    with s2.group("s11-tbl", bounds=Rect(64, 160, 1152, 336)) as g:
        C.add_table_in(g, 64, 160, 1152, 326, headers, rows, [72, 210, 190, 290, 170, 220], header_size=18.0, cell_size=17.0, row_tones=["slate", "white", "sky", "mint", "amber"])
    with s2.group("s11-box", bounds=Rect(64, 512, 1152, 68)) as g:
        C.add_card_in(g, 64, 512, 1152, 66, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 532, 1096, "看 i = 6：窗口 [4, 6] 帮它直接复用 z[6 - 4] = z[2] = 1，完全不用回头重扫！", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
    C.add_callout(s2, "s11-call", 64, 600, 1152, 54, "接下来进入 Part 2：把“向右复制”变成“对称镜像”，这就是 Manacher！", tone="sky", size=18.5)
    M.save_slide(s2, 11, "z_trace")

    s3 = M.make_slide(12, "01 · 思维桥接", "Z 函数 vs Manacher：一模一样的窗口套路！")
    with s3.group("s12-main", bounds=Rect(64, 174, 1152, 384)) as g:
        by = M.card_with_badge(g, 64, 174, 530, 380, "Z", "Z 函数：平移复用", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, by + 20, 474, "已知窗口：[l, r] = s[0 .. r-l]\n\n镜像位置：i - l（向左平移 l）\n\n保底公式：\nz[i] = min(r - i + 1, z[i - l])", size=18.0, color=C.TEXT, align="center", leading=1.6)
        C.add_arrow_in(g, 604, 364, 676, 364, color=C.TONES["mint"]["strong"], width=3.2)
        by = M.card_with_badge(g, 686, 174, 530, 380, "M", "Manacher：镜像复用", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 714, by + 20, 474, "已知窗口：[2mid - r, r] 关于 mid 对称\n\n镜像位置：2 * mid - i（关于 mid 翻折）\n\n保底公式：\nd[i] = min(r - i, d[2 * mid - i])", size=18.0, color=C.TEXT, align="center", leading=1.6)
    C.add_callout(s3, "s12-call", 64, 600, 1152, 54, "本质完全互通：维护最右边界 r，在 r 内抄历史答案，超过 r 暴力扩！", tone="mint", size=18.5)
    M.save_slide(s3, 12, "z_vs_manacher")


def build_part1() -> None:
    _s01_cover()
    _s02_map()
    _s03_z_def()
    _s04_zbox_cases()
    _s05_z_proof()
    _s06_p5410_stmt_and_code()
    _s10_to_s12_z_bonus()
