"""Part 3 (Slides 21–36): Dynamic Delete 0-1 Trie (CF 706D), Pitfalls & Wrap-Up."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "mint") -> None:
    s = M.make_slide(page, f"08 · 母题三代码 ({part})", title)
    C.add_code_box(
        s, f"s{page}-code", 64, 150, 686, M.CF706D_CODE[start - 1:end],
        title=f"CF706D_multiset.cpp (L{start}-{end})", hl_lines=hl, size_px=17.5, line_h_px=25.5, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(770, 150, 446, 434)) as g:
        C.add_card_in(g, 770, 150, 446, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, 794, 170, 398, c1t, size=20.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, 794, 210, 398, c1b, size=17.5, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, 770, 392, 446, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, 794, 412, 398, c2t, size=20.0, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, 794, 452, 398, c2txt, size=17.5, color=C.TEXT, leading=1.4)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"cf706d_code{part[0]}")


def slide_21_dynamic_del_idea() -> None:
    s = M.make_slide(21, "07 · 动态删除", "CF 706D：怎么在 0-1 Trie 上安全「删除」一个数？")
    with s.group("s21-diag", bounds=Rect(64, 152, 620, 422)) as g:
        C.add_card_in(g, 64, 152, 620, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 172, 344, 32, "逻辑删除：仅减 cnt[]，不拆指针", tone="mint", size=16.0)
        M.draw_trie_356(g, 114, 224, hl_edges={("r", "1"), ("1", "11"), ("11", "110")}, show_cnt=True, dead_5=True)
        C.add_rich_text_in(g, 88, 530, 572, "删除 `5` 后，虚线节点 `cnt == 0` 视为已死；重新查时跳过！", size=17.5, bold=True, color="#475569", align="center", leading=1.0)
    with s.group("s21-r", bounds=Rect(704, 152, 512, 422)) as g:
        by = M.card_with_badge(g, 704, 152, 512, 422, "改", "相比静态版仅多 2 处改动", tone="mint", accent_top="#10B981")
        C.add_card_in(g, 728, by + 6, 464, 128, tone="sky", radius=12, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 752, by + 22, 416, "① 统一 update(x, delta)", size=19.0, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 752, by + 60, 416, "插入传 `delta = +1`，删除传 `delta = -1`；沿路经过的每个节点都执行 **`cnt[p] += delta;`**！", size=17.5, color=C.TEXT, leading=1.35)
        C.add_card_in(g, 728, by + 150, 464, 134, tone="pink", radius=12, accent_left="#E86CA0")
        C.add_rich_text_in(g, 752, by + 166, 416, "② query() 加一条存活判断", size=19.0, bold=True, color="#BE2E6B", leading=1.0)
        C.add_rich_text_in(g, 752, by + 204, 416, "`if (ch[p][!b] && cnt[ch[p][!b]] > 0)`\n漏写 `cnt > 0` 会走进已被删光的鬼节点！", size=17.5, color=C.TEXT, leading=1.35)
    C.add_callout(s, "s21-call", 64, 598, 1152, 56, "关键提醒：CF 706D 规定集合里**始终自带一个 `0`**，所以 `main()` 开头必须先 `update(0, 1);`！", tone="amber", size=19.0)
    M.save_slide(s, 21, "dynamic_del_idea")


def slide_22_cf706d_trace() -> None:
    s = M.make_slide(22, "07 · 样例手推", "CF 706D 官方样例完整演练")
    with s.group("s22-top", bounds=Rect(64, 150, 1152, 74)) as g:
        C.add_card_in(g, 64, 150, 1152, 74, tone="white", radius=12, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 88, 150, 1104, "初始集合：`{0}`　→　依次执行 `+8, +9, +11, +6, +1` 后，当前多重集 `S = {0, 1, 6, 8, 9, 11}`", size=18.5, bold=True, color=C.TEXT, valign="middle", box_h=74, leading=1.0)
    with s.group("s22-tbl", bounds=Rect(64, 244, 1152, 330)) as g:
        C.add_table_in(
            g, 64, 244, 1152, 330,
            headers=["操作", "当前集合 S", "匹配到的最优伙伴", "输出答案"],
            rows=[
                ["? 3", "{0, 1, 6, 8, 9, 11}", "8 (1000) ^ 3 (0011) = 11", "11"],
                ["- 8", "{0, 1, 6, 9, 11}", "沿 8 路径各节点 cnt 减 1", "-"],
                ["? 3", "{0, 1, 6, 9, 11}", "8 已死! 改配 9 (1001) ^ 3 = 10", "10"],
                ["? 8", "{0, 1, 6, 9, 11}", "6 (0110) ^ 8 (1000) = 14", "14"],
                ["? 11", "{0, 1, 6, 9, 11}", "6 (0110) ^ 11 (1011) = 13", "13"],
            ],
            col_widths=[1.2, 2.9, 4.1, 1.8],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "start", "center"],
            row_tones=["sky", "pink", "mint", "violet", "mint"],
        )
    C.add_callout(s, "s22-call", 64, 598, 1152, 56, "仔细看第 3 行：如果漏写 `cnt > 0`，`? 3` 依然会钻进已删除的 `8` 错误输出 `11`！", tone="pink", size=19.0)
    M.save_slide(s, 22, "cf706d_trace")


def slide_27_bit_ops_summary() -> None:
    s = M.make_slide(27, "09 · 位运算综合", "0-1 Trie + 位运算常见高频拓展模型")
    with s.group("s27-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["经典问题", "0-1 Trie 建模方式", "后续衔接讲次"],
            rows=[
                ["集合内满足 x ^ y < k 的个数", "走 Trie 时按 k 的当前位累加整棵子树 cnt", "本讲可直接写出！"],
                ["区间 [l, r] 最大异或和", "可持久化 0-1 Trie（版本 r 减版本 l-1）", "第 72 讲 主席树与可持久化 Trie"],
                ["完全图边权 w = a[i] ^ a[j] MST", "0-1 Trie 上每点找异或最小跨块点", "第 52 讲 Boruvka 算法"],
                ["全员全局 +1 与异或最大值", "从低位到高位建 Trie（支持交换左右儿子）", "进阶 Trie 维护技巧"],
            ],
            col_widths=[3.1, 4.4, 2.5],
            header_size=18.0,
            cell_size=17.5,
            aligns=["start", "start", "center"],
            row_tones=["sky", "violet", "mint", "amber"],
        )
    with s.group("s27-tip", bounds=Rect(64, 488, 1152, 92)) as g:
        C.add_card_in(g, 64, 488, 1152, 92, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "看到 **`x ^ y`** 且要求最值 / 计数 / 匹配 → **第一反应 0-1 Trie**，第二反应 **异或线性基（第 60 讲）**！", size=19.0, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=92, leading=1.0)
    C.add_callout(s, "s27-call", 64, 598, 1152, 56, "顺便记住：如果是「**区间子集**任意挑若干个数异或最大」，那是第 60 讲线性基的地盘（非两数异或对）。", tone="violet", size=18.5)
    M.save_slide(s, 27, "bit_ops_summary")


def slide_28_compare_all() -> None:
    s = M.make_slide(28, "09 · 全景对比", "0-1 Trie 三大母题模板对比总表")
    with s.group("s28-tbl", bounds=Rect(64, 152, 1152, 290)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 290,
            headers=["母题", "维护数据", "起始位宽", "是否需要 cnt[]", "关键前提"],
            rows=[
                ["P10471 最大异或对", "a[1..n]", "30 → 0", "否", "先插再查 / 严格不同则反"],
                ["P4551 最长异或路径", "根前缀 d[1..n]", "30 → 0", "否", "双计数器 tot 与 idx 分离"],
                ["CF 706D 动态多重集", "在线 + / - / ?", "29 → 0", "必须！", "初插 0；走 !b 判 cnt > 0"],
            ],
            col_widths=[2.5, 2.1, 1.5, 1.6, 2.3],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    with s.group("s28-tip", bounds=Rect(64, 462, 1152, 118)) as g:
        C.add_card_in(g, 64, 462, 1152, 118, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 90, 480, 1100, "空间估算速记：`节点数 = n × (位宽 + 1)`", size=19.5, bold=True, color="#047857", leading=1.0)
        C.add_rich_text_in(g, 90, 518, 1100, "纯静态 `ch[][2]` 每个节点 **8 字节**；带删除 `ch[][2] + cnt[]` 每个节点 **12 字节**。`n = 10^{5}` 约占 `25–37 MB`。", size=18.0, color=C.TEXT, leading=1.25)
    C.add_callout(s, "s28-call", 64, 598, 1152, 56, "如果一道题有 `T` 组多测且 `∑n ≤ 2×10^{5}`，清零务必用 `for (i = 0; i <= tot; i++) ch[i][0]=ch[i][1]=cnt[i]=0;`！", tone="amber", size=18.5)
    M.save_slide(s, 28, "compare_all")


def slide_29_pitfalls1() -> None:
    s = M.make_slide(29, "10 · 结构化避坑 (1/2)", "四大高频翻车现场：删除判活与数组位宽")
    with s.group("s29-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "带删除 Trie 只判 ch[p][!b] 漏判 cnt > 0",
            [
                ("触发原因", "节点被删光后指针\n依然保留原编号", "slate"),
                ("错误写法", "if (ch[p][!b])\n(走进已死分支！)", "pink"),
                ("正确写法", "if (ch[p][!b] &&\n    cnt[ch[p][!b]] > 0)", "mint"),
                ("自检口诀", "逻辑删必查 cnt\n零计数等于不存在", "amber"),
            ],
        )
    with s.group("s29-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "64 位大数忘记 1LL << i 或数组少乘位宽",
            [
                ("触发原因", "值域超 2^{31} 仍用 int\n或 ch 只开 Maxn", "slate"),
                ("错误写法", "int ch[Maxn][2];\nret |= (1 << i);", "pink"),
                ("正确写法", "ch[Maxn * 60 + 5][2];\nret |= (1LL << i);", "mint"),
                ("自检口诀", "先定最大位数 B\n空间必开 n × B", "amber"),
            ],
        )
    C.add_callout(s, "s29-call", 64, 598, 1152, 56, "特别提醒：如果 `x ≤ 10^{9}` 且误写成 `i = 28` 起点（仅覆 `2^{29}-1 ≈ 5.3×10^{8}`），最高位会截断！", tone="pink", size=18.5)
    M.save_slide(s, 29, "pitfalls1")


def slide_30_pitfalls2() -> None:
    s = M.make_slide(30, "10 · 结构化避坑 (2/2)", "四大高频翻车现场：漏插 0 与多测 memset")
    with s.group("s30-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "子数组异或和 / CF 706D 忘记初始插入 0",
            [
                ("触发原因", "前缀区间 [1, r]\n需要与 pre[0]=0 配对", "slate"),
                ("错误写法", "直接从 r = 1 开始\n查询空树 / 漏前缀", "pink"),
                ("正确写法", "update(0, 1);\n// 保证 0 常驻树内", "mint"),
                ("自检口诀", "前缀异或先插 0\n防空树防漏前缀", "amber"),
            ],
        )
    with s.group("s30-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "多测全量 memset 或混淆 tot 与 idx",
            [
                ("触发原因", "每次清空 600 万格\n直接 TLE（10^{9} 步）", "slate"),
                ("错误写法", "memset(ch, 0, sizeof);\n(共用一个 tot)", "pink"),
                ("正确写法", "for (i=0; i<=idx; i++)\n  ch[i][0]=ch[i][1]=0;", "mint"),
                ("自检口诀", "多测只清 0..idx\n图和 Trie 分开计数", "amber"),
            ],
        )
    C.add_callout(s, "s30-call", 64, 598, 1152, 56, "这一条多测清空法则同时适用于第 23 讲字符 Trie 与第 59 讲 AC 自动机！", tone="amber", size=19.0)
    M.save_slide(s, 30, "pitfalls2")


def slide_31_contest_tips() -> None:
    s = M.make_slide(31, "11 · 赛制实战", "OI / ICPC / CF 三大舞台实战要点")
    with s.group("s31-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOIP / 省选）", "sky", [
                "遇到异或路径/前缀题，秒想 `d[u] ^ d[v]`",
                "省选区间异或最值需结合**可持久化 0-1 Trie**（第 72 讲）",
                "小心空间限制 128 MB，`n = 5×10^{5}` 时算准字节数",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "遇 `x ^ y < k` 计数题，Trie 上沿 `k` 累加子树 `cnt`",
                "异或完全图 MST 用 **Trie + Boruvka**（第 52 讲）",
                "注意 64 位整数 `1LL << i` 避免未定义行为",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF Div.2 D 级经典常客（如 706D、1418、1658）",
                "遇「动态增删 + 最大异或」10 分钟默写本讲模板",
                "遇「全局异或 X」不要改树，只记全局懒标记 `tag ^= X`！",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s31-call", 64, 596, 1152, 56, "CF 神级小巧思：全局集合异或 `k`？完全不用动 Trie，插入 `x ^ tag`、查询 `x ^ tag` 即可！", tone="mint", size=18.5)
    M.save_slide(s, 31, "contest_tips")


def slide_32_hw_next() -> None:
    s = M.make_slide(32, "12 · 总结与预告", "通关自检清单 · 分层刷题 · 下讲预告")
    with s.group("s32-l", bounds=Rect(64, 152, 520, 326)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 326, "√", "学完必须能默写", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 8, 472, [
            "能证明高位贪心为何绝对最优（`2^{k} > 2^{k}-1`）",
            "盲打 `P10471` 静态 0-1 Trie 最大异或对",
            "能解释 `path(u,v) = d[u] ^ d[v]` 抵消原理",
            "掌握带删除 `cnt[]` 逻辑判活与多测局部清空",
        ], size=18.5, bullet_color="#10B981", space_after=12)
    with s.group("s32-r", bounds=Rect(604, 152, 612, 326)) as g:
        C.add_card_in(g, 604, 152, 612, 326, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 626, 222, 568, 240,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "洛谷 P10471《最大异或对》", "静态 0-1 Trie 模板"],
                ["核心", "洛谷 P4551《最长异或路径》", "DFS 前缀异或 + Trie"],
                ["核心", "CF 706D《Vasiliy's Multiset》", "带删除 cnt[] + 初插 0"],
                ["进阶", "CF 817E《Choosing Commander》", "Trie 统计 x ^ y < k"],
            ],
            col_widths=[1.2, 3.35, 2.65],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    with s.group("s32-nav", bounds=Rect(64, 498, 1152, 78)) as g:
        C.add_flow_node_in(g, 64, 498, 340, 78, "第 38 讲（已完成）", subtitle="换根 DP · 树背包 · 基环树", tone="slate")
        C.add_arrow_in(g, 414, 537, 464, 537, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 498, 340, 78, "第 39 讲（当前完成）", subtitle="0-1 Trie 与位运算综合", tone="mint")
        C.add_arrow_in(g, 824, 537, 874, 537, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 498, 332, 78, "第 40 讲（Stage 4 半程）", subtitle="CRT · exCRT · 欧拉定理", tone="violet")
    C.add_callout(s, "s32-call", 64, 598, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— 下讲迎来 Stage 4 第 10 讲里程碑：数论同余体系完整合体！", tone="violet", size=19.0)
    M.save_slide(s, 32, "hw_next")


def build_part3() -> None:
    slide_21_dynamic_del_idea()
    slide_22_cf706d_trace()
    _code_slide(
        23, "1/4", "CF 706D 源码：节点池与统一 update()", 1, 14, [2, 4, 5, 13],
        "极简增删合一", ["`Maxq = 200000`", "多开一个 `cnt[]` 记存活数", "沿路每节点 `cnt[p] += delta`"],
        "为何用 i = 29？", "本题 `x ≤ 10^{9} < 2^{30}`，`i = 29` 已足够；若同时把数组改 `Maxq * 30`，可省约 240 万字节（2.4 MB）！",
        "插入传 `delta = +1`，删除传 `delta = -1`，零重复代码！", "mint",
    )
    _code_slide(
        24, "2/4", "CF 706D 源码：update 收尾与 query 判活", 15, 28, [16, 17, 23, 25],
        "生死线第 23 行", ["不仅要 `ch[p][!b]` 非零", "还必须 **`cnt[ch[p][!b]] > 0`**", "否则会误撞已删节点！"],
        "为什么 else 不需判 cnt？", "因为题设集合中始终有 `0`，沿路至少有一条存活分支，保证绝不会掉进空节点。",
        "写完动态 0-1 Trie，肉眼再三确认第 23 行的 `&& cnt[...] > 0`！", "pink",
    )
    _code_slide(
        25, "3/4", "CF 706D 源码：query 返回与初始插入 0", 29, 41, [30, 37],
        "初始化灵魂一行", ["第 37 行：**`update(0, 1);`**", "确保集合初始自带 `{0}`", "防空查询也防自身最劣匹配"],
        "若删除不存在的数？", "本题保证待删 `x` 存在；若遇未保证的变体，先查 `x` 计数是否 `> 0` 再删！",
        "漏写 `update(0, 1)` 是 CF 706D 交上去 WA 第 1 个点的经典原因。", "sky",
    )
    _code_slide(
        26, "4/4", "CF 706D 源码：操作分发与实测验收", 42, 53, [46, 48, 50],
        "三分支极简处理", ["`+`：`update(x, 1)`", "`-`：`update(x, -1)`", "`?`：输出 `query(x)`"],
        "实测验收结果", "官方 10 操作样例 → **`11 / 10 / 14 / 13`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "CF 706D 仅 53 行满分 AC！下面汇总位运算延伸与 4 大避坑。", "mint",
    )
    slide_27_bit_ops_summary()
    slide_28_compare_all()
    slide_29_pitfalls1()
    slide_30_pitfalls2()
    slide_31_contest_tips()
    slide_32_hw_next()
