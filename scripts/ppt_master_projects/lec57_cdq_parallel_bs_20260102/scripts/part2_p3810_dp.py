"""Part 2 (slides 12-20): P3810 full code & CDQ-DP in-order traversal."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s12_to_s17_code() -> None:
    M.add_dual_code_slide(
        12, "02 · P3810 代码", "陌上花开 (1/6)：结构体与三关键字排序", "p3810_code_1",
        M.P3810_CODE, "p3810.cpp", 1, 10, [8, 9], 11, 18, [12, 14, 16],
        "按 a, b, c 三关键字排序后，相同三元组必然相邻，方便去重合并权值 w！", "sky",
    )
    M.add_dual_code_slide(
        13, "02 · P3810 代码", "陌上花开 (2/6)：树状数组 lowbit / add / ask", "p3810_code_2",
        M.P3810_CODE, "p3810.cpp", 19, 27, [21, 23, 24], 28, 34, [30, 31, 32],
        "注意 add() 的上界是值域 k（不是 n！），写成 i <= n 会直接漏算答案！", "mint",
    )
    M.add_code_slide(
        14, "02 · P3810 代码", "陌上花开 (3/6)：CDQ 分治递归与双指针归并", "p3810_code_3",
        M.P3810_CODE, "p3810.cpp", 35, 50, [39, 40, 41, 45, 47],
        "核心归并条件",
        ["先递归 cdq(l, mid) 和 cdq(mid+1, r)", "若 q[i].b <= q[j].b：左点贡献入 BIT", "否则：右点立刻查询 ask(q[j].c)"],
        "为什么是 <= 而不是 <？",
        "题面允许 b 相等，所以左半 b 等于右半 b 时也算合法贡献！",
        "左右子区间返回时，各自已经按 b 排好序了！", "violet",
    )
    M.add_code_slide(
        15, "02 · P3810 代码", "陌上花开 (4/6)：收尾循环与逐项撤回", "p3810_code_4",
        M.P3810_CODE, "p3810.cpp", 51, 66, [57, 62, 66],
        "别漏掉扫尾循环！",
        ["左半剩余：顺路 add 入 BIT 再放 tmp", "右半剩余：继续查 BIT 累加 res！", "用 for x = l..mid 撤回所有左半贡献"],
        "一个小优化",
        "左半剩余的 add 其实可以省掉，但写上后撤回循环统一是 l..mid，最不容易出错！",
        "撤回后立刻把 tmp[l..r] 拷回 q[l..r]，供上层归并使用！", "amber",
    )
    s = M.make_slide(16, "02 · P3810 代码", "陌上花开 (5/6)：去重合并与主函数收尾")
    C.add_code_box(
        s, "s16-c1", 64, 148, 1152, list(M.P3810_CODE[66:81]),
        title="p3810.cpp (L67-81)", hl_lines=M.safe_hl(M.P3810_CODE, 67, 81, [74, 76, 80]),
        size_px=16.0, line_h_px=20.0, head_h=30, pad_y=8, start_ln=67,
    )
    # Wait: stacked full-width needs height <= 436 -> 15 lines * 20 = 300 + 30 + 16 = 346 (too tall for 2 stacked)
    # Instead show the wide dedup+main lines cleanly:
    s = M.make_slide(16, "02 · P3810 代码", "陌上花开 (5/6)：去重合并与主函数收尾")
    C.add_code_box(
        s, "s16-c1", 64, 152, 748, list(M.P3810_CODE[80:96]),
        title="p3810.cpp (L81-96)", hl_lines=M.safe_hl(M.P3810_CODE, 81, 96, [85, 86, 91, 93]),
        size_px=16.0, line_h_px=23.2, head_h=34, pad_y=10, start_ln=81,
    )
    with s.group("s16-r", bounds=Rect(832, 152, 384, 428)) as g:
        C.add_card_in(g, 832, 152, 384, 212, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 852, 170, 344, "去重合并核心", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 852, 204, 344, [
            "cmpA 排序让相同三元组必相邻",
            "累加 cnt 直到属性变化或到 n",
            "压入 q[++m] 并记录权值 w = cnt",
        ], size=16.5, bullet_color=C.PRIMARY, space_after=10)
        C.add_card_in(g, 832, 384, 384, 196, tone="mint", radius=16)
        C.add_rich_text_in(g, 852, 404, 344, "输出提醒", size=19.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 852, 440, 344, "ans[q[i].res + q[i].w - 1] += q[i].w;\n最后输出下标 0..n-1 共 n 行。", size=16.5, color=C.TEXT, leading=1.42)
        C.add_chip_in(g, 852, 522, 344, 34, "完整 96 行 · 零压缩 AC", tone="mint", size=15.0)
    C.add_callout(s, "s16-call", 64, 602, 1152, 52, "完整 96 行零压缩 AC 代码！注意最后 ans 输出下标从 0 到 n - 1。", tone="sky", size=18.0)
    M.save_slide(s, 16, "p3810_code_5")
    # Slide 17: quick visual check of post-order cdq
    s = M.make_slide(17, "02 · 易错核对", "P3810 中三个“差一点就 WA”的关键符号")
    cards = [
        ("1", "add(x, v) 上界是 k", "pink", "树状数组下标是第三维属性 c 在 [1, k] 内\n写成 i <= n 当 k > n 时会丢失高位贡献！"),
        ("2", "q[i].b <= q[j].b 带等号", "sky", "严格偏序 (<) 才写 <\n非严格偏序 (<=) 必须写 <= 才能吃入相等点！"),
        ("3", "ans[res + w - 1] += w", "mint", "加 w 而不是 ++：因为这组其实代表 w 朵花！\n减 1 是因为题目要求 j != i，排除自己。"),
    ]
    for i, (num, tit, tn, txt) in enumerate(cards):
        cx = 64 + i * 392
        with s.group(f"s17-c{i}", bounds=Rect(cx, 174, 368, 360)) as g:
            by = M.card_with_badge(g, cx, 174, 368, 360, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.5)
            C.add_rich_text_in(g, cx + 22, by + 20, 324, txt, size=17.5, color=C.TEXT, leading=1.55)
            C.add_chip_in(g, cx + 22, 474, 324, 34, "交题前必看一眼！", tone=tn, size=15.0)
    C.add_callout(s, "s17-call", 64, 600, 1152, 54, "把这三个细节标在模板注释里，三维偏序题永远一遍 AC！", tone="mint", size=18.5)
    M.save_slide(s, 17, "p3810_checks")


def _s18_cdq_dp_order() -> None:
    s = M.make_slide(18, "02 · CDQ 优化 DP", "灵魂区别：CDQ-DP 必须用“中序遍历”！")
    with s.group("s18-bad", bounds=Rect(64, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 64, 156, 562, 420, "×", "后序遍历（普通偏序用）：DP 会出错！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        steps_b = [
            ("1. cdq(l, mid)", "算好左半 dp", "sky"),
            ("2. cdq(mid+1, r)", "此时右半还没收到左半的转移！", "pink"),
            ("3. 合并 (左 → 右)", "晚了！右半内部用的是半成品 dp！", "pink"),
        ]
        for i, (t1, t2, tn) in enumerate(steps_b):
            yy = by + 12 + i * 96
            C.add_card_in(g, 92, yy, 506, 76, tone=tn, radius=12)
            C.add_rich_text_in(g, 114, yy + 14, 462, t1, size=17.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 114, yy + 44, 462, t2, size=16.0, color=C.TEXT, leading=1.0)
    with s.group("s18-ok", bounds=Rect(654, 156, 562, 420)) as g:
        by = M.card_with_badge(g, 654, 156, 562, 420, "√", "中序遍历（CDQ-DP 专用）：依赖严谨！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        steps_g = [
            ("1. cdq(l, mid)", "先算出左半最终完整的 dp 值", "sky"),
            ("2. 立刻合并 (左 → 右)", "左半按第二维排，喂给右半 dp！", "mint"),
            ("3. cdq(mid+1, r)", "右半已收齐所有跨界转移，放心递推！", "mint"),
        ]
        for i, (t1, t2, tn) in enumerate(steps_g):
            yy = by + 12 + i * 96
            C.add_card_in(g, 682, yy, 506, 76, tone=tn, radius=12)
            C.add_rich_text_in(g, 704, yy + 14, 462, t1, size=17.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 704, yy + 44, 462, t2, size=16.0, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s18-call", 64, 600, 1152, 54, "记口诀：统计贡献用后序（左-右-合），状态转移用中序（左-合-右）！", tone="amber", size=18.5)
    M.save_slide(s, 18, "cdq_dp_order")


def _s19_cdq_dp_example() -> None:
    s = M.make_slide(19, "02 · 经典应用", "CDQ-DP 实战：二维偏序最长上升子序列 (LIS)")
    C.add_formula(s, "s19-f1", r"dp[j] = \max_{\substack{i < j \\ a_i < a_j,\; b_i < b_j}} \big(dp[i] + 1\big)", 64, 158, 1152, 102, size=25.0, color=C.TEXT)
    with s.group("s19-cards", bounds=Rect(64, 282, 1152, 298)) as g:
        C.add_card_in(g, 64, 282, 562, 296, tone="white", radius=16, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 302, 506, "三个条件与 CDQ 的完美对应", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 92, 342, 506, [
            "下标 i < j：由中序 CDQ 的左右划分天然满足",
            "属性 a_{i} < a_{j}：左半按 a 排序、右半按 a 排序（注意别打乱！）",
            "属性 b_{i} < b_{j}：用前缀最大值树状数组维护 max",
            "合并完记得把左右两半的下标还原回原顺序！",
        ], size=17.0, bullet_color=C.TONES["violet"]["strong"], space_after=11)
        C.add_card_in(g, 654, 282, 562, 296, tone="sky", radius=16)
        C.add_rich_text_in(g, 682, 302, 506, "CDQ-DP 与普通 CDQ 最大不同", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 682, 342, 506, [
            "CDQ 结束时左半和右半不能永久按 a 打乱",
            "通常只局部 copy 到 tmpL, tmpR 排序计算",
            "这样递归 cdq(mid+1, r) 时下标顺序依然正确",
            "DP 时间同样稳稳压在 O(n log^{2} n)！",
        ], size=17.0, bullet_color=C.PRIMARY, space_after=11)
    C.add_callout(s, "s19-call", 64, 600, 1152, 54, "遇到 DP 转移带 >= 2 个大小限制，立刻想到：中序 CDQ + BIT 维护 max！", tone="sky", size=18.5)
    M.save_slide(s, 19, "cdq_dp_lis")


def _s20_part2_bridge() -> None:
    s = M.make_slide(20, "02 · 思维切换", "从 CDQ 分治迈向“整体二分”：切的对象变了！")
    with s.group("s20-main", bounds=Rect(64, 174, 1152, 384)) as g:
        C.add_card_in(g, 64, 174, 530, 380, tone="sky", radius=18, border_w=1.8)
        C.add_rich_text_in(g, 92, 200, 474, "CDQ 分治", size=24.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 240, 474, "切分对象：序列下标 / 时间轴 [l, r]", size=18.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_bullets_in(g, 100, 296, 458, [
            "解决“左半对右半产生什么贡献”",
            "经典题：三维偏序、动态逆序对、CDQ-DP",
            "数据结构辅助：BIT / 扫描线 / 单调队列",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=16)
        C.add_arrow_in(g, 604, 364, 676, 364, color=C.TONES["mint"]["strong"], width=3.2)
        C.add_card_in(g, 686, 174, 530, 380, tone="mint", radius=18, border_w=1.8)
        C.add_rich_text_in(g, 714, 200, 474, "整体二分（Parallel BS）", size=24.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 714, 240, 474, "切分对象：答案的值域 [vl, vr]", size=18.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        C.add_bullets_in(g, 722, 296, 458, [
            "解决“所有询问一起二分答案”",
            "经典题：P3527 陨石雨、P2617 动态第 k 小",
            "数据结构辅助：只需一个最朴素的 BIT！",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=16)
    C.add_callout(s, "s20-call", 64, 600, 1152, 54, "核心特征：单个询问能二分答案 + 判定具有可加性/可撤销性 → 整体二分通杀！", tone="mint", size=18.5)
    M.save_slide(s, 20, "bridge_to_pbs")


def build_part2() -> None:
    _s12_to_s17_code()
    _s18_cdq_dp_order()
    _s19_cdq_dp_example()
    _s20_part2_bridge()
