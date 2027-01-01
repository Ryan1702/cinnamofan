"""Part 2 (Slides 17–32): Perimeter Union, seg Merge, Touching Sort Trap & P1856."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_17_perim_intuition() -> None:
    s = M.make_slide(17, "06 · 矩形周长并", "周长拆解直觉：所有竖边长度 + 所有横边长度")
    with s.group("s17-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 172, 236, 32, "同一遍扫线，同时算两种边", tone="sky", size=16.0)
        # Draw merged L-shape union with vertical edges in blue and horizontal edges in pink
        # Union of [0,0,4,3] and [2,2,6,5]
        ox, oy = 136, 250
        # Fill union softly
        g.rect(ox, oy + 78, 224, 126, fill="#EBF4FF", stroke="none", fill_opacity=0.65)
        g.rect(ox + 112, oy, 224, 126, fill="#EBF4FF", stroke="none", fill_opacity=0.65)
        # Vertical outer edges (blue)
        for x1, y1, x2, y2 in [(ox, oy + 78, ox, oy + 204), (ox + 112, oy, ox + 112, oy + 78), (ox + 224, oy + 126, ox + 224, oy + 204), (ox + 336, oy, ox + 336, oy + 126)]:
            g.line(x1, y1, x2, y2, stroke="#2563EB", stroke_width=4.5)
        # Horizontal outer edges (pink)
        for x1, y1, x2, y2 in [(ox, oy + 78, ox + 112, oy + 78), (ox + 112, oy, ox + 336, oy), (ox, oy + 204, ox + 224, oy + 204), (ox + 224, oy + 126, ox + 336, oy + 126)]:
            g.line(x1, y1, x2, y2, stroke="#E86CA0", stroke_width=4.5)
        M.pill_tag(g, ox + 168, oy + 244, 180, 30, "竖边 = 蓝色总长", tone="sky", size=16.0)
        M.pill_tag(g, ox + 168, oy - 22, 180, 30, "横边 = 粉色总长", tone="pink", size=16.0)
    with s.group("s17-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 200, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 684, 172, 504, "① 竖边贡献（长度变化量）", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 684, 212, 504, "每次扫过一条竖边后，覆盖总长 `len[1]` 发生多少净变化，就多了多长的**竖直外轮廓**：\n**`ans += |len[1] - lastLen|`**", size=18.0, color=C.TEXT, leading=1.4)
        C.add_card_in(g, 656, 372, 560, 202, tone="pink", radius=16, accent_left="#E86CA0")
        C.add_rich_text_in(g, 684, 392, 504, "② 横边贡献（成对水平边）", size=20.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 684, 432, 504, "在间隙 `dx = x_{i+1} - x_{i}` 内，直尺上有 `seg[1]` 段互不相连的连续覆盖区间，每段上下各 1 条横边：\n**`ans += 2 × seg[1] × dx`**", size=18.0, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s17-call", 64, 598, 1152, 56, "核心难题：横边数量 `seg[1]` 无法只靠 `len[1]` 推出来，必须学会「区间合并」技巧！", tone="violet", size=19.0)
    M.save_slide(s, 17, "perim_intuition")


def slide_18_why_len_fails() -> None:
    s = M.make_slide(18, "06 · 矩形周长并", "为什么仅维护 `len[1]` 算不出水平边数？")
    with s.group("s18-cards", bounds=Rect(64, 154, 1152, 326)) as g:
        C.add_card_in(g, 64, 154, 560, 326, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 90, 174, 240, 32, "情况 A：1 条连续覆盖段", tone="sky", size=16.0)
        g.rect(144, 254, 400, 18, rx=4, fill="#EBF4FF", stroke="#B9D7FA", stroke_width=1.2)
        g.rect(204, 254, 220, 18, rx=4, fill="#4A90E2", stroke="#2563EB", stroke_width=1.5)
        C.add_rich_text_in(g, 90, 304, 508, "覆盖总长 **`len = 6`**，但连续区间只有 **`seg = 1` 段**！\n在宽 `dx` 的条带里，只贡献 **`2 × 1 × dx`** 条横边。", size=18.5, color=C.TEXT, align="center", leading=1.48)
        C.add_chip_in(g, 200, 412, 288, 36, "上下各 1 条 → 系数为 2", tone="mint", size=16.5)

        C.add_card_in(g, 656, 154, 560, 326, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 682, 174, 240, 32, "情况 B：2 条断开覆盖段", tone="violet", size=16.0)
        g.rect(736, 254, 400, 18, rx=4, fill="#EBF4FF", stroke="#B9D7FA", stroke_width=1.2)
        g.rect(756, 254, 110, 18, rx=4, fill="#8B5CF6", stroke="#6D28D9", stroke_width=1.5)
        g.rect(996, 254, 110, 18, rx=4, fill="#8B5CF6", stroke="#6D28D9", stroke_width=1.5)
        C.add_rich_text_in(g, 682, 304, 508, "覆盖总长**同样是 `len = 6`**，却有 **`seg = 2` 段**！\n在宽 `dx` 的条带里，共贡献 **`2 × 2 × dx`** 条横边！", size=18.5, color=C.TEXT, align="center", leading=1.48)
        C.add_chip_in(g, 792, 412, 288, 36, "上下各 2 条 → 系数为 4", tone="violet", size=16.5)
    with s.group("s18-bot", bounds=Rect(64, 500, 1152, 80)) as g:
        C.add_card_in(g, 64, 500, 1152, 80, tone="amber", radius=14)
        C.add_rich_text_in(g, 88, 500, 1104, "因此，线段树每个节点除了 `cnt` 和 `len`，还必须维护：**连续覆盖段数 `seg` + 左右端点是否被覆盖 `lc / rc`**！", size=18.5, bold=True, color="#B45309", align="center", valign="middle", box_h=80, leading=1.0)
    C.add_callout(s, "s18-call", 64, 598, 1152, 56, "顺便记住：另一做法是「横竖各扫一次面积并」，但单遍 `seg` 合并只需 1 棵树，速度更快且通用于区间连通段题！", tone="slate", size=18.5)
    M.save_slide(s, 18, "why_len_fails")


def slide_19_four_fields() -> None:
    s = M.make_slide(19, "06 · 矩形周长并", "节点四件套：cnt、len、seg、lc / rc 语义定义")
    with s.group("s19-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["字段", "类型", "准确含义", "满覆盖 (cnt[u] > 0) 时取值"],
            rows=[
                ["cnt[u]", "int", "本节点被完整覆盖的矩形次数", "> 0"],
                ["len[u]", "int", "本节点区间内被覆盖的总长度", "raw[r + 1] - raw[l]"],
                ["seg[u]", "int", "互不相交的连续覆盖段个数", "1（整段连成一体）"],
                ["lc[u]", "bool", "最左原子段（下标 l）是否被覆盖", "true"],
                ["rc[u]", "bool", "最右原子段（下标 r）是否被覆盖", "true"],
            ],
            col_widths=[1.4, 1.1, 4.3, 3.2],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "start", "center"],
            row_tones=["white", "sky", "violet", "mint", "mint"],
        )
    with s.group("s19-tip", bounds=Rect(64, 488, 1152, 92)) as g:
        C.add_card_in(g, 64, 488, 1152, 92, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "关键直觉：左右儿子紧挨着（`mid` 和 `mid + 1`）时，它们会不会合并成**同一段**？\n只取决于一件事——**左儿子的右端点 `rc[ls]` 和右儿子的左端点 `lc[rs]` 是否同时为 `true`！**", size=18.5, color=C.TEXT, valign="middle", box_h=92, leading=1.35)
    C.add_callout(s, "s19-call", 64, 598, 1152, 56, "这一套 `(seg, lc, rc)` 是线段树区间合并的经典范式，以后做连续 1 段数 / 酒店开房题直接原样照搬！", tone="sky", size=18.5)
    M.save_slide(s, 19, "four_fields")


def slide_20_seg_merge() -> None:
    s = M.make_slide(20, "06 · 图解合并", "视觉验证：seg[u] = seg[ls] + seg[rs] - (rc[ls] && lc[rs])")
    with s.group("s20-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 174, 240, 32, "未接壤：不减 1", tone="violet", size=16.5)
        # Left child [1..3], Right child [4..6]
        C.add_array_strip_in(g, 88, 256, ["■", "■", "□", "□", "■", "■"], indices=["1", "2", "3", "4", "5", "6"], tones=["violet", "violet", "white", "white", "violet", "violet"], cell_w=72, cell_h=52, gap=6, center_in=(84, 520))
        g.line(344, 224, 344, 336, stroke="#E86CA0", stroke_width=2.4, dash="5,4")
        M.pill_tag(g, 222, 346, 154, 28, "rc[ls]=false", tone="slate", size=16.0)
        M.pill_tag(g, 466, 346, 154, 28, "lc[rs]=false", tone="slate", size=16.0)
        C.add_card_in(g, 92, 404, 504, 134, tone="violet", radius=12)
        C.add_rich_text_in(g, 112, 404, 464, "`seg[ls] = 1`, `seg[rs] = 1`\n`rc[ls] && lc[rs] = false` → 不减 1\n**`seg[u] = 1 + 1 - 0 = 2`** √", size=18.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=134, leading=1.42)
    with s.group("s20-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 240, 32, "中缝接壤：合并减 1！", tone="mint", size=16.5)
        C.add_array_strip_in(g, 680, 256, ["■", "□", "■", "■", "□", "■"], indices=["1", "2", "3", "4", "5", "6"], tones=["mint", "white", "mint", "mint", "white", "mint"], cell_w=72, cell_h=52, gap=6, center_in=(676, 520))
        g.line(936, 224, 936, 336, stroke="#10B981", stroke_width=2.8, dash="5,4")
        M.pill_tag(g, 814, 346, 154, 28, "rc[ls]=true", tone="mint", size=16.0)
        M.pill_tag(g, 1058, 346, 154, 28, "lc[rs]=true", tone="mint", size=16.0)
        C.add_card_in(g, 684, 404, 504, 134, tone="mint", radius=12)
        C.add_rich_text_in(g, 704, 404, 464, "`seg[ls] = 2`, `seg[rs] = 2`\n`rc[ls] && lc[rs] = true` → 中间粘成一段！\n**`seg[u] = 2 + 2 - 1 = 3`** √", size=18.5, bold=True, color="#047857", align="center", valign="middle", box_h=134, leading=1.42)
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "端点继承更简单：`lc[u] = lc[ls]; rc[u] = rc[rs];`（仅在 `cnt[u] == 0` 且非叶子时使用）。", tone="mint", size=19.0)
    M.save_slide(s, 20, "seg_merge")


def slide_21_touching_trap() -> None:
    s = M.make_slide(21, "07 · 生死红线", "贴边矩形排序反例：为什么同 x 必须先 `+1` 后 `-1`？")
    with s.group("s21-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 172, 260, 32, "× 错误排序：同 x 先 -1 后 +1", tone="pink", size=16.0)
        # Two touching squares [0,0,2,2] and [2,0,4,2]
        g.rect(176, 250, 150, 110, fill="#FDF0F6", stroke="#E86CA0", stroke_width=2.0)
        g.rect(326, 250, 150, 110, fill="#EBF4FF", stroke="#4A90E2", stroke_width=2.0)
        g.line(326, 232, 326, 378, stroke="#BE2E6B", stroke_width=4.0, dash="5,4")
        C.add_rich_text_in(g, 196, 290, 110, "R1", size=20.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
        C.add_rich_text_in(g, 346, 290, 110, "R2", size=20.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 88, 396, 512, "在 `x = 2` 处：\n① 先处理 R1 出边 `-1` → `len` 跌成 `0`（**多算 +2**）\n② 再处理 R2 入边 `+1` → `len` 涨回 `2`（**多算 +2**）\n**总周长错算出 `16`！（正确应为 `12`）**", size=18.0, color="#BE2E6B", align="center", leading=1.42)
    with s.group("s21-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="mint", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 172, 260, 32, "√ 正确排序：同 x 先 +1 后 -1", tone="mint", size=16.0)
        g.rect(768, 250, 300, 110, fill="#ECFDF5", stroke="#10B981", stroke_width=2.6)
        g.line(918, 250, 918, 360, stroke="#A7F3D0", stroke_width=2.0, dash="4,4")
        C.add_rich_text_in(g, 788, 290, 260, "合并成 4×2 大矩形", size=19.0, bold=True, color="#047857", align="center", leading=1.0)
        C.add_rich_text_in(g, 680, 396, 512, "在 `x = 2` 处：\n① 先处理 R2 入边 `+1` → `cnt` 变成 `2`，`len` 保持 `2`\n② 再处理 R1 出边 `-1` → `cnt` 降回 `1`，`len` 仍为 `2`\n**竖边净变化 `0 + 0 = 0`，总周长 `12` √**", size=18.0, color="#047857", align="center", leading=1.42)
    C.add_callout(s, "s21-call", 64, 598, 1152, 56, "cmp 铁律：`if (a.x != b.x) return a.x < b.x; return a.tag > b.tag;` —— 入边 `+1` 永远插在出边 `-1` 前面！", tone="pink", size=19.0)
    M.save_slide(s, 21, "touching_trap")


def slide_22_deltas() -> None:
    s = M.make_slide(22, "07 · 主循环公式", "周长并循环为什么扫 `i = 1..ec`（含最后一条边）？")
    C.add_code_box(
        s, "s22-code", 64, 154, 780,
        [
            "ll ans = 0;",
            "int lastLen = 0;",
            "for (int i = 1; i <= ec; i++)",
            "{",
            "    int l = lower_bound(raw + 1, raw + m + 1, e[i].y1) - raw;",
            "    int r = lower_bound(raw + 1, raw + m + 1, e[i].y2) - raw - 1;",
            "    if (l <= r)",
            "        update(1, 1, m - 1, l, r, e[i].tag);",
            "    ans += abs(len[1] - lastLen);",
            "    lastLen = len[1];",
            "    if (i < ec)",
            "        ans += 2LL * seg[1] * (e[i + 1].x - e[i].x);",
            "}",
        ],
        title="perim_loop.cpp", hl_lines=[3, 9, 10, 11, 12], size_px=16.0, line_h_px=26.0,
    )
    with s.group("s22-r", bounds=Rect(862, 154, 354, 422)) as g:
        C.add_card_in(g, 862, 154, 354, 200, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 886, 174, 308, "为何必须 `i <= ec`？", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 886, 214, 308, "周长最后一条边本身是**最右竖边**，必须处理 `|0 - lastLen|` 把它算进去！\n（漏掉最后一条边会导致右边界整条消失）", size=17.0, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 862, 374, 354, 202, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 886, 394, 308, "为何还要 `if (i < ec)`？", size=19.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 886, 434, 308, "计算横边需要读下一条边 `e[i + 1]`，最后一条边之后无间隙，跳过防越界！", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s22-call", 64, 598, 1152, 56, "顺手核对：第 12 行 `2LL * seg[1] * dx` 强转 `ll`，防止极端大坐标相乘爆 32 位 `int`！", tone="amber", size=18.5)
    M.save_slide(s, 22, "deltas")


def slide_23_p1856_stmt() -> None:
    s = M.make_slide(23, "08 · 母题二 P1856", "洛谷 P1856《矩形周长 Picture》样例与边界验算")
    with s.group("s23-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题意与数据规模", tone="violet", accent_top="#8B5CF6")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "给定 `n` 个平行于坐标轴的矩形（含**负坐标**）",
            "求所有矩形并集的外轮廓**总周长**",
            "数据规模：`n < 5000`，坐标 `[-10000, 10000]`",
            "内部空洞的周长同样要计入外轮廓（`seg` 自动算！）",
        ], size=19.0, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "官方 7 矩形样例输出：`228`\n双贴边矩形 `[0,0,2,2]` + `[2,0,4,2]` → **`12`** √", size=18.0, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s23-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "巧", "为什么内部空洞也能算对？", tone="mint", accent_top="#10B981")
        # Draw a donut shape showing 2 vertical segments inside
        g.rect(760, 240, 352, 170, rx=4, fill="#ECFDF5", stroke="#10B981", stroke_width=2.6)
        g.rect(864, 290, 144, 70, rx=2, fill="#FFFFFF", stroke="#E86CA0", stroke_width=2.6)
        g.line(936, 224, 936, 426, stroke="#2563EB", stroke_width=2.4, dash="5,4")
        M.pill_tag(g, 1006, 265, 112, 26, "段 1 上下", tone="sky", size=15.0)
        M.pill_tag(g, 1006, 385, 112, 26, "段 2 上下", tone="pink", size=15.0)
        C.add_rich_text_in(g, 680, 446, 512, "直尺切过空洞时，中间断成 `seg = 2` 段：\n`2 × 2 × dx` 恰好同时加上**外框上下边 + 空洞上下边**！", size=18.0, bold=True, color="#047857", align="center", leading=1.4)
    C.add_callout(s, "s23-call", 64, 598, 1152, 56, "离散化完全不在乎坐标正负——负坐标直接扔进 `raw[]` 排序去重即可，无需偏移量！", tone="mint", size=19.0)
    M.save_slide(s, 23, "p1856_stmt")


def slide_24_pushup_cmp() -> None:
    s = M.make_slide(24, "08 · 母题二 P1856", "面积并 vs 周长并：pushup() 逐行对照")
    with s.group("s24-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 172, 210, 32, "面积并 pushup", tone="sky", size=16.0)
        C.add_code_box_in(
            g, 84, 220, 520,
            [
                "if (cnt[u] > 0)",
                "    len[u] = raw[r + 1] - raw[l];",
                "else if (l == r)",
                "    len[u] = 0;",
                "else",
                "    len[u] = len[u<<1] + len[u<<1|1];",
            ],
            title="area.cpp", size_px=17.5, line_h_px=28.0,
        )
        C.add_rich_text_in(g, 88, 466, 512, "只维护 `len[u]` 一个汇总量，代码仅 6 行。", size=18.0, color=C.TEXT_SUB, align="center", leading=1.0)
    with s.group("s24-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 680, 172, 210, 32, "周长并 pushup", tone="violet", size=16.0)
        C.add_code_box_in(
            g, 676, 220, 520,
            [
                "if (cnt[u] > 0)",
                "{",
                "    len[u] = raw[r + 1] - raw[l];",
                "    seg[u] = 1;",
                "    lc[u] = rc[u] = true;",
                "}",
                "else if (l == r)",
                "{",
                "    len[u] = seg[u] = 0;",
                "    lc[u] = rc[u] = false;",
                "}",
            ],
            title="perim.cpp", hl_lines=[4, 5, 9, 10], size_px=15.5, line_h_px=19.5, head_h=30, pad_y=6,
        )
        C.add_rich_text_in(g, 680, 520, 512, "多记 `seg / lc / rc` 三件套，逻辑框架完全相同！", size=18.0, color="#6D28D9", bold=True, align="center", leading=1.0)
    C.add_callout(s, "s24-call", 64, 598, 1152, 56, "迁移提示：把 `cnt > 0` 换成任意「区间状态」，这就是所有线段树合并题的统一骨架！", tone="violet", size=19.0)
    M.save_slide(s, 24, "pushup_cmp")


def _p1856_code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "violet") -> None:
    s = M.make_slide(page, f"08 · 母题二代码 ({part})", title)
    wide = page in (27, 30)
    cw = 796 if wide else 686
    rx = cw + 84
    rw = 1216 - rx
    sz = 16.0 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P1856_CODE[start - 1:end],
        title=f"P1856_perim.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=22.5, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, c1b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p1856_code{part[0]}")


def slide_31_area_vs_perim() -> None:
    s = M.make_slide(31, "08 · 双题复盘", "面积并 vs 周长并：五项核心差异一览")
    with s.group("s31-tbl", bounds=Rect(64, 152, 1152, 326)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 326,
            headers=["对比项", "P5490 矩形面积并", "P1856 矩形周长并"],
            rows=[
                ["同 x 排序优先级", "影响极小（建议仍写 +1 优先）", "必须 +1 在 -1 前（否则贴边错）"],
                ["线段树维护量", "cnt[], len[]", "cnt[], len[], seg[], lc[], rc[]"],
                ["扫线循环上界", "i < ec（最后边右无面积）", "i <= ec（需计最后竖边）"],
                ["每次累加公式", "len[1] × dx", "|len[1]-lastLen| + 2·seg[1]·dx"],
                ["坐标类型要求", "10^{9} 必须全开 ll", "坐标小，但 ans/乘法建议 ll"],
            ],
            col_widths=[2.3, 3.65, 4.05],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "start", "start"],
            row_tones=["pink", "violet", "sky", "mint", "amber"],
        )
    with s.group("s31-tip", bounds=Rect(64, 498, 1152, 82)) as g:
        C.add_card_in(g, 64, 498, 1152, 82, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 498, 1100, "掌握这两题后，像「窗户里的星星（最大值扫描线）」、「矩形覆盖 ≥2 次面积」都能在 5 分钟内平移套用！", size=18.5, color=C.TEXT, valign="middle", box_h=82, leading=1.25)
    C.add_callout(s, "s31-call", 64, 598, 1152, 56, "考场习惯：只要写扫描线矩形题，无脑先敲 `if (a.x != b.x) return a.x < b.x; return a.tag > b.tag;`。", tone="sky", size=19.0)
    M.save_slide(s, 31, "area_vs_perim")


def slide_32_bridge_points() -> None:
    s = M.make_slide(32, "09 · 引出二维数点", "另一半江山：当对象变成「散点 + 矩形询问」")
    with s.group("s32-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 172, 224, 32, "上半场：矩形合并", tone="violet", size=16.0)
        C.add_bullets_in(g, 88, 228, 512, [
            "对象：`n` 个矩形",
            "事件：左右竖边 `+1 / -1`",
            "数据结构：**无 pushdown 线段树**",
            "代表题：P5490 面积并、P1856 周长并",
        ], size=19.0, bullet_color="#8B5CF6", space_after=16)
        C.add_card_in(g, 88, 452, 512, 92, tone="violet", radius=12)
        C.add_rich_text_in(g, 108, 452, 472, "适用信号：问覆盖面积、外轮廓周长、区间重叠次数", size=17.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=92, leading=1.3)
    with s.group("s32-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 172, 224, 32, "下半场：离线二维数点", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 228, 512, [
            "对象：`n` 个点 + `q` 个矩形询问",
            "事件：加点事件 + **四象限前缀查询**",
            "数据结构：仅需超短 **树状数组 (BIT)**！",
            "代表题：洛谷 P2163《园丁的烦恼》",
        ], size=19.0, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 680, 452, 512, 92, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, 452, 472, "适用信号：静态二维点集 + 离线矩形内计数/求和", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=92, leading=1.3)
    C.add_callout(s, "s32-call", 64, 598, 1152, 56, "竞赛真相：二维数点是 CF / 省选出现频率**最高**的扫描线形态，几乎一半的数据结构题最终都归约到这里！", tone="mint", size=18.5)
    M.save_slide(s, 32, "bridge_points")


def build_part2() -> None:
    slide_17_perim_intuition()
    slide_18_why_len_fails()
    slide_19_four_fields()
    slide_20_seg_merge()
    slide_21_touching_trap()
    slide_22_deltas()
    slide_23_p1856_stmt()
    slide_24_pushup_cmp()
    _p1856_code_slide(
        25, "1/6", "P1856 源码：结构体与四字段数组", 4, 17, [7, 10, 11, 15, 16],
        "数组与排序", ["`Maxn = 10000` 容 `2×5000` 边", "`seg[]` 存段数，`lc/rc` 存端点", "第 16 行：**`a.tag > b.tag`**"],
        "为何这行排序生死攸关？", "一旦两个矩形在 `x = k` 贴边，必须先 `+1` 再 `-1`，保证中间连接不断裂。",
        "对比 P5490：多开了 `seg / lc / rc` 三个小数组，仅几十 KB。", "violet",
    )
    _p1856_code_slide(
        26, "2/6", "P1856 源码：pushup 满覆盖与叶子归零", 18, 30, [22, 23, 24, 28, 29],
        "前两个分支", ["`cnt[u] > 0`：`seg = 1`, `lc = rc = true`", "`l == r`：全部置 `0 / false`", "叶子处绝不访问子下标"],
        "满覆盖直觉", "整段被矩形盖住后，不管里面曾断成几段，此刻视觉上都是**唯一连续的 1 大段**。",
        "不要漏写 `lc[u] = rc[u] = true;`！漏一个就会导致父节点算错合并。", "sky",
    )
    _p1856_code_slide(
        27, "3/6", "P1856 源码：pushup 左右合并核心", 31, 39, [33, 34, 35, 36, 37],
        "区间合并 4 行", ["`len` 直接相加", "`seg` 相加，接壤减 `1`", "`lc` 继承左，`rc` 继承右"],
        "常见手误", "写错成 `lc[ls] && rc[rs]`！记住要看**接缝处**——左儿子的右端 `rc[ls]` 和右儿子的左端 `lc[rs]`！",
        "写完默念「左的右、右的左」，永不写反！", "mint",
    )
    _p1856_code_slide(
        28, "4/6", "P1856 源码：update 与主函数读入", 40, 54, [44, 45, 50, 52, 53],
        "update() 完全同源", ["直接复用 P5490 逻辑", "改完 `cnt[u]` 调 `pushup`", "无需任何 `pushdown`"],
        "空间核对", "`n < 5000` → `ec ≤ 10000`，`Maxn << 2 = 40000`，总内存不到 1 MB。",
        "若 `n` 更大（如 `10^{5}`），只需改大 `Maxn` 并把 `len/raw` 改为 `ll`。", "violet",
    )
    _p1856_code_slide(
        29, "5/6", "P1856 源码：排序与离散化预处理", 55, 69, [65, 66, 67, 68],
        "预处理步骤", ["每条矩形生成 `+1 / -1` 事件", "只对 `y` 坐标排序去重", "对所有竖边执行 `sort(..., cmp)`"],
        "为什么不用离散化 x？", "因为 `x` 坐标只用来按顺序做减法 `e[i+1].x - e[i].x`，根本不进线段树下标！",
        "记住扫描线黄金分工：`x` 负责排序推进，`y` 负责离散化建树。", "sky",
    )
    _p1856_code_slide(
        30, "6/6", "P1856 源码：周长累加与实测验收", 75, 88, [75, 80, 81, 82, 84],
        "核心循环 14 行", ["循环 `i <= ec` 包含最右竖边", "竖边：`abs(len[1] - lastLen)`", "横边：`2LL * seg[1] * dx`"],
        "实测验收结果", "7 矩形官方样例 → **`228`** √\n贴边矩形 → **`12`** √\n`g++-15 -Wall -Werror` 零警告！",
        "全 88 行零 bug 模板，下章开启高频利器「离线二维数点」！", "mint",
    )
    slide_31_area_vs_perim()
    slide_32_bridge_points()
