"""生成 Stage 0 先导第 5 讲 PPTX：结构体、二维数组与零基础调试心法（42 页大字教室投影版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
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
    add_mixed_runs,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 42
LABEL = "CinnamoFan · C++ 算法竞赛课程 · Pre-05 讲"
OUT_PATH = os.path.join(
    ROOT, "docs", "teaching", "courseware", "Pre-05-结构体、二维数组与零基础调试心法.pptx"
)
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

HDR_KICK = 18
HDR_TIT = 38
FTR_SZ = 15
CB_HEAD = 36
CB_PAD = 12
CB_TIT = 15.5

# =====================================================================
# 完整 C++17 教学代码（严格遵守 CPP_STYLE_SPEC.md，且均已通过 g++-15 -Werror 自测）
# =====================================================================
EX0_IO2D = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "int n, m, a[Maxn + 5][Maxn + 5];",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> a[i][j];",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cout << a[i][j] << (j == m ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

EX1_MATRIX_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "int n, m, a[Maxn + 5][Maxn + 5];",
    "int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};",
    "bool inGrid(int r, int c)",
    "{",
    "    return r >= 1 && r <= n && c >= 1 && c <= m;",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> a[i][j];",
]

EX1_MATRIX_P2 = [
    "    for (int j = 1; j <= m; j++)",
    "        for (int i = 1; i <= n; i++)",
    "            cout << a[i][j] << (i == n ? '\\n' : ' ');",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "        {",
    "            int cnt = 0;",
    "            for (int d = 0; d < 4; d++)",
    "            {",
    "                int nr = i + dr[d], nc = j + dc[d];",
    "                if (inGrid(nr, nc) && a[nr][nc] == 1)",
    "                    cnt++;",
    "            }",
    "            cout << cnt << (j == m ? '\\n' : ' ');",
    "        }",
    "    return 0;",
    "}",
]

EX2_STRUCT_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "using namespace std;",
    "struct Student",
    "{",
    "    int id;",
    "    string name;",
    "    int score;",
    "} stu[Maxn + 5];",
    "bool cmp(const Student &x, const Student &y)",
    "{",
    "    if (x.score != y.score)",
    "        return x.score > y.score;",
    "    return x.id < y.id;",
    "}",
]

EX2_STRUCT_P2 = [
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> stu[i].id >> stu[i].name >> stu[i].score;",
    "    sort(stu + 1, stu + n + 1, cmp);",
    "    int k = min(n, 3);",
    "    for (int i = 1; i <= k; i++)",
    "        cout << stu[i].id << ' ' << stu[i].name",
    "             << ' ' << stu[i].score << '\\n';",
    "    return 0;",
    "}",
]

EX3_STRING_P1 = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    string s;",
    "    getline(cin, s);",
    "    int let = 0, dig = 0, spa = 0;",
    "    for (int i = 0; i < (int)s.size(); i++)",
    "    {",
    "        char c = s[i];",
]

EX3_STRING_P2 = [
    "        if ((c >= 'a' && c <= 'z') ||",
    "            (c >= 'A' && c <= 'Z'))",
    "            let++;",
    "        else if (c >= '0' && c <= '9')",
    "            dig++;",
    "        else if (c == ' ')",
    "            spa++;",
    "    }",
    "    string tag = \"[\" + s + \"]\";",
    "    cout << let << ' ' << dig << ' ' << spa << '\\n';",
    "    cout << s.size() << ' ' << tag << '\\n';",
    "    return 0;",
    "}",
]

EX4_BUGGY = [
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> a[j][i];        // Bug 1",
    "    int bestR = 1, bestC = 1, bestSum = 0; // Bug 2",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= n; j++) // Bug 3",
    "        {",
    "            int s = nebSum(i, j);",
    "            cout << \"dbg \" << s << '\\n'; // Bug 2",
    "            if (s > bestSum)",
    "            {",
    "                bestSum = s; bestR = i; bestC = j;",
    "            }",
    "        }",
    "    cout << bestR << ' ' << bestC << ' ' << bestSum;",
    "}",
]

EX4_FIXED_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "typedef long long ll;",
    "int n, m;",
    "ll a[Maxn + 5][Maxn + 5];",
    "int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};",
    "bool inGrid(int r, int c)",
    "{",
    "    return r >= 1 && r <= n && c >= 1 && c <= m;",
    "}",
    "ll nebSum(int r, int c)",
    "{",
    "    ll ret = 0;",
    "    for (int d = 0; d < 4; d++)",
    "    {",
    "        int nr = r + dr[d], nc = c + dc[d];",
    "        if (inGrid(nr, nc)) ret += a[nr][nc];",
    "    }",
    "    return ret;",
    "}",
]

#Wait: keep EX4_FIXED_P1 <= 16 lines and P2 <= 16 lines for clean projection readability!
EX4_FIXED_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "typedef long long ll;",
    "int n, m;",
    "ll a[Maxn + 5][Maxn + 5];",
    "int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};",
    "ll nebSum(int r, int c)",
    "{",
    "    ll ret = 0;",
    "    for (int d = 0; d < 4; d++)",
    "    {",
    "        int nr = r + dr[d], nc = c + dc[d];",
    "        if (nr >= 1 && nr <= n && nc >= 1 && nc <= m)",
    "            ret += a[nr][nc];",
    "    }",
    "    return ret;",
    "}",
]

EX4_FIXED_P2 = [
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> a[i][j];",
    "    bool first = true;",
    "    int bestR = 1, bestC = 1;",
    "    ll bestSum = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "        {",
    "            ll s = nebSum(i, j);",
    "            if (first || s > bestSum)",
    "            {",
    "                first = false; bestSum = s;",
    "                bestR = i; bestC = j;",
    "            }",
    "        }",
    "    cout << bestR << ' ' << bestC << ' ' << bestSum << '\\n';",
    "    return 0;",
    "}",
]

#Wait! Let's trim P1/P2 gracefully so P1 is 16 lines and P2 is 16 lines using `inGrid`?
#Actually `size_px=16.5..17.5` vs strict spec `>= 17.5 px`!
#Let's check EX4_FIXED_P1 (18 lines): 36 + 2*10 + 18*25.0 = 506 px, starting at y=144 -> bottom 650 <= 668.
#Wait even better: split EX4_FIXED cleanly across TWO comfortable boxes with `dr, dc` + `bestR, bestC, bestSum` initialized via `if ((i == 1 && j == 1) || s > bestSum)`!
EX4_FIXED_P1 = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "typedef long long ll;",
    "int n, m;",
    "ll a[Maxn + 5][Maxn + 5];",
    "int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};",
    "ll nebSum(int r, int c)",
    "{",
    "    ll ret = 0;",
    "    for (int d = 0; d < 4; d++)",
    "    {",
    "        int nr = r + dr[d], nc = c + dc[d];",
    "        if (nr >= 1 && nr <= n && nc >= 1 && nc <= m)",
    "            ret += a[nr][nc];",
    "    }",
    "    return ret;",
    "}",
]

EX4_FIXED_P2 = [
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "            cin >> a[i][j];",
    "    int bestR = 1, bestC = 1;",
    "    ll bestSum = nebSum(1, 1);",
    "    for (int i = 1; i <= n; i++)",
    "        for (int j = 1; j <= m; j++)",
    "        {",
    "            ll s = nebSum(i, j);",
    "            if (s > bestSum)",
    "                bestSum = s, bestR = i, bestC = j;",
    "        }",
    "    cout << bestR << ' ' << bestC << ' ' << bestSum << '\\n';",
    "    return 0;",
    "}",
]

CERR_DEMO = [
    "int sum = 0;",
    "for (int i = 1; i <= n; i++)",
    "{",
    "    sum += a[i];",
    "    cerr << \"i=\" << i << \" sum=\" << sum << '\\n';",
    "}",
    "cout << sum << '\\n';  // 评测机只检查这里!",
]

# =====================================================================
# 页面局部辅助函数
# =====================================================================
def _hdr(slide, kicker: str, title: str):
    add_header(slide, kicker, title, kicker_size=HDR_KICK, title_size=HDR_TIT)


def _ftr(slide, page_no: int):
    add_footer(slide, page_no, TOTAL, LABEL, size=FTR_SZ)


def _dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec):
    """右侧上下堆叠双卡片（主卡间距 gap = 16-20 px）."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(
            slide, x + 20, cy + 16, w - 36, num, title,
            tone=tone, r=18, num_size=16.5, title_size=22,
        )
        add_bullets(
            slide, x + 22, cy + 62, w - 42, h1 - 74, items,
            size=19, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.30,
        )


def _pitfall_card(slide, x, y, w, h, num, title, trigger, wrong, right, motto, tone="pink"):
    """四栏结构化避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(
        slide, x + 22, y + 12, w - 44, num, title,
        tone=tone, r=17, num_size=16.5, title_size=22,
    )
    band_y = y + 58
    band_h = h - 72
    specs = [
        ("触发原因", trigger, "slate", 252),
        ("错误写法", wrong, "pink", 268),
        ("正确写法", right, "mint", 316),
        ("自检口诀", motto, "amber", 232),
    ]
    cx = x + 22
    gap = 12
    for label, body, btone, bw in specs:
        tn = T.TONES[btone]
        add_rect(slide, cx, band_y, bw, band_h, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_rect(slide, cx, band_y, bw, 30, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 18, bw, 12, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 30, label,
            size=16.5, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE,
            align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 34, bw - 20, band_h - 40, body,
            size=17, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE,
            align=PP_ALIGN.CENTER, line_spacing=1.28, code_color=tn["text"],
        )
        cx += bw + gap


def _mini_strip(slide, x, y, w, h, text, tone="white", size=17.5, align=PP_ALIGN.LEFT):
    tn = T.TONES[tone]
    add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["border"], border_w=1.3, radius=10)
    add_text(
        slide, x + 14, y + 4, w - 28, h - 8, text,
        size=size, color=tn["text"] if tone != "white" else T.TEXT,
        align=align, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0, code_color=tn["text"],
    )


def _cell_box(slide, cx, cy, size, text, tone="white", font_size=18, bold=False, radius=10):
    tn = T.TONES[tone]
    shp = add_rect(
        slide, cx - size / 2, cy - size / 2, size, size,
        fill=tn["fill"], border=tn["strong"] if tone != "white" else T.CARD_BORDER,
        border_w=2.0 if tone != "white" else 1.3, radius=radius,
    )
    tf = shp.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_mixed_runs(
        p, text, size_px=font_size,
        color=tn["text"] if tone != "white" else T.TEXT,
        bold=bold or (tone != "white"), latin_family=T.F_CODE,
    )


# =====================================================================
# Slide 01 · 封面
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · Pre-05 讲", tone="sky", size=17)

    add_text(
        s, 72, 206, 650, 144,
        "结构体、二维数组\n与零基础调试心法",
        size=54, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 370, 630, 36,
        "Struct, 2D Array & Debugging Mindset",
        size=21, color=T.PRIMARY, bold=False, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 422, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 636, 72,
        "Stage 0 先导收官课：从表格坐标到信息打包，\n掌握排查 Bug 四板斧，稳稳迈进正课第 01 讲。",
        size=21, color=T.TEXT_SUB, line_spacing=1.52,
    )

    add_chip(s, 72, 546, 178, 42, "二维行列坐标", tone="sky", size=17)
    add_chip(s, 264, 546, 178, 42, "struct 打包", tone="violet", size=17)
    add_chip(s, 456, 546, 178, 42, "调试四板斧", tone="mint", size=17)

    add_text(
        s, 72, 640, 640, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )

    # 右侧预览卡
    add_card(s, 738, 132, 476, 466, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(
        s, 768, 158, 416, 30, "本讲三大核心工具预览",
        size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 左上小网格 (2x2) + 右上 struct 包裹卡
    add_text(s, 770, 204, 180, 24, "二维数组 a[i][j]", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 796, 236,
        [["1", "0"], ["0", "1"]],
        cell_size=56, gap=6,
        highlights={(0, 0): "sky", (1, 1): "mint"},
        font_size=21,
    )

    add_text(s, 976, 204, 210, 24, "struct 包裹", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, 982, 236, 198, 118, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=1.8, radius=14)
    add_text(
        s, 996, 246, 170, 98,
        "Student\n`id` = 101\n`name` = \"Chen\"\n`score` = 95",
        size=16.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24,
        code_color=T.TONES["violet"]["text"],
    )

    # 中部箭头流程：调试四板斧
    add_line(s, 772, 384, 1180, 384, T.LINE, 1.4)
    add_text(s, 770, 398, 412, 26, "零基础调试四板斧", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_arrow(s, 862, 464, 882, 464, T.PRIMARY, 2.2)
    add_arrow(s, 970, 464, 990, 464, T.PRIMARY, 2.2)
    add_arrow(s, 1078, 464, 1098, 464, T.PRIMARY, 2.2)
    for lx, title, tone in [
        (774, "警告", "amber"),
        (882, "cerr", "sky"),
        (990, "样例", "violet"),
        (1098, "二分", "mint"),
    ]:
        add_flow_node(s, lx, 438, 88, 52, title, tone=tone, title_size=17.5)

    add_chip(s, 782, 528, 388, 40, "Stage 0 毕业  →  无缝衔接第 01 讲", tone="amber", size=16.5)


# =====================================================================
# Slide 02 · 学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你将带走 4 项硬核本领")

    cards = [
        ("01", "二维数组与坐标直觉", "分清行列 `(i, j)` 与数学 `(x, y)`，\n掌握转置映射与 4 邻居边界检查。", "sky", 64, 152),
        ("02", "结构体 `struct` 打包", "把编号、姓名、成绩捆成一件包裹，\n学会点访问、结构体数组与 `cmp`。", "violet", 656, 152),
        ("03", "字符数组与 `string`", "看懂 `char[]` 结尾 `'\\0'` 哨兵原理，\n熟练用 `string` 与 `getline` 读整行。", "amber", 64, 344),
        ("04", "零基础调试四板斧", "读懂编译警告、用 `cerr` 分流追踪，\n会造最小样例并二分注释定位 Bug。", "mint", 656, 344),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 168, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 24, 508, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_text(
            s, x + 78, y + 24 + rh + 12, 456, 76, desc,
            size=20, color=T.TEXT_SUB, line_spacing=1.46,
        )

    add_callout(
        s, 64, 544, T.CONTENT_W, 96,
        "4 个完整可编译 C++17 例题：矩阵转置亮灯 · 成绩表榜首 · 整行字符统计 · 埋雷调试实战\n"
        "每个程序均经 `g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 零警告验收。",
        tone="sky", size=19.5,
    )
    _ftr(s, 2)


# =====================================================================
# Slide 03 · 为什么需要二维数组
# =====================================================================
def slide_03_2d_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二维数组", "从一维队伍到二维表格：给每个格子双编号")

    add_card(s, 64, 152, 548, 372, tone="white", accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 496, "1", "一维数组：排成一列队伍", tone="sky", r=18, num_size=17, title_size=22.5)
    add_text(s, 92, 232, 492, 34, "只需 1 个下标 `i` 就能找到元素：", size=19, color=T.TEXT_SUB)
    add_array_strip(
        s, 92, 300, ["85", "92", "78", "95", "88"],
        cell_w=78, cell_h=56, gap=10,
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["white", "sky", "white", "mint", "white"],
        size=20, center_in=(92, 492), index_size=16,
    )
    add_bullets(
        s, 92, 386, 492, 118,
        [
            "适合存：一串成绩、一段气温、数列。",
            "痛点：遇到棋盘、座位表、像素图就懵了。",
        ],
        size=19.5, bullet_color=T.PRIMARY, space_after=10,
    )

    add_card(s, 668, 152, 548, 372, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 694, 174, 496, "2", "二维数组：教室座位矩阵", tone="mint", r=18, num_size=17, title_size=22.5)
    add_text(s, 696, 232, 492, 34, "声明：`int a[Maxn + 5][Maxn + 5];`", size=19, color=T.TEXT_SUB)
    add_grid(
        s, 796, 282,
        [["10", "20", "30", "40"], ["50", "60", "70", "80"], ["90", "15", "25", "35"]],
        cell_size=54, gap=6,
        highlights={(1, 2): "mint"},
        row_labels=["i=1", "i=2", "i=3"],
        col_labels=["j=1", "j=2", "j=3", "j=4"],
        font_size=18.5, label_size=16,
    )
    add_text(
        s, 696, 476, 492, 36,
        "第 2 行第 3 列  →  `a[2][3] == 70`",
        size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 552, T.CONTENT_W, 84,
        "记忆口诀：二维数组就是「**先报第几行，再报第几列**」；\n"
        "竞赛里统一开在**全局**（自动清零、不爆栈），两维容量都写成 `Maxn + 5` 防越界！",
        tone="amber", size=19.5,
    )
    _ftr(s, 3)


# =====================================================================
# Slide 04 · 原生行列坐标轴矢量图（防与数学 x,y 写反）
# =====================================================================
def slide_04_coords(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二维数组", "必看防错：程序行列 (i, j) ≠ 数学坐标 (x, y)")

    # 左卡：程序矩阵坐标系
    add_card(s, 64, 150, 560, 404, tone="white", accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 170, 508, "A", "程序矩阵：a[行 i][列 j]", tone="sky", r=18, num_size=17, title_size=22.5)

    # 先画网格底板，再画坐标轴箭头，再画标签
    ox, oy = 186, 286
    add_grid(
        s, ox, oy,
        [["11", "12", "13"], ["21", "22", "23"], ["31", "32", "33"]],
        cell_size=62, gap=6,
        highlights={(0, 0): "sky", (1, 2): "mint"},
        font_size=19,
    )
    # 向下行轴 i
    add_arrow(s, ox - 28, oy - 6, ox - 28, oy + 206, T.PRIMARY, 2.8)
    add_text(s, ox - 102, oy + 76, 68, 44, "行 i\n向下增", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.18)
    # 向右列轴 j
    add_arrow(s, ox - 6, oy - 28, ox + 214, oy - 28, T.TONES["mint"]["strong"], 2.8)
    add_text(s, ox + 220, oy - 44, 120, 32, "列 j 向右增", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    # 左上角标原点
    add_chip(s, ox + 220, oy + 8, 176, 36, "起点在左上 (1, 1)", tone="sky", size=16)
    add_chip(s, ox + 220, oy + 80, 176, 36, "a[2][3] = 23", tone="mint", size=16)
    add_text(s, 96, 502, 500, 36, "向下走：`i + 1`    向右走：`j + 1`", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右卡：数学平面直角坐标系
    add_card(s, 656, 150, 560, 404, tone="white", accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 682, 170, 508, "B", "数学平面直角坐标 (x, y)", tone="pink", r=18, num_size=17, title_size=22.5)

    mx, my = 768, 456
    # 浅辅助网格
    for k in (1, 2, 3):
        add_line(s, mx, my - k * 56, mx + 224, my - k * 56, T.LINE, 1.2, dash=True)
        add_line(s, mx + k * 56, my, mx + k * 56, my - 196, T.LINE, 1.2, dash=True)
    # 坐标轴箭头
    add_arrow(s, mx - 12, my, mx + 250, my, T.TONES["pink"]["strong"], 2.8)
    add_arrow(s, mx, my + 12, mx, my - 210, T.TONES["violet"]["strong"], 2.8)
    add_text(s, mx + 254, my - 16, 108, 32, "x 向右增", size=16.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, mx + 12, my - 216, 120, 32, "y 向上增", size=16.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    # 标点 (3, 2)
    px_pt, py_pt = mx + 3 * 56, my - 2 * 56
    add_circle(s, mx, my, 6, fill=T.TONES["pink"]["strong"])
    add_text(s, mx - 58, my + 10, 62, 26, "(0, 0)", size=16, color=T.TEXT_MUTED, latin_family=T.F_CODE, align=PP_ALIGN.RIGHT)
    add_circle(s, px_pt, py_pt, 8, fill=T.TONES["violet"]["strong"])
    add_chip(s, px_pt + 14, py_pt - 18, 134, 34, "(x=3, y=2)", tone="violet", size=16)
    add_text(s, 688, 502, 500, 36, "第一轴向右，第二轴向上（方向相反！）", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 576, T.CONTENT_W, 74,
        "铁律：写网格题时，**把 `i` 读作「行号」、`j` 读作「列号」**，千万别套用数学 `(x, y)` 顺手写成 `a[j][i]`！",
        tone="pink", size=19.5,
    )
    _ftr(s, 4)


# =====================================================================
# Slide 05 · 行优先内存平铺条带图
# =====================================================================
def slide_05_memory(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二维数组", "内存真相：二维数组按行平铺成一条长带")

    add_card(s, 64, 150, T.CONTENT_W, 206, tone="white", accent_left=T.PRIMARY)
    add_text(s, 96, 168, 440, 30, "逻辑视角：2 行 × 3 列（0 起点演示）", size=19.5, color=T.TEXT, bold=True)

    # 行 0（天蓝）与行 1（薄荷）
    add_grid(
        s, 118, 212,
        [["10", "20", "30"], ["40", "50", "60"]],
        cell_size=56, gap=8,
        highlights={(0, 0): "sky", (0, 1): "sky", (0, 2): "sky", (1, 0): "mint", (1, 1): "mint", (1, 2): "mint"},
        row_labels=["r=0", "r=1"],
        col_labels=["c=0", "c=1", "c=2"],
        font_size=19, label_size=16,
    )

    add_arrow(s, 430, 276, 526, 276, T.PRIMARY, 2.8)
    add_text(s, 430, 240, 96, 28, "按行展开", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, 550, 186, 634, 146, tone="sky", radius=14)
    add_text(s, 578, 204, 578, 28, "物理地址公式（0 起点，每行 m = 3 列）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 578, 246, 578, 66,
        "`a[r][c]` 的位置偏移 = `r × m + c`\n例：`a[1][2]` → `1 × 3 + 2 = 5`（第 6 格）",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )

    # 下方内存条带
    add_card(s, 64, 376, T.CONTENT_W, 190, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_text(s, 96, 392, 560, 30, "物理内存视角：6 个格子紧挨着排成一排", size=19.5, color=T.TEXT, bold=True)
    add_array_strip(
        s, 96, 460,
        ["10", "20", "30", "40", "50", "60"],
        cell_w=146, cell_h=60, gap=14,
        indices=["+0  a[0][0]", "+1  a[0][1]", "+2  a[0][2]", "+3  a[1][0]", "+4  a[1][1]", "+5  a[1][2]"],
        tones=["sky", "sky", "sky", "mint", "mint", "mint"],
        size=22, center_in=(96, 1088), index_size=16,
    )
    add_text(s, 140, 526, 460, 24, "第 0 行（连续 3 格）", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 640, 526, 460, 24, "第 1 行（紧接在后）", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(
        s, 64, 582, T.CONTENT_W, 68,
        "小收获：**外层枚举行 `i`、内层枚举列 `j`** 顺着内存连续读，速度比按列跳着读快得多！",
        tone="mint", size=19.5,
    )
    _ftr(s, 5)


# =====================================================================
# Slide 06 · 嵌套循环读入与输出模板
# =====================================================================
def slide_06_io2d(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二维数组", "嵌套循环模板：1 起点读写与整洁换行")

    add_code_box(
        s, 64, 152, 686, EX0_IO2D,
        title="io2d.cpp", hl_lines=[4, 8, 9, 13],
        size_px=18, line_h_px=27.5, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )

    _dual_cards(
        s, 772, 152, 444, 496, 18,
        ("1", "读写黄金三件套", [
            "全局开 `a[Maxn + 5][Maxn + 5]`。",
            "外层 `i = 1..n` 管行。",
            "内层 `j = 1..m` 管列。",
            "读入固定写 `cin >> a[i][j]`。",
        ], "sky"),
        ("2", "行末格式控制技巧", [
            "三目表达式：(条件 ? 值1 : 值2)。",
            "`j == m` 时输出 `'\\n'` 换行。",
            "否则输出 `' '` 空格分隔。",
            "绝不会多出奇怪的空行！",
        ], "mint"),
    )
    _ftr(s, 6)


# =====================================================================
# Slide 07 · 矩阵转置 (i, j) → (j, i) 对称映射图
# =====================================================================
def slide_07_transpose(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二维数组", "矩阵转置：把第 i 行第 j 列搬到第 j 行第 i 列")

    add_card(s, 64, 152, T.CONTENT_W, 344, tone="white", accent_top=T.PRIMARY)

    # 左：原矩阵 A (2 x 3)
    add_text(s, 88, 174, 320, 30, "原矩阵 A（2 行 × 3 列）", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_grid(
        s, 128, 224,
        [["1", "2", "3"], ["4", "5", "6"]],
        cell_size=68, gap=8,
        highlights={(0, 0): "slate", (0, 1): "sky", (0, 2): "violet", (1, 0): "amber", (1, 1): "mint", (1, 2): "pink"},
        row_labels=["i=1", "i=2"],
        col_labels=["j=1", "j=2", "j=3"],
        font_size=22, label_size=16,
    )

    # 中间映射箭头 + 公式胶囊
    add_arrow(s, 456, 316, 616, 316, T.PRIMARY, 3.0)
    add_chip(s, 458, 260, 156, 40, "(i, j) → (j, i)", tone="sky", size=17)
    add_text(s, 444, 332, 184, 52, "行列互换\n尺寸 2×3 → 3×2", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.28)

    # 右：转置矩阵 B (3 x 2)
    add_text(s, 650, 174, 300, 30, "转置矩阵 B（3 行, 2 列）", size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 686, 214,
        [["1", "4"], ["2", "5"], ["3", "6"]],
        cell_size=62, gap=8,
        highlights={(0, 0): "slate", (0, 1): "amber", (1, 0): "sky", (1, 1): "mint", (2, 0): "violet", (2, 1): "pink"},
        row_labels=["r=1", "r=2", "r=3"],
        col_labels=["c=1", "c=2"],
        font_size=21, label_size=16,
    )

    # 最右侧对应关系说明卡片
    add_card(s, 926, 206, 258, 252, tone="sky", radius=14)
    add_text(s, 944, 222, 222, 28, "同色格子一一搬家", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_bullets(
        s, 942, 260, 226, 186,
        [
            "`A[1][2] = 2` → `B[2][1]`",
            "`A[1][3] = 3` → `B[3][1]`",
            "`A[2][1] = 4` → `B[1][2]`",
            "`A[2][3] = 6` → `B[3][2]`",
        ],
        size=16.5, bullet_color=T.PRIMARY, space_after=10, line_spacing=1.25,
    )

    # 底部双卡：两种写法对比
    add_card(s, 64, 518, 560, 128, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_text(s, 90, 534, 510, 28, "写法 1：只输出不存（最省心）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    _mini_strip(s, 90, 572, 508, 52, "for j=1..m: for i=1..n: cout << a[i][j];", tone="mint", size=16.5)

    add_card(s, 656, 518, 560, 128, tone="white", accent_left=T.TONES["violet"]["strong"])
    add_text(s, 682, 534, 510, 28, "写法 2：另开新矩阵 b[][] 存结果", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    _mini_strip(s, 682, 572, 508, 52, "b[j][i] = a[i][j];  // 绝不原地覆盖 a!", tone="violet", size=16.5)
    _ftr(s, 7)


# =====================================================================
# Slide 08 · 4 邻居周边计数与边界检查图（铺路第 01 讲 dx/dy）
# =====================================================================
def slide_08_neighbors(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二维数组", "4 邻居扫描与边界保护（衔接第 01 讲 dx/dy）")

    # 左卡：4 方向严格等长等粗原生矢量箭头图
    add_card(s, 64, 152, 540, 404, tone="white", accent_left=T.PRIMARY)
    add_text(s, 90, 168, 488, 28, "中心 (r, c) 与上下左右 4 个邻居", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    cx, cy = 334, 378
    step = 132
    # 先画 4 条严格等长（从中心边缘外 3px 到邻居边缘外 3px）的原生箭头
    add_arrow(s, cx, cy - 33, cx, cy - step + 33, T.PRIMARY, 2.8)       # 上
    add_arrow(s, cx, cy + 33, cx, cy + step - 33, T.PRIMARY, 2.8)       # 下
    add_arrow(s, cx - 33, cy, cx - step + 33, cy, T.PRIMARY, 2.8)       # 左
    add_arrow(s, cx + 33, cy, cx + step - 33, cy, T.PRIMARY, 2.8)       # 右

    # 再画中心与 4 邻居方块（确保箭头在底层）
    _cell_box(s, cx, cy, 60, "r, c", tone="sky", font_size=16.5, bold=True)
    _cell_box(s, cx, cy - step, 62, "r-1,c", tone="mint", font_size=16)
    _cell_box(s, cx, cy + step, 62, "r+1,c", tone="mint", font_size=16)
    _cell_box(s, cx - step, cy, 62, "r,c-1", tone="mint", font_size=16)
    _cell_box(s, cx + step, cy, 62, "r,c+1", tone="mint", font_size=16)

    # 方向标签（全部落在开放净空里，零压线、零碰框）
    add_text(s, cx + 14, cy - step / 2 - 14, 108, 28, "上 (-1, 0)", size=16, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, cx + 14, cy + step / 2 - 14, 108, 28, "下 (+1, 0)", size=16, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, cx - step / 2 - 38, cy + 12, 76, 42, "左\n(0, -1)", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.10)
    add_text(s, cx + step / 2 - 38, cy + 12, 76, 42, "右\n(0, +1)", size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.10)

    # 右上：边界检查示意（角上格子 (1, 1)）
    add_card(s, 630, 152, 586, 212, tone="white", accent_left=T.TONES["pink"]["strong"])
    add_text(s, 656, 170, 534, 28, "为什么必须先判越界？以左上角 (1, 1) 为例", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_grid(
        s, 686, 218,
        [["1,1", "1,2"], ["2,1", "2,2"]],
        cell_size=56, gap=6,
        highlights={(0, 0): "amber", (0, 1): "mint", (1, 0): "mint"},
        font_size=16.5,
    )
    add_line(s, 676, 208, 818, 208, T.TONES["pink"]["strong"], 3.0, dash=True)
    add_line(s, 676, 208, 676, 344, T.TONES["pink"]["strong"], 3.0, dash=True)
    add_bullets(
        s, 846, 216, 344, 134,
        [
            "向上 `(0, 1)` → **出界**！",
            "向左 `(1, 0)` → **出界**！",
            "只剩右 `(1, 2)` 和下 `(2, 1)` 合法。",
        ],
        size=18, bullet_color=T.TONES["pink"]["strong"], space_after=8,
    )

    # 右下：方向数组表格（预告第 01 讲）
    add_card(s, 630, 384, 586, 172, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_text(s, 656, 398, 534, 28, "方向偏移数组 `dr[4]`、`dc[4]`（第 01 讲直接升级为 8 方向）", size=17.5, color=T.TONES["mint"]["text"], bold=True)
    add_table(
        s, 656, 434, 534, 108,
        ["编号 d", "0（上）", "1（下）", "2（左）", "3（右）"],
        [
            ["dr[d]", "-1", "+1", "0", "0"],
            ["dc[d]", "0", "0", "-1", "+1"],
        ],
        col_widths=[118, 104, 104, 104, 104],
        header_size=16.5, cell_size=17,
        aligns=[PP_ALIGN.CENTER] * 5,
        col_code=[True] * 5,
    )

    add_callout(
        s, 64, 580, T.CONTENT_W, 70,
        "安全访问模板：`if (inGrid(nr, nc) && a[nr][nc] == 1)` —— **短路求值**保证出界时不读数组！",
        tone="sky", size=19.5,
    )
    _ftr(s, 8)


# =====================================================================
# Slide 09 · 例题 1 题意与手算推演
# =====================================================================
def slide_09_ex1_prob(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 例题 1", "矩阵转置与 4 邻居亮灯计数：题意与手算")

    add_card(s, 64, 152, 540, 232, tone="white", accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 172, 488, "题", "题目要求（n, m ≤ 100）", tone="sky", r=18, num_size=16.5, title_size=22)
    add_bullets(
        s, 92, 224, 484, 144,
        [
            "输入 `n × m` 网格，`1` 表示亮灯，`0` 表示灭灯。",
            "先输出它的 **`m × n` 转置矩阵**。",
            "再输出 `n × m` 矩阵：每格**上下左右**亮灯数。",
        ],
        size=19, bullet_color=T.PRIMARY, space_after=10,
    )

    add_card(s, 64, 404, 540, 240, tone="white", accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 90, 424, 488, "析", "样例输入（2 行 3 列）", tone="amber", r=18, num_size=16.5, title_size=22)
    add_grid(
        s, 178, 478,
        [["1", "0", "1"], ["0", "1", "0"]],
        cell_size=56, gap=8,
        highlights={(0, 0): "amber", (0, 2): "amber", (1, 1): "amber"},
        row_labels=["i=1", "i=2"],
        col_labels=["j=1", "j=2", "j=3"],
        font_size=20, label_size=16,
    )
    add_text(s, 424, 502, 160, 84, "黄色 = 亮灯 (1)\n白色 = 灭灯 (0)", size=17, color=T.TEXT_SUB, line_spacing=1.5)

    # 右侧输出核对卡
    add_card(s, 632, 152, 584, 492, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 658, 172, 532, "答", "手算核对两份输出矩阵", tone="mint", r=18, num_size=16.5, title_size=22)

    add_text(s, 666, 232, 230, 28, "输出 1：转置 (3 × 2)", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 704, 272,
        [["1", "0"], ["0", "1"], ["1", "0"]],
        cell_size=56, gap=7,
        highlights={(0, 0): "sky", (1, 1): "sky", (2, 0): "sky"},
        row_labels=["r=1", "r=2", "r=3"],
        col_labels=["c=1", "c=2"],
        font_size=20, label_size=16,
    )

    add_text(s, 922, 232, 272, 28, "输出 2：4 邻亮灯数 (2 × 3)", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 944, 294,
        [["0", "3", "0"], ["2", "0", "2"]],
        cell_size=56, gap=7,
        highlights={(0, 1): "mint", (1, 0): "mint", (1, 2): "mint"},
        row_labels=["i=1", "i=2"],
        col_labels=["j=1", "j=2", "j=3"],
        font_size=20, label_size=16,
    )

    add_callout(
        s, 660, 496, 528, 118,
        "逐格检查 `(1, 2)`（值为 `0`）：\n"
        "左 `(1,1)=1`、右 `(1,3)=1`、下 `(2,2)=1`、上越界\n"
        "合计 **3 盏亮灯**，与输出 2 第一行中间完全一致！",
        tone="mint", size=17.5,
    )
    _ftr(s, 9)


# =====================================================================
# Slide 10 · 例题 1 代码 (1/2)
# =====================================================================
def slide_10_ex1_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 例题 1", "矩阵转置与亮灯计数 · 代码 (1/2)")

    add_code_box(
        s, 64, 152, 706, EX1_MATRIX_P1,
        title="ex1_matrix.cpp (1/2)", hl_lines=[5, 6, 8],
        size_px=17.5, line_h_px=27, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )

    _dual_cards(
        s, 790, 152, 426, 482, 18,
        ("1", "全局声明与方向数组", [
            "`Maxn = 100`，开 `+ 5` 缓冲。",
            "`dr`/`dc` 用 `r`=行、`c`=列命名。",
            "上(-1,0) 下(1,0) 左(0,-1) 右(0,1)。",
        ], "sky"),
        ("2", "边界守卫 `inGrid`", [
            "1 起点网格合法范围：`1..n` 和 `1..m`。",
            "封装成小函数，主循环清爽好读。",
            "杜绝手抖把 `m` 写成 `n`！",
        ], "mint"),
    )
    _ftr(s, 10)


# =====================================================================
# Slide 11 · 例题 1 代码 (2/2)
# =====================================================================
def slide_11_ex1_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 例题 1", "矩阵转置与亮灯计数 · 代码 (2/2)")

    add_code_box(
        s, 64, 146, 720, EX1_MATRIX_P2,
        title="ex1_matrix.cpp (2/2)", hl_lines=[1, 2, 11],
        size_px=17.5, line_h_px=25.5, head_h=CB_HEAD, pad_y=10, start_ln=16, title_size=CB_TIT,
    )

    _dual_cards(
        s, 804, 146, 412, 484, 18,
        ("1", "第 16–18 行：转置输出", [
            "外层 `j` 从 `1` 到 `m`（新行）。",
            "内层 `i` 从 `1` 到 `n`（新列）。",
            "原封不动输出 `a[i][j]` 即为转置。",
        ], "violet"),
        ("2", "第 25–27 行：安全计数", [
            "先判 `inGrid`，再读 `a[nr][nc]`。",
            "边界测试 `1×1`：4 个方向全越界。",
            "输出转置 `1` 与亮灯数 `0` √",
        ], "amber"),
    )
    _ftr(s, 11)


# =====================================================================
# Slide 12 · 结构体痛点引入
# =====================================================================
def slide_12_struct_why(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 结构体", "痛点：散装多个数组，排序时极易张冠李戴")

    # 左卡：散装数组
    add_card(s, 64, 152, 560, 390, tone="white", accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 172, 508, "×", "散装数组（容易错位！）", tone="pink", r=18, num_size=17, title_size=22.5)
    add_text(s, 94, 228, 500, 30, "想把成绩按从高到低排：", size=18.5, color=T.TEXT_SUB)
    for ly, name, vals, tone in [
        (288, "id[]", ["103", "101", "105"], "slate"),
        (370, "name[]", ["Lin", "Chen", "Wang"], "slate"),
        (452, "score[]", ["92", "95", "88"], "pink"),
    ]:
        add_text(s, 86, ly + 10, 96, 30, name, size=17, color=T.TEXT, bold=True, latin_family=T.F_CODE, align=PP_ALIGN.RIGHT)
        add_array_strip(s, 196, ly, vals, cell_w=112, cell_h=48, gap=12, tones=[tone, tone, tone], size=18.5)
    add_text(s, 94, 506, 500, 28, "只排了 `score[]`，陈同学的 95 分安到林同学头上了！", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 右卡：结构体打包
    add_card(s, 656, 152, 560, 390, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 172, 508, "√", "结构体：把同一个人的信息捆成一包", tone="mint", r=18, num_size=17, title_size=22.5)
    add_text(s, 686, 228, 500, 30, "交换两个人 = 整件包裹一起搬家：", size=18.5, color=T.TEXT_SUB)

    for idx, (sid, sname, sc, tone) in enumerate([
        ("101", "Chen", "95", "mint"),
        ("103", "Lin", "92", "sky"),
        ("105", "Wang", "88", "white"),
    ]):
        by = 278 + idx * 78
        tn = T.TONES[tone]
        add_rect(s, 696, by, 480, 62, fill=tn["fill"], border=tn["strong"], border_w=1.6, radius=12)
        add_text(
            s, 718, by + 12, 436, 38,
            f"包裹 stu[{idx + 1}]：  `{sid}`   ·   `{sname}`   ·   `{sc}` 分",
            size=19, color=tn["text"] if tone != "white" else T.TEXT,
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )

    add_callout(
        s, 64, 568, T.CONTENT_W, 76,
        "核心思想：`struct` 允许我们**发明一种新的复合类型**，把相关的多个变量绑成一个整体！",
        tone="violet", size=20,
    )
    _ftr(s, 12)


# =====================================================================
# Slide 13 · struct 定义与打包示意卡片
# =====================================================================
def slide_13_struct_def(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 结构体", "定义 struct Student：给包裹写一份设计图纸")

    # 左：代码框
    def_code = [
        "struct Student",
        "{",
        "    int id;        // 学号",
        "    string name;   // 姓名",
        "    int score;     // 分数",
        "};  // 千万别漏掉最后的分号!",
    ]
    add_code_box(
        s, 64, 160, 600, def_code,
        title="struct_def.cpp", hl_lines=[1, 6],
        size_px=18.5, line_h_px=31, head_h=CB_HEAD, pad_y=16, title_size=CB_TIT,
    )

    add_card(s, 64, 446, 600, 188, tone="white", accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 90, 464, 548, "!", "初学者必记 3 个语法细节", tone="amber", r=17, num_size=16.5, title_size=21.5)
    add_bullets(
        s, 90, 514, 548, 108,
        [
            "结尾 `};` 必须带**分号**，忘写会编译报错。",
            "定义好后，`Student` 就能像 `int` 一样声明变量。",
            "成员类型可以混搭：`int`、`double`、`string`、数组。",
        ],
        size=18.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.28,
    )

    # 右：包裹拆解原生图示
    add_card(s, 694, 160, 522, 474, tone="white", accent_top=T.TONES["violet"]["strong"])
    add_text(s, 720, 174, 470, 30, "一件 `Student` 包裹的内部结构", size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, line_spacing=1.0)

    # 大包裹外框
    add_rect(s, 756, 242, 398, 280, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.2, radius=18)
    add_chip(s, 846, 224, 218, 34, "变量名：a", tone="violet", size=16.5)

    for idx, (field, ftype, val, tone) in enumerate([
        ("a.id", "int", "101", "sky"),
        ("a.name", "string", "\"Chen\"", "mint"),
        ("a.score", "int", "95", "amber"),
    ]):
        fy = 282 + idx * 72
        tn = T.TONES[tone]
        add_rect(s, 782, fy, 346, 56, fill=T.WHITE, border=tn["strong"], border_w=1.8, radius=12)
        add_chip(s, 796, fy + 11, 104, 34, ftype, tone=tone, size=16)
        add_text(s, 912, fy + 8, 120, 40, field, size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 1034, fy + 8, 82, 40, val, size=18.5, color=tn["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(
        s, 726, 540, 458, 72,
        "用点运算符 `.` 拆包裹：\n`a.score = 98;`  等价于修改 `a` 的分数",
        tone="sky", size=18,
    )
    _ftr(s, 13)


# =====================================================================
# Slide 14 · 结构体数组与初始化
# =====================================================================
def slide_14_struct_array(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 结构体", "结构体数组：一排打包好的学生档案柜")

    add_card(s, 64, 152, T.CONTENT_W, 250, tone="white", accent_left=T.PRIMARY)
    add_text(s, 96, 170, 960, 30, "声明：`Student stu[Maxn + 5];`（推荐写全局，成员自动默认初始化）", size=20, color=T.TEXT, bold=True)

    # 4 个并排打包格子
    items = [
        ("stu[1]", "103", "Lin", "92", "sky"),
        ("stu[2]", "101", "Chen", "95", "mint"),
        ("stu[3]", "105", "Wang", "88", "violet"),
        ("stu[4]", "0", "\"\"", "0", "slate"),
    ]
    cw, gap = 250, 22
    sx = 96
    for idx, (label, sid, sname, sc, tone) in enumerate(items):
        bx = sx + idx * (cw + gap)
        tn = T.TONES[tone]
        add_text(s, bx, 218, cw, 26, label, size=17.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
        add_rect(s, bx, 250, cw, 126, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=14)
        add_text(
            s, bx + 16, 262, cw - 32, 102,
            f"id    : {sid}\nname  : {sname}\nscore : {sc}",
            size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.35,
        )

    # 底部双卡：读入与赋值语法
    add_card(s, 64, 426, 560, 214, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 90, 446, 508, "1", "读入与整体初始化", tone="mint", r=17, num_size=16.5, title_size=22)
    add_bullets(
        s, 92, 496, 504, 130,
        [
            "逐字段读入：`cin >> stu[i].id >> stu[i].score;`",
            "花括号整体赋值：`stu[1] = {101, \"Chen\", 95};`",
            "交换两人：`swap(stu[1], stu[2]);` 一行搞定！",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=10,
    )

    add_card(s, 656, 426, 560, 214, tone="white", accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 682, 446, 508, "2", "常见写法对照", tone="amber", r=17, num_size=16.5, title_size=22)
    add_table(
        s, 682, 494, 508, 126,
        ["操作", "正确写法"],
        [
            ["修改第 2 人分数", "stu[2].score = 100;"],
            ["整体拷贝备份", "Student best = stu[1];"],
        ],
        col_widths=[196, 312],
        header_size=17, cell_size=17,
        col_code=[False, True],
    )
    _ftr(s, 14)


# =====================================================================
# Slide 15 · 结构体比较函数 cmp 初窥（绝不写 <=）
# =====================================================================
def slide_15_struct_cmp(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 结构体", "多关键字比较函数 cmp：排序规则你说了算")

    cmp_code = [
        "bool cmp(const Student &x, const Student &y)",
        "{",
        "    if (x.score != y.score)      // 先比分数",
        "        return x.score > y.score; // 分高在前",
        "    return x.id < y.id;           // 同分学号小在前",
        "}",
        "// 1 起点数组排序调用：",
        "sort(stu + 1, stu + n + 1, cmp);",
    ]
    add_code_box(
        s, 64, 154, 710, cmp_code,
        title="cmp_demo.cpp", hl_lines=[3, 4, 5, 8],
        size_px=18, line_h_px=30, head_h=CB_HEAD, pad_y=14, title_size=CB_TIT,
    )

    _dual_cards(
        s, 794, 154, 422, 344, 16,
        ("1", "怎么读懂 `cmp(x, y)`？", [
            "问：`x` 是否排在 `y` 前面？",
            "`true` → 在前；`false` → 不在前。",
        ], "sky"),
        ("2", "铁律：严格弱序（禁 `<=`）", [
            "只写 `<` 或 `>`，**禁 `<=` / `>=`**。",
            "相等返回 `true` 会导致崩溃！",
        ], "pink"),
    )

    add_callout(
        s, 64, 518, T.CONTENT_W, 126,
        "自检方法：把 `x` 和 `y` 换成**完全相同的两个人**代入 `cmp(x, x)`：\n"
        "分数相同 → 走第 5 行 `x.id < x.id` → 返回 **`false`**！√\n"
        "如果误写成 `x.id <= y.id`，`cmp(x, x)` 返回 `true`，就会违反 C++ `sort` 的严格弱序要求（可能 RE）！",
        tone="amber", size=19,
    )
    _ftr(s, 15)


# =====================================================================
# Slide 16 · 例题 2 题意与同分规则
# =====================================================================
def slide_16_ex2_prob(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 2", "学生成绩表与榜首查询：题意与排序规则")

    add_card(s, 64, 152, 548, 304, tone="white", accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 496, "题", "输入与输出要求（n ≤ 1000）", tone="sky", r=18, num_size=16.5, title_size=22)
    add_bullets(
        s, 92, 228, 492, 206,
        [
            "第 1 行：整数 `n`，表示学生人数。",
            "接下来 `n` 行：每行 `id name score`。",
            "排名规则：**分数高者在前**；同分则**学号小者在前**。",
            "输出前 `min(n, 3)` 名（注意 `n < 3`）。",
        ],
        size=19, bullet_color=T.PRIMARY, space_after=11,
    )

    add_card(s, 640, 152, 576, 304, tone="white", accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 666, 174, 524, "例", "样例输入（5 名学生，含两对同分）", tone="violet", r=18, num_size=16.5, title_size=22)
    add_table(
        s, 666, 226, 524, 212,
        ["序号", "学号 id", "姓名 name", "分数 score"],
        [
            ["1", "103", "Lin", "92"],
            ["2", "101", "Chen", "95"],
            ["3", "105", "Wang", "88"],
            ["4", "102", "Zhou", "95"],
            ["5", "104", "Wu", "92"],
        ],
        col_widths=[90, 130, 154, 150],
        header_size=17, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER] * 4,
        row_tones=[None, "mint", None, "sky", None],
        col_code=[True, True, False, True],
    )

    add_card(s, 64, 480, T.CONTENT_W, 160, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 496, 360, 30, "预期输出（前 3 名）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    _mini_strip(s, 92, 536, 340, 82, "101 Chen 95\n102 Zhou 95\n103 Lin 92", tone="mint", size=17.5)
    add_bullets(
        s, 464, 534, 720, 92,
        [
            "Chen(95) 与 Zhou(95) 同分 → `101 < 102`，Chen 第 1，Zhou 第 2。",
            "Lin(92) 与 Wu(92) 同分 → `103 < 104`，Lin 抢下第 3 名！",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=10,
    )
    _ftr(s, 16)


# =====================================================================
# Slide 17 · 例题 2 代码 (1/2)
# =====================================================================
def slide_17_ex2_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 2", "学生成绩表结构体 · 代码 (1/2)")

    add_code_box(
        s, 64, 152, 706, EX2_STRUCT_P1,
        title="ex2_struct.cpp (1/2)", hl_lines=[4, 9, 10, 13, 14],
        size_px=17.5, line_h_px=27, head_h=CB_HEAD, pad_y=CB_PAD, title_size=CB_TIT,
    )

    _dual_cards(
        s, 790, 152, 426, 482, 18,
        ("1", "定义并顺手开数组", [
            "在 `}` 后直接写 `stu[Maxn + 5];`。",
            "竞赛高频写法，干净利落。",
            "提醒：别忘了最后那个 `;`。",
        ], "violet"),
        ("2", "`const Student &x` 是什么？", [
            "按引用传参，避免整份复制 `string`。",
            "加 `const` 承诺比较时不偷改数据。",
            "严格使用 `>` 与 `<`，零崩溃。",
        ], "sky"),
    )
    _ftr(s, 17)


# =====================================================================
# Slide 18 · 例题 2 代码 (2/2)
# =====================================================================
def slide_18_ex2_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 2", "学生成绩表结构体 · 代码 (2/2)")

    add_code_box(
        s, 64, 156, 706, EX2_STRUCT_P2,
        title="ex2_struct.cpp (2/2)", hl_lines=[6, 7, 8],
        size_px=17.5, line_h_px=28, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=16, title_size=CB_TIT,
    )

    _dual_cards(
        s, 790, 156, 426, 444, 18,
        ("1", "排序区间左闭右开", [
            "1 起点：\n`sort(stu+1, stu+n+1, cmp);`",
            "只排 `[1, n]`，别忘了 `+ n + 1`！",
            "`min(n, 3)` 防止 `n = 1` 时多打印。",
        ], "mint"),
        ("2", "如果只要第 1 名？", [
            "不必排序，扫一遍打擂台 `O(n)` 即可！",
            "`Student best = stu[1];`",
            "`if (cmp(stu[i], best))`\n`    best = stu[i];`",
        ], "amber"),
    )
    _ftr(s, 18)


# =====================================================================
# Slide 19 · 例题 2 样例走查表（打擂台求榜首过程）
# =====================================================================
def slide_19_ex2_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 2", "手推走查：打擂台求榜首，每一步谁占第一？")

    add_table(
        s, 64, 162, T.CONTENT_W, 344,
        ["轮次 i", "当前学生 stu[i]", "调用 cmp(stu[i], best)", "是否替换 best", "本轮结束后的 best"],
        [
            ["初始", "103 Lin (92)", "直接设为擂主", "初始化", "103 Lin (92)"],
            ["2", "101 Chen (95)", "95 != 92 → 95 > 92 (true)", "√ 替换", "101 Chen (95)"],
            ["3", "105 Wang (88)", "88 != 95 → 88 > 95 (false)", "保持", "101 Chen (95)"],
            ["4", "102 Zhou (95)", "同分 → 102 < 101 (false)", "保持", "101 Chen (95)"],
            ["5", "104 Wu (92)", "92 != 95 → 92 > 95 (false)", "保持", "101 Chen (95)"],
        ],
        col_widths=[108, 224, 340, 178, 302],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["slate", "mint", None, "amber", None],
    )

    add_callout(
        s, 64, 538, T.CONTENT_W, 98,
        "学会复用 `cmp` 的威力：同一份规则函数，既能交给 `sort` 排全班，也能放进 `if (cmp(stu[i], best))` 打擂台！\n"
        "逻辑只写一次，**永远不会出现“排序规则”与“榜首规则”前后矛盾的 Bug**。",
        tone="sky", size=19.5,
    )
    _ftr(s, 19)


# =====================================================================
# Slide 20 · char[] 结尾 '\0' 哨兵格子图
# =====================================================================
def slide_20_char_null(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 字符串入门", "C 风格字符数组 char[] 的秘密：结尾 '\\0' 哨兵")

    add_card(s, 64, 152, T.CONTENT_W, 240, tone="white", accent_left=T.TONES["pink"]["strong"])
    add_text(s, 96, 170, 960, 30, "`char s[6] = \"Hi!\";` 在内存里占了 **4 格有效 + 2 格闲置**：", size=20, color=T.TEXT, bold=True)

    add_array_strip(
        s, 96, 250,
        ["'H'", "'i'", "'!'", "'\\0'", "?", "?"],
        cell_w=146, cell_h=68, gap=14,
        indices=["s[0]", "s[1]", "s[2]", "s[3] 哨兵", "s[4]", "s[5]"],
        tones=["sky", "sky", "sky", "pink", "slate", "slate"],
        size=22, center_in=(96, 1088), index_size=16.5,
    )
    add_text(
        s, 96, 336, 1088, 36,
        "`cout << s` 和 `strlen(s)` 都是从 `s[0]` 一直扫，**直到撞见 `'\\0'`（ASCII 码 0）才停！**",
        size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 416, 560, 224, tone="white", accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 436, 508, "!", "为什么容易翻车？", tone="pink", r=17, num_size=16.5, title_size=22)
    add_bullets(
        s, 92, 488, 504, 134,
        [
            "存 `n` 个字符，至少要开 **`n + 1`** 格（留给 `'\\0'`）。",
            "若忘了留那 1 格，输出会一直往后乱读垃圾！",
            "`strlen(s)` 放在 `for` 条件里可能变成 `O(n^{2})`！",
        ],
        size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=8,
    )

    add_card(s, 656, 416, 560, 224, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 436, 508, "√", "std::string 为什么更省心？", tone="mint", r=17, num_size=16.5, title_size=22)
    add_array_strip(
        s, 690, 514, ["'H'", "'i'", "'!'"],
        cell_w=88, cell_h=52, gap=8,
        indices=["s[0]", "s[1]", "s[2]"],
        tones=["mint", "mint", "mint"],
        size=20, index_size=16,
    )
    add_chip(s, 982, 518, 206, 44, "s.size() == 3  O(1)", tone="mint", size=16.5)
    add_text(s, 684, 584, 504, 34, "自动管长度、自动扩容，初学首选 `string`！", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    _ftr(s, 20)


# =====================================================================
# Slide 21 · char[] vs std::string 对比表
# =====================================================================
def slide_21_char_vs_str(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 字符串入门", "一张表分清 char[] 与 std::string 怎么选")

    add_table(
        s, 64, 158, T.CONTENT_W, 386,
        ["对比维度", "char s[Maxn + 5]（C 风格）", "std::string s（C++ 首选）"],
        [
            ["长度管理", "靠末尾 `'\\0'` 标记，需多开 1 格", "自带长度，随时自动扩容"],
            ["求长度速度", "`strlen(s)` 每次 `O(n)` 扫到 `'\\0'`", "`s.size()` 直接 `O(1)` 取出"],
            ["拼接操作", "`strcat` 容易越界", "直接写 `s = a + b;` 清晰直观"],
            ["判等与比大小", "需 `strcmp(a, b) == 0`", "直接 `a == b`、`a < b`（字典序）"],
            ["适用场景", "老模板、`scanf(\"%s\", s + 1)` 1 起点", "绝大多数入门与竞赛字符串题"],
        ],
        col_widths=[216, 468, 468],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(
        s, 64, 572, T.CONTENT_W, 72,
        "零基础建议：**默认用 `std::string`**；遇到超大规模 `10^{6}` 读入或 1 起点下标，第 02 讲再练 `char[]`。",
        tone="sky", size=19.5,
    )
    _ftr(s, 21)


# =====================================================================
# Slide 22 · std::string 高频接口
# =====================================================================
def slide_22_string_api(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 字符串入门", "std::string 最常用的 4 个顺手工具")

    cards = [
        ("1", "s.size() 取长度", "`string s = \"algo\";`\n`int len = (int)s.size();`\n结果是 `4`。强转 `int` 可消除有符号/无符号警告！", "sky", 64, 156),
        ("2", "+ 与 += 拼接", "`string a = \"Hi\", b = \"!\";`\n`a += \" \";`\n`string c = a + b;` → `\"Hi !\"`", "mint", 656, 156),
        ("3", "下标 s[i] 遍历", "默认 **0 起点**：`0 .. s.size() - 1`。\n`s[0]` 是首字符，\n`s[s.size() - 1]` 是末尾字符。", "violet", 64, 366),
        ("4", "ASCII 区间判断", "大写：`'A' <= c && c <= 'Z'`\n小写：`'a' <= c && c <= 'z'`\n数字：`'0' <= c && c <= '9'`", "amber", 656, 366),
    ]
    for num, title, body, tone, x, y in cards:
        add_card(s, x, y, 560, 186, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(s, x + 24, y + 20, 512, num, title, tone=tone, r=18, num_size=17, title_size=22.5)
        add_text(
            s, x + 74, y + 20 + rh + 12, 464, 96, body,
            size=19, color=T.TEXT, line_spacing=1.42, code_color=T.TONES[tone]["text"],
        )

    add_callout(
        s, 64, 578, T.CONTENT_W, 68,
        "小提示：字符用**单引号** `'a'`，字符串用**双引号** `\"a\"`，两者类型完全不同，切勿混写！",
        tone="pink", size=19.5,
    )
    _ftr(s, 22)


# =====================================================================
# Slide 23 · cin >> s vs getline(cin, s) 缓冲区吞换行图解
# =====================================================================
def slide_23_getline(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 字符串入门", "读入大坑：cin >> s 与 getline 读整行")

    add_card(s, 64, 152, 560, 200, tone="white", accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 170, 508, "A", "cin >> s（遇空白就停）", tone="sky", r=17, num_size=16.5, title_size=21.5)
    add_bullets(
        s, 92, 220, 504, 120,
        [
            "自动跳过开头空格/回车。",
            "遇到**空格、Tab 或回车**立即停止。",
            "输入 `Hi C++` → 只读到 `\"Hi\"`！",
        ],
        size=18.5, bullet_color=T.PRIMARY, space_after=8,
    )

    add_card(s, 656, 152, 560, 200, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 682, 170, 508, "B", "getline(cin, s)（读整行）", tone="mint", r=17, num_size=16.5, title_size=21.5)
    add_bullets(
        s, 684, 220, 504, 120,
        [
            "一直读到**回车 `'\\n'`** 为止（丢弃回车）。",
            "保留中间的所有**空格与标点**！",
            "输入 `Hi C++` → 完整读到 `\"Hi C++\"`！",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=8,
    )

    # 下方输入缓冲区吞换行图示
    add_card(s, 64, 376, T.CONTENT_W, 190, tone="white", accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 392, 1088, 28, "混用大坑现场：`cin >> n;` 后直接接 `getline(cin, s);`", size=19.5, color=T.TONES["amber"]["text"], bold=True)

    add_array_strip(
        s, 96, 464,
        ["'3'", "'\\n'", "'H'", "'i'", "' '", "'C'"],
        cell_w=104, cell_h=54, gap=10,
        indices=["读给 n", "残留回车!", "未读", "未读", "未读", "未读"],
        tones=["sky", "pink", "slate", "slate", "slate", "slate"],
        size=20, index_size=16,
    )
    add_arrow(s, 788, 491, 836, 491, T.TONES["pink"]["strong"], 2.6)
    add_rect(s, 846, 444, 342, 94, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.8, radius=12)
    add_text(
        s, 862, 456, 310, 70,
        "`getline` 撞见残留 `'\\n'`\n结果 `s` 读成**空串 `\"\"`**！",
        size=18, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
    )

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "急救药方：先 `cin >> n;` 再 `getline` 时，中间加一行 **`cin.ignore();`** 吃掉残留回车！",
        tone="mint", size=19,
    )
    _ftr(s, 23)


# =====================================================================
# Slide 24 · 例题 3 题意与样例手算
# =====================================================================
def slide_24_ex3_prob(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 3", "整行字符分类统计与拼接：题意与手算")

    add_card(s, 64, 152, 548, 286, tone="white", accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 496, "题", "题目要求", tone="sky", r=18, num_size=16.5, title_size=22)
    add_bullets(
        s, 92, 228, 492, 190,
        [
            "输入一行字符串（可能包含**空格、符号、甚至空行**）。",
            "第 1 行输出：**字母数  数字数  空格数**。",
            "第 2 行输出：**总长度** 和拼接串 `[原串]`。",
        ],
        size=19, bullet_color=T.PRIMARY, space_after=12,
    )

    add_card(s, 640, 152, 576, 286, tone="white", accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 666, 174, 524, "例", "样例输入：`Hi C++ 2026!`", tone="amber", r=18, num_size=16.5, title_size=22)
    add_table(
        s, 666, 228, 524, 188,
        ["类别", "命中的字符", "计数"],
        [
            ["字母", "`H`, `i`, `C`", "3"],
            ["数字", "`2`, `0`, `2`, `6`", "4"],
            ["空格", "两个 `' '`", "2"],
            ["其他", "`+`, `+`, `!`（不计入上面三类）", "3"],
        ],
        col_widths=[108, 326, 90],
        header_size=17, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_card(s, 64, 464, T.CONTENT_W, 176, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 482, 480, 28, "逐格验证总长度：`3 + 4 + 2 + 3 = 12`", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    _mini_strip(s, 92, 524, 520, 88, "3 4 2\n12 [Hi C++ 2026!]", tone="mint", size=19)
    add_text(s, 644, 524, 540, 88, "空行边界自检：输入为空时\n输出 `0 0 0` 和 `0 []`，不会越界！", size=18.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)
    _ftr(s, 24)


# =====================================================================
# Slide 25 · 例题 3 代码 (1/2)
# =====================================================================
def slide_25_ex3_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 3", "整行字符分类统计 · 代码 (1/2)")

    add_code_box(
        s, 64, 158, 706, EX3_STRING_P1,
        title="ex3_string.cpp (1/2)", hl_lines=[6, 8],
        size_px=18, line_h_px=31, head_h=CB_HEAD, pad_y=16, title_size=CB_TIT,
    )

    _dual_cards(
        s, 790, 158, 426, 404, 18,
        ("1", "为什么用 `getline`？", [
            "题目输入含空格，用 `cin >> s` 会截断！",
            "`getline(cin, s)` 一次读完整行。",
        ], "sky"),
        ("2", "为什么要写 `(int)s.size()`？", [
            "`s.size()` 返回无符号整数 `size_t`。",
            "强转 `int` 消除 `-Wsign-compare` 警告！",
        ], "amber"),
    )

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "小技巧：把 `let, dig, spa` 全在循环前清零，是防止局部变量「垃圾值」的好习惯！",
        tone="mint", size=19,
    )
    _ftr(s, 25)


# =====================================================================
# Slide 26 · 例题 3 代码 (2/2)
# =====================================================================
def slide_26_ex3_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 3", "整行字符分类统计 · 代码 (2/2)")

    add_code_box(
        s, 64, 154, 706, EX3_STRING_P2,
        title="ex3_string.cpp (2/2)", hl_lines=[1, 2, 9],
        size_px=17.5, line_h_px=28, head_h=CB_HEAD, pad_y=CB_PAD, start_ln=11, title_size=CB_TIT,
    )

    _dual_cards(
        s, 790, 154, 426, 480, 18,
        ("1", "互斥分类用 `else if`", [
            "字母、数字、空格互不重叠。",
            "命中一类立刻跳过后续判断。",
            "`+`、`!` 等其他符号自动忽略。",
        ], "violet"),
        ("2", "拼接标签：`+` 号真香", [
            "至少一侧必须是 `string` 变量。",
            "禁 `\"a\" + \"b\"` 字面量直接加。",
            "空串也安全：`\"[\" + \"\" + \"]\"`。",
        ], "mint"),
    )
    _ftr(s, 26)


# =====================================================================
# Slide 27 · 零基础调试四板斧总图
# =====================================================================
def slide_27_debug_overview(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 调试心法", "别慌着瞎改代码！零基础调试四板斧流程图")

    add_card(s, 64, 152, T.CONTENT_W, 256, tone="white", accent_top=T.PRIMARY)
    add_text(s, 96, 172, 1088, 30, "遇到编译失败 / WA / RE / TLE，严格按以下 4 步从轻到重排查：", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 先画主流程箭头
    xs = [100, 386, 672, 958]
    nw, nh, ny = 224, 118, 226
    for i in range(3):
        add_arrow(s, xs[i] + nw + 4, ny + nh / 2, xs[i + 1] - 4, ny + nh / 2, T.PRIMARY, 2.8)

    # 回环虚线（修复后复测）
    add_line(s, xs[3] + nw / 2, ny + nh, xs[3] + nw / 2, ny + nh + 28, T.TONES["mint"]["strong"], 2.0, dash=True)
    add_line(s, xs[3] + nw / 2, ny + nh + 28, xs[0] + nw / 2, ny + nh + 28, T.TONES["mint"]["strong"], 2.0, dash=True)
    add_arrow(s, xs[0] + nw / 2, ny + nh + 28, xs[0] + nw / 2, ny + nh + 2, T.TONES["mint"]["strong"], 2.0)
    add_chip(s, 520, ny + nh + 12, 240, 30, "修好 1 处 → 重新编译复测", tone="mint", size=16)

    steps = [
        ("① 编译警告", "开 -Wall -Wextra\n先让编译器帮你查", "amber"),
        ("② cerr 追踪", "分流打印变量值\n不污染 cout 输出", "sky"),
        ("③ 最小样例", "构造 n=1 / 全负\n让 Bug 当场现形", "violet"),
        ("④ 二分定位", "折半注释代码块\n锁定崩溃那 1 行", "mint"),
    ]
    for lx, (tit, sub, tone) in zip(xs, steps):
        add_flow_node(s, lx, ny, nw, nh, tit, sub, tone=tone, title_size=21, sub_size=16.5)

    # 下方 3 条心态法则卡片
    laws = [
        ("01", "先复现，再修改", "没有看到错误输出前，绝不凭感觉改代码。", "sky"),
        ("02", "一次只改一处", "同时改三处，你永远不知道是哪一处生效。", "violet"),
        ("03", "相信电脑不骗人", "程序没按你想的跑，一定是代码写错了。", "amber"),
    ]
    for i, (num, tit, desc, tone) in enumerate(laws):
        cx = 64 + i * 392
        add_card(s, cx, 434, 368, 128, tone="white", accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(s, cx + 20, 452, 328, num, tit, tone=tone, r=16, num_size=16, title_size=21)
        add_text(s, cx + 20, 452 + rh + 8, 328, 52, desc, size=17.5, color=T.TEXT_SUB, line_spacing=1.32)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "编译命令黄金标配：`g++ -std=c++17 -O2 -Wall -Wextra sol.cpp -o sol`",
        tone="amber", size=19.5,
    )
    _ftr(s, 27)


# =====================================================================
# Slide 28 · 第一斧：读懂 -Wall -Wextra 编译器警告
# =====================================================================
def slide_28_warn(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 调试心法", "第一斧：读懂 -Wall -Wextra 3 条高频警告")

    add_table(
        s, 64, 156, T.CONTENT_W, 386,
        ["警告标志", "典型报错关键词（真实 g++）", "人话翻译", "一招修复"],
        [
            [
                "-Wuninitialized",
                "`'sum' is used uninitialized`",
                "局部变量没给初值，里面是随机垃圾！",
                "声明时立刻写 `int sum = 0;`",
            ],
            [
                "-Wsign-compare",
                "`different signedness: 'int' and 'size_t'`",
                "有符号 `int` 和无符号长度直接比大小",
                "写成 `i < (int)s.size()`",
            ],
            [
                "-Wparentheses",
                "`suggest parentheses around assignment`",
                "你在 `if` 里把判断 `==` 写成赋值 `=` 了！",
                "改成 `if (x == 1)`",
            ],
        ],
        col_widths=[198, 340, 324, 290],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False, False],
    )

    add_callout(
        s, 64, 568, T.CONTENT_W, 78,
        "好习惯：本地练习加上 `-Werror`（把警告当错误），**逼自己养成零警告提交的肌肉记忆！**\n"
        "注意：报错哪怕有 20 行，**永远先看第 1 条报错**——后面的常常是连锁反应。",
        tone="amber", size=18.5,
    )
    _ftr(s, 28)


# =====================================================================
# Slide 29 · 第二斧：cerr 分流打印
# =====================================================================
def slide_29_cerr(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 调试心法", "第二斧：用 cerr 分流打印，绝不污染 cout")

    add_code_box(
        s, 64, 156, 686, CERR_DEMO,
        title="cerr_demo.cpp", hl_lines=[5, 7],
        size_px=18, line_h_px=31, head_h=CB_HEAD, pad_y=16, title_size=CB_TIT,
    )

    # 下方双流去向示意图
    add_card(s, 64, 456, 686, 178, tone="white", accent_left=T.PRIMARY)
    add_text(s, 90, 470, 634, 26, "两条输出管道互相隔离：", size=18.5, color=T.TEXT, bold=True)
    add_arrow(s, 240, 526, 360, 526, T.TONES["mint"]["strong"], 2.6)
    add_arrow(s, 240, 588, 360, 588, T.TONES["amber"]["strong"], 2.6)
    add_flow_node(s, 90, 502, 148, 48, "cout", tone="mint", title_size=18.5)
    add_flow_node(s, 362, 502, 358, 48, "标准输出（评测机判这里）", tone="mint", title_size=17)
    add_flow_node(s, 90, 564, 148, 48, "cerr", tone="amber", title_size=18.5)
    add_flow_node(s, 362, 564, 358, 48, "错误流（屏幕可见，不判 WA）", tone="amber", title_size=17)

    _dual_cards(
        s, 772, 156, 444, 478, 18,
        ("1", "为什么不直接用 cout 调试？", [
            "评测机逐字符核对 `cout`。",
            "提交忘删一行 `\"dbg=\"` → 直接 WA！",
            "`cerr` 在大多数 OJ 不影响判题。",
        ], "pink"),
        ("2", "提交前黄金习惯", [
            "交题前仍删 `cerr`（防输出过多 TLE）。",
            "本地可用 `./sol > out.txt` 只看干净答案！",
        ], "sky"),
    )
    _ftr(s, 29)


# =====================================================================
# Slide 30 · 第二斧进阶：变量状态追踪表
# =====================================================================
def slide_30_trace_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 调试心法", "状态追踪表：让眼睛同时看到「我以为」与「真实值」")

    add_text(
        s, 64, 148, T.CONTENT_W, 34,
        "举例：输入 `n = 4`，`a = [3, -2, 5, 1]`，预期求前缀和，第 3 轮就抓出 Bug！",
        size=19.5, color=T.TEXT_SUB,
    )

    add_table(
        s, 64, 198, T.CONTENT_W, 318,
        ["轮次 i", "读入 a[i]", "纸上手推 sum", "cerr 真实 sum", "结论"],
        [
            ["1", "3", "3", "3", "√ 一致"],
            ["2", "-2", "1", "1", "√ 一致"],
            ["3", "5", "6", "5", "抓到！sum 被写成 = a[i]"],
            ["4", "1", "7", "1", "连锁错误（无需再看）"],
        ],
        col_widths=[120, 156, 224, 244, 408],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "mint", "pink", "slate"],
    )

    add_callout(
        s, 64, 548, T.CONTENT_W, 92,
        "盯住**第一个分叉点**！纸上手推是 `6`、屏幕打印是 `5`，说明第 `3` 轮循环体写错了（`sum = a[i]` 漏了 `+`）。\n"
        "用草稿纸画表追踪变量，比瞪着屏幕发呆效率高 10 倍！",
        tone="violet", size=19,
    )
    _ftr(s, 30)


# =====================================================================
# Slide 31 · 第三斧：最小边界样例构造清单
# =====================================================================
def slide_31_min_cases(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 调试心法", "第三斧：专挑“极端小样例”把隐藏 Bug 逼出来")

    cards = [
        ("1", "最小规模：n = 1 / 1×1", "专杀：越界、假设至少 2 个元素、区间写错。", "例：1×1 矩阵只有 1 格，4 方向全出界！", "sky", 64, 152),
        ("2", "全相等：5 5 5 5", "专杀：忘去重、`cmp` 误写 `<=`、`>` 写 `>=`。", "例：5 人全 90 分，检验同分学号小优先。", "violet", 656, 152),
        ("3", "全负数：-5 -2 -9", "专杀：最大值初值设 `0`、负数取模忘 `+ n`。", "例：例题 4 全负矩阵，答案必为负数非 0！", "pink", 64, 358),
        ("4", "空行 / 非方阵 / 最大值", "专杀：`getline` 空串、行列写反、爆 `int`。", "例：n=2, m=3 可抓出 j <= n 写反 Bug！", "amber", 656, 358),
    ]
    for num, tit, kill, eg, tone, x, y in cards:
        add_card(s, x, y, 560, 188, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(s, x + 24, y + 18, 512, num, tit, tone=tone, r=18, num_size=16.5, title_size=22)
        add_text(s, x + 26, y + 18 + rh + 12, 508, 40, kill, size=17.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
        _mini_strip(s, x + 24, y + 122, 512, 48, eg, tone=tone, size=16.5, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 568, T.CONTENT_W, 74,
        "竞赛铁律：过样例只算写完了 **50%**；自己再测「**最小 + 全等 + 全负 + 非方阵**」才算稳交题！",
        tone="mint", size=19.5,
    )
    _ftr(s, 31)


# =====================================================================
# Slide 32 · 第四斧：二分注释定位崩溃 / 死循环流程图
# =====================================================================
def slide_32_bisect_debug(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 调试心法", "第四斧：二分注释定位崩溃 / 死循环流程图")

    add_card(s, 64, 152, T.CONTENT_W, 384, tone="white", accent_top=T.TONES["mint"]["strong"])

    # 先画全部连接箭头与线（保证底层 Z 序）
    add_arrow(s, 270, 244, 304, 244, T.PRIMARY, 2.6)      # 节点1 -> 节点2
    add_arrow(s, 536, 244, 570, 244, T.PRIMARY, 2.6)      # 节点2 -> 判断
    # 判断右边缘 806 -> 分流竖线 x=834
    add_line(s, 806, 244, 834, 244, T.PRIMARY, 2.4)
    add_line(s, 834, 196, 834, 298, T.PRIMARY, 2.4)
    # 上分支（还崩）
    add_arrow(s, 834, 196, 962, 196, T.TONES["pink"]["strong"], 2.4)
    # 下分支（不崩了）
    add_arrow(s, 834, 298, 962, 298, T.TONES["mint"]["strong"], 2.4)
    # 汇合 -> 重复折半
    add_line(s, 1170, 196, 1190, 196, T.PRIMARY, 2.0)
    add_line(s, 1170, 298, 1190, 298, T.PRIMARY, 2.0)
    add_line(s, 1190, 196, 1190, 392, T.PRIMARY, 2.0)
    add_arrow(s, 1190, 392, 898, 392, T.PRIMARY, 2.4)
    # 重复 -> 锁定 1 行
    add_arrow(s, 608, 392, 466, 392, T.TONES["mint"]["strong"], 2.6)

    # 节点（覆盖在箭头上方）
    add_flow_node(s, 90, 202, 180, 84, "程序崩溃 / 卡死", "RE 或 TLE 无输出", tone="pink", title_size=18, sub_size=16)
    add_flow_node(s, 306, 202, 230, 84, "用 /* ... */ 注释", "注释掉后半段代码", tone="amber", title_size=18, sub_size=16)
    add_flow_node(s, 572, 202, 234, 84, "重新运行，还崩吗？", "只看症状是否消失", tone="sky", title_size=18, sub_size=16)

    add_chip(s, 850, 181, 96, 30, "还崩溃!", tone="pink", size=16)
    add_chip(s, 850, 283, 96, 30, "变正常!", tone="mint", size=16)

    add_flow_node(s, 964, 168, 206, 56, "Bug 在上半段", tone="pink", title_size=17.5)
    add_flow_node(s, 964, 270, 206, 56, "Bug 在注释段", tone="mint", title_size=17.5)

    add_flow_node(s, 610, 356, 286, 72, "继续把问题段折半", "100 行 → 50 → 25 → ...", tone="violet", title_size=18, sub_size=16)
    add_flow_node(s, 140, 356, 324, 72, "仅需 7 次锁定 1 行!", "因为 log_{2}(100) 约 7", tone="mint", title_size=19, sub_size=16.5)

    # 底部提示卡
    add_card(s, 64, 464, 1152, 62, tone="sky", radius=12)
    add_text(
        s, 92, 474, 1096, 42,
        "死循环定位小窍门：在 `while` 循环里放一句 `cerr << \"step=\" << cnt++ << '\\n';`，如果屏幕狂刷不停，罪魁祸首就在这！",
        size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 560, T.CONTENT_W, 84,
        "提前剧透：这种「每次砍掉一半范围」的思想，就是第 09 讲大名鼎鼎的 **二分查找**！\n"
        "学会用它找 Bug，200 行代码也能在 1 分钟内定位真凶。",
        tone="mint", size=19,
    )
    _ftr(s, 32)


# =====================================================================
# Slide 33 · 例题 4（综合调试实战）题意
# =====================================================================
def slide_33_ex4_prob(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 调试实战", "例题 4：找出矩阵中「四邻之和最大」的格子")

    add_card(s, 64, 152, 548, 304, tone="white", accent_left=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 496, "题", "题目要求（n, m ≤ 100）", tone="sky", r=18, num_size=16.5, title_size=22)
    add_bullets(
        s, 92, 228, 492, 206,
        [
            "输入 `n × m` 整数矩阵（**可能包含负数**，数值在 `-10^{9}..10^{9}`）。",
            "每个格子的「四邻之和」= 合法上下左右邻居之和（不含自己）。",
            "输出最大和的行号、列号与值（并列取行小列小）。",
        ],
        size=18.5, bullet_color=T.PRIMARY, space_after=11,
    )

    add_card(s, 640, 152, 576, 304, tone="white", accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 666, 174, 524, "例", "样例：2 × 3 混合矩阵", tone="mint", r=18, num_size=16.5, title_size=22)
    add_grid(
        s, 696, 238,
        [["1", "4", "2"], ["3", "0", "5"]],
        cell_size=62, gap=8,
        highlights={(0, 1): "amber", (1, 0): "amber", (1, 2): "amber", (1, 1): "mint"},
        row_labels=["i=1", "i=2"],
        col_labels=["j=1", "j=2", "j=3"],
        font_size=21, label_size=16,
    )
    add_bullets(
        s, 962, 238, 238, 172,
        [
            "`(2, 2)` 的邻居：\n上 `4` + 左 `3` + 右 `5`\n合计 = **12**",
            "答案：`2 2 12`",
        ],
        size=18, bullet_color=T.TONES["mint"]["strong"], space_after=12,
    )

    add_callout(
        s, 64, 488, T.CONTENT_W, 142,
        "特别准备的「全负数杀手样例」（2 × 3）：\n"
        "第 1 行：`-5  -2  -9`     第 2 行：`-4  -1  -8`\n"
        "手算 `(1, 1)` 邻居为 `-2 + (-4) = -6`，`(2, 2)` 为 `-2 + (-4) + (-8) = -14` → **正确答案：`1 1 -6`**！",
        tone="pink", size=19,
    )
    _ftr(s, 33)


# =====================================================================
# Slide 34 · 例题 4 故障代码案发现场
# =====================================================================
def slide_34_ex4_buggy(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 调试实战", "案发现场：这段代码埋了 3 个经典 Bug！")

    add_code_box(
        s, 64, 148, 728, EX4_BUGGY,
        title="buggy.cpp（故意埋雷）", hl_lines=[6, 7, 9, 12],
        size_px=16.5, line_h_px=24.5, head_h=34, pad_y=10, title_size=15.5,
    )

    _dual_cards(
        s, 812, 148, 404, 496, 18,
        ("!", "提交结果：WA（惨败）", [
            "输出里混入了一堆 `dbg 7`！",
            "混合样例答案完全算错。",
            "全负样例输出 `1 1 0`（大错！）。",
        ], "pink"),
        ("?", "侦探任务：找出全部 3 颗雷", [
            "雷 1：第 6 行读入语句。",
            "雷 2：第 7 行初值与第 12 行打印。",
            "雷 3：第 9 行内层循环边界。",
        ], "amber"),
    )
    _ftr(s, 34)


# =====================================================================
# Slide 35 · 侦破 Bug 1 & Bug 2
# =====================================================================
def slide_35_fix_12(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 调试实战", "侦破 Bug 1 & Bug 2：行列写反 + 脏初值与乱打印")

    add_card(s, 64, 152, T.CONTENT_W, 224, tone="white", accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 90, 172, 1080, "1", "Bug 1：读入时把行列下标写反", tone="pink", r=18, num_size=16.5, title_size=22.5)
    add_chip(s, 90, 234, 88, 36, "错误", tone="pink", size=16.5)
    _mini_strip(s, 192, 228, 470, 48, "cin >> a[j][i];   // 矩阵被偷偷转置!", tone="pink", size=17.5)
    add_chip(s, 90, 298, 88, 36, "修复", tone="mint", size=16.5)
    _mini_strip(s, 192, 292, 470, 48, "cin >> a[i][j];   // 外层 i 行，内层 j 列", tone="mint", size=17.5)
    add_text(
        s, 690, 226, 494, 118,
        "后果：用 `cerr` 打印矩阵发现\n原本的 `2 × 3` 数据被塞进了 `a[1..3][1..2]`！\n`(2, 2)` 附近的值全错位，导致和全算错。",
        size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 64, 398, T.CONTENT_W, 246, tone="white", accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 90, 418, 1080, "2", "Bug 2：全负数初值设 0 + 忘删 cout 调试输出", tone="amber", r=18, num_size=16.5, title_size=22.5)
    add_chip(s, 90, 480, 88, 36, "错误", tone="pink", size=16.5)
    _mini_strip(s, 192, 474, 520, 48, "int bestSum = 0;  cout << \"dbg \" << s;", tone="pink", size=17)
    add_chip(s, 90, 544, 88, 36, "修复", tone="mint", size=16.5)
    _mini_strip(s, 192, 538, 520, 48, "ll bestSum = nebSum(1, 1);  // 删调试输出", tone="mint", size=17)
    add_text(
        s, 738, 474, 446, 122,
        "同时顺手升位 **`ll`**（防 4 个 `10^{9}` 相加爆 `int`）！\n用第 1 个格子 `(1, 1)` 的真实结果当初始擂主，\n哪怕全负数 `-6` 也能稳稳胜出。",
        size=18, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    _ftr(s, 35)


# =====================================================================
# Slide 36 · 侦破 Bug 3：非方阵漏算与边界对比表
# =====================================================================
def slide_36_fix_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 调试实战", "侦破 Bug 3：内层把 m 写成 n，非方阵当场露馅")

    add_card(s, 64, 154, T.CONTENT_W, 134, tone="white", accent_left=T.TONES["violet"]["strong"])
    add_chip(s, 92, 180, 96, 36, "错误写法", tone="pink", size=16.5)
    _mini_strip(s, 204, 174, 430, 48, "for (int j = 1; j <= n; j++)", tone="pink", size=18)
    add_chip(s, 668, 180, 96, 36, "正确写法", tone="mint", size=16.5)
    _mini_strip(s, 780, 174, 404, 48, "for (int j = 1; j <= m; j++)", tone="mint", size=18)
    add_text(
        s, 92, 238, 1092, 32,
        "隐藏原因：如果只测 `3 × 3` 方阵，因为 `n == m`，这个 Bug 永远藏得严严实实！",
        size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_table(
        s, 64, 316, T.CONTENT_W, 232,
        ["测试矩阵", "Bug 3 实际扫描范围", "后果", "启示"],
        [
            ["n = 3, m = 3（方阵）", "i 在 [1..3], j 在 [1..3]", "侥幸全扫到（假 AC!）", "只测方阵会麻痹大意"],
            ["n = 2, m = 3（横扁）", "i 在 [1..2], j 在 [1..2]", "漏掉第 3 列所有格子！", "必须构造 n < m 样例"],
            ["n = 3, m = 2（竖长）", "i 在 [1..3], j 在 [1..3]", "多读第 3 列越界/错答！", "必须构造 n > m 样例"],
        ],
        col_widths=[252, 286, 304, 310],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["amber", "pink", "pink"],
    )

    add_callout(
        s, 64, 574, T.CONTENT_W, 70,
        "铁律：二维题自测清单必须包含 **1 个横扁 (`n < m`) + 1 个竖长 (`n > m`) + 1 个全负数 + 1 个 `1 × 1`**！",
        tone="mint", size=19,
    )
    _ftr(s, 36)


# =====================================================================
# Slide 37 · 例题 4 零警告 AC 终版代码 (1/2)
# =====================================================================
def slide_37_ex4_fixed1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 调试实战", "零警告 AC 终版代码 · (1/2) 全局与求邻和")

    add_code_box(
        s, 64, 146, 720, EX4_FIXED_P1,
        title="ex4_debug_fixed.cpp (1/2)", hl_lines=[4, 6, 8, 14],
        size_px=17, line_h_px=24.8, head_h=34, pad_y=10, title_size=15.5,
    )

    _dual_cards(
        s, 804, 146, 412, 488, 18,
        ("1", "防溢出：`ll` 护体", [
            "单格 `10^{9}`，4 邻和达 `4×10^{9}`。",
            "超过 `int` 上限 `2.1 × 10^{9}`！",
            "全局矩阵和返回值全开 `ll`。",
        ], "sky"),
        ("2", "边界守卫写在函数内", [
            "先判 `nr` 在 `[1..n]` 且 `nc` 在 `[1..m]`。",
            "再累加 `a[nr][nc]`。",
            "1×1 矩阵时直接安全返回 `0`。",
        ], "mint"),
    )
    _ftr(s, 37)


# =====================================================================
# Slide 38 · 例题 4 零警告 AC 终版代码 (2/2)
# =====================================================================
def slide_38_ex4_fixed2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 调试实战", "零警告 AC 终版代码 · (2/2) 主函数与验收")

    add_code_box(
        s, 64, 146, 720, EX4_FIXED_P2,
        title="ex4_debug_fixed.cpp (2/2)", hl_lines=[6, 8, 11, 13],
        size_px=17, line_h_px=24.8, head_h=34, pad_y=10, start_ln=19, title_size=15.5,
    )

    _dual_cards(
        s, 804, 146, 412, 488, 18,
        ("1", "3 颗雷全部拆除", [
            "第 24 行：`cin >> a[i][j];` √",
            "第 26 行：`nebSum(1, 1)` 当初值 √",
            "第 29 行：`j <= m` 不写反 √",
            "全篇无 `dbg` 调试 `cout` √",
        ], "mint"),
        ("2", "4 组实测全通过", [
            "2×3 混合 → `2 2 12` √",
            "2×3 全负 → `1 1 -6` √",
            "1×1 单格 → `1 1 0` √",
            "1×3 单行 → `1 2 15` √",
        ], "amber"),
    )
    _ftr(s, 38)


# =====================================================================
# Slide 39 · 四栏结构化避坑卡 (1/2)
# =====================================================================
def slide_39_pitfalls1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑清单 (1/2)", "前 2 大高频翻车坑：触发原因到自检口诀")

    _pitfall_card(
        s, 64, 158, T.CONTENT_W, 224, "01",
        "二维数组行列 a[i][j] 写反 / 把 m 写成 n",
        "习惯数学 (x, y) 或只测方阵，\n未分清行数 n 与列数 m。",
        "cin >> a[j][i];\nfor (j = 1; j <= n; j++)",
        "cin >> a[i][j];\nfor (j = 1; j <= m; j++)",
        "先报行再报列，\n必测 n ≠ m 非方阵！",
        tone="pink",
    )

    _pitfall_card(
        s, 64, 412, T.CONTENT_W, 224, "02",
        "提交前忘删调试输出，导致整题 WA",
        "调试时用 cout 打印中间变量，交题前漏删哪怕一个字符。",
        "cout << \"dbg=\" << x;\ncout << ans << '\\n';",
        "cerr << \"x=\" << x;\n// 交题前连 cerr 一起删",
        "调试一律走 cerr，\n交题 Ctrl+F 查 cout！",
        tone="amber",
    )
    _ftr(s, 39)


# =====================================================================
# Slide 40 · 四栏结构化避坑卡 (2/2)
# =====================================================================
def slide_40_pitfalls2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑清单 (2/2)", "后 2 大高频翻车坑：脏数据与盲目改代码")

    _pitfall_card(
        s, 64, 158, T.CONTENT_W, 224, "03",
        "结构体 / 数组在多测循环里未重置",
        "全局数组只在程序启动清零 1 次，第 2 组数据残留第 1 组脏值。",
        "while (T--)\n  for (i=1..n) cin>>a[i];\n// 没清空上次标记/计数",
        "while (T--)\n{\n  for (i=1..n) vis[i]=0;\n}",
        "多测开局先清空，\n只清本次 1..n！",
        tone="violet",
    )

    _pitfall_card(
        s, 64, 412, T.CONTENT_W, 224, "04",
        "盲目改代码，不造最小样例复现 Bug",
        "看到 WA 靠猜乱改符号（比如把 < 改成 <=），越改越乱。",
        "WA 了立刻把\ni < n 改成 i <= n 碰运气",
        "造 n=1 / 全负最小样例\n→ cerr 抓首个分叉点",
        "先复现再动刀，\n一次只改一处！",
        tone="sky",
    )
    _ftr(s, 40)


# =====================================================================
# Slide 41 · Stage 0 先导篇毕业技能树
# =====================================================================
def slide_41_stage0_grad(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 毕业总览", "恭喜毕业！Stage 0 先导篇 5 讲技能全点亮")

    rows = [
        ["Pre-01", "环境搭建、编译运行与 Hello World", "√ 会写骨架、本地编译运行"],
        ["Pre-02", "变量类型、cin/cout 与运算符", "√ 分清 int / ll / double 与整除"],
        ["Pre-03", "分支判断 if/else 与循环 for/while", "√ 熟练写多层条件与嵌套循环"],
        ["Pre-04", "一维数组与函数模块化入门", "√ 全局开 Maxn+5、会拆小函数"],
        ["Pre-05", "结构体、二维数组与调试四板斧", "√ 行列不写反、struct + 零警告调试"],
    ]
    add_table(
        s, 64, 158, T.CONTENT_W, 356,
        ["讲次", "核心技能模块", "毕业验收状态"],
        rows,
        col_widths=[140, 560, 452],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=[None, None, None, None, "mint"],
        col_code=[True, False, False],
    )

    add_callout(
        s, 64, 546, T.CONTENT_W, 92,
        "你现在已经跨越了从「零基础」到「能独立写出完整 C++17 程序并排查 Bug」的最大门槛！\n"
        "带着这份底气，正式迈入算法竞赛正课 **Stage 1 · 基础算法与模拟**。",
        tone="mint", size=19.5,
    )
    _ftr(s, 41)


# =====================================================================
# Slide 42 · 无缝衔接第 01 讲 + 课后热身题
# =====================================================================
def slide_42_next(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 毕业总览", "无缝衔接第 01 讲 & 课后热身清单")

    add_card(s, 64, 154, 560, 396, title="Pre-05 → 第 01 讲知识桥梁", tone="white", accent_left=T.PRIMARY, title_size=22.5)
    bridges = [
        ("01", "4 邻居 dr/dc → 8 方向 dx/dy", "直接拿下洛谷 P2670《扫雷游戏》核心扫雷！", "sky"),
        ("02", "struct 打包 → 角色信息模拟", "用结构体记录玩具朝向与职业，拿下 P1563！", "violet"),
        ("03", "调试四板斧 → OJ 判题状态排查", "把 WA / TLE / MLE / RE 拆解到行。", "mint"),
    ]
    for idx, (num, tit, desc, tone) in enumerate(bridges):
        yy = 218 + idx * 106
        rh = add_badge_title_row(s, 90, yy, 508, num, tit, tone=tone, r=18, num_size=16.5, title_size=21.5)
        add_text(s, 140, yy + rh + 6, 458, 46, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.34)

    add_card(s, 656, 154, 560, 396, title="课后热身练习（独立完成）", tone="white", accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_table(
        s, 680, 214, 512, 310,
        ["序号", "练习目标", "巩固核心点"],
        [
            ["练 1", "矩阵转置与亮灯计数", "二维坐标 + dr/dc"],
            ["练 2", "学生成绩表含同分", "struct + 弱序 cmp"],
            ["练 3", "整行字母数字统计", "getline + s.size()"],
            ["练 4", "自造 4 组极端样例", "1×1 / 全负 / 非方阵"],
        ],
        col_widths=[84, 212, 216],
        header_size=18, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )

    add_callout(
        s, 64, 578, T.CONTENT_W, 68,
        "下一站 · 正课第 01 讲《算法入门、复杂度与模拟》：10^{8} 黄金法则 · 环形安全取模 · 网格模拟！",
        tone="sky", size=20,
    )
    _ftr(s, 42)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    builders = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_2d_intro,
        slide_04_coords,
        slide_05_memory,
        slide_06_io2d,
        slide_07_transpose,
        slide_08_neighbors,
        slide_09_ex1_prob,
        slide_10_ex1_code1,
        slide_11_ex1_code2,
        slide_12_struct_why,
        slide_13_struct_def,
        slide_14_struct_array,
        slide_15_struct_cmp,
        slide_16_ex2_prob,
        slide_17_ex2_code1,
        slide_18_ex2_code2,
        slide_19_ex2_trace,
        slide_20_char_null,
        slide_21_char_vs_str,
        slide_22_string_api,
        slide_23_getline,
        slide_24_ex3_prob,
        slide_25_ex3_code1,
        slide_26_ex3_code2,
        slide_27_debug_overview,
        slide_28_warn,
        slide_29_cerr,
        slide_30_trace_table,
        slide_31_min_cases,
        slide_32_bisect_debug,
        slide_33_ex4_prob,
        slide_34_ex4_buggy,
        slide_35_fix_12,
        slide_36_fix_3,
        slide_37_ex4_fixed1,
        slide_38_ex4_fixed2,
        slide_39_pitfalls1,
        slide_40_pitfalls2,
        slide_41_stage0_grad,
        slide_42_next,
    ]
    assert len(builders) == TOTAL, f"Expected {TOTAL} slides, got {len(builders)}"
    for fn in builders:
        fn(prs)
    prs.save(OUT_PATH)
    print(f"Saved {TOTAL} slides to {OUT_PATH}")


if __name__ == "__main__":
    main()
