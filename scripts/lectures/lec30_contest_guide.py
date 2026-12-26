"""生成第 30 讲 PPTX：上机考试与竞赛实战指南（CinnamoFan 天空浅蓝白主题，46 页课堂投影大字版）."""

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
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 46
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 30 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "30-上机考试与竞赛实战指南.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
GEN_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main(int argc, char *argv[])",
    "{",
    "    unsigned int seed = argc > 1 ? stoul(argv[1]) : 42u;",
    "    mt19937 rng(seed);",
    "    uniform_int_distribution<int> dn(1, 10);",
    "    uniform_int_distribution<int> da(1, 20);",
    "    int n = dn(rng);",
    "    uniform_int_distribution<int> ds(1, n * 15);",
    "    int S = ds(rng);",
    "    cout << n << ' ' << S << '\\n';",
    "    for (int i = 1; i <= n; i++)",
    "        cout << da(rng) << (i == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

BRUTE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, S;",
    "    cin >> n >> S;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int ans = n + 1;",
    "    for (int l = 1; l <= n; l++)",
    "    {",
    "        int sum = 0;",
    "        for (int r = l; r <= n; r++)",
    "        {",
    "            sum += a[r];",
    "            if (sum >= S)",
    "            {",
    "                ans = min(ans, r - l + 1);",
    "                break;",
    "            }",
    "        }",
    "    }",
    "    cout << (ans > n ? 0 : ans) << '\\n';",
    "    return 0;",
    "}",
]

SOL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    ll S;",
    "    cin >> n >> S;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int l = 1, ans = n + 1;",
    "    ll sum = 0;",
    "    for (int r = 1; r <= n; r++)",
    "    {",
    "        sum += a[r];",
    "        while (sum >= S)",
    "        {",
    "            ans = min(ans, r - l + 1);",
    "            sum -= a[l];",
    "            l++;",
    "        }",
    "    }",
    "    cout << (ans > n ? 0 : ans) << '\\n';",
    "    return 0;",
    "}",
]

CHECK_SH = [
    "g++ -std=c++17 -O2 -Wall gen.cpp -o gen",
    "g++ -std=c++17 -O2 -Wall brute.cpp -o brute",
    "g++ -std=c++17 -O2 -Wall sol.cpp -o sol",
    "for i in $(seq 1 200); do",
    "    ./gen $i > in.txt",
    "    ./brute < in.txt > ans.txt",
    "    ./sol < in.txt > out.txt",
    "    if ! diff -b -q ans.txt out.txt; then",
    "        echo \"WA on case $i\"",
    "        cat in.txt",
    "        echo \"--- brute ---\" && cat ans.txt",
    "        echo \"--- sol ---\" && cat out.txt",
    "        break",
    "    fi",
    "done",
    "echo \"Done!\"",
]

MODEL1_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, m;",
    "ll a[Maxn + 5];",
    "bool check(ll mid)",
    "{",
    "    int cnt = 1;",
    "    ll cur = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (cur + a[i] > mid)",
    "        {",
    "            cnt++;",
    "            cur = a[i];",
    "        }",
    "        else",
    "            cur += a[i];",
    "    }",
    "    return cnt <= m;",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    ll l = 0, r = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        l = max(l, a[i]);",
    "        r += a[i];",
    "    }",
    "    ll best = r;",
    "    while (l <= r)",
    "    {",
    "        ll mid = l + (r - l) / 2;",
    "        if (check(mid))",
    "        {",
    "            best = mid;",
    "            r = mid - 1;",
    "        }",
    "        else",
    "            l = mid + 1;",
    "    }",
    "    cout << best << '\\n';",
    "    return 0;",
    "}",
]

MODEL2_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "struct Act",
    "{",
    "    ll l, r, w;",
    "};",
    "Act act[Maxn + 5];",
    "ll dp[Maxn + 5];",
    "bool cmp(const Act &x, const Act &y)",
    "{",
    "    if (x.r != y.r)",
    "        return x.r < y.r;",
    "    return x.l < y.l;",
    "}",
    "int lastOk(int i)",
    "{",
    "    int l = 1, r = i - 1, best = 0;",
    "    while (l <= r)",
    "    {",
    "        int mid = l + (r - l) / 2;",
    "        if (act[mid].r <= act[i].l)",
    "        {",
    "            best = mid;",
    "            l = mid + 1;",
    "        }",
    "        else",
    "            r = mid - 1;",
    "    }",
    "    return best;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> act[i].l >> act[i].r >> act[i].w;",
    "    sort(act + 1, act + n + 1, cmp);",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int j = lastOk(i);",
    "        dp[i] = max(dp[i - 1], dp[j] + act[i].w);",
    "    }",
    "    cout << dp[n] << '\\n';",
    "    return 0;",
    "}",
]


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, bullet_size=19.0):
    """代码页右侧上下堆叠双卡片：消除右侧空白，每卡大标题 + 精炼要点."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 18, cy + 16, w - 34, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_bullets(
            slide, x + 22, cy + 64, w - 40, h1 - 76, items,
            size=bullet_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, cause, wrong, right, motto, tone="pink", compact=False):
    """结构化四段式避坑卡：错因 / 反例 / 正确写法 / 口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    r = 14 if compact else 16
    top_pad = 7 if compact else 10
    add_badge_title_row(
        slide, x + 22, y + top_pad, w - 44, num, title,
        tone=tone, r=r, num_size=16, title_size=20.0 if compact else 21.5,
    )

    band_y = y + (39 if compact else 50)
    band_h = h - (47 if compact else 60)
    hdr_h = 24 if compact else 28
    specs = [
        ("错因", cause, "slate", 244),
        ("反例", wrong, "pink", 280),
        ("正确写法", right, "mint", 320),
        ("口诀", motto, "amber", 228),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(slide, cx, band_y, bw, hdr_h, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + hdr_h - 10, bw, 10, fill=tn["border"], border=None)
        add_text(
            slide, cx + 8, band_y, bw - 16, hdr_h, label,
            size=16, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 8, band_y + hdr_h + 2, bw - 16, band_h - hdr_h - 4, body,
            size=16.5 if compact else 17.0, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER,
            line_spacing=1.18, code_color=tn["text"],
        )
        cx += bw + gap


def _add_footer(slide, page_no):
    add_footer(slide, page_no, TOTAL, LABEL, size=15)


# =====================================================================
# Slide 01: 封面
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
    add_chip(s, 178, 115, 312, 40, "CinnamoFan · 第 30 讲（收官）", tone="sky", size=17)

    add_text(s, 72, 208, 630, 146, "上机考试与\n竞赛实战指南", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 372, 620, 36, "Contest Strategy, Stress Test & Modeling", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 424, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 630, 76,
        "串联全部 30 讲算法武器：把“会写模板”\n升级为“**考场稳拿高分的解题战斗力**”！",
        size=21, color=T.TEXT_SUB, line_spacing=1.42,
    )

    add_chip(s, 72, 540, 164, 42, "30 讲全景", tone="sky", size=17)
    add_chip(s, 250, 540, 164, 42, "排坑与对拍", tone="mint", size=17)
    add_chip(s, 428, 540, 164, 42, "赛制与建模", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：考场四步闭环
    add_card(s, 736, 126, 480, 480, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 154, 424, 34, "考场解题四步闭环", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    wf = [
        ("1. 审题看范围 `n`", "抓关键词 + 反推目标复杂度", "sky", 206),
        ("2. 选算法定模型", "查速查表 + 先写暴力保底", "violet", 290),
        ("3. 随机对拍排坑", "`gen + brute + sol` 抓反例", "mint", 374),
        ("4. 终检稳交卷", "`freopen` · `-O2 -Wall` · 测极值", "amber", 458),
    ]
    for title, sub, tone, wy in wf:
        add_rect(s, 774, wy, 404, 68, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.4, radius=12)
        add_text(s, 790, wy + 8, 372, 28, title, size=19, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, 790, wy + 38, 372, 24, sub, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_chip(s, 774, 542, 404, 42, "配套：对拍四件套 · 2 道完整建模", tone="pink", size=16.5)


# =====================================================================
# Slide 02: 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "收官一讲：把考场胜率拉满的 4 大维度", kicker_size=18, title_size=38)

    cards = [
        ("01", "30 讲全景与算法选型", "总览 6 大模块全部武器与触发词；\n掌握 `n` 范围选型与 OJ 时空换算。", "sky", 64, 152),
        ("02", "十大高频排坑四段卡", "拆解赛场丢分最惨的 10 个 Bug：\n错因、反例、正确写法与自检口诀。", "pink", 656, 152),
        ("03", "保命神技：对拍四件套", "手写 `gen / brute / sol / check.sh`，\n实测 200 组 0 差异与抓 Bug 演示。", "mint", 64, 358),
        ("04", "赛制策略与双题建模", "CSP/蓝桥/ICPC 时间节奏与部分分；\n两道综合题从审题到代码逐行拆解。", "amber", 656, 358),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 180, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 506, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 82, 454, 78, desc, size=20.0, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 568, 1152, 76,
        "这既是课程收官课，也是考前 1 天可以反复翻阅的**《上机实战保命手册》**！",
        tone="sky", size=21.0,
    )
    _add_footer(s, 2)


# =====================================================================
# Slide 03: 30 讲 6 大模块全景路线图
# =====================================================================
def slide_03_knowledge_route(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 知识全景 (1/4)", "30 讲 6 大模块路线图：从入门到全栈", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 378, tone="white", radius=18, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 32, "六大核心模块进阶主线（点击脑海里的武器库）", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 先画全部连接线与箭头（严格 Z-order：先线后卡片）
    # 上排: M1(86..422) -> M2(472..808) -> M3(858..1194)
    add_arrow(s, 426, 286, 468, 286, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 812, 286, 854, 286, color=T.PRIMARY, width_px=2.8)
    # 折返箭头 M3 -> M4
    add_line(s, 1026, 344, 1026, 372, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_line(s, 1026, 372, 254, 372, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_arrow(s, 254, 372, 254, 396, color=T.TONES["violet"]["strong"], width_px=2.6)
    # 下排: M4(86..422) -> M5(472..808) -> M6(858..1194)
    add_arrow(s, 426, 456, 468, 456, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_arrow(s, 812, 456, 854, 456, color=T.TONES["pink"]["strong"], width_px=2.8)

    row1 = [
        ("M1 · 1-5 讲", "基础语法与思维", "模拟·进制·位运算·排序", "sky", 86, 228),
        ("M2 · 6-10 讲", "线性与基础算法", "递推·前缀和·贪心·二分·滑窗", "mint", 472, 228),
        ("M3 · 11-16 讲", "进阶数据结构", "栈队列·STL·并查集·ST·线段树", "violet", 858, 228),
    ]
    row2 = [
        ("M4 · 17-23 讲", "搜索与图论", "DFS·BFS·树/LCA·最短路·MST", "amber", 86, 400),
        ("M5 · 24-27 讲", "动态规划", "线性·背包·区间·树形·数位", "pink", 472, 400),
        ("M6 · 28-30 讲", "数学与实战", "筛法·exgcd·逆元·对拍·策略", "slate", 858, 400),
    ]
    for tag, title, sub, tone, mx, my in row1 + row2:
        tn = T.TONES[tone]
        add_rect(s, mx, my, 336, 112, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=14)
        add_chip(s, mx + 18, my + 14, 152, 28, tag, tone=tone, size=16)
        add_text(s, mx + 18, my + 48, 300, 30, title, size=21.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, mx + 16, my + 80, 304, 24, sub, size=16.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(
        s, 64, 558, 1152, 82,
        "核心洞察：竞赛压轴题不是全新魔法，而是 **2 - 3 个模块的拼装组合**\n例如：排序 + 二分 + DP（本讲第 2 题） · 建图 + 最短路 · 离散化 + 树状数组！",
        tone="sky", size=20.0,
    )
    _add_footer(s, 3)


# =====================================================================
# Slide 04: 模块一 & 二详览（1–10 讲）
# =====================================================================
def slide_04_modules_1_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 知识全景 (2/4)", "模块一与模块二（第 1-10 讲）高频触发词", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 416, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "M1", "基础语法与思维（1-5 讲）", tone="sky", r=19, num_size=16, title_size=23)
    add_table(
        s, 88, 232, 512, 308,
        headers=["讲次", "核心工具", "典型触发信号"],
        rows=[
            ["01", "复杂度与模拟", "大模拟、按规则执行"],
            ["02", "字符串与进制", "字符统计、K 进制转换"],
            ["03", "位运算", "异或性质、子集枚举"],
            ["04", "枚举与高精度", "超 18 位加减乘除"],
            ["05", "排序与离散化", "自定义 cmp、值域压缩"],
        ],
        col_widths=[74, 178, 260],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_card(s, 656, 150, 560, 416, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "M2", "线性与基础算法（6-10 讲）", tone="mint", r=19, num_size=16, title_size=23)
    add_table(
        s, 680, 232, 512, 308,
        headers=["讲次", "核心工具", "典型触发信号"],
        rows=[
            ["06", "递推递归与快速幂", "指数 10^{18}、分治"],
            ["07", "前缀和与差分", "静态区间和、批量加减"],
            ["08", "贪心算法", "局部最优、找反例验"],
            ["09", "二分答案", "最大值最小 / 单调性"],
            ["10", "双指针与滑窗", "正数区间、单调收缩"],
        ],
        col_widths=[74, 192, 246],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(s, 64, 588, 1152, 62, "第 1-10 讲是 **CSP-J T1 / T2 的绝对主力**，考前必须做到零卡顿脱稿默写！", tone="mint", size=20.5)
    _add_footer(s, 4)


# =====================================================================
# Slide 05: 模块三 & 四详览（11–23 讲）
# =====================================================================
def slide_05_modules_3_4(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 知识全景 (3/4)", "模块三与模块四（第 11-23 讲）高频触发词", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 416, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 88, 174, 512, "M3", "进阶数据结构（11-16 讲）", tone="violet", r=19, num_size=16, title_size=23)
    add_table(
        s, 88, 232, 512, 308,
        headers=["讲次", "核心工具", "典型触发信号"],
        rows=[
            ["11-12", "线性结构与 STL", "堆、map、set、二分"],
            ["13", "单调栈与队列", "左右最近大、滑窗极值"],
            ["14", "并查集 DSU", "动态连通、集合合并"],
            ["15", "倍增与 ST 表", "静态 RMQ 查 O(1)"],
            ["16", "BIT 与线段树", "单点/区间修改查询"],
        ],
        col_widths=[94, 186, 232],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_card(s, 656, 150, 560, 416, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "M4", "搜索与图论（17-23 讲）", tone="amber", r=19, num_size=16, title_size=23)
    add_table(
        s, 680, 232, 512, 308,
        headers=["讲次", "核心工具", "典型触发信号"],
        rows=[
            ["17-18", "DFS 剪枝与 BFS", "暴搜方案、无权最短路"],
            ["19", "树与倍增 LCA", "直径、重心、公共祖先"],
            ["20", "存图与二分图", "黑白染色、无奇环判定"],
            ["21", "拓扑排序与 MST", "依赖顺序、最小生成树"],
            ["22-23", "最短路与串进阶", "Dijkstra、KMP、哈希"],
        ],
        col_widths=[94, 186, 232],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(s, 64, 588, 1152, 62, "看到“动态维护 / 连通性 / 依赖关系 / 最短路径”时，立刻在本页工具库对号入座！", tone="violet", size=20.5)
    _add_footer(s, 5)


# =====================================================================
# Slide 06: 模块五 & 六详览（24–30 讲）
# =====================================================================
def slide_06_modules_5_6(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 知识全景 (4/4)", "模块五与模块六（第 24-30 讲）高频触发词", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 416, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 174, 512, "M5", "动态规划全家族（24-27 讲）", tone="pink", r=19, num_size=16, title_size=23)
    add_table(
        s, 88, 232, 512, 308,
        headers=["讲次", "DP 模型", "典型触发信号"],
        rows=[
            ["24", "线性 DP 与 LIS", "阶段推进、子序列优化"],
            ["25", "背包 DP 全家族", "容量限制、选或不选"],
            ["26", "区间 DP", "石子合并、首尾扩区间"],
            ["26", "树形 DP", "父子依赖、子树最优"],
            ["27", "状压 / 数位 DP", "n ≤ 20 集合、L 到 R 计数"],
        ],
        col_widths=[74, 186, 252],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_card(s, 656, 150, 560, 416, tone="white", radius=16, accent_top=T.TONES["slate"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "M6", "数学与实战收官（28-30 讲）", tone="slate", r=19, num_size=16, title_size=23)
    add_bullets(s, 684, 240, 504, 294, [
        "**28 讲 · 基础数论**：`gcd / lcm`、质因数分解、埃氏筛与欧拉线性筛。",
        "**29 讲 · 进阶数论**：`exgcd`、乘法逆元、组合数 `C(n,m)` 与矩阵快速幂。",
        "**30 讲 · 实战指南**：选型速查、十大排坑、对拍四件套、赛制节奏与双题建模。",
    ], size=20.0, bullet_color=T.TONES["slate"]["strong"], space_after=22, line_spacing=1.38)

    add_callout(s, 64, 588, 1152, 62, "看到“方案数模 `10^{9} + 7` / 最大收益 / 最优子结构”→ 第一时间想 **DP 或组合数学**！", tone="pink", size=20.5)
    _add_footer(s, 6)


# =====================================================================
# Slide 07: 数据范围选型速查表 (1/2)
# =====================================================================
def slide_07_n_algo_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 算法选型速查 (1/2)", "看 `n` 选算法：小规模与中等规模（n ≤ 5000）", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 396,
        headers=["数据范围 `n`", "可接受复杂度", "典型算法与数据结构"],
        rows=[
            ["`n ≤ 10 - 12`", "`O(n!)`", "全排列枚举、`next_permutation`、DFS 暴搜回溯"],
            ["`n ≤ 20 - 22`", "`O(2^{n} × n)`", "子集枚举、状压 DP、折半搜索 Meet in the Middle"],
            ["`n ≤ 100`", "`O(n^{3})` / `O(n^{4})`", "Floyd 全源最短路、多维 DP、小型区间枚举"],
            ["`n ≤ 300 - 500`", "`O(n^{3})`", "Floyd 最短路、区间 DP、高斯消元、小矩阵乘法"],
            ["`n ≤ 3000 - 5000`", "`O(n^{2})`", "二重循环、基础二维 DP、杨辉三角、朴素图枚举"],
        ],
        col_widths=[240, 232, 680],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "amber", "violet", "sky", None],
    )

    add_callout(
        s, 64, 574, 1152, 70,
        "小数据是考场福利：**`n ≤ 20` 别急着想正解**，先写 5 分钟暴搜把 30% 部分分落袋为安！",
        tone="amber", size=20.5,
    )
    _add_footer(s, 7)


# =====================================================================
# Slide 08: 数据范围选型速查表 (2/2)
# =====================================================================
def slide_08_n_algo_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 算法选型速查 (2/2)", "看 `n` 选算法：大规模与超大（n ≤ 10^{18}）", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 358,
        headers=["数据范围 `n`", "可接受复杂度", "典型算法与数据结构"],
        rows=[
            ["`n ≤ 10^{5}`", "`O(n log n)` / `O(n log^{2} n)`", "排序、二分答案、堆、并查集、BIT/线段树、LCA"],
            ["`n ≤ 10^{6}`", "`O(n)` / 极小常数 `n log n`", "双指针、单调栈/队列、线性筛、前缀和、BFS/DFS"],
            ["`n ≤ 10^{9}`", "`O(√n)` / `O(log n)`", "试除分解、数论分块、二分答案、快速幂"],
            ["`n ≤ 10^{18}`", "`O(log n)` / `O(d)`", "矩阵快速幂、`exgcd`、数位 DP、推导闭式公式"],
        ],
        col_widths=[240, 290, 622],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet", "pink"],
    )

    add_callout(
        s, 64, 536, 1152, 108,
        "黄金法则：**先算最坏运算量，再敲第一行代码！**\n`n = 10^{5}` 时写 `O(n^{2})` 是 `10^{10}` 次运算，1 秒时限必 TLE，绝不抱侥幸心理！",
        tone="pink", size=20.5,
    )
    _add_footer(s, 8)


# =====================================================================
# Slide 09: OJ 时间与空间换算速查
# =====================================================================
def slide_09_oj_limits(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 时空换算速查", "常见 OJ 资源红线：1 秒与 256 MB 能装什么？", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 88, 174, 512, "T", "时间预算（以 1 秒时限为准）", tone="sky", r=19, num_size=16, title_size=23)
    add_table(
        s, 88, 232, 512, 238,
        headers=["代码风格", "1 秒安全上限"],
        rows=[
            ["纯加减 / 位运算循环", "`3 × 10^{8}` 次"],
            ["普通算法（`O2` 优化）", "`10^{8}` 次"],
            ["含大量取模 / 除法", "`5 × 10^{7}` 次"],
            ["重 STL（`map` / `set`）", "`2 × 10^{7}` 次"],
        ],
        col_widths=[278, 234],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", "amber", "pink"],
    )
    add_text(s, 92, 488, 504, 56, "估算时顺手乘上 `T`（多测组数）：\n`Σ n` 给出范围看总和；没给就按 `T × n`！", size=18.5, color=T.TEXT_SUB, line_spacing=1.35)

    add_card(s, 656, 150, 560, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 680, 174, 512, "M", "空间预算（以 256 MB 为例）", tone="mint", r=19, num_size=16, title_size=23)
    add_table(
        s, 680, 232, 512, 238,
        headers=["数据类型", "单个字节", "256 MB 最多可开"],
        rows=[
            ["`int`", "4 B", "`6.4 × 10^{7}` 个"],
            ["`long long`", "8 B", "`3.2 × 10^{7}` 个"],
            ["`double`", "8 B", "`3.2 × 10^{7}` 个"],
            ["`bool / char`", "1 B", "`2.5 × 10^{8}` 个"],
        ],
        col_widths=[166, 118, 228],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    add_text(s, 684, 488, 504, 56, "实操规则：大数组一律开在**全局静态区**，\n别放 `main()` 里（局部变量栈空间很小）！", size=18.5, color=T.TEXT_SUB, line_spacing=1.35)

    add_callout(s, 64, 586, 1152, 64, "空间估算速记：`10^{6}` 个 `int` ≈ **4 MB**，`10^{7}` 个 `int` ≈ **40 MB**，安全留 30% 余量！", tone="sky", size=20.5)
    _add_footer(s, 9)


# =====================================================================
# Slide 10: 十大考场排坑指南 (1/3) — 坑 1–3
# =====================================================================
def slide_10_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 十大排坑指南 (1/3)", "数据溢出与内存越界：赛场最惨的 3 个坑", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 148, 1152, 158, "1", "`int` 爆 32 位（上限约 2.1 × 10^{9}）",
        "乘积、前缀和或答案\n超出 32 位整数上限",
        "`int s = a * b;`\n两个 `10^{5}` 相乘变负数",
        "`typedef long long ll;`\n`ll s = 1LL * a * b;`",
        "见求和乘积\n先开 `ll` 保命",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 158, "2", "数组越界 RE / 踩坏相邻变量",
        "忘记下标从 1 开始\n或无向图忘记开双倍",
        "`int a[100000];`\n读 `a[100000]` 直接越界",
        "`#define Maxn 100000`\n`a[Maxn + 5]` / 边开 `2×Maxm`",
        "大小加 `+ 5`\n无向边乘 `2`",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 496, 1152, 158, "3", "多测（`T` 组）未清空 / 全盘 `memset` TLE",
        "上一组残留数据污染；\n或每组清空整张大表",
        "不清空直接算下一组，\n或每次 `memset(dp,0,全量)`",
        "用 `for (i = 1..n)` 局部清空\n或 `vector::assign` 按需重置",
        "多测测两组\n按 `n` 精准清空",
        tone="violet",
    )
    _add_footer(s, 10)


# =====================================================================
# Slide 11: 十大考场排坑指南 (2/3) — 坑 4–6
# =====================================================================
def slide_11_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 十大排坑指南 (2/3)", "输入输出与取模运算：莫名 TLE / WA 元凶", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 148, 1152, 158, "4", "关同步后混用 `scanf` 与 `cin`",
        "`cin` 解除与 C 流同步后\n读写缓冲区不再对齐",
        "`sync_with_stdio(false);`\n后面却混用 `printf/scanf`",
        "全程统一一套 IO：\n要么全 `cin/cout` 要么全 `C`",
        "关同步之后\n绝不混 C 的 IO",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 158, "5", "`endl` 疯狂刷新缓冲区导致 TLE",
        "每输出一个 `endl` 都要\n强制 flush 一次系统缓冲",
        "`for (i = 1..2e5)`\n`cout << a[i] << endl;`",
        "统一改用换行字符：\n`cout << a[i] << '\\n';`",
        "大量输出时\n一律用 `'\\n'`",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 496, 1152, 158, "6", "取模出现负数 / 连乘中途漏模",
        "C++ 中 `-3 % 5 == -3`\n且先乘后模早已溢出",
        "`(a - b) % MOD`\n`(a * b * c) % MOD`",
        "`((a - b) % MOD + MOD) % MOD`\n`a * b % MOD * c % MOD`",
        "减法补 `+ MOD`\n连乘步步取模",
        tone="violet",
    )
    _add_footer(s, 11)


# =====================================================================
# Slide 12: 十大考场排坑指南 (3/3) — 坑 7–10
# =====================================================================
def slide_12_pitfalls_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 十大排坑指南 (3/3)", "精度、爆栈、初值与提交前 4 个致命坑", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 144, 1152, 118, "7", "浮点精度误差与直接 `==` 判等",
        "二进制难精确表示小数",
        "`if (a == b)` 或无限 `while`",
        "`fabs(a - b) < 1e-9` / 二分跑 100 次",
        "浮点不判相等",
        tone="sky", compact=True,
    )
    _add_pitfall_card(
        s, 64, 274, 1152, 118, "8", "深搜链状树导致递归爆栈 RE",
        "系统默认栈深有限（约 8MB）",
        "`n = 10^{5}` 退化链直接 DFS",
        "改写 BFS / 显式栈，或查赛场栈限",
        "长链警惕爆栈",
        tone="mint", compact=True,
    )
    _add_pitfall_card(
        s, 64, 404, 1152, 118, "9", "未初始化局部变量产生随机垃圾值",
        "函数内局部数组/变量不清零",
        "`int ans; ans += x;` 随机错",
        "`int ans = 0;` 配合 `-Wall` 查警告",
        "局部变量必赋初",
        tone="amber", compact=True,
    )
    _add_pitfall_card(
        s, 64, 534, 1152, 118, "10", "忘删调试输出 / `freopen` 状态搞反",
        "在线 OJ 与文件赛制混用",
        "留 `cerr` / 在洛谷留 `freopen`",
        "删调试；OJ 删 `freopen` / CSP 必开",
        "交前逐行核 IO",
        tone="pink", compact=True,
    )
    _add_footer(s, 12)


# =====================================================================
# Slide 13: 对拍原理与四件套流程图
# =====================================================================
def slide_13_stress_flow(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (1/9)", "样例全过却 WA？自动揪出最小反例！", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 276, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])

    # 先画全部连线与箭头（严格 Z-order）
    add_arrow(s, 294, 288, 344, 288, color=T.PRIMARY, width_px=2.8)
    add_line(s, 498, 288, 540, 288, color=T.PRIMARY, width_px=2.8)
    add_line(s, 540, 222, 540, 354, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 540, 222, 582, 222, color=T.TONES["violet"]["strong"], width_px=2.8)
    add_arrow(s, 540, 354, 582, 354, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_line(s, 814, 222, 856, 222, color=T.TONES["violet"]["strong"], width_px=2.8)
    add_line(s, 814, 354, 856, 354, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_line(s, 856, 222, 856, 354, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_arrow(s, 856, 288, 902, 288, color=T.TONES["amber"]["strong"], width_px=2.8)

    add_flow_node(s, 92, 238, 202, 100, "gen.cpp", "随机造**小数据**", tone="sky", title_size=21, sub_size=17)
    add_flow_node(s, 344, 248, 154, 80, "in.txt", "同一份输入", tone="slate", title_size=20, sub_size=16.5)
    add_flow_node(s, 582, 174, 232, 96, "brute.cpp", "慢但**绝对正确**", tone="violet", title_size=21, sub_size=17)
    add_flow_node(s, 582, 306, 232, 96, "sol.cpp", "待测高效正解", tone="mint", title_size=21, sub_size=17)
    add_flow_node(s, 902, 232, 280, 112, "check.sh", "`diff` 不同立刻停！\n留存最小反例", tone="amber", title_size=21, sub_size=16.5)

    add_card(s, 64, 456, 560, 190, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 480, 504, 32, "什么时候最值得写对拍？", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 526, 504, 106, [
        "样例全过，但对边界或贪心心里发虚。",
        "T1 / T2 正解写完还剩时间，**确保一分不丢！**",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 656, 456, 560, 190, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 684, 480, 504, 32, "对拍的核心秘密：先造小数据！", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 526, 504, 106, [
        "先把 `n` 设在 **1 - 10**、值域 **1 - 20**。",
        "小反例**一眼能手算**，比瞪大数组快 100 倍！",
    ], size=20.0, bullet_color=T.TONES["mint"]["strong"], space_after=10)
    _add_footer(s, 13)


# =====================================================================
# Slide 14: 对拍示范题说明
# =====================================================================
def slide_14_stress_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (2/9)", "示范题：和 ≥ S 的最短连续子数组", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 186, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 174, 1096, "题", "题目描述（经典滑动窗口入门题）", tone="sky", r=19, num_size=16, title_size=23)
    add_bullets(s, 96, 226, 1088, 98, [
        "给定 `n` 个正整数（`n ≤ 2 × 10^{5}`，`a[i] ≤ 10^{9}`）和目标值 `S`。",
        "求元素总和 **≥ S** 的**最短连续子数组长度**；如果不存在，输出 **`0`**。",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 64, 366, 560, 188, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 390, 504, 32, "`brute.cpp`：二重循环暴力", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 92, 434, 504, 104, [
        "枚举所有左端点 `l` 和右端点 `r`。",
        "复杂度 **`O(n^{2})`**，小数据绝不可能错！",
    ], size=20.0, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 656, 366, 560, 188, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 390, 504, 32, "`sol.cpp`：双指针滑动窗口", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 434, 504, 104, [
        "全为正数 → 窗口越长和越大（单调）。",
        "复杂度 **`O(n)`**，最易写错 `while` 和 `ll`！",
    ], size=20.0, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(s, 64, 580, 1152, 68, "造数据技巧：`S` 设在 `[1, n × 15]`，自然覆盖**无解（0）、单元素（1）、整段（n）**！", tone="amber", size=20.5)
    _add_footer(s, 14)


# =====================================================================
# Slide 15: gen.cpp 完整代码
# =====================================================================
def slide_15_gen_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (3/9)", "`gen.cpp`：用 `mt19937` 稳定造随机小数据", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 720, GEN_CODE,
        title="gen.cpp (16 行)", hl_lines=[5, 6, 7, 8, 10],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 808, 146, 408, 484, 20,
        ("1", "为何选 `mt19937`？", [
            "`rand()` 上限仅 `32767`，太小。",
            "`mt19937` 周期极长且分布均匀。",
            "配合整数分布类，边界不偏心。",
        ], "violet"),
        ("2", "为何传命令行种子？", [
            "`time(0)` 1 秒内跑出全重复！",
            "脚本传 `$i`：零重复且可复现。",
            "无参数默认 `42u`，单独也能跑。",
        ], "amber"),
        bullet_size=18.0,
    )
    _add_footer(s, 15)


# =====================================================================
# Slide 16: brute.cpp (1/2)
# =====================================================================
def slide_16_brute_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (4/9)", "`brute.cpp` (1/2)：全局数组与输入读入", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 700, BRUTE_CODE[:12],
        title="brute.cpp (第 1-12 行)", hl_lines=[2, 4, 11, 12],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=14, title_size=16,
    )

    _add_dual_cards(
        s, 790, 150, 426, 412, 20,
        ("1", "写暴力的第一原则", [
            "越直白、越笨拙越好！",
            "绝不为了快加花哨技巧。",
            "它的使命是当作“**标准答案**”。",
        ], "violet"),
        ("2", "`ans` 初值与边界", [
            "`ans = n + 1` 代表“尚未找到”。",
            "下标从 `1` 到 `n`，数组开 `+ 5`。",
            "小数据 `Maxn = 1000` 绰绰有余。",
        ], "sky"),
        bullet_size=19.0,
    )

    add_callout(s, 64, 586, 1152, 62, "提醒：暴力程序同样要**先仔细检查**，别拿一个写错的暴力去怀疑正解！", tone="violet", size=20.5)
    _add_footer(s, 16)


# =====================================================================
# Slide 17: brute.cpp (2/2)
# =====================================================================
def slide_17_brute_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (5/9)", "`brute.cpp` (2/2)：二重循环枚举所有子数组", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 700, BRUTE_CODE[12:],
        title="brute.cpp (第 13-27 行)", hl_lines=[3, 6, 8, 9, 13],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=13, title_size=16,
    )

    _add_dual_cards(
        s, 790, 148, 426, 477, 20,
        ("1", "为什么可以直接 `break`？", [
            "数组全是正整数，越往右和越大。",
            "左端点 `l` 固定时，第一个达标的 `r`",
            "就是以 `l` 开头**最短**的合法区间！",
        ], "mint"),
        ("2", "无解输出与复杂度", [
            "若 `ans > n` 说明无解，输出 **`0`**。",
            "二重循环时间 **`O(n^{2})`**，",
            "`n ≤ 10` 时跑 1 组不到 1 微秒！",
        ], "amber"),
        bullet_size=18.5,
    )
    _add_footer(s, 17)


# =====================================================================
# Slide 18: sol.cpp (1/2)
# =====================================================================
def slide_18_sol_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (6/9)", "`sol.cpp` (1/2)：开 `ll` 防溢出与变量准备", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 700, SOL_CODE[:14],
        title="sol.cpp (第 1-14 行)", hl_lines=[2, 4, 5, 9, 13, 14],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 790, 150, 426, 445, 20,
        ("1", "处处防爆 `long long`", [
            "`n = 2 × 10^{5}`、`a[i] = 10^{9}` 时，",
            "子数组总和可达 **`2 × 10^{14}`**！",
            "`a[]`、`S`、`sum` 全都必须开 `ll`。",
        ], "pink"),
        ("2", "窗口初始化", [
            "闭区间 `[l, r]` 初始为空（`l = 1`）。",
            "`sum = 0` 记录当前窗口总和。",
            "`ans = n + 1` 表示暂时无解。",
        ], "sky"),
        bullet_size=18.5,
    )

    add_callout(s, 64, 608, 1152, 46, "好习惯：写 `sol.cpp` 前先对照 `gen` 的输入格式，确保读写顺序完全一致！", tone="sky", size=19.5)
    _add_footer(s, 18)


# =====================================================================
# Slide 19: sol.cpp (2/2)
# =====================================================================
def slide_19_sol_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (7/9)", "`sol.cpp` (2/2)：双指针滑动窗口核心", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 150, 700, SOL_CODE[14:],
        title="sol.cpp (第 15-27 行)", hl_lines=[1, 3, 4, 6, 7, 8],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=13, start_ln=15, title_size=16,
    )

    _add_dual_cards(
        s, 790, 150, 426, 432, 20,
        ("1", "最关键一行：第 18 行 `while`", [
            "每当 `sum ≥ S`，就**持续收缩**左端。",
            "每次收缩前先用 `r - l + 1` 更新答案。",
            "若误写成 `if`，就会漏掉更短区间！",
        ], "pink"),
        ("2", "为什么总复杂度是 `O(n)`？", [
            "右指针 `r` 只向右走 `n` 步。",
            "左指针 `l` 同样最多向右走 `n` 步。",
            "总操作次数 ≤ **`2n`**，稳过 `2 × 10^{5}`！",
        ], "mint"),
        bullet_size=18.5,
    )

    add_callout(s, 64, 600, 1152, 50, "待会我们就故意把 **`while` 改成 `if`**，看对拍几组能抓出反例！", tone="amber", size=20.0)
    _add_footer(s, 19)


# =====================================================================
# Slide 20: check.sh 一键自动化脚本
# =====================================================================
def slide_20_check_sh(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (8/9)", "`check.sh`：一行命令自动对拍 200 组！", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 146, 716, CHECK_SH,
        title="check.sh (macOS / Linux 通用)", hl_lines=[4, 5, 6, 7, 8],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 804, 146, 412, 484, 20,
        ("1", "为什么用 `diff -b -q`？", [
            "macOS 自带 BSD `diff` 不支持 `-Z`！",
            "`-b` 忽略行尾/空白差异，双端通用。",
            "`-q` 只报是否不同，输出极清爽。",
        ], "mint"),
        ("2", "运行时长与加测", [
            "编译 3 个程序加 `-O2 -Wall`。",
            "200 组小数据通常 **< 1 秒**跑完！",
            "赛场时间够可把 `200` 改成 `1000`。",
        ], "sky"),
        bullet_size=18.0,
    )
    _add_footer(s, 20)


# =====================================================================
# Slide 21: 对拍实测验证 & 抓 Bug 4 步排查法
# =====================================================================
def slide_21_stress_verify(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 对拍四件套 (9/9)", "真跑实测：200 组 0 差异 & 第 2 组抓出 Bug！", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 212, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 504, 32, "√ 正解实测：`sol.cpp` 通过 200/200", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 92, 220, 504, 124, [
        "3 个程序零警告编译通过：\n`-std=c++17 -O2 -Wall -Wextra -Werror`。",
        "随机种子 `1 - 200` 逐组对比：**0 差异**！",
    ], size=19.0, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 150, 560, 212, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 174, 504, 32, "× 故意改错：`while → if` 第 2 组即捕获！", size=21.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(
        s, 684, 218, 504, 128,
        "捕获反例（`seed = 2`）：\n`n = 5, S = 14`，`a = [1, 19, 11, 19, 9]`\n`brute = 1`（单元素 `19`） · `buggy = 2`！",
        size=19.0, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 64, 390, 1152, 250, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 414, 1092, 32, "抓到 WA 反例后的 4 步排查法", size=22.5, color=T.PRIMARY_DARK, bold=True)
    steps = [
        ("1", "纸上手推 `in.txt`", "先确认是 `sol` 错\n不是 `brute` 错", "sky"),
        ("2", "查边界与循环", "重点查 `n = 1`、无解\n`while/if`、`<=` 与 `<`", "pink"),
        ("3", "修好重拍 200 组", "防修旧 Bug 时\n又引入新 Bug", "mint"),
        ("4", "测 1 组极限速度", "`n` 改到最大值跑一次\n确认用时 `< 1s`", "amber"),
    ]
    for i, (num, st, sd, tone) in enumerate(steps):
        sx = 94 + i * 276
        tn = T.TONES[tone]
        add_rect(s, sx, 464, 258, 150, fill=tn["fill"], border=tn["border"], border_w=1.4, radius=14)
        add_badge_num(s, sx + 129, 494, num, tone=tone, r=18, size=17)
        add_text(s, sx + 14, 522, 230, 28, st, size=19.0, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, sx + 14, 554, 230, 48, sd, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
    _add_footer(s, 21)


# =====================================================================
# Slide 22: 三大常见赛制差异对比
# =====================================================================
def slide_22_contest_formats(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 赛制与时间策略 (1/5)", "CSP / 蓝桥 / ICPC 三大赛制差异一表通", kicker_size=18, title_size=38)

    add_table(
        s, 64, 154, 1152, 376,
        headers=["对比维度", "CSP-J/S & NOIP", "蓝桥杯（省赛 / 国赛）", "ICPC / CCPC / 洛谷"],
        rows=[
            ["IO 读写方式", "必须 `freopen` 文件读写", "标准输入输出（无文件）", "标准输入输出（无文件）"],
            ["即时反馈", "赛后统一评测（盲交）", "赛后评测（填空无过程）", "实时判题（AC / WA / TLE）"],
            ["得分机制", "按测试点部分分累计", "填空 + 编程题按点给分", "整题全过才得分（含罚时）"],
            ["核心策略", "部分分保底 + 强制对拍", "填空慢算验算 + 骗分", "先切签到题 + 控 WA 罚时"],
        ],
        col_widths=[196, 326, 316, 314],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "amber", "pink"],
    )

    add_callout(
        s, 64, 558, 1152, 82,
        "赛制决定打法：**OI 赛制（CSP/NOIP）没有重交机会，对拍 + `freopen` 检查是生命线！**\nICPC 赛制错一发罚 20 分钟，敲完代码先自造边界数据再点击提交！",
        tone="sky", size=20.0,
    )
    _add_footer(s, 22)


# =====================================================================
# Slide 23: 考场时间分配黄金节奏
# =====================================================================
def slide_23_time_alloc(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 赛制与时间策略 (2/5)", "考场时间分配黄金节奏（4 小时 4 道题）", kicker_size=18, title_size=38)

    # 横向时间条可视化（无重叠，宽敞大字）
    segs = [
        ("通读 + 骨架", "15 min", 142, "slate"),
        ("T1 稳切", "35 min", 206, "mint"),
        ("T2 冲正解", "60 min", 268, "sky"),
        ("T3 / T4 部分分 + 冲高分", "105 min", 342, "violet"),
        ("终检 + 对拍", "25 min", 194, "amber"),
    ]
    cx = 64
    for title, dur, w, tone in segs:
        add_rect(s, cx, 162, w - 8, 92, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=2.0, radius=14)
        add_text(s, cx + 6, 178, w - 20, 32, title, size=18.0, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, cx + 6, 214, w - 20, 28, dur, size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        cx += w

    cards = [
        ("1", "开场 15 分钟做什么？", [
            "4 题全读一遍，圈出 `n`。",
            "建好目录与 `freopen` 模板。",
            "标出最容易拿的暴力分。",
        ], "mint", 64),
        ("2", "中间 3 小时止损原则", [
            "卡题超 **25 分钟**没进展，",
            "立刻转去写暴力保底分！",
            "切完 T1/T2 顺手对拍 5 分钟。",
        ], "sky", 456),
        ("3", "最后 25 分钟绝不写新题", [
            "停手核对所有文件名。",
            "逐份用 `-O2 -Wall` 编译。",
            "测大样例与极端小数据。",
        ], "amber", 848),
    ]
    for num, title, items, tone, x in cards:
        add_card(s, x, 284, 368, 276, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, 308, 328, num, title, tone=tone, r=18, num_size=16, title_size=21.0)
        add_bullets(s, x + 24, 362, 320, 182, items, size=19.5, bullet_color=T.TONES[tone]["strong"], space_after=14, line_spacing=1.32)

    add_callout(s, 64, 586, 1152, 62, "比赛得分真理：**100 + 100 + 50 + 30 = 280** 远胜于 **100 + 0（死磕）+ 0 + 0**！", tone="amber", size=20.5)
    _add_footer(s, 23)


# =====================================================================
# Slide 24: 卡题止损时间线与心态法则
# =====================================================================
def slide_24_stuck_timeline(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 赛制与时间策略 (3/5)", "卡题止损时间线：别在一道题上耗光心态", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 1152, 236, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 94, 172, 1092, 30, "单题思考 → 实现 → 止损标准流程图", size=21.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画连接线与箭头
    add_arrow(s, 274, 278, 314, 278, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 514, 278, 554, 278, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_arrow(s, 760, 278, 800, 278, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_arrow(s, 1004, 278, 1054, 278, color=T.TONES["mint"]["strong"], width_px=2.6)

    add_flow_node(s, 92, 228, 182, 100, "0 - 5 min", "通读 + 抓关键词", tone="sky", title_size=20, sub_size=16.5)
    add_flow_node(s, 314, 228, 200, 100, "5 - 25 min", "推思路 + 造反例", tone="violet", title_size=20, sub_size=16.5)
    add_flow_node(s, 554, 228, 206, 100, "25 min 警告", "没正解 → 写暴力", tone="amber", title_size=20, sub_size=16.5)
    add_flow_node(s, 800, 228, 204, 100, "调试 15 min", "卡死 → 上对拍", tone="pink", title_size=20, sub_size=16.5)
    add_chip(s, 1058, 254, 126, 48, "换题!", tone="mint", size=19)
    add_text(s, 92, 344, 1092, 28, "稳拿当前题部分分后，立刻切换到下一题 — 绝不头铁死磕！", size=17.5, color=T.TONES["mint"]["text"], align=PP_ALIGN.CENTER, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    cards = [
        ("1", "T1 没思路别慌", "考场紧张时大脑短路很正常。\n先去读 T2 / T3，回头往往秒懂！", "sky", 64),
        ("2", "暴力也是宝贵资产", "10 分钟拿到 30-50 分心就稳了，\n顺便当成后面正解的 `brute`！", "mint", 456),
        ("3", "盯屏超 15 分钟必停", "越看越盲目。喝口水、闭眼 30 秒，\n在草稿纸重画样例再找漏洞！", "pink", 848),
    ]
    for num, title, body, tone, x in cards:
        add_card(s, x, 418, 368, 218, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 440, 324, num, title, tone=tone, r=18, num_size=16, title_size=21.5)
        add_text(s, x + 26, 496, 316, 116, body, size=19.5, color=T.TEXT_SUB, line_spacing=1.42)
    _add_footer(s, 24)


# =====================================================================
# Slide 25: 部分分（稳拿分）策略速查表
# =====================================================================
def slide_25_partial_score(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 赛制与时间策略 (4/5)", "部分分（稳拿分）策略：看懂测试点特殊性质", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 372,
        headers=["测试点常见特殊性质", "立刻触发的保底写法", "典型拿分比例"],
        rows=[
            ["`n ≤ 10 - 20`", "DFS 暴搜 / 二进制子集枚举 / `next_permutation`", "20 - 40 分"],
            ["图退化为一条链或菊花图", "当成普通一维数组做（前缀和 / 简单 DP / 公式）", "15 - 25 分"],
            ["所有边权 / 价值全相等", "BFS 替代 Dijkstra、直接排序或闭式数学公式", "10 - 20 分"],
            ["保证是 DAG（有向无环图）", "拓扑排序 + 简单线性 DP 状态转移", "15 - 25 分"],
            ["`n ≤ 3000` 或询问 `Q ≤ 1000`", "二重循环暴力、每次查询直接重算", "30 - 50 分"],
        ],
        col_widths=[348, 594, 210],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet", "amber", None],
    )

    add_callout(
        s, 64, 552, 1152, 92,
        "拼盘技巧：`if (n <= 20) solveBrute(); else if (isChain) solveChain();`\n先拿稳 50 分，心态踏实之后，往往更容易突然想出 100 分正解！",
        tone="mint", size=20.0,
    )
    _add_footer(s, 25)


# =====================================================================
# Slide 26: freopen 文件读写与竞赛目录规范
# =====================================================================
def slide_26_freopen_dir(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 赛制与时间策略 (5/5)", "`freopen` 文件读写与考场目录检查规范", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 650,
        [
            "int main()",
            "{",
            "    freopen(\"boxes.in\", \"r\", stdin);",
            "    freopen(\"boxes.out\", \"w\", stdout);",
            "    ios::sync_with_stdio(false);",
            "    cin.tie(0);",
            "    // 在这里写你的解题代码",
            "    return 0;",
            "}",
        ],
        title="freopen_template.cpp", hl_lines=[3, 4],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=14, title_size=16,
    )

    add_card(s, 742, 152, 474, 344, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 766, 174, 426, "D", "CSP / NOIP 标准目录结构", tone="amber", r=18, num_size=16, title_size=22)
    add_code_box(
        s, 768, 226, 422,
        [
            "SD-J00123/",
            "  boxes/",
            "    boxes.cpp",
            "  schedule/",
            "    schedule.cpp",
        ],
        title="目录树示例（全小写）",
        size_px=18.0, line_h_px=28.0, head_h=34, pad_y=12, show_ln=False, title_size=16.0,
    )
    add_text(
        s, 768, 434, 422, 48,
        "文件夹名、`.cpp`、`.in/.out` 必须\n**与题面英文名一字不差（全小写）**！",
        size=18.0, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.25,
    )

    add_callout(
        s, 64, 526, 1152, 116,
        "三大文件读写翻车重灾区：\n① Windows 隐藏扩展名导致建成 **`boxes.in.txt`**    ② 交卷前忘记取消 `// freopen` 注释\n③ 用相对路径调试时错放了测试文件，交卷前务必用**真实 `.in/.out` 文件完整跑 1 遍！**",
        tone="pink", size=19.5,
    )
    _add_footer(s, 26)


# =====================================================================
# Slide 27: 实战 1 · 《搬运货箱》审题与建模
# =====================================================================
def slide_27_m1_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实战演练 1 (1/7)", "《搬运货箱》：看见“最大值最小”秒定模型", kicker_size=18, title_size=38)

    add_card(s, 64, 150, 560, 326, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 508, "题", "题目描述（CSP-J / NOIP T2 风格）", tone="sky", r=18, num_size=16, title_size=22)
    add_bullets(s, 92, 228, 504, 224, [
        "一排 `n` 个货箱，第 `i` 个重量 `a[i]`（正整数）。",
        "`n ≤ 10^{5}`，`1 ≤ m ≤ n`，`1 ≤ a[i] ≤ 10^{9}`。",
        "按**原顺序**切成至多 **`m` 段连续货箱**。",
        "求：**最大那一段的总重量的最小值**！",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.32)

    add_card(s, 656, 150, 560, 326, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 682, 174, 508, "解", "三步考场审题拆解", tone="sky", r=18, num_size=16, title_size=22)
    add_bullets(s, 684, 228, 504, 224, [
        "**抓信号词**：“最大值最小”→ 联想**二分答案 `mid`**。",
        "**验单调性**：每段承重上限 `mid` 越大，所需段数越**少**。",
        "**想校验法**：能往当前段塞就塞，塞不下才新开一段。",
    ], size=20.0, bullet_color=T.PRIMARY, space_after=18, line_spacing=1.36)

    add_callout(
        s, 64, 508, 1152, 128,
        "核心思维转化：把“直接求最小上限是多少？”\n改写成更容易回答的判定问题：**“如果上限固定为 `mid`，能否分成 ≤ `m` 段？”**\n只要判定函数 `check(mid)` 呈 **假 → 真** 单调分布，就可以直接二分！",
        tone="mint", size=20.5,
    )
    _add_footer(s, 27)


# =====================================================================
# Slide 28: 实战 1 · 单调性与贪心校验图解
# =====================================================================
def slide_28_m1_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实战演练 1 (2/7)", "《搬运货箱》：单调性与贪心分段图解", kicker_size=18, title_size=38)

    add_card(s, 64, 148, 1152, 324, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 170, 1092, 30, "样例：`n = 5, m = 3`，货箱重量 `a = [1, 2, 3, 4, 5]`", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 第一行：试 mid = 5 -> 4 段 (×)
    add_text(s, 92, 224, 180, 44, "`mid = 5`  (×)", size=20.0, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    groups_5 = [("[1, 2]  和=3", 184, "pink"), ("[3]  和=3", 136, "slate"), ("[4]  和=4", 136, "pink"), ("[5]  和=5", 136, "slate")]
    gx = 296
    for txt, gw, gt in groups_5:
        add_rect(s, gx, 224, gw, 44, fill=T.TONES[gt]["fill"], border=T.TONES[gt]["strong"], border_w=1.8, radius=10)
        add_text(s, gx + 6, 224, gw - 12, 44, txt, size=17.5, color=T.TONES[gt]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        gx += gw + 14
    add_text(s, gx + 8, 224, 240, 44, "→ 需 4 段 > 3（失败）", size=18.0, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    # 第二行：试 mid = 6 -> 3 段 (√)
    add_text(s, 92, 288, 180, 44, "`mid = 6`  (√)", size=20.0, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    groups_6 = [("[1, 2, 3]  和=6", 246, "mint"), ("[4]  和=4", 160, "sky"), ("[5]  和=5", 160, "mint")]
    gx = 296
    for txt, gw, gt in groups_6:
        add_rect(s, gx, 288, gw, 44, fill=T.TONES[gt]["fill"], border=T.TONES[gt]["strong"], border_w=1.8, radius=10)
        add_text(s, gx + 6, 288, gw - 12, 44, txt, size=17.5, color=T.TONES[gt]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        gx += gw + 14
    add_text(s, gx + 8, 288, 280, 44, "→ 需 3 段 ≤ 3（可行！）", size=18.0, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    # 单调性判定条
    add_text(s, 94, 356, 1092, 26, "`check(mid)` 对答案 `mid` 呈严格单调「先 F 后 T」，目标是找**最左边的 T**！", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, bold=True)
    add_array_strip(
        s, 0, 410,
        ["F", "F", "F", "T", "T", "T", "T"],
        cell_w=92, cell_h=44, gap=14,
        indices=["mid=3", "mid=4", "mid=5", "mid=6", "mid=7", "mid=8", "mid=9"],
        tones=["pink", "pink", "pink", "mint", "sky", "sky", "sky"],
        size=19, index_size=16, center_in=(64, 1152),
    )

    add_callout(
        s, 64, 502, 1152, 134,
        "为什么贪心 `check(mid)` 一定最优？\n**交换论证**：把某个本来能装进前一段的货箱硬推给下一段，只会让后面空间更紧，段数不可能更少！\n因此“每段能多塞就多塞”得到的段数一定是**最小可能段数**！",
        tone="sky", size=20.0,
    )
    _add_footer(s, 28)


# =====================================================================
# Slide 29: 实战 1 · 边界确定与复杂度分析
# =====================================================================
def slide_29_m1_bounds(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实战演练 1 (3/7)", "《搬运货箱》：二分区间边界与防爆分析", kicker_size=18, title_size=38)

    cards = [
        ("1", "左边界 `l` = 最大单箱", "必须满足 `l ≥ max(a[i])`！\n若 `l` 比某箱子还轻，那个箱子\n单独成段都超限，贪心必出错。", "sky", 64),
        ("2", "右边界 `r` = 所有箱总重", "上限为 `r = Σ a[i]`，\n此时全部货箱塞进 1 段即可，\n一定满足 `1 ≤ m`（可行解存在）。", "mint", 456),
        ("3", "中点防溢出写法", "写 `l + (r - l) / 2`，\n不要写 `(l + r) / 2`！\n全部区间变量均开 **`long long`**。", "pink", 848),
    ]
    for num, title, body, tone, x in cards:
        add_card(s, x, 154, 368, 280, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, 178, 328, num, title, tone=tone, r=18, num_size=16, title_size=21.5)
        add_text(s, x + 26, 238, 316, 174, body, size=19.5, color=T.TEXT_SUB, line_spacing=1.45)

    add_card(s, 64, 464, 1152, 176, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 488, 1088, 32, "时间与空间复杂度估算（交卷前先在草稿纸算一遍！）", size=22, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 96, 534, 1088, 92, [
        "最大总重 `S = Σ a[i] ≤ 10^{5} × 10^{9} = 10^{14}` → 二分次数约 `log_{2}(10^{14}) ≈ 47` 次！",
        "总运算量 **`47 × 10^{5} ≈ 4.7 × 10^{6}`**（远小于 `10^{8}`，稳稳 20 ms AC）！",
    ], size=20.0, bullet_color=T.TONES["violet"]["strong"], space_after=10)
    _add_footer(s, 29)


# =====================================================================
# Slide 30: 实战 1 代码 (1/3) — 头文件与 check(mid)
# =====================================================================
def slide_30_m1_code1(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实战演练 1 (4/7)", "`boxes.cpp` (1/3)：`check(mid)` 贪心分段", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 668, MODEL1_CODE[:16],
        title="boxes.cpp (第 1-16 行)", hl_lines=[4, 6, 7, 9, 13, 15],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 758, 148, 458, 484, 20,
        ("1", "`cnt = 1` 与 `cur = 0`", [
            "开局默认正在装第 **1** 段。",
            "`cur` 记录当前段已装总重。",
            "`cur + a[i] > mid` 就新开一段。",
        ], "sky"),
        ("2", "新开一段后 `cur = a[i]`", [
            "别写成 `cur = 0` 漏掉第 `i` 箱！",
            "因为 `l ≥ max(a[i])`，",
            "新段一定能装下单独的 `a[i]`。",
        ], "pink"),
        bullet_size=19.0,
    )
    _add_footer(s, 30)


# =====================================================================
# Slide 31: 实战 1 代码 (2/3) — check 收尾与 main 读入
# =====================================================================
def slide_31_m1_code2(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实战演练 1 (5/7)", "`boxes.cpp` (2/3)：读入数据并确定边界", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 668, MODEL1_CODE[16:32],
        title="boxes.cpp (第 17-32 行)", hl_lines=[5, 10, 14, 15],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=17, title_size=16,
    )

    _add_dual_cards(
        s, 758, 148, 458, 484, 20,
        ("1", "返回 `cnt <= m` 含义", [
            "`cnt` 是上限 `mid` 下最少段数。",
            "如果最少 ≤ `m` 段就能装完，",
            "那切成至多 `m` 段自然合法！",
        ], "mint"),
        ("2", "同步统计 `l` 与 `r`", [
            "读入时顺便 `l = max(l, a[i])`，",
            "以及累加总重 `r += a[i]`。",
            "`l, r` 开 `ll`，杜绝求和溢出。",
        ], "amber"),
        bullet_size=19.0,
    )
    _add_footer(s, 31)


# =====================================================================
# Slide 32: 实战 1 代码 (3/3) — main 二分主体
# =====================================================================
def slide_32_m1_code3(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实战演练 1 (6/7)", "`boxes.cpp` (3/3)：闭区间二分锁定最小 `best`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 668, MODEL1_CODE[32:],
        title="boxes.cpp (第 33-47 行)", hl_lines=[1, 2, 4, 5, 7, 8, 11],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=33, title_size=16,
    )

    _add_dual_cards(
        s, 758, 148, 458, 473, 20,
        ("1", "为何不会死循环？", [
            "每次分支要么 `r = mid - 1`，",
            "要么 `l = mid + 1`，严格缩小区间！",
            "用 `best` 单独保存最新可行答案。",
        ], "sky"),
        ("2", "极值核对口诀", [
            "求**最小**可行解：可行往**左**缩。",
            "求**最大**可行解：可行往**右**扩。",
            "全套代码无一处容易写崩的细节！",
        ], "mint"),
        bullet_size=19.0,
    )
    _add_footer(s, 32)


# =====================================================================
# Slide 33: 实战 1 · 样例手推跟踪表与边界核对
# =====================================================================
def slide_33_m1_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 实战演练 1 (7/7)", "《搬运货箱》：二分手推表与实测边界核对", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 266,
        headers=["轮次", "区间 `[l, r]`", "`mid`", "分段数 `cnt`", "`check`", "动作与 `best`"],
        rows=[
            ["第 1 轮", "`[5, 15]`", "`10`", "`2` 段（[1,2,3,4] | [5]）", "√", "往左缩 → `best = 10`"],
            ["第 2 轮", "`[5, 9]`", "`7`", "`3` 段（[1,2,3] | [4] | [5]）", "√", "往左缩 → `best = 7`"],
            ["第 3 轮", "`[5, 6]`", "`5`", "`4` 段（> 3）", "×", "往右扩 → `l = 6`"],
            ["第 4 轮", "`[6, 6]`", "`6`", "`3` 段（[1,2,3] | [4] | [5]）", "√", "往左缩 → `best = 6`"],
        ],
        col_widths=[122, 180, 110, 314, 118, 308],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "sky", "pink", "mint"],
    )

    add_card(s, 64, 444, 1152, 198, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 466, 1092, 32, "实测 4 组关键用例（`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 全过）", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_table(
        s, 94, 506, 1092, 118,
        headers=["测试场景", "输入简写", "实测输出", "核验重点"],
        rows=[
            ["示例 / `m = 1` / `m = n`", "`5 3` / `5 1` / `5 5` (`1..5`)", "`6` / `15` / `5`", "常规与两端极限"],
            ["超大重量防溢出", "`n=3, m=2, a=[10^{9},10^{9},10^{9}]`", "`2000000000`", "检验 `r, mid, best` 开 `ll`"],
        ],
        col_widths=[274, 344, 212, 262],
        header_size=18.5, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    _add_footer(s, 33)


# =====================================================================
# Slide 34: 实战 2 · 《带权活动排班》审题与贪心反例
# =====================================================================
def slide_34_m2_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (1/8)", "《带权活动排班》：两个贪心反例逼出 DP！", kicker_size=18, title_size=38)

    add_card(s, 64, 148, 1152, 174, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 92, 168, 1096, "题", "题目描述（CSP-S / 蓝桥杯高频组合拳）", tone="violet", r=18, num_size=16, title_size=22)
    add_bullets(s, 96, 216, 1088, 92, [
        "`n` 个活动（`n ≤ 2 × 10^{5}`），第 `i` 个占用时间 **`[l_{i}, r_{i}]`**，收益 **`w_{i} ≤ 10^{9}`**。",
        "选出一组**互不重叠**的活动（允许 `r_{j} ≤ l_{i}` 端点相接），求**最大总收益**。",
    ], size=20.0, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    # 左侧反例 1：早结束贪心失败
    add_card(s, 64, 348, 560, 218, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 372, 504, 30, "反例 1：按“最早结束 `r`”贪心？×", size=21.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 416, 504, 134, [
        "活动：`[2, 4] w=4`、`[5, 8] w=4`、`[1, 10] w=10`。",
        "早结束贪心选前两个：收益 **`4 + 4 = 8`**。",
        "正解只选第 3 个：收益 **`10 > 8`**！",
    ], size=19.0, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    # 右侧反例 2：最大收益贪心失败
    add_card(s, 656, 348, 560, 218, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 372, 504, 30, "反例 2：按“最大收益 `w`”贪心？×", size=21.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 416, 504, 134, [
        "活动：`[1, 10] w=10`、`[1, 4] w=6`、`[5, 9] w=6`。",
        "高收益贪心选第 1 个：收益 **`10`**。",
        "正解选后两个：收益 **`6 + 6 = 12 > 10`**！",
    ], size=19.0, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_callout(s, 64, 588, 1152, 62, "无权活动安排靠贪心；**一旦加上权重 `w`，立刻升级为「排序 + 二分 + DP」！**", tone="violet", size=20.5)
    _add_footer(s, 34)


# =====================================================================
# Slide 35: 实战 2 · 建模升级（排序 + 状态定义）
# =====================================================================
def slide_35_m2_dp_model(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (2/8)", "建模升级：按右端点排序 + 线性 DP 转移", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 166, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 174, 1096, "1", "为什么必须按“右端点 `r` 升序”排序？", tone="sky", r=18, num_size=16, title_size=22.5)
    add_bullets(s, 96, 224, 1088, 82, [
        "排序后，`r_{1} ≤ r_{2} ≤ ... ≤ r_{n}` **单调不减**，所有能接在活动 `i` 前面的活动，",
        "一定排在 **`1 .. i - 1` 的一段连续前缀**里！→ 这样才能用**二分查找**秒找分界点 `j`！",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 64, 342, 560, 212, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 90, 366, 508, "2", "状态定义（含哨兵 `dp[0]`）", tone="violet", r=18, num_size=16, title_size=22)
    add_bullets(s, 92, 420, 504, 116, [
        "设 `dp[i]` 为考虑**前 `i` 个活动**时，",
        "互不重叠的最大总收益。",
        "初值 `dp[0] = 0`（一个活动都不选）。",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 656, 342, 560, 212, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 366, 508, "3", "二选一决策（选 / 不选 `i`）", tone="mint", r=18, num_size=16, title_size=22)
    add_bullets(s, 684, 420, 504, 116, [
        "**不选活动 `i`**：直接继承 `dp[i - 1]`。",
        "**选活动 `i`**：找到最后 `r_{j} ≤ l_{i}`，",
        "转移为 **`dp[j] + w_{i}`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_callout(s, 64, 580, 1152, 68, "状态转移方程：**`dp[i] = max(dp[i - 1], dp[j] + w_{i})`**，其中 `j = lastOk(i)`！", tone="violet", size=21.5)
    _add_footer(s, 35)


# =====================================================================
# Slide 36: 实战 2 · 时间轴图解与 lastOk(i) 二分前驱
# =====================================================================
def slide_36_m2_timeline(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (3/8)", "时间轴图解：最优选择 `#1 + #3 + #4 = 14`", kicker_size=18, title_size=38)

    add_card(s, 64, 148, 1152, 376, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 170, 1088, 30, "按右端点 `r` 升序排列后的 4 个活动时间轴", size=21.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    ax0, step = 190, 122
    # 先画全部背景虚线网格与轴线（strict Z-order）
    for t in range(1, 9):
        tx = ax0 + (t - 1) * step
        add_line(s, tx, 224, tx, 456, color=T.LINE, width_px=1.6, dash=True)
        add_text(s, tx - 16, 464, 32, 24, str(t), size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE, line_spacing=1.0)
    add_line(s, ax0 - 24, 456, ax0 + 7 * step + 38, 456, color=T.CARD_BORDER, width_px=2.2)

    bars = [
        ("#1  [1,3]  w=5", 1, 3, 232, "mint"),
        ("#2  [2,5]  w=6", 2, 5, 290, "slate"),
        ("#3  [4,6]  w=5", 4, 6, 348, "mint"),
        ("#4  [6,8]  w=4", 6, 8, 406, "mint"),
    ]
    for label, st, ed, by, tone in bars:
        bx = ax0 + (st - 1) * step
        bw = (ed - st) * step
        add_rect(s, bx, by, bw, 42, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=2.0, radius=10)
        add_text(s, bx + 6, by, bw - 12, 42, label, size=17.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 在左侧空白处标注 #4 的前驱寻找（不遮挡活动条 #4）
    add_arrow(s, 764, 427, 796, 427, color=T.PRIMARY, width_px=2.4)
    add_chip(s, 488, 408, 272, 38, "r_{3} = 6 ≤ l_{4} = 6 → j = 3", tone="sky", size=16.5)

    add_callout(
        s, 64, 548, 1152, 92,
        "仔细看活动 `#3 [4, 6]` 与 `#4 [6, 8]`：因为题目允许端点相接（**`r_{j} ≤ l_{i}`**），\n`lastOk(4)` 命中 **`j = 3`** → 选 `#1 + #3 + #4` 得 **`5 + 5 + 4 = 14`**！",
        tone="mint", size=20.0,
    )
    _add_footer(s, 36)


# =====================================================================
# Slide 37: 实战 2 · 线性 DP 手推状态表
# =====================================================================
def slide_37_m2_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (4/8)", "《带权活动排班》：`dp` 数组逐项手推表", kicker_size=18, title_size=38)

    add_table(
        s, 64, 152, 1152, 344,
        headers=["`i`", "活动 `[l, r, w]`", "前驱 `j = lastOk(i)`", "不选 `dp[i - 1]`", "选 `dp[j] + w`", "`dp[i]`"],
        rows=[
            ["`0`", "哨兵（无活动）", "-", "-", "-", "`0`"],
            ["`1`", "`[1, 3, 5]`", "`0`", "`0`", "`0 + 5 = 5`", "`5`"],
            ["`2`", "`[2, 5, 6]`", "`0`", "`5`", "`0 + 6 = 6`", "`6`"],
            ["`3`", "`[4, 6, 5]`", "`1`（`r_{1} = 3 ≤ 4`）", "`6`", "`5 + 5 = 10`", "`10`"],
            ["`4`", "`[6, 8, 4]`", "`3`（`r_{3} = 6 ≤ 6`）", "`10`", "`10 + 4 = 14`", "`14`"],
        ],
        col_widths=[90, 212, 250, 200, 232, 168],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", None, None, "sky", "mint"],
    )

    add_callout(
        s, 64, 524, 1152, 116,
        "看懂 `i = 3` 的关键一瞬：虽然 `#2` 收益 `6` 比 `#1` 的 `5` 高，\n但 `#3` 的时间 `[4, 6]` 与 `#2` 冲突、只能接在 `#1` 后 → **`dp[1] + 5 = 10 > 6`**！\nDP 的威力在于：它**自动保留了历史上所有最优前缀状态**，绝不短视！",
        tone="sky", size=20.0,
    )
    _add_footer(s, 37)


# =====================================================================
# Slide 38: 实战 2 代码 (1/3) — 结构体与排序规则
# =====================================================================
def slide_38_m2_code1(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (5/8)", "`schedule.cpp` (1/3)：结构体与排序比较器", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 668, MODEL2_CODE[:16],
        title="schedule.cpp (第 1-16 行)", hl_lines=[5, 7, 10, 11, 13, 14],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, title_size=16,
    )

    _add_dual_cards(
        s, 758, 148, 458, 484, 20,
        ("1", "为什么用 `const Act &`？", [
            "排序时频繁比较两个结构体，",
            "传引用避免重复拷贝字段，更快。",
            "`dp[]` 和 `w` 都开 `ll` 防爆。",
        ], "violet"),
        ("2", "比较器严格弱序规则", [
            "优先按右端点 `r` **升序**排列。",
            "`r` 相同时按左端点 `l` 升序。",
            "务必用 `<`（**严禁写 `<=`**）！",
        ], "pink"),
        bullet_size=19.0,
    )
    _add_footer(s, 38)


# =====================================================================
# Slide 39: 实战 2 代码 (2/3) — 二分前驱 lastOk(i)
# =====================================================================
def slide_39_m2_code2(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (6/8)", "`schedule.cpp` (2/3)：二分前驱 `lastOk(i)`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 668, MODEL2_CODE[16:32],
        title="schedule.cpp (第 17-32 行)", hl_lines=[1, 3, 6, 7, 9, 10, 13],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=17, title_size=16,
    )

    _add_dual_cards(
        s, 758, 148, 458, 484, 20,
        ("1", "找**最大**合法下标 `j`", [
            "搜索区间 `[1, i - 1]`，初值 `best = 0`。",
            "若 `r_{mid} ≤ l_{i}`：记录并**向右扩**！",
            "找不到前驱时返回 `0`，用 `dp[0]=0`。",
        ], "sky"),
        ("2", "审题决定 `<=` 还是 `<`", [
            "允许相接 → `act[mid].r <= act[i].l`。",
            "必须严格分开 → 改成 `<` 即可！",
            "这正是赛场最爱挖的 1 字陷阱。",
        ], "amber"),
        bullet_size=18.5,
    )
    _add_footer(s, 39)


# =====================================================================
# Slide 40: 实战 2 代码 (3/3) — main 排序与 DP 转移
# =====================================================================
def slide_40_m2_code3(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (7/8)", "`schedule.cpp` (3/3)：排序与线性 DP 主流程", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 668, MODEL2_CODE[32:],
        title="schedule.cpp (第 33-47 行)", hl_lines=[5, 6, 7, 10, 11, 13],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=12, start_ln=33, title_size=16,
    )

    _add_dual_cards(
        s, 758, 148, 458, 460, 20,
        ("1", "1-indexed 下标配合 `sort`", [
            "排序范围：`act + 1` 到 `act + n + 1`。",
            "`dp[0]` 全局默认初始化为 `0`。",
            "最终答案直接输出 **`dp[n]`**。",
        ], "mint"),
        ("2", "极简 3 行完成核心求解", [
            "排序 `O(n log n)` + `n` 次二分 `O(n log n)`。",
            "每轮转移仅 `O(1)`，思路干净利落！",
            "可轻松升级成“输出选了哪些活动”。",
        ], "violet"),
        bullet_size=18.5,
    )
    _add_footer(s, 40)


# =====================================================================
# Slide 41: 实战 2 · 复杂度与三大高频边界
# =====================================================================
def slide_41_m2_bounds(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 实战演练 2 (8/8)", "《带权活动排班》：复杂度与 3 个必考边界", kicker_size=18, title_size=38)

    cards = [
        ("1", "端点相接：`<=` vs `<`", "题目若写“结束时间 ≤ 开始时间”\n用 `<=`；若要求严格空隙用 `<`！\n一字之差，全 WA。", "pink", 64),
        ("2", "无前驱哨兵 `j = 0`", "最早的活动前面没活动可接，\n`lastOk` 返回 **`0`**。\n依赖全局 `dp[0] = 0` 安全兜底。", "sky", 456),
        ("3", "收益总和爆 `int`", "`2 × 10^{5}` 个活动、每个 `w = 10^{9}`，\n总收益达 **`2 × 10^{14}`**！\n`dp[]`、`w` 全部开 **`long long`**。", "amber", 848),
    ]
    for num, title, body, tone, x in cards:
        add_card(s, x, 152, 368, 250, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, 174, 328, num, title, tone=tone, r=18, num_size=16, title_size=21.5)
        add_text(s, x + 26, 232, 316, 152, body, size=19.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_card(s, 64, 428, 1152, 212, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 450, 1092, 32, "实测 4 组关键用例（`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 全过）", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_table(
        s, 94, 490, 1092, 132,
        headers=["测试场景", "输入简写", "实测输出", "核验重点"],
        rows=[
            ["课程样例 / `n = 1`", "`4` 个活动 / `[0,10,100]`", "`14` / `100`", "常规与极小边界"],
            ["端点相接 + 防爆", "`[0,5],[5,10],[10,15]` 各 `10^{9}`", "`3000000000`", "`<=` 与 `ll` 溢出"],
            ["击破早结束贪心", "`[1,10,10], [2,4,4], [5,8,4]`", "`10`", "DP 优于贪心（8）"],
        ],
        col_widths=[252, 380, 200, 260],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    )
    _add_footer(s, 41)


# =====================================================================
# Slide 42: 两道实战题对比总结：考场建模迁移
# =====================================================================
def slide_42_compare_models(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 考场建模迁移", "两道综合实战题横向对比：学会举一反三！", kicker_size=18, title_size=38)

    add_table(
        s, 64, 154, 1152, 376,
        headers=["思考维度", "实战 1：《搬运货箱》", "实战 2：《带权活动排班》"],
        rows=[
            ["题面信号词", "最大值最小 / 连续分 `m` 段", "互不重叠 / 最大总收益"],
            ["直觉误区", "想用数学直接均分总重", "按早结束或最大权贪心"],
            ["升级模型", "二分答案 + 贪心 `check`", "右端点排序 + 二分前驱 + 线性 DP"],
            ["时间复杂度", "`O(n log S)`（`S = Σ a[i]`）", "`O(n log n)`"],
            ["头号防爆点", "`l=max`, `r=sum`, 全部开 `ll`", "`<=` vs `<`, `dp[0]=0`, 全部开 `ll`"],
        ],
        col_widths=[220, 456, 476],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "pink", "mint", "violet", "amber"],
    )

    add_callout(
        s, 64, 558, 1152, 82,
        "遇到新题的万能 3 问：① **有没有单调性**（能否二分）？\n② **能不能按某维度排序**简化约束？   ③ **是否满足无后效性**（能否上 DP）？",
        tone="sky", size=20.0,
    )
    _add_footer(s, 42)


# =====================================================================
# Slide 43: 开考前 10 分钟准备清单
# =====================================================================
def slide_43_pre_exam(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 考前与交卷清单 (1/2)", "开考前 10 分钟准备清单：稳住开场节奏", kicker_size=18, title_size=38)

    checks = [
        ("1", "检查编译器与编辑环境", "确认终端 `g++ --version` 支持 `-std=c++17`，把编译命令备好在顺手位置。", "sky"),
        ("2", "建好标准竞赛目录与模板", "预先建好各题子目录和空 `.cpp` 框架，写好头文件、`typedef long long ll` 和快读。", "mint"),
        ("3", "确认比赛规则与 IO 方式", "看清是否需要 `freopen`、内存限制、是否开 `O2`、评测机操作系统。", "amber"),
        ("4", "备好草稿纸与冷静心态", "发下试卷别急着抢打代码！深呼吸 10 秒，先通读 4 题并标注难度梯度。", "violet"),
    ]
    for idx, (num, title, desc, tone) in enumerate(checks):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 204
        add_card(s, x, y, 560, 178, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, y + 24, 510, num, title, tone=tone, r=19, num_size=17, title_size=23)
        add_text(s, x + 76, y + 80, 456, 76, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(s, 64, 578, 1152, 66, "起跑不慌：**花 5 分钟搭建好整洁的模板与目录**，能为后 3 小时省下 20 分钟排查时间！", tone="sky", size=20.5)
    _add_footer(s, 43)


# =====================================================================
# Slide 44: 交卷前 10 分钟终检清单
# =====================================================================
def slide_44_final_checklist(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 考前与交卷清单 (2/2)", "交卷前 10 分钟终检清单：逐项打勾才交卷！", kicker_size=18, title_size=38)

    checks = [
        ("1", "目录与文件名一字不差", "对照题面核对文件夹、`.cpp`、`.in/.out`\n**全部小写，零拼写错误**。", "sky"),
        ("2", "`freopen` 状态正确", "OI 赛制确认**未注释**并测真文件；\n在线 OJ 赛制确认**已删除**。", "pink"),
        ("3", "清空所有调试输出", "全局搜索 `cerr`、多余 `cout`、调试\n`printf`，确保**零残留输出**。", "amber"),
        ("4", "`-O2 -Wall` 编译零警告", "检查未初始化变量、非 `void` 漏 `return`\n以及有/无符号混比警告。", "violet"),
        ("5", "测 3 组极端数据", "自测 `n = 1`、全 0/相等、最大 `n`，\n确认**不超时、不爆内存**。", "mint"),
        ("6", "`long long` 与数组 `+ 5`", "最后扫一遍全局数组与求和/乘积，\n彻底杜绝隐藏的 `int` 溢出。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(checks):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 152 + row * 168
        add_card(s, x, y, 560, 146, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=17, num_size=16, title_size=21.5)
        add_text(s, x + 70, y + 66, 464, 64, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.38)
    _add_footer(s, 44)


# =====================================================================
# Slide 45: 赛后复盘闭环与排坑本模板
# =====================================================================
def slide_45_post_contest(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 赛后成长闭环", "赛后复盘胜过盲刷百题：专属排坑本模板", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 204, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 174, 1096, "法", "每场比赛结束后的 3 步黄金复盘（趁记忆最鲜活！）", tone="sky", r=18, num_size=16, title_size=22.5)
    add_bullets(s, 96, 224, 1088, 128, [
        "**补齐差一步的题**：优先重做赛场想到思路却没调出来的题，把断点彻底焊死。",
        "**提炼 1 条触发词**：问自己“如果重来，题面哪句话能让我 30 秒想到正解？”",
        "**记进个人排坑本**：同一种低级错误（如忘开 `ll`）绝对不允许犯第二次！",
    ], size=19.8, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.28)

    add_table(
        s, 64, 384, 1152, 204,
        headers=["日期 / 题目", "出错现象", "根本原因", "下次防错口诀"],
        rows=[
            ["例：模拟赛 T2", "大样例全过，正式 WA 40 分", "`sum` 没开 `ll` 爆 32 位", "见累加乘积无脑开 `ll`"],
            ["例：排班练习", "边界点少算一个活动", "把 `<=` 错写成 `<`", "读题先圈“是否可相接”"],
        ],
        col_widths=[216, 306, 300, 330],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "amber"],
    )

    add_callout(s, 64, 606, 1152, 46, "真正的竞赛高手，不是从不踩坑的人，而是**同一个坑绝不掉第二次的人！**", tone="mint", size=20.0)
    _add_footer(s, 45)


# =====================================================================
# Slide 46: 全课程结语与下一步刷题进阶路线图
# =====================================================================
def slide_46_epilogue(prs):
    s = add_blank_slide(prs)
    add_header(s, "12 · 全课程收官结语", "恭喜通关全部 30 讲！下一步进阶刷题路线", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 540, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 484, 34, "你已经解锁的完整技能树", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 484, 306, [
        "**入门筑基**：模拟、位运算、排序、高精度。",
        "**思维跃迁**：前缀和差分、贪心、二分、滑窗。",
        "**数据结构**：STL、单调结构、并查集、线段树。",
        "**图论与 DP**：树与 LCA、最短路、全家族 DP。",
        "**数论与实战**：筛法、`exgcd`、逆元、对拍！",
    ], size=20.0, space_after=16, line_spacing=1.32)

    add_card(s, 636, 152, 580, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 664, 178, 524, 34, "结课后的 4 阶段刷题进阶路线", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 662, 232, 528, 258,
        headers=["阶段", "推荐平台与题单", "核心目标"],
        rows=[
            ["阶段 1", "洛谷入门 / 普及题单", "30 讲模板脱稿盲写"],
            ["阶段 2", "CSP-J / 蓝桥省赛真题", "限时模拟 + 养成对拍"],
            ["阶段 3", "洛谷提高题单 / CSP-S", "攻克综合建模与 DP"],
            ["阶段 4", "AtCoder ABC / CF", "高频实战提升手速"],
        ],
        col_widths=[102, 234, 192],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 664, 504, 524, 42,
        "作者：Wu Youfan (Ryan1702) · **CinnamoFan**",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 586, 1152, 62,
        "算法之路没有终点，保持好奇、坚持手推与对拍——祝你每一场比赛稳稳发挥、次次 AC！",
        tone="mint", size=20.5,
    )
    _add_footer(s, 46)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_knowledge_route,
        slide_04_modules_1_2,
        slide_05_modules_3_4,
        slide_06_modules_5_6,
        slide_07_n_algo_1,
        slide_08_n_algo_2,
        slide_09_oj_limits,
        slide_10_pitfalls_1,
        slide_11_pitfalls_2,
        slide_12_pitfalls_3,
        slide_13_stress_flow,
        slide_14_stress_problem,
        slide_15_gen_code,
        slide_16_brute_1,
        slide_17_brute_2,
        slide_18_sol_1,
        slide_19_sol_2,
        slide_20_check_sh,
        slide_21_stress_verify,
        slide_22_contest_formats,
        slide_23_time_alloc,
        slide_24_stuck_timeline,
        slide_25_partial_score,
        slide_26_freopen_dir,
        slide_27_m1_intro,
        slide_28_m1_visual,
        slide_29_m1_bounds,
        slide_30_m1_code1,
        slide_31_m1_code2,
        slide_32_m1_code3,
        slide_33_m1_trace,
        slide_34_m2_intro,
        slide_35_m2_dp_model,
        slide_36_m2_timeline,
        slide_37_m2_trace,
        slide_38_m2_code1,
        slide_39_m2_code2,
        slide_40_m2_code3,
        slide_41_m2_bounds,
        slide_42_compare_models,
        slide_43_pre_exam,
        slide_44_final_checklist,
        slide_45_post_contest,
        slide_46_epilogue,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
