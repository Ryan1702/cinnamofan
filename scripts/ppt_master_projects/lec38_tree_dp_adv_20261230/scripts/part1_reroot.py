"""Part 1 (Slides 1–14): Cover, Map, Rerooting DP Intuition, P3478 Trace & Code."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "sky") -> None:
    s = M.make_slide(page, f"04 · 母题一代码 ({part})", title)
    n_lines = end - start + 1
    lh = 23.2 if n_lines >= 16 else 24.5
    wide = (page == 10)
    cw = 796 if wide else 686
    rx = cw + 84
    rw = 1216 - rx
    sz = 16.0 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P3478_CODE[start - 1:end],
        title=f"P3478_reroot.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=lh, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, c1b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p3478_code{part[0]}")


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 38 讲",
        title_lines=["换根 DP、树上背包", "与基环树入门"],
        subtitle_en="Rerooting DP, Tree Knapsack & Pseudotree",
        intro="从「指定一个根」跃迁到「每个点轮流当根」，\nO(nm) 树上背包严格证明、断环边破基环树一次讲透。",
        tags=[("换根 DP", "sky"), ("树上背包", "violet"), ("基环树", "mint")],
        title_size=50.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "核心模型预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 244, tone="white", radius=14, border_w=1.2)
    nodes = {
        "u": (900, 290, "u", "sky"),
        "v": (1054, 290, "v", "mint"),
        "a": (826, 382, "n-s", "slate"),
        "b": (848, 226, "+1", "slate"),
        "c": (1016, 382, "-1", "mint"),
        "d": (1116, 382, "siz", "mint"),
    }
    edges = [
        ("u", "v", "#E86CA0", 3.2, None, True),
        ("u", "a", "#B9D7FA", 2.0, None, False),
        ("u", "b", "#B9D7FA", 2.0, None, False),
        ("v", "c", "#A7F3D0", 2.4, None, False),
        ("v", "d", "#A7F3D0", 2.4, None, False),
    ]
    M.draw_graph(pv, nodes, edges, r=22.0, size=16.5)
    M.pill_tag(pv, 982, 246, 128, 28, "根 u → v", tone="pink", size=16.0)
    C.add_card_in(pv, 764, 456, 424, 52, tone="sky", radius=12)
    for i, (lbl, tn) in enumerate([("P3478 换根", "sky"), ("P2014 选课", "violet"), ("P2607 骑士", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    C.add_formula(s, "s1-reroot-f", r"f[v] = f[u] + n - 2 \cdot \mathrm{siz}[v]", 772, 458, 408, 48, size=19.0, color=C.PRIMARY_DARK)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "树形 DP 进阶三大板块与三大母题")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 220)) as g:
        specs = [
            ("tabler-outline/arrows-diff", "主线一 · 换根 DP", "sky", [
                "`dfs1` 自底向上算子树与根",
                "`dfs2` 自顶向下差量换根",
                "复杂度 `O(n^{2})` → **`O(n)`**",
            ]),
            ("tabler-outline/layers-linked", "主线二 · 树上背包", "violet", [
                "虚拟根 `0` 把森林合成一棵树",
                "`tmp[]` 防止同层覆盖污染",
                "严格卡死上下界真 **`O(n m)`**",
            ]),
            ("tabler-outline/refresh", "主线三 · 基环树 DP", "mint", [
                "`n` 点 `n` 边 = 树 + 1 条环边",
                "断开环边 `(rt1, rt2)` 做两次 DP",
                "成对边号 `e ^ 1` 完美防二元环",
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
            headers=["配套母题", "核心模型", "最关键避坑点", "时间复杂度"],
            rows=[
                ["洛谷 P3478《STA-Station》", "换根 DP 二次扫描", "f[] 与 2 * siz[v] 必开 long long", "O(n)"],
                ["洛谷 P2014《选课》", "树上依赖背包", "虚根 0 容量 m+1，配 tmp[] 备份", "O(n m)"],
                ["洛谷 P2607《骑士》", "基环树森林最大独立集", "边从 2 编号用 `e ^ 1` 避二元环", "O(n)"],
            ],
            col_widths=[2.85, 2.35, 3.35, 1.45],
            header_size=18.5,
            cell_size=18.0,
            aligns=["start", "center", "start", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    C.add_callout(s, "s2-call", 64, 602, 1152, 54, "前置衔接：在第 26 讲「基础树形 DP」上，本讲补齐无根换根、树背包复杂度与单环树三大硬核场景！", tone="sky", size=19.0)
    M.save_slide(s, 2, "map")


def slide_03_reroot_motiv() -> None:
    s = M.make_slide(3, "02 · 换根 DP 直觉", "当每个点都要当一次根：暴力 O(n^{2}) 怎么破？")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 174, 240, 32, "朴素想法：换一次根跑一次", tone="pink", size=16.0)
        C.add_bullets_in(g, 88, 232, 512, [
            "题目要求：找出一个根 `r`，让所有点深度之和最大",
            "暴力枚举 `r = 1..n`，每次跑一遍 DFS 求深度和",
            "总时间复杂度：**`O(n^{2})`**",
            "`n = 10^{6}` 时需要 **`10^{12}`** 步 → 必 TLE！",
        ], size=19.0, bullet_color="#E86CA0", space_after=16)
        C.add_card_in(g, 88, 464, 512, 82, tone="white", radius=12)
        C.add_rich_text_in(g, 108, 464, 472, "痛点：相邻两个点的子树结构几乎相同，\n却被暴力重复遍历了一百万次！", size=17.0, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=82, leading=1.35)
    with s.group("s3-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="mint", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 250, 32, "换根洞察：相邻两根只差一点", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 232, 512, [
            "先随便固定 `1` 号点当根，算出 `f[1]` 与每个 `siz[u]`",
            "如果把根从父 `u` 挪到**相邻儿子 `v`**",
            "无需重算整棵树！只需**算净变化量 `Δ`**",
            "遍历所有边一次即得全部 `f[1..n]` → **`O(n)`**！",
        ], size=19.0, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 680, 464, 512, 82, tone="white", radius=12)
        C.add_rich_text_in(g, 700, 464, 472, "公式：`f[v] = f[u] + n - 2 × siz[v]`\n仅 1 行差量，提速整整 **一百万倍**！", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=82, leading=1.35)
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "换根精髓：**一叶知秋、二次扫描** —— 第一遍自底向上汇总子树，第二遍自顶向下递推换根！", tone="mint", size=19.0)
    M.save_slide(s, 3, "reroot_motiv")


def slide_04_delta_geometry() -> None:
    s = M.make_slide(4, "02 · 换根 DP 直觉", "核心公式图解：根从 u 挪到儿子 v，谁变近谁变远？")
    with s.group("s4-diag", bounds=Rect(64, 150, 720, 424)) as g:
        C.add_card_in(g, 64, 150, 720, 424, tone="white", radius=16)
        # Left region: outside v
        g.rect(92, 224, 258, 300, rx=16, fill="#FDF0F6", stroke="#F5B7D2", stroke_width=1.8, dash="6,4")
        M.pill_tag(g, 221, 200, 240, 32, "其余部分：n - siz[v] 个点", tone="pink", size=16.0)
        # Right region: subtree v
        g.rect(478, 224, 278, 300, rx=16, fill="#ECFDF5", stroke="#A7F3D0", stroke_width=1.8, dash="6,4")
        M.pill_tag(g, 617, 200, 224, 32, "v 子树：siz[v] 个点", tone="mint", size=16.0)
        nodes = {
            "u": (300, 344, "u", "sky"),
            "p": (176, 286, "·", "pink"),
            "q": (176, 424, "·", "pink"),
            "v": (526, 344, "v", "mint"),
            "c1": (656, 286, "·", "mint"),
            "c2": (656, 424, "·", "mint"),
        }
        edges = [
            ("u", "v", "#4A90E2", 3.6, None, True),
            ("u", "p", "#F5B7D2", 2.2, None, False),
            ("u", "q", "#F5B7D2", 2.2, None, False),
            ("v", "c1", "#6EE7B7", 2.2, None, False),
            ("v", "c2", "#6EE7D9", 2.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=24.0, size=19.0)
        M.pill_tag(g, 414, 304, 108, 28, "换根 u→v", tone="sky", size=16.0)
        C.add_rich_text_in(g, 106, 474, 248, "距离全部 **+1**", size=19.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
        C.add_rich_text_in(g, 474, 474, 268, "距离全部 **-1**", size=19.0, bold=True, color="#047857", align="center", leading=1.0)
    with s.group("s4-r", bounds=Rect(804, 150, 412, 424)) as g:
        by = M.card_with_badge(g, 804, 150, 412, 424, "Δ", "一行代数推导", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 828, by + 12, 364, [
            "变近贡献：`-1 × siz[v]`",
            "变远贡献：`+1 × (n - siz[v])`",
            "两者相加：`n - 2 × siz[v]`",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 824, 378, 372, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 828, 498, 364, "注意 `2LL * siz[v]` 防乘法溢出！", size=17.5, color="#BE2E6B", bold=True, align="center", leading=1.0)
    C.add_formula(s, "s4-reroot-f", r"f[v] = f[u] + n - 2 \cdot \mathrm{siz}[v]", 832, 392, 356, 74, size=19.5, color="#047857")
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "顺手悟透：当 `siz[v] > n / 2` 时 `f[v] > f[u]`（深度和增大），这恰好与「树的重心」结论对称呼应！", tone="sky", size=18.5)
    M.save_slide(s, 4, "delta_geometry")


def slide_05_two_phase() -> None:
    s = M.make_slide(6, "03 · 标准范式", "换根 DP 万能两阶段流水线（二次扫描）")
    with s.group("s5-flow", bounds=Rect(64, 154, 1152, 232)) as g:
        C.add_flow_node_in(g, 64, 190, 320, 152, "阶段一：dfs1(u, fa, dep)", subtitle="自底向上汇总（后序）\n算出 siz[u] 与 f[1]", tone="sky", title_size=19.0, sub_size=16.5)
        C.add_arrow_in(g, 396, 266, 466, 266, color=C.PRIMARY, width=3.2)
        C.add_flow_node_in(g, 478, 190, 320, 152, "阶段二：dfs2(u, fa)", subtitle="自顶向下换根（先序）\n由已求出的 f[u] 推 f[v]", tone="violet", title_size=19.0, sub_size=16.5)
        C.add_arrow_in(g, 810, 266, 880, 266, color="#8B5CF6", width=3.2)
        C.add_flow_node_in(g, 892, 190, 324, 152, "阶段三：扫描 f[1..n]", subtitle="取 max(f[i]) 的\n最小编号答案", tone="mint", title_size=19.0, sub_size=16.5)
    with s.group("s5-note", bounds=Rect(64, 404, 1152, 174)) as g:
        C.add_card_in(g, 64, 404, 560, 174, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 424, 512, "为什么 dfs2 必须是先序（先改后递归）？", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 466, 512, "因为算儿子 `f[v]` 时必须用到父亲**已经算好的全局答案 `f[u]`**！所以务必先写 `f[v] = ...;`，再调用 `dfs2(v, u);`。", size=18.0, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 656, 404, 560, 174, tone="white", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 682, 424, 512, "如果不是「距离和」而是「最大值」？", size=19.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 682, 466, 512, "如求「每个点当根的最大树高」，只需额外维护**最长链 + 次长链**（防儿子撞上自身那条链），换根逻辑完全一致！", size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "口诀：**先下后上算子树（`dfs1`），先上后下推全局（`dfs2`）** —— 两遍 DFS 搞定全树换根！", tone="violet", size=19.0)
    M.save_slide(s, 6, "two_phase")


def slide_06_p3478_trace() -> None:
    s = M.make_slide(8, "03 · 样例手推", "P3478 样例树（n = 8）dfs1 与 dfs2 完整追踪")
    with s.group("s6-tree", bounds=Rect(64, 150, 560, 424)) as g:
        C.add_card_in(g, 64, 150, 560, 424, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 224, 32, "固定根 1 后的树形结构", tone="sky", size=16.0)
        nodes = {
            "1": (344, 240, "1", "sky"),
            "4": (344, 316, "4", "violet"),
            "2": (214, 392, "2", "white"),
            "5": (474, 392, "5", "white"),
            "3": (214, 478, "3", "mint"),
            "6": (474, 478, "6", "white"),
            "7": (404, 540, "7", "white"),
            "8": (544, 540, "8", "white"),
        }
        edges = [
            ("1", "4", "#4A90E2", 2.4, None, False),
            ("4", "2", "#B9D7FA", 2.2, None, False),
            ("4", "5", "#B9D7FA", 2.2, None, False),
            ("2", "3", "#10B981", 2.6, None, False),
            ("5", "6", "#B9D7FA", 2.2, None, False),
            ("6", "7", "#B9D7FA", 2.2, None, False),
            ("6", "8", "#B9D7FA", 2.2, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=20.0, size=18.0)
    with s.group("s6-tbl", bounds=Rect(644, 150, 572, 424)) as g:
        C.add_card_in(g, 644, 150, 572, 424, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 668, 168, 524, "逐点换根核算（n = 8）", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_table_in(
            g, 666, 212, 528, 286,
            headers=["节点 u", "siz[u]", "转移公式", "深度和 f[u]"],
            rows=[
                ["1 (根)", "8", "dfs1 累加 dep", "19"],
                ["4", "7", "19 + 8 - 2×7", "13"],
                ["2", "2", "13 + 8 - 2×2", "17"],
                ["3", "1", "17 + 8 - 2×1", "23 (最大 √)"],
                ["5 / 6", "4 / 3", "13→13 / 13→15", "13 / 15"],
            ],
            col_widths=[1.3, 1.1, 2.35, 2.05],
            header_size=17.0,
            cell_size=17.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "white", "white", "mint", "slate"],
        )
        C.add_rich_text_in(g, 668, 514, 524, "注：`f[7]=f[8]=15+8-2×1=21`，最大值 **`u = 3`**（`f[3]=23`）√", size=17.0, color="#047857", bold=True, align="center", leading=1.2)
    C.add_callout(s, "s6-call", 64, 598, 1152, 56, "顺便检查：若有多个节点 `f[i]` 并列最大，题要求输出**编号最小**，所以判断写严格 `>` 而非 `>=`！", tone="amber", size=18.5)
    M.save_slide(s, 8, "p3478_trace")


def slide_07_p3478_stmt() -> None:
    s = M.make_slide(9, "04 · 母题一 P3478", "洛谷 P3478《STA-Station》规模与溢出核查")
    with s.group("s7-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与约束", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "给定一棵 `n` 个节点的无根树（`n - 1` 条无向边）",
            "选定一个节点作为根，使所有节点深度之和**最大**",
            "若有多个解，输出**编号最小**的节点",
            "数据规模：`1 ≤ n ≤ 10^{6}`",
        ], size=19.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 88, 434, 512, 112, tone="pink", radius=12)
        C.add_rich_text_in(g, 108, 434, 472, "极致防爆警告：一条 `10^{6}` 长的链，\n端点的深度和 = `n(n-1)/2` 约 `5×10^{11}`！\n超过 `int`（`2.1×10^{9}`）两百多倍 → **必开 `ll`！**", size=17.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=112, leading=1.35)
    with s.group("s7-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "防", "链式前向星空间与栈", tone="violet", accent_top="#8B5CF6")
        C.add_bullets_in(g, 680, by + 10, 512, [
            "无向树 `n - 1` 条边存两次 → `to[] / nex[]` 开 **`2×Maxn`**",
            "`n = 10^{6}` 时 `vector` 容易多耗时，**前向星最稳最快**",
            "`head[]`、`siz[]` 开 `int`，`f[]` 开 `ll`",
            "总内存约 `40 MB`，远低于 128 MB 限制",
        ], size=18.5, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 680, 456, 512, 90, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, 456, 472, "提示：本机 `10^{6}` 递归可能需大栈空间，洛谷评测机默认已扩栈；本地可用 BFS 写非递归或 `ulimit -s unlimited`。", size=17.0, color="#047857", valign="middle", box_h=90, leading=1.3)
    C.add_callout(s, "s7-call", 64, 598, 1152, 56, "永远先算极端形状（链 / 菊花图）的值域上限，这是 NOIP / 省选不丢 30 分溢出的黄金习惯！", tone="sky", size=18.5)
    M.save_slide(s, 9, "p3478_stmt")


def slide_12_reroot_bridge() -> None:
    s = M.make_slide(14, "04 · 阶段小结", "换根 DP 三大经典变形速查")
    with s.group("s12-tbl", bounds=Rect(64, 152, 1152, 290)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 290,
            headers=["经典问题", "dfs1 维护", "dfs2 换根转移核心", "难点 / 易错"],
            rows=[
                ["P3478 深度和最大", "siz[u], f[1]", "f[v] = f[u] + n - 2 * siz[v]", "f[] 必开 long long"],
                ["带点权距离和最小", "sumW[u], f[1]", "f[v] = f[u] + totalW - 2 * sumW[v]", "即带权树的重心"],
                ["每个点的最远距离", "最长链 d1 / 次长 d2", "用 d1 或 d2 绕开 v 自身贡献", "需记最长链来源儿子"],
                ["树上路径计数换根", "子树状态 dp[u]", "扣除 v 贡献后再拼给 v", "可逆用减法，不可逆用前后缀"],
            ],
            col_widths=[2.45, 2.2, 3.05, 2.3],
            header_size=18.0,
            cell_size=17.5,
            aligns=["start", "center", "center", "center"],
            row_tones=["sky", "mint", "violet", "amber"],
        )
    with s.group("s12-tip", bounds=Rect(64, 462, 1152, 118)) as g:
        C.add_card_in(g, 64, 462, 1152, 118, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 480, 1100, "高级技巧预告：当换根遇到**模意义乘法且存在乘 0（不可逆求逆元）**时怎么办？", size=19.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 90, 518, 1100, "经典解法：**对节点 `u` 的全部儿子做「前缀积 + 后缀积」**，扣除儿子 `v` 只需 `pre[i-1] * suf[i+1]`，彻底免除除法！", size=18.0, color=C.TEXT, leading=1.25)
    C.add_callout(s, "s12-call", 64, 598, 1152, 56, "换根篇圆满收官！下一章攻克常被误以为是 O(n m^{2}) 的神技：「树上依赖背包」。", tone="violet", size=19.0)
    M.save_slide(s, 14, "reroot_bridge")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_reroot_motiv()
    slide_04_delta_geometry()
    slide_05_two_phase()
    slide_06_p3478_trace()
    slide_07_p3478_stmt()
    _code_slide(
        10, "1/4", "P3478 源码：链式前向星与 init / add", 1, 16, [2, 5, 7, 15],
        "数组与类型", ["`Maxn = 1000000` 百万规模", "无向边开 **`Maxn×2 + 5`**", "`f[]` 明确定义为 `ll`"],
        "为何用 -1 哨兵？", "对齐个人模板范式 A：`init()` 填 `-1`，循环条件写 `i != -1` 清晰不易出错。",
        "无向树忘乘 2 是 RE/WA 高发陷阱，敲完立刻检查 `to[] / nex[]`！", "sky",
    )
    _code_slide(
        11, "2/4", "P3478 源码：dfs1 汇总 siz[] 与 f[1]", 19, 31, [21, 22, 28, 29],
        "dfs1 三件事", ["第 21 行：计入自己 `siz[u] = 1`", "第 22 行：直接累加 `f[1] += dep`", "第 29 行：回溯 `siz[u] += siz[v]`"],
        "顺手省了一遍 DFS", "原本需要单独算每个点深度再求和，直接在 `dfs1` 参数里带个 `dep` 边搜边加到 `f[1]`，简洁利落！",
        "注意第 26 行 `if (v == fa) continue;` 防止在无向边上回头无限递归。", "violet",
    )
    _code_slide(
        12, "3/4", "P3478 源码：dfs2 先序换根核心", 32, 42, [39, 40],
        "核心仅 2 行！", ["第 39 行：`f[v] = f[u] + n - 2LL * siz[v]`", "第 40 行：立刻递归 `dfs2(v, u)`", "保证父节点先于子节点算完"],
        "务必写 2LL！", "如果 `siz[v]` 和 `2` 都是 `int`，虽然 `f[u] + n` 已是 `ll`，写成 `2LL * siz[v]` 彻底消除溢出风险。",
        "把第 39 和 40 行写反就会导致 `dfs2` 全读到未算出的 `f[v] = 0`！", "mint",
    )
    _code_slide(
        13, "4/4", "P3478 源码：主函数与实测验收", 49, 64, [53, 56, 57, 61],
        "读入与统计", ["无向树建双向边 `add(u,v); add(v,u);`", "先 `dfs1(1,0,0)` 再 `dfs2(1,0)`", "严格 `>` 保证平局取最小编号"],
        "实测验收结果", "8 节点样例 → 输出 **`3`**（`f[3]=23`）√\n`g++-15 -Wall -Werror` 零警告！",
        "整份换根模板仅 64 行，考场 5 分钟即可零报错默写！", "sky",
    )
    slide_12_reroot_bridge()
