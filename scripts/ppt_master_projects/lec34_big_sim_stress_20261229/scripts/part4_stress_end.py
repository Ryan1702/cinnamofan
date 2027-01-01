"""Part 4 (Slides 40-51): Stress Testing, freopen, Exam Debug Tables, Pitfalls & Summary."""

from __future__ import annotations

import cinnamo_svg as C
import common as M


def build_s40_st_intro() -> None:
    s = M.base_content(40, "04 · 考场对拍", "对拍是什么：用暴力替评测机找错")
    with s.group("sti-l", bounds=C.Rect(64, 150, 560, 416)) as g:
        C.add_card_in(g, 64, 150, 560, 416, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 172, 516, "?", "考场为什么只有样例远远不够", tone="sky", r=18, title_size=21.5)
        C.add_bullets_in(g, 88, 226, 512, [
            "赛题样例往往**刻意温和**：无重边、无自环、无负数、无极端边界。",
            "OI 赛制（NOIP / CSP）提交后**看不到评测结果**，错一个边界直接 100 → 20 分！",
            "人眼静态读自己代码有「思维盲区」——你以为对的地方正是 bug 所在地。",
        ], size=18.5, bullet_color=C.PRIMARY, line_h=27.5, space_after=14.0)

    with s.group("sti-r", bounds=C.Rect(656, 150, 560, 416)) as g:
        C.add_card_in(g, 656, 150, 560, 416, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_badge_title_row_in(g, 678, 172, 516, "√", "对拍的黄金等价原理", tone="mint", r=18, title_size=21.5)
        C.add_bullets_in(g, 680, 226, 512, [
            "**暴力程序 `brute.cpp`**：`n <= 10` 时稳过，写法极简单、肉眼可证 100% 正确。",
            "**正解程序 `sol.cpp`**：速度快，但优化复杂、易藏边界 bug。",
            "**同源比较**：每秒自动生成几百组随机小数据，一旦输出不同就当场抓出最小反例！",
        ], size=18.5, bullet_color=C.TONES["mint"]["strong"], line_h=27.5, space_after=14.0, code_color=C.TONES["mint"]["text"])

    C.add_callout(s, "sti-tip", 64, 588, 1152, 60, "赛场 ROI 之王：只要题目有 10-30 分暴力分，**顺手写完暴力并用来对拍，几乎必拿满分！**", tone="amber", size=18.5)
    M.save_slide(s, 40, "st_intro")


def build_s41_st_flow() -> None:
    s = M.base_content(41, "04 · 自动化闭环", "对拍四件套闭环自动化流程图")
    with s.group("stf-bg", bounds=C.Rect(64, 144, 1152, 428)) as g:
        C.add_card_in(g, 64, 144, 1152, 428, tone="white", radius=16)
        C.add_rich_text_in(g, 88, 162, 1104, "`check.sh` 驱动整个自动化测试环：**绿灯自动进入下一轮，红灯立刻冻结现场打印反例**", size=17.5, color=C.TEXT_SUB)

        # Nodes arranged cleanly across canvas
        C.add_flow_node_in(g, 92, 278, 178, 92, "gen.cpp", subtitle="随机造合法数据", tone="violet", title_size=20.0, sub_size=16.0)
        C.add_flow_node_in(g, 330, 290, 116, 68, "in.txt", subtitle="同一份输入", tone="slate", title_size=18.5, sub_size=16.0)
        C.add_flow_node_in(g, 514, 210, 188, 86, "brute.cpp", subtitle="慢但绝对正确", tone="mint", title_size=20.0, sub_size=16.0)
        C.add_flow_node_in(g, 514, 356, 188, 86, "sol.cpp", subtitle="待测优化正解", tone="sky", title_size=20.0, sub_size=16.0)
        C.add_flow_node_in(g, 766, 218, 122, 68, "ans.txt", subtitle="标准答案", tone="mint", title_size=18.5, sub_size=16.0)
        C.add_flow_node_in(g, 766, 364, 122, 68, "out.txt", subtitle="待测输出", tone="sky", title_size=18.5, sub_size=16.0)
        C.add_flow_node_in(g, 954, 272, 188, 102, "diff -bB", subtitle="忽略尾空/空行", tone="amber", title_size=21.0, sub_size=16.0)

        # Arrows (clean routing, zero overlap!)
        C.add_arrow_in(g, 274, 324, 324, 324, color=C.TONES["violet"]["strong"], width=2.5)
        # Fork in.txt -> brute / sol
        g.path("M 446 324 L 478 324 L 478 253 L 508 253", fill="none", stroke=C.TONES["mint"]["strong"], stroke_width=2.5, marker_end="arrow", marker_size="med")
        g.path("M 446 324 L 478 324 L 478 399 L 508 399", fill="none", stroke=C.PRIMARY, stroke_width=2.5, marker_end="arrow", marker_size="med")
        # brute/sol -> ans/out
        C.add_arrow_in(g, 706, 253, 760, 253, color=C.TONES["mint"]["strong"], width=2.5)
        C.add_arrow_in(g, 706, 399, 760, 399, color=C.PRIMARY, width=2.5)
        # Merge ans/out -> diff
        g.path("M 888 253 L 922 253 L 922 308 L 948 308", fill="none", stroke=C.TONES["mint"]["strong"], stroke_width=2.5, marker_end="arrow", marker_size="med")
        g.path("M 888 399 L 922 399 L 922 338 L 948 338", fill="none", stroke=C.PRIMARY, stroke_width=2.5, marker_end="arrow", marker_size="med")

        # Loop-back path for AC (green track along bottom)
        g.path(
            "M 1048 378 L 1048 506 Q 1048 524 1030 524 L 199 524 Q 181 524 181 506 L 181 376",
            fill="none", stroke=C.TONES["mint"]["strong"], stroke_width=2.5, dash="7,4", marker_end="arrow", marker_size="med",
        )
        M.pill_in(g, 616, 524, "AC（输出一致）→ 自动进入下一轮 t++", w=340, h=28, tone="mint", size=16.0)

        # WA stop branch going UP
        C.add_arrow_in(g, 1048, 268, 1048, 212, color=C.TONES["pink"]["strong"], width=2.6)
        M.pill_in(g, 1048, 186, "WA：立刻打印反例并 exit 1", w=260, h=30, tone="pink", size=16.0)

    C.add_callout(s, "stf-tip", 64, 590, 1152, 58, "macOS / Linux 通用技巧：用 **`diff -bB`** 替代 GNU 专属的 `diff -Z`，两者都可忽略行尾空格与空行！", tone="sky", size=18.0)
    M.save_slide(s, 41, "st_flow")


def build_s42_st_tiers() -> None:
    s = M.base_content(42, "04 · 分层造数据", "三层数据金字塔：精准捕获隐蔽 bug")
    tiers = [
        ("第 1 层 · 极限边界（手工必写）", "n = 1、全 0、全负数、最大答案 10^{18}、空串、单斜杠 EOF", "pink", 660.0),
        ("第 2 层 · 退化结构（专门卡优化）", "一条链、菊花图、全相等数组、重边自环、完全图、卡快排有序序列", "amber", 860.0),
        ("第 3 层 · 随机中小规模（抓逻辑漏网）", "n 在 [2, 10] 高频跑 1000+ 组，反例短小到 5 秒内人眼手推定位！", "mint", 1060.0),
    ]
    y0, h, gap = 160.0, 112.0, 26.0
    for i, (head, desc, tone, tw) in enumerate(tiers):
        cx = 64.0 + (1152.0 - tw) / 2.0
        cy = y0 + i * (h + gap)
        with s.group(f"tier-{i}", bounds=C.Rect(cx, cy, tw, h)) as g:
            C.add_card_in(g, cx, cy, tw, h, tone=tone, radius=16, accent_top=C.TONES[tone]["strong"], border_w=1.8)
            C.add_rich_text_in(g, cx + 28, cy + 18, tw - 56, head, size=20.5, bold=True, color=C.TONES[tone]["text"], align="center")
            C.add_rich_text_in(g, cx + 28, cy + 62, tw - 56, desc, size=17.5, color=C.TEXT, align="center", code_color=C.TONES[tone]["text"])

    C.add_callout(s, "tier-tip", 64, 578, 1152, 72,
        "黄金原则：**小数据找 WA，大数据测 TLE / 爆 int！**\n"
        "先在 `n <= 10` 抓出最小反例修完逻辑，再把 `gen.cpp` 改成 `n = 10^{5}` 测 `time ./sol` 与溢出！",
        tone="sky", size=18.0,
    )
    M.save_slide(s, 42, "st_tiers")


def build_s43_st_rng() -> None:
    s = M.base_content(43, "04 · 随机工程", "mt19937 与均匀分布：告别撞种子")
    with s.group("rng-l", bounds=C.Rect(64, 150, 560, 414)) as g:
        C.add_card_in(g, 64, 150, 560, 414, tone="pink", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_badge_title_row_in(g, 86, 172, 516, "×", "老式 rand() + srand(time(0)) 三宗罪", tone="pink", r=18, title_size=21.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "**秒级撞种子**：`time(0)` 粒度是 **1 秒**！对拍脚本 1 秒跑 200 次全生成同一份数据。",
            "**值域残缺**：Windows 下 `RAND_MAX = 32767`，造不出 `10^{9}` 大数。",
            "**取模偏斜**：`rand() % k` 低位分布极不均匀，大区间偏斜严重。",
        ], size=18.5, bullet_color=C.TONES["pink"]["strong"], line_h=27.5, space_after=14.0, code_color=C.TONES["pink"]["text"])

    with s.group("rng-r", bounds=C.Rect(656, 150, 560, 414)) as g:
        C.add_card_in(g, 656, 150, 560, 414, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_badge_title_row_in(g, 678, 172, 516, "√", "现代 C++17 标准模板（必背 2 行）", tone="mint", r=18, title_size=21.0)
        C.add_code_box_in(g, 678, 232, 516, [
            "mt19937_64 rng(chrono::steady_clock::",
            "    now().time_since_epoch().count());",
            "ll randInt(ll l, ll r)",
            "{",
            "    uniform_int_distribution<ll> d(l, r);",
            "    return d(rng);",
            "}",
        ], title="rng_snippet.cpp", size_px=16.5, line_h_px=25.0, head_h=30.0, pad_y=8.0, show_ln=False)
        C.add_bullets_in(g, 680, 464, 512, [
            "**纳秒级种子**：`steady_clock` 绝不连撞！",
            "**原生 64 位**：直接均匀生成 `[-10^{18}, 10^{18}]`。",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], line_h=25.0, space_after=8.0)

    C.add_callout(s, "rng-tip", 64, 586, 1152, 62, "提示：也可把 `uniform_int_distribution` 写成 `randInt(l, r)`，随时随地闭区间 `[l, r]` 等概率抽样！", tone="sky", size=18.0)
    M.save_slide(s, 43, "st_rng")


def build_s44_st_tree() -> None:
    s = M.base_content(44, "04 · 图与树生成", "一行 fa = randInt(1, i - 1) 造合法树")
    with s.group("tr-l", bounds=C.Rect(64, 146, 620, 424)) as g:
        C.add_card_in(g, 64, 146, 620, 424, tone="white", radius=16)
        C.add_chip_in(g, 86, 164, 290, 32, "实测样例：n = 7 随机加权树", tone="sky", size=16.0)
        # Edges from real gen.cpp output: (1-2:44, 1-3:34, 1-4:40, 4-5:3, 1-6:8, 2-7:42)
        nodes = {
            1: (374, 238, "sky"),
            2: (190, 358, "mint"),
            3: (314, 358, "mint"),
            4: (438, 358, "mint"),
            6: (562, 358, "mint"),
            7: (190, 492, "amber"),
            5: (438, 492, "amber"),
        }
        edges = [(1, 2, "44"), (1, 3, "34"), (1, 4, "40"), (1, 6, "8"), (2, 7, "42"), (4, 5, "3")]
        r = 25.0
        for u, v, w in edges:
            mx, my = M.rim_line(g, nodes[u][0], nodes[u][1], r, nodes[v][0], nodes[v][1], r, color=C.PRIMARY, width=2.2, arrow=False)
            offsets = {(1, 2): (-48, -14), (1, 3): (-42, 18), (1, 4): (42, 18), (1, 6): (48, -14), (2, 7): (34, 0), (4, 5): (34, 0)}
            ox, oy = offsets.get((u, v), (30, 0))
            M.pill_in(g, mx + ox, my + oy, w, w=42, h=26, tone="white", border=C.CARD_BORDER, text_color=C.PRIMARY_DARK, size=16.0)
        for id_, (cx, cy, tone) in nodes.items():
            C.add_graph_node_in(g, cx, cy, r, str(id_), tone=tone, size=19.0)

    with s.group("tr-r", bounds=C.Rect(708, 146, 508, 424)) as g:
        C.add_card_in(g, 708, 146, 508, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_badge_title_row_in(g, 730, 168, 464, "√", "为什么 100% 是合法无环连通树？", tone="mint", r=17, title_size=20.0)
        C.add_bullets_in(g, 730, 222, 462, [
            "**边数恰为 n - 1**：每个点 `i` 在 `[2, n]` 只连一条父边。",
            "**天然无环**：所有父边都满足 `fa < i`，形成严格 DAG 拓扑序，绝不可能成环！",
            "**天然连通**：归纳法可证每个新点都接到已有连通块 `{1..i-1}`。",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], line_h=26.0, space_after=11.0)
        g.rect(730, 412, 464, 1.2, fill=C.LINE, stroke="none")
        C.add_rich_text_in(g, 730, 426, 464, "退化变种（卡树上倍增/DFS 栈！）", size=17.5, bold=True, color=C.TONES["pink"]["text"])
        C.add_rich_text_in(g, 730, 460, 464,
            "• **链**：`fa = i - 1`（最大深度 `n`）\n"
            "• **菊花**：`fa = 1`（最大度数 `n - 1`）\n"
            "• **随机打乱**：`shuffle` 编号隐藏大小序！",
            size=16.5, color=C.TEXT, leading=1.42,
        )

    C.add_callout(s, "tr-tip", 64, 590, 1152, 58, "需要随机一般图？先造一棵 `n - 1` 条边的生成树保连通，再随机补加 `m - (n - 1)` 条边！", tone="sky", size=18.0)
    M.save_slide(s, 44, "st_tree")


def build_s45_st_gen() -> None:
    s = M.base_content(45, "04 · 对拍代码", "数据生成器 gen.cpp 完整源码")
    C.add_code_box(
        s, "gen-top", 64, 144, 1152, M.GEN_CODE[0:9],
        title="gen.cpp (L1-L9 · 随机引擎)", hl_lines=[4, 7],
        size_px=17.0, line_h_px=23.5, head_h=30.0, pad_y=8.0, start_ln=1,
    )
    C.add_code_box(
        s, "gen-l", 64, 408, 512, M.GEN_CODE[9:20],
        title="gen.cpp (L10-L20 · 数组)", hl_lines=[14, 18],
        size_px=17.0, line_h_px=20.0, head_h=28.0, pad_y=6.0, start_ln=10,
    )
    C.add_code_box(
        s, "gen-r", 600, 408, 616, M.GEN_CODE[20:28],
        title="gen.cpp (L21-L28 · 随机树)", hl_lines=[23, 24],
        size_px=17.0, line_h_px=22.0, head_h=28.0, pad_y=6.0, start_ln=21,
    )
    M.save_slide(s, 45, "st_gen")


def build_s46_st_check() -> None:
    s = M.base_content(46, "04 · 对拍脚本", "check.sh 脚本与 WA 现场捕获实录")
    C.add_code_box(
        s, "chk-sh", 64, 146, 650, M.CHECK_SH[1:],
        title="check.sh (bash · macOS/Linux 通用)", hl_lines=[5, 6, 7, 8, 13],
        size_px=16.5, line_h_px=22.5, head_h=32.0, pad_y=8.0, start_ln=2,
    )
    with s.group("chk-demo", bounds=C.Rect(738, 146, 478, 422)) as g:
        C.add_card_in(g, 738, 146, 478, 422, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_badge_title_row_in(g, 760, 166, 434, "!", "实测捕获 WA 终端输出", tone="pink", r=17, title_size=20.0)
        C.add_code_box_in(g, 758, 216, 438, [
            "AC #1",
            "WA on test #2!",
            "--- Input ---",
            "7",
            "11 -7 3 18 15 -1 2",
            "--- Expected ---",
            "41",
            "--- Got ---",
            "49",
        ], title="terminal", hl_lines=[2, 7, 9], size_px=16.5, line_h_px=24.0, head_h=30.0, pad_y=8.0, show_ln=False)
        C.add_rich_text_in(g, 760, 488, 434,
            "故意在 `sol.cpp` 里漏加负数（只加 `x > 0`）：\n"
            "仅运行 **0.02 秒** 就精准抓住第 2 组最小反例！",
            size=16.5, color=C.TEXT_SUB, leading=1.38,
        )
    C.add_callout(s, "chk-tip", 64, 594, 1152, 56, "Windows CMD 替代写法：`fc ans.txt out.txt`；若提示 `diff: invalid option -- Z`，改用 **`diff -bB`**！", tone="amber", size=18.0)
    M.save_slide(s, 46, "st_check")


def build_s47_freopen() -> None:
    s = M.base_content(47, "04 · 考场规范", "freopen 标准文件 I/O 与考场目录")
    with s.group("fr-l", bounds=C.Rect(64, 150, 560, 416)) as g:
        C.add_card_in(g, 64, 150, 560, 416, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 170, 516, "1", "NOIP / CSP 标准提交目录树", tone="sky", r=17, title_size=21.0)
        C.add_code_box_in(g, 86, 224, 516, [
            "GD-00123/            # 准考证号目录",
            "  julian/            # 小写题目英文名",
            "    julian.cpp       # 源码同目录同名",
            "  zoo/",
            "    zoo.cpp",
            "  call/",
            "    call.cpp",
        ], title="exam_dir", hl_lines=[3], size_px=17.0, line_h_px=26.5, head_h=30.0, pad_y=10.0, show_ln=False)
        C.add_rich_text_in(g, 86, 472, 516,
            "• 目录名与 `.cpp` 文件名**严格全小写**，绝不加空格或中文。\n"
            "• 赛前 10 分钟清空 `in.txt`/`gen.cpp` 等临时文件。",
            size=16.5, color=C.TEXT_SUB, leading=1.42,
        )

    with s.group("fr-r", bounds=C.Rect(656, 150, 560, 416)) as g:
        C.add_card_in(g, 656, 150, 560, 416, tone="amber", radius=16, accent_left=C.TONES["amber"]["strong"])
        C.add_badge_title_row_in(g, 678, 170, 516, "2", "freopen 必查两行黄金模板", tone="amber", r=17, title_size=21.0)
        C.add_code_box_in(g, 678, 224, 516, [
            "int main()",
            "{",
            "    freopen(\"julian.in\", \"r\", stdin);",
            "    freopen(\"julian.out\", \"w\", stdout);",
            "    ios::sync_with_stdio(false);",
            "    cin.tie(0);",
            "    ...",
            "    return 0;",
            "}",
        ], title="freopen.cpp", hl_lines=[3, 4], size_px=16.5, line_h_px=24.0, head_h=30.0, pad_y=8.0, show_ln=False)
        C.add_rich_text_in(g, 678, 492, 516,
            "• **提交前必查**：文件后缀 `.in` / `.out` 是否拼错？\n"
            "• 洛谷 / CF 等在线 OJ 提交前，记得**注释或删除**这两行！",
            size=16.5, color=C.TEXT, leading=1.38,
        )

    C.add_callout(s, "fr-tip", 64, 588, 1152, 60, "每年都有高分选手因**交了带 `julian2.in` 的调试版或忘删 `cout << \"debug\"`** 直接爆零！", tone="pink", size=18.5)
    M.save_slide(s, 47, "freopen")


def build_s48_debug_1() -> None:
    s = M.base_content(48, "04 · 排坑手册", "十大考场排坑表 (1/2)：I/O 与数据类")
    with s.group("dbg1", bounds=C.Rect(64, 148, 1152, 416)) as g:
        C.add_card_in(g, 64, 148, 1152, 416, tone="white", radius=16)
        C.add_table_in(
            g, 84, 166, 1112, 380,
            ["#", "高频致命错误", "典型翻车现象", "一招根治方案"],
            [
                ["1", "解绑同步后混用 `cin` 与 `scanf`", "输出乱序或读不到数", "全文统一只用一套 I/O"],
                ["2", "用 `endl` 刷 `10^{5}` 行输出", "算法对却莫名 TLE", "换行一律改用 `'\\n'`"],
                ["3", "中继/乘积漏开 `long long`", "小样例全对，大数据变负数", "先估最大值，`10^{9}×10^{9}` 必用 `ll`"],
                ["4", "多测反复 `memset` 大数组", "`T = 10^{5}` 直接超时", "只循环清空 `0..tot` 或 `1..n`"],
                ["5", "读字符/整行时吃进残留 `'\\n'`", "第一组字符串读成空串", "`cin.get(c)` 或 `cin >> ws` 清理"],
            ],
            [64, 336, 336, 376], header_size=18.5, cell_size=17.0,
            aligns=["center", "start", "start", "start"],
            row_tones=[None, "amber", "pink", "sky", "mint"], head_h=50,
        )
    C.add_callout(s, "dbg1-tip", 64, 586, 1152, 62, "排坑口诀（上）：**一套 I/O 管到底，换行全用 `'\\n'`，乘积先估 `ll`，多测只清用量！**", tone="sky", size=18.5)
    M.save_slide(s, 48, "debug_1")


def build_s49_debug_2() -> None:
    s = M.base_content(49, "04 · 排坑手册", "十大考场排坑表 (2/2)：逻辑与提交类")
    with s.group("dbg2", bounds=C.Rect(64, 148, 1152, 416)) as g:
        C.add_card_in(g, 64, 148, 1152, 416, tone="white", radius=16)
        C.add_table_in(
            g, 84, 166, 1112, 380,
            ["#", "高频致命错误", "典型翻车现象", "一招根治方案"],
            [
                ["6", "数组越界 / 未留 `+5` 缓冲", "本地 AC，评测机 RE / WA", "全局开 `Maxn + 5`，编译加 `-fsanitize=address`"],
                ["7", "全局变量与 `std` 重名", "编译 CE：`reference is ambiguous`", "禁用 `find/next/y1/hash`"],
                ["8", "忘删调试 `cout` / `cerr`", "输出多一行，全题爆零", "交卷前 grep `cout`/`debug`"],
                ["9", "`freopen` 拼错或忘恢复", "文件找不到，直接 0 分", "用赛题自带样例文件实测一次"],
                ["10", "函数忘记写 `return` 返回值", "开 `-O2` 行为完全随机", "本地永远开 **`-Wall -Wextra -Werror`**"],
            ],
            [64, 336, 336, 376], header_size=18.5, cell_size=17.0,
            aligns=["center", "start", "start", "start"],
            row_tones=["pink", None, "amber", "violet", "mint"], head_h=50,
        )
    C.add_callout(s, "dbg2-tip", 64, 586, 1152, 62, "排坑口诀（下）：**编译必挂 `-Wall -Wextra -Werror`，提交前必须用真实文件重跑一遍样例！**", tone="mint", size=18.5)
    M.save_slide(s, 49, "debug_2")


def build_s50_pitfalls() -> None:
    s = M.base_content(50, "05 · 避坑指南", "四大高频翻车点与自检口诀")
    rows = [
        ("1", "巨型 if-else 漏状态", "pink", [
            ("触发原因", "多个布尔标记\n隐式交叉耦合", "slate"),
            ("错误写法", "`if (c == '*')`\n写在 `if (inStr)` 前", "pink"),
            ("正确写法", "`enum State` +\n`nxt[st][k]` 查表", "mint"),
            ("自检口诀", "超过 3 个 flag\n立刻改画状态图", "amber"),
        ]),
        ("2", "儒略日漏 0 年 / 10 天", "amber", [
            ("触发原因", "硬套公元 0 年或\n1582 年未跳 10 天", "slate"),
            ("错误写法", "`1 BC → 0 AD` 或\n`10/4` 后接 `10/5`", "pink"),
            ("正确写法", "天文年 `1 - y` +\n虚拟 `1200` 年对齐", "mint"),
            ("自检口诀", "写完必测 5 锚点\n`0 / 1721424 / ...`", "amber"),
        ]),
        ("3", "随机对拍反复撞种子", "violet", [
            ("触发原因", "1 秒内多次启动\n`./gen` 取相同时间", "slate"),
            ("错误写法", "`srand(time(0))`\n配 `rand() % k`", "pink"),
            ("正确写法", "`mt19937_64` +\n`steady_clock`", "mint"),
            ("自检口诀", "纳秒种子防撞车\n闭区间均匀抽样", "amber"),
        ]),
        ("4", "freopen 与调试残留", "sky", [
            ("触发原因", "交卷前仓促改名\n或忘记清理测试输出", "slate"),
            ("错误写法", "留着 `debug` 输出\n或混用 `cin`/`scanf`", "pink"),
            ("正确写法", "同目录同名 `.in/.out`\n统一单套 I/O", "mint"),
            ("自检口诀", "最后 10 分钟停码\n专查文件与 `-Werror`", "amber"),
        ]),
    ]
    def draw_pf_row(g, x: float, y: float, w: float, h: float, num: str, title: str, cols, badge_tone: str) -> None:
        C.add_card_in(g, x, y, w, h, tone="white", radius=13, accent_left=C.TONES[badge_tone]["strong"], border_w=1.3)
        C.add_badge_title_row_in(g, x + 16, y + 6, w - 32, num, title, tone=badge_tone, r=14, num_size=16.0, title_size=19.5)
        band_y = y + 40.0
        band_h = h - 48.0
        gap_c = 12.0
        cw = (w - 32.0 - gap_c * 3.0) / 4.0
        cx = x + 16.0
        for head, body, tone in cols:
            tn = C.TONES[tone]
            g.rect(cx, band_y, cw, band_h, rx=9, fill=tn["fill"], stroke=tn["border"], stroke_width=1.2)
            g.rect(cx + 5, band_y, cw - 10, 24.0, fill=tn["border"], stroke="none")
            g.text(cx + cw / 2.0, band_y, cw - 10, spans=C.parse_spans(head, size=16.0, color=tn["text"], bold=True), size=16.0, leading=1.0, valign="middle", box_h=24.0, align="center")
            g.text(cx + cw / 2.0, band_y + 26.0, cw - 16, spans=C.parse_spans(body, size=16.0, color=C.TEXT, code_color=tn["text"]), size=16.0, leading=1.20, valign="middle", box_h=band_h - 28.0, align="center")
            cx += cw + gap_c

    y0, rh, gap = 138.0, 126.0, 8.0
    for i, (num, title, tone, cols) in enumerate(rows):
        with s.group(f"pf-{i}", bounds=C.Rect(64, y0 + i * (rh + gap), 1152, rh)) as g:
            draw_pf_row(g, 64, y0 + i * (rh + gap), 1152, rh, num, title, cols, tone)
    M.save_slide(s, 50, "pitfalls")


def build_s51_summary() -> None:
    s = M.base_content(51, "05 · 总结与行动", "总结与赛前工程化实战清单")
    # Top 4 module recap strip
    recaps = [
        ("DFA 表驱动", "`nxt[st][k]` + `act[st][k]`\n状态互斥、O(n) 零漏网", "sky"),
        ("递归下降", "三层 BNF 对应三函数\n调用栈天然管括号与负号", "mint"),
        ("周期跳跃", "1461 / 146097 双表\n虚拟 1200 对齐 O(1) 秒杀", "amber"),
        ("自动化对拍", "`gen + brute + sol + diff`\n小数据抓 WA，大数据卡 TLE", "pink"),
    ]
    cw, gap = 273.0, 20.0
    for i, (t, d, tone) in enumerate(recaps):
        cx = 64.0 + i * (cw + gap)
        with s.group(f"sum-c-{i}", bounds=C.Rect(cx, 150, cw, 140)) as g:
            C.add_card_in(g, cx, 150, cw, 140, tone=tone, radius=14, accent_top=C.TONES[tone]["strong"])
            C.add_rich_text_in(g, cx + 18, 170, cw - 36, t, size=20.0, bold=True, color=C.TONES[tone]["text"], align="center")
            C.add_rich_text_in(g, cx + 18, 210, cw - 36, d, size=16.5, color=C.TEXT, align="center", leading=1.38, code_color=C.TONES[tone]["text"])

    # Bottom 2 cards: Practice assignments + Exam final 10-min checklist
    with s.group("sum-bot-l", bounds=C.Rect(64, 314, 560, 256)) as g:
        C.add_card_in(g, 64, 314, 560, 256, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, 334, 516, "√", "课后三道必刷练手题", tone="sky", r=17, title_size=21.0)
        C.add_bullets_in(g, 88, 386, 512, [
            "**洛谷 P7075**《儒略日》：亲手默写 1461 / 146097 双表并通过 100 分。",
            "**扩展注释过滤机**：加入 `CHR` 与 `CHR_ESC` 两态支持 `'/'` 与 `'\\''`。",
            "**扩展表达式求值**：加入右结合 `parsePow()` 支持 `2 ^ 3 ^ 2 = 512`。",
        ], size=17.5, bullet_color=C.PRIMARY, line_h=26.0, space_after=11.0)

    with s.group("sum-bot-r", bounds=C.Rect(656, 314, 560, 256)) as g:
        C.add_card_in(g, 656, 314, 560, 256, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_badge_title_row_in(g, 678, 334, 516, "!", "蓝桥杯 / GPLT / NOIP 赛前清单", tone="mint", r=17, title_size=21.0)
        C.add_bullets_in(g, 680, 386, 512, [
            "开考前先敲好 **`gen.cpp` 与 `check.sh`** 脚手架（2 分钟搞定）。",
            "每写完一个模块先单测 3 组边界，不要攒到最后一起调试。",
            "停码前 10 分钟逐题核对：**`-Werror`、文件名、`freopen`、删 debug**。",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], line_h=26.0, space_after=11.0, code_color=C.TONES["mint"]["text"])

    C.add_callout(s, "sum-tip", 64, 590, 1152, 58, "下一讲预告（第 35 讲）：**三分法、0/1 分数规划与实数二分精度实战** —— 敬请期待！", tone="violet", size=18.5)
    M.save_slide(s, 51, "summary")


def build_part4() -> None:
    build_s40_st_intro()
    build_s41_st_flow()
    build_s42_st_tiers()
    build_s43_st_rng()
    build_s44_st_tree()
    build_s45_st_gen()
    build_s46_st_check()
    build_s47_freopen()
    build_s48_debug_1()
    build_s49_debug_2()
    build_s50_pitfalls()
    build_s51_summary()
