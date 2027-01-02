"""Part 4 (slides 39-47): Edge D&C ternarization, comparison, pitfalls & summary."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def _s39_to_s42_edge_dc() -> None:
    s1 = M.make_slide(39, "04 · 边分治直觉", "为什么“边分治”有时比点分治更好用？")
    with s1.group("s39-main", bounds=Rect(64, 166, 1152, 392)) as g:
        by = M.card_with_badge(g, 64, 166, 562, 390, "1", "点分治：一刀切出“很多棵”子树", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, by + 12, 506, [
            "删掉一个重心点，可能分裂出上千棵子树",
            "无法简单做“左右两半二元合并”",
            "合并多棵子树时必须逐棵处理或套容斥",
            "适用：桶匹配、排序双指针、动态邻域",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=14)
        C.add_chip_in(g, 134, 480, 380, 42, "多路分支 → 适合存在/计数/邻域", tone="sky", size=16.0)
        by = M.card_with_badge(g, 654, 166, 562, 390, "2", "边分治：一刀永远切出“恰好两半”！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 682, by + 12, 506, [
            "删掉一条中心边，树永远分成 L 和 R 两个连通块！",
            "类似序列归并，能轻松套凸包/虚树/FFT 合并",
            "只要保证“每次至少切出 1/3”，树高严格 O(log n)",
            "代价：必须先对原树做“三度化”加虚点",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 724, 480, 380, 42, "二元合并 → 适合复杂函数叠加", tone="mint", size=16.0)
    C.add_callout(s1, "s39-call", 64, 600, 1152, 54, "问题来了：在菊花图上，任意删一条边都只能切出 1 个点 —— 怎么办？", tone="amber", size=18.5)
    M.save_slide(s1, 39, "edge_dc_why")

    s2 = M.make_slide(40, "04 · 三度化救星", "菊花图死穴 → 加 0 权虚点“三度化”！")
    with s2.group("s40-l", bounds=Rect(64, 160, 562, 412)) as g:
        M.card_with_badge(g, 64, 160, 562, 412, "×", "原菊花图：边分治直接退化 O(n^{2})", tone="pink", accent_top=C.TONES["pink"]["strong"])
        star_n = {"0": (345, 290, "根", "pink"), "1": (160, 410, "1", "slate"), "2": (280, 410, "2", "slate"), "3": (410, 410, "3", "slate"), "4": (530, 410, "4", "slate")}
        star_e = [("0", str(i), C.TONES["pink"]["strong"], 2.4, None, False) for i in range(1, 5)]
        C.draw_graph_in(g, star_n, star_e, r=20.0, size=15.0)
        C.add_rich_text_in(g, 92, 466, 506, "度数 = n-1，任意割一条边都是 (1, n-1) 极端失衡！", size=16.5, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.35)
    with s2.group("s40-r", bounds=Rect(654, 160, 562, 412)) as g:
        M.card_with_badge(g, 654, 160, 562, 412, "√", "三度化：插入 0 权虚点，度数全 <= 3", tone="mint", accent_top=C.TONES["mint"]["strong"])
        tri_n = {
            "0": (935, 240, "根", "mint"),
            "v": (1060, 320, "虚", "amber"),
            "1": (810, 320, "1", "sky"),
            "2": (750, 414, "2", "sky"),
            "3": (990, 414, "3", "sky"),
            "4": (1130, 414, "4", "sky"),
        }
        tri_e = [
            ("0", "1", C.PRIMARY, 2.4, None, False),
            ("0", "2", C.PRIMARY, 2.4, None, False),
            ("0", "v", C.TONES["amber"]["strong"], 2.6, "5,4", False),
            ("v", "3", C.PRIMARY, 2.4, None, False),
            ("v", "4", C.PRIMARY, 2.4, None, False),
        ]
        C.draw_graph_in(g, tri_n, tri_e, r=19.0, size=15.0)
        C.add_rich_text_in(g, 682, 466, 506, "虚边权 = 0 不改原节点距离，\n节点总数最多翻倍（<= 2n）！", size=16.5, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.35)
    C.add_callout(s2, "s40-call", 64, 600, 1152, 54, "数学保证：度数 <= 3 的树上必有一条中心边，把点数切成 [1/3, 2/3]！", tone="mint", size=18.5)
    M.save_slide(s2, 40, "edge_dc_ternarize")

    s3 = M.make_slide(41, "04 · 平衡证明", "为什么度数 <= 3 的树总能切出 [1/3, 2/3]？")
    rows = [
        ("1", "找最大子树 <= n/2 的重心点 rt", r"\mathrm{mx}[\mathrm{rt}] \le \frac{n}{2}", "sky"),
        ("2", "rt 至多有 3 个邻居，必有一个最大", r"\mathrm{sz}_1 + \mathrm{sz}_2 + \mathrm{sz}_3 = n - 1", "mint"),
        ("3", "抽屉原理：最大邻子树 >= (n-1)/3", r"\frac{n - 1}{3} \le \max(\mathrm{sz}_i) \le \frac{n}{2}", "violet"),
        ("4", "按 2/3 缩减，边分治层数稳控 log", r"\mathrm{depth} \le \log_{3/2}(2n) = O(\log n)", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s3.group(f"s41-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 420, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s3, f"s41-f{idx}", tex, 514, ry + 4, 682, 66, size=22.0, color=C.TEXT, align="center")
    C.add_callout(s3, "s41-call", 64, 600, 1152, 54, "虽然边分治写起来略繁琐，但在“每次只合并两半”的题上它是唯一王者！", tone="sky", size=18.5)
    M.save_slide(s3, 41, "edge_dc_proof")

    s4 = M.make_slide(42, "04 · 横向选型", "树上四大离线/分治兵器横向选型表")
    rows = [
        ["静态点分治", "路径存在 / 计数", "O(n log n ~ log^{2} n)", "离线，不可改权"],
        ["动态点分树", "在线改权 + 邻域查", "O(log^{2} n) / 次", "在线，可挂载 BIT/堆"],
        ["边分治（三度化）", "需两半二元合并", "O(n log n ~ log^{2} n)", "虚点压度 <= 3"],
        ["DSU on Tree", "子树离线颜色统计", "O(n log n)", "代码最短，仅限子树"],
    ]
    with s4.group("s42-tbl", bounds=Rect(64, 166, 1152, 330)) as g:
        C.add_table_in(g, 64, 166, 1152, 316, ["算法", "典型问题", "复杂度", "最大特点"], rows, [260, 292, 300, 300], header_size=19.0, cell_size=17.5)
    C.add_callout(s4, "s42-call", 64, 600, 1152, 54, "只查子树用 DSU on Tree；查静态路径用点分治；查动态邻域用点分树！", tone="mint", size=18.5)
    M.save_slide(s4, 42, "tree_dc_compare")


def _s43_s44_pitfalls() -> None:
    s1 = M.make_slide(43, "04 · 避坑清单", "树分治高频陷阱 (1/2)：重心与清空")
    p1 = [
        ("1", "totSz 错写成全局 n", "进入子树忘记更新 totSz", "上方大小虚高退化 O(n^{2})", "totSz = siz[v]; rt = 0;", "递归前必设三连"),
        ("2", "桶数组每次 memset", "Maxk = 10^{7} 反复清零", "总耗时直接 TLE 爆炸", "用 rec[] 精准还原 false", "只清碰过的下标"),
    ]
    with s1.group("s43-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p1):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s1, "s43-call", 64, 600, 1152, 54, "点分治超时 90% 只有两个原因：totSz 没更新，或者 memset 了大桶！", tone="amber", size=18.5)
    M.save_slide(s1, 43, "pitfalls_1")

    s2 = M.make_slide(44, "04 · 避坑清单", "树分治高频陷阱 (2/2)：点分树细节")
    p2 = [
        ("3", "点分树用倍增算距离", "每跳一步再跑 log n LCA", "单次询问变 O(log^{3} n)", "欧拉序 ST 表 O(1) 求距", "点分树绝配 ST 表"),
        ("4", "BIT 截断写反返回 0", "ask(x > sz) 直接 return 0", "k 超过深度时整棵丢失", "if (x > sz) x = sz;", "超深度 = 查全子树"),
    ]
    with s2.group("s44-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p2):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s2, "s44-call", 64, 600, 1152, 54, "震波还别忘：distances 从 0 开始，BIT 内部统一 x++ 避免死循环！", tone="pink", size=18.5)
    M.save_slide(s2, 44, "pitfalls_2")


def _s45_to_s47_end() -> None:
    s1 = M.make_slide(45, "04 · IOI 视野", "高阶启发：IOI 2024《Tree》与树分治思维")
    with s1.group("s45-c", bounds=Rect(64, 166, 1152, 404)) as g:
        C.add_card_in(g, 64, 166, 1152, 400, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 92, 200, 1096, [
            "树上难题往往不是直接背模板，而是“按某种平衡方式把树拆成独立子问题”",
            "点分治 / 边分治教会我们：只要保证每次切完规模乘以常数 c < 1，递归树高必为 O(log n)",
            "点分树教会我们：把静态分治的递归轨迹“物化”成一棵新树，就能优雅支持在线修改！",
            "拓展练习：尝试用点分治 + 树状数组解决“边权带限制”的树上路径统计题",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=20)
        C.add_card_in(g, 92, 448, 1096, 86, tone="violet", radius=12)
        C.add_rich_text_in(g, 116, 476, 1048, "核心迁移：无论是序列归并、CDQ 分治还是树上点分治，本质都是“用 O(log n) 层递归换取全局解耦”！", size=18.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
    C.add_callout(s1, "s45-call", 64, 600, 1152, 54, "掌握了“切重心”与“物化分治树”，你就拿到了省选/NOI 树上难题的万能钥匙！", tone="violet", size=18.5)
    M.save_slide(s1, 45, "ioi_perspective")

    s2 = M.make_slide(46, "04 · 课后题单", "树分治三连必刷题单")
    rows = [
        ["入门", "洛谷 P3806《【模板】点分治 1》", "逐子树桶匹配 + rec 清零"],
        ["进阶", "洛谷 P4178《Tree》", "容斥减同子树 + 排序双指针"],
        ["省选模板", "洛谷 P6329《【模板】点分树 | 震波》", "欧拉序 ST 表 + 双动态 BIT"],
    ]
    with s2.group("s46-tbl", bounds=Rect(64, 174, 1152, 290)) as g:
        C.add_table_in(g, 64, 174, 1152, 276, ["难度", "题目", "核心训练点"], rows, [180, 480, 492], header_size=19.0, cell_size=18.5)
    C.add_callout(s2, "s46-call", 64, 600, 1152, 54, "先写熟 P4178（仅 95 行），再挑战 P3806，最后拿下 P6329 震波！", tone="mint", size=18.5)
    M.save_slide(s2, 46, "practice_list")

    s3 = M.make_slide(47, "04 · 本讲总结", "第 58 讲核心收获与下一讲预告")
    cards = [
        ("1", "树的重心与层数", "sky", ["删重心后最大连通块 <= totSz / 2", "总层数 <= ceil(log2 n)，访问总数 O(n log n)", "每次递归必设 totSz = siz[v]; rt = 0;"]),
        ("2", "静态点分治", "mint", ["桶匹配 (P3806)：先查旧桶再入新桶 + rec", "容斥法 (P4178)：calc(u,0) - sum calc(v,w)", "vis[u] = 1 必须在递归子块前设置"]),
        ("3", "动态点分树", "violet", ["原树算距离 (ST 表 O(1))，点分树跳祖先", "双动态 BIT：T1 存自己子树，T2 扣父重算", "距离下标统一 x++，超界截断 x = sz"]),
        ("4", "下一讲：第 59 讲预告", "amber", ["扩展 KMP（Z 函数）、Manacher 与 AC 自动机", "用“最右边界盒”把字符串匹配全压到 O(n)！", "AC 自动机 fail 树拓扑汇总彻底告别 O(n^{2})"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s3.group(f"s47-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
    C.add_callout(s3, "s47-call", 64, 600, 1152, 54, "恭喜拿下树分治三大法宝！下一讲我们回到线性字符串世界，追求极致 O(n)！", tone="sky", size=18.5)
    M.save_slide(s3, 47, "summary")


def build_part4() -> None:
    _s39_to_s42_edge_dc()
    _s43_s44_pitfalls()
    _s45_to_s47_end()
