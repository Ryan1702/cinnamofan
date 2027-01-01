"""Part 3 (Slides 20–26): Stress Loop, Toolkit, Pitfalls, Contest Strategy & Recap."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_20_stress_loop() -> None:
    s = M.make_slide(32, "07 · 对拍闭环", "构造题自动化对拍流水线：10 秒横扫 1000 组")
    with s.group("s20-flow", bounds=Rect(64, 168, 1152, 138)) as g:
        C.add_card_in(g, 64, 168, 1152, 138, tone="white", radius=16)
        nodes = [
            ("gen.cpp", "随机生成小 n", "slate"),
            ("sol.cpp", "待测构造解", "sky"),
            ("checker.cpp", "独立验约束", "mint"),
            ("判停报告", "非 AC 立即保存", "pink"),
        ]
        nw, gap = 240, 36
        for i, (t1, t2, tn) in enumerate(nodes):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 200, nw, 74, t1, subtitle=t2, tone=tn, title_size=19.0, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 237, x + nw + gap - 4, 237, color=C.PRIMARY, width=2.5)
    with s.group("s20-code", bounds=Rect(64, 326, 1152, 248)) as g:
        C.add_code_box_in(
            g, 64, 326, 1152,
            [
                "for i in $(seq 1 1000); do",
                "    ./gen > in.txt && ./sol < in.txt > out.txt",
                "    res=$(cat in.txt out.txt | ./checker)",
                "    [ \"$res\" != \"AC\" ] && echo \"FAIL #$i: $res\" && cat in.txt out.txt && break",
                "done",
            ],
            title="check_constructive.sh", hl_lines=[3, 4], size_px=17.0, line_h_px=24.5,
        )
        C.add_rich_text_in(g, 88, 536, 1104, "遇到 `NO SOLUTION` 题时，顺手用 `brute`（全排列搜索）只校验「真的无解」而非「误判无解」！", size=18.0, bold=True, color="#6D28D9", align="center", leading=1.0)
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "考场保命：构造题**只要花 2 分钟写个 `checker` 跑 1000 组随机小数据**，基本能杜绝一切低级 WA！", tone="mint", size=18.5)
    M.save_slide(s, 32, "stress_loop")


def slide_21_toolkit() -> None:
    s = M.make_slide(33, "08 · 全景工具箱", "构造题五大高频套路速查表（CF 1400–2200）")
    with s.group("s21-tbl", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 422,
            headers=["套路分类", "识别信号", "典型构造方法", "对应直觉"],
            rows=[
                ["奇偶 / 模分组", "差值 / 和的同余约束", "偶数在前、奇数在后", "人为固定内部差值"],
                ["黑白染色", "网格覆盖 / 相邻异色", "按 `(i + j) % 2` 染色", "查黑格数与白格数"],
                ["极端双端展开", "单调差 / 最值配对", "排序后 `l, r` 交替取", "全局极值放边界降维"],
                ["树上剥叶", "树形边权 / 点权构造", "BFS/DFS 逆序从叶定值", "叶子度 1 互不干扰"],
                ["Gadgets 归纳", "长度 n 任意合法序列", "造 `n=2,3` 再拼接", "大问题化为小积木"],
            ],
            col_widths=[2.0, 2.6, 2.9, 2.5],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "pink", "violet", "mint", "amber"],
        )
    C.add_callout(s, "s21-call", 64, 598, 1152, 56, "顺手悟透：第 41 讲是**思维工具箱**，遇到没见过的 CF 构造题直接按这 5 行逐条扫一遍！", tone="sky", size=18.5)
    M.save_slide(s, 33, "toolkit")


def slide_22_pitfalls1() -> None:
    s = M.make_slide(36, "09 · 结构化避坑 (1/2)", "四大高频翻车现场：漏特判与接缝翻车")
    with s.group("s22-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "只推一般情况，漏掉 n = 1, 2, 3 边界",
            [
                ("触发原因", "直接套 n ≥ 4 公式\n忽略小规模接缝", "slate"),
                ("错误写法", "先奇后偶 1 3 2 4\n(|3-2|=1 WA!)", "pink"),
                ("正确写法", "特判 n=2,3 无解\nn≥4 用偶先奇后", "mint"),
                ("自检口诀", "先手推 n=1..5\n再写通项公式", "amber"),
            ],
        )
    with s.group("s22-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "双端指针忘记判 l <= r（奇数 n 越界重复）",
            [
                ("触发原因", "while (l <= r) 内\n连续取了 r 和 l", "slate"),
                ("错误写法", "ans[k--] = a[r--];\nans[k--] = a[l++];", "pink"),
                ("正确写法", "if (l <= r)\n  ans[k--] = a[l++];", "mint"),
                ("自检口诀", "一次取俩必判空\n防中位数写两次", "amber"),
            ],
        )
    C.add_callout(s, "s22-call", 64, 598, 1152, 56, "血泪规律：CF 构造题 pretest 常故意放过 `n = 1` 和奇数 `n`，结果终测（Systest）瞬间 Hack！", tone="pink", size=19.0)
    M.save_slide(s, 36, "pitfalls1")


def slide_23_pitfalls2() -> None:
    s = M.make_slide(37, "09 · 结构化避坑 (2/2)", "四大高频翻车现场：不变量不全与无 SPJ")
    with s.group("s23-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "误把必要条件当充要条件（漏判隐藏限制）",
            [
                ("触发原因", "奇偶对了就以为有解\n忽略连通/度数上限", "slate"),
                ("错误写法", "只判 sum % 2 == 0\n就直接开始构造", "pink"),
                ("正确写法", "必须完整给出构造法\n+ 反证无解条件", "mint"),
                ("自检口诀", "能造出才是充分\n只看指标仅必要", "amber"),
            ],
        )
    with s.group("s23-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "checker 中越界先于检查（自身 UB 崩溃）",
            [
                ("触发原因", "先访问 used[p[i]]\n再检查 1 ≤ p[i] ≤ n", "slate"),
                ("错误写法", "if (used[p[i]] ||\n    p[i] > n) WA;", "pink"),
                ("正确写法", "if (p[i]<1 || p[i]>n\n    || used[p[i]])", "mint"),
                ("自检口诀", "先验值域再查重\n短路保护防段错误", "amber"),
            ],
        )
    C.add_callout(s, "s23-call", 64, 598, 1152, 56, "记住：如果构造题卡住超过 15 分钟，马上拿笔写 `n = 2, 3, 4` 的**全部分布表**！", tone="amber", size=19.0)
    M.save_slide(s, 37, "pitfalls2")


def slide_24_contest() -> None:
    s = M.make_slide(38, "10 · 赛制实战", "OI / ICPC / CF 三大舞台构造题实战策略")
    with s.group("s24-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOIP / 省选）", "sky", [
                "NOIP 常考「构造 + 贪心证明」拿满 100 分或稳拿高分部分分",
                "对拍必须手写 `checker.cpp` 验证所有约束",
                "遇到无解判断，优先从奇偶/度数/总和范围入手",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "签到题与银牌题大量是精巧构造 + 简单数学",
                "队友一人推公式证明，一人同步写 `checker` 与测试脚本",
                "绝不盲猜未经小样例验证的结论，省下宝贵罚时",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF Div.2 A/B/C/D 半壁江山都是构造与不变量！",
                "善用**特化约束**（如让差值全为 0 或 2）把题做简单",
                "交题前手测 `n = 1, 2, 3, 4`、全相同数组与负数输入",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s24-call", 64, 596, 1152, 56, "CF 上分捷径：刷 20 道 1500–1800 分的 Constructive 标签题，手感胜过背 50 个冷门模板！", tone="sky", size=18.5)
    M.save_slide(s, 38, "contest")


def slide_25_hw() -> None:
    s = M.make_slide(39, "11 · 通关清单", "学完必须掌握 · 课后分层刷题路线")
    with s.group("s25-l", bounds=Rect(64, 152, 520, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 422, "√", "通关自检清单", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 472, [
            "能区分**不变量**（恒等）与**单调量**（严格降）",
            "能脱稿写出偶先奇后排列及 `n = 2, 3` 证明",
            "掌握极端原理排序双端展开（CF 1339B）",
            "能独立在 3 分钟内写出构造题 `checker.cpp`",
        ], size=18.5, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 88, 446, 472, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 446, 432, "建议节奏：每道题先推不变量判无解，\n再手测 `n=1..5` 配 `checker` 对拍！", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s25-r", bounds=Rect(604, 152, 612, 422)) as g:
        C.add_card_in(g, 604, 152, 612, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 626, 224, 568, 326,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "CSES《Permutations》", "偶先奇后分组构造"],
                ["核心", "CF 1339B《Sorted Adjacent Differences》", "极端原理双端展开"],
                ["核心", "CF 1471B / CF 1409C", "不变量与余数控制"],
                ["进阶", "ARC 置换 / 染色构造题", "黑白染色 + SPJ 对拍"],
            ],
            col_widths=[1.2, 3.3, 2.7],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s25-call", 64, 598, 1152, 56, "小挑战：试试构造一个 `1..n` 排列，使所有相邻元素之和都不是 4 的倍数！", tone="violet", size=18.5)
    M.save_slide(s, 39, "hw")


def slide_26_next() -> None:
    s = M.make_slide(40, "12 · 承上启下", "第 41 讲完美收官 · 下一站：交互题与信息论下界")
    with s.group("s26-top", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 92, 178, 1096, "本讲三大核心金句回顾", size=22.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 92, 224, 1096, [
            "**找不变量**：操作前等于操作后，不对直接判 `NO`！",
            "**用极端原理**：把最大/最小先钉在最外层，问题自动缩小成 `n - 2`！",
            "**配 SPJ 闭环**：多解构造绝不靠肉眼硬瞪，`checker.cpp` 横扫 1000 组随机小数据！",
        ], size=19.5, bullet_color="#8B5CF6", space_after=18)
    with s.group("s26-nav", bounds=Rect(64, 456, 1152, 92)) as g:
        C.add_flow_node_in(g, 64, 456, 340, 92, "第 40 讲（已完成）", subtitle="CRT · exCRT · 欧拉定理", tone="slate")
        C.add_arrow_in(g, 414, 502, 464, 502, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 456, 340, 92, "第 41 讲（当前完成）", subtitle="构造 · 不变量 · 极端原理", tone="mint")
        C.add_arrow_in(g, 824, 502, 874, 502, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 456, 332, 92, "第 42 讲（下一站）", subtitle="交互题与信息论下界", tone="violet")
    C.add_callout(s, "s26-call", 64, 596, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— Stage 4 第 11 讲圆满通关，继续冲刺 NOIP / CM！", tone="violet", size=19.0)
    M.save_slide(s, 40, "next")


def build_part3() -> None:
    slide_20_stress_loop()
    slide_21_toolkit()
    slide_22_pitfalls1()
    slide_23_pitfalls2()
    slide_24_contest()
    slide_25_hw()
    slide_26_next()
