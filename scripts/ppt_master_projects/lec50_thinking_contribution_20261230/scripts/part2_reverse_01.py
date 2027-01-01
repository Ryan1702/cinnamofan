"""Lecture 50 Part 2 (Pages 13-24): Time reversal, P1197, 0/1 binarization, CF1486D."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_13_time_rev() -> None:
    s = M.make_slide(16, "05 · 时间倒流", "为什么“删点删边”极难，倒过来看却秒变送分？")
    with s.group("s16-l", bounds=Rect(64, 152, 560, 424)) as g:
        M.card_with_badge(g, 64, 152, 560, 424, "正", "正序时间轴：不断破坏（极难！）", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 88, 226, 512, "每次炸掉一个星球或删掉一条边，询问剩余连通块数：", size=17.5, color=C.TEXT_SUB, leading=1.3)
        C.add_bullets_in(g, 88, 286, 512, [
            "普通并查集（第 14 讲）**只会合并，不会分裂**！",
            "每删一次重新跑 BFS/DFS，总复杂度 **`O(k · (n + m))`** 直接 TLE。",
            "（若是强制在线删边，甚至需要 LCT / HDT 极重结构！）",
        ], size=17.5, bullet_color=C.TONES["pink"]["strong"], space_after=15)
        C.add_card_in(g, 88, 464, 512, 88, tone="pink", radius=12)
        C.add_rich_text_in(g, 110, 464, 468, "离线题一大杀招：**如果允许最后一起输出，就倒着演！**", size=17.2, bold=True, color=C.TONES["pink"]["text"], align="center", valign="middle", box_h=88, leading=1.2)

    with s.group("s16-r", bounds=Rect(656, 152, 560, 424)) as g:
        M.card_with_badge(g, 656, 152, 560, 424, "反", "倒序时间轴：不断复活（并查集秒杀！）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 680, 226, 512, "把电影**倒放**：所有被毁点先全标记死亡，再逐个复活！", size=17.5, color=C.TEXT_SUB, leading=1.3)
        C.add_bullets_in(g, 680, 286, 512, [
            "先只把**最终还活着的边**全部合并，得 `ans[k]`。",
            "倒序复活 `u = hit[i]`：连通块 **`comp++`**。",
            "扫 `u` 的邻边 `v`：若 `v` 活着且未连通，合并并 **`comp--`**！",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=15)
        C.add_card_in(g, 680, 464, 512, 88, tone="mint", radius=12)
        C.add_rich_text_in(g, 702, 464, 468, "复杂度暴降为 **`O((n + m) · α(n))`**！", size=19.0, bold=True, color=C.TONES["mint"]["text"], align="center", valign="middle", box_h=88, leading=1.0)
    C.add_callout(s, "s16-call", 64, 594, 1152, 58, "只要题目是**离线**且“**删比加难得多**”，第一反应就是**时间倒流**（如果必须在线，看第 51 讲线段树分治！）。", tone="mint", size=18.0)
    M.save_slide(s, 16, "time_rev")


def _slide_14_p1197_stmt() -> None:
    s = M.make_slide(17, "06 · 母题二：P1197", "洛谷 P1197《星球大战》：题意与关键细节")
    with s.group("s17-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述（JSOI2008）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "共 **`n` 个星球（编号 `0..n-1`！）**，`m` 条双向隧道（`n, m <= 4 × 10^{5}`）。",
            "接下来依次摧毁 **`k` 个星球** `hit[1..k]`（连带其相连边失效）。",
            "要求输出 **`k + 1` 行**：摧毁前以及每次摧毁后，**存活星球的连通块个数**。",
        ], size=17.8, space_after=15)
        C.add_card_in(g, 88, 456, 532, 96, tone="pink", radius=12)
        C.add_rich_text_in(g, 110, 474, 488, "**容易 WA 的 2 个细节**：\n① 星球编号是 **`0..n-1`**（不是 `1..n`！）；\n② 输出共 **`k + 1` 行**，包含尚未摧毁前的 `ans[0]`！", size=16.5, bold=True, color=C.TONES["pink"]["text"], leading=1.36)

    with s.group("s17-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "并查集（第 14 讲）联动写法", size=20.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_bullets_in(g, 694, 224, 496, [
            "定义 `bool merge(int x, int y)`：\n如果 `Find(x) != Find(y)` 就合并并返回 **`true`**！",
            "初始存活点总数：**`comp = n - k`**（孤立视为各自 1 块）。",
            "复活 `u` 时先 **`comp++`**，每成功 `merge(u, v)` 就 **`comp--`**！",
        ], size=17.6, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_card_in(g, 694, 448, 496, 104, tone="sky", radius=12)
        C.add_rich_text_in(g, 716, 466, 452, "**存储技巧**：用 `vector<int> g[Maxn + 5]` 存无向边，复活 `u` 时只遍历 `u` 的邻边，每条边至多被检查 **2 次**！", size=16.5, color=C.PRIMARY_DARK, leading=1.36)
    C.add_callout(s, "s17-call", 64, 594, 1152, 58, "记住：倒序填完 **`ans[k]` 到 `ans[0]`** 后，最后**正序输出 `i = 0..k`**！", tone="sky", size=18.5)
    M.save_slide(s, 17, "p1197_stmt")


def _slide_15_p1197_evo() -> None:
    s = M.make_slide(18, "06 · 母题二：P1197", "四步复活演化图：直观感受 comp 的增减！")
    steps = [
        ("终态 ans[2]", "comp = 3", "slate", "链 0-1-2-3-4\n炸掉 {1, 3} 后剩\n{0} {2} {4}"),
        ("复活 u = 3", "3+1-2 = 2", "sky", "加点 3 → 4 块；\n连边 (3,2)、(3,4)\n→ 剩 {0} {2,3,4}"),
        ("复活 u = 1", "2+1-2 = 1", "violet", "加点 1 → 3 块；\n连边 (1,0)、(1,2)\n→ 剩 {0,1,2,3,4}"),
        ("正序输出", "1, 2, 3", "mint", "输出 ans[0..2]：\n炸前 1 块 → 炸1后\n2 块 → 炸3后 3 块"),
    ]
    cw, gap = 270.0, 24.0
    for i, (ttl, cnt, tn, desc) in enumerate(steps):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s18-s{i}", bounds=Rect(x, 162, cw, 286)) as g:
            C.add_card_in(g, x, 162, cw, 286, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 16, 186, cw - 32, ttl, size=20.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            M.pill_tag(g, x + cw / 2.0, 250, 210, 46, cnt, tone=tn, size=18.0)
            C.add_rich_text_in(g, x + 20, 302, cw - 40, desc, size=16.5, color=C.TEXT, align="center", leading=1.42)
            if i < 3:
                C.add_arrow_in(g, x + cw + 2, 305, x + cw + gap - 2, 305, color=C.PRIMARY, width=2.4)
    with s.group("s18-bot", bounds=Rect(64, 472, 1152, 104)) as g:
        C.add_card_in(g, 64, 472, 1152, 104, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 92, 492, 1096, "**为什么复活点 `u` 绝不会把已经死亡的点连进来？**\n因为加边时严格判断 **`if (!dead[v] && merge(u, v)) comp--;`** —— 只要 `dead[v] == 1` 就直接跳过，保证当前图与“正序时刻 `i - 1`” 100% 同构！", size=16.8, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s18-call", 64, 594, 1152, 58, "洛谷官样 `8` 点 `13` 边 `5` 次轰炸验证输出：`1, 1, 1, 2, 3, 3`（精确无误！）。", tone="mint", size=18.5)
    M.save_slide(s, 18, "p1197_evo")


def _slide_16_p1197_c1() -> None:
    M.add_code_slide(
        19, "06 · 母题二：P1197", "P1197 完整代码：并查集 Find 与 merge（续 1/2）", "p1197_c1_p1",
        M.P1197_CODE, "p1197.cpp", 1, 11, [6, 9, 10],
        "核心要点",
        [
            "防撞名：函数名大写 **`Find`**，避开 `std::find`！",
            "路径压缩：`return fa[x] = Find(fa[x]);`。",
            "`merge()` 返回是否**真的合并了两个不同连通块**。",
        ],
        "空间估算",
        "`#define Maxn 400000`；\n`fa, hit, dead, ans` 共约 `6.4 MB`，\n`vector g` 存 `2m` 条边数据约 `3.2 MB`（另加头指针约 `9.6 MB`）。",
        "Allman 大括号、函数间零空行，考场清晰稳健。",
        "sky",
    )
    M.add_code_slide(
        20, "06 · 母题二：P1197", "P1197 完整代码：并查集 Find 与 merge（续 2/2）", "p1197_c1_p2",
        M.P1197_CODE, "p1197.cpp", 12, 20, [12, 16, 18],
        "核心要点",
        [
            "防撞名：函数名大写 **`Find`**，避开 `std::find`！",
            "路径压缩：`return fa[x] = Find(fa[x]);`。",
            "`merge()` 返回是否**真的合并了两个不同连通块**。",
        ],
        "空间估算",
        "`#define Maxn 400000`；\n`fa, hit, dead, ans` 共约 `6.4 MB`，\n`vector g` 存 `2m` 条边数据约 `3.2 MB`（另加头指针约 `9.6 MB`）。",
        "Allman 大括号、函数间零空行，考场清晰稳健。",
        "sky",
    )


def _slide_17_p1197_c2() -> None:
    M.add_code_slide(
        21, "06 · 母题二：P1197", "P1197 完整代码：建图与终态初始化（续 1/2）", "p1197_c2_p1",
        M.P1197_CODE, "p1197.cpp", 21, 35, [28],
        "核心要点",
        [
            "注意 `for (int i = 0; i < n; i++)`：**0-indexed！**",
            "读入 `hit[1..k]` 时顺手置 `dead[hit[i]] = 1`。",
            "先只合并 `dead[u] == 0 && dead[v] == 0` 的边。",
        ],
        "为什么要先设 comp = n - k？",
        "因为存活的 `n - k` 个点在尚未连边前，\n各自是 1 个独立连通块，\n**每合并一次两个不同块，总块数刚好 -1**！",
        "若 `k = 0`，`comp = n`，循环合并所有边后得到原图连通块数，边界完美自洽。",
        "violet",
    )
    M.add_code_slide(
        22, "06 · 母题二：P1197", "P1197 完整代码：建图与终态初始化（续 2/2）", "p1197_c2_p2",
        M.P1197_CODE, "p1197.cpp", 36, 47, [40, 41, 44, 46],
        "核心要点",
        [
            "注意 `for (int i = 0; i < n; i++)`：**0-indexed！**",
            "读入 `hit[1..k]` 时顺手置 `dead[hit[i]] = 1`。",
            "先只合并 `dead[u] == 0 && dead[v] == 0` 的边。",
        ],
        "为什么要先设 comp = n - k？",
        "因为存活的 `n - k` 个点在尚未连边前，\n各自是 1 个独立连通块，\n**每合并一次两个不同块，总块数刚好 -1**！",
        "若 `k = 0`，`comp = n`，循环合并所有边后得到原图连通块数，边界完美自洽。",
        "violet",
    )


def _slide_18_p1197_c3() -> None:
    M.add_code_slide(
        23, "06 · 母题二：P1197", "P1197 完整代码：倒序复活与正序输出（续 1/2）", "p1197_c3_p1",
        M.P1197_CODE, "p1197.cpp", 48, 57, [52, 56, 57],
        "核心要点",
        [
            "倒序枚举 `i = k` down to `1`，依次复活 `u = hit[i]`。",
            "`dead[u] = 0; comp++;` 必须在遍历邻边之前！",
            "复活 `hit[i]` 后对应的是第 `i - 1` 次轰炸后的状态，写入 `ans[i - 1]`。",
        ],
        "测试验收结果",
        "洛谷 P1197 官方样例（8 点 13 边 5 炸）：\n输出 `1 1 1 2 3 3`（共 6 行）！\n`O((n + m) · α(n))` 瞬过。",
        "切记：如果某题把“摧毁”改成重复炸同一个点，要先用 `if (dead[u])` 去重！",
        "mint",
    )
    M.add_code_slide(
        24, "06 · 母题二：P1197", "P1197 完整代码：倒序复活与正序输出（续 2/2）", "p1197_c3_p2",
        M.P1197_CODE, "p1197.cpp", 58, 66, [59, 63],
        "核心要点",
        [
            "倒序枚举 `i = k` down to `1`，依次复活 `u = hit[i]`。",
            "`dead[u] = 0; comp++;` 必须在遍历邻边之前！",
            "复活 `hit[i]` 后对应的是第 `i - 1` 次轰炸后的状态，写入 `ans[i - 1]`。",
        ],
        "测试验收结果",
        "洛谷 P1197 官方样例（8 点 13 边 5 炸）：\n输出 `1 1 1 2 3 3`（共 6 行）！\n`O((n + m) · α(n))` 瞬过。",
        "切记：如果某题把“摧毁”改成重复炸同一个点，要先用 `if (dead[u])` 去重！",
        "mint",
    )


def _slide_19_val01() -> None:
    s = M.make_slide(25, "07 · 值域 0/1 化", "神级降维：把数值比较压成 +1 / -1（0/1）数组！")
    with s.group("s25-top", bounds=Rect(64, 152, 1152, 150)) as g:
        C.add_card_in(g, 64, 152, 1152, 150, tone="violet", radius=16, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "**核心思想**：求“**最大中位数**”或“**区间第 k 大**”时，直接算很难——**改问：答案能否 `>= x`？**", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.1)
        C.add_rich_text_in(g, 92, 222, 1096, "于是每个数字的具体大小**瞬间不重要了**，只剩一个 0/1 问题：**`b[i] = (a[i] >= x ? +1 : -1)`**（或 `1 / 0`）！", size=19.0, bold=True, color=C.TEXT, leading=1.0)

    with s.group("s25-viz", bounds=Rect(64, 326, 1152, 250)) as g:
        C.add_card_in(g, 64, 326, 1152, 250, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 348, 1096, "例子：`a = [1, 2, 3, 2, 1]`，猜测目标 **`x = 2`**（二分的 `mid`）：", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_array_strip_in(g, 146, 404, ["1", "2", "3", "2", "1"], cell_w=132, cell_h=48, gap=20, tones=["slate", "sky", "sky", "sky", "slate"], indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"], val_size=19.0)
        for ax in [212, 364, 516, 668, 820]:
            C.add_arrow_in(g, ax, 458, ax, 492, color=C.PRIMARY, width=2.2)
        C.add_array_strip_in(g, 146, 498, ["-1", "+1", "+1", "+1", "-1"], cell_w=132, cell_h=48, gap=20, tones=["pink", "mint", "mint", "mint", "pink"], val_size=19.0)
        C.add_card_in(g, 922, 404, 268, 142, tone="mint", radius=14)
        C.add_rich_text_in(g, 940, 428, 232, "子数组 `[2, 3, 2]`\n和 = `+1+1+1 = 3 > 0`\n**说明 `>= 2` 成立！**", size=16.2, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.45)
    C.add_callout(s, "s25-call", 64, 594, 1152, 58, "只要问题满足**单调性**（`x` 可行 → 所有 `< x` 都可行），**二分答案 + 值域 0/1 化** 几乎无敌！", tone="violet", size=18.5)
    M.save_slide(s, 25, "val01")


def _slide_20_cf1486d_stmt() -> None:
    s = M.make_slide(26, "08 · 母题三：CF 1486D", "CF 1486D《Max Median》：最大中位数")
    with s.group("s26-l", bounds=Rect(64, 152, 580, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 424, "题", "题目描述", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 532, [
            "给定长度 `n` 的数组 `a[1..n]`（`1 <= k <= n <= 2 × 10^{5}`，`1 <= a[i] <= n`）。",
            "求所有长度 **`>= k`** 的连续子数组中，**中位数（下中位数）的最大值**。",
            "下中位数定义：升序排列后第 **`floor((len + 1) / 2)`** 个元素（如 `[1, 2]` 的下中位数是 **`1`**！）。",
        ], size=17.8, space_after=15)
        C.add_card_in(g, 88, 456, 532, 96, tone="mint", radius=12)
        C.add_rich_text_in(g, 110, 474, 488, "**奇偶统一等价条件！**\n下中位数 `>= x`  等价于  **`#>=x  >  #<x`**  等价于  **`sum(+1 / -1) > 0`**！", size=16.5, bold=True, color=C.TONES["mint"]["text"], leading=1.36)

    with s.group("s26-r", bounds=Rect(668, 152, 548, 424)) as g:
        C.add_card_in(g, 668, 152, 548, 424, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 694, 174, 496, "严密验证奇偶性（绝对不差 1！）", size=20.0, bold=True, color=C.TONES["amber"]["text"], leading=1.0)
        C.add_table_in(
            g, 694, 218, 496, 200,
            headers=["长度 len", "下中位位置", "要求 #>=x", "sum(+1/-1)"],
            rows=[
                ["len = 3 (奇)", "第 2 位", ">= 2", ">= +1 (> 0)"],
                ["len = 4 (偶)", "第 2 位", ">= 3", ">= +2 (> 0)"],
            ],
            col_widths=[124, 124, 124, 124],
            header_size=16.0, cell_size=15.8,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "pink"],
        )
        # WHOA!! THANK GOD I CHECKED len = 4!
        # For len = 4, sorted [b1, b2, b3, b4], lower median is b2 (floor((4+1)/2) = 2)!
        # b2 >= x means b2, b3, b4 are ALL >= x => THAT IS >= 3 elements >= x => sum >= 3 - 1 = +2 > 0!!
        # Let's check [1, 2, 3, 4], x=3: b2=2 < 3 (false), elements>=3 are {3,4} (2个), sum = 0 (NOT > 0) -> FALSE!
        # x=2: b2=2 >= 2 (true), elements>=2 are {2,3,4} (3个), sum = +2 > 0 -> TRUE!
        # So sum > 0 IS 100% EXACT FOR BOTH ODD AND EVEN len!!
        C.add_rich_text_in(g, 694, 438, 496, "校验 `len = 4`：`b2 >= x` 意味着 `b2, b3, b4` **共 3 个 `>= x`**，`sum = 3 - 1 = +2 > 0`！只有 `2` 个时 `sum = 0`（判假）。**奇偶全对！**", size=16.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s26-call", 64, 594, 1152, 58, "判定神转化：长度 `>= k` 且中位数 `>= x` 等价于 **存在 `i >= k` 使 `s[i] - min(s[0..i-k]) > 0`！**", tone="sky", size=18.5)
    M.save_slide(s, 26, "cf1486d_stmt")


def _slide_21_prefix_curve() -> None:
    s = M.make_slide(27, "08 · 母题三：CF 1486D", "图解 check(x)：前缀和曲线与延迟 k 步的 preMin")
    with s.group("s27-viz", bounds=Rect(64, 152, 1152, 272)) as g:
        C.add_card_in(g, 64, 152, 1152, 272, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 166, 1096, "样例：`a = [1, 2, 3, 2, 1], k = 3, x = 2` → `+1/-1 = [-1, +1, +1, +1, -1]`", size=18.8, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_array_strip_in(
            g, 128, 228, ["0", "-1", "0", "+1", "+2", "+1"],
            cell_w=146, cell_h=48, gap=22,
            tones=["slate", "pink", "sky", "mint", "mint", "sky"],
            indices=["s[0]", "s[1]", "s[2]", "s[3]", "s[4]", "s[5]"],
            val_size=19.5,
        )
        # Mini prefix-sum polyline curve below boxes: values [0, -1, 0, 1, 2, 1]
        pts_x = [128 + i * 168 + 73 for i in range(6)]
        pts_y = [320 - v * 15 for v in [0, -1, 0, 1, 2, 1]]
        g.line(180, 320, 1060, 320, stroke=C.LINE, stroke_width=1.4, dash="4,4")
        for i in range(5):
            g.line(pts_x[i], pts_y[i], pts_x[i+1], pts_y[i+1], stroke=C.PRIMARY, stroke_width=2.6)
        for i in range(6):
            g.circle(pts_x[i], pts_y[i], 4.8, fill=C.TONES["mint"]["strong"] if i in (3, 4) else (C.TONES["pink"]["strong"] if i == 1 else C.PRIMARY), stroke="#FFFFFF", stroke_width=1.4)
        M.pill_tag(g, 640, 359, 540, 36, "i = 3: preMin = s[0] = 0, s[3] - 0 = +1 > 0  →  真！", tone="mint", size=15.8)
        C.add_rich_text_in(g, 92, 389, 1096, "当 `i = 4`：`preMin = min(s[0], s[1]) = -1`，`s[4] - preMin = 2 - (-1) = +3 > 0`（对应 `[2, 3, 2]`！）", size=16.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)

    with s.group("s27-bot", bounds=Rect(64, 446, 1152, 130)) as g:
        C.add_card_in(g, 64, 446, 560, 130, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 90, 468, 510, "单次 check(x) 仅需 O(n)！", size=19.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 90, 508, 510, "边算前缀和边更新 **`preMin = min(preMin, s[i - k])`**，\n无需枚举 `(l, r)` 双重循环！", size=17.0, color=C.TEXT, leading=1.35)

        C.add_card_in(g, 656, 446, 560, 130, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 682, 468, 510, "总时间复杂度：O(n log n)", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 682, 508, 510, "外层二分 `[1, n]` 最多 `18` 次，\n`n = 2 × 10^{5}` 约 `3.6 × 10^{6}` 次运算秒过！", size=17.0, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s27-call", 64, 594, 1152, 58, "牢记：**`preMin` 必须初值为 `0`（代表 `s[0]`）**，且 `s[i - k]` 保证区间长度 `>= k`！", tone="amber", size=18.5)
    M.save_slide(s, 27, "prefix_curve")


def _slide_22_cf1486d_c1() -> None:
    M.add_code_slide(
        28, "08 · 母题三：CF 1486D", "CF 1486D 完整代码：check(x) 判定函数（续 1/2）", "cf1486d_c1_p1",
        M.CF1486D_CODE, "cf1486d.cpp", 1, 10, [7, 10],
        "核心要点",
        [
            "`s[0] = 0`（全局数组默认清零），`preMin` 初始 `0`。",
            "`s[i] = s[i - 1] + (a[i] >= x ? 1 : -1)` 值域 0/1 化。",
            "`i >= k` 时先更新 `preMin = min(preMin, s[i - k])` 再判差 `> 0`！",
        ],
        "为什么不用每次清空 s[]？",
        "`s[0]` 永远是 `0`，\n循环从 `1..n` 逐个覆盖 `s[i]`，\n绝不会读到上一轮的脏数据！",
        "记住严格不等号 **`> 0`**（如果误写 `>= 0` 会把下中位数算错为上中位数！）。",
        "sky",
    )
    M.add_code_slide(
        29, "08 · 母题三：CF 1486D", "CF 1486D 完整代码：check(x) 判定函数（续 2/2）", "cf1486d_c1_p2",
        M.CF1486D_CODE, "cf1486d.cpp", 11, 19, [13, 14],
        "核心要点",
        [
            "`s[0] = 0`（全局数组默认清零），`preMin` 初始 `0`。",
            "`s[i] = s[i - 1] + (a[i] >= x ? 1 : -1)` 值域 0/1 化。",
            "`i >= k` 时先更新 `preMin = min(preMin, s[i - k])` 再判差 `> 0`！",
        ],
        "为什么不用每次清空 s[]？",
        "`s[0]` 永远是 `0`，\n循环从 `1..n` 逐个覆盖 `s[i]`，\n绝不会读到上一轮的脏数据！",
        "记住严格不等号 **`> 0`**（如果误写 `>= 0` 会把下中位数算错为上中位数！）。",
        "sky",
    )


def _slide_23_cf1486d_c2() -> None:
    M.add_code_slide(
        30, "08 · 母题三：CF 1486D", "CF 1486D 完整代码：二分答案与主函数（续 1/2）", "cf1486d_c2_p1",
        M.CF1486D_CODE, "cf1486d.cpp", 20, 31, [31],
        "核心要点",
        [
            "标准闭区间二分 `[l, r] = [1, n]`，记录最后一个合法 `ans = mid`。",
            "`check(mid)` 为真 → 尝试更大 `l = mid + 1`。",
            "总体仅 42 行，干净得像教科书！",
        ],
        "测试验收结果",
        "`[1,2,3,2,1], k=3` → `2`；\n`[1,2,3,4], k=2` → **`3`**（`[3,4]` 下中位为 3）；\n`[3,1,2], k=1` → `3`！",
        "提示：如果题目 `a[i]` 值域很大（如 `10^{9}`），只需把 `l = min(a), r = max(a)` 即可！",
        "mint",
    )
    M.add_code_slide(
        31, "08 · 母题三：CF 1486D", "CF 1486D 完整代码：二分答案与主函数（续 2/2）", "cf1486d_c2_p2",
        M.CF1486D_CODE, "cf1486d.cpp", 32, 42, [32, 34, 38],
        "核心要点",
        [
            "标准闭区间二分 `[l, r] = [1, n]`，记录最后一个合法 `ans = mid`。",
            "`check(mid)` 为真 → 尝试更大 `l = mid + 1`。",
            "总体仅 42 行，干净得像教科书！",
        ],
        "测试验收结果",
        "`[1,2,3,2,1], k=3` → `2`；\n`[1,2,3,4], k=2` → **`3`**（`[3,4]` 下中位为 3）；\n`[3,1,2], k=1` → `3`！",
        "提示：如果题目 `a[i]` 值域很大（如 `10^{9}`），只需把 `l = min(a), r = max(a)` 即可！",
        "mint",
    )


def _slide_24_abc107d() -> None:
    s = M.make_slide(32, "08 · 母题三：CF 1486D", "举一反三：ABC 107 D（上中位数 + 逆序对计数）")
    with s.group("s32-l", bounds=Rect(64, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 424, "例", "题意变化：升级为“求总中位数”", tone="violet", accent_top=C.TONES["violet"]["strong"], title_size=20.5)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "找出数组 `a[1..n]` 所有 `n(n+1)/2` 个子数组的**中位数**。",
            "把这 `n(n+1)/2` 个中位数排序，求它们整体的**上中位数**。",
            "同样祭出 **二分 `x` + 值域 0/1 化**！",
            "问：有多少个子数组的中位数 **`>= x`**？",
        ], size=17.8, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_card_in(g, 88, 456, 512, 96, tone="violet", radius=12)
        C.add_rich_text_in(g, 110, 474, 468, "**判定条件**：`count(中位数 >= x) >= (total + 1) / 2`！\n（只需统计 **`s[r] >= s[l - 1]`** 的子数组数！）", size=16.2, bold=True, color=C.TONES["violet"]["text"], leading=1.36)

    with s.group("s32-r", bounds=Rect(656, 152, 560, 424)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 424, "解", "树状数组 O(n log n) 统计顺序对", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 680, by + 10, 512, [
            "上中位数（第 `floor(len/2) + 1` 位）`>= x`：\n**允许 `s[r] - s[l - 1] >= 0`**（注意是 `>=` 而非 `>`！）。",
            "转化为求 **`0 <= l < r <= n`** 中满足 **`s[l] <= s[r]`** 的对数（严格 `<` 排除空子数组！）。",
            "将 `s[]` 整体偏移 `+n + 1` 消除负数，用**树状数组**（第 36 讲）边扫边查！",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_card_in(g, 680, 456, 512, 96, tone="amber", radius=12)
        C.add_rich_text_in(g, 702, 474, 468, "**一招鲜吃遍天！**\n把 **CF 1486D** 的 `preMin` 换成 **树状数组**，就秒杀了 **AtCoder ABC 107 D**！", size=16.8, bold=True, color=C.TEXT, leading=1.36)
    C.add_callout(s, "s32-call", 64, 594, 1152, 58, "细节铁律：**下中位数用 `sum > 0`（CF 1486D）；上中位数用 `sum >= 0`（ABC 107 D）**，绝不能混！", tone="pink", size=18.0)
    M.save_slide(s, 32, "abc107d")


def build_part2() -> None:
    _slide_13_time_rev()
    _slide_14_p1197_stmt()
    _slide_15_p1197_evo()
    _slide_16_p1197_c1()
    _slide_17_p1197_c2()
    _slide_18_p1197_c3()
    _slide_19_val01()
    _slide_20_cf1486d_stmt()
    _slide_21_prefix_curve()
    _slide_22_cf1486d_c1()
    _slide_23_cf1486d_c2()
    _slide_24_abc107d()
