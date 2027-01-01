"""Lecture 55 Part 2 (Slides 14-23): HLD LCA, Non-Commutative HLD, P3384 Walkthrough & Map."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s14_hld_lca() -> None:
    s = M.make_slide(14, "03 · 树剖副产品", "5 行超快 HLD 求 LCA：空间 O(n)，常数吊打倍增！")
    with s.group("s14-c", bounds=Rect(64, 156, 560, 412)) as g:
        C.add_code_box_in(
            g, 64, 156, 560,
            [
                "int lca(int x, int y)",
                "{",
                "    while (top[x] != top[y])",
                "    {",
                "        if (dep[top[x]] < dep[top[y]])",
                "            swap(x, y);",
                "        x = fa[top[x]];",
                "    }",
                "    return dep[x] < dep[y] ? x : y;",
                "}",
            ],
            title="hld_lca.cpp", hl_lines=[3, 7, 9],
            size_px=17.0, line_h_px=27.0, head_h=34, pad_y=12, show_ln=False,
        )
    with s.group("s14-r", bounds=Rect(648, 156, 568, 412)) as g:
        C.add_card_in(g, 648, 156, 568, 412, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 672, 174, 520, "三大 LCA 方案横向对比", size=19.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_table_in(
            g, 670, 214, 524, 210,
            headers=["方案", "预处理", "单次查询", "额外空间"],
            rows=[
                ["倍增 LCA", "O(n log n)", "O(log n)", "20 × n (较大)"],
                ["HLD LCA", "O(n)", "O(log n) 极快", "5 × n (极小)"],
                ["欧拉序 + ST", "O(n log n)", "O(1)", "2n log n (~36n)"],
            ],
            col_widths=[146, 124, 134, 120],
            header_size=16.0, cell_size=15.0,
            aligns=["center"] * 4,
            row_tones=["slate", "mint", "violet"],
        )
        # Mini convergence visual
        nodes = {
            "a": (812, 466, "x", "sky"),
            "m": (932, 466, "L", "mint"),
            "b": (1052, 466, "y", "violet"),
        }
        edges = [
            ("a", "m", C.PRIMARY, 3.2, None, True),
            ("b", "m", C.TONES["violet"]["strong"], 3.2, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=20, size=16.5)
        C.add_rich_text_in(g, 672, 502, 520, "循环结束时 `x, y` 同链，**深度浅的 `L` 就是 `LCA(x, y)`！**", size=15.8, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 672, 534, 520, "常数小、代码短、不占内存——写了树剖就白送！", size=14.8, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s14-call", 64, 594, 1152, 58, "以后在 OI / ICPC 中，**只要内存卡得紧或本来就写了树剖，无脑用 5 行 HLD 求 LCA！**", tone="violet", size=18.0)
    M.save_slide(s, 14, "hld_lca")


def _s15_hld_noncomm() -> None:
    s = M.make_slide(15, "03 · 进阶技巧", "不可交换信息（染色 / 矩阵）：resX 与 resY 分治拼接！", title_size=36.0)
    with s.group("s15-l", bounds=Rect(64, 156, 616, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 616, 412, "图", "分开积攒 x 侧与 y 侧，绝不能乱 swap！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        # Visual two-sided upward path diagram
        nodes = {
            "x": (180, 440, "x", "sky"),
            "p1": (244, 344, "u", "sky"),
            "L": (372, 248, "L", "mint"),
            "p2": (500, 344, "v", "amber"),
            "y": (564, 440, "y", "amber"),
        }
        edges = [
            ("x", "p1", C.PRIMARY, 4.0, None, True),
            ("p1", "L", C.PRIMARY, 4.0, None, True),
            ("y", "p2", C.TONES["amber"]["strong"], 4.0, None, True),
            ("p2", "L", C.TONES["amber"]["strong"], 4.0, None, True),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=16.5)
        M.pill_tag(g, 156, 366, 128, 28, "resX 向上积攒", tone="sky", size=13.5)
        M.pill_tag(g, 588, 366, 128, 28, "resY 向上积攒", tone="amber", size=13.5)
        M.pill_tag(g, 372, 488, 480, 42, "最终合并顺序：reverse(resX)  +  mid(x..y)  +  resY", tone="mint", size=15.5)

    with s.group("s15-r", bounds=Rect(704, 156, 512, 412)) as g:
        by = M.card_with_badge(g, 704, 156, 512, 412, "例", "洛谷 P2486《染色》接缝去重", tone="amber", accent_top=C.TONES["amber"]["strong"])
        C.add_bullets_in(g, 728, by + 8, 464, [
            "每个线段树节点维护 **`lc`（左端色）**、**`rc`（右端色）**、**`cnt`（颜色段数）**。",
            "合并相邻两段 `A + B` 时：如果 **`A.rc == B.lc`**，中间接缝合并，`cnt = A.cnt + B.cnt - 1`！",
            "向上跳链头时，记录上一条链头颜色 `lastX` / `lastY`；若 **`lastX == cur.rc`** 则总段数减 1！",
        ], size=16.4, bullet_color=C.TONES["amber"]["strong"], space_after=15)
        # Mini color strip merge demo
        C.add_array_strip_in(
            g, 744, 486, ["红", "红", "蓝", "蓝", "蓝", "绿"],
            cell_w=64, cell_h=44, gap=6,
            tones=["pink", "pink", "sky", "sky", "sky", "mint"],
            val_size=16.0, center_in=(724, 472),
        )
        C.add_rich_text_in(g, 724, 536, 472, "接缝同色（红=红 / 蓝=蓝）→ 合并为 **3 段**！", size=14.6, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)

    C.add_callout(s, "s15-call", 64, 594, 1152, 58, "记住：只多维护 **`resX / resY`**（或 `lastX / lastY`），就能让 HLD 通杀染色、字符串拼接与动态 DP！", tone="violet", size=18.0)
    M.save_slide(s, 15, "hld_noncomm")


def _s16_p3384_stmt() -> None:
    s = M.make_slide(16, "04 · 母题一：P3384", "洛谷 P3384《【模板】重链剖分》：四种操作与映射图")
    with s.group("s16-t", bounds=Rect(64, 156, 1152, 260)) as g:
        C.add_table_in(
            g, 64, 156, 1152, 260,
            headers=["操作编号", "输入指令", "含义", "线段树对应区间"],
            rows=[
                ["op = 1", "1 x y z", "路径 x → y 所有点权加 z", "最多 O(log n) 段 [dfn[top[x]], dfn[x]]"],
                ["op = 2", "2 x y", "查询路径 x → y 点权之和 mod P", "同上累加取模"],
                ["op = 3", "3 x z", "以 x 为根的子树所有点权加 z", "1 段 [dfn[x], dfn[x] + siz[x] - 1]"],
                ["op = 4", "4 x", "查询以 x 为根的子树点权之和 mod P", "1 段 [dfn[x], dfn[x] + siz[x] - 1]"],
            ],
            col_widths=[140, 160, 422, 430],
            header_size=17.5, cell_size=16.2,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "mint", "violet", "amber"],
        )

    with s.group("s16-map", bounds=Rect(64, 434, 1152, 136)) as g:
        C.add_card_in(g, 64, 434, 1152, 136, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, 446, 1104, "关键桥梁：build 线段树前必须做一次点权映射！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_flow_node_in(g, 130, 484, 240, 68, "原数组 w[u]", subtitle="按节点编号存储", tone="slate", title_size=17.0, sub_size=14.0)
        C.add_arrow_in(g, 376, 518, 474, 518, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 480, 484, 300, 68, "wt[dfn[u]] = w[u] % MOD", subtitle="按 DFS 时间戳重排", tone="mint", title_size=16.5, sub_size=14.0)
        C.add_arrow_in(g, 786, 518, 884, 518, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 890, 484, 260, 68, "build(1, 1, n)", subtitle="叶子取 wt[l] (非 w[l]!)", tone="sky", title_size=17.0, sub_size=14.0)

    C.add_callout(s, "s16-call", 64, 594, 1152, 58, "提示：别忘了题目给的是**初始根 `r`**（不一定为 `1`），并且全程注意 **`% MOD`** 防爆 `long long`！", tone="sky", size=18.0)
    M.save_slide(s, 16, "p3384_stmt")


def _s17_p3384_c1() -> None:
    M.add_code_slide(
        17, "04 · 母题一：P3384", "P3384 代码 (1/7)：dfs1 找重儿子", "p3384_c1",
        M.P3384_CODE, "p3384.cpp", 15, 30, [17, 18, 19, 26, 28],
        "dfs1 四件套",
        [
            "记录父节点 `fa[u]`、深度 `dep[u]`。",
            "累加子树大小 `siz[u]`。",
            "若 `siz[v] > siz[son[u]]` 更新重儿子 `son[u] = v`。",
        ],
        "初始化注意",
        "`siz[0]` 全局默认为 `0`，因此第一个儿子必然会把 `son[u]` 更新成自己；记得主函数传 `dfs1(r, 0)`（题目指定根）。",
        "记住：dfs1 的任务只管 **fa / dep / siz / son** 四个数组！",
        "sky",
    )


def _s18_p3384_c2() -> None:
    M.add_code_slide(
        18, "04 · 母题一：P3384", "P3384 代码 (2/7)：dfs2 优先重儿子编排 dfn", "p3384_c2",
        M.P3384_CODE, "p3384.cpp", 31, 46, [33, 34, 35, 38, 44],
        "dfs2 三件套",
        [
            "记录链头 `top[u] = tp`，分配新序号 `dfn[u] = ++clk`。",
            "**同步映射点权**：`wt[clk] = w[u] % MOD;`（按 `wt[]` 建树！）。",
            "**先递归重儿子 `son[u]`（延续 `tp`）**，再递归轻儿子（新开 `v`）。",
        ],
        "最容易写错",
        "建线段树时如果错用了原数组 `w[l]` 而不是映射后的 **`wt[l]`**，整道题的树上点权全部错位！",
        "口诀：**重儿子继承链头 `tp`，轻儿子自立门户 `v`！**",
        "mint",
    )


def _s19_p3384_c3() -> None:
    M.add_code_slide(
        19, "04 · 母题一：P3384", "P3384 代码 (3/7)：线段树 pushup / pushdown", "p3384_c3",
        M.P3384_CODE, "p3384.cpp", 47, 62, [49, 57, 58, 59, 61],
        "经典区间加线段树",
        [
            "直接复用第 16 讲 `线段树.cpp` 模板！",
            "每次区间加法与上传合并后统一 `% MOD`。",
            "下放完成后务必将父节点懒标 `t[u].tag = 0`。",
        ],
        "细节提醒",
        "`ll v = t[u].tag;` 用 `long long` 防止 `(r - l + 1) * v` 乘法溢出 32 位 `int`，确保中途零溢出。",
        "线段树本身完全不知道「树」的存在——它只管维护 `wt[1..n]`！",
        "violet",
    )


def _s20_p3384_c4() -> None:
    M.add_code_slide(
        20, "04 · 母题一：P3384", "P3384 代码 (4/7)：build 建树与空间检查", "p3384_c4",
        M.P3384_CODE, "p3384.cpp", 63, 72, [65, 69, 70, 71],
        "build 初值与 update",
        [
            "`t[u] = {l, r, wt[l], 0};` 使用映射后的新点权 **`wt[l]`**。",
            "`update` 区间加同样在 `sum` 与 `tag` 上做 `% MOD`。",
            "叶节点直接 `return`，非叶节点递归后调用 `pushup(u)`。",
        ],
        "数组空间检查",
        "线段树数组必须开 **`Maxn << 2`**（4 倍空间），且树剖 5 个数组（`fa/dep/siz/son/top`）与 `dfn/wt` 均开 `Maxn + 5`。",
        "把树上问题翻译成 `wt[1..n]` 后，其余全是你最熟悉的第 16 讲老朋友！",
        "amber",
    )


def _s21_p3384_c5() -> None:
    M.add_code_slide(
        21, "04 · 母题一：P3384", "P3384 代码 (5/7)：addPath 路径修改", "p3384_c5",
        M.P3384_CODE, "p3384.cpp", 102, 115, [104, 107, 109, 110, 114],
        "路径修改与查询",
        [
            "`while (top[x] != top[y])` 不断让链头更深者往上跳。",
            "每次处理闭区间 `[dfn[top[x]], dfn[x]]`。",
            "收尾保证 `dep[x] <= dep[y]`，处理 `[dfn[x], dfn[y]]`。",
        ],
        "注意区间顺序",
        "由于祖先 `dfn` 严格小于子孙 `dfn`，**`dfn[top[x]] <= dfn[x]`** 永远成立，不会倒置！`askPath` 结构完全同理。",
        "写 `addPath` 先做一次 `v %= MOD` 可防止大 `v` 溢出。",
        "sky",
    )


def _s22_p3384_c6a() -> None:
    M.add_code_slide(
        22, "04 · 母题一：P3384", "P3384 代码 (6/7)：main() 启动顺序与路径加", "p3384_c6a",
        M.P3384_CODE, "p3384.cpp", 145, 157, [145, 146, 147, 156],
        "启动顺序铁律",
        [
            "① `dfs1(r, 0);`",
            "② `dfs2(r, r);`",
            "③ `build(1, 1, n);`（严格按 1→2→3 顺序！）",
        ],
        "路径加操作",
        "操作 `op == 1` 调用 `addPath(x, y, z)`，记住 `r` 是题目输入的树根，**不一定为 1**！",
        "拆页展示后每页 `<= 16` 行，字号舒展、考场一眼看清！",
        "mint",
    )


def _s22_p3384_c6b() -> None:
    M.add_code_slide(
        23, "04 · 母题一：P3384", "P3384 代码 (7/7)：main() 路径查与子树操作", "p3384_c6b",
        M.P3384_CODE, "p3384.cpp", 158, 173, [161, 166, 171],
        "子树即连续区间",
        [
            "操作 `op == 2`：路径查询 `askPath(x, y)`。",
            "操作 `op == 3 / 4`：子树直接操作闭区间 **`[dfn[x], dfn[x] + siz[x] - 1]`**！",
        ],
        "自测结果",
        "洛谷 P3384 官方样例 `5 5 2 24` 精确输出 `2` 与 `21`，`g++-15 -Wall -Wextra -Werror` 零警告通过！",
        "记住：子树操作区间是 **`[dfn[x], dfn[x] + siz[x] - 1]`**，别忘减 1！",
        "mint",
    )


def _s23_hld_map() -> None:
    s = M.make_slide(24, "04 · 盲打总图", "HLD 整体架构与三条铁律（考场 10 分钟零 bug 盲打）")
    # 4 connected cards in a row
    stages = [
        ("1", "dfs1(r, 0)", "sky", ["`fa[u] = p`", "`dep[u] = dep[p] + 1`", "`siz[u] = 1`", "更新 `son[u]`"]),
        ("2", "dfs2(r, r)", "mint", ["`top[u] = tp`", "`dfn[u] = ++clk`", "`wt[clk] = w[u] % MOD`", "先重(tp) 后轻(v)"]),
        ("3", "build(1,1,n)", "violet", ["4 倍空间线段树", "叶子取 **`wt[l]`**", "pushup / pushdown", "加法全程 `% MOD`"]),
        ("4", "Path / Subtree", "amber", ["路径比 `dep[top]`", "收尾比 `dep`", "边权版 `dfn[x]+1`", "子树 `[d, d+siz-1]`"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s23-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.5)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.2, bullet_color=C.TONES[tn]["strong"], space_after=15)
        if i < 3:
            with s.group(f"s23-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)

    # Bottom 3 invariant badges
    invs = [
        ("铁律 1", "先重后轻 → 重链与子树双双连续", "sky"),
        ("铁律 2", "线段树只认映射后的 wt[dfn[u]]", "mint"),
        ("铁律 3", "跳链比 dep[top]，收尾比 dep", "amber"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s23-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)

    C.add_callout(s, "s23-call", 64, 594, 1152, 58, "学会 HLD 就掌握了「把树拆成数组」的万能钥匙！接下来进入下半场：**DSU on Tree**！", tone="sky", size=18.0)
    M.save_slide(s, 24, "hld_map")


def build_part2() -> None:
    _s14_hld_lca()
    _s15_hld_noncomm()
    _s16_p3384_stmt()
    _s17_p3384_c1()
    _s18_p3384_c2()
    _s19_p3384_c3()
    _s20_p3384_c4()
    _s21_p3384_c5()
    _s22_p3384_c6a()
    _s22_p3384_c6b()
    _s23_hld_map()
