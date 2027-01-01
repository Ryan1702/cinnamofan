"""生成第 21 讲 PPTX：拓扑排序与最小生成树（CinnamoFan 天空浅蓝白，48 页课堂投影大字版）."""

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
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 48
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 21 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "21-拓扑排序与最小生成树.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（严格 Allman 大括号、4 空格缩进、函数间不空行）
# 已全部通过 g++-15 -std=c++17 -O2 -Wall -Wextra -Werror 独立编译与测试
# =====================================================================
B3644_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "using namespace std;",
    "vector<int> g[Maxn + 5];",
    "int deg[Maxn + 5], ans[Maxn + 5];",
    "int main()",
    "{",
    "    int n, x, cnt = 0;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        while (cin >> x && x != 0)",
    "        {",
    "            g[i].push_back(x);",
    "            deg[x]++;",
    "        }",
    "    }",
    "    queue<int> q;",
    "    for (int i = 1; i <= n; i++)",
    "        if (deg[i] == 0)",
    "            q.push(i);",
    "    while (!q.empty())",
    "    {",
    "        int u = q.front();",
    "        q.pop();",
    "        ans[++cnt] = u;",
    "        for (int i = 0; i < (int)g[u].size(); i++)",
    "        {",
    "            int v = g[u][i];",
    "            deg[v]--;",
    "            if (deg[v] == 0)",
    "                q.push(v);",
    "        }",
    "    }",
    "    for (int i = 1; i <= cnt; i++)",
    "        cout << ans[i] << (i == cnt ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

LEX_TOPO_CORE = [
    "priority_queue<int, vector<int>, greater<int>> pq;",
    "for (int i = 1; i <= n; i++)",
    "    if (deg[i] == 0)",
    "        pq.push(i);",
    "while (!pq.empty())",
    "{",
    "    int u = pq.top();",
    "    pq.pop();",
    "    ans[++cnt] = u;",
    "    for (int v : g[u])",
    "    {",
    "        deg[v]--;",
    "        if (deg[v] == 0)",
    "            pq.push(v);",
    "    }",
    "}",
]

DAG_DP_CORE = [
    "queue<int> q;",
    "for (int i = 1; i <= n; i++)",
    "    if (deg[i] == 0)",
    "    {",
    "        f[i] = len[i];",
    "        q.push(i);",
    "    }",
    "int best = 0;",
    "while (!q.empty())",
    "{",
    "    int u = q.front();",
    "    q.pop();",
    "    best = max(best, f[u]);",
    "    for (int v : g[u])",
    "    {",
    "        f[v] = max(f[v], f[u] + len[v]);",
    "        if (--deg[v] == 0) q.push(v);",
    "    }",
    "}",
]

P3366_KRUSKAL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5000",
    "#define Maxm 200000",
    "using namespace std;",
    "typedef long long ll;",
    "struct Edge",
    "{",
    "    int u, v, w;",
    "    bool operator<(const Edge &o) const",
    "    {",
    "        return w < o.w;",
    "    }",
    "};",
    "Edge e[Maxm + 5];",
    "int fa[Maxn + 5];",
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
    "        cin >> e[i].u >> e[i].v >> e[i].w;",
    "    sort(e + 1, e + m + 1);",
    "    for (int i = 1; i <= n; i++)",
    "        fa[i] = i;",
    "    int cnt = 0;",
    "    ll ans = 0;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int fx = Find(e[i].u);",
    "        int fy = Find(e[i].v);",
    "        if (fx != fy)",
    "        {",
    "            fa[fx] = fy;",
    "            ans += e[i].w;",
    "            cnt++;",
    "            if (cnt == n - 1)",
    "                break;",
    "        }",
    "    }",
    "    if (cnt < n - 1)",
    "        cout << \"orz\\n\";",
    "    else",
    "        cout << ans << '\\n';",
    "    return 0;",
    "}",
]

PRIM_NAIVE_INIT = [
    "int g[Maxn + 5][Maxn + 5], dis[Maxn + 5];",
    "bool vis[Maxn + 5];",
    "int n, m;",
    "cin >> n >> m;",
    "for (int i = 1; i <= n; i++)",
    "{",
    "    dis[i] = INF;",
    "    for (int j = 1; j <= n; j++)",
    "        g[i][j] = (i == j ? 0 : INF);",
    "}",
    "for (int i = 1; i <= m; i++)",
    "{",
    "    int u, v, w;",
    "    cin >> u >> v >> w;",
    "    g[u][v] = min(g[u][v], w);",
    "    g[v][u] = min(g[v][u], w);",
    "}",
]

PRIM_NAIVE_LOOP = [
    "dis[1] = 0;",
    "ll ans = 0;",
    "for (int i = 1; i <= n; i++)",
    "{",
    "    int u = -1;",
    "    for (int j = 1; j <= n; j++)",
    "        if (!vis[j] && (u == -1 || dis[j] < dis[u]))",
    "            u = j;",
    "    if (dis[u] == INF)",
    "    {",
    "        cout << \"orz\\n\";",
    "        return 0;",
    "    }",
    "    vis[u] = true;",
    "    ans += dis[u];",
    "    for (int v = 1; v <= n; v++)",
    "        if (!vis[v] && g[u][v] < dis[v])",
    "            dis[v] = g[u][v];",
    "}",
]

P3366_PRIM_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5000",
    "#define INF 0x3f3f3f3f",
    "using namespace std;",
    "typedef long long ll;",
    "struct Edge",
    "{",
    "    int v, w;",
    "};",
    "struct Node",
    "{",
    "    int u, d;",
    "    bool operator<(const Node &o) const",
    "    {",
    "        return d > o.d;",
    "    }",
    "};",
    "vector<Edge> g[Maxn + 5];",
    "int dis[Maxn + 5];",
    "bool vis[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= m; i++)",
    "    {",
    "        int u, v, w;",
    "        cin >> u >> v >> w;",
    "        g[u].push_back({v, w});",
    "        g[v].push_back({u, w});",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "        dis[i] = INF;",
    "    dis[1] = 0;",
    "    priority_queue<Node> q;",
    "    q.push({1, 0});",
    "    int cnt = 0;",
    "    ll ans = 0;",
    "    while (!q.empty() && cnt < n)",
    "    {",
    "        Node cur = q.top();",
    "        q.pop();",
    "        int u = cur.u;",
    "        if (vis[u])",
    "            continue;",
    "        vis[u] = true;",
    "        ans += cur.d;",
    "        cnt++;",
    "        for (Edge ed : g[u])",
    "            if (!vis[ed.v] && ed.w < dis[ed.v])",
    "            {",
    "                dis[ed.v] = ed.w;",
    "                q.push({ed.v, ed.w});",
    "            }",
    "    }",
    "    if (cnt < n)",
    "        cout << \"orz\\n\";",
    "    else",
    "        cout << ans << '\\n';",
    "    return 0;",
    "}",
]


# =====================================================================
# 共享绘图与布局工具函数
# =====================================================================
def _hdr(slide, kicker, title):
    add_header(slide, kicker, title, kicker_size=18, title_size=38)


def _ftr(slide, page_no):
    add_footer(slide, page_no, TOTAL, LABEL, size=15)


def _draw_node(slide, cx, cy, label, r=24, tone="sky", size=19, border_w=2.4):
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


def _draw_weight_label(slide, mx, my, text, tone="white", w=36, h=26, size=16.5):
    tn = T.TONES[tone]
    add_rect(slide, mx - w / 2, my - h / 2, w, h, fill=tn["fill"], border=tn["strong"], border_w=1.2, radius=7)
    add_text(
        slide, mx - w / 2, my - h / 2, w, h, str(text),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=18.5):
    """代码页右侧上下堆叠双卡片：消除右下空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 12, w - 36, num, title, tone=tone, r=18, num_size=16.5, title_size=22.5)
        add_bullets(
            slide, x + 22, cy + 60, w - 40, h1 - 70, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=5, line_spacing=1.24,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, reason, counter, right, motto, tone="pink"):
    """结构化四栏避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 14, w - 44, num, title, tone=tone, r=19, num_size=17, title_size=23)

    band_y = y + 66
    band_h = h - 82
    specs = [
        ("错因", reason, "slate", 268),
        ("反例", counter, "pink", 268),
        ("正确写法", right, "mint", 312),
        ("口诀", motto, "amber", 224),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=12)
        add_rect(slide, cx, band_y, bw, 34, fill=tn["border"], border=None, radius=10)
        add_rect(slide, cx, band_y + 20, bw, 14, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 34, label,
            size=17.5, color=tn["text"], bold=True,
            valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 12, band_y + 38, bw - 24, band_h - 46, body,
            size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE,
            align=PP_ALIGN.CENTER, line_spacing=1.28, code_color=tn["text"],
        )
        cx += bw + gap


def _draw_dag5_state(slide, x, y, w, h, title, node_tones, edge_tones, deg_vals, deg_tones, queue_str, ans_str, note_str, note_tone="sky"):
    """绘制 5 点 DAG 演化帧（左侧 DAG 图，右侧状态三栏）."""
    add_card(slide, x, y, w, h, tone="white", radius=18, accent_top=T.PRIMARY)
    add_text(slide, x + 28, y + 18, w - 56, 34, title, size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)

    # DAG coordinates inside left area
    pts = {
        1: (x + 110, y + 208),
        2: (x + 266, y + 126),
        3: (x + 266, y + 290),
        4: (x + 432, y + 208),
        5: (x + 586, y + 208),
    }
    edges = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]
    for u, v in edges:
        et = edge_tones.get((u, v), "sky")
        col = T.LINE if et == "done" else (T.TONES["amber"]["strong"] if et == "hot" else T.PRIMARY)
        wpx = 2.0 if et == "done" else (3.6 if et == "hot" else 2.6)
        _draw_dir_edge(slide, pts[u][0], pts[u][1], pts[v][0], pts[v][1], r1=26, r2=26, color=col, width_px=wpx)
    for i in range(1, 6):
        _draw_node(slide, pts[i][0], pts[i][1], str(i), r=26, tone=node_tones[i], size=20)

    # Vertical divider
    add_line(slide, x + 654, y + 66, x + 654, y + h - 102, color=T.LINE, width_px=1.6)

    # Right state panel
    rx = x + 680
    rw = w - 708
    add_text(slide, rx, y + 68, rw, 28, "当前入度数组 `deg[1..5]`", size=19.5, color=T.TEXT, bold=True)
    add_array_strip(
        slide, rx, y + 128, deg_vals,
        cell_w=78, cell_h=52, gap=10,
        indices=["1", "2", "3", "4", "5"],
        tones=deg_tones, size=21, index_size=16,
    )

    add_rect(slide, rx, y + 204, rw, 56, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=10)
    add_text(slide, rx + 16, y + 204, rw - 32, 56, f"队列 `q`：{queue_str}", size=20, color=T.TONES["sky"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["sky"]["text"])

    add_rect(slide, rx, y + 276, rw, 56, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=10)
    add_text(slide, rx + 16, y + 276, rw - 32, 56, f"已输出 `ans`：{ans_str}", size=20, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["mint"]["text"])

    add_callout(slide, x + 24, y + h - 86, w - 48, 64, note_str, tone=note_tone, size=20)


def _draw_mst5_graph(slide, ox, oy, node_tones, edge_states):
    """在指定偏移 (ox, oy) 绘制 5 点 7 边无向带权图."""
    pts = {
        1: (ox + 72, oy + 76),
        2: (ox + 236, oy + 52),
        3: (ox + 392, oy + 114),
        4: (ox + 126, oy + 236),
        5: (ox + 320, oy + 250),
    }
    edges = [
        (1, 4, "5", (ox + 74, oy + 158)),
        (2, 5, "6", (ox + 286, oy + 160)),
        (4, 5, "7", (ox + 224, oy + 256)),
        (1, 2, "2", (ox + 154, oy + 48)),
        (2, 3, "1", (ox + 318, oy + 66)),
        (2, 4, "3", (ox + 166, oy + 148)),
        (3, 5, "4", (ox + 366, oy + 188)),
    ]
    # Draw inactive/skip first, then active/selected on top
    order = {"skip": 0, "idle": 1, "hot": 2, "pick": 3}
    for u, v, wtxt, lp in sorted(edges, key=lambda e: order.get(edge_states.get((e[0], e[1]), "idle"), 1)):
        st = edge_states.get((u, v), "idle")
        if st == "pick":
            add_line(slide, pts[u][0], pts[u][1], pts[v][0], pts[v][1], color=T.TONES["mint"]["strong"], width_px=4.8)
            wtone = "mint"
        elif st == "hot":
            add_line(slide, pts[u][0], pts[u][1], pts[v][0], pts[v][1], color=T.TONES["amber"]["strong"], width_px=4.6)
            wtone = "amber"
        elif st == "skip":
            add_line(slide, pts[u][0], pts[u][1], pts[v][0], pts[v][1], color=T.TONES["pink"]["strong"], width_px=2.6, dash=True)
            wtone = "pink"
        else:
            add_line(slide, pts[u][0], pts[u][1], pts[v][0], pts[v][1], color=T.TEXT_MUTED, width_px=2.2)
            wtone = "slate"
        _draw_weight_label(slide, lp[0], lp[1], wtxt, tone=wtone, w=34, h=26, size=16.5)

    for i in range(1, 6):
        _draw_node(slide, pts[i][0], pts[i][1], str(i), r=23, tone=node_tones.get(i, "sky"), size=19)


# =====================================================================
# S01 - S02: 封面与学习地图
# =====================================================================
def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 21 讲", tone="sky", size=17)

    add_text(s, 72, 204, 640, 146, "拓扑排序与\n最小生成树", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 368, 630, 36, "Topological Sort & Minimum Spanning Tree", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 420, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 446, 620, 72,
        "把有向依赖排成合法的先后顺序，\n并用最少总边权把无向图连成一棵树！",
        size=21, color=T.TEXT_SUB, line_spacing=1.45,
    )

    add_chip(s, 72, 540, 168, 42, "DAG 与 Kahn", tone="sky", size=16.5)
    add_chip(s, 254, 540, 178, 42, "Kruskal + DSU", tone="mint", size=16.5)
    add_chip(s, 446, 540, 164, 42, "Prim 双版本", tone="violet", size=16.5)
    add_text(s, 72, 642, 620, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 742, 128, 474, 476, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 156, 410, 30, "本讲两大核心图论模型", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # Mini DAG preview
    add_rect(s, 776, 198, 406, 118, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.2, radius=14)
    add_text(s, 792, 206, 374, 24, "有向无环图 DAG：先做前驱，再做后继", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    q1, q2, q3, q4 = (828, 272), (938, 252), (1020, 286), (1130, 266)
    _draw_dir_edge(s, q1[0], q1[1], q2[0], q2[1], r1=19, r2=19, color=T.PRIMARY, width_px=2.4)
    _draw_dir_edge(s, q1[0], q1[1], q3[0], q3[1], r1=19, r2=19, color=T.PRIMARY, width_px=2.4)
    _draw_dir_edge(s, q2[0], q2[1], q4[0], q4[1], r1=19, r2=19, color=T.PRIMARY, width_px=2.4)
    _draw_dir_edge(s, q3[0], q3[1], q4[0], q4[1], r1=19, r2=19, color=T.PRIMARY, width_px=2.4)
    for p, lb, tn in [(q1, "1", "mint"), (q2, "2", "sky"), (q3, "3", "sky"), (q4, "4", "violet")]:
        _draw_node(s, p[0], p[1], lb, r=19, tone=tn, size=16.5)

    # Mini MST preview
    add_rect(s, 776, 330, 406, 146, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=14)
    add_text(s, 792, 338, 374, 24, "最小生成树 MST：n 个点选 n - 1 条最轻边", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    p1, p2, p3, p4 = (836, 400), (968, 384), (916, 452), (1116, 424)
    add_line(s, p1[0], p1[1], p3[0], p3[1], color=T.TEXT_MUTED, width_px=2.0, dash=True)
    add_line(s, p2[0], p2[1], p4[0], p4[1], color=T.TEXT_MUTED, width_px=2.0, dash=True)
    add_line(s, p1[0], p1[1], p2[0], p2[1], color=T.TONES["mint"]["strong"], width_px=4.2)
    add_line(s, p2[0], p2[1], p3[0], p3[1], color=T.TONES["mint"]["strong"], width_px=4.2)
    add_line(s, p3[0], p3[1], p4[0], p4[1], color=T.TONES["mint"]["strong"], width_px=4.2)
    _draw_weight_label(s, 902, 386, "2", tone="mint", w=30, h=22, size=16)
    _draw_weight_label(s, 954, 422, "1", tone="mint", w=30, h=22, size=16)
    _draw_weight_label(s, 1020, 444, "3", tone="mint", w=30, h=22, size=16)
    for p, lb in [(p1, "1"), (p2, "2"), (p3, "3"), (p4, "4")]:
        _draw_node(s, p[0], p[1], lb, r=19, tone="sky", size=16.5)

    add_rect(s, 776, 492, 406, 86, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.2, radius=14)
    add_text(
        s, 788, 496, 382, 78,
        "Kahn: `cnt < n`  ·  MST: `cnt < n - 1`\n配套模板：洛谷 B3644 · 洛谷 P3366 双解 AC",
        size=16, color=T.TONES["violet"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握哪些核心本领？")

    cards = [
        ("01", "DAG 与拓扑排序", "理解有向无环图与合法顺序，\n把课程先修、家谱和任务排成直线。", "sky", 64, 156),
        ("02", "Kahn 算法与判环", "手推入度数组与队列演化，\n掌握 `cnt < n` 判环、小根堆和 DAG DP。", "violet", 656, 156),
        ("03", "MST 与切分定理", "理解生成树 `n - 1` 条边性质，\n用交换反证看懂贪心选最轻边的正确性。", "mint", 64, 348),
        ("04", "Kruskal & Prim 双模板", "稀疏图用 Kruskal + 并查集 `Find`，\n稠密图用朴素 `O(n^{2})` 或堆优化 Prim。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 168, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 508, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 80, 456, 72, desc, size=20, color=T.TEXT_SUB, line_spacing=1.38)

    add_callout(
        s, 64, 548, 1152, 86,
        "前情衔接：本讲直接复用第 14 讲的**并查集 `Find(x)`**、第 18 讲的**队列 BFS**，\n以及第 20 讲的**邻接表建图**！",
        tone="sky", size=20.5,
    )
    _ftr(s, 2)


# =====================================================================
# S03 - S05: DAG 与拓扑排序概念
# =====================================================================
def slide_03_modeling(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 依赖建模", "生活中处处都是“有向依赖关系”")

    # Top diagram card showing course dependency DAG
    add_card(s, 64, 150, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 170, 1088, 30, "示例：算法课程先修关系图（箭头表示“必须先学”）", size=22, color=T.PRIMARY_DARK, bold=True)
    n1, n2, n3, n4, n5 = (196, 286), (434, 240), (434, 332), (696, 286), (964, 286)
    _draw_dir_edge(s, n1[0], n1[1], n2[0], n2[1], r1=34, r2=34, color=T.PRIMARY, width_px=2.8)
    _draw_dir_edge(s, n1[0], n1[1], n3[0], n3[1], r1=34, r2=34, color=T.PRIMARY, width_px=2.8)
    _draw_dir_edge(s, n2[0], n2[1], n4[0], n4[1], r1=34, r2=34, color=T.PRIMARY, width_px=2.8)
    _draw_dir_edge(s, n3[0], n3[1], n4[0], n4[1], r1=34, r2=34, color=T.PRIMARY, width_px=2.8)
    _draw_dir_edge(s, n4[0], n4[1], n5[0], n5[1], r1=34, r2=34, color=T.TONES["mint"]["strong"], width_px=2.8)
    for p, lb, tn in [(n1, "语法", "mint"), (n2, "数组", "sky"), (n3, "递归", "sky"), (n4, "图论", "violet"), (n5, "MST", "amber")]:
        _draw_node(s, p[0], p[1], lb, r=34, tone=tn, size=18)
    add_text(s, 1036, 240, 158, 92, "合法顺序：\n语法 → 数组\n→ 递归 → 图论\n→ MST", size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # Bottom 3 scenario cards
    scenarios = [
        ("1", "课程先修", "高阶课程依赖基础课，\n必须排出一张不冲突的课表。", "sky"),
        ("2", "家谱辈分", "长辈指向晚辈，\n要求每个人都排在后代前面。", "mint"),
        ("3", "任务调度", "编译文件与工程施工，\n前置任务完工才能开工。", "violet"),
    ]
    for i, (num, title, desc, tone) in enumerate(scenarios):
        x = 64 + i * 394
        add_card(s, x, 410, 364, 224, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 434, 320, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, x + 26, 502, 312, 106, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)
    _ftr(s, 3)


def slide_04_dag_def(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 基本概念", "什么是 DAG 与拓扑序？—— 无环才能排直线")

    # Left: DAG
    add_card(s, 64, 152, 560, 358, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 504, 34, "DAG（有向无环图）：存在拓扑序", size=23, color=T.TONES["mint"]["text"], bold=True)
    c1, c2, c3, c4 = (152, 306), (318, 250), (318, 364), (510, 306)
    _draw_dir_edge(s, c1[0], c1[1], c2[0], c2[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=2.8)
    _draw_dir_edge(s, c1[0], c1[1], c3[0], c3[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=2.8)
    _draw_dir_edge(s, c2[0], c2[1], c4[0], c4[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=2.8)
    _draw_dir_edge(s, c3[0], c3[1], c4[0], c4[1], r1=26, r2=26, color=T.TONES["mint"]["strong"], width_px=2.8)
    for p, lb, tn in [(c1, "1", "mint"), (c2, "2", "sky"), (c3, "3", "sky"), (c4, "4", "violet")]:
        _draw_node(s, p[0], p[1], lb, r=26, tone=tn, size=20)
    add_text(
        s, 90, 412, 508, 80,
        "所有边 `u → v` 都满足 `u` 在 `v` 左边\n拓扑序**不唯一**：`1 2 3 4` 与 `1 3 2 4` 都合法！",
        size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    # Right: Cycle
    add_card(s, 656, 152, 560, 358, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 174, 504, 34, "有环图：互相卡死，无拓扑序", size=23, color=T.TONES["pink"]["text"], bold=True)
    d1, d2, d3 = (936, 250), (820, 374), (1052, 374)
    _draw_dir_edge(s, d1[0], d1[1], d2[0], d2[1], r1=26, r2=26, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_dir_edge(s, d2[0], d2[1], d3[0], d3[1], r1=26, r2=26, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_dir_edge(s, d3[0], d3[1], d1[0], d1[1], r1=26, r2=26, color=T.TONES["pink"]["strong"], width_px=3.0)
    for p, lb in [(d1, "A"), (d2, "B"), (d3, "C")]:
        _draw_node(s, p[0], p[1], lb, r=26, tone="pink", size=20)
    add_text(
        s, 684, 412, 504, 80,
        "A 等 C、C 等 B、B 等 A —— 永远无法启动\n不管谁放最前，总有一条箭头**从右指回左**！",
        size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_callout(
        s, 64, 538, 1152, 96,
        "**核心定理**：一张有向图存在拓扑序，**当且仅当**它是有向无环图（DAG）。\n因此拓扑排序既能**排先后顺序**，又能用来**判断有向图有没有环**！",
        tone="sky", size=20.5,
    )
    _ftr(s, 4)


def slide_05_indegree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 入度数组", "读懂入度 `deg[]`：还差几个前置条件？")

    add_card(s, 64, 152, 588, 360, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 532, 34, "5 点有向图示例与入度计数", size=23, color=T.PRIMARY_DARK, bold=True)
    p1, p2, p3, p4, p5 = (154, 316), (298, 242), (298, 390), (448, 316), (576, 316)
    for u, v in [(p1, p2), (p1, p3), (p2, p4), (p3, p4), (p4, p5)]:
        _draw_dir_edge(s, u[0], u[1], v[0], v[1], r1=24, r2=24, color=T.PRIMARY, width_px=2.6)
    for p, lb, tn in [(p1, "1", "mint"), (p2, "2", "sky"), (p3, "3", "sky"), (p4, "4", "violet"), (p5, "5", "amber")]:
        _draw_node(s, p[0], p[1], lb, r=24, tone=tn, size=19)
    add_array_strip(
        s, 118, 444, ["0", "1", "1", "2", "1"],
        cell_w=86, cell_h=48, gap=12,
        indices=["deg[1]", "deg[2]", "deg[3]", "deg[4]", "deg[5]"],
        tones=["mint", "sky", "sky", "violet", "amber"], size=20, index_size=16,
    )

    add_card(s, 680, 152, 536, 360, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 706, 174, 486, "1", "入度与建边三条铁律", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 706, 232, 484, 266, [
        "**入度 `deg[v]`**：指向 `v` 的边数（剩余前驱）。",
        "**出度**：从 `u` 出发的边数（能解锁的后继）。",
        "**建边口诀**：先做谁谁指向谁！`deg[v]++`。",
        "**起点特征**：只有 `deg[i] == 0` 才能先出发。",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.30)

    add_callout(
        s, 64, 540, 1152, 92,
        "思考：如果一个有向图里有 `n` 个点，却**没有任何一个点**的 `deg[i] == 0`，说明什么？\n顺着前驱一直往回走，最多走 `n` 步必然撞回自己 —— **图中一定存在环！**",
        tone="mint", size=20,
    )
    _ftr(s, 5)


# =====================================================================
# S06 - S12: Kahn 算法与手推演化 + 判环
# =====================================================================
def slide_06_kahn_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Kahn 算法", "Kahn 入度队列法：像撕便签一样推进")

    # 3-step flowchart
    add_flow_node(s, 64, 158, 336, 118, "第 1 步：初始化", "把所有 deg[i] == 0 的点入队", tone="mint", title_size=22, sub_size=18.5)
    add_arrow(s, 408, 217, 464, 217, color=T.PRIMARY, width_px=3.0)
    add_flow_node(s, 472, 158, 336, 118, "第 2 步：弹出队首 u", "加入答案 ans[++cnt] = u", tone="sky", title_size=22, sub_size=18.5)
    add_arrow(s, 816, 217, 872, 217, color=T.PRIMARY, width_px=3.0)
    add_flow_node(s, 880, 158, 336, 118, "第 3 步：更新邻居 v", "deg[v]--，若为 0 则入队", tone="violet", title_size=22, sub_size=18.5)

    add_card(s, 64, 308, 560, 234, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 326, 504, 32, "为什么这个算法一定正确？", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 370, 504, 158, [
        "**不变量**：队里的点前置条件已全部清零。",
        "弹出 `u` 等价于完成任务并“撕掉”出边。",
        "最后一个前驱出队时，`deg[v]` 恰好变 `0`。",
    ], size=19.5, space_after=9, line_spacing=1.28)

    add_card(s, 656, 308, 560, 234, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 326, 504, 32, "算法结束看 cnt", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 370, 504, 158, [
        "`cnt == n`：全部排入，`ans[1..n]` 合法。",
        "`cnt < n`：仍有卡死点，**图里一定有环**。",
        "时间与空间复杂度均为 **`O(n + m)`**。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=9, line_spacing=1.28)

    add_callout(s, 64, 564, 1152, 70, "记住三句话：**入度为 0 才能入队 · 出队就减邻居入度 · 归零立刻补进队列**！", tone="sky", size=21)
    _ftr(s, 6)


def slide_07_kahn_step1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Kahn 手推 1/4", "初始状态：统计入度，点 1 率先入队")
    _draw_dag5_state(
        s, 64, 152, 1152, 488,
        "第 0 步（初始化结束）：扫描 deg[1..5]，只有点 1 入度为 0",
        node_tones={1: "mint", 2: "sky", 3: "sky", 4: "sky", 5: "sky"},
        edge_tones={},
        deg_vals=["0", "1", "1", "2", "1"],
        deg_tones=["mint", "white", "white", "white", "white"],
        queue_str="[ 1 ]",
        ans_str="[ ]",
        note_str="点 1 没有前置任务（`deg[1] = 0`），直接入队；其他点都要等待前驱完成。",
        note_tone="mint",
    )
    _ftr(s, 7)


def slide_08_kahn_step2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Kahn 手推 2/4", "弹出点 1：撕掉 1→2 与 1→3，两点入队")
    _draw_dag5_state(
        s, 64, 152, 1152, 488,
        "第 1 步：弹出队首 u = 1，将邻居 2、3 的入度各减 1",
        node_tones={1: "slate", 2: "mint", 3: "mint", 4: "sky", 5: "sky"},
        edge_tones={(1, 2): "done", (1, 3): "done"},
        deg_vals=["-", "0", "0", "2", "1"],
        deg_tones=["slate", "mint", "mint", "white", "white"],
        queue_str="[ 2, 3 ]",
        ans_str="[ 1 ]",
        note_str="点 2 和点 3 的入度同时归零，按编号顺序先后进入队列 `[2, 3]`。",
        note_tone="sky",
    )
    _ftr(s, 8)


def slide_09_kahn_step3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Kahn 手推 3/4", "弹出点 2：点 4 入度 2 → 1，暂不入队")
    _draw_dag5_state(
        s, 64, 152, 1152, 488,
        "第 2 步：弹出队首 u = 2，邻居 4 入度从 2 减到 1",
        node_tones={1: "slate", 2: "slate", 3: "mint", 4: "amber", 5: "sky"},
        edge_tones={(1, 2): "done", (1, 3): "done", (2, 4): "hot"},
        deg_vals=["-", "-", "0", "1", "1"],
        deg_tones=["slate", "slate", "mint", "amber", "white"],
        queue_str="[ 3 ]",
        ans_str="[ 1, 2 ]",
        note_str="关键提醒：点 4 的入度还是 `1`（还要等点 3！），**绝对不能提前入队！**",
        note_tone="amber",
    )
    _ftr(s, 9)


def slide_10_kahn_step4(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · Kahn 手推 4/4", "弹出点 3 → 4 → 5：所有入度归零收尾")
    _draw_dag5_state(
        s, 64, 152, 1152, 488,
        "第 3–5 步：3 弹出后 4 归零入队；4 弹出后 5 归零入队",
        node_tones={1: "slate", 2: "slate", 3: "slate", 4: "slate", 5: "mint"},
        edge_tones={(1, 2): "done", (1, 3): "done", (2, 4): "done", (3, 4): "done", (4, 5): "done"},
        deg_vals=["-", "-", "-", "-", "0"],
        deg_tones=["slate", "slate", "slate", "slate", "mint"],
        queue_str="[ ]（即将结束）",
        ans_str="[ 1, 2, 3, 4, 5 ]",
        note_str="点 5 弹出后队列为空，`cnt = 5 == n`，成功得到合法拓扑序 `[1, 2, 3, 4, 5]`！",
        note_tone="mint",
    )
    _ftr(s, 10)


def slide_11_kahn_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 追踪总表", "Kahn 五轮完整追踪与复杂度证明")

    add_table(
        s, 64, 154, 1152, 294,
        headers=["轮次", "弹出 u", "更新邻居入度", "新入队", "当前队列 q", "已输出 ans"],
        rows=[
            ["1", "1", "deg[2]→0, deg[3]→0", "2, 3", "[2, 3]", "[1]"],
            ["2", "2", "deg[4]→1（未归零）", "无", "[3]", "[1, 2]"],
            ["3", "3", "deg[4]→0（清零！）", "4", "[4]", "[1, 2, 3]"],
            ["4", "4", "deg[5]→0", "5", "[5]", "[1, 2, 3, 4]"],
            ["5", "5", "无出边", "无", "[]", "[1, 2, 3, 4, 5]"],
        ],
        col_widths=[96, 114, 294, 130, 198, 320],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "amber", "mint", None, "sky"],
    )

    add_card(s, 64, 476, 560, 160, tone="sky", radius=16)
    add_text(s, 92, 496, 504, 30, "时间复杂度为什么是 O(n + m)？", size=22, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 536, 504, 86, [
        "每个顶点最多入队、出队各 1 次 → `O(n)`。",
        "每条有向边最多执行 1 次 `deg[v]--` → `O(m)`。",
    ], size=19.5, space_after=6, line_spacing=1.28)

    add_card(s, 656, 476, 560, 160, tone="mint", radius=16)
    add_text(s, 684, 496, 504, 30, "若改用“链式 / 邻接表”存图", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 536, 504, 86, [
        "空间 `O(n + m)`，轻松存下 `n, m ≤ 2 × 10^{5}`。",
        "若用邻接矩阵则会退化为 `O(n^{2})`！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.28)
    _ftr(s, 11)


def slide_12_cycle(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 判环原理", "为什么 `cnt < n` 就能断定图中有环？")

    # Left: diagram with 1 feeding into a 3-cycle
    add_card(s, 64, 152, 560, 368, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 174, 504, 32, "反例图：点 1 出队后，2-3-4 全体卡死", size=22, color=T.TONES["pink"]["text"], bold=True)
    a1, a2, a3, a4 = (146, 308), (288, 308), (446, 240), (446, 380)
    _draw_dir_edge(s, a1[0], a1[1], a2[0], a2[1], r1=24, r2=24, color=T.LINE, width_px=2.4)
    _draw_dir_edge(s, a2[0], a2[1], a3[0], a3[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_dir_edge(s, a3[0], a3[1], a4[0], a4[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_dir_edge(s, a4[0], a4[1], a2[0], a2[1], r1=24, r2=24, color=T.TONES["pink"]["strong"], width_px=3.0)
    _draw_node(s, a1[0], a1[1], "1", r=24, tone="slate", size=19)
    for p, lb in [(a2, "2"), (a3, "3"), (a4, "4")]:
        _draw_node(s, p[0], p[1], lb, r=24, tone="pink", size=19)
    add_text(
        s, 92, 434, 504, 68,
        "环上各点入度仍为 `[2]:1, [3]:1, [4]:1`\n队列变空时 **`cnt = 1 < 4`**！",
        size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    # Right: explanation + tiny code box
    add_card(s, 656, 152, 560, 200, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 682, 174, 510, "!", "环上点的入度为何永远无法归零？", tone="pink", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 684, 228, 504, 114, [
        "环上每个点至少被环内一个**前驱**指着。",
        "前驱不出队，自己的入度永远 `≥ 1`。",
        "于是**谁也先出不去**，必然 `cnt < n`！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=8, line_spacing=1.28)

    add_code_box(
        s, 656, 376, 560,
        [
            "if (cnt < n)",
            "    cout << \"HAS CYCLE\\n\";",
            "else",
            "    cout << \"IS DAG\\n\";",
        ],
        title="check_cycle.cpp", hl_lines=[1, 2],
        size_px=18.5, line_h_px=28.0, head_h=34, pad_y=12, show_ln=False, title_size=16,
    )

    add_callout(s, 64, 548, 1152, 86, "反过来也成立：只要图中**无环**，剩下的非空子图里就一定还能找到入度为 `0` 的点，\n所以 Kahn 算法必然把全部 `n` 个点逐一弹出（`cnt == n`）。", tone="sky", size=20)
    _ftr(s, 12)


# =====================================================================
# S13 - S16: 例题 1 洛谷 B3644（完整分段代码）
# =====================================================================
def slide_13_b3644_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 题意", "洛谷 B3644：【模板】拓扑排序 / 家谱树")

    add_card(s, 64, 152, 560, 344, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 178, 510, "题", "题目要点（n ≤ 100）", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 232, 504, 246, [
        "第 `i` 行给出第 `i` 个人的后代编号，末尾用 **`0`** 结束。",
        "输出合法序列，使**每个人都排在自己后代前面**。",
        "读到 `x != 0`，加边 `i → x` 并执行 **`deg[x]++`**。",
        "保证输入为 DAG，输出任意合法顺序均 AC。",
    ], size=19.5, space_after=10, line_spacing=1.32)

    # Sample DAG
    add_card(s, 656, 152, 560, 344, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 30, "样例建图：`2→4,5,1  3→1  4→5,3  5→3`", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    p2, p4, p5, p3, p1 = (734, 316), (854, 256), (944, 376), (1054, 276), (1142, 366)
    _draw_dir_edge(s, p2[0], p2[1], p4[0], p4[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.5)
    _draw_dir_edge(s, p2[0], p2[1], p5[0], p5[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.5)
    _draw_dir_edge(s, p2[0], p2[1], p1[0], p1[1], r1=22, r2=22, color=T.TEXT_MUTED, width_px=1.8)
    _draw_dir_edge(s, p4[0], p4[1], p5[0], p5[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.5)
    _draw_dir_edge(s, p4[0], p4[1], p3[0], p3[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.5)
    _draw_dir_edge(s, p5[0], p5[1], p3[0], p3[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.5)
    _draw_dir_edge(s, p3[0], p3[1], p1[0], p1[1], r1=22, r2=22, color=T.PRIMARY, width_px=2.5)
    for p, lb, tn in [(p2, "2", "mint"), (p4, "4", "sky"), (p5, "5", "sky"), (p3, "3", "violet"), (p1, "1", "amber")]:
        _draw_node(s, p[0], p[1], lb, r=22, tone=tn, size=18)
    add_array_strip(
        s, 728, 434, ["2", "0", "2", "1", "2"],
        cell_w=76, cell_h=44, gap=10,
        indices=["deg[1]", "deg[2]", "deg[3]", "deg[4]", "deg[5]"],
        tones=["amber", "mint", "violet", "sky", "sky"], size=19, index_size=16,
    )

    add_callout(
        s, 64, 526, 1152, 106,
        "读入小技巧：`while (cin >> x && x != 0)` 会自动忽略空格和空行，遇到 `0` 才结束本行！\n唯一合法出队顺序为 **`2 4 5 3 1`**，待会儿用代码直接验证。",
        tone="amber", size=20.5,
    )
    _ftr(s, 13)


def slide_14_b3644_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · B3644 代码 1/3", "洛谷 B3644：全局数组与读入建边（L1–15）")
    add_code_box(
        s, 64, 156, 686, B3644_CODE[:15],
        title="b3644.cpp (1/3)", hl_lines=[4, 5, 12, 14, 15],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _add_dual_cards(
        s, 774, 156, 442, 480, 18,
        ("1", "逐行要点解析", [
            "L4 邻接表 `g[i]` 存第 `i` 个人的后代。",
            "L5 全局 `deg[]` 默认清零，免手动初始化。",
            "L12 `while` 读到 `0` 自动终止当前行。",
            "L14–15 同时连边 `i → x` 并累加 `deg[x]++`。",
        ], "sky"),
        ("2", "边界与易错提醒", [
            "`n ≤ 100`，但习惯留余量 `#define Maxn 105`。",
            "若某人没有后代，该行只有一个 `0`，内层循环直接跳过。",
            "切记方向：**谁必须先出现，谁就指向谁！**",
        ], "amber"),
        bullet_size=19,
    )
    _ftr(s, 14)


def slide_15_b3644_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · B3644 代码 2/3", "洛谷 B3644：队列初始化与 Kahn 主循环（L16–30）")
    add_code_box(
        s, 64, 156, 686, B3644_CODE[15:30],
        title="b3644.cpp (2/3)", hl_lines=[3, 4, 5, 9, 11, 15],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=16, title_size=16,
    )
    _add_dual_cards(
        s, 774, 156, 442, 480, 16,
        ("1", "逐行要点解析", [
            "L19–21 全部 `deg == 0` 起点先入队。",
            "L24–26 出队 `u`，记 `ans[++cnt] = u`。",
            "L27 强转 `(int)` 消有符号警告。",
            "L29–30 邻居 `v` 入度减一。",
        ], "mint"),
        ("2", "样例队列快照", [
            "初始入队：`[2]`（唯一 `deg == 0`）。",
            "弹 `2`：`deg[4]:1→0`，`5,1` 变 `1`。",
            "弹 `4`：`deg[5]:1→0` 入队，队列 `[5]`。",
        ], "violet"),
        bullet_size=18.5,
    )
    _ftr(s, 15)


def slide_16_b3644_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · B3644 代码 3/3", "洛谷 B3644：入队判断、格式输出与样例核对")
    add_code_box(
        s, 64, 156, 686, B3644_CODE[30:],
        title="b3644.cpp (3/3)", hl_lines=[1, 2, 5, 6],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=31, title_size=16,
    )
    # Bottom left sample verification card so left column is balanced!
    add_card(s, 64, 464, 686, 174, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 484, 636, "√", "官方样例与边界自测结果（g++-15 -Werror 通过）", tone="mint", r=18, num_size=17, title_size=21.5)
    add_bullets(s, 92, 536, 630, 88, [
        "官方样例（`n = 5`）→ 输出 **`2 4 5 3 1`**，零多余空格。",
        "边界 `n = 1`（`1 / 0`）→ 输出 **`1`**，格式严格匹配。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.28)

    _add_dual_cards(
        s, 774, 156, 442, 482, 18,
        ("1", "逐行要点解析", [
            "L31–32 只有 `deg[v]` 恰好归零才入队，绝不重复。",
            "L35–36 用三目运算符控制空格与换行。",
            "末尾用 `\\n` 而非 `endl`，养成快速输出习惯。",
        ], "sky"),
        ("2", "复杂度汇总", [
            "时间复杂度：**`O(n + m)`**（线性最优）。",
            "空间复杂度：**`O(n + m)`**。",
            "若题目可能含环，只需在 L35 前加 `if (cnt < n)` 判环。",
        ], "amber"),
        bullet_size=19,
    )
    _ftr(s, 16)


# =====================================================================
# S17 - S20: 两大变体（字典序最小 + DAG 上基础 DP）
# =====================================================================
def slide_17_lex_demo(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 拓扑变体 1", "字典序最小拓扑序：把队列换成小根堆！")

    add_card(s, 64, 152, 520, 356, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 464, 32, "反例小图：4 点 2 边（`3→1, 2→4`）", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    l3, l1, l2, l4 = (182, 272), (456, 272), (182, 396), (456, 396)
    _draw_dir_edge(s, l3[0], l3[1], l1[0], l1[1], r1=26, r2=26, color=T.PRIMARY, width_px=2.8)
    _draw_dir_edge(s, l2[0], l2[1], l4[0], l4[1], r1=26, r2=26, color=T.PRIMARY, width_px=2.8)
    for p, lb, tn in [(l3, "3", "mint"), (l1, "1", "violet"), (l2, "2", "mint"), (l4, "4", "amber")]:
        _draw_node(s, p[0], p[1], lb, r=26, tone=tn, size=20)
    add_text(s, 92, 444, 464, 46, "初始入度为 0 的点：`2` 和 `3`", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 612, 152, 604, 356,
        headers=["步", "普通 FIFO 队列", "小根堆 pq"],
        rows=[
            ["初", "[2, 3]", "{2, 3}"],
            ["1", "弹 2，入 4 → [3, 4]", "弹 2，入 4 → {3, 4}"],
            ["2", "弹 3，入 1 → [4, 1]", "弹 3，入 1 → {1, 4}"],
            ["3", "弹 4（先来先出！）", "弹 1（编号最小！）"],
            ["结", "输出 2 3 4 1", "输出 2 3 1 4"],
        ],
        col_widths=[64, 270, 270],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, "amber", "mint"],
    )

    add_callout(
        s, 64, 536, 1152, 98,
        "为什么普通队列不行？后释放出的 **`1`** 只能排在队尾 **`4`** 后面！\n换成小根堆 **`priority_queue<int, vector<int>, greater<int>>`**，每一步都选当前可选点中**编号最小**的！",
        tone="mint", size=20,
    )
    _ftr(s, 17)


def slide_18_lex_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 拓扑变体 1", "字典序最小拓扑序：16 行核心代码")
    add_code_box(
        s, 64, 154, 718, LEX_TOPO_CORE,
        title="lex_topo_core.cpp", hl_lines=[1, 4, 7, 8, 14],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _add_dual_cards(
        s, 804, 154, 412, 492, 18,
        ("1", "只需改动 3 处", [
            "L1 定义小根堆 `greater<int>`。",
            "L4/L14 的 `push` 入堆不变。",
            "L7 **`q.front()`** 改为 **`pq.top()`**。",
            "其余判环 `cnt < n` 完全一致！",
        ], "sky"),
        ("2", "复杂度与实测", [
            "每次入堆/出堆 `O(log n)`。",
            "总时间：**`O((n + m) log n)`**。",
            "测试 `4 2 / 3 1 / 2 4` → **`2 3 1 4`**。",
            "测试三元环 → 输出 **`-1`**。",
        ], "mint"),
        bullet_size=19,
    )
    _ftr(s, 18)


def slide_19_dag_dp_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 拓扑变体 2", "DAG 上基础 DP：按拓扑序无后效性转移")

    add_card(s, 64, 148, 1152, 276, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 164, 1096, 30, "示例（洛谷 P1113《杂务》模型）：每个点有耗时 `len[i]`，求最早全部完工时间", size=21.5, color=T.TONES["violet"]["text"], bold=True)
    # 5-node DAG with lengths and f values (generous vertical clearance)
    p1, p2, p3, p4, p5 = (176, 308), (402, 260), (402, 356), (656, 308), (912, 308)
    for u, v in [(p1, p2), (p1, p3), (p2, p4), (p3, p4), (p4, p5)]:
        _draw_dir_edge(s, u[0], u[1], v[0], v[1], r1=25, r2=25, color=T.TONES["violet"]["strong"], width_px=2.6)
    _draw_node(s, p1[0], p1[1], "1", r=25, tone="mint", size=19.5)
    _draw_node(s, p2[0], p2[1], "2", r=25, tone="sky", size=19.5)
    _draw_node(s, p3[0], p3[1], "3", r=25, tone="sky", size=19.5)
    _draw_node(s, p4[0], p4[1], "4", r=25, tone="amber", size=19.5)
    _draw_node(s, p5[0], p5[1], "5", r=25, tone="violet", size=19.5)
    add_text(s, 118, 344, 116, 56, "len=2\nf=2", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.20)
    add_text(s, 330, 204, 144, 24, "len=4, f=6", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, 330, 389, 144, 24, "len=3, f=5", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, 568, 344, 176, 58, "len=5\nf=max(6,5)+5=11", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.20)
    add_text(s, 840, 344, 144, 58, "len=1\nf=11+1=12", size=16.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.20)
    add_rect(s, 998, 246, 190, 120, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=14)
    add_text(s, 1012, 254, 162, 104, "全部完工答案\n`best = 12`\n（关键路径！）", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_card(s, 64, 444, 560, 192, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 464, 510, "1", "为什么必须沿拓扑序转移？", tone="sky", r=18, num_size=17, title_size=22.5)
    add_text(s, 92, 512, 504, 108, "点 `4` 必须等所有前驱 `2`、`3` 都完工才能开工！\n按拓扑序弹出 `u` 时，它的 **`f[u]` 早已算完定型**，\n天然满足 DP 最核心的“**无后效性**”！", size=19.5, color=T.TEXT_SUB, line_spacing=1.36)

    add_card(s, 656, 444, 560, 192, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 464, 510, "2", "常见 DAG 上 DP 转移公式", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 684, 512, 504, 108, [
        "最早完工：`f_{v} = max(f_{v}, f_{u} + len_{v})`。",
        "路径计数：`f_{v} = (f_{v} + f_{u}) % mod`。",
        "最短路（无负环）：`f_{v} = min(f_{v}, f_{u} + w)`。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.26)
    _ftr(s, 19)


def slide_20_dag_dp_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 拓扑变体 2", "DAG 上 DP：转移关键代码（最长路径 = 12）")
    add_code_box(
        s, 64, 152, 686, DAG_DP_CORE,
        title="dag_dp_core.cpp", hl_lines=[5, 13, 16, 17],
        size_px=17.5, line_h_px=24.2, head_h=34, pad_y=10, start_ln=1, title_size=16,
    )
    _add_dual_cards(
        s, 774, 152, 442, 502, 16,
        ("1", "转移写在弹出循环里", [
            "L5 起点入度为 0，初始 `f[i] = len[i]`。",
            "L13 每次弹出更新全局最大 `best`。",
            "L16 先用 `u` 更新 `v`，再减入度。",
            "L17 归零时 `v` 的前驱已全算完！",
        ], "violet"),
        ("2", "实测核对与常见变体", [
            "上页样例输出 `best = 12`。",
            "孤立点（`m = 0`）也能取最大 `len[i]`。",
            "P4017 方案数：把 `max` 换加法取模。",
        ], "mint"),
        bullet_size=18.5,
    )
    _ftr(s, 20)


# =====================================================================
# S21 - S24: 最小生成树 MST 定义、性质与切分定理
# =====================================================================
def slide_21_mst_def(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · MST 概念", "最小生成树：花最少的钱把 n 个点连成一棵树")

    # 3 cards comparing original / normal ST / MST
    specs = [
        ("原图（4 点 5 边）", "slate", None, "原图含环，边权总和 15"),
        ("普通生成树（总权 11）", "amber", "amber", "连通无环，但不够省钱"),
        ("最小生成树 MST（总权 6）", "mint", "mint", "连通无环，总权值最小！"),
    ]
    for idx, (title, ttone, mode, foot) in enumerate(specs):
        x = 64 + idx * 392
        add_card(s, x, 154, 368, 342, tone="mint" if mode == "mint" else "white", radius=16, accent_top=T.TONES[ttone]["strong"])
        add_text(s, x + 20, 178, 328, 30, title, size=21, color=T.TONES[ttone]["text"], bold=True, align=PP_ALIGN.CENTER)

        g1, g2, g3, g4 = (x + 92, 286), (x + 276, 286), (x + 92, 412), (x + 276, 412)
        if mode is None:
            for u, v in [(g1, g2), (g1, g3), (g2, g3), (g2, g4), (g3, g4)]:
                add_line(s, u[0], u[1], v[0], v[1], color=T.TEXT_MUTED, width_px=2.6)
            for mp, wt in [((x+184, 268), "2"), ((x+70, 349), "4"), ((x+184, 349), "1"), ((x+298, 349), "5"), ((x+184, 428), "3")]:
                _draw_weight_label(s, mp[0], mp[1], wt, tone="slate", w=34, h=24, size=16)
        elif mode == "amber":
            for u, v in [(g1, g2), (g1, g3), (g2, g4)]:
                add_line(s, u[0], u[1], v[0], v[1], color=T.TONES["amber"]["strong"], width_px=4.2)
            for mp, wt in [((x+184, 268), "2"), ((x+70, 349), "4"), ((x+298, 349), "5")]:
                _draw_weight_label(s, mp[0], mp[1], wt, tone="amber", w=34, h=24, size=16)
        else:
            for u, v in [(g1, g2), (g2, g3), (g3, g4)]:
                add_line(s, u[0], u[1], v[0], v[1], color=T.TONES["mint"]["strong"], width_px=4.6)
            for mp, wt in [((x+184, 268), "2"), ((x+184, 349), "1"), ((x+184, 428), "3")]:
                _draw_weight_label(s, mp[0], mp[1], wt, tone="mint", w=34, h=24, size=16)

        for p, lb in [(g1, "1"), (g2, "2"), (g3, "3"), (g4, "4")]:
            _draw_node(s, p[0], p[1], lb, r=22, tone=ttone, size=18.5)
        add_text(s, x + 20, 452, 328, 32, foot, size=18, color=T.TONES[ttone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 526, 1152, 108,
        "最小生成树（MST）必须同时满足 3 个条件：\n1. 包含全部 **`n` 个顶点**   ·   2. 恰好 **`n - 1` 条边**（连通无环 = 树）   ·   3. **总边权最小**（图不连通则无解！）",
        tone="sky", size=20.5,
    )
    _ftr(s, 21)


def slide_22_tree_edges(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 核心性质", "为什么生成树恰好有 n - 1 条边？")

    cards = [
        ("n - 2 条边（少了！）", "pink", "一定不连通", "起初 n 个点是 n 个孤立连通块；\n每加 1 条不重叠边最多减少 1 块。\n加 n - 2 条至少剩 **2 个连通块**！"),
        ("n - 1 条边（刚好！）", "mint", "连通且无环", "恰好把 n 个连通块合并为 **1 块**，\n且没有任何多余边形成环！\n这就是一棵标准**生成树**！"),
        ("n 条边（多了！）", "amber", "一定有环", "n 个点已经连通后再多加 1 条边，\n它的两端早已连通，\n必定围出至少 **1 个环**！"),
    ]
    for i, (title, tone, chip_txt, desc) in enumerate(cards):
        x = 64 + i * 392
        add_card(s, x, 156, 368, 344, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 20, 182, 328, 32, title, size=22.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)

        # Mini 4-node visual
        p1, p2, p3, p4 = (x + 88, 286), (x + 184, 248), (x + 280, 286), (x + 184, 336)
        if i == 0:
            add_line(s, p1[0], p1[1], p2[0], p2[1], color=T.TONES[tone]["strong"], width_px=3.6)
            add_line(s, p3[0], p3[1], p4[0], p4[1], color=T.TONES[tone]["strong"], width_px=3.6)
        elif i == 1:
            add_line(s, p1[0], p1[1], p2[0], p2[1], color=T.TONES[tone]["strong"], width_px=3.8)
            add_line(s, p2[0], p2[1], p3[0], p3[1], color=T.TONES[tone]["strong"], width_px=3.8)
            add_line(s, p2[0], p2[1], p4[0], p4[1], color=T.TONES[tone]["strong"], width_px=3.8)
        else:
            add_line(s, p1[0], p1[1], p2[0], p2[1], color=T.TONES[tone]["strong"], width_px=3.6)
            add_line(s, p2[0], p2[1], p3[0], p3[1], color=T.TONES[tone]["strong"], width_px=3.6)
            add_line(s, p3[0], p3[1], p4[0], p4[1], color=T.TONES[tone]["strong"], width_px=3.6)
            add_line(s, p4[0], p4[1], p2[0], p2[1], color=T.TONES["pink"]["strong"], width_px=3.8)
        for p, lb in [(p1, "1"), (p2, "2"), (p3, "3"), (p4, "4")]:
            _draw_node(s, p[0], p[1], lb, r=19, tone=tone, size=17)

        add_chip(s, x + 94, 366, 180, 34, chip_txt, tone=tone, size=16.5)
        add_text(s, x + 22, 408, 324, 80, desc, size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    add_callout(s, 64, 532, 1152, 98, "这就是为什么 Kruskal 一凑齐 **`cnt == n - 1`** 就立即 `break`！\n（如果所有边权都不同，MST 形态唯一；若有相同边权，总权值仍一定唯一。）", tone="sky", size=20.5)
    _ftr(s, 22)


def slide_23_cut_property(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 切分定理", "贪心为何必对？先看懂切分定理（Cut Property）")

    add_card(s, 64, 152, 1152, 354, tone="white", radius=16, accent_top=T.PRIMARY)
    # Two sets S and V - S
    add_rect(s, 128, 198, 356, 268, fill=T.SKY_TINT, border=T.TONES["sky"]["strong"], border_w=2.0, radius=32)
    add_text(s, 148, 208, 316, 30, "集合 S（左侧）", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 796, 198, 356, 268, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=32)
    add_text(s, 816, 208, 316, 30, "集合 V - S（右侧）", size=21, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # Dashed cut line
    add_line(s, 640, 184, 640, 488, color=T.TONES["amber"]["strong"], width_px=3.0, dash=True)
    add_chip(s, 574, 176, 132, 34, "任意一刀割开", tone="amber", size=16)

    # Crossing edges first
    s1, s2, t1, t2 = (388, 286), (388, 398), (892, 286), (892, 398)
    add_line(s, 232, 342, s1[0], s1[1], color=T.CARD_BORDER, width_px=2.2)
    add_line(s, 232, 342, s2[0], s2[1], color=T.CARD_BORDER, width_px=2.2)
    add_line(s, 1048, 342, t1[0], t1[1], color=T.CARD_BORDER, width_px=2.2)
    add_line(s, 1048, 342, t2[0], t2[1], color=T.CARD_BORDER, width_px=2.2)
    # Cross edges
    add_line(s, s1[0], s1[1], t1[0], t1[1], color=T.TONES["mint"]["strong"], width_px=5.2)
    add_line(s, s1[0], s1[1], t2[0], t2[1], color=T.TEXT_MUTED, width_px=2.4, dash=True)
    add_line(s, s2[0], s2[1], t2[0], t2[1], color=T.TEXT_MUTED, width_px=2.4, dash=True)

    _draw_weight_label(s, 640, 286, "e = 1（最轻！）", tone="mint", w=156, h=32, size=17)
    _draw_weight_label(s, 640, 342, "7", tone="slate", w=40, h=26, size=17)
    _draw_weight_label(s, 640, 398, "e' = 9", tone="pink", w=86, h=28, size=17)

    for p, lb in [((232, 342), "A"), (s1, "B"), (s2, "C")]:
        _draw_node(s, p[0], p[1], lb, r=25, tone="sky", size=19)
    for p, lb in [(t1, "D"), (t2, "E"), ((1048, 342), "F")]:
        _draw_node(s, p[0], p[1], lb, r=25, tone="violet", size=19)

    add_callout(
        s, 64, 536, 1152, 98,
        "**切分定理**：把所有顶点任意分成两堆 `S` 与 `V - S`，所有**跨越切口**的边中，\n**权值最小的那条边 `e`**，一定属于某棵最小生成树！",
        tone="mint", size=21,
    )
    _ftr(s, 23)


def slide_24_cut_proof(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 交换反证", "反证法直觉：为什么不选最轻跨边一定亏？")

    steps = [
        ("1", "假设存在更优树 T 不含 e", "假设某棵最小生成树 `T` 没有选最轻跨边 `e = 1`，那它至少要通过另一条更重的跨边 `e' = 9` 把两堆连通。", "pink"),
        ("2", "强行加入 e，恰好形成一个环", "把最轻跨边 `e = 1` 加进树 `T` 中；因为 `T` 原本已连通，加边必形成唯一的一个环，且环里包含 `e` 和 `e'`。", "sky"),
        ("3", "删掉重边 e'，得到更省的新树", "剪掉更重的 `e' = 9`，新图仍连通无环，\n总权值骤降 **`9 - 1 = 8`**，与“T 最优”矛盾！", "mint"),
    ]
    for i, (num, title, desc, tone) in enumerate(steps):
        y = 154 + i * 124
        add_card(s, 64, y, 712, 108, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 88, y + 14, 660, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_text(s, 140, y + 54, 616, 46, desc, size=18.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)

    add_card(s, 800, 154, 416, 356, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 824, 178, 368, 30, "两大算法 = 同一套定理", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, 826, 226, 364, 118, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_text(s, 842, 234, 332, 102, "**Kruskal（加边法）**\n每条连接两个不同连通块的最轻边，都是某次切分的最轻跨边！", size=19, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)
    add_rect(s, 826, 362, 364, 118, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 842, 370, 332, 102, "**Prim（加点法）**\n切成已入树 S 与未入树 V - S，\n每次吸纳最轻跨边！", size=19, color=T.TONES["violet"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(s, 64, 538, 1152, 92, "记住核心一句：**用更轻的跨边 `e` 替换环上更重的跨边 `e'`，树依然连通，总权值只减不增！**\n这就是算法竞赛里最经典的**替换论证（Exchange Argument）**。", tone="mint", size=20)
    _ftr(s, 24)


# =====================================================================
# S25 - S28: Kruskal 算法与多步手推
# =====================================================================
def slide_25_kruskal_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · Kruskal 算法", "Kruskal：边权升序排列 + 并查集判环")

    add_flow_node(s, 64, 158, 344, 118, "1. 所有边按权升序", "sort(e + 1, e + m + 1)", tone="sky", title_size=22, sub_size=18.5)
    add_arrow(s, 416, 217, 464, 217, color=T.PRIMARY, width_px=3.0)
    add_flow_node(s, 472, 158, 344, 118, "2. 并查集判是否同块", "fx = Find(u), fy = Find(v)", tone="violet", title_size=22, sub_size=18.5)
    add_arrow(s, 824, 217, 872, 217, color=T.PRIMARY, width_px=3.0)
    add_flow_node(s, 880, 158, 336, 118, "3. 不同块则合并", "ans += w; cnt++ 满 n-1 停", tone="mint", title_size=22, sub_size=18.5)

    add_card(s, 64, 312, 560, 224, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 334, 510, "?", "为什么用并查集？", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 390, 504, 134, [
        "加边 `(u, v)` 成环 **等价于** `u` 与 `v` 已连通。",
        "`Find(u) == Find(v)` 均摊接近 **`O(1)`** 判定。",
        "遇到自环 `(u, u)`：`fx == fy` **自动跳过**！",
    ], size=20, space_after=10, line_spacing=1.28)

    add_card(s, 656, 312, 560, 224, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 334, 510, "!", "复杂度与判不连通", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 390, 504, 134, [
        "瓶颈在于边排序：**`O(m log m)`**。",
        "循环完若 **`cnt < n - 1`** → 原图不连通，输出 `orz`。",
        "代码极短、极稳，是**稀疏图首选主力**！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.28)

    add_callout(s, 64, 562, 1152, 72, "遇到重边怎么办？排序后**最轻的那条**排在前面先被选中，较重的那条后面 `fx == fy` **自动跳过**！", tone="mint", size=20.5)
    _ftr(s, 25)


def slide_26_kruskal_trace1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · Kruskal 手推 1/3", "边排序后：逐条选入最轻的 3 条边")

    add_card(s, 64, 152, 496, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 448, 28, "已选 3 条边（绿色实线），无环！", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _draw_mst5_graph(
        s, 84, 214,
        node_tones={1: "mint", 2: "mint", 3: "mint", 4: "mint", 5: "slate"},
        edge_states={(2, 3): "pick", (1, 2): "pick", (2, 4): "pick"},
    )

    add_card(s, 588, 152, 628, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 612, 178, 578, "1", "前 3 轮选边过程（n = 5, m = 7）", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 616, 238, 572, 274, [
        "排序边表：`(2,3)=1`, `(1,2)=2`, `(2,4)=3`, `(3,5)=4`, `(1,4)=5`, `(2,5)=6`, `(4,5)=7`。",
        "**第 1 条 `(2,3), w=1`**：`Find(2) ≠ Find(3)` → **选！** `cnt=1, ans=1`。",
        "**第 2 条 `(1,2), w=2`**：`Find(1) ≠ Find(2)` → **选！** `cnt=2, ans=3`。",
        "**第 3 条 `(2,4), w=3`**：`Find(2) ≠ Find(4)` → **选！** `cnt=3, ans=6`。",
    ], size=20, space_after=14, line_spacing=1.34)

    add_callout(s, 64, 562, 1152, 72, "此时连通块变为 `{1, 2, 3, 4}` 与 `{5}`，共 2 块，还差 **`1` 条边**把 `{5}` 接进来！", tone="sky", size=20.5)
    _ftr(s, 26)


def slide_27_kruskal_trace2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · Kruskal 手推 2/3", "选入 (3,5)=4 与展示跳过成环边")

    add_card(s, 64, 152, 496, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 448, 28, "红色虚线会成环，全部跳过！", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _draw_mst5_graph(
        s, 84, 214,
        node_tones={1: "mint", 2: "mint", 3: "mint", 4: "mint", 5: "mint"},
        edge_states={
            (2, 3): "pick", (1, 2): "pick", (2, 4): "pick", (3, 5): "pick",
            (1, 4): "skip", (2, 5): "skip", (4, 5): "skip",
        },
    )

    add_card(s, 588, 152, 628, 386, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 612, 178, 578, "2", "第 4 条收官 + 剩余边为何舍弃", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 616, 238, 572, 274, [
        "**第 4 条 `(3,5), w=4`**：`{1,2,3,4}` 与 `{5}` 不连通 → **选！** **`cnt = 4 == n - 1`**，总权 `ans = 10`！",
        "假设继续看 `(1,4), w=5`：`1` 与 `4` 已同块，连上就成环 `1-2-4-1` → **跳过！**",
        "同理 `(2,5)=6` 与 `(4,5)=7` 也都两端同块，连上必成环 → **全部跳过！**",
        "工程写法：凑齐 **`cnt == n - 1`** 直接 **`break`**！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.32)

    add_callout(s, 64, 562, 1152, 72, "最终最小生成树总边权 = `1 + 2 + 3 + 4 = 10`（共 **4 条边**，5 点全连通且无环）！", tone="mint", size=21)
    _ftr(s, 27)


def slide_28_kruskal_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · Kruskal 手推 3/3", "排序边表总核对（选边 vs 舍弃原因）")

    add_table(
        s, 64, 154, 1152, 336,
        headers=["边 (u, v)", "权 w", "选 / 舍", "判断依据", "cnt", "ans"],
        rows=[
            ["(2, 3)", "1", "选", "Find(2) ≠ Find(3)，合并", "1", "1"],
            ["(1, 2)", "2", "选", "Find(1) ≠ Find(2)，合并", "2", "3"],
            ["(2, 4)", "3", "选", "Find(2) ≠ Find(4)，合并", "3", "6"],
            ["(3, 5)", "4", "选", "满 n - 1 = 4 条，立刻 break", "4", "10"],
            ["(1, 4) 等", "5, 6, 7", "舍", "已同块会成环 / 提前跳过", "4", "10"],
        ],
        col_widths=[146, 118, 120, 496, 126, 146],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "mint", "mint", "pink"],
    )

    add_callout(
        s, 64, 520, 1152, 112,
        "小结：只要把边按 **`w` 升序排列**，每次只干一件事——\n**问并查集两端是不是已经是一家子**，不是就合并累加，是就跳过！",
        tone="sky", size=21,
    )
    _ftr(s, 28)


# =====================================================================
# S29 - S33: 例题 2 洛谷 P3366（Kruskal 完整分段代码）
# =====================================================================
def slide_29_p3366_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 例题 2 题意", "洛谷 P3366：【模板】最小生成树")

    add_card(s, 64, 152, 560, 344, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 178, 510, "题", "题目范围与输出要求", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 240, 504, 240, [
        "无向图，**`n ≤ 5000, m ≤ 2 × 10^{5}`**。",
        "可能含**重边与自环**，原图可能**不连通**。",
        "连通则输出总边权和（开 **`long long`**）。",
        "不连通则输出小写字符串 **`orz`**！",
    ], size=20, space_after=14, line_spacing=1.34)

    # Official sample 4-node graph
    add_card(s, 656, 152, 560, 344, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 30, "官方样例：4 点 5 边（MST 总权 = 7）", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    p1, p2, p3, p4 = (778, 286), (1086, 260), (850, 422), (1076, 422)
    add_line(s, p2[0], p2[1], p3[0], p3[1], color=T.TONES["pink"]["strong"], width_px=2.4, dash=True)
    add_line(s, p3[0], p3[1], p4[0], p4[1], color=T.TONES["pink"]["strong"], width_px=2.4, dash=True)
    add_line(s, p1[0], p1[1], p2[0], p2[1], color=T.TONES["mint"]["strong"], width_px=4.6)
    add_line(s, p1[0], p1[1], p3[0], p3[1], color=T.TONES["mint"]["strong"], width_px=4.6)
    add_line(s, p1[0], p1[1], p4[0], p4[1], color=T.TONES["mint"]["strong"], width_px=4.6)
    _draw_weight_label(s, 932, 256, "2", tone="mint", w=34, h=26, size=16.5)
    _draw_weight_label(s, 796, 356, "2", tone="mint", w=34, h=26, size=16.5)
    _draw_weight_label(s, 874, 330, "3", tone="mint", w=34, h=26, size=16.5)
    _draw_weight_label(s, 1006, 316, "4", tone="pink", w=34, h=26, size=16.5)
    _draw_weight_label(s, 962, 434, "3", tone="pink", w=34, h=26, size=16.5)
    for p, lb in [(p1, "1"), (p2, "2"), (p3, "3"), (p4, "4")]:
        _draw_node(s, p[0], p[1], lb, r=23, tone="mint", size=19)

    add_callout(s, 64, 526, 1152, 104, "注意官方样例中 `(1, 4)` 与 `(3, 4)` 权值都是 **`3`**！选哪一条都合法，**总边权和恒为 `2 + 2 + 3 = 7`**。\n接下来用 **Kruskal** 与 **Prim** 双模板分别 AC 这道题！", tone="sky", size=20)
    _ftr(s, 29)


def slide_30_kruskal_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · Kruskal 代码 1/4", "洛谷 P3366：结构体定义与排序规则（L1–15）")
    add_code_box(
        s, 64, 154, 686, P3366_KRUSKAL_CODE[:15],
        title="p3366_kruskal.cpp (1/4)", hl_lines=[5, 9, 11, 14],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _add_dual_cards(
        s, 774, 154, 442, 480, 16,
        ("1", "逐行要点解析", [
            "L2–3 留出 `+ 5` 保护边界。",
            "L5 `typedef long long ll;` 防溢出。",
            "L9–12 重载 `<` 按边权升序排。",
            "L14 边数组开到 **`Maxm + 5`**！",
        ], "sky"),
        ("2", "为什么开结构体存边？", [
            "Kruskal 不需要邻接表或邻接矩阵！",
            "每条边只需 `(u, v, w)` 三个整数。",
            "重载 `<` 的 `const` 不能漏掉。",
        ], "violet"),
        bullet_size=18.5,
    )
    _ftr(s, 30)


def slide_31_kruskal_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · Kruskal 代码 2/4", "洛谷 P3366：并查集 Find 与读入排序（L16–30）")
    add_code_box(
        s, 64, 154, 686, P3366_KRUSKAL_CODE[15:30],
        title="p3366_kruskal.cpp (2/4)", hl_lines=[3, 5, 9, 10, 15],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=16, title_size=16,
    )
    _add_dual_cards(
        s, 774, 154, 442, 480, 16,
        ("1", "逐行要点解析", [
            "L16–21 路径压缩 `Find(x)` 近 `O(1)`。",
            "L24–25 加速 `cin` 读入 `2 × 10^{5}` 边。",
            "L28–29 边从下标 **`1`** 存到 **`m`**。",
            "L30 **`sort(e + 1, e + m + 1)`**！",
        ], "mint"),
        ("2", "下标错位最易 WA！", [
            "写成 `sort(e, e + m)` 会漏掉 `e[m]`！",
            "还会把全零 `e[0]` 混进排序里！",
            "口诀：**1 到 m，右端写 `m + 1`！**",
        ], "pink"),
        bullet_size=18.5,
    )
    _ftr(s, 31)


def slide_32_kruskal_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · Kruskal 代码 3/4", "洛谷 P3366：并查集初始化与加边循环（L31–47）")
    add_code_box(
        s, 64, 150, 686, P3366_KRUSKAL_CODE[30:47],
        title="p3366_kruskal.cpp (3/4)", hl_lines=[2, 4, 7, 8, 9, 14, 15],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, start_ln=31, title_size=16,
    )
    _add_dual_cards(
        s, 774, 150, 442, 504, 18,
        ("1", "逐行要点解析", [
            "L31–32 每个点自成一个连通块。",
            "L34 `ll ans = 0;` 防边权爆 `int`。",
            "L37–39 根不同 `fx != fy` 才合并。",
            "L44–45 凑齐 `n - 1` 条立刻 `break`。",
        ], "sky"),
        ("2", "边界场景核对", [
            "`n=1, m=0`：`cnt=0==n-1` → 输出 `0`。",
            "自环 `(2, 2, 1)`：`fx == fy` 自动忽略。",
            "重边 `(1,2,2)/(1,2,10)`：选 `2` 跳 `10`。",
        ], "amber"),
        bullet_size=19,
    )
    _ftr(s, 32)


def slide_33_kruskal_code4(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · Kruskal 代码 4/4", "洛谷 P3366：判连通输出 orz 与自测核对")
    add_code_box(
        s, 64, 156, 686, P3366_KRUSKAL_CODE[47:],
        title="p3366_kruskal.cpp (4/4)", hl_lines=[1, 2, 4],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=12, start_ln=48, title_size=16,
    )

    add_card(s, 64, 412, 686, 224, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 434, 636, "√", "g++-15 -Werror 6 组用例全通过", tone="mint", r=18, num_size=17, title_size=22)
    add_table(
        s, 92, 486, 630, 132,
        headers=["测试场景", "预期输出", "结果"],
        rows=[
            ["官方样例 (4 点 5 边)", "7", "√"],
            ["不连通图 (4 点 2 边)", "orz", "√"],
            ["大边权 (2 × 1.5 × 10^{9})", "3000000000", "√"],
        ],
        col_widths=[320, 210, 100],
        header_size=17.5, cell_size=17.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    _add_dual_cards(
        s, 774, 156, 442, 480, 18,
        ("1", "判连通细节", [
            "L48 **`cnt < n - 1`** 说明没凑齐一棵树。",
            "此时至少 2 个连通块，输出 **`orz`**。",
            "注意不要多打空格或大写字母！",
        ], "pink"),
        ("2", "完整复杂度", [
            "排序：`O(m log m)`。",
            "并查集：约 `O(m α(n))`。",
            "总时间：**`O(m log m)`**，空间 **`O(n + m)`**。",
        ], "sky"),
        bullet_size=19,
    )
    _ftr(s, 33)


# =====================================================================
# S34 - S43: Prim 算法（思想 + 朴素版 + 手推 + 堆优化完整代码）
# =====================================================================
def slide_34_prim_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 算法", "Prim：像滚雪球一样，从 1 个点长出一棵树")

    add_card(s, 64, 152, 560, 344, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 176, 504, 32, "核心思想：集合 S 不断扩张", size=23, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 92, 228, 504, 240, [
        "初始只有点 `1` 在树 `S` 中，`dis[1] = 0`，其余 `INF`。",
        "每轮从“未入树 `V - S`”中选出 **`dis[u]` 最小**的点 `u` 拉入树中。",
        "累加 `ans += dis[u]`，标记 `vis[u] = true`。",
        "用 `u` 的出边去更新还没入树的邻居 `v` 的 `dis[v]`。",
    ], size=20, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 344, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 176, 504, 32, "最易混淆：Prim vs Dijkstra！", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_rect(s, 684, 230, 504, 108, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=12)
    add_text(s, 704, 238, 464, 92, "**Prim 的 `dis[v]`**：点 `v` 到**整棵已选树**的最短单边\n更新式：**`if (w < dis[v]) dis[v] = w;`**", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)
    add_rect(s, 684, 358, 504, 108, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=12)
    add_text(s, 704, 366, 464, 92, "**Dijkstra 的 `dis[v]`**：点 `v` 到**起点 s** 的最短路径\n更新式：**`if (dis[u] + w < dis[v]) ...`**", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(s, 64, 526, 1152, 104, "学好了堆优化 Prim，下一讲（第 22 讲）学习 **Dijkstra 最短路**时，\n你几乎只需要把 `w` 改成 **`dis[u] + w`**，多一个加号而已！", tone="mint", size=20.5)
    _ftr(s, 34)


def slide_35_prim_naive1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 朴素 Prim 1/2", "邻接矩阵建图：专治极稠密图（O(n^{2})）")
    add_code_box(
        s, 64, 150, 686, PRIM_NAIVE_INIT,
        title="prim_naive_init.cpp", hl_lines=[7, 9, 15, 16],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, start_ln=1, title_size=16,
    )
    _add_dual_cards(
        s, 774, 150, 442, 504, 18,
        ("1", "为什么要邻接矩阵？", [
            "完全图（如 `n = 5000` 平面点两两连边）边数可达 `1.2 × 10^{7}`。",
            "Kruskal 根本存不下、排不动 `m` 条边！",
            "朴素 Prim 只存 `g[n][n]`，时间仅 **`O(n^{2})`**。",
        ], "violet"),
        ("2", "重边防坑必写 min", [
            "L15–16 必须写 **`min(g[u][v], w)`**！",
            "若直接赋值 `g[u][v] = w`，后读入的重边会覆盖更轻的边。",
            "`INF = 0x3f3f3f3f` 约 `1.06 × 10^{9}`。",
        ], "pink"),
        bullet_size=19,
    )
    _ftr(s, 35)


def slide_36_prim_naive2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 朴素 Prim 2/2", "双层循环找最近点与更新单边 dis[v]")
    add_code_box(
        s, 64, 146, 728, PRIM_NAIVE_LOOP,
        title="prim_naive_loop.cpp", hl_lines=[7, 9, 14, 15, 17, 18],
        size_px=17.5, line_h_px=24.2, head_h=32, pad_y=9, start_ln=1, title_size=16,
    )
    _add_dual_cards(
        s, 814, 146, 402, 508, 16,
        ("1", "逐行要点解析", [
            "L3 外层循环 `n` 次，拉 1 点入树。",
            "L5–8 扫描未访点里最小 `dis`。",
            "L9–13 `INF` 即不连通输出 `orz`。",
            "L17–18 比单边 `g[u][v] < dis[v]`。",
        ], "mint"),
        ("2", "复杂度分析", [
            "外层 `n` 次 × 内层两个 `O(n)`。",
            "总时间：**`O(n^{2})`**，无堆开销。",
            "若权 `> 10^{9}`，改 `ll` 与 `1e18`。",
        ], "amber"),
        bullet_size=18.2,
    )
    _ftr(s, 36)


def slide_37_prim_trace1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 手推 1/2", "从点 1 出发：前 3 轮吸纳点 1、2、3")

    add_card(s, 64, 152, 496, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 448, 28, "树集合 S = {1, 2, 3}，当前总权 = 3", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _draw_mst5_graph(
        s, 84, 214,
        node_tones={1: "mint", 2: "mint", 3: "mint", 4: "amber", 5: "amber"},
        edge_states={
            (1, 2): "pick", (2, 3): "pick",
            (2, 4): "hot", (3, 5): "hot",
        },
    )

    add_card(s, 588, 152, 628, 386, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 612, 178, 578, "1", "堆优化 Prim 前 3 轮演化", tone="violet", r=19, num_size=17, title_size=23)
    add_bullets(s, 616, 238, 572, 274, [
        "初始：`{1, 0}` 入堆，其余点 `dis = INF`。",
        "**第 1 轮出点 `1`（代价 `0`）**：松弛 `(2,2), (4,5)`，`ans=0`。",
        "**第 2 轮出点 `2`（代价 `2`）**：松弛 `(3,1),(4,3),(5,6)`，`ans=2`。",
        "**第 3 轮出点 `3`（代价 `1`）**：用 **`(3, 5) = 4`** 把 `dis[5]` 从 `6` 降到 `4`！",
    ], size=20, bullet_color=T.TONES["violet"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 562, 1152, 72, "注意堆里同时存在 **`{5, 6}`** 和更优的 **`{5, 4}`**！这就是下一张要讲的“惰性删除”。", tone="amber", size=20.5)
    _ftr(s, 37)


def slide_38_prim_trace2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 手推 2/2", "吸纳点 4、5 与惰性删除 `vis[u]` 跳过")

    add_card(s, 64, 152, 496, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 448, 28, "全部 5 点入树！总边权 = 10", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    _draw_mst5_graph(
        s, 84, 214,
        node_tones={1: "mint", 2: "mint", 3: "mint", 4: "mint", 5: "mint"},
        edge_states={
            (1, 2): "pick", (2, 3): "pick", (2, 4): "pick", (3, 5): "pick",
            (1, 4): "skip", (2, 5): "skip", (4, 5): "skip",
        },
    )

    add_card(s, 588, 152, 628, 386, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 612, 178, 578, "2", "收尾与惰性删除演示", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 616, 238, 572, 274, [
        "**第 4 轮出点 `4`（代价 `3`）**：`dis[4]` 旧值 `5` 仍在堆里；此时 `vis[4] = true, ans = 6`。",
        "**第 5 轮出点 `5`（代价 `4`）**：`vis[5] = true, ans = 10, cnt = 5`！",
        "若堆中再弹出旧记录 `{4, 5}` 或 `{5, 6}`：",
        "遇到 **`if (vis[u]) continue;`** 丢弃，**绝不重复计入！**",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 562, 1152, 72, "小根堆里“只管塞更优的、出堆时判 `vis[u]` 过滤过期的”，叫**惰性删除**，免写手写堆！", tone="sky", size=20.5)
    _ftr(s, 38)


def slide_39_prim_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 手推总表", "堆优化 Prim 完整追踪表与重边说明")

    add_table(
        s, 64, 154, 1152, 336,
        headers=["轮次", "出队点 u", "代价 d", "更新邻居 dis", "未访点 dis 快照", "ans"],
        rows=[
            ["1", "1", "0", "2→2, 4→5", "2:2, 4:5", "0"],
            ["2", "2", "2", "3→1, 4→3, 5→6", "3:1, 4:3, 5:6", "2"],
            ["3", "3", "1", "5→4（更优！）", "4:3, 5:4", "3"],
            ["4", "4", "3", "5 的边 7 > 4 忽略", "5:4", "6"],
            ["5", "5", "4", "全部入树（cnt = 5）", "空", "10"],
        ],
        col_widths=[90, 130, 116, 360, 326, 130],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "mint", None, "sky"],
    )

    add_card(s, 64, 518, 560, 114, tone="mint", radius=16)
    add_text(s, 88, 530, 512, 90, "**邻接表不怕重边！**\n把重边全 `push_back` 也没关系，更轻的边会先出堆并把 `vis[v]` 锁成 `true`。", size=19, color=T.TONES["mint"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 656, 518, 560, 114, tone="amber", radius=16)
    add_text(s, 680, 530, 512, 90, "**为什么循环条件加 `cnt < n`？**\n一旦 `n` 个点全部入树，堆里残余的过期记录直接跳过，提前收工！", size=19, color=T.TONES["amber"]["text"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)
    _ftr(s, 39)


def slide_40_prim_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 代码 1/4", "洛谷 P3366：邻接表边与堆节点定义（L1–17）")
    add_code_box(
        s, 64, 150, 686, P3366_PRIM_CODE[:17],
        title="p3366_prim.cpp (1/4)", hl_lines=[3, 5, 13, 15],
        size_px=17.5, line_h_px=26.0, head_h=34, pad_y=10, start_ln=1, title_size=16,
    )
    _add_dual_cards(
        s, 774, 150, 442, 496, 16,
        ("1", "逐行要点解析", [
            "L3 `INF = 0x3f3f3f3f` 防相加溢出。",
            "L6–9 `Edge` 存目标点 `v` 和边权 `w`。",
            "L10–17 `Node` 存点 `u` 和代价 `d`。",
            "L15 **`d > o.d`** 把堆改为小根堆！",
        ], "violet"),
        ("2", "C++ 小根堆记法", [
            "`priority_queue` 默认先弹最大元素。",
            "想让 **`d` 小先出**，反写 **`d > o.d`**。",
            "与 Kruskal 的 `w < o.w` 刚好相反！",
        ], "amber"),
        bullet_size=18.5,
    )
    _ftr(s, 40)


def slide_41_prim_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 代码 2/4", "洛谷 P3366：全局数组与无向图建表（L18–33）")
    add_code_box(
        s, 64, 150, 686, P3366_PRIM_CODE[17:33],
        title="p3366_prim.cpp (2/4)", hl_lines=[1, 2, 3, 14, 15],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10, start_ln=18, title_size=16,
    )
    _add_dual_cards(
        s, 774, 150, 442, 496, 16,
        ("1", "逐行要点解析", [
            "L18 `vector<Edge> g[Maxn+5]`。",
            "L19 `dis[i]` 存点 `i` 到树的最短单边。",
            "L20 `vis[i]` 标记点 `i` 是否已入树。",
            "L31–32 无向图务必**双向加边**！",
        ], "sky"),
        ("2", "和 Kruskal 对比", [
            "Kruskal 只存一份边列表（单向）。",
            "Prim 要扫邻边，必建**双向邻接表**。",
            "双向共 `4 × 10^{5}` 条，空间很宽裕。",
        ], "mint"),
        bullet_size=18.5,
    )
    _ftr(s, 41)


def slide_42_prim_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 代码 3/4", "洛谷 P3366：小根堆启动与 vis 跳过（L34–50）")
    add_code_box(
        s, 64, 150, 686, P3366_PRIM_CODE[33:50],
        title="p3366_prim.cpp (3/4)", hl_lines=[3, 5, 8, 13, 14, 15, 16],
        size_px=17.5, line_h_px=26.2, head_h=34, pad_y=10, start_ln=34, title_size=16,
    )
    _add_dual_cards(
        s, 774, 150, 442, 499, 16,
        ("1", "逐行要点解析", [
            "L34–38 `dis = INF`，起点 `1` 先入堆。",
            "L41 `cnt < n` 提前收工跳过废点。",
            "L46–47 **`if (vis[u]) continue;`**。",
            "L48–50 正式入树，`ans` 用 **`ll`**。",
        ], "mint"),
        ("2", "最致命顺序提醒", [
            "判 `vis[u]` 必写在累加 `ans` **之前**！",
            "否则过期点会重复算进 `ans` 和 `cnt`。",
            "`n = 1` 时出堆一次，`ans = 0`。",
        ], "pink"),
        bullet_size=18.5,
    )
    _ftr(s, 42)


def slide_43_prim_code4(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · Prim 代码 4/4", "洛谷 P3366：松弛邻边与 orz 判连通（L51–63）")
    add_code_box(
        s, 64, 154, 686, P3366_PRIM_CODE[50:],
        title="p3366_prim.cpp (4/4)", hl_lines=[2, 4, 5, 8, 9],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=51, title_size=16,
    )

    add_card(s, 64, 594, 686, 52, tone="mint", radius=12, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 88, 594, 644, 52, "g++-15 实测：样例 `7` · 追踪 `10` · 断图 `orz` · 重边 `7` · `n=1 → 0`", size=17.0, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    _add_dual_cards(
        s, 774, 154, 442, 492, 18,
        ("1", "松弛语句逐字核对", [
            "L52 `!vis[ed.v] && ed.w<dis[ed.v]`。",
            "只比**单边权 `ed.w`**，不加 `cur.d`！",
            "更新后立刻把 `{ed.v, ed.w}` 塞进小根堆。",
        ], "violet"),
        ("2", "判连通与复杂度", [
            "Prim 判 **`cnt < n`**（不是 `n - 1`！）。",
            "堆优化时间：**`O((n + m) log n)`**。",
            "无向图每条边最多让邻居入堆 1 次。",
        ], "sky"),
        bullet_size=19,
    )
    _ftr(s, 43)


# =====================================================================
# S44: Kruskal vs Prim 选型对比表
# =====================================================================
def slide_44_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 算法选型", "Kruskal vs Prim：考场遇到 MST 题怎么选？")

    add_table(
        s, 64, 154, 1152, 346,
        headers=["对比维度", "Kruskal（加边）", "Prim 堆优化", "Prim 朴素版"],
        rows=[
            ["时间复杂度", "O(m log m)", "O((n + m) log n)", "O(n^{2})"],
            ["核心结构", "边数组 + 并查集", "邻接表 + 小根堆", "邻接矩阵"],
            ["最擅长场景", "稀疏图 / 已给边集", "一般图 / 接续 Dijkstra", "极稠密图 / 完全图"],
            ["判不连通", "cnt < n - 1", "cnt < n", "dis[u] == INF"],
            ["推荐优先级", "考场主力首选", "理解思想必会", "m 约 n^{2} 必用"],
        ],
        col_widths=[196, 318, 336, 302],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "sky", "pink", "amber"],
    )

    add_callout(
        s, 64, 530, 1152, 102,
        "**考场选型口诀**：一般 MST 无脑上 **Kruskal**（短、稳、不易错）；\n遇到“`n ≤ 5000` 个平面点两两连边（`m` 约 `1.2 × 10^{7}`）”存不下所有边时，果断上**朴素 `O(n^{2})` Prim**！",
        tone="mint", size=20,
    )
    _ftr(s, 44)


# =====================================================================
# S45 - S47: 4 段式结构化避坑卡
# =====================================================================
def slide_45_pitfalls1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 避坑指南 1/3", "漏判连通性与 Kruskal 排序下标错位")
    _add_pitfall_card(
        s, 64, 156, 1152, 232,
        "1", "无向图判连通漏判 cnt < n - 1（或与 Prim 混写）",
        "Kruskal 数的是**边数**，\nPrim 数的是**点数**，\n两者差 `1` 极易写混！",
        "Kruskal 结束写成：\n`if (cnt < n)`\n连通图也误输出 `orz`！",
        "Kruskal：`if (cnt < n - 1)`\nPrim 堆版：`if (cnt < n)`\nKahn 判环：`if (cnt < n)`",
        "加边差一 `n - 1`，\n加点恰好 `n`！",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 412, 1152, 232,
        "2", "Kruskal 排序下标错位（e + 1 与 m + 1 漏一）",
        "读入边从 `1` 到 `m`，\n写 `sort` 时却顺手\n沿用了 `0` 下标写法。",
        "`sort(e, e + m);`\n`e[0]` 全零被排进前面，\n最后一条边 `e[m]` 没排！",
        "读入 `for (i = 1..m)` 后：\n`sort(e + 1, e + m + 1);`\n左闭右开 `[1, m + 1)`！",
        "1 存到 m，\n排序写 `e+1, e+m+1`！",
        tone="amber",
    )
    _ftr(s, 45)


def slide_46_pitfalls2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 避坑指南 2/3", "总边权超 int 溢出与 Prim 忘判重边 / vis")
    _add_pitfall_card(
        s, 64, 156, 1152, 232,
        "3", "MST 总边权超过 int 上限未开 long long",
        "单边权虽在 `int` 内，\n但 `n - 1` 条边相加\n轻松突破 `2.1 × 10^{9}`！",
        "`int ans = 0;`\n样例 `n = 3`，两边各 `1.5×10^{9}`，\n结果爆成负数！",
        "`typedef long long ll;`\n`ll ans = 0;`\n`ans += e[i].w;`",
        "边权求和必 `ll`，\n宁大勿溢出！",
        tone="violet",
    )
    _add_pitfall_card(
        s, 64, 412, 1152, 232,
        "4", "Prim 邻接矩阵忘判重边 / 堆版忘写 vis 跳过",
        "矩阵覆盖会丢最轻边；\n堆里过期记录不跳过\n会被重复累加！",
        "`g[u][v] = w;`（重边覆盖）\n或在 `ans += cur.d;` 后\n才写 `if (vis[u]) continue;`",
        "矩阵：`min(g[u][v], w)`\n堆版：出堆**第一句**写\n`if (vis[u]) continue;`",
        "矩阵取 `min` 防覆盖，\n出堆首句判 `vis`！",
        tone="pink",
    )
    _ftr(s, 46)


def slide_47_pitfalls3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 避坑指南 3/3", "拓扑排序建反边与 Prim 混淆 Dijkstra")
    _add_pitfall_card(
        s, 64, 156, 1152, 232,
        "5", "拓扑排序建反边 / 写错入度自增对象",
        "把“先做谁谁指向谁”\n记反，或加边 `u → v` 时\n顺手写成 `deg[u]++`。",
        "家谱 `i` 的儿子是 `x`：\n误写 `g[x].push_back(i);`\n整张拓扑序完全颠倒！",
        "先驱指向后继 `u → v`：\n`g[u].push_back(v);`\n`deg[v]++;`",
        "谁先谁指谁，\n箭头扎谁谁 `+1`！",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 412, 1152, 232,
        "6", "Prim 把单边权 dis[v] 写成 Dijkstra 路径累加",
        "都用小根堆 + `vis[]`，\n模板长得太像，\n手快多敲了一个加号！",
        "`if (cur.d + ed.w < dis[v])`\n结果求成了最短路树，\n总边权不是最小！",
        "Prim 比较**单边权**：\n`if (!vis[v] && w < dis[v])`\n`dis[v] = w;`",
        "MST 看单边 `w`，\n最短路才加 `dis[u]`！",
        tone="sky",
    )
    _ftr(s, 47)


# =====================================================================
# S48: 本讲小结与练习建议
# =====================================================================
def slide_48_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 小结与练习", "一页回顾第 21 讲核心模型与必刷题单")

    add_card(s, 64, 152, 560, 392, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 176, 504, 32, "本讲三大核心模板速记", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 226, 504, 300, [
        "**Kahn 拓扑排序**：`deg == 0` 入队 → 出队减邻居入度 → `cnt < n` 即有环（`O(n + m)`）。",
        "**变体**：小根堆求字典序最小；按拓扑序做无后效性 **DAG DP**。",
        "**Kruskal**：边升序 + 并查集 `Find(u) != Find(v)`，满 `n - 1` 条停（`O(m log m)`）。",
        "**Prim**：切分定理加点法，\n朴素 `O(n^{2})` / 堆优化 `O((n+m) log n)`。",
    ], size=19.5, space_after=12, line_spacing=1.32)

    add_card(s, 656, 152, 560, 392, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 176, 504, 32, "课后分层必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 222, 504, 260,
        headers=["题号", "题目", "训练重点"],
        rows=[
            ["B3644", "家谱树", "Kahn 入度模板"],
            ["P3366", "最小生成树", "Kruskal + Prim 双解"],
            ["P1113", "杂务", "DAG 最早完工 DP"],
            ["P4017", "最大食物链计数", "DAG 路径方案数"],
            ["P1195", "口袋的天空", "选 n - k 条边"],
        ],
        col_widths=[102, 186, 216],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 494, 504, 34, "下一讲预告：**第 22 讲 最短路（Floyd / Dijkstra / SPFA）**", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 568, 1152, 74, "掌握了 Prim 的小根堆写法，下一讲只需多加**一个加号**，就能立刻通关 Dijkstra！", tone="mint", size=20.5)
    _ftr(s, 48)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_modeling,
        slide_04_dag_def,
        slide_05_indegree,
        slide_06_kahn_idea,
        slide_07_kahn_step1,
        slide_08_kahn_step2,
        slide_09_kahn_step3,
        slide_10_kahn_step4,
        slide_11_kahn_table,
        slide_12_cycle,
        slide_13_b3644_intro,
        slide_14_b3644_code1,
        slide_15_b3644_code2,
        slide_16_b3644_code3,
        slide_17_lex_demo,
        slide_18_lex_code,
        slide_19_dag_dp_idea,
        slide_20_dag_dp_code,
        slide_21_mst_def,
        slide_22_tree_edges,
        slide_23_cut_property,
        slide_24_cut_proof,
        slide_25_kruskal_idea,
        slide_26_kruskal_trace1,
        slide_27_kruskal_trace2,
        slide_28_kruskal_table,
        slide_29_p3366_intro,
        slide_30_kruskal_code1,
        slide_31_kruskal_code2,
        slide_32_kruskal_code3,
        slide_33_kruskal_code4,
        slide_34_prim_idea,
        slide_35_prim_naive1,
        slide_36_prim_naive2,
        slide_37_prim_trace1,
        slide_38_prim_trace2,
        slide_39_prim_table,
        slide_40_prim_code1,
        slide_41_prim_code2,
        slide_42_prim_code3,
        slide_43_prim_code4,
        slide_44_compare,
        slide_45_pitfalls1,
        slide_46_pitfalls2,
        slide_47_pitfalls3,
        slide_48_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
