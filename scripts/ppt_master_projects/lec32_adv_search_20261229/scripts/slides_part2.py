"""Slides 16-30 for Lecture 32: Bi-BFS (P1379), IDDFS, A* & IDA* theory."""

from common_lec32 import (
    C, OUT, P1379_CODE, PROJ, TOTAL, FOOTER_LABEL,
    code_slide_split, draw_board_3x3,
)


def slide_17_bibfs_smallq():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 双向 BFS", "为什么必须“小队列优先扩展”？")
    with s.group("sq-l", bounds=C.Rect(64, 154, 564, 412)) as g:
        C.add_card_in(g, 64, 154, 564, 412, tone="white", radius=16, accent_top="#E86CA0")
        g.text(346, 174, 480, spans=C.parse_spans("反面示范：机械交替（一边大到炸）", size=20.5, color="#BE2E6B", bold=True), size=20.5, leading=1.0, valign="middle", box_h=30, align="center")
        # Huge left blob vs tiny right blob
        g.circle(260, 356, 114, fill="#FDF0F6", stroke="#E86CA0", stroke_width=2.0, dash="5,4")
        C.add_graph_node_in(g, 260, 356, 20, "S", tone="pink", size=18)
        g.text(260, 404, 160, spans=C.parse_spans("|qa| = 5000", size=17.0, color="#BE2E6B", bold=True), size=17.0, leading=1.0, align="center")
        g.circle(492, 356, 36, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=2.0)
        C.add_graph_node_in(g, 492, 356, 18, "T", tone="sky", size=17)
        g.text(492, 410, 120, spans=C.parse_spans("|qb| = 8", size=17.0, color=C.PRIMARY_DARK, bold=True), size=17.0, leading=1.0, align="center")
        g.text(346, 512, 490, spans=C.parse_spans("继续扩 `qa` 会瞬间多生成上万个状态，\n**退化回单向 BFS！**", size=18.0, color="#BE2E6B"), size=18.0, leading=1.35, align="center")

    with s.group("sq-r", bounds=C.Rect(652, 154, 564, 412)) as g:
        C.add_card_in(g, 652, 154, 564, 412, tone="white", radius=16, accent_top="#10B981")
        g.text(934, 174, 480, spans=C.parse_spans("正确策略：始终扩 `size()` 更小的一侧", size=20.5, color="#047857", bold=True), size=20.5, leading=1.0, valign="middle", box_h=30, align="center")
        g.circle(858, 356, 68, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=2.2)
        g.circle(1010, 356, 68, fill="#ECFDF5", stroke="#10B981", stroke_width=2.2)
        C.add_graph_node_in(g, 818, 356, 20, "S", tone="sky", size=18)
        C.add_graph_node_in(g, 1050, 356, 20, "T", tone="mint", size=18)
        C.add_chip_in(g, 868, 438, 132, 34, "两边规模均衡", tone="mint", size=16.0)
        g.text(934, 512, 490, spans=C.parse_spans("分支稀疏的一端主动加速前进，\n**把两团状态球压到面积之和最小！**", size=18.0, color="#047857"), size=18.0, leading=1.35, align="center")

    C.add_callout(s, "sq-co", 64, 592, 1152, 58, "代码铁律：每次循环判断 `if (qa.size() <= qb.size()) expand(qa, 1); else expand(qb, 2);`", tone="sky", size=19.0)
    C.add_footer(s, 17, TOTAL, FOOTER_LABEL)
    s.save(OUT / "17_bibfs_smallq.svg", force=True)


def slide_18_bibfs_layer():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 双向 BFS", "隐藏陷阱：为什么一定要“按整层”扩展？")
    with s.group("lay-top", bounds=C.Rect(64, 154, 1152, 240)) as g:
        C.add_card_in(g, 64, 154, 1152, 240, tone="white", radius=16, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 90, 170, 1060, "!", "如果每次只弹“单个点”：可能跨层撞上非最短解！", tone="pink", r=17, title_size=21.5)
        # Visual timeline of queue mixing depths
        g.text(100, 232, 190, spans=C.parse_spans("队列 `qa` 混合深度：", size=17.5, color=C.TEXT_SUB, bold=True), size=17.5, leading=1.0, valign="middle", box_h=44, align="start")
        C.add_array_strip_in(g, 290, 232, ["d=1", "d=1", "d=2", "d=2"], cell_w=88, cell_h=44, gap=10, tones=["sky", "sky", "amber", "amber"], val_size=17.0)
        C.add_arrow_in(g, 686, 254, 740, 254, color="#E86CA0", width=2.4)
        C.add_chip_in(g, 750, 235, 420, 38, "若先撞到 `qb` 中 `d=2` 的新点 → 多算 +1!", tone="pink", size=16.5)
        C.add_rich_text_in(
            g, 100, 304, 1072,
            "当某队列同时混有 `d` 层与 `d + 1` 层的点时，仅弹出队头并立刻返回 `dis[u] + 1 + dis[v]`，\n可能忽略同层另一条更短的相遇路径，**在部分带对称边图中直接 WA！**",
            size=18.5, color=C.TEXT, leading=1.42,
        )
    with s.group("lay-bot", bounds=C.Rect(64, 418, 1152, 166)) as g:
        C.add_card_in(g, 64, 418, 1152, 166, tone="white", radius=16, accent_left="#10B981")
        C.add_badge_title_row_in(g, 90, 434, 1060, "√", "整层扩展铁律：`int sz = q.size(); while (sz--)`", tone="mint", r=17, title_size=21.5)
        C.add_bullets_in(g, 90, 484, 1060, [
            "扩展开始前，队列 `qa` 内**所有点**距离起点严格相等（均为 `d_{a}`），`qb` 内均严格等于 `d_{b}`。",
            "整层扩展生成的每个新点都在 `d_{a} + 1`，第一次撞见另一色（`vis[v] != side`）必为严格最短路 `d_{a} + d_{b} + 1`。",
        ], size=18.5, space_after=10.0, bullet_color="#10B981")
    C.add_callout(s, "lay-co", 64, 602, 1152, 50, "一句话总结：**小队列决定“扩哪一边”，整层扩展保证“首碰即最优”。**", tone="sky", size=19.0)
    C.add_footer(s, 18, TOTAL, FOOTER_LABEL)
    s.save(OUT / "18_bibfs_layer.svg", force=True)


def slide_19_p1379_prob():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题二 P1379", "洛谷 P1379《八数码难题》：3×3 棋盘与目标态")
    # Two crisp 3x3 boards with arrow between them
    with s.group("p1379-b", bounds=C.Rect(64, 154, 1152, 316)) as g:
        C.add_card_in(g, 64, 154, 1152, 316, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(280, 174, 240, spans=C.parse_spans("初始状态 `283104765`", size=20.0, color=C.PRIMARY_DARK, bold=True), size=20.0, leading=1.0, align="center")
        draw_board_3x3(g, 194, 214, "283104765", cell=58, gap=6, blank_tone="amber", val_size=24)

        C.add_arrow_in(g, 456, 308, 816, 308, color=C.PRIMARY, width=3.0)
        C.add_chip_in(g, 520, 260, 232, 38, "每次将 `0` 与相邻格交换", tone="sky", size=16.5)
        C.add_chip_in(g, 540, 326, 192, 36, "样例最少只需 4 步", tone="mint", size=16.5)

        g.text(1000, 174, 240, spans=C.parse_spans("目标状态 `123804765`", size=20.0, color="#047857", bold=True), size=20.0, leading=1.0, align="center")
        draw_board_3x3(g, 914, 214, "123804765", cell=58, gap=6, blank_tone="mint", hi_indices=[0, 1, 2, 3, 5, 6, 7, 8], hi_tone="sky", val_size=24)

        g.text(640, 424, 1080, spans=C.parse_spans("注意目标不是 `123456780`，而是**外圈顺时针螺旋 `123804765`、`0` 在正中央**！", size=18.5, color=C.TEXT_SUB), size=18.5, leading=1.0, align="center")

    with s.group("p1379-meta", bounds=C.Rect(64, 494, 1152, 154)) as g:
        C.add_card_in(g, 64, 494, 1152, 154, tone="white", radius=14, accent_left="#8B5CF6")
        C.add_badge_title_row_in(g, 90, 512, 1060, "析", "为什么这题是双向 BFS 的教科书级战场？", tone="violet", r=17, title_size=21.5)
        C.add_bullets_in(g, 90, 560, 1060, [
            "**总状态有限**：`9! = 362,880`，奇偶性决定仅一半可达（`181,440` 个状态），最远步数约 `31` 步。",
            "**起点与终点完全已知、每一步交换完全可逆** → 完美满足双向 BFS 全部前提条件！",
        ], size=18.5, space_after=8.0, bullet_color="#8B5CF6")
    C.add_footer(s, 19, TOTAL, FOOTER_LABEL)
    s.save(OUT / "19_p1379_prob.svg", force=True)


def slide_20_p1379_hash():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题二 P1379", "状态压缩与双色标记：9 字符字符串 + `unordered_map`")
    with s.group("h-top", bounds=C.Rect(64, 154, 1152, 260)) as g:
        C.add_card_in(g, 64, 154, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(92, 174, 500, spans=C.parse_spans("一维字符串与二维棋盘坐标的一一对应", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        draw_board_3x3(g, 110, 224, "283104765", cell=52, gap=5, blank_tone="amber", val_size=20, show_idx=True)
        C.add_arrow_in(g, 294, 306, 372, 306, color=C.PRIMARY, width=2.6)
        g.text(333, 272, 90, spans=C.parse_spans("展开", size=16.5, color=C.PRIMARY_DARK, bold=True), size=16.5, leading=1.0, align="center")
        # 1D array strip of the 9 chars
        C.add_array_strip_in(
            g, 384, 282, list("283104765"),
            cell_w=58, cell_h=48, gap=5,
            tones=["white", "white", "white", "white", "amber", "white", "white", "white", "white"],
            indices=[str(i) for i in range(9)],
            index_size=16.0, val_size=20.0,
        )
        C.add_callout_in(g, 384, 344, 578, 56, "`pos = u.find('0')` → `x = pos/3, y = pos%3`\n交换下标：`nx * 3 + ny`", tone="sky", size=16.5)
        g.text(1086, 276, 150, spans=C.parse_spans("样例中：\n`pos = 4`\n`→ (1, 1)`", size=17.5, color="#B45309", bold=True), size=17.5, leading=1.35, align="center")

    with s.group("h-bl", bounds=C.Rect(64, 438, 564, 206)) as g:
        C.add_card_in(g, 64, 438, 564, 206, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 456, 516, "1", "正向队列 `qa`（蓝标 `vis = 1`）", tone="sky", r=17, title_size=21.0)
        C.add_bullets_in(g, 88, 506, 512, [
            "初始存入起点 `st`，`vis[st] = 1, dis[st] = 0`。",
            "每次扩展 `v`：若未访问则染 `1`，`dis[v] = dis[u] + 1`。",
            "若撞上 `vis[v] == 2`，说明已从终点走来 → 立刻会合！",
        ], size=17.5, space_after=10.0)
    with s.group("h-br", bounds=C.Rect(652, 438, 564, 206)) as g:
        C.add_card_in(g, 652, 438, 564, 206, tone="white", radius=14, accent_left="#E86CA0")
        C.add_badge_title_row_in(g, 676, 456, 516, "2", "反向队列 `qb`（粉标 `vis = 2`）", tone="pink", r=17, title_size=21.0)
        C.add_bullets_in(g, 676, 506, 512, [
            "初始存入终点 `ed`，`vis[ed] = 2, dis[ed] = 0`。",
            "统一写成 `if (vis[v] != side)` 即可两向共用 `expand()`。",
            "相遇总步数 = **`dis[u] + 1 + dis[v]`**（含中间那 1 步）。",
        ], size=17.5, space_after=10.0, bullet_color="#E86CA0")
    C.add_footer(s, 20, TOTAL, FOOTER_LABEL)
    s.save(OUT / "20_p1379_hash.svg", force=True)


def slide_21_p1379_walk():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题二 P1379", "样例 4 步迎击演练：两军在 `023184765` 精准相遇")
    states = [
        ("283104765", "起点 d_{a}=0", "sky", "amber"),
        ("203184765", "正向 d_{a}=1", "sky", "amber"),
        ("023184765", "相遇点!", "mint", "mint"),
        ("123084765", "反向 d_{b}=1", "pink", "amber"),
        ("123804765", "终点 d_{b}=0", "pink", "mint"),
    ]
    with s.group("walk-card", bounds=C.Rect(64, 158, 1152, 344)) as g:
        C.add_card_in(g, 64, 158, 1152, 344, tone="white", radius=16, accent_top="#10B981")
        g.text(640, 182, 1080, spans=C.parse_spans("蓝色从左向右推进 · 粉色从右向左推进 · 绿色格为双向会合点", size=19.0, color=C.TEXT_SUB), size=19.0, leading=1.0, align="center")
        bx_list = [96.0, 326.0, 556.0, 786.0, 1016.0]
        for idx, (st_str, lbl, tone, btone) in enumerate(states):
            bx = bx_list[idx]
            C.add_chip_in(g, bx + 4, 224, 152, 34, lbl, tone=tone, size=16.5)
            draw_board_3x3(
                g, bx + 11, 276, st_str,
                cell=42, gap=4, blank_tone=btone,
                hi_indices=[0, 1, 2, 3, 4, 5, 6, 7, 8] if idx == 2 else None,
                hi_tone="mint", val_size=18.0,
            )
            g.text(bx + 80, 428, 160, spans=C.parse_spans(st_str, size=16.0, color=C.TONES[tone]["text"], bold=True, latin_font=C.F_CODE), size=16.0, leading=1.0, align="center")
            if idx < 2:
                C.add_arrow_in(g, bx + 158, 344, bx_list[idx + 1] + 2, 344, color=C.PRIMARY, width=2.8)
            elif idx >= 2 and idx < 4:
                C.add_arrow_in(g, bx_list[idx + 1] + 2, 344, bx + 158, 344, color="#E86CA0", width=2.8)
        g.text(640, 466, 1080, spans=C.parse_spans("相遇公式：正向 `203184765` (`d_{a} = 1`) 一步走到 `023184765` (`vis = 2, d_{b} = 2`) → 总步数 = `1 + 1 + 2` = **`4`**", size=17.5, color="#047857", bold=True), size=17.5, leading=1.0, align="center")

    with s.group("walk-l", bounds=C.Rect(64, 524, 564, 128)) as g:
        C.add_card_in(g, 64, 524, 564, 128, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 88, 548, 516, "左侧队列（`vis = 1`）：\n`0` 依次**上移** (`203184765`)、**左移** (`023184765`)。", size=18.5, color=C.TEXT, leading=1.45)
    with s.group("walk-r", bounds=C.Rect(652, 524, 564, 128)) as g:
        C.add_card_in(g, 652, 524, 564, 128, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 676, 548, 516, "右侧队列（`vis = 2`）：\n`0` 依次**左移** (`123084765`)、**上移** (`023184765`)。", size=18.5, color=C.TEXT, leading=1.45)
    C.add_footer(s, 21, TOTAL, FOOTER_LABEL)
    s.save(OUT / "21_p1379_walk.svg", force=True)


def slide_22_p1379_bench():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题二 P1379", "实测战绩：双向 BFS 到底比单向快了多少倍？")
    with s.group("bench-card", bounds=C.Rect(64, 154, 1152, 344)) as g:
        C.add_card_in(g, 64, 154, 1152, 344, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(92, 174, 900, spans=C.parse_spans("真实程序跑测 · 扩展状态数对比（测试串 `567408321`，最短距离 **30 步**）", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0)
        # Bar 1: Uni-BFS 181,363
        bx, bw_max = 264.0, 720.0
        g.text(248, 240, 170, spans=C.parse_spans("单向 BFS", size=19.5, color="#BE2E6B", bold=True), size=19.5, leading=1.0, valign="middle", box_h=44, align="end")
        g.rect(bx, 242, bw_max, 40, rx=10, fill="#E86CA0", stroke="none")
        g.text(bx + bw_max + 14, 240, 210, spans=C.parse_spans("181,363 个", size=19.0, color="#BE2E6B", bold=True), size=19.0, leading=1.0, valign="middle", box_h=44, align="start")
        g.text(bx, 288, 600, spans=C.parse_spans("几乎遍历了全部 `9! / 2 = 181,440` 个可达状态！", size=16.5, color=C.TEXT_SUB), size=16.5, leading=1.0)

        # Bar 2: Bi-BFS 9,837
        w_bi = max(38.0, bw_max * (9837 / 181363))
        g.text(248, 336, 170, spans=C.parse_spans("双向 BFS", size=19.5, color="#047857", bold=True), size=19.5, leading=1.0, valign="middle", box_h=44, align="end")
        g.rect(bx, 338, bw_max, 40, rx=10, fill="#ECFDF5", stroke="#A7F3D0", stroke_width=1.4)
        g.rect(bx, 338, w_bi, 40, rx=10, fill="#10B981", stroke="none")
        g.text(bx + w_bi + 14, 336, 320, spans=C.parse_spans("9,837 个  （提速 **18.4×**！）", size=19.0, color="#047857", bold=True), size=19.0, leading=1.0, valign="middle", box_h=44, align="start")
        g.text(bx, 384, 620, spans=C.parse_spans("访问哈希表仅 `15,330` 项，内存占用同步压缩 **11.8×**！", size=16.5, color=C.TEXT_SUB), size=16.5, leading=1.0)

        # Mini comparison row for sample 283104765
        g.rect(92, 424, 1096, 54, rx=10, fill="#F4F8FE", stroke="#DFECFB", stroke_width=1.2)
        g.text(640, 424, 1050, spans=C.parse_spans("官方样例 `283104765`（最短 4 步）：单向扩展 `22` 个（`vis = 38`） vs  双向扩展 **`9` 个（`vis = 22`）**", size=18.5, color=C.TEXT), size=18.5, leading=1.0, valign="middle", box_h=54, align="center")

    with s.group("bn-l", bounds=C.Rect(64, 522, 564, 130)) as g:
        C.add_card_in(g, 64, 522, 564, 130, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 538, 516, "1", "越深差距越恐怖", tone="sky", r=16, title_size=20.0)
        C.add_rich_text_in(g, 88, 582, 512, "8 数码本身状态空间较小，换成 15 数码或单词接龙，双向 BFS 能拉开**成千上万倍**。", size=17.5, color=C.TEXT_SUB, leading=1.38)
    with s.group("bn-r", bounds=C.Rect(652, 522, 564, 130)) as g:
        C.add_card_in(g, 652, 522, 564, 130, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 676, 538, 516, "!", "别忘了 `unordered_map` 常数", tone="amber", r=16, title_size=20.0)
        C.add_rich_text_in(g, 676, 582, 512, "字符串哈希简洁好写，极度卡常时可改用 **康托展开 + 数组** 将查表降到极致。", size=17.5, color=C.TEXT, leading=1.38)
    C.add_footer(s, 22, TOTAL, FOOTER_LABEL)
    s.save(OUT / "22_p1379_bench.svg", force=True)


def slide_23_p1379_code1():
    code_slide_split(
        "23_p1379_code1.svg", 23,
        "03 · 母题二 P1379",
        "P1379 完整 C++17 源码（1/5）：全局状态与 `expand` 入口",
        P1379_CODE[0:14],
        code_title="p1379_part1.cpp",
        start_ln=1, hl_lines=[3, 6, 8, 10],
        top_title="数据结构与双队列",
        top_bullets=[
            "`ed = \"123804765\"` 螺旋目标态",
            "`dis` 记距离，`vis` 记颜色 `1/2`",
            "`qa`、`qb` 分别存正反向当前层",
        ],
        bot_title="整层扩展",
        bot_bullets=[
            "第 10–11 行：先锁 `sz = q.size()`",
            "按层推进保证首次相遇即最短",
            "队首取出当前状态并立刻弹出",
        ],
        bot_tone="amber",
        line_h_px=26.0,
    )


def slide_24_p1379_code2():
    code_slide_split(
        "24_p1379_code2.svg", 24,
        "03 · 母题二 P1379",
        "P1379 完整 C++17 源码（2/5）：定位空格与合法交换",
        P1379_CODE[14:30],
        code_title="p1379_part2.cpp",
        start_ln=15, hl_lines=[15, 16, 21, 24, 27, 28],
        top_title="坐标还原与生成相邻棋盘",
        top_bullets=[
            "第 15–16 行：`pos / 3` 行，`pos % 3` 列",
            "第 21 行：越出 `3 × 3` 边界跳过",
            "第 23–24 行：拷贝 `u` 后交换两字符",
        ],
        bot_title="核心相遇判定",
        bot_bullets=[
            "`vis.count(v)` 避免意外插入 `0`",
            "第 27 行：异色相遇直接返回总步数",
            "同色已访问则跳过，防兜圈重复入队",
        ],
        bot_tone="mint",
        line_h_px=25.0,
    )


def slide_25_p1379_code3():
    code_slide_split(
        "25_p1379_code3.svg", 25,
        "03 · 母题二 P1379",
        "P1379 完整 C++17 源码（3/5）：入队更新与 `bfs` 起点",
        P1379_CODE[30:45],
        code_title="p1379_part3.cpp",
        start_ln=31, hl_lines=[31, 32, 40, 41, 44],
        top_title="新状态染色与入队",
        top_bullets=[
            "第 31–33 行：标记 `side` 并距离 `+1`",
            "`expand` 未相遇时统一返回 `-1`",
            "只扩当前层，保持波前整齐",
        ],
        bot_title="双向初始化细节",
        bot_bullets=[
            "第 40–41 行：特判 `st == ed` 返 `0`",
            "起点染 `1`、终点染 `2`，距离均为 `0`",
            "两个队列各自独立维护访问来源",
        ],
        bot_tone="sky",
        line_h_px=25.5,
    )


def slide_26_p1379_code4():
    code_slide_split(
        "26_p1379_code4.svg", 26,
        "03 · 母题二 P1379",
        "P1379 完整 C++17 源码（4/5）：小队优先与调度循环",
        P1379_CODE[45:59],
        code_title="p1379_part4.cpp",
        start_ln=46, hl_lines=[48, 51, 52, 54, 55],
        top_title="双队列结束条件",
        top_bullets=[
            "第 48 行：必须是 `&&` 而非 `||`！",
            "任意一侧为空说明两端不连通",
            "避免无解时继续空转浪费时间",
        ],
        bot_title="小队列优先调度",
        bot_bullets=[
            "`qa.size() <= qb.size()` 则扩 `qa`",
            "否则扩 `qb`，保持两侧规模均衡",
            "一旦 `ret != -1` 立即返回最短步数",
        ],
        bot_tone="sky",
        line_h_px=26.0,
    )


def slide_26b_p1379_code5():
    code_slide_split(
        "27_p1379_code5.svg", 27,
        "03 · 母题二 P1379",
        "P1379 完整 C++17 源码（5/5）：主函数与实测核验",
        P1379_CODE[59:68],
        code_title="p1379_part5.cpp",
        start_ln=60, hl_lines=[62, 65, 66],
        top_title="极简主函数",
        top_bullets=[
            "关闭同步加速字符串读入",
            "读入 9 位起始状态串 `st`",
            "直接输出 `bfs(st)` 返回值",
        ],
        bot_title="编译与实测核验",
        bot_bullets=[
            "`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`",
            "样例 `283104765` → **`4`**；`st == ed` → **`0`**",
            "最难串 `567408321` → **`30`**，毫秒级 AC",
        ],
        bot_tone="mint",
        line_h_px=27.0,
    )


def slide_27_bibfs_checklist():
    s = C.new_slide(PROJ)
    C.add_header(s, "03 · 母题二 P1379", "双向 BFS 适用边界与考场 4 项自检清单")
    checks = [
        ("1", "sky", "起点终点均已知", "若题目只问“走到任意一个满足条件的格”，\n终点不唯一时难以反向初始化队列。"),
        ("2", "violet", "状态转移可逆", "反向边必须容易构造（如交换、加减、\n字符串变换规则对称或已知逆规则）。"),
        ("3", "amber", "无权图 / 边权为 1", "边权不等时不能仅靠整层首碰即停，\n需要升级成双向 Dijkstra 或 A*。"),
        ("4", "mint", "边界特判不遗漏", "必查 `st == ed` 直接返回 `0`；\n若多测，每次务必清空 `qa, qb, dis, vis`！"),
    ]
    cw, ch, gx, gy = 564.0, 198.0, 24.0, 22.0
    for idx, (num, tone, title, body) in enumerate(checks):
        col, row = idx % 2, idx // 2
        cx = 64.0 + col * (cw + gx)
        cy = 154.0 + row * (ch + gy)
        with s.group(f"chk-{num}", bounds=C.Rect(cx, cy, cw, ch)) as g:
            C.add_card_in(g, cx, cy, cw, ch, tone="white", radius=16, accent_left=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 24, cy + 24, cw - 48, num, title, tone=tone, r=18, title_size=22.0)
            C.add_rich_text_in(g, cx + 24, cy + 82, cw - 48, body, size=19.0, color=C.TEXT_SUB, leading=1.45)
    C.add_callout(s, "chk-co", 64, 594, 1152, 56, "顺便记住：如果 `n` 个字符串规则允许**单向替换**（如 P1032 字串变换），反向只需把规则 `(A → B)` 倒写成 `(B → A)` 即可！", tone="sky", size=18.5)
    C.add_footer(s, 28, TOTAL, FOOTER_LABEL)
    s.save(OUT / "28_bibfs_checklist.svg", force=True)


def slide_28_iddfs_idea():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · IDDFS 与估价", "迭代加深搜索 IDDFS：用 DFS 的内存拿 BFS 的最优")
    with s.group("iddfs-tree", bounds=C.Rect(64, 154, 1152, 324)) as g:
        C.add_card_in(g, 64, 154, 1152, 324, tone="white", radius=16, accent_top=C.PRIMARY)
        # 4 mini trees side by side: lim = 0, 1, 2, 3
        panel_ws = 256.0
        for p_idx, (lim, tone, label) in enumerate([
            (0, "slate", "第 1 轮：lim = 0"),
            (1, "sky", "第 2 轮：lim = 1"),
            (2, "violet", "第 3 轮：lim = 2"),
            (3, "mint", "第 4 轮：lim=3 命中!"),
        ]):
            px = 88.0 + p_idx * (panel_ws + 24.0)
            g.rect(px, 174, panel_ws, 282, rx=12, fill="#F8FBFF", stroke=C.TONES[tone]["border"], stroke_width=1.4)
            C.add_chip_in(g, px + 18, 186, panel_ws - 36, 32, label, tone=tone, size=16.0)
            rcx = px + panel_ws / 2.0
            ry0 = 242.0
            # Edges
            if lim >= 1:
                for dx in (-52, 52):
                    g.line(rcx, ry0 + 14, rcx + dx, ry0 + 52, stroke=C.TONES[tone]["strong"], stroke_width=1.8)
            if lim >= 2:
                for pdx in (-52, 52):
                    for cdx in (-26, 26):
                        g.line(rcx + pdx, ry0 + 64, rcx + pdx + cdx, ry0 + 102, stroke=C.TONES[tone]["strong"], stroke_width=1.6)
            if lim >= 3:
                for i, pdx in enumerate((-78, -26, 26, 78)):
                    for cdx in (-12, 12):
                        g.line(rcx + pdx, ry0 + 114, rcx + pdx + cdx, ry0 + 150, stroke="#10B981" if (i == 2 and cdx == 12) else C.TONES[tone]["strong"], stroke_width=1.5)
            # Nodes
            C.add_graph_node_in(g, rcx, ry0, 15, "S", tone=tone, size=14.0)
            if lim >= 1:
                for dx in (-52, 52):
                    C.add_graph_node_in(g, rcx + dx, ry0 + 52, 14, "1", tone=tone, size=14.0)
            if lim >= 2:
                for pdx in (-52, 52):
                    for cdx in (-26, 26):
                        C.add_graph_node_in(g, rcx + pdx + cdx, ry0 + 102, 13, "2", tone=tone, size=14.0)
            if lim >= 3:
                for i, pdx in enumerate((-78, -26, 26, 78)):
                    for cdx in (-12, 12):
                        hit = (i == 2 and cdx == 12)
                        C.add_graph_node_in(g, rcx + pdx + cdx, ry0 + 150, 11, "T" if hit else "3", tone="mint" if hit else "sky", size=14.0)
            if lim == 0:
                g.text(rcx, 294, panel_ws - 28, spans=C.parse_spans("仅检查起点 S 本身", size=16.0, color=C.TEXT_SUB, bold=False), size=16.0, leading=1.0, align="center")
                g.text(rcx, 336, panel_ws - 28, spans=C.parse_spans("不扩展任何邻居边", size=16.0, color=C.TEXT_SUB, bold=False), size=16.0, leading=1.0, align="center")
                g.text(rcx, 384, panel_ws - 28, spans=C.parse_spans("未命中 → lim + 1", size=16.0, color="#64748B", bold=True), size=16.0, leading=1.0, align="center")
            if lim == 3:
                g.text(rcx, 424, panel_ws - 20, spans=C.parse_spans("首次命中必是最浅层！", size=16.0, color="#047857", bold=True), size=16.0, leading=1.0, align="center")

    with s.group("id-l", bounds=C.Rect(64, 500, 564, 150)) as g:
        C.add_card_in(g, 64, 500, 564, 150, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 518, 516, "?", "重复搜浅层不会很慢吗？", tone="sky", r=17, title_size=21.0)
        C.add_rich_text_in(g, 88, 566, 512, "指数树**绝大部分节点都在最后一层**！\n当分支因子 `b = 7`，前面所有浅层总和仅占约 `1/6`。", size=18.0, color=C.TEXT_SUB, leading=1.42)
    with s.group("id-r", bounds=C.Rect(652, 500, 564, 150)) as g:
        C.add_card_in(g, 652, 500, 564, 150, tone="mint", radius=14, accent_left="#10B981")
        C.add_badge_title_row_in(g, 676, 518, 516, "√", "空间复杂度直接降到 `O(d)`", tone="mint", r=17, title_size=21.0)
        C.add_rich_text_in(g, 676, 566, 512, "只需维护当前递归栈（深度 `<= d`），**彻底告别 BFS 动辄爆掉的队列与判重哈希表！**", size=18.0, color=C.TEXT, leading=1.42)
    C.add_footer(s, 29, TOTAL, FOOTER_LABEL)
    s.save(OUT / "29_iddfs_idea.svg", force=True)


def slide_29_iddfs_vs_bfs():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · IDDFS 与估价", "BFS vs DFS vs IDDFS：各自站在哪个生态位？")
    with s.group("id-tbl", bounds=C.Rect(64, 156, 1152, 336)) as g:
        C.add_table_in(
            g, 64, 156, 1152, 336,
            ["搜索策略", "时间复杂度", "空间复杂度", "保证最优步数?", "最擅长场景"],
            [
                ["普通 DFS", "O(b^{m})", "O(m)", "否（易钻深坑）", "求任意解 / 枚举全集"],
                ["普通 BFS", "O(b^{d})", "O(b^{d})", "是（边权=1）", "状态数 <= 10^{6} 求最短路"],
                ["IDDFS", "O(b^{d})", "O(d)", "是（逐层加深）", "答案浅但分支大、怕 MLE"],
                ["IDA*（下节）", "远小于 O(b^{d})", "O(d)", "是（h 可采纳）", "有明确下界估价的难题"],
            ],
            [200, 190, 176, 206, 380],
            header_size=19.0, cell_size=18.0,
            aligns=["center", "center", "center", "center", "start"],
            row_tones=[None, None, "sky", "mint"],
            col_code={1, 2},
        )
    C.add_callout(s, "id-co", 64, 524, 1152, 120, "记忆符号：`d` = 最优解深度，`m` = 搜索树最大深度（往往远大于 `d`），`b` = 平均分支因子。\nIDDFS 是 IDA* 的地基：先用 `for (lim = 0; lim <= MAXD; lim++)` 锁死深度上限，\n下一步只要加上乐观估价函数 `h(x)` 做截断，就正式进化为 IDA*！", tone="sky", size=19.0)
    C.add_footer(s, 30, TOTAL, FOOTER_LABEL)
    s.save(OUT / "30_iddfs_vs_bfs.svg", force=True)


def slide_30_astar_formula():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · A* 与 IDA*", "A* 与 IDA* 的灵魂公式：`f(x) = g(x) + h(x)`")
    with s.group("f-card", bounds=C.Rect(64, 156, 1152, 260)) as g:
        C.add_card_in(g, 64, 156, 1152, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        g.text(640, 178, 1080, spans=C.parse_spans("从起点 `S` 经当前状态 `x` 到目标 `T` 的总代价分解", size=21.0, color=C.TEXT, bold=True), size=21.0, leading=1.0, align="center")
        # Number line bar
        g.rect(144, 250, 372, 44, rx=10, fill="#EBF4FF", stroke=C.PRIMARY, stroke_width=2.0)
        g.text(144 + 186, 250, 356, spans=C.parse_spans("`g(x)`：已走真实步数", size=18.5, color=C.PRIMARY_DARK, bold=True), size=18.5, leading=1.0, valign="middle", box_h=44, align="center")

        g.rect(568, 250, 388, 44, rx=10, fill="#ECFDF5", stroke="#10B981", stroke_width=2.0)
        g.text(568 + 194, 250, 368, spans=C.parse_spans("`h(x)`：乐观估价（下界）", size=18.5, color="#047857", bold=True), size=18.5, leading=1.0, valign="middle", box_h=44, align="center")

        # Dashed true remaining cost bar below h(x)
        g.rect(568, 312, 540, 36, rx=8, fill="#FFFBEB", stroke="#F59E0B", stroke_width=1.8, dash="5,4")
        g.text(568 + 270, 312, 520, spans=C.parse_spans("`h*(x)`：真实还需步数（必须满足 `h(x) <= h*(x)`）", size=17.5, color="#B45309", bold=True), size=17.5, leading=1.0, valign="middle", box_h=36, align="center")

        C.add_graph_node_in(g, 118, 272, 22, "S", tone="sky", size=18)
        C.add_graph_node_in(g, 542, 272, 22, "x", tone="violet", size=18)
        C.add_graph_node_in(g, 1134, 272, 22, "T", tone="mint", size=18)

    C.add_formula(s, "s30-astar-f", r"f(x) = g(x) + h(x) \le g(x) + h^{\star}(x)", 240, 362, 800, 48, size=20.0, color=C.PRIMARY_DARK)

    cols = [
        ("g", "已付成本 g(x)", "从起点到 `x` 实际花掉的步数\n在 DFS 中就是当前深度 `step`。", "sky"),
        ("h", "乐观未来 h(x)", "对 `x → T` 还需步数的**下界估算**\n算得越接近真实 `h*(x)` 剪枝越狠。", "mint"),
        ("f", "决策总分 f(x)", "A* 按 `f(x)` 最小先出堆；\nIDA* 只要 `f(x) > lim` 立刻剪枝！", "violet"),
    ]
    cw = 368.0
    for i, (sym, head, body, tone) in enumerate(cols):
        cx = 64.0 + i * (cw + 24.0)
        with s.group(f"fc-{i}", bounds=C.Rect(cx, 440, cw, 206)) as g:
            C.add_card_in(g, cx, 440, cw, 206, tone="white", radius=14, accent_left=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 22, 460, cw - 44, sym, head, tone=tone, r=24, num_size=16.0, title_size=21.0)
            C.add_rich_text_in(g, cx + 22, 524, cw - 44, body, size=18.0, color=C.TEXT_SUB, leading=1.45)
    C.add_footer(s, 31, TOTAL, FOOTER_LABEL)
    s.save(OUT / "31_astar_formula.svg", force=True)


def slide_31_admissible_proof():
    s = C.new_slide(PROJ)
    C.add_header(s, "04 · A* 与 IDA*", "可采纳性证明：为什么 `h(x) <= h*(x)` 必得最优解？")
    with s.group("pf-flow", bounds=C.Rect(64, 156, 1152, 260)) as g:
        C.add_card_in(g, 64, 156, 1152, 260, tone="white", radius=16, accent_top="#8B5CF6")
        g.text(640, 178, 1080, spans=C.parse_spans("设真实全局最优解长度为 `OPT`，用反证法检验 IDA*（上限为 `lim = OPT`）：", size=20.0, color=C.TEXT, bold=True), size=20.0, leading=1.0, align="center")
        C.add_flow_node_in(g, 92, 232, 300, 116, "假设 1 · 被误剪", subtitle="最优路径某节点 `x` 满足\n`g(x) + h(x) > OPT`", tone="pink", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 490, 232, 300, 116, "代入可采纳条件", subtitle="`h(x) <= h*(x)`\n所以 `g(x) + h(x) <= g(x) + h*(x)`", tone="violet", title_size=19, sub_size=16)
        C.add_flow_node_in(g, 888, 232, 300, 116, "推出荒谬矛盾!", subtitle="最优路径总长 `g(x) + h*(x) = OPT`\n却被推出 `OPT < OPT`！", tone="mint", title_size=19, sub_size=16)
        C.add_arrow_in(g, 392, 290, 488, 290, color="#E86CA0", width=2.6)
        C.add_arrow_in(g, 790, 290, 886, 290, color="#8B5CF6", width=2.6)
        g.text(640, 376, 1080, spans=C.parse_spans("结论：在 `lim < OPT` 时不可能找到解；在 `lim = OPT` 时最优路径**一个节点都不会被剪掉！**", size=19.0, color="#047857", bold=True), size=19.0, leading=1.0, align="center")

    with s.group("pf-l", bounds=C.Rect(64, 440, 564, 206)) as g:
        C.add_card_in(g, 64, 440, 564, 206, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 88, 460, 516, "A", "A* 的等价结论（优先队列版）", tone="sky", r=17, title_size=20.5)
        C.add_bullets_in(g, 88, 510, 512, [
            "任何次优目标 `T'` 出堆时，`f(T') = g(T') > OPT`。",
            "而最优路径上的未扩节点 `x` 恒有 `f(x) <= OPT`。",
            "所以 `x` **一定比 `T'` 更早出堆**，首次出堆必最优！",
        ], size=17.5, space_after=8.0)
    with s.group("pf-r", bounds=C.Rect(652, 440, 564, 206)) as g:
        C.add_card_in(g, 652, 440, 564, 206, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_badge_title_row_in(g, 676, 460, 516, "B", "估价函数的“松紧权衡”", tone="amber", r=17, title_size=20.5)
        C.add_bullets_in(g, 676, 510, 512, [
            "极端 `h(x) = 0`：退化为普通 IDDFS / BFS（最慢但稳）",
            "理想 `h(x) = h*(x)`：一步不歪直奔终点（神仙）",
            "红线 `h(x) > h*(x)`：哪怕只高估 `+1`，**立刻丢最优！**",
        ], size=17.5, space_after=8.0, code_color="#B45309")
    C.add_footer(s, 32, TOTAL, FOOTER_LABEL)
    s.save(OUT / "32_admissible_proof.svg", force=True)


def build_part2():
    slide_17_bibfs_smallq()
    slide_18_bibfs_layer()
    slide_19_p1379_prob()
    slide_20_p1379_hash()
    slide_21_p1379_walk()
    slide_22_p1379_bench()
    slide_23_p1379_code1()
    slide_24_p1379_code2()
    slide_25_p1379_code3()
    slide_26_p1379_code4()
    slide_26b_p1379_code5()
    slide_27_bibfs_checklist()
    slide_28_iddfs_idea()
    slide_29_iddfs_vs_bfs()
    slide_30_astar_formula()
    slide_31_admissible_proof()
