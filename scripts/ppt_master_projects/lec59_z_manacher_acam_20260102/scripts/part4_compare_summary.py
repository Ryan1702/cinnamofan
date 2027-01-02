"""Part 4 (slides 40-45): String panorama table, pitfalls & summary for Lecture 59."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part4() -> None:
    s1 = M.make_slide(40, "04 · 全景对比", "字符串算法全家桶横向选型表")
    rows = [
        ["KMP", "单模式串匹配 / 最小周期", "O(n + m)", "极简 20 行"],
        ["Z 函数", "后缀与前缀 LCP / 匹配", "O(n + m)", "拼 '#' 秒替 KMP"],
        ["Manacher", "最长回文子串 / O(1) 判回文", "O(n)", "统一奇偶最稳"],
        ["AC 自动机", "多模式串同时匹配 / 禁词 DP", "O(sum|s| + |T|)", "必配拓扑汇总"],
        ["字符串哈希", "子串判等 / 二分 LCP", "O(n) + O(1)", "注意双模防卡"],
    ]
    with s1.group("s40-tbl", bounds=Rect(64, 158, 1152, 344)) as g:
        C.add_table_in(g, 64, 158, 1152, 330, ["算法", "核心战场", "复杂度", "最大特色"], rows, [210, 382, 260, 300], header_size=18.5, cell_size=17.5)
    C.add_callout(s1, "s40-call", 64, 600, 1152, 54, "单串匹配用 KMP/Z，回文用 Manacher，多串匹配用 ACAM，判等用双哈希！", tone="sky", size=18.5)
    M.save_slide(s1, 40, "string_compare")

    s2 = M.make_slide(41, "04 · 避坑清单", "线性字符串高频陷阱 (1/2)：Z 函数与 Manacher")
    p1 = [
        ("1", "Z 函数输出爆 int", "i * z[i] 未强转 ll", "2e7 × 2e7 溢出变负", "(ll)(i + 1) * (z[i] + 1)", "哈希校验必开 ll"),
        ("2", "Manacher 漏写哨兵", "首尾字符相同或越界", "while 一路冲出数组", "t[0]='^'; t[n+1]='$';", "2 倍空间 + 双哨兵"),
    ]
    with s2.group("s41-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p1):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s2, "s41-call", 64, 600, 1152, 54, "Z 函数和 Manacher 只要边界写对，跑得比哈希还快且 100% 确定无碰撞！", tone="amber", size=18.5)
    M.save_slide(s2, 41, "pitfalls_1")

    s3 = M.make_slide(42, "04 · 避坑清单", "线性字符串高频陷阱 (2/2)：AC 自动机")
    p2 = [
        ("3", "匹配时暴力跳 fail", "while (t) cnt[t]++", "全 'a' 数据退化 O(n^{2})", "fail 树 BFS 拓扑汇总", "绝不边匹配边跳"),
        ("4", "重复模式串覆盖 id", "Trie 节点写 val[u]=id", "旧模式串答案永远 0", "反向映射 endNode[id]=u", "用 endNode 稳如狗"),
    ]
    with s3.group("s42-rows", bounds=Rect(64, 158, 1152, 420)) as g:
        for i, (num, tit, r, b, ok, t) in enumerate(p2):
            cols = [("触发原因", r, "slate"), ("错误写法", b, "pink"), ("正确写法", ok, "mint"), ("自检口诀", t, "amber")]
            C.add_pitfall_row_in(g, 64, 158 + i * 214, 1152, 192, num, tit, cols)
    C.add_callout(s3, "s42-call", 64, 600, 1152, 54, "buildAC 队列千万别把根节点 0 入队，否则会把 0 自己连成死循环！", tone="pink", size=18.5)
    M.save_slide(s3, 42, "pitfalls_2")

    s4 = M.make_slide(43, "04 · 课后题单", "字符串三大线性模板必刷清单")
    rows = [
        ["模板 1", "洛谷 P5410《扩展 KMP（Z 函数）》", "buildZ + buildP + XOR 输出"],
        ["模板 2", "洛谷 P3805《【模板】Manacher》", "^#...#$ 哨兵 + 镜像复用"],
        ["模板 3", "洛谷 P5357《AC 自动机（二次加强版）》", "Trie 图 + fail 树拓扑汇总"],
    ]
    with s4.group("s43-tbl", bounds=Rect(64, 174, 1152, 290)) as g:
        C.add_table_in(g, 64, 174, 1152, 276, ["编号", "题目", "核心训练点"], rows, [180, 480, 492], header_size=19.0, cell_size=18.5)
    C.add_callout(s4, "s43-call", 64, 600, 1152, 54, "三题代码加起来不到 200 行，熟练后考场字符串题稳拿满分！", tone="mint", size=18.5)
    M.save_slide(s4, 43, "practice_list")

    s5 = M.make_slide(44, "04 · 进阶衔接", "学完这三招，下一站字符串巅峰是什么？")
    with s5.group("s44-c", bounds=Rect(64, 174, 1152, 370)) as g:
        C.add_card_in(g, 64, 174, 1152, 368, tone="white", radius=16, accent_top=C.TONES["violet"]["strong"])
        C.add_bullets_in(g, 92, 212, 1096, [
            "后缀数组 (SA)：把所有后缀排好序 + height 数组，通吃重复子串与 LCP 查询",
            "后缀自动机 (SAM)：把所有子串压进仅 2n 个状态的 DAG，字符串界终极神器",
            "回文自动机 (PAM)：在 Manacher 基础上把所有本质不同回文串连成双根树",
            "它们全都是“利用历史状态减少重复比较”思想的延伸！",
        ], size=18.5, bullet_color=C.TONES["violet"]["strong"], space_after=18)
        C.add_chip_in(g, 336, 464, 480, 42, "进阶路线：Z / Manacher / ACAM → SA / SAM / PAM", tone="violet", size=16.0)
    C.add_callout(s5, "s44-call", 64, 600, 1152, 54, "先打牢 Z / Manacher / ACAM 根基，后续进阶 SA / SAM / PAM 会顺畅无比！", tone="violet", size=18.5)
    M.save_slide(s5, 44, "next_string")

    s6 = M.make_slide(45, "04 · 本讲总结", "第 59 讲核心收获与下一讲预告")
    cards = [
        ("1", "Z 函数（扩展 KMP）", "sky", ["最右窗口 [l, r] 平移复用 z[i - l]", "r 单调右移保证严格 O(n)", "拼 '#' 分隔符可秒替 KMP 匹配"]),
        ("2", "Manacher 回文", "mint", ["插入 '#' 与 '^'/'$' 统一奇偶", "镜像点 2*mid - i 对称复用半径", "真实最长回文长度 = d[i] - 1"]),
        ("3", "AC 自动机", "violet", ["BFS 建 fail + 补边成 Trie 图", "fail 树拓扑汇总告别 O(n^{2})", "endNode[id] 完美兼容重复模式串"]),
        ("4", "下一讲：第 60 讲预告", "amber", ["线性基（XOR Basis）与高斯消元", "用最多 60 个基向量张成整个异或宇宙！", "bitset 64 倍加速解 GF(2) 异或方程组"]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        col, row = i % 2, i // 2
        cx = 64 + col * 586
        cy = 152 + row * 218
        with s6.group(f"s45-c{i}", bounds=Rect(cx, cy, 566, 200)) as g:
            by = M.card_with_badge(g, cx, cy, 566, 200, num, title, tone=tone, accent_top=C.TONES[tone]["strong"])
            C.add_bullets_in(g, cx + 22, by, 522, items, size=18.0, bullet_color=C.TONES[tone]["strong"], space_after=10)
    C.add_callout(s6, "s45-call", 64, 600, 1152, 54, "恭喜完成第 59 讲！下一讲进入本批收官之战：线性代数双王！", tone="sky", size=18.5)
    M.save_slide(s6, 45, "summary")
