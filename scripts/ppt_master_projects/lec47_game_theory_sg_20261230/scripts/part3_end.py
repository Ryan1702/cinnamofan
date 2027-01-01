"""Lecture 47 Part 3 (Pages 24-30): Comparison table, pitfalls, cheatsheet, summary, next."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_24_compare_tbl() -> None:
    s = M.make_slide(33, "09 · 全景对照", "六大博弈模型速查表：一眼对号入座")
    with s.group("s27-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["博弈模型", "核心操作", "先手必败 (P 态) 判据", "复杂度"],
            rows=[
                ["Bash（巴什）", "1 堆每次取 1..m 颗", "n % (m + 1) == 0", "O(1)"],
                ["Wythoff（威佐夫）", "2 堆单取或同取等量", "a == int((b - a) × φ)", "O(1)"],
                ["Nim（尼姆）", "n 堆选 1 堆取任意正数", "XOR(a[1..n]) == 0", "O(n)"],
                ["Anti-Nim（SJ）", "同 Nim，但取最后者输", "(全 1 且 n 奇) 或 (非全 1 且 XOR=0)", "O(n)"],
                ["阶梯博弈", "每次往下一阶移石子", "奇数阶 XOR(a[2k+1]) == 0", "O(n)"],
                ["一般 ICG / E&D", "多个独立子游戏合集", "XOR(SG(G_{i})) == 0", "O(n · 单个 SG)"],
            ],
            col_widths=[210, 290, 440, 160],
            header_size=17.5, cell_size=16.2,
            aligns=["center", "left", "center", "center"],
            row_tones=["sky", "violet", "mint", "pink", "slate", "amber"],
        )
    C.add_callout(s, "s27-call", 64, 594, 1152, 58, "考试遇到陌生博弈题：先看能不能拆独立子游戏 → 再套 SG 打表 → 最后核对是否 Misere 反转规则！", tone="sky", size=18.5)
    M.save_slide(s, 33, "compare_tbl")


def _slide_25_pitfalls1() -> None:
    s = M.make_slide(34, "10 · 避坑指南", "博弈论与 SG 定理高频易错点（1/2）")
    with s.group("s28-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "1", "把 C++ 异或与比较运算混写漏括号",
            [
                ("触发原因", "< 优先级高于 ^\n表达式被错误分组", "slate"),
                ("错误写法", "if (a[i] ^ xs < a[i])\n变成 a[i] ^ (xs < a[i])", "pink"),
                ("正确写法", "if ((a[i] ^ xs) < a[i])\n强制先算异或", "mint"),
                ("自检口诀", "位运算必括号\n永远别赌优先级", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "2", "Anti-Nim 直接套用普通 SG 异或",
            [
                ("触发原因", "误以为反转胜负规则\n只需把结果取反", "slate"),
                ("错误写法", "xs == 0 判先手赢\n（如 [2, 2] 会判错！）", "pink"),
                ("正确写法", "按 SJ 定理分全为 1\n与含 >=2 两种讨论", "mint"),
                ("自检口诀", "反常先看全 1\n大堆才看异或", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "3", "记忆化 SG 使用全局共享 vis 数组",
            [
                ("触发原因", "递归子调用改写同一个\nvis[] 导致父层污染", "slate"),
                ("错误写法", "bool vis[105];\n// 递归后再读 vis", "pink"),
                ("正确写法", "用函数局部 set/vis\n或在递归结束后再填", "mint"),
                ("自检口诀", "vis 必须局部\n填表放在递归后", "amber"),
            ],
        )
    C.add_callout(s, "s28-call", 64, 598, 1152, 54, "写完 `P1247`、`P2148` 后，务必亲自拿 **`[1, 1]`、`[2, 2]`、`[1, 2]`** 跑一遍！", tone="pink", size=18.0)
    M.save_slide(s, 34, "pitfalls1")


def _slide_26_pitfalls2() -> None:
    s = M.make_slide(35, "10 · 避坑指南", "博弈论与 SG 定理高频易错点（2/2）")
    with s.group("s29-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "4", "多测忘记清空全局异或和 xs",
            [
                ("触发原因", "把 xs 定义在 while(T--)\n外部导致跨组污染", "slate"),
                ("错误写法", "int xs = 0;\nwhile (T--) { xs ^= x; }", "pink"),
                ("正确写法", "while (T--) {\n    int xs = 0; ... }", "mint"),
                ("自检口诀", "多测变量入循环\n每组归零再开算", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "5", "非独立子游戏强行异或 SG 值",
            [
                ("触发原因", "一步操作同时影响\n多个子游戏的状态", "slate"),
                ("错误写法", "共用一堆石子时仍\n拆分异或 SG_{1} ^ SG_{2}", "pink"),
                ("正确写法", "只对真正互不干扰\n的子游戏用 SG 定理", "mint"),
                ("自检口诀", "先验独立性\n耦合则合并状态", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "6", "忽略输出大小写或 1-based 编号",
            [
                ("触发原因", "盲套模板未核对题意\nYes/No vs YES/NO", "slate"),
                ("错误写法", "P2148 输出 Yes\n或 P1247 堆号从 0 计", "pink"),
                ("正确写法", "读题圈出输出字符串\n与下标起止（0/1）", "mint"),
                ("自检口诀", "交题十秒钟\n核对格式与下标", "amber"),
            ],
        )
    C.add_callout(s, "s29-call", 64, 598, 1152, 54, "还有一个隐蔽坑：**`sg[x]` 必须初始化为 `-1`**，因为 `0` 是合法的必败 SG 值，绝不能拿 `0` 当未访问！", tone="amber", size=18.0)
    M.save_slide(s, 35, "pitfalls2")


def _slide_27_cheatsheet() -> None:
    s = M.make_slide(36, "11 · 速查卡片", "第 47 讲核心结论一页速查")
    items = [
        ("P 态 / N 态", "全 N 则 P；存一 P 则 N", "sky"),
        ("Bash 模规律", "n % (m + 1) == 0 → 先手必败", "sky"),
        ("Wythoff 奇异局势", "a == int((b - a) × (1 + √5) / 2)", "violet"),
        ("Nim 异或定理", "XOR(a[1..n]) == 0 → 先手必败", "mint"),
        ("SG 定义", "SG(u) = mex { SG(v) | u → v }", "violet"),
        ("Multi-SG 分裂", "分裂为 (v1, v2) → 取 SG(v1) ^ SG(v2)", "amber"),
        ("E&D 通项", "ctz(~((a - 1) | (b - 1)))", "mint"),
        ("Anti-Nim (SJ)", "(全 1 且 n 偶) || (!全 1 && xs != 0) 胜", "pink"),
    ]
    cw, ch, gx, gy = 564.0, 96.0, 24.0, 18.0
    for idx, (ttl, eq, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s30-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 22, y + 14, cw - 44, ttl, size=17.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, x + 22, y + 48, cw - 44, eq, size=18.2, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s30-call", 64, 600, 1152, 52, "考前看一眼这 8 条结论，足以覆盖 90% 的区域赛与 NOIP/省选博弈入门题！", tone="sky", size=18.0)
    M.save_slide(s, 36, "cheatsheet")


def _slide_28_summary() -> None:
    s = M.make_slide(38, "11 · 总结清单", "第 47 讲通关自检清单（6 条必会）")
    items = [
        ("1", "能判定一个游戏是否属于 ICG", "核对双人、透明、公平、无环、不能动者输五大公理。", "sky"),
        ("2", "会在 DAG 上手动逆推 P/N 态", "熟练区分 P（Previous 赢）与 N（Next 赢）含义。", "mint"),
        ("3", "能完整证明 Nim 异或定理", "掌握终局、零→非零、非零→零 3 步证明与最高位构造。", "violet"),
        ("4", "会写无 Bug 记忆化 SG 函数", "全局 `sg[]` 初值 -1、局部 `vis/set` 防递归污染。", "amber"),
        ("5", "掌握 CF 打表找规律工作流", "暴力表 → 猜公式 → 对拍 → 证两条充要性。", "pink"),
        ("6", "熟悉 Anti-Nim 与阶梯博弈变形", "记住全 1 特判与奇数阶等价普通 Nim。", "sky"),
    ]
    cw, ch, gx, gy = 564.0, 128.0, 24.0, 20.0
    for idx, (num, ttl, desc, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s31-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=19.5)
            C.add_rich_text_in(g, x + 22, by + 2, cw - 44, desc, size=16.5, color=C.TEXT_SUB, leading=1.34)
    C.add_callout(s, "s31-call", 64, 596, 1152, 56, "自测目标：独立在 25 分钟内写出 **P2197 + P1247 + P2148** 并能口头证明 `E&D` 公式！", tone="mint", size=18.5)
    M.save_slide(s, 38, "summary")


def _slide_29_homework() -> None:
    s = M.make_slide(39, "12 · 精选训练", "课后分级刷题单（博弈论实战阶梯）")
    with s.group("s32-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["层级", "题号 / 名称", "核心考查点", "过关提示"],
            rows=[
                ["★ 基础", "洛谷 P2197 · Nim 游戏", "异或定理模板", "多测 xs 清零"],
                ["★ 基础", "洛谷 P1247 · 取火柴游戏", "最高位构造必胜步", "((a[i] ^ xs) < a[i])"],
                ["★★ 进阶", "洛谷 P2252 · 取石子游戏", "Wythoff 威佐夫模板", "用 long double 防误差"],
                ["★★ 进阶", "洛谷 P2148 · E&D", "二维 SG 打表找规律", "(a-1)|(b-1) 末尾连 1"],
                ["★★★ 省选", "洛谷 P3185 · 分裂游戏", "Multi-SG 每颗石子拆开", "把每颗石子当独立游戏"],
            ],
            col_widths=[140, 340, 320, 300],
            header_size=17.5, cell_size=16.8,
            aligns=["center", "left", "left", "left"],
            row_tones=["mint", "mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s32-call", 64, 594, 1152, 58, "加练神题：洛谷 **P4279《小约翰的游戏》**（Anti-Nim 模板），写完顺手巩固 SJ 定理！", tone="sky", size=18.5)
    M.save_slide(s, 39, "homework")


def _slide_30_next() -> None:
    s = M.make_slide(40, "12 · 结语与预告", "掌握博弈的胜负，下一讲横扫数位统计")
    with s.group("s33-main", bounds=Rect(64, 168, 1152, 404)) as g:
        C.add_card_in(g, 64, 168, 550, 404, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 198, 494, "本讲核心收获回顾", size=23.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 248, 494, [
            "**把胜负看成 DAG**：P/N 态逆推直觉清晰。",
            "**把多堆变异或**：Bouton 定理 3 步严格证明。",
            "**把未知变数字**：SG 定理与 Multi-SG 分裂。",
            "**把难推导变打表**：CF 博弈四步通关法。",
        ], size=19.0, space_after=18)
        M.pill_tag(g, 339, 514, 290, 46, "Stage 4 · 第 17 / 20 讲达成", tone="mint", size=17.5)

        C.add_card_in(g, 666, 168, 550, 404, tone="sky", radius=18, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 198, 494, "下一讲预告：第 48 讲", size=23.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 694, 248, 494, "**数位 DP 与状态记忆化模板**", size=21.0, bold=True, color=C.TEXT, leading=1.2)
        C.add_bullets_in(g, 694, 304, 494, [
            "差分转化 `solve(R) - solve(L - 1)` 与防负。",
            "数位字典树自由子树复用直觉。",
            "`pos / state / limit / lead` 四参万能模板。",
            "母题：P2602 / P2657 / P4124。",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        M.pill_tag(g, 941, 514, 260, 46, "敬请期待 · Lecture 48", tone="violet", size=17.5)
    C.add_callout(s, "s33-call", 64, 594, 1152, 58, "CinnamoFan · C++ 算法竞赛课程：先懂原理再背模板，把每一道博弈题变成送分题！", tone="mint", size=18.5)
    M.save_slide(s, 40, "next_lec")


def _slide_27b_game_decision_flow() -> None:
    s = M.make_slide(37, "10 · 决策总图", "考场博弈论 4 步破题流程图")
    stages = [
        ("1", "经典模型秒杀", "sky", ["一堆限取 k 个 → Bash", "两堆同取 → Wythoff", "多堆任取 → Nim 异或", "取最后输 → SJ 定理"]),
        ("2", "可拆独立子游戏?", "mint", ["每次仅动一个子游戏", "分别计算各 `SG(G_{i})`", "异或汇总判断胜负", "如 P2148 / 树删边"]),
        ("3", "无法一眼看出?", "violet", ["立刻写暴力记忆化", "打印 `n=0..30` 小表", "找周期 / 奇偶 / 二进制", "扩大对拍至 200"]),
        ("4", "充要性校验", "amber", ["证明 0 态只能到非 0", "证明非 0 态可到 0", "核对 `Yes/No` 大小写", "提交稳稳一遍 AC"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s37g-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.0, bullet_color=C.TONES[tn]["strong"], space_after=14)
        if i < 3:
            with s.group(f"s37g-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("口诀 1", "经典模型优先套结论", "sky"),
        ("口诀 2", "多游戏独立直接 SG 异或", "mint"),
        ("口诀 3", "陌生规则打表找规律最快", "violet"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s37g-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s37g-call", 64, 594, 1152, 58, "记住：博弈论从来不是靠灵光一闪，而是靠 **模型库 + SG 拆分 + 打表验证**！", tone="sky", size=18.0)
    M.save_slide(s, 37, "game_decision_flow")


def build_part3() -> None:
    _slide_24_compare_tbl()
    _slide_25_pitfalls1()
    _slide_26_pitfalls2()
    _slide_27_cheatsheet()
    _slide_27b_game_decision_flow()
    _slide_28_summary()
    _slide_29_homework()
    _slide_30_next()
