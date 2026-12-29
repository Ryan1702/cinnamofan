"""生成第 29 讲 PPTX：进阶数论与组合计数（CinnamoFan 天空浅蓝白主题，54 页课堂投影大字版）."""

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

TOTAL = 57
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 29 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "29-进阶数论与组合计数.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 8 个完整 C++17 程序（幻灯片分段展示 + 独立提取 g++-15 编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数之间不空行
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

PIE_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll countDivisible(ll n, const vector<ll> &a)",
    "{",
    "    int k = (int)a.size();",
    "    ll ans = 0;",
    "    for (int mask = 1; mask < (1 << k); mask++)",
    "    {",
    "        ll cur = 1;",
    "        int cnt = 0;",
    "        bool over = false;",
    "        for (int i = 0; i < k; i++)",
    "        {",
    "            if (!((mask >> i) & 1))",
    "                continue;",
    "            cnt++;",
    "            ll g = __gcd(cur, a[i]);",
    "            if (a[i] / g > n / cur)",
    "            {",
    "                over = true;",
    "                break;",
    "            }",
    "            cur = cur / g * a[i];",
    "        }",
    "        if (over)",
    "            continue;",
    "        if (cnt & 1)",
    "            ans += n / cur;",
    "        else",
    "            ans -= n / cur;",
    "    }",
    "    return ans;",
    "}",
    "int main()",
    "{",
    "    ll n;",
    "    int k;",
    "    cin >> n >> k;",
    "    vector<ll> a(k);",
    "    for (int i = 0; i < k; i++)",
    "        cin >> a[i];",
    "    cout << countDivisible(n, a) << '\\n';",
    "    return 0;",
    "}",
]

P1962_CODE = [
    "#include <bits/stdc++.h>",
    "#define MOD 1000000007",
    "using namespace std;",
    "typedef long long ll;",
    "typedef unsigned long long ull;",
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
    "            ll s = 0;",
    "            for (int k = 0; k < 2; k++)",
    "                s = (s + x.a[i][k] * y.a[k][j]) % MOD;",
    "            c.a[i][j] = s;",
    "        }",
    "    return c;",
    "}",
    "Mat mpow(Mat base, ull b)",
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
    "    ull n;",
    "    cin >> n;",
    "    if (n <= 2)",
    "    {",
    "        cout << (n == 0 ? 0 : 1) << '\\n';",
    "        return 0;",
    "    }",
    "    Mat base = {{{1, 1}, {1, 0}}};",
    "    Mat res = mpow(base, n - 2);",
    "    cout << (res.a[0][0] + res.a[0][1]) % MOD << '\\n';",
    "    return 0;",
    "}",
]


# =====================================================================
# 共享视觉辅助函数
# =====================================================================
def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：消除右下空白，大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(
            slide, x + 22, cy + 64, w - 40, h1 - 74, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=6, line_spacing=1.22,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, cause, counter, right, motto, tone="pink"):
    """结构化四栏避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 14, w - 44, num, title, tone=tone, r=18, num_size=17, title_size=22.5)

    band_y = y + 64
    band_h = h - 78
    specs = [
        ("错因", cause, "slate", 268),
        ("反例", counter, "pink", 272),
        ("正确写法", right, "mint", 324),
        ("口诀", motto, "amber", 208),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=10)
        add_rect(slide, cx, band_y, bw, 32, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 18, bw, 14, fill=tn["border"], border=None)
        add_text(
            slide, cx + 8, band_y, bw - 16, 32, label,
            size=17.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 12, band_y + 36, bw - 24, band_h - 42, body,
            size=18, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.28,
            code_color=tn["text"],
        )
        cx += bw + gap


def _draw_mat(slide, x, y, vals, tone="sky", cell_w=64, cell_h=48, gap=6, text_size=20, cell_tones=None):
    """绘制带左右方括号线的二维矩阵（支持单格独立色调）."""
    rows = len(vals)
    cols = len(vals[0])
    total_w = cols * cell_w + (cols - 1) * gap
    total_h = rows * cell_h + (rows - 1) * gap
    tn = T.TONES[tone]
    bc = tn["strong"]
    # 左括号与右括号
    add_rect(slide, x - 11, y - 6, 4, total_h + 12, fill=bc, border=None, radius=2)
    add_rect(slide, x - 11, y - 6, 12, 4, fill=bc, border=None, radius=2)
    add_rect(slide, x - 11, y + total_h + 2, 12, 4, fill=bc, border=None, radius=2)
    add_rect(slide, x + total_w + 7, y - 6, 4, total_h + 12, fill=bc, border=None, radius=2)
    add_rect(slide, x + total_w - 1, y - 6, 12, 4, fill=bc, border=None, radius=2)
    add_rect(slide, x + total_w - 1, y + total_h + 2, 12, 4, fill=bc, border=None, radius=2)
    for r in range(rows):
        for c in range(cols):
            cx = x + c * (cell_w + gap)
            cy = y + r * (cell_h + gap)
            ct = cell_tones.get((r, c), tone) if cell_tones else tone
            ctn = T.TONES[ct]
            add_rect(slide, cx, cy, cell_w, cell_h, fill=ctn["fill"], border=ctn["strong"] if (cell_tones and (r, c) in cell_tones) else ctn["border"], border_w=1.8 if (cell_tones and (r, c) in cell_tones) else 1.3, radius=8)
            add_text(
                slide, cx, cy, cell_w, cell_h, str(vals[r][c]),
                size=text_size, color=ctn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
            )


def _add_alpha_circle(slide, cx, cy, r, fill_hex, border_hex, border_w=2.4, alpha_val=26000):
    """半透明韦恩图圆（PowerPoint 原生 srgbClr alpha）."""
    shp = add_circle(slide, cx, cy, r, fill=fill_hex, border=border_hex, border_w=border_w)
    srgb = shp._element.spPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    if srgb is not None:
        srgb.append(parse_xml(f'<a:alpha {nsdecls("a")} val="{alpha_val}"/>'))
    return shp


def _code_slide_split(prs, page_no, kicker, title, lines, file_title, start_ln, hl_lines, top_spec, bot_spec, code_w=732, size_px=18.0, line_h_px=27.5, bullet_size=19.0):
    """统一的代码拆页模板：左代码框（>= 17.5px）+ 右上下双卡片."""
    s = add_blank_slide(prs)
    add_header(s, kicker, title, kicker_size=18, title_size=38)
    box_h = add_code_box(
        s, 64, 148, code_w, lines,
        title=file_title, hl_lines=hl_lines,
        size_px=size_px, line_h_px=line_h_px,
        head_h=36, pad_y=12, start_ln=start_ln, title_size=15.5,
    )
    rx = 64 + code_w + 22
    rw = 1216 - rx
    _add_dual_cards(s, rx, 148, rw, max(box_h, 496), 16, top_spec, bot_spec, bullet_size=bullet_size)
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
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 115, 272, 40, "CinnamoFan · 第 29 讲", tone="sky", size=17)

    add_text(s, 72, 208, 620, 146, "进阶数论与\n组合计数", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "exgcd · Inverse · Comb · PIE · MatPow", size=20.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 620, 74,
        "学会在模意义下做除法、算百万级组合数，\n再用矩阵快速幂把 `O(n)` 压进 `O(log n)`！",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 542, 164, 42, "exgcd 与逆元", tone="sky", size=17)
    add_chip(s, 250, 542, 164, 42, "组合与容斥", tone="mint", size=17)
    add_chip(s, 428, 542, 164, 42, "矩阵快速幂", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    add_card(s, 732, 124, 484, 486, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 760, 154, 428, 32, "本讲核心公式预览", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 764, 206, 420, 88, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_text(s, 778, 212, 392, 76, "`a · a^{-1} ≡ 1 (mod m)`\n模意义除法 → 乘以乘法逆元", size=18.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_rect(s, 764, 310, 420, 88, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 778, 316, 392, 76, "`C(n, m) = n! · (m!)^{-1} · ((n-m)!)^{-1}`\n`O(n)` 预处理，`O(1)` 查询！", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_rect(s, 764, 414, 420, 102, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 778, 420, 392, 90, "`[F_{n}, F_{n-1}] = [1, 1] · T^{n-2}`\n`n = 10^{18}` 只需 **60 次** 乘法！", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_chip(s, 764, 536, 420, 44, "配套：洛谷 P3811 · 组合模板 · P1962", tone="amber", size=17)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大硬核武器？", kicker_size=18, title_size=38)

    cards = [
        ("01", "裴蜀定理与 exgcd", "掌握 `ax + by = gcd(a, b)` 回代推导，\n会求通解与最小正整数解。", "sky", 64, 152),
        ("02", "乘法逆元全家桶", "费马小定理、`exgcd` 与 P3811 线性递推，\n彻底打通模意义除法三大写法！", "violet", 656, 152),
        ("03", "组合数与容斥原理", "杨辉三角 vs `O(n)` 阶乘逆元预处理；\n韦恩图直觉 + 位运算子集容斥。", "mint", 64, 358),
        ("04", "矩阵乘法与快速幂", "把线性递推装进小矩阵，`O(k^{3} log n)`\n毫秒 AC 洛谷 P1962！", "amber", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 566, 1152, 78,
        "本讲是**模块六（数学进阶）**核心篇，下一讲就是全课程收官《上机考试与竞赛实战指南》！",
        tone="sky", size=21,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 03–12: 裴蜀定理与扩展欧几里得 exgcd
# =====================================================================
def slide_03_gcd_review(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "从欧几里得算法出发：不止算公约数", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 178, 508, "1", "回顾：辗转相除法 `gcd(a, b)`", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 238, 508, 270, [
        "核心等式：`gcd(a, b) = gcd(b, a mod b)`。",
        "递归边界：当 `b = 0` 时直接返回 `a`。",
        "时间复杂度：`O(log(min(a, b)))`，非常快。",
        "局限：它**只返回公约数 `d`**，没告诉我们系数！",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.36)

    add_card(s, 656, 152, 560, 386, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 682, 178, 508, "2", "新问题：能不能顺便算出 `x, y`？", tone="violet", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 238, 508, 270, [
        "目标：求整数 `x, y`，使 `ax + by = gcd(a, b)`。",
        "典型应用 1：解不定方程 `ax + by = c`。",
        "典型应用 2：解同余方程 `ax ≡ 1 (mod m)`。",
        "核心思想：趁递归返回时**一步步回代**算系数！",
    ], size=20.5, bullet_color=T.TONES["violet"]["strong"], space_after=14, line_spacing=1.36)

    add_callout(s, 64, 564, 1152, 80, "示例：已知 `gcd(11, 7) = 1`，扩展欧几里得能直接找出 `11 × 2 + 7 × (-3) = 1`！", tone="mint", size=21)
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_bezout(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "裴蜀定理：什么时候一定有整数解？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 162, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 176, 1088, 36, "裴蜀定理（Bézout's Identity）", size=24, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 96, 222, 1088, 72,
        "对于任意整数 `a, b`（不全为 `0`），**一定存在**整数 `x, y`，使得 **`ax + by = gcd(a, b)`**；\n并且所有 `ax + by` 能凑出来的整数，**恰好都是 `gcd(a, b)` 的倍数**！",
        size=21, color=T.TEXT, line_spacing=1.45,
    )

    add_card(s, 64, 342, 560, 212, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 368, 508, "√", "有整数解的条件", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 424, 508, 118, [
        "方程 `ax + by = c` 中 **`c mod gcd(a, b) = 0`**。",
        "例：`15x + 6y = 9`，`gcd = 3` 整除 `9` → 有解！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 342, 560, 212, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 682, 368, 508, "×", "一定无整数解的条件", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 424, 508, 118, [
        "方程 `ax + by = c` 中 **`c mod gcd(a, b) ≠ 0`**。",
        "例：`15x + 6y = 4`，左边是 3 的倍数，右边不是！",
    ], size=20.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_callout(s, 64, 580, 1152, 68, "特例：当 `a, b` 互质（`gcd(a, b) = 1`）时，`ax + by = 1` 必有整数解——这正是逆元存在的基础！", tone="amber", size=20.5)
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_exgcd_derive_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "exgcd 递归推导 (1/2)：边界与子问题", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 384, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 180, 508, "1", "递归出口：`b = 0`", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 238, 508, 260, [
        "此时 `gcd(a, 0) = a`。",
        "方程化为：**`a · x + 0 · y = a`**。",
        "一眼看出最简特解：**`x = 1, y = 0`**！",
        "返回值 `d = a`（即最大公约数）。",
    ], size=21, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.36)

    add_card(s, 656, 154, 560, 384, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "2", "递归假设：`b > 0`", tone="violet", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 238, 508, 260, [
        "假设下层递归已求出 `(x', y')`，满足：",
        "**`b · x' + (a mod b) · y' = d`**",
        "其中 `d = gcd(b, a mod b) = gcd(a, b)`。",
        "目标：用已知的 `(x', y')` 算出当前 **`(x, y)`**！",
    ], size=20.5, bullet_color=T.TONES["violet"]["strong"], space_after=14, line_spacing=1.36)

    add_callout(s, 64, 566, 1152, 78, "关键桥梁：C++ 中取模满足 **`a mod b = a - floor(a / b) · b`**（`a, b` 为正整数时即 `a / b`）！", tone="sky", size=20.5)
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_exgcd_derive_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "exgcd 递归推导 (2/2)：逐项展开合并", kicker_size=18, title_size=38)

    steps = [
        ("1", "子问题等式", "`b · x' + (a mod b) · y' = d`", "sky", 156),
        ("2", "替换取模", "`b · x' + (a - floor(a / b) · b) · y' = d`", "violet", 252),
        ("3", "分配展开", "`b · x' + a · y' - floor(a / b) · b · y' = d`", "amber", 348),
        ("4", "合并同类项", "`a · y' + b · (x' - floor(a / b) · y') = d`", "mint", 444),
    ]
    for i in range(len(steps) - 1):
        y_top = steps[i][4] + 74
        y_bot = steps[i + 1][4]
        add_arrow(s, 640, y_top, 640, y_bot, color=T.PRIMARY, width_px=2.6)

    for num, label, formula, tone, sy in steps:
        tn = T.TONES[tone]
        add_rect(s, 64, sy, 1152, 74, fill=tn["fill"], border=tn["border"], border_w=1.5, radius=14)
        add_badge_title_row(s, 88, sy + 16, 260, num, label, tone=tone, r=19, num_size=17, title_size=22.5)
        add_text(
            s, 360, sy + 6, 828, 62, formula,
            size=22.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )

    add_callout(
        s, 64, 548, 1152, 92,
        "对比目标方程 **`a · x + b · y = d`**，系数一一对应直接得出：\n**`x = y'`**    ，    **`y = x' - floor(a / b) · y'`**",
        tone="mint", size=21.5,
    )
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_exgcd_swap_trick(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "代码的神来之笔：交换 `(y, x)` 传参", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 180, 508, "A", "直白写法（容易多写两行）", tone="slate", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 90, 240, 508,
        [
            "ll x1, y1;",
            "ll d = exgcd(b, a % b, x1, y1);",
            "x = y1;",
            "y = x1 - (a / b) * y1;",
            "return d;",
        ],
        title="normal.cpp", hl_lines=[3, 4],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_text(s, 90, 466, 508, 56, "优点：完全贴合公式；缺点：需要额外临时变量。", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 154, 560, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "B", "竞赛标准写法（交换引用参数）", tone="mint", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 682, 240, 508,
        [
            "ll d = exgcd(b, a % b, y, x);",
            "y -= a / b * x;",
            "return d;",
        ],
        title="compact.cpp", hl_lines=[1, 2],
        size_px=18.5, line_h_px=36.0, head_h=36, pad_y=14, show_ln=False, title_size=15.5,
    )
    # 图示：传参交换对应关系（先箭头后标签框，位于 compact.cpp 底边 412 之下）
    add_arrow(s, 825, 458, 825, 480, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_arrow(s, 1045, 458, 1045, 480, color=T.TONES["sky"]["strong"], width_px=2.4)
    add_rect(s, 720, 420, 210, 38, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=8)
    add_text(s, 720, 420, 210, 38, "外层 `x` 接收 `y'`", size=17.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 940, 420, 210, 38, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=8)
    add_text(s, 940, 420, 210, 38, "外层 `y` 接收 `x'`", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 688, 482, 496, 46, "于是 `y -= a / b * x` 即 **`x' - floor(a/b) · y'`**！", size=18.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 566, 1152, 78, "提示：`a / b * x` 从左到右计算，即 **`(a / b) · x`**（整数除法），绝不能写成 `a / (b * x)`！", tone="amber", size=20.5)
    add_footer(s, 7, TOTAL, LABEL, size=15)


def slide_08_exgcd_trace_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "手推例 1：`11x + 7y = gcd(11, 7) = 1`", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 368,
        headers=["递归层", "`(a, b)`", "`floor(a / b)`", "下层 `(x', y')`", "回代 `(x, y)`", "验算 `ax + by`"],
        rows=[
            ["第 5 层", "`(1, 0)`", "-", "递归出口", "`(1, 0)`", "`1·1 + 0·0 = 1`"],
            ["第 4 层", "`(3, 1)`", "`3`", "`(1, 0)`", "`x=0, y=1-0=1`", "`3·0 + 1·1 = 1`"],
            ["第 3 层", "`(4, 3)`", "`1`", "`(0, 1)`", "`x=1, y=0-1=-1`", "`4·1 + 3·(-1) = 1`"],
            ["第 2 层", "`(7, 4)`", "`1`", "`(1, -1)`", "`x=-1, y=1+1=2`", "`7·(-1) + 4·2 = 1`"],
            ["第 1 层", "`(11, 7)`", "`1`", "`(-1, 2)`", "`x=2, y=-1-2=-3`", "**`11·2 + 7·(-3) = 1`**"],
        ],
        col_widths=[116, 132, 184, 186, 264, 270],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=[None, "sky", None, "sky", "mint"],
    )

    add_callout(
        s, 64, 548, 1152, 92,
        "阅读顺序：**先自顶向下**做辗转相除到 `(1, 0)`，**再从底向上**逐层套 `x = y', y = x' - floor(a/b) · y'`！\n顺带得到：`11 · 2 ≡ 1 (mod 7)`，所以 `11` 模 `7` 的乘法逆元就是 **`2`**！",
        tone="sky", size=20.5,
    )
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_exgcd_trace_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "手推例 2：`15x + 6y = 3` 与推广到 `c`", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 260,
        headers=["递归层", "`(a, b)`", "`floor(a / b)`", "下层 `(x', y')`", "回代 `(x, y)`", "验算 `ax + by`"],
        rows=[
            ["第 3 层", "`(3, 0)`", "-", "递归出口", "`(1, 0)`", "`3·1 + 0·0 = 3`"],
            ["第 2 层", "`(6, 3)`", "`2`", "`(1, 0)`", "`x=0, y=1-0=1`", "`6·0 + 3·1 = 3`"],
            ["第 1 层", "`(15, 6)`", "`2`", "`(0, 1)`", "`x=1, y=0-2=-2`", "**`15·1 + 6·(-2) = 3`**"],
        ],
        col_widths=[116, 132, 184, 186, 264, 270],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=[None, "sky", "mint"],
    )

    add_card(s, 64, 438, 560, 200, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 460, 508, "√", "推广到 `15x + 6y = 9`", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 90, 512, 508, 114, [
        "`9 mod 3 = 0`，放大 **`9 / 3 = 3`** 倍。",
        "特解：`x = 1 × 3 = 3, y = -2 × 3 = -6`。",
        "验算：`15 × 3 + 6 × (-6) = 45 - 36 = 9`！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.24)

    add_card(s, 656, 438, 560, 200, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 682, 460, 508, "×", "推广到 `15x + 6y = 4`", tone="pink", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 682, 512, 508, 114, [
        "`d = gcd(15, 6) = 3`，而 `4 mod 3 = 1 ≠ 0`。",
        "根据裴蜀定理：**绝对不存在整数解**！",
        "代码里第一步就特判 `if (c % d != 0)`！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=6, line_spacing=1.24)
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_exgcd_general(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 裴蜀定理与 exgcd", "通解公式与最小正整数解怎么求？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 178, 508, "1", "由一组特解 `(x0, y0)` 写通解", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 236, 508, 280, [
        "先设步长：**`s = b / d`**，**`t = a / d`**。",
        "所有整数解都是（`k` 为任意整数）：",
        "**`x = x0 + k · s`**，`y = y0 - k · t`。",
        "原理：一加一减恰好抵消 **`a·s - b·t = 0`**！",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 152, 560, 386, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 682, 178, 508, "2", "把 `x` 拉进最小非负 / 正整数", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 236, 508, 280, [
        "最小非负整数解（落在 `[0, s - 1]`）：",
        "**`xMin = (x0 % s + s) % s`**（`s = |b / d|`）。",
        "若题目要求**最小正整数解**（`≥ 1`）：",
        "用 **`(x0 % s + s - 1) % s + 1`**！",
    ], size=20.5, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(
        s, 64, 566, 1152, 78,
        "例 `15x+6y=9`：特解 `x0=3`, 步长 `s=6/3=2` → 最小非负解 `x=(3%2+2)%2=1`, `y=-1`！",
        tone="mint", size=20.0,
    )
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_exgcd_solve_code_1(prs):
    _code_slide_split(
        prs, 11, "02 · exgcd 完整代码 (1/2)", "解方程 `ax + by = c`：递归函数实现",
        EXGCD_SOLVE_CODE[:15], "exgcd_solve.cpp", 1, [12, 13],
        ("1", "逐行要点解析", [
            "L4 引用 `ll &x, ll &y` 原地回传。",
            "L6–10 出口返回 `a`，特解 `(1, 0)`。",
            "L12 交换 `(y, x)` 传入子问题。",
            "L13 执行 `y = x' - (a/b)·y'`。",
        ], "sky"),
        ("2", "边界与类型提醒", [
            "必须用 **`long long`** 防乘法溢出。",
            "本例假设输入 **`a, b > 0`**。",
            "返回值为最大公约数 `gcd(a, b)`。",
        ], "amber"),
        code_w=730, size_px=18.0, line_h_px=28.0, bullet_size=19.0,
    )


def slide_12_exgcd_solve_code_2(prs):
    _code_slide_split(
        prs, 12, "02 · exgcd 完整代码 (2/2)", "解方程 `ax + by = c`：主函数与测试",
        EXGCD_SOLVE_CODE[15:], "exgcd_solve.cpp", 16, [6, 11, 12, 13],
        ("1", "逐行要点解析", [
            "L21 若 `c % d != 0` 直接无解。",
            "L26 步长 `step = b / d` 防溢出。",
            "L27 把 `x0` 规约到 `[0, step - 1]`。",
            "L28 直接反解匹配的 `y0`。",
        ], "mint"),
        ("2", "三组样例核对", [
            "`11 7 1` → 输出 **`2 -3`**。",
            "`15 6 9` → 输出 **`1 -1`**。",
            "`15 6 4` → 输出 **`No solution`**。",
        ], "violet"),
        code_w=730, size_px=18.0, line_h_px=27.0, bullet_size=19.0,
    )


# =====================================================================
# Slides 13–24: 乘法逆元全家桶（含洛谷 P3811）
# =====================================================================
def slide_13_inv_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 乘法逆元全家桶", "为什么模运算里不能先取模再做除法？", kicker_size=18, title_size=38)

    add_card(s, 64, 158, 560, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 184, 508, "×", "错误直觉：直接拆开取模", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 248, 508, 224, [
        "目标：计算 **`(12 / 3) mod 5`**（正确答案是 `4`）。",
        "若误写成 `(12 mod 5) / (3 mod 5)`：",
        "变成 **`2 / 3 = 0`**（整除舍弃小数）！",
        "结论：模运算支持 `+ - ×`，**不支持直接 `/`！**",
    ], size=20.5, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.34)

    add_card(s, 656, 158, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 184, 508, "√", "正确思路：把除以 `3` 变成乘“倒数”", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 248, 508, 224, [
        "在模 `5` 的世界里找一个整数 `x`，使：",
        "**`3 · x ≡ 1 (mod 5)`** → `x = 2` (`3×2=6`)。",
        "于是 `(12 / 3) mod 5 = (12 × 2) mod 5`。",
        "结果：**`24 mod 5 = 4`**，完全正确！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 548, 1152, 92, "一句话记住：乘法逆元就是**模意义下的倒数**！\n只要 `b` 有逆元 `b^{-1}`，所有 `(a / b) mod m` 都能安全改成 **`(a mod m) · b^{-1} mod m`**！", tone="sky", size=21)
    add_footer(s, 13, TOTAL, LABEL, size=15)


def slide_14_inv_def(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 乘法逆元全家桶", "逆元的严格定义、存在条件与模 7 速查表", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 162, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 176, 1088, 36, "定义与充要条件", size=24, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 96, 220, 1088, 78,
        "若整数 `x` 满足 **`a · x ≡ 1 (mod m)`**（通常取 `0 ≤ x < m`），则称 `x` 是 `a` 模 `m` 的**乘法逆元**，记作 `a^{-1}`。\n**存在充要条件**：**`gcd(a, m) = 1`**（`a` 与 `m` 互质）！",
        size=21, color=T.TEXT, line_spacing=1.45,
    )

    add_card(s, 64, 344, 1152, 206, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 366, 1088, 34, "模 `m = 7`（质数）下 `1..6` 的乘法逆元表：每格都满足 `a · a^{-1} mod 7 = 1`", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 442, ["1", "4", "5", "2", "3", "6"],
        cell_w=132, cell_h=56, gap=22,
        indices=["a = 1", "a = 2", "a = 3", "a = 4", "a = 5", "a = 6"],
        tones=["sky", "mint", "violet", "mint", "violet", "sky"],
        size=24, center_in=(64, 1152), index_size=17,
    )
    add_text(s, 96, 512, 1088, 28, "规律发现：逆元**成对出现**（如 `2 和 4` 互逆，`3 和 5` 互逆），且 `1` 与 `m - 1` 自身互逆！", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 576, 1152, 68, "质数模数 `p` 最省心：除了 `p` 的倍数外，`1 ~ p - 1` 的**每一个数**都保证存在唯一逆元！", tone="amber", size=20.5)
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_inv_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 乘法逆元全家桶", "三种求逆元方法全景对比与选型指南", kicker_size=18, title_size=38)

    add_table(
        s, 64, 162, 1152, 316,
        headers=["方法名称", "模数 `m` 的要求", "时间复杂度", "典型使用场景"],
        rows=[
            ["**费马小定理**", "`m` 必须是**质数**", "单次 `O(log m)`", "单点求逆、求 `invFac[n]`"],
            ["**`exgcd` 扩展欧几里得**", "只需 **`gcd(a, m) = 1`**", "单次 `O(log m)`", "非质数模数、同余方程"],
            ["**线性逆元递推**", "`m` 为质数且 `n < m`", "批量 **`O(n)`**", "洛谷 P3811：求 `1..n` 逆元"],
        ],
        col_widths=[278, 300, 224, 350],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "violet", "mint"],
    )

    add_card(s, 64, 506, 560, 142, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 526, 504, 30, "口诀：单点看质数，批量用线性", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 564, 504, 68, "题面写 `10^{9} + 7` 或 `998244353` → **放心费马**；\n题面给出任意合数 `m` → **无脑上 `exgcd`！**", size=19, color=T.TEXT, line_spacing=1.35)

    add_card(s, 656, 506, 560, 142, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 526, 504, 30, "为什么要学线性递推？", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 684, 564, 504, 68, "若 `n = 3 × 10^{6}` 还调 `n` 次快速幂，\n`O(n log p)` 约 `10^{8}` 次乘法，**直接 TLE！**", size=19, color=T.TEXT, line_spacing=1.35)
    add_footer(s, 15, TOTAL, LABEL, size=15)


def slide_16_fermat_theory(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 求逆元方法 1：费马小定理", "质数模数下，一句 `qpow(a, p - 2)` 秒出逆元", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 178, 1088, 34, "从费马小定理到逆元公式（前提：`p` 为质数且 `p` 不整除 `a`）", size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_arrow(s, 420, 294, 466, 294, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 814, 294, 860, 294, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_flow_node(s, 96, 236, 324, 116, "费马小定理", "`a^{p-1} ≡ 1 (mod p)`", tone="sky", title_size=21, sub_size=19)
    add_flow_node(s, 466, 236, 348, 116, "两边同拆出一个 a", "`a · a^{p-2} ≡ 1 (mod p)`", tone="violet", title_size=21, sub_size=19)
    add_flow_node(s, 860, 236, 324, 116, "对比逆元定义", "`a^{-1} ≡ a^{p-2} (mod p)`", tone="mint", title_size=21, sub_size=19)

    add_card(s, 64, 418, 560, 222, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 444, 508, "√", "数值验算：`a = 3, p = 7`", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 90, 498, 508, 126, [
        "`a^{p-2} = 3^{5} = 243`。",
        "`243 mod 7 = 5`（因 `7 × 34 = 238`）。",
        "回代：`3 × 5 = 15 ≡ 1 (mod 7)`，完全正确！",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_card(s, 656, 418, 560, 222, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 682, 444, 508, "!", "务必记住的禁用红线", tone="pink", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 682, 498, 508, 126, [
        "`p` 是合数（如 `10, 12, 10^{9}`）时**公式失效**！",
        "若 `a mod p = 0`，`a` 没有逆元（返回 `-1`）。",
        "指数 `p - 2` 很大，必须用**快速幂**算！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=8)
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_fermat_code_1(prs):
    _code_slide_split(
        prs, 17, "03 · 求逆元方法 1：代码 (1/2)", "费马小定理：快速幂函数 `qpow`",
        FERMAT_INV_CODE[:16], "fermat_inv.cpp", 1, [7, 10, 11, 12, 13],
        ("1", "逐行要点解析", [
            "`a %= p` 先压小底数防首轮爆 `ll`。",
            "若 `b & 1` 为真则乘进 `res`。",
            "`a` 每次平方，`b` 每次右移 1 位。",
            "循环约 `log_{2}(p)` 次（~30 步）。",
        ], "sky"),
        ("2", "为什么不会溢出？", [
            "`p ≤ 2 × 10^{9}`，取模后 `res, a < p`。",
            "乘积最大 `(p-1)^{2} ≈ 4 × 10^{18}`，",
            "稳稳装进 `long long`！",
        ], "mint"),
        code_w=710, size_px=18.0, line_h_px=27.0, bullet_size=18.8,
    )


def slide_18_fermat_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 求逆元方法 1：代码 (2/2)", "费马小定理：主函数调用与特判", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 690, FERMAT_INV_CODE[16:],
        title="fermat_inv.cpp", hl_lines=[5, 8],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=14, start_ln=17, title_size=15.5,
    )
    add_callout(
        s, 64, 540, 690, 96,
        "提示：常用竞赛大质数 **`10^{9} + 7`** 与 **`998244353`**，\n都可以直接放心调用 `qpow(a, p - 2, p)`！",
        tone="sky", size=19.5,
    )

    _add_dual_cards(
        s, 780, 152, 436, 484, 20,
        ("1", "边界特判不可省", [
            "第 21 行：若 `a % p == 0`，",
            "则 `gcd(a, p) = p ≠ 1`，无逆元！",
            "此时直接输出 `-1`。",
        ], "pink"),
        ("2", "自测样例核对", [
            "输入 `3 7` → 输出 **`5`**。",
            "输入 `14 7` → 输出 **`-1`**。",
            "输入 `2 1000000007` → **`500000004`**。",
        ], "mint"),
        bullet_size=19.0,
    )
    add_footer(s, 18, TOTAL, LABEL, size=15)


def slide_19_exgcd_inv_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 求逆元方法 2：exgcd", "合数模数救星：`m` 不是质数也能求逆元！", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 356, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 182, 508, "×", "反例：强用费马算 `3^{-1} mod 10`", tone="pink", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 90, 246, 508, 224, [
        "`m = 10` **不是质数**（`10 = 2 × 5`）。",
        "费马算出：`3^{8} = 6561 ≡ 1 (mod 10)`。",
        "检验：`3 × 1 = 3 ≠ 1 (mod 10)`！",
        "结果：**彻底算错 WA！**",
    ], size=20.5, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.34)

    add_card(s, 656, 156, 560, 356, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 182, 508, "√", "正解：解同余方程 `3x + 10y = 1`", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 682, 246, 508, 224, [
        "调用 `exgcd(3, 10, x, y)`。",
        "返回 `d = 1`（互质），`x = -3, y = 1`。",
        "负数转正：**`(-3 % 10 + 10) % 10 = 7`**！",
        "检验：`3 × 7 = 21 ≡ 1 (mod 10)`，满分正确！",
    ], size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 544, 1152, 96, "本质等价：`a · x ≡ 1 (mod m)` 就是 **`a · x + m · y = 1`**！\n只要 `exgcd` 返回 **`d = 1`** 就有解；若 **`d ≠ 1`**（如 `a = 4, m = 6`），说明不互质、**逆元不存在**！", tone="violet", size=20.5)
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_exgcd_inv_code_1(prs):
    _code_slide_split(
        prs, 20, "03 · 求逆元方法 2：代码 (1/2)", "exgcd 求通用逆元：`exgcd` 递归核心",
        EXGCD_INV_CODE[:15], "exgcd_inv.cpp", 1, [6, 12, 13],
        ("1", "和前面 `exgcd` 完全一致", [
            "无需改动，直接复用模板！",
            "`a, b` 对应 `a, m`（建议正数）。",
            "返回 `gcd(a, m)` 并填好 `x, y`。",
        ], "violet"),
        ("2", "为什么不会死循环？", [
            "`b` 每次变 `a % b`，严格递减。",
            "最多 **`O(log m)`** 层就撞 `b == 0`。",
        ], "sky"),
        code_w=730, size_px=18.0, line_h_px=28.0, bullet_size=19.2,
    )


def slide_21_exgcd_inv_code_2(prs):
    _code_slide_split(
        prs, 21, "03 · 求逆元方法 2：代码 (2/2)", "exgcd 求通用逆元：判无解与转正",
        EXGCD_INV_CODE[15:], "exgcd_inv.cpp", 16, [5, 6, 9],
        ("1", "两步收尾缺一不可", [
            "L21：`d != 1` 无逆元，输出 `-1`。",
            "L24：负数取模仍为负。",
            "必写 **`(x % m + m) % m`** 转正！",
        ], "pink"),
        ("2", "自测样例（洛谷 P1082）", [
            "`3 10` → **`7`**（`3 × 7 = 21 ≡ 1`）。",
            "`4 6` → **`-1`**（`gcd = 2 ≠ 1`）。",
            "`1 9` → **`1`**。",
        ], "mint"),
        code_w=730, size_px=18.0, line_h_px=29.5, bullet_size=19.2,
    )


def slide_22_p3811_derive(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 方法 3：线性递推（P3811）", "怎么在 `O(n)` 时间内算出 `1..n` 全部逆元？", kicker_size=18, title_size=38)

    add_card(s, 64, 146, 1152, 58, tone="sky", radius=12, accent_left=T.PRIMARY)
    add_text(s, 92, 146, 1096, 58, "题意（洛谷 P3811）：给定 `n ≤ 3 × 10^{6}` 与质数 `p`（`p > n`），输出 `1, 2, ..., n` 模 `p` 的乘法逆元。", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    steps = [
        ("1", "带余除法", "令 `k = floor(p / i)`，`r = p mod i`（`r < i`），有 **`k · i + r = p`**", "sky", 224),
        ("2", "模 p 同余", "`k · i + r ≡ 0 (mod p)`", "violet", 316),
        ("3", "同乘逆元", "两边同乘 `i^{-1} · r^{-1}`，得 **`k · r^{-1} + i^{-1} ≡ 0 (mod p)`**", "amber", 408),
        ("4", "移项转正", "`i^{-1} ≡ -k · r^{-1} ≡` **`(p - floor(p / i)) · inv_{p mod i} (mod p)`**", "mint", 500),
    ]
    for i in range(len(steps) - 1):
        add_arrow(s, 640, steps[i][4] + 70, 640, steps[i + 1][4], color=T.PRIMARY, width_px=2.5)
    for num, label, formula, tone, sy in steps:
        tn = T.TONES[tone]
        add_rect(s, 64, sy, 1152, 70, fill=tn["fill"], border=tn["border"], border_w=1.4, radius=14)
        add_badge_title_row(s, 88, sy + 14, 210, num, label, tone=tone, r=18, num_size=17, title_size=22)
        add_text(s, 304, sy + 4, 884, 62, formula, size=20.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 588, 1152, 62, "递推合法性：因为余数 **`r = p mod i < i`**，算 `inv[i]` 时 **`inv[p % i]` 早已算好！** 初值 `inv[1] = 1`！", tone="mint", size=20.5)
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_p3811_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 方法 3：线性递推（P3811）", "手推验证：`n = 6, p = 13` 的逆元数组", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 198, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 174, 1088, 30, "递推数组 `inv[1..6]`（模 `13`）", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 248, ["1", "7", "9", "10", "8", "11"],
        cell_w=134, cell_h=58, gap=22,
        indices=["i = 1", "i = 2", "i = 3", "i = 4", "i = 5", "i = 6"],
        tones=["sky", "mint", "sky", "mint", "sky", "mint"],
        size=24, center_in=(64, 1152), index_size=17,
    )

    add_table(
        s, 64, 372, 1152, 266,
        headers=["`i`", "`p / i`", "`p mod i`", "代入 `(p - p/i) · inv[p mod i] mod p`", "验算 `i · inv[i] mod 13`"],
        rows=[
            ["`2`", "`6`", "`1`", "`(13 - 6) · inv[1] mod 13 = 7`", "`2 × 7 = 14 ≡ 1`"],
            ["`3`", "`4`", "`1`", "`(13 - 4) · inv[1] mod 13 = 9`", "`3 × 9 = 27 ≡ 1`"],
            ["`4`", "`3`", "`1`", "`(13 - 3) · inv[1] mod 13 = 10`", "`4 × 10 = 40 ≡ 1`"],
            ["`5`", "`2`", "`3`", "`(13 - 2) · inv[3] mod 13 = 99 mod 13 = 8`", "`5 × 8 = 40 ≡ 1`"],
            ["`6`", "`2`", "`1`", "`(13 - 2) · inv[1] mod 13 = 11`", "`6 × 11 = 66 ≡ 1`"],
        ],
        col_widths=[96, 112, 128, 526, 290],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=[None, "sky", None, "mint", None],
    )
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_p3811_code_1(prs):
    _code_slide_split(
        prs, 24, "04 · P3811 完整代码 (1/2)", "洛谷 P3811：数组定义与线性递推",
        P3811_CODE[:13], "p3811_linear_inv.cpp", 1, [5, 11, 12, 13],
        ("1", "逐行要点解析", [
            "`inv[]` 开 `ll`，空间约 `24 MB`。",
            "L10 用 `scanf` 高速读入 `n, p`。",
            "L11 初值 `inv[1] = 1` 不可漏！",
            "L13 用 `p - p / i` 防负数。",
        ], "sky"),
        ("2", "为什么必须开 `long long`？", [
            "`p ≈ 2 × 10^{9}` 时乘积达 **`p^{2}`**。",
            "高达 **`4 × 10^{18}`**，远超 `int`！",
            "若开 `int` 必乘法溢出 WA。",
        ], "pink"),
        code_w=732, size_px=17.8, line_h_px=29.0, bullet_size=19.0,
    )


def slide_25_p3811_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · P3811 完整代码 (2/2)", "洛谷 P3811：高速输出防 TLE 与样例", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 690, P3811_CODE[13:],
        title="p3811_linear_inv.cpp", hl_lines=[2],
        size_px=19.0, line_h_px=34.0, head_h=36, pad_y=16, start_ln=14, title_size=15.5,
    )

    _add_dual_cards(
        s, 780, 154, 436, 488, 18,
        ("1", "300 万行输出防 TLE", [
            "`n = 3 × 10^{6}` 行输出极大！",
            "推荐 **`printf(\"%lld\\n\", ...)`**。",
            "`cout` 务必关同步 + **`'\\n'`**！",
            "严禁 `endl`（必 TLE）。",
        ], "pink"),
        ("2", "复杂度与官方样例", [
            "时间 **`O(n)`** · 空间 **`O(n)`**。",
            "输入：`10 13`",
            "输出：`1 7 9 10 8 11 2 5 3 4`",
            "注：若未保证 `n < p` 需防零除。",
        ], "mint"),
        bullet_size=18.5,
    )

    add_callout(
        s, 64, 404, 690, 214,
        "思考：为什么不逐个用 `qpow(i, p - 2)`？\n\n`n = 3 × 10^{6}` 时 `qpow` 要跑约 **`9 × 10^{7}` 次** 乘法，极易超时；\n而线性递推每轮仅 1 除 1 乘 2 模，实测提速 **15 ~ 20 倍！**",
        tone="sky", size=19.5, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 25, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 26–34: 组合数 C(n, m) 两种求法
# =====================================================================
def slide_26_comb_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数 C(n, m)", "组合数定义、常用性质与边界约定", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 134, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 168, 1088, 106,
        "从 `n` 个不同元素中**无序选出 `m` 个**的方案数，记作 **`C(n, m)`**：\n**`C(n, m) = n! / (m! · (n - m)!)`**（其中 `0! = 1`）",
        size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45,
    )

    cards = [
        ("01", "对称性", "`C(n, m) = C(n, n - m)`\n选 `m` 个留下 ≡ 挑 `n - m` 个丢掉。", "sky", 64, 316),
        ("02", "边界与越界", "`C(n, 0) = C(n, n) = 1`\n当 **`m < 0` 或 `m > n`** 时返回 **`0`**！", "pink", 656, 316),
        ("03", "Pascal 恒等式", "`C(n, m) = C(n-1, m-1) + C(n-1, m)`\n第 `n` 个元素“选”或“不选”分类相加。", "mint", 64, 488),
        ("04", "常见算例", "`C(5, 2) = 10` · `C(6, 3) = 20`\n`C(10, 3) = 120` · `2^{n}` = 行之和。", "amber", 656, 488),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 152, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, y + 18, 512, num, title, tone=tone, r=18, num_size=17, title_size=22.5)
        add_text(s, x + 76, y + 70, 458, 70, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.34)
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_pascal_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数求法 1：杨辉三角", "小规模 `n ≤ 2000`：纯加法递推，模数可非质数！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 616, 486, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 174, 568, 32, "第 `n` 行第 `m` 列 = `C(n, m)`（从 `0` 开始编号）", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    rows_data = [
        ["1"],
        ["1", "1"],
        ["1", "2", "1"],
        ["1", "3", "3", "1"],
        ["1", "4", "6", "4", "1"],
        ["1", "5", "10", "10", "5", "1"],
    ]
    cw, ch, gap = 64, 46, 14
    card_cx_start, card_w = 64, 616
    for r in range(len(rows_data) - 1):
        nc, nn = len(rows_data[r]), len(rows_data[r + 1])
        x0c = card_cx_start + (card_w - (nc * cw + (nc - 1) * gap)) / 2
        x0n = card_cx_start + (card_w - (nn * cw + (nn - 1) * gap)) / 2
        yc = 224 + r * 66
        yn = 224 + (r + 1) * 66
        for c in range(nc):
            px1 = x0c + c * (cw + gap) + cw / 2
            py1 = yc + ch
            col_l = T.TONES["mint"]["strong"] if (r == 4 and c == 2) else T.CARD_BORDER
            col_r = T.TONES["mint"]["strong"] if (r == 4 and c == 1) else T.CARD_BORDER
            add_line(s, px1, py1, x0n + c * (cw + gap) + cw / 2, yn, color=col_l, width_px=2.6 if (r == 4 and c == 2) else 1.5)
            add_line(s, px1, py1, x0n + (c + 1) * (cw + gap) + cw / 2, yn, color=col_r, width_px=2.6 if (r == 4 and c == 1) else 1.5)
    for r, row in enumerate(rows_data):
        nc = len(row)
        x0 = card_cx_start + (card_w - (nc * cw + (nc - 1) * gap)) / 2
        ry = 224 + r * 66
        add_text(s, 80, ry, 58, ch, f"n={r}", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        for c, val in enumerate(row):
            cx = x0 + c * (cw + gap)
            is_tgt = (r == 5 and c == 2)
            is_src = (r == 4 and c in (1, 2))
            tone = "mint" if is_tgt else ("sky" if is_src else "white")
            add_rect(s, cx, ry, cw, ch, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"] if (is_tgt or is_src) else T.CARD_BORDER, border_w=2.0 if (is_tgt or is_src) else 1.3, radius=9)
            add_text(s, cx, ry, cw, ch, val, size=20, color=T.TONES[tone]["text"] if (is_tgt or is_src) else T.TEXT, bold=(is_tgt or is_src), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 88, 602, 568, 28, "**`C(5, 2) = C(4, 1) + C(4, 2) = 4 + 6 = 10`**", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    _add_dual_cards(
        s, 706, 152, 510, 486, 20,
        ("1", "最大优势：不挑模数", [
            "全程只有**加法**，根本不用求逆元！",
            "`mod` 是质数、合数、甚至 `1` 都成立。",
            "经典搭配：洛谷 P2822（杨辉三角 + 前缀和）。",
        ], "mint"),
        ("2", "边界与空间限制", [
            "时间与空间均为 **`O(n^{2})`**。",
            "`n = 2000`：`2000^{2} × 8B ≈ 32 MB`，稳过。",
            "`n = 10^{5}` 直接 MLE → 必须换**阶乘逆元**！",
            "注意 `C[i][0] = 1 % mod` 防止 `mod = 1`。",
        ], "amber"),
        bullet_size=19.2,
    )
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_pascal_code_1(prs):
    _code_slide_split(
        prs, 28, "05 · 组合数求法 1：代码 (1/2)", "杨辉三角预处理 `C(n, m)`：初始化函数",
        PASCAL_CODE[:14], "pascal_comb.cpp", 1, [10, 11, 12],
        ("1", "逐行要点解析", [
            "L5 开 `Maxn + 5` 留足余量。",
            "L10 `1 % mod` 兼容 `mod = 1`。",
            "L11–12 用到 `C[i-1][i] = 0`。",
        ], "sky"),
        ("2", "时间与空间提醒", [
            "双层循环共 `n(n+1)/2` 步。",
            "L12 每次相加都 `% mod` 防溢出。",
        ], "mint"),
        code_w=756, size_px=17.5, line_h_px=29.0, bullet_size=18.8,
    )


def slide_29_pascal_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数求法 1：代码 (2/2)", "杨辉三角预处理 `C(n, m)`：查询主函数", kicker_size=18, title_size=38)
    box_h = add_code_box(
        s, 64, 146, 710, PASCAL_CODE[14:],
        title="pascal_comb.cpp", hl_lines=[6, 11, 12, 14],
        size_px=17.5, line_h_px=26.5,
        head_h=36, pad_y=10, start_ln=15, title_size=15.5,
    )
    _add_dual_cards(
        s, 796, 146, 420, max(box_h, 496), 16,
        ("1", "逐行要点解析", [
            "L19 读入 `n, mod, q`（`mod` 可合数）。",
            "L20 预处理一次 `init(n, mod)`。",
            "L25–26 `b < 0 || b > a` 返回 `0`。",
        ], "sky"),
        ("2", "自测样例核对", [
            "`n=5, mod=100, q=2`：",
            "查询 `(5, 2)` → **`10`**。",
            "查询 `(4, 5)` → **`0`**（越界拦截）。",
        ], "amber"),
        bullet_size=18.8,
    )
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_fac_inv_overview(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数求法 2：阶乘逆元", "百万级 `C(n, m) mod P`：只做 **1 次** 快速幂！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 232, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 174, 1088, 34, "转化公式：`C(n, m) ≡ fac[n] · invFac[m] · invFac[n - m] (mod P)`（`P` 为大质数）", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_arrow(s, 314, 294, 360, 294, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 616, 294, 662, 294, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 918, 294, 964, 294, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_flow_node(s, 90, 232, 224, 124, "1. 正推阶乘", "`fac[i]=fac[i-1]·i`", tone="sky", title_size=20, sub_size=16.5)
    add_flow_node(s, 360, 232, 256, 124, "2. 1 次快速幂", "`invFac[N]=qpow(...)`", tone="violet", title_size=20, sub_size=16.5)
    add_flow_node(s, 662, 232, 256, 124, "3. 倒推逆元", "`invFac[i]·i`", tone="amber", title_size=20, sub_size=16.5)
    add_flow_node(s, 964, 232, 226, 124, "4. O(1) 查询", "三数连乘取模", tone="mint", title_size=20, sub_size=16.5)

    add_table(
        s, 64, 412, 1152, 230,
        headers=["方案", "预处理复杂度", "单次查询", "支持最大 `n`", "模数要求"],
        rows=[
            ["杨辉三角递推", "`O(n^{2})`", "`O(1)`", "`n ≤ 2000 ~ 5000`", "任意模数"],
            ["每次现算快速幂", "`O(n)`", "`O(log P)`", "查询少时可用", "质数 `P`"],
            ["**阶乘 + 倒推逆元**", "**`O(n + log P)`**", "**`O(1)`**", "**`n ≤ 10^{6} ~ 10^{7}`**", "质数 `P > n`"],
        ],
        col_widths=[250, 230, 172, 290, 210],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=[None, "amber", "mint"],
    )
    add_footer(s, 30, TOTAL, LABEL, size=15)


def slide_31_fac_inv_proof(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数求法 2：阶乘逆元", "倒推公式证明与连乘防溢出细节", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 180, 508, "1", "为什么倒推只需乘一个 `i`？", tone="sky", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 90, 240, 508, 270, [
        "目标：从 `(i!)^{-1}` 算出 `((i - 1)!)^{-1}`。",
        "因为 **`i! = (i - 1)! · i`**，两边取逆元后同乘 `i`：",
        "**`invFac[i - 1] = invFac[i] · i mod P`**！",
        "倒推到 `i = 1` 时，顺手得到 **`invFac[0] = 1`**！",
    ], size=20.2, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.34)

    add_card(s, 656, 154, 560, 386, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "2", "防爆 `long long` 与越界检查", tone="pink", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 682, 240, 508, 270, [
        "三个 `10^{9}` 的数连乘可达 **`10^{27}`**，远超 `ll`！",
        "必须**每乘一次就 `% MOD`**：\n`fac[n] * invFac[m] % MOD * invFac[n-m] % MOD`。",
        "查询开头必写：`if (m < 0 || m > n) return 0;`！",
    ], size=20.2, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 566, 1152, 78, "小技巧：若 `fac[0] = 1` 且 `maxN = 0`，`qpow(1, P - 2) = 1`，倒推循环不执行，程序同样安全无错！", tone="mint", size=20.5)
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_comb_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 组合数模板 (1/3)", "百万级组合数：全局定义与快速幂 `qpow`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 548, COMB_CODE[:6],
        title="comb_head.cpp", hl_lines=[3, 6],
        size_px=17.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    add_card(s, 64, 412, 548, 224, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 88, 436, 500, "1", "空间与模数检查", tone="violet", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 88, 488, 500, 134, [
        "`MOD = 10^{9} + 7` 为质数，满足费马前提。",
        "`Maxn = 10^{6}` 时两个 `ll` 数组约 **`16 MB`**。",
        "`qpow` 仅在预处理 `invFac[N]` 时调 **1 次**！",
    ], size=19.2, bullet_color=T.TONES["violet"]["strong"], space_after=8, line_spacing=1.28)

    add_code_box(
        s, 636, 152, 580, COMB_CODE[6:19],
        title="comb_qpow.cpp", hl_lines=[7, 8, 9],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=7, title_size=15.5,
    )
    add_callout(s, 636, 594, 580, 46, "时间：`O(log MOD)`，约 30 次循环！", tone="sky", size=18.5)
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_33_comb_code_2(prs):
    _code_slide_split(
        prs, 33, "05 · 组合数模板 (2/3)", "百万级组合数：线性预处理与 O(1) 查询",
        COMB_CODE[19:34], "comb_fac_inv.cpp", 20, [6, 8, 12, 14],
        ("1", "核心亮点（L25–27）", [
            "L22–24 正推 `fac[]` (`fac[0]=1`)。",
            "L25 仅 1 次 `qpow(fac[n], P-2)`。",
            "L26–27 倒推 `invFac[0]`，`O(n)`！",
        ], "mint"),
        ("2", "查询防错（L31–33）", [
            "先判 **`m < 0 || m > n`** 返回 `0`！",
            "两次 `% MOD` 隔开乘法防溢出。",
        ], "pink"),
        code_w=742, size_px=17.5, line_h_px=28.0, bullet_size=18.8,
    )


def slide_34_comb_code_3(prs):
    _code_slide_split(
        prs, 34, "05 · 组合数模板 (3/3)", "百万级组合数：多组离线预处理与样例",
        COMB_CODE[34:], "comb_fac_inv.cpp", 35, [9, 11, 13],
        ("1", "逐行要点解析", [
            "先读所有询问，记录最大 `maxN`。",
            "只调一次 `init(maxN)`，不重复算！",
            "随后循环 `O(1)` 逐条回答询问。",
        ], "sky"),
        ("2", "自测样例核对", [
            "`C(5, 2) = 10` · `C(10, 3) = 120`。",
            "`C(100, 50) mod (10^{9}+7) = 538992043`。",
            "`C(5, 6) = 0` · `C(0, 0) = 1`（边界全过）。",
        ], "mint"),
        code_w=726, size_px=18.0, line_h_px=29.0, bullet_size=19.0,
    )


# =====================================================================
# Slides 35–42: 容斥原理与位运算子集枚举
# =====================================================================
def slide_35_pie_two_sets(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 容斥原理", "二集合容斥：多算的重叠部分减一次！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 30, "二集合韦恩图（重叠区域 `A ∩ B`）", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    _add_alpha_circle(s, 276, 356, 126, "#4A90E2", T.PRIMARY, border_w=2.4, alpha_val=24000)
    _add_alpha_circle(s, 412, 356, 126, "#E86CA0", T.TONES["pink"]["strong"], border_w=2.4, alpha_val=24000)

    add_text(s, 172, 260, 100, 30, "集合 A", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 416, 260, 100, 30, "集合 B", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 186, 326, 86, 62, "只算\n1 次", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18)
    add_text(s, 418, 326, 86, 62, "只算\n1 次", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18)
    add_text(s, 294, 330, 100, 54, "`A ∩ B`\n被算 2 次", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
    add_text(s, 104, 508, 480, 34, "减掉 1 次 `|A ∩ B|`，每块恰好计 **1 次**！", size=19.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    _add_dual_cards(
        s, 656, 154, 560, 412, 20,
        ("1", "二集合公式", [
            "**`|A ∪ B| = |A| + |B| - |A ∩ B|`**",
            "核心直觉：先粗略全部相加，再把**重复算的减掉**。",
            "补集视角：都不满足 = 总数 - `|A ∪ B|`。",
        ], "sky"),
        ("2", "生活小例子", [
            "班里学 C++ 的 28 人，学 Python 的 19 人，",
            "两门都学的 7 人，至少学一门有多少人？",
            "答：`28 + 19 - 7 =` **`40` 人**！",
        ], "mint"),
        bullet_size=19.8,
    )

    add_callout(s, 64, 586, 1152, 62, "拓展思考：如果是 3 个集合呢？减去两两重叠后，**中间三重交集又被减光了**，必须再加回来！", tone="amber", size=20.5)
    add_footer(s, 35, TOTAL, LABEL, size=15)


def slide_36_pie_three_sets(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 容斥原理", "三集合容斥与韦恩图：奇加偶减刚刚好！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 540, 418, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 88, 174, 492, 30, "三集合重叠区域计次追踪", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    _add_alpha_circle(s, 276, 332, 106, "#4A90E2", T.PRIMARY, border_w=2.4, alpha_val=23000)
    _add_alpha_circle(s, 392, 332, 106, "#E86CA0", T.TONES["pink"]["strong"], border_w=2.4, alpha_val=23000)
    _add_alpha_circle(s, 334, 422, 106, "#10B981", T.TONES["mint"]["strong"], border_w=2.4, alpha_val=23000)

    add_text(s, 138, 218, 64, 28, "A", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 466, 218, 64, 28, "B", size=22, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 302, 530, 64, 30, "C", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 200, 310, 62, 30, "1", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 406, 310, 62, 30, "1", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 303, 468, 62, 30, "1", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 303, 284, 62, 28, "2-1", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 240, 390, 62, 28, "2-1", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 366, 390, 62, 28, "2-1", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 284, 344, 100, 44, "3-3+1\n= 1", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.12)

    _add_dual_cards(
        s, 636, 152, 580, 418, 20,
        ("1", "三集合标准公式", [
            "`|A ∪ B ∪ C| = |A| + |B| + |C|`",
            "`- |A ∩ B| - |A ∩ C| - |B ∩ C|`",
            "`+ |A ∩ B ∩ C|`",
        ], "sky"),
        ("2", "每块区域都被精确算了 1 次", [
            "独有块（属于 1 个集合）：`1 = 1`。",
            "两两块（属于 2 个集合）：`2 - 1 = 1`。",
            "中心块（属于 3 个集合）：`3 - 3 + 1 = 1`！",
        ], "mint"),
        bullet_size=19.8,
    )

    add_callout(s, 64, 588, 1152, 60, "万能口诀：**选奇数个集合就 `+`，选偶数个集合就 `-`！**（`k` 个集合共有 `2^{k} - 1` 项！）", tone="violet", size=20.5)
    add_footer(s, 36, TOTAL, LABEL, size=15)


def slide_37_pie_example(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 容斥原理", "手算例题：1 ~ 100 中被 2 或 3 或 5 整除的数", kicker_size=18, title_size=38)

    add_table(
        s, 64, 154, 1152, 336,
        headers=["选出子集", "个数 `cnt`", "最小公倍数 `lcm`", "`floor(100 / lcm)`", "容斥贡献"],
        rows=[
            ["`{2}`, `{3}`, `{5}`", "1（奇数）", "`2`, `3`, `5`", "`50`, `33`, `20`", "**`+103`**"],
            ["`{2, 3}`", "2（偶数）", "`6`", "`16`", "`-16`"],
            ["`{2, 5}`", "2（偶数）", "`10`", "`10`", "`-10`"],
            ["`{3, 5}`", "2（偶数）", "`15`", "`6`", "`-6`"],
            ["`{2, 3, 5}`", "3（奇数）", "`30`", "`3`", "**`+3`**"],
        ],
        col_widths=[250, 178, 224, 260, 240],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["sky", "pink", "pink", "pink", "mint"],
    )

    add_callout(
        s, 64, 520, 1152, 118,
        "汇总计算：`103 - (16 + 10 + 6) + 3 = 103 - 32 + 3 =` **`74` 个！**\n顺带收获：1 ~ 100 中与 `30` 互质（不被 2、3、5 任一整除）的数有 `100 - 74 =` **`26` 个！**",
        tone="mint", size=21.5,
    )
    add_footer(s, 37, TOTAL, LABEL, size=15)


def slide_38_pie_bitmask(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 容斥原理", "推广到 `k` 个集合：用二进制 `mask` 枚举子集", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 504, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 178, 456, "1", "位运算映射规则", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 88, 238, 456, 286, [
        "用整数 `mask` 从 **`1`** 枚举到 **`(1 << k) - 1`**。",
        "第 `i` 位为 `1`（`(mask >> i) & 1`）表示选中 `a[i]`。",
        "统计选中个数 `cnt`：",
        "`cnt` 为**奇数** → **`ans += n / lcm`**。",
        "`cnt` 为**偶数** → **`ans -= n / lcm`**。",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.32)

    add_table(
        s, 594, 152, 622, 396,
        headers=["`mask`", "选中集合", "`cnt`", "符号"],
        rows=[
            ["`001` (1)", "`{a[0]}`", "1", "**`+`**"],
            ["`010` (2)", "`{a[1]}`", "1", "**`+`**"],
            ["`011` (3)", "`{a[0], a[1]}`", "2", "**`-`**"],
            ["`101` (5)", "`{a[0], a[2]}`", "2", "**`-`**"],
            ["`111` (7)", "`{a[0], a[1], a[2]}`", "3", "**`+`**"],
        ],
        col_widths=[146, 250, 108, 118],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["mint", "mint", "pink", "pink", "mint"],
    )

    add_callout(s, 64, 574, 1152, 70, "时间复杂度：`O(k · 2^{k})`！因此位运算容斥通常适合 **`k ≤ 20`** 的题目（如分解质因数后不同质因子极少）！", tone="sky", size=20.5)
    add_footer(s, 38, TOTAL, LABEL, size=15)


def slide_39_pie_lcm_safe(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 容斥原理", "写容斥必过的生死关：`lcm` 溢出与早停", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 360, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 180, 508, "×", "危险写法：先乘后判溢出", tone="pink", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 90, 238, 508,
        [
            "cur = cur * a[i] / __gcd(cur, a[i]);",
            "if (cur > n) break;",
        ],
        title="danger.cpp", hl_lines=[1],
        size_px=17.5, line_h_px=34.0, head_h=36, pad_y=14, show_ln=False, title_size=15.5,
    )
    add_text(s, 90, 372, 508, 120, "灾难场景：`cur = 10^{12}, a[i] = 10^{12}`，\n`cur * a[i] = 10^{24}` **当场爆掉 `ll` 变负数**，\n后面的 `if (cur > n)` 根本拦不住！", size=19.5, color=T.TONES["pink"]["text"], line_spacing=1.38)

    add_card(s, 656, 154, 560, 360, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "√", "满分写法：先除 + 乘法前不等式拦截", tone="mint", r=19, num_size=17, title_size=22.5)
    add_code_box(
        s, 682, 238, 508,
        [
            "ll g = __gcd(cur, a[i]);",
            "if (a[i] / g > n / cur)",
            "{",
            "    over = true;",
            "    break;",
            "}",
            "cur = cur / g * a[i];",
        ],
        title="safe_lcm.cpp", hl_lines=[2, 7],
        size_px=17.5, line_h_px=27.5, head_h=36, pad_y=10, show_ln=False, title_size=15.5,
    )

    add_callout(s, 64, 544, 1152, 96, "数学保证：不等式 **`cur · (a[i] / g) > n`** 与 **`a[i] / g > n / cur`** 完全等价（均为正整数），\n并且用 `over = true` 代替 `cur = n + 1`，连 `n = LLONG_MAX` 都零溢出风险！", tone="sky", size=20.5)
    add_footer(s, 39, TOTAL, LABEL, size=15)


def slide_40_pie_code_1(prs):
    _code_slide_split(
        prs, 40, "06 · 容斥代码模板 (1/3)", "子集容斥：头文件与子集枚举开始",
        PIE_CODE[:16], "pie_divisible.cpp", 1, [8, 12, 15],
        ("1", "逐行要点解析", [
            "第 8 行 `mask` 遍历 `1 .. 2^{k}-1`。",
            "第 10–12 行：每次重置 `cur = 1, cnt = 0`。",
            "第 15 行跳过未选中的位；第 17 行计 `cnt++`。",
        ], "sky"),
        ("2", "为什么要重置 `over`？", [
            "`over = false` 须放在 `mask` 循环内！",
            "每个子集独立计算，互不干扰。",
        ], "amber"),
        code_w=732, size_px=17.5, line_h_px=27.0, bullet_size=18.8,
    )


def slide_41_pie_code_2(prs):
    _code_slide_split(
        prs, 41, "06 · 容斥代码模板 (2/3)", "子集容斥：`lcm` 防溢出早停与奇加偶减",
        PIE_CODE[16:32], "pie_divisible.cpp", 17, [3, 8, 12, 14],
        ("1", "逐行要点解析", [
            "L18–23 超 `n` 置 `over` 早停。",
            "L24 执行 `cur = cur / g * a[i]`。",
            "L26–27 `over` 跳过该子集。",
            "L28–31 `cnt & 1` 奇加偶减！",
        ], "mint"),
        ("2", "为什么不能漏掉 `__gcd`？", [
            "输入的 `a[i]` **未必都是质数**！",
            "如 `a = {4, 6}`：`lcm = 12`，",
            "直接相乘会错算成 `24`！",
        ], "pink"),
        code_w=710, size_px=18.0, line_h_px=27.0, bullet_size=18.8,
    )


def slide_42_pie_code_3(prs):
    _code_slide_split(
        prs, 42, "06 · 容斥代码模板 (3/3)", "子集容斥：返回值与主函数自测样例",
        PIE_CODE[32:], "pie_divisible.cpp", 33, [1, 11],
        ("1", "逐行要点解析", [
            "L33 返回最终答案 `ans`。",
            "L39–42 读入 `n, k` 与数组 `a`。",
            "L43 调用 `countDivisible(n, a)`。",
        ], "sky"),
        ("2", "三组自测样例核对", [
            "`n=100, a={2, 3, 5}` → **`74`**。",
            "`n=30, a={4, 6}` → **`10`** (`7+5-2`)。",
            "`n=10^{18}, a={10^{10}, 10^{10}+1}` → 零溢出！",
        ], "violet"),
        code_w=710, size_px=18.0, line_h_px=29.5, bullet_size=19.0,
    )


# =====================================================================
# Slides 43–53: 矩阵乘法与矩阵快速幂（洛谷 P1962）
# =====================================================================
def slide_43_mat_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 矩阵乘法与快速幂", "当 `n ≤ 2^{63}`：普通递推直接超时！", kicker_size=18, title_size=38)

    add_card(s, 64, 158, 560, 352, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 184, 508, "1", "暴力循环 `O(n)` 的绝境", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 246, 508, 224, [
        "洛谷 P1962：求第 `n` 项斐波那契 `mod (10^{9}+7)`。",
        "数据范围：**`n < 2^{63}`**（约 `9 × 10^{18}`）！",
        "每秒算 `10^{8}` 次循环，要跑 **约 3000 年**！",
        "提示：必须找到 **`O(log n)`** 的跳跃方式！",
    ], size=20.2, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.34)

    add_card(s, 656, 158, 560, 352, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 184, 508, "2", "矩阵快速幂 `O(k^{3} log n)`", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 246, 508, 224, [
        "把一次线性递推改写成**乘一次小矩阵 `T`**。",
        "做 `n - 2` 次递推 = 乘上 **`T^{n - 2}`**！",
        "用二进制快速幂：`log_{2}(2^{63}) =` **63 步**！",
        "2 × 2 矩阵每次仅 8 次乘法 → **0.001 秒 AC！**",
    ], size=20.2, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 542, 1152, 96, "回顾普通快速幂：只要某种运算满足**结合律**，就能从 `O(n)` 加速到 `O(log n)`！\n整数乘法满足结合律，**矩阵乘法也满足结合律！**", tone="sky", size=21)
    add_footer(s, 43, TOTAL, LABEL, size=15)


def slide_44_mat_mul_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 矩阵乘法与快速幂", "矩阵乘法规则：左行 × 右列，对应相乘求和", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 316, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 32, "高亮演示如何算出结果矩阵 `C` 的 **第 0 行第 1 列**（`C_{0,1}`）", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    _draw_mat(s, 148, 244, [["1", "2"], ["3", "4"]], tone="white", cell_w=76, cell_h=60, gap=8, text_size=23, cell_tones={(0, 0): "sky", (0, 1): "sky"})
    add_text(s, 336, 286, 46, 44, "×", size=30, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 412, 244, [["5", "6"], ["7", "8"]], tone="white", cell_w=76, cell_h=60, gap=8, text_size=23, cell_tones={(0, 1): "amber", (1, 1): "amber"})
    add_text(s, 600, 286, 46, 44, "=", size=30, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 676, 244, [["19", "22"], ["43", "50"]], tone="white", cell_w=76, cell_h=60, gap=8, text_size=23, cell_tones={(0, 1): "mint"})

    add_rect(s, 876, 232, 312, 150, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=14)
    add_text(s, 892, 246, 280, 122, "左取 **第 0 行**：`[1, 2]`\n右取 **第 1 列**：`[6, 8]`\n`C_{0,1} = 1×6 + 2×8`\n`= 6 + 16 =` **`22`**", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_text(s, 96, 412, 1088, 36, "通用定义（`A` 为 `n × m`，`B` 为 `m × p`）：`C_{i,j} = ∑ A_{i,k} · B_{k,j}`（`k = 0 .. m - 1`）", size=20.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 498, 1152, 140, "验证其余 3 格：\n• `C_{0,0} = 1×5 + 2×7 = 19`     • `C_{1,0} = 3×5 + 4×7 = 43`     • `C_{1,1} = 3×6 + 4×8 = 50`\n写代码时三层循环：`for i` → `for j` → `for k`，**每累加一项立刻 `% MOD`！**", tone="sky", size=20.5)
    add_footer(s, 44, TOTAL, LABEL, size=15)


def slide_45_mat_props(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 矩阵乘法与快速幂", "三大核心性质：结合律、单位阵与非交换律", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 364, 376, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 86, 180, 320, "1", "满足结合律", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 86, 240, 320, 260, [
        "`(A·B)·C = A·(B·C)`。",
        "所以 `T^{8} = ((T^{2})^{2})^{2}`。",
        "这正是矩阵能做**二进制快速幂**的唯一前提！",
    ], size=19.8, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.34)

    add_card(s, 458, 154, 364, 376, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 480, 180, 320, "2", "单位矩阵 `I`", tone="sky", r=18, num_size=17, title_size=22.5)
    _draw_mat(s, 574, 256, [["1", "0"], ["0", "1"]], tone="sky", cell_w=62, cell_h=46, gap=6, text_size=21)
    add_text(s, 480, 378, 320, 128, "主对角线为 **`1`**，其余为 **`0`**。\n任何方阵乘 `I` 都等于自己！\n快速幂初值 **`res` 必须设成 `I`！**", size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 852, 154, 364, 376, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 874, 180, 320, "3", "不满足交换律", tone="pink", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 874, 240, 320, 260, [
        "一般 **`A · B ≠ B · A`**！",
        "向量放左边就**右乘转移阵**；",
        "向量放右边就**左乘转移阵**。",
        "顺序写反，结果直接全 WA！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(s, 64, 558, 1152, 82, "记忆类比：整数快速幂 `res = 1`  →  矩阵快速幂 **`res = 单位阵 I`**（绝不是全 `0` 矩阵！）", tone="amber", size=21)
    add_footer(s, 45, TOTAL, LABEL, size=15)


def slide_46_fib_matrix_derive(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 构造转移矩阵", "逐项推导斐波那契的 `2 × 2` 转移矩阵", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 262, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 174, 1088, 32, "我们想把状态行向量 `[F_{n-1}, F_{n-2}]` 一次推进成 `[F_{n}, F_{n-1}]`", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    _draw_mat(s, 146, 266, [["F_{n-1}", "F_{n-2}"]], tone="sky", cell_w=96, cell_h=60, gap=8, text_size=21)
    add_text(s, 366, 274, 44, 44, "×", size=30, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 434, 234, [["1", "1"], ["1", "0"]], tone="violet", cell_w=76, cell_h=58, gap=8, text_size=23)
    add_text(s, 616, 274, 44, 44, "=", size=30, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 686, 266, [["F_{n}", "F_{n-1}"]], tone="mint", cell_w=96, cell_h=60, gap=8, text_size=21)

    add_rect(s, 924, 224, 264, 146, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.4, radius=14)
    add_text(s, 940, 234, 232, 126, "转移矩阵 `T`：\n第 0 列 → 凑出 `F_{n}`\n第 1 列 → 凑出 `F_{n-1}`", size=19.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_card(s, 64, 442, 560, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 466, 508, "0", "第 0 列为什么是 `[1, 1]`？", tone="sky", r=18, num_size=17, title_size=22.5)
    add_text(s, 90, 522, 508, 96, "`F_{n} = 1 · F_{n-1} + 1 · F_{n-2}`\n所以第 0 列上填 **`1`**、下填 **`1`**！", size=20.5, color=T.TEXT, line_spacing=1.48)

    add_card(s, 656, 442, 560, 198, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 466, 508, "1", "第 1 列为什么是 `[1, 0]`？", tone="mint", r=18, num_size=17, title_size=22.5)
    add_text(s, 682, 522, 508, 96, "`F_{n-1} = 1 · F_{n-1} + 0 · F_{n-2}`\n所以第 1 列上填 **`1`**、下填 **`0`**！", size=20.5, color=T.TEXT, line_spacing=1.48)
    add_footer(s, 46, TOTAL, LABEL, size=15)


def slide_47_fib_init_align(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 构造转移矩阵", "连乘 `n - 2` 次：初值对齐与特判", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 186, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 178, 1088, 32, "从已知初值 `[F_{2}, F_{1}] = [1, 1]` 出发，每右乘一次 `T` 就往前进 1 项：", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_arrow(s, 294, 272, 344, 272, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 558, 272, 608, 272, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 822, 272, 872, 272, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 92, 228, 202, 88, "`[F_{2}, F_{1}]`", "`[1, 1]`", tone="sky", title_size=19, sub_size=18)
    add_flow_node(s, 344, 228, 214, 88, "乘 `T^{1}`", "`[F_{3}, F_{2}]=[2,1]`", tone="violet", title_size=19, sub_size=16.5)
    add_flow_node(s, 608, 228, 214, 88, "乘 `T^{2}`", "`[F_{4}, F_{3}]=[3,2]`", tone="violet", title_size=19, sub_size=16.5)
    add_flow_node(s, 872, 228, 316, 88, "乘 `T^{n-2}`", "`[F_{n}, F_{n-1}]`", tone="mint", title_size=19, sub_size=18)

    add_card(s, 64, 368, 560, 266, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 394, 508, "√", "最终答案怎么提取？", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 454, 508, 156, [
        "设 `res = mpow(T, n - 2)`。",
        "`[1, 1] × res` 的第 0 个元素就是：",
        "**`1 · res[0][0] + 1 · res[1][0]`**。",
        "由于 `T` 对称，它也等于 **`res[0][0] + res[0][1]`**！",
    ], size=19.8, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 368, 560, 266, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 682, 394, 508, "!", "指数非负：务必先特判！", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 454, 508, 156, [
        "若 `n = 0`：直接输出 **`0`**（防止 `n - 2` 下溢）。",
        "若 `n = 1` 或 `2`：直接输出 **`1`**！",
        "尤其 `ull n` 时 `0 - 2` 会变成 `2^{64} - 2`！",
    ], size=19.8, bullet_color=T.TONES["amber"]["strong"], space_after=12)
    add_footer(s, 47, TOTAL, LABEL, size=15)


def slide_48_mpow_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 构造转移矩阵", "手推 `mpow(T, 4)`：算 `F_{6}` 的二进制轨迹", kicker_size=18, title_size=38)

    add_table(
        s, 64, 156, 1152, 344,
        headers=["步数", "当前 `b`", "`b & 1`", "是否乘进 `res`", "`res` 状态", "`base` 状态"],
        rows=[
            ["初值", "`4` (`100`)", "-", "-", "`{{1, 0}, {0, 1}}`", "`T^{1} = {{1, 1}, {1, 0}}`"],
            ["第 1 轮", "`4` → `2`", "`0`", "不乘", "`I`", "`T^{2} = {{2, 1}, {1, 1}}`"],
            ["第 2 轮", "`2` → `1`", "`0`", "不乘", "`I`", "`T^{4} = {{5, 3}, {3, 2}}`"],
            ["第 3 轮", "`1` → `0`", "**`1`**", "**`res = res · base`**", "**`{{5, 3}, {3, 2}}`**", "`T^{8}`（循环结束）"],
        ],
        col_widths=[108, 150, 96, 200, 294, 304],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=[None, "sky", "sky", "mint"],
    )

    add_callout(
        s, 64, 532, 1152, 108,
        "提取答案：`n = 6` → `n - 2 = 4` → `F_{6} = res[0][0] + res[0][1] = 5 + 3 =` **`8`**！\n核对数列：`F_{1}=1, F_{2}=1, F_{3}=2, F_{4}=3, F_{5}=5,` **`F_{6}=8`**，一分不差！",
        tone="mint", size=21,
    )
    add_footer(s, 48, TOTAL, LABEL, size=15)


def slide_49_p1962_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · P1962 完整代码 (1/3)", "洛谷 P1962：`struct Mat` 与矩阵乘法", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 446, P1962_CODE[:9],
        title="p1962_head.cpp", hl_lines=[5, 8],
        size_px=17.5, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, title_size=15.5,
    )
    add_card(s, 64, 474, 446, 164, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 86, 496, 404, "!", "防爆 `long long` 细节", tone="pink", r=17, num_size=16, title_size=21.5)
    add_text(s, 86, 542, 404, 84, "单次 `x · y ≤ 10^{18}`，必须在\n**`k` 循环内部** 每项累加就 `% MOD`！", size=18.5, color=T.TEXT, line_spacing=1.35)

    add_code_box(
        s, 532, 150, 684, P1962_CODE[9:22],
        title="p1962_mul.cpp", hl_lines=[7, 9, 10],
        size_px=17.5, line_h_px=27.5, head_h=36, pad_y=12, start_ln=10, title_size=15.5,
    )
    add_callout(s, 532, 584, 684, 54, "`const Mat &x` 引用传参不拷贝；`ull` 稳接 `n ≤ 2^{63}`！", tone="sky", size=18.5)
    add_footer(s, 49, TOTAL, LABEL, size=15)


def slide_50_p1962_code_2(prs):
    _code_slide_split(
        prs, 50, "08 · P1962 完整代码 (2/3)", "洛谷 P1962：矩阵快速幂 `mpow` 函数",
        P1962_CODE[22:34], "p1962_fib.cpp", 23, [3, 6, 7, 8],
        ("1", "逐行要点解析", [
            "L25 `res` 初始化为 **单位阵 `I`**！",
            "L26–32 结构同整数快速幂！",
            "指数 `b` 用 `ull`，稳接 `2^{63}`！",
        ], "violet"),
        ("2", "通用拓展提示", [
            "矩阵若变大为 `k × k`：",
            "循环设 `res.a[i][i] = 1`。",
            "`mul()` 中的 `2` 改成 `k` 即可！",
        ], "mint"),
        code_w=710, size_px=18.2, line_h_px=31.0, bullet_size=19.2,
    )


def slide_51_p1962_code_3(prs):
    _code_slide_split(
        prs, 51, "08 · P1962 完整代码 (3/3)", "洛谷 P1962：特判、结果提取与验证",
        P1962_CODE[34:], "p1962_fib.cpp", 35, [5, 7, 10, 11, 12],
        ("1", "逐行要点解析", [
            "L39–43 特判 `n = 0, 1, 2` 防下溢。",
            "L44 转移阵 `{{1, 1}, {1, 0}}`。",
            "L45 计算 `base^{n - 2}`。",
            "L46 `(res[0][0]+res[0][1])%MOD`。",
        ], "sky"),
        ("2", "自测样例核对", [
            "`n = 0` → `0`；`n = 1, 2` → `1`。",
            "`n = 10` → **`55`**。",
            "`n = 10^{18}` → **`209783453`**！",
        ], "mint"),
        code_w=710, size_px=18.0, line_h_px=28.0, bullet_size=19.0,
    )


def slide_52_mat_models(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 举一反三", "4 类常见线性递推：直接抄对应的转移矩阵！", kicker_size=18, title_size=38)

    add_table(
        s, 64, 160, 1152, 344,
        headers=["递推问题", "状态行向量", "矩阵维度", "构造技巧"],
        rows=[
            ["斐波那契 `F_{n} = F_{n-1} + F_{n-2}`", "`[F_{n}, F_{n-1}]`", "**2 × 2**", "`{{1, 1}, {1, 0}}`"],
            ["三阶递推（P1939）`F_{n}=F_{n-1}+F_{n-3}`", "`[F_{n}, F_{n-1}, F_{n-2}]`", "**3 × 3**", "第 0 列填 `[1, 0, 1]`"],
            ["带常数项 `F_{n} = aF_{n-1} + b`", "`[F_{n}, 1]`", "**2 × 2**", "多塞一维常数 **`1`** 变齐次"],
            ["同步求前缀和 `S_{n} = S_{n-1} + F_{n}`", "`[F_{n}, F_{n-1}, S_{n}]`", "**3 × 3**", "把 `S_{n}` 一起放进状态"],
        ],
        col_widths=[390, 270, 152, 340],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["sky", "violet", "amber", "mint"],
    )

    add_callout(
        s, 64, 534, 1152, 102,
        "万能构造心法：矩阵 **`T` 的第 `j` 列系数**，就是**“下一时刻的第 `j` 个状态，怎么由当前状态线性相加得到”**！\n需要常数项就把 `1` 放进向量；需要前缀和就把 `S_{n}` 放进向量！",
        tone="sky", size=20.5,
    )
    add_footer(s, 52, TOTAL, LABEL, size=15)


def slide_53_mat_complexity(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 举一反三", "复杂度安全线与 `k × k` 矩阵估算", kicker_size=18, title_size=38)

    add_table(
        s, 64, 160, 1152, 296,
        headers=["矩阵维度 `k`", "单次 `mul` 计算量 `k^{3}`", "`n = 10^{18}` 总运算（约 60 步）", "是否稳过 1 秒"],
        rows=[
            ["`k = 2`（斐波那契）", "`8` 次", "约 `480` 次", "**秒杀**"],
            ["`k = 10`", "`1000` 次", "约 `6 × 10^{4}` 次", "**秒杀**"],
            ["`k = 50`", "`1.25 × 10^{5}` 次", "约 `7.5 × 10^{6}` 次", "**稳过**"],
            ["`k = 100`", "`10^{6}` 次", "约 `6 × 10^{7}` 次", "**临界可过**"],
        ],
        col_widths=[270, 290, 360, 232],
        header_size=19, cell_size=19,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["mint", "mint", "sky", "amber"],
    )

    add_card(s, 64, 488, 560, 152, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 510, 504, 30, "常数优化小技巧", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 548, 504, 76, "内层循环前先 `if (x.a[i][k] == 0) continue;`，\n稀疏矩阵能直接提速 **2 ~ 5 倍**！", size=19.5, color=T.TEXT, line_spacing=1.35)

    add_card(s, 656, 488, 560, 152, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 510, 504, 30, "什么时候不能用？", size=21.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 684, 548, 504, 76, "矩阵维度 `k ≥ 200`（`60 × 200^{3} ≈ 5 × 10^{8}`）\n或转移里含 `max / min` 非线性运算（改广义矩阵）。", size=19.5, color=T.TEXT, line_spacing=1.35)
    add_footer(s, 53, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 54–57: 避坑卡与总结题单
# =====================================================================
def slide_54_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (1/3)", "常见避坑卡：逆元与组合数预处理", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 162, 1152, 224, "1", "费马小定理误用于合数模数",
        "只背了 `qpow(a, m-2)`\n没看清 `m` 是否为质数",
        "`m = 10, a = 3`\n算出 `3^{8} mod 10 = 1`\n但 `3 × 1 ≠ 1`！",
        "模数非质数且互质时\n改用 **`exgcd(a, m, x, y)`**\n输出 `(x % m + m) % m`",
        "质数上费马\n合数找 exgcd",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 412, 1152, 224, "2", "阶乘逆元每组查询重复快速幂导致 TLE",
        "把 `qpow(fac[m], P-2)`\n写进每次 `C(n, m)` 查询里",
        "`q = 10^{6}, P = 10^{9}+7`\n调百万次快速幂\n复杂度退化为 `O(q log P)`",
        "只算 1 次 `invFac[N]`\n再倒推 `invFac[i-1]`\n`= invFac[i] * i % MOD`",
        "一次快速幂\n倒推全部逆元",
        tone="amber",
    )
    add_footer(s, 54, TOTAL, LABEL, size=15)


def slide_55_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (2/3)", "常见避坑卡：容斥溢出与矩阵初值", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 162, 1152, 224, "3", "容斥 `lcm` 直接相乘爆 `long long`",
        "先执行 `cur * a[i]`\n事后才判 `if (cur > n)`",
        "`cur = 10^{12}, a[i] = 10^{12}`\n乘积 `10^{24}` 爆成负数\n早停条件完全失效！",
        "`g = __gcd(cur, a[i]);`\n`if (a[i]/g > n/cur) break;`\n`cur = cur / g * a[i];`",
        "先除再判越界\n永不先乘后看",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 412, 1152, 224, "4", "矩阵快速幂初始答案没设单位阵 `I`",
        "把 `res` 清零初始化\n或忘记写对角线的 `1`",
        "`res = {{0, 0}, {0, 0}}`\n乘一万次 `base`\n答案永远全是 `0`！",
        "`Mat res =`\n`{{{1, 0}, {0, 1}}};`\n`k` 维循环设 `res.a[i][i] = 1`",
        "快速幂初值\n必为单位阵 I",
        tone="violet",
    )
    add_footer(s, 55, TOTAL, LABEL, size=15)


def slide_56_pitfalls_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (3/3)", "常见避坑卡：负数取模、越界与连乘溢出", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 162, 1152, 224, "5", "负逆元未转正 & 组合数漏判越界",
        "直接输出 `exgcd` 的 `x`\n或未判 `m < 0 || m > n`",
        "`exgcd(3, 10)` 得 `-3`\n`C(5, 6)` 访问 `invFac[-1]`\n直接 WA 或越界 RE！",
        "逆元写 `(x % m + m) % m`\n组合数开头必加：\n`if (m<0 || m>n) return 0;`",
        "负数先加模\n查表先判界",
        tone="sky",
    )
    _add_pitfall_card(
        s, 64, 412, 1152, 224, "6", "连乘与矩阵累加未及时取模",
        "三个数连乘完才 `% MOD`\n或 `k` 循环外才取模",
        "`fac[n]*invFac[m]`\n`*invFac[n-m]`\n高达 `10^{27}` 爆 `ll`！",
        "每乘一次立刻 `% MOD`：\n`s = (s + x*y) % MOD;`\n`fac[n]*invFac[m]%P`\n`*invFac[n-m]%P`",
        "乘一次模一次\n积少也不溢出",
        tone="amber",
    )
    add_footer(s, 56, TOTAL, LABEL, size=15)


def slide_57_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 总结与题单", "一页回顾第 29 讲 & 课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "本讲五大核心武器", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 316, [
        "**`exgcd`**：解 `ax + by = c` 与非质数模数逆元。",
        "**三大逆元**：费马 `qpow`、P3811 线性、`exgcd`。",
        "**组合数**：小 `n` 杨辉三角；大 `n` 阶乘逆元 `O(1)`。",
        "**容斥原理**：韦恩图奇加偶减 + 防溢出 `lcm` 剪枝。",
        "**矩阵快速幂**：`struct Mat` + `I`，`O(log n)`。",
    ], size=19.8, space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "课后必刷题单（洛谷）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 226, 504, 268,
        headers=["题号", "题目名称", "核心练点"],
        rows=[
            ["P3811", "乘法逆元模板", "线性逆元 `O(n)`"],
            ["P1082", "同余方程", "`exgcd` 最小正整数解"],
            ["P1962", "斐波那契数列", "2 × 2 矩阵快速幂"],
            ["P1939", "数列加速", "3 × 3 矩阵转移构造"],
            ["P2822", "组合数问题", "杨辉三角 + 前缀和"],
        ],
        col_widths=[98, 196, 210],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    add_text(s, 684, 512, 504, 38, "下一讲（全课程收官）：**第 30 讲 竞赛实战指南**", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 586, 1152, 62, "从模意义除法到 `10^{18}` 级矩阵加速，你的数学武器库已覆盖 CSP-S 与蓝桥杯省赛高频考点！", tone="mint", size=20.5)
    add_footer(s, 57, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_gcd_review,
        slide_04_bezout,
        slide_05_exgcd_derive_1,
        slide_06_exgcd_derive_2,
        slide_07_exgcd_swap_trick,
        slide_08_exgcd_trace_1,
        slide_09_exgcd_trace_2,
        slide_10_exgcd_general,
        slide_11_exgcd_solve_code_1,
        slide_12_exgcd_solve_code_2,
        slide_13_inv_why,
        slide_14_inv_def,
        slide_15_inv_compare,
        slide_16_fermat_theory,
        slide_17_fermat_code_1,
        slide_18_fermat_code_2,
        slide_19_exgcd_inv_why,
        slide_20_exgcd_inv_code_1,
        slide_21_exgcd_inv_code_2,
        slide_22_p3811_derive,
        slide_23_p3811_trace,
        slide_24_p3811_code_1,
        slide_25_p3811_code_2,
        slide_26_comb_intro,
        slide_27_pascal_visual,
        slide_28_pascal_code_1,
        slide_29_pascal_code_2,
        slide_30_fac_inv_overview,
        slide_31_fac_inv_proof,
        slide_32_comb_code_1,
        slide_33_comb_code_2,
        slide_34_comb_code_3,
        slide_35_pie_two_sets,
        slide_36_pie_three_sets,
        slide_37_pie_example,
        slide_38_pie_bitmask,
        slide_39_pie_lcm_safe,
        slide_40_pie_code_1,
        slide_41_pie_code_2,
        slide_42_pie_code_3,
        slide_43_mat_why,
        slide_44_mat_mul_visual,
        slide_45_mat_props,
        slide_46_fib_matrix_derive,
        slide_47_fib_init_align,
        slide_48_mpow_trace,
        slide_49_p1962_code_1,
        slide_50_p1962_code_2,
        slide_51_p1962_code_3,
        slide_52_mat_models,
        slide_53_mat_complexity,
        slide_54_pitfalls_1,
        slide_55_pitfalls_2,
        slide_56_pitfalls_3,
        slide_57_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
