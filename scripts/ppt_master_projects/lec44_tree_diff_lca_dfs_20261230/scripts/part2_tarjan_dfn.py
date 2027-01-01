"""Part 2 (Slides 11–26): Tarjan Offline LCA & DFS Order + BIT."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_11_tarjan_idea() -> None:
    s = M.make_slide(13, "04 · Tarjan 离线 LCA", "三色 DFS + 并查集：一次遍历答齐 50 万次询问！")
    with s.group("s11-cols", bounds=Rect(64, 152, 1152, 276)) as g:
        specs = [
            ("vis[u] == 0（未访问）", "slate", "白点：还没走进去，\n遇到关于它的询问先跳过，等它出来时再答。", "状态：等待 DFS 抵达"),
            ("vis[u] == 1（正在栈中）", "sky", "蓝点：当前正在它的子树里深挖！\n它自己以及它的祖先都在递归栈上。", "状态：当前递归路径上"),
            ("vis[u] == 2（已完全退出）", "mint", "绿点：整棵子树全部走完！\n并查集根 **`findFa(v)`** 必指向栈上最近的共同祖先！", "状态：可立即回答 LCA"),
        ]
        cw = (1152 - 36) / 3.0
        for i, (tt, tn, desc, badge) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 276, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            C.add_chip_in(g, x + 20, 176, 260, 30, tt, tone=tn, size=16.0)
            C.add_rich_text_in(g, x + 20, 224, cw - 40, desc, size=18.0, color=C.TEXT, leading=1.42)
            C.add_card_in(g, x + 20, 356, cw - 40, 52, tone=tn, radius=10)
            C.add_rich_text_in(g, x + 28, 356, cw - 56, badge, size=16.0, bold=True, color=C.TONES[tn]["text"], align="center", valign="middle", box_h=52, leading=1.0)
    with s.group("s11-tip", bounds=Rect(64, 452, 1152, 122)) as g:
        C.add_card_in(g, 64, 452, 1152, 122, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 452, 1100, "核心不变量：儿子 `v` 完全回溯退出时才执行 **`p[v] = u`**！\n因此对于任意**已退出（`vis == 2`）**的点 `v`，沿着并查集一直往上走，撞到的**第一个仍在栈中的祖先**，就是 `lca(u, v)`！", size=18.0, color=C.TEXT, valign="middle", box_h=122, leading=1.42)
    C.add_callout(s, "s11-call", 64, 598, 1152, 56, "特别注意：每个询问 `(u, v)` 必须**双向挂接**（挂在 `u` 下和挂在 `v` 下），保证后退出的一方能答出来！", tone="pink", size=18.5)
    M.save_slide(s, 13, "tarjan_idea")


def slide_12_tarjan_trace() -> None:
    s = M.make_slide(16, "04 · 样例追踪", "P3379 样例（根 = 4）：Tarjan 如何答出 (3, 2) → 4？")
    with s.group("s12-diag", bounds=Rect(64, 152, 560, 422)) as g:
        C.add_card_in(g, 64, 152, 560, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 174, 240, 30, "根 s = 4 的样例树结构", tone="violet", size=16.0)
        nodes = {
            "4": (344, 254, "4", "violet"),
            "1": (234, 356, "1", "sky"),
            "2": (454, 356, "2", "mint"),
            "3": (154, 466, "3", "mint"),
            "5": (314, 466, "5", "mint"),
        }
        edges = [
            ("4", "1", "#4A90E2", 2.8, None, False),
            ("4", "2", "#10B981", 2.8, None, False),
            ("1", "3", "#8B5CF6", 2.4, None, False),
            ("1", "5", "#8B5CF6", 2.4, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=24.0, size=18.0)
        M.pill_tag(g, 344, 528, 380, 28, "退出顺序：3 → 5 → 1 → 2 → 4", tone="sky", size=16.0)
    with s.group("s12-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "√", "5 条询问命中时刻表", tone="mint", accent_top="#10B981")
        C.add_table_in(
            g, 680, by + 12, 512, 260,
            headers=["询问 (u, v)", "解答时刻", "findFa(已退出点)", "答案"],
            rows=[
                ["(2, 4)", "在 4 查 2", "findFa(2) = 4", "**4**"],
                ["(3, 2)", "在 2 查 3", "3→1→4", "**4**"],
                ["(3, 5)", "在 5 查 3", "findFa(3) = 1", "**1**"],
                ["(1, 2)", "在 2 查 1", "findFa(1) = 4", "**4**"],
                ["(4, 5)", "在 4 查 5", "5→1→4", "**4**"],
            ],
            col_widths=[1.6, 1.8, 2.2, 1.0],
            header_size=16.5,
            cell_size=16.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint", "sky", "amber"],
        )
        C.add_rich_text_in(g, 680, 502, 512, "输出：`4 4 1 4 4` 与官方 P3379 完全一致！√", size=17.5, bold=True, color="#047857", align="center", leading=1.0)
    C.add_callout(s, "s12-call", 64, 598, 1152, 56, "顺手留意：若询问 `u == v`，必须**提前特判 `ans[i] = u`**（因为处理 `u` 时 `vis[u]` 还是 `1` 不是 `2`）！", tone="amber", size=18.5)
    M.save_slide(s, 16, "tarjan_trace")


def slide_18_lca_cmp() -> None:
    s = M.make_slide(22, "04 · LCA 选型", "三大 LCA 算法横向对比：什么时候选 Tarjan？")
    with s.group("s18-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["算法", "预处理", "单次查询", "在线/离线", "典型适用场景"],
            rows=[
                ["倍增 LCA", "O(n log n)", "O(log n)", "在线", "通用稳健、可顺带求路径最值"],
                ["Tarjan LCA", "O(n + m)", "均摊 O(α(n))", "**离线**", "询问全部已知、内存紧"],
                ["欧拉序 + ST 表", "O(n log n)", "**O(1)**", "在线", "百万级询问卡常神器（第 45 讲）"],
            ],
            col_widths=[2.0, 1.8, 1.9, 1.5, 2.8],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center", "center"],
            row_tones=["sky", "violet", "mint"],
        )
    with s.group("s18-tip", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 1100, "注意：**Tarjan 离线 LCA 的缺点是不能回答「强制在线」提问**，且询问数组 `qto/qid/qnex` 需要开 `2 × m` 空间！", size=18.0, color=C.TEXT, valign="middle", box_h=86, leading=1.0)
    C.add_callout(s, "s18-call", 64, 598, 1152, 56, "顺手预告：下一讲（第 45 讲）我们就解锁**真 `O(1)` 在线查询**的欧拉序 + ST 表 LCA！", tone="mint", size=18.5)
    M.save_slide(s, 22, "lca_cmp")


def slide_19_dfn_visual() -> None:
    s = M.make_slide(23, "05 · DFS 序拍平子树", "给每个节点发进出时间戳：整棵子树变连续区间！")
    with s.group("s19-l", bounds=Rect(64, 152, 540, 422)) as g:
        C.add_card_in(g, 64, 152, 540, 422, tone="white", radius=16)
        C.add_chip_in(g, 88, 174, 240, 30, "DFS 遍历打标 [dfn, out]", tone="mint", size=16.0)
        nodes = {
            "1": (334, 250, "1", "sky"),
            "2": (224, 356, "2", "mint"),
            "3": (444, 356, "3", "violet"),
            "4": (154, 466, "4", "mint"),
            "5": (294, 466, "5", "mint"),
        }
        edges = [
            ("1", "2", "#10B981", 2.8, None, False),
            ("1", "3", "#8B5CF6", 2.4, None, False),
            ("2", "4", "#10B981", 2.8, None, False),
            ("2", "5", "#10B981", 2.8, None, False),
        ]
        M.draw_graph(g, nodes, edges, r=22.0, size=18.0)
        M.pill_tag(g, 412, 246, 86, 24, "[1..5]", tone="sky", size=16.0)
        M.pill_tag(g, 146, 344, 86, 24, "[2..4]", tone="mint", size=16.0)
        M.pill_tag(g, 520, 356, 80, 24, "[5..5]", tone="violet", size=16.0)
        M.pill_tag(g, 154, 514, 82, 24, "[3..3]", tone="mint", size=16.0)
        M.pill_tag(g, 294, 514, 82, 24, "[4..4]", tone="mint", size=16.0)
    with s.group("s19-r", bounds=Rect(628, 152, 588, 422)) as g:
        by = M.card_with_badge(g, 628, 152, 588, 422, "拍", "拉平后的 1D 时间戳数组", tone="sky", accent_top=C.PRIMARY)
        C.add_array_strip_in(g, 650, by + 32, ["u=1", "u=2", "u=4", "u=5", "u=3"], indices=["t=1", "t=2", "t=3", "t=4", "t=5"], tones=["sky", "mint", "mint", "mint", "violet"], cell_w=92, cell_h=56, gap=14, center_in=(650, 540), val_size=18.5)
        C.add_bullets_in(g, 652, by + 148, 540, [
            "节点 `u` 进门：`dfn[u] = ++tim;`",
            "全部儿子走完出门：`out[u] = tim;`（**不再 `++`！**）",
            "**神仙性质**：子树 `u` 恰填满区间 **`[dfn[u], out[u]]`**！",
            "区间长度 `out[u] - dfn[u] + 1` 正好等于 `sz[u]`！",
        ], size=17.5, bullet_color=C.PRIMARY, space_after=14)
    C.add_callout(s, "s19-call", 64, 598, 1152, 56, "这一步只需 6 行 DFS，却把**所有树上子树问题**瞬间翻译成**普通一维区间问题**！", tone="mint", size=19.0)
    M.save_slide(s, 23, "dfn_visual")


def slide_20_dfn_mapping() -> None:
    s = M.make_slide(25, "05 · 万物皆区间", "有了 DFS 序 [dfn, out]，四类树上操作怎么转？")
    with s.group("s20-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["树上操作需求", "翻译成 1D 数组操作", "推荐数据结构", "单次复杂度"],
            rows=[
                ["单点加 + 子树求和", "单点改 `dfn[u]` + 查 `[dfn[u], out[u]]`", "普通树状数组 BIT", "O(log n)"],
                ["子树全加 + 单点查值", "区间加 `[dfn[u], out[u]]` + 查 `dfn[u]`", "差分树状数组 BIT", "O(log n)"],
                ["子树全加 + 子树求和", "区间加 + 区间和 `[dfn[u], out[u]]`", "懒标记线段树", "O(log n)"],
                ["单点改 + 根到点求和", "区间加 `[dfn[u], out[u]]` + 查 `dfn[u]`", "差分树状数组 BIT", "O(log n)"],
            ],
            col_widths=[2.5, 3.6, 2.3, 1.6],
            header_size=18.0,
            cell_size=17.5,
            aligns=["center", "center", "center", "center"],
            row_tones=["mint", "sky", "violet", "amber"],
        )
    with s.group("s20-tip", bounds=Rect(64, 488, 1152, 86)) as g:
        C.add_card_in(g, 64, 488, 1152, 86, tone="sky", radius=14, accent_left=C.PRIMARY)
        C.add_rich_text_in(g, 90, 488, 174, "`O(1)` 判祖孙：", size=18.5, bold=True, color=C.PRIMARY_DARK, valign="middle", box_h=86, leading=1.0)
    C.add_formula(s, "s20-sub-f", r"v \in \mathrm{sub}(u) \iff \mathrm{dfn}[u] \le \mathrm{dfn}[v] \le \mathrm{out}[u]", 268, 496, 920, 70, size=21.0, color=C.PRIMARY_DARK)
    C.add_callout(s, "s20-call", 64, 598, 1152, 56, "这就是 DFS 序的统治力：**能拍成一维数组解决的子树题，绝不需要上重链剖分！**", tone="sky", size=18.5)
    M.save_slide(s, 25, "dfn_mapping")


def slide_21_dfn_stmt() -> None:
    s = M.make_slide(26, "05 · 母题三 DFS 序", "DFS 序 + 树状数组实战：单点改值与子树求和")
    with s.group("s21-l", bounds=Rect(64, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 422, "题", "题目模型与操作", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 10, 512, [
            "根为 `1` 的 `n` 点树，每个节点初值 `a[i]`",
            "操作 `1 u x`：将节点 `u` 的权值 **`+= x`**",
            "操作 `2 u`：查询**以 `u` 为根的子树权值和**",
            "数据规模：`n, m ≤ 10^{5}`，答案需开 **`long long`**",
        ], size=18.5, bullet_color="#10B981", space_after=15)
        C.add_card_in(g, 88, 446, 512, 102, tone="mint", radius=12)
        C.add_rich_text_in(g, 108, 446, 472, "复杂度目标：预处理 `O(n log n)`\n每次修改 / 子树查询严格 **`O(log n)`**", size=17.5, bold=True, color="#047857", align="center", valign="middle", box_h=102, leading=1.4)
    with s.group("s21-r", bounds=Rect(656, 152, 560, 422)) as g:
        by = M.card_with_badge(g, 656, 152, 560, 422, "√", "实测样例逐步核对", tone="sky", accent_top=C.PRIMARY)
        C.add_bullets_in(g, 680, by + 12, 512, [
            "初值：`a = [1, 2, 3, 4, 5]`，边 `1-2, 1-3, 2-4, 2-5`",
            "`2 2` → 子树 `{2, 4, 5}` = `2 + 4 + 5` = **`11`** √",
            "`2 1` → 整棵树 = `1 + 2 + 3 + 4 + 5` = **`15`** √",
            "`1 4 10` → `a[4]` 加 `10`（更新 `dfn[4]`！）",
            "`2 2` → `11 + 10` = **`21`** √",
        ], size=18.0, bullet_color=C.PRIMARY, space_after=12)
    C.add_callout(s, "s21-call", 64, 598, 1152, 56, "最大易错点：操作树状数组时下标必须是 **`dfn[u]` 和 `out[u]`**，千万别误传原始编号 `u`！", tone="pink", size=18.5)
    M.save_slide(s, 26, "dfn_stmt")


def build_part2() -> None:
    slide_11_tarjan_idea()
    slide_12_tarjan_trace()
    M.add_code_slide(
        17, "04 · Tarjan 代码 (1/5)", "Tarjan 离线 LCA：树边与询问挂接表", "tarjan_code1",
        M.TARJAN_CODE, "tarjan_lca.cpp", 1, 13, [5, 6, 7, 10],
        "两套独立前向星", ["`head/to/nex/tot` 存无向树", "`qh/qto/qid/qnex/qtot` 存询问", "`p[]` 并查集，`vis[]` 三色标记"],
        "为何用两套前向星？", "树边与询问条数都可达 `5 × 10^{5}`，用静态数组比 `vector<pair>` 省一半时间与内存！",
        "时刻区分树计数器 `tot` 与询问计数器 `qtot`，绝不混用。", "violet",
    )
    M.add_code_slide(
        18, "04 · Tarjan 代码 (2/5)", "Tarjan 离线 LCA：挂询函数与并查集路径压缩", "tarjan_code2",
        M.TARJAN_CODE, "tarjan_lca.cpp", 14, 26, [16, 17, 23, 24, 25],
        "并查集路径压缩", ["第 14–20 行：询问双向链式前向星", "第 21–26 行：标准路径压缩 `findFa`", "第 25 行：`return p[x] = findFa(p[x])`"],
        "为何只需路径压缩？", "因为 `p[v] = u` 合并方向必须**严格由儿子指向父亲**，绝不能按秩乱交换父子！",
        "血泪警告：Tarjan LCA 的并查集**禁止按秩合并交换根**！", "pink",
    )
    M.add_code_slide(
        19, "04 · Tarjan 代码 (3/5)", "Tarjan 离线 LCA：回溯合并与答题核心", "tarjan_code3",
        M.TARJAN_CODE, "tarjan_lca.cpp", 31, 46, [37, 42, 43, 45],
        "灵魂 4 行", ["第 37 行：儿子 `v` 退出后 `p[v] = u`", "第 42 行：仅当 `vis[v] == 2` 时答题", "第 45 行：全部处理完置 `vis[u] = 2`"],
        "vis[u] = 2 放的位置", "必须放在询问循环**后面**！否则如果在处理 `u` 之前就标成 `2`，别人查 `u` 会拿错根。",
        "顺序铁律：先递归儿子并 `p[v]=u` → 再答 `vis[v]==2` 的询问 → 最后 `vis[u]=2`！", "mint",
    )
    M.add_code_slide(
        20, "04 · Tarjan 代码 (4/5)", "Tarjan 离线 LCA：读树与主函数框架", "tarjan_code4",
        M.TARJAN_CODE, "tarjan_lca.cpp", 47, 60, [52, 57, 58],
        "读入无向树", ["`n` 点、`m` 询、指定根 `s`", "双向存树边 `add(u,v)` / `add(v,u)`", "记得根从 `s` 启动（不是写死 `1`！）"],
        "为什么常错在根 s？", "洛谷 P3379 题面指定树根为 **`s`**，习惯写 `tarjan(1, 0)` 会直接 WA！",
        "读完题面第一秒，先圈出「树根是 1 还是输入给的 `s`」！", "sky",
    )
    M.add_code_slide(
        21, "04 · Tarjan 代码 (5/5)", "Tarjan 离线 LCA：双向挂询与实测验收", "tarjan_code5",
        M.TARJAN_CODE, "tarjan_lca.cpp", 61, 73, [64, 65, 67, 69],
        "询问边界保护", ["第 64–65 行：特判 `u == v` 直接填 `u`", "第 67 行：双向 `addQ(u, v, i)` 与 `(v, u, i)`", "第 69 行：`tarjan(s, 0)` 一次答全"],
        "实测验收结果", "P3379 官方样例（`5 5 4`）：\n输出 **`4 4 1 4 4`** √\n`-Wall -Wextra -Werror` 零警告！",
        "73 行极速离线 LCA 模板！记住询问必须双向挂接且特判 `u == v`。", "mint",
    )
    slide_18_lca_cmp()
    slide_19_dfn_visual()
    slide_20_dfn_mapping()
    slide_21_dfn_stmt()
    M.add_code_slide(
        27, "05 · DFS 序代码 (1/5)", "DFS 序 + BIT：全局数组与建边", "dfn_code1",
        M.DFN_BIT_CODE, "dfn_bit.cpp", 1, 13, [6, 7],
        "极简数组组合", ["`dfn[]` 记录进门，`out[]` 记录出门", "`tim` 全局递增时间戳", "`bit[]` 用 `long long` 防爆"],
        "时间空间账本", "`n = 10^{5}` 仅占约 `4 MB` 内存，代码总量不到 70 行！",
        "记住：BIT 的下标范围是 `1..tim`（也就是 `1..n`）！", "sky",
    )
    M.add_code_slide(
        28, "05 · DFS 序代码 (2/5)", "DFS 序 + BIT：打时间戳与 BIT 更新", "dfn_code2",
        M.DFN_BIT_CODE, "dfn_bit.cpp", 14, 26, [16, 20, 24],
        "拍平子树只需 6 行", ["第 16 行：`dfn[u] = ++tim;`", "第 20 行：`out[u] = tim;`（不再加 1！）", "第 24 行：标准 `lowbit` 向上更新"],
        "为什么 out[u] 不 ++tim？", "不加 1 时区间 `[dfn[u], out[u]]` 长度**正好等于子树大小 `sz[u]`**，空间不浪费一倍！",
        "注意区别：`out[u] = tim` 是 DFS 序；欧拉序（第 45 讲）长度才是 `2n - 1`！", "mint",
    )
    M.add_code_slide(
        29, "05 · DFS 序代码 (3/5)", "DFS 序 + BIT：前缀查询与读点权", "dfn_code3",
        M.DFN_BIT_CODE, "dfn_bit.cpp", 27, 41, [30, 31, 41],
        "前缀求和", ["第 30–31 行：`i -= i & -i` 累加", "返回类型 `ll` 防大权值溢出", "先读入 `a[1..n]` 暂存点权"],
        "为何不边读 a[i] 边 upd？", "因为此时还没跑 `dfs(1, 0)`，节点 `i` 的时间戳 **`dfn[i]` 还没算出来！**",
        "一定要等 `dfs(1, 0)` 打完标之后，再把 `a[i]` 插进 `dfn[i]`！", "violet",
    )
    M.add_code_slide(
        30, "05 · DFS 序代码 (4/5)", "DFS 序 + BIT：建树打标并灌入初值", "dfn_code4",
        M.DFN_BIT_CODE, "dfn_bit.cpp", 42, 51, [46, 47, 49, 51],
        "三步标准初始化", ["读入 `n - 1` 条无向边", "第 49 行：跑 `dfs(1, 0)` 生成 `dfn/out`", "第 50–51 行：`upd(dfn[i], a[i])`"],
        "初始化复杂度", "逐点 `upd` 共 `O(n log n)`；若用前缀和 `O(n)` 建树还能更快！",
        "写完这 3 行再检查一遍：是 `upd(dfn[i], a[i])` 还是误写 `upd(i, a[i])`？", "sky",
    )
    M.add_code_slide(
        31, "05 · DFS 序代码 (5/5)", "DFS 序 + BIT：处理修改询问与实测验收", "dfn_code5",
        M.DFN_BIT_CODE, "dfn_bit.cpp", 52, 66, [60, 63],
        "双操作核心两行", ["第 60 行：单点加 → **`upd(dfn[u], x)`**", "第 63 行：子树和 → **`qry(out[u]) - qry(dfn[u] - 1)`**", "每次均 `O(log n)`！"],
        "实测验收结果", "样例 `5 4`（`a = 1..5`）：\n输出 **`11 15 21`** √\n`-Wall -Wextra -Werror` 零警告！",
        "一套 66 行 DFS 序 + BIT 通杀所有子树统计题！", "mint",
    )
