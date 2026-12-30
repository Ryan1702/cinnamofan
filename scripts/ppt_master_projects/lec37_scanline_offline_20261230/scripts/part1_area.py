"""Part 1 (Slides 1–16): Cover, Map, Sweep-Line Intuition, Atomic Intervals & P5490."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 37 讲",
        title_lines=["扫描线与离线", "查询思维"],
        subtitle_en="Sweep Line & Offline Query Thinking",
        intro="用一把移动的直尺把二维平面切开成一维切片：\n矩形面积并、周长并、离线二维数点三大模板一次吃透。",
        tags=[("矩形面积并", "sky"), ("矩形周长并", "violet"), ("二维数点", "mint")],
        title_size=54.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "核心模型预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 246, tone="white", radius=14, border_w=1.2)
    M.draw_p5490_plane(pv, 822, 220, 340, 182, sweep_x=150, shade_strip=(150, 200), show_cover_bar=True, cover_y=(100, 255))
    M.pill_tag(pv, 1006, 232, 138, 28, "len = 155", tone="mint", size=16.0)
    C.add_card_in(pv, 764, 460, 424, 48, tone="sky", radius=12, border_w=1.2)
    C.add_rich_text_in(pv, 780, 460, 392, "面积 = ∑ len[1] × (x_{i+1} - x_{i})", size=17.5, color=C.PRIMARY_DARK, bold=True, align="center", valign="middle", box_h=48, leading=1.0)
    for i, (lbl, tn) in enumerate([("P5490 面积", "sky"), ("P1856 周长", "violet"), ("P2163 数点", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码已通过 g++-15 零警告编译验证", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "本讲三大扫描线模型与三大配套母题")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 220)) as g:
        specs = [
            ("tabler-outline/layers-linked", "主线一 · 矩形面积并", "sky", [
                "竖边事件按 `x` 排序推进",
                "原子区间映射 **`r - 1`** 防错",
                "无 `pushdown` 的 `cnt + len`",
            ]),
            ("tabler-outline/compass", "主线二 · 矩形周长并", "violet", [
                "竖边增减 `|len - lastLen|`",
                "横边段数 `seg` 与端点粘连",
                "贴边矩形排序 **`+1` 优先**",
            ]),
            ("tabler-outline/target", "主线三 · 离线二维数点", "mint", [
                "矩形查询拆 4 个前缀和事件",
                "同 `x` 先加点后查询",
                "`y` 离散化 + 树状数组秒杀",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 148, cw, 220, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 166, cw - 40, ic, tt, tone=tn, title_size=21.5)
            C.add_bullets_in(g, x + 20, by + 6, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=10)
    with s.group("s2-tbl", bounds=Rect(64, 388, 1152, 198)) as g:
        C.add_table_in(
            g, 64, 388, 1152, 198,
            headers=["配套母题", "核心数据结构", "最容易翻车的细节", "时间复杂度"],
            rows=[
                ["洛谷 P5490《矩形面积并》", "离散化 + 无标记线段树", "原子区间 [l, r] 对应 raw[r+1] - raw[l]", "O(n log n)"],
                ["洛谷 P1856《矩形周长》", "4 字段合并线段树", "同 x 先入边(+1)后出边(-1)", "O(n log n)"],
                ["洛谷 P2163《园丁的烦恼》", "事件排序 + 树状数组", "同 x 先加点(0)后查询(1)", "O((n+q) log(n+q))"],
            ],
            col_widths=[2.7, 2.35, 3.3, 1.65],
            header_size=18.5,
            cell_size=18.0,
            aligns=["start", "center", "start", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    C.add_callout(s, "s2-call", 64, 602, 1152, 54, "核心思想：与其同时处理整个二维平面，不如把一维排序变成「时间轴」，降维成动态一维维护！", tone="sky", size=19.0)
    M.save_slide(s, 2, "map")


def slide_03_online_vs_offline() -> None:
    s = M.make_slide(3, "02 · 思维跃迁", "在线 vs 离线：为什么要先读完所有询问？")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 174, 210, 34, "在线硬刚二维平面", tone="pink", size=16.5)
        C.add_bullets_in(g, 88, 232, 512, [
            "边读入边回答，不知道未来会出现什么矩形",
            "二维坐标 `(x, y)` 同时变化，两维都得动态维护",
            "需要写二维线段树 / 树套树 / K-D Tree",
            "代码 150 行+，空间易炸，常数巨大",
        ], size=19.0, bullet_color="#E86CA0", space_after=16)
        C.add_rich_text_in(g, 88, 502, 512, "除非题目**强制在线加密**，否则别硬刚！", size=18.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
    with s.group("s3-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="mint", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 210, 34, "离线排序降维（扫描线）", tone="mint", size=16.5)
        C.add_bullets_in(g, 680, 232, 512, [
            "先读完所有矩形/点/查询，统一拆成**事件**",
            "按 `x` 坐标排序，让 `x` 变成**只增不减的时间**",
            "只要维护当前直尺上的**一维 `y` 切片**",
            "普通线段树 / BIT 就能搞定，仅 60 行！",
        ], size=19.0, bullet_color="#10B981", space_after=16)
        C.add_rich_text_in(g, 680, 502, 512, "2D 静态问题 → **时间轴 + 1D 动态数据结构**", size=18.0, bold=True, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s3-call", 64, 596, 1152, 56, "这就是竞赛里最重要的降维心法之一：凡是没写「强制在线」，第一反应先看能不能离线排序！", tone="mint", size=19.0)
    M.save_slide(s, 3, "online_vs_offline")


def slide_04_why_naive_fails() -> None:
    s = M.make_slide(4, "02 · 破局直觉", "求矩形面积并：暴力网格与容斥为什么双双阵亡？")
    with s.group("s4-grid", bounds=Rect(64, 152, 1152, 250)) as g:
        specs = [
            ("方案 A · 二维网格涂色", "pink", "把坐标压进数组逐格打 1", "坐标可达 `10^{9}`！\n网格需 `10^{18}` 字节 → 直接 MLE"),
            ("方案 B · 容斥原理", "amber", "奇加偶减所有子集交面积", "`n = 10^{5}` 时有 `2^{n}` 个子集\n时间复杂度指数爆炸 → 必 TLE"),
            ("方案 C · 扫描线切片", "mint", "竖直直线从左往右切", "只有 `2n` 条竖边事件！\n线段树维护覆盖长度 → **`O(n log n)`**"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, sub, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 250, tone=tn, radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 22, 174, cw - 44, tt, size=21.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, x + 22, 218, cw - 44, sub, size=18.0, color=C.TEXT_SUB, leading=1.2)
            C.add_card_in(g, x + 20, 268, cw - 40, 112, tone="white", radius=12)
            C.add_rich_text_in(g, x + 32, 268, cw - 64, desc, size=18.0, bold=True, color=C.TEXT, align="center", valign="middle", box_h=112, leading=1.4)
    with s.group("s4-flow", bounds=Rect(64, 422, 1152, 156)) as g:
        C.add_card_in(g, 64, 422, 1152, 156, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 440, 1100, "把每个矩形 `[x1, y1, x2, y2]` 拆成 2 条竖边事件：", size=20.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_flow_node_in(g, 90, 486, 440, 70, "左边入事件：(x1, y1, y2, tag = +1)", subtitle="直尺经过 x1：区间 [y1, y2] 覆盖次数 +1", tone="sky", title_size=17.5, sub_size=16.0)
        C.add_flow_node_in(g, 740, 486, 440, 70, "右边出事件：(x2, y1, y2, tag = -1)", subtitle="直尺离开 x2：区间 [y1, y2] 覆盖次数 -1", tone="pink", title_size=17.5, sub_size=16.0)
        C.add_arrow_in(g, 540, 521, 728, 521, color=C.PRIMARY, width=2.8)
        M.pill_tag(g, 634, 496, 128, 28, "矩形成对", tone="mint", size=16.0)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "核心转化：在相邻两条竖边 `x_{i}` 与 `x_{i+1}` 之间，被覆盖的 `y` 总长度是**完全恒定的**！", tone="sky", size=19.0)
    M.save_slide(s, 4, "why_naive_fails")


def slide_05_ruler_model() -> None:
    s = M.make_slide(5, "02 · 破局直觉", "扫描线直尺模型：把面积并切成一个个矩形条")
    with s.group("s5-plane", bounds=Rect(64, 150, 668, 424)) as g:
        C.add_card_in(g, 64, 150, 668, 424, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 270, 32, "相邻竖边之间就是一个实心矩形条", tone="sky", size=16.0)
        M.draw_p5490_plane(g, 138, 224, 548, 300, sweep_x=150, shade_strip=(150, 200), show_cover_bar=True, cover_y=(100, 255))
        M.pill_tag(g, 278, 434, 84, 28, "条 1", tone="sky", size=16.0)
        M.pill_tag(g, 412, 384, 84, 28, "条 2", tone="mint", size=16.0)
        M.pill_tag(g, 542, 306, 84, 28, "条 3", tone="violet", size=16.0)
    with s.group("s5-r", bounds=Rect(752, 150, 464, 424)) as g:
        C.add_card_in(g, 752, 150, 464, 210, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 776, 170, 416, "面积累加公式", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_card_in(g, 776, 212, 416, 62, tone="mint", radius=10)
        C.add_rich_text_in(g, 790, 212, 388, "ans += len[1] × (x_{i+1} - x_{i})", size=19.0, bold=True, color="#047857", align="center", valign="middle", box_h=62, leading=1.0)
        C.add_rich_text_in(g, 776, 290, 416, "`len[1]` = 当前直尺上**至少被 1 个矩形覆盖**的 `y` 区间总长度（自动去重！）。", size=17.5, color=C.TEXT_SUB, leading=1.38)
        C.add_card_in(g, 752, 378, 464, 196, tone="sky", radius=16)
        C.add_rich_text_in(g, 776, 398, 416, "为什么只需扫到 i < ec？", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 776, 438, 416, [
            "共 `2n` 条边，相邻间隙只有 `2n - 1` 条",
            "最后一条边右边没有任何矩形（`len = 0`）",
            "避免 `e[i + 1]` 越界读取脏数据",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=8)
    C.add_callout(s, "s5-call", 64, 596, 1152, 56, "直觉验证：不管 10 个矩形怎么重叠，直尺只关心每个 `y` 小段有没有被覆盖（cnt > 0），重叠部分绝不重算！", tone="sky", size=18.5)
    M.save_slide(s, 5, "ruler_model")


def slide_06_atomic_intervals() -> None:
    s = M.make_slide(6, "03 · 头号防错", "原子区间映射：为什么右端点必须写 `r - 1`？")
    with s.group("s6-top", bounds=Rect(64, 150, 1152, 196)) as g:
        C.add_card_in(g, 64, 150, 1152, 196, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 168, 1100, "把离散化后的 `m = 4` 个 `y` 坐标 `[100, 150, 200, 255]` 看作 4 个**点**，它们之间夹着 **`m - 1 = 3` 个原子段**：", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        # Number line with 4 points and 3 segments
        xs = [190, 490, 790, 1090]
        for i in range(3):
            col = ["#EBF4FF", "#F5F3FF", "#ECFDF5"][i]
            bd = ["#4A90E2", "#8B5CF6", "#10B981"][i]
            tx = ["#2563EB", "#6D28D9", "#047857"][i]
            g.rect(xs[i], 244, xs[i+1] - xs[i], 42, rx=6, fill=col, stroke=bd, stroke_width=1.8)
            C.add_rich_text_in(g, xs[i], 244, xs[i+1] - xs[i], f"段 {i+1}：[{[100,150,200][i]}, {[150,200,255][i]}]", size=17.5, bold=True, color=tx, align="center", valign="middle", box_h=42, leading=1.0)
        for i, yv in enumerate([100, 150, 200, 255]):
            g.circle(xs[i], 265, 9, fill=C.WHITE, stroke=C.TEXT, stroke_width=2.2)
            C.add_rich_text_in(g, xs[i] - 58, 296, 116, f"raw[{i+1}]={yv}", size=16.5, color=C.TEXT_MUTED, latin_font=C.F_CODE, align="center", leading=1.0)
    with s.group("s6-bot", bounds=Rect(64, 366, 1152, 212)) as g:
        C.add_card_in(g, 64, 366, 560, 212, tone="pink", radius=16, accent_left="#E86CA0")
        C.add_rich_text_in(g, 90, 386, 508, "× 错误理解：把点当区间 [l, r]", size=20.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_bullets_in(g, 90, 426, 508, [
            "区间 `[100, 150]` 和 `[150, 200]` 在端点 **150** 撞车",
            "一旦撤销 `[100, 150]`，会把 150 也误减成 0",
            "线段树叶子的长度 `raw[l] - raw[l]` 变成 `0`！",
        ], size=18.0, bullet_color="#E86CA0", space_after=10)
        C.add_card_in(g, 656, 366, 560, 212, tone="mint", radius=16, accent_left="#10B981")
        C.add_rich_text_in(g, 682, 386, 508, "√ 正确理解：叶子 u 代表 [raw[l], raw[r+1]]", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 682, 426, 508, [
            "整棵线段树只建在 **`[1, m - 1]`** 这 `m - 1` 个段上",
            "修改 `[100, 200]`（点 `1..3`）→ 更新段 **`[1, 2]`**",
            "即 `l = pos(y1)`, **`r = pos(y2) - 1`**，零重叠！",
        ], size=18.0, bullet_color="#10B981", space_after=10)
    C.add_callout(s, "s6-call", 64, 598, 1152, 56, "口诀：**点离散、段建树、右减一、长 `raw[r+1]-raw[l]`** —— 四句背熟，扫描线永不错边界！", tone="amber", size=19.0)
    M.save_slide(s, 6, "atomic_intervals")


def slide_07_trace1() -> None:
    s = M.make_slide(7, "03 · 样例手推 (1/2)", "P5490 扫描过程：x = 100 与 x = 150 两步")
    with s.group("s7-l", bounds=Rect(64, 150, 560, 426)) as g:
        C.add_card_in(g, 64, 150, 560, 426, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 168, 316, 32, "第 1 步：x = 100（R1 入边 +1）", tone="sky", size=16.0)
        M.draw_p5490_plane(g, 134, 224, 456, 228, sweep_x=100, shade_strip=(100, 150), show_cover_bar=True, cover_y=(100, 200))
        C.add_card_in(g, 88, 488, 512, 68, tone="sky", radius=12)
        C.add_rich_text_in(g, 102, 488, 484, "段 1,2 +1 → `len[1] = 100`\n累加：`100 × (150 - 100) = 5,000`", size=17.5, color=C.PRIMARY_DARK, bold=True, align="center", valign="middle", box_h=68, leading=1.28)
    with s.group("s7-r", bounds=Rect(656, 150, 560, 426)) as g:
        C.add_card_in(g, 656, 150, 560, 426, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 168, 316, 32, "第 2 步：x = 150（R2 入边 +1）", tone="mint", size=16.0)
        M.draw_p5490_plane(g, 726, 224, 456, 228, sweep_x=150, shade_strip=(150, 200), show_cover_bar=True, cover_y=(100, 255))
        C.add_card_in(g, 680, 488, 512, 68, tone="mint", radius=12)
        C.add_rich_text_in(g, 694, 488, 484, "段 2,3 +1 → 段 2 变 `cnt=2`，`len[1] = 155`\n累加：`155 × (200 - 150) = 7,750`", size=17.5, color="#047857", bold=True, align="center", valign="middle", box_h=68, leading=1.28)
    C.add_callout(s, "s7-call", 64, 598, 1152, 56, "注意重叠段 `[150, 200]`：它的 `cnt` 变成 `2`，但对 `len[1]` 只贡献 **1 次**长度 `50`！", tone="mint", size=19.0)
    M.save_slide(s, 7, "trace1")


def slide_08_trace2() -> None:
    s = M.make_slide(8, "03 · 样例手推 (2/2)", "P5490 扫描过程：x = 200 出边与总面积核对")
    with s.group("s8-l", bounds=Rect(64, 150, 560, 426)) as g:
        C.add_card_in(g, 64, 150, 560, 426, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 168, 316, 32, "第 3 步：x = 200（R1 出边 -1）", tone="violet", size=16.0)
        M.draw_p5490_plane(g, 134, 224, 456, 228, sweep_x=200, shade_strip=(200, 250), show_cover_bar=True, cover_y=(150, 255))
        C.add_card_in(g, 88, 488, 512, 68, tone="violet", radius=12)
        C.add_rich_text_in(g, 102, 488, 484, "段 1,2 -1 → 段 2 仍 `cnt=1`，`len[1] = 105`\n累加：`105 × (250 - 200) = 5,250`", size=17.5, color="#6D28D9", bold=True, align="center", valign="middle", box_h=68, leading=1.28)
    with s.group("s8-r", bounds=Rect(656, 150, 560, 426)) as g:
        by = M.card_with_badge(g, 656, 150, 560, 426, "√", "总面积核对（完全一致）", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 678, by + 4, 516, 210,
            headers=["扫描间隙", "有效高度 len[1]", "宽度 dx", "条面积"],
            rows=[
                ["[100, 150]", "100", "50", "5,000"],
                ["[150, 200]", "155", "50", "7,750"],
                ["[200, 250]", "105", "50", "5,250"],
            ],
            col_widths=[2.4, 2.8, 1.8, 2.2],
            header_size=17.5,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "mint", "violet"],
        )
        C.add_card_in(g, 678, 444, 516, 108, tone="mint", radius=12)
        C.add_rich_text_in(g, 692, 460, 488, "扫描线总和：`5000 + 7750 + 5250 = 18000`\n容斥验算：`100×100 + 100×105 - 50×50 = 18000` √", size=17.0, bold=True, color="#047857", align="center", leading=1.42)
    C.add_callout(s, "s8-call", 64, 598, 1152, 56, "注意第 4 步 `x = 250` 是最后一条边，循环 `for (i = 1; i < ec; i++)` 停在 `i = 3`，绝不越界！", tone="violet", size=19.0)
    M.save_slide(s, 8, "trace2")


def slide_09_no_pushdown() -> None:
    s = M.make_slide(9, "04 · 核心不变式", "为什么扫描线线段树可以完全不写 `pushdown`？")
    with s.group("s9-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "1", "三大黄金条件缺一不可", tone="violet", accent_top="#8B5CF6")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "**成对出现**：每个区间 `+1` 之后，必有一个**完全相同区间 `[L, R]`** 的 `-1` 撤销",
            "**永久标记**：`cnt[u]` 贴在完全覆盖的节点上，**绝不下传**给左右儿子",
            "**只查根节点**：每次只读取整棵树总覆盖 `len[1]`，从不查询任意子区间 `[L', R']`！",
        ], size=19.0, bullet_color="#8B5CF6", space_after=18)
    with s.group("s9-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "2", "对比传统懒标记线段树", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 680, by + 8, 512, 232,
            headers=["特性", "传统懒标记", "扫描线 cnt[]"],
            rows=[
                ["区间增减", "任意区间任意改", "同一 [L, R] 成对 +1/-1"],
                ["是否 pushdown", "必须写", "完全不需要！"],
                ["查询范围", "任意 [L, R]", "仅读根节点 len[1]"],
                ["代码简洁度", "较繁琐", "少 20 行且零 bugs"],
            ],
            col_widths=[2.1, 2.3, 2.8],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "center", "center"],
            row_tones=["white", "mint", "sky", "violet"],
        )
        C.add_rich_text_in(g, 680, 492, 512, "只要节点 `cnt[u] > 0`，整段全满，儿子里面是多少根本无所谓！", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.35)
    C.add_callout(s, "s9-call", 64, 596, 1152, 56, "关键提醒：如果题目改要求「查询被覆盖 **≥ 2 次**的面积」，也只需多记一个 `len2[u]`，仍无需 `pushdown`！", tone="sky", size=18.5)
    M.save_slide(s, 9, "no_pushdown")


def slide_10_pushup_walk() -> None:
    s = M.make_slide(10, "04 · 核心不变式", "pushup(u, l, r) 三分支：100% 严丝合缝")
    C.add_code_box(
        s, "s10-code", 64, 152, 620,
        [
            "void pushup(int u, int l, int r)",
            "{",
            "    if (cnt[u] > 0)",
            "        len[u] = raw[r + 1] - raw[l];",
            "    else if (l == r)",
            "        len[u] = 0;",
            "    else",
            "        len[u] = len[u << 1] + len[u << 1 | 1];",
            "}",
        ],
        title="pushup_area.cpp", hl_lines=[3, 4, 5, 6, 8], size_px=18.0, line_h_px=28.0,
    )
    with s.group("s10-r", bounds=Rect(704, 152, 512, 422)) as g:
        specs = [
            ("分支 ① · cnt[u] > 0", "mint", "整段已被至少 1 个矩形完整盖住，覆盖长度直接等于几何跨度 `raw[r + 1] - raw[l]`。"),
            ("分支 ② · cnt[u] == 0 且 l == r", "amber", "已是最底层原子段且没被盖住！**不能访问 `u << 1` 否则数组越界**，必须置 0！"),
            ("分支 ③ · cnt[u] == 0 且 l < r", "sky", "自身没被完整覆盖，但儿子可能被局部覆盖 → 等于左右儿子长度之和。"),
        ]
        y = 152
        for tt, tn, desc in specs:
            C.add_card_in(g, 704, y, 512, 128, tone=tn, radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, 730, y + 16, 464, tt, size=19.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 730, y + 52, 464, desc, size=17.5, color=C.TEXT, leading=1.35)
            y += 146
    C.add_callout(s, "s10-call", 64, 598, 1152, 56, "防 RE 铁律：不写 `else if (l == r)` 直接读 `len[u << 1]`，若节点数组没开 8 倍空间直接数组越界 RE！", tone="pink", size=18.5)
    M.save_slide(s, 10, "pushup_walk")


def slide_11_p5490_stmt() -> None:
    s = M.make_slide(11, "05 · 母题一 P5490", "洛谷 P5490《【模板】扫描线 & 矩形面积并》")
    with s.group("s11-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目要求与数据规模", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "给定 `n` 个四边平行于坐标轴的矩形",
            "每个矩形用左下 `(x1, y1)` 和右上 `(x2, y2)` 描述",
            "求所有矩形**覆盖的总面积并**",
            "`n ≤ 10^{5}`，`0 ≤ x1 < x2 ≤ 10^{9}`，`y` 同理",
        ], size=19.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 88, 434, 512, 112, tone="pink", radius=12)
        C.add_rich_text_in(g, 108, 434, 472, "警惕溢出：最大面积可达 `10^{9} × 10^{9} = 10^{18}`！\n`ans`、`len[]`、`raw[]`、`x` 坐标务必全开 **`long long`**！", size=18.0, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=112, leading=1.38)
    with s.group("s11-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "解", "空间与常量核对", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 680, by + 8, 512, 224,
            headers=["变量", "最大元素数", "定义建议"],
            rows=[
                ["矩形数 n", "10^{5}", "竖边事件 ec = 2n"],
                ["Maxn 宏", "2 × 10^{5}", "#define Maxn 200000"],
                ["raw[] / e[]", "2 × 10^{5}", "Maxn + 5"],
                ["cnt[] / len[]", "8 × 10^{5}", "Maxn << 2"],
            ],
            col_widths=[2.1, 2.0, 3.1],
            header_size=17.5,
            cell_size=17.5,
            aligns=["center", "center", "center"],
            row_tones=["white", "sky", "white", "mint"],
        )
        C.add_rich_text_in(g, 680, 474, 512, "提醒：很多同学错把 `Maxn` 设为 `100000`，忘了 `2n` 条竖边与 `2n` 个 `y` 坐标导致数组直接爆掉！", size=17.5, color=C.TEXT_SUB, leading=1.38)
    C.add_callout(s, "s11-call", 64, 598, 1152, 56, "顺手防撞名：变量名不要写 `y1`（撞 `<cmath>` 贝塞尔函数），本讲统一写成 **`yy1`**！", tone="amber", size=19.0)
    M.save_slide(s, 11, "p5490_stmt")


def _p5490_code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], card1_t: str, card1_b: list[str], card2_t: str, card2_txt: str, callout: str, tone: str = "sky") -> None:
    s = M.make_slide(page, f"05 · 母题一代码 ({part})", title)
    wide = (page == 16)
    cw = 796 if wide else 686
    rx = cw + 84
    rw = 1216 - rx
    sz = 16.0 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P5490_CODE[start - 1:end],
        title=f"P5490_area.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=24.5, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, card1_t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, card1_b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, card2_t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, card2_txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p5490_code{part[0]}")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_online_vs_offline()
    slide_04_why_naive_fails()
    slide_05_ruler_model()
    slide_06_atomic_intervals()
    slide_07_trace1()
    slide_08_trace2()
    slide_09_no_pushdown()
    slide_10_pushup_walk()
    slide_11_p5490_stmt()
    _p5490_code_slide(
        12, "1/5", "P5490 源码：事件结构体与排序规则", 1, 15, [2, 8, 12, 14, 15],
        "关键结构解析", ["第 2 行：`Maxn = 200000` 存 `2n` 边", "第 6–9 行：`x, y1, y2, tag`", "第 13–15 行：按 `x` 升序排列"],
        "为何同 x 让 +1 排前面？", "面积并中同 `x` 的 `dx = 0` 其实影响不大；但在下一章「周长并」中，**`+1` 优先是决定 AC/WA 的生死线！**",
        "统一养成 `a.tag > b.tag` 排序习惯，无缝衔接周长并模板！", "sky",
    )
    _p5490_code_slide(
        13, "2/5", "P5490 源码：无 pushdown 的 pushup", 16, 30, [21, 22, 23, 24, 26],
        "pushup 三分支", ["`cnt[u] > 0`：满覆盖直取跨度", "`l == r`：叶子归零防越界", "其余：左右儿子长度相加"],
        "线段树范围核对", "由于只建在 `m - 1` 个原子段上，节点 `u` 若是 `[l, r]`，覆盖几何长度必为 **`raw[r + 1] - raw[l]`**。",
        "记住：整个扫描线文件里绝对没有一行 `pushdown` 函数！", "violet",
    )
    _p5490_code_slide(
        14, "3/5", "P5490 源码：update 区间覆盖计数", 31, 44, [33, 34, 41],
        "update() 要点", ["完全覆盖直接 `cnt[u] += val`", "立刻调 `pushup(u, l, r)`", "回溯前再次 `pushup(u, l, r)`"],
        "为何回溯也要 pushup？", "如果本节点 `cnt[u] == 0`，它必须靠儿子的新 `len` 汇总更新；即使 `cnt[u] > 0` 也不亏。",
        "因为成对 `+1 / -1`，完全覆盖节点不用管孩子里是谁。", "mint",
    )
    _p5490_code_slide(
        15, "4/5", "P5490 源码：main 读入与 y 坐标离散化", 45, 58, [50, 52, 53, 57, 58],
        "防撞名与双数组", ["第 51 行：使用 `yy1` 避撞 `<cmath>`", "每条矩形插 `+1` 和 `-1` 两条边", "第 58–59 行：去重后共 `m` 个点"],
        "数组空间再检查", "`ec = 2n, yc = 2n`，所以 `e[]` 与 `raw[]` 均开 `Maxn+5`（`200005`），稳妥不越界。",
        "若 `n = 1` 且面积为 0，特判 `l <= r` 避免空区间异常更新。", "sky",
    )
    _p5490_code_slide(
        16, "5/5", "P5490 源码：扫线主循环与编译验收", 59, 72, [61, 63, 64, 66, 67],
        "最后 10 行灵魂", ["第 65 行：右端点 **`- 1`** 转段号", "第 67 行：更新 `[1, m - 1]` 树", "第 68 行：`len[1] × (x_{i+1} - x_{i})`"],
        "实测验收结果", "样例 `2` 个矩形 `[100,100,200,200]` 与 `[150,150,250,255]` → 输出 **`18000`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "面积并完整 72 行通关！下一章挑战更精妙的「矩形周长并」。", "mint",
    )
