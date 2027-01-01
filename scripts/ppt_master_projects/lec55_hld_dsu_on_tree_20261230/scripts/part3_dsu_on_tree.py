"""Lecture 55 Part 3 (Slides 24-35): DSU on Tree Intuition, 3-Frame Visual Trace, Proof, CF 600E & Variants."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def _dsu_demo_tree(
    ox: float, oy: float, sw: float, sh: float,
    tone_override: dict[str, str] | None = None,
):
    """6-node colored tree for the 3-frame DSU on Tree trace.
    1(c=1) -> heavy 2(c=2) {4(c=2), 5(c=1)}, light 3(c=1) {6(c=3)}.
    """
    pos = {
        "1": (0.50, 0.00),
        "2": (0.30, 0.48),
        "3": (0.78, 0.48),
        "4": (0.14, 1.00),
        "5": (0.46, 1.00),
        "6": (0.78, 1.00),
    }
    base_tone = {"1": "sky", "2": "mint", "3": "sky", "4": "mint", "5": "sky", "6": "violet"}
    nodes = {}
    for k, (rx, ry) in pos.items():
        tn = tone_override[k] if tone_override and k in tone_override else base_tone[k]
        nodes[k] = (ox + rx * sw, oy + ry * sh, k, tn)
    edges = [
        ("1", "2", C.PRIMARY, 4.2, None, False),
        ("2", "4", C.PRIMARY, 4.2, None, False),
        ("2", "5", C.TEXT_MUTED, 2.2, "6,4", False),
        ("1", "3", C.TEXT_MUTED, 2.2, "6,4", False),
        ("3", "6", C.TONES["violet"]["strong"], 3.6, None, False),
    ]
    return nodes, edges


def _draw_dsu_labels(g, nodes: dict) -> None:
    colors = {"1": "c1", "2": "c2", "3": "c1", "4": "c2", "5": "c1", "6": "c3"}
    for k, (cx, cy, _, _) in nodes.items():
        if k in ("4", "5", "6"):
            C.add_rich_text_in(g, cx - 22, cy + 25, 44, colors[k], size=14.5, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
        elif k == "2":
            C.add_rich_text_in(g, cx - 64, cy - 8, 36, colors[k], size=14.5, bold=True, color=C.TEXT_SUB, align="end", leading=1.0)
        else:
            C.add_rich_text_in(g, cx + 28, cy - 8, 36, colors[k], size=14.5, bold=True, color=C.TEXT_SUB, leading=1.0)


def _s24_dsu_pain() -> None:
    s = M.make_slide(25, "05 · DSU on Tree", "离线子树统计：为什么暴力重扫一棵链树会 TLE？")
    with s.group("s24-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "痛", "最坏情况：一条长链被重复扫描 n 次！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        # Chain diagram
        nodes = {
            "1": (132, 260, "1", "pink"),
            "2": (234, 260, "2", "pink"),
            "3": (336, 260, "3", "pink"),
            "4": (438, 260, "4", "pink"),
            "5": (540, 260, "n", "pink"),
        }
        edges = [
            ("1", "2", C.TONES["pink"]["strong"], 3.2, None, False),
            ("2", "3", C.TONES["pink"]["strong"], 3.2, None, False),
            ("3", "4", C.TONES["pink"]["strong"], 3.2, None, False),
            ("4", "5", C.TONES["pink"]["strong"], 3.2, "5,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=21, size=16.5)
        C.add_rich_text_in(g, 92, 302, 496, "算 5 扫 1 个点 → 算 4 扫 2 个点 → … → 算 1 扫 n 个点！", size=15.4, color=C.TEXT_SUB, align="center", leading=1.2)
        C.add_card_in(g, 92, 360, 504, 114, tone="pink", radius=14)
        C.add_rich_text_in(g, 92, 494, 504, "`n = 10^{5}` 时操作次数高达 **`5 × 10^{9}`**，稳稳 TLE！", size=16.2, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.2)

    with s.group("s24-r", bounds=Rect(648, 156, 568, 412)) as g:
        by = M.card_with_badge(g, 648, 156, 568, 412, "题", "母题：CF 600E《Lomsat gelral》", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 674, by + 16, 516, [
            "给定一棵 `n <= 10^{5}` 个节点的有根树（根为 1），每个节点有一个颜色 `c[u]`。",
            "**任务**：对**每一个节点 `u`**，求其子树内**出现次数最多的颜色编号之和**（若并列第一则全部累加）。",
            "**关键特征**：**无修改、纯离线、只问子树信息**！",
        ], size=17.0, bullet_color=C.TONES["violet"]["strong"], space_after=18)
        M.pill_tag(g, 932, 504, 468, 44, "提示：能直接把「最大儿子」的数据留下来复用吗？", tone="mint", size=16.0)

    C.add_formula(
        s, "s24-sum-f",
        r"\sum_{i=1}^{n} i = \frac{n(n+1)}{2} = O(n^2)",
        106, 376, 476, 82, size=22.0, color=C.TONES["pink"]["text"], align="center",
        preview_text="sum_{i=1}^{n} i = n(n+1)/2 = O(n^2)",
    )
    C.add_callout(s, "s24-call", 64, 594, 1152, 58, "记住：只要一个问题满足「**无修改 + 离线 + 问每棵子树统计量**」，DSU on Tree 就是第一直觉！", tone="violet", size=18.0)
    M.save_slide(s, 25, "dsu_pain")


def _s25_blackboard() -> None:
    s = M.make_slide(26, "05 · 核心直觉", "DSU on Tree 神级类比：算完重儿子「别擦黑板」！")
    with s.group("s25-l", bounds=Rect(64, 156, 560, 260)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 260, "×", "暴力：每个儿子算完都全擦黑板", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 88, by + 12, 512, [
            "算完小儿子 3 → 擦掉 `cnt[]`",
            "算完**大儿子 2** → **也擦掉 `cnt[]`（太浪费！）**",
            "轮到父节点 1 → 把 2 和 3 **全部重新写一遍**",
        ], size=16.8, bullet_color=C.TONES["pink"]["strong"], space_after=14)

    with s.group("s25-r", bounds=Rect(652, 156, 564, 260)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 260, "√", "启发式合并：重儿子黑板直接继承！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 676, by + 12, 516, [
            "先算所有**轻儿子**，算完**擦黑板**（不污染兄弟）",
            "最后算**重儿子 `son[u]`**，算完**保留黑板不擦！**",
            "直接把 `u` 和**轻儿子**的字补抄上去，秒出 `ans[u]`！",
        ], size=16.8, bullet_color=C.TONES["mint"]["strong"], space_after=14)

    with s.group("s25-flow", bounds=Rect(64, 438, 1152, 130)) as g:
        C.add_card_in(g, 64, 438, 1152, 130, tone="white", radius=16, accent_top=C.PRIMARY)
        steps = [
            (92, "① 递归轻儿子", "keep = false (擦)", "slate"),
            (374, "② 递归重儿子", "keep = true (留)", "mint"),
            (656, "③ 补加轻与 u", "skip = son[u]", "sky"),
            (938, "④ 若 !keep 全清", "skip = 0, 归零", "pink"),
        ]
        for i, (sx, ttl, sub, tn) in enumerate(steps):
            C.add_flow_node_in(g, sx, 464, 240, 76, ttl, subtitle=sub, tone=tn, title_size=17.5, sub_size=14.5)
            if i < 3:
                C.add_arrow_in(g, sx + 244, 502, steps[i + 1][0] - 6, 502, color=C.PRIMARY, width=2.6)

    C.add_callout(s, "s25-call", 64, 594, 1152, 58, "牢记这四步节奏：**先轻清 → 后重留 → 补轻与自己 → 不留则全清**！", tone="mint", size=18.5)
    M.save_slide(s, 26, "blackboard")


def _s26_dsu_frame1() -> None:
    s = M.make_slide(27, "05 · 三帧动画 (1/3)", "第 1 帧：先算轻儿子 3（子树 {3,6}），算完立即擦黑板！")
    with s.group("s26-l", bounds=Rect(64, 156, 512, 412)) as g:
        C.add_card_in(g, 64, 156, 512, 412, tone="white", radius=16, accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 84, 172, 472, "正在处理轻儿子 `u = 3` (`keep = false`)", size=17.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        nodes, edges = _dsu_demo_tree(102, 230, 420, 232, tone_override={"1": "slate", "2": "slate", "4": "slate", "5": "slate", "3": "amber", "6": "amber"})
        M.draw_graph(g, nodes, edges, r=22, size=17.0)
        _draw_dsu_labels(g, nodes)
        C.add_rich_text_in(g, 84, 520, 472, "底色=**算法状态**（橙=计算并清空、灰=未处理） · 旁标 `c`=节点颜色", size=14.4, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.18)

    with s.group("s26-r", bounds=Rect(600, 156, 616, 412)) as g:
        C.add_card_in(g, 600, 156, 616, 412, tone="white", radius=16, accent_top=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 624, 174, 568, "① 统计完 {3, 6} 时的黑板 cnt[]：", size=17.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_array_strip_in(
            g, 680, 240, ["1", "0", "1"],
            cell_w=110, cell_h=54, gap=24,
            tones=["amber", "white", "amber"],
            indices=["颜色 1", "颜色 2", "颜色 3"],
            index_size=15.0, val_size=20.0, center_in=(620, 576),
        )
        C.add_rich_text_in(g, 624, 306, 568, "记录答案：`mx = 1`，**`ans[3] = 1 + 3 = 4`**（并列众数！）", size=16.0, bold=True, color=C.TONES["amber"]["text"], align="center", leading=1.0)
        C.add_arrow_in(g, 908, 336, 908, 368, color=C.TONES["pink"]["strong"], width=2.8)
        C.add_rich_text_in(g, 624, 380, 568, "② 因 `keep = false`，调用 `add(3, 1, -1, 0)` 清空：", size=17.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_array_strip_in(
            g, 680, 446, ["0", "0", "0"],
            cell_w=110, cell_h=54, gap=24,
            tones=["pink", "white", "pink"],
            indices=["颜色 1", "颜色 2", "颜色 3"],
            index_size=15.0, val_size=20.0, center_in=(620, 576),
        )
        C.add_rich_text_in(g, 624, 514, 568, "同时重置 **`mx = 0, sum = 0`** —— 黑板擦干净了！", size=15.8, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)

    C.add_callout(s, "s26-call", 64, 594, 1152, 58, "轻儿子算完必须擦黑板，否则它留下的颜色会污染待会儿要算的重儿子！", tone="amber", size=18.0)
    M.save_slide(s, 27, "dsu_frame1")


def _s27_dsu_frame2() -> None:
    s = M.make_slide(28, "05 · 三帧动画 (2/3)", "第 2 帧：再算重儿子 2（子树 {2,4,5}），黑板保留不擦！")
    with s.group("s27-l", bounds=Rect(64, 156, 512, 412)) as g:
        C.add_card_in(g, 64, 156, 512, 412, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 84, 172, 472, "正在处理重儿子 `u = 2` (`keep = true`)", size=17.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        nodes, edges = _dsu_demo_tree(102, 230, 420, 232, tone_override={"1": "slate", "3": "slate", "6": "slate", "2": "mint", "4": "mint", "5": "sky"})
        M.draw_graph(g, nodes, edges, r=22, size=17.0)
        _draw_dsu_labels(g, nodes)
        C.add_rich_text_in(g, 84, 520, 472, "底色=**算法状态**（绿=重子树保留、蓝=补加、灰=未算） · 旁标 `c`=颜色", size=14.2, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.18)

    with s.group("s27-r", bounds=Rect(600, 156, 616, 412)) as g:
        C.add_card_in(g, 600, 156, 616, 412, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 624, 176, 568, "内部过程（递归同样遵循轻清重留）：", size=17.0, bold=True, color=C.TEXT, leading=1.0)
        C.add_bullets_in(g, 628, 212, 560, [
            "轻儿子 `5` (`c=1`) 算完清空 → `ans[5] = 1`",
            "重儿子 `4` (`c=2`) 算完保留 → `cnt[2] = 1, ans[4] = 2`",
            "补加自己 `2` (`c=2`) 与轻儿子 `5` (`c=1`)",
        ], size=16.0, bullet_color=C.TONES["mint"]["strong"], space_after=11)
        C.add_rich_text_in(g, 624, 344, 568, "结算后留在黑板上的 cnt[]：", size=17.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_array_strip_in(
            g, 680, 410, ["1", "2", "0"],
            cell_w=110, cell_h=54, gap=24,
            tones=["sky", "mint", "white"],
            indices=["颜色 1", "颜色 2", "颜色 3"],
            index_size=15.0, val_size=20.0, center_in=(620, 576),
        )
        M.pill_tag(g, 908, 514, 480, 44, "mx = 2, sum = 2 → ans[2] = 2（保留不擦!）", tone="mint", size=16.0)

    C.add_callout(s, "s27-call", 64, 594, 1152, 58, "关键时刻！重儿子 2 算完后 **`cnt = {1, 2, 0}`** 原封不动留在全局数组里，直接交给父亲 1 白嫖！", tone="mint", size=18.0)
    M.save_slide(s, 28, "dsu_frame2")


def _s28_dsu_frame3() -> None:
    s = M.make_slide(29, "05 · 三帧动画 (3/3)", "第 3 帧：根节点 1 白嫖重儿子 2，只补加 {1, 3, 6}！")
    with s.group("s28-l", bounds=Rect(64, 156, 512, 412)) as g:
        C.add_card_in(g, 64, 156, 512, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 84, 172, 472, "正在结算根节点 `u = 1` (`skip = son[1] = 2`)", size=17.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        nodes, edges = _dsu_demo_tree(102, 230, 420, 232, tone_override={"1": "sky", "2": "mint", "4": "mint", "5": "mint", "3": "sky", "6": "sky"})
        M.draw_graph(g, nodes, edges, r=22, size=17.0)
        _draw_dsu_labels(g, nodes)
        C.add_rich_text_in(g, 84, 520, 472, "底色=**算法状态**（绿=跳过不扫、蓝=补加进黑板） · 旁标 `c`=颜色", size=14.2, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.18)

    with s.group("s28-r", bounds=Rect(600, 156, 616, 412)) as g:
        C.add_card_in(g, 600, 156, 616, 412, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 624, 178, 568, "继承重儿子 2 的黑板（零开销）：", size=16.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_array_strip_in(
            g, 680, 236, ["1", "2", "0"],
            cell_w=110, cell_h=48, gap=24,
            tones=["mint", "mint", "white"],
            indices=["颜色 1", "颜色 2", "颜色 3"],
            index_size=14.5, val_size=19.0, center_in=(620, 576),
        )
        C.add_rich_text_in(g, 624, 298, 568, "↓  补加点 `1(c1)`、`3(c1)`、`6(c3)`", size=16.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_array_strip_in(
            g, 680, 368, ["3", "2", "1"],
            cell_w=110, cell_h=54, gap=24,
            tones=["sky", "white", "white"],
            indices=["颜色 1", "颜色 2", "颜色 3"],
            index_size=14.5, val_size=20.0, center_in=(620, 576),
        )
        M.pill_tag(g, 908, 466, 480, 44, "mx = 3, sum = 1 → ans[1] = 1（秒出答案!）", tone="sky", size=16.0)
        C.add_rich_text_in(g, 624, 514, 568, "全程没有任何一棵重儿子子树被重复扫描超过必要次数！", size=14.8, color=C.TEXT_SUB, align="center", leading=1.0)

    C.add_callout(s, "s28-call", 64, 594, 1152, 58, "看懂这 3 帧就彻底悟了！代码里唯一要写对的开关就是 **`skip = son[u]`**！", tone="sky", size=18.5)
    M.save_slide(s, 29, "dsu_frame3")


def _s29_dsu_proof() -> None:
    s = M.make_slide(30, "05 · 复杂度证明", "惊艳证明：每个点最多只会被暴力 add() 扫描 O(log n) 次！")
    with s.group("s29-l", bounds=Rect(64, 154, 536, 416)) as g:
        by = M.card_with_badge(g, 64, 154, 536, 416, "图", "盯着任意一个点 x 往上看！", tone="violet", accent_top=C.TONES["violet"]["strong"])
        nodes, edges = M.hld_tree(98, 224, 420, 276, tone_override={"7": "pink", "4": "pink", "2": "sky", "1": "sky", "5": "slate", "8": "slate", "9": "slate", "3": "slate", "6": "slate"})
        M.draw_graph(g, nodes, edges, r=19, size=15.5)
        M.pill_tag(g, 140, 314, 114, 26, "轻边: +1 次", tone="pink", size=14.0)
        M.pill_tag(g, 214, 214, 118, 28, "重边: +0 次", tone="sky", size=14.0)
        C.add_rich_text_in(g, 84, 526, 496, "`x` 仅在祖先经由**轻边**连向它时，才会被 `add()` 扫描！", size=15.4, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)

    with s.group("s29-r", bounds=Rect(624, 154, 592, 416)) as g:
        by = M.card_with_badge(g, 624, 154, 592, 416, "证", "用重链轻边结论直接秒杀", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 650, by + 4, 540, [
            "从根到任意点 `x` 最多只有 `log_{2} n` 条轻边。",
            "每次被扫描，等价于经过一条轻边祖先的 `add()`。",
        ], size=16.5, bullet_color=C.PRIMARY, space_after=10)
        C.add_card_in(g, 648, 304, 544, 98, tone="violet", radius=14)
        C.add_table_in(
            g, 648, 420, 544, 128,
            headers=["对比项", "DSU on Tree", "线段树合并"],
            rows=[
                ["空间复杂度", "O(n) 极省", "O(n log n)"],
                ["代码长度", "~25 行极稳", "~60 行易错"],
            ],
            col_widths=[168, 188, 188],
            header_size=15.5, cell_size=15.0,
            aligns=["center"] * 3,
            row_tones=["mint", "sky"],
        )

    C.add_formula(
        s, "s29-dsu-f",
        r"\sum_{x=1}^{n} \mathrm{light}(x) \le n \lfloor \log_2 n \rfloor = O(n \log n)",
        658, 316, 524, 74, size=19.2, color=C.TONES["violet"]["text"], align="center",
        preview_text="sum light(x) <= n floor(log2 n) = O(n log n)",
    )
    C.add_callout(s, "s29-call", 64, 594, 1152, 58, "记住适用前提：DSU on Tree 是**离线无修改**子树统计神器（带修改或可持久化请用线段树合并）。", tone="sky", size=18.0)
    M.save_slide(s, 30, "dsu_proof")


def _s30_cf600e_trace() -> None:
    s = M.make_slide(31, "06 · 母题二：CF 600E", "CF 600E 官方小样例手推（4 点树，答案 [3, 2, 2, 1]）")
    with s.group("s30-l", bounds=Rect(64, 156, 500, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 500, 412, "树", "输入树与节点颜色 c[]", tone="sky", accent_top=C.PRIMARY)
        nodes = {
            "1": (314, 260, "1", "sky"),
            "2": (314, 356, "2", "mint"),
            "3": (220, 460, "3", "mint"),
            "4": (408, 460, "4", "sky"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 4.0, None, False),
            ("2", "3", C.PRIMARY, 4.0, None, False),
            ("2", "4", C.CARD_BORDER, 2.4, "5,4", False),
        ]
        M.draw_graph(g, nodes, edges, r=24, size=18.0)
        C.add_rich_text_in(g, 344, 248, 86, "c = 1", size=15.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
        C.add_rich_text_in(g, 344, 344, 86, "c = 2", size=15.5, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
        C.add_rich_text_in(g, 180, 492, 80, "c = 2", size=15.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_rich_text_in(g, 368, 492, 80, "c = 1", size=15.5, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
    with s.group("s30-r", bounds=Rect(588, 156, 628, 412)) as g:
        by = M.card_with_badge(g, 588, 156, 628, 412, "步", "dsu(u, p, keep) 执行轨迹", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_table_in(
            g, 610, by + 12, 584, 260,
            headers=["节点 u", "keep", "保留的数据", "mx / sum (ans[u])"],
            rows=[
                ["4 (轻儿子)", "false", "算完清空", "mx=1, sum=1 → 1"],
                ["3 (重儿子)", "true", "保留 {c2:1}", "mx=1, sum=2 → 2"],
                ["2 (重儿子)", "true", "继承 3 + 加 2,4", "mx=2, sum=2 → 2"],
                ["1 (根)", "true", "继承 2 + 加 1", "c1:2, c2:2 → 1+2=3"],
            ],
            col_widths=[128, 86, 174, 196],
            header_size=17.0, cell_size=16.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["pink", "mint", "sky", "amber"],
        )
        C.add_rich_text_in(g, 610, 502, 584, "输出顺序按节点编号：`ans[1..4] = 3 2 2 1`", size=16.2, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
    C.add_callout(s, "s30-call", 64, 594, 1152, 58, "输出 **`3 2 2 1`**！注意节点 1 中颜色 1 和颜色 2 **并列出现 2 次**，众数颜色和为 `1 + 2 = 3`！", tone="violet", size=18.0)
    M.save_slide(s, 31, "cf600e_trace")


def _s31_cf600e_c1() -> None:
    M.add_code_slide(
        32, "06 · 母题二：CF 600E", "CF 600E 代码 (1/4)：dfs1 求重儿子", "cf600e_c1",
        M.CF600E_CODE, "cf600e.cpp", 9, 22, [11, 18, 19, 20],
        "极简预处理",
        [
            "和重链剖分的 `dfs1` 完全一样！",
            "这里不需要 `dep` 和 `fa`，只需 `siz[]` 与 `son[]`。",
            "务必用 `long long sum` 存颜色编号之和防爆 `int`。",
        ],
        "常见坑点",
        "颜色编号可达 `10^{5}`，若所有颜色各出现 1 次，总和约 `5 × 10^{9}`，**必须用 `ll`！**",
        "DSU on Tree 甚至连 `dfn` 和 `top` 都不需要开，清爽到极致！",
        "sky",
    )


def _s32_cf600e_c2() -> None:
    M.add_code_slide(
        33, "06 · 母题二：CF 600E", "CF 600E 代码 (2/4)：add() 桶计数与众数", "cf600e_c2",
        M.CF600E_CODE, "cf600e.cpp", 23, 35, [25, 28, 30, 31, 34],
        "核心计数与更新",
        [
            "`val = +1` 加入节点，更新全局最大频次 `mx` 与和 `sum`。",
            "`val = -1` 清空，只减 `cnt[col]`，外部统一归零 `mx = sum = 0`。",
            "函数尾循环递归 `v != p && v != skip` 跳过已保留的重儿子！",
        ],
        "致命陷阱",
        "清空时若忘了传 `skip = 0`，重儿子颜色计数会残留在 `cnt[]` 中污染后续兄弟节点！",
        "加时跳过重儿子 **`add(u, p, 1, son[u])`**，清时全清 **`add(u, p, -1, 0)`**！",
        "mint",
    )


def _s33_cf600e_c3a() -> None:
    M.add_code_slide(
        34, "06 · 母题二：CF 600E", "CF 600E 代码 (3/4)：dsu() 先轻后重递归", "cf600e_c3a",
        M.CF600E_CODE, "cf600e.cpp", 44, 54, [49, 51, 53, 54],
        "先轻后重铁律",
        [
            "① 先遍历所有轻儿子：`dsu(v, u, false)`，算完立刻清空黑板。",
            "② 最后再走重儿子：`dsu(son[u], u, true)`，把数据原样留在黑板上！",
        ],
        "顺序千万别反",
        "如果先走了重儿子，后续轻儿子会清空全局 `cnt[]`，直接白嫖失败并退化为 `O(n^{2})`！务必确认 `if (son[u]) dsu(son[u], u, true);` 写在轻儿子循环之后。",
        "牢记：轻儿子传 **`false`**，重儿子传 **`true`**！",
        "violet",
    )


def _s33_cf600e_c3b() -> None:
    M.add_code_slide(
        35, "06 · 母题二：CF 600E", "CF 600E 代码 (4/4)：dsu() 补加、记答与清空", "cf600e_c3b",
        M.CF600E_CODE, "cf600e.cpp", 55, 63, [55, 56, 59, 60, 61],
        "收尾与清零",
        [
            "③ `add(u, p, 1, son[u])` 只补加自己和轻子树，跳过重儿子。",
            "④ 记答案 `ans[u] = sum;`。",
            "⑤ 若 `!keep`，传 `skip = 0` 全清，并把 `mx = 0`、`sum = 0` 归零！",
        ],
        "自测结果",
        "样例 `4 / 1 2 3 4` 精确输出 `10 9 3 4`，`g++-15 -Wall -Wextra -Werror` 零警告通过！",
        "拆成两页后每页仅 9–11 行，DSU on Tree 四步节奏清晰到极致！",
        "violet",
    )


def _s34_var_cf570d() -> None:
    s = M.make_slide(36, "06 · 进阶变体", "变体 1：CF 570D《Tree Requests》回文深度统计")
    with s.group("s34-l", bounds=Rect(64, 156, 576, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 576, 412, "思", "题意与位压缩转化", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 88, by + 6, 528, "每次询问 `(v, h)`：子树 `v` 中深度为 `h` 的所有节点字符，能否重排成**回文串**？", size=16.4, color=C.TEXT, leading=1.35)
        C.add_bullets_in(g, 88, by + 84, 528, [
            "按深度建桶：`mask[d]` 是一个 **26 位二进制整数**。",
            "第 `k` 位为 1 表示字母 `k` 在深度 `d` 出现了**奇数次**！",
            "插入节点 `u` 只需一行：**`mask[dep[u]] ^= (1 << (ch[u] - 'a'));`**",
        ], size=16.2, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_card_in(g, 88, 444, 528, 96, tone="mint", radius=14)

    with s.group("s34-r", bounds=Rect(664, 156, 552, 412)) as g:
        by = M.card_with_badge(g, 664, 156, 552, 412, "例", "mask[] 位状态条演示", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 688, by + 16, 504, "例如子串 `{a, b, a, c, c}` 各字母出现奇偶：", size=16.0, color=C.TEXT_SUB, leading=1.2)
        C.add_array_strip_in(
            g, 704, 286, ["0", "1", "0", "0", "0"],
            cell_w=82, cell_h=54, gap=12,
            tones=["white", "mint", "white", "white", "white"],
            indices=["a (2次)", "b (1次)", "c (2次)", "d (0次)", "e (0次)"],
            index_size=13.5, val_size=20.0, center_in=(680, 520),
        )
        C.add_rich_text_in(g, 688, 360, 504, "只有 1 位是 `1`（`b` 放中间）→ **YES，可构成回文！**", size=16.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_card_in(g, 688, 416, 504, 122, tone="sky", radius=14)
        C.add_rich_text_in(g, 708, 434, 464, "**DSU 撤销超级爽**：因为异或自逆，清空时再次 `mask[dep[u]] ^= bit[u]` 即可！（或者直接置 0！）", size=15.6, color=C.PRIMARY_DARK, align="center", leading=1.35)

    C.add_formula(
        s, "s34-bit-f",
        r"(\mathrm{mask} \;\mathrm{\&}\; (\mathrm{mask} - 1)) = 0",
        104, 456, 496, 72, size=22.0, color=C.TONES["mint"]["text"], align="center",
        preview_text="(mask & (mask - 1)) == 0",
    )
    C.add_callout(s, "s34-call", 64, 594, 1152, 58, "口诀：**回文串等价于「奇数频次字母 `<= 1` 个」**，搭配 `DSU on Tree` 把查询挂在节点上离线秒杀！", tone="mint", size=18.0)
    M.save_slide(s, 36, "var_cf570d")


def _s35_var_more() -> None:
    s = M.make_slide(37, "06 · 进阶变体", "变体 2：颜色种类数 与 树上异或路径对数")
    with s.group("s35-l", bounds=Rect(64, 156, 560, 412)) as g:
        by = M.card_with_badge(g, 64, 156, 560, 412, "1", "子树内不同颜色种类数", tone="sky", accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 88, by + 10, 512, "把 CF 600E 的 `mx / sum` 改成一个 `kind` 计数器即可：", size=16.4, color=C.TEXT_SUB, leading=1.25)
        C.add_flow_node_in(g, 92, 272, 210, 68, "cnt[c] == 0 → 1", subtitle="新颜色出现: kind++", tone="mint", title_size=16.0, sub_size=14.0)
        C.add_arrow_in(g, 306, 306, 366, 306, color=C.PRIMARY, width=2.4)
        C.add_flow_node_in(g, 370, 272, 224, 68, "清空时 cnt[c] == 0", subtitle="直接重置 kind = 0", tone="pink", title_size=16.0, sub_size=14.0)
        C.add_bullets_in(g, 88, 376, 512, [
            "适用题目：统计每棵子树内有多少种颜色 / 多少种质因子。",
            "如果带多次离线查询 `(u, k)`（第 `k` 级祖先），搭配倍增跳转即可（例：CF 208E）。",
        ], size=16.2, bullet_color=C.PRIMARY, space_after=14)

    with s.group("s35-r", bounds=Rect(652, 156, 564, 412)) as g:
        by = M.card_with_badge(g, 652, 156, 564, 412, "2", "树上异或等于 k 的路径对数", tone="violet", accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 676, by + 10, 516, "先预处理每个点到根的前缀异或 `px[u]`：", size=16.4, color=C.TEXT_SUB, leading=1.25)
        C.add_card_in(g, 676, 268, 516, 76, tone="violet", radius=14)
        C.add_bullets_in(g, 676, 376, 516, [
            "固定 `lca = u`：每遍历一个轻儿子子树，**先整棵查 `cnt[px[v] ^ px[u] ^ k]` 累加答案**。",
            "再整棵插入 `cnt[px[v]]++`，保证一对 `(v1, v2)` **绝不会来自同一棵子树**！",
            "最后补上根节点 `u` 自己，清空规则与模板完全一致。",
        ], size=16.0, bullet_color=C.TONES["violet"]["strong"], space_after=12)

    C.add_formula(
        s, "s35-xor-f",
        r"\mathrm{px}[a] \oplus \mathrm{px}[b] \oplus w[\mathrm{lca}] = k",
        696, 278, 476, 56, size=20.0, color=C.TONES["violet"]["text"], align="center",
        preview_text="px[a] ^ px[b] ^ w[lca] = k",
    )
    C.add_callout(s, "s35-call", 64, 594, 1152, 58, "只要学会用 **`add() + query() + clear()`** 抽象问题，DSU on Tree 能轻松横扫 CF 2200–2500！", tone="violet", size=18.0)
    M.save_slide(s, 37, "var_more")


def build_part3() -> None:
    _s24_dsu_pain()
    _s25_blackboard()
    _s26_dsu_frame1()
    _s27_dsu_frame2()
    _s28_dsu_frame3()
    _s29_dsu_proof()
    _s30_cf600e_trace()
    _s31_cf600e_c1()
    _s32_cf600e_c2()
    _s33_cf600e_c3a()
    _s33_cf600e_c3b()
    _s34_var_cf570d()
    _s35_var_more()
