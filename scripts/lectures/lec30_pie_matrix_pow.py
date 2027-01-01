"""生成第 30 讲 PPTX：容斥原理与矩阵快速幂（CinnamoFan 天空浅蓝白主题，43 页课堂投影大字版）.

设计铁律：
- 严守 PPTX_DESIGN_SPEC.md：1280x720 px、双字体零回落、原生 OpenXML 上下标、
  主卡间距 16-24 px、内部元素间距 >= 8-12 px、图示科学严谨性三查、代码 >= 17.5 px 且高亮精准对齐。
- 严守 CPP_STYLE_SPEC.md：Allman 大括号、4 空格缩进、Vim = 空格、函数间零空行、
  typedef long long ll;、Maxn、i++、显式 return 0;、朴素易懂 C++17。
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from ppt_kit import theme as T
from ppt_kit.components import (
    add_formula,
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
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 30 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "30-容斥原理与矩阵快速幂.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 5 个完整 C++17 程序（幻灯片分段展示 + 独立提取 g++-15 编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数之间零空行
# =====================================================================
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

P1595_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 20",
    "using namespace std;",
    "typedef long long ll;",
    "ll d[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    d[0] = 1;",
    "    d[1] = 0;",
    "    d[2] = 1;",
    "    for (int i = 3; i <= n; i++)",
    "        d[i] = (i - 1) * (d[i - 1] + d[i - 2]);",
    "    cout << d[n] << '\\n';",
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

P1939_CODE = [
    "#include <bits/stdc++.h>",
    "#define MOD 1000000007",
    "using namespace std;",
    "typedef long long ll;",
    "struct Mat",
    "{",
    "    ll a[3][3];",
    "};",
    "Mat mul(const Mat &x, const Mat &y)",
    "{",
    "    Mat c = {};",
    "    for (int i = 0; i < 3; i++)",
    "        for (int k = 0; k < 3; k++)",
    "            for (int j = 0; j < 3; j++)",
    "            {",
    "                ll t = x.a[i][k] * y.a[k][j] % MOD;",
    "                c.a[i][j] = (c.a[i][j] + t) % MOD;",
    "            }",
    "    return c;",
    "}",
    "Mat mpow(Mat base, ll b)",
    "{",
    "    Mat res = {{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}};",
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
    "    int T;",
    "    cin >> T;",
    "    while (T--)",
    "    {",
    "        ll n;",
    "        cin >> n;",
    "        if (n <= 3)",
    "        {",
    "            cout << 1 << '\\n';",
    "            continue;",
    "        }",
    "        Mat base = {{{1, 0, 1}, {1, 0, 0}, {0, 1, 0}}};",
    "        Mat res = mpow(base, n - 3);",
    "        ll ans = (res.a[0][0] + res.a[0][1] + res.a[0][2]) % MOD;",
    "        cout << ans << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

BOUND_PIE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200",
    "#define MOD 1000000007",
    "using namespace std;",
    "typedef long long ll;",
    "ll C[Maxn + 5][Maxn + 5];",
    "void init(int n)",
    "{",
    "    for (int i = 0; i <= n; i++)",
    "    {",
    "        C[i][0] = 1;",
    "        for (int j = 1; j <= i; j++)",
    "            C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % MOD;",
    "    }",
    "}",
    "int main()",
    "{",
    "    int k, s;",
    "    cin >> k >> s;",
    "    vector<int> lim(k);",
    "    for (int i = 0; i < k; i++)",
    "        cin >> lim[i];",
    "    init(s + k);",
    "    ll ans = 0;",
    "    for (int mask = 0; mask < (1 << k); mask++)",
    "    {",
    "        int need = s, cnt = 0;",
    "        for (int i = 0; i < k; i++)",
    "            if ((mask >> i) & 1)",
    "            {",
    "                need -= (lim[i] + 1);",
    "                cnt++;",
    "            }",
    "        if (need < 0)",
    "            continue;",
    "        ll ways = C[need + k - 1][k - 1];",
    "        if (cnt & 1)",
    "            ans = (ans - ways + MOD) % MOD;",
    "        else",
    "            ans = (ans + ways) % MOD;",
    "    }",
    "    cout << ans << '\\n';",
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


def _draw_mat(slide, x, y, vals, tone="sky", cell_w=64, cell_h=48, gap=6, text_size=20, cell_tones=None):
    rows = len(vals)
    cols = len(vals[0])
    total_w = cols * cell_w + (cols - 1) * gap
    total_h = rows * cell_h + (rows - 1) * gap
    bc = T.TONES[tone]["strong"]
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
            is_hl = bool(cell_tones and (r, c) in cell_tones)
            add_rect(slide, cx, cy, cell_w, cell_h, fill=ctn["fill"], border=ctn["strong"] if is_hl else ctn["border"], border_w=2.0 if is_hl else 1.3, radius=8)
            add_text(
                slide, cx, cy, cell_w, cell_h, str(vals[r][c]),
                size=text_size, color=ctn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
            )


def _add_alpha_circle(slide, cx, cy, r, fill_hex, border_hex, border_w=2.4, alpha_val=26000):
    shp = add_circle(slide, cx, cy, r, fill=fill_hex, border=border_hex, border_w=border_w)
    srgb = shp._element.spPr.find(qn("a:solidFill")).find(qn("a:srgbClr"))
    if srgb is not None:
        srgb.append(parse_xml(f'<a:alpha {nsdecls("a")} val="{alpha_val}"/>'))
    return shp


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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 30 讲", tone="sky", size=17)

    add_text(s, 72, 196, 636, 144, "容斥原理\n与矩阵快速幂", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 356, 620, 36, "Inclusion-Exclusion  ·  Matrix Exponentiation", size=20, color=T.PRIMARY, bold=True, latin_family=T.F_CODE, line_spacing=1.0)
    add_rect(s, 72, 408, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 432, 608, 86,
        "全新独立扩展的一讲：彻底讲透韦恩图奇加偶减、错排与上界隔板容斥，以及 `O(k^{3} log n)` 矩阵加速与图上路径计数。",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )
    add_chip(s, 72, 544, 184, 42, "韦恩图 & 错排", tone="sky", size=16.5)
    add_chip(s, 272, 544, 196, 42, "洛谷 P1962 / P1939", tone="violet", size=16.5)
    add_chip(s, 484, 544, 180, 42, "邻接矩阵 A^{k}", tone="mint", size=16.5)
    add_text(s, 72, 640, 640, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED, line_spacing=1.0)

    # 右侧预览卡：上半 3 集韦恩图 + 下半 2x2 转移矩阵
    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 766, 148, 420, 30, "双核引擎预览", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 上：迷你三集韦恩图
    add_rect(s, 772, 192, 408, 182, fill=T.BG, border=T.CARD_BORDER, border_w=1.2, radius=14)
    _add_alpha_circle(s, 944, 266, 46, T.TONES["sky"]["strong"], T.TONES["sky"]["strong"], 2.0, 26000)
    _add_alpha_circle(s, 1008, 266, 46, T.TONES["pink"]["strong"], T.TONES["pink"]["strong"], 2.0, 26000)
    _add_alpha_circle(s, 976, 314, 46, T.TONES["mint"]["strong"], T.TONES["mint"]["strong"], 2.0, 26000)
    add_text(s, 956, 272, 40, 28, "1", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 790, 204, 150, 26, "容斥原理 PIE", size=16.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 1044, 336, 126, 26, "奇加偶减", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, line_spacing=1.0)

    # 下：迷你斐波那契矩阵幂
    add_rect(s, 772, 394, 408, 174, fill=T.BG, border=T.CARD_BORDER, border_w=1.2, radius=14)
    add_text(s, 790, 406, 220, 26, "矩阵快速幂 T^{n}", size=16.5, color=T.TONES["violet"]["text"], bold=True, line_spacing=1.0)
    _draw_mat(s, 818, 454, [[1, 1], [1, 0]], tone="violet", cell_w=46, cell_h=40, gap=6, text_size=18)
    add_text(s, 944, 434, 42, 30, "n-2", size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    add_arrow(s, 956, 496, 1004, 496, color=T.TONES["mint"]["strong"], width_px=2.5)
    add_flow_node(s, 1012, 458, 148, 76, "O(k^{3} log n)", "直达 10^{18}!", tone="mint", title_size=17.5, sub_size=16)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "两大模块彻底独立扩讲：既讲原理也练建模", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 386, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 182, 508, "01", "容斥原理深度专题", tone="sky", r=19, num_size=17, title_size=23.5)
    add_chip(s, 90, 236, 142, 34, "第 03–18 页", tone="sky", size=16)
    add_bullets(s, 90, 290, 508, 226, [
        "二/三集合韦恩图逐区验证「每个元素恰计 1 次」",
        "`k` 集合二进制 `mask` 枚举与 `lcm` 溢出早停",
        "**扩展 I**：补集转化与错位排列 `D(n)`（P1595）",
        "**扩展 II**：带上界隔板法 + 容斥计数（铺垫 P1450）",
    ], size=19.0, space_after=14, line_spacing=1.34)

    add_card(s, 656, 156, 560, 386, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 682, 182, 508, "02", "矩阵乘法与矩阵快速幂", tone="violet", r=19, num_size=17, title_size=23.5)
    add_chip(s, 682, 236, 142, 34, "第 19–39 页", tone="violet", size=16)
    add_bullets(s, 682, 290, 508, 226, [
        "行列点乘网格图、结合律、单位阵与非交换反例",
        "斐波那契 `mpow(T, 5)` 二进制连乘全程追踪（**P1962**）",
        "**扩展 III**：三阶递推 `3×3` 转移矩阵（**P1939**）",
        "**扩展 IV**：邻接矩阵 `A^{k}` = 恰好 `k` 步路径数！",
    ], size=19.0, bullet_color=T.TONES["violet"]["strong"], space_after=14, line_spacing=1.34)

    add_callout(
        s, 64, 568, 1152, 78,
        "第 40–43 页为**六大避坑卡 + 总结题单**；本讲也是 Stage 3（`24–30` 讲）数论与组合模块的收官之作！",
        tone="mint", size=20.0,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 03–18: 模块一 · 容斥原理深度教学
# =====================================================================
def slide_03_pie_two_sets(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 容斥原理", "二集合容斥：中间重叠部分算了两遍，减一次就好！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 620, 408, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 564, 30, "韦恩图贡献核算：确保每个区域最终被计 **恰好 1 次**", size=19.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 先画半透明圆，再放标签
    _add_alpha_circle(s, 300, 368, 128, T.TONES["sky"]["strong"], T.TONES["sky"]["strong"], 2.6, 26000)
    _add_alpha_circle(s, 448, 368, 128, T.TONES["pink"]["strong"], T.TONES["pink"]["strong"], 2.6, 26000)
    # 集合外标题
    add_text(s, 176, 206, 120, 30, "集合 A", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, 452, 206, 120, 30, "集合 B", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    # 三区精确标注
    add_text(s, 198, 336, 114, 64, "仅 A\n计 +1", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3)
    add_text(s, 436, 336, 114, 64, "仅 B\n计 +1", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.3)
    add_rect(s, 326, 326, 96, 84, fill=T.WHITE, border=T.TONES["violet"]["strong"], border_w=1.8, radius=12)
    add_text(s, 328, 328, 92, 80, "A 与 B 交\n1+1-1=1", size=16.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)
    add_text(s, 120, 514, 508, 28, "全集 U = {1..100}：|A| = 被 2 整除，|B| = 被 3 整除", size=17, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_card(s, 708, 154, 508, 192, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 734, 176, 456, "1", "二集合公式", tone="sky", r=18, num_size=16.5, title_size=22)
    add_rect(s, 734, 232, 456, 56, fill=T.WHITE, border=T.TONES["sky"]["border"], border_w=1.4, radius=10)
    add_formula(s, 744, 230, 436, 60, r"|A \cup B| = |A| + |B| - |A \cap B|", size=20.5, color=T.PRIMARY_DARK, preview_text="|A U B| = |A| + |B| - |A n B|")
    add_text(s, 734, 298, 456, 32, "核心口诀：**先全加上，重叠的扣回一遍！**", size=18.5, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_card(s, 708, 370, 508, 192, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 734, 392, 456, "2", "手算验证（1..100 被 2 或 3 整除）", tone="mint", r=18, num_size=16.5, title_size=21.5)
    add_bullets(s, 734, 442, 456, 114, [
        "`|A| = 100 / 2 = 50`，`|B| = 100 / 3 = 33`。",
        "`|A 交 B| = 100 / 6 = 16`（向下取整）。",
        "答案：`50 + 33 - 16 =` **`67`**！√",
    ], size=18.0, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.22)

    add_callout(s, 64, 586, 1152, 64, "注意：求「同时满足 A 和 B」时，**divisor 取 `lcm(a, b)`** 而非盲目相乘（如 `lcm(4, 6) = 12 ≠ 24`）！", tone="amber", size=19.5)
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_pie_three_sets(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 容斥原理", "三集合容斥：奇加偶减，7 个互不重叠区域全等于 1！", kicker_size=18, title_size=38)

    # 左侧：宽敞干净的 3 集合韦恩图（直接展示 1..100 模 2/3/5 的真实互不相交计数！）
    add_card(s, 64, 152, 616, 422, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 90, 168, 564, 28, "真实分布图：1..100 中被 2(A)、3(B)、5(C) 整除", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 三个对称圆（半径 106，圆心距合理确保 7 个区宽敞清晰）
    _add_alpha_circle(s, 312, 316, 108, T.TONES["sky"]["strong"], T.TONES["sky"]["strong"], 2.4, 22000)
    _add_alpha_circle(s, 432, 316, 108, T.TONES["pink"]["strong"], T.TONES["pink"]["strong"], 2.4, 22000)
    _add_alpha_circle(s, 372, 416, 108, T.TONES["mint"]["strong"], T.TONES["mint"]["strong"], 2.4, 22000)

    # 圆外标题
    add_text(s, 108, 200, 120, 28, "A (÷2): 50", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, 514, 200, 120, 28, "B (÷3): 33", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, 304, 530, 136, 28, "C (÷5): 20", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 7 个互不重叠区域（已校验：27+14+7+13+7+3+3 = 74）
    regions = [
        (264, 290, "27", "sky"),
        (480, 290, "14", "pink"),
        (372, 474, "7", "mint"),
        (372, 276, "13", "violet"),
        (308, 392, "7", "amber"),
        (436, 392, "3", "amber"),
        (372, 352, "3", "white"),
    ]
    for rx, ry, txt, tone in regions:
        tn = T.TONES[tone]
        add_rect(s, rx - 22, ry - 16, 44, 32, fill=T.WHITE if tone == "white" else tn["fill"], border=tn["strong"], border_w=1.8 if txt == "3" and tone == "white" else 1.2, radius=10)
        add_text(s, rx - 22, ry - 16, 44, 32, txt, size=16.5, color=T.TEXT if tone == "white" else tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 右侧：公式与 3 类区域被计次数核验表
    add_card(s, 704, 152, 512, 166, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 730, 170, 460, 28, "三集合容斥公式（奇加偶减）", size=20.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_formula(
        s, 720, 204, 480, 102,
        r"\begin{aligned}|A \cup B \cup C| &= |A| + |B| + |C| - |A \cap B| \\ &\quad - |A \cap C| - |B \cap C| + |A \cap B \cap C|\end{aligned}",
        size=16.5, color=T.TEXT,
        preview_text="|A U B U C| = |A|+|B|+|C| - |A n B|-|A n C|-|B n C| + |A n B n C|",
    )

    add_card(s, 704, 340, 512, 234, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 730, 358, 460, 28, "被计次数严格验算（二项式展开！）", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_table(
        s, 726, 396, 468, 158,
        headers=["元素属于几集", "+单集", "-两交", "+三交", "总计"],
        rows=[
            ["仅 1 个集合", "+1", "0", "0", "**1** √"],
            ["恰 2 个集合", "+2", "-1", "0", "**1** √"],
            ["全部 3 个集合", "+3", "-3", "+1", "**1** √"],
        ],
        col_widths=[140, 86, 86, 86, 70],
        header_size=16.0, cell_size=17.0,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["sky", "amber", "mint"],
    )

    add_callout(s, 64, 594, 1152, 56, "图中 7 区相加：`27 + 14 + 7 + 13 + 7 + 3 + 3 =` **`74`**，与容斥公式 `103 - 32 + 3 = 74` 分毫不差！", tone="mint", size=19.0)
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_pie_example_100(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 容斥原理", "手算核对：`1 ~ 100` 中能被 `2` 或 `3` 或 `5` 整除的数", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 340,
        headers=["子集组合", "集合个数 cnt", "符号 (-1)^{cnt-1}", "最小公倍数 lcm", "个数 100/lcm", "带符号贡献"],
        rows=[
            ["{2}, {3}, {5}", "1（奇）", "**+**", "2, 3, 5", "50, 33, 20", "**+103**"],
            ["{2, 3}", "2（偶）", "**-**", "6", "16", "-16"],
            ["{2, 5}", "2（偶）", "**-**", "10", "10", "-10"],
            ["{3, 5}", "2（偶）", "**-**", "15", "6", "-6"],
            ["{2, 3, 5}", "3（奇）", "**+**", "30", "3", "**+3**"],
        ],
        col_widths=[200, 160, 180, 210, 212, 190],
        header_size=17.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=["sky", "pink", "pink", "pink", "mint"],
    )

    add_card(s, 64, 520, 560, 122, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 536, 504, 30, "最终结果（被 2 / 3 / 5 整除）", size=20, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_text(s, 92, 574, 504, 50, "`103 - 16 - 10 - 6 + 3 =` **`74`** 个！√", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_card(s, 656, 520, 560, 122, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 684, 536, 504, 30, "补集反问：与 30 互质的数有几个？", size=20, color=T.TONES["violet"]["text"], bold=True, line_spacing=1.0)
    add_text(s, 684, 574, 504, 50, "`100 - 74 =` **`26`** 个（欧拉函数容斥来源！）", size=20, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_pie_bitmask(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 容斥原理", "推广到 `k` 个集合：用二进制 `mask` 一网打尽全部子集！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 124, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 170, 1088, 30, "通用公式：`k` 个集合一共 **`2^{k} - 1`** 个非空子集，对应整数 `mask` 在 `[1, (1 << k) - 1]` 内！", size=21, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 96, 210, 1088, 48, "第 `i` 位为 **`1`** → 选中第 `i` 个集合；选中的个数 `cnt` 为 **奇数加、偶数减**（奇加偶减）！", size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 7 个非空子集 mask 卡片可视化（k = 3，a = {2, 3, 5}）
    masks = [
        ("001", "{2}", 1, "+", "2"),
        ("010", "{3}", 1, "+", "3"),
        ("011", "{2,3}", 2, "-", "6"),
        ("100", "{5}", 1, "+", "5"),
        ("101", "{2,5}", 2, "-", "10"),
        ("110", "{3,5}", 2, "-", "15"),
        ("111", "{2,3,5}", 3, "+", "30"),
    ]
    cw, gap = 148, 19
    sx = 64
    for i, (bits, sname, cnt, sgn, lcm_v) in enumerate(masks):
        cx = sx + i * (cw + gap)
        tone = "mint" if sgn == "+" else "pink"
        tn = T.TONES[tone]
        add_card(s, cx, 304, cw, 240, tone="white", radius=14, accent_top=tn["strong"])
        add_chip(s, cx + 22, 326, cw - 44, 34, bits, tone="sky", size=17)
        add_text(s, cx + 10, 376, cw - 20, 32, sname, size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx + 10, 416, cw - 20, 28, f"cnt = {cnt}", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
        add_rect(s, cx + 20, 456, cw - 40, 36, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=10)
        add_text(s, cx + 20, 456, cw - 40, 36, f"{sgn} n/{lcm_v}", size=17, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx + 10, 502, cw - 20, 28, "奇加" if sgn == "+" else "偶减", size=16, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_callout(s, 64, 574, 1152, 74, "复杂度：总枚举次数 `O(k · 2^{k})`；一般适用于 **`k ≤ 20`**（若 `k = 20`，`2^{20}` 约 `10^{6}`，轻松秒过！）。", tone="violet", size=19.5)
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_pie_lcm_safe(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 容斥原理", "写容斥必过的生死关：`lcm` 溢出与早停剪枝！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 564, 240, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 178, 510, "×", "直接连乘求 `lcm`：当场爆 `ll` 变负数！", tone="pink", r=18, num_size=17, title_size=21.5)
    add_code_box(s, 88, 232, 516, [
        "// 10 个 10^5 级别的互质数相乘:",
        "cur = cur * a[i] / __gcd(cur, a[i]);",
        "// 中间乘积高达 10^50 >> 9e18 !",
        "// 溢出变负数 -> n / cur 结果全毁!",
    ], title="bad_lcm.cpp", hl_lines=[2], size_px=17.5, line_h_px=27.5, head_h=34, pad_y=10, show_ln=False, title_size=15.5)

    add_card(s, 652, 154, 564, 240, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 678, 178, 510, "√", "除法判超 + 早停剪枝（100% 安全！）", tone="mint", r=18, num_size=17, title_size=21.5)
    add_code_box(s, 676, 232, 516, [
        "ll g = __gcd(cur, a[i]);",
        "if (a[i] / g > n / cur) // 不做乘法!",
        "{ over = true; break; } // 贡献必为 0!",
        "cur = cur / g * a[i];   // 安全 <= n",
    ], title="safe_lcm.cpp", hl_lines=[2, 4], size_px=17.5, line_h_px=27.5, head_h=34, pad_y=10, show_ln=False, title_size=15.5)

    add_card(s, 64, 418, 1152, 148, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 438, 1088, 32, "数学等价证明：为什么 `a[i] / g > n / cur` 绝对不会误判且零溢出？", size=21.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(
        s, 96, 480, 1088, 66,
        "我们需要判断 `cur × (a[i] / g) > n`（一旦成立，后面再怎么乘 `lcm` 都只会更大，`n / lcm` 下取整为 `0`！）。\n"
        "把正整数 `cur` 除到右边变成 **`a[i] / g > n / cur`**（整数下取整）——全程无乘法，**`n = 10^{18}` 也绝不溢出！**",
        size=19, color=T.TEXT, line_spacing=1.36,
    )

    add_callout(s, 64, 588, 1152, 62, "顺便提速：早停 **`break`** 常常能砍掉 80% 的无效 `lcm` 大子集，让程序快好几倍！", tone="amber", size=19.5)
    add_footer(s, 7, TOTAL, LABEL, size=15)


def slide_08_pie_code_1(prs):
    _code_slide_split(
        prs, 8,
        "02 · 完整代码 · pieDivisible.cpp (1/3)",
        "子集枚举外层框架与初始化（行 1–16）",
        PIE_CODE[:16], "pieDivisible.cpp (1/3)", 1, [8, 10, 15],
        ("1", "为什么 `mask` 从 `1` 开始？", [
            "`mask = 0` 表示一个集合都不选（空集）。",
            "空集不能计入「至少被一个整除」。",
            "所以严格写 `for (mask = 1; ...)`。",
        ], "pink"),
        ("2", "每次枚举都要重置 3 个变量", [
            "`cur = 1`：当前选中集合的 `lcm`。",
            "`cnt = 0`：当前选了几个集合。",
            "`over = false`：是否已超过 `n` 早停。",
        ], "sky"),
        code_w=732, size_px=17.6, line_h_px=26.2,
    )


def slide_09_pie_code_2(prs):
    _code_slide_split(
        prs, 9,
        "02 · 完整代码 · pieDivisible.cpp (2/3)",
        "安全 `lcm` 早停与奇加偶减累加（行 17–34）",
        PIE_CODE[16:34], "pieDivisible.cpp (2/3)", 17, [2, 3, 8, 12, 14],
        ("1", "第 18–24 行：防溢出核心", [
            "`g = __gcd(cur, a[i])` 先求公约数。",
            "判 `a[i] / g > n / cur` 防爆 `ll`。",
            "通过后再写 `cur = cur / g * a[i]`。",
        ], "mint"),
        ("2", "第 28–31 行：奇加偶减", [
            "`cnt & 1` 等价于选了奇数个集合 → **`+`**。",
            "偶数个集合 → **`-`**。",
            "若题给 `a[i]` 可能为 `0` 需提前特判。",
        ], "violet"),
        code_w=732, size_px=17.6, line_h_px=25.2,
    )


def slide_10_pie_code_3(prs):
    _code_slide_split(
        prs, 10,
        "02 · 完整代码 · pieDivisible.cpp (3/3)",
        "主函数读入与多组测试验证（行 35–45）",
        PIE_CODE[34:], "pieDivisible.cpp (3/3)", 35, [9],
        ("1", "为什么把容斥单独封装成函数？", [
            "方便复用到「区间 `[L, R]`」查询：",
            "**`solve(R) - solve(L - 1)`** 一行搞定！",
            "代码清晰，也便于写暴力对拍。",
        ], "sky"),
        ("2", "自测样例核对", [
            "`100, {2,3,5}` → **`74`** √。",
            "`100, {4,6}` → **`33`**（25+16-8）√。",
            "`10^{18}` 级别大数同样零溢出 √。",
        ], "mint"),
        code_w=732, size_px=18.0, line_h_px=29.0,
    )


def slide_11_derangement_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 扩展 I · 错位排列", "补集 + 容斥：`n` 封信全装错信封有几种？（P1595）", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 644, 344, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 170, 592, 30, "枚举 `n = 3` 的全部 `3! = 6` 种排列（标红 = 装对位置）", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    perms = [
        ("(1, 2, 3)", "3 个装对", "pink"),
        ("(1, 3, 2)", "仅 1 装对", "amber"),
        ("(3, 2, 1)", "仅 2 装对", "amber"),
        ("(2, 1, 3)", "仅 3 装对", "amber"),
        ("(2, 3, 1)", "全装错 √", "mint"),
        ("(3, 1, 2)", "全装错 √", "mint"),
    ]
    for idx, (ptxt, plbl, ptone) in enumerate(perms):
        r, c = divmod(idx, 3)
        px = 92 + c * 204
        py = 222 + r * 126
        tn = T.TONES[ptone]
        add_rect(s, px, py, 182, 102, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=12)
        add_text(s, px + 8, py + 16, 166, 38, ptxt, size=20.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, px + 8, py + 58, 166, 30, plbl, size=16.5, color=tn["text"], bold=(ptone == "mint"), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 732, 152, 484, 344, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 756, 174, 436, "1", "设 `A_{i}` = 第 `i` 封信装对", tone="violet", r=18, num_size=16.5, title_size=21.5)
    add_bullets(s, 756, 228, 436, 250, [
        "总数（全排列）：**`3! = 6`**。",
        "减去钦定 1 封对：`C(3,1) × 2! = 6`。",
        "加上钦定 2 封对：`C(3,2) × 1! = 3`。",
        "减去钦定 3 封对：`C(3,3) × 0! = 1`。",
        "结果：`6 - 6 + 3 - 1 =` **`2`**！√",
    ], size=18.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_callout(
        s, 64, 520, 1152, 122,
        "一般容斥闭式：**`D(n) = n! × (1 - 1/1! + 1/2! - 1/3! + ... + (-1)^{n} / n!)`**\n"
        "前 6 项速记：`D(0)=1,  D(1)=0,  D(2)=1,  D(3)=2,  D(4)=9,  D(5)=44`（约等于 `n! / e`）！",
        tone="mint", size=19.5, align=PP_ALIGN.CENTER,
    )
    add_footer(s, 11, TOTAL, LABEL, size=15)


def slide_12_derangement_recur_clean(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 扩展 I · 错位排列", "更清爽的递推公式 `D(n) = (n - 1)(D(n-1) + D(n-2))`", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 240, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 176, 1080, "1", "两步分类证明：盯住第 `n` 封信放进信封 `k`（共 `n - 1` 种选法）", tone="sky", r=18, num_size=16.5, title_size=21.5)
    add_flow_node(s, 96, 240, 300, 118, "第 n 封信 → 信封 k", "k 取 1..n-1，共 n-1 种", tone="sky", title_size=20, sub_size=16)
    add_arrow(s, 404, 276, 466, 260, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_arrow(s, 404, 320, 466, 336, color=T.TONES["violet"]["strong"], width_px=2.4)
    add_flow_node(s, 474, 228, 706, 62, "情况 A：第 k 封信 → 信封 n（互换）→ 剩 D(n - 2)", tone="mint", title_size=18.5)
    add_flow_node(s, 474, 308, 706, 62, "情况 B：第 k 封信不去信封 n → 等价于 D(n - 1)", tone="violet", title_size=18.5)

    add_card(s, 64, 418, 1152, 148, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 438, 1088, 30, "手推验证表（与容斥公式结果逐项一致！）", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_table(
        s, 96, 476, 1088, 74,
        headers=["n", "0", "1", "2", "3", "4", "5", "6"],
        rows=[["D(n)", "1", "0", "1", "2", "9", "44", "265"]],
        col_widths=[136] * 8, header_size=17.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 8, row_tones=["mint"],
    )

    add_callout(s, 64, 588, 1152, 62, "经典检查：`D(4) = 3 × (2 + 1) = 9`，`D(5) = 4 × (9 + 2) = 44`，`D(6) = 5 × (44 + 9) = 265` √！", tone="mint", size=19.5)
    add_footer(s, 12, TOTAL, LABEL, size=15)


def slide_13_p1595_code(prs):
    _code_slide_split(
        prs, 13,
        "03 · 扩展 I · 洛谷 P1595",
        "错位排列完整 AC 代码（仅 17 行，`O(n)` 搞定）",
        P1595_CODE, "p1595_derangement.cpp", 1, [10, 11, 12, 14],
        ("1", "为什么要开 `long long`？", [
            "洛谷 P1595 数据范围 `n ≤ 20`。",
            "`D(20) = 895,014,631,192,902,121`。",
            "高达 `8.95 × 10^{17}`，远超 `int` 上限！",
        ], "pink"),
        ("2", "大 `n` 扩展：加上 `MOD`", [
            "若题目 `n ≤ 10^{6}` 要求取模：",
            "`d[i] = (i - 1) * (d[i - 1] + d[i - 2]) % MOD;`",
            "与第 29 讲 `C(n, m)` 组合秒杀「恰有 `k` 封放对」。",
        ], "mint"),
        code_w=732, size_px=17.6, line_h_px=24.8,
    )


def slide_14_bounded_pie_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 扩展 II · 上界隔板法 + 容斥", "变量有上限 `0 ≤ x_{i} ≤ lim_{i}` 怎么办？超界就先扣掉！", kicker_size=18, title_size=38)

    add_card(s, 64, 148, 1152, 102, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 162, 1088, 28, "例题模型：求非负整数解个数，满足 **`x1 + x2 + x3 = 6`**，且 **`x1 ≤ 2,  x2 ≤ 2,  x3 ≤ 3`**", size=20.0, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 96, 198, 1088, 38, "无上限总数 `C(6 + 3 - 1, 3 - 1) = C(8, 2) = 28` —— 多了那些**违规爆上限**的方案！", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 违规转化可视化：以 x1 >= 3 为例（放 3 个球锁定 x1，剩 3 个球自由隔板！）
    add_card(s, 64, 268, 1152, 158, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 282, 1088, 28, "神来之笔：违规 `x1 > 2` 即 **`x1 ≥ 3`** → **先硬塞 3 颗球进 1 号箱**，剩下 `6 - 3 = 3` 颗随便分！", size=19.0, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 6 个圆球：前 3 个粉红锁定，后 3 个天蓝自由
    for i in range(6):
        bx = 166 + i * 74
        tone = "pink" if i < 3 else "sky"
        tn = T.TONES[tone]
        add_circle(s, bx, 352, 22, fill=tn["fill"], border=tn["strong"], border_w=2.2)
        add_text(s, bx - 22, 330, 44, 44, "锁" if i < 3 else "?", size=16.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 128, 384, 232, 26, "先给 x1 锁定 3 颗", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, 360, 384, 232, 26, "剩余 need = 3 自由分", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_arrow(s, 610, 352, 676, 352, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 686, 316, 496, 76, "方案数 = C(need + k - 1, k - 1)", "C(3 + 3 - 1, 2) = C(5, 2) = 10!", tone="violet", title_size=19.5, sub_size=16.5)

    # 下方容斥总账（完整 3 行清晰可见，绝不与底部 Callout 重叠！）
    add_table(
        s, 64, 444, 1152, 138,
        headers=["违规集合 mask", "扣除项", "剩余 need", "方案数 C(need+2, 2)", "符号", "贡献"],
        rows=[
            ["空集（无违规总数）", "无", "6", "C(8, 2) = 28", "+", "**+28**"],
            ["单违 {1}, {2}, {3}", "3 / 3 / 4", "3 / 3 / 2", "10 / 10 / 6", "-", "**-26**"],
            ["双违 {1,2}（其余<0）", "3+3 = 6", "0", "C(2, 2) = 1", "+", "**+1**"],
        ],
        col_widths=[252, 150, 150, 260, 96, 244],
        header_size=16.5, cell_size=16.5,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=["sky", "pink", "mint"],
    )
    add_callout(s, 64, 600, 1152, 52, "答案：`28 - 26 + 1 =` **`3`**！穷举核对：仅 `(2, 2, 2), (2, 1, 3), (1, 2, 3)` 三组解，完全精准！√", tone="mint", size=19.0)
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_bound_pie_code_a(prs):
    _code_slide_split(
        prs, 15,
        "04 · 扩展 II · boundedPie.cpp (1/2)",
        "组合数预处理（复用第 29 讲杨辉三角，行 1–16）",
        BOUND_PIE_CODE[:16], "boundedPie.cpp (1/2)", 1, [6, 11, 13],
        ("1", "与第 29 讲无缝联动", [
            "直接复用上一讲 `C[i][j]` 模板。",
            "如果 `s ≤ 10^{6}` 且模数是质数，",
            "可无痛换成阶乘逆元 `O(1)` 查组合数！",
        ], "sky"),
        ("2", "边界尺寸 `init(s + k)`", [
            "最大查询是 `C[s + k - 1][k - 1]`。",
            "开 `Maxn = 200` 演示，做题按 `s + k` 开足。",
            "记得取模 `MOD = 1000000007`。",
        ], "mint"),
        code_w=732, size_px=17.8, line_h_px=27.5,
    )


def slide_16_bound_pie_code_b(prs):
    _code_slide_split(
        prs, 16,
        "04 · 扩展 II · boundedPie.cpp (2/2)",
        "枚举违规子集 `mask` 奇加偶减（行 25–43）",
        BOUND_PIE_CODE[24:], "boundedPie.cpp (2/2)", 25, [1, 7, 10, 12, 14, 16],
        ("1", "`mask` 必须从 **`0`** 开始！", [
            "这里 `mask = 0` 代表「无违规 = 总数」。",
            "与整除计数（从 `1` 开始）正好相反！",
            "第 31 行 `need -= lim[i] + 1;` 别漏 `+ 1`。",
        ], "pink"),
        ("2", "减法取模护身符", [
            "第 38 行：`ans = (ans - ways + MOD) % MOD;`。",
            "防止减完变成负数 WA！",
            "输入 `3 6` 和 `2 2 3` → 输出 **`3`** √。",
        ], "mint"),
        code_w=732, size_px=17.5, line_h_px=22.4,
    )


def slide_17_pie_summary_models(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 容斥模型总览", "遇到这些关键词，立刻反应「正难则反 + 容斥原理」", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 344,
        headers=["经典场景", "直接算难在哪", "设违规集合 A_{i}", "对应典型题 / 后续"],
        rows=[
            ["整除 / 互质计数", "多个因数重叠复杂", "`A_{i}` = 被 `a[i]` 整除", "本讲整除容斥模板"],
            ["错位排列（全不中）", "位置互相牵制", "`A_{i}` = 第 `i` 个放对", "洛谷 **P1595**"],
            ["带上界非负整数解", "隔板法只管下界", "`A_{i}` = `x_{i} ≥ lim_{i} + 1`", "洛谷 **P1450 硬币购物**"],
            ["恰好 `k` 个满足条件", "约束死板难枚举", "钦定 `≥ k` 个 + 反演", "Stage 6 · 第 84 讲二项式反演"],
        ],
        col_widths=[252, 240, 300, 360],
        header_size=18.5, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint", "amber"],
    )

    add_callout(
        s, 64, 526, 1152, 118,
        "容斥思维万能三步曲：\n"
        "① 问「都不违规」不好算 → 反过来定义「第 `i` 条违规 `A_{i}`」；\n"
        "② 算出**「钦定某个子集全部违规」**的容易答案； ③ 按子集大小 **偶加奇减（含空集）或奇加偶减（不含空集）**！",
        tone="sky", size=19.0, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_pie_to_matrix_bridge(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 矩阵乘法与快速幂", "下半场开启：当递推的 `n ≤ 2^{63}`，普通 `for` 循环废了！", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 260, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 180, 508, "×", "洛谷 P1962：普通递推彻底超时", tone="pink", r=18, num_size=17, title_size=22)
    add_bullets(s, 90, 238, 508, 156, [
        "求斐波那契第 `n` 项 `F(n) mod (10^{9} + 7)`。",
        "数据范围：**`1 ≤ n < 2^{63}` 约 `9.2 × 10^{18}`**！",
        "就算 `O(n)` 每秒跑 `10^{8}`，也需要 **2900 年**！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 656, 156, 560, 260, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "√", "矩阵快速幂：63 步直达宇宙尽头！", tone="mint", r=18, num_size=17, title_size=22)
    add_bullets(s, 682, 238, 508, 156, [
        "把「一次递推转移」打包成一个 **`2 × 2` 矩阵 `T`**。",
        "递推 `n` 步等价于连乘 **`T^{n}`**。",
        "套用快速幂：`log_{2}(2^{63}) =` **63 次** 乘法 = **0.001 秒**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    add_card(s, 64, 442, 1152, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 466, 1088, 32, "为什么这招能通用到所有线性递推和图论？", size=22, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_flow_node(s, 96, 518, 290, 86, "标量快速幂", "a^{n}：O(log n) 乘整数", tone="slate", title_size=19.5, sub_size=16)
    add_arrow(s, 394, 561, 452, 561, color=T.PRIMARY, width_px=2.6)
    add_flow_node(s, 460, 518, 330, 86, "矩阵快速幂", "T^{n}：O(k^{3} log n) 乘矩阵", tone="sky", title_size=19.5, sub_size=16)
    add_arrow(s, 798, 561, 856, 561, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_flow_node(s, 864, 518, 320, 86, "只要满足结合律！", "递推 / 路径 / 未来动态 DP", tone="mint", title_size=19.5, sub_size=16)
    add_footer(s, 18, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 19–39: 模块二 · 矩阵乘法与矩阵快速幂深度教学
# =====================================================================
def slide_19_mat_mul_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 矩阵乘法", "矩阵乘法规则图解：左矩阵的「行」× 右矩阵的「列」！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 314, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 172, 1088, 30, "示例：`(2 × 3)` × `(3 × 2)` → **`(2 × 2)`**（高亮演示 **第 0 行 × 第 1 列 → `C[0][1]`**）", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 矩阵 A (2x3) 高亮第 0 行
    add_text(s, 128, 224, 210, 26, "A  (2 × 3)", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    _draw_mat(s, 134, 264, [[1, 2, 3], [4, 5, 6]], tone="slate", cell_w=58, cell_h=54, gap=8, text_size=21,
              cell_tones={(0, 0): "sky", (0, 1): "sky", (0, 2): "sky"})

    add_text(s, 368, 294, 48, 48, "×", size=30, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 矩阵 B (3x2) 高亮第 1 列
    add_text(s, 434, 210, 150, 26, "B  (3 × 2)", size=18, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    _draw_mat(s, 444, 246, [[7, 8], [9, 1], [2, 3]], tone="slate", cell_w=58, cell_h=48, gap=8, text_size=20,
              cell_tones={(0, 1): "amber", (1, 1): "amber", (2, 1): "amber"})

    add_text(s, 610, 294, 48, 48, "=", size=30, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 结果矩阵 C (2x2) 高亮 (0, 1) = 19
    add_text(s, 680, 224, 160, 26, "C  (2 × 2)", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    _draw_mat(s, 686, 264, [[31, 19], [85, 55]], tone="slate", cell_w=64, cell_h=54, gap=8, text_size=21,
              cell_tones={(0, 1): "mint"})

    # 右侧点乘拆解卡
    add_card(s, 868, 226, 320, 206, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 892, 246, 272, 28, "C[0][1] 逐项核对：", size=18.5, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 892, 284, 272, 134, [
        "`1 × 8 = 8`",
        "`2 × 1 = 2`",
        "`3 × 3 = 9`",
        "总和：`8 + 2 + 9 =` **`19`** √",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=6, line_spacing=1.25)

    # 下方维度约束卡 + 其余三格核对
    add_card(s, 64, 492, 560, 148, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 510, 504, 30, "合法相乘维度铁律", size=20.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 92, 546, 504, 80, "`(m × p) × (p × n) = (m × n)`！\n左列数 `p` 必须等于右行数 `p`。", size=18.5, color=T.TEXT, line_spacing=1.32)

    add_card(s, 656, 492, 560, 148, tone="slate", radius=16, accent_left=T.TONES["slate"]["strong"])
    add_text(s, 684, 510, 504, 30, "其余三格自行手算验算", size=20.5, color=T.TEXT, bold=True, line_spacing=1.0)
    add_text(s, 684, 546, 504, 78, "`C[0][0] = 1·7 + 2·9 + 3·2 = 31` √\n`C[1][0] = 85` √，`C[1][1] = 55` √", size=17.5, color=T.TEXT_SUB, latin_family=T.F_CODE, line_spacing=1.38)
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_mat_props(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 矩阵乘法", "三大核心性质：结合律、单位阵 `I`，以及非交换反例！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 368, 224, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 86, 178, 324, "1", "满足结合律 √", tone="sky", r=18, num_size=16.5, title_size=22)
    add_rect(s, 86, 232, 324, 52, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=10)
    add_text(s, 96, 232, 304, 52, "(A × B) × C = A × (B × C)", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 86, 296, 324, 66, "正是这条性质，让我们能把连续 `n` 个 `T` 自由打包平方成快速幂！", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 456, 154, 368, 224, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 478, 178, 324, "2", "单位矩阵 I", tone="mint", r=18, num_size=16.5, title_size=22)
    _draw_mat(s, 580, 236, [[1, 0], [0, 1]], tone="mint", cell_w=52, cell_h=38, gap=6, text_size=19)
    add_text(s, 478, 328, 324, 36, "`A · I = I · A = A`（对应 `1`）", size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 848, 154, 368, 224, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 870, 178, 324, "3", "不满足交换律 ×", tone="pink", r=18, num_size=16.5, title_size=22)
    add_rect(s, 870, 232, 324, 52, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=10)
    add_text(s, 880, 232, 304, 52, "A × B  ≠  B × A", size=20, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 870, 296, 324, 66, "写代码时 **左乘 vs 右乘顺序绝不能颠倒**！", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 下方非交换实测反例矩阵图
    add_card(s, 64, 404, 1152, 238, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 422, 1088, 30, "亲眼见证非交换反例：`A × B` 与 `B × A` 结果截然不同！", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    _draw_mat(s, 116, 484, [[1, 1], [0, 1]], tone="sky", cell_w=52, cell_h=44, gap=6, text_size=19)
    add_text(s, 240, 506, 34, 40, "×", size=26, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 294, 484, [[1, 0], [1, 1]], tone="violet", cell_w=52, cell_h=44, gap=6, text_size=19)
    add_text(s, 418, 506, 34, 40, "=", size=26, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 472, 484, [[2, 1], [1, 1]], tone="mint", cell_w=52, cell_h=44, gap=6, text_size=19, cell_tones={(0, 0): "pink"})
    add_text(s, 472, 590, 110, 26, "AB: (0,0)=2", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)

    add_text(s, 616, 506, 44, 40, "≠", size=30, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    _draw_mat(s, 690, 484, [[1, 0], [1, 1]], tone="violet", cell_w=52, cell_h=44, gap=6, text_size=19)
    add_text(s, 814, 506, 34, 40, "×", size=26, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 868, 484, [[1, 1], [0, 1]], tone="sky", cell_w=52, cell_h=44, gap=6, text_size=19)
    add_text(s, 992, 506, 34, 40, "=", size=26, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 1046, 484, [[1, 1], [1, 2]], tone="amber", cell_w=52, cell_h=44, gap=6, text_size=19, cell_tones={(1, 1): "pink"})
    add_text(s, 1046, 590, 110, 26, "BA: (1,1)=2", size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    add_footer(s, 20, TOTAL, LABEL, size=15)


def slide_21_fib_derive(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 构造转移矩阵", "逐项推导：怎么把斐波那契写成 `2 × 2` 矩阵乘法？", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 134, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "第一步：确定「状态向量」（需要记住最近几项，列向量就有几行！）", size=21.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 96, 214, 1088, 52, "斐波那契 `F(n) = F(n - 1) + F(n - 2)` 依赖前 **2** 项 → 状态向量定为 `[F(n),  F(n - 1)]^{T}`（2 行 1 列）！", size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 64, 312, 1152, 250, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 332, 1088, 30, "第二步：逐行填系数（让左乘矩阵恰好吐出新状态向量！）", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    _draw_mat(s, 128, 396, [["F(n)"], ["F(n-1)"]], tone="mint", cell_w=120, cell_h=54, gap=10, text_size=19)
    add_text(s, 274, 426, 40, 44, "=", size=28, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 344, 396, [[1, 1], [1, 0]], tone="violet", cell_w=72, cell_h=54, gap=10, text_size=24)
    add_text(s, 524, 426, 40, 44, "×", size=28, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 594, 396, [["F(n-1)"], ["F(n-2)"]], tone="sky", cell_w=124, cell_h=54, gap=10, text_size=19)

    add_card(s, 766, 386, 418, 146, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_bullets(s, 792, 398, 366, 122, [
        "第 0 行 `[1, 1]` → `F(n-1)+F(n-2) = F(n)` √",
        "第 1 行 `[1, 0]` → `1·F(n-1) = F(n-1)` √",
    ], size=17.0, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.24)

    add_callout(s, 64, 588, 1152, 62, "套路万能：把状态方程一行行写成「系数矩阵 `T`」，就能一口气递推 **`n` 步**！", tone="mint", size=20)
    add_footer(s, 21, TOTAL, LABEL, size=15)


def slide_22_fib_align(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 构造转移矩阵", "连乘 `n - 2` 次：初值对齐与 `n ≤ 2` 特判！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "展开递推：从初始向量 `[F(2), F(1)] = [1, 1]` 出发，**到底乘几次 `T`？**", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    _draw_mat(s, 128, 240, [["F(n)"], ["F(n-1)"]], tone="mint", cell_w=118, cell_h=52, gap=10, text_size=19)
    add_text(s, 272, 270, 40, 40, "=", size=28, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 344, 240, [[1, 1], [1, 0]], tone="violet", cell_w=68, cell_h=52, gap=10, text_size=22)
    add_text(s, 514, 224, 62, 30, "n - 2", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 558, 270, 40, 40, "×", size=28, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 624, 240, [["F(2)"], ["F(1)"]], tone="sky", cell_w=96, cell_h=52, gap=10, text_size=19)
    add_text(s, 748, 270, 40, 40, "=", size=28, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 814, 240, [[1], [1]], tone="amber", cell_w=64, cell_h=52, gap=10, text_size=21)

    add_card(s, 922, 232, 260, 128, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 944, 250, 216, 28, "直接读出第 0 行：", size=18, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_text(s, 944, 286, 216, 56, "F(n) = res[0][0]\n       + res[0][1]", size=17.5, color=T.TONES["mint"]["text"], bold=True, latin_family=T.F_CODE, line_spacing=1.35)

    add_card(s, 64, 412, 564, 152, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 90, 434, 510, "!", "为什么必须先特判 `n ≤ 2`？", tone="amber", r=18, num_size=17, title_size=21.5)
    add_bullets(s, 90, 480, 510, 74, [
        "若 `n = 1` 且用 `ull`，`n - 2` 会下溢成 `2^{64} - 1`！",
        "提前特判：`if (n <= 2) return 1;`（`n=0` 出 `0`）。",
    ], size=17.5, bullet_color=T.TONES["amber"]["strong"], space_after=6, line_spacing=1.2)

    add_card(s, 652, 412, 564, 152, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 678, 434, 510, "√", "小数据防偏 1 口诀", tone="sky", r=18, num_size=17, title_size=21.5)
    add_bullets(s, 678, 480, 510, 74, [
        "永远拿 `n = 3` 代回验证：`n - 2 = 1`。",
        "`T^{1} × [1, 1]^{T} = [2, 1]^{T}` → `F(3) = 2` √！",
    ], size=17.5, space_after=6, line_spacing=1.2)

    add_callout(s, 64, 588, 1152, 62, "提示：也可以从 `[F(1), F(0)] = [1, 0]` 乘 `T^{n-1}`，此时 `F(n) = res[0][0]`，两种等价。", tone="sky", size=19.5)
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_mpow_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 手推可视化", "追踪 `mpow(T, 5)`：仅乘 2 次算出 `F(7) = 13`！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 290, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 170, 1088, 28, "上排：底数 `base` 不断自乘平方；下排：遇到二进制位 `1` 就乘进 `res`（初值单位阵 `I`）！", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 三轮平方链：T^1 (bit 0 = 1), T^2 (bit 1 = 0), T^4 (bit 2 = 1)
    mats = [
        ("bit 0 = 1", "T^{1}", [[1, 1], [1, 0]], "sky", True),
        ("bit 1 = 0", "T^{2}", [[2, 1], [1, 1]], "slate", False),
        ("bit 2 = 1", "T^{4}", [[5, 3], [3, 2]], "violet", True),
        ("最终 res", "T^{5}", [[8, 5], [5, 3]], "mint", True),
    ]
    xs = [122, 412, 702, 992]
    for i, (bit_lbl, name, vals, tone, picked) in enumerate(mats):
        cx = xs[i]
        tn = T.TONES[tone]
        add_chip(s, cx + 10, 214, 128, 32, bit_lbl, tone="amber" if picked and i < 3 else tone, size=16)
        _draw_mat(s, cx + 12, 268, vals, tone=tone, cell_w=54, cell_h=44, gap=6, text_size=20)
        add_text(s, cx + 4, 378, 140, 26, name, size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx - 10, 404, 168, 24, ("√ 累乘进 res" if i < 3 else "T^{1} × T^{4}") if picked else "跳过不乘", size=16, color=tn["text"] if picked else T.TEXT_MUTED, bold=picked, align=PP_ALIGN.CENTER, line_spacing=1.0)
        if i < 2:
            add_arrow(s, cx + 150, 316, xs[i + 1] - 12, 316, color=T.PRIMARY, width_px=2.3)
            add_text(s, cx + 148, 286, xs[i + 1] - cx - 160, 26, "平方", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
        elif i == 2:
            add_arrow(s, cx + 150, 316, xs[i + 1] - 12, 316, color=T.TONES["mint"]["strong"], width_px=2.6)
            add_text(s, cx + 148, 286, xs[i + 1] - cx - 160, 26, "汇总", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 下方验算 F(7)
    add_card(s, 64, 466, 1152, 102, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 484, 1088, 28, "代入 `n = 7`（`b = 7 - 2 = 5`）核对最终答案：", size=19.5, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.0)
    add_text(s, 96, 518, 1088, 36, "`F(7) = res[0][0] + res[0][1] = 8 + 5 =` **`13`**！数列核对：`1, 1, 2, 3, 5, 8,` **`13`** √", size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 590, 1152, 58, "验证 `T^{1} × T^{4}`：`1·5+1·3=8`, `1·3+1·2=5`, `1·5+0·3=5`, `1·3+0·2=3` — **四格 100% 精确！**", tone="sky", size=19.0)
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_p1962_code_a(prs):
    _code_slide_split(
        prs, 24,
        "05 · 洛谷 P1962 代码 (1/3)",
        "定义 `struct Mat` 与矩阵乘法 `mul`（行 6–22）",
        P1962_CODE[5:22], "p1962_fib.cpp (1/3)", 6, [1, 5, 13],
        ("1", "用 `struct` 打包固定小矩阵", [
            "比 `vector<vector<ll>>` 快 5–10 倍。",
            "零堆内存分配，直接栈上值返回。",
            "参数加 `const Mat &` 避免无谓拷贝。",
        ], "sky"),
        ("2", "第 18 行取模与防溢出核算", [
            "`x.a[i][k] * y.a[k][j] < 10^{18}`。",
            "加上 `s < 10^{9}` 仍远小于 `LLONG_MAX`。",
            "若不每次 `% MOD`，累加几项就会溢出！",
        ], "mint"),
        code_w=736, size_px=17.6, line_h_px=25.0,
    )


def slide_25_p1962_code_b(prs):
    _code_slide_split(
        prs, 25,
        "05 · 洛谷 P1962 代码 (2/3)",
        "矩阵快速幂 `mpow`：初值必须是单位阵！（行 23–34）",
        P1962_CODE[22:34], "p1962_fib.cpp (2/3)", 23, [3, 7, 8],
        ("1", "头号生死线：单位阵 `I`", [
            "整数快速幂初始 `res = 1`。",
            "矩阵快速幂初始 **`res = {{1,0},{0,1}}`**！",
            "误写成全 `0` 阵 → 乘一万次结果还是全 `0`。",
        ], "pink"),
        ("2", "和整数快速幂一模一样！", [
            "只需把 `res *= base` 换成 `mul(res, base)`。",
            "`base *= base` 换成 `mul(base, base)`。",
            "右移 `b >>= 1`，最多循环 63 次！",
        ], "mint"),
        code_w=736, size_px=18.0, line_h_px=28.5,
    )


def slide_26_p1962_code_c(prs):
    _code_slide_split(
        prs, 26,
        "05 · 洛谷 P1962 代码 (3/3)",
        "主函数特判、幂次 `n - 2` 与读出答案（行 35–48）",
        P1962_CODE[34:], "p1962_fib.cpp (3/3)", 35, [5, 10, 11, 12],
        ("1", "特判 `n ≤ 2` 防 `ull` 下溢", [
            "`n == 0` 输出 `0`，`n == 1, 2` 输出 `1`。",
            "进入 `mpow` 时保证 **`n - 2 ≥ 1`**。",
            "若写 `mpow(base, n - 1)` 同样要防 `n == 0`。",
        ], "amber"),
        ("2", "自测样例全部通过", [
            "`n = 1` → `1` √；`n = 7` → `13` √。",
            "`n = 10` → `55` √。",
            "`n = 10^{18}` → `209783453`（瞬间秒出！）√",
        ], "mint"),
        code_w=736, size_px=17.6, line_h_px=27.5,
    )


def slide_27_mat_models(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 举一反三", "4 类高频线性递推：直接套用对应转移矩阵！", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 344,
        headers=["递推类型", "递推公式", "状态列向量（维度）", "转移矩阵构造思路"],
        rows=[
            ["k 阶齐次递推", "`f(n) = c1·f(n-1) + ... + ck·f(n-k)`", "`[f(n-1), ..., f(n-k)]` (k)", "第 0 行放系数，次对角线全 `1`"],
            ["带常数项递推", "`f(n) = a·f(n-1) + b`", "`[f(n-1), 1]` (2)", "多挂一行 **`[0, 1]`** 永远保留常数 `1`"],
            ["同时求前缀和", "`S(n) = S(n-1) + f(n)`", "`[S(n-1), f(n-1), ...]` (k+1)", "`S` 行抄自身 `1` 再抄 `f(n)` 转移行"],
            ["双数列耦合", "`a(n)=a+2b,  b(n)=3a+b`", "`[a(n-1), b(n-1)]` (2)", "系数原样排成 `{{1, 2}, {3, 1}}`"],
        ],
        col_widths=[196, 360, 290, 306],
        header_size=18.0, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint", "amber"],
    )

    add_callout(
        s, 64, 526, 1152, 118,
        "遇到 **`n` 的多项式项**（如 `f(n) = a·f(n-1) + n^{2}`）怎么办？\n"
        "把状态向量扩成 **`[f(n-1),  n^{2},  n,  1]`**，利用二项式展开 `(n+1)^{2} = n^{2} + 2n + 1` 一样能塞进矩阵！",
        tone="violet", size=19.5, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_p1939_derive(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 扩展 III · 洛谷 P1939", "《矩阵加速（数列）》：手推 `a(n) = a(n-1) + a(n-3)` 矩阵", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 112, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 170, 1088, 30, "题意（多组 `T ≤ 100`，`n ≤ 2 × 10^{9}`）：**`a(1) = a(2) = a(3) = 1`**，`a(n) = a(n-1) + a(n-3) (mod 10^{9}+7)`", size=19.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_text(s, 96, 210, 1088, 36, "依赖前 **3** 项 → 构造 **`3 × 1` 状态向量** `[a(n-1), a(n-2), a(n-3)]^{T}` 与 **`3 × 3` 转移矩阵 `T`**！", size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_card(s, 64, 286, 1152, 276, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 96, 304, 1088, 28, "逐行填出 `3 × 3` 转移矩阵（每一行对应一个新状态分量！）", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    _draw_mat(s, 114, 356, [["a(n)"], ["a(n-1)"], ["a(n-2)"]], tone="mint", cell_w=108, cell_h=48, gap=8, text_size=18)
    add_text(s, 246, 404, 36, 40, "=", size=28, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 308, 356, [[1, 0, 1], [1, 0, 0], [0, 1, 0]], tone="violet", cell_w=58, cell_h=48, gap=8, text_size=21,
              cell_tones={(0, 0): "mint", (0, 2): "mint"})
    add_text(s, 524, 404, 36, 40, "×", size=28, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _draw_mat(s, 586, 356, [["a(n-1)"], ["a(n-2)"], ["a(n-3)"]], tone="sky", cell_w=112, cell_h=48, gap=8, text_size=18)

    add_card(s, 748, 344, 440, 196, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_bullets(s, 772, 368, 392, 152, [
        "第 0 行 `[1,0,1]`：`a(n-1)+a(n-3)` √",
        "第 1 行 `[1,0,0]`：下移 `a(n-1)` √",
        "第 2 行 `[0,1,0]`：下移 `a(n-2)` √",
    ], size=17.5, bullet_color=T.TONES["amber"]["strong"], space_after=16, line_spacing=1.24)

    add_callout(s, 64, 586, 1152, 64, "验证前 7 项：`1, 1, 1, 2, 3, 4, 6`；乘 `T^{n-3} × [1, 1, 1]^{T}`，答案 = **`res[0][0] + res[0][1] + res[0][2]`**！", tone="mint", size=19.5)
    add_footer(s, 28, TOTAL, LABEL, size=15)


def slide_29_p1939_code_1(prs):
    _code_slide_split(
        prs, 29,
        "06 · 扩展 III · p1939_accel.cpp (1/2)",
        "`3 × 3` 矩阵乘法（`i-k-j` 缓存友好顺序，行 1–20）",
        P1939_CODE[:20], "p1939_accel.cpp (1/2)", 1, [7, 11, 12, 13, 14, 16, 17],
        ("1", "注意到第 12–14 行循环顺序！", [
            "写成 `i → k → j` 而非 `i → j → k`。",
            "连续访问行内存，Cache 命中率飙升！",
            "大矩阵提速可达 **3–8 倍**。",
        ], "sky"),
        ("2", "第 11 行 `Mat c = {};`", [
            "把 9 个格子**一键清零**！",
            "未清零会读入随机脏值直接 WA。",
            "第 16–17 行拆开写防溢出且更清爽。",
        ], "pink"),
        code_w=736, size_px=17.5, line_h_px=21.2,
    )


def slide_30_p1939_code_2(prs):
    _code_slide_split(
        prs, 30,
        "06 · 扩展 III · p1939_accel.cpp (2/2)",
        "多组查询、`n ≤ 3` 特判与 `T^{n-3}`（行 33–52）",
        P1939_CODE[32:], "p1939_accel.cpp (2/2)", 33, [9, 14, 15, 16],
        ("1", "多测千万别忘 `continue`", [
            "`n ≤ 3` 输出 `1` 后 `continue`。",
            "绝不能写成 `return 0;`！",
            "总计算量仅约 `8 × 10^{4}`。",
        ], "amber"),
        ("2", "自测样例核对", [
            "`n = 1, 2, 3` → `1, 1, 1` √。",
            "`n = 4` → `2` √；`n = 6` → `4` √。",
            "`n = 7` → `6` √；`n = 10` → `19` √。",
        ], "mint"),
        code_w=768, size_px=17.5, line_h_px=22.4,
    )


def slide_31_graph_walk_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 扩展 IV · 矩阵与图论跨界", "神级定理：邻接矩阵 **`A^{k}[u][v]`** = 恰好走 `k` 步的路径数！", kicker_size=18, title_size=38)

    # 左：4 点有向图矢量图（精确校验每条边与箭头！）
    add_card(s, 64, 152, 434, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 86, 170, 390, 28, "4 点有向图（6 条有向边）", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 节点坐标（正方形分布，距边界足）
    pos = {
        1: (166, 286),
        2: (392, 286),
        3: (166, 468),
        4: (392, 468),
    }
    r = 28
    # 先画边（停在圆边缘外 r + 3 px，绝不压节点文字！）
    edges = [
        (1, 2, T.TONES["mint"]["strong"], 2.8),   # 高亮 1->2->4
        (1, 3, T.TONES["violet"]["strong"], 2.8), # 高亮 1->3->4
        (2, 3, T.TEXT_MUTED, 1.9),
        (2, 4, T.TONES["mint"]["strong"], 2.8),   # 高亮 1->2->4
        (3, 4, T.TONES["violet"]["strong"], 2.8), # 高亮 1->3->4
        (4, 1, T.TEXT_MUTED, 1.9),
    ]
    import math
    for u, v, clr, lw in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy)
        ux, uy = dx / dist, dy / dist
        # 给 2->3 与 4->1 略微错开，防止中心交叉重叠！
        if (u, v) == (2, 3):
            sx, sy = x1 - uy * 9, y1 + ux * 9
            ex, ey = x2 - uy * 9, y2 + ux * 9
        elif (u, v) == (4, 1):
            sx, sy = x1 - uy * 9, y1 + ux * 9
            ex, ey = x2 - uy * 9, y2 + ux * 9
        else:
            sx, sy, ex, ey = x1, y1, x2, y2
        add_arrow(s, sx + ux * (r + 2), sy + uy * (r + 2), ex - ux * (r + 4), ey - uy * (r + 4), color=clr, width_px=lw)

    # 后画前景节点圆（保证箭头永远在圆下方！）
    for u, (nx, ny) in pos.items():
        tone = "sky" if u == 1 else ("mint" if u == 4 else "white")
        tn = T.TONES[tone]
        add_circle(s, nx, ny, r, fill=tn["fill"], border=tn["strong"], border_w=2.4)
        add_text(s, nx - r, ny - r, 2 * r, 2 * r, str(u), size=20, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_text(s, 86, 518, 390, 28, "绿路：1→2→4    紫路：1→3→4", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 右：A^1 和 A^2 精确矩阵对比（已逐格手算 + 脚本复核！）
    add_card(s, 522, 152, 694, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 548, 170, 642, 28, "邻接矩阵 `A`（1 步可达）  →  平方 `A^{2}`（**恰好 2 步方案数！**）", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_text(s, 558, 224, 240, 26, "A  （k = 1 步）", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    _draw_mat(s, 578, 268, [[0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1], [1, 0, 0, 0]], tone="slate", cell_w=46, cell_h=44, gap=6, text_size=18,
              cell_tones={(0, 1): "mint", (0, 2): "violet", (1, 3): "mint", (2, 3): "violet"})

    add_arrow(s, 818, 366, 892, 366, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_text(s, 814, 330, 82, 26, "A × A", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)

    add_text(s, 916, 224, 240, 26, "A^{2} （k = 2 步）", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    _draw_mat(s, 936, 268, [[0, 0, 1, 2], [1, 0, 0, 1], [1, 0, 0, 0], [0, 1, 1, 0]], tone="slate", cell_w=46, cell_h=44, gap=6, text_size=18,
              cell_tones={(0, 3): "mint"})

    # 解释行列公式
    add_rect(s, 558, 486, 624, 62, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=10)
    add_formula(
        s, 566, 486, 608, 62,
        r"A^2[1][4] = \sum_{t} A[1][t]\cdot A[t][4] = 1\cdot 1 + 1\cdot 1 = 2",
        size=17.5, color=T.TONES["mint"]["text"],
        preview_text="A^2[1][4] = sum A[1][t]*A[t][4] = 2",
    )

    add_callout(s, 64, 586, 1152, 64, "想算「走 **`k = 10^{9}`** 步从 `S` 到 `T` 有多少条路径」？只需 **`mpow(A, k)`**，把 `A` 算一遍 `O(n^{3} log k)`！", tone="violet", size=19.5)
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_mat_graph_ext(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 扩展 IV · 矩阵与图论跨界", "不止计数：改写乘法规则就能算 **`k` 步最短路**！", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 180, 508, "1", "路径计数矩阵（普通加法/乘法）", tone="sky", r=18, num_size=16.5, title_size=21.5)
    add_rect(s, 90, 236, 508, 60, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=10)
    add_text(s, 100, 236, 488, 60, "c[i][j] += a[i][k] × b[k][j]", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_bullets(s, 90, 314, 508, 116, [
        "枚举中转点 `k`，方案数相乘再相加。",
        "单位阵 `I`：对角 `1`、其余 `0`。",
        "问「`≤ k` 步路径总数」：加一个自环或虚汇点！",
    ], size=18.5, space_after=10)

    add_card(s, 656, 156, 560, 290, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "2", "恰好 `k` 步最短路（广义矩阵乘法！）", tone="violet", r=18, num_size=16.5, title_size=21.5)
    add_rect(s, 682, 236, 508, 60, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=10)
    add_text(s, 692, 236, 488, 60, "c[i][j] = min(c[i][j], a[i][k] + b[k][j])", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_bullets(s, 682, 314, 508, 116, [
        "把 `(+, ×)` 换成 **`(min, +)`**（同样满足结合律！）。",
        "单位阵 `I`：对角 **`0`**、其余 **`INF`**！",
        "这就是洛谷 **P2886** 与 Stage 6 **动态 DP** 的种子！",
    ], size=18.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_callout(s, 64, 476, 1152, 158,
        "打开新世界大门：只要你的转移运算 **`(+, ×)` 满足结合律**，就能套用矩阵快速幂！\n"
        "• 普通 `(+, ×)` → 线性递推 / 图路径计数（本讲）    • **`(min, +)`** → 恰好 `k` 步最短路（Floyd 倍增）\n"
        "• **`(max, +)`** → Stage 6 第 81 讲「动态 DP」       • **`(OR, AND)`** → 布尔可达性矩阵（`bitset` 加速）",
        tone="mint", size=19.0, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_33_mat_complexity(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 复杂度安全线", "矩阵快速幂 `O(k^{3} log n)`：维度 `k` 开多大不会 TLE？", kicker_size=18, title_size=38)

    add_table(
        s, 64, 160, 1152, 316,
        headers=["矩阵维度 k", "单次 mul (k^{3})", "n = 10^{18} (log n 约 60)", "预计耗时 (C++ O2)", "考场安全评级"],
        rows=[
            ["`k = 2 ~ 10`", "8 ~ 1,000", "≤ 6 × 10^{4}", "< 1 ms", "**极安全 √**"],
            ["`k = 50`", "1.25 × 10^{5}", "约 7.5 × 10^{6}", "~15 ms", "**安全 √**"],
            ["`k = 100`", "1.0 × 10^{6}", "约 6.0 × 10^{7}", "~120 ms", "**稳过（需常数好）**"],
            ["`k = 200`", "8.0 × 10^{6}", "约 4.8 × 10^{8}", "> 1.5 s", "**极易 TLE ×**"],
        ],
        col_widths=[180, 210, 270, 240, 252],
        header_size=18.5, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["mint", "sky", "amber", "pink"],
    )

    add_card(s, 64, 502, 1152, 144, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 520, 1088, 30, "考场 3 条救命优化（当 `k` 约 `100` 卡在 1 秒边缘时）", size=21, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_bullets(s, 96, 558, 1088, 72, [
        "**`i-k-j` 循环顺序** + 若 `x.a[i][k] == 0` 直接 `continue;`（稀疏转移矩阵提速数倍！）；"
        "先预处理 `T` 的 `2^{0}, 2^{1}, ..., 2^{60}` 次幂：多组查询用「行向量 × 矩阵」降为 **`O(q · k^{2} log n)`**！",
    ], size=18.5, space_after=6)
    add_footer(s, 33, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 34–39: 综合巩固、阶段 3 里程碑回顾与对比速查
# =====================================================================
def slide_34_pie_vs_dp(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 综合辨析", "容斥 vs DP，矩阵快速幂 vs 找循环节：怎么选最快？", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 254, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 180, 508, "A", "计数题：容斥 vs DP", tone="sky", r=18, num_size=16.5, title_size=22)
    add_bullets(s, 90, 236, 508, 154, [
        "约束条数 **`k ≤ 20`** 但值域极大 → **容斥！**",
        "值域不大、状态好转移 → **DP！**",
        "高阶题常结合：DP 算「单个钦定违规」，外层容斥！",
    ], size=18.5, space_after=12)

    add_card(s, 656, 156, 560, 254, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 682, 180, 508, "B", "超大 `n` 递推：矩阵幂 vs 找循环节", tone="violet", r=18, num_size=16.5, title_size=21.5)
    add_bullets(s, 682, 236, 508, 154, [
        "线性常系数递推 + 大模数 → **矩阵快速幂通杀！**",
        "模数很小（如 `mod 1000`）→ 可能出现短循环节。",
        "拿不准有没有周期？直接矩阵幂，**100% 稳妥不赌！**",
    ], size=18.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_callout(
        s, 64, 438, 1152, 200,
        "两道经典辨析小练（课堂口答）：\n"
        "• **问 1**：求 `1 ~ 10^{12}` 中不被前 `15` 个质数整除的数有多少个？ → **`k = 15, n = 10^{12}`，秒选容斥（`mask` 枚举）！**\n"
        "• **问 2**：求长度为 `n ≤ 10^{18}` 的 `01` 串中不含连续 `111` 的方案数？ → **3 状态线性递推 `f(n)=f(n-1)+f(n-2)+f(n-3)`，秒选 `3×3` 矩阵快速幂！**",
        tone="mint", size=19.0, align=PP_ALIGN.LEFT,
    )
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_35_mat_pow_template_note(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战模板技巧", "动态 `k × k` 矩阵快速幂（洛谷 P3390 通用思路）", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 166, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 176, 1080, "1", "当题目输入运行时才知道 `k`（如 `1 ≤ k ≤ 100`）：无需改成 `vector`！", tone="sky", r=18, num_size=16.5, title_size=21.5)
    add_bullets(s, 90, 228, 1080, 74, [
        "直接设全局定长 `int K;` 与 `struct Mat { ll a[105][105]; };`（仅 `88 KB`，栈/全局均极快！）。",
        "三重循环统一跑 `0 .. K - 1`，避免 `vector` 动态分配带来数倍常数惩罚！",
    ], size=19.0, space_after=10)

    add_card(s, 64, 344, 564, 218, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 368, 510, "√", "单位阵动态初始化写法", tone="mint", r=18, num_size=17, title_size=22)
    add_code_box(s, 88, 420, 516, [
        "Mat res = {};",
        "for (int i = 0; i < K; i++)",
        "    res.a[i][i] = 1;",
    ], title="identity_k.cpp", hl_lines=[1, 3], size_px=18.0, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5)

    add_card(s, 652, 344, 564, 218, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 678, 368, 510, "!", "指数 `b == 0` 边界检查", tone="amber", r=18, num_size=17, title_size=22)
    add_bullets(s, 678, 424, 510, 120, [
        "因为 `res` 初值是单位阵 `I`，",
        "当 `b == 0` 时循环直接跳过，**自动返回 `I`！**",
        "对应整数里任何数的 `0` 次方等于 `1`！",
    ], size=18.5, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(s, 64, 586, 1152, 64, "小贴士：洛谷 **P3390《【模板】矩阵快速幂》** 指数 `k ≤ 10^{12}`，注意务必用 `long long` 读入！", tone="sky", size=19.5)
    add_footer(s, 35, TOTAL, LABEL, size=15)


def slide_36_math_module_review(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 模块六全景", "第 28–30 讲数论与组合三连击：完整知识地图", kicker_size=18, title_size=38)

    cols = [
        ("28", "基础数论", "sky", [
            "欧拉线性筛 `O(n)` 找质数",
            "质因数分解与约数个数/和",
            "欧几里得 GCD / 防溢出 LCM",
            "同余性质与负数取模修正",
        ]),
        ("29", "扩欧、逆元与组合", "violet", [
            "裴蜀定理与 `exgcd`（P1082）",
            "费马 / `exgcd` / 线性逆元",
            "杨辉三角 `O(n^{2})`（合数模）",
            "百万级阶乘逆元 `C(n, m)`",
        ]),
        ("30", "容斥与矩阵快速幂", "mint", [
            "二/三/k 集合容斥 + `lcm` 防爆",
            "错位排列（P1595）& 上界隔板",
            "斐波那契 & 三阶递推（P1962）",
            "邻接矩阵 `A^{k}` & 广义矩阵乘法",
        ]),
    ]
    cw, gap = 368, 24
    for i, (num, title, tone, items) in enumerate(cols):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        add_card(s, cx, 160, cw, 376, tone="white", radius=16, accent_top=tn["strong"])
        add_badge_title_row(s, cx + 22, 186, cw - 44, num, title, tone=tone, r=19, num_size=16.5, title_size=22)
        add_bullets(s, cx + 22, 250, cw - 44, 260, items, size=18.5, bullet_color=tn["strong"], space_after=16, line_spacing=1.34)

    add_callout(s, 64, 566, 1152, 78, "恭喜完成 **Stage 1–3 全部 30 讲**！你已具备稳拿 **CSP-J 一等 / CSP-S 提高基础关 / CF Expert** 的完整底盘！", tone="mint", size=20.0)
    add_footer(s, 36, TOTAL, LABEL, size=15)


def slide_37_mini_walkthrough_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 思维演练", "综合思考 1：恰好有 `m` 封信装对的方案数？", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 1152, 146, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 178, 1080, "1", "两步拆解（联动第 29 讲组合数 + 本讲错排！）", tone="sky", r=18, num_size=16.5, title_size=22)
    add_flow_node(s, 96, 232, 340, 56, "先挑 m 封信装对：C(n, m)", tone="sky", title_size=18.5)
    add_arrow(s, 444, 260, 502, 260, color=T.PRIMARY, width_px=2.5)
    add_flow_node(s, 510, 232, 340, 56, "剩下 n-m 封全错：D(n - m)", tone="violet", title_size=18.5)
    add_arrow(s, 858, 260, 916, 260, color=T.TONES["mint"]["strong"], width_px=2.5)
    add_flow_node(s, 924, 232, 256, 56, "乘法原理相乘！", tone="mint", title_size=18.5)

    add_card(s, 64, 326, 1152, 234, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 346, 1088, 30, "手算验证（`n = 4`，按装对个数 `m = 0, 1, 2, 3, 4` 分类求和必等于 `4! = 24`！）", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_table(
        s, 96, 392, 1088, 140,
        headers=["装对 m", "C(4, m)", "D(4 - m)", "方案数 C(4, m) × D(4 - m)"],
        rows=[
            ["0 / 1 / 2", "1 / 4 / 6", "D(4)=9, D(3)=2, D(2)=1", "**9** / **8** / **6**"],
            ["3 / 4", "4 / 1", "D(1)=0, D(0)=1", "**0** / **1**"],
        ],
        col_widths=[180, 210, 360, 338],
        header_size=18, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=["sky", "amber"],
    )

    add_callout(s, 64, 586, 1152, 64, "加总核验：**`9 + 8 + 6 + 0 + 1 = 24 = 4!`** √！这就是洛谷 **P4071《排列计数》** 的核心结论！", tone="mint", size=19.5)
    add_footer(s, 37, TOTAL, LABEL, size=15)


def slide_38_mini_walkthrough_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 思维演练", "综合思考 2：0/1 串不含连续 `111` 的 `3 × 3` 转移矩阵", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 128, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 174, 1088, 30, "状态定义：`dp[n][j]` = 长度为 `n`，**末尾恰好连续 `j` 个 `1`**（`j` 取 `0, 1, 2`）的合法串个数", size=19.5, color=T.TONES["violet"]["text"], bold=True, line_spacing=1.0)
    add_bullets(s, 96, 214, 1088, 56, [
        "新填 `0`：任何状态 `0, 1, 2` 都回到 **`j = 0`**！    新填 `1`：`j = 0 → 1`，`j = 1 → 2`（`j = 2` 禁填 `1`！）。",
    ], size=18.5, bullet_color=T.TONES["violet"]["strong"], space_after=6)

    # 左：3 状态自动机转移图；右：对应 3x3 转移矩阵
    add_card(s, 64, 304, 628, 256, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 322, 576, 28, "状态自动机转移图（蓝箭头 = 填 1，灰箭头 = 填 0）", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    cxs = [174, 378, 582]
    cy = 432
    r = 34
    # 填 1 向右箭头
    add_arrow(s, cxs[0] + r + 2, cy, cxs[1] - r - 4, cy, color=T.PRIMARY, width_px=2.5)
    add_text(s, (cxs[0] + cxs[1]) / 2 - 20, cy - 30, 40, 24, "+1", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    add_arrow(s, cxs[1] + r + 2, cy, cxs[2] - r - 4, cy, color=T.PRIMARY, width_px=2.5)
    add_text(s, (cxs[1] + cxs[2]) / 2 - 20, cy - 30, 40, 24, "+1", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    # 填 0 返回 j=0 下方折线
    add_line(s, cxs[1], cy + r + 2, cxs[1], cy + 68, color=T.TEXT_MUTED, width_px=2.0)
    add_line(s, cxs[2], cy + r + 2, cxs[2], cy + 68, color=T.TEXT_MUTED, width_px=2.0)
    add_line(s, cxs[2], cy + 68, cxs[0], cy + 68, color=T.TEXT_MUTED, width_px=2.0)
    add_arrow(s, cxs[0], cy + 68, cxs[0], cy + r + 4, color=T.TEXT_MUTED, width_px=2.2)
    add_rect(s, 332, cy + 56, 92, 24, fill=T.WHITE, border=T.CARD_BORDER, border_w=1.2, radius=12)
    add_text(s, 332, cy + 56, 92, 24, "填 0 清零", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # 0->0 上方自环提示
    add_text(s, cxs[0] - 54, cy - r - 34, 108, 24, "填 0 留守", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.0)

    for j in range(3):
        tn = T.TONES["sky" if j == 0 else ("mint" if j == 1 else "amber")]
        add_circle(s, cxs[j], cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.4)
        add_text(s, cxs[j] - r, cy - r, 2 * r, 2 * r, f"j={j}", size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_card(s, 716, 304, 500, 256, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 740, 322, 452, 28, "对应 `3 × 3` 转移矩阵 `T`", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    _draw_mat(s, 864, 370, [[1, 1, 1], [1, 0, 0], [0, 1, 0]], tone="mint", cell_w=54, cell_h=44, gap=8, text_size=20)
    add_text(s, 738, 526, 456, 26, "n=1 初值 [1, 1, 0]^{T}；乘 T^{n-1} 后 3 行相加！", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.0)

    add_callout(s, 64, 586, 1152, 64, "验证：`n=1` → `2`；`n=2` → `T×[1,1,0]=[2,1,1]` 和=`4`；`n=3` → `[4,2,1]` 和=`7`（仅漏掉 `111`）！√", tone="mint", size=19.0)
    add_footer(s, 38, TOTAL, LABEL, size=15)


def slide_39_stage4_preview(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 下阶段预告", "Stage 3 圆满收官！下一站：Stage 4 提高级完全体", kicker_size=18, title_size=38)

    items = [
        ("31–34", "核心进阶与工程化", "sky", [
            "反悔贪心 & 折半/IDA* 搜索",
            "分层图、同余最短路与差分约束",
            "大模拟状态机 & **随机对拍四件套**",
        ]),
        ("35–40", "数据结构与数论深化", "violet", [
            "三分法、0-1 分数规划",
            "权值线段树、扫描线与 0-1 Trie",
            "CRT / exCRT 与扩展欧拉定理",
        ]),
        ("41–50", "现代竞赛思维破壁", "mint", [
            "构造不变量与交互题信息下界",
            "笛卡尔树 `O(1)` LCA 与换根 DP",
            "概率期望、博弈 SG、数位 DP、Lucas",
        ]),
    ]
    cw, gap = 368, 24
    for i, (rng, title, tone, bullets) in enumerate(items):
        cx = 64 + i * (cw + gap)
        tn = T.TONES[tone]
        add_card(s, cx, 162, cw, 374, tone="white", radius=16, accent_top=tn["strong"])
        add_chip(s, cx + 22, 186, 118, 34, f"第 {rng} 讲", tone=tone, size=16)
        add_text(s, cx + 22, 234, cw - 44, 34, title, size=22.5, color=T.TEXT, bold=True, line_spacing=1.0)
        add_bullets(s, cx + 22, 286, cw - 44, 224, bullets, size=18.5, bullet_color=tn["strong"], space_after=16, line_spacing=1.35)

    add_callout(s, 64, 566, 1152, 78, "提示：原第 30 讲《上机考试与竞赛实战指南》已完整归档保存，其中的**对拍与工程化**将在 **第 34 讲** 全新升级回归！", tone="amber", size=19.5)
    add_footer(s, 39, TOTAL, LABEL, size=15)


# =====================================================================
# Slides 40–43: 避坑卡与总结题单
# =====================================================================
def slide_40_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (1/2)", "常见避坑卡：容斥原理三大高频翻车点", kicker_size=18, title_size=38)
    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "容斥求 `lcm` 直接相乘导致爆 `long long` 变负数",
        "多个质数连乘远超 9×10^{18}",
        "cur = cur * a[i]\n    / __gcd(cur, a[i]);",
        "if (a[i]/g > n/cur) break;\ncur = cur / g * a[i];",
        "先除再判早停", "pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "混淆 `mask` 应该从 `0` 还是 `1` 开始枚举",
        "整除计数不含空集，补集计数含空集",
        "上界隔板从 mask = 1\n漏掉无违规总数!",
        "整除：mask = 1..2^{k}-1\n补集：mask = 0..2^{k}-1",
        "空集算不算先想清", "amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "带取模的容斥减法忘记 `+ MOD` 出现负数答案",
        "C++ 中负数取模仍保留负号",
        "ans = (ans - ways) % MOD;\n// 输出 -12345!",
        "ans = (ans - ways\n       + MOD) % MOD;",
        "减法取模必加 MOD", "violet",
    )
    add_footer(s, 40, TOTAL, LABEL, size=15)


def slide_41_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑卡 (2/2)", "常见避坑卡：矩阵快速幂三大高频翻车点", kicker_size=18, title_size=38)
    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "结果矩阵 `res` 初始化成全 `0` 而非单位阵 `I`",
        "习惯了加法累加初值写 0",
        "Mat res = {};\n// 乘啥都是全 0!",
        "Mat res = {};\nfor (i) res.a[i][i] = 1;",
        "主对角线全填 1", "pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "局部矩阵 `c` 未清零，或颠倒左右乘顺序",
        "矩阵乘法不满足交换律且栈有脏值",
        "Mat c; // 脏值累加!\n误把 A×B 写成 B×A",
        "Mat c = {}; // 先清零\n严格核对行 × 列方向",
        "先清零再核左右", "amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "小 `n` 未特判导致 `n - 2` 下溢成天文数字",
        "无符号 ull 下 1 - 2 = 2^{64} - 1",
        "ull n; cin >> n;\nmpow(base, n - 2);",
        "if (n <= 2) { 特判返回; }\nmpow(base, n - 2);",
        "幂次前先守边界", "violet",
    )
    add_footer(s, 41, TOTAL, LABEL, size=15)


def slide_42_formulas_cheat(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 公式速查卡", "一页收藏：第 30 讲考场核心公式总览", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 386,
        headers=["知识点", "必背核心公式 / 关键模板", "适用条件 / 复杂度"],
        rows=[
            ["容斥原理通式", "奇加偶减（不含空集）/ 偶加奇减（含空集）", "`k ≤ 20`，`O(k · 2^{k})`"],
            ["安全 `lcm` 早停", "`if (a[i] / g > n / cur) break; cur = cur / g * a[i];`", "彻底防 `ll` 溢出"],
            ["错位排列 `D(n)`", "`D(n) = (n - 1)(D(n - 1) + D(n - 2))`，`D(0)=1, D(1)=0`", "`O(n)`，记得开 `ll`"],
            ["带上界隔板容斥", "违规 `x_{i} ≥ lim_{i} + 1` → `need -= lim_{i} + 1`", "`C(need+k-1, k-1)`"],
            ["矩阵快速幂", "`res = I`；`while (b) { if (b&1) res=mul(res,base); ... }`", "`O(k^{3} log n)`"],
        ],
        col_widths=[216, 624, 312],
        header_size=19, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "pink", "violet", "mint", "amber"],
    )
    add_callout(s, 64, 572, 1152, 72, "图论彩蛋：**邻接矩阵 `A^{k}[u][v]`** = 恰好走 `k` 步路径数；改用 **`(min, +)`** 广义矩阵乘法即得恰好 `k` 步最短路！", tone="violet", size=19.0)
    add_footer(s, 42, TOTAL, LABEL, size=15)


def slide_43_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 总结与题单", "一页回顾第 30 讲 & 洛谷课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 540, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 178, 488, "√", "今天必须带走的 4 个核心收获", tone="sky", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 90, 240, 488, 290, [
        "看到重叠计数，条件反射写**奇加偶减 + 安全 `lcm`**。",
        "会用补集容斥解**错位排列**与**带上界隔板**问题。",
        "能独立把线性递推翻译成 `k × k` 转移矩阵加速。",
        "记住 **邻接矩阵 `A^{k}`** = 恰好走 `k` 步路径数！",
    ], size=19.5, space_after=16, line_spacing=1.34)

    add_card(s, 632, 152, 584, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 658, 178, 532, 34, "洛谷课后必刷题单（由易到难）", size=22.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.0)
    add_table(
        s, 656, 228, 536, 274,
        headers=["题号", "题目名称", "巩固重点"],
        rows=[
            ["P1595", "信封问题", "错位排列递推模板"],
            ["P1962", "斐波那契数列", "`2 × 2` 矩阵快速幂"],
            ["P1939", "矩阵加速（数列）", "`3 × 3` 转移矩阵"],
            ["P3390", "矩阵快速幂模板", "动态 `k` 阶 + `i-k-j`"],
            ["P1450", "硬币购物", "完全背包 + 容斥上界"],
        ],
        col_widths=[108, 200, 228],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )
    add_text(s, 656, 514, 536, 34, "推荐顺序：P1595 → P1962 → P1939 → P3390 → P1450", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 586, 1152, 64, "Stage 3 完结撒花！下一站 · **第 31 讲《反悔贪心与优先队列维护》**（开启 Stage 4 提高级完全体）！", tone="mint", size=19.5)
    add_footer(s, 43, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_pie_two_sets,
        slide_04_pie_three_sets,
        slide_05_pie_example_100,
        slide_06_pie_bitmask,
        slide_07_pie_lcm_safe,
        slide_08_pie_code_1,
        slide_09_pie_code_2,
        slide_10_pie_code_3,
        slide_11_derangement_visual,
        slide_12_derangement_recur_clean,
        slide_13_p1595_code,
        slide_14_bounded_pie_visual,
        slide_15_bound_pie_code_a,
        slide_16_bound_pie_code_b,
        slide_17_pie_summary_models,
        slide_18_pie_to_matrix_bridge,
        slide_19_mat_mul_visual,
        slide_20_mat_props,
        slide_21_fib_derive,
        slide_22_fib_align,
        slide_23_mpow_trace,
        slide_24_p1962_code_a,
        slide_25_p1962_code_b,
        slide_26_p1962_code_c,
        slide_27_mat_models,
        slide_28_p1939_derive,
        slide_29_p1939_code_1,
        slide_30_p1939_code_2,
        slide_31_graph_walk_visual,
        slide_32_mat_graph_ext,
        slide_33_mat_complexity,
        slide_34_pie_vs_dp,
        slide_35_mat_pow_template_note,
        slide_36_math_module_review,
        slide_37_mini_walkthrough_1,
        slide_38_mini_walkthrough_2,
        slide_39_stage4_preview,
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
