"""Part 2 (slides 17-24): P4151 max XOR path on graph."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part2() -> None:
    s1 = M.make_slide(17, "02 · 母题 P4151", "图解：去回走同一条引线边，异或自动抵消！")
    with s1.group("s17-diag", bounds=Rect(64, 158, 1152, 300)) as g:
        C.add_card_in(g, 64, 158, 1152, 300, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        nodes = {
            "1": (180, 300, "1", "sky"),
            "2": (430, 300, "2", "sky"),
            "3": (680, 300, "3", "sky"),
            "4": (430, 198, "4", "amber"),
            "5": (560, 198, "5", "amber"),
            "n": (980, 300, "n", "mint"),
        }
        edges = [
            ("1", "2", C.PRIMARY, 3.0, None, True),
            ("2", "3", C.PRIMARY, 3.0, None, True),
            ("3", "n", C.PRIMARY, 3.0, None, True),
            ("2", "4", C.TONES["amber"]["strong"], 2.4, "5,4", False),
            ("4", "5", C.TONES["violet"]["strong"], 2.8, None, False),
            ("5", "2", C.TONES["violet"]["strong"], 2.8, None, False),
        ]
        C.draw_graph_in(g, nodes, edges, r=22.0, size=17.0)
        C.add_chip_in(g, 770, 190, 380, 36, "虚线引线走 2 遍：w ^ w = 0 抵消！", tone="amber", size=15.0)
        C.add_chip_in(g, 770, 240, 380, 36, "净赚紫环 XOR 权值：免费塞进线性基", tone="violet", size=15.0)
        C.add_rich_text_in(g, 92, 396, 1096, "所以只要随便挑 1 条 1 → n 路径作为初值 ans = dis[n]，再把所有环扔进线性基求最大异或和！", size=18.0, bold=True, color=C.TEXT_SUB, align="center", leading=1.0)
    C.add_formula(s1, "s17-f1", r"\mathrm{ans} = \max_{S \subseteq \mathrm{Cycles}} \left( \mathrm{dis}[n] \oplus \bigoplus_{C \in S} w(C) \right)", 64, 476, 1152, 98, size=24.0, color=C.TEXT)
    C.add_callout(s1, "s17-call", 64, 600, 1152, 54, "不需要枚举指数个环！所有环的异或线性空间都可以由 DFS 树回边环张成！", tone="mint", size=18.5)
    M.save_slide(s1, 17, "p4151_visual")

    s2 = M.make_slide(18, "02 · 回边提环", "DFS 树遇到已访问点 e.to，一个公式提取环权值！")
    with s2.group("s18-c", bounds=Rect(64, 170, 1152, 390)) as g:
        C.add_card_in(g, 64, 170, 1152, 388, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_rich_text_in(g, 92, 206, 1096, "if (!vis[e.to])  dfs(e.to, cur ^ e.w);", size=21.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_rich_text_in(g, 92, 250, 1096, "else  insert(cur ^ e.w ^ dis[e.to]);", size=21.0, bold=True, color=C.TONES["mint"]["text"], align="center", leading=1.0)
        C.add_bullets_in(g, 110, 312, 1060, [
            "dis[u] = 从节点 1 沿 DFS 树走到 u 的前缀异或和",
            "当发现已访问邻居 e.to 时，cur ^ e.w ^ dis[e.to] 正是这条回边闭合出的环的 XOR 权值！",
            "如果那条边恰好是父边，cur ^ e.w ^ dis[fa] == 0，线性基自动忽略它（连判 fa 都省了！）",
            "虽然可能插入重复或复合环，但线性基保证张成空间 100% 不重不漏！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=15)
    C.add_callout(s2, "s18-call", 64, 600, 1152, 54, "连重边和自环都能自动处理：重边形成 2 元环直接被 insert 收入基中！", tone="sky", size=18.5)
    M.save_slide(s2, 18, "p4151_cycle")

    M.add_code_slide(
        19, "02 · P4151 代码", "最大 XOR 路径 (1/4)：全局定义与 insert()", "p4151_c1",
        M.P4151_CODE, "p4151.cpp", 1, 16, [7, 10, 11, 16],
        "数据范围注意",
        ["P4151 边权最大 10^{18}，必须开 ll", "线性基循环从 i = 62 降序到 0", "g[] 邻接表存双向带权边"],
        "为何不用 zero 标记？",
        "因为这里只用贪心求带初值 ans = dis[n] 的最大 XOR，不需要求第 k 小。",
        "记住：P4151 是无向图，加边要 push_back 双向！", "sky",
    )
    M.add_code_slide(
        20, "02 · P4151 代码", "最大 XOR 路径 (2/4)：insert 与 dfs 提环", "p4151_c2",
        M.P4151_CODE, "p4151.cpp", 17, 32, [21, 25, 31],
        "DFS 遍历一次即可",
        ["vis[u] = true; dis[u] = cur;", "未访问点继续递归 cur ^ e.w", "已访问点立刻提取环 insert"],
        "为何不担心搜出非简单环？",
        "任何复杂环都能拆成若干简单环的异或，线性基自动消元去重！",
        "注意 (x >> i) & 1LL 全程 64 位安全！", "mint",
    )
    M.add_code_slide(
        21, "02 · P4151 代码", "最大 XOR 路径 (3/4)：dfs() 完成与读入", "p4151_c3",
        M.P4151_CODE, "p4151.cpp", 33, 47, [35, 37, 45, 46],
        "3 行完成图上提环",
        ["未访问：dfs(e.to, cur ^ e.w)", "已访问：insert(cur ^ e.w ^ dis[e.to])", "注意图保证连通，从节点 1 出发即可"],
        "小思考",
        "把 dfs 换成非递归栈可以防 50000 节点链图爆栈（一般评测机栈够大）。",
        "从这里开始，100% 核心逻辑已经写完！", "violet",
    )
    M.add_code_slide(
        22, "02 · P4151 代码", "最大 XOR 路径 (4/4)：带初值贪心求最大", "p4151_c4",
        M.P4151_CODE, "p4151.cpp", 48, 62, [54, 55, 58, 59],
        "与普通最大异或唯一区别",
        ["ret 初值不是 0，而是 ans = dis[n]！", "再逐位尝试 if ((ans ^ p[i]) > ans)", "因为必须保证最终是从 1 走到 n！"],
        "惊叹时刻",
        "62 行代码完美拿下省选紫题《最大 XOR 和路径》，这就是数学降维的力量！",
        "不管当初挑的是哪条 1→n 路径，最终贪心出来的最大 ans 都一模一样！", "amber",
    )

    s3 = M.make_slide(23, "02 · 正确性答疑", "换一条不同的 1 → n 初值路径，答案会变吗？")
    with s3.group("s23-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_bullets_in(g, 92, 212, 1096, [
            "假设有两条不同的 1 → n 路径 P1 和 P2",
            "那么 P1 和 P2 拼在一起刚好构成一个闭环 C = P1 ^ P2！",
            "因此 P2 = P1 ^ C，而 C 一定在线性基的张成空间里！",
            "所以用 P1 ^ 线性基 和用 P2 ^ 线性基，得到的候选集合 100% 完全相同！",
        ], size=18.5, bullet_color=C.TONES["mint"]["strong"], space_after=18)
        C.add_chip_in(g, 336, 464, 480, 42, "任意特解 ^ 齐次环空间 = 全部可能异或和", tone="mint", size=16.5)
    C.add_callout(s3, "s23-call", 64, 600, 1152, 54, "这就是线性代数的优雅：任何一条特解 + 齐次通解空间 = 全部解！", tone="mint", size=18.5)
    M.save_slide(s3, 23, "p4151_uniqueness")

    s4 = M.make_slide(24, "02 · 思维升级", "从 GF(2) 线性基迈向通用“高斯-约旦消元”！")
    with s4.group("s24-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 530, 368, tone="sky", radius=16)
        C.add_rich_text_in(g, 92, 206, 474, "线性基（GF(2) 消元）", size=22.0, bold=True, color=C.PRIMARY_DARK, align="center", leading=1.0)
        C.add_bullets_in(g, 100, 260, 458, [
            "系数只有 0 和 1（二进制位）",
            "消元动作：整行异或 ^",
            "天然没有浮点精度误差！",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=18)
        C.add_chip_in(g, 134, 464, 390, 40, "代表题：P3812 / P4151 / HDU 3949", tone="sky", size=15.5)
        C.add_arrow_in(g, 604, 358, 676, 358, color=C.TONES["violet"]["strong"], width=3.2)
        C.add_card_in(g, 686, 174, 530, 368, tone="violet", radius=16)
        C.add_rich_text_in(g, 714, 206, 474, "高斯-约旦消元（实数 R）", size=22.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_bullets_in(g, 722, 260, 458, [
            "系数是任意实数（double）",
            "消元动作：归一化 + 上下全消",
            "列主元选最大减少浮点舍入误差！",
        ], size=18.0, bullet_color=C.TONES["violet"]["strong"], space_after=18)
        C.add_chip_in(g, 756, 464, 390, 40, "代表题：P3389 / 期望 DP 含环", tone="violet", size=15.5)
    C.add_callout(s4, "s24-call", 64, 600, 1152, 54, "接下来 Part 3：用高斯-约旦消元一步到位把系数矩阵变成单位阵！", tone="violet", size=18.5)
    M.save_slide(s4, 24, "bridge_gauss")
