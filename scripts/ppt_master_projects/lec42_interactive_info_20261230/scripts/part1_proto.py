"""Part 1 (Slides 1–8): Cover, Map, Protocol & Flush, Adaptive vs Offline, Info Theory & Guess Bin."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 42 讲",
        title_lines=["交互题基础与", "信息论查询下界"],
        subtitle_en="Interactive Problems & Query Lower Bound",
        intro="从刷缓冲铁律与防 ILE 排坑，到「信息论切半」下界估算，\n再用次大值二分攻克 CF 1486C2 并手写本地评测模拟器！",
        tags=[("刷缓冲防 ILE", "sky"), ("信息论下界", "violet"), ("本地评测器", "mint")],
        title_size=48.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "交互闭环预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 240, tone="white", radius=14, border_w=1.2)
    C.add_flow_node_in(pv, 790, 224, 146, 62, "你的程序", subtitle="sol.cpp", tone="sky", title_size=18.0, sub_size=16.0)
    C.add_flow_node_in(pv, 1016, 224, 146, 62, "评测器", subtitle="judge.cpp", tone="violet", title_size=18.0, sub_size=16.0)
    C.add_arrow_in(pv, 942, 244, 1010, 244, color=C.PRIMARY, width=2.4)
    C.add_arrow_in(pv, 1010, 268, 942, 268, color="#8B5CF6", width=2.4)
    C.add_chip_in(pv, 868, 304, 216, 30, "? l r + endl 立即刷出", tone="mint", size=16.0)
    C.add_card_in(pv, 790, 354, 372, 62, tone="amber", radius=12)
    C.add_rich_text_in(pv, 804, 354, 344, "下界：ceil(log_{2}(10^{6})) = 20 次", size=17.0, bold=True, color="#B45309", align="center", valign="middle", box_h=62, leading=1.0)
    C.add_card_in(pv, 764, 454, 424, 52, tone="violet", radius=12)
    C.add_rich_text_in(pv, 780, 454, 392, "忘记 endl / fflush → 直接 Idleness Limit！", size=16.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=52, leading=1.0)
    for i, (lbl, tn) in enumerate([("二分猜数", "sky"), ("CF 1486C2", "violet"), ("judge.cpp", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过管道联调与零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "交互题三大核心模块与本地联调路线")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 224)) as g:
        specs = [
            ("1", "协议与刷缓冲", "sky", "防 ILE 铁律", "掌握 endl 与 fflush(stdout)，\n区分离线固定与自适应评测机。"),
            ("2", "信息论下界", "violet", "每次切一半", "用 log_{2}(|Ω|) 反推最少询问次数，\n母题：猜数二分与 CF 1486C2。"),
            ("3", "本地评测模拟器", "mint", "管道自动联调", "手写 judge.cpp + Python 管道，\n本机秒测询问上限与边界。"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (num, tt, tn, sub, desc) in enumerate(specs):
            x = 64 + i * (cw + 18)
            by = M.card_with_badge(g, x, 148, cw, 224, num, tt, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=21.0)
            C.add_chip_in(g, x + 20, by + 4, 168, 28, sub, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, by + 46, cw - 40, desc, size=17.5, color=C.TEXT_SUB, leading=1.42)
    with s.group("s2-flow", bounds=Rect(64, 404, 1152, 148)) as g:
        C.add_card_in(g, 64, 404, 1152, 148, tone="white", radius=16)
        C.add_chip_in(g, 88, 422, 224, 28, "交互题解题标准流水线", tone="sky", size=16.0)
        steps = [
            ("读清协议", "格式/上限/特判", "slate"),
            ("算信息下界", "ceil(log_{2}|Ω|) 校准", "violet"),
            ("设计切半", "二分/分组询问", "sky"),
            ("管道联调", "judge 查越界", "mint"),
        ]
        nw, gap = 242, 34
        for i, (t1, t2, tn) in enumerate(steps):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 462, nw, 70, t1, subtitle=t2, tone=tn, title_size=18.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 497, x + nw + gap - 4, 497, color=C.PRIMARY, width=2.4)
    C.add_callout(s, "s2-call", 64, 594, 1152, 58, "特别注意：平时写 `'\\n'` 是为了快，但**交互题每次提问必须立刻 `endl` 或 `cout.flush()`**！", tone="pink", size=18.5)
    M.save_slide(s, 2, "map")


def slide_03_protocol() -> None:
    s = M.make_slide(3, "02 · 交互协议铁律", "为什么不刷缓冲区会死锁（Idleness Limit）？")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "死", "死锁发生的三步现场", tone="pink", accent_top="#E86CA0")
        C.add_bullets_in(g, 88, by + 12, 512, [
            "① 执行 `cout << \"? 1 5\\n\";` 后，字符仍**滞留缓冲区**",
            "② 你立刻执行 `cin >> res;`，原地傻等评测机回话",
            "③ 评测机根本没收到你的提问，也在**原地傻等你发问**！",
            "→ 双方互相干等直到超时，判 **ILE**（Idleness Limit）！",
        ], size=18.5, bullet_color="#E86CA0", space_after=16)
        C.add_card_in(g, 88, 458, 512, 86, tone="pink", radius=12)
        C.add_rich_text_in(g, 108, 458, 472, "本质：操作系统管道默认**行缓冲/全缓冲**，\n不主动 flush，数据根本不会离开你的进程！", size=17.0, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=86, leading=1.38)
    with s.group("s3-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "解", "三种安全刷缓冲写法", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 680, by + 12, 512, 232,
            headers=["I/O 风格", "推荐刷缓冲方式", "注意事项"],
            rows=[
                ["`cout` 流式", "`cout << ... << endl;`", "自带换行 + flush"],
                ["`cout` 批量", "`cout << ... << '\\n' << flush;`", "语义清晰"],
                ["`printf` 风格", "`fflush(stdout);`", "禁用混用流"],
            ],
            col_widths=[1.7, 3.0, 1.8],
            header_size=17.0,
            cell_size=16.5,
            aligns=["center", "center", "center"],
            row_tones=["mint", "sky", "violet"],
        )
        C.add_card_in(g, 680, 458, 512, 86, tone="amber", radius=12)
        C.add_rich_text_in(g, 700, 458, 472, "交互题**建议不要**写 `cin.tie(0)` 混搭 `scanf`！\n纯用 `cin/cout + endl` 最稳妥零事故。", size=17.5, bold=True, color="#B45309", align="center", valign="middle", box_h=86, leading=1.38)
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "口诀：**「输出完提问必 `endl`，交答案 `! ans` 后立刻 `return 0;`！」**", tone="mint", size=19.0)
    M.save_slide(s, 3, "protocol")


def slide_04_adaptive() -> None:
    s = M.make_slide(5, "02 · 评测机分类", "固定评测机 vs 自适应（Adaptive）评测机")
    with s.group("s4-cols", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_card_in(g, 64, 152, 560, 316, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 174, 260, 32, "离线固定评测机（Fixed）", tone="sky", size=16.0)
        C.add_bullets_in(g, 88, 226, 512, [
            "测试前已确定唯一隐藏数组 / 秘密数",
            "如 CF 1486C2：隐藏排列在开局就锁死",
            "**随机化询问**有时能拿到极高期望胜率",
            "常见题面提示：「the interactor is not adaptive」",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 656, 152, 560, 316, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 680, 174, 286, 32, "自适应评测机（Adaptive）", tone="pink", size=16.0)
        C.add_bullets_in(g, 680, 226, 512, [
            "评测机**一边听你提问，一边动态篡改答案**！",
            "只要保持与你**历史全部回答不矛盾**即可",
            "每次都把你推向**剩余候选集更大**的那一边",
            "随机化完全无效，必须保证**最坏情况**达标！",
        ], size=18.5, bullet_color="#E86CA0", space_after=15)
    with s.group("s4-bot", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 488, 1100, "破局思维：即使遇到**最狠心的自适应评测机**，只要每次提问都能保证最坏分支把候选空间 `|Ω|` **严格切半**，它也拿你毫无办法！", size=18.5, color=C.TEXT, valign="middle", box_h=86, leading=1.35)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "题面若标明「The interactor is adaptive」，先画**决策树**算最坏深度，别赌运气！", tone="violet", size=18.5)
    M.save_slide(s, 5, "adaptive")


def slide_05_info_bound() -> None:
    s = M.make_slide(7, "02 · 信息论下界", "信息论标尺：至少要问几次才可能猜中答案？")
    with s.group("s5-top", bounds=Rect(64, 152, 1152, 232)) as g:
        C.add_card_in(g, 64, 152, 1152, 232, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_chip_in(g, 88, 174, 246, 30, "核心定理（香农 / 鸽巢原理）", tone="violet", size=16.0)
        C.add_rich_text_in(g, 88, 224, 1104, "若答案宇宙有 `|Ω|` 种可能，每次提问最多返回 **`K` 种不同结果**，则提问 `Q` 次最多区分 `K^{Q}` 种状态：", size=18.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 200, 276, 880, 82, tone="violet", radius=12)
    C.add_formula(s, "s5-info-f", r"K^Q \ge |\Omega| \implies Q \ge \lceil \log_K |\Omega| \rceil", 220, 282, 840, 70, size=24.0, color="#6D28D9")
    with s.group("s5-tbl", bounds=Rect(64, 404, 1152, 172)) as g:
        C.add_table_in(
            g, 64, 404, 1152, 172,
            headers=["经典问题", "候选集 |Ω|", "单次返回种数 K", "理论下界 Q", "对应策略"],
            rows=[
                ["猜数 1..10^{6}", "10^{6}", "2（< 或 ≥）", "ceil(log_{2}(10^{6})) = 20", "标准二分查找"],
                ["CF 1486C2 找最大", "n ≤ 10^{5}", "2（是/否 s）", "17 + 2 = 19 ≤ 20", "先定侧再二分"],
                ["天平称假币(重/轻)", "2n（如 24）", "3（左/右/平）", "ceil(log_{3}(24)) = 3", "三等分称重"],
            ],
            col_widths=[2.4, 1.8, 2.0, 2.1, 1.7],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "mint", "amber"],
        )
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "考场神技：看到题目限制 **`Q ≤ 20` 且 `n ≤ 10^{5}`**（`2^{17}` 约 `1.3 × 10^{5}`），直接锁死「**二分**」路线！", tone="mint", size=18.5)
    M.save_slide(s, 7, "info_bound")


def slide_06_guess_stmt() -> None:
    s = M.make_slide(9, "03 · 母题一图解", "CF《Guess the Number》：1..10^{6} 最多 25 次")
    with s.group("s6-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "交互协议说明", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "隐藏整数 `x` 在区间 `[1, 10^{6}]` 内",
            "输出整数 `g` 后评测机返回 `<`（`x < g`）或 `>=`（`x ≥ g`）",
            "最多提问 **25 次**（二分只需 `20` 次！）",
            "确定答案后输出 **`! x`** 并立即退出",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=15)
        C.add_card_in(g, 88, 444, 512, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "实测隐藏数 `x = 73219`\n共询问 **20 次** 精确锁定 `73219` √！", size=18.0, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.42)
    with s.group("s6-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "坑", "向上取整防死循环！", tone="amber", accent_top="#F59E0B")
        C.add_card_in(g, 680, by + 12, 512, 118, tone="pink", radius=12, accent_left="#E86CA0")
        C.add_rich_text_in(g, 704, by + 26, 464, "错误：`mid = (l + r) >> 1;`\n当 `l = 4, r = 5` 时 `mid = 4`，若返回 `>=`，`l = mid = 4` → **永久死循环！**", size=17.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 680, by + 148, 512, 118, tone="mint", radius=12, accent_left="#10B981")
        C.add_rich_text_in(g, 704, by + 162, 464, "正确：`mid = (l + r + 1) >> 1;`\n当 `l = 4, r = 5` 时 `mid = 5`，无论 `<`（`r=4`）还是 `>=`（`l=5`），区间**严格缩小 1！**", size=17.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s6-call", 64, 598, 1152, 56, "口诀：**「`l = mid` 配 `mid = (l + r + 1) >> 1`；`r = mid` 配 `mid = (l + r) >> 1`！」**", tone="amber", size=19.0)
    M.save_slide(s, 9, "guess_stmt")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_protocol()
    slide_04_adaptive()
    slide_05_info_bound()
    slide_06_guess_stmt()
    M.add_code_slide(
        10, "03 · 母题一代码 (1/2)", "二分猜数源码：ask() 封装与刷缓冲", "guess_code1",
        M.GUESS_CODE, "guess_bin.cpp", 1, 11, [3, 5, 8],
        "封装 ask() 好习惯", ["把打印、flush、读回写进同一函数", "第 5 行：`endl` 立即刷新输出缓冲区", "把协议字符串转成清晰整数返回值"],
        "为何不写 ios::sync_with_stdio(false)？", "本题最多问 25 次，I/O 耗时不到 0.1ms，保留默认安全同步零隐患！",
        "写交互题第一件事：**永远先把 `ask(...)` 单独封装成纯函数！**", "sky",
    )
    M.add_code_slide(
        11, "03 · 母题一代码 (2/2)", "二分猜数源码：主循环与实测验收", "guess_code2",
        M.GUESS_CODE, "guess_bin.cpp", 12, 25, [17, 19, 21, 23],
        "经典左闭合二分", ["第 17 行：`+ 1` 向上取整防死循环", "返回 `-1`（`x < mid`）→ `r = mid - 1`", "第 23 行：输出 `! ` + 答案 + `endl`"],
        "实测验收结果", "管道模拟隐藏数 `73219`：\n**`AC in 20 queries -> 73219`** √\n`-Wall -Wextra -Werror` 零警告！",
        "25 行满分交互模板！接着挑战 CF 1486C2 次大值二分。", "mint",
    )
