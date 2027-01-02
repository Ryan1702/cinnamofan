"""Lecture 69 Part 4 (slides 38-49): Homework, cheat sheets, geometry wrap-up, next lecture."""

from __future__ import annotations

import cinnamo_svg as C
from svg_slide import Rect

from common import card_with_badge, make_slide, save_slide

SKY = C.TONES["sky"]["strong"]
PINK = C.TONES["pink"]["strong"]
MINT = C.TONES["mint"]["strong"]
VIO = C.TONES["violet"]["strong"]
AMB = C.TONES["amber"]["strong"]


def _s38_homework() -> None:
    s = make_slide(38, "课后演练 · 梯度习题", "打通计算几何进阶的 5 道必刷母题")
    with s.group("s38-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["题号", "题目名称", "核心练习点", "难度"],
            rows=[
                ["洛谷 P2742", "【模板】二维凸包", "Andrew 单调链求凸包周长", "★★★"],
                ["洛谷 P1452", "【模板】旋转卡壳", "整数凸包 + 双指针最远距离平方", "★★★"],
                ["洛谷 P4196", "【模板】半平面交", "排序去重 + deque 闭环求面积", "★★★★"],
                ["洛谷 P1429", "平面最近点对（加强版）", "归并分治 / 扫描线 O(n log n)", "★★★"],
                ["洛谷 P3187", "最小矩形覆盖", "三指针旋转卡壳进阶实战", "★★★★"],
            ],
            col_widths=[180, 320, 480, 172],
            row_tones=["sky", "mint", "violet", "amber", "pink"],
        )
    with s.group("s38-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "推荐顺序：P2742 → P1452 → P1429 → P4196 → P3187，阶梯式拿下几何高分！", tone="sky", size=15.5)
    C.add_callout(s, "s38-call", 64, 594, 1152, 54, "建议：把这 5 题的模板整合进同一份 ICPC 几何头文件，考场直接按需裁剪！", tone="sky", size=18.0)
    save_slide(s, 38, "homework")


def _s39_card_andrew() -> None:
    s = make_slide(39, "速查卡片 · 1 / 4", "Andrew 单调链凸包模板骨架")
    with s.group("s39-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "下凸壳要点", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "sort 按 x 升序，同 x 按 y 升序",
            "for i = 0 .. n-1 逐点尝试入栈",
            "while (h.size() >= 2 && cross <= 0) pop",
            "结束后记录 `size_t low = h.size();`",
        ], size=17.5, bullet_color=SKY, space_after=16)
        C.add_chip_in(g, 88, 514, 512, 34, "复杂度：O(n log n)，天然逆时针", tone="sky", size=14.5)
    with s.group("s39-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "上凸壳与收尾", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "for i = n-2 .. 0 反向扫回（i 用 int！）",
            "while (h.size() > low && cross <= 0) pop",
            "最后 `if (h.size() > 1) h.pop_back();`",
            "如需保共线点，把 <= 0 改成 < 0（先去重）",
        ], size=17.5, bullet_color=MINT, space_after=16)
        C.add_chip_in(g, 672, 514, 520, 34, "整数题用 __int128，实数题用 ld + Eps", tone="mint", size=14.5)
    C.add_callout(s, "s39-call", 64, 594, 1152, 54, "背牢三句：排 (x,y)、护住 low、弹掉重复起点！", tone="mint", size=18.0)
    save_slide(s, 39, "card_andrew")


def _s40_card_calipers() -> None:
    s = make_slide(40, "速查卡片 · 2 / 4", "旋转卡壳核心骨架速记")
    with s.group("s40-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "前置要求", "sky", "严格凸包（<= 0 去共线）\n按逆时针存储 m 个顶点\n退化：m<=1 返 0\nm==2 返 dist2(h[0],h[1])"),
            ("2", "推进循环", "mint", "int j = 1;\nfor i = 0 .. m-1:\n  while area(j+1) > area(j)\n    j = (j + 1) % m;"),
            ("3", "更新答案", "violet", "ans = max(ans, d2(a, h[j]))\nans = max(ans, d2(b, h[j]))\n严禁写 >= 防平行边死循环\n整数输出免开方！"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 36, 324, txt, size=18.0, bold=True, color=C.TEXT, leading=1.9)
            C.add_chip_in(g, x + 22, 514, 324, 34, "时间 O(m) · 零浮点除法", tone=tone, size=14.5)
    C.add_callout(s, "s40-call", 64, 594, 1152, 54, "面积比对直接用 `cross(b - a, h[(j+1)%m] - a) > cross(b - a, h[j] - a)`！", tone="mint", size=18.0)
    save_slide(s, 40, "card_calipers")


def _s41_card_hpi() -> None:
    s = make_slide(41, "速查卡片 · 3 / 4", "半平面交 HPI 三阶段口诀")
    with s.group("s41-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        cards = [
            ("1", "排序与去重", "sky", "极角排序 atan2(v.y, v.x)\n同角 cross(b.v, a.p-b.p)>0\n保证最靠左排最前\n每个极角只留第 1 条！"),
            ("2", "双端队列增量", "violet", "1. while !onLeft(L, p.back)\n   弹队尾 p, q\n2. while !onLeft(L, p.front)\n   弹队头 p, q\n3. 反向平行判空，入队算交"),
            ("3", "闭环与求面积", "amber", "while !onLeft(q.front, p.back)\n  弹队尾 p, q\nif q.size() <= 2 返空\n补 inter(q.back, q.front)"),
        ]
        for i, (num, title, tone, txt) in enumerate(cards):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, y + 28, 324, txt, size=17.0, bold=True, color=C.TEXT, leading=1.78)
            C.add_chip_in(g, x + 22, 514, 324, 34, "先尾后头再闭环！", tone=tone, size=14.5)
    C.add_callout(s, "s41-call", 64, 594, 1152, 54, "遇到无界半平面交，记得提前塞入 4 条超大包围盒边！", tone="violet", size=18.0)
    save_slide(s, 41, "card_hpi")


def _s42_geom_wrap() -> None:
    s = make_slide(42, "双讲收官 · 第 68–69 讲", "ICPC 平面计算几何完整工具箱已集齐")
    with s.group("s42-wrap", bounds=Rect(64, 152, 1152, 412)) as g:
        items = [
            ("1", "精确底座", "sky", "全整数 __int128\n点积 dot / 叉积 cross\nsgn 符号防乘法溢出\n极角排序 half+cross"),
            ("2", "点线与多边形", "mint", "onSeg 零误差判定\n快速排斥 + 两次跨立\n鞋带公式 area2\nWinding Number 点内"),
            ("3", "凸包与卡壳", "violet", "Andrew 单调链凸包\n<=0 去共线 / <0 保共线\n旋转卡壳求直径平方\n三指针最小外接矩形"),
            ("4", "半平面与分治", "amber", "HPI 排序去重 + deque\n先尾后头 + 闭环裁剪\n多边形核与可行域\n平面最近点对鸽巢法"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 294
            y = card_with_badge(g, x, 152, 270, 412, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 20, y + 24, 230, txt, size=17.5, color=C.TEXT, leading=1.78)
            C.add_chip_in(g, x + 20, 514, 230, 32, f"几何模块 {num}/4 完成", tone=tone, size=14.0)
    C.add_callout(s, "s42-call", 64, 594, 1152, 54, "至此，Stage 5 计算几何双讲圆满收官！下一站回到图/树与概率期望！", tone="mint", size=18.5)
    save_slide(s, 42, "geom_wrap")


def _s43_debug_checklist() -> None:
    s = make_slide(43, "考场急救 · 几何调试清单", "几何题 WA / RE 时按这 6 条火速排雷")
    with s.group("s43-list", bounds=Rect(64, 152, 1152, 418)) as g:
        checks = [
            ("1", "溢出变负数", "pink", "检查所有 (i128)a.x * b.y 强转位置；检查 sgn() 后再乘。"),
            ("2", "排序段错误 RE", "amber", "检查 cmp 函数是否用了 <= / >= 或极角排序漏切 half()。"),
            ("3", "凸包顶点缺漏", "sky", "检查上凸壳是否写成 h.size() > low；检查 i 是否误用 unsigned。"),
            ("4", "旋转卡壳 TLE", "violet", "检查是否先做了严格去共线；检查 while 是否误写 >=。"),
            ("5", "HPI 输出 NaN", "mint", "检查平行线是否去重；检查 inter() 前是否判 cross != 0。"),
            ("6", "面积输出正负反/0", "slate", "检查输入顶点是否为逆时针（顺时针先 reverse）。"),
        ]
        for i, (num, title, tone, txt) in enumerate(checks):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 142
            y = card_with_badge(g, x, y0, 566, 128, num, title, tone=tone, accent_left=C.TONES[tone]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, y + 4, 522, txt, size=16.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s43-call", 64, 594, 1152, 54, "终极大招：几何 bug 肉眼看不出来时，把坐标打印成 10 行 ASCII 点图一眼定位！", tone="sky", size=18.0)
    save_slide(s, 43, "debug_checklist")


def _s44_self_eval() -> None:
    s = make_slide(44, "掌握度自评 · 达标标准", "达成这四项，ICPC 几何签到与银金题稳稳拿下")
    with s.group("s44-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        goals = [
            ("1", "盲写凸包", "sky", "5 分钟无错敲出 P2742 模板并正确处理单点与共线。"),
            ("2", "整数卡壳", "mint", "能独立手写 __int128 版旋转卡壳 AC P1452。"),
            ("3", "HPI 过模板", "violet", "理解先尾后头闭环原因，稳定 AC P4196。"),
            ("4", "精度直觉", "amber", "见到 10^{9} 整数几何本能反应不用 double 和 sqrt。"),
        ]
        for i, (num, title, tone, txt) in enumerate(goals):
            x = 64 + (i % 2) * 586
            y0 = 152 + (i // 2) * 214
            y = card_with_badge(g, x, y0, 566, 196, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=22.0)
            C.add_rich_text_in(g, x + 24, y + 14, 518, txt, size=18.5, color=C.TEXT, leading=1.45)
            C.add_chip_in(g, x + 24, y0 + 146, 518, 30, "达标线：独立 AC 对应模板题", tone=tone, size=14.0)
    C.add_callout(s, "s44-call", 64, 594, 1152, 54, "计算几何题一旦掌握套路就是比赛里的“定海神针”，别人不敢开你轻松切！", tone="mint", size=18.0)
    save_slide(s, 44, "self_eval")


def _s45_eps_table() -> None:
    s = make_slide(45, "工程附表 · Eps 参数参考", "浮点几何什么时候该设 1e-10，什么时候该设 1e-12？")
    with s.group("s45-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["数据类型", "有效数字位数", "推荐 Eps", "典型场景"],
            rows=[
                ["double", "约 15–17 位", "1e-8 ~ 1e-9", "坐标 <= 10^{4} 的常规计算"],
                ["long double", "约 18–21 位（macOS/Linux）", "1e-10 ~ 1e-12", "半平面交、多边形核、圆求交"],
                ["__int128", "精确 38 位十进制", "不需要（0）", "一切纯加减乘整数判定"],
            ],
            col_widths=[220, 290, 240, 402],
            row_tones=["amber", "sky", "mint"],
        )
    with s.group("s45-bot", bounds=Rect(64, 452, 1152, 118)) as g:
        C.add_card_in(g, 64, 452, 1152, 118, tone="violet", radius=16)
        C.add_rich_text_in(g, 88, 472, 1104, "注意输出格式坑：谨防打印 `-0.000`！", size=19.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 506, 1104, "当答案计算结果为 `-1e-15` 时，直接 `cout` 会输出 `-0.000` 导致 WA；习惯写 `if (fabs(ans) < Eps) ans = 0;`！", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s45-call", 64, 594, 1152, 54, "一个好习惯：输出浮点几何答案前永远先清洗 `-0.000`！", tone="violet", size=18.0)
    save_slide(s, 45, "eps_table")


def _s46_cross_check() -> None:
    s = make_slide(46, "赛场技巧 · 几何对拍", "怎么快速造数据验证自己的凸包/卡壳/半平面交？")
    with s.group("s46-cards", bounds=Rect(64, 152, 1152, 418)) as g:
        items = [
            ("1", "小坐标暴力对拍", "sky", "坐标范围限制在 [-5, 5]，故意制造大量共线、重复点与垂直边！"),
            ("2", "卡壳 vs O(n^{2}) 暴力", "mint", "随机造 200 组小点集，把 `maxDist2` 与双重循环暴力比对 1000 次。"),
            ("3", "HPI 逆序测试", "violet", "把多边形随机平移、旋转 90° 或翻转顶点序，检查交集面积是否严格不变！"),
        ]
        for i, (num, title, tone, txt) in enumerate(items):
            x = 64 + i * 392
            y = card_with_badge(g, x, 152, 368, 418, num, title, tone=tone, accent_top=C.TONES[tone]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, y + 20, 324, txt, size=18.5, color=C.TEXT, leading=1.5)
            C.add_chip_in(g, x + 22, 514, 324, 34, ["必造共线点", "必测大坐标", "不变性自检"][i], tone=tone, size=14.5)
    C.add_callout(s, "s46-call", 64, 594, 1152, 54, "小范围 [-5, 5] 随机点集是最强照妖镜：几乎所有共线与退化 bug 都会在 1 秒内暴露！", tone="sky", size=18.0)
    save_slide(s, 46, "cross_check")


def _s47_review_card() -> None:
    s = make_slide(47, "知识联动 · 前后呼应", "计算几何如何与前面学过的算法联合出题？")
    with s.group("s47-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["联合模块", "经典联动题型", "核心转化"],
            rows=[
                ["斜率优化 DP (第 62 讲)", "凸包技巧 CHT", "决策点维护下凸壳 = Andrew 半个栈！"],
                ["二分答案 (第 09 讲)", "最大内切圆 / 最小覆盖半径", "二分 R + HPI 判可行域非空"],
                ["双指针 (第 10 讲)", "极角滑窗计数", "极角序倍长数组 + 同向滑窗"],
                ["李超线段树 (第 64 讲)", "无序斜率优化", "在线维护半平面交上/下包络线"],
            ],
            col_widths=[290, 380, 482],
            row_tones=["sky", "mint", "violet", "amber"],
        )
    with s.group("s47-bot", bounds=Rect(64, 514, 1152, 56)) as g:
        C.add_chip_in(g, 64, 514, 1152, 40, "你看：斜率优化的下凸壳、半平面交的包络线、Andrew 单调链，本质上全是同一件事！", tone="mint", size=15.5)
    C.add_callout(s, "s47-call", 64, 594, 1152, 54, "跨模块打通的那一刻，算法竞赛的知识点就会从散沙变成一张坚固的网！", tone="mint", size=18.0)
    save_slide(s, 47, "review_card")


def _s48_batch_progress() -> None:
    s = make_slide(48, "课程进度 · Stage 5", "省选与 ICPC 区域赛金奖武器库：已完成 19 / 21 讲")
    with s.group("s48-vis", bounds=Rect(64, 168, 1152, 236)) as g:
        C.add_card_in(g, 64, 168, 1152, 236, tone="white", radius=16, accent_top=SKY)
        C.add_rich_text_in(g, 88, 194, 1104, "本批新增进度一览（第 66–70 讲）", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        nodes = [("66", "最大流最小割", "mint"), ("67", "费用流上下界", "mint"), ("68", "计算几何 I", "mint"), ("69", "计算几何 II", "mint"), ("70", "期望与高斯消元", "sky")]
        for i, (num, name, tone) in enumerate(nodes):
            x = 96 + i * 224
            C.add_card_in(g, x, 248, 196, 120, tone=tone, radius=14)
            C.add_rich_text_in(g, x + 12, 274, 172, f"第 {num} 讲", size=21.0, bold=True, color=C.TONES[tone]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, x + 12, 316, 172, name, size=16.5, color=C.TEXT, align="center", leading=1.0)
            if i < 4:
                C.add_arrow_in(g, x + 200, 308, x + 220, 308, color=C.TEXT, width=2.4)
    with s.group("s48-bot", bounds=Rect(64, 434, 1152, 136)) as g:
        C.add_card_in(g, 64, 434, 1152, 136, tone="sky", radius=16)
        C.add_rich_text_in(g, 88, 456, 1104, "下一讲（第 70 讲）将是本批收官之作！", size=20.0, bold=True, color=C.TONES["sky"]["text"], leading=1.0)
        C.add_rich_text_in(g, 88, 494, 1104, "我们将回到概率期望与线性代数：彻底攻克带环图上的期望 DP（高斯消元）以及树上随机游走的 O(n) 线性待定系数消元！", size=17.5, color=C.TEXT, leading=1.3)
    C.add_callout(s, "s48-call", 64, 594, 1152, 54, "坚持到底，Stage 5 只剩最后两讲（70 期望进阶 + 71 高阶数论与 Min-Max 容斥）！", tone="sky", size=18.0)
    save_slide(s, 48, "batch_progress")


def _s49_next_lec() -> None:
    s = make_slide(49, "下讲预告 · 第 70 讲", "有环的期望 DP 算不动？列方程组高斯消元直接解！")
    with s.group("s49-l", bounds=Rect(64, 152, 560, 418)) as g:
        y = card_with_badge(g, 64, 152, 560, 418, "1", "一般图随机游走", tone="sky", accent_top=SKY)
        C.add_bullets_in(g, 88, y + 10, 512, [
            "DAG 期望 DP vs 有环图循环依赖死结",
            "列线性方程组 Ax = b + 高斯消元求解",
            "终点 n 不再出发细节与边期望贪心",
            "洛谷 P3232《游走》完整手推与模板",
        ], size=17.5, bullet_color=SKY, space_after=15)
        C.add_chip_in(g, 88, 514, 512, 34, "复杂度 O(n^{3})，稳过 n <= 500！", tone="sky", size=14.5)
    with s.group("s49-r", bounds=Rect(648, 152, 568, 418)) as g:
        y = card_with_badge(g, 648, 152, 568, 418, "2", "树上 O(n) 消元与换根期望", tone="mint", accent_top=MINT)
        C.add_bullets_in(g, 672, y + 10, 520, [
            "树上随机游走：设 f[u] = k[u]·f[fa] + b[u]",
            "自底向上一遍 DFS 消元，吊打 O(n^{3}) 暴力",
            "洛谷 P4284《概率充电器》反面转化",
            "两遍 DFS 换根期望 DP 与零除特判",
        ], size=17.5, bullet_color=MINT, space_after=15)
        C.add_chip_in(g, 672, 514, 520, 34, "Stage 5 进度：即将完成 20 / 21 讲！", tone="mint", size=14.5)
    C.add_callout(s, "s49-call", 64, 594, 1152, 54, "下一讲（第 70 讲）：概率期望进阶，用线性代数思想降维打击一切有环期望！", tone="sky", size=18.5)
    save_slide(s, 49, "next_lec")


def build_part4() -> None:
    _s38_homework()
    _s39_card_andrew()
    _s40_card_calipers()
    _s41_card_hpi()
    _s42_geom_wrap()
    _s43_debug_checklist()
    _s44_self_eval()
    _s45_eps_table()
    _s46_cross_check()
    _s47_review_card()
    _s48_batch_progress()
    _s49_next_lec()
