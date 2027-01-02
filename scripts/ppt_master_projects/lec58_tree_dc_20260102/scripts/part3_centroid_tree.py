"""Part 3 (slides 24-38): Dynamic centroid tree (P6329) & complete code."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s24_orig_vs_ct() -> None:
    s = M.make_slide(24, "03 · 点分树", "原树 vs 点分树：把瘦高树“压扁”成 O(log n) 矮树")
    with s.group("s24-l", bounds=Rect(64, 156, 562, 420)) as g:
        M.card_with_badge(g, 64, 156, 562, 420, "1", "原树：链长可达 n（用来算真实距离）", tone="sky", accent_top=C.PRIMARY)
        chain_n = {str(i): (124 + (i - 1) * 110, 310, str(i), "sky") for i in range(1, 6)}
        chain_e = [(str(i), str(i + 1), C.PRIMARY, 2.8, None, False) for i in range(1, 5)]
        C.draw_graph_in(g, chain_n, chain_e, r=22.0, size=17.0)
        C.add_bullets_in(g, 92, 398, 506, [
            "节点 1 到节点 5 真实距离 dist(1, 5) = 4",
            "点分树不保存真实边权，只保存归属层级！",
            "所以必须配一个 O(1) 欧拉序 ST 表求 LCA 距离",
        ], size=17.0, bullet_color=C.PRIMARY, space_after=10)
    with s.group("s24-r", bounds=Rect(654, 156, 562, 420)) as g:
        M.card_with_badge(g, 654, 156, 562, 420, "2", "点分树：树高 <= ceil(log2 n)（用来跳祖先）", tone="violet", accent_top=C.TONES["violet"]["strong"])
        ct_n = {
            "3": (935, 250, "3", "amber"),
            "2": (800, 326, "2", "violet"),
            "4": (1070, 326, "4", "violet"),
            "1": (730, 376, "1", "mint"),
            "5": (1140, 376, "5", "mint"),
        }
        ct_e = [
            ("3", "2", C.TONES["violet"]["strong"], 2.8, None, True),
            ("3", "4", C.TONES["violet"]["strong"], 2.8, None, True),
            ("2", "1", C.TONES["mint"]["strong"], 2.4, None, True),
            ("4", "5", C.TONES["mint"]["strong"], 2.4, None, True),
        ]
        C.draw_graph_in(g, ct_n, ct_e, r=20.0, size=16.0)
        C.add_rich_text_in(g, 682, 420, 506, "神奇性质：对任意节点 u，它沿点分树父亲 pfa[x] 一路跳到根，最多只有 O(log n) 步！", size=17.0, bold=True, color=C.TONES["violet"]["text"], leading=1.42)
        C.add_chip_in(g, 760, 504, 350, 34, "更新 / 查询只需沿 pfa 跳 17 步！", tone="violet", size=15.0)
    C.add_callout(s, "s24-call", 64, 600, 1152, 54, "黄金口诀：原树负责算距离 getDist(u, v)，点分树负责沿 pfa 跳祖先统计！", tone="violet", size=18.5)
    M.save_slide(s, 24, "orig_vs_ct")


def _s25_t1_t2_formula() -> None:
    s = M.make_slide(25, "03 · 双 BIT 容斥", "P6329《震波》：T1 存自己子树，T2 扣儿子重算！")
    C.add_formula(s, "s25-f1", r"\mathrm{ans}(u, k) = T_1[u].\mathrm{ask}(k) + \sum_{x \to p} \big(T_1[p].\mathrm{ask}(k - d) - T_2[x].\mathrm{ask}(k - d)\big)", 64, 158, 1152, 92, size=21.0, color=C.TEXT)
    with s.group("s25-cards", bounds=Rect(64, 272, 1152, 306)) as g:
        C.add_card_in(g, 64, 272, 562, 304, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 294, 506, "T1[x]：存点分树子树 x 内所有点的贡献", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 92, 334, 506, "下标 = 原树距离 dist(v, x)\n含义：所有到 x 距离 <= r 的点权之和！\n\n当查 ask(u, k) 时，第一项 T1[u].ask(k) 已经把\n“u 在点分树里的整棵子树”全部算好了！", size=17.0, color=C.TEXT, leading=1.5)
        C.add_card_in(g, 654, 272, 562, 304, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 682, 294, 506, "T2[x]：存点分树子树 x 到“父亲 pfa[x]”的距离", size=19.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 682, 334, 506, "下标 = 原树距离 dist(v, pfa[x])\n含义：在父亲 p = pfa[x] 的账本 T1[p] 中，\n把属于儿子 x 子树的那一部分提前扣除！\n\n一加 T1[p]、一减 T2[x]，恰不重不漏！", size=17.0, color=C.TEXT, leading=1.5)
    C.add_callout(s, "s25-call", 64, 600, 1152, 54, "由于距离下标可能为 0，动态 BIT 内部统一执行 x++ 变成 1-indexed！", tone="amber", size=18.5)
    M.save_slide(s, 25, "t1_t2_formula")


def _s26_p6329_stmt() -> None:
    s = M.make_slide(26, "03 · 母题 P6329", "洛谷 P6329《震波》：在线点权修改 + 邻域查询")
    with s.group("s26-stmt", bounds=Rect(64, 156, 1152, 186)) as g:
        C.add_card_in(g, 64, 156, 1152, 184, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 176, 1096, "题意精简（n, m <= 10^{5}，强制在线 xor lastAns）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 210, 1096, [
            "一棵 n 个节点的无权树（边权均为 1），每个点有初始点权 val[i]",
            "操作 0 x k：输出所有满足 dist(x, y) <= k 的点 y 的点权之和",
            "操作 1 x v：将点 x 的点权修改为 v",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=10)
    with s.group("s26-3", bounds=Rect(64, 366, 1152, 210)) as g:
        cols = [
            ("1", "O(1) LCA 算距离", "sky", "欧拉序 + ST 表预处理\nO(n log n) 建表，查询 O(1)\n绝不能用倍增 O(log n) 拖成双 log 慢！"),
            ("2", "动态 vector BIT", "mint", "每个点 u 的子树大小 curSz 不同\n用 vector<int> tr 动态分配\n总空间之和仅 O(n log n)！"),
            ("3", "强制在线 xor 解密", "violet", "x ^= lastAns; y ^= lastAns;\n只有 op == 0 时才更新 lastAns\n别在 op == 1 修改时误改 lastAns！"),
        ]
        for i, (num, tit, tn, txt) in enumerate(cols):
            cx = 64 + i * 392
            by = M.card_with_badge(g, cx, 366, 368, 210, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.5)
            C.add_rich_text_in(g, cx + 22, by, 324, txt, size=16.5, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s26-call", 64, 600, 1152, 54, "总复杂度：建树 O(n log n)，每次修改/查询严格 O(log^{2} n)，轻松 AC！", tone="mint", size=18.5)
    M.save_slide(s, 26, "p6329_stmt")


def _s27_to_s36_p6329_code() -> None:
    M.add_code_slide(
        27, "03 · P6329 代码", "震波 (1/10)：全局数组与欧拉序 ST 表", "p6329_c1",
        M.P6329_CODE, "p6329.cpp", 1, 16, [6, 8, 10, 15],
        "数组分工",
        ["st[20][2*Maxn] 存欧拉序上的深度", "pfa[u] 存点分树上的父亲编号", "struct BIT 用 vector 实现动态大小"],
        "为何开 2 * Maxn？",
        "欧拉序每次进入与回溯各记录一次，总长度严格为 2n - 1！",
        "动态 vector BIT 总长度 = 所有层子树大小之和 <= n log n！", "sky",
    )
    M.add_code_slide(
        28, "03 · P6329 代码", "震波 (2/10)：BIT::add() 与 +1 偏移", "p6329_c2",
        M.P6329_CODE, "p6329.cpp", 17, 32, [21, 22, 24, 29, 30],
        "防越界三重保险",
        ["x++：把距离 0 合法映射为树状数组下标 1", "add 中 x > sz 直接 return 忽略超长距离", "ask 中 x <= 0 返回 0，x > sz 截断为 sz"],
        "为什么要截断而不是 return？",
        "当 k - d 大于该子树最大深度时，整个子树都满足 <= k，应查全树总和 ask(sz)！",
        "把 ask(x > sz) 误写成 return 0 是震波最隐蔽的 WA 陷阱！", "mint",
    )
    M.add_code_slide(
        29, "03 · P6329 代码", "震波 (3/10)：BIT::ask() 与 dfsEuler()", "p6329_c3",
        M.P6329_CODE, "p6329.cpp", 33, 48, [36, 42, 43, 44],
        "欧拉序生成规则",
        ["刚进 u 时记 dep[u] 并存 pos[u] = dfnCnt", "每递归完一个儿子 v，回来再记一次 dep[u]", "两点之间欧拉序的最小深度即 LCA 深度！"],
        "不用存节点编号！",
        "我们只需要距离 dep[u] + dep[v] - 2 * lcaDep，直接把深度塞进 ST 表更省事！",
        "只存深度数值就能算距离，少写一半代码！", "violet",
    )
    M.add_code_slide(
        30, "03 · P6329 代码", "震波 (4/10)：buildST() 与 O(1) getDist()", "p6329_c4",
        M.P6329_CODE, "p6329.cpp", 49, 63, [51, 56, 60],
        "ST 表预处理",
        ["预处理 lg2[i] = lg2[i >> 1] + 1", "倍增合并相邻两段区间取 min", "预处理时间 O(n log n)，总计 ~0.02s"],
        "查询 O(1) 威力",
        "每次修改/查询会调约 34 次 getDist()；用 ST 表 O(1) 让总常数直降 10 倍！",
        "这正是震波卡倍增 LCA 却放过 ST 表 LCA 的原因！", "sky",
    )
    M.add_code_slide(
        31, "03 · P6329 代码", "震波 (5/10)：getDist() 与 getRoot()", "p6329_c5",
        M.P6329_CODE, "p6329.cpp", 64, 79, [66, 70, 71, 72],
        "距离计算公式",
        ["确保 l <= r（若 l > r 则 swap）", "k = lg2[r - l + 1] 取覆盖长度", "ret = dep[u] + dep[v] - 2 * lcaDep"],
        "无需特殊判 u == v",
        "当 u == v 时 l == r，lcaDep = dep[u]，公式返回 0，天然正确！",
        "getRoot 与静态点分治完全一致，一次学会终身复用！", "mint",
    )
    M.add_code_slide(
        32, "03 · P6329 代码", "震波 (6/10)：建点分树 buildCT()", "p6329_c6",
        M.P6329_CODE, "p6329.cpp", 73, 88, [78, 82, 85, 86],
        "建立点分树前先找重心",
        ["getRoot 与静态点分治完全一致", "mx[u] 同时取儿子最大值和 totSz - siz[u]", "mx[u] < mx[rt] 时刷新重心 rt"],
        "为何 pfa 只需记录父节点？",
        "因为无论是修改还是查询，我们都只需要一路往上跳到点分树根！",
        "不需要保存儿子列表，一个一维数组 pfa[] 搞定整棵点分树！", "violet",
    )
    M.add_code_slide(
        33, "03 · P6329 代码", "震波 (7/10)：buildCT 递归建树", "p6329_c7",
        M.P6329_CODE, "p6329.cpp", 89, 104, [91, 92, 93, 101, 102],
        "递归建树收尾",
        ["vis[u] = 1 标记当前重心已入点分树", "按 curSz 初始化动态 t1[u], t2[u]", "绑定 pfa[rt] = u 并递归 buildCT"],
        "建树完毕",
        "此时整棵点分树树高严格 <= ceil(log2 n)，最多只有 17 层！",
        "buildCT 只跑一次，接下来所有修改/查询都是顺着 pfa 爬 17 步！", "amber",
    )
    M.add_code_slide(
        34, "03 · P6329 代码", "震波 (8/10)：在线修改 update()", "p6329_c8",
        M.P6329_CODE, "p6329.cpp", 105, 113, [107, 109, 111],
        "沿 pfa 一路记账",
        ["对 x = u, pfa[u], ... 到根逐个更新", "t1[x].add(getDist(u, x), delta)", "若 pfa[x] != 0，同步更新 t2[x]"],
        "注意参数 delta",
        "单点修改为新值 y 时，传入的差值是 y - val[x]，并别忘随后 val[x] = y！",
        "仅 9 行代码完成动态点分树在线单点修改！", "sky",
    )
    M.add_code_slide(
        35, "03 · P6329 代码", "震波 (9/10)：在线查询 query()", "p6329_c9",
        M.P6329_CODE, "p6329.cpp", 114, 123, [116, 119, 120],
        "沿 pfa 一路容斥累加",
        ["先拿自己子树的答案 ret = t1[u].ask(k)", "向上每跳一步 x -> pfa[x]，算 d = dist(u, pfa[x])", "加上 t1[pfa[x]].ask(k - d) 减去 t2[x].ask(k - d)"],
        "如果 k - d < 0？",
        "BIT::ask 内部已有 if (x <= 0) return 0; 自动安全返回 0！",
        "仅 10 行代码完成在线任意半径邻域权值和查询！", "mint",
    )
    M.add_dual_code_slide(
        36, "03 · P6329 代码", "震波 (10/10)：主函数与强制在线解密", "p6329_c10",
        M.P6329_CODE, "p6329.cpp", 124, 139, [138, 139], 140, 155, [145, 151, 152],
        "第 156–165 行执行 op == 1 差值更新与 return 0，完整 165 行零压缩 AC！", "violet",
    )


def _s37_s38_ct_tips() -> None:
    s = M.make_slide(37, "03 · P6329 细节", "震波收尾：update 差值与强制在线解密核对")
    C.add_code_box(
        s, "s37-code", 64, 164, 580, list(M.P6329_CODE[155:165]),
        title="p6329.cpp (L156-165)", hl_lines=[161, 162],
        size_px=17.5, line_h_px=30.0, head_h=36, pad_y=14, start_ln=157,
    )
    with s.group("s37-r", bounds=Rect(664, 164, 552, 340)) as g:
        C.add_card_in(g, 664, 164, 552, 160, tone="white", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 692, 184, 496, "坑 1：先算 y - val[x]，再写 val[x] = y", size=19.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_rich_text_in(g, 692, 222, 496, "写反会导致差值恒为 0，所有修改全部静默失效！", size=17.0, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 664, 342, 552, 160, tone="white", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 692, 362, 496, "坑 2：t1[x] / t2[x] 空间不要开满 Maxn", size=19.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 692, 400, 496, "用 curSz = siz[v] 动态开 vector，总内存仅 ~18 MB！", size=17.0, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s37-call", 64, 600, 1152, 54, "只要理解 T1 存自己、T2 扣父亲重算，任何动态点分树题都能套模板秒杀！", tone="mint", size=18.5)
    M.save_slide(s, 37, "p6329_tail")

    s2 = M.make_slide(38, "03 · 点分树总览", "学会点分树后，你还能秒切哪些名题？")
    rows = [
        ["洛谷 P6329《震波》", "在线单点改 + 距 u <= k 权值和", "双 BIT (T1/T2) 容斥"],
        ["洛谷 P2056《捉迷藏》", "在线开关灯 + 维护最远黑点对", "堆套堆（可删优先队列）"],
        ["洛谷 P3345《幻想乡战略游戏》", "在线改点权 + 求带权树重心", "点分树上贪心往下走"],
        ["BZOJ 3730《震波》进阶", "带负权/距离区间 [L, R]", "ask(R) - ask(L - 1)"],
    ]
    with s2.group("s38-tbl", bounds=Rect(64, 166, 1152, 330)) as g:
        C.add_table_in(g, 64, 166, 1152, 316, ["题目", "核心操作", "挂载数据结构"], rows, [360, 432, 360], header_size=19.0, cell_size=17.5)
    C.add_callout(s2, "s38-call", 64, 600, 1152, 54, "点分树万能模板 = “固定分治骨架” + “每个重心挂一个适合题目维护的小结构”！", tone="violet", size=18.5)
    M.save_slide(s2, 38, "ct_applications")


def build_part3() -> None:
    _s24_orig_vs_ct()
    _s25_t1_t2_formula()
    _s26_p6329_stmt()
    _s27_to_s36_p6329_code()
    _s37_s38_ct_tips()
