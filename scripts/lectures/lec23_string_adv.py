"""生成第 23 讲 PPTX：字符串哈希、KMP 与 Trie（CinnamoFan 天空浅蓝白主题，53 页课堂投影大字版）."""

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

TOTAL = 53
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 23 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "23-字符串哈希、KMP与Trie.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P3370_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10000",
    "using namespace std;",
    "typedef long long ll;",
    "typedef unsigned long long ull;",
    "const ull B1 = 131;",
    "const ll B2 = 13331, Mod = 1000000007;",
    "pair<ull, ll> h[Maxn + 5];",
    "pair<ull, ll> getHash(const string &s)",
    "{",
    "    ull h1 = 0;",
    "    ll h2 = 0;",
    "    for (int i = 0; i < (int)s.size(); i++)",
    "    {",
    "        ull c = (unsigned char)s[i];",
    "        h1 = h1 * B1 + c;",
    "        h2 = (h2 * B2 + (ll)c) % Mod;",
    "    }",
    "    return make_pair(h1, h2);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    string s;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> s;",
    "        h[i] = getHash(s);",
    "    }",
    "    sort(h + 1, h + n + 1);",
    "    int ans = (n > 0) ? 1 : 0;",
    "    for (int i = 2; i <= n; i++)",
    "        if (h[i] != h[i - 1])",
    "            ans++;",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P3375_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "int nx[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    string s, p;",
    "    cin >> s >> p;",
    "    int n = (int)s.size(), m = (int)p.size();",
    "    s = \" \" + s;",
    "    p = \" \" + p;",
    "    for (int i = 2, j = 0; i <= m; i++)",
    "    {",
    "        while (j && p[i] != p[j + 1])",
    "            j = nx[j];",
    "        if (p[i] == p[j + 1])",
    "            j++;",
    "        nx[i] = j;",
    "    }",
    "    for (int i = 1, j = 0; i <= n; i++)",
    "    {",
    "        while (j && s[i] != p[j + 1])",
    "            j = nx[j];",
    "        if (s[i] == p[j + 1])",
    "            j++;",
    "        if (j == m)",
    "        {",
    "            cout << i - m + 1 << '\\n';",
    "            j = nx[j];",
    "        }",
    "    }",
    "    for (int i = 1; i <= m; i++)",
    "        cout << nx[i] << (i == m ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

P8306_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 3000000",
    "using namespace std;",
    "int ch[Maxn + 5][62], pass[Maxn + 5], tot;",
    "int getId(char c)",
    "{",
    "    if (c >= 'a' && c <= 'z')",
    "        return c - 'a';",
    "    if (c >= 'A' && c <= 'Z')",
    "        return c - 'A' + 26;",
    "    return c - '0' + 52;",
    "}",
    "void insertStr(const string &s)",
    "{",
    "    int u = 0;",
    "    for (int i = 0; i < (int)s.size(); i++)",
    "    {",
    "        int c = getId(s[i]);",
    "        if (!ch[u][c])",
    "            ch[u][c] = ++tot;",
    "        u = ch[u][c];",
    "        pass[u]++;",
    "    }",
    "}",
    "int queryStr(const string &s)",
    "{",
    "    int u = 0;",
    "    for (int i = 0; i < (int)s.size(); i++)",
    "    {",
    "        int c = getId(s[i]);",
    "        if (!ch[u][c])",
    "            return 0;",
    "        u = ch[u][c];",
    "    }",
    "    return pass[u];",
    "}",
    "void solve()",
    "{",
    "    int n, q;",
    "    cin >> n >> q;",
    "    string s;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> s;",
    "        insertStr(s);",
    "    }",
    "    for (int i = 1; i <= q; i++)",
    "    {",
    "        cin >> s;",
    "        cout << queryStr(s) << '\\n';",
    "    }",
    "    for (int i = 0; i <= tot; i++)",
    "    {",
    "        pass[i] = 0;",
    "        memset(ch[i], 0, sizeof(ch[i]));",
    "    }",
    "    tot = 0;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int T;",
    "    cin >> T;",
    "    while (T--)",
    "        solve();",
    "    return 0;",
    "}",
]

# 演示子串双哈希（独立可编译测试）
SUB_HASH_DEMO = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "typedef unsigned long long ull;",
    "const ull B1 = 131;",
    "const ll B2 = 13331, Mod = 1000000007;",
    "ull h1[Maxn + 5], p1[Maxn + 5];",
    "ll h2[Maxn + 5], p2[Maxn + 5];",
    "void initHash(const string &s)",
    "{",
    "    int n = (int)s.size();",
    "    p1[0] = 1, p2[0] = 1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ull c = (unsigned char)s[i - 1];",
    "        p1[i] = p1[i - 1] * B1;",
    "        p2[i] = p2[i - 1] * B2 % Mod;",
    "        h1[i] = h1[i - 1] * B1 + c;",
    "        h2[i] = (h2[i - 1] * B2 + (ll)c) % Mod;",
    "    }",
    "}",
    "pair<ull, ll> getSub(int l, int r)",
    "{",
    "    int len = r - l + 1;",
    "    ull a = h1[r] - h1[l - 1] * p1[len];",
    "    ll b = (h2[r] - h2[l - 1] * p2[len] % Mod + Mod) % Mod;",
    "    return make_pair(a, b);",
    "}",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    initHash(s);",
    "    int l1, r1, l2, r2;",
    "    cin >> l1 >> r1 >> l2 >> r2;",
    "    cout << (getSub(l1, r1) == getSub(l2, r2)) << '\\n';",
    "    return 0;",
    "}",
]

# 演示单模子串哈希（用于幻灯片展示 + 独立编译验证）
SINGLE_SUB_SNIPPET = [
    "// 1-indexed 子串 s[l..r] 哈希值",
    "ll getSub(int l, int r)",
    "{",
    "    ll val = h[r] - h[l - 1] * p[r - l + 1] % Mod;",
    "    return (val + Mod) % Mod;",
    "}",
]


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


def _draw_edge_pill(slide, cx, cy, label, tone="sky", w=30, h=26, size=16.5):
    tn = T.TONES[tone]
    add_rect(slide, cx - w / 2, cy - h / 2, w, h, fill=T.WHITE, border=tn["border"], border_w=1.3, radius=7)
    add_text(
        slide, cx - w / 2, cy - h / 2, w, h, label,
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.5):
    """代码页右侧上下堆叠双卡片：消除右下空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 20, cy + 16, w - 36, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(
            slide, x + 24, cy + 64, w - 44, h1 - 74, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, reason, counter, right, motto, tone="pink"):
    """结构化四栏避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 10, w - 44, num, title, tone=tone, r=16, num_size=16, title_size=21.5)

    band_y = y + 52
    band_h = h - 64
    specs = [
        ("错因", reason, "slate", 252),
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


# =====================================================================
# Slide 01–03：封面、学习地图与问题引入
# =====================================================================
def slide_01_cover(prs, pno):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 23 讲", tone="sky", size=17)

    add_text(s, 72, 208, 630, 146, "字符串哈希、\nKMP 与 Trie", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "String Hash, KMP & Trie", size=21, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 630, 74,
        "告别暴力逐位比对！用数字指纹、失配回跳与\n共享前缀树，把字符串算法压到 **O(n)** 与 **O(1)**！",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 540, 168, 42, "滚动哈希 O(1)", tone="sky", size=17)
    add_chip(s, 254, 540, 168, 42, "KMP 线性匹配", tone="mint", size=17)
    add_chip(s, 436, 540, 152, 42, "Trie 前缀树", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    add_card(s, 736, 128, 480, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 158, 424, 32, "本讲三大核心武器预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 240, ["A", "B", "A", "B", "A"],
        cell_w=64, cell_h=54, gap=10,
        indices=["nx=0", "0", "1", "2", "3"],
        tones=["sky", "mint", "sky", "mint", "violet"], size=22,
        center_in=(736, 480), index_size=16,
    )
    add_text(s, 764, 310, 424, 30, "KMP：失配按 `nx_{j}` 回跳，主串永不回头", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 772, 358, 408, 162, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_bullets(
        s, 796, 378, 364, 130,
        [
            "滚动哈希：子串判等 → **`O(1)`**",
            "KMP 匹配：双指针扫 → **`O(n + m)`**",
            "Trie 树：前缀统计 → **`O(|S|)`**",
        ],
        size=19, color=T.TEXT, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.3,
    )
    add_chip(s, 772, 538, 408, 42, "配套：洛谷 P3370 · P3375 · P8306", tone="amber", size=16.5)


def slide_02_roadmap(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握哪四大核心？", kicker_size=18, title_size=38)

    cards = [
        ("01", "滚动哈希与双哈希", "字符串压成 B 进制整数，\nO(1) 提取子串并防范碰撞。", "sky", 64, 152),
        ("02", "KMP 与 `nx` 数组", "手推真前后缀与回跳链，\n理解主串永不回头 O(n + m)。", "mint", 656, 152),
        ("03", "最小循环节与拓展", "掌握周期公式 `n - nx_{n}`，\n哈希+二分秒求 LCP 与回文。", "amber", 64, 358),
        ("04", "Trie 树与局部清空", "静态数组共享前缀路径，\n多测只清 `0..tot` 防 TLE。", "violet", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(s, 64, 566, 1152, 78, "三大模板都是竞赛高频“基建工具”：掌握之后，**90% 的中档字符串题**都能直接上手！", tone="sky", size=21)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_03_why_adv(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · 问题引入", "为什么暴力逐位比对会在竞赛里直接超时？", kicker_size=18, title_size=38)

    add_table(
        s, 64, 166, 1152, 316,
        headers=["典型字符串任务", "暴力逐位做法", "本讲进阶算法", "`n = 10^{6}` 表现"],
        rows=[
            ["判断两个子串是否相等", "`O(n)` 逐字符对比", "滚动哈希 `O(1)`", "亿级次 vs 瞬间完成"],
            ["在主串找全部模式串", "`O(n × m)` 失败回头", "KMP `O(n + m)`", "TLE vs 10ms 稳过"],
            ["多串统计某前缀数量", "`O(n × |S|)` 逐串比", "Trie 字典树 `O(|S|)`", "TLE vs 一次走到头"],
        ],
        col_widths=[312, 286, 282, 272],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet"],
    )

    add_callout(
        s, 64, 520, 1152, 118,
        "核心思想只有一句话：**把“重复做过的字符比较”存下来或压缩掉！**\n哈希存成数字指纹  ·  KMP 存成失配回跳表 `nx[]`  ·  Trie 存成共享树路径。",
        tone="amber", size=20.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# Slide 04–17：字符串哈希 Polynomial Rolling Hash
# =====================================================================
def slide_04_hash_concept(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 字符串哈希", "滚动哈希：把字符串看成 B 进制大整数", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 580, 356, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 524, 34, "类比十进制：每个位置乘以对应权重", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_array_strip(
        s, 0, 254, ["a", "b", "c"],
        cell_w=118, cell_h=56, gap=18,
        indices=["× B^{2}", "× B^{1}", "× B^{0}"],
        tones=["sky", "mint", "violet"], size=24,
        center_in=(64, 580), index_size=17.5,
    )
    add_bullets(
        s, 92, 336, 524, 156,
        [
            "十进制：`123 = 1 × 10^{2} + 2 × 10 + 3`",
            "字符串：`\"abc\" = a · B^{2} + b · B + c`",
            "太长存不下？全程对大质数 **`M`** 取模！",
        ],
        size=20, space_after=12, line_spacing=1.32,
    )

    add_card(s, 672, 154, 544, 356, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 702, 178, 484, 34, "底数 `B` 与模数 `M` 怎么选？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 702, 232, 484, 258,
        [
            "底数 **`B`**：大于字符集大小的质数。",
            "竞赛最常用 **`B = 131`** 或 **`13331`**。",
            "模数 **`M`**：选极大质数，如 `10^{9} + 7`。",
            "或用 `unsigned long long` 自动模 **`2^{64}`**。",
        ],
        size=20.5, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.35,
    )

    add_callout(s, 64, 540, 1152, 102, "核心直觉：**不同字符串映射成不同的“数字指纹”**，\n比较两串是否相等，瞬间从 `O(n)` 逐字比对变成 `O(1)` 比两个整数！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_05_hash_map_one(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 字符串哈希", "关键细节：字符映射必须从 1 开始！", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 352, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 180, 504, "×", "错误做法：`'a'` 映射成 `0`", tone="pink", r=19, num_size=18, title_size=23)
    add_array_strip(
        s, 0, 268, ["\"a\"", "\"aa\"", "\"aaa\""],
        cell_w=138, cell_h=54, gap=18,
        indices=["哈希 = 0", "哈希 = 0", "哈希 = 0"],
        tones=["pink", "pink", "pink"], size=21,
        center_in=(64, 560), index_size=16.5,
    )
    add_bullets(
        s, 92, 344, 504, 146,
        [
            "如同十进制里 **`007 == 7`**，前导零消失！",
            "`\"a\"`, `\"aa\"`, `\"ab\"` 与 `\"b\"` 全部撞车！",
            "就算换双哈希也**完全无法挽救**！",
        ],
        size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10,
    )

    add_card(s, 656, 156, 560, 352, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 180, 504, "√", "正确做法：映射值全部 `>= 1`", tone="mint", r=19, num_size=18, title_size=23)
    add_array_strip(
        s, 0, 268, ["\"a\"", "\"aa\"", "\"aaa\""],
        cell_w=138, cell_h=54, gap=18,
        indices=["1", "B + 1", "B^{2}+B+1"],
        tones=["mint", "mint", "mint"], size=21,
        center_in=(656, 560), index_size=16.5,
    )
    add_bullets(
        s, 684, 344, 504, 146,
        [
            "纯小写字母：写 **`s[i] - 'a' + 1`**（`1..26`）。",
            "任意 ASCII：写 **`(unsigned char)s[i]`**。",
            "可见字符 ASCII 为 `33..126`，天然非零！",
        ],
        size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10,
    )

    add_callout(s, 64, 540, 1152, 102, "牢记口诀：**永远不把任何字符映射成 0！**\n只要 `c >= 1`，长度不同的全首字母串（如 `\"a\"` 与 `\"aa\"`）就会严格区分。", tone="amber", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_06_hash_prefix(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 字符串哈希", "前缀哈希递推：O(n) 预处理整串与幂表", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 250, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 500, 32, "两大递推公式（1-indexed）", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 94, 226, 500, 162,
        [
            "初值：`h_{0} = 0`，`p_{0} = 1`",
            "**`p_{i} = (p_{i-1} · B) mod M`**",
            "**`h_{i} = (h_{i-1} · B + s_{i}) mod M`**",
        ],
        size=20.5, bullet_color=T.PRIMARY, space_after=14,
    )

    add_code_box(
        s, 656, 152, 560,
        [
            "p[0] = 1;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    p[i] = p[i - 1] * B % Mod;",
            "    h[i] = (h[i - 1] * B + s[i]) % Mod;",
            "}",
        ],
        title="hash_init.cpp", hl_lines=[4, 5],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, show_ln=False, title_size=16, h=250,
    )

    add_text(s, 64, 422, 1152, 32, "小例演示：设 `B = 10`，映射 `a=1, b=2, c=3`，计算 `s = \"abc\"`：", size=20.5, color=T.TEXT, bold=True)
    add_table(
        s, 64, 464, 1152, 182,
        headers=["下标 `i`", "`s[i]`", "幂表 `p[i]` = `B^{i}`", "前缀哈希 `h[i]`", "展开式"],
        rows=[
            ["0", "空", "1", "0", "初值"],
            ["1", "`a` (1)", "10", "**1**", "1"],
            ["2", "`b` (2)", "100", "**12**", "`1 × 10 + 2`"],
            ["3", "`c` (3)", "1000", "**123**", "`12 × 10 + 3`"],
        ],
        col_widths=[136, 156, 260, 220, 380],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint", "violet"],
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_07_hash_sub_derive(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 字符串哈希", "O(1) 提取任意子串 [l, r]：公式推导", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 316, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 178, 1088, 32, "示例：提取 `s = \"abcbde\"` 的子串 `s[3..5] = \"cbd\"`（长度 `len = 5 - 3 + 1 = 3`）", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 262, ["a", "b", "c", "b", "d", "e"],
        cell_w=92, cell_h=56, gap=12,
        indices=["1", "2", "l=3", "4", "r=5", "6"],
        tones=["amber", "amber", "mint", "mint", "mint", "slate"], size=24,
        center_in=(64, 1152), index_size=17,
    )

    add_rect(s, 118, 344, 502, 98, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.2, radius=12)
    add_text(s, 134, 356, 470, 74, "`h_{5}` = `aB^{4} + bB^{3}` + **`cB^{2} + bB + d`**\n`h_{2} · B^{3}` = `aB^{4} + bB^{3}`", size=19.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_arrow(s, 636, 393, 682, 393, color=T.TONES["mint"]["strong"], width_px=3.0)

    add_rect(s, 698, 344, 464, 98, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=12)
    add_text(s, 714, 356, 432, 74, "两式相减，高位 **`a, b`** 精确抵消！\n剩余 **`cB^{2} + bB + d`** = `\"cbd\"` 哈希", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_callout(
        s, 64, 506, 1152, 126,
        "万能子串哈希公式（1-indexed 闭区间 `[l, r]`，长度 `len = r - l + 1`）：\n**`hash(l, r) = (h_{r} - h_{l-1} · B^{r-l+1} mod M + M) mod M`**",
        tone="sky", size=22,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_08_hash_numeric(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 数值手推验证", "代入具体数字算一遍：为什么必须 + M？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 564, 474, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 508, 32, "验证 1：`s = \"abcde\"`，`B = 10`（无取模）", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 218, 508, 28, "映射 `a=1, b=2, c=3, d=4, e=5`：", size=18.5, color=T.TEXT_SUB)
    add_array_strip(
        s, 0, 284, ["1", "12", "123", "1234", "12345"],
        cell_w=92, cell_h=50, gap=10,
        indices=["h_{1}", "h_{2}", "h_{3}", "h_{4}", "h_{5}"],
        tones=["sky", "amber", "mint", "mint", "mint"], size=19,
        center_in=(64, 564), index_size=16.5,
    )
    add_bullets(
        s, 92, 360, 508, 236,
        [
            "目标子串：`s[3..5] = \"cde\"`，长度 `3`。",
            "`h_{5} = 12345`，`h_{2} × 10^{3} = 12000`。",
            "相减：**`12345 - 12000 = 345`**！",
            "直接算 `\"cde\"`：`3×100 + 4×10 + 5 = 345`。",
            "**分毫不差！**",
        ],
        size=19.5, bullet_color=T.PRIMARY, space_after=11, line_spacing=1.28,
    )

    add_card(s, 652, 152, 564, 474, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 680, 178, 508, 32, "验证 2：加上取模 **`M = 97`**（出现负数！）", size=21.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(
        s, 680, 232, 508, 254,
        [
            "`h_{5} = 12345 mod 97 =` **`26`**",
            "`h_{2} = 12 mod 97 = 12`，`10^{3} mod 97 = 30`",
            "`(h_{2} × 30) mod 97 = 360 mod 97 =` **`69`**",
            "直接相减：`26 - 69 =` **`-43`**（负数错误！）",
            "修正：**`(-43 + 97) mod 97 = 54`**",
        ],
        size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=13, line_spacing=1.28,
    )
    add_rect(s, 680, 508, 508, 86, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=12)
    add_text(s, 696, 518, 476, 66, "直接验证 `\"cde\"`：`345 mod 97 =` **`54`**！\n**先 `+ M` 再 `% M` 才是正确余数！**", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_09_hash_sub_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 字符串哈希", "子串哈希代码：与普通前缀和一模一样", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 680, SINGLE_SUB_SNIPPET,
        title="getSub.cpp", hl_lines=[4, 5],
        size_px=18.5, line_h_px=33.0, head_h=38, pad_y=16, show_ln=False, title_size=16, h=290,
    )
    _add_dual_cards(
        s, 770, 154, 446, 290, 18,
        ("1", "为什么乘 `p[r - l + 1]`", [
            "把 `h[l-1]` 左移区间长度位，",
            "与 `h[r]` 最高位对齐。",
        ], "sky"),
        ("2", "为什么先 `% Mod` 再 `+ Mod`", [
            "保证差值严格在 `(-Mod, Mod)`，",
            "加一次 `Mod` 取模稳落 `[0, Mod)`。",
        ], "pink"),
        bullet_size=18.5,
    )

    add_table(
        s, 64, 480, 1152, 162,
        headers=["对比项", "普通前缀和 `s[]`", "滚动哈希 `h[]`（带模 `M`）"],
        rows=[
            ["预处理递推", "`s[i] = s[i - 1] + a[i]`", "`h[i] = (h[i - 1] * B + c) % M`"],
            ["查询 `[l, r]`", "`s[r] - s[l - 1]`", "`(h[r] - h[l - 1] * p[r - l + 1] % M + M) % M`"],
        ],
        col_widths=[210, 390, 552],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint"],
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_10_birthday(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 冲突防范", "哈希碰撞与生日悖论：n 约 √M 就会撞车！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 126, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 168, 1088, 94,
        "**生日悖论直观理解**：班级只要 **23 人**，就有超过 50% 概率两人生日相同（而不是 `365/2`）！\n"
        "同理，哈希值域为 `M` 时，只要大约 **`n` 约 `√M`** 个不同串，**至少撞一对的概率就超过 50%！**",
        size=20.5, color=T.PRIMARY_DARK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_table(
        s, 64, 310, 1152, 240,
        headers=["模数方案 `M`", "危险线 `√M`", "随机数据风险", "能否被构造串 Hack？"],
        rows=[
            ["`10^{9} + 7`（单哈希）", "约 `3.16 × 10^{4}`", "`10^{5}` 串几乎必撞", "极易被卡（WA）"],
            ["`2^{64}`（`ull` 自然溢出）", "约 `4.29 × 10^{9}`", "随机极难碰撞", "可被 Thue-Morse 串卡"],
            ["**双哈希 `2^{64}` + `10^{9}+7`**", "约 `4.29 × 10^{14}`", "撞概率约 `10^{-29}`", "几乎不可能被卡"],
        ],
        col_widths=[340, 230, 270, 312],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "amber", "mint"],
    )

    add_callout(s, 64, 578, 1152, 66, "竞赛铁律：只要涉及字符串哈希，**默认直接写双哈希**，多 3 行代码换零翻车！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_11_double_hash(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 冲突防范", "自然溢出 vs 双哈希：子串版标准模板", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 696, SUB_HASH_DEMO[22:29],
        title="double_hash_sub.cpp", hl_lines=[4, 5, 6],
        size_px=17.5, line_h_px=31.5, head_h=36, pad_y=14, show_ln=False, title_size=16, h=296,
    )
    _add_dual_cards(
        s, 786, 152, 430, 296, 16,
        ("1", "`ull` 自然溢出", [
            "利用无符号溢出等价 mod `2^{64}`，",
            "无 `%` 运算，常数极小。",
        ], "sky"),
        ("2", "第二维模质数", [
            "配质数 `Mod = 10^{9} + 7`",
            "与不同底数 `B2 = 13331`。",
        ], "violet"),
        bullet_size=18.5,
    )

    add_card(s, 64, 468, 564, 174, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 490, 504, 30, "为什么用 `unsigned long long`？", size=21.5, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 94, 530, 504, 96, "C++ 中**有符号整数溢出是未定义行为**，\n但无符号 `ull` 溢出标准保证对 **`2^{64}`** 取模，\n所以减法也不用手动 `+ Mod`！", size=19, color=T.TEXT, line_spacing=1.34)

    add_card(s, 652, 468, 564, 174, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 682, 490, 504, 30, "如何判两个子串相等？", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 682, 530, 504, 96, "直接用 `pair<ull, ll>` 返回双指纹，\n写 **`getSub(l1, r1) == getSub(l2, r2)`**，\n**两个分量同时相等**才算相等！", size=19, color=T.TEXT, line_spacing=1.34)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_12_p3370_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 转化", "洛谷 P3370：【模板】字符串哈希", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 326, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述（`n ≤ 10^{4}`，`|s| ≤ 1500`）", size=22, color=T.TEXT, bold=True)
    add_bullets(
        s, 92, 226, 504, 232,
        [
            "给定 `n` 个字符串（含数字与大小写字母）。",
            "求其中**本质不同**的字符串共有多少个？",
            "样例：`abc, aaaa, abc, abcc, 12345`。",
            "输出：**`4`**（只有 `abc` 重复了一次）。",
        ],
        size=20, space_after=14,
    )

    add_card(s, 656, 154, 560, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "解题思路：双哈希 + 排序去重", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 684, 226, 504, 232,
        [
            "轨 1：`ull h1` 自然溢出，底数 `B1 = 131`。",
            "轨 2：`ll h2` 模 `10^{9}+7`，底数 `B2 = 13331`。",
            "全部存进 `pair<ull, ll> h[Maxn + 5]`。",
            "`sort` 排序后统计 **`h[i] != h[i - 1]`** 次数。",
        ],
        size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14,
    )

    add_callout(s, 64, 514, 1152, 122, "时间复杂度：**`O(sum|s| + n log n)`**（比 `sort` 字符串数组快得多！）。\n细节：取字符写 `(unsigned char)s[i]`，防止高字节 `char` 变成负数导致哈希异常！", tone="sky", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_13_p3370_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码 (1/4)", "P3370 完整代码：双哈希常量与数组", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 680, P3370_CODE[:8],
        title="p3370.cpp (1/4 · 定义)", hl_lines=[6, 7, 8],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, title_size=16, h=308,
    )
    _add_dual_cards(
        s, 770, 154, 446, 308, 18,
        ("1", "双底数双模数", [
            "`B1 = 131` 配 `ull` 溢出，",
            "`B2 = 13331` 配 `10^{9} + 7`。",
        ], "sky"),
        ("2", "`pair` 打包指纹", [
            "`sort` 与 `!=` 原生支持",
            "`pair` 字典序比较。",
        ], "mint"),
    )
    add_callout(s, 64, 498, 1152, 128, "开数组习惯：`#define Maxn 10000`，统一开 **`h[Maxn + 5]`** 防 1-indexed 越界。\n本题只需整串哈希无需提子串，所以不用预处理幂表 `p[]`！", tone="sky", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_14_p3370_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码 (2/4)", "P3370 完整代码：`getHash` 双轨滚动", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3370_CODE[8:20],
        title="p3370.cpp (2/4 · 哈希)", hl_lines=[7, 8, 9, 11],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=9, title_size=16, h=402,
    )
    _add_dual_cards(
        s, 770, 152, 446, 402, 18,
        ("1", "强转 `unsigned char`", [
            "防止扩展 ASCII 变成负数，",
            "字符值稳落 `1..255` 区间。",
        ], "amber"),
        ("2", "`const string &s` 传参", [
            "加 `&` 传引用避免拷贝，",
            "单串长 `1500` 时提速显著。",
        ], "mint"),
    )
    add_callout(s, 64, 578, 1152, 64, "两套哈希独立滚动：第 16 行自然溢出 `2^{64}`，第 17 行随时对 `Mod` 取模防 `ll` 溢出！", tone="mint", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_15_p3370_code_3(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码 (3/4)", "P3370 完整代码：快读与批量计算指纹", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3370_CODE[20:32],
        title="p3370.cpp (3/4 · 读入)", hl_lines=[3, 4, 11],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=21, title_size=16, h=408,
    )
    _add_dual_cards(
        s, 770, 152, 446, 408, 18,
        ("1", "读入关同步流", [
            "`n` 个长串读入量大，",
            "开 `sync_with_stdio(false)`。",
        ], "sky"),
        ("2", "只存指纹不存原串", [
            "空间从 `15 MB` 压到 `160 KB`，",
            "后续排序速度飞快。",
        ], "violet"),
    )
    add_callout(s, 64, 582, 1152, 60, "注意：把 `string s;` 放在循环外复用同一块内存，可减少重复申请开销。", tone="sky", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_16_p3370_code_4(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码 (4/4)", "P3370 完整代码：排序去重与样例核对", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 680, P3370_CODE[32:],
        title="p3370.cpp (4/4 · 去重)", hl_lines=[1, 2, 4, 5],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=33, title_size=16, h=308,
    )
    _add_dual_cards(
        s, 770, 154, 446, 308, 18,
        ("1", "边界 `n == 0` 保护", [
            "`ans = (n > 0) ? 1 : 0`，",
            "空输入也绝不多算成 `1`。",
        ], "amber"),
        ("2", "相邻判不等计数", [
            "排序后相同指纹必相邻，",
            "每次变化 `ans++` 即可。",
        ], "mint"),
    )
    add_callout(s, 64, 498, 1152, 128, "样例核对：`[abc, aaaa, abc, abcc, 12345]` 排序后仅一对 **`abc` 指纹相同**，\n`ans` 从 `1` 加了 `3` 次变为 **`4`**！（也可用 `unique(h + 1, h + n + 1) - (h + 1)` 一行写完）", tone="mint", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_17_hash_extensions(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 哈希高频拓展", "学会子串哈希，这三类题直接降维打击！", kicker_size=18, title_size=38)

    exts = [
        ("1", "子串判相等  O(1)", "预处理前缀双哈希后，\n任意问 `s[l1..r1]` 与 `s[l2..r2]`\n是否相等，只需一行比较：\n`getSub(l1, r1)`\n`== getSub(l2, r2)`", "sky", "基础必会"),
        ("2", "回文子串判断  O(1)", "正着算前缀哈希 `h[]`，\n倒着算后缀哈希 `rh[]`。\n子串 `[l, r]` 是回文，等价于\n**正序哈希 == 反转区间哈希**！", "pink", "配合枚举中心"),
        ("3", "两后缀 LCP  O(log n)", "最长公共前缀（LCP）有单调性：\n前 `mid` 位相等，更短必相等！\n**二分长度 `mid`**，每次 `check`\n用 `O(1)` 哈希判两前缀相等！", "mint", "竞赛超高频"),
    ]
    for i, (num, title, desc, tone, chip_txt) in enumerate(exts):
        x = 64 + i * 394
        add_card(s, x, 158, 364, 386, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 184, 320, num, title, tone=tone, r=18, num_size=16.5, title_size=21.5)
        add_text(s, x + 24, 246, 316, 224, desc, size=19.5, color=T.TEXT, line_spacing=1.42)
        add_chip(s, x + 24, 482, 316, 40, chip_txt, tone=tone, size=17)

    add_callout(s, 64, 574, 1152, 70, "实战连招：**哈希 + 二分**还能用来求两子串字典序大小（二分 LCP 后比较下一位字符）！", tone="violet", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# Slide 18–33：KMP 算法
# =====================================================================
def slide_18_kmp_brute(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · KMP 算法", "暴力匹配为何会在竞赛里慢到 O(n × m)？", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 304, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 178, 1088, 32, "经典卡暴力样例：主串 `s = \"AAAAAAB\"`，模式串 `p = \"AAAB\"`", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 180, 238, 130, 48, "主串 `s`:", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 330, 238, ["A", "A", "A", "A", "A", "A", "B"],
        cell_w=68, cell_h=48, gap=10,
        tones=["slate", "slate", "slate", "pink", "slate", "slate", "white"], size=22,
    )
    add_text(s, 180, 300, 130, 44, "第 1 趟:", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 330, 300, ["A", "A", "A", "B"],
        cell_w=68, cell_h=44, gap=10,
        tones=["sky", "sky", "sky", "pink"], size=21,
    )
    add_text(s, 666, 300, 260, 44, "第 4 位失配，退回重来", size=18.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 180, 358, 130, 44, "第 2 趟:", size=18.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 408, 358, ["A", "A", "A", "B"],
        cell_w=68, cell_h=44, gap=10,
        tones=["amber", "amber", "sky", "pink"], size=21,
    )
    add_text(s, 744, 358, 280, 44, "又把已知的 `AA` 再比一遍！", size=18.5, color=T.TONES["amber"]["text"], valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 96, 416, 1088, 30, "每次失配都像“金鱼失忆”：主串指针 **`i`** 退回起点下一格，白白浪费前面已知信息！", size=19.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 494, 1152, 138, "最坏代价：当主串 `n = 10^{5}` 个 `'A'`、模式串 `m = 10^{4}` 个 `'A'` 加 `'B'` 时，\n暴力需要约 **`10^{9}` 次比较**（直接 TLE）！而 KMP 只需要 **`n + m` 约 `1.1 × 10^{5}` 次**！", tone="pink", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_19_kmp_intuition(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · KMP 算法", "KMP 核心直觉：失配时主串指针永不回头！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 304, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "`s = \"abababc\"` 匹配 `p = \"ababc\"`：第 5 位 **`'a' != 'c'`** 失配！", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 先画背景竖虚线（对齐共享的 "ab"：列 3 与 列 4）
    # x = 330, cell_w = 68, gap = 10 -> col 3 starts 330+2*78=486; col 4 ends 330+3*78+68=632
    add_line(s, 481, 218, 481, 404, color=T.TONES["mint"]["strong"], width_px=2.4, dash=True)
    add_line(s, 637, 218, 637, 404, color=T.TONES["mint"]["strong"], width_px=2.4, dash=True)

    add_text(s, 190, 228, 124, 48, "主串 `s`:", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 330, 228, ["a", "b", "a", "b", "a", "b", "c"],
        cell_w=68, cell_h=48, gap=10,
        tones=["slate", "slate", "mint", "mint", "pink", "white", "white"], size=22,
    )
    add_text(s, 190, 290, 124, 44, "旧位置:", size=18.5, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 330, 290, ["a", "b", "a", "b", "c"],
        cell_w=68, cell_h=44, gap=10,
        tones=["sky", "sky", "mint", "mint", "pink"], size=21,
    )
    add_text(s, 190, 348, 124, 44, "直接滑动:", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 486, 348, ["a", "b", "a", "b", "c"],
        cell_w=68, cell_h=44, gap=10,
        tones=["mint", "mint", "sky", "sky", "sky"], size=21,
    )
    add_text(s, 96, 412, 1088, 30, "已匹配 **`\"abab\"`** 的末尾 **`\"ab\"`** 与开头 **`\"ab\"`** 相同 → 直接对齐继续比第 5 位！", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 64, 484, 560, 154, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 506, 500, 30, "主串指针 `i`：只增不减", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 94, 548, 500, 70, "始终停在刚才失配的 `'a'`（第 5 位），\n不需要回头重扫任何已读字符！", size=19, color=T.TEXT, line_spacing=1.35)

    add_card(s, 656, 484, 560, 154, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 506, 500, 30, "模式串指针 `j`：按 `nx_{j}` 回跳", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 686, 548, 500, 70, "只把 `j` 从 `4` 跳到 **`nx_{4} = 2`**，\n接着比 **`s[5]`** 和 **`p[3]`** 即可！", size=19, color=T.TEXT, line_spacing=1.35)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_20_nx_def(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 前缀函数定义", "真前后缀与 `nx_{i}`（又称 Border 长度）", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 146, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_bullets(
        s, 96, 174, 1088, 112,
        [
            "**真前缀**：不含尾字符的开头子串；**真后缀**：不含首字符的结尾子串。",
            "**`nx_{i}`**：前 `i` 个字符中，**最长的相等真前后缀长度**（满足 `k < i` 且 `p[1..k] == p[i-k+1..i]`）。",
        ],
        size=20.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.32,
    )

    add_card(s, 64, 330, 1152, 304, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 356, 1088, 32, "例子：列举 `\"ABABA\"`（`i = 5`）的所有真前后缀对比", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_table(
        s, 96, 404, 1088, 206,
        headers=["长度 `k`", "真前缀 `p[1..k]`", "真后缀 `p[6-k..5]`", "是否相等？"],
        rows=[
            ["1", "`A`", "`A`", "相等（长度 1）"],
            ["2", "`AB`", "`BA`", "不等"],
            ["3", "**`ABA`**", "**`ABA`**", "相等（最长！`nx_{5} = 3`）"],
            ["4", "`ABAB`", "`BABA`", "不等"],
        ],
        col_widths=[160, 290, 290, 348],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", None],
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_21_trace_ababac_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 手推示例 (1/2)", "手推 `s = \"ABABAC\"`：计算 `i = 1..4`", kicker_size=18, title_size=38)

    steps = [
        ("i = 1", ["A"], ["slate"], "只有一个字符，不存在真前后缀", "nx_{1} = 0"),
        ("i = 2", ["A", "B"], ["slate", "slate"], "前缀 `A` != 后缀 `B`", "nx_{2} = 0"),
        ("i = 3", ["A", "B", "A"], ["mint", "slate", "mint"], "最长相等真前后缀为 **`A`**（长度 1）", "nx_{3} = 1"),
        ("i = 4", ["A", "B", "A", "B"], ["mint", "sky", "mint", "sky"], "最长相等真前后缀为 **`AB`**（长度 2）", "nx_{4} = 2"),
    ]
    for idx, (tag, chars, tones, note, res) in enumerate(steps):
        y = 152 + idx * 124
        add_card(s, 64, y, 1152, 108, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"] if idx >= 2 else T.CARD_BORDER)
        add_chip(s, 90, y + 32, 106, 44, tag, tone="sky" if idx < 2 else "mint", size=18)
        add_array_strip(s, 224, y + 29, chars, cell_w=56, cell_h=50, gap=8, tones=tones, size=22)
        add_text(s, 514, y + 22, 470, 64, note, size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25)
        add_chip(s, 1004, y + 31, 184, 46, res, tone="violet" if idx >= 2 else "slate", size=18.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_22_trace_ababac_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 手推示例 (2/2)", "手推 `s = \"ABABAC\"`：`i = 5..6` 与连续回跳", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 118, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_chip(s, 90, 187, 106, 44, "i = 5", tone="mint", size=18)
    add_array_strip(s, 224, 184, ["A", "B", "A", "B", "A"], cell_w=54, cell_h=50, gap=7, tones=["mint", "sky", "mint", "sky", "mint"], size=21)
    add_text(s, 548, 174, 440, 70, "接上 `j = 2`：`p[5] == p[3]` (`'A'` == `'A'`)\n`j++` → **`j = 3`**（`\"ABA\"` == `\"ABA\"`）", size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)
    add_chip(s, 1004, 186, 184, 46, "nx_{5} = 3", tone="mint", size=18.5)

    add_card(s, 64, 286, 1152, 198, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 306, 1090, "!", "`i = 6`（新字符 `'C'`）：展示 **`while (j && p[i] != p[j + 1]) j = nx[j];`** 连续回跳！", tone="pink", r=17, num_size=16.5, title_size=21)

    add_flow_node(s, 96, 366, 252, 92, "`j = 3`", "`'C' != p[4]('B')`", tone="white", title_size=20, sub_size=17)
    add_arrow(s, 354, 412, 396, 412, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_flow_node(s, 402, 366, 252, 92, "`j = nx[3] = 1`", "`'C' != p[2]('B')`", tone="amber", title_size=20, sub_size=17)
    add_arrow(s, 660, 412, 702, 412, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_flow_node(s, 708, 366, 252, 92, "`j = nx[1] = 0`", "`'C' != p[1]('A')`", tone="slate", title_size=20, sub_size=17)
    add_arrow(s, 966, 412, 1008, 412, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_flow_node(s, 1014, 366, 174, 92, "`nx_{6} = 0`", "跳到头停下", tone="pink", title_size=20, sub_size=17)

    add_card(s, 64, 504, 1152, 134, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 520, 260, 96, "最终 `nx[]` 结果表\n（`s = \"ABABAC\"`）：", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)
    add_array_strip(
        s, 390, 560, ["0", "0", "1", "2", "3", "0"],
        cell_w=108, cell_h=52, gap=14,
        indices=["i=1 (A)", "i=2 (B)", "i=3 (A)", "i=4 (B)", "i=5 (A)", "i=6 (C)"],
        tones=["slate", "slate", "sky", "mint", "violet", "pink"], size=22, index_size=16.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_23_why_jump_nx(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 正确性证明", "失配时，为什么 `j = nx[j]` 不会漏掉更长答案？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 286, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "几何图解：已知 `p[1..j] == p[i - j .. i - 1]`（蓝色长条完全相同）", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 先画垂直对齐虚线（精确贴合蓝条顶与绿条底）
    add_line(s, 224, 232, 224, 380, color=T.TONES["mint"]["strong"], width_px=2.0, dash=True)
    add_line(s, 378, 232, 378, 380, color=T.TONES["mint"]["strong"], width_px=2.0, dash=True)
    add_line(s, 902, 232, 902, 380, color=T.TONES["mint"]["strong"], width_px=2.0, dash=True)
    add_line(s, 1056, 232, 1056, 380, color=T.TONES["mint"]["strong"], width_px=2.0, dash=True)

    # 上方蓝色长条：前缀 1..j 与 后缀 i-j..i-1
    add_rect(s, 160, 232, 360, 54, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=2.0, radius=10)
    add_text(s, 160, 232, 360, 54, "`p[1 .. j]`", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 760, 232, 360, 54, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=2.0, radius=10)
    add_text(s, 760, 232, 360, 54, "`p[i-j .. i-1]`", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 中间相等标志
    add_text(s, 540, 232, 200, 54, "完全相等", size=20, color=T.PRIMARY, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 下方绿色小段 k = nx[j]
    add_rect(s, 224, 326, 154, 54, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(s, 224, 326, 154, 54, "前缀 `k`", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 902, 326, 154, 54, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(s, 902, 326, 154, 54, "后缀 `k`", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 392, 353, 888, 353, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_text(s, 490, 318, 300, 30, "传递性：四段绿色全部相等！", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 64, 468, 1152, 168, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_bullets(
        s, 96, 488, 1088, 134,
        [
            "我们要找 `p[1..i-1]` 的**次长**相等真前后缀长度 `k < j`。",
            "因为它被包在 **`p[1..j] == p[i-j..i-1]`** 里，所以 `k` 必然同时是 **`p[1..j]` 的真前后缀**！",
            "按定义，最大的那个合法 `k` **不多不少正好就是 `nx_{j}`**！所以逐次 `j = nx[j]` 绝对不漏解！",
        ],
        size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.28,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_24_amortized_proof(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 复杂度证明 (1/2)", "for 套 while 为什么仍是严格 O(n + m)？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 326, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 178, 500, 32, "势能 / 存折法：盯住变量 **`j`**！", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 94, 232, 500, 224,
        [
            "把 `j` 看作“**当前存款余额**”，初值 `j = 0`。",
            "每轮 `for` 循环，最多执行一次 `j++`。",
            "因此整个过程 **最多存入 `m` 块钱**！",
            "`j` 永远 **`>= 0`**（不能透支成负数）。",
        ],
        size=20, bullet_color=T.PRIMARY, space_after=14,
    )

    add_card(s, 656, 152, 560, 326, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 178, 500, 32, "每次 `while` 回跳至少花掉 1 块钱！", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 686, 232, 500, 224,
        [
            "因为真前后缀长度严格小于本身，",
            "所以 **`nx_{j} <= j - 1`** 恒成立！",
            "每进一次 `while`，`j` **严格至少 `-1`**。",
            "总共最多 **`<= m`** 次 `while` 回跳！",
        ],
        size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14,
    )

    add_callout(
        s, 64, 510, 1152, 126,
        "总账结算：建 `nx[]` 阶段最多 **`2m`** 步 = `O(m)`；匹配阶段 `i` 走 `n` 步、`j` 最多减 `n` 次 = `O(n)`！\n**合起来严格 `O(n + m)`，绝不会退化成 `O(n × m)`！**",
        tone="amber", size=20.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_25_amortized_chart(prs, pno):
    """KMP 势能摊还阶梯折线图：基于真实模式串 s = "ABABAC" 精确绘制."""
    s = add_blank_slide(prs)
    add_header(s, "05 · 复杂度证明 (2/2)", "以 \"ABABAC\" 为例：势能 j 的阶梯折线图", kicker_size=18, title_size=38)

    # 左侧主图卡片（64..880, 148..554）
    add_card(s, 64, 148, 816, 406, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 86, 158, 772, 28,
        "模式串 **`s = \"ABABAC\"`**（`m = 6`，`nx = [0, 0, 1, 2, 3, 0]`）的 `j` 势能轨迹",
        size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.0,
    )

    # 坐标系参数（留出上方标题与 chip 充裕净空）
    ox, y_base = 142, 438
    dy = 58  # 每 1 单位 j 对应 58 px -> j=0:438, j=1:380, j=2:322, j=3:264
    x_end = 846

    # 第 1 层（背景）：i = 6 连续回跳高亮区域 + 水平网格虚线
    add_rect(s, 574, 218, 250, 220, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.0, radius=10)
    add_chip(s, 586, 203, 226, 28, "i = 6：while 连续回跳", tone="pink", size=16)

    for jv in (1, 2, 3):
        gy = y_base - jv * dy
        add_line(s, ox, gy, x_end - 16, gy, color=T.LINE, width_px=1.3, dash=True)
        add_text(
            s, ox - 42, gy - 14, 32, 28, str(jv),
            size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT,
            valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
        )
    add_text(
        s, ox - 42, y_base - 14, 32, 28, "0",
        size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
    )

    # 坐标轴与轴标签
    add_arrow(s, ox, y_base, ox, 212, color=T.TEXT_SUB, width_px=2.2)
    add_arrow(s, ox, y_base, x_end, y_base, color=T.TEXT_SUB, width_px=2.2)
    add_text(s, ox - 20, 188, 42, 22, "`j`", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, x_end - 18, y_base + 12, 36, 24, "`t`", size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 精确关键点：i=1..5 -> x = 176, 266, 356, 446, 536；i=6 回跳阶梯 -> 596, 686, 776
    pts = [
        (176, y_base),           # 0: 初始 i=1, j=0
        (266, y_base),           # 1: i=2 ('B'), j=0
        (356, y_base - 1 * dy),  # 2: i=3 ('A'), j=1
        (446, y_base - 2 * dy),  # 3: i=4 ('B'), j=2
        (536, y_base - 3 * dy),  # 4: i=5 ('A'), j=3
        (596, y_base - 3 * dy),  # 5: 进入 i=6 ('C'), j=3 失配
        (596, y_base - 1 * dy),  # 6: while #1: j = nx[3] = 1 (-2)
        (686, y_base - 1 * dy),  # 7: j=1 仍失配 ('C' != 'B')
        (686, y_base),           # 8: while #2: j = nx[1] = 0 (-1)
        (776, y_base),           # 9: i=6 结束 ('C' != 'A'), nx[6]=0
    ]

    # X 轴刻度竖短线
    for tx in (176, 266, 356, 446, 536, 596, 686, 776):
        add_line(s, tx, y_base, tx, y_base + 6, color=T.TEXT_SUB, width_px=1.4)

    # 第 2 层（折线与阶梯段）
    c_mint = T.TONES["mint"]["strong"]
    c_pink = T.TONES["pink"]["strong"]
    c_slate = T.TONES["slate"]["strong"]

    add_line(s, *pts[0], *pts[1], color=c_slate, width_px=3.0)       # i=2: +0
    add_line(s, *pts[1], *pts[2], color=c_mint, width_px=3.4)        # i=3: +1 斜段
    add_line(s, *pts[2], *pts[3], color=c_mint, width_px=3.4)        # i=4: +1 斜段
    add_line(s, *pts[3], *pts[4], color=c_mint, width_px=3.4)        # i=5: +1 斜段
    add_line(s, *pts[4], *pts[5], color=c_slate, width_px=2.2, dash=True)  # 进入 i=6
    add_line(s, *pts[5], *pts[6], color=c_pink, width_px=3.6)        # while #1: -2 竖降
    add_line(s, *pts[6], *pts[7], color=c_pink, width_px=3.0)        # j=1 平台
    add_line(s, *pts[7], *pts[8], color=c_pink, width_px=3.6)        # while #2: -1 竖降
    add_line(s, *pts[8], *pts[9], color=c_slate, width_px=3.0)       # i=6 结束: +0

    # 第 3 层（顶点圆点）
    add_circle(s, *pts[0], 6.5, fill=T.WHITE, border=c_slate, border_w=2.4)
    add_circle(s, *pts[1], 6.5, fill=T.WHITE, border=c_slate, border_w=2.4)
    add_circle(s, *pts[2], 7.0, fill=T.TONES["mint"]["fill"], border=c_mint, border_w=2.6)
    add_circle(s, *pts[3], 7.0, fill=T.TONES["mint"]["fill"], border=c_mint, border_w=2.6)
    add_circle(s, *pts[4], 7.5, fill=T.TONES["mint"]["fill"], border=c_mint, border_w=2.8)
    add_circle(s, *pts[6], 7.0, fill=T.TONES["pink"]["fill"], border=c_pink, border_w=2.6)
    add_circle(s, *pts[8], 7.0, fill=T.TONES["pink"]["fill"], border=c_pink, border_w=2.6)
    add_circle(s, *pts[9], 6.5, fill=T.WHITE, border=c_slate, border_w=2.4)

    # 精确数值标注与语义胶囊（零压线、宽敞留白）
    add_text(s, 152, 410, 48, 22, "j=0", size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 204, 410, 42, 22, "+0", size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    _draw_edge_pill(s, 290, 388, "+1", tone="mint", w=42, h=24, size=16)
    _draw_edge_pill(s, 380, 330, "+1", tone="mint", w=42, h=24, size=16)
    _draw_edge_pill(s, 470, 272, "+1", tone="mint", w=42, h=24, size=16)
    _draw_edge_pill(s, 536, 232, "j=3", tone="mint", w=54, h=24, size=16)

    # 粉色下降阶梯精确标签（单行紧凑胶囊，绝不贴轴）
    _draw_edge_pill(s, 676, 322, "-2 (nx[3]=1)", tone="pink", w=140, h=28, size=16)
    _draw_edge_pill(s, 756, 408, "-1 (nx[1]=0)", tone="pink", w=132, h=26, size=16)

    # 底部 X 轴下标、字符与 nx[i] 对齐行
    add_text(s, 76, 448, 58, 24, "`i`", size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 76, 480, 58, 28, "`s[i]`", size=16, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 76, 514, 58, 26, "`nx[i]`", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    cols = [
        (176, "1", "A", "0", "slate"),
        (266, "2", "B", "0", "slate"),
        (356, "3", "A", "1", "mint"),
        (446, "4", "B", "2", "mint"),
        (536, "5", "A", "3", "mint"),
        (686, "6", "C", "0", "pink"),
    ]
    for cx, idx_s, ch_s, nx_s, tn_key in cols:
        add_text(s, cx - 26, 448, 52, 24, idx_s, size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        tn = T.TONES[tn_key]
        add_rect(s, cx - 20, 478, 40, 32, fill=tn["fill"], border=tn["strong"], border_w=1.5, radius=7)
        add_text(s, cx - 20, 478, 40, 32, ch_s, size=17, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx - 26, 514, 52, 26, nx_s, size=16.5, color=T.PRIMARY_DARK if tn_key == "mint" else tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 右侧图例与总账核验卡（898..1216, 148..554）
    add_card(s, 898, 148, 318, 406, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 922, 168, 276, "√", "图例与势能总账", tone="sky", r=17, num_size=16, title_size=21)

    # 图例色条
    legend_rows = [
        (228, c_mint, False, "`j++` 至多 `+1`（存款）"),
        (264, c_pink, False, "`j = nx[j]` 至少 `-1`"),
        (300, c_slate, False, "失配保持 `j = 0`（`+0`）"),
    ]
    for ly, lcol, is_d, ltxt in legend_rows:
        add_line(s, 924, ly + 12, 958, ly + 12, color=lcol, width_px=3.6, dash=is_d)
        add_text(s, 968, ly, 232, 24, ltxt, size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 总账子卡
    add_rect(s, 920, 344, 274, 134, fill=T.BG, border=T.CARD_BORDER, border_w=1.3, radius=12)
    add_text(s, 936, 356, 242, 26, "ABABAC 本例结算", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(
        s, 936, 386, 242, 82,
        "上升斜段：3 次（存 **`+3`**）\n"
        "下降阶梯：2 次（花 **`3`**）\n"
        "终点余额：**`j = 0 >= 0`**",
        size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )
    add_chip(s, 920, 494, 274, 40, "花销 ≤ 存款 ≤ m", tone="mint", size=17)

    # 底部严谨结论 Callout
    add_callout(
        s, 64, 572, 1152, 76,
        "势能证明：**总计 `while` 次数 `≤` 总计 `j` 下降量 `≤` 总计 `j` 上升量 `≤ m`**（建表），匹配阶段同理 **`≤ n`**！\n"
        "整个 KMP 双阶段总操作严格 **`O(n + m)`**，绝无可能退化成 `O(n × m)`！",
        tone="amber", size=19.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_25_build_vs_match(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 代码对称性", "惊人发现：建 `nx[]` 与主串匹配几乎一模一样！", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 156, 560,
        [
            "// 建表：p 自己匹配自己",
            "for (int i = 2, j = 0; i <= m; i++)",
            "{",
            "    while (j && p[i] != p[j + 1])",
            "        j = nx[j];",
            "    if (p[i] == p[j + 1])",
            "        j++;",
            "    nx[i] = j;",
            "}",
        ],
        title="build_next.cpp", hl_lines=[2, 4, 5, 6, 7, 8],
        size_px=17.5, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=16, h=322,
    )

    add_code_box(
        s, 656, 156, 560,
        [
            "// 匹配：主串 s 匹配模式串 p",
            "for (int i = 1, j = 0; i <= n; i++)",
            "{",
            "    while (j && s[i] != p[j + 1])",
            "        j = nx[j];",
            "    if (s[i] == p[j + 1])",
            "        j++;",
            "    if (j == m)",
            "        cout << i - m + 1 << '\\n', j = nx[j];",
            "}",
        ],
        title="kmp_match.cpp", hl_lines=[2, 4, 5, 6, 7, 8, 9],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, show_ln=False, title_size=16, h=322,
    )

    add_table(
        s, 64, 504, 1152, 144,
        headers=["差异点", "建表 `buildNext`", "匹配 `kmpMatch`"],
        rows=[
            ["起点与主串", "`i` 从 `2` 到 `m`，比 **`p[i]`**", "`i` 从 `1` 到 `n`，比 **`s[i]`**"],
            ["每轮收尾", "记录 **`nx[i] = j;`**", "若 `j == m` 输出起点并 **`j = nx[j];`**"],
        ],
        col_widths=[240, 446, 466],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint"],
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def _draw_char_cell(slide, x, y, w, h, ch, tone="sky", size=20):
    tn = T.TONES[tone]
    add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=9)
    add_text(
        slide, x, y, w, h, ch,
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


def slide_26_period(prs, pno):
    """最小循环节定理 T = n - nx[n]：前后缀错位平移重合双例证明矢量图."""
    s = add_blank_slide(prs)
    add_header(s, "05 · 循环节证明 (1/2)", "最小循环节 `T = n - nx_{n}`：错位平移重合证明", kicker_size=18, title_size=36)

    cell_w, cell_h, gap = 52, 40, 12
    pitch = cell_w + gap  # 64
    x0 = 216  # 8 列范围：216..716

    # ================= 上半卡："ababab" (n=6, nx[6]=4, T=2, 整除) =================
    add_card(s, 64, 146, 1152, 244, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_chip(s, 86, 158, 198, 30, "整除：n % T == 0", tone="mint", size=16)
    add_text(
        s, 298, 158, 896, 30,
        "`\"ababab\"`（`n = 6, nx_{6} = 4, T = 6 - 4 = 2`）：错位 2 格，重叠 4 格逐位相等！",
        size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    # 重叠背景底板（列 2..5，Z 序底层）
    ov_x = x0 + 2 * pitch - 6
    ov_w = 4 * pitch - gap + 12
    add_rect(s, ov_x, 220, ov_w, 130, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)

    # 4 条彩色竖线连接重叠 4 格逐位相等（Z 序位于方格下方）
    chars_1 = ["a", "b", "a", "b", "a", "b"]
    tones_1 = ["sky", "mint", "sky", "mint", "sky", "mint"]
    colors_1 = [T.TONES[t]["strong"] for t in tones_1]
    for k in range(2, 6):
        cx = x0 + k * pitch + cell_w / 2
        add_line(s, cx, 264, cx, 306, color=colors_1[k], width_px=3.0)
        _draw_edge_pill(s, cx, 285, "=", tone=tones_1[k], w=24, h=20, size=16)

    # 左侧行标签
    add_text(s, 84, 224, 118, cell_h, "原串 `s`:", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 84, 306, 118, cell_h, "右移 2 格:", size=17, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 上行 s[1..6]（col 0..5）+ 上方下标
    for idx, ch in enumerate(chars_1):
        cx = x0 + idx * pitch
        add_text(s, cx, 198, cell_w, 20, str(idx + 1), size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        _draw_char_cell(s, cx, 224, cell_w, cell_h, ch, tone=tones_1[idx], size=20)

    # 下行 s[1..6] 错位 T=2（col 2..7）+ 下方下标
    for idx, ch in enumerate(chars_1):
        cx = x0 + (idx + 2) * pitch
        _draw_char_cell(s, cx, 306, cell_w, cell_h, ch, tone=tones_1[idx], size=20)
        add_text(s, cx, 352, cell_w, 22, str(idx + 1), size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 平移箭头 T=2
    add_text(s, x0, 294, 120, 24, "平移 `T = 2`", size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_arrow(s, x0 + 2, 326, x0 + 2 * pitch - 10, 326, color=T.TONES["violet"]["strong"], width_px=2.4)

    # 右侧结论子卡
    add_rect(s, 756, 202, 438, 170, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=12)
    add_bullets(
        s, 774, 216, 404, 146,
        [
            "4 格重合一眼推出：**`s[i] = s[i - 2]`**",
            "蓝组：`s[1] = s[3] = s[5] = 'a'`",
            "绿组：`s[2] = s[4] = s[6] = 'b'`",
            "`6 % 2 == 0` → `\"ab\"` **完整重复 3 次**！",
        ],
        size=17.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.22,
    )

    # ================= 下半卡："abcab" (n=5, nx[5]=2, T=3, 不整除) =================
    add_card(s, 64, 406, 1152, 244, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_chip(s, 86, 418, 198, 30, "不整除：n % T ≠ 0", tone="amber", size=16)
    add_text(
        s, 298, 418, 896, 30,
        "`\"abcab\"`（`n = 5, nx_{5} = 2, T = 5 - 2 = 3`）：不能整除，仍为循环前缀 **`abc | ab`**！",
        size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    # 重叠背景底板（列 3..4，Z 序底层）
    ov_x2 = x0 + 3 * pitch - 6
    ov_w2 = 2 * pitch - gap + 12
    add_rect(s, ov_x2, 480, ov_w2, 130, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.2, radius=10)

    # 2 条彩色竖线连接重叠 2 格逐位相等
    chars_2 = ["a", "b", "c", "a", "b"]
    tones_2 = ["sky", "mint", "amber", "sky", "mint"]
    colors_2 = [T.TONES[t]["strong"] for t in tones_2]
    for k in range(3, 5):
        cx = x0 + k * pitch + cell_w / 2
        add_line(s, cx, 524, cx, 566, color=colors_2[k], width_px=3.0)
        _draw_edge_pill(s, cx, 545, "=", tone=tones_2[k], w=24, h=20, size=16)

    # 周期切分虚线（abc | ab 在上行 col 2 和 col 3 之间）
    div_x = x0 + 3 * pitch - gap / 2
    add_line(s, div_x, 458, div_x, 522, color=T.TONES["amber"]["strong"], width_px=1.8, dash=True)

    # 左侧行标签
    add_text(s, 84, 484, 118, cell_h, "原串 `s`:", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 84, 566, 118, cell_h, "右移 3 格:", size=17, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 上行 s[1..5]（col 0..4）+ 上方下标
    for idx, ch in enumerate(chars_2):
        cx = x0 + idx * pitch
        add_text(s, cx, 458, cell_w, 20, str(idx + 1), size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        _draw_char_cell(s, cx, 484, cell_w, cell_h, ch, tone=tones_2[idx], size=20)

    # 下行 s[1..5] 错位 T=3（col 3..7）+ 下方下标
    for idx, ch in enumerate(chars_2):
        cx = x0 + (idx + 3) * pitch
        _draw_char_cell(s, cx, 566, cell_w, cell_h, ch, tone=tones_2[idx], size=20)
        add_text(s, cx, 612, cell_w, 22, str(idx + 1), size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 平移箭头 T=3
    add_text(s, x0, 554, 180, 24, "平移 `T = 3`", size=16, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_arrow(s, x0 + 2, 586, x0 + 3 * pitch - 10, 586, color=T.TONES["amber"]["strong"], width_px=2.4)

    # 右侧结论子卡
    add_rect(s, 756, 462, 438, 170, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.3, radius=12)
    add_bullets(
        s, 774, 476, 404, 146,
        [
            "2 格重合推出：**`s[i] = s[i - 3]`**",
            "`s[1] = s[4] = 'a'`，`s[2] = s[5] = 'b'`",
            "虽 `5 % 3 = 2 ≠ 0`，末尾未满一轮，",
            "仍为周期 3 前缀 **`abc | ab`**（补 `c` 即整周期）",
        ],
        size=17.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.22,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_27_period_summary(prs, pno):
    """最小循环节定理归纳：一般推导链与三类高频考法."""
    s = add_blank_slide(prs)
    add_header(s, "05 · 循环节证明 (2/2)", "掌握 `T = n - nx_{n}`：三类周期问题一网打尽", kicker_size=18, title_size=38)

    # 顶部定理与一般性示意图
    add_card(s, 64, 150, 1152, 138, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(
        s, 96, 172, 606, 94,
        "**通用定理**：对任意非空串 `s`，令 **`T = n - nx_{n}`**。\n"
        "错位重合确保 **`s[i] = s[i - T]`**（`i = T + 1..n`）恒成立！\n"
        "`s[1..T]` 像印章一样不断往后复制，直到填满长度 `n`。",
        size=18.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    # 右侧“印章复制”三块流程图
    add_arrow(s, 846, 219, 874, 219, color=T.TONES["violet"]["strong"], width_px=2.4)
    add_arrow(s, 1018, 219, 1046, 219, color=T.TONES["amber"]["strong"], width_px=2.4)
    add_flow_node(s, 718, 184, 126, 70, "`s[1..T]`", "基准周期块", tone="sky", title_size=18, sub_size=16)
    add_flow_node(s, 878, 184, 138, 70, "`s[1..T]`", "完整复制", tone="mint", title_size=18, sub_size=16)
    add_flow_node(s, 1050, 184, 138, 70, "`s[1..r]`", "尾前缀 r=n%T", tone="amber", title_size=18, sub_size=16)

    # 中部三张考法卡片
    cards = [
        ("1", "整周期判定", "mint", [
            "满足 **`n % T == 0`**。",
            "若要求**至少重复 2 次**，",
            "务必再加 **`nx_{n} > 0`**。",
            "重复次数：`n / T`。",
        ]),
        ("2", "最短循环前缀", "sky", [
            "代表：**洛谷 P4391**。",
            "无论能否整除，",
            "直接输出 **`T = n - nx_{n}`**！",
            "尾段只是 `s[1..T]` 截断。",
        ]),
        ("3", "最少补全成整周期", "amber", [
            "要求补字符后重复 ≥ 2 次。",
            "若 `nx_{n} == 0`：补 **`n`** 个。",
            "否则若 `n % T == 0`：补 **`0`**。",
            "否则补 **`T - n % T`** 个。",
        ]),
    ]
    for i, (num, title, tone, items) in enumerate(cards):
        cx = 64 + i * 392
        add_card(s, cx, 312, 368, 240, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, cx + 22, 332, 324, num, title, tone=tone, r=18, num_size=16.5, title_size=21.5)
        add_bullets(
            s, cx + 24, 386, 320, 154, items,
            size=18.5, bullet_color=T.TONES[tone]["strong"], space_after=10, line_spacing=1.28,
        )

    add_callout(
        s, 64, 574, 1152, 72,
        "易错核验：`\"abcd\"` 有 `nx_{4} = 0` → `T = 4` 且 `4 % 4 == 0`（只有 1 份，**不算**重复 ≥ 2 次的周期串）！\n"
        "`\"abcab\"` 有 `nx_{5} = 2, T = 3, 5 % 3 = 2` → 补 `3 - 2 = 1` 个 `'c'` 即变整周期 `\"abcabc\"`！",
        tone="pink", size=18.5,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_27_p3375_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 转化", "洛谷 P3375：【模板】KMP", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 232, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 178, 1088, 30, "官方样例：`s = \"ABABABC\"`，`p = \"ABA\"`（`n, m ≤ 10^{6}`）", size=21.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 250, ["A", "B", "A", "B", "A", "B", "C"],
        cell_w=92, cell_h=54, gap=12,
        indices=["1", "2", "3", "4", "5", "6", "7"],
        tones=["mint", "mint", "amber", "mint", "mint", "slate", "slate"], size=24,
        center_in=(64, 1152), index_size=17,
    )
    add_text(s, 96, 326, 1088, 42, "要求：① 输出所有匹配起点（1-indexed，允许重叠）；② 输出 `nx[1..m]`。本例输出 **`1`、`3`、`0 0 1`**。", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 418, 560, 214, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 444, 500, 32, "1-indexed 垫空格神技", size=22, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 94, 490, 500, 124,
        [
            "写 **`s = \" \" + s; p = \" \" + p;`**。",
            "下标从 `1` 到 `n` / `m`，起点直接是 `i - m + 1`。",
        ],
        size=19.5, bullet_color=T.PRIMARY, space_after=12,
    )

    add_card(s, 656, 418, 560, 214, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 686, 444, 500, 32, "重叠匹配秘诀：`j = nx[j]`", size=22, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(
        s, 686, 490, 500, 124,
        [
            "命中后**绝不能写 `j = 0`**！",
            "写 `j = nx[3] = 1` 保留尾部 `'A'`，才能接上位置 3！",
        ],
        size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_28_p3375_trace(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · 样例逐位追踪", "手推匹配全过程：`s = \"ABABABC\"`, `p = \"ABA\"`", kicker_size=18, title_size=38)

    add_text(s, 64, 146, 1152, 30, "已知 `p = \"ABA\"` 的 **`nx = [0, 0, 1]`**，下面一步步跟踪 `i = 1..7` 与指针 `j`：", size=20.5, color=T.TEXT, bold=True)

    # 两排卡片展示 7 步追踪（彻底避免大表超过 5 行）
    row1 = [
        ("i=1 ('A')", "`j=0`→`p[1]='A'`", "匹配，`j = 1`", "sky"),
        ("i=2 ('B')", "`j=1`→`p[2]='B'`", "匹配，`j = 2`", "sky"),
        ("i=3 ('A')", "`j=2`→`p[3]='A'`", "命中 pos **1**！\n`j = nx[3] = 1`", "mint"),
        ("i=4 ('B')", "`j=1`→`p[2]='B'`", "匹配，`j = 2`", "sky"),
    ]
    for idx, (head, cmp_txt, res_txt, tone) in enumerate(row1):
        x = 64 + idx * 294
        add_card(s, x, 198, 270, 162, tone=tone, radius=14, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 16, 214, 238, 30, head, size=20, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 14, 250, 242, 34, cmp_txt, size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 14, 290, 242, 58, res_txt, size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
        if idx < 3:
            add_arrow(s, x + 274, 279, x + 290, 279, color=T.PRIMARY, width_px=2.2)

    row2 = [
        ("i=5 ('A')", "`j=2`→`p[3]='A'`", "命中 pos **3**！\n`j = nx[3] = 1`", "mint"),
        ("i=6 ('B')", "`j=1`→`p[2]='B'`", "匹配，`j = 2`", "sky"),
        ("i=7 ('C')", "失配连跳 `2→0`", "仍不等，`j = 0`\n扫描结束！", "pink"),
    ]
    for idx, (head, cmp_txt, res_txt, tone) in enumerate(row2):
        x = 128 + idx * 356
        add_card(s, x, 396, 312, 162, tone=tone, radius=14, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 16, 412, 280, 30, head, size=20, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + 14, 448, 284, 34, cmp_txt, size=17.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 14, 488, 284, 58, res_txt, size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
        if idx < 2:
            add_arrow(s, x + 318, 477, x + 350, 477, color=T.PRIMARY, width_px=2.2)

    add_callout(s, 64, 586, 1152, 60, "输出汇总：匹配位置 **`1`**、`3`（各占一行）  |  前缀数组 **`0 0 1`**（结尾无多余空格）", tone="mint", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_29_p3375_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (1/3)", "P3375 完整代码：快读与 1-indexed 预处理", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3375_CODE[:13],
        title="p3375.cpp (1/3 · 准备)", hl_lines=[2, 4, 7, 8, 12, 13],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, title_size=16, h=424,
    )
    _add_dual_cards(
        s, 770, 152, 446, 424, 20,
        ("1", "`Maxn = 1000000`", [
            "开全局 `nx[Maxn + 5]`，",
            "自动清零且不爆栈。",
        ], "sky"),
        ("2", "先存 `n, m` 再垫空格", [
            "第 11 行先记原长度，",
            "第 12–13 行前面拼 `\" \"`。",
        ], "amber"),
    )
    add_callout(s, 64, 594, 1152, 54, "千万别先把 `s = \" \" + s` 再算 `s.size()`，否则长度会多出 1！", tone="pink", size=19.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_30_p3375_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (2/3)", "P3375 完整代码：构建 `nx[]` 数组", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 680, P3375_CODE[13:21],
        title="p3375.cpp (2/3 · nx表)", hl_lines=[1, 3, 4, 5, 6, 7],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=12, start_ln=14, title_size=16, h=308,
    )
    _add_dual_cards(
        s, 770, 154, 446, 308, 18,
        ("1", "`i` 必须从 `2` 开始", [
            "`nx[1]` 定义恒为 `0`，",
            "从 `1` 开始会自己匹配自己！",
        ], "pink"),
        ("2", "`while` 判 `j && ...`", [
            "`j == 0` 时停下，防止",
            "死循环反复跳 `nx[0] = 0`。",
        ], "mint"),
    )
    add_callout(s, 64, 498, 1152, 128, "第 18–19 行是 `if` 不是 `while`：退回后只需判断新位置能否接上 `p[i]`，\n接上则 `j++`，否则 `j` 保持 `0` —— 最后直接写 **`nx[i] = j;`**！", tone="sky", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_31_p3375_code_3(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码 (3/3)", "P3375 完整代码：主串匹配与输出", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 680, P3375_CODE[21:],
        title="p3375.cpp (3/3 · 匹配)", hl_lines=[3, 4, 7, 9, 10, 14],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=22, title_size=16, h=484,
    )
    _add_dual_cards(
        s, 770, 148, 446, 484, 22,
        ("1", "命中后必写 `j = nx[j]`", [
            "第 30 行输出 `i - m + 1`。",
            "第 31 行不退回的话，",
            "下次 `p[j+1]` 直接越界，",
            "写 `j=0` 又会漏重叠匹配！",
        ], "pink"),
        ("2", "行末格式与时间", [
            "第 35 行用三目运算符，",
            "最后一个数后输出 `'\\n'`。",
            "总复杂度 **`O(n + m)`**，",
            "`10^{6}` 规模轻松 AC！",
        ], "mint"),
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# Slide 34–47：Trie 字典树
# =====================================================================
def slide_32_trie_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · Trie 字典树", "字典树直觉：把公共前缀合并成一棵树", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 560, 344, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 182, 500, 32, "普通列表：重复存了很多遍前缀", size=22, color=T.TONES["pink"]["text"], bold=True)
    add_array_strip(s, 94, 244, ["cat", "car", "card", "dog"], cell_w=112, cell_h=54, gap=14, tones=["slate", "slate", "slate", "slate"], size=21)
    add_bullets(
        s, 94, 328, 500, 148,
        [
            "`\"ca\"` 重复存了 3 次，`\"car\"` 重复 2 次。",
            "查“有几个串以 `ca` 开头”，得把全表扫一遍！",
        ],
        size=20, bullet_color=T.TONES["pink"]["strong"], space_after=14,
    )

    add_card(s, 656, 156, 560, 344, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 182, 500, 32, "Trie 树：公共前缀只存一条路径！", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 686, 236, 500, 238,
        [
            "**根节点永远是 `0`**，表示空串。",
            "**每条边**代表一个字符，**每个点**代表一个前缀。",
            "沿字符走一步就能查到对应分支。",
            "查询只和 **`|S|`** 有关，与总串数 `n` 无关！",
        ],
        size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.32,
    )

    add_callout(s, 64, 532, 1152, 108, "典型应用：**海量词典查前缀 / 词频**、字符串去重、敏感词过滤、以及竞赛进阶 **`01-Trie` 求最大异或对**！", tone="violet", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_33_trie_build_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 矢量建树图解 (1/2)", "逐字符建树：插入 `\"cat\"` 与 `\"car\"`", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 668, 480, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 90, 174, 616, 30, "插入 `\"cat\"` 后再插 `\"car\"`（共享 `c → a`）", size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画连线（Z-order：线在底层）
    add_line(s, 398, 250, 398, 354, color=T.PRIMARY, width_px=2.8)
    add_line(s, 398, 354, 398, 458, color=T.PRIMARY, width_px=2.8)
    add_line(s, 398, 458, 276, 566, color=T.PRIMARY, width_px=2.8)
    add_line(s, 398, 458, 520, 566, color=T.TONES["mint"]["strong"], width_px=2.8)

    # 边标签（白底圆角小牌）
    _draw_edge_pill(s, 366, 302, "c", "sky")
    _draw_edge_pill(s, 366, 406, "a", "sky")
    _draw_edge_pill(s, 322, 504, "t", "sky")
    _draw_edge_pill(s, 474, 504, "r", "mint")

    # 节点（覆盖连线端点）
    _draw_node(s, 398, 250, 28, "0", tone="slate", size=20)
    _draw_node(s, 398, 354, 28, "1", tone="sky", size=20)
    _draw_node(s, 398, 458, 28, "2", tone="sky", size=20)
    _draw_node(s, 276, 566, 28, "3", tone="violet", size=20)
    _draw_node(s, 520, 566, 28, "4", tone="mint", size=20)

    # 节点右侧 pass/cnt 注记
    add_text(s, 434, 338, 170, 32, "`p=2, c=0`", size=17, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 434, 442, 170, 32, "`p=2, c=0`", size=17, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 114, 550, 128, 32, "`p=1, c=1`", size=17, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 556, 550, 146, 32, "`p=1, c=1`", size=17, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 758, 152, 458, 480, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 788, 180, 398, 32, "一步步看新建与复用", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 788, 236, 398, 360,
        [
            "第 1 步：插入 **`\"cat\"`**\n新建 `1 → 2 → 3` 三个节点，\n沿途 `pass` 都变成 `1`。",
            "第 2 步：插入 **`\"car\"`**\n边 `'c'`、`'a'` **已存在！**直接走，`1`、`2` 的 `pass` 升为 **`2`**。",
            "走到 `'r'` 没路了，才新建 **`4`**！",
            "图例：`p` = `pass[u]`，`c` = `cnt[u]`。",
        ],
        size=19.5, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.32,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_34_trie_build_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 矢量建树图解 (2/2)", "继续插入 `\"card\"` 与 `\"dog\"` 完成整棵树", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 740, 480, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 174, 688, 28, "四词完整 Trie（`\"cat\"`, `\"car\"`, `\"card\"`, `\"dog\"`）", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画边
    add_line(s, 434, 240, 270, 326, color=T.PRIMARY, width_px=2.6)
    add_line(s, 434, 240, 610, 326, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_line(s, 270, 326, 270, 416, color=T.PRIMARY, width_px=2.6)
    add_line(s, 270, 416, 170, 506, color=T.PRIMARY, width_px=2.6)
    add_line(s, 270, 416, 370, 506, color=T.PRIMARY, width_px=2.6)
    add_line(s, 370, 506, 370, 588, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_line(s, 610, 326, 610, 416, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_line(s, 610, 416, 610, 506, color=T.TONES["amber"]["strong"], width_px=2.6)

    # 边标签
    _draw_edge_pill(s, 336, 272, "c", "sky")
    _draw_edge_pill(s, 536, 272, "d", "amber")
    _draw_edge_pill(s, 236, 370, "a", "sky")
    _draw_edge_pill(s, 198, 452, "t", "sky")
    _draw_edge_pill(s, 342, 452, "r", "sky")
    _draw_edge_pill(s, 336, 548, "d", "violet")
    _draw_edge_pill(s, 576, 370, "o", "amber")
    _draw_edge_pill(s, 576, 462, "g", "amber")

    # 节点
    _draw_node(s, 434, 240, 26, "0", tone="slate", size=19)
    _draw_node(s, 270, 326, 26, "1", tone="sky", size=19)
    _draw_node(s, 270, 416, 26, "2", tone="sky", size=19)
    _draw_node(s, 170, 506, 26, "3", tone="mint", size=19)
    _draw_node(s, 370, 506, 26, "4", tone="mint", size=19)
    _draw_node(s, 370, 588, 26, "5", tone="violet", size=19)
    _draw_node(s, 610, 326, 26, "6", tone="amber", size=19)
    _draw_node(s, 610, 416, 26, "7", tone="amber", size=19)
    _draw_node(s, 610, 506, 26, "8", tone="mint", size=19)

    # 标注 pass/cnt
    add_text(s, 130, 310, 108, 32, "`p=3`", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 130, 400, 108, 32, "`p=3`", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 72, 540, 196, 32, "`cat: p=1, c=1`", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 406, 490, 166, 32, "`car: p=2, c=1`", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 406, 572, 174, 32, "`card: p=1, c=1`", size=16.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 646, 310, 100, 32, "`p=1`", size=16.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 646, 400, 100, 32, "`p=1`", size=16.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 644, 490, 152, 32, "`dog: p=1, c=1`", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 830, 152, 386, 480, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 858, 180, 330, 32, "查询直接读节点数值", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 858, 236, 330, 360,
        [
            "前缀 `\"ca\"` 出现几次？\n走到节点 2 → **`pass[2] = 3`**。",
            "前缀 `\"car\"` 出现几次？\n走到节点 4 → **`pass[4] = 2`**。",
            "单词 `\"car\"` 出现几次？\n走到节点 4 → **`cnt[4] = 1`**。",
            "单词 `\"ca\"` 出现几次？\n节点 2 的 **`cnt[2] = 0`**！",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=16, line_spacing=1.32,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_35_trie_array(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 静态数组实现", "用二维数组 `ch[u][c]` 模拟 Trie 树", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 560, 290, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 178, 500, 32, "四个核心全局变量", size=22, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 94, 228, 500, 198,
        [
            "**`ch[u][c]`**：节点 `u` 走字符 `c` 到达的编号。",
            "**`pass[u]`**：有多少字符串**经过**节点 `u`。",
            "**`cnt[u]`**：有多少字符串在节点 `u` **结束**。",
            "**`tot`**：当前已分配的最大节点编号。",
        ],
        size=19.5, bullet_color=T.PRIMARY, space_after=14,
    )

    add_card(s, 656, 152, 560, 290, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 686, 176, 500, 30, "上页 4 词 Trie 的 `ch[u][c]` 局部快照", size=21, color=T.TONES["violet"]["text"], bold=True)
    add_table(
        s, 684, 220, 504, 198,
        headers=["节点 `u`", "`a`", "`c`", "`d`", "`o`", "`r`", "`t`"],
        rows=[
            ["0 (根)", "0", "**1**", "**6**", "0", "0", "0"],
            ["1 (`c`)", "**2**", "0", "0", "0", "0", "0"],
            ["2 (`ca`)", "0", "0", "0", "0", "**4**", "**3**"],
            ["4 (`car`)", "0", "0", "**5**", "0", "0", "0"],
        ],
        col_widths=[126, 63, 63, 63, 63, 63, 63],
        header_size=17.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER] * 7,
        row_tones=["sky", None, "mint", "violet"],
    )

    add_callout(s, 64, 476, 1152, 154, "为什么竞赛里**优先用静态数组**而不是 `struct Node*` 指针建树？\n① 无需反复 `new / delete`，速度通常快 **3~5 倍**；  ② 零内存泄漏风险；  ③ 多组数据直接按 **`0..tot`** 快速清零！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_36_trie_space(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 空间估算", "Trie 数组开多大？先算清节点数与内存！", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 118, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(
        s, 96, 168, 1088, 86,
        "**最坏节点数 = 所有插入字符串长度之和 `总长 |S|`**（当所有串完全没有公共前缀时，每字符新建 1 点）。\n因此第一维必须开 **`Maxn = 总长 |S| + 5`**，**绝不能只开字符串个数 `n`！**",
        size=20.5, color=T.TONES["amber"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_table(
        s, 64, 304, 1152, 240,
        headers=["字符集类型", "分支数", "典型 `Maxn`", "估算内存（`int` = 4B）"],
        rows=[
            ["仅小写字母 `'a'..'z'`", "26", "`10^{5}`", "约 `10.4 MB`（极宽松）"],
            ["大小写 + 数字（P8306）", "62", "`3 × 10^{6}`", "约 `744 MB`（限 `1 GB`）"],
            ["二进制 `0/1`（01-Trie）", "2", "`3 × 10^{6}`", "约 `24 MB`（极省空间）"],
        ],
        col_widths=[340, 140, 220, 452],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "pink", "sky"],
    )

    add_callout(s, 64, 574, 1152, 70, "省内存提示：题目只含小写字母时，一定开 **`[26]`** 别盲目开 `[62]`，省一半以上空间！", tone="sky", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_37_trie_charset(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 字符集映射", "把 62 种字符映射到连续下标 `0..61`", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 560, 286,
        headers=["字符区间", "映射表达式", "下标范围"],
        rows=[
            ["`'a' ~ 'z'`", "`c - 'a'`", "`0 ~ 25`"],
            ["`'A' ~ 'Z'`", "`c - 'A' + 26`", "`26 ~ 51`"],
            ["`'0' ~ '9'`", "`c - '0' + 52`", "`52 ~ 61`"],
        ],
        col_widths=[160, 230, 170],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "amber"],
    )

    add_code_box(
        s, 656, 158, 560, P8306_CODE[4:12],
        title="getId.cpp", hl_lines=[4, 6, 7],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=16, h=286,
    )

    add_callout(s, 64, 488, 1152, 134, "易错检查：如果 `'A'..'Z'` 写成 `c - 'A' + 25` 就会和 `'z'`（`25`）**撞号**！\n验证边界最快办法：代入 `c = 'z' → 25`，`c = 'A' → 26`，`c = 'Z' → 51`，`c = '0' → 52`，`c = '9' → 61`！", tone="pink", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_38_trie_ops(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · Trie 核心操作", "插入 `insertStr` 与查询 `queryStr` 对比", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 560,
        [
            "int u = 0; // 从根出发",
            "for (char x : s)",
            "{",
            "    int c = getId(x);",
            "    if (!ch[u][c])",
            "        ch[u][c] = ++tot;",
            "    u = ch[u][c];",
            "    pass[u]++; // 沿途经过 +1",
            "}",
            "cnt[u]++; // 完整词结尾 +1",
        ],
        title="insertStr.cpp", hl_lines=[5, 6, 8, 10],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, show_ln=False, title_size=16, h=340,
    )

    add_code_box(
        s, 656, 154, 560,
        [
            "int u = 0; // 从根出发",
            "for (char x : s)",
            "{",
            "    int c = getId(x);",
            "    if (!ch[u][c])",
            "        return 0; // 断路即返回",
            "    u = ch[u][c];",
            "}",
            "return pass[u]; // 或 cnt[u]",
        ],
        title="queryStr.cpp", hl_lines=[5, 6, 9],
        size_px=18.0, line_h_px=29.5, head_h=36, pad_y=12, show_ln=False, title_size=16, h=340,
    )

    add_callout(s, 64, 526, 1152, 108, "核心铁律：**插入时没路就建新点，查询时没路直接 `return 0`！**\n查询过程绝不能修改 `ch[][]` 或 `tot`，否则会把不存在的垃圾路径塞进树里！", tone="violet", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_39_pass_vs_cnt(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 细节辨析", "`pass[u]` vs `cnt[u]`：两类查询千万别混用！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 270, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 178, 504, "1", "`pass[u]`：前缀出现次数", tone="sky", r=18, num_size=17, title_size=23)
    add_bullets(
        s, 92, 232, 504, 174,
        [
            "更新时机：**每走一步**都 `pass[u]++`。",
            "对应问法：有多少串以 `s` **为前缀**？",
            "代表题：**洛谷 P8306【模板】字典树**。",
        ],
        size=19.5, bullet_color=T.PRIMARY, space_after=14,
    )

    add_card(s, 656, 154, 560, 270, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 178, 504, "2", "`cnt[u]`：完整单词次数", tone="mint", r=18, num_size=17, title_size=23)
    add_bullets(
        s, 684, 232, 504, 174,
        [
            "更新时机：**循环结束**才 `cnt[u]++`。",
            "对应问法：完整单词 `s` **出现几次**？",
            "代表题：**洛谷 P2580 错误的点名开始了**。",
        ],
        size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=14,
    )

    add_table(
        s, 64, 456, 1152, 182,
        headers=["词典 `{\"cat\", \"car\", \"card\"}`", "查询 `\"ca\"`", "查询 `\"car\"`", "查询 `\"card\"`"],
        rows=[
            ["`pass[u]`（前缀计数）", "**3**", "**2**", "**1**"],
            ["`cnt[u]`（完整词计数）", "**0**", "**1**", "**1**"],
        ],
        col_widths=[432, 240, 240, 240],
        header_size=19, cell_size=19.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint"],
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_40_p8306_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 转化", "洛谷 P8306：【模板】字典树（多测防 TLE）", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 180, 500, 32, "题目要求（总长 `|S| ≤ 3 × 10^{6}`）", size=22, color=T.TEXT, bold=True)
    add_bullets(
        s, 94, 230, 500, 198,
        [
            "`T` 组测试数据，每组给 `n` 个模式串与 `q` 次询问。",
            "字符包含大小写字母和数字（共 **62** 种）。",
            "每次问：多少个模式串以询问串为**前缀**？",
        ],
        size=20, space_after=14,
    )

    add_card(s, 656, 154, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 686, 180, 500, 32, "最致命 TLE 陷阱：整表 `memset`！", size=22, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(
        s, 686, 230, 500, 198,
        [
            "`ch[3×10^{6}][62]` 总体积高达 **744 MB**！",
            "`memset(ch, 0, sizeof(ch))` 一次几十毫秒。",
            "`T = 10^{5}` 组直接炸成 **TLE（超时）**！",
        ],
        size=20, bullet_color=T.TONES["pink"]["strong"], space_after=14,
    )

    add_callout(s, 64, 482, 1152, 146, "**AC 黄金法则**：每组数据结束时，**只清空本次实际用到的 `0..tot` 号节点**，再把 `tot = 0`！\n所有组 `tot` 总和不超过总长 `|S| = 3 × 10^{6}`，总清空耗时压回线性 **`O(总长 |S| × 62)`**！", tone="mint", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_41_p8306_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码 (1/5)", "P8306 完整代码：数组定义与 `getId`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P8306_CODE[:12],
        title="p8306.cpp (1/5 · 定义)", hl_lines=[2, 4, 8, 10, 11],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, title_size=16, h=402,
    )
    _add_dual_cards(
        s, 770, 152, 446, 402, 18,
        ("1", "只需要 `pass[]`", [
            "本题只问前缀次数，",
            "无需额外开 `cnt[]` 数组，",
            "省下 12 MB 内存。",
        ], "sky"),
        ("2", "三段 `if` 无漏字符", [
            "小写 `0..25`、大写 `26..51`、",
            "数字 `52..61`，正好 62 种。",
        ], "mint"),
    )
    add_callout(s, 64, 578, 1152, 64, "空间核验：`3000005 × 62 × 4 B` 约 `744 MB`（P8306 内存上限 `1 GB`，稳稳够用！）", tone="sky", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_42_p8306_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码 (2/5)", "P8306 完整代码：`insertStr` 插入", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P8306_CODE[12:24],
        title="p8306.cpp (2/5 · 插入)", hl_lines=[7, 8, 9, 10],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=13, title_size=16, h=402,
    )
    _add_dual_cards(
        s, 770, 152, 446, 402, 18,
        ("1", "先建边再走下去", [
            "若 `ch[u][c] == 0`，",
            "分配新编号 `++tot`。",
            "随后 `u = ch[u][c]` 下移。",
        ], "sky"),
        ("2", "沿途 `pass[u]++`", [
            "每个经过节点代表一个前缀，",
            "每插入一串就在该点 `+1`。",
        ], "mint"),
    )
    add_callout(s, 64, 578, 1152, 64, "小细节：`tot` 从 `0` 起用 **`++tot`**（前置加一），保证根节点 `0` 绝不会被重复分配！", tone="amber", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_43_p8306_code_3(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码 (3/5)", "P8306 完整代码：`queryStr` 查询", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P8306_CODE[24:36],
        title="p8306.cpp (3/5 · 查询)", hl_lines=[7, 8, 11],
        size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, start_ln=25, title_size=16, h=402,
    )
    _add_dual_cards(
        s, 770, 152, 446, 402, 18,
        ("1", "断路立刻 `return 0`", [
            "没有对应转移边说明",
            "没有任何串带此前缀，",
            "绝不能在这里新建节点！",
        ], "pink"),
        ("2", "循环完直接返 `pass[u]`", [
            "能顺利走完询问串 `s`，",
            "说明路径存在，直接读答案。",
        ], "mint"),
    )
    add_callout(s, 64, 578, 1152, 64, "单次查询只遍历 `s` 的每个字符一次，时间复杂度严格 **`O(|s|)`**！", tone="mint", size=20)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_44_p8306_code_4(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码 (4/5)", "P8306 完整代码：`solve` 读入与问答", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 680, P8306_CODE[36:51],
        title="p8306.cpp (4/5 · 问答)", hl_lines=[9, 14],
        size_px=17.8, line_h_px=27.0, head_h=36, pad_y=12, start_ln=37, title_size=16, h=465,
    )
    _add_dual_cards(
        s, 770, 148, 446, 465, 22,
        ("1", "先插完再查完", [
            "每组先读取 `n` 个模式串",
            "全部执行 `insertStr(s)`。",
            "再读 `q` 个询问串，",
            "逐个输出 `queryStr(s)`。",
        ], "sky"),
        ("2", "输出换行用 `'\\n'`", [
            "询问总行数可达百万级，",
            "绝不用 `endl` 刷新缓冲！",
            "否则轻松卡掉几秒钟。",
        ], "pink"),
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_45_p8306_code_5(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码 (5/5)", "P8306 完整代码：局部清空与 `main`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 564, P8306_CODE[51:58],
        title="p8306.cpp (局部清空)", hl_lines=[1, 3, 4, 6],
        size_px=18.0, line_h_px=34.0, head_h=36, pad_y=16, start_ln=52, title_size=16, h=330,
    )
    add_code_box(
        s, 652, 148, 564, P8306_CODE[58:],
        title="p8306.cpp (main 函数)", hl_lines=[3, 4, 7, 8],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=59, title_size=16, h=330,
    )

    add_card(s, 64, 498, 564, 144, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 518, 504, 30, "为什么循环写 `i <= tot`？", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 94, 558, 504, 68, "根节点 **`0`** 和新建节点 **`1..tot`** 都要清！\n只清 `ch[i]` 那一行，且**别忘最后 `tot = 0;`**！", size=19, color=T.TEXT, line_spacing=1.32)

    add_card(s, 652, 498, 564, 144, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 682, 518, 504, 30, "AC 性能总核验", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 682, 558, 504, 68, "时间：**`O(总长 |S|)`**（实测毫秒级稳过）\n空间：**约 `744 MB`**（配 `sync_with_stdio(false)`）", size=19, color=T.TEXT, line_spacing=1.32)
    add_footer(s, pno, TOTAL, LABEL, size=15)


# =====================================================================
# Slide 48–53：横向对比、选型决策、避坑卡、总结与题单
# =====================================================================
def slide_46_compare(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 算法选型", "三大字符串算法横向对比表", kicker_size=18, title_size=38)

    add_table(
        s, 64, 160, 1152, 356,
        headers=["对比维度", "滚动双哈希（P3370）", "KMP 算法（P3375）", "字典树 Trie（P8306）"],
        rows=[
            ["核心能力", "任意子串 O(1) 判相等、去重", "单模式匹配、最小循环节", "多串前缀与完整词频统计"],
            ["时间复杂度", "预处理 O(n) / 查询 O(1)", "严格线性 O(n + m)", "插入 / 查询均为 O(|S|)"],
            ["空间开销", "极小 O(n)", "极小 O(m)", "较大 O(总长 |S| × 字符集)"],
            ["头号风险", "单模数撞哈希或负取模", "下标错位或忘写 j = nx[j]", "数组开小或多测整表清零"],
        ],
        col_widths=[192, 320, 320, 320],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "amber"],
    )

    add_callout(s, 64, 548, 1152, 86, "一句话总结：**判子串相等**上哈希，**单模式匹配/周期**上 KMP，**多串前缀/异或最大**上 Trie！", tone="sky", size=20.5)
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_47_decision_flow(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 实战选型", "考场 10 秒决策流程图：拿到题该用哪个？", kicker_size=18, title_size=38)

    # 先画连接线与箭头
    add_arrow(s, 300, 290, 398, 290, color=T.PRIMARY, width_px=2.6)
    add_line(s, 348, 290, 348, 434, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 348, 434, 398, 434, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_line(s, 348, 290, 348, 198, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 348, 198, 398, 198, color=T.PRIMARY, width_px=2.6)

    add_arrow(s, 780, 198, 866, 198, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 780, 316, 866, 316, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 780, 434, 866, 434, color=T.TONES["violet"]["strong"], width_px=2.6)

    # 左侧起点
    add_flow_node(s, 64, 240, 234, 100, "拿到字符串题", "先看询问类型", tone="slate", title_size=22, sub_size=18)

    # 中间三个分支条件（y = 152, 270, 388）
    add_flow_node(s, 404, 152, 376, 92, "判两子串相等 / 回文？", "或求两串 LCP、字符串去重", tone="sky", title_size=20.5, sub_size=17)
    add_flow_node(s, 404, 270, 376, 92, "主串找模式串全部位置？", "或求字符串最小循环节", tone="mint", title_size=20.5, sub_size=17)
    add_flow_node(s, 404, 388, 376, 92, "大量字符串共享前缀？", "或查词频 / 最大异或对", tone="violet", title_size=20.5, sub_size=17)

    # 右侧答案节点
    add_flow_node(s, 872, 152, 344, 92, "滚动双哈希", "`O(n)` 预处理 / `O(1)` 查", tone="sky", title_size=22.5, sub_size=17.5)
    add_flow_node(s, 872, 270, 344, 92, "KMP 算法", "`O(n + m)` + `nx[]` 表", tone="mint", title_size=22.5, sub_size=17.5)
    add_flow_node(s, 872, 388, 344, 92, "Trie 字典树", "`O(|S|)` · 清 `0..tot`", tone="violet", title_size=22.5, sub_size=17.5)

    add_callout(
        s, 64, 518, 1152, 114,
        "进阶组合技：**哈希 + 二分**求 LCP（`O(log n)`）  ·  **KMP + 循环节**判周期（`n % (n - nx_{n}) == 0`）\n**01-Trie + 贪心**求数组最大异或对（从高位往低位尽量走相反位 `0/1`）！",
        tone="amber", size=20,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_48_pitfalls_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "10 · 避坑卡 (1/2)", "高频翻车避坑卡：字符串哈希三连坑", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "字符从 0 开始映射导致前导零碰撞",
        "写 `s[i] - 'a'`\n把 `'a'` 映成 `0`",
        "`\"a\"`, `\"aa\"`, `\"aaa\"`\n哈希结果全部是 `0`",
        "`s[i] - 'a' + 1`\n或 `(unsigned char)s[i]`",
        "字符莫映零\n至少从 1 起",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "子串哈希减法取模变成负数",
        "直接输出\n`(h[r]-h[l-1]*p) % Mod`",
        "`26 - 69 = -43`\n负数哈希直接判 WA",
        "`(h[r]-h[l-1]*p[len]`\n`% Mod + Mod) % Mod`",
        "减法带取模\n先加 M 再模",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "单模数 `10^{9} + 7` 撞哈希或被卡",
        "图省事只用一套\n`10^{9} + 7` 哈希",
        "`10^{5}` 个串生日悖论\n必撞哈希 WA 掉",
        "双哈希：`ull` 自然溢出\n配 `Mod = 10^{9} + 7`",
        "哈希开双轨\n双倍稳妥过",
        tone="violet",
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_49_pitfalls_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "10 · 避坑卡 (2/2)", "高频翻车避坑卡：KMP 与 Trie 三连坑", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "KMP 0/1-indexed 混用导致错位或死循环",
        "字符串从 `0` 存，\n却照抄 `p[j+1]` 模板",
        "`i=1` 漏比首字符，\n或 `j` 越界死循环 TLE",
        "统一垫空格 1-indexed\n`s=\" \"+s; p=\" \"+p;`",
        "先记原长度\n再垫空格起",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "KMP 命中后忘记写 `j = nx[j];`",
        "输出 `i - m + 1` 后\n没回跳或写成 `j = 0`",
        "访问 `p[m+1]` 越界，\n或漏 `ABABA` 重叠串",
        "`cout << i-m+1 << '\\n';`\n`j = nx[j];`",
        "命中别归零\n回跳 `nx[j]`",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "Trie 数组开小或多测整表 `memset`",
        "按串数 `n` 开空间，\n每组清整张 `ch[][]`",
        "`ch[n][62]` 越界 RE，\n或清 `744 MB` 超时 TLE",
        "按 **总长 `|S|`** 开空间，\n只清 `i = 0..tot`",
        "空间算总长\n多测清到 tot",
        tone="sky",
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_50_summary(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "11 · 本讲总结", "一页回顾第 23 讲：核心公式与工程习惯", kicker_size=18, title_size=38)

    cols = [
        ("1", "滚动双哈希", "sky", [
            "`h_{i} = (h_{i-1} · B + c) % M`",
            "区间减：`h_{r} - h_{l-1}·p_{len} % M`\n再 `(+ M) % M` 防负数。",
            "字符从 `>= 1` 开始映射。",
            "双哈希：`ull` + `10^{9}+7`。",
        ]),
        ("2", "KMP 算法", "mint", [
            "`nx_{i}` = 最长真前后缀长。",
            "失配沿 `j = nx[j]` 连续回跳。",
            "势能 `Φ = j`，严格 `O(n + m)`。",
            "循环节公式：`n - nx_{n}`。",
        ]),
        ("3", "Trie 字典树", "violet", [
            "根为 `0`，边存字符共享前缀。",
            "`pass[u]` 前缀 / `cnt[u]` 词尾。",
            "空间按总长 **`|S|`** 估算。",
            "多测只清 `0..tot`，再 `tot=0`。",
        ]),
    ]
    for i, (num, title, tone, items) in enumerate(cols):
        x = 64 + i * 394
        add_card(s, x, 156, 364, 344, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 182, 320, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_bullets(s, x + 22, 240, 320, 236, items, size=18.5, bullet_color=T.TONES[tone]["strong"], space_after=14, line_spacing=1.32)

    add_callout(
        s, 64, 530, 1152, 108,
        "四大考场工程习惯：**1-indexed 垫空格**  ·  **`ios::sync_with_stdio(false); cin.tie(0);`**\n输出统一用 **`'\\n'`**（绝不用 `endl`）  ·  Trie 多测**只清 `0..tot`**！",
        tone="amber", size=20,
    )
    add_footer(s, pno, TOTAL, LABEL, size=15)


def slide_51_practice(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "11 · 练习与预告", "课后必刷题单 & 下一讲预告", kicker_size=18, title_size=38)

    add_table(
        s, 64, 156, 1152, 326,
        headers=["题号", "题目名称", "核心练习点", "建议难度"],
        rows=[
            ["P3370", "【模板】字符串哈希", "双哈希 + 排序去重", "入门必做"],
            ["P3375", "【模板】KMP", "`nx[]` 数组与重叠匹配", "模板必刷"],
            ["P8306", "【模板】字典树", "62 分支映射 + 局部清空", "模板必刷"],
            ["P4391", "Radio Transmission", "KMP 最小循环节 `n - nx_{n}`", "进阶推荐"],
            ["P2580", "错误的点名开始了", "Trie 完整单词标记 `cnt[u]`", "进阶推荐"],
        ],
        col_widths=[140, 340, 442, 230],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet", "amber", None],
    )

    add_card(s, 64, 510, 560, 126, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 94, 530, 500, 30, "学有余力挑战题", size=21.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 94, 568, 500, 50, "**P4551 最长异或路径**（`01-Trie` 贪心异或最大值）", size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 510, 560, 126, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 530, 500, 30, "下一讲预告（第 24 讲）", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 686, 568, 500, 50, "**动态规划入门与线性 DP**（正式开启 DP 大门！）", size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, pno, TOTAL, LABEL, size=15)


SLIDES = [
    slide_01_cover,
    slide_02_roadmap,
    slide_03_why_adv,
    slide_04_hash_concept,
    slide_05_hash_map_one,
    slide_06_hash_prefix,
    slide_07_hash_sub_derive,
    slide_08_hash_numeric,
    slide_09_hash_sub_code,
    slide_10_birthday,
    slide_11_double_hash,
    slide_12_p3370_intro,
    slide_13_p3370_code_1,
    slide_14_p3370_code_2,
    slide_15_p3370_code_3,
    slide_16_p3370_code_4,
    slide_17_hash_extensions,
    slide_18_kmp_brute,
    slide_19_kmp_intuition,
    slide_20_nx_def,
    slide_21_trace_ababac_1,
    slide_22_trace_ababac_2,
    slide_23_why_jump_nx,
    slide_24_amortized_proof,
    slide_25_amortized_chart,
    slide_25_build_vs_match,
    slide_26_period,
    slide_27_period_summary,
    slide_27_p3375_intro,
    slide_28_p3375_trace,
    slide_29_p3375_code_1,
    slide_30_p3375_code_2,
    slide_31_p3375_code_3,
    slide_32_trie_intro,
    slide_33_trie_build_1,
    slide_34_trie_build_2,
    slide_35_trie_array,
    slide_36_trie_space,
    slide_37_trie_charset,
    slide_38_trie_ops,
    slide_39_pass_vs_cnt,
    slide_40_p8306_intro,
    slide_41_p8306_code_1,
    slide_42_p8306_code_2,
    slide_43_p8306_code_3,
    slide_44_p8306_code_4,
    slide_45_p8306_code_5,
    slide_46_compare,
    slide_47_decision_flow,
    slide_48_pitfalls_1,
    slide_49_pitfalls_2,
    slide_50_summary,
    slide_51_practice,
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
