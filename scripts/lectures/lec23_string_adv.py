"""生成第 23 讲 PPTX：字符串哈希、KMP 与 Trie（CinnamoFan 天空浅蓝白主题，20 页）."""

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
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 21
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 23 讲"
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
    "int ch[Maxn + 5][62], cnt[Maxn + 5], tot;",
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
    "        cnt[u]++;",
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
    "    return cnt[u];",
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
    "        cnt[i] = 0;",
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


def _draw_node(slide, cx, cy, r, label, tone="sky", size=17, bold=True):
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.0)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, label,
        size=size, color=tn["text"], bold=bold,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        latin_family=T.F_CODE,
    )


def slide_01_cover(prs, pno):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 23 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "字符串哈希、\nKMP 与 Trie", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "String Hash, KMP & Trie", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "告别暴力逐位比对！用数学指纹、失配回退与\n共享前缀树，把字符串匹配压到 `O(n)` 与 `O(1)`！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "滚动哈希 O(1)", tone="sky", size=15)
    add_chip(s, 238, 536, 152, 38, "KMP 线性匹配", tone="mint", size=15)
    add_chip(s, 404, 536, 152, 38, "Trie 前缀树", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：三大工具核心速览
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲三大核心武器预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 240, ["a", "b", "a", "b", "a"],
        cell_w=54, cell_h=48, gap=8,
        indices=["nx=0", "0", "1", "2", "3"],
        tones=["sky", "mint", "sky", "mint", "violet"], size=20,
        center_in=(742, 470),
    )
    add_text(s, 774, 302, 406, 26, "KMP：失配时按 `nx_{j}` 跳跃，主串永不回头", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 344, 390, 146, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=14)
    add_bullets(
        s, 804, 366, 354, 114,
        [
            "滚动哈希：`hash(l, r)` → **`O(1)`** 判相等",
            "KMP 匹配：`s` 与 `p` 扫一遍 → **`O(n + m)`**",
            "Trie 树：共享前缀统计 → **`O(|S|)`**",
        ],
        size=15.5, color=T.TEXT, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.38,
    )

    add_chip(s, 790, 514, 374, 38, "配套：洛谷 P3370 · P3375 · P8306", tone="amber", size=14)


def slide_02_roadmap(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握哪三把字符串利器？")

    cards = [
        ("01", "滚动哈希 O(1) 判子串相等", "把任意字符串看成 `B` 进制大整数，\n预处理前缀哈希，查区间只需一次减法！", "sky", 64, 158),
        ("02", "冲突防范与双哈希套路", "理解生日悖论为何能卡单模数，\n掌握 `ull` + `Mod` 双保险零翻车写法。", "pink", 656, 158),
        ("03", "KMP 与 `nx[]` 数组直觉", "彻底看懂最长真前后缀 Border，\n做到主串指针永不回头的 `O(n + m)` 匹配。", "mint", 64, 348),
        ("04", "字典树 Trie 与前缀统计", "用静态数组 `ch[u][62]` 共享前缀路径，\n掌握多组数据只清 `0..tot` 防 TLE 秘诀。", "violet", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "三大模板都是竞赛高频“基建工具”：掌握之后，**90% 的中档字符串题**都能直接秒杀！", tone="sky", size=18)
    add_footer(s, pno, TOTAL, LABEL)


def slide_03_why_adv(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "02 · 问题引入", "为什么暴力逐位比对会在竞赛里直接超时？")

    add_table(
        s, 64, 168, 1152, 310,
        headers=["典型字符串任务", "暴力逐位做法", "本讲进阶算法", "当 `n = 10^{6}` 时"],
        rows=[
            ["判断两个子串是否相等", "`O(n)`（逐字符对比）", "滚动哈希 **`O(1)`**", "亿级次 vs 瞬间完成"],
            ["在主串里找全部模式串", "`O(n × m)`（失败就回头）", "KMP **`O(n + m)`**", "TLE vs 10ms 稳过"],
            ["`n` 个串里查有多少前缀", "`O(n × |S|)`（逐个比较）", "字典树 Trie **`O(|S|)`**", "TLE vs 一次走到头"],
        ],
        col_widths=[300, 290, 286, 276],
        header_size=16, cell_size=15.8,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet"],
    )

    add_callout(s, 64, 514, 1152, 112, "核心思想其实只有一句话：**把“重复做过的字符比较”存下来或压缩掉！**\n哈希存成数字指纹 · KMP 存成失配跳跃表 `nx[]` · Trie 存成共享树路径。", tone="amber", size=17.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_04_hash_concept(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 字符串哈希", "滚动哈希：把字符串变成“进制大整数”")

    add_card(s, 64, 156, 560, 280, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 28, "类比十进制：字符串也能算“前缀数值”", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_array_strip(
        s, 0, 240, ["'a'", "'b'", "'c'"],
        cell_w=108, cell_h=46, gap=14,
        indices=["i=1 (97)", "i=2 (98)", "i=3 (99)"],
        tones=["sky", "mint", "violet"], size=18,
        center_in=(64, 560),
    )
    add_text(
        s, 90, 304, 508, 112,
        "选底数 **`B = 131`**（或 `13331`）与大模数 **`M`**：\n"
        "• `h_{1} = 'a'`\n"
        "• `h_{2} = h_{1} × B + 'b' = 'a' × B + 'b'`\n"
        "• `h_{3} = h_{2} × B + 'c' = 'a' × B^{2} + 'b' × B + 'c'`",
        size=15.5, color=T.TEXT, line_spacing=1.52,
    )

    add_card(s, 656, 156, 560, 280, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 28, "预处理前缀哈希 `h[]` 与幂表 `p[]`", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 224, 504,
        [
            "p[0] = 1;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    p[i] = p[i - 1] * B % Mod;",
            "    h[i] = (h[i - 1] * B + s[i]) % Mod;",
            "}",
        ],
        title="hash_init.cpp", hl_lines=[4, 5],
        size_px=14.4, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_callout(s, 64, 474, 1152, 146, "为什么要选 **`131`** 或 **`13331`**？\n因为 ASCII 字符取值在 `0 ~ 127` 之间，底数大于字符集且为**质数**，\n能把不同位置的字符充分错开，像指纹一样大幅降低碰撞概率！（注意：字符值务必 `>= 1`，避免 `'a'` 被当成 `0` 导致前导零等价！）", tone="sky", size=16.8)
    add_footer(s, pno, TOTAL, LABEL)


def slide_05_hash_sub(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 字符串哈希", "`O(1)` 提取任意子串 `[l, r]` 的哈希值")

    add_card(s, 64, 154, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 26, "示例：提取 `s = \"abcbde\"` 中子串 `s[3..5] = \"cbd\"`", size=18, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 232, ["a", "b", "c", "b", "d", "e"],
        cell_w=78, cell_h=46, gap=10,
        indices=["1", "2", "l=3", "4", "r=5", "6"],
        tones=["amber", "amber", "mint", "mint", "mint", "slate"], size=20,
        center_in=(64, 1152),
    )
    add_text(
        s, 96, 294, 1088, 78,
        "`h_{5}` = **`a`**`B^{4}` + **`b`**`B^{3}` + `cB^{2} + bB + d`      |      `h_{2} × B^{3}` = **`a`**`B^{4}` + **`b`**`B^{3}`\n"
        "两式一减，高位 **`a, b`** 精确抵消！剩下 `cB^{2} + bB + d` —— 恰好就是 `\"cbd\"` 的哈希！",
        size=16.2, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55,
    )

    add_code_box(
        s, 64, 412, 650,
        [
            "// 取闭区间 s[l..r] 的哈希值（1-indexed）",
            "ll getSub(int l, int r)",
            "{",
            "    ll res = h[r] - h[l - 1] * p[r - l + 1] % Mod;",
            "    return (res + Mod) % Mod;",
            "}",
        ],
        title="get_sub_hash.cpp", hl_lines=[4, 5],
        size_px=14.4, line_h_px=25.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 744, 412, 472, 206, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 774, 434, 412, 28, "和前缀和一模一样！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 774, 474, 412, 130, [
        "普通前缀和：`s[r] - s[l - 1]`。",
        "哈希前缀和：左端多乘 **`p[r - l + 1]`** 对齐位数！",
        "取模减法防负数：务必 **`(res + Mod) % Mod`**！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    add_footer(s, pno, TOTAL, LABEL)


def slide_06_hash_collision(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "03 · 冲突防范", "哈希碰撞与双哈希：让卡哈希的出题人绝望！")

    add_table(
        s, 64, 160, 1152, 290,
        headers=["哈希方案", "模数 `M`", "优点", "风险（能否被卡？）", "推荐度"],
        rows=[
            ["单模数哈希", "`10^{9} + 7`", "好写，直觉清晰", "生日悖论：`10^{5}` 串**必撞**！", "不推荐"],
            ["`ull` 自然溢出", "`2^{64}`（自动取模）", "不用 `%`，**速度极快**", "可被专门 Thue-Morse 串卡", "一般可用"],
            ["**双哈希**", "`2^{64}` + `10^{9} + 7`", "碰撞概率降至 `≈ 10^{-29}`", "**几乎不可能撞或被卡！**", "**强烈推荐**"],
        ],
        col_widths=[200, 230, 240, 322, 160],
        header_size=15.8, cell_size=15.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["pink", "amber", "mint"],
    )

    add_card(s, 64, 480, 560, 148, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 502, 504, 28, "什么是“生日悖论”？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 92, 540, 504, 72, "如果有 `M = 10^{9}` 个哈希值，只需约 `√M ≈ 3 × 10^{4}` 个\n不同字符串，出现**至少一对撞哈希**的概率就超过 50%！", size=15.5, color=T.TEXT, line_spacing=1.5)

    add_card(s, 656, 480, 560, 148, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 684, 502, 504, 28, "双哈希判相等：用 `pair` 一行搞定！", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 684, 540, 504, 72, "给每个字符串算两套独立的 `(h_{1}, h_{2})`，只有当\n**`h_{1}` 与 `h_{2}` 同时相等**，才认定两个字符串相等！", size=15.5, color=T.TEXT, line_spacing=1.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_07_p3370_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 转化", "洛谷 P3370：【模板】字符串哈希")

    add_card(s, 64, 160, 560, 282, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 28, "题目描述（`n ≤ 10^{4}`, `|s| ≤ 1500`）", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 92, 228, 504, 198, [
        "给定 `n` 个字符串（含数字、大小写字母）。",
        "问这 `n` 个字符串中，**本质不同**的有多少个？",
        "样例：`5` 个串 `abc, aaaa, abc, abcc, 12345`。",
        "答案：**`4`**（只有 `abc` 重复了一次）。",
    ], size=16.5, space_after=12)

    add_card(s, 656, 160, 560, 282, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 28, "双哈希 + 排序去重（零冲突）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 228, 504, 198, [
        "第 1 套：`ull h1` 自然溢出，底数 `B1 = 131`。",
        "第 2 套：`ll h2` 模 `10^{9} + 7`，底数 `B2 = 13331`。",
        "存进 `pair<ull, ll> h[Maxn + 5]` 数组。",
        "`sort` 排序后统计 **`h[i] != h[i - 1]`** 的次数！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 480, 1152, 134, "小细节：为什么写成 `ull c = (unsigned char)s[i];`？\n防止某些平台把高字节 `char` 当成负数提升为超大正数！\n这样所有字符都稳稳落在 `1 ~ 255`，既安全又通用。复杂度：**`O(∑|s| + n log n)`**。", tone="sky", size=17)
    add_footer(s, pno, TOTAL, LABEL)


def slide_08_p3370_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P3370：【模板】字符串哈希 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 564, P3370_CODE[:20],
        title="p3370_hash (1/2).cpp", hl_lines=[6, 7, 15, 16, 17, 19],
        size_px=13.8, line_h_px=19.2, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P3370_CODE[20:],
        title="p3370_hash (2/2).cpp", hl_lines=[11, 13, 14, 16, 17],
        size_px=13.8, line_h_px=19.2, head_h=28, pad_y=8, start_ln=21,
    )

    add_callout(s, 64, 594, 1152, 54, "双哈希组合稳过所有 Anti-Hash 测试点  |  样例输入 5 个串 → 输出 **`4`**", tone="mint", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_09_kmp_intuition(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · KMP 算法", "KMP 核心直觉：失配时，主串指针绝不回头！")

    add_card(s, 64, 156, 1152, 268, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 176, 1088, 26, "主串 `s = \"abababc\"` 匹配模式串 `p = \"ababc\"`：第 5 位 **`'a' != 'c'`** 失配！", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 先画背景连接虚线（Z-order：背景线在前景格之前，框住对齐的 "ab" 段 cols 3 & 4）
    add_line(s, 468, 218, 468, 370, color=T.TONES["mint"]["strong"], width_px=2.0, dash=True)
    add_line(s, 604, 218, 604, 370, color=T.TONES["mint"]["strong"], width_px=2.0, dash=True)

    add_text(s, 232, 224, 90, 44, "主串 `s`:", size=16, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 336, 224, ["a", "b", "a", "b", "a", "b", "c"],
        cell_w=60, cell_h=44, gap=8,
        tones=["slate", "slate", "mint", "mint", "pink", "white", "white"], size=19,
    )
    add_text(s, 232, 276, 90, 40, "旧位置:", size=15, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 336, 276, ["a", "b", "a", "b", "c"],
        cell_w=60, cell_h=38, gap=8,
        tones=["sky", "sky", "mint", "mint", "pink"], size=18,
    )
    add_text(s, 232, 326, 90, 40, "新位置:", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 472, 326, ["a", "b", "a", "b", "c"],
        cell_w=60, cell_h=38, gap=8,
        tones=["mint", "mint", "sky", "sky", "sky"], size=18,
    )
    add_text(s, 96, 378, 1088, 32, "已经匹配好的 **`\"abab\"`** 里，末尾的 **`\"ab\"`** 和开头的 **`\"ab\"`** 一模一样！直接滑过去对齐继续比！", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 452, 560, 176, tone="pink", radius=16)
    add_text(s, 94, 476, 500, 28, "暴力匹配：像金鱼一样健忘", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 94, 514, 500, 92, "一失配就把 `s` 退回到开头下一格重比，\n白白扔掉刚刚辛苦确认的 4 个字符！\n最坏 **`O(n × m)`**（如 `\"aaaa...b\"`）。", size=15.5, color=T.TEXT, line_spacing=1.52)

    add_card(s, 656, 452, 560, 176, tone="mint", radius=16)
    add_text(s, 686, 476, 500, 28, "KMP 算法：记住“能复用的最长尾巴”", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 686, 514, 500, 92, "主串指针 **`i` 只往右走永不回头**！\n只把模式串指针 `j` 跳到 **`nx_{j}`**（此处 `2`），\n总时间直接压成 **`O(n + m)`**！", size=15.5, color=T.TEXT, line_spacing=1.52)
    add_footer(s, pno, TOTAL, LABEL)


def slide_10_next_array(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · `nx[]` 数组定义", "`nx_{i}` = 前 `i` 个字符的“最长真前后缀长度”")

    add_card(s, 64, 156, 1152, 120, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 96, 170, 1088, 92,
        "**真前缀**：不包含最后一个字符的开头子串；**真后缀**：不包含第一个字符的结尾子串。\n"
        "**`nx_{i}`**（又称 Border 长度）：使得 **`p[1..k] == p[i - k + 1 .. i]`** 成立的**最大 `k < i`**！",
        size=17, color=T.PRIMARY_DARK, bold=False, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.6,
    )

    add_array_strip(
        s, 0, 326, ["a", "b", "a", "b", "a", "b", "c"],
        cell_w=86, cell_h=46, gap=12,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6", "i=7"],
        tones=["slate", "slate", "sky", "mint", "violet", "amber", "pink"], size=21,
        center_in=(64, 1152),
    )

    add_table(
        s, 64, 404, 1152, 240,
        headers=["`i`", "1", "2", "3", "4", "5", "6", "7"],
        rows=[
            ["前缀 `p[1..i]`", "`a`", "`ab`", "`aba`", "`abab`", "`ababa`", "`ababab`", "`abababc`"],
            ["最长相等真前后缀", "无", "无", "`a`", "`ab`", "`aba`", "`abab`", "无"],
            ["**`nx_{i}` 值**", "**0**", "**0**", "**1**", "**2**", "**3**", "**4**", "**0**"],
        ],
        col_widths=[216, 114, 114, 126, 126, 144, 150, 162],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER] * 8,
        row_tones=[None, "sky", "mint"],
    )
    add_footer(s, pno, TOTAL, LABEL)


def slide_11_build_next(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "05 · 求 `nx[]` 模板", "怎么 `O(m)` 算出 `nx[]`？—— 让模式串“自己匹配自己”！")

    add_code_box(
        s, 64, 158, 650,
        [
            "// p 为 1-indexed 模式串，长度 m",
            "// nx[1] 永远为 0，从 i = 2 开始递推",
            "for (int i = 2, j = 0; i <= m; i++)",
            "{",
            "    while (j && p[i] != p[j + 1])",
            "        j = nx[j];",
            "    if (p[i] == p[j + 1])",
            "        j++;",
            "    nx[i] = j;",
            "}",
        ],
        title="build_next.cpp", hl_lines=[3, 5, 6, 7, 8, 9],
        size_px=14.6, line_h_px=25.0, head_h=30, pad_y=12, show_ln=False,
    )

    add_card(s, 744, 158, 472, 206, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 774, 180, 412, 28, "为什么失配后 `j = nx[j]`？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 774, 218, 412, 130, "我们要找 `p[1..i-1]` 的次长相等前后缀。\n由于 `p[1..j] == p[i-j..i-1]`，\n它的最长真前后缀正好就是 **`nx_{j}`**！\n一步步退回，直到接上 `p[i]` 或归零。", size=15.5, color=T.TEXT, line_spacing=1.52)

    add_card(s, 744, 384, 472, 178, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 774, 406, 412, 28, "为什么 `for` 套 `while` 还是 `O(m)`？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 774, 444, 412, 106, [
        "每轮 `i` 循环，`j` 最多 **`+1`**（共加 `≤ m` 次）。",
        "每进一次 `while`，`j` 严格变小且 `≥ 0`。",
        "所以 `while` 总次数 **`≤ m`** → 均摊 `O(m)`！",
    ], size=15, bullet_color=T.TONES["mint"]["strong"], space_after=6)

    add_callout(s, 64, 586, 1152, 58, "看代码惊奇发现：**求 `nx[]` 的循环** 和 **主串匹配循环** 长得几乎一模一样！背一个等于会两个！", tone="amber", size=17)
    add_footer(s, pno, TOTAL, LABEL)


def slide_12_p3375_intro(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 转化", "洛谷 P3375：【模板】KMP（`n, m ≤ 10^{6}`）")

    add_card(s, 64, 158, 1152, 232, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 180, 1088, 28, "官方样例：`s = \"ABABABC\"`，`p = \"ABA\"` → 找出所有匹配起点，并输出 `nx[1..m]`", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 240, ["A", "B", "A", "B", "A", "B", "C"],
        cell_w=82, cell_h=46, gap=10,
        indices=["1", "2", "3", "4", "5", "6", "7"],
        tones=["mint", "mint", "amber", "mint", "mint", "white", "white"], size=20,
        center_in=(64, 1152),
    )
    add_text(
        s, 96, 306, 1088, 66,
        "• `i = 3` 时 `j == 3 (m)`：**命中起点 `3 - 3 + 1 = 1`**！然后立刻执行 **`j = nx[3] = 1`**（保留结尾 `'A'`）。\n"
        "• `i = 5` 时 `j == 3 (m)`：**命中起点 `5 - 3 + 1 = 3`**！`nx = [0, 0, 1]`。输出：**`1` / `3` / `0 0 1`**！",
        size=15.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55,
    )

    add_card(s, 64, 422, 560, 198, tone="sky", radius=16)
    add_text(s, 94, 446, 500, 28, "1-indexed 技巧：省掉无数减 1 错位！", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 486, 500, 118, [
        "读入后写 **`s = \" \" + s; p = \" \" + p;`**。",
        "字符下标直接从 `1` 到 `n` / `m`。",
        "命中时起始位置就是 **`i - m + 1`**，极易记忆！",
    ], size=16, space_after=10)

    add_card(s, 656, 422, 560, 198, tone="pink", radius=16)
    add_text(s, 686, 446, 500, 28, "最容易漏的一行：`j = nx[j];`", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 686, 486, 500, 114, "匹配成功后若忘记写 `j = nx[j];`，\n下一轮访问 `p[j + 1]` 就是 `p[m + 1]` 越界！\n且写成 `j = 0` 会漏掉像 **`ABABA`** 中\n位置 1 和位置 3 的**重叠匹配**！", size=15.8, color=T.TEXT, line_spacing=1.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_13_p3375_code(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 2 代码", "洛谷 P3375：【模板】KMP 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 564, P3375_CODE[:21],
        title="p3375_kmp (1/2).cpp", hl_lines=[7, 8, 12, 13, 16, 17, 20],
        size_px=13.8, line_h_px=18.8, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P3375_CODE[21:],
        title="p3375_kmp (2/2).cpp", hl_lines=[3, 4, 7, 9, 10, 14],
        size_px=13.8, line_h_px=19.8, head_h=28, pad_y=8, start_ln=22,
    )

    add_callout(s, 64, 594, 1152, 54, "总时间 **`O(n + m)`**（`10^{6}` 级轻松 AC）  |  输出：全部匹配起点 + `nx[1..m]`", tone="mint", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_14_trie_concept(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · 字典树 Trie", "字典树 Trie：把所有字符串的前缀“合并成一棵树”")

    add_card(s, 64, 156, 680, 444, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 176, 624, 26, "插入 `\"cat\"`、`\"car\"`、`\"dog\"`、`\"do\"` 后的 Trie 树（括号内为 `cnt[u]`）", size=15.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画边（Z-order：连线必须在节点圆形和字母之前）
    # root(404,242) -> c(260,336), d(548,336)
    add_line(s, 404, 242, 260, 336, color=T.PRIMARY, width_px=2.4)
    add_line(s, 404, 242, 548, 336, color=T.TONES["mint"]["strong"], width_px=2.4)
    # c(260,336) -> a(260,432) -> t(184,528), r(336,528)
    add_line(s, 260, 336, 260, 432, color=T.PRIMARY, width_px=2.4)
    add_line(s, 260, 432, 184, 528, color=T.PRIMARY, width_px=2.4)
    add_line(s, 260, 432, 336, 528, color=T.PRIMARY, width_px=2.4)
    # d(548,336) -> o(548,432) -> g(548,528)
    add_line(s, 548, 336, 548, 432, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_line(s, 548, 432, 548, 528, color=T.TONES["mint"]["strong"], width_px=2.4)

    # 边上的字母标签（加白底小圆角避开线条穿字）
    edge_labels = [
        (316, 272, "c", "sky"), (466, 272, "d", "mint"),
        (228, 372, "a", "sky"), (194, 468, "t", "sky"), (300, 468, "r", "sky"),
        (516, 372, "o", "mint"), (516, 468, "g", "mint"),
    ]
    for ex, ey, ch, tn in edge_labels:
        add_rect(s, ex, ey, 28, 24, fill=T.WHITE, border=T.TONES[tn]["border"], border_w=1.2, radius=6)
        add_text(s, ex, ey, 28, 24, ch, size=14.5, color=T.TONES[tn]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 节点圆形（在连线之上）
    _draw_node(s, 404, 242, 26, "0", tone="slate", size=16)
    _draw_node(s, 260, 336, 26, "1(2)", tone="sky", size=14.5)
    _draw_node(s, 260, 432, 26, "2(2)", tone="sky", size=14.5)
    _draw_node(s, 184, 528, 26, "3(1)", tone="violet", size=14.5)
    _draw_node(s, 336, 528, 26, "4(1)", tone="violet", size=14.5)
    _draw_node(s, 548, 336, 26, "5(2)", tone="mint", size=14.5)
    _draw_node(s, 548, 432, 26, "6(2)", tone="amber", size=14.5)
    _draw_node(s, 548, 528, 26, "7(1)", tone="violet", size=14.5)

    add_card(s, 774, 156, 442, 444, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 804, 184, 384, 28, "一眼看懂 Trie 的精妙之处", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 804, 232, 384, 340, [
        "**根结点永远是 `0`**，代表空串。",
        "**边**存字符，**节点**代表一个前缀状态。",
        "`\"cat\"` 与 `\"car\"` 共享 **`c → a`** 路径，走到节点 2 时 **`cnt[2] = 2`**！",
        "查询有多少串以 **`\"ca\"`** 开头？从根走 `c → a` 到节点 2，直接返回 **`cnt[2] = 2`**！",
        "单词 `\"do\"` 在节点 6 结束，此时 `cnt[6] = 2`（因为 `\"do\"` 和 `\"dog\"` 都经过它）。",
    ], size=16, space_after=14)
    add_footer(s, pno, TOTAL, LABEL)


def slide_15_trie_ops(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · Trie 核心操作", "静态数组实现：插入 `insert` 与查询 `query`")

    add_card(s, 64, 156, 560, 340, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 180, 500, 28, "插入字符串（沿路 `cnt[u]++`）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 94, 224, 500,
        [
            "int u = 0; // 从根出发",
            "for (char x : s)",
            "{",
            "    int c = getId(x);",
            "    if (!ch[u][c])",
            "        ch[u][c] = ++tot;",
            "    u = ch[u][c];",
            "    cnt[u]++; // 经过一次就 +1",
            "}",
        ],
        title="trie_insert.cpp", hl_lines=[5, 6, 8],
        size_px=14.4, line_h_px=24.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_card(s, 656, 156, 560, 340, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 180, 500, 28, "查询前缀出现次数（只看不建！）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 224, 500,
        [
            "int u = 0;",
            "for (char x : s)",
            "{",
            "    int c = getId(x);",
            "    if (!ch[u][c])",
            "        return 0; // 没路直接返回",
            "    u = ch[u][c];",
            "}",
            "return cnt[u]; // 到达节点即答案",
        ],
        title="trie_query.cpp", hl_lines=[5, 6, 9],
        size_px=14.4, line_h_px=24.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 528, 1152, 92, "区分两种常见需求：\n• 问“**有多少串以 `s` 为前缀**”（如 P8306）→ 沿途每个节点都 **`cnt[u]++`**！\n• 问“**`s` 这个完整单词出现几次**”（如 P2580）→ 只在循环结束后对终点 **`ed[u]++`**！", tone="violet", size=16.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_16_p8306_details(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "07 · P8306 关键细节", "字符集 62 映射 + 多组数据防 TLE 清空秘诀")

    add_card(s, 64, 158, 560, 276, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 182, 500, 28, "大小写 + 数字：共 62 个分支", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 94, 226, 500, 178,
        headers=["字符范围", "映射编号", "分支数"],
        rows=[
            ["`'a' ~ 'z'`", "`c - 'a'` → `0 ~ 25`", "26"],
            ["`'A' ~ 'Z'`", "`c - 'A' + 26` → `26 ~ 51`", "26"],
            ["`'0' ~ '9'`", "`c - '0' + 52` → `52 ~ 61`", "10"],
        ],
        col_widths=[160, 240, 100],
        header_size=15, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )

    add_card(s, 656, 158, 560, 276, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 686, 182, 500, 28, "致命陷阱：多测禁止 `memset` 整张表！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 686, 228, 500, 186, [
        "`Maxn = 3 × 10^{6}`，`ch[Maxn + 5][62]` 占 **≈ 744 MB**（P8306 限 1 GB，稳过）。",
        "若每组数据写 `memset(ch, 0, sizeof(ch))`，`T = 10^{5}` 组直接炸 TLE！",
        "**正确做法**：只清空本次用过的 **`0 ~ tot`** 号节点！",
    ], size=15.8, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_code_box(
        s, 64, 466, 1152,
        [
            "for (int i = 0; i <= tot; i++)",
            "{",
            "    cnt[i] = 0;",
            "    memset(ch[i], 0, sizeof(ch[i])); // 只清用过的那一行！",
            "}",
            "tot = 0;",
        ],
        title="reset_trie_fast.cpp", hl_lines=[1, 4, 6],
        size_px=14.6, line_h_px=22.0, head_h=26, pad_y=8, show_ln=False,
    )
    add_footer(s, pno, TOTAL, LABEL)


def slide_17_p8306_code_1(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码 (1/2)", "洛谷 P8306：【模板】字典树 — 映射、插入与查询")

    add_code_box(
        s, 64, 144, 564, P8306_CODE[:24],
        title="p8306_trie (1/4).cpp", hl_lines=[4, 7, 9, 11, 19, 20, 22],
        size_px=13.8, line_h_px=17.0, head_h=26, pad_y=6,
    )
    add_code_box(
        s, 648, 144, 568, P8306_CODE[24:36],
        title="p8306_trie (2/4).cpp", hl_lines=[7, 8, 11],
        size_px=13.8, line_h_px=20.0, head_h=26, pad_y=8, start_ln=25,
    )
    add_card(s, 648, 444, 568, 144, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 678, 466, 510, 26, "插入 vs 查询的关键区别", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 678, 500, 510, 74, [
        "`insertStr`：没路就 `ch[u][c] = ++tot` 新建，沿途 **`cnt[u]++`**。",
        "`queryStr`：没路直接 `return 0`，**绝不能新建节点**！",
    ], size=15.0, space_after=8)

    add_callout(s, 64, 606, 1152, 46, "第 1–36 行定义 62 分支 Trie 与核心操作  |  下一页：`solve()` 局部清空与 `main()`", tone="sky", size=16)
    add_footer(s, pno, TOTAL, LABEL)


def slide_17b_p8306_code_2(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "08 · 例题 3 代码 (2/2)", "洛谷 P8306：【模板】字典树 — 多测清空与主函数")

    add_code_box(
        s, 64, 148, 564, P8306_CODE[36:57],
        title="p8306_trie (3/4).cpp", hl_lines=[8, 13, 15, 17, 18, 20],
        size_px=13.8, line_h_px=19.2, head_h=26, pad_y=8, start_ln=37,
    )
    add_code_box(
        s, 648, 148, 568, P8306_CODE[57:],
        title="p8306_trie (4/4).cpp", hl_lines=[3, 4, 8],
        size_px=13.8, line_h_px=20.4, head_h=26, pad_y=8, start_ln=58,
    )
    add_card(s, 648, 424, 568, 164, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 678, 446, 510, 26, "性能 & 空间双核验", size=18.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 678, 480, 510, 94, [
        "局部清空循环 `i = 0..tot`，总清空量与总插入量同阶！",
        "空间：`3 × 10^{6} × 62 × 4 B ≈ 744 MB`（限 1 GB 稳过）。",
        "时间：**`O(∑|S|)`** · 务必开 **`sync_with_stdio(false)`**！",
    ], size=15.0, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    add_callout(s, 64, 606, 1152, 46, "完整 68 行代码可直接提交洛谷 P8306 AC！（注意 `solve()` 结尾把 `tot` 归零）", tone="mint", size=16)
    add_footer(s, pno, TOTAL, LABEL)


def slide_18_compare(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 算法选型", "三大字符串利器横向对比：遇到题一眼选对！")

    add_table(
        s, 64, 160, 1152, 336,
        headers=["对比维度", "滚动哈希（P3370）", "KMP 算法（P3375）", "字典树 Trie（P8306）"],
        rows=[
            ["核心能力", "任意两子串 `O(1)` 判相等\n字符串快速去重", "主串中找模式串全部位置\n求最短周期（Border）", "海量字符串共享前缀\n统计前缀/完整词频"],
            ["时间复杂度", "预处理 `O(n)` / 查询 `O(1)`", "**`O(n + m)`** 严格线性", "插入/查询均为 **`O(|S|)`**"],
            ["空间开销", "极小 **`O(n)`**", "极小 **`O(m)`**", "较大 `O(∑|S| × 字符集)`"],
            ["主要风险", "单模数可能撞哈希\n→ 务必用**双哈希**", "`nx[]` 边界与 `j = nx[j]`\n→ 统一 **1-indexed**", "多测整表清零超时\n→ 只清 **`0..tot`**"],
        ],
        col_widths=[180, 324, 324, 324],
        header_size=15.8, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "amber"],
    )

    add_callout(s, 64, 526, 1152, 92, "考场口诀：**判子串相等**上哈希，**单模式匹配/找周期**上 KMP，**多串前缀统计/异或最大**上 Trie！", tone="sky", size=17.5)
    add_footer(s, pno, TOTAL, LABEL)


def slide_19_pitfalls(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "写三大字符串模板最容易踩的 6 个低级 Bug")

    pitfalls = [
        ("1", "哈希取模漏加 `Mod`", "减法 `h[r] - h[l - 1] * p[len]` 可能变负，务必 **`(res + Mod) % Mod`**！", "pink"),
        ("2", "单模数不防冲突", "比赛里 `10^{9} + 7` 容易碰撞或被 hack，**养成双哈希习惯**。", "amber"),
        ("3", "KMP 0/1 下标混用", "一混用就错位！\n一律写 **`s = \" \" + s; p = \" \" + p;`**。", "pink"),
        ("4", "匹配完忘 `j = nx[j]`", "不写会越界访问 `p[m + 1]`，写 `j = 0` 会漏掉重叠匹配！", "amber"),
        ("5", "Trie 整表 `memset`", "`T` 组数据整表清 744 MB 必超时！必须只清 **`0 ~ tot`**。", "violet"),
        ("6", "忘记关同步流", "P3375 / P8306 字符串总长可达 `3 × 10^{6}`，务必 **`cin.tie(0)`**。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, pno, TOTAL, LABEL)


def slide_20_summary(prs, pno):
    s = add_blank_slide(prs)
    add_header(s, "10 · 本讲总结与题单", "一页回顾第 23 讲 & 课后必刷字符串题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "第 23 讲三大核心收获", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**滚动双哈希**：把字符串压成 `(h_{1}, h_{2})` 指纹，`O(1)` 判子串相等且零翻车。",
        "**KMP 算法**：`nx_{i}` 记录最长真前后缀，主串指针永不回头，`O(n + m)` 线性匹配。",
        "**字典树 Trie**：静态数组 `ch[u][62]` 共享前缀，区分 `cnt[u]` 与 `ed[u]`。",
        "**工程细节**：1-indexed、关同步流、多测只清 `0..tot`。",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "课后必刷练习题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3370", "【模板】字符串哈希", "双哈希 + 排序去重"],
            ["P3375", "【模板】KMP", "`nx[]` 与重叠匹配"],
            ["P8306", "【模板】字典树", "62 分支 + 局部清空"],
            ["P4391", "Radio Transmission", "KMP 求最短循环节"],
            ["P2580", "错误的点名开始了", "Trie 完整单词标记"],
        ],
        col_widths=[96, 206, 202],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 24 讲）：**动态规划入门与线性 DP**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "恭喜拿下竞赛三大进阶字符串模板！下一讲正式推开动态规划（DP）的大门！", tone="mint", size=17)
    add_footer(s, pno, TOTAL, LABEL)


SLIDES = [
    slide_01_cover,
    slide_02_roadmap,
    slide_03_why_adv,
    slide_04_hash_concept,
    slide_05_hash_sub,
    slide_06_hash_collision,
    slide_07_p3370_intro,
    slide_08_p3370_code,
    slide_09_kmp_intuition,
    slide_10_next_array,
    slide_11_build_next,
    slide_12_p3375_intro,
    slide_13_p3375_code,
    slide_14_trie_concept,
    slide_15_trie_ops,
    slide_16_p8306_details,
    slide_17_p8306_code_1,
    slide_17b_p8306_code_2,
    slide_18_compare,
    slide_19_pitfalls,
    slide_20_summary,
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
