"""生成第 25 讲 PPTX：背包 DP 全家桶（CinnamoFan 天空浅蓝白主题，52 页课堂投影大字版）."""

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
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 25 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "25-背包DP全家桶.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1048_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxt 1000",
    "#define Maxn 100",
    "using namespace std;",
    "int w[Maxn + 5], v[Maxn + 5];",
    "int dp[Maxt + 5];",
    "int main()",
    "{",
    "    int T, M;",
    "    cin >> T >> M;",
    "    for (int i = 1; i <= M; i++)",
    "        cin >> w[i] >> v[i];",
    "    for (int i = 1; i <= M; i++)",
    "        for (int j = T; j >= w[i]; j--)",
    "            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
    "    cout << dp[T] << '\\n';",
    "    return 0;",
    "}",
]

P1616_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxt 10000000",
    "#define Maxn 10000",
    "using namespace std;",
    "typedef long long ll;",
    "int w[Maxn + 5], v[Maxn + 5];",
    "ll dp[Maxt + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int t, m;",
    "    cin >> t >> m;",
    "    for (int i = 1; i <= m; i++)",
    "        cin >> w[i] >> v[i];",
    "    for (int i = 1; i <= m; i++)",
    "        for (int j = w[i]; j <= t; j++)",
    "            dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
    "    cout << dp[t] << '\\n';",
    "    return 0;",
    "}",
]

P1776_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 40000",
    "using namespace std;",
    "typedef long long ll;",
    "ll dp[Maxw + 5];",
    "void pack(int cw, ll cv, int W)",
    "{",
    "    for (int j = W; j >= cw; j--)",
    "        dp[j] = max(dp[j], dp[j - cw] + cv);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, W;",
    "    cin >> n >> W;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int v, w, m;",
    "        cin >> v >> w >> m;",
    "        for (int k = 1; k <= m; k *= 2)",
    "        {",
    "            ll cw = (ll)k * w;",
    "            if (cw <= W)",
    "                pack((int)cw, (ll)k * v, W);",
    "            m -= k;",
    "        }",
    "        if (m > 0)",
    "        {",
    "            ll cw = (ll)m * w;",
    "            if (cw <= W)",
    "                pack((int)cw, (ll)m * v, W);",
    "        }",
    "    }",
    "    cout << dp[W] << '\\n';",
    "    return 0;",
    "}",
]

MIXED_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 10000",
    "using namespace std;",
    "typedef long long ll;",
    "ll dp[Maxw + 5];",
    "void pack01(int w, ll v, int W)",
    "{",
    "    for (int j = W; j >= w; j--)",
    "        dp[j] = max(dp[j], dp[j - w] + v);",
    "}",
    "void packInf(int w, ll v, int W)",
    "{",
    "    for (int j = w; j <= W; j++)",
    "        dp[j] = max(dp[j], dp[j - w] + v);",
    "}",
    "int main()",
    "{",
    "    int n, W;",
    "    cin >> n >> W;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int w, v, m;",
    "        cin >> w >> v >> m;",
    "        if (m == 0)",
    "            packInf(w, v, W);",
    "        else if (m == 1)",
    "            pack01(w, v, W);",
    "        else",
    "        {",
    "            for (int k = 1; k <= m; k *= 2)",
    "            {",
    "                if ((ll)k * w <= W)",
    "                    pack01(k * w, (ll)k * v, W);",
    "                m -= k;",
    "            }",
    "            if (m > 0 && (ll)m * w <= W)",
    "                pack01(m * w, (ll)m * v, W);",
    "        }",
    "    }",
    "    cout << dp[W] << '\\n';",
    "    return 0;",
    "}",
]

GROUPED_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 1000",
    "#define Maxg 100",
    "using namespace std;",
    "vector<pair<int, int>> grp[Maxg + 5];",
    "int dp[Maxw + 5];",
    "int main()",
    "{",
    "    int W, n, maxG = 0;",
    "    cin >> W >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int w, v, c;",
    "        cin >> w >> v >> c;",
    "        grp[c].push_back({w, v});",
    "        maxG = max(maxG, c);",
    "    }",
    "    for (int c = 1; c <= maxG; c++)",
    "        for (int j = W; j >= 0; j--)",
    "            for (auto p : grp[c])",
    "                if (j >= p.first)",
    "                    dp[j] = max(dp[j],",
    "                        dp[j - p.first] + p.second);",
    "    cout << dp[W] << '\\n';",
    "    return 0;",
    "}",
]

TWO_DIM_COST_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 400",
    "#define Maxm 400",
    "using namespace std;",
    "int dp[Maxw + 5][Maxm + 5];",
    "int main()",
    "{",
    "    int n, W, M;",
    "    cin >> n >> W >> M;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int w, c, v;",
    "        cin >> w >> c >> v;",
    "        for (int j = W; j >= w; j--)",
    "            for (int k = M; k >= c; k--)",
    "                dp[j][k] = max(dp[j][k],",
    "                    dp[j - w][k - c] + v);",
    "    }",
    "    cout << dp[W][M] << '\\n';",
    "    return 0;",
    "}",
]

EXACT_MAX_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 1000",
    "using namespace std;",
    "typedef long long ll;",
    "const ll INF = 1e18;",
    "ll dp[Maxw + 5];",
    "int main()",
    "{",
    "    int n, W;",
    "    cin >> n >> W;",
    "    dp[0] = 0;",
    "    for (int j = 1; j <= W; j++)",
    "        dp[j] = -INF;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int w, v;",
    "        cin >> w >> v;",
    "        for (int j = W; j >= w; j--)",
    "            if (dp[j - w] != -INF)",
    "                dp[j] = max(dp[j], dp[j - w] + v);",
    "    }",
    "    cout << (dp[W] < 0 ? -1 : dp[W]) << '\\n';",
    "    return 0;",
    "}",
]

EXACT_MIN_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 10000",
    "using namespace std;",
    "const int INF = 1e9;",
    "int dp[Maxw + 5];",
    "int main()",
    "{",
    "    int n, W;",
    "    cin >> n >> W;",
    "    dp[0] = 0;",
    "    for (int j = 1; j <= W; j++)",
    "        dp[j] = INF;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int w;",
    "        cin >> w;",
    "        for (int j = w; j <= W; j++)",
    "            if (dp[j - w] != INF)",
    "                dp[j] = min(dp[j], dp[j - w] + 1);",
    "    }",
    "    cout << (dp[W] >= INF ? -1 : dp[W]) << '\\n';",
    "    return 0;",
    "}",
]

COUNT_UNBOUNDED_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxw 5000",
    "using namespace std;",
    "typedef long long ll;",
    "int w[105];",
    "ll comb[Maxw + 5], perm[Maxw + 5];",
    "int main()",
    "{",
    "    int n, V;",
    "    cin >> n >> V;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> w[i];",
    "    comb[0] = perm[0] = 1;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = w[i]; j <= V; j++)",
    "            comb[j] += comb[j - w[i]];",
    "    for (int j = 1; j <= V; j++)",
    "        for (int i = 1; i <= n; i++)",
    "            if (j >= w[i])",
    "                perm[j] += perm[j - w[i]];",
    "    cout << comb[V] << ' ' << perm[V] << '\\n';",
    "    return 0;",
    "}",
]

COUNT_01_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxm 10000",
    "using namespace std;",
    "int dp[Maxm + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    dp[0] = 1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int w;",
    "        cin >> w;",
    "        for (int j = m; j >= w; j--)",
    "            dp[j] += dp[j - w];",
    "    }",
    "    cout << dp[m] << '\\n';",
    "    return 0;",
    "}",
]


# =====================================================================
# 复用布局辅助函数
# =====================================================================
def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.0):
    """代码页右侧上下堆叠双卡片：消除右下空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            slide, x + 20, cy + 14, w - 36, num, title,
            tone=tone, r=19, num_size=17, title_size=22.0,
        )
        add_bullets(
            slide, x + 24, cy + 62, w - 44, h1 - 74, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"],
            space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, cause, counter, right, motto, tone="pink"):
    """结构化四栏避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(
        slide, x + 22, y + 10, w - 44, num, title,
        tone=tone, r=16, num_size=16, title_size=21.5,
    )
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
            size=16, color=tn["text"], bold=True,
            valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 30, bw - 20, band_h - 34, body,
            size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER,
            line_spacing=1.24, code_color=tn["text"],
        )
        cx += bw + gap


def _add_hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _add_ftr(s, pno):
    add_footer(s, pno, TOTAL, LABEL, size=15)


def _add_pill(slide, cx, cy, w, h, text, tone="white", border=None, size=16.0, bold=True):
    """在指定中心点 (cx, cy) 绘制带描边圆角小胶囊标签（用于避让连线/箭头）."""
    tn = T.TONES[tone]
    bcol = border if border is not None else tn["border"]
    add_rect(slide, cx - w / 2.0, cy - h / 2.0, w, h, fill=tn["fill"], border=bcol, border_w=1.3, radius=h / 2.0)
    add_text(
        slide, cx - w / 2.0 + 4, cy - h / 2.0, w - 8, h, text,
        size=size, color=tn["text"], bold=bold,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )


def _tree_node(slide, cx, cy, r, label, tone="sky", size=20.0):
    """圆形树节点（先绘连线/箭头再绘节点，保证严格 Z 序）."""
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.2)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, str(label),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.0, latin_family=T.F_CODE,
    )


def _tree_edge(slide, x1, y1, x2, y2, r, color, label=None, pill_tone="white", pill_border=None, dash=False, width_px=2.4):
    """缩短至圆缘外侧的树边 + 居中圆角胶囊边权标签."""
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist <= 2 * r + 2:
        return
    ux, uy = dx / dist, dy / dist
    sx, sy = x1 + ux * (r + 1.5), y1 + uy * (r + 1.5)
    ex, ey = x2 - ux * (r + 2.5), y2 - uy * (r + 2.5)
    if dash:
        add_line(slide, sx, sy, ex, ey, color=color, width_px=width_px, dash=True)
    else:
        add_arrow(slide, sx, sy, ex, ey, color=color, width_px=width_px)
    if label:
        mx, my = (sx + ex) / 2.0, (sy + ey) / 2.0
        _add_pill(slide, mx, my, 46, 24, label, tone=pill_tone, border=pill_border or color, size=16.0)


# =====================================================================
# 01-04：封面、学习地图与背包家族全景总览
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 25 讲", tone="sky", size=17)

    add_text(s, 72, 206, 630, 146, "背包 DP\n全家桶", size=56, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "Knapsack Dynamic Programming", size=21, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 620, 74,
        "从 01 倒序、完全正序、二进制拆分到分组/二维费用，\n一次打通竞赛 DP 最经典的“容量决策”全家桶！",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.44,
    )

    add_chip(s, 72, 540, 158, 42, "01 与完全", tone="sky", size=17)
    add_chip(s, 244, 540, 164, 42, "多重二进制", tone="mint", size=17)
    add_chip(s, 422, 540, 164, 42, "分组与计数", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 156, 424, 32, "三大循环铁律预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    boxes = [
        ("01 背包（每件最多 1 次）", "内层容量 **倒序**：`j = W → w[i]`", "sky", 206, 76),
        ("完全背包（每件无限次）", "内层容量 **正序**：`j = w[i] → W`", "mint", 296, 76),
        ("多重背包（每件最多 m_{i} 次）", "拆成 `1, 2, 4, ..., rem` 转 **01 背包**", "violet", 386, 76),
        ("分组背包（每组最多 1 件）", "顺序：**组 → 容量倒序 → 组内物品**", "amber", 476, 72),
    ]
    for t1, t2, tone, by, bh in boxes:
        tn = T.TONES[tone]
        add_rect(s, 770, by, 412, bh, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=13)
        add_text(s, 784, by + 8, 384, 28, t1, size=17, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, 784, by + 38, 384, bh - 46, t2, size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=tn["text"])

    add_text(s, 764, 558, 424, 30, "配套：P1048 · P1616 · P1776 · P1757", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "01 · 学习地图", "这一讲学完，彻底搞定六大背包模块")

    cards = [
        ("1", "背包家族全景", "01/完全/多重/混合/分组/二维费用，\n一张全景对比表看懂全貌。", "sky", 64, 150),
        ("2", "01 背包（倒序）", "二维填表手推 + 数值反例讲透\n为何一维必须倒序 `W → w[i]`。", "mint", 456, 150),
        ("3", "完全背包（正序）", "代数化简枚举 `k` 得 `O(nW)`，\n配合 P1616 与 `long long` 防爆。", "violet", 848, 150),
        ("4", "多重与混合背包", "手推 `m=13 → 1+2+4+6` 拆分，\n拿下 P1776《宝物筛选》。", "amber", 64, 368),
        ("5", "分组与二维费用", "剖析三层循环唯一正确顺序，\n掌握双约束 `dp[j][k]` 倒序写法。", "pink", 456, 368),
        ("6", "恰好装满与方案数", "`0` vs `-INF` 初值可达性手推，\n彻底分清组合数 vs 排列数。", "sky", 848, 368),
    ]
    for num, title, body, tone, x, y in cards:
        add_card(s, x, y, 368, 194, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, y + 22, 328, num, title, tone=tone, r=19, num_size=17, title_size=22)
        add_text(s, x + 24, y + 84, 320, 92, body, size=19, color=T.TEXT_SUB, line_spacing=1.45)

    add_callout(s, 64, 588, 1152, 62, "核心学习目标：**每一类背包都能闭眼写出正确循环顺序，绝不靠死背赌运气！**", tone="sky", size=20.5)
    _add_ftr(s, 2)


def slide_03_overview_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "02 · 全家桶总览 (1/2)", "四大基本背包模型全景对比")

    add_table(
        s, 64, 154, 1152, 386,
        headers=["背包模型", "每件上限", "一维循环方向", "核心转化技巧", "时间复杂度"],
        rows=[
            ["**01 背包**", "最多 `1` 件", "外物品 + 内 **倒序**", "保护左侧上一行旧值", "`O(nW)`"],
            ["**完全背包**", "无限件", "外物品 + 内 **正序**", "复用本行左侧新值", "`O(nW)`"],
            ["**多重背包**", "最多 `m_{i}` 件", "拆包后内 **倒序**", "`1, 2, 4, ..., rem` 拆分", "`O(W sum log m_{i})`"],
            ["**混合背包**", "因物而异", "按类型分流调用", "01 / 完全 / 多重三合一", "按最慢项累加"],
        ],
        col_widths=[190, 160, 268, 294, 240],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet", "amber"],
    )

    add_callout(s, 64, 568, 1152, 76, "先记住一条主线：**完全、多重、混合背包本质都在 01 背包上改“循环方向”或“拆物品”！**", tone="mint", size=20.5)
    _add_ftr(s, 3)


def slide_04_overview_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "02 · 全家桶总览 (2/2)", "四大拓展与变形 + 考场选型路线")

    add_table(
        s, 64, 150, 1152, 304,
        headers=["拓展 / 变形", "题目特征", "关键改动", "易错警示"],
        rows=[
            ["**分组背包**", "每组最多选 `1` 件", "组 → 容量倒序 → 组内", "顺序放反变多选"],
            ["**二维费用**", "重量 + 体积双上限", "加一维 `dp[j][k]`", "两维方向都要看清"],
            ["**恰好装满**", "总和必须等于 `W`", "`dp[0]=0`, 其余 `±INF`", "漏判非法态溢出"],
            ["**方案计数**", "问共有多少种凑法", "`dp[0]=1`, `max` 改 `+`", "组合 vs 排列颠倒"],
        ],
        col_widths=[200, 286, 336, 330],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "sky", "amber", "violet"],
    )

    # 选型流程图
    add_card(s, 64, 480, 1152, 166, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 496, 1096, 30, "读题 3 秒定模型：按下面顺序发问", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    nodes = [
        ("1. 问什么？", "最值 vs 方案数", "sky", 96),
        ("2. 约束几维？", "1 维 vs 2 维费用", "mint", 386),
        ("3. 组互斥吗？", "独立 vs 分组最多 1", "violet", 676),
        ("4. 单品几件？", "1 / 无限 / m_{i} 件", "amber", 966),
    ]
    for i in range(3):
        add_arrow(s, nodes[i][3] + 220, 578, nodes[i + 1][3] - 4, 578, color=T.PRIMARY, width_px=2.6)
    for t1, t2, tone, nx in nodes:
        add_flow_node(s, nx, 538, 220, 80, t1, t2, tone=tone, title_size=19, sub_size=16)

    _add_ftr(s, 4)


# =====================================================================
# 05-14：01 背包深度讲解 + P1048《采药》
# =====================================================================
def slide_05_01_def(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "03 · 01 背包 (1/6)", "二维状态定义：每件物品只有“选 / 不选”")

    add_card(s, 64, 152, 554, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 498, 32, "问题建模与状态含义", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 226, 498, 198, [
        "`n` 件物品，背包容量 `W`；第 `i` 件重 `w[i]`、价 `v[i]`。",
        "每件物品 **最多选 1 次**（选或不选，故名 01）。",
        "**`dp_{i,j}`**：前 `i` 件物品、总重 **不超过 `j`** 的最大价值。",
        "初值 `dp_{0, 0..W} = 0`，答案 **`dp_{n, W}`**。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 646, 152, 570, 290, tone="sky", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 674, 178, 514, 32, "状态转移方程（两分支取 max）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 674, 226, 514, 148, [
        "**不选** 第 `i` 件（总成立）：`dp_{i,j} = dp_{i-1,j}`。",
        "**选** 第 `i` 件（仅当 `j ≥ w[i]`）：\n`dp_{i,j} = dp[i-1][j-w[i]] + v[i]`。",
    ], size=19.5, bullet_color=T.TONES["sky"]["strong"], space_after=14)
    add_chip(s, 674, 382, 514, 42, "核心：两个来源都只查上一行 i - 1 ！", tone="mint", size=17)

    add_rect(s, 64, 468, 1152, 92, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.4, radius=14)
    add_text(
        s, 92, 478, 1096, 72,
        "**`dp[i][j] = max(dp[i-1][j],  dp[i-1][j - w[i]] + v[i])`**  （条件：`j ≥ w[i]`）",
        size=24, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(s, 64, 586, 1152, 62, "思考：当 `j < w[i]` 时，这件物品装不下，必须直接继承正上方的 `dp[i - 1][j]`！", tone="sky", size=20)
    _add_ftr(s, 5)


def slide_06_01_trace_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "03 · 01 背包 (2/6)", "二维填表手推 (1/2)：`W=5`，物品 `(2,3) (3,4) (4,5)`")

    add_card(s, 64, 152, 1152, 416, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 1096, 30, "先填 `i = 0, 1, 2` 三行，重点观察 **`dp_{2,5}`** 如何从上一行得到", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    # 先画精确依赖箭头（gap=14 留出水平通道 y=403）
    add_line(s, 342, 396, 342, 403, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_line(s, 342, 403, 558, 403, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_arrow(s, 558, 403, 558, 412, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_arrow(s, 588, 394, 588, 412, color=T.PRIMARY, width_px=2.6)

    add_grid(
        s, 108, 224,
        values=[
            ["0", "0", "0", "0", "0", "0"],
            ["0", "0", "3", "3", "3", "3"],
            ["0", "0", "3", "4", "4", "7"],
        ],
        cell_size=66, gap=14,
        row_labels=["i=0", "i=1", "i=2"],
        col_labels=["j=0", "j=1", "j=2", "j=3", "j=4", "j=5"],
        highlights={
            (1, 2): "amber",
            (1, 5): "sky",
            (2, 5): "mint",
        },
        font_size=22, label_size=16,
    )

    add_card(s, 668, 226, 514, 310, tone="sky", radius=14)
    add_text(s, 696, 248, 458, 32, "逐步拆解 `dp_{2,5}`（`w=3, v=4`）", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 696, 294, 458, 224, [
        "`i = 1` `(w=2, v=3)`：`j ≥ 2` 全为 **`3`**。",
        "算 `dp_{2,5}` 之 **不选**：正上方 `dp_{1,5} = 3`。",
        "算 `dp_{2,5}` 之 **选**：左上方 `dp_{1, 5-3} = dp_{1,2} = 3`，加 `4` 得 **`7`**！",
        "取 `max(3, 7) = 7`（黄 + 蓝 → 绿）。",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.30)

    add_callout(s, 64, 588, 1152, 62, "注意第 2 行 `j = 3`：`dp_{2,3} = max(dp_{1,3}=3, dp_{1,0}+4=4) = 4`（放弃物品 1，改拿物品 2）。", tone="mint", size=19.5)
    _add_ftr(s, 6)


def slide_07_01_trace_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "03 · 01 背包 (3/6)", "二维填表手推 (2/2)：填入第 3 行与方案回溯")

    add_card(s, 64, 152, 1152, 416, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 172, 1096, 30, "加入第 3 件 `(w=4, v=5)`，检查 `dp_{3,4}` 与 **`dp_{3,5}`**", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_grid(
        s, 116, 214,
        values=[
            ["0", "0", "0", "0", "0", "0"],
            ["0", "0", "3", "3", "3", "3"],
            ["0", "0", "3", "4", "4", "7"],
            ["0", "0", "3", "4", "5", "7"],
        ],
        cell_size=68, gap=8,
        row_labels=["i=0", "i=1", "i=2", "i=3"],
        col_labels=["j=0", "j=1", "j=2", "j=3", "j=4", "j=5"],
        highlights={
            (2, 0): "amber",
            (2, 1): "amber",
            (2, 5): "sky",
            (3, 4): "mint",
            (3, 5): "violet",
        },
        font_size=22, label_size=16,
    )

    add_card(s, 668, 220, 514, 322, tone="violet", radius=14)
    add_text(s, 696, 244, 458, 32, "第 3 行更新 + 怎么找选了哪几件？", size=21.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 696, 290, 458, 238, [
        "`dp_{3,4} = max(4, dp_{2,0}+5) = 5`（更优！）。",
        "`dp_{3,5} = max(7, dp_{2,1}+5) = 7`（不选 3）。",
        "**回溯**：`dp_{3,5} == dp_{2,5}` → 未选第 3 件。",
        "`dp_{2,5} ≠ dp_{1,5}` → **选 2**（余 `2`）→ **选 1**（余 `0`）。",
    ], size=19.0, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.30)

    add_callout(s, 64, 588, 1152, 62, "规律总结：**算第 `i` 行时，永远只读取第 `i-1` 行下标 `≤ j` 的格子！**（正是滚动降维的前提）", tone="sky", size=20)
    _add_ftr(s, 7)


def slide_08_01_2d_code(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "03 · 01 背包 (4/6)", "二维写法代码 & 压缩为一维的观察")

    add_code_box(
        s, 64, 150, 680,
        [
            "int dp[Maxn + 5][Maxw + 5];",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    for (int j = 0; j <= W; j++)",
            "    {",
            "        // 先继承不选第 i 件的旧值",
            "        dp[i][j] = dp[i - 1][j];",
            "        // 装得下时再尝试选第 i 件",
            "        if (j >= w[i])",
            "        {",
            "            int take = dp[i - 1][j - w[i]] + v[i];",
            "            dp[i][j] = max(dp[i][j], take);",
            "        }",
            "    }",
            "}",
        ],
        title="knapsack_01_2d.cpp", hl_lines=[7, 9, 11, 12],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 150, 446, 462, 20,
        ("1", "为何二维数组能省掉 i ？", [
            "算第 `i` 行后，`0..i-2` 行不再使用。",
            "每个 `j` 只读 `j` 与 `j-w[i]`（在左侧）。",
            "可覆写在同一条 `dp[0..W]` 上！",
        ], "sky"),
        ("2", "覆盖时的唯一危险", [
            "若先改写左边 `dp[j - w[i]]`，",
            "右边 `dp[j]` 就读不到旧值了！",
            "下一页用具体数字亲眼看看。",
        ], "pink"),
        bullet_size=18.2,
    )
    _add_ftr(s, 8)


def slide_09_01_reverse_ok(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "03 · 01 背包 (5/6)", "深度图解：为何一维 **必须倒序**（正确过程）")

    add_card(s, 64, 150, 1152, 418, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 170, 1096, 30, "实验：初始 `dp = {0,0,0,0,0,0}`，来一件 **`w = 2, v = 3`**，**倒序 `j = 5 → 2`**", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    rows = [
        ("第 1 步 j=5", ["0", "0", "0", "0", "0", "3"], ["slate", "slate", "slate", "amber", "slate", "mint"], "读旧 dp[3]=0 → 0+3=3"),
        ("第 2 步 j=4", ["0", "0", "0", "0", "3", "3"], ["slate", "slate", "amber", "slate", "mint", "sky"], "读旧 dp[2]=0 → 0+3=3"),
        ("第 3 步 j=3", ["0", "0", "0", "3", "3", "3"], ["slate", "amber", "slate", "mint", "sky", "sky"], "读旧 dp[1]=0 → 0+3=3"),
        ("第 4 步 j=2", ["0", "0", "3", "3", "3", "3"], ["amber", "slate", "mint", "sky", "sky", "sky"], "读旧 dp[0]=0 → 0+3=3"),
    ]
    for ridx, (lbl, vals, tones, note) in enumerate(rows):
        ry = 236 + ridx * 78
        add_text(s, 90, ry, 160, 44, lbl, size=18, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_array_strip(
            s, 268, ry, vals, cell_w=76, cell_h=44, gap=10,
            indices=["0", "1", "2", "3", "4", "5"] if ridx == 0 else None,
            tones=tones, size=20, index_size=16,
        )
        add_text(s, 796, ry, 386, 44, note, size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 588, 1152, 62, "√ 每一步读取的 **黄色格** 都在当前格左边、尚未被本轮改写 → 每件物品 **严格最多拿 1 次**！", tone="mint", size=20)
    _add_ftr(s, 9)


def slide_10_01_forward_bug(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "03 · 01 背包 (6/6)", "深度图解：正序为何出错（同一件被拿 2 次！）")

    add_card(s, 64, 150, 1152, 418, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 170, 1096, 30, "对照实验：同样初始全 0、同样物品 **`w = 2, v = 3`**，误写 **正序 `j = 2 → 5`**", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    rows = [
        ("第 1 步 j=2", ["0", "0", "3", "0", "0", "0"], ["amber", "slate", "pink", "slate", "slate", "slate"], "dp[2] 改写成新值 3 !"),
        ("第 2 步 j=3", ["0", "0", "3", "3", "0", "0"], ["slate", "amber", "pink", "sky", "slate", "slate"], "读 dp[1]=0 → 写 3"),
        ("第 3 步 j=4", ["0", "0", "3", "3", "6", "0"], ["slate", "slate", "pink", "slate", "pink", "slate"], "误读新 dp[2]=3 → 3+3=6 !"),
        ("第 4 步 j=5", ["0", "0", "3", "3", "6", "6"], ["slate", "slate", "slate", "pink", "pink", "pink"], "误读新 dp[3]=3 → 3+3=6 !"),
    ]
    for ridx, (lbl, vals, tones, note) in enumerate(rows):
        ry = 236 + ridx * 78
        add_text(s, 90, ry, 160, 44, lbl, size=18, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_array_strip(
            s, 268, ry, vals, cell_w=76, cell_h=44, gap=10,
            indices=["0", "1", "2", "3", "4", "5"] if ridx == 0 else None,
            tones=tones, size=20, index_size=16,
        )
        col = T.TONES["pink"]["text"] if "!" in note else T.TEXT_SUB
        add_text(s, 796, ry, 386, 44, note, size=18.5, color=col, bold=("!" in note), valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 588, 1152, 62, "错因：**左边被第 `i` 件污染成新值，右边又拿它再加 1 次！** 结果 `dp[4]=6` 竟然拿了 **2 件**！", tone="pink", size=20)
    _add_ftr(s, 10)


def slide_11_01_1d_template(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "03 · 一维模板", "01 背包一维压缩：空间从 `O(nW)` 降至 `O(W)`")

    add_code_box(
        s, 64, 154, 1152,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = W; j >= w[i]; j--)",
            "        dp[j] = max(dp[j], dp[j - w[i]] + v[i]);",
            "// j < w[i] 的格子压根不用碰，自动保留上一轮旧值！",
        ],
        title="knapsack_01_1d.cpp", hl_lines=[2, 3],
        size_px=19.0, line_h_px=31.0, head_h=36, pad_y=16, show_ln=False, title_size=16,
    )

    add_table(
        s, 64, 376, 1152, 196,
        headers=["维度对比", "二维写法 `dp[i][j]`", "一维滚动写法 `dp[j]`"],
        rows=[
            ["空间复杂度", "`O(nW)`（`n=1000, W=10000` 需 40 MB）", "`O(W)`（仅 40 KB，差 **1000 倍**！）"],
            ["内层循环方向", "正序或倒序都可以", "**必须倒序** `W → w[i]`"],
            ["适用场景", "需要回溯输出具体选了哪些物品", "竞赛 99% 只问最优值的题"],
        ],
        col_widths=[210, 471, 471],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "sky"],
    )

    add_callout(s, 64, 592, 1152, 58, "细节加分：内层下界直接写 **`j >= w[i]`**，既省去 `if` 判断，也杜绝数组负下标越界！", tone="amber", size=19.5)
    _add_ftr(s, 11)


def slide_12_p1048_intro(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "04 · 例题 1：P1048", "洛谷 P1048《采药》：题意转化与样例手推")

    add_card(s, 64, 152, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目要点（`T ≤ 1000, M ≤ 100`）", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 504, 174, [
        "总采药时间 **`T`**，共有 **`M`** 株不同草药。",
        "第 `i` 株耗时 `w[i]`、价值 `v[i]`，最多采 **1 次**。",
        "求时间不超过 `T` 时的 **最大总价值**。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12)

    add_table(
        s, 656, 152, 560, 260,
        headers=["题目概念", "01 背包对应变量"],
        rows=[
            ["总时间 `T`", "背包容量 `W`"],
            ["草药株数 `M`", "物品个数 `n`"],
            ["采摘耗时 `w[i]`", "物品重量 `w[i]`"],
            ["草药价值 `v[i]`", "物品价值 `v[i]`"],
        ],
        col_widths=[280, 280],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", None],
    )

    add_card(s, 64, 438, 1152, 206, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 460, 1092, 32, "官方样例手推：`T = 70, M = 3`  →  `(71, 100),  (69, 1),  (1, 2)`", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_bullets(s, 104, 508, 1072, 118, [
        "第 1 株耗时 `71 > 70`：装不下，内层 `for (j = 70; j >= 71; j--)` **一次也不执行**。",
        "第 2、3 株：`69 + 1 = 70 ≤ 70`，两株全采 → 总价值 `1 + 2 = 3`（输出 **`3`**）。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)
    _add_ftr(s, 12)


def slide_13_p1048_code_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "04 · P1048 代码 (1/2)", "洛谷 P1048《采药》：数组声明与读入")

    add_code_box(
        s, 64, 152, 680, P1048_CODE[:12],
        title="p1048_herbs (1/2).cpp", hl_lines=[2, 3, 6, 11, 12],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=14, start_ln=1, title_size=16,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "逐行要点解析", [
            "`#define` 给上限多留 `+5` 防越界。",
            "`dp` 开全局数组：C++ 自动清 **`0`**。",
            "先读 `T`（容量）再读 `M`（个数），别写反！",
        ], "sky"),
        ("2", "答案范围检查", [
            "`M ≤ 100`，单株价值 `≤ 100`。",
            "最大总价值 `100 × 100 = 10^{4}`。",
            "`int` 绰绰有余（`2.1 × 10^{9}`）。",
        ], "mint"),
        bullet_size=18.8,
    )

    add_callout(s, 64, 590, 1152, 60, "养成习惯：先算 **答案最大值** 再决定开 `int` 还是 `long long`！（下题 P1616 就会爆 `int`！）", tone="amber", size=19.5)
    _add_ftr(s, 13)


def slide_14_p1048_code_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "04 · P1048 代码 (2/2)", "洛谷 P1048《采药》：倒序转移与核对")

    add_code_box(
        s, 64, 152, 680, P1048_CODE[12:],
        title="p1048_herbs (2/2).cpp", hl_lines=[1, 2, 3, 4],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=16, start_ln=13, title_size=16,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "样例快照核对", [
            "`i=1 (71,100)`：全 `0`（跳过）。",
            "`i=2 (69,1)`：`dp[69]=dp[70]=1`。",
            "`i=3 (1,2)`：`dp[70]=dp[69]+2=3` √",
        ], "mint"),
        ("2", "复杂度与边界", [
            "时间 **`O(MT)`** 约 `10^{5}`，瞬间通过。",
            "空间 **`O(T)`** 约 `4 KB`。",
            "输出用 `'\\n'` 替 `endl` 更快。",
        ], "violet"),
        bullet_size=18.8,
    )

    add_callout(s, 64, 590, 1152, 60, "记忆口诀：**外物品、内倒序、下界 `w[i]`、输出 `dp[T]`** — 拿下竞赛第一道经典 DP！", tone="sky", size=20)
    _add_ftr(s, 14)


# =====================================================================
# 15-21：完全背包深入推导 + P1616《疯狂的采药》
# =====================================================================
def slide_15_unb_naive(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "05 · 完全背包 (1/5)", "无限件物品：为什么朴素枚举 `k` 会超时？")

    add_card(s, 64, 152, 560, 224, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 176, 504, 32, "直觉做法：枚举第 `i` 件拿 `k` 个", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 92, 220, 504, 150, [
        "第 `i` 种数量 **无限**，最多拿 `W / w[i]` 个。",
        "枚举 `k = 0, 1, 2, ...`（`k × w[i] ≤ j`）：",
        "`dp[i][j] = max(dp[i-1][j-kw] + kv)`。",
    ], size=18.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.30)

    add_code_box(
        s, 656, 152, 560,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = 0; j <= W; j++)",
            "        for (int k = 0; k * w[i] <= j; k++)",
            "            dp[i][j] = max(dp[i][j],",
            "              dp[i-1][j-k*w[i]] + k*v[i]);",
        ],
        title="unbounded_naive.cpp", hl_lines=[3],
        size_px=17.5, line_h_px=28.0, head_h=36, pad_y=14, show_ln=False, title_size=15.5,
    )

    add_card(s, 64, 404, 1152, 166, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 426, 1088, 32, "复杂度灾难：三重循环 `O(nW^{2})` !", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 96, 470, 1088, 86, [
        "当 `w[i] = 1` 时，最内层 `k` 要从 `0` 枚举到 `j`，总操作量约 **`n × W × (W / 2)`**。",
        "哪怕 `n = 1000, W = 10000`，运算量高达 **`5 × 10^{10}`** → 彻底 **TLE**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=8)

    add_callout(s, 64, 592, 1152, 58, "下一页看神级代数化简：只需把方程写两行，就能把 **整层 `k` 循环瞬间蒸发！**", tone="sky", size=20)
    _add_ftr(s, 15)


def slide_16_unb_algebra(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "05 · 完全背包 (2/5)", "代数化简：两行式子消掉整个 `k` 循环")

    add_card(s, 64, 152, 1152, 314, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 1096, 32, "把 **`dp_{i, j}`** 与 **`dp_{i, j-w}`** 展开对齐（简记 `w = w[i], v = v[i]`）：", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 92, 224, 1096, 68, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 110, 228, 1060, 60,
        "`dp_{i,j}`    = max( `dp_{i-1,j}` ,  **`dp_{i-1,j-w} + v` ,  `dp_{i-1,j-2w} + 2v` ,  `...`** )",
        size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_rect(s, 92, 306, 1096, 68, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.3, radius=12)
    add_text(
        s, 110, 310, 1060, 60,
        "`dp_{i,j-w}`  = max( **`dp_{i-1,j-w}` ,  `dp_{i-1,j-2w} + v` ,  `dp_{i-1,j-3w} + 2v` ,  `...`** )",
        size=19.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_rect(s, 92, 388, 1096, 62, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=12)
    add_text(
        s, 110, 390, 1060, 58,
        "发现尾巴刚好只差一个 **`+ v`** ！合并得：**`dp_{i,j} = max(dp_{i-1,j},  dp_{i,j-w} + v)`**",
        size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 488, 560, 152, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 508, 508, 28, "对比 01 背包，只差一个下标！", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 90, 546, 508, 76, "01：`dp[i - 1][j - w] + v`（上一行）\n完全：**`dp[i][j - w] + v`**（**当前行**！）", size=19, color=T.TEXT, line_spacing=1.42)

    add_card(s, 656, 488, 560, 152, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 682, 508, 508, 28, "复杂度直接降维打击！", size=20.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 682, 546, 508, 76, "枚举 `k` 的第三层循环彻底消失，\n时间复杂度骤降至 **`O(nW)`**！", size=19, color=T.TEXT, line_spacing=1.42)
    _add_ftr(s, 16)


def slide_unb_2d_vs_1d(prs):
    """新增图解 1：完全背包二维依赖箭头 vs 一维正序复用箭头图."""
    s = add_blank_slide(prs)
    _add_hdr(s, "05 · 完全背包 (3/5)", "图解对照：二维同行依赖 vs 一维正序复用")

    add_rect(s, 64, 144, 1152, 42, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)
    add_text(
        s, 84, 144, 1112, 42,
        "示例：旧行 `i-1` = `{0, 0, 2, 2, 4, 4}`，加入无限物品 **`(w=2, v=3)`**，聚焦计算 **`dp[4]`**",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # ---- 左栏：二维表依赖箭头 ----
    add_card(s, 64, 200, 564, 370, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 86, 214, 520, "1", "二维表 `dp[i][j]` 依赖箭头", tone="sky", r=18, num_size=16, title_size=21.5)

    # 2x6 格子坐标
    gx0, gy0 = 148, 294
    cw, ch, gapx, gapy = 64, 54, 12, 44
    vals_2d = [
        ["0", "0", "2", "2", "4", "4"],
        ["0", "0", "3", "3", "6", "?"],
    ]
    hl_2d = {
        (0, 4): "sky",
        (1, 0): "slate", (1, 1): "slate",
        (1, 2): "mint", (1, 3): "mint",
        (1, 4): "amber",
    }
    for c in range(6):
        cx = gx0 + c * (cw + gapx)
        add_text(
            s, cx, 266, cw, 22, f"j={c}", size=16, color=T.TEXT_MUTED,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    for r, rlbl in enumerate(["i-1", "i"]):
        ry = gy0 + r * (ch + gapy)
        add_text(
            s, 80, ry, 58, ch, rlbl, size=17, color=T.TEXT_SUB, bold=True,
            align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
        for c in range(6):
            cx = gx0 + c * (cw + gapx)
            tk = hl_2d.get((r, c), "white")
            tn = T.TONES[tk]
            shp = add_rect(
                s, cx, ry, cw, ch, fill=tn["fill"],
                border=tn["strong"] if tk != "white" else T.CARD_BORDER,
                border_w=2.2 if (r, c) in ((0, 4), (1, 2), (1, 4)) else 1.3, radius=10,
            )
            add_text(
                s, cx, ry, cw, ch, vals_2d[r][c], size=21,
                color=tn["text"] if tk != "white" else T.TEXT,
                bold=(tk != "white"), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE,
            )

    # 依赖箭头 1：(i, 4) -> (i-1, 4)（上方旧行）
    c4_x = gx0 + 4 * (cw + gapx) + cw / 2.0
    c2_x = gx0 + 2 * (cw + gapx) + cw / 2.0
    r0_bot = gy0 + ch
    r1_top = gy0 + ch + gapy
    r1_bot = r1_top + ch
    add_arrow(s, c4_x, r1_top - 1, c4_x, r0_bot + 2, color=T.PRIMARY, width_px=2.8)
    _add_pill(s, c4_x - 74, (r0_bot + r1_top) / 2.0, 120, 28, "查上方 = 4", tone="white", border=T.PRIMARY, size=16)

    # 依赖箭头 2：(i, 4) -> (i, 2)（同行左侧新值）
    u_y = r1_bot + 26
    add_line(s, c4_x, r1_bot + 1, c4_x, u_y, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_line(s, c4_x, u_y, c2_x, u_y, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_arrow(s, c2_x, u_y, c2_x, r1_bot + 2, color=T.TONES["mint"]["strong"], width_px=2.8)
    _add_pill(s, (c2_x + c4_x) / 2.0, u_y, 134, 28, "查同行 (+3)", tone="mint", border=T.TONES["mint"]["strong"], size=16)

    add_text(
        s, 84, 512, 524, 42,
        "`dp[i][4] = max(上方 4,  同行 3 + 3) = 6`",
        size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # ---- 右栏：一维正序原地复用箭头 ----
    add_card(s, 652, 200, 564, 370, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 674, 214, 520, "2", "一维正序 `dp[j]` 原地复用", tone="mint", r=18, num_size=16, title_size=21.5)

    # 顶部正序扫盘指示箭头
    add_arrow(s, 712, 268, 1156, 268, color=T.TONES["mint"]["strong"], width_px=2.6)
    _add_pill(s, 934, 268, 250, 28, "正序扫盘  j = 2 → 5", tone="mint", border=T.TONES["mint"]["strong"], size=16)

    # 1D 数组条（算 j=4 时刻：j=2,3 已改写为本轮新值 3）
    rx0, ry0 = 695, 348
    rcw, rch, rgap = 68, 54, 14
    add_text(s, rx0 + 2 * 82 - 2, 294, 154, 22, "已更新(新值)", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, rx0 + 4 * 82 - 2, 294, 154, 22, "待更新(旧值)", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_array_strip(
        s, rx0, ry0, ["0", "0", "3", "3", "6", "4"],
        cell_w=rcw, cell_h=rch, gap=rgap,
        indices=["j=0", "j=1", "j=2", "j=3", "j=4", "j=5"],
        tones=["slate", "slate", "mint", "mint", "amber", "slate"],
        size=21, index_size=16,
    )

    # 复用箭头：j=4 -> j=2（读到的 dp[2] 恰好已是本轮新值 3）
    rc2_x = rx0 + 2 * (rcw + rgap) + rcw / 2.0
    rc4_x = rx0 + 4 * (rcw + rgap) + rcw / 2.0
    ru_y = ry0 + rch + 32
    add_line(s, rc4_x, ry0 + rch + 1, rc4_x, ru_y, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_line(s, rc4_x, ru_y, rc2_x, ru_y, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_arrow(s, rc2_x, ru_y, rc2_x, ry0 + rch + 2, color=T.TONES["mint"]["strong"], width_px=2.8)
    _add_pill(s, (rc2_x + rc4_x) / 2.0, ru_y, 138, 28, "读新 dp[2]=3", tone="mint", border=T.TONES["mint"]["strong"], size=16)

    # 两个小说明标签
    _add_pill(s, 804, 474, 248, 34, "dp[2] 已覆盖为 3 (新)", tone="mint", border=T.TONES["mint"]["border"], size=16)
    _add_pill(s, 1066, 474, 244, 34, "dp[4] 原 4 → 写 6", tone="amber", border=T.TONES["amber"]["border"], size=16)

    add_text(
        s, 674, 512, 520, 42,
        "`dp[4] = max(原 4,  新 dp[2] + 3) = 6`",
        size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # ---- 底部鲜明对比条：01 倒序 vs 完全正序 ----
    add_callout(
        s, 64, 586, 564, 68,
        "01 倒序 (`j = 5 → 2`)：算 `j=4` 时 `dp[2]` 仍是旧 `2`\n`max(4, 2 + 3) = 5`（最多拿 **1 件**）",
        tone="sky", size=17.5,
    )
    add_callout(
        s, 652, 586, 564, 68,
        "完全正序 (`j = 2 → 5`)：算 `j=4` 时 `dp[2]` 已是新 `3`\n`max(4, 3 + 3) = 6`（自动拿 **2 件**）",
        tone="mint", size=17.5,
    )
    _add_ftr(s, 17)


def slide_17_unb_forward(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "05 · 完全背包 (4/5)", "链式叠加示例：为何能自动拿 1、2、3 件？")

    add_card(s, 64, 152, 1152, 156, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_bullets(s, 96, 174, 1088, 116, [
        "01 背包需要 **上一行旧值** `dp[i-1][j-w]` → 必须 **倒序** 保护左侧旧值。",
        "完全背包恰好需要 **当前行新值** `dp[i][j-w]` → 必须 **正序 `w[i] → W`** 让左侧先更新！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    add_card(s, 64, 334, 1152, 238, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 354, 1096, 28, "示例：只有 1 种物品 `(w=2, v=3)`，`W = 6`，正序 **`j = 2 → 6`** 自动连续叠加！", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 精确居中 U 型链式箭头：j=0(310) -> j=2(530) -> j=4(750) -> j=6(970)
    for x1, x2, col in [
        (310, 524, T.PRIMARY),
        (536, 744, T.TONES["mint"]["strong"]),
        (756, 970, T.TONES["violet"]["strong"]),
    ]:
        add_line(s, x1, 478, x1, 502, color=col, width_px=2.6)
        add_line(s, x1, 502, x2, 502, color=col, width_px=2.6)
        add_arrow(s, x2, 502, x2, 480, color=col, width_px=2.6)

    add_array_strip(
        s, 0, 424, ["0", "0", "3", "3", "6", "6", "9"],
        cell_w=96, cell_h=54, gap=14,
        indices=["j=0", "j=1", "j=2(1件)", "j=3", "j=4(2件)", "j=5", "j=6(3件)"],
        tones=["slate", "white", "sky", "white", "mint", "white", "violet"],
        size=22, index_size=16, center_in=(64, 1152),
    )

    add_text(s, 372, 509, 96, 26, "+3", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 592, 509, 96, 26, "+3", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 812, 509, 96, 26, "+3", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 590, 1152, 60, "链式叠加：`dp[0]=0 → dp[2]=3 → dp[4]=6 → dp[6]=9`，**同一件物品想拿几件就自动拿几件！**", tone="mint", size=20)
    _add_ftr(s, 18)


def slide_18_01_vs_unb(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "05 · 完全背包 (5/5)", "01 背包 vs 完全背包：只差一个循环方向！")

    add_card(s, 64, 152, 560, 232, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 172, 504, 28, "01 背包（倒序 `j--`）", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 208, 504,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = W; j >= w[i]; j--)",
            "        dp[j] = max(dp[j],",
            "            dp[j - w[i]] + v[i]);",
        ],
        title="01_knapsack.cpp", hl_lines=[2],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )

    add_card(s, 656, 152, 560, 232, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 172, 504, 28, "完全背包（正序 `j++`）", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 208, 504,
        [
            "for (int i = 1; i <= n; i++)",
            "    for (int j = w[i]; j <= W; j++)",
            "        dp[j] = max(dp[j],",
            "            dp[j - w[i]] + v[i]);",
        ],
        title="unbounded.cpp", hl_lines=[2],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )

    add_table(
        s, 64, 404, 1152, 244,
        headers=["对比维度", "01 背包", "完全背包"],
        rows=[
            ["每件物品上限", "最多选 **1 件**", "可以选 **无限件**"],
            ["内层循环方向", "**倒序** `j = W → w[i]`", "**正序** `j = w[i] → W`"],
            ["读取的状态含义", "上一层旧值 `dp[i-1][j - w[i]]`", "本层新值 `dp[i][j - w[i]]`"],
            ["时间 / 空间复杂度", "`O(nW)` / `O(W)`", "`O(nW)` / `O(W)`"],
        ],
        col_widths=[270, 441, 441],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "amber", "sky", None],
    )
    _add_ftr(s, 19)


def slide_19_p1616_intro(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "06 · 例题 2：P1616", "洛谷 P1616《疯狂的采药》：容量 `10^{7}` 与防爆 `int`")

    add_card(s, 64, 152, 560, 274, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 32, "对比 P1048 的两处变化", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 92, 226, 504, 184, [
        "每种草药可以 **无限次采摘** → 完全背包！",
        "数据：`t≤10^{7}, m≤10^{4}`（题保 `m×t≤10^{7}`）。",
        "最大答案可达 **`10^{7} × 10^{4} = 10^{11}`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 152, 560, 274, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 32, "两个必查工程细节", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 224, 504, 190, [
        "**必须开 `ll`**：`int` 最大 `2.1×10^{9}`，存不下 `10^{11}`！",
        "**算内存**：`ll dp[10^{7}+5]` 约 `80 MB`（限 `128 MB`）。",
        "关同步：`sync_with_stdio(false); cin.tie(0);`。",
    ], size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.30)

    add_callout(
        s, 64, 464, 1152, 156,
        "官方样例：`t = 70, m = 3`，三株草药 `(71, 100),  (69, 1),  (1, 2)`\n第 1 株耗时 `71 > 70` 无法采；第 3 株每秒赚 `2` 元最划算，疯狂采 **70 次** → 输出 **`140`**！",
        tone="mint", size=20.5,
    )
    _add_ftr(s, 20)


def slide_20_p1616_code_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "06 · P1616 代码 (1/2)", "洛谷 P1616《疯狂的采药》：`ll` 数组与快读")

    add_code_box(
        s, 64, 152, 680, P1616_CODE[:11],
        title="p1616_crazy (1/2).cpp", hl_lines=[2, 5, 7, 10, 11],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=14, start_ln=1, title_size=16,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "数组内存精算", [
            "`dp[10^{7} + 5]` 用 `ll` 占 `8` 字节/格。",
            "合计约 **`80 MB`** < 题目 `128 MB`。",
            "全局开数组，避免放在栈上直接 RE！",
        ], "pink"),
        ("2", "为什么 `w[], v[]` 可用 `int`", [
            "`w[i], v[i] ≤ 10^{4}`，`int` 足够。",
            "只有累计总价值的 `dp[]` 会超 `int`。",
            "相加时 `ll + int` 会自动提升为 `ll`。",
        ], "sky"),
        bullet_size=18.5,
    )

    add_callout(s, 64, 590, 1152, 60, "提醒：开了 `ios::sync_with_stdio(false)` 后，不要再混用 `scanf / printf`！", tone="amber", size=19.5)
    _add_ftr(s, 21)


def slide_21_p1616_code_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "06 · P1616 代码 (2/2)", "洛谷 P1616《疯狂的采药》：正序转移与输出")

    add_code_box(
        s, 64, 152, 680, P1616_CODE[11:],
        title="p1616_crazy (2/2).cpp", hl_lines=[6, 7, 8],
        size_px=18.0, line_h_px=29.5, head_h=36, pad_y=14, start_ln=12, title_size=16,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "与 P1048 的核心对比", [
            "17 行：倒序改成 **`j = w[i] → t`**。",
            "这一行改动，让草药从最多 1 次变无限次！",
            "下界 `w[i]` 自动跳过耗时 `> t` 的草药。",
        ], "mint"),
        ("2", "样例状态核对", [
            "`i=1 (71,100)`：跳过。",
            "`i=2 (69,1)`：`dp[69..70] = 1`。",
            "`i=3 (1,2)`：`dp[1]=2, dp[2]=4, ..., dp[70]=140` √",
        ], "violet"),
        bullet_size=18.5,
    )

    add_callout(s, 64, 590, 1152, 60, "避坑提醒：就算单品价值小，容量 `10^{7}` 时 `dp` 也必须开 **`long long`**，否则直接 WA！", tone="pink", size=19.5)
    _add_ftr(s, 22)


# =====================================================================
# 22-29：多重背包二进制拆分 + P1776《宝物筛选》
# =====================================================================
def slide_22_mult_naive(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "07 · 多重背包 (1/4)", "每件最多 `m_{i}` 次：朴素拆包为何 TLE？")

    add_card(s, 64, 152, 560, 268, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 178, 504, 32, "问题定义", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 92, 224, 504, 180, [
        "`n` 种物品，背包总容量 `W`。",
        "第 `i` 种物品重 `w[i]`、价 `v[i]`，**最多选 `m_{i}` 件**。",
        "既不是只能 1 件，也不是无限件 — 夹在中间！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 656, 152, 560, 268, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 32, "朴素想法：复制成 `m_{i}` 个物品", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 224, 504, 180, [
        "把第 `i` 种直接拆成 **`m_{i}`** 个相同的 01 物品。",
        "总复杂度变成 **`O(W sum m_{i})`**。",
        "若 `sum m_{i}=10^{5}, W=4×10^{4}` → **`4×10^{9}`** TLE！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 64, 448, 1152, 118, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 466, 1088, 82,
        "核心突破口：想拿 `13` 件物品，**一定要逐个打包成 13 个“1 件包”吗？**\n其实只要按 **`2` 的幂次** 捆成 4 个大包裹，就能自由拼出 **`0 ~ 13` 任意整数**！",
        size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_callout(s, 64, 590, 1152, 60, "效果：`m_{i} = 10^{5}` 原本要拆 **`100000` 包**，二进制拆分后只要 **`17` 包**（提速 **5882 倍**！）", tone="mint", size=20)
    _add_ftr(s, 23)


def slide_23_mult_binary(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "07 · 多重背包 (2/4)", "二进制拆分原理：`1, 2, 4, ..., 2^{k}, rem`")

    add_card(s, 64, 152, 1152, 232, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 174, 1096, 30, "以 **`m = 13`** 为例：按 `1, 2, 4` 倍增扣除，最后剩下余数 **`rem = 6`**", size=21.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    bars = [
        (197, 64, "1", "sky"),
        (279, 128, "2", "mint"),
        (425, 256, "4", "violet"),
        (699, 384, "rem = 6  (13-1-2-4)", "amber"),
    ]
    for bx, bw, txt, tone in bars:
        tn = T.TONES[tone]
        add_rect(s, bx, 232, bw, 68, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=11)
        add_text(s, bx, 232, bw, 68, txt, size=22 if bw < 400 else 20, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 92, 322, 1096, 40, "把每个大包裹当成一件独立的 01 物品（重量 `k × w`，价值 `k × v`），全部丢进 **01 背包**！", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 64, 410, 560, 160, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 90, 428, 508, 30, "为何一定不漏？", size=21, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 90, 466, 508, 86, "前 `k+1` 个幂次 `{1, 2, ..., 2^{k}}` 可凑出 **`[0, 2^{k+1}-1]`**。\n加上余数 `rem` 后，覆盖区间扩为 **`[0, m]`**！", size=18.5, color=T.TEXT, line_spacing=1.38)

    add_card(s, 656, 410, 560, 160, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 682, 428, 508, 30, "为何一定不超？", size=21, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 682, 466, 508, 86, "全部包裹的总件数之和 **严格等于 `m`**！\n哪怕所有包裹全选，也绝不会超过上限 `m`。", size=18.5, color=T.TEXT, line_spacing=1.38)

    add_callout(s, 64, 592, 1152, 58, "提醒：不是直接按二进制位拆！`m = 13 (1101)_{2}` 拆的是 `1, 2, 4, 6`，**不是 `1, 4, 8`**（后者凑不出 2）！", tone="pink", size=19.5)
    _add_ftr(s, 24)


def slide_24_mult_verify13(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "07 · 多重背包 (3/4)", "手推验证：`1, 2, 4, 6` 精确覆盖 `0 ~ 13`")

    add_table(
        s, 64, 150, 558, 326,
        headers=["目标件数", "选取包裹组合", "覆盖范围"],
        rows=[
            ["`0 ~ 3`", "`∅, 1, 2, 1+2`", "只用 `{1, 2}`"],
            ["`4 ~ 7`", "`4, 4+1, 4+2, 4+1+2`", "加 `4` 凑满 `0..7`"],
            ["`8 ~ 10`", "`6+2, 6+1+2, 6+4`", "加 `rem=6`"],
            ["`11 ~ 13`", "`6+4+1, 6+4+2, 全选`", "封顶恰好 `13`"],
        ],
        col_widths=[126, 250, 182],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet", "amber"],
    )

    add_table(
        s, 658, 150, 558, 326,
        headers=["原数量 `m`", "拆出的包裹大小", "包数"],
        rows=[
            ["`10`", "`1, 2, 4, 3`", "**4 包**"],
            ["`13`", "`1, 2, 4, 6`", "**4 包**"],
            ["`100`", "`1, 2, 4, 8, 16, 32, 37`", "**7 包**"],
            ["`10^{5}`", "`1, 2, ..., 32768, 34465`", "**17 包**"],
        ],
        col_widths=[120, 318, 120],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", "violet"],
    )

    add_card(s, 64, 500, 1152, 148, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 520, 1088, 30, "小疑问：像 `6` 既可以选 `6`，也可以选 `2 + 4`，有影响吗？", size=21, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 96, 560, 1088, 66,
        "**对求最值（`max / min`）完全没影响！** 同一种选法多算一次答案不变；\n但注意：**不能用二进制拆分求“方案数”**（会把 `6` 和 `2+4` 重复计成 2 种！）。",
        size=19.0, color=T.TEXT, line_spacing=1.38,
    )
    _add_ftr(s, 25)


def slide_25_mult_template(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "07 · 多重背包 (4/4)", "边拆边做模板：零额外数组 + 防溢出判断")

    add_code_box(
        s, 64, 152, 680,
        [
            "for (int k = 1; k <= m; k *= 2)",
            "{",
            "    ll cw = (ll)k * w, cv = (ll)k * v;",
            "    if (cw <= W)",
            "        for (int j = W; j >= cw; j--)",
            "            dp[j] = max(dp[j], dp[j - cw] + cv);",
            "    m -= k;",
            "}",
            "if (m > 0)",
            "{",
            "    ll cw = (ll)m * w, cv = (ll)m * v;",
            "    if (cw <= W)",
            "        for (int j = W; j >= cw; j--)",
            "            dp[j] = max(dp[j], dp[j - cw] + cv);",
            "}",
        ],
        title="binary_split_inplace.cpp", hl_lines=[1, 3, 4, 7, 9],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 460, 20,
        ("1", "推荐“边拆边做”！", [
            "相比先存进 `w2[], v2[]` 再 DP：",
            "**无需开额外数组**，杜绝开小 RE！",
            "若要先存数组，开足 **`n × 18`** 以上。",
        ], "mint"),
        ("2", "两个防爆关键点", [
            "先写 `(ll)k * w` 防 `int` 乘爆！",
            "先判 **`if (cw <= W)`**：超重包直接跳过，既安全又加速！",
        ], "pink"),
        bullet_size=18.5,
    )
    _add_ftr(s, 26)


def slide_26_p1776_intro(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "08 · 例题 3：P1776", "洛谷 P1776《宝物筛选》：读入顺序陷阱与样例表")

    add_card(s, 64, 150, 1152, 108, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(
        s, 94, 166, 1092, 76,
        "题意：`n ≤ 100` 种宝物，总承重 **`W ≤ 4 × 10^{4}`**，求最大总价值。\n注意读入顺序是 **`v  w  m`（价值、重量、数量）** — 先 `v` 后 `w`，最容易看错！",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_table(
        s, 64, 282, 1152, 276,
        headers=["宝物编号", "输入 `(v, w, m)`", "二进制拆包数量", "最优选择件数", "贡献 (重 / 价)"],
        rows=[
            ["1", "`v=3, w=9, m=3`", "`1, 2`", "0 件", "0 / 0"],
            ["2", "`v=5, w=9, m=1`", "`1`", "1 件", "9 / 5"],
            ["3", "`v=9, w=4, m=2`", "`1, 1`", "2 件", "8 / 18"],
            ["4", "`v=8, w=1, m=3`", "`1, 2`", "3 件", "3 / 24"],
        ],
        col_widths=[120, 276, 256, 210, 290],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", "violet"],
    )

    add_callout(s, 64, 586, 1152, 64, "官方样例 `n = 4, W = 20`：总重量 `9 + 8 + 3 = 20`，总价值 `5 + 18 + 24 = 47` → 输出 **`47`**！", tone="mint", size=20.5)
    _add_ftr(s, 27)


def slide_27_p1776_code_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "08 · P1776 代码 (1/3)", "洛谷 P1776：全局数组与 `pack()` 封装")

    add_code_box(
        s, 64, 152, 680, P1776_CODE[:12],
        title="p1776_treasure (1/3).cpp", hl_lines=[2, 5, 6, 8, 9],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "封装 `pack()` 的好处", [
            "主循环和余数 `rem` 都调用 01 背包。",
            "只写一次，杜绝两处复制粘贴写反！",
        ], "violet"),
        ("2", "类型设计细节", [
            "`cw` 为包裹重量，`≤ W`，可用 `int`。",
            "`cv` 与 `dp[]` 用 **`ll`** 防总价值爆 `int`。",
        ], "sky"),
        bullet_size=19.0,
    )

    add_callout(s, 64, 590, 1152, 60, "工程习惯：一段逻辑出现 **2 次** 就抽成小函数，考场调试速度快一倍！", tone="sky", size=20)
    _add_ftr(s, 28)


def slide_28_p1776_code_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "08 · P1776 代码 (2/3)", "洛谷 P1776：读入顺序与倍增拆分")

    add_code_box(
        s, 64, 152, 680, P1776_CODE[12:27],
        title="p1776_treasure (2/3).cpp", hl_lines=[8, 9, 11, 13, 14],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=13, title_size=16,
    )

    _add_dual_cards(
        s, 770, 152, 446, 456, 20,
        ("1", "逐轮跟踪 `m = 13`", [
            "`k = 1 ≤ 13` → 打包 `1`, `m = 12`。",
            "`k = 2 ≤ 12` → 打包 `2`, `m = 10`。",
            "`k = 4 ≤ 10` → 打包 `4`, `m = 6`。",
            "`k = 8 > 6` → **退出循环**，剩 **`m = 6`**！",
        ], "amber"),
        ("2", "易错行高亮", [
            "第 20 行：`cin >> v >> w >> m;`（**先 v 后 w**）。",
            "第 23 行：先转 `(ll)k * w` 再判 `<= W`。",
        ], "pink"),
        bullet_size=18.2,
    )
    _add_ftr(s, 29)


def slide_29_p1776_code_3(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "08 · P1776 代码 (3/3)", "洛谷 P1776：余数 `rem` 收尾与复杂度")

    add_code_box(
        s, 64, 152, 680, P1776_CODE[27:],
        title="p1776_treasure (3/3).cpp", hl_lines=[1, 3, 5, 8],
        size_px=18.5, line_h_px=30.0, head_h=36, pad_y=14, start_ln=28, title_size=16,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "为什么 `if (m > 0)` 不能删？", [
            "`m = 13` 退出循环时还有 **`6` 件** 未处理。",
            "漏写这段 → 最多只能选 `7` 件，直接 **WA**！",
            "`m = 7` 时恰好扣光，`m == 0` 自动跳过。",
        ], "pink"),
        ("2", "复杂度总评", [
            "时间：**`O(W sum log m_{i})`**。",
            "`n=100, W=40000, m_{i}=10^{5}` 时：",
            "包数 `1700`，运算 **`6.8×10^{7}`**（可过）。",
        ], "mint"),
        bullet_size=18.8,
    )

    add_callout(s, 64, 590, 1152, 60, "进阶预告：若 `W sum log m_{i}` 仍然卡常，可使用 **单调队列优化多重背包** 做到严格 `O(nW)`！", tone="violet", size=19.5)
    _add_ftr(s, 30)


# =====================================================================
# 30-37：混合背包、分组背包、二维费用背包
# =====================================================================
def slide_30_mixed(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "09 · 混合背包", "三种物品混在一题：按 `m_{i}` 分流调用即可")

    add_code_box(
        s, 64, 150, 680,
        [
            "if (m == 0)                // 无限件 → 完全",
            "    packInf(w, v, W);",
            "else if (m == 1)           // 1 件 → 01",
            "    pack01(w, v, W);",
            "else                       // m 件 → 多重",
            "{",
            "    for (int k = 1; k <= m; k *= 2)",
            "    {",
            "        if ((ll)k * w <= W)",
            "            pack01(k * w, (ll)k * v, W);",
            "        m -= k;",
            "    }",
            "    if (m > 0 && (ll)m * w <= W)",
            "        pack01(m * w, (ll)m * v, W);",
            "}",
        ],
        title="mixed_knapsack_core.cpp", hl_lines=[1, 3, 5, 10, 14],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 150, 446, 460, 20,
        ("1", "三合一怎么配合？", [
            "`pack01`：容量倒序 `W → w`。",
            "`packInf`：容量正序 `w → W`。",
            "外层按物品逐个处理，**互不干扰**！",
        ], "sky"),
        ("2", "审题注意约定符号", [
            "有的题用 `m = 0` 表示无限件。",
            "也有的题用 `m = -1` 表示无限件。",
            "看清题意再写分支，别写死常数！",
        ], "amber"),
        bullet_size=18.8,
    )
    _add_ftr(s, 31)


def slide_31_grouped_intro(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "10 · 分组背包 (1/5)", "每组最多选 1 件：三层循环顺序铁律")

    add_card(s, 64, 152, 560, 250, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 178, 504, 32, "问题模型（洛谷 P1757）", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 224, 504, 166, [
        "物品分成若干组，组内物品 **互相冲突**。",
        "每一组 **最多选 1 件**（也可以 1 件都不选）。",
        "可以把“这一整组”看成 **一个超级决策**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 152, 560, 250, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "唯一正确的三层循环顺序", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_flow_node(s, 688, 232, 152, 74, "第 1 层", "枚举组 c", tone="sky", title_size=18, sub_size=16)
    add_arrow(s, 844, 269, 864, 269, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 868, 232, 156, 74, "第 2 层", "容量倒序 j--", tone="mint", title_size=18, sub_size=15.5)
    add_arrow(s, 1028, 269, 1048, 269, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 1052, 232, 144, 74, "第 3 层", "组内物品", tone="violet", title_size=18, sub_size=16)
    add_text(s, 684, 326, 504, 58, "先定死容量 `j`，再从上一组的旧 `dp[j - w]` 中\n**挑一个最好的组内成员** 更新 `dp[j]`！", size=17.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_rect(s, 64, 434, 1152, 102, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.4, radius=14)
    add_text(
        s, 92, 446, 1096, 78,
        "**`dp[c][j] = max(dp[c-1][j],  max{ dp[c-1][j - w[p]] + v[p] | p 在组 c })`**",
        size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(s, 64, 568, 1152, 74, "为什么 `j` 必须放在组内循环的外面？**确保组内所有候选物品读取的都是“上一组”的旧值！**", tone="amber", size=20)
    _add_ftr(s, 32)


def slide_32_grouped_wrong(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "10 · 分组背包 (2/5)", "反例手推：放错循环顺序会把同组当多选！")

    add_card(s, 64, 152, 1152, 92, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 94, 162, 1092, 72,
        "反例：容量 `W = 5`，**同一组** 内有两件物品：`A = (w=2, v=3)`，`B = (w=3, v=4)`。\n规定同组最多选 1 件，所以正确答案只能是 **`max(3, 4) = 4`**！",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_table(
        s, 64, 270, 1152, 276,
        headers=["三层循环顺序", "算到 `dp[5]` 时发生的事", "结果 `dp[5]`", "结论"],
        rows=[
            ["**组 → 容量倒序 → 组内**", "先算 `dp[5]`：比 `dp[3]+3=3` 和 `dp[2]+4=4`", "**`4`**", "√ 正确"],
            ["组 → 组内 → 容量倒序", "先 `A` 改写 `dp[2]=3`，再 `B` 读 `dp[2]+4`", "`7`（错！）", "退化成 01"],
            ["组 → 容量正序 → 组内", "`dp[2]=3` 先更新，算 `dp[5]` 时误读新 `dp[2]`", "`7`（错！）", "同组多选"],
        ],
        col_widths=[306, 496, 170, 180],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "pink", "amber"],
    )

    add_callout(s, 64, 574, 1152, 74, "记忆金句：**分组背包口诀 = “组 → 容倒 → 物品”**，倒数两层只要一换，立刻变 01 背包全 WA！", tone="pink", size=20)
    _add_ftr(s, 33)


def slide_grouped_color(prs):
    """新增图解 2：分组背包正确三层循环 vs 错序涂色对比图."""
    s = add_blank_slide(prs)
    _add_hdr(s, "10 · 分组背包 (3/5)", "涂色对比：正确三层循环 vs 错序同组双选")

    add_rect(s, 64, 144, 1152, 42, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)
    add_text(
        s, 84, 144, 1112, 42,
        "例子：组 1 含 **`A = (w=2, v=3)`** 与 **`B = (w=2, v=4)`**，容量 **`W = 4`**（正解只能选 1 件 = **`4`**！）",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 共享格子参数
    cw, ch, gap = 56, 44, 8
    idx_labels = ["j=0", "j=1", "j=2", "j=3", "j=4"]

    # ---- 左栏：正确顺序（组 → 容量倒序 → 组内物品） ----
    add_card(s, 64, 200, 564, 372, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 86, 214, 520, "√", "正确：组 → 容量倒序 → 组内", tone="mint", r=18, num_size=17, title_size=21)

    lx = 200
    ly0, ly1, ly2 = 290, 366, 462
    add_text(s, 82, ly0, 108, ch, "初始(组0)", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, lx, ly0, ["0", "0", "0", "0", "0"], cell_w=cw, cell_h=ch, gap=gap, indices=idx_labels, tones=["slate"] * 5, size=19, index_size=16)
    add_text(s, 522, ly0, 90, ch, "全旧值", size=16.5, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 82, ly1, 108, ch, "算 j=4", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, lx, ly1, ["0", "0", "0", "0", "4"], cell_w=cw, cell_h=ch, gap=gap, tones=["slate", "slate", "slate", "slate", "mint"], size=19)
    add_text(s, 522, ly1, 90, ch, "取 B=4", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    # U 型箭头：j=4 -> j=2（A、B 都读纯净旧值 dp[2]=0）
    lc2 = lx + 2 * (cw + gap) + cw / 2.0
    lc4 = lx + 4 * (cw + gap) + cw / 2.0
    u_y = ly1 + ch + 16
    add_line(s, lc4, ly1 + ch + 1, lc4, u_y, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_line(s, lc4, u_y, lc2, u_y, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, lc2, u_y, lc2, ly1 + ch + 2, color=T.TONES["mint"]["strong"], width_px=2.6)
    _add_pill(s, (lc2 + lc4) / 2.0, u_y + 18, 210, 24, "A,B 都读旧 dp[2]=0", tone="mint", border=T.TONES["mint"]["strong"], size=16)

    add_text(s, 82, ly2 + 6, 108, ch, "j=3,2 后", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, lx, ly2 + 6, ["0", "0", "4", "4", "4"], cell_w=cw, cell_h=ch, gap=gap, tones=["slate", "slate", "mint", "mint", "mint"], size=19)
    add_text(s, 522, ly2 + 6, 90, ch, "全互斥", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    _add_pill(s, 346, 540, 504, 38, "√ 最终 dp[4] = 4（仅选 B，严格同组互斥）", tone="mint", border=T.TONES["mint"]["strong"], size=17)

    # ---- 右栏：错序（组 → 组内物品 → 容量倒序） ----
    add_card(s, 652, 200, 564, 372, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 674, 214, 520, "×", "错序：组 → 组内 → 容量倒序", tone="pink", r=18, num_size=17, title_size=21)

    rx = 788
    add_text(s, 670, ly0, 108, ch, "初始(组0)", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, rx, ly0, ["0", "0", "0", "0", "0"], cell_w=cw, cell_h=ch, gap=gap, indices=idx_labels, tones=["slate"] * 5, size=19, index_size=16)
    add_text(s, 1110, ly0, 90, ch, "全旧值", size=16.5, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE)

    # 先画斜向污染箭头（在 Row 1 和 Row 2 之间，严格不压节点）
    rc2 = rx + 2 * (cw + gap) + cw / 2.0
    rc4 = rx + 4 * (cw + gap) + cw / 2.0
    add_arrow(s, rc2, ly1 + ch + 2, rc4, ly2 + 4, color=T.TONES["pink"]["strong"], width_px=2.8)
    _add_pill(s, (rc2 + rc4) / 2.0, (ly1 + ch + ly2 + 6) / 2.0, 180, 26, "B 误读含A: 3+4=7", tone="pink", border=T.TONES["pink"]["strong"], size=16)

    add_text(s, 670, ly1, 108, ch, "扫完 A", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, rx, ly1, ["0", "0", "3", "3", "3"], cell_w=cw, cell_h=ch, gap=gap, tones=["slate", "slate", "pink", "pink", "pink"], size=19)
    add_text(s, 1110, ly1, 90, ch, "粉=含 A", size=16.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 670, ly2 + 6, 108, ch, "扫完 B", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, rx, ly2 + 6, ["0", "0", "4", "4", "7"], cell_w=cw, cell_h=ch, gap=gap, tones=["slate", "slate", "amber", "amber", "pink"], size=19)
    add_text(s, 1110, ly2 + 6, 90, ch, "A+B 错!", size=16.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    _add_pill(s, 934, 540, 504, 38, "× 最终 dp[4] = 7（同组 A 与 B 被双选！）", tone="pink", border=T.TONES["pink"]["strong"], size=17)

    add_callout(
        s, 64, 588, 1152, 62,
        "涂色本质：物品 A 提前把 `dp[2]` 染成 **组 1 新值（粉色）**，物品 B 再从粉色格转移 → 退化成 **01 背包同组多选**！",
        tone="amber", size=19.5,
    )
    _add_ftr(s, 34)


def slide_33_grouped_code_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "10 · 分组背包 (4/5)", "P1757 模板代码 (1/2)：按组号打包存入")

    add_code_box(
        s, 64, 152, 680, GROUPED_CODE[:14],
        title="p1757_grouped (1/2).cpp", hl_lines=[5, 6, 13, 14],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 456, 20,
        ("1", "用 `vector` 按组分类", [
            "`grp[c]` 存第 `c` 组所有 `{w, v}`。",
            "边读边记录最大组号 `maxG`。",
            "若某组编号为空，`grp[c]` 空着自动跳过！",
        ], "sky"),
        ("2", "洛谷 P1757 注意", [
            "题目读入是 **`W n`**（先容量再物品数）。",
            "组号范围 `≤ 100`，`Maxg` 开够并 `+5`。",
            "别忘用 `maxG` 代替固定的组数。",
        ], "amber"),
        bullet_size=18.2,
    )
    _add_ftr(s, 35)


def slide_34_grouped_code_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "10 · 分组背包 (5/5)", "P1757 模板代码 (2/2)：三层循环核心转移")

    add_code_box(
        s, 64, 152, 680, GROUPED_CODE[14:],
        title="p1757_grouped (2/2).cpp", hl_lines=[4, 5, 6, 7, 8, 9],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=15, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "逐行检查下界", [
            "第 19 行到 **`j >= 0`**（同组 `w` 不同）。",
            "第 21 行判 `j >= p.first` 防负下标。",
            "复杂度 **`O(W × n)`**。",
        ], "mint"),
        ("2", "为什么不会超组？", [
            "第 `c` 组内所有 `p` 都读 `dp[j-p.first]`。",
            "因为 `j` 倒序，左侧全是 **`c-1` 组旧值**！",
        ], "violet"),
        bullet_size=18.5,
    )

    add_callout(s, 64, 590, 1152, 60, "拓展：**多重背包** 其实也可以看作分组背包的特例 — 第 `i` 组放“选 `1, 2, ..., m_{i}` 件”！", tone="sky", size=19.5)
    _add_ftr(s, 36)


def slide_35_2dcost_intro(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "11 · 二维费用 (1/4)", "重量 + 体积双限制：给 `dp` 多开一维")

    add_card(s, 64, 152, 560, 270, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "经典场景（如洛谷 P1507）", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 504, 182, [
        "每个物品有 **两种消耗**：重量 `w[i]` 和体积 `c[i]`。",
        "背包同时受两个上限约束：重量 **`≤ W`** 且体积 **`≤ M`**。",
        "状态定义：**`dp_{j,k}`** = 重 `≤ j`、体积 `≤ k` 时的最大价值。",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 656, 152, 560, 270, tone="sky", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 684, 178, 504, 32, "两维循环方向怎么确定？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 224, 504, 182, [
        "每件最多选 1 次（01 型）：**`j` 倒序，`k` 也倒序！**",
        "每件无限选（完全型）：**`j` 正序，`k` 也正序！**",
        "特例：第二维 `c[i] = 1` 就是“**最多选 `M` 件物品**”！",
    ], size=19.0, bullet_color=T.TONES["sky"]["strong"], space_after=10)

    add_rect(s, 64, 450, 1152, 108, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.5, radius=14)
    add_text(
        s, 92, 464, 1096, 80,
        "**`dp[j][k] = max(dp[j][k],  dp[j - w[i]][k - c[i]] + v[i])`**\n（时间复杂度 **`O(n × W × M)`** · 空间复杂度 **`O(W × M)`**）",
        size=21, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_callout(s, 64, 586, 1152, 62, "提示：看到“最多装 `k` 件、总重量 `≤ W`”别慌 — 它只是把 **件数 `k`** 当成第二维费用！", tone="amber", size=20)
    _add_ftr(s, 37)


def slide_2dcost_grid(prs):
    """新增图解 4：二维费用背包 (j, k) 平面双倒序转移网格图."""
    s = add_blank_slide(prs)
    _add_hdr(s, "11 · 二维费用 (2/4)", "网格图解：`(j, k)` 平面双倒序斜向转移")

    # ---- 左栏：4x4 原生向量转移网格 ----
    add_card(s, 64, 150, 604, 424, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 84, 162, 564, 28,
        "容量 `V=3, M=3` · 物品 **`(v=1, m=1)`** · 扫盘步序 `#1 → #9`",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    gx0, gy0 = 196, 224
    csz, ggap = 58, 24
    step = csz + ggap  # 82
    grid_vals = [
        ["旧", "旧", "旧", "旧"],
        ["旧", "#9", "#8", "#7"],
        ["旧", "#6", "旧#5", "#4"],
        ["旧", "#3", "#2", "#1"],
    ]
    grid_tones = {
        (0, 0): "slate", (0, 1): "slate", (0, 2): "slate", (0, 3): "slate",
        (1, 0): "slate", (2, 0): "slate", (3, 0): "slate",
        (1, 1): "sky",
        (2, 2): "mint",
        (3, 3): "amber",
    }

    # 列坐标标签 k=0..3
    for k in range(4):
        cx = gx0 + k * step
        add_text(
            s, cx, 196, csz, 22, f"k={k}", size=16, color=T.TEXT_MUTED,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    # 行坐标标签 j=0..3 + 网格方块
    for j in range(4):
        ry = gy0 + j * step
        add_text(
            s, 134, ry, 52, csz, f"j={j}", size=16, color=T.TEXT_MUTED,
            align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
        for k in range(4):
            cx = gx0 + k * step
            tk = grid_tones.get((j, k), "white")
            tn = T.TONES[tk]
            is_focus = (j, k) in ((2, 2), (3, 3))
            add_rect(
                s, cx, ry, csz, csz, fill=tn["fill"],
                border=tn["strong"] if tk != "white" else T.CARD_BORDER,
                border_w=2.4 if is_focus else (1.8 if tk != "white" else 1.2),
                radius=10,
            )
            add_text(
                s, cx, ry, csz, csz, grid_vals[j][k],
                size=16.5 if "旧#" in grid_vals[j][k] else 18,
                color=tn["text"] if tk != "white" else T.TEXT_SUB,
                bold=(tk != "white"), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            )

    # 辅斜向箭头：展示全盘一致的左上依赖方向
    def _diag_arrow(j_src, k_src, j_dst, k_dst, color, width_px):
        sx = gx0 + k_src * step + 2
        sy = gy0 + j_src * step + 2
        ex = gx0 + k_dst * step + csz - 2
        ey = gy0 + j_dst * step + csz - 2
        add_arrow(s, sx, sy, ex, ey, color=color, width_px=width_px)

    _diag_arrow(3, 2, 2, 1, T.PRIMARY_LIGHT, 2.0)
    _diag_arrow(2, 2, 1, 1, T.PRIMARY_LIGHT, 2.0)
    # 主斜向依赖箭头：(3, 3) -> (2, 2)
    _diag_arrow(3, 3, 2, 2, T.TONES["amber"]["strong"], 3.2)

    # 扫盘方向轴箭头：右侧 j 倒序 ↑ 与底部 k 倒序 ←
    add_arrow(s, 526, gy0 + 3 * step + csz / 2.0, 526, gy0 + 1 * step + csz / 2.0, color=T.PRIMARY, width_px=2.8)
    _add_pill(s, 592, gy0 + 2 * step + csz / 2.0, 114, 28, "j: 3→1 倒", tone="sky", border=T.PRIMARY, size=16)

    add_arrow(s, gx0 + 3 * step + csz / 2.0, 548, gx0 + 1 * step + csz / 2.0, 548, color=T.TONES["mint"]["strong"], width_px=2.8)
    _add_pill(s, 228, 548, 126, 28, "k: 3→1 倒", tone="mint", border=T.TONES["mint"]["strong"], size=16)

    # ---- 右栏：上下双说明卡 ----
    _add_dual_cards(
        s, 692, 150, 524, 424, 20,
        ("1", "为何箭头 100% 指向旧格？", [
            "外层 `j` 从 `3→1`，内层 `k` 从 `3→1`。",
            "算 `#1(3,3)` 时，斜左上 `(2,2)` 排在 **`#5`**，\n比 `#1` 晚算 → **必为真实旧值**！",
            "全部格子的箭头都朝 **左上 `↖`**。",
        ], "sky"),
        ("2", "为什么两维都要倒序？", [
            "橙格 = 当前 `#1`，绿格 = 所读旧格，灰 = 边界旧。",
            "当某件物品 **`v=0`** 或 **`m=0`** 时，\n依赖会退化为 **正左** 或 **正上**！",
            "双倒序同时封死斜上 / 正左 / 正上。",
        ], "amber"),
        bullet_size=17.8,
    )

    add_callout(
        s, 64, 590, 1152, 60,
        "平面几何结论：双倒序让“已写区域”始终停在右下角，`(j - v, k - m)` 永远落在左上角 **未改写旧区**！",
        tone="mint", size=19.5,
    )
    _add_ftr(s, 38)


def slide_36_2dcost_code_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "11 · 二维费用 (3/4)", "二维费用完整代码 (1/2)：数组与输入")

    add_code_box(
        s, 64, 152, 680, TWO_DIM_COST_CODE[:12],
        title="knapsack_2d_cost (1/2).cpp", hl_lines=[2, 3, 5, 8, 9],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=14, start_ln=1, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "空间提前估算", [
            "`405×405` 的 `int` 约 `0.65 MB`（安全）。",
            "若 `W, M = 5000`，二维数组 `100 MB`！",
            "做题先乘一乘 `W × M × sizeof`。",
        ], "amber"),
        ("2", "为什么不用存 `w[], c[]`", [
            "因为采用 **边读边 DP** 的滚动写法。",
            "每个物品读进来更新完就扔，极省内存。",
        ], "mint"),
        bullet_size=18.8,
    )

    add_callout(s, 64, 590, 1152, 60, "注意：**二维费用背包**（两个容量） ≠ **二维数组 01 背包**（`i` + 容量 `j`），千万别搞混！", tone="pink", size=19.5)
    _add_ftr(s, 39)


def slide_37_2dcost_code_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "11 · 二维费用 (4/4)", "二维费用完整代码 (2/2)：双倒序转移")

    add_code_box(
        s, 64, 152, 680, TWO_DIM_COST_CODE[12:],
        title="knapsack_2d_cost (2/2).cpp", hl_lines=[2, 3, 4, 5, 7],
        size_px=18.5, line_h_px=30.5, head_h=36, pad_y=14, start_ln=13, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 418, 20,
        ("1", "两层倒序先后无所谓", [
            "`j` 在外或 `k` 在外完全等价。",
            "唯一铁律：**两个维度都必须是倒序**！",
            "两维同时满足 `j-w≤j, k-c≤k`。",
        ], "sky"),
        ("2", "样例自测核对", [
            "限制 `W=5, M=4`，`(2,2,3), (3,2,4)`。",
            "两件全拿：`w=5, c=4` → 价值 **`7`** √",
        ], "mint"),
        bullet_size=18.8,
    )

    add_callout(s, 64, 590, 1152, 60, "举一反三：如果有 **三维限制**（重量 + 体积 + 数量），照样加一维并三重倒序即可！", tone="violet", size=19.5)
    _add_ftr(s, 40)


# =====================================================================
# 38-46：背包两大核心变形（恰好装满 + 方案数计数）
# =====================================================================
def slide_38_exact_table(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "12 · 变形一：恰好装满", "“不超过 `W`” vs “恰好装满 `W`”：全在初值！")

    add_table(
        s, 64, 152, 1152, 260,
        headers=["题目要求", "`dp[0]`", "`dp[1..W]`", "答案位置", "无解判定"],
        rows=[
            ["**不超过 `W`** 的最大价值", "`0`", "`0`", "`dp[W]`", "空背包必合法"],
            ["**恰好装满 `W`** 的最大价值", "`0`", "**`-INF`**（`-10^{18}`）", "`dp[W]`", "`dp[W] < 0`"],
            ["**恰好装满 `W`** 的最小代价", "`0`", "**`+INF`**（`10^{9}`）", "`dp[W]`", "`dp[W] ≥ INF`"],
        ],
        col_widths=[310, 120, 290, 152, 280],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "pink", "amber"],
    )

    add_card(s, 64, 440, 1152, 126, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 460, 1088, 30, "本质原理：为什么设 `±INF` 就自动保证了“恰好”？", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 96, 498, 1088, 56,
        "初始只有容量 **`0`** 合法（什么都不装，价值/代价为 0）。**其它容量必须从合法状态转移而来**，\n凑不到的容量永远保持 **`±INF`**，绝不会冒充合法解！",
        size=19.0, color=T.TEXT, line_spacing=1.35,
    )

    add_callout(s, 64, 588, 1152, 62, "硬性规则：转移前必须加 **`if (dp[j - w] != -INF)`**（或 `!= INF`），防非法态被加上 `v` 后误判合法！", tone="pink", size=19.5)
    _add_ftr(s, 41)


def slide_39_exact_trace(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "12 · 恰好装满手推", "可达性手推：`W = 5`，01 物品 `(w=2,v=3), (w=4,v=5)`")

    add_card(s, 64, 152, 1152, 416, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 1096, 28, "观察只有 **偶容量 `0, 2, 4`** 可达，奇容量 **`1, 3, 5`** 全程保持 `-∞`！", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    rows = [
        ("初始状态", ["0", "-∞", "-∞", "-∞", "-∞", "-∞"], ["mint", "slate", "slate", "slate", "slate", "slate"], "仅 dp[0] 合法"),
        ("放入 (2, 3)", ["0", "-∞", "3", "-∞", "-∞", "-∞"], ["mint", "slate", "sky", "slate", "slate", "slate"], "从 0→2 转移成功"),
        ("放入 (4, 5)", ["0", "-∞", "3", "-∞", "5", "-∞"], ["mint", "slate", "sky", "slate", "violet", "slate"], "从 0→4 转移成功"),
    ]
    for ridx, (lbl, vals, tones, note) in enumerate(rows):
        ry = 240 + ridx * 94
        add_text(s, 92, ry, 160, 52, lbl, size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_array_strip(
            s, 266, ry, vals, cell_w=82, cell_h=52, gap=10,
            indices=["j=0", "j=1", "j=2", "j=3", "j=4", "j=5"] if ridx == 0 else None,
            tones=tones, size=20, index_size=16,
        )
        add_text(s, 830, ry, 356, 52, note, size=19, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 92, 520, 1096, 30, "最终 `dp[5] = -∞` → 输出 **无解 (`-1`)**！ 若问“恰好装满 `4`”，答案是 **`dp[4] = 5`**！", size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 590, 1152, 60, "如果是 **不超过 `5`** 的问题：`dp[0..5]` 全 `0`，则 `dp[5] = 5`（装 4 剩 1 也算合法）！", tone="amber", size=19.5)
    _add_ftr(s, 42)


def slide_40_exact_code_max(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "12 · 恰好装满代码 (1/2)", "恰好装满最大价值（01 背包 + `-INF`）")

    add_code_box(
        s, 64, 150, 680, EXACT_MAX_CODE[10:],
        title="exact_fill_max.cpp", hl_lines=[1, 3, 9, 10, 12],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=11, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 150, 446, 456, 20,
        ("1", "关键三件套", [
            "`dp[0] = 0`，`dp[1..W] = -INF`。",
            "转移前判 **`dp[j - w] != -INF`**。",
            "输出前判 **`dp[W] < 0`** → 无解输出 `-1`。",
        ], "pink"),
        ("2", "防坑提示", [
            "若物品价值可能为负：无解判断要写 **`dp[W] == -INF`**（或 `<= -INF/2`）！",
            "前 10 行：`const ll INF = 1e18; ll dp[Maxw+5];`",
        ], "amber"),
        bullet_size=18.5,
    )
    _add_ftr(s, 43)


def slide_41_exact_code_min(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "12 · 恰好装满代码 (2/2)", "恰好装满最少物品数（完全背包 + `+INF`）")

    add_code_box(
        s, 64, 150, 680, EXACT_MIN_CODE[9:],
        title="exact_fill_min.cpp", hl_lines=[1, 3, 8, 9, 10, 12],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=12, start_ln=10, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 150, 446, 456, 20,
        ("1", "这就是 LC 322《零钱兑换》！", [
            "每种硬币无限枚 → **正序 `w → W`**。",
            "转移：`min(dp[j], dp[j-w] + 1)`。",
            "前 9 行：`const int INF=1e9; int dp[..];`",
        ], "mint"),
        ("2", "为何用 `1e9` 不用 `INT_MAX`？", [
            "`INT_MAX + 1` 会 **整数溢出变负数**！",
            "`1e9 + 1` 仍在 `int` 范围内，安全！",
            "如果代价太大，统一用 `ll INF = 1e18`。",
        ], "sky"),
        bullet_size=18.5,
    )
    _add_ftr(s, 44)


def slide_42_count_intro(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "13 · 变形二：方案数", "求凑出总和 `V` 的方案数：**组合 vs 排列**")

    add_card(s, 64, 152, 560, 286, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 504, 30, "组合数（不计顺序：`1+2` 与 `2+1` 算 1 种）", size=20, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 214, 504,
        [
            "dp[0] = 1;",
            "for (int i = 1; i <= n; i++)      // 外物品",
            "    for (int j = w[i]; j <= V; j++) // 内容量",
            "        dp[j] += dp[j - w[i]];",
        ],
        title="count_combinations.cpp", hl_lines=[2, 3],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=12, show_ln=False, title_size=15,
    )
    add_text(s, 92, 392, 504, 34, "硬币 `{1, 2}` 凑 `3` → `1+1+1,  1+2`（**2 种**）", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 286, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 174, 504, 30, "排列数（计顺序：`1+2` 与 `2+1` 算 2 种）", size=20, color=T.TONES["violet"]["text"], bold=True)
    add_code_box(
        s, 684, 214, 504,
        [
            "dp[0] = 1;",
            "for (int j = 1; j <= V; j++)      // 外容量",
            "    for (int i = 1; i <= n; i++)  // 内物品",
            "        if (j >= w[i])",
            "            dp[j] += dp[j - w[i]];",
        ],
        title="count_permutations.cpp", hl_lines=[2, 3],
        size_px=17.5, line_h_px=24.0, head_h=34, pad_y=10, show_ln=False, title_size=15,
    )
    add_text(s, 684, 396, 504, 32, "`{1, 2}` 凑 `3` → `1+1+1, 1+2, 2+1`（**3 种**）", size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 468, 1152, 156,
        "为什么只换两层 `for` 顺序，答案就从 **2** 变成 **3**？\n• **外物品、内容量**：先放完所有 `1` 再放 `2`，硬性按编号排好序 → **不会出现 `2 + 1`** → 组合数！\n• **外容量、内物品**：每个容量末尾都能接 `1` 或 `2` → **`1+2` 和 `2+1` 都会生成** → 排列数！",
        tone="amber", size=19.5,
    )
    _add_ftr(s, 45)


def slide_count_tree(prs):
    """新增图解 3：硬币凑总和 {1, 2} 凑 3 — 组合数 vs 排列数方案分叉树图."""
    s = add_blank_slide(prs)
    _add_hdr(s, "13 · 方案分叉树图", "硬币 `{1, 2}` 凑 `3`：组合 2 种 vs 排列 3 种")

    r = 22

    # ---- 左树：组合数（外物品 → 内容量） ----
    add_card(s, 64, 148, 564, 426, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 86, 162, 520, "2", "组合数（外物品 → 内容量）", tone="sky", r=18, num_size=16, title_size=21)
    add_text(
        s, 84, 204, 524, 24,
        "阶段 `1` 全做完再做 `2`：只准沿 `1 → 2` 生成",
        size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 先画边（保证 Z 序）
    _tree_edge(s, 346, 260, 242, 344, r, T.PRIMARY, label="+1", pill_tone="white", pill_border=T.PRIMARY)
    _tree_edge(s, 346, 260, 476, 344, r, T.TONES["slate"]["strong"], label="+2", pill_tone="slate", pill_border=T.TONES["slate"]["strong"])
    _tree_edge(s, 242, 344, 162, 430, r, T.PRIMARY, label="+1", pill_tone="white", pill_border=T.PRIMARY)
    _tree_edge(s, 242, 344, 322, 430, r, T.TONES["mint"]["strong"], label="+2", pill_tone="mint", pill_border=T.TONES["mint"]["strong"])
    _tree_edge(s, 162, 430, 162, 514, r, T.TONES["mint"]["strong"], label=None)
    _add_pill(s, 126, 472, 46, 24, "+1", tone="mint", border=T.TONES["mint"]["strong"], size=16)
    # 禁止回头分支（虚线）
    add_line(s, 476, 344 + r + 1, 476, 412, color=T.TONES["slate"]["strong"], width_px=2.0, dash=True)
    _add_pill(s, 476, 384, 46, 22, "+1", tone="slate", border=T.TONES["slate"]["strong"], size=16)
    _add_pill(s, 476, 430, 148, 34, "× 禁回头选 1", tone="pink", border=T.TONES["pink"]["border"], size=16)
    add_text(s, 402, 452, 148, 22, "(+2 → 4 超 3)", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 后画节点圆（Z 序顶层）
    _tree_node(s, 346, 260, r, "0", tone="sky")
    _tree_node(s, 242, 344, r, "1", tone="sky")
    _tree_node(s, 476, 344, r, "2", tone="slate")
    _tree_node(s, 162, 430, r, "2", tone="sky")
    _tree_node(s, 322, 430, r, "3", tone="mint")
    _tree_node(s, 162, 514, r, "3", tone="mint")

    # 叶节点计数标签
    _add_pill(s, 262, 514, 134, 30, "#1: 1+1+1", tone="mint", border=T.TONES["mint"]["strong"], size=16)
    _add_pill(s, 322, 472, 108, 28, "#2: 1+2", tone="mint", border=T.TONES["mint"]["strong"], size=16)
    _add_pill(s, 492, 530, 212, 36, "共 2 种组合 √", tone="sky", border=T.PRIMARY, size=17)

    # ---- 右树：排列数（外容量 → 内物品） ----
    add_card(s, 652, 148, 564, 426, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 674, 162, 520, "3", "排列数（外容量 → 内物品）", tone="violet", r=18, num_size=16, title_size=21)
    add_text(
        s, 672, 204, 524, 24,
        "每步都能接 `+1` 或 `+2`：不同顺序都会生成",
        size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    dx = 588
    _tree_edge(s, 346 + dx, 260, 242 + dx, 344, r, T.TONES["violet"]["strong"], label="+1", pill_tone="white", pill_border=T.TONES["violet"]["strong"])
    _tree_edge(s, 346 + dx, 260, 476 + dx, 344, r, T.TONES["pink"]["strong"], label="+2", pill_tone="pink", pill_border=T.TONES["pink"]["strong"])
    _tree_edge(s, 242 + dx, 344, 162 + dx, 430, r, T.TONES["violet"]["strong"], label="+1", pill_tone="white", pill_border=T.TONES["violet"]["strong"])
    _tree_edge(s, 242 + dx, 344, 322 + dx, 430, r, T.TONES["violet"]["strong"], label="+2", pill_tone="white", pill_border=T.TONES["violet"]["strong"])
    _tree_edge(s, 162 + dx, 430, 162 + dx, 514, r, T.TONES["violet"]["strong"], label=None)
    _add_pill(s, 126 + dx, 472, 46, 24, "+1", tone="white", border=T.TONES["violet"]["strong"], size=16)
    _tree_edge(s, 476 + dx, 344, 476 + dx, 430, r, T.TONES["pink"]["strong"], label=None)
    _add_pill(s, 512 + dx, 386, 46, 24, "+1", tone="pink", border=T.TONES["pink"]["strong"], size=16)

    _tree_node(s, 346 + dx, 260, r, "0", tone="violet")
    _tree_node(s, 242 + dx, 344, r, "1", tone="violet")
    _tree_node(s, 476 + dx, 344, r, "2", tone="pink")
    _tree_node(s, 162 + dx, 430, r, "2", tone="violet")
    _tree_node(s, 322 + dx, 430, r, "3", tone="violet")
    _tree_node(s, 476 + dx, 430, r, "3", tone="pink")
    _tree_node(s, 162 + dx, 514, r, "3", tone="violet")

    # 叶节点计数标签
    _add_pill(s, 262 + dx, 514, 134, 30, "#1: 1+1+1", tone="violet", border=T.TONES["violet"]["strong"], size=16)
    _add_pill(s, 322 + dx, 472, 108, 28, "#2: 1+2", tone="violet", border=T.TONES["violet"]["strong"], size=16)
    _add_pill(s, 476 + dx, 472, 152, 28, "#3: 2+1 (多出)", tone="pink", border=T.TONES["pink"]["strong"], size=16)
    _add_pill(s, 492 + dx, 530, 212, 36, "共 3 种排列", tone="violet", border=T.TONES["violet"]["strong"], size=17)

    add_callout(
        s, 64, 590, 1152, 60,
        "唯一差别就在右侧 **粉色分支**：外物品封死了“先 `2` 后 `1`”的回头路，所以 `comb[3] = 2`、`perm[3] = 3`！",
        tone="amber", size=19.5,
    )
    _add_ftr(s, 46)


def slide_43_count_comb_trace(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "13 · 计数手推 (1/2)", "组合数：`{1, 2}` 凑 `3`（外物品、内容量）")

    add_card(s, 64, 152, 1152, 314, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 1096, 28, "初值 `dp = {1, 0, 0, 0}`；按硬币顺序依次解锁：", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_table(
        s, 92, 218, 1096, 224,
        headers=["外层阶段", "`dp[0]`", "`dp[1]`", "`dp[2]`", "`dp[3]`", "凑出的实际方案（`dp[3]`）"],
        rows=[
            ["初始", "`1`", "`0`", "`0`", "`0`", "仅空集 `{}` 算 `1` 种"],
            ["处理硬币 `1`", "`1`", "`1`", "`1`", "`1`", "`(1+1+1)`"],
            ["处理硬币 `2`", "`1`", "`1`", "`2`", "**`2`**", "`(1+1+1),  (1+2)`"],
        ],
        col_widths=[180, 108, 108, 108, 108, 484],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint"],
    )

    add_callout(
        s, 64, 496, 1152, 134,
        "看清 `dp[3]` 的变化：`dp[3] = 1（原有，不含 2） + dp[3-2]（= dp[1] = 1，只在 1 后面接一个 2） = 2`！\n因为 `2` 是在 **`1` 彻底处理完之后** 才加入的，所以永远不可能在 `2` 后面再接 `1` → **LC 518 零钱兑换 II**！",
        tone="sky", size=19.5,
    )
    _add_ftr(s, 47)


def slide_44_count_perm_trace(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "13 · 计数手推 (2/2)", "排列数：`{1, 2}` 凑 `3`（外容量、内物品）")

    add_card(s, 64, 152, 1152, 344, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 174, 1096, 28, "初值 `dp = {1, 0, 0, 0}`；按容量 `j = 1 → 3` 逐个计算：", size=20, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_table(
        s, 92, 218, 1096, 254,
        headers=["容量 `j`", "尝试末尾接 `1`", "尝试末尾接 `2`", "`dp[j]`", "凑出的全部有序方案"],
        rows=[
            ["`j = 1`", "`+ dp[0] = 1`", "不够", "**`1`**", "`1`"],
            ["`j = 2`", "`+ dp[1] = 1`", "`+ dp[0] = 1`", "**`2`**", "`1+1,  2`"],
            ["`j = 3`", "`+ dp[2] = 2`", "`+ dp[1] = 1`", "**`3`**", "`1+1+1,  2+1,  1+2`"],
        ],
        col_widths=[120, 210, 210, 110, 446],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet"],
    )

    add_callout(
        s, 64, 524, 1152, 112,
        "关键看 `j = 3`：接 `1` 把 **`2` 变成 `2+1`**，接 `2` 把 **`1` 变成 `1+2`** → 两种顺序全算进去了！\n这就是 **LC 377《组合总和 IV》**（虽然题目名字叫“组合”，实际考的是 **排列数**！）。",
        tone="violet", size=19.5,
    )
    _add_ftr(s, 48)


def slide_45_count_code_both(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "13 · 计数代码 (1/2)", "同一组硬币：同时输出组合数与排列数")

    add_code_box(
        s, 64, 150, 680, COUNT_UNBOUNDED_CODE[8:],
        title="count_ways_demo.cpp", hl_lines=[5, 6, 7, 8, 9, 10, 11, 12],
        size_px=17.5, line_h_px=25.0, head_h=36, pad_y=12, start_ln=9, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 150, 446, 456, 20,
        ("1", "样例输入 / 输出", [
            "输入：`n = 2, V = 3`，硬币 `1 2`。",
            "输出：**`2 3`**（组合 `2`，排列 `3`）。",
            "输入：`n = 3, V = 5`，硬币 `1 2 5`。",
            "输出：**`4 9`**！",
        ], "mint"),
        ("2", "防爆与取模提醒", [
            "方案数增长是指数级的（非常快！）。",
            "题目通常要求 `% 10^{9} + 7` 或开 `ll` / `ull`。",
            "别忘了 `comb[0] = perm[0] = 1`！",
        ], "pink"),
        bullet_size=18.5,
    )
    _add_ftr(s, 49)


def slide_46_count_code_01(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "13 · 计数代码 (2/2)", "01 背包方案数模板（洛谷 P1164《小A点菜》）")

    add_code_box(
        s, 64, 150, 680, COUNT_01_CODE[4:],
        title="p1164_order_dishes.cpp", hl_lines=[5, 10, 11],
        size_px=17.5, line_h_px=25.0, head_h=36, pad_y=12, start_ln=5, title_size=15.5,
    )

    _add_dual_cards(
        s, 770, 150, 446, 456, 20,
        ("1", "每道菜只能点 1 次", [
            "外层枚举菜，内层容量 **倒序 `m → w`**。",
            "初值 **`dp[0] = 1`**（0 元恰好 1 种不点菜）。",
            "转移把 `max` 换成 **`+=`** 即可。",
        ], "sky"),
        ("2", "样例自检", [
            "预算 `m = 4`，`4` 道菜价格 `1 1 2 2`。",
            "凑 4 元：`1+1+2(第3)`, `1+1+2(第4)`, `2+2`。",
            "输出 **`3`** 种方案 √",
        ], "mint"),
        bullet_size=18.5,
    )
    _add_ftr(s, 50)


# =====================================================================
# 47-52：三页 4 段式避坑卡 + 选型速查 + 总结与题单
# =====================================================================
def slide_47_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "14 · 避坑卡 (1/3)", "常见避坑卡：循环方向、余数与数组大小")

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "01 背包与完全背包循环方向写反",
        "一维滚动时没想清\n要读旧值还是新值",
        "01 写成 `j = w → W`\n完全写成 `j = W → w`",
        "01 倒序 `j = W → w`\n完全正序 `j = w → W`",
        "01 倒保旧\n完全正复用",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "多重背包二进制拆分漏放余数 `rem`",
        "`k *= 2` 退出循环后\n直接忽略剩余 `m`",
        "`m = 13` 只拆 `1,2,4`\n漏掉了最后 `6` 件",
        "`if (m > 0)` 补一次\n`pack(m * w, m * v)`",
        "倍增扣完后\n必查 m > 0",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "先存拆包数组时总物品数开小 RE",
        "把拆分后数组大小\n按原 `n` 去开",
        "`n=100, m=10^{5}`\n数组仅开 `105` 越界",
        "边拆边做零额外数组\n或开足 `n × 18` 以上",
        "边拆边做稳\n开数组乘 18",
        tone="violet",
    )
    _add_ftr(s, 51)


def slide_48_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "14 · 避坑卡 (2/3)", "常见避坑卡：溢出、`-INF` 与读入顺序")

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "答案或拆包乘积忘开 `long long`",
        "以为单项 `≤ 10^{4}`\n累加就不会爆 `int`",
        "P1616 答案达 `10^{11}`\n溢出成负数 WA",
        "`ll dp[]` 与 `(ll)k * w`\n先转 `ll` 再判 `<= W`",
        "先估最大值\n乘前强转 ll",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "恰好装满没设 `-INF` 或漏判非法态",
        "直接用全局全 `0`\n或不判 `!= -INF`",
        "`-INF + v` 仍被更新\n或把未满当恰好满",
        "`dp[0]=0`, 其余 `±INF`\n先判 `!= ±INF` 再转",
        "恰好设无穷\n转移先判活",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "P1776 等题的读入顺序惯性写反",
        "默认所有题都是\n先重量后价值 `w v`",
        "P1776 写 `cin>>w>>v>>m`\n实为 `v w m` 全读错",
        "逐字核对输入格式\n必要时写注释标注",
        "别信肌肉记\n逐字看输入",
        tone="sky",
    )
    _add_ftr(s, 52)


def slide_49_pitfalls_3(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "14 · 避坑卡 (3/3)", "常见避坑卡：分组循环与方案数计数")

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "7", "分组背包把“容量”和“组内”放反",
        "套用 01 背包习惯\n把物品放在容量外",
        "`组 → 物品 → 容量倒`\n同组被选了好多件",
        "`组 → 容量倒 → 组内`\n`j` 必须枚举到 `0`",
        "组容倒组内\n三层别乱动",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "8", "组合数与排列数内外循环颠倒",
        "没区分题目到底\n算不算顺序不同",
        "LC 518 写外容量\nLC 377 写外物品",
        "组合：外物品内容量\n排列：外容量内物品",
        "组合外物品\n排列外容量",
        tone="violet",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "9", "方案数题忘设 `dp[0] = 1`",
        "全局默认全 `0`\n直接开始 `+=` 累加",
        "`0 + 0 + ... = 0`\n整张表永远全是 0",
        "显式写 **`dp[0] = 1;`**\n(空方案算 1 种)",
        "计数零赋一\n最值零赋零",
        tone="amber",
    )
    _add_ftr(s, 53)


def slide_50_cheatsheet(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "15 · 考场速查卡", "做背包题 10 秒自检四步口诀")

    steps = [
        ("1", "定状态与答案类型", "问最值还是方案数？最值用 `max / min`；方案数用 `+=` 且 `dp[0] = 1`！\n马上估一遍上限：超 `2 × 10^{9}` 立刻全改 **`long long`**。", "sky"),
        ("2", "定初值（是否恰好）", "允许不超过 `W` → 最值题 `dp[0..W] = 0`。\n必须恰好等于 `W` → `dp[0] = 0`，其余 **`-INF` / `+INF`** 且转移前判活！", "amber"),
        ("3", "定物品模型与拆法", "最多 `1` 件 → 01；无限件 → 完全；最多 `m_{i}` 件 → 二进制拆分 `1,2,4,...,rem`。\n每组最多 `1` 件 → 分组背包；双限制 → 加一维 `dp[j][k]`。", "mint"),
        ("4", "定循环顺序（闭眼检查）", "01 倒序 `W → w`；完全正序 `w → W`；分组 **组 → 容倒 → 组内**。\n计数完全：**外物品** = 组合数，**外容量** = 排列数！", "violet"),
    ]
    for i, (num, title, desc, tone) in enumerate(steps):
        y = 152 + i * 124
        add_card(s, 64, y, 1152, 108, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 90, y + 14, 340, num, title, tone=tone, r=19, num_size=17, title_size=22)
        add_text(s, 438, y + 14, 750, 80, desc, size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    _add_ftr(s, 54)


def slide_51_summary_table(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "16 · 全家桶总表", "一张总表带走背包 DP 所有模型")

    add_table(
        s, 64, 152, 1152, 412,
        headers=["背包模型", "每件上限", "循环顺序核心", "初值要点", "时间复杂度"],
        rows=[
            ["**01 背包**", "最多 1 件", "外物品 + 内倒序", "全 `0`（恰好设 `-INF`）", "`O(nW)`"],
            ["**完全背包**", "无限件", "外物品 + 内正序", "全 `0`（最少设 `+INF`）", "`O(nW)`"],
            ["**多重背包**", "最多 `m_{i}` 件", "二进制拆包 → 倒序", "注意余数 `rem > 0`", "`O(W sum log m_{i})`"],
            ["**分组背包**", "每组最多 1", "组 → 容倒 → 组内", "`j` 必须枚举到 `0`", "`O(nW)`"],
            ["**二维费用**", "双维度限制", "两维同时倒/正序", "注意 `W × M` 内存", "`O(nWM)`"],
            ["**方案计数**", "任意", "组合外物 / 排列外容", "`dp[0] = 1` 其余 `0`", "同上"],
        ],
        col_widths=[190, 160, 290, 282, 230],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet", "pink", "amber", None],
    )

    add_callout(s, 64, 588, 1152, 62, "把这张表打印/收藏在手边，写题前对 3 秒，**背包 DP 从此零失误！**", tone="mint", size=20.5)
    _add_ftr(s, 55)


def slide_52_homework(prs):
    s = add_blank_slide(prs)
    _add_hdr(s, "16 · 题单与预告", "课后分层必刷题单 & 下一讲预告")

    add_table(
        s, 64, 154, 700, 396,
        headers=["梯度", "题号与名称", "核心练习点"],
        rows=[
            ["入门", "洛谷 P1048 采药", "01 背包一维倒序模板"],
            ["入门", "洛谷 P1164 小A点菜", "01 背包方案数 `dp[0]=1`"],
            ["进阶", "洛谷 P1616 疯狂的采药", "完全背包正序 + `ll` 防爆"],
            ["进阶", "洛谷 P1776 宝物筛选", "多重背包二进制拆分"],
            ["挑战", "洛谷 P1757 通天之分组背包", "分组背包三层循环铁律"],
            ["挑战", "LC 518 / LC 377", "组合数 vs 排列数对照"],
        ],
        col_widths=[110, 296, 294],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "sky", "mint", "mint", "violet", "violet"],
    )

    add_card(s, 794, 154, 422, 396, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 822, 184, 366, 32, "下一讲预告 · 第 26 讲", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, 892, 232, 226, 4, fill=T.TONES["mint"]["strong"], border=None, radius=2)
    add_text(s, 822, 258, 366, 74, "**区间 DP 与**\n**树形 DP**", size=30, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
    add_bullets(s, 834, 358, 342, 160, [
        "按区间长度枚举 & 断环成链。",
        "石子合并经典模型。",
        "后序 DFS 树上选或不选！",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 580, 1152, 68, "通关建议：把 P1048、P1616、P1776、P1757 亲手敲一遍 **1A 通过**，背包全家桶就算真正毕业！", tone="sky", size=20)
    _add_ftr(s, 56)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_overview_1,
        slide_04_overview_2,
        slide_05_01_def,
        slide_06_01_trace_1,
        slide_07_01_trace_2,
        slide_08_01_2d_code,
        slide_09_01_reverse_ok,
        slide_10_01_forward_bug,
        slide_11_01_1d_template,
        slide_12_p1048_intro,
        slide_13_p1048_code_1,
        slide_14_p1048_code_2,
        slide_15_unb_naive,
        slide_16_unb_algebra,
        slide_unb_2d_vs_1d,
        slide_17_unb_forward,
        slide_18_01_vs_unb,
        slide_19_p1616_intro,
        slide_20_p1616_code_1,
        slide_21_p1616_code_2,
        slide_22_mult_naive,
        slide_23_mult_binary,
        slide_24_mult_verify13,
        slide_25_mult_template,
        slide_26_p1776_intro,
        slide_27_p1776_code_1,
        slide_28_p1776_code_2,
        slide_29_p1776_code_3,
        slide_30_mixed,
        slide_31_grouped_intro,
        slide_32_grouped_wrong,
        slide_grouped_color,
        slide_33_grouped_code_1,
        slide_34_grouped_code_2,
        slide_35_2dcost_intro,
        slide_2dcost_grid,
        slide_36_2dcost_code_1,
        slide_37_2dcost_code_2,
        slide_38_exact_table,
        slide_39_exact_trace,
        slide_40_exact_code_max,
        slide_41_exact_code_min,
        slide_42_count_intro,
        slide_count_tree,
        slide_43_count_comb_trace,
        slide_44_count_perm_trace,
        slide_45_count_code_both,
        slide_46_count_code_01,
        slide_47_pitfalls_1,
        slide_48_pitfalls_2,
        slide_49_pitfalls_3,
        slide_50_cheatsheet,
        slide_51_summary_table,
        slide_52_homework,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
