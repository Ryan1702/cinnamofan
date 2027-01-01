"""Part 1 (Slides 1–9): Cover, Map, O(3^n) Subset Proof, State Filtering & Luogu P1879."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 43 讲",
        title_lines=["状压 DP 进阶与", "轮廓线 DP"],
        subtitle_en="Advanced Bitmask DP & Broken-Profile DP",
        intro="从严格 O(3^{n}) 枚举子集与合法单行状态瘦身，\n再到逐格推进的「轮廓线 DP」把 O(4^{m}) 砍成 O(m × 2^{m})！",
        tags=[("O(3^{n}) 子集", "sky"), ("滚动双行压维", "violet"), ("轮廓线铺砖", "mint")],
        title_size=48.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "轮廓线直觉预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 240, tone="white", radius=14, border_w=1.2)
    # 4x5 broken profile grid preview
    gx, gy, cs = 846, 224, 46
    for r in range(3):
        for c in range(5):
            filled = (r == 0) or (r == 1 and c < 2)
            cur_cell = (r == 1 and c == 2)
            tn = "mint" if cur_cell else ("sky" if filled else "slate")
            C.add_card_in(pv, gx + c * (cs + 4), gy + r * (cs + 4), cs, cs, tone=tn, radius=6)
            lbl = "i,j" if cur_cell else ("1" if filled else "0")
            C.add_rich_text_in(pv, gx + c * (cs + 4), gy + r * (cs + 4), cs, lbl, size=16.0, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=cs, leading=1.0)
    # Highlight broken profile line in pink
    pv.path(f"M {gx},{gy + 2 * (cs + 4) - 2} L {gx + 2 * (cs + 4) - 2},{gy + 2 * (cs + 4) - 2} L {gx + 2 * (cs + 4) - 2},{gy + (cs + 4) - 2} L {gx + 5 * (cs + 4) - 4},{gy + (cs + 4) - 2}", fill="none", stroke="#E86CA0", stroke_width=3.6)
    C.add_rich_text_in(pv, 780, 386, 392, "粉色折线即轮廓线：仅需记住 m 个紧邻格！", size=16.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
    C.add_card_in(pv, 764, 454, 424, 52, tone="violet", radius=12)
    C.add_rich_text_in(pv, 780, 454, 392, "逐行 O(n × 4^{m})  →  逐格 O(n × m × 2^{m})", size=16.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=52, leading=1.0)
    for i, (lbl, tn) in enumerate([("P1879 玉米", "sky"), ("P2704 炮兵", "violet"), ("POJ 2411", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "状压 DP 进阶三步跃迁：筛选 · 滚动 · 逐格轮廓")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 224)) as g:
        specs = [
            ("1", "子集与状态瘦身", "sky", "O(3^{n}) + P1879", "二项式定理证明枚举子集；\n预处理单行合法集砍掉 90% 无效状态。"),
            ("2", "双行约束与滚动", "violet", "P2704 炮兵阵地", "隔 2 格不冲突仅剩 60 个状态；\ndp[2][65][65] 轻松压进 33 KB！"),
            ("3", "轮廓线逐格推进", "mint", "POJ 2411 铺砖", "把整行转移拆成单格 3 选 1，\n骨牌铺砖指数复杂度骤降一维！"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (num, tt, tn, sub, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            by = M.card_with_badge(g, x, 148, cw, 224, num, tt, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_chip_in(g, x + 20, by + 4, 196, 28, sub, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, by + 46, cw - 40, desc, size=17.5, color=C.TEXT_SUB, leading=1.42)
    with s.group("s2-flow", bounds=Rect(64, 404, 1152, 148)) as g:
        C.add_card_in(g, 64, 404, 1152, 148, tone="white", radius=16)
        C.add_chip_in(g, 88, 422, 216, 28, "状态压缩优化阶梯", tone="sky", size=16.0)
        steps = [
            ("暴力枚举", "O(4^{n}) 易 TLE", "pink"),
            ("枚举子集", "O(3^{n}) 稳过 15", "sky"),
            ("合法集过滤", "仅留几百个状态", "violet"),
            ("轮廓线 DP", "O(n m 2^{m}) 飞快", "mint"),
        ]
        nw, gap = 242, 34
        for i, (t1, t2, tn) in enumerate(steps):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 462, nw, 70, t1, subtitle=t2, tone=tn, title_size=18.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 497, x + nw + gap - 4, 497, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "承接第 27 讲：本讲直接解锁 **NOIP / 省选高频棋盘与集合状压**，并建立第 65 讲插头 DP 的几何直觉！", tone="sky", size=18.5)
    M.save_slide(s, 2, "map")


def slide_03_subset_proof() -> None:
    s = M.make_slide(4, "02 · 枚举子集技巧", "为什么枚举所有 mask 的所有子集严格是 O(3^{n})？")
    with s.group("s3-l", bounds=Rect(64, 152, 580, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 580, 422, "码", "黄金模板：降序枚举非空子集", tone="sky", accent_top=C.PRIMARY)
        C.add_code_box_in(
            g, 88, by + 10, 532,
            [
                "for (int m = 0; m < (1 << n); m++)",
                "{",
                "    for (int s = m; s; s = (s - 1) & m)",
                "    {",
                "        // 处理子集 s 与补集 m ^ s",
                "    }",
                "}",
            ],
            title="enum_subsets.cpp", hl_lines=[3], size_px=16.0, line_h_px=24.0,
        )
        C.add_rich_text_in(g, 88, 460, 532, "为什么 **`(s - 1) & m`** 绝不漏子集？\n`s - 1` 把最低位 `1` 翻成 `0`、低位全变 `1`；再 `& m` 只保留原集合位，正好得到**严格小于 `s` 的最大子集**！", size=17.5, color=C.TEXT, leading=1.35)
    with s.group("s3-r", bounds=Rect(664, 152, 552, 422)) as g:
        by = M.card_with_badge(g, 664, 152, 552, 422, "证", "两种一行证明 O(3^{n})", tone="mint", accent_top="#10B981")
        C.add_card_in(g, 688, by + 8, 504, 126, tone="mint", radius=12, accent_left="#10B981")
        C.add_rich_text_in(g, 710, by + 20, 460, "证法一 · 每位独立 3 选 1\n对任意第 `i` 位，只有 3 种归属：\n• 不在 `m`  • 在 `m` 不在 `s`  • 同时在两者！\n`n` 位总组合数 = **`3 × 3 × ... × 3 = 3^{n}`**！", size=17.0, color=C.TEXT, leading=1.32)
        C.add_card_in(g, 688, by + 150, 504, 134, tone="violet", radius=12, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 710, by + 158, 460, "证法二 · 二项式展开", size=17.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 710, by + 254, 460, "当 `n = 15` 时 `3^{15}` 约 `1.43 × 10^{7}`，稳过 1 秒！", size=16.5, color=C.TEXT, leading=1.0)
    C.add_formula(s, "s3-binom-f", r"\sum_{k=0}^{n} \binom{n}{k} 2^k = (1 + 2)^n = 3^n", 700, by + 180, 480, 68, size=18.0, color="#6D28D9")
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "小提醒：上述循环会跳过空集 `s == 0`；若需要空集，请在循环外单独处理一次 `s = 0`！", tone="amber", size=18.5)
    M.save_slide(s, 4, "subset_proof")


def slide_04_valid_states() -> None:
    s = M.make_slide(6, "02 · 合法状态预处理", "状态瘦身奇迹：把 4096 压到仅 377 或 60 个！")
    with s.group("s4-tbl", bounds=Rect(64, 152, 1152, 266)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 266,
            headers=["约束规则", "列数 m", "全集 2^{m}", "合法单行状态数", "压缩倍率"],
            rows=[
                ["无限制（全枚举）", "12", "4,096", "4,096", "1.0×"],
                ["左右不相邻（P1879）", "12", "4,096", "**377**（斐波那契）", "瘦身 **10.9×**"],
                ["左右间距 ≥ 2（P2704）", "10", "1,024", "**60**", "瘦身 **17.1×**"],
            ],
            col_widths=[2.6, 1.3, 1.7, 2.5, 1.9],
            header_size=18.0,
            cell_size=18.0,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["slate", "sky", "mint"],
        )
    with s.group("s4-bot", bounds=Rect(64, 442, 1152, 132)) as g:
        C.add_card_in(g, 64, 442, 1152, 132, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 442, 1100, "单行自检只需**一行位运算**：\n• 相邻不冲突：**`(s & (s << 1)) == 0`**（P1879《玉米田》）\n• 距 2 格内不冲突：**`(s & (s << 1)) == 0 && (s & (s << 2)) == 0`**（P2704《炮兵阵地》）", size=18.0, color=C.TEXT, valign="middle", box_h=132, leading=1.42)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "顺手悟透：以后只要看到棋盘状压题，第一步永远是**先把单行合法状态筛进 `st[1..cnt]`**！", tone="mint", size=18.5)
    M.save_slide(s, 6, "valid_states")


def slide_05_p1879_stmt() -> None:
    s = M.make_slide(7, "03 · 母题一 P1879", "洛谷 P1879《玉米田》：位掩码检验土地肥沃")
    with s.group("s5-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "`m × n` 农田（`1 ≤ m, n ≤ 12`），`1` 肥沃、`0` 贫瘠",
            "牛只能站在肥沃格，且**任意两头牛不能上下左右相邻**",
            "求总种牛方案数（可一头都不种），**`mod 100000000`**",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 88, 438, 512, 108, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 438, 472, "官方样例：`2 3` / `1 1 1` / `0 1 0`\n答案：**`9`**（空集 1 + 1头 4 + 2头 3 + 3头 1）√", size=17.5, color=C.TEXT, align="center", valign="middle", box_h=108, leading=1.42)
    with s.group("s5-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "转", "三个核心位运算判断", tone="mint", accent_top="#10B981")
        checks = [
            ("行内不相邻", "`(s & (s << 1)) == 0`", "sky"),
            ("只站在肥沃格", "`(st[j] & g[i]) == st[j]`", "violet"),
            ("与上一行不冲突", "`(st[j] & st[k]) == 0`", "mint"),
        ]
        for i, (t1, t2, tn) in enumerate(checks):
            cy = by + 16 + i * 82
            C.add_card_in(g, 680, cy, 512, 68, tone=tn, radius=12)
            C.add_rich_text_in(g, 700, cy, 186, t1, size=18.0, bold=True, color=C.TONES[tn]["text"], valign="middle", box_h=68, leading=1.0)
            C.add_rich_text_in(g, 886, cy, 288, t2, size=17.0, bold=True, color=C.TEXT, align="end", valign="middle", box_h=68, leading=1.0)
        C.add_rich_text_in(g, 680, 496, 512, "注意：`g[i]` 用 `1` 表示肥沃，所以 **`st[j]` 必须是 `g[i]` 的子集**！", size=17.0, bold=True, color="#BE2E6B", align="center", leading=1.0)
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "特别陷阱：本题模数是 **`10^{8}`（8 个 0）**，千万别手滑写成 `10^{9} + 7`！", tone="pink", size=19.0)
    M.save_slide(s, 7, "p1879_stmt")


def slide_09_p1879_check() -> None:
    s = M.make_slide(11, "03 · 位运算核对", "P1879 边界细查：初值 dp[0][1] = 1 的含义")
    with s.group("s9-cols", bounds=Rect(64, 152, 1152, 314)) as g:
        C.add_card_in(g, 64, 152, 560, 314, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 240, 32, "为什么是 dp[0][1] = 1？", tone="mint", size=16.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "`s` 从 `0` 开始枚举，且 `0` 必通过合法性检查",
            "因此 **`st[1] == 0`**（下标 `1` 代表全空行！）",
            "第 `0` 行只能是空行，方案数设 `dp[0][1] = 1`",
            "第 `1` 行任何合法 `st[j]` 都满足 `(st[j] & 0) == 0`",
        ], size=18.0, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 656, 152, 560, 314, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 680, 174, 240, 32, "C++ 运算符优先级大坑", tone="pink", size=16.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "在 C++ 里 **`==` 和 `!=` 优先级高于 `&`！**",
            "错写：`st[j] & g[i] != st[j]` → 解析成 `st[j] & (g[i] != st[j])`",
            "正确：务必加括号 **`(st[j] & g[i]) != st[j]`**",
            "养成习惯：**只要有位运算，一律套括号！**",
        ], size=18.0, bullet_color="#E86CA0", space_after=14)
    with s.group("s9-bot", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "复杂度账本：`m ≤ 12`、`cnt ≤ 377` → `12 × 377^{2}` 约 `1.7 × 10^{6}` 次简单位运算，**耗时 < 2 ms**！", size=18.5, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s9-call", 64, 598, 1152, 56, "顺手验收：官方样例 `2 3` / `1 1 1` / `0 1 0` 实测输出 **`9`** √！", tone="mint", size=19.0)
    M.save_slide(s, 11, "p1879_check")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_subset_proof()
    slide_04_valid_states()
    slide_05_p1879_stmt()
    M.add_code_slide(
        8, "03 · 母题一代码 (1/3)", "P1879 源码：常量 Mod 与读入土地掩码", "p1879_code1",
        M.P1879_CODE, "p1879_corn.cpp", 1, 12, [3, 5, 6],
        "极简全局数组", ["`#define Mod 100000000`（8 个 0）", "`g[i]` 用二进制位存第 `i` 行地形", "`st[4096]` 存所有合法单行状态"],
        "为何用 g[i] << 1 | x？", "顺次把 `n` 个 `0/1` 塞进整数位中，后面只需一条 `&` 就能整行批量检查！",
        "记住：读入时 `1` 代表肥沃，后续判合法就是 `(st[j] & g[i]) == st[j]`。", "sky",
    )
    M.add_code_slide(
        9, "03 · 母题一代码 (2/3)", "P1879 源码：压缩地形与预处理合法单行", "p1879_code2",
        M.P1879_CODE, "p1879_corn.cpp", 13, 27, [19, 25, 26],
        "瘦身三行代码", ["第 19 行：`g[i] = (g[i] << 1) | x`", "第 25 行：`(s & (s << 1)) == 0`", "第 26 行：合法状态存入 `st[++cnt]`"],
        "下标从 1 开始的优点", "避开 `0` 下标混淆，且 `st[1]` 天然对应空行 `0`，转移逻辑极度清爽。",
        "写完检查：`s & (s << 1)` 外层必须有括号再比 `== 0`！", "violet",
    )
    M.add_code_slide(
        10, "03 · 母题一代码 (3/3)", "P1879 源码：行间转移与实测验收", "p1879_code3",
        M.P1879_CODE, "p1879_corn.cpp", 28, 41, [28, 33, 37, 38],
        "核心转移 3 行", ["第 28 行：`dp[0][1] = 1`（全空基准）", "第 33 行：过滤贫瘠格", "第 37–38 行：不相交则累加取模"],
        "实测验收结果", "官方样例 `2 3` / `1 1 1` / `0 1 0` → **`9`** √\n`-Wall -Wextra -Werror` 零警告！",
        "47 行满分通关 P1879！下面挑战需要同时看前两行的 P2704。", "mint",
    )
    slide_09_p1879_check()
