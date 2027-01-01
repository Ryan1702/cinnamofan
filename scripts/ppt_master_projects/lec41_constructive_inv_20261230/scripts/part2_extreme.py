"""Part 2 (Slides 10–19): Extremal Principle, CF 1339B & SPJ Checker."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_10_extreme() -> None:
    s = M.make_slide(16, "04 · 极端原理", "极端原理（Extremal Principle）：盯住最特别的元素")
    with s.group("s10-cards", bounds=Rect(64, 152, 1152, 310)) as g:
        specs = [
            ("最大 / 最小", "sky", "排序后盯着 `a[n]` 与 `a[1]`：\n它们能产生**全局最大差值**\n`a[n] - a[1]`！\n\n代表：CF 1339B 双端展开"),
            ("最左 / 最右", "violet", "区间覆盖 / 括号匹配中\n先处理**最左端点**，\n剩下子问题规模严格缩小！\n\n代表：贪心区间选点"),
            ("度最大 / 叶子", "mint", "树上构造从**叶子**（度 = 1）剥起，\n每次只影响唯一父亲，\n绝不牵连全局！\n\n代表：树上边权/点权构造"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, body) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 310, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 22, 178, 180, 32, tt, tone=tn, size=16.5)
            C.add_rich_text_in(g, x + 22, 238, cw - 44, body, size=18.5, color=C.TEXT, leading=1.48)
    with s.group("s10-tip", bounds=Rect(64, 484, 1152, 90)) as g:
        C.add_card_in(g, 64, 484, 1152, 90, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 484, 1100, "破局直觉：遇到「要求相邻差递增」时，**最后一个相邻差必须是全局最大差** →\n直接把 `max` 和 `min` 贴在最右边，删掉它俩后**递归归约成 `n - 2` 的同构问题**！", size=18.0, color=C.TEXT, valign="middle", box_h=90, leading=1.35)
    C.add_callout(s, "s10-call", 64, 596, 1152, 56, "口诀：**「全局最大放最后，全局最小贴它旁，剩下照旧向里缩！」**", tone="violet", size=19.0)
    M.save_slide(s, 16, "extreme")


def slide_11_cf1339b_stmt() -> None:
    s = M.make_slide(19, "04 · 母题二 CF 1339B", "Sorted Adjacent Differences：排序双端展开")
    with s.group("s11-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与约束", tone="violet", accent_top="#8B5CF6")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "给定 `n` 个整数 `a[1..n]`（`n ≤ 10^{5}`，可含负数与重复）",
            "重排成 `ans[1..n]`，使相邻差**单调不降**：",
            "`|ans[1]-ans[2]| ≤ |ans[2]-ans[3]| ≤ ... ≤ |ans[n-1]-ans[n]|`",
            "多解输出任意合法排列即可（`t` 组数据）",
        ], size=18.0, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "样例：`5 -2 4 8 6 5`\n输出：`5 5 4 6 -2 8`（差：`0 ≤ 1 ≤ 2 ≤ 8 ≤ 10`）√", size=17.5, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.42)
    with s.group("s11-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "图", "排序后从右往左倒填！", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 680, by + 4, 512, "排序数组 `a[]`（双指针 `l` 与 `r` 向中间夹）", size=17.0, bold=True, color=C.TEXT_SUB, leading=1.0)
        C.add_array_strip_in(g, 676, by + 62, ["-2", "4", "5", "5", "6", "8"], indices=["l→", "·", "·", "·", "·", "←r"], tones=["pink", "violet", "mint", "mint", "violet", "sky"], cell_w=72, cell_h=48, gap=12, center_in=(676, 520), val_size=19.0)
        C.add_rich_text_in(g, 680, by + 132, 512, "倒序填入 `ans[6..1]`：先 `r` 再 `l`！", size=17.0, bold=True, color=C.TEXT_SUB, leading=1.0)
        C.add_array_strip_in(g, 676, by + 190, ["5", "5", "4", "6", "-2", "8"], indices=["差0", "差1", "差2", "差8", "差10", "末位"], tones=["mint", "mint", "violet", "violet", "pink", "sky"], cell_w=72, cell_h=48, gap=12, center_in=(676, 520), val_size=19.0)
        C.add_rich_text_in(g, 680, 492, 512, "每一对 `(l, r)` 都比下一对更靠外，差值必严格缩圈！", size=17.5, bold=True, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s11-call", 64, 598, 1152, 56, "顺手注意：`l = r`（奇数 `n` 最后剩 1 个中位数）时，务必判 `if (l <= r)` 防止越界多写！", tone="amber", size=18.5)
    M.save_slide(s, 19, "cf1339b_stmt")


def slide_14_cf1339b_proof() -> None:
    s = M.make_slide(22, "04 · 严谨证明", "两行不等式：为什么倒填后的相邻差必单调不降？")
    with s.group("s14-top", bounds=Rect(64, 152, 1152, 240)) as g:
        C.add_card_in(g, 64, 152, 1152, 240, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 88, 174, 248, 30, "排序后天然满足区间包含", tone="mint", size=16.0)
        C.add_rich_text_in(g, 88, 224, 1104, "设有序数组 `a[l] ≤ a[l+1] ≤ ... ≤ a[r-1] ≤ a[r]`，从右往左倒填后，左到右连续 4 个数是 `a[l+1], a[r-1], a[l], a[r]`：", size=18.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 130, 278, 1020, 86, tone="mint", radius=12)
    C.add_formula(s, "s14-ineq-f", r"|a_r - a_l| = a_r - a_l \ge a_{r-1} - a_l \ge a_{r-1} - a_{l+1} = |a_{r-1} - a_{l+1}|", 146, 286, 988, 70, size=20.5, color="#047857")
    with s.group("s14-bot", bounds=Rect(64, 412, 1152, 162)) as g:
        C.add_card_in(g, 64, 412, 560, 162, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 434, 512, "为什么「奇数 n」也严丝合缝？", size=19.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 476, 512, "最内层只剩 `a[m]` 时，因先放 `r` 再放 `l`，`a[m]` 紧邻 `a[m-1]`，同样满足 `a[m] - a[m-1] ≤ a[m+1] - a[m-1]`！", size=17.5, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 656, 412, 560, 162, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 682, 434, 512, "复杂度账本", size=19.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 682, 476, 512, "瓶颈仅一次 `sort`：**`O(n log n)`**，双指针倒填仅 `O(n)`。\n完全兼容负数、全相等数组与 `n = 1` 边界！", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s14-call", 64, 596, 1152, 56, "这就是极端原理的美感：**不枚举任何方案**，只用 `[l, r]` 区间嵌套就把证明钉死！", tone="mint", size=19.0)
    M.save_slide(s, 22, "cf1339b_proof")


def slide_15_gadgets() -> None:
    s = M.make_slide(24, "05 · 归纳拼装", "Gadgets 思维：把大构造拆成可拼接的小积木")
    with s.group("s15-grid", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("积木 1 · 零和块", "sky", "`(+x, -x)`", "总和恒为 0，需要凑偶数长度或抵消余量时直接无限追加。", "适用：定和序列 / 奇偶配平"),
            ("积木 2 · 交替块", "violet", "`(+1, -1, +1, -1)`", "每 2 个元素抵消一次，用来调节奇偶与前缀和波幅。", "适用：区间平衡 / 波浪构造"),
            ("积木 3 · 基准小解", "mint", "`n = 4: 2 4 1 3`", "先解决最小合法规模，再把 `n → n + 2` 往左右或中间塞入。", "适用：归纳递推构造"),
            ("积木 4 · 递归降维", "amber", "`f(n) → f(n - 2)`", "先满足最外层极端元素（如 CF 1339B），再原样递归内层。", "适用：单调差 / 对称配对"),
        ]
        cw, ch = 564, 198
        for i, (tt, tn, ex, body, tag) in enumerate(specs):
            x = 64 + (i % 2) * (cw + 24)
            y = 152 + (i // 2) * (ch + 26)
            C.add_card_in(g, x, y, cw, ch, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 22, y + 18, 192, 30, tt, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 228, y + 18, 314, ex, size=17.5, bold=True, color=C.TONES[tn]["text"], align="end", valign="middle", box_h=30, leading=1.0)
            C.add_rich_text_in(g, x + 22, y + 66, cw - 44, body, size=17.5, color=C.TEXT, leading=1.35)
            C.add_card_in(g, x + 22, y + 140, cw - 44, 40, tone=tn, radius=10)
            C.add_rich_text_in(g, x + 32, y + 140, cw - 64, tag, size=15.5, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=40, leading=1.0)
    C.add_callout(s, "s15-call", 64, 598, 1152, 56, "考场套路：构造 `n` 的答案卡住时，试着问自己——「已知 `n - 2` 的合法解，怎么加 2 个元素继续合法？」", tone="sky", size=18.5)
    M.save_slide(s, 24, "gadgets")


def slide_16_why_checker() -> None:
    s = M.make_slide(27, "06 · SPJ 校验器", "为什么构造题的对拍必须自己写 checker.cpp？")
    with s.group("s16-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "坑", "普通 diff 为什么彻底失效？", tone="pink", accent_top="#E86CA0")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "构造题是 **Special Judge（SPJ）** 判题",
            "暴力搜索给出的解往往和你的公式解完全不同",
            "例如 `n = 5`：`2 4 1 3 5` 与 `3 1 5 2 4` **都 AC！**",
            "强行 `diff` 只会把正确解误判成 WA",
        ], size=18.5, bullet_color="#E86CA0", space_after=15)
        C.add_card_in(g, 88, 446, 512, 102, tone="pink", radius=12)
        C.add_rich_text_in(g, 108, 446, 472, "唯一正解：`checker` 只检验**是否满足所有约束**，\n完全不在乎你的排列长得跟样例像不像！", size=17.0, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s16-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "查", "checker.cpp 必检四件套", tone="mint", accent_top="#10B981")
        checks = [
            ("1. 长度够不够", "读入失败 → `WA: short`", "slate"),
            ("2. 值域越界没", "`p[i] < 1 || p[i] > n` → `WA: perm`", "sky"),
            ("3. 有无重复值", "`used[p[i]]` 已为真 → `WA: perm`", "violet"),
            ("4. 核心约束对吗", "`abs(p[i]-p[i-1]) < 2` → `WA: adj`", "mint"),
        ]
        for i, (t1, t2, tn) in enumerate(checks):
            cy = by + 6 + i * 74
            C.add_card_in(g, 680, cy, 512, 62, tone=tn, radius=10)
            C.add_rich_text_in(g, 700, cy, 178, t1, size=17.5, bold=True, color=C.TONES[tn]["text"], valign="middle", box_h=62, leading=1.0)
            C.add_rich_text_in(g, 878, cy, 298, t2, size=16.5, color=C.TEXT, align="end", valign="middle", box_h=62, leading=1.0)
    C.add_callout(s, "s16-call", 64, 598, 1152, 56, "顺手提醒：写完 `checker.cpp` 后**先故意喂一组错解测试**，确认它真能报 `WA`！", tone="pink", size=18.5)
    M.save_slide(s, 27, "why_checker")


def build_part2() -> None:
    slide_10_extreme()
    slide_11_cf1339b_stmt()
    M.add_code_slide(
        20, "04 · 母题二代码 (1/2)", "CF 1339B 源码：多测读入与全局排序", "cf1339b_code1",
        M.CF1339B_CODE, "cf1339b.cpp", 1, 15, [9, 10, 11, 15],
        "多测模板框架", ["`t` 组测试，`n` 总和 ≤ `10^{5}`", "数组开全局 `Maxn + 5` 免重复分配", "不需 `memset`，直接覆写 `1..n`"],
        "为何用 sort 而不是 multiset？", "`vector/multiset` 常数大且指针分散，静态数组 `sort` 更快且代码短一半！",
        "多测题牢记：只要每轮完整覆盖 `a[1..n]`，就能省掉无谓清零。", "violet",
    )
    M.add_code_slide(
        21, "04 · 母题二代码 (2/2)", "CF 1339B 源码：双端倒填与实测验收", "cf1339b_code2",
        M.CF1339B_CODE, "cf1339b.cpp", 16, 29, [17, 18, 21, 22, 23],
        "灵魂 5 行", ["第 17 行：`sort(a+1, a+n+1)`", "第 18 行：`l=1, r=n, k=n`", "第 22–23 行：`if (l<=r)` 护奇数中位"],
        "实测验收结果", "`5 -2 4 8 6 5` → **`5 5 4 6 -2 8`** √\n`8 1 4 2` → **`2 4 1 8`** √\n零警告编译通过！",
        "记住：`ans[k--] = a[r--]` 是倒填，所以相邻差是从小到大排的！", "mint",
    )
    slide_14_cf1339b_proof()
    slide_15_gadgets()
    slide_16_why_checker()
    M.add_code_slide(
        28, "06 · SPJ 代码 (1/3)", "checker.cpp：读入 n 与防崩溃检查", "checker_code1",
        M.CHECKER_CODE, "checker.cpp", 1, 12, [4, 5, 11, 12],
        "独立进程校验", ["`used[Maxn+5]` 查重（CSES 原题可改 `10^{6}`）", "第 11–12 行：读入失败返回非零", "可复用任意排列构造题校验"],
        "怎么用管道串联？", "`echo \"5 $(./sol <<< 5)\" | ./checker`\n一行命令即可把解喂给校验器。",
        "写 `checker` 不要依赖 `sol` 里的任何变量，完全按题面独立核对！", "sky",
    )
    M.add_code_slide(
        29, "06 · SPJ 代码 (2/3)", "checker.cpp：逐项拦截越界与重复值", "checker_code2",
        M.CHECKER_CODE, "checker.cpp", 13, 26, [15, 20, 25],
        "三道防线", ["第 15–19 行：元素不够长报 `short`", "第 20–24 行：越界或重复报 `perm`", "第 25 行：标记 `used[p[i]] = true`"],
        "注意错误定位信息", "给每种错误输出不同短码（`short/perm/adj`），对拍抓出 Bug 时一眼定位死因！",
        "越界判断 `p[i] < 1 || p[i] > n` 必须写在 `used[p[i]]` 前面，防短路外越界！", "pink",
    )
    M.add_code_slide(
        30, "06 · SPJ 代码 (3/3)", "checker.cpp：相邻差核验与实测验收", "checker_code3",
        M.CHECKER_CODE, "checker.cpp", 27, 37, [29, 31, 35],
        "约束校验收尾", ["第 27 行：下标从 `2` 开始配对 `i-1`", "第 29 行：`abs(p[i]-p[i-1]) < 2` 报错", "第 35 行：全过才打印 **`AC`**"],
        "实测验收结果", "`5 2 4 1 3 5` → **`AC`** √\n若喂 `5 1 2 3 4 5` → **`WA: adj`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "这套 37 行 SPJ 骨架可以无缝改造成任何构造题的考场校验器！", "mint",
    )
