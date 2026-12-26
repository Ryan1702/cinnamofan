"""生成第 22 讲 PPTX：最短路算法（CinnamoFan 天空浅蓝白主题，56 页课堂投影大字版）."""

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
    add_badge_title_row,
    add_blank_slide,
    add_bullets,
    add_callout,
    add_card,
    add_chip,
    add_circle,
    add_code_box,
    add_flow_node,
    add_footer,
    add_grid,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 56
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 22 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "22-最短路算法.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
B3647_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "#define INF 0x3f3f3f3f",
    "using namespace std;",
    "int dis[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= n; j++)",
    "            dis[i][j] = (i == j ? 0 : INF);",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, w;",
    "        cin >> u >> v >> w;",
    "        dis[u][v] = min(dis[u][v], w);",
    "        dis[v][u] = min(dis[v][u], w);",
    "    }",
    "    for (int k = 1; k <= n; k++)",
    "        for (int i = 1; i <= n; i++)",
    "            for (int j = 1; j <= n; j++)",
    "                if (dis[i][k] < INF && dis[k][j] < INF)",
    "                    dis[i][j] = min(dis[i][j],",
    "                                    dis[i][k] + dis[k][j]);",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= n; j++)",
    "            cout << dis[i][j] << (j == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

P4779_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "const ll INF = 4000000000000000000LL;",
    "struct Edge",
    "{",
    "    int v;",
    "    ll w;",
    "};",
    "vector<Edge> g[Maxn + 5];",
    "ll dis[Maxn + 5];",
    "struct Node",
    "{",
    "    int u;",
    "    ll d;",
    "    bool operator<(const Node &o) const",
    "    {",
    "        return d > o.d;",
    "    }",
    "};",
    "void dijkstra(int n, int s)",
    "{",
    "    for (int i = 1; i <= n; i++)",
    "        dis[i] = INF;",
    "    dis[s] = 0;",
    "    priority_queue<Node> q;",
    "    q.push({s, 0});",
    "    while (!q.empty())",
    "    {",
    "        Node cur = q.top();",
    "        q.pop();",
    "        int u = cur.u;",
    "        if (cur.d > dis[u])",
    "            continue;",
    "        for (Edge e : g[u])",
    "            if (dis[u] + e.w < dis[e.v])",
    "            {",
    "                dis[e.v] = dis[u] + e.w;",
    "                q.push({e.v, dis[e.v]});",
    "            }",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false); cin.tie(0);",
    "    int n, m, s;",
    "    cin >> n >> m >> s;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v; ll w;",
    "        cin >> u >> v >> w;",
    "        g[u].push_back({v, w});",
    "    }",
    "    dijkstra(n, s);",
    "    for (int i = 1; i <= n; i++)",
    "        cout << dis[i] << (i == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

P3385_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 2005",
    "using namespace std;",
    "typedef long long ll;",
    "const ll INF = 4000000000000000000LL;",
    "struct Edge",
    "{",
    "    int v;",
    "    ll w;",
    "};",
    "vector<Edge> g[Maxn + 5];",
    "ll dis[Maxn + 5];",
    "int cnt[Maxn + 5];",
    "bool inQ[Maxn + 5];",
    "bool spfa(int n)",
    "{",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        dis[i] = INF;",
    "        cnt[i] = 0;",
    "        inQ[i] = false;",
    "    }",
    "    queue<int> q;",
    "    dis[1] = 0;",
    "    inQ[1] = true;",
    "    q.push(1);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        inQ[u] = false;",
    "        for (Edge e : g[u])",
    "            if (dis[u] + e.w < dis[e.v])",
    "            {",
    "                dis[e.v] = dis[u] + e.w;",
    "                cnt[e.v] = cnt[u] + 1;",
    "                if (cnt[e.v] >= n)",
    "                    return true;",
    "                if (!inQ[e.v])",
    "                {",
    "                    q.push(e.v);",
    "                    inQ[e.v] = true;",
    "                }",
    "            }",
    "    }",
    "    return false;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int T;",
    "    cin >> T;",
    "    while (T--)",
    "    {",
    "        int n, m;",
    "        cin >> n >> m;",
    "        for (int i = 1; i <= n; i++)",
    "            g[i].clear();",
    "        for (int i = 1; i <= m; i++)",
    "        {",
    "            int u, v;",
    "            ll w;",
    "            cin >> u >> v >> w;",
    "            g[u].push_back({v, w});",
    "            if (w >= 0)",
    "                g[v].push_back({u, w});",
    "        }",
    "        cout << (spfa(n) ? \"YES\\n\" : \"NO\\n\");",
    "    }",
    "    return 0;",
    "}",
]


def _draw_node(slide, cx, cy, label, r=24, tone="sky", size=19, border_w=2.2):
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=border_w)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, str(label),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


def _draw_dir_edge(slide, x1, y1, x2, y2, r1=24, r2=24, color=T.PRIMARY, width_px=2.6):
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1e-3:
        return
    ux, uy = dx / dist, dy / dist
    add_arrow(
        slide,
        x1 + ux * (r1 + 2), y1 + uy * (r1 + 2),
        x2 - ux * (r2 + 4), y2 - uy * (r2 + 4),
        color=color, width_px=width_px,
    )


def _draw_undir_edge(slide, x1, y1, x2, y2, color=T.PRIMARY, width_px=2.6, dash=False):
    add_line(slide, x1, y1, x2, y2, color=color, width_px=width_px, dash=dash)


def _draw_weight_label(slide, mx, my, text, tone="white", w=42, h=28, size=16.5):
    tn = T.TONES[tone]
    add_rect(slide, mx - w / 2, my - h / 2, w, h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=7)
    add_text(
        slide, mx - w / 2, my - h / 2, w, h, str(text),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：消除右侧空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(
            slide, x + 24, cy + 68, w - 44, h1 - 80, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, cause, counter, right, motto, tone="pink"):
    """结构化四栏避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 10, w - 44, num, title, tone=tone, r=16, num_size=16, title_size=21.5)

    band_y = y + 52
    band_h = h - 64
    specs = [
        ("错因", cause, "slate", 252),
        ("反例", counter, "pink", 268),
        ("正确写法", right, "mint", 316),
        ("口诀", motto, "amber", 232),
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


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


# =====================================================================
# 第 01 组：导学、分类、松弛与选型（1–6）
# =====================================================================
def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 115, 272, 40, "CinnamoFan · 第 22 讲", tone="sky", size=17)

    add_text(s, 72, 208, 630, 146, "最短路\n四大算法", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "Floyd · Dijkstra · Bellman-Ford · SPFA", size=20.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 625, 74,
        "从全源 `O(n^{3})` 到单源 `O(m log n)`，再到负权与负环判定，\n吃透竞赛图论最核心的最短路体系！",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 542, 160, 42, "Floyd 全源", tone="sky", size=17)
    add_chip(s, 246, 542, 176, 42, "Dijkstra 堆优化", tone="mint", size=17)
    add_chip(s, 436, 542, 164, 42, "SPFA 判负环", tone="pink", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    add_card(s, 738, 128, 478, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 156, 422, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 766, 196, 422, 28, "绕路 `1 → 2 → 3 → 4` 比直飞更短！", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    p1, p2, p3, p4 = (812, 336), (938, 266), (998, 392), (1140, 318)
    _draw_dir_edge(s, p1[0], p1[1], p2[0], p2[1], r1=23, r2=23, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p2[0], p2[1], p3[0], p3[1], r1=23, r2=23, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p3[0], p3[1], p4[0], p4[1], r1=23, r2=23, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p1[0], p1[1], p3[0], p3[1], r1=23, r2=23, color=T.CARD_BORDER, width_px=2.2)
    _draw_dir_edge(s, p2[0], p2[1], p4[0], p4[1], r1=23, r2=23, color=T.CARD_BORDER, width_px=2.2)
    _draw_weight_label(s, 862, 282, "2", tone="mint", w=38, h=26, size=16)
    _draw_weight_label(s, 976, 326, "1", tone="mint", w=38, h=26, size=16)
    _draw_weight_label(s, 1084, 376, "2", tone="mint", w=38, h=26, size=16)
    _draw_weight_label(s, 898, 384, "5", tone="slate", w=38, h=26, size=16)
    _draw_weight_label(s, 1046, 272, "6", tone="slate", w=38, h=26, size=16)
    _draw_node(s, p1[0], p1[1], "1", r=23, tone="sky", size=19)
    _draw_node(s, p2[0], p2[1], "2", r=23, tone="mint", size=19)
    _draw_node(s, p3[0], p3[1], "3", r=23, tone="mint", size=19)
    _draw_node(s, p4[0], p4[1], "4", r=23, tone="violet", size=19)

    add_rect(s, 772, 456, 410, 60, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 782, 458, 390, 56,
        "核心松弛：`d_{v} = min(d_{v}, d_{u} + w_{uv})`",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_chip(s, 772, 536, 410, 42, "配套：洛谷 B3647 · P4779 · P3385", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大算法模块？")

    cards = [
        ("01", "松弛操作与选型表", "看懂三角不等式松弛本质，\n考场 3 秒选出正确算法。", "sky", 64, 152),
        ("02", "Floyd 全源最短路", "三维 DP 到二维滚动压缩，\n搞懂为何 `k` 必须在最外层。", "violet", 656, 152),
        ("03", "Dijkstra 朴素与堆优化", "非负权证明与负权反例，\n写熟 `O(m log n)` 小根堆模板。", "mint", 64, 358),
        ("04", "Bellman-Ford 与 SPFA", "处理负权边与负环判定，\n吃透 P3385 全部题意大坑。", "pink", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 566, 1152, 78,
        "知识衔接：边权全为 `1` 用 **BFS**；边权为 `0/1` 用 **0-1 BFS**；一般带权图就用**本讲四大算法**！",
        tone="sky", size=21,
    )
    _ftr(s, 2)


def slide_03_classify(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 问题分类", "拿到最短路题，先看哪三个维度？")

    cols = [
        ("1", "看源点数量", "sky", [
            "**单源最短路**：给定一个起点 `s`，求 `s` 到其余所有点的最短距离。",
            "**全源最短路**：求图中任意两点 `(i, j)` 之间的最短距离。",
            "常见范围：全源 `n ≤ 400`；单源 `n ≤ 10^{5}`。",
        ]),
        ("2", "看边权符号", "mint", [
            "**全为 1**：无权图，普通 BFS 线性搞定。",
            "**0 / 1 权**：双端队列 0-1 BFS 搞定。",
            "**非负权**（`w ≥ 0`）：Dijkstra 稳赢。",
            "**含负权**（`w < 0`）：上 BF / SPFA。",
        ]),
        ("3", "看有无负环", "pink", [
            "**负权环**：环上边权之和 `< 0`。",
            "绕负环一圈总距离变小，最短路**趋于负无穷**。",
            "**0 权环不是负环**：绕一圈总距离不变。",
            "需用 Bellman-Ford / SPFA 主动检测！",
        ]),
    ]
    for i, (num, title, tone, items) in enumerate(cols):
        x = 64 + i * 394
        add_card(s, x, 154, 364, 378, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 180, 320, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_bullets(s, x + 24, 240, 316, 270, items, size=19.5, bullet_color=T.TONES[tone]["strong"], space_after=12, line_spacing=1.32)

    add_callout(
        s, 64, 558, 1152, 86,
        "做题口诀：**一判源点（单/全），二判边权（有无负），三判负环，四看 `n, m` 范围！**",
        tone="amber", size=21,
    )
    _ftr(s, 3)


def slide_04_relax_geometry(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心概念", "松弛操作：三角不等式的几何直觉")

    add_card(s, 64, 150, 660, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 604, 32, "从起点 `s` 出发，去往点 `v` 的两条路线", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    ps, pu, pv = (158, 364), (394, 466), (628, 300)
    # 边（先画）
    _draw_dir_edge(s, ps[0], ps[1], pv[0], pv[1], r1=26, r2=26, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_dir_edge(s, ps[0], ps[1], pu[0], pu[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=4.0)
    _draw_dir_edge(s, pu[0], pu[1], pv[0], pv[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=4.0)
    # 权标签
    _draw_weight_label(s, 378, 304, "旧 d_{v} = 10", tone="pink", w=128, h=34, size=17)
    _draw_weight_label(s, 250, 446, "d_{u} = 3", tone="mint", w=104, h=32, size=17)
    _draw_weight_label(s, 540, 416, "w = 4", tone="mint", w=86, h=32, size=17)
    # 节点
    _draw_node(s, ps[0], ps[1], "s", r=26, tone="sky", size=21)
    _draw_node(s, pu[0], pu[1], "u", r=26, tone="mint", size=21)
    _draw_node(s, pv[0], pv[1], "v", r=26, tone="violet", size=21)

    add_rect(s, 94, 496, 600, 48, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 106, 498, 576, 44, "发现 `3 + 4 = 7 < 10`，于是把 `d_{v}` 从 `10` 松弛为 **`7`**！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 750, 150, 466, 412, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 778, 178, 410, 32, "为什么叫“松弛”（Relax）？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 778, 228, 410, 304, [
        "最短路满足**三角不等式**：对任意边 `(u, v, w)` 必有 `d_{v} ≤ d_{u} + w`。",
        "若发现 **`d_{v} > d_{u} + w`**，说明当前记录的 `d_{v}` 还是偏大的“绷紧估算值”。",
        "把 `d_{v}` 拉回 **`d_{u} + w`**，就像把拉紧的橡皮筋**放松**一点！",
        "四大算法的区别，只在**按什么顺序松弛**。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.32)

    add_callout(s, 64, 586, 1152, 62, "核心公式：当 **`d_{v} > d_{u} + w`** 时，执行 **`d_{v} = d_{u} + w`**（简称一次松弛）。", tone="mint", size=21)
    _ftr(s, 4)


def slide_05_relax_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心概念", "松弛操作的两条黄金性质与代码写法")

    add_code_box(
        s, 64, 158, 690,
        [
            "// 尝试用点 u 经过边 (u, v, w) 更新点 v",
            "if (dis[u] < INF && dis[u] + w < dis[v])",
            "{",
            "    dis[v] = dis[u] + w;",
            "}",
            "",
            "// 也可以简写成 min（同样要先防 INF 溢出）:",
            "if (dis[u] < INF)",
            "    dis[v] = min(dis[v], dis[u] + w);",
        ],
        title="relax.cpp", hl_lines=[2, 4, 8, 9],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=14, title_size=16, h=340,
    )

    add_card(s, 64, 520, 690, 126, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 92, 536, 634, 30, "别小看 `dis[u] < INF` 这一句！", size=21, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 92, 574, 634, 56, "如果 `u` 还不可达（`dis[u] == INF`）且边权 `w < 0`，\n不加判断会让 `dis[v]` 变成 `INF - 5 < INF`，误以为 `v` 已可达！", size=18.5, color=T.TEXT, line_spacing=1.32)

    _add_dual_cards(
        s, 780, 158, 436, 488, 20,
        ("1", "上界性质（永远安全）", [
            "初始 `dis[s] = 0`，其余 `INF`。",
            "每次松弛都对应一条真实存在的路径。",
            "所以任何时刻 **`dis[v]` ≥ 真实最短路**！",
        ], "sky"),
        ("2", "单调不增与收敛", [
            "`dis[v]` 只会变小，绝不会变大。",
            "若图中**无负环**，松弛终会全部停止。",
            "停止时所有边都满足 `d_{v} ≤ d_{u} + w`。",
        ], "mint"),
        bullet_size=19.2,
    )
    _ftr(s, 5)


def slide_06_select_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 选型决策", "考场 3 秒选型决策表（建议截图收藏）")

    add_table(
        s, 64, 156, 1152, 376,
        headers=["题型特征与数据范围", "首选算法", "负权?", "复杂度", "模板题"],
        rows=[
            ["无权图（所有边权 = 1）", "BFS（第 18 讲）", "否", "`O(n + m)`", "迷宫最少步数"],
            ["全源 / 多源，`n ≤ 400`", "**Floyd**", "可", "`O(n^{3})`", "洛谷 B3647"],
            ["单源 + 非负权 + 稠密 `n ≤ 5000`", "朴素 Dijkstra", "否", "`O(n^{2})`", "完全图最短路"],
            ["单源 + 非负权 + 稀疏 `m ≤ 2×10^{5}`", "**堆优化 Dijkstra**", "否", "`O(m log n)`", "洛谷 P4779"],
            ["单源 + 含负权 / 判负环", "**SPFA / Bellman-Ford**", "**可**", "最坏 `O(nm)`", "洛谷 P3385"],
        ],
        col_widths=[404, 240, 92, 200, 216],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", None, "mint", "pink"],
    )

    add_callout(
        s, 64, 558, 1152, 86,
        "考场铁律：**只要题目保证边权 `≥ 0`，闭眼写堆优化 Dijkstra！**\n正权图千万别偷懒写 SPFA，出题人专门用网格图把 SPFA 卡成 TLE！",
        tone="amber", size=20.5,
    )
    _ftr(s, 6)


# =====================================================================
# 第 02 组：Floyd-Warshall 全源最短路（7–16）
# =====================================================================
def slide_07_floyd_state(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Floyd 算法", "本质是动态规划：三维状态 `f_{k,i,j}` 推导")

    add_card(s, 64, 154, 1152, 134, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 174, 1088, 32, "状态定义（阶段 `k` 表示中转点范围）", size=23, color=T.TONES["violet"]["text"], bold=True)
    add_text(
        s, 96, 216, 1088, 52,
        "**`f_{k,i,j}`**：从点 `i` 出发走到点 `j`，中途**只允许经过 `{1, 2, ..., k}`** 中的节点作为中转点时的最短路径长度。",
        size=21, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE,
    )

    cards = [
        ("1", "不经过中转点 `k`", "路径只用 `{1..k-1}` 里的中转点，\n直接继承上一阶段答案：\n**`f_{k-1,i,j}`**", "sky", 64),
        ("2", "至少经过一次 `k`", "拆成 `i → k` 和 `k → j` 两段，\n两段内部只用 `{1..k-1}`：\n**`f_{k-1,i,k} + f_{k-1,k,j}`**", "mint", 656),
    ]
    for num, title, body, tone, x in cards:
        add_card(s, x, 314, 560, 218, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, 338, 508, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, x + 28, 396, 504, 116, body, size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_callout(
        s, 64, 558, 1152, 86,
        "状态转移方程：**`f_{k,i,j} = min(f_{k-1,i,j}, f_{k-1,i,k} + f_{k-1,k,j})`**\n初始 `k = 0`（不借道任何点）：`f_{0,i,j}` 就是直接边权（无边为 `INF`，`i = j` 为 `0`）。",
        tone="sky", size=20,
    )
    _ftr(s, 7)


def slide_08_floyd_rolling(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Floyd 算法", "滚动数组降维：为什么可以直接删掉第一维 `k`？")

    add_card(s, 64, 154, 560, 366, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 32, "三维 → 二维原地覆盖", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 260, [
        "第 `k` 层只读取第 `k - 1` 层的值。",
        "直接用二维数组 **`dis[i][j]`** 覆盖写入。",
        "同层 `dis[i][k]` 会被提前改掉吗？",
        "**答：不会！** 当 `i = k` 或 `j = k` 时，转移等价于 `min(dis[k][j], dis[k][k] + dis[k][j])`。",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 154, 560, 366, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 32, "数学确认（无负环时）", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_rect(s, 684, 238, 504, 108, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 698, 246, 476, 92, "只要没有负权环，必有 **`dis[k][k] = 0`**！\n因此 `dis[i][k] + dis[k][k] = dis[i][k]`，\n第 `k` 行与第 `k` 列**在本轮完全不变**！", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)
    add_bullets(s, 684, 370, 504, 128, [
        "空间从 `O(n^{3})` 暴降为 **`O(n^{2})`**。",
        "哪怕有负环，也能通过检查 **`dis[i][i] < 0`** 发现！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.3)

    add_callout(s, 64, 550, 1152, 92, "一句话记住：因为 **`k` 在最外层**，每次用第 `k` 行与第 `k` 列更新其余格子，\n**读写的不是同一批数据**，所以二维原地覆盖 100% 安全！", tone="violet", size=20.5)
    _ftr(s, 8)


def slide_09_floyd_core(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Floyd 核心", "核心代码只有 6 行，看清 `k, i, j` 与复杂度")

    add_code_box(
        s, 64, 156, 700,
        [
            "for (int k = 1; k <= n; k++)",
            "    for (int i = 1; i <= n; i++)",
            "        for (int j = 1; j <= n; j++)",
            "            if (dis[i][k] < INF && dis[k][j] < INF)",
            "                dis[i][j] = min(dis[i][j],",
            "                                dis[i][k] + dis[k][j]);",
        ],
        title="floyd_core.cpp", hl_lines=[1, 4, 5, 6],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=14, title_size=16, h=250,
    )

    add_card(s, 64, 430, 700, 212, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 450, 644, 30, "数据范围换算表（1 秒约 `10^{8}` 次操作）", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 92, 492, 644, 130,
        headers=["点数 `n`", "`n^{3}` 运算量", "能否 1 秒过?"],
        rows=[
            ["`n = 100`", "`10^{6}`", "轻松秒过（约 5 ms）"],
            ["`n = 400`", "`6.4 × 10^{7}`", "稳过（注意开 O2）"],
            ["`n = 1000`", "`10^{9}`", "必 TLE！改跑 `n` 次 Dijkstra"],
        ],
        col_widths=[146, 210, 288],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "amber", "pink"],
    )

    _add_dual_cards(
        s, 790, 156, 426, 486, 20,
        ("1", "三层循环谁是谁？", [
            "最外层 `k`：**中转点**。",
            "中间层 `i`：**起点**。",
            "最内层 `j`：**终点**。",
            "口诀：**中转 `k` 站最外头**！",
        ], "sky"),
        ("2", "为什么不能写 `i, j, k`？", [
            "写反后，拿**未就绪**的值去拼路径。",
            "超过 2 跳的最短路会直接漏掉！",
            "下一页用 **4 点数值反例** 亲眼看！",
        ], "pink"),
        bullet_size=19.2,
    )
    _ftr(s, 9)


def slide_10_floyd_wrong_k(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Floyd 易错", "反例图解：把 `k` 放在内层怎么就漏解了？")

    add_card(s, 64, 152, 1152, 224, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 174, 1088, 30, "4 点 3 跳链：`1 → 4 → 3 → 2`（边权全为 `1`，真实最短路 `dis[1][2] = 3`）", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    f1, f4, f3, f2 = (224, 290), (498, 290), (772, 290), (1046, 290)
    _draw_dir_edge(s, f1[0], f1[1], f4[0], f4[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=4.0)
    _draw_dir_edge(s, f4[0], f4[1], f3[0], f3[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=4.0)
    _draw_dir_edge(s, f3[0], f3[1], f2[0], f2[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=4.0)
    _draw_weight_label(s, 361, 256, "w = 1", tone="mint", w=84, h=30, size=17)
    _draw_weight_label(s, 635, 256, "w = 1", tone="mint", w=84, h=30, size=17)
    _draw_weight_label(s, 909, 256, "w = 1", tone="mint", w=84, h=30, size=17)
    _draw_node(s, f1[0], f1[1], "1", r=26, tone="sky", size=21)
    _draw_node(s, f4[0], f4[1], "4", r=26, tone="amber", size=21)
    _draw_node(s, f3[0], f3[1], "3", r=26, tone="amber", size=21)
    _draw_node(s, f2[0], f2[1], "2", r=26, tone="violet", size=21)
    add_text(s, 96, 332, 1088, 30, "初始矩阵仅已知 3 条直边：`dis[1][4]=1`、`dis[4][3]=1`、`dis[3][2]=1`，其余全为 `INF`", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 400, 560, 240, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 422, 504, 30, "错误写法 `for i, for j, for k`", size=22, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 464, 504, 156, [
        "算到 `(i=1, j=2)` 时，枚举 `k=1..4`。",
        "`k=3`：`dis[1][3]` 还是 `INF`（没过 `4`）！",
        "`k=4`：`dis[4][2]` 还是 `INF`（没过 `3`）！",
        "结果：**`dis[1][2] = INF`（错！）**",
    ], size=19.2, bullet_color=T.TONES["pink"]["strong"], space_after=8, line_spacing=1.26)

    add_card(s, 656, 400, 560, 240, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 684, 422, 504, 30, "为什么后面算出来也救不回？", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 464, 504, 156, [
        "直到 `(i=1, j=3)` 时才算出 `dis[1][3] = 2`。",
        "直到 `(i=4, j=2)` 时才算出 `dis[4][2] = 2`。",
        "但外层 `(i=1, j=2)` **已经永远过去了**！",
        "实测输出：`k` 外层得 **`3`**，内层得 **`1061109567`**。",
    ], size=19.2, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.26)
    _ftr(s, 10)


def slide_11_floyd_k_outer_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Floyd 手推", "正确顺序 `k, i, j`：亲眼看 `1 → 4 → 3 → 2` 逐步打通")

    add_table(
        s, 64, 158, 1152, 344,
        headers=["阶段 `k`", "新解锁中转点", "本阶段新打通的最短路径", "`dis[1][3]`", "`dis[4][2]`", "`dis[1][2]`"],
        rows=[
            ["初始 `k=0`", "无", "仅有直边 `1→4`、`4→3`、`3→2`", "`INF`", "`INF`", "`INF`"],
            ["`k = 1`", "允许过 `1`", "点 `1` 无入边，无新路径", "`INF`", "`INF`", "`INF`"],
            ["`k = 2`", "允许过 `2`", "点 `2` 无出边，无新路径", "`INF`", "`INF`", "`INF`"],
            ["`k = 3`", "允许过 `3`", "打通 `4 → 3 → 2`（长 `2`）", "`INF`", "**`2`**", "`INF`"],
            ["`k = 4`", "允许过 `4`", "打通 `1 → 4 → 3` 与 `1 → 4 → 2`", "**`2`**", "`2`", "**`3` √**"],
        ],
        col_widths=[128, 166, 420, 146, 146, 146],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, "amber", "mint"],
    )

    add_callout(
        s, 64, 534, 1152, 108,
        "核心洞察：**外层循环不是枚举起点 `i`，而是让中转点集合 `{1..k}` 像滚雪球一样长大！**\n每增大一个 `k`，所有经过 `k` 的多跳路径都站在前 `k-1` 层已经算完的肩膀上。",
        tone="sky", size=20.5,
    )
    _ftr(s, 11)


def slide_12_floyd_init(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Floyd 细节", "初始化三大细节：`0`、重边取 `min` 与 `INF`")

    cards = [
        ("1", "对角线设为 `0`", "sky", [
            "`dis[i][i] = 0`（原地不动距离 0）。",
            "其余全部初始化为 `INF`。",
            "若有负自环（如 `u=v, w=-2`），读边用 `min` 会把 `dis[i][i]` 改成 `-2`！",
        ]),
        ("2", "重边务必取 `min`", "mint", [
            "题目可能同时给两条 `(1, 2, 10)` 和 `(1, 2, 2)`。",
            "直接写 `dis[u][v] = w` 会用 `10` 盖掉 `2`！",
            "务必写 **`dis[u][v] = min(dis[u][v], w);`**。",
        ]),
        ("3", "为何用 `0x3f3f3f3f`？", "violet", [
            "`0x3f3f3f3f` ≈ **`1.06 × 10^{9}`**。",
            "`INF + INF` ≈ `2.12 × 10^{9} < INT_MAX`，**不会溢出变负**！",
            "还可直接 `memset(dis, 0x3f, sizeof(dis));`。",
        ]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        x = 64 + i * 394
        add_card(s, x, 156, 364, 372, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 182, 320, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(s, x + 24, 244, 316, 260, items, size=19.2, bullet_color=T.TONES[tone]["strong"], space_after=12, line_spacing=1.32)

    add_callout(
        s, 64, 554, 1152, 88,
        "双保险：除了选 `INF = 0x3f3f3f3f`，松弛前再加 **`if (dis[i][k] < INF && dis[k][j] < INF)`**，哪怕有负权边也绝不会误把 `INF - 5` 当路径！",
        tone="amber", size=20,
    )
    _ftr(s, 12)


def slide_13_b3647_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 B3647", "洛谷 B3647：【模板】Floyd 题意与重边样例")

    add_card(s, 64, 154, 560, 358, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 504, 32, "题目要求（`n ≤ 100, m ≤ 4500`）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 250, [
        "给定一张 **`n` 点 `m` 边的无向带权图**。",
        "边权为正整数，**可能存在重边和自环**！",
        "输出 `n × n` 矩阵，第 `i` 行第 `j` 列表示 `i` 到 `j` 的最短距离。",
        "每行数字用空格隔开，末尾换行。",
    ], size=20, bullet_color=T.PRIMARY, space_after=13, line_spacing=1.32)

    add_card(s, 656, 154, 560, 358, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 32, "测试样例（4 点 5 边，含重边）", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 684, 224, 190, 178,
        "输入：\n`4 5`\n`1 2 10`\n`1 2 2`\n`2 3 1`\n`3 4 2`\n`1 4 9`",
        size=18.5, color=T.TEXT, latin_family=T.F_CODE, line_spacing=1.18,
    )
    # 右侧无向图
    b1, b2, b3, b4 = (946, 268), (1126, 268), (1126, 404), (946, 404)
    _draw_undir_edge(s, b1[0], b1[1], b2[0], b2[1], color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_undir_edge(s, b2[0], b2[1], b3[0], b3[1], color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_undir_edge(s, b3[0], b3[1], b4[0], b4[1], color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_undir_edge(s, b1[0], b1[1], b4[0], b4[1], color=T.TEXT_MUTED, width_px=2.2, dash=True)
    _draw_weight_label(s, 1036, 228, "min(10,2)=2", tone="mint", w=120, h=28, size=16)
    _draw_weight_label(s, 1164, 336, "1", tone="mint", w=34, h=26, size=16)
    _draw_weight_label(s, 1036, 430, "2", tone="mint", w=34, h=26, size=16)
    _draw_weight_label(s, 908, 336, "9", tone="slate", w=34, h=26, size=16)
    _draw_node(s, b1[0], b1[1], "1", r=22, tone="sky", size=18)
    _draw_node(s, b2[0], b2[1], "2", r=22, tone="mint", size=18)
    _draw_node(s, b3[0], b3[1], "3", r=22, tone="mint", size=18)
    _draw_node(s, b4[0], b4[1], "4", r=22, tone="violet", size=18)

    add_rect(s, 684, 456, 504, 40, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=9)
    add_text(s, 694, 458, 484, 36, "重边 `(1, 2)` 取 `2`，`1→4` 绕道得 **`5 < 9`**！", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 540, 1152, 102, "无向图记得双向更新：`dis[u][v] = min(dis[u][v], w);` 与 `dis[v][u] = min(dis[v][u], w);` 两行缺一不可！", tone="sky", size=20.5)
    _ftr(s, 13)


def slide_14_b3647_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 代码 (1/2)", "洛谷 B3647 完整代码：初始化与读边")

    add_code_box(
        s, 64, 150, 700, B3647_CODE[:15],
        title="b3647_floyd.cpp (1/2)", hl_lines=[3, 5, 12],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, title_size=16,
    )
    _add_dual_cards(
        s, 790, 150, 426, 487.5, 20,
        ("1", "矩阵数组开多大？", [
            "题目 `n ≤ 100`，`Maxn` 设 `105`。",
            "`dis[105+5][105+5]` 留足余量。",
            "`INF = 0x3f3f3f3f` 约 `1.06×10^{9}`。",
        ], "sky"),
        ("2", "第 10–12 行双重初始化", [
            "对角线 `i == j` 设 **`0`**。",
            "其余全部设为 **`INF`**。",
            "比 `memset` 更直观不容易写错。",
        ], "mint"),
        bullet_size=19.2,
    )
    _ftr(s, 14)


def slide_15_b3647_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 代码 (2/2)", "洛谷 B3647 完整代码：Floyd 与输出矩阵")

    add_code_box(
        s, 64, 150, 718, B3647_CODE[15:],
        title="b3647_floyd.cpp (2/2)", hl_lines=[2, 3, 5, 8, 9, 10],
        size_px=17.5, line_h_px=28.5, head_h=36, pad_y=12, title_size=16, start_ln=16,
    )
    _add_dual_cards(
        s, 804, 150, 412, 487.5, 20,
        ("1", "读边 + 三重松弛", [
            "第 17–18 行无向边双向取 `min`。",
            "第 20 行 **`k` 放最外层**。",
            "第 23 行防 `INF + w` 溢出。",
        ], "sky"),
        ("2", "Floyd 两大隐藏神技", [
            "**判负环**：检查是否有 `dis[i][i] < 0`。",
            "**传递闭包**：`g[i][j] |= g[i][k] && g[k][j]`。",
        ], "violet"),
        bullet_size=19.0,
    )
    _ftr(s, 15)


def slide_16_b3647_matrix(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 手推", "B3647 样例距离矩阵演化：从直边到全局最优")

    lbls = ["1", "2", "3", "4"]
    m0 = [
        ["0", "2", "∞", "9"],
        ["2", "0", "1", "∞"],
        ["∞", "1", "0", "2"],
        ["9", "∞", "2", "0"],
    ]
    m2 = [
        ["0", "2", "3", "9"],
        ["2", "0", "1", "∞"],
        ["3", "1", "0", "2"],
        ["9", "∞", "2", "0"],
    ]
    m3 = [
        ["0", "2", "3", "5"],
        ["2", "0", "1", "3"],
        ["3", "1", "0", "2"],
        ["5", "3", "2", "0"],
    ]
    specs = [
        ("初始 `k = 0`（直边）", m0, {(0, 1): "sky", (1, 0): "sky", (0, 3): "amber", (3, 0): "amber"}, 64),
        ("过 `k = 2`（打通 1-3）", m2, {(0, 2): "mint", (2, 0): "mint"}, 466),
        ("过 `k = 3`（最终答案）", m3, {(0, 3): "mint", (3, 0): "mint", (1, 3): "mint", (3, 1): "mint"}, 868),
    ]
    for title, mat, hl, x in specs:
        add_card(s, x, 160, 348, 356, tone="white", radius=16, accent_top=T.PRIMARY)
        add_text(s, x + 16, 182, 316, 30, title, size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
        add_grid(s, x + 28, 228, mat, cell_size=56, gap=6, highlights=hl, row_labels=lbls, col_labels=lbls, font_size=19, label_size=16)

    add_arrow(s, 422, 346, 456, 346, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 824, 346, 858, 346, color=T.PRIMARY, width_px=3.0)

    add_callout(
        s, 64, 544, 1152, 98,
        "看 **`k = 3`** 这一步：不仅把 `(1, 4)` 从 `9` 缩短为 **`5`**（`1→2→3→4`），还顺便打通了 `(2, 4) = 3`！\n注意 `k = 4` 时无新变化，最终输出矩阵完全对称（因为是无向图）。",
        tone="mint", size=20,
    )
    _ftr(s, 16)


# =====================================================================
# 第 03 组：Dijkstra 算法与堆优化（17–32）
# =====================================================================
def slide_17_dijkstra_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · Dijkstra 思想", "非负权单源王者：贪心三步循环")

    steps = [
        ("1", "初始化", "起点 `dis[s] = 0`\n其余设为 `INF`", "sky"),
        ("2", "选最小锁定", "从未锁定点里选\n当前 `dis[u]` 最小", "mint"),
        ("3", "松弛出边", "用 `u` 更新邻居\n`d_{u} + w < d_{v}`", "violet"),
        ("4", "重复执行", "直至所有点锁定\n或优先队列为空", "amber"),
    ]
    for i, (num, title, desc, tone) in enumerate(steps):
        x = 64 + i * 296
        add_card(s, x, 166, 264, 240, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, 192, 224, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_rect(s, x + 20, 262, 224, 116, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=12)
        add_text(s, x + 28, 270, 208, 100, desc, size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)
        if i < 3:
            add_arrow(s, x + 270, 286, x + 292, 286, color=T.PRIMARY, width_px=3.0)

    add_card(s, 64, 444, 560, 192, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 468, 504, 30, "直觉类比：水波均匀扩散", size=22, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 510, 504, 102, "把边权想象成“水流时间”，水从起点 `s` 同时向外流。\n**第一个被水浸湿的点**，一定是距离最近的点，\n以后任何别的路线都不可能比它更快到达！", size=19.2, color=T.TEXT, line_spacing=1.38)

    add_card(s, 656, 444, 560, 192, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 468, 504, 30, "和 Prim 最小生成树的孪生关系", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 684, 510, 504, 102, "结构几乎一模一样，**只差一行松弛公式**：\nPrim 维护「到**整棵树**的最短边权 `w`」；\nDijkstra 维护「到**起点 `s`** 的总路径 `dis[u] + w`」。", size=19.2, color=T.TEXT, line_spacing=1.38)
    _ftr(s, 17)


def slide_18_dijkstra_proof(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · Dijkstra 证明", "反证法：为何非负权下当前最小 `d_{u}` 永不反悔？")

    add_card(s, 64, 152, 660, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 176, 604, 30, "已锁定集合 `S` 与未锁定集合 `V - S`", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 背景虚线（先画）
    add_rect(s, 92, 224, 210, 226, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.4, radius=18)
    add_text(s, 92, 232, 210, 28, "已锁定集合 S", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, 356, 224, 340, 226, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.4, radius=18)
    add_text(s, 356, 232, 340, 28, "未锁定集合 V - S", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_line(s, 329, 220, 329, 456, color=T.TONES["amber"]["strong"], width_px=2.4, dash=True)

    ps, pu, px_ = (196, 346), (484, 300), (484, 404)
    _draw_dir_edge(s, ps[0], ps[1], pu[0], pu[1], r1=24, r2=24, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, ps[0], ps[1], px_[0], px_[1], r1=24, r2=24, color=T.TEXT_MUTED, width_px=2.4)
    _draw_dir_edge(s, px_[0], px_[1], pu[0], pu[1], r1=24, r2=24, color=T.TONES["amber"]["strong"], width_px=2.8)
    _draw_weight_label(s, 336, 306, "dis[u]=3", tone="mint", w=98, h=28, size=16)
    _draw_weight_label(s, 336, 398, "dis[x]=5", tone="slate", w=98, h=28, size=16)
    _draw_weight_label(s, 558, 352, "w ≥ 0", tone="amber", w=84, h=28, size=16.5)
    _draw_node(s, ps[0], ps[1], "s", r=24, tone="sky", size=20)
    _draw_node(s, pu[0], pu[1], "u", r=24, tone="mint", size=20)
    _draw_node(s, px_[0], px_[1], "x", r=24, tone="amber", size=20)

    add_text(s, 92, 474, 604, 44, "假设想绕道 `s → x → u` 缩短 `u`：\n因 `x` 还没被选中，故 **`dis[x] ≥ dis[u]`**；又 **`w ≥ 0`**，不可能更短！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    add_card(s, 750, 152, 466, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 778, 178, 410, 32, "严谨反证 3 句话", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 778, 228, 410, 290, [
        "假设 `u` 是首个未达最优的**锁定点**。",
        "那 `u` 的真实最短路必先离开 `S`，第一次踏入 `V - S` 某个点 `x`。",
        "后续每条边权都 **`≥ 0`**，所以总长 **`≥ dis[x] ≥ dis[u]`**，矛盾！",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_callout(s, 64, 564, 1152, 78, "核心前提：**所有边权 `w ≥ 0`！** 一旦哪怕有一条边 `w < 0`，上面“后续总长不减”这一步立刻崩塌！", tone="pink", size=21)
    _ftr(s, 18)


def slide_19_dijkstra_neg_example(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 负权反例", "负权边让 Dijkstra 翻车：严格版与堆优化版都错！")

    add_card(s, 64, 150, 1152, 238, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 170, 1088, 28, "经典 4 点反例：边为 `1→2 (2)`、`1→3 (5)`、`3→2 (-4)`、`2→4 (1)`", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    p1, p2, p3, p4 = (210, 278), (620, 232), (480, 344), (990, 232)
    _draw_dir_edge(s, p1[0], p1[1], p2[0], p2[1], r1=24, r2=24, color=T.TONES["amber"]["strong"], width_px=3.6)
    _draw_dir_edge(s, p1[0], p1[1], p3[0], p3[1], r1=24, r2=24, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p3[0], p3[1], p2[0], p2[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p2[0], p2[1], p4[0], p4[1], r1=24, r2=24, color=T.PRIMARY, width_px=3.6)
    _draw_weight_label(s, 412, 234, "w = 2", tone="amber", w=78, h=28, size=16.5)
    _draw_weight_label(s, 336, 330, "w = 5", tone="mint", w=78, h=28, size=16.5)
    _draw_weight_label(s, 578, 304, "w = -4", tone="pink", w=86, h=28, size=16.5)
    _draw_weight_label(s, 804, 258, "w = 1", tone="sky", w=78, h=28, size=16.5)
    _draw_node(s, p1[0], p1[1], "1", r=24, tone="sky", size=20)
    _draw_node(s, p2[0], p2[1], "2", r=24, tone="pink", size=20)
    _draw_node(s, p3[0], p3[1], "3", r=24, tone="mint", size=20)
    _draw_node(s, p4[0], p4[1], "4", r=24, tone="violet", size=20)
    add_text(s, 720, 326, 460, 36, "真实最短路：`1→3→2 = 1`，`1→3→2→4 = 2`", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 64, 412, 1152, 214,
        headers=["跑的算法", "`dis[2]`", "`dis[4]`", "为什么错 / 对？"],
        rows=[
            ["严格 Dijkstra（判 `!vis[v]`）", "**`2` (错)**", "**`3` (错)**", "先锁死 `vis[2]=true`，负边无法回头修正"],
            ["堆优化 Dijkstra（判 `vis[u]`）", "`1`", "**`3` (错)**", "`dis[2]` 被改写，但 `2→4` 永不再重松弛！"],
            ["Bellman-Ford / SPFA", "**`1` √**", "**`2` √**", "允许点被负边缩短后重新松弛下游！"],
        ],
        col_widths=[360, 128, 128, 536],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "amber", "mint"],
    )
    _ftr(s, 19)


def slide_20_dijkstra_naive(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 朴素 Dijkstra", "不用堆的 `O(n^{2})` 朴素版：稠密图首选")

    add_code_box(
        s, 64, 150, 700,
        [
            "for (int i = 1; i <= n; i++)",
            "    dis[i] = INF, vis[i] = false;",
            "dis[s] = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    int u = -1;",
            "    for (int j = 1; j <= n; j++)",
            "        if (!vis[j] && (u == -1 || dis[j] < dis[u]))",
            "            u = j;",
            "    if (u == -1 || dis[u] == INF)",
            "        break;",
            "    vis[u] = true;",
            "    for (int v = 1; v <= n; v++)",
            "        if (g[u][v] < INF && dis[u] + g[u][v] < dis[v])",
            "            dis[v] = dis[u] + g[u][v];",
            "}",
        ],
        title="dijkstra_naive.cpp", hl_lines=[8, 10, 12, 14, 15],
        size_px=17.5, line_h_px=27.2, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 790, 150, 426, 495.2, 20,
        ("1", "逐行要点解析", [
            "第 6–9 行：线性找未锁定最小 `dis[u]`。",
            "第 10 行：不可达就提前 `break`。",
            "第 13–15 行：邻接矩阵松弛所有 `v`。",
        ], "sky"),
        ("2", "何时比堆优化更快？", [
            "总复杂度 **`O(n^{2})`**，与边数 `m` 无关。",
            "稠密图（如 `n = 3000, m = 4×10^{6}`）堆优化反而带 `log` 更慢！",
            "`n = 10^{5}` 稀疏图则必用堆优化！",
        ], "amber"),
        bullet_size=18.8,
    )
    _ftr(s, 20)


def slide_21_heap_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 堆优化思想", "用小根堆代替线性扫描，复杂度暴降百倍！")

    add_card(s, 64, 158, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 184, 504, 30, "朴素版的瓶颈在哪？", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 232, 504, 166, [
        "外层循环跑 `n` 次，每次全扫一遍找最小 `dis[u]`：**`O(n^{2})`**。",
        "松弛边总次数：**`O(m)`**。",
        "`n = 10^{5}, m = 2×10^{5}` 时，`O(n^{2}) = 10^{10}` 必 TLE！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.32)

    add_card(s, 656, 158, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "堆优化版如何提速？", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 166, [
        "用**小根堆 `priority_queue`** 维护候选 `{距离, 点}`。",
        "取最小点只需 **`O(1)` 看堆顶 + `O(log m)`**。",
        "总复杂度降为 **`O((n + m) log n)`**！",
    ], size=19.8, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.32)

    add_table(
        s, 64, 444, 1152, 198,
        headers=["图规模（稀疏图）", "朴素 `O(n^{2})`", "堆优化 `O(m log n)`", "加速倍数"],
        rows=[
            ["`n = 10^{4}, m = 2×10^{4}`", "`10^{8}`", "`≈ 2.7 × 10^{5}`", "约 **370 倍**"],
            ["`n = 10^{5}, m = 2×10^{5}`", "`10^{10}` (TLE)", "`≈ 3.4 × 10^{6}` (AC)", "约 **3000 倍**"],
        ],
        col_widths=[360, 240, 320, 232],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["amber", "mint"],
    )
    _ftr(s, 21)


def slide_22_min_heap_syntax(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 堆优化语法", "C++ `priority_queue` 小根堆的两种主流写法")

    add_card(s, 64, 154, 560, 378, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 30, "写法 A：结构体 + 重载 `operator<`（推荐）", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 222, 504,
        [
            "struct Node",
            "{",
            "    int u;",
            "    ll d;",
            "    bool operator<(const Node &o) const",
            "    {",
            "        return d > o.d;",
            "    }",
            "};",
            "priority_queue<Node> q;",
        ],
        title="min_heap_struct.cpp", hl_lines=[5, 7, 10],
        size_px=17.5, line_h_px=23.2, head_h=34, pad_y=10, title_size=15.5,
    )

    add_card(s, 656, 154, 560, 378, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 30, "写法 B：`pair` + `greater`（更短）", size=21.5, color=T.TONES["violet"]["text"], bold=True)
    add_code_box(
        s, 684, 222, 504,
        [
            "// 第 1 维放距离 d, 第 2 维放点 u",
            "typedef pair<ll, int> pli;",
            "priority_queue<pli, vector<pli>,",
            "               greater<pli>> q;",
            "q.push({0, s});",
            "// 弹出时:",
            "ll d = q.top().first;",
            "int u = q.top().second;",
            "q.pop();",
        ],
        title="min_heap_pair.cpp", hl_lines=[2, 3, 4, 5],
        size_px=17.5, line_h_px=25.8, head_h=34, pad_y=10, title_size=15.5,
    )

    add_callout(
        s, 64, 558, 1152, 86,
        "为什么 `operator<` 里要写 **`>`**？因为 STL 默认是**大根堆**（把认为更大的放堆顶）。\n返回 `d > o.d`，等于把“距离更小”伪装成“优先级更高” → **瞬间变成小根堆！**",
        tone="amber", size=20,
    )
    _ftr(s, 22)


def slide_23_lazy_delete(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 惰性删除", "STL 堆不能原地改值？再 `push` 一份 + 跳过旧值！")

    add_card(s, 64, 152, 560, 316, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 174, 504, 30, "等价写法 A：用 `d > dis[u]` 跳过", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 214, 504,
        [
            "Node cur = q.top();",
            "q.pop();",
            "int u = cur.u;",
            "if (cur.d > dis[u])",
            "    continue;",
        ],
        title="skip_by_dist.cpp", hl_lines=[4, 5],
        size_px=18.5, line_h_px=28.0, head_h=34, pad_y=10, title_size=15.5,
    )
    add_text(s, 92, 420, 504, 34, "省掉 `vis[]` 数组，代码更短！（P4779 采用）", size=17.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 316, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 30, "等价写法 B：用 `vis[u]` 跳过", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 214, 504,
        [
            "Node cur = q.top();",
            "q.pop();",
            "int u = cur.u;",
            "if (vis[u]) continue;",
            "vis[u] = true;",
        ],
        title="skip_by_vis.cpp", hl_lines=[4, 5],
        size_px=18.5, line_h_px=28.0, head_h=34, pad_y=10, title_size=15.5,
    )
    add_text(s, 684, 420, 504, 34, "0 权边且大量同距点时，`vis[u]` 略稳！", size=17.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 488, 1152, 156,
        "为什么这样不会影响正确性和复杂度？\n1. 每当 `dis[v]` 变小，新的更小记录一定比旧的大记录**先出堆**并更新 `dis[v]`。\n2. 旧记录稍后出堆时，`cur.d > dis[u]` 一定成立，瞬间 `continue` 扔掉！\n3. 堆里最多只进 `m` 条记录，每次操作 `O(log m)`，由于 `m ≤ n^{2}`，故 **`log m ≤ 2 log n`**，总复杂度仍是 `O(m log n)`！",
        tone="sky", size=19.2, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 23)


def slide_24_dijkstra_trace_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · Dijkstra 手推 (1/2)", "4 点有向图（起点 1）：前 3 轮出堆与松弛")

    add_card(s, 64, 150, 1152, 176, tone="white", radius=16, accent_top=T.PRIMARY)
    d1, d2, d3, d4 = (210, 238), (470, 198), (680, 276), (950, 238)
    _draw_dir_edge(s, d1[0], d1[1], d2[0], d2[1], r1=23, r2=23, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, d2[0], d2[1], d3[0], d3[1], r1=23, r2=23, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, d3[0], d3[1], d4[0], d4[1], r1=23, r2=23, color=T.TONES["mint"]["strong"], width_px=3.8)
    _draw_dir_edge(s, d1[0], d1[1], d3[0], d3[1], r1=23, r2=23, color=T.TEXT_MUTED, width_px=2.2)
    _draw_dir_edge(s, d2[0], d2[1], d4[0], d4[1], r1=23, r2=23, color=T.TEXT_MUTED, width_px=2.2)
    _draw_weight_label(s, 338, 198, "2", tone="mint", w=38, h=26, size=16)
    _draw_weight_label(s, 594, 218, "1", tone="mint", w=38, h=26, size=16)
    _draw_weight_label(s, 818, 274, "2", tone="mint", w=38, h=26, size=16)
    _draw_weight_label(s, 450, 276, "5", tone="slate", w=38, h=26, size=16)
    _draw_weight_label(s, 720, 198, "6", tone="slate", w=38, h=26, size=16)
    _draw_node(s, d1[0], d1[1], "1", r=23, tone="sky", size=19)
    _draw_node(s, d2[0], d2[1], "2", r=23, tone="mint", size=19)
    _draw_node(s, d3[0], d3[1], "3", r=23, tone="mint", size=19)
    _draw_node(s, d4[0], d4[1], "4", r=23, tone="violet", size=19)
    add_text(s, 1004, 186, 190, 104, "初始：\n`dis = [0, ∞, ∞, ∞]`\n`q = [{1, 0}]`", size=17.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_table(
        s, 64, 352, 1152, 232,
        headers=["轮次", "弹出 `{u, d}`", "松弛动作与新入堆记录", "当前 `dis[1..4]`"],
        rows=[
            ["1", "`{1, 0}`", "`2←2`、`3←5`；入堆 `{2,2}`、`{3,5}`", "`[0, 2, 5, ∞]`"],
            ["2", "`{2, 2}`", "`3←2+1=3`、`4←8`；入堆 `{3,3}`、`{4,8}`", "`[0, 2, 3, 8]`"],
            ["3", "`{3, 3}`", "`4←3+2=5`；入堆 `{4,5}`", "`[0, 2, 3, 5]`"],
        ],
        col_widths=[96, 184, 572, 300],
        header_size=19.5, cell_size=18.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "mint"],
    )

    add_callout(s, 64, 600, 1152, 50, "此时堆里还剩下 **`{4, 5}`、`{3, 5}`、`{4, 8}`** 三条记录，下一页看它们出堆！", tone="sky", size=19.5)
    _ftr(s, 24)


def slide_25_dijkstra_trace_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · Dijkstra 手推 (2/2)", "第 4–6 轮：过期旧记录如何被惰性删除拦截")

    add_table(
        s, 64, 158, 1152, 250,
        headers=["轮次", "弹出 `{u, d}`", "`d > dis[u]`?", "处理方式", "当前 `dis[1..4]`"],
        rows=[
            ["4", "`{4, 5}`", "否（`5 == 5`）", "点 `4` 无出边，确认最终值", "**`[0, 2, 3, 5]`**"],
            ["5", "`{3, 5}`", "**是！（`5 > 3`）**", "过期旧记录，直接 `continue`！", "`[0, 2, 3, 5]`"],
            ["6", "`{4, 8}`", "**是！（`8 > 5`）**", "过期旧记录，直接 `continue`！", "`[0, 2, 3, 5]`"],
        ],
        col_widths=[96, 176, 198, 392, 290],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["mint", "amber", "amber"],
    )

    add_card(s, 64, 428, 1152, 134, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 438, 1088, 28, "最终最短距离数组 `dis[1..4]`", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_array_strip(
        s, 0, 502, ["0", "2", "3", "5"],
        cell_w=138, cell_h=44, gap=24,
        indices=["dis[1]", "dis[2]", "dis[3]", "dis[4]"],
        tones=["sky", "mint", "mint", "violet"],
        size=21, center_in=(64, 1152), index_size=16,
    )

    add_callout(s, 64, 582, 1152, 66, "最优路径：`1 → 2 → 3 → 4`（总长 `2 + 1 + 2 = 5`），完美绕开长直边 `1→3(5)` 和 `2→4(6)`！", tone="mint", size=20)
    _ftr(s, 25)


def slide_26_p4779_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 P4779", "洛谷 P4779：【模板】单源最短路径（标准版）")

    add_card(s, 64, 154, 560, 358, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 504, 32, "题目要求（必背模板题）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 256, [
        "给定 **`n` 点 `m` 条有向边** 和起点 `s`。",
        "保证所有边权 **`w ≥ 0`**（非负权！）。",
        "数据规模：**`n ≤ 10^{5}, m ≤ 2 × 10^{5}, w ≤ 10^{9}`**。",
        "输出 `s` 到 `1..n` 的最短距离，空格隔开。",
    ], size=20, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.32)

    add_card(s, 656, 154, 560, 358, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 180, 504, 32, "三大工程必防点", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 256, [
        "**必须开 `long long`**：链长可达 `10^{5} × 10^{9} = 10^{14}`，爆 `int`！",
        "**`INF` 要足够大**：选 **`4 × 10^{18}`**（既大于 `10^{14}`，`INF + w` 又不爆 `ll`）。",
        "**快读优化**：`ios::sync_with_stdio(false); cin.tie(0);` + `'\\n'`。",
    ], size=19.8, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.32)

    add_callout(s, 64, 540, 1152, 102, "原题还有个提示：保证图从 `s` 可达且答案在 `int` 内，但平时养成 **`ll + INF = 4e18`** 习惯能救你无数次！", tone="mint", size=20)
    _ftr(s, 26)


def slide_27_p4779_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码 (1/5)", "P4779 完整代码：常量、`Edge` 与邻接表")

    add_code_box(
        s, 64, 146, 700, P4779_CODE[:12],
        title="p4779.cpp (1/5)", hl_lines=[4, 5, 11, 12],
        size_px=18.0, line_h_px=26.5, head_h=36, pad_y=12, title_size=16,
    )
    add_card(s, 64, 540, 700, 104, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 92, 554, 644, 76, "`Maxn = 100000` 匹配 `n ≤ 10^{5}`，数组多开 `+ 5` 防止越界！\n邻接表 `vector<Edge> g[]` 轻松存下 `m = 2 × 10^{5}` 条边。", size=19, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34)

    _add_dual_cards(
        s, 790, 150, 426, 492, 20,
        ("1", "为何用 `4×10^{18}`？", [
            "`LLONG_MAX` 约 `9.2 × 10^{18}`。",
            "`4 × 10^{18}` 留出超过一倍安全余量。",
            "`INF + w` 绝不会溢出变负！",
        ], "amber"),
        ("2", "`Edge` 只存 `{v, w}`", [
            "起点 `u` 就是 `g[u]` 的下标。",
            "边权 `w` 用 `ll` 防止乘法/相加溢出。",
        ], "mint"),
        bullet_size=19.2,
    )
    _ftr(s, 27)


def slide_28_p4779_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码 (2/5)", "P4779 完整代码：`Node` 结构体与小根堆")

    add_code_box(
        s, 64, 150, 700, P4779_CODE[12:21],
        title="p4779.cpp (2/5)", hl_lines=[5, 7],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, title_size=16, start_ln=13,
    )
    add_card(s, 64, 512, 700, 130, tone="white", radius=14, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 526, 644, 28, "堆顶排序对照（假设候选为 `{2, 10}` 与 `{3, 4}`）", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 566, ["10 > 4 → 真", "4 在堆顶", "先弹 {3, 4}"],
        cell_w=192, cell_h=54, gap=18,
        tones=["amber", "mint", "sky"], size=18, center_in=(64, 700),
    )

    _add_dual_cards(
        s, 790, 150, 426, 492, 20,
        ("1", "注意两个 `const`！", [
            "`const Node &o`：引用传参更快。",
            "末尾 `const`：STL `priority_queue` 强制要求不修改对象。",
        ], "sky"),
        ("2", "记忆口诀", [
            "写小根堆时 **`operator<` 返回 `>`**。",
            "永远记得把“距离 `d`”放进比较！",
            "不要误比较成点编号 `u > o.u`！",
        ], "pink"),
        bullet_size=19.2,
    )
    _ftr(s, 28)


def slide_29_p4779_code_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码 (3/5)", "P4779 完整代码：`dijkstra()` 建堆与出队")

    add_code_box(
        s, 64, 150, 700, P4779_CODE[21:35],
        title="p4779.cpp (3/5)", hl_lines=[5, 7, 13, 14],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, title_size=16, start_ln=22,
    )
    _add_dual_cards(
        s, 790, 150, 426, 470, 20,
        ("1", "初始化与启动", [
            "全部 `dis[i]` 设 `INF`。",
            "起点设 `0` 并 `q.push({s, 0})`。",
            "别忘传参是 **`s`**，不是写死 `1`！",
        ], "sky"),
        ("2", "第 34–35 行惰性删除", [
            "`cur.d > dis[u]` 说明这是过期旧值。",
            "直接 `continue` 跳过，绝不再松弛！",
            "也可等价换成 `vis[u]` 写法。",
        ], "mint"),
        bullet_size=19.2,
    )
    _ftr(s, 29)


def slide_30_p4779_code_4(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码 (4/5)", "P4779 完整代码：松弛邻居并重新入堆")

    add_code_box(
        s, 64, 150, 700, P4779_CODE[35:43],
        title="p4779.cpp (4/5)", hl_lines=[2, 4, 5],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, title_size=16, start_ln=36,
    )
    add_card(s, 64, 480, 700, 160, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 502, 644, 30, "松弛成功的 2 个连环动作", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_flow_node(s, 92, 548, 286, 70, "① 刷新 dis[e.v]", "dis[u] + e.w", tone="sky", title_size=19, sub_size=16)
    add_arrow(s, 386, 583, 424, 583, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_flow_node(s, 434, 548, 296, 70, "② 入堆 {e.v, 新dis}", "不删旧值，靠惰性删除", tone="mint", title_size=19, sub_size=16)

    _add_dual_cards(
        s, 790, 150, 426, 490, 20,
        ("1", "这里会 `INF + w` 溢出吗？", [
            "不会！因为能入堆的点都是可达点，",
            "`dis[u]` 一定是有限值（`< INF`）。",
        ], "sky"),
        ("2", "范围 `for` 遍历邻居", [
            "C++17 范围 `for` 简洁防下标越界。",
            "和 `g[u][i]` 完全等价，课堂推荐。",
            "别忘大括号闭合 `while` 与函数！",
        ], "violet"),
        bullet_size=19.2,
    )
    _ftr(s, 30)


def slide_31_p4779_code_5(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码 (5/5)", "P4779 完整代码：`main()` 读入与输出")

    add_code_box(
        s, 64, 150, 706, P4779_CODE[43:],
        title="p4779.cpp (5/5)", hl_lines=[3, 10, 12, 14],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, start_ln=44,
    )
    _add_dual_cards(
        s, 796, 150, 420, 492, 20,
        ("1", "读入加速三件套", [
            "`ios::sync_with_stdio(false);`",
            "`cin.tie(0);` 解除绑定。",
            "换行一律用 `'\\n'` 不用 `endl`！",
        ], "amber"),
        ("2", "有向边只加一次！", [
            "P4779 是**有向图**，仅加 `g[u].push_back`。",
            "若题目是无向图，补加 `g[v].push_back({u, w});`。",
        ], "mint"),
        bullet_size=18.8,
    )
    _ftr(s, 31)


def slide_32_p4779_sample(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 快照", "洛谷 P4779 官方样例运行快照（`n=4, m=6, s=1`）")

    add_card(s, 64, 150, 460, 344, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 412, 28, "输入边集（起点 `s = 1`）", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    q1, q2, q3, q4 = (154, 306), (304, 240), (304, 386), (446, 306)
    _draw_dir_edge(s, q1[0], q1[1], q2[0], q2[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, q2[0], q2[1], q3[0], q3[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, q2[0], q2[1], q4[0], q4[1], r1=21, r2=21, color=T.TONES["mint"]["strong"], width_px=3.6)
    _draw_dir_edge(s, q1[0], q1[1], q3[0], q3[1], r1=21, r2=21, color=T.TEXT_MUTED, width_px=2.0)
    _draw_dir_edge(s, q3[0], q3[1], q4[0], q4[1], r1=21, r2=21, color=T.TEXT_MUTED, width_px=2.0)
    _draw_dir_edge(s, q1[0], q1[1], q4[0], q4[1], r1=21, r2=21, color=T.TEXT_MUTED, width_px=1.8)
    _draw_weight_label(s, 214, 254, "2", tone="mint", w=32, h=24, size=16)
    _draw_weight_label(s, 276, 278, "2", tone="mint", w=32, h=24, size=16)
    _draw_weight_label(s, 388, 254, "1", tone="mint", w=32, h=24, size=16)
    _draw_weight_label(s, 214, 360, "5", tone="slate", w=32, h=24, size=16)
    _draw_weight_label(s, 388, 360, "3", tone="slate", w=32, h=24, size=16)
    _draw_weight_label(s, 344, 314, "4", tone="slate", w=32, h=24, size=16)
    _draw_node(s, q1[0], q1[1], "1", r=21, tone="sky", size=18)
    _draw_node(s, q2[0], q2[1], "2", r=21, tone="mint", size=18)
    _draw_node(s, q3[0], q3[1], "3", r=21, tone="mint", size=18)
    _draw_node(s, q4[0], q4[1], "4", r=21, tone="violet", size=18)
    add_text(s, 88, 434, 412, 40, "最终输出：**`0 2 4 3`**", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 550, 150, 666, 344,
        headers=["轮次", "弹出 `{u, d}`", "更新结果", "小根堆状态（后序）"],
        rows=[
            ["1", "`{1, 0}`", "`2←2, 4←4, 3←5`", "`{2,2}, {4,4}, {3,5}`"],
            ["2", "`{2, 2}`", "`4←3, 3←4`", "`{4,3}, {3,4}, {4,4}, {3,5}`"],
            ["3", "`{4, 3}`", "无出边", "`{3,4}, {4,4}, {3,5}`"],
            ["4", "`{3, 4}`", "`3→4` 得 `7` 不更短", "`{4,4}, {3,5}`"],
            ["5–6", "`{4,4}, {3,5}`", "均 `cur.d > dis[u]` 跳过", "堆空，结束"],
        ],
        col_widths=[80, 148, 200, 238],
        header_size=18.2, cell_size=17.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=[None, "mint", "sky", None, "amber"],
    )

    add_callout(s, 64, 526, 1152, 114, "实测核对：`g++-15 -O2 -Wall -Wextra -Werror` 编译 **0 警告**，洛谷官方样例输出 **`0 2 4 3`** 完全一致！\n`10^{12}` 级超大边权测试也通过：`0 1000000000 1001000000000`。", tone="mint", size=20)
    _ftr(s, 32)


# =====================================================================
# 第 04 组：Bellman-Ford 与 SPFA 负环检测（33–48）
# =====================================================================
def slide_33_bf_proof(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · Bellman-Ford", "负权救星：为什么松弛 `n - 1` 轮一定够用？")

    add_card(s, 64, 154, 1152, 200, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "一条 `n` 个点的最短简单路径，最多只包含 **`n - 1`** 条边！", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    xs = [166, 392, 618, 844, 1070]
    lbls = ["s", "v_{1}", "v_{2}", "...", "v_{n-1}"]
    for i in range(4):
        _draw_dir_edge(s, xs[i], 266, xs[i + 1], 266, r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=3.6)
        _draw_weight_label(s, (xs[i] + xs[i + 1]) / 2, 234, f"第{i+1}轮" if i < 3 else "第n-1轮", tone="sky", w=86, h=26, size=16)
    for i, (cx, lb) in enumerate(zip(xs, lbls)):
        _draw_node(s, cx, 266, lb, r=26, tone="sky" if i == 0 else ("violet" if i == 4 else "mint"), size=16.5)
    add_text(s, 96, 314, 1088, 28, "每把**所有 `m` 条边**完整扫描一轮，最短路至少多往前确定 **1 条边**！", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_card(s, 64, 384, 560, 250, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 408, 504, 30, "无负环图的核心保证", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 452, 504, 160, [
        "不含负环时，绕环绝不会让路径更短。",
        "所以最短路必是**简单路径**（不重复经过点）。",
        "最多 `n - 1` 条边，故 **`n - 1` 轮必全部收敛**！",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.32)

    add_card(s, 656, 384, 560, 250, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 408, 504, 30, "与 Dijkstra 最大的不同", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 452, 504, 160, [
        "不用贪心选点，**直接暴力扫全部 `m` 条边**。",
        "天生不怕负权边，因为每轮都会重新检查！",
        "复杂度 **`O(nm)`**，适合 `n, m` 较小或判负环。",
    ], size=19.8, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.32)
    _ftr(s, 33)


def slide_34_bf_neg_cycle(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · Bellman-Ford", "第 `n` 轮还能松弛？抽屉原理秒判负权环！")

    add_card(s, 64, 158, 580, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 182, 524, 30, "抽屉原理：至少 `n` 条边必有重复点", size=22, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    p1, p2, p3, p4 = (156, 344), (316, 344), (484, 274), (484, 412)
    _draw_dir_edge(s, p1[0], p1[1], p2[0], p2[1], r1=24, r2=24, color=T.PRIMARY, width_px=3.0)
    _draw_dir_edge(s, p2[0], p2[1], p3[0], p3[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p3[0], p3[1], p4[0], p4[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.8)
    _draw_dir_edge(s, p4[0], p4[1], p2[0], p2[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.8)
    _draw_weight_label(s, 388, 286, "2", tone="pink", w=36, h=26, size=16)
    _draw_weight_label(s, 526, 343, "3", tone="pink", w=36, h=26, size=16)
    _draw_weight_label(s, 388, 398, "-6", tone="pink", w=46, h=26, size=16)
    _draw_node(s, p1[0], p1[1], "s", r=24, tone="sky", size=20)
    _draw_node(s, p2[0], p2[1], "a", r=24, tone="pink", size=20)
    _draw_node(s, p3[0], p3[1], "b", r=24, tone="pink", size=20)
    _draw_node(s, p4[0], p4[1], "c", r=24, tone="pink", size=20)
    add_text(s, 92, 456, 524, 38, "重复经过点 `a`，绕环一圈净赚 `2 + 3 - 6 = -1`！", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 670, 158, 546, 356, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 698, 184, 490, 32, "第 `n` 轮判负环逻辑", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 698, 236, 490, 250, [
        "把外层循环直接写到 **`r = 1..n`**。",
        "每轮用 `bool upd` 记录有无松弛。",
        "若某一轮 `!upd`，说明**已提前收敛**，直接 `break`！",
        "若 **`r == n && upd`**，存在从 `s` 可达的**负权环**！",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_callout(s, 64, 542, 1152, 98, "小细节：Bellman-Ford 从 `s` 出发且保护 `dis[u] < INF`，只能发现**从 `s` 可达的负环**；若想判全图负环，需设所有点 `dis[i] = 0`。", tone="amber", size=19.8)
    _ftr(s, 34)


def slide_35_bf_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · Bellman-Ford", "核心代码：直接存边数组 `e[1..m]`，16 行搞定")

    add_code_box(
        s, 64, 148, 700,
        [
            "for (int i = 1; i <= n; i++)",
            "    dis[i] = INF;",
            "dis[s] = 0;",
            "for (int r = 1; r <= n; r++)",
            "{",
            "    bool upd = false;",
            "    for (int i = 1; i <= m; i++)",
            "    {",
            "        int u = e[i].u, v = e[i].v;",
            "        ll w = e[i].w;",
            "        if (dis[u] < INF && dis[u] + w < dis[v])",
            "            dis[v] = dis[u] + w, upd = true;",
            "    }",
            "    if (r == n && upd) return true;",
            "    if (!upd) break;",
            "}",
        ],
        title="bellman_ford.cpp", hl_lines=[4, 11, 12, 14],
        size_px=17.5, line_h_px=27.2, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 790, 148, 426, 495.2, 20,
        ("1", "为什么不存邻接表？", [
            "每轮本来就要遍历**全部 `m` 条边**。",
            "直接开 `{u, v, w}` 边数组更省内存！",
            "`dis[u] < INF` 防止负权污染不可达点。",
        ], "sky"),
        ("2", "提前退出 + 负环返回", [
            "第 14 行：`r == n` 还能松弛 → 有负环！",
            "第 15 行：某轮无更新 → 立即 `break`。",
            "最坏 **`O(nm)`**，无负环时常更快。",
        ], "mint"),
        bullet_size=18.8,
    )
    _ftr(s, 35)


def slide_36_bf_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · BF 手推演示", "用 Bellman-Ford 拯救负权反例（起点 1）")

    add_card(s, 64, 152, 1152, 118, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 168, 1088, 30, "刚才让 Dijkstra 翻车的 3 条边：`(1) 1→2 (w=2)`、` (2) 1→3 (w=5)`、`(3) 3→2 (w=-4)`", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 96, 210, 1088, 34, "起点 `s = 1`，初始 `dis = [0, INF, INF]`，最多跑 `n - 1 = 2` 轮（外加第 `3` 轮检负环）", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_table(
        s, 64, 294, 1152, 232,
        headers=["轮次 `r`", "扫描边 (1) `1→2(2)`", "扫描边 (2) `1→3(5)`", "扫描边 (3) `3→2(-4)`", "本轮 `upd`"],
        rows=[
            ["`r = 1`", "`dis[2] = 2`", "`dis[3] = 5`", "`5 + (-4) = 1` → **`dis[2] = 1`**", "`true`"],
            ["`r = 2`", "`2 < 1` 否", "`5 < 5` 否", "`1 < 1` 否", "**`false` 结束**"],
            ["（无负环）", "最终 `dis[1] = 0`", "最终 **`dis[2] = 1` √**", "最终 `dis[3] = 5`", "提前 `break`"],
        ],
        col_widths=[136, 252, 252, 336, 176],
        header_size=18.8, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", None],
    )

    add_callout(s, 64, 554, 1152, 88, "对比：Dijkstra 因为提前锁死点 `2` 永远错失答案；Bellman-Ford 在第 1 轮扫到边 `(3)` 就立刻把 `dis[2]` 修正为 **`1`**！", tone="mint", size=20)
    _ftr(s, 36)


def slide_37_spfa_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · SPFA 思想", "SPFA：队列优化的 Bellman-Ford")

    add_card(s, 64, 154, 560, 296, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 30, "核心优化直觉", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 196, [
        "Bellman-Ford 每轮傻傻扫**所有 `m` 条边**。",
        "但其实：**只有 `dis[u]` 刚刚变小的点**，才有可能缩短它的邻居！",
        "开一个普通队列 `queue<int> q`，谁变小了就把谁**丢进队尾**排队更新！",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=13, line_spacing=1.34)

    add_card(s, 656, 154, 560, 296, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 30, "与普通 BFS 的本质区别", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_table(
        s, 684, 230, 504, 192,
        headers=["对比项", "普通 BFS", "SPFA"],
        rows=[
            ["标记数组", "`vis[]` 终身不改", "`inQ[]` 出队清零"],
            ["入队次数", "每个点最多 1 次", "可**反复多次入队**"],
            ["作用", "防重复访问", "防队内同时存两份"],
        ],
        col_widths=[124, 190, 190],
        header_size=18.5, cell_size=17.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "sky"],
    )

    add_callout(
        s, 64, 480, 1152, 160,
        "SPFA 流程四步走：\n1. 起点 `1` 入队，`dis[1] = 0`，`inQ[1] = true`。\n2. 队头 `u` 出队，**立刻解除标记 `inQ[u] = false`**！\n3. 枚举 `u` 的每条出边，若 `dis[u] + w < dis[v]`，更新 `dis[v]`（并维护 `cnt[v]`）。\n4. 若 `!inQ[v]`，就把 `v` 入队并标记 `inQ[v] = true`，直到队空。",
        tone="sky", size=19.5, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 37)


def slide_38_spfa_cnt(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · SPFA 判负环", "SPFA 判负环两种写法：`cnt` 边数法完胜！")

    add_card(s, 64, 156, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 92, 182, 504, "1", "最短路边数法（推荐）", tone="mint", r=19, num_size=17, title_size=23)
    add_rect(s, 92, 240, 504, 68, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 104, 244, 480, 60, "`cnt[v] = cnt[u] + 1;`\n`if (cnt[v] >= n) return true;`", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.22)
    add_bullets(s, 92, 328, 504, 160, [
        "含义：到达 `v` 的当前最短路**经过几条边**。",
        "无负环简单路径最多 `n - 1` 条边。",
        "一旦 **`cnt[v] >= n`**，必含负环，**更不易被卡**！",
    ], size=19.2, bullet_color=T.TONES["mint"]["strong"], space_after=11, line_spacing=1.3)

    add_card(s, 656, 156, 560, 356, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 684, 182, 504, "2", "入队次数法（易慢）", tone="amber", r=19, num_size=17, title_size=23)
    add_rect(s, 684, 240, 504, 68, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], radius=10)
    add_text(s, 696, 244, 480, 60, "`inCnt[v]++;`\n`if (inCnt[v] >= n) return true;`", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.22)
    add_bullets(s, 684, 328, 504, 160, [
        "含义：点 `v` 总共**进过几次队列**。",
        "正确性也成立（最多被松弛 `n - 1` 次）。",
        "但遇到多条边拼成的长负环时，常常要多绕很久才爆！",
    ], size=19.2, bullet_color=T.TONES["amber"]["strong"], space_after=11, line_spacing=1.3)

    add_callout(s, 64, 540, 1152, 100, "结论：判负环一律优先写 **`cnt[v] = cnt[u] + 1; if (cnt[v] >= n) return true;`**（更直觉、更稳）！", tone="violet", size=20.5)
    _ftr(s, 38)


def slide_39_spfa_warning(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · SPFA 警示", "为什么竞赛圈常说“关于 SPFA，它死了”？")

    add_card(s, 64, 156, 560, 344, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 32, "随机图 vs 被卡图复杂度", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 92, 232, 504, 198,
        headers=["图类型", "SPFA 表现", "Dijkstra"],
        rows=[
            ["稀疏随机图", "极快（约 `2m`）", "`O(m log n)`"],
            ["网格图 / 菊花图", "**退化 `O(nm)`！**", "`O(m log n)` 稳"],
            ["含负权 / 判负环", "**主场发挥**", "直接 WA 错！"],
        ],
        col_widths=[196, 158, 150],
        header_size=18.2, cell_size=17.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "pink", "sky"],
    )
    add_text(s, 92, 446, 504, 36, "出题人构造特定边权，就能让队列里的点**反复进出**！", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 156, 560, 344, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 180, 504, 32, "为什么菊花图能把 SPFA 卡爆？", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    # 简易菊花图示意
    cx, cy = 936, 336
    spokes = [(806, 266), (806, 406), (1066, 266), (1066, 406), (936, 244)]
    for sx, sy in spokes:
        _draw_undir_edge(s, cx, cy, sx, sy, color=T.TONES["pink"]["strong"], width_px=2.8)
    _draw_node(s, cx, cy, "中", r=24, tone="pink", size=18)
    for idx, (sx, sy) in enumerate(spokes, 1):
        _draw_node(s, sx, sy, str(idx), r=20, tone="amber", size=17)
    add_text(s, 684, 434, 504, 54, "外围点接连缩短中心点，中心点\n**每次被更新都重推所有花瓣**！", size=18.2, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24)

    add_callout(s, 64, 530, 1152, 110, "黄金法则：**只要题目非负权，绝对不要心存侥幸写 SPFA！**（如 P4779 官方数据专门卡掉裸 SPFA）\n只有题目**含负权边**或**需要判负环**时，才请出 SPFA！", tone="amber", size=20.5)
    _ftr(s, 39)


def slide_40_p3385_traps(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 P3385", "洛谷 P3385：【模板】负环 — 题面两大必踩大坑！")

    add_card(s, 64, 156, 560, 310, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 184, 504, "1", "边方向随 `w` 正负变化！", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 242, 504, 200, [
        "若 **`w >= 0`**：加**双向边**（`u → v` 和 `v → u`）。",
        "若 **`w < 0`**：只加**单向边**（仅 `u → v`）。",
        "如果无脑都加双向边，任意一条负边都会**立刻变成长度为 2 的负环**，全 WA！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.32)

    add_card(s, 656, 156, 560, 310, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 684, 184, 504, "2", "只判“从 `1` 出发可达”的负环！", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 242, 504, 200, [
        "某个负环若和顶点 `1` **不连通**，答案是 **`NO`**！",
        "所以本题**只能把起点 `1` 入队**（`dis[1] = 0`）。",
        "若是问“整张图任意角落有无负环”，才把 **`1..n` 全部入队**！",
    ], size=19.8, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.32)

    add_callout(
        s, 64, 496, 1152, 144,
        "附加两个细节检查：\n① **多组数据 `T ≤ 10`**：每组必须执行 `g[i].clear()`，并重置 `dis[]`、`cnt[]`、`inQ[]`！\n② **0 权环不是负环**：松弛判断必须是严格小于 **`<`**（`dis[u] + w < dis[v]`），绝不能写 `<=`！",
        tone="sky", size=20, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 40)


def slide_41_p3385_reach_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 辨析", "图解对比：可达负环 `YES` vs 孤立负环 `NO`")

    # 左图：可达负环
    add_card(s, 64, 154, 560, 376, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 178, 504, 30, "情况 A：从 `1` 可达 → 输出 **`YES`**", size=22, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    a1, a2, a3, a4 = (156, 336), (312, 336), (484, 266), (484, 406)
    _draw_dir_edge(s, a1[0], a1[1], a2[0], a2[1], r1=24, r2=24, color=T.PRIMARY, width_px=3.4)
    _draw_dir_edge(s, a2[0], a2[1], a3[0], a3[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.6)
    _draw_dir_edge(s, a3[0], a3[1], a4[0], a4[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.6)
    _draw_dir_edge(s, a4[0], a4[1], a2[0], a2[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.6)
    _draw_weight_label(s, 234, 304, "0", tone="sky", w=34, h=26, size=16)
    _draw_weight_label(s, 390, 276, "2", tone="pink", w=34, h=26, size=16)
    _draw_weight_label(s, 524, 336, "2", tone="pink", w=34, h=26, size=16)
    _draw_weight_label(s, 390, 392, "-5", tone="pink", w=46, h=26, size=16)
    _draw_node(s, a1[0], a1[1], "1", r=24, tone="sky", size=20)
    _draw_node(s, a2[0], a2[1], "2", r=24, tone="pink", size=20)
    _draw_node(s, a3[0], a3[1], "3", r=24, tone="pink", size=20)
    _draw_node(s, a4[0], a4[1], "4", r=24, tone="pink", size=20)
    add_text(s, 92, 466, 504, 36, "只把 `1` 入队，就能沿 `1→2` 走进负环！", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右图：不可达负环
    add_card(s, 656, 154, 560, 376, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 30, "情况 B：与 `1` 断开 → 输出 **`NO`**", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    b1, b2, b3, b4 = (748, 336), (904, 336), (1076, 266), (1076, 406)
    add_line(s, 826, 240, 826, 434, color=T.TONES["amber"]["strong"], width_px=2.6, dash=True)
    _draw_dir_edge(s, b2[0], b2[1], b3[0], b3[1], r1=24, r2=24, color=T.TEXT_MUTED, width_px=2.8)
    _draw_dir_edge(s, b3[0], b3[1], b4[0], b4[1], r1=24, r2=24, color=T.TEXT_MUTED, width_px=2.8)
    _draw_dir_edge(s, b4[0], b4[1], b2[0], b2[1], r1=24, r2=24, color=T.TEXT_MUTED, width_px=2.8)
    _draw_weight_label(s, 982, 276, "-5", tone="slate", w=46, h=26, size=16)
    _draw_weight_label(s, 1116, 336, "-1", tone="slate", w=46, h=26, size=16)
    _draw_weight_label(s, 982, 392, "-1", tone="slate", w=46, h=26, size=16)
    _draw_node(s, b1[0], b1[1], "1", r=24, tone="sky", size=20)
    _draw_node(s, b2[0], b2[1], "2", r=24, tone="slate", size=20)
    _draw_node(s, b3[0], b3[1], "3", r=24, tone="slate", size=20)
    _draw_node(s, b4[0], b4[1], "4", r=24, tone="slate", size=20)
    add_text(s, 684, 466, 504, 36, "只把 `1` 入队，`1` 孤立无边，队列秒空！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 558, 1152, 84, "区分两类题：**“从 1 可达负环”**只入队 `1`；**“全图任意负环”**把 `1..n` 全部设 `dis[i]=0` 并入队（或建超级源点 `0`）。", tone="sky", size=20)
    _ftr(s, 41)


def slide_42_p3385_sample2_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 手推", "P3385 样例 2 手推：亲眼看 `cnt[1]` 冲到 `3`！")

    add_card(s, 64, 156, 520, 344, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 180, 464, 30, "样例 2（`n = 3, m = 3`）", size=21.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    c1, c2, c3 = (176, 316), (468, 260), (416, 408)
    _draw_dir_edge(s, c1[0], c1[1], c2[0], c2[1], r1=24, r2=24, color=T.PRIMARY, width_px=3.2)
    _draw_dir_edge(s, c2[0], c2[1], c3[0], c3[1], r1=24, r2=24, color=T.PRIMARY, width_px=3.2)
    _draw_dir_edge(s, c3[0], c3[1], c1[0], c1[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=4.0)
    _draw_weight_label(s, 322, 264, "+3", tone="sky", w=46, h=28, size=16.5)
    _draw_weight_label(s, 466, 336, "+4", tone="sky", w=46, h=28, size=16.5)
    _draw_weight_label(s, 282, 384, "-8", tone="pink", w=48, h=28, size=16.5)
    _draw_node(s, c1[0], c1[1], "1", r=24, tone="sky", size=20)
    _draw_node(s, c2[0], c2[1], "2", r=24, tone="mint", size=20)
    _draw_node(s, c3[0], c3[1], "3", r=24, tone="pink", size=20)
    add_text(s, 92, 446, 464, 34, "环总权 `3 + 4 + (-8) = -1 < 0`！", size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 610, 156, 606, 344,
        headers=["出队", "松弛边", "更新 `dis`", "`cnt[v]`", "判负环?"],
        rows=[
            ["`1`", "`1 → 2`", "`dis[2] = 3`", "`1`", "否"],
            ["`2`", "`2 → 3`", "`dis[3] = 7`", "`2`", "否"],
            ["`3`", "`3 → 1`", "`dis[1] = -1`", "**`3`**", "**`3≥3` YES!**"],
        ],
        col_widths=[76, 114, 168, 96, 152],
        header_size=18.2, cell_size=17.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "amber", "pink"],
    )

    add_callout(s, 64, 530, 1152, 110, "对比样例 1（`1→2(2), 1→3(4), 2→3(1), 3→1(-3)`）：\n环 `1→2→3→1` 权和 `2 + 1 - 3 = 0`，`dis[1] = 0` 不满足严格 `<`，故不更新、直接输出 **`NO`**！", tone="mint", size=20)
    _ftr(s, 42)


def slide_43_p3385_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 代码 (1/6)", "P3385 完整代码：全局数组与边结构体")

    add_code_box(
        s, 64, 148, 700, P3385_CODE[:14],
        title="p3385.cpp (1/6)", hl_lines=[5, 11, 12, 13, 14],
        size_px=18.0, line_h_px=28.8, head_h=36, pad_y=12, title_size=16,
    )
    _add_dual_cards(
        s, 790, 148, 426, 487.2, 20,
        ("1", "三个核心辅助数组", [
            "`dis[]`：起点 `1` 到各点最短距。",
            "`cnt[]`：当前最短路经过的**边数**。",
            "`inQ[]`：该点此刻是否在队列中。",
        ], "sky"),
        ("2", "为何开 `Maxn = 2005`？", [
            "题目 `n ≤ 2 × 10^{3}, m ≤ 3 × 10^{3}`。",
            "邻接表 `g[]` 存边，记得多测 **`clear()`**！",
            "`ll` + `INF = 4e18` 稳防负权溢出。",
        ], "mint"),
        bullet_size=19.0,
    )
    _ftr(s, 43)


def slide_44_p3385_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 代码 (2/6)", "P3385 完整代码：`spfa()` 重置与起点入队")

    add_code_box(
        s, 64, 146, 700, P3385_CODE[14:26],
        title="p3385.cpp (2/6)", hl_lines=[5, 6, 7, 10, 11, 12],
        size_px=18.0, line_h_px=26.5, head_h=36, pad_y=12, title_size=16, start_ln=15,
    )
    add_card(s, 64, 540, 700, 104, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 92, 554, 644, 76, "第 24–26 行**只入队顶点 `1`**，因为本题只问“从 1 出发可达的负环”！\n若改成“全图任意负环”，就在循环里把 `1..n` 全部设 `0` 并 `push`。", size=18.6, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    _add_dual_cards(
        s, 790, 148, 426, 494, 20,
        ("1", "多测必须全部重置", [
            "`dis[i] = INF`",
            "`cnt[i] = 0`（最易漏清！）",
            "`inQ[i] = false`",
        ], "pink"),
        ("2", "普通队列 `queue<int>`", [
            "SPFA 不用优先队列！",
            "直接 `queue<int> q;` FIFO 即可。",
            "每次进队同时 `inQ[v] = true`。",
        ], "sky"),
        bullet_size=19.2,
    )
    _ftr(s, 44)


def slide_45_p3385_code_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 代码 (3/6)", "P3385 完整代码：出队松弛与判负环")

    add_code_box(
        s, 64, 146, 700, P3385_CODE[26:38],
        title="p3385.cpp (3/6)", hl_lines=[5, 7, 10, 11, 12],
        size_px=18.0, line_h_px=26.5, head_h=36, pad_y=12, title_size=16, start_ln=27,
    )
    add_card(s, 64, 540, 700, 104, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 554, 644, 76, "第 33 行必须是**严格小于 `<`**，这样 **0 权环**不会无限更新也不会误判 `YES`！\n第 37 行一旦 **`cnt[e.v] >= n`**，立即 `return true` 宣告发现负环。", size=18.6, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    _add_dual_cards(
        s, 790, 148, 426, 494, 20,
        ("1", "出队立刻 `inQ[u] = false`", [
            "点 `u` 离开队列后，将来若被负边再缩短，",
            "必须能**重新入队**扩散更新！",
        ], "amber"),
        ("2", "`cnt[e.v] = cnt[u] + 1`", [
            "每次松弛代表路径**多走 1 条边**。",
            "最多允许 `n - 1` 条边（无环）。",
            "达到 `n` 条边必有重复顶点 = 负环！",
        ], "mint"),
        bullet_size=19.2,
    )
    _ftr(s, 45)


def slide_46_p3385_code_4(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 代码 (4/6)", "P3385 完整代码：防重复入队与返回 `false`")

    add_code_box(
        s, 64, 148, 700, P3385_CODE[38:47],
        title="p3385.cpp (4/6)", hl_lines=[1, 3, 4, 8],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, title_size=16, start_ln=39,
    )
    add_card(s, 64, 512, 700, 130, tone="sky", radius=14, accent_top=T.PRIMARY)
    add_text(s, 92, 526, 644, 28, "`inQ[]` 的作用：同一个点在队列里**最多只待 1 份**", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 566, ["v 已在队中", "不重复 push", "用最新 dis[v]"],
        cell_w=192, cell_h=54, gap=18,
        tones=["amber", "pink", "mint"], size=18, center_in=(64, 700),
    )

    _add_dual_cards(
        s, 790, 148, 426, 494, 20,
        ("1", "即使不入队也更新了！", [
            "第 35–36 行已经刷新了 `dis[e.v]` 和 `cnt[e.v]`。",
            "等队里那份 `e.v` 弹出时，天然用的是最新值。",
        ], "sky"),
        ("2", "队列正常清空", [
            "说明所有可达最短路均已收敛，",
            "没有任何路径超过 `n - 1` 条边。",
            "安全 `return false`（无负环）！",
        ], "mint"),
        bullet_size=19.2,
    )
    _ftr(s, 46)


def slide_47_p3385_code_5(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 代码 (5/6)", "P3385 完整代码：`main()` 多测与清空邻接表")

    add_code_box(
        s, 64, 146, 700, P3385_CODE[47:59],
        title="p3385.cpp (5/6)", hl_lines=[5, 7, 11, 12],
        size_px=18.0, line_h_px=26.5, head_h=36, pad_y=12, title_size=16, start_ln=48,
    )
    add_card(s, 64, 540, 700, 104, tone="violet", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 554, 644, 76, "第 58–59 行每组测试都必须 **`g[i].clear()`**！\n漏清邻接表是 P3385 最常见的“样例全过、提交全 WA”Bug！", size=18.6, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    _add_dual_cards(
        s, 790, 148, 426, 494, 20,
        ("1", "多测清空清单", [
            "`g[1..n]`：`main()` 里 `clear()`。",
            "`dis[], cnt[], inQ[]`：`spfa()` 开头重置。",
            "`queue<int> q`：局部变量每次新建。",
        ], "amber"),
        ("2", "只清 `1..n` 就够", [
            "每组只需清理前 `n` 个点的邻接表。",
            "不要盲目 `memset` 整个 `2005`（慢）。",
        ], "sky"),
        bullet_size=19.2,
    )
    _ftr(s, 47)


def slide_48_p3385_code_6(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 3 代码 (6/6)", "P3385 完整代码：正双向负单向建边与输出")

    add_code_box(
        s, 64, 144, 700, P3385_CODE[59:],
        title="p3385.cpp (6/6)", hl_lines=[6, 7, 8, 10],
        size_px=18.0, line_h_px=26.5, head_h=36, pad_y=12, title_size=16, start_ln=60,
    )
    add_card(s, 64, 562, 700, 88, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 572, 644, 68, "自测 4 组全通过：0 权环 `NO` · `-1` 环 `YES`\n孤立负环 `NO` · 单负边 `1→2(-5)` 防误建双向 `NO`！", size=18.2, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    _add_dual_cards(
        s, 790, 144, 426, 506, 20,
        ("1", "第 65–67 行生死线", [
            "`g[u].push_back({v, w})` 必加。",
            "`if (w >= 0)` 才补 `v → u`！",
            "注意是 **`>= 0`**，`0` 权边也是双向的！",
        ], "pink"),
        ("2", "输出格式", [
            "有可达负环输出 **`YES`**，否则 **`NO`**。",
            "全大写 + `'\\n'` 换行。",
        ], "sky"),
        bullet_size=19.2,
    )
    _ftr(s, 48)


# =====================================================================
# 第 05 组：全景对比、避坑卡、拓展与总结（49–56）
# =====================================================================
def slide_49_compare_all(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 全景对比", "四大最短路算法一表通览：能力与死穴")

    add_table(
        s, 64, 158, 1152, 376,
        headers=["算法", "源点", "负权?", "判负环?", "时间复杂度", "死穴 / 提示"],
        rows=[
            ["**Floyd**", "全源", "可", "`dis[i][i]<0`", "`O(n^{3})`", "`n ≤ 400`；`k` 最外层"],
            ["朴素 Dijkstra", "单源", "**否**", "否", "`O(n^{2})`", "稠密图好用；怕负权"],
            ["**堆优化 Dijkstra**", "单源", "**否**", "否", "`O(m log n)`", "非负权首选；惰性删除"],
            ["Bellman-Ford", "单源", "可", "第 `n` 轮", "`O(nm)`", "适合边数限制最短路"],
            ["**SPFA**", "单源", "可", "**首选**", "最坏 `O(nm)`", "正权图易被卡 TLE"],
        ],
        col_widths=[206, 98, 96, 178, 192, 382],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", None, "pink"],
    )

    add_callout(s, 64, 560, 1152, 82, "记忆一句话：**全源小图 Floyd；非负稀疏堆优化 Dijkstra；有负权或判负环上 SPFA；限边数 `k` 用 Bellman-Ford！**", tone="violet", size=20)
    _ftr(s, 49)


def slide_50_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑清单 (1/2)", "常见避坑卡：溢出、优先队列与重边")

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "`INF + w` 溢出变成负数",
        "把 `INF` 设为 `INT_MAX`\n或未判 `dis[u] < INF`",
        "`INT_MAX + 5` 变负\n误把不可达点当更短",
        "`ll` 配 `4e18`；`int` 配\n`0x3f3f3f3f` + 判 `< INF`",
        "无穷别用极值\n相加先防溢出",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "优先队列大小根堆写反",
        "忘记 STL 默认是大根堆\n`operator<` 照常写 `<`",
        "先弹出最大 `dis` 点\n复杂度爆炸且答案 WA",
        "`return d > o.d;`\n或 `greater<pair<ll,int>>`",
        "小根堆写大于\n别忘了惰性删",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "重边直接赋值与自环漏清",
        "邻接矩阵读边直接写\n`dis[u][v] = w;`",
        "先读短边 `2` 后读长边\n`10` 直接把 `2` 覆盖",
        "`dis[i][i] = 0;` 后\n`dis[u][v] = min(..., w)`",
        "矩阵必取 min\n对角线先归零",
        tone="sky",
    )
    _ftr(s, 50)


def slide_51_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑清单 (2/2)", "常见避坑卡：多测清空、负权误用与 `k`")

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "P3385 多组测试忘清空",
        "只清 `dis[]` 和 `inQ[]`\n漏清 `g[i]` 或 `cnt[]`",
        "上一组旧边残留污染\n样例通过提交全 WA",
        "`g[i].clear();` 加\n重置 `dis/cnt/inQ`",
        "多测进门先清\n边表计数全归",
        tone="violet",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "有负权边硬套 Dijkstra",
        "没看清题面 `w` 可为负\n照搬堆优化模板",
        "`1→2(2),1→3(5),3→2(-4)`\n下游 `dis[4]` 错成 `3`",
        "只要可能出现 `w < 0`\n改用 SPFA / BF",
        "非负才用迪杰\n见负立刻换车",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "Floyd `k` 内层 / `0` 环误判",
        "`i, j, k` 写反顺序\n或 SPFA 写成 `<=`",
        "3 跳链错成 `INF`\n0 权环误报 `YES`",
        "`k` 放最外层循环\nSPFA 严格写 `<`",
        "中转 k 站外头\n零环不算负环",
        tone="amber",
    )
    _ftr(s, 51)


def slide_52_extra_k_edges(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 进阶拓展", "两个高频变种：限边数最短路 & 全图负环")

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 92, 178, 504, "1", "最多走 `k` 条边的最短路", tone="violet", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 92, 232, 504,
        [
            "for (int r = 1; r <= k; r++)",
            "{",
            "    for (int i = 1; i <= n; i++)",
            "        bak[i] = dis[i];",
            "    for (Edge x : e)",
            "        if (bak[x.u] < INF &&",
            "            bak[x.u] + x.w < dis[x.v])",
            "            dis[x.v] = bak[x.u] + x.w;",
            "}",
        ],
        title="bf_k_edges.cpp", hl_lines=[1, 4, 6, 8],
        size_px=17.5, line_h_px=24.8, head_h=34, pad_y=10, title_size=15.5,
    )
    add_text(s, 92, 512, 504, 34, "必用 `bak[]` 备份上一轮，**防止同一轮串联多跳**！", size=18.2, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 684, 178, 504, "2", "判断“全图任意位置”负环", tone="pink", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 684, 240, 504, 224, [
        "题目不再限定“从 `1` 号点出发可达”。",
        "**等价技巧**：虚拟一个超级源点 `0`，向 `1..n` 各连一条边权为 `0` 的边。",
        "**更省事写法**：初始化时把 `1..n` 全部\n设 `dis[i] = 0`、`inQ[i] = true` 并入队！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.32)
    add_rect(s, 684, 480, 504, 62, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=10)
    add_text(s, 696, 484, 480, 54, "注意：虚拟源点版同样判 **`cnt[v] >= n`**\n（表示路径已走满 `n` 条原图边）！", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.2)

    add_callout(s, 64, 586, 1152, 60, "这两个小技巧在洛谷 **AcWing 853 / P1993 差分约束** 里几乎天天见！", tone="sky", size=20)
    _ftr(s, 52)


def slide_53_extra_path_restore(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 进阶拓展", "不仅要距离，还要具体路线？用 `pre[]` 还原！")

    add_code_box(
        s, 64, 156, 700,
        [
            "// 松弛成功时多记一行“我是从 u 过来的”",
            "if (dis[u] + e.w < dis[e.v])",
            "{",
            "    dis[e.v] = dis[u] + e.w;",
            "    pre[e.v] = u;",
            "    q.push({e.v, dis[e.v]});",
            "}",
            "// 跑完后从终点 t 倒着追回起点 s (pre[s] = 0)",
            "vector<int> path;",
            "for (int x = t; x != 0; x = pre[x])",
            "    path.push_back(x);",
            "reverse(path.begin(), path.end());",
        ],
        title="path_restore.cpp", hl_lines=[5, 10, 12],
        size_px=17.5, line_h_px=28.0, head_h=36, pad_y=12, title_size=16,
    )

    add_card(s, 64, 560, 700, 82, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 574, 644, 54, "例：`pre = [0, 0, 1, 2, 3]`，`t = 4` → 倒追得 `[4, 3, 2, 1]` → 翻转得 **`1 → 2 → 3 → 4`**！", size=18.8, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    _add_dual_cards(
        s, 790, 156, 426, 486, 20,
        ("1", "只需要多开一个数组", [
            "`pre[s] = 0` 作为终止哨兵。",
            "刷新 `dis[v]` 时同步记 `pre[v] = u`。",
            "Dijkstra / BF / SPFA 全部通用！",
        ], "sky"),
        ("2", "Floyd 怎么记路径？", [
            "开 `mid[i][j] = k`（或 `nxt[i][j]`）。",
            "每次用 `k` 更新 `(i, j)` 时记录中转点。",
            "查询时递归打印 `i..k` 与 `k..j` 即可。",
        ], "violet"),
        bullet_size=19.2,
    )
    _ftr(s, 53)


def slide_54_summary_flow(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 总结回顾", "考场最短路 3 步决策流程图")

    add_flow_node(s, 64, 178, 250, 96, "拿到最短路题", "明确源点、边权、n 与 m", tone="sky", title_size=21, sub_size=16.5)
    add_arrow(s, 322, 226, 378, 226, color=T.PRIMARY, width_px=3.2)

    add_flow_node(s, 386, 178, 260, 96, "全源且 n ≤ 400?", "是 → Floyd O(n^{3})", tone="violet", title_size=20.5, sub_size=16.5)
    add_arrow(s, 654, 226, 710, 226, color=T.PRIMARY, width_px=3.2)
    add_text(s, 658, 194, 48, 26, "否", size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 718, 178, 232, 96, "有负权/判负环?", "是 → SPFA / BF", tone="pink", title_size=20, sub_size=16.5)
    add_arrow(s, 958, 226, 1004, 226, color=T.PRIMARY, width_px=3.2)
    add_text(s, 958, 194, 44, 26, "否", size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 1012, 178, 204, 96, "边权非负！", "堆优化 Dijkstra", tone="mint", title_size=20, sub_size=16.5)

    # 下方三大模板速记卡
    cards = [
        ("1", "Floyd 全源", "sky", [
            "`k → i → j` 三重循环",
            "`dis[i][k] < INF && dis[k][j] < INF`",
            "无向重边 `min` + 对角线 `0`",
        ]),
        ("2", "Dijkstra 堆优化", "mint", [
            "`ll dis[]` + `INF = 4e18`",
            "`operator<` 返回 `d > o.d`",
            "`if (cur.d > dis[u]) continue;`",
        ]),
        ("3", "SPFA 判负环", "pink", [
            "普通队列 + `inQ[]` 出队清零",
            "`cnt[v] = cnt[u] + 1 >= n`",
            "P3385：正双向负单向 + 多测清空",
        ]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        x = 64 + i * 394
        add_card(s, x, 314, 364, 236, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 338, 320, num, title, tone=tone, r=18, num_size=16, title_size=22)
        add_bullets(s, x + 22, 396, 320, 140, items, size=18.2, bullet_color=T.TONES[tone]["strong"], space_after=10, line_spacing=1.28)

    add_callout(s, 64, 574, 1152, 72, "所有最短路的灵魂都是同一句：**三角不等式松弛 `dis[v] = min(dis[v], dis[u] + w)`！**", tone="mint", size=21)
    _ftr(s, 54)


def slide_55_extra_verify(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 课堂自测清单", "合上课件前，你能独立回答这 5 个灵魂拷问吗？")

    questions = [
        ("1", "Floyd 为什么不能写 `i, j, k`？", "举例：`1 → 4 → 3 → 2`，算出 `(1,2)` 时 `dis[1][3]` 仍为 `INF`。", "sky"),
        ("2", "Dijkstra 为什么怕负权边？", "锁定 `u` 依赖“后续边权 `≥ 0` 不会更短”，负边打破单调性。", "pink"),
        ("3", "优先队列为什么写 `d > o.d`？", "STL 默认是大根堆，反写大于号才能把最小距离放堆顶。", "amber"),
        ("4", "Bellman-Ford 为何只需 `n-1` 轮？", "无负环最短路是简单路径，至多 `n-1` 条边，第 `n` 轮仍更新即有负环。", "violet"),
        ("5", "P3385 为什么只入队 `1` 号点？", "题意只判从 `1` 出发可达的负环，不连通负环应输出 `NO`。", "mint"),
    ]
    for i, (num, q, a, tone) in enumerate(questions):
        y = 152 + i * 96
        add_card(s, 64, y, 1152, 82, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 86, y + 20, 420, num, q, tone=tone, r=17, num_size=16, title_size=20.5)
        add_rect(s, 516, y + 14, 680, 54, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, 532, y + 16, 648, 50, a, size=18.2, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.2)
    _ftr(s, 55)


def slide_56_practice_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 课后练习", "第 22 讲必刷题单 & 下一讲预告")

    add_table(
        s, 64, 160, 1152, 344,
        headers=["题号", "题目名称", "推荐算法", "核心练习点"],
        rows=[
            ["B3647", "【模板】Floyd", "Floyd", "`k` 最外层 + 无向重边取 `min`"],
            ["P4779", "【模板】单源最短路径（标准版）", "堆优化 Dijkstra", "`ll` + `INF=4e18` + 小根堆惰性删除"],
            ["P3385", "【模板】负环", "SPFA 判负环", "正双向负单向 + 只入队 1 + 多测清空"],
            ["P1144", "最短路计数", "BFS / Dijkstra", "松弛相等时累加最短路方案数"],
            ["P1462", "通往奥格瑞玛的道路", "二分答案 + Dijkstra", "二分点权上限 + 校验连通最短路"],
        ],
        col_widths=[120, 340, 232, 460],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "pink", None, "violet"],
    )

    add_callout(
        s, 64, 536, 1152, 108,
        "通关标准：**不看资料独立默写 B3647、P4779、P3385 三个模板并通过评测！**\n下一讲：继续深化图论与进阶算法（最小生成树 / 拓扑排序 / 综合建模）。",
        tone="mint", size=20.5,
    )
    _ftr(s, 56)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_classify,
        slide_04_relax_geometry,
        slide_05_relax_code,
        slide_06_select_table,
        slide_07_floyd_state,
        slide_08_floyd_rolling,
        slide_09_floyd_core,
        slide_10_floyd_wrong_k,
        slide_11_floyd_k_outer_trace,
        slide_12_floyd_init,
        slide_13_b3647_intro,
        slide_14_b3647_code_1,
        slide_15_b3647_code_2,
        slide_16_b3647_matrix,
        slide_17_dijkstra_idea,
        slide_18_dijkstra_proof,
        slide_19_dijkstra_neg_example,
        slide_20_dijkstra_naive,
        slide_21_heap_idea,
        slide_22_min_heap_syntax,
        slide_23_lazy_delete,
        slide_24_dijkstra_trace_1,
        slide_25_dijkstra_trace_2,
        slide_26_p4779_intro,
        slide_27_p4779_code_1,
        slide_28_p4779_code_2,
        slide_29_p4779_code_3,
        slide_30_p4779_code_4,
        slide_31_p4779_code_5,
        slide_32_p4779_sample,
        slide_33_bf_proof,
        slide_34_bf_neg_cycle,
        slide_35_bf_code,
        slide_36_bf_trace,
        slide_37_spfa_idea,
        slide_38_spfa_cnt,
        slide_39_spfa_warning,
        slide_40_p3385_traps,
        slide_41_p3385_reach_compare,
        slide_42_p3385_sample2_trace,
        slide_43_p3385_code_1,
        slide_44_p3385_code_2,
        slide_45_p3385_code_3,
        slide_46_p3385_code_4,
        slide_47_p3385_code_5,
        slide_48_p3385_code_6,
        slide_49_compare_all,
        slide_50_pitfalls_1,
        slide_51_pitfalls_2,
        slide_52_extra_k_edges,
        slide_53_extra_path_restore,
        slide_54_summary_flow,
        slide_55_extra_verify,
        slide_56_practice_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
