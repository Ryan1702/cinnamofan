"""Part 1 (Slides 1–12): Cover, Map, 0-1 Trie Intuition, Greedy Balance, {3,5,6} Trace & P10471."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "sky") -> None:
    s = M.make_slide(page, f"04 · 母题一代码 ({part})", title)
    C.add_code_box(
        s, f"s{page}-code", 64, 150, 686, M.P10471_CODE[start - 1:end],
        title=f"P10471_maxXor.cpp (L{start}-{end})", hl_lines=hl, size_px=17.0, line_h_px=22.5, head_h=34, pad_y=8, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(770, 150, 446, 434)) as g:
        C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, 794, 170, 398, c1t, size=20.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, 794, 210, 398, c1b, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, 770, 392, 446, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, 794, 412, 398, c2t, size=20.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, 794, 452, 398, c2txt, size=17.5, color=C.TEXT, leading=1.4)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p10471_code{part[0]}")


def slide_01_cover() -> None:
    s = C.new_slide(M.PROJ, role="cover")
    pv = C.add_cover_base(
        s,
        lec_chip="CinnamoFan · 第 39 讲",
        title_lines=["0-1 Trie（异或最值树）", "与位运算综合"],
        subtitle_en="0-1 Trie & Bitwise XOR Optimization",
        intro="从字符字典树走向二进制 0/1 分支，高位贪心「见 0 走 1」：\n最大异或对、树上最长异或路径、带删除多重集一次通关。",
        tags=[("高位贪心", "sky"), ("树上异或", "violet"), ("动态删除", "mint")],
        title_size=48.0,
    )
    C.add_chip_in(pv, 764, 154, 180, 32, "核心结构预览", tone="sky", size=16.0)
    C.add_card_in(pv, 764, 198, 424, 306, tone="white", radius=14, border_w=1.2)
    M.draw_trie_356(pv, 681, 200, hl_edges={("r", "0"), ("0", "01"), ("01", "011")}, step_y=70.0, r=18.0)
    M.pill_tag(pv, 976, 481, 260, 28, "5(101) ^ 3(011) = 6(110)", tone="mint", size=16.0)
    for i, (lbl, tn) in enumerate([("P10471 对", "sky"), ("P4551 树", "violet"), ("CF 706D", "mint")]):
        C.add_chip_in(pv, 764 + i * 145, 524, 134, 38, lbl, tone=tn, size=16.0)
    C.add_rich_text_in(pv, 764, 568, 424, "3 份完整 C++17 源码均已通过 g++-15 零警告编译", size=16.0, color=C.TEXT_MUTED, align="center", leading=1.0)
    pv.__exit__(None, None, None)
    M.save_slide(s, 1, "cover")


def slide_02_map() -> None:
    s = M.make_slide(2, "01 · 学习地图", "0-1 Trie 三大实战模型与配套母题")
    with s.group("s2-cards", bounds=Rect(64, 148, 1152, 220)) as g:
        specs = [
            ("tabler-outline/binary-tree", "主线一 · 静态 0-1 Trie", "sky", [
                "每个整数写成 **31 位定长 01 串**",
                "从高位 `30 → 0` 贪心走反位 `!b`",
                "`O(n^{2})` 异或对降到 **`O(n log V)`**",
            ]),
            ("tabler-outline/route", "主线二 · 树上路径异或", "violet", [
                "前缀异或 `d[u]` 从根一路 `^`",
                "`path(u,v) = d[u] ^ d[v]`",
                "公共祖先 `root→lca` 自动抵消！",
            ]),
            ("tabler-outline/layers-linked", "主线三 · 带删除 0-1 Trie", "mint", [
                "沿途记录子树存活数 `cnt[]`",
                "删除只需把 `cnt` 减 `1`",
                "走反位前判 `cnt[反位] > 0`",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 148, cw, 220, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 166, cw - 40, ic, tt, tone=tn, title_size=21.5)
            C.add_bullets_in(g, x + 20, by + 6, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=10)
    with s.group("s2-tbl", bounds=Rect(64, 388, 1152, 198)) as g:
        C.add_table_in(
            g, 64, 388, 1152, 198,
            headers=["配套母题", "核心转化技巧", "空间数组规模", "时间复杂度"],
            rows=[
                ["洛谷 P10471《最大异或对》", "31 位高位贪心查询反位", "ch[Maxn*31 + 5][2]", "O(n log V)"],
                ["洛谷 P4551《最长异或路径》", "DFS 异或前缀转最大异或对", "ch[Maxn*31 + 5][2]", "O(n log V)"],
                ["CF 706D《Vasiliy's Multiset》", "初插 0 + cnt[] 动态删除", "ch/cnt[Maxq*31 + 5]", "O(q log V)"],
            ],
            col_widths=[2.95, 3.0, 2.55, 1.5],
            header_size=18.5,
            cell_size=18.0,
            aligns=["start", "center", "center", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    C.add_callout(s, "s2-call", 64, 602, 1152, 54, "衔接预告：本讲是第 52 讲「Boruvka 异或 MST」与第 72 讲「可持久化 Trie」的唯一前置跳板！", tone="sky", size=19.0)
    M.save_slide(s, 2, "map")


def slide_03_char_vs_bin() -> None:
    s = M.make_slide(3, "02 · 破局直觉", "从字符 Trie 到 0-1 Trie：把字母表缩到只有 0 和 1")
    with s.group("s3-l", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_chip_in(g, 88, 174, 300, 32, "第 23 讲：字符 Trie（26 叉）", tone="sky", size=16.0)
        C.add_bullets_in(g, 88, 232, 512, [
            "节点开 `ch[Maxn][26]`（每个字母占 1 格）",
            "把单词按字符顺序逐个插进树枝",
            "适合前缀匹配、单词存在性判定",
            "数组宽度 26，每个节点占 **104 字节**",
        ], size=19.0, bullet_color=C.PRIMARY, space_after=16)
        C.add_card_in(g, 88, 458, 512, 88, tone="sky", radius=12)
        C.add_rich_text_in(g, 108, 458, 472, "适用：字符串集合、字典序与前缀匹配\n缺点：字母表 26 导致单节点内存偏大", size=17.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=88, leading=1.38)
    with s.group("s3-r", bounds=Rect(656, 152, 560, 422)) as g:
        C.add_card_in(g, 656, 152, 560, 422, tone="white", radius=16, accent_top="#10B981")
        C.add_chip_in(g, 680, 174, 316, 32, "本讲：0-1 Trie（极简二叉树）", tone="mint", size=16.0)
        C.add_bullets_in(g, 680, 232, 512, [
            "节点只需 `ch[Maxn * 31][2]`（仅 `0` 和 `1`！）",
            "把每个非负整数按**二进制最高位到最低位**补零",
            "天然形成一棵**所有叶子等深**的二叉树",
            "数组宽度仅 2，每个节点只占 **8 字节**！",
        ], size=19.0, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 680, 458, 512, 88, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, 458, 472, "适用：最大/最小异或对、树上异或路径\n优势：单节点仅 8 字节，查询严格 O(log V)", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=88, leading=1.38)
    C.add_callout(s, "s3-call", 64, 598, 1152, 56, "核心洞见：在二进制世界里，「两数异或最大」完全等价于在树上**每一位尽量与自己唱反调**！", tone="mint", size=19.0)
    M.save_slide(s, 3, "char_vs_bin")


def slide_04_greedy_scale() -> None:
    s = M.make_slide(5, "02 · 正确性直觉", "天平图解：为什么高位贪心 100% 是全局最优？")
    with s.group("s4-top", bounds=Rect(64, 152, 1152, 236)) as g:
        C.add_card_in(g, 64, 152, 1152, 236, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 172, 1100, "二进制位权霸权定律：第 `k` 位的 1 **严格大于**后面所有低位 `0..k-1` 全部为 1 的总和！", size=20.0, bold=True, color=C.TEXT, align="center", leading=1.0)
        # Visual scale comparison bar
        C.add_rich_text_in(g, 110, 240, 240, "仅第 k 位为 1", size=18.5, bold=True, color="#047857", valign="middle", box_h=44, leading=1.0)
        g.rect(360, 240, 560, 44, rx=10, fill="#ECFDF5", stroke="#10B981", stroke_width=2.2)
        C.add_rich_text_in(g, 380, 240, 520, "2^{k}（例：第 4 位 = 16）", size=18.5, bold=True, color="#047857", align="center", valign="middle", box_h=44, leading=1.0)
        C.add_rich_text_in(g, 940, 240, 220, "绝对胜出！", size=19.0, bold=True, color="#047857", valign="middle", box_h=44, leading=1.0)

        C.add_rich_text_in(g, 110, 306, 240, "低位全为 1", size=18.5, bold=True, color="#BE2E6B", valign="middle", box_h=44, leading=1.0)
        g.rect(360, 306, 520, 44, rx=10, fill="#FDF0F6", stroke="#E86CA0", stroke_width=1.8)
        C.add_rich_text_in(g, 380, 306, 480, "2^{k} - 1（例：8 + 4 + 2 + 1 = 15）", size=18.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=44, leading=1.0)
        C.add_rich_text_in(g, 940, 306, 220, "永远少 1！", size=19.0, bold=True, color="#BE2E6B", valign="middle", box_h=44, leading=1.0)
    with s.group("s4-bot", bounds=Rect(64, 408, 1152, 168)) as g:
        C.add_card_in(g, 64, 408, 560, 168, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 428, 512, "查询策略（i = 30 向下走到 0）", size=20.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 90, 470, 512, "取出 `x` 的第 `i` 位 `b = (x >> i) & 1`：\n• 若反位分支 **`!b` 存在** → 必走 `!b`，答案累加 `1 << i`\n• 否则无奈走同位分支 `b`（这一位异或得 `0`）", size=17.5, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 656, 408, 560, 168, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 682, 428, 512, "顺手延伸：求「最小异或对」？", size=20.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_rich_text_in(g, 682, 470, 512, "反过来贪心即可：**优先走相同位 `b`**（得 `0`）；若不存在才走 `!b`（答案累加 `1 << i`）！\n（注：静态集合最小异或对直接排序查相邻更快！）", size=17.5, color=C.TEXT, leading=1.38)
    C.add_callout(s, "s4-call", 64, 598, 1152, 56, "注意顺序铁律：**必须从高位往低位插**（`30 → 0`）；从低位插会让贪心天平彻底失效！", tone="pink", size=19.0)
    M.save_slide(s, 5, "greedy_scale")


def slide_05_trie_trace() -> None:
    s = M.make_slide(8, "02 · 完整手推", "手推 {3, 5, 6}：在 3 位 0-1 Trie 上执行 query(5)")
    with s.group("s5-tree", bounds=Rect(64, 150, 620, 426)) as g:
        C.add_card_in(g, 64, 150, 620, 426, tone="white", radius=16)
        C.add_chip_in(g, 88, 168, 286, 32, "query(5 = 101)：绿色路径命中 3", tone="mint", size=16.0)
        M.draw_trie_356(g, 114, 224, hl_edges={("r", "0"), ("0", "01"), ("01", "011")})
        C.add_rich_text_in(g, 88, 530, 572, "最终匹配 `3 (011)`，异或值 = `101 ^ 011 = 110 (6)` √", size=18.0, bold=True, color="#047857", align="center", leading=1.0)
    with s.group("s5-tbl", bounds=Rect(704, 150, 512, 426)) as g:
        by = M.card_with_badge(g, 704, 150, 512, 426, "步", "逐位贪心决策表", tone="sky", accent_top=C.PRIMARY)
        C.add_table_in(
            g, 726, by + 4, 468, 232,
            headers=["位 i", "5 的位 b", "期望 !b", "决策与贡献"],
            rows=[
                ["i = 2", "1", "0", "有 0 → 走 0 (+4)"],
                ["i = 1", "0", "1", "有 1 → 走 1 (+2)"],
                ["i = 0", "1", "0", "无 0 → 走 1 (+0)"],
            ],
            col_widths=[1.1, 1.2, 1.2, 2.5],
            header_size=17.0,
            cell_size=17.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "mint", "amber"],
        )
        C.add_card_in(g, 726, 468, 468, 86, tone="mint", radius=12)
        C.add_rich_text_in(g, 742, 468, 436, "核对所有数对：`3 ^ 5 = 6`, `3 ^ 6 = 5`, `5 ^ 6 = 3`\n全局最大值确实为 **`6`** √！", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=86, leading=1.38)
    C.add_callout(s, "s5-call", 64, 598, 1152, 56, "顺手注意：`x` 自己也在树里时，自己和自己异或得 `0`，绝不会影响找最大值（`ans >= 0`）！", tone="sky", size=18.5)
    M.save_slide(s, 8, "trie_trace")


def slide_06_bit_width() -> None:
    s = M.make_slide(9, "03 · 细节核查", "位宽与空间账本：30 位、31 位还是 60 位？")
    with s.group("s6-tbl", bounds=Rect(64, 152, 1152, 286)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 286,
            headers=["数据范围", "起始高位 i", "每数最多节点", "n = 10^{5} 建议数组", "ch[][2] 约占内存"],
            rows=[
                ["0 ≤ x < 2^{30}（约 10^{9}）", "i = 29 → 0", "30 个", "Maxn * 30 + 5", "约 24 MB"],
                ["0 ≤ x < 2^{31}（int 满）", "i = 30 → 0", "31 个", "Maxn * 31 + 5", "约 25 MB"],
                ["0 ≤ x < 2^{60}（ll 大数）", "i = 59 → 0", "60 个", "Maxn * 60 + 5", "约 48 MB（用 1LL << i）"],
            ],
            col_widths=[2.7, 1.5, 1.6, 2.2, 2.0],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["white", "sky", "violet"],
        )
    with s.group("s6-tip", bounds=Rect(64, 458, 1152, 120)) as g:
        C.add_card_in(g, 64, 458, 1152, 120, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 90, 476, 1100, "64 位 `long long` 致命位运算坑", size=19.5, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 90, 514, 1100, "遇到 `x ≥ 2^{31}` 时，禁写 `(x >> i) & 1` 与 `1 << i`！**必须用 `((x >> i) & 1)` 与 `(1LL << i)`**（防 `1 << 31` 溢出 UB！）", size=18.0, color=C.TEXT, leading=1.25)
    C.add_callout(s, "s6-call", 64, 598, 1152, 56, "省空间技巧：如果 `n = 2×10^{5}` 且含 `cnt[]`，总内存 `2×10^{5} × 31 × 12B` 约 `74 MB`，提交前务必算准！", tone="amber", size=18.5)
    M.save_slide(s, 9, "bit_width")


def slide_07_p10471_stmt() -> None:
    s = M.make_slide(10, "04 · 母题一 P10471", "洛谷 P10471《最大异或对》：边插边查零冗余")
    with s.group("s7-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目描述与规模", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 88, by + 10, 512, [
            "给定 `n` 个非负整数 `a[1..n]`（`n ≤ 10^{5}`）",
            "选出两个数（可相同），使 `a[i] ^ a[j]` 最大",
            "值域：`0 ≤ a[i] < 2^{31}`",
            "朴素双循环 `O(n^{2})` → `10^{10}` 必 TLE！",
        ], size=19.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 88, 444, 512, 102, tone="slate", radius=12)
        C.add_rich_text_in(g, 108, 444, 472, "样例输入：`3` / `1 2 3`\n样例输出：**`3`**（`1 ^ 2 = 3`）√", size=18.5, color=C.TEXT, align="center", valign="middle", box_h=102, leading=1.45)
    with s.group("s7-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "巧", "为什么边 insert 边 query 更好？", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 680, by + 10, 512, [
            "不需要两遍循环：每读一个 `a[i]` 先 `insert` 再 `query`",
            "若要求**严格不同下标** `i ≠ j`：只需**先 `query` 再 `insert`**（第 1 个数跳过查询）！",
            "由于异或对称 `a[i] ^ a[j] = a[j] ^ a[i]`，每对数必在后者插入时被完美匹配一次！",
        ], size=18.5, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 680, 456, 512, 88, tone="mint", radius=12)
        C.add_rich_text_in(g, 700, 456, 472, "复杂度：`O(n log V)`（`n=10^{5}` 约 `3×10^{6}` 步）\n相比暴力 `O(n^{2})` 快了整整 **3000 倍**！", size=17.0, bold=True, color="#047857", align="center", valign="middle", box_h=88, leading=1.38)
    C.add_callout(s, "s7-call", 64, 598, 1152, 56, "记住这句对称套路：遇「找一对 `(i, j)` 且 `i < j`」，永远是**先查旧树再插新点**！", tone="mint", size=19.0)
    M.save_slide(s, 10, "p10471_stmt")


def slide_12_subarray_xor() -> None:
    s = M.make_slide(15, "04 · 极速延伸", "变式秒杀：区间 [l, r] 最大子数组异或和")
    with s.group("s12-top", bounds=Rect(64, 152, 1152, 154)) as g:
        C.add_card_in(g, 64, 152, 1152, 154, tone="violet", radius=16, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 92, 174, 1096, "前缀异或自反律：`a[l] ^ a[l+1] ^ ... ^ a[r] = pre[r] ^ pre[l - 1]`！", size=21.0, bold=True, color="#6D28D9", align="center", leading=1.0)
        C.add_array_strip_in(g, 110, 226, ["pre[0]=0", "pre[1]", "...", "pre[l-1]", "...", "pre[r]"], indices=["必插!", "1", "·", "配对!", "·", "当前"], tones=["mint", "white", "slate", "violet", "slate", "sky"], cell_w=138, cell_h=48, gap=18, center_in=(90, 1100), val_size=17.0)
    with s.group("s12-bot", bounds=Rect(64, 326, 1152, 250)) as g:
        C.add_card_in(g, 64, 326, 560, 250, tone="white", radius=16, accent_top="#10B981")
        C.add_rich_text_in(g, 88, 348, 512, "做法（直接复用 P10471 模板！）", size=20.0, bold=True, color="#047857", leading=1.0)
        C.add_bullets_in(g, 88, 392, 512, [
            "① 先往 0-1 Trie **插入 `pre[0] = 0`**",
            "② 对 `r = 1..n` 算出 `pre[r] = pre[r - 1] ^ a[r]`",
            "③ 先 `query(pre[r])` 更新答案，再 `insert(pre[r])`",
        ], size=18.5, bullet_color="#10B981", space_after=14)
        C.add_card_in(g, 656, 326, 560, 250, tone="pink", radius=16, accent_top="#E86CA0")
        C.add_rich_text_in(g, 680, 348, 512, "为什么必须先插 pre[0] = 0？", size=20.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 680, 394, 512, "若最优子数组恰好从下标 `1` 开始（`a[1..r]`），它等价于 **`pre[r] ^ pre[0]`**！\n漏插 `0` 就会彻底丢掉所有前缀区间答案！", size=18.5, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s12-call", 64, 598, 1152, 56, "顺便记住：下一章的「树上最长异或路径」与「CF 706D」同样都必须先有 `0` 在树里！", tone="violet", size=19.0)
    M.save_slide(s, 15, "subarray_xor")


def build_part1() -> None:
    slide_01_cover()
    slide_02_map()
    slide_03_char_vs_bin()
    slide_04_greedy_scale()
    slide_05_trie_trace()
    slide_06_bit_width()
    slide_07_p10471_stmt()
    _code_slide(
        11, "1/4", "P10471 源码：静态数组与节点声明", 1, 16, [2, 5, 11, 12],
        "极简结构", ["`ch[Maxn*31 + 5][2]`", "根节点编号固定为 **`0`**", "`tot` 记录新节点编号"],
        "为何用 ch[p][b] 而非 ch[b][p]？", "连续访问同一节点 `p` 的两个儿子 `[0]`、`[1]` 对 **CPU Cache 更友好**，实测常数更快！",
        "所有全局变量默认 `0`，无需额外 `memset` 清空。", "sky",
    )
    _code_slide(
        12, "2/4", "P10471 源码：query() 贪心走反位", 17, 32, [22, 23, 25, 26],
        "query() 灵魂 6 行", ["有反位 `!b`：答案 **`|= (1 << i)`**", "无反位：被迫走同位 `b`", "全树等深，绝不会遇空"],
        "为什么不用判 ch[p][b] 是否为 0？", "因为至少有 1 个数已经插进树里，走不通 `!b` 时 `b` 分支必定存在！",
        "注意：若想查空树必须先判空，或者保证至少先插过 `0`。", "violet",
    )
    _code_slide(
        13, "3/4", "P10471 源码：main() 边插边查与验收", 33, 48, [42, 43, 44],
        "主循环 3 行", ["读入 `a[i]`", "立刻 `insert(a[i])`", "更新 `ans = max(ans, query(a[i]))`"],
        "实测验收结果", "样例 `1 2 3` → 输出 **`3`**（`1 ^ 2`）√\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "48 行干净清爽的 0-1 Trie 标准母模版，接下来直接上树！", "mint",
    )
    _code_slide(
        14, "4/4", "P10471 源码：完整位宽与复杂度速查", 6, 16, [9, 11, 12, 13],
        "insert() 复盘", ["`b = (x >> i) & 1` 取第 `i` 位", "若 `!ch[p][b]` 分配 `++tot`", "指针下移 `p = ch[p][b]`"],
        "必须从 i = 30 降到 0！", "如果误写成 `for (int i = 0; i <= 30; i++)`，树会变成按低位建树，贪心立刻失效！",
        "与第 23 讲字符 Trie 相比，只是把 `s[i] - 'a'` 换成了 `(x >> i) & 1`。", "sky",
    )
    slide_12_subarray_xor()
