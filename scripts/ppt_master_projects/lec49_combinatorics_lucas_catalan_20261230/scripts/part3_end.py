"""Lecture 49 Part 3 (Pages 25-32): Mod roadmap, selection table, pitfalls, cheatsheet, summary, next."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_25_mod_roadmap() -> None:
    s = M.make_slide(33, "07 · 模数与进阶路线", "不同模数怎么算组合数？一张决策路线图")
    cards = [
        ("1", "大质数 Mod (1e9+7 / 998244353)", "sky", "n <= 10^{6} 时直接预处理 **`fac[]` + `inv[]`**；\n`C(n, m) = fac[n]·inv[m]·inv[n-m]`，\n单次查询 **`O(1)`**！"),
        ("2", "小质数 p (p <= 10^{5}), n 超大", "mint", "直接套用本讲 **Lucas 定理**（P3807）；\n把 `n, m` 拆成 `p` 进制逐位算，\n单次 **`O(log_{p} n)`**！"),
        ("3", "合数 / 任意模数 p", "violet", "普通费马小定理与 Lucas **全部失效**！\n需要 **exLucas**（第 71 讲：分解素因子幂 + CRT 合并）。"),
        ("4", "整行斯特林 / 大规模卷积", "amber", "想一次求出 `S(n, 0..n)` 或 `s(n, 0..n)`？\n用 **NTT 多项式卷积**（第 98 讲），仅需 **`O(n log n)`**！"),
    ]
    cw, ch, gx, gy = 564.0, 196.0, 24.0, 24.0
    for idx, (num, ttl, tn, body) in enumerate(cards):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s30-c{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_rich_text_in(g, x + 22, by + 10, cw - 44, body, size=17.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s30-call", 64, 594, 1152, 58, "先看模数是不是质数，再看 `n` 和 `p` 谁大——选错方法哪怕写得再漂亮也会直接 0 分！", tone="amber", size=18.5)
    M.save_slide(s, 33, "mod_roadmap")


def _slide_26_selection_tbl() -> None:
    s = M.make_slide(34, "07 · 模数与进阶路线", "组合计数四大工具速查选型表")
    with s.group("s31-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["题面关键词 / 特征", "首选工具", "核心公式", "典型母题"],
            rows=[
                ["大 n, m <= 10^{18}，小质数 p", "Lucas 定理", "C(n%p, m%p)·Lucas(n/p, m/p)", "P3807 Lucas 模板"],
                ["任意前缀 #A >= #B / 括号 / 栈", "卡特兰 + 折线翻折", "C(n+m, m) - C(n+m, m-1)", "P1044 / P1641"],
                ["n 异球分 k 同盒（非空）", "第二类斯特林数", "sum (-1)^{k-j} j^{n} inv[j] inv[k-j]", "P5395 / CF 932E"],
                ["n 人排 k 个圆桌 / 置换环", "第一类斯特林数", "s(n-1, k-1) + (n-1)·s(n-1, k)", "P5408 / P4609"],
                ["恰好 k 位在原位，其余全错", "错位排列 D_{n}", "C(n, k) × D_{n - k}", "P4071 排列计数"],
            ],
            col_widths=[290, 220, 370, 220],
            header_size=17.0, cell_size=16.0,
            aligns=["left", "center", "center", "left"],
            row_tones=["sky", "mint", "violet", "amber", "slate"],
        )
    C.add_callout(s, "s31-call", 64, 594, 1152, 58, "学会“把题意翻译成**放球模型**或**网格折线**”，所有包装花哨的计数题都会瞬间裸奔！", tone="mint", size=18.0)
    M.save_slide(s, 34, "selection_tbl")


def _slide_27_pitfalls1() -> None:
    s = M.make_slide(35, "08 · 避坑指南", "组合计数高频易错点（1/2）")
    with s.group("s32-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "1", "P3807 模板题误算 C(n, m) 而非 C(n + m, n)",
            [
                ("触发原因", "没认真读题就套\nLucas(n, m, p)", "slate"),
                ("错误写法", "cout << lucas(n, m, p);\n（直接样例 WA!）", "pink"),
                ("正确写法", "cout << lucas(n+m, n, p);\n（看清题意要求）", "mint"),
                ("自检口诀", "交题核公式\n别盲背参数", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "2", "组合数减法 / 容斥交替减法忘记 + Mod",
            [
                ("触发原因", "取模后左边可能小于\n右边产生负数", "slate"),
                ("错误写法", "(ans - term) % Mod\n（C++ 保留负号!）", "pink"),
                ("正确写法", "(ans - term + Mod) % Mod\n确保结果在 [0, Mod)", "mint"),
                ("自检口诀", "模意义减法\n逢减必加模", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "3", "P1641 阶乘数组只开 n 而非 n + m",
            [
                ("触发原因", "忽略 C(n + m, m) 下标\n最高可达 2 × 10^{6}", "slate"),
                ("错误写法", "#define Maxn 1000000\n（fac[n+m] 越界 RE）", "pink"),
                ("正确写法", "#define Maxn 2000000\ninit(n + m);", "mint"),
                ("自检口诀", "算清最大下标\n阶乘开两倍", "amber"),
            ],
        )
    C.add_callout(s, "s32-call", 64, 598, 1152, 54, "尤其坑 #2：在 `S(n, k)` 容斥求和里每一步都要 `+ Mod`！", tone="pink", size=18.0)
    M.save_slide(s, 35, "pitfalls1")


def _slide_28_pitfalls2() -> None:
    s = M.make_slide(36, "08 · 避坑指南", "组合计数高频易错点（2/2）")
    with s.group("s33-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "4", "Lucas 递归基顺序颠倒导致死循环或错值",
            [
                ("触发原因", "缺失会无限递归或\n出现负下标 inv[n-m]", "slate"),
                ("错误写法", "先算 C(n%p, m%p)\n再判 m == 0", "pink"),
                ("正确写法", "if (m == 0) return 1;\nif (n < m) return 0;", "mint"),
                ("自检口诀", "m=0 必返 1\nn<m 必返 0", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "5", "把卡特兰和贝尔数用前三项 1, 2, 5 误认",
            [
                ("触发原因", "打表只算到 n = 3\n恰好两者完全重合", "slate"),
                ("错误写法", "看到 1, 2, 5 就直接\n套卡特兰通项", "pink"),
                ("正确写法", "至少打表到 n = 4 或 5\n（14 vs 15, 42 vs 52）", "mint"),
                ("自检口诀", "打表至少五项\n别被前三骗了", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "6", "在非质数模数下强行套用费马小定理",
            [
                ("触发原因", "a^{p-2} 仅在 p 为质数\n且 p 不整除 a 时成立", "slate"),
                ("错误写法", "mod = 10^{9} 时直接\nqpow(x, mod - 2)", "pink"),
                ("正确写法", "核实质数性；合数改用\nexgcd / exLucas（71讲）", "mint"),
                ("自检口诀", "费马验质数\n合数找 exgcd", "amber"),
            ],
        )
    C.add_callout(s, "s33-call", 64, 598, 1152, 54, "还有一个小坑：**`D_{0} = 1, D_{1} = 0`** —— 若算“恰好 `n` 人原位”，要乘 **`D_{0} = 1`** 才能得 1！", tone="amber", size=18.0)
    M.save_slide(s, 36, "pitfalls2")


def _slide_29_cheatsheet() -> None:
    s = M.make_slide(37, "09 · 速查卡片", "第 49 讲核心公式一页速查表")
    items = [
        ("Lucas 定理", "C(n, m) == C(n%p, m%p)·C(n/p, m/p) (mod p)", "sky"),
        ("卡特兰通项", "C(2n, n) - C(2n, n-1) = C(2n, n)/(n+1)", "mint"),
        ("矩形翻折", "C(n + m, m) - C(n + m, m - 1)", "mint"),
        ("第一类斯特林", "s(n, k) = s(n-1, k-1) + (n-1)·s(n-1, k)", "violet"),
        ("第二类斯特林", "S(n, k) = S(n-1, k-1) + k·S(n-1, k)", "violet"),
        ("S(n, k) 容斥", "sum (-1)^{k-j} · j^{n} · inv[j] · inv[k-j]", "amber"),
        ("幂转下降幂", "x^{k} = sum S(k, j) · C(x, j) · j!", "sky"),
        ("错位排列", "D_{n} = (n - 1)·(D_{n-1} + D_{n-2})", "pink"),
    ]
    cw, ch, gx, gy = 564.0, 96.0, 24.0, 18.0
    for idx, (ttl, eq, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s34-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_rich_text_in(g, x + 22, y + 14, cw - 44, ttl, size=17.5, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, x + 22, y + 48, cw - 44, eq, size=17.0, bold=True, color=C.TEXT, leading=1.0)
    C.add_callout(s, "s34-call", 64, 600, 1152, 52, "保存这一页！这 8 条公式几乎覆盖了 NOIP 到省选组合计数 85% 的高频考点。", tone="sky", size=18.0)
    M.save_slide(s, 37, "cheatsheet")


def _slide_30_summary() -> None:
    s = M.make_slide(39, "09 · 总结清单", "第 49 讲通关自检清单（6 条必会）")
    items = [
        ("1", "能说明 Lucas 适用条件与证明", "掌握 (1+x)^{p} == 1+x^{p} 推导及 `m=0/n<m` 递归基。", "sky"),
        ("2", "能手画网格折线翻折双射图", "准确说出红线 `y=x+1` 与镜像终点 `(m-1, n+1)`。", "mint"),
        ("3", "能认出卡特兰 5 大等价模型", "括号、出栈、二叉树、三角剖分、网格路径。", "violet"),
        ("4", "分得清第一/二类斯特林递推", "轮换 `(n-1)` vs 子集 `k`，掌握容斥通项 `O(k log n)`。", "amber"),
        ("5", "会用幂转下降幂拆 `i^{k}·C(n, i)`", "熟练运用 `x^{k} = sum S(k, j)·C(x, j)·j!`。", "pink"),
        ("6", "掌握错排公式与十二重计数", "记住 `D_{0}=1, D_{1}=0` 及 `C(n, k)·D_{n-k}`。", "sky"),
    ]
    cw, ch, gx, gy = 564.0, 128.0, 24.0, 20.0
    for idx, (num, ttl, desc, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s35-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=19.2)
            C.add_rich_text_in(g, x + 22, by + 2, cw - 44, desc, size=16.5, color=C.TEXT_SUB, leading=1.34)
    C.add_callout(s, "s35-call", 64, 596, 1152, 56, "自测目标：独立默写 **P3807 + P1641 + 单点 S(n, k)** 三份模板并通过全部手算验证！", tone="mint", size=18.5)
    M.save_slide(s, 39, "summary")


def _slide_31_homework() -> None:
    s = M.make_slide(40, "10 · 精选训练", "课后分级刷题单（组合计数实战阶梯）")
    with s.group("s36-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["层级", "题号 / 名称", "核心考查点", "过关提示"],
            rows=[
                ["★ 基础", "洛谷 P3807 · 卢卡斯定理", "Lucas 模板", "求 C(n + m, n)"],
                ["★ 基础", "洛谷 P1044 · 栈", "卡特兰数基础", "DP 或通项直出"],
                ["★★ 进阶", "洛谷 P1641 · 生成字符串", "一般矩形折线翻折", "Maxn 开 2e6"],
                ["★★ 进阶", "洛谷 P4071 · 排列计数", "错位排列 + 组合数", "C(n, m) · D_{n-m}"],
                ["★★★ 省选", "CF 932E · Team Work", "第二类斯特林幂转下降幂", "O(k^{2}) DP 求解"],
            ],
            col_widths=[140, 340, 320, 300],
            header_size=17.5, cell_size=16.8,
            aligns=["center", "left", "left", "left"],
            row_tones=["mint", "mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s36-call", 64, 594, 1152, 58, "加练挑战：洛谷 **P4609《建筑师》**（第一类斯特林数 + 组合数经典省选题，极度过瘾！）。", tone="sky", size=18.5)
    M.save_slide(s, 40, "homework")


def _slide_32_next() -> None:
    s = M.make_slide(41, "10 · 结语与预告", "Stage 4 收官之战：下一讲打通元思维任督二脉")
    with s.group("s37-main", bounds=Rect(64, 168, 1152, 404)) as g:
        C.add_card_in(g, 64, 168, 550, 404, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 198, 494, "本讲核心收获回顾", size=23.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 248, 494, [
            "**Lucas 定理**：小质数 `p` 进制拆大组合数。",
            "**卡特兰数**：折线翻折双射与五大模型。",
            "**斯特林数**：圆环/划分递推 + 幂转下降幂。",
            "**错排与十二重**：彻底理清球盒计数地图。",
        ], size=19.0, space_after=18)
        M.pill_tag(g, 339, 514, 290, 46, "Stage 4 · 第 19 / 20 讲达成", tone="mint", size=17.5)

        C.add_card_in(g, 666, 168, 550, 404, tone="sky", radius=18, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 198, 494, "Stage 4 收官：第 50 讲", size=23.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 694, 248, 494, "**贡献法、等价转化与正难则反**", size=21.0, bold=True, color=C.TEXT, leading=1.2)
        C.add_bullets_in(g, 694, 304, 494, [
            "Fubini 算两次与拆贡献四大载体（CF 817D）。",
            "时间倒流：删边变加边（P1197《星球大战》）。",
            "值域 0/1 化判定中位数（CF 1486D）。",
            "从 NOIP 省一跃迁省队 / CF Master 的关键一讲！",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        M.pill_tag(g, 941, 514, 260, 46, "敬请期待 · Lecture 50", tone="violet", size=17.5)
    C.add_callout(s, "s37-call", 64, 594, 1152, 58, "CinnamoFan · C++ 算法竞赛课程：每一个公式都亲手画图验证，数学其实比想象中更有画面感！", tone="mint", size=18.5)
    M.save_slide(s, 41, "next_lec")


def _slide_29b_comb_decision_flow() -> None:
    s = M.make_slide(38, "09 · 决策总图", "考场组合计数 4 步决策流程图")
    stages = [
        ("1", "大组合数取模?", "sky", ["模数 `p` 较小且质数", "→ **Lucas 定理**", "模数 `p` 大且质数", "→ 预处理阶乘逆元"]),
        ("2", "左>=右/劈两半?", "mint", ["括号 / 出栈 / 二叉树", "→ **卡特兰数**", "一般矩形 `n, m`", "→ 网格翻折法"]),
        ("3", "放球/幂转组合?", "violet", ["不同球进非空同盒", "→ **第二类斯特林**", "求排列环数分布", "→ 第一类斯特林"]),
        ("4", "均不在原位?", "amber", ["全错排 `D[n]`", "恰好 `k` 个不动点", "→ `C(n,k)·D[n-k]`", "其他限制上容斥"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s38f-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_bullets_in(g, x + 16, by + 12, cw - 32, items, size=16.0, bullet_color=C.TONES[tn]["strong"], space_after=14)
        if i < 3:
            with s.group(f"s38f-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("信号 1", "看到 1, 1, 2, 5, 14 → 卡特兰", "mint"),
        ("信号 2", "看到 0, 1, 2, 9, 44 → 错位排列", "amber"),
        ("信号 3", "看到 1, 2, 5, 15, 52 → 贝尔数", "violet"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s38f-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s38f-call", 64, 594, 1152, 58, "先打表算前 5 项，再顺着这 4 步流程图对号入座，组合计数从此告别瞎猜！", tone="sky", size=18.0)
    M.save_slide(s, 38, "comb_decision_flow")


def build_part3() -> None:
    _slide_25_mod_roadmap()
    _slide_26_selection_tbl()
    _slide_27_pitfalls1()
    _slide_28_pitfalls2()
    _slide_29_cheatsheet()
    _slide_29b_comb_decision_flow()
    _slide_30_summary()
    _slide_31_homework()
    _slide_32_next()
