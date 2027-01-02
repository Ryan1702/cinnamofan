"""Slides 25-35 for Lecture 65 (虚树与长链剖分)."""

from __future__ import annotations

import cinnamo_svg as C
from common import CF1009F_CODE, add_code_slide, card_with_badge, make_slide, save_slide
from svg_slide import Rect


def build_part3() -> None:
    # 25-28 CF 1009F code slides
    add_code_slide(
        25, "06 · 母题三 CF1009F", "CF 1009F 代码 (1/4)：内存池指针与 dfs1()", "cf1009f_code_1",
        CF1009F_CODE, "cf1009f.cpp", 1, 16, [5, 6, 7, 14, 15],
        "极简内存池定义",
        [
            "buf[Maxn + 5] 为全局静态连续内存池。",
            "cur 指针初始指向 buf 首地址。",
            "f[u] 是指针，代表 u 的深度频次数组起点！",
        ],
        "注意：千万别用 vector 存 f[u]",
        "vector 无法 O(1) 做 f[son] = f[u] + 1 的指针平移，且动态扩容开销大！",
        "静态 buf + cur 指针分配，零堆内存分配、Cache 命中率极高！", "sky",
    )
    add_code_slide(
        26, "06 · 母题三 CF1009F", "CF 1009F 代码 (2/4)：长儿子 O(1) 继承", "cf1009f_code_2",
        CF1009F_CODE, "cf1009f.cpp", 18, 29, [21, 24, 25, 26],
        "最神奇 4 行代码",
        [
            "f[u][0] = 1（当前节点自身深度 0 有 1 个）。",
            "f[son[u]] = f[u] + 1（O(1) 共享后续内存！）。",
            "ans[u] = ans[son[u]] + 1（最优深度同步 +1）。",
        ],
        "为什么不用清零 f[u][0]？",
        "全局变量 buf 默认全 0，且每段内存只被分配恰好 1 次，永不重复覆盖！",
        "仅仅 1 行 f[son[u]] = f[u] + 1，就把 O(n^2) 平移拷贝压成了 O(1)！", "violet",
    )
    add_code_slide(
        27, "06 · 母题三 CF1009F", "CF 1009F 代码 (3/4)：短儿子分配与暴力合并", "cf1009f_code_3",
        CF1009F_CODE, "cf1009f.cpp", 32, 46, [34, 35, 37, 38, 39, 44],
        "合并短儿子逻辑",
        [
            "遇到短儿子 v：f[v] = cur; cur += len[v];",
            "DFS 完 v 后，仅循环 j = 1..len[v]。",
            "累加 f[u][j] += f[v][j - 1] 并更新 ans[u]。",
            "相等时保留更小深度 j < ans[u]！",
        ],
        "最后一行边界修正",
        "如果全子树最大频次仍是 1（每层只有 1 个节点），则最小下标必为 ans[u] = 0！",
        "每个短儿子链头只合并 1 次，总循环次数严格不超过 n！", "mint",
    )
    add_code_slide(
        28, "06 · 母题三 CF1009F", "CF 1009F 代码 (4/4)：主函数与启动分配", "cf1009f_code_4",
        CF1009F_CODE, "cf1009f.cpp", 52, 67, [59, 60, 61, 62, 64],
        "启动步骤",
        [
            "读树后先跑 dfs1(1, 0) 求出所有 len[] 与 son[]。",
            "给根节点分配第一段：f[1] = cur; cur += len[1];。",
            "调用 dfs2(1, 0) 一遍算出所有节点答案。",
        ],
        "实测验证",
        "样例 4 点链 1-2-3-4 -> 输出 0, 0, 0, 0（每层频次均为 1，最小深度 0 全对！）。",
        "已通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 编译验证，10^6 点轻松 1 秒内！", "amber",
    )

    # 29 CF 1009F visual trace on a small tree
    s = make_slide(29, "06 · 母题三 CF1009F", "手推图解：长儿子继承后，短儿子如何精准累加到深度 j？")
    with s.group("s29-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_rich_text_in(g, 92, 176, 1080, "设节点 u 的长儿子已算好 f[u] = [1, 1, 1, 1]（链长 4），短儿子 v 为 f[v] = [1, 2]：", size=18.5, bold=True, color=C.TEXT, leading=1.0)
        # Before array f[u]
        C.add_chip_in(g, 96, 236, 160, 36, "合并前 f[u]", tone="sky", size=16.0)
        vals1 = [("d=0", "1"), ("d=1", "1"), ("d=2", "1"), ("d=3", "1")]
        for i, (dl, vv) in enumerate(vals1):
            bx = 296 + i * 190
            g.rect(bx, 224, 148, 56, rx=10, fill=C.TONES["sky"]["fill"], stroke=C.TONES["sky"]["strong"], stroke_width=1.6)
            C.add_rich_text_in(g, bx, 243, 148, f"{dl}: {vv}", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", latin_font=C.F_CODE, leading=1.0)
        # Short son array shifted right by 1
        C.add_chip_in(g, 96, 326, 160, 36, "短儿子 f[v]", tone="violet", size=16.0)
        for i, (dl, vv) in enumerate([("d=0", "+1"), ("d=1", "+2")]):
            bx = 296 + (i + 1) * 190
            g.rect(bx, 314, 148, 56, rx=10, fill=C.TONES["violet"]["fill"], stroke=C.TONES["violet"]["strong"], stroke_width=1.8)
            C.add_rich_text_in(g, bx, 333, 148, f"f[v][{i}]={vv}", size=16.5, bold=True, color=C.TONES["violet"]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
            C.add_arrow_in(g, bx + 74, 310, bx + 74, 284, color=C.TONES["violet"]["strong"], width=2.4)
        # After array
        C.add_chip_in(g, 96, 416, 160, 36, "合并后 f[u]", tone="mint", size=16.0)
        vals2 = [("d=0", "1", "sky"), ("d=1", "2", "sky"), ("d=2", "3!", "mint"), ("d=3", "1", "sky")]
        for i, (dl, vv, tn) in enumerate(vals2):
            bx = 296 + i * 190
            g.rect(bx, 404, 148, 56, rx=10, fill=C.TONES[tn]["fill"], stroke=C.TONES[tn]["strong"], stroke_width=(2.6 if tn == "mint" else 1.6))
            C.add_rich_text_in(g, bx, 423, 148, f"{dl}: {vv}", size=17.5, bold=True, color=C.TONES[tn]["text"], align="center", latin_font=C.F_CODE, leading=1.0)
        C.add_rich_text_in(g, 96, 496, 1080, "结果：深度 d = 2 出现 3 个节点最多，ans[u] 立刻从 1 更新为 2！", size=18.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s29-call", 64, 598, 1152, 54, "对齐秘诀：短儿子深度 j - 1 的节点，在父亲 u 的眼里深度恰好是 j（多走 1 条边）。", tone="mint", size=18.0)
    save_slide(s, 29, "cf1009f_trace")

    # 30 Tree DP optimization trilogy comparison
    s = make_slide(30, "07 · 树上三大合并横评", "树形合并三巨头：DSU on Tree vs 长链剖分 vs 线段树合并")
    headers = ["技术", "最擅长问题", "时间复杂度", "空间复杂度", "代码难度"]
    rows_t = [
        ["DSU on Tree (55)", "子树颜色/频次离线统计", "O(n log n)", "O(n)", "极低"],
        ["长链剖分 DP (65)", "仅与「深度」有关的树 DP", "严格 O(n)!", "O(n)", "极低"],
        ["线段树合并 (74)", "一般值域/带复杂信息合并", "O(n log V)", "O(n log V)", "中"],
    ]
    with s.group("s30-tbl", bounds=Rect(64, 174, 1152, 290)) as _gt:
        C.add_table_in(_gt, 64, 174, 1152, 290, headers, rows_t, [260, 320, 210, 190, 172],
                       header_size=18.5, cell_size=17.5, aligns=["center", "left", "center", "center", "center"],
                       col_code={2, 3}, row_tones=["sky", "mint", "violet"])
    with s.group("s30-note", bounds=Rect(64, 488, 1152, 82)) as g:
        C.add_card_in(g, 64, 488, 1152, 82, tone="mint", radius=14)
        C.add_rich_text_in(g, 96, 514, 1088, "选型口诀：只看深度选长链 (O(n))；离线桶统计选 DSU (O(n log n))；在线/区间值域选线段树合并！", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s30-call", 64, 598, 1152, 54, "至此，Stage 5 省选级树上数据结构体系已经彻底成型！", tone="sky", size=18.5)
    save_slide(s, 30, "tree_merge_compare")

    # 31 Virtual tree advanced application: edge weights & DP
    s = make_slide(31, "07 · 虚树进阶", "虚树不仅能删点：当 DP 需要虚树上的“真实距离”时")
    with s.group("s31-cards", bounds=Rect(64, 154, 1152, 418)) as g:
        cy = card_with_badge(g, 64, 154, 560, 416, "1", "树上边权 = 两点间深度差 / 距离", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, cy + 16, 504, [
            "连边 (u -> v) 时，原树 u 一定是 v 的祖先。",
            "虚边长度直接设为 dep[v] - dep[u]（或 dist[v] - dist[u]）！",
            "于是虚树上任意两关键点间的距离，",
            "与原树中真实距离 100% 完全相同！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 148, 492, 392, 40, "一条虚边 = 原树一整条压缩链", tone="sky", size=16.0)

        cy2 = card_with_badge(g, 644, 154, 572, 416, "2", "常见虚树题型清单", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 672, cy2 + 16, 516, [
            "洛谷 P2495《消耗战》（最小割 DP）。",
            "洛谷 P4103《大工程》（虚树上最长/最短/总路径）。",
            "洛谷 P3233《世界树》（议事处归属 + 链上分割）。",
            "NOI 2023《桂花树》（树上计数 DP 虚树底座）。",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
        C.add_chip_in(g, 740, 492, 380, 40, "一套无栈建树模板打天下！", tone="violet", size=16.0)
    C.add_callout(s, "s31-call", 64, 598, 1152, 54, "虚树建完后与普通树形 DP 没有任何区别——只是节点数从 n 缩水到了 <= 2k！", tone="mint", size=18.0)
    save_slide(s, 31, "vtree_apps")

    # 32-33 Pitfalls
    s = make_slide(32, "08 · 易错避坑", "虚树与长链剖分四大坑 (1/2)：清空与排序")
    with s.group("s32-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "1", "多测虚树使用 memset 清空 isKey 或 vg[]",
            [
                ("触发原因", "把 O(sum k) 瞬间\n拖垮成 O(m * n)", "slate"),
                ("错误写法", "memset(isKey, 0,\n  sizeof(isKey));", "pink"),
                ("正确写法", "dp(u) 退出前：\nvg[u].clear(); isKey[u]=0;", "mint"),
                ("自检口诀", "只清本轮用过的点，\n绝不碰 memset！", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "2", "无栈虚树忘记第 2 次排序就直接 unique",
            [
                ("触发原因", "新 push 的 LCA 乱序，\nunique 只去相邻重复", "slate"),
                ("错误写法", "补完 LCA 后直接\na.erase(unique(...))", "pink"),
                ("正确写法", "sort(a, cmpDfn);\na.erase(unique(...))", "mint"),
                ("自检口诀", "两排一去一连边，\n缺一排必出重边！", "amber"),
            ],
        )
    C.add_callout(s, "s32-call", 64, 598, 1152, 54, "虚树 90% 的 TLE 和 WA 都来自这两行代码！", tone="pink", size=18.5)
    save_slide(s, 32, "pitfalls_1")

    s = make_slide(33, "08 · 易错避坑", "虚树与长链剖分四大坑 (2/2)：根与指针池")
    with s.group("s33-p", bounds=Rect(64, 152, 1152, 424)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 192, "3", "P2495 忘记置 mn[1] = INF 或漏把 1 加入虚树",
            [
                ("触发原因", "mn[1] 默认 0 会让\n所有答案永远为 0！", "slate"),
                ("错误写法", "直接 dfs1(1, 0)\n未设 mn[1] = INF", "pink"),
                ("正确写法", "mn[1] = INF;\na.push_back(1);", "mint"),
                ("自检口诀", "根 1 必入数组 a，\n头顶代价置 INF", "amber"),
            ],
        )
        C.add_pitfall_row_in(
            g, 64, 368, 1152, 192, "4", "长链剖分 O(1) 祖先忘记预处理 lg[]",
            [
                ("触发原因", "在 query() 里调 log2()\n既慢又可能浮点误差", "slate"),
                ("错误写法", "int r = (int)log2(k);", "pink"),
                ("正确写法", "lg[i] = lg[i>>1] + 1;\nint r = lg[k];", "mint"),
                ("自检口诀", "先 O(n) 筛好 lg[]，\n查询零浮点运算", "amber"),
            ],
        )
    C.add_callout(s, "s33-call", 64, 598, 1152, 54, "指针 DP 同样注意：buf 至少开 Maxn + 5，且若有多组测例需把 cur = buf 并清零。", tone="amber", size=18.0)
    save_slide(s, 33, "pitfalls_2")

    # 34 Virtual tree trace on sample P2495 query 1
    s = make_slide(34, "08 · 虚树实战核对", "P2495 样例第 1 组手推：关键点 {10, 6} -> 答案 12")
    with s.group("s34-vis", bounds=Rect(64, 152, 1152, 422)) as g:
        C.add_card_in(g, 64, 152, 1152, 422, tone="white", radius=16)
        C.add_arrow_in(g, 640, 232, 640, 316, color=C.PRIMARY, width=2.8)
        C.add_chip_in(g, 656, 258, 108, 28, "mn[5] = 13", tone="sky", size=14.0)
        C.add_arrow_in(g, 618, 354, 474, 434, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_chip_in(g, 368, 356, 118, 28, "mn[6] = 8", tone="mint", size=14.0)
        C.add_arrow_in(g, 662, 354, 806, 434, color=C.TONES["mint"]["strong"], width=2.8)
        C.add_chip_in(g, 794, 356, 118, 28, "mn[10] = 4", tone="mint", size=14.0)
        C.add_graph_node_in(g, 640, 210, 24, "1", tone="sky", size=18)
        C.add_graph_node_in(g, 640, 340, 24, "5", tone="amber", size=18)
        C.add_graph_node_in(g, 456, 444, 24, "6", tone="mint", size=17)
        C.add_graph_node_in(g, 824, 444, 24, "10", tone="mint", size=15)
        C.add_card_in(g, 112, 496, 1056, 60, tone="mint", radius=12)
        C.add_rich_text_in(g, 136, 514, 1008, "dp(5) = min(mn[5]=13,  dp(6)+dp(10) = 8+4) = min(13, 12) = 12！（分别切 6 和 10 更省！）", size=18.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s34-call", 64, 598, 1152, 54, "注：1->5 边权 13，5->6 边权 8，5->7->10 最小边权 4；分别切 8+4=12 < 切根边 13！", tone="mint", size=18.0)
    save_slide(s, 34, "p2495_sample_trace")

    # 35 Stackless vs Stack-based virtual tree
    s = make_slide(35, "08 · 拓展对比", "虚树两种建法对比：二次排序无栈 vs 单调栈")
    headers = ["对比维度", "二次排序无栈法（本讲推荐）", "传统单调栈法"]
    rows_t = [
        ["核心代码行数", "仅 6–8 行", "约 20–25 行"],
        ["边界条件 / 易错度", "极少（仅需 2 次 sort + unique）", "易写错 top==1 / 弹栈连边"],
        ["时间复杂度", "O(k log k)（多一次 sort）", "O(k log k)"],
        ["考场实战推荐度", "首选（又短又稳）", "仅极端卡常时考虑"],
    ]
    with s.group("s35-tbl", bounds=Rect(64, 168, 1152, 344)) as _gt:
        C.add_table_in(_gt, 64, 168, 1152, 344, headers, rows_t, [260, 446, 446],
                       header_size=18.5, cell_size=17.5, aligns=["center", "center", "center"],
                       row_tones=["mint", "sky", "violet", "amber"])
    C.add_callout(s, "s35-call", 64, 598, 1152, 54, "近几年集训队与 WF 选手几乎全部转向二次排序无栈写法——省时间就是省罚时！", tone="mint", size=18.0)
    save_slide(s, 35, "vtree_methods_compare")
