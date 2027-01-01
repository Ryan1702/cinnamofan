"""Part 2 (Slides 13–23): Tree Longest XOR Path (P4551) — Cancellation Proof, Trace & Code."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _code_slide(page: int, part: str, title: str, start: int, end: int, hl: list[int], c1t: str, c1b: list[str], c2t: str, c2txt: str, callout: str, tone: str = "violet") -> None:
    s = M.make_slide(page, f"06 · 母题二代码 ({part})", title)
    n_lines = end - start + 1
    lh = 23.2 if n_lines >= 16 else 24.5
    wide = (page == 19)
    cw = 846 if wide else 686
    rx = cw + 80
    rw = 1216 - rx
    sz = 16.0 if wide else 17.5
    C.add_code_box(
        s, f"s{page}-code", 64, 150, cw, M.P4551_CODE[start - 1:end],
        title=f"P4551_treeXor.cpp (L{start}-{end})", hl_lines=hl, size_px=sz, line_h_px=lh, head_h=34, pad_y=10, start_ln=start,
    )
    with s.group(f"s{page}-r", bounds=Rect(rx, 150, rw, 434)) as g:
        C.add_card_in(g, rx, 150, rw, 224, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
        C.add_rich_text_in(g, rx + 20, 170, rw - 40, c1t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_bullets_in(g, rx + 20, 210, rw - 40, c1b, size=17.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
        C.add_card_in(g, rx, 392, rw, 192, tone=tone, radius=16)
        C.add_rich_text_in(g, rx + 20, 412, rw - 40, c2t, size=19.5, bold=True, color=C.TONES[tone]["text"], leading=1.0)
        C.add_rich_text_in(g, rx + 20, 452, rw - 40, c2txt, size=17.0, color=C.TEXT, leading=1.38)
    C.add_callout(s, f"s{page}-call", 64, 602, 1152, 52, callout, tone=tone, size=18.5)
    M.save_slide(s, page, f"p4551_code{part[0]}")


def slide_13_p4551_motiv() -> None:
    s = M.make_slide(17, "05 · 树上异或", "洛谷 P4551《最长异或路径》：无需 LCA 的神仙转化")
    with s.group("s13-diag", bounds=Rect(64, 152, 620, 422)) as g:
        C.add_card_in(g, 64, 152, 620, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 172, 372, 32, "LCA 上方路径异或 2 次 → 归零！", tone="violet", size=16.0)
        nodes = {
            "rt": (374, 240, "1", "sky"),
            "lca": (374, 338, "lca", "amber"),
            "u": (224, 450, "u", "mint"),
            "v": (524, 450, "v", "mint"),
        }
        edges = [
            ("rt", "lca", "抵消×2", "#E86CA0", 3.4, "6,4", False),
            ("lca", "u", "保留", "#10B981", 3.4, None, False),
            ("lca", "v", "保留", "#10B981", 3.4, None, False),
        ]
        M.draw_labeled_tree(g, nodes, edges, r=24.0, size=16.5)
        C.add_chip_in(g, 408, 226, 46, 28, "根", tone="sky", size=16.0)
        C.add_card_in(g, 92, 496, 564, 58, tone="violet", radius=12)
        C.add_rich_text_in(g, 108, 496, 532, "d[u] ^ d[v] = (P ^ A) ^ (P ^ B) = (P ^ P) ^ A ^ B = A ^ B √", size=17.5, bold=True, color="#6D28D9", latin_font=C.F_CODE, align="center", valign="middle", box_h=58, leading=1.0)
    with s.group("s13-r", bounds=Rect(704, 152, 512, 422)) as g:
        by = M.card_with_badge(g, 704, 152, 512, 422, "转", "三步变回上一题 P10471", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 728, by + 12, 464, [
            "设 `d[u]` = 固定根 `1` 到节点 `u` 路径边权异或和",
            "一遍 DFS：`d[v] = d[u] ^ w(u, v)`",
            "任意两点路径异或和 **严格等于 `d[u] ^ d[v]`**",
            "甚至不用算 `lca(u, v)`！直接把 `d[1..n]` 塞进 0-1 Trie 求最大异或对！",
        ], size=18.5, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 728, 456, 464, 86, tone="sky", radius=12)
        C.add_rich_text_in(g, 744, 456, 432, "总时间复杂度：`O(n log V)`（`n ≤ 10^{5}`）\n根 `1` 的 `d[1] = 0` 自动入树，兼容根作端点！", size=17.0, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=86, leading=1.35)
    C.add_callout(s, "s13-call", 64, 598, 1152, 56, "举一反三：以后看到「树上路径异或」第一反应就是 `d[u] ^ d[v]` —— 比求树上距离和还简单！", tone="violet", size=19.0)
    M.save_slide(s, 17, "p4551_motiv")


def slide_14_p4551_trace() -> None:
    s = M.make_slide(18, "05 · 样例手推", "P4551 样例追踪：4 节点带权树 → 答案 7")
    with s.group("s14-tree", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 172, 236, 32, "样例边权与根前缀 d[u]", tone="sky", size=16.0)
        nodes = {
            "1": (344, 248, "1", "sky"),
            "2": (214, 360, "2", "violet"),
            "3": (474, 360, "3", "mint"),
            "4": (214, 488, "4", "amber"),
        }
        edges = [
            ("1", "2", "w=3", "#4A90E2", 2.6, None, False),
            ("1", "3", "w=4", "#10B981", 3.0, None, False),
            ("2", "4", "w=7", "#F59E0B", 2.6, None, False),
        ]
        M.draw_labeled_tree(g, nodes, edges, r=24.0, size=18.5)
        C.add_rich_text_in(g, 88, 530, 512, "最长异或路径：`2 → 1 → 3`（`3 ^ 4 = 7`）√", size=18.0, bold=True, color="#047857", align="center", leading=1.0)
    with s.group("s14-tbl", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "√", "d[1..4] 与 Trie 配对核对", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 678, by + 6, 516, 250,
            headers=["节点 u", "路径 1→u", "d[u] (二进制)", "最佳配对异或"],
            rows=[
                ["1", "空", "0 (000)", "0"],
                ["2", "1→2", "3 (011)", "3 ^ 0 = 3"],
                ["3", "1→3", "4 (100)", "4 ^ 3 = 7 √"],
                ["4", "1→2→4", "4 (100)", "4 ^ 3 = 7 √"],
            ],
            col_widths=[1.1, 1.5, 1.9, 1.9],
            header_size=17.0,
            cell_size=17.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "sky", "mint", "mint"],
        )
        C.add_rich_text_in(g, 678, 492, 516, "验证路径 `4 → 2 → 1 → 3`：`7 ^ 3 ^ 4 = 0`；\n而 `d[4] ^ d[3] = 4 ^ 4 = 0`，完全一致！", size=17.5, color=C.TEXT_SUB, align="center", leading=1.35)
    C.add_callout(s, "s14-call", 64, 598, 1152, 56, "顺便记住：因为 `d[u]` 在 `DFS` 里已经算好，你也可以顺手把 `0-1 Trie` 接到第 52 讲 **Boruvka 异或 MST**！", tone="sky", size=18.5)
    M.save_slide(s, 18, "p4551_trace")


def slide_20_p4551_note() -> None:
    s = M.make_slide(24, "06 · 阶段小结", "容易混淆的两个计数器：tot vs idx")
    with s.group("s20-cards", bounds=Rect(64, 156, 1152, 320)) as g:
        C.add_card_in(g, 64, 156, 560, 320, tone="sky", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 90, 178, 508, "链式前向星计数器 tot", size=20.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_bullets_in(g, 90, 224, 508, [
            "用于给无向树的 **`2(n - 1)` 条有向边**编号",
            "在 `init()` 中归零",
            "数组大小：`to[] / nex[] / w[]` 开 `Maxn * 2 + 5`",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_card_in(g, 90, 392, 508, 60, tone="sky", radius=10)
        C.add_rich_text_in(g, 106, 392, 476, "用途：DFS 遍历树边，计算 `d[v] = d[u] ^ w`", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", valign="middle", box_h=60, leading=1.0)
        C.add_card_in(g, 656, 156, 560, 320, tone="violet", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 682, 178, 508, "0-1 Trie 节点池计数器 idx", size=20.5, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 682, 224, 508, [
            "用于给字典树的**二进制分支节点**编号",
            "全局默认 `0`（根固定是 `0`）",
            "数组大小：`ch[][2]` 开 `Maxn * 31 + 5`",
        ], size=18.5, bullet_color="#8B5CF6", space_after=14)
        C.add_card_in(g, 682, 392, 508, 60, tone="violet", radius=10)
        C.add_rich_text_in(g, 698, 392, 476, "用途：insert/query 分配新二进制分支节点", size=16.5, bold=True, color="#6D28D9", align="center", valign="middle", box_h=60, leading=1.0)
    with s.group("s20-bot", bounds=Rect(64, 496, 1152, 82)) as g:
        C.add_card_in(g, 64, 496, 1152, 82, tone="pink", radius=14, accent_left="#E86CA0")
        C.add_rich_text_in(g, 90, 496, 1100, "新手常见惨案：把前向星和 Trie 共用同一个 `tot` → 边和树节点互相踩下标，查出离谱天文数字！", size=18.5, bold=True, color="#BE2E6B", align="center", valign="middle", box_h=82, leading=1.0)
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "好习惯：同一份文件里两个结构就用 `tot` 和 `idx` 明确分开命名（或写 `trieTot`）！", tone="mint", size=19.0)
    M.save_slide(s, 24, "p4551_note")


def build_part2() -> None:
    slide_13_p4551_motiv()
    slide_14_p4551_trace()
    _code_slide(
        19, "1/5", "P4551 源码：双计数器声明与建边", 1, 10, [4, 5, 8, 9],
        "注意边数组 ×2", ["无向树：`to/nex/w` 开 `Maxn*2+5`", "Trie：`ch[Maxn*31+5][2]`", "`tot` 管图，`idx` 管 Trie"],
        "为何 d[] 不必 memset？", "`d[1]` 全局默认 `0`，DFS 只会覆盖访问到的每个子结点 `d[v] = d[u] ^ w[i]`。",
        "时刻区分前向星的 `tot` 与 Trie 的 `idx`，杜绝混用踩内存！", "violet",
    )
    _code_slide(
        20, "2/5", "P4551 源码：add() 与 DFS 计算异或前缀", 18, 28, [23, 25, 26],
        "DFS 核心 3 行", ["第 23–24 行：`if (v == fa) continue;`", "第 25 行：`d[v] = d[u] ^ w[i];`", "第 26 行：递归 `dfs(v, u)`"],
        "与普通距离和区别", "唯一差别就是把 `d[u] + w[i]` 换成了 **`d[u] ^ w[i]`**！异或满足自反律，无需 LCA。",
        "写完检查一下 `add(u, v, z)` 与 `add(v, u, z)` 是否双向建齐。", "sky",
    )
    _code_slide(
        21, "3/5", "P4551 源码：Trie insert() 复用", 29, 39, [34, 35, 36, 37],
        "完全同源模板", ["直接复用 P10471 `insert()`", "仅把 `++tot` 改成 `++idx`", "从高位 `30` 走到 `0`"],
        "为什么不用传 d[i] 到函数外？", "也可以直接在 `dfs` 里顺手 `insert(d[u])`，但分开写更清晰、不易调试出错。",
        "模块拆清：图论负责算 `d[]`，Trie 负责求最大异或对。", "mint",
    )
    _code_slide(
        22, "4/5", "P4551 源码：Trie query() 复用", 40, 55, [45, 46, 48, 49],
        "贪心反位查询", ["若 `ch[p][!b]` 存在 → 累加 `1 << i`", "否则走同位 `ch[p][b]`", "返回最大异或值 `ret`"],
        "是否兼容全 0 边权？", "完全兼容！此时所有 `d[i] = 0`，`insert(0)` + `query(0)` 安全返回 `0`。",
        "记住：多测题严禁 `memset(ch, 0, sizeof(ch))`，只清 `0..idx`！", "violet",
    )
    _code_slide(
        23, "5/5", "P4551 源码：main 串联与实测验收", 65, 79, [67, 68, 70, 74],
        "主函数 4 步", ["`init()` + 读入 `n-1` 条无向边", "`dfs(1, 0)` 求全部 `d[1..n]`", "逐个 `insert` + `query` 取最大"],
        "实测验收结果", "4 节点官方样例 → **`7`** √\n`g++-15 -Wall -Wextra -Werror` 零警告！",
        "树上异或路径 79 行满分模板完成！下一章解锁「带删除动态 0-1 Trie」。", "mint",
    )
    slide_20_p4551_note()
