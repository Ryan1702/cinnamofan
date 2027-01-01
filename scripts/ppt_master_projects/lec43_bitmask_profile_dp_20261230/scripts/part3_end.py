"""Part 3 (Slides 24–30): Comparisons, Budgets, Pitfalls, Contest Tips & Recap."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_24_compare() -> None:
    s = M.make_slide(31, "06 · 全景对比", "状压 DP 三大流派选型：逐行 vs 轮廓线 vs 插头")
    with s.group("s24-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["流派", "典型复杂度", "状态含义", "适合题型", "课程位置"],
            rows=[
                ["逐行状压", "O(n × 4^{m}) / 瘦身后", "整行摆放方案", "P1879 / P2704", "第 43 讲"],
                ["轮廓线 DP", "O(n × m × 2^{m})", "前沿 m 格覆盖否", "POJ 2411 铺砖/染色", "第 43 讲"],
                ["插头 DP", "O(n × m × 括号状态)", "轮廓线连通插头", "哈密顿回路/连通块", "第 65 讲（省选）"],
            ],
            col_widths=[1.8, 2.5, 2.2, 2.1, 1.4],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "mint", "violet"],
        )
    with s.group("s24-tip", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 488, 1100, "选型金律：**只需管「填没填」就用轮廓线 DP（二进制）**；需要管「谁和谁连成同一个环」才上插头 DP（括号表示法）！", size=18.0, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s24-call", 64, 598, 1152, 56, "顺手记牢：把 `n × m` 棋盘较小那一维放在 `m` 上，能让指数 `2^{m}` 最小化！", tone="sky", size=18.5)
    M.save_slide(s, 31, "compare")


def slide_25_budget() -> None:
    s = M.make_slide(34, "06 · 数据范围速判", "考场看 n 反推状压策略：这张表救命无数次")
    with s.group("s25-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["关键规模", "推荐算法", "典型操作量", "注意点"],
            rows=[
                ["n ≤ 12", "逐行状压 / 全排列", "10^{6} ~ 10^{7}", "预处理单行合法集"],
                ["n ≤ 16", "O(3^{n}) 枚举子集", "4.3 × 10^{7}", "卡常时加非法剪枝"],
                ["n ≤ 20", "O(n × 2^{n}) 标准状压", "2 × 10^{7}", "注意内存 2^{20} × 8B"],
                ["m ≤ 15, n ≤ 100", "轮廓线 DP（滚动）", "4.9 × 10^{7}", "小边放 m，开 ll"],
            ],
            col_widths=[2.0, 2.8, 2.2, 3.0],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s25-call", 64, 598, 1152, 56, "只要看到题面有 **`m ≤ 12`** 或 **`n ≤ 18`**，脑子里立刻亮起「**状态压缩**」红灯！", tone="amber", size=19.0)
    M.save_slide(s, 34, "budget")


def slide_26_pitfalls1() -> None:
    s = M.make_slide(35, "07 · 结构化避坑 (1/2)", "四大高频翻车现场：优先级坑与模数记错")
    with s.group("s26-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "位运算 & 不加括号，被 == / != 抢走优先级",
            [
                ("触发原因", "C++ 中 == 与 !=\n优先级高于 & | ^", "slate"),
                ("错误写法", "if (s & g[i] != s)\n  continue;", "pink"),
                ("正确写法", "if ((s & g[i]) != s)\n  continue;", "mint"),
                ("自检口诀", "见 & | ^ 必套括号\n零侥幸保平安", "amber"),
            ],
        )
    with s.group("s26-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "模数惯性写成 1e9+7（P1879 实际是 1e8）",
            [
                ("触发原因", "平时写惯了 10^{9}+7\n未核对题面常数", "slate"),
                ("错误写法", "#define Mod 1000000007\n(交上去全 WA!)", "pink"),
                ("正确写法", "#define Mod 100000000\n(仔细数清 8 个 0)", "mint"),
                ("自检口诀", "交前再读一次模数\n放 #define 顶部", "amber"),
            ],
        )
    C.add_callout(s, "s26-call", 64, 598, 1152, 56, "统计表明：新手写状压 DP 挂掉的第一名原因就是 **`s & t == 0` 忘了套括号**！", tone="pink", size=19.0)
    M.save_slide(s, 35, "pitfalls1")


def slide_27_pitfalls2() -> None:
    s = M.make_slide(37, "07 · 结构化避坑 (2/2)", "四大高频翻车现场：滚动污染与 int 溢出")
    with s.group("s27-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "滚动数组忘记每轮 memset 清空旧值",
            [
                ("触发原因", "地形 continue 跳过\n旧行残余值未覆盖", "slate"),
                ("错误写法", "cur ^= 1;\n// 直接 += 累加", "pink"),
                ("正确写法", "cur ^= 1;\nmemset(dp[cur], 0, ...);", "mint"),
                ("自检口诀", "滚动交替必清零\n多测开局再清一次", "amber"),
            ],
        )
    with s.group("s27-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "铺砖计数开 int 溢出（8×11 起即爆 32 位）",
            [
                ("触发原因", "10×11 方案数达\n3.85 × 10^{12}", "slate"),
                ("错误写法", "int dp[2][2048];\n(大输入变负数)", "pink"),
                ("正确写法", "typedef long long ll;\nll dp[2][2048];", "mint"),
                ("自检口诀", "不取模的计数 DP\n一律无脑上 ll", "amber"),
            ],
        )
    C.add_callout(s, "s27-call", 64, 598, 1152, 56, "自检小窍门：POJ 2411 测完样例后，再手测一组 **`10 11`** 检查输出是否为正整数！", tone="amber", size=19.0)
    M.save_slide(s, 37, "pitfalls2")


def slide_28_contest() -> None:
    s = M.make_slide(38, "08 · 赛制实战", "OI / ICPC / CF 三大舞台状压实战要点")
    with s.group("s28-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOIP / 省选）", "sky", [
                "NOIP 常把状压作为**高分暴力部分分**（稳拿 `n ≤ 16` 的 40–60 分）",
                "遇到网格铺砖/放置题，先算 `m ≤ 12` 直接写轮廓线",
                "提前预处理合法单行集，可轻松省下 10× 常数",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "`O(3^{n})` 枚举子集与 SOS DP（高维前缀和）是银金牌常客",
                "若同时需要计数与极值，注意 `long long` 与取模范围",
                "小技巧：预处理 `cnt[s]` 与 `g[i]` 可让转移循环干净如诗",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF 1800–2200 常见 `n ≤ 18` 状压配贪心或二分",
                "AtCoder ABC E/F 经常考轮廓线染色与相邻限制计数",
                "遇到 `n, m` 一大一小，**务必 `if (n < m) swap(n, m);`**",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.0, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s28-call", 64, 596, 1152, 56, "顺手彩蛋：`for (sub = mask; sub; sub = (sub - 1) & mask)` 是竞赛中最值得肌肉记忆的 1 行循环！", tone="sky", size=18.5)
    M.save_slide(s, 38, "contest")


def slide_29_hw() -> None:
    s = M.make_slide(39, "09 · 通关清单", "学完必须掌握 · 课后分层刷题路线")
    with s.group("s29-l", bounds=Rect(64, 152, 520, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 422, "√", "通关自检清单", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 472, [
            "能证明枚举子集循环复杂度严格等于 `O(3^{n})`",
            "能脱稿写出 P1879 与 P2704（合法状态 + 滚动）",
            "理解轮廓线掩码第 `j` / `j-1` 位分别对应哪两格",
            "能默写 POJ 2411 骨牌铺砖 3 分支转移",
        ], size=18.5, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 88, 446, 472, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 446, 432, "建议节奏：4 道题按顺序手敲一遍，\n重点训练位运算括号与滚动清空！", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s29-r", bounds=Rect(604, 152, 612, 422)) as g:
        C.add_card_in(g, 604, 152, 612, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 626, 224, 568, 326,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "洛谷 P1879《玉米田》", "单行合法集 + 位掩码"],
                ["核心", "洛谷 P2704《炮兵阵地》", "双行约束 + 滚动数组"],
                ["核心", "POJ 2411 / AcWing 291", "轮廓线逐格铺砖"],
                ["进阶", "洛谷 P1896《互不侵犯》", "斜角冲突 + 选 k 国王"],
            ],
            col_widths=[1.2, 3.3, 2.7],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s29-call", 64, 598, 1152, 56, "小挑战：POJ 2411 加障碍格（`#`）—— 若 `!(s & (1<<j))` 直接跳过，否则保持 `bit j = 1` 原样转移！", tone="violet", size=18.0)
    M.save_slide(s, 39, "hw")


def slide_30_next() -> None:
    s = M.make_slide(40, "10 · 承上启下", "第 43 讲完美收官 · 下一站：树上差分与 DFS 序")
    with s.group("s30-top", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 92, 178, 1096, "本讲三大核心金句回顾", size=22.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 92, 224, 1096, [
            "**枚举子集**：`(sub - 1) & mask` 二项式展开严格 `O(3^{n})`！",
            "**状态瘦身**：先过滤合法单行集，再滚动压维，内存动辄缩水万倍！",
            "**轮廓线 DP**：逐行 `4^{m}` 改逐格 `m × 2^{m}`，骨牌铺砖仅需 3 条互斥分支！",
        ], size=19.5, bullet_color="#8B5CF6", space_after=18)
    with s.group("s30-nav", bounds=Rect(64, 456, 1152, 92)) as g:
        C.add_flow_node_in(g, 64, 456, 340, 92, "第 42 讲（已完成）", subtitle="交互题与信息论下界", tone="slate")
        C.add_arrow_in(g, 414, 502, 464, 502, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 456, 340, 92, "第 43 讲（当前完成）", subtitle="状压进阶与轮廓线 DP", tone="mint")
        C.add_arrow_in(g, 824, 502, 874, 502, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 456, 332, 92, "第 44 讲（下一站）", subtitle="树上差分 · Tarjan LCA · DFS 序", tone="violet")
    C.add_callout(s, "s30-call", 64, 596, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— 下讲把区间差分与树状数组全搬到树上！", tone="violet", size=19.0)
    M.save_slide(s, 40, "next")


def build_part3() -> None:
    slide_24_compare()
    slide_25_budget()
    slide_26_pitfalls1()
    slide_27_pitfalls2()
    slide_28_contest()
    slide_29_hw()
    slide_30_next()
