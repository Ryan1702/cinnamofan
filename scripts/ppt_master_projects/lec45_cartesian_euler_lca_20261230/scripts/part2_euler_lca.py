"""Part 2 (Slides 10–23): HISTOGRA Application & Euler-Tour O(1) Online LCA."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_10_apps() -> None:
    s = M.make_slide(10, "04 · 笛卡尔树应用", "学会建树后，三类经典难题瞬间降维秒杀！")
    with s.group("s10-cards", bounds=Rect(64, 152, 1152, 316)) as g:
        specs = [
            ("应用 1 · 极大矩形", "sky", "HISTOGRA / 奶牛浴场", "每个节点 `u` 管辖整棵子树连续区间 `sz[u]`，且 **`h[u]` 是该区间最矮高度** → 最大面积就是 `max(h[u] × sz[u])`！"),
            ("应用 2 · 贡献法计数", "violet", "所有子区间最值之和", "节点 `u` 的左子树 `L` 个、右子树 `R` 个 → 它刚好是 **`(L + 1) × (R + 1)`** 个区间的最小值！"),
            ("应用 3 · 区间分治 DP", "mint", "序列割矩形 / 填色", "沿着最小值劈成左右独立子问题，直接转成**普通树形 DP**（如 CF 1117G、洛谷 P6453）！"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, sub, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 316, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 20, 178, 224, 30, tt, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, 226, cw - 40, sub, size=18.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, x + 20, 272, cw - 40, desc, size=17.5, color=C.TEXT, leading=1.42)
    with s.group("s10-bot", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="amber", radius=14, accent_left="#F59E0B")
        C.add_rich_text_in(g, 90, 488, 1100, "顺手悟透：笛卡尔树把「每个点向左右找到第一个比自己小的边界」这件事**直接固化成了树结构**！", size=18.5, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s10-call", 64, 598, 1152, 56, "下面用 **37 行笛卡尔树 + DFS** 秒杀经典名题 SPOJ《HISTOGRA》（直方图最大矩形）！", tone="sky", size=18.5)
    M.save_slide(s, 10, "apps")


def slide_11_histogra_stmt() -> None:
    s = M.make_slide(11, "04 · 母题二 HISTOGRA", "直方图最大矩形：树上 DFS 一次算齐面积！")
    with s.group("s11-diag", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 174, 290, 30, "样例 h = [2, 1, 4, 5, 1, 3, 3]", tone="violet", size=16.0)
        hs = [2, 1, 4, 5, 1, 3, 3]
        bw, gap, base_y, unit = 56, 10, 470, 38
        sx = 104
        for i, hh in enumerate(hs):
            bx = sx + i * (bw + gap)
            bh = hh * unit
            tn = "mint" if i in (2, 3) else "sky"
            C.add_card_in(g, bx, base_y - bh, bw, bh, tone=tn, radius=6)
            C.add_rich_text_in(g, bx, base_y - bh - 24, bw, str(hh), size=16.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx, base_y + 8, bw, str(i + 1), size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
        # Highlight 4x2=8 rectangle across columns 3 & 4
        rx = sx + 2 * (bw + gap)
        rw = 2 * bw + gap
        g.rect(rx, base_y - 4 * unit, rw, 4 * unit, fill="none", stroke="#E86CA0", stroke_width=3.2, rx=4)
        M.pill_tag(g, 344, 528, 300, 28, "最佳：位置 3–4 高度 4 × 宽 2 = 8 √", tone="mint", size=16.0)
    with s.group("s11-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "妙", "一行公式直接出最大矩形", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 680, by + 16, 512, [
            "节点 `u` 的子树大小 `sz[u] = 1 + dfs(ls[u]) + dfs(rs[u])`",
            "子树内所有柱子高度都 **≥ `h[u]`**！",
            "以 `h[u]` 为高的最大矩形宽恰好就是 **`sz[u]`**",
            "全局答案：**`ans = max(ans, 1LL × h[u] × sz[u])`**",
        ], size=18.0, bullet_color="#10B981", space_after=15)
        C.add_card_in(g, 680, 456, 512, 86, tone="pink", radius=12)
        C.add_rich_text_in(g, 700, 456, 472, "提醒：即使 `h[i]` 只有 `10^{9}`、`n = 10^{5}`，\n面积可达 **`10^{14}`**，必须乘 `1LL *`！", size=17.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=86, leading=1.68)
    C.add_callout(s, "s11-call", 64, 598, 1152, 56, "仅需把 P5854 的建树代码加一个 **6 行 `dfs(st[1])`**，直接横扫直方图与奶牛浴场！", tone="mint", size=18.5)
    M.save_slide(s, 11, "histogra_stmt")


def slide_15_euler_vs_dfn() -> None:
    s = M.make_slide(15, "05 · 欧拉序 vs DFS 序", "一字之差威力剧增：为什么欧拉序要记 2n - 1 个点？")
    with s.group("s15-tbl", bounds=Rect(64, 152, 1152, 266)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 266,
            headers=["序列类型", "何时记录节点 u？", "总长度", "核心本领"],
            rows=[
                ["DFS 序（第 44 讲）", "仅进入 `u` 时记录 1 次", "`n`", "子树拉平成 `[dfn[u], out[u]]`"],
                ["欧拉序（本讲）", "进入记录 1 次，**每次从儿子返回再记 1 次！**", "**`2n - 1`**", "把任意两点 LCA 变成 **RMQ**！"],
            ],
            col_widths=[2.4, 3.6, 1.3, 2.7],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "mint"],
        )
    with s.group("s15-tip", bounds=Rect(64, 442, 1152, 132)) as g:
        C.add_card_in(g, 64, 442, 1152, 132, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 442, 1100, "直观理解：每次从儿子 `v` 回溯到父亲 `u` 时，笔尖在树上**又路过了一次 `u`**，于是 `u` 必定夹在左右两棵子树中间！\n这就是 **`lca(u, v)` 必然出现在 `pos[u]` 与 `pos[v]` 之间、且深度最浅**的几何原因！", size=18.0, color=C.TEXT, valign="middle", box_h=132, leading=1.42)
    C.add_callout(s, "s15-call", 64, 598, 1152, 56, "关键数组大小：因为长度是 `2n - 1`，`eul[]`、`st[][]`、`lg2[]` 全都要开 `Maxn * 2 + 5`！", tone="pink", size=18.5)
    M.save_slide(s, 15, "euler_vs_dfn")


def slide_16_euler_trace() -> None:
    s = M.make_slide(16, "05 · 样例追踪", "P3379 样例（根 = 4）：欧拉序与深度对照表")
    with s.group("s16-top", bounds=Rect(64, 152, 1152, 232)) as g:
        C.add_card_in(g, 64, 152, 1152, 232, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 166, 296, 30, "根 s = 4（边 1-3, 1-5, 1-4, 2-4）", tone="sky", size=16.0)
        C.add_array_strip_in(
            g, 92, 224, ["4", "1", "3", "1", "5", "1", "4", "2", "4"],
            indices=["1(d1)", "2(d2)", "3(d3)", "4(d2)", "5(d3)", "6(d2)", "7(d1)", "8(d2)", "9(d1)"],
            tones=["violet", "sky", "mint", "sky", "mint", "sky", "violet", "amber", "violet"],
            cell_w=104, cell_h=56, gap=14, center_in=(92, 1096), val_size=21.0,
        )
        C.add_rich_text_in(g, 92, 336, 1096, "首次出现位置：`pos[4] = 1` · `pos[1] = 2` · `pos[3] = 3` · `pos[5] = 5` · `pos[2] = 8`", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    with s.group("s16-bot", bounds=Rect(64, 404, 1152, 170)) as g:
        C.add_table_in(
            g, 64, 404, 1152, 170,
            headers=["询问 (u, v)", "区间 [pos[u], pos[v]]", "区间内经过点", "深度最浅节点"],
            rows=[
                ["(3, 5)", "[3, 5]", "3(d3), 1(d2), 5(d3)", "**1** √"],
                ["(3, 2)", "[3, 8]", "3, 1, 5, 1, 4(d1), 2", "**4** √"],
                ["(1, 2)", "[2, 8]", "1, 3, 1, 5, 1, 4(d1), 2", "**4** √"],
            ],
            col_widths=[2.0, 2.5, 3.5, 2.0],
            header_size=17.5,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "violet", "sky"],
        )
    C.add_callout(s, "s16-call", 64, 598, 1152, 56, "因为树上有 `5` 个点，欧拉序长度恰好是 **`2 × 5 - 1 = 9`**！一格不多一格不少！", tone="mint", size=19.0)
    M.save_slide(s, 16, "euler_trace")


def slide_17_why_min_depth() -> None:
    s = M.make_slide(17, "05 · 严谨证明", "两行证明：为什么 [pos[u], pos[v]] 最浅点必是 LCA？")
    with s.group("s17-cols", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_card_in(g, 64, 152, 560, 316, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 240, 32, "① 不可能比 lca 更浅", tone="mint", size=16.0)
        C.add_rich_text_in(g, 88, 228, 512, "在 DFS 离开 `lca(u, v)` 之前，它的整棵子树（包含 `u` 和 `v`）都必须走完！\n因此从 `pos[u]` 到 `pos[v]` 期间，DFS **从未走出 `lca(u, v)` 的子树** → 任何经过点的深度都 **`≥ dep[lca]`**！", size=18.0, color=C.TEXT, leading=1.45)
        C.add_card_in(g, 656, 152, 560, 316, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 680, 174, 240, 32, "② 必然至少经过 lca 一次", tone="violet", size=16.0)
        C.add_rich_text_in(g, 680, 228, 512, "• 若 `u` 是 `v` 祖先：`pos[u]` 本身就是 `lca`！\n• 若分处不同子树：走完 `u` 子树必须**回溯到 `lca`**，再钻进 `v` 子树 → 途中必记录一次 `lca`！", size=18.0, color=C.TEXT, leading=1.45)
    with s.group("s17-bot", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "结论：深度最小值 **`dep[w]` 存在且唯一达到 `dep[lca]`**，并且取的是**节点编号 `w`**（用 `better(a, b)` 比较深度）！", size=18.5, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s17-call", 64, 598, 1152, 56, "小提醒：其实 `pos[u]` 记首次或末次出现都可以，因为不管哪次都在 `lca` 子树之内！", tone="sky", size=18.5)
    M.save_slide(s, 17, "why_min_depth")


def slide_18_st_rmq() -> None:
    s = M.make_slide(18, "05 · O(1) 查询", "ST 表重叠覆盖：查一次 LCA 真的只需 1 次比较！")
    with s.group("s18-top", bounds=Rect(64, 152, 1152, 232)) as g:
        C.add_card_in(g, 64, 152, 1152, 232, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 240, 30, "可重复贡献性质（min/dep）", tone="mint", size=16.0)
        C.add_rich_text_in(g, 88, 224, 1104, "对区间 `[l, r]`，令 `k = ⌊log_{2}(r - l + 1)⌋`，用**两段长度均为 `2^{k}` 的区间**完全盖住它（允许重叠！）：", size=18.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 130, 276, 1020, 82, tone="mint", radius=12)
        C.add_rich_text_in(g, 150, 276, 980, "lca(u, v) = better( st[k][l],  st[k][r - (1 << k) + 1] )", size=21.5, bold=True, color="#047857", latin_font=C.F_CODE, align="center", valign="middle", box_h=82, leading=1.0)
    with s.group("s18-bot", bounds=Rect(64, 404, 1152, 170)) as g:
        C.add_card_in(g, 64, 404, 560, 170, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 428, 512, "为什么不能用 ST 表求区间和？", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 468, 512, "因为重叠部分会被算两次！而求**最浅节点**满足 `min(x, x) = x`（幂等律），重叠一百次答案也完全正确！", size=17.5, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 656, 404, 560, 170, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 682, 428, 512, "记住预处理 lg2[]！", size=19.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 682, 468, 512, "千万别在查询循环里调浮点 `log2()`（慢且可能有精度误差）；\n用 **`lg2[i] = lg2[i >> 1] + 1`** 线性递推零误差！", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s18-call", 64, 598, 1152, 56, "顺手核对：查询前令 `l = pos[u], r = pos[v]`，若 `l > r` 务必先 **`swap(l, r)`**！", tone="amber", size=19.0)
    M.save_slide(s, 18, "st_rmq")


def build_part2() -> None:
    slide_10_apps()
    slide_11_histogra_stmt()
    M.add_code_slide(
        12, "04 · 母题二代码 (1/3)", "HISTOGRA 源码：DFS 求子树宽与最大面积", "histo_code1",
        M.HISTOGRA_CODE, "histogra_cart.cpp", 1, 14, [5, 7, 11, 12],
        "极简后序统计", ["第 11 行：`sz = 1 + dfs(ls[u]) + dfs(rs[u])`", "第 12 行：`1LL * h[u] * sz` 更新答案", "空儿子 `u == 0` 直接返回 `0`"],
        "为何不需额外存 l[], r[]？", "笛卡尔树子树天然是一段连续区间，它的左右边界总跨度就是 **`sz[u]`**！",
        "写完检查：`ans` 必须是 **`long long`**，防面积超过 `2 × 10^{9}`！", "sky",
    )
    M.add_code_slide(
        13, "04 · 母题二代码 (2/3)", "HISTOGRA 源码：复用右链单调栈建树", "histo_code2",
        M.HISTOGRA_CODE, "histogra_cart.cpp", 15, 26, [24, 25, 26],
        "完全同源模板", ["直接复用 P5854 的 `k = top` 退栈循环", "数组开 `Maxn = 100000`", "遇更矮柱子立即弹出栈顶"],
        "若题目有多组数据？", "多测记得每轮清空 `ls[1..n] = rs[1..n] = 0` 与 `ans = 0`！",
        "一份建树模板吃遍极大矩形、区间最值与计数题！", "violet",
    )
    M.add_code_slide(
        14, "04 · 母题二代码 (3/3)", "HISTOGRA 源码：从 st[1] 启动与验收", "histo_code3",
        M.HISTOGRA_CODE, "histogra_cart.cpp", 27, 37, [28, 30, 34],
        "树根必为 st[1]", ["第 28/30 行：挂好右儿子与左儿子", "第 34 行：直接调用 **`dfs(st[1])`**", "整份代码仅 **37 行**！"],
        "实测验收结果", "样例 `7 / 2 1 4 5 1 3 3` → **`8`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "掌握笛卡尔树后，以后连单调栈左右边界都多了一种树形视角！", "mint",
    )
    slide_15_euler_vs_dfn()
    slide_16_euler_trace()
    slide_17_why_min_depth()
    slide_18_st_rmq()
    M.add_code_slide(
        19, "05 · O(1) LCA 代码 (1/5)", "欧拉序 + ST 表：双倍数组空间声明", "elca_code1",
        M.EULER_LCA_CODE, "euler_lca.cpp", 1, 15, [5, 6],
        "切记双倍数组", ["`eul[Maxn * 2 + 5]` 存欧拉序", "`st[21][2n+5]`（2^{20} > 10^{6}）", "`lg2[Maxn * 2 + 5]` 存整数对数"],
        "为何 st 把 k 放第一维？", "同一行 `k` 连续访问 `st[k][l]` 与 `st[k][r-(1<<k)+1]`，缓存命中更高！",
        "记住：`st[k][i]` 第一维放 `21` 比放第二维快一倍！", "sky",
    )
    M.add_code_slide(
        20, "05 · O(1) LCA 代码 (2/5)", "欧拉序 + ST 表：记录进出欧拉序", "elca_code2",
        M.EULER_LCA_CODE, "euler_lca.cpp", 16, 30, [16, 17, 24, 29],
        "与 DFS 序唯一区别", ["第 16–17 行：进点记 `eul[++len] = u; pos[u] = len;`", "第 24 行：**回溯完儿子再记 `eul[++len] = u;`**", "第 29 行：`better()` 返回更浅节点"],
        "为何存节点编号不存深度？", "因为题面要输出的是 **`lca` 的节点编号**；若只存深度，就不知道对应哪个点！",
        "把 `better(a, b)` 抽出来，建表与查询共用零写错。", "violet",
    )
    M.add_code_slide(
        21, "05 · O(1) LCA 代码 (3/5)", "欧拉序 + ST 表：预处理 lg2[] 与倍增表", "elca_code3",
        M.EULER_LCA_CODE, "euler_lca.cpp", 31, 43, [34, 39, 41],
        "线性 lg2 + ST 建表", ["第 34 行：`lg2[i] = lg2[i >> 1] + 1`", "第 39 行：`h = 1 << (k - 1)` 防长行", "第 41 行：两半取更浅节点 `better`"],
        "边界 len - (1 << k) + 1", "写错少 `+ 1` 会漏掉欧拉序最后一个元素 `eul[len]`，务必反复核对！",
        "记住：建表时外层是 `k`，内层是 `i`（先小步再大步）！", "amber",
    )
    M.add_code_slide(
        22, "05 · O(1) LCA 代码 (4/5)", "欧拉序 + ST 表：真 O(1) 查询与读树", "elca_code4",
        M.EULER_LCA_CODE, "euler_lca.cpp", 44, 58, [47, 48, 49, 50],
        "查询只要 5 行！", ["第 47–48 行：`l > r` 时先 `swap(l, r)`", "第 49 行：`k = lg2[r - l + 1]`", "第 50 行：一次 `better()` 直接返回！"],
        "到底有多快？", "50 万次查询仅需几毫秒 —— **比倍增 LCA 快 4–8 倍**！",
        "写完检查：`r - (1 << k) + 1` 末尾的 **`+ 1`** 千万别漏。", "mint",
    )
    M.add_code_slide(
        23, "05 · O(1) LCA 代码 (5/5)", "欧拉序 + ST 表：主函数串联与验收", "elca_code5",
        M.EULER_LCA_CODE, "euler_lca.cpp", 59, 74, [65, 66, 71],
        "三步标准流程", ["读入 `n - 1` 条无向边", "第 65 行：从指定根 `s` 启动 `dfs(s, 0)`", "第 66 行：`buildST()`，随后 `O(1)` 回答"],
        "实测验收结果", "P3379 官方样例（`5 5 4`）：\n输出 **`4 4 1 4 4`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "74 行真 `O(1)` 在线 LCA 模板正式入库！", "mint",
    )
