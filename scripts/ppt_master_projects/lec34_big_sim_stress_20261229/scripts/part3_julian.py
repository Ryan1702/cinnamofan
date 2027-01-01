"""Part 3 (Slides 28-39): Calendar Period Jumping & Luogu P7075 Julian Day."""

from __future__ import annotations

import cinnamo_svg as C
import common as M


def build_s28_jul_problem() -> None:
    s = M.base_content(28, "03 · 历法大模拟", "洛谷 P7075《儒略日》题意与规模")
    with s.group("jp-l", bounds=C.Rect(64, 150, 620, 416)) as g:
        C.add_card_in(g, 64, 150, 620, 416, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 172, 576, "P", "CSP-S 2020 T1 · 题目要求", tone="sky", r=18, title_size=22.0)
        C.add_bullets_in(g, 88, 226, 572, [
            "**起点定义**：公元前 4713 年 1 月 1 日定义为儒略日 `r = 0`。",
            "**输入规模**：最多 `Q = 10^{5}` 次询问，每次给出整数 `0 <= r <= 10^{9}`。",
            "**输出格式**：公元前输出 `D M Y BC`；公元后输出 `D M Y`。",
            "**核心障碍**：跨越儒略历（4 年一闰）与格里高利历（400 年 97 闰），且 **1582 年 10 月凭空少了 10 天**！",
        ], size=18.0, bullet_color=C.PRIMARY, line_h=27.0, space_after=12.0)

    with s.group("jp-r", bounds=C.Rect(708, 150, 508, 416)) as g:
        C.add_card_in(g, 708, 150, 508, 416, tone="amber", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_badge_title_row_in(g, 730, 172, 464, "!", "为什么绝不能「一天一天加」", tone="amber", r=18, title_size=21.0)
        g.rect(730, 232, 464, 114, rx=12, fill=C.WHITE, stroke=C.TONES["pink"]["border"], stroke_width=1.4)
        C.add_rich_text_in(g, 748, 248, 428, "暴力逐日模拟", size=17.5, bold=True, color=C.TONES["pink"]["text"])
        C.add_rich_text_in(g, 748, 282, 428, "`Q × r = 10^{5} × 10^{9} = 10^{14}` 次\n直接 **TLE 爆死**（约需 10 天！）", size=18.0, color=C.TEXT, leading=1.35)
        g.rect(730, 366, 464, 114, rx=12, fill=C.WHITE, stroke=C.TONES["mint"]["border"], stroke_width=1.4)
        C.add_rich_text_in(g, 748, 382, 428, "大周期分块 + 预打表", size=17.5, bold=True, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 748, 416, 428, "预处理仅 `1461 + 146097` 步\n每次询问 **`O(1)`** 除法取模秒杀！", size=18.0, color=C.TEXT, leading=1.35)
        C.add_rich_text_in(g, 730, 502, 464, "考点：历史历法精度 + 周期对齐 + `long long`", size=16.5, bold=True, color=C.TONES["amber"]["text"], align="center")

    C.add_callout(s, "jp-tip", 64, 588, 1152, 60, "当年 CSP-S 考场无数选手折在 T1：**不是算法难，而是漏了公元 0 年或 1582 年的零头！**", tone="pink", size=18.5)
    M.save_slide(s, 28, "jul_problem")


def build_s29_jul_timeline() -> None:
    s = M.base_content(29, "03 · 周期分块图", "儒略历到格里高利历：时间轴全景图")
    with s.group("jtl-bg", bounds=C.Rect(64, 144, 1152, 428)) as g:
        C.add_card_in(g, 64, 144, 1152, 428, tone="white", radius=16)
        C.add_rich_text_in(g, 88, 162, 1104, "整条时间轴被精确切分成**两大历法区**与**一道断层**（横轴按教学可读比例绘制）", size=17.5, color=C.TEXT_SUB)

        # Horizontal main timeline axis
        ay = 350.0
        C.add_arrow_in(g, 92, ay, 1188, ay, color=C.TEXT_MUTED, width=2.4)

        # Block 1: 4713 BC .. 1 BC (sky)
        g.rect(108, 250, 290, 82, rx=12, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["strong"], stroke_width=2.0)
        C.add_rich_text_in(g, 118, 260, 270, "公元前（儒略历）", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center")
        C.add_rich_text_in(g, 118, 292, 270, "4713 BC → 1 BC（4713 年）", size=16.0, color=C.TEXT, align="center")

        # Block 2: 1 AD .. 1582-10-04 (mint)
        g.rect(410, 250, 286, 82, rx=12, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["strong"], stroke_width=2.0)
        C.add_rich_text_in(g, 420, 260, 266, "公元后（儒略历）", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center")
        C.add_rich_text_in(g, 420, 292, 266, "1 AD → 1582-10-04", size=16.0, color=C.TEXT, align="center")

        # Gap: Missing 10 days (pink hatched alert box)
        g.rect(708, 232, 92, 114, rx=10, fill=C.TONES["pink"]["fill"], stroke=C.TONES["pink"]["strong"], stroke_width=2.0, dash="5,3")
        C.add_rich_text_in(g, 712, 248, 84, "消失的\n10 天", size=16.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.25)
        C.add_rich_text_in(g, 710, 304, 88, "10/5..14", size=16.0, color=C.TONES["pink"]["text"], align="center", latin_font=C.F_CODE)

        # Block 3: 1582-10-15 .. ∞ (amber)
        g.rect(812, 250, 356, 82, rx=12, fill=C.TONES["amber"]["fill"], stroke=C.TONES["amber"]["strong"], stroke_width=2.0)
        C.add_rich_text_in(g, 822, 260, 336, "格里高利历（现行公历）", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center")
        C.add_rich_text_in(g, 822, 292, 336, "1582-10-15 → 2000 → ...", size=16.0, color=C.TEXT, align="center")

        # Key tick nodes on axis (cx, top_date, r_val, tone)
        ticks = [
            (160, "4713-01-01 BC", "r = 0", "sky"),
            (414, "1-01-01 AD", "1721424", "mint"),
            (690, "1582-10-04", "2299160", "pink"),
            (826, "1582-10-15", "2299161", "amber"),
            (1096, "2000-01-01", "2451545", "violet"),
        ]
        for tx, d_lb, r_lb, tone in ticks:
            tn = C.TONES[tone]
            g.line(tx, ay - 16, tx, ay + 18, stroke=tn["strong"], stroke_width=2.2)
            g.circle(tx, ay, 8, fill=tn["fill"], stroke=tn["strong"], stroke_width=2.2)
            g.text(tx, ay + 24, 152, spans=C.parse_spans(d_lb, size=16.0, color=C.TEXT, bold=True, latin_font=C.F_CODE), size=16.0, leading=1.0, valign="middle", box_h=24, align="center")
            M.pill_in(g, tx, ay + 64, r_lb, w=104, h=26, tone=tone, size=16.0)

        # Period bracket cards at bottom
        g.rect(108, 466, 588, 78, rx=12, fill=C.SKY_TINT, stroke=C.PRIMARY, stroke_width=1.4)
        C.add_rich_text_in(g, 128, 476, 548, "儒略历周期：**4 年 = 4 × 365 + 1 = `1461` 天**", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center")
        C.add_rich_text_in(g, 128, 508, 548, "规则：每 4 年必闰（天文年 `y % 4 == 0`），1700/1800 前均适用", size=16.0, color=C.TEXT_SUB, align="center")

        g.rect(812, 466, 356, 78, rx=12, fill=C.TONES["amber"]["fill"], stroke=C.TONES["amber"]["strong"], stroke_width=1.4)
        C.add_rich_text_in(g, 822, 476, 336, "格里高利：**400 年 = `146097` 天**", size=17.5, bold=True, color=C.TONES["amber"]["text"], align="center")
        C.add_rich_text_in(g, 822, 508, 336, "整百年不闰，四百年闰（+97 闰日）", size=16.0, color=C.TEXT_SUB, align="center")

    C.add_callout(s, "jtl-tip", 64, 590, 1152, 58, "牢记这个分界：`r <= 2299160` 走儒略历 4 年表；`r >= 2299161` 走格里高利历 400 年表！", tone="sky", size=18.5)
    M.save_slide(s, 29, "jul_timeline")


def build_s30_jul_zoom() -> None:
    s = M.base_content(30, "03 · 两大坑点", "无公元 0 年与消失的 10 天放大图")
    # Left zoom card: Year 0 missing
    with s.group("jz-l", bounds=C.Rect(64, 150, 560, 418)) as g:
        C.add_card_in(g, 64, 150, 560, 418, tone="white", radius=16, accent_top=C.TONES["sky"]["strong"])
        C.add_badge_title_row_in(g, 86, 170, 516, "1", "坑点一：历史没有公元 0 年！", tone="sky", r=17, title_size=21.5)
        # Visual transition: 31 12 1 BC --(+1)--> 1 1 1 AD
        C.add_flow_node_in(g, 92, 240, 212, 82, "31 12 1 BC", subtitle="r = 1721423 · y = 0", tone="sky", title_size=20.0, sub_size=16.0)
        C.add_arrow_in(g, 310, 281, 376, 281, color=C.TONES["pink"]["strong"], width=2.8)
        M.pill_in(g, 343, 256, "+1 天", w=68, h=24, tone="pink", size=16.0)
        C.add_flow_node_in(g, 382, 240, 212, 82, "1 1 1 AD", subtitle="r = 1721424 · y = 1", tone="mint", title_size=20.0, sub_size=16.0)

        C.add_bullets_in(g, 88, 356, 512, [
            "**天文年映射**：设 `1 BC → y = 0`，`2 BC → y = -1`，`4713 BC → y = -4712`。",
            "**闰年惊人吻合**：`(-4712) % 4 == 0`，所以 `4713 BC` 恰好是 4 年周期第 0 年（闰年）！",
            "**输出还原**：当 `y <= 0` 时，历史年份为 **`1 - y`** 并附加 `BC`。",
        ], size=17.0, bullet_color=C.PRIMARY, line_h=25.0, space_after=10.0)

    # Right zoom card: Missing 10 days
    with s.group("jz-r", bounds=C.Rect(656, 150, 560, 418)) as g:
        C.add_card_in(g, 656, 150, 560, 418, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_badge_title_row_in(g, 678, 170, 516, "2", "坑点二：1582 年 10 月跳过 10 天！", tone="pink", r=17, title_size=21.5)
        C.add_flow_node_in(g, 684, 240, 212, 82, "4 10 1582", subtitle="r = 2299160 · 儒略末", tone="mint", title_size=20.0, sub_size=16.0)
        C.add_arrow_in(g, 902, 281, 968, 281, color=C.TONES["pink"]["strong"], width=2.8)
        M.pill_in(g, 935, 256, "+1 天", w=68, h=24, tone="pink", size=16.0)
        C.add_flow_node_in(g, 974, 240, 212, 82, "15 10 1582", subtitle="r = 2299161 · 公历首", tone="amber", title_size=20.0, sub_size=16.0)

        # Mini crossed-out calendar strip for Oct 5..14
        days_skip = ["5", "6", "7", "8", "9", "10", "11", "12", "13", "14"]
        C.add_array_strip_in(g, 684, 366, days_skip, cell_w=46, cell_h=38, gap=4.5, tones=["pink"] * 10, val_size=16.0)
        C.add_rich_text_in(g, 680, 414, 512, "1582 年 10 月这 10 天在历史上**不存在**（格里高利历改）", size=16.0, color=C.TONES["pink"]["text"], align="center", leading=1.0, box_h=24, valign="middle")
        C.add_bullets_in(g, 680, 452, 512, [
            "因此 `2299160` 的下一天直接跳到 **`15 10 1582`**，而 `r` **只加 1**！",
            "1582 年 10 月之后永远启用 `400/100/4` 闰年规则。",
        ], size=17.0, bullet_color=C.TONES["pink"]["strong"], line_h=25.0, space_after=9.0, code_color=C.TONES["pink"]["text"])

    C.add_callout(s, "jz-tip", 64, 588, 1152, 60, "绝妙巧合：只要采用天文年 `y = 1 - Y`（`1 BC` 为 `0`），**`4713 BC` 正好落在 4 年周期起点！**", tone="mint", size=18.5)
    M.save_slide(s, 30, "jul_zoom")


def build_s31_jul_align() -> None:
    s = M.base_content(31, "03 · 核心技巧", "虚拟 1200 年对齐：消灭零头特判")
    with s.group("ja-top", bounds=C.Rect(64, 148, 1152, 224)) as g:
        C.add_card_in(g, 64, 148, 1152, 224, tone="white", radius=16)
        C.add_rich_text_in(g, 88, 166, 1104, "**为什么硬从 `1582-10-15` 开始跳 400 年容易写爆？** 因为要先凑满 1582 年剩的 78 天，再凑 1583-1599 年 17 年零头……", size=18.0, color=C.TEXT)

        # Visual backward shift arrow diagram
        C.add_flow_node_in(g, 96, 236, 250, 96, "虚拟起点 1200-01-01", subtitle="2159351 (400 年整周期!)", tone="violet", title_size=18.5, sub_size=16.0)
        C.add_flow_node_in(g, 434, 236, 226, 96, "真实起点 1582-10-15", subtitle="2299161 (off = 139810)", tone="amber", title_size=18.5, sub_size=16.0)
        C.add_flow_node_in(g, 748, 236, 200, 96, "1600-01-01", subtitle="2305448 (+1 整周期)", tone="sky", title_size=18.5, sub_size=16.0)
        C.add_flow_node_in(g, 1020, 236, 166, 96, "2000-01-01", subtitle="2451545 (+2)", tone="mint", title_size=18.5, sub_size=16.0)

        C.add_arrow_in(g, 352, 284, 428, 284, color=C.TONES["violet"]["strong"], width=2.4)
        C.add_arrow_in(g, 666, 284, 742, 284, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 954, 284, 1014, 284, color=C.TONES["mint"]["strong"], width=2.4)
        M.pill_in(g, 390, 216, "往回对齐 139810 天", w=178, h=24, tone="violet", size=16.0)

    # Bottom 2 cards: Formula + Why it's guaranteed exact
    with s.group("ja-bot", bounds=C.Rect(64, 394, 1152, 178)) as g:
        C.add_card_in(g, 64, 394, 560, 178, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 88, 412, 512, "常数 `2159351` 怎么算出来？", size=19.0, bold=True, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 88, 448, 512,
            "• `1582-10-15` (`2299161`) + `78` 天 = `1583-01-01`\n"
            "• `1583..1599` (17 年, 4 闰) = `6209` 天 → `1600 = 2305448`\n"
            "• 减去一个 400 年整周期 `146097` → **`2159351`**！",
            size=16.5, color=C.TEXT, leading=1.45,
        )
        C.add_card_in(g, 656, 394, 560, 178, tone="mint", radius=14, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 680, 412, 512, "换来仅仅 4 行格里高利求解代码！", size=19.0, bold=True, color=C.TONES["mint"]["text"])
        C.add_rich_text_in(g, 680, 448, 512,
            "`ll off = r - 2159351;`\n"
            "`ll y = 1200 + (off / 146097) * 400;`\n"
            "`int rem = (int)(off % 146097);`\n"
            "`y += gY[rem];`  （零特判、零越界！）",
            size=16.5, color=C.TONES["mint"]["text"], leading=1.45, latin_font=C.F_CODE,
        )

    C.add_callout(s, "ja-tip", 64, 592, 1152, 58, "验证：`2159351 + 2 × 146097 = 2451545`，恰好对应天文标准锚点 **`2000-01-01`**！", tone="amber", size=18.5)
    M.save_slide(s, 31, "jul_align")


def build_s32_jul_anchors() -> None:
    s = M.base_content(32, "03 · 边界自检表", "五大关键日期边界自检表")
    with s.group("janc-card", bounds=C.Rect(64, 148, 1152, 416)) as g:
        C.add_card_in(g, 64, 148, 1152, 416, tone="white", radius=16)
        C.add_table_in(
            g, 84, 166, 1112, 380,
            ["历史日期（公历/儒略）", "儒略日 r", "所处历法与分支", "实测程序输出", "核验意义"],
            [
                ["`-4713-01-01` (4713 BC)", "`0`", "儒略历 (BC)", "`1 1 4713 BC`", "起点零值"],
                ["`1-01-01` (1 AD)", "`1721424`", "儒略历 (AD)", "`1 1 1`", "跨过无公元 0 年"],
                ["`1582-10-04`", "`2299160`", "儒略历末日", "`4 10 1582`", "断层前一日"],
                ["`1582-10-15`", "`2299161`", "格里高利首日", "`15 10 1582`", "跳过消失 10 天"],
                ["`2000-01-01`", "`2451545`", "格里高利整周期", "`1 1 2000`", "四百年闰锚点"],
            ],
            [270, 150, 210, 222, 260], header_size=18.5, cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "mint", "slate", "pink", "amber"], head_h=52,
        )
    C.add_callout(s, "janc-tip", 64, 586, 1152, 62, "考场自检法：写完历法题后**第一时间把这 5 个整数塞进 stdin 跑一遍**，全中基本稳 AC！", tone="mint", size=18.5)
    M.save_slide(s, 32, "jul_anchors")


def build_s33_jul_tables() -> None:
    s = M.base_content(33, "03 · 预处理打表", "1461 / 146097 双表 O(1) 查询设计")
    with s.group("jt-l", bounds=C.Rect(64, 150, 560, 416)) as g:
        C.add_card_in(g, 64, 150, 560, 416, tone="sky", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 172, 516, "J", "儒略历 4 年表：`jY / jM / jD`", tone="sky", r=17, title_size=21.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "**表长**：`4 × 365 + 1 = 1461` 天（仅占 ~17 KB 内存）。",
            "**起点**：相对年份 `y = 0`（闰年，2 月 29 天），随后 `1, 2, 3` 为平年。",
            "**查询公式**：`y = -4712 + (r / 1461) * 4 + jY[r % 1461]`。",
            "**覆盖范围**：`0 <= r <= 2299160` 全区间 `O(1)` 命中！",
        ], size=17.5, bullet_color=C.PRIMARY, line_h=26.5, space_after=11.0)

    with s.group("jt-r", bounds=C.Rect(656, 150, 560, 416)) as g:
        C.add_card_in(g, 656, 150, 560, 416, tone="amber", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_badge_title_row_in(g, 678, 172, 516, "G", "格里高利 400 年表：`gY / gM / gD`", tone="amber", r=17, title_size=21.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "**表长**：`400 × 365 + 97 = 146097` 天（仅占 ~1.7 MB 内存）。",
            "**起点**：相对年份 `y = 0`（对应 `1200/1600/2000`），满足 `y % 400 == 0` 必闰！",
            "**查询公式**：`y = 1200 + (off / 146097) * 400 + gY[off % 146097]`。",
            "**覆盖范围**：`r >= 2299161` 直至 `r = 10^{9}` 甚至 `10^{15}` 全秒杀！",
        ], size=17.5, bullet_color=C.TONES["amber"]["strong"], line_h=26.5, space_after=11.0, code_color=C.TONES["amber"]["text"])

    C.add_callout(s, "jt-tip", 64, 588, 1152, 60, "为什么不直接用二分+公式？因为 **146097 天打表只要 1 毫秒**，而且**绝不可能写错 100 年/400 年进位边界**！", tone="sky", size=18.0)
    M.save_slide(s, 33, "jul_tables")


def build_s34_jul_code_1() -> None:
    M.code_walk_slide(
        34, "jul_code_1", "03 · 儒略日求解", "源码 (1/5)：闰年判定与月天数",
        M.JULIAN_CODE[0:16], 1, "julian_p7075.cpp", [4, 9, 16],
        "1", "sky", "纯函数分离历法规则",
        [
            "`md[13]` 下标 `1..12` 直接对应 1-12 月，避免 `-1` 偏移错误。",
            "`isGregLeap(y)` 精准实现「四百年闰、整百年不闰、四年一闰」。",
        ],
        "!", "amber", "注意布尔参数 greg",
        [
            "同一函数通过 `greg` 参数服务儒略/格里高利两套表。",
            "儒略表里 `y = 0`（`y % 4 == 0`）也是闰年，与 `1200` / `4713 BC` 同步！",
        ],
        "内存估算：`146105 × 3 × 4 B` 约 `1.75 MB`，远远小于竞赛 256 MB 限制。",
        "sky", code_w=800.0, size_px=16.5, line_h_px=24.0,
    )


def build_s35_jul_code_2() -> None:
    M.code_walk_slide(
        35, "jul_code_2", "03 · 儒略日求解", "源码 (2/5)：儒略历 4 年打表",
        M.JULIAN_CODE[16:32], 17, "julian_p7075.cpp", [22, 24, 25, 26, 28],
        "1", "mint", "朴素逐日递增打表",
        [
            "只需模拟 **1461 天**（4 年），代码直观到绝不可能出错。",
            "先记录 `jY[i], jM[i], jD[i]`，再推进 `d++`。",
            "满月天数时 `d = 1` 并 `m++`，满 12 月进位年。",
        ],
        "!", "amber", "第 0 天与第 1460 天",
        [
            "`i = 0` 记录 `(y=0, m=1, d=1)`（闰年元旦）。",
            "`i = 1460` 记录 `(y=3, m=12, d=31)`（第 4 年末日）。",
            "表体积仅 1461 项，启动瞬间即可打表完成。",
        ],
        "不要为了省 5 行去推 `if (rem < 366)` 公式——让计算机循环 1461 次稳赢人类心算！",
        "mint", code_w=600.0, size_px=17.0, line_h_px=24.0,
    )


def build_s36_jul_code_3() -> None:
    M.code_walk_slide(
        36, "jul_code_3", "03 · 儒略日求解", "源码 (3/5)：格里高利 400 年打表",
        M.JULIAN_CODE[32:48], 33, "julian_p7075.cpp", [41, 44, 45, 47],
        "1", "amber", "400 年整周期包含 97 闰",
        [
            "`y = 0, 4, ..., 96`（25 闰）+ `100, 200, 300`（平）。",
            "恰好 `400 × 365 + 100 - 3 = 146097` 天！",
            "重置 `y = 0, m = 1, d = 1` 复用相同进位逻辑。",
        ],
        "!", "violet", "周期封闭性自检",
        [
            "`i = 146096` 结束时正好是 `(y=399, m=12, d=31)`。",
            "再加 1 天就会进位到 `(y=400, m=1, d=1)`。",
            "与下一周期 `i = 0` 完美无缝衔接，零偏差。",
        ],
        "工程彩蛋：也可把两段循环抽成同一个带参数函数，课堂展示分开写更易对照。",
        "amber", code_w=600.0, size_px=17.0, line_h_px=24.0,
    )


def build_s37_jul_code_4() -> None:
    s = M.base_content(37, "03 · 儒略日求解", "源码 (4/5)：儒略分支求解")
    C.add_code_box(
        s, "jul-c4", 64, 144, 1152, M.JULIAN_CODE[48:64],
        title="julian_p7075.cpp (L49-L64)", hl_lines=[60, 62, 64],
        size_px=16.5, line_h_px=19.8, head_h=28.0, pad_y=6.0, start_ln=49,
    )
    with s.group("jul-c4-cards", bounds=C.Rect(64, 514, 1152, 134)) as g:
        C.add_card_in(g, 64, 514, 564, 134, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 86, 528, 520, "分界点 `r <= 2299160`（1582-10-04 及以前）", size=18.0, bold=True, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 86, 562, 520, "按 `4` 年整周期跳到 `-4712 + (r / 1461) * 4`，再加表内偏移 `jY[rem]` 得到天文年 `y`。", size=16.5, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 652, 514, 564, 134, tone="pink", radius=14, accent_left=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 674, 528, 520, "两组边界实测核对（注意输出顺序：日 月 年）", size=18.0, bold=True, color=C.TONES["pink"]["text"])
        C.add_rich_text_in(g, 674, 562, 520, "• `r = 0` → `y = -4712 <= 0` → `1 - y = 4713` → **`1 1 4713 BC`**\n• `r = 1721424` → `1178 × 1461 + 366` → **`1 1 1`**", size=16.5, color=C.TEXT, leading=1.38)
    M.save_slide(s, 37, "jul_code_4")


def build_s38_jul_code_5() -> None:
    s = M.base_content(38, "03 · 儒略日求解", "源码 (5/5)：格里高利分支与主函数")
    C.add_code_box(
        s, "jul-c5-l1", 64, 146, 770, M.JULIAN_CODE[64:72],
        title="julian_p7075.cpp (L65-L72)", hl_lines=[68, 71],
        size_px=16.0, line_h_px=19.8, head_h=28.0, pad_y=6.0, start_ln=65,
    )
    C.add_code_box(
        s, "jul-c5-l2", 64, 356, 770, M.JULIAN_CODE[72:81],
        title="julian_p7075.cpp (L73-L81)", hl_lines=[75, 76],
        size_px=16.0, line_h_px=19.8, head_h=28.0, pad_y=6.0, start_ln=73,
    )
    # Card under left code box to balance right column!
    with s.group("jul-c5-note", bounds=C.Rect(64, 582, 770, 72)) as g:
        C.add_card_in(g, 64, 582, 770, 72, tone="mint", radius=14, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 88, 594, 722,
            "实测 `r = 2299161`：`off = 139810`，`y = 1200 + gY[139810] = 1582` → 输出 **`15 10 1582`**！",
            size=16.5, color=C.TEXT, valign="middle", box_h=48,
        )
    C.add_code_box(
        s, "jul-c5-r", 854, 146, 362, M.JULIAN_CODE[81:96],
        title="julian_p7075.cpp (L82-L96)", hl_lines=[85, 89],
        size_px=16.0, line_h_px=23.5, head_h=32.0, pad_y=10.0, start_ln=82,
    )
    M.save_slide(s, 38, "jul_code_5")


def build_s39_jul_verify() -> None:
    s = M.base_content(39, "03 · 实测验证", "P7075 锚点与 r = 10^{9} 实测校验")
    with s.group("jv-hdr", bounds=C.Rect(64, 144, 1152, 46)) as g:
        C.add_card_in(g, 64, 144, 1152, 46, tone="mint", radius=10, border_w=1.2)
        C.add_rich_text_in(g, 84, 144, 1112, "编译命令：`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror julian_p7075.cpp`   →   **0 警告 · 0 错误**", size=17.5, color=C.TONES["mint"]["text"], align="center", valign="middle", box_h=46, code_color=C.TONES["mint"]["text"])

    with s.group("jv-tbl", bounds=C.Rect(64, 208, 1152, 362)) as g:
        C.add_card_in(g, 64, 208, 1152, 362, tone="white", radius=16)
        C.add_table_in(
            g, 84, 224, 1112, 330,
            ["输入 r", "julian_p7075 实测输出", "独立脚本核验结果", "备注"],
            [
                ["`2305447`", "`31 12 1599`", "`31 12 1599` √", "1600 整周期前一天"],
                ["`2305448`", "`1 1 1600`", "`1 1 1600` √", "四百年闰元旦"],
                ["`2440588`", "`1 1 1970`", "`1 1 1970` √", "Unix 时间戳零点"],
                ["`2461404`", "`29 12 2026`", "`29 12 2026` √", "当日日期校验"],
                ["`1000000000`", "`27 11 2733194`", "`27 11 2733194` √", "极限 r = 10^{9}"],
            ],
            [220, 290, 290, 312], header_size=18.5, cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=[None, "sky", "mint", "amber", "violet"], head_h=46,
        )
    C.add_callout(s, "jv-tip", 64, 590, 1152, 58, "全部 11 组锚点（含 `r=0, 1721423, 1721424, 2299160, 2299161, 2451545`）**100% 一字不差**！", tone="sky", size=18.0)
    M.save_slide(s, 39, "jul_verify")


def build_part3() -> None:
    build_s28_jul_problem()
    build_s29_jul_timeline()
    build_s30_jul_zoom()
    build_s31_jul_align()
    build_s32_jul_anchors()
    build_s33_jul_tables()
    build_s34_jul_code_1()
    build_s35_jul_code_2()
    build_s36_jul_code_3()
    build_s37_jul_code_4()
    build_s38_jul_code_5()
    build_s39_jul_verify()
