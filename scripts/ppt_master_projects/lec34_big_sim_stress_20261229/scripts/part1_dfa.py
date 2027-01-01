"""Part 1 (Slides 1-16): Cover, Intro, Engineering 4-Step, and DFA Comment Filter."""

from __future__ import annotations

import math

import cinnamo_svg as C
import common as M


def _state_circle(g, cx: float, cy: float, r: float, line1: str, line2: str, tone: str) -> None:
    tn = C.TONES[tone]
    g.circle(cx, cy, r, fill=tn["fill"], stroke=tn["strong"], stroke_width=2.3)
    if line2:
        g.text(
            cx, cy - 22, 2 * r - 10,
            spans=C._split_cjk_spans(line1, size=16.0, color=tn["text"], bold=True, latin_font=C.F_CODE),
            size=16.0, leading=1.0, valign="middle", box_h=22, align="center",
        )
        g.text(
            cx, cy, 2 * r - 10,
            spans=C._split_cjk_spans(line2, size=16.0, color=tn["text"], bold=True, latin_font=C.F_CODE),
            size=16.0, leading=1.0, valign="middle", box_h=22, align="center",
        )
    else:
        g.text(
            cx, cy - r, 2 * r - 8,
            spans=C._split_cjk_spans(line1, size=16.0, color=tn["text"], bold=True, latin_font=C.F_CODE),
            size=16.0, leading=1.0, valign="middle", box_h=2 * r, align="center",
        )


def build_s01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 34 讲",
        title_lines=["大模拟工程化、", "有限状态机与对拍实战"],
        subtitle_en="Big Simulation, DFA & Stress Testing",
        intro="告别 400 行 if-else 崩盘：用状态转移表、递归下降、历法周期跳跃与自动化对拍，稳拿考场大模拟满分。",
        tags=[("七态 DFA", "sky"), ("递归下降", "mint"), ("对拍四件套", "pink")],
        title_size=46.0,
    )
    # Preview Card interior: 3 mini visual bands inside (736, 128, 480, 474)
    pv.text(
        766, 154, 420,
        spans=C.parse_spans("本讲四大工程兵器总览", size=19.0, color=C.PRIMARY_DARK, bold=True),
        size=19.0, leading=1.0, valign="middle", box_h=30, align="start",
    )
    # Mini Band 1: DFA mini chain
    pv.rect(766, 198, 420, 108, rx=14, fill=C.SKY_TINT, stroke=C.TONES["sky"]["border"], stroke_width=1.2)
    pv.text(784, 210, 384, spans=C.parse_spans("1 · 七态 DFA 注释过滤", size=16.0, color=C.PRIMARY_DARK, bold=True), size=16.0, leading=1.0, valign="middle", box_h=22, align="start")
    M.rim_line(pv, 822, 268, 22, 916, 268, 22, color=C.PRIMARY, width=2.0)
    M.rim_line(pv, 916, 268, 22, 1012, 268, 22, color=C.TONES["mint"]["strong"], width=2.0)
    M.rim_line(pv, 1012, 268, 22, 1110, 268, 22, color=C.TONES["amber"]["strong"], width=2.0)
    M.pill_in(pv, 869, 244, "'/'", w=46, h=26, tone="white", size=16.0)
    M.pill_in(pv, 964, 244, "'*'", w=46, h=26, tone="white", size=16.0)
    M.pill_in(pv, 1061, 244, "'*'", w=46, h=26, tone="white", size=16.0)
    for cx, lb, tn in [(822, "N", "sky"), (916, "/", "mint"), (1012, "/*", "amber"), (1110, "*/", "violet")]:
        C.add_graph_node_in(pv, cx, 268, 22, lb, tone=tn, size=16.0)

    # Mini Band 2: AST + Calendar
    pv.rect(766, 322, 202, 118, rx=14, fill=C.TONES["mint"]["fill"], stroke=C.TONES["mint"]["border"], stroke_width=1.2)
    pv.text(782, 334, 170, spans=C.parse_spans("2 · AST 语法树", size=16.0, color=C.TONES["mint"]["text"], bold=True), size=16.0, leading=1.0, valign="middle", box_h=22, align="start")
    M.rim_line(pv, 867, 372, 14, 818, 412, 14, color=C.TONES["mint"]["strong"], width=1.8, arrow=False)
    M.rim_line(pv, 867, 372, 14, 916, 412, 14, color=C.TONES["mint"]["strong"], width=1.8, arrow=False)
    C.add_graph_node_in(pv, 867, 372, 15, "+", tone="mint", size=16.0)
    C.add_graph_node_in(pv, 818, 412, 15, "3", tone="white", size=16.0)
    C.add_graph_node_in(pv, 916, 412, 15, "×", tone="sky", size=16.0)

    pv.rect(984, 322, 202, 118, rx=14, fill=C.TONES["amber"]["fill"], stroke=C.TONES["amber"]["border"], stroke_width=1.2)
    pv.text(1000, 334, 170, spans=C.parse_spans("3 · 儒略日分块", size=16.0, color=C.TONES["amber"]["text"], bold=True), size=16.0, leading=1.0, valign="middle", box_h=22, align="start")
    pv.text(1000, 368, 170, spans=C.parse_spans("4 年 = `1461` 天", size=16.0, color=C.TEXT), size=16.0, leading=1.0, valign="middle", box_h=24, align="start")
    pv.text(1000, 398, 170, spans=C.parse_spans("400 年 = `146097`", size=16.0, color=C.TEXT), size=16.0, leading=1.0, valign="middle", box_h=24, align="start")

    # Mini Band 3: Stress test loop
    pv.rect(766, 456, 420, 116, rx=14, fill=C.TONES["pink"]["fill"], stroke=C.TONES["pink"]["border"], stroke_width=1.2)
    pv.text(784, 468, 384, spans=C.parse_spans("4 · 考场保命对拍四件套", size=16.0, color=C.TONES["pink"]["text"], bold=True), size=16.0, leading=1.0, valign="middle", box_h=22, align="start")
    C.add_arrow_in(pv, 868, 526, 902, 526, color=C.TONES["pink"]["strong"], width=2.0)
    C.add_arrow_in(pv, 1020, 526, 1054, 526, color=C.TONES["pink"]["strong"], width=2.0)
    C.add_flow_node_in(pv, 782, 502, 86, 48, "gen", tone="white", title_size=16.5)
    C.add_flow_node_in(pv, 902, 502, 118, 48, "暴力/正解", tone="sky", title_size=16.0)
    C.add_flow_node_in(pv, 1054, 502, 114, 48, "diff 抓错", tone="mint", title_size=16.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def build_s02_roadmap() -> None:
    s = M.base_content(2, "00 · 课程导学", "本讲学习地图与四大工程兵器")
    cards = [
        ("1", "sky", "模块一 · 有限状态机", "DFA 状态转移表与动作表\n彻底终结巨型 if-else", "实战：C++ 注释过滤机", "Slides 05-16"),
        ("2", "mint", "模块二 · 递归下降解析", "三层 BNF 文法 + AST\n函数调用栈自然处理括号", "实战：四则表达式求值器", "Slides 17-27"),
        ("3", "amber", "模块三 · 历法周期跳跃", "无公元 0 年与消失的 10 天\n虚拟 1200 年对齐双表 O(1)", "实战：洛谷 P7075 儒略日", "Slides 28-39"),
        ("4", "pink", "模块四 · 对拍与规范", "gen / brute / sol / check.sh\nmt19937 与 freopen 排坑", "实战：自动抓 WA 闭环", "Slides 40-51"),
    ]
    cw = 270.0
    gap = 24.0
    for i, (num, tone, title, desc, prac, span) in enumerate(cards):
        cx = 64.0 + i * (cw + gap)
        with s.group(f"map-card-{i}", bounds=C.Rect(cx, 152, cw, 354)) as g:
            C.add_card_in(g, cx, 152, cw, 354, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 18, 174, cw - 36, num, span, tone=tone, r=18, title_size=16.5, title_color=C.TEXT_MUTED)
            C.add_rich_text_in(g, cx + 18, 224, cw - 36, title, size=21.0, bold=True, color=C.TEXT, leading=1.2)
            C.add_rich_text_in(g, cx + 18, 276, cw - 36, desc, size=17.5, color=C.TEXT_SUB, leading=1.42)
            g.rect(cx + 18, 396, cw - 36, 1.2, fill=C.LINE, stroke="none")
            C.add_chip_in(g, cx + 18, 418, cw - 36, 40, prac, tone=tone, size=16.0)
            C.add_rich_text_in(g, cx + 18, 468, cw - 36, "编译 0 警告 · 样例全通过", size=16.0, color=C.TEXT_MUTED, align="center")
    # Bottom target strip
    with s.group("map-strip", bounds=C.Rect(64, 526, 1152, 54)) as g:
        C.add_card_in(g, 64, 526, 1152, 54, tone="sky", radius=12, border_w=1.2)
        C.add_rich_text_in(
            g, 84, 526, 1112,
            "**适用赛事**：NOIP / CSP-S T1 大模拟  ·  蓝桥杯省赛工程题  ·  GPLT 天梯赛 L2/L3 模拟  ·  CCPC/ICPC 签到模拟",
            size=18.0, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=54,
        )
    C.add_callout(s, "map-tip", 64, 594, 1152, 58, "核心心法：大模拟拼的不是手速，而是**低耦合建模**与**零漏网自测**。", tone="mint", size=19.0)
    M.save_slide(s, 2, "roadmap")


def build_s03_why_fail() -> None:
    s = M.base_content(3, "00 · 破局直觉", "为什么 400 行 if-else 大模拟必炸")
    # Left card: Spaghetti traps
    with s.group("fail-left", bounds=C.Rect(64, 150, 562, 418)) as g:
        C.add_card_in(g, 64, 150, 562, 418, tone="pink", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_badge_title_row_in(g, 86, 170, 518, "×", "失控的 400 行面条代码", tone="pink", r=18, title_size=22.0)
        C.add_bullets_in(g, 88, 224, 512, [
            "**状态隐式耦合**：`inStr`、`inCmt`、`flag1`、`flag2` 互相嵌套，组合爆炸成 2^{k} 种情况。",
            "**条件顺序暗雷**：把 `if (c == '*')` 写在 `if (inStr)` 之前，改一行崩掉三个子任务。",
            "**边界无法穷举**：`/*a*b*/`、公元 0 年、`1582-10-05`、`a/*x*/b` 肉眼根本扫不出来。",
            "**调试陷入死循环**：所有逻辑全挤在 `main()` 里，样例不过只能从头到尾加 `cout`。",
        ], size=18.5, bullet_color=C.TONES["pink"]["strong"], line_h=27.0, space_after=12.0, code_color=C.TONES["pink"]["text"])
    # Right card: Engineering mindset
    with s.group("fail-right", bounds=C.Rect(654, 150, 562, 418)) as g:
        C.add_card_in(g, 654, 150, 562, 418, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_badge_title_row_in(g, 676, 170, 518, "√", "高手工程化破局思路", tone="mint", r=18, title_size=22.0)
        C.add_bullets_in(g, 678, 224, 512, [
            "**显式状态枚举**：一个 `enum State` 替代 5 个散落布尔量，任何时刻只有一个合法状态。",
            "**表格驱动转移**：用数组 `nxt[st][cls]` 穷举所有格子，编译器替你检查漏行漏列。",
            "**纯函数可单测**：`isGregLeap(y)`、`classify(c)`、`parseTerm()` 各自 10 行，当场验证。",
            "**自动化找反例**：考场花 5 分钟写 `gen.cpp` + `brute.cpp`，比干瞪眼查 40 分钟强十倍。",
        ], size=18.5, bullet_color=C.TONES["mint"]["strong"], line_h=27.0, space_after=12.0, code_color=C.TONES["mint"]["text"])
    C.add_callout(s, "fail-tip", 64, 588, 1152, 62, "考场铁律：一旦代码超过 100 行，**写之前多画 5 分钟表和图，就能省下 1 小时 debug。**", tone="sky", size=19.0)
    M.save_slide(s, 3, "why_fail")


def build_s04_four_steps() -> None:
    s = M.base_content(4, "00 · 工程方法", "大模拟工程化拆解四步法")
    steps = [
        ("01", "sky", "定数据契约", "struct / enum / 状态定义", "先写清楚输入输出范围、单位、下标 0/1 起点与合法状态全集。"),
        ("02", "mint", "拆纯函数模块", "每函数 10-25 行", "无副作用小函数各司其职：分类、判定、打表、解析、打印分离。"),
        ("03", "amber", "最小单元测试", "锚点与边界先跑通", "主流程未写完前，先拿 3-5 组极限样例单测关键函数返回值。"),
        ("04", "violet", "主流程集成", "读入 → 调度 → 对拍", "`main()` 只做调度，接上暴力对拍抓漏网之鱼，最后查 `freopen`。"),
    ]
    nw, nh, gap = 258.0, 146.0, 40.0
    sy = 166.0
    with s.group("four-steps-flow", bounds=C.Rect(64, sy, 1152, nh)) as g:
        for i in range(3):
            x1 = 64.0 + i * (nw + gap) + nw + 4.0
            x2 = x1 + gap - 8.0
            C.add_arrow_in(g, x1, sy + nh / 2.0, x2, sy + nh / 2.0, color=C.PRIMARY, width=2.8)
        for i, (num, tone, title, sub, _) in enumerate(steps):
            cx = 64.0 + i * (nw + gap)
            C.add_flow_node_in(g, cx, sy, nw, nh, f"{num} · {title}", subtitle=sub, tone=tone, title_size=21.0, sub_size=16.0)
    # Detail cards below each step
    dy, dh = 342.0, 224.0
    with s.group("four-steps-detail", bounds=C.Rect(64, dy, 1152, dh)) as g:
        for i, (num, tone, title, _, desc) in enumerate(steps):
            cx = 64.0 + i * (nw + gap)
            C.add_card_in(g, cx, dy, nw, dh, tone="white", radius=14, accent_top=C.TONES[tone]["strong"])
            C.add_chip_in(g, cx + 18, dy + 18, 92, 32, f"第 {num} 步", tone=tone, size=16.0)
            C.add_rich_text_in(g, cx + 18, dy + 66, nw - 36, desc, size=17.5, color=C.TEXT, leading=1.44)
    # Concrete example strip mapping steps to Lecture 34 modules
    with s.group("four-steps-map", bounds=C.Rect(64, 586, 1152, 64)) as g:
        C.add_callout_in(g, 64, 586, 1152, 64, "本讲贯穿实践：先定 `State` / `BNF` / `1461` 周期契约 → 再写独立函数 → 每模块实测验证 → 最后接上对拍脚本。", tone="sky", size=18.0)
    M.save_slide(s, 4, "four_steps")


def build_s05_dfa_intro() -> None:
    s = M.base_content(5, "01 · 有限状态机", "状态机三要素：比 if-else 清晰十倍")
    # Three-element formula strip
    items = [
        ("S · 状态集合", "系统当前记住的唯一状态\n如：代码 / 注释 / 字符串", "sky"),
        ("字符集 · 输入字母表", "把字符归并成少量类别\n如：`/`、`*`、`\"`、`\\`、`\\n`、其他", "mint"),
        ("δ · 转移与动作", "查表直接得到下一状态与输出\n`nxt[st][k]` + `act[st][k]`", "violet"),
    ]
    cw, gap = 364.0, 30.0
    for i, (t, d, tone) in enumerate(items):
        cx = 64.0 + i * (cw + gap)
        with s.group(f"dfa-e-{i}", bounds=C.Rect(cx, 152, cw, 162)) as g:
            C.add_card_in(g, cx, 152, cw, 162, tone=tone, radius=14, accent_top=C.TONES[tone]["strong"])
            C.add_rich_text_in(g, cx + 22, 174, cw - 44, t, size=22.0, bold=True, color=C.TONES[tone]["text"])
            C.add_rich_text_in(g, cx + 22, 222, cw - 44, d, size=18.0, color=C.TEXT, leading=1.42, code_color=C.TONES[tone]["text"])
    # Comparison table (2 data rows)
    with s.group("dfa-cmp", bounds=C.Rect(64, 344, 1152, 222)) as g:
        C.add_card_in(g, 64, 344, 1152, 222, tone="white", radius=14)
        C.add_table_in(
            g, 84, 362, 1112, 186,
            ["对比维度", "巨型嵌套 if-else 写法", "表驱动有限状态机 (DFA)"],
            [
                ["漏状态排查", "需人眼通读 200 行分支，极易漏组合", "固定 `7 × 6` 表格，空格子一眼暴露"],
                ["维护与扩展", "新增转义或字符常量要改遍全局", "只加一行一列，主循环代码零修改"],
                ["时间复杂度", "常伴随回退下标或重复扫描", "严格 `O(n)` 单遍流式读取，无回退"],
            ],
            [220, 446, 446], header_size=18.5, cell_size=17.5, aligns=["center", "start", "start"], head_h=44,
        )
    C.add_callout(s, "dfa-intro-tip", 64, 588, 1152, 60, "核心直觉：把「控制流逻辑」搬进「静态数据表」，主循环就能压缩到只有 **15 行**。", tone="amber", size=18.5)
    M.save_slide(s, 5, "dfa_intro")


def build_s06_dfa_states() -> None:
    s = M.base_content(6, "01 · 有限状态机", "注释过滤机：七大状态语义分工")
    states = [
        ("0", "NORMAL", "普通代码态（初态）", "正常输出字符；遇 `/` 暂存观察，遇 `\"` 进字符串态。", "sky"),
        ("1", "SLASH", "见斜杠待定态", "刚读到一个 `/` 未输出：遇 `/` 进单行，遇 `*` 进块注释，否则补吐 `/`。", "mint"),
        ("2", "LINE_CMT", "单行注释态", "丢弃所有字符直到读到 `\\n`（保留换行以维持原代码行号）。", "slate"),
        ("3", "BLOCK_CMT", "块注释态", "丢弃所有字符；进入时先吐 1 个空格，防止 `a/*x*/b` 粘连成 `ab`。", "amber"),
        ("4", "STAR", "块内见星待定态", "刚在块注释里读到 `*`：遇 `/` 退出，再遇 `*` 留本态，否则退回块注释。", "violet"),
        ("5", "STR", "字符串字面量态", "字符串内的 `//` 和 `/*` 都必须原样保留！遇 `\\` 进转义态。", "pink"),
        ("6", "ESC", "转义字符态", "刚读到 `\\`：无论下一个字符是 `\"` 还是 `\\`，都原样输出并回 `STR`。", "violet"),
    ]
    # Row 1: 4 cards, Row 2: 3 cards centered
    cw, ch, gx, gy = 272.0, 198.0, 21.0, 22.0
    for i in range(4):
        num, name, sub, desc, tone = states[i]
        cx = 64.0 + i * (cw + gx)
        cy = 150.0
        with s.group(f"st-card-{i}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=14, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 16, cy + 16, cw - 32, num, name, tone=tone, r=16, title_size=18.5)
            C.add_rich_text_in(g, cx + 16, cy + 62, cw - 32, sub, size=16.5, bold=True, color=C.TONES[tone]["text"])
            C.add_rich_text_in(g, cx + 16, cy + 94, cw - 32, desc, size=16.5, color=C.TEXT_SUB, leading=1.36)
    row2_w = 3 * cw + 2 * gx
    rx0 = 64.0 + (1152.0 - row2_w) / 2.0
    for i in range(3):
        num, name, sub, desc, tone = states[4 + i]
        cx = rx0 + i * (cw + gx)
        cy = 150.0 + ch + gy
        with s.group(f"st-card-{4+i}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=14, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 16, cy + 16, cw - 32, num, name, tone=tone, r=16, title_size=18.5)
            C.add_rich_text_in(g, cx + 16, cy + 62, cw - 32, sub, size=16.5, bold=True, color=C.TONES[tone]["text"])
            C.add_rich_text_in(g, cx + 16, cy + 94, cw - 32, desc, size=16.5, color=C.TEXT_SUB, leading=1.36)
    C.add_callout(s, "st-tip", 64, 592, 1152, 58, "为什么需要 `STAR` 与 `ESC`？分别专门解决 **连续星号注释** 和 **转义双引号** 两大经典坑点！", tone="pink", size=18.0)
    M.save_slide(s, 6, "dfa_states")


def build_s07_dfa_diagram() -> None:
    s = M.base_content(7, "01 · 有限状态机", "七态 DFA 完整状态转移图")
    # Hero full-width white canvas card
    with s.group("dfa-hero-bg", bounds=C.Rect(64, 140, 1152, 444)) as g:
        C.add_card_in(g, 64, 140, 1152, 444, tone="white", radius=16, border_w=1.5)
        # Subtle legend bar at bottom-left inside canvas
        C.add_rich_text_in(
            g, 88, 558, 1104,
            "圆内为状态名（双行居中）；箭头连至圆缘外侧。`其他` 表示未在同节点标出的剩余字符类别。",
            size=16.0, color=C.TEXT_MUTED, align="start", leading=1.0, box_h=22, valign="middle",
        )

    # Circle coordinates (planar layout, ZERO edge crossings!)
    r = 44.0
    pos = {
        "N": (222.0, 356.0),
        "SL": (448.0, 322.0),
        "LC": (678.0, 228.0),
        "BC": (868.0, 334.0),
        "ST": (1088.0, 334.0),
        "STR": (448.0, 470.0),
        "ESC": (716.0, 470.0),
    }

    # Layer 1: edges & arrows (ALL drawn strictly before nodes!)
    with s.group("dfa-edges", bounds=C.Rect(64, 140, 1152, 444)) as g:
        # Start arrow -> NORMAL
        C.add_arrow_in(g, 114, 356, pos["N"][0] - r - 3, 356, color=C.PRIMARY_DARK, width=2.6)

        # NORMAL -> SLASH ('/')
        mx, my = M.rim_line(g, *pos["N"], r, *pos["SL"], r, color=C.TONES["mint"]["strong"], width=2.4, curve=-18)
        # SLASH -> NORMAL (other)
        mx2, my2 = M.rim_line(g, *pos["SL"], r, *pos["N"], r, color=C.TONES["slate"]["strong"], width=2.1, dash="5,4", curve=-32)

        # SLASH -> LINE_CMT ('/')
        m_sl_lc = M.rim_line(g, *pos["SL"], r, *pos["LC"], r, color=C.TONES["slate"]["strong"], width=2.4)
        # LINE_CMT -> NORMAL ('\n') - smooth upper arc
        g.path(
            f"M {pos['LC'][0] - 43:.1f} {pos['LC'][1] - 12:.1f} Q 420 156 {pos['N'][0] + 24:.1f} {pos['N'][1] - 40:.1f}",
            fill="none", stroke=C.PRIMARY, stroke_width=2.3, marker_end="arrow", marker_size="med",
        )

        # SLASH -> BLOCK_CMT ('*') - straight clean horizontal corridor far below LINE_CMT
        m_sl_bc = M.rim_line(g, *pos["SL"], r, *pos["BC"], r, color=C.TONES["amber"]["strong"], width=2.4, curve=14)

        # BLOCK_CMT <-> STAR
        m_bc_st = M.rim_line(g, *pos["BC"], r, *pos["ST"], r, color=C.TONES["violet"]["strong"], width=2.4, curve=-28)
        m_st_bc = M.rim_line(g, *pos["ST"], r, *pos["BC"], r, color=C.TONES["amber"]["strong"], width=2.2, dash="5,4", curve=-28)

        # STAR -> NORMAL ('/') - high outer clean return track above LINE_CMT
        g.path(
            f"M {pos['ST'][0]:.1f} {pos['ST'][1] - r:.1f} "
            f"L {pos['ST'][0]:.1f} 170 "
            f"Q {pos['ST'][0]:.1f} 152 {pos['ST'][0] - 20:.1f} 152 "
            f"L {pos['N'][0] + 20:.1f} 152 "
            f"Q {pos['N'][0]:.1f} 152 {pos['N'][0]:.1f} 170 "
            f"L {pos['N'][0]:.1f} {pos['N'][1] - r - 3:.1f}",
            fill="none", stroke=C.TONES["mint"]["strong"], stroke_width=2.3, marker_end="arrow", marker_size="med",
        )

        # NORMAL <-> STR
        m_n_str = M.rim_line(g, *pos["N"], r, *pos["STR"], r, color=C.TONES["pink"]["strong"], width=2.4, curve=-10)
        m_str_n = M.rim_line(g, *pos["STR"], r, *pos["N"], r, color=C.PRIMARY, width=2.2, dash="5,4", curve=-32)

        # SLASH -> STR ('"')
        m_sl_str = M.rim_line(g, *pos["SL"], r, *pos["STR"], r, color=C.TONES["pink"]["strong"], width=2.2)

        # STR <-> ESC
        m_str_esc = M.rim_line(g, *pos["STR"], r, *pos["ESC"], r, color=C.TONES["violet"]["strong"], width=2.4, curve=-28)
        m_esc_str = M.rim_line(g, *pos["ESC"], r, *pos["STR"], r, color=C.TONES["pink"]["strong"], width=2.2, dash="5,4", curve=-28)

        # Self-loops (all cleanly placed into empty quadrants!)
        l_n = M.self_loop_in(g, *pos["N"], r, 152, loop_r=30, color=C.TONES["slate"]["strong"], dash="4,3")
        l_lc = M.self_loop_in(g, *pos["LC"], r, 0, loop_r=28, color=C.TONES["slate"]["strong"], dash="4,3")
        l_bc = M.self_loop_in(g, *pos["BC"], r, 90, loop_r=28, color=C.TONES["amber"]["strong"], dash="4,3")
        l_st = M.self_loop_in(g, *pos["ST"], r, 0, loop_r=28, color=C.TONES["violet"]["strong"], dash="4,3")
        l_str = M.self_loop_in(g, *pos["STR"], r, 108, loop_r=22, color=C.TONES["pink"]["strong"], dash="4,3")

        # Layer 2: Label pills (drawn cleanly over lines, zero overlap with nodes!)
        M.pill_in(g, 134, 332, "初态", w=54, h=26, tone="sky", size=16.0)
        M.pill_in(g, mx - 6, my - 12, "'/'", w=42, h=26, tone="mint", size=16.0)
        M.pill_in(g, mx2 - 12, my2 + 4, "其他", w=54, h=26, tone="white", border=C.TONES["slate"]["border"], text_color=C.TEXT_SUB, size=16.0)
        M.pill_in(g, m_sl_lc[0] - 26, m_sl_lc[1] - 20, "'/'", w=42, h=26, tone="slate", size=16.0)
        M.pill_in(g, 434, 192, "'\\n'", w=56, h=26, tone="sky", size=16.0)
        M.pill_in(g, m_sl_bc[0], m_sl_bc[1] + 4, "'*'", w=42, h=26, tone="amber", size=16.0)
        M.pill_in(g, m_bc_st[0], m_bc_st[1] - 8, "'*'", w=42, h=26, tone="violet", size=16.0)
        M.pill_in(g, m_st_bc[0], m_st_bc[1] + 10, "其他", w=54, h=26, tone="amber", size=16.0)
        M.pill_in(g, 650, 152, "'/' (块注释结束)", w=158, h=26, tone="mint", size=16.0)
        M.pill_in(g, m_n_str[0] + 22, m_n_str[1] + 10, "'\"'", w=42, h=26, tone="pink", size=16.0)
        M.pill_in(g, m_str_n[0] - 20, m_str_n[1] + 16, "'\"'", w=42, h=26, tone="sky", size=16.0)
        M.pill_in(g, m_sl_str[0] + 34, m_sl_str[1], "'\"'", w=42, h=26, tone="pink", size=16.0)
        M.pill_in(g, m_str_esc[0], m_str_esc[1] - 8, "'\\\\'", w=56, h=26, tone="violet", size=16.0)
        M.pill_in(g, m_esc_str[0], m_esc_str[1] + 10, "任意", w=54, h=26, tone="pink", size=16.0)
        # Self-loop labels
        M.pill_in(g, l_n[0] - 18, l_n[1] + 8, "其他", w=54, h=26, tone="white", border=C.TONES["slate"]["border"], text_color=C.TEXT_SUB, size=16.0)
        M.pill_in(g, l_lc[0] + 12, l_lc[1], "非\\n", w=56, h=26, tone="white", border=C.TONES["slate"]["border"], text_color=C.TEXT_SUB, size=16.0)
        M.pill_in(g, l_bc[0], l_bc[1] + 14, "非*", w=52, h=26, tone="white", border=C.TONES["amber"]["border"], text_color=C.TONES["amber"]["text"], size=16.0)
        M.pill_in(g, l_st[0] + 8, l_st[1], "'*'", w=46, h=26, tone="violet", size=16.0)
        M.pill_in(g, l_str[0] - 32, l_str[1] - 6, "其他", w=54, h=26, tone="white", border=C.TONES["pink"]["border"], text_color=C.TONES["pink"]["text"], size=16.0)

    # Layer 3: State circles (drawn LAST so nothing overlaps them!)
    with s.group("dfa-nodes", bounds=C.Rect(64, 140, 1152, 444)) as g:
        _state_circle(g, *pos["N"], r, "NORMAL", "", "sky")
        _state_circle(g, *pos["SL"], r, "SLASH", "", "mint")
        _state_circle(g, *pos["LC"], r, "LINE", "CMT", "slate")
        _state_circle(g, *pos["BC"], r, "BLOCK", "CMT", "amber")
        _state_circle(g, *pos["ST"], r, "STAR", "", "violet")
        _state_circle(g, *pos["STR"], r, "STR", "", "pink")
        _state_circle(g, *pos["ESC"], r, "ESC", "", "violet")

    C.add_callout(s, "dfa-diag-tip", 64, 596, 1152, 56, "图中共 7 × 6 = 42 条确定转移：无论输入多长，每个字符**只查一次表、只跳一次边**。", tone="sky", size=18.0)
    M.save_slide(s, 7, "dfa_diagram")


def _draw_matrix(g, x: float, y: float, col_w0: float, cell_w: float, cell_h: float, gap: float, headers: list, rows: list, cell_fn) -> None:
    # Header row
    g.rect(x, y, col_w0, cell_h, rx=8, fill=C.SKY_TINT, stroke=C.PRIMARY, stroke_width=1.4)
    g.text(x + col_w0 / 2.0, y, col_w0 - 8, spans=C.parse_spans(headers[0], size=16.5, color=C.PRIMARY_DARK, bold=True), size=16.5, leading=1.0, valign="middle", box_h=cell_h, align="center")
    for ci, hd in enumerate(headers[1:]):
        cx = x + col_w0 + gap + ci * (cell_w + gap)
        g.rect(cx, y, cell_w, cell_h, rx=8, fill=C.SKY_TINT, stroke=C.PRIMARY, stroke_width=1.4)
        g.text(cx + cell_w / 2.0, y, cell_w - 6, spans=C.parse_spans(hd, size=16.0, color=C.PRIMARY_DARK, bold=True, latin_font=C.F_CODE), size=16.0, leading=1.0, valign="middle", box_h=cell_h, align="center")
    # Data rows
    for ri, (rlabel, rtone, vals) in enumerate(rows):
        ry = y + (ri + 1) * (cell_h + gap)
        rtn = C.TONES[rtone]
        g.rect(x, ry, col_w0, cell_h, rx=8, fill=rtn["fill"], stroke=rtn["strong"], stroke_width=1.5)
        g.text(x + col_w0 / 2.0, ry, col_w0 - 8, spans=C._split_cjk_spans(rlabel, size=16.0, color=rtn["text"], bold=True, latin_font=C.F_CODE), size=16.0, leading=1.0, valign="middle", box_h=cell_h, align="center")
        for ci, val in enumerate(vals):
            cx = x + col_w0 + gap + ci * (cell_w + gap)
            fill, border, tc, bold = cell_fn(val)
            g.rect(cx, ry, cell_w, cell_h, rx=8, fill=fill, stroke=border, stroke_width=1.3)
            g.text(cx + cell_w / 2.0, ry, cell_w - 6, spans=C._split_cjk_spans(val, size=16.0, color=tc, bold=bold, latin_font=C.F_CODE), size=16.0, leading=1.0, valign="middle", box_h=cell_h, align="center")


def build_s08_nxt_matrix() -> None:
    s = M.base_content(8, "01 · 表驱动设计", "状态转移表 nxt[7][6] 全景矩阵")
    tone_map = {
        "NORMAL": "sky", "SLASH": "mint", "LINE_CMT": "slate",
        "BLOCK_CMT": "amber", "STAR": "violet", "STR": "pink", "ESC": "violet",
    }
    rows = [
        ("NORMAL", "sky", ["SLASH", "NORMAL", "STR", "NORMAL", "NORMAL", "NORMAL"]),
        ("SLASH", "mint", ["LINE_CMT", "BLOCK_CMT", "STR", "NORMAL", "NORMAL", "NORMAL"]),
        ("LINE_CMT", "slate", ["LINE_CMT", "LINE_CMT", "LINE_CMT", "LINE_CMT", "NORMAL", "LINE_CMT"]),
        ("BLOCK_CMT", "amber", ["BLOCK_CMT", "STAR", "BLOCK_CMT", "BLOCK_CMT", "BLOCK_CMT", "BLOCK_CMT"]),
        ("STAR", "violet", ["NORMAL", "STAR", "BLOCK_CMT", "BLOCK_CMT", "BLOCK_CMT", "BLOCK_CMT"]),
        ("STR", "pink", ["STR", "STR", "NORMAL", "ESC", "STR", "STR"]),
        ("ESC", "violet", ["STR", "STR", "STR", "STR", "STR", "STR"]),
    ]

    def cell_fn(val: str):
        tn = C.TONES[tone_map[val]]
        return tn["fill"], tn["border"], tn["text"], True

    with s.group("nxt-mat", bounds=C.Rect(64, 148, 1152, 424)) as g:
        C.add_card_in(g, 64, 148, 1152, 424, tone="white", radius=16)
        _draw_matrix(
            g, 84, 166, col_w0=154.0, cell_w=153.0, cell_h=42.0, gap=7.0,
            headers=["当前 \\ 类别", "0: '/'", "1: '*'", "2: '\"'", "3: '\\\\'", "4: '\\n'", "5: 其他"],
            rows=rows, cell_fn=cell_fn,
        )
    C.add_callout(s, "nxt-tip", 64, 590, 1152, 60, "阅读秘诀：同色即同态！重点盯 **SLASH 行**（分岔路口）、**STAR 行**（连续星号自环）与 **STR/ESC 行**（免疫注释符号）。", tone="sky", size=18.0)
    M.save_slide(s, 8, "dfa_nxt_matrix")


def build_s09_act_matrix() -> None:
    s = M.base_content(9, "01 · 表驱动设计", "动作表 act[7][6] 与四大易漏边界")
    act_rows = [
        ("NORMAL", "sky", ["0", "1", "1", "1", "1", "1"]),
        ("SLASH", "mint", ["0", "3", "2", "2", "2", "2"]),
        ("LINE_CMT", "slate", ["0", "0", "0", "0", "1", "0"]),
        ("BLOCK_CMT", "amber", ["0", "0", "0", "0", "0", "0"]),
        ("STAR", "violet", ["0", "0", "0", "0", "0", "0"]),
        ("STR", "pink", ["1", "1", "1", "1", "1", "1"]),
        ("ESC", "violet", ["1", "1", "1", "1", "1", "1"]),
    ]
    act_style = {
        "0": ("#F1F5F9", "#CBD5E1", "#64748B", False),
        "1": ("#ECFDF5", "#A7F3D0", "#047857", True),
        "2": ("#EBF4FF", "#B9D7FA", "#2563EB", True),
        "3": ("#FFFBEB", "#FDE68A", "#B45309", True),
    }

    with s.group("act-left", bounds=C.Rect(64, 148, 690, 424)) as g:
        C.add_card_in(g, 64, 148, 690, 424, tone="white", radius=16)
        _draw_matrix(
            g, 82, 166, col_w0=132.0, cell_w=80.0, cell_h=42.0, gap=7.0,
            headers=["状态 \\ 类别", "'/'", "'*'", "'\"'", "'\\\\'", "'\\n'", "其他"],
            rows=act_rows, cell_fn=lambda v: act_style[v],
        )

    # Right card: 4 action legend + 4 subtle edge cases
    with s.group("act-right", bounds=C.Rect(776, 148, 440, 424)) as g:
        C.add_card_in(g, 776, 148, 440, 424, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_badge_title_row_in(g, 796, 166, 400, "!", "动作编码与四大边界", tone="amber", r=16, title_size=20.0)
        C.add_bullets_in(g, 796, 214, 398, [
            "`0` 丢弃：注释内容或暂存的 `/`。",
            "`1` 原样输出 `c`：代码、字符串与换行。",
            "`2` 补吐 `'/'` 再吐 `c`：`10 / 2`。",
            "`3` 输出单空格 `' '`：`a/*x*/b` 防粘连。",
        ], size=17.0, bullet_color=C.TONES["amber"]["strong"], line_h=24.5, space_after=8.0)
        g.rect(796, 366, 400, 1.2, fill=C.LINE, stroke="none")
        C.add_rich_text_in(g, 796, 380, 400, "四大最容易漏掉的输入", size=17.5, bold=True, color=C.TONES["pink"]["text"])
        C.add_bullets_in(g, 796, 412, 398, [
            "`/*a*b*/` 假结束靠 `STAR` 回退与自环。",
            "`\"\\\\\"` 双反斜杠靠 `ESC → STR`。",
            "`int x = 9 /` 文件末尾补吐 `'/'`。",
            "`\"http://x\"` 字符串内永不删注释。",
        ], size=16.5, bullet_color=C.TONES["pink"]["strong"], line_h=24.0, space_after=6.0, code_color=C.TONES["pink"]["text"])

    C.add_callout(s, "act-tip", 64, 590, 1152, 60, "分离原则：`nxt` 只管「去哪个状态」，`act` 只管「吐什么字符」，先执行 `act` 再更新 `st = nxt[st][k]`！", tone="mint", size=18.0)
    M.save_slide(s, 9, "dfa_act_matrix")


def build_s10_dfa_trace() -> None:
    s = M.base_content(10, "01 · 手推追踪", "逐字符轨迹：a/*x*/\"//\"//c 过滤追踪")
    # 12 steps split into two clean 6-step horizontal strips!
    row1 = [
        ("a", "N", "N", "吐 a", "sky"),
        ("/", "N", "SL", "暂存", "mint"),
        ("*", "SL", "BC", "吐 ' '", "amber"),
        ("x", "BC", "BC", "丢弃", "slate"),
        ("*", "BC", "ST", "丢弃", "violet"),
        ("/", "ST", "N", "丢弃", "sky"),
    ]
    row2 = [
        ('"', "N", "STR", '吐 "', "pink"),
        ("/", "STR", "STR", "吐 /", "pink"),
        ("/", "STR", "STR", "吐 /", "pink"),
        ('"', "STR", "N", '吐 "', "sky"),
        ("/", "N", "SL", "暂存", "mint"),
        ("/", "SL", "LC", "丢弃", "slate"),
    ]
    def draw_trace_row(g, y0: float, label: str, steps: list) -> None:
        C.add_chip_in(g, 84, y0, 146, 30, label, tone="slate", size=16.0)
        cw, ch, gap = 172.0, 112.0, 14.0
        for i, (ch_s, s_old, s_new, out_s, tone) in enumerate(steps):
            cx = 84.0 + i * (cw + gap)
            cy = y0 + 40.0
            tn = C.TONES[tone]
            g.rect(cx, cy, cw, ch, rx=12, fill=tn["fill"], stroke=tn["strong"], stroke_width=1.5)
            g.text(cx + cw / 2.0, cy + 8, cw - 12, spans=C._split_cjk_spans(f"读 '{ch_s}'", size=18.0, color=C.TEXT, bold=True, latin_font=C.F_CODE), size=18.0, leading=1.0, valign="middle", box_h=28, align="center")
            g.text(cx + cw / 2.0, cy + 40, cw - 12, spans=C.parse_spans(f"{s_old} → {s_new}", size=16.5, color=tn["text"], bold=True, latin_font=C.F_CODE), size=16.5, leading=1.0, valign="middle", box_h=26, align="center")
            g.rect(cx + 18, cy + 72, cw - 36, 28, rx=14, fill=C.WHITE, stroke=tn["border"], stroke_width=1.1)
            g.text(cx + cw / 2.0, cy + 72, cw - 40, spans=C.parse_spans(out_s, size=16.0, color=tn["text"], bold=True), size=16.0, leading=1.0, valign="middle", box_h=28, align="center")

    with s.group("trace-box", bounds=C.Rect(64, 148, 1152, 420)) as g:
        C.add_card_in(g, 64, 148, 1152, 420, tone="white", radius=16)
        draw_trace_row(g, 168, "第 1-6 步", row1)
        g.rect(84, 344, 1112, 1.2, fill=C.LINE, stroke="none")
        draw_trace_row(g, 366, "第 7-12 步", row2)
        C.add_rich_text_in(g, 84, 532, 1112, "第 13 步读入 `c`：当前 `LINE_CMT`，丢弃。简称：`N=NORMAL, SL=SLASH, BC=BLOCK_CMT, ST=STAR, LC=LINE_CMT`。", size=16.0, color=C.TEXT_MUTED)

    C.add_callout(s, "trace-out", 64, 588, 1152, 62, "最终输出：`a \"//\"`  ——  块注释换成空格防粘连，字符串里的 `//` 完整保留，真正的 `//c` 被精准剔除！", tone="mint", size=18.5)
    M.save_slide(s, 10, "dfa_trace")


def build_s11_dfa_code_1() -> None:
    M.code_walk_slide(
        11, "dfa_code_1", "01 · 注释过滤机", "源码 (1/5)：状态枚举与头文件",
        M.DFA_CODE[0:12], 1, "dfa_comment.cpp", [3, 5, 6, 7, 8, 9, 10, 11],
        "1", "sky", "为什么用 enum State",
        [
            "直接把状态编号成 `0..6`，作为 `nxt[st][k]` 下标。",
            "可读性远高于裸写 `if (st == 4)`。",
            "所有 7 个状态互斥且完备，不会出现矛盾布尔组合。",
        ],
        "!", "amber", "扩展思路",
        [
            "若题目还要求保留字符常量 `'/'`，只需新增 `CHR` 与 `CHR_ESC`。",
            "扩展为 9 态后，`main()` 主循环完全不用改。",
        ],
        "先定义 `enum State`，把题目里隐含的所有「记忆状态」一次性摊平在桌面上。",
        "sky", code_w=620.0, size_px=18.0, line_h_px=28.0,
    )


def build_s12_dfa_code_2() -> None:
    s = M.base_content(12, "01 · 注释过滤机", "源码 (2/5)：状态转移表 nxt[7][6]")
    C.add_code_box(
        s, "dfa-c2", 64, 144, 1152, M.DFA_CODE[12:23],
        title="dfa_comment.cpp", hl_lines=[16, 17, 20, 21],
        size_px=17.5, line_h_px=25.0, head_h=34.0, pad_y=10.0, start_ln=13,
    )
    # 6-column input legend strip below
    leg = [
        ("0: '/'", "注释开关", "mint"),
        ("1: '*'", "块注释核心", "amber"),
        ("2: '\"'", "字符串边界", "pink"),
        ("3: '\\\\'", "转义前缀", "violet"),
        ("4: '\\n'", "结束单行", "sky"),
        ("5: 其他", "常规字符", "slate"),
    ]
    cw, gap = 178.0, 16.8
    with s.group("dfa-c2-leg", bounds=C.Rect(64, 502, 1152, 74)) as g:
        for i, (k, d, tone) in enumerate(leg):
            cx = 64.0 + i * (cw + gap)
            C.add_card_in(g, cx, 502, cw, 74, tone=tone, radius=12, border_w=1.2)
            C.add_rich_text_in(g, cx + 10, 512, cw - 20, f"`{k}`", size=17.0, bold=True, color=C.TONES[tone]["text"], align="center", code_color=C.TONES[tone]["text"])
            C.add_rich_text_in(g, cx + 10, 542, cw - 20, d, size=16.0, color=C.TEXT_SUB, align="center")
    C.add_callout(s, "dfa-c2-tip", 64, 592, 1152, 58, "重点高亮 4 行：第 16 行（`NORMAL`）、第 17 行（`SLASH`）、第 20 行（`STAR`）与第 21 行（`STR`）。", tone="sky", size=18.0)
    M.save_slide(s, 12, "dfa_code_2")


def build_s13_dfa_code_3() -> None:
    s = M.base_content(13, "01 · 注释过滤机", "源码 (3/5)：动作表 act[7][6]")
    C.add_code_box(
        s, "dfa-c3", 64, 144, 1152, M.DFA_CODE[23:34],
        title="dfa_comment.cpp", hl_lines=[27, 28, 29, 32],
        size_px=18.0, line_h_px=25.0, head_h=34.0, pad_y=10.0, start_ln=24,
    )
    acts = [
        ("op = 0", "丢弃（注释体或待定符）", "slate"),
        ("op = 1", "原样输出 `c`（代码/串）", "mint"),
        ("op = 2", "补吐 `'/'` 再吐 `c`", "sky"),
        ("op = 3", "吐空格防 `a/*x*/b` 粘连", "amber"),
    ]
    cw, gap = 273.0, 20.0
    with s.group("dfa-c3-leg", bounds=C.Rect(64, 502, 1152, 78)) as g:
        for i, (k, d, tone) in enumerate(acts):
            cx = 64.0 + i * (cw + gap)
            C.add_card_in(g, cx, 502, cw, 78, tone=tone, radius=12, border_w=1.2)
            C.add_rich_text_in(g, cx + 14, 512, cw - 28, f"`{k}`", size=17.5, bold=True, color=C.TONES[tone]["text"], align="center", code_color=C.TONES[tone]["text"])
            C.add_rich_text_in(g, cx + 10, 542, cw - 20, d, size=16.0, color=C.TEXT_SUB, align="center", box_h=30, valign="middle", leading=1.0)
    C.add_callout(s, "dfa-c3-tip", 64, 592, 1152, 58, "动作表与转移表行、列**严格一一对齐**；查错时只需核对同一坐标 `(st, k)`。", tone="mint", size=18.0)
    M.save_slide(s, 13, "dfa_code_3")


def build_s14_dfa_code_4() -> None:
    M.code_walk_slide(
        14, "dfa_code_4", "01 · 注释过滤机", "源码 (4/5)：字符分类函数 classify",
        M.DFA_CODE[34:48], 35, "dfa_comment.cpp", [37, 39, 41, 43, 45],
        "1", "mint", "等价类压缩技巧",
        [
            "ASCII 有 256 个字符，但注释语法只关心 5 个特殊符号。",
            "其余 251 个字符全部折叠进类别 `5`（其他）。",
            "表体积从 `7 × 256` 骤降到 `7 × 6 = 42` 格！",
        ],
        "!", "amber", "纯函数与转义提醒",
        [
            "C++ 字面量中反斜杠必须写成 `'\\\\'`，双引号写 `'\"'`。",
            "该函数零全局依赖，单独拿去测试 5 秒即可确认。",
        ],
        "任何状态机题的第一步：把海量输入压缩成「行为完全等价」的极小类别集。",
        "sky", code_w=540.0, size_px=17.5, line_h_px=25.5,
    )


def build_s15_dfa_code_5() -> None:
    s = M.base_content(15, "01 · 注释过滤机", "源码 (5/5)：主循环与 EOF 尾斜杠")
    C.add_code_box(
        s, "dfa-c5-l", 64, 146, 560, M.DFA_CODE[49:61],
        title="dfa_comment.cpp (L50-L61)", hl_lines=[55, 57, 58],
        size_px=17.5, line_h_px=27.5, head_h=34.0, pad_y=12.0, start_ln=50,
    )
    C.add_code_box(
        s, "dfa-c5-r", 656, 146, 560, M.DFA_CODE[61:73],
        title="dfa_comment.cpp (L62-L73)", hl_lines=[68, 70, 71],
        size_px=17.5, line_h_px=27.5, head_h=34.0, pad_y=12.0, start_ln=62,
    )
    # Two compact highlight cards below
    with s.group("dfa-c5-note", bounds=C.Rect(64, 548, 1152, 102)) as g:
        C.add_callout_in(g, 64, 548, 560, 100, "**必须用 `cin.get(c)`**：\n绝不能用 `cin >> c`，否则空格与换行会被全部吞掉！", tone="pink", size=17.5, align="start")
        C.add_callout_in(g, 656, 548, 560, 100, "**EOF 尾斜杠收尾（L70-71）**：\n若输入以单个 `/` 结尾，循环结束时还在 `SLASH` 态，必须补吐 `'/'`！", tone="amber", size=17.5, align="start")
    M.save_slide(s, 15, "dfa_code_5")


def build_s16_dfa_verify() -> None:
    s = M.base_content(16, "01 · 实测验证", "DFA 过滤机编译与棘手样例输出")
    # Compile badge
    with s.group("dv-hdr", bounds=C.Rect(64, 144, 1152, 46)) as g:
        C.add_card_in(g, 64, 144, 1152, 46, tone="mint", radius=10, border_w=1.2)
        C.add_rich_text_in(g, 84, 144, 1112, "编译命令：`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror dfa_comment.cpp`   →   **0 警告 · 0 错误**", size=17.5, color=C.TONES["mint"]["text"], align="center", valign="middle", box_h=46, code_color=C.TONES["mint"]["text"])

    with s.group("dv-tbl", bounds=C.Rect(64, 208, 1152, 362)) as g:
        C.add_card_in(g, 64, 208, 1152, 362, tone="white", radius=16)
        C.add_table_in(
            g, 84, 224, 1112, 330,
            ["测试场景", "实际输入文本", "实测过滤输出", "验证点"],
            [
                ["块注释防粘连", "`int b = a/*block*/+ 2;`", "`int b = a + 2;`", "输出单空格"],
                ["字符串含伪注释", "`\"http://x /*not*/ \\\"//keep\\\"\"`", "`\"http://x /*not*/ \\\"//keep\\\"\"`", "完整保留"],
                ["转义反斜杠闭合", "`string t = \"slash\\\\\"; // real`", "`string t = \"slash\\\\\"; `", "`ESC` 回 `STR`"],
                ["块内星号误判", "`int d = 1/*a*b*/+ 2;`", "`int d = 1 + 2;`", "`STAR` 回退/自环"],
                ["文件末尾单斜杠", "`int x = 9 /` (EOF)", "`int x = 9 /`", "尾态补吐 `/`"],
            ],
            [200, 380, 352, 180], header_size=18.0, cell_size=16.5,
            aligns=["center", "start", "start", "center"],
            row_tones=[None, "mint", "sky", "amber", "pink"], head_h=46,
        )
    C.add_callout(s, "dv-tip", 64, 590, 1152, 58, "全部 5 组棘手边界一次通过！接下来看模块二：用**递归下降语法树**彻底告别双栈混乱。", tone="sky", size=18.5)
    M.save_slide(s, 16, "dfa_verify")


def build_part1() -> None:
    build_s01_cover()
    build_s02_roadmap()
    build_s03_why_fail()
    build_s04_four_steps()
    build_s05_dfa_intro()
    build_s06_dfa_states()
    build_s07_dfa_diagram()
    build_s08_nxt_matrix()
    build_s09_act_matrix()
    build_s10_dfa_trace()
    build_s11_dfa_code_1()
    build_s12_dfa_code_2()
    build_s13_dfa_code_3()
    build_s14_dfa_code_4()
    build_s15_dfa_code_5()
    build_s16_dfa_verify()
