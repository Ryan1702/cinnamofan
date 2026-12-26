"""生成第 28 讲 PPTX：基础数论（CinnamoFan 天空浅蓝白主题，45 页课堂投影大字版）."""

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
    add_grid,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 45
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 28 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "28-基础数论.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
IS_PRIME_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "bool isPrime(int n)",
    "{",
    "    if (n < 2)",
    "        return false;",
    "    for (int i = 2; i <= n / i; i++)",
    "        if (n % i == 0)",
    "            return false;",
    "    return true;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    cout << (isPrime(n) ? \"YES\" : \"NO\") << '\\n';",
    "    return 0;",
    "}",
]

ALL_DIVISORS_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    vector<int> divs;",
    "    for (int i = 1; i <= n / i; i++)",
    "    {",
    "        if (n % i == 0)",
    "        {",
    "            divs.push_back(i);",
    "            if (i != n / i)",
    "                divs.push_back(n / i);",
    "        }",
    "    }",
    "    sort(divs.begin(), divs.end());",
    "    for (int d : divs)",
    "        cout << d << ' ';",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

ERATOS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "bool vis[Maxn + 5];",
    "int primes[Maxn + 5], tot;",
    "void initEratos(int n)",
    "{",
    "    vis[0] = vis[1] = true;",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        if (!vis[i])",
    "        {",
    "            primes[++tot] = i;",
    "            if (i <= n / i)",
    "                for (int j = i * i; j <= n; j += i)",
    "                    vis[j] = true;",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    initEratos(n);",
    "    cout << tot << '\\n';",
    "    return 0;",
    "}",
]

P3383_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000000",
    "using namespace std;",
    "bool vis[Maxn + 5];",
    "int primes[6000005], tot;",
    "void initSieve(int n)",
    "{",
    "    vis[0] = true;",
    "    vis[1] = true;",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        if (!vis[i])",
    "            primes[++tot] = i;",
    "        for (int j = 1; j <= tot && primes[j] <= n / i; j++)",
    "        {",
    "            vis[i * primes[j]] = true;",
    "            if (i % primes[j] == 0)",
    "                break;",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, q;",
    "    cin >> n >> q;",
    "    initSieve(n);",
    "    while (q--)",
    "    {",
    "        int k;",
    "        cin >> k;",
    "        cout << primes[k] << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

FACTORIZE_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll n;",
    "    cin >> n;",
    "    for (ll i = 2; i <= n / i; i++)",
    "    {",
    "        if (n % i == 0)",
    "        {",
    "            int cnt = 0;",
    "            while (n % i == 0)",
    "            {",
    "                n /= i;",
    "                cnt++;",
    "            }",
    "            cout << i << ' ' << cnt << '\\n';",
    "        }",
    "    }",
    "    if (n > 1)",
    "        cout << n << ' ' << 1 << '\\n';",
    "    return 0;",
    "}",
]

DIV_COUNT_SUM_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll n, cnt = 1, sum = 1;",
    "    cin >> n;",
    "    for (ll i = 2; i <= n / i; i++)",
    "    {",
    "        int c = 0;",
    "        ll p = 1, s = 1;",
    "        while (n % i == 0)",
    "        {",
    "            n /= i;",
    "            c++;",
    "            p *= i;",
    "            s += p;",
    "        }",
    "        if (c > 0)",
    "        {",
    "            cnt *= (c + 1);",
    "            sum *= s;",
    "        }",
    "    }",
    "    if (n > 1)",
    "    {",
    "        cnt *= 2;",
    "        sum *= (1 + n);",
    "    }",
    "    cout << cnt << ' ' << sum << '\\n';",
    "    return 0;",
    "}",
]

GCD_LCM_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll gcd(ll a, ll b)",
    "{",
    "    return b == 0 ? a : gcd(b, a % b);",
    "}",
    "ll gcdIter(ll a, ll b)",
    "{",
    "    while (b != 0)",
    "    {",
    "        ll t = a % b;",
    "        a = b;",
    "        b = t;",
    "    }",
    "    return a;",
    "}",
    "ll lcm(ll a, ll b)",
    "{",
    "    return a / gcd(a, b) * b;",
    "}",
    "int main()",
    "{",
    "    ll a, b;",
    "    cin >> a >> b;",
    "    cout << gcd(a, b) << ' ' << lcm(a, b) << '\\n';",
    "    return 0;",
    "}",
]

P1029_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll gcd(ll a, ll b)",
    "{",
    "    return b == 0 ? a : gcd(b, a % b);",
    "}",
    "int main()",
    "{",
    "    ll x, y;",
    "    cin >> x >> y;",
    "    if (y % x != 0)",
    "    {",
    "        cout << 0 << '\\n';",
    "        return 0;",
    "    }",
    "    ll k = y / x, ans = 0;",
    "    for (ll a = 1; a <= k / a; a++)",
    "    {",
    "        if (k % a == 0)",
    "        {",
    "            ll b = k / a;",
    "            if (gcd(a, b) == 1)",
    "                ans += (a == b ? 1 : 2);",
    "        }",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

SAFE_MOD_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "const ll MOD = 1000000007;",
    "ll safeMod(ll a, ll m)",
    "{",
    "    return (a % m + m) % m;",
    "}",
    "int main()",
    "{",
    "    ll a, b;",
    "    cin >> a >> b;",
    "    cout << safeMod(a - b, MOD) << '\\n';",
    "    cout << safeMod(a * b, MOD) << '\\n';",
    "    return 0;",
    "}",
]


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：彻底消除右侧空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            slide, x + 20, cy + 16, w - 36, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_bullets(
            slide, x + 22, cy + 66, w - 42, h1 - 78, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, reason, counter, right, motto, tone="pink"):
    """结构化四栏避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(
        slide, x + 22, y + 10, w - 44, num, title,
        tone=tone, r=16, num_size=16, title_size=22,
    )

    band_y = y + 52
    band_h = h - 64
    specs = [
        ("错因", reason, "slate", 252),
        ("反例", counter, "pink", 268),
        ("正确写法", right, "mint", 324),
        ("口诀", motto, "amber", 224),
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
            slide, cx + 8, band_y + 30, bw - 16, band_h - 34, body,
            size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.24,
            code_color=tn["text"],
        )
        cx += bw + gap


# =====================================================================
# 01 封面 & 02 学习地图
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
    add_chip(s, 178, 115, 272, 40, "CinnamoFan · 第 28 讲", tone="sky", size=17)

    add_text(s, 72, 208, 630, 146, "基础数论\n核心模板", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "Sieve · Factorization · GCD & Mod", size=21, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 620, 74,
        "从整除与试除出发，一路攻克\n**`O(n)` 欧拉筛**、唯一分解、GCD/LCM 与安全取模！",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 540, 146, 42, "素数筛法", tone="sky", size=17)
    add_chip(s, 232, 540, 148, 42, "唯一分解", tone="mint", size=17)
    add_chip(s, 394, 540, 152, 42, "GCD / LCM", tone="violet", size=17)
    add_chip(s, 560, 540, 142, 42, "同余取模", tone="amber", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 156, 424, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 764, 198, 424, 28, "每个合数只被**最小质因子**筛掉一次", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 268, ["2", "3", "4", "5", "6", "7", "8", "9"],
        cell_w=46, cell_h=52, gap=6,
        indices=["P", "P", "÷2", "P", "÷2", "P", "÷2", "÷3"],
        tones=["mint", "mint", "slate", "mint", "slate", "mint", "slate", "slate"],
        size=19, index_size=16, center_in=(736, 480),
    )
    add_text(
        s, 764, 338, 424, 34,
        "`i % primes[j] == 0` 立刻 `break` → **`O(n)`**",
        size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_rect(s, 772, 396, 408, 110, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(
        s, 784, 408, 384, 86,
        "LCM 防溢出：`a / gcd(a, b) * b`\n负数安全取模：`((a % m) + m) % m`",
        size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE, line_spacing=1.52,
    )
    add_chip(s, 772, 532, 408, 44, "配套：洛谷 P3383 · P1029 完整模板", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大板块？", kicker_size=18, title_size=38)

    cards = [
        ("01", "整除、约数与素数筛法", "试除 `O(√n)`、埃氏筛 `O(n log log n)`，\n到 `O(n)` 欧拉筛（AC 洛谷 P3383）。", "sky", 64, 152),
        ("02", "唯一分解与约数公式", "算术基本定理与 `O(√n)` 分解模板；\n推导约数个数与约数和定理。", "mint", 656, 152),
        ("03", "欧几里得 GCD 与 LCM", "从减损到取模证明 `O(log min)`；\n先除后乘防溢出，AC 洛谷 P1029。", "violet", 64, 358),
        ("04", "同余运算与负取模规则", "加减乘同余律、除法不能直接取模；\n掌握 C++ 负数取模标准修正。", "amber", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 566, 1152, 78,
        "本讲开启**数论专题**：先把基础工具磨锋利，第 29 讲再攻克扩展欧几里得与乘法逆元！",
        tone="sky", size=21,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


# =====================================================================
# 02 整除、约数与素数基础（Slides 03–07）
# =====================================================================
def slide_03_divisibility(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 整除基础", "整除与约数：一切数论结论的起点", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 108, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 94, 166, 1092, 36,
        "**整除定义**：若存在整数 `k` 使得 **`b = k × a`**（`a ≠ 0`），则称 **`a` 整除 `b`**，记作 **`a | b`**。",
        size=21, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s, 94, 208, 1092, 36,
        "此时称 `a` 是 `b` 的**约数（因子）**，`b` 是 `a` 的**倍数**；在 C++ 中等价于 **`b % a == 0`**。",
        size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    props = [
        ("1", "传递性", "若 `a` 整除 `b` 且 `b` 整除 `c`，\n则 **`a` 必整除 `c`**。\n例：`3` 整除 `6`，`6` 整除 `24` → `3` 整除 `24`。", "sky", 64, 290),
        ("2", "线性组合性质", "若 `d` 整除 `a` 且 `d` 整除 `b`，\n则 `d` 必整除 **`x·a + y·b`**（任意整数）。\n这是欧几里得 `gcd` 证明的核心！", "mint", 656, 290),
        ("3", "反对称性（正整数）", "若正整数满足 `a` 整除 `b` 且 `b` 整除 `a`，\n则必有 **`a = b`**。\n约数一定满足 `1 ≤ d ≤ n`。", "violet", 64, 474),
        ("4", "带余除法唯一表示", "任意整数 `a` 与正整数 `b`，唯一存在：\n**`a = q × b + r`**（`0 ≤ r < b`）。\n余数 `r` 是同余与辗转相除的桥梁。", "amber", 656, 474),
    ]
    for num, title, desc, tone, x, y in props:
        add_card(s, x, y, 560, 166, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=18, num_size=17, title_size=22.5)
        add_text(s, x + 72, y + 62, 464, 92, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.34)
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_prime_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 素数判定", "试除法判素数：为什么只枚举到 `√n`？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 34, "定义与核心定理：因子成对出现", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 240, [
        "**素数（质数）**：大于 `1` 且仅被 `1` 和自身整除的整数。",
        "**合数**：大于 `1` 但不是素数的正整数。",
        "若 `n = d×(n/d)`，至少一个因子 **`≤ √n`**！",
        "若在 `2..√n` 找不到任何因子，`n` 必为素数。",
    ], size=20, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.34)
    add_chip(s, 92, 490, 504, 40, "特判：0 和 1 既不是素数，也不是合数！", tone="amber", size=17)

    add_card(s, 656, 152, 560, 396, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 34, "直观示例：`n = 36` 的全部因子对", size=23, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 684, 232, 504, 224,
        headers=["小因子 `i`", "大因子 `n / i`", "是否 `i ≤ √36`？"],
        rows=[
            ["`2`", "`18`", "是（`2 ≤ 6`）"],
            ["`3`", "`12`", "是（`3 ≤ 6`）"],
            ["`4`", "`9`", "是（`4 ≤ 6`）"],
            ["`6`", "`6`", "恰好等于 `√36`"],
        ],
        col_widths=[140, 156, 208],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, "mint"],
    )
    add_text(
        s, 684, 476, 504, 52,
        "如果 `i > √n` 且 `n / i > √n`，\n乘积就会 **超过 `n`**，产生矛盾！",
        size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3,
    )

    add_callout(s, 64, 574, 1152, 70, "循环条件务必写 **`i <= n / i`** 防 `i * i` 溢出！单次判定时间复杂度 **`O(√n)`**。", tone="pink", size=20.5)
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_is_prime_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 素数代码", "试除法判素数 C++17 完整模板", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 680, IS_PRIME_CODE[2:11],
        title="is_prime.cpp (核心函数)", hl_lines=[3, 4, 5],
        size_px=19.0, line_h_px=31.0, head_h=36, pad_y=14, start_ln=3, title_size=16, h=348,
    )
    add_card(s, 64, 520, 680, 122, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 84, 534, 640, "!", "为什么不能写 `i * i <= n`？", tone="violet", r=18, num_size=17, title_size=22)
    add_text(
        s, 134, 576, 588, 56,
        "当 `n = 2147483647`（`INT_MAX`）时，`i = 46341` 的平方\n`i * i = 2147488281` **溢出变负** → 死循环或 WA！",
        size=18, color=T.TEXT_SUB, line_spacing=1.32,
    )

    _add_dual_cards(
        s, 770, 150, 446, 492, 18,
        ("1", "边界特判 `n < 2`", [
            "`n = 0, 1` 甚至负数都不进循环。",
            "不写特判会**误返回 `true`**！",
            "`n = 2` 不进循环，正确返回 `true`。",
        ], "pink"),
        ("2", "整数除法 `n / i` 核对", [
            "`n = 15`：`15 / 3 = 5 ≥ 3`，会查 `3`。",
            "`n = 17`：`17 / 4 = 4 ≥ 4`，查到 `4` 止。",
            "向下取整不影响 **`i ≤ √n`** 等价性！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_all_divisors(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 求全部约数", "成对收集 `i` 与 `n / i` + 完全平方数去重", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 178, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 174, 1092, 32, "以 **`n = 36`** 为例：枚举 `i = 1..6`，每次命中 `n % i == 0` 最多加入 **2 个约数**", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 246, ["1", "2", "3", "4", "6", "9", "12", "18", "36"],
        cell_w=92, cell_h=54, gap=14,
        indices=["i=1", "i=2", "i=3", "i=4", "唯一!", "36/4", "36/3", "36/2", "36/1"],
        tones=["sky", "sky", "sky", "sky", "amber", "mint", "mint", "mint", "mint"],
        size=21, index_size=16, center_in=(64, 1152),
    )

    add_card(s, 64, 358, 560, 198, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 88, 378, 512, "1", "完全平方数为什么会重复？", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 428, 508, 116, [
        "当 `n = 36, i = 6` 时，`n / i` 也是 **`6`**。",
        "必须判断 **`if (i != n / i)`**，否则 `6` 被存两次！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_card(s, 656, 358, 560, 198, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 378, 512, "2", "排序与时间复杂度", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 428, 508, 116, [
        "收集顺序是乱的（`1, 36, 2, 18...`）。",
        "若题目要求升序输出，末尾调用 **`sort`** 即可！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(s, 64, 580, 1152, 66, "一个整数的约数个数极少：`n ≤ 10^{9}` 时最多仅 **`1344` 个**，排序耗时几乎为 `0`！", tone="sky", size=20.5)
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_all_divisors_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 约数代码", "求全部约数 C++17 完整代码（升序输出）", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, ALL_DIVISORS_CODE[6:20],
        title="all_divisors.cpp (核心逻辑)", hl_lines=[2, 6, 7, 8, 11],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=7, title_size=16, h=466,
    )
    _add_dual_cards(
        s, 770, 152, 446, 466, 20,
        ("1", "关键行拆解", [
            "第 8 行从 **`i = 1`** 开始，才能收进 `1` 和 `n`。",
            "第 13 行 `i != n / i` 避免平方根重复。",
            "第 17 行升序整理全部约数。",
        ], "sky"),
        ("2", "必测边界用例", [
            "`n = 1` → 输出 `1`（只存 1 次）。",
            "`n = 17` → 输出 `1 17`。",
            "`n = 36` → 输出 `9` 个约数。",
        ], "mint"),
        bullet_size=19.0,
    )
    add_footer(s, 7, TOTAL, LABEL, size=15)


# =====================================================================
# 03 素数筛法深度对比（Slides 08–21）
# =====================================================================
def slide_08_sieve_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 素数筛法动机", "单次试除太慢！批量找素数需要「筛法」", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 274, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 180, 508, "!", "痛点：重复调用 `isPrime(x)`", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 232, 508, 178, [
        "若要判断 `1..10^{6}` 每个数是不是素数：",
        "总运算量 ≈ `10^{6} × √(10^{6}) =` **`10^{9}`**！",
        "1 秒时限内极易 **TLE 超时**。",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 154, 560, 274, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "√", "逆向思维：已知素数「划掉倍数」", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 232, 508, 178, [
        "每个合数都一定有**小于它的素因子**。",
        "从小到大扫过 `2..n`：没被划掉的就是素数！",
        "用找到的素数顺手划掉它的**所有倍数**。",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 64, 456, 1152, 184, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 474, 1092, 32, "两大经典筛法进化路线（`n = 10^{7}` 对比）", size=22, color=T.PRIMARY_DARK, bold=True)
    # 先线后节点
    add_arrow(s, 360, 566, 444, 566, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 770, 566, 854, 566, color=T.TONES["mint"]["strong"], width_px=3.0)
    specs = [
        (94, 260, "试除法逐个判", "`O(n√n)` · 慢", "pink"),
        (450, 314, "埃氏筛（划倍数）", "`O(n log log n)` · 较快", "amber"),
        (860, 326, "欧拉线性筛", "`O(n)` · 每个合数只筛 1 次", "mint"),
    ]
    for bx, bw, btitle, bsub, btone in specs:
        tn = T.TONES[btone]
        add_rect(s, bx, 524, bw, 84, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=14)
        add_text(s, bx + 8, 532, bw - 16, 36, btitle, size=20, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, bx + 8, 568, bw - 16, 30, bsub, size=17, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_eratos_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 埃氏筛演示", "`2 ~ 26` 划倍数：注意哪些合数被重复划掉！", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 528, 422, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_grid(
        s, 134, 184,
        [
            ["2", "3", "4", "5", "6"],
            ["7", "8", "9", "10", "11"],
            ["12", "13", "14", "15", "16"],
            ["17", "18", "19", "20", "21"],
            ["22", "23", "24", "25", "26"],
        ],
        cell_size=68, gap=10,
        highlights={
            (0, 0): "mint", (0, 1): "mint", (0, 2): "slate", (0, 3): "mint", (0, 4): "slate",
            (1, 0): "mint", (1, 1): "slate", (1, 2): "amber", (1, 3): "slate", (1, 4): "mint",
            (2, 0): "pink", (2, 1): "mint", (2, 2): "slate", (2, 3): "amber", (2, 4): "slate",
            (3, 0): "mint", (3, 1): "pink", (3, 2): "mint", (3, 3): "pink", (3, 4): "amber",
            (4, 0): "slate", (4, 1): "mint", (4, 2): "pink", (4, 3): "violet", (4, 4): "slate",
        },
        font_size=21,
    )

    add_card(s, 622, 150, 594, 422, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 650, 178, 538, 32, "图例与关键优化：`j` 从 `i × i` 开始！", size=22.5, color=T.PRIMARY_DARK, bold=True)
    legend = [
        ("mint", "素数（未划掉）", "`2, 3, 5, 7, 11, 13, 17, 19, 23`"),
        ("slate", "仅被 `2` 划掉", "`4, 6, 8, 10, 14, 16, 22, 26`"),
        ("amber", "仅被 `3` 划掉", "`9, 15, 21`（从 `3×3=9` 开始）"),
        ("violet", "仅被 `5` 划掉", "`25`（`5×2, 5×3, 5×4` 早被划过！）"),
        ("pink", "重复划掉！", "`12, 18, 24`（2 和 3）；`20`（2 和 5）"),
    ]
    for idx, (tone, label, desc) in enumerate(legend):
        ly = 232 + idx * 62
        tn = T.TONES[tone]
        add_rect(s, 650, ly, 26, 26, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=6)
        add_text(s, 688, ly - 2, 196, 30, label, size=18.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, 886, ly - 2, 314, 30, desc, size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 60, "优化直觉：划 `i` 的倍数时，**`2i, 3i, ..., (i-1)i`** 肯定已被更小的素因子划掉了！", tone="amber", size=20)
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_eratos_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 埃氏筛代码", "埃氏筛 C++17 模板（含 `i * i` 防溢出）", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, ERATOS_CODE[5:19],
        title="eratosthenes.cpp (核心函数)", hl_lines=[6, 8, 9, 10],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=6, title_size=16, h=466,
    )
    _add_dual_cards(
        s, 770, 152, 446, 466, 20,
        ("1", "防溢出细节", [
            "若 `n = 10^{6}`、`i = 10^{5}`，",
            "`i * i = 10^{10}` 会**直接爆 `int`**！",
            "先判 **`if (i <= n / i)`** 最稳妥。",
        ], "pink"),
        ("2", "为什么 `vis` 用 `bool`？", [
            "只需存 0/1 标记，每格仅 **1 字节**。",
            "`bool` 比 `int` 省 4 倍空间。",
            "缓存命中率高，实际跑得飞快！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_eratos_complexity(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 埃氏筛痛点", "重复筛的代价与 `O(n log log n)` 复杂度", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 274, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 178, 508, "×", "典型重复筛合数：`12` 与 `30`", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 232, 508, 172, [
        "`12 = 2^{2} × 3`：被 `2, 3` 重复筛 **2 次**。",
        "`30 = 2 × 3 × 5`：被 `2, 3, 5` 筛 **3 次**。",
        "`210 = 2 × 3 × 5 × 7`：被重复筛 **4 次**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 152, 560, 274, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 682, 178, 508, "∑", "总操作数为什么是 `O(n log log n)`？", tone="sky", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 682, 232, 508, 172, [
        "每个素数 `p` 约标记 `n / p` 次。",
        "总次数 ≈ `n × (1/2 + 1/3 + 1/5 + ...)`。",
        "素数倒数和增长极慢，约 **`log log n`**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 64, 456, 1152, 184, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 480, 1092, 32, "`n = 10^{8}` 时，多出来的重复标记会拖慢缓存与运行时间", size=21.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 94, 526, 1092, 92,
        "虽然 `log log(10^{8}) ≈ 2.9` 看着不大，但在竞赛 `1s` 时限和 `10^{8}` 规模下，\n我们更想追求一个**理论最优、每个合数只被筛掉唯一一次**的严格线性算法 —— **欧拉线性筛**！",
        size=19.5, color=T.TEXT_SUB, line_spacing=1.45,
    )
    add_footer(s, 11, TOTAL, LABEL, size=15)


def slide_12_euler_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 欧拉筛思想", "核心铁律：每个合数只被「最小质因子」筛一次", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 128, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 96, 168, 1088, 38,
        "每个合数 `x` 都有唯一的**最小质因子** `spf(x)`，于是可以唯一写成 **`x = spf(x) × i`**！",
        size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s, 96, 214, 1088, 44,
        "例：`12` 只让 **`6 × 2`** 来筛；`18` 只让 **`9 × 2`** 来筛；`30` 只让 **`15 × 2`** 来筛！",
        size=20, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    steps = [
        ("1", "枚举所有整数 `i = 2..n`", "注意！无论 `i` 是素数还是合数，\n都要进入内层循环当「乘数」。", "sky", 64),
        ("2", "收集素数 `if (!vis[i])`", "扫到 `i` 时它还没被筛过，\n说明 `i` 必是素数，加入 `primes[]`。", "mint", 456),
        ("3", "用 `p_{j}` 筛 `i × p_{j}`", "从小到大枚举已得素数 `p_{j}`，\n一旦 `i % p_{j} == 0` **立刻 `break`**！", "amber", 848),
    ]
    for num, title, desc, tone, x in steps:
        add_card(s, x, 312, 368, 224, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, 336, 328, num, title, tone=tone, r=18, num_size=17, title_size=21)
        add_text(s, x + 24, 398, 320, 114, desc, size=19, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(s, 64, 566, 1152, 74, "灵魂一句：**`if (i % primes[j] == 0) break;`** —— 下面两页严格证明它为何**不重不漏**！", tone="violet", size=20.5)
    add_footer(s, 12, TOTAL, LABEL, size=15)


def slide_13_euler_proof_unique(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 线性筛证明 (1/2)", "不重性：为何每个合数至多被筛 1 次？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 100, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 96, 166, 1088, 72,
        "**核心命题**：在 `vis[i * primes[j]] = true` 执行的瞬间，\n`primes[j]` **一定是** `i × primes[j]` 的**最小质因子**！",
        size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_card(s, 64, 276, 560, 272, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 298, 512, "1", "情况 A：`i % primes[j] == 0`", tone="mint", r=18, num_size=17, title_size=22)
    add_bullets(s, 90, 350, 508, 178, [
        "`primes[j]` 整除 `i`，而之前的素数都**不整除 `i`**。",
        "所以 `primes[j]` 是 **`i` 的最小质因子**！",
        "那么 `i × primes[j]` 的最小质因子当然也是 **`primes[j]`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 276, 560, 272, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 680, 298, 512, "2", "情况 B：`i % primes[j] != 0`", tone="violet", r=18, num_size=17, title_size=22)
    add_bullets(s, 682, 350, 508, 178, [
        "因为还没 `break`，说明所有 **`≤ primes[j]`** 的素数都不整除 `i`。",
        "`i` 的所有质因子都 **严格大于 `primes[j]`**！",
        "所以 `i × primes[j]` 最小质因子仍是 **`primes[j]`**！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_callout(s, 64, 574, 1152, 70, "推论：合数 `x` 只可能在 **`p = spf(x)`、`i = x / spf(x)`** 这一唯一组合下被标记，**绝不重复**！", tone="mint", size=20.5)
    add_footer(s, 13, TOTAL, LABEL, size=15)


def slide_14_euler_proof_complete(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 线性筛证明 (2/2)", "不漏性：为何每个合数都一定会被筛到？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 392, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 178, 512, "√", "三步完成不漏性证明", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 234, 508, 286, [
        "任取合数 `x ≤ n`，设其最小质因子为 `p`。",
        "令 **`i = x / p`**，显然 `2 ≤ i < x ≤ n`，外层循环一定会扫到 `i`。",
        "`i` 的所有质因子都 **`≥ p`**，所以扫到 `p` 之前绝不会提前 `break`！",
        "扫到 `primes[j] = p` 时，`vis[x]` 恰好被标记！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.32)

    add_card(s, 656, 152, 560, 392, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "!", "经典反例：`i = 6` 为何不筛 `18`？", tone="amber", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 682, 234, 508, 286, [
        "`i = 6` 时，素数表有 `[2, 3, 5]`。",
        "`j = 1 (p = 2)`：筛 **`6 × 2 = 12`**（最小质因子确实是 `2`）。",
        "发现 **`6 % 2 == 0`**，立刻 `break`！",
        "不筛 `6 × 3 = 18`：因为 **`18`** 的最小质因子是 `2`，它留给 **`i = 9, p = 2`** 去筛！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.32)

    add_callout(s, 64, 572, 1152, 72, "不重 + 不漏 → 每个合数被标记次数 **严格等于 `1`**，总时间复杂度严格 **`O(n)`**！", tone="mint", size=21)
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_euler_trace_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 欧拉筛手推 (1/2)", "逐行追踪 `i = 2 ~ 5`：观察素数表与 `break`", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 360,
        headers=["`i`", "新素数？", "当前 `primes[]`", "本轮筛掉 `i × p_{j}`", "何时触发 `break`"],
        rows=[
            ["`2`", "是", "`[2]`", "`2×2 = 4`", "`2 % 2 == 0` 停"],
            ["`3`", "是", "`[2, 3]`", "`3×2 = 6`，`3×3 = 9`", "`3 % 3 == 0` 停"],
            ["`4`", "否", "`[2, 3]`", "`4×2 = 8`（不筛 12）", "`4 % 2 == 0` 停"],
            ["`5`", "是", "`[2, 3, 5]`", "`5×2 = 10`，`5×3 = 15`，`5×5 = 25`", "`5 % 5 == 0` 停"],
        ],
        col_widths=[80, 128, 224, 430, 290],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", None, "amber", "mint"],
    )

    add_callout(
        s, 64, 554, 1152, 86,
        "仔细看 **`i = 4`**：因为 `4 % 2 == 0` 立刻停了，所以 **`4 × 3 = 12` 没被筛**！\n谁来负责筛掉 `12`？当然是下一页的 **`i = 6, p = 2`**！",
        tone="sky", size=20.5,
    )
    add_footer(s, 15, TOTAL, LABEL, size=15)


def slide_16_euler_trace_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 欧拉筛手推 (2/2)", "逐行追踪 `i = 6 ~ 9`：`12` 与 `18` 落位核对", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 360,
        headers=["`i`", "新素数？", "当前 `primes[]`", "本轮筛掉 `i × p_{j}`", "何时触发 `break`"],
        rows=[
            ["`6`", "否", "`[2, 3, 5]`", "`6×2 = 12`（不筛 18）", "`6 % 2 == 0` 停"],
            ["`7`", "是", "`[2, 3, 5, 7]`", "`7×2 = 14`，`7×3 = 21`...", "`7 % 7 == 0` 停"],
            ["`8`", "否", "`[2, 3, 5, 7]`", "`8×2 = 16`（不筛 24）", "`8 % 2 == 0` 停"],
            ["`9`", "否", "`[2, 3, 5, 7]`", "`9×2 = 18`，`9×3 = 27`", "`9 % 3 == 0` 停"],
        ],
        col_widths=[80, 128, 224, 430, 290],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["amber", None, "sky", "mint"],
    )

    add_callout(
        s, 64, 554, 1152, 86,
        "最终核对：**`12` 只在 `i = 6` 被筛 1 次；`18` 只在 `i = 9` 被筛 1 次**！\n同时看 `i = 9`：用 `2` 筛完 `18` 没触发 `break`，接着用 `3` 筛掉 `27` 才 `break`！",
        tone="mint", size=20.5,
    )
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_sieve_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 筛法对比", "埃氏筛 vs 欧拉线性筛：比赛怎么选？", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 356,
        headers=["对比维度", "埃氏筛", "欧拉线性筛"],
        rows=[
            ["时间复杂度", "`O(n log log n)`（近似线性）", "**`O(n)`**（严格线性）"],
            ["合数标记次数", "被每个不同质因子筛一次", "**恰好 1 次**（最小质因子）"],
            ["防溢出写法", "外层判 `i <= n / i`", "内层判 **`primes[j] <= n / i`**"],
            ["附加产物", "仅能得到素数表", "可顺带求最小质因子 / `φ(n)`"],
            ["适用规模", "`n ≤ 10^{7}` 极简好写", "**`n ≤ 10^{8}`** 或积性函数必选"],
        ],
        col_widths=[240, 446, 466],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "violet", "amber"],
    )

    add_callout(
        s, 64, 548, 1152, 92,
        "竞赛黄金建议：**把欧拉线性筛背成肌肉记忆！**\n仅 12 行代码，AC 洛谷 P3383，还能顺手解决第 29 讲欧拉函数与质因子快分问题。",
        tone="sky", size=20.5,
    )
    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_p3383_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 分析", "洛谷 P3383：【模板】线性筛素数", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 180, 512, "1", "题意与数据规模", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 236, 508, 280, [
        "给定正整数 `n` 与 `q` 次询问。",
        "每次询问第 **`k`** 小的素数是多少。",
        "范围：**`n ≤ 10^{8}`**，`q ≤ 10^{6}`。",
        "时空要求严苛：内存限制常为 `512 MB`，必须防 TLE 与 MLE！",
    ], size=20, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 656, 154, 560, 386, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 180, 512, "2", "精算内存账本（防 MLE！）", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 236, 508, 280, [
        "`bool vis[10^{8} + 5]` ≈ **`100 MB`**（若用 `int` 需 400 MB 险爆！）。",
        "`10^{8}` 内素数共 **`5,761,455` 个**。",
        "`int primes[6000005]` ≈ **`24 MB`**！",
        "总内存 ≈ `124 MB`，远低于 `512 MB`。",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(s, 64, 568, 1152, 74, "速度账本：`q ≤ 10^{6}` 务必写 **`ios::sync_with_stdio(false); cin.tie(0);`** 且输出用 **`'\\n'`**！", tone="mint", size=20.5)
    add_footer(s, 18, TOTAL, LABEL, size=15)


def slide_19_p3383_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码 (1/3)", "P3383：全局数组与筛法外层框架", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3383_CODE[0:13],
        title="p3383.cpp (1/3 · 声明与外层)", hl_lines=[4, 5, 12, 13],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=16, h=446,
    )
    _add_dual_cards(
        s, 770, 152, 446, 446, 18,
        ("1", "全局大数组放函数外", [
            "`vis` 和 `primes` 开在全局区，",
            "自动初始化为 `0 / false`，",
            "避免爆栈空间！",
        ], "sky"),
        ("2", "下标从 `1` 开始存素数", [
            "`primes[++tot] = i;`",
            "题目问第 `k` 小的素数时，",
            "直接 `O(1)` 输出 `primes[k]`！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_callout(s, 64, 614, 1152, 48, "千万别把 `primes` 也开成 `10^{8}`，那样直接多浪费 **`376 MB`** 内存！", tone="pink", size=19)
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_p3383_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码 (2/3)", "P3383：内层筛合数与 `break` 核心", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 1152, P3383_CODE[13:21],
        title="p3383.cpp (2/3 · 线性筛内层)", hl_lines=[1, 3, 4, 5],
        size_px=19.0, line_h_px=31.0, head_h=36, pad_y=14, start_ln=14, title_size=16, h=314,
    )

    add_card(s, 64, 492, 560, 150, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 86, 510, 516, "1", "为什么写 `primes[j] <= n / i`？", tone="amber", r=18, num_size=17, title_size=22)
    add_text(
        s, 134, 558, 466, 68,
        "防止 `i * primes[j]` 越界或爆 `int`；\n同时注意 **`j <= tot`** 保护素数表下标。",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.35,
    )

    add_card(s, 656, 492, 560, 150, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 510, 516, "2", "顺序不可颠倒！", tone="mint", r=18, num_size=17, title_size=22)
    add_text(
        s, 726, 558, 466, 68,
        "先标记 `vis[i * primes[j]] = true;`，\n再判断 `i % primes[j] == 0` 触发 `break`！",
        size=18.5, color=T.TEXT_SUB, line_spacing=1.35,
    )
    add_footer(s, 20, TOTAL, LABEL, size=15)


def slide_21_p3383_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码 (3/3)", "P3383：快读关同步与 `q` 次查询", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3383_CODE[21:],
        title="p3383.cpp (3/3 · 主函数)", hl_lines=[3, 4, 7, 12],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=22, title_size=16, h=488,
    )
    _add_dual_cards(
        s, 770, 152, 446, 488, 20,
        ("1", "关同步提速三件套", [
            "`ios::sync_with_stdio(false);`",
            "`cin.tie(0);`",
            "输出换行用 **`'\\n'`**，绝不用 `endl`！",
        ], "sky"),
        ("2", "官方样例与复杂度", [
            "输入 `100 5`，查 `1, 2, 3, 4, 5`。",
            "输出：`2, 3, 5, 7, 11`。",
            "预处理 `O(n)` + 查询 `O(q)` 稳过！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_footer(s, 21, TOTAL, LABEL, size=15)


# =====================================================================
# 04 唯一分解定理与试除质因数分解（Slides 22–28）
# =====================================================================
def slide_22_fta_theory(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 唯一分解定理", "每个 `n ≥ 2` 都能唯一写成素数幂乘积", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 198, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 96, 178, 1088, 38,
        "**算术基本定理**：`n = p1^{c1} × p2^{c2} × ... × pk^{ck}`（`p1 < p2 < ... < pk` 均为素数）",
        size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_array_strip(
        s, 0, 260, ["360", "÷ 2^{3}", "45", "÷ 3^{2}", "5", "÷ 5^{1}"],
        cell_w=146, cell_h=56, gap=16,
        indices=["原数", "除尽 2", "剩余", "除尽 3", "n > 1!", "最后质因子"],
        tones=["sky", "mint", "white", "mint", "amber", "violet"],
        size=20, index_size=16, center_in=(64, 1152),
    )

    add_card(s, 64, 382, 560, 250, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 406, 512, "1", "唯一性意味着什么？", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 90, 456, 508, 154, [
        "忽略顺序后，分解方案**只有唯一一种**。",
        "`360 = 2^{3} × 3^{2} × 5^{1}`，像数的「基因身份证」。",
        "乘除、约数、GCD 皆是指数加减与最值！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 382, 560, 250, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 680, 406, 512, "2", "乘除与 GCD 的指数视角", tone="violet", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 682, 456, 508, 154, [
        "`gcd(a, b)`：每个素因子指数取 **`min`**。",
        "`lcm(a, b)`：每个素因子指数取 **`max`**。",
        "因为 `min(x, y) + max(x, y) = x + y`，故 `gcd × lcm = a × b`！",
    ], size=19.0, bullet_color=T.TONES["violet"]["strong"], space_after=10)
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_factorize_why(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 试除分解原理", "不用筛素数也能分解 + 必判 `if (n > 1)`", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 386, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 180, 512, "1", "为什么命中的 `i` 一定是素数？", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 90, 236, 508, 282, [
        "从小到大枚举 `i = 2, 3, 4, ...`。",
        "一旦 `n % i == 0`，就用 **`while` 把 `i` 除干净**！",
        "轮到合数（比如 `4`）时，它的质因子 `2` 早被除光，**`n % 4 != 0`**！",
        "反证可得：每次命中的 `i` **自动就是素数**。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 154, 560, 386, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 180, 512, "2", "为什么末尾必判 `if (n > 1)`？", tone="amber", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 682, 236, 508, 282, [
        "性质：`n` **最多只有 1 个**大于 `√n` 的质因子。",
        "反证：若有 2 个则乘积超过 `n`，矛盾！",
        "**反例 `n = 14`**：除掉 `2` 后剩 `n = 7`，此时 `i = 3 > 7 / 3` 直接退出循环！",
        "漏写 `if (n > 1)` 会**直接丢掉 `7`**！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(s, 64, 568, 1152, 74, "时间复杂度 **`O(√n)`**：因为 `n` 在不断除以因子变小，实际跑得比 `√n` 更快！", tone="sky", size=20.5)
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_factorize_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 分解代码 (1/2)", "试除质因数分解：主循环除尽 `i`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, FACTORIZE_CODE[0:15],
        title="factorize.cpp (1/2 · 除尽质因子)", hl_lines=[8, 10, 13, 15],
        size_px=18.5, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=16, h=480,
    )
    _add_dual_cards(
        s, 770, 152, 446, 480, 18,
        ("1", "为什么用 `long long`？", [
            "题目常给 `n ≤ 10^{12}` 或更大，",
            "`int` 只能存到 `2 × 10^{9}`。",
            "循环变量 `i` 也必须开 **`ll`**！",
        ], "sky"),
        ("2", "循环条件实时变紧", [
            "`n` 变小后，`n / i` 跟着变小，",
            "例如 `360` 除完 `2, 3` 只剩 `5`，",
            "循环极快自然停止！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_footer(s, 24, TOTAL, LABEL, size=15)


def slide_25_factorize_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 分解代码 (2/2)", "试除质因数分解：收尾 `if (n > 1)` 与核对", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, FACTORIZE_CODE[15:],
        title="factorize.cpp (2/2 · 收尾输出)", hl_lines=[3, 6, 7],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=14, start_ln=16, title_size=16, h=344,
    )
    add_card(s, 64, 518, 680, 122, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(
        s, 90, 534, 628, 90,
        "易错提醒：若 `n` 本身就是大素数（如 `10^{9} + 7`），\n整个 `for` 循环一次都不会命中 `n % i == 0`，**全靠第 21 行输出它自己！**",
        size=18.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    _add_dual_cards(
        s, 770, 152, 446, 488, 18,
        ("1", "四组必测样例", [
            "`360` → `2 3`、`3 2`、`5 1`。",
            "`14` → `2 1`、`7 1`（检验收尾！）。",
            "`17` → `17 1`（素数检验）。",
            "`1` → 无输出（无质因子）。",
        ], "sky"),
        ("2", "输出格式小提示", [
            "第 18 行打印 `质因子` + `指数`。",
            "第 22 行指数固定为 **`1`**！",
            "剩余大质因子最多出现 1 次。",
        ], "mint"),
        bullet_size=18.5,
    )
    add_footer(s, 25, TOTAL, LABEL, size=15)


def slide_26_divisor_count_sum(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 约数公式", "约数个数定理与约数和公式", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 82, tone="sky", radius=14)
    add_text(
        s, 96, 166, 1088, 54,
        "前提：已将正整数 `n` 唯一分解为 **`n = p1^{c1} × p2^{c2} × ... × pk^{ck}`**",
        size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 260, 560, 286, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 284, 512, "1", "约数个数定理", tone="mint", r=19, num_size=17, title_size=23)
    add_rect(s, 90, 342, 508, 58, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=10)
    add_text(
        s, 98, 346, 492, 50,
        "`d(n) = ∏(c_{i}+1) = (c1+1)(c2+1)...(ck+1)`",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_bullets(s, 90, 418, 508, 114, [
        "组合原理：每个质因子 `p_{i}` 可取 **`0..c_{i}`** 次。",
        "共 **`c_{i} + 1`** 种选法，各质因子独立相乘！",
    ], size=19.0, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 260, 560, 286, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 680, 284, 512, "2", "约数和公式", tone="violet", r=19, num_size=17, title_size=23)
    add_rect(s, 682, 342, 508, 58, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=10)
    add_text(
        s, 690, 346, 492, 50,
        "`σ(n) = ∏(1 + p + p^{2} + ... + p^{c})`（逐个素数幂 `p^{c}`）",
        size=18.0, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_bullets(s, 682, 418, 508, 114, [
        "分配律展开后，每一项恰好对应**唯一一个约数**！",
        "所有项相加，自然就是全部正约数之和！",
    ], size=19.0, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_callout(s, 64, 572, 1152, 70, "实战提醒：题目若要求对 `MOD = 10^{9} + 7` 取模，约数个数/和连乘时记得每步取模！", tone="amber", size=20)
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_divisor_formula_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 公式手推", "手推验算：`12` 与 `360` 的约数个数与约数和", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 338,
        headers=["`n`", "质因数分解", "约数个数 `∏(c_{i} + 1)`", "约数和 `∏(1 + ... + p^{c})`"],
        rows=[
            ["`12`", "`2^{2} × 3^{1}`", "`(2+1)(1+1) = 6`", "`(1+2+4)(1+3) = 7×4 = 28`"],
            ["`36`", "`2^{2} × 3^{2}`", "`(2+1)(2+1) = 9`", "`(1+2+4)(1+3+9) = 7×13 = 91`"],
            ["`17`", "`17^{1}`", "`(1+1) = 2`", "`1 + 17 = 18`"],
            ["`360`", "`2^{3} × 3^{2} × 5^{1}`", "`4 × 3 × 2 = 24`", "`15 × 13 × 6 = 1170`"],
        ],
        col_widths=[100, 260, 312, 480],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", "amber"],
    )

    add_card(s, 64, 524, 1152, 118, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 96, 540, 1088, 86,
        "逐个枚举核对 **`n = 12`**：全部约数是 `1, 2, 3, 4, 6, 12`（共 **`6` 个**）。\n相加求和：`1 + 2 + 3 + 4 + 6 + 12 =` **`28`** —— 与公式 `(1+2+4)(1+3) = 28` **分毫不差**！",
        size=20, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_divisor_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 约数公式代码", "用质因数分解求约数个数与约数和", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, DIV_COUNT_SUM_CODE[7:24],
        title="divisor_count_sum.cpp (1/1 核心)", hl_lines=[5, 9, 10, 14, 15],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=8, title_size=16, h=496,
    )
    _add_dual_cards(
        s, 770, 152, 446, 496, 18,
        ("1", "等比和不用 `pow`！", [
            "用 `p *= i; s += p;` 累乘相加，",
            "彻底避免浮点 `pow` 精度误差，",
            "也方便随时对 `MOD` 取模。",
        ], "sky"),
        ("2", "别忘末尾 `if (n > 1)`", [
            "循环后若 `n > 1`：",
            "`cnt *= 2;`（指数 `1`，`1+1=2`），",
            "`sum *= (1 + n);`！",
        ], "pink"),
        bullet_size=19.0,
    )
    add_footer(s, 28, TOTAL, LABEL, size=15)


# =====================================================================
# 05 最大公约数 GCD 与最小公倍数 LCM（Slides 29–38）
# =====================================================================
def slide_29_gcd_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · GCD 与 LCM 基础", "最大公约数 GCD 与最小公倍数 LCM", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 224, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "G", "最大公约数 `gcd(a, b)`", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 228, 508, 130, [
        "能同时整除 `a` 和 `b` 的**最大正整数**。",
        "若 `gcd(a, b) = 1`，称 `a` 与 `b` **互质**。",
        "特例约定：**`gcd(0, x) = x`**（`x > 0`）。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 656, 152, 560, 224, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "L", "最小公倍数 `lcm(a, b)`", tone="violet", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 228, 508, 130, [
        "能同时被 `a` 和 `b` 整除的**最小正整数**。",
        "两数示例：`12` 和 `18` 的 `lcm` 是 **`36`**。",
        "可借由 **`gcd`** 在对数时间内算出！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 64, 404, 1152, 234, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 428, 1092, 36, "三条高频恒等式（做题随时变形！）", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 94, 476, 1092, 144, [
        "**核心桥梁**：`gcd(a,b)×lcm(a,b) = a×b`（例：`gcd(12,18)×lcm(12,18) = 6×36 = 216`）。",
        "**交换与结合**：`gcd(a, b) = gcd(b, a)`；`gcd(a, b, c) = gcd(gcd(a, b), c)`。",
        "**提取公因子**：`gcd(k·a, k·b) = k × gcd(a, b)`（`k > 0`），这正是 P1029 化简的钥匙！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_euclid_proof(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 欧几里得证明", "原理证明：从 `gcd(a, b) = gcd(b, a - b)` 到 `%`", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 110, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 168, 1088, 78,
        "核心公式：**`gcd(a, b) = gcd(b, a % b)`**（当 `b > 0`）\n**目标**：证明 `(a, b)` 与 `(b, a % b)` 的**公约数集合完全相同**，最大值自然相等！",
        size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_card(s, 64, 290, 560, 250, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 314, 512, "1", "更相减损推进到取模", tone="mint", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 90, 366, 508, 154, [
        "若 `d` 整除 `a` 且 `d` 整除 `b`，必有 `d` 整除 **`a - b`**。",
        "连续减 `q` 次 `b`，等价于 **`a - q × b = a % b`**！",
        "所以 `d` 必整除 `a % b` → 左边集合包含于右边集合。",
    ], size=19.0, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 290, 560, 250, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 680, 314, 512, "2", "反方向同样成立！", tone="violet", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 682, 366, 508, 154, [
        "若 `d` 整除 `b` 且 `d` 整除 `r`（`r = a % b`）。",
        "由 **`a = q × b + r`** 的线性组合性质，",
        "`d` 也必整除 `a` → 右边集合包含于左边集合！",
    ], size=19.0, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_callout(s, 64, 568, 1152, 74, "当 `b` 减到 `0` 时，`gcd(a, 0) = a`，此时 **`a` 就是原两数的最大公约数**！", tone="mint", size=21)
    add_footer(s, 30, TOTAL, LABEL, size=15)


def slide_31_euclid_complexity(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · GCD 复杂度", "步数分析：为什么只需 `O(log min(a, b))`？", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 286, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 180, 512, "1", "核心引理：每取模 1 次至少减半", tone="sky", r=19, num_size=17, title_size=22)
    add_bullets(s, 90, 236, 508, 182, [
        "假设 `a ≥ b > 0`，看余数 `r = a % b`：",
        "情况 1：若 **`b ≤ a / 2`**，则 `r < b ≤ a / 2`。",
        "情况 2：若 **`b > a / 2`**，则 `r = a - b < a / 2`！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 656, 154, 560, 286, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 180, 512, "2", "两步之后，较小值必减半", tone="mint", r=19, num_size=17, title_size=22)
    add_bullets(s, 682, 236, 508, 182, [
        "原状态：`(a, b)` → 1 步后：`(b, a % b)`。",
        "再走 1 步：`(a % b, b % (a % b))`。",
        "`a % b < a / 2`，因此**每 2 步数值至少缩小一半**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 64, 468, 1152, 170, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 490, 1092, 34, "跑得有多快？最坏情况是相邻斐波那契数！", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 94, 536, 1092, 82,
        "即使 `a, b ≤ 10^{18}`（`long long` 极限），最多也只要约 **`2 × log_{2}(10^{18}) ≈ 120` 步**！\n比试除法快了整整十亿倍 —— 写进程序里几乎等同于 `O(1)` 瞬间返回！",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_gcd_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · GCD 手推", "逐行手推 `gcd(48, 18)` 与自动交换演示", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 340,
        headers=["步骤", "`a`", "`b`", "`a % b`", "下一轮调用 / 返回"],
        rows=[
            ["1", "`48`", "`18`", "`12`", "`gcd(18, 12)`"],
            ["2", "`18`", "`12`", "`6`", "`gcd(12, 6)`"],
            ["3", "`12`", "`6`", "`0`", "`gcd(6, 0)`"],
            ["4", "`6`", "`0`", "—", "`b == 0`，返回 **`6`**！"],
        ],
        col_widths=[100, 140, 140, 160, 612],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "sky", "mint"],
    )

    add_card(s, 64, 526, 1152, 118, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 542, 1088, 86,
        "如果初始 **`a < b`** 怎么办？不用自己写 `swap`！\n看 **`gcd(18, 48)`**：第 1 步 `18 % 48 = 18`，立刻自动变成 **`gcd(48, 18)`**，结果照样是 **`6`**！",
        size=20, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_33_gcd_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · GCD 代码模板", "递归版 vs 迭代版 `gcd` C++17 模板", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, GCD_LCM_CODE[3:17],
        title="gcd_template.cpp (递归 + 迭代)", hl_lines=[3, 7, 9, 10, 11],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=4, title_size=16, h=466,
    )
    _add_dual_cards(
        s, 770, 152, 446, 466, 20,
        ("1", "递归版：竞赛最爱", [
            "1 行：`b == 0 ? a : gcd(b, a % b)`。",
            "最多递归 `~120` 层，绝不爆栈。",
            "或直接用库函数 `__gcd`（GCC）。",
        ], "sky"),
        ("2", "迭代版：零栈开销", [
            "只需 `while (b != 0)` + 临时变量 `t`。",
            "注意边界：**`gcd(0, 7) = 7`**。",
            "若输入含负数，先取绝对值再算！",
        ], "mint"),
        bullet_size=19.0,
    )
    add_footer(s, 33, TOTAL, LABEL, size=15)


def slide_34_lcm_overflow(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 最小公倍数 LCM", "防溢出铁律：永远先除后乘 `a / gcd * b`", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 266, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 174, 512, "×", "错误写法：先乘后除（爆炸！）", tone="pink", r=18, num_size=17, title_size=22)
    add_code_box(
        s, 90, 226, 508,
        [
            "ll lcmBad(ll a, ll b)",
            "{",
            "    return a * b / gcd(a, b);",
            "}",
        ],
        title="bad_lcm.cpp", hl_lines=[3],
        size_px=18.0, line_h_px=29.0, head_h=34, pad_y=12, show_ln=False, title_size=16,
    )

    add_card(s, 656, 152, 560, 266, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "√", "正确写法：先除后乘（安全！）", tone="mint", r=18, num_size=17, title_size=22)
    add_code_box(
        s, 682, 226, 508,
        [
            "ll lcm(ll a, ll b)",
            "{",
            "    return a / gcd(a, b) * b;",
            "}",
        ],
        title="safe_lcm.cpp", hl_lines=[3],
        size_px=18.0, line_h_px=29.0, head_h=34, pad_y=12, show_ln=False, title_size=16,
    )

    add_card(s, 64, 448, 1152, 194, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 470, 1092, 34, "血淋淋的反例：`a = 10^{10}, b = 10^{10}`（正确结果本该是 **`10^{10}`**！）", size=22, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 516, 1092, 108, [
        "**先乘**：`a × b = 10^{20}`，超出 `long long` 上限 **`9.22 × 10^{18}`** → 溢出成负数/垃圾值！",
        "**先除**：`(a / gcd) × b = (10^{10} / 10^{10}) × 10^{10} =` **`10^{10}`**（`gcd` 必整除 `a`，无余数损耗！）。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_35_p1029_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 分析", "洛谷 P1029：最大公约数和最小公倍数问题", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 272, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 178, 512, "1", "题目要求与官方样例", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 232, 508, 176, [
        "输入两个正整数 **`x0, y0`**。",
        "求有多少对**有序正整数 `(P, Q)`** 满足：",
        "`gcd(P, Q) = x0` 且 `lcm(P, Q) = y0`。",
        "样例 `3 60` → **`4`** 对。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 656, 152, 560, 272, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 680, 178, 512, "2", "三步漂亮代数转化！", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 232, 508, 176, [
        "因 `P×Q = x0×y0`，`y0 % x0 != 0` 输出 `0`！",
        "令 **`k = y0 / x0`**，设 `P = a·x0, Q = b·x0`。",
        "条件等价于：**`a × b = k`** 且 **`gcd(a, b) = 1`**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)

    add_callout(
        s, 64, 456, 1152, 180,
        "枚举优化：从 `a = 1` 枚举到 **`√k`**，复杂度瞬间降为 **`O(√k log k)`**！\n当 `k % a == 0` 令 `b = k / a`，若 **`gcd(a, b) == 1`**：\n`a != b` 时 `(a, b)` 和 `(b, a)` 是两对 → **`ans += 2`**；  `a == b` 时只算 1 对 → **`ans += 1`**！",
        tone="mint", size=20.5,
    )
    add_footer(s, 35, TOTAL, LABEL, size=15)


def slide_36_p1029_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 手推", "手推样例 `3 60` 与两个必测边界", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 344,
        headers=["`x0, y0`", "`k = y0 / x0`", "枚举约数对 `(a, b)`", "`gcd(a, b)`", "答案贡献"],
        rows=[
            ["`3, 60`", "`20`", "`(1, 20)`", "`1`（互质）", "`ans += 2` → `(3,60), (60,3)`"],
            ["`3, 60`", "`20`", "`(2, 10)`", "`2`（不互质）", "跳过！"],
            ["`3, 60`", "`20`", "`(4, 5)`", "`1`（互质）", "`ans += 2` → `(12,15), (15,12)`"],
            ["`5, 5`", "`1`", "`(1, 1)`", "`1`（且 `a == b`）", "`ans += 1`（不是 2！）"],
        ],
        col_widths=[140, 160, 232, 200, 420],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "pink", "mint", "amber"],
    )

    add_callout(
        s, 64, 536, 1152, 102,
        "再核对无解边界 **`x0 = 4, y0 = 10`**：因为 `10 % 4 != 0`，`lcm` 不是 `gcd` 的倍数，直接输出 **`0`**！\n`3 60` 最终 `ans = 2 + 2 =` **`4`**；`5 5` 最终 **`ans = 1`**！",
        tone="sky", size=20.5,
    )
    add_footer(s, 36, TOTAL, LABEL, size=15)


def slide_37_p1029_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (1/2)", "P1029 完整代码：`gcd` 函数与无解特判", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1029_CODE[0:16],
        title="p1029_gcd_lcm.cpp (1/2)", hl_lines=[6, 12, 14, 15],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=16, h=492,
    )
    _add_dual_cards(
        s, 770, 152, 446, 492, 18,
        ("1", "无解特判不可省", [
            "若 `y % x != 0`，",
            "不存在任何满足条件的 `(P, Q)`。",
            "直接打印 `0` 并 `return 0;`！",
        ], "pink"),
        ("2", "为什么开 `long long`？", [
            "虽然 `x, y ≤ 10^{5}` 时 `int` 够用，",
            "习惯性用 **`ll`** 防止更大变式题溢出！",
            "模板统一，省心不易错。",
        ], "sky"),
        bullet_size=19.0,
    )
    add_footer(s, 37, TOTAL, LABEL, size=15)


def slide_38_p1029_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (2/2)", "P1029 完整代码：枚举约数与 `a == b` 计 1", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P1029_CODE[16:],
        title="p1029_gcd_lcm.cpp (2/2)", hl_lines=[1, 2, 6, 7, 8],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=17, title_size=16, h=446,
    )
    _add_dual_cards(
        s, 770, 152, 446, 446, 18,
        ("1", "枚举上界防溢出", [
            "写 **`a <= k / a`**，别写 `a * a <= k`。",
            "由 `k % a == 0` 得 `b = k / a`，",
            "此时一定有 `a ≤ b`！",
        ], "sky"),
        ("2", "互质且对称加权", [
            "只有 `gcd(a, b) == 1` 才能保证",
            "还原出的 `(P, Q)` 最大公约数恰好是 `x0`！",
            "`a == b` 加 `1`，否则加 `2`。",
        ], "mint"),
        bullet_size=19.0,
    )
    add_callout(s, 64, 614, 1152, 48, "总时间复杂度：**`O(√(y0 / x0) log(y0 / x0))`**，毫秒级 AC！", tone="mint", size=19.5)
    add_footer(s, 38, TOTAL, LABEL, size=15)


# =====================================================================
# 07 同余运算与负数取模规则（Slides 39–41）
# =====================================================================
def slide_39_congruence_rules(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 同余基础", "同余定义与加/减/乘三大同余律", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 86, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 96, 166, 1088, 58,
        "**定义**：若 `a` 和 `b` 除以正整数 `m` 的余数相同，记作 **`a ≡ b (mod m)`**（等价于 `m` 整除 `a - b`）。",
        size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_table(
        s, 64, 266, 1152, 272,
        headers=["运算", "同余公式", "实战防错细节"],
        rows=[
            ["**加法**", "`(a + b) % m = (a % m + b % m) % m`", "可边加边取模，防爆 `long long`"],
            ["**减法**", "`(a - b) % m = (a % m - b % m + m) % m`", "务必 **`+ m`** 防止结果变成负数！"],
            ["**乘法**", "`(a × b) % m = ((a % m) × (b % m)) % m`", "乘积可达 `10^{18}`，先转 `1LL * a * b`"],
            ["**幂运算**", "`a^{k} % m = ((a % m)^{k}) % m`", "配合快速幂，底数先取模防溢出"],
        ],
        col_widths=[140, 560, 452],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "amber", "violet", None],
    )

    add_callout(
        s, 64, 566, 1152, 74,
        "日常直觉：12 小时制时钟就是 **`mod 12`** —— `10 点 + 5 小时 ≡ 3 点 (mod 12)`！",
        tone="sky", size=20.5,
    )
    add_footer(s, 39, TOTAL, LABEL, size=15)


def slide_40_congruence_no_div(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 除法禁忌", "绝对警告：除法不能直接拆开取模！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 300, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 178, 512, "×", "反例 1：`(6 / 2) mod 4`", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 90, 236, 508, 190, [
        "先除再取模：`(6 / 2) % 4 =` **`3`**。",
        "先模再除：`(6%4) / (2%4) = 2/2 =` **`1`**。",
        "**`3 ≠ 1`**！直接拆开彻底算错！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 656, 152, 560, 300, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 178, 512, "×", "反例 2：`(10 / 2) mod 7`", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 682, 236, 508, 190, [
        "先除再取模：`(10 / 2) % 7 =` **`5`**。",
        "先模再除：`(10%7) / (2%7) = 3/2 =` **`1`**。",
        "**`5 ≠ 1`**！整数除法还会直接丢掉小数！",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 64, 480, 1152, 160, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 502, 1088, 34, "那模意义下的除法到底怎么算？—— 预告第 29 讲「乘法逆元」！", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(
        s, 96, 548, 1088, 72,
        "除以 `b` 等价于乘上 `b` 的**乘法逆元** `b^{-1}`（满足 `b × b^{-1} ≡ 1 (mod m)`）！\n例如 `mod 7` 下 `2 × 4 = 8 ≡ 1`，所以 **`10 / 2 ≡ 10 × 4 = 40 ≡ 5 (mod 7)`**，完美对齐！",
        size=19.5, color=T.TEXT, line_spacing=1.38,
    )
    add_footer(s, 40, TOTAL, LABEL, size=15)


def slide_41_neg_mod(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 负数取模陷阱", "为什么 C++ 里 `(-1) % 5 == -1` 而不是 `4`？", kicker_size=18, title_size=38)

    add_table(
        s, 64, 154, 608, 286,
        headers=["表达式", "数学余数", "C++ 结果", "安全？"],
        rows=[
            ["`7 % 5`", "`2`", "`2`", "安全"],
            ["`(-1) % 5`", "**`4`**", "**`-1`**", "危险"],
            ["`(-7) % 5`", "**`3`**", "**`-2`**", "危险"],
            ["`(-5) % 5`", "`0`", "`0`", "安全"],
        ],
        col_widths=[164, 152, 152, 140],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "pink", "pink", "mint"],
    )

    add_code_box(
        s, 696, 154, 520, SAFE_MOD_CODE[4:8] + [
            "// 减法防负数标准写法",
            "ans = (ans - x % m + m) % m;",
        ],
        title="safe_mod.cpp", hl_lines=[3, 6],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=12, show_ln=False, title_size=16, h=286,
    )

    add_callout(
        s, 64, 474, 1152, 166,
        "原因：C++ 标准规定**整除向 0 取整**，所以 `a % m` 的符号与被除数 `a` 相同！\n用 **`((a % m) + m) % m`** 后，结果一定稳稳落在 **`[0, m - 1]`**：\n`(-1 % 5 + 5) % 5 = (-1 + 5) % 5 =` **`4`**；   `(2 % 5 + 5) % 5 = 7 % 5 =` **`2`**！",
        tone="sky", size=20,
    )
    add_footer(s, 41, TOTAL, LABEL, size=15)


# =====================================================================
# 08 工具箱、避坑卡与总结题单（Slides 42–45）
# =====================================================================
def slide_42_toolbox(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 工具箱速查", "一张汇总页带走第 28 讲全部模板与复杂度", kicker_size=18, title_size=38)

    add_table(
        s, 64, 150, 1152, 240,
        headers=["素数与分解模板", "复杂度", "核心关键句"],
        rows=[
            ["试除法判素数", "`O(√n)`", "`if (n < 2) return false; i <= n / i`"],
            ["埃氏筛", "`O(n log log n)`", "`if (i <= n / i) for (j = i * i; ...)`"],
            ["欧拉线性筛", "`O(n)`", "`if (i % primes[j] == 0) break;`"],
            ["质因数分解", "`O(√n)`", "`while (n % i == 0) ...` + `if (n > 1)`"],
        ],
        col_widths=[240, 220, 692],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", "amber"],
    )

    add_table(
        s, 64, 414, 1152, 194,
        headers=["GCD / LCM / 取模", "复杂度", "核心关键句"],
        rows=[
            ["欧几里得 GCD", "`O(log min)`", "`b == 0 ? a : gcd(b, a % b)`"],
            ["安全 LCM", "`O(log min)`", "`a / gcd(a, b) * b`（先除后乘）"],
            ["负数安全取模", "`O(1)`", "`((a % m) + m) % m`（除法等逆元）"],
        ],
        col_widths=[240, 220, 692],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["violet", "amber", "pink"],
    )

    add_callout(s, 64, 620, 1152, 42, "建议：把这 7 个短函数整理进个人模板文件，做数论题直接调用！", tone="sky", size=18.5)
    add_footer(s, 42, TOTAL, LABEL, size=15)


def slide_43_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (1/2)", "常见避坑卡：判素数、线性筛与质因数分解", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "循环写 `i * i <= n` 或漏判 `n < 2`",
        "`i * i` 超过 `int` 上限\n或忘了 0 和 1 不是素数",
        "`n = 2147483647` 变负\n`isPrime(1)` 误返 `true`",
        "`if (n < 2) return false;`\n`i <= n / i`",
        "特判小于二\n除法判上界",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "线性筛忘写 `break` 或漏判越界",
        "手快漏掉 `break` 或\n没写 `primes[j] <= n / i`",
        "合数被反复筛退化\n甚至乘积溢出段错误",
        "`primes[j] <= n / i`\n`if (i % p == 0) break;`",
        "先防乘法炸\n整除立刻停",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "质因数分解漏写 `if (n > 1)`",
        "以为循环结束时\n`n` 一定已经除成 `1`",
        "`n = 14` 除掉 `2` 后\n直接丢掉最大质因子 `7`",
        "`if (n > 1)`\n`    cout << n << ' ' << 1;`",
        "循环刚退出\n必查大于一",
        tone="violet",
    )
    add_footer(s, 43, TOTAL, LABEL, size=15)


def slide_44_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (2/2)", "常见避坑卡：LCM、P1029 与模运算", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "LCM 先乘后除导致 `ll` 溢出",
        "直接照抄数学公式\n`a * b / gcd(a, b)`",
        "`a = b = 10^{10}` 时\n`a * b = 10^{20}` 爆 `ll`",
        "`return a / gcd(a, b) * b;`",
        "LCM 防溢出\n永远先除乘",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "P1029 漏无解或 `a == b` 多算",
        "未判 `y % x != 0`\n或统一写 `ans += 2`",
        "`4 10` 算错非 0\n`5 5` 误输出 `2` 对",
        "`if (y % x) cout << 0;`\n`ans += (a == b ? 1 : 2);`",
        "先判能整除\n相等只算一",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "负数直接 `% m` 或除法直接取模",
        "忘记 C++ 向 0 取整\n或套用加减法取模公式",
        "`(-1) % 5 == -1` 越界\n`(6/2)%4 != 2/2`",
        "`((a % m) + m) % m`\n除法改乘乘法逆元",
        "防负加再模\n除法等逆元",
        tone="sky",
    )
    add_footer(s, 44, TOTAL, LABEL, size=15)


def slide_45_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 总结与题单", "一页回顾第 28 讲 & 课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "本讲四大核心口诀", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 316, [
        "**筛法**：`i % p == 0` 立刻 `break`，严格 `O(n)`。",
        "**分解**：除尽 `i` 防合数，收尾必判 **`if (n > 1)`**。",
        "**GCD/LCM**：`gcd(b, a%b)`；LCM 先除后乘。",
        "**取模**：禁直接除；防负 `((a%m)+m)%m`。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.34)

    add_card(s, 656, 152, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "第 28 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 682, 224, 508, 286,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3383", "线性筛素数", "欧拉筛 `O(n)` + 快读"],
            ["P1029", "GCD 与 LCM", "转化 + `gcd` 枚举"],
            ["P1075", "质因数分解", "分解入门模板"],
            ["P1217", "回文质数", "筛法 + 回文判定"],
            ["P1835", "素数密度", "区间筛进阶挑战"],
        ],
        col_widths=[104, 176, 228],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 684, 522, 504, 34,
        "下一讲（第 29 讲）：**进阶数论（exgcd / 逆元 / 组合数）**",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(s, 64, 588, 1152, 62, "打牢基础数论地基，下一讲我们将用扩展欧几里得与费马小定理彻底攻克模意义下的除法！", tone="mint", size=20.5)
    add_footer(s, 45, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_divisibility,
        slide_04_prime_intro,
        slide_05_is_prime_code,
        slide_06_all_divisors,
        slide_07_all_divisors_code,
        slide_08_sieve_idea,
        slide_09_eratos_visual,
        slide_10_eratos_code,
        slide_11_eratos_complexity,
        slide_12_euler_idea,
        slide_13_euler_proof_unique,
        slide_14_euler_proof_complete,
        slide_15_euler_trace_1,
        slide_16_euler_trace_2,
        slide_17_sieve_compare,
        slide_18_p3383_intro,
        slide_19_p3383_code_1,
        slide_20_p3383_code_2,
        slide_21_p3383_code_3,
        slide_22_fta_theory,
        slide_23_factorize_why,
        slide_24_factorize_code_1,
        slide_25_factorize_code_2,
        slide_26_divisor_count_sum,
        slide_27_divisor_formula_trace,
        slide_28_divisor_code,
        slide_29_gcd_intro,
        slide_30_euclid_proof,
        slide_31_euclid_complexity,
        slide_32_gcd_trace,
        slide_33_gcd_code,
        slide_34_lcm_overflow,
        slide_35_p1029_intro,
        slide_36_p1029_trace,
        slide_37_p1029_code_1,
        slide_38_p1029_code_2,
        slide_39_congruence_rules,
        slide_40_congruence_no_div,
        slide_41_neg_mod,
        slide_42_toolbox,
        slide_43_pitfalls_1,
        slide_44_pitfalls_2,
        slide_45_summary,
    ]:
        fn(prs)
    assert len(prs.slides) == TOTAL, f"Expected {TOTAL} slides, got {len(prs.slides)}"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
