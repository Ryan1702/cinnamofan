"""Part 3 (Slides 24–30): Memory Budget, Pitfalls, Comparison, Contest Tips & Stage 4 15/20 Recap."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_24_mem_budget() -> None:
    s = M.make_slide(32, "06 · 空间账本", "百万级 ST 表内存核算：别在最后一步 MLE！")
    with s.group("s24-tbl", bounds=Rect(64, 152, 1152, 266)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 266,
            headers=["数据规模 n", "欧拉序长 2n - 1", "需要层数 log_{2}(2n)", "st[][] 约占内存"],
            rows=[
                ["n = 10^{5}", "2 × 10^{5}", "18 层", "约 **14 MB**（超宽裕）"],
                ["n = 5 × 10^{5}", "10^{6}", "20 层（开 21）", "约 **84 MB**（注意 128 MB 题）"],
                ["n = 10^{6}", "2 × 10^{6}", "21 层（开 22）", "约 **176 MB**（改用倍增 / Tarjan）"],
            ],
            col_widths=[2.1, 2.3, 2.3, 3.3],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "amber", "pink"],
        )
    with s.group("s24-tip", bounds=Rect(64, 442, 1152, 132)) as g:
        C.add_card_in(g, 64, 442, 1152, 132, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 442, 1100, "空间急救：`128 MB` 卡内存且 `n = 5×10^{5}` 时，改用 **DFS 序 ST 表**约 **~40 MB**，或 **重链剖分 LCA** 仅 **~10 MB**！\n记住：在 P3379 中内存限制 `512 MB`，`84 MB` 跑得飞快！", size=17.5, color=C.TEXT, valign="middle", box_h=132, leading=1.42)
    C.add_callout(s, "s24-call", 64, 598, 1152, 56, "顺手核查：写完 `st[21][Maxn * 2 + 5]` 后，永远心算 **`层数 × 2n × 4 字节`**！", tone="amber", size=18.5)
    M.save_slide(s, 32, "mem_budget")


def slide_25_pitfalls1() -> None:
    s = M.make_slide(33, "07 · 结构化避坑 (1/2)", "四大高频翻车现场：笛卡尔树指针与乘爆 int")
    with s.group("s25-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "建树错挂 ls[i] = st[k]（应为 st[k + 1]）",
            [
                ("触发原因", "把最后弹出节点下标\n记错成 st[k]", "slate"),
                ("错误写法", "if (k < top)\n  ls[i] = st[k];", "pink"),
                ("正确写法", "if (k < top)\n  ls[i] = st[k + 1];", "mint"),
                ("自检口诀", "留栈顶接右儿子\n末弹出挂左儿子", "amber"),
            ],
        )
    with s.group("s25-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "面积或异或校验和忘记强转 1LL",
            [
                ("触发原因", "i × (ls[i]+1) 达 10^{14}\nint 溢出变负数", "slate"),
                ("错误写法", "xl ^= i * (ls[i] + 1);\nmax(ans, h[u] * sz);", "pink"),
                ("正确写法", "1LL * i * (ls[i] + 1)\n1LL * h[u] * sz", "mint"),
                ("自检口诀", "乘积之前先 1LL\n防止高位被截断", "amber"),
            ],
        )
    C.add_callout(s, "s25-call", 64, 598, 1152, 56, "顺手验收：测 P5854 时，如果 `n = 5` 对了但大数据 WA，99% 是漏写了 `1LL *`！", tone="pink", size=19.0)
    M.save_slide(s, 33, "pitfalls1")


def slide_26_pitfalls2() -> None:
    s = M.make_slide(34, "07 · 结构化避坑 (2/2)", "四大高频翻车现场：欧拉序开小与忘记 swap")
    with s.group("s26-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "eul / st / lg2 只开 Maxn（没开 2 × Maxn）",
            [
                ("触发原因", "混淆了 DFS 序 (n)\n与欧拉序 (2n - 1)", "slate"),
                ("错误写法", "int eul[Maxn + 5];\nint st[20][Maxn + 5];", "pink"),
                ("正确写法", "int eul[Maxn * 2 + 5];\nint st[21][Maxn*2+5];", "mint"),
                ("自检口诀", "欧拉序必开 2 倍\n层数顺手再多加 1", "amber"),
            ],
        )
    with s.group("s26-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "查询 lca(u, v) 忘记检查 pos[u] > pos[v]",
            [
                ("触发原因", "欧拉序中 u 可能\n晚于 v 被访问", "slate"),
                ("错误写法", "k = lg2[r - l + 1];\n// 负数下标崩溃!", "pink"),
                ("正确写法", "if (l > r) swap(l, r);\nk = lg2[r - l + 1];", "mint"),
                ("自检口诀", "查 ST 前必 swap\n杜绝负数段错误", "amber"),
            ],
        )
    C.add_callout(s, "s26-call", 64, 598, 1152, 56, "血泪经验：只要出现莫名 RE，先查 **`eul[]` 数组是不是忘了 `× 2`**！", tone="amber", size=19.0)
    M.save_slide(s, 34, "pitfalls2")


def slide_27_toolkit() -> None:
    s = M.make_slide(35, "08 · 工具箱总结", "第 44–45 讲树上工具箱全景选型表")
    with s.group("s27-tbl", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 422,
            headers=["问题场景", "首选工具", "时间复杂度", "讲次"],
            rows=[
                ["离线路径加 + 求单点值", "树上点/边差分 + LCA", "O((n + m) log n)", "第 44 讲"],
                ["大量已知询问求 LCA", "Tarjan 离线 LCA", "O(n + m × α(n))", "第 44 讲"],
                ["动态子树修改 + 子树求和", "DFS 序 + BIT / 线段树", "O(log n) / 次", "第 44 讲"],
                ["静态数组极大矩形 / 区间分治", "笛卡尔树（单调栈）", "O(n)", "第 45 讲"],
                ["百万级强制在线 LCA 询问", "欧拉序 + ST 表", "O(n log n) + O(1)", "第 45 讲"],
            ],
            col_widths=[3.2, 2.7, 2.4, 1.7],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint", "amber", "pink"],
        )
    C.add_callout(s, "s27-call", 64, 598, 1152, 56, "这两讲拼在一起，就是 **NOIP 稳拿满分、省选必备的树上预处理地基**！", tone="sky", size=18.5)
    M.save_slide(s, 35, "toolkit")


def slide_28_contest() -> None:
    s = M.make_slide(36, "09 · 赛制实战", "OI / ICPC / CF 三大舞台实战策略")
    with s.group("s28-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOIP / 省选）", "sky", [
                "遇到「`n ≤ 10^{6}` 且询问 `10^{6}` 次 LCA」，**欧拉序 ST 表**稳过不卡常！",
                "笛卡尔树是 IOI 2025《Obstacles》、省选计数题的常客",
                "`n = 10^{7}` 读入记得补 `fread` 快读防 I/O 超时",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "遇到直方图/矩阵极值扩展题，笛卡尔树比单调栈更好写 DP",
                "与虚树（第 60 讲）联动：`O(1)` LCA 让虚树建树丝般顺滑",
                "提交前务必心算 `st[21][2n]` 是否超内存上限",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF 常考「求所有子区间最小值/最大值贡献」→ 建树乘 `(L+1)(R+1)`",
                "AtCoder ABC 经常出笛卡尔树上的组合计数题",
                "记得处理相等元素时的约定（`>` vs `>=`），防重复计数！",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.0, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s28-call", 64, 596, 1152, 56, "顺手彩蛋：洛谷 P5854 用笛卡尔树配合 `fread` 快读，`10^{7}` 节点不到 0.8 秒 AC！", tone="sky", size=18.5)
    M.save_slide(s, 36, "contest")


def slide_29_hw() -> None:
    s = M.make_slide(39, "10 · 通关清单", "学完必须掌握 · 课后分层刷题路线")
    with s.group("s29-l", bounds=Rect(64, 152, 520, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 422, "√", "通关自检清单", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 472, [
            "能脱稿写出 10 行右链单调栈建笛卡尔树",
            "能解释为何 `ls[i] = st[k + 1]` 且 `O(n)` 均摊",
            "能用笛卡尔树 DFS 秒杀直方图最大矩形",
            "能区分 DFS 序与欧拉序，手写 `O(1)` LCA",
        ], size=18.5, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 88, 444, 472, 104, tone="mint", radius=14)
        C.add_rich_text_in(g, 110, 466, 428, "**完成标准**：两份模板均独立敲一遍，\n`g++-15 -Wall -Wextra -Werror` 零警告！", size=16.5, color=C.TONES["mint"]["text"], align="center", leading=1.4)
    with s.group("s29-r", bounds=Rect(604, 152, 612, 422)) as g:
        C.add_card_in(g, 604, 152, 612, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 626, 224, 568, 326,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "洛谷 P5854《笛卡尔树》", "单调栈建树模板"],
                ["核心", "SPOJ HISTOGRA / 洛谷 SP1805", "子树宽 × 柱高 DP"],
                ["核心", "洛谷 P3379（ST 在线版）", "欧拉序 O(1) LCA"],
                ["进阶", "洛谷 P1377《树的序》", "BST 生成顺序转化"],
            ],
            col_widths=[1.2, 3.3, 2.7],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s29-call", 64, 598, 1152, 56, "小挑战：试试把 `histogra_cart.cpp` 改成大根笛卡尔树，统计「所有子区间最大值之和」！", tone="violet", size=18.5)
    M.save_slide(s, 39, "hw")


def slide_30_next() -> None:
    s = M.make_slide(40, "11 · Stage 4 3/4 里程碑", "第 41–45 讲全部通关 · 下一站：概率与期望 DP")
    with s.group("s30-top", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 92, 178, 1096, "Stage 4 进展 15 / 20（第 31–45 讲已上线！）", size=22.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 92, 224, 1096, [
            "**41–42 思维破壁**：构造算法/不变量/极端原理/SPJ · 交互题与信息论下界",
            "**43 状压升级**：`O(3^{n})` 枚举子集 · 滚动双行 · 轮廓线 DP 铺砖",
            "**44–45 树上双绝**：点/边差分 · Tarjan 离线 LCA · DFS 序 · 笛卡尔树 · `O(1)` LCA",
        ], size=19.0, bullet_color="#10B981", space_after=18)
    with s.group("s30-nav", bounds=Rect(64, 456, 1152, 92)) as g:
        C.add_flow_node_in(g, 64, 456, 340, 92, "第 44 讲（已完成）", subtitle="树上差分 · Tarjan · DFS 序", tone="slate")
        C.add_arrow_in(g, 414, 502, 464, 502, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 456, 340, 92, "第 45 讲（当前完成）", subtitle="笛卡尔树与 O(1) LCA", tone="mint")
        C.add_arrow_in(g, 824, 502, 874, 502, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 456, 332, 92, "第 46 讲（下一站）", subtitle="概率论、期望 DP 与线性性", tone="violet")
    C.add_callout(s, "s30-call", 64, 596, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— 全站已突破 **50 讲 / 2,085 页** 里程碑！", tone="violet", size=19.0)
    M.save_slide(s, 40, "next")


def slide_28b_lca_4way_compare() -> None:
    s = M.make_slide(37, "09 · LCA 四强对比", "四大 LCA 算法全景选型表（考场秒选最稳方案）")
    with s.group("s37l-t", bounds=Rect(64, 160, 1152, 340)) as g:
        C.add_table_in(
            g, 64, 160, 1152, 340,
            headers=["算法", "预处理", "单次查询", "额外空间", "最适用场景"],
            rows=[
                ["倍增 LCA", "O(n log n)", "O(log n)", "20 × n", "顺便维护路径边权 max/sum"],
                ["重链剖分 HLD", "O(n)", "O(log n)", "5 × n", "常数极小、兼顾路径修改"],
                ["Tarjan 离线", "O(n + q α(n))", "均摊 O(α(n))", "n + q", "纯离线多组 LCA 询问"],
                ["欧拉序 + ST 表", "O(n log n)", "O(1) 极速!", "40 × n", "超大在线查询 Q >= 10^{6}"],
            ],
            col_widths=[210, 180, 170, 140, 452],
            header_size=17.5, cell_size=16.2,
            aligns=["center"] * 5,
            row_tones=["sky", "mint", "violet", "amber"],
        )
    C.add_callout(s, "s37l-call", 64, 536, 1152, 62, "选型口诀：**要路径修改找 HLD；要在线极速找欧拉序 ST；要路径边权聚合找倍增！**", tone="sky", size=18.0)
    M.save_slide(s, 37, "lca_4way_compare")


def slide_28c_cart_euler_pipeline() -> None:
    s = M.make_slide(38, "09 · 双模板总图", "第 45 讲双绝四步盲打流水线")
    stages = [
        ("1", "单调栈退栈", "sky", ["维护右链严格递增", "`k = top;`", "`while (k && a[st[k]]>a[i])`", "一路 `k--`"]),
        ("2", "挂左右儿子", "mint", ["`if (k) rs[st[k]] = i;`", "`if (k < top) ls[i] = st[k+1];`", "`st[++k] = i;`", "别忘 `top = k;`"]),
        ("3", "欧拉序 DFS", "violet", ["进入记录 `eul[++cnt] = u`", "首次记 `pos[u] = cnt`", "每走完儿子再记 `u`", "总长度 `2n - 1`"]),
        ("4", "ST 表 O(1) 查", "amber", ["预处理 `lg2[i]`", "存深度最浅的节点号", "查前 `swap(l, r)`", "`better(st[k][l], ...)`"]),
    ]
    cw, ch, gap = 264.0, 260.0, 32.0
    for i, (num, ttl, tn, items) in enumerate(stages):
        x = 64.0 + i * (cw + gap)
        with s.group(f"s38p-c{i}", bounds=Rect(x, 170, cw, ch)) as g:
            by = M.card_with_badge(g, x, 170, cw, ch, num, ttl, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=19.0)
            C.add_bullets_in(g, x + 14, by + 12, cw - 28, items, size=16.2, bullet_color=C.TONES[tn]["strong"], space_after=13)
        if i < 3:
            with s.group(f"s38p-arr{i}", bounds=Rect(x + cw, 284, gap, 32)) as ga:
                C.add_arrow_in(ga, x + cw + 4, 300, x + cw + gap - 4, 300, color=C.PRIMARY, width=2.8)
    invs = [
        ("铁律 1", "笛卡尔树根永远是 st[1]", "sky"),
        ("铁律 2", "欧拉序与 ST 表数组必须开 2n", "violet"),
        ("铁律 3", "ST 表存节点编号而非纯深度", "mint"),
    ]
    bw, bgap = 368.0, 24.0
    for i, (k, txt, tn) in enumerate(invs):
        bx = 64.0 + i * (bw + bgap)
        with s.group(f"s38p-inv{i}", bounds=Rect(bx, 456, bw, 102)) as g:
            C.add_card_in(g, bx, 456, bw, 102, tone=tn, radius=14)
            C.add_rich_text_in(g, bx + 18, 474, bw - 36, k, size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", leading=1.0)
            C.add_rich_text_in(g, bx + 18, 510, bw - 36, txt, size=16.0, color=C.TEXT, align="center", leading=1.2)
    C.add_callout(s, "s38p-call", 64, 594, 1152, 58, "学会这两套模板，区间最值树形化与在线 `O(1)` LCA 从此手到擒来！", tone="sky", size=18.0)
    M.save_slide(s, 38, "cart_euler_pipeline")


def build_part3() -> None:
    slide_24_mem_budget()
    slide_25_pitfalls1()
    slide_26_pitfalls2()
    slide_27_toolkit()
    slide_28_contest()
    slide_28b_lca_4way_compare()
    slide_28c_cart_euler_pipeline()
    slide_29_hw()
    slide_30_next()
