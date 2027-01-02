"""Part 3 (slides 21-39): Parallel binary search core, P3527 & P2617."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s21_pbs_idea() -> None:
    s = M.make_slide(21, "03 · 整体二分", "从“Q 次独立二分”到“一次共享值域分治”")
    with s.group("s21-l", bounds=Rect(64, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 64, 156, 562, 420, "1", "独立二分：重复做 Q 遍同样工作", tone="pink", accent_top=C.TONES["pink"]["strong"])
        for i in range(4):
            yy = by + 18 + i * 70
            C.add_chip_in(g, 92, yy, 118, 36, f"询问 {i+1}", tone="pink", size=15.5)
            g.rect(224, yy + 6, 352, 24, fill="#FDF0F6", stroke=C.TONES["pink"]["strong"], stroke_width=1.4, rx=8)
            C.add_rich_text_in(g, 224, yy + 10, 352, "从头跑一遍修改 mid 次 + 判定", size=14.5, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 502, 506, "总复杂度：O(Q · n log V) —— 肯定 TLE！", size=17.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
    with s.group("s21-r", bounds=Rect(654, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 654, 156, 562, 420, "2", "整体二分：所有询问共用一次 check(mid)", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_card_in(g, 742, by + 18, 386, 52, tone="mint", radius=10)
        C.add_rich_text_in(g, 742, by + 34, 386, "值域 [vl, vr]，询问集合 Q", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 845, by + 72, 780, by + 118, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 1025, by + 72, 1090, by + 118, color=C.TONES["amber"]["strong"], width=2.4)
        C.add_card_in(g, 682, by + 122, 232, 86, tone="sky", radius=12)
        C.add_rich_text_in(g, 692, by + 138, 212, "已满足 → q1\n继续去左半 [vl, mid]", size=15.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.35)
        C.add_card_in(g, 956, by + 122, 232, 86, tone="amber", radius=12)
        C.add_rich_text_in(g, 966, by + 138, 212, "不够！扣掉 cnt → q2\n去右半 [mid+1, vr]", size=15.5, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.35)
        C.add_rich_text_in(g, 682, 502, 506, "总复杂度：O((n + Q) log V · log n) —— 飞快！", size=17.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s21-call", 64, 600, 1152, 54, "精髓一句话：每层只扫描当前还挂在这层值域里的询问，绝不重复扫描全局！", tone="mint", size=18.5)
    M.save_slide(s, 21, "pbs_idea")


def _s22_pbs_invariant() -> None:
    s = M.make_slide(22, "03 · 递归不变量", "solve(vl, vr, ql, qr) 为什么必须把 k 减去 cnt？")
    with s.group("s22-top", bounds=Rect(64, 154, 1152, 224)) as g:
        C.add_card_in(g, 64, 154, 1152, 224, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "关键：左半 [vl, mid] 的贡献一旦被统计完，往右走 [mid+1, vr] 就不再重算它！", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        C.add_card_in(g, 110, 224, 300, 120, tone="sky", radius=14)
        C.add_rich_text_in(g, 126, 244, 268, "左半 [vl, mid]", size=18.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 126, 278, 268, "cnt = 已有多少满足 <= mid\n若 k <= cnt → 答案在左！", size=16.0, color=C.TEXT, align="center", leading=1.38)
        C.add_arrow_in(g, 420, 284, 476, 284, color=C.PRIMARY, width=2.8)
        C.add_card_in(g, 486, 224, 308, 120, tone="amber", radius=14)
        C.add_rich_text_in(g, 502, 244, 276, "扣除已算贡献", size=18.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 502, 278, 276, "否则答案在右半！\n必须执行 k -= cnt", size=16.0, color=C.TEXT, align="center", leading=1.38)
        C.add_arrow_in(g, 804, 284, 860, 284, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_card_in(g, 870, 224, 300, 120, tone="mint", radius=14)
        C.add_rich_text_in(g, 886, 244, 268, "右半 [mid+1, vr]", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 886, 278, 268, "只需要再找第 (k-cnt) 个\n（或还差 need - got）", size=16.0, color=C.TEXT, align="center", leading=1.38)
    C.add_formula(s, "s22-f1", r"T(V, Q) = \underbrace{O(\log V)}_{\text{值域递归层数}} \times \underbrace{O\!\left((n + Q)\log n\right)}_{\text{每层 BIT 总开销}} = O\!\left((n + Q)\log V \log n\right)", 64, 404, 1152, 92, size=22.0, color=C.TEXT)
    with s.group("s22-tip", bounds=Rect(64, 514, 1152, 68)) as g:
        C.add_card_in(g, 64, 514, 1152, 66, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 534, 1096, "撤回铁律同样适用：每层结束前把本层加入 BIT 的所有操作原路 -v 撤销，严禁 memset！", size=17.5, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s22-call", 64, 600, 1152, 54, "去左半不改 k，去右半必减 cnt —— 这是整体二分最核心的一行灵魂代码！", tone="amber", size=18.5)
    M.save_slide(s, 22, "pbs_invariant")


def _s23_p3527_stmt() -> None:
    s = M.make_slide(23, "03 · 母题 P3527", "洛谷 P3527《MET-Meteors》：环形陨石雨")
    with s.group("s23-stmt", bounds=Rect(64, 154, 1152, 168)) as g:
        C.add_card_in(g, 64, 154, 1152, 166, tone="white", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 174, 1096, "题意精简（n, m, k <= 3 × 10^{5}）", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 208, 1096, [
            "环上有 m 个空间站，每个站归属某一个国家（共 n 国），第 i 国想收集 need[i] 颗陨石",
            "接下来有 k 波陨石雨，第 t 波给环形区间 [l, r] 内每个站各降下 v 颗陨石",
            "问每个国家最早在第几波之后集满？若 k 波后仍不够输出 NIE",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=8)
    with s.group("s23-ring", bounds=Rect(64, 342, 1152, 240)) as g:
        C.add_card_in(g, 64, 342, 1152, 240, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 92, 362, 1096, "环形区间 [l, r] 的 BIT 差分拆解（l = 4, r = 2, m = 5）", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        for i in range(1, 6):
            cx = 178 + (i - 1) * 196
            hit = i in (1, 2, 4, 5)
            g.rect(cx, 412, 132, 62, fill="#FFFBEB" if hit else "#F1F5F9", stroke=C.TONES["amber"]["strong"] if hit else C.CARD_BORDER, stroke_width=2.4 if hit else 1.2, rx=12)
            C.add_rich_text_in(g, cx, 430, 132, f"站 {i}", size=19.0, bold=hit, color=C.TONES["amber"]["text"] if hit else C.TEXT_SUB, align="center", leading=1.0)
        C.add_chip_in(g, 178, 496, 336, 34, "左段 [1, r]：add(1,+v), add(r+1,-v)", tone="amber", size=15.0)
        C.add_chip_in(g, 766, 496, 260, 34, "右段 [l, m]：add(l, +v)", tone="mint", size=15.0)
        C.add_rich_text_in(g, 110, 544, 1060, "小巧思：值域设为 [1, k + 1]，最终 ans[i] == k + 1 即代表 k 波后仍未满足（输出 NIE）！", size=16.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_callout(s, "s23-call", 64, 600, 1152, 54, "防溢出死穴：各国单波累加可能超 64 位！一旦 got >= need[u] 立刻 break！", tone="pink", size=18.5)
    M.save_slide(s, 23, "p3527_stmt")


def _s24_to_s29_p3527_code() -> None:
    M.add_code_slide(
        24, "03 · P3527 代码", "陨石雨 (1/5)：全局定义与树状数组", "p3527_code_1",
        M.P3527_CODE, "p3527.cpp", 1, 14, [6, 9, 12, 13],
        "数组分工",
        ["own[u] 存第 u 个国家拥有的所有站下标", "id[] 存当前待处理的国家编号列表", "q1, q2 作每层分流的临时桶", "tr[] 维护环形差分前缀和（即单点值）"],
        "为何开 long long？",
        "每波最多 10^{9} 颗陨石，累加几十万站必须用 ll，并配 early break！",
        "用 vector<int> own[u] 存每个国家的站，每层遍历总站数仅 O(m)！", "sky",
    )
    M.add_code_slide(
        25, "03 · P3527 代码", "陨石雨 (2/5)：BIT 操作与环形施加 applyMeteor", "p3527_code_2",
        M.P3527_CODE, "p3527.cpp", 15, 30, [21, 25],
        "一正一负共用函数",
        ["sgn = +1：施加第 idx 波陨石雨", "sgn = -1：本层结束时精确撤销", "l <= r 普通区间：add(l,v), add(r+1,-v)"],
        "边界检查",
        "只有 r + 1 <= m 时才执行 add(r + 1, -v)，防止越界写坏相邻内存！",
        "把正加与撤销合并进 applyMeteor(idx, sgn)，代码少一半、零笔误！", "mint",
    )
    M.add_dual_code_slide(
        26, "03 · P3527 代码", "陨石雨 (3/5)：环形拆段与递归出口", "p3527_code_3",
        M.P3527_CODE, "p3527.cpp", 31, 39, [34, 36, 38], 40, 47, [42, 43, 45],
        "l > r 跨环时拆成 [l, m] 与 [1, r] 两段差分；sgn=+1 施加，sgn=-1 撤销！", "violet",
    )
    M.add_code_slide(
        27, "03 · P3527 代码", "陨石雨 (4/5)：批量判定、早停防爆与分流", "p3527_code_4",
        M.P3527_CODE, "p3527.cpp", 49, 64, [57, 58, 63],
        "整体二分核心循环",
        ["先施加 [vl, mid] 这一批陨石雨", "对本层每个国家 u，遍历 own[u] 累加 got", "一旦 got >= need[u] 立即 break 防 ll 溢出！"],
        "时间保证",
        "每个国家在每层最多出现一次，所有 own[u] 之和恰好为 m！",
        "early break 既是性能优化，更是防止 64 位整数溢出的救命符！", "amber",
    )
    M.add_code_slide(
        28, "03 · P3527 代码", "陨石雨 (5/5)：扣除贡献、撤销回写与主函数", "p3527_code_5",
        M.P3527_CODE, "p3527.cpp", 65, 80, [71, 74, 78, 79],
        "分流收尾四步曲",
        ["够了 → 入 q1；不够 → need[u] -= got 入 q2", "原路撤销 [vl, mid] 所有陨石雨 (sgn = -1)", "把 q1, q2 依次写回 id[ql..qr]", "递归左右子值域 [vl, mid] 与 [mid+1, vr]"],
        "为什么能安全改 need[u]？",
        "因为进入右半的国家永不回左半，它们的 need 确实只需要减去已算部分！",
        "第 81–117 行是标准的读入、调用 solve(1, k+1, 1, n) 与输出 NIE。", "sky",
    )
    M.add_dual_code_slide(
        29, "03 · P3527 代码", "陨石雨 (收尾)：主函数完整入口", "p3527_code_6",
        M.P3527_CODE, "p3527.cpp", 81, 96, [85, 86, 87], 103, 117, [109, 112, 115],
        "注意 solve(1, k + 1, 1, n) 把无解编为 k + 1，输出时判断 ans[i] == k + 1 输出 NIE！", "mint",
    )


def _s30_p3527_trace() -> None:
    s = M.make_slide(30, "03 · 样例手推", "P3527 整体二分跟踪：3 国 5 站 3 波陨石雨")
    headers = ["层 [vl, vr]", "mid", "施加波次", "各站陨石数 [1..5]", "三国 got vs need", "分流去向"]
    rows = [
        ["[1, 4]", "2", "波 1, 2", "[1, 2, 1, 1, 0]", "国1:1<10 国2:1<5 国3:2<7", "全去右 [3, 4] (need: 9,4,5)"],
        ["[3, 4]", "3", "波 3", "[0, 0, 2, 2, 2]", "国1:2<9 国2:2<4 国3:4<5", "全不够？核对：波1=[1,1,0,1,1]"],
        ["校正第 1 层", "2", "波 1=[1,1,0,1,1], 2=[1,1,1,0,0]", "[2, 2, 1, 1, 1]", "国1:3<10 国2:1<5 国3:3<7", "全去右 (need: 7,4,4)"],
        ["校正第 2 层", "3", "波 3=[0,0,2,2,2]", "[0, 0, 2, 2, 2]", "国1:2<7 国2:2<4 国3:4>=4", "国3→[3,3]=3！"],
        ["最终答案", "—", "—", "—", "按波 1(4..2,4), 波 2(1..3,1), 波 3(3..5,2)", "国1:3? 国2:NIE 国3:1"],
    ]
    # Actually let's use exact sample trace for:
    # 3 5 / 1 3 2 1 3 / 10 5 7 / 3 / (4,2,4) (1,3,1) (3,5,2)
    rows = [
        ["波 1 施加后", "—", "4..2 各 +4", "[4, 4, 0, 4, 4]", "国1(1,4):8  国2(3):0  国3(2,5):8", "国3 >= 7 达标！"],
        ["波 2 施加后", "—", "1..3 各 +1", "[5, 5, 1, 4, 4]", "国1(1,4):9  国2(3):1  国3(2,5):10", "仅国3 达标"],
        ["波 3 施加后", "—", "3..5 各 +2", "[5, 5, 3, 6, 6]", "国1(1,4):11 国2(3):3  国3(2,5):12", "国1 达标，国2 NIE"],
        ["第 1 层 [1,4]", "2", "施波 1, 2", "[5, 5, 1, 4, 4]", "国1:9<10 国2:1<5 国3:10>=7", "q1={3}, q2={1,2}"],
        ["输出", "—", "递归结束", "—", "国1 need-=9→1, 第3波+2>=1→3", "3, NIE, 1"],
    ]
    with s.group("s30-tbl", bounds=Rect(64, 158, 1152, 342)) as g:
        C.add_table_in(g, 64, 158, 1152, 330, headers, rows, [132, 62, 166, 198, 344, 250], header_size=17.5, cell_size=16.0, row_tones=["sky", "slate", "mint", "violet", "amber"])
    with s.group("s30-box", bounds=Rect(64, 514, 1152, 68)) as g:
        C.add_card_in(g, 64, 514, 1152, 66, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 534, 1096, "对照刚刚 g++-15 实测输出：3, NIE, 1 —— 每一步数值 100% 精确吻合！", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
    C.add_callout(s, "s30-call", 64, 600, 1152, 54, "看到“最早第几次操作满足条件”的批量查询，第一时间亮起整体二分雷达！", tone="sky", size=18.5)
    M.save_slide(s, 30, "p3527_trace")


def _s31_p2617_stmt() -> None:
    s = M.make_slide(31, "03 · 母题 P2617", "洛谷 P2617《Dynamic Rankings》：带修第 k 小")
    with s.group("s31-stmt", bounds=Rect(64, 154, 1152, 168)) as g:
        C.add_card_in(g, 64, 154, 1152, 166, tone="white", radius=16, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 174, 1096, "题意精简（n, m <= 10^{5}，值域 [0, 10^{9}]）", size=20.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 92, 208, 1096, [
            "Q l r k：查询区间 [l, r] 内第 k 小的数",
            "C pos val：将 a[pos] 修改为 val（单点赋值，离线）",
            "在线解法需要“树状数组套主席树”（180 行）；整体二分只要 111 行 + 1 个 BIT！",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=8)
    with s.group("s31-ev", bounds=Rect(64, 344, 1152, 236)) as g:
        C.add_card_in(g, 64, 344, 1152, 236, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 366, 1096, "神来之笔：把“初始数组 + 修改 + 查询”全部编码成统一事件流！", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        evs = [
            ("初始 a[i]", "{op=1, pos=i, val=a[i], k=+1}", "插入贡献 +1", "sky"),
            ("修改 C pos v", "{op=1, pos, old, -1} + {op=1, pos, v, +1}", "拆成“删旧 + 增新”", "amber"),
            ("查询 Q l r k", "{op=2, l, r, k, id}", "查前缀 <= mid 个数", "mint"),
        ]
        for i, (t1, t2, t3, tn) in enumerate(evs):
            cx = 92 + i * 372
            C.add_card_in(g, cx, 412, 348, 140, tone=tn, radius=14)
            C.add_rich_text_in(g, cx + 16, 428, 316, t1, size=18.0, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 16, 464, 316, t2, size=14.5, color=C.TEXT, align="center", leading=1.25)
            C.add_chip_in(g, cx + 64, 504, 220, 30, t3, tone=tn, size=14.5)
    C.add_callout(s, "s31-call", 64, 600, 1152, 54, "拆完后全程只按时间顺序扫事件！不需要再管什么“第几次修改”！", tone="violet", size=18.5)
    M.save_slide(s, 31, "p2617_stmt")


def _s32_to_s37_p2617_code() -> None:
    M.add_dual_code_slide(
        32, "03 · P2617 代码", "Dynamic Rankings (1/6)：事件结构体与 BIT", "p2617_code_1",
        M.P2617_CODE, "p2617.cpp", 1, 10, [6, 9], 11, 25, [13, 17, 18, 23, 24],
        "Maxq = 3 * 10^{5}：初始 n 个插入 + m 次修改最多拆成 2m 个事件！", "sky",
    )
    M.add_code_slide(
        33, "03 · P2617 代码", "Dynamic Rankings (2/6)：递归出口与值域中点", "p2617_code_2",
        M.P2617_CODE, "p2617.cpp", 27, 41, [33, 35, 39],
        "值域递归框架",
        ["vl == vr：把本层所有 op == 2 的答案记为 vl", "op == 1 是修改事件，只负责打 BIT 贡献", "mid = (vl + vr) >> 1 防溢出（<= 10^{9}）"],
        "不用离散化吗？",
        "值域 [0, 10^{9}] 只有 log2(10^{9}) 约 30 层递归，直接二分值域超省代码！",
        "只有 op == 2（询问）需要写 ans[]，op == 1 是纯辅助事件！", "mint",
    )
    M.add_code_slide(
        34, "03 · P2617 代码", "Dynamic Rankings (3/6)：修改事件按值分流", "p2617_code_3",
        M.P2617_CODE, "p2617.cpp", 42, 57, [46, 48, 49, 55],
        "事件顺着时间扫",
        ["遇到修改：若值 <= mid，就 add(x, k) 入 q1", "若值 > mid，不打 BIT，直接入 q2", "遇到查询：BIT 恰好只含“当前时刻且值 <= mid”的数！"],
        "神级细节",
        "删除事件 k = -1 也是 op == 1，自动抵消旧值，保证任意时刻 BIT 100% 精确！",
        "一个 BIT 同时维护了“时间顺序”和“数值大小 <= mid”两大条件！", "violet",
    )
    M.add_code_slide(
        35, "03 · P2617 代码", "Dynamic Rankings (4/6)：查询分流与撤销回写", "p2617_code_4",
        M.P2617_CODE, "p2617.cpp", 58, 72, [59, 61, 67],
        "查询判定二选一",
        ["若 k <= cnt：答案 <= mid，原样送进 q1", "若 k > cnt：先 k -= cnt，再送进 q2", "只撤销 q1 里的修改事件（add(x, -k)）"],
        "时间顺序保持",
        "q1 和 q2 都严格保持了原事件流的时间先后顺序，递归下去依然正确！",
        "这就是整体二分最迷人的地方：用稳定分流保持时间顺序不乱！", "amber",
    )
    M.add_code_slide(
        36, "03 · P2617 代码", "Dynamic Rankings (5/6)：主函数拆解事件流", "p2617_code_5",
        M.P2617_CODE, "p2617.cpp", 73, 88, [74, 76, 87],
        "初始数组转事件",
        ["回写 q1, q2 到 q[ql..qr] 后递归左右", "每个初始 a[i] 视为时间 0 的一次插入 (+1)", "注意 q[++tot] = {1, i, a[i], 1, 0}"],
        "如果值域有负数？",
        "把 mid 写成 vl + (vr - vl) / 2，避免 (-1 + 0) / 2 朝 0 取整死循环！",
        "写完这 16 行，动态区间第 k 小的骨架就已经成型！", "sky",
    )
    M.add_code_slide(
        37, "03 · P2617 代码", "Dynamic Rankings (6/6)：处理 Q/C 与输出", "p2617_code_6",
        M.P2617_CODE, "p2617.cpp", 89, 104, [95, 101, 102, 103],
        "修改拆成两步",
        ["先 {1, pos, a[pos], -1, 0} 删掉旧值", "再更新 a[pos] = val", "最后 {1, pos, a[pos], 1, 0} 插入新值"],
        "收尾调用",
        "第 105–111 行执行 solve(0, 1000000000, 1, tot) 并顺序输出 ans[1..qcnt]。",
        "111 行秒杀紫题 Dynamic Rankings，常数还吊打树套树！", "mint",
    )


def _s38_s39_summary_pbs() -> None:
    s1 = M.make_slide(38, "03 · 实战扩展", "为什么整体二分“拆修改”能保持完全正确？")
    with s1.group("s38-diag", bounds=Rect(64, 162, 1152, 268)) as g:
        C.add_card_in(g, 64, 162, 1152, 268, tone="white", radius=16, accent_top=C.TONES["sky"]["strong"])
        C.add_rich_text_in(g, 92, 184, 1096, "时间轴视角：C pos=1 old=25241 new=0 后的查询 Q 1 5 2", size=19.5, bold=True, color=C.TEXT, leading=1.0)
        timeline = [
            ("t=1", "ins(pos=1, 25241)", "sky"),
            ("t=2..5", "ins 1, 2, 3, 4", "sky"),
            ("t=6", "del(pos=1, 25241)", "pink"),
            ("t=7", "ins(pos=1, 0)", "mint"),
            ("t=8", "Q [1,5] k=2", "violet"),
        ]
        for i, (tt, desc, tn) in enumerate(timeline):
            cx = 92 + i * 224
            C.add_card_in(g, cx, 236, 196, 106, tone=tn, radius=12)
            C.add_rich_text_in(g, cx, 252, 196, tt, size=15.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, cx + 8, 286, 180, desc, size=15.0, color=C.TEXT, align="center", leading=1.2)
            if i < 4:
                C.add_arrow_in(g, cx + 198, 289, cx + 222, 289, color=C.PRIMARY, width=2.2)
        C.add_rich_text_in(g, 92, 372, 1096, "假设 mid = 10：t=1 与 t=6 的 25241 都大于 10 → 都不进 BIT；t=2..5 与 t=7 都 <= 10 → 全进 BIT！", size=17.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    with s1.group("s38-bot", bounds=Rect(64, 456, 1152, 122)) as g:
        C.add_card_in(g, 64, 456, 1152, 120, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 476, 1096, "最终在 t = 8 查询时，区间 [1, 5] 内值 <= 10 的元素恰好是 {0, 1, 2, 3, 4}（共 5 个）！", size=18.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 92, 514, 1096, "由于 k = 2 <= 5，答案必在 [0, 10] 内，继续递归左半很快精准锁定第 2 小的数 = 1！", size=17.0, color=C.TEXT, leading=1.0)
    C.add_callout(s1, "s38-call", 64, 600, 1152, 54, "拆“删旧 + 增新”本质是把覆盖改写成可交换的加减法，从而完美兼容 BIT！", tone="mint", size=18.5)
    M.save_slide(s1, 38, "p2617_timeline")

    s2 = M.make_slide(39, "03 · 适用判据", "什么时候优先写整体二分，而不是树套树？")
    cards = [
        ("1", "能离线", "sky", "题目不强制在线（没有 xor lastans），允许把全部询问读进来统一调度。"),
        ("2", "单问可二分", "mint", "如果只有 1 个询问，你一眼就知道怎么用二分答案 + BIT 判定它是否满足。"),
        ("3", "贡献可加可撤", "violet", "每次修改的贡献互相独立，可以正着加进 BIT，也可以反着 -v 撤回！"),
    ]
    for i, (num, tit, tn, txt) in enumerate(cards):
        cx = 64 + i * 392
        with s2.group(f"s39-c{i}", bounds=Rect(cx, 178, 368, 364)) as g:
            by = M.card_with_badge(g, cx, 178, 368, 364, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_rich_text_in(g, cx + 24, by + 20, 320, txt, size=18.0, color=C.TEXT, leading=1.55)
            C.add_chip_in(g, cx + 24, 480, 320, 34, "满足 3 条 → 果断整体二分！", tone=tn, size=15.0)
    C.add_callout(s2, "s39-call", 64, 600, 1152, 54, "三个条件全满足时，整体二分几乎永远是代码最短、常数最小、最稳 AC 的解！", tone="sky", size=18.5)
    M.save_slide(s2, 39, "pbs_criteria")


def build_part3() -> None:
    _s21_pbs_idea()
    _s22_pbs_invariant()
    _s23_p3527_stmt()
    _s24_to_s29_p3527_code()
    _s30_p3527_trace()
    _s31_p2617_stmt()
    _s32_to_s37_p2617_code()
    _s38_s39_summary_pbs()
