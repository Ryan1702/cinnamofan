"""Lecture 68 Part 1 (slides 1-11): Cover, roadmap, float pitfalls, __int128 rule, dot & cross."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import PROJ, SEG_CODE, TOTAL, add_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s01_cover() -> None:
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip=f"Stage 5 · 第 68 讲 · 共 {TOTAL} 页",
        title_lines=["计算几何 I：", "精确整数向量与极角排序"],
        subtitle_en="Exact Integer Vectors, Segments & Polar Sort",
        intro="用一条叉积公式 x1*y2 - x2*y1 替代一切三角函数与斜率除法：零除零错误、零浮点误差！",
        tags=[("__int128", "violet"), ("叉积左右转", "sky"), ("跨立实验", "mint"), ("极角排序", "amber")],
        title_size=46.0,
        chip_w=308.0,
    )
    try:
        C.add_chip_in(pv, 760, 152, 212, 32, "叉积 > 0：逆时针左转", tone="mint", size=14.5)
        C.add_chip_in(pv, 986, 152, 206, 32, "纯整数 · 零 eps 误差", tone="violet", size=14.5)
        ox, oy = 840, 440
        # Axes
        C.add_arrow_in(pv, 780, oy, 1170, oy, color=C.TEXT_MUTED, width=2.0)
        C.add_arrow_in(pv, ox, 500, ox, 210, color=C.TEXT_MUTED, width=2.0)
        # Parallelogram shaded
        pv.path("M 840 440 L 1060 390 L 1120 260 L 900 310 Z", fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.6, dash="5 4")
        # Vectors a and b
        C.add_arrow_in(pv, ox, oy, 1054, 392, color=SKY, width=3.6)
        C.add_arrow_in(pv, ox, oy, 898, 314, color=MINT, width=3.6)
        pv.circle(ox, oy, 6, fill=VIO, stroke="#FFFFFF", stroke_width=2.0)
        pv.circle(1060, 390, 6, fill=SKY, stroke="#FFFFFF", stroke_width=2.0)
        pv.circle(900, 310, 6, fill=MINT, stroke="#FFFFFF", stroke_width=2.0)
        C.add_chip_in(pv, 1020, 408, 76, 28, "a", tone="sky", size=15.0)
        C.add_chip_in(pv, 852, 266, 62, 28, "b", tone="mint", size=15.0)
        C.add_chip_in(pv, 916, 336, 148, 30, "面积 = |a × b|", tone="violet", size=14.5)
        # Angle arc
        pv.path("M 920 422 Q 912 396 880 398", fill="none", stroke=PINK, stroke_width=2.4, marker_end="arrow")
        C.add_chip_in(pv, 760, 540, 432, 34, "ICPC / WF 铁律：整数坐标全程用 __int128", tone="sky", size=14.5)
    finally:
        pv.__exit__(None, None, None)
    save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = make_slide(2, "学习路线 · 本讲全景", "用加减乘彻底打通平面几何四大底座")
    cols = [
        ("1", "向量与叉积", "sky", "精确底座", ["浮点精度炸裂反例", "全整数 + __int128 铁律", "点积投影与夹角符号", "叉积有向面积与左右转"]),
        ("2", "点线与相交", "mint", "位置关系", ["点在线段上 onSeg", "快速排斥外包盒", "两次跨立实验 4 情况", "segIntersect 完整代码"]),
        ("3", "多边形工具", "violet", "面积与点内", ["鞋带公式正负抵消", "射线法顶点穿透陷阱", "Winding Number 整数判", "area2 + inPolygon 代码"]),
        ("4", "极角排序", "amber", "零误差排序", ["atan2 浮点误差痛点", "上下半平面划分规则", "叉积比较 + dist2 破平", "cmpPolar 模板与避坑"]),
    ]
    with s.group("s2-cols", bounds=Rect(64, 152, 1152, 412)) as g:
        for i, (num, title, tone, tag, items) in enumerate(cols):
            x = 64 + i * 294
            y = card_with_badge(g, x, 152, 270, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_chip_in(g, x + 20, y, 134, 30, tag, tone=tone, size=14.5)
            C.add_bullets_in(g, x + 20, y + 48, 230, items, size=16.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            C.add_chip_in(g, x + 20, 514, 230, 32, f"第 {i + 1} 阶段核心模块", tone=tone, size=14.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 54, "万法归宗：能用整数叉积比较的，绝不碰斜率除法、开方 sqrt 或三角函数！", tone="sky", size=18.5)
    save_slide(s, 2, "roadmap")


def _s03_float_trap() -> None:
    s = make_slide(3, "痛点直击 · 浮点精度灾难", "为什么用斜率 y/x 与 double 写几何题会疯狂 WA？")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "三大经典浮点暴雷场景", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "垂直线段 x1 == x2：算斜率 dy / dx 直接除零 NaN",
            "IEEE 754 误差：0.1 + 0.2 != 0.3，等号判定全挂",
            "大坐标差相减：10^{9} 附近 double 仅剩 15 位有效数字",
            "eps 难以两全：调大误判共线，调小漏判共线",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "血泪教训：斜率 + eps 是计算几何 WA 第一杀手", tone="pink", size=15.0)
    with s.group("s3-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "正确替代方案（零除法思维）", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "比斜率 dy1/dx1 == dy2/dx2 → 改写 dy1*dx2 == dy2*dx1",
            "比距离 sqrt(d1) < sqrt(d2) → 改写平方 d1 < d2",
            "比角度 atan2 → 改写上下半平面 + 叉积符号",
            "仅在最终输出面积/周长时，才转一次 long double！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "全程无除法、无开方、无 eps，100% 精确！", tone="mint", size=15.0)
    C.add_callout(s, "s3-call", 64, 594, 1152, 54, "黄金习惯：读入整数坐标后，所有判定函数里连一个 double 变量都不要出现。", tone="mint", size=18.0)
    save_slide(s, 3, "float_trap")


def _s04_int128_rule() -> None:
    s = make_slide(4, "精度护盾 · __int128 值域", "坐标 10^{9} 时，一次叉积就能瞬间炸穿 long long！")
    with s.group("s4-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["坐标绝对值上限", "向量差 dx, dy", "叉积 x1*y2 - x2*y1 上限", "安全数据类型"],
            rows=[
                ["|x|, |y| <= 10^{4}", "<= 2 × 10^{4}", "<= 8 × 10^{8}", "int (极限) / long long"],
                ["|x|, |y| <= 10^{8}", "<= 2 × 10^{8}", "<= 8 × 10^{16}", "long long (上限 9×10^{18})"],
                ["|x|, |y| <= 10^{9}", "<= 2 × 10^{9}", "<= 8 × 10^{18} (极其危险!)", "__int128 (上限 1.7×10^{38})"],
            ],
            col_widths=[270, 220, 360, 302],
            row_tones=["sky", "amber", "pink"],
        )
    with s.group("s4-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="violet", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "为什么必须写 (i128)a.x * b.y 而不是 (i128)(a.x * b.y)？", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 506, 1104, "C++ 先在操作数自身类型下做乘法！如果写成 (i128)(a.x * b.y)，乘法早就按 long long 溢出了，强转也无力回天！", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s4-call", 64, 594, 1152, 54, "记住：强转 `(i128)` 必须紧贴第一个因子前面，再做乘法与减法！", tone="violet", size=18.0)
    save_slide(s, 4, "int128_rule")


def _s05_vec_ops() -> None:
    s = make_slide(5, "基础代数 · 二维向量", "点既表示位置，也表示从原点出发的箭头")
    with s.group("s5-l", bounds=Rect(64, 152, 588, 418)) as g:
        y = card_with_badge(g, 64, 152, 588, 418, "1", "向量基本运算", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 540, [
            "结构体封装：`struct Pt { ll x, y; };`",
            "两点构成向量：AB = B - A = (Bx - Ax, By - Ay)",
            "向量加法：A + B = (Ax + Bx, Ay + By)",
            "模长平方：dist2(v) = x^{2} + y^{2}（比长短免开方！）",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 540, 34, "旋转 90°（逆时针）：(x, y) → (-y, x)", tone="sky", size=15.0)
    with s.group("s5-rc", bounds=Rect(676, 152, 540, 418)) as g:
        C.add_card_in(g, 676, 152, 540, 126, tone="sky", radius=14)
        C.add_card_in(g, 676, 298, 540, 126, tone="mint", radius=14)
        C.add_card_in(g, 676, 444, 540, 126, tone="violet", radius=14)
    C.add_formula(s, "s5-f1", r"\vec{a} \cdot \vec{b} = x_{1}x_{2} + y_{1}y_{2}", 692, 168, 508, 94, size=24.0)
    C.add_formula(s, "s5-f2", r"\vec{a} \times \vec{b} = x_{1}y_{2} - y_{1}x_{2}", 692, 314, 508, 94, size=24.0)
    C.add_formula(s, "s5-f3", r"|\vec{a}|^{2} = x_{1}^{2} + y_{1}^{2}", 692, 460, 508, 94, size=24.0)
    C.add_callout(s, "s5-call", 64, 594, 1152, 54, "整堂计算几何 I 的全部高楼，都建在这 3 行加减乘公式之上！", tone="sky", size=18.0)
    save_slide(s, 5, "vec_ops")


def _s06_dot_visual() -> None:
    s = make_slide(6, "几何直觉 · 点积", "点积看“朝向一致还是相反”（锐角 / 直角 / 钝角）")
    with s.group("s6-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        cases = [
            ("dot > 0 · 锐角", 64, "mint", (120, 386), (340, 386), (260, 276), "两向量大致同向"),
            ("dot == 0 · 直角", 458, "sky", (530, 386), (750, 386), (530, 266), "严格互相垂直"),
            ("dot < 0 · 钝角", 852, "pink", (1040, 386), (1160, 386), (920, 276), "两向量背道而驰"),
        ]
        for title, x, tone, o, a, b, desc in cases:
            col = C.TONES[tone]["strong"]
            C.add_card_in(g, x, 152, 364, 418, tone="white", radius=16, accent_top=col)
            C.add_chip_in(g, x + 22, 174, 320, 34, title, tone=tone, size=16.5)
            C.add_arrow_in(g, o[0], o[1], a[0], a[1], color=SKY, width=3.2)
            C.add_arrow_in(g, o[0], o[1], b[0], b[1], color=col, width=3.2)
            g.circle(o[0], o[1], 5.5, fill=C.TEXT, stroke="#FFFFFF", stroke_width=1.5)
            C.add_rich_text_in(g, x + 22, 444, 320, "a·b = |a| |b| cos(θ)", size=17.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_chip_in(g, x + 22, 502, 320, 36, desc, tone=tone, size=15.5)
    C.add_callout(s, "s6-call", 64, 594, 1152, 54, "常用神技：判断点 P 是否在端点 A, B 之间，只要共线且 `dot(A - P, B - P) <= 0`！", tone="mint", size=18.0)
    save_slide(s, 6, "dot_visual")


def _s07_cross_visual() -> None:
    s = make_slide(7, "几何直觉 · 二维叉积", "叉积看“左转还是右转” + 平行四边形有向面积")
    with s.group("s7-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        cases = [
            ("a × b > 0 · 左转", 64, "mint", (130, 396), (340, 396), (220, 266), "b 在 a 的逆时针左侧"),
            ("a × b == 0 · 共线", 458, "amber", (504, 336), (630, 336), (766, 336), "同向或反向平行共线"),
            ("a × b < 0 · 右转", 852, "pink", (920, 276), (1130, 276), (1010, 406), "b 在 a 的顺时针右侧"),
        ]
        for title, x, tone, o, a, b, desc in cases:
            col = C.TONES[tone]["strong"]
            C.add_card_in(g, x, 152, 364, 418, tone="white", radius=16, accent_top=col)
            C.add_chip_in(g, x + 22, 174, 320, 34, title, tone=tone, size=16.5)
            if "共线" in title:
                C.add_arrow_in(g, 504, 318, 636, 318, color=SKY, width=3.4)
                C.add_arrow_in(g, 504, 356, 766, 356, color=col, width=3.4)
                g.circle(504, 318, 5.0, fill=C.TEXT, stroke="#FFFFFF", stroke_width=1.4)
                g.circle(504, 356, 5.0, fill=C.TEXT, stroke="#FFFFFF", stroke_width=1.4)
                C.add_rich_text_in(g, 646, 304, 36, "a", size=15.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
                C.add_rich_text_in(g, 774, 342, 36, "b", size=15.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
            else:
                C.add_arrow_in(g, o[0], o[1], a[0], a[1], color=SKY, width=3.4)
                C.add_arrow_in(g, o[0], o[1], b[0], b[1], color=col, width=3.4)
                g.circle(o[0], o[1], 5.5, fill=C.TEXT, stroke="#FFFFFF", stroke_width=1.5)
            C.add_rich_text_in(g, x + 22, 444, 320, "a×b = |a| |b| sin(θ)", size=17.0, bold=True, color=C.TEXT, align="center", leading=1.0)
            C.add_chip_in(g, x + 22, 502, 320, 36, desc, tone=tone, size=15.5)
    C.add_callout(s, "s7-call", 64, 594, 1152, 54, "绝对铁律：叉积不满足交换律，而是反交换 `a × b = -(b × a)`！顺序一反符号就翻。", tone="pink", size=18.0)
    save_slide(s, 7, "cross_visual")


def _s08_sgn_table() -> None:
    s = make_slide(8, "工程规范 · 符号归一化", "用 sgn(v) 把巨大的 __int128 压成 {-1, 0, +1}")
    with s.group("s8-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "为什么不能直接 s1 * s2 乘叉积？", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "每个叉积本身已经高达 8 × 10^{18}",
            "若直接把两个叉积相乘，结果达 6 × 10^{37}！",
            "即便 __int128 也会瞬间溢出变负数",
            "先经过 `sgn(v) = (v > 0) - (v < 0)` 归一化",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "s1 * s2 只在 {-1, 0, +1} 里乘，永不溢出！", tone="mint", size=15.0)
    with s.group("s8-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_table_in(
            g, 648, 152, 568, 344,
            headers=["输入 v", "v > 0", "v < 0", "sgn(v) 返回"],
            rows=[
                ["v = +10^{18}", "1", "0", "+1"],
                ["v = 0", "0", "0", "0"],
                ["v = -10^{18}", "0", "1", "-1"],
            ],
            col_widths=[180, 110, 110, 168],
            row_tones=["mint", "slate", "pink"],
        )
        C.add_chip_in(g, 648, 514, 568, 36, "一行写法：int sgn(i128 v) { return (v>0)-(v<0); }", tone="sky", size=15.0)
    C.add_callout(s, "s8-call", 64, 594, 1152, 54, "浮点版 sgn 只需加 eps：if (fabs(v) < Eps) return 0; return v > 0 ? 1 : -1;", tone="sky", size=18.0)
    save_slide(s, 8, "sgn_table")


def _s09_dot_vs_cross() -> None:
    s = make_slide(9, "能力对比 · 点积 vs 叉积", "遇到几何问题，0.5 秒判断该掏哪个积")
    with s.group("s9-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["维度", "点积 a · b", "叉积 a × b"],
            rows=[
                ["代数公式", "x1*x2 + y1*y2", "x1*y2 - y1*x2"],
                ["三角函数", "|a| |b| cos(θ)", "|a| |b| sin(θ)"],
                ["交换律", "满足（a·b = b·a）", "反交换（a×b = -b×a）"],
                ["核心用途", "判垂直、夹角锐钝、投影、点在段内", "判共线、左右转、三角形面积、极角序"],
                ["等于 0 含义", "两向量垂直（或有零向量）", "两向量平行共线（或有零向量）"],
            ],
            col_widths=[210, 460, 482],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s9-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "记法：点积管“前后垂直”，叉积管“左右面积”！", tone="sky", size=16.0)
    C.add_callout(s, "s9-call", 64, 594, 1152, 54, "两者合体：cross == 0 且 dot <= 0，就是零误差的“点在线段上”判定！", tone="mint", size=18.0)
    save_slide(s, 9, "dot_vs_cross")


def _s10_base_code() -> None:
    add_code_slide(
        10, "基础模板 · seg_intersect.cpp (L4-19)", "全整数计算几何黄金起手式",
        "base_code", SEG_CODE, "seg_intersect.cpp", 4, 17, [5, 12, 16],
        "起手 4 件套", [
            "typedef __int128 i128;",
            "struct Pt { ll x, y; };",
            "重载 operator- 得到向量",
            "cross 与 dot 强转 i128",
        ],
        "可复用性", "这 20 行直接拷贝到任何计算几何整数题，从此告别斜率与 eps！",
        "注意：如果要用 cout 直接打印 i128，需要自己写 print 函数（或转 long double 输出）。", "sky",
    )


def _s11_part1_recap() -> None:
    s = make_slide(11, "阶段小结 · 过渡", "掌握了点积与叉积，就能解决 80% 平面位置关系！")
    with s.group("s11-grid", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "绝不除斜率", "pink", "dy1/dx1 改成 dy1*dx2，sqrt 改成平方比较，彻底告别 NaN 与 eps。"),
            ("2", "__int128 护体", "violet", "强转必须写在乘法第一个因子前：(i128)a.x * b.y。"),
            ("3", "叉积定左右", "mint", "a×b > 0 逆时针左转，== 0 共线，< 0 顺时针右转，反交换记牢。"),
            ("4", "sgn 防乘法炸", "sky", "两个叉积判异号前必须先 sgn() 压成 -1 / 0 / +1。"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 212
            y = card_with_badge(g, x, y0, 566, 192, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 8, 522, txt, size=18.0, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 144, 522, 30, f"几何铁律 {num} / 4", tone=tone, size=14.0)
    C.add_callout(s, "s11-call", 64, 594, 1152, 54, "下一节：点在线段上、快速排斥 + 跨立实验，拿下线段相交满分模板！", tone="sky", size=18.0)
    save_slide(s, 11, "part1_recap")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_float_trap()
    _s04_int128_rule()
    _s05_vec_ops()
    _s06_dot_visual()
    _s07_cross_visual()
    _s08_sgn_table()
    _s09_dot_vs_cross()
    _s10_base_code()
    _s11_part1_recap()
