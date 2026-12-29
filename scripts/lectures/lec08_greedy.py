"""生成第 8 讲 PPTX：贪心算法与区间模型（CinnamoFan 天空浅蓝白主题，47 页课堂投影大字精讲版）."""

import math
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

TOTAL = 47
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 08 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "08-贪心算法.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# 课堂投影大字标准（1280x720，1 px = 0.75 pt）
HDR_KICKER = 18
HDR_TITLE = 38
FTR_SIZE = 15
CODE_TITLE_SZ = 16.0

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P1223_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1005",
    "using namespace std;",
    "typedef long long ll;",
    "struct Person",
    "{",
    "    int id;",
    "    ll t;",
    "} a[Maxn + 5];",
    "bool cmp(const Person &x, const Person &y)",
    "{",
    "    if (x.t != y.t)",
    "        return x.t < y.t;",
    "    return x.id < y.id;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i].t;",
    "        a[i].id = i;",
    "    }",
    "    sort(a + 1, a + n + 1, cmp);",
    "    ll tot = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cout << a[i].id << (i == n ? '\\n' : ' ');",
    "        tot += a[i].t * (n - i);",
    "    }",
    "    cout << fixed << setprecision(2);",
    "    cout << (double)tot / n << '\\n';",
    "    return 0;",
    "}",
]

P3817_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    ll x, ans = 0;",
    "    cin >> n >> x;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    if (a[1] > x)",
    "    {",
    "        ans += a[1] - x;",
    "        a[1] = x;",
    "    }",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        if (a[i - 1] + a[i] > x)",
    "        {",
    "            ll d = a[i - 1] + a[i] - x;",
    "            ans += d;",
    "            a[i] -= d;",
    "        }",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P2240_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100",
    "using namespace std;",
    "struct Coin",
    "{",
    "    int w, v;",
    "} a[Maxn + 5];",
    "bool cmp(const Coin &x, const Coin &y)",
    "{",
    "    return 1LL * x.v * y.w > 1LL * y.v * x.w;",
    "}",
    "int main()",
    "{",
    "    int n, T;",
    "    cin >> n >> T;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i].w >> a[i].v;",
    "    sort(a + 1, a + n + 1, cmp);",
    "    double ans = 0;",
    "    for (int i = 1; i <= n && T > 0; i++)",
    "    {",
    "        if (a[i].w <= T)",
    "        {",
    "            ans += a[i].v;",
    "            T -= a[i].w;",
    "        }",
    "        else",
    "        {",
    "            ans += 1.0 * a[i].v * T / a[i].w;",
    "            T = 0;",
    "        }",
    "    }",
    "    cout << fixed << setprecision(2) << ans << '\\n';",
    "    return 0;",
    "}",
]

P1803_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "struct Seg",
    "{",
    "    int l, r;",
    "} s[Maxn + 5];",
    "bool cmp(const Seg &x, const Seg &y)",
    "{",
    "    return x.r < y.r;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    scanf(\"%d\", &n);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d%d\", &s[i].l, &s[i].r);",
    "    sort(s + 1, s + n + 1, cmp);",
    "    int ans = 0, lastR = -1;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (s[i].l >= lastR)",
    "        {",
    "            ans++;",
    "            lastR = s[i].r;",
    "        }",
    "    }",
    "    printf(\"%d\\n\", ans);",
    "    return 0;",
    "}",
]

POINTS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "struct Seg",
    "{",
    "    int l, r;",
    "} s[Maxn + 5];",
    "bool cmp(const Seg &x, const Seg &y)",
    "{",
    "    return x.r < y.r;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> s[i].l >> s[i].r;",
    "    sort(s + 1, s + n + 1, cmp);",
    "    int ans = 0, lastP = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (i == 1 || s[i].l > lastP)",
    "        {",
    "            ans++;",
    "            lastP = s[i].r;",
    "        }",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

COVER_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "struct Seg",
    "{",
    "    int l, r;",
    "} s[Maxn + 5];",
    "bool cmp(const Seg &x, const Seg &y)",
    "{",
    "    return x.l < y.l;",
    "}",
    "int main()",
    "{",
    "    int n, T;",
    "    cin >> n >> T;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> s[i].l >> s[i].r;",
    "    sort(s + 1, s + n + 1, cmp);",
    "    int cur = 0, i = 1, ans = 0;",
    "    while (cur < T)",
    "    {",
    "        int far = cur;",
    "        while (i <= n && s[i].l <= cur)",
    "        {",
    "            far = max(far, s[i].r);",
    "            i++;",
    "        }",
    "        if (far == cur)",
    "        {",
    "            cout << -1 << '\\n';",
    "            return 0;",
    "        }",
    "        cur = far;",
    "        ans++;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SIZE)


def _bar(slide, x, y, w, h, text, tone="sky", size=16.5):
    tn = T.TONES[tone]
    shp = add_rect(slide, x, y, w, h, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=9)
    add_text(
        slide, x + 6, y, w - 12, h, text,
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )
    return shp


def _draw_node(slide, cx, cy, r, label, tone="sky", size=20, border_w=2.2):
    tn = T.TONES[tone]
    add_circle(slide, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=border_w)
    add_text(
        slide, cx - r, cy - r, 2 * r, 2 * r, label,
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.0, latin_family=T.F_CODE,
    )


def _rim_edge(x1, y1, x2, y2, r1, r2):
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1e-6:
        return x1, y1, x2, y2
    ux, uy = dx / dist, dy / dist
    return x1 + ux * r1, y1 + uy * r1, x2 - ux * r2, y2 - uy * r2


def _draw_pitfall_card(s, x, y, w, h, num, tit, reason, bad, good, rule, tone):
    """结构化避坑卡片：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(s, x, y, w, h, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
    add_badge_title_row(s, x + 20, y + 18, w - 40, num, tit, tone=tone, r=18, num_size=16.5, title_size=21.5)
    add_line(s, x + 20, y + 64, x + w - 20, y + 64, color=T.LINE, width_px=1.2)

    bands = [
        ("触发原因", reason, "#F5F9FF", T.CARD_BORDER, T.PRIMARY_DARK, T.TEXT, 76, 74, False),
        ("错误写法", bad, T.TONES["pink"]["fill"], T.TONES["pink"]["border"], T.TONES["pink"]["text"], T.TONES["pink"]["text"], 160, 74, True),
        ("正确写法", good, T.TONES["mint"]["fill"], T.TONES["mint"]["border"], T.TONES["mint"]["text"], T.TONES["mint"]["text"], 244, 74, True),
        ("自检口诀", rule, T.TONES[tone]["fill"], T.TONES[tone]["border"], T.TONES[tone]["text"], T.TONES[tone]["text"], 328, 68, False),
    ]
    for lbl, body, fill_c, bdr_c, lbl_c, body_c, dy, bh, is_code in bands:
        add_rect(s, x + 18, y + dy, w - 36, bh, fill=fill_c, border=bdr_c, border_w=1.2, radius=10)
        add_text(
            s, x + 32, y + dy + 6, w - 64, 22, lbl,
            size=16.0, color=lbl_c, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, x + 32, y + dy + 28, w - 64, bh - 34, body,
            size=16.8 if not is_code else 16.2,
            color=body_c, bold=(lbl == "自检口诀"),
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
            latin_family=T.F_CODE if is_code else T.F_CN,
            code_color=body_c,
        )


# =====================================================================
# 01 · 封面 + 学习地图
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 08 讲", tone="sky", size=17)

    add_text(s, 72, 200, 640, 144, "贪心算法\n与区间模型", size=54, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 36, "Greedy Algorithms & Interval Models", size=20.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 74,
        "只看眼前最好的一步，如何保证最后就是全局最优？\n吃透邻项交换、线性/性价比贪心与区间四大模型。",
        size=20, color=T.TEXT_SUB, line_spacing=1.52,
    )

    add_chip(s, 72, 544, 168, 42, "邻项交换证明", tone="sky", size=17)
    add_chip(s, 254, 544, 178, 42, "线性与性价比", tone="mint", size=17)
    add_chip(s, 446, 544, 168, 42, "区间四大模型", tone="violet", size=17)

    add_text(s, 72, 640, 640, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：区间调度甘特图（按右端点排序选出最多 3 个）
    add_card(s, 726, 128, 490, 476, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 756, 156, 430, 32, "本讲核心模型预览", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 756, 198, 430, 28, "区间调度：按**右端点升序**，早结束先选！", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_line(s, 766, 244, 1176, 244, color=T.LINE, width_px=1.8)
    _bar(s, 766, 262, 126, 38, "[0, 2] 选", "mint", size=16.5)
    _bar(s, 822, 310, 146, 38, "[1, 3] 冲突", "pink", size=16.5)
    _bar(s, 886, 358, 126, 38, "[2, 4] 选", "mint", size=16.5)
    _bar(s, 948, 406, 154, 38, "[3, 6] 冲突", "pink", size=16.5)
    _bar(s, 1018, 454, 156, 38, "[4, 7] 选", "mint", size=16.5)

    add_text(s, 752, 506, 438, 28, "最多不相交区间 = **3 个**（绿色互不重叠）", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 752, 544, 438, 42, "配套洛谷：P1223 · P3817 · P2240 · P1803", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "贪心直觉与反例思维", "用决策树看懂“局部最优”为何会翻车，\n学会第一时间举小反例排雷。", "sky", 64, 156),
        ("02", "邻项交换与线性/性价比", "推导 P1223，吃透 P3817 削右端贪心\n与 P2240 交叉相乘性价比排序。", "violet", 656, 156),
        ("03", "区间贪心四大模型", "调度 (P1803)、选点、覆盖与区间分组，\n一张总表彻底分清排 `l` 还是排 `r`。", "mint", 64, 352),
        ("04", "验证心法与 DP 辨析", "学会暴力对拍抓出假贪心，\n分清 01 背包与部分背包的分水岭。", "amber", 656, 352),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 28, y + 26, 504, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 80, y + 84, 452, 70, desc, size=20, color=T.TEXT_SUB, line_spacing=1.45)

    add_callout(
        s, 64, 558, T.CONTENT_W, 82,
        "核心理念：**贪心代码往往只需 20 行，真正拉开差距的是“想清楚它为什么一定对”！**",
        tone="sky", size=21,
    )
    _ftr(s, 2)


# =====================================================================
# 02 · 贪心本质与经典反例
# =====================================================================
def slide_03_what_is_greedy(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 贪心本质", "什么是贪心算法？眼前最优，绝不回头")

    steps = [
        ("1", "拆解多步决策", "每次只做一次选择", "比如每次挑一枚硬币、\n每次选一场比赛参加。", "sky", 64),
        ("2", "挑出眼前最优", "短视但果断", "按排序规则（如最早结束、\n耗时最短）立刻拿最好项。", "mint", 460),
        ("3", "选定绝不反悔", "不回溯、不枚举", "没有递归搜索树，代码极短、\n通常只需 `O(n log n)`。", "violet", 856),
    ]
    for num, title, badge, desc, tone, x in steps:
        add_card(s, x, 160, 360, 276, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 186, 312, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_rect(s, x + 24, 246, 312, 46, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.3, radius=10)
        add_text(s, x + 32, 246, 296, 46, badge, size=18.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, 314, 308, 96, desc, size=20, color=T.TEXT_SUB, line_spacing=1.48)

    add_arrow(s, 428, 298, 456, 298, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 824, 298, 852, 298, color=T.PRIMARY, width_px=2.8)

    add_card(s, 64, 468, T.CONTENT_W, 174, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 492, 1088, 32, "贪心算法的“双刃剑”特点", size=23, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 96, 538, 1088, 88,
        [
            "**优点**：思路清爽、代码极短、运行速度几乎就是一次 `sort`。",
            "**风险**：只要某一步的短视决策破坏了全局最优，就会**整题 WA 爆零**！",
        ],
        size=20.5, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.35,
    )
    _ftr(s, 3)


def slide_04_counterexample(prs):
    """升级版：左右对照决策树原生矢量图（粉色贪心路径 vs 绿色最优路径）."""
    s = add_blank_slide(prs)
    _hdr(s, "02 · 经典反例", "`{1, 3, 4}` 凑 `6` 元：贪心决策树当场阵亡！")

    add_card(s, 64, 142, T.CONTENT_W, 60, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(
        s, 94, 142, 1092, 60,
        "问题：面额 **`{1 元, 3 元, 4 元}`**（每种无限个），凑出 **`6 元`**，最少需要几枚？（节点数字 = 剩余金额）",
        size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # ---------- 左卡：粉色贪心决策树（6 → 4 → 1 → 1，共 3 枚） ----------
    add_card(s, 64, 216, 560, 344, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(
        s, 90, 232, 508, 32,
        "贪心路径：每步只抓最大面额",
        size=22, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 列提示（起点 / 第 1 步 / 第 2 步 / 第 3 步）
    lx = [126, 268, 410, 552]
    for cx, lbl in zip(lx, ["剩余", "第 1 枚", "第 2 枚", "第 3 步"]):
        add_text(s, cx - 44, 274, 88, 22, lbl, size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    ry, dy_alt, r = 342, 438, 24
    # 第 1 层：先画底层连线箭头
    x1, y1, x2, y2 = _rim_edge(lx[0], ry, lx[1], ry, r, r)
    add_arrow(s, x1, y1, x2, y2, color=T.TONES["pink"]["strong"], width_px=2.8)
    x1, y1, x2, y2 = _rim_edge(lx[0], ry, lx[1], dy_alt, r, r)
    add_line(s, x1, y1, x2, y2, color=T.TONES["slate"]["border"], width_px=2.0, dash=True)
    # 第 2、3 层连线箭头
    x1, y1, x2, y2 = _rim_edge(lx[1], ry, lx[2], ry, r, r)
    add_arrow(s, x1, y1, x2, y2, color=T.TONES["pink"]["strong"], width_px=2.8)
    x1, y1, x2, y2 = _rim_edge(lx[2], ry, lx[3], ry, r, r)
    add_arrow(s, x1, y1, x2, y2, color=T.TONES["pink"]["strong"], width_px=2.8)

    # 边权胶囊（严格偏离连线，不压线！）
    add_chip(s, 173, 304, 48, 26, "-4", tone="pink", size=16)
    add_chip(s, 315, 304, 48, 26, "-1", tone="pink", size=16)
    add_chip(s, 457, 304, 48, 26, "-1", tone="pink", size=16)
    add_chip(s, 124, 396, 86, 26, "-3 跳过", tone="slate", size=16)

    # 前景圆形节点
    _draw_node(s, lx[0], ry, r, "6", tone="slate", size=20)
    _draw_node(s, lx[1], ry, r, "2", tone="pink", size=20)
    _draw_node(s, lx[2], ry, r, "1", tone="pink", size=20)
    _draw_node(s, lx[3], ry, r, "0", tone="pink", size=20)
    _draw_node(s, lx[1], dy_alt, r, "3", tone="slate", size=19, border_w=1.6)

    # 说明小字（避开节点与边）
    add_text(s, 308, 384, 276, 30, "剩 2 元时 4 和 3 都超了，", size=16.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 308, 412, 276, 30, "被迫连抓两枚 1 元！", size=16.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 90, 488, 508, 52, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.4, radius=10)
    add_text(
        s, 100, 488, 488, 52,
        "贪心：**6 → 4 → 1 → 1**（`4+1+1`） · 共 **3 枚 ×**",
        size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # ---------- 右卡：绿色最优决策树（6 → 3 → 3，共 2 枚） ----------
    add_card(s, 656, 216, 560, 344, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(
        s, 682, 232, 508, 32,
        "全局最优：放弃 4 元，改选 3 元",
        size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    rx = [736, 936, 1136]
    for cx, lbl in zip(rx, ["剩余", "第 1 枚", "第 2 枚"]):
        add_text(s, cx - 44, 274, 88, 22, lbl, size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 底层连线箭头
    x1, y1, x2, y2 = _rim_edge(rx[0], ry, rx[1], ry, r, r)
    add_arrow(s, x1, y1, x2, y2, color=T.TONES["mint"]["strong"], width_px=2.8)
    x1, y1, x2, y2 = _rim_edge(rx[1], ry, rx[2], ry, r, r)
    add_arrow(s, x1, y1, x2, y2, color=T.TONES["mint"]["strong"], width_px=2.8)
    x1, y1, x2, y2 = _rim_edge(rx[0], ry, rx[1], dy_alt, r, r)
    add_line(s, x1, y1, x2, y2, color=T.TONES["pink"]["border"], width_px=2.2, dash=True)

    # 边权胶囊
    add_chip(s, 812, 304, 48, 26, "-3", tone="mint", size=16)
    add_chip(s, 1012, 304, 48, 26, "-3", tone="mint", size=16)
    add_chip(s, 728, 396, 102, 26, "-4 陷阱", tone="pink", size=16)

    # 前景圆形节点
    _draw_node(s, rx[0], ry, r, "6", tone="slate", size=20)
    _draw_node(s, rx[1], ry, r, "3", tone="mint", size=20)
    _draw_node(s, rx[2], ry, r, "0", tone="mint", size=20)
    _draw_node(s, rx[1], dy_alt, r, "2", tone="pink", size=19, border_w=1.6)

    add_text(s, 976, 398, 212, 30, "贪心走这里 → 需 3 枚", size=16.5, color=T.TONES["pink"]["text"], valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 976, 428, 212, 30, "跳过 4 元 → 刚好 2 枚！", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 682, 488, 508, 52, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=10)
    add_text(
        s, 692, 488, 488, 52,
        "最优：**6 → 3 → 3**（`3+3`） · 共 **2 枚 √**",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 578, T.CONTENT_W, 74,
        "教训：**拿走 `4` 元的“局部爽快”，直接堵死了 `3 + 3` 的全局捷径！**\n"
        "遇到任意面额凑钱题，贪心不可靠，必须改用**完全背包 DP**（第 25 讲）求解。",
        tone="amber", size=19.5,
    )
    _ftr(s, 4)


def slide_05_when_coins_work(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 反例延伸", "同样是凑钱，为什么平时找零能用贪心？")

    add_card(s, 64, 156, 560, 360, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 184, 504, 34, "能贪心：面额成倍数 / 规范币制", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 92, 240, 504, 188,
        [
            "例：人民币 `{1, 5, 10, 20, 50, 100}`。",
            "大面额都能由若干小面额**无损替代**。",
            "2 张 5 元比 1 张 10 元多，绝不吃亏！",
        ],
        size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.42,
    )
    add_rect(s, 92, 434, 504, 54, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=10)
    add_text(s, 102, 434, 484, 54, "凑 `60` 元：`50 + 10 = 2` 张（**最优！**）", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 156, 560, 360, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 184, 504, 34, "不能贪心：破坏无后效性的面额", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 684, 240, 504, 188,
        [
            "例：`{1, 3, 4}` 凑 `6`，或 `{1, 7, 10}` 凑 `14`。",
            "大面额 `4` 无法用整数个 `3` 拼成。",
            "拿了最大面额后，剩余零头反而**更难凑**！",
        ],
        size=20, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.42,
    )
    add_rect(s, 684, 434, 504, 54, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=10)
    add_text(s, 694, 434, 484, 54, "凑 `14` 元：`10+1+1+1+1` (5 枚) > `7+7` (2 枚)", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 550, T.CONTENT_W, 88,
        "思考习惯：**每次想出贪心策略，立刻问自己：“哪一组奇葩数据会让我这步吃亏？”**\n"
        "找不到反例再尝试证明；一旦找到反例，果断换思路！",
        tone="sky", size=20.5,
    )
    _ftr(s, 5)


# =====================================================================
# 03 · 证明武器一：邻项交换法 + 排队接水推导
# =====================================================================
def slide_06_exchange_arg(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 证明武器一", "邻项交换法：用 2 行代数算出“谁排前面”")

    steps = [
        ("1", "假设已排好序", "取出相邻两项 `A` 与 `B`，\n假设其他人的位置全固定不动。", "sky", 64),
        ("2", "对比两种顺序", "分别写出 **`A` 在前** 和 **`B` 在前**\n对总答案产生的局部代价。", "violet", 460),
        ("3", "解出排序条件", "令 `A` 前优于 `B` 前：\n`代价(A,B) < 代价(B,A)`\n化简结果就是 **`cmp`**！", "mint", 856),
    ]
    for num, title, desc, tone, x in steps:
        add_card(s, x, 160, 360, 224, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 188, 312, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_text(s, x + 26, 258, 308, 102, desc, size=20, color=T.TEXT_SUB, line_spacing=1.50)

    add_arrow(s, 428, 272, 456, 272, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 824, 272, 852, 272, color=T.PRIMARY, width_px=2.8)

    add_card(s, 64, 420, T.CONTENT_W, 220, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 446, 1088, 34, "为什么“相邻交换”就能保证全局最优？", size=23.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 96, 496, 1088, 126,
        [
            "如果某个排列**没有**按你的 `cmp` 排好，那里面必然存在一对相邻的“逆序对” `(B, A)`。",
            "把 `(B, A)` 交换成 `(A, B)`，总答案只会**变好或不变**，绝不会变差！",
            "一路冒泡交换下去，最终必然收敛到**按 `cmp` 排好序的序列** —— 数学上无懈可击！",
        ],
        size=20, space_after=10, line_spacing=1.38,
    )
    _ftr(s, 6)


def slide_07_queue_water_proof(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 邻项交换推导", "排队接水：分别算出 `A` 前与 `B` 前的等待")

    add_card(s, 64, 152, T.CONTENT_W, 92, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 162, 190, 72, "队列局部：", size=21, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    _bar(s, 250, 174, 146, 48, "前面已排好", "slate", size=17)
    _bar(s, 412, 174, 118, 48, "A (t_{A})", "sky", size=18)
    _bar(s, 546, 174, 118, 48, "B (t_{B})", "pink", size=18)
    _bar(s, 680, 174, 210, 48, "后面还有 k 个人", "amber", size=17.5)
    add_text(s, 916, 162, 270, 72, "只比较 **`A, B`** 互换！", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 274, 560, 272, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 300, 500, 34, "方案 1：`A` 在前，`B` 在后", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 94, 348, 500, 134,
        [
            "`A` 自己不用等 `B`；",
            "`B` 必须等 `A` 接完：**`t_{A}`**；",
            "后面 `k` 个人每人多等 **`t_{A} + t_{B}`**。",
        ],
        size=20, space_after=10, line_spacing=1.36,
    )
    add_rect(s, 94, 482, 500, 46, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.3, radius=10)
    add_text(s, 104, 482, 480, 46, "代价 1 = **`t_{A} + k × (t_{A} + t_{B})`**", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 274, 560, 272, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 686, 300, 500, 34, "方案 2：`B` 在前，`A` 在后", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 686, 348, 500, 134,
        [
            "`B` 自己不用等 `A`；",
            "`A` 必须等 `B` 接完：**`t_{B}`**；",
            "后面 `k` 个人每人多等 **`t_{B} + t_{A}`**。",
        ],
        size=20, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.36,
    )
    add_rect(s, 686, 482, 500, 46, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=10)
    add_text(s, 696, 482, 480, 46, "代价 2 = **`t_{B} + k × (t_{A} + t_{B})`**", size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 574, T.CONTENT_W, 68,
        "注意到前面所有人等待时间**完全不变**，后面 `k` 个人的额外等待也**完全相等**！",
        tone="violet", size=20,
    )
    _ftr(s, 7)


def slide_08_queue_water_result(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 代数收尾", "两式相减：排序规则直接落袋！")

    add_card(s, 64, 158, T.CONTENT_W, 186, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 182, 1088, 32, "比较方案 1 与方案 2（两边消去相同的 `k × (t_{A} + t_{B})`）：", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 180, 232, 920, 82, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=14)
    add_text(
        s, 200, 232, 880, 82,
        "代价 1 < 代价 2   等价于   **`t_{A} < t_{B}`**   （方案 1 少等 **`t_{B} - t_{A}`**！）",
        size=23.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 376, 560, 182, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 402, 500, 32, "结论：接水时间升序排序", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 94, 448, 500, 94,
        [
            "让**接水更快的人先接**，总等待时间最小！",
            "既然人数 `n` 固定，总等待最小 = 平均等待最小。",
        ],
        size=19.5, space_after=10, line_spacing=1.36,
    )

    add_card(s, 656, 376, 560, 182, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 402, 500, 32, "别忘了题目附加条件：时间相等", size=22.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 686, 448, 500, 94,
        [
            "如果 `t_{A} == t_{B}`，两种顺序总等待完全一样。",
            "P1223 要求：**时间相等时按原编号 `id` 升序**！",
        ],
        size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.36,
    )

    add_callout(
        s, 64, 582, T.CONTENT_W, 60,
        "写 `cmp` 时记牢：严禁返回 `<=`（违反严格弱序，会触发 `sort` 越界崩溃）！",
        tone="pink", size=20,
    )
    _ftr(s, 8)


# =====================================================================
# 04 · 例题 1：洛谷 P1223 排队接水
# =====================================================================
def slide_09_p1223_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 转化", "洛谷 P1223：排队接水（题意与公式）")

    add_card(s, 64, 158, 560, 300, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 184, 500, 34, "题目要求（`n ≤ 1000`）", size=23, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 94, 238, 500, 198,
        [
            "第 `i` 个人接水时间为 `T_{i}`。",
            "时间相等时，按**原始编号从小到大**排列。",
            "第一行输出最优排队顺序的原始编号。",
            "第二行输出平均等待时间，保留 **2 位小数**。",
        ],
        size=20, space_after=12, line_spacing=1.38,
    )

    add_card(s, 656, 158, 560, 300, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 686, 184, 500, 34, "总等待时间的最快算式！", size=23, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 686, 236, 500, 130,
        "排完序后，第 `i` 个人（1-indexed）正在接水：\n"
        "他后面刚好还站着 **`n - i`** 个人在干等他！\n"
        "无需二重循环，直接一行累加：",
        size=20, color=T.TEXT, line_spacing=1.46,
    )
    add_rect(s, 686, 376, 500, 56, fill=T.WHITE, border=T.TONES["amber"]["strong"], border_w=1.5, radius=10)
    add_text(s, 696, 376, 480, 56, "`tot += a[i].t * (n - i);`", size=21, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(
        s, 64, 492, T.CONTENT_W, 142,
        "两个必防的细节：\n"
        "1. 排序会打乱数组下标 → 用 `struct Person { int id; ll t; }` 把原编号和接水时间绑在一起！\n"
        "2. 数据量大时 `tot` 可能超 `int` 上限 → `a[i].t` 与 `tot` 统一开 **`long long`**，输出前转 `(double)tot / n`！",
        tone="sky", size=19.5, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 9)


def slide_10_p1223_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 手推", "4 人小样例手算 & C++ 保留小数写法")

    add_text(s, 64, 148, 1152, 34, "样例输入：`n = 4`，接水时间 `[5, 2, 8, 2]`（编号 1, 2, 3, 4） → 排序后：", size=20.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 64, 196, 1152, 272,
        headers=["排队位置 `i`", "原编号 `id`", "接水时间 `t_{i}`", "后面人数 `n - i`", "等待贡献 `t_{i} × (n - i)`"],
        rows=[
            ["1", "2", "2", "3", "2 × 3 = **6**"],
            ["2", "4", "2", "2", "2 × 2 = **4**"],
            ["3", "1", "5", "1", "5 × 1 = **5**"],
            ["4", "3", "8", "0", "8 × 0 = **0**"],
        ],
        col_widths=[180, 180, 220, 240, 332],
        header_size=19.5, cell_size=19.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", None, None],
        col_code=[True, True, True, True, False],
    )

    add_card(s, 64, 496, 560, 148, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 518, 504, 30, "样例输出核对", size=21.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 92, 556, 504, 70,
        "排队顺序：`2 4 1 3`（2 号、4 号同为 2，2 < 4）\n"
        "总等待 `6 + 4 + 5 + 0 = 15`，平均 `15 / 4 =` **`3.75`**",
        size=19, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 656, 496, 560, 148, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 684, 518, 504, 30, "C++ 固定保留 2 位小数写法", size=21.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 684, 558, 504, 68,
        "`cout << fixed << setprecision(2);`\n"
        "`cout << (double)tot / n << '\\n';`",
        size=18.5, color=T.PRIMARY_DARK, bold=True, line_spacing=1.45, latin_family=T.F_CODE,
    )
    _ftr(s, 10)


def slide_11_p1223_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · P1223 完整代码 (1/3)", "结构体绑定编号与严格弱序 `cmp`（行 1–15）")

    add_code_box(
        s, 64, 148, 704, P1223_CODE[:15],
        title="p1223_queue.cpp (1/3)", hl_lines=[4, 5, 10, 12, 13, 14],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 614, 704, 48,
        "写 `const Person &` 传引用避免拷贝；`t` 相等时按原编号 `id` 升序。",
        tone="sky", size=18,
    )

    add_card(s, 792, 148, 424, 240, title="逐行要点解析", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "`typedef long long ll;` 简写防爆。",
            "`struct Person` 绑定原 `id` 与 `t`。",
            "数组开 **`[Maxn + 5]`** 留安全余量。",
            "`cmp` 先比 `t`，相等再比 `id`。",
        ],
        size=19, space_after=10, line_spacing=1.35,
    )

    add_card(s, 792, 408, 424, 254, title="易错边界提醒", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 464, 376, 178,
        [
            "严禁写成 `return x.t <= y.t;`！",
            "`sort` 要求 `cmp(x, x)` 必须为 **`false`**。",
            "若漏掉第二关键字，并列顺序可能不对（`sort` 不稳定）。",
        ],
        size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 11)


def slide_12_p1223_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · P1223 完整代码 (2/3)", "读入数据、排序与 `tot` 初始化（行 16–26）")

    add_code_box(
        s, 64, 148, 704, P1223_CODE[15:26],
        title="p1223_queue.cpp (2/3)", hl_lines=[7, 8, 10, 11],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=14, start_ln=16, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 548, 704, 104,
        "下标约定：全课程统一 **1-indexed**（`1..n`）！\n"
        "`sort(a + 1, a + n + 1, cmp);` 排序区间是左闭右开 `[a+1, a+n+1)`。",
        tone="violet", size=19,
    )

    add_card(s, 792, 148, 424, 238, title="逐行要点解析", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 166,
        [
            "第 23 行：输入时记录 `a[i].id = i`。",
            "第 25 行：`sort` 耗时 **`O(n log n)`**。",
            "第 26 行：`tot` 开 **`ll`** 并清 `0`。",
        ],
        size=18.5, space_after=14, line_spacing=1.36,
    )

    add_card(s, 792, 408, 424, 244, title="变量快照（排序前 → 后）", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22)
    add_table(
        s, 814, 464, 380, 164,
        ["数组下标", "排序前 (id, t)", "排序后 (id, t)"],
        [
            ["a[1]", "(1, 5)", "(2, 2)"],
            ["a[2]", "(2, 2)", "(4, 2)"],
            ["a[3]", "(3, 8)", "(1, 5)"],
            ["a[4]", "(4, 2)", "(3, 8)"],
        ],
        col_widths=[100, 140, 140],
        header_size=17.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        col_code=[True, True, True],
    )
    _ftr(s, 12)


def slide_13_p1223_code_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · P1223 完整代码 (3/3)", "输出排队顺序与保留 2 位小数（行 27–35）")

    add_code_box(
        s, 64, 148, 704, P1223_CODE[26:],
        title="p1223_queue.cpp (3/3)", hl_lines=[3, 4, 6, 7],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=14, start_ln=27, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 512, 704, 134,
        "格式控制：第 29 行用三目运算符 `(i == n ? '\\n' : ' ')`，\n"
        "保证行末不留多余空格并自动换行！\n"
        "第 33 行务必先写 **`(double)tot`**，否则整除会直接截断小数！",
        tone="sky", size=19,
    )

    add_card(s, 792, 148, 424, 248, title="精度写法补充", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 200, 376, 178,
        [
            "`fixed + setprecision(2)` 保 2 位。",
            "等价 `printf(\"%.2f\\n\", ...)`。",
            "需 `<iomanip>`（万能头已含）。",
        ],
        size=19, space_after=12, line_spacing=1.36,
    )

    add_card(s, 792, 412, 424, 234, title="官方样例核对（10 人）", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22)
    add_text(
        s, 816, 464, 376, 162,
        "输入：`56 12 1 99 1000 234 33 55 99 812`\n"
        "输出第 1 行：**`3 2 7 8 1 4 9 6 10 5`**\n"
        "输出第 2 行：**`291.90`**  ·  `O(n log n)`",
        size=18.5, color=T.TEXT, line_spacing=1.48,
    )
    _ftr(s, 13)


# =====================================================================
# 05 · 线性相邻局部贪心：洛谷 P3817《小 A 的糖果》
# =====================================================================
def slide_14_p3817_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 线性局部贪心", "洛谷 P3817：超上限 `x`，为何优先削右边 `a[i]`？")

    # 左卡：削左边 vs 削右边矢量对照（以 x = 5, [4, 4, 4] 为例）
    add_card(s, 64, 150, 654, 404, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(
        s, 84, 166, 614, 32,
        "相邻满足 `a[i-1] + a[i] ≤ x`（例：`x = 5`, `[4, 4, 4]`）",
        size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 坏方案（削左边 a[1]）
    add_rect(s, 86, 212, 610, 150, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.3, radius=12)
    add_text(s, 106, 222, 570, 28, "方案 A：超了 `3`，削左边 `a[1]`（`4 → 1`）", size=18.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    # 底层配对括号线（严格对称于 cell[1] 中心 x = 242）
    add_line(s, 138, 328, 236, 328, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_line(s, 248, 328, 346, 328, color=T.TONES["pink"]["strong"], width_px=2.4)
    add_array_strip(s, 114, 268, ["1", "4", "4"], cell_w=76, cell_h=48, gap=14, tones=["pink", "white", "white"], size=21)
    add_text(s, 132, 330, 110, 26, "1+4=5 √", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 242, 330, 110, 26, "4+4=8 ×", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, 404, 266, 272, 64, fill=T.WHITE, border=T.TONES["pink"]["border"], border_w=1.2, radius=10)
    add_text(s, 412, 270, 256, 56, "只救了第 1 对！\n还要再吃 3 颗 → 共 **6 颗**", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # 好方案（削右边 a[2]）
    add_rect(s, 86, 380, 610, 154, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=12)
    add_text(s, 106, 390, 570, 28, "方案 B：超了 `3`，削右边 `a[2]`（`4 → 1`）", size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_line(s, 138, 496, 236, 496, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_line(s, 248, 496, 346, 496, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_array_strip(s, 114, 436, ["4", "1", "4"], cell_w=76, cell_h=48, gap=14, tones=["white", "mint", "white"], size=21)
    add_text(s, 132, 498, 110, 26, "4+1=5 √", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 242, 498, 110, 26, "1+4=5 √", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_rect(s, 404, 434, 272, 64, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.4, radius=10)
    add_text(s, 412, 438, 256, 56, "一石二鸟惠及下一对！\n直接全达标 → 共 **3 颗**", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    # 右卡：i=1 / a[1] > x 特殊情形
    add_card(s, 742, 150, 474, 404, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 768, 166, 422, 32, "特例：`a[1] > x` 怎么办？", size=21.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 768, 206, 422, 28, "例：`x = 3`，`a = [5, 2]`（超额 `d = 4`）", size=18, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_array_strip(s, 816, 254, ["5", "2"], indices=["a[1]", "a[2]"], cell_w=92, cell_h=50, gap=24, tones=["pink", "amber"], size=21, center_in=(768, 422), index_size=16)
    add_arrow(s, 979, 312, 979, 344, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_chip(s, 804, 348, 350, 34, "a[2] 最多只能减到 0（不够扣 4！）", tone="pink", size=16.5)
    add_array_strip(s, 816, 412, ["3", "0"], indices=["剩 3", "清 0"], cell_w=92, cell_h=50, gap=24, tones=["mint", "mint"], size=21, center_in=(768, 422), index_size=16)

    add_rect(s, 768, 476, 422, 60, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.3, radius=10)
    add_text(
        s, 778, 478, 402, 56,
        "等价预处理：开扫前先 **`a[1] = min(a[1], x)`**\n"
        "保证之后每步 **`a[i] ≥ d`**，永不减成负数！",
        size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.30,
    )

    add_callout(
        s, 64, 574, T.CONTENT_W, 74,
        "贪心口诀：**从左向右扫，每当 `a[i-1] + a[i] > x`，先压平 `a[1]` 再专削右盒 `a[i]`！**\n"
        "只改右边，对前面已满足的 `(i-2, i-1)` 毫无影响，同时让下一对 `(i, i+1)` 白嫖红利！",
        tone="sky", size=19.5,
    )
    _ftr(s, 14)


def slide_15_p3817_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P3817 样例手推", "官方样例 `n = 6, x = 1`：一步不漏算到 `11`")

    add_text(
        s, 64, 146, 1152, 32,
        "输入：`n = 6, x = 1`，初始数组 **`a = [1, 6, 1, 2, 0, 4]`**（1-indexed）",
        size=20.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE,
    )

    add_table(
        s, 64, 190, 1152, 316,
        headers=["检查位置", "当前对值", "是否 `> x (1)`", "削减量 `d`", "操作后 `a[i]`", "累计 `ans`"],
        rows=[
            ["预处理 `i=1`", "`a[1] = 1`", "否 (`1 ≤ 1`)", "0", "`a[1] = 1`", "0"],
            ["`i = 2`", "`1 + 6 = 7`", "是！", "6", "`a[2] = 0`", "6"],
            ["`i = 3`", "`0 + 1 = 1`", "否 (`1 ≤ 1`)", "0", "`a[3] = 1`", "6"],
            ["`i = 4`", "`1 + 2 = 3`", "是！", "2", "`a[4] = 0`", "8"],
            ["`i = 5`", "`0 + 0 = 0`", "否 (`0 ≤ 1`)", "0", "`a[5] = 0`", "8"],
            ["`i = 6`", "`0 + 4 = 4`", "是！", "3", "`a[6] = 1`", "**11**"],
        ],
        col_widths=[166, 196, 200, 160, 220, 210],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None, "mint", None, "sky"],
    )

    add_card(s, 64, 526, 560, 122, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 540, 504, 30, "最终数组核验", size=20.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 92, 578, 504, 56,
        "`a = [1, 0, 1, 0, 0, 1]`，任意相邻和都 `≤ 1`！\n共吃糖果 **`6 + 2 + 3 = 11`**（与官方样例一致）",
        size=18.5, color=T.TEXT, line_spacing=1.35,
    )

    add_card(s, 656, 526, 560, 122, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 540, 504, 30, "为什么必须开 `long long`？", size=20.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 684, 578, 504, 56,
        "`n ≤ 10^{5}`，`a[i] ≤ 10^{9}`，最坏吃掉约 **`10^{14}`** 颗！\n远超 `int` 上限 (`2.1 × 10^{9}`) → **`a[], x, ans` 全开 `ll`！**",
        size=18.5, color=T.TEXT, line_spacing=1.35,
    )
    _ftr(s, 15)


def slide_16_p3817_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P3817 完整代码 (1/2)", "数组 `ll` 定义、读入与 `a[1] > x` 预处理（行 1–17）")

    add_code_box(
        s, 64, 148, 704, P3817_CODE[:17],
        title="p3817_candy.cpp (1/2)", hl_lines=[4, 5, 9, 13, 15, 16],
        size_px=17.5, line_h_px=24.0, head_h=34, pad_y=9, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 620, 704, 44,
        "第 13–17 行先把 `a[1]` 压到 `≤ x`，从根源杜绝 `a[i]` 减成负数！",
        tone="amber", size=17.8,
    )

    add_card(s, 792, 148, 424, 236, title="逐行要点解析", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 162,
        [
            "`Maxn = 100000`，开 `[Maxn + 5]`。",
            "`a[], x, ans` 全用 `ll` 防溢出。",
            "第 13 行拦截 **`a[1] > x`** 特例。",
            "压平后 `a[1] ≤ x` 一定成立！",
        ],
        size=18.8, space_after=10, line_spacing=1.34,
    )

    add_card(s, 792, 404, 424, 258, title="为什么不用单独特判 `n=1`？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=21.5)
    add_bullets(
        s, 816, 460, 376, 180,
        [
            "题面保证 `2 ≤ n ≤ 10^{5}`。",
            "因为 `a[2] ≥ 0`，任何合法解都必须满足 `a[1] ≤ x`！",
            "先削掉多余的 `a[1] - x`，既最省又让后续写起来极干净。",
        ],
        size=18.5, space_after=12, line_spacing=1.36,
    )
    _ftr(s, 16)


def slide_17_p3817_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P3817 完整代码 (2/2)", "从左向右一遍扫描专削右盒 `a[i]`（行 18–29）")

    add_code_box(
        s, 64, 148, 704, P3817_CODE[17:],
        title="p3817_candy.cpp (2/2)", hl_lines=[3, 5, 6, 7],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=14, start_ln=18, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 574, 704, 80,
        "时间复杂度：**`O(n)`**（甚至不用排序！） · 空间复杂度：**`O(n)`**\n"
        "注意第 22 行 `d` 同样开 **`ll`**，防止 `a[i-1] + a[i]` 超 `int` 溢出。",
        tone="mint", size=18.8,
    )

    add_card(s, 792, 148, 424, 240, title="数学不变量验证", tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "进循环时总有 **`a[i - 1] ≤ x`**。",
            "所以 `d = a[i-1] + a[i] - x ≤ a[i]`。",
            "执行 `a[i] -= d` 后必有 **`a[i] ≥ 0`**！",
        ],
        size=18.8, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36,
    )

    add_card(s, 792, 408, 424, 246, title="样例与边界自测", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 464, 376, 170,
        [
            "`n=3, x=3, [2,2,2]` → **`1`**。",
            "`n=6, x=1, [1,6,1,2,0,4]` → **`11`**。",
            "`n=2, x=3, [5,2]` → **`4`** (`[3,0]`)。",
        ],
        size=18.8, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 17)


# =====================================================================
# 06 · 性价比贪心：洛谷 P2240《部分背包问题》
# =====================================================================
def slide_18_p2240_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 性价比贪心", "洛谷 P2240：按单价 `v/w` 降序，最后一块按比例切！")

    add_card(s, 64, 148, T.CONTENT_W, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 94, 162, 1092, 30,
        "官方样例：`n = 4`，背包容量 **`T = 50`**（每堆金币可任意分割），按 `v / w` 降序排列：",
        size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 对齐比例：x0 = 260，12 px / 单位重量（T=50 对应 600 px -> 260..860）
    x0, sc = 260, 12.0
    # 底层虚线：标出 T = 50 截断线
    add_line(s, x0 + 50 * sc, 206, x0 + 50 * sc, 514, color=T.TONES["pink"]["strong"], width_px=2.2, dash=True)
    # 剪刀切割参考线（在堆 3 的 20 处）
    add_line(s, x0 + 20 * sc, 310, x0 + 20 * sc, 372, color=T.TONES["amber"]["strong"], width_px=2.6, dash=True)

    rows = [
        ("堆 1 (10, 60)", 10, "mint", "整堆 +60", "单价 6.00", 208),
        ("堆 2 (20, 100)", 20, "sky", "整堆拿 +100.00", "单价 5.00", 264),
        ("堆 3 (30, 120)", 30, "amber", "", "单价 4.00", 320),
        ("堆 4 (15, 45)", 15, "slate", "已满，不拿", "单价 3.00", 376),
    ]
    for lbl, w_val, tone, btxt, unit_txt, ry in rows:
        add_text(s, 84, ry, 164, 42, lbl, size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
        if w_val == 30:
            _bar(s, x0, ry, 20 * sc, 42, "切走 20 → +80.00", "amber", size=17)
            _bar(s, x0 + 20 * sc, ry, 10 * sc, 42, "剩 10 舍弃", "slate", size=16)
        else:
            _bar(s, x0, ry, w_val * sc, 42, btxt, tone, size=16.5)
        add_chip(s, 888, ry + 5, 136, 32, unit_txt, tone=tone, size=16)

    # 右侧解释列
    add_text(s, 1038, 208, 152, 42, "剩容量 40", size=16.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 1038, 264, 152, 42, "剩容量 20", size=16.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 1038, 320, 152, 42, "切 20/30 满!", size=16.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 1038, 376, 152, 42, "剩容量 0", size=16.5, color=T.TEXT_MUTED, valign=MSO_ANCHOR.MIDDLE)

    # 底部背包容量标尺条（总宽 600 px = T=50）
    add_line(s, 86, 444, 1184, 444, color=T.LINE, width_px=1.4)
    add_text(s, 84, 462, 164, 46, "背包总容量 T=50", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    _bar(s, x0, 462, 10 * sc, 46, "10", "mint", size=17.5)
    _bar(s, x0 + 10 * sc, 462, 20 * sc, 46, "20 (+100)", "sky", size=17.5)
    _bar(s, x0 + 30 * sc, 462, 20 * sc, 46, "20/30 (+80)", "amber", size=17.5)
    add_rect(s, 888, 460, 296, 50, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.6, radius=10)
    add_text(s, 896, 460, 280, 50, "总价值 = **`240.00`**", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 574, T.CONTENT_W, 74,
        "核心直觉：**背包每一份容量都是等价的！**把每 1 单位重量都换给单价 **`v/w`** 最高的金币，总价值必然最大！\n"
        "用交叉相乘 `1LL * x.v * y.w > 1LL * y.v * x.w` 替代浮点除法，彻底杜绝精度误差！",
        tone="sky", size=19.2,
    )
    _ftr(s, 18)


def slide_19_p2240_vs_01(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 性价比反例", "为何 01 背包（不可切割）不能用性价比贪心？")

    add_card(s, 64, 144, T.CONTENT_W, 70, tone="white", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_text(
        s, 94, 148, 1092, 62,
        "反例：背包容量 **`W = 10`**，物品不可切割\n"
        "A `(重 6, 值 60)` 单价 `10`  ·  B `(重 5, 值 45)` 单价 `9`  ·  C `(重 5, 值 45)` 单价 `9`",
        size=18.2, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28,
    )

    # 左卡：贪心按单价先拿 A
    add_card(s, 64, 232, 560, 312, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 254, 504, 32, "性价比贪心：先抓单价最高的 A", size=22, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 比例 48 px / unit -> W=10 为 480 px (x=104..584)
    _bar(s, 104, 316, 6 * 48, 66, "物品 A  (重 6, 值 60)", "pink", size=18.5)
    add_rect(s, 104 + 6 * 48 + 4, 316, 4 * 48 - 4, 66, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.6, radius=9)
    add_text(s, 104 + 6 * 48 + 4, 316, 4 * 48 - 4, 66, "空余 4\n放不下 B/C！", size=17, color=T.TONES["slate"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
    for tlbl, tx in [("0", 104), ("6", 104 + 6 * 48), ("10", 104 + 10 * 48)]:
        add_text(s, tx - 20, 396, 40, 26, tlbl, size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_rect(s, 92, 444, 504, 72, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.4, radius=10)
    add_text(s, 102, 448, 484, 64, "浪费了 4 格容量 → 总价值 **`60`** ×\n（若能切割，还能再塞 `4/5` 个 B 得 `96`！）", size=18, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 右卡：最优拿 B + C
    add_card(s, 656, 232, 560, 312, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 254, 504, 32, "01 背包最优：改拿两件 B 和 C", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _bar(s, 696, 316, 5 * 48 - 3, 66, "物品 B  (重 5, 值 45)", "mint", size=18.5)
    _bar(s, 696 + 5 * 48 + 3, 316, 5 * 48 - 3, 66, "物品 C  (重 5, 值 45)", "mint", size=18.5)
    for tlbl, tx in [("0", 696), ("5", 696 + 5 * 48), ("10", 696 + 10 * 48)]:
        add_text(s, tx - 20, 396, 40, 26, tlbl, size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_rect(s, 684, 444, 504, 72, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=10)
    add_text(s, 694, 448, 484, 64, "严丝合缝装满 10 格 → 总价值 **`90`** √\n比贪心多赚 **`+30`**！", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(
        s, 64, 568, T.CONTENT_W, 80,
        "分水岭：**能切割（部分背包）** → 单价贪心 `O(n log n)` 必对；\n"
        "**不能切割（01 背包）** → 高单价大件留空隙，必须用 **DP**（第 24 讲）！",
        tone="amber", size=19.8,
    )
    _ftr(s, 19)


def slide_20_p2240_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P2240 完整代码 (1/3)", "结构体 `Coin` 与无误差交叉相乘 `cmp`（行 1–11）")

    add_code_box(
        s, 64, 148, 704, P2240_CODE[:11],
        title="p2240_knapsack.cpp (1/3)", hl_lines=[4, 6, 8, 10],
        size_px=18.2, line_h_px=29.2, head_h=36, pad_y=14, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 548, 704, 102,
        "核心技巧：比较 `x.v / x.w > y.v / y.w`（正数 `w`）\n"
        "等价于 `1LL * x.v * y.w > 1LL * y.v * x.w`，彻底避开浮点误差！",
        tone="violet", size=19,
    )

    add_card(s, 792, 148, 424, 240, title="为什么不用 `double`？", tone="white", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=22)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "浮点除法 `1.0 * v / w` 可能产生微差。",
            "极端相等时可能破坏 **`sort` 严格弱序**。",
            "乘 `1LL` 转 `long long`，精确无误。",
        ],
        size=18.6, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 408, 424, 242, title="前提与防错检查", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22)
    add_bullets(
        s, 816, 464, 376, 164,
        [
            "前提：`x.w > 0, y.w > 0`（乘正数）。",
            "比值相等时返回 `false`，满足严格弱序。",
            "绝不能写成 **`>=`**！",
        ],
        size=18.8, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 20)


def slide_21_p2240_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P2240 完整代码 (2/3)", "读入数据、性价比排序与主循环头（行 12–21）")

    add_code_box(
        s, 64, 148, 704, P2240_CODE[11:21],
        title="p2240_knapsack.cpp (2/3)", hl_lines=[6, 7, 8, 9],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=14, start_ln=12, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 540, 704, 110,
        "第 17 行输入顺序：P2240 先读 **重量 `w`** 再读 **价值 `v`**！\n"
        "第 20 行加上 `&& T > 0`，背包一旦装满立即提前退出！",
        tone="sky", size=19,
    )

    add_card(s, 792, 148, 424, 240, title="逐行要点解析", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "第 18 行：`sort` 按 `v/w` 降序排列。",
            "第 19 行：`ans` 必须开 **`double`**。",
            "第 20 行：双条件防无谓循环或除零。",
        ],
        size=19, space_after=12, line_spacing=1.36,
    )

    add_card(s, 792, 408, 424, 242, title="读题核对（易反坑）", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22)
    add_bullets(
        s, 816, 464, 376, 164,
        [
            "别把 `w` 和 `v` 的读入顺序写反！",
            "一旦写反，单价倒过来 → 答案全错。",
            "写完顺手对照样例 `10 60` 验一遍。",
        ],
        size=18.8, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 21)


def slide_22_p2240_code_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P2240 完整代码 (3/3)", "整堆拿 vs 按比例切割 + 保留两位输出（行 22–35）")

    add_code_box(
        s, 64, 148, 704, P2240_CODE[21:],
        title="p2240_knapsack.cpp (3/3)", hl_lines=[1, 3, 4, 8, 9, 12],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=12, start_ln=22, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 608, 704, 54,
        "第 29 行务必写 `1.0 * a[i].v * T / a[i].w`，防止整除截断小数！",
        tone="mint", size=18.5,
    )

    add_card(s, 792, 148, 424, 242, title="两条分支职责", tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 170,
        [
            "**`a[i].w <= T`**：整堆拿走，更新 `T`。",
            "**`else`**：切走最后 `T` 重量，置 `T = 0`。",
            "第 33 行：固定保留 2 位小数输出。",
        ],
        size=18.8, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36,
    )

    add_card(s, 792, 410, 424, 252, title="样例与边界核对", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22)
    add_bullets(
        s, 816, 464, 376, 176,
        [
            "官方样例 `n=4, T=50` → **`240.00`**。",
            "容量够全拿：`T=100` → **`325.00`**。",
            "小数切割：`T=10, (30,100)` → **`33.33`**。",
        ],
        size=18.6, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 22)


# =====================================================================
# 07 · 区间贪心模型一：最多不相交区间（洛谷 P1803）
# =====================================================================
def slide_23_interval_wrong_l(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 区间模型一", "反例 A：按左端点 `l` 升序选，为什么错？")

    add_card(s, 64, 158, T.CONTENT_W, 336, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 96, 184, 1088, 34, "反例输入：`[1, 10]`, `[2, 4]`, `[5, 7]`, `[8, 10]` —— 哪条最坑？", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    for tx in (140, 251, 473, 584, 807, 918, 1140):
        add_line(s, tx, 250, tx, 412, color=T.LINE, width_px=1.4, dash=True)
    add_line(s, 140, 412, 1140, 412, color=T.TEXT_MUTED, width_px=2.2)
    for tick, tx in [("1", 140), ("2", 251), ("4", 473), ("5", 584), ("7", 807), ("8", 918), ("10", 1140)]:
        add_text(s, tx - 24, 420, 48, 28, tick, size=17, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    _bar(s, 140, 258, 1000, 56, "按 l 升序先选 [1, 10] — 超长区间占满整条时间轴！（只选了 1 条）", "pink", size=19)
    _bar(s, 251, 338, 222, 52, "[2, 4] 绿解 1", "mint", size=18)
    _bar(s, 584, 338, 223, 52, "[5, 7] 绿解 2", "mint", size=18)
    _bar(s, 918, 338, 222, 52, "[8, 10] 绿解 3", "mint", size=18)

    add_callout(
        s, 64, 526, T.CONTENT_W, 110,
        "死因诊断：第一条虽然最早开始，但它**拖得太久**，把后面 3 条短区间全堵死了！\n"
        "**真正最优解 = 3 条（绿色），按左端点 `l` 排只选到 1 条 → 直接 WA！**",
        tone="pink", size=20.5,
    )
    _ftr(s, 23)


def slide_24_interval_wrong_len(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 区间模型一", "反例 B：按长度 `r - l` 升序选，为什么也错？")

    add_card(s, 64, 158, T.CONTENT_W, 336, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 96, 184, 1088, 34, "反例输入：`[1, 5]`, `[4, 6]`, `[5, 9]` —— 最短的反而害死你！", size=22, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_line(s, 640, 248, 640, 412, color=T.TONES["amber"]["strong"], width_px=2.0, dash=True)
    add_line(s, 140, 412, 1140, 412, color=T.TEXT_MUTED, width_px=2.2)
    for tick, tx in [("1", 140), ("4", 515), ("5", 640), ("6", 765), ("9", 1140)]:
        add_text(s, tx - 24, 420, 48, 28, tick, size=17, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    _bar(s, 515, 258, 250, 56, "[4, 6] 最短! (仅 1 条)", "amber", size=19)
    _bar(s, 140, 338, 500, 52, "[1, 5] 绿解 1", "mint", size=19)
    _bar(s, 640, 338, 500, 52, "[5, 9] 绿解 2", "mint", size=19)

    add_callout(
        s, 64, 526, T.CONTENT_W, 110,
        "死因诊断：最短的 `[4, 6]` 刚好**骑在两条长区间的接缝正中间**，选了它两条都废掉！\n"
        "正确钥匙只有一把：**按右端点 `r` 升序** — 早结束，才能给后面腾出最大空间！",
        tone="mint", size=20.5,
    )
    _ftr(s, 24)


def slide_25_interval_proof(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 正确性证明", "替换论证：把 `opt_{1}` 换成最早结束的 `g_{1}`")

    add_card(s, 64, 156, T.CONTENT_W, 294, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(
        s, 96, 180, 1088, 32,
        "设贪心第 1 条为 `g_{1}`（所有区间里右端点最小），任取某最优解 `{opt_{1}, opt_{2}, opt_{3}, ...}`",
        size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_line(s, 456, 232, 456, 376, color=T.TONES["mint"]["strong"], width_px=2.6, dash=True)
    _bar(s, 116, 238, 340, 56, "贪心第 1 条 g_{1}（结束最靠左）", "mint", size=18.5)
    _bar(s, 210, 314, 370, 56, "假设某最优解第 1 条 opt_{1}", "violet", size=18.5)
    _bar(s, 616, 314, 240, 56, "opt_{2}", "sky", size=19)
    _bar(s, 886, 314, 270, 56, "opt_{3}", "sky", size=19)

    add_text(
        s, 96, 396, 1088, 38,
        "因为 **`g_{1}.r ≤ opt_{1}.r`**，把 `opt_{1}` 替换成 `g_{1}`，**绝不会撞上 `opt_{2}, opt_{3}`**，总数一点没少！",
        size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 480, T.CONTENT_W, 158, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 502, 1088, 30, "一步不吃亏，归纳到最后就是全局最优！", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 96, 544, 1088, 82,
        [
            "确定 `g_{1}` 一定能出现在某个最优解中后，删掉所有与 `g_{1}` 冲突的区间，",
            "剩下的问题规模变小、结构完全相同 —— 重复同样选择，就得到了**最多不相交集合**！",
        ],
        size=19.5, space_after=8, line_spacing=1.35,
    )
    _ftr(s, 25)


def slide_26_interval_endpoint_rule(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 细节把控", "选完 `g_{1}` 后维护 `lastR`：写 `>=` 还是 `>`？")

    add_card(s, 64, 162, 560, 316, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 190, 500, 34, "允许端点相接（洛谷 P1803）", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    _bar(s, 106, 250, 224, 52, "[0, 2]", "mint", size=20)
    _bar(s, 330, 250, 224, 52, "[2, 4]", "sky", size=20)
    add_text(s, 94, 326, 500, 74, "上一场 2 点结束，下一场 2 点开场：\n**不算冲突**，两场都能参加！", size=20, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.45)
    add_rect(s, 94, 408, 500, 48, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.5, radius=10)
    add_text(s, 104, 408, 480, 48, "判断写：**`if (s[i].l >= lastR)`**", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 162, 560, 316, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 686, 190, 500, 34, "不允许共用端点（严格不相交）", size=23, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    _bar(s, 698, 250, 224, 52, "[0, 2]", "amber", size=20)
    _bar(s, 922, 250, 224, 52, "[2, 4] 冲突", "pink", size=19)
    add_text(s, 686, 326, 500, 74, "如果题面规定“共用端点也算重叠”：\n`[0, 2]` 与 `[2, 4]` **不能同时选**！", size=20, color=T.TEXT, align=PP_ALIGN.CENTER, line_spacing=1.45)
    add_rect(s, 686, 408, 500, 48, fill=T.WHITE, border=T.TONES["amber"]["strong"], border_w=1.5, radius=10)
    add_text(s, 696, 408, 480, 48, "判断改：**`if (s[i].l > lastR)`**", size=20, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 514, T.CONTENT_W, 122,
        "初值防坑提醒：\n"
        "P1803 比赛时间从 `0` 开始，设 `lastR = -1` 足够安全；\n"
        "但若其他题坐标可能低至 `-10^{9}`，务必把初值改成 **`lastR = -2000000000`**！",
        tone="sky", size=19.5, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 26)


def slide_27_interval_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 逐条手推表", "按 `r` 升序排完后，逐条检查 `l >= lastR`")

    add_table(
        s, 64, 158, T.CONTENT_W, 356,
        headers=["序号", "区间 `[l, r]`", "当前 `lastR`", "判断 `l >= lastR`", "决策", "更新后状态"],
        rows=[
            ["1", "`[0, 2]`", "-1", "`0 >= -1` 真", "**选中**", "`lastR=2, ans=1`"],
            ["2", "`[1, 3]`", "2", "`1 >= 2` 假", "跳过（冲突）", "`lastR=2, ans=1`"],
            ["3", "`[2, 4]`", "2", "`2 >= 2` 真", "**选中**", "`lastR=4, ans=2`"],
            ["4", "`[3, 6]`", "4", "`3 >= 4` 假", "跳过（冲突）", "`lastR=4, ans=2`"],
            ["5", "`[4, 7]`", "4", "`4 >= 4` 真", "**选中**", "`lastR=7, ans=3`"],
        ],
        col_widths=[90, 156, 156, 224, 210, 316],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "pink", "mint", "pink", "mint"],
    )

    add_callout(
        s, 64, 544, T.CONTENT_W, 96,
        "最终答案：**`ans = 3`**（选中 `[0, 2]`, `[2, 4]`, `[4, 7]`）！\n"
        "注意：整个 `for` 循环只扫描一遍数组，选定后**无需回头**修改之前的决策。",
        tone="mint", size=20.5,
    )
    _ftr(s, 27)


def slide_28_p1803_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · P1803 完整代码 (1/2)", "结构体 `Seg`、右端点排序与读入（行 1–15）")

    add_code_box(
        s, 64, 148, 704, P1803_CODE[:15],
        title="p1803_interval.cpp (1/2)", hl_lines=[2, 6, 8, 10, 15],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 614, 704, 48,
        "`n ≤ 10^{6}` 数据量大，全局开 `s[Maxn + 5]` 并用 `scanf` 加速！",
        tone="amber", size=18,
    )

    add_card(s, 792, 148, 424, 240, title="逐行要点解析", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "`struct Seg` 保存每条线段 `l, r`。",
            "第 10 行：**只按右端点 `r` 升序**！",
            "全局大数组放栈外，防爆栈 (RE)。",
            "`Maxn = 1000000`，共约 `8 MB`。",
        ],
        size=19, space_after=10, line_spacing=1.35,
    )

    add_card(s, 792, 408, 424, 254, title="为什么要 `scanf`？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 464, 376, 178,
        [
            "最多读入 **`2 × 10^{6}`** 个整数。",
            "未关闭同步的 `cin` 可能超时 TLE。",
            "直接用 `scanf / printf` 简单稳妥，无需额外配置。",
        ],
        size=19, space_after=12, line_spacing=1.36,
    )
    _ftr(s, 28)


def slide_29_p1803_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · P1803 完整代码 (2/2)", "排序后一遍扫描选最多区间（行 16–30）")

    add_code_box(
        s, 64, 148, 704, P1803_CODE[15:],
        title="p1803_interval.cpp (2/2)", hl_lines=[3, 4, 7, 9, 10],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=16, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 614, 704, 48,
        "时间复杂度：**`O(n log n)`**（排序主导） · 空间复杂度：**`O(n)`**",
        tone="mint", size=18.5,
    )

    add_card(s, 792, 148, 424, 236, title="关键变量职责", tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 162,
        [
            "`lastR`：上一场已选区间的结束时间。",
            "`ans`：目前已经选下的区间总数。",
            "遇 `s[i].l >= lastR` 选中，更新 `lastR`。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35,
    )

    add_card(s, 792, 404, 424, 258, title="样例与边界核对", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 458, 376, 184,
        [
            "样例：`[0,2],[2,4],[1,3]` → **`2`**。",
            "极端：`n = 1` 且 `[0, 0]` → **`1`**。",
            "负数坐标题：`lastR` 改 **`-2000000000`**。",
        ],
        size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 29)


# =====================================================================
# 08 · 区间贪心模型二：区间选点
# =====================================================================
def slide_30_points_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 区间模型二", "区间选点：最少放几个点，盖住所有区间？")

    add_card(s, 64, 156, T.CONTENT_W, 338, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(
        s, 96, 180, 1088, 32,
        "问题：给 `n` 条闭区间，选最少个点，使得**每条区间里至少包含 1 个点**（按右端点 `r` 升序！）",
        size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_line(s, 351, 232, 351, 412, color=T.TONES["pink"]["strong"], width_px=2.4, dash=True)
    add_line(s, 720, 232, 720, 412, color=T.TONES["pink"]["strong"], width_px=2.4, dash=True)

    _bar(s, 130, 244, 221, 46, "区间 1: [1, 4]", "sky", size=18)
    _bar(s, 278, 304, 221, 46, "[3, 6]（含点 4！）", "mint", size=17.5)
    _bar(s, 425, 364, 295, 46, "区间 3: [5, 9]", "sky", size=18)

    add_circle(s, 351, 267, 10, fill=T.TONES["pink"]["strong"], border=T.WHITE, border_w=2.2)
    add_circle(s, 720, 387, 10, fill=T.TONES["pink"]["strong"], border=T.WHITE, border_w=2.2)
    add_chip(s, 287, 422, 128, 38, "点 1 = 4", tone="pink", size=17)
    add_chip(s, 656, 422, 128, 38, "点 2 = 9", tone="pink", size=17)

    add_rect(s, 796, 240, 388, 174, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.4, radius=14)
    add_text(
        s, 816, 256, 348, 142,
        "为什么放在**右端点 `r`**？\n\n"
        "因为区间已按 `r` 升序排列，把点尽量靠右放，才有最大机会**顺带扎穿**后面区间！",
        size=18.5, color=T.TONES["violet"]["text"], bold=True, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 526, T.CONTENT_W, 110,
        "策略一句话：按 **`r` 升序**排序！\n"
        "若当前区间左端大于上一个点（**`s[i].l > lastP`**），就在它的最右端 **`s[i].r`** 新放一个点！",
        tone="violet", size=20.5,
    )
    _ftr(s, 30)


def slide_31_points_duality(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 对偶结论", "为什么最少点数 = 最多不相交区间数？")

    add_card(s, 64, 160, 560, 310, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 188, 500, 34, "下界证明：点数 ≥ 最多不相交数 `k`", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 94, 244, 500, 194,
        [
            "假如你已经挑出了 `k` 条**两两互不重叠**的区间。",
            "没有任何 1 个点能同时扎中其中两条！",
            "因此至少需要 **`k` 个点**才能把它们全盖住。",
        ],
        size=20, space_after=14, line_spacing=1.40,
    )

    add_card(s, 656, 160, 560, 310, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 188, 500, 34, "构造证明：贪心恰好只用 `k` 个点", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 686, 244, 500, 194,
        [
            "若 `l > lastP`，就把点放在 **`r`**。",
            "这说明 `s[i]` 与上一区间**完全不相交**！",
            "选出的放点区间互不相交，点数恰为 **`k`**！",
        ],
        size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.40,
    )

    add_callout(
        s, 64, 508, T.CONTENT_W, 128,
        "对偶定理：**最少选点数 = 最多严格不相交区间数**！\n"
        "对比 P1803：若题面都是闭区间，**放点写 `l > lastP`**（重合点算已覆盖）；\n"
        "而 P1803（允许端点相接）写 **`l >= lastR`**，只差一个等号，千万别混！",
        tone="amber", size=19.5, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 31)


def slide_32_points_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 区间选点手推", "4 条闭区间按 `r` 升序：逐条判断是否放新点")

    add_table(
        s, 64, 158, T.CONTENT_W, 336,
        headers=["序号", "区间 `[l, r]`", "上一个点 `lastP`", "判断条件", "操作", "更新后 `lastP` / `ans`"],
        rows=[
            ["1", "`[1, 4]`", "无", "`i == 1` 首条必放", "**在 4 放新点**", "`lastP=4, ans=1`"],
            ["2", "`[3, 6]`", "4", "`3 > 4` 假", "已被点 4 覆盖", "`lastP=4, ans=1`"],
            ["3", "`[4, 7]`", "4", "`4 > 4` 假", "端点 4 已覆盖！", "`lastP=4, ans=1`"],
            ["4", "`[5, 9]`", "4", "`5 > 4` 真", "**在 9 放新点**", "`lastP=9, ans=2`"],
        ],
        col_widths=[90, 156, 178, 210, 216, 302],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "sky", "mint"],
    )

    add_callout(
        s, 64, 526, T.CONTENT_W, 110,
        "重点看第 3 行：`[4, 7]` 的左端恰好等于点 **`4`**！因为是闭区间，点 `4` 已经在里面，不用再放点！\n"
        "最终仅需 **`2` 个点（4 和 9）**就能扎穿全部 4 条区间！",
        tone="violet", size=20,
    )
    _ftr(s, 32)


def slide_33_points_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 区间选点代码 (1/2)", "结构体与按右端点升序排序（行 1–15）")

    add_code_box(
        s, 64, 148, 704, POINTS_CODE[:15],
        title="interval_points.cpp (1/2)", hl_lines=[4, 8, 10],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 614, 704, 48,
        "排序模板与 P1803 **完全一致**：按右端点 `r` 升序！",
        tone="violet", size=18.5,
    )

    add_card(s, 792, 148, 424, 240, title="和 P1803 复用框架", tone="white", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "`struct Seg` 存左右端点 `l, r`。",
            "同样的 `cmp`: `return x.r < y.r;`。",
            "学透一个模型，直接举一反三拿下另一个！",
        ],
        size=19, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.38,
    )

    add_card(s, 792, 408, 424, 254, title="常见题面变装", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 464, 376, 178,
        [
            "“最少射几支箭能扎破所有气球”",
            "“最少设几个监控覆盖所有班次”",
            "本质全都是**区间选点**！",
        ],
        size=19.5, space_after=14, line_spacing=1.38,
    )
    _ftr(s, 33)


def slide_34_points_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 区间选点代码 (2/2)", "贪心放点主循环与边界核对（行 16–30）")

    add_code_box(
        s, 64, 148, 704, POINTS_CODE[15:],
        title="interval_points.cpp (2/2)", hl_lines=[4, 7, 9, 10],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=16, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 614, 704, 48,
        "坐标超 `int`（如 `-10^{18}`）时，把 `l, r, lastP` 改成 `long long` 即可！",
        tone="amber", size=18,
    )

    add_card(s, 792, 148, 424, 240, title="关键细节剖析", tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "`i == 1` 短路：首条必放点，不怕极小负数！",
            "严格 **`>`**：`[1,4]`、`[4,7]` 共用点 4。",
            "复杂度：`O(n log n)`（排序主导）。",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 408, 424, 254, title="样例与边界核对", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 464, 376, 178,
        [
            "`[1,4],[3,6],[4,7],[5,9]` → **`2`**。",
            "全负数：`[-2e9,-1e9]` → **`1`**。",
            "单点区间：`[3,3], [3,3]` → **`1`**。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 34)


# =====================================================================
# 09 · 区间贪心模型三：区间覆盖
# =====================================================================
def slide_35_cover_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 区间模型三", "区间覆盖：最少区间严丝合缝盖住 `[0, T]`")

    add_card(s, 64, 154, T.CONTENT_W, 276, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(
        s, 96, 176, 1088, 30,
        "目标 `[0, 10]`：从 `cur = 0` 出发，每次在所有能接上的区间（`l ≤ cur`）里**挑最远 `r`！**",
        size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    for tx in (140, 540, 840, 1140):
        add_line(s, tx, 224, tx, 382, color=T.LINE, width_px=1.6, dash=True)
    add_line(s, 140, 382, 1140, 382, color=T.TEXT_MUTED, width_px=2.4)
    for lbl, tx in [("0", 140), ("3", 440), ("4", 540), ("7", 840), ("10", 1140)]:
        add_text(s, tx - 24, 388, 48, 28, lbl, size=17, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    _bar(s, 140, 228, 300, 38, "[0, 3] 较短，跳过", "slate", size=17)
    _bar(s, 140, 276, 400, 38, "第 1 选: [0, 4]（最远!）", "mint", size=17.5)
    _bar(s, 640, 276, 500, 38, "第 3 选: [5, 10]（到终点!）", "violet", size=17.5)
    _bar(s, 340, 326, 500, 38, "第 2 选: [2, 7]（l ≤ 4 中最远）", "sky", size=17.5)

    add_card(s, 64, 458, 560, 184, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 484, 500, 32, "排序方向与前两个模型相反！", size=22.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 94, 530, 500, 96,
        [
            "区间覆盖必须按**左端点 `l` 升序**排序！",
            "维护已覆盖终点 `cur`，扫 `l ≤ cur` 找最大 `r`。",
        ],
        size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.35,
    )

    add_card(s, 656, 458, 560, 184, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 686, 484, 500, 32, "什么时候判定“无解”？", size=22.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(
        s, 686, 530, 500, 96,
        [
            "扫完所有接得上的区间，发现 **`far == cur`**！",
            "说明中间出现**断层空隙**，立刻输出 **`-1`**。",
        ],
        size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.35,
    )
    _ftr(s, 35)


def slide_36_cover_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 区间覆盖手推", "目标 `[0, 10]`：按 `l` 排序后推进 `cur` 与 `far`")

    add_table(
        s, 64, 158, T.CONTENT_W, 332,
        headers=["轮次", "当前 `cur`", "所有 `l ≤ cur` 的候选区间", "最远 `far`", "选中结果"],
        rows=[
            ["第 1 轮", "0", "`[0, 3]`, `[0, 4]`", "4", "选 `[0, 4]` → `cur=4, ans=1`"],
            ["第 2 轮", "4", "`[2, 7]`", "7", "选 `[2, 7]` → `cur=7, ans=2`"],
            ["第 3 轮", "7", "`[5, 10]`", "10", "选 `[5, 10]` → `cur=10, ans=3`"],
            ["结束", "10", "`cur >= T (10)` 满足条件", "—", "跳出循环，输出 **`3`**"],
        ],
        col_widths=[120, 140, 352, 140, 400],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", "violet", "amber"],
    )

    add_callout(
        s, 64, 522, T.CONTENT_W, 114,
        "双指针小技巧：指针 **`i` 只往右走不回头**！\n"
        "因为上一轮扫过的区间 `l` 都 `≤ 旧 cur`，右端也已纳入过比较，绝不需要重复扫描。\n"
        "如果某一轮出现断层（例如 `[0, 4]` 后下一条是 `[6, 10]`），则 `far == cur == 4`，立刻输出 **`-1`**！",
        tone="pink", size=19.5, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 36)


def slide_37_cover_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 区间覆盖代码 (1/3)", "结构体、按左端点升序与读入 `n, T`（行 1–15）")

    add_code_box(
        s, 64, 148, 704, COVER_CODE[:15],
        title="cover_interval.cpp (1/3)", hl_lines=[4, 8, 10, 14, 15],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 614, 704, 48,
        "注意第 10 行：**`return x.l < y.l;`**（与前两个模型正好相反！）",
        tone="amber", size=18.5,
    )

    add_card(s, 792, 148, 424, 240, title="逐行要点解析", tone="white", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "目标是盖住连续区间 **`[0, T]`**。",
            "按 `l` 排，保证 `l ≤ cur` 连续出现。",
            "右端点顺序无所谓，内层会取 `max`。",
        ],
        size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36,
    )

    add_card(s, 792, 408, 424, 254, title="非零起点怎么改？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 464, 376, 178,
        [
            "若目标是盖住 **`[S, T]`** 而非 `[0, T]`：",
            "第 19 行直接改成 **`cur = S`**！",
            "其余代码一行都不用动！",
        ],
        size=19.5, space_after=12, line_spacing=1.38,
    )
    _ftr(s, 37)


def slide_38_cover_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 区间覆盖代码 (2/3)", "排序与双指针找最远右端 `far`（行 16–27）")

    add_code_box(
        s, 64, 148, 704, COVER_CODE[15:27],
        title="cover_interval.cpp (2/3)", hl_lines=[3, 4, 7, 8, 10],
        size_px=18.2, line_h_px=28.2, head_h=36, pad_y=13, start_ln=16, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 574, 704, 80,
        "特别注意第 23 行：**`i <= n && s[i].l <= cur`**\n"
        "两个条件顺序不能颠倒，短路求值保护 `s[i]` 不越界！",
        tone="sky", size=19,
    )

    add_card(s, 792, 148, 424, 240, title="为什么 `far = cur`？", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 816, 202, 376, 168,
        [
            "如果本轮所有候选区间都无法突破 `cur`；",
            "内层结束时就会严格保持 **`far == cur`**。",
            "这恰好充当“断层无解”的完美信号！",
        ],
        size=19, space_after=12, line_spacing=1.36,
    )

    add_card(s, 792, 408, 424, 246, title="均摊时间复杂度", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 464, 376, 170,
        [
            "别被两层 `while` 吓到！",
            "`i` 从 `1` 单调递增到 `n+1`，绝不回退。",
            "循环总计 **`O(n)`**，总计 **`O(n log n)`**。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, 38)


def slide_39_cover_code_3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 区间覆盖代码 (3/3)", "无解拦截 `-1` 与推进终点 `cur`（行 28–38）")

    add_code_box(
        s, 64, 148, 704, COVER_CODE[27:],
        title="cover_interval.cpp (3/3)", hl_lines=[1, 3, 4, 6, 7],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=13, start_ln=28, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 548, 704, 102,
        "思考：如果忘记写第 28–32 行的 `if (far == cur)` 会发生什么？\n"
        "`cur` 永远不动、外层 `while (cur < T)` 变成**死循环超时 TLE**！",
        tone="pink", size=19,
    )

    add_card(s, 792, 148, 424, 244, title="特殊边界实测", tone="white", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=22.5)
    add_table(
        s, 812, 204, 384, 170,
        ["场景", "输入片段", "输出"],
        [
            ["零长度", "`T = 0`", "`0`"],
            ["头缺口", "`[1, 5]`, `T=5`", "`-1`"],
            ["中缺口", "`[0,4],[6,10]`", "`-1`"],
            ["尾缺口", "`[0, 4]`, `T=5`", "`-1`"],
        ],
        col_widths=[102, 198, 84],
        header_size=17.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "pink", "pink", "pink"],
    )

    add_card(s, 792, 412, 424, 238, title="整数点覆盖变体", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 816, 466, 376, 164,
        [
            "只覆盖整数点：`[1,3]` 接 `[4,6]` 无缝！",
            "把 `s[i].l <= cur` 改为 **`s[i].l <= cur + 1`**，按题目口径核对！",
        ],
        size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.38,
    )
    _ftr(s, 39)


# =====================================================================
# 10 · 区间贪心模型四：区间分组
# =====================================================================
def slide_40_group_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 区间模型四", "区间分组：最少分几组，使同组互不相交？")

    add_card(s, 64, 148, T.CONTENT_W, 394, tone="white", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(
        s, 94, 162, 1092, 30,
        "按左端点 `l` 升序依次分配：`[1, 5]`, `[2, 4]`, `[3, 7]`, `[5, 8]`, `[6, 9]`",
        size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 坐标轴参数：t=0 -> x=180, t=10 -> x=1080 (90 px / unit? 右侧要放 end=x 芯片，改为 x0=180, sc=82 px/unit -> t=10 为 1000)
    x0, sc = 184, 82.0

    # 先画竖向峰值扫描虚线（t = 3.5 -> 184 + 287 = 471）严格放在底层！
    scan_x = x0 + 3.5 * sc
    add_line(s, scan_x, 232, scan_x, 466, color=T.TONES["pink"]["strong"], width_px=2.8, dash=True)
    add_chip(s, scan_x - 134, 200, 268, 30, "扫描线 t = 3.5：重叠 3 条！", tone="pink", size=16)

    # 时间轴底线与刻度（底层）
    add_line(s, x0, 466, x0 + 10 * sc, 466, color=T.TEXT_MUTED, width_px=2.2)
    for t in range(11):
        tx = x0 + t * sc
        add_line(s, tx, 460, tx, 472, color=T.TEXT_MUTED, width_px=1.6)
        add_text(s, tx - 18, 474, 36, 26, str(t), size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    # 分组行背景淡带 + 组名标签
    group_rows = [
        ("组 1", 248, "sky", "end = 9"),
        ("组 2", 318, "mint", "end = 8"),
        ("组 3", 388, "violet", "end = 7"),
    ]
    for gname, ry, gtone, gend in group_rows:
        add_chip(s, 86, ry + 6, 80, 38, gname, tone=gtone, size=17)
        add_chip(s, 1028, ry + 6, 152, 38, gend, tone=gtone, size=16.5)

    # 前景区间条（全部精确按 [l, r] 比例放置）
    _bar(s, x0 + 1 * sc, 248, 4 * sc, 50, "[1, 5] (第 1 放)", "sky", size=17.5)
    _bar(s, x0 + 6 * sc, 248, 3 * sc, 50, "[6, 9] (复用组 1)", "sky", size=16.5)

    _bar(s, x0 + 2 * sc, 318, 2 * sc, 50, "[2, 4] (第 2)", "mint", size=16.5)
    _bar(s, x0 + 5 * sc, 318, 3 * sc, 50, "[5, 8] (复用组 2)", "mint", size=16.5)

    _bar(s, x0 + 3 * sc, 388, 4 * sc, 50, "[3, 7] (新开组 3)", "violet", size=17.5)

    add_text(
        s, 94, 506, 1092, 26,
        "提示：每个区间优先塞进**当前结束最早（`end` 最小）**的组；塞不下就新开一组！（同色 = 同组，零冲突）",
        size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 562, T.CONTENT_W, 84,
        "下界证明：在 `t = 3.5` 时刻有 **3 条区间同时存在**，至少需要 3 组！\n"
        "贪心恰好分出了 **3 组** → 结论：**最少组数 = 最大同时重叠区间数**！",
        tone="mint", size=20,
    )
    _ftr(s, 40)


def slide_41_group_algo(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 区间分组思路", "左端点排序 + 小根堆 vs 差分扫描线")

    # 顶部双卡对比两种实现思路
    add_card(s, 64, 150, 560, 272, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 90, 174, 508, "1", "左端点排序 + 小根堆（可输出分组方案）", tone="sky", r=17, num_size=16, title_size=20.5)
    add_bullets(
        s, 90, 226, 508, 178,
        [
            "所有区间按左端点 **`l` 升序**排序。",
            "小根堆维护每组最晚结束时间 `end`。",
            "堆顶 `minEnd ≤ l`：弹出旧 `end` 压入 `r`。",
            "否则：直接压入 `r`（新开一组）。",
        ],
        size=18.0, space_after=11, line_spacing=1.34,
    )

    add_card(s, 656, 150, 560, 272, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 682, 174, 508, "2", "差分 / 扫描线（只求最少组数更短！）", tone="violet", r=17, num_size=16, title_size=20.5)
    add_bullets(
        s, 682, 226, 508, 178,
        [
            "拆成两个事件：`(l, +1)` 与 `(r, -1)`。",
            "按坐标排（允许相接时 **`-1` 在 `+1` 前**）。",
            "累加 `cnt += delta`，记录峰值 `maxCnt`。",
            "无需建堆，代码极短、同样 `O(n log n)`！",
        ],
        size=18.0, bullet_color=T.TONES["violet"]["strong"], space_after=11, line_spacing=1.34,
    )

    # 中部：5 条区间的小根堆演化条（原生矢量示意）
    add_card(s, 64, 438, T.CONTENT_W, 122, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 88, 448, 1100, 28, "上页 5 条区间的小根堆状态演化（始终只看堆顶最小 `end`）：", size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    heap_steps = [
        ("[1, 5] 开组", "{ 5 }", "sky", 88, 170),
        ("[2, 4] 开组", "{ 4, 5 }", "mint", 296, 176),
        ("[3, 7] 开组", "{ 4, 5, 7 }", "violet", 510, 198),
        ("[5, 8] 顶 4≤5", "{ 5, 7, 8 }", "mint", 746, 198),
        ("[6, 9] 顶 5≤6", "{ 7, 8, 9 }", "sky", 982, 206),
    ]
    for idx, (top_lbl, h_txt, htone, hx, hw) in enumerate(heap_steps):
        add_text(s, hx, 480, hw, 22, top_lbl, size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, hx, 504, hw, 42, fill=T.TONES[htone]["fill"], border=T.TONES[htone]["strong"], border_w=1.6, radius=9)
        add_text(s, hx + 4, 504, hw - 8, 42, h_txt, size=17.5, color=T.TONES[htone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        if idx < len(heap_steps) - 1:
            nx = heap_steps[idx + 1][3]
            add_arrow(s, hx + hw + 5, 525, nx - 5, 525, color=T.PRIMARY, width_px=2.2)

    add_callout(
        s, 64, 576, T.CONTENT_W, 78,
        "预告：**第 12 讲《优先队列与堆》**将用 `priority_queue` 小根堆完整实现！\n"
        "严格不相交（端点冲突）时：条件改 **`minEnd < l`**（差分同坐标 `+1` 排 `-1` 前）。",
        tone="amber", size=18.5,
    )
    _ftr(s, 41)


# =====================================================================
# 11 · 四大模型速查 + 12 · 验证心法与 DP 辨析
# =====================================================================
def slide_42_four_models_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 四大模型速查", "一张表彻底分清区间贪心四大模型")

    add_table(
        s, 64, 158, T.CONTENT_W, 336,
        headers=["模型", "优化目标", "排序键", "核心判断与更新", "备注 / 无解"],
        rows=[
            ["调度 (P1803)", "最多互不重叠", "**`r` 升序**", "`l >= lastR` 选，`lastR = r`", "不会无解"],
            ["区间选点", "最少点全覆盖", "**`r` 升序**", "`l > lastP` 放，`lastP = r`", "对偶最多不相交"],
            ["区间覆盖", "最少段盖 `[0,T]`", "**`l` 升序**", "`l <= cur` 取最远，`cur = far`", "`far==cur` → `-1`"],
            ["区间分组", "最少几组不相交", "**`l` 升序**", "小根堆顶 `<= l` 复用，否则新开", "第 12 讲堆实现"],
        ],
        col_widths=[178, 200, 140, 410, 224],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "violet", "amber", "sky"],
    )

    add_callout(
        s, 64, 520, T.CONTENT_W, 118,
        "速记口诀：**挑互不冲突 / 放最少点 → 按右端点 `r` 升序；拼整段 / 动态分组 → 按左端点 `l` 升序！**\n"
        "遇到变形题（开闭区间、整数网格点 `cur + 1`），动手拿 2 条相接区间验一下 `>=` 与 `>`！",
        tone="sky", size=19.8,
    )
    _ftr(s, 42)


def slide_43_how_to_verify(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 考场验证心法", "怎么确定自己的贪心是对的？三步排雷！")

    steps = [
        ("1", "举极小反例", "sky", "拿 3~4 个数，\n刻意造“大夹小”、\n“长压短”来攻击自己！", 64),
        ("2", "尝试两行证明", "mint", "尝试用**邻项交换**或\n**替换论证**说明：\n不按我选只会更差！", 460),
        ("3", "小数据暴力对拍", "violet", "写 15 行暴力程序，\n随机跑 100 组小数据\n对比答案抓假贪心！", 856),
    ]
    for num, title, tone, desc, x in steps:
        add_card(s, x, 162, 360, 294, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, 192, 312, num, title, tone=tone, r=19, num_size=17, title_size=22.5)
        add_text(s, x + 26, 268, 308, 162, desc, size=20, color=T.TEXT_SUB, line_spacing=1.52)

    add_arrow(s, 428, 309, 456, 309, color=T.PRIMARY, width_px=2.8)
    add_arrow(s, 824, 309, 852, 309, color=T.PRIMARY, width_px=2.8)

    add_callout(
        s, 64, 496, T.CONTENT_W, 136,
        "考场忠告：**假贪心常常能轻松通过题目样例，一交评测机直接 WA 一片！**\n"
        "最稳的做法：对拍造 `n = 5~6` 的随机小数据；一旦抓到一组 `贪心 != 暴力`，\n"
        "马上顺着这组反例分析死因 —— 30 秒救回整道题！",
        tone="pink", size=19.5, align=PP_ALIGN.LEFT,
    )
    _ftr(s, 43)


def slide_44_greedy_vs_dp(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 选型辨析", "贪心 vs 动态规划 (DP)：考场怎么选？")

    add_table(
        s, 64, 162, T.CONTENT_W, 320,
        headers=["对比维度", "贪心算法（本讲）", "动态规划（第 24–27 讲）"],
        rows=[
            ["决策方式", "每步直接敲定眼前最优，**不回头**", "比较所有可能转移，**全局寻优**"],
            ["正确性保障", "需局部最优推出全局最优（易假）", "状态与转移完整就**一定正确**"],
            ["典型题型", "排队接水、部分背包、无权区间", "任意硬币凑钱、01 背包、带权区间"],
            ["时间复杂度", "通常 `O(n)` ~ `O(n log n)`", "通常 `O(n^{2})` 或 `O(n × W)`"],
        ],
        col_widths=[200, 476, 476],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", None],
    )

    add_callout(
        s, 64, 514, T.CONTENT_W, 120,
        "经典分水岭：**无权区间 / 部分背包** → 贪心 `O(n log n)` 秒杀；\n"
        "**带权区间 / 01 背包 / 任意面额凑钱** → 贪心立刻失效，必须用 **DP**！",
        tone="violet", size=20,
    )
    _ftr(s, 44)


# =====================================================================
# 13 · 结构化避坑卡（2 页 × 3 张 = 6 个高频失误）
# =====================================================================
def slide_45_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "13 · 避坑清单 (1/2)", "写贪心前必查的前 3 个致命失误")

    pitfalls = [
        (
            "01", "没验反例就盲写",
            "看到最多/最少就凭直觉猜贪心",
            "凑 6 元直接选最大面额 4",
            "先造 {1,3,4} 反例或暴力对拍",
            "猜贪心先找反例，找不到再证明！",
            "pink",
        ),
        (
            "02", "区间排序键选反",
            "混淆“挑不相交”与“覆盖/分组”",
            "P1803 写 return x.l < y.l;",
            "调度/选点排 r，覆盖/分组排 l",
            "挑点排右端，覆盖分组排左端！",
            "amber",
        ),
        (
            "03", "端点相接符号错",
            "没审清共用端点算不算冲突",
            "闭区间选点写 if (l >= lastP)",
            "允许相接 >=，闭区间选点 >",
            "拿 [1,4] 和 [4,7] 亲手试一下！",
            "violet",
        ),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 152, cw, 412, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "口诀：**先反例排雷  ·  再认清排序键  ·  最后拿两条相接区间验等号！**",
        tone="sky", size=20.5,
    )
    _ftr(s, 45)


def slide_46_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "13 · 避坑清单 (2/2)", "提交 AC 前必查的后 3 个代码失误")

    pitfalls = [
        (
            "04", "排序丢掉原编号",
            "只排时间数组，找不到原下标",
            "sort(t + 1, t + n + 1);",
            "struct P { int id; ll t; };",
            "只要输出原序号，一律绑 struct！",
            "sky",
        ),
        (
            "05", "累加强制爆 int",
            "P1223/P3817 用 int 存总和或 a[]",
            "int ans = 0; a[i] -= d;",
            "typedef long long ll; ll ans;",
            "先算清最坏总和，该开 ll 全开！",
            "amber",
        ),
        (
            "06", "浮点比价/漏判无解",
            "用 double 排单价或覆盖漏断层",
            "return 1.0 * x.v / x.w > ...;",
            "1LL * x.v * y.w\n> 1LL * y.v * x.w",
            "比值改交叉相乘，覆盖必判 -1！",
            "mint",
        ),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 152, cw, 412, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "提交前 10 秒自检：负数初值设 `-2e9` 了吗？`P2240` 输出强转 `1.0 *` 了吗？",
        tone="amber", size=20,
    )
    _ftr(s, 46)


# =====================================================================
# 14 · 总结与练习
# =====================================================================
def slide_47_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "14 · 总结与练习", "一页回顾第 8 讲 & 洛谷必刷题单")

    add_card(s, 64, 152, 560, 408, title="一定要带走的 5 个核心", tone="white", radius=16, accent_top=T.PRIMARY, title_size=23)
    add_bullets(
        s, 92, 208, 504, 224,
        [
            "**反例警觉**：`{1, 3, 4}` 凑 `6`、01 背包反例。",
            "**邻项交换**：比较 `(A, B)` 与 `(B, A)` 推 `cmp`。",
            "**线性局部**：`P3817` 削右端 `a[i]` 兼顾下一对。",
            "**性价比**：`P2240` 交叉相乘排 `v/w` 降序。",
            "**区间四大模型**：调度/选点排 `r`，覆盖/分组排 `l`。",
        ],
        size=18.6, space_after=11, line_spacing=1.35,
    )
    add_rect(s, 92, 444, 504, 92, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.4, radius=12)
    add_text(
        s, 106, 452, 476, 76,
        "速记口诀：**调度选点排右端，覆盖分组排左端；**\n"
        "拿不准对错先找小反例，绝不盲写！",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_card(s, 656, 152, 560, 408, title="洛谷课后必刷题单", tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_table(
        s, 680, 210, 512, 290,
        headers=["题号", "题目名称", "巩固重点"],
        rows=[
            ["P1223", "排队接水", "邻项交换 + `ll`"],
            ["P3817", "小 A 的糖果", "线性削右端 + `ll`"],
            ["P2240", "部分背包问题", "交叉相乘性价比"],
            ["P1803", "线段覆盖", "区间调度模板"],
            ["P1094", "纪念品分组", "排序 + 首尾配对"],
        ],
        col_widths=[108, 178, 226],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )
    add_text(
        s, 672, 512, 528, 34,
        "建议顺序：P1223 → P3817 → P2240 → P1803 → P1094",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 580, T.CONTENT_W, 68,
        "下一讲 · 第 9 讲《二分查找与二分答案》：在单调性上把暴力查找压成 `O(log n)`！",
        tone="mint", size=20.5,
    )
    _ftr(s, 47)


def build():
    prs = new_deck()
    slides = [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_what_is_greedy,
        slide_04_counterexample,
        slide_05_when_coins_work,
        slide_06_exchange_arg,
        slide_07_queue_water_proof,
        slide_08_queue_water_result,
        slide_09_p1223_intro,
        slide_10_p1223_trace,
        slide_11_p1223_code_1,
        slide_12_p1223_code_2,
        slide_13_p1223_code_3,
        slide_14_p3817_diagram,
        slide_15_p3817_trace,
        slide_16_p3817_code_1,
        slide_17_p3817_code_2,
        slide_18_p2240_diagram,
        slide_19_p2240_vs_01,
        slide_20_p2240_code_1,
        slide_21_p2240_code_2,
        slide_22_p2240_code_3,
        slide_23_interval_wrong_l,
        slide_24_interval_wrong_len,
        slide_25_interval_proof,
        slide_26_interval_endpoint_rule,
        slide_27_interval_trace,
        slide_28_p1803_code_1,
        slide_29_p1803_code_2,
        slide_30_points_diagram,
        slide_31_points_duality,
        slide_32_points_trace,
        slide_33_points_code_1,
        slide_34_points_code_2,
        slide_35_cover_diagram,
        slide_36_cover_trace,
        slide_37_cover_code_1,
        slide_38_cover_code_2,
        slide_39_cover_code_3,
        slide_40_group_diagram,
        slide_41_group_algo,
        slide_42_four_models_table,
        slide_43_how_to_verify,
        slide_44_greedy_vs_dp,
        slide_45_pitfalls_1,
        slide_46_pitfalls_2,
        slide_47_summary,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
