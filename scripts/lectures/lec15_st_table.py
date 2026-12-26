"""生成第 15 讲 PPTX：倍增思想与 ST 表（CinnamoFan 天空浅蓝白主题，29 页课堂投影大字版）."""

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

TOTAL = 29
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 15 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "15-倍增思想与ST表.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P3865_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int st[Maxn + 5][20], lg[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    scanf(\"%d%d\", &n, &m);",
    "    for (int i = 1; i <= n; i++)",
    "        scanf(\"%d\", &st[i][0]);",
    "    for (int i = 2; i <= n; i++)",
    "        lg[i] = lg[i >> 1] + 1;",
    "    for (int j = 1; j <= lg[n]; j++)",
    "        for (int i = 1; i + (1 << j) - 1 <= n; i++)",
    "            st[i][j] = max(st[i][j - 1],",
    "                           st[i + (1 << (j - 1))][j - 1]);",
    "    while (m--)",
    "    {",
    "        int l, r;",
    "        scanf(\"%d%d\", &l, &r);",
    "        int k = lg[r - l + 1];",
    "        int ans = max(st[l][k], st[r - (1 << k) + 1][k]);",
    "        printf(\"%d\\n\", ans);",
    "    }",
    "    return 0;",
    "}",
]

P2880_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 50000",
    "using namespace std;",
    "int stMax[Maxn + 5][18], stMin[Maxn + 5][18];",
    "int lg[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, q;",
    "    cin >> n >> q;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> stMax[i][0];",
    "        stMin[i][0] = stMax[i][0];",
    "    }",
    "    for (int i = 2; i <= n; i++)",
    "        lg[i] = lg[i >> 1] + 1;",
    "    for (int j = 1; j <= lg[n]; j++)",
    "        for (int i = 1; i + (1 << j) - 1 <= n; i++)",
    "        {",
    "            int p = i + (1 << (j - 1));",
    "            stMax[i][j] = max(stMax[i][j - 1],",
    "                              stMax[p][j - 1]);",
    "            stMin[i][j] = min(stMin[i][j - 1],",
    "                              stMin[p][j - 1]);",
    "        }",
    "    while (q--)",
    "    {",
    "        int l, r;",
    "        cin >> l >> r;",
    "        int k = lg[r - l + 1];",
    "        int p = r - (1 << k) + 1;",
    "        int mx = max(stMax[l][k], stMax[p][k]);",
    "        int mn = min(stMin[l][k], stMin[p][k]);",
    "        cout << mx - mn << '\\n';",
    "    }",
    "    return 0;",
    "}",
]


def _add_dual_cards(slide, x, y, w, h, gap, top_spec, bot_spec, title_size=22.5, body_size=19.5):
    """代码页右侧上下堆叠双卡片：消除空白，标题 22–24 px、正文 19.5–20 px."""
    h1 = (h - gap) / 2.0
    for idx, (num, title, items, tone) in enumerate([top_spec, bot_spec]):
        cy = y + idx * (h1 + gap)
        add_card(slide, x, cy, w, h1, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(slide, x + 18, cy + 16, w - 34, num, title, tone=tone, r=19, num_size=17, title_size=title_size)
        add_bullets(
            slide, x + 22, cy + 66, w - 40, h1 - 78, items,
            size=body_size, bullet_color=T.TONES[tone]["strong"], space_after=8, line_spacing=1.28,
        )


def _add_pitfall_card(slide, x, y, w, h, num, title, trigger, wrong, right, motto, tone="pink"):
    """结构化四栏避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(slide, x, y, w, h, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(slide, x + 22, y + 10, w - 44, num, title, tone=tone, r=16, num_size=16, title_size=21.5)

    band_y = y + 52
    band_h = h - 64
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
        add_rect(slide, cx, band_y, bw, 28, fill=tn["border"], border=None, radius=8)
        add_rect(slide, cx, band_y + 16, bw, 12, fill=tn["border"], border=None)
        add_text(
            slide, cx + 10, band_y, bw - 20, 28, label,
            size=16, color=tn["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.0,
        )
        add_text(
            slide, cx + 10, band_y + 30, bw - 20, band_h - 34, body,
            size=16.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, line_spacing=1.24,
            code_color=tn["text"],
        )
        cx += bw + gap


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 115, 276, 40, "CinnamoFan · 第 15 讲", tone="sky", size=17)

    add_text(s, 72, 206, 620, 138, "倍增思想与\nST 表", size=56, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 366, 620, 36, "Binary Lifting & Sparse Table", size=22, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 120, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 76,
        "用 `2^{j}` 幂次区间提前打表，\n把静态区间最值查询压进 **`O(1)`**！",
        size=21, color=T.TEXT_SUB, line_spacing=1.45,
    )

    add_chip(s, 72, 540, 152, 42, "倍增拆步", tone="sky", size=17)
    add_chip(s, 238, 540, 172, 42, "ST 表预处理", tone="mint", size=17)
    add_chip(s, 424, 540, 168, 42, "O(1) RMQ", tone="violet", size=17)

    add_text(s, 72, 640, 620, 32, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：重叠覆盖 [l, r]
    add_card(s, 732, 132, 484, 464, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 760, 162, 428, 32, "本讲核心模型预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 760, 204, 428, 28, "两段长为 `2^{k}` 的区间重叠取 `max`", size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 背景虚线基准（放在前景矩形之前）
    add_line(s, 782, 272, 782, 404, color=T.TEXT_MUTED, width_px=1.6, dash=True)
    add_line(s, 1166, 272, 1166, 404, color=T.TEXT_MUTED, width_px=1.6, dash=True)

    add_rect(s, 782, 256, 384, 34, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=9)
    add_text(s, 782, 256, 384, 34, "目标区间 [l, r]（长度 6，k = 2）", size=16.5, color=T.TONES["slate"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 782, 308, 256, 38, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=9)
    add_text(s, 782, 308, 256, 38, "st[l][k]（长 2^{k} = 4）", size=16.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 910, 360, 256, 38, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=9)
    add_text(s, 910, 360, 256, 38, "st[r - 2^{k} + 1][k]", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 768, 422, 412, 92, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(
        s, 782, 428, 384, 80,
        "中间重叠也没关系！`max(x, x) = x`\n预处理 `O(n log n)`  ·  查询 **`O(1)`**",
        size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )
    add_chip(s, 768, 534, 412, 40, "配套：洛谷 P3865 & P2880", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？", kicker_size=18, title_size=38)

    cards = [
        ("01", "倍增二进制拆分", "任意步数 `k` 都能拆成最多\n`log_{2} k` 次 `2^{j}` 幂次跳跃。", "sky", 64, 156),
        ("02", "幂等律与适用边界", "彻底分清为何 `max/min/gcd`\n能重叠覆盖，而 `sum` 不行。", "violet", 656, 156),
        ("03", "`st[i][j]` 建表与查询", "对半合并预处理 `O(n log n)`，\n配合 `lg[]` 实现 **`O(1)`** 查询。", "mint", 64, 352),
        ("04", "两道经典模板题实战", "P3865 单表最大值 + 快读，\nP2880 双表求区间 `max - min`。", "amber", 656, 352),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, y + 22, 512, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 78, 456, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.38)

    add_callout(
        s, 64, 556, 1152, 86,
        "知识脉络：**前缀和**（第 7 讲）搞定静态区间**求和** `O(1)` → **ST 表**（本讲）搞定静态区间**最值** `O(1)`！",
        tone="sky", size=20.5,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


def slide_03_binary_lifting_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 倍增直觉", "往前跳 13 步，怎样跳次数最少？", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 720, 382, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 88, 180, 672, 34, "规定每次只能跳 `1, 2, 4, 8, ...`（`2^{j}` 步）", size=22, color=T.PRIMARY_DARK, bold=True)

    base_y = 414
    x0 = 104
    step = 48.5
    # 先画数轴主线与跳跃虚线/箭头（放在圆点和标签下方）
    add_line(s, x0, base_y, x0 + 13 * step + 18, base_y, color=T.LINE, width_px=3.5)

    jumps = [
        (0, 8, "+8 (= 2^{3})", "sky", 278, 0),
        (8, 12, "+4 (= 2^{2})", "mint", 328, 0),
        (12, 13, "+1 (= 2^{0})", "amber", 374, 24),
    ]
    for a_pos, b_pos, lbl, tone, jy, dx_chip in jumps:
        xa = x0 + a_pos * step
        xb = x0 + b_pos * step
        col = T.TONES[tone]["strong"]
        add_line(s, xa, base_y, xa, jy, color=col, width_px=2.2, dash=True)
        add_line(s, xb, base_y, xb, jy, color=col, width_px=2.2, dash=True)
        add_arrow(s, xa, jy, xb, jy, color=col, width_px=3.0)
        cw = 138 if a_pos != 12 else 128
        cx_chip = max(84, min(754 - cw, (xa + xb) / 2 - cw / 2 + dx_chip))
        add_chip(s, cx_chip, jy - 34, cw, 28, lbl, tone=tone, size=16)

    key_pts = {0: "slate", 8: "sky", 12: "mint", 13: "amber"}
    for i in range(14):
        cx = x0 + i * step
        if i in key_pts:
            tk = key_pts[i]
            add_circle(s, cx, base_y, 13.5, fill=T.TONES[tk]["fill"], border=T.TONES[tk]["strong"], border_w=2.4)
            add_text(s, cx - 18, base_y + 20, 36, 26, str(i), size=16.5, color=T.TONES[tk]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
        else:
            add_circle(s, cx, base_y, 4.5, fill=T.TEXT_MUTED, border=None)
            add_text(s, cx - 16, base_y + 20, 32, 26, str(i), size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    add_text(s, 88, 480, 672, 34, "只需 **3 次跳跃** 就从 `0` 精确到达 `13`！", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 右侧：二进制拆分卡
    add_card(s, 808, 154, 408, 382, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 830, 180, 364, "1", "本质是二进制拆分", tone="violet", r=19, num_size=17, title_size=23)
    add_rect(s, 832, 240, 360, 108, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=12)
    add_text(
        s, 844, 250, 336, 88,
        "`13 = (1101)_{2}`\n`= 8 + 4 + 1`\n`= 2^{3} + 2^{2} + 2^{0}`",
        size=19.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )
    add_bullets(s, 834, 372, 360, 146, [
        "二进制第 `j` 位是 `1` 就跳 `2^{j}`。",
        "是 `0` 就直接跳过。",
        "任何 `k` 拆解结果**唯一**！",
    ], size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_callout(
        s, 64, 560, 1152, 82,
        "倍增一句话：**提前预处理“走 `2^{j}` 步”的结果，查询时按 `2` 的幂次快速拼装！**",
        tone="sky", size=21,
    )
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_binary_lifting_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 倍增通用模板", "用 4 行代码实现 `O(log k)` 跳跃", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680,
        [
            "// go[x][j]: 从 x 跳 2^j 步到达的位置",
            "// 预处理: 跳 2^j 步 = 连续跳两次 2^(j-1) 步",
            "for (int j = 1; j <= 30; j++)",
            "    for (int i = 1; i <= n; i++)",
            "        go[i][j] = go[go[i][j - 1]][j - 1];",
            "// 查询: 从 x 出发跳 k 步到哪里?",
            "for (int j = 30; j >= 0; j--)",
            "    if ((k >> j) & 1)",
            "        x = go[x][j];",
        ],
        title="binary_lifting.cpp", hl_lines=[5, 8, 9],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=14, show_ln=True, title_size=16, h=356,
    )

    _add_dual_cards(
        s, 770, 152, 446, 356, 18,
        ("1", "为什么要先预处理 `go`？", [
            "`2^{j}` 步 = 先跳 `2^{j-1}` 再跳 `2^{j-1}`。",
            "只用查一次二维数组就翻倍！",
        ], "sky"),
        ("2", "复杂度究竟快多少？", [
            "暴力跳 `k = 10^{9}` 步 → 直接 TLE。",
            "倍增最多只需 **`30` 次** 判断！",
        ], "mint"),
    )

    add_callout(
        s, 64, 536, 1152, 106,
        "核心心法记牢：把 **`2^{j}` 拆成两个 `2^{j-1}`**，这就是后面 ST 表 `st[i][j]` 递推的同一套思维！\n无论目标步数 `k` 有多大，预处理 `go[i][j]` 后都能在 **`O(log k)`** 内一步到位。",
        tone="amber", size=20,
    )
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_lifting_family(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 倍增算法家族", "学透倍增，打通一整套竞赛算法全家桶", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 344,
        headers=["算法 / 结构", "预处理什么 `2^{j}` 信息？", "查询怎么拼？", "单次查询"],
        rows=[
            ["快速幂（第 6 讲）", "`a^{1}, a^{2}, a^{4}, a^{8}, ...`", "按指数 `b` 二进制位连乘", "`O(log b)`"],
            ["**ST 表（本讲）**", "`[i, i+2^{j}-1]` 区间最值", "**两段重叠区间取 `max`**", "**`O(1)`**"],
            ["树上倍增 LCA", "`fa[u][j]` = 向上 `2^{j}` 步祖先", "对齐深度后从高位齐跳", "`O(log n)`"],
            ["倍增跳点优化", "`go[i][j]` = 跳 `2^{j}` 次终点", "按 `k` 二进制位转移", "`O(log k)`"],
        ],
        col_widths=[252, 384, 346, 170],
        header_size=19.5, cell_size=18.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None, None],
    )

    add_callout(
        s, 64, 534, 1152, 108,
        "惊喜对比：普通倍增查询需要拆成 `log n` 段，是 `O(log n)`；\n**ST 表**利用 `max / min` 允许重叠的特性，**只需 2 段就能盖满区间 → 直接压到 `O(1)`！**",
        tone="mint", size=20.5,
    )
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_rmq_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 问题引入", "静态区间最值（RMQ）：暴力为何扛不住？", kicker_size=18, title_size=38)

    add_card(s, 64, 152, 1152, 148, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 92, 168, 1096, 32,
        "给定**全程不变**的数组 `a[1..n]`（`n ≤ 10^{5}`），回答 `m ≤ 2 × 10^{6}` 次区间最大值 `max[l..r]`：",
        size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER,
    )
    add_array_strip(
        s, 0, 232, ["3", "1", "5", "4", "2", "8", "6", "7"],
        cell_w=92, cell_h=48, gap=14,
        indices=["1", "2", "3", "4", "5", "6", "7", "8"],
        tones=["white", "sky", "sky", "sky", "sky", "mint", "white", "white"], size=21,
        center_in=(64, 1152), index_size=16,
    )

    add_card(s, 64, 326, 560, 212, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, 348, 512, "×", "方案 1：每次暴力扫 `[l, r]`", tone="pink", r=18, num_size=18, title_size=22.5)
    add_bullets(s, 92, 404, 504, 118, [
        "单次查询最坏 **`O(n)`**，代码虽短。",
        "`n × m ≈ 2 × 10^{11}` 次比较，**必 TLE！**",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 326, 560, 212, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 680, 348, 512, "?", "方案 2：照搬前缀和数组？", tone="amber", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 684, 404, 504, 118, [
        "前缀和靠的是加法**有逆运算减法**。",
        "`max` 却**不能反减** → 下一页看反例！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(
        s, 64, 564, 1152, 78,
        "破局武器：**ST 表（Sparse Table，稀疏表）** — 预处理 `O(n log n)`，每次查询严格 **`O(1)`**！",
        tone="mint", size=21,
    )
    add_footer(s, 6, TOTAL, LABEL, size=15)


def slide_07_why_not_prefix(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 前缀和局限", "为什么前缀和能求区间和，却求不了最值？", kicker_size=18, title_size=38)

    # 左：前缀和可逆
    add_card(s, 64, 156, 560, 376, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 180, 512, "1", "区间求和：可相减（有逆运算）", tone="mint", r=19, num_size=17, title_size=22.5)
    add_rect(s, 96, 246, 496, 42, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.8, radius=10)
    add_text(s, 96, 246, 496, 42, "pre[6] = a[1]+a[2]+a[3]+a[4]+a[5]+a[6]", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 96, 304, 210, 42, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["strong"], border_w=1.8, radius=10)
    add_text(s, 96, 304, 210, 42, "pre[2] = a[1]+a[2]", size=17.5, color=T.TONES["slate"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 322, 304, 270, 42, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(s, 322, 304, 270, 42, "目标 [3..6] = 差值!", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 96, 372, 496, 134,
        "`sum[3..6] = pre[6] - pre[2]`\n\n减法能把 `[1..2]` 的贡献**精确抵消**，\n所以只存前缀就能 `O(1)` 回答任意区间和！",
        size=19.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    # 右：max 不可逆
    add_card(s, 656, 156, 560, 376, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 180, 512, "2", "区间最值：信息丢失无法还原", tone="pink", r=19, num_size=17, title_size=22.5)
    add_rect(s, 688, 246, 496, 42, fill=T.WHITE, border=T.TONES["pink"]["strong"], border_w=1.8, radius=10)
    add_text(s, 688, 246, 496, 42, "已知 A: [8, 2, 5, 4]  max[1..2]=8, max[1..4]=8", size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 688, 304, 496, 42, fill=T.WHITE, border=T.TONES["pink"]["strong"], border_w=1.8, radius=10)
    add_text(s, 688, 304, 496, 42, "已知 B: [8, 2, 8, 4]  max[1..2]=8, max[1..4]=8", size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 688, 372, 496, 134,
        "前缀最大值完全相同，\n但 A 的 `max[3..4] = 5`，B 的却是 **`8`**！\n**前缀统计丢掉了具体位置 → 无法相减！**",
        size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_callout(
        s, 64, 558, 1152, 82,
        "启发：既然 `max` 不能“减掉多余部分”，那我们干脆**允许两段覆盖重叠**，只要不漏格子就行！",
        tone="sky", size=20.5,
    )
    add_footer(s, 7, TOTAL, LABEL, size=15)


def slide_08_idempotence(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 幂等律直觉", "为什么区间重叠时，`max` 没错而求和错了？", kicker_size=18, title_size=38)

    # 上：数组展示 [1, 4] 与 [3, 6] 重叠在 {3, 4}
    add_card(s, 64, 152, 1152, 156, tone="white", radius=16)
    add_array_strip(
        s, 0, 198, ["3", "1", "5", "4", "2", "8"],
        cell_w=118, cell_h=50, gap=14,
        indices=["i=1", "i=2", "i=3 (重叠)", "i=4 (重叠)", "i=5", "i=6"],
        tones=["sky", "sky", "violet", "violet", "mint", "mint"], size=22,
        center_in=(64, 1152), index_size=16,
    )
    add_text(s, 96, 262, 1088, 30, "用左段 **`[1, 4]`** 和右段 **`[3, 6]`** 合并查询 `[1, 6]`，中间 **`5, 4`** 被算了两遍！", size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 下左：max 可以
    add_card(s, 64, 332, 560, 210, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, 354, 512, "√", "`max`：满足幂等律 `op(x, x) = x`", tone="mint", r=18, num_size=18, title_size=22)
    add_bullets(s, 92, 412, 504, 118, [
        "`max([1,4]) = 5`，`max([3,6]) = 8`。",
        "`max(5, 8) = 8`，重复元素**不影响结果**！",
        "公式：`max(x, x) = x` → **可重叠！**",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=8)

    # 下右：sum 不行
    add_card(s, 656, 332, 560, 210, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 354, 512, "×", "`sum`：不满足幂等律", tone="pink", r=18, num_size=18, title_size=22)
    add_bullets(s, 684, 412, 504, 118, [
        "`sum([1,4]) = 13`，`sum([3,6]) = 19`。",
        "`13 + 19 = 32 ≠ 23`（多加了 `5+4=9`）！",
        "公式：`x + x = 2x ≠ x` → **不可重叠！**",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=8)

    add_callout(
        s, 64, 568, 1152, 74,
        "专业术语：**可重复贡献问题** — 只要运算同时满足**结合律**与**幂等律** `f(x, x) = x`，就能用 ST 表！",
        tone="violet", size=20.5,
    )
    add_footer(s, 8, TOTAL, LABEL, size=15)


def slide_09_supported_ops(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 适用边界", "哪些区间运算能用 ST 表？一表分清！", kicker_size=18, title_size=38)

    add_table(
        s, 64, 158, 1152, 344,
        headers=["区间运算", "满足 `f(x, x) = x`？", "能否用 ST 表？", "单次查询 / 推荐替代"],
        rows=[
            ["最大值 `max` / 最小值 `min`", "**是**", "**可以**", "ST 表最优，**`O(1)`**"],
            ["最大公约数 `gcd`", "**是**", "**可以**", "ST 表（`O(log V)`）"],
            ["按位与 `&` / 按位或 `|`", "**是**", "**可以**", "ST 表，**`O(1)`**"],
            ["区间和 `sum`", "否（`x + x = 2x`）", "**不行**", "前缀和 / 树状数组"],
            ["按位异或 `a ^ b`", "否（`a ^ a = 0`）", "**不行**", "前缀异或和（自逆）"],
        ],
        col_widths=[320, 260, 190, 382],
        header_size=19.5, cell_size=18.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "mint", "pink", "pink"],
    )

    add_callout(
        s, 64, 534, 1152, 108,
        "另一个硬限制：ST 表只支持**静态数组（全程无修改）**！\n只要题目出现“把 `a[p]` 改成 `v`”，预处理表格就全作废 — 请切换第 16 讲的**树状数组 / 线段树**！",
        tone="amber", size=20.5,
    )
    add_footer(s, 9, TOTAL, LABEL, size=15)


def slide_10_st_state(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 状态定义", "`st[i][j]` 存什么？以 `i` 起、长 `2^{j}` 的最值", kicker_size=18, title_size=38)

    add_callout(
        s, 64, 150, 1152, 68,
        "定义：**`st[i][j]`** = 从下标 `i` 开始、长度为 **`2^{j}`** 的闭区间 **`[i, i + 2^{j} - 1]`** 内的最大值！",
        tone="sky", size=21,
    )

    add_card(s, 64, 238, 1152, 336, tone="white", radius=16)
    cell_w = 104
    gap = 12
    left_x = 246

    row_labels = [
        ("j = 0 (长 1)", 266, T.TEXT_MUTED),
        ("j = 1 (长 2)", 330, T.TONES["sky"]["text"]),
        ("j = 2 (长 4)", 416, T.TONES["mint"]["text"]),
        ("j = 3 (长 8)", 480, T.TONES["violet"]["text"]),
    ]
    for rtxt, ry, rcol in row_labels:
        add_text(s, 78, ry, 152, 36, rtxt, size=17.5, color=rcol, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    vals = ["3", "1", "5", "4", "2", "8", "6", "7"]
    for i in range(8):
        cx = left_x + i * (cell_w + gap)
        add_rect(s, cx, 264, cell_w, 40, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
        add_text(s, cx, 264, cell_w, 40, f"a[{i+1}]={vals[i]}", size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    for st_i, label in ((0, "st[1][1] = 3"), (2, "st[3][1] = 5"), (4, "st[5][1] = 8"), (6, "st[7][1] = 7")):
        cx = left_x + st_i * (cell_w + gap)
        w = 2 * cell_w + gap
        add_rect(s, cx, 328, w, 40, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=9)
        add_text(s, cx, 328, w, 40, label, size=17, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, left_x, 376, 8 * cell_w + 7 * gap, 28, "（注：代码里每个起点 i = 1..7 都会算出，此处仅画互不重叠的代表区间方便观察）", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)

    for st_i, label in ((0, "st[1][2] = max[1..4] = 5"), (4, "st[5][2] = max[5..8] = 8")):
        cx = left_x + st_i * (cell_w + gap)
        w = 4 * cell_w + 3 * gap
        add_rect(s, cx, 414, w, 40, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=9)
        add_text(s, cx, 414, w, 40, label, size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    w8 = 8 * cell_w + 7 * gap
    add_rect(s, left_x, 478, w8, 42, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=9)
    add_text(s, left_x, 478, w8, 42, "st[1][3] = max[1..8] = 8", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 96, 534, 1088, 28, "共 `log_{2} n` 层，每层最多 `n` 个状态 → 总格子数 **`O(n log n)`**！", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 588, 1152, 62,
        "牢记初始层 `j = 0`：长度 `2^{0} = 1`，所以 **`st[i][0] = a[i]`**！",
        tone="mint", size=20,
    )
    add_footer(s, 10, TOTAL, LABEL, size=15)


def slide_11_state_bounds(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 边界与空间", "右端点为何减 1？第二维数组要开多大？", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 540, 356, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 180, 492, "1", "闭区间右端点必减 1", tone="sky", r=19, num_size=17, title_size=23)
    add_rect(s, 90, 240, 488, 72, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 104, 246, 460, 60, "区间 `[i,  i + 2^{j} - 1]` 合法条件：\n**`i + (1 << j) - 1 <= n`**", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)
    add_bullets(s, 92, 336, 488, 160, [
        "例：`i = 1, j = 2`（长 4）覆盖 `[1, 4]`。",
        "右端是 `1 + 4 - 1 = 4`，而非 `5`！",
        "漏减 1 会漏算贴着末尾 `n` 的一段。",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=10)

    add_card(s, 632, 156, 584, 356, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 656, 180, 536, "2", "常见 `n` 对应的第二维大小", tone="amber", r=19, num_size=17, title_size=23)
    add_table(
        s, 656, 240, 536, 246,
        headers=["`n` 上限", "最小 `j`", "`2^{j}` 值", "建议数组声明"],
        rows=[
            ["`5 × 10^{4}`", "`16`", "`65536`", "`st[Maxn+5][18]`"],
            ["`1 × 10^{5}`", "`17`", "`131072`", "`st[Maxn+5][20]`"],
            ["`1 × 10^{6}`", "`20`", "`1048576`", "`st[Maxn+5][21]`"],
        ],
        col_widths=[122, 92, 120, 202],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None],
    )

    add_callout(
        s, 64, 540, 1152, 102,
        "空间核算：P3865 开 `st[100005][20]` 共约 `2 × 10^{6}` 个 `int` ≈ **`8 MB`**，\n远低于常见 128 MB / 512 MB 内存限制，开多 1~2 层完全没压力！",
        tone="mint", size=20.5,
    )
    add_footer(s, 11, TOTAL, LABEL, size=15)


def slide_12_st_build_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 对半合并递推", "怎么算出 `st[i][j]`？长区间对半拼！", kicker_size=18, title_size=38)

    add_card(s, 64, 156, 1152, 336, tone="white", radius=16, accent_top=T.PRIMARY)

    # 先画分界虚线和箭头（前景方块之前）
    add_line(s, 640, 250, 640, 422, color=T.TEXT_MUTED, width_px=2.0, dash=True)
    add_arrow(s, 404, 272, 404, 330, color=T.TONES["sky"]["strong"], width_px=3.0)
    add_arrow(s, 876, 272, 876, 330, color=T.TONES["mint"]["strong"], width_px=3.0)

    # 整段 [i, i + 2^j - 1]
    add_rect(s, 168, 206, 944, 58, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.2, radius=12)
    add_text(s, 168, 206, 944, 58, "st[i][j] ：区间 [i,  i + 2^{j} - 1]（总长度 2^{j}）", size=21.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 左半段
    add_rect(s, 168, 338, 464, 58, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=12)
    add_text(s, 168, 338, 464, 58, "st[i][j - 1]（左半长 2^{j-1}）", size=20, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右半段
    add_rect(s, 648, 338, 464, 58, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=12)
    add_text(s, 648, 338, 464, 58, "st[i + 2^{j-1}][j - 1]（右半长 2^{j-1}）", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 168, 418, 464, 34, "范围：`[i, i + 2^{j-1} - 1]`", size=18.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 648, 418, 464, 34, "范围：`[i + 2^{j-1}, i + 2^{j} - 1]`", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_callout(
        s, 64, 520, 1152, 122,
        "状态转移方程：\n**`st[i][j] = max(st[i][j - 1], st[i + (1 << (j - 1))][j - 1])`**\n左右两半无缝对接，不漏不重，`O(1)` 算出每一格！",
        tone="sky", size=21,
    )
    add_footer(s, 12, TOTAL, LABEL, size=15)


def slide_13_st_build_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 预处理代码", "ST 表建表核心循环与两大高危陷阱", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 700,
        [
            "// 1. 边界: j = 0 时长度为 1，即原数组",
            "for (int i = 1; i <= n; i++)",
            "    st[i][0] = a[i];",
            "// 2. 递推: 必须外层 j 从小到大，内层 i!",
            "for (int j = 1; j <= lg[n]; j++)",
            "    for (int i = 1; i + (1 << j) - 1 <= n; i++)",
            "    {",
            "        int p = i + (1 << (j - 1));",
            "        st[i][j] = max(st[i][j - 1],",
            "                       st[p][j - 1]);",
            "    }",
        ],
        title="st_build.cpp", hl_lines=[5, 6, 8, 9, 10],
        size_px=18.0, line_h_px=30.0, head_h=36, pad_y=12, show_ln=True, title_size=16, h=390,
    )

    _add_dual_cards(
        s, 788, 152, 428, 390, 18,
        ("1", "为何必须外层 `j`？", [
            "算 `st[i][j]` 要用到 **`st[p][j-1]`**。",
            "先算完所有 `j - 1` 层，转移才合法！",
        ], "pink"),
        ("2", "移位优先级陷阱", [
            "`-` 优先级**高于** `<<`！",
            "加括号 **`1 << (j - 1)`** 绝对最稳妥。",
        ], "amber"),
    )

    add_callout(
        s, 64, 566, 1152, 76,
        "小技巧：把 `p = i + (1 << (j - 1))` 单独提出来写，代码短一半、双表复用零出错！",
        tone="mint", size=20.5,
    )
    add_footer(s, 13, TOTAL, LABEL, size=15)


def slide_14_st_trace_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 建表手推 (1/2)", "小样例 `a = [3, 1, 5, 4, 2, 8]`：起点 `i = 1..3`", kicker_size=18, title_size=38)

    add_array_strip(
        s, 0, 186, ["3", "1", "5", "4", "2", "8"],
        cell_w=108, cell_h=48, gap=14,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6"],
        tones=["white", "mint", "mint", "mint", "mint", "white"], size=21,
        center_in=(64, 1152), index_size=16,
    )

    add_table(
        s, 64, 260, 1152, 248,
        headers=["起点 `i`", "`j = 0`（长 1）", "`j = 1`（长 2）", "`j = 2`（长 4）"],
        rows=[
            ["`i = 1`", "`st[1][0] = 3`", "`max(3, 1) = 3`", "`max(st[1][1], st[3][1]) = 5`"],
            ["`i = 2`", "`st[2][0] = 1`", "`max(1, 5) = 5`", "**`max(st[2][1], st[4][1]) = 5`**"],
            ["`i = 3`", "`st[3][0] = 5`", "`max(5, 4) = 5`", "`max(st[3][1], st[5][1]) = 8`"],
        ],
        col_widths=[160, 260, 300, 432],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None],
    )

    add_callout(
        s, 64, 536, 1152, 106,
        "重点核对高亮行 **`st[2][2]`**（对应区间 `[2, 5] = [1, 5, 4, 2]`）：\n左半 `[2, 3]` 查 `st[2][1] = 5`，右半 `[4, 5]` 查 `st[4][1] = 4` → 合并 **`max(5, 4) = 5`**！",
        tone="sky", size=20.5,
    )
    add_footer(s, 14, TOTAL, LABEL, size=15)


def slide_15_st_trace_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 建表手推 (2/2)", "继续填表：起点 `i = 4..6` 与越界检查", kicker_size=18, title_size=38)

    add_array_strip(
        s, 0, 186, ["3", "1", "5", "4", "2", "8"],
        cell_w=108, cell_h=48, gap=14,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6"],
        tones=["white", "white", "white", "sky", "sky", "amber"], size=21,
        center_in=(64, 1152), index_size=16,
    )

    add_table(
        s, 64, 260, 1152, 248,
        headers=["起点 `i`", "`j = 0`（长 1）", "`j = 1`（长 2）", "`j = 2`（长 4）"],
        rows=[
            ["`i = 4`", "`st[4][0] = 4`", "`max(4, 2) = 4`", "×（`4+4-1 = 7 > 6`）"],
            ["`i = 5`", "`st[5][0] = 2`", "`max(2, 8) = 8`", "×（`5+4-1 = 8 > 6`）"],
            ["`i = 6`", "`st[6][0] = 8`", "×（`6+2-1 = 7 > 6`）", "×（已越界，跳过）"],
        ],
        col_widths=[160, 260, 320, 412],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "amber"],
    )

    add_callout(
        s, 64, 536, 1152, 106,
        "只有 `i + (1 << j) - 1 <= n` 的格子才会被填入，整张表最多 **`n × log_{2} n`** 格，\n预处理时间复杂度严格 **`O(n log n)`**！查询时绝不会读到表外的 `×` 格。",
        tone="mint", size=20.5,
    )
    add_footer(s, 15, TOTAL, LABEL, size=15)


def slide_16_lg_precompute(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · lg[] 预处理", "怎么极速算出 `floor(log_{2} len)`？", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 580,
        [
            "// lg[1] 全局数组默认为 0",
            "lg[1] = 0;",
            "for (int i = 2; i <= n; i++)",
            "    lg[i] = lg[i >> 1] + 1;",
        ],
        title="build_lg.cpp", hl_lines=[2, 4],
        size_px=18.5, line_h_px=31.0, head_h=36, pad_y=14, show_ln=True, title_size=16, h=190,
    )

    add_card(s, 64, 368, 580, 176, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 388, 532, "1", "为什么不直接用 `log2(len)`？", tone="sky", r=18, num_size=17, title_size=22)
    add_bullets(s, 92, 440, 524, 92, [
        "`<cmath>` 的 `log2` 走浮点运算，**慢约 10 倍**。",
        "`lg[i]` 纯整数位运算，**零精度误差**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=8)

    add_table(
        s, 668, 154, 548, 390,
        headers=["`i`", "`i >> 1`", "递推算式", "`lg[i]`"],
        rows=[
            ["`1`", "—", "边界初值", "**`0`**"],
            ["`2`", "`1`", "`lg[1] + 1`", "**`1`**"],
            ["`3`", "`1`", "`lg[1] + 1`", "**`1`**"],
            ["`6`", "`3`", "`lg[3] + 1`", "**`2`**"],
            ["`8`", "`4`", "`lg[4] + 1`", "**`3`**"],
        ],
        col_widths=[100, 128, 210, 110],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, "mint", "sky"],
    )

    add_callout(
        s, 64, 568, 1152, 74,
        "规律：`i` 每右移 1 位（整除 `2`），二进制长度少 1，所以 **`lg[i] = lg[i / 2] + 1`**，严格 `O(n)` 打完！",
        tone="mint", size=20.5,
    )
    add_footer(s, 16, TOTAL, LABEL, size=15)


def slide_17_query_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · O(1) 查询原理", "两段 `2^{k}` 重叠区间，必能盖满 `[l, r]`！", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 1152, 342, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_array_strip(
        s, 0, 206, ["3", "1", "5", "4", "2", "8"],
        cell_w=124, cell_h=52, gap=14,
        indices=["i=1 (l)", "i=2", "i=3", "i=4", "i=5", "i=6 (r)"],
        tones=["sky", "sky", "violet", "violet", "mint", "mint"], size=22,
        center_in=(64, 1152), index_size=16,
    )
    # 数组总宽 6*124 + 5*14 = 814, start_x = 64 + (1152-814)/2 = 233
    sx = 233
    w4 = 4 * 124 + 3 * 14  # 538
    rx = sx + 2 * (124 + 14)

    # 重叠区间虚线框（先画在前景条之前）
    add_rect(s, sx, 282, w4, 42, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=10)
    add_text(s, sx, 282, w4, 42, "左段 st[l][k] = [1, 4]（长 2^{2} = 4）", size=18.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, rx, 340, w4, 42, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(s, rx, 340, w4, 42, "右段 st[r - 2^{k} + 1][k] = [3, 6]（长 4）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 116, 404, 1048, 72, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], radius=12)
    add_text(
        s, 132, 412, 1016, 56,
        "覆盖证明：取 `k = lg[len]` 必有 **`2^{k} <= len < 2^{k+1} = 2 × 2^{k}`**\n左端贴死 `l`，右端贴死 `r`，两段长度和 **`2 × 2^{k} > len`** → 必重叠、绝无漏格！",
        size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32,
    )

    add_callout(
        s, 64, 526, 1152, 116,
        "不用把长度拆成 `log n` 段！因为**允许重叠**，\n任何长度的 `[l, r]` 都能用**恰好 2 个**已预处理好的区间一次搞定 → 严格 **`O(1)`**！",
        tone="mint", size=21,
    )
    add_footer(s, 17, TOTAL, LABEL, size=15)


def slide_18_query_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 查询公式推导", "只需 3 行代码，零循环回答一次最值", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 154, 710,
        [
            "int len = r - l + 1;",
            "int k = lg[len];",
            "int p = r - (1 << k) + 1;",
            "int ans = max(st[l][k], st[p][k]);",
        ],
        title="st_query.cpp", hl_lines=[2, 3, 4],
        size_px=19.0, line_h_px=34.0, head_h=36, pad_y=16, show_ln=True, title_size=16, h=204,
    )

    add_card(s, 64, 386, 710, 158, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 88, 404, 662, "1", "右段起点为什么是 `r - (1 << k) + 1`？", tone="violet", r=18, num_size=17, title_size=22)
    add_text(
        s, 94, 456, 650, 74,
        "希望闭区间 **`[p, r]`** 的长度恰好等于 `2^{k}`，\n列方程 `r - p + 1 = 2^{k}`  →  解得 **`p = r - 2^{k} + 1`**！",
        size=20, color=T.TEXT, line_spacing=1.35,
    )

    add_card(s, 800, 154, 416, 390, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 824, 180, 368, "2", "边界自动成立！", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 828, 246, 360, 272, [
        "**单点 `[x, x]`**：`len = 1, k = 0`。",
        "`1 << 0 = 1`，故 **`p = x`**！",
        "退化为查 **`st[x][0]`** 本身。",
        "**整段长 `2^{m}`**：两段刚好完全重合，依然正确！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.3)

    add_callout(
        s, 64, 568, 1152, 74,
        "查询完全不写 `if` 特判，常数极小 — `2 × 10^{6}` 次询问也能轻松飞过！",
        tone="mint", size=20.5,
    )
    add_footer(s, 18, TOTAL, LABEL, size=15)


def slide_19_query_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 查询手推验证", "在 `a = [3, 1, 5, 4, 2, 8]` 上连查 3 个区间", kicker_size=18, title_size=38)

    add_array_strip(
        s, 0, 186, ["3", "1", "5", "4", "2", "8"],
        cell_w=108, cell_h=48, gap=14,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6"],
        tones=["white", "sky", "sky", "sky", "mint", "mint"], size=21,
        center_in=(64, 1152), index_size=16,
    )

    add_table(
        s, 64, 260, 1152, 248,
        headers=["查询 `[l, r]`", "`len`", "`k`", "左段 `st[l][k]`", "右段 `st[p][k]`", "答案"],
        rows=[
            ["`[1, 6]`", "`6`", "`2`", "`st[1][2] = 5`", "`st[3][2] = 8`", "**`8`**"],
            ["`[2, 4]`", "`3`", "`1`", "`st[2][1] = 5`", "`st[3][1] = 5`", "**`5`**"],
            ["`[5, 5]`", "`1`", "`0`", "`st[5][0] = 2`", "`st[5][0] = 2`", "**`2`**"],
        ],
        col_widths=[168, 108, 108, 310, 310, 148],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "sky"],
    )

    add_callout(
        s, 64, 536, 1152, 106,
        "逐条核对原数组：`max[1..6] = 8`，`max[2..4] = 5`，`max[5..5] = 2` —— **全部一次命中！**\n注意 `[2, 4]` 的右段起点：`p = 4 - 2^{1} + 1 = 3`，覆盖 `[3, 4]`。",
        tone="sky", size=20.5,
    )
    add_footer(s, 19, TOTAL, LABEL, size=15)


def slide_20_p3865_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 1 思路", "洛谷 P3865：【模板】ST 表 && RMQ 问题", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 176, 512, "1", "题目要求与数据规模", tone="sky", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 92, 232, 504, 196, [
        "长度 `n`（`1 <= n <= 10^{5}`）的整数序列。",
        "`m`（`1 <= m <= 2 × 10^{6}`）次区间最大值询问。",
        "元素范围 `0 <= a[i] <= 10^{9}`，`int` 够用。",
        "数组直接读进 **`st[i][0]`**，省掉 `a[]`！",
    ], size=19.8, space_after=12, line_spacing=1.32)

    add_card(s, 656, 154, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 680, 176, 512, "!", "本题最大陷阱：卡读入！", tone="pink", r=18, num_size=18, title_size=22.5)
    add_bullets(s, 684, 232, 504, 196, [
        "询问高达 **`2 × 10^{6}`** 次！",
        "裸写 `cin / cout` 不关同步，**必 TLE**！",
        "最稳写法：直接上 **`scanf / printf`**。",
        "时间：`1.7×10^{6} + 2×10^{6}`，轻松秒过！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.32)

    add_card(s, 64, 472, 1152, 168, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 492, 1096, 30, "官方样例核对（`n = 8, m = 8`）", size=20.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 92, 532, 1096, 92,
        "序列：`a[1..8] = [9, 3, 1, 7, 5, 6, 0, 8]`  ·  空间：`st[100005][20]` 仅约 **`8 MB`**\n8 次查询：`[1,6]→9  [1,5]→9  [2,7]→7  [2,6]→7  [1,8]→9  [4,8]→8  [3,7]→7  [1,8]→9`",
        size=19, color=T.TEXT, line_spacing=1.48,
    )
    add_footer(s, 20, TOTAL, LABEL, size=15)


def slide_21_p3865_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 1 代码 (1/2)", "P3865 完整代码：声明、读入与 `lg[]`", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P3865_CODE[0:12],
        title="p3865_st.cpp (1/2 · 读入与 lg)", hl_lines=[4, 8, 10, 12],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=1, title_size=16, h=414,
    )

    _add_dual_cards(
        s, 770, 152, 446, 414, 18,
        ("1", "为什么不另开 `a[]`？", [
            "`st[i][0]` 本来就存区间长度 1 的值。",
            "直接读入更省空间、代码更短！",
        ], "sky"),
        ("2", "若有负数怎么办？", [
            "读入的是**真实元素值**，无需填 `0`。",
            "负数序列同样完全正确！",
        ], "mint"),
    )

    add_callout(
        s, 64, 586, 1152, 62,
        "先打好 `lg[2..n]`（`lg[1]` 全局默认为 `0`），接下来两重循环直接用 `lg[n]` 作上界！",
        tone="sky", size=20,
    )
    add_footer(s, 21, TOTAL, LABEL, size=15)


def slide_22_p3865_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 1 代码 (2/2)", "P3865 完整代码：建表与 `O(1)` 查询", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 720, P3865_CODE[12:26],
        title="p3865_st.cpp (2/2 · 建表与查询)", hl_lines=[1, 2, 3, 4, 9, 10, 11],
        size_px=17.8, line_h_px=29.5, head_h=36, pad_y=12, start_ln=13, title_size=16, h=473,
    )

    _add_dual_cards(
        s, 806, 152, 410, 473, 20,
        ("1", "建表顺序再检查", [
            "外层 `j` 从 `1` 到 `lg[n]`。",
            "内层 `i + (1 << j) - 1 <= n`。",
        ], "amber"),
        ("2", "查询三连击", [
            "算 `k = lg[r - l + 1]`。",
            "合并 `st[l][k]` 与右段 `max`。",
        ], "mint"),
    )
    add_footer(s, 22, TOTAL, LABEL, size=15)


def slide_23_p2880_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 思路", "洛谷 P2880：Balanced Lineup（双表极差）", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 266, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 88, 176, 512, "1", "题目要求（`n ≤ 5×10^{4}`）", tone="violet", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 92, 232, 504, 174, [
        "`n` 头奶牛身高 `h[1..n]`，全程无修改。",
        "`q <= 1.8 × 10^{5}` 次询问区间 `[l, r]`。",
        "输出**最高身高 - 最低身高**（极差）！",
    ], size=20, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 656, 154, 560, 266, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 680, 176, 512, "2", "双 ST 表一次维护", tone="sky", r=18, num_size=17, title_size=22.5)
    add_bullets(s, 684, 232, 504, 174, [
        "`stMax[i][j]`：区间最大值。",
        "`stMin[i][j]`：区间最小值。",
        "同循环建表，查询分别取 `mx`、`mn` 输出 **`mx - mn`**。",
    ], size=20, bullet_color=T.PRIMARY, space_after=12)

    add_table(
        s, 64, 444, 1152, 200,
        headers=["样例 `h[1..6]`", "询问 `[l, r]`", "区间元素", "`mx`", "`mn`", "极差"],
        rows=[
            ["`[1, 7, 3, 4, 2, 5]`", "`[1, 5]`", "`1, 7, 3, 4, 2`", "`7`", "`1`", "**`6`**"],
            ["`[1, 7, 3, 4, 2, 5]`", "`[4, 6]`", "`4, 2, 5`", "`5`", "`2`", "**`3`**"],
            ["`[1, 7, 3, 4, 2, 5]`", "`[2, 2]`", "`7`", "`7`", "`7`", "**`0`**"],
        ],
        col_widths=[252, 160, 270, 140, 140, 190],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "mint"],
    )
    add_footer(s, 23, TOTAL, LABEL, size=15)


def slide_24_p2880_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 代码 (1/3)", "P2880 完整代码：双表声明与读入", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 680, P2880_CODE[0:16],
        title="p2880_lineup.cpp (1/3 · 双表初始化)", hl_lines=[4, 8, 9, 14, 15],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=16, h=492,
    )

    _add_dual_cards(
        s, 770, 148, 446, 492, 20,
        ("1", "第二维开 `18` 足够", [
            "`n <= 5 × 10^{4}`，`2^{16} = 65536`。",
            "两张表合计仅约 **`7.2 MB`**！",
            "多开到 `20` 也完全不超内存。",
        ], "violet"),
        ("2", "快读同步技巧", [
            "关同步后 `cin/cout` 与 `scanf` 同速。",
            "两张表的 `j = 0` 层赋相同初值。",
            "切忌混用 `scanf` 与关同步 `cin`！",
        ], "sky"),
    )
    add_footer(s, 24, TOTAL, LABEL, size=15)


def slide_25_p2880_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 代码 (2/3)", "P2880 完整代码：同步建立双 ST 表", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P2880_CODE[16:27],
        title="p2880_lineup.cpp (2/3 · 同步建表)", hl_lines=[2, 6, 7, 9],
        size_px=18.5, line_h_px=29.5, head_h=36, pad_y=12, start_ln=17, title_size=16, h=384.5,
    )

    _add_dual_cards(
        s, 770, 152, 446, 384.5, 18,
        ("1", "共用变量 `p` 更防错", [
            "`p = i + (1 << (j - 1))` 只算一次。",
            "`stMax` 与 `stMin` 同用 `p`，不会抄错！",
        ], "mint"),
        ("2", "可轻松扩展第三张表", [
            "想顺便查区间 `gcd`？",
            "在同一个循环里再加一行即可！",
        ], "sky"),
    )

    add_callout(
        s, 64, 560, 1152, 82,
        "别忘了先执行第 17–18 行的 **`lg[]` 预处理**，再让 `j` 循环到 `lg[n]`！",
        tone="amber", size=20.5,
    )
    add_footer(s, 25, TOTAL, LABEL, size=15)


def slide_26_p2880_code_3(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 代码 (3/3)", "P2880 完整代码：双表查询输出极差", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 152, 680, P2880_CODE[27:39],
        title="p2880_lineup.cpp (3/3 · 双表查询)", hl_lines=[5, 6, 7, 8, 9],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=28, title_size=16, h=408,
    )

    _add_dual_cards(
        s, 770, 152, 446, 408, 18,
        ("1", "查询同样提取 `p`", [
            "`p = r - (1 << k) + 1` 计算一次。",
            "先求 `mx` 与 `mn`，再相减 **`mx - mn`**。",
        ], "mint"),
        ("2", "输出换行用 `'\\n'`", [
            "`q` 可达 `1.8 × 10^{5}`，严禁 `endl`！",
            "单点查询 `[x, x]` 自动输出 `0`。",
        ], "pink"),
    )

    add_callout(
        s, 64, 580, 1152, 64,
        "两份完整模板已通过 `g++ -std=c++17 -O2 -Wall -Wextra` 零警告编译及随机对拍！",
        tone="mint", size=20,
    )
    add_footer(s, 26, TOTAL, LABEL, size=15)


def slide_27_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑卡 (1/2)", "常见避坑卡：建表顺序与区间下标", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "1", "内外层循环写反（先 `i` 后 `j`）",
        "算 `st[i][j]` 需要用到\n右侧还没算的 `st[p][j-1]`",
        "外层 `for i = 1..n`\n内层 `for j = 1..lg[n]`",
        "外层 `for j = 1..lg[n]`\n内层 `for i = 1..n`",
        "按层往上涨\n先枚举长度 j",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "2", "预处理右端点漏掉 `- 1`",
        "闭区间 `[i, i+2^{j}-1]`\n误写为开区间条件",
        "`i + (1 << j) <= n`\n漏掉贴着末尾的段！",
        "`i + (1 << j) - 1 <= n`\n精确包含下标 `n`",
        "起点加长度\n闭区间必减一",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "3", "查询右段起点漏掉 `+ 1`",
        "想让右段贴住右端 `r`\n却少加了 1 位偏移",
        "`st[r - (1 << k)][k]`\n多包 1 格且易越界",
        "`st[r - (1 << k) + 1][k]`\n长度恰好 `2^{k}`",
        "右端减长度\n闭区间必加一",
        tone="violet",
    )
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑卡 (2/2)", "常见避坑卡：适用条件、数组与快读", kicker_size=18, title_size=38)

    _add_pitfall_card(
        s, 64, 150, 1152, 154, "4", "对 `sum / xor` 硬上 ST 表",
        "忽略幂等律条件\n把重叠区间算了两遍",
        "用 ST 表求区间和\n或区间异或和",
        "`max/min/gcd/&/|` 用 ST\n`sum/xor` 用前缀和",
        "重叠不变值\n才敢上 ST 表",
        tone="pink",
    )
    _add_pitfall_card(
        s, 64, 322, 1152, 154, "5", "第二维太小 / 移位少括号",
        "`n = 10^{5}` 只开 `[15]`\n或复杂式忘加括号",
        "`int st[Maxn+5][15];`\n`i + 1 << (j - 1)`",
        "`int st[Maxn+5][20];`\n`i + (1 << (j - 1))`",
        "十万开二十\n移位必加括号",
        tone="amber",
    )
    _add_pitfall_card(
        s, 64, 494, 1152, 154, "6", "大数据量忘加速 I/O",
        "P3865 询问达 `2×10^{6}`\n裸 `cin/cout` 拖超时",
        "直接 `cin >> l >> r;`\n行尾疯狂写 `endl`",
        "直接用 `scanf/printf`\n或关同步 + `'\\n'`",
        "百万级询问\n快读配 `\\n`",
        tone="sky",
    )
    add_footer(s, 28, TOTAL, LABEL, size=15)


def slide_29_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 总结与题单", "ST 表核心速查卡片 & 课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 176, 504, 34, "ST 表四步核心速查", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 504, 174, [
        "**定义**：`st[i][j]` = `[i, i + 2^{j} - 1]` 最值。",
        "**初值**：`st[i][0] = a[i]`，`lg[1] = 0`。",
        "**递推**：外 `j` 内 `i`，左 `i` 右 `i + 2^{j-1}`。",
        "**查询**：`k = lg[len]`，合并 `l` 与 `r-2^{k}+1`。",
    ], size=19.2, space_after=10, line_spacing=1.28)
    add_code_box(
        s, 92, 412, 504,
        [
            "int p = i + (1 << (j - 1));",
            "st[i][j] = max(st[i][j - 1], st[p][j - 1]);",
            "ans = max(st[l][k], st[r - (1 << k) + 1][k]);",
        ],
        title="st_cheatsheet.cpp", hl_lines=[3],
        size_px=16.5, line_h_px=26.5, head_h=32, pad_y=10, show_ln=False, title_size=15.5, h=132,
    )

    add_card(s, 656, 154, 560, 404, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 176, 504, 34, "第 15 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 682, 222, 508, 308,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3865", "【模板】ST 表", "单表 max + 快读"],
            ["P2880", "Balanced Lineup", "双表求极差"],
            ["P1816", "忠诚", "静态区间最小值"],
            ["P2251", "质量检测", "定长滑窗 min"],
            ["P4155", "国旗计划", "倍增跳点进阶"],
        ],
        col_widths=[100, 198, 210],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(
        s, 64, 578, 1152, 70,
        "下一讲预告（第 16 讲）：**树状数组与线段树入门** — 解锁“动态修改 + 区间查询”！",
        tone="mint", size=21,
    )
    add_footer(s, 29, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_binary_lifting_visual,
        slide_04_binary_lifting_code,
        slide_05_lifting_family,
        slide_06_rmq_problem,
        slide_07_why_not_prefix,
        slide_08_idempotence,
        slide_09_supported_ops,
        slide_10_st_state,
        slide_11_state_bounds,
        slide_12_st_build_visual,
        slide_13_st_build_code,
        slide_14_st_trace_1,
        slide_15_st_trace_2,
        slide_16_lg_precompute,
        slide_17_query_visual,
        slide_18_query_code,
        slide_19_query_trace,
        slide_20_p3865_intro,
        slide_21_p3865_code_1,
        slide_22_p3865_code_2,
        slide_23_p2880_intro,
        slide_24_p2880_code_1,
        slide_25_p2880_code_2,
        slide_26_p2880_code_3,
        slide_27_pitfalls_1,
        slide_28_pitfalls_2,
        slide_29_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
