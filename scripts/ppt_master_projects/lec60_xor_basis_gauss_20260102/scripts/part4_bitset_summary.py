"""Part 4 (slides 36-43): bitset GF(2) code (P2447), pitfalls & summary."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part4() -> None:
    # P2447 code (50 lines -> 4 clean slides: 36-39)
    M.add_code_slide(
        36, "04 · P2447 代码", "外星千足虫 (1/4)：bitset 读入增广矩阵", "p2447_c1",
        M.P2447_CODE, "p2447.cpp", 1, 16, [5, 14, 15],
        "bitset<Maxn + 5> 的威力",
        ["每行方程压进 1 个 bitset（仅占 128 字节！）", "a[i][1..n] 存系数，a[i][n+1] 存右端 res", "内存总计仅 2000 × 128B 约 256 KB"],
        "为何下标从 1 开始？",
        "统一 1-indexed 方便与第 col 列严格对应，减少 -1 笔误！",
        "用 bitset 打包，整行消元只需一句 a[i] ^= a[col]！", "sky",
    )
    M.add_code_slide(
        37, "04 · P2447 代码", "外星千足虫 (2/4)：选主元与 Cannot Determine", "p2447_c2",
        M.P2447_CODE, "p2447.cpp", 17, 32, [21, 23, 28, 30],
        "按顺序找最早主元",
        ["从 i = col 往下找第一个 a[i][col] == 1 的行", "找不到说明第 col 个未知数是自由元，无法确定", "立即输出 Cannot Determine 并结束"],
        "为何要记录 ans = max(ans, piv)？",
        "piv 是为了凑出第 col 个主元而必须用到的最晚那一条称量记录！",
        "一次消元同时求出“唯一解”与“最少需要前几条记录”！", "mint",
    )
    M.add_code_slide(
        38, "04 · P2447 代码", "外星千足虫 (3/4)：bitset 整行 XOR 消元", "p2447_c3",
        M.P2447_CODE, "p2447.cpp", 33, 44, [36, 38, 42, 43],
        "64 倍并行加速本体",
        ["if (piv != col) swap(a[col], a[piv])", "枚举其余所有行 i != col", "若 a[i][col] == 1，直接 a[i] ^= a[col]！"],
        "速度有多恐怖？",
        "n = 1000, m = 2000 时仅约 3 × 10^{7} 次位操作，实测 0.04 秒 AC！",
        "注意这里内层循环到 m（方程总数），而非 n！", "violet",
    )
    M.add_code_slide(
        39, "04 · P2447 代码", "外星千足虫 (4/4)：输出答案", "p2447_c4",
        M.P2447_CODE, "p2447.cpp", 46, 50, [46, 48],
        "直接读结果",
        ["先输出最少记录数 ans", "第 i 只虫子结果直接读 a[i][n + 1]", "1 输出 ?y7M#，0 输出 Earth"],
        "完整代码仅 50 行",
        "比传统三重循环短一半，速度还快 64 倍！",
        "记住：P2447 的输出字符串 ?y7M# 别拼错大小写！", "amber",
    )

    # 40-41 pitfalls (2 spacious rows each, h=192)
    s1 = M.make_slide(40, "04 · 避坑清单", "线性基与高斯消元高频陷阱 (1/2)：线性基")
    p1 = [
        ("1", "移位忘写 1LL", "写了 (1 << i) 处理 64 位", "i >= 31 直接 UB / 溢出", "统一写 (x >> i) & 1LL", "线性基全程开 ll"),
        ("2", "第 k 小漏判 zero", "只收非零基忘了线性相关", "原集合能凑出 0 却漏算", "zero=true 时先 k--", "k == 0 直接答 0"),
    ]
    with s1.group("s40-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p1):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s1, "s40-call", 64, 600, 1152, 54, "交线性基前 5 秒必查：1LL、i = 60..0、zero 标记、buildRREF！", tone="amber", size=18.5)
    M.save_slide(s1, 40, "pitfalls_1")

    s2 = M.make_slide(41, "04 · 避坑清单", "线性基与高斯消元高频陷阱 (2/2)：高斯消元")
    p2 = [
        ("3", "实数直接写 == 0", "浮点舍入误差 ~1e-15", "误判有主元或除近零数炸", "const double Eps = 1e-8;", "选列主元 + Eps 判零"),
        ("4", "归一化边除边改主元", "循环里直接 /= a[row][col]", "第 1 步把主元改成 1 错光", "先存 double div = a[row][col]", "先备份 div 再整行除"),
    ]
    with s2.group("s41-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p2):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s2, "s41-call", 64, 600, 1152, 54, "GF(2) 方程组千万记得用 bitset，手写三重循环会被 n = 2000 卡死！", tone="pink", size=18.5)
    M.save_slide(s2, 41, "pitfalls_2")

    # 42 practice list
    s3 = M.make_slide(42, "04 · 课后题单", "线性基与高斯消元四连必刷题单")
    rows = [
        ["模板 1", "洛谷 P3812《【模板】线性基》", "insert + 最大 XOR + RREF"],
        ["进阶 2", "洛谷 P4151《最大 XOR 和路径》", "DFS 提环 + 带初值贪心"],
        ["模板 3", "洛谷 P3389《【模板】高斯消元法》", "列主元高斯-约旦消元"],
        ["加速 4", "洛谷 P2447《外星千足虫》", "bitset 64 倍并行消元"],
    ]
    with s3.group("s42-tbl", bounds=Rect(64, 166, 1152, 330)) as g:
        C.add_table_in(g, 64, 166, 1152, 316, ["编号", "题目", "核心训练点"], rows, [160, 480, 512], header_size=19.0, cell_size=18.0)
    C.add_callout(s3, "s42-call", 64, 600, 1152, 54, "四道题加起来不到 250 行代码，却是 NOI / ICPC 金奖最常考的代数武器库！", tone="mint", size=18.5)
    M.save_slide(s3, 42, "practice_list")

    # 43 Summary & milestone
    s4 = M.make_slide(43, "04 · 本讲总结", "第 60 讲收官总结：56–60 讲五连达成！")
    cards = [
        ("1", "异或线性基", "sky", ["最多 60 个基向量张成整个异或空间", "贪心求最大；RREF + zero 求第 k 小", "合并 O(log^{2} V)，可挂线段树/前缀"]),
        ("2", "图上最大 XOR 路径", "mint", ["去回走引线 w ^ w = 0 自动抵消", "DFS 回边提取全部环权值入基", "以任意 1→n 路径 dis[n] 为初值贪心"]),
        ("3", "高斯-约旦消元", "violet", ["列主元选最大减少浮点舍入误差", "上下全消成单位阵，免回代直接读解", "bitset 整行 XOR 提速 64 倍解 GF(2)"]),
        ("4", "Stage 5 里程碑达成！", "amber", ["第 56 讲：分块、根号分治与莫队", "第 57 讲：CDQ 分治与整体二分", "第 58–60 讲：树分治 · 线性串 · 线性代数"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s4.group(f"s43-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
    C.add_callout(s4, "s43-call", 64, 600, 1152, 54, "下一站第 61 讲预告：莫比乌斯反演与整除分块 —— 数论大杀器即将登场！", tone="mint", size=18.5)
    M.save_slide(s4, 43, "summary")
