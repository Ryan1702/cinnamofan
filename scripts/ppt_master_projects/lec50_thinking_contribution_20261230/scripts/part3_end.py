"""Lecture 50 Part 3 (Pages 25-32): Recognition table, pitfalls, Stage 4 review, Stage 5 preview."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _slide_25_meta_tbl() -> None:
    s = M.make_slide(33, "09 · 全景对照", "五大元思维识别表：遇到难题 10 秒找突破口")
    with s.group("s33-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["题面卡点 / 信号", "破局元思维", "典型降维动作", "本讲 / 关联母题"],
            rows=[
                ["求所有子数组/路径的权值和", "算两次 · 拆贡献", "反问每个元素/边出现几次", "CF 817D / 树边贡献"],
                ["“至少一次”/“存在重复”", "正难则反 · 补集", "全集 - 一次都没发生", "生日悖论 / 计数容斥"],
                ["XOR / AND / OR 批量求和", "按位拆贡献", "枚举 0..30 位算 c0 × c1", "数对/子数组 XOR 和"],
                ["离线删点删边维护连通性", "时间倒流", "从终态倒序加回，上 DSU", "P1197 星球大战"],
                ["最大中位数 / 第 k 大判定", "二分 + 值域 0/1 化", ">= x 记 +1，否则 -1", "CF 1486D / ABC 107 D"],
            ],
            col_widths=[310, 230, 330, 230],
            header_size=17.0, cell_size=16.0,
            aligns=["left", "center", "left", "left"],
            row_tones=["sky", "pink", "violet", "mint", "amber"],
        )
    C.add_callout(s, "s33-call", 64, 594, 1152, 58, "真正的高手不是背了 100 道题，而是脑子里装着这张**“看到信号 → 反射等价转化”**的表！", tone="sky", size=18.5)
    M.save_slide(s, 33, "meta_tbl")


def _slide_26_pitfalls1() -> None:
    s = M.make_slide(34, "10 · 避坑指南", "等价转化与拆贡献高频易错点（1/2）")
    with s.group("s34-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "1", "单调栈算贡献时左右边界都写严格 <",
            [
                ("触发原因", "重复元素被两个相同\n值同时认领同一区间", "slate"),
                ("错误写法", "左 < 且右 <\n([5,5,1] sumMax=36!)", "pink"),
                ("正确写法", "一侧 <= 一侧 <\n([5,5,1] sumMax=26)", "mint"),
                ("自检口诀", "等值只归一人\n测试用 [5,5,1]", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "2", "贡献乘积忘记前置 1LL 导致 32 位溢出",
            [
                ("触发原因", "三个 int 相乘先溢出\n再隐式转成 long long", "slate"),
                ("错误写法", "ret += a[i]*(i-L[i])*(R[i]-i);\n(n=1e6 必炸!)", "pink"),
                ("正确写法", "ret += 1LL*a[i]*\n(i-L[i])*(R[i]-i);", "mint"),
                ("自检口诀", "乘法先放 1LL\n大数防截断", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "3", "用全相同数组 [5,5,5] 测试对称 Bug",
            [
                ("触发原因", "max 与 min 犯同样\n重复错，相减正好抵消", "slate"),
                ("错误写法", "测 [5,5,5] 输出 0\n误以为代码完全正确", "pink"),
                ("正确写法", "拆开打印 sumMax\n或用非对称 [5,5,1]", "mint"),
                ("自检口诀", "别信对称样例\n单测最大最小", "amber"),
            ],
        )
    C.add_callout(s, "s34-call", 64, 598, 1152, 54, "尤其坑 #3：极多选手交 `CF 817D` 前只测了 `[5, 5, 5]` 没查出重复计数，上机直接挂！", tone="pink", size=18.0)
    M.save_slide(s, 34, "pitfalls1")


def _slide_27_pitfalls2() -> None:
    s = M.make_slide(35, "10 · 避坑指南", "等价转化与拆贡献高频易错点（2/2）")
    with s.group("s35-rows", bounds=Rect(64, 148, 1152, 438)) as g:
        C.add_pitfall_row_in(
            g, 64, 148, 1152, 138, "4", "P1197 编号误写 1..n 或漏输出 ans[0]",
            [
                ("触发原因", "习惯性 1-indexed\n忘记本题从 0 开始", "slate"),
                ("错误写法", "for i=1..n fa[i]=i;\n输出只打 k 行", "pink"),
                ("正确写法", "for i=0..n-1 fa[i]=i;\n输出 i=0..k 共 k+1 行", "mint"),
                ("自检口诀", "读清 0 还是 1\n核对输出行数", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 298, 1152, 138, "5", "时间倒流复活 u 时先连边再 comp++",
            [
                ("触发原因", "未把 u 当作独立新块\n或漏设 dead[u] = 0", "slate"),
                ("错误写法", "直接 merge(u, v)\n再 comp++ 导致错位", "pink"),
                ("正确写法", "先 dead[u]=0; comp++;\n再遍历邻边 merge", "mint"),
                ("自检口诀", "复活先加一\n合并再减一", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 448, 1152, 138, "6", "值域 0/1 化混淆下中位数 > 0 与上中位数 >= 0",
            [
                ("触发原因", "偶数长度下两个定义\n相差刚好 1 个 +1", "slate"),
                ("错误写法", "CF 1486D 写 >= 0\n([1,2,3,4],k=2 错得 4)", "pink"),
                ("正确写法", "下中位写 > 0\n上中位写 >= 0", "mint"),
                ("自检口诀", "下严 > 0\n上宽 >= 0", "amber"),
            ],
        )
    C.add_callout(s, "s35-call", 64, 598, 1152, 54, "写完 `CF 1486D` 顺手拿 **`[1, 2, 3, 4], k = 2`** 测一下：输出必须是 **`3`** 而非 `4`！", tone="amber", size=18.0)
    M.save_slide(s, 35, "pitfalls2")


def _slide_28_four_questions() -> None:
    s = M.make_slide(36, "11 · 考场心法", "卡题超过 10 分钟？立刻默念这“破局 4 问”！")
    qs = [
        ("1", "能换个主体计数吗？", "sky", "从“每个区间/操作”倒过来问：“**每个元素/边/比特**能贡献多少次？”"),
        ("2", "正面太乱，反面呢？", "pink", "把“至少/存在/不等于”翻成“**全不/全等**”，用全集减非法集！"),
        ("3", "能倒着演吗？", "mint", "如果是离线题且“删点/删边/逆推困难”，立刻把时间轴反转，变删为加！"),
        ("4", "能不能只关心 >= x？", "violet", "最值、中位数、第 k 大统统尝试**二分答案 + 0/1 化**，瞬间扔掉无关数值！"),
    ]
    cw, ch, gx, gy = 564.0, 196.0, 24.0, 24.0
    for idx, (num, ttl, tn, body) in enumerate(qs):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s36-q{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=21.5)
            C.add_rich_text_in(g, x + 22, by + 16, cw - 44, body, size=18.0, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s36-call", 64, 594, 1152, 58, "把这 4 问写在草稿纸最上方——NOIP / CSP / CF 2000+ 至少一半思维题都在这 4 问里！", tone="amber", size=18.5)
    M.save_slide(s, 36, "four_questions")


def _slide_29_stage4_milestone() -> None:
    s = M.make_slide(37, "11 · Stage 4 达成", "里程碑：Stage 4（第 31–50 讲）20 讲全满贯！")
    blocks = [
        ("31–35", "高级贪心与搜索", "sky", "反悔贪心 · 树形 / 换根 DP · 区间 / 环形 · 折半 / IDDFS · 01BFS"),
        ("36–40", "数据结构与数论", "mint", "树状数组 · 懒标线段树 · ST / 权值 · MST / 拓排 · 线性筛 / 欧拉"),
        ("41–45", "思维与树上进阶", "violet", "构造不变量 · 交互题 · 状压 / 轮廓线 · 树差 / DFS 序 · 笛卡尔树 / O(1)LCA"),
        ("46–50", "概率博弈与元思维", "amber", "期望 DP · 博弈 SG · 数位 DP · Lucas / 卡特兰 / 斯特林 · 贡献 / 倒流 / 01 化"),
    ]
    for i, (rng, ttl, tn, desc) in enumerate(blocks):
        y = 152.0 + i * 106.0
        with s.group(f"s37-b{i}", bounds=Rect(64, y, 1152, 90)) as g:
            C.add_card_in(g, 64, y, 1152, 90, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            M.pill_tag(g, 152, y + 45, 132, 42, f"第 {rng} 讲", tone=tn, size=16.5)
            C.add_rich_text_in(g, 240, y + 14, 940, ttl, size=20.0, bold=True, color=C.TONES[tn]["text"], leading=1.0)
            C.add_rich_text_in(g, 240, y + 48, 940, desc, size=17.0, color=C.TEXT_SUB, leading=1.0)
    C.add_callout(s, "s37-call", 64, 594, 1152, 58, "恭喜达成 **NOIP 省一 / CF 1900–2100 全套知识体系**（累计建成 **55 讲**完整课件）！", tone="mint", size=18.5)
    M.save_slide(s, 37, "stage4_milestone")


def _slide_30_summary() -> None:
    s = M.make_slide(38, "11 · 总结清单", "第 50 讲通关自检清单（6 条必会）")
    items = [
        ("1", "能画出 Fubini 双视角矩阵", "熟练把“按区间求和”翻成“按原子对象算次数”。", "sky"),
        ("2", "能无错写出单调栈管辖范围", "牢记 `<=` 与 `<` 互补配对，用 `[5,5,1]` 验证。", "mint"),
        ("3", "能用按位拆贡献解 XOR/AND/OR", "每位独立计算 `c0 × c1 × 2^{k}`，`OR` 用补集。", "violet"),
        ("4", "会写离线时间倒流 + DSU", "P1197 倒序复活先 `comp++` 后遍历 `merge`。", "amber"),
        ("5", "掌握值域 0/1 化与中位数判定", "下中位 `> 0`（CF 1486D），上中位 `>= 0`（ABC 107 D）。", "pink"),
        ("6", "养成考场破局 4 问条件反射", "拆主体 / 看反面 / 倒时间 / 二分 01 化。", "sky"),
    ]
    cw, ch, gx, gy = 564.0, 128.0, 24.0, 20.0
    for idx, (num, ttl, desc, tn) in enumerate(items):
        x = 64.0 + (idx % 2) * (cw + gx)
        y = 152.0 + (idx // 2) * (ch + gy)
        with s.group(f"s38-i{idx}", bounds=Rect(x, y, cw, ch)) as g:
            by = M.card_with_badge(g, x, y, cw, ch, num, ttl, tone=tn, accent_left=C.TONES[tn]["strong"], title_size=19.2)
            C.add_rich_text_in(g, x + 22, by + 2, cw - 44, desc, size=16.5, color=C.TEXT_SUB, leading=1.34)
    C.add_callout(s, "s38-call", 64, 596, 1152, 56, "自测目标：独立完成 **CF 817D + P1197 + CF 1486D** 三题一次性 AC，彻底毕业 Stage 4！", tone="mint", size=18.5)
    M.save_slide(s, 38, "summary")


def _slide_31_homework() -> None:
    s = M.make_slide(39, "12 · 精选训练", "课后分级刷题单（元思维巅峰强化）")
    with s.group("s39-tbl", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_card_in(g, 64, 152, 1152, 424, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_table_in(
            g, 90, 178, 1100, 372,
            headers=["层级", "题号 / 名称", "核心考查点", "过关提示"],
            rows=[
                ["★ 基础", "洛谷 P1197 · 星球大战", "时间倒流 + 并查集", "0-indexed, 输出 k+1 行"],
                ["★★ 进阶", "CF 817D · Imbalanced Array", "单调栈拆贡献", "一侧 <= 一侧 < 防重"],
                ["★★ 进阶", "CF 1486D · Max Median", "二分 + 值域 0/1 化", "preMin 延后 k 步"],
                ["★★★ 强化", "AtCoder ABC 107 D", "上中位数 0/1 + 树状数组", "允许 s[r] >= s[l-1]"],
                ["★★★ 省选", "洛谷 P4396 / CF 1806E", "树边/数对拆贡献综合", "用 Fubini 交换求和"],
            ],
            col_widths=[140, 340, 320, 300],
            header_size=17.5, cell_size=16.8,
            aligns=["center", "left", "left", "left"],
            row_tones=["mint", "sky", "violet", "amber", "pink"],
        )
    C.add_callout(s, "s39-call", 64, 594, 1152, 58, "刷完这 5 题，回头再看以前做过的难题，你会惊讶地发现它们全变简单了！", tone="sky", size=18.5)
    M.save_slide(s, 39, "homework")


def _slide_32_next() -> None:
    s = M.make_slide(40, "12 · 结语与新篇章", "Stage 4 圆满收官 · 下一站 Stage 5 省选武器库！")
    with s.group("s40-main", bounds=Rect(64, 168, 1152, 404)) as g:
        C.add_card_in(g, 64, 168, 550, 404, tone="white", radius=18, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 198, 494, "本讲核心收获回顾", size=23.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 92, 248, 494, [
            "**Fubini 算两次**：元素/数对/树边/位拆贡献。",
            "**正难则反**：补集思想一步化繁为简。",
            "**时间倒流**：离线删点变加点，DSU 秒杀。",
            "**值域 0/1 化**：二分中位数 + 前缀和判定。",
        ], size=19.0, space_after=18)
        M.pill_tag(g, 339, 514, 290, 46, "Stage 4 · 20 / 20 圆满收官!", tone="mint", size=17.5)

        C.add_card_in(g, 666, 168, 550, 404, tone="sky", radius=18, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 694, 198, 494, "全新开启 Stage 5：省选与区域赛", size=21.5, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_rich_text_in(g, 694, 248, 494, "**第 51 讲起（CF 2100–2450）**", size=20.5, bold=True, color=C.TEXT, leading=1.2)
        C.add_bullets_in(g, 694, 304, 494, [
            "第 51 讲：可撤销并查集与离线线段树分治。",
            "第 52 讲：Boruvka 算法与 Kruskal 重构树。",
            "第 53–54 讲：Tarjan SCC、割点割边与 2-SAT。",
            "第 55 讲：树链剖分与 DSU on Tree。",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        M.pill_tag(g, 941, 514, 260, 46, "敬请期待 · Stage 5", tone="violet", size=17.5)
    C.add_callout(s, "s40-call", 64, 594, 1152, 58, "CinnamoFan · C++ 算法竞赛课程：祝贺走完 Stage 4，我们 Stage 5 省选金奖武器库见！", tone="mint", size=18.5)
    M.save_slide(s, 40, "next_lec")


def build_part3() -> None:
    _slide_25_meta_tbl()
    _slide_26_pitfalls1()
    _slide_27_pitfalls2()
    _slide_28_four_questions()
    _slide_29_stage4_milestone()
    _slide_30_summary()
    _slide_31_homework()
    _slide_32_next()
