"""Lecture 69 Part 2 (slides 13-24): Rotating calipers, antipodal pairs, P1452 code & extensions."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import CALIPERS_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s13_calipers_visual() -> None:
    s = make_slide(13, "旋转卡壳 · 平行双尺", "让一把游标卡尺贴着每条边旋转一圈，记录最大距离")
    with s.group("s13-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        C.add_card_in(g, 64, 152, 1152, 418, tone="white", radius=16, accent_top=MINT)
        hull = [(430, 440), (770, 440), (880, 320), (690, 220), (390, 290)]
        d_str = "M " + " L ".join(f"{x} {y}" for x, y in hull) + " Z"
        g.path(d_str, fill=C.TONES["sky"]["fill"], stroke=SKY, stroke_width=2.8)
        # Parallel support lines (bottom edge 430-770, top vertex 690,220)
        g.line(230, 440, 1020, 440, stroke=PINK, stroke_width=2.6, dash="8 5")
        g.line(230, 220, 1020, 220, stroke=PINK, stroke_width=2.6, dash="8 5")
        # Triangle area fill
        g.path("M 430 440 L 770 440 L 690 220 Z", fill=C.TONES["mint"]["fill"], stroke=MINT, stroke_width=2.2)
        # Height dashed
        g.line(690, 220, 690, 440, stroke=VIO, stroke_width=2.4, dash="5 4")
        C.add_rich_text_in(g, 608, 336, 76, "高度 h", size=16.0, bold=True, color=C.TONES["violet"]["text"], align="right", leading=1.0)
        for i, (hx, hy) in enumerate(hull):
            g.circle(hx, hy, 7, fill=MINT if i == 3 else SKY, stroke="#FFFFFF", stroke_width=1.8)
        C.add_rich_text_in(g, 406, 450, 48, "a", size=16.5, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 746, 450, 48, "b", size=16.5, bold=True, color=C.TONES["sky"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 666, 188, 48, "h[j]", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_chip_in(g, 92, 508, 1088, 36, "核心转化：底边 ab 长度固定，找“高 h 最大”等价于找“两倍三角形面积 cross(b-a, h[j]-a) 最大”的点！", tone="mint", size=15.5)
    C.add_callout(s, "s13-call", 64, 594, 1152, 54, "又一次消灭除法和开方：连点到直线距离都不用算，直接用叉积比两倍面积！", tone="mint", size=18.0)
    save_slide(s, 13, "calipers_visual")


def _s14_calipers_mono() -> None:
    s = make_slide(14, "单调性证明 · 双指针 O(n)", "为什么高度函数随顶点 j 逆时针推进一定是单峰？")
    with s.group("s14-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "凸包保证“高度先升后降”", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "固定一条边 ab，沿逆时针观察凸包其余顶点",
            "到直线 ab 的距离先严格增大到顶峰，再严格减小",
            "因此当下一顶点面积变小时，当前 j 就是全局最远点！",
            "下一条边 (b, c) 逆时针偏转，最远点也只会继续往前走",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "势能分析：i 走 m 步，j 最多绕 2 圈 → O(m)！", tone="sky", size=15.0)
    with s.group("s14-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "注意平行边双解陷阱！", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "假设凸包有一条顶边 h[j]→h[j+1] 与底边 ab 平行",
            "此时两者到 ab 的面积完全相等（while 用严格 > 停止）",
            "所以每次循环都要同时更新 a 和 b 到 h[j] 的距离！",
            "更保险写法：同时比 dist2(a, h[j]) 与 dist2(b, h[j])",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "两头都更新，正方形/矩形平行边也能稳拿满分！", tone="mint", size=14.5)
    C.add_callout(s, "s14-call", 64, 594, 1152, 54, "易错：切勿在 while 条件里写 `>=`，否则遇到平行边时会陷入死循环！", tone="pink", size=18.0)
    save_slide(s, 14, "calipers_mono")


def _s15_calipers_flow() -> None:
    s = make_slide(15, "旋转卡壳 · 4 步执行", "只有 10 行循环的 O(n) 直径平方算法")
    with s.group("s15-flow", bounds=Rect(64, 168, 1152, 160)) as g:
        steps = [
            ("1. 退化特判", "m<=1 返 0; m==2 返 d2", "sky"),
            ("2. 初始化 j=1", "从第 0 条边起步", "violet"),
            ("3. 推进 j", "下一点面积更大就 j++", "mint"),
            ("4. 更新 ans", "取 d2(a,hj), d2(b,hj)", "amber"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
    with s.group("s15-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=MINT)
        C.add_rich_text_in(g, 88, 376, 1104, "为什么用 `ll dist2` 而不用 `sqrt`？", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "洛谷 P1452《旋转卡壳》直接要求输出**最远距离的平方**（整数！）",
            "全程使用 __int128 做叉积比较 + long long 存距离平方，零浮点误差",
            "若某题要求实际欧氏距离，只在最后输出时做一次 `sqrt((long double)ans)`",
        ], size=17.5, bullet_color=MINT, space_after=12)
        C.add_chip_in(g, 88, 526, 1104, 30, "如果坐标达 10^{9}，dist2 最大 8 × 10^{18}，刚好装进 ll（或稳妥起见开 i128）！", tone="amber", size=14.5)
    C.add_callout(s, "s15-call", 64, 594, 1152, 54, "记住：求凸包直径前必须先用 `cross <= 0` 做好严格凸包去共线！", tone="sky", size=18.0)
    save_slide(s, 15, "calipers_flow")


def _s16_p1452_code1() -> None:
    add_code_slide(
        16, "代码精讲 · p1452_calipers.cpp (1/2)", "纯整数 __int128 版 Andrew 凸包（L28-43）",
        "p1452_code_1", CALIPERS_CODE, "p1452_calipers.cpp", 28, 43, [30, 34, 35, 36, 40],
        "整数升级", [
            "cmpPt 无需 fabs / Eps，直接比 x, y",
            "cross 返回 __int128 绝对零误差",
            "<= 0 自动剔除全部边上共线点",
        ],
        "安全提醒", "p1452 中输入若含重复点，sort 后可直接去重确保零向量不入栈。",
        "对比 P2742 浮点版：这里连 <cmath> 都不用 include！", "sky",
    )


def _s17_p1452_code2() -> None:
    add_code_slide(
        17, "代码精讲 · p1452_calipers.cpp (2/2)", "16 行 maxDist2() 旋转卡壳核心（L53-68）",
        "p1452_code_2", CALIPERS_CODE, "p1452_calipers.cpp", 53, 68, [56, 58, 61, 65, 66, 68],
        "核心三行", [
            "while 比较相邻两点到边 ab 的叉积",
            "严格 > 防止平行边死循环",
            "同步更新 dist2(a, h[j]) 与 dist2(b, h[j])",
        ],
        "取模环绕", "(j + 1) % m 和 (i + 1) % m 自动在凸包顶点环上无缝循环。",
        "样例 5 点正方形（边长 4）：直径为对角线，输出 4^2 + 4^2 = 32！", "mint",
    )


def _s18_p1452_dual() -> None:
    add_dual_code_slide(
        18, "完整对照 · p1452_calipers.cpp", "主函数调用凸包 + 旋转卡壳直出答案",
        "p1452_code_3", CALIPERS_CODE, "p1452_calipers.cpp",
        5, 18, [6, 15, 17],
        72, 84, [78, 81, 82],
        "整个模板清爽利落，在 n = 50000 下仅需数毫秒即可通过！", "violet",
    )


def _s19_calipers_rect() -> None:
    s = make_slide(19, "高阶延伸 · 旋转卡壳全家桶", "不止求直径：三把卡尺还能求“最小面积外接矩形”")
    with s.group("s19-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "凸包直径", "sky", "1 个指针 j 维护到当前边 ab 叉积最大的对踵点。"),
            ("2", "凸包最小宽度", "mint", "同样维护对踵点 j，取 min(cross(b-a, h[j]-a) / |b-a|)！"),
            ("3", "最小面积外接矩形", "violet", "3 个指针同时单调推进：最远上点 u、最右投影 r、最左投影 l（均用点积单调性！）。"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["叉积单调", "面积÷底边", "叉积+点积双单调"][i], tone=tone, size=14.5)
    C.add_callout(s, "s19-call", 64, 594, 1152, 54, "核心定理：最小面积外接矩形至少有一条边与凸包的某条边完全重合！", tone="violet", size=18.0)
    save_slide(s, 19, "calipers_rect")


def _s20_hpi_intro() -> None:
    s = make_slide(20, "半平面交 · 菜刀直觉", "每次用一把有向菜刀切掉右边，剩下左边的凸多边形")
    with s.group("s20-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "半平面交（HPI）能解决什么？", tone="violet", accent_top=VIO)
        C.add_bullets_in(g, 88, y + 8, 512, [
            "多个凸多边形求公共交集面积（洛谷 P4196）",
            "多边形的核：能看见所有内壁的站立区域",
            "二维线性规划：一堆 ax + by <= c 的可行域",
            "关键约定：有向直线 (p, v) 永远保留其**左手边**",
        ], size=17.5, bullet_color=VIO, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "判定式：onLeft(l, p) <=> cross(l.v, p - l.p) > -Eps", tone="violet", size=14.0)
    with s.group("s20-r", bounds=Rect(648, 152, 568, 418)) as g:
        C.add_card_in(g, 648, 152, 568, 418, tone="white", radius=16, accent_top=SKY)
        C.add_rich_text_in(g, 672, 174, 520, "一条有向直线把平面劈成保留区与丢弃区", size=19.5, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        g.rect(688, 224, 488, 130, rx=10, fill=C.TONES["mint"]["fill"], stroke=MINT, stroke_width=1.4, dash="6 4")
        g.rect(688, 354, 488, 130, rx=10, fill=C.TONES["pink"]["fill"], stroke=PINK, stroke_width=1.4, dash="6 4")
        C.add_arrow_in(g, 710, 354, 1154, 354, color=C.TEXT, width=3.4)
        C.add_chip_in(g, 780, 266, 304, 34, "保留区：cross(v, p - l.p) > 0", tone="mint", size=15.0)
        C.add_chip_in(g, 780, 404, 304, 34, "切掉区：cross(v, p - l.p) < 0", tone="pink", size=15.0)
        C.add_chip_in(g, 672, 514, 520, 34, "所有边按逆时针输入时，内部恰好全在左手边！", tone="sky", size=15.0)
    C.add_callout(s, "s20-call", 64, 594, 1152, 54, "输入陷阱：如果题目给的是顺时针多边形，必须先 `reverse` 顶点序，否则切反全变空！", tone="pink", size=18.0)
    save_slide(s, 20, "hpi_intro")


def _s21_hpi_flow() -> None:
    s = make_slide(21, "半平面交 · 3 阶段算法", "排序增量法 + 双端队列（S&I 算法，O(n log n)）")
    with s.group("s21-flow", bounds=Rect(64, 168, 1152, 160)) as g:
        steps = [
            ("1. 极角排序去重", "平行线只留最靠左一条", "sky"),
            ("2. 双端队列维护", "先弹队尾再弹队头", "mint"),
            ("3. 闭环裁剪", "用队头直线再弹队尾", "violet"),
            ("4. 算出交点面积", "补 q.back 与 q.front", "amber"),
        ]
        for i, (t, sub, tone) in enumerate(steps):
            x = 64 + i * 296
            C.add_flow_node_in(g, x, 192, 256, 98, t, subtitle=sub, tone=tone)
            if i < 3:
                C.add_arrow_in(g, x + 260, 241, x + 292, 241, color=C.TEXT, width=2.8)
    with s.group("s21-bot", bounds=Rect(64, 356, 1152, 214)) as g:
        C.add_card_in(g, 64, 356, 1152, 214, tone="white", radius=16, accent_left=VIO)
        C.add_rich_text_in(g, 88, 376, 1104, "为什么用 `deque`（双端队列）而不是普通 `stack`？", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 88, 412, 1104, [
            "因为方向角按 [-π, π] 排成一整圈，新来的直线既可能淘汰队尾的旧边界，",
            "也可能转过 180° 后绕回来把**队头**的老交点直接一刀切掉！",
            "队列里存直线 q[] 与相邻交点 p[]，始终满足 |q| = |p| + 1",
        ], size=17.5, bullet_color=VIO, space_after=12)
        C.add_chip_in(g, 88, 526, 1104, 30, "口诀：同角留最左，循环先尾后头，结束头切尾，小于 3 条边就为空！", tone="violet", size=14.5)
    C.add_callout(s, "s21-call", 64, 594, 1152, 54, "为什么必须“先弹队尾再弹队头”？某些极端情况先弹队头会漏删无效交点导致 WA！", tone="pink", size=18.0)
    save_slide(s, 21, "hpi_flow")


def _s22_parallel_dedup() -> None:
    s = make_slide(22, "半平面交 · 平行去重", "方向向量完全相同的两条直线，谁更严格？")
    with s.group("s22-l", bounds=Rect(64, 152, 560, 418)) as g:
        C.add_card_in(g, 64, 152, 560, 418, tone="white", radius=16, accent_top=SKY)
        C.add_rich_text_in(g, 88, 174, 512, "a 严格在 b 的左手边 → a 的限制更严！", size=19.5, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_arrow_in(g, 112, 300, 560, 300, color=MINT, width=3.4)
        C.add_chip_in(g, 130, 250, 250, 30, "保留直线 a（更靠左）", tone="mint", size=14.5)
        C.add_arrow_in(g, 112, 410, 560, 410, color=PINK, width=2.4, dash="7 5")
        C.add_chip_in(g, 130, 424, 250, 30, "丢弃直线 b（被包含）", tone="pink", size=14.5)
        C.add_chip_in(g, 88, 514, 512, 34, "条件：cross(b.v, a.p - b.p) > 0 排在更前面！", tone="sky", size=14.5)
    with s.group("s22-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "!", "反例：不去重平行线会怎样？", tone="pink", accent_top=PINK)
        C.add_bullets_in(g, 672, y + 8, 520, [
            "两平行线方向相同，cross(a.v, b.v) == 0",
            "求交函数 inter(a, b) 直接发生 0 / 0 = NaN！",
            "在 cmpLine 中把更靠左的排在前面",
            "随后线性去重时只保留每个角度出现的第 1 条！",
        ], size=17.5, bullet_color=PINK, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "去重代码仅 3 行，彻底杜绝平行除零 NaN！", tone="mint", size=14.5)
    C.add_callout(s, "s22-call", 64, 594, 1152, 54, "另外若遇到“反向平行”的两条线且交集为空，队列内 cross(a.v, b.v) <= Eps 直接返回空！", tone="amber", size=18.0)
    save_slide(s, 22, "parallel_dedup")


def _s23_deque_visual() -> None:
    s = make_slide(23, "半平面交 · 队列裁剪", "新直线来切一刀：把落在它右手边的旧交点全弹出！")
    with s.group("s23-vis", bounds=Rect(64, 152, 1152, 418)) as g:
        stages = [
            ("1. 弹出队尾旧点", 64, "pink", "while (!onLeft(L, p.back()))\n  p.pop_back();\n  q.pop_back();"),
            ("2. 弹出队头旧点", 458, "amber", "while (!onLeft(L, p.front()))\n  p.pop_front();\n  q.pop_front();"),
            ("3. 结束闭环裁剪", 852, "violet", "while (!onLeft(q.front(), p.back()))\n  p.pop_back();\n  q.pop_back();"),
        ]
        for title, x, tone, code in stages:
            C.add_card_in(g, x, 152, 364, 418, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_chip_in(g, x + 22, 176, 320, 34, title, tone=tone, size=16.5)
            C.add_card_in(g, x + 22, 236, 320, 172, tone=tone, radius=12)
            C.add_rich_text_in(g, x + 36, 266, 292, code, size=16.0, bold=True, color=C.TEXT, leading=1.65, latin_font=C.F_CODE)
            C.add_chip_in(g, x + 22, 502, 320, 36, "队列不变量：|q| == |p| + 1", tone="sky", size=16.0)
        C.add_arrow_in(g, 432, 322, 454, 322, color=C.TEXT, width=2.6)
        C.add_arrow_in(g, 826, 322, 848, 322, color=C.TEXT, width=2.6)
    C.add_callout(s, "s23-call", 64, 594, 1152, 54, "为什么 `p.size() >= 1` 时 `q.size() >= 2`？因为每相邻两条直线恰好产生 1 个交点！", tone="sky", size=18.0)
    save_slide(s, 23, "deque_visual")


def _s24_inter_formula() -> None:
    s = make_slide(24, "半平面交 · 直线交点公式", "用叉积比值 t 算出两直线精确交点，零斜率分类！")
    with s.group("s24-fbg", bounds=Rect(64, 152, 1152, 120)) as g:
        C.add_card_in(g, 64, 152, 1152, 120, tone="sky", radius=16)
    C.add_formula(s, "s24-f1", r"t = \frac{\vec{v}_{b} \times (\vec{p}_{a} - \vec{p}_{b})}{\vec{v}_{a} \times \vec{v}_{b}}, \qquad P = \vec{p}_{a} + t\,\vec{v}_{a}", 88, 166, 1104, 92, size=24.0)
    with s.group("s24-cards", bounds=Rect(64, 296, 1152, 276)) as g:
        items = [
            ("1", "垂直线照样能算", "mint", "因为只用方向向量 v = (dx, dy) 做叉积，完全没有 x1 == x2 的斜率无穷大问题！"),
            ("2", "防平行除零", "pink", "调用 inter(a, b) 前必须确认 fabs(cross(a.v, b.v)) > Eps，否则两线平行会 NaN。"),
            ("3", "无界区域怎么办？", "violet", "若半平面交可能开放到无穷远，开局直接塞入 4 条超大包围盒边（如 ±1e6 正方形）。"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 296, 368, 276, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 10, 324, txt, size=17.5, color=C.TEXT, leading=1.45)
            C.add_chip_in(g, x + 22, 520, 324, 30, f"交点工程要点 · {num}/3", tone=tone, size=14.0)
    C.add_callout(s, "s24-call", 64, 594, 1152, 54, "记法：分母是 `cross(a.v, b.v)`，分子是 `cross(b.v, a.p - b.p)`，交点 `a.p + a.v * t`！", tone="mint", size=18.0)
    save_slide(s, 24, "inter_formula")


def build_part2() -> None:
    _s13_calipers_visual()
    _s14_calipers_mono()
    _s15_calipers_flow()
    _s16_p1452_code1()
    _s17_p1452_code2()
    _s18_p1452_dual()
    _s19_calipers_rect()
    _s20_hpi_intro()
    _s21_hpi_flow()
    _s22_parallel_dedup()
    _s23_deque_visual()
    _s24_inter_formula()
