"""生成第 19 讲 PPTX：二叉树与树的常见算法（CinnamoFan 天空浅蓝白主题，46 页课堂投影大字版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_array_strip,
    add_arrow,
    add_badge_num,
    add_badge_title_row,
    add_blank_slide,
    add_bullets,
    add_callout,
    add_card,
    add_chip,
    add_circle,
    add_code_box,
    add_footer,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 46
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 19 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "19-二叉树与树的常见算法.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1305_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int lc[30], rc[30], hasFa[30];",
    "void dfs(int u)",
    "{",
    "    if (u == -1)",
    "        return;",
    "    cout << char(u + 'a');",
    "    dfs(lc[u]);",
    "    dfs(rc[u]);",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    memset(lc, -1, sizeof(lc));",
    "    memset(rc, -1, sizeof(rc));",
    "    int first = -1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        string s;",
    "        cin >> s;",
    "        int u = s[0] - 'a';",
    "        if (i == 1)",
    "            first = u;",
    "        if (s[1] != '*')",
    "            lc[u] = s[1] - 'a', hasFa[lc[u]] = 1;",
    "        if (s[2] != '*')",
    "            rc[u] = s[2] - 'a', hasFa[rc[u]] = 1;",
    "    }",
    "    int root = first;",
    "    for (int i = 0; i < 26; i++)",
    "        if ((lc[i] != -1 || rc[i] != -1) && !hasFa[i])",
    "            root = i;",
    "    dfs(root);",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

P1030_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "string inS, postS;",
    "void solve(int il, int ir, int pl, int pr)",
    "{",
    "    if (il > ir)",
    "        return;",
    "    char rt = postS[pr];",
    "    cout << rt;",
    "    int p = il;",
    "    while (inS[p] != rt)",
    "        p++;",
    "    int len = p - il;",
    "    solve(il, p - 1, pl, pl + len - 1);",
    "    solve(p + 1, ir, pl + len, pr - 1);",
    "}",
    "int main()",
    "{",
    "    cin >> inS >> postS;",
    "    int n = (int)inS.size();",
    "    solve(0, n - 1, 0, n - 1);",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

P3379_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 500000",
    "using namespace std;",
    "vector<int> g[Maxn + 5];",
    "int dep[Maxn + 5], up[Maxn + 5][20];",
    "void dfs(int u, int f)",
    "{",
    "    dep[u] = dep[f] + 1;",
    "    up[u][0] = f;",
    "    for (int k = 1; k <= 19; k++)",
    "        up[u][k] = up[up[u][k - 1]][k - 1];",
    "    for (int v : g[u])",
    "        if (v != f)",
    "            dfs(v, u);",
    "}",
    "int lca(int u, int v)",
    "{",
    "    if (dep[u] < dep[v])",
    "        swap(u, v);",
    "    for (int k = 19; k >= 0; k--)",
    "        if (dep[up[u][k]] >= dep[v])",
    "            u = up[u][k];",
    "    if (u == v)",
    "        return u;",
    "    for (int k = 19; k >= 0; k--)",
    "        if (up[u][k] != up[v][k])",
    "        {",
    "            u = up[u][k];",
    "            v = up[v][k];",
    "        }",
    "    return up[u][0];",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m, s;",
    "    cin >> n >> m >> s;",
    "    for (int i = 1; i < n; i++)",
    "    {",
    "        int u, v;",
    "        cin >> u >> v;",
    "        g[u].push_back(v);",
    "        g[v].push_back(u);",
    "    }",
    "    dfs(s, 0);",
    "    while (m--)",
    "    {",
    "        int a, b;",
    "        cin >> a >> b;",
    "        cout << lca(a, b) << '\\n';",
    "    }",
    "    return 0;",
    "}",
]


def _draw_node(slide, cx, cy, r, label, tone="sky", size=18):
    tn = T.TONES[tone]
    shp = add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.2)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, str(label),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )
    return shp


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：消除右侧空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(
            slide, x + 24, cy + 66, w - 44, h1 - 78, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, trigger, wrong, right, motto, tone="pink"):
    """结构化四栏避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 10, w - 44, num, title, tone=tone, r=16, num_size=16, title_size=21.5)

    band_y = y + 52
    band_h = h - 64
    specs = [
        ("触发原因", trigger, "slate", 252),
        ("错误写法", wrong, "pink", 268),
        ("正确写法", right, "mint", 316),
        ("自检口诀", motto, "amber", 232),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(slide, cx, band_y, bw, 28, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 16, bw, 12, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 28, label,
            size=16, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 30, bw - 20, band_h - 34, body,
            size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.22,
            code_color=tn["text"],
        )
        cx += bw + gap


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 19 讲", tone="sky", size=17)

    add_text(s, 72, 208, 630, 146, "二叉树与树的\n常见算法", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "Binary Tree, Diameter, Centroid & LCA", size=21, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 630, 74,
        "从四大遍历与还原出发，一路攻克\n子树大小、直径、重心与 **倍增 LCA** 四大核心！",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 540, 162, 42, "遍历与还原", tone="sky", size=17)
    add_chip(s, 248, 540, 164, 42, "直径与重心", tone="mint", size=17)
    add_chip(s, 426, 540, 152, 42, "倍增 LCA", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡（先线后点）
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 156, 424, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 764, 196, 424, 28, "`LCA(4, 5) = 2`  ·  子树 `sz[2] = 3`", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    nodes = {
        1: (976, 256),
        2: (880, 336),
        3: (1072, 336),
        4: (818, 422),
        5: (942, 422),
        6: (1072, 422),
    }
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6)]
    for u, v in edges:
        col = T.TONES["mint"]["strong"] if (u, v) in ((2, 4), (2, 5)) else T.CARD_BORDER
        add_line(s, nodes[u][0], nodes[u][1], nodes[v][0], nodes[v][1], color=col, width_px=2.8)
    # L形跳转示意（清晰绕过节点 2，先线后点）
    add_line(s, 792, 422, 772, 422, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_line(s, 772, 422, 772, 256, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_arrow(s, 772, 256, 946, 256, color=T.TONES["violet"]["strong"], width_px=2.2)
    add_text(s, 782, 228, 96, 24, "跳 2^{1} 步", size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    tones = {1: "sky", 2: "mint", 3: "white", 4: "pink", 5: "pink", 6: "white"}
    for u, (cx, cy) in nodes.items():
        _draw_node(s, cx, cy, 24, str(u), tone=tones[u], size=19)

    add_rect(s, 772, 466, 408, 56, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 784, 470, 384, 48,
        "任意跳 `k` 步 → 拆成二进制 **`2^{j}`** 连跳！",
        size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_chip(s, 772, 538, 408, 42, "配套：P1305 · P1030 · P3379 模板", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大模块？", kicker_size=18, title_size=38)

    cards = [
        ("01", "二叉树存储与遍历", "掌握 `2u / 2u+1` 与 `lc[] / rc[]`；\n熟练前/中/后序递归与层序 BFS。", "sky", 64, 152),
        ("02", "遍历序还原二叉树", "理解“必须有中序”才能唯一确定；\nAC 洛谷 P1305 与 P1030 经典题。", "violet", 656, 152),
        ("03", "一般树三大基础量", "DFS 求 `sz[]`、两次 DFS 求直径，\n一次 DFS 找重心 `maxPart <= n/2`。", "mint", 64, 358),
        ("04", "倍增 LCA 模板", "预处理 `up[u][k]`（`O(n log n)`），\n`O(log n)` 秒查最近公共祖先。", "amber", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 566, 1152, 78,
        "树是**最简洁、最常考**的图论结构！学透本讲，后续图论与树形 DP 就一路顺畅！",
        tone="sky", size=21,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


def slide_03_tree_properties(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 树的性质", "什么是树？牢记 4 条等价黄金性质", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 540, 414, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 492, 32, "`n = 7` 个节点，`n - 1 = 6` 条边", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    pos = {
        1: (334, 248),
        2: (218, 344),
        3: (450, 344),
        4: (148, 448),
        5: (286, 448),
        6: (392, 448),
        7: (516, 448),
    }
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]:
        is_path = (u, v) in ((1, 2), (2, 4), (1, 3), (3, 7))
        add_line(
            s, pos[u][0], pos[u][1], pos[v][0], pos[v][1],
            color=T.TONES["pink"]["strong"] if is_path else T.CARD_BORDER,
            width_px=3.2 if is_path else 2.2,
        )
    tones = {1: "sky", 2: "mint", 3: "mint", 4: "pink", 5: "white", 6: "white", 7: "pink"}
    for u, (cx, cy) in pos.items():
        _draw_node(s, cx, cy, 24, str(u), tone=tones[u], size=19)

    add_rect(s, 96, 496, 476, 48, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=10)
    add_text(s, 108, 500, 452, 40, "`4` 到 `7` 唯一路径：`4 - 2 - 1 - 3 - 7`", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    cards = [
        ("1", "边数固定为 `n - 1`", "有 `n` 个节点的树，边数**恰好 `n - 1`**。", "sky"),
        ("2", "任意两点路径唯一", "树既**连通**又**无环**，无第二条路可绕。", "mint"),
        ("3", "删任意 1 边 → 断 2 块", "每一条边都是“桥”，断掉立刻分裂。", "violet"),
        ("4", "加任意 1 边 → 成 1 环", "新增边把原来的唯一路径首尾闭合。", "amber"),
    ]
    for i, (num, title, desc, tone) in enumerate(cards):
        cy = 150 + i * 107
        add_card(s, 636, cy, 580, 93, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 658, cy + 12, 536, num, title, tone=tone, r=17, num_size=16, title_size=21.5)
        add_text(s, 706, cy + 52, 486, 32, desc, size=18.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 584, 1152, 64, "只要一个图满足「`n` 点、`n - 1` 边、连通」，它就**一定是树**！", tone="mint", size=21)
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_rooted_tree_terms(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 有根树术语", "指定一个根之后，记牢 6 个高频术语", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 520, 418, tone="white", radius=16, accent_top=T.PRIMARY)
    pos = {
        1: (356, 224),
        2: (246, 320),
        3: (466, 320),
        4: (182, 424),
        5: (310, 424),
        6: (416, 424),
        7: (520, 424),
    }
    for dy, lbl in [(224, "dep=1"), (320, "dep=2"), (424, "dep=3")]:
        add_line(s, 148, dy, 558, dy, color=T.LINE, width_px=1.6, dash=True)
        add_text(s, 76, dy - 14, 66, 28, lbl, size=16, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]:
        add_line(s, pos[u][0], pos[u][1], pos[v][0], pos[v][1], color=T.PRIMARY_LIGHT, width_px=2.6)
    nt = {1: "sky", 2: "mint", 3: "violet", 4: "white", 5: "white", 6: "white", 7: "amber"}
    for u, (cx, cy) in pos.items():
        _draw_node(s, cx, cy, 23, str(u), tone=nt[u], size=18.5)

    add_rect(s, 96, 480, 456, 66, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=12)
    add_text(
        s, 108, 488, 432, 50,
        "`2` 的子树 = `{2, 4, 5}`，大小 `sz[2] = 3`\n`4, 5, 6, 7` 没有儿子 → **叶子节点**",
        size=18, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    add_table(
        s, 616, 150, 600, 418,
        headers=["术语", "通俗含义", "常用数组"],
        rows=[
            ["**根** `root`", "指定的最高起点", "`dep[root] = 1`"],
            ["**父亲 / 儿子**", "往根 1 步 / 往下 1 步", "`fa[u]`"],
            ["**叶子**", "没有儿子的节点", "`deg == 1` (非根)"],
            ["**深度**", "根到 `u` 经过的点数", "`dep[u]`"],
            ["**祖先 / 子树**", "根到 `u` 路径 / `u` 及后代", "`up[u][k]` / `sz[u]`"],
        ],
        col_widths=[166, 250, 184],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_callout(
        s, 64, 588, 1152, 62,
        "竞赛统一约定：**`dep[root] = 1`**，`0` 号点作虚哨兵（`dep[0] = 0`），倍增 LCA 防跳出界！",
        tone="mint", size=20.5,
    )
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_tree_check(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 概念快检", "树的 3 个高频推论，做题一眼看穿", kicker_size=18, title_size=38)

    items = [
        ("1", "所有节点的度数之和", "每条边连 2 点，贡献 **2 度**。\n因此树的总度数必为：\n**`sum deg(u) = 2 × (n - 1)`**", "sky", 64),
        ("2", "有根树为何不用 `vis[]`？", "每个节点有且只有 **1 个父亲**。\n从根向下只走儿子 `lc / rc`，\n**绝对不会回头**，也不会遇到环。", "mint", 456),
        ("3", "无根树 DFS 防回头", "每条无向边存 `u-v` 与 `v-u`。\n遍历邻居时只须加一句拦截：\n**`if (v == fa) continue;`**", "violet", 848),
    ]
    for num, title, body, tone, x in items:
        add_card(s, x, 154, 368, 286, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, 178, 328, num, title, tone=tone, r=19, num_size=17, title_size=21.5)
        add_text(s, x + 24, 240, 320, 176, body, size=19.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_card(s, 64, 466, 1152, 174, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 486, 1092, 34, "随堂小测：算一算这棵树有多少条边 / 多少个叶子？", size=22.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 94, 530, 1092, 94, [
        "一棵树有 `100` 个节点 → 一定有 **`99`** 条边；若把它删掉 `3` 条边，恰好裂成 **`4`** 个连通块。",
        "只有 `2` 个节点时，度数为 `1` 的节点有 `2` 个；判断非根叶子常用 **`g[u].size() == 1 && u != root`**！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.32)
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_btree_array(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 二叉树存储 (1/2)", "完全二叉树：下标公式 `2u` 与 `2u + 1`", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 416, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 504, 30, "完全二叉树（编号从 `1` 开始）", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    bp = {
        1: (344, 248),
        2: (224, 336),
        3: (464, 336),
        4: (164, 434),
        5: (284, 434),
        6: (404, 434),
    }
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6)]:
        add_line(s, bp[u][0], bp[u][1], bp[v][0], bp[v][1], color=T.PRIMARY_LIGHT, width_px=2.6)
    lbls = {1: "1:A", 2: "2:B", 3: "3:C", 4: "4:D", 5: "5:E", 6: "6:F"}
    for u, (cx, cy) in bp.items():
        _draw_node(s, cx, cy, 27, lbls[u], tone="sky" if u == 1 else ("mint" if u <= 3 else "white"), size=16.5)

    add_array_strip(
        s, 0, 500, ["-", "A", "B", "C", "D", "E", "F"],
        cell_w=64, cell_h=46, gap=8,
        indices=["0", "1", "2", "3", "4", "5", "6"],
        tones=["slate", "sky", "mint", "mint", "white", "white", "white"],
        size=19, index_size=16, center_in=(64, 560),
    )

    add_card(s, 656, 150, 560, 212, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 684, 174, 504, 32, "3 条铁律（堆、线段树全靠它）", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 218, 504, 128, [
        "根放在下标 **`1`**（不放 `0`）。",
        "节点 `u` 的左儿子 **`2u`**，右儿子 **`2u + 1`**。",
        "节点 `u` 的父亲 **`u / 2`**（向下取整）。",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=8)

    add_card(s, 656, 384, 560, 182, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 408, 504, 32, "致命缺点：链状退化树！", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 452, 504, 98, [
        "若每个点只有右儿子（1 条长链）：",
        "第 `k` 个点下标达到 **`2^{k} - 1`** → **`n = 40` 就爆内存！**",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=8)

    add_callout(s, 64, 588, 1152, 62, "满/完全二叉树（堆、线段树）才用 **`2u / 2u + 1`**；普通输入二叉树绝不能硬套！", tone="amber", size=20.5)
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_btree_lc_rc(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 二叉树存储 (2/2)", "任意二叉树：`lc[] / rc[]` 与 `struct` 写法", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680,
        [
            "int lc[Maxn + 5], rc[Maxn + 5];",
            "// 等价结构体写法：",
            "struct Node",
            "{",
            "    int lc, rc;",
            "};",
            "Node tr[Maxn + 5];",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    int l, r;",
            "    cin >> l >> r;",
            "    lc[i] = l, rc[i] = r;",
            "}",
        ],
        title="btree_store.cpp", hl_lines=[1, 5, 12],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 770, 150, 446, 429.5, 20,
        ("1", "为什么不写指针？", [
            "静态数组零 `new/delete`。",
            "下标 `0` 或 `-1` 判空更直观。",
            "空间严格 **`O(n)`**，不爆栈不漏内存。",
        ], "mint"),
        ("2", "两种写法怎么选？", [
            "只有左右儿子：双数组最简洁。",
            "还带权值/标记：用 `struct Node` 打包！",
        ], "sky"),
    )

    add_callout(s, 64, 594, 1152, 56, "竞赛口诀：完全二叉树用 **`2u / 2u + 1`**，任意输入二叉树用 **`lc[u] / rc[u]`**！", tone="sky", size=20.5)
    add_footer(s, 7, TOTAL, LABEL, size=15)


def slide_08_four_traversals(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 四大遍历概览", "区别只有一句话：“什么时候访问根节点”", kicker_size=18, title_size=38)

    add_card(s, 64, 148, 1152, 188, tone="white", radius=16, accent_top=T.PRIMARY)
    tpos = {
        "A": (640, 194),
        "B": (480, 250),
        "C": (800, 250),
        "D": (400, 304),
        "E": (560, 304),
        "F": (720, 304),
    }
    for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), ("C", "F")]:
        add_line(s, tpos[u][0], tpos[u][1], tpos[v][0], tpos[v][1], color=T.PRIMARY_LIGHT, width_px=2.6)
    t_tone = {"A": "sky", "B": "mint", "C": "violet", "D": "white", "E": "white", "F": "white"}
    for lbl, (cx, cy) in tpos.items():
        _draw_node(s, cx, cy, 20, lbl, tone=t_tone[lbl], size=17.5)

    add_text(s, 96, 178, 280, 128, "DFS 遍历铁律：\n永远 **先左后右**\n区别只在 **根的位置**！", size=20, color=T.TEXT_SUB, line_spacing=1.55)
    add_text(s, 908, 178, 280, 128, "BFS 层序遍历：\n按深度 **逐层输出**\n借助 `queue` 实现。", size=20, color=T.TEXT_SUB, line_spacing=1.55)

    add_table(
        s, 64, 354, 1152, 290,
        headers=["遍历方式", "访问顺序", "示例树结果", "核心特征 / 用途"],
        rows=[
            ["**前序** Preorder", "**根** → 左 → 右", "`A B D E C F`", "第 1 个一定是根"],
            ["**中序** Inorder", "左 → **根** → 右", "`D B E A F C`", "根劈开左右子树"],
            ["**后序** Postorder", "左 → 右 → **根**", "`D E B F C A`", "最后 1 个是根，算 `sz[]`"],
            ["**层序** Level", "逐层从左到右", "`A B C D E F`", "BFS 队列，求最小深度"],
        ],
        col_widths=[240, 232, 230, 450],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet", "amber"],
    )
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_traversal_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 三大 DFS 手推", "同一棵树，把 `cout` 挪个位置就换一种顺序", kicker_size=18, title_size=38)

    rows = [
        ("1", "前序：进门就打印", ["A", "B", "D", "E", "C", "F"], ["sky", "mint", "white", "white", "violet", "white"], "先输出根 **`A`**，再递归左 `BDE`，最后右 `CF`", "sky"),
        ("2", "中序：左完才打印", ["D", "B", "E", "A", "F", "C"], ["white", "mint", "white", "sky", "white", "violet"], "左子树 **`DBE`** 全在 `A` 左，右子树 **`FC`** 全在 `A` 右", "mint"),
        ("3", "后序：出门才打印", ["D", "E", "B", "F", "C", "A"], ["white", "white", "mint", "white", "violet", "sky"], "左右儿子全汇总完，最后才轮到根 **`A`**", "violet"),
    ]
    for i, (num, title, seq, tns, note, tone) in enumerate(rows):
        y = 152 + i * 164
        add_card(s, 64, y, 1152, 146, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 90, y + 20, 430, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, 140, y + 74, 490, 52, note, size=19, color=T.TEXT_SUB, line_spacing=1.32, valign=MSO_ANCHOR.MIDDLE)
        add_array_strip(
            s, 650, y + 48, seq, cell_w=76, cell_h=56, gap=12,
            indices=["1", "2", "3", "4", "5", "6"],
            tones=tns, size=22, index_size=16,
        )
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_dfs_templates(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · DFS 遍历模板", "前 / 中 / 后序递归代码（只差 1 行位置）", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 680,
        [
            "void preorder(int u)  // 根-左-右",
            "{",
            "    if (!u) return;",
            "    cout << u << ' ';",
            "    preorder(lc[u]);",
            "    preorder(rc[u]);",
            "}",
            "void inorder(int u)   // 左-根-右",
            "{",
            "    if (!u) return;",
            "    inorder(lc[u]);",
            "    cout << u << ' ';",
            "    inorder(rc[u]);",
            "}",
            "void postorder(int u) // 左-右-根",
            "{",
            "    if (!u) return;",
            "    postorder(lc[u]);",
            "    postorder(rc[u]);",
            "    cout << u << ' ';",
            "}",
        ],
        title="dfs_orders.cpp", hl_lines=[4, 12, 20],
        size_px=17.5, line_h_px=21.8, head_h=34, pad_y=8, title_size=16,
    )

    _add_dual_cards(
        s, 770, 146, 446, 507.8, 20,
        ("1", "三个函数共用同一套骨", [
            "空节点直接 `if (!u) return;`。",
            "每个节点恰好被访问 **1 次**。",
            "时间复杂度严格 **`O(n)`**。",
        ], "sky"),
        ("2", "后序是树形 DP 的灵魂", [
            "先递归拿完左右儿子的信息，",
            "回溯时再合并更新自己：",
            "`sz[u] = sz[l] + sz[r] + 1;`",
        ], "mint"),
    )
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_level_order_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 层序遍历 BFS", "用队列 `queue` 逐层扩散，先来的先出队", kicker_size=18, title_size=38)

    steps = [
        ("1", "起点入队", ["A"], "A", "sky"),
        ("2", "弹 `A`，推 `B C`", ["B", "C"], "A → B", "mint"),
        ("3", "弹 `B`，推 `D E`", ["C", "D", "E"], "A B → C", "violet"),
        ("4", "弹 `C`，推 `F`", ["D", "E", "F"], "A B C D E F", "amber"),
    ]
    for i, (num, title, q_items, out_txt, tone) in enumerate(steps):
        x = 64 + i * 294
        add_card(s, x, 152, 272, 344, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 16, 174, 240, num, title, tone=tone, r=17, num_size=16, title_size=20)
        add_text(s, x + 16, 232, 240, 28, "当前队列（左队头）", size=17, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)
        q_tones = [tone] + ["white"] * (len(q_items) - 1)
        add_array_strip(
            s, 0, 282, q_items, cell_w=64, cell_h=54, gap=10,
            tones=q_tones, size=22, center_in=(x, 272),
        )
        add_rect(s, x + 18, 378, 236, 92, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=12)
        add_text(s, x + 28, 388, 216, 26, "累计输出", size=16.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 28, 418, 216, 40, out_txt, size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(
        s, 64, 524, 1152, 118,
        "为什么层序遍历能**按层输出**？\n因为 `dep = d` 的节点总是**先于** `dep = d + 1` 的孩子入队，FIFO 队列天然维护了深度单调性！",
        tone="sky", size=20.5,
    )
    add_footer(s, 11, TOTAL, LABEL, size=15)


def slide_12_level_order_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 层序遍历模板", "队列 BFS 模板：判空、入队、左右儿子依次推", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680,
        [
            "void bfs(int root)",
            "{",
            "    if (!root)",
            "        return;",
            "    queue<int> q;",
            "    q.push(root);",
            "    while (!q.empty())",
            "    {",
            "        int u = q.front();",
            "        q.pop();",
            "        cout << u << ' ';",
            "        if (lc[u]) q.push(lc[u]);",
            "        if (rc[u]) q.push(rc[u]);",
            "    }",
            "}",
        ],
        title="level_order.cpp", hl_lines=[3, 6, 12, 13],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 770, 150, 446, 465.0, 20,
        ("1", "防漏细节", [
            "第 3 行必须判 `if (!root)`！",
            "空树 `root = 0` 入队会多输出 `0`。",
            "左右儿子也要判非空再 `push`。",
        ], "amber"),
        ("2", "何时选 BFS 而非 DFS？", [
            "求**最小深度**或**逐层统计**。",
            "树极深（链状 `n = 10^{6}`）防递归爆栈。",
        ], "mint"),
    )
    add_footer(s, 12, TOTAL, LABEL, size=15)


def slide_13_p1305_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 思路", "洛谷 P1305：新二叉树（建树 + 前序遍历）", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 326, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述（`1 <= n <= 26`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 226, [
        "给出 `n` 行，每行 **3 个字符**：`u l r`。",
        "字母为小写 `'a'..'z'`，表示节点名。",
        "`'*'` 表示该儿子**为空**（不存在）。",
        "输出这棵二叉树的**前序遍历**。",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 656, 152, 560, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "样例手推（`n = 6`）", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 684, 218, 210, 186,
        "输入：\n`a b c`\n`b d i`\n`c j *`\n`d * *`\n`i * *`\n`j * *`",
        size=18.5, color=T.TEXT, latin_family=T.F_CODE, line_spacing=1.14,
    )

    sp = {
        "a": (1026, 240),
        "b": (952, 308),
        "c": (1100, 308),
        "d": (908, 378),
        "i": (996, 378),
        "j": (1062, 378),
    }
    for u, v in [("a", "b"), ("a", "c"), ("b", "d"), ("b", "i"), ("c", "j")]:
        add_line(s, sp[u][0], sp[u][1], sp[v][0], sp[v][1], color=T.TONES["mint"]["strong"], width_px=2.6)
    for lbl, (cx, cy) in sp.items():
        _draw_node(s, cx, cy, 21, lbl, tone="sky" if lbl == "a" else "white", size=18)

    add_rect(s, 684, 418, 504, 44, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 696, 420, 480, 40, "前序输出：**`abdicj`**（根 `a` → `bdi` → `cj`）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 512, 1152, 120,
        "核心坑点：**输入不一定按根先出现！** 即使第一行不是根，我们也要稳稳找出真正的根节点！",
        tone="amber", size=21.5,
    )
    add_footer(s, 13, TOTAL, LABEL, size=15)


def slide_14_p1305_modeling(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 建模", "字母映射 `0..25`，用 **`-1` 判空** + **`hasFa[]` 找根**", kicker_size=18, title_size=38)

    cards = [
        ("1", "为什么不能用 `0` 代表空？", [
            "`'a' - 'a' == 0` 是**合法节点**！",
            "若把空也记成 `0`，遇到 `'a'` 就会提前 `return`！",
            "统一初始化 **`memset(lc, -1, sizeof(lc));`**。",
        ], "pink", 64),
        ("2", "乱序输入也能稳找根", [
            "读到非空儿子 `x`，标记 **`hasFa[x] = 1`**。",
            "扫描 `'a'..'z'`：有孩子且 **`!hasFa[i]`** 就是根。",
            "再用 `first` 兜底 **`n = 1` 且无孩子** 的边界！",
        ], "sky", 656),
    ]
    for num, title, items, tone, x in cards:
        add_card(s, x, 154, 560, 290, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, 178, 508, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_bullets(s, x + 28, 240, 504, 180, items, size=20, bullet_color=T.TONES[tone]["strong"], space_after=12, line_spacing=1.34)

    add_card(s, 64, 470, 1152, 168, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 492, 1088, 32, "字母与下标双向转换", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_array_strip(
        s, 0, 558, ["a:0", "b:1", "c:2", "d:3", "...", "i:8", "j:9", "...", "z:25"],
        cell_w=98, cell_h=52, gap=12,
        tones=["sky", "white", "white", "white", "slate", "white", "white", "slate", "amber"],
        size=18.5, center_in=(64, 1152),
    )
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_p1305_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码 (1/3)", "P1305 完整代码：数组定义与前序 `dfs(u)`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, P1305_CODE[:11],
        title="p1305.cpp (1/3 · dfs)", hl_lines=[3, 6, 8, 9, 10],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=12, title_size=16, h=390,
    )
    _add_dual_cards(
        s, 770, 150, 446, 390, 20,
        ("1", "全局数组开到 `30`", [
            "只有 26 个小写字母，",
            "`30` 够用且清零方便。",
        ], "sky"),
        ("2", "`dfs(u)` 四行搞定", [
            "`u == -1` 立即返回。",
            "先印 `char(u + 'a')`，再左右。",
        ], "mint"),
    )
    add_callout(s, 64, 566, 1152, 74, "注意还原字符时写 **`char(u + 'a')`**，否则 `cout` 会直接打印数字 `0, 1, 2...`！", tone="amber", size=20.5)
    add_footer(s, 15, TOTAL, LABEL, size=15)


def slide_16_p1305_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码 (2/3)", "P1305 完整代码：`-1` 初始化与读入建树", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 680, P1305_CODE[11:30],
        title="p1305.cpp (2/3 · 建树)", hl_lines=[5, 6, 13, 14, 16, 18],
        size_px=17.5, line_h_px=24.0, head_h=34, pad_y=10, start_ln=12, title_size=16,
    )
    _add_dual_cards(
        s, 770, 146, 446, 510.0, 20,
        ("1", "`memset` 写 `-1` 很安全", [
            "`memset` 按字节填 `0xFF`，",
            "恰好拼出 `int` 补码 **`-1`**！",
            "`0` 和 `-1` 是最安全的初值。",
        ], "sky"),
        ("2", "同步标记 `hasFa[]`", [
            "只要 `s[1]` 不是 `'*'`，",
            "记录左儿子并标 **`hasFa = 1`**。",
            "右儿子 `s[2]` 同理处理。",
        ], "mint"),
    )
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_p1305_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码 (3/3)", "P1305 完整代码：找根 `root` 与输出", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 710, P1305_CODE[30:],
        title="p1305.cpp (3/3 · 找根输出)", hl_lines=[1, 3, 4, 5],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=12, start_ln=31, title_size=16, h=308,
    )
    _add_dual_cards(
        s, 796, 152, 420, 308, 18,
        ("1", "`first` 兜底 `n = 1`", [
            "单点树没有边、无孩子，",
            "直接取 `first` 为根。",
        ], "amber"),
        ("2", "时间与空间复杂度", [
            "建树与 DFS 均 **`O(n)`**。",
            "字母表固定，空间 **`O(1)`**。",
        ], "mint"),
    )
    add_callout(
        s, 64, 496, 1152, 134,
        "自检：第 33 行 `(lc[i] != -1 || rc[i] != -1)` 不能漏！\n否则未出现过的字母（如 `'z'`）也满足 `!hasFa[i]`，会被误判成根节点！",
        tone="pink", size=20.5,
    )
    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_reconstruct_yes(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 遍历序还原 (1/2)", "核心定理：必须有 **中序** 才能劈开左右子树！", kicker_size=18, title_size=38)

    rows = [
        ("1", "前序 + 中序", "前序**第 1 个**是根 → 去中序劈开左右！", "sky"),
        ("2", "后序 + 中序", "后序**最后 1 个**是根 → 去中序劈开左右！", "mint"),
        ("3", "层序 + 中序", "层序靠前的点是根 → 用中序下标分左右！", "violet"),
    ]
    for i, (num, title, desc, tone) in enumerate(rows):
        y = 152 + i * 138
        add_card(s, 64, y, 1152, 118, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 92, y + 20, 320, num, title, tone=tone, r=20, num_size=18, title_size=24)
        add_rect(s, 418, y + 22, 2, 74, fill=T.LINE, border=None)
        add_text(s, 452, y + 20, 728, 78, desc, size=21.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3)

    add_callout(
        s, 64, 578, 1152, 72,
        "分工口诀：**前/后序负责“找根”**，**中序负责“劈开左子树和右子树”**，缺一不可！",
        tone="mint", size=21,
    )
    add_footer(s, 18, TOTAL, LABEL, size=15)


def slide_19_reconstruct_no(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 遍历序还原 (2/2)", "反例：**前序 + 后序** 无法唯一确定二叉树！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 178, 504, 34, "最小反例：前序 `AB` · 后序 `BA`", size=22.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 树 1: A 左儿子 B
    add_line(s, 232, 286, 172, 392, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_node(s, 232, 286, 26, "A", tone="pink", size=20)
    _draw_node(s, 172, 392, 26, "B", tone="white", size=20)
    add_text(s, 128, 434, 160, 32, "`B` 是左儿子", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 314, 320, 60, 40, "vs", size=24, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER)

    # 树 2: A 右儿子 B
    add_line(s, 456, 286, 516, 392, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_node(s, 456, 286, 26, "A", tone="pink", size=20)
    _draw_node(s, 516, 392, 26, "B", tone="white", size=20)
    add_text(s, 404, 434, 160, 32, "`B` 是右儿子", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 656, 152, 560, 356, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 684, 180, 504, 34, "什么时候前序 + 后序才唯一？", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 684, 234, 504, 230, [
        "两棵树的前序都是 **`AB`**，后序都是 **`BA`**！",
        "因为只有一个儿子时，前/后序分不清它在左还是在右。",
        "结论：只有**满二叉树**（每点 0 或 2 个儿子），前 + 后才唯一。",
        "拓展：若有 `k` 个单儿子点，共有 **`2^{k}`** 种合法树形！",
    ], size=19.8, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.34)

    add_callout(s, 64, 540, 1152, 92, "考场结论：没有**中序遍历**就无法唯一还原普通二叉树！（洛谷 P1229 正是统计 `2^{k}`！）", tone="sky", size=21)
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_p1030_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 手推", "洛谷 P1030：中序 `BADC` + 后序 `BDCA` 求前序", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 412, tone="white", radius=16, accent_top=T.PRIMARY)

    add_text(s, 96, 200, 96, 48, "中序", size=21, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 200, 196, ["B", "A", "D", "C"], cell_w=72, cell_h=56, gap=10, indices=["0", "1", "2", "3"], tones=["mint", "pink", "sky", "sky"], size=22, index_size=16)

    add_text(s, 96, 294, 96, 48, "后序", size=21, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 200, 290, ["B", "D", "C", "A"], cell_w=72, cell_h=56, gap=10, indices=["0", "1", "2", "3"], tones=["mint", "sky", "sky", "pink"], size=22, index_size=16)

    add_bullets(s, 96, 382, 660, 160, [
        "后序末尾 **`A`** 是根 → 输出 `A`，中序 `A` 在 `p = 1`。",
        "左子树（长 `1`）：中 `B` · 后 `B` → 输出 `B`。",
        "右子树（长 `2`）：中 `DC` · 后 `DC` → 根 `C`，再左 `D`。",
    ], size=20, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.32)

    # 右侧还原树（先线后点）
    add_rect(s, 796, 178, 384, 344, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=14)
    add_text(s, 816, 194, 344, 30, "还原出的二叉树", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    rp = {"A": (988, 266), "B": (900, 356), "C": (1076, 356), "D": (1018, 446)}
    for u, v in [("A", "B"), ("A", "C"), ("C", "D")]:
        add_line(s, rp[u][0], rp[u][1], rp[v][0], rp[v][1], color=T.PRIMARY, width_px=2.8)
    for lbl, (cx, cy) in rp.items():
        _draw_node(s, cx, cy, 24, lbl, tone="pink" if lbl == "A" else ("mint" if lbl == "B" else "sky"), size=19)
    add_text(s, 816, 480, 344, 30, "前序结果：**`ABCD`**", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 586, 1152, 64, "关键发现：不需要真的把树建出来，递归时**先打印根 `rt`** 就是前序遍历！", tone="mint", size=21)
    add_footer(s, 20, TOTAL, LABEL, size=15)


def slide_21_p1030_bounds(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 推导", "牢记左长 `len = p - il`，4 个区间边界一次写对", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 346, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 34, "后序 + 中序 → 递归区间", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 88, 228, 512, 222,
        headers=["子树", "中序区间", "后序区间"],
        rows=[
            ["**左子树**", "`[il, p-1]`", "`[pl, pl+len-1]`"],
            ["**根**", "`p`", "`pr` (已输出)"],
            ["**右子树**", "`[p+1, ir]`", "`[pl+len, pr-1]`"],
        ],
        col_widths=[116, 154, 242],
        header_size=18.5, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "pink", "sky"],
    )

    add_card(s, 656, 152, 560, 346, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 178, 504, 34, "变式：前序 + 中序 → 求后序？", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 230, [
        "只须改动 **3 处**：",
        "1. 根改前序开头：**`rt = preS[pl]`**。",
        "2. 左 `[pl+1, pl+len]`、右 `[pl+len+1, pr]`。",
        "3. **`cout << rt;`** 移到两句递归之后！",
    ], size=19.2, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.34)

    add_callout(s, 64, 526, 1152, 110, "检查区间长度是否相等！左子树：`(pl + len - 1) - pl + 1 = len = (p - 1) - il + 1`（相等）；\n右子树：`(pr - 1) - (pl + len) + 1 = pr - pl - len`，正好等于中序 `ir - (p + 1) + 1`！", tone="mint", size=19.8)
    add_footer(s, 21, TOTAL, LABEL, size=15)


def slide_22_p1030_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (1/2)", "P1030 完整代码：分治递归函数 `solve()`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 680, P1030_CODE[:16],
        title="p1030.cpp (1/2 · solve)", hl_lines=[6, 8, 9, 13, 14, 15],
        size_px=18.0, line_h_px=26.2, head_h=36, pad_y=12, title_size=16,
    )
    _add_dual_cards(
        s, 770, 146, 446, 479.2, 20,
        ("1", "递归出口 `il > ir`", [
            "区间为空代表没有这棵子树，",
            "直接 `return;` 无需特判长度 1。",
        ], "sky"),
        ("2", "顺序决定输出序", [
            "第 9 行先输出 `rt` → 前序！",
            "第 14–15 行再按**左、右**递归。",
            "左长 `len` → 右起点 **`pl + len`**！",
        ], "mint"),
    )
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_p1030_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (2/2)", "P1030 完整代码：`main()` 与复杂度进阶", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1030_CODE[16:],
        title="p1030.cpp (2/2 · main)", hl_lines=[3, 4, 5],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=17, title_size=16, h=308,
    )
    _add_dual_cards(
        s, 770, 152, 446, 308, 18,
        ("1", "0-indexed 全闭区间", [
            "`solve(0, n - 1, 0, n - 1)`，",
            "与 `string` 下标天然对齐。",
        ], "sky"),
        ("2", "复杂度提示", [
            "每次线性找 `p`：最坏 **`O(n^{2})`**。",
            "本题 `n <= 8`，毫秒级 AC！",
        ], "mint"),
    )
    add_callout(
        s, 64, 496, 1152, 134,
        "进阶优化：若题目扩大到 `n = 10^{5}`，提前用 `pos[rt]` 数组记录每个值在中序的下标，\n就能把查找 `p` 从 `O(n)` 压到 **`O(1)`**，总复杂度直接降到 **`O(n)`**！",
        tone="violet", size=20.5,
    )
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_general_tree_dfs(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 无根一般树", "`vector<int> g[]` 双向存边 + `dfs(u, f)` 防回头", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680,
        [
            "vector<int> g[Maxn + 5];",
            "int sz[Maxn + 5], dep[Maxn + 5];",
            "void dfs(int u, int f)",
            "{",
            "    sz[u] = 1;            // 先算自己",
            "    dep[u] = dep[f] + 1;",
            "    for (int v : g[u])",
            "    {",
            "        if (v == f)       // 别走回父亲",
            "            continue;",
            "        dfs(v, u);",
            "        sz[u] += sz[v];   // 回溯汇总",
            "    }",
            "}",
        ],
        title="tree_dfs.cpp", hl_lines=[5, 9, 10, 12],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 770, 150, 446, 445.0, 20,
        ("1", "为什么要双向存边？", [
            "题目常不告诉谁是父亲。",
            "`g[u].push_back(v);`",
            "`g[v].push_back(u);`",
        ], "sky"),
        ("2", "为什么不用 `vis[]`？", [
            "树没有环，唯一会撞的旧点",
            "就是刚走过来的父亲 `f`。",
            "主函数调用 **`dfs(root, 0)`**！",
        ], "mint"),
    )
    add_callout(s, 64, 608, 1152, 48, "一棵 `n` 个点的无根树，只要任选一个点 `root` 跑 `dfs(root, 0)`，立刻变成有根树！", tone="amber", size=19.8)
    add_footer(s, 24, TOTAL, LABEL, size=15)


def slide_25_subtree_size(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 子树大小 `sz[]`", "回溯汇总：`sz[u] = 1 + sum sz[child]`", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 580, 420, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    gp = {
        1: (354, 232),
        2: (224, 336),
        3: (354, 336),
        4: (484, 336),
        5: (162, 448),
        6: (286, 448),
    }
    sz_txt = {1: "sz=6", 2: "sz=3", 3: "sz=1", 4: "sz=1", 5: "sz=1", 6: "sz=1"}
    for u, v in [(1, 2), (1, 3), (1, 4), (2, 5), (2, 6)]:
        col = T.TONES["pink"]["strong"] if (u, v) == (1, 2) else T.CARD_BORDER
        add_line(s, gp[u][0], gp[u][1], gp[v][0], gp[v][1], color=col, width_px=3.6 if (u, v) == (1, 2) else 2.4)
    for u, (cx, cy) in gp.items():
        _draw_node(s, cx, cy, 24, str(u), tone="mint" if u == 2 else ("sky" if u == 1 else "white"), size=18.5)
        if u == 1:
            add_text(s, cx + 30, cy - 14, 72, 28, sz_txt[u], size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        elif u == 2:
            add_text(s, cx - 102, cy - 14, 72, 28, sz_txt[u], size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        else:
            add_text(s, cx - 36, cy + 28, 72, 28, sz_txt[u], size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 96, 508, 516, 44, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=10)
    add_text(s, 108, 510, 492, 40, "断边 `(1, 2)`：下面 `sz[2] = 3`，上面 `6 - 3 = 3`", size=18, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    cards = [
        ("1", "子树的万能基础量", "求子树节点数、叶到根聚合、**树形 DP** 全靠它。", "sky"),
        ("2", "每条边的“流量”公式", "树上所有点对路径经过边 `(fa, v)` 的次数：\n**`sz[v] × (n - sz[v])`**（务必开 `ll`！）。", "pink"),
        ("3", "通向重心的钥匙", "删点 `u` 后，头顶连通块大小就是 **`n - sz[u]`**。", "mint"),
    ]
    for i, (num, title, desc, tone) in enumerate(cards):
        cy = 150 + i * 145
        add_card(s, 676, cy, 540, 129, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 698, cy + 16, 496, num, title, tone=tone, r=18, num_size=16.5, title_size=22)
        add_text(s, 748, cy + 58, 444, 58, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.32, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 590, 1152, 58, "细节：累加 `sz[u] += sz[v];` 必须写在递归 **`dfs(v, u);` 之后**（后序汇总）！", tone="sky", size=20.5)
    add_footer(s, 25, TOTAL, LABEL, size=15)


def slide_26_diameter_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 树的直径 (1/3)", "树上最长简单路径：经典“两次 DFS”手推", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 590, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 176, 542, 30, "示例（边权全为 `1`）：直径 = **`4`**", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    dp = {
        1: (359, 254),
        2: (242, 344),
        3: (476, 344),
        4: (166, 448),
        5: (314, 448),
        6: (542, 448),
    }
    dia_edges = {(4, 2), (2, 1), (1, 3), (3, 6)}
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6)]:
        is_d = (u, v) in dia_edges or (v, u) in dia_edges
        add_line(
            s, dp[u][0], dp[u][1], dp[v][0], dp[v][1],
            color=T.TONES["pink"]["strong"] if is_d else T.CARD_BORDER,
            width_px=4.0 if is_d else 2.2,
        )
    for u, (cx, cy) in dp.items():
        tone = "pink" if u in (4, 6) else ("amber" if u in (1, 2, 3) else "white")
        _draw_node(s, cx, cy, 24, str(u), tone=tone, size=19)

    add_rect(s, 96, 496, 526, 46, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=10)
    add_text(s, 108, 498, 502, 42, "最长路径：**`4 → 2 → 1 → 3 → 6`**（共 4 条边）", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    steps = [
        ("1", "第 1 趟 DFS（从任意点 `1` 出发）", "记录距离 `1` 最远的点 **`a = 4`**（距离 `2`）。\n结论：`a` **必是某条直径的端点**！", "sky"),
        ("2", "第 2 趟 DFS（从 **`a = 4`** 出发）", "记录距离 `4` 最远的点 **`b = 6`**（距离 **`4`**）。\n得到的 `maxD = 4` 就是树的直径！", "mint"),
    ]
    for i, (num, title, desc, tone) in enumerate(steps):
        y = 152 + i * 212
        add_card(s, 684, y, 532, 196, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 708, y + 20, 484, num, title, tone=tone, r=19, num_size=17, title_size=22)
        add_text(s, 758, y + 76, 434, 100, desc, size=20, color=T.TEXT_SUB, line_spacing=1.48)

    add_callout(s, 64, 588, 1152, 62, "时间复杂度 **`O(n)`**（两趟 DFS），比枚举点对 `O(n^{2})` 快了整整一个量级！", tone="sky", size=20.5)
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_diameter_proof(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 树的直径 (2/3)", "反证证明：为什么最远点 `a` 必是直径端点？", kicker_size=18, title_size=38)

    # 情形 1：路径相交
    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 512, 32, "情形 1：`s → a` 与直径 `x → y` 相交于 `p`", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 130, 316, 558, 316, color=T.TONES["pink"]["strong"], width_px=3.0)
    add_line(s, 344, 232, 344, 316, color=T.PRIMARY, width_px=2.6)
    add_line(s, 344, 316, 344, 396, color=T.TONES["mint"]["strong"], width_px=3.0)
    for (cx, cy, lbl, tn) in [
        (130, 316, "x", "pink"),
        (558, 316, "y", "pink"),
        (344, 316, "p", "amber"),
        (344, 232, "s", "sky"),
        (344, 396, "a", "mint"),
    ]:
        _draw_node(s, cx, cy, 22, lbl, tone=tn, size=18.5)

    add_rect(s, 92, 434, 504, 108, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=12)
    add_text(
        s, 106, 444, 476, 88,
        "`a` 最远 → `d(p, a) >= d(p, y)`\n故 **`d(a, x) = d(a, p) + d(p, x) >= d(x, y)`**\n`a` 必为直径端点！",
        size=18.5, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    # 情形 2：路径不相交
    add_card(s, 656, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 680, 174, 512, 32, "情形 2：`s → a` 与 `x → y` 不相交（桥 `p - q`）", size=19.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 722, 356, 1150, 356, color=T.TONES["pink"]["strong"], width_px=3.0)
    add_line(s, 774, 246, 1094, 246, color=T.PRIMARY, width_px=2.6)
    add_line(s, 936, 246, 936, 356, color=T.TONES["violet"]["strong"], width_px=3.0, dash=True)
    for (cx, cy, lbl, tn) in [
        (774, 246, "s", "sky"),
        (936, 246, "p", "amber"),
        (1094, 246, "a", "mint"),
        (722, 356, "x", "pink"),
        (936, 356, "q", "amber"),
        (1150, 356, "y", "pink"),
    ]:
        _draw_node(s, cx, cy, 22, lbl, tone=tn, size=18.5)

    add_rect(s, 684, 434, 504, 108, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=12)
    add_text(
        s, 698, 444, 476, 88,
        "`d(p, a) >= d(p, q) + d(q, y)` 且 **`d(p, q) >= 0`**\n推出 **`d(a, x) >= d(x, y) + 2d(p, q) >= d(x, y)`**\n`p - q` 为正时直接矛盾！",
        size=18.2, color=T.TONES["violet"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_callout(s, 64, 588, 1152, 62, "注意红框：**证明用到了 `d(p, q) >= 0`**！这就是为什么**负权边会让两次 DFS 失效**！", tone="pink", size=20.5)
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_diameter_code_neg(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 树的直径 (3/3)", "两次 DFS 核心代码 & 负权反例", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 640,
        [
            "int farNode, maxD;",
            "void dfs(int u, int f, int d)",
            "{",
            "    if (d > maxD)",
            "        maxD = d, farNode = u;",
            "    for (int v : g[u])",
            "        if (v != f)",
            "            dfs(v, u, d + 1); // 或 d + w",
            "}",
            "// 主函数调用两次：",
            "maxD = -1; dfs(1, 0, 0);",
            "maxD = -1; dfs(farNode, 0, 0);",
            "// 此时 maxD 即为树的直径！",
        ],
        title="tree_diameter.cpp", hl_lines=[4, 5, 11, 12],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, title_size=16,
    )

    # 右上：负权反例小图（4 点）
    add_card(s, 730, 150, 486, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 754, 170, 438, 30, "负边权反例：两次 DFS 算错！", size=21, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    np = {2: (792, 262), 1: (912, 262), 3: (1032, 262), 4: (1152, 262)}
    add_line(s, np[2][0], np[2][1], np[1][0], np[1][1], color=T.PRIMARY, width_px=3.0)
    add_line(s, np[1][0], np[1][1], np[3][0], np[3][1], color=T.TONES["pink"]["strong"], width_px=3.0, dash=True)
    add_line(s, np[3][0], np[3][1], np[4][0], np[4][1], color=T.TONES["mint"]["strong"], width_px=4.0)
    add_text(s, 822, 224, 60, 26, "+1", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_text(s, 942, 224, 60, 26, "-5", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_text(s, 1062, 224, 60, 26, "+5", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    for u, (cx, cy) in np.items():
        _draw_node(s, cx, cy, 22, str(u), tone="sky" if u == 1 else ("mint" if u >= 3 else "white"), size=18)

    add_text(
        s, 752, 304, 442, 92,
        "从 `1` 出发：`d(1,2)=1`、`d(1,4)=0` → 选 `2`\n从 `2` 出发：最远 **`1`**（错！）\n真直径是 **`3 - 4 = 5`**！",
        size=18, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_card(s, 730, 430, 486, 154, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 756, 452, 434, 30, "有负权边怎么办？→ 树形 DP", size=21, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 756, 492, 434, 76, "每个点维护向下**最长 `d1[u]`** 和**次长 `d2[u]`**，\n答案取 **`max(d1[u] + d2[u])`**（同样 `O(n)`！）。", size=18.5, color=T.TEXT, line_spacing=1.38)

    add_callout(s, 64, 604, 1152, 50, "两次 DFS 前务必把 **`maxD = -1`** 重置；带权时用 `long long` 防止直径爆 `int`！", tone="amber", size=19.5)
    add_footer(s, 28, TOTAL, LABEL, size=15)


def slide_29_centroid_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 树的重心 (1/2)", "删掉哪个点后，剩余的 **最大连通块** 最小？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 540, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 492, 30, "非对称 `n = 7` 树：删掉 **`4`** 看看", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    cp = {
        1: (168, 250),
        2: (272, 316),
        3: (168, 386),
        4: (382, 316),
        5: (486, 250),
        6: (556, 336),
        7: (486, 404),
    }
    for u, v in [(1, 2), (2, 3), (2, 4), (4, 5), (5, 6), (4, 7)]:
        add_line(
            s, cp[u][0], cp[u][1], cp[v][0], cp[v][1],
            color=T.CARD_BORDER if 4 in (u, v) else T.PRIMARY_LIGHT,
            width_px=2.2 if 4 in (u, v) else 2.8,
            dash=(4 in (u, v)),
        )
    for u, (cx, cy) in cp.items():
        tn = "mint" if u == 4 else ("sky" if u <= 3 else ("violet" if u <= 6 else "amber"))
        _draw_node(s, cx, cy, 22, str(u), tone=tn, size=18)

    add_rect(s, 96, 466, 476, 80, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(
        s, 108, 472, 452, 68,
        "删 `4` 后 3 块：`{1,2,3}`(3)、`{5,6}`(2)、`{7}`(1)\n最大块 = **`3 <= 7 / 2`** → **`4` 是重心！**",
        size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    add_table(
        s, 636, 152, 580, 412,
        headers=["试删节点", "`sz[u]`", "各块大小（含头顶）", "`maxPart`"],
        rows=[
            ["`1` (根)", "`7`", "6", "`6`"],
            ["`2`", "`6`", "1, 1, 4", "`4`"],
            ["**`4` (重心)**", "**`4`**", "**3 (头顶), 2, 1**", "**`3` (最优)**"],
            ["`5`", "`2`", "5 (头顶), 1", "`5`"],
        ],
        col_widths=[142, 86, 224, 128],
        header_size=18.5, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "mint", None],
    )

    add_callout(s, 64, 588, 1152, 62, "等价定义：删掉重心后，**所有**连通块大小都 **`<= n / 2`**（向下取整）！", tone="sky", size=21)
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_centroid_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 树的重心 (2/2)", "一次 DFS 找重心核心代码 & 3 条重要性质", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 680,
        [
            "int sz[Maxn + 5], best = Maxn + 5, cent;",
            "void dfs(int u, int f)",
            "{",
            "    sz[u] = 1;",
            "    int maxPart = 0;",
            "    for (int v : g[u])",
            "    {",
            "        if (v == f) continue;",
            "        dfs(v, u);",
            "        sz[u] += sz[v];",
            "        maxPart = max(maxPart, sz[v]);",
            "    }",
            "    maxPart = max(maxPart, n - sz[u]);",
            "    if (maxPart < best)",
            "        best = maxPart, cent = u;",
            "}",
        ],
        title="tree_centroid.cpp", hl_lines=[11, 13, 14, 15],
        size_px=17.5, line_h_px=26.2, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 770, 148, 446, 479.2, 20,
        ("1", "最易漏掉的第 13 行", [
            "删掉 `u` 不仅有儿子子树 `sz[v]`，",
            "**头顶（父亲方向）**还有一整块：",
            "**`n - sz[u]`**，千万别漏！",
        ], "pink"),
        ("2", "重心的 3 条黄金性质", [
            "最多 **2 个**重心；若有 2 个必相邻。",
            "所有点到**重心距离之和最小**。",
            "以重心分治，树高稳压 `O(log n)`。",
        ], "mint"),
    )
    add_footer(s, 30, TOTAL, LABEL, size=15)


def slide_31_lca_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 倍增 LCA (1/3)", "什么是 `LCA(u, v)`？朴素爬山为什么必超时？", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 520, 416, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 174, 464, 30, "最近公共祖先 = 最深的共同祖先", size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    lp = {
        1: (324, 240),
        2: (220, 316),
        3: (428, 316),
        4: (158, 398),
        5: (284, 398),
        6: (428, 398),
        7: (158, 474),
    }
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (4, 7)]:
        is_hi = (u, v) in ((2, 4), (4, 7), (2, 5))
        add_line(s, lp[u][0], lp[u][1], lp[v][0], lp[v][1], color=T.TONES["violet"]["strong"] if is_hi else T.CARD_BORDER, width_px=3.4 if is_hi else 2.2)
    for u, (cx, cy) in lp.items():
        tn = "violet" if u == 2 else ("pink" if u in (7, 5) else "white")
        _draw_node(s, cx, cy, 22, str(u), tone=tn, size=18)

    add_rect(s, 92, 508, 464, 42, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=10)
    add_text(s, 104, 510, 440, 38, "`LCA(7, 5) = 2`  |  `LCA(2, 7) = 2`", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 616, 150, 600, 198, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 644, 176, 544, 32, "朴素爬山法（一步步找父亲）", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 644, 222, 544, 112, [
        "深点先一步步爬到同深，再一起一步步爬。",
        "链状树 + `n, m = 5 × 10^{5}`：",
        "最坏 **`O(nm) = 2.5 × 10^{11}`**，必超时！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=8)

    add_card(s, 616, 368, 600, 198, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 644, 394, 544, 32, "倍增思想：一步跳 `2^{k}` 层！", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 644, 440, 544, 112, [
        "预先算好往上跳 **`1, 2, 4, 8, ..., 2^{19}`** 步。",
        "每次询问最多试跳 **20 次**（`O(log n)`）。",
        "总时间从 `2.5 × 10^{11}` 骤降到 **`2 × 10^{7}`**！",
    ], size=19.8, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_callout(s, 64, 588, 1152, 62, "记忆：一个节点**也是它自己的祖先**，所以若 `u` 是 `v` 的祖先，`LCA(u, v) = u`！", tone="sky", size=20.5)
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_binary_lifting_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 倍增 LCA (2/3)", "二进制拆分：任何向上跳 `d` 步都能拆成 `2^{k}`", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 32, "例：要从深点往上跳 **`d = 13`** 步（二进制 `(1101)_{2}`）", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    xs = [150, 310, 570, 910, 1130]
    add_arrow(s, xs[0] + 28, 290, xs[1] - 28, 290, color=T.TONES["amber"]["strong"], width_px=3.6)
    add_arrow(s, xs[1] + 28, 290, xs[2] - 28, 290, color=T.TONES["mint"]["strong"], width_px=3.6)
    add_arrow(s, xs[2] + 28, 290, xs[3] - 28, 290, color=T.TONES["violet"]["strong"], width_px=3.6)
    add_arrow(s, xs[3] + 28, 290, xs[4] - 28, 290, color=T.PRIMARY, width_px=3.6, )
    add_text(s, (xs[0] + xs[1]) / 2 - 48, 246, 96, 28, "跳 +1", size=18, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_text(s, (xs[1] + xs[2]) / 2 - 58, 246, 116, 28, "跳 +4", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_text(s, (xs[2] + xs[3]) / 2 - 58, 246, 116, 28, "跳 +8", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_text(s, (xs[3] + xs[4]) / 2 - 64, 246, 128, 28, "跳过 +2", size=18, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER)

    node_info = [(xs[0], "u", "pink"), (xs[1], "d-1", "amber"), (xs[2], "d-5", "mint"), (xs[3], "目标", "violet"), (xs[4], "不用", "slate")]
    for x, lbl, tn in node_info:
        _draw_node(s, x, 290, 27, lbl, tone=tn, size=16.5)

    add_text(s, 96, 336, 1088, 34, "拆解：**`13 = 8 + 4 + 1 = 2^{3} + 2^{2} + 2^{0}`** → 只跳 3 步直达目的地！", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_table(
        s, 64, 412, 1152, 226,
        headers=["方法", "预处理时间", "单次查询", "总时间（`n, m = 5 × 10^{5}`）"],
        rows=[
            ["朴素一步步爬", "`O(1)`", "`O(n)`", "`2.5 × 10^{11}`（**TLE**）"],
            ["**倍增 LCA**", "**`O(n log n)`**", "**`O(log n)`**", "**`~2 × 10^{7}`（稳 AC！）**"],
        ],
        col_widths=[250, 250, 250, 402],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "mint"],
    )
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_33_up_table_theory(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 倍增表 `up[u][k]`", "核心转移：`up[u][k] = up[up[u][k - 1]][k - 1]`", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 168, 1088, 30, "定义：`up[u][k]` = 节点 `u` 往上跳 **`2^{k}`** 步到达的祖先", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    xs = [170, 395, 620, 845, 1070]
    labels = ["u", "up[u][0]", "up[u][1]", "up[u][2]", "up[u][3]"]
    # 弧线（先线后点）
    add_line(s, xs[0], 282, xs[0], 228, color=T.TONES["violet"]["strong"], width_px=2.4)
    add_line(s, xs[0], 228, xs[2], 228, color=T.TONES["violet"]["strong"], width_px=2.4)
    add_arrow(s, xs[2], 228, xs[2], 274, color=T.TONES["violet"]["strong"], width_px=2.4)
    add_text(s, xs[0], 200, xs[2] - xs[0], 26, "两段 2^{0} 拼成一段 2^{1}", size=17, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    for i in range(4):
        add_arrow(s, xs[i] + 28, 302, xs[i + 1] - 28, 302, color=T.PRIMARY, width_px=2.8)
        add_text(s, (xs[i] + xs[i + 1]) / 2 - 48, 272, 96, 24, f"+2^{{{i}}}", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    for i, x in enumerate(xs):
        _draw_node(s, x, 302, 26, "u" if i == 0 else f"a{i}", tone="pink" if i == 0 else ("mint" if i == 2 else "sky"), size=17.5)
        add_text(s, x - 68, 336, 136, 28, labels[i], size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    cards = [
        ("1", "为什么是“先跳一半”？", "跳 `2^{k}` 步 = 先跳 **`2^{k-1}`** 步到 `mid`，\n再从 `mid = up[u][k-1]` 跳 **`2^{k-1}`** 步！", "sky"),
        ("2", "初值从哪里来？", "`k = 0` 时跳 `2^{0} = 1` 步，就是\n**`up[u][0] = fa[u]`**，DFS 一行填好！", "mint"),
    ]
    for i, (num, title, desc, tone) in enumerate(cards):
        x = 64 + i * 592
        add_card(s, x, 418, 560, 148, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 438, 514, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_text(s, x + 74, 488, 466, 66, desc, size=19, color=T.TEXT_SUB, line_spacing=1.34)

    add_callout(s, 64, 588, 1152, 62, "填表铁律：**必须先算完 `u` 的整行 `up[u][1..19]`，再递归儿子 `v`！**", tone="amber", size=21)
    add_footer(s, 33, TOTAL, LABEL, size=15)


def slide_34_build_up_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 倍增表代码", "DFS 顺手填好 `dep[]` 与整张 `up[u][k]` 表", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680,
        [
            "int dep[Maxn + 5], up[Maxn + 5][20];",
            "void dfs(int u, int f)",
            "{",
            "    dep[u] = dep[f] + 1;",
            "    up[u][0] = f;",
            "    for (int k = 1; k <= 19; k++)",
            "        up[u][k] = up[up[u][k - 1]][k - 1];",
            "    for (int v : g[u])",
            "        if (v != f)",
            "            dfs(v, u);",
            "}",
        ],
        title="build_up.cpp", hl_lines=[4, 5, 6, 7],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, title_size=16, h=379,
    )

    _add_dual_cards(
        s, 770, 152, 446, 379, 20,
        ("1", "`0` 号哨兵防越界", [
            "全局数组默认 `up[0][k] = 0`。",
            "即使跳出根，也安全停在 `0`。",
        ], "mint"),
        ("2", "内存估算", [
            "`5 × 10^{5} × 20 × 4` 字节",
            "约 **`40 MB`**，远低于 `512 MB`！",
        ], "sky"),
    )

    add_callout(s, 64, 560, 1152, 82, "注意顺序：进入 `dfs(u, f)` 时所有祖先的 `up` 都已填完，所以第 7 行直接取值**绝对安全**！", tone="amber", size=20.5)
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_35_lca_step12_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 查询三步曲 (1/2)", "第 1 步对齐深度 → 第 2 步特判 `u == v`", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 418, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 174, 508, 30, "例：查询 **`LCA(7, 5)`**（`dep[7] = 4, dep[5] = 3`）", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    sp = {1: (344, 232), 2: (260, 304), 3: (440, 304), 4: (196, 384), 5: (324, 384), 7: (196, 468)}
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (4, 7)]:
        add_line(s, sp[u][0], sp[u][1], sp[v][0], sp[v][1], color=T.CARD_BORDER, width_px=2.6)
    # 深度线（背景，避开左侧 d=3 文字）
    add_line(s, 138, 384, 540, 384, color=T.TONES["mint"]["strong"], width_px=1.6, dash=True)
    add_text(s, 72, 370, 56, 28, "d=3", size=16, color=T.TONES["mint"]["text"], align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    # 跳 1 步箭头
    add_arrow(s, 170, 456, 170, 396, color=T.PRIMARY, width_px=3.0)
    add_text(s, 96, 414, 68, 26, "跳 2^{0}", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT)
    for u, (cx, cy) in sp.items():
        tn = "mint" if u in (4, 5) else ("pink" if u == 7 else "white")
        _draw_node(s, cx, cy, 22, str(u), tone=tn, size=18)

    add_text(s, 96, 514, 496, 34, "`u` 从 `7` 跳到 **`4`**，与 `v = 5` 同处 `dep = 3`！", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    cards = [
        ("1", "为什么要**从大到小**试跳？", "`k = 19 → 0` 贪心试跳：能凑出**任意**深度差，且绝不会跳多或漏跳！", "sky"),
        ("2", "跳出根了怎么办？", "因为 `dep[0] = 0 < dep[v]`（真实点 `dep >= 1`），判断 **`dep[up[u][k]] >= dep[v]`** 天然拦截 `0` 号点！", "mint"),
        ("3", "第 2 步：若 `u == v` 立即返回", "说明原来的 `v` 本身就是 `u` 的祖先（如 `LCA(2, 7) = 2`），对齐后已经相遇！", "violet"),
    ]
    for i, (num, title, desc, tone) in enumerate(cards):
        y = 150 + i * 144
        add_card(s, 656, y, 560, 128, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 678, y + 16, 514, num, title, tone=tone, r=18, num_size=16.5, title_size=21.5)
        add_text(s, 728, y + 58, 466, 58, desc, size=18, color=T.TEXT_SUB, line_spacing=1.32, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 588, 1152, 62, "第 1 步前别忘 **`if (dep[u] < dep[v]) swap(u, v);`**，保证 `u` 永远是更深的那个！", tone="amber", size=20.5)
    add_footer(s, 35, TOTAL, LABEL, size=15)


def slide_36_lca_step3_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 查询三步曲 (2/2)", "第 3 步：只要祖先不同就同跳，停在 LCA 下方！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 88, 174, 512, 30, "同深后：`u = 4, v = 5`（共同祖先都在 `2` 及上方）", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    sp = {1: (344, 240), 2: (344, 326), 4: (234, 424), 5: (454, 424)}
    for u, v in [(1, 2), (2, 4), (2, 5)]:
        add_line(s, sp[u][0], sp[u][1], sp[v][0], sp[v][1], color=T.CARD_BORDER, width_px=2.6)
    # 红色 X 表示不能跳到相等位置
    add_line(s, 234, 400, 322, 256, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_line(s, 454, 400, 366, 256, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_text(s, 140, 290, 140, 28, "跳到 1 相等(弃)", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    for u, (cx, cy) in sp.items():
        tn = "violet" if u == 2 else ("mint" if u in (4, 5) else "pink")
        _draw_node(s, cx, cy, 24, str(u), tone=tn, size=19)

    add_rect(s, 96, 476, 496, 68, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=12)
    add_text(s, 108, 482, 472, 56, "最终停在 `2` 的两个**不同儿子**处，\n再往上跳 1 步 **`up[u][0] = 2`** 就是 LCA！", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 656, 152, 560, 198, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 32, "为什么判 **`!=`** 而不是 **`==`**？", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(
        s, 684, 224, 504, 108,
        "`LCA` 上面的点**全是**公共祖先（如节点 `1`）！\n如果看到 `up[u][k] == up[v][k]` 就跳，\n可能直接跳过 `LCA` 跑到**更浅的祖先**！",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 656, 368, 560, 196, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 394, 504, 32, "为什么一定停在 LCA 正下方？", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 684, 440, 504, 108,
        "假设真实差值是 `x`，循环 `k = 19 → 0`：\n贪心把所有 **`< x`** 的二进制位都跳满，\n恰好得到 **`x - 1`** → 再跳 1 步 **`up[u][0]`**！",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )

    add_callout(s, 64, 588, 1152, 62, "三步口诀：**对齐深度大到小，`u == v` 先返回，不同齐跳停底下一格，返回 `up[u][0]`！**", tone="mint", size=20.2)
    add_footer(s, 36, TOTAL, LABEL, size=15)


def slide_37_lca_query_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 查询代码剖析", "倍增 `lca(u, v)`：17 行拿下任意树上询问", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 680, P3379_CODE[15:32],
        title="query_lca.cpp", hl_lines=[3, 6, 8, 11, 16],
        size_px=17.5, line_h_px=25.8, head_h=34, pad_y=10, title_size=16,
    )

    _add_dual_cards(
        s, 770, 146, 446, 492.6, 20,
        ("1", "前 9 行：对齐 + 特判", [
            "第 3–4 行保证 `u` 更深。",
            "第 5–7 行二进制拉平深度。",
            "第 8–9 行若重合直接返回！",
        ], "sky"),
        ("2", "后 8 行：同跳 + 收尾", [
            "第 10–15 行只要不同就同跳。",
            "停在 LCA 正下方一格。",
            "第 16 行 **`return up[u][0];`**！",
        ], "violet"),
    )
    add_footer(s, 37, TOTAL, LABEL, size=15)


def slide_38_p3379_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 例题 3 分析", "洛谷 P3379：【模板】最近公共祖先（LCA）", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 272, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题意与数据规模", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 174, [
        "给出 `n` 个节点的有根树，根为 **`s`**。",
        "接下来 `n - 1` 行给出无向边 `(u, v)`。",
        "`m` 次询问，输出 `LCA(a, b)`。",
        "规模：**`n, m <= 5 × 10^{5}`**！",
    ], size=20.2, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 656, 152, 560, 272, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 178, 504, 32, "参数选型：为什么 `k` 开到 `19`？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 224, 504, 178,
        headers=["最大跳步", "数值", "是否覆盖 `5 × 10^{5}`？"],
        rows=[
            ["`2^{18}`", "`262,144`", "不够！链状树少跳"],
            ["**`2^{19}`**", "**`524,288`**", "**正好，开 `[20]`！**"],
            ["`2^{20}`", "`1,048,576`", "也行，多占一倍内存"],
        ],
        col_widths=[128, 150, 226],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "mint", None],
    )

    add_card(s, 64, 448, 1152, 188, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 472, 1088, 32, "AC 必做优化清单（`5 × 10^{5}` 级别卡常防 TLE）", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 96, 518, 1088, 100, [
        "加 **`ios::sync_with_stdio(false); cin.tie(0);`**，输出换行统一用 **`'\\n'`**（绝不用 `endl`！）。",
        "维度写 **`up[Maxn + 5][20]`** 而非 `[20][Maxn + 5]`，同一点倍增跳转缓存更友好！",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 38, TOTAL, LABEL, size=15)


def slide_39_p3379_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 例题 3 代码 (1/5)", "P3379 完整代码：数组定义与 `dfs` 建表", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 680, P3379_CODE[:15],
        title="p3379.cpp (1/5 · 建表)", hl_lines=[2, 5, 8, 9, 10, 11],
        size_px=18.0, line_h_px=27.2, head_h=36, pad_y=12, title_size=16,
    )
    _add_dual_cards(
        s, 770, 148, 446, 468.0, 20,
        ("1", "`Maxn = 500000`", [
            "数组统一开 `[Maxn + 5]`，",
            "防 1-indexed 下标越界。",
            "第二维 `20` 对应 `0..19`。",
        ], "sky"),
        ("2", "单语句分支不加花括号", [
            "第 10–14 行缩进清晰。",
            "先算完 `up[u][1..19]`",
            "再向下递归儿子 `v`！",
        ], "mint"),
    )
    add_footer(s, 39, TOTAL, LABEL, size=15)


def slide_40_p3379_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 例题 3 代码 (2/5)", "P3379 完整代码：`lca` 对齐深度与重合判断", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3379_CODE[15:24],
        title="p3379.cpp (2/5 · 对齐)", hl_lines=[3, 4, 6, 7, 8, 9],
        size_px=18.5, line_h_px=30.5, head_h=36, pad_y=12, start_ln=16, title_size=16, h=334.5,
    )
    _add_dual_cards(
        s, 770, 152, 446, 334.5, 18,
        ("1", "保证 `dep[u] >= dep[v]`", [
            "若 `u` 更浅就 `swap(u, v)`，",
            "后面只需让 `u` 单边上跳。",
        ], "sky"),
        ("2", "大到小试跳", [
            "`dep[0] = 0` 天然防跳出根。",
            "对齐后 `u == v` 立刻返回！",
        ], "mint"),
    )
    add_callout(s, 64, 520, 1152, 110, "思考：如果忘了写第 23–24 行的 `if (u == v) return u;`，\n后面同跳会停在 `u = v` 本身，最后返回 **`up[u][0]`**（父节点），结果就会偏高 1 层！", tone="pink", size=20.2)
    add_footer(s, 40, TOTAL, LABEL, size=15)


def slide_41_p3379_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 例题 3 代码 (3/5)", "P3379 完整代码：`lca` 同时上跳与收尾", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3379_CODE[24:32],
        title="p3379.cpp (3/5 · 同跳)", hl_lines=[2, 4, 5, 7],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=25, title_size=16, h=308,
    )
    _add_dual_cards(
        s, 770, 152, 446, 308, 18,
        ("1", "不等才同时上跳", [
            "始终维护 `u != v` 不变量，",
            "逼近 `LCA` 正下方两个儿子。",
        ], "violet"),
        ("2", "跳完再升 1 步", [
            "`up[u][0]` 与 `up[v][0]`",
            "此时一定相等，都是 `LCA`！",
        ], "mint"),
    )
    add_callout(s, 64, 496, 1152, 134, "拓展：**任意两点树上距离**顺手就求出来了！\n**`dist(u, v) = dep[u] + dep[v] - 2 × dep[lca(u, v)]`**（带权树把 `dep[]` 换成 `dis[]` 到根边权和）！", tone="sky", size=20.5)
    add_footer(s, 41, TOTAL, LABEL, size=15)


def slide_42_p3379_code_4(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 例题 3 代码 (4/5)", "P3379 完整代码：`main` 快读与双向建树", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 680, P3379_CODE[32:45],
        title="p3379.cpp (4/5 · 建树)", hl_lines=[3, 4, 7, 11, 12],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=33, title_size=16, h=424,
    )
    _add_dual_cards(
        s, 770, 148, 446, 424, 20,
        ("1", "快读开关必须写", [
            "`5 × 10^{5}` 组边 + 询问，",
            "不关同步可能直接 TLE。",
        ], "amber"),
        ("2", "读入 `n - 1` 条边", [
            "注意循环条件 `i < n`，",
            "不是 `i <= n`！双向存边。",
        ], "sky"),
    )
    add_callout(s, 64, 594, 1152, 56, "提醒：开了 `sync_with_stdio(false)` 后，整份代码里绝不能再混用 `scanf / printf`！", tone="pink", size=20)
    add_footer(s, 42, TOTAL, LABEL, size=15)


def slide_43_p3379_code_5(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 例题 3 代码 (5/5)", "P3379 完整代码：`dfs(s, 0)` 与 `m` 次询问", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3379_CODE[45:],
        title="p3379.cpp (5/5 · 查询)", hl_lines=[1, 6],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=46, title_size=16, h=339,
    )
    _add_dual_cards(
        s, 770, 152, 446, 339, 18,
        ("1", "传根 `s` 与哨兵 `0`", [
            "第 46 行写 **`dfs(s, 0);`**，",
            "别习惯性写成 `dfs(1, 0);`！",
        ], "pink"),
        ("2", "换行用 `'\\n'`", [
            "`endl` 会强制刷新缓冲区，",
            "`5 × 10^{5}` 次直接超时。",
        ], "mint"),
    )
    add_callout(
        s, 64, 524, 1152, 108,
        "小提速技巧：预处理 `lg[i] = lg[i / 2] + 1`，\n把 `for (int k = 19; k >= 0; k--)` 改成 `for (int k = lg[dep[u]]; k >= 0; k--)` 可再快约 30%！",
        tone="violet", size=20,
    )
    add_footer(s, 43, TOTAL, LABEL, size=15)


def slide_44_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "12 · 避坑卡 (1/2)", "常见避坑卡：遍历、建树与还原树", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "无向树 DFS 忘记判 `v == f`",
        "双向存边 `u <-> v`\n未拦截父亲节点",
        "在父子之间无限来回\n递归直接爆栈 RE",
        "`if (v == f)`\n`    continue;`",
        "无向树遍历\n进门先拦父亲",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "P1305 用 `0` 代表空节点",
        "把 `'a'..'z'` 映成 `0..25`\n又默认 `0` 表示无儿子",
        "`'a' - 'a' == 0` 被当空\n提前 `return` 漏整棵树",
        "`memset(lc, -1, ...)`\n判空写 `u == -1`",
        "下标含零时\n空节点用 -1",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "还原树时后序右区间算错",
        "照抄中序写法\n忘了去掉末尾的根",
        "右 `[pl+len+1, pr]`\n把已输出根又算进去",
        "左 `[pl, pl+len-1]`\n右 `[pl+len, pr-1]`",
        "左长 `p - il`\n后序尾减一",
        tone="violet",
    )
    add_footer(s, 44, TOTAL, LABEL, size=15)


def slide_45_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "12 · 避坑卡 (2/2)", "常见避坑卡：直径、重心与倍增 LCA", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "负边权硬套两次 DFS 求直径",
        "树上边权存在负数\n却照搬两次 DFS 模板",
        "首趟被负边拦住\n选错端点算小直径",
        "负边权改用树形 DP\n维护最长 + 次长链",
        "非负两次 DFS\n有负必上 DP",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "重心漏算头顶 `n - sz[u]`",
        "只用各儿子 `sz[v]`\n更新 `maxPart`",
        "误把浅层大子树点\n或根判为重心",
        "`maxPart = max(maxPart,`\n`    n - sz[u]);`",
        "删点看四周\n莫忘头顶块",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "LCA 传错根 / 数组小 / `endl`",
        "`dfs(1, 0)` 或 `up[][18]`\n或五十万次写 `endl`",
        "根不是 `1` 时全 WA\n或 `TLE` / 少跳一格",
        "`dfs(s, 0);` + `[20]`\n快读关同步 + `'\\n'`",
        "根传 s 表开 20\n关同步换 `\\n`",
        tone="sky",
    )
    add_footer(s, 45, TOTAL, LABEL, size=15)


def slide_46_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "13 · 总结与题单", "一页回顾第 19 讲 & 课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "核心知识速览卡", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 316, [
        "**存储遍历**：`2u/2u+1` vs `lc/rc`；四遍历。",
        "**还原树形**：中序劈左右；前 + 后不唯一。",
        "**子树大小**：`sz[u] = 1 + sum sz[v]`（防 `v==f`）。",
        "**直径重心**：非负两次 DFS；`maxPart<=n/2`。",
        "**倍增 LCA**：`up[u][k]=up[up[u][k-1]][k-1]`。",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 152, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "第 19 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 682, 224, 508, 286,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1305", "新二叉树", "建树 + 前序遍历"],
            ["P1030", "求先序排列", "中序 + 后序还原"],
            ["P4913", "二叉树深度", "DFS 深度模板"],
            ["P1364", "医院设置", "重心 / 距离和"],
            ["P3379", "【模板】LCA", "倍增 LCA + 快读"],
        ],
        col_widths=[104, 184, 220],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 684, 518, 504, 34,
        "下一讲预告：**图论基础、存图与二分图判定**",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(s, 64, 588, 1152, 62, "从树迈向一般图：只要再学会“**怎么存一般边**”和“**怎么防环**”，整片图论大陆向你敞开！", tone="mint", size=20.5)
    add_footer(s, 46, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_tree_properties,
        slide_04_rooted_tree_terms,
        slide_05_tree_check,
        slide_06_btree_array,
        slide_07_btree_lc_rc,
        slide_08_four_traversals,
        slide_09_traversal_trace,
        slide_10_dfs_templates,
        slide_11_level_order_visual,
        slide_12_level_order_code,
        slide_13_p1305_intro,
        slide_14_p1305_modeling,
        slide_15_p1305_code_1,
        slide_16_p1305_code_2,
        slide_17_p1305_code_3,
        slide_18_reconstruct_yes,
        slide_19_reconstruct_no,
        slide_20_p1030_trace,
        slide_21_p1030_bounds,
        slide_22_p1030_code_1,
        slide_23_p1030_code_2,
        slide_24_general_tree_dfs,
        slide_25_subtree_size,
        slide_26_diameter_intro,
        slide_27_diameter_proof,
        slide_28_diameter_code_neg,
        slide_29_centroid_visual,
        slide_30_centroid_code,
        slide_31_lca_intro,
        slide_32_binary_lifting_idea,
        slide_33_up_table_theory,
        slide_34_build_up_code,
        slide_35_lca_step12_visual,
        slide_36_lca_step3_visual,
        slide_37_lca_query_code,
        slide_38_p3379_intro,
        slide_39_p3379_code_1,
        slide_40_p3379_code_2,
        slide_41_p3379_code_3,
        slide_42_p3379_code_4,
        slide_43_p3379_code_5,
        slide_44_pitfalls_1,
        slide_45_pitfalls_2,
        slide_46_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
