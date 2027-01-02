"""Part 1 (slides 01-13): Sqrt blocking intuition, AM-GM proof & range-add template."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 56 讲",
        title_lines=["分块思想、根号分治", "与莫队算法"],
        subtitle_en="Square-Root Decomposition & Mo's Algorithm",
        intro="优雅暴力的工程哲学：用根号折中时间与代码，掌握分块、根号分治、普通莫队与回滚莫队。",
        tags=[("分块与懒标记", "sky"), ("根号分治平衡", "mint"), ("莫队奇偶排序", "violet")],
        meta_text="C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
    )
    with pv as g:
        C.add_rich_text_in(g, 764, 152, 424, "9 元素 3 分块 · 查询 [2, 8]", size=20.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 766, 186, 130, 28, "散块 L: 2..3", tone="amber", size=14.0)
        C.add_chip_in(g, 910, 186, 132, 28, "整块 2: 4..6", tone="mint", size=14.0)
        C.add_chip_in(g, 1056, 186, 130, 28, "散块 R: 7..8", tone="amber", size=14.0)
        # 3 block frames
        bx_list = [764, 908, 1052]
        blk_tones = ["sky", "mint", "violet"]
        vals = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
        for bi in range(3):
            bx = bx_list[bi]
            C.add_card_in(g, bx, 230, 134, 146, tone=blk_tones[bi], radius=12, border_w=1.4)
            C.add_rich_text_in(g, bx, 240, 134, f"块 {bi + 1}", size=16.0, bold=True, color=C.TONES[blk_tones[bi]]["text"], align="center", leading=1.0)
            for j in range(3):
                idx = bi * 3 + j + 1
                cx = bx + 10 + j * 39
                hi = 2 <= idx <= 8
                fill = "#FFFBEB" if (hi and bi != 1) else ("#ECFDF5" if bi == 1 else "#FFFFFF")
                bdr = C.TONES["amber"]["strong"] if (hi and bi != 1) else (C.TONES["mint"]["strong"] if bi == 1 else C.CARD_BORDER)
                g.rect(cx, 274, 35, 42, fill=fill, stroke=bdr, stroke_width=1.8 if hi else 1.2, rx=7)
                C.add_rich_text_in(g, cx, 282, 35, vals[idx - 1], size=17.0, bold=True, color=C.TEXT, align="center", leading=1.0)
                C.add_rich_text_in(g, cx, 322, 35, str(idx), size=14.0, color=C.TEXT_MUTED, align="center", leading=1.0)
            tag_lbl = "tag += v" if bi == 1 else "暴力遍历"
            C.add_rich_text_in(g, bx, 344, 134, tag_lbl, size=14.5, bold=True, color=C.TONES[blk_tones[bi]]["text"], align="center", leading=1.0)
        # Arrow down to summary card
        C.add_arrow_in(g, 976, 384, 976, 426, color=C.PRIMARY, width=2.8)
        C.add_card_in(g, 766, 434, 420, 140, tone="sky", radius=14)
        C.add_rich_text_in(g, 788, 452, 376, "核心折中思想", size=18.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 788, 486, 376, "散块点数最多 2B，整块个数最多 n / B\n取 B = sqrt(n) 时，单次操作稳落根号级！", size=16.5, color=C.TEXT, align="center", leading=1.42)
    M.save_slide(s, 1, "cover")


def _s02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "一图总览：四大根号算法全景路线")
    cards = [
        ("1", "分块思想与懒标记", "sky", ["把长数组切为 B 长小块", "整块打 tag、散块暴力扫", "AM-GM 证明 B 选根号最优", "模板：区间加 + 区间和"]),
        ("2", "根号分治双策略", "mint", ["阈值 B 把问题切两半", "小参数：提前预处理查表", "大参数：暴力枚举次数少", "母题：P3396 哈希冲突"]),
        ("3", "普通莫队离线神技", "violet", ["双指针 [l, r] 游走维护答案", "左端分块 + 右端奇偶蛇形排序", "严格先扩后缩防计数为负", "母题：P1494 小 Z 的袜子"]),
        ("4", "回滚莫队与带修莫队", "amber", ["只能增不能删：右扩左回滚", "同块查询直接 O(B) 暴力", "加时间维 t 升级三维莫队", "母题：P5906 历史最远距离"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s.group(f"s2-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=8)
    C.add_callout(s, "s2-call", 64, 600, 1152, 54, "根号家族共同信条：大块省时间，小块省代码；在最坏两端之间找平衡！", tone="sky", size=18.5)
    M.save_slide(s, 2, "learning_map")


def _s03_spectrum() -> None:
    s = M.make_slide(3, "01 · 为什么需要根号", "性能光谱：在暴力与数据结构之间取折中")
    with s.group("s3-main", bounds=Rect(64, 154, 1152, 424)) as g:
        C.add_card_in(g, 64, 154, 1152, 232, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "常见区间查询方案的时间-代码权衡光谱", size=21.0, bold=True, color=C.TEXT, leading=1.0)
        # Spectrum axis
        g.line(130, 268, 1150, 268, stroke=C.LINE, stroke_width=8.0)
        pts = [
            (200, "暴力扫描", "O(n) / 次", "代码 3 行", "pink", "TLE"),
            (490, "分块 / 莫队", "O(sqrt(n))", "代码 30 行", "mint", "黄金折中"),
            (780, "线段树 / BIT", "O(log n)", "代码 60 行", "sky", "需可合并"),
            (1070, "ST 表 / 前缀和", "O(1) 查询", "只支持静态", "violet", "限制最严"),
        ]
        for px, nm, comp, code_s, tone, badge in pts:
            C.add_chip_in(g, px - 62, 206, 124, 30, badge, tone=tone, size=14.5)
            g.circle(px, 268, 14, fill=C.TONES[tone]["fill"], stroke=C.TONES[tone]["strong"], stroke_width=3.0)
            C.add_rich_text_in(g, px - 95, 294, 190, nm, size=18.5, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_rich_text_in(g, px - 95, 322, 190, comp, size=16.5, color=C.TONES[tone]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, px - 95, 348, 190, code_s, size=15.5, color=C.TEXT_SUB, align="center", leading=1.0)
        # Bottom 2 contrast cards
        C.add_card_in(g, 64, 412, 566, 166, tone="pink", radius=16)
        C.add_rich_text_in(g, 88, 430, 518, "什么时候线段树也救不了你？", size=20.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 466, 518, ["信息无法快速合并：如区间众数、不同颜色数平方和", "区间内元素交互复杂：如取模分组、离线重排"], size=17.5, bullet_color=C.TONES["pink"]["strong"], space_after=10)
        C.add_card_in(g, 650, 412, 566, 166, tone="mint", radius=16)
        C.add_rich_text_in(g, 674, 430, 518, "为什么根号在赛场特别香？", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 674, 466, 518, ["n = 10^{5} 时 sqrt(n) 约 316，常数极小跑得飞快", "思想直观、极易调试、考场拿满分或高分利器"], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=10)
    C.add_callout(s, "s3-call", 64, 600, 1152, 54, "遇到“信息不可合并 / 带离线 / 两端极端”的题，第一时间打开根号工具箱！", tone="sky", size=18.5)
    M.save_slide(s, 3, "spectrum")


def _s04_block_mapping() -> None:
    s = M.make_slide(4, "01 · 分块基础", "数组分块图解：bel、L、R 三数组精确映射")
    with s.group("s4-diag", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 172, 1096, "示例：n = 10，块长 B = 3，共 ceil(10 / 3) = 4 块（最后一块不足 3 个）", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        blk_colors = ["sky", "mint", "violet", "amber"]
        blk_ranges = [(1, 3), (4, 6), (7, 9), (10, 10)]
        x_cur = 104
        for bi, (bl, br) in enumerate(blk_ranges, start=1):
            cnt = br - bl + 1
            bw = cnt * 82 + 24
            tn = blk_colors[bi - 1]
            C.add_card_in(g, x_cur, 218, bw, 138, tone=tn, radius=12, border_w=1.5)
            C.add_rich_text_in(g, x_cur, 228, bw, f"块 {bi}  [{bl}, {br}]", size=16.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            for idx in range(bl, br + 1):
                cx = x_cur + 12 + (idx - bl) * 82
                g.rect(cx, 260, 72, 48, fill="#FFFFFF", stroke=C.TONES[tn]["strong"], stroke_width=1.8, rx=8)
                C.add_rich_text_in(g, cx, 271, 72, f"a[{idx}]", size=16.5, bold=True, color=C.TEXT, align="center", leading=1.0)
                C.add_rich_text_in(g, cx, 318, 72, f"bel={bi}", size=14.5, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x_cur, 366, bw, f"L[{bi}]={bl}  R[{bi}]={br}", size=15.0, color=C.TEXT_SUB, align="center", leading=1.0)
            x_cur += bw + 24
    # Formula cards below
    C.add_formula(s, "s4-f1", r"\mathrm{cnt} = \left\lceil \frac{n}{B} \right\rceil = \frac{n + B - 1}{B}", 64, 434, 370, 76, size=22.0, color=C.PRIMARY_DARK)
    C.add_formula(s, "s4-f2", r"\mathrm{bel}[i] = \left\lfloor \frac{i - 1}{B} \right\rfloor + 1", 455, 434, 370, 76, size=22.0, color=C.TONES["mint"]["text"])
    C.add_formula(s, "s4-f3", r"R[k] = \min(n,\, k \cdot B)", 846, 434, 370, 76, size=22.0, color=C.TONES["violet"]["text"])
    with s.group("s4-note", bounds=Rect(64, 524, 1152, 60)) as g:
        C.add_card_in(g, 64, 524, 1152, 58, tone="amber", radius=12)
        C.add_rich_text_in(g, 90, 540, 1100, "注意最后一块：10 号元素单独成块 4，R[4] 必须与 n 取 min，防止循环越界读到空气！", size=17.5, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
    C.add_callout(s, "s4-call", 64, 600, 1152, 54, "所有下标统一 1-indexed：提前存好 bel、L、R，后续增删改查代码干净得像诗！", tone="sky", size=18.5)
    M.save_slide(s, 4, "block_mapping")


def _s05_range_split() -> None:
    s = M.make_slide(5, "01 · 区间操作拆解", "一次跨块区间 [2, 8] 如何拆成“两散一全”？")
    with s.group("s5-top", bounds=Rect(64, 152, 1152, 232)) as g:
        C.add_card_in(g, 64, 152, 1152, 232, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 172, 1096, "目标区间 [l, r] = [2, 8]（每个格子标注原数组下标 1..9，块长 B = 3）", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        vals = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
        for bi in range(3):
            bx = 128 + bi * 326
            C.add_card_in(g, bx, 214, 294, 118, tone="slate", radius=12)
            C.add_rich_text_in(g, bx, 224, 294, f"第 {bi + 1} 块", size=15.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
            for j in range(3):
                idx = bi * 3 + j + 1
                cx = bx + 18 + j * 88
                in_q = 2 <= idx <= 8
                is_full = bi == 1
                fill = "#ECFDF5" if is_full else ("#FFFBEB" if in_q else "#FFFFFF")
                bdr = C.TONES["mint"]["strong"] if is_full else (C.TONES["amber"]["strong"] if in_q else C.CARD_BORDER)
                g.rect(cx, 254, 78, 52, fill=fill, stroke=bdr, stroke_width=2.2 if in_q else 1.2, rx=9)
                C.add_rich_text_in(g, cx, 267, 78, vals[idx - 1], size=20.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        # Bracket labels under the 3 parts
        C.add_chip_in(g, 212, 342, 198, 28, "左散块：l..R[bl] (2..3)", tone="amber", size=14.5)
        C.add_chip_in(g, 454, 342, 294, 28, "中间整块：bl+1..br-1 (整块 2)", tone="mint", size=14.5)
        C.add_chip_in(g, 790, 342, 198, 28, "右散块：L[br]..r (7..8)", tone="amber", size=14.5)
    # 3 step cards
    steps = [
        ("1", "左散块暴力改", "amber", "逐个修改 a[2], a[3]\n同步累加 sum[1] += 2v", "最多 B - 1 个元素"),
        ("2", "整块 O(1) 打标记", "mint", "不动块内 a[4..6]\n只执行 tag[2] += v", "最多 n / B 个整块"),
        ("3", "右散块暴力改", "amber", "逐个修改 a[7], a[8]\n同步累加 sum[3] += 2v", "最多 B - 1 个元素"),
    ]
    for i, (num, title, tone, body, badge) in enumerate(steps):
        cx = 64 + i * 392
        with s.group(f"s5-st{i}", bounds=Rect(cx, 408, 368, 174)) as g:
            by = M.card_with_badge(g, cx, 408, 368, 174, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_rich_text_in(g, cx + 22, by, 324, body, size=17.5, color=C.TEXT, leading=1.38)
            C.add_chip_in(g, cx + 22, 534, 210, 30, badge, tone=tone, size=14.5)
    C.add_callout(s, "s5-call", 64, 600, 1152, 54, "查询真实值口诀：单点值 = a[i] + tag[bel[i]]；整块和 = sum[k] + tag[k] * len(k)！", tone="mint", size=18.5)
    M.save_slide(s, 5, "range_split")


def _s06_amgm_proof() -> None:
    s = M.make_slide(6, "01 · 复杂度证明", "为什么块长 B 刚好取 sqrt(n) 最优？")
    C.add_derivation_ladder(
        s, "s6-lad", 64, 158, 1152, 344,
        r"\begin{aligned}"
        r"T(B) &= 2B + \frac{n}{B} \\"
        r"&\ge 2\sqrt{2B \cdot \frac{n}{B}} = 2\sqrt{2n} \\"
        r"2B &= \frac{n}{B} \iff B = \Theta(\sqrt{n}) \\"
        r"T_{\mathrm{total}} &= O(Q\sqrt{n})"
        r"\end{aligned}",
        [
            ("1", "单次操作 = 左右散块 + 中间整块", "sky"),
            ("2", "均值不等式 AM-GM 求最小值", "mint"),
            ("3", "取等号时得出最优块长 B", "violet"),
            ("4", "Q 次操作总时间稳落根号级", "amber"),
        ],
        formula_size=22.0,
        header_title="最优块长 AM-GM 推导阶梯",
    )
    with s.group("s6-tip", bounds=Rect(64, 520, 1152, 64)) as g:
        C.add_card_in(g, 64, 520, 1152, 62, tone="white", radius=14, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 538, 1096, "工程调参小技巧：若散块常数比整块大，适当调大 B（如 1.2 * sqrt(n)）往往更快！", size=18.0, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s6-call", 64, 600, 1152, 54, "本质：令“散块成本”等于“整块成本”，二者交汇处就是全局最低谷！", tone="sky", size=18.5)
    M.save_slide(s, 6, "amgm_proof")


def _s07_same_block() -> None:
    s = M.make_slide(7, "01 · 边界特判", "同块查询 [4, 5]：不特判会重复扫两次！")
    with s.group("s7-bad", bounds=Rect(64, 156, 562, 418)) as g:
        C.add_card_in(g, 64, 156, 562, 418, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        by = M.card_with_badge(g, 64, 156, 562, 418, "×", "错误写法：漏判 bl == br", tone="pink", accent_top=C.TONES["pink"]["strong"])
        for j, idx in enumerate([4, 5, 6]):
            cx = 160 + j * 130
            g.rect(cx, 240, 108, 62, fill="#FDF0F6" if idx in (4, 5) else "#F1F5F9", stroke=C.TONES["pink"]["strong"] if idx in (4, 5) else C.CARD_BORDER, stroke_width=2.0, rx=10)
            C.add_rich_text_in(g, cx, 258, 108, f"a[{idx}]", size=19.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 146, 326, 232, 32, "左循环: 4..6 (误算 6)", tone="pink", size=15.0)
        C.add_chip_in(g, 390, 326, 186, 32, "右循环: 4..5 (重复)", tone="pink", size=15.0)
        C.add_bullets_in(g, 92, 386, 506, [
            "a[4] 和 a[5] 被加了两次，结果直接翻倍",
            "a[6] 本不在 [4, 5] 内却被误修改",
            "bl + 1 < br 为假，整块循环不执行",
        ], size=17.5, bullet_color=C.TONES["pink"]["strong"], space_after=12)
    with s.group("s7-ok", bounds=Rect(654, 156, 562, 418)) as g:
        by = M.card_with_badge(g, 654, 156, 562, 418, "√", "正确写法：开头先判 bl == br", tone="mint", accent_top=C.TONES["mint"]["strong"])
        for j, idx in enumerate([4, 5, 6]):
            cx = 750 + j * 130
            g.rect(cx, 240, 108, 62, fill="#ECFDF5" if idx in (4, 5) else "#F1F5F9", stroke=C.TONES["mint"]["strong"] if idx in (4, 5) else C.CARD_BORDER, stroke_width=2.0, rx=10)
            C.add_rich_text_in(g, cx, 258, 108, f"a[{idx}]", size=19.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 796, 326, 278, 32, "单次循环: i = l..r 立即 return", tone="mint", size=15.0)
        C.add_bullets_in(g, 682, 386, 506, [
            "只遍历 i in [l, r]，绝不越界、绝不重复",
            "修改时别忘同步 sum[bl] += (r - l + 1) * v",
            "查询时别忘给每个元素加上 tag[bl]",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=12)
    C.add_callout(s, "s7-call", 64, 600, 1152, 54, "写分块模板第一反射：拿到 l, r 先算 bl, br，第一行就写 if (bl == br)！", tone="amber", size=18.5)
    M.save_slide(s, 7, "same_block")


def _s08_to_s12_code() -> None:
    M.add_code_slide(
        8, "01 · 分块代码", "区间加与区间和 (1/5)：全局与分块初始化", "blk_code_1",
        M.BLK_CODE, "block_range_add.cpp", 1, 16, [11, 12, 15, 16],
        "数组与块长定义",
        ["Maxb = 350 覆盖 n <= 10^{5} 的块数", "sum[i] 存第 i 块不含 tag 的原值和", "tag[i] 存第 i 块整体待下放的增量", "init() 预计算 bel, L, R 并累计 sum"],
        "复杂度",
        "初始化遍历 1..n 一次，时间 O(n)，空间 O(n)。",
        "把 (n + B - 1) / B 写成上取整，避免浮点误差！", "sky",
    )
    M.add_code_slide(
        9, "01 · 分块代码", "区间加与区间和 (2/5)：完成 init 初始化", "blk_code_2",
        M.BLK_CODE, "block_range_add.cpp", 17, 29, [19, 20, 27],
        "为什么先写同块特判？",
        ["bel[j] = i 记录每个下标的归属块号", "add() 开头立即处理 bl == br 情况", "同块直接暴力加 a[i]，不碰 tag[bl]"],
        "一致不变量",
        "任何时刻，位置 i 的真实值永远等于 a[i] + tag[bel[i]]。",
        "散块修改时必须同步更新 sum[bl]，否则后续整块查会少算！", "mint",
    )
    M.add_code_slide(
        10, "01 · 分块代码", "区间加与区间和 (3/5)：跨块区间加 add()", "blk_code_3",
        M.BLK_CODE, "block_range_add.cpp", 30, 42, [34, 37, 38, 41],
        "三段独立更新",
        ["左散块 l..R[bl]：逐点改 a[i] + 补 sum", "中间整块 bl+1..br-1：只执行 tag[i] += v", "右散块 L[br]..r：逐点改 a[i] + 补 sum"],
        "如果两块相邻呢？",
        "当 br == bl + 1 时，中间整块循环自动执行 0 次，完全兼容！",
        "整块修改绝不循环块内元素，这正是分块省时间的秘密！", "sky",
    )
    M.add_code_slide(
        11, "01 · 分块代码", "区间加与区间和 (4/5)：区间求和 query()", "blk_code_4",
        M.BLK_CODE, "block_range_add.cpp", 43, 58, [49, 53, 55, 57],
        "与 add() 完全对称",
        ["同块：逐点累加 a[i] + tag[bl]", "左/右散块：别漏加当前块的 tag", "整块：sum[i] + tag[i] * 块长度"],
        "防溢出提示",
        "sum, tag, ret 全开 long long，因为累加值可达 10^{14}！",
        "写完 add() 直接镜像写出 query()，结构对称最不容易出错！", "mint",
    )
    M.add_dual_code_slide(
        12, "01 · 分块代码", "区间加与区间和 (5/5)：主函数完整入口", "blk_code_5",
        M.BLK_CODE, "block_range_add.cpp", 61, 72, [62, 63, 66, 68], 73, 83, [76, 78, 80],
        "整套分块模板仅 83 行，支持任意单点/区间操作拓展，是学习高阶根号算法的基石！", "sky",
    )


def _s13_block_summary() -> None:
    s = M.make_slide(13, "01 · 分块拓展", "除了区间加求和，分块还能维护什么？")
    headers = ["目标问题", "块内额外维护", "整块更新", "单次查询"]
    rows = [
        ["区间加 + 区间和", "sum[] + tag[]", "tag[k] += v", "O(sqrt(n))"],
        ["区间加 + < x 的个数", "排序副本 vec[k]", "tag[k] += v", "O(sqrt(n) log n)"],
        ["区间开方 + 区间和", "flag[k] 全为 0/1", "整块跳过已全 1 块", "均摊极快"],
        ["区间众数（在线）", "预处理 f[i][j] 众数", "静态不修改", "O(sqrt(n))"],
    ]
    with s.group("s13-tbl", bounds=Rect(64, 156, 1152, 316)) as g:
        C.add_table_in(g, 64, 156, 1152, 300, headers, rows, [280, 292, 320, 260], header_size=19.0, cell_size=18.0)
    with s.group("s13-tip", bounds=Rect(64, 488, 1152, 92)) as g:
        C.add_card_in(g, 64, 488, 1152, 90, tone="violet", radius=14)
        C.add_rich_text_in(g, 92, 506, 1096, "分块万能口诀", size=19.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 538, 1096, "只要能为“每块维护一个摘要”，并把操作拆成“散块重构 + 整块打标”，分块就能通吃！", size=17.5, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s13-call", 64, 600, 1152, 54, "接下来进入 Part 2：当参数自己有大有小怎么办？根号分治登场！", tone="sky", size=18.5)
    M.save_slide(s, 13, "block_extensions")


def build_part1() -> None:
    _s01_cover()
    _s02_map()
    _s03_spectrum()
    _s04_block_mapping()
    _s05_range_split()
    _s06_amgm_proof()
    _s07_same_block()
    _s08_to_s12_code()
    _s13_block_summary()
