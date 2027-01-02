"""Lecture 68 Part 2 (slides 12-22): Point-on-segment, bounding box, straddle test, segIntersect."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import SEG_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s12_on_seg_visual() -> None:
    s = make_slide(12, "点线关系 · onSeg 判定", "点 P 在线段 AB 上的充要条件：共线 + 反向")
    with s.group("s12-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        cases = [
            ("情况 1：P 在线段内", 64, "mint", 130, 340, 350, 340, 240, 340, "cross=0, dot < 0 → YES"),
            ("情况 2：P 在延长线上", 458, "pink", 520, 340, 660, 340, 760, 340, "cross=0, dot > 0 → NO"),
            ("情况 3：P 偏离直线", 852, "amber", 910, 360, 1140, 360, 1020, 265, "cross != 0 → NO"),
        ]
        for title, x, tone, ax, ay, bx, by, px, py, tag in cases:
            col = C.TONES[tone]["strong"]
            C.add_card_in(g, x, 152, 364, 418, tone="white", radius=16, accent_top=col)
            C.add_chip_in(g, x + 22, 174, 320, 34, title, tone=tone, size=16.0)
            g.line(ax, ay, bx, by, stroke=SKY, stroke_width=4.0)
            g.circle(ax, ay, 7, fill=SKY, stroke="#FFFFFF", stroke_width=1.8)
            g.circle(bx, by, 7, fill=SKY, stroke="#FFFFFF", stroke_width=1.8)
            g.circle(px, py, 8, fill=col, stroke="#FFFFFF", stroke_width=2.0)
            C.add_rich_text_in(g, ax - 14, ay + 14, 28, "A", size=16.0, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx - 14, by + 14, 28, "B", size=16.0, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, px - 14, py - 30, 28, "P", size=16.0, bold=True, color=C.TONES[tone]["text"], align="center", leading=1.0)
            C.add_chip_in(g, x + 22, 504, 320, 36, tag, tone=tone, size=14.5)
    C.add_callout(s, "s12-call", 64, 594, 1152, 54, "端点特判：当 P == A 或 P == B 时，cross=0 且 dot=0 <= 0，自动返回 true！", tone="mint", size=18.0)
    save_slide(s, 12, "on_seg_visual")


def _s13_why_not_dist() -> None:
    s = make_slide(13, "避坑思考 · 为什么不用距离和", "PA + PB == AB？三次开方等于自找 WA！")
    with s.group("s13-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "×", "错误写法：浮点距离相加", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "dist(P, A) + dist(P, B) == dist(A, B)",
            "含 3 次 sqrt() 开方与 double 截断误差",
            "点 P 哪怕就在 AB 上，也可能差 1e-16 判错",
            "若为了容忍误差把 eps 放宽，又会误判近线点",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "绝对禁止在整数题里用 dist 相加判点在线段上", tone="pink", size=14.5)
    with s.group("s13-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "对", "黄金写法：叉积 + 点积", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "cross(A - P, B - P) == 0 （严格共线）",
            "dot(A - P, B - P) <= 0 （夹角 180° 或重合）",
            "只需要 6 次乘法、4 次减法，零浮点运算",
            "即使坐标达 10^{9} 也 100% 精确无误差",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "两行代码：cross == 0 && dot <= 0", tone="mint", size=15.0)
    C.add_callout(s, "s13-call", 64, 594, 1152, 54, "更惊喜：退化线段 A == B 时，该式依然正确（只有 P == A 时 dot == 0 返回 true）！", tone="sky", size=18.0)
    save_slide(s, 13, "why_not_dist")


def _s14_seg_overview() -> None:
    s = make_slide(14, "线段相交 · 两步滤波", "先用外包盒“快速排斥”，再用叉积“两次跨立”")
    with s.group("s14-flow", bounds=Rect(64, 168, 1152, 160)) as g:
        steps = [
            ("1. 快速排斥", "外包盒 X/Y 投影不交", "sky"),
            ("2. AB 跨立 CD", "s1 * s2 < 0", "mint"),
            ("3. CD 跨立 AB", "s3 * s4 < 0", "violet"),
            ("4. 端点特判", "4 次 onSeg 兜底", "amber"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
    with s.group("s14-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=SKY)
        C.add_rich_text_in(g, 88, 376, 1104, "为什么一定要先做快速排斥？", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "反例：两条共线但完全分离的线段 AB 与 CD，仅做跨立判不出分离！",
            "快速排斥同时顺便拦住了 95% 距离很远的无关线段，加速巨大",
            "只要加上 4 个 max/min 判断 + 4 次 onSeg，就能 100% 无死角覆盖所有共线与端点情形",
        ], size=17.5, bullet_color=SKY, space_after=12)
        C.add_chip_in(g, 88, 526, 1104, 30, "严格闭区间语义：哪怕只有一个端点相碰，也返回 true！", tone="mint", size=14.5)
    C.add_callout(s, "s14-call", 64, 594, 1152, 54, "若题目要求“严格内部相交（不含端点）”，只需删掉第 4 步 onSeg 特判！", tone="amber", size=18.0)
    save_slide(s, 14, "seg_overview")


def _s15_bbox_visual() -> None:
    s = make_slide(15, "第 1 步 · 快速排斥实验", "看两条线段的轴对齐矩形外包盒有没有重叠")
    with s.group("s15-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=PINK)
        C.add_rich_text_in(g, 88, 172, 512, "X 投影分离 → 一定不相交（秒退 false）", size=19.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        g.rect(112, 236, 160, 140, rx=8, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.8, dash="6 4")
        g.line(124, 362, 258, 252, stroke=SKY, stroke_width=3.6)
        g.rect(352, 266, 180, 140, rx=8, fill=C.TONES["amber"]["fill"], stroke=AMB, stroke_width=1.8, dash="6 4")
        g.line(366, 282, 518, 392, stroke=AMB, stroke_width=3.6)
        C.add_chip_in(g, 88, 514, 512, 34, "max(a.x, b.x) < min(c.x, d.x) → return false;", tone="pink", size=15.0)
    with s.group("s15-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 172, 520, "外包盒重叠 → 未必相交，进入跨立实验！", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        g.rect(744, 228, 340, 210, rx=8, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.8, dash="6 4")
        g.line(760, 424, 1068, 242, stroke=SKY, stroke_width=3.6)
        g.rect(780, 236, 120, 110, rx=8, fill=C.TONES["violet"]["fill"], stroke=VIO, stroke_width=1.8, dash="6 4")
        g.line(792, 250, 888, 330, stroke=VIO, stroke_width=3.6)
        C.add_chip_in(g, 672, 514, 520, 34, "外包盒相交只是必要条件，还要查两侧跨立", tone="mint", size=15.0)
    C.add_callout(s, "s15-call", 64, 594, 1152, 54, "共线分离的线段也会被快速排斥直接拦下，无需额外写共线区间求交！", tone="sky", size=18.0)
    save_slide(s, 15, "bbox_visual")


def _s16_straddle_visual() -> None:
    s = make_slide(16, "第 2 步 · 两次跨立实验", "C、D 必须在直线 AB 的异侧，且 A、B 也在 CD 的异侧")
    with s.group("s16-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 88, 172, 512, "双向都跨立：s1*s2 < 0 且 s3*s4 < 0", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        g.line(160, 416, 510, 246, stroke=SKY, stroke_width=3.8)
        g.line(210, 250, 460, 424, stroke=MINT, stroke_width=3.8)
        for px, py, lbl, col in [(160, 416, "A", SKY), (510, 246, "B", SKY), (210, 250, "C", MINT), (460, 424, "D", MINT)]:
            g.circle(px, py, 7, fill=col, stroke="#FFFFFF", stroke_width=1.8)
            C.add_rich_text_in(g, px - 14, py - 28, 28, lbl, size=16.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 88, 514, 512, 34, "C 在 AB 左侧 (+1)，D 在右侧 (-1) → 规范相交！", tone="mint", size=14.5)
    with s.group("s16-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=PINK)
        C.add_rich_text_in(g, 672, 172, 520, "只跨立一次：s1*s2 > 0 但 s3*s4 < 0", size=19.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        g.line(740, 430, 1080, 240, stroke=SKY, stroke_width=3.8)
        g.line(830, 242, 876, 306, stroke=PINK, stroke_width=3.8)
        g.line(876, 306, 940, 396, stroke=PINK, stroke_width=1.6, dash="6 4")
        for px, py, lbl, col in [(740, 430, "A", SKY), (1080, 240, "B", SKY), (830, 242, "C", PINK), (876, 306, "D", PINK)]:
            g.circle(px, py, 7, fill=col, stroke="#FFFFFF", stroke_width=1.8)
            C.add_rich_text_in(g, px - 14, py - 28, 28, lbl, size=16.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 672, 514, 520, 34, "只测一半会错把 CD 延长线相交当成线段相交！", tone="pink", size=14.5)
    C.add_callout(s, "s16-call", 64, 594, 1152, 54, "为什么叫“两次跨立”？一次管 C, D 夹住 AB，一次管 A, B 夹住 CD，缺一不可！", tone="violet", size=18.0)
    save_slide(s, 16, "straddle_visual")


def _s17_four_cases() -> None:
    s = make_slide(17, "边界全景 · 四种拓扑", "你的 segIntersect 必须一次通过全部 4 种情况")
    with s.group("s17-grid", bounds=Rect(64, 152, 1152, 418)) as g:
        cases = [
            ("1", "规范交叉", "mint", "s1*s2 < 0 且 s3*s4 < 0 → 直接返回 true。"),
            ("2", "T 型端点接触", "sky", "cross = 0 导致乘积为 0，由 onSeg(c, a, b) 接住返回 true。"),
            ("3", "共线重叠", "violet", "4 个 s 全为 0，由至少一个端点落在另一条线段内返回 true。"),
            ("4", "共线分离 / 平行", "pink", "外包盒分离在快速排斥阶段直接 return false。"),
        ]
        for i, (num, title, tone, txt) in enumerate(cases):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 10, 522, txt, size=18.0, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, f"拓扑情形 {num}/4 · 零死角覆盖", tone=tone, size=14.0)
    C.add_callout(s, "s17-call", 64, 594, 1152, 54, "写完线段相交后，必测这 4 组样例：叉字、T 字、共线重叠、共线分离！", tone="sky", size=18.0)
    save_slide(s, 17, "four_cases")


def _s18_seg_code1() -> None:
    add_code_slide(
        18, "代码精讲 · seg_intersect.cpp (1/3)", "sgn() 与零误差点在线段上 onSeg()",
        "seg_code_1", SEG_CODE, "seg_intersect.cpp", 22, 31, [24, 28, 30],
        "实现细节", [
            "sgn 返回 -1 / 0 / +1 避免二次乘法溢出",
            "onSeg 先判共线 cross == 0",
            "再判夹在中间 dot <= 0",
        ],
        "端点友好", "即使 p == a 或 p == b，cross == 0 且 dot == 0，正确返回 true。",
        "所有参数都是值传递的 16 字节 struct Pt，传参开销几乎为零！", "sky",
    )


def _s19_seg_code2() -> None:
    add_code_slide(
        19, "代码精讲 · seg_intersect.cpp (2/3)", "快速排斥实验（4 行 max/min 秒退）",
        "seg_code_2", SEG_CODE, "seg_intersect.cpp", 32, 42, [34, 36, 38, 40],
        "4 个条件", [
            "AB 最右 < CD 最左 → 不交",
            "CD 最右 < AB 最左 → 不交",
            "AB 最高 < CD 最低 → 不交",
            "CD 最高 < AB 最低 → 不交",
        ],
        "为什么写 < 而不是 <=？", "写 <= 会错杀端点相碰和共线贴合的线段！严格 < 才安全。",
        "快速排斥和后面的两次跨立互为补充，少写任何一个都会漏边界。", "mint",
    )


def _s20_seg_code3() -> None:
    add_code_slide(
        20, "代码精讲 · seg_intersect.cpp (3/3)", "两次跨立实验 + 4 次 onSeg 兜底",
        "seg_code_3", SEG_CODE, "seg_intersect.cpp", 41, 50, [42, 43, 44, 45, 46, 48],
        "最后一步", [
            "s1*s2 < 0 且 s3*s4 < 0 判规范相交",
            "否则补 4 次 onSeg 处理端点与共线",
            "主函数读入 4 点直接输出 YES / NO",
        ],
        "模板完整度", "仅 18 行纯整数逻辑，就能在任意大坐标下 100% 精确判定二维线段是否相交！",
        "对比浮点斜率法：零除零、零 NaN、零 eps 调参！", "violet",
    )


def _s21_seg_trace() -> None:
    s = make_slide(21, "样例手推 · 线段相交", "用 3 组代表性数据验证全部路径")
    with s.group("s21-tbl", bounds=Rect(64, 152, 1152, 310)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 310,
            headers=["线段 AB", "线段 CD", "快速排斥", "s1*s2 / s3*s4", "onSeg 触发", "结果"],
            rows=[
                ["(0,0)-(2,2)", "(0,2)-(2,0)", "通过", "-1 / -1 (均 < 0)", "无需", "YES"],
                ["(0,0)-(1,1)", "(2,2)-(3,3)", "拦截 (1 < 2)", "跳过", "跳过", "NO"],
                ["(0,0)-(2,0)", "(1,0)-(3,0)", "通过", "0 / 0", "onSeg(C,A,B)=1", "YES"],
            ],
            col_widths=[180, 180, 180, 220, 232, 160],
            row_tones=["mint", "pink", "sky"],
        )
    with s.group("s21-bot", bounds=Rect(64, 486, 1152, 84)) as g:
        C.add_chip_in(g, 64, 486, 1152, 42, "所有分支均已验证：规范交叉走跨立，共线分离走排斥，共线重叠走 onSeg！", tone="mint", size=16.0)
    C.add_callout(s, "s21-call", 64, 594, 1152, 54, "如果想进一步求两条直线的交点坐标，此时才需要转 long double 做一次除法！", tone="sky", size=18.0)
    save_slide(s, 21, "seg_trace")


def _s22_part2_recap() -> None:
    s = make_slide(22, "阶段小结 · 过渡", "下一站：从“两根线”升级到“n 边形”！")
    with s.group("s22-cards", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "面积怎么算？", "sky", "无需三角剖分烦琐分类，用鞋带公式 sum cross(p[i], p[i+1]) / 2 一行搞定凸凹多边形！"),
            ("2", "点在多边形内？", "violet", "传统射线法遇到顶点与水平边全是坑，改用纯整数 Winding Number（环绕数）零误差秒杀！"),
            ("3", "极角怎么排？", "amber", "不用慢且带误差的 atan2，上下半平面 + 叉积 + dist2 给出 100% 精确的逆时针顺序！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["鞋带公式", "环绕数法", "整数极角"][i], tone=tone, size=15.0)
    C.add_callout(s, "s22-call", 64, 594, 1152, 54, "注意：多边形面积在内部始终保留 2 倍整数值 `area2`，直到 cout 最后一行才除以 2！", tone="mint", size=18.0)
    save_slide(s, 22, "part2_recap")


def build_part2() -> None:
    _s12_on_seg_visual()
    _s13_why_not_dist()
    _s14_seg_overview()
    _s15_bbox_visual()
    _s16_straddle_visual()
    _s17_four_cases()
    _s18_seg_code1()
    _s19_seg_code2()
    _s20_seg_code3()
    _s21_seg_trace()
    _s22_part2_recap()
