"""Part 4 (slides 40-44): Comparison table, pitfalls & summary for Lecture 57."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s40_compare() -> None:
    s = M.make_slide(40, "04 · 横向选型", "离线分治 vs 在线数据结构：一张表看透选型")
    headers = ["算法", "支持在线？", "时间复杂度", "空间复杂度", "代码量与常数"]
    rows = [
        ["CDQ 分治", "离线", "O(n log^{2} n)", "O(n)", "~90 行，常数极小"],
        ["整体二分", "离线", "O((n+Q) log V log n)", "O(n + Q)", "~100 行，常数极小"],
        ["主席树", "在线", "O((n+Q) log V)", "O(n log V)", "~70 行，无修改"],
        ["树状数组套主席树", "在线", "O((n+Q) log n log V)", "O(n log^{2} n)", "~180 行，极易 MLE"],
    ]
    with s.group("s40-tbl", bounds=Rect(64, 158, 1152, 316)) as g:
        C.add_table_in(g, 64, 158, 1152, 304, headers, rows, [250, 140, 260, 200, 302], header_size=18.5, cell_size=17.5)
    with s.group("s40-tip", bounds=Rect(64, 492, 1152, 86)) as g:
        C.add_card_in(g, 64, 492, 1152, 84, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 512, 1096, "选型黄金口诀：无修改静态第 k 小 → 主席树；离线带修第 k 小 → 整体二分；三维偏序 / 多维 DP → CDQ 分治！", size=17.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
    C.add_callout(s, "s40-call", 64, 600, 1152, 54, "只要题面允许离线，千万别硬写 180 行的在线树套树折磨自己！", tone="mint", size=18.5)
    M.save_slide(s, 40, "compare_table")


def _s41_s42_pitfalls() -> None:
    s1 = M.make_slide(41, "04 · 避坑清单", "CDQ 分治高频陷阱 (1/2)")
    p1 = [
        ("1", "CDQ 用 memset 清零", "每层递归后清空全局 tr", "退化 O(n · k) 直接 TLE", "for x=l..mid add(c,-w)", "只撤回本轮修改"),
        ("2", "相同三元组不去重", "直接把重复点丢进 CDQ", "左半点永远看不到右半", "先排序压点，记权值 w", "ans[res + w - 1] += w"),
    ]
    with s1.group("s41-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p1):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s1, "s41-call", 64, 600, 1152, 54, "写 CDQ 必问两句：去重合并了吗？BIT 逐项撤回了吗？", tone="amber", size=18.5)
    M.save_slide(s1, 41, "pitfalls_1")

    s2 = M.make_slide(42, "04 · 避坑清单", "CDQ 与整体二分高频陷阱 (2/2)")
    p2 = [
        ("3", "CDQ-DP 遍历写反", "沿用后序左-右-合", "右半用半成品 dp 转移", "改用中序 左-合-右", "统计后序，DP 中序"),
        ("4", "整体二分忘减 cnt", "去右半没执行 k -= cnt", "把左半贡献又找了一遍", "else 分支先 k -= cnt", "去左不变，去右必减"),
    ]
    with s2.group("s42-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p2):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s2, "s42-call", 64, 600, 1152, 54, "另附防爆提示：P3527 累加陨石时必须 if (got >= need[u]) break;！", tone="pink", size=18.5)
    M.save_slide(s2, 42, "pitfalls_2")


def _s43_s44_practice_summary() -> None:
    s1 = M.make_slide(43, "04 · 进阶题单", "课后刷题路线：从模板到省选综合")
    rows = [
        ["入门必写", "洛谷 P3810《陌上花开》", "三维偏序标准模板", "练去重 + 逐项撤回"],
        ["CDQ 进阶", "洛谷 P3157《动态逆序对》", "删除转时间维三维偏序", "正反向各跑一次"],
        ["整体二分入门", "洛谷 P3527《MET-Meteors》", "环形差分 + early break", "防 64 位整数溢出"],
        ["整体二分进阶", "洛谷 P2617《Dynamic Rankings》", "带修区间第 k 小", "删旧 + 增新统一事件"],
    ]
    with s1.group("s43-tbl", bounds=Rect(64, 166, 1152, 330)) as g:
        C.add_table_in(g, 64, 166, 1152, 316, ["阶段", "题目", "核心模型", "训练重点"], rows, [180, 360, 312, 300], header_size=18.5, cell_size=17.5)
    C.add_callout(s1, "s43-call", 64, 600, 1152, 54, "建议按顺序 1 → 2 → 3 → 4 依次盲打 AC，两天彻底攻克离线分治！", tone="sky", size=18.5)
    M.save_slide(s1, 43, "practice_list")

    s2 = M.make_slide(44, "04 · 本讲总结", "第 57 讲核心收获与下一讲预告")
    cards = [
        ("1", "CDQ 分治", "sky", ["sort 消 a → 归并消 b → BIT 维护 c", "相同三元组必须去重合并权值 w", "结束前逐项 add(c, -w) 绝不 memset"]),
        ("2", "CDQ 优化 DP", "mint", ["后序（左-右-合）只适用于静态贡献统计", "DP 存在先后依赖，必须用中序（左-合-右）", "合并后保持原数组下标顺序不被打乱"]),
        ("3", "整体二分", "violet", ["切分答案值域 [vl, vr]，共享一棵 BIT", "去右半必扣除已算贡献 k -= cnt", "修改拆为删旧 (-1) 与增新 (+1) 统一流"]),
        ("4", "下一讲：第 58 讲预告", "amber", ["树分治：点分治、点分树与边分治直觉", "序列分治切中点，树上分治切“重心”！", "掌握 P3806、P4178、P6329 震波三连杀"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s2.group(f"s44-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
    C.add_callout(s2, "s44-call", 64, 600, 1152, 54, "恭喜完成第 57 讲！下一讲我们将把“分治”从序列搬到整棵树上！", tone="mint", size=18.5)
    M.save_slide(s2, 44, "summary")


def build_part4() -> None:
    _s40_compare()
    _s41_s42_pitfalls()
    _s43_s44_practice_summary()
