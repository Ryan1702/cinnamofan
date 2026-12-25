"""生成第 29 讲 PPTX：进阶数论与组合计数（CinnamoFan 天空浅蓝白主题，20 页）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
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

TOTAL = 20
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 29 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "29-进阶数论与组合计数.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P3811_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 3000000",
    "using namespace std;",
    "typedef long long ll;",
    "ll inv[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    ll p;",
    "    cin >> n >> p;",
    "    inv[1] = 1;",
    "    for (int i = 2; i <= n; i++)",
    "        inv[i] = (p - p / i) * inv[p % i] % p;",
    "    for (int i = 1; i <= n; i++)",
    "        cout << inv[i] << '\\n';",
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
    "    for (int i = n - 1; i >= 0; i--)",
    "        invFac[i] = invFac[i + 1] * (i + 1) % MOD;",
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

P1962_CODE = [
    "#include <bits/stdc++.h>",
    "#define MOD 1000000007",
    "using namespace std;",
    "typedef long long ll;",
    "struct Mat",
    "{",
    "    ll a[2][2];",
    "};",
    "Mat mul(const Mat &x, const Mat &y)",
    "{",
    "    Mat c;",
    "    for (int i = 0; i < 2; i++)",
    "        for (int j = 0; j < 2; j++)",
    "        {",
    "            ll sum = 0;",
    "            for (int k = 0; k < 2; k++)",
    "                sum = (sum + x.a[i][k] * y.a[k][j]) % MOD;",
    "            c.a[i][j] = sum;",
    "        }",
    "    return c;",
    "}",
    "Mat mpow(Mat base, ll b)",
    "{",
    "    Mat res = {{{1, 0}, {0, 1}}};",
    "    while (b > 0)",
    "    {",
    "        if (b & 1)",
    "            res = mul(res, base);",
    "        base = mul(base, base);",
    "        b >>= 1;",
    "    }",
    "    return res;",
    "}",
    "int main()",
    "{",
    "    ll n;",
    "    cin >> n;",
    "    if (n == 0)",
    "    {",
    "        cout << 0 << '\\n';",
    "        return 0;",
    "    }",
    "    if (n <= 2)",
    "    {",
    "        cout << 1 << '\\n';",
    "        return 0;",
    "    }",
    "    Mat base = {{{1, 1}, {1, 0}}};",
    "    Mat res = mpow(base, n - 2);",
    "    cout << (res.a[0][0] + res.a[0][1]) % MOD << '\\n';",
    "    return 0;",
    "}",
]


def _draw_mat2(slide, x, y, vals, tone="sky", cell_w=64, cell_h=44, gap=6):
    """绘制简洁的 2x2 矩阵卡片（带左右括号线）."""
    total_w = cell_w * 2 + gap
    total_h = cell_h * 2 + gap
    tn = T.TONES[tone]
    add_rect(slide, x - 10, y - 6, 4, total_h + 12, fill=tn["strong"], border=None, radius=2)
    add_rect(slide, x - 10, y - 6, 12, 4, fill=tn["strong"], border=None, radius=2)
    add_rect(slide, x - 10, y + total_h + 2, 12, 4, fill=tn["strong"], border=None, radius=2)
    add_rect(slide, x + total_w + 6, y - 6, 4, total_h + 12, fill=tn["strong"], border=None, radius=2)
    add_rect(slide, x + total_w - 2, y - 6, 12, 4, fill=tn["strong"], border=None, radius=2)
    add_rect(slide, x + total_w - 2, y + total_h + 2, 12, 4, fill=tn["strong"], border=None, radius=2)
    for r in range(2):
        for c in range(2):
            cx = x + c * (cell_w + gap)
            cy = y + r * (cell_h + gap)
            add_rect(slide, cx, cy, cell_w, cell_h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=8)
            add_text(
                slide, cx, cy, cell_w, cell_h, str(vals[r][c]),
                size=18, color=tn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 29 讲", tone="sky", size=15)

    add_text(s, 72, 208, 650, 134, "进阶数论与\n组合计数", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Advanced Number Theory & Combinatorics", size=19.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 66, "学会在模意义下做除法、算百万级组合数，\n再用矩阵快速幂把 `O(n)` 递推压进 `O(log n)`！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 162, 38, "exgcd 与逆元", tone="sky", size=15)
    add_chip(s, 248, 536, 162, 38, "组合数与容斥", tone="mint", size=15)
    add_chip(s, 424, 536, 162, 38, "矩阵快速幂", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心武器预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 212, 390, 74, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 218, 362, 62, "`b × inv_{b} ≡ 1 (mod p)`\n模意义下的“除法”变乘法", size=15.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_rect(s, 782, 302, 390, 74, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 786, 308, 382, 62, "`C(n,m) = fac[n]×invFac[m]×invFac[n-m]`\n`O(n)` 预处理，`O(1)` 极速查询！", size=14.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_rect(s, 782, 392, 390, 96, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 398, 362, 84, "`F_{n}` 矩阵快速幂转移：\n`[[1, 1], [1, 0]]^{n - 2}`\n`n = 10^{18}` 只需 **60 次** 矩阵乘法！", size=14.8, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_chip(s, 790, 514, 374, 38, "配套：洛谷 P3811 · 组合数模板 · P1962", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "扩展欧几里得 exgcd", "求出满足 `ax + by = gcd(a, b)` 的整数解，\n搞定非质数模数与同余方程。", "sky", 64, 158),
        ("02", "乘法逆元全家桶", "费马小定理、线性递推（P3811）与 `exgcd`，\n彻底打通模意义除法三大写法！", "violet", 656, 158),
        ("03", "组合数与容斥原理", "杨辉三角 vs `O(n)` 阶乘逆元预处理，\n用“奇加偶减”直觉秒解重叠计数。", "mint", 64, 348),
        ("04", "矩阵快速幂加速递推", "把线性递推装进小矩阵，\n洛谷 P1962 `n = 10^{18}` 瞬间 AC！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=16.8, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "本讲是**模块六（数学进阶与竞赛实战）**的核心硬核篇，下一讲就是全课程收官《上机考试与竞赛实战指南》！", tone="sky", size=17.5)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_exgcd_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 扩展欧几里得 exgcd", "Bézout 定理与递归回代：顺便把 `x, y` 算出来")

    add_card(s, 64, 158, 560, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 184, 500, 30, "核心定理与回代公式", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 232, 500, 198, [
        "**Bézout 定理**：对任意整数 `a, b`，必存在整数 `x, y` 使 **`ax + by = gcd(a, b)`**。",
        "**递归终点**：当 `b == 0` 时，`gcd = a`，显然 **`x = 1, y = 0`**。",
        "**子问题**：已求得 `b × x_{1} + (a % b) × y_{1} = d`。",
        "因为 `a % b = a - (a / b) × b`，展开整理得：\n**`x = y_{1}`,  `y = x_{1} - (a / b) × y_{1}`**！",
    ], size=16.2, space_after=10, line_spacing=1.38)

    add_code_box(
        s, 656, 158, 560,
        [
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
        ],
        title="exgcd_core.cpp", hl_lines=[9, 10],
        size_px=14.6, line_h_px=20.0, head_h=28, pad_y=10, show_ln=True,
    )

    add_callout(s, 64, 488, 1152, 134, "神来之笔：看第 9 行把 **`(y, x)` 交换位置**传进递归！\n递归返回时，外层的 `x` 已经是 `y_{1}`，外层的 `y` 已经是 `x_{1}`——所以第 10 行只需一句 `y -= a / b * x;`（关键一句）！\n注意：这里的 `a / b` 是 C++ **整数除法**，不要误写成浮点除法！", tone="mint", size=17)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_exgcd_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · exgcd 手推与通解", "追踪 `exgcd(15, 6)`：求 `15x + 6y = gcd(15, 6) = 3`")

    add_table(
        s, 64, 158, 1152, 240,
        headers=["递归层", "`(a, b)`", "`a / b`", "下层返回 `(x_{1}, y_{1})`", "本层计算 `(x, y)`", "验算 `ax + by`"],
        rows=[
            ["第 3 层", "`(3, 0)`", "—", "递归出口", "`x = 1, y = 0`", "`3×1 + 0×0 = 3`"],
            ["第 2 层", "`(6, 3)`", "`2`", "`(1, 0)`", "`x = 0, y = 1 - 2×0 = 1`", "`6×0 + 3×1 = 3`"],
            ["第 1 层", "`(15, 6)`", "`2`", "`(0, 1)`", "`x = 1, y = 0 - 2×1 = -2`", "**`15×1 + 6×(-2) = 3`**"],
        ],
        col_widths=[120, 140, 100, 230, 322, 240],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint"],
    )

    add_card(s, 64, 424, 560, 206, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 448, 500, 28, "一般方程 `ax + by = c` 的求解", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 488, 500, 124, [
        "先算 `d = exgcd(a, b, x_{0}, y_{0})`。",
        "若 **`c % d != 0`**：无整数解！",
        "否则特解乘 `c / d`：通解步长 **`dx = b / d`**, **`dy = a / d`**。",
    ], size=16.2, bullet_color=T.PRIMARY, space_after=8)

    add_card(s, 656, 424, 560, 206, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 448, 500, 28, "如何把 `x` 变成最小非负整数？", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 686, 488, 500, 120, "记步长 `step = abs(b / d)`，\n最小非负解：**`(x % step + step) % step`**！\nC++ 负数取模结果可能为负，**必须先 `+ step` 再 `% step`**！", size=16.2, color=T.TEXT, line_spacing=1.52)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_inv_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 什么是乘法逆元", "模运算里没有直接除法，用“乘以逆元”代替除以 `b`！")

    add_card(s, 64, 162, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 190, 500, 30, "常见错误：直接先取模再除！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 240, 500, 158, [
        "算 `(12 / 3) % 5`：正确答案是 `4 % 5 = 4`。",
        "若误写成 `(12 % 5) / (3 % 5)`：",
        "变成 **`2 / 3 = 0` → 彻底算错 WA！**",
    ], size=16.8, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 656, 162, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 190, 500, 30, "正确做法：找模 `5` 意义下 `3` 的倒数！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 240, 500, 158, [
        "因为 **`3 × 2 = 6 ≡ 1 (mod 5)`**，",
        "所以 `3` 的乘法逆元 `inv_{3} = 2`。",
        "`(12 / 3) % 5 = 12 × 2 % 5 =` **`4`（完全正确！）**",
    ], size=16.8, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    add_callout(s, 64, 464, 1152, 152, "正式定义：若 **`b × x ≡ 1 (mod p)`**（且 `0 ≤ x < p`），则称 `x` 是 `b` 在模 `p` 下的**乘法逆元**，记作 `b^{-1}` 或 `inv_{b}`。\n存在充要条件：**`gcd(b, p) == 1`**（`b` 与 `p` 互质）！\n牢记：`p` 为质数时，除 `p` 的倍数外**所有整数**都有逆元！", tone="sky", size=17.5)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_inv_three_ways(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 三大求逆元方法全景", "费马小定理 vs 扩展欧几里得 vs 线性递推")

    add_table(
        s, 64, 154, 1152, 232,
        headers=["方法", "前提条件", "单次 / 批量复杂度", "最典型应用场景"],
        rows=[
            ["**费马小定理 + 快速幂**", "`p` 必须是**质数**且 `gcd(b, p) == 1`", "单次 **`O(log p)`**", "单点求逆、预处理 `invFac[n]`"],
            ["**扩展欧几里得 `exgcd`**", "只需 **`gcd(b, p) == 1`**（`p` 可非质数！）", "单次 **`O(log p)`**", "同余方程 `ax ≡ 1 (mod m)`"],
            ["**线性逆元递推**", "`p` 是质数（且 `n < p`）", "批量 **`O(n)`**", "洛谷 P3811：求 `1 ~ n` 全部逆元"],
        ],
        col_widths=[250, 352, 210, 340],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint"],
    )

    add_card(s, 64, 412, 600, 224, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 434, 544, 28, "费马小定理（`p` 为质数，`p` 不整除 `a`）", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 472, 544, 140, "`a^{p - 1} ≡ 1 (mod p)`\n两边同除以 `a`，得：\n**`a^{p - 2} ≡ a^{-1} (mod p)`**\n所以直接调第 6 讲的快速幂 **`qpow(a, p - 2)`** 即可！", size=16.5, color=T.TEXT, line_spacing=1.5)

    add_code_box(
        s, 692, 412, 524,
        [
            "ll qpow(ll a, ll b, ll mod)",
            "{",
            "    ll res = 1;",
            "    a %= mod;",
            "    while (b > 0)",
            "    {",
            "        if (b & 1) res = res * a % mod;",
            "        a = a * a % mod;",
            "        b >>= 1;",
            "    }",
            "    return res;",
            "}",
        ],
        title="fermat_inv.cpp", hl_lines=[7, 8],
        size_px=14.0, line_h_px=14.6, head_h=24, pad_y=11, show_ln=False,
    )
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_p3811_derive(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 推导（洛谷 P3811）", "怎么在 `O(n)` 线性时间内算出 `1 ~ n` 所有逆元？")

    add_card(s, 64, 158, 1152, 238, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 184, 1088, 28, "题意：给定 `n ≤ 3 × 10^6` 和质数 `p`（`p > n`），依次输出 `1, 2, ..., n` 在模 `p` 下的乘法逆元", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    steps = [
        ("1. 带余除法", "设 `k = p / i`（整除）\n`r = p % i`（满足 **`r < i`**）\n故 `k × i + r = p`", "sky"),
        ("2. 两边取模 p", "`k × i + r ≡ 0 (mod p)`\n两边同乘 **`i^{-1} × r^{-1}`**\n得 `k × r^{-1} + i^{-1} ≡ 0`", "violet"),
        ("3. 移项防负数", "`i^{-1} ≡ -k × r^{-1} (mod p)`\n加 `p` 变正数：\n**`(p - p / i) × inv[p % i] % p`**", "mint"),
    ]
    xs = [92, 466, 840]
    add_arrow(s, 434, 296, 466, 296, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 808, 296, 840, 296, color=T.PRIMARY, width_px=2.6)
    for (st_t, st_d, tone), sx in zip(steps, xs):
        add_rect(s, sx, 234, 342, 128, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.4, radius=14)
        add_text(s, sx + 16, 246, 310, 26, st_t, size=16.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, sx + 16, 276, 310, 74, st_d, size=14.8, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4)

    add_card(s, 64, 424, 1152, 204, tone="sky", radius=16)
    add_text(s, 96, 446, 1088, 28, "极小手推验证：`n = 5, p = 13`（逐个验算 `i × inv[i] % 13 == 1`）", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 504, ["1", "7", "9", "10", "8"],
        cell_w=138, cell_h=52, gap=18,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5"],
        tones=["sky", "mint", "sky", "mint", "sky"], size=22,
        center_in=(64, 1152),
    )
    add_text(s, 96, 574, 1088, 30, "验算：`inv[4] = (13 - 13/4) × inv[13%4] % 13 = 10 × inv[1] % 13 = 10`，且 `4 × 10 = 40 ≡ 1 (mod 13)`！", size=15.5, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p3811_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码（洛谷 P3811）", "模意义下的乘法逆元 完整 C++17 代码")

    add_code_box(
        s, 64, 152, 650, P3811_CODE,
        title="p3811_linear_inv.cpp", hl_lines=[8, 9, 13, 14, 15],
        size_px=14.4, line_h_px=22.4, head_h=28, pad_y=10,
    )

    add_card(s, 744, 152, 472, 224, tone="pink", radius=16)
    add_text(s, 774, 178, 412, 28, "为什么必须开 `ll` + 加速输出？", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 774, 218, 412, 136, [
        "`(p - p / i) × inv[p % i]` 最高约 **`p^2`**，远超 `int` 上限！",
        "`n = 3 × 10^6` 行输出：务必关同步 + 用 **`'\\n'`**，绝不用 `endl`！",
    ], size=16.2, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 744, 398, 472, 224, tone="mint", radius=16)
    add_text(s, 774, 424, 412, 28, "复杂度 & 官方样例", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 774, 466, 412, 130, "时间复杂度：**`O(n)`**（比逐个快速幂快 20 倍！）\n空间复杂度：**`O(n)`**（约 24 MB）\n输入：`10 13`\n输出：`1 7 9 10 8 11 2 5 3 4`", size=15.8, color=T.TEXT, line_spacing=1.52)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_exgcd_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 通用逆元完整示例", "模数 `m` 不是质数时，用 `exgcd` 求乘法逆元！")

    add_code_box(
        s, 64, 148, 640, EXGCD_INV_CODE,
        title="exgcd_inv.cpp", hl_lines=[12, 13, 20, 21, 24],
        size_px=13.8, line_h_px=17.4, head_h=26, pad_y=8,
    )

    add_card(s, 734, 148, 482, 224, tone="violet", radius=16)
    add_text(s, 764, 174, 422, 28, "和费马小定理有什么区别？", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 764, 214, 422, 138, [
        "例：`a = 3, m = 10`（10 **不是质数**！）。",
        "费马小定理 `3^8 % 10 = 1` 碰巧错成 `3 × 1 ≠ 1`。",
        "`exgcd(3, 10)` 得 `d = 1, x = -3`，转正 **`7`**（`3×7=21≡1`）！",
    ], size=15.6, bullet_color=T.TONES["violet"]["strong"], space_after=8)

    add_card(s, 734, 394, 482, 240, tone="sky", radius=16)
    add_text(s, 764, 420, 422, 28, "无解判定与拓展（洛谷 P1082）", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 764, 460, 422, 152, [
        "当 **`d != 1`** 时（如 `a = 4, m = 6`），逆元不存在，输出 **`-1`**。",
        "方程 `ax ≡ 1 (mod m)` 等价于 **`ax + my = 1`**。",
        "最终 `(x % m + m) % m` 稳稳落在 `[0, m - 1]`！",
    ], size=15.6, bullet_color=T.PRIMARY, space_after=10)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_pascal(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数与杨辉三角", "选 `m` 个的方案数 `C(n, m)`：小规模用纯加法递推！")

    # 左侧：杨辉三角 5 行可视化
    add_card(s, 64, 158, 520, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 182, 464, 28, "杨辉三角（第 `n` 行第 `m` 列就是 `C(n, m)`）", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    rows_data = [
        ["1"],
        ["1", "1"],
        ["1", "2", "1"],
        ["1", "3", "3", "1"],
        ["1", "4", "6", "4", "1"],
    ]
    cw, ch, gap = 58, 42, 12
    # 先画连接箭头/线，再画圆角格子（Z-order 安全）
    for r in range(len(rows_data) - 1):
        n_cur = len(rows_data[r])
        n_nxt = len(rows_data[r + 1])
        x0_cur = 64 + (520 - (n_cur * cw + (n_cur - 1) * gap)) / 2
        x0_nxt = 64 + (520 - (n_nxt * cw + (n_nxt - 1) * gap)) / 2
        y_cur = 232 + r * 62
        y_nxt = 232 + (r + 1) * 62
        for c in range(n_cur):
            px1 = x0_cur + c * (cw + gap) + cw / 2
            py1 = y_cur + ch
            add_line(s, px1, py1, x0_nxt + c * (cw + gap) + cw / 2, y_nxt, color=T.CARD_BORDER, width_px=1.6)
            add_line(s, px1, py1, x0_nxt + (c + 1) * (cw + gap) + cw / 2, y_nxt, color=T.CARD_BORDER, width_px=1.6)
    for r, row in enumerate(rows_data):
        n_cur = len(row)
        x0 = 64 + (520 - (n_cur * cw + (n_cur - 1) * gap)) / 2
        ry = 232 + r * 62
        for c, val in enumerate(row):
            cx = x0 + c * (cw + gap)
            is_hl = (r == 4 and c == 2) or (r == 3 and c in (1, 2))
            tone = "mint" if (r == 4 and c == 2) else ("sky" if is_hl else "white")
            add_rect(s, cx, ry, cw, ch, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"] if is_hl else T.CARD_BORDER, border_w=1.8 if is_hl else 1.2, radius=9)
            add_text(s, cx, ry, cw, ch, val, size=18, color=T.TONES[tone]["text"] if is_hl else T.TEXT, bold=is_hl, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 86, 530, 476, 26, "`C(4, 2) = C(3, 1) + C(3, 2) = 3 + 3 = 6`", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 右侧：递推代码 + 适用范围
    add_code_box(
        s, 616, 158, 600,
        [
            "for (int i = 0; i <= n; i++)",
            "{",
            "    C[i][0] = 1;",
            "    for (int j = 1; j <= i; j++)",
            "        C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % MOD;",
            "}",
        ],
        title="pascal_triangle.cpp", hl_lines=[3, 5],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=True,
    )

    add_card(s, 616, 386, 600, 184, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 646, 410, 540, 28, "什么时候选杨辉三角？", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 646, 450, 540, 108, [
        "**`n ≤ 2000 ~ 5000`**：时间和空间都是 `O(n^2)`。",
        "**最大优点**：全程只有加法，**不要求 `MOD` 是质数！**",
        "若 `n = 10^6`，二维数组直接 MLE → 改阶乘逆元！",
    ], size=15.8, bullet_color=T.TONES["amber"]["strong"], space_after=8)

    add_callout(s, 64, 594, 1152, 54, "组合数直觉：`C(n, m)` = 第 `n` 个元素“**不选**”（`C(n-1, m)`）+ “**必选**”（`C(n-1, m-1)`）！", tone="sky", size=17)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_fac_inv_flow(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 大规模组合数预处理", "百万级 `C(n, m) mod (10^9 + 7)`：只做 **1 次** 快速幂！")

    add_card(s, 64, 158, 1152, 224, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 182, 1088, 28, "公式：`C(n, m) = n! / (m! × (n - m)!) ≡ fac[n] × invFac[m] × invFac[n - m] (mod p)`", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 先画箭头，再画节点
    add_arrow(s, 318, 294, 366, 294, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 616, 294, 664, 294, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 914, 294, 962, 294, color=T.TONES["mint"]["strong"], width_px=2.8)

    add_flow_node(s, 92, 240, 226, 108, "1. 正推阶乘", "`fac[i] = fac[i-1] × i`", tone="sky", title_size=18, sub_size=14.2)
    add_flow_node(s, 366, 240, 250, 108, "2. 一次快速幂", "qpow(fac[n], p-2)", tone="violet", title_size=18, sub_size=14.2)
    add_flow_node(s, 664, 240, 250, 108, "3. 倒推阶乘逆元", "invFac[i+1] × (i+1)", tone="amber", title_size=18, sub_size=14.2)
    add_flow_node(s, 962, 240, 226, 108, "4. O(1) 查询", "`C(n, m)` 三数相乘", tone="mint", title_size=18, sub_size=14.2)

    add_card(s, 64, 412, 560, 212, tone="sky", radius=16)
    add_text(s, 94, 438, 500, 28, "为什么倒推公式成立？", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 94, 478, 500, 130, "`1 / (i + 1)! × (i + 1) = 1 / i!`！\n从 `i = n - 1` 倒着推回 `i = 0`：\n• 顺手连 **`invFac[0] = 1`** 也算出来了！\n• 每次查询只需 2 次乘法取模，**快如闪电！**", size=16.2, color=T.TEXT, line_spacing=1.5)

    add_card(s, 656, 412, 560, 212, tone="pink", radius=16)
    add_text(s, 686, 438, 500, 28, "连乘取模防爆 `long long` 必看！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 686, 478, 500, 130, "三个 `10^9` 级别的数连乘可达 **`10^{27}`**，\n直接爆掉 `long long`（上限约 `9 × 10^{18}`）！\n**必须每乘一次就 `% MOD`！**\n`fac[n] * invFac[m] % MOD * invFac[n - m] % MOD`", size=15.6, color=T.TEXT, line_spacing=1.5)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_comb_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码（组合数模板）", "阶乘 + 逆元预处理模板 完整 C++17 代码")

    add_code_box(
        s, 64, 144, 562, COMB_CODE[:28],
        title="comb_mod_part1.cpp", hl_lines=[22, 24, 25, 27],
        size_px=13.5, line_h_px=15.0, head_h=24, pad_y=11,
    )
    add_code_box(
        s, 650, 144, 566, COMB_CODE[28:],
        title="comb_mod_part2.cpp", hl_lines=[3, 5, 17, 19],
        size_px=13.5, line_h_px=17.8, head_h=24, pad_y=10, start_ln=29,
    )

    add_card(s, 650, 560, 566, 92, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 676, 572, 522, 68, "预处理 **`O(n + log MOD)`** · 单次查询 **`O(1)`**\n样例：`C(5, 2) = 10`, `C(10, 3) = 120`, `C(100, 50) = 538992043`", size=14.6, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_pie_intuition(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 容斥原理直觉", "奇加偶减：把重复算过的区域不多不少扣回来！")

    # 左侧：原生三集合韦恩图（先画填充与描边圆，再画文字标签）
    add_card(s, 64, 158, 520, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 464, 28, "三集合重叠示意图（奇加偶减）", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 先画三个半透明圆（alpha 40%），确保三重交集在 PowerPoint/LibreOffice 均清晰可见
    for cx, cy, fcol, bcol in (
        (276, 326, "#4A90E2", T.PRIMARY),
        (372, 326, "#E86CA0", T.TONES["pink"]["strong"]),
        (324, 409, "#10B981", T.TONES["mint"]["strong"]),
    ):
        shp = add_circle(s, cx, cy, 92, fill=fcol, border=bcol, border_w=2.0)
        srgb = shp._element.spPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
        if srgb is not None:
            srgb.append(parse_xml(f'<a:alpha {nsdecls("a")} val="22000"/>'))
    # 标签精确放在各自独有区域与三重交集质心 (324, 354)
    add_text(s, 198, 258, 76, 26, "集合 A", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 374, 258, 76, 26, "集合 B", size=15.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 286, 464, 76, 26, "集合 C", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 212, 316, 44, 26, "+1", size=15, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 392, 316, 44, 26, "+1", size=15, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 302, 420, 44, 26, "+1", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 282, 340, 84, 28, "A∩B∩C", size=13.8, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 154, 518, 340, 28, "重 3 次区域：3 - 3 + 1 = **1 次（刚好！）**", size=14.8, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 右侧：公式与经典例题
    add_card(s, 616, 158, 600, 186, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 646, 182, 540, 28, "二集合 & 三集合容斥公式", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 646, 222, 540, 108, "• `|A ∪ B| = |A| + |B| - |A ∩ B|`\n• `|A ∪ B ∪ C| = |A| + |B| + |C|`\n  `- |A ∩ B| - |A ∩ C| - |B ∩ C| + |A ∩ B ∩ C|`", size=15.8, color=T.TEXT, line_spacing=1.52)

    add_card(s, 616, 368, 600, 194, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 646, 392, 540, 28, "经典例题：1 ~ 100 中被 2 或 3 或 5 整除的数？", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 646, 434, 540, 114, "• 单选：50 + 33 + 20 = 103\n• 减去两两：`100/6 + 100/10 + 100/15` = 16 + 10 + 6 = 32\n• 加回三者公倍：`100/30` = 3\n• 总数：103 - 32 + 3 = **`74` 个！**", size=15.5, color=T.TEXT, line_spacing=1.45)

    add_callout(s, 64, 586, 1152, 62, "通用口诀：**选奇数个条件就 `+`，选偶数个条件就 `-`！** 对“至少满足一个”的问题，容斥 + 正难则反往往最简洁！", tone="amber", size=16.8)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_pie_template(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 容斥代码模板", "位运算枚举 `2^k - 1` 个非空子集：通用容斥模板！")

    add_code_box(
        s, 64, 158, 650,
        [
            "// 求 [1, n] 中能被 primes[0..k-1] 至少一个整除的个数",
            "ll countDivisible(ll n, int p[], int k)",
            "{",
            "    ll ans = 0;",
            "    for (int mask = 1; mask < (1 << k); mask++)",
            "    {",
            "        ll prod = 1;",
            "        int bits = 0;",
            "        for (int i = 0; i < k; i++)",
            "            if ((mask >> i) & 1)",
            "            {",
            "                bits++;",
            "                prod = prod / __gcd(prod, (ll)p[i]) * p[i];",
            "                if (prod > n) break;",
            "            }",
            "        if (bits % 2 == 1) ans += n / prod;",
            "        else ans -= n / prod;",
            "    }",
            "    return ans;",
            "}",
        ],
        title="pie_bitmask.cpp", hl_lines=[5, 13, 16, 17],
        size_px=14.0, line_h_px=18.2, head_h=28, pad_y=10,
    )

    add_card(s, 744, 158, 472, 224, tone="violet", radius=16)
    add_text(s, 774, 184, 412, 28, "为什么要先除 `__gcd` 再乘？", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 774, 226, 412, 134, [
        "条件不一定是质数！用 `lcm` 必须**先除后乘**防爆 `ll`。",
        "一旦 `prod > n`，贡献为 0，直接 `break` 剪枝！",
    ], size=16.0, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 744, 404, 472, 214, tone="sky", radius=16)
    add_text(s, 774, 430, 412, 28, "竞赛常见容斥题型", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 774, 470, 412, 128, [
        "统计 `[1, n]` 中与 `M` 互质的数的个数（质因数容斥）。",
        "有限制背包 / 错排：`D_{n} = (n-1)(D_{n-1} + D_{n-2})`。",
        "图论：恰好 `k` 条限制 = 全集 - 违反至少 1 条。",
    ], size=15.5, bullet_color=T.PRIMARY, space_after=10)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_matrix_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 矩阵快速幂（洛谷 P1962）", "当 `n ≤ 2^{63} - 1`，把斐波那契装进 2 × 2 矩阵！")

    add_card(s, 64, 158, 1152, 272, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 182, 1088, 28, "普通 `for` 循环求 `F_{n}`：`O(n)` 面对 `n = 10^{18}` 要跑 **30 年**！ → 改写成矩阵连乘：", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 直观 2x2 矩阵方程图示
    _draw_mat2(s, 156, 250, [["F_{n}", "F_{n-1}"], ["0", "0"]], tone="mint", cell_w=80, cell_h=44, gap=6)
    add_text(s, 336, 280, 40, 34, "=", size=26, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat2(s, 396, 250, [["F_{n-1}", "F_{n-2}"], ["0", "0"]], tone="sky", cell_w=80, cell_h=44, gap=6)
    add_text(s, 576, 280, 40, 34, "×", size=24, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat2(s, 636, 250, [["1", "1"], ["1", "0"]], tone="violet", cell_w=64, cell_h=44, gap=6)
    add_text(s, 796, 280, 44, 34, "→", size=24, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 860, 240, 320, 114, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.4, radius=14)
    add_text(s, 876, 250, 288, 94, "连乘 `n - 2` 次：\n**`[F_{n}, F_{n-1}] = [1, 1] × T^{n - 2}`**\n只要算 `T^{n - 2}`！", size=15.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_text(s, 96, 376, 1088, 34, "验算第 0 行：`F_{n} = F_{n-1} × 1 + F_{n-2} × 1`，第 1 列：`F_{n-1} = F_{n-1} × 1 + F_{n-2} × 0`（完全一致！）", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 464, 1152, 154, "为什么能用快速幂？\n因为矩阵乘法满足**结合律**：`(A × B) × C = A × (B × C)`！\n所以求 `T^{n - 2}` 和求整数 `a^{b}` **代码结构一模一样**，复杂度从 `O(n)` 瞬间暴降到 **`O(2^3 × log n)`**（约 60 步）！", tone="sky", size=17.5)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_matrix_ops(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 矩阵乘法与快速幂核心", "记住两个关键：单位矩阵 `I` + 乘法不满足交换律！")

    add_card(s, 64, 158, 560, 240, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 182, 504, 28, "矩阵乘法定义（行 × 列求和）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 504, 158, [
        "`C[i][j] = ∑ A[i][k] × B[k][j] (mod MOD)`。",
        "**单位矩阵 `I`**：主对角线为 `1`，其余为 `0`，相当于整数里的 `1`（`res` 初值！）。",
        "**警告**：一般 `A × B ≠ B × A`（不满足交换律），写左乘还是右乘要固定！",
    ], size=16.0, space_after=10)

    add_card(s, 64, 422, 560, 200, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 446, 504, 28, "取模防溢出的黄金写法", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 92, 486, 504, 120, "`MOD = 10^9 + 7` 时，单次 `x × y ≤ 10^{18}`。\n如果在 `k` 循环外面才取模，累加几次就爆 `ll`！\n**每累加一项立刻 `% MOD`**：\n`sum = (sum + x.a[i][k] * y.a[k][j]) % MOD;`", size=14.8, color=T.TEXT, line_spacing=1.5)

    add_code_box(
        s, 656, 158, 560,
        [
            "struct Mat",
            "{",
            "    ll a[2][2];",
            "};",
            "Mat mul(const Mat &x, const Mat &y)",
            "{",
            "    Mat c;",
            "    for (int i = 0; i < 2; i++)",
            "        for (int j = 0; j < 2; j++)",
            "        {",
            "            ll sum = 0;",
            "            for (int k = 0; k < 2; k++)",
            "                sum = (sum + x.a[i][k] * y.a[k][j]) % MOD;",
            "            c.a[i][j] = sum;",
            "        }",
            "    return c;",
            "}",
        ],
        title="mat_mul_core.cpp", hl_lines=[3, 11, 13],
        size_px=13.5, line_h_px=22.4, head_h=28, pad_y=12, show_ln=False,
    )
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p1962_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码（洛谷 P1962）", "斐波那契数列（矩阵快速幂）完整 C++17 代码")

    add_code_box(
        s, 64, 144, 588, P1962_CODE[:27],
        title="p1962_part1.cpp", hl_lines=[17, 24],
        size_px=13.5, line_h_px=15.2, head_h=24, pad_y=11,
    )
    add_code_box(
        s, 676, 144, 540, P1962_CODE[27:],
        title="p1962_part2.cpp", hl_lines=[1, 12, 17, 21, 22, 23],
        size_px=13.5, line_h_px=16.6, head_h=24, pad_y=10, start_ln=28,
    )

    add_callout(s, 64, 608, 1152, 48, "境界：把 `base = {{1, 1}, {1, 0}}` 替换成任意转移矩阵，就能加速一切线性递推！ | 样例：`n = 10` → **`55`**", tone="mint", size=16.5)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_matrix_models(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 矩阵加速建模速查表", "遇到这 4 类线性递推，直接抄对应的矩阵维度！")

    add_table(
        s, 64, 162, 1152, 332,
        headers=["递推问题", "状态向量（维度）", "转移矩阵大小", "关键设计技巧"],
        rows=[
            ["斐波那契\n`F_{n} = F_{n-1} + F_{n-2}`", "`[F_{n}, F_{n-1}]`（1 × 2）", "**2 × 2**", "`base = {{1, 1}, {1, 0}}`"],
            ["三阶递推（洛谷 P1939）\n`F_{n} = F_{n-1} + F_{n-3}`", "`[F_{n}, F_{n-1}, F_{n-2}]`（1 × 3）", "**3 × 3**", "第 0 列放系数 `[1, 0, 1]`"],
            ["带常数项\n`F_{n} = aF_{n-1} + b`", "`[F_{n}, 1]`（1 × 2）", "**2 × 2**", "多塞一维**常数 `1`** 维持齐次性！"],
            ["同步求前缀和\n`S_{n} = S_{n-1} + F_{n}`", "`[F_{n}, F_{n-1}, S_{n}]`（1 × 3）", "**3 × 3**", "把 `S_{n}` 放进状态一起递推！"],
        ],
        col_widths=[300, 290, 172, 390],
        header_size=16, cell_size=15.2,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "amber", "mint"],
    )

    add_callout(s, 64, 530, 1152, 92, "通用构造心法：矩阵的第 `j` 列系数，就是**“下一时刻的第 `j` 个状态，怎么由当前状态线性相加得到”**！\n只要维度 `k ≤ 100` 且 `n ≤ 10^{18}`，`O(k^3 log n)` 都能稳稳飞过！", tone="sky", size=17)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "进阶数论与组合计数最常见的 6 个致命 Bug")

    pitfalls = [
        ("1", "`exgcd` 写反变量顺序", "递归时传 `(b, a % b, y, x)` 后只需 `y -= a / b * x`，别重复交换！", "pink"),
        ("2", "负逆元忘了加 `+ m`", "C++ 里 `-3 % 10 == -3`！务必写成 **`(x % m + m) % m`**。", "amber"),
        ("3", "非质数乱用费马小定理", "`m` 不是质数时 `a^{m - 2}` 是错的！此时必须改用 **`exgcd`**。", "pink"),
        ("4", "组合数漏判 `m < 0 || m > n`", "直接访问 `invFac[n - m]` 会下标越界 RE！开头先特判 `return 0;`。", "amber"),
        ("5", "矩阵幂初值忘设单位阵 `I`", "把 `res` 清零或未初始化，乘完永远全 0！务必 `res.a[i][i] = 1`。", "violet"),
        ("6", "连乘取模不够勤", "`fac[n] × invFac[m] × invFac[n-m]` 和矩阵累加都必须**每次取模**防爆 `ll`。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=18.5)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.4, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 19, TOTAL, LABEL)


def slide_20_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 总结与课后必刷题单", "一页回顾第 29 讲进阶数论与组合计数")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲五大核心武器", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**`exgcd`**：求解 `ax + by = gcd(a, b)` 与非质数逆元。",
        "**三大逆元**：费马 `qpow`、P3811 线性 `O(n)`、`exgcd`。",
        "**组合数**：小 `n` 杨辉三角；大 `n` 阶乘逆元 `O(1)` 查。",
        "**容斥原理**：奇加偶减 + 二进制子集 `lcm` 剪枝。",
        "**矩阵快速幂**：`struct Mat` + 单位阵 `I`，压进 `O(log n)`。",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 29 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3811", "模意义下的乘法逆元", "线性逆元 `O(n)` 模板"],
            ["P1082", "同余方程", "`exgcd` 最小正整数解"],
            ["P1962", "斐波那契数列", "2 × 2 矩阵快速幂"],
            ["P1939", "数列加速（矩阵）", "3 × 3 矩阵转移构造"],
            ["P2822", "组合数问题", "杨辉三角 + 二维前缀和"],
        ],
        col_widths=[96, 200, 208],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲（全课程收官！第 30 讲）：**上机考试与竞赛实战指南**", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "从模意义除法到 `10^{18}` 级矩阵加速，你的数学工具箱已经可以覆盖 CSP-S / 蓝桥杯省赛高频考点！", tone="mint", size=16.8)
    add_footer(s, 20, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_exgcd_concept,
        slide_04_exgcd_trace,
        slide_05_inv_intro,
        slide_06_inv_three_ways,
        slide_07_p3811_derive,
        slide_08_p3811_code,
        slide_09_exgcd_code,
        slide_10_pascal,
        slide_11_fac_inv_flow,
        slide_12_comb_code,
        slide_13_pie_intuition,
        slide_14_pie_template,
        slide_15_matrix_intro,
        slide_16_matrix_ops,
        slide_17_p1962_code,
        slide_18_matrix_models,
        slide_19_pitfalls,
        slide_20_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
