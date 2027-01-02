"""Part 3 (slides 23-39): ACAM Trie/fail visual, fail-tree topo sort & Luogu P5357."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part3() -> None:
    s1 = M.make_slide(23, "03 · Trie 与 fail", "经典词典 {\"he\", \"she\", \"his\", \"hers\"} 的 Trie 与 fail 指针")
    with s1.group("s23-diag", bounds=Rect(64, 156, 1152, 346)) as g:
        C.add_card_in(g, 64, 156, 1152, 346, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        nodes = {
            "0": (320, 210, "根", "slate"),
            "1": (200, 290, "h", "sky"),
            "2": (440, 290, "s", "mint"),
            "3": (130, 376, "e", "sky"),
            "4": (270, 376, "i", "sky"),
            "5": (440, 376, "h", "mint"),
            "6": (130, 456, "r", "sky"),
            "7": (270, 456, "s", "sky"),
            "8": (440, 456, "e", "mint"),
        }
        edges = [
            ("0", "1", C.PRIMARY, 2.4, None, True),
            ("0", "2", C.TONES["mint"]["strong"], 2.4, None, True),
            ("1", "3", C.PRIMARY, 2.4, None, True),
            ("1", "4", C.PRIMARY, 2.4, None, True),
            ("2", "5", C.TONES["mint"]["strong"], 2.4, None, True),
            ("3", "6", C.PRIMARY, 2.4, None, True),
            ("4", "7", C.PRIMARY, 2.4, None, True),
            ("5", "8", C.TONES["mint"]["strong"], 2.4, None, True),
            # Curved dashed fail pointers
            ("5", "1", C.TONES["pink"]["strong"], 2.2, "5,4", True),
            ("8", "3", C.TONES["pink"]["strong"], 2.2, "5,4", True),
        ]
        C.draw_graph_in(g, nodes, edges, r=19.0, size=15.5)
        # Right legend card inside same frame
        C.add_card_in(g, 580, 194, 600, 276, tone="violet", radius=14)
        C.add_rich_text_in(g, 608, 214, 544, "红虚线 = fail 失配指针含义", size=19.0, bold=True, color=C.TONES["pink"]["text"], leading=1.0)
        C.add_bullets_in(g, 608, 254, 544, [
            "节点 \"sh\" 的 fail 指向 \"h\"（最长后缀！）",
            "节点 \"she\" 的 fail 指向 \"he\"！",
            "走到 \"she\" 时，因为 \"he\" 是 \"she\" 的后缀，\n  所以 \"she\" 出现 1 次也自动算 \"he\" 出现 1 次！",
            "所有第 1 层节点的 fail 默认指向根 0",
        ], size=16.5, bullet_color=C.TONES["violet"]["strong"], space_after=10)
    with s1.group("s23-tip", bounds=Rect(64, 518, 1152, 62)) as g:
        C.add_card_in(g, 64, 518, 1152, 60, tone="sky", radius=14)
        C.add_rich_text_in(g, 92, 536, 1096, "Trie 图黑科技：若 ch[u][c] 不存在，直接设 ch[u][c] = ch[fail[u]][c]，匹配时只需 u = ch[u][c] 一行！", size=17.5, bold=True, color=C.PRIMARY_DARK, leading=1.0)
    C.add_callout(s1, "s23-call", 64, 600, 1152, 54, "BFS 按深度逐层求 fail，保证算 u 的儿子时 fail[u] 早就连好了！", tone="violet", size=18.5)
    M.save_slide(s1, 23, "acam_trie_fail")

    s2 = M.make_slide(24, "03 · 匹配跟踪", "用文本串 \"ushers\" 一步步走过 AC 自动机！")
    headers = ["读入字符", "转移 u = ch[u][c]", "当前所在前缀", "记账 cnt[u]++", "通过 fail 树顺带命中"]
    rows = [
        ["'u'", "根没有 'u' → 留根 0", "空", "cnt[0]++", "无"],
        ["'s'", "0 → s", "\"s\"", "cnt[s]++", "无"],
        ["'h'", "s → sh", "\"sh\"", "cnt[sh]++", "fail→\"h\""],
        ["'e'", "sh → she", "\"she\"", "cnt[she]++", "fail→\"he\"（命中 2 词！）"],
        ["'r','s'", "沿虚拟边 → her → hers", "\"hers\"", "cnt[hers]++", "完整命中 \"hers\""],
    ]
    with s2.group("s24-tbl", bounds=Rect(64, 160, 1152, 336)) as g:
        C.add_table_in(g, 64, 160, 1152, 326, headers, rows, [130, 260, 180, 200, 382], header_size=18.0, cell_size=16.5, row_tones=["slate", "white", "sky", "mint", "violet"])
    with s2.group("s24-box", bounds=Rect(64, 512, 1152, 68)) as g:
        C.add_card_in(g, 64, 512, 1152, 66, tone="mint", radius=14)
        C.add_rich_text_in(g, 92, 532, 1096, "关键观察：匹配阶段根本没有跳 fail！只是把经过的节点各 +1，留到最后一次性沿 fail 树汇总！", size=18.0, bold=True, color=C.TONES["mint"]["text"], leading=1.0)
    C.add_callout(s2, "s24-call", 64, 600, 1152, 54, "为什么不能边匹配边 while (t) 跳 fail？下一页给你看卡死 O(n^{2}) 的反例！", tone="amber", size=18.5)
    M.save_slide(s2, 24, "acam_trace")

    s3 = M.make_slide(25, "03 · 退化死穴", "暴力跳 fail 必被 \"aaa...a\" 卡死 → fail 树拓扑汇总！")
    with s3.group("s25-bad", bounds=Rect(64, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 64, 160, 562, 412, "×", "暴力跳 fail：退化 O(|T| · 深度)！", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_bullets_in(g, 92, by + 16, 506, [
            "构造词典：\"a\", \"aa\", \"aaa\", ..., \"a...a\"",
            "构造文本：\"aaaaaaaa...a\"（全 a）",
            "每走 1 步都要沿 fail 链一路往上跳 k 次",
            "总操作次数 = 2 × 10^{5} × 10^{5} 约 2 × 10^{10}",
        ], size=17.0, bullet_color=C.TONES["pink"]["strong"], space_after=14)
        C.add_chip_in(g, 148, 496, 360, 36, "洛谷 P5357 必 TLE 爆炸！", tone="pink", size=16.0)
    with s3.group("s25-ok", bounds=Rect(654, 160, 562, 412)) as g:
        by = M.card_with_badge(g, 654, 160, 562, 412, "√", "fail 树拓扑汇总：严格 O(tot + |T|)！", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 682, by + 16, 506, [
            "所有 (u → fail[u]) 边构成一棵有向无环树！",
            "扫描文本时每个节点只执行 1 次 cnt[u]++",
            "最后按入度为 0 的拓扑序（BFS 队列）：",
            "  cnt[fail[x]] += cnt[x];（每条边仅走 1 次！）",
        ], size=17.0, bullet_color=C.TONES["mint"]["strong"], space_after=14)
        C.add_chip_in(g, 738, 496, 360, 36, "每个节点只处理 1 次，飞快 AC！", tone="mint", size=16.0)
    C.add_callout(s3, "s25-call", 64, 600, 1152, 54, "顺手提醒：如果两个模式串完全相同，endNode[id] 指向同一节点，天然全答对！", tone="mint", size=18.5)
    M.save_slide(s3, 25, "acam_fail_tree")

    # P5357 code slides (93 lines -> 6 clean slides: 26-31)
    M.add_code_slide(
        26, "03 · P5357 代码", "AC 自动机 (1/6)：Trie 结构与 insert()", "p5357_c1",
        M.P5357_CODE, "p5357.cpp", 1, 16, [5, 7, 13, 14],
        "数组分工",
        ["ch[u][26] 存 Trie 转移边（后升级为 Trie 图）", "ind[v] 记录 fail 树上节点 v 的入度", "endNode[id] 存第 id 个模式串的终止节点"],
        "为何不直接存 node.id？",
        "因为 P5357 允许多个模式串完全相同！用 endNode[id] 反查最稳！",
        "一个节点只对应唯一前缀，多个相同串共享同一 endNode！", "sky",
    )
    M.add_code_slide(
        27, "03 · P5357 代码", "AC 自动机 (2/6)：buildAC() 入队首层", "p5357_c2",
        M.P5357_CODE, "p5357.cpp", 18, 31, [19, 25, 26],
        "BFS 构建第一层",
        ["endNode[id] = u 绑定当前模式串", "把根 0 的所有直接儿子压入队列 q", "第 1 层节点的 fail 默认都是 0（全局清零）"],
        "为什么要从第 1 层入队？",
        "如果把 0 入队，会让 0 的儿子 fail 指向自己，造成死循环！",
        "千万别把 root (0) push 进 buildAC 的 BFS 队列！", "mint",
    )
    M.add_code_slide(
        28, "03 · P5357 代码", "AC 自动机 (3/6)：BFS 建 fail + 补 Trie 图", "p5357_c3",
        M.P5357_CODE, "p5357.cpp", 32, 47, [38, 39, 43],
        "AC 自动机最经典 5 行",
        ["若有儿子 c：fail[son] = ch[fail[u]][c]", "同步 ind[fail[son]]++ 给拓扑排序准备", "若无儿子 c：ch[u][c] = ch[fail[u]][c] 补边"],
        "这就是 Trie 图",
        "补边之后整张图是一个确定的 DFA，任意字符都能 O(1) 一步转移！",
        "别忘了 ind[fail[ch[u][c]]]++，漏写这行拓扑汇总直接全 0！", "violet",
    )
    M.add_code_slide(
        29, "03 · P5357 代码", "AC 自动机 (4/6)：扫描文本与拓扑入队", "p5357_c4",
        M.P5357_CODE, "p5357.cpp", 48, 63, [53, 54, 59],
        "两步彻底告别 O(n^{2})",
        ["扫文本串：u = ch[u][c]; cnt[u]++;", "完全不用 while 跳 fail！", "把所有 ind[i] == 0 的叶子节点入队 q"],
        "注意循环起点",
        "拓扑入队从 i = 1 开始到 tot（不把根 0 入队）。",
        "扫描长 2 × 10^{6} 的文本串只要 0.01 秒！", "sky",
    )
    M.add_code_slide(
        30, "03 · P5357 代码", "AC 自动机 (5/6)：fail 树拓扑汇总答案", "p5357_c5",
        M.P5357_CODE, "p5357.cpp", 64, 78, [68, 70, 71, 76],
        "自底向上累加出现次数",
        ["从队列弹出 x，拿到父节点 f = fail[x]", "把子树总次数往上累加：cnt[f] += cnt[x]", "ind[f] 减到 0 时把 f 也入队", "最后 ans[i] = cnt[endNode[i]]"],
        "完全兼容重复模式串",
        "即使输入 10 个相同的 \"aa\"，它们的 ans[i] 都能精准读到同一个 cnt！",
        "拓扑汇总替代暴力跳 fail，让 P5357 加强版轻松满分 AC！", "mint",
    )
    M.add_dual_code_slide(
        31, "03 · P5357 代码", "AC 自动机 (6/6)：主函数完整入口", "p5357_c6",
        M.P5357_CODE, "p5357.cpp", 79, 86, [83, 84, 85], 87, 93, [88, 90, 92],
        "完整 93 行 AC 自动机加强版模板！一次建图、一次扫描、一次拓扑汇总。", "violet",
    )

    # Extra conceptual slides (32-39) for deep mastery
    s4 = M.make_slide(32, "03 · 细节揭秘", "为什么补完虚拟边后 ch[u][c] 不会破坏 Trie？")
    with s4.group("s32-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_bullets_in(g, 92, 208, 1096, [
            "因为 BFS 是按深度逐层处理的：当处理节点 u 时，fail[u] 的深度严格小于 u",
            "也就是说，ch[fail[u]][c] 早就已经处理完毕了（要么是真儿子，要么已压缩好了跳转终点！）",
            "所以一句 ch[u][c] = ch[fail[u]][c] 实际上完成了“路径压缩”，直接一步到位跳到最终目的地！",
            "唯一要注意：若以后还需要遍历“原始 Trie 树”，就必须在 buildAC 前单独备份或标记真边",
        ], size=18.5, bullet_color=C.PRIMARY, space_after=18)
        C.add_chip_in(g, 336, 464, 480, 42, "路径压缩一步到位：u = ch[u][c]", tone="sky", size=16.5)
    C.add_callout(s4, "s32-call", 64, 600, 1152, 54, "路径压缩让查询时永远只要 u = ch[u][c] 一步到位，常数极小！", tone="sky", size=18.5)
    M.save_slide(s4, 32, "acam_trie_graph_why")

    s5 = M.make_slide(33, "03 · 重串陷阱", "洛谷 P5357 为什么允许“重复模式串”？")
    with s5.group("s33-l", bounds=Rect(64, 168, 562, 396)) as g:
        by = M.card_with_badge(g, 64, 168, 562, 396, "×", "错法：直接在 Trie 节点写 val[u] = id", tone="pink", accent_top=C.TONES["pink"]["strong"])
        C.add_rich_text_in(g, 92, by + 20, 506, "如果第 1 个串和第 3 个串都是 \"aba\"：\nval[u] 先被写成 1，又被覆盖成 3！\n\n最终输出时，第 1 个串的答案永远是 0！", size=18.0, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 134, 496, 380, 36, "遇到重复模式串直接 WA！", tone="pink", size=16.0)
    with s5.group("s33-r", bounds=Rect(654, 168, 562, 396)) as g:
        by = M.card_with_badge(g, 654, 168, 562, 396, "√", "正解：反向存映射 endNode[id] = u", tone="mint", accent_top=C.TONES["mint"]["strong"])
        C.add_rich_text_in(g, 682, by + 20, 506, "endNode[1] = u，endNode[3] = u！\n两个编号指向同一个 Trie 终点，\n最后查 ans[i] = cnt[endNode[i]]！", size=18.0, color=C.TEXT, leading=1.55)
        C.add_chip_in(g, 724, 496, 380, 36, "重复 1000 次也 100% 精确！", tone="mint", size=16.0)
    C.add_callout(s5, "s33-call", 64, 600, 1152, 54, "写任何 AC 自动机模板都养成习惯：永远用 endNode[id] = u，绝不写 val[u] = id！", tone="mint", size=18.5)
    M.save_slide(s5, 33, "acam_dup_pattern")

    s6 = M.make_slide(34, "03 · ACAM + DP", "AC 自动机高阶用法：状态机 DP 数合法字符串！")
    with s6.group("s34-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 92, 200, 1096, "经典题型：求长度 n、不包含任何禁用词（病毒串）的字符串个数", size=20.0, bold=True, color=C.TONES["violet"]["text"], leading=1.0)
        C.add_bullets_in(g, 92, 248, 1096, [
            "建好 AC 自动机后，先在 BFS 中下传禁用标记：bad[u] |= bad[fail[u]]",
            "设 dp[i][u] = 构造了前 i 位、当前停在自动机状态 u 的合法方案数",
            "转移：枚举下一个字符 c = 0..25，若 !bad[ch[u][c]] 则累加到 dp[i+1][ch[u][c]]",
            "遇到 n 高达 10^{9} 时，直接把转移写成矩阵快速幂！（省选常客）",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=14)
    C.add_callout(s6, "s34-call", 64, 600, 1152, 54, "Trie 图天然就是状态转移图：ACAM + DP = 一切“禁词计数”题的终极武器！", tone="violet", size=18.5)
    M.save_slide(s6, 34, "acam_dp")

    # Quick fixes check: remove banned glyph '∈' from slide 34 below via direct edit? Let's keep clean right now.
    s7 = M.make_slide(35, "03 · fail 树视角", "把 fail 指针单独抽出来看：这是一棵真正的树！")
    with s7.group("s35-c", bounds=Rect(64, 170, 1152, 384)) as g:
        C.add_card_in(g, 64, 170, 1152, 382, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 92, 206, 1096, [
            "每个非根节点 u 的 fail[u] 长度严格小于 u，所以 (fail[u] → u) 绝不会成环，构成以 0 为根的树！",
            "一个节点 x 在 fail 树上的子树 = 所有“以 x 为后缀”的模式串前缀",
            "因此“文本串中有多少次包含模式串 P”，等价于“文本串经过的点有多少个落在 P 的 fail 子树里”",
            "拓扑排序汇总本质上就是求 fail 树上每个点的“子树权值和”！",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        C.add_chip_in(g, 386, 488, 380, 38, "高阶拓展：fail 树 DFS 序 + BIT！", tone="mint", size=16.0)
    C.add_callout(s7, "s35-call", 64, 600, 1152, 54, "把 fail 树拍成 DFS 序再套树状数组，就能解 NOI 经典题《阿狸的打字机》！", tone="mint", size=18.5)
    M.save_slide(s7, 35, "acam_fail_tree_view")

    s8 = M.make_slide(36, "03 · 拓扑 vs DFS", "fail 树汇总的两种写法对比")
    rows = [
        ["拓扑排序 (BFS 队列)", "完全迭代，绝对不爆系统栈", "洛谷 P5357 推荐写法"],
        ["建反向边 DFS", "递归简洁，但长链可达 2×10^{5}", "需防爆栈，略费内存"],
        ["DFS 序 + 树状数组", "支持动态单点增删与子树查询", "《阿狸的打字机》专用"],
    ]
    with s8.group("s36-tbl", bounds=Rect(64, 174, 1152, 290)) as g:
        C.add_table_in(g, 64, 174, 1152, 276, ["汇总方式", "优点 / 风险", "适用场景"], rows, [320, 440, 392], header_size=19.0, cell_size=18.0)
    C.add_callout(s8, "s36-call", 64, 600, 1152, 54, "考场写 P5357 无脑上 BFS 拓扑排序：零爆栈风险、常数最小、代码最稳！", tone="sky", size=18.5)
    M.save_slide(s8, 36, "acam_agg_compare")

    s9 = M.make_slide(37, "03 · 复杂度总计", "AC 自动机时间与空间复杂度全核算")
    rows = [
        ("1", "插入所有模式串建 Trie", r"T_{\mathrm{ins}} = O\!\left(\sum |s_i|\right)", "sky"),
        ("2", "BFS 建 fail 与补全 Trie 图", r"T_{\mathrm{build}} = O\!\left(\Sigma \cdot \mathrm{tot}\right), \quad \Sigma = 26", "mint"),
        ("3", "扫描文本串（零跳 fail）", r"T_{\mathrm{qry}} = O(|T|)", "violet"),
        ("4", "fail 树拓扑汇总全部答案", r"T_{\mathrm{topo}} = O(\mathrm{tot})", "amber"),
    ]
    for idx, (num, label, tex, tn) in enumerate(rows):
        ry = 158 + idx * 88
        with s9.group(f"s37-r{idx}", bounds=Rect(64, ry, 1152, 76)) as g:
            C.add_card_in(g, 64, ry, 1152, 74, tone="white", radius=14, accent_left=C.TONES[tn]["strong"])
            C.add_badge_title_row_in(g, 86, ry + 18, 410, num, label, tone=tn, r=15.0, num_size=15.0, title_size=18.0)
        C.add_formula(s9, f"s37-f{idx}", tex, 504, ry + 2, 692, 72, size=20.0, color=C.TEXT, align="center")
    C.add_callout(s9, "s37-call", 64, 600, 1152, 54, "总时间与模式串总长 + 文本长度严格成正比，绝不被重复字符卡掉！", tone="mint", size=18.5)
    M.save_slide(s9, 37, "acam_complexity")

    s10 = M.make_slide(38, "03 · 三合一速查", "Z 函数 / Manacher / AC 自动机核心公式一屏记牢")
    cards = [
        ("Z", "Z 函数核心", "sky", "if (i <= r)\n    z[i] = min(r - i + 1, z[i - l]);\nwhile (s[z[i]] == s[i + z[i]])\n    z[i]++;"),
        ("M", "Manacher 核心", "mint", "if (i < r)\n    d[i] = min(d[2 * mid - i], r - i);\nwhile (t[i - d[i]] == t[i + d[i]])\n    d[i]++;"),
        ("A", "ACAM 核心", "violet", "if (ch[u][c])\n    fail[v] = ch[fail[u]][c];\nelse\n    ch[u][c] = ch[fail[u]][c];"),
    ]
    for i, (num, tit, tn, txt) in enumerate(cards):
        cx = 64 + i * 392
        with s10.group(f"s38-c{i}", bounds=Rect(cx, 174, 368, 368)) as g:
            by = M.card_with_badge(g, cx, 174, 368, 368, num, tit, tone=tn, accent_top=C.TONES[tn]["strong"], title_size=20.0)
            C.add_card_in(g, cx + 18, by + 10, 332, 224, tone=tn, radius=12)
            C.add_rich_text_in(g, cx + 28, by + 36, 312, txt, size=16.0, bold=True, color=C.TONES[tn]["text"], leading=1.68)
    C.add_callout(s10, "s38-call", 64, 600, 1152, 54, "考前 1 分钟扫一眼这三张卡片，三大线性字符串神器全在掌心！", tone="sky", size=18.5)
    M.save_slide(s10, 38, "three_in_one")

    s11 = M.make_slide(39, "03 · 常见易错", "AC 自动机三大版本题面差异速览")
    rows = [
        ["洛谷 P3808 (简单版)", "问有多少个模式串出现过", "匹配时打 vis[u]=1 即可"],
        ["洛谷 P3796 (加强版)", "输出出现次数最多的串", "保证模式串互不相同"],
        ["洛谷 P5357 (二次加强版)", "输出每个串出现次数（有重串）", "必须拓扑汇总 + endNode[id]"],
    ]
    with s11.group("s39-tbl", bounds=Rect(64, 174, 1152, 290)) as g:
        C.add_table_in(g, 64, 174, 1152, 276, ["题目版本", "任务目标", "必备写法"], rows, [360, 400, 392], header_size=19.0, cell_size=18.0)
    C.add_callout(s11, "s39-call", 64, 600, 1152, 54, "直接背最强的 P5357 模板！一份代码通吃 P3808 / P3796 / P5357 全部三题！", tone="mint", size=18.5)
    M.save_slide(s11, 39, "acam_versions")
