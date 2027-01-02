"""Lecture 68 Part 4 (slides 34-44): Polar sort visual, code, pitfalls, quiz, card & next."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import POLAR_CODE, add_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s34_half_plane_visual() -> None:
    s = make_slide(34, "极角排序 · 上下半平面", "从 +x 轴逆时针扫一整圈：[0, π) 为 0，[π, 2π) 为 1")
    with s.group("s34-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=SKY)
        cx, cy = 640, 356
        g.rect(140, 196, 1000, 160, rx=14, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=1.4, dash="6 4")
        g.rect(140, 356, 1000, 144, rx=14, fill=C.TONES["amber"]["fill"], stroke=AMB, stroke_width=1.4, dash="6 4")
        C.add_arrow_in(g, 160, cy, 1120, cy, color=C.TEXT, width=2.4)
        C.add_arrow_in(g, cx, 490, cx, 206, color=C.TEXT, width=2.4)
        g.circle(cx, cy, 7, fill=VIO, stroke="#FFFFFF", stroke_width=2.0)
        C.add_chip_in(g, 176, 214, 310, 36, "half == 0（上半）[0°, 180°)", tone="sky", size=16.0)
        C.add_chip_in(g, 176, 444, 310, 36, "half == 1（下半）[180°, 360°)", tone="amber", size=16.0)
        pts = [(840, 356, "1: (1,0)", MINT), (640, 240, "2: (0,1)", SKY), (440, 356, "3: (-1,0)", VIO), (640, 466, "4: (0,-1)", PINK)]
        for px, py, lbl, col in pts:
            C.add_arrow_in(g, cx, cy, px, py, color=col, width=3.2)
            g.circle(px, py, 7, fill=col, stroke="#FFFFFF", stroke_width=1.8)
            lx = px + 14 if px >= cx else px - 108
            ly = py - 24 if py <= cy else py + 6
            g.rect(lx, ly, 94, 24, rx=6, fill="#FFFFFF", stroke=col, stroke_width=1.2)
            C.add_rich_text_in(g, lx, ly + 3, 94, lbl, size=13.5, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_chip_in(g, 176, 514, 928, 36, "边界归属：+x 轴 (y==0 && x>0) 归入 half=0；-x 轴 (y==0 && x<0) 归入 half=1！", tone="violet", size=16.0)
    C.add_callout(s, "s34-call", 64, 594, 1152, 54, "输入陷阱：原点 (0, 0) 没有方向角，排序前务必先过滤 `if (p.x != 0 || p.y != 0)`！", tone="pink", size=18.0)
    save_slide(s, 34, "half_plane_visual")


def _s35_polar_tiebreak() -> None:
    s = make_slide(35, "极角排序 · 严格弱序细节", "两向量同方向共线时（cross == 0），必须破平局！")
    with s.group("s35-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "为什么共线要加 dist2(a) < dist2(b)？", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "比如凸包/极角扫描时，同方向有多点排在一条射线上",
            "按到原点距离平方从小到大排，保证最远点在最后",
            "避免调用 sqrt()，纯整数 dist2 = x^{2} + y^{2}",
            "注意 10^{9} 坐标的 dist2 需开 i128（最大 2×10^{18}）",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "dist2 也用 i128：永不溢出！", tone="sky", size=15.0)
    with s.group("s35-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "极角排序的三大高阶应用", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "极角双指针滑窗：统计夹角 <= α 的点对数量",
            "半平面交前置步：对有向直线按方向向量极角排序",
            "Graham 扫描法求凸包 / 平面扫描线旋转统计",
            "提示：双指针扫环时，把排好序的数组倍长复制一份！",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "倍长技巧：绕过 360° → 0° 边界接缝！", tone="mint", size=15.0)
    C.add_callout(s, "s35-call", 64, 594, 1152, 54, "极角序比较器只需记住三行：先比 half，再比 cross > 0，最后比 dist2 < dist2！", tone="mint", size=18.0)
    save_slide(s, 35, "polar_tiebreak")


def _s36_polar_code1() -> None:
    add_code_slide(
        36, "代码精讲 · polar_sort.cpp (1/2)", "零误差 half() 与 cmpPolar() 比较器",
        "polar_code_1", POLAR_CODE, "polar_sort.cpp", 19, 34, [21, 27, 30, 32, 33],
        "严格弱序检查", [
            "ha != hb 时直接返回 ha < hb",
            "同半平面内 cross > 0 代表逆时针靠前",
            "共线 cross == 0 时按 dist2 从近到远",
        ],
        "绝不返回 <=", "如果两向量完全重合，dist2(a) < dist2(b) 返回 false，严格满足 C++ sort 要求！",
        "把原点 P0 当极点时，只需把 a, b 改成 a - P0 与 b - P0 即可！", "sky",
    )


def _s37_polar_code2() -> None:
    add_code_slide(
        37, "代码精讲 · polar_sort.cpp (2/2)", "过滤原点并完成排序输出",
        "polar_code_2", POLAR_CODE, "polar_sort.cpp", 35, 50, [46, 47, 49],
        "工程习惯", [
            "输入时直接跳过 (0, 0) 原点",
            "vector 动态存有效向量",
            "sort 复杂度 O(n log n)",
        ],
        "样例输出顺序", "输入 (0,-1),(1,0),(0,1),(-1,0) → 输出 (1,0)→(0,1)→(-1,0)→(0,-1)。",
        "对比 atan2：同为 O(n log n)，但纯整数版速度更快且在 10^{9} 坐标下绝不翻车！", "mint",
    )


def _s38_pitfalls_1() -> None:
    s = make_slide(38, "避坑指南 · 计算几何红线 (1/2)", "整数计算几何最常见的三大低级崩溃")
    with s.group("s38-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("1", "强转 i128 括住整个乘法", [
                ("触发原因", "误以为外层强转有效", "slate"),
                ("错误写法", "(i128)(a.x * b.y)", "pink"),
                ("正确写法", "(i128)a.x * b.y", "mint"),
                ("自检口诀", "强转贴紧左因子", "sky"),
            ], "pink"),
            ("2", "直接相乘两个叉积判异号", [
                ("触发原因", "忘算二次乘法量级", "slate"),
                ("错误写法", "cross1 * cross2 < 0", "pink"),
                ("正确写法", "sgn(c1) * sgn(c2) < 0", "mint"),
                ("自检口诀", "先 sgn 再相乘", "sky"),
            ], "amber"),
            ("3", "快速排斥误写 <= 号", [
                ("触发原因", "边界符号手滑", "slate"),
                ("错误写法", "max(ax,bx) <= min(cx,dx)", "pink"),
                ("正确写法", "max(ax,bx) < min(cx,dx)", "mint"),
                ("自检口诀", "严格小于才分离", "sky"),
            ], "pink"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s38-call", 64, 594, 1152, 54, "写完计算几何模板后，第一件事是把所有 `a.x * b.y` 都检查一遍 `(i128)` 位置！", tone="pink", size=18.0)
    save_slide(s, 38, "pitfalls_1")


def _s39_pitfalls_2() -> None:
    s = make_slide(39, "避坑指南 · 计算几何红线 (2/2)", "多边形与极角排序的三大隐形坑")
    with s.group("s39-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("4", "面积提前除以 2 丢精度", [
                ("触发原因", "习惯函数内返回 double", "slate"),
                ("错误写法", "double area() { return s/2; }", "pink"),
                ("正确写法", "i128 area2() 最后除 2", "mint"),
                ("自检口诀", "全程保 2 倍整数", "sky"),
            ], "violet"),
            ("5", "极角排序忘滤原点 (0,0)", [
                ("触发原因", "零向量无定义极角", "slate"),
                ("错误写法", "直接全部 push_back", "pink"),
                ("正确写法", "if (x!=0 || y!=0) push", "mint"),
                ("自检口诀", "先删原点再排序", "sky"),
            ], "sky"),
            ("6", "极角比较器只判 cross > 0", [
                ("触发原因", "忘记 360° 会循环", "slate"),
                ("错误写法", "return cross(a, b) > 0;", "pink"),
                ("正确写法", "先比 half() 再比 cross", "mint"),
                ("自检口诀", "切半圈破循环序", "sky"),
            ], "violet"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s39-call", 64, 594, 1152, 54, "只要遇 sort 报段错误 RE，90% 是极角比较器违背严格弱序（没切半平面或用了 <=）！", tone="sky", size=18.0)
    save_slide(s, 39, "pitfalls_2")


def _s40_quiz() -> None:
    s = make_slide(40, "课堂快检 · 当堂巩固", "4 道计算几何直觉题，秒答检验理解")
    with s.group("s40-q", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "cross((1,0), (0,1)) 等于多少？", "mint", "1*1 - 0*0 = +1 > 0，说明 (0,1) 在 (1,0) 的逆时针左侧！"),
            ("2", "点在退化线段 A==B 上怎么判？", "sky", "cross(A-P, A-P) 恒为 0；dot(A-P, A-P) <= 0 等价于 P == A，完美兼容！"),
            ("3", "整点多边形面积可能出现 .25 吗？", "violet", "不可能。鞋带公式 2S 是纯整数，所以面积 S 只能是 .0 或 .5！"),
            ("4", "向量 (-5, 0) 的 half 值是 0 还是 1？", "amber", "按 y>0 || (y==0 && x>0) 判为 0，故 -x 轴 (-5, 0) 归入 half == 1（π 弧度）。"),
        ]
        for i, (num, q, tone, ans) in enumerate(items):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, q, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, y + 8, 522, ans, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, "零公式死记 · 用几何画面回答", tone=tone, size=14.0)
    C.add_callout(s, "s40-call", 64, 594, 1152, 54, "答对全部 4 题，说明你已经真正具备了“整数计算几何”的底层直觉！", tone="mint", size=18.0)
    save_slide(s, 40, "quiz")


def _s41_homework() -> None:
    s = make_slide(41, "课后演练 · 巩固清单", "把 3 套纯整数几何板子练到闭眼敲出")
    with s.group("s41-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题号 / 平台", "题目名称", "核心练习点", "难度"],
            rows=[
                ["CSES 2190", "Line Segment Intersection", "快速排斥 + 跨立 + onSeg", "★★"],
                ["CSES 2191", "Polygon Area", "鞋带公式 area2 (__int128)", "★★"],
                ["CSES 2192", "Point in Polygon", "Winding Number + 边界特判", "★★★"],
                ["AtCoder ABC", "Polar Angle Sort 类题", "半平面切分 + 叉积 + dist2", "★★★"],
                ["CF 1284E", "New Year and Castle", "极角排序 + 双指针计数神题", "★★★★"],
            ],
            col_widths=[200, 320, 460, 172],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s41-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "CSES Geometry 题单是全网最好的零误差整数几何练兵场，强烈推荐连刷 2189–2192！", tone="sky", size=15.5)
    C.add_callout(s, "s41-call", 64, 594, 1152, 54, "提示：CSES 几何题坐标直逼 10^{9}，是检验 `__int128` 基本功的绝佳试金石！", tone="sky", size=18.0)
    save_slide(s, 41, "homework")


def _s42_card_ops() -> None:
    s = make_slide(42, "速查卡片 · 1 / 2", "精确整数向量核心公式速记")
    with s.group("s42-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "基础积与符号", "sky", "cross = x1*y2 - y1*x2\ndot = x1*x2 + y1*y2\ndist2 = x*x + y*y\nsgn = (v>0) - (v<0)"),
            ("2", "点线与相交", "mint", "onSeg: cross==0 && dot<=0\n排斥: max<min 判 4 次\n跨立: s1*s2<0 && s3*s4<0\n特判: 4 次 onSeg 兜底"),
            ("3", "多边形与极角", "violet", "area2 = |∑ Pi × P(i+1)|\nWN: 上穿+1 下穿-1\nhalf: y>0||(y==0&&x>0)\n极角: half → cross>0 → d2"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 36, 324, txt.replace("∑", "sum"), size=18.0, bold=True, color=C.TEXT, leading=1.9)
            C.add_chip_in(g, x + 22, 514, 324, 34, "全部整数运算 · 零 eps 依赖", tone=tone, size=14.5)
    C.add_callout(s, "s42-call", 64, 594, 1152, 54, "把这 3 张卡打印进 ICPC 模板书第 1 页，平面几何入门稳如泰山！", tone="violet", size=18.0)
    save_slide(s, 42, "card_ops")


def _s43_card_precision() -> None:
    s = make_slide(43, "速查卡片 · 2 / 2", "ICPC 几何模板精度选型红绿灯")
    with s.group("s43-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "绿", "优先全整数 + __int128", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "点线关系、线段相交、多边形面积",
            "点在多边形内（Winding Number）",
            "极角排序、凸包、旋转卡壳（最大距离平方）",
            "能不除法就不除法，能不开方就不开方",
        ], size=17.5, bullet_color=MINT, space_after=16)
        C.add_chip_in(g, 88, 514, 512, 34, "零误差，调试时间节省 70%！", tone="mint", size=15.0)
    with s.group("s43-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "黄", "必须用 long double + Eps", tone="amber", accent_top=AMB)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "直线交点坐标（涉及除法 cross / cross）",
            "半平面交（每一步增量都要算新交点）",
            "圆与圆/线交点、公切线、旋转角度",
            "推荐 typedef long double ld; Eps = 1e-10;",
        ], size=17.5, bullet_color=AMB, space_after=16)
        C.add_chip_in(g, 672, 514, 520, 34, "仅在真正需要交点/角度时才切入浮点！", tone="amber", size=15.0)
    C.add_callout(s, "s43-call", 64, 594, 1152, 54, "黄金策略：先全整数算到最后一刻，只有输出/求交才进入 `long double`！", tone="sky", size=18.0)
    save_slide(s, 43, "card_precision")


def _s44_next_lec() -> None:
    s = make_slide(44, "下讲预告 · 第 69 讲", "给平面上的钉子绷上橡皮筋，再拿菜刀切出可行域！")
    with s.group("s44-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "凸包与旋转卡壳", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "Andrew 单调链求凸包（下凸壳 + 上凸壳）",
            "去共线 <= 0 与保共线 < 0 的细节差异",
            "旋转卡壳双指针 O(n) 求凸包直径",
            "洛谷 P2742《二维凸包》与 P1452《旋转卡壳》",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "几何进阶两大招牌算法！", tone="sky", size=14.5)
    with s.group("s44-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "半平面交与最近点对", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "半平面交：有向直线左侧交集（多边形核）",
            "双端队列增量法：先弹队尾、再弹队头、最后闭环",
            "洛谷 P4196《半平面交》完整手推与模板",
            "平面最近点对：中线 2d × d 窗口最多 6 点鸽巢",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "Stage 5 进度：已完成 18 / 21 讲", tone="mint", size=14.5)
    C.add_callout(s, "s44-call", 64, 594, 1152, 54, "下一讲（第 69 讲）：计算几何 II，完整征服凸包、旋转卡壳与半平面交！", tone="sky", size=18.5)
    save_slide(s, 44, "next_lec")


def build_part4() -> None:
    _s34_half_plane_visual()
    _s35_polar_tiebreak()
    _s36_polar_code1()
    _s37_polar_code2()
    _s38_pitfalls_1()
    _s39_pitfalls_2()
    _s40_quiz()
    _s41_homework()
    _s42_card_ops()
    _s43_card_precision()
    _s44_next_lec()
