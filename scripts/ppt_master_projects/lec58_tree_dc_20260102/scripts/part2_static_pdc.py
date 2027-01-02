"""Part 2 (slides 11-23): Complete verified code for P3806 & P4178."""

from __future__ import annotations

import common as M
from svg_slide import Rect

C = M.C


def build_part2() -> None:
    # P3806 (113 lines -> 7 clean slides: 11-17)
    M.add_code_slide(
        11, "02 · P3806 代码", "点分治 1 (1/7)：全局数组与存图结构", "p3806_c1",
        M.P3806_CODE, "p3806.cpp", 1, 15, [5, 8, 10],
        "关键数组职责",
        ["vis[u] 标记已经做过重心的节点", "exist[Maxk] 桶记录旧子树出现过的距离", "rec[] 记录本轮置 true 的下标供精确清零"],
        "为什么不用 memset？",
        "Maxk = 10^{7}，每次 memset 要清一千万格！用 rec[] 只清碰过的位置。",
        "exist[] 开 bool 仅占 10 MB，既快又省内存！", "sky",
    )
    M.add_code_slide(
        12, "02 · P3806 代码", "点分治 1 (2/7)：找重心函数 getRoot()", "p3806_c2",
        M.P3806_CODE, "p3806.cpp", 16, 31, [22, 26, 28, 30],
        "标准 16 行找重心模板",
        ["vis[v] 屏蔽已删掉的历史重心", "mx[u] 同时取儿子最大值和上方 totSz - siz[u]", "mx[u] < mx[rt] 时刷新全局重心 rt"],
        "复用提示",
        "P3806、P4178、P6329 三道题的 getRoot 几乎一字不差！",
        "每次调用前记得置 rt = 0 且 totSz 为当前连通块真实点数！", "mint",
    )
    M.add_code_slide(
        13, "02 · P3806 代码", "点分治 1 (3/7)：收集子树距离 getDist()", "p3806_c3",
        M.P3806_CODE, "p3806.cpp", 33, 44, [35, 37, 42],
        "剪枝保护数组不越界",
        ["if (d > Maxk) return; 直接丢弃超长距离", "dist[++dcnt] = d 收集到临时数组", "遇到 vis[e.to] 立即跳过不越界"],
        "为什么要先收集？",
        "为了实现“整棵子树先查旧桶、再统一入桶”，杜绝同子树自配对。",
        "把 d > Maxk 剪掉是防 exist[d] 数组越界 (RE) 的关键！", "violet",
    )
    M.add_code_slide(
        14, "02 · P3806 代码", "点分治 1 (4/7)：calc() 查旧桶再入新桶", "p3806_c4",
        M.P3806_CODE, "p3806.cpp", 45, 60, [48, 55, 60],
        "两阶段分离",
        ["开头置 exist[0] = true 并记入 rec", "对每个儿子 e.to 清零 dcnt 收集距离", "内层枚举全部 m <= 100 个询问离线判定"],
        "复杂度核对",
        "每层访问节点总数为 n，总时间 O(n · m · log n)，100 次询问轻松通过！",
        "exist[0] = true 是匹配“重心到节点单链”的关键！", "sky",
    )
    M.add_code_slide(
        15, "02 · P3806 代码", "点分治 1 (5/7)：入桶与精确清空 exist[]", "p3806_c5",
        M.P3806_CODE, "p3806.cpp", 61, 76, [62, 68, 70, 75],
        "收尾四步",
        ["need >= 0 && exist[need] 命中即 ans[j]=1", "查完后再把 dist[i] 全部写进 exist[]", "只有 !exist[dist[i]] 才压入 rec 避免重复", "本重心处理完毕，for rec 清回 false"],
        "细节提醒",
        "如果把 need >= 0 漏写，k < dist[i] 时会读到负下标越界！",
        "rec 精确清零让每层清零开销等于本层真实点数！", "mint",
    )
    M.add_code_slide(
        16, "02 · P3806 代码", "点分治 1 (6/7)：主分治递归 solve()", "p3806_c6",
        M.P3806_CODE, "p3806.cpp", 77, 91, [79, 80, 86, 88, 89],
        "点分治标准骨架",
        ["1. vis[u] = 1 永久删掉重心", "2. calc(u) 统计经过 u 的合法路径", "3. 枚举每个未删邻居 v，重找重心递归"],
        "千万记住顺序",
        "必须在递归 solve(rt) 前把 vis[u] 设为 1，否则子树会反过来走到 u！",
        "这 15 行就是一切静态点分治题的万年不变发动机！", "amber",
    )
    M.add_dual_code_slide(
        17, "02 · P3806 代码", "点分治 1 (7/7)：主函数入口与输出", "p3806_c7",
        M.P3806_CODE, "p3806.cpp", 92, 102, [96, 100, 101], 104, 113, [107, 109, 111],
        "113 行完整 AC 代码！读入全部询问后一次点分治离线输出 AYE / NAY。", "sky",
    )

    # P4178 (95 lines -> 5 clean slides: 18-22)
    M.add_dual_code_slide(
        18, "02 · P4178 代码", "Tree (1/5)：全局定义与找重心 getRoot", "p4178_c1",
        M.P4178_CODE, "p4178.cpp", 1, 13, [5, 7, 8], 14, 29, [26, 27, 29],
        "与 P3806 几乎相同！ans 开 long long 因为点对数可达 n*(n-1)/2 约 8 × 10^{8}。", "mint",
    )
    M.add_code_slide(
        19, "02 · P4178 代码", "Tree (2/5)：getDist 与排序双指针 calc()", "p4178_c2",
        M.P4178_CODE, "p4178.cpp", 31, 46, [33, 42, 43],
        "双指针统计 dist[l] + dist[r] <= k",
        ["收集子树内所有点到起点的距离 dist[]", "sort 升序后放头尾双指针 l = 1, r = dcnt", "当最小 + 最大 <= k 时，l 可与 (l+1..r) 全配对！"],
        "为何 ret += (r - l)？",
        "因为 dist 已升序，既然 dist[l] + dist[r] <= k，中间所有 r' 都一定 <= k！",
        "一个 while 循环 O(dcnt) 扫完所有合法点对，干净利落！", "sky",
    )
    M.add_code_slide(
        20, "02 · P4178 代码", "Tree (3/5)：双指针完整体", "p4178_c3",
        M.P4178_CODE, "p4178.cpp", 47, 59, [49, 51, 52, 55],
        "双指针移动规则",
        ["满足条件：ret += (r - l); l++;", "超过 k：r--; 尝试更小的右端", "直到 l == r 循环自然结束"],
        "防重复确认",
        "l < r 严格保证不统计 (x, x) 自己配自己，且每对 (x, y) 只算一次！",
        "calc(u, initD) 的总时间仅 O(dcnt log dcnt)！", "violet",
    )
    M.add_code_slide(
        21, "02 · P4178 代码", "Tree (4/5)：容斥递归 solve()", "p4178_c4",
        M.P4178_CODE, "p4178.cpp", 60, 75, [62, 63, 68, 71, 72],
        "点分治最优雅的三行",
        ["ans += calc(u, 0); 统计过重心（含同子树）", "ans -= calc(v, e.w); 减去每棵儿子的重复", "totSz = siz[v]; rt = 0; 递归子连通块"],
        "复杂度总计",
        "每层排序总长 n，共 O(log n) 层，总复杂度 O(n log^{2} n)！",
        "容斥版 P4178 仅 95 行，背下来能秒杀一切“路径长度 <= k”计数题！", "mint",
    )
    M.add_dual_code_slide(
        22, "02 · P4178 代码", "Tree (5/5)：主函数完整入口", "p4178_c5",
        M.P4178_CODE, "p4178.cpp", 76, 85, [79, 83, 84], 86, 95, [88, 90, 93],
        "读入树边和阈值 k，调 getRoot + solve 直接输出 ans！", "sky",
    )

    # Slide 23: bridge to dynamic centroid tree
    s = M.make_slide(23, "02 · 思维跃迁", "如果题目要求“在线修改点权 + 多次查邻域和”呢？")
    with s.group("s23-main", bounds=Rect(64, 174, 1152, 384)) as g:
        C.add_card_in(g, 64, 174, 530, 380, tone="pink", radius=18)
        C.add_rich_text_in(g, 92, 204, 474, "静态点分治的局限", size=23.0, bold=True, color=C.TONES["pink"]["text"], align="center", leading=1.0)
        C.add_bullets_in(g, 100, 266, 458, [
            "每次跑完就丢掉分治结构，无法复用",
            "在线修改 1 个点权就得重跑一遍点分治",
            "Q 次询问总时间直接飙到 O(Q · n log n)！",
        ], size=17.5, bullet_color=C.TONES["pink"]["strong"], space_after=16)
        C.add_chip_in(g, 148, 480, 362, 42, "动态改权场景：直接 TLE", tone="pink", size=16.5)
        C.add_arrow_in(g, 604, 364, 676, 364, color=C.TONES["violet"]["strong"], width=3.2)
        C.add_card_in(g, 686, 174, 530, 380, tone="violet", radius=18)
        C.add_rich_text_in(g, 714, 204, 474, "点分树（动态点分治）", size=23.0, bold=True, color=C.TONES["violet"]["text"], align="center", leading=1.0)
        C.add_bullets_in(g, 722, 266, 458, [
            "把“上一层重心 → 下一层重心”连成新树！",
            "新树树高严格 <= O(log n)（超级矮胖）",
            "每个重心挂一棵 BIT 维护子树按距离的点权和！",
        ], size=17.5, bullet_color=C.TONES["violet"]["strong"], space_after=16)
        C.add_chip_in(g, 770, 480, 362, 42, "单次改/查：严格 O(log^{2} n)", tone="violet", size=16.5)
    C.add_callout(s, "s23-call", 64, 600, 1152, 54, "接下来 Part 3：进入省选名题洛谷 P6329《震波》—— 动态点分树完全攻略！", tone="violet", size=18.5)
    M.save_slide(s, 23, "bridge_centroid_tree")
