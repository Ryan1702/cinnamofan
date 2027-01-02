"""Slides 24-34 for Lecture 64 (李超线段树、势能线段树与历史值初窥)."""

from __future__ import annotations

import cinnamo_svg as C
from common import P4655_CODE, add_code_slide, add_dual_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part3() -> None:
    # 24-26 P4655 code slides
    add_dual_code_slide(
        24, "05 · 母题三 P4655", "P4655《Building Bridges》代码 (1/3)：全整数李超树", "p4655_code_1",
        P4655_CODE, "p4655.cpp", 1, 14, [6, 7, 10, 13],
        17, 31, [22, 25, 26, 30],
        "全整数李超树零 EPS、零 double、零 __int128，写起来比 P4097 更短更稳！", "sky",
    )
    add_code_slide(
        25, "05 · 母题三 P4655", "P4655 代码 (2/3)：单点查询 query()", "p4655_code_2",
        P4655_CODE, "p4655.cpp", 32, 43, [34, 37, 41, 43],
        "查询细节",
        [
            "求 min 时，空节点 id == 0 返回极正值 INF。",
            "沿根到 x 逐层取 min(ret, query(...))。",
            "因为是全局直线，无需区间拆解 [L, R]！",
        ],
        "值域大小估算",
        "h[i] 最大 10^6，故 best[(Maxv + 5) << 2] 约 16MB（完全安全！）。若值域 10^9 改动态开点或离散化。",
        "时间复杂度严格 O(n log V)，10^5 柱子跑进 0.1 秒内！", "violet",
    )
    add_code_slide(
        26, "05 · 母题三 P4655", "P4655 代码 (3/3)：主函数 DP 转移与插线", "p4655_code_3",
        P4655_CODE, "p4655.cpp", 57, 71, [57, 59, 63, 64, 67],
        "DP 初始化与循环",
        [
            "dp[1] = 0，先把柱子 1 对应的直线插入树中。",
            "每个 i 先 query(h[i]) 算 dp[i]，再插入新直线。",
            "样例 n=6 -> 输出 17（精确匹配！）。",
        ],
        "与 CDQ / 动态凸壳对比",
        "同样能 AC P4655，但李超树代码量不到三分之一、思维负担几乎为零！",
        "注意：s26 只展示核心 16 行（L55–70），已通过 g++-15 -Werror 编译验证。", "mint",
    )

    # 27 Comparison: CHT vs Li Chao Tree vs Dynamic Convex Hull
    s = make_slide(27, "05 · 母题三 P4655", "斜率优化三大流派横评：什么时候直接无脑上李超树？")
    headers = ["流派", "X 单调?", "k 单调?", "线段 [L,R]?", "代码难度"]
    rows_t = [
        ["单调队列 CHT", "必须", "必须", "不支持", "极低 (O(n))"],
        ["凸壳二分 CHT", "必须", "不需", "不支持", "低 (O(n log n))"],
        ["李超线段树", "不需!", "不需!", "支持!", "极低 (O(n log V))"],
    ]
    with s.group("s27-tbl", bounds=Rect(64, 174, 1152, 286)) as _gt:
        C.add_table_in(_gt, 64, 174, 1152, 286, headers, rows_t, [260, 170, 170, 220, 332],
                       header_size=18.5, cell_size=17.5, aligns=["center", "center", "center", "center", "center"],
                       row_tones=["sky", "violet", "mint"])
    with s.group("s27-note", bounds=Rect(64, 488, 1152, 82)) as g:
        C.add_card_in(g, 64, 488, 1152, 82, tone="mint", radius=14)
        C.add_rich_text_in(g, 96, 514, 1088, "李超树还可以轻松套进「线段树合并」和「树链剖分」，处理树上路径斜率优化 DP！", size=18.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s27-call", 64, 598, 1152, 54, "考场策略：满足单调用单调队列抢最优常数；不满足或时间紧直接李超树稳稳拿满！", tone="sky", size=18.0)
    save_slide(s, 27, "cht_vs_lichao")

    # 28 Transition to Historical Values & Segment Tree Beats
    s = make_slide(28, "06 · 历史值与 Beats 初窥", "第三板斧：当线段树还要记住“历史上的最大值”")
    with s.group("s28-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "什么是“历史最值”查询？", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "序列支持区间加（+v，可能为正或负）。",
            "询问区间 [l, r] 在「过去所有时刻」中，",
            "曾经达到过的最大值是多少！",
            "难点：先加 +100 再加 -50，当前值变小但历史值仍是 +100！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "只维护当前懒标记会丢掉峰值!", tone="pink", size=16.0)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "解决方案：当前 + 历史双标记", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "维护两个值：curMx（当前最大）、hisMx（历史最大）。",
            "维护两个标记：add（当前加）、hisAdd（最大前缀加）！",
            "下放时先用父节点的 hisAdd 更新儿子的 hisMx，",
            "再用父节点的 add 更新儿子的 curMx。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 740, 492, 380, 40, "下放顺序：先历史，后当前！", tone="mint", size=16.0)
    C.add_callout(s, "s28-call", 64, 598, 1152, 54, "双标记是 NOI / 省选数据结构高频基石，先吃透时间轴合并直觉！", tone="mint", size=18.0)
    save_slide(s, 28, "hist_max_intro")

    # 29 Historical max dual-tag timeline visual
    s = make_slide(29, "06 · 历史值与 Beats 初窥", "时间轴图解：父节点标记合并给子节点时的峰值追踪")
    with s.group("s29-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 174, 1080, "某元素从 t=0 到 t=4 经历父节点累积的标记序列：+5 -> +4 -> -6 -> +2", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        # Timeline nodes (prefix sums: 0, +5, +9, +3, +5)
        pts = [(160, 390, "0", "t0", "slate"), (392, 316, "+5", "t1", "sky"),
               (624, 248, "+9", "t2 (峰值!)", "mint"), (856, 344, "+3", "t3", "pink"), (1088, 316, "+5", "t4 (当前)", "violet")]
        for i in range(len(pts) - 1):
            g.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], stroke=C.PRIMARY, stroke_width=2.6)
        for px, py, val, lbl, tn in pts:
            C.add_graph_node_in(g, px, py, 20, val if len(val) <= 2 else "9", tone=tn, size=15)
            C.add_rich_text_in(g, px - 56, py + 26, 112, lbl, size=14.5, bold=(tn == "mint"), color=C.TONES[tn]["text"], align="center", leading=1.0)
        # Summary formula bar
        C.add_card_in(g, 112, 456, 1056, 88, tone="amber", radius=14)
        C.add_formula(s, "s29-f1", r"\mathrm{hisAdd}_{\text{新}} = \max\!\big(\mathrm{hisAdd}_{\text{旧}},\; \mathrm{add}_{\text{旧}} + \mathrm{hisAdd}_{\text{父}}\big)", 140, 464, 1000, 72, size=20.0, color=C.TONES["amber"]["text"])
    C.add_callout(s, "s29-call", 64, 598, 1152, 54, "看清图中峰值：t2 的 +9 就是 hisAdd，t4 的 +5 才是 add，两者必须分开保存！", tone="amber", size=18.0)
    save_slide(s, 29, "hist_timeline_visual")

    # 30 Segment Tree Beats (range chmin) intuition preview
    s = make_slide(30, "06 · 历史值与 Beats 初窥", "吉司机树 (SegTree Beats) 初窥：区间对 v 取 min")
    with s.group("s30-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "每个节点多存 3 个关键信息", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "mx：区间严格最大值。",
            "se：区间严格次大值（strictly second max）。",
            "cnt：最大值 mx 在区间里出现的次数！",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=16)
        C.add_chip_in(g, 148, 492, 392, 40, "只修改最大值这一种数值！", tone="sky", size=16.5)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "区间 chmin(v) 的三种分支", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 12, 516, [
            "1. v >= mx：什么都不影响，直接 return！",
            "2. se < v < mx：只影响最大值 ->",
            "   sum -= (mx - v) * cnt; mx = v; return!",
            "3. v <= se：影响不止一种值，继续递归左右儿子！",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=12)
        C.add_chip_in(g, 740, 492, 380, 40, "均摊 O((n+m) log n)  (Stage 7 详讲)", tone="violet", size=15.5)
    C.add_callout(s, "s30-call", 64, 598, 1152, 54, "只要把「最大值」和「其余值」彻底分离，区间取 min 就能像区间加一样打懒标记！", tone="violet", size=18.0)
    save_slide(s, 30, "beats_preview")

    # 31 Multi-tag design rules
    s = make_slide(31, "06 · 历史值与 Beats 初窥", "多标记线段树设计心法：永远先写清“合并函数”")
    rules = [
        ("1", "标记封闭性", "两个操作前后复合，必须还能写成同一个标记结构体（如先乘后加）。", "sky"),
        ("2", "严格优先级", "如先 history 再 current、先 mul 再 add，下放顺序写死绝不混乱。", "violet"),
        ("3", "抽离 apply()", "把“标记作用到节点 u”独立写成 apply(u, tag)，建树/更新/下放全复用！", "mint"),
    ]
    with s.group("s31-list", bounds=Rect(64, 158, 1152, 412)) as g:
        for i, (num, head, desc, tn) in enumerate(rules):
            ry = 172 + i * 130
            C.add_card_in(g, 64, ry, 1152, 108, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_graph_node_in(g, 118, ry + 54, 21, num, tone=tn, size=18)
            C.add_rich_text_in(g, 162, ry + 36, 220, head, size=21.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 400, ry + 37, 780, desc, size=18.5, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s31-call", 64, 598, 1152, 54, "写复杂线段树别急着敲代码，花 2 分钟在草稿纸上写清楚 Tag1 与 Tag2 的公式能省 1 小时 Debug！", tone="sky", size=18.0)
    save_slide(s, 31, "multi_tag_design")

    # 32-33 Pitfalls
    s = make_slide(32, "07 · 易错避坑", "李超树与势能线段树四大坑 (1/2)：递归与精度")
    with s.group("s32-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "1", "李超树查询忘记沿途取 better，只返回叶子",
            [
                ("触发原因", "把李超树当成普通\n没有永久化的线段树", "slate"),
                ("错误写法", "if (x <= mid) return\n  query(ls, l, mid, x);", "pink"),
                ("正确写法", "return better(ret,\n  query(ls, l, mid, x));", "mint"),
                ("自检口诀", "永久标记不下放，\n查询一路取 better", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "2", "李超树插垂直线段 x0 == x1 触发除零",
            [
                ("触发原因", "直接写 (y1 - y0) /\n(x1 - x0) 求斜率", "slate"),
                ("错误写法", "k = 1.0 * (y1 - y0)\n  / (x1 - x0);", "pink"),
                ("正确写法", "if (x0 == x1) { k = 0;\n  b = max(y0, y1); }", "mint"),
                ("自检口诀", "竖线特判斜率零，\n截距直接取最高点", "amber"),
            ],
        )
    C.add_callout(s, "s32-call", 64, 598, 1152, 54, "这两条是李超树最容易丢分的细节，交题前务必自查！", tone="pink", size=18.5)
    save_slide(s, 32, "pitfalls_1")

    s = make_slide(33, "07 · 易错避坑", "李超树与势能线段树四大坑 (2/2)：剪枝与 l > r")
    with s.group("s33-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "3", "P4145 势能开方忘记特判 l > r 或漏 mx <= 1",
            [
                ("触发原因", "题面不保证 l <= r；\n漏剪枝退化 O(nm)", "slate"),
                ("错误写法", "直接 update(l, r)\n无 mx <= 1 退出", "pink"),
                ("正确写法", "if (l > r) swap(l, r);\nif (mx <= 1) return;", "mint"),
                ("自检口诀", "开方先查 mx<=1，\n读入区间必 swap", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "4", "整数李超树求 min 却把空节点当 0 返回",
            [
                ("触发原因", "忘记 0 号直线不是\n+INF，直接污染 min", "slate"),
                ("错误写法", "return p[id].k * x\n  + p[id].b; (id=0)", "pink"),
                ("正确写法", "if (id == 0)\n  return INF;", "mint"),
                ("自检口诀", "求 max 空返 -INF，\n求 min 空返 +INF", "amber"),
            ],
        )
    C.add_callout(s, "s33-call", 64, 598, 1152, 54, "写完势能线段树，随手造一组全 1 数组 + 10^5 次开方就能立刻测出剪枝是否生效！", tone="amber", size=18.5)
    save_slide(s, 33, "pitfalls_2")

    # 34 Summary of P4655 slice fix note (actually overview of dynamic segment trees)
    s = make_slide(34, "08 · 拓展延伸", "当值域高达 10^{9} 怎么办？动态开点李超树")
    with s.group("s34-main", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "两种应对巨大值域 [-10^9, 10^9] 的方法", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "方法 A（离线）：把所有查询 x 坐标先收集起来，",
            "sort + unique 离散化，照常用普通数组李超树。",
            "方法 B（在线）：动态开点李超树 ls[u] / rs[u]，",
            "每次插入最多新建 O(log V) 个节点！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "离线离散化  ·  在线动态开点", tone="sky", size=16.5)
        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "空间估算口诀", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "静态全局直线插入 n 次：",
            "每个节点最多只被修改 1 次，总节点 <= n * 31！",
            "实测仅需 10^5 * 32 * 12 bytes 约 38 MB。",
            "远比 4 * 10^9 的静态数组省下 99.99% 空间！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 748, 492, 364, 40, "空间仅 O(n log V)  ·  38 MB", tone="mint", size=16.5)
    C.add_callout(s, "s34-call", 64, 598, 1152, 54, "离线优先离散化（最快最省空间）；强制在线优先动态开点！", tone="mint", size=18.5)
    save_slide(s, 34, "lichao_dynamic")
