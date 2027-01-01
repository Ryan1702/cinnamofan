"""生成第 9 讲 PPTX：二分查找与二分答案（CinnamoFan 天空浅蓝白主题，36 页课堂投影大字精讲版）."""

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

TOTAL = 36
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 09 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "09-二分查找与二分答案.pptx")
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
P2249_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    scanf(\"%d%d\", &n, &m);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &a[i]);",
    "    while (m--)",
    "    {",
    "        int q;",
    "        scanf(\"%d\", &q);",
    "        int l = 1, r = n, best = -1;",
    "        while (l <= r)",
    "        {",
    "            int mid = l + (r - l) / 2;",
    "            if (a[mid] >= q)",
    "            {",
    "                best = mid;",
    "                r = mid - 1;",
    "            }",
    "            else",
    "                l = mid + 1;",
    "        }",
    "        if (best != -1 && a[best] == q)",
    "            printf(\"%d%c\", best, m ? ' ' : '\\n');",
    "        else",
    "            printf(\"-1%c\", m ? ' ' : '\\n');",
    "    }",
    "    return 0;",
    "}",
]

P2249_STL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m, q;",
    "    scanf(\"%d%d\", &n, &m);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &a[i]);",
    "    while (m--)",
    "    {",
    "        scanf(\"%d\", &q);",
    "        int p = lower_bound(a + 1, a + n + 1, q) - a;",
    "        int ans = (p <= n && a[p] == q) ? p : -1;",
    "        printf(\"%d%c\", ans, m ? ' ' : '\\n');",
    "    }",
    "    return 0;",
    "}",
]

P1873_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "using namespace std;",
    "typedef long long ll;",
    "int n;",
    "ll m, h[Maxn + 5];",
    "bool check(ll mid)",
    "{",
    "    ll sum = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        if (h[i] > mid)",
    "            sum += h[i] - mid;",
    "    return sum >= m;",
    "}",
    "int main()",
    "{",
    "    scanf(\"%d%lld\", &n, &m);",
    "    ll maxH = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        scanf(\"%lld\", &h[i]);",
    "        maxH = max(maxH, h[i]);",
    "    }",
    "    ll l = 0, r = maxH, best = 0;",
    "    while (l <= r)",
    "    {",
    "        ll mid = l + (r - l) / 2;",
    "        if (check(mid))",
    "        {",
    "            best = mid;",
    "            l = mid + 1;",
    "        }",
    "        else",
    "            r = mid - 1;",
    "    }",
    "    printf(\"%lld\\n\", best);",
    "    return 0;",
    "}",
]

P1182_CHECK_CODE = [
    "bool check(ll mid)",
    "{",
    "    int seg = 1;",
    "    ll cur = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (cur + a[i] > mid)",
    "        {",
    "            seg++;",
    "            cur = a[i];",
    "        }",
    "        else",
    "            cur += a[i];",
    "    }",
    "    return seg <= m;",
    "}",
]

P2678_CHECK_CODE = [
    "bool check(int d)",
    "{",
    "    int cnt = 0, last = 0;",
    "    for (int i = 1; i <= n + 1; i++)",
    "    {",
    "        if (pos[i] - last < d)",
    "            cnt++;",
    "        else",
    "            last = pos[i];",
    "    }",
    "    return cnt <= m;",
    "}",
]

ROPE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 10005",
    "using namespace std;",
    "int n, k;",
    "double a[Maxn + 5];",
    "bool check(double len)",
    "{",
    "    if (len == 0)",
    "        return true;",
    "    long long cnt = 0;",
    "    for (int i = 1; i <= n; i++)",
    "        cnt += (long long)(a[i] / len);",
    "    return cnt >= k;",
    "}",
    "int main()",
    "{",
    "    cin >> n >> k;",
    "    double maxL = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        maxL = max(maxL, a[i]);",
    "    }",
    "    double l = 0, r = maxL;",
    "    for (int t = 0; t < 100; t++)",
    "    {",
    "        double mid = (l + r) / 2.0;",
    "        if (check(mid))",
    "            l = mid;",
    "        else",
    "            r = mid;",
    "    }",
    "    double ans = floor(l * 100.0 + 1e-9) / 100.0;",
    "    cout << fixed << setprecision(2) << ans << '\\n';",
    "    return 0;",
    "}",
]


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SIZE)


def _draw_side_cards(s, x, w, top_title, top_items, bot_title, bot_items,
                     top_tone="sky", bot_tone="mint", y_top=146, h_top=248,
                     y_bot=408, h_bot=240, body_sz=18.2, space_after=8):
    add_card(s, x, y_top, w, h_top, tone="white", radius=16, accent_left=T.TONES[top_tone]["strong"])
    add_text(s, x + 22, y_top + 14, w - 36, 30, top_title, size=22.5, color=T.TONES[top_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_line(s, x + 22, y_top + 50, x + w - 18, y_top + 50, color=T.LINE, width_px=1.2)
    add_bullets(s, x + 22, y_top + 60, w - 36, h_top - 70, top_items, size=body_sz, bullet_color=T.TONES[top_tone]["strong"], space_after=space_after, line_spacing=1.28)

    add_card(s, x, y_bot, w, h_bot, tone=bot_tone, radius=16, accent_top=T.TONES[bot_tone]["strong"])
    add_text(s, x + 22, y_bot + 14, w - 36, 30, bot_title, size=22.5, color=T.TONES[bot_tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_line(s, x + 22, y_bot + 50, x + w - 18, y_bot + 50, color=T.TONES[bot_tone]["border"], width_px=1.2)
    add_bullets(s, x + 22, y_bot + 60, w - 36, h_bot - 70, bot_items, size=body_sz, bullet_color=T.TONES[bot_tone]["strong"], space_after=space_after, line_spacing=1.28)


def _draw_pitfall_card(s, x, y, w, h, num, tit, reason, bad, good, rule, tone):
    """结构化避坑卡片：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(s, x, y, w, h, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
    add_badge_title_row(s, x + 20, y + 18, w - 40, num, tit, tone=tone, r=19, num_size=17, title_size=22)
    add_line(s, x + 20, y + 66, x + w - 20, y + 66, color=T.LINE, width_px=1.2)

    bands = [
        ("触发原因", reason, "#F5F9FF", T.CARD_BORDER, T.PRIMARY_DARK, T.TEXT, 80, 88, False),
        ("错误写法", bad, T.TONES["pink"]["fill"], T.TONES["pink"]["border"], T.TONES["pink"]["text"], T.TONES["pink"]["text"], 182, 86, True),
        ("正确写法", good, T.TONES["mint"]["fill"], T.TONES["mint"]["border"], T.TONES["mint"]["text"], T.TONES["mint"]["text"], 282, 86, True),
        ("自检口诀", rule, T.TONES[tone]["fill"], T.TONES[tone]["border"], T.TONES[tone]["text"], T.TONES[tone]["text"], 382, 82, False),
    ]
    for lbl, body, fill_c, bdr_c, lbl_c, body_c, dy, bh, is_code in bands:
        add_rect(s, x + 16, y + dy, w - 32, bh, fill=fill_c, border=bdr_c, border_w=1.2, radius=10)
        add_text(
            s, x + 28, y + dy + 7, w - 56, 22, lbl,
            size=16.5, color=lbl_c, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, x + 28, y + dy + 31, w - 56, bh - 37, body,
            size=17.5 if not is_code else 16.5,
            color=body_c, bold=(lbl == "自检口诀"),
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.20,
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 09 讲", tone="sky", size=17)

    add_text(s, 72, 200, 630, 144, "二分查找与\n二分答案", size=54, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 36, "Binary Search & Binary Search on Answer", size=20.0, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 616, 74,
        "一套永不死循环的 `while (l <= r) + best` 万能模板，\n从查有序数组一路飞跃到“把答案猜出来验证”！",
        size=20, color=T.TEXT_SUB, line_spacing=1.52,
    )

    add_chip(s, 72, 544, 168, 42, "单调性本质", tone="sky", size=17)
    add_chip(s, 254, 544, 168, 42, "二分答案四步", tone="mint", size=17)
    add_chip(s, 436, 544, 168, 42, "实数 100 次", tone="violet", size=17)

    add_text(s, 72, 642, 620, 30, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：0 0 0 1 1 1 1 单调判定条
    add_card(s, 726, 128, 490, 476, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 756, 158, 430, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 756, 202, 430, 28, "找到 `0` 和 `1` 之间的唯一分界点！", size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_array_strip(
        s, 0, 272, ["0", "0", "0", "1", "1", "1", "1"],
        cell_w=52, cell_h=54, gap=8,
        indices=["", "", "", "best", "", "", ""],
        tones=["pink", "pink", "pink", "mint", "sky", "sky", "sky"],
        size=22, index_size=16, center_in=(726, 490),
    )
    add_text(s, 752, 344, 438, 30, "每次切中点 `mid`，**瞬间扔掉一半不可能区域！**", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 762, 396, 418, 108, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.4, radius=14)
    add_text(
        s, 778, 408, 386, 84,
        "`while (l <= r)` 严格收缩区间\n`best = mid; r = mid - 1;` → **绝不死循环！**",
        size=17.5, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5,
    )

    add_chip(s, 758, 532, 426, 44, "洛谷：P2249 · P1873 · P1182 · P2678", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "单调性的真正本质", "吃透 `000111` 与 `111000` 两大模型，\n一眼分辨什么题能二分、什么绝对不行。", "sky", 64, 156),
        ("02", "永不死循环统一模板", "告别 `l = mid` 死循环与 `l + r` 溢出，\n背熟 `while (l <= r)` + `best` 与 STL。", "violet", 656, 156),
        ("03", "二分答案（核心飞跃）", "掌握最优化转判定四步法与贪心 `check`，\n拿下 P1873 砍树、P1182 与 P2678。", "mint", 64, 352),
        ("04", "实数二分固定 100 次", "绕开浮点精度死循环陷阱，\n优雅拿下切绳子等保留小数答案题。", "amber", 656, 352),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 28, y + 26, 504, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 80, y + 84, 452, 70, desc, size=20, color=T.TEXT_SUB, line_spacing=1.45)

    add_callout(
        s, 64, 558, T.CONTENT_W, 82,
        "竞赛名言：**二分的难度不在模板，而在于看出“这题答案居然可以二分”！**",
        tone="sky", size=21,
    )
    _ftr(s, 2)


# =====================================================================
# 02 · 二分直觉与单调性本质
# =====================================================================
def slide_03_guess_number(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二分直觉", "从猜数字到 O(log n)：10 亿只需猜 30 次")

    add_card(s, 64, 152, T.CONTENT_W, 206, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 174, 1088, 30, "游戏：心中想一个 `1 ~ 100` 的整数，每次回答“大了 / 小了 / 对了”", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 332, 276, 392, 276, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 624, 276, 684, 276, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 916, 276, 976, 276, color=T.PRIMARY, width_px=2.6)

    boxes = [
        ("第 1 猜：50", "大了 → 扔 50~100", "剩 49 个", "sky", 104),
        ("第 2 猜：25", "小了 → 扔 1~25", "剩 24 个", "violet", 396),
        ("第 3 猜：37", "小了 → 扔 26~37", "剩 12 个", "mint", 688),
        ("最多 7 猜", "2^7 = 128 > 100", "必中答案！", "amber", 980),
    ]
    for title, desc, rem, tone, x in boxes:
        add_rect(s, x, 224, 224, 106, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=12)
        add_text(s, x + 8, 232, 208, 30, title, size=19, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 8, 266, 208, 26, desc, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 8, 296, 208, 26, rem, size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 64, 384, T.CONTENT_W, 168,
        headers=["问题规模 n", "`100`", "`10^5`", "`10^9`", "`10^{18}`"],
        rows=[
            ["顺序暴力（最坏）", "`100` 次", "`10^5` 次", "`10^9` 次（TLE）", "算到天荒地老"],
            ["二分折半（最坏）", "**`7` 次**", "**`17` 次**", "**`30` 次**", "**`60` 次**"],
        ],
        col_widths=[312, 210, 210, 210, 210],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "mint"],
    )

    add_callout(
        s, 64, 578, T.CONTENT_W, 64,
        "核心威力：每次把搜索范围**除以 2**，哪怕范围扩大十亿倍，也只多猜 30 次！",
        tone="sky", size=20.5,
    )
    _ftr(s, 3)


def slide_04_monotonicity(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单调性本质", "真正的前提不是有序，而是 000111 与 111000")

    add_card(s, 64, 152, 560, 388, tone="white", radius=16, accent_top=T.PRIMARY)
    add_chip(s, 96, 178, 280, 38, "模型 A：000111（找最小 1）", tone="sky", size=17)
    add_array_strip(
        s, 0, 266, ["0", "0", "0", "1", "1", "1"],
        cell_w=68, cell_h=54, gap=10,
        indices=["假", "假", "假", "best", "真", "真"],
        tones=["slate", "slate", "slate", "mint", "sky", "sky"],
        size=22, index_size=16, center_in=(64, 560),
    )
    add_line(s, 96, 350, 592, 350, color=T.LINE, width_px=1.2)
    add_bullets(s, 96, 366, 500, 156, [
        "**方向**：左边全不满足（`0`），右边全满足（`1`）。",
        "**目标**：求**第一个**让 `check(x)` 为真的位置。",
        "**代表**：查第一个 `≥ q`、P1182 数列分段。",
    ], size=19.5, space_after=10)

    add_card(s, 656, 152, 560, 388, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_chip(s, 688, 178, 280, 38, "模型 B：111000（找最大 1）", tone="amber", size=17)
    add_array_strip(
        s, 0, 266, ["1", "1", "1", "0", "0", "0"],
        cell_w=68, cell_h=54, gap=10,
        indices=["真", "真", "best", "假", "假", "假"],
        tones=["sky", "sky", "mint", "slate", "slate", "slate"],
        size=22, index_size=16, center_in=(656, 560),
    )
    add_line(s, 688, 350, 1184, 350, color=T.LINE, width_px=1.2)
    add_bullets(s, 688, 366, 500, 156, [
        "**方向**：左边全满足（`1`），右边全不满足（`0`）。",
        "**目标**：求**最后一个**让 `check(x)` 为真的位置。",
        "**代表**：P1873 砍树、P2678 跳石头、切绳子。",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_callout(
        s, 64, 568, T.CONTENT_W, 74,
        "统一视角：把每个候选答案 `x` 映射成 `0` 或 `1`，只要**真假只跳变一次**，就能二分！",
        tone="mint", size=20.5,
    )
    _ftr(s, 4)


def slide_05_monotone_check(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单调性辨析", "什么题能二分？什么题绝对不能二分？")

    add_card(s, 64, 152, 560, 338, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 178, 500, 32, "可以放心二分（单调两段）", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 232, ["0", "0", "0", "1", "1", "1"],
        cell_w=66, cell_h=48, gap=10,
        tones=["slate", "slate", "slate", "mint", "mint", "mint"],
        size=21, center_in=(64, 560),
    )
    add_bullets(s, 96, 304, 500, 170, [
        "升序或降序数组查目标边界。",
        "严格递增/递减函数（如 `x^3 + x`）求根。",
        "资源越多越容易成功（或越少越容易）。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 152, 560, 338, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 688, 178, 500, 32, "绝对不能二分（来回震荡）", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 232, ["1", "0", "1", "0", "1", "0"],
        cell_w=66, cell_h=48, gap=10,
        tones=["mint", "pink", "mint", "pink", "mint", "pink"],
        size=21, center_in=(656, 560),
    )
    add_bullets(s, 688, 304, 500, 170, [
        "未排序的乱序数组直接二分查值。",
        "判定结果出现 **`1 → 0 → 1`** 反复跳跃。",
        "看到 `mid` 是 `0` 时，无法判断该往哪边扔！",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 64, 518, T.CONTENT_W, 122, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 534, 1088, 30, "考场“单调性自检三问”", size=21.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 96, 574, 1088, 48,
        "① 若 `x` 可行，那么 `x + 1`（或 `x - 1`）一定可行吗？   ② 若 `x` 不行，更差的方向一定不行吗？   ③ 边界值是否漏掉？",
        size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 5)


# =====================================================================
# 03 · 告别死循环与万能零出错模板
# =====================================================================
def slide_06_why_loop(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 告别死循环", "为什么朴素二分十次有八次会死循环？")

    add_card(s, 64, 150, 560, 384, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 174, 504, 32, "翻车写法：`while (l < r)` + `l = mid`", size=22.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 90, 218, 508,
        [
            "while (l < r)",
            "{",
            "    int mid = (l + r) / 2;",
            "    if (check(mid))",
            "        l = mid;      // 卡死隐患!",
            "    else",
            "        r = mid - 1;",
            "}",
        ],
        title="infinite_loop_bug.cpp", hl_lines=[3, 5],
        size_px=17.6, line_h_px=26.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 90, 482, 508, 42,
        "`l = 4, r = 5` 时向下取整得 `mid = 4`；若为真则原地死循环！",
        size=17.5, color=T.TONES["pink"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
    )

    add_card(s, 656, 150, 560, 384, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 32, "零错写法：`while (l <= r)` + `best`", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 682, 218, 508,
        [
            "while (l <= r)",
            "{",
            "    int mid = l + (r - l) / 2;",
            "    if (check(mid))",
            "        best = mid, l = mid + 1;",
            "    else",
            "        r = mid - 1;",
            "}",
        ],
        title="safe_binary_search.cpp", hl_lines=[3, 5, 7],
        size_px=17.6, line_h_px=26.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 682, 482, 508, 42,
        "每次 `l = mid + 1` 或 `r = mid - 1`，区间严格缩减！",
        size=17.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
    )

    add_callout(
        s, 64, 560, T.CONTENT_W, 82,
        "三重保险：① 数学上 **100% 不死循环**；② 答案永远稳躺 **`best`**，不用纠结输出 `l` 还是 `r`；\n③ `mid = l + (r - l) / 2` 顺手防止 `l + r` 溢出 `int`！",
        tone="sky", size=19.5,
    )
    _ftr(s, 6)


def slide_07_unified_template(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 万能双模板", "只需记住一句话：合法存 best，往更优方向挤")

    add_card(s, 64, 150, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_chip(s, 92, 174, 270, 36, "模板 1：找最小合法值", tone="sky", size=17)
    add_text(s, 376, 174, 222, 36, "0 0 0 [1] 1 1", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_code_box(
        s, 88, 224, 512,
        [
            "int best = -1; // 无解哨兵",
            "while (l <= r)",
            "{",
            "    int mid = l + (r - l) / 2;",
            "    if (check(mid))",
            "    {",
            "        best = mid;  // 记下可行解",
            "        r = mid - 1; // 往左挤更小",
            "    }",
            "    else",
            "        l = mid + 1;",
            "}",
        ],
        title="find_first_true.cpp", hl_lines=[7, 8],
        size_px=17.5, line_h_px=23.2, head_h=30, pad_y=8, show_ln=False, title_size=15.5,
    )

    add_card(s, 656, 150, 560, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_chip(s, 684, 174, 270, 36, "模板 2：找最大合法值", tone="mint", size=17)
    add_text(s, 968, 174, 222, 36, "1 1 [1] 0 0 0", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_code_box(
        s, 680, 224, 512,
        [
            "int best = -1; // 无解哨兵",
            "while (l <= r)",
            "{",
            "    int mid = l + (r - l) / 2;",
            "    if (check(mid))",
            "    {",
            "        best = mid;  // 记下可行解",
            "        l = mid + 1; // 往右挤更大",
            "    }",
            "    else",
            "        r = mid - 1;",
            "}",
        ],
        title="find_last_true.cpp", hl_lines=[7, 8],
        size_px=17.5, line_h_px=23.2, head_h=30, pad_y=8, show_ln=False, title_size=15.5,
    )

    add_callout(
        s, 64, 582, T.CONTENT_W, 60,
        "两个模板**只差一行**：想找更小就 **`r = mid - 1`**，想找更大就 **`l = mid + 1`**！",
        tone="amber", size=20.5,
    )
    _ftr(s, 7)


def slide_08_trace_model1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 模型 1 手推", "000111 手推：在有序数组中找第一个 ≥ 3")

    add_card(s, 64, 148, T.CONTENT_W, 114, tone="white", radius=14, accent_left=T.PRIMARY)
    add_text(s, 92, 162, 260, 86, "演示数组 `a[1..6]`\n判定：`a[mid] >= 3`", size=19.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
    add_array_strip(
        s, 368, 186, ["1", "3", "3", "3", "5", "7"],
        cell_w=108, cell_h=54, gap=14,
        indices=["i=1 (0)", "i=2 (1)", "i=3 (1)", "i=4 (1)", "i=5 (1)", "i=6 (1)"],
        tones=["slate", "mint", "sky", "sky", "sky", "sky"],
        size=24, index_size=16,
    )

    add_table(
        s, 64, 286, T.CONTENT_W, 258,
        headers=["轮次", "区间 [l, r]", "mid", "a[mid]", "a[mid] >= 3?", "动作与最新 best"],
        rows=[
            ["第 1 轮", "`[1, 6]`", "`3`", "`3`", "**是（1）**", "`best = 3`，往左挤 `r = 2`"],
            ["第 2 轮", "`[1, 2]`", "`1`", "`1`", "否（0）", "不够大，往右找 `l = 2`"],
            ["第 3 轮", "`[2, 2]`", "`2`", "`3`", "**是（1）**", "`best = 2`，往左挤 `r = 1`"],
            ["结束", "`[2, 1]`", "-", "-", "`l > r` 退出", "返回 **`best = 2`**（首个 3）"],
        ],
        col_widths=[120, 150, 100, 120, 182, 480],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", "amber"],
    )

    add_callout(
        s, 64, 570, T.CONTENT_W, 72,
        "易错提醒：若查 **`q = 6`**（不在数组中），`best` 会停在 `5`（`a[5] = 7 ≥ 6`），输出前必判 **`a[best] == q`**！",
        tone="pink", size=19.5,
    )
    _ftr(s, 8)


def slide_09_trace_model2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 模型 2 手推", "111000 手推：在有序数组中找最后一个 ≤ 3")

    add_card(s, 64, 148, T.CONTENT_W, 114, tone="white", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 162, 260, 86, "演示数组 `a[1..6]`\n判定：`a[mid] <= 3`", size=19.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
    add_array_strip(
        s, 368, 186, ["1", "3", "3", "3", "5", "7"],
        cell_w=108, cell_h=54, gap=14,
        indices=["i=1 (1)", "i=2 (1)", "i=3 (1)", "i=4 (1)", "i=5 (0)", "i=6 (0)"],
        tones=["sky", "sky", "sky", "mint", "slate", "slate"],
        size=24, index_size=16,
    )

    add_table(
        s, 64, 286, T.CONTENT_W, 258,
        headers=["轮次", "区间 [l, r]", "mid", "a[mid]", "a[mid] <= 3?", "动作与最新 best"],
        rows=[
            ["第 1 轮", "`[1, 6]`", "`3`", "`3`", "**是（1）**", "`best = 3`，往右挤 `l = 4`"],
            ["第 2 轮", "`[4, 6]`", "`5`", "`5`", "否（0）", "太大了，往左找 `r = 4`"],
            ["第 3 轮", "`[4, 4]`", "`4`", "`3`", "**是（1）**", "`best = 4`，往右挤 `l = 5`"],
            ["结束", "`[5, 4]`", "-", "-", "`l > r` 退出", "返回 **`best = 4`**（末个 3）"],
        ],
        col_widths=[120, 150, 100, 120, 182, 480],
        header_size=19.5, cell_size=19.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", "amber"],
    )

    add_callout(
        s, 64, 570, T.CONTENT_W, 72,
        "无解验证：若查 **`q = 0`**，没有任何元素 `≤ 0`，`check` 全为假 → `best` 稳稳保持初值 **`-1`**！",
        tone="mint", size=19.5,
    )
    _ftr(s, 9)


def slide_10_mid_and_best(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 中点与哨兵", "mid 防溢出技巧与 best 初值怎么选？")

    add_card(s, 64, 152, 548, 396, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 178, 492, 32, "为什么别写 `(l + r) / 2`？", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 92, 224, 492, 104, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], border_w=1.2, radius=10)
    add_text(
        s, 108, 234, 460, 84,
        "设 `l = 1.5 × 10^9`, `r = 2.0 × 10^9`\n`l + r = 3.5 × 10^9` > `INT_MAX` → **溢出成负数！**",
        size=18.5, color=T.TONES["pink"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_rect(s, 92, 344, 492, 104, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.2, radius=10)
    add_text(
        s, 108, 354, 460, 84,
        "安全写法：`mid = l + (r - l) / 2`\n先算差值 `0.5 × 10^9` → **永远不溢出！**",
        size=18.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_bullets(s, 92, 464, 492, 74, [
        "若 `r - l` 仍可能超 `int`（如 `10^{12}`），`l, r, mid` 直接开 `ll`。",
    ], size=18.5, bullet_color=T.PRIMARY, space_after=6)

    add_card(s, 636, 152, 580, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 664, 178, 524, 32, "`best` 初值四场景速查", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 660, 226, 532, 294,
        headers=["查询场景", "best 初值", "含义"],
        rows=[
            ["数组下标查询", "`-1`", "区间外表示无解"],
            ["求最大合法答案", "`lo - 1` 或 `0`", "全不行时返回下界外"],
            ["求最小合法答案", "`hi + 1` 或 `-1`", "全不行时返回上界外"],
            ["保证一定有解", "`lo` 或 `hi`", "至少被合法解覆盖"],
        ],
        col_widths=[172, 154, 206],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "amber", None],
    )

    add_callout(
        s, 64, 574, T.CONTENT_W, 68,
        "口诀：无解哨兵设在**合法区间外面**；有负数范围时更建议设 **`bool ok = false`** 标记！",
        tone="sky", size=20,
    )
    _ftr(s, 10)


def slide_11_four_queries(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 边界变形表", "四大常见数组查询一句话映射")

    add_table(
        s, 64, 156, T.CONTENT_W, 336,
        headers=["查询目标（升序数组 a[1..n]）", "单调形态", "check(mid) 条件", "合法分支动作", "用途"],
        rows=[
            ["第一个 **`≥ q`** 的下标", "`000111`", "`a[mid] >= q`", "`r = mid - 1`", "查首次出现"],
            ["第一个 **`> q`** 的下标", "`000111`", "`a[mid] > q`", "`r = mid - 1`", "查右开边界"],
            ["最后一个 **`≤ q`** 的下标", "`111000`", "`a[mid] <= q`", "`l = mid + 1`", "查末次出现"],
            ["最后一个 **`< q`** 的下标", "`111000`", "`a[mid] < q`", "`l = mid + 1`", "查左开边界"],
        ],
        col_widths=[300, 130, 210, 222, 290],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint", "amber"],
    )

    add_card(s, 64, 520, 560, 118, tone="sky", radius=14, accent_left=T.PRIMARY)
    add_text(s, 92, 534, 504, 28, "怎么数数组里等于 `q` 的个数？", size=20.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 92, 572, 504, 50, "`个数 = 第一个 (> q) 下标 - 第一个 (≥ q) 下标`", size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 520, 560, 118, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 684, 534, 504, 28, "如果数组是降序（从大到小）呢？", size=20.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 684, 572, 504, 50, "照样看 `check` 是 `000111` 还是 `111000`，套同一模板！", size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 11)


# =====================================================================
# 04 · 洛谷 P2249 查找（手写 + STL 完整大字代码）
# =====================================================================
def slide_12_p2249_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 拆解", "洛谷 P2249：【深基13.例1】查找")

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述与规模", size=23, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 92, 224, 504, 210, [
        "给定 **`n`** 个**单调不减**的正整数 `a[1..n]`。",
        "有 **`m`** 次询问，每次给一个整数 `q`。",
        "求 `q` 在数组中**第一次出现**的下标，找不到输出 `-1`。",
        "数据范围：`n ≤ 10^6, m ≤ 10^5`。",
    ], size=19.5, space_after=12)
    add_rect(s, 92, 444, 504, 70, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.2, radius=10)
    add_text(s, 108, 452, 472, 54, "样例：`a = [1, 3, 3, 3, 5, 7]`\n查询 `1 3 6` → 输出 **`1 2 -1`**", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_card(s, 656, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "建模思路：直接套模板 1", size=23, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 684, 224, 504, 200, [
        "判定 `a[mid] >= q`：左 `0` 右 `1`（**`000111`**）。",
        "命中先存 `best = mid`，再往左挤 `r = mid - 1`。",
        "结束必须核验 **`best != -1 && a[best] == q`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=14)
    add_rect(s, 684, 444, 504, 70, fill=T.WHITE, border=T.TONES["mint"]["border"], border_w=1.2, radius=10)
    add_text(s, 700, 452, 472, 54, "时间复杂度：`O(m log n)` 约 **`2 × 10^6`** 次操作\n（暴力 `O(nm)` 高达 `10^{11}`，必 TLE！）", size=18.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(
        s, 64, 568, T.CONTENT_W, 70,
        "I/O 提醒：`n ≤ 10^6, m ≤ 10^5` 建议用 **`scanf / printf`**，防止未解绑 `cin/cout` 超时！",
        tone="amber", size=20,
    )
    _ftr(s, 12)


def slide_13_p2249_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 代码（1/2）", "P2249 完整代码：读入与查询框架")

    add_code_box(
        s, 64, 146, 680, P2249_CODE[:16],
        title="p2249.cpp (1/2)", hl_lines=[2, 8, 15, 16],
        size_px=18.2, line_h_px=26.8, head_h=36, pad_y=12, start_ln=1, title_size=16.0,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 2–4 行：`a[Maxn + 5]` 开全局区防爆栈。",
            "第 9–10 行：1-indexed 读入，下标一致。",
            "第 15 行：每次询问**必重置** `l,r,best`！",
        ],
        "常见翻车提醒",
        [
            "把 `best = -1` 写在 `while (m--)` 外面 → 上一次询问会污染下一次！",
            "`n` 达到 `10^6`，数组切忌放进 `main` 里开。",
        ],
        top_tone="sky", bot_tone="amber", body_sz=18.4,
    )
    _ftr(s, 13)


def slide_14_p2249_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题 1 代码（2/2）", "P2249 完整代码：二分主体与输出核验")

    add_code_box(
        s, 64, 146, 680, P2249_CODE[16:],
        title="p2249.cpp (2/2)", hl_lines=[2, 5, 6, 11],
        size_px=17.8, line_h_px=26.8, head_h=36, pad_y=12, start_ln=17, title_size=16.0,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 18 行：`l + (r - l) / 2` 防溢出。",
            "第 21–22 行：`≥ q` 记 `best`，再往左挤。",
            "第 27 行：短路先判 `best != -1` 防越界！",
        ],
        "样例核对 [1, 3, 3, 3, 5, 7]",
        [
            "`q=1`: `best=1`, `a[1]==1` → 输出 **`1`**。",
            "`q=3`: `best=2`, `a[2]==3` → 输出 **`2`**。",
            "`q=6`: `best=5`, `a[5]=7≠6` → **`-1`**。",
        ],
        top_tone="sky", bot_tone="mint", body_sz=18.2,
    )
    _ftr(s, 14)


def slide_15_stl_bounds(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · STL 快捷工具", "考场利器：lower_bound 与 upper_bound")

    add_table(
        s, 64, 152, T.CONTENT_W, 250,
        headers=["函数调用（1-indexed 升序数组 a[1..n]）", "返回位置含义", "示例（a = [1, 3, 3, 3, 5]，q = 3）"],
        rows=[
            ["`lower_bound(a + 1, a + n + 1, q) - a`", "第一个 **`≥ q`** 的下标", "返回 **`2`**（找不到返回 `n + 1`）"],
            ["`upper_bound(a + 1, a + n + 1, q) - a`", "第一个 **`> q`** 的下标", "返回 **`5`**（找不到返回 `n + 1`）"],
            ["`upper_bound - lower_bound`", "等于 **`q`** 的元素个数", "`5 - 2 =` **`3`** 个！"],
        ],
        col_widths=[456, 304, 392],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "violet", "mint"],
    )

    add_card(s, 64, 434, 560, 204, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 94, 458, 500, 32, "使用前必查 3 件事", size=22.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 502, 500, 122, [
        "数组必须**升序**，区间写法为左闭右开 `[a+1, a+n+1)`。",
        "减去首地址 `a` 才得到下标，否则是指针！",
        "查存在性务必判 **`p <= n && a[p] == q`**。",
    ], size=18.5, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.32)

    add_card(s, 656, 434, 560, 204, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 686, 458, 500, 32, "手写模板 vs STL 怎么选？", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 686, 502, 500, 122, [
        "查**现成有序数组**边界 → 用 STL 省时稳妥。",
        "做**二分答案** → 必手写 `while (l <= r)`！",
        "对 `set / map` 要用 **`s.lower_bound(q)`**。",
    ], size=18.5, space_after=8, line_spacing=1.32)
    _ftr(s, 15)


def slide_16_p2249_stl1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · STL 代码（1/2）", "P2249 STL 版：框架与数据读入")

    code_h = add_code_box(
        s, 64, 146, 680, P2249_STL_CODE[:10],
        title="p2249_stl.cpp (1/2)", hl_lines=[2, 8, 9, 10],
        size_px=18.8, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=16.0,
    )
    add_callout(
        s, 64, 146 + code_h + 22, 680, 648 - (146 + code_h + 22),
        "只需记准一个左闭右开范围：**`a + 1`** 到 **`a + n + 1`**！\n第 `n + 1` 个位置是“哨兵”，表示没找到任何 `≥ q` 的数。",
        tone="sky", size=19.2,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 2–4 行：开全局数组 `a[Maxn+5]`。",
            "第 7–8 行：`n, m` 用 `scanf` 读入，效率极稳。",
            "第 9–10 行：从 `1` 到 `n` 存入元素，准备查询。",
        ],
        "范围越界小提醒",
        [
            "切勿错写 `a + n`：会**漏掉 `a[n]`**！",
            "`a + n + 1` 是右开终点，不会越界读取。",
        ],
        top_tone="sky", bot_tone="amber", body_sz=18.4,
    )
    _ftr(s, 16)


def slide_17_p2249_stl2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · STL 代码（2/2）", "P2249 STL 版：一行查找与判界输出")

    code_h = add_code_box(
        s, 64, 146, 680, P2249_STL_CODE[10:],
        title="p2249_stl.cpp (2/2)", hl_lines=[4, 5, 6],
        size_px=17.5, line_h_px=30.0, head_h=36, pad_y=12, start_ln=11, title_size=16.0,
    )
    add_callout(
        s, 64, 146 + code_h + 22, 680, 648 - (146 + code_h + 22),
        "核心仅 2 行代码：找位置 **`p = lower_bound(...) - a`**，\n再核对 **`p <= n && a[p] == q`**，简洁又零死循环！",
        tone="mint", size=19.2,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 14 行：`lower_bound` 为 `O(log n)`。",
            "第 15 行：若 `p == n + 1` 先短路，绝不越界！",
            "第 16 行：`m ? ' ' : '\\n'` 控行末空格。",
        ],
        "样例核对 [1, 3, 3, 3, 5, 7]",
        [
            "`q=3` → `p=2`, `2<=6 && a[2]==3` → **`2`**。",
            "`q=6` → `p=5`, `a[5]=7 ≠ 6` → **`-1`**。",
            "`q=9` → `p=7`, `7<=6` 为假 → **`-1`**。",
        ],
        top_tone="sky", bot_tone="mint", body_sz=18.2,
    )
    _ftr(s, 17)


# =====================================================================
# 05 · 二分答案四步法 & 洛谷 P1873《砍树》
# =====================================================================
def slide_18_bs_answer_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 二分答案四步法", "直接求太难？那就猜答案 mid 来验证！")

    add_card(s, 64, 150, T.CONTENT_W, 180, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 96, 170, 1088, 30, "识别信号：题目一旦出现这三类问法，立刻警铃大作——十有八九是二分答案！", size=20.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 96, 214, 326, 48, "1. 求“最大的最小值”", tone="sky", size=19)
    add_chip(s, 476, 214, 326, 48, "2. 求“最小的最大值”", tone="mint", size=19)
    add_chip(s, 856, 214, 326, 48, "3. 求“至少 / 至多多少 X”", tone="amber", size=19)
    add_text(s, 96, 278, 1088, 34, "思路反转：“最优答案 `X` 是多少？”  →  **“假设答案是 `mid`，请问能不能做到？”**", size=19.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    steps = [
        ("1", "定范围 [l, r]", "找出答案最小和最大\n可能到达的边界，\n宁可宽一点绝不窄！", "sky", 64),
        ("2", "验单调性", "确认判定结果是不是\n左 0 右 1（000111）\n或左 1 右 0（111000）。", "violet", 358),
        ("3", "写 check(mid)", "假设答案就是 `mid`，\n用贪心/模拟在 `O(n)`\n内判定合不合法。", "mint", 652),
        ("4", "套 best 模板", "找最大就 `l = mid + 1`，\n找最小就 `r = mid - 1`，\n答案稳躺 `best`。", "amber", 946),
    ]
    for num, title, desc, tone, x in steps:
        add_card(s, x, 358, 270, 276, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 20, 386, 230, num, title, tone=tone, r=18, num_size=16.5, title_size=21)
        add_line(s, x + 20, 440, x + 250, 440, color=T.LINE, width_px=1.2)
        add_text(s, x + 20, 460, 230, 146, desc, size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.52)
    _ftr(s, 18)


def slide_19_bounds_design(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 定界法则", "l 与 r 宁宽勿窄，绝不漏掉边界答案")

    add_card(s, 64, 152, 560, 380, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "为什么“宁宽勿窄”几乎零代价？", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 90, 224, 508, 214,
        headers=["搜索上界 r", "二分最多循环次数"],
        rows=[
            ["`10^6`", "**`20` 次**"],
            ["`10^9`", "**`30` 次**"],
            ["`10^{12}`", "**`40` 次**"],
            ["`10^{18}`", "**`60` 次**"],
        ],
        col_widths=[254, 254],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", None, "mint", "amber"],
    )
    add_text(s, 92, 456, 504, 56, "上界扩大一千倍只多 **10 次**循环，\n却换来 100% 不漏边界的安全感！", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_card(s, 656, 152, 560, 380, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 684, 178, 504, 32, "4 个最常设错的边界案例", size=22.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 684, 232, 504, 280, [
        "**P1873 砍树**：树全砍光时 `H=0`，`l` 别设 `1`！",
        "**P1182 数列分段**：上界 **`sum(a)`**，下界 **`max(a)`**！",
        "**切绳子**：最长可独切多段，`r = maxL` 别设 `minL`！",
        "**P2678 跳石头**：全移光只剩起终点，`r = L`。",
    ], size=19.0, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.38)

    add_callout(
        s, 64, 562, T.CONTENT_W, 74,
        "写 `r` 时多问一句：**“极端情况下答案最大能到多少？会爆 `int` 吗？”**",
        tone="mint", size=20.5,
    )
    _ftr(s, 19)


def slide_20_p1873_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 拆解", "洛谷 P1873：砍树 题意与单调性分析")

    add_card(s, 64, 152, 560, 388, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述（`n ≤ 10^6, m ≤ 2 × 10^9`）", size=22.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 92, 224, 504, 198, [
        "有 `n` 棵树，高度分别为 `h[1..n]`（`≤ 10^9`）。",
        "设定锯片高度 `H`，比 `H` 高的部分全部砍下。",
        "至少要拿到 **`m` 米**木头，求锯片 **`H` 最高**能设多少？",
    ], size=19.5, space_after=14)
    add_rect(s, 92, 434, 504, 82, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.2, radius=10)
    add_text(s, 108, 442, 472, 66, "样例：`n = 4, m = 7`，`h = [20, 15, 10, 17]`\n设 `H = 15`：得 `5 + 0 + 0 + 2 = 7` → 输出 **`15`**", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_card(s, 656, 152, 560, 388, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "套用四步法（111000 模型）", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 684, 226, 504, 80, "• 锯片 `mid` **越低** → 木头越多 → 易 `≥ m`（`1`）\n• 锯片 `mid` **越高** → 木头越少 → 难 `≥ m`（`0`）", size=19.0, color=T.TEXT, line_spacing=1.55)
    add_array_strip(
        s, 0, 336, ["1", "1", "1", "0", "0", "0"],
        cell_w=66, cell_h=48, gap=10,
        indices=["H=13", "14", "15✓", "16", "17", "18"],
        tones=["sky", "sky", "mint", "slate", "slate", "slate"],
        size=21, index_size=16, center_in=(656, 560),
    )
    add_rect(s, 684, 412, 504, 104, fill=T.WHITE, border=T.TONES["mint"]["border"], border_w=1.2, radius=10)
    add_text(s, 700, 420, 472, 88, "范围：`l = 0, r = max(h[i])`\n`check(mid)`：累加 `max(0, h[i] - mid)` 是否 `≥ m`\n模板 2（找最大）：`best = mid; l = mid + 1;`", size=18.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_callout(
        s, 64, 568, T.CONTENT_W, 70,
        "爆 `int` 预警：一百万棵 `10^9` 高的树，锯片为 0 时木头总量高达 **`10^{15}`** → **`sum` 务必开 `ll`！**",
        tone="pink", size=20,
    )
    _ftr(s, 20)


def slide_21_p1873_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码（1/3）", "P1873 砍树：头文件与判定函数 check")

    add_code_box(
        s, 64, 146, 680, P1873_CODE[:14],
        title="p1873.cpp (1/3)", hl_lines=[4, 7, 9, 12, 13],
        size_px=18.6, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=16.0,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 4–6 行：`m, h[]` 统一用 `ll`，避免混型。",
            "第 9–12 行：只累加 **`h[i] > mid`**，防负数。",
            "第 13 行：返回 `sum >= m`，表达合法性。",
        ],
        "样例手算 h = [20, 15, 10, 17]",
        [
            "`mid=15`: `5+0+0+2=7≥7` → **`true`**。",
            "`mid=16`: `4+0+0+1=5<7` → **`false`**。",
            "分界点恰好落在 `15` 与 `16` 之间！",
        ],
        top_tone="sky", bot_tone="mint", body_sz=18.4,
    )
    _ftr(s, 21)


def slide_22_p1873_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码（2/3）", "P1873 砍树：读入数据与定界初始化")

    code_h = add_code_box(
        s, 64, 146, 680, P1873_CODE[14:24],
        title="p1873.cpp (2/3)", hl_lines=[4, 8, 10],
        size_px=18.8, line_h_px=29.5, head_h=36, pad_y=12, start_ln=15, title_size=16.0,
    )
    add_callout(
        s, 64, 146 + code_h + 22, 680, 648 - (146 + code_h + 22),
        "时间复杂度：`n` 棵树只读一遍，二分最多 `log_{2}(10^9)` 约 `30` 轮，\n总计约 **`3 × 10^7`** 次运算，轻松 100ms 内 AC！",
        tone="sky", size=19.2,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 17 行：`%lld` 对应 `ll m`，别写错 `%d`。",
            "第 22 行：读入时顺手维护最大树高 `maxH`。",
            "第 24 行：定界 `[0, maxH]`，`best = 0`。",
        ],
        "边界核查：为何 l = 0, r = maxH？",
        [
            "锯片高于最高树时木头为 `0`，不会更优。",
            "若 `m` 等于所有树高之和，唯一解正是 **`H = 0`**！",
        ],
        top_tone="sky", bot_tone="amber", body_sz=18.4,
    )
    _ftr(s, 22)


def slide_23_p1873_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 代码（3/3）", "P1873 砍树：二分主体与输出答案")

    add_code_box(
        s, 64, 146, 680, P1873_CODE[24:],
        title="p1873.cpp (3/3)", hl_lines=[3, 6, 7, 10, 12],
        size_px=18.6, line_h_px=28.5, head_h=36, pad_y=12, start_ln=25, title_size=16.0,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 27 行：`l+(r-l)/2` 算中点高度。",
            "第 28–31 行：砍够就记 `best`，再尝试**更高**。",
            "第 34 行：不够砍，放低 `r = mid - 1`。",
        ],
        "样例轨迹 [0, 20] → 15",
        [
            "`[0,20]`, `mid=10`: 得 `22≥7` → `best=10, l=11`",
            "`[11,20]`, `mid=15`: 得 `7≥7` → `best=15, l=16`",
            "`[16,20]`, `mid=18`: 得 `2<7` → `r=17`；得 **`15`**",
        ],
        top_tone="sky", bot_tone="mint", body_sz=18.0,
    )
    _ftr(s, 23)


# =====================================================================
# 06 · 进阶建模示范：P1182（最大值最小化）与 P2678（最小值最大化）
# =====================================================================
def slide_24_p1182_model(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 建模示范 A", "最大值最小化：洛谷 P1182 数列分段")

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述（`n ≤ 10^5, m ≤ n`）", size=22.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 92, 224, 504, 152, [
        "把长度为 `n` 的正整数序列**连续**分成不超过 `m` 段。",
        "让**各段元素和的最大值**尽可能小！",
    ], size=19.5, space_after=14)
    add_text(s, 92, 360, 504, 28, "样例：`a = [4, 2, 4, 5, 1], m = 3` → 最优 **`6`**", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 416, ["4", "2", "4", "5", "1"],
        cell_w=82, cell_h=52, gap=12,
        indices=["段 1", "段 1", "段 2", "段 3", "段 3"],
        tones=["sky", "sky", "mint", "violet", "violet"],
        size=22, index_size=16, center_in=(64, 560),
    )
    add_text(s, 92, 480, 504, 36, "三段和分别是 `6, 4, 6`，最大段和 = **`6`**！", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 386, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 32, "单调性与贪心策略（000111）", size=22.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 244, ["0", "0", "1", "1", "1"],
        cell_w=78, cell_h=48, gap=12,
        indices=["S=4", "5", "6✓", "7", "8"],
        tones=["slate", "slate", "mint", "sky", "sky"],
        size=21, index_size=16, center_in=(656, 560),
    )
    add_bullets(s, 684, 318, 504, 200, [
        "上限 `mid` **越大**，所需段数越少 → 易 `≤ m`！",
        "**贪心 `check(mid)`**：从左往右能塞进当前段就塞；一旦超 `mid` 就**新开一段**。",
        "套用模板 1（找最小）：`best = mid; r = mid - 1;`",
    ], size=18.8, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.36)

    add_callout(
        s, 64, 568, T.CONTENT_W, 70,
        "必考边界：**`l = max(a[i])`**（单个数不能拆开！），**`r = sum(a[i])`**（全部放进 1 段！）。",
        tone="amber", size=20.5,
    )
    _ftr(s, 24)


def slide_25_p1182_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P1182 核心代码", "最大值最小化：贪心 check(mid) 实现与核对")

    add_code_box(
        s, 64, 146, 680, P1182_CHECK_CODE,
        title="p1182_check.cpp (核心判定)", hl_lines=[3, 7, 9, 10, 15],
        size_px=18.0, line_h_px=26.6, head_h=36, pad_y=12, start_ln=1, title_size=16.0,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 3–4 行：初始第 `1` 段，当前和 `cur = 0`。",
            "第 7–10 行：放不下 `a[i]` 就切新段。",
            "因 `l = max(a[i])`，必有 **`a[i]<=mid`**！",
        ],
        "样例核对 [4, 2, 4, 5, 1], m = 3",
        [
            "`mid=5`: `4|2|4|5|1` → **5段>3**（假）",
            "`mid=6`: `[4,2]|[4]|[5,1]` → **3段≤3**（真）",
        ],
        top_tone="sky", bot_tone="mint", body_sz=18.0, space_after=8,
    )
    _ftr(s, 25)


def slide_26_p2678_model(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 建模示范 B", "最小值最大化：洛谷 P2678 跳石头")

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述（`L ≤ 10^9, N ≤ 5 × 10^4`）", size=22.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 92, 224, 504, 148, [
        "河宽 `L`，中间有 `N` 块石头，位置为 `pos[1..N]`。",
        "最多移走 **`M` 块**石头，让**最短跳跃距离**尽可能大！",
    ], size=19.5, space_after=14)
    add_text(s, 92, 358, 504, 28, "样例：`L=25, N=5, M=2` → 移走 `2` 与 `14`，最短 **`4`**", size=18.2, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 416, ["0", "2", "11", "14", "17", "21", "25"],
        cell_w=62, cell_h=50, gap=9,
        indices=["起点", "移!", "", "移!", "", "", "终点"],
        tones=["sky", "pink", "mint", "pink", "mint", "mint", "sky"],
        size=19, index_size=16, center_in=(64, 560),
    )
    add_text(s, 92, 480, 504, 36, "留下的间距：`11, 6, 4, 4` → 最小间距 = **`4`**！", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 152, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "单调性与贪心策略（111000）", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 244, ["1", "1", "1", "0", "0"],
        cell_w=78, cell_h=48, gap=12,
        indices=["d=2", "3", "4✓", "5", "6"],
        tones=["sky", "sky", "mint", "slate", "slate"],
        size=21, index_size=16, center_in=(656, 560),
    )
    add_bullets(s, 684, 318, 504, 200, [
        "目标 `d` **越大**，移走石头越多 → 难 `≤ M`！",
        "**贪心 `check(d)`**：记录上一个保留石头 `last`，若间距 `< d` 就移走当前石头。",
        "套用模板 2（找最大）：`best = mid; l = mid + 1;`",
    ], size=18.8, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.36)

    add_callout(
        s, 64, 568, T.CONTENT_W, 70,
        "神级技巧：把终点当成第 `n + 1` 块石头 **`pos[n + 1] = L`**，循环一气呵成零特判！",
        tone="sky", size=20.5,
    )
    _ftr(s, 26)


def slide_27_p2678_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P2678 核心代码", "最小值最大化：贪心 check(d) 实现与核对")

    code_h = add_code_box(
        s, 64, 146, 680, P2678_CHECK_CODE,
        title="p2678_check.cpp (核心判定)", hl_lines=[3, 4, 6, 9, 11],
        size_px=18.6, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=16.0,
    )
    add_callout(
        s, 64, 146 + code_h + 22, 680, 648 - (146 + code_h + 22),
        "二分定界：**`l = 1, r = L, best = 0`**；\n当 `n == 0` 时直接跨河 `L`，`pos[1] = L` 照样返回 **`L`**！",
        tone="mint", size=19.2,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 3 行：`last=0` 出发，`cnt` 记移走数。",
            "第 4 行：先赋 `pos[n+1]=L` 统一终点。",
            "第 6–9 行：`< d` 移走，否则更新 `last`。",
        ],
        "样例核对（L=25, M=2）",
        [
            "`d=4`: 移 `2, 14` → `cnt=2≤2`（**`true`**）",
            "`d=5`: 移 `2, 14, 21` → `cnt=3>2`（**`false`**）",
        ],
        top_tone="sky", bot_tone="amber", body_sz=18.4, space_after=8,
    )
    _ftr(s, 27)


# =====================================================================
# 07 · 实数二分（固定 100 次 + 切绳子完整代码）
# =====================================================================
def slide_28_real_bs(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 实数二分", "没有 +1 / -1，如何保证小数二分永不卡死？")

    add_card(s, 64, 152, 560, 344, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 178, 500, 32, "死循环陷阱：`while (r - l > 1e-8)`", size=22.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 94, 228, 500, 238, [
        "`double` 只有约 **15 位**有效数字！",
        "当答案到 `10^9`，相邻 `double` 间距 **`> 10^{-8}`**。",
        "此时 `(l + r) / 2` 会四舍五入回 `l` 或 `r` → **`r - l` 永远不变，当场 TLE！**",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.38)

    add_card(s, 656, 152, 560, 344, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 178, 500, 32, "考场神技：固定循环 100 次！", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 684, 228, 504,
        [
            "for (int t = 0; t < 100; t++)",
            "{",
            "    double mid = (l + r) / 2.0;",
            "    if (check(mid))",
            "        l = mid;",
            "    else",
            "        r = mid;",
            "}",
        ],
        title="real_binary_search.cpp", hl_lines=[1, 5, 7],
        size_px=17.8, line_h_px=25.5, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )

    add_callout(
        s, 64, 524, T.CONTENT_W, 114,
        "算一笔账：每循环 1 次区间缩小一半；循环 **100 次** 后区间宽度缩为原来的 **`1 / 2^{100}` 约 `10^{-30}`**！\n比任何题目的精度要求都高一万倍，而且 **100% 不会死循环**（无 `best`，结束时 `l` 约等于 `r`）！",
        tone="sky", size=20.0,
    )
    _ftr(s, 28)


def slide_29_rope_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 拆解", "经典实数二分：切绳子（保留 2 位小数）")

    add_card(s, 64, 152, 560, 386, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "题目描述（POJ 1064 经典款）", size=22.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 92, 226, 504, 190, [
        "有 `n` 条绳子，长度分别为 `a[1..n]`（小数）。",
        "需要切出 **`k` 条等长**的绳子（不能拼接）。",
        "求每条绳子**最长**能有多长？结果保留 2 位小数。",
    ], size=19.5, space_after=14)
    add_rect(s, 92, 434, 504, 80, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.2, radius=10)
    add_text(s, 108, 442, 472, 64, "样例：`n = 4, k = 11`\n`8.02 7.43 4.57 5.39` → 输出 **`2.00`**", size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_card(s, 656, 152, 560, 386, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 32, "`check(len)` 怎么写？", size=22.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 684, 226, 504, 190, [
        "每根切出 `(long long)(a[i]/len)` 段绳子。",
        "累加总段数 `cnt`，判断 **`cnt >= k`**！",
        "每段越短切出越多 → 典型 **`111000`**（求最大）。",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=14)
    add_rect(s, 684, 434, 504, 80, fill=T.WHITE, border=T.TONES["violet"]["border"], border_w=1.2, radius=10)
    add_text(s, 700, 442, 472, 64, "验算 `len = 2.005`：\n`4 + 3 + 2 + 2 = 11` → 切掉多余尾数得 **`2.00`**！", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)

    add_callout(
        s, 64, 568, T.CONTENT_W, 70,
        "输出细节：若题目要求**向下截断**而非四舍五入，用 `floor(l * 100.0 + 1e-9) / 100.0` 防 `2.005 → 2.01`！",
        tone="amber", size=19.5,
    )
    _ftr(s, 29)


def slide_30_rope_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 代码（1/3）", "切绳子完整代码：头文件与 check(len)")

    add_code_box(
        s, 64, 146, 680, ROPE_CODE[:14],
        title="rope.cpp (1/3)", hl_lines=[6, 8, 9, 12, 13],
        size_px=18.6, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=16.0,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 8–9 行：`len==0` 返 `true` 防除零！",
            "第 10–12 行：`cnt` 开 `ll` 防爆 `int`。",
            "第 13 行：段数 `≥ k` 即合法。",
        ],
        "浮点精度小贴士",
        [
            "强转 `(long long)(a[i]/len)` 向零截断。",
            "因 `a[i]≥0, len>0`，等价向下取整。",
        ],
        top_tone="sky", bot_tone="amber", body_sz=18.4,
    )
    _ftr(s, 30)


def slide_31_rope_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 代码（2/3）", "切绳子完整代码：读入与实数定界")

    code_h = add_code_box(
        s, 64, 146, 680, ROPE_CODE[14:24],
        title="rope.cpp (2/3)", hl_lines=[4, 8, 10],
        size_px=18.8, line_h_px=29.5, head_h=36, pad_y=12, start_ln=15, title_size=16.0,
    )
    add_callout(
        s, 64, 146 + code_h + 22, 680, 648 - (146 + code_h + 22),
        "无解情形（例如总长度不够切出 `k` 段 `0.01`）：\n二分自然收敛到 `< 0.01`，截断后自动输出 **`0.00`**！",
        tone="sky", size=19.2,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 17–22 行：读入绳长，同步求最长 `maxL`。",
            "第 24 行：下界 `l = 0`，上界 `r = maxL`。",
            "最长那根可独自切多段，绝不能设 `minL`！",
        ],
        "为什么不用 `best`？",
        [
            "实数连续，直接把 `l` 或 `r` 贴到 `mid`。",
            "100 次后 `r - l < 10^{-25}`，**`l` 本身就是答案**！",
        ],
        top_tone="sky", bot_tone="violet", body_sz=18.4,
    )
    _ftr(s, 31)


def slide_32_rope_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 代码（3/3）", "切绳子完整代码：100 次循环与截断输出")

    code_h = add_code_box(
        s, 64, 146, 680, ROPE_CODE[24:],
        title="rope.cpp (3/3)", hl_lines=[1, 3, 5, 7, 9],
        size_px=17.8, line_h_px=28.8, head_h=36, pad_y=12, start_ln=25, title_size=16.0,
    )
    add_callout(
        s, 64, 146 + code_h + 20, 680, 648 - (146 + code_h + 20),
        "时间复杂度：**`O(100 × n)`**，常数极小，`n = 10^4` 仅需 `1ms`！",
        tone="mint", size=19.8,
    )
    _draw_side_cards(
        s, 766, 450,
        "逐行要点解析",
        [
            "第 25 行：固定 `100` 次，不用 `eps`。",
            "第 28–31 行：够切拉长 `l`，不够缩短 `r`。",
            "第 33 行：`+ 1e-9` 补偿误差，再 `floor` 截断。",
        ],
        "样例核对",
        [
            "`4 11` 样例 → `l` 约 `2.005` → 截断 **`2.00`**。",
            "若题面要求**四舍五入**，直接输出 `fixed << setprecision(2) << l`。",
        ],
        top_tone="sky", bot_tone="mint", body_sz=18.2,
    )
    _ftr(s, 32)


# =====================================================================
# 08 · 三类二分全景表 + 结构化避坑卡 + 总结
# =====================================================================
def slide_33_three_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 全景对比表", "整数二分 vs 二分答案 vs 实数二分")

    add_table(
        s, 64, 156, T.CONTENT_W, 336,
        headers=["类型", "二分对象", "循环写法", "边界更新", "代表例题"],
        rows=[
            ["整数二分查找", "有序数组下标 [1, n]", "`while (l <= r)` + `best`", "`mid ± 1`（零死循环）", "P2249 查找"],
            ["二分答案（整数）", "答案值域 [lo, hi]", "`while (l <= r)` + `best`", "`mid ± 1` + `check`", "P1873 / P1182"],
            ["实数二分", "连续区间 [l, r]", "`for (t = 0; t < 100; t++)`", "`l = mid` 或 `r = mid`", "切绳子 / 求根"],
        ],
        col_widths=[206, 224, 316, 232, 174],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet"],
    )

    add_callout(
        s, 64, 524, T.CONTENT_W, 114,
        "三句黄金法则：① 整数二分一律 **`while (l <= r)` + `best` + `mid ± 1`**；\n② 实数二分一律**固定 100 次**；③ 定界**宁宽勿窄**，中点一律 **`l + (r - l) / 2`**！",
        tone="sky", size=20.5,
    )
    _ftr(s, 33)


def slide_34_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单（1/2）", "最容易翻车的 3 个整数二分陷阱")

    _draw_pitfall_card(
        s, 64, 152, 368, 484, "1", "l = mid 死循环",
        "区间只剩 `[4, 5]` 时向下取整 `mid = 4`，分支再赋 `l = mid`。",
        "while (l < r)\n  if (ok) l = mid;",
        "while (l <= r)\n  if (ok) best=mid, l=mid+1;",
        "整数二分只写 `±1`，绝不写 `l=mid`！",
        "pink",
    )
    _draw_pitfall_card(
        s, 456, 152, 368, 484, "2", "mid 相加爆 int",
        "`l, r` 都接近 `1.5 × 10^9` 时，直接 `l + r` 超出 `INT_MAX`。",
        "int mid = (l + r) / 2;",
        "int mid = l + (r - l) / 2;",
        "先减再除不溢出，超大范围直接开 `ll`。",
        "amber",
    )
    _draw_pitfall_card(
        s, 848, 152, 368, 484, "3", "右边界 r 设太小",
        "错把数组分段上界设成 `max(a)` 或把切绳子设成 `minL`。",
        "ll r = maxA; // 段和可更大!",
        "ll r = sumA; // 宁宽勿窄",
        "范围放大十倍只多 3 步，别漏答案！",
        "violet",
    )
    _ftr(s, 34)


def slide_35_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单（2/2）", "最容易翻车的 3 个判定与实数陷阱")

    _draw_pitfall_card(
        s, 64, 152, 368, 484, "4", "check 累加爆 int",
        "P1873 砍树木头总和达 `10^{15}`，`int sum` 会溢出成负数。",
        "int sum = 0;\nsum += h[i] - mid;",
        "ll sum = 0;\nsum += h[i] - mid;",
        "累加总量、差值乘积，统统先开 `ll`！",
        "pink",
    )
    _draw_pitfall_card(
        s, 456, 152, 368, 484, "5", "实数 eps 死循环",
        "大数时 `double` 间距 `> 1e-8`，`r - l` 永远降不到阈值。",
        "while (r - l > 1e-8)\n  double mid = (l+r)/2;",
        "for (int t=0; t<100; t++)\n  double mid = (l+r)/2;",
        "固定敲 `100` 次，精度稳 `10^{-30}`！",
        "amber",
    )
    _draw_pitfall_card(
        s, 848, 152, 368, 484, "6", "忘核对 a[best] == q",
        "查存在性 `best` 停在首个 `≥ q`，未必等于 `q`。",
        "printf(\"%d\\n\", best);",
        "if (best!=-1 && a[best]==q)\n  printf(\"%d\\n\", best);",
        "先判下标合法，再核值真相等！",
        "sky",
    )
    _ftr(s, 35)


def slide_36_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 总结与练习", "一页回顾第 9 讲 & 洛谷必刷题单")

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 32, "本讲核心笔记", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 92, 224, 504, 322, [
        "**前提**：存在 `000111` 或 `111000` 单调跳变。",
        "**模板**：`while (l <= r)` + `best` + `mid ± 1`。",
        "**防爆**：`l + (r - l) / 2`，`check` 内累加开 `ll`。",
        "**二分答案**：猜 `mid` 写贪心判定，定界宁宽勿窄。",
        "**实数二分**：固定 100 次循环，按需截断或舍入。",
    ], size=19.5, space_after=14, line_spacing=1.38)

    add_card(s, 656, 152, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 178, 504, 32, "洛谷课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_table(
        s, 680, 226, 512, 266,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P2249", "查找", "整数模板 + STL"],
            ["P1873", "砍树", "二分答案入门"],
            ["P2440", "木材加工", "整数版切绳子"],
            ["P1182", "数列分段 II", "最大值最小化"],
            ["P2678", "跳石头", "最小值最大化"],
        ],
        col_widths=[104, 198, 210],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(
        s, 684, 508, 504, 40,
        "下一讲预告（第 10 讲）：**双指针与滑动窗口**",
        size=19.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 586, T.CONTENT_W, 60,
        "口诀：见“最大最小”想二分，见“单调两段”用 `best`，实数循环一百次！",
        tone="mint", size=20.5,
    )
    _ftr(s, 36)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_guess_number,
        slide_04_monotonicity,
        slide_05_monotone_check,
        slide_06_why_loop,
        slide_07_unified_template,
        slide_08_trace_model1,
        slide_09_trace_model2,
        slide_10_mid_and_best,
        slide_11_four_queries,
        slide_12_p2249_intro,
        slide_13_p2249_code1,
        slide_14_p2249_code2,
        slide_15_stl_bounds,
        slide_16_p2249_stl1,
        slide_17_p2249_stl2,
        slide_18_bs_answer_intro,
        slide_19_bounds_design,
        slide_20_p1873_intro,
        slide_21_p1873_code1,
        slide_22_p1873_code2,
        slide_23_p1873_code3,
        slide_24_p1182_model,
        slide_25_p1182_code,
        slide_26_p2678_model,
        slide_27_p2678_code,
        slide_28_real_bs,
        slide_29_rope_intro,
        slide_30_rope_code1,
        slide_31_rope_code2,
        slide_32_rope_code3,
        slide_33_three_compare,
        slide_34_pitfalls_1,
        slide_35_pitfalls_2,
        slide_36_summary,
    ]:
        fn(prs)
    assert len(prs.slides) == TOTAL, f"Expected {TOTAL} slides, got {len(prs.slides)}"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
