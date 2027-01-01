"""Part 2 (Slides 17–32): Dynamic Allocation SegTree, Negative Mid Pitfall & P3369."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_17_huge_domain() -> None:
    s = M.make_slide(17, "06 · 动态开点直觉", "值域 10^{9} 爆炸危机：满树浪费了 99.99% 空间")
    with s.group("s17-bars", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16)
        C.add_rich_text_in(g, 90, 170, 600, "插入 q = 10^{5} 个数（值域 V = 2×10^{7}）所需节点数对比", size=20.0, bold=True, color=C.TEXT, leading=1.0)
        # Bar 1: Static 4V
        C.add_rich_text_in(g, 90, 228, 220, "静态满树 4V", size=18.5, bold=True, color="#BE2E6B", valign="middle", box_h=46, leading=1.0)
        g.rect(326, 228, 700, 46, rx=10, fill="#FDF0F6", stroke="#E86CA0", stroke_width=1.8)
        C.add_rich_text_in(g, 346, 228, 660, "80,000,000 节点约 320 MB（V=10^{9} 时需 16 GB！）", size=17.5, color="#BE2E6B", bold=True, valign="middle", box_h=46, leading=1.0)
        # Bar 2: Dynamic q log V
        C.add_rich_text_in(g, 90, 304, 220, "动态开点 q log V", size=18.5, bold=True, color="#047857", valign="middle", box_h=46, leading=1.0)
        g.rect(326, 304, 62, 46, rx=10, fill="#ECFDF5", stroke="#10B981", stroke_width=2.0)
        C.add_rich_text_in(g, 404, 304, 680, "约 2,500,000 节点（ls + rs + cnt 约 30 MB，缩减 97%+！）", size=17.5, color="#047857", bold=True, valign="middle", box_h=46, leading=1.0)
        C.add_rich_text_in(g, 90, 368, 1080, "本质原因：每次单点插入只走从根到叶子的 **1 条链**，长度为 `ceil(log_{2} V)` 约 `25`，其余千万节点全是空的 0！", size=18.0, color=C.TEXT_SUB, leading=1.0)
    with s.group("s17-idea", bounds=Rect(64, 432, 1152, 146)) as g:
        C.add_card_in(g, 64, 432, 366, 146, tone="sky", radius=14)
        C.add_rich_text_in(g, 88, 452, 318, "① 废除固定编号", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 88, 490, 318, "不再用 `u << 1` / `u << 1 | 1`，\n改为存真实儿子编号 **`ls[u], rs[u]`**", size=17.5, color=C.TEXT, leading=1.4)
        C.add_card_in(g, 457, 432, 366, 146, tone="violet", radius=14)
        C.add_rich_text_in(g, 481, 452, 318, "② 用到才申请", size=20.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 481, 490, 318, "若 `!u` 则现场发号 **`u = ++tot`**，\n没访问过的分支永远保持 `0`（空）", size=17.5, color=C.TEXT, leading=1.4)
        C.add_card_in(g, 850, 432, 366, 146, tone="mint", radius=14)
        C.add_rich_text_in(g, 874, 452, 318, "③ 查询遇空秒返", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 874, 490, 318, "空子树代表区间全为 `0`，\n查询遇到 `u == 0` 直接 `return 0;`", size=17.5, color=C.TEXT, leading=1.4)
    C.add_callout(s, "s17-call", 64, 598, 1152, 56, "一句话精髓：把线段树当成「按需开房间的酒店」——没有客人经过的楼层根本不用建！", tone="violet", size=19.0)
    M.save_slide(s, 17, "huge_domain")


def slide_18_node_pool() -> None:
    s = M.make_slide(18, "06 · 动态开点结构", "节点池示意图：仅插入 1 个数，整棵树长什么样？")
    with s.group("s18-tree", bounds=Rect(64, 150, 720, 424)) as g:
        C.add_card_in(g, 64, 150, 720, 424, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 260, 32, "值域 [1, 8]，只插入 pos = 6", tone="violet", size=16.0)
        nodes = {
            "1": (424, 240, 128, 52, "id=1 cnt=1", "[1, 8]", "violet"),
            "2": (244, 336, 116, 48, "空 (ls=0)", "[1, 4]", "slate"),
            "3": (604, 336, 128, 52, "id=2 cnt=1", "[5, 8]", "violet"),
            "4": (504, 434, 128, 52, "id=3 cnt=1", "[5, 6]", "violet"),
            "5": (690, 434, 116, 48, "空 (rs=0)", "[7, 8]", "slate"),
            "6": (424, 522, 114, 52, "空 (0)", "[5, 5]", "slate"),
            "7": (582, 522, 128, 52, "id=4 cnt=1", "[6, 6]", "mint"),
        }
        edges = [
            ("1", "2", "#CBD5E1", 1.8, False, "5,4"),
            ("1", "3", "#8B5CF6", 2.8, True, None),
            ("3", "4", "#8B5CF6", 2.8, True, None),
            ("3", "5", "#CBD5E1", 1.8, False, "5,4"),
            ("4", "6", "#CBD5E1", 1.8, False, "5,4"),
            ("4", "7", "#10B981", 2.8, True, None),
        ]
        M.draw_tree_nodes(g, nodes, edges, val_size=16.0, sub_size=16.0, dashed_ids={"2", "5", "6"})
    with s.group("s18-pool", bounds=Rect(804, 150, 412, 424)) as g:
        C.add_card_in(g, 804, 150, 412, 424, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 828, 170, 364, "静态数组节点池（tot = 4）", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_table_in(
            g, 824, 212, 372, 224,
            headers=["id", "ls[id]", "rs[id]", "cnt[id]"],
            rows=[
                ["1", "0", "2", "1"],
                ["2", "3", "0", "1"],
                ["3", "0", "4", "1"],
                ["4", "0", "0", "1"],
            ],
            col_widths=[1.0, 1.0, 1.0, 1.0],
            header_size=17.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["white", "violet", "white", "mint"],
        )
        C.add_rich_text_in(g, 828, 456, 364, "只开了 **4 个节点**（满树要 15 个）！\n虚线节点全是 `0`，不占任何数组下标。", size=17.5, color=C.TEXT_SUB, leading=1.42)
        C.add_chip_in(g, 828, 524, 364, 34, "严禁使用 new 动态申请（慢且易 MLE）", tone="pink", size=16.0)
    C.add_callout(s, "s18-call", 64, 596, 1152, 56, "空间估算铁律：单次修改最多新增 `ceil(log_{2} V) + 1` 个节点，`V = 10^{9}` 时每次约 31 个节点。", tone="sky", size=19.0)
    M.save_slide(s, 18, "node_pool")


def slide_19_ref_param() -> None:
    s = M.make_slide(19, "06 · 动态开点写法", "关键细节：为什么 update 的第一参数是 `int &u`？")
    C.add_code_box(
        s, "s19-code", 64, 152, 650,
        [
            "int ls[Maxnode + 5], rs[Maxnode + 5];",
            "int cnt[Maxnode + 5], rt, tot;",
            "void update(int &u, int l, int r, int pos, int val)",
            "{",
            "    if (!u)",
            "        u = ++tot; // 自动回写父节点的 ls[p]/rs[p] 或 rt",
            "    cnt[u] += val;",
            "    if (l == r)",
            "        return;",
            "    int mid = (l + r) >> 1;",
            "    if (pos <= mid)",
            "        update(ls[u], l, mid, pos, val);",
            "    else",
            "        update(rs[u], mid + 1, r, pos, val);",
            "}",
        ],
        title="dynamic_update.cpp", hl_lines=[3, 6, 12, 14], size_px=17.5, line_h_px=24.0, head_h=34, pad_y=10,
    )
    with s.group("s19-r", bounds=Rect(736, 152, 480, 426)) as g:
        C.add_card_in(g, 736, 152, 480, 204, tone="mint", radius=16, accent_left="#10B981")
        C.add_rich_text_in(g, 762, 172, 432, "√ 有引用 `int &u`", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 762, 212, 432, [
            "`update(ls[p], ...)` 中 `u` 即 `ls[p]` 别名",
            "执行 `u = ++tot;` 会**直接改写**父节点儿子号",
            "根 `rt` 初值 `0`，首次调用自动变成 `1`！",
        ], size=18.0, bullet_color="#10B981", space_after=10)
        C.add_card_in(g, 736, 374, 480, 204, tone="pink", radius=16, accent_left="#E86CA0")
        C.add_rich_text_in(g, 762, 394, 432, "× 漏写 `&`（传值灾难）", size=20.5, bold=True, color="#BE2E6B", leading=1.0)
        C.add_bullets_in(g, 762, 434, 432, [
            "`u = ++tot;` 只改了局部变量副本",
            "父节点的 `ls[p]` / `rs[p]` / `rt` 永远还是 **`0`**！",
            "程序不报错、不崩溃，但所有查询永远输出 0！",
        ], size=18.0, bullet_color="#E86CA0", space_after=10)
    C.add_callout(s, "s19-call", 64, 598, 1152, 56, "口诀：动态开点 `update` 参数表第一个必带 `&`；也可返回 `int` 写 `ls[u] = update(ls[u], ...)`。", tone="sky", size=19.0)
    M.save_slide(s, 19, "ref_param")


def slide_20_dynamic_query() -> None:
    s = M.make_slide(20, "06 · 动态开点写法", "querySum 空节点剪枝 & 防止无谓开新点")
    C.add_code_box(
        s, "s20-code", 64, 152, 680,
        [
            "int querySum(int u, int l, int r, int L, int R)",
            "{",
            "    if (!u || L > R)",
            "        return 0;",
            "    if (L <= l && r <= R)",
            "        return cnt[u];",
            "    int mid = (l + r) >> 1, ret = 0;",
            "    if (L <= mid)",
            "        ret += querySum(ls[u], l, mid, L, R);",
            "    if (R > mid)",
            "        ret += querySum(rs[u], mid + 1, r, L, R);",
            "    return ret;",
            "}",
        ],
        title="dynamic_query.cpp", hl_lines=[1, 3, 4], size_px=18.0, line_h_px=27.5,
    )
    with s.group("s20-r", bounds=Rect(764, 152, 452, 424)) as g:
        C.add_card_in(g, 764, 152, 452, 200, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 788, 172, 404, "三条安全底线", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 788, 212, 404, [
            "**绝不**在查询里加 `&` 或开新节点",
            "`!u` 立即返回 `0`（不浪费空间）",
            "`L > R` 防御 `rank(最小值)` 传 `[1, 0]`",
        ], size=18.5, bullet_color="#10B981", space_after=10)
        C.add_card_in(g, 764, 372, 452, 204, tone="violet", radius=16)
        C.add_rich_text_in(g, 788, 392, 404, "kth() 为何不判 !u？", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 788, 432, 404, [
            "合法查询一定保证 `1 ≤ k ≤ cnt[rt]`",
            "若左子树不存在，`ls[u] = 0`，`cnt[0] = 0`",
            "`k <= 0` 为假，自动稳稳钻进右子树！",
        ], size=18.0, bullet_color="#8B5CF6", space_after=10)
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "巧妙之处：全局静态数组默认 `cnt[0] == 0`，让 `kth` 免去了额外的空指针 `if` 分支！", tone="violet", size=19.0)
    M.save_slide(s, 20, "dynamic_query")


def slide_21_neg_mid_trap() -> None:
    s = M.make_slide(21, "07 · 致命陷阱", "负数区间死循环：`(-1 + 0) / 2 = 0` 的坑！")
    with s.group("s21-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 88, 172, 250, 34, "× 错误：直接传 [-10^{7}, 10^{7}]", tone="pink", size=16.0)
        C.add_rich_text_in(g, 88, 224, 512, "用 C++ 除法写 `mid = (l + r) / 2`：", size=18.5, color=C.TEXT, bold=True, leading=1.0)
        # Infinite loop diagram
        C.add_flow_node_in(g, 138, 272, 412, 74, "当前区间 [l, r] = [-1, 0]", subtitle="mid = (-1 + 0) / 2 = 0（向零取整！）", tone="white", title_size=19.0, sub_size=16.0)
        C.add_arrow_in(g, 344, 346, 344, 396, color="#E86CA0", width=2.8)
        C.add_flow_node_in(g, 138, 404, 412, 74, "pos = -1 ≤ 0 → 进入左区间 [l, mid]", subtitle="左区间还是 [-1, 0] → 栈溢出 RE！", tone="pink", title_size=18.5, sub_size=16.0)
        # Right-side loopback curved arrow
        g.path("M 550,441 L 588,441 L 588,309 L 552,309", fill="none", stroke="#BE2E6B", stroke_width=2.6, marker_end="arrow", marker_size="med")
        C.add_rich_text_in(g, 88, 502, 512, "提醒：用 `>> 1` 算术右移虽向下取整，\n但在大范围下 `l + r` 仍可能溢出 `int`。", size=18.0, color="#BE2E6B", align="center", leading=1.38)
    with s.group("s21-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="mint", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 172, 260, 34, "√ 黄金解法：整体偏移成正区间", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 228, 512, [
            "原值域：`x` 在 `[-10^{7}, 10^{7}]` 内",
            "设偏移量 **`OFF = 10000001`**",
            "映射后：`x + OFF` 在 `[1, 20000001]` 内",
            "设 `V = 20000001`，全过程为**严格正整数**！",
        ], size=19.0, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 680, 412, 512, 130, tone="white", radius=12, border_w=1.4)
        C.add_rich_text_in(g, 700, 428, 472, "极值边界双保险验证", size=18.5, bold=True, color="#047857", align="center", leading=1.0)
        C.add_rich_text_in(g, 700, 464, 472, "x = -10^{7}  →  1 (≥ 1, 不越下界)\nx = +10^{7}  →  20000001 (= V, 不越上界)", size=17.5, color=C.TEXT, align="center", leading=1.45, latin_font=C.F_CODE)
    C.add_callout(s, "s21-call", 64, 596, 1152, 56, "防坑铁律：如果偏移后 `V` 超出 `10^{9}`，务必把 `l, r, mid` 改成 `ll` 或用 `l + ((r - l) >> 1)`。", tone="amber", size=19.0)
    M.save_slide(s, 21, "neg_mid_trap")


def slide_22_p3369_stmt() -> None:
    s = M.make_slide(22, "08 · 母题二 P3369", "洛谷 P3369《普通平衡树》：用动态开点降维打击")
    with s.group("s22-top", bounds=Rect(64, 148, 1152, 66)) as g:
        C.add_card_in(g, 64, 148, 1152, 66, tone="sky", radius=12)
        C.add_rich_text_in(g, 88, 148, 1104, "维护一个动态多重集合，处理 `q ≤ 10^{5}` 次操作，所有数值 `|x| ≤ 10^{7}`，支持以下 6 种操作：", size=19.5, bold=True, color=C.PRIMARY_DARK, valign="middle", box_h=66, leading=1.0)
    with s.group("s22-tbl", bounds=Rect(64, 232, 1152, 346)) as g:
        C.add_table_in(
            g, 64, 232, 1152, 346,
            headers=["op", "操作含义", "动态开点权值线段树实现（p = x + OFF）", "注意细节"],
            rows=[
                ["1 x", "插入一个数 x", "update(rt, 1, V, x + OFF, +1)", "允许重复插入"],
                ["2 x", "删除一个 x（仅删 1 个）", "update(rt, 1, V, x + OFF, -1)", "保证 x 存在"],
                ["3 x", "查 x 的排名", "querySum(rt, 1, V, 1, p - 1) + 1", "同值取最小排名"],
                ["4 k", "查排名为 k 的数", "kth(rt, 1, V, k) - OFF", "别忘还原 - OFF"],
                ["5 x", "前驱（< x 的最大数）", "rk = querySum(1, p-1) → kth(rk) - OFF", "严格小于 x"],
            ],
            col_widths=[1.0, 2.5, 4.3, 2.2],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "start", "start", "center"],
            row_tones=["white", "sky", "white", "violet", "mint"],
        )
    C.add_callout(s, "s22-call", 64, 598, 1152, 56, "操作 6（后继：> x 的最小数）= `rk = querySum(rt, 1, V, 1, x + OFF) + 1;` 再查 `kth(rt, 1, V, rk) - OFF`！", tone="violet", size=18.5)
    M.save_slide(s, 22, "p3369_stmt")


def slide_23_pred_succ_proof() -> None:
    s = M.make_slide(23, "08 · 母题二 P3369", "重复值图解：前驱（op 5）与后继（op 6）为何不差 1？")
    with s.group("s23-strip", bounds=Rect(64, 152, 1152, 184)) as g:
        C.add_card_in(g, 64, 152, 1152, 184, tone="white", radius=16)
        C.add_rich_text_in(g, 90, 170, 600, "多重集合示例：S = {10, 20, 20, 20, 35}，查 x = 20", size=20.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_array_strip_in(
            g, 110, 236, ["10", "20", "20", "20", "35"],
            indices=["rk=1", "rk=2", "rk=3", "rk=4", "rk=5"],
            tones=["mint", "sky", "sky", "sky", "violet"],
            cell_w=138, cell_h=56, gap=24, center_in=(90, 1100), val_size=20.0,
        )
    with s.group("s23-two", bounds=Rect(64, 356, 1152, 222)) as g:
        C.add_card_in(g, 64, 356, 560, 222, tone="mint", radius=16, accent_left="#10B981")
        C.add_rich_text_in(g, 92, 376, 504, "前驱（严格 < 20 的最大数）", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 92, 418, 504, [
            "区间 `[1, p - 1]` 统计**严格小于 20** 的总数 = `1`",
            "这 1 个数占满排名 `1..1`，最大那个就是 **`kth(1)`**",
            "答案 = `10` √（完美越过所有重复的 20！）",
        ], size=18.5, bullet_color="#10B981", space_after=10)
        C.add_card_in(g, 656, 356, 560, 222, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 684, 376, 504, "后继（严格 > 20 的最小数）", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 684, 418, 504, [
            "区间 `[1, p]` 统计**小于等于 20** 的总数 = `4`",
            "往后紧挨着的第 `4 + 1 = 5` 个必是首个 **`> 20`** 的数",
            "答案 = `kth(5) = 35` √（一次搞定重复值！）",
        ], size=18.5, bullet_color="#8B5CF6", space_after=10)
    C.add_callout(s, "s23-call", 64, 598, 1152, 56, "绝妙对称：前驱用 **`p - 1` 不加 1**，后继用 **`p` 再加 1** —— 永远记住不要混写！", tone="amber", size=19.0)
    M.save_slide(s, 23, "pred_succ_proof")


def slide_24_p3369_trace() -> None:
    s = M.make_slide(24, "08 · 母题二手推", "P3369 含负数与重复值完整手推演练")
    with s.group("s24-tbl", bounds=Rect(64, 152, 1152, 342)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 342,
            headers=["操作序列", "当前多重集合 S", "关键内部查询", "输出结果"],
            rows=[
                ["1 -100, 1 -100, 1 0, 1 100", "{-100, -100, 0, 100}", "插入 4 次（偏移后均为正）", "-"],
                ["3 -100", "{-100, -100, 0, 100}", "sum(1, p-1) + 1 = 0 + 1", "1"],
                ["5 0（前驱）", "{-100, -100, 0, 100}", "sum(1, p-1) = 2 → kth(2) - OFF", "-100"],
                ["6 -100（后继）", "{-100, -100, 0, 100}", "sum(1, p) + 1 = 3 → kth(3) - OFF", "0"],
                ["2 -100, 4 1", "{-100, 0, 100}", "删 1 个 -100 后 kth(1) - OFF", "-100"],
            ],
            col_widths=[2.6, 2.75, 3.45, 1.2],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "start", "center"],
            row_tones=["white", "sky", "mint", "violet", "amber"],
        )
    with s.group("s24-info", bounds=Rect(64, 510, 1152, 72)) as g:
        C.add_card_in(g, 64, 510, 1152, 72, tone="slate", radius=12)
        C.add_rich_text_in(g, 88, 510, 1104, "极端测点核查：若 `x = -10^{7}`，则 `p = x + OFF = 1`；查排名时 `L = 1, R = 0` 触发 `L > R` 直接返 `0` → 排名为 `1` √。", size=18.0, color=C.TEXT, valign="middle", box_h=72, leading=1.0)
    C.add_callout(s, "s24-call", 64, 598, 1152, 56, "无须讨论空指针、无须手写旋转、无须随机优先级：全套逻辑仅 70 行，考场极难写挂！", tone="sky", size=19.0)
    M.save_slide(s, 24, "p3369_trace")


def slide_25_p3369_code1() -> None:
    s = M.make_slide(25, "08 · 母题二代码 (1/5)", "P3369 源码：常量、节点池与动态开点 update")
    C.add_code_box(
        s, "s25-code", 64, 150, 686, M.P3369_CODE[0:15],
        title="P3369_dynamic.cpp (L1-15)", hl_lines=[2, 3, 4, 8, 10, 11], size_px=17.5, line_h_px=24.5, head_h=34, pad_y=10, start_ln=1,
    )
    with s.group("s25-r", bounds=Rect(770, 150, 446, 434)) as g:
        C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 794, 170, 398, "常量核对", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 794, 210, 398, [
            "`OFF = 10000001`：`[-10^{7}, 10^{7}]` → `[1, V]`",
            "`Maxnode = 2500000`：约 `25 × 10^{5}`",
            "总内存：`3 × 2.5M × 4B` 约 **30 MB**",
        ], size=18.0, bullet_color="#8B5CF6", space_after=12)
        C.add_card_in(g, 770, 392, 446, 192, tone="amber", radius=16)
        C.add_rich_text_in(g, 794, 412, 398, "如果值域扩大到 10^{9}？", size=20.0, bold=True, color="#B45309", leading=1.0)
        C.add_rich_text_in(g, 794, 452, 398, "`log_{2}(2×10^{9})` 约 `31`，把节点池扩到 `3200000` 并把 `l, r, mid` 换成 `ll` 即可（约 40 MB）！", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s25-call", 64, 602, 1152, 52, "提醒：第 8 行 `int &u` 引用符号是动态开点的命门，漏写则整棵树永远为空！", tone="pink", size=18.5)
    M.save_slide(s, 25, "p3369_code1")


def slide_26_p3369_code2() -> None:
    s = M.make_slide(26, "08 · 母题二代码 (2/5)", "P3369 源码：update 递归与 querySum")
    C.add_code_box(
        s, "s26-code", 64, 150, 686, M.P3369_CODE[15:30],
        title="P3369_dynamic.cpp (L16-30)", hl_lines=[17, 19, 23, 24, 29], size_px=17.5, line_h_px=24.5, head_h=34, pad_y=10, start_ln=16,
    )
    with s.group("s26-r", bounds=Rect(770, 150, 446, 434)) as g:
        C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 794, 170, 398, "querySum() 防护点", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 794, 210, 398, [
            "第 23 行：空节点或空区间立刻返回 0",
            "第 25 行：完全包含直接返回 `cnt[u]`",
            "第 29 行：递归传 `ls[u]` 而非 `u << 1`",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
        C.add_card_in(g, 770, 392, 446, 192, tone="sky", radius=16)
        C.add_rich_text_in(g, 794, 412, 398, "别与静态版写混！", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 794, 452, 398, "静态树是 `u << 1` / `u << 1 | 1`；\n动态开点通篇**全部使用 `ls[u]` / `rs[u]`**，混用一处即 WA/RE。", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s26-call", 64, 602, 1152, 52, "代码复查窍门：写完后用 Ctrl+F 搜一遍 `<<`，动态开点里只应出现在求 `mid` 那几行！", tone="sky", size=18.5)
    M.save_slide(s, 26, "p3369_code2")


def slide_27_p3369_code3() -> None:
    s = M.make_slide(27, "08 · 母题二代码 (3/5)", "P3369 源码：kth 递归与操作读入")
    C.add_code_box(
        s, "s27-code", 64, 150, 686, M.P3369_CODE[30:45],
        title="P3369_dynamic.cpp (L31-45)", hl_lines=[34, 39, 40, 41], size_px=17.5, line_h_px=24.5, head_h=34, pad_y=10, start_ln=31,
    )
    with s.group("s27-r", bounds=Rect(770, 150, 446, 434)) as g:
        C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 794, 170, 398, "kth() 零冗余写法", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 794, 210, 398, [
            "第 36 行：`l == r` 返回偏移后的值域下标",
            "第 39 行：`cnt[ls[u]]` 空儿子安全为 `0`",
            "第 41 行：右钻别忘减 `cnt[ls[u]]`",
        ], size=18.0, bullet_color="#10B981", space_after=12)
        C.add_card_in(g, 770, 392, 446, 192, tone="mint", radius=16)
        C.add_rich_text_in(g, 794, 412, 398, "为何免除 !u 特判？", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 794, 452, 398, "因为合法查询保证 `1 ≤ k ≤ cnt[rt]`，沿路总能走到一个真实存在的叶子节点。", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s27-call", 64, 602, 1152, 52, "若题目可能出现非法 `k`（超过当前总数），进入 `kth` 前先判 `if (k > cnt[rt])`。", tone="amber", size=18.5)
    M.save_slide(s, 27, "p3369_code3")


def slide_28_p3369_code4() -> None:
    s = M.make_slide(28, "08 · 母题二代码 (4/5)", "P3369 源码：插入、删除、排名与第 k 小")
    C.add_code_box(
        s, "s28-code", 64, 150, 774, M.P3369_CODE[45:60],
        title="P3369_dynamic.cpp (L46-60)", hl_lines=[54, 56, 58, 60], size_px=16.8, line_h_px=24.5, head_h=34, pad_y=10, start_ln=46,
    )
    with s.group("s28-r", bounds=Rect(856, 150, 360, 434)) as g:
        C.add_card_in(g, 856, 150, 360, 224, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 880, 170, 312, "前 4 种操作核对", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 880, 210, 312, [
            "op 1：插入 `+1`",
            "op 2：删除 `-1`",
            "op 3：`sum(1, p-1) + 1`",
            "op 4：`kth(x) - OFF`",
        ], size=17.5, bullet_color="#8B5CF6", space_after=10)
        C.add_card_in(g, 856, 392, 360, 192, tone="amber", radius=16)
        C.add_rich_text_in(g, 880, 412, 312, "删除不存在值？", size=20.0, bold=True, color="#B45309", leading=1.0)
        C.add_rich_text_in(g, 880, 452, 312, "未保证存在时，先查 `sum(p, p) > 0` 再执行 `-1` 防负计数。", size=17.5, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s28-call", 64, 602, 1152, 52, "注意：`kth` 返回值一定记得 **`- OFF`** 还原真实数值，否则答案永远多出一千万！", tone="violet", size=18.5)
    M.save_slide(s, 28, "p3369_code4")


def slide_29_p3369_code5() -> None:
    s = M.make_slide(29, "08 · 母题二代码 (5/5)", "P3369 源码：前驱、后继与完整结束")
    C.add_code_box(
        s, "s29-code", 64, 150, 720, M.P3369_CODE[60:73],
        title="P3369_dynamic.cpp (L61-73)", hl_lines=[63, 64, 68, 69], size_px=17.5, line_h_px=26.5, head_h=34, pad_y=12, start_ln=61,
    )
    with s.group("s29-r", bounds=Rect(804, 150, 412, 434)) as g:
        C.add_card_in(g, 804, 150, 412, 224, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 828, 170, 364, "前驱后继对称公式", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 828, 210, 364, [
            "前驱：`rk = sum(1, p - 1)`",
            "取 `kth(rk) - OFF`（不加 1）",
            "后继：`rk = sum(1, p) + 1`",
            "取 `kth(rk) - OFF`（要加 1）",
        ], size=18.0, bullet_color="#10B981", space_after=10)
        C.add_card_in(g, 804, 392, 412, 192, tone="mint", radius=16)
        C.add_rich_text_in(g, 828, 412, 364, "实测验收结果", size=20.5, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 828, 452, 364, [
            "样例：`106465 / 84185 / 492737` √",
            "极值 `±10^{7}` 边界测试通过 √",
            "`g++-15 -Wall -Wextra -Werror` 零警告",
        ], size=17.5, bullet_color="#10B981", space_after=10)
    C.add_callout(s, "s29-call", 64, 602, 1152, 52, "完整 73 行程序即 AC 模板！全部代码已通过严格编译与边界用例验收。", tone="mint", size=18.5)
    M.save_slide(s, 29, "p3369_code5")


def slide_30_space_calc() -> None:
    s = M.make_slide(30, "09 · 工程估算", "动态开点内存账本：如何避免 MLE / RE？")
    with s.group("s29-tbl", bounds=Rect(64, 152, 1152, 290)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 290,
            headers=["修改次数 q", "值域跨度 V", "单次最多新建", "建议 Maxnode", "约占内存（3 个 int）"],
            rows=[
                ["1 × 10^{5}", "2 × 10^{7}", "26 节点", "2.6 × 10^{6}", "约 31 MB"],
                ["1 × 10^{5}", "2 × 10^{9}", "32 节点", "3.2 × 10^{6}", "约 38 MB"],
                ["2 × 10^{5}", "1 × 10^{9}", "31 节点", "6.2 × 10^{6}", "约 74 MB"],
                ["5 × 10^{5}", "1 × 10^{9}", "31 节点", "1.55 × 10^{7}", "约 186 MB（偏紧！）"],
            ],
            col_widths=[1.6, 1.8, 1.9, 2.1, 2.6],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["white", "sky", "white", "pink"],
        )
    with s.group("s29-tips", bounds=Rect(64, 462, 1152, 120)) as g:
        C.add_card_in(g, 64, 462, 560, 120, tone="mint", radius=14)
        C.add_rich_text_in(g, 88, 480, 512, "省空间绝招一：能离散化优先离散化", size=19.0, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 88, 516, 512, "离线 `q = 5×10^{5}` 时先离散化到 `1..5×10^{5}`，空间直降 8 倍到 8 MB。", size=17.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 656, 462, 560, 120, tone="amber", radius=14)
        C.add_rich_text_in(g, 680, 480, 512, "省空间绝招二：只开必须的字段", size=19.0, bold=True, color="#B45309", leading=1.0)
        C.add_rich_text_in(g, 680, 516, 512, "不把 `l, r` 存进 `struct node`，递归传参直省 40% 内存！", size=17.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s29-call", 64, 598, 1152, 56, "算账公式：节点数约 `q × (ceil(log_{2} V) + 1)`；开完数组立刻核对 `数组大小 × 字节数 ≤ 内存限制 × 0.8`。", tone="sky", size=18.5)
    M.save_slide(s, 30, "space_calc")


def slide_30_vs_treap() -> None:
    s = M.make_slide(31, "09 · 方案横评", "动态开点权值线段树 vs 平衡树（FHQ-Treap）")
    with s.group("s30-tbl", bounds=Rect(64, 152, 1152, 298)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 298,
            headers=["对比维度", "动态开点权值线段树", "FHQ-Treap（第 73 讲）"],
            rows=[
                ["代码长度与上手难度", "短（~65 行），无旋转无随机", "中等（~95 行），需维护 split / merge"],
                ["空间复杂度", "O(q log V)（大值域稍占内存）", "严格 O(n)（最省内存）"],
                ["时间复杂度", "确定性 O(log V)（常数稳定）", "期望 O(log n)（按节点数）"],
                ["值域 / 字符串 / 翻转", "不支持区间翻转（无按排名下标）", "支持文艺平衡树区间翻转"],
                ["多集合合并 / 可持久化", "天然极简（第 72、74 讲）", "支持但细节略多"],
            ],
            col_widths=[2.4, 3.8, 3.8],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "start", "start"],
            row_tones=["mint", "white", "sky", "pink", "violet"],
        )
    with s.group("s30-rule", bounds=Rect(64, 470, 1152, 108)) as g:
        C.add_card_in(g, 64, 470, 1152, 108, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "赛场决策口诀", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 524, 1100, "只维护**数值集合**（排名 / 第 k 小 / 前驱后继 / 值域和）→ 优先写**动态开点权值线段树**，10 分钟零 bug！\n若涉及**序列区间翻转、拼接或内存 ≤ 64 MB 且 `n = 5×10^{5}`** → 切回 FHQ-Treap（Stage 6 第 73 讲）。", size=18.0, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s30-call", 64, 598, 1152, 56, "顺便记住：如果只是多组集合求并/前驱后继且不需要 `kth`，STL 的 `multiset` 往往 5 行就能解决。", tone="slate", size=18.5)
    M.save_slide(s, 31, "vs_treap")


def slide_31_dynamic_range_preview() -> None:
    s = M.make_slide(32, "09 · 进阶视野", "动态开点也能区间修改？懒标记下的两行改动")
    with s.group("s31-left", bounds=Rect(64, 152, 620, 424)) as g:
        C.add_code_box_in(
            g, 64, 152, 620,
            [
                "void pushdown(int u, int l, int r)",
                "{",
                "    if (!tag[u])",
                "        return;",
                "    int mid = (l + r) >> 1;",
                "    if (!ls[u])",
                "        ls[u] = ++tot;",
                "    if (!rs[u])",
                "        rs[u] = ++tot;",
                "    sum[ls[u]] += 1LL * tag[u] * (mid - l + 1);",
                "    sum[rs[u]] += 1LL * tag[u] * (r - mid);",
                "    tag[ls[u]] += tag[u];",
                "    tag[rs[u]] += tag[u];",
                "    tag[u] = 0;",
                "}",
            ],
            title="dynamic_lazy.cpp", hl_lines=[6, 7, 8, 9], size_px=16.5, line_h_px=22.5,
        )
    with s.group("s31-right", bounds=Rect(704, 152, 512, 424)) as g:
        C.add_card_in(g, 704, 152, 512, 206, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 728, 172, 464, "关键变化只有 2 行！", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 728, 212, 464, [
            "下传懒标记前，儿子可能还不存在",
            "先判 `if (!ls[u]) ls[u] = ++tot;` 再改值",
            "典型母题：CF 915E《Physical Education Lessons》（`n = 10^{9}` 区间推平）",
        ], size=18.0, bullet_color="#8B5CF6", space_after=10)
        C.add_card_in(g, 704, 376, 512, 200, tone="violet", radius=16)
        C.add_rich_text_in(g, 728, 396, 464, "未来通往何处？", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 728, 436, 464, [
            "第 37 讲：**扫描线**（离线大坐标矩形面积并）",
            "第 72 讲：**主席树**（共享旧节点的历史版本树）",
            "第 74 讲：**线段树合并**（两棵动态树 `merge(a, b)`）",
        ], size=18.0, bullet_color="#8B5CF6", space_after=10)
    C.add_callout(s, "s31-call", 64, 598, 1152, 56, "警惕空间倍增：动态开点带 `pushdown` 时每次查询也可能下放开新点，节点池要按 `(修改 + 查询)` 估算！", tone="amber", size=18.5)
    M.save_slide(s, 32, "dynamic_range_preview")


def slide_32_bridge_bsearch() -> None:
    s = M.make_slide(33, "10 · 引出线段树二分", "问题升级：如何在 [L, R] 里找「最左 ≥ x」的位置？")
    with s.group("s32-arr", bounds=Rect(64, 152, 1152, 150)) as g:
        C.add_card_in(g, 64, 152, 1152, 150, tone="white", radius=16)
        C.add_rich_text_in(g, 90, 168, 1100, "支持单点修改 `a[pos] = val`，询问区间 `[L, R]` 内**最靠左且 `a[i] ≥ x` 的下标 `i`**（不存在返回 `-1`）：", size=19.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_array_strip_in(
            g, 110, 228, ["2", "5", "1", "7", "3", "9"],
            indices=["1", "2", "3", "4", "5", "6"],
            tones=["white", "white", "white", "mint", "white", "sky"],
            cell_w=108, cell_h=50, gap=18, center_in=(90, 1100), val_size=20.0,
        )
    with s.group("s32-cmp", bounds=Rect(64, 322, 1152, 256)) as g:
        C.add_card_in(g, 64, 322, 560, 256, tone="pink", radius=16, accent_left="#E86CA0")
        C.add_chip_in(g, 88, 342, 290, 32, "朴素：外层二分 + 区间查", tone="pink", size=16.0)
        C.add_bullets_in(g, 88, 390, 512, [
            "因为 `prefixMax(L, i)` 具有单调性 → 二分下标 `mid`",
            "每次 `check(mid)` 调一次 `queryMax(L, mid)`",
            "时间复杂度：**`O(log n × log n) = O(log^{2} n)`**",
            "`n, q = 2×10^{5}` 时约 6,400 万次递归，容易 TLE！",
        ], size=18.5, bullet_color="#E86CA0", space_after=10)
        C.add_card_in(g, 656, 322, 560, 256, tone="mint", radius=16, accent_left="#10B981")
        C.add_chip_in(g, 680, 342, 290, 32, "优雅：直接在线段树上二分", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 390, 512, [
            "线段树自身本来就是一棵**按区间切半的二分树**！",
            "维护区间最大值 `mx[u]`，若 `mx[u] < x` 立刻剪枝",
            "先搜左子树，找到了就直接返回，不再碰右子树",
            "时间复杂度骤降到严格 **`O(log n)`**，快 5–10 倍！",
        ], size=18.5, bullet_color="#10B981", space_after=10)
    C.add_callout(s, "s32-call", 64, 598, 1152, 56, "核心洞见：在 `kth` 里我们其实已经用过一次线段树二分！现在把它推广到任意 `[L, R]` 区间。", tone="mint", size=19.0)
    M.save_slide(s, 33, "bridge_bsearch")


def build_part2() -> None:
    slide_17_huge_domain()
    slide_18_node_pool()
    slide_19_ref_param()
    slide_20_dynamic_query()
    slide_21_neg_mid_trap()
    slide_22_p3369_stmt()
    slide_23_pred_succ_proof()
    slide_24_p3369_trace()
    slide_25_p3369_code1()
    slide_26_p3369_code2()
    slide_27_p3369_code3()
    slide_28_p3369_code4()
    slide_29_p3369_code5()
    slide_30_space_calc()
    slide_30_vs_treap()
    slide_31_dynamic_range_preview()
    slide_32_bridge_bsearch()
