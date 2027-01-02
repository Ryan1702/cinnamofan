"""Lecture 68 Part 3 (slides 23-33): Shoelace area, Winding Number PIP, poly_area_pip.cpp."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import PIP_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s23_poly_conv() -> None:
    s = make_slide(23, "多边形基础 · 顶点序", "逆时针（CCW）为正面积，顺时针（CW）为负面积")
    with s.group("s23-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "多边形存储约定", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "按边界顺序存进 `vector<Pt> poly(n)`",
            "相邻顶点取模连接：`poly[i]` → `poly[(i+1) % n]`",
            "逆时针顺序时，多边形内部永远在每条有向边的左侧",
            "若题目没说顺逆时针，面积取绝对值即可",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "重要约定：有向边左手边 = 内部（为半平面交铺路）", tone="sky", size=14.5)
    with s.group("s23-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 174, 520, "逆时针四边形（CCW，面积为正）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        pts = [(760, 430, "P0"), (1080, 430, "P1"), (1040, 250, "P2"), (810, 270, "P3")]
        g.path("M 760 430 L 1080 430 L 1040 250 L 810 270 Z", fill=C.TONES["mint"]["fill"], stroke=MINT, stroke_width=2.8)
        for i in range(4):
            x1, y1, l1 = pts[i]
            x2, y2, _ = pts[(i + 1) % 4]
            dx, dy = x2 - x1, y2 - y1
            d = (dx * dx + dy * dy) ** 0.5
            C.add_arrow_in(g, x1 + dx * 0.2, y1 + dy * 0.2, x1 + dx * 0.78, y1 + dy * 0.78, color=MINT, width=2.8)
            g.circle(x1, y1, 7, fill=SKY, stroke="#FFFFFF", stroke_width=1.8)
            C.add_rich_text_in(g, x1 - 16, y1 + (12 if i < 2 else -30), 36, l1, size=15.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 672, 514, 520, 34, "沿箭头行走时，绿色内部始终保持在你的左手边！", tone="mint", size=14.5)
    C.add_callout(s, "s23-call", 64, 594, 1152, 54, "记住“逆时针左手边为内”，第 69 讲凸包与半平面交全部沿用这一黄金方向！", tone="mint", size=18.0)
    save_slide(s, 23, "poly_conv")


def _s24_shoelace_hero() -> None:
    s = make_slide(24, "面积计算 · 鞋带公式", "凹凸多边形通用：累加叉积，绝对值除 2 即面积")
    with s.group("s24-fbg", bounds=Rect(64, 152, 1152, 120)) as g:
        C.add_card_in(g, 64, 152, 1152, 120, tone="violet", radius=16)
    C.add_formula(s, "s24-f1", r"2S = \left| \sum_{i=0}^{n-1} P_{i} \times P_{(i+1) \bmod n} \right|", 88, 166, 1104, 92, size=22.0)
    with s.group("s24-cards", bounds=Rect(64, 296, 1152, 276)) as g:
        items = [
            ("1", "正负三角形抵消", "sky", "把原点 O 和每条有向边连成三角形 OP_{i}P_{i+1}。逆时针扫过加面积，顺时针扫过减面积，外部空白完美抵消！"),
            ("2", "整数面积必为半整数", "mint", "整点多边形的 2 倍面积 `area2` 永远是精确整数！因此最终面积小数部分只能是 `.0` 或 `.5`！"),
            ("3", "原点位置任意选", "amber", "无需把原点放在多边形内部——即便多边形远离原点，正负抵消依然分毫不差。"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 296, 368, 276, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 10, 324, txt, size=17.5, color=C.TEXT, leading=1.45)
            C.add_chip_in(g, x + 22, 520, 324, 30, f"鞋带公式特性 · {num}/3", tone=tone, size=14.0)
    C.add_callout(s, "s24-call", 64, 594, 1152, 54, "工程建议：如果只比较两个多边形面积谁大谁小，直接比 `area2` 整数值，永不除以 2！", tone="violet", size=18.0)
    save_slide(s, 24, "shoelace_hero")


def _s25_shoelace_visual() -> None:
    s = make_slide(25, "面积直觉 · 抵消图解", "逆时针边涂正绿，顺时针边涂负粉，多余自动归零")
    with s.group("s25-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=SKY)
        ox, oy = 180, 440
        p0, p1, p2 = (440, 420), (880, 380), (620, 220)
        # Negative triangle O-P0-P2 vs positive triangles
        g.path(f"M {ox} {oy} L {p0[0]} {p0[1]} L {p1[0]} {p1[1]} Z", fill=C.TONES["mint"]["fill"], stroke=MINT, stroke_width=1.4, dash="5 4")
        g.path(f"M {ox} {oy} L {p1[0]} {p1[1]} L {p2[0]} {p2[1]} Z", fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.4, dash="5 4")
        g.path(f"M {p0[0]} {p0[1]} L {p1[0]} {p1[1]} L {p2[0]} {p2[1]} Z", fill=C.TONES["violet"]["fill"], stroke=VIO, stroke_width=3.0)
        g.circle(ox, oy, 7, fill=C.TEXT, stroke="#FFFFFF", stroke_width=1.8)
        C.add_rich_text_in(g, ox - 36, oy + 10, 72, "原点 O", size=15.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        for (px, py), lbl in [(p0, "P0"), (p1, "P1"), (p2, "P2")]:
            g.circle(px, py, 7, fill=VIO, stroke="#FFFFFF", stroke_width=1.8)
            C.add_rich_text_in(g, px - 18, py - 28, 36, lbl, size=15.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 92, 178, 380, 34, "+ O→P0→P1 + O→P1→P2（扫过外部）", tone="mint", size=16.0)
        C.add_chip_in(g, 760, 178, 380, 34, "- O→P2→P0（反向减去外部三角形！）", tone="pink", size=16.0)
        C.add_chip_in(g, 92, 514, 1048, 38, "代数总和：正三角形之和减去负三角形，不多不少恰好等于紫色三角形 P0P1P2 的真实面积！", tone="violet", size=16.0)
    C.add_callout(s, "s25-call", 64, 594, 1152, 54, "凹多边形同样成立：凹进去的那块会被反向边精准“抠”掉！", tone="mint", size=18.0)
    save_slide(s, 25, "shoelace_visual")


def _s26_ray_trap() -> None:
    s = make_slide(26, "点在多边形内 · 射线陷阱", "向右发射水平射线数交点？遇到顶点就翻车！")
    with s.group("s26-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=PINK)
        C.add_rich_text_in(g, 88, 172, 512, "陷阱 1：射线恰好擦过尖角顶点", size=19.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        g.path("M 260 240 L 420 340 L 260 440 L 480 440 L 480 240 Z", fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=2.6)
        C.add_arrow_in(g, 130, 340, 560, 340, color=PINK, width=2.8, dash="7 5")
        g.circle(130, 340, 7, fill=PINK, stroke="#FFFFFF", stroke_width=1.8)
        g.circle(420, 340, 7, fill=AMB, stroke="#FFFFFF", stroke_width=1.8)
        C.add_rich_text_in(g, 116, 354, 28, "P", size=15.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_chip_in(g, 88, 514, 512, 34, "交点被两条相邻边同时数 2 次，奇偶瞬间颠倒！", tone="pink", size=14.5)
    with s.group("s26-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 172, 520, "破局规则：下闭上开 [minY, maxY)", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 672, 224, 520, [
            "规定每条边的下端点“算相交”（<= 0）",
            "规定每条边的上端点“不算相交”（> 0）",
            "尖角 V 位于上方 → 算 2 次？不，上端全排除 = 0 次！",
            "折角穿过射线 → 一边算下端，一边算上端 = 恰 1 次！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "水平边自动满足 d1==d2==0，直接被忽略！", tone="mint", size=14.5)
    C.add_callout(s, "s26-call", 64, 594, 1152, 54, "更优雅的升级：把奇偶计数换成带方向的 Winding Number（环绕数），连交点除法都不用算！", tone="violet", size=18.0)
    save_slide(s, 26, "ray_trap")


def _s27_wn_intuition() -> None:
    s = make_slide(27, "点在多边形内 · 环绕数", "Winding Number：站在 P 点转头看边界绕了我几圈")
    with s.group("s27-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=VIO)
        C.add_rich_text_in(g, 88, 174, 1104, "向右发射射线：向上穿过且 P 在边左侧 wn++；向下穿过且 P 在边右侧 wn--", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_card_in(g, 92, 232, 512, 248, tone="mint", radius=16)
        C.add_rich_text_in(g, 116, 252, 464, "向上穿越（+1）", size=20.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 420, 420, 420, 296, color=MINT, width=3.8)
        g.circle(260, 360, 8, fill=SKY, stroke="#FFFFFF", stroke_width=2.0)
        C.add_arrow_in(g, 272, 360, 520, 360, color=PINK, width=2.4, dash="6 4")
        C.add_rich_text_in(g, 120, 434, 456, "k = cross(B-A, P-A) > 0 且 a.y <= p.y < b.y", size=15.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_card_in(g, 676, 232, 512, 248, tone="pink", radius=16)
        C.add_rich_text_in(g, 700, 252, 464, "向下穿越（-1）", size=20.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 980, 296, 980, 420, color=PINK, width=3.8)
        g.circle(820, 360, 8, fill=SKY, stroke="#FFFFFF", stroke_width=2.0)
        C.add_arrow_in(g, 832, 360, 1100, 360, color=MINT, width=2.4, dash="6 4")
        C.add_rich_text_in(g, 704, 434, 456, "k = cross(B-A, P-A) < 0 且 b.y <= p.y < a.y", size=15.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 92, 508, 1096, 38, "判断结果：先用 onSeg 判在边界（0），否则 wn != 0 为严格内部（1），wn == 0 为外部（-1）！", tone="violet", size=15.5)
    C.add_callout(s, "s27-call", 64, 594, 1152, 54, "最大优点：全程纯整数 `cross` 和 `y` 比较，顺时针/逆时针输入多边形都 100% 适用！", tone="mint", size=18.0)
    save_slide(s, 27, "wn_intuition")


def _s28_pip_code1() -> None:
    add_code_slide(
        28, "代码精讲 · poly_area_pip.cpp (1/2)", "精确整数 area2() 求多边形 2 倍面积",
        "pip_code_1", PIP_CODE, "poly_area_pip.cpp", 28, 35, [28, 30, 32, 33],
        "关键细节", [
            "累加 i128 防大坐标溢出",
            "(i + 1) % n 自动闭合最后一条边",
            "取绝对值兼容顺/逆时针输入",
        ],
        "输出技巧", "最后输出 (long double)s2 / 2 保留 1 位小数，精确到 .0 或 .5。",
        "只要所有顶点都是整点，s2 永远是精确整数，零误差！", "sky",
    )


def _s29_pip_code2() -> None:
    add_code_slide(
        29, "代码精讲 · poly_area_pip.cpp (2/2)", "纯整数 Winding Number 判点在多边形内",
        "pip_code_2", PIP_CODE, "poly_area_pip.cpp", 36, 51, [42, 44, 46, 48, 50],
        "三返回值约定", [
            "return 0：点在边界上 (ON)",
            "return 1：严格在内部 (IN)",
            "return -1：严格在外部 (OUT)",
        ],
        "为什么先查 onSeg？", "边界点会让 cross == 0，先特判返回 0 就能让后面的 wn 逻辑清爽无比！",
        "背下这 14 行 `inPolygon`，从此所有凹多边形点内判定再也不怕水平边和顶点！", "mint",
    )


def _s30_pip_trace() -> None:
    s = make_slide(30, "样例手推 · 正方形 [0,4]×[0,4]", "核对 3 个询问点 P = (2,2), (4,2), (5,5)")
    with s.group("s30-tbl", bounds=Rect(64, 152, 1152, 290)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 290,
            headers=["询问点 P", "onSeg 命中", "向上穿边 (wn++)", "向下穿边 (wn--)", "最终 wn", "输出"],
            rows=[
                ["(2, 2)", "否", "右边 (4,0)→(4,4): k>0, d1<=0<d2", "无", "+1", "IN"],
                ["(4, 2)", "是 (右边上)", "提前返回 0", "-", "0", "ON"],
                ["(5, 5)", "否", "无 (y=5 高于所有边)", "无", "0", "OUT"],
            ],
            col_widths=[140, 160, 390, 212, 130, 120],
            row_tones=["mint", "amber", "pink"],
        )
    with s.group("s30-bot", bounds=Rect(64, 468, 1152, 102)) as g:
        C.add_chip_in(g, 64, 480, 1152, 42, "多边形面积验证：s2 = |0 + 16 + 16 + 0| = 32，输出 32 / 2 = 16.0！", tone="sky", size=16.0)
    C.add_callout(s, "s30-call", 64, 594, 1152, 54, "提示：若是**凸多边形**且询问 q = 10^{5} 次，后续可学二分三角扇做到 O(log n) 单次查询！", tone="violet", size=18.0)
    save_slide(s, 30, "pip_trace")


def _s31_part3_recap() -> None:
    s = make_slide(31, "算法选型 · 多边形工具箱", "一般多边形 O(n) vs 凸多边形 O(log n)")
    with s.group("s31-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["任务", "适用多边形", "算法", "复杂度", "推荐精度"],
            rows=[
                ["求面积", "任意简单多边形", "鞋带公式 area2", "O(n)", "i128 整数"],
                ["点内判定（单次/中量）", "任意简单多边形", "Winding Number", "O(n)", "i128 整数"],
                ["点内判定（海量查询）", "严格/非严格凸包", "以 P0 为中心二分扇区", "O(log n)", "i128 整数"],
            ],
            col_widths=[250, 230, 290, 160, 222],
            row_tones=["sky", "mint", "violet"],
        )
    with s.group("s31-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="sky", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "为什么二分凸包也能纯整数？", size=19.5, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 506, 1104, "固定逆时针凸包起点 P0，用叉积判断向量 P0→P 落在哪两条相邻射线 P0→Pi 与 P0→P(i+1) 之间，再判一次 P 是否在边 Pi→P(i+1) 左侧即可！", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s31-call", 64, 594, 1152, 54, "最后一站：零误差极角排序！学会它，就解锁了扫描线与半平面交的钥匙！", tone="sky", size=18.0)
    save_slide(s, 31, "part3_recap")


def _s32_pip_dual_code() -> None:
    add_code_slide(
        32, "完整对照 · poly_area_pip.cpp", "读入多边形、输出面积与 IN / ON / OUT",
        "pip_code_main", PIP_CODE, "poly_area_pip.cpp", 62, 77, [63, 64, 70, 71, 73, 75],
        "整份程序只有 1 处浮点", [
            "area2 返回精确 __int128",
            "输出时才做 (long double)s2 / 2",
            "点内判定返回 1 / 0 / -1",
        ],
        "精度总结", "10^{9} 坐标下面积小数位只能是 .0 或 .5，绝对精准零误差！",
        "把 inPolygon 与 area2 合并进你的几何模板书，遇到任意简单多边形直接套用！", "sky",
    )


def _s33_polar_intro() -> None:
    s = make_slide(33, "极角排序 · 问题引入", "把平面上所有向量按逆时针方向绕原点排成一圈")
    with s.group("s33-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "atan2 浮点排序的三大隐患", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "当两点坐标接近 10^{9} 且几乎共线时",
            "double 类型的 atan2(y, x) 会算出完全相等的值",
            "导致 sort 违背严格弱序（严重时触发 RE/TLE）",
            "而且 atan2 速度慢，10^{5} 个点排序比叉积慢 3~5 倍",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "目标：0 次 atan2、0 个 double，纯整数排序！", tone="pink", size=14.5)
    with s.group("s33-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "纯整数极角排序的“两步法”", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "为什么不能只比 cross(a, b) > 0？",
            "反例：三向量 0°, 120°, 240° 会形成循环偏序！",
            "破局：先把平面劈成“上半平面 (0)”与“下半平面 (1)”",
            "同一半平面内夹角 < 180°，cross(a, b) > 0 严格传递！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "先比 half(a) < half(b)，同半平面再比 cross(a,b)>0", tone="mint", size=14.5)
    C.add_callout(s, "s33-call", 64, 594, 1152, 54, "严格弱序提示：半平面切分把 360° 圈切开成两个 180° 半圈，彻底消灭循环偏序！", tone="violet", size=18.0)
    save_slide(s, 33, "polar_intro")


def build_part3() -> None:
    _s23_poly_conv()
    _s24_shoelace_hero()
    _s25_shoelace_visual()
    _s26_ray_trap()
    _s27_wn_intuition()
    _s28_pip_code1()
    _s29_pip_code2()
    _s30_pip_trace()
    _s31_part3_recap()
    _s32_pip_dual_code()
    _s33_polar_intro()
