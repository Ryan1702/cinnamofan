"""Part 1 (Slides 1–9): Cover, Map, Cartesian Tree Definition, Right-Spine Build & Luogu P5854."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 45 讲",
        title_lines=["笛卡尔树与", "欧拉序 O(1) LCA"],
        subtitle_en="Cartesian Tree & Euler-Tour O(1) LCA",
        intro="单调栈 O(n) 建笛卡尔树，劈开极大矩形与 RMQ；\n再用 2n - 1 欧拉序 + ST 表实现真 O(1) 在线 LCA！",
        tags=[("笛卡尔树", "sky"), ("极大子矩形", "violet"), ("O(1) 在线 LCA", "mint")],
        title_size=48.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "笛卡尔树预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 240, tone="white", radius=14, border_w=1.2)
    nodes = {
        "2": (936, 244, "2(1)", "mint"),
        "1": (856, 320, "1(4)", "sky"),
        "4": (1016, 320, "4(2)", "violet"),
        "3": (956, 396, "3(3)", "slate"),
        "5": (1076, 396, "5(5)", "amber"),
    }
    edges = [
        ("2", "1", "#4A90E2", 2.6, None, False),
        ("2", "4", "#8B5CF6", 2.6, None, False),
        ("4", "3", "#64748B", 2.4, None, False),
        ("4", "5", "#F59E0B", 2.4, None, False),
    ]
    M.draw_graph(pv, nodes, edges, r=24.0, size=16.0)
    C.add_card_in(pv, 764, 454, 424, 52, tone="violet", radius=12)
    C.add_rich_text_in(pv, 780, 454, 392, "下标满足 BST · 权值满足小根堆", size=16.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=52, leading=1.0)
    for i, (lbl, tn) in enumerate([("P5854 建树", "sky"), ("HISTOGRA", "violet"), ("O(1) LCA", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "三大核心武器：线性建树 · 极大矩形 · O(1) LCA")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 224)) as g:
        specs = [
            ("1", "笛卡尔树线性构建", "sky", "O(n) 右链单调栈", "下标 BST + 权值小根堆双性质，\n10^{7} 规模秒建 P5854！"),
            ("2", "极大矩形与分治", "violet", "树形 DFS 一次扫", "子树区间长度 × 根高度即极大矩形，\n轻松秒杀直方图最大面积。"),
            ("3", "欧拉序 O(1) LCA", "mint", "2n - 1 + ST 表", "把树上 LCA 翻译成欧拉序最浅节点，\n百万级在线询问零压力！"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (num, tt, tn, sub, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            by = M.card_with_badge(g, x, 148, cw, 224, num, tt, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_chip_in(g, x + 20, by + 4, 196, 28, sub, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, by + 46, cw - 40, desc, size=17.5, color=C.TEXT_SUB, leading=1.42)
    with s.group("s2-flow", bounds=Rect(64, 404, 1152, 148)) as g:
        C.add_card_in(g, 64, 404, 1152, 148, tone="white", radius=16)
        C.add_chip_in(g, 88, 422, 268, 28, "序列 RMQ 与树 LCA 大统一", tone="sky", size=16.0)
        steps = [
            ("单调栈建树", "序列 → 笛卡尔树", "sky"),
            ("树上求最值", "RMQ(l, r) = LCA", "violet"),
            ("欧拉序拍平", "树 → 2n - 1 序列", "amber"),
            ("ST 表查询", "真 O(1) 在线答！", "mint"),
        ]
        nw, gap = 242, 34
        for i, (t1, t2, tn) in enumerate(steps):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 462, nw, 70, t1, subtitle=t2, tone=tn, title_size=18.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 497, x + nw + gap - 4, 497, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "惊人闭环：**序列 RMQ → 笛卡尔树 → 欧拉序 LCA → ±1 RMQ**，这就是计算机科学著名的理论等价！", tone="violet", size=18.0)
    M.save_slide(s, 2, "map")


def slide_03_def() -> None:
    s = M.make_slide(3, "02 · 笛卡尔树定义", "一棵树同时满足 BST（管位置）与堆（管大小）！")
    with s.group("s3-cols", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_card_in(g, 64, 152, 560, 316, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 174, 240, 32, "键 k = 下标 i（BST 性质）", tone="sky", size=16.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "左子树所有节点下标 **< `i`**",
            "右子树所有节点下标 **> `i`**",
            "整棵树的**中序遍历**刚好还原原序列 `1, 2, ..., n`！",
            "每个节点的子树恰好对应原数组一段**连续区间**",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 656, 152, 560, 316, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 248, 32, "值 w = p[i]（小根堆性质）", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "每个节点的值 **≤** 左右儿子的值",
            "树根必然是全序列的**最小值位置**！",
            "左右子树递归分别是**最小值左侧、右侧**的笛卡尔树",
            "当元素互不相同时，笛卡尔树结构**唯一确定**！",
        ], size=18.0, bullet_color="#10B981", space_after=14)
    with s.group("s3-bot", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 488, 1100, "神仙等价：任意区间 **`[l, r]` 的最小值下标**，严格等于 **`l` 和 `r` 在小根笛卡尔树上的 `lca(l, r)`**！", size=19.0, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "理解这一句，笛卡尔树本质上就是**「提前一次性做完的区间最小值分治递归树」**！", tone="mint", size=18.5)
    M.save_slide(s, 3, "def")


def slide_04_build_trace() -> None:
    s = M.make_slide(4, "02 · 右链单调栈", "图解 O(n) 建树：依次插入 [4, 1, 3, 2, 5]")
    with s.group("s4-tbl", bounds=Rect(64, 152, 1152, 326)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 326,
            headers=["插入 i (值)", "弹栈过程 (p[st[k]] > p[i])", "父子接线", "操作后右链栈 st[]"],
            rows=[
                ["i = 1 (4)", "空栈，不弹", "无", "[1(4)]"],
                ["i = 2 (1)", "弹出 1(4)（4 > 1）", "ls[2] = 1（最后弹出）", "[2(1)]"],
                ["i = 3 (3)", "不弹（1 < 3）", "rs[2] = 3（栈顶右儿）", "[2(1), 3(3)]"],
                ["i = 4 (2)", "弹出 3(3)（3 > 2）", "rs[2] = 4, ls[4] = 3", "[2(1), 4(2)]"],
                ["i = 5 (5)", "不弹（2 < 5）", "rs[4] = 5（栈顶右儿）", "[2(1), 4(2), 5(5)]"],
            ],
            col_widths=[1.8, 3.1, 2.8, 2.3],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "pink", "sky", "violet", "mint"],
        )
    with s.group("s4-bot", bounds=Rect(64, 494, 1152, 80)) as g:
        C.add_card_in(g, 64, 494, 1152, 80, tone="sky", radius=12, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 494, 1100, "口诀：**① 留栈顶右儿接 `i`（`rs[st[k]]=i`）；② 末弹出挂 `i` 左儿（`ls[i]=st[k+1]`）！**", size=17.5, color=C.TEXT, valign="middle", box_h=80, leading=1.0)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "建完树根在哪里？永远是最终栈底 **`st[1]`**（最小值节点 `2`）！", tone="mint", size=19.0)
    M.save_slide(s, 4, "build_trace")


def slide_05_p5854_stmt() -> None:
    s = M.make_slide(5, "03 · 母题一 P5854", "洛谷 P5854《笛卡尔树》：10^{7} 节点极速建树")
    with s.group("s5-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "给定 `1..n` 的排列 `p[1..n]`（**`n ≤ 10^{7}`！**）",
            "建出下标满足 BST、权值满足小根堆的笛卡尔树",
            "输出两个异或校验和（空儿子编号记为 `0`）：",
            "`xl = XOR i × (ls[i]+1)`，`xr = XOR i × (rs[i]+1)`",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
    with s.group("s5-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "√", "官方样例逐项手算", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 680, by + 10, 512, 232,
            headers=["i", "p[i]", "ls[i]", "rs[i]", "i×(l+1) / i×(r+1)"],
            rows=[
                ["1", "4", "0", "0", "1 / 1"],
                ["2", "1", "1", "4", "4 / 10"],
                ["3", "3", "0", "0", "3 / 3"],
                ["4", "2", "3", "5", "16 / 24"],
                ["5", "5", "0", "0", "5 / 5"],
            ],
            col_widths=[0.8, 0.9, 1.0, 1.0, 2.5],
            header_size=16.5,
            cell_size=16.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["slate", "mint", "slate", "violet", "amber"],
        )
        C.add_rich_text_in(g, 680, 460, 512, "异或汇总：`xl = 1 ^ 4 ^ 3 ^ 16 ^ 5 = 19`\n`xr = 1 ^ 10 ^ 3 ^ 24 ^ 5 = 21` √", size=16.5, bold=True, color="#047857", align="center", leading=1.35)
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "因为 `n = 10^{7}`，**绝不能写 `O(n log n)` 建树**；唯有右链单调栈 `O(n)` 稳过时限（线上可加 fread 快读）！", tone="pink", size=18.0)
    M.save_slide(s, 5, "p5854_stmt")


def slide_09_linear_proof() -> None:
    s = M.make_slide(9, "03 · 均摊分析", "为什么建笛卡尔树的内层 while 不会退化成 O(n^{2})？")
    with s.group("s9-cols", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 560, 260, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 240, 32, "均摊铁证（进栈 = 出栈）", tone="mint", size=16.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "每个下标 `i` **恰好入栈 1 次**（`st[++k] = i`）",
            "一旦被弹出（`k--`），永远离开右链不再回来",
            "总弹出次数 **≤ `n`** → 总时间严格 **`O(n)`**！",
        ], size=18.5, bullet_color="#10B981", space_after=15)
        C.add_card_in(g, 656, 152, 560, 260, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 680, 174, 240, 32, "如果遇到相同元素？", tone="sky", size=16.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "用严格大于 **`>`** 还是大于等于 **`>=`**？",
            "只需**保持全程序一致**即可（均满足 `≤` 小根堆）",
            "均能保证 BST 中序不变、每块子区间合法！",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=15)
    with s.group("s9-bot", bounds=Rect(64, 444, 1152, 128)) as g:
        C.add_card_in(g, 64, 444, 1152, 128, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 92, 444, 1096, "空间账本：`n = 10^{7}` 时 `p, ls, rs, st` 四个 `int` 数组占 **`160 MB`**；\n如果题目内存卡紧（如 128 MB），`p[]` 与 `st[]` 往往可以边读边用或改开更小范围！", size=18.5, color=C.TEXT, valign="middle", box_h=128, leading=1.42)
    C.add_callout(s, "s9-call", 64, 598, 1152, 56, "顺手记忆：写完建树循环，**一定要把 `top = k;` 补在循环末尾**，别漏掉更新栈顶！", tone="amber", size=18.5)
    M.save_slide(s, 9, "linear_proof")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_def()
    slide_04_build_trace()
    slide_05_p5854_stmt()
    M.add_code_slide(
        6, "03 · 母题一代码 (1/3)", "P5854 源码：数组声明与读入框架", "p5854_code1",
        M.P5854_CODE, "p5854_cartesian.cpp", 1, 11, [2, 5, 10],
        "极简数组", ["`#define Maxn 10000000`", "`ls[]/rs[]` 左右儿子，默认全 `0`", "`st[]` 单调递增维护右链"],
        "为何用 int 存儿子？", "`10^{7}` 节点编号完全装得进 `int`，只有异或校验和需要 `long long`！",
        "记住：建树前 `ls/rs` 必须全为 `0`（全局变量天然满足）。", "sky",
    )
    M.add_code_slide(
        7, "03 · 母题一代码 (2/3)", "P5854 源码：灵魂 10 行右链单调栈", "p5854_code2",
        M.P5854_CODE, "p5854_cartesian.cpp", 12, 24, [16, 17, 19, 21, 22, 23],
        "背到肌肉记忆", ["第 16–17 行：比 `p[i]` 大的统统弹出", "第 19 行：`st[k]` 的右儿接 `i`", "第 21 行：`i` 的左儿接 **`st[k + 1]`**"],
        "为何不写 top--？", "先用游标 `k = top` 退栈，最后统一判断 `k < top` 就知道「是否真的弹出过节点」，`st[k + 1]` 正是最后弹出的那一个！",
        "这 10 行堪称竞赛史上最优雅的建树代码之一！", "violet",
    )
    M.add_code_slide(
        8, "03 · 母题一代码 (3/3)", "P5854 源码：异或校验和与实测验收", "p5854_code3",
        M.P5854_CODE, "p5854_cartesian.cpp", 25, 33, [28, 29, 31],
        "防乘爆 long long", ["第 28 行：`1LL * i * (ls[i] + 1)`", "第 29 行：`1LL * i * (rs[i] + 1)`", "第 31 行：输出 `xl` 与 `xr`"],
        "实测验收结果", "官方样例 `5 / 4 1 3 2 5` → **`19 21`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "33 行满分通关 P5854！注意 `1LL *` 否则 `10^{7} × 10^{7} = 10^{14}` 必爆 `int`！", "mint",
    )
    slide_09_linear_proof()
