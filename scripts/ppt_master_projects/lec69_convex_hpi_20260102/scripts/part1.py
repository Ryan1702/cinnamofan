"""Lecture 69 Part 1 (slides 1-12): Cover, roadmap, convex hull intuition & Andrew monotone chain."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import ANDREW_CODE, PROJ, TOTAL, add_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s01_cover() -> None:
    s = C.new_slide(PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip=f"Stage 5 · 第 69 讲 · 共 {TOTAL} 页",
        title_lines=["计算几何 II：", "凸包、旋转卡壳与半平面交"],
        subtitle_en="Convex Hull, Calipers & Half-Plane Intersection",
        intro="从橡皮筋绷钉子的凸包，到平行双尺旋转卡壳，再用半平面双端队列切出任意凸可行域。",
        tags=[("Andrew 单调链", "sky"), ("旋转卡壳", "mint"), ("半平面交", "violet"), ("最近点对", "amber")],
        title_size=46.0,
        chip_w=308.0,
    )
    try:
        C.add_chip_in(pv, 760, 152, 212, 32, "凸包：逆时针左转链", tone="sky", size=14.5)
        C.add_chip_in(pv, 986, 152, 206, 32, "旋转卡壳：O(n) 对踵点", tone="mint", size=14.0)
        # Convex hull polygon
        hull = [(810, 390), (920, 480), (1100, 450), (1150, 300), (990, 220), (830, 270)]
        d_str = "M " + " L ".join(f"{x} {y}" for x, y in hull) + " Z"
        pv.path(d_str, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=2.8)
        # Parallel caliper lines
        pv.line(776, 410, 960, 506, stroke=PINK, stroke_width=2.2, dash="7 5")
        pv.line(950, 198, 1170, 312, stroke=PINK, stroke_width=2.2, dash="7 5")
        # Diameter dashed
        pv.line(810, 390, 1150, 300, stroke=MINT, stroke_width=2.6, dash="6 4")
        # Inner non-hull points
        for ix, iy in [(930, 340), (1010, 360), (960, 410), (1030, 295)]:
            pv.circle(ix, iy, 5, fill=C.TEXT_MUTED, stroke="#FFFFFF", stroke_width=1.4)
        for hx, hy in hull:
            pv.circle(hx, hy, 6.5, fill=SKY, stroke="#FFFFFF", stroke_width=1.8)
        pv.circle(810, 390, 7.5, fill=MINT, stroke="#FFFFFF", stroke_width=2.0)
        pv.circle(1150, 300, 7.5, fill=MINT, stroke="#FFFFFF", stroke_width=2.0)
        C.add_chip_in(pv, 760, 540, 432, 34, "排序 + 单调栈 / 双端队列 · 几何三大名阵", tone="violet", size=14.5)
    finally:
        pv.__exit__(None, None, None)
    save_slide(s, 1, "cover")


def _s02_roadmap() -> None:
    s = make_slide(2, "学习路线 · 本讲全景", "三大经典几何算法 + 平面最近点对鸽巢分治")
    cols = [
        ("1", "Andrew 凸包", "sky", "橡皮筋建模", ["凸包与凹凸判定", "按 (x, y) 排序扫两趟", "下凸壳 + 上凸壳弹栈", "P2742 周长完整代码"]),
        ("2", "旋转卡壳", "mint", "O(n) 双指针", ["平行支撑线与对踵点", "叉积比面积替代距离", "双指针单调性证明", "P1452 直径平方代码"]),
        ("3", "半平面交 HPI", "violet", "双端队列", ["有向直线左侧交集", "极角排序与平行去重", "尾→头→闭环 3 步裁剪", "P4196 面积模板代码"]),
        ("4", "最近点对与实战", "amber", "分治与选型", ["2d × d 窗口最多 6 点", "四大算法横评与选型", "工程避坑六大红线", "速查卡与下讲预告"]),
    ]
    with s.group("s2-cols", bounds=Rect(64, 152, 1152, 412)) as g:
        for i, (num, title, tone, tag, items) in enumerate(cols):
            x = 64 + i * 294
            y = card_with_badge(g, x, 152, 270, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_chip_in(g, x + 20, y, 134, 30, tag, tone=tone, size=14.5)
            C.add_bullets_in(g, x + 20, y + 48, 230, items, size=16.5, bullet_color=C.TONES[tone]["strong"], space_after=16)
            C.add_chip_in(g, x + 20, 514, 230, 32, f"第 {i + 1} 阶段核心模块", tone=tone, size=14.0)
    C.add_callout(s, "s2-call", 64, 594, 1152, 54, "贯穿全文的唯一武器：叉积 cross > 0 表示“向左拐”（逆时针保持凸性）！", tone="sky", size=18.5)
    save_slide(s, 2, "roadmap")


def _s03_hull_intuition() -> None:
    s = make_slide(3, "二维凸包 · 核心直觉", "拿一根橡皮筋绷住木板上的所有钉子")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "凸包的三大等价定义", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "几何版：包含所有点且面积/周长最小的凸多边形",
            "物理版：橡皮筋松手收缩后紧贴的最外圈钉子",
            "代数版：逆时针绕一圈，每个拐角都严格向左转",
            "目标：给定 n 个点，O(n log n) 按逆时针输出顶点",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "内部点全被屏蔽，只剩边界上的极值顶点", tone="sky", size=15.0)
    with s.group("s3-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=MINT)
        C.add_rich_text_in(g, 672, 174, 520, "左转保留（凸） vs 右转弹出（凹）", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        # Left turn
        C.add_arrow_in(g, 710, 356, 820, 326, color=MINT, width=3.2)
        C.add_arrow_in(g, 820, 326, 880, 236, color=MINT, width=3.2)
        C.add_chip_in(g, 700, 392, 190, 32, "cross > 0：左转保留", tone="mint", size=14.5)
        # Right turn
        C.add_arrow_in(g, 956, 326, 1056, 266, color=PINK, width=3.2)
        C.add_arrow_in(g, 1056, 266, 1156, 366, color=PINK, width=3.2)
        C.add_arrow_in(g, 956, 326, 1156, 366, color=SKY, width=2.4, dash="6 4")
        g.circle(1056, 266, 7, fill=PINK, stroke="#FFFFFF", stroke_width=1.8)
        C.add_chip_in(g, 956, 392, 210, 32, "cross <= 0：弹出中间点", tone="pink", size=14.5)
        C.add_chip_in(g, 672, 514, 520, 34, "Andrew 算法只需按 x 排序，扫两趟单调栈！", tone="violet", size=15.0)
    C.add_callout(s, "s3-call", 64, 594, 1152, 54, "为什么优先选 Andrew 单调链而不是 Graham 极角法？不用选基点、不用极角排序，短且稳！", tone="mint", size=18.0)
    save_slide(s, 3, "hull_intuition")


def _s04_andrew_flow() -> None:
    s = make_slide(4, "Andrew 单调链 · 4 步总流程", "从左到右扫下凸壳，再从右到左扫上凸壳")
    with s.group("s4-flow", bounds=Rect(64, 168, 1152, 160)) as g:
        steps = [
            ("1. 双关键字排序", "x 升序，同 x 按 y 升", "sky"),
            ("2. 扫下凸壳", "i = 0..n-1 右转弹栈", "mint"),
            ("3. 扫上凸壳", "i = n-2..0 护底弹栈", "violet"),
            ("4. 弹尾闭合", "pop_back 去重复起点", "amber"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
    with s.group("s4-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=SKY)
        C.add_rich_text_in(g, 88, 376, 1104, "为什么上凸壳的 while 条件是 `h.size() > low` 而不是 `>= 2`？", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "记下下凸壳完成后的栈大小 `size_t low = h.size();`",
            "上凸壳至少要保留下凸壳的全部顶点 + 当前新加的至少 1 个点才能谈拐角",
            "写 `h.size() >= 2` 会把刚辛苦求好的下凸壳顶点全部误弹光！",
        ], size=17.5, bullet_color=SKY, space_after=12)
        C.add_chip_in(g, 88, 526, 1104, 30, "收尾：`if (h.size() > 1) h.pop_back();` 弹出重复入栈的最左起点 p[0]！", tone="amber", size=14.5)
    C.add_callout(s, "s4-call", 64, 594, 1152, 54, "复杂度：排序 O(n log n) + 每个点最多入栈出栈 1 次 O(n) = 总时间 O(n log n)！", tone="mint", size=18.0)
    save_slide(s, 4, "andrew_flow")


def _s05_lower_hull_vis() -> None:
    s = make_slide(5, "单调栈图解 · 下凸壳扫过", "从左到右：一旦新点让栈顶向右拐，立刻弹出栈顶")
    with s.group("s5-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=MINT)
        pts = [(160, 420, "0"), (380, 310, "1"), (620, 450, "2"), (860, 390, "3"), (1080, 270, "4")]
        # Rejected edge 0-1-2
        g.line(160, 420, 380, 310, stroke=PINK, stroke_width=2.2, dash="6 4")
        g.line(380, 310, 620, 450, stroke=PINK, stroke_width=2.2, dash="6 4")
        # Kept lower hull 0-2-3-4
        C.add_arrow_in(g, 160, 420, 610, 449, color=MINT, width=3.4)
        C.add_arrow_in(g, 620, 450, 852, 392, color=MINT, width=3.4)
        C.add_arrow_in(g, 860, 390, 1072, 274, color=MINT, width=3.4)
        for px, py, lbl in pts:
            col = PINK if lbl == "1" else MINT
            C.add_graph_node_in(g, px, py, 20, lbl, tone="pink" if lbl == "1" else "mint", size=16.5)
        C.add_chip_in(g, 290, 232, 220, 32, "点 1 被点 2 弹出！", tone="pink", size=15.0)
        C.add_chip_in(g, 92, 504, 1088, 38, "判断 cross(1 - 0, 2 - 0) < 0（右转/上凸），弹出 1 号点，直接连 0 → 2 保持下凸壳左转！", tone="mint", size=15.5)
    C.add_callout(s, "s5-call", 64, 594, 1152, 54, "记法：扫下凸壳就像在最底下一层用直线“兜住”所有点，任何鼓上去的包都要压平。", tone="mint", size=18.0)
    save_slide(s, 5, "lower_hull_vis")


def _s06_upper_hull_vis() -> None:
    s = make_slide(6, "单调栈图解 · 上凸壳回扫", "从 n-2 倒扫回 0：同一套左转规则自然封闭成逆时针！")
    with s.group("s6-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=VIO)
        # Lower hull already fixed
        g.line(160, 410, 620, 450, stroke=SKY, stroke_width=2.6)
        g.line(620, 450, 1080, 300, stroke=SKY, stroke_width=2.6)
        # Upper hull moving right to left
        C.add_arrow_in(g, 1080, 300, 740, 224, color=VIO, width=3.4)
        C.add_arrow_in(g, 740, 224, 380, 246, color=VIO, width=3.4)
        C.add_arrow_in(g, 380, 246, 168, 404, color=VIO, width=3.4)
        for px, py, lbl, tn in [(160, 410, "0", "sky"), (620, 450, "2", "sky"), (1080, 300, "4", "sky"), (740, 224, "u", "violet"), (380, 246, "1", "violet")]:
            C.add_graph_node_in(g, px, py, 20, lbl, tone=tn, size=16.5)
        C.add_chip_in(g, 92, 504, 1088, 38, "两趟拼接结果：0 → 2 → 4 → u → 1（弹出尾部的重复 0），天然构成严格逆时针凸包！", tone="violet", size=15.5)
    C.add_callout(s, "s6-call", 64, 594, 1152, 54, "为什么从 n-2 开始而不是 n-1？因为最右点 p[n-1] 已经在下凸壳末尾入了栈！", tone="violet", size=18.0)
    save_slide(s, 6, "upper_hull_vis")


def _s07_collinear_choice() -> None:
    s = make_slide(7, "细节辨析 · 共线点取舍", "<= 0 去掉边上共线点，还是 < 0 保留共线点？")
    with s.group("s7-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["弹栈条件", "边界共线点", "凸包顶点个数", "典型适用场景"],
            rows=[
                ["cross <= Eps（或 <= 0）", "全部弹出删除", "最少（严格凸）", "求周长、面积、旋转卡壳（主力推荐！）"],
                ["cross < -Eps（或 < 0）", "全部保留在边上", "可能包含共线点", "题目要求“输出所有边界上的木桩/点”"],
            ],
            col_widths=[270, 200, 230, 452],
            row_tones=["mint", "amber"],
        )
    with s.group("s7-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="pink", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "警告：旋转卡壳前必须用 `<= 0` 去共线 + 去重！", size=19.5, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 506, 1104, "如果凸包边上有共线点，相邻两点叉积差会变成 0，可能干扰旋转卡壳的 `while` 推进逻辑；同时重复点会制造零向量！", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s7-call", 64, 594, 1152, 54, "默认写 `<= 0` 最安全；唯有题目明说“保留共线点”才改 `< 0`（且需先 unique 去重）。", tone="sky", size=18.0)
    save_slide(s, 7, "collinear_choice")


def _s08_degenerate() -> None:
    s = make_slide(8, "边界检查 · 退化点集", "n = 1、n = 2、所有点重合或全共线时怎么办？")
    with s.group("s8-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "n == 1 或全重合", "sky", "若提前 unique 去重，h.size() == 1；周长为 0，面积为 0，最远距离平方为 0。"),
            ("2", "n == 2 或全共线", "mint", "用 <= 0 弹栈后，h 恰好只剩最左端和最右端 2 个端点！P2742 周长公式算出 2*dist(p0, p1) 恰好正确。"),
            ("3", "h.size() > 1 才 pop", "violet", "收尾必须写 `if (h.size() > 1) h.pop_back();`，防止 n==1 时把唯一顶点弹空导致 RE！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, y + 18, 324, txt, size=18.0, color=C.TEXT, leading=1.48)
            C.add_chip_in(g, x + 22, 514, 324, 34, f"退化防护 · {num}/3", tone=tone, size=14.5)
    C.add_callout(s, "s8-call", 64, 594, 1152, 54, "写完凸包必测三组极端小样例：1 个点、2 个相同点、5 个共线点！", tone="amber", size=18.0)
    save_slide(s, 8, "degenerate")


def _s09_p2742_code1() -> None:
    add_code_slide(
        9, "代码精讲 · p2742_andrew.cpp (1/3)", "排序与下凸壳构建（L31-46）",
        "p2742_code_1", ANDREW_CODE, "p2742_andrew.cpp", 31, 46, [33, 38, 41, 46],
        "关键细节", [
            "按 x 升序，同 x 按 y 升序排序",
            "h.size() >= 2 才能取倒数两点",
            "cross(b - a, p[i] - a) <= Eps 弹出 b",
        ],
        "精度选型", "洛谷 P2742 坐标为实数，故使用 long double + Eps = 1e-10；整数题改用 i128 更稳！",
        "下凸壳扫完后，h[0] 是最左下方点，h.back() 是最右上方点。", "sky",
    )


def _s10_p2742_code2() -> None:
    add_code_slide(
        10, "代码精讲 · p2742_andrew.cpp (2/3)", "上凸壳回扫与弹尾去重（L48-63）",
        "p2742_code_2", ANDREW_CODE, "p2742_andrew.cpp", 48, 63, [48, 49, 51, 54, 61],
        "核心三行", [
            "size_t low = h.size(); 锁定下凸壳",
            "while (h.size() > low) 护住下凸壳",
            "if (h.size() > 1) h.pop_back();",
        ],
        "防越界提醒", "注意循环从 int i = n - 2 倒扫到 >= 0（i 绝不能用 unsigned size_t，否则死循环！）。",
        "这就是 Andrew 单调链的全部核心代码，仅 28 行就能拿下所有二维凸包题。", "mint",
    )


def _s11_p2742_code3() -> None:
    add_code_slide(
        11, "代码精讲 · p2742_andrew.cpp (3/3)", "调用 convexHull 计算凸包周长（L65-80）",
        "p2742_code_3", ANDREW_CODE, "p2742_andrew.cpp", 65, 80, [74, 77, 78, 79],
        "收尾步骤", [
            "读入 n 个实数点并调用 convexHull",
            "用 hypot 计算相邻两点欧氏距离",
            "循环累加 (i + 1) % m 自动闭合末边",
        ],
        "小技巧", "std::hypot(dx, dy) 比 sqrt(dx*dx + dy*dy) 抗溢出能力更强！",
        "样例 5 点正方形 + 中心点 (2,2)：中心点被内部淘汰，输出周长 16.00。", "violet",
    )


def _s12_part1_recap() -> None:
    s = make_slide(12, "阶段小结 · 过渡", "凸包求好了，如何 O(n) 找到最远的两个点？")
    with s.group("s12-cards", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "暴力枚举 O(n^{2})", "pink", "当凸包顶点数 m = 5 × 10^{4} 时，枚举所有点对需要 1.25 × 10^{9} 次运算，直接 TLE！"),
            ("2", "几何观察：对踵点", "sky", "最远点对一定落在凸包的“对踵点”上：用两把平行直尺卡住凸包转动，直径必为某对支撑点距离。"),
            ("3", "双指针 O(n) 秒杀", "mint", "当底边 i 逆时针往前转一格时，距离它最远的顶点 j 也只会逆时针单调往前走，绝不回头！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["暴力已死", "平行直尺", "单调不回头"][i], tone=tone, size=15.0)
    C.add_callout(s, "s12-call", 64, 594, 1152, 54, "这就是计算几何最优雅的双指针算法之一——旋转卡壳（Rotating Calipers）！", tone="mint", size=18.0)
    save_slide(s, 12, "part1_recap")


def build_part1() -> None:
    _s01_cover()
    _s02_roadmap()
    _s03_hull_intuition()
    _s04_andrew_flow()
    _s05_lower_hull_vis()
    _s06_upper_hull_vis()
    _s07_collinear_choice()
    _s08_degenerate()
    _s09_p2742_code1()
    _s10_p2742_code2()
    _s11_p2742_code3()
    _s12_part1_recap()
