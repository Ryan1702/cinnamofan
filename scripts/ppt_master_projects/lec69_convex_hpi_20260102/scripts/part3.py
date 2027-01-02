"""Lecture 69 Part 3 (slides 25-37): p4196_hpi.cpp walkthrough, sample trace, degenerate cases."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import HPI_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s25_p4196_stmt() -> None:
    s = make_slide(25, "母题实战 · 洛谷 P4196", "【模板】半平面交：求 n 个凸多边形的交集面积")
    with s.group("s25-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "题目要求与建模", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "给定 n 个凸多边形，总顶点数 <= 500",
            "把每个多边形拆成 m 条逆时针有向边（半平面）",
            "所有有向直线的左侧交集 = 所有多边形的公共交！",
            "最后用鞋带公式求出交集凸多边形面积（3 位小数）",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "若交集为空或退化为点/线，面积输出 0.000", tone="sky", size=14.5)
    with s.group("s25-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 174, 520, "样例：[0,4]^{2} 与 [2,6]^{2} 的交集 = [2,4]^{2}", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        g.path("M 750 290 L 930 290 L 930 470 L 750 470 Z", fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=2.4)
        g.path("M 840 200 L 1020 200 L 1020 380 L 840 380 Z", fill=C.TONES["amber"]["fill"], stroke=AMB, stroke_width=2.4)
        g.path("M 840 290 L 930 290 L 930 380 L 840 380 Z", fill=C.TONES["mint"]["fill"], stroke=MINT, stroke_width=3.2)
        C.add_rich_text_in(g, 840, 322, 90, "4.0", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_chip_in(g, 672, 514, 520, 34, "交集面积 = 2 × 2 = 4.000（绿色重叠区域！）", tone="mint", size=15.0)
    C.add_callout(s, "s25-call", 64, 594, 1152, 54, "输入多边形默认按逆时针给出；若题目未保证，可先算有向面积，负的就 reverse！", tone="sky", size=18.0)
    save_slide(s, 25, "p4196_stmt")


def _s26_hpi_code1() -> None:
    add_code_slide(
        26, "代码精讲 · p4196_hpi.cpp (1/4)", "Line 结构、onLeft()、inter() 与 cmpLine()",
        "hpi_code_1", HPI_CODE, "p4196_hpi.cpp", 23, 37, [24, 29, 30, 34, 36],
        "核心函数", [
            "onLeft 用 > -Eps 允许点落在边界线上",
            "inter 直接套用叉积比值 t 公式",
            "cmpLine 先比 atan2，同角最左优先",
        ],
        "为什么这里用 atan2？", "半平面交本身需要浮点求交，long double 版 atan2 足够精确且极短。",
        "同角判断 fabs(a.ang - b.ang) <= Eps 时，必须配合后续线性去重！", "sky",
    )


def _s27_hpi_code2() -> None:
    add_code_slide(
        27, "代码精讲 · p4196_hpi.cpp (2/4)", "极角排序、平行去重与初始化双端队列",
        "hpi_code_2", HPI_CODE, "p4196_hpi.cpp", 39, 50, [40, 44, 45, 47, 48],
        "关键细节", [
            "sort 按 cmpLine 排好所有半平面",
            "u[] 只留每个极角的第一条（最靠左！）",
            "deque q 存直线，deque p 存相邻交点",
        ],
        "边界检查", "注意去重循环必须用 `u.empty()` 保护首次插入。",
        "去重后 u[] 中所有相邻直线都不会同向平行，安心进入增量裁剪。", "mint",
    )


def _s28_hpi_code3() -> None:
    add_code_slide(
        28, "代码精讲 · p4196_hpi.cpp (3/4)", "增量循环：先弹队尾，再弹队头，入队算交点",
        "hpi_code_3", HPI_CODE, "p4196_hpi.cpp", 51, 66, [52, 57, 61, 65, 66],
        "顺序生死线", [
            "第 1 个 while：淘汰队尾非法交点",
            "第 2 个 while：淘汰队头非法交点",
            "平行反向相撞 cross <= Eps 返回空",
        ],
        "为什么要查 cross <= Eps？", "说明当前直线和前一条刚好反向平行且无公共区域，直接无解！",
        "整个增量循环均摊 O(n)，每条直线最多入队出队各 1 次。", "violet",
    )


def _s29_hpi_code4() -> None:
    add_code_slide(
        29, "代码精讲 · p4196_hpi.cpp (4/4)", "闭环裁剪与返回凸多边形顶点（L68-79）",
        "hpi_code_4", HPI_CODE, "p4196_hpi.cpp", 68, 79, [70, 75, 77, 78],
        "收尾三步", [
            "用队头直线 q.front() 再裁队尾交点",
            "若直线数 <= 2，返回空 vector",
            "补上末交点 inter(q.back(), q.front())",
        ],
        "面积计算", "主函数对返回的顶点列表套用鞋带公式 fabs(s2) / 2 保留 3 位小数输出。",
        "记住：最终队列里直线 <= 2 条说明交集退化为空/点/线，直接输出 0.000！", "amber",
    )


def _s30_hpi_degen() -> None:
    s = make_slide(30, "半平面交 · 常见变形", "无界区域、退化点线与严格不等式怎么办？")
    with s.group("s30-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "交集无界（开放）", "sky", "题目未封闭时，预先插入 4 条超大包围盒边（±1e6 或 ±1e9）强制闭合。"),
            ("2", "交集为空或面积为 0", "pink", "当 q.size() <= 2 或出现反向平行且间距为负时，直接返回空集合。"),
            ("3", "要求严格开集 (< 0)", "violet", "把 `onLeft` 的判定阈值从 `> -Eps` 改为 `> Eps`（但注意极点退化题仍需二分检验）。"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, y + 18, 324, txt, size=18.0, color=C.TEXT, leading=1.48)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["加包围盒", "判 q<=2", "调 Eps 符号"][i], tone=tone, size=14.5)
    C.add_callout(s, "s30-call", 64, 594, 1152, 54, "提示：在 P4196 等“多边形核”问题里，半平面交常与**二分答案**联合使用（如最大内切圆半径）！", tone="sky", size=18.0)
    save_slide(s, 30, "hpi_degen")


def _s31_hpi_apps() -> None:
    s = make_slide(31, "经典建模 · 半平面交能解哪些题？", "只要约束能写成 Ax + By + C <= 0，就是半平面交！")
    with s.group("s31-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["经典题目", "约束转化为半平面", "解题框架"],
            rows=[
                ["洛谷 P4196《半平面交》", "每个凸多边形各边取左侧", "直接 HPI + 鞋带公式"],
                ["POJ 3130 / 多边形的核", "简单多边形所有边取左侧", "判 HPI 非空即可"],
                ["最大内切圆（二分半径 R）", "每条边向内平移距离 R", "二分 R + check(HPI 非空)"],
                ["线性不等式组可行域", "ax + by <= c 转为方向向量", "HPI + 超大包围盒"],
                ["观察者可见区域", "障碍边两端连线向内切割", "HPI 实时维护可见域"],
            ],
            col_widths=[320, 440, 392],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s31-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "万能公式：把直线 ax + by + c >= 0 写成 p = 任一点, v = (b, -a)，其左侧恰好满足 >= 0！", tone="violet", size=15.0)
    C.add_callout(s, "s31-call", 64, 594, 1152, 54, "法向量口诀：ax + by >= c 的方向向量是 (b, -a)，验算叉积 (b,-a)×(x,y) = ay+bx? 不，取 (-b, a) 验算即知！", tone="amber", size=17.5)
    save_slide(s, 31, "hpi_apps")


def _s32_closest_pair_intro() -> None:
    s = make_slide(32, "经典分治 · 平面最近点对", "给定 n <= 2×10^{5} 个点，如何 O(n log n) 求最近距离？")
    with s.group("s32-flow", bounds=Rect(64, 168, 1152, 160)) as g:
        steps = [
            ("1. 按 x 排序", "二分劈成左右两半", "sky"),
            ("2. 递归左右", "d = min(dL, dR)", "violet"),
            ("3. 筛中线带", "仅留 |x - midX| < d", "mint"),
            ("4. 有限比对", "y 差 < d 最多看 6 点", "amber"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
    with s.group("s32-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=SKY)
        C.add_rich_text_in(g, 88, 376, 1104, "如何把合并复杂度严格压到 O(n)？", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "递归返回时顺手用**归并排序**把当前区间按 y 升序排好（O(n)）",
            "不要在合并层调用 sort（会退化成 O(n log^{2} n)）",
            "用鸽巢原理证明：右侧 2d × d 矩形内最多装下 6 个间距 >= d 的点！",
        ], size=17.5, bullet_color=SKY, space_after=12)
        C.add_chip_in(g, 88, 526, 1104, 30, "主定理 T(n) = 2T(n/2) + O(n) = O(n log n)！", tone="mint", size=14.5)
    C.add_callout(s, "s32-call", 64, 594, 1152, 54, "下一页用一张 2d × d 格子图，让你 5 秒彻底看懂“为什么最多只需看 6 个点”！", tone="sky", size=18.0)
    save_slide(s, 32, "closest_pair_intro")


def _s33_closest_pigeonhole() -> None:
    s = make_slide(33, "鸽巢图解 · 平面最近点对", "左侧每个点向上 2d × d 矩形最多只能塞下 6 个右点")
    with s.group("s33-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=MINT)
        # Center vertical dividing line
        g.line(640, 186, 640, 486, stroke=PINK, stroke_width=2.8, dash="8 5")
        C.add_chip_in(g, 560, 174, 160, 30, "中线 x = midX", tone="pink", size=14.5)
        # Left d x d band (400..640) and right d x d band (640..880) split into 2x3 boxes
        g.rect(400, 236, 240, 216, rx=4, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=2.0)
        g.rect(640, 236, 240, 216, rx=4, fill=C.TONES["mint"]["fill"], stroke=MINT, stroke_width=2.0)
        for lx in [480, 560, 720, 800]:
            g.line(lx, 236, lx, 452, stroke=C.TEXT_MUTED, stroke_width=1.4, dash="4 4")
        g.line(400, 344, 880, 344, stroke=C.TEXT_MUTED, stroke_width=1.4, dash="4 4")
        # 6 corners in right band
        for px, py in [(640, 236), (760, 236), (880, 236), (640, 452), (760, 452), (880, 452)]:
            g.circle(px, py, 6.5, fill=MINT, stroke="#FFFFFF", stroke_width=1.6)
        g.circle(640, 452, 8, fill=SKY, stroke="#FFFFFF", stroke_width=2.0)
        C.add_rich_text_in(g, 412, 460, 216, "宽 d（左侧点集）", size=15.0, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 652, 460, 216, "宽 d（最多 6 个候选点）", size=15.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_chip_in(g, 92, 512, 1088, 36, "把 2d × d 切成 6 个小矩形，任意同格两点距离 <= d，因此每个点最多只需往后比对常数个点！", tone="mint", size=15.5)
    C.add_callout(s, "s33-call", 64, 594, 1152, 54, "实测技巧：也可按 y 排序时把点集打乱或用 set 扫描线（同样 O(n log n) 且代码更短）。", tone="mint", size=18.0)
    save_slide(s, 33, "closest_pigeonhole")


def _s34_algo_compare() -> None:
    s = make_slide(34, "全景总表 · 进阶几何四大名阵", "复杂度、精度与代码量一目了然")
    with s.group("s34-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["算法", "时间复杂度", "推荐精度", "代码量", "核心数据结构"],
            rows=[
                ["Andrew 单调链凸包", "O(n log n)", "整数题用 i128", "约 30 行", "排序 + 单调栈"],
                ["旋转卡壳（直径/宽度）", "O(n)", "i128 + dist2", "约 15 行", "双指针（需严格凸）"],
                ["半平面交 HPI", "O(n log n)", "long double + Eps", "约 40 行", "极角序 + deque"],
                ["平面最近点对", "O(n log n)", "ll / long double", "约 40 行", "分治归并 / 扫描线"],
            ],
            col_widths=[280, 180, 230, 150, 312],
            row_tones=["sky", "mint", "violet", "amber"],
        )
    with s.group("s34-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "记住：半平面交是唯一必须用浮点除法的，其余三个全都能 100% 整数化！", tone="sky", size=15.5)
    C.add_callout(s, "s34-call", 64, 594, 1152, 54, "考场策略：几何题永远先写小样例可视化验证方向（顺/逆时针），再交评测机！", tone="sky", size=18.0)
    save_slide(s, 34, "algo_compare")


def _s35_pitfalls_1() -> None:
    s = make_slide(35, "避坑指南 · 凸包与旋转卡壳 (1/2)", "这 3 个 bug 能让完美模板瞬间 WA / RE")
    with s.group("s35-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("1", "上凸壳 while 写成 >= 2", [
                ("触发原因", "直接复制下凸壳代码", "slate"),
                ("错误写法", "while (h.size() >= 2)", "pink"),
                ("正确写法", "while (h.size() > low)", "mint"),
                ("自检口诀", "上凸壳必须护底", "sky"),
            ], "pink"),
            ("2", "n == 1 时无条件 pop_back", [
                ("触发原因", "忘判退化单点", "slate"),
                ("错误写法", "h.pop_back();", "pink"),
                ("正确写法", "if(h.size()>1) h.pop_back()", "mint"),
                ("自检口诀", "单点勿弹空 RE", "sky"),
            ], "amber"),
            ("3", "旋转卡壳 while 写成 >=", [
                ("触发原因", "平行边面积相等", "slate"),
                ("错误写法", "while (area1 >= area2)", "pink"),
                ("正确写法", "while (area1 > area2)", "mint"),
                ("自检口诀", "严格大于防死循环", "sky"),
            ], "pink"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s35-call", 64, 594, 1152, 54, "写完 Andrew 凸包先默念三遍：`size_t low = h.size();`、`> low`、`> 1`！", tone="pink", size=18.0)
    save_slide(s, 35, "pitfalls_1")


def _s36_pitfalls_2() -> None:
    s = make_slide(36, "避坑指南 · 半平面交红线 (2/2)", "写半平面交最容易栽的三大坑")
    with s.group("s36-p", bounds=Rect(64, 152, 1152, 418)) as g:
        rows = [
            ("4", "忘做平行线去重", [
                ("触发原因", "两同向线 cross == 0", "slate"),
                ("错误写法", "sort 后直接进队列", "pink"),
                ("正确写法", "同角只留最靠左一条", "mint"),
                ("自检口诀", "先去重再求交", "sky"),
            ], "violet"),
            ("5", "弹队头与弹队尾顺序反", [
                ("触发原因", "随意调换两个 while", "slate"),
                ("错误写法", "先 pop_front 再 pop_back", "pink"),
                ("正确写法", "先 pop_back 再 pop_front", "mint"),
                ("自检口诀", "先尾后头再闭环", "sky"),
            ], "sky"),
            ("6", "顺时针多边形未 reverse", [
                ("触发原因", "误信输入全为逆时针", "slate"),
                ("错误写法", "直接取 edge 左侧", "pink"),
                ("正确写法", "有向面积<0先 reverse", "mint"),
                ("自检口诀", "左手边才是内部", "sky"),
            ], "violet"),
        ]
        for i, (num, title, cols, bt) in enumerate(rows):
            C.add_pitfall_row_in(g, 64, 152 + i * 142, 1152, 130, num, title, cols, badge_tone=bt)
    C.add_callout(s, "s36-call", 64, 594, 1152, 54, "记忆口诀：“左严排前面，先尾后头再闭环，最后 q <= 2 判空”！", tone="sky", size=18.0)
    save_slide(s, 36, "pitfalls_2")


def _s37_quiz() -> None:
    s = make_slide(37, "课堂快检 · 当堂巩固", "4 道核心判断题，检验是否真正掌握几何本质")
    with s.group("s37-q", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "凸包上共线点保留会影响旋转卡壳吗？", "pink", "会！可能出现零向量或相邻边平行导致卡死，旋转卡壳前必须 <= 0 去共线并去重。"),
            ("2", "Andrew 上凸壳能从 n-1 开始扫吗？", "amber", "不行，p[n-1] 已在下凸壳末尾；从 n-2 开始才不会把最右点重复压栈两次。"),
            ("3", "HPI 为什么必须补“头切尾”闭环裁剪？", "violet", "因为极角扫完一圈后，队头那条最早的直线还没有机会去裁掉队尾新产生的非法点！"),
            ("4", "平面最近点对合并层能直接调 sort 吗？", "sky", "不建议：会变成 O(n log^{2} n)；改用归并排序顺手维护 y 有序，严格 O(n log n)。"),
        ]
        for i, (num, q, tone, ans) in enumerate(items):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, q, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, y + 8, 522, ans, size=17.5, color=C.TEXT, leading=1.42)
            C.add_chip_in(g, x + 22, y0 + 148, 522, 30, "吃透原理 · 绝不靠背", tone=tone, size=14.0)
    C.add_callout(s, "s37-call", 64, 594, 1152, 54, "答对第 3 题说明你已彻底理解半平面交双端队列的闭环不变性！", tone="mint", size=18.0)
    save_slide(s, 37, "quiz")


def build_part3() -> None:
    _s25_p4196_stmt()
    _s26_hpi_code1()
    _s27_hpi_code2()
    _s28_hpi_code3()
    _s29_hpi_code4()
    _s30_hpi_degen()
    _s31_hpi_apps()
    _s32_closest_pair_intro()
    _s33_closest_pigeonhole()
    _s34_algo_compare()
    _s35_pitfalls_1()
    _s36_pitfalls_2()
    _s37_quiz()
