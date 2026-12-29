"""生成第 14 讲 PPTX：并查集（CinnamoFan 天空浅蓝白主题，41 页课堂投影大字版）."""

import math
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

TOTAL = 41
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 14 讲"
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
    "        else if (Find(x) == Find(y))",
    "            cout << \"Y\\n\";",
    "        else",
    "            cout << \"N\\n\";",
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
    "bool Merge(int x, int y)",
    "{",
    "    int fx = Find(x), fy = Find(y);",
    "    if (fx == fy)",
    "        return false;",
    "    if (sz[fx] < sz[fy])",
    "        swap(fx, fy);",
    "    fa[fy] = fx;",
    "    sz[fx] += sz[fy];",
    "    return true;",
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
    "        if (!Merge(e[i].u, e[i].v))",
    "            continue;",
    "        cnt--;",
    "        if (cnt == 1)",
    "        {",
    "            cout << e[i].t << '\\n';",
    "            return 0;",
    "        }",
    "    }",
    "    cout << -1 << '\\n';",
    "    return 0;",
    "}",
]

P1892_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "using namespace std;",
    "int fa[2 * Maxn + 5], n, m;",
    "int Find(int x)",
    "{",
    "    if (fa[x] == x)",
    "        return x;",
    "    return fa[x] = Find(fa[x]);",
    "}",
    "void Merge(int x, int y)",
    "{",
    "    int fx = Find(x), fy = Find(y);",
    "    if (fx != fy)",
    "        fa[fy] = fx;",
    "}",
    "void readOps()",
    "{",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        char opt;",
    "        int p, q;",
    "        cin >> opt >> p >> q;",
    "        if (opt == 'F')",
    "            Merge(p, q);",
    "        else",
    "        {",
    "            Merge(p, q + n);",
    "            Merge(q, p + n);",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= 2 * n; i++)",
    "        fa[i] = i;",
    "    readOps();",
    "    int ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        if (fa[i] == i)",
    "            ans++;",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _arrow_between(slide, cx1, cy1, r1, cx2, cy2, r2, pad=3.0, color=T.PRIMARY, width_px=2.4):
    """Draw a straight arrow clipped cleanly outside both circle rims."""
    dx = cx2 - cx1
    dy = cy2 - cy1
    dist = math.hypot(dx, dy)
    if dist <= r1 + r2 + 2 * pad:
        return None
    ux, uy = dx / dist, dy / dist
    return add_arrow(
        slide,
        cx1 + ux * (r1 + pad),
        cy1 + uy * (r1 + pad),
        cx2 - ux * (r2 + pad),
        cy2 - uy * (r2 + pad),
        color=color,
        width_px=width_px,
    )


def _line_between(slide, cx1, cy1, r1, cx2, cy2, r2, pad=1.0, color=T.PRIMARY, width_px=2.4, dash=False):
    """Draw a straight line segment clipped outside both circle rims."""
    dx = cx2 - cx1
    dy = cy2 - cy1
    dist = math.hypot(dx, dy)
    if dist <= r1 + r2 + 2 * pad:
        return None
    ux, uy = dx / dist, dy / dist
    return add_line(
        slide,
        cx1 + ux * (r1 + pad),
        cy1 + uy * (r1 + pad),
        cx2 - ux * (r2 + pad),
        cy2 - uy * (r2 + pad),
        color=color,
        width_px=width_px,
        dash=dash,
    )


def _draw_pill_label(slide, cx, cy, w, h, text, tone="white", size=16, bold=True):
    """Draw a crisp white/tinted pill badge centered at (cx, cy) so text never touches lines."""
    tn = T.TONES[tone]
    add_rect(slide, cx - w / 2, cy - h / 2, w, h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=h / 2)
    add_text(
        slide, cx - w / 2 + 4, cy - h / 2, w - 8, h, text,
        size=size, color=tn["text"], bold=bold,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )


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


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec):
    """代码页右侧上下堆叠双卡片：消除右侧空白，每卡 23-24 px 标题 + 20 px 要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(
            slide, x + 24, cy + 66, w - 44, h1 - 78, items,
            size=19.5, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 14 讲", tone="sky", size=17)

    add_text(s, 72, 222, 620, 108, "并查集", size=62, color=T.TEXT, bold=True, line_spacing=1.1)
    add_text(s, 72, 342, 620, 36, "Disjoint Set Union (DSU) / Union-Find", size=22, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 398, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 424, 620, 82,
        "只用 `fa[]` 和 `sz[]` 两个数组，就能把动态合并与\n连通性查询压到惊人的近似 **`O(1)`**！",
        size=21, color=T.TEXT_SUB, line_spacing=1.45,
    )

    add_chip(s, 72, 536, 152, 42, "路径压缩", tone="sky", size=17)
    add_chip(s, 238, 536, 164, 42, "按大小合并", tone="mint", size=17)
    add_chip(s, 416, 536, 176, 42, "判环与连通块", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：压缩后的星形树（先画箭头再画圆）
    add_card(s, 738, 134, 478, 462, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 162, 422, 32, "本讲核心结构预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 766, 204, 422, 28, "路径压缩后：全员直指根老大 `1`", size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_arrow(s, 860, 342, 954, 278, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 977, 336, 977, 288, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 1094, 342, 1000, 278, color=T.PRIMARY, width_px=2.6)
    _draw_node(s, 977, 264, 26, "1", tone="amber", size=20)
    _draw_node(s, 848, 358, 24, "2", tone="sky", size=18)
    _draw_node(s, 977, 358, 24, "3", tone="sky", size=18)
    _draw_node(s, 1106, 358, 24, "4", tone="sky", size=18)

    add_rect(s, 774, 412, 406, 94, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=14)
    add_text(
        s, 788, 422, 378, 74,
        "`return fa[x] = Find(fa[x]);`\n双优化摊还 **`O(α(n))` ≈ `O(1)`**",
        size=18, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_chip(s, 774, 526, 406, 44, "洛谷 P3367 模板 & P1111 修复公路", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？", kicker_size=18, title_size=38)

    cards = [
        ("01", "动态连通块与森林", "用 `fa[x]` 数组维护一棵棵帮派树，\n以根结点 `fa[x] == x` 作唯一代表。", "sky", 64, 156),
        ("02", "路径压缩与按大小合并", "彻底看懂两项优化如何把 `O(n)` 长链\n压扁成近似常数 **`O(α(n))`**！", "violet", 656, 156),
        ("03", "连通分量与无向图判环", "实时维护 `cnt` 和 `sz[]` 统计块信息，\n连边前用 `Find(u) == Find(v)` 判环。", "mint", 64, 348),
        ("04", "三大例题 + 进阶预告", "手推 AC 洛谷 P3367、P1111 与扩展域\nP1892，并预告带权并查集向量累加。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 166, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 22, 508, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 76, 454, 72, desc, size=20, color=T.TEXT_SUB, line_spacing=1.38)

    add_callout(
        s, 64, 548, 1152, 86,
        "课程定位：并查集是竞赛里**代码最短、性价比最高**的数据结构之一，也是最小生成树 Kruskal 的核心引擎！",
        tone="sky", size=21,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


def slide_03_problem_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 动态连通块直觉", "不断交朋友，怎么快速判同组？", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 180, 504, 34, "朴素染色法：数组 `col[i]` 存组号", size=23.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 232, 504, 198, [
        "查同组：比较 `col[x] == col[y]`，**`O(1)`**。",
        "合并两组：扫全数组改所有 `col[i]`，**`O(n)`**。",
        "遇到 `m = 10^{6}` 次合并直接超时 TLE！",
    ], size=20.5, bullet_color=T.TONES["pink"]["strong"], space_after=16, line_spacing=1.34)

    add_card(s, 656, 156, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 34, "并查集绝招：只让老大认老大！", size=23.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 198, [
        "每组选一个**根老大**，其余人只存上级 `fa[x]`。",
        "**合并**：只改**一个指针** `fa[fy] = fx`！",
        "**查询**：顺着 `fa[]` 找根，比两人老大是否相同。",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=16, line_spacing=1.34)

    add_callout(
        s, 64, 480, 1152, 152,
        "名字由来：**并（Union）**合并两个集合 · **查（Find）**查询所属代表元 · **集（Set）**互不相交的集合。\n核心权衡：把合并从修改一整群人变成**修改一个根指向**，加优化后并和查几乎都是 **`O(1)`**！",
        tone="sky", size=20.5,
    )
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_forest_representation(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 森林表示法", "用 `fa[]` 表示森林，根满足 `fa[x] == x`", kicker_size=18, title_size=38)

    # 左：两棵树的森林示意图（先画箭头再画圆）
    add_card(s, 64, 152, 560, 310, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 168, 512, 30, "两个连通块：`{1, 2, 3, 4}` 与 `{5, 6}`", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_arrow(s, 174, 326, 226, 280, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 310, 326, 258, 280, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 160, 404, 160, 362, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 496, 330, 496, 288, color=T.TONES["mint"]["strong"], width_px=2.6)

    add_text(s, 172, 206, 140, 26, "根 `fa[1]=1`", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 426, 206, 140, 26, "根 `fa[5]=5`", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    _draw_node(s, 242, 262, 24, "1", tone="amber", size=19)
    _draw_node(s, 160, 338, 22, "2", tone="sky", size=18)
    _draw_node(s, 324, 338, 22, "3", tone="sky", size=18)
    _draw_node(s, 160, 424, 22, "4", tone="sky", size=18)
    _draw_node(s, 496, 262, 24, "5", tone="mint", size=19)
    _draw_node(s, 496, 352, 22, "6", tone="mint", size=18)

    # 右：初始化代码（大字 >= 18.0）
    add_code_box(
        s, 650, 152, 566,
        [
            "int fa[Maxn + 5], sz[Maxn + 5];",
            "// 初始每人独立成集合",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    fa[i] = i;",
            "    sz[i] = 1;",
            "}",
        ],
        title="dsu_init.cpp", hl_lines=[5, 6],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=12, title_size=16, h=310,
    )

    add_card(s, 64, 486, 1152, 162, tone="sky", radius=16)
    add_text(s, 92, 502, 1096, 28, "对应的 `fa[]` 数组（下标 `x` 存储直接上级编号）：", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 568, ["1", "1", "1", "2", "5", "5"],
        cell_w=108, cell_h=52, gap=22,
        indices=["x=1(根)", "x=2", "x=3", "x=4", "x=5(根)", "x=6"],
        tones=["amber", "sky", "sky", "sky", "mint", "mint"],
        size=22, index_size=16.5, center_in=(64, 1152),
    )
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_naive_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 朴素版实现", "先写出最简朴素版，看看哪里会炸", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 668,
        [
            "// 朴素 Find：沿上级一步步爬到根",
            "int Find(int x)",
            "{",
            "    while (fa[x] != x)",
            "        x = fa[x];",
            "    return x;",
            "}",
            "// 朴素 Merge：随便挂在另一边下面",
            "void Merge(int x, int y)",
            "{",
            "    int fx = Find(x), fy = Find(y);",
            "    if (fx != fy)",
            "        fa[fy] = fx;",
            "}",
        ],
        title="dsu_naive.cpp", hl_lines=[4, 5, 13],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, title_size=16, h=490,
    )

    _add_dual_cards(
        s, 758, 152, 458, 490, 20,
        ("1", "能跑通的核心逻辑", [
            "`Find` 只要 `fa[x] != x` 就一直往上跳。",
            "`Merge` 先找两边根 `fx, fy`，再连起来。",
            "正确性没问题：同组两点的根必相同。",
        ], "sky"),
        ("2", "潜伏的性能炸弹", [
            "查询完没有记住根，下次还得从头爬。",
            "合并没看树高，容易把高树挂到矮树下。",
            "树高失控就会从 `O(1)` 跌回 **`O(n)`**！",
        ], "pink"),
    )
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_chain_counterexample(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 长链退化反例", "连续合并造出长链，朴素版退化成 `O(n)`！", kicker_size=18, title_size=38)

    # 上方：5 点长链图
    add_card(s, 64, 152, 1152, 186, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 168, 1088, 30, "反例构造（配合第 5 页 `fa[fy] = fx`）：倒序调用 `Merge(4, 5)` · `Merge(3, 4)` · `Merge(2, 3)` · `Merge(1, 2)`", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    xs = [240, 440, 640, 840, 1040]
    for i in range(4):
        add_arrow(s, xs[i + 1] - 30, 260, xs[i] + 30, 260, color=T.TONES["pink"]["strong"], width_px=3.0)
    for idx, x in enumerate(xs):
        _draw_node(s, x, 260, 26, str(idx + 1), tone="amber" if idx == 0 else "pink", size=20)
    add_text(s, 170, 294, 140, 26, "根 `1`", size=17, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 860, 294, 290, 26, "`Find(5)` 必走 4 步!", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 中间：对比表（3 行数据）
    add_table(
        s, 64, 360, 1152, 174,
        headers=["操作顺序", "每次合并后的 `fa[1..5]`", "此时树高", "`Find(5)` 跳转路径"],
        rows=[
            ["`Merge(4, 5)` 后", "`[1, 2, 3, 4, 4]`", "`2`", "`5 → 4`"],
            ["`Merge(3, 4)` 后", "`[1, 2, 3, 3, 4]`（挂到 `3` 下）", "`3`", "`5 → 4 → 3`"],
            ["再并 `2-3, 1-2`", "**`[1, 1, 2, 3, 4]`（彻底成链）**", "**`5`**", "`5 → 4 → 3 → 2 → 1`"],
        ],
        col_widths=[220, 412, 130, 390],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "amber", "pink"],
    )

    add_callout(
        s, 64, 558, 1152, 92,
        "灾难后果：`n = 2 × 10^{5}` 成链后做 `m = 10^{6}` 次 `Find(n)`，总步数 ≈ **`2 × 10^{11}`** 必超时！\n拯救只需要两招：**① 路径压缩（查时拍扁）  +  ② 按大小合并（合时小挂大）**！",
        tone="mint", size=20.5,
    )
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_path_compression_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 优化一：路径压缩", "顺手牵羊：`Find(5)` 把沿途全连到根 `1`", kicker_size=18, title_size=38)

    # 左：压缩前
    add_card(s, 64, 160, 520, 344, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 184, 472, 32, "压缩前：链长 `4`（每次重爬）", size=21.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    xs = [128, 224, 320, 416, 512]
    for i in range(4):
        add_arrow(s, xs[i + 1] - 26, 326, xs[i] + 26, 326, color=T.TONES["pink"]["strong"], width_px=2.6)
    for idx, x in enumerate(xs):
        _draw_node(s, x, 326, 24, str(idx + 1), tone="amber" if idx == 0 else "pink", size=19)
    add_text(s, 88, 404, 472, 68, "调用 `Find(5)` 经过 `5 → 4 → 3 → 2 → 1`\n若不改 `fa[]`，下次查 `5` 仍跳 **4 步**！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    # 中间大箭头
    add_arrow(s, 598, 332, 682, 332, color=T.PRIMARY, width_px=4.2)

    # 右：压缩后
    add_card(s, 696, 160, 520, 344, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 720, 184, 472, 32, "压缩后：全员直指根老大 `1`！", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_arrow(s, 796, 356, 938, 286, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 902, 356, 945, 294, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 1008, 356, 967, 294, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 1114, 356, 974, 286, color=T.TONES["mint"]["strong"], width_px=2.6)
    _draw_node(s, 956, 272, 25, "1", tone="amber", size=20)
    for idx, bx in enumerate([796, 902, 1008, 1114], start=2):
        _draw_node(s, bx, 376, 23, str(idx), tone="mint", size=19)
    add_text(s, 720, 422, 472, 54, "`fa[2]=fa[3]=fa[4]=fa[5]=1`\n以后查这 4 个点全部只要 **1 步**！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(
        s, 64, 536, 1152, 104,
        "核心洞察：反正都已经顺着路径走过一遍、找到了真根老大 `1`，**顺手把沿途每个人的 `fa[]` 全改成 `1`**，\n几乎不增加任何额外时间，却彻底消灭了未来所有重复跳跃！",
        tone="sky", size=20.5,
    )
    add_footer(s, 7, TOTAL, LABEL, size=15)


def slide_08_find_recursive_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 优化一：递归代码", "逐行追踪 `Find(x)` 递归回溯与写回过程", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 156, 560,
        [
            "int Find(int x)",
            "{",
            "    if (fa[x] == x)",
            "        return x;",
            "    return fa[x] = Find(fa[x]);",
            "}",
        ],
        title="find_compress.cpp", hl_lines=[5],
        size_px=19.0, line_h_px=31.0, head_h=38, pad_y=14, title_size=16, h=256,
    )

    add_card(s, 64, 434, 560, 206, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 90, 456, 508, 32, "读懂神奇第 5 行的 3 个动作", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 90, 500, 508, 128, [
        "先递归：调用 `Find(fa[x])` 拿到真根。",
        "再写回：赋给 **`fa[x]`** 完成路径压缩。",
        "后返回：把真根继续交给上一层！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.3)

    add_text(s, 654, 156, 562, 30, "调用 `Find(5)` 时的递归与回溯追踪表", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 654, 198, 562, 338,
        headers=["递归层", "入参 `x`", "触底/返回", "顺手改写 `fa[x]`"],
        rows=[
            ["第 1 层", "`5`", "等 `Find(4)`", "回溯改 `fa[5] = 1`"],
            ["第 2 层", "`4`", "等 `Find(3)`", "回溯改 `fa[4] = 1`"],
            ["第 3 层", "`3`", "等 `Find(2)`", "回溯改 `fa[3] = 1`"],
            ["第 4 层", "`2`", "等 `Find(1)`", "回溯改 `fa[2] = 1`"],
            ["触底层", "`1`", "**直接返 `1`**", "根不变 `fa[1] = 1`"],
        ],
        col_widths=[108, 96, 154, 204],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, "sky", "mint"],
    )

    add_callout(
        s, 654, 558, 562, 82,
        "写回发生在**递归回溯阶段**：\n从最顶的 `fa[2]` 一路改到 `fa[5]`！",
        tone="mint", size=19,
    )
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_union_by_size_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 优化二：按大小合并", "为什么必须“小树挂大树”？图示一目了然", kicker_size=18, title_size=38)

    # 左：错误合并（大挂小，树高 +1）
    add_card(s, 64, 156, 560, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 178, 512, 30, "糟糕：大树(`sz=4`) 挂到小树(`sz=2`) 下", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    _arrow_between(s, 222, 312, 22, 338, 244, 22, pad=3.0, color=T.TONES["pink"]["strong"], width_px=2.8)
    _arrow_between(s, 338, 326, 20, 338, 244, 22, pad=3.0, color=T.PRIMARY, width_px=2.4)
    _arrow_between(s, 168, 384, 20, 222, 312, 22, pad=3.0, color=T.PRIMARY, width_px=2.4)
    _arrow_between(s, 276, 384, 20, 222, 312, 22, pad=3.0, color=T.PRIMARY, width_px=2.4)
    _arrow_between(s, 168, 464, 20, 168, 384, 20, pad=3.0, color=T.PRIMARY, width_px=2.4)

    _draw_node(s, 338, 244, 22, "5", tone="amber", size=18)
    _draw_node(s, 338, 326, 20, "6", tone="pink", size=17)
    _draw_node(s, 222, 312, 22, "1", tone="sky", size=18)
    _draw_node(s, 168, 384, 20, "2", tone="sky", size=17)
    _draw_node(s, 276, 384, 20, "3", tone="sky", size=17)
    _draw_node(s, 168, 464, 20, "4", tone="sky", size=17)

    add_text(s, 310, 392, 286, 86, "树高从 `3` 暴涨到 **`4`**！\n每这样挂一次，\n整棵大树集体变深 **1 层**！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    # 右：正确合并（小挂大，树高不变）
    add_card(s, 656, 156, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 680, 178, 512, 30, "正确：小树(`sz=2`) 挂到大树(`sz=4`) 下", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    _arrow_between(s, 766, 318, 21, 832, 244, 23, pad=3.0, color=T.PRIMARY, width_px=2.4)
    _arrow_between(s, 898, 318, 21, 832, 244, 23, pad=3.0, color=T.PRIMARY, width_px=2.4)
    _arrow_between(s, 766, 396, 21, 766, 318, 21, pad=3.0, color=T.PRIMARY, width_px=2.4)
    _arrow_between(s, 1060, 396, 21, 1060, 318, 21, pad=3.0, color=T.TONES["mint"]["strong"], width_px=2.4)
    _arrow_between(s, 1060, 318, 21, 832, 244, 23, pad=3.0, color=T.TONES["amber"]["strong"], width_px=3.0)

    _draw_node(s, 832, 244, 23, "1", tone="amber", size=18)
    _draw_node(s, 766, 318, 21, "2", tone="sky", size=17)
    _draw_node(s, 898, 318, 21, "3", tone="sky", size=17)
    _draw_node(s, 766, 396, 21, "4", tone="sky", size=17)
    _draw_node(s, 1060, 318, 21, "5", tone="mint", size=17)
    _draw_node(s, 1060, 396, 21, "6", tone="mint", size=17)

    add_text(s, 680, 428, 512, 68, "树高依然稳稳是 **`3`**！\n更新大根大小 **`sz[1] = 4 + 2 = 6`**！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(
        s, 64, 540, 1152, 98,
        "直觉记忆：小公司并入大公司，员工改名人数最少！\n合并前先比 **`sz[fx] < sz[fy]`**，不够大就 **`swap(fx, fy)`**，确保 `fx` 永远是大树根！",
        tone="amber", size=20.5,
    )
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_union_by_size_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 优化二：代码与证明", "按大小合并代码与 `log_{2} n` 树高证明", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 650,
        [
            "void Merge(int x, int y)",
            "{",
            "    int fx = Find(x), fy = Find(y);",
            "    if (fx == fy)",
            "        return;",
            "    if (sz[fx] < sz[fy])",
            "        swap(fx, fy);",
            "    fa[fy] = fx; // 小根挂到大根下",
            "    sz[fx] += sz[fy];",
            "}",
        ],
        title="merge_by_size.cpp", hl_lines=[6, 7, 8, 9],
        size_px=18.5, line_h_px=30.5, head_h=36, pad_y=12, title_size=16, h=365,
    )

    add_callout(
        s, 64, 540, 650, 96,
        "顺带福利：查点 `x` 所在连通块有多少人？\n直接读 **`sz[Find(x)]`**，复杂度 **`O(1)`**！",
        tone="mint", size=20,
    )

    _add_dual_cards(
        s, 740, 152, 476, 484, 20,
        ("1", "为何树高 ≤ `log_{2} n`？", [
            "节点所在树高每增加 **`1`**，说明被挂进了**不小于自己**的树。",
            "所属集合大小**至少翻倍（`× 2`）**！",
            "`n` 个点最多翻倍 **`log_{2} n`** 次。",
        ], "violet"),
        ("2", "维护 `sz[]` 的两条铁律", [
            "初始化每个点必须设 **`sz[i] = 1`**。",
            "只有 **`fx != fy`** 才累加 `sz[fx]`，\n否则大小会虚胖翻倍！",
            "只有根结点的 `sz[root]` 是准确的。",
        ], "sky"),
    )
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_complexity(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 复杂度分析", "四种写法横向对比与 `O(α(n))` 的威力", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 336,
        headers=["并查集版本", "单次最坏/摊还", "`n = 2×10^{5}, m = 10^{6}`", "代码增量"],
        rows=[
            ["朴素版（无优化）", "最坏 **`O(n)`**", "可能退化成链，**超时 TLE**", "基础写法"],
            ["仅按大小合并", "最坏 **`O(log n)`**", "约 `1.8 × 10^{7}` 次，稳过", "多 `sz[]` 与 3 行"],
            ["仅路径压缩", "摊还 `O(log n)`", "均摊极快，极少数数据可卡", "只改 1 行递归"],
            ["**路径压缩 + 按大小合并**", "**摊还 `O(α(n))`**", "**≈ `O(1)`，毫秒级 AC！**", "双优化仅 12 行"],
        ],
        col_widths=[320, 240, 362, 230],
        header_size=20, cell_size=19,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", None, "sky", "mint"],
    )

    add_callout(
        s, 64, 522, 1152, 122,
        "什么是反阿克曼函数 **`α(n)`**？（增长慢到离谱，常数级！）\n就算 `n = 10^{80}`（全宇宙原子的总数！），**`α(n) ≤ 4`**；竞赛题里双优化并查集的单次操作放心视为 **`O(1)`**！",
        tone="violet", size=20.5,
    )
    add_footer(s, 11, TOTAL, LABEL, size=15)


def slide_12_components_count(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 经典应用一", "实时统计连通分量计数 `cnt` 与块大小", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 650,
        [
            "int cnt = n; // 初始 n 个独立块",
            "void Merge(int x, int y)",
            "{",
            "    int fx = Find(x), fy = Find(y);",
            "    if (fx == fy)",
            "        return;",
            "    if (sz[fx] < sz[fy])",
            "        swap(fx, fy);",
            "    fa[fy] = fx;",
            "    sz[fx] += sz[fy];",
            "    cnt--; // 真合并成功才减 1",
            "}",
        ],
        title="count_components.cpp", hl_lines=[1, 5, 10, 11],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, title_size=16, h=402,
    )

    add_callout(
        s, 64, 576, 650, 72,
        "不变量：**连通分量数 `cnt` = 当前根老大的个数！**",
        tone="mint", size=20,
    )

    _add_dual_cards(
        s, 740, 152, 476, 496, 20,
        ("1", "何时减 `cnt`？", [
            "初始 `n` 个孤立点，`cnt = n`。",
            "仅 **`fx != fy`** 时两块合为一，执行 **`cnt--`**。",
            "重复合并同块绝不能减 `cnt`！",
        ], "sky"),
        ("2", "随手查询三件套", [
            "全图是否连通？判断 **`cnt == 1`**。",
            "`x` 所在块人数？读 **`sz[Find(x)]`**。",
            "最少再修几条路全连通？答案是 **`cnt - 1`** 条（如 P1536 村村通）。",
        ], "amber"),
    )
    add_footer(s, 12, TOTAL, LABEL, size=15)


def slide_13_cycle_detection(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 经典应用二", "无向图判环原理与模板：`Find(u) == Find(v)`", kicker_size=18, title_size=38)

    # 左：三角形判环图
    add_card(s, 64, 152, 540, 344, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 174, 492, 30, "加入虚线新边 `(2, 3)` 的瞬间：成环！", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 334, 256, 214, 392, color=T.PRIMARY, width_px=3.4)
    add_line(s, 334, 256, 454, 392, color=T.PRIMARY, width_px=3.4)
    add_line(s, 214, 392, 454, 392, color=T.TONES["pink"]["strong"], width_px=3.8, dash=True)
    _draw_node(s, 334, 256, 25, "1", tone="amber", size=20)
    _draw_node(s, 214, 392, 25, "2", tone="sky", size=20)
    _draw_node(s, 454, 392, 25, "3", tone="sky", size=20)
    add_text(s, 88, 434, 492, 44, "已有路径 `2 - 1 - 3`，再连 `(2, 3)` 必成环！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右：判环模板代码
    add_code_box(
        s, 632, 152, 584,
        [
            "bool hasCycle = false;",
            "for (int i = 1; i <= m; i++)",
            "{",
            "    int fx = Find(u[i]), fy = Find(v[i]);",
            "    if (fx == fy)",
            "    {",
            "        hasCycle = true;",
            "        break;",
            "    }",
            "    Merge(fx, fy);",
            "}",
        ],
        title="detect_cycle.cpp", hl_lines=[5, 7],
        size_px=18.0, line_h_px=26.2, head_h=34, pad_y=11, title_size=16, h=344,
    )

    add_callout(
        s, 64, 524, 1152, 116,
        "原理等价：连边前若 **`Find(u) == Find(v)`**，说明原图已经存在一条 `u` 到 `v` 的路径；\n再强行加边 `(u, v)` 必然首尾相接形成环！（提示：仅用于**无向图**，有向图判环需拓扑排序或 DFS 三色法！）",
        tone="sky", size=20.5,
    )
    add_footer(s, 13, TOTAL, LABEL, size=15)


def slide_14_p3367_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 题意", "洛谷 P3367：【模板】并查集", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 620, 310, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 564, 34, "题目要求（`n ≤ 2×10^{5}, m ≤ 10^{6}`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 232, 564, 210, [
        "初始 `n` 个元素 `1..n`，各自独立成一个集合。",
        "共 `m` 次操作，每行三个整数 `z, x, y`：",
        "**`z = 1`**：合并 `x` 和 `y` 所在的集合；",
        "**`z = 2`**：同集合输出 **`Y`**，否则输出 **`N`**。",
    ], size=20.5, space_after=12, line_spacing=1.34)

    add_code_box(
        s, 712, 154, 504,
        [
            "4 7   // n=4, m=7",
            "2 1 2 // -> N",
            "1 1 2 // 并 {1},{2}",
            "2 1 2 // -> Y",
            "1 3 4 // 并 {3},{4}",
            "2 1 4 // -> N",
            "1 2 3 // 并两大组",
            "2 1 4 // -> Y",
        ],
        title="sample_p3367.txt",
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=12, show_ln=False, title_size=16, h=310,
    )

    add_callout(
        s, 64, 496, 1152, 140,
        "快读必背：`m` 最高达到 **`10^{6}`**！\n务必加上 **`ios::sync_with_stdio(false); cin.tie(0);`**，输出换行一律用 **`'\\n'`**，严禁使用 `endl`！",
        tone="amber", size=21,
    )
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_p3367_trace_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 手推（1/2）", "样例追踪：初始状态与第 1~3 步", kicker_size=18, title_size=38)

    add_table(
        s, 64, 166, 1152, 344,
        headers=["步骤", "操作 `(z, x, y)`", "执行逻辑", "`fa[1..4]`", "`sz[1..4]`", "输出"],
        rows=[
            ["初始", "—", "各自为根，大小都是 `1`", "`[1, 2, 3, 4]`", "`[1, 1, 1, 1]`", "—"],
            ["第 1 步", "`2 1 2`", "`Find(1)=1 ≠ Find(2)=2`", "`[1, 2, 3, 4]`", "`[1, 1, 1, 1]`", "**`N`**"],
            ["第 2 步", "`1 1 2`", "大小相等，将 `fa[2] = 1`", "`[1, 1, 3, 4]`", "`[2, 1, 1, 1]`", "—"],
            ["第 3 步", "`2 1 2`", "`Find(1)=1 == Find(2)=1`", "`[1, 1, 3, 4]`", "`[2, 1, 1, 1]`", "**`Y`**"],
        ],
        col_widths=[108, 178, 340, 218, 218, 90],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "pink", "sky", "mint"],
    )

    add_callout(
        s, 64, 540, 1152, 98,
        "观察第 2 步：当 `sz[1] == sz[2]` 时不触发 `swap`，直接执行 `fa[2] = 1` 并把 **`sz[1]` 更新为 `2`**；\n此时虽然 `sz[2]` 仍旧留着 `1`，但后续永远只会查询根 `sz[1]`，所以**无需清零 `sz[2]`**！",
        tone="sky", size=20,
    )
    add_footer(s, 15, TOTAL, LABEL, size=15)


def slide_16_p3367_trace_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 手推（2/2）", "样例追踪：第 4~7 步与路径压缩瞬间", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 336,
        headers=["步骤", "操作 `(z, x, y)`", "执行逻辑", "`fa[1..4]`", "`sz[1..4]`", "输出"],
        rows=[
            ["第 4 步", "`1 3 4`", "大小相等，将 `fa[4] = 3`", "`[1, 1, 3, 3]`", "`[2, 1, 2, 1]`", "—"],
            ["第 5 步", "`2 1 4`", "`Find(1)=1 ≠ Find(4)=3`", "`[1, 1, 3, 3]`", "`[2, 1, 2, 1]`", "**`N`**"],
            ["第 6 步", "`1 2 3`", "找根 `1` 与 `3` → `fa[3]=1`", "`[1, 1, 1, 3]`", "`[4, 1, 2, 1]`", "—"],
            ["第 7 步", "`2 1 4`", "`Find(4)` 压缩 **`fa[4]=1`**", "**`[1, 1, 1, 1]`**", "`[4, 1, 2, 1]`", "**`Y`**"],
        ],
        col_widths=[108, 178, 340, 218, 218, 90],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "pink", "sky", "mint"],
    )

    add_callout(
        s, 64, 524, 1152, 116,
        "高光看**第 7 步**：查询 `Find(4)` 时本来只是想知道 `4` 和 `1` 同不同组，\n路径压缩顺手把 `fa[4]` 从 `3` 改成了 **`1`**！完整输出序列：**`N, Y, N, Y`**！",
        tone="mint", size=20.5,
    )
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_p3367_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码 (1/4)", "P3367 完整代码：全局声明与 `Find(x)`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3367_CODE[0:10],
        title="p3367.cpp (1/4 · 全局与 Find)", hl_lines=[4, 7, 9],
        size_px=19.0, line_h_px=30.0, head_h=36, pad_y=12, start_ln=1, title_size=16, h=360,
    )

    add_callout(
        s, 64, 536, 1152, 102,
        "代码规范：数组多开 **`+ 5`** 防下标越界；函数间不留多余空行；`Find` 递归写回一行搞定路径压缩！",
        tone="sky", size=20.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 360, 18,
        ("1", "为什么开 `Maxn + 5`？", [
            "题目 `n ≤ 2 × 10^{5}`，下标从 `1` 用到 `n`。",
            "多开 5 格杜绝偶发越界。",
        ], "sky"),
        ("2", "递归出口不可少", [
            "只有根满足 **`fa[x] == x`**。",
            "漏写 `if` 必无限递归爆栈！",
        ], "pink"),
    )
    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_p3367_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码 (2/4)", "P3367 完整代码：`Merge(x, y)` 双优化", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3367_CODE[10:20],
        title="p3367.cpp (2/4 · Merge)", hl_lines=[3, 4, 6, 7, 8, 9],
        size_px=19.0, line_h_px=30.0, head_h=36, pad_y=12, start_ln=11, title_size=16, h=360,
    )

    add_callout(
        s, 64, 536, 1152, 102,
        "黄金 10 行模板：以后无论是连通块计数、无向图判环还是 Kruskal，都直接从这 10 行改起！",
        tone="mint", size=20.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 360, 18,
        ("1", "先找根，再判重", [
            "先求 `fx = Find(x), fy = Find(y)`。",
            "`fx == fy` 立刻 **`return`**！",
        ], "amber"),
        ("2", "小树挂到大树下", [
            "`sz[fx] < sz[fy]` 就交换两人。",
            "顺序：**先挂 `fa`，再加 `sz`**。",
        ], "mint"),
    )
    add_footer(s, 18, TOTAL, LABEL, size=15)


def slide_19_p3367_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码 (3/4)", "P3367 完整代码：快读与初始化", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3367_CODE[20:31],
        title="p3367.cpp (3/4 · main 初始化)", hl_lines=[3, 4, 9, 10],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=21, title_size=16, h=379,
    )

    add_callout(
        s, 64, 554, 1152, 86,
        "务必在**任何 `Merge` / `Find` 之前**完成 `1..n` 的初始化，否则所有 `fa[i]` 默认全是 `0`！",
        tone="amber", size=20.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 379, 18,
        ("1", "加速输入输出", [
            "`m ≤ 10^{6}` 数据量巨大。",
            "关闭同步后 `cin/cout` 与 `scanf` 同速！",
        ], "sky"),
        ("2", "初始化双数组", [
            "`fa[i] = i`（自成一根）。",
            "`sz[i] = 1`（每块大小 1）。",
        ], "violet"),
    )
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_p3367_code_4(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码 (4/4)", "P3367 完整代码：处理 `m` 次操作", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3367_CODE[31:44],
        title="p3367.cpp (4/4 · 查询循环)", hl_lines=[5, 6, 7, 8, 10],
        size_px=18.5, line_h_px=28.0, head_h=36, pad_y=12, start_ln=32, title_size=16, h=424,
    )

    add_callout(
        s, 64, 594, 1152, 58,
        "完整 44 行 AC 模板已通过 `g++ -std=c++17 -O2 -Wall -Wextra` 零警告编译及样例测试！",
        tone="mint", size=20,
    )

    _add_dual_cards(
        s, 770, 152, 446, 424, 20,
        ("1", "查询必须调 `Find`", [
            "绝不能写 `fa[x] == fa[y]`！",
            "只有 `Find(x) == Find(y)` 才保证比较的是**真根**。",
        ], "pink"),
        ("2", "换行用 `'\\n'`", [
            "不要用 `endl`，刷新缓冲会慢 **10 倍**。",
            "`\"Y\\n\"` 与 `\"N\\n\"` 简洁又极速！",
        ], "mint"),
    )
    add_footer(s, 20, TOTAL, LABEL, size=15)


def slide_21_p1111_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 转化", "洛谷 P1111：修复公路（排序 + 并查集）", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 576, 306, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 92, 178, 520, 34, "题目描述（`n ≤ 1000, m ≤ 10^{5}`）", size=22.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 520, 210, [
        "`n` 个村庄互不连通，有 `m` 条路待修。",
        "第 `i` 条路连接 `(u, v)`，**同时开工**并在 `t` 时刻修好。",
        "问最早何时全图连通？始终不连通输出 **`-1`**。",
    ], size=20.5, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.34)

    add_card(s, 668, 154, 548, 306, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 696, 178, 492, 34, "解题思路：按时间 `t` 升序快进", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 696, 228, 492, 210, [
        "1. 将 `m` 条公路按 `t` **从小到大排序**。",
        "2. 依次模拟修好：调用 `Merge(u, v)`。",
        "3. 首次 **`cnt == 1`** 时那条路的 `t` 即答案！",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_callout(
        s, 64, 492, 1152, 146,
        "隐藏彩蛋：按边权升序扫边 + 并查集判连通，这就是大名鼎鼎的 **Kruskal 最小生成树算法** 的核心骨架！\n易漏边界：如果 **`n == 1`**，原本就连通，最早时刻是 **`0`**（不能进循环后误输出 `-1`）！",
        tone="violet", size=20.5,
    )
    add_footer(s, 21, TOTAL, LABEL, size=15)


def slide_22_p1111_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 手推", "样例：`n = 4, m = 4`，按时间排序逐步修路", kicker_size=18, title_size=38)

    add_table(
        s, 64, 156, 706, 336,
        headers=["顺序", "公路 `(u, v, t)`", "合并?", "合并后集合", "`cnt`"],
        rows=[
            ["初始", "—", "—", "`{1}{2}{3}{4}`", "`4`"],
            ["第 1 条", "`(4, 2, t=3)`", "合并", "`{1}{2,4}{3}`", "`3`"],
            ["第 2 条", "`(1, 3, t=4)`", "合并", "`{1,3}{2,4}`", "`2`"],
            ["第 3 条", "`(1, 4, t=5)`", "合并", "**`{1,2,3,4}`**", "**`1`**"],
            ["第 4 条", "`(1, 2, t=6)`", "跳过", "已输出 **`5`**", "—"],
        ],
        col_widths=[98, 174, 94, 240, 100],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "sky", "mint", "slate"],
    )

    # 右侧：最终连通生成树图
    add_card(s, 794, 156, 422, 336, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 814, 176, 382, 30, "`t = 5`：刚好连成一棵树！", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 902, 272, 902, 412, color=T.PRIMARY, width_px=3.2)
    add_line(s, 902, 272, 1104, 412, color=T.TONES["mint"]["strong"], width_px=3.8)
    add_line(s, 1104, 272, 1104, 412, color=T.PRIMARY, width_px=3.2)
    add_line(s, 902, 272, 1104, 272, color=T.TEXT_MUTED, width_px=2.0, dash=True)

    _draw_node(s, 902, 272, 24, "1", tone="amber", size=19)
    _draw_node(s, 1104, 272, 24, "2", tone="sky", size=19)
    _draw_node(s, 902, 412, 24, "3", tone="sky", size=19)
    _draw_node(s, 1104, 412, 24, "4", tone="sky", size=19)

    add_text(s, 944, 232, 118, 28, "t=6 不用", size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 830, 328, 56, 26, "t=4", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 1122, 328, 56, 26, "t=3", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 954, 376, 90, 26, "t=5!", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 524, 1152, 116,
        "时间复杂度：排序 **`O(m log m)`** + 并查集 **`O(m · α(n))`**，轻松通过 `m = 10^{5}`！\n若扫完全部 `m` 条边后仍有 `cnt > 1`，说明全图永远不连通，最后输出 **`-1`**！",
        tone="mint", size=20.5,
    )
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_p1111_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (1/5)", "P1111 完整代码：`Edge` 结构体与 `cmp`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 680, P1111_CODE[0:14],
        title="p1111.cpp (1/5 · 结构与排序)", hl_lines=[7, 11, 13],
        size_px=18.0, line_h_px=27.0, head_h=34, pad_y=11, start_ln=1, title_size=16, h=438,
    )

    add_callout(
        s, 64, 600, 1152, 58,
        "按修复时间 **`a.t < b.t`** 升序排序，`const Edge &` 传引用零拷贝更快！",
        tone="sky", size=19.5,
    )

    _add_dual_cards(
        s, 770, 148, 446, 438, 20,
        ("1", "为什么分开定义上限？", [
            "村庄数 `n ≤ 1000` (`Maxn`)。",
            "公路数 `m ≤ 10^{5}` (`Maxm`)。",
            "混用会开小 `e[]` 直接 RE！",
        ], "amber"),
        ("2", "结构体打包三元组", [
            "`u, v, t` 绑在一起排序。",
            "`sort` 时三条信息始终同步移动，绝不乱序。",
        ], "sky"),
    )
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_p1111_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (2/5)", "P1111 完整代码：`Find` 与 `bool Merge`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 680, P1111_CODE[14:31],
        title="p1111.cpp (2/5 · Find 与 Merge)", hl_lines=[5, 11, 16],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, start_ln=15, title_size=16,
    )

    _add_dual_cards(
        s, 770, 146, 446, 504.5, 22,
        ("1", "返回值升级为 `bool`", [
            "原本就在同一块 → 返回 **`false`**。",
            "真正把两块合并 → 返回 **`true`**。",
            "返回值可直接决定是否 **`cnt--`**！",
        ], "mint"),
        ("2", "完全复用双优化模板", [
            "`Find` 路径压缩一字不改。",
            "`Merge` 按大小合并只改了返回类型。",
            "养成把“数据操作”和“业务逻辑”分离的好习惯。",
        ], "violet"),
    )
    add_footer(s, 24, TOTAL, LABEL, size=15)


def slide_25_p1111_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (3/5)", "P1111 完整代码：快读与读入 `m` 条边", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 680, P1111_CODE[31:39],
        title="p1111.cpp (3/5 · 读入数据)", hl_lines=[3, 4, 8],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=32, title_size=16, h=308,
    )

    add_callout(
        s, 64, 496, 1152, 134,
        "细节点：读入公路时使用 **`1..m`** 下标，所以后面的排序范围必须严格写成 **`sort(e + 1, e + m + 1, cmp);`**！\n（左闭右开 `[1, m + 1)`，错写成 `e + m` 会漏掉最后一条公路！）",
        tone="amber", size=20.5,
    )

    _add_dual_cards(
        s, 770, 154, 446, 308, 18,
        ("1", "为什么 1-indexed？", [
            "村庄编号本身是 `1..n`。",
            "边数组统一用 `1..m` 更不容易混下标。",
        ], "sky"),
        ("2", "读入防超时", [
            "`m = 10^{5}` 有 `3 × 10^{5}` 个整数。",
            "快读关同步稳妥不丢分。",
        ], "mint"),
    )
    add_footer(s, 25, TOTAL, LABEL, size=15)


def slide_26_p1111_code_4(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (4/5)", "P1111 完整代码：`n == 1` 特判与初始化", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1111_CODE[39:50],
        title="p1111.cpp (4/5 · 特判与初始化)", hl_lines=[1, 3, 6, 9, 10],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=40, title_size=16, h=379,
    )

    add_callout(
        s, 64, 554, 1152, 86,
        "思考：`m = 0` 且 `n = 1` 时，若漏写第 40 行特判，循环 0 次直接输出 **`-1`** 就丢掉边界分了！",
        tone="pink", size=20.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 379, 18,
        ("1", "`n == 1` 边界特判", [
            "只有 1 个村庄无需修路。",
            "直接输出 **`0`** 并 `return 0;`。",
        ], "pink"),
        ("2", "排序与并查集就绪", [
            "`sort` 按时间升序排好 `e[1..m]`。",
            "`fa[i] = i; sz[i] = 1;` 初始化完毕。",
        ], "sky"),
    )
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_p1111_code_5(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (5/5)", "P1111 完整代码：按时间合并与无解输出", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 680, P1111_CODE[50:65],
        title="p1111.cpp (5/5 · 核心贪心循环)", hl_lines=[1, 4, 6, 7, 9, 13],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=51, title_size=16,
    )

    _add_dual_cards(
        s, 770, 146, 446, 472.5, 20,
        ("1", "为什么用 `continue`？", [
            "若 `Merge` 返回 `false`，说明两点已连通。",
            "跳过后不减 `cnt`，代码层级更扁平清晰！",
        ], "sky"),
        ("2", "早停 + 无解兜底", [
            "首次 `cnt == 1` 输出 `e[i].t` 并返回。",
            "循环正常走完说明还不连通，输出 **`-1`**。",
        ], "mint"),
    )
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_ext_dsu_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 扩展域并查集 (1/2)", "把每人拆成双域：朋友域 `1..n` 与敌人域 `n+1..2n`", kicker_size=18, title_size=38)

    # 左：双域配对示意图（以 n = 3 为例）
    add_card(s, 64, 152, 572, 342, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 88, 170, 524, 30, "以 `n = 3` 为例：数组开到 **`2n = 6`**", size=21, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 96, 214, 508, 110, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_text(s, 112, 222, 160, 24, "朋友域 `1..n`", size=16.5, color=T.TONES["sky"]["text"], bold=True)

    add_rect(s, 96, 356, 508, 110, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=14)
    add_text(s, 112, 434, 190, 24, "敌人域 `n+1..2n`", size=16.5, color=T.TONES["pink"]["text"], bold=True)

    xs = [212, 350, 488]
    for i, nx in enumerate(xs, start=1):
        _line_between(s, nx, 276, 24, nx, 400, 24, pad=2.0, color=T.TEXT_MUTED, width_px=2.0, dash=True)
        _draw_node(s, nx, 276, 24, str(i), tone="sky", size=19)
        _draw_node(s, nx, 400, 24, str(i + 3), tone="pink", size=19)
        _draw_pill_label(s, nx, 340, 86, 26, f"{i}+n", tone="slate", size=16, bold=True)

    # 右：两条核心规则卡
    add_card(s, 660, 152, 556, 342, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 686, 174, 504, "1", "两种关系的对称合并规则", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_rect(s, 686, 232, 504, 102, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 704, 242, 468, 82,
        "**`F x y`（`x` 与 `y` 是朋友）**\n执行 **`Merge(x, y);`**（朋友和朋友同组）",
        size=19, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.35,
    )
    add_rect(s, 686, 352, 504, 114, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 704, 360, 468, 98,
        "**`E x y`（`x` 与 `y` 是敌人）**\n**`Merge(x, y + n);`**（`x` 和 `y` 的敌人同组）\n**`Merge(y, x + n);`**（`y` 和 `x` 的敌人同组）",
        size=18.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.32,
    )

    add_callout(
        s, 64, 522, 1152, 116,
        "为什么普通并查集搞不定“敌人”？因为朋友满足**传递性**，而敌人不满足（`1` 恨 `2`、`2` 恨 `3` 不能合并 `{1,2,3}`）！\n扩展域巧招：每人分一个**“朋友分身 `x`”**与一个**“敌人代表 `x+n`”**，所有信息就能全用等价合并来维护！",
        tone="violet", size=20,
    )
    add_footer(s, 28, TOTAL, LABEL, size=15)


def slide_29_ext_dsu_steps(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 扩展域并查集 (2/2)", "图解 `E 1 2` 与 `E 2 3`：敌人的敌人自动成朋友！", kicker_size=18, title_size=38)

    card_specs = [
        (64, "步骤 1：`E 1 2`", "连 `(1, 5)` 与 `(2, 4)`", "pink"),
        (460, "步骤 2：`E 2 3`", "再连 `(2, 6)` 与 `(3, 5)`", "amber"),
        (856, "结果：`1` 与 `3` 同块！", "经桥接点 `5 (2+n)` 相连", "mint"),
    ]
    for cx, title, sub, tone in card_specs:
        add_card(s, cx, 152, 360, 354, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, cx + 16, 166, 328, 28, title, size=20.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, cx + 16, 196, 328, 22, sub, size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 两个步骤之间的大箭头
    add_arrow(s, 430, 329, 454, 329, color=T.PRIMARY, width_px=3.2)
    add_arrow(s, 826, 329, 850, 329, color=T.PRIMARY, width_px=3.2)

    def _draw_2domain_frame(cx, edges, node_tones):
        # 底层域背景条（先画背景框再写外置标签，确保文字不被矩形裁切）
        add_rect(s, cx + 22, 248, 316, 70, fill="#F3F8FF", border="#D6E6F8", border_w=1.1, radius=12)
        add_rect(s, cx + 22, 368, 316, 90, fill="#FFF6FA", border="#F5D0E0", border_w=1.1, radius=12)
        add_text(s, cx + 26, 221, 120, 24, "朋友域", size=16, color=T.TEXT_MUTED, bold=True, valign=MSO_ANCHOR.BOTTOM, line_spacing=1.0)
        add_text(s, cx + 26, 341, 120, 24, "敌人域", size=16, color=T.TEXT_MUTED, bold=True, valign=MSO_ANCHOR.BOTTOM, line_spacing=1.0)
        pos = {
            1: (cx + 76, 283), 2: (cx + 180, 283), 3: (cx + 284, 283),
            4: (cx + 76, 402), 5: (cx + 180, 402), 6: (cx + 284, 402),
        }
        # 先画连线（Z 序：边在节点底层）
        for u, v, col, wpx, dash in edges:
            x1, y1 = pos[u]
            x2, y2 = pos[v]
            _line_between(s, x1, y1, 20, x2, y2, 20, pad=1.0, color=col, width_px=wpx, dash=dash)
        # 再画圆节点
        for nid, (nx, ny) in pos.items():
            _draw_node(s, nx, ny, 20, str(nid), tone=node_tones.get(nid, "slate"), size=18)
        # 敌人域下标标签
        for nid, lbl in [(4, "1+n"), (5, "2+n"), (6, "3+n")]:
            nx, ny = pos[nid]
            add_text(s, nx - 32, ny + 25, 64, 20, lbl, size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.0)
        return pos

    # 卡片 1：E 1 2
    _draw_2domain_frame(
        64,
        [
            (1, 5, T.TONES["pink"]["strong"], 3.0, False),
            (2, 4, T.TONES["pink"]["strong"], 3.0, False),
        ],
        {1: "sky", 2: "sky", 3: "slate", 4: "pink", 5: "pink", 6: "slate"},
    )
    add_text(s, 84, 464, 320, 28, "交错连边：`1—5` 与 `2—4`", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 卡片 2：E 2 3
    _draw_2domain_frame(
        460,
        [
            (1, 5, T.TONES["sky"]["strong"], 2.4, False),
            (2, 4, T.TONES["sky"]["strong"], 2.4, False),
            (2, 6, T.TONES["amber"]["strong"], 3.0, False),
            (3, 5, T.TONES["amber"]["strong"], 3.0, False),
        ],
        {1: "sky", 2: "sky", 3: "sky", 4: "pink", 5: "amber", 6: "pink"},
    )
    add_text(s, 480, 464, 320, 28, "注意节点 `5` 同时连了 `1` 和 `3`!", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 卡片 3：结果高亮 1 - 5 - 3
    _draw_2domain_frame(
        856,
        [
            (2, 4, "#CBD5E1", 2.0, True),
            (2, 6, "#CBD5E1", 2.0, True),
            (1, 5, T.TONES["mint"]["strong"], 3.6, False),
            (3, 5, T.TONES["mint"]["strong"], 3.6, False),
        ],
        {1: "mint", 2: "slate", 3: "mint", 4: "slate", 5: "mint", 6: "slate"},
    )
    add_text(s, 876, 464, 320, 28, "两个块：`{1,3,5}` 与 `{2,4,6}`", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 532, 1152, 108,
        "无需任何特殊判断：`1` 与 `3` 各自连上 **`2+n`（节点 `5`）** 后，自动满足 **`Find(1) == Find(3)`**！\n而 `2` 留在另一块 `{2, 4, 6}` 中，与 `{1, 3}` 彻底分离——完美表达了**“敌人的敌人是朋友”**！",
        tone="mint", size=20,
    )
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_p1892_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 题意", "洛谷 P1892：《团伙》（扩展域并查集入门）", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 620, 322, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 178, 564, 34, "题目要求（`n ≤ 1000, m ≤ 5000`）", size=23, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 564, 232, [
        "`n` 个人，给出 `m` 条关系，分为朋友 **`F`** 和敌人 **`E`**。",
        "规则 1：**朋友的朋友是朋友**。",
        "规则 2：**敌人的敌人是朋友**。",
        "同一团伙内两两都是朋友，问**最多**有几个团伙？",
    ], size=20, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.32)

    add_code_box(
        s, 712, 154, 504,
        [
            "6        // n = 6 个人",
            "4        // m = 4 条关系",
            "E 1 4    // 1 与 4 是敌人",
            "F 3 5    // 3 与 5 是朋友",
            "F 4 6    // 4 与 6 是朋友",
            "E 1 2    // 1 与 2 是敌人",
            "// 样例输出：3",
        ],
        title="sample_p1892.txt", hl_lines=[7],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=14, show_ln=False, title_size=16, h=322,
    )

    add_callout(
        s, 64, 504, 1152, 134,
        "建模转化：开 `fa[2 * Maxn + 5]`，朋友连 `(p, q)`，敌人对称连 `(p, q+n)` 与 `(q, p+n)`。\n**关键铁律**：答案**只统计朋友域 `1..n` 里的不同根个数**，绝不能把敌人域 `n+1..2n` 算进答案！",
        tone="amber", size=20.5,
    )
    add_footer(s, 30, TOTAL, LABEL, size=15)


def slide_31_p1892_trace_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 手推 (1/2)", "P1892 官方样例逐步追踪（`n = 6, m = 4`）", kicker_size=18, title_size=38)

    add_table(
        s, 64, 156, 1152, 354,
        headers=["步骤", "关系指令", "执行的合并操作", "合并后变化（含敌人域 `7..12`）"],
        rows=[
            ["初始", "—", "`fa[1..12] = 1..12`", "12 个独立单点：`{1}..{6}` 与 `{7}..{12}`"],
            ["第 1 步", "`E 1 4`", "`Merge(1, 10); Merge(4, 7);`", "`{1, 10}` · `{4, 7}`"],
            ["第 2 步", "`F 3 5`", "`Merge(3, 5);`", "`{1, 10}` · `{4, 7}` · `{3, 5}`"],
            ["第 3 步", "`F 4 6`", "`Merge(4, 6);`", "`{1, 10}` · **`{4, 6, 7}`** · `{3, 5}`"],
            ["第 4 步", "`E 1 2`", "`Merge(1, 8); Merge(2, 7);`", "**`{1, 8, 10}`** · **`{2, 4, 6, 7}`** · `{3, 5}`"],
        ],
        col_widths=[108, 148, 360, 536],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=[None, "pink", "sky", "sky", "mint"],
    )

    add_callout(
        s, 64, 536, 1152, 106,
        "高光看**第 4 步**：`2` 和 `4` 都是 `1` 的敌人，分别连到了 **`7`（即 `1 + 6`）**，于是 `{2, 4, 6, 7}` 自动合成一大块！\n注意：节点 **`9, 11, 12`** 从头到尾没人连过，仍旧孤立在敌人域里。",
        tone="sky", size=20,
    )
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_p1892_trace_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 手推 (2/2)", "只统计朋友域 `1..6` 的根 → 答案是 `3` 不是 `6`！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 344, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 168, 1100, 30, "全部 12 个节点最终划分为 **6 个连通块**（圆角底框区分“真实团伙”与“纯敌人孤立点”）", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 块 1：{1, 8, 10}
    add_rect(s, 92, 218, 224, 248, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=14)
    add_chip(s, 112, 232, 184, 30, "团伙 1：{1}", tone="sky", size=16)
    _line_between(s, 204, 308, 22, 152, 404, 22, pad=1.0, color=T.TONES["sky"]["strong"], width_px=2.6)
    _line_between(s, 204, 308, 22, 256, 404, 22, pad=1.0, color=T.TONES["sky"]["strong"], width_px=2.6)
    _draw_node(s, 204, 308, 22, "1", tone="amber", size=19)
    _draw_node(s, 152, 404, 22, "8", tone="pink", size=18)
    _draw_node(s, 256, 404, 22, "10", tone="pink", size=17)
    add_text(s, 108, 434, 192, 22, "朋友域根：1 (√)", size=16, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 块 2：{2, 4, 6, 7}
    add_rect(s, 336, 218, 304, 248, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=14)
    add_chip(s, 378, 232, 220, 30, "团伙 2：{2, 4, 6}", tone="mint", size=16)
    _line_between(s, 404, 308, 22, 444, 404, 22, pad=1.0, color=T.TONES["mint"]["strong"], width_px=2.6)
    _line_between(s, 488, 308, 22, 444, 404, 22, pad=1.0, color=T.TONES["mint"]["strong"], width_px=2.6)
    _line_between(s, 488, 308, 22, 574, 308, 22, pad=1.0, color=T.TONES["mint"]["strong"], width_px=2.6)
    _draw_node(s, 404, 308, 22, "2", tone="amber", size=19)
    _draw_node(s, 488, 308, 22, "4", tone="mint", size=19)
    _draw_node(s, 574, 308, 22, "6", tone="mint", size=19)
    _draw_node(s, 444, 404, 22, "7", tone="pink", size=18)
    add_text(s, 482, 392, 144, 24, "7 = 1+6 桥接", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 356, 434, 264, 22, "朋友域根：2 (√)", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 块 3：{3, 5}
    add_rect(s, 660, 218, 204, 248, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.8, radius=14)
    add_chip(s, 680, 232, 164, 30, "团伙 3：{3, 5}", tone="amber", size=16)
    _line_between(s, 718, 326, 22, 806, 326, 22, pad=1.0, color=T.TONES["amber"]["strong"], width_px=2.6)
    _draw_node(s, 718, 326, 22, "3", tone="amber", size=19)
    _draw_node(s, 806, 326, 22, "5", tone="sky", size=19)
    add_text(s, 676, 434, 172, 22, "朋友域根：3 (√)", size=16, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 块 4-6：纯敌人域孤立点（不计入）
    add_rect(s, 884, 218, 304, 248, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.6, radius=14)
    add_chip(s, 916, 232, 240, 30, "纯敌人域孤立点 ×", tone="pink", size=16)
    for ox, lbl in [(948, "9"), (1036, "11"), (1124, "12")]:
        _draw_node(s, ox, 344, 22, lbl, tone="slate", size=18)
    add_text(s, 900, 394, 272, 54, "不含任何真人 `1..6`\n**绝不能计入团伙数！**", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # 底部正误对照条
    add_callout(
        s, 64, 524, 560, 114,
        "√ 正确：只扫 **`i = 1..n`** (`1..6`)\n数出根 `1, 2, 3` → 答案 **`3`**！",
        tone="mint", size=20,
    )
    add_callout(
        s, 656, 524, 560, 114,
        "× 常见错解：误扫 **`i = 1..2n`** (`1..12`)\n多算了 `{9}, {11}, {12}` → 错输出 **`6`**！",
        tone="pink", size=20,
    )
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_33_p1892_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码 (1/3)", "P1892 完整代码：双倍数组、`Find` 与 `Merge`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, P1892_CODE[0:16],
        title="p1892.cpp (1/3 · 全局与核心)", hl_lines=[2, 4, 9, 15],
        size_px=18.0, line_h_px=27.0, head_h=34, pad_y=11, start_ln=1, title_size=16, h=488,
    )

    _add_dual_cards(
        s, 770, 150, 446, 488, 20,
        ("1", "数组必须开 `2 * Maxn + 5`", [
            "`n ≤ 1000`，故 `#define Maxn 1000`。",
            "敌人域用到 `n+1..2n`，最大 `2000`。",
            "漏乘 `2` 会直接数组越界 RE/WA！",
        ], "pink"),
        ("2", "为什么 `fa[fy] = fx` 保根？", [
            "不写 `swap`，且调用时**朋友参数放前**。",
            "真人的根**永远落在 `1..n` 内**！",
            "若加 `sz[]` 优化，统计改用 **`vis[Find(i)]`**。",
        ], "violet"),
    )
    add_footer(s, 33, TOTAL, LABEL, size=15)


def slide_34_p1892_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码 (2/3)", "P1892 完整代码：`readOps()` 处理朋友与敌人", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, P1892_CODE[16:32],
        title="p1892.cpp (2/3 · 关系合并)", hl_lines=[9, 12, 13],
        size_px=18.0, line_h_px=27.0, head_h=34, pad_y=11, start_ln=17, title_size=16, h=488,
    )

    _add_dual_cards(
        s, 770, 150, 446, 488, 20,
        ("1", "朋友操作 `opt == 'F'`", [
            "直接 `Merge(p, q)`。",
            "朋友关系本身就满足传递性。",
        ], "mint"),
        ("2", "敌人操作 `opt == 'E'`", [
            "务必**双向对称合并**两条！",
            "`Merge(p, q + n);`（`p` 放前）",
            "`Merge(q, p + n);`（`q` 放前）",
        ], "amber"),
    )
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_35_p1892_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码 (3/3)", "P1892 完整代码：初始化 `1..2n` 与统计 `1..n`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, P1892_CODE[32:45],
        title="p1892.cpp (3/3 · main 主函数)", hl_lines=[4, 5, 8, 9, 10],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=33, title_size=16, h=431,
    )

    add_callout(
        s, 64, 598, 1152, 56,
        "完整 45 行 AC 代码已通过 `g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 零警告编译及全部边界测试！",
        tone="mint", size=19.5,
    )

    _add_dual_cards(
        s, 770, 150, 446, 431, 20,
        ("1", "初始化扫 **`1..2n`**", [
            "朋友域与敌人域都要自成一根。",
            "漏初始化 `n+1..2n`，\n`Find` 会卡死并返 `0`！",
        ], "sky"),
        ("2", "统计只扫 **`1..n`**", [
            "数朋友域里 `fa[i] == i` 的个数。",
            "若启用按大小合并，务必改用 `vis[Find(i)]` 去重计数。",
        ], "pink"),
    )
    add_footer(s, 35, TOTAL, LABEL, size=15)


def slide_36_weighted_dsu_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 带权并查集预告 (1/2)", "概念预告：边权 `d[x]` 与三角形向量叠加图", kicker_size=18, title_size=38)

    # 左：三角形向量叠加原生矢量图
    add_card(s, 64, 152, 680, 344, tone="white", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 88, 168, 632, 30, "定义 `d[x]` = 节点 **`x` 到直接父亲 `fa[x]`** 的有向偏移", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 坐标：x=(164, 412), fa[x]=(408, 412), root=(626, 250)
    _arrow_between(s, 164, 412, 28, 408, 412, 28, pad=3.0, color=T.PRIMARY, width_px=3.0)
    _arrow_between(s, 408, 412, 28, 626, 250, 28, pad=3.0, color=T.TONES["violet"]["strong"], width_px=3.0)
    _arrow_between(s, 164, 412, 28, 626, 250, 28, pad=3.0, color=T.TONES["mint"]["strong"], width_px=3.6)

    # 节点
    _draw_node(s, 164, 412, 28, "x", tone="sky", size=20)
    _draw_node(s, 408, 412, 28, "p", tone="violet", size=20)
    _draw_node(s, 626, 250, 28, "root", tone="amber", size=17)

    # 节点下方说明
    add_text(s, 108, 448, 112, 26, "当前点 `x`", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 338, 448, 140, 26, "旧父 `p = fa[x]`", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 570, 284, 112, 24, "集合根", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 边权胶囊标签（d[x] 叠放水平箭头中点，彻底避开下方说明）
    _draw_pill_label(s, 282, 412, 118, 30, "d[x] = +3", tone="sky", size=16)
    _draw_pill_label(s, 566, 356, 134, 30, "d[p] = +5", tone="violet", size=16)
    _draw_pill_label(s, 344, 290, 236, 34, "直连根：3 + 5 = +8", tone="mint", size=16.5)

    # 右：为什么需要带权并查集
    add_card(s, 770, 152, 446, 344, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 796, 174, 394, "1", "比普通并查集多存什么？", tone="mint", r=18, num_size=16.5, title_size=22)
    add_bullets(s, 796, 232, 394, 242, [
        "普通并查集：只能答 **`x` 和 `y` 同不同组**。",
        "带权并查集：还能答 **`x` 比 `y` 多多少**（队列距离、分数差、模 3 吃与被吃关系）。",
        "典型进阶题：洛谷 **P1196 银河英雄传说**、**P2024 食物链**！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.32)

    add_callout(
        s, 64, 524, 1152, 112,
        "向量直觉：只要把父子关系看成一条**有向位移箭头**，压缩时跳过中间父节点 `p`，\n就等价于把两段向量头尾相加：**`d[x] += d[fa[x]]`**（Stage 4–5 进阶专题会完整展开！）",
        tone="sky", size=20.5,
    )
    add_footer(s, 36, TOTAL, LABEL, size=15)


def slide_37_weighted_dsu_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 带权并查集预告 (2/2)", "路径压缩时如何同步累加 `d[x] += d[fa[x]]`？", kicker_size=18, title_size=38)

    # 左：压缩前 / 压缩后 对比图示
    add_card(s, 64, 152, 584, 352, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])

    # 上半：压缩前（标题、胶囊与节点分层排布，零重叠）
    add_text(s, 84, 164, 544, 26, "压缩前：`4 → 3 → 2 → 1`（调用 `Find(4)`）", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    xs = [126, 276, 426, 576]
    for i in range(3):
        _arrow_between(s, xs[i + 1], 246, 21, xs[i], 246, 21, pad=3.0, color=T.TONES["pink"]["strong"], width_px=2.6)
    _draw_pill_label(s, 201, 210, 62, 24, "+1", tone="pink", size=16)
    _draw_pill_label(s, 351, 210, 62, 24, "+4", tone="pink", size=16)
    _draw_pill_label(s, 501, 210, 62, 24, "+2", tone="pink", size=16)
    for idx, nx in enumerate(xs, start=1):
        _draw_node(s, nx, 246, 21, str(idx), tone="amber" if idx == 1 else "pink", size=18)

    # 分隔虚线与向下箭头
    add_arrow(s, 356, 276, 356, 306, color=T.PRIMARY, width_px=3.0)
    add_text(s, 374, 278, 240, 24, "回溯逐层累加更新", size=16.5, color=T.PRIMARY_DARK, bold=True)

    # 下半：压缩后
    add_text(s, 84, 314, 544, 26, "压缩后：全员直连根 `1`，权值等于**总距离**！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _arrow_between(s, 178, 434, 21, 356, 372, 22, pad=3.0, color=T.TONES["mint"]["strong"], width_px=2.6)
    _arrow_between(s, 356, 464, 21, 356, 372, 22, pad=3.0, color=T.TONES["mint"]["strong"], width_px=2.6)
    _arrow_between(s, 534, 434, 21, 356, 372, 22, pad=3.0, color=T.TONES["mint"]["strong"], width_px=2.6)
    _draw_pill_label(s, 232, 390, 66, 24, "d=1", tone="mint", size=16)
    _draw_pill_label(s, 356, 422, 66, 24, "d=5", tone="mint", size=16)
    _draw_pill_label(s, 484, 390, 66, 24, "d=7", tone="mint", size=16)
    _draw_node(s, 356, 372, 22, "1", tone="amber", size=19)
    _draw_node(s, 178, 434, 21, "2", tone="mint", size=18)
    _draw_node(s, 356, 464, 21, "3", tone="mint", size=18)
    _draw_node(s, 534, 434, 21, "4", tone="mint", size=18)

    # 右：带权 Find 核心 8 行代码
    add_code_box(
        s, 672, 152, 544,
        [
            "int Find(int x)",
            "{",
            "    if (fa[x] == x)",
            "        return x;",
            "    int r = Find(fa[x]);",
            "    d[x] += d[fa[x]];",
            "    return fa[x] = r;",
            "}",
        ],
        title="weighted_find.cpp (核心片段)", hl_lines=[5, 6, 7],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, title_size=16, h=308,
    )
    add_rect(s, 672, 474, 544, 30, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.2, radius=10)
    add_text(s, 686, 474, 516, 30, "口诀：**先递归算完旧父，再加 `d[fa[x]]`，最后改 `fa[x]`**", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(
        s, 64, 528, 1152, 110,
        "常见致命顺序错：若写成 `fa[x] = Find(fa[x]); d[x] += d[fa[x]];`，则 **`fa[x]` 已被改成根**，\n`d[root]` 是 **`0`**，原本中间父节点累计的位移全部丢失！记住**先存 `int r = Find(fa[x]);`**！",
        tone="pink", size=20,
    )
    add_footer(s, 37, TOTAL, LABEL, size=15)


def slide_38_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (1/3)", "基础避坑卡：初始化与合并逻辑", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "忘记初始化 `fa[]` 与 `sz[]`",
        "直接进查询或合并\n全员默认 `fa[i] = 0`",
        "漏写初始化循环\n`Find` 卡死返 `0`",
        "`fa[i] = i; sz[i] = 1;`\n(`for i = 1..n`)",
        "开完数组\n先认自己做老大",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "合并时直接写 `fa[y] = x`",
        "没先 `Find` 到根老大\n直接把子结点拆家了",
        "`fa[y] = x;`\n树结构当场撕裂！",
        "`fx = Find(x), fy = Find(y);`\n`fa[fy] = fx;`",
        "合并只认根\n绝不连子孙",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "漏写 `if (fx == fy) return;`",
        "对已经同组的两个点\n又重复执行了一次合并",
        "跳过判重直接加 `sz`\n并盲目 `cnt--`",
        "`if (fx == fy) return;`\n或返回 `false` 跳过",
        "同组不合并\n不加大小不减块",
        tone="violet",
    )
    add_footer(s, 38, TOTAL, LABEL, size=15)


def slide_39_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (2/3)", "基础避坑卡：查询、边界与输入输出", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "查询直接比 `fa[x] == fa[y]`",
        "合并后并非每次都对\n每个点完成路径压缩",
        "`if (fa[x] == fa[y])`\n误判同组为不同组",
        "`if (Find(x) == Find(y))`\n实时拿真根来比",
        "判同必调 Find\n绝不偷看 fa",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "P1111 漏特判 `n == 1` 与 `-1`",
        "`n=1, m=0` 进不去循环\n或全修完还不连通",
        "直接输出 `-1`\n或忘了写 `-1` 兜底",
        "特判 `n == 1` 输出 `0` 返回\n循环外 `cout << -1;`",
        "单点时刻零\n走完还不通返 -1",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "大输入量忘关同步 / 用 `endl`",
        "`m = 10^{6}` 次读入\n加几十万次刷新缓冲",
        "裸写 `cin/cout`\n行尾疯狂写 `endl`",
        "`sync_with_stdio(false);`\n`cin.tie(0);` + `'\\n'`",
        "百万数据量\n关同步换 `\\n`",
        tone="sky",
    )
    add_footer(s, 39, TOTAL, LABEL, size=15)


def slide_40_pitfalls_3_ext(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (3/3)", "扩展域避坑卡：开数组、统计与敌人合并", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "7", "数组忘开 `2n` 或漏初始化",
        "敌人域下标高达 `2n`\n却沿用模板大小 `Maxn`",
        "`int fa[Maxn + 5];`\n或仅初始化 `1..n`",
        "`int fa[2 * Maxn + 5];`\n`for (i = 1..2*n)`",
        "双域先翻倍\n全段认自己",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "8", "统计团伙数误扫 `1..2n`",
        "把纯敌人域的孤立点\n也当成真人团伙计数",
        "`for (i = 1..2*n)`\n样例 `3` 错算成 `6`!",
        "只扫 `1..n`；若用 `sz[]`\n改用 `vis[Find(i)]`",
        "答案看朋友\n敌人不计数",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "9", "误用普通合并或漏对称连边",
        "把敌人当朋友连一起\n或只连了单向一条边",
        "`Merge(p, q);` 或仅\n`Merge(p, q + n);`",
        "`Merge(p, q + n);`\n`Merge(q, p + n);`",
        "敌人连异域\n双向缺一不可",
        tone="violet",
    )
    add_footer(s, 40, TOTAL, LABEL, size=15)


def slide_41_preview_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 进阶预告与题单", "并查集家族全路线 & 第 14 讲必刷题单", kicker_size=18, title_size=38)

    # 左：3 张总结/进阶卡
    previews = [
        ("1", "扩展域 / 种类并查集（已掌握 √）", "拆「朋友域 `1..n`」与「敌人域 `n+1..2n`」，\n本讲已拿下 P1892，进阶可挑战 **P2024 食物链**。", "violet", 154),
        ("2", "带权并查集（已预告 → Stage 4–5）", "边上附加偏移 `d[x]`，回溯时 `d[x] += d[fa[x]]`，\n典型题：**P1196 银河英雄传说**。", "sky", 292),
        ("3", "Kruskal 最小生成树", "就是 P1111 的完全体！按边权排序 + 并查集，\n贪心挑 `n - 1` 条边连通全图且总权最小。", "mint", 430),
    ]
    for num, title, desc, tone, py in previews:
        add_card(s, 64, py, 560, 122, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 86, py + 14, 516, num, title, tone=tone, r=17, num_size=16, title_size=21.5)
        add_text(s, 134, py + 56, 468, 56, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.28)

    # 右：课后必刷题单
    add_card(s, 656, 154, 560, 398, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 174, 504, 34, "第 14 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 682, 220, 508, 306,
        headers=["题号", "题目", "核心练法"],
        rows=[
            ["P3367", "【模板】并查集", "双优化标准模板"],
            ["P1111", "修复公路", "排序 + `cnt == 1`"],
            ["P1536", "村村通", "答案 = `cnt - 1`"],
            ["P1892", "团伙", "扩展域双域模板"],
            ["P2024", "食物链", "三域扩展/带权挑战"],
        ],
        col_widths=[104, 184, 220],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(
        s, 64, 574, 1152, 72,
        "下一讲预告（第 15 讲）：**堆与优先队列** — 把动态最值查询也打到 **`O(log n)`**！",
        tone="mint", size=21,
    )
    add_footer(s, 41, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_problem_intuition,
        slide_04_forest_representation,
        slide_05_naive_code,
        slide_06_chain_counterexample,
        slide_07_path_compression_visual,
        slide_08_find_recursive_code,
        slide_09_union_by_size_visual,
        slide_10_union_by_size_code,
        slide_11_complexity,
        slide_12_components_count,
        slide_13_cycle_detection,
        slide_14_p3367_intro,
        slide_15_p3367_trace_1,
        slide_16_p3367_trace_2,
        slide_17_p3367_code_1,
        slide_18_p3367_code_2,
        slide_19_p3367_code_3,
        slide_20_p3367_code_4,
        slide_21_p1111_intro,
        slide_22_p1111_trace,
        slide_23_p1111_code_1,
        slide_24_p1111_code_2,
        slide_25_p1111_code_3,
        slide_26_p1111_code_4,
        slide_27_p1111_code_5,
        slide_28_ext_dsu_concept,
        slide_29_ext_dsu_steps,
        slide_30_p1892_intro,
        slide_31_p1892_trace_1,
        slide_32_p1892_trace_2,
        slide_33_p1892_code_1,
        slide_34_p1892_code_2,
        slide_35_p1892_code_3,
        slide_36_weighted_dsu_1,
        slide_37_weighted_dsu_2,
        slide_38_pitfalls_1,
        slide_39_pitfalls_2,
        slide_40_pitfalls_3_ext,
        slide_41_preview_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
