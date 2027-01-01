"""Lecture 51 Part 3 (Slides 30-42): Deep Review, Summary, Checklist, Homework & Stage 5 Preview."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _s30_stage5_map() -> None:
    s = M.make_slide(32, "10 · Stage 5 启程", "高阶图论与数据结构五连击（第 51–55 讲预览）")
    items = [
        ("51", "可撤销 DSU + 分治", "sky", "离线动态加删边转时间轴"),
        ("52", "Boruvka + 重构树", "mint", "完全图 MST 与瓶颈子树"),
        ("53", "Tarjan SCC 缩点", "violet", "有向图缩点 DAG + DP"),
        ("54", "割点/双连通/2-SAT", "amber", "无向连通性与布尔蕴含图"),
        ("55", "HLD + DSU on Tree", "pink", "重链双修双查与树上合并"),
    ]
    cw, gap = 204.0, 33.0
    for i, (num, ttl, tn, desc) in enumerate(items):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s30-c{i}", bounds=Rect(x, 180, cw, 360)) as g:
            C.add_card_in(g, x, 180, cw, 360, tone=tn, radius=16)
            M.pill_tag(g, x + cw / 2.0, 232, 92, 38, f"第 {num} 讲", tone="white", size=16.0)
            C.add_rich_text_in(g, x + 14, 286, cw - 28, ttl, size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.28)
            C.add_rich_text_in(g, x + 14, 392, cw - 28, desc, size=15.4, color=C.TEXT, align="center", leading=1.34)
        if i < 4:
            with s.group(f"s30-arr{i}", bounds=Rect(x + cw, 344, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 360, x + cw + gap - 4, 360, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s30-call", 64, 586, 1152, 60, "本讲是 **Stage 5 的开山第一课**，把离线降维思想拉满！", tone="sky", size=18.5)
    M.save_slide(s, 32, "stage5_map")


def _s31_summary_p1() -> None:
    s = M.make_slide(33, "11 · 本讲总结", "第 51 讲核心收获四句话")
    items = [
        ("01", "按大小合并防压缩", "sky", "严禁路径压缩，只用 `siz` 小树挂大树，严守最坏 `O(log n)` 树高。"),
        ("02", "快照栈一键撤销", "mint", "进门 `snap = top`，合并成功压栈 `(u, v)`，出门倒序恢复。"),
        ("03", "存活区间挂时间树", "violet", "删边转补集区间，每条边挂 `O(log T)` 个节点，彻底消灭删除操作。"),
        ("04", "扩展域判二分图", "amber", "拆点 `u` 与 `u+n`，同域即奇环；剪枝后也必须先 `rollback`！"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s31-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s31-call", 64, 594, 1152, 58, "学会这套框架，动态加删边从噩梦直接变成送分题！", tone="sky", size=18.5)
    M.save_slide(s, 33, "summary")


def _s32_checklist() -> None:
    s = M.make_slide(34, "11 · 提交自检", "本讲代码提交前 4 项自检")
    cards = [
        ("√", "禁用路径压缩", "pink", "`findFa()` 是否用的是 `while (fa[x] != x) x = fa[x];`？"),
        ("√", "真合并才压栈", "sky", "`merge` 是否在 `if (u == v) return;` 之后才压栈减 `comps`？"),
        ("√", "剪枝仍需回滚", "mint", "`solve()` 离开前是否无论 `ok` 真假都执行了 `rollback(snap)`？"),
        ("√", "区间端点核对", "amber", "P5787 半开 `[l, r)` 是否转成了 `[l+1, r]` 并特判 `l < r`？"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s32-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s32-call", 64, 594, 1152, 58, "4 项全绿即可自信提交，享受一遍 AC 的快感！", tone="sky", size=18.5)
    M.save_slide(s, 34, "checklist")


def _s33_homework() -> None:
    s = M.make_slide(35, "12 · 课后巩固", "推荐刷题清单")
    with s.group("s33-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["题号 / 名称", "难度", "考察重点", "通关提示"],
            rows=[
                ["洛谷 P5787《二分图》", "省选-", "线段树分治 + 扩展域 DSU", "半开区间传 l+1, r"],
                ["洛谷 P5227《连通图》", "省选-", "删边转存活补集区间", "同步维护 comps 计数"],
                ["CF 813F《Bipartite Check》", "CF 2500", "toggle 边转存活区间", "map 记录上一次出现"],
                ["CF 1140F《Extending Points》", "CF 2600", "可撤销 DSU 统计 cntX*cntY", "合并减旧加新"],
            ],
            col_widths=[340, 150, 342, 320],
            header_size=18.0, cell_size=16.5,
            aligns=["center"] * 4,
            row_tones=["violet", "mint", "sky", "amber"],
        )
    C.add_callout(s, "s33-call", 64, 536, 1152, 64, "刷完前两题模板后，挑战 CF 813F 与 CF 1140F，成就感直接拉满！", tone="mint", size=18.5)
    M.save_slide(s, 35, "homework")


def _s34_debug_tips() -> None:
    s = M.make_slide(36, "11 · 调试心法", "线段树分治 30 秒定位 Bug 秘籍")
    cards = [
        ("1", "检查 snap 平衡", "sky", "在 `main()` 调用 `solve()` 返回后断言 `assert(top == 0)`，没归零一定是漏回滚！"),
        ("2", "手写暴力对比", "mint", "用 `k <= 20` 的小数据，每个时刻直接清空重跑普通并查集，100% 抓出区间端点错！"),
        ("3", "测全连通/空边", "violet", "专门测 `m = 0`（零条边）和 `l == r`（空寿命边），确保边界不越界！"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s34-c{i}", bounds=Rect(x, 240, cw, 220)) as g:
            by = M.card_with_badge(g, x, 240, cw, 220, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_rich_text_in(g, x + 22, by + 16, cw - 44, body, size=18.2, color=C.TEXT, leading=1.44)
    C.add_callout(s, "s34-call", 64, 594, 1152, 58, "记住神级断言：**`solve(1, 1, k); assert(top == 0);`**——1 行抓出所有回滚 bug！", tone="mint", size=18.0)
    M.save_slide(s, 36, "debug_tips")


def _s35_time_reverse_vs_dc() -> None:
    s = M.make_slide(37, "10 · 串联回顾", "第 50 讲「时光倒流」 vs 本讲「线段树分治」")
    with s.group("s35-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["对比项", "第 50 讲：时光倒流 (P1197)", "第 51 讲：线段树分治 (P5227)"],
            rows=[
                ["操作特点", "只删不加（单调撤销）", "任意加、删、反复出现"],
                ["时间复杂度", "O(m α(n)) 极致飞快", "O(m log T log n)"],
                ["核心技巧", "倒序读入变纯加边", "存活期拆分成 O(log T) 段挂树"],
            ],
            col_widths=[240, 440, 472],
            header_size=18.0, cell_size=16.8,
            aligns=["center"] * 3,
            row_tones=["mint", "sky", "violet"],
        )
    C.add_callout(s, "s35-call", 64, 536, 1152, 62, "思考顺序：**能倒流就倒流（更快更短），不能倒流就上线段树分治（万能）！**", tone="sky", size=18.0)
    M.save_slide(s, 37, "time_reverse_vs_dc")


def _s38_snap_code_a() -> None:
    s = M.make_slide(38, "11 · 核心片段 (1/2)", "万能可撤销模板：findFa() 与 merge() 标准展开写法")
    with s.group("s38a-l", bounds=Rect(64, 156, 616, 412)) as g:
        C.add_code_box_in(
            g, 64, 156, 616,
            [
                "void merge(int u, int v)",
                "{",
                "    u = findFa(u);",
                "    v = findFa(v);",
                "    if (u == v)",
                "        return;",
                "    if (siz[u] > siz[v])",
                "        swap(u, v);",
                "    stk[++top] = {u, v};",
                "    fa[u] = v;",
                "    siz[v] += siz[u];",
                "}",
            ],
            title="rollback_merge.cpp", hl_lines=[5, 7, 9, 10, 11],
            size_px=16.5, line_h_px=26.5, head_h=34, pad_y=12, show_ln=False,
        )
    with s.group("s38a-r", bounds=Rect(704, 156, 512, 412)) as g:
        by = M.card_with_badge(g, 704, 156, 512, 412, "记", "findFa() 与零压行口诀", tone="sky", accent_top=C.PRIMARY)
        C.add_code_box_in(
            g, 728, by + 10, 464,
            [
                "int findFa(int x)",
                "{",
                "    while (fa[x] != x)",
                "        x = fa[x];",
                "    return x;",
                "}",
            ],
            title="find_fa.cpp", hl_lines=[3, 4],
            size_px=16.5, line_h_px=24.0, head_h=30, pad_y=8, show_ln=False,
        )
        C.add_bullets_in(g, 728, 434, 464, [
            "**找根**：`while` 循环绝不压扁树形。",
            "**合并**：判重与 `swap` 均换行展开，小挂大！",
        ], size=16.4, bullet_color=C.PRIMARY, space_after=14)
    C.add_callout(s, "s38a-call", 64, 594, 1152, 58, "记住：**写代码时宁可多占几行，也绝不把整个函数或 `if` 压在一行里！**", tone="mint", size=18.0)
    M.save_slide(s, 38, "snap_code_merge")


def _s39_snap_code_b() -> None:
    s = M.make_slide(39, "11 · 核心片段 (2/2)", "万能可撤销模板：rollback() 与快照调用模式")
    with s.group("s39b-l", bounds=Rect(64, 156, 616, 412)) as g:
        C.add_code_box_in(
            g, 64, 156, 616,
            [
                "void rollback(int snap)",
                "{",
                "    while (top > snap)",
                "    {",
                "        int u = stk[top].first;",
                "        int v = stk[top].second;",
                "        top--;",
                "        siz[v] -= siz[u];",
                "        fa[u] = u;",
                "    }",
                "}",
            ],
            title="rollback_undo.cpp", hl_lines=[3, 8, 9],
            size_px=16.5, line_h_px=27.0, head_h=34, pad_y=12, show_ln=False,
        )
    with s.group("s39b-r", bounds=Rect(704, 156, 512, 412)) as g:
        by = M.card_with_badge(g, 704, 156, 512, 412, "栈", "DFS 进出栈调用配对图", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_flow_node_in(g, 744, 232, 432, 62, "① 进门拍快照：int snap = top;", subtitle="记录进入当前时间节点前的栈顶", tone="sky", title_size=16.0, sub_size=13.5)
        C.add_arrow_in(g, 960, 296, 960, 326, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 744, 328, 432, 62, "② 合并本层边 / 递归子树", subtitle="若遇奇环剪枝，置 ok = false 后 break", tone="violet", title_size=16.0, sub_size=13.5)
        C.add_arrow_in(g, 960, 392, 960, 422, color=C.TONES["violet"]["strong"], width=2.4)
        C.add_flow_node_in(g, 744, 424, 432, 62, "③ 出门回滚：rollback(snap);", subtitle="LIFO 严格复原到进门前的状态", tone="mint", title_size=16.0, sub_size=13.5)
    C.add_callout(s, "s39b-call", 64, 594, 1152, 58, "把 `merge` + `rollback` 这 28 行刻进肌肉记忆，动态连通性从此不再可怕！", tone="mint", size=18.0)
    M.save_slide(s, 39, "snap_code_undo")


def _s37_toggle_edge_pattern() -> None:
    s = M.make_slide(40, "10 · 常见变体", "CF 813F 技巧：如何把「toggle 加/删边」转成存活区间？")
    with s.group("s37-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "1", "用 map 记录每条边的「出现时刻」", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_array_strip_in(
            g, 90, 240, ["—", "加", "活", "活", "删", "加", "活"],
            cell_w=62, cell_h=48, gap=8,
            tones=["slate", "sky", "mint", "mint", "pink", "sky", "mint"],
            indices=["1", "2", "3", "4", "5", "6", "7"],
            index_size=14.0, val_size=16.0, center_in=(84, 520),
        )
        C.add_rich_text_in(g, 88, 326, 512, "边 `(u, v)` 生成两段存活期：**`[2, 4]`** 与 **`[6, q]`**！", size=16.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.2)
        C.add_bullets_in(g, 88, 372, 512, [
            "不在 `map` 中：记 `mp[{u, v}] = i`。",
            "已在 `map` 中：取 `l = mp[{u, v}]`，挂入 **`[l, i - 1]`** 并 `erase`！",
        ], size=16.2, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        M.pill_tag(g, 344, 496, 420, 38, "规范化端点：if (u > v) swap(u, v);", tone="violet", size=15.0)
    with s.group("s37-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "2", "最后收尾：处理仍留在 map 里的边", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 18, 516, [
            "所有 `q` 次操作处理完后，仍在 `map` 里的边一直活到了最后！",
            "如左图第 `6` 时刻再次加入后从未删除，统一挂入 **`[6, q]`**。",
            "最后调用一次 `solve(1, 1, q)` 即可得出全部时刻答案！",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        M.pill_tag(g, 934, 496, 420, 38, "8 行 map 转换直接套用 P5787 模板 AC！", tone="mint", size=15.0)
    C.add_callout(s, "s37-call", 64, 594, 1152, 58, "牢记：**「出现一次加，再出现一次删」= 最典型的 `map` 配对转区间！**", tone="violet", size=18.0)
    M.save_slide(s, 40, "toggle_edge_pattern")


def _s38_non_empty_seg() -> None:
    s = M.make_slide(41, "10 · 常见疑问", "如果时间区间有 0 个有效查询时刻，怎么办？")
    with s.group("s38-l", bounds=Rect(64, 212, 1152, 292)) as g:
        by = M.card_with_badge(g, 64, 212, 1152, 292, "答", "直接以「询问序号 1..q」作为时间轴，而不是真实时间戳！", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, by + 16, 1096, [
            "线段树分治的时间轴只需要关心**发生查询的离散时刻 `1..q`**（就像离散化一样）。",
            "把每条边的真实存活时间 `[l, r]` 二分映射到询问编号 `[ql, qr]` 上。",
            "如果 `ql > qr`（存活期内根本没有查询！），直接丢弃即可，省时又省内存！",
        ], size=17.8, bullet_color=C.PRIMARY, space_after=20)
    C.add_callout(s, "s38-call", 64, 594, 1152, 58, "记住：**时间轴永远只建在询问上（`1..q`）**，遇到 `T = 10^{9}` 也能轻松跑飞！", tone="sky", size=18.0)
    M.save_slide(s, 41, "non_empty_seg")


def _s39_big_o_compare() -> None:
    s = M.make_slide(42, "10 · 直观感受", "为什么 O(m log T log n) 在竞赛里其实非常快？")
    with s.group("s39-l", bounds=Rect(64, 212, 1152, 292)) as g:
        by = M.card_with_badge(g, 64, 212, 1152, 292, "算", "估算常数：真正执行的 merge 次数远小于理论上限！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 92, by + 16, 1096, [
            "理论上限里两个 `log` 看起来吓人（`17 × 17`），但实际上一条边平均只拆成 **2~3 段**而非 34 段！",
            "`findFa()` 是极简 `while` 数组寻址，几乎全在 L1/L2 缓存里狂奔。",
            "因此在 `n, m, k = 10^{5}` 时，线段树分治通常只需要 **0.15s ~ 0.4s**！",
        ], size=17.8, bullet_color=C.TONES["mint"]["strong"], space_after=20)
    C.add_callout(s, "s39-call", 64, 594, 1152, 58, "放心地在 `n, m <= 2 × 10^{5}` 的题里掏出线段树分治，常数好到离谱！", tone="mint", size=18.0)
    M.save_slide(s, 42, "big_o_compare")


def _s40_recap_checklist() -> None:
    s = M.make_slide(43, "11 · 复盘问答", "写完代码前最后问自己 3 句话")
    cards = [
        ("1", "能离线吗？", "sky", "如果题目没有强制在线 `lastAns` 加密，放心用离线线段树分治！"),
        ("2", "全回滚了吗？", "mint", "所有被修改的全局状态（`fa/siz/comps/ans`）是不是都在 `rollback` 里复原了？"),
        ("3", "空间够用吗？", "violet", "扩展域开 `2n`、线段树开 `4k`、栈开 `2n` 或 `m`，零越界风险！"),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s40-c{i}", bounds=Rect(x, 240, cw, 220)) as g:
            by = M.card_with_badge(g, x, 240, cw, 220, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.5)
            C.add_rich_text_in(g, x + 22, by + 16, cw - 44, body, size=18.2, color=C.TEXT, leading=1.44)
    C.add_callout(s, "s40-call", 64, 594, 1152, 58, "三问全过，自信点击 Submit！", tone="sky", size=18.5)
    M.save_slide(s, 43, "recap_checklist")


def _s41_key_takeaways() -> None:
    s = M.make_slide(44, "11 · 核心金句", "把这 4 句刻在脑海里")
    items = [
        ("1", "加易删难找分治", "sky", "所有“不会删只会加”的数据结构，加上时间轴线段树分治都能支持任意删除！"),
        ("2", "可撤销禁压缩", "pink", "路径压缩破坏树形无法撤销，老老实实写按大小合并即可稳守 `O(log n)`。"),
        ("3", "进门拍快照", "mint", "`int snap = top;` 进门，`rollback(snap);` 出门，即使剪枝也要回滚！"),
        ("4", "删边转补集", "violet", "只给删除时刻时，用 `last` 双指针瞬间转化为存活补集区间。"),
    ]
    cw, ch, gx, gy = 564.0, 168.0, 24.0, 28.0
    for i, (num, ttl, tn, body) in enumerate(items):
        x = 64.0 + (i % 2) * (cw + gx)
        y = 180.0 + (i // 2) * (ch + gy)
        with s.group(f"s41-c{i}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 12, cw - 44, body, size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s41-call", 64, 594, 1152, 58, "下一讲我们继续 Stage 5 征程——**Boruvka 算法与 Kruskal 重构树！**", tone="sky", size=18.5)
    M.save_slide(s, 44, "key_takeaways")


def _s42_next_lec() -> None:
    s = M.make_slide(45, "12 · 下一讲预告", "下一讲（第 52 讲）：Boruvka 与 MST 高级变形")
    with s.group("s42-l", bounds=Rect(64, 186, 680, 344)) as g:
        C.add_card_in(g, 64, 186, 680, 344, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 218, 624, "打破边数 O(n^2) 魔咒，解锁 Kruskal 重构树！", size=21.5, bold=True, color=C.PRIMARY_DARK, leading=1.2)
        C.add_bullets_in(g, 92, 276, 624, [
            "**Boruvka 算法**：每轮连通块砍半，最多 `ceil(log2 n)` 轮。",
            "**CF 888G Xor-MST**：0-1 Trie 按位分治秒杀完全图。",
            "**P4768《归程》**：Kruskal 重构树 + 倍增锁可达子树！",
        ], size=17.8, bullet_color=C.PRIMARY, space_after=19)
    with s.group("s42-r", bounds=Rect(768, 186, 448, 344)) as g:
        C.add_card_in(g, 768, 186, 448, 344, tone="sky", radius=18)
        C.add_rich_text_in(g, 796, 222, 392, "前置热身提醒", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        M.pill_tag(g, 992, 304, 320, 48, "复习第 21 讲 · Kruskal MST", tone="white", size=17.0)
        M.pill_tag(g, 992, 374, 320, 48, "复习第 39 讲 · 0-1 Trie 贪心", tone="white", size=17.0)
        C.add_rich_text_in(g, 796, 464, 392, "Stage 5 精彩继续！", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.2)
    C.add_callout(s, "s42-call", 64, 594, 1152, 58, "感谢学习第 51 讲！我们第 52 讲《Boruvka 算法与 MST 高级变形》见！", tone="sky", size=18.5)
    M.save_slide(s, 45, "next_lec")


def build_part3() -> None:
    _s30_stage5_map()
    _s31_summary_p1()
    _s32_checklist()
    _s33_homework()
    _s34_debug_tips()
    _s35_time_reverse_vs_dc()
    _s38_snap_code_a()
    _s39_snap_code_b()
    _s37_toggle_edge_pattern()
    _s38_non_empty_seg()
    _s39_big_o_compare()
    _s40_recap_checklist()
    _s41_key_takeaways()
    _s42_next_lec()
