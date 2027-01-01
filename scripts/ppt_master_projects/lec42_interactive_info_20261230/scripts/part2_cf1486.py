"""Part 2 (Slides 9–19): CF 1486C2 Guessing the Greatest & Local Interactive Judge."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_09_cf1486_stmt() -> None:
    s = M.make_slide(14, "04 · 母题二 CF 1486C2", "次大值定位最大值：最多仅允许 20 次询问！")
    with s.group("s9-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与协议", tone="violet", accent_top="#8B5CF6")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "隐藏排列 `a[1..n]`（`n ≤ 10^{5}`，元素两两不同）",
            "询问 `? l r`（`l < r`）：返回区间内**第二大值下标**",
            "目标：找到**全局最大值**下标 `p`",
            "硬性上限：**最多 20 次询问**（`hard version`！）",
        ], size=18.5, bullet_color="#8B5CF6", space_after=15)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "示例：`a = [3, 1, 7, 4, 9, 2, 8, 5]`\n`ask(1, 8) → 7`（次大值 `8`），目标 **`p = 5`**（`9`）", size=17.5, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.42)
    with s.group("s9-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "魂", "一个惊艳的充要引理", tone="mint", accent_top="#10B981")
        C.add_card_in(g, 680, by + 12, 512, 148, tone="sky", radius=12, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 704, by + 28, 464, "先问一次全局 `s = ask(1, n)`（全局次大值位置）！\n如果再问 **`ask(1, s)`**：\n• **返回 `s`** → 全局最大值必在 **`[1, s - 1]`**！\n• **否则** → 全局最大值必在 **`[s + 1, n]`**！", size=17.5, color=C.TEXT, leading=1.42)
        C.add_card_in(g, 680, by + 180, 512, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, by + 180, 472, "一旦锁定了方向，只要某子区间**同时包含 `s` 与 `p`**，\n该子区间的次大值**永远等于 `s`！**", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.38)
    C.add_callout(s, "s9-call", 64, 598, 1152, 56, "特别边界：当 `s == 1` 时不能问 `ask(1, 1)`（不合法 `l == r`！），直接短路判最大值在右侧 `[2, n]`！", tone="pink", size=18.5)
    M.save_slide(s, 14, "cf1486_stmt")


def slide_10_cf1486_cases() -> None:
    s = M.make_slide(15, "04 · 双侧二分", "CF 1486C2 决策图：离 s 越近越好还是越远越好？")
    with s.group("s10-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "左", "最大值在左侧 [1, s - 1]", tone="sky", accent_top=C.PRIMARY)
        C.add_array_strip_in(g, 88, by + 26, ["1", "...", "p", "...", "mid", "...", "s"], tones=["slate", "slate", "mint", "mint", "sky", "pink", "violet"], cell_w=64, cell_h=46, gap=10, center_in=(88, 512), val_size=16.5)
        C.add_bullets_in(g, 88, by + 108, 512, [
            "询问区间 `[mid, s]` 是否还满足 **`ask(mid, s) == s`**",
            "满足 → 说明最大值 `p ≥ mid` → **`l = mid`**（向右逼近！）",
            "不满足 → `p` 在 `mid` 左边 → **`r = mid - 1`**",
            "配向上取整 **`mid = (l + r + 1) >> 1`**！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
    with s.group("s10-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "右", "最大值在右侧 [s + 1, n]", tone="violet", accent_top="#8B5CF6")
        C.add_array_strip_in(g, 680, by + 26, ["s", "...", "mid", "...", "p", "...", "n"], tones=["violet", "pink", "sky", "mint", "mint", "slate", "slate"], cell_w=64, cell_h=46, gap=10, center_in=(680, 512), val_size=16.5)
        C.add_bullets_in(g, 680, by + 108, 512, [
            "询问区间 `[s, mid]` 是否满足 **`ask(s, mid) == s`**",
            "满足 → 说明最大值 `p ≤ mid` → **`r = mid`**（向左逼近！）",
            "不满足 → `p` 在 `mid` 右边 → **`l = mid + 1`**",
            "配向下取整 **`mid = (l + r) >> 1`**！",
        ], size=18.0, bullet_color="#8B5CF6", space_after=14)
    C.add_callout(s, "s10-call", 64, 598, 1152, 56, "这就是 `easy`（40 次）与 `hard`（20 次）的本质区别：把每次 `ask(l, r)` 改成**固定一端为 `s`**，查询数直接减半！", tone="mint", size=18.0)
    M.save_slide(s, 15, "cf1486_cases")


def slide_14_budget() -> None:
    s = M.make_slide(22, "04 · 预算核算", "为什么 CF 1486C2 最坏绝不超过 20 次询问？")
    with s.group("s14-tbl", bounds=Rect(64, 152, 1152, 276)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 276,
            headers=["阶段", "询问内容", "最大次数（n = 10^{5}）", "备注"],
            rows=[
                ["第 1 步", "`s = ask(1, n)`", "1 次", "锁定全局次大值位置"],
                ["第 2 步", "`s != 1 && ask(1, s) == s`", "1 次", "判断最大值在左还是右"],
                ["第 3 步", "单侧固定 `s` 二分 `[1, s-1]` 或 `[s+1, n]`", "ceil(log_{2}(10^{5}-1)) = 17 次", "每次范围严格减半"],
                ["合计", "全部最坏总询问次数", "**19 次 ≤ 20 次！**", "甚至还剩 1 次余量"],
            ],
            col_widths=[1.4, 3.6, 2.7, 2.3],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "sky", "violet", "mint"],
        )
    with s.group("s14-tip", bounds=Rect(64, 452, 1152, 122)) as g:
        C.add_card_in(g, 64, 452, 1152, 122, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 462, 1100, "单侧最坏 `n - 1 = 99999`，因 `2^{17} = 131072 ≥ 99999`，最多 17 轮必收敛：", size=18.0, color=C.TEXT, leading=1.0)
    C.add_formula(s, "s14-bud-f", r"Q_{\max} = 1 + 1 + \lceil \log_2 (n - 1) \rceil \le 19 \le 20", 140, 502, 1000, 64, size=22.0, color=C.PRIMARY_DARK)
    C.add_callout(s, "s14-call", 64, 598, 1152, 56, "顺手提醒：`while (l < r)` 保证了 `mid < s`，绝不会误发出非法的 `ask(s, s)`（`mid == s`）！", tone="amber", size=18.0)
    M.save_slide(s, 22, "budget")


def slide_15_judge_arch() -> None:
    s = M.make_slide(23, "05 · 本地交互模拟器", "不用交上去吃罚时：在本机搭一套管道评测器")
    with s.group("s15-flow", bounds=Rect(64, 168, 1152, 152)) as g:
        C.add_card_in(g, 64, 168, 1152, 152, tone="white", radius=16)
        C.add_flow_node_in(g, 110, 204, 240, 80, "judge.cpp", subtitle="隐藏数组 + 计次数", tone="violet", title_size=19.0, sub_size=16.0)
        C.add_flow_node_in(g, 520, 204, 240, 80, "Python / FIFO 管道", subtitle="双向转发 stdin/stdout", tone="amber", title_size=18.5, sub_size=16.0)
        C.add_flow_node_in(g, 930, 204, 240, 80, "sol.cpp", subtitle="CF 1486C2 解法", tone="sky", title_size=19.0, sub_size=16.0)
        C.add_arrow_in(g, 356, 232, 514, 232, color="#8B5CF6", width=2.4)
        C.add_arrow_in(g, 514, 256, 356, 256, color=C.PRIMARY, width=2.4)
        C.add_arrow_in(g, 766, 232, 924, 232, color="#8B5CF6", width=2.4)
        C.add_arrow_in(g, 924, 256, 766, 256, color=C.PRIMARY, width=2.4)
    with s.group("s15-bot", bounds=Rect(64, 344, 1152, 232)) as g:
        C.add_card_in(g, 64, 344, 560, 232, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 368, 224, 30, "评测器必须校验的三件事", tone="mint", size=16.0)
        C.add_bullets_in(g, 88, 414, 512, [
            "查询次数 `++cnt > 20` 立即判 WA",
            "区间合法性 `1 ≤ l < r ≤ n`",
            "终局 `! pos` 与真实最大值比对（写 `stderr`！）",
        ], size=18.0, bullet_color="#10B981", space_after=12)
        C.add_card_in(g, 656, 344, 560, 232, tone="white", radius=16, accent_top="#E86CA0")
        C.add_chip_in(g, 680, 368, 224, 30, "为什么结果打印到 stderr？", tone="pink", size=16.0)
        C.add_rich_text_in(g, 680, 418, 512, "因为 `stdout` 已经被管道接回给 `sol.cpp` 当输入了！\n把 **`AC in 5 queries`** 或 **`WA: bad query`** 打印到 **`cerr`**，才能在终端一眼看见判决而不污染协议！", size=18.0, color=C.TEXT, leading=1.42)
    C.add_callout(s, "s15-call", 64, 598, 1152, 56, "考场提效：花 2 分钟写个 `judge.cpp`，可以瞬间把 `s == 1`、`s == n`、`n == 2` 全测一遍！", tone="mint", size=18.5)
    M.save_slide(s, 23, "judge_arch")


def build_part2() -> None:
    slide_09_cf1486_stmt()
    slide_10_cf1486_cases()
    M.add_code_slide(
        19, "04 · 母题二代码 (1/3)", "CF 1486C2 源码：ask() 封装防非法区间", "cf1486_code1",
        M.CF1486C2_CODE, "cf1486c2.cpp", 1, 15, [5, 7, 9],
        "极简安全封装", ["第 5–6 行：`l >= r` 直接挡回 `-1`", "第 7 行：`endl` 刷缓冲发 `? l r`", "第 9 行：读取次大值下标 `pos`"],
        "为何用 cout 而不是 printf？", "`cin/cout` 零格式符失误，配 `endl` 绝对不会忘记 `fflush(stdout)`！",
        "写完 `ask(l, r)` 先顺手核对一下题面要求的是 1-based 还是 0-based！", "violet",
    )
    M.add_code_slide(
        20, "04 · 母题二代码 (2/3)", "CF 1486C2 源码：先判左右与左侧二分", "cf1486_code2",
        M.CF1486C2_CODE, "cf1486c2.cpp", 16, 30, [16, 17, 22, 23],
        "左侧分支 3 要点", ["第 16 行：全局问一次得次大值 `s`", "第 17 行：短路 `s != 1` 防 `ask(1,1)`", "第 22 行：向上取整配合 `l = mid`"],
        "为什么区间是 [mid, s]？", "若 `p` 落在 `[mid, s - 1]`，区间 `[mid, s]` 同时含 `p` 和 `s`，次大值必等于 `s`！",
        "牢记 `s != 1` 的短路保护 —— 少这一句交上去第 2 个点就 WA！", "sky",
    )
    M.add_code_slide(
        21, "04 · 母题二代码 (3/3)", "CF 1486C2 源码：右侧二分与实测验收", "cf1486_code3",
        M.CF1486C2_CODE, "cf1486c2.cpp", 31, 45, [35, 36, 37, 43],
        "右侧分支镜像对称", ["第 32 行：区间 `[s + 1, n]`", "第 35 行：向下取整配合 `r = mid`", "第 43 行：`! ans` + `endl` 结束"],
        "实测联调结果", "与 `judge.cpp` 管道联调（`n = 8`，`p = 5`）：\n**`AC in 5 queries`** √\n`-Wall -Wextra -Werror` 零警告！",
        "45 行拿下 CF 1900 分硬核交互题！下面看本地评测器 `judge.cpp`。", "mint",
    )
    slide_14_budget()
    slide_15_judge_arch()
    M.add_code_slide(
        25, "05 · 评测器代码 (1/4)", "judge.cpp：区间次大值计算 getSec()", "judge_code1",
        M.JUDGE_CODE, "judge.cpp", 1, 16, [5, 10, 11, 12, 13],
        "暴力稳健模拟", ["同时维护最大值 `(mx, p1)` 与次大 `(sm, p2)`", "第 10–11 行：更新最大前先让旧最大退居次大", "第 12–13 行：仅更新次大值"],
        "评测器为何可以写 O(n)？", "`n = 8` 到 `1000` 跑几十次询问毫秒级完成；正确简单比优化更重要！",
        "本地写模拟器先用 `n = 8` 人工核对，再换随机大数组压测。", "violet",
    )
    M.add_code_slide(
        26, "05 · 评测器代码 (2/4)", "judge.cpp：隐藏数组初始化与发 n", "judge_code2",
        M.JUDGE_CODE, "judge.cpp", 17, 25, [20, 23, 24],
        "开局握手协议", ["第 20 行：隐藏数组 `[3,1,7,4,9,2,8,5]`", "第 23 行：发 `n` 后立刻 `endl`", "第 24–25 行：初始化 `cnt` 与 `op`"],
        "怎么测 s == 1 或 s == n？", "只需把 `init[]` 里次大值 `8` 挪到下标 `1` 或 `8`，一秒验证边界分支！",
        "记住：发完 `n` 也要 `endl`，否则 `sol.cpp` 的 `cin >> n` 同样死锁！", "sky",
    )
    M.add_code_slide(
        27, "05 · 评测器代码 (3/4)", "judge.cpp：处理 ? 询问并严卡上限", "judge_code3",
        M.JUDGE_CODE, "judge.cpp", 26, 38, [32, 34, 37],
        "防越界与超次", ["第 32 行：查 `cnt > 20` 与非法区间", "第 34 行：非法询问写 `cerr` 并退出", "第 37 行：回传 `getSec(l, r)` 并 `endl`"],
        "为什么严格查 l >= r？", "CF 1486C2 规定单元素区间没有「第二大值」，本机先严卡才不怕线上 WA！",
        "模拟器一定要**比线上更严格**，提前把潜在越界全部炸出来。", "pink",
    )
    M.add_code_slide(
        28, "05 · 评测器代码 (4/4)", "judge.cpp：终局核对与实测结果", "judge_code4",
        M.JUDGE_CODE, "judge.cpp", 39, 51, [43, 44, 46],
        "判决输出", ["第 43 行：目标最大值下标为 **`5`**（值 `9`）", "第 44 行：命中打印 `AC in cnt queries`", "第 46 行：否则报告 `WA: got pos`"],
        "实测验收结果", "联调 `cf1486c2.cpp <-> judge.cpp`：\n**`AC in 5 queries`** √\n`-Wall -Wextra -Werror` 零警告！",
        "把这套 51 行模板存进本地工具箱，所有交互题从此告别盲交！", "mint",
    )
