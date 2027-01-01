"""Part 3 (Slides 20–26): Pipe Harness, Patterns, Pitfalls, Contest Strategy & Recap."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_20_harness() -> None:
    s = M.make_slide(29, "05 · 管道联调脚本", "11 行 Python 脚本：macOS / Linux 零死锁联调")
    with s.group("s20-code", bounds=Rect(64, 148, 1152, 356)) as g:
        C.add_code_box_in(
            g, 64, 148, 1152,
            [
                "from subprocess import Popen, PIPE",
                "jp = Popen(['./judge'], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True)",
                "sp = Popen(['./sol'], stdin=PIPE, stdout=PIPE, text=True)",
                "sp.stdin.write(jp.stdout.readline())",
                "sp.stdin.flush()",
                "while True:",
                "    q = sp.stdout.readline()",
                "    if not q or q.startswith('!'):",
                "        break",
                "    jp.stdin.write(q)",
                "    jp.stdin.flush()",
                "    sp.stdin.write(jp.stdout.readline())",
                "    sp.stdin.flush()",
                "print(jp.stderr.read().strip())",
            ],
            title="run_interactive.py", hl_lines=[4, 5, 10, 11], size_px=16.5, line_h_px=21.0, head_h=30, pad_y=6,
        )
    with s.group("s20-bot", bounds=Rect(64, 512, 1152, 64)) as g:
        C.add_card_in(g, 64, 512, 1152, 64, tone="mint", radius=12)
        C.add_rich_text_in(g, 88, 512, 1104, "无需清理命名管道文件，且 **macOS / Linux 通用**（Windows 改用 `judge.exe` / `sol.exe`）！", size=18.0, bold=True, color="#047857", align="center", valign="middle", box_h=64, leading=1.0)
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "顺手提示：把 `judge.cpp` 改成读 `argc / argv` 参数，循环调用即可批量压测 100 组随机排列！", tone="sky", size=18.5)
    M.save_slide(s, 29, "harness")


def slide_21_patterns() -> None:
    s = M.make_slide(31, "06 · 常见题型", "交互题四大高频信息切割模式速查")
    with s.group("s21-tbl", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 422,
            headers=["切割模式", "典型询问", "信息量", "代表母题 / 思路"],
            rows=[
                ["单调二分", "大小比较 / 前缀和", "1 bit / 次", "猜数、CF 1486C2 固定 s"],
                ["按位分组询问", "异或 / 与 / 或之和", "1..k bit / 次", "把下标按二进制第 b 位分组"],
                ["相对差分消除", "a[1] + a[i] 或 d(u,v)", "1 个整数 / 次", "先测基准点再算差值"],
                ["两步树上定位", "dist(u, v) 距离询问", "距离 → 深度/祖先", "最远点找直径 + 根距离定父"],
            ],
            col_widths=[2.0, 2.7, 1.9, 3.4],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint", "amber"],
        )
    C.add_callout(s, "s21-call", 64, 598, 1152, 56, "举一反三：每次做交互题前先问——「**我一次提问最多能撬出多少 bit 的信息？**」", tone="violet", size=18.5)
    M.save_slide(s, 31, "patterns")


def slide_22_pitfalls1() -> None:
    s = M.make_slide(36, "07 · 结构化避坑 (1/2)", "四大高频翻车现场：忘记 flush 与流混用")
    with s.group("s22-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "输出 '\\n' 忘记 flush 导致 ILE 死锁",
            [
                ("触发原因", "习惯性快输出模板\n消息卡在缓冲区", "slate"),
                ("错误写法", "cout << \"? 1 5\\n\";\ncin >> res;", "pink"),
                ("正确写法", "cout << \"? 1 5\"\n     << endl;", "mint"),
                ("自检口诀", "交互提问必 endl\n答完立即 return 0", "amber"),
            ],
        )
    with s.group("s22-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "关同步后混用 cin/cout 与 scanf/printf",
            [
                ("触发原因", "保留了头部模板的\nsync_with_stdio(false)", "slate"),
                ("错误写法", "printf(\"? 1 2\\n\");\ncin >> res;", "pink"),
                ("正确写法", "全程只用 cin/cout\n(且配 endl 刷出)", "mint"),
                ("自检口诀", "交互不混两套流\n安全第一慢无妨", "amber"),
            ],
        )
    C.add_callout(s, "s22-call", 64, 598, 1152, 56, "顺手提醒：如果评测机返 `-1`（表示你提问超限或非法），你的程序要**立刻 `return 0;`** 防止变 TLE/RE！", tone="pink", size=18.5)
    M.save_slide(s, 36, "pitfalls1")


def slide_23_pitfalls2() -> None:
    s = M.make_slide(37, "07 · 结构化避坑 (2/2)", "四大高频翻车现场：非法区间与二分死循环")
    with s.group("s23-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "发出非法询问（如 ask(1, 1) 或越界）",
            [
                ("触发原因", "CF 1486C2 当 s == 1\n未短路直接问 (1, s)", "slate"),
                ("错误写法", "if (ask(1, s) == s)\n  // s==1 崩溃!", "pink"),
                ("正确写法", "if (s != 1 &&\n    ask(1, s) == s)", "mint"),
                ("自检口诀", "发问先判 l < r\n短路拦住边界 1/n", "amber"),
            ],
        )
    with s.group("s23-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "二分 mid 取整配错导致反复问同一区间",
            [
                ("触发原因", "l = mid 却写了\n(l + r) >> 1", "slate"),
                ("错误写法", "mid = (l + r) >> 1;\nelse l = mid;", "pink"),
                ("正确写法", "mid = (l+r+1) >> 1;\nif (ok) l = mid;", "mint"),
                ("自检口诀", "l=mid 必加一\nr=mid 不加一", "amber"),
            ],
        )
    C.add_callout(s, "s23-call", 64, 598, 1152, 56, "考场习惯：提交前盯着自己代码里的每一个 `ask(...)`，问一句：**「有没有可能 `l == r`？」**", tone="amber", size=19.0)
    M.save_slide(s, 37, "pitfalls2")


def slide_24_contest() -> None:
    s = M.make_slide(38, "08 · 赛制实战", "OI / ICPC / CF 三大舞台交互题策略")
    with s.group("s24-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOI / 省选）", "sky", [
                "IOI 赛制交互题常采用**函数调用式**（grader 直接调用，无需 flush）",
                "学会看 `stub.cpp` 与头文件接口说明",
                "高分关键在于精准压到**信息论下界**常数",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "采用标准 stdin/stdout 协议，务必记得 **`endl` / `fflush`**",
                "两人配合：一人推策略与次数证明，一人写 `judge.cpp`",
                "切记：有些题目存在多组测试，**每轮结束后别忘了重置局部状态**",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF Div.2 C/D 高频常客，注意区分是否 **Adaptive**",
                "先看清询问上限（如 `2n`、`n + 1`、`ceil(log_{2} n)`）反推解法",
                "遇 `easy/hard` 双版本，往往是固定基准点把 `2 log n` 压到 `log n`",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.0, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s24-call", 64, 596, 1152, 56, "顺手彩蛋：IOI 2025《Souvenirs》的核心正是交互式信息论切割与最坏情况分析！", tone="sky", size=18.5)
    M.save_slide(s, 38, "contest")


def slide_25_hw() -> None:
    s = M.make_slide(39, "09 · 通关清单", "学完必须掌握 · 课后分层刷题路线")
    with s.group("s25-l", bounds=Rect(64, 152, 520, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 422, "√", "通关自检清单", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 472, [
            "能解释 ILE 死锁成因并熟练使用 `endl` / `fflush`",
            "能用 `ceil(log_{K}(|Ω|))` 快速估算交互询问下界",
            "能脱稿写出 CF 1486C2 双侧固定 `s` 二分",
            "能用 `judge.cpp` + Python 管道完成本地联调",
        ], size=18.5, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 88, 446, 472, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 446, 432, "建议节奏：每道题先本地跑通 `judge.cpp`，\n再测边界 `s=1, s=n, n=2` 后一次 AC！", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s25-r", bounds=Rect(604, 152, 612, 422)) as g:
        C.add_card_in(g, 604, 152, 612, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 626, 224, 568, 326,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "CF Gym《Guess the Number》", "熟悉 endl 与二分协议"],
                ["核心", "CF 1486C1 / C2", "次大值引理 + 单侧二分"],
                ["核心", "CF 1520F1《Guess K-th Zero》", "前缀零个数二分"],
                ["进阶", "CF 1363D《Guess Passwords》", "信息论二分定位最大"],
            ],
            col_widths=[1.2, 3.3, 2.7],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s25-call", 64, 598, 1152, 56, "小挑战：试试把 `judge.cpp` 改造成自适应版本，验证 CF 1486C2 仍然能在 19 次以内必胜！", tone="violet", size=18.5)
    M.save_slide(s, 39, "hw")


def slide_26_next() -> None:
    s = M.make_slide(40, "10 · 承上启下", "第 42 讲完美收官 · 下一站：状压 DP 进阶与轮廓线")
    with s.group("s26-top", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 92, 178, 1096, "本讲三大核心金句回顾", size=22.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 92, 224, 1096, [
            "**防死锁**：交互题提问必 `endl` / `fflush(stdout)`，答完立刻 `return 0;`！",
            "**定下界**：用 `ceil(log_{K}(|Ω|))` 反推策略，每次把候选宇宙均匀切半！",
            "**本地验**：`judge.cpp` 配 Python 管道，`stderr` 报结果零污染协议！",
        ], size=19.5, bullet_color="#8B5CF6", space_after=18)
    with s.group("s26-nav", bounds=Rect(64, 456, 1152, 92)) as g:
        C.add_flow_node_in(g, 64, 456, 340, 92, "第 41 讲（已完成）", subtitle="构造 · 不变量 · 极端原理", tone="slate")
        C.add_arrow_in(g, 414, 502, 464, 502, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 456, 340, 92, "第 42 讲（当前完成）", subtitle="交互题与信息论下界", tone="mint")
        C.add_arrow_in(g, 824, 502, 874, 502, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 456, 332, 92, "第 43 讲（下一站）", subtitle="状压 DP 进阶与轮廓线", tone="violet")
    C.add_callout(s, "s26-call", 64, 596, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— 交互题从此零罚时、稳稳收分！", tone="violet", size=19.0)
    M.save_slide(s, 40, "next")


def build_part3() -> None:
    slide_20_harness()
    slide_21_patterns()
    slide_22_pitfalls1()
    slide_23_pitfalls2()
    slide_24_contest()
    slide_25_hw()
    slide_26_next()
