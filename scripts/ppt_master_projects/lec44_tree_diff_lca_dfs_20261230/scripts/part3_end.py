"""Part 3 (Slides 27–34): Combos, Pitfalls, Complexity, Contest Tips, Homework & Recap."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_27_combos() -> None:
    s = M.make_slide(32, "06 · 进阶组合", "把三个工具拼在一起：省选常见神仙组合技！")
    with s.group("s27-cards", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("组合 1 · 树上差分 + DFS 序", "sky", "动态路径加 + 单点查值", "把 `d[u]+=x, d[v]+=x, d[w]-=x, d[fa[w]]-=x` 直接写进 **BIT 的 `dfn[]` 位置**！单点查值 = 子树区间和 `[dfn[u], out[u]]`！", "适用：在线路径加 + 单点查"),
            ("组合 2 · 欧拉出入序（括号序）", "violet", "单点改 + 根到点求和", "进点 `+a[u]`、出点 `-a[u]`！`1 → u` 路径和即前缀和（子树内正负抵消）！", "适用：单点改 + 根路径求和"),
            ("组合 3 · 树上差分 + 线段树合并", "mint", "多颜色路径统计", "每条路径在 4 端点各打 `±1` 颜色标记，DFS 回溯合并（详见第 70 讲）！", "适用：路径颜色出现次数最多"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, sub, desc, foot) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 20, 178, 286, 30, tt, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, 226, cw - 40, sub, size=18.5, bold=True, color=C.TONES[tn]["text"], leading=1.2)
            C.add_rich_text_in(g, x + 20, 276, cw - 40, desc, size=18.0, color=C.TEXT, leading=1.42)
            C.add_card_in(g, x + 20, 466, cw - 40, 82, tone=tn, radius=12)
            C.add_rich_text_in(g, x + 30, 466, cw - 60, foot, size=16.5, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=82, leading=1.25)
    C.add_callout(s, "s27-call", 64, 598, 1152, 56, "举一反三：学透第 44 讲后，NOIP/省选一半以上「静态/子树树上维护题」都免写重链剖分！", tone="violet", size=18.5)
    M.save_slide(s, 32, "combos")


def slide_28_pitfalls1() -> None:
    s = M.make_slide(33, "07 · 结构化避坑 (1/2)", "四大高频翻车现场：点/边差分混用与还原顺序")
    with s.group("s28-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "点差分漏写 d[fa[lca]]-- 或与边差分混淆",
            [
                ("触发原因", "没画图核对 lca 自己\n是否应该计入增量", "slate"),
                ("错误写法", "d[u]++; d[v]++;\nd[w] -= 2; // 这是边!", "pink"),
                ("正确写法", "d[u]++; d[v]++;\nd[w]--; d[fa[w][0]]--;", "mint"),
                ("自检口诀", "点差分减 w 与 fa[w]\n边差分只减 2 倍 w", "amber"),
            ],
        )
    with s.group("s28-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "DFS 还原差分时先累加儿子再递归",
            [
                ("触发原因", "前序遍历时儿子\n还没有收齐子树增量", "slate"),
                ("错误写法", "d[u] += d[v];\ndfs2(v, u);", "pink"),
                ("正确写法", "dfs2(v, u);\nd[u] += d[v];", "mint"),
                ("自检口诀", "自底向上必后序\n先挖儿子再收账", "amber"),
            ],
        )
    C.add_callout(s, "s28-call", 64, 598, 1152, 56, "自检神法：只给一条单链路径 `(u, v)` 打完标记后，手算每个点的值，确保恰好路径全 `1` 其余全 `0`！", tone="pink", size=18.5)
    M.save_slide(s, 33, "pitfalls1")


def slide_29_pitfalls2() -> None:
    s = M.make_slide(34, "07 · 结构化避坑 (2/2)", "四大高频翻车现场：Tarjan 颜色与 DFS 序下标")
    with s.group("s29-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "Tarjan 漏判 u == v 或按秩乱合并并查集",
            [
                ("触发原因", "处理 u 时 vis[u]=1\n尚未标成 2", "slate"),
                ("错误写法", "直接 addQ(u, u, i)\n或交换 p[u]=v", "pink"),
                ("正确写法", "if (u==v) ans[i]=u;\n严格 p[v] = u;", "mint"),
                ("自检口诀", "同点特判防漏答\n合并只让儿指父", "amber"),
            ],
        )
    with s.group("s29-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "DFS 序操作 BIT 时误传原始编号 u",
            [
                ("触发原因", "忘了 BIT 维护的是\n时间戳而非点编号", "slate"),
                ("错误写法", "upd(u, x);\nqry(out[u])-qry(u-1)", "pink"),
                ("正确写法", "upd(dfn[u], x);\nqry(out[u])-qry(dfn[u]-1)", "mint"),
                ("自检口诀", "进 BIT 前过 dfn[]\n查子树必用 out[u]", "amber"),
            ],
        )
    C.add_callout(s, "s29-call", 64, 598, 1152, 56, "记住：如果 DFS 序在 `n = 5` 的链上能过、在非链树上 WA，99% 是漏套了 **`dfn[u]`**！", tone="amber", size=19.0)
    M.save_slide(s, 34, "pitfalls2")


def slide_30_summary_tbl() -> None:
    s = M.make_slide(35, "08 · 复杂度速查", "第 44 讲三大武器时间与空间账本")
    with s.group("s30-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["技术", "预处理时间", "单次操作 / 查询", "主要空间", "核心依赖"],
            rows=[
                ["树上点/边差分", "O(n log n)（倍增）", "单次 O(log n) · 总还原 O(n)", "O(n log n) / O(n+m)", "倍增 / Tarjan LCA"],
                ["Tarjan 离线 LCA", "O(n + m)", "均摊 O(α(n))", "O(n + m)", "并查集路径压缩"],
                ["DFS 序 + BIT", "O(n log n)", "O(log n)", "O(n)", "时间戳 + lowbit"],
            ],
            col_widths=[2.2, 2.2, 2.5, 1.6, 1.5],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    with s.group("s30-tip", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="mint", radius=14, accent_left="#10B981")
        C.add_rich_text_in(g, 90, 488, 1100, "注意防爆栈：在 `n = 5 × 10^{5}` 的极端链状树上，本机测试可能需要 `ulimit -s unlimited` 或写迭代 DFS！", size=18.5, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s30-call", 64, 598, 1152, 56, "顺手提醒：洛谷等 OJ 评测机默认已扩栈至内存上限，通常无需手动写非递归 DFS。", tone="mint", size=18.5)
    M.save_slide(s, 35, "summary_tbl")


def slide_31_contest() -> None:
    s = M.make_slide(37, "09 · 赛制实战", "OI / ICPC / CF 三大舞台树上维护策略")
    with s.group("s31-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOIP / 省选）", "sky", [
                "NOIP 提高组绝对常客：树上差分 + 倍增 LCA 拿满 100 分",
                "遇到子树修改/查询，优先 **DFS 序 + BIT/线段树**",
                "链状极限数据记得检查栈空间与 `long long` 权值和",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "离线询问大批量时，Tarjan LCA 常数极优省内存",
                "善用 `dfn[u] <= dfn[v] <= out[u]` 判祖孙只需 2 次比较",
                "遇动态路径修改 + 查询，果断升级重链剖分（第 53 讲）",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF Div.2 D/E 频繁出现「DFS 序拍平 + 区间数据结构」",
                "AtCoder ABC 常见树上点/边差分统计必经边/点",
                "结合**贡献法**（第 50 讲）拆开每条边的经过次数！",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.0, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s31-call", 64, 596, 1152, 56, "CF 上分直觉：凡是题目出现「子树」两字，第一时间在草稿纸上写下 **`[dfn[u], out[u]]`**！", tone="sky", size=18.5)
    M.save_slide(s, 37, "contest")


def slide_32_hw() -> None:
    s = M.make_slide(38, "10 · 通关清单", "学完必须掌握 · 课后分层刷题路线")
    with s.group("s32-l", bounds=Rect(64, 152, 520, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 520, 422, "√", "通关自检清单", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 472, [
            "能秒分**点差分 4 笔**与**边差分 3 笔**",
            "能脱稿写出 P3128 树上点差分全流程",
            "能解释 Tarjan 三色标记与 `p[v] = u` 时机",
            "熟练用 `[dfn[u], out[u]]` + BIT 维护子树",
        ], size=18.5, bullet_color="#10B981", space_after=16)
        C.add_card_in(g, 88, 446, 472, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 446, 432, "建议节奏：4 道题按顺序手敲一遍，\n全部一次过样例再进入第 45 讲！", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s32-r", bounds=Rect(604, 152, 612, 422)) as g:
        C.add_card_in(g, 604, 152, 612, 422, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 628, 166, 564, "练", "课后分层刷题路线", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 626, 224, 568, 326,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["热身", "洛谷 P3128《Max Flow P》", "树上点差分模板"],
                ["核心", "洛谷 P3258《松鼠的新家》", "点差分注意终点 -1"],
                ["核心", "洛谷 P3379（离线版）", "Tarjan LCA 模板"],
                ["进阶", "LOJ 144 / 145《DFS 序》", "BIT 维护子树加与和"],
            ],
            col_widths=[1.2, 3.3, 2.7],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "start", "start"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    C.add_callout(s, "s32-call", 64, 598, 1152, 56, "小彩蛋：P3258《松鼠的新家》相邻两段共用衔接点，打完差分后记得给每个中转点额外 **`-1`**！", tone="violet", size=18.0)
    M.save_slide(s, 38, "hw")


def slide_33_hld_bridge() -> None:
    s = M.make_slide(39, "11 · 树上路线图", "从 DFS 序迈向省选：树上区间技术演进")
    with s.group("s33-flow", bounds=Rect(64, 198, 1152, 160)) as g:
        C.add_card_in(g, 64, 198, 1152, 160, tone="white", radius=16)
        steps = [
            ("树上差分（44讲）", "离线静态路径加", "sky"),
            ("DFS 序（44讲）", "动态子树区间化", "mint"),
            ("欧拉序 LCA（45讲）", "真 O(1) 在线 LCA", "violet"),
            ("重链剖分（53讲）", "动态任意路径改/查", "amber"),
        ]
        nw, gap = 242, 34
        for i, (t1, t2, tn) in enumerate(steps):
            x = 88 + i * (nw + gap)
            C.add_flow_node_in(g, x, 240, nw, 76, t1, subtitle=t2, tone=tn, title_size=17.5, sub_size=16.0)
            if i < 3:
                C.add_arrow_in(g, x + nw + 4, 278, x + nw + gap - 4, 278, color=C.PRIMARY, width=2.4)
    with s.group("s33-tip", bounds=Rect(64, 404, 1152, 160)) as g:
        C.add_card_in(g, 64, 404, 1152, 160, tone="sky", radius=16, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 92, 434, 1096, "为什么第 53 讲「重链剖分」这么强？\n其实它只是**把 DFS 序的访问顺序稍微改了一下** —— 每次**优先钻进最大的儿子（重儿子）**，于是不仅子树连续，**任意一条路径也能拆成 `O(log n)` 段连续区间！**", size=19.0, color=C.TEXT, leading=1.45)
    C.add_callout(s, "s33-call", 64, 598, 1152, 56, "今天把 DFS 序写到肌肉记忆，第 53 讲学重链剖分就会觉得如丝般顺滑！", tone="mint", size=19.0)
    M.save_slide(s, 39, "hld_bridge")


def slide_34_next() -> None:
    s = M.make_slide(40, "12 · 承上启下", "第 44 讲完美收官 · 下一站：笛卡尔树与 O(1) LCA")
    with s.group("s34-top", bounds=Rect(64, 152, 1152, 260)) as g:
        C.add_card_in(g, 64, 152, 1152, 260, tone="white", radius=16, accent_top="#8B5CF6")
        C.add_rich_text_in(g, 92, 178, 1096, "本讲三大核心金句回顾", size=22.0, bold=True, color="#6D28D9", leading=1.0)
        C.add_bullets_in(g, 92, 224, 1096, [
            "**树上差分**：点 4 笔、边 3 笔（下放儿子），后序 DFS 一次还原全树！",
            "**Tarjan LCA**：三色 DFS + 并查集，`vis[v]==2` 时 `findFa(v)` 一锤定音！",
            "**DFS 序**：`[dfn[u], out[u]]` 拉平子树，BIT/线段树直接空降树上！",
        ], size=19.5, bullet_color="#8B5CF6", space_after=18)
    with s.group("s34-nav", bounds=Rect(64, 456, 1152, 92)) as g:
        C.add_flow_node_in(g, 64, 456, 340, 92, "第 43 讲（已完成）", subtitle="状压进阶与轮廓线 DP", tone="slate")
        C.add_arrow_in(g, 414, 502, 464, 502, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 456, 340, 92, "第 44 讲（当前完成）", subtitle="树上差分 · Tarjan · DFS 序", tone="mint")
        C.add_arrow_in(g, 824, 502, 874, 502, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 456, 332, 92, "第 45 讲（下一站）", subtitle="笛卡尔树与欧拉序 O(1) LCA", tone="violet")
    C.add_callout(s, "s34-call", 64, 596, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— Stage 4 第 14 讲圆满通关！", tone="violet", size=19.0)
    M.save_slide(s, 40, "next")


def build_part3() -> None:
    slide_27_combos()
    slide_28_pitfalls1()
    slide_29_pitfalls2()
    slide_30_summary_tbl()
    slide_31_contest()
    slide_32_hw()
    slide_33_hld_bridge()
    slide_34_next()
