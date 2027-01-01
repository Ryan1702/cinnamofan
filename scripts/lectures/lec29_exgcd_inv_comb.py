"""生成第 29 讲 PPTX：扩欧、乘法逆元与组合计数（CinnamoFan 天空浅蓝白主题，43 页课堂投影大字版）.

设计铁律：
- 严守 PPTX_DESIGN_SPEC.md：1280x720 px、双字体零回落、原生 OpenXML 上下标、
  主卡间距 16-24 px、内部元素间距 >= 8-12 px、代码框 >= 17.5 px 且高亮精准对齐。
- 严守 CPP_STYLE_SPEC.md：Allman 大括号、4 空格缩进、Vim = 空格、函数间零空行、
  typedef long long ll;、Maxn、i++、显式 return 0;、朴素易懂 C++17。
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_formula,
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

TOTAL = 43
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 29 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "29-扩欧、乘法逆元与组合计数.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 7 个完整 C++17 程序（幻灯片分段展示 + 独立提取 g++-15 编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数之间零空行
# =====================================================================
EXGCD_SOLVE_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll exgcd(ll a, ll b, ll &x, ll &y)",
    "{",
    "    if (b == 0)",
    "    {",
    "        x = 1;",
    "        y = 0;",
    "        return a;",
    "    }",
    "    ll d = exgcd(b, a % b, y, x);",
    "    y -= a / b * x;",
    "    return d;",
    "}",
    "int main()",
    "{",
    "    ll a, b, c, x, y;",
    "    cin >> a >> b >> c;",
    "    ll d = exgcd(a, b, x, y);",
    "    if (c % d != 0)",
    "    {",
    "        cout << \"No solution\\n\";",
    "        return 0;",
    "    }",
    "    ll step = b / d;",
    "    ll x0 = ((x * (c / d)) % step + step) % step;",
    "    ll y0 = (c - a * x0) / b;",
    "    cout << x0 << ' ' << y0 << '\\n';",
    "    return 0;",
    "}",
]

P1082_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll exgcd(ll a, ll b, ll &x, ll &y)",
    "{",
    "    if (b == 0)",
    "    {",
    "        x = 1;",
    "        y = 0;",
    "        return a;",
    "    }",
    "    ll d = exgcd(b, a % b, y, x);",
    "    y -= a / b * x;",
    "    return d;",
    "}",
    "int main()",
    "{",
    "    ll a, b, x, y;",
    "    cin >> a >> b;",
    "    exgcd(a, b, x, y);",
    "    ll ans = (x % b + b) % b;",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

FERMAT_INV_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll qpow(ll a, ll b, ll p)",
    "{",
    "    ll res = 1;",
    "    a %= p;",
    "    while (b > 0)",
    "    {",
    "        if (b & 1)",
    "            res = res * a % p;",
    "        a = a * a % p;",
    "        b >>= 1;",
    "    }",
    "    return res;",
    "}",
    "int main()",
    "{",
    "    ll a, p;",
    "    cin >> a >> p;",
    "    if (a % p == 0)",
    "        cout << -1 << '\\n';",
    "    else",
    "        cout << qpow(a, p - 2, p) << '\\n';",
    "    return 0;",
    "}",
]

EXGCD_INV_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll exgcd(ll a, ll b, ll &x, ll &y)",
    "{",
    "    if (b == 0)",
    "    {",
    "        x = 1;",
    "        y = 0;",
    "        return a;",
    "    }",
    "    ll d = exgcd(b, a % b, y, x);",
    "    y -= a / b * x;",
    "    return d;",
    "}",
    "int main()",
    "{",
    "    ll a, m, x, y;",
    "    cin >> a >> m;",
    "    ll d = exgcd(a, m, x, y);",
    "    if (d != 1)",
    "        cout << -1 << '\\n';",
    "    else",
    "        cout << (x % m + m) % m << '\\n';",
    "    return 0;",
    "}",
]

P3811_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 3000000",
    "using namespace std;",
    "typedef long long ll;",
    "ll inv[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    ll p;",
    "    scanf(\"%d%lld\", &n, &p);",
    "    inv[1] = 1;",
    "    for (int i = 2; i <= n; i++)",
    "        inv[i] = (p - p / i) * inv[p % i] % p;",
    "    for (int i = 1; i <= n; i++)",
    "        printf(\"%lld\\n\", inv[i]);",
    "    return 0;",
    "}",
]

PASCAL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 2000",
    "using namespace std;",
    "typedef long long ll;",
    "ll C[Maxn + 5][Maxn + 5];",
    "void init(int n, ll mod)",
    "{",
    "    for (int i = 0; i <= n; i++)",
    "    {",
    "        C[i][0] = 1 % mod;",
    "        for (int j = 1; j <= i; j++)",
    "            C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % mod;",
    "    }",
    "}",
    "int main()",
    "{",
    "    int n, q;",
    "    ll mod;",
    "    cin >> n >> mod >> q;",
    "    init(n, mod);",
    "    while (q--)",
    "    {",
    "        int a, b;",
    "        cin >> a >> b;",
    "        if (b < 0 || b > a)",
    "            cout << 0 << '\\n';",
    "        else",
    "            cout << C[a][b] << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

COMB_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "#define MOD 1000000007",
    "using namespace std;",
    "typedef long long ll;",
    "ll fac[Maxn + 5], invFac[Maxn + 5];",
    "ll qpow(ll a, ll b)",
    "{",
    "    ll res = 1;",
    "    a %= MOD;",
    "    while (b > 0)",
    "    {",
    "        if (b & 1)",
    "            res = res * a % MOD;",
    "        a = a * a % MOD;",
    "        b >>= 1;",
    "    }",
    "    return res;",
    "}",
    "void init(int n)",
    "{",
    "    fac[0] = 1;",
    "    for (int i = 1; i <= n; i++)",
    "        fac[i] = fac[i - 1] * i % MOD;",
    "    invFac[n] = qpow(fac[n], MOD - 2);",
    "    for (int i = n; i >= 1; i--)",
    "        invFac[i - 1] = invFac[i] * i % MOD;",
    "}",
    "ll C(int n, int m)",
    "{",
    "    if (m < 0 || m > n)",
    "        return 0;",
    "    return fac[n] * invFac[m] % MOD * invFac[n - m] % MOD;",
    "}",
    "int main()",
    "{",
    "    int q, maxN = 0;",
    "    cin >> q;",
    "    vector<pair<int, int>> qs(q);",
    "    for (int i = 0; i < q; i++)",
    "    {",
    "        cin >> qs[i].first >> qs[i].second;",
    "        maxN = max(maxN, qs[i].first);",
    "    }",
    "    init(maxN);",
    "    for (int i = 0; i < q; i++)",
    "        cout << C(qs[i].first, qs[i].second) << '\\n';",
    "    return 0;",
    "}",
]


# =====================================================================
# 共享视觉辅助函数
# =====================================================================
def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.0):
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22.0)
        add_bullets(
            slide, x + 22, cy + 64, w - 40, h1 - 76, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.24,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, cause, counter, right, motto, tone="pink"):
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 12, w - 44, num, title, tone=tone, r=17, num_size=16.5, title_size=22.0)
    band_y = y + 58
    band_h = h - 72
    specs = [
        ("触发原因", cause, "slate", 268),
        ("错误写法", counter, "pink", 272),
        ("正确写法", right, "mint", 324),
        ("自检口诀", motto, "amber", 208),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=10)
        add_rect(slide, cx, band_y, bw, 30, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 16, bw, 14, fill=tn["border"], border=None)
        add_text(
            slide, cx + 8, band_y, bw - 16, 30, label,
            size=16.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 34, bw - 20, band_h - 40, body,
            size=17.0, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.24,
            code_color=tn["text"],
        )
        cx += bw + gap


def _code_slide_split(
    prs, page_no, kicker, title, lines, file_title, start_ln, hl_lines,
    top_spec, bot_spec, code_w=732, size_px=18.0, line_h_px=27.5, bullet_size=19.0, callout_spec=None,
):
    s = add_blank_slide(prs)
    add_header(s, kicker, title, kicker_size=18, title_size=38)
    box_h = add_code_box(
        s, 64, 148, code_w, lines,
        title=file_title, hl_lines=hl_lines,
        size_px=size_px, line_h_px=line_h_px,
        head_h=36, pad_y=12, start_ln=start_ln, title_size=15.5,
    )
    if callout_spec is not None:
        ctext, ctone = callout_spec
        cy = 148 + box_h + 18
        ch = min(84, 654 - cy)
        if ch >= 52:
            add_callout(s, 64, cy, code_w, ch, ctext, tone=ctone, size=18.5, align=PP_ALIGN.CENTER)
    rx = 64 + code_w + 22
    rw = 1216 - rx
    _add_dual_cards(s, rx, 148, rw, 502, 18, top_spec, bot_spec, bullet_size=bullet_size)
    add_footer(s, page_no, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 01–02: 封面与学习地图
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 29 讲", tone="sky", size=17)

    add_text(s, 72, 196, 636, 144, "扩欧、乘法逆元\n与组合计数", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 356, 620, 36, "exgcd  ·  Modular Inverse  ·  C(n, m) mod P", size=20, color=T.PRIMARY, bold=True, latin_family=T.F_CODE, line_spacing=1.0)
    add_rect(s, 72, 408, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 432, 608, 86,
        "聚焦同余求解与计数三大基石：讲透裴蜀定理与 `exgcd` 回代、三种逆元选型与百万级组合数取模。",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )
    add_chip(s, 72, 544, 188, 42, "洛谷 P1082 同余", tone="sky", size=16.5)
    add_chip(s, 276, 544, 188, 42, "洛谷 P3811 逆元", tone="violet", size=16.5)
    add_chip(s, 480, 544, 188, 42, "百万级 C(n, m)", tone="mint", size=16.5)
    add_text(s, 72, 640, 640, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED, line_spacing=1.0)

    # 右侧预览卡：三大支柱递进链
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 152, 420, 34, "本讲三大核心武器递进链", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_flow_node(s, 778, 206, 396, 86, "1. 扩展欧几里得 exgcd", "解 ax + by = gcd(a, b) 与通解平移", tone="sky", title_size=21, sub_size=16)
    add_arrow(s, 976, 296, 976, 330, color=T.PRIMARY, width_px=2.6)
    add_flow_node(s, 778, 334, 396, 86, "2. 乘法逆元全家桶", "费马小定理 / exgcd / O(n) 线性递推", tone="violet", title_size=21, sub_size=16)
    add_arrow(s, 976, 424, 976, 458, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 778, 462, 396, 86, "3. 组合数 C(n, m) 取模", "杨辉三角 O(n^{2})  &  阶乘逆元 O(n)", tone="mint", title_size=21, sub_size=16)
    add_text(s, 766, 560, 420, 26, "同余方程  →  模意义除法  →  高效组合计数", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "拆分后更从容：三大模块彻底讲透同余与计数", kicker_size=18, title_size=38)

    specs = [
        ("01", "裴蜀定理与 exgcd", "第 03–15 页", "sky", [
            "欧几里得回代推导与 `(y, x)` 交换",
            "`exgcd(11, 7)` 递推与回溯展开图",
            "通解族、数轴平移与最小正整数解",
            "模板：`ax+by=c` & 洛谷 **P1082**",
        ]),
        ("02", "乘法逆元全家桶", "第 16–28 页", "violet", [
            "模意义为何不能先取模再做除法？",
            "费马小定理：质数模数一行快速幂",
            "`exgcd` 求逆元：合数模数的救星",
            "线性递推依赖图 & 洛谷 **P3811**",
        ]),
        ("03", "组合数 C(n, m) 双法", "第 29–39 页", "mint", [
            "对称性、边界约定与杨辉金字塔",
            "纯加法 `C[i][j]`：兼容合数模数",
            "百万级阶乘 + 逆元倒推流水线",
            "选型总表 & 第 40–43 页避坑/题单",
        ]),
    ]
    cw = 368
    gap = 24
    for i, (num, title, span, tone, items) in enumerate(specs):
        cx = 64 + i * (cw + gap)
        add_card(s, cx, 154, cw, 386, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 22, 178, cw - 44, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_chip(s, cx + 22, 232, 134, 34, span, tone=tone, size=16)
        add_bullets(s, cx + 22, 286, cw - 44, 240, items, size=18.0, bullet_color=T.TONES[tone]["strong"], space_after=10, line_spacing=1.28)

    add_callout(
        s, 64, 566, 1152, 82,
        "本讲由原第 29 讲独立拆分扩容：只聚焦 **「同余方程 → 逆元 → 组合数」** 一条主线；\n"
        "**容斥原理与矩阵快速幂** 已独立升格为全新的 **第 30 讲**，每一块都留足图解与代码空间！",
        tone="amber", size=19.5,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 03–15: 模块一 · 裴蜀定理与扩展欧几里得 exgcd
# =====================================================================
def slide_03_gcd_review(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "从欧几里得算法出发：余数一路变小直达 gcd", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 198, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 1080, "1", "回顾：辗转相除的核心等式", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_flow_node(s, 112, 232, 270, 86, "gcd(a, b)", "原问题（b ≠ 0）", tone="sky", title_size=22, sub_size=16.5)
    add_arrow(s, 388, 275, 444, 275, color=T.PRIMARY, width_px=2.6)
    add_flow_node(s, 450, 232, 300, 86, "gcd(b, a % b)", "规模严格缩减", tone="violet", title_size=22, sub_size=16.5)
    add_arrow(s, 756, 275, 812, 275, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 818, 232, 350, 86, "终点：b == 0", "返回 a = gcd，且 1·a + 0·0 = a", tone="mint", title_size=21, sub_size=16)

    add_card(s, 64, 376, 564, 186, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 90, 396, 510, "2", "普通 gcd 丢掉了什么信息？", tone="violet", r=18, num_size=16.5, title_size=22)
    add_bullets(s, 90, 448, 510, 100, [
        "它只把答案 `gcd(a, b)` 传了回来。",
        "却把每一步的**商 `a / b`** 随手扔掉了！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 652, 376, 564, 186, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 396, 510, "3", "扩展欧几里得 exgcd 多干一件事", tone="mint", r=18, num_size=16.5, title_size=22)
    add_bullets(s, 678, 448, 510, 100, [
        "求 `d = gcd(a, b)` 的**同时**顺路回代。",
        "找到整数 `(x, y)` 使 **`ax + by = d`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 584, 1152, 66, "核心直觉：**顺着余数下去找 `gcd`，顺着商倒推回来凑系数 `(x, y)`！**", tone="sky", size=20.5)
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_bezout(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "裴蜀定理：方程 ax + by = c 什么时候有整数解？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 150, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 174, 1088, 36, "裴蜀定理（Bézout's Identity）", size=23, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(
        s, 96, 220, 1088, 66,
        "对于不全为 `0` 的整数 `a, b`，设 `d = gcd(a, b)`，则**必定存在**整数 `x, y` 使得 `ax + by = d`。\n"
        "更一般地，方程 **`ax + by = c`** 有整数解，**当且仅当 `d` 能整除 `c`**（即 `c % d == 0`）。",
        size=19.5, color=T.TEXT, line_spacing=1.36,
    )

    add_card(s, 64, 326, 564, 240, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 350, 510, "√", "有解示例：`6x + 9y = 15`", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 90, 404, 510, 146, [
        "`gcd(6, 9) = 3`，而 `15 % 3 == 0` → **有解！**",
        "基础解：`6 × (-1) + 9 × 1 = 3`。",
        "两边同乘 `15 / 3 = 5`：得 `x = -5, y = 5`。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 652, 326, 564, 240, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 678, 350, 510, "×", "无解反例：`6x + 9y = 4`", tone="pink", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 678, 404, 510, 146, [
        "左边 `6x + 9y = 3(2x + 3y)` 必是 `3` 的倍数。",
        "右边 `4` 不是 `3` 的倍数（`4 % 3 != 0`）。",
        "试遍全宇宙整数，左边也永远凑不出 `4`！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_callout(s, 64, 588, 1152, 62, "读题第一反应：看到 `ax + by = c` 整数解，先算 `d = gcd(a, b)` 并判 **`c % d != 0`**！", tone="amber", size=20.0)
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_exgcd_derive_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · exgcd 推导 (1/2)", "递归边界与子问题的代数方程", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 564, 232, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 178, 510, "1", "递归终点：`b == 0` 时直接给出答案", tone="mint", r=18, num_size=16.5, title_size=22)
    add_rect(s, 92, 236, 508, 66, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=10)
    add_text(s, 108, 236, 476, 66, "a · 1 + 0 · 0 = a = gcd(a, 0)", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 92, 316, 508, 54, "所以只需赋值 **`x = 1, y = 0`** 并返回 `a`！", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 652, 154, 564, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 678, 178, 510, "2", "假设下一层递归已经成功返回", tone="sky", r=18, num_size=16.5, title_size=22)
    add_rect(s, 680, 236, 508, 66, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.4, radius=10)
    add_text(s, 696, 236, 476, 66, "b · x1 + (a % b) · y1 = d", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 680, 316, 508, 54, "目标：用已知的 `x1, y1` 拼出本层的 `x, y`！", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 64, 410, 1152, 160, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 434, 1088, 34, "关键桥梁：把取模 `a % b` 还原成整数除法（C++ 向零取整，对正整数严格成立）", size=21.5, color=T.TONES["violet"]["text"], bold=True, line_spacing=1.0)
    add_rect(s, 220, 482, 840, 64, fill=T.WHITE, border=T.TONES["violet"]["border"], border_w=1.4, radius=10)
    add_text(s, 236, 482, 808, 64, "a % b  =  a  -  (a / b) × b", size=24, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_callout(s, 64, 588, 1152, 62, "下一页只需把这条恒等式代回方程、合并同类项，递推公式自己就会跳出来！", tone="sky", size=20)
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_exgcd_derive_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · exgcd 推导 (2/2)", "三行合并同类项，直接推出回代公式！", kicker_size=18, title_size=38)

    steps = [
        ("1", "原方程", "b · x1 + (a % b) · y1 = d", "slate", "假设下层递归已求出的解"),
        ("2", "展开余数", "b · x1 + (a - (a / b) · b) · y1 = d", "sky", "用 a - (a / b) · b 替换 a % b"),
        ("3", "合并同类项", "a · y1 + b · (x1 - (a / b) · y1) = d", "violet", "把含 a 的项和含 b 的项分开"),
        ("4", "对比系数", "x = y1 ,    y = x1 - (a / b) · y1", "mint", "与 a · x + b · y = d 一一对应！"),
    ]
    y = 152
    for num, label, eq, tone, note in steps:
        tn = T.TONES[tone]
        add_card(s, 64, y, 1152, 92, tone="white", radius=14, accent_left=tn["strong"])
        add_badge_title_row(s, 88, y + 26, 200, num, label, tone=tone, r=19, num_size=17, title_size=21.5)
        add_rect(s, 294, y + 18, 536, 56, fill=tn["fill"], border=tn["border"], border_w=1.4, radius=10)
        add_text(s, 306, y + 18, 512, 56, eq, size=20.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, 850, y + 18, 344, 56, note, size=18.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        if num != "4":
            add_arrow(s, 562, y + 93, 562, y + 111, color=tn["strong"], width_px=2.4)
        y += 110

    add_callout(s, 64, 592, 1152, 58, "验证：当 `a, b > 0` 时，每层返回的 `(x, y)` 都严格满足 `a · x + b · y = gcd(a, b)`！", tone="mint", size=20)
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_exgcd_swap_trick(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "代码的神来之笔：传参交换 `(y, x)` 省掉临时变量", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 564, 240, tone="white", radius=16, accent_top=T.TONES["slate"]["strong"])
    add_badge_title_row(s, 90, 174, 510, "A", "直观但略啰嗦的写法", tone="slate", r=18, num_size=16.5, title_size=22)
    add_code_box(s, 88, 226, 516, [
        "ll x1, y1;",
        "ll d = exgcd(b, a % b, x1, y1);",
        "x = y1;",
        "y = x1 - a / b * y1;",
    ], title="exgcd_verbose.cpp", hl_lines=[3, 4], size_px=17.8, line_h_px=28.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5)

    add_card(s, 652, 152, 564, 240, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 174, 510, "B", "竞赛最经典交换写法（强烈推荐）", tone="mint", r=18, num_size=16.5, title_size=22)
    add_code_box(s, 676, 226, 516, [
        "ll d = exgcd(b, a % b, y, x);",
        "y -= a / b * x;",
        "return d;",
        "// 返回瞬间已完成 x = y1, y = x1!",
    ], title="exgcd_short.cpp", hl_lines=[1, 2], size_px=17.8, line_h_px=28.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5)

    # 底部引用交换图示
    add_card(s, 64, 414, 1152, 166, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 430, 1096, 30, "引用参数绑定图示：调用 `exgcd(b, a % b, y, x)` 后内存里发生了什么？", size=20.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_flow_node(s, 110, 474, 250, 82, "子层形参 x1", "实际写入父层 y", tone="sky", title_size=20, sub_size=16)
    add_arrow(s, 366, 515, 424, 515, color=T.PRIMARY, width_px=2.4)
    add_flow_node(s, 430, 474, 250, 82, "子层形参 y1", "实际写入父层 x", tone="violet", title_size=20, sub_size=16)
    add_arrow(s, 686, 515, 744, 515, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 750, 474, 418, 82, "再执行 y -= a / b * x", "即 y = x1 - (a / b) · y1，x = y1！", tone="mint", title_size=20, sub_size=16)

    add_callout(s, 64, 596, 1152, 54, "记牢顺序：先 **交换传** `(y, x)`，再减 `y -= a / b * x`，两行搞定零临时变量！", tone="amber", size=19.5)
    add_footer(s, 7, TOTAL, LABEL, size=15)


def slide_08_exgcd_trace_tree(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 手推可视化", "完整展开 `exgcd(11, 7)`：下行求余，上行回代！", kicker_size=18, title_size=38)

    # 左列：下行递归展开；右列：上行回代 (x, y) —— 全部经过严格手算验算！
    add_chip(s, 112, 146, 320, 36, "下行递归：余数不断变小", tone="sky", size=17)
    add_chip(s, 624, 146, 360, 36, "上行回代：y -= (a / b) · x", tone="mint", size=17)

    down_nodes = [
        ("exgcd(11, 7)", "商 q = 1，余 r = 4", "sky"),
        ("exgcd(7, 4)", "商 q = 1，余 r = 3", "sky"),
        ("exgcd(4, 3)", "商 q = 1，余 r = 1", "sky"),
        ("exgcd(3, 1)", "商 q = 3，余 r = 0", "sky"),
        ("exgcd(1, 0)", "终点返回 d = 1", "amber"),
    ]
    up_nodes = [
        ("(x, y) = (2, -3)", "11·2 + 7·(-3) = 1  √", "mint"),
        ("(x, y) = (-1, 2)", "7·(-1) + 4·2 = 1  √", "violet"),
        ("(x, y) = (1, -1)", "4·1 + 3·(-1) = 1  √", "violet"),
        ("(x, y) = (0, 1)", "3·0 + 1·1 = 1  √", "violet"),
        ("(x, y) = (1, 0)", "基准：x = 1, y = 0", "amber"),
    ]
    ys = [196, 282, 368, 454, 540]
    nh = 64
    for i in range(5):
        dy = ys[i]
        lt, ls, ltone = down_nodes[i]
        rt, rs, rtone = up_nodes[i]
        add_flow_node(s, 88, dy, 368, nh, lt, ls, tone=ltone, title_size=19, sub_size=16)
        add_flow_node(s, 608, dy, 412, nh, rt, rs, tone=rtone, title_size=19, sub_size=16)
        if i < 4:
            add_arrow(s, 272, dy + nh + 2, 272, ys[i + 1] - 2, color=T.PRIMARY, width_px=2.3)
            add_arrow(s, 814, ys[i + 1] - 2, 814, dy + nh + 2, color=T.TONES["mint"]["strong"], width_px=2.3)
        else:
            # 底部左右转弯箭头：终点把 (1, 0) 交给右列往上回代
            add_arrow(s, 462, dy + nh / 2, 602, dy + nh / 2, color=T.TONES["amber"]["strong"], width_px=2.6)
            add_rect(s, 488, dy + 6, 86, 24, fill=T.WHITE, border=T.TONES["amber"]["border"], border_w=1.2, radius=12)
            add_text(s, 488, dy + 6, 86, 24, "回代起点", size=14.5 if False else 16, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右侧回代计算标签
    calcs = ["y=-1-1×2=-3", "y=1-1×(-1)=2", "y=0-1×1=-1", "y=1-3×0=1"]
    for i, c in enumerate(calcs):
        my = (ys[i] + nh + ys[i + 1]) / 2.0
        add_rect(s, 1032, my - 15, 190, 30, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=10)
        add_text(s, 1036, my - 15, 182, 30, c, size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 顶层结果小徽章
    add_chip(s, 1032, 196 + 14, 190, 36, "最终解 (2, -3)", tone="mint", size=16.5)

    add_callout(s, 64, 616, 1152, 42, "每一层回代都满足 `a · x + b · y = 1`，最终返回 `d = 1, x = 2, y = -3`！", tone="mint", size=18.5)
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_exgcd_scale_c(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "从 `ax + by = d` 推广到任意右端 `ax + by = c`", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 146, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 172, 1080, "1", "三步求解 `ax + by = c` 的一组特解", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_flow_node(s, 92, 224, 320, 56, "① 调用 exgcd(a, b, x, y)", tone="sky", title_size=18.5)
    add_arrow(s, 418, 252, 456, 252, color=T.PRIMARY, width_px=2.3)
    add_flow_node(s, 462, 224, 320, 56, "② 若 c % d != 0 则无解", tone="pink", title_size=18.5)
    add_arrow(s, 788, 252, 826, 252, color=T.PRIMARY, width_px=2.3)
    add_flow_node(s, 832, 224, 356, 56, "③ 等比放大 × (c / d)", tone="mint", title_size=18.5)

    add_card(s, 64, 316, 668, 256, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 90, 336, 616, "2", "手算例题：求 `15x + 6y = 9` 的最小正整数 `x`", tone="violet", r=18, num_size=16.5, title_size=21.5)
    add_table(
        s, 86, 388, 624, 166,
        headers=["步骤", "计算过程", "当前结果"],
        rows=[
            ["求 gcd", "`exgcd(15, 6)`", "`d=3, x=1, y=-2`"],
            ["判整除", "`9 % 3 == 0`（有解）", "放大倍率 `c/d = 3`"],
            ["放大解", "`x'=1×3, y'=-2×3`", "`(3,-6)`, `step = 2`"],
            ["拉回正", "`x0 = (3 % 2 + 2) % 2`", "`x0 = 1, y0 = -1` √"],
        ],
        col_widths=[108, 276, 240], header_size=17.5, cell_size=17.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", "sky", "violet", "mint"],
    )

    add_card(s, 756, 316, 460, 256, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 782, 338, 408, "!", "防溢出铁律：先除再乘", tone="amber", r=18, num_size=16.5, title_size=22)
    add_bullets(s, 782, 396, 408, 156, [
        "放大时务必写 **`c / d`** 先除后乘。",
        "若 `a, b, c` 达 `10^{9}` 以上，",
        "`x * (c / d)` 可能爆 `ll` → `__int128`！",
    ], size=18.5, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(s, 64, 592, 1152, 58, "验算：`15 × 1 + 6 × (-1) = 9`，且 `x0 = 1` 是所有整数解里最小的正整数！", tone="mint", size=20)
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_exgcd_general_numline(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "通解公式与数轴周期平移：怎么找最小非负 `x`？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 134, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 170, 1088, 32, "为什么加减 `step = b / d` 后方程依然成立？", size=21.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(
        s, 96, 212, 1088, 56,
        "`x` 每增加 `b / d`，左边多出 `a · (b / d) = lcm(a, b)`；同时 `y` 减少 `a / d`，刚好抵消 `b · (a / d)`！\n"
        "通解族（`k` 为任意整数）：**`x = x0 + k · (b / d)`，`y = y0 - k · (a / d)`**。",
        size=19, color=T.TEXT, line_spacing=1.34,
    )

    # 数轴跳跃可视化：以 3x ≡ 1 (mod 10) 为例（exgcd 得 x = -3, step = 10）
    add_card(s, 64, 308, 1152, 260, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 326, 1088, 32, "数轴示例：`3x + 10y = 1`（`exgcd` 初始解 `x = -3`，步长 `step = 10 / 1 = 10`）", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 数轴主线
    axis_y = 456
    add_arrow(s, 112, axis_y, 1168, axis_y, color=T.TEXT_MUTED, width_px=2.4)
    # 0 刻度竖线
    zero_x = 532
    add_line(s, zero_x, axis_y - 26, zero_x, axis_y + 26, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_text(s, zero_x - 30, axis_y + 30, 60, 26, "0 界线", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    pts = [
        (212, "-13", "slate", "k = -1"),
        (452, "-3", "pink", "初始解 (k=0)"),
        (692, "7", "mint", "最小正整数解 √"),
        (932, "17", "sky", "k = +2"),
        (1088, "27", "slate", "k = +3"),
    ]
    for px, val, tone, sub in pts:
        tn = T.TONES[tone]
        add_circle(s, px, axis_y, 24, fill=tn["fill"], border=tn["strong"], border_w=2.4)
        add_text(s, px - 24, axis_y - 24, 48, 48, val, size=18, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, px - 74, axis_y + 52 if val != "0" else axis_y + 36, 148, 28, sub, size=16, color=tn["text"], bold=(tone in ("pink", "mint")), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 步长 +10 跳跃箭头（置于圆上方，不压圆）
    for x1, x2, lbl, clr in [
        (238, 426, "+10", T.TEXT_MUTED),
        (478, 666, "+10 (拉回!)", T.TONES["mint"]["strong"]),
        (718, 906, "+10", T.PRIMARY),
    ]:
        add_arrow(s, x1, axis_y - 44, x2, axis_y - 44, color=clr, width_px=2.3)
        add_rect(s, (x1 + x2) / 2 - 58, axis_y - 78, 116, 26, fill=T.WHITE, border=clr, border_w=1.2, radius=13)
        add_text(s, (x1 + x2) / 2 - 58, axis_y - 78, 116, 26, lbl, size=16, color=clr, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 588, 1152, 62, "万能取正公式：**`x0 = (x % step + step) % step`**（要求 `step = abs(b / d) > 0`，最小正整数解把 `0` 映射为 `step`）", tone="mint", size=19.0)
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_exgcd_solve_code_1(prs):
    _code_slide_split(
        prs, 11,
        "02 · 完整代码 · exgcd_solve.cpp (1/2)",
        "核心函数 `exgcd` 与 `main` 判无解（行 1–16）",
        EXGCD_SOLVE_CODE[:16], "exgcd_solve.cpp (1/2)", 1, [6, 12, 13],
        ("1", "为什么参数用引用 `ll &x, ll &y`？", [
            "一次递归需同时返回 **`d, x, y`** 三个值。",
            "引用直接修改调用者的变量，简洁直观。",
            "全程 `ll` 防止乘法溢出 `int`。",
        ], "sky"),
        ("2", "默写必查的两行铁律", [
            "第 12 行：形参位置 **`(y, x)`** 必须对调！",
            "第 13 行：`y -= a / b * x;` 不可写成 `+=`。",
            "第 6 行：终点 `b == 0` 设 `x = 1, y = 0`。",
        ], "mint"),
        code_w=716, size_px=18.0, line_h_px=27.5,
        callout_spec=("注意 `a, b` 需为非负整数；若输入含负号，先取绝对值求解再把符号还给 `x, y`！", "amber"),
    )


def slide_12_exgcd_solve_code_2(prs):
    _code_slide_split(
        prs, 12,
        "02 · 完整代码 · exgcd_solve.cpp (2/2)",
        "判定整除、放大倍率与最小非负解（行 17–31）",
        EXGCD_SOLVE_CODE[16:], "exgcd_solve.cpp (2/2)", 17, [4, 5, 10, 11, 12],
        ("1", "逐行核对 3 个关键计算", [
            "第 21 行：`c % d != 0` 直接无解。",
            "第 26 行：`step = b / d`（最小周期）。",
            "第 27 行：放大再模 `step` 取非负。",
        ], "violet"),
        ("2", "反求 `y0` & 自测样例", [
            "输入 `15 6 9` → `d = 3, step = 2`。",
            "输出 **`1 -1`**，验证 `15×1 + 6×(-1) = 9` √。",
            "输入 `6 9 4` → 输出 **`No solution`** √。",
        ], "mint"),
        code_w=716, size_px=17.6, line_h_px=27.5,
        callout_spec=("若题目要求「最小正整数解」且算出 `x0 == 0`，只需再补一句 `x0 += step;`！", "sky"),
    )


def slide_13_p1082_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 实战例题 · 洛谷 P1082", "洛谷 P1082《同余方程》：把同余翻译成二元方程", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 134, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 172, 1080, "题", "题意描述（NOIP 2012 提高组 D2T1）", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_text(
        s, 90, 218, 1080, 52,
        "求关于 `x` 的同余方程 **`a · x mod b = 1`** 的**最小正整数解**（保证 `2 ≤ a, b ≤ 2 × 10^{9}` 且一定有解）。",
        size=20, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.2,
    )

    # 翻译流程图
    add_card(s, 64, 308, 1152, 166, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 326, 1096, 30, "一步翻译等价转化（同余的本质就是“差一个整数倍 `b`”）", size=21, color=T.TONES["violet"]["text"], bold=True, line_spacing=1.0)
    add_flow_node(s, 96, 372, 300, 82, "a · x mod b = 1", "a·x 与 1 同余", tone="sky", title_size=20, sub_size=16)
    add_arrow(s, 404, 413, 456, 413, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 462, 372, 340, 82, "a · x - 1 = k · b", "存在整数 k 整除差值", tone="violet", title_size=20, sub_size=16)
    add_arrow(s, 808, 413, 860, 413, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 866, 372, 318, 82, "a · x + b · y = 1", "令 y = -k，直接 exgcd!", tone="mint", title_size=20, sub_size=16)

    add_card(s, 64, 496, 564, 150, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 514, 508, 30, "样例验算：`a = 3, b = 10`", size=20.5, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_text(s, 92, 554, 508, 72, "`exgcd(3, 10)` 得 `x = -3`，\n`(x % 10 + 10) % 10 =` **`7`**（`3 × 7 = 21 mod 10 = 1` √）", size=18.5, color=T.TEXT, line_spacing=1.35)

    add_card(s, 652, 496, 564, 150, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 680, 514, 508, 30, "为什么最小非负解一定是正整数？", size=20.5, color=T.TONES["amber"]["text"], bold=True, line_spacing=1.0)
    add_text(s, 680, 554, 508, 72, "因为 `b ≥ 2`，若 `x = 0` 则 `a · 0 = 0`，余数 `0 ≠ 1`，\n所以 `0` 绝不是解，`[0, b-1]` 内的解必在 `[1, b-1]`！", size=18.5, color=T.TEXT, line_spacing=1.35)
    add_footer(s, 13, TOTAL, LABEL, size=15)


def slide_14_p1082_code(prs):
    _code_slide_split(
        prs, 14,
        "02 · 实战例题 · 洛谷 P1082",
        "洛谷 P1082 完整 AC 代码（仅 24 行！）",
        P1082_CODE[:16], "p1082_part1.cpp", 1, [4, 12, 13],
        ("1", "为什么不直接用费马小定理？", [
            "题目**没有保证 `b` 是质数**！",
            "例如 `b = 10` 是合数，费马小定理直接 WA。",
            "`exgcd` 对任意互质 `(a, b)` 全部通杀！",
        ], "pink"),
        ("2", "主函数只需 6 行（见右侧下页）", [
            "调用 `exgcd(a, b, x, y);` 拿到任意特解。",
            "输出 `(x % b + b) % b` 即可 AC！",
            "时间复杂度：**`O(log b)`**，瞬间跑完。",
        ], "mint"),
        code_w=700, size_px=18.0, line_h_px=27.5,
        callout_spec=("第 16 行之后的完整 `main()` 见下一页（完整程序已通过 `g++-15 -Werror` 测试）。", "sky"),
    )


def slide_15_p1082_main(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 实战例题 · 洛谷 P1082", "P1082 主函数与 `a · x mod b = 1` 的深层意义", kicker_size=18, title_size=38)

    box_h = add_code_box(
        s, 64, 152, 650, P1082_CODE[15:],
        title="p1082_main.cpp (行 16–24)", hl_lines=[5, 6],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=16, title_size=15.5,
    )
    add_callout(
        s, 64, 152 + box_h + 24, 650, 148,
        "其实你在不知不觉中，已经解出了 **「`a` 在模 `b` 意义下的乘法逆元」**！\n"
        "把方程 `a · x mod b = 1` 中的 `x` 记作 **`a^{-1}`**，\n"
        "下一个模块我们就全面攻克「模意义下的除法」！",
        tone="violet", size=19.5, align=PP_ALIGN.LEFT,
    )

    add_card(s, 740, 152, 476, 468, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 766, 178, 424, "√", "多组边界自检表", tone="mint", r=18, num_size=16.5, title_size=22.5)
    add_table(
        s, 764, 238, 428, 224,
        headers=["输入 (a, b)", "输出 x", "验算 a·x % b"],
        rows=[
            ["`(3, 10)`", "`7`", "`21 % 10 = 1` √"],
            ["`(5, 12)`", "`5`", "`25 % 12 = 1` √"],
            ["`(1, 100)`", "`1`", "`1 % 100 = 1` √"],
            ["`(99, 100)`", "`99`", "`9801 % 100 = 1` √"],
        ],
        col_widths=[132, 92, 204], header_size=17.5, cell_size=17.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "slate", "amber"],
    )
    add_bullets(s, 766, 488, 424, 114, [
        "本题 `a, b ≤ 2 × 10^{9}`，全程 `ll` 无溢出。",
        "`x` 可能为负数，务必双取模 `(x % b + b) % b`！",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 15, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 16–28: 模块二 · 乘法逆元全家桶（含洛谷 P3811）
# =====================================================================
def slide_16_inv_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 乘法逆元全家桶", "为什么模运算里不能先取模再做除法？", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 564, 250, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 178, 510, "×", "直接相除：惨烈翻车（以 mod 7 为例）", tone="pink", r=18, num_size=17, title_size=22)
    add_bullets(s, 90, 236, 510, 150, [
        "真实答案：`(10 / 2) % 7 = 5 % 7 =` **`5`**。",
        "先模再除：`(10 % 7) / (2 % 7) = 3 / 2 =` **`1`**。",
        "更糟：若 `b % 7 == 0`，还会直接除以 `0` **RE**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 652, 154, 564, 250, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 178, 510, "√", "乘法逆元：把除法变回合法乘法！", tone="mint", r=18, num_size=17, title_size=22)
    add_bullets(s, 678, 236, 510, 150, [
        "模 `7` 下 `2 × 4 = 8 mod 7 = 1`，所以 `4` 就是 `2` 的倒数。",
        "改写除法：`10 / 2` 同余 `10 × 4 (mod 7)`。",
        "先模再乘：`(3 × 4) % 7 = 12 % 7 =` **`5`**！√",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    add_card(s, 64, 430, 1152, 134, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 452, 1088, 34, "一句话把概念打透：逆元就是模意义下的「倒数」", size=22.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(
        s, 96, 496, 1088, 52,
        "实数里 `10 ÷ 2 = 10 × 0.5`；模 `m` 的整数世界里没有小数 `0.5`，但可以用满足 **`2 × x mod m = 1`** 的整数 **`x`** 完美替代！",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25,
    )

    add_callout(s, 64, 588, 1152, 62, "核心转换公式：**`(a / b) mod m  =  (a mod m) × inv(b) mod m`**（前提：`b` 存在逆元！）", tone="mint", size=20.0)
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_inv_def(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 乘法逆元全家桶", "逆元的严格定义、存在充要条件与模 7 速查表", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 152, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 1080, "1", "严格定义与存在定理", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_bullets(s, 90, 224, 1080, 72, [
        "若整数 `x` 满足 **`a · x mod m = 1`**，则称 `x` 为 `a` 在模 `m` 意义下的乘法逆元，记作 `a^{-1}`。",
        "由裴蜀定理，`a · x + m · y = 1` 有解 **当且仅当 `gcd(a, m) == 1`**（`a` 与 `m` 互质）！",
    ], size=19.5, space_after=8)

    add_card(s, 64, 328, 1152, 236, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 348, 1088, 32, "手算验证表：质数模 `m = 7` 时，`1 ~ 6` 每个数的唯一逆元（`[1, 6]` 内）", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_table(
        s, 96, 394, 1088, 148,
        headers=["数值 a", "1", "2", "3", "4", "5", "6"],
        rows=[
            ["逆元 inv(a)", "1", "4", "5", "2", "3", "6"],
            ["乘积 a · inv(a)", "1", "8", "15", "8", "15", "36"],
            ["对 7 取模验证", "1 √", "1 √", "1 √", "1 √", "1 √", "1 √"],
        ],
        col_widths=[216, 145, 145, 145, 145, 145, 147],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 7,
        row_tones=["sky", "slate", "mint"],
    )

    add_callout(s, 64, 588, 1152, 62, "思考：模 `m = 6` 时 `2` 有逆元吗？**没有！** 因为 `gcd(2, 6) = 2 ≠ 1`，所有 `2x` 都是偶数，模 6 永不为 1！", tone="pink", size=19.5)
    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_inv_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 乘法逆元全家桶", "三种求逆元方法全景对比与考场选型指南", kicker_size=18, title_size=38)

    add_table(
        s, 64, 160, 1152, 316,
        headers=["方法", "核心公式 / 工具", "单次 / 总复杂度", "模数限制", "最适合场景"],
        rows=[
            ["费马小定理", "`qpow(a, p - 2, p)`", "单次 `O(log p)`", "仅限**质数 `p`**", "代码最短！P = 10^{9}+7 / 998244353"],
            ["扩展欧几里得", "`exgcd(a, m, x, y)`", "单次 `O(log m)`", "任意互质 `m`", "合数模数、P1082 同余方程"],
            ["线性递推", "`(p - p/i) · inv[p%i]`", "`1..n` 总共 **`O(n)`**", "质数 `p`（`p > n`）", "批量百万级逆元（洛谷 P3811）"],
        ],
        col_widths=[190, 270, 210, 200, 282],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint"],
    )

    add_card(s, 64, 502, 1152, 144, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 520, 1088, 32, "三秒决策口诀", size=22, color=T.TONES["amber"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 96, 560, 1088, 72, [
        "**求单个** + 模数是质数 → 费马快速幂；**模数非质数** → `exgcd`；**求 `1..n` 全部逆元** → 线性递推！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=6)
    add_footer(s, 18, TOTAL, LABEL, size=15)


def slide_19_fermat_theory(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 方法 1 · 费马小定理", "质数模数下，一句 `qpow(a, p - 2, p)` 拿下逆元！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 168, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 1080, "1", "费马小定理两步变身逆元公式", tone="sky", r=18, num_size=16.5, title_size=22.5)
    add_rect(s, 96, 228, 320, 72, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=12)
    add_formula(s, 102, 232, 308, 64, r"a^{p-1} \equiv 1 \pmod p", size=20.0, color=T.TONES["sky"]["text"], preview_text="a^(p-1) = 1 (mod p)")
    add_arrow(s, 424, 264, 476, 264, color=T.PRIMARY, width_px=2.6)
    add_rect(s, 482, 228, 340, 72, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=1.8, radius=12)
    add_formula(s, 488, 232, 328, 64, r"a \cdot a^{p-2} \equiv 1 \pmod p", size=20.0, color=T.TONES["violet"]["text"], preview_text="a * a^(p-2) = 1 (mod p)")
    add_arrow(s, 830, 264, 882, 264, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 888, 228, 296, 72, "inv(a) = a^{p - 2} % p", "直接套快速幂 qpow!", tone="mint", title_size=20.5, sub_size=16)

    add_card(s, 64, 344, 564, 220, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 368, 510, "√", "数值验证：`p = 7, a = 3`", tone="mint", r=18, num_size=17, title_size=22)
    add_bullets(s, 90, 422, 510, 126, [
        "`a^{p - 2} = 3^{5} = 243`。",
        "`243 % 7 = 5`（因为 `7 × 34 = 238`）。",
        "回验：`3 × 5 = 15 mod 7 = 1`！√",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 652, 344, 564, 220, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 678, 368, 510, "!", "两大适用红线（踩一个必 WA）", tone="pink", r=18, num_size=17, title_size=22)
    add_bullets(s, 678, 422, 510, 126, [
        "`p` **必须是质数**！合数如 `p = 10` 直接错。",
        "`a % p == 0` 时不存在逆元（`0` 无倒数）。",
        "常见安全质数：`10^{9} + 7`、`998244353`。",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_callout(s, 64, 588, 1152, 62, "常用竞赛模数记忆：`MOD = 1000000007`（10^{9}+7）和 `998244353` 都是质数，放心用费马小定理！", tone="sky", size=19.5)
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_fermat_code_1(prs):
    _code_slide_split(
        prs, 20,
        "03 · 方法 1 · fermat_inv.cpp (1/2)",
        "费马小定理核心：`qpow` 快速幂函数（行 1–16）",
        FERMAT_INV_CODE[:16], "fermat_inv.cpp (1/2)", 1, [7, 10, 11, 12],
        ("1", "复习 `qpow` 三大防坑细节", [
            "第 7 行：进循环前先 `a %= p;` 防首次爆 `ll`。",
            "第 11/12 行：每次乘完立刻 `% p`。",
            "第 10 行：`b & 1` 判断当前二进制位。",
        ], "sky"),
        ("2", "复杂度分析", [
            "对于 `p = 10^{9} + 7`，`p - 2` 约 `10^{9}`。",
            "循环最多执行 **30 次**。",
            "千万级查询下可用第 25 页线性递推优化。",
        ], "mint"),
        code_w=716, size_px=18.0, line_h_px=27.5,
    )


def slide_21_fermat_code_2(prs):
    _code_slide_split(
        prs, 21,
        "03 · 方法 1 · fermat_inv.cpp (2/2)",
        "主函数调用与 `a % p == 0` 特判（行 17–26）",
        FERMAT_INV_CODE[16:], "fermat_inv.cpp (2/2)", 17, [5, 6, 8],
        ("1", "特判 `a % p == 0`", [
            "`0` 和 `p` 的倍数**没有逆元**。",
            "直接输出 `-1`，防止误把 `0^{p-2}` 当答案。",
            "若 `a` 可能为负，先修正 `(a % p + p) % p`。",
        ], "pink"),
        ("2", "自测验证", [
            "`a = 3, p = 7` → 输出 **`5`** √。",
            "`a = 2, p = 1000000007` → **`500000004`** √。",
            "`a = 14, p = 7` → 输出 **`-1`** √。",
        ], "mint"),
        code_w=716, size_px=18.2, line_h_px=29.0,
        callout_spec=("第 24 行 `qpow(a, p - 2, p)` 要求 `p ≥ 2` 且为质数（注意 `p = 2` 时 `2^{0}` 另看）。", "amber"),
    )


def slide_22_exgcd_inv_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 方法 2 · exgcd 求逆元", "合数模数救星：`m` 不是质数也能求逆元！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 166, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 90, 176, 1080, "1", "为什么 `exgcd` 不挑模数？", tone="violet", r=18, num_size=16.5, title_size=22.5)
    add_bullets(s, 90, 228, 1080, 74, [
        "费马小定理依赖 `p` 为质数；而 `exgcd` 直接解方程 **`a · x + m · y = gcd(a, m)`**。",
        "只要返回的最大公约数 **`d == 1`**（即互质），`x` 天然就是逆元，哪怕 `m = 10, 12, 10^{9}` 这种合数也没问题！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 64, 344, 564, 220, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 368, 510, "√", "示例：`m = 10`（合数），求 `inv(3)`", tone="mint", r=18, num_size=17, title_size=21.5)
    add_bullets(s, 90, 422, 510, 126, [
        "`exgcd(3, 10)` 得 `d = 1, x = -3, y = 1`。",
        "`d == 1` → 逆元存在！",
        "`(-3 % 10 + 10) % 10 =` **`7`**（`3×7%10=1` √）。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 652, 344, 564, 220, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 678, 368, 510, "×", "无解：`m = 10`，求 `inv(4)`", tone="pink", r=18, num_size=17, title_size=21.5)
    add_bullets(s, 678, 422, 510, 126, [
        "`exgcd(4, 10)` 得 `d = 2 ≠ 1`。",
        "`4` 与 `10` 不互质，任何 `4x % 10` 都是偶数。",
        "程序安全返回 **`-1`**，绝不给出假答案！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_callout(s, 64, 588, 1152, 62, "对照记忆：碰到合数模数求逆元，脑中立刻弹出 **`exgcd(a, m, x, y)` + 判 `d == 1`**！", tone="violet", size=20)
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_exgcd_inv_code_1(prs):
    _code_slide_split(
        prs, 23,
        "03 · 方法 2 · exgcd_inv.cpp (1/2)",
        "合数模数求逆元：`exgcd` 核心复用（行 1–15）",
        EXGCD_INV_CODE[:15], "exgcd_inv.cpp (1/2)", 1, [4, 12, 13],
        ("1", "同一套 `exgcd` 吃遍两类题", [
            "解 `ax + by = c`：直接复用这 12 行。",
            "求模 `m` 逆元：还是原封不动这 12 行！",
            "务必背熟到 20 秒零错误默写。",
        ], "violet"),
        ("2", "返回前 `a, m` 是否需预处理？", [
            "保证 `a >= 0, m >= 2`。",
            "若 `a` 可能超过 `m`，可先 `a %= m;`。",
            "若 `a == 0`，函数返回 `m != 1` 自动判无解。",
        ], "sky"),
        code_w=716, size_px=18.0, line_h_px=27.5,
    )


def slide_24_exgcd_inv_code_2(prs):
    _code_slide_split(
        prs, 24,
        "03 · 方法 2 · exgcd_inv.cpp (2/2)",
        "判 `d != 1` 无解与双取模拉回正区间（行 16–26）",
        EXGCD_INV_CODE[15:], "exgcd_inv.cpp (2/2)", 16, [5, 6, 9],
        ("1", "为什么 `(x % m + m) % m` 不能简写？", [
            "`exgcd` 返回的 `x` 经常是**负数**（如 `-3`）。",
            "C++ 里 `-3 % 10 == -3` 而非 `7`！",
            "加上 `m` 再模 `m` 稳稳落进 `[0, m - 1]`。",
        ], "amber"),
        ("2", "自测样例核对", [
            "`(3, 10)` → `7` √；`(4, 10)` → `-1` √。",
            "`(7, 26)` → `15`（`7 × 15 = 105 mod 26 = 1` √）。",
            "复杂度同样为 **`O(log m)`**。",
        ], "mint"),
        code_w=716, size_px=18.2, line_h_px=29.0,
    )


def slide_25_p3811_derive(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 方法 3 · 线性递推（P3811）", "怎么在 `O(n)` 时间内一次性算出 `1..n` 全部逆元？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 110, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 170, 1088, 30, "题目压力：洛谷 P3811《【模板】模意义下的乘法逆元》", size=21, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.0)
    add_text(s, 96, 208, 1088, 38, "`n ≤ 3 × 10^{6}`，质数 `p`；若逐个跑费马快速幂需 `n log p` 约 `9 × 10^{7}`，极易 **TLE**！", size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    steps = [
        ("1", "带余除法", r"p = k \cdot i + r \quad (k = \lfloor p/i \rfloor,\ r = p \bmod i,\ 1 \le r < i)", "p = k*i + r  (1 <= r < i)", "slate"),
        ("2", "两边模 p", r"k \cdot i + r \equiv 0 \pmod p \implies k \cdot i \equiv -r \pmod p", "k*i + r = 0  =>  k*i = -r (mod p)", "sky"),
        ("3", "同乘两逆元", r"k \cdot \mathrm{inv}[r] \equiv -\mathrm{inv}[i] \pmod p", "k * inv[r] = -inv[i] (mod p)", "violet"),
        ("4", "加 p 转正", r"\mathrm{inv}[i] = (p - \lfloor p/i \rfloor) \cdot \mathrm{inv}[p \bmod i] \bmod p \quad (\mathrm{inv}[1] = 1)", "inv[i] = (p - p/i) * inv[p%i] % p", "mint"),
    ]
    y = 282
    for num, lbl, tex, fb, tone in steps:
        tn = T.TONES[tone]
        add_card(s, 64, y, 1152, 66, tone="white", radius=12, accent_left=tn["strong"])
        add_badge_title_row(s, 88, y + 15, 186, num, lbl, tone=tone, r=16, num_size=16, title_size=20)
        add_rect(s, 286, y + 7, 906, 52, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=8)
        add_formula(s, 296, y + 8, 886, 50, tex, size=18.5, color=tn["text"], preview_text=fb)
        y += 74

    add_callout(s, 64, 588, 1152, 62, "核心神奇之处：因为 **`p % i < i`**，算 `inv[i]` 时 **`inv[p % i]` 早就算好了**，直接查表 `O(1)`！", tone="mint", size=19.5)
    add_footer(s, 25, TOTAL, LABEL, size=15)


def slide_26_p3811_trace_diagram(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 方法 3 · 线性递推（P3811）", "手推依赖图：`n = 6, p = 13` 每个 `inv[i]` 跳回谁？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 238, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 170, 1088, 30, "弧线箭头 = 算 `inv[i]` 时查表的 **`inv[p % i]`**（全部严格向左回指 `p % i < i`）", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 数组条 inv[1..6]：居中排布
    vals = [1, 7, 9, 10, 8, 11]
    cw, cg = 128, 36
    start_x = 132
    box_y = 294
    bh = 62
    centers = []
    for i, v in enumerate(vals, start=1):
        cx = start_x + (i - 1) * (cw + cg)
        centers.append(cx + cw / 2.0)
        tone = "mint" if i == 1 else ("violet" if i == 5 else "sky")
        tn = T.TONES[tone]
        add_rect(s, cx, box_y, cw, bh, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=10)
        add_text(s, cx, box_y, cw, bh, f"inv[{i}]={v}", size=19, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx, box_y + bh + 6, cw, 24, f"{i}×{v}={i*v}%7=1" if i > 1 else "初始边界", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 清晰分层正交折线/箭头：先画全部连线，再画白底胶囊（严格 Z 序，绝不压字！）
    y_l1 = 266
    add_line(s, centers[4], box_y, centers[4], y_l1, color=T.TONES["violet"]["strong"], width_px=2.3)
    add_line(s, centers[4], y_l1, centers[2], y_l1, color=T.TONES["violet"]["strong"], width_px=2.3)
    add_arrow(s, centers[2], y_l1, centers[2], box_y - 2, color=T.TONES["violet"]["strong"], width_px=2.3)

    # i=2, 3, 4, 6 -> i=1 (天蓝汇流总线上层)
    y_l2 = 224
    for idx in [1, 2, 3, 5]:
        add_line(s, centers[idx], box_y, centers[idx], y_l2, color=T.PRIMARY, width_px=1.9, dash=(idx == 2))
    add_line(s, centers[5], y_l2, centers[0], y_l2, color=T.PRIMARY, width_px=2.1)
    add_arrow(s, centers[0], y_l2, centers[0], box_y - 2, color=T.PRIMARY, width_px=2.4)

    # 最后叠放白底胶囊标签（置于连线上层）
    add_rect(s, centers[3] + 34, y_l1 - 14, 96, 26, fill=T.WHITE, border=T.TONES["violet"]["border"], border_w=1.2, radius=13)
    add_text(s, centers[3] + 34, y_l1 - 14, 96, 26, "13%5=3", size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_rect(s, centers[1] - 6, y_l2 - 14, 240, 26, fill=T.WHITE, border=T.TONES["sky"]["border"], border_w=1.2, radius=13)
    add_text(s, centers[1] - 6, y_l2 - 14, 240, 26, "13 % {2,3,4,6} = 1", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 下方逐行验算表
    add_table(
        s, 64, 412, 1152, 224,
        headers=["i", "p / i", "p % i", "公式代入 (p - p/i) × inv[p%i] % 13", "结果 inv[i]", "回验 i·inv[i] % 13"],
        rows=[
            ["2", "6", "1", "(13 - 6) × inv[1] % 13 = 7 × 1 % 13", "7", "14 % 13 = 1 √"],
            ["3", "4", "1", "(13 - 4) × inv[1] % 13 = 9 × 1 % 13", "9", "27 % 13 = 1 √"],
            ["4", "3", "1", "(13 - 3) × inv[1] % 13 = 10 × 1 % 13", "10", "40 % 13 = 1 √"],
            ["5", "2", "3", "(13 - 2) × inv[3] % 13 = 11 × 9 % 13", "8", "40 % 13 = 1 √"],
            ["6", "2", "1", "(13 - 2) × inv[1] % 13 = 11 × 1 % 13", "11", "66 % 13 = 1 √"],
        ],
        col_widths=[64, 86, 86, 488, 148, 280],
        header_size=17.5, cell_size=17.0,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=["sky", "sky", "sky", "violet", "sky"],
    )
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_p3811_code_1(prs):
    _code_slide_split(
        prs, 27,
        "04 · 洛谷 P3811 代码 (1/2)",
        "核心数组与 3 行线性递推（行 1–13）",
        P3811_CODE[:13], "p3811_inv.cpp (1/2)", 1, [5, 11, 12, 13],
        ("1", "为什么要开全局 `ll` 数组？", [
            "`n` 高达 **`3 × 10^{6}`**，放 `main` 栈内会爆栈 RE！",
            "`(p - p / i) * inv[p % i]` 乘积达 `p^{2}`。",
            "若 `p` 约 `10^{9}`，必须用 `ll` 防溢出！",
        ], "pink"),
        ("2", "为什么 `p - p / i` 不用担心负数？", [
            "因为 `i ≥ 2`，所以 `p / i < p` 恒成立。",
            "`p - p / i` 一定为正整数。",
            "仍要求 **`p` 是质数且 `p > n`**（防 `p % i == 0`）。",
        ], "mint"),
        code_w=732, size_px=18.0, line_h_px=28.0,
    )


def slide_28_p3811_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 洛谷 P3811 代码 (2/2)", "高速输出防 TLE & 完整程序自检", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 668, P3811_CODE[10:],
        title="p3811_inv.cpp (行 11–17)", hl_lines=[3, 5],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=11, title_size=15.5,
    )
    add_card(s, 756, 152, 460, 260, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 782, 174, 408, "!", "300 万行输出卡常秘诀", tone="amber", r=18, num_size=16.5, title_size=22)
    add_bullets(s, 782, 224, 408, 174, [
        "`n = 3 × 10^{6}`，严禁写 **`endl`**！",
        "使用 `printf(\"%lld\\n\", inv[i]);`。",
        "或解绑同步后用 `'\\n'` 换行。",
    ], size=18.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 64, 434, 1152, 134, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 452, 1088, 32, "思考延伸：如果模数是合数、但仍要 `1..n` 全部逆元怎么办？", size=21.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(
        s, 96, 492, 1088, 56,
        "改用「**前缀积 + 单次 `exgcd` + 倒推**」技巧：只对总乘积 `prod[n]` 做 1 次 `exgcd` 求逆元，\n"
        "再从后往前 `O(n)` 反推出每个数的逆元——同样的思想马上就要用在**百万级阶乘组合数**里！",
        size=19, color=T.TEXT, line_spacing=1.34,
    )

    add_callout(s, 64, 588, 1152, 62, "时间复杂度 **`O(n)`**，空间 `24 MB`（`3e6 × 8B`），稳过洛谷 P3811！", tone="mint", size=20)
    add_footer(s, 28, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 29–39: 模块三 · 组合数 C(n, m) 两种求法
# =====================================================================
def slide_29_comb_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数 C(n, m)", "组合数定义、三大常用性质与边界约定", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 136, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 174, 1088, 32, "组合数 `C(n, m)`：从 `n` 个不同物品里**无序选出 `m` 个**的方案数", size=22, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_rect(s, 260, 218, 760, 52, fill=T.WHITE, border=T.TONES["sky"]["border"], border_w=1.4, radius=10)
    add_text(s, 276, 218, 728, 52, "C(n, m)  =  n!  /  (m! · (n - m)!)", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    props = [
        ("1", "对称性质", "C(n, m) = C(n, n - m)", "选 m 个参加，等价留 n-m 个。", "sky"),
        ("2", "杨辉递推", "C(n-1, m-1) + C(n-1, m)", "按第 n 个“选或不选”分类。", "violet"),
        ("3", "边界约定", "m < 0 或 m > n → 返回 0", "另记 C(n, 0) = C(n, n) = 1。", "amber"),
    ]
    cw, gap = 368, 24
    for i, (num, title, eq, desc, tone) in enumerate(props):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        add_card(s, cx, 314, cw, 248, tone="white", radius=16, accent_top=tn["strong"])
        add_badge_title_row(s, cx + 22, 338, cw - 44, num, title, tone=tone, r=18, num_size=16.5, title_size=22)
        add_rect(s, cx + 20, 398, cw - 40, 58, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=10)
        add_text(s, cx + 26, 398, cw - 52, 58, eq, size=16.2 if i == 1 else 18.0, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx + 24, 474, cw - 48, 70, desc, size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(s, 64, 586, 1152, 64, "为什么不能直接套阶乘公式？**`21!` 就爆 `long long` 了！** 下面学习两种取模求法。", tone="mint", size=20)
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_pascal_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 求法 1 · 杨辉三角", "纯加法金字塔（`n = 0..5`）：模数不是质数也能用！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 734, 488, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 168, 678, 30, "每个格子 = 正上方左侧 + 正上方右侧（高亮：`4 + 6 = 10`）", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    tri = [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
        [1, 5, 10, 10, 5, 1],
    ]
    cw, ch, gx, gy = 68, 48, 16, 22
    center_x = 456
    start_y = 222
    pos = {}
    for r, row in enumerate(tri):
        row_w = len(row) * cw + (len(row) - 1) * gx
        rx0 = center_x - row_w / 2.0
        ry = start_y + r * (ch + gy)
        # 行标 n = r
        add_text(s, 86, ry, 72, ch, f"n = {r}", size=17, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        for c, val in enumerate(row):
            cx = rx0 + c * (cw + gx)
            pos[(r, c)] = (cx, ry)
            if (r, c) in ((4, 1), (4, 2)):
                tn = T.TONES["amber"]
                bw = 2.2
            elif (r, c) == (5, 2):
                tn = T.TONES["mint"]
                bw = 2.4
            else:
                tn = T.TONES["sky"]
                bw = 1.4
            add_rect(s, cx, ry, cw, ch, fill=tn["fill"], border=tn["strong"] if bw > 2 else tn["border"], border_w=bw, radius=10)
            add_text(s, cx, ry, cw, ch, str(val), size=20, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 先画转移箭头（精确从两父格底边连至子格顶边）
    x41, y41 = pos[(4, 1)]
    x42, y42 = pos[(4, 2)]
    x52, y52 = pos[(5, 2)]
    add_arrow(s, x41 + cw / 2, y41 + ch + 1, x52 + cw / 2 - 12, y52 - 1, color=T.TONES["amber"]["strong"], width_px=2.5)
    add_arrow(s, x42 + cw / 2, y42 + ch + 1, x52 + cw / 2 + 12, y52 - 1, color=T.TONES["amber"]["strong"], width_px=2.5)

    add_card(s, 822, 152, 394, 232, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 846, 174, 346, "√", "最大优势：零除法！", tone="mint", r=18, num_size=17, title_size=22)
    add_bullets(s, 846, 230, 346, 140, [
        "全程只用到 **加法与取模**。",
        "不求逆元，**合数模数也能算**！",
        "适合 **`n ≤ 2000`**（约 `4 × 10^{6}` 格）。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 822, 408, 394, 232, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 846, 430, 346, "!", "核对高亮例子", tone="amber", r=18, num_size=17, title_size=22)
    add_bullets(s, 846, 482, 346, 146, [
        "`C(4,1) = 4`、`C(4,2) = 6`。",
        "相加得 **`C(5,2) = 10`** √。",
        "`n = 10^{5}` 时二维数组 MLE！",
    ], size=18.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, 30, TOTAL, LABEL, size=15)


def slide_31_pascal_code_1(prs):
    _code_slide_split(
        prs, 31,
        "05 · 求法 1 · pascal_comb.cpp (1/2)",
        "杨辉三角预处理函数（行 1–14）",
        PASCAL_CODE[:14], "pascal_comb.cpp (1/2)", 1, [5, 10, 12],
        ("1", "为什么写 `C[i][0] = 1 % mod`？", [
            "万一题目毒瘤给出 **`mod = 1`**。",
            "直接写 `1` 会漏模导致输出 `1`（应为 `0`）！",
            "`1 % mod` 完美防住所有极端边界。",
        ], "amber"),
        ("2", "数组空间估算", [
            "`2005^{2} × 8B` 约 `32 MB`（全局安全）。",
            "若到 `n = 5000`，改 `int` 省一半内存。",
            "每次加法 `< 2 * mod`，绝不爆 `ll`。",
        ], "sky"),
        code_w=732, size_px=17.6, line_h_px=27.5,
    )


def slide_32_pascal_code_2(prs):
    _code_slide_split(
        prs, 32,
        "05 · 求法 1 · pascal_comb.cpp (2/2)",
        "查询主函数与越界守卫（行 15–31）",
        PASCAL_CODE[14:], "pascal_comb.cpp (2/2)", 15, [11, 12, 14],
        ("1", "查询前务必先判越界！", [
            "`b < 0` 或 `b > a` 直接输出 `0`。",
            "不判负下标 `C[a][-1]` 会越界读脏内存。",
            "预处理 **`O(n^{2})`**，单次查询 **`O(1)`**！",
        ], "pink"),
        ("2", "经典对应题", [
            "洛谷 **P2822**（NOIP 2016 组合数）。",
            "模数可能是合数，杨辉三角秒杀！",
            "`C(5,2)%10=0`, `C(5,2)%100=10` √。",
        ], "mint"),
        code_w=732, size_px=17.8, line_h_px=27.0,
    )


def slide_33_fac_inv_pipeline(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 求法 2 · 阶乘逆元", "百万级 `C(n, m) mod P`：三阶段流水线只跑 **1 次** 快速幂！", kicker_size=18, title_size=38)

    # 三阶段总流程图
    add_flow_node(s, 64, 152, 344, 92, "阶段 1 · 正推阶乘", "fac[i] = fac[i-1] · i % P", tone="sky", title_size=21, sub_size=16)
    add_arrow(s, 414, 198, 462, 198, color=T.PRIMARY, width_px=2.8)
    add_flow_node(s, 468, 152, 344, 92, "阶段 2 · 仅 1 次快速幂", "invFac[n] = qpow(fac[n], P-2)", tone="amber", title_size=20.5, sub_size=16)
    add_arrow(s, 818, 198, 866, 198, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_flow_node(s, 872, 152, 344, 92, "阶段 3 · 倒推阶乘逆元", "invFac[i-1] = invFac[i] · i % P", tone="mint", title_size=20.5, sub_size=16)

    # 具体数组链条示意图（n = 4 为例，清晰呈现方向相反！）
    add_card(s, 64, 272, 1152, 294, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 288, 1088, 30, "以 `n = 4` 为例：先向右乘出 `fac`，末端做 **1 次** 逆元，再向左倒推 `invFac`！", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    xs = [118, 326, 534, 742, 950]
    bw, bh = 166, 52
    fy, iy = 342, 472
    fac_lbls = ["fac[0]=1", "fac[1]=1", "fac[2]=2", "fac[3]=6", "fac[4]=24"]
    inv_lbls = ["invF[0]", "invF[1]", "invF[2]", "invF[3]", "invF[4]"]

    for i in range(5):
        # 上排 fac
        add_rect(s, xs[i], fy, bw, bh, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.9, radius=10)
        add_text(s, xs[i], fy, bw, bh, fac_lbls[i], size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        # 下排 invFac
        itn = T.TONES["amber"] if i == 4 else T.TONES["mint"]
        add_rect(s, xs[i], iy, bw, bh, fill=itn["fill"], border=itn["strong"], border_w=2.2 if i == 4 else 1.9, radius=10)
        add_text(s, xs[i], iy, bw, bh, inv_lbls[i], size=18, color=itn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        if i < 4:
            # 上排向右箭头 ×(i+1)
            add_arrow(s, xs[i] + bw + 4, fy + bh / 2, xs[i + 1] - 4, fy + bh / 2, color=T.PRIMARY, width_px=2.3)
            add_text(s, xs[i] + bw, fy - 2, xs[i + 1] - (xs[i] + bw), 24, f"×{i+1}", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            # 下排向左倒推箭头 ×(i+1)
            add_arrow(s, xs[i + 1] - 4, iy + bh / 2, xs[i] + bw + 4, iy + bh / 2, color=T.TONES["mint"]["strong"], width_px=2.3)
            add_text(s, xs[i] + bw, iy + bh + 4, xs[i + 1] - (xs[i] + bw), 24, f"×{i+1}", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 末端竖直箭头：唯一 1 次 qpow
    ex = xs[4] + bw / 2
    add_arrow(s, ex, fy + bh + 2, ex, iy - 2, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_rect(s, ex - 94, (fy + bh + iy) / 2 - 16, 188, 32, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.4, radius=16)
    add_text(s, ex - 94, (fy + bh + iy) / 2 - 16, 188, 32, "仅 1 次 qpow", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 588, 1152, 62, "从 `O(n log P)` 直降到 **`O(n + log P)`**！之后每次查 `C(n, m)` 只需 **2 次乘法取模 = `O(1)`**！", tone="mint", size=20)
    add_footer(s, 33, TOTAL, LABEL, size=15)


def slide_34_fac_inv_proof(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 求法 2 · 阶乘逆元", "倒推公式证明与「三连乘爆 `long long`」防坑", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 564, 248, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 176, 510, "1", "为什么倒推乘 `i` 就对？", tone="mint", r=18, num_size=16.5, title_size=22)
    add_rect(s, 92, 228, 508, 66, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=10)
    add_text(s, 108, 228, 476, 66, "(1 / i!) × i  =  1 / (i - 1)!", size=22.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_bullets(s, 92, 306, 508, 86, [
        "模质数 `P`：`invFac[i-1] = invFac[i]·i % P`。",
        "倒推至 `i = 1` 顺手算出 **`invFac[0] = 1`**！",
    ], size=18.0, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.22)

    add_card(s, 652, 154, 564, 248, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 678, 176, 510, "2", "生死细节：三数连乘必先取模！", tone="pink", r=18, num_size=16.5, title_size=22)
    add_rect(s, 680, 228, 508, 66, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.4, radius=10)
    add_text(s, 692, 228, 484, 66, "×  fac[n] * invFac[m] * invFac[n-m] % MOD", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_bullets(s, 680, 306, 508, 86, [
        "三项各 `10^{9}` 连乘达 `10^{27}`，必爆 `ll`！",
        "正解：`fac[n] * invFac[m] % MOD * invFac[n-m] % MOD`。",
    ], size=17.5, bullet_color=T.TONES["pink"]["strong"], space_after=6, line_spacing=1.22)

    add_card(s, 64, 424, 1152, 144, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 442, 1088, 32, "为什么 `MOD = 10^{9} + 7` 下两数相乘安全？", size=21.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(
        s, 96, 482, 1088, 66,
        "`(10^{9} + 6) × (10^{9} + 6)` 约 `10^{18}` < **`LLONG_MAX` 约 `9.22 × 10^{18}`**！\n"
        "因此「**每乘一个数立刻 `% MOD`**」就能让中间结果始终稳稳落在 `long long` 安全区内。",
        size=19.5, color=T.TEXT, line_spacing=1.36,
    )

    add_callout(s, 64, 588, 1152, 62, "前提警报：此方法同样要求 **`MOD` 为质数且 `n < MOD`**（否则 `fac[n] % MOD == 0` 逆元失效）！", tone="amber", size=19.5)
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_35_comb_code_1(prs):
    _code_slide_split(
        prs, 35,
        "05 · 求法 2 · comb_mod.cpp (1/3)",
        "全局数组与快速幂 `qpow`（行 1–19）",
        COMB_CODE[:19], "comb_mod.cpp (1/3)", 1, [3, 6, 13, 14],
        ("1", "全局声明与空间估算", [
            "`Maxn = 10^{6}`：双数组共 `16 MB`。",
            "`MOD = 1000000007`（大质数）。",
            "`ll` 别名对齐本系列 C++ 规范。",
        ], "sky"),
        ("2", "为什么 `qpow` 无需再传 `p`？", [
            "固定单模数场景下直接用宏 `MOD` 更清爽。",
            "若同一题多模数，再改回三参版本。",
            "函数之间**零空行**、Allman 大括号！",
        ], "mint"),
        code_w=732, size_px=17.5, line_h_px=23.2,
    )


def slide_36_comb_code_2(prs):
    _code_slide_split(
        prs, 36,
        "05 · 求法 2 · comb_mod.cpp (2/3)",
        "核心 `init(n)` 倒推与 `O(1)` 查询 `C(n, m)`（行 20–35）",
        COMB_CODE[19:35], "comb_mod.cpp (2/3)", 20, [4, 6, 8, 12, 14],
        ("1", "最易写错的两个边界", [
            "第 22 行：务必写 **`fac[0] = 1;`**。",
            "第 27 行：循环 `i >= 1` 才能算出 **`invFac[0]`**！",
            "第 31 行：`m < 0 || m > n` 直接返回 `0`。",
        ], "pink"),
        ("2", "第 33 行双取模护身符", [
            "中间先 `% MOD`，末尾再 `% MOD`。",
            "防止 `10^{27}` 悄悄溢出变负数！",
            "排列 `A(n, m)` 只需去掉 `invFac[m]`。",
        ], "mint"),
        code_w=742, size_px=17.6, line_h_px=26.2,
    )


def slide_37_comb_code_3(prs):
    _code_slide_split(
        prs, 37,
        "05 · 求法 2 · comb_mod.cpp (3/3)",
        "离线求 `maxN` 按需预处理（行 36–49）",
        COMB_CODE[35:], "comb_mod.cpp (3/3)", 36, [7, 10, 12],
        ("1", "为什么先读完询问求 `maxN`？", [
            "小测试点可省下 `10^{6}` 次初始化！",
            "上限已知时也可直接 `init(Maxn)`。",
            "复杂度：`O(maxN + log MOD + q)`。",
        ], "violet"),
        ("2", "自测样例核对", [
            "`C(5, 2) = 10` √、`C(10, 3) = 120` √。",
            "`C(100, 50) % MOD = 538992043` √。",
            "`C(5, 6) = 0` √、`C(0, 0) = 1` √。",
        ], "mint"),
        code_w=732, size_px=17.6, line_h_px=27.5,
    )


def slide_38_comb_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数全景选型", "考场遇到组合数 `C(n, m) mod M`：一张表直接选型", kicker_size=18, title_size=38)

    add_table(
        s, 64, 160, 1152, 326,
        headers=["数据范围与模数", "首选方案", "预处理 / 查询", "是否兼容合数模", "后续课程衔接"],
        rows=[
            ["`n ≤ 2000`，任意模数", "杨辉三角递推", "`O(n^{2})` / `O(1)`", "**兼容 √**", "本讲直接掌握"],
            ["`n ≤ 10^{6}`，质数 `P > n`", "阶乘 + 逆元倒推", "`O(n + log P)` / `O(1)`", "仅质数", "本讲直接掌握"],
            ["`n ≤ 10^{18}`，小质数 `p`", "Lucas 定理", "`O(p)` / `O(log_{p} n)`", "仅质数", "Stage 4 · 第 49 讲"],
            ["`n ≤ 10^{18}`，任意合数", "exLucas + CRT", "按质幂分解", "**兼容 √**", "Stage 5 · 第 71 讲"],
        ],
        col_widths=[270, 224, 244, 186, 228],
        header_size=18.5, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["sky", "mint", "violet", "amber"],
    )

    add_callout(
        s, 64, 514, 1152, 130,
        "组合恒等式实用锦囊（顺手带走）：\n"
        "1. **插板法**：`n` 个相同球分入 `k` 个**非空**盒子 = `C(n - 1, k - 1)`；允许为空 = **`C(n + k - 1, k - 1)`**。\n"
        "2. **朱世杰恒等式**：`C(r, r) + C(r+1, r) + ... + C(n, r) = C(n + 1, r + 1)`（前缀和一键合并！）。",
        tone="sky", size=19.0, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 38, TOTAL, LABEL, size=15)


def slide_39_bridge_preview(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 知识衔接", "学完同余、逆元与组合数，下一讲解锁什么？", kicker_size=18, title_size=38)

    add_card(s, 64, 160, 560, 382, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 188, 508, "√", "本讲已打牢（第 29 讲）", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 250, 508, 256, [
        "裴蜀定理与 `exgcd` 求解 `ax + by = c`。",
        "同余方程最小正整数解（洛谷 **P1082**）。",
        "费马、`exgcd`、线性递推三种逆元（**P3811**）。",
        "杨辉三角与百万级阶乘逆元 `C(n, m)`。",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=18, line_spacing=1.34)

    add_arrow(s, 632, 350, 648, 350, color=T.PRIMARY, width_px=2.8)

    add_card(s, 656, 160, 560, 382, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 682, 188, 508, "→", "全新第 30 讲：容斥与矩阵快速幂", tone="sky", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 682, 250, 508, 256, [
        "**容斥原理**：韦恩图、子集枚举与 `lcm` 防溢出。",
        "重磅扩展：**错位排列** 与 **带上界隔板法**。",
        "**矩阵快速幂**：`O(k^{3} log n)` 加速线性递推。",
        "跨界视野：**邻接矩阵 `A^{k}`** 定长路径计数！",
    ], size=20, bullet_color=T.PRIMARY, space_after=18, line_spacing=1.34)

    add_callout(s, 64, 572, 1152, 74, "本讲的 `C(n, m)` 与取模规则将**直接成为第 30 讲「带上界隔板法 + 容斥」的核心积木**！", tone="violet", size=20.0)
    add_footer(s, 39, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 40–42/43: 避坑卡与总结题单
# =====================================================================
def slide_40_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 避坑卡 (1/2)", "常见避坑卡：`exgcd` 与乘法逆元三大翻车点", kicker_size=18, title_size=38)
    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "把 `exgcd` 返回的 `x` 直接输出（未处理负数）",
        "exgcd 只保证特解存在，常给出负数",
        "cout << x << '\\n';\n// 如 -3 直接 WA",
        "ll step = b / d;\n(x % step + step) % step",
        "输出前必双取模", "pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "合数模数下强行套用费马小定理",
        "费马小定理要求 p 必须是质数",
        "qpow(3, 10 - 2, 10)\n// 误得 1 而非 7",
        "exgcd(a, m, x, y)\n判 d == 1 后双取模",
        "非质数用 exgcd", "amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "线性递推求逆元时 `n ≥ p` 或忘了 `ll`",
        "p % i 可能为 0 且乘法达 p^{2}",
        "int inv[Maxn];\n(p-p/i) * inv[p%i] % p",
        "确保 p 为质数且 p > n\n全程使用 ll 数组",
        "大数组必开 ll", "violet",
    )
    add_footer(s, 40, TOTAL, LABEL, size=15)


def slide_41_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 避坑卡 (2/2)", "常见避坑卡：组合数取模三大高频失误", kicker_size=18, title_size=38)
    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "阶乘组合数 `C(n, m)` 三项连乘未中间取模",
        "三项各 10^{9}，乘积高达 10^{27}",
        "fac[n]*invFac[m]*\ninvFac[n-m] % MOD",
        "fac[n] * invFac[m] % MOD\n* invFac[n - m] % MOD",
        "每乘一次立刻模", "pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "倒推 `invFac` 循环停在 `i >= 2` 漏掉 `invFac[0]`",
        "计算 C(n, 0) 与 C(n, n) 时用到 invFac[0]",
        "for (int i = n; i >= 2; i--)\n// invFac[0] 仍为 0!",
        "for (int i = n; i >= 1; i--)\n或显式 invFac[0] = 1",
        "0! 逆元别忘填 1", "amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "杨辉三角查询未判 `m < 0 || m > n` 越界",
        "数组越界读到负数下标或脏数据",
        "return C[a][b];\n// b = -1 或 b > a RE",
        "if (b < 0 || b > a)\n    return 0;",
        "查询入口先守界", "violet",
    )
    add_footer(s, 41, TOTAL, LABEL, size=15)


def slide_42_formulas_cheat(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 公式速查卡", "一页收藏：第 29 讲考场核心公式总览", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 386,
        headers=["知识点", "必背核心公式 / 代码骨架", "适用前提 / 复杂度"],
        rows=[
            ["裴蜀定理", "`ax + by = c` 有整数解等价于 `c % gcd(a, b) == 0`", "`d = exgcd(a, b, x, y)`"],
            ["exgcd 交换写法", "`exgcd(b, a % b, y, x);  y -= a / b * x;`", "`O(log min(a, b))`"],
            ["最小非负解", "`step = b / d;  x0 = (x * (c / d) % step + step) % step;`", "防溢出先除后乘"],
            ["费马小定理逆元", "`inv(a) = qpow(a, p - 2, p)`", "`p` 质数，`a % p ≠ 0`"],
            ["线性递推逆元", "`inv[i] = (p - p / i) * inv[p % i] % p`（`inv[1] = 1`）", "`1..n` 总 `O(n)`，`p > n`"],
            ["百万级组合数", "`fac[n] * invFac[m] % MOD * invFac[n - m] % MOD`", "预处理 `O(n)`，查 `O(1)`"],
        ][:5],
        col_widths=[216, 624, 312],
        header_size=19, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "violet", "amber", "mint", "sky"],
    )
    add_callout(
        s, 64, 572, 1152, 72,
        "组合数公式补充：`C(n, m) = fac[n] * invFac[m] % MOD * invFac[n - m] % MOD`（预处理 `O(n)`，查询 `O(1)`；合数模用杨辉三角！）。",
        tone="mint", size=19.0,
    )
    add_footer(s, 42, TOTAL, LABEL, size=15)


def slide_43_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 总结与题单", "一页回顾第 29 讲 & 洛谷课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 540, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 178, 488, "√", "今天必须带走的 4 个硬核能力", tone="sky", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 90, 240, 488, 290, [
        "20 秒零 bug 默写 **`exgcd`** 及双取模取正。",
        "看到合数模数逆元不再慌，立刻用 **`exgcd`**。",
        "掌握 **P3811** 线性逆元依赖关系与高速输出。",
        "分清杨辉三角与阶乘逆元 `C(n, m)` 的适用边界。",
    ], size=19.5, space_after=16, line_spacing=1.34)

    add_card(s, 632, 152, 584, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 658, 178, 532, 34, "洛谷课后必刷题单（由易到难）", size=22.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_table(
        s, 656, 228, 536, 274,
        headers=["题号", "题目名称", "巩固重点"],
        rows=[
            ["P1082", "同余方程", "`exgcd` 最小正整数解"],
            ["P3811", "模意义下的乘法逆元", "`O(n)` 线性递推"],
            ["P5656", "二元一次不定方程", "通解边界与正整数个数"],
            ["P2822", "组合数问题", "杨辉三角 + 合数模"],
            ["P1313", "计算系数", "二项式定理 + `C(n, m)`"],
        ],
        col_widths=[108, 212, 216],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )
    add_text(s, 656, 514, 536, 34, "推荐顺序：P1082 → P3811 → P5656 → P2822 → P1313", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 586, 1152, 64, "下一讲 · **第 30 讲《容斥原理与矩阵快速幂》**：解锁韦恩图、错排、上界隔板与 `O(k^{3} log n)` 矩阵加速！", tone="mint", size=19.5)
    add_footer(s, 43, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_gcd_review,
        slide_04_bezout,
        slide_05_exgcd_derive_1,
        slide_06_exgcd_derive_2,
        slide_07_exgcd_swap_trick,
        slide_08_exgcd_trace_tree,
        slide_09_exgcd_scale_c,
        slide_10_exgcd_general_numline,
        slide_11_exgcd_solve_code_1,
        slide_12_exgcd_solve_code_2,
        slide_13_p1082_intro,
        slide_14_p1082_code,
        slide_15_p1082_main,
        slide_16_inv_why,
        slide_17_inv_def,
        slide_18_inv_compare,
        slide_19_fermat_theory,
        slide_20_fermat_code_1,
        slide_21_fermat_code_2,
        slide_22_exgcd_inv_why,
        slide_23_exgcd_inv_code_1,
        slide_24_exgcd_inv_code_2,
        slide_25_p3811_derive,
        slide_26_p3811_trace_diagram,
        slide_27_p3811_code_1,
        slide_28_p3811_code_2,
        slide_29_comb_intro,
        slide_30_pascal_visual,
        slide_31_pascal_code_1,
        slide_32_pascal_code_2,
        slide_33_fac_inv_pipeline,
        slide_34_fac_inv_proof,
        slide_35_comb_code_1,
        slide_36_comb_code_2,
        slide_37_comb_code_3,
        slide_38_comb_compare,
        slide_39_bridge_preview,
        slide_40_pitfalls_1,
        slide_41_pitfalls_2,
        slide_42_formulas_cheat,
        slide_43_summary,
    ]
    assert len(slides) == TOTAL, f"Slide count mismatch: {len(slides)} vs {TOTAL}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
