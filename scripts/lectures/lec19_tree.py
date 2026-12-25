"""生成第 19 讲 PPTX：二叉树与树的常见算法（CinnamoFan 天空浅蓝白主题，20 页）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_array_strip,
    add_arrow,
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

TOTAL = 20
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 19 讲"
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
    "    {",
    "        if (v == f)",
    "            continue;",
    "        dfs(v, u);",
    "    }",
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


def _draw_node(slide, cx, cy, r, label, tone="sky", size=17):
    tn = T.TONES[tone]
    shp = add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.0)
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_text_in_circle = p.add_run()
    add_text_in_circle.text = str(label)
    from ppt_kit.components import _set_line_spacing, _set_run_font
    _set_line_spacing(p, 1.0)
    _set_run_font(add_text_in_circle, T.F_CODE, size, tn["text"], bold=True)
    return shp


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 19 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "二叉树与树的\n常见算法", size=50, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Binary Tree, Diameter, Centroid & LCA", size=19, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "从前中后序遍历与还原出发，一路攻克\n子树大小、直径、重心与 **倍增 LCA** 四大杀器！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 156, 38, "遍历与还原", tone="sky", size=15)
    add_chip(s, 242, 536, 160, 38, "直径与重心", tone="mint", size=15)
    add_chip(s, 416, 536, 154, 38, "倍增 LCA", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：带倍增标注的树结构（先画连线，再画圆点）
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 164, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 196, 406, 24, "最近公共祖先 `LCA(4, 5) = 2` · 子树大小 `sz[2] = 3`", size=14.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    nodes = {
        1: (977, 256),
        2: (885, 336),
        3: (1069, 336),
        4: (825, 420),
        5: (945, 420),
        6: (1069, 420),
    }
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6)]
    for u, v in edges:
        col = T.TONES["mint"]["strong"] if (u, v) in ((2, 4), (2, 5)) else T.CARD_BORDER
        add_line(s, nodes[u][0], nodes[u][1], nodes[v][0], nodes[v][1], color=col, width_px=2.6)
    # 弧形跳转示意（用虚线箭头）
    add_arrow(s, 800, 406, 948, 258, color=T.TONES["violet"]["strong"], width_px=1.9)
    add_text(s, 778, 306, 86, 24, "跳 2^{1} 步", size=14, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    tones = {1: "sky", 2: "mint", 3: "white", 4: "pink", 5: "pink", 6: "white"}
    for u, (cx, cy) in nodes.items():
        _draw_node(s, cx, cy, 22, str(u), tone=tones[u], size=17)

    add_rect(s, 782, 462, 390, 50, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.2, radius=12)
    add_text(s, 796, 466, 362, 42, "任意向上跳 `k` 步 → 拆成二进制 **`2^{j}`** 连跳！", size=14.8, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_chip(s, 784, 526, 386, 38, "配套：洛谷 P1305 · P1030 · P3379 模板", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "二叉树存储与遍历", "掌握 `lc[] / rc[]` 与数组下标法，\n熟练写前/中/后序递归与层序 BFS。", "sky", 64, 158),
        ("02", "遍历序还原二叉树", "理解“中序 + 前/后序”唯一确定树形，\nAC 洛谷 P1305 与 P1030 两道经典。", "violet", 656, 158),
        ("03", "一般树三大基础量", "DFS 求子树大小 `sz[]`、两次 DFS 求直径、\n一次 DFS 找树的重心（`maxPart ≤ n/2`）。", "mint", 64, 348),
        ("04", "倍增 LCA 模板", "预处理 `up[u][k]`（`O(n log n)`），\n`O(log n)` 秒查任意两点最近公共祖先！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "树是**最简洁、最常考**的图论结构！学透本讲，第 20 讲图论与后面的树形 DP 就会一路顺畅！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_tree_basics(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 树的基本概念", "什么是树？先记牢 4 条黄金性质与 6 个术语")

    # 左侧：树形图解（先线后点）
    add_card(s, 64, 156, 520, 410, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 178, 468, 28, "有根树示意（根为 `1`，共 `n = 7` 点、`6` 条边）", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    pos = {
        1: (342, 248),
        2: (234, 336),
        3: (450, 336),
        4: (168, 434),
        5: (298, 434),
        6: (398, 434),
        7: (506, 434),
    }
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]:
        add_line(s, pos[u][0], pos[u][1], pos[v][0], pos[v][1], color=T.PRIMARY_LIGHT, width_px=2.5)
    # 深度虚线（放在节点后面）
    for dy, lbl in [(248, "dep=1"), (336, "dep=2"), (434, "dep=3")]:
        add_line(s, 134, dy, 550, dy, color=T.LINE, width_px=1.2, dash=True)
        add_text(s, 76, dy - 11, 52, 22, lbl, size=14, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    nt = {1: "sky", 2: "mint", 3: "violet", 4: "white", 5: "white", 6: "white", 7: "amber"}
    for u, (cx, cy) in pos.items():
        _draw_node(s, cx, cy, 22, str(u), tone=nt[u], size=17)

    add_rect(s, 118, 480, 412, 64, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 130, 488, 388, 48, "节点 `2` 的**子树** = `{2, 4, 5}`，大小 `sz[2] = 3`\n节点 `4, 5, 6, 7` 没有儿子 → **叶子节点**", size=14.8, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    # 右侧：性质 + 术语卡片
    add_card(s, 616, 156, 600, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 644, 180, 544, 28, "树的 4 条等价核心性质", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 644, 218, 544, 124, [
        "**连通且无环**：任意两点间**恰好有 1 条**简单路径。",
        "**边数固定**：`n` 个节点的树，边数一定是 **`n - 1`**。",
        "删去任意一条边 → 裂成 **2 个连通块**。",
        "加上任意一条新边 → 形成 **1 个简单环**。",
    ], size=16, bullet_color=T.PRIMARY, space_after=6, line_spacing=1.32)

    add_card(s, 616, 374, 600, 192, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 644, 398, 544, 28, "高频术语速查（有根树）", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_table(
        s, 644, 434, 544, 118,
        headers=["术语", "含义", "常见数组"],
        rows=[
            ["父亲 / 深度", "往根走 1 步 / 到根的层数", "`fa[u]` / `dep[u]`"],
            ["祖先 / 子树", "根到 `u` 路径上点 / `u` 及后代", "`up[u][k]` / `sz[u]`"],
        ],
        col_widths=[146, 240, 158],
        header_size=14.8, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_callout(s, 64, 590, 1152, 64, "竞赛里默认**根深度 `dep[root] = 1`**，`0` 号点作虚节点（`dep[0] = 0`），方便倍增 LCA 防止跳出界！", tone="mint", size=16.5)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_btree_storage(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 二叉树存储", "满/完全二叉树用下标公式，任意二叉树用 `lc[] / rc[]`")

    add_card(s, 64, 156, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 182, 504, 28, "方式 1：完全二叉树（数组下标法）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_array_strip(
        s, 0, 250, ["-", "A", "B", "C", "D", "E", "F"],
        cell_w=64, cell_h=46, gap=8,
        indices=["0", "1", "2", "3", "4", "5", "6"],
        tones=["slate", "sky", "mint", "mint", "white", "white", "white"], size=19,
        center_in=(64, 560),
    )
    add_bullets(s, 92, 326, 504, 150, [
        "根节点放在下标 **`1`**（不放 0，公式最简单）。",
        "节点 `i` 的**左儿子 = `2i`**，**右儿子 = `2i + 1`**。",
        "节点 `i` 的**父亲 = `i / 2`**（向下取整）。",
    ], size=16.2, bullet_color=T.PRIMARY, space_after=10)
    add_callout(s, 92, 488, 504, 58, "缺点：链状退化树（`n = 1000`）需要 `2^{1000}` 空间，爆内存！", tone="pink", size=15)

    add_card(s, 656, 156, 560, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 182, 504, 28, "方式 2：任意二叉树（双数组 `lc[], rc[]`）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 224, 504,
        [
            "int lc[Maxn + 5], rc[Maxn + 5];",
            "// 也可以打包成 struct Node { int lc, rc; };",
            "// 读入节点 u 的左右儿子 l, r（0 表示空）",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    int l, r;",
            "    cin >> l >> r;",
            "    lc[i] = l;",
            "    rc[i] = r;",
            "}",
        ],
        title="btree_store.cpp", hl_lines=[1, 8, 9],
        size_px=14.2, line_h_px=21.5, head_h=28, pad_y=10,
    )
    add_callout(s, 684, 500, 504, 48, "空间严格 **`O(n)`**，零指针、零 `new`、竞赛首选！", tone="mint", size=15.5)

    add_callout(s, 64, 592, 1152, 60, "记忆：完全二叉树（如线段树、堆）用 **`2i / 2i + 1`**；普通输入二叉树用 **`lc[u] / rc[u]`**！", tone="sky", size=16.8)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_four_traversals(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 二叉树遍历", "四种遍历序：只看**“什么时候访问根节点”**！")

    # 上部：示例二叉树（先线后点）
    add_card(s, 64, 152, 1152, 212, tone="white", radius=16, accent_top=T.PRIMARY)
    tpos = {
        "A": (640, 200),
        "B": (480, 266),
        "C": (800, 266),
        "D": (400, 326),
        "E": (560, 326),
        "F": (720, 326),
    }
    for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), ("C", "F")]:
        add_line(s, tpos[u][0], tpos[u][1], tpos[v][0], tpos[v][1], color=T.PRIMARY_LIGHT, width_px=2.5)
    t_tone = {"A": "sky", "B": "mint", "C": "violet", "D": "white", "E": "white", "F": "white"}
    for lbl, (cx, cy) in tpos.items():
        _draw_node(s, cx, cy, 20, lbl, tone=t_tone[lbl], size=17)

    add_text(s, 92, 178, 250, 120, "左子树优先原则：\n在所有 DFS 遍历里，\n永远是**先左 (`lc`) 后右 (`rc`)**，\n区别只在**根的位置**！", size=15.5, color=T.TEXT_SUB, line_spacing=1.55)
    add_text(s, 946, 178, 240, 120, "层序遍历：\n按**深度一层一层**输出，\n用 `queue` 实现（BFS），\n不再是递归 DFS。", size=15.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_table(
        s, 64, 386, 1152, 256,
        headers=["遍历方式", "访问顺序", "示例树输出", "关键特征 / 常见用途"],
        rows=[
            ["**前序** (Preorder)", "**根** → 左 → 右", "`A B D E C F`", "**第 1 个**一定是整棵树的根"],
            ["**中序** (Inorder)", "左 → **根** → 右", "`D B E A F C`", "根把**左、右子树严格劈成两半**（BST 有序）"],
            ["**后序** (Postorder)", "左 → 右 → **根**", "`D E B F C A`", "**最后 1 个**一定是根（算 `sz[]`、释放内存）"],
            ["**层序** (Level)", "按 `dep` 逐层从左到右", "`A B C D E F`", "BFS 队列，求最小深度/逐层输出"],
        ],
        col_widths=[210, 210, 210, 522],
        header_size=15.8, cell_size=15.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet", "amber"],
    )
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_traversal_templates(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 遍历核心模板", "前/中/后序只差 1 行位置；层序遍历套 BFS 队列")

    add_code_box(
        s, 64, 156, 560,
        [
            "void preorder(int u)  // 根 - 左 - 右",
            "{",
            "    if (!u) return;",
            "    cout << u << ' ';  // 进门就输出",
            "    preorder(lc[u]);",
            "    preorder(rc[u]);",
            "}",
            "void inorder(int u)   // 左 - 根 - 右",
            "{",
            "    if (!u) return;",
            "    inorder(lc[u]);",
            "    cout << u << ' ';  // 中间输出",
            "    inorder(rc[u]);",
            "}",
            "void postorder(int u) // 左 - 右 - 根",
            "{",
            "    if (!u) return;",
            "    postorder(lc[u]);",
            "    postorder(rc[u]);",
            "    cout << u << ' ';  // 出门才输出",
            "}",
        ],
        title="dfs_orders.cpp", hl_lines=[4, 12, 20],
        size_px=14.0, line_h_px=19.8, head_h=28, pad_y=8,
    )

    add_code_box(
        s, 656, 156, 560,
        [
            "void bfs(int root)    // 层序遍历",
            "{",
            "    if (!root) return;",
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
        title="level_order.cpp", hl_lines=[4, 5, 11, 12],
        size_px=14.2, line_h_px=21.2, head_h=28, pad_y=10,
    )

    add_card(s, 656, 514, 560, 122, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 682, 526, 510, 98, "**为什么二叉树 DFS 不用 `vis[]`？**\n因为每个点只有唯一父亲，我们只从 `u` 往下走 `lc[u], rc[u]`，永远不会回头！但**一般无向树**必须判 `if (v == fa) continue;`！", size=15.4, color=T.TONES["amber"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_p1305_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 思路", "洛谷 P1305：新二叉树（建树 + 前序遍历）")

    add_card(s, 64, 156, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 504, 30, "题目描述（`1 ≤ n ≤ 26`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 504, 198, [
        "给出 `n` 个节点，每行 **3 个字符**：`u l r`。",
        "字母均为小写 `'a'..'z'`，表示节点名。",
        "`'*'` 表示该儿子**为空**（无此子节点）。",
        "输出这棵二叉树的**前序遍历**字符串。",
    ], size=16.5, space_after=12)

    add_card(s, 656, 156, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 30, "样例手推（`n = 6`）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 684, 220, 210, 178, "输入（左/右为空记 `*`）：\n`a  b  c`\n`b  d  i`\n`c  j  *`\n`d  *  *`\n`i  *  *`\n`j  *  *`", size=15.5, color=T.TEXT, latin_family=T.F_CODE, line_spacing=1.35)

    # 样例小树（先线后点）
    sp = {
        "a": (1026, 240),
        "b": (956, 304),
        "c": (1096, 304),
        "d": (916, 368),
        "i": (996, 368),
        "j": (1062, 368),
    }
    for u, v in [("a", "b"), ("a", "c"), ("b", "d"), ("b", "i"), ("c", "j")]:
        add_line(s, sp[u][0], sp[u][1], sp[v][0], sp[v][1], color=T.TONES["mint"]["strong"], width_px=2.2)
    for lbl, (cx, cy) in sp.items():
        _draw_node(s, cx, cy, 17, lbl, tone="sky" if lbl == "a" else "white", size=15)

    add_rect(s, 684, 396, 504, 34, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=8)
    add_text(s, 696, 396, 480, 34, "前序输出：**`abdicj`**（根 `a` → 左 `bdi` → 右 `cj`）", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 484, 1152, 134, "工程好习惯：把小写字母映射为 **`0..25`**（`ch - 'a'`），空节点用 **`-1`**（`memset(lc, -1, sizeof(lc))`）！\n注意：不能用 `0` 代表空，因为 `'a' - 'a' == 0` 是合法节点！同时维护 `hasFa[]` 找唯一无父节点，输入乱序也能稳找根！", tone="sky", size=17)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p1305_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P1305：新二叉树 完整 C++17 代码")

    add_code_box(
        s, 64, 146, 560, P1305_CODE[:19],
        title="p1305_part1.cpp", hl_lines=[3, 6, 8, 16, 17],
        size_px=14.0, line_h_px=20.0, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 146, 568, P1305_CODE[19:],
        title="p1305_part2.cpp", hl_lines=[4, 7, 8, 9, 10, 14, 15],
        size_px=14.0, line_h_px=20.0, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 596, 1152, 54, "为什么用 `first` 兜底 `root`？当 `n = 1` 且该节点左右儿子都为空 `*` 时，没有任何节点有孩子，此时 `root = first` 依然正确！", tone="mint", size=15.8)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_reconstruct_theory(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 遍历序还原二叉树", "核心定理：必须有**中序**才能唯一确定左右子树！")

    add_card(s, 64, 156, 560, 198, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 504, 28, "可唯一还原（2 种经典组合）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 92, 222, 504, 118, [
        "**前序 + 中序**：前序的**第 1 个**是根 → 去中序劈开左右！",
        "**后序 + 中序**：后序的**最后 1 个**是根 → 去中序劈开左右！",
        "**层序 + 中序**：同样可还原，用下标分出左右集合。",
    ], size=16, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_card(s, 656, 156, 560, 198, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 180, 504, 28, "反例：**前序 + 后序** 无法唯一确定！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 684, 222, 270, 108, "前序 `AB`、后序 `BA`\n`B` 可能是 `A` 的**左儿子**，\n也可能是 `A` 的**右儿子**！\n（单儿子分不清左右）", size=15.8, color=T.TONES["pink"]["text"], line_spacing=1.5)
    # 两个反例小树（先线后点）
    add_line(s, 1018, 240, 992, 298, color=T.TONES["pink"]["strong"], width_px=2.2)
    _draw_node(s, 1018, 240, 17, "A", tone="pink", size=15)
    _draw_node(s, 992, 298, 17, "B", tone="white", size=15)
    add_text(s, 1044, 256, 36, 26, "vs", size=15, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)
    add_line(s, 1110, 240, 1136, 298, color=T.TONES["pink"]["strong"], width_px=2.2)
    _draw_node(s, 1110, 240, 17, "A", tone="pink", size=15)
    _draw_node(s, 1136, 298, 17, "B", tone="white", size=15)

    # 下部：手推图解 P1030 样例 BADC / BDCA
    add_card(s, 64, 378, 1152, 260, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 400, 1088, 28, "手推洛谷 P1030 样例：中序 `BADC` + 后序 `BDCA` → 求前序", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 108, 456, 100, 34, "中序", size=16, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 200, 448, ["B", "A", "D", "C"], cell_w=54, cell_h=44, gap=8, tones=["mint", "pink", "sky", "sky"], size=19)
    add_text(s, 108, 526, 100, 34, "后序", size=16, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 200, 518, ["B", "D", "C", "A"], cell_w=54, cell_h=44, gap=8, tones=["mint", "sky", "sky", "pink"], size=19)

    add_text(s, 476, 448, 390, 120, "1. 后序末尾 **`A`** 是根（输出 `A`）\n2. 中序里 `A` 在 `p = 1`，**左长 `len = 1`**\n3. 左子树：中 `B` · 后 `B` → 输出 `B`\n4. 右子树：中 `DC` · 后 `DC` → 根 `C`，左 `D`\n→ 最终前序：**`ABCD`**", size=15.8, color=T.TEXT, line_spacing=1.45)

    # 还原后的树（先线后点）
    rp = {"A": (1020, 464), "B": (956, 528), "C": (1084, 528), "D": (1040, 592)}
    for u, v in [("A", "B"), ("A", "C"), ("C", "D")]:
        add_line(s, rp[u][0], rp[u][1], rp[v][0], rp[v][1], color=T.PRIMARY_LIGHT, width_px=2.5)
    for lbl, (cx, cy) in rp.items():
        _draw_node(s, cx, cy, 19, lbl, tone="pink" if lbl == "A" else ("mint" if lbl == "B" else "sky"), size=16)

    add_footer(s, 9, TOTAL, LABEL)


def slide_10_p1030_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1030：求先序排列（分治递归）完整 C++17 代码")

    add_code_box(
        s, 64, 152, 650, P1030_CODE,
        title="p1030_preorder.cpp", hl_lines=[6, 8, 9, 13, 14, 15],
        size_px=14.0, line_h_px=19.2, head_h=28, pad_y=8,
    )

    add_card(s, 744, 152, 472, 246, tone="sky", radius=16)
    add_text(s, 774, 176, 412, 28, "记住这 4 个下标边界！", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 774, 214, 412, 170, [
        "中序根在 `p`，左子树长 **`len = p - il`**。",
        "左子树：中 `[il, p-1]`，后 `[pl, pl+len-1]`",
        "右子树：中 `[p+1, ir]`，后 `[pl+len, pr-1]`",
        "后序末尾 `pr` 已作为根输出，须去掉！",
    ], size=15.0, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.35)

    add_card(s, 744, 418, 472, 210, tone="amber", radius=16)
    add_text(s, 774, 442, 412, 28, "变式：已知前序 + 中序求后序？", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 774, 480, 412, 128, "只需改 3 处：\n1. 根改为取前序**开头** `preS[pl]`；\n2. 递归左 `[pl+1, pl+len]`、右 `[pl+len+1, pr]`；\n3. 把 `cout << rt;` 移到**两句递归之后**！", size=15.0, color=T.TEXT, line_spacing=1.48)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_general_tree_sz(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 一般树与子树大小", "多叉树用 `vector<int> g[]` 存储 + 一次 DFS 求 `sz[]`")

    add_code_box(
        s, 64, 156, 560,
        [
            "vector<int> g[Maxn + 5];",
            "int sz[Maxn + 5], dep[Maxn + 5];",
            "void dfs(int u, int f)",
            "{",
            "    sz[u] = 1;           // 先算自己",
            "    dep[u] = dep[f] + 1;",
            "    for (int v : g[u])",
            "    {",
            "        if (v == f)      // 别走回父亲！",
            "            continue;",
            "        dfs(v, u);",
            "        sz[u] += sz[v];  // 汇总子树大小",
            "    }",
            "}",
        ],
        title="tree_sz_dfs.cpp", hl_lines=[5, 9, 10, 12],
        size_px=14.2, line_h_px=22.4, head_h=28, pad_y=10,
    )

    # 右侧：示范树标注 sz[u]（先线后点）
    add_card(s, 656, 156, 560, 354, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 28, "回溯汇总：`sz[u] = 1 + Σ sz[child]`", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    gp = {
        1: (936, 248),
        2: (804, 336),
        3: (936, 336),
        4: (1068, 336),
        5: (748, 424),
        6: (860, 424),
    }
    sz_lbl = {1: "sz=6", 2: "sz=3", 3: "sz=1", 4: "sz=1", 5: "sz=1", 6: "sz=1"}
    for u, v in [(1, 2), (1, 3), (1, 4), (2, 5), (2, 6)]:
        add_line(s, gp[u][0], gp[u][1], gp[v][0], gp[v][1], color=T.CARD_BORDER, width_px=2.5)
    for u, (cx, cy) in gp.items():
        _draw_node(s, cx, cy, 20, str(u), tone="mint" if u == 2 else ("sky" if u == 1 else "white"), size=16)
        if u == 1:
            add_text(s, cx + 26, cy - 11, 56, 22, sz_lbl[u], size=14, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        elif u == 2:
            add_text(s, cx - 80, cy - 11, 54, 22, sz_lbl[u], size=14, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        else:
            add_text(s, cx - 28, cy + 22, 56, 22, sz_lbl[u], size=14, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 680, 464, 512, 34, "无向边存两次，DFS 靠 **`if (v == f) continue;`** 防回头", size=14.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 656, 530, 560, 96, "`sz[]` 是树的万能基础量：\n求子树节点数、算每条边被经过的次数 **`sz[v] × (n - sz[v])`**、找**树的重心**都全靠它！", tone="sky", size=15.5)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_tree_diameter(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 树的直径", "树上最长的简单路径：经典**两次 DFS**（边权非负！）")

    # 左侧：两次 DFS 流程图
    add_card(s, 64, 156, 560, 344, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 28, "示例：边权全为 1，最长路径 `4 → 2 → 1 → 3 → 6`（长 4）", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    dp = {
        1: (344, 240),
        2: (244, 310),
        3: (444, 310),
        4: (184, 390),
        5: (304, 390),
        6: (504, 390),
    }
    dia_edges = {(4, 2), (2, 1), (1, 3), (3, 6)}
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6)]:
        is_d = (u, v) in dia_edges or (v, u) in dia_edges
        add_line(s, dp[u][0], dp[u][1], dp[v][0], dp[v][1], color=T.TONES["pink"]["strong"] if is_d else T.CARD_BORDER, width_px=3.6 if is_d else 2.0)
    for u, (cx, cy) in dp.items():
        tone = "pink" if u in (4, 6) else ("amber" if u in (1, 2, 3) else "white")
        _draw_node(s, cx, cy, 20, str(u), tone=tone, size=16)

    add_rect(s, 92, 428, 504, 56, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=10)
    add_text(s, 104, 432, 480, 48, "① 从任意点 `1` DFS 找最远点 **`a = 4`**（必是直径端点！）\n② 再从 **`a = 4`** DFS 找最远点 **`b = 6`**，距离就是直径！", size=14.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4)

    # 右侧：核心代码
    add_code_box(
        s, 656, 156, 560,
        [
            "int farNode, maxD;",
            "void dfs(int u, int f, int d)",
            "{",
            "    if (d > maxD)",
            "        maxD = d, farNode = u;",
            "    for (int v : g[u])",
            "    {",
            "        if (v == f) continue;",
            "        dfs(v, u, d + 1); // 带权改 d + w",
            "    }",
            "}",
            "// 调用两次即可：",
            "maxD = -1; dfs(1, 0, 0);",
            "maxD = -1; dfs(farNode, 0, 0);",
            "// 此时 maxD 即为树的直径！",
        ],
        title="tree_diameter.cpp", hl_lines=[4, 5, 13, 14],
        size_px=14.0, line_h_px=19.8, head_h=28, pad_y=8,
    )

    add_callout(s, 64, 536, 1152, 102, "**关键前提（千万记住！）**：两次 DFS 只在**所有边权 ≥ 0** 时成立！\n若树上有**负边权**，必须改用 **树形 DP**（对每个点维护向下最长链 `d1[u]` 和次长链 `d2[u]`，答案 = `max(d1[u] + d2[u])`）！", tone="pink", size=16.5)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_tree_centroid(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 树的重心", "删掉哪个点后，剩下的**最大连通块**最小？")

    add_code_box(
        s, 64, 156, 590,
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
            "    // 别忘了头顶那一块！",
            "    maxPart = max(maxPart, n - sz[u]);",
            "    if (maxPart < best)",
            "        best = maxPart, cent = u;",
            "}",
        ],
        title="tree_centroid.cpp", hl_lines=[11, 14, 15, 16],
        size_px=14.0, line_h_px=20.0, head_h=28, pad_y=8,
    )

    add_card(s, 684, 156, 532, 232, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 712, 180, 476, 28, "重心的 3 条神奇性质", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 712, 222, 476, 154, [
        "删掉重心后，所有连通块大小都 **`≤ n / 2`**（等价定义！）。",
        "一棵树**最多有 2 个重心**；若有 2 个，则一定相邻。",
        "所有点到**重心**的距离之和最小（经典选址题，如 P1364）。",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35)

    add_card(s, 684, 412, 532, 152, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 712, 434, 476, 28, "最容易漏掉的一行！", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 712, 470, 476, 80, "删掉点 `u` 后，除了各个儿子子树 `sz[v]`，\n**`u` 头顶（父亲方向）**还剩下一整块，\n大小正好是 **`n - sz[u]`**，千万别漏！", size=15.8, color=T.TEXT, line_spacing=1.45)

    add_callout(s, 64, 592, 1152, 60, "复杂度：只需 **1 次 DFS**，时间 **`O(n)`** · 空间 **`O(n)`**；在点分治中以重心作根可把树高稳稳压到 `O(log n)`！", tone="amber", size=16.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_lca_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 最近公共祖先 LCA", "朴素爬山太慢！一次跳 **`2^{k}`** 步才是倍增精髓")

    # 左侧：LCA 定义图示（先线后点）
    add_card(s, 64, 156, 520, 408, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 178, 464, 28, "什么是 `LCA(u, v)`？", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    lp = {
        1: (324, 240),
        2: (224, 314),
        3: (424, 314),
        4: (164, 396),
        5: (284, 396),
        6: (424, 396),
        7: (164, 474),
    }
    for u, v in [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (4, 7)]:
        col = T.TONES["violet"]["strong"] if (u, v) in ((2, 4), (4, 7), (2, 5)) else T.CARD_BORDER
        add_line(s, lp[u][0], lp[u][1], lp[v][0], lp[v][1], color=col, width_px=3.0 if col != T.CARD_BORDER else 2.0)
    for u, (cx, cy) in lp.items():
        tn = "violet" if u == 2 else ("pink" if u in (7, 5) else "white")
        _draw_node(s, cx, cy, 20, str(u), tone=tn, size=16)

    add_rect(s, 114, 508, 420, 38, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=10)
    add_text(s, 126, 508, 396, 38, "`LCA(7, 5) = 2`  |  `LCA(7, 6) = 1`  |  `LCA(2, 7) = 2`", size=14.6, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：朴素 vs 倍增
    add_card(s, 616, 156, 600, 194, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 644, 180, 544, 28, "朴素爬山法（一步一步走父亲）", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 644, 220, 544, 114, [
        "先把深的点一步步往上爬到和浅的点同深。",
        "再两点一起一步步往上爬，直到相遇。",
        "链状树 + `n, m = 5 × 10^{5}` → 最坏 **`O(nm) = 2.5 × 10^{11}`** 必超时！",
    ], size=15.8, bullet_color=T.TONES["pink"]["strong"], space_after=8)

    add_card(s, 616, 370, 600, 194, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 644, 394, 544, 28, "倍增思想（Binary Lifting）：一次跳 `2^{k}` 步！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 644, 434, 544, 114, [
        "任何整数都能拆成二进制和，例如 **`13 = 8 + 4 + 1`**。",
        "提前算好每个点往上跳 **`1, 2, 4, 8, ..., 2^{19}`** 步是谁。",
        "查询只需从大到小试跳 → 每次查询 **`O(log n)`**（最多 20 次！）。",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_callout(s, 64, 588, 1152, 66, "树上距离顺手就有了：**`dist(u, v) = dep[u] + dep[v] - 2 × dep[LCA(u, v)]`**！", tone="sky", size=17.5)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_binary_lifting_build(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 倍增表构建", "转移方程：`up[u][k] = up[up[u][k - 1]][k - 1]`")

    # 上部：链条跳转示意（先画弧线/箭线，再画圆点）
    add_card(s, 64, 154, 1152, 168, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 166, 1088, 26, "几何直觉：往上跳 **`2^{k}` 步** = 先跳 **`2^{k - 1}` 步**，再从落脚点继续跳 **`2^{k - 1}` 步**！", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    xs = [190, 390, 590, 790, 990]
    labels = ["u", "up[u][0]", "up[u][1]", "up[u][2]", "up[u][3]"]
    dists = ["-1", "-2", "-4", "-8"]
    # 底层水平箭头
    for i in range(4):
        add_arrow(s, xs[i] + 22, 268, xs[i + 1] - 22, 268, color=T.PRIMARY, width_px=2.4)
        add_text(s, (xs[i] + xs[i + 1]) / 2 - 42, 242, 84, 22, f"跳 2^{{{i}}}", size=14, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    # 顶部跨步示意图（示意 k=1 由两段 k=0 拼成）
    add_line(s, xs[0], 242, xs[0], 224, color=T.TONES["violet"]["strong"], width_px=2.0)
    add_line(s, xs[0], 224, xs[2], 224, color=T.TONES["violet"]["strong"], width_px=2.0)
    add_arrow(s, xs[2], 224, xs[2], 242, color=T.TONES["violet"]["strong"], width_px=2.0)
    add_text(s, xs[0], 197, xs[2] - xs[0], 24, "两段 2^{k-1} 拼成一段 2^{k}", size=14, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    for i, x in enumerate(xs):
        _draw_node(s, x, 268, 20, f"p{i}" if i else "u", tone="pink" if i == 0 else ("mint" if i == 2 else "sky"), size=15)
        add_text(s, x - 56, 292, 112, 22, labels[i], size=14, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    # 下部：DFS 构建代码 + 哨兵说明
    add_code_box(
        s, 64, 344, 620,
        [
            "int dep[Maxn + 5], up[Maxn + 5][20];",
            "void dfs(int u, int f)",
            "{",
            "    dep[u] = dep[f] + 1;",
            "    up[u][0] = f; // 跳 2^0 = 1 步是父亲",
            "    for (int k = 1; k <= 19; k++)",
            "        up[u][k] = up[up[u][k - 1]][k - 1];",
            "    for (int v : g[u])",
            "        if (v != f) dfs(v, u);",
            "}",
        ],
        title="build_up.cpp", hl_lines=[4, 5, 6, 7],
        size_px=14.2, line_h_px=21.2, head_h=28, pad_y=10,
    )

    add_card(s, 714, 344, 502, 280, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 742, 370, 446, 28, "3 个关键细节（为什么不会越界？）", size=18.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 742, 412, 446, 192, [
        "**必须先算 `up[u][k]`，再递归儿子 `v`！** 因为算 `u` 时，所有祖先的 `up` 表都已经填好了。",
        "**`0` 号点作哨兵**：全局数组默认 `dep[0] = 0, up[0][k] = 0`，跳过根后自动停在 `0`。",
        "**空间评估**：`5 × 10^{5} × 20 × 4` 字节 ≈ **`40 MB`**，远低于 `512 MB` 限制！",
    ], size=15.4, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.35)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_lca_query_steps(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 倍增查询三步曲", "记住顺序：先对齐深度 → 特判重合 → 一起停在 LCA 下方")

    add_code_box(
        s, 64, 154, 610,
        [
            "int lca(int u, int v)",
            "{",
            "    // 第 1 步：让 u 成为更深的点，对齐深度",
            "    if (dep[u] < dep[v]) swap(u, v);",
            "    for (int k = 19; k >= 0; k--)",
            "        if (dep[up[u][k]] >= dep[v])",
            "            u = up[u][k];",
            "    // 第 2 步：若重合，说明 v 就是 LCA",
            "    if (u == v) return u;",
            "    // 第 3 步：只要祖先不同就同时往上跳",
            "    for (int k = 19; k >= 0; k--)",
            "        if (up[u][k] != up[v][k])",
            "        {",
            "            u = up[u][k];",
            "            v = up[v][k];",
            "        }",
            "    // 最终停在 LCA 的正下方，再跳 1 步！",
            "    return up[u][0];",
            "}",
        ],
        title="query_lca.cpp", hl_lines=[6, 7, 9, 12, 18],
        size_px=14.0, line_h_px=20.0, head_h=28, pad_y=8,
    )

    steps = [
        ("1", "为什么要**从大到小**枚举 `k`？", "二进制拼凑：`19 → 0` 能凑出**任意**差值，且每个 `k` 最多用 1 次，不会跳多也不会漏跳。", "sky"),
        ("2", "第 1 步跳出根怎么办？", "因为 `dep[0] = 0 < dep[v]`（真实点深度 `≥ 1`），`dep[up[u][k]] >= dep[v]` 天然拦截 `0` 号点！", "mint"),
        ("3", "第 3 步为什么判 `!=` 而不是 `==`？", "若判相等会直接跳过头（上面全是公共祖先）。判 `!=` 才能精准停在 **LCA 正下方 1 步**，最后返回 **`up[u][0]`**！", "violet"),
    ]
    for idx, (num, title, desc, tone) in enumerate(steps):
        y = 154 + idx * 144
        add_card(s, 704, y, 512, 128, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 728, y + 18, 464, num, title, tone=tone, r=16, num_size=14, title_size=17.5)
        add_text(s, 774, y + 60, 418, 56, desc, size=14.8, color=T.TEXT_SUB, line_spacing=1.38)

    add_callout(s, 64, 594, 1152, 54, "口诀：**对齐深度大到小，`u == v` 先返回，不同齐跳停底下一格，答案 `up[u][0]`！**", tone="mint", size=16.5)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p3379_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 例题 3 分析", "洛谷 P3379：【模板】最近公共祖先（`n, m ≤ 5 × 10^{5}`）")

    add_card(s, 64, 158, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 28, "题意与数据规模", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 226, 504, 174, [
        "给定一棵 `n` 个节点的有根树，根为 **`s`**。",
        "接下来 `n - 1` 行给出无向边 `(u, v)`。",
        "共有 `m` 次询问，每次问节点 `a, b` 的 **`LCA(a, b)`**。",
        "规模：**`n, m ≤ 5 × 10^{5}`**（朴素法直接超时！）。",
    ], size=16.2, space_after=10)

    add_card(s, 656, 158, 560, 260, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 184, 504, 28, "参数设计：为什么 `k` 开到 `19`？", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 228, 504, 166,
        headers=["最大跳步", "数值", "能否覆盖 `n = 5 × 10^{5}`？"],
        rows=[
            ["`2^{18}`", "`262,144`", "不够（链状树会少跳！）"],
            ["**`2^{19}`**", "**`524,288`**", "**恰好覆盖，数组开 `[20]`！**"],
            ["`2^{20}`", "`1,048,576`", "也行，多占一倍内存"],
        ],
        col_widths=[120, 140, 244],
        header_size=14.8, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "mint", None],
    )

    add_card(s, 64, 444, 1152, 186, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 468, 1088, 28, "复杂度 & AC 必做优化清单", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 96, 510, 1088, 104, [
        "**时间复杂度**：DFS 预处理 `O(n log n)` + `m` 次查询 `O(m log n)`；总计约 `2 × 10^{7}` 次基本操作，稳过！",
        "**读写加速**：`n, m` 高达 `5 × 10^{5}`，必须加 **`ios::sync_with_stdio(false); cin.tie(0);`** 且换行用 **`'\\n'`**（绝不用 `endl`！）。",
        "**数组顺序**：`up[Maxn + 5][20]` 访问局部性好；若要进一步提速，可用 `lg[i]` 表把循环上界从 `19` 压到 `lg[dep[u]]`。",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.35)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_p3379_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 例题 3 代码", "洛谷 P3379：倍增 LCA 完整 C++17 代码")

    add_code_box(
        s, 64, 140, 560, P3379_CODE[:28],
        title="p3379_lca_1.cpp", hl_lines=[5, 10, 11, 21, 23, 24, 25, 26],
        size_px=13.5, line_h_px=14.8, head_h=24, pad_y=10,
    )
    add_code_box(
        s, 648, 140, 568, P3379_CODE[28:],
        title="p3379_lca_2.cpp", hl_lines=[1, 2, 3, 4, 6, 10, 11, 21],
        size_px=13.5, line_h_px=14.8, head_h=24, pad_y=10, start_ln=29,
    )

    add_callout(s, 64, 618, 1152, 44, "主函数 `dfs(s, 0)` 传哨兵 `0`！输出千万别用 `endl`（每秒刷新缓冲区会 TLE），统一 **`'\\n'`**！", tone="mint", size=15.5)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 避坑清单", "树与倍增 LCA 最常见的 6 个翻车点")

    pitfalls = [
        ("1", "无向树 DFS 忘判 `v == f`", "立刻在父子之间无限来回递归，直接 **爆栈 RE**！", "pink"),
        ("2", "P1305 用 `0` 当空节点", "`'a' - 'a' == 0` 是合法节点！应初始化 `-1` 或判断 `'*'`。", "amber"),
        ("3", "还原树时后序区间算错", "右子树后序起点是 `pl + len`，终点是 `pr - 1`（去掉根）。", "pink"),
        ("4", "负边权误用两次 DFS", "有负边时两次 DFS 会错！请改用树形 DP 算最长+次长链。", "amber"),
        ("5", "重心漏算头顶 `n - sz[u]`", "删 `u` 除了各子树，还剩父亲方向一块 `n - sz[u]`！", "violet"),
        ("6", "LCA 数组开小或忘关同步", "`5 × 10^{5}` 须开 `up[Maxn + 5][20]`，且加 `tie(0)` + `'\\n'`。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=18.5)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 19, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 总结与课后题单", "一页回顾第 19 讲：二叉树与树的核心算法体系")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "核心知识卡片速览", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**二叉树遍历**：前（根左右）/ 中（左根右）/ 后（左右根）/ 层序（BFS）。",
        "**还原树形**：中序劈左右，前序看头、后序看尾。",
        "**子树大小**：`sz[u] = 1 + Σ sz[v]`（记得 `if (v == f) continue;`）。",
        "**直径与重心**：两次 DFS（非负权）；`maxPart ≤ n / 2`。",
        "**倍增 LCA**：`up[u][k] = up[up[u][k-1]][k-1]`，`O(log n)` 查询。",
    ], size=16.0, space_after=12, line_spacing=1.38)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 19 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1305", "新二叉树", "建树 + 前序遍历"],
            ["P1030", "求先序排列", "中序 + 后序还原"],
            ["P4913", "二叉树深度", "DFS 深度模板"],
            ["P1364", "医院设置", "树的重心 / 距离和"],
            ["P3379", "【模板】LCA", "倍增 LCA + 快读"],
        ],
        col_widths=[96, 194, 214],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 20 讲）：**图论基础、存图与二分图判定**", size=16.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "从树迈向一般图：只要多学会“**怎么存边**”和“**怎么防环**”，整片图论大陆就向你敞开！", tone="mint", size=16.8)
    add_footer(s, 20, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_tree_basics,
        slide_04_btree_storage,
        slide_05_four_traversals,
        slide_06_traversal_templates,
        slide_07_p1305_intro,
        slide_08_p1305_code,
        slide_09_reconstruct_theory,
        slide_10_p1030_code,
        slide_11_general_tree_sz,
        slide_12_tree_diameter,
        slide_13_tree_centroid,
        slide_14_lca_intro,
        slide_15_binary_lifting_build,
        slide_16_lca_query_steps,
        slide_17_p3379_intro,
        slide_18_p3379_code,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
