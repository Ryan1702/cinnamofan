"""生成第 14 讲 PPTX：并查集（CinnamoFan 天空浅蓝白主题，18 页）."""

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

TOTAL = 18
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 14 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "14-并查集.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P3367_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "int fa[Maxn + 5], sz[Maxn + 5];",
    "int Find(int x)",
    "{",
    "    if (fa[x] == x)",
    "        return x;",
    "    return fa[x] = Find(fa[x]);",
    "}",
    "void Merge(int x, int y)",
    "{",
    "    int fx = Find(x), fy = Find(y);",
    "    if (fx == fy)",
    "        return;",
    "    if (sz[fx] < sz[fy])",
    "        swap(fx, fy);",
    "    fa[fy] = fx;",
    "    sz[fx] += sz[fy];",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        fa[i] = i;",
    "        sz[i] = 1;",
    "    }",
    "    while (m--)",
    "    {",
    "        int z, x, y;",
    "        cin >> z >> x >> y;",
    "        if (z == 1)",
    "            Merge(x, y);",
    "        else",
    "            cout << (Find(x) == Find(y) ? 'Y' : 'N') << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

P1111_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "#define Maxm 100000",
    "using namespace std;",
    "struct Edge",
    "{",
    "    int u, v, t;",
    "};",
    "Edge e[Maxm + 5];",
    "int fa[Maxn + 5], sz[Maxn + 5];",
    "bool cmp(const Edge &a, const Edge &b)",
    "{",
    "    return a.t < b.t;",
    "}",
    "int Find(int x)",
    "{",
    "    if (fa[x] == x)",
    "        return x;",
    "    return fa[x] = Find(fa[x]);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "        cin >> e[i].u >> e[i].v >> e[i].t;",
    "    if (n == 1)",
    "    {",
    "        cout << 0 << '\\n';",
    "        return 0;",
    "    }",
    "    sort(e + 1, e + m + 1, cmp);",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        fa[i] = i;",
    "        sz[i] = 1;",
    "    }",
    "    int cnt = n;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int fx = Find(e[i].u), fy = Find(e[i].v);",
    "        if (fx != fy)",
    "        {",
    "            if (sz[fx] < sz[fy])",
    "                swap(fx, fy);",
    "            fa[fy] = fx;",
    "            sz[fx] += sz[fy];",
    "            cnt--;",
    "            if (cnt == 1)",
    "            {",
    "                cout << e[i].t << '\\n';",
    "                return 0;",
    "            }",
    "        }",
    "    }",
    "    cout << -1 << '\\n';",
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
    add_text(slide, cx - r, cy - r, 2 * r, 2 * r, str(label), size=size, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 14 讲", tone="sky", size=15)

    add_text(s, 72, 224, 640, 110, "并查集", size=58, color=T.TEXT, bold=True, line_spacing=1.15)
    add_text(s, 72, 344, 620, 34, "Disjoint Set Union (DSU) / Union-Find", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 398, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 424, 620, 70, "只用 `fa[]` 和 `sz[]` 两个数组，就能把动态合并与\n连通性查询压到惊人的近似 **`O(1)`**！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "路径压缩", tone="sky", size=15)
    add_chip(s, 238, 536, 156, 38, "按大小合并", tone="mint", size=15)
    add_chip(s, 408, 536, 152, 38, "判环与连通块", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：压缩后的星形树（先画箭头再画圆）
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心结构预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 204, 406, 24, "路径压缩后：所有点直接指向根老大 `1`", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 背景箭头
    add_arrow(s, 862, 336, 956, 274, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 977, 330, 977, 282, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 1092, 336, 998, 274, color=T.PRIMARY, width_px=2.2)
    # 节点
    _draw_node(s, 977, 260, 24, "1", tone="amber", size=18)
    _draw_node(s, 850, 350, 22, "2", tone="sky", size=16)
    _draw_node(s, 977, 350, 22, "3", tone="sky", size=16)
    _draw_node(s, 1104, 350, 22, "4", tone="sky", size=16)

    add_rect(s, 782, 404, 390, 86, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 412, 362, 70, "`return fa[x] = Find(fa[x]);`\n双优化单次摊还 **`O(α(n))` ≈ `O(1)`！**", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_chip(s, 786, 516, 382, 38, "配套：洛谷 P3367 模板 & P1111 修复公路", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "动态连通块与森林表示", "学会用 `fa[x]` 数组表示一棵棵“帮派树”，\n用根结点作为整个集合的唯一代表。", "sky", 64, 158),
        ("02", "路径压缩 + 按大小合并", "彻底理解两项黄金优化如何把 `O(n)` 退化链\n压扁成近似常数 **`O(α(n))`** 的神速查询！", "violet", 656, 158),
        ("03", "无向图判环与连通分量", "只用 `Find(u) == Find(v)` 就能秒判成环，\n维护 `cnt` 和 `sz[]` 实时掌握图的结构。", "mint", 64, 348),
        ("04", "两大经典题 AC", "手推并写出洛谷 P3367（【模板】并查集）\n与 P1111（修复公路 / Kruskal 启蒙）。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=16.5, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "地位定位：并查集是竞赛里**代码最短、性价比最高**的数据结构之一，也是后续最小生成树（Kruskal）的核心引擎！", tone="sky", size=17.5)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_problem_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 动态连通块直觉", "不断“交朋友 / 修公路”，怎么快速回答“是不是一伙人”？")

    add_card(s, 64, 160, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 186, 500, 30, "朴素染色法：数组 `col[i]` 存所属团队号", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 234, 500, 162, [
        "查询 `x, y` 是否同组：比较 `col[x] == col[y]` → **`O(1)`**。",
        "合并 `x, y` 两组：把所有 `col[i] == col[y]` 的人全改成 `col[x]`！",
        "每次合并都要扫一遍数组 **`O(n)`** → `m = 10^{6}` 必超时！",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 160, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 186, 500, 30, "并查集绝招：别改全员编号，让老大认老大！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 234, 500, 162, [
        "每个团队选一个**代表元（根老大）**，其他人只记住自己的**上级 `fa[x]`**。",
        "**合并（Union / Merge）**：只改**一个指针** `fa[fy] = fx`！",
        "**查询（Find）**：顺着上级一路往上找老大，看两人老大是否相同！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 460, 1152, 162, "名字由来：**并（Union）** 合并两个集合；**查（Find）** 查询元素属于哪个集合；**集（Set）** 互不相交的若干集合。\n核心权衡：把合并从修改一整群人变成**修改一个根结点指向**，配合两大优化后**并和查几乎都是 `O(1)`！**", tone="sky", size=17.5)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_forest_representation(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 森林表示法", "用 `fa[]` 数组表示森林：根结点的标志是 **`fa[x] == x`**")

    # 左侧：两棵树的森林示意图（先画箭头再画圆）
    add_card(s, 64, 158, 592, 306, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 170, 536, 26, "两个连通块：`{1, 2, 3, 4}` 与 `{5, 6}`", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 左树箭头（指向父亲）
    add_arrow(s, 176, 314, 230, 270, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 314, 314, 260, 270, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 162, 396, 162, 352, color=T.PRIMARY, width_px=2.2)
    # 右树箭头
    add_arrow(s, 514, 316, 514, 278, color=T.TONES["mint"]["strong"], width_px=2.2)
    # 自环文字提示
    add_text(s, 185, 202, 120, 22, "根 `fa[1]=1`", size=14, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 454, 202, 120, 22, "根 `fa[5]=5`", size=14, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    # 节点
    _draw_node(s, 245, 254, 22, "1", tone="amber", size=17)
    _draw_node(s, 162, 330, 22, "2", tone="sky", size=16)
    _draw_node(s, 328, 330, 22, "3", tone="sky", size=16)
    _draw_node(s, 162, 418, 22, "4", tone="sky", size=16)
    _draw_node(s, 514, 254, 22, "5", tone="mint", size=17)
    _draw_node(s, 514, 338, 22, "6", tone="mint", size=16)

    # 右侧：初始化代码
    add_code_box(
        s, 686, 158, 530,
        [
            "int fa[Maxn + 5], sz[Maxn + 5];",
            "// 初始时，每个人自己就是一个集合",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    fa[i] = i; // 自己是自己的根老大",
            "    sz[i] = 1; // 初始集合大小都是 1",
            "}",
        ],
        title="dsu_init.cpp", hl_lines=[5, 6],
        size_px=14.6, line_h_px=27.0, head_h=30, pad_y=12,
    )

    add_card(s, 64, 488, 1152, 148, tone="sky", radius=16)
    add_text(s, 94, 502, 1088, 24, "对应的 `fa[]` 数组（下标 `x` 存它的直接上级）：", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 560, ["1", "1", "1", "2", "5", "5"],
        cell_w=96, cell_h=46, gap=16,
        indices=["x = 1 (根)", "x = 2", "x = 3", "x = 4", "x = 5 (根)", "x = 6"],
        tones=["amber", "sky", "sky", "sky", "mint", "mint"], size=20,
        center_in=(64, 1152),
    )
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_naive_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 朴素版与隐患", "不加优化会怎样？—— 退化成一根长链，查询变 **`O(n)`**！")

    add_code_box(
        s, 64, 158, 560,
        [
            "// 朴素 Find：一步步往上爬",
            "int Find(int x)",
            "{",
            "    while (fa[x] != x)",
            "        x = fa[x];",
            "    return x;",
            "}",
            "// 朴素 Merge：随便挂",
            "void Merge(int x, int y)",
            "{",
            "    int fx = Find(x), fy = Find(y);",
            "    if (fx != fy)",
            "        fa[fy] = fx;",
            "}",
        ],
        title="dsu_naive.cpp", hl_lines=[4, 5, 13],
        size_px=14.0, line_h_px=20.2, head_h=26, pad_y=8,
    )

    # 右侧：长链退化图
    add_card(s, 656, 158, 560, 326, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 686, 182, 500, 28, "最坏情况：连续合并 `1←2`, `2←3`, `3←4`, `4←5`", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 横向长链箭头（先画箭头）
    xs = [734, 834, 934, 1034, 1134]
    for i in range(4):
        add_arrow(s, xs[i + 1] - 24, 290, xs[i] + 24, 290, color=T.TONES["pink"]["strong"], width_px=2.4)
    for idx, x in enumerate(xs):
        _draw_node(s, x, 290, 22, str(idx + 1), tone="amber" if idx == 0 else "pink", size=17)

    add_text(s, 686, 344, 500, 116, "每次调用 `Find(5)` 都要走：`5 → 4 → 3 → 2 → 1`\n当 `n = 2 × 10^{5}` 排成一条长链后，\n做 `m = 10^{6}` 次查询就是 **`O(n × m) = 2 × 10^{11}`**！\n**必须压缩树高！**", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_callout(s, 64, 518, 1152, 106, "拯救方案只有两招，各只需加 **1~2 行代码**：\n① **路径压缩**（查的时候顺手拍扁树）   +   ② **按大小合并**（合的时候矮树挂到高树下）！", tone="mint", size=17.5)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_path_compression(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 优化一：路径压缩", "顺手牵羊：`Find(5)` 走过一趟，全路径直接认老大 `1`！")

    # 上方对比卡片：左 BEFORE，右 AFTER（箭头先画）
    add_card(s, 64, 158, 520, 260, tone="pink", radius=16)
    add_text(s, 88, 180, 472, 26, "压缩前：`Find(5)` 要跳 4 步", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    xs = [128, 224, 320, 416, 512]
    for i in range(4):
        add_arrow(s, xs[i + 1] - 24, 294, xs[i] + 24, 294, color=T.TONES["pink"]["strong"], width_px=2.2)
    for idx, x in enumerate(xs):
        _draw_node(s, x, 294, 21, str(idx + 1), tone="amber" if idx == 0 else "pink", size=16)
    add_text(s, 88, 356, 472, 42, "链长 `4`：下一次查 `5` 还得重走 4 步！", size=15, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 600, 288, 676, 288, color=T.PRIMARY, width_px=3.6)

    add_card(s, 696, 158, 520, 260, tone="mint", radius=16)
    add_text(s, 720, 180, 472, 26, "压缩后：沿途 `2, 3, 4, 5` 全连根 `1`！", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_arrow(s, 796, 320, 938, 260, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 902, 320, 945, 266, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 1008, 320, 967, 266, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 1114, 320, 974, 260, color=T.TONES["mint"]["strong"], width_px=2.2)
    _draw_node(s, 956, 246, 22, "1", tone="amber", size=17)
    for idx, bx in enumerate([796, 902, 1008, 1114], start=2):
        _draw_node(s, bx, 336, 20, str(idx), tone="mint", size=16)
    add_text(s, 720, 372, 472, 34, "以后查 `2, 3, 4, 5` 全部只要 **1 步**！", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 下方核心代码 + 讲解
    add_code_box(
        s, 64, 444, 540,
        [
            "int Find(int x)",
            "{",
            "    if (fa[x] == x)",
            "        return x;",
            "    return fa[x] = Find(fa[x]);",
            "}",
        ],
        title="find_compress.cpp", hl_lines=[5],
        size_px=15.0, line_h_px=24.0, head_h=28, pad_y=10,
    )

    add_card(s, 636, 444, 580, 198, tone="sky", radius=16)
    add_text(s, 666, 466, 520, 28, "逐字读懂神奇的一行：`return fa[x] = Find(fa[x]);`", size=17.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 666, 506, 520, 120, [
        "先递归求出最顶上的真根老大 `Find(fa[x])`。",
        "再把返回值**直接赋给 `fa[x]`**（回溯时沿途全改指向根）。",
        "最后把这个根继续向上返回。**一行代码，完成查找 + 拍扁！**",
    ], size=15.5, bullet_color=T.PRIMARY, space_after=8)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_union_by_size(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 优化二：按大小合并", "永远把**小树挂到大树下面**，并顺带维护 `sz[]`！")

    add_card(s, 64, 158, 560, 268, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 180, 504, 26, "正确合并：小树 `{5, 6}` (`sz=2`) → 挂到大根 `1` (`sz=4`)", size=15.6, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 左大树 + 虚线合并箭头（先画线）
    add_arrow(s, 212, 314, 250, 266, color=T.PRIMARY, width_px=2.0)
    add_arrow(s, 308, 314, 270, 266, color=T.PRIMARY, width_px=2.0)
    add_arrow(s, 200, 384, 200, 344, color=T.PRIMARY, width_px=2.0)
    add_arrow(s, 452, 384, 452, 344, color=T.TONES["mint"]["strong"], width_px=2.0)
    add_arrow(s, 434, 314, 282, 258, color=T.TONES["amber"]["strong"], width_px=2.6)

    _draw_node(s, 260, 252, 22, "1", tone="amber", size=17)
    _draw_node(s, 200, 326, 20, "2", tone="sky", size=15)
    _draw_node(s, 320, 326, 20, "3", tone="sky", size=15)
    _draw_node(s, 200, 392, 20, "4", tone="sky", size=15)
    _draw_node(s, 452, 326, 20, "5", tone="mint", size=15)
    _draw_node(s, 452, 392, 20, "6", tone="mint", size=15)

    add_text(s, 338, 240, 180, 36, "树高依然是 **3**！\n`sz[1] = 4 + 2 = 6`", size=14.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3)

    add_code_box(
        s, 656, 158, 560,
        [
            "void Merge(int x, int y)",
            "{",
            "    int fx = Find(x), fy = Find(y);",
            "    if (fx == fy)",
            "        return;",
            "    if (sz[fx] < sz[fy])",
            "        swap(fx, fy);",
            "    fa[fy] = fx;    // 小根挂到大根下",
            "    sz[fx] += sz[fy];",
            "}",
        ],
        title="merge_by_size.cpp", hl_lines=[6, 7, 8, 9],
        size_px=14.2, line_h_px=22.0, head_h=26, pad_y=8,
    )

    add_callout(s, 64, 464, 1152, 164, "为什么“小挂大”能稳稳控制树高？\n每当某个结点所在的树高 `+1`，它所属集合的大小**至少翻倍（`× 2`）**！\n一个大小为 `n` 的集合最多只能翻倍 **`log_{2} n`** 次 → 就算不用路径压缩，树高也永远 **`≤ log_{2} n`**！\n顺带福利：想知道 `x` 所在连通块有多少个点？直接读 **`sz[Find(x)]`**，**`O(1)`**！", tone="sky", size=16.8)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_complexity(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 复杂度全景", "路径压缩 + 按大小合并，到底有多快？")

    add_table(
        s, 64, 166, 1152, 316,
        headers=["实现版本", "单次最坏/摊还复杂度", "处理 `n = 2×10^{5}, m = 10^{6}`", "代码增量"],
        rows=[
            ["朴素版（无优化）", "最坏 **`O(n)`**", "可能退化超时 TLE", "基础 8 行"],
            ["仅按大小合并（或按秩）", "最坏 **`O(log n)`**", "约 `1.8 × 10^{7}` 次，稳过", "多 3 行 + `sz[]`"],
            ["仅路径压缩", "摊还 `O(log n)`（极快）", "通常稳过，极个别构造卡", "只改 1 行"],
            ["**路径压缩 + 按大小合并**", "**摊还 `O(α(n))`**", "**≈ `O(1)`，毫秒级通过！**", "双优化 12 行"],
        ],
        col_widths=[320, 260, 352, 220],
        header_size=15.8, cell_size=15.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", None, "sky", "mint"],
    )

    add_callout(s, 64, 514, 1152, 114, "什么是反阿克曼函数 **`α(n)`**？\n它增长慢到不可思议：即使 `n = 10^{80}`（全宇宙原子的总数！），**`α(n) ≤ 4`**！\n所以在任何算法竞赛中，双优化并查集的单次操作时间都可以放心当作**常数 `O(1)`**！", tone="violet", size=17.2)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_p3367_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 题意", "洛谷 P3367：【模板】并查集（`n ≤ 2×10^{5}, m ≤ 10^{6}`）")

    add_card(s, 64, 160, 620, 270, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 564, 30, "题目操作说明", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 564, 180, [
        "初始有 `n` 个元素 `1..n`，各自独立成一个集合。",
        "共 `m` 次操作，每行三个整数 `z, x, y`：",
        "**`z = 1`**：合并 `x` 和 `y` 所在的集合；",
        "**`z = 2`**：询问 `x` 和 `y` 是否在同一集合，输出 **`Y`** 或 **`N`**。",
    ], size=16.5, space_after=11)

    add_card(s, 712, 160, 504, 270, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 740, 184, 448, 30, "官方样例（`n = 4, m = 7`）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 740, 226, 448,
        [
            "4 7      // n=4 个点, m=7 次操作",
            "2 1 2    // -> N",
            "1 1 2    // 合并 {1} 与 {2}",
            "2 1 2    // -> Y",
            "1 3 4    // 合并 {3} 与 {4}",
            "2 1 4    // -> N",
            "1 2 3    // 合并 {1,2} 与 {3,4}",
            "2 1 4    // -> Y",
        ],
        title="sample_p3367.txt",
        size_px=14.0, line_h_px=18.2, head_h=24, pad_y=6, show_ln=False,
    )

    add_callout(s, 64, 466, 1152, 154, "读入与输出提示：`m` 最高达到 **`10^{6}`**！\n务必加上 **`ios::sync_with_stdio(false); cin.tie(0);`** 并使用 **`'\\n'`** 换行（不要用 `endl`，否则每次刷新缓冲区会超时）！", tone="amber", size=17.5)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_p3367_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 手推", "逐步追踪官方样例：7 次操作的 `fa[]` 与 `sz[]` 变化")

    add_table(
        s, 64, 158, 1152, 412,
        headers=["步骤", "操作 `(z, x, y)`", "执行逻辑", "`fa[1..4]`", "`sz[1..4]`", "输出"],
        rows=[
            ["初始", "—", "各自为根", "`[1, 2, 3, 4]`", "`[1, 1, 1, 1]`", "—"],
            ["1", "`2 1 2`", "`Find(1)=1 ≠ Find(2)=2`", "`[1, 2, 3, 4]`", "`[1, 1, 1, 1]`", "**`N`**"],
            ["2", "`1 1 2`", "大小相等，`fa[2] = 1`", "`[1, 1, 3, 4]`", "`[2, 1, 1, 1]`", "—"],
            ["3", "`2 1 2`", "`Find(1)=1 == Find(2)=1`", "`[1, 1, 3, 4]`", "`[2, 1, 1, 1]`", "**`Y`**"],
            ["4", "`1 3 4`", "大小相等，`fa[4] = 3`", "`[1, 1, 3, 3]`", "`[2, 1, 2, 1]`", "—"],
            ["5", "`2 1 4`", "`Find(1)=1 ≠ Find(4)=3`", "`[1, 1, 3, 3]`", "`[2, 1, 2, 1]`", "**`N`**"],
            ["6", "`1 2 3`", "`Find(2)=1, Find(3)=3` → `fa[3]=1`", "`[1, 1, 1, 3]`", "`[4, 1, 2, 1]`", "—"],
            ["7", "`2 1 4`", "`Find(4)` 路径压缩 **`fa[4]=1`**！", "**`[1, 1, 1, 1]`**", "`[4, 1, 2, 1]`", "**`Y`**"],
        ],
        col_widths=[74, 168, 344, 232, 224, 110],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "pink", "sky", "mint", "sky", "pink", "sky", "mint"],
    )

    add_callout(s, 64, 594, 1152, 54, "惊喜看**第 7 步**：查询 `Find(4)` 时顺带把 `fa[4]` 从 `3` 改成了 **`1`**！输出序列 **`N, Y, N, Y`** 完全吻合！", tone="mint", size=16.5)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_p3367_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P3367：【模板】并查集 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 560, P3367_CODE[:20],
        title="p3367_part1.cpp (1/2)", hl_lines=[9, 13, 14, 18, 19],
        size_px=13.6, line_h_px=19.2, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 648, 148, 568, P3367_CODE[20:],
        title="p3367_part2.cpp (2/2)", hl_lines=[3, 4, 9, 10, 19],
        size_px=13.6, line_h_px=17.4, head_h=24, pad_y=6, start_ln=21,
    )

    add_callout(s, 64, 594, 1152, 54, "双优化标准模板：建议**整段背熟**！以后写连通块、判环、Kruskal 最小生成树全都直接套这 20 行！", tone="sky", size=16.5)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_cycle_detection(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 经典应用一", "无向图判环：连边前先问 **`Find(u) == Find(v)`**")

    add_card(s, 64, 160, 560, 290, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 184, 504, 28, "加边 `(2, 3)` 的瞬间：三角形环诞生！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 画三角形（先画边，再画圆）
    add_line(s, 344, 248, 224, 378, color=T.PRIMARY, width_px=3.0)
    add_line(s, 344, 248, 464, 378, color=T.PRIMARY, width_px=3.0)
    add_line(s, 224, 378, 464, 378, color=T.TONES["pink"]["strong"], width_px=3.4, dash=True)
    _draw_node(s, 344, 248, 23, "1", tone="amber", size=18)
    _draw_node(s, 224, 378, 23, "2", tone="sky", size=18)
    _draw_node(s, 464, 378, 23, "3", tone="sky", size=18)
    add_text(s, 194, 404, 300, 30, "虚线新边 `(2, 3)` 触发判环!", size=14.8, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_code_box(
        s, 656, 160, 560,
        [
            "bool hasCycle = false;",
            "for (int i = 1; i <= m; i++)",
            "{",
            "    int fx = Find(u[i]), fy = Find(v[i]);",
            "    if (fx == fy) // 已连通，再连必成环!",
            "    {",
            "        hasCycle = true;",
            "        break;",
            "    }",
            "    Merge(fx, fy);",
            "}",
        ],
        title="detect_cycle.cpp", hl_lines=[5, 7],
        size_px=14.2, line_h_px=22.0, head_h=28, pad_y=8,
    )

    add_callout(s, 64, 488, 1152, 134, "为什么等价？因为 `u` 和 `v` 若已经在同一个连通块里，说明原图中**已经存在一条 `u ↔ v` 的路径**；\n此时再强行加上边 `(u, v)`，新边就和原有路径首尾相接，**必然形成一个环！**\n（提示：本方法专用于**无向图**；有向图判环需要用拓扑排序或 DFS 三色标记！）", tone="sky", size=16.8)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_components_count(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 经典应用二", "实时统计**连通分量个数 `cnt`** 与**集合大小 `sz[]`**")

    add_card(s, 64, 160, 560, 260, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 186, 500, 30, "核心不变量：连通分量数 = 根老大个数", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 94, 234, 500, 164, [
        "初始 `n` 个孤立点 → **`cnt = n`**（有 `n` 个根）。",
        "每当一次合并满足 **`fx != fy`**（真的把两块并成一块）：根数减 1 → **`cnt--`**！",
        "若 `fx == fy`（原本就在一块）：**绝不能减 `cnt`**，也不该改 `sz[]`！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_code_box(
        s, 656, 160, 560,
        [
            "int cnt = n; // 初始 n 个连通块",
            "void Merge(int x, int y)",
            "{",
            "    int fx = Find(x), fy = Find(y);",
            "    if (fx == fy) return;",
            "    if (sz[fx] < sz[fy]) swap(fx, fy);",
            "    fa[fy] = fx;",
            "    sz[fx] += sz[fy];",
            "    cnt--; // 真正合并成功才减 1!",
            "}",
        ],
        title="count_components.cpp", hl_lines=[1, 5, 8, 9],
        size_px=14.4, line_h_px=21.2, head_h=28, pad_y=8,
    )

    add_callout(s, 64, 464, 1152, 162, "三件套随手查：\n• 全图是否连通？ → 判断 **`cnt == 1`** （**`O(1)`**）\n• 某个点 `x` 所在块有几个点？ → 读取 **`sz[Find(x)]`** （**`O(1)`**）\n• 还需要再修几条路才能全连通？ → **`cnt - 1`** 条！（比如洛谷 P1536 村村通）", tone="mint", size=17.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_p1111_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 转化", "洛谷 P1111：修复公路（按时间排序 + 并查集）")

    add_card(s, 64, 158, 620, 260, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 92, 182, 564, 30, "题目描述（`n ≤ 1000, m ≤ 10^{5}`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 224, 564, 174, [
        "`n` 个村庄被地震隔断，共有 `m` 条受损公路可修复。",
        "第 `i` 条公路连接 `(u, v)`，**同时开工**并在第 `t` 时刻修好通车。",
        "问**最早什么时刻**任意两村庄都能互相到达？若最终仍不连通输出 **`-1`**。",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=11)

    add_card(s, 712, 158, 504, 260, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 740, 182, 448, 30, "解题思路：按修复时间 `t` 升序“快进”", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 740, 224, 448, 174, [
        "1. 把 `m` 条公路按 `t` **从小到大排序**。",
        "2. 依次模拟每条路修好：用并查集合并 `u` 和 `v`。",
        "3. 第一次让 **`cnt == 1`** 的那条路的 `t`，就是**最早全部连通的时刻**！",
    ], size=16, bullet_color=T.PRIMARY, space_after=11)

    add_callout(s, 64, 456, 1152, 166, "隐藏彩蛋：你刚才想出来的思路，其实就是大名鼎鼎的 **Kruskal 最小生成树算法** 的灵魂！\n（按边权升序扫边 + 并查集跳过已连通边，选出的正好是 `n - 1` 条边构成一棵生成树！）\n特别注意边界：如果 **`n == 1`**，原本就已经连通，最早时刻是 **`0`**（而不是 `-1`）！", tone="violet", size=17)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_p1111_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 手推", "官方样例：`n = 4, m = 4`，按时间排序逐步修路")

    add_table(
        s, 64, 158, 690, 286,
        headers=["排序顺序", "公路 `(u, v, t)`", "合并前连通？", "合并后集合", "剩余 `cnt`"],
        rows=[
            ["初始", "—", "—", "`{1} {2} {3} {4}`", "`4`"],
            ["第 1 条", "`(4, 2, t=3)`", "否 → 合并", "`{1} {2,4} {3}`", "`3`"],
            ["第 2 条", "`(1, 3, t=4)`", "否 → 合并", "`{1,3} {2,4}`", "`2`"],
            ["第 3 条", "`(1, 4, t=5)`", "否 → 合并", "**`{1,2,3,4}`**", "**`1` 达成!**"],
            ["第 4 条", "`(1, 2, t=6)`", "不执行", "已结束并返回 **`5`**", "—"],
        ],
        col_widths=[96, 160, 134, 186, 114],
        header_size=14.8, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "sky", "mint", "slate"],
    )

    # 右侧：最终连通图
    add_card(s, 782, 158, 434, 286, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 804, 178, 390, 26, "`t = 5` 时刻：刚好形成生成树！", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 边（先画）
    add_line(s, 900, 260, 900, 382, color=T.PRIMARY, width_px=2.8)          # 1-3 (t=4)
    add_line(s, 900, 260, 1094, 382, color=T.TONES["mint"]["strong"], width_px=3.2) # 1-4 (t=5)
    add_line(s, 1094, 260, 1094, 382, color=T.PRIMARY, width_px=2.8)        # 2-4 (t=3)
    add_line(s, 900, 260, 1094, 260, color=T.TEXT_MUTED, width_px=1.6, dash=True) # 1-2 (t=6)

    _draw_node(s, 900, 260, 22, "1", tone="amber", size=17)
    _draw_node(s, 1094, 260, 22, "2", tone="sky", size=17)
    _draw_node(s, 900, 382, 22, "3", tone="sky", size=17)
    _draw_node(s, 1094, 382, 22, "4", tone="sky", size=17)

    add_text(s, 962, 228, 70, 22, "t=6 不用", size=14, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 842, 308, 46, 22, "t=4", size=14, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 1106, 308, 46, 22, "t=3", size=14, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 962, 344, 72, 22, "t=5!", size=14, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 476, 1152, 150, "时间复杂度：排序 **`O(m log m)`** + 并查集 **`O(m · α(n))`** → 轻松通过 `m = 10^{5}`！\n如果遍历完所有 `m` 条公路后依然有 `cnt > 1`，说明整个图本来就不连通，输出 **`-1`**！", tone="mint", size=17.5)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_p1111_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码", "洛谷 P1111：修复公路 完整 C++17 代码")

    add_code_box(
        s, 64, 136, 558, P1111_CODE[:28],
        title="p1111_part1.cpp (1/2)", hl_lines=[11, 13, 19],
        size_px=13.5, line_h_px=14.8, head_h=24, pad_y=10,
    )
    add_code_box(
        s, 646, 136, 570, P1111_CODE[28:],
        title="p1111_part2.cpp (2/2)", hl_lines=[1, 2, 6, 12, 16, 22, 23, 25],
        size_px=13.5, line_h_px=13.4, head_h=24, pad_y=9, start_ln=29,
    )

    add_callout(s, 64, 610, 1152, 48, "完整包含：`struct Edge` 按 `t` 排序 · `n == 1` 特判输出 `0` · 首次 `cnt == 1` 立刻输出 · 无解输出 `-1`！", tone="amber", size=16.5)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 避坑清单", "并查集最常见的 6 个低级 Bug")

    pitfalls = [
        ("1", "忘记初始化 `fa[]` / `sz[]`", "漏写 `fa[i] = i; sz[i] = 1;`，结果 `Find` 全都卡死返回 `0`！", "pink"),
        ("2", "直接写 `fa[y] = x`", "大错特错！必须合并**根结点**：`fx = Find(x); fy = Find(y); fa[fy] = fx;`！", "amber"),
        ("3", "漏写 `if (fx == fy) return;`", "重复合并同一个集合会让 **`sz[fx]` 翻倍**、**`cnt` 多减 1**！", "pink"),
        ("4", "查询时直接比较 `fa[x] == fa[y]`", "路径压缩并非时刻全部到位，判同组**永远必须用 `Find(x) == Find(y)`**！", "violet"),
        ("5", "P1111 漏特判 `n == 1` / `-1`", "`n = 1` 时不用修路就是 `0`；全修完还不连通要输出 **`-1`**。", "amber"),
        ("6", "`m = 10^{6}` 忘关同步 / 用 `endl`", "加 `ios::sync_with_stdio(false); cin.tie(0);` 并用 `'\\n'`。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 总结与拓展", "并查集家族进阶路线 & 第 14 讲必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "并查集四层进阶路线", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 316, [
        "**第 1 层 · 普通并查集（本讲）**：路径压缩 + 按大小合并，动态连通块 / 判环。",
        "**第 2 层 · 扩展域 / 种类并查集**：处理“敌人的敌人是朋友”（团伙、食物链）。",
        "**第 3 层 · 带权并查集**：维护到根的距离或相对差值（银河英雄传说）。",
        "**第 4 层 · 图论引擎**：Kruskal 最小生成树、离线逆序加边删点（星球大战）。",
    ], size=16.2, space_after=16)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 14 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3367", "【模板】并查集", "路径压缩 + 按大小合并"],
            ["P1111", "修复公路", "排序 + `cnt` 判定连通"],
            ["P1551", "亲戚", "最纯粹的连通性入门"],
            ["P1536", "村村通", "最少加边数 = `cnt - 1`"],
            ["P1892", "团伙", "扩展域并查集入门"],
        ],
        col_widths=[96, 188, 220],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 15 讲）：**堆与优先队列**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "背下 12 行并查集模板，你就拥有了把动态连通性问题打到毫秒级的超级武器！", tone="mint", size=17)
    add_footer(s, 18, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_problem_intuition,
        slide_04_forest_representation,
        slide_05_naive_problem,
        slide_06_path_compression,
        slide_07_union_by_size,
        slide_08_complexity,
        slide_09_p3367_intro,
        slide_10_p3367_trace,
        slide_11_p3367_code,
        slide_12_cycle_detection,
        slide_13_components_count,
        slide_14_p1111_intro,
        slide_15_p1111_trace,
        slide_16_p1111_code,
        slide_17_pitfalls,
        slide_18_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
