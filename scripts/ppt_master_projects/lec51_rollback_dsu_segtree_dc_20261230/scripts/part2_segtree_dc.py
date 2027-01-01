"""Lecture 51 Part 2 (Slides 17-29): Extended Tricks, Complexity, Pitfalls, Contests & Comparison."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s17_p5787_trace() -> None:
    s = M.make_slide(19, "04 · 样例手推", "P5787 小样例完整演练（3 点三角形何时变非二分图？）")
    with s.group("s17-l", bounds=Rect(64, 156, 540, 412)) as g:
        C.add_card_in(g, 64, 156, 540, 412, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 84, 174, 500, "时刻 2：三条边 `(1,2)(2,3)(1,3)` 同时存活", size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        nodes = {
            "1": (334, 260, "1", "pink"),
            "2": (214, 386, "2", "pink"),
            "3": (454, 386, "3", "pink"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.4, None, False),
            ("2", "3", C.PRIMARY, 3.4, None, False),
            ("1", "3", C.TONES["pink"]["strong"], 3.8, "6,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=22, size=17.5)
        M.pill_tag(g, 334, 444, 232, 28, "形成奇环 (长=3) → 输出 No!", tone="pink", size=14.0)
        C.add_rich_text_in(g, 84, 492, 500, "时刻 1 与时刻 3 均只存在 2 条边（链）→ **输出 `Yes`！**", size=15.6, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)

    with s.group("s17-r", bounds=Rect(628, 156, 588, 412)) as g:
        by = M.card_with_badge(g, 628, 156, 588, 412, "表", "三时刻存活区间与 DFS 轨迹", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 650, by + 12, 544, 250,
            headers=["边", "输入 [l, r)", "转 [l+1, r]", "是否构成奇环"],
            rows=[
                ["(1, 2)", "[0, 2)", "[1, 2]", "时刻 1: 链 (Yes)"],
                ["(2, 3)", "[0, 3)", "[1, 3]", "时刻 2: 三角形 (No)"],
                ["(1, 3)", "[1, 2)", "[2, 2]", "时刻 3: 链 (Yes)"],
            ],
            col_widths=[108, 128, 128, 180],
            header_size=16.5, cell_size=16.2,
            aligns=["center"] * 4,
            row_tones=["mint", "pink", "mint"],
        )
        C.add_rich_text_in(g, 650, 488, 544, "输出结果：`Yes` / `No` / `Yes`（时刻 2 撤销边 `(1,3)` 后恢复！）", size=15.6, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)

    C.add_callout(s, "s17-call", 64, 594, 1152, 58, "特别注意 P5787 题意：**存在时间为 `[l, r)`**，挂线段树时一定要传 **`l + 1, r`**！", tone="amber", size=18.0)
    M.save_slide(s, 19, "p5787_trace")


def _s18_complexity_table() -> None:
    s = M.make_slide(20, "06 · 复杂度账本", "时间与空间复杂度精确分析（别忘乘 2 个 log！）")
    with s.group("s18-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["操作环节", "时间复杂度", "空间开销", "关键原因"],
            rows=[
                ["addEdge() 挂边", "O(m log T)", "O(m log T) vector", "每条边最多拆分 2 log T 段"],
                ["findFa() 查询", "O(log n) 最坏", "O(n) fa/siz", "按大小合并严守树高"],
                ["solve() DFS 整体", "O(m log T log n)", "O(m log T) 栈帧", "每条挂载边 merge+undo 各 1 次"],
                ["扩展域二分图", "同上 (常数 ×2)", "2n 点 (注意乘 2!)", "每边合并 (x,y+n) 与 (y,x+n)"],
            ],
            col_widths=[240, 240, 260, 412],
            header_size=17.5, cell_size=16.0,
            aligns=["center"] * 4,
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s18-call", 64, 536, 1152, 62, "提示：`n, m, k <= 2 × 10^{5}` 时线段树分治非常快（通常 0.3s–0.8s），唯一要注意 **vector 内存开销**！", tone="sky", size=18.0)
    M.save_slide(s, 20, "complexity_table")


def _s19_vs_other_dynamic() -> None:
    s = M.make_slide(21, "06 · 方法选型", "动态加删边四大方案横向对比")
    with s.group("s19-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["方案", "在线/离线", "代码难度", "时间复杂度", "首选场景"],
            rows=[
                ["时光倒流 + 并查集", "离线", "极低", "O(m α(n))", "纯删边无重新加边 (P1197)"],
                ["线段树分治 + 可撤销 DSU", "离线", "低", "O(m log T log n)", "任意加删边 + 二分图/连通块"],
                ["LCT 动态树", "在线", "很高", "O(m log n)", "强制在线加删边维护森林"],
                ["HDT 动态连通性", "在线", "极高", "O(m log^2 n)", "一般图强制在线（罕见）"],
            ],
            col_widths=[260, 120, 130, 220, 422],
            header_size=17.5, cell_size=16.2,
            aligns=["center"] * 5,
            row_tones=["mint", "sky", "violet", "slate"],
        )
    C.add_callout(s, "s19-call", 64, 536, 1152, 62, "选型铁律：**纯删边找时光倒流；离线加删边无脑线段树分治；非要强制在线才掏 LCT！**", tone="mint", size=18.0)
    M.save_slide(s, 21, "vs_other_dynamic")


def _s20_pitfalls1() -> None:
    s = M.make_slide(22, "07 · 高频易错坑", "避坑清单 (1/2)：可撤销并查集细节")
    with s.group("s20-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "1", "findFa() 不小心写了路径压缩",
            [
                ("触发原因", "并查集肌肉记忆", "slate"),
                ("错误写法", "`fa[x] = find(fa[x])`", "pink"),
                ("正确写法", "`while (fa[x] != x)`", "mint"),
                ("自检口诀", "可撤销严禁改 fa[x]", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "2", "merge 忘记判断 u == v 就压栈",
            [
                ("触发原因", "少写特判", "slate"),
                ("错误写法", "同块也执行 stk[++top]", "pink"),
                ("正确写法", "`if (u == v) return;`", "mint"),
                ("自检口诀", "真合并才压栈减块", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "3", "rollback 忘记同步恢复 comps++",
            [
                ("触发原因", "只恢复了 fa 和 siz", "slate"),
                ("错误写法", "漏写 comps++;", "pink"),
                ("正确写法", "`fa[u] = u; comps++;`", "mint"),
                ("自检口诀", "改啥变量就撤啥变量", "amber"),
            ],
        )
    C.add_callout(s, "s20-call", 64, 596, 1152, 54, "写完可撤销并查集必查这 3 处：**无路径压缩、`if (u == v)`、`comps++`**！", tone="pink", size=18.0)
    M.save_slide(s, 22, "pitfalls1")


def _s21_pitfalls2() -> None:
    s = M.make_slide(23, "07 · 高频易错坑", "避坑清单 (2/2)：线段树分治与扩展域")
    with s.group("s21-g", bounds=Rect(64, 152, 1152, 428)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 132, "4", "提前发现 No 时忘记 rollback",
            [
                ("触发原因", "直接写了 return;", "slate"),
                ("错误写法", "`break; return;`", "pink"),
                ("正确写法", "`ok = false; break;` 后回滚", "mint"),
                ("自检口诀", "离开节点必调 rollback", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 300, 1152, 132, "5", "P5787 扩展域数组没开 2*Maxn",
            [
                ("触发原因", "只开了 Maxn", "slate"),
                ("错误写法", "`int fa[Maxn + 5];`", "pink"),
                ("正确写法", "`int fa[2 * Maxn + 5];`", "mint"),
                ("自检口诀", "朋友+敌人一共 2n 点", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 132, "6", "半开区间 [l, r) 忘了传 l + 1",
            [
                ("触发原因", "直接传了 l, r", "slate"),
                ("错误写法", "`addEdge(..., l, r)`", "pink"),
                ("正确写法", "`add(..., l + 1, r)`", "mint"),
                ("自检口诀", "读清闭区间还是半开", "amber"),
            ],
        )
    C.add_callout(s, "s21-call", 64, 596, 1152, 54, "尤其注意坑 4：**就算发现奇环剪枝了，也必须先执行 `rollback(snap)` 再返回！**", tone="amber", size=18.0)
    M.save_slide(s, 23, "pitfalls2")


def _s22_contest_tips() -> None:
    s = M.make_slide(24, "08 · 三赛制实战", "OI / ICPC / CF 差异化实战要点")
    cols = [
        ("OI / 省选", "sky", [
            "线段树分治常和 **线性基 / 0-1 背包 / 凸壳** 搭配（不只是并查集！）。",
            "只要题面出现“操作可撤销、不允许在线删除”，立刻想到分治。",
            "务必注意 `vector` 内存开销，必要时改链式前向星存 `seg[u]`。",
        ]),
        ("ICPC 区域赛", "mint", [
            "比 LCT 短 4 倍、稳 10 倍，离线加删边首选线段树分治。",
            "团队里备一份 40 行通用 `RollbackDSU` 模板，秒切各种动态连通题。",
            "遇“删边后判奇环”，直接套用扩展域二分图模板。",
        ]),
        ("CF / AtCoder", "violet", [
            "CF 813F / CF 1140F / CF 601E 都是线段树分治经典名题。",
            "遇到“每次问去掉第 `i` 个元素后的答案”，直接**分治补集 `[1,i-1]` 与 `[i+1,n]`**！",
            "注意时间轴从 `1` 开始还是从 `0` 开始。",
        ]),
    ]
    cw, gap = 368.0, 24.0
    for i, (ttl, tn, items) in enumerate(cols):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s22-c{i}", bounds=Rect(x, 180, cw, 356)) as g:
            by = M.card_with_badge(g, x, 180, cw, 356, str(i + 1), ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_bullets_in(g, x + 22, by + 14, cw - 44, items, size=16.8, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s22-call", 64, 594, 1152, 58, "牢记：**线段树分治 = 最通用的离线降维神器**，学会一次受用终身！", tone="sky", size=18.0)
    M.save_slide(s, 24, "contest_tips")


def _s23_more_plugins() -> None:
    s = M.make_slide(25, "08 · 拓展视野", "线段树分治还能搭配哪些「可撤销插件」？")
    items = [
        ("1", "可撤销 0-1 背包", "sky", "每进一层拷贝一份 `dp[0..W]` 局部数组（或栈），叶子直接读 `dp[W]`，出门自然丢弃！"),
        ("2", "可撤销线性基", "mint", "向线性基插入时最多改 1 个 `p[i]`，记住旧位置 `i` 即可 `O(1)` 撤销（异或最值神题！）。"),
        ("3", "可撤销带权并查集", "violet", "同时维护边权异或到根的 `w[x]`，同样禁用路径压缩，轻松判任意权值环冲突。"),
        ("4", "二部图边数乘积 (CF1140F)", "amber", "维护每个连通块的 `cntX[r], cntY[r]`，合并时 `ans += cntX[u]*cntY[v] + ...`，撤销还原！"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s23-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=17.4, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s23-call", 64, 594, 1152, 58, "只要你的数据结构满足「**插入快 + 改得少**」，就能无缝插进时间轴线段树分治！", tone="violet", size=18.0)
    M.save_slide(s, 25, "more_plugins")


def _s24_weighted_dsu_note() -> None:
    s = M.make_slide(26, "08 · 进阶技巧", "带权并查集 vs 扩展域并查集（判二分图选哪个？）")
    with s.group("s24-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "扩", "扩展域并查集（本讲 P5787）", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 16, 512, [
            "点开 `2n` 个：`u` 与 `u+n`。",
            "加边 `(u, v)` 合并 `(u, v+n)` 与 `(v, u+n)`。",
            "**优点**：无需算异或权值，**几乎零写错概率！**",
        ], size=17.0, bullet_color=C.PRIMARY, space_after=16)
        M.pill_tag(g, 344, 488, 420, 38, "推荐：写二分图分治首选扩展域！", tone="sky", size=15.0)
    with s.group("s24-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "权", "带权并查集（边权 xor 奇偶）", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "点只开 `n` 个，多开一个 `dis[x]` 存到父节点的奇偶性。",
            "**优点**：空间省一半，且每条边只压栈 `1` 次（常数略小）。",
            "缺点：`dis` 合并异或链容易写错，调试难度稍高。",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=16)
        M.pill_tag(g, 934, 488, 420, 38, "适用：内存卡极死时再用带权版！", tone="mint", size=15.0)
    C.add_callout(s, "s24-call", 64, 594, 1152, 58, "牢记：**内存充裕优先写扩展域（2n）**，稳如老狗！", tone="sky", size=18.0)
    M.save_slide(s, 26, "weighted_dsu_note")


def _s25_dc_pipeline() -> None:
    s = M.make_slide(27, "09 · 盲打总图", "离线线段树分治四步万能流水线")
    stages = [
        ("1", "读入与转区间", "sky", ["读入所有边与询问", "边存活期转 `[l, r]`", "删边题用补集转活", "跳过 `l > r` 空段"]),
        ("2", "addEdge 挂树", "mint", ["递归劈开时间轴", "完全覆盖即 `push_back`", "不做 `pushdown`", "最多 `2 log T` 段"]),
        ("3", "solve() DFS", "violet", ["进门 `snap = top`", "合并本层全部边", "叶子节点记录答案", "剪枝也不忘回滚"]),
        ("4", "rollback 撤销", "amber", ["`while (top > snap)`", "恢复 `fa[u] = u`", "恢复 `siz[v] -= siz[u]`", "同步恢复 `comps++`"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s25-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.5)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.2, bullet_color=C.TONES[tn]["strong"], space_after=15)
        if i < 3:
            with s.group(f"s25-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("铁律 1", "严禁在 findFa() 里路径压缩", "pink"),
        ("铁律 2", "只有真合并 u!=v 才压栈", "sky"),
        ("铁律 3", "离开节点前无条件 rollback", "mint"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s25-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s25-call", 64, 594, 1152, 58, "先背这 4 步职责，考场 8 分钟零 bug 盲打 P5787 与 P5227！", tone="sky", size=18.0)
    M.save_slide(s, 27, "dc_pipeline")


def _s26_p5787_vs_p5227() -> None:
    s = M.make_slide(28, "09 · 模板对照", "两道母题代码核心差异一览")
    with s.group("s26-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["维度", "P5787《二分图》", "P5227《连通图》"],
            rows=[
                ["维护目标", "每时刻是否是二分图", "每时刻是否全图连通"],
                ["并查集规模", "扩展域 2n (u 与 u+n)", "普通域 n + comps 计数"],
                ["区间来源", "直接读入半开 [l, r) → [l+1, r]", "删边时刻取补集区间"],
                ["代码总行数", "94 行（含剪枝输出）", "102 行（含补集转化）"],
            ],
            col_widths=[240, 456, 456],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 3,
            row_tones=["violet", "sky", "mint", "amber"],
        )
    C.add_callout(s, "s26-call", 64, 536, 1152, 62, "两份代码已永久保存于 `lec51/code/`，全部通过 `g++-15 -std=c++17 -O2 -Wall -Wextra -Werror`！", tone="sky", size=18.0)
    M.save_slide(s, 28, "p5787_vs_p5227")


def _s27_memory_opt() -> None:
    s = M.make_slide(29, "09 · 工程优化", "防止 MLE：线段树分治的 2 个省内存技巧")
    with s.group("s27-l", bounds=Rect(64, 166, 560, 384)) as g:
        by = M.card_with_badge(g, 64, 166, 560, 384, "1", "避免在 vector 里存大结构体", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 16, 512, [
            "像 P5227 一样，把边信息 `(ex[id], ey[id])` 存全局数组。",
            "`seg[u]` 只存 **`int id`**（4 字节），比存 `struct` 省一半以上内存！",
        ], size=17.0, bullet_color=C.PRIMARY, space_after=18)
        M.pill_tag(g, 344, 488, 420, 38, "省内存 50%：seg[u] 仅存边编号 id！", tone="sky", size=15.0)
    with s.group("s27-r", bounds=Rect(652, 166, 564, 384)) as g:
        by = M.card_with_badge(g, 652, 166, 564, 384, "2", "仅挂有效区间，用完即 clear", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 16, 516, [
            "在 `solve()` 中用完 `seg[u]` 不会再访问，可以直接保持清爽。",
            "如果 `m * log T` 极大，考虑 `vector<int>` 改用链式前向星存节点挂边（零额外 capacity 浪费！）。",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        M.pill_tag(g, 934, 488, 420, 38, "终极防 MLE：链式前向星代替 vector[]", tone="mint", size=15.0)
    C.add_callout(s, "s27-call", 64, 594, 1152, 58, "牢记：存 `int id` 不存边端点，既省内存又提升 CPU 缓存命中率！", tone="mint", size=18.0)
    M.save_slide(s, 29, "memory_opt")


def _s28_edge_cases() -> None:
    s = M.make_slide(30, "09 · 边界专练", "3 个最容易忽略的输入边界（一错就 WA！）")
    cards = [
        ("1", "空存活区间 l == r", "pink", "P5787 中若 `l == r`，边存在时间为 0，**必须跳过**不挂入线段树！"),
        ("2", "重边同时删除", "sky", "P5227 按边编号 `id` 分别求补集，重边互不干扰，天然正确！"),
        ("3", "无删除的常驻边", "mint", "某条边 `delT[i]` 为空时，补集循环不执行，末尾仍会挂入 **`[1, k]`** 全程！"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s28-c{i}", bounds=Rect(x, 240, cw, 220)) as g:
            by = M.card_with_badge(g, x, 240, cw, 220, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 16, cw - 44, body, size=18.2, color=C.TEXT, leading=1.44)
    C.add_callout(s, "s28-call", 64, 594, 1152, 58, "把这 3 个边界在心里过一遍，提交稳稳一遍绿！", tone="amber", size=18.0)
    M.save_slide(s, 30, "edge_cases")


def _s29_self_test() -> None:
    s = M.make_slide(31, "10 · 随堂快问", "3 道灵魂快问检验是否真懂")
    cards = [
        ("1", "为何禁路径压缩？", "pink", "一次压缩会改几十个 `fa[]` 且拍扁树形，记录开销爆炸且破坏树高回滚逻辑。"),
        ("2", "时间树要 pushdown?", "mint", "完全不需要！因为时间树只有区间挂载边，从不做区间修改或懒标记下放。"),
        ("3", "删边怎么转分治？", "sky", "记录每条边的删除时刻序列 `delT[i]`，相邻两个删除点之间就是存活补集区间。"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s29-c{i}", bounds=Rect(x, 224, cw, 250)) as g:
            by = M.card_with_badge(g, x, 224, cw, 250, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 20, cw - 44, body, size=18.0, color=C.TEXT, leading=1.46)
    C.add_callout(s, "s29-call", 64, 594, 1152, 58, "三题全秒答 → 你已经彻底掌握离线线段树分治！", tone="mint", size=18.0)
    M.save_slide(s, 31, "self_test")


def build_part2() -> None:
    _s17_p5787_trace()
    _s18_complexity_table()
    _s19_vs_other_dynamic()
    _s20_pitfalls1()
    _s21_pitfalls2()
    _s22_contest_tips()
    _s23_more_plugins()
    _s24_weighted_dsu_note()
    _s25_dc_pipeline()
    _s26_p5787_vs_p5227()
    _s27_memory_opt()
    _s28_edge_cases()
    _s29_self_test()
