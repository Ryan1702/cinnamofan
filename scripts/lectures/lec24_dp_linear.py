"""生成第 24 讲 PPTX：动态规划入门与线性 DP（CinnamoFan 天空浅蓝白，53 页课堂投影大字版）."""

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

TOTAL = 53
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 24 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "24-动态规划入门与线性DP.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
FIB_NAIVE_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "long long fib(int n)",
    "{",
    "    if (n <= 1)",
    "        return n;",
    "    return fib(n - 1) + fib(n - 2);",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    cout << fib(n) << '\\n';",
    "    return 0;",
    "}",
]

FIB_MEMO_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll memo[95];",
    "ll fib(int n)",
    "{",
    "    if (n <= 1)",
    "        return n;",
    "    if (memo[n] != -1)",
    "        return memo[n];",
    "    return memo[n] = fib(n - 1) + fib(n - 2);",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    memset(memo, -1, sizeof(memo));",
    "    cout << fib(n) << '\\n';",
    "    return 0;",
    "}",
]

FIB_DP_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll dp[95];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    dp[0] = 0;",
    "    dp[1] = 1;",
    "    for (int i = 2; i <= n; i++)",
    "        dp[i] = dp[i - 1] + dp[i - 2];",
    "    cout << dp[n] << '\\n';",
    "    return 0;",
    "}",
]

CLIMB_WAYS_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll dp[95];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    dp[0] = 1;",
    "    dp[1] = 1;",
    "    for (int i = 2; i <= n; i++)",
    "        dp[i] = dp[i - 1] + dp[i - 2];",
    "    cout << dp[n] << '\\n';",
    "    return 0;",
    "}",
]

P1216_TOPDOWN_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "int a[Maxn][Maxn], dp[Maxn][Maxn];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= i; j++)",
    "            cin >> a[i][j];",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= i; j++)",
    "            dp[i][j] = max(dp[i - 1][j - 1],",
    "                           dp[i - 1][j]) + a[i][j];",
    "    int ans = 0;",
    "    for (int j = 1; j <= n; j++)",
    "        ans = max(ans, dp[n][j]);",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1216_BOTTOMUP_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "int a[Maxn][Maxn], dp[Maxn][Maxn];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= i; j++)",
    "            cin >> a[i][j];",
    "    for (int j = 1; j <= n; j++)",
    "        dp[n][j] = a[n][j];",
    "    for (int i = n - 1; i >= 1; i--)",
    "        for (int j = 1; j <= i; j++)",
    "            dp[i][j] = a[i][j] +",
    "                max(dp[i + 1][j], dp[i + 1][j + 1]);",
    "    cout << dp[1][1] << '\\n';",
    "    return 0;",
    "}",
]

P1115_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5], dp[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    dp[1] = a[1];",
    "    ll ans = dp[1];",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        dp[i] = max(dp[i - 1] + a[i], a[i]);",
    "        ans = max(ans, dp[i]);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1115_ROLL_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    ll x, cur, ans;",
    "    cin >> x;",
    "    cur = ans = x;",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        cin >> x;",
    "        cur = max(cur + x, x);",
    "        ans = max(ans, cur);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

LIS_ON2_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 5005",
    "using namespace std;",
    "int a[Maxn], dp[Maxn];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        dp[i] = 1;",
    "        for (int j = 1; j < i; j++)",
    "            if (a[j] < a[i])",
    "                dp[i] = max(dp[i], dp[j] + 1);",
    "        ans = max(ans, dp[i]);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

LIS_NLOGN_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100005",
    "using namespace std;",
    "int a[Maxn], tail[Maxn];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int len = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int pos = lower_bound(tail + 1,",
    "                  tail + len + 1, a[i]) - tail;",
    "        tail[pos] = a[i];",
    "        if (pos > len)",
    "            len = pos;",
    "    }",
    "    cout << len << '\\n';",
    "    return 0;",
    "}",
]

P1020_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100005",
    "using namespace std;",
    "int a[Maxn], d[Maxn];",
    "int main()",
    "{",
    "    int n = 0, x;",
    "    while (cin >> x)",
    "        a[++n] = x;",
    "    int len1 = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int p = upper_bound(d + 1, d + len1 + 1,",
    "                            a[i], greater<int>()) - d;",
    "        d[p] = a[i], len1 = max(len1, p);",
    "    }",
    "    int len2 = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int p = lower_bound(d + 1, d + len2 + 1,",
    "                            a[i]) - d;",
    "        d[p] = a[i], len2 = max(len2, p);",
    "    }",
    "    cout << len1 << '\\n' << len2 << '\\n';",
    "    return 0;",
    "}",
]

LCS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "int dp[Maxn][Maxn];",
    "int main()",
    "{",
    "    string s, t;",
    "    cin >> s >> t;",
    "    int n = (int)s.size(), m = (int)t.size();",
    "    s = \" \" + s, t = \" \" + t;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            if (s[i] == t[j])",
    "                dp[i][j] = dp[i - 1][j - 1] + 1;",
    "            else",
    "                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);",
    "    string res;",
    "    int i = n, j = m;",
    "    while (i > 0 && j > 0)",
    "    {",
    "        if (s[i] == t[j])",
    "            res.push_back(s[i]), i--, j--;",
    "        else if (dp[i - 1][j] >= dp[i][j - 1])",
    "            i--;",
    "        else",
    "            j--;",
    "    }",
    "    reverse(res.begin(), res.end());",
    "    cout << dp[n][m] << '\\n' << res << '\\n';",
    "    return 0;",
    "}",
]

P1439_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100005",
    "using namespace std;",
    "int pos[Maxn], tail[Maxn];",
    "int main()",
    "{",
    "    int n, x, len = 0;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> x;",
    "        pos[x] = i;",
    "    }",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> x;",
    "        int v = pos[x];",
    "        int p = lower_bound(tail + 1,",
    "                  tail + len + 1, v) - tail;",
    "        tail[p] = v;",
    "        if (p > len)",
    "            len = p;",
    "    }",
    "    cout << len << '\\n';",
    "    return 0;",
    "}",
]

P1434_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "using namespace std;",
    "int r, c, h[Maxn][Maxn], memo[Maxn][Maxn];",
    "int dx[4] = {-1, 1, 0, 0};",
    "int dy[4] = {0, 0, -1, 1};",
    "int dfs(int x, int y)",
    "{",
    "    if (memo[x][y])",
    "        return memo[x][y];",
    "    int best = 1;",
    "    for (int k = 0; k < 4; k++)",
    "    {",
    "        int nx = x + dx[k], ny = y + dy[k];",
    "        if (nx < 1 || nx > r || ny < 1 || ny > c)",
    "            continue;",
    "        if (h[nx][ny] < h[x][y])",
    "            best = max(best, dfs(nx, ny) + 1);",
    "    }",
    "    return memo[x][y] = best;",
    "}",
    "int main()",
    "{",
    "    cin >> r >> c;",
    "    for (int i = 1; i <= r; i++)",
    "        for (int j = 1; j <= c; j++)",
    "            cin >> h[i][j];",
    "    int ans = 0;",
    "    for (int i = 1; i <= r; i++)",
    "        for (int j = 1; j <= c; j++)",
    "            ans = max(ans, dfs(i, j));",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


# =====================================================================
# 共享视觉辅助组件
# =====================================================================
def _draw_node(slide, cx, cy, r, label, tone="sky", size=18, border_w=2.0):
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=border_w)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, str(label),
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
            slide, x + 24, cy + 66, w - 44, h1 - 78, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, cause, counter, right, motto, tone="pink"):
    """结构化四段式避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 14, w - 44, num, title, tone=tone, r=18, num_size=16.5, title_size=23)

    band_y = y + 66
    band_h = h - 84
    specs = [
        ("错因", cause, "slate", 258),
        ("反例", counter, "pink", 268),
        ("正确写法", right, "mint", 322),
        ("口诀", motto, "amber", 224),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(slide, cx, band_y, bw, 32, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 18, bw, 14, fill=tn["border"], border=None)
        add_text(
            slide, cx + 8, band_y, bw - 16, 32, label,
            size=17, color=tn["text"], bold=True,
            valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 36, bw - 20, band_h - 42, body,
            size=17.5, color=T.TEXT,
            valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.28,
            code_color=tn["text"],
        )
        cx += bw + gap


# =====================================================================
# S01 - S02：封面与学习地图
# =====================================================================
def slide_01_cover(prs, pno):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 115, 272, 40, "CinnamoFan · 第 24 讲", tone="sky", size=17)

    add_text(s, 72, 206, 636, 148, "动态规划入门\n与线性 DP", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 370, 620, 36, "Dynamic Programming & Linear DP", size=20.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 422, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 630, 74,
        "从暴力递归、记忆化搜索到填表递推，\n系统掌握 **最大子段和 / LIS / LCS / 滑雪**！",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 542, 174, 42, "DP 破冰三步", tone="sky", size=17)
    add_chip(s, 260, 542, 152, 42, "DP 四步法", tone="mint", size=17)
    add_chip(s, 426, 542, 186, 42, "四大经典模型", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：DP 核心直觉
    add_card(s, 738, 128, 478, 476, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 156, 422, 34, "DP 核心直觉：记住算过的答案", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 232, ["0", "1", "1", "2", "3", "5"],
        cell_w=58, cell_h=52, gap=10,
        indices=["dp_{0}", "dp_{1}", "dp_{2}", "dp_{3}", "dp_{4}", "dp_{5}"],
        tones=["slate", "slate", "sky", "sky", "mint", "amber"],
        size=20, index_size=16, center_in=(738, 478),
    )
    add_text(
        s, 766, 300, 422, 32,
        "`dp_{i} = dp_{i-1} + dp_{i-2}`  (`O(2^{n})` → **`O(n)`**)",
        size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_rect(s, 774, 352, 406, 162, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_bullets(s, 796, 366, 362, 136, [
        "**定义状态**：`dp[i]` 代表什么？",
        "**转移方程**：小状态怎么推大？",
        "**边界顺序**：初值与填表方向。",
    ], size=19, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.28)

    add_chip(s, 774, 536, 406, 44, "配套：P1216 · P1115 · P1020 · P1434", tone="amber", size=16.5)


def slide_02_roadmap(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，彻底跨过 DP 入门门槛", kicker_size=18, title_size=38)

    cards = [
        ("01", "DP 破冰与核心方法论", "暴力递归 → 记忆化 → 递推填表，\n掌握三大性质与 DP 四步设计法。", "sky", 64, 152),
        ("02", "数字三角形 & 最大子段和", "二维塔形填表（P1216）到一维\n“以 `i` 结尾”模型（P1115 全负数）。", "mint", 656, 152),
        ("03", "LIS 模型与导弹拦截", "`O(n^{2})` 到 `O(n log n)` 二分优化，\n吃透 Dilworth 定理与 P1020 双问。", "amber", 64, 358),
        ("04", "LCS 与记忆化搜索专题", "二维字符串填表与倒推还原，\n用 DAG 记搜拿下 P1434 滑雪！", "violet", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.4)

    add_callout(
        s, 64, 566, 1152, 78,
        "动态规划不是背公式！掌握**“存下来不重算”**与**“以 `i` 结尾”**，线性 DP 就一通百通！",
        tone="sky", size=21,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# S03 - S11：DP 破冰三部曲与核心性质
# =====================================================================
def slide_03_climb_fib(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (1/6)", "爬楼梯与斐波那契：为什么是同一个问题？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 398, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "1", "爬楼梯问题（方案计数）", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 232, 504, 148, [
        "共 `n` 级台阶，每次只能跨 **1 级**或 **2 级**。",
        "问：走到第 `n` 级共有多少种走法？",
        "最后一步只能从 `n - 1` 或 `n - 2` 跨上来！",
    ], size=20, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.32)

    # 楼梯图示：0 -> 1 -> 2 -> 3
    steps_x = [116, 224, 332, 440]
    steps_y = [480, 456, 432, 408]
    for i in range(4):
        add_rect(s, steps_x[i], steps_y[i], 96, 516 - steps_y[i], fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=1.6, radius=6)
        add_text(s, steps_x[i], steps_y[i] + 4, 96, 26, f"第 {i} 级", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 弧线替代：直折箭头从 1->3 与 2->3
    add_arrow(s, 272, 448, 466, 404, color=T.TONES["amber"]["strong"], width_px=2.4)
    add_arrow(s, 380, 424, 480, 404, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_text(s, 250, 392, 120, 26, "跨 2 级", size=16, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 404, 376, 86, 26, "跨 1 级", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 656, 152, 560, 398, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "2", "对比两个数列的转移与初值", tone="mint", r=19, num_size=17, title_size=23)
    add_table(
        s, 684, 232, 504, 192,
        headers=["问题", "第 0 项", "第 1 项", "转移关系"],
        rows=[
            ["斐波那契", "`0`", "`1`", "`f_{n}=f_{n-1}+f_{n-2}`"],
            ["爬楼梯", "`1`", "`1`", "`f_{n}=f_{n-1}+f_{n-2}`"],
        ],
        col_widths=[112, 98, 98, 196],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint"],
    )
    add_bullets(s, 684, 444, 504, 92, [
        "**转移完全一样**，只是**边界初值不同**！",
        "爬楼梯 `n=3` 答案 `3`（`1+1+1`、`1+2`、`2+1`）。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.28)

    add_callout(s, 64, 574, 1152, 72, "看穿本质：只要当前大状态能拆成几个小状态之和，就天然写出了**递推关系**！", tone="amber", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_04_fib_tree(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (2/6)", "第 1 步暴力递归：`fib(5)` 重复算到爆炸", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 744, 488, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 88, 174, 696, 30, "粉色 = 重复算过的 **`f(3)`**   ·   琥珀色 = 重复算了 3 次的 **`f(2)`**", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画边（Z-order：线在圆下）
    edges = [
        (436, 248, 286, 330), (436, 248, 586, 330),
        (286, 330, 196, 418), (286, 330, 376, 418),
        (586, 330, 514, 418), (586, 330, 658, 418),
        (196, 418, 140, 510), (196, 418, 252, 510),
        (376, 418, 332, 510), (376, 418, 420, 510),
        (514, 418, 478, 510), (514, 418, 550, 510),
    ]
    for x1, y1, x2, y2 in edges:
        add_line(s, x1, y1, x2, y2, color="#CBD5E1", width_px=2.2)

    _draw_node(s, 436, 248, 29, "f(5)", tone="sky", size=17.5)
    _draw_node(s, 286, 330, 29, "f(4)", tone="sky", size=17.5)
    _draw_node(s, 586, 330, 29, "f(3)", tone="pink", size=17.5)
    _draw_node(s, 196, 418, 28, "f(3)", tone="pink", size=17)
    _draw_node(s, 376, 418, 28, "f(2)", tone="amber", size=17)
    _draw_node(s, 514, 418, 28, "f(2)", tone="amber", size=17)
    _draw_node(s, 658, 418, 28, "f(1)", tone="slate", size=17)
    _draw_node(s, 140, 510, 26, "f(2)", tone="amber", size=16)
    _draw_node(s, 252, 510, 26, "f(1)", tone="slate", size=16)
    _draw_node(s, 332, 510, 26, "f(1)", tone="slate", size=16)
    _draw_node(s, 420, 510, 26, "f(0)", tone="slate", size=16)
    _draw_node(s, 478, 510, 26, "f(1)", tone="slate", size=16)
    _draw_node(s, 550, 510, 26, "f(0)", tone="slate", size=16)

    add_rect(s, 108, 560, 656, 56, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=12)
    add_text(
        s, 124, 564, 624, 48,
        "一共只有 **6 个不同子问题**，却调用了 **15 次**！",
        size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    _add_dual_cards(
        s, 832, 152, 384, 488, 20,
        ("1", "重复算得有多离谱？", [
            "`f(5)` 把 `f(3)` 算了 **2 遍**。",
            "`f(2)` 被算了 **3 遍**。",
            "`n = 50` 时超过 **`10^{10}`** 次！",
        ], "pink"),
        ("2", "一个朴素念头破局", [
            "既然 `f(3)` 算出来永远是 `2`，",
            "为什么不拿数组**记下来**？",
            "下次再遇到，**直接查表返回**！",
        ], "mint"),
        bullet_size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_05_fib_naive_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (3/6)", "暴力递归完整代码与 `O(2^{n})` 爆炸增速", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 660, FIB_NAIVE_CODE,
        title="fib_naive.cpp", hl_lines=[3, 7],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, h=465,
    )

    add_card(s, 750, 150, 466, 268, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 772, 168, 422, "1", "不同 `n` 的调用次数", tone="pink", r=18, num_size=16.5, title_size=22.5)
    add_table(
        s, 774, 220, 418, 180,
        headers=["`n`", "`fib(n)`", "总调用次数"],
        rows=[
            ["`5`", "`5`", "`15`"],
            ["`10`", "`55`", "`177`"],
            ["`20`", "`6765`", "`21891`"],
            ["`40`", "`102334155`", "`3.3 × 10^{8}`"],
        ],
        col_widths=[90, 152, 176],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "amber", "pink"],
    )

    add_card(s, 750, 438, 466, 177, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 772, 456, 422, "2", "问题出在哪里？", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_bullets(s, 774, 506, 418, 96, [
        "逻辑**完全正确**，但没有“记性”。",
        "每加 1，计算量约乘 **`1.618`**（指数级）！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.28)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_06_fib_memo(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (4/6)", "第 2 步记忆化搜索：加 3 行代码砍成 `O(n)`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 690, FIB_MEMO_CODE[:12],
        title="fib_memo.cpp (核心函数)", hl_lines=[4, 9, 10, 11],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16, h=396,
    )
    add_card(s, 64, 562, 690, 86, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 90, 568, 640, 74,
        "`main()` 里只需先 **`memset(memo, -1, sizeof(memo));`**\n再调用 `fib(n)`，`n = 50` 瞬间输出 `12586269025`！",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    # 右侧：剪枝后的链状图 + 解释卡
    add_card(s, 780, 148, 436, 260, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 804, 168, 388, 30, "剪枝后：每个状态只算 1 次！", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    xs = [832, 916, 1000, 1084, 1168]
    for i in range(4):
        add_arrow(s, xs[i] + 22, 258, xs[i + 1] - 24, 258, color=T.TONES["mint"]["strong"], width_px=2.2)
    for i, lbl in enumerate(["f(5)", "f(4)", "f(3)", "f(2)", "f(1)"]):
        _draw_node(s, xs[i], 258, 22, lbl, tone="sky" if i < 4 else "slate", size=16)

    # 灰虚线指向被剪掉的查表
    for bx, lbl in [(916, "f(3)"), (1000, "f(2)"), (1084, "f(1)")]:
        add_line(s, bx, 280, bx, 324, color=T.TEXT_MUTED, width_px=1.8, dash=True)
        add_rect(s, bx - 32, 324, 64, 32, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.3, radius=8)
        add_text(s, bx - 32, 324, 64, 32, "查表", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 804, 368, 388, 26, "右分支直接命中 `memo[]`，零重复！", size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_card(s, 780, 428, 436, 220, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 802, 446, 392, "!", "为什么初值用 `-1`？", tone="amber", r=18, num_size=17, title_size=22)
    add_bullets(s, 804, 498, 390, 134, [
        "因为合法答案可能是 **`0`**（如 `fib(0)=0`）。",
        "用 **`-1`** 区分“还没算”与“算完是 0”。",
        "总时间与空间均为 **`O(n)`**！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.28)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_07_fib_dp(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (5/6)", "第 3 步递推填表：甩掉递归，从左往右填数组", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 640, FIB_DP_CODE,
        title="fib_dp.cpp (自底向上)", hl_lines=[9, 10, 11, 12],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, h=465,
    )

    add_card(s, 730, 150, 486, 238, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 754, 172, 438, 30, "填表顺序：算 `dp[i]` 时前两格已填好", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 246, ["0", "1", "1", "2", "3", "5", "8"],
        cell_w=54, cell_h=48, gap=8,
        indices=["0", "1", "2", "3", "4", "5", "6"],
        tones=["slate", "slate", "sky", "sky", "mint", "mint", "amber"],
        size=19, index_size=16, center_in=(730, 486),
    )
    add_arrow(s, 922, 326, 1084, 326, color=T.PRIMARY, width_px=2.4)
    add_text(s, 754, 336, 438, 30, "计算方向：`i = 2 -> 3 -> ... -> n`", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 730, 408, 486, 207, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 752, 426, 442, "√", "改写爬楼梯只需改一行！", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 754, 478, 440, 120, [
        "把第 9 行 `dp[0] = 0;` 改成 **`dp[0] = 1;`**。",
        "零递归函数调用开销，绝不会爆栈！",
        "时间 **`O(n)`** · 甚至可滚动压成 **`O(1)`** 空间。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.28)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_08_grid_paths(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · DP 破冰 (6/6)", "再看一个直观例子：网格路径计数怎么填表？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 586, 422, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 538, 30, "规则：每次只能**向右**或**向下**走 1 格", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 158, 224,
        values=[
            ["1", "1", "1", "1"],
            ["1", "2", "3", "4"],
            ["1", "3", "6", "10"],
        ],
        cell_size=74, gap=10,
        highlights={
            (0, 0): "mint", (2, 3): "amber",
            (1, 2): "sky", (2, 1): "sky", (2, 2): "violet",
        },
        row_labels=["r=1", "r=2", "r=3"],
        col_labels=["c=1", "c=2", "c=3", "c=4"],
        font_size=24, label_size=16,
    )
    add_text(
        s, 96, 514, 522, 40,
        "`dp[3][3] = dp[2][3] + dp[3][2] = 3 + 3 = 6`",
        size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    _add_dual_cards(
        s, 678, 152, 538, 422, 20,
        ("1", "为什么能直接相加？", [
            "到达 `(i, j)` 的最后一步只有两种：",
            "从**上** `(i-1, j)` 或**左** `(i, j-1)` 走来。",
            "两类路径**互不重叠、无遗漏**。",
        ], "sky"),
        ("2", "边界与计算顺序", [
            "第 1 行与第 1 列都只有 **1 条**直线走法。",
            "顺序：从上到下、从左到右逐格填写。",
            "终点 **`dp[3][4] = 10`** 种走法！",
        ], "mint"),
        bullet_size=19.5,
    )

    add_callout(s, 64, 594, 1152, 56, "从 1 维爬楼梯到 2 维网格，本质一模一样：**找到所有合法来源 → 累加或取最值！**", tone="amber", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_09_three_props(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · DP 三大性质", "什么样的题目能用动态规划解决？", kicker_size=18, title_size=38)

    props = [
        ("1", "重叠子问题", "sky",
         "拆出来的小问题会**反复出现**。\n如 `fib(5)` 两次算 `f(3)`。\n**作用**：存进数组后只算 1 次，\n直接把指数级砍成多项式！", "核心收益：存表不重算"),
        ("2", "最优子结构", "mint",
         "大问题的最优解，可以由\n**子问题的最优解**拼出来。\n**例子**：最大路径和 =\n`max(上最优, 左最优) + 当前值`。", "核心思路：最优拼最优"),
        ("3", "无后效性", "violet",
         "状态 `dp[i]` 一旦算出定型，\n**过去怎么来的**不影响未来。\n**关键**：若某信息影响未来决策，\n就必须**写进状态维度**里！", "设计准则：缺啥加维度"),
    ]
    for idx, (num, title, tone, body, tag) in enumerate(props):
        x = 64 + idx * 396
        add_card(s, x, 154, 360, 368, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 180, 316, num, title, tone=tone, r=20, num_size=18, title_size=24)
        add_rect(s, x + 24, 236, 312, 2, fill=T.LINE, border=None)
        add_text(
            s, x + 26, 256, 308, 186, body,
            size=19.5, color=T.TEXT, line_spacing=1.42, valign=MSO_ANCHOR.TOP,
        )
        add_chip(s, x + 28, 452, 304, 44, tag, tone=tone, size=17.5)

    add_callout(
        s, 64, 548, 1152, 98,
        "**反例自检**：带**负环**的最短路没有“无后效性”（可以绕圈无限变小）；\n如果要求**连续子段**却只定义 `dp[i]` = “前 `i` 个最大和”，不知道是否含 `a[i]`，也会破坏无后效性！",
        tone="pink", size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_10_four_steps(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · DP 四步设计法", "做每一道 DP 题前，按顺序填好这 4 张卡片", kicker_size=18, title_size=38)

    steps = [
        ("① 定义状态含义", "最关键一步！\n`dp[i]` 到底代表\n什么具体数值？", "sky", 64),
        ("② 推导转移方程", "盯住“最后一步”\n有哪些合法来源？\n求和还是取 `max`？", "mint", 360),
        ("③ 确定边界初值", "最小的子问题\n直接填多少？\n全负数别填 `0`！", "amber", 656),
        ("④ 顺序与答案位置", "算大时小已就绪！\n最终答案在 `dp[n]`\n还是 `max(dp[i])`？", "violet", 952),
    ]
    for title, sub, tone, x in steps:
        add_flow_node(s, x, 166, 264, 210, title, sub, tone=tone, title_size=21, sub_size=18)
    for ax in [332, 628, 924]:
        add_arrow(s, ax, 271, ax + 24, 271, color=T.PRIMARY, width_px=2.8)

    add_card(s, 64, 412, 1152, 232, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 434, 1092, 32, "线性 DP 最常见的 3 种“状态起手式”", size=23, color=T.PRIMARY_DARK, bold=True)
    items = [
        ("起手式 A", "**前 `i` 个元素** 的最优解/方案数", "适合：爬楼梯、打家劫舍、背包", "sky"),
        ("起手式 B", "**必须以第 `i` 个结尾** 的最优解", "适合：最大子段和、LIS（衔接性最强！）", "mint"),
        ("起手式 C", "**两个前缀 `(i, j)`** 的匹配结果", "适合：LCS、数字三角形、网格路径", "violet"),
    ]
    for i, (tag, desc, ex, tone) in enumerate(items):
        cy = 480 + i * 50
        add_chip(s, 94, cy, 128, 36, tag, tone=tone, size=16.5)
        add_text(s, 240, cy, 430, 36, desc, size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, 690, cy, 496, 36, ex, size=18.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_11_iter_vs_memo(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 方法选型", "递推填表 vs 记忆化搜索：考场上怎么选？", kicker_size=18, title_size=38)

    add_table(
        s, 64, 162, 1152, 344,
        headers=["对比维度", "递推填表（自底向上）", "记忆化搜索（自顶向下）"],
        rows=[
            ["思考方式", "先定好循环顺序，由小推到大", "只写“当前状态依赖哪些子状态”"],
            ["速度与栈空间", "无递归开销，**绝不爆栈**", "带函数调用开销，极深易爆栈"],
            ["空间滚动优化", "**很容易**（如只存上一行）", "通常要保留完整 `memo` 数组"],
            ["拓扑顺序要求", "必须手写出清晰的 `for` 顺序", "只要**无环（DAG）**即可自动算！"],
            ["最擅长题型", "数字三角形、最大子段和、LIS、LCS", "**滑雪（DAG）**、树形 DP、数位 DP"],
        ],
        col_widths=[216, 468, 468],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "amber", "violet"],
    )

    add_callout(
        s, 64, 540, 1152, 92,
        "**黄金法则**：循环顺序一眼能看清 → 优先写 **`for` 递推填表**；\n依赖方向上下左右拐弯、不好排序（但保证无环）→ 果断写 **记忆化搜索**！",
        tone="amber", size=20.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# S12 - S16：数字三角形（洛谷 P1216）
# =====================================================================
def slide_12_triangle_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 建模", "洛谷 P1216 数字三角形：二维线性 DP 入门", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 544, 488, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 496, 30, "每次只能往 **左下** 或 **右下** 走 1 格", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    rows_tri = [
        [(336, 258, "7", "mint")],
        [(282, 344, "3", "mint"), (390, 344, "8", "white")],
        [(228, 430, "8", "mint"), (336, 430, "1", "white"), (444, 430, "0", "white")],
        [(174, 516, "2", "white"), (282, 516, "7", "mint"), (390, 516, "4", "white"), (498, 516, "4", "white")],
    ]
    # 先画全部灰边，再画最优路径高亮边，最后画圆节点
    for r in range(3):
        for c in range(r + 1):
            x1, y1, _, _ = rows_tri[r][c]
            x2, y2, _, _ = rows_tri[r + 1][c]
            x3, y3, _, _ = rows_tri[r + 1][c + 1]
            add_line(s, x1, y1, x2, y2, color=T.CARD_BORDER, width_px=2.2)
            add_line(s, x1, y1, x3, y3, color=T.CARD_BORDER, width_px=2.2)
    add_line(s, 336, 258, 282, 344, color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, 282, 344, 228, 430, color=T.TONES["mint"]["strong"], width_px=4.0)
    add_line(s, 228, 430, 282, 516, color=T.TONES["mint"]["strong"], width_px=4.0)
    for row in rows_tri:
        for cx, cy, val, tn in row:
            _draw_node(s, cx, cy, 26, val, tone=tn, size=20)

    add_rect(s, 100, 566, 472, 50, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 114, 570, 444, 42, "最优路径：`7 -> 3 -> 8 -> 7` = **`25`**", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    _add_dual_cards(
        s, 636, 152, 580, 488, 20,
        ("1", "题目条件与数据范围", [
            "共 `n` 行数字（`1 <= n <= 1000`），第 `i` 行有 `i` 个数。",
            "从塔顶 `(1, 1)` 出发，走到第 `n` 行任意位置。",
            "暴搜路径有 **`2^{n-1}`** 条，必超时！",
        ], "sky"),
        ("2", "DP 四步法直接套用", [
            "**状态**：`dp[i][j]` = 到达 `(i, j)` 的最大和。",
            "**来源**：左上 `(i-1, j-1)` 或正上 `(i-1, j)`。",
            "**答案**：第 `n` 行里的最大值。",
        ], "mint"),
        bullet_size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_13_triangle_dirs(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 对比", "自顶向下 vs 自底向上：两种转移方向怎么选？", kicker_size=18, title_size=38)

    # 左卡：自顶向下
    add_card(s, 64, 152, 560, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "1", "自顶向下（从第 1 行填到第 `n` 行）", tone="sky", r=19, num_size=17, title_size=22.5)
    add_arrow(s, 274, 266, 326, 320, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 398, 266, 360, 320, color=T.PRIMARY, width_px=2.6)
    _draw_node(s, 260, 254, 28, "左上", tone="sky", size=16)
    _draw_node(s, 412, 254, 28, "正上", tone="sky", size=16)
    _draw_node(s, 344, 338, 30, "(i,j)", tone="amber", size=16)
    add_bullets(s, 92, 392, 504, 148, [
        "**转移**：`max(dp[i-1][j-1], dp[i-1][j]) + a[i][j]`",
        "**细节**：从 **1-indexed** 存，第 0 列天然为 `0`。",
        "**答案**：必须扫第 `n` 行取 `max`。",
    ], size=19, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.28)

    # 右卡：自底向上
    add_card(s, 656, 152, 560, 404, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "2", "自底向上（从第 `n` 行推回塔顶）", tone="mint", r=19, num_size=17, title_size=22.5)
    add_arrow(s, 868, 324, 922, 270, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 1004, 324, 952, 270, color=T.TONES["mint"]["strong"], width_px=2.6)
    _draw_node(s, 936, 254, 30, "(i,j)", tone="mint", size=16)
    _draw_node(s, 852, 338, 28, "左下", tone="sky", size=16)
    _draw_node(s, 1020, 338, 28, "右下", tone="sky", size=16)
    add_bullets(s, 684, 392, 504, 148, [
        "**转移**：`max(dp[i+1][j], dp[i+1][j+1]) + a[i][j]`",
        "**细节**：底部两邻格**永远合法**，零越界！",
        "**答案**：直接输出 **`dp[1][1]`**！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.28)

    add_callout(s, 64, 578, 1152, 68, "写代码时：**自底向上**通常更短、更不容易错；但两者时间复杂度都是 **`O(n^{2})`**！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_14_triangle_trace(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 手推", "逐层填表：自底向上把塔算回 `dp[1][1] = 25`", kicker_size=18, title_size=38)

    # 左边：原数组，中间：箭头，右边：dp 填完的表
    add_card(s, 64, 152, 480, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 432, 30, "原数组 `a[i][j]`", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    raw_tri = [["7"], ["3", "8"], ["8", "1", "0"], ["2", "7", "4", "4"]]
    for r, row in enumerate(raw_tri):
        total_w = len(row) * 62 + (len(row) - 1) * 14
        sx = 64 + (480 - total_w) / 2.0
        for c, val in enumerate(row):
            cx = sx + c * 76 + 31
            cy = 258 + r * 76
            _draw_node(s, cx, cy, 28, val, tone="slate" if r == 3 else "white", size=20)

    add_arrow(s, 560, 354, 612, 354, color=T.TONES["mint"]["strong"], width_px=4.0)
    add_text(s, 548, 308, 76, 32, "自底向上", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 628, 152, 588, 404, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 652, 174, 540, 30, "填完的 `dp[i][j]`（右侧标注计算过程）", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    dp_tri = [
        (["25"], "amber", "7+max(18,16)=25"),
        (["18", "16"], "mint", "3+15, 8+8"),
        (["15", "8", "4"], "sky", "8+7, 1+7, 0+4"),
        (["2", "7", "4", "4"], "slate", "初值直接抄 a[4]"),
    ]
    for r, (row, tn, note) in enumerate(dp_tri):
        cy = 258 + r * 76
        for c, val in enumerate(row):
            cx = 682 + c * 72
            _draw_node(s, cx, cy, 27, val, tone=tn, size=19)
        add_text(s, 948, cy - 20, 250, 40, note, size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(s, 64, 578, 1152, 68, "核对：第 3 层 `8+max(2,7)=15`，第 2 层 `3+max(15,8)=18`，第 1 层 `7+max(18,16)=25`！", tone="amber", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_15_p1216_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码 (1/2)", "P1216 完整代码：自顶向下读入与填表", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 690, P1216_TOPDOWN_CODE[:15],
        title="p1216_topdown.cpp (1/2)", hl_lines=[12, 13, 14, 15],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, h=465,
    )
    _add_dual_cards(
        s, 780, 150, 436, 465, 20,
        ("1", "为什么要从 `1` 开始存？", [
            "第 `0` 行与第 `0` 列默认全是 `0`。",
            "算 `j=1` 时访问 `dp[i-1][0]` 不越界！",
            "算 `j=i` 时访问 `dp[i-1][i]` 也是 `0`！",
        ], "sky"),
        ("2", "若有负数权值怎么办？", [
            "若题目允许**负数**，空白格不能为 `0`！",
            "应把 `dp` 初始化为**负无穷**（`-1e9`）。",
            "本题全是自然数，默认 `0` 安全。",
        ], "amber"),
        bullet_size=19.0,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_16_p1216_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码 (2/2)", "P1216 完整代码：取答案与自底向上精简版", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 496, P1216_TOPDOWN_CODE[15:],
        title="p1216_topdown.cpp (2/2)", hl_lines=[1, 2, 3, 4],
        size_px=18.0, line_h_px=30.0, head_h=36, pad_y=12, start_ln=16, title_size=16, h=242,
    )
    add_card(s, 64, 414, 496, 224, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 86, 432, 452, "√", "复杂度与空间优化", tone="sky", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 88, 486, 448, 134, [
        "时间：**`O(n^{2})`**（约 `5×10^{5}` 步）。",
        "空间：`O(n^{2})`（约 8 MB）。",
        "甚至可直接改 `a[i][j]` 省数组！",
    ], size=19, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.28)

    add_code_box(
        s, 586, 150, 630, P1216_BOTTOMUP_CODE[11:],
        title="p1216_bottomup.cpp (核心对比)", hl_lines=[3, 5, 6, 7],
        size_px=17.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=12, title_size=16, h=322,
    )
    add_callout(
        s, 586, 494, 630, 144,
        "自底向上版直接输出 **`dp[1][1]`**！\n哪怕数字三角形里**全是负数**，\n也不用特判 `j=1` / `j=i` 边界，强烈推荐！",
        tone="mint", size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# S17 - S22：最大子段和（洛谷 P1115）
# =====================================================================
def slide_17_maxsub_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 建模", "洛谷 P1115 最大子段和：找出和最大的连续一段", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "1", "题目要求与规模", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 236, 504, 272, [
        "给定长度为 `n` 的整数序列（`n <= 2 × 10^{5}`）。",
        "选出一个**非空连续**子段 `[l, r]`，使元素之和最大。",
        "元素值域 `[-10^{4}, 10^{4}]`（**可能全是负数！**）。",
        "两重循环枚举 `[l, r]` 需 `O(n^{2})`，必 TLE！",
    ], size=20, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 152, 560, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "2", "两个关键样例直觉", tone="mint", r=19, num_size=17, title_size=23)
    add_text(s, 684, 240, 504, 30, "样例 1（有正有负）：答案 = **`6`**", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_array_strip(
        s, 0, 286, ["-2", "1", "-3", "4", "-1", "2", "1", "-5", "4"],
        cell_w=48, cell_h=46, gap=6,
        tones=["slate", "white", "white", "mint", "mint", "mint", "mint", "white", "white"],
        size=18, center_in=(656, 560),
    )
    add_text(s, 684, 376, 504, 30, "样例 2（全负数！）：答案 = **`-2`**（非空！）", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_array_strip(
        s, 0, 422, ["-5", "-2", "-9"],
        cell_w=88, cell_h=46, gap=14,
        tones=["slate", "pink", "slate"],
        size=19, center_in=(656, 560),
    )
    add_text(s, 684, 484, 504, 32, "选 `-2` 这 1 个数，绝不能选空段得 `0`！", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 564, 1152, 78, "提示：答案最大可达 `2 × 10^{9}`，养成好习惯一律开 **`long long`** 防爆 `int`！", tone="amber", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_18_maxsub_why_end(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 灵魂拷问", "为什么必须定义“以 `i` 结尾”才能保证无后效性？", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 404, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 178, 512, "×", "错误定义：前 `i` 个数的最大子段和", tone="pink", r=19, num_size=18, title_size=22.5)
    add_bullets(s, 92, 240, 504, 212, [
        "假设你知道前 3 个数 `[-2, 4, -10]` 的最大和是 `4`。",
        "现在来了第 4 个数 **`5`**，能不能直接接上去变 `9`？",
        "**不能！** 因为 `4` 和 `5` 中间夹着 `-10`，**不连续**！",
        "状态里丢掉了“末尾是否被选中”的信息！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.32)
    add_rect(s, 92, 474, 504, 56, fill=T.WHITE, border=T.TONES["pink"]["border"], radius=10)
    add_text(s, 106, 478, 476, 48, "结论：**转移写不出来** → 违背无后效性！", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 154, 560, 404, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "√", "正确定义：**以 `a[i]` 结尾**的最大子段和", tone="mint", r=19, num_size=18, title_size=22.5)
    add_bullets(s, 684, 240, 504, 212, [
        "强行规定：这段必须紧紧停在 **`a[i]`** 这个位置！",
        "那么来第 `i + 1` 个数时，**绝对保证能无缝衔接**！",
        "每一段合法子段一定以某个下标 `i` 结尾，",
        "最后只要取 **`max(dp[1], dp[2], ..., dp[n])`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.32)
    add_rect(s, 684, 474, 504, 56, fill=T.WHITE, border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 698, 478, 476, 48, "结论：**衔接性满分** → 转移方程一行搞定！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 580, 1152, 66, "记住这句 DP 魔法咒语：**连续 / 子序列题卡壳时，立刻加限定词“以第 `i` 个元素结尾”！**", tone="sky", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_19_maxsub_transition(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 转移", "站在 `a[i]` 面前，你只有二选一！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 126, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 92, 168, 1096, 98,
        "**状态转移方程**：   `dp_{i} = max(a_{i}, dp_{i-1} + a_{i})`\n"
        "初值边界：`dp_{1} = a_{1}`，`ans = dp_{1}`（千万别把 `ans` 设成 `0`！）",
        size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 64, 308, 560, 240, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 330, 512, "A", "选择 A：接上前一段（`dp_{i-1} > 0`）", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 92, 392, 504, 134, [
        "前一段的和是**正数**，接上会让总和**更大**！",
        "结果：**`dp[i] = dp[i - 1] + a[i]`**。",
        "例如 `dp[5]=3, a[6]=2` → 接上变 `5`。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.28)

    add_card(s, 656, 308, 560, 240, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 330, 512, "B", "选择 B：另起炉灶（`dp_{i-1} <= 0`）", tone="amber", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 684, 392, 504, 134, [
        "前一段是**负数**（或 0），接着它只会**拖后腿**！",
        "结果：**`dp[i] = a[i]`**（只留自己重新出发）。",
        "例如 `dp[3]=-2, a[4]=4` → 果断重开变 `4`！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.28)

    add_callout(s, 64, 574, 1152, 70, "这其实就是著名的 **Kadane 算法**，从头到尾只需扫一遍，时间复杂度 **`O(n)`**！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_20_maxsub_trace(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 手推", "逐格追踪 `dp[i]`：一眼看清“重开”与“峰值”", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "数组 `a[1..9]` 与对应 `dp[1..9]` 对照表（绿色 = 构成最优子段）", size=20, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 88, 250, 96, 52, "`a[i]`", size=20, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 204, 250, ["-2", "1", "-3", "4", "-1", "2", "1", "-5", "4"],
        cell_w=98, cell_h=52, gap=10,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6", "i=7", "i=8", "i=9"],
        tones=["slate", "white", "white", "mint", "mint", "mint", "mint", "white", "white"],
        size=21, index_size=16,
    )

    add_text(s, 88, 354, 96, 52, "`dp[i]`", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 204, 354, ["-2", "1", "-2", "4", "3", "5", "6", "1", "5"],
        cell_w=98, cell_h=52, gap=10,
        indices=["起点", "重开", "接上", "重开", "接上", "接上", "峰值!", "接上", "接上"],
        tones=["slate", "amber", "sky", "amber", "sky", "sky", "mint", "sky", "sky"],
        size=21, index_size=16,
    )

    # 底部高亮说明
    add_rect(s, 96, 434, 1088, 80, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=12)
    add_bullets(s, 120, 444, 1040, 62, [
        "`i = 2`：`dp[1] = -2 < 0`，扔掉 `-2`，重开 `dp[2] = 1`；`i = 4`：`dp[3] = -2 < 0`，再次重开 `dp[4] = 4`！",
        "虽然 `a[5] = -1` 是负数，但 `dp[4] = 4 > 0` 仍能托住它（`dp[5] = 3`），继续接 `+2, +1` 达到峰值 **`6`**！",
    ], size=18.5, bullet_color=T.PRIMARY, space_after=6, line_spacing=1.22)

    add_callout(s, 64, 566, 1152, 74, "思考：遇到 **`a[5] = -1`** 时为什么不重开？因为判断标准是 **`dp[i-1] > 0`**，不是 `a[i] > 0`！", tone="pink", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_21_p1115_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码 (1/2)", "P1115 完整代码：快读与数组读入", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, P1115_CODE[:13],
        title="p1115.cpp (1/2 · 读入)", hl_lines=[4, 5, 8, 9],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, title_size=16, h=438,
    )
    _add_dual_cards(
        s, 770, 150, 446, 438, 20,
        ("1", "为什么开 `long long`？", [
            "`n = 2×10^{5}`，单个数最大 `10^{4}`。",
            "极端总和达 `2×10^{9}`，接近 `int` 上限。",
            "统一用 `ll` 彻底安心。",
        ], "sky"),
        ("2", "加速 `cin` 读入", [
            "关同步 `sync_with_stdio(false)`。",
            "解绑 `cin.tie(0)`，读写飞快。",
            "切记别再混用 `scanf / printf`。",
        ], "mint"),
        bullet_size=19.0,
    )
    add_callout(s, 64, 604, 1152, 50, "全局数组 `a[Maxn + 5]` 与 `dp[Maxn + 5]` 自动初始化为 `0`，且不占栈空间。", tone="sky", size=19)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_22_p1115_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码 (2/2)", "P1115 完整代码：转移、`O(1)` 滚动与全负数核对", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, P1115_CODE[13:],
        title="p1115.cpp (2/2 · DP 转移)", hl_lines=[1, 2, 5, 6],
        size_px=18.0, line_h_px=30.0, head_h=36, pad_y=12, start_ln=14, title_size=16, h=360,
    )
    _add_dual_cards(
        s, 770, 150, 446, 360, 18,
        ("1", "全负数样例核对", [
            "`[-5, -2, -9]`：`dp[1]=-5, ans=-5`。",
            "`dp[2]=-2` → **`ans=-2`**；`dp[3]=-9`。",
        ], "pink"),
        ("2", "`O(1)` 空间滚动版", [
            "`dp[i]` 只依赖 `dp[i - 1]`，",
            "只需 `cur = max(cur + x, x)`！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_callout(
        s, 64, 536, 1152, 108,
        "与**前缀和**联动：最大子段和 = `max(s[r] - min_{0<=l<r} s[l])`！\n滚动版把 `dp[]` 与 `a[]` 全部省掉，时间 **`O(n)`**、额外空间 **`O(1)`**（详见 `p1115_roll.cpp`）。",
        tone="violet", size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# S23 - S33：LIS 与洛谷 P1020《导弹拦截》
# =====================================================================
def slide_23_lis_concept(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型 (1/7)", "最长上升子序列 LIS：先分清“子串”与“子序列”", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 210, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 88, 174, 512, "1", "子串 vs 子序列", tone="amber", r=18, num_size=16.5, title_size=22.5)
    add_bullets(s, 92, 228, 504, 124, [
        "**子串/子段**：**必须连续**（如最大子段和）。",
        "**子序列**：**可以跳过**元素，只要保持前后顺序！",
        "如 `[3, 1, 4, 2, 5]` 中 `[1, 2, 5]` 长度 = **3**。",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.28)

    add_card(s, 656, 154, 560, 210, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 680, 174, 512, "2", "四步法设计 `O(n^{2})` DP", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_bullets(s, 684, 228, 504, 124, [
        "**状态**：`dp[i]` = **以 `a[i]` 结尾**的最长上升长度。",
        "**初值**：`dp[i] = 1`（至少包含 `a[i]` 自己！）。",
        "**答案**：`max(dp[1..n])`（非 `dp[n]`！）。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.28)

    add_card(s, 64, 392, 1152, 246, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 416, 1092, 34, "核心转移方程：回头找所有比我小、且在左边的前驱 `j`", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, 144, 468, 992, 74, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=12)
    add_text(
        s, 164, 474, 952, 62,
        "`dp_{i} = max(dp_{j} + 1)`   其中 **`1 <= j < i`** 且 **`a_{j} < a_{i}`**",
        size=24, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s, 94, 562, 1092, 52,
        "如果求**不下降**子序列，只需把条件改成 `a[j] <= a[i]`；求**下降**则改成 `a[j] > a[i]`！",
        size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_24_lis_on2_trace(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型 (2/7)", "手推 `O(n^{2})` LIS：`[3, 1, 4, 2, 5, 3, 6]`", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "绿色格子组成一条长度为 **4** 的严格上升子序列：`1 -> 2 -> 3 -> 6`", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 100, 246, 98, 52, "`a[i]`", size=20, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 218, 246, ["3", "1", "4", "2", "5", "3", "6"],
        cell_w=114, cell_h=52, gap=14,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6", "i=7"],
        tones=["sky", "mint", "sky", "mint", "sky", "mint", "mint"],
        size=22, index_size=16,
    )

    add_text(s, 100, 356, 98, 52, "`dp[i]`", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 218, 356, ["1", "1", "2", "2", "3", "3", "4"],
        cell_w=114, cell_h=52, gap=14,
        indices=["无前驱", "无前驱", "接 1/3", "接 1", "接 2/4", "接 2", "接 3/5"],
        tones=["slate", "slate", "sky", "sky", "violet", "violet", "amber"],
        size=22, index_size=16,
    )

    # 下方前驱跳转线（1 -> 2 -> 3 -> 6）
    cx_list = [218 + idx * 128 + 57 for idx in [1, 3, 5, 6]]
    for k in range(3):
        add_arrow(s, cx_list[k], 430, cx_list[k + 1] - 6, 430, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_text(s, 218, 452, 882, 34, "最优转移链：`a[2]=1` -> `a[4]=2` -> `a[6]=3` -> `a[7]=6`（当然 `1 -> 4 -> 5 -> 6` 也是 4！）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 118, 496, 1044, 34, fill=T.SKY_TINT, border=None, radius=8)
    add_text(s, 128, 498, 1024, 30, "注意：`i=6` 时 `a[6]=3`，前面有 `a[1]=3` 但**不能接**，因为题目要求严格 `<`！", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 574, 1152, 70, "两层循环总操作数约 `n(n-1)/2`：**`O(n^{2})`**。超过 `n = 10^{4}` 就必须优化到 `O(n log n)`！", tone="amber", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_25_lis_on2_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型 (3/7)", "LIS 经典 `O(n^{2})` 完整 C++17 代码", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 540, LIS_ON2_CODE[:15],
        title="lis_on2.cpp (1/2)", hl_lines=[11, 14, 15],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, title_size=16, h=465,
    )

    add_code_box(
        s, 630, 150, 586, LIS_ON2_CODE[15:],
        title="lis_on2.cpp (2/2)", hl_lines=[1, 2, 3],
        size_px=17.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=16, title_size=16, h=264,
    )
    add_card(s, 630, 434, 586, 181, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 652, 450, 542, "√", "适用范围与口诀", tone="mint", r=18, num_size=16.5, title_size=22)
    add_bullets(s, 654, 500, 538, 108, [
        "`n <= 5000` 时直接写它，最稳！",
        "优点：**方便魔改**（求方案/权值和）。",
        "答案取 `ans = max(ans, dp[i])`。",
    ], size=19.0, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.25)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_26_lis_tail_proof(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型 (4/7)", "`O(n log n)` 飞跃：`tail[len]` 为何严格递增？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 128, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 166, 1088, 100,
        "**核心定义**：`tail[k]` = 目前找到的所有**长度为 `k`** 的上升子序列中，**最小的结尾元素**！\n"
        "贪心直觉：**相同长度下，尾巴越小，后面能接上新数的机会就越大！**",
        size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 64, 306, 560, 260, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 88, 328, 512, "1", "反证法：为何 `tail[]` 严格单调递增？", tone="violet", r=19, num_size=17, title_size=22)
    add_bullets(s, 92, 388, 504, 160, [
        "假设存在 `tail[k] >= tail[k + 1]`。",
        "取长度为 `k + 1`、结尾为 `tail[k + 1]` 的序列，",
        "**删掉最后一个数**，剩下一个长度为 `k` 的上升子序列，",
        "其结尾 **严格小于** `tail[k + 1] <= tail[k]`，矛盾！",
    ], size=19, bullet_color=T.TONES["violet"]["strong"], space_after=8, line_spacing=1.28)

    add_card(s, 656, 306, 560, 260, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 328, 512, "2", "单调有序 → 立刻二分查找！", tone="mint", r=19, num_size=17, title_size=22)
    add_bullets(s, 684, 388, 504, 160, [
        "每读入一个新数 `x`：",
        "在 `tail[1..len]` 里二分找**第一个 `>= x`** 的位置 `pos`。",
        "如果找到了：用更小的 `x` **替换** `tail[pos]`。",
        "如果没找到：`x` 比所有尾巴都大，**追加**使 `len++`！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.28)

    add_callout(s, 64, 588, 1152, 60, "每次只做 **1 次 `O(log n)` 二分**，`n = 10^{5}` 只需约 **`1.7 × 10^{6}`** 次运算，秒过！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_27_lis_tail_steps(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型 (5/7)", "步步替换图示：`[3, 1, 4, 2, 5]` 演进过程", kicker_size=18, title_size=38)

    steps = [
        ("读 `3`", ["3"], ["mint"], "当前为空，直接追加到第 1 格 → `len = 1`"),
        ("读 `1`", ["1"], ["amber"], "替换首个 `>= 1` 的 **`3 -> 1`**（尾巴更小更好接！）"),
        ("读 `4`", ["1", "4"], ["white", "mint"], "`4 > 1`，接在末尾 → `len = 2`"),
        ("读 `2`", ["1", "2"], ["white", "amber"], "替换首个 `>= 2` 的 **`4 -> 2`**（`len` 不变，潜力变强！）"),
        ("读 `5`", ["1", "2", "5"], ["white", "white", "mint"], "`5 > 2`，接在末尾 → **`len = 3`**！"),
    ]
    for i, (lbl, arr, tns, note) in enumerate(steps):
        y = 152 + i * 84
        add_card(s, 64, y, 1152, 72, tone="white", radius=14, accent_left=T.TONES["amber"]["strong"] if "amber" in tns else T.TONES["mint"]["strong"])
        add_chip(s, 88, y + 16, 112, 40, lbl, tone="sky", size=18)
        add_array_strip(s, 230, y + 14, arr, cell_w=64, cell_h=44, gap=10, tones=tns, size=20)
        add_text(s, 486, y + 10, 706, 52, note, size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 586, 1152, 62, "**重要警示**：如果末尾再读入一个 `0`，`tail` 会变成 `[0, 2, 5]` —— **长度仍对，但内容不是原序列子序列！**", tone="pink", size=19.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_28_lis_bounds(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型 (6/7)", "核心区分：`lower_bound` vs `upper_bound`", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 316,
        headers=["目标子序列类型", "允许相等？", "二分函数（在 `d[1..len]` 中查找）", "`d[]` 单调性"],
        rows=[
            ["**严格上升**（P1020 第 2 问）", "否（`<`）", "`lower_bound(d+1, d+len+1, x)`", "严格递增"],
            ["**不下降**", "是（`<=`）", "`upper_bound(d+1, d+len+1, x)`", "不降"],
            ["**不上升**（P1020 第 1 问）", "是（`>=`）", "`upper_bound(d+1, d+len+1, x, greater<int>())`", "不升"],
            ["**严格下降**", "否（`>`）", "`lower_bound(d+1, d+len+1, x, greater<int>())`", "严格递减"],
        ],
        col_widths=[312, 134, 546, 160],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "sky", None],
    )

    add_card(s, 64, 498, 560, 146, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 90, 514, 508, 30, "为什么严格上升用 `lower_bound`？", size=20.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 90, 550, 508, 78, "遇相等值 `x == d[p]` 时，**不允许**接在后面增长度，\n所以必须**覆盖**掉 `>= x` 的位置（即 `lower_bound`）！", size=18.5, color=T.TEXT, line_spacing=1.32)

    add_card(s, 656, 498, 560, 146, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 682, 514, 508, 30, "为什么不降 / 不升用 `upper_bound`？", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 682, 550, 508, 78, "遇相等值 `x == d[p]` 时，**允许**接在后面变长，\n所以要找严格越过相等段的位置（即 `upper_bound`）！", size=18.5, color=T.TEXT, line_spacing=1.32)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_29_lis_nlogn_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · LIS 模型 (7/7)", "LIS `O(n log n)` 完整 C++17 模板代码", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 540, LIS_NLOGN_CODE[:11],
        title="lis_nlogn.cpp (1/2)", hl_lines=[4, 11],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16, h=368,
    )
    add_card(s, 64, 536, 540, 108, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(
        s, 88, 546, 494, 88,
        "左闭右开 `[tail + 1, tail + len + 1)`！\n全 `< a[i]` 时返回 **`len + 1`**，直接追加！",
        size=18.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
    )

    add_code_box(
        s, 630, 150, 586, LIS_NLOGN_CODE[11:],
        title="lis_nlogn.cpp (2/2)", hl_lines=[3, 4, 5, 6, 7],
        size_px=17.5, line_h_px=28.0, head_h=36, pad_y=12, start_ln=12, title_size=16, h=368,
    )
    add_card(s, 630, 536, 586, 108, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 654, 546, 538, 88,
        "时间：**`O(n log n)`**  ·  空间：**`O(n)`**\n稳过 `n = 10^{6}` 规模！",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_30_p1020_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 建模", "洛谷 P1020 导弹拦截：NOIP 经典双问", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 126, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 168, 1092, 30, "样例输入（不给 `n`，读到 EOF！）：", size=19, color=T.TEXT_SUB, bold=True)
    add_array_strip(
        s, 0, 214, ["389", "207", "155", "300", "299", "170", "158", "65"],
        cell_w=112, cell_h=48, gap=14,
        tones=["sky", "amber", "amber", "sky", "sky", "sky", "sky", "sky"],
        size=20, center_in=(64, 1152),
    )

    add_card(s, 64, 304, 560, 260, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 326, 512, "1", "第 1 问：一套系统最多拦截几发？", tone="sky", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 92, 386, 504, 158, [
        "规则：下一发高度 **不能高于** 前一发（`<=`）。",
        "翻译：**最长不上升子序列**！",
        "样例蓝格：`389, 300, 299, 170, 158, 65`。",
        "答案：**`6`** 发！（用 `upper_bound` + `greater`）",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.28)

    add_card(s, 656, 304, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 326, 512, "2", "第 2 问：最少需要几套拦截系统？", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 684, 386, 504, 158, [
        "要让每发导弹都被某套**不上升**系统接住。",
        "样例分 2 套：蓝格 6 发 + 琥珀格 `207, 155`。",
        "由 **Dilworth 定理** → **最长严格上升子序列**！",
        "如 `207, 299`（或 `155, 170`），答案：**`2`** 套！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.28)

    add_callout(s, 64, 586, 1152, 60, "注意数据规模 `n <= 10^{5}`，必须用 **`O(n log n)`** 二分优化才能拿满分！", tone="amber", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_31_dilworth_proof(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 证明", "Dilworth 定理：为何最少系统数 = 最长上升长度？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "1", "下界：至少需要 `L` 套系统", tone="sky", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 92, 236, 504, 170, [
        "设最长**严格上升**子序列长度为 `L`。",
        "这 `L` 发导弹高度越来越高：**`h_{1} < h_{2} < ... < h_{L}`**。",
        "同一套系统只能拦不上升序列，",
        "所以这 `L` 发导弹**绝不可能在同一套系统里**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.32)
    add_rect(s, 92, 464, 504, 56, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=10)
    add_text(s, 106, 468, 476, 48, "因此：最少系统数 **`>= L`**！", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 396, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "2", "上界：贪心恰能用 `L` 套拦完", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 684, 236, 504, 170, [
        "用 `d[j]` 记录第 `j` 套系统**当前末尾高度**。",
        "新导弹 `a[i]`：交给 **`>= a[i]` 的最小末尾**系统！",
        "若没有这种系统，才被迫新开一套（`len++`）。",
        "这**逐行等价**于严格上升 LIS 的 `lower_bound`！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.32)
    add_rect(s, 684, 464, 504, 56, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_text(s, 698, 468, 476, 48, "下界 `>= L` 且构造 `= L` → **严格等于 `L`**！", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 574, 1152, 70, "这就是著名的 **Dilworth 定理**在序列上的最美应用：最小不上升链覆盖 = 最长严格上升反链！", tone="violet", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_32_p1020_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码 (1/2)", "P1020 完整代码：EOF 读入与第 1 问最长不升", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 720, P1020_CODE[:16],
        title="p1020.cpp (1/2 · 第 1 问)", hl_lines=[8, 9, 13, 14, 15],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, title_size=16, h=478,
    )
    _add_dual_cards(
        s, 808, 150, 408, 478, 20,
        ("1", "读入没有 `n`！", [
            "`while (cin >> x)`",
            "自动读到文件末尾 EOF。",
            "本地测完按 `Ctrl+D` 结束。",
        ], "amber"),
        ("2", "`greater<int>()` 用法", [
            "`d[]` 维护为**不升**序列。",
            "`upper_bound` 找第一个",
            "**严格 `< a[i]`** 的位置！",
            "相等高度可继续拦在同一套。",
        ], "sky"),
        bullet_size=18.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_33_p1020_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 3 代码 (2/2)", "P1020 完整代码：第 2 问最长上升与样例核对", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 700, P1020_CODE[16:],
        title="p1020.cpp (2/2 · 第 2 问)", hl_lines=[1, 4, 5, 6, 8],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=17, title_size=16, h=376,
    )
    _add_dual_cards(
        s, 788, 150, 428, 376, 18,
        ("1", "复用 `d[]` 无需 `memset`", [
            "我们只访问 `d[1..len2]`。",
            "`len2 = 0` 重置后自然覆盖。",
        ], "mint"),
        ("2", "样例输出双问核对", [
            "第 1 问：输出 **`6`**。",
            "第 2 问：输出 **`2`**。",
        ], "sky"),
        bullet_size=19.0,
    )
    add_callout(
        s, 64, 570, 1152, 74,
        "自检：第 1 问 `upper_bound + greater<int>()`（不升），第 2 问 `lower_bound`（严格上升）—— **绝对不能写反**！",
        tone="pink", size=20,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# S34 - S39：最长公共子序列 LCS & 排列转 LIS
# =====================================================================
def slide_34_lcs_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 模型 (1/6)", "最长公共子序列 LCS：两个字符串的二维 DP", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 294, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "1", "状态定义（推荐 1-indexed）", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 236, 504, 188, [
        "给定 `s[1..n]` 和 `t[1..m]`（前缀补空格即可）。",
        "**`dp[i][j]`** = `s[1..i]` 与 `t[1..j]` 的 LCS 长度。",
        "第 `0` 行与第 `0` 列代表空串，天然全为 **`0`**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.32)

    add_card(s, 656, 152, 560, 294, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "2", "盯住末尾 `s[i]` 与 `t[j]`", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 236, 504, 188, [
        "**情况 A：`s[i] == t[j]`**（配对成功！）",
        "双双消掉，继承左上角：`dp[i-1][j-1] + 1`。",
        "**情况 B：`s[i] != t[j]`**（无法同时留下）",
        "扔掉一个末尾：`max(上, 左)`！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.3)

    add_card(s, 64, 460, 1152, 184, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 94, 474, 1092, 32, "转移图解（看 `dp[i][j]` 的三个方向来源）", size=21, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 三个小方块 + 箭头指向右下角 dp[i][j]
    add_rect(s, 314, 534, 172, 42, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], radius=8)
    add_text(s, 314, 534, 172, 42, "`dp[i-1][j-1]` (+1)", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, 492, 558, 566, 594, color=T.TONES["mint"]["strong"], width_px=2.4)

    add_rect(s, 572, 518, 146, 38, fill=T.SKY_TINT, border=T.PRIMARY, radius=8)
    add_text(s, 572, 518, 146, 38, "`dp[i-1][j]` (上)", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 360, 588, 146, 40, fill=T.SKY_TINT, border=T.PRIMARY, radius=8)
    add_text(s, 360, 588, 146, 40, "`dp[i][j-1]` (左)", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, 512, 608, 566, 608, color=T.PRIMARY, width_px=2.4)

    add_rect(s, 572, 586, 146, 44, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], radius=8)
    add_text(s, 572, 586, 146, 44, "`dp[i][j]`", size=19, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, 645, 558, 645, 584, color=T.PRIMARY, width_px=2.4)

    add_text(s, 756, 536, 420, 86, "时间复杂度：**`O(n × m)`**\n空间复杂度：**`O(n × m)`**（可滚动）", size=19.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_35_lcs_grid(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 模型 (2/6)", "二维填表手推：`s = \"ABCB\"` vs `t = \"BDCB\"`", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 616, 488, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 568, 28, "绿色格 = **`s[i] == t[j]`**（斜左上 `+1`）   ·   琥珀格 = 最终答案", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 144, 224,
        values=[
            ["0", "0", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
            ["0", "1", "1", "1", "1"],
            ["0", "1", "1", "2", "2"],
            ["0", "1", "1", "2", "3"],
        ],
        cell_size=68, gap=8,
        highlights={
            (2, 1): "mint", (2, 4): "mint",
            (3, 3): "mint",
            (4, 1): "mint", (4, 4): "amber",
        },
        row_labels=["空", "A", "B", "C", "B"],
        col_labels=["空", "B", "D", "C", "B"],
        font_size=24, label_size=18,
    )

    _add_dual_cards(
        s, 708, 152, 508, 488, 20,
        ("1", "逐行填表要点", [
            "第 `0` 行/列全部为 `0`（空串无公共子序列）。",
            "`s[1]='A'` 在 `t` 中没出现，整行全为 `0`。",
            "`s[2]='B'` 撞见 `t[1]='B'`，得 **`1`** 并向右传导！",
        ], "sky"),
        ("2", "两个关键加分格", [
            "`(3, 3)`：`'C' == 'C'` → `dp[2][2] + 1 = 2`。",
            "`(4, 4)`：`'B' == 'B'` → `dp[3][3] + 1 = 3`！",
            "最终 LCS 长度：**`dp[4][4] = 3`**。",
        ], "mint"),
        bullet_size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_36_lcs_backtrack(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 模型 (3/6)", "倒推还原：怎么从 `dp[4][4]` 拼出 `\"BCB\"`？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 616, 488, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 88, 174, 568, 28, "从右下角 `(4, 4)` 沿蓝色/琥珀色路径倒走回 `(0, 0)`", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 144, 224,
        values=[
            ["0", "0", "0", "0", "0"],
            ["0", "0", "0", "0", "0"],
            ["0", "1", "1", "1", "1"],
            ["0", "1", "1", "2", "2"],
            ["0", "1", "1", "2", "3"],
        ],
        cell_size=68, gap=8,
        highlights={
            (4, 4): "amber", (3, 3): "amber", (2, 2): "sky", (2, 1): "amber", (1, 0): "slate",
        },
        row_labels=["空", "A", "B", "C", "B"],
        col_labels=["空", "B", "D", "C", "B"],
        font_size=24, label_size=18,
    )

    add_card(s, 708, 152, 508, 356, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 732, 174, 460, "√", "倒推三步走规则", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 736, 236, 456, 250, [
        "`(4,4)`：`'B'=='B'` → 记 **`'B'`**，去 `(3,3)`。",
        "`(3,3)`：`'C'=='C'` → 记 **`'C'`**，去 `(2,2)`。",
        "`(2,2)`：`'B'!='D'` → 左 `1` > 上 `0`，去 `(2,1)`。",
        "`(2,1)`：`'B'=='B'` → 记 **`'B'`**，去 `(1,0)` 停！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.32)

    add_callout(s, 708, 532, 508, 108, "收集顺序是倒的，最后执行\n**`reverse(res.begin(), res.end());`**\n得到 **`\"BCB\"`**（长度 3）！", tone="mint", size=19.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_37_lcs_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 模型 (4/6)", "LCS 完整代码：1-indexed 技巧与核心填表", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 738, LCS_CODE[:16],
        title="lcs.cpp (1/2 · 填表)", hl_lines=[10, 13, 14, 16],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, title_size=16, h=478,
    )
    _add_dual_cards(
        s, 824, 150, 392, 478, 20,
        ("1", "字符串补空格神技", [
            "`s = \" \" + s;`",
            "有效字符从下标 **`1`** 开始！",
            "再不用写 `s[i - 1]`！",
        ], "sky"),
        ("2", "为什么 `i - 1` 安全？", [
            "外层 `i` 从 `1` 到 `n`。",
            "访问 `dp[0][j]`、`dp[i][0]`",
            "都是合法的全局 `0` 边界。",
        ], "mint"),
        bullet_size=18.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_38_lcs_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 模型 (5/6)", "LCS 完整代码：倒推输出真实公共子序列", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 690, LCS_CODE[16:],
        title="lcs.cpp (2/2 · 倒推还原)", hl_lines=[5, 6, 7, 12],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=17, title_size=16, h=465,
    )
    _add_dual_cards(
        s, 780, 150, 436, 465, 20,
        ("1", "如果只要求长度", [
            "直接输出 `dp[n][m]` 即可！",
            "时间 **`O(n × m)`**。",
            "空间可用滚动数组压成 **`O(min(n, m))`**。",
        ], "sky"),
        ("2", "易错：别忘 `reverse`", [
            "倒推是从末尾往开头收集的。",
            "若不反转，样例会输出反转串。",
            "本题 `\"BCB\"` 恰好回文，换串就露馅！",
        ], "pink"),
        bullet_size=19.0,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_39_p1439_extension(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · LCS 拓展 (6/6)", "洛谷 P1439：两个 `1..n` 排列的 LCS 转 LIS！", kicker_size=18, title_size=38)

    add_card(s, 64, 146, 560, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 162, 512, "1", "为什么 `O(n^{2})` 不行了？", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_bullets(s, 92, 212, 504, 122, [
        "`n <= 10^{5}`，二维 `dp[n][n]` 空间直接 MLE！",
        "突破口：两个序列都是 `1..n` 的**排列**！",
        "记 `pos[x]` = 数字 `x` 在第 1 个排列中的位置。",
    ], size=18.5, bullet_color=T.PRIMARY, space_after=6, line_spacing=1.24)

    add_card(s, 656, 146, 560, 198, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 162, 512, "2", "映射例子（立刻豁然开朗）", tone="mint", r=18, num_size=16.5, title_size=22.5)
    add_bullets(s, 684, 212, 504, 122, [
        "排列 A：`[3, 2, 1, 4, 5]` → `3->1, 2->2, 1->3...`",
        "排列 B：`[1,2,3,4,5]` → 译为 `[3,2,1,4,5]`",
        "公共子序列 = B 译文里的**严格上升子序列**！",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.24)

    add_code_box(
        s, 64, 364, 748, P1439_CODE[13:23],
        title="p1439.cpp (映射 + LIS 核心)", hl_lines=[4, 5, 6, 7],
        size_px=17.5, line_h_px=24.0, head_h=34, pad_y=10, start_ln=14, title_size=16, h=294,
    )
    add_card(s, 836, 364, 380, 294, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 858, 386, 336, "√", "复杂度质变", tone="amber", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 860, 444, 332, 188, [
        "先把排列 A 存成 `pos[x] = i`。",
        "读排列 B 时查 `v = pos[x]`。",
        "直接跑 **`O(n log n)` LIS**！",
        "时间 `O(n^{2})` → **`O(n log n)`**！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.28)
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# S40 - S46：记忆化搜索专题（洛谷 P1434《滑雪》）
# =====================================================================
def slide_40_p1434_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 记搜专题 (1/7)", "洛谷 P1434 滑雪：为什么不能用普通 `for` 循环？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 540, 488, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 492, 30, "3×3 高度图（只能滑向**严格更低**的四邻格）", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_grid(
        s, 166, 224,
        values=[
            ["1", "2", "3"],
            ["8", "9", "4"],
            ["7", "6", "5"],
        ],
        cell_size=90, gap=12,
        highlights={
            (1, 1): "amber", (1, 0): "mint", (2, 0): "sky", (2, 1): "sky",
            (2, 2): "sky", (1, 2): "sky", (0, 2): "sky", (0, 1): "sky", (0, 0): "pink",
        },
        font_size=26,
    )
    add_rect(s, 96, 542, 476, 72, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], radius=12)
    add_text(
        s, 112, 548, 444, 60,
        "螺旋滑行：`9->8->7->6->5->4->3->2->1`\n最长路径共 **`9`** 个格子！",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    _add_dual_cards(
        s, 632, 152, 584, 488, 20,
        ("1", "普通 `for` 循环卡在哪？", [
            "滑行方向可能**上下左右任意拐弯**！",
            "如 `(2,2)=5` 依赖上方 `(1,2)=4`，",
            "而 `(1,0)=8` 又依赖下方 `(2,0)=7`。",
            "按行/按列枚举**必会用到未算出的格**！",
        ], "pink"),
        ("2", "记忆化搜索完美破局", [
            "定义 **`dfs(x, y)`** = 从 `(x, y)` 出发的最长长度。",
            "不用操心循环顺序，需要谁就递归叫谁！",
            "算完存进 **`memo[x][y]`**，下次直接返回！",
        ], "mint"),
        bullet_size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_41_p1434_dag(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 记搜专题 (2/7)", "严格递减 = 有向无环图（DAG），保证不会死循环！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 616, 396, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 88, 174, 568, 30, "从高向低连有向边：永远不可能走回原地！", size=20, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画有向边箭头
    nodes = {
        9: (176, 350),
        8: (302, 276),
        6: (302, 424),
        4: (438, 276),
        3: (438, 424),
        1: (574, 350),
    }
    edges = [(9, 8), (9, 6), (8, 4), (8, 3), (6, 3), (4, 1), (3, 1)]
    for u, v in edges:
        x1, y1 = nodes[u]
        x2, y2 = nodes[v]
        dx = x2 - x1
        dy = y2 - y1
        dist = (dx * dx + dy * dy) ** 0.5
        sx, sy = x1 + dx / dist * 29, y1 + dy / dist * 29
        ex, ey = x2 - dx / dist * 31, y2 - dy / dist * 31
        add_arrow(s, sx, sy, ex, ey, color=T.TONES["violet"]["strong"], width_px=2.4)

    for val, (cx, cy) in nodes.items():
        tn = "amber" if val == 9 else ("pink" if val == 1 else "sky")
        _draw_node(s, cx, cy, 27, str(val), tone=tn, size=20)
    add_text(s, 96, 482, 552, 40, "高度严格变小 → 不存在环 → **天然满足无后效性！**", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    _add_dual_cards(
        s, 708, 152, 508, 396, 18,
        ("1", "为什么要问“有没有环”？", [
            "若题目改成 `<=`（允许平着滑），",
            "`5 <-> 5` 就会互相调用导致**无限递归爆栈**！",
            "本题要求 **`<`**，绝无环路！",
        ], "pink"),
        ("2", "其实也能排序递推（进阶）", [
            "把所有格子按高度**从低到高排序**再填表，",
            "也完全合法，只是多写了排序。",
            "记忆化搜索代码更短、更直观！",
        ], "mint"),
        bullet_size=19.0,
    )

    add_callout(s, 64, 574, 1152, 68, "判断记忆化搜索能不能写的**唯一红线**：状态转移图**必须是有向无环图（DAG）**！", tone="amber", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_42_p1434_transition(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 记搜专题 (3/7)", "设计 `dfs(x, y)`：四方向转移与最小初值 `1`", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 176, 512, 30, "四方向偏移量 `dx[] / dy[]`", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 十字方向图示
    add_arrow(s, 344, 336, 344, 266, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 344, 376, 344, 446, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 314, 356, 224, 356, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 374, 356, 464, 356, color=T.PRIMARY, width_px=2.8)
    _draw_node(s, 344, 356, 34, "(x,y)", tone="amber", size=17)
    _draw_node(s, 344, 240, 26, "上", tone="sky", size=17)
    _draw_node(s, 344, 474, 26, "下", tone="sky", size=17)
    _draw_node(s, 196, 356, 26, "左", tone="sky", size=17)
    _draw_node(s, 492, 356, 26, "右", tone="sky", size=17)
    add_text(s, 386, 226, 120, 28, "`(-1, 0)`", size=17.5, color=T.TEXT_SUB, latin_family=T.F_CODE)
    add_text(s, 386, 460, 120, 28, "`(+1, 0)`", size=17.5, color=T.TEXT_SUB, latin_family=T.F_CODE)
    add_text(s, 94, 342, 74, 28, "`(0,-1)`", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.RIGHT, latin_family=T.F_CODE)
    add_text(s, 524, 342, 76, 28, "`(0,+1)`", size=17.5, color=T.TEXT_SUB, latin_family=T.F_CODE)

    add_text(s, 88, 514, 512, 30, "用 `for (int k = 0; k < 4; k++)` 干净枚举！", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    _add_dual_cards(
        s, 656, 154, 560, 404, 20,
        ("1", "为什么要先 `best = 1;`？", [
            "就算四周全都比自己高、一步都滑不动，",
            "原地站着也算**长度 1**！",
            "如果写 `best = 0`，所有答案都会少 `1`！",
        ], "amber"),
        ("2", "为什么 `memo` 初值 `0` 就够用？", [
            "因为每格的合法滑行长度**至少是 1**（绝不会是 0）。",
            "所以 `if (memo[x][y])` 为真就代表**绝对已算过**！",
            "免去 `memset(..., -1, ...)`！",
        ], "mint"),
        bullet_size=19.0,
    )

    add_callout(s, 64, 580, 1152, 66, "转移式：**`memo[x][y] = 1 + max{ dfs(nx, ny) | 合法且 h[nx][ny] < h[x][y] }`**！", tone="sky", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_43_p1434_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 记搜专题 (4/7)", "P1434 完整代码 (1/3)：数组定义与查表剪枝", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 720, P1434_CODE[:11],
        title="p1434.cpp (1/3 · 头部与查表)", hl_lines=[4, 9, 10, 11],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, title_size=16, h=398,
    )
    _add_dual_cards(
        s, 808, 150, 408, 398, 18,
        ("1", "全局 `memo` 自动归零", [
            "本题答案恒 `>= 1`，",
            "所以 `0` 天然表示未计算。",
        ], "sky"),
        ("2", "第 9 行是灵魂！", [
            "`if (memo[x][y]) return memo[x][y];`",
            "漏掉这一行立刻退化成指数爆炸！",
        ], "pink"),
        bullet_size=19.0,
    )
    add_callout(s, 64, 574, 1152, 70, "养成条件反射：写记忆化搜索函数，**进门第一句永远是查 `memo`！**", tone="pink", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_44_p1434_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 记搜专题 (5/7)", "P1434 完整代码 (2/3)：四方向转移与写回", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 730, P1434_CODE[11:21],
        title="p1434.cpp (2/3 · 四方向转移)", hl_lines=[4, 6, 7, 9],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, start_ln=12, title_size=16, h=376,
    )
    _add_dual_cards(
        s, 818, 150, 398, 376, 18,
        ("1", "先判越界再读 `h`", [
            "一定要先检查 `nx, ny` 合法，",
            "再访问 `h[nx][ny]` 防越界 RE！",
        ], "amber"),
        ("2", "返回时顺手存表", [
            "`return memo[x][y] = best;`",
            "一句完成“记忆 + 返回”。",
        ], "mint"),
        bullet_size=19.0,
    )
    add_callout(s, 64, 558, 1152, 82, "细节：`h[nx][ny] < h[x][y]` 必须是**严格小于 `<`**，写成 `<=` 在相邻等高时会无限递归爆栈！", tone="amber", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_45_p1434_code_3(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 记搜专题 (6/7)", "P1434 完整代码 (3/3)：枚举全部起点与复杂度", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, P1434_CODE[21:],
        title="p1434.cpp (3/3 · 主函数)", hl_lines=[8, 9, 10],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=22, title_size=16, h=438,
    )
    _add_dual_cards(
        s, 770, 150, 446, 438, 20,
        ("1", "不能只从最高点出发！", [
            "题目没规定起点必须是全局最高点。",
            "高点旁若直接陡降，路径可能很短！",
            "老老实实对所有 `(i, j)` 取 `max`！",
        ], "sky"),
        ("2", "复杂度怎么算？", [
            "共 **`R × C`** 个状态。",
            "每个状态内部只看 **4 个邻居**，且只算 **1 次**！",
            "总时间与空间均为 **`O(R × C)`**！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_callout(s, 64, 604, 1152, 50, "`R, C <= 100` 时总计算量仅约 `4 × 10^{4}` 次，毫秒级轻松 AC！", tone="mint", size=19.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_46_p1434_trace(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 记搜专题 (7/7)", "滑雪 `memo[][]` 填表追踪：每一格真的只算 1 次", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 540, 420, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 492, 30, "最终算完的 `memo[i][j]`（对比上一页高度图）", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 176, 224,
        values=[
            ["1", "2", "3"],
            ["8", "9", "4"],
            ["7", "6", "5"],
        ],
        cell_size=86, gap=12,
        highlights={
            (0, 0): "pink", (1, 1): "amber",
            (1, 0): "mint", (0, 1): "sky", (0, 2): "sky",
            (1, 2): "sky", (2, 2): "sky", (2, 1): "sky", (2, 0): "sky",
        },
        font_size=26,
    )
    add_text(s, 92, 520, 484, 34, "本题高度恰好是 `1..9`，`memo` 正好等于 **`1..9`**！", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 632, 152, 584, 420, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 656, 174, 536, "√", "记忆化搜索 4 行通用模板口诀", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 660, 240, 528, 304, [
        "**第 1 句 · 判边界**：越界或终止状态直接 `return`。",
        "**第 2 句 · 查备忘**：`if (memo[s] 已算) return memo[s];`",
        "**第 3 句 · 枚举转移**：遍历所有合法后继更新 `best`。",
        "**第 4 句 · 写回返回**：`return memo[s] = best;`",
        "外层遍历时，已算格 **`O(1)` 秒返**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.3)

    add_callout(s, 64, 592, 1152, 56, "这套 4 行模板通吃：滑雪、矩阵最长递增路径、树形 DP、区间 DP 与数位 DP！", tone="violet", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# S47 - S53：模型速查表、4 段式避坑卡与总结题单
# =====================================================================
def slide_47_cheatsheet_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "10 · 模型速查 (1/2)", "线性 DP 经典模型速查表（一）", kicker_size=18, title_size=38)

    add_table(
        s, 64, 166, 1152, 378,
        headers=["模型 / 题目", "状态定义", "核心转移方程", "复杂度"],
        rows=[
            ["斐波那契 / 爬楼梯", "`dp[i]` 第 `i` 项 / 方案数", "`dp[i-1] + dp[i-2]`", "`O(n)`"],
            ["数字三角形 (P1216)", "`dp[i][j]` 从 `(i,j)` 到底最大和", "`max(dp[i+1][j], dp[i+1][j+1]) + a[i][j]`", "`O(n^{2})`"],
            ["最大子段和 (P1115)", "`dp[i]` 以 `a[i]` 结尾最大和", "`max(a[i], dp[i-1] + a[i])`", "`O(n)`"],
            ["LIS 基础版", "`dp[i]` 以 `a[i]` 结尾最长长度", "`max(dp[j] + 1)` (`a[j] < a[i]`)", "`O(n^{2})`"],
        ],
        col_widths=[226, 300, 496, 130],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "amber", "violet"],
    )

    add_callout(s, 64, 574, 1152, 68, "共同规律：一维看 **`dp[i-1]` / `dp[j]`**，二维塔形/网格看 **相邻两格**！", tone="sky", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_48_cheatsheet_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "10 · 模型速查 (2/2)", "线性 DP 经典模型速查表（二）", kicker_size=18, title_size=38)

    add_table(
        s, 64, 166, 1152, 378,
        headers=["模型 / 题目", "核心思想 / 状态", "关键工具 / 转移", "复杂度"],
        rows=[
            ["LIS 二分优化", "`tail[k]` 长度 `k` 的最小结尾", "`lower_bound` (严增) / `upper_bound`", "`O(n log n)`"],
            ["导弹拦截 (P1020)", "最长不升 + Dilworth 最长严升", "`upper_bound + greater` 与 `lower_bound`", "`O(n log n)`"],
            ["LCS 最长公共子序列", "`dp[i][j]` 前 `i, j` 字符匹配", "相等左上 `+1`，否则 `max(上, 左)`", "`O(n × m)`"],
            ["滑雪 DAG (P1434)", "`memo[x][y]` 从该格滑行最长", "`1 + max(dfs(nx, ny))` (严降)", "`O(R × C)`"],
        ],
        col_widths=[226, 300, 496, 130],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["mint", "amber", "violet", "sky"],
    )

    add_callout(s, 64, 574, 1152, 68, "拓展联动：两个 `1..n` 排列的 LCS（P1439）映射下标后秒变 **`O(n log n)` LIS**！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_49_pitfalls_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "11 · 避坑卡 (1/3)", "高频避坑卡：全负数初值 & LIS 二分函数", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 158, 1152, 224, "1", "最大子段和把 `ans` 初始化成 `0`",
        "习惯性写 `ll ans = 0;`\n忘了子段要求“非空”",
        "输入 `[-5, -2, -9]`\n误输出 `0`（应 `-2`）",
        "`dp[1] = a[1];`\n`ll ans = dp[1];`",
        "全负也非空\n初值取首项",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 410, 1152, 224, "2", "LIS 把 `lower_bound` 与 `upper_bound` 用反",
        "没分清题目是否允许\n相等元素接在后面",
        "`[2, 2, 2]` 求严格上升\n误用 `upper_bound` 得 3",
        "严增用 `lower_bound`\n不降用 `upper_bound`",
        "严增用 lower\n允许等 upper",
        tone="amber",
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_50_pitfalls_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "11 · 避坑卡 (2/3)", "高频避坑卡：LCS 下标越界 & 记搜忘查表", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 158, 1152, 224, "3", "LCS 下标从 `0` 开始导致 `i - 1` 越界",
        "直接用 `string` 原下标\n却访问 `dp[i - 1][j - 1]`",
        "`i = 0` 时读 `dp[-1][-1]`\n随机垃圾值或段错误 RE",
        "`s = \" \" + s; t = \" \" + t;`\n循环 `i = 1..n, j = 1..m`",
        "串前补空格\n统一 1-indexed",
        tone="violet",
    )
    _add_pitfall_card(
        s, 64, 410, 1152, 224, "4", "记忆化搜索漏写 `if (memo[x][y]) return`",
        "只记得最后存 `memo`\n却忘了函数开头查表",
        "每个格子重复爆搜\n退回 `O(2^{n})` 直接 TLE",
        "`if (memo[x][y])`\n`    return memo[x][y];`",
        "记搜进门句\n先查备忘录",
        tone="pink",
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_51_pitfalls_3(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "11 · 避坑卡 (3/3)", "高频避坑卡：`tail[]` 误输出 & 爆 `int` / 等高环", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 158, 1152, 224, "5", "把二分优化的 `tail[]` 当真实子序列输出",
        "误以为 `tail[1..len]`\n保存的是同一条子序列",
        "`[3, 4, 1]` 后 `tail=[1, 4]`\n`1` 竟跑到了 `4` 前面",
        "只取 `len` 作长度；\n需方案则记前驱或 `O(n^{2})`",
        "tail 只保长\n切勿当答案",
        tone="sky",
    )
    _add_pitfall_card(
        s, 64, 410, 1152, 224, "6", "滑雪误写 `<=` 成环 & 最大子段和爆 `int`",
        "高度判断放宽成 `<=`\n或累加数组只开 `int`",
        "相邻等高来回递归爆栈\n超大总和溢出成负数",
        "严判 `h[nx][ny] < h[x][y]`\n总和一律 `long long`",
        "严降才无环\n求和开 ll",
        tone="amber",
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_52_practice_guide(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "12 · 刷题进阶", "拿到一道新 DP 题，推荐按这 3 档步骤练习", kicker_size=18, title_size=38)

    tiers = [
        ("第 1 档 · 稳入门", "sky", [
            "**P1216** 数字三角形（塔形）",
            "**P1115** 最大子段和（全负数）",
            "目标：10 分钟一次 AC！",
        ], "先定状态 + 1-indexed 边界！"),
        ("第 2 档 · 练思维", "mint", [
            "**P1020** 导弹拦截（双问二分）",
            "**P1091** 合唱队形（正反 LIS）",
            "目标：吃透 `lower / upper`。",
        ], "学会“以 `i` 结尾”的正反拼接！"),
        ("第 3 档 · 破瓶颈", "violet", [
            "**P1434** 滑雪（DAG 记搜）",
            "**P1439** 排列 LCS（转 LIS）",
            "目标：无环搜 + 模型转化！",
        ], "先问：能否转成已知模型？"),
    ]
    for idx, (title, tone, items, note) in enumerate(tiers):
        x = 64 + idx * 396
        add_card(s, x, 156, 360, 404, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_chip(s, x + 26, 182, 196, 40, title, tone=tone, size=17.5)
        add_bullets(s, x + 26, 246, 308, 224, items, size=19.5, bullet_color=T.TONES[tone]["strong"], space_after=14, line_spacing=1.32)
        add_rect(s, x + 24, 480, 312, 56, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], radius=10)
        add_text(s, x + 32, 484, 296, 48, note, size=17.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 584, 1152, 62, "小窍门：每 AC 一道 DP 题，强制自己用一句话写下**“`dp[i]` 表示……”**，进步飞快！", tone="amber", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_53_summary(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "12 · 总结与题单", "一页回顾第 24 讲 & 课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "第 24 讲核心收获速览", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 316, [
        "**破冰三部曲**：暴力递归 → 记忆化 → 递推填表。",
        "**三大性质**：重叠子问题、最优子结构、无后效性。",
        "**四步设计法**：状态、转移、边界、顺序与答案。",
        "**经典线性 DP**：数字三角形、最大子段和、LIS、LCS。",
        "**记搜专题**：无环图（DAG）优先用记忆化搜索！",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 152, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "课后必刷线性 DP 题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 682, 224, 508, 288,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1216", "数字三角形", "二维 DP 入门"],
            ["P1115", "最大子段和", "以 `i` 结尾 + 全负数"],
            ["P1020", "导弹拦截", "LIS 二分 + Dilworth"],
            ["P1439", "两个排列的 LCS", "LCS 转 LIS 进阶"],
            ["P1434", "滑雪", "DAG 记忆化搜索"],
        ],
        col_widths=[104, 188, 216],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 684, 518, 504, 34,
        "下一讲预告（第 25 讲）：**背包 DP 全家桶**",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(s, 64, 588, 1152, 62, "恭喜正式跨入动态规划（DP）的大门！把这 5 道经典题亲手敲一遍，你就会彻底爱上 DP！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


SLIDES = [
    slide_01_cover,
    slide_02_roadmap,
    slide_03_climb_fib,
    slide_04_fib_tree,
    slide_05_fib_naive_code,
    slide_06_fib_memo,
    slide_07_fib_dp,
    slide_08_grid_paths,
    slide_09_three_props,
    slide_10_four_steps,
    slide_11_iter_vs_memo,
    slide_12_triangle_intro,
    slide_13_triangle_dirs,
    slide_14_triangle_trace,
    slide_15_p1216_code_1,
    slide_16_p1216_code_2,
    slide_17_maxsub_intro,
    slide_18_maxsub_why_end,
    slide_19_maxsub_transition,
    slide_20_maxsub_trace,
    slide_21_p1115_code_1,
    slide_22_p1115_code_2,
    slide_23_lis_concept,
    slide_24_lis_on2_trace,
    slide_25_lis_on2_code,
    slide_26_lis_tail_proof,
    slide_27_lis_tail_steps,
    slide_28_lis_bounds,
    slide_29_lis_nlogn_code,
    slide_30_p1020_intro,
    slide_31_dilworth_proof,
    slide_32_p1020_code_1,
    slide_33_p1020_code_2,
    slide_34_lcs_intro,
    slide_35_lcs_grid,
    slide_36_lcs_backtrack,
    slide_37_lcs_code_1,
    slide_38_lcs_code_2,
    slide_39_p1439_extension,
    slide_40_p1434_intro,
    slide_41_p1434_dag,
    slide_42_p1434_transition,
    slide_43_p1434_code_1,
    slide_44_p1434_code_2,
    slide_45_p1434_code_3,
    slide_46_p1434_trace,
    slide_47_cheatsheet_1,
    slide_48_cheatsheet_2,
    slide_49_pitfalls_1,
    slide_50_pitfalls_2,
    slide_51_pitfalls_3,
    slide_52_practice_guide,
    slide_53_summary,
]


def build():
    assert len(SLIDES) == TOTAL, f"Expected {TOTAL} slides, got {len(SLIDES)}"
    prs = new_deck()
    for idx, fn in enumerate(SLIDES, 1):
        fn(prs, idx)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
