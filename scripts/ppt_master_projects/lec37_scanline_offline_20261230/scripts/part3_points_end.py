"""Part 3 (Slides 33–47): Offline 2D Point Counting (P2163), Pitfalls & Wrap-Up."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_33_p2163_motiv() -> None:
    s = M.make_slide(33, "09 · 离线二维数点", "洛谷 P2163《园丁的烦恼》：静态矩形内有多少个点？")
    with s.group("s33-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "平面上有 `n` 棵树 `(x_{i}, y_{i})`（允许重合/坐标 0）",
            "给出 `q` 次询问，每次问闭矩形 `[a, c] × [b, d]` 内有几棵树",
            "数据规模：`n, q ≤ 5×10^{5}`，坐标 `[0, 10^{7}]`",
            "提示：**无修改操作、未强制在线！**",
        ], size=19.0, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 88, 434, 512, 112, tone="pink", radius=12)
        C.add_rich_text_in(g, 108, 434, 472, "暴力做法：每次遍历 `n` 个点判在不在矩形里\n`O(n × q) = 2.5×10^{11}` → 直接 TLE！\n二维前缀和：数组 `10^{7} × 10^{7}` → 直接 MLE！", size=17.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=112, leading=1.35)
    with s.group("s33-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "解", "降维破局三步曲", tone="sky", accent_top=C.PRIMARY)
        specs = [
            ("1. 容斥拆分", "把每个矩形 `[a, c] × [b, d]` 拆成 **4 个左下前缀查询**（与第 07 讲二维前缀和完全一致）。", "sky"),
            ("2. 排序消 x", "把 `n` 个点与 `4q` 个查询统一按 `x` 升序排列——扫到 `x` 时，BIT 里恰好只装着横坐标 `≤ x` 的点！", "violet"),
            ("3. 树状数组查 y", "离散化 `y` 坐标后，每次前缀查询只是一行 `ask(pos(y))`，单次 **`O(log(n + q))`**！", "mint"),
        ]
        y = by + 6
        for tt, desc, tn in specs:
            C.add_card_in(g, 680, y, 512, 100, tone=tn, radius=12, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, 704, y + 12, 466, tt, size=18.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 704, y + 44, 466, desc, size=17.0, color=C.TEXT, leading=1.3)
            y += 112
    C.add_callout(s, "s33-call", 64, 598, 1152, 56, "为什么 BIT 比线段树更香？二维数点只需要「单点加 + 前缀和」，树状数组仅 10 行且常数快 3 倍！", tone="mint", size=18.5)
    M.save_slide(s, 33, "p2163_motiv")


def slide_34_quadrant_ie() -> None:
    s = M.make_slide(34, "09 · 图解拆解", "四象限容斥：把任意矩形拆成 4 个前缀查询")
    with s.group("s34-diag", bounds=Rect(64, 150, 620, 426)) as g:
        C.add_card_in(g, 64, 150, 620, 426, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 250, 32, "目标矩形：[a, c] × [b, d]", tone="sky", size=16.0)
        ox, oy = 136, 496
        # Axes
        g.line(ox, oy, ox + 490, oy, stroke=C.TEXT_SUB, stroke_width=2.0, marker_end="arrow", marker_size="sm")
        g.line(ox, oy, ox, oy - 280, stroke=C.TEXT_SUB, stroke_width=2.0, marker_end="arrow", marker_size="sm")
        # Regions
        g.rect(ox, oy - 230, 176, 114, fill="#FDF0F6", stroke="#E86CA0", stroke_width=1.4)  # top-left -1
        g.rect(ox + 176, oy - 116, 230, 116, fill="#FDF0F6", stroke="#E86CA0", stroke_width=1.4)  # bottom-right -1
        g.rect(ox, oy - 116, 176, 116, fill="#FFFBEB", stroke="#F59E0B", stroke_width=1.4)  # bottom-left +1
        g.rect(ox + 176, oy - 230, 230, 114, fill="#ECFDF5", stroke="#10B981", stroke_width=2.6)  # target
        # Labels
        C.add_rich_text_in(g, ox + 176, oy - 230, 230, "目标区\n+1 (c, d)", size=18.0, bold=True, color="#047857", align="center", valign="middle", box_h=114, leading=1.3)
        C.add_rich_text_in(g, ox, oy - 230, 176, "多减上左\n-1 (a-1, d)", size=16.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=114, leading=1.3)
        C.add_rich_text_in(g, ox + 176, oy - 116, 230, "多减右下\n-1 (c, b-1)", size=16.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=116, leading=1.3)
        C.add_rich_text_in(g, ox, oy - 116, 176, "补回左下\n+1 (a-1, b-1)", size=16.0, bold=True, color="#B45309", align="center", valign="middle", box_h=116, leading=1.3)
        # Ticks
        C.add_rich_text_in(g, ox + 148, oy + 8, 56, "a-1", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
        C.add_rich_text_in(g, ox + 378, oy + 8, 56, "c", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
        C.add_rich_text_in(g, ox - 56, oy - 126, 48, "b-1", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="end", leading=1.0)
        C.add_rich_text_in(g, ox - 44, oy - 240, 36, "d", size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="end", leading=1.0)
    with s.group("s34-r", bounds=Rect(704, 150, 512, 426)) as g:
        by = M.card_with_badge(g, 704, 150, 512, 426, "∑", "公式与事件拆解", tone="mint", accent_top="#10B981")
        C.add_card_in(g, 728, by + 6, 464, 96, tone="mint", radius=12)
        C.add_rich_text_in(g, 742, by + 6, 436, "ans = F(c, d) - F(a-1, d)\n    - F(c, b-1) + F(a-1, b-1)", size=18.5, bold=True, color="#047857", latin_font=C.F_CODE, align="center", valign="middle", box_h=96, leading=1.35)
        C.add_bullets_in(g, 728, by + 124, 464, [
            "定义 `F(X, Y)` = 横 `≤ X` 且纵 `≤ Y` 的点数",
            "每条询问生成 4 个事件：`{x, y, type=1, id, sgn}`",
            "`sgn` 分别为 `+1, -1, -1, +1`",
            "即使 `a = 0` 使 `a - 1 = -1`，也不越界——BIT 查询自然返 `0`！",
        ], size=18.0, bullet_color="#10B981", space_after=12)
    C.add_callout(s, "s34-call", 64, 598, 1152, 56, "小技巧：离散化 `y` 时，只需要把点的 `y`、询问的 `d` 和 `b - 1` 放进 `raw[]`，省一半排序时间！", tone="sky", size=18.5)
    M.save_slide(s, 34, "quadrant_ie")


def slide_35_event_sort() -> None:
    s = M.make_slide(35, "09 · 核心排序", "同 x 冲突铁律：为什么必须先加点 (0) 后查询 (1)？")
    with s.group("s35-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 174, 260, 32, "× 错误：查询排在加点之前", tone="pink", size=16.0)
        C.add_rich_text_in(g, 88, 228, 512, "点 `(2, 2)` 恰在矩形 `[1, 2] × [1, 2]` 的右边界 `x = 2` 上：", size=18.0, color=C.TEXT, leading=1.3)
        C.add_flow_node_in(g, 116, 294, 456, 68, "① 先执行查询 F(2, 2)", subtitle="此时点 (2, 2) 还没 add 进树状数组！", tone="white", title_size=18.0, sub_size=16.0)
        C.add_arrow_in(g, 344, 362, 344, 404, color="#E86CA0", width=2.6)
        C.add_flow_node_in(g, 116, 412, 456, 68, "② 后执行 add(y=2, +1)", subtitle="来不及了！右边界上的点全部漏数 → WA", tone="pink", title_size=18.0, sub_size=16.0)
        C.add_rich_text_in(g, 88, 510, 512, "闭区间题目遇到边界重合点必错！", size=18.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
    with s.group("s35-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="mint", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 326, 32, "√ 正确：type=0 排在 type=1 前", tone="mint", size=16.0)
        C.add_code_box_in(
            g, 680, 228, 512,
            [
                "bool cmp(const event &a, const event &b)",
                "{",
                "    if (a.x != b.x)",
                "        return a.x < b.x;",
                "    return a.type < b.type; // 0 < 1",
                "}",
            ],
            title="sort_events.cpp", hl_lines=[5], size_px=17.5, line_h_px=27.0,
        )
        C.add_rich_text_in(g, 680, 474, 512, "① 先把所有 `x = 2` 的点全部 `add` 进 BIT\n② 再执行所有 `x = 2` 的查询 → **边界点精确计入 √**", size=18.0, bold=True, color="#047857", align="center", leading=1.45)
    C.add_callout(s, "s35-call", 64, 598, 1152, 56, "扩展：如果是**开区间**（不含边界 `x`），反过来只需把查询放加点前面（`type` 反转）即可！", tone="sky", size=18.5)
    M.save_slide(s, 35, "event_sort")


def slide_36_p2163_trace() -> None:
    s = M.make_slide(36, "09 · 样例手推", "P2163 完整手推：3 个点 + 2 个查询")
    with s.group("s36-top", bounds=Rect(64, 150, 1152, 76)) as g:
        C.add_card_in(g, 64, 150, 1152, 76, tone="white", radius=12, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 88, 150, 1104, "点集：`{(1,1), (1,2), (2,2)}`　｜　查询 1：`[1,2]×[1,2]`　｜　查询 2：`[1,1]×[1,1]`　｜　离散化 `raw = [0, 1, 2]`", size=18.0, bold=True, color=C.TEXT, valign="middle", box_h=76, leading=1.0)
    with s.group("s36-tbl", bounds=Rect(64, 244, 1152, 332)) as g:
        C.add_table_in(
            g, 64, 244, 1152, 332,
            headers=["排序后 x 阶段", "执行的事件", "BIT 前缀状态 [y=0, 1, 2]", "贡献到 ans[]"],
            rows=[
                ["x = 0", "查询 1/2 中含 a-1=0 的 4 个事件", "[0, 0, 0]（尚未加点）", "全部贡献 0"],
                ["x = 1（先点）", "add(y=1), add(y=2)", "[0, 1, 1]（累计 2 点）", "-"],
                ["x = 1（后查）", "q2: +F(1,1) -F(1,0)", "ask(1)=1, ask(0)=0", "q2 = 1 - 0 = 1"],
                ["x = 2（先点）", "add(y=2)", "[0, 1, 2]（累计 3 点）", "-"],
                ["x = 2（后查）", "q1: +F(2,2) -F(2,0)", "ask(2)=3, ask(0)=0", "q1 += 3 → q1 = 3"],
            ],
            col_widths=[1.8, 3.6, 2.7, 1.9],
            header_size=17.5,
            cell_size=16.5,
            aligns=["center", "start", "center", "center"],
            row_tones=["slate", "sky", "violet", "sky", "mint"],
        )
    C.add_callout(s, "s36-call", 64, 598, 1152, 56, "最终结果：查询 1 `[1,2]×[1,2]` 得 `3`，查询 2 `[1,1]×[1,1]` 得 `1`，与样例输出 100% 吻合 √！", tone="mint", size=18.5)
    M.save_slide(s, 36, "p2163_trace")


def _p2163_code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "mint") -> None:
    s = M.make_slide(page, f"09 · 母题三代码 ({part})", title)
    wide = (page == 41)
    cw = 766 if wide else 686
    rx = cw + 84
    rw = 1216 - rx
    sz = 16.5 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P2163_CODE[start - 1:end],
        title=f"P2163_points.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=25.5, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, c1b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p2163_code{part[0]}")


def slide_42_compare_all() -> None:
    s = M.make_slide(42, "10 · 全景选型", "扫描线三大经典模型横向对比总表")
    with s.group("s42-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["经典模型", "拆出的事件", "同 x 排序优先级", "底层 1D 工具", "时间复杂度"],
            rows=[
                ["矩形面积并", "竖边 (+1 / -1)", "推荐 +1 优先", "无标记线段树 (cnt/len)", "O(n log n)"],
                ["矩形周长并", "竖边 (+1 / -1)", "必须 +1 在 -1 前", "区间合并线段树 (seg)", "O(n log n)"],
                ["离线二维数点", "点 (0) + 4 查询 (1)", "闭区间：0 在 1 前", "树状数组 (BIT)", "O((n+q) log(n+q))"],
                ["二维偏序/逆序对", "原序列按值/位扫", "相同值看严格/非严格", "权值 BIT / 线段树", "O(n log n)"],
            ],
            col_widths=[2.2, 2.2, 2.2, 2.3, 1.8],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint", "amber"],
        )
    with s.group("s42-tip", bounds=Rect(64, 488, 1152, 92)) as g:
        C.add_card_in(g, 64, 488, 1152, 92, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "升维预告：**一维**用双指针/前缀和，**二维**用扫描线 + BIT/线段树，那**三维偏序 `(a, b, c)`** 怎么办？\n答案：第 57 讲 **CDQ 分治**（外层排序消 `a`，归并消 `b`，BIT 查 `c`）！", size=18.5, color=C.TEXT, valign="middle", box_h=92, leading=1.35)
    C.add_callout(s, "s42-call", 64, 598, 1152, 56, "一套思想打通一维 → 二维 → 三维：排序消灭一维，数据结构接管另一维！", tone="sky", size=19.0)
    M.save_slide(s, 42, "compare_all")


def slide_43_pitfalls1() -> None:
    s = M.make_slide(43, "11 · 结构化避坑 (1/2)", "四大高频翻车现场：原子区间与贴边排序")
    with s.group("s43-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "面积/周长并忘记右端点减 1（点段混淆）",
            [
                ("触发原因", "把离散点下标 [l, r]\n直接当线段树区间", "slate"),
                ("错误写法", "update(1, 1, m, l, r, v);\nlen = raw[r] - raw[l];", "pink"),
                ("正确写法", "update(1, 1, m-1, l, r-1, v);\nlen = raw[r+1] - raw[l];", "mint"),
                ("自检口诀", "点离散、段建树\n右减一、长 r+1 减 l", "amber"),
            ],
        )
    with s.group("s43-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "周长并同 x 排序顺序写反（贴边矩形 WA）",
            [
                ("触发原因", "仅按 x 排序\n未规定 +1 / -1 顺序", "slate"),
                ("错误写法", "return a.x < b.x;\n(或 a.tag < b.tag)", "pink"),
                ("正确写法", "if (a.x != b.x) return ...;\nreturn a.tag > b.tag;", "mint"),
                ("自检口诀", "贴边先入后出\n+1 永远压住 -1", "amber"),
            ],
        )
    C.add_callout(s, "s43-call", 64, 598, 1152, 56, "快速验收：把两个紧贴矩形 `[0,0,2,2]` 和 `[2,0,4,2]` 丢进周长程序，输出必须是 **`12`** 而非 `16`！", tone="pink", size=19.0)
    M.save_slide(s, 43, "pitfalls1")


def slide_44_pitfalls2() -> None:
    s = M.make_slide(44, "11 · 结构化避坑 (2/2)", "四大高频翻车现场：溢出、叶子越界与事件序")
    with s.group("s44-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "面积并 2n 数组开小、漏开 ll、pushup 越界",
            [
                ("触发原因", "Maxn 只开 n 未乘 2\n或漏 else if (l == r)", "slate"),
                ("错误写法", "#define Maxn 100000\nint ans = 0;", "pink"),
                ("正确写法", "#define Maxn 200000\ntypedef long long ll;", "mint"),
                ("自检口诀", "矩形有两边 → 2n\n面积上 10^{18} → ll", "amber"),
            ],
        )
    with s.group("s44-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "二维数点同 x 查询排在加点前导致漏数",
            [
                ("触发原因", "事件排序没比 type\n闭区间边界点丢失", "slate"),
                ("错误写法", "ev = {..., type=1};\n只按 x 升序排序", "pink"),
                ("正确写法", "点 type=0, 查 type=1\nreturn a.type < b.type;", "mint"),
                ("自检口诀", "闭区间先点后查\n开区间先查后点", "amber"),
            ],
        )
    C.add_callout(s, "s44-call", 64, 598, 1152, 56, "顺便检查：`P2163` 中 `ev[]` 数组必须开 **`5 × Maxn`**（`n` 个点 + `4q` 个查询事件）！", tone="amber", size=19.0)
    M.save_slide(s, 44, "pitfalls2")


def slide_45_contest_tips() -> None:
    s = M.make_slide(45, "12 · 赛制实战", "OI / ICPC / CF 三大舞台扫描线实战要点")
    with s.group("s45-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOIP / 省选 / NOI）", "sky", [
                "扫描线常作为**问题转化后的最后一步引擎**（如 IOI 2024 *Nile*）",
                "遇到矩形覆盖 + **区间最大值**（如 P1502《窗口的星星》），换成懒标记线段树",
                "5×10^{5} 事件时务必用 `ios::sync_with_stdio(false)` 防读入超时",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "计算几何中大量光线/遮挡问题可归约为一维扫描线区间并",
                "能用 **BIT 离线二维数点**就绝不手写二维树套树，省 40 分钟调试",
                "注意浮点数坐标周长/面积并需配 `eps` 去重",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF 2000–2500 常考区间种数：离线扫右端点 `r`",
                "遇到「`[l, r]` 内满足条件数」，常拆成两个前缀查询离线 BIT",
                "严防 `unordered_map` 被卡，离散化数组永远最稳！",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s45-call", 64, 596, 1152, 56, "一句话总结：离线 + 扫描线 + BIT/线段树，是竞赛性价比最高的「降维打击三件套」。", tone="sky", size=19.0)
    M.save_slide(s, 45, "contest_tips")


def slide_46_checklist_hw() -> None:
    s = M.make_slide(46, "12 · 总结与练习", "通关自检清单与分层刷题路线")
    with s.group("s46-l", bounds=Rect(64, 152, 520, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 422, "√", "学完本讲必须能默写", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 472, [
            "能解释原子区间 `r - 1` 与 `raw[r + 1] - raw[l]`",
            "能说出扫描线为何无需 `pushdown` 的 3 条件",
            "盲打 `P5490` 面积并与 `P1856` 周长并 `seg` 合并",
            "能把任意矩形查询拆成 4 个前缀事件 + BIT",
            "牢记两套同 `x` 排序优先级（`+1` / `type=0`）",
        ], size=18.5, bullet_color="#10B981", space_after=14)
    with s.group("s46-r", bounds=Rect(604, 152, 612, 422)) as g:
        C.add_card_in(g, 604, 152, 612, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=22.0)
        C.add_table_in(
            g, 626, 224, 568, 290,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "洛谷 P1972《HH 的项链》", "扫右端点 + BIT 维护末次"],
                ["核心", "洛谷 P5490《矩形面积并》", "原子区间 + 无 pushdown"],
                ["核心", "洛谷 P1856《矩形周长》", "seg 合并 + 贴边排序"],
                ["核心", "洛谷 P2163《园丁的烦恼》", "四象限容斥 + 离线 BIT"],
                ["进阶", "洛谷 P1502《窗口的星星》", "矩形转懒标记最大值"],
            ],
            col_widths=[1.2, 3.2, 2.8],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "sky", "amber"],
        )
        C.add_rich_text_in(g, 628, 526, 564, "建议：先把 P5490 / P1856 / P2163 三道模板各独立敲通一遍！", size=17.0, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s46-call", 64, 596, 1152, 56, "小彩蛋：P1972《HH 的项链》是检验你是否真正理解离线扫描线思维的最佳试金石！", tone="mint", size=19.0)
    M.save_slide(s, 46, "checklist_hw")


def slide_47_next_preview() -> None:
    s = M.make_slide(47, "13 · 下讲预告", "下一讲（第 38 讲）：换根 DP 与树上背包")
    with s.group("s47-cards", bounds=Rect(64, 154, 1152, 326)) as g:
        C.add_card_in(g, 64, 154, 560, 326, tone="sky", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 90, 174, 210, 34, "本讲已斩获技能", tone="sky", size=16.5)
        C.add_bullets_in(g, 90, 226, 508, [
            "离线排序降维与事件模拟思维",
            "无 `pushdown` 扫描线与 `seg` 区间合并",
            "四象限容斥 + 树状数组高效二维数点",
        ], size=19.5, bullet_color=C.PRIMARY, space_after=16)
        C.add_card_in(g, 656, 154, 560, 326, tone="violet", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 682, 174, 250, 34, "第 38 讲即将解锁的树上神技", tone="violet", size=16.5)
        C.add_bullets_in(g, 682, 226, 508, [
            "**洛谷 P3478**：换根 DP（二次扫描差量转移）",
            "**洛谷 P2014**：树上依赖背包（严格 `O(n m)` 上下界）",
            "**洛谷 P2607**：基环树森林最大权独立集",
        ], size=19.5, bullet_color="#8B5CF6", space_after=16)
    with s.group("s47-nav", bounds=Rect(64, 500, 1152, 78)) as g:
        C.add_flow_node_in(g, 64, 500, 340, 78, "第 36 讲（已完成）", subtitle="权值树 · 动态开点 · 树上二分", tone="slate")
        C.add_arrow_in(g, 414, 539, 464, 539, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 500, 340, 78, "第 37 讲（当前完成）", subtitle="扫描线与离线查询思维", tone="mint")
        C.add_arrow_in(g, 824, 539, 874, 539, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 500, 332, 78, "第 38 讲（下一站）", subtitle="换根 DP 与树上背包", tone="violet")
    C.add_callout(s, "s47-call", 64, 598, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— 下讲走进「一叶知秋、二次扫描」的树形 DP 进阶世界！", tone="violet", size=19.5)
    M.save_slide(s, 47, "next_preview")


def build_part3() -> None:
    slide_33_p2163_motiv()
    slide_34_quadrant_ie()
    slide_35_event_sort()
    slide_36_p2163_trace()
    _p2163_code_slide(
        37, "1/5", "P2163 源码：事件数组与排序规则", 1, 14, [2, 6, 13],
        "事件结构体", ["`ev[]` 开 **`5 × Maxn`**", "`type=0` 加点，`type=1` 查询", "`sgn` 存容斥符号 `+1 / -1`"],
        "排序优先级", "先按 `x` 升序，同 `x` 按 `type` 升序（加点 `0` 排在查询 `1` 之前）。",
        "忘记按 `type` 排序是闭区间二维数点 WA 的头号元凶！", "mint",
    )
    _p2163_code_slide(
        38, "2/5", "P2163 源码：超短 12 行树状数组", 15, 28, [16, 20, 26],
        "BIT 极简三函数", ["`lowbit(x) = x & (-x)`", "`add(p, v)` 单点加 1", "`ask(p)` 查前缀 `[1, p]` 和"],
        "为何能省下 40 行？", "因为查询永远是左下角 `(0, 0)` 到 `(X, Y)` 的前缀矩形，树状数组天生为它而生！",
        "BIT 空间 `tr[Maxn * 5 + 5]`，比线段树小 4 倍且跑得飞快。", "sky",
    )
    _p2163_code_slide(
        39, "3/5", "P2163 源码：读入点与拆解 4 类查询", 29, 42, [39, 46 if False else 35, 40],
        "读入点集阶段", ["点坐标 `(x, y)` 生成 `type = 0`", "`id` 与 `sgn` 占位无需使用", "把点 `y` 压入 `raw[]` 待离散"],
        "边界兼容检查", "若出现 `y = 0` 或 `b = 0` 导致 `b - 1 = -1`，离散化时 `-1` 照常排到最前面作为下标 1，**无需任何特判！**",
        "统一 `1-indexed` 离散化让树状数组永远不会陷入 `p = 0` 死循环！", "violet",
    )
    _p2163_code_slide(
        40, "4/5", "P2163 源码：四象限拆分与离散排序", 43, 56, [47, 48, 49, 50, 55],
        "4 条事件核对", ["`(c, d)` → `+1`", "`(a-1, d)` → `-1`", "`(c, b-1)` → `-1`", "`(a-1, b-1)` → `+1`"],
        "只离散 y 不离散 x", "`raw[]` 只收 `d, b-1` 与点 `y`，最多 `n+2q` 个数，空间紧凑。",
        "离散化前务必核对 `m` 是去重后长度，用于 `add()` 上界！", "sky",
    )
    _p2163_code_slide(
        41, "5/5", "P2163 源码：扫线汇总与编译验收", 57, 70, [60, 62, 64, 67],
        "最后 14 行收官", ["`lower_bound` 映射 `pos`", "加点调 `add(pos, 1)`", "查询累加 `sgn * ask(pos)`"],
        "实测验收结果", "3 点 2 查样例 → **`3`、`1`** √\n`g++-15 -Wall -Werror` 零警告！",
        "注意：答案数组 `ans[]` 对应原查询编号 `1..q`，顺序输出即可。", "mint",
    )
    slide_42_compare_all()
    slide_43_pitfalls1()
    slide_44_pitfalls2()
    slide_45_contest_tips()
    slide_46_checklist_hw()
    slide_47_next_preview()
