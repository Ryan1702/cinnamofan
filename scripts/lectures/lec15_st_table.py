"""生成第 15 讲 PPTX：倍增思想与 ST 表（CinnamoFan 天空浅蓝白主题，17 页）."""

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

TOTAL = 17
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
    "int stMax[Maxn + 5][18], stMin[Maxn + 5][18], lg[Maxn + 5];",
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


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 15 讲", tone="sky", size=15)

    add_text(s, 72, 208, 640, 134, "倍增思想与\nST 表", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Binary Lifting & Sparse Table", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "用 `2^{j}` 幂次区间提前打表，\n把静态区间最值查询压进 **`O(1)`**！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 146, 38, "倍增拆步", tone="sky", size=15)
    add_chip(s, 232, 536, 158, 38, "ST 表预处理", tone="mint", size=15)
    add_chip(s, 404, 536, 154, 38, "O(1) RMQ", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：重叠覆盖 [l, r]
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 206, 406, 24, "查询 `[l, r]` = 两段长为 `2^{k}` 的重叠区间取 max", size=14.8, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 背景基准虚线 [l, r]
    add_line(s, 792, 268, 792, 388, color=T.TEXT_MUTED, width_px=1.4, dash=True)
    add_line(s, 1162, 268, 1162, 388, color=T.TEXT_MUTED, width_px=1.4, dash=True)
    # 整段 [l, r]
    add_rect(s, 792, 256, 370, 30, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=8)
    add_text(s, 792, 256, 370, 30, "目标区间 [l, r]（长度 6，k = 2）", size=14, color=T.TONES["slate"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 左段 [l, l+3]
    add_rect(s, 792, 302, 246, 34, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=9)
    add_text(s, 792, 302, 246, 34, "st[l][k]（长 2^{k} = 4）", size=14.2, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 右段 [r-3, r]
    add_rect(s, 916, 348, 246, 34, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=9)
    add_text(s, 916, 348, 246, 34, "st[r - 2^{k} + 1][k]（长 4）", size=14.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 782, 408, 390, 82, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 418, 362, 62, "中间重叠也没关系！因为 `max(x, x) = x`\n预处理 `O(n log n)`  ·  查询 **`O(1)`**", size=15, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_chip(s, 774, 514, 406, 38, "配套：洛谷 P3865 & P2880 Balanced Lineup", tone="amber", size=13.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "倍增二进制拆分直觉", "理解为什么任意整数步数 `k` 都能拆成\n最多 `log_{2} k` 次 `2^{j}` 幂次跳跃。", "sky", 64, 158),
        ("02", "`st[i][j]` 状态定义与递推", "学会把长为 `2^{j}` 的区间对半合并，\n写出零 Bug 的 `O(n log n)` 预处理。", "violet", 656, 158),
        ("03", "`lg[]` 查表与 `O(1)` 查询", "用两个等长重叠区间严丝合缝盖住 `[l, r]`，\n彻底弄清“幂等律”的适用边界。", "mint", 64, 348),
        ("04", "两道经典模板题实战", "洛谷 P3865 单表区间最大值 +\nP2880 双表求区间 `max - min` 差值。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "衔接第 7 讲：**前缀和**解决静态区间**求和** `O(1)`，**ST 表**解决静态区间**最值** `O(1)`！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_binary_lifting(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 倍增直觉", "想往前跳 `13` 步，怎样跳次数最少？")

    # 左侧数轴跳跃图（先画底座和虚线，再画跳弧和节点）
    add_card(s, 64, 158, 680, 356, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 624, 30, "只能跳 `1, 2, 4, 8, ...`（`2^{j}` 步），从 `0` 跳到 `13`", size=19, color=T.PRIMARY_DARK, bold=True)

    # 数轴主线
    base_y = 390
    x0 = 104
    step = 45
    add_line(s, x0, base_y, x0 + 13 * step + 18, base_y, color=T.LINE, width_px=3.0)
    # 跳跃连线箭头（放在圆点前）
    jumps = [(0, 8, "+8 (= 2^{3})", "sky", 282, 0), (8, 12, "+4 (= 2^{2})", "mint", 316, 0), (12, 13, "+1 (= 2^{0})", "amber", 352, 16)]
    for a_pos, b_pos, lbl, tone, jy, dx_chip in jumps:
        xa = x0 + a_pos * step
        xb = x0 + b_pos * step
        col = T.TONES[tone]["strong"]
        add_line(s, xa, base_y, xa, jy, color=col, width_px=2.2, dash=True)
        add_line(s, xb, base_y, xb, jy, color=col, width_px=2.2, dash=True)
        add_arrow(s, xa, jy, xb, jy, color=col, width_px=2.8)
        add_chip(s, (xa + xb) / 2 - 56 + dx_chip, jy - 31, 112, 25, lbl, tone=tone, size=13.5)

    # 刻度点
    key_pts = {0: "slate", 8: "sky", 12: "mint", 13: "amber"}
    for i in range(14):
        cx = x0 + i * step
        if i in key_pts:
            tk = key_pts[i]
            add_circle(s, cx, base_y, 13, fill=T.TONES[tk]["fill"], border=T.TONES[tk]["strong"], border_w=2.2)
            add_text(s, cx - 18, base_y + 18, 36, 24, str(i), size=14.5, color=T.TONES[tk]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
        else:
            add_circle(s, cx, base_y, 4.5, fill=T.TEXT_MUTED, border=None)
            add_text(s, cx - 14, base_y + 18, 28, 24, str(i), size=13.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    add_text(s, 92, 456, 624, 34, "只需 **3 次**跳跃！若 `k = 10^{9}`，最多也只要 **`30` 次**！", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧二进制拆分 + 核心代码
    add_card(s, 770, 158, 446, 356, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 796, 184, 394, 30, "本质就是**二进制拆分**", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 796, 224, 394, 64, "`13 = (1101)_{2}`\n`= 1×2^{3} + 1×2^{2} + 0×2^{1} + 1×2^{0}`", size=16, color=T.TEXT, bold=True, line_spacing=1.5)
    add_code_box(
        s, 796, 308, 394,
        [
            "// k 步跳到哪个位置?",
            "for (int j = 20; j >= 0; j--)",
            "    if ((k >> j) & 1)",
            "        x = go[x][j];",
        ],
        title="jump_k.cpp", hl_lines=[3, 4],
        size_px=14.6, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_callout(s, 64, 548, 1152, 76, "倍增思想一句话：**提前算好“走 `2^{j}` 步”的结果，查询时按二进制拼装（或两段重叠覆盖）！**", tone="sky", size=18)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_lifting_family(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 倍增全景", "学透这一种思想，打通整套竞赛算法全家桶！")

    add_table(
        s, 64, 166, 1152, 326,
        headers=["算法 / 数据结构", "预处理了什么 `2^{j}` 信息？", "查询方式", "单次查询复杂度"],
        rows=[
            ["快速幂（第 6 讲）", "`a^{1}, a^{2}, a^{4}, a^{8}, ...`", "按指数 `b` 的二进制位连乘", "`O(log b)`"],
            ["**ST 表（本讲主角）**", "`st[i][j]` = 区间 `[i, i+2^{j}-1]` 最值", "**两段长为 `2^{k}` 的区间重叠取 max**", "**`O(1)`**"],
            ["树上倍增 LCA（进阶）", "`fa[u][j]` = 节点 `u` 往上跳 `2^{j}` 步的祖先", "先对齐深度，再从高位到低位齐跳", "`O(log n)`"],
            ["倍增跳点 / 序列优化", "`go[i][j]` = 从 `i` 贪心跳 `2^{j}` 次终点", "按 `k` 的二进制位依次转移", "`O(log k)`"],
        ],
        col_widths=[252, 390, 340, 170],
        header_size=16, cell_size=15.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None, None],
    )

    add_callout(s, 64, 526, 1152, 102, "发现了吗？**ST 表**甚至比一般倍增更狠！\n因为 `max / min` 允许重叠，不用把长度拆成 `log n` 段，**只要 2 段就够了 → 直接 `O(1)`！**", tone="mint", size=18)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_rmq_problem(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 问题引入", "静态区间最值（RMQ）：为什么前缀和帮不上忙？")

    add_card(s, 64, 158, 1152, 128, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 174, 1096, 26, "题意：数组 `a[1..n]` **全程不修改**（`n ≤ 10^{5}`），回答 `m ≤ 2 × 10^{6}` 次询问：`max(a[l], a[l+1], ..., a[r])`", size=16.8, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 224, ["3", "1", "5", "4", "2", "8", "6", "7"],
        cell_w=82, cell_h=44, gap=12,
        indices=["1", "2", "3", "4", "5", "6", "7", "8"],
        tones=["white", "sky", "sky", "sky", "sky", "mint", "white", "white"], size=19,
        center_in=(64, 1152),
    )

    add_card(s, 64, 314, 560, 226, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 342, 504, 30, "方案 1：暴力遍历 `[l, r]`", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 390, 504, 126, [
        "每次扫一遍 `[l, r]`，单次 `O(n)`。",
        "总次数 `n × m ≈ 2 × 10^{11}`，**直接 TLE！**",
        "虽然代码 3 行，但完全扛不住大数据。",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_card(s, 656, 314, 560, 226, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 342, 504, 30, "方案 2：模仿前缀和？行不通！", size=20, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 390, 504, 126, [
        "前缀和能用，因为 `+` 有逆运算 **`-`**。",
        "但 `max` **没有逆运算**：知道 `max[1..6]=8` 和 `max[1..2]=3`，",
        "你还是不知道 `max[3..6]` 是多少！",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)

    add_callout(s, 64, 568, 1152, 68, "破局之道：**ST 表（Sparse Table，稀疏表）**—— 预处理 `O(n log n)`，每次查询 **`O(1)`**！", tone="mint", size=18)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_st_state(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 状态定义", "ST 表存什么？以 `i` 为起点、长为 `2^{j}` 的区间最值！")

    # 状态定义条
    add_callout(s, 64, 152, 1152, 68, "定义：`st[i][j]` = 从下标 `i` 开始，长度为 **`2^{j}`** 的闭区间 **`[i, i + 2^{j} - 1]`** 内的最大值！", tone="sky", size=18.5)

    # 多层覆盖图 (n = 8)
    add_card(s, 64, 240, 1152, 298, tone="white", radius=16)
    cell_w = 101
    gap = 12
    left_x = 220
    add_text(s, 78, 266, 130, 30, "j = 0 (长 1)", size=14.2, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 78, 324, 130, 30, "j = 1 (长 2)", size=14.2, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 78, 390, 130, 30, "j = 2 (长 4)", size=14.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 78, 448, 130, 30, "j = 3 (长 8)", size=14.2, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # j = 0: 8个单格
    vals = ["3", "1", "5", "4", "2", "8", "6", "7"]
    for i in range(8):
        cx = left_x + i * (cell_w + gap)
        add_rect(s, cx, 264, cell_w, 34, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=7)
        add_text(s, cx, 264, cell_w, 34, f"a[{i+1}]={vals[i]}", size=14.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # j = 1: 示例区间
    segs_j1 = [(0, "st[1][1]=3"), (1, "st[2][1]=5"), (2, "st[3][1]=5"), (4, "st[5][1]=8"), (6, "st[7][1]=7")]
    for idx_s, (st_i, label) in enumerate(segs_j1):
        cx = left_x + st_i * (cell_w + gap)
        w = 2 * cell_w + gap
        if st_i in (0, 2, 4, 6):
            add_rect(s, cx, 322, w, 34, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.6, radius=8)
            add_text(s, cx, 322, w, 34, label, size=14.2, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, left_x, 362, 8 * cell_w + 7 * gap, 22, "（提示：其实每个起点 i=1..7 都会算，上面只画不重叠的代表格方便阅读）", size=13.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER)

    # j = 2: 2 段
    for st_i, label in ((0, "st[1][2] = max[1..4] = 5"), (4, "st[5][2] = max[5..8] = 8")):
        cx = left_x + st_i * (cell_w + gap)
        w = 4 * cell_w + 3 * gap
        add_rect(s, cx, 388, w, 34, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.6, radius=8)
        add_text(s, cx, 388, w, 34, label, size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # j = 3: 1 段
    w8 = 8 * cell_w + 7 * gap
    add_rect(s, left_x, 446, w8, 34, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=1.8, radius=8)
    add_text(s, left_x, 446, w8, 34, "st[1][3] = max[1..8] = 8", size=15, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 92, 498, 1096, 26, "右端点公式：`i + (1 << j) - 1 ≤ n`（**必须减 1！** 比如 `i = 1, j = 2` 占 `[1, 4]`，右端是 `1 + 4 - 1 = 4`）", size=15.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_callout(s, 64, 558, 1152, 70, "第二维要开多大？`2^{17} = 131072 > 10^{5}`，`2^{20} = 1048576 > 10^{6}` —— 开 `st[Maxn + 5][20]` 稳吃 `n ≤ 10^{6}`！", tone="amber", size=17)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_st_build(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 预处理递推", "怎么快速算出 `st[i][j]`？—— 长区间对半拼！")

    # 上方示意图：大区间拆成左右两半
    add_card(s, 64, 152, 1152, 196, tone="white", radius=16, accent_top=T.PRIMARY)
    # 整段
    add_rect(s, 184, 178, 912, 40, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, 184, 178, 912, 40, "st[i][j]  ：区间 [i,  i + 2^{j} - 1]（长度 2^{j}）", size=16.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 分界箭头
    add_arrow(s, 412, 224, 412, 254, color=T.TONES["sky"]["strong"], width_px=2.5)
    add_arrow(s, 868, 224, 868, 254, color=T.TONES["mint"]["strong"], width_px=2.5)
    # 左半段
    add_rect(s, 184, 260, 448, 42, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=10)
    add_text(s, 184, 260, 448, 42, "st[i][j - 1]  （左半长 2^{j-1}）", size=15.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 右半段
    add_rect(s, 648, 260, 448, 42, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=10)
    add_text(s, 648, 260, 448, 42, "st[i + 2^{j-1}][j - 1]  （右半长 2^{j-1}）", size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 184, 312, 912, 24, "左半末尾 `i + 2^{j-1} - 1`，右半紧接着从 `i + 2^{j-1}` 开始，刚好无缝衔接！", size=15, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    # 下方左：代码；右：关键注意点
    add_code_box(
        s, 64, 372, 650,
        [
            "// 边界: j = 0 时长度为 1，就是原数组本身",
            "for (int i = 1; i <= n; i++)",
            "    st[i][0] = a[i];",
            "// 递推: 必须先枚举 j（从小到大），再枚举 i!",
            "for (int j = 1; j <= lg[n]; j++)",
            "    for (int i = 1; i + (1 << j) - 1 <= n; i++)",
            "        st[i][j] = max(st[i][j - 1],",
            "                       st[i + (1 << (j - 1))][j - 1]);",
        ],
        title="st_build.cpp", hl_lines=[5, 6, 7, 8],
        size_px=14.4, line_h_px=25.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 744, 372, 472, 252, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 774, 398, 412, 30, "两个千万别写反的地方！", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 774, 444, 412, 166, [
        "**循环顺序**：必须**外层 `j` 内层 `i`**！因为算 `j` 时要用**所有位置**的 `j - 1`。",
        "**越界条件**：`i + (1 << j) - 1 <= n`（若 `i` 从 `1` 开始）。",
        "**优先级坑**：写 **`1 << (j - 1)`**，括号不能省！",
    ], size=16.2, bullet_color=T.TONES["amber"]["strong"], space_after=12)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_st_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 建表手推", "跟着小样例 `a = [3, 1, 5, 4, 2, 8]` 亲手填满 `st[i][j]`")

    add_table(
        s, 64, 160, 1152, 336,
        headers=["起点 `i`", "`a[i]`", "`j = 0`（长 1）", "`j = 1`（长 2）", "`j = 2`（长 4）"],
        rows=[
            ["`i = 1`", "3", "`st[1][0] = 3`", "`max(3, 1) = 3`", "`max(st[1][1], st[3][1]) = 5`"],
            ["`i = 2`", "1", "`st[2][0] = 1`", "`max(1, 5) = 5`", "**`max(st[2][1], st[4][1]) = 5`**"],
            ["`i = 3`", "5", "`st[3][0] = 5`", "`max(5, 4) = 5`", "`max(st[3][1], st[5][1]) = 8`"],
            ["`i = 4`", "4", "`st[4][0] = 4`", "`max(4, 2) = 4`", "×（`4+4-1=7 > 6` 越界）"],
            ["`i = 5`", "2", "`st[5][0] = 2`", "`max(2, 8) = 8`", "×（`5+4-1=8 > 6` 越界）"],
            ["`i = 6`", "8", "`st[6][0] = 8`", "×（`6+2-1=7 > 6` 越界）", "×（越界）"],
        ],
        col_widths=[140, 100, 230, 280, 402],
        header_size=16, cell_size=15.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None, None, None, None],
    )

    add_callout(s, 64, 526, 1152, 104, "重点看高亮行 `st[2][2]`（区间 `[2, 5] = [1, 5, 4, 2]`）：\n左半 `[2, 3]` 查 `st[2][1] = 5`，右半 `[4, 5]` 查 `st[4][1] = 4`，合并 `max(5, 4) = 5`！\n总表只有 `n × log_{2} n` 个格子，预处理严格 **`O(n log n)`**！", tone="sky", size=17)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_query_principle(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · O(1) 查询原理", "两段长为 `2^{k}` 的重叠区间，严丝合缝盖住 `[l, r]`！")

    # 上方示意图
    add_card(s, 64, 152, 1152, 268, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_array_strip(
        s, 0, 198, ["3", "1", "5", "4", "2", "8"],
        cell_w=118, cell_h=46, gap=14,
        indices=["i=1 (l)", "i=2", "i=3", "i=4", "i=5", "i=6 (r)"],
        tones=["sky", "sky", "violet", "violet", "mint", "mint"], size=20,
        center_in=(64, 1152),
    )
    # 括号横条：对齐 6 个格子 (total = 6*118 + 5*14 = 778, start = 64 + (1152-778)/2 = 251)
    sx = 251
    w4 = 4 * 118 + 3 * 14  # 514
    # 左段 [1..4]
    add_rect(s, sx, 262, w4, 34, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=9)
    add_text(s, sx, 262, w4, 34, "左段 st[l][k] = [1, 4]（长 2^{2} = 4）", size=15, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    # 右段 [3..6]
    rx = sx + 2 * (118 + 14)
    add_rect(s, rx, 310, w4, 34, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=9)
    add_text(s, rx, 310, w4, 34, "右段 st[r - 2^{k} + 1][k] = [3, 6]（长 2^{2} = 4）", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 96, 356, 1088, 54, "为什么一定能盖满？因为 `k = floor(log_{2} len)` 保证 **`2^{k} ≤ len < 2^{k+1} = 2 × 2^{k}`**！\n两段加起来长度 **`2 × 2^{k} > len`**，左端贴死 `l`，右端贴死 `r`，**中间必有重叠，绝无漏格！**", size=15.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    # 下方公式代码
    add_code_box(
        s, 64, 444, 710,
        [
            "int len = r - l + 1;",
            "int k = lg[len];",
            "int ans = max(st[l][k], st[r - (1 << k) + 1][k]);",
        ],
        title="st_query.cpp", hl_lines=[2, 3],
        size_px=15.2, line_h_px=28.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_card(s, 800, 444, 416, 136, tone="violet", radius=16)
    add_text(s, 826, 464, 364, 28, "为什么 `r - (1 << k) + 1`？", size=18, color=T.TONES["violet"]["text"], bold=True)
    add_text(s, 826, 494, 364, 74, "要使 `[p, r]` 长度恰好等于 `2^{k}`，\n解方程 `r - p + 1 = 2^{k}` →\n**`p = r - 2^{k} + 1`**！", size=15.2, color=T.TEXT, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 598, 1152, 52, "只需 3 行、零循环，每次查询严格 **`O(1)`**！", tone="mint", size=17)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_idempotence_and_lg(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 适用边界与 lg[]", "哪些运算能用 ST 表？如何极速算 `log_{2}`？")

    add_table(
        s, 64, 158, 700, 294,
        headers=["运算类型", "满足 `f(x, x) = x`？", "能否用 ST 表？", "推荐替代方案"],
        rows=[
            ["`max` / `min`", "**是**", "**可以！**", "ST 表最优（`O(1)`）"],
            ["`gcd`（最大公约数）", "**是**", "**可以！**", "ST 表（`O(log V)`）"],
            ["按位与 `&` / 或 `|`", "**是**", "**可以！**", "ST 表（`O(1)`）"],
            ["区间和 `sum`", "否（`x+x=2x`）", "**不行！**", "前缀和 / 树状数组"],
            ["按位异或 `a ^ b`", "否（`a ^ a = 0`）", "**不行！**", "前缀异或和"],
        ],
        col_widths=[165, 195, 150, 190],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "mint", "pink", "pink"],
    )

    add_card(s, 788, 158, 428, 294, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 814, 184, 376, 30, "用 `lg[]` 递推代替 `log2()`", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 814, 228, 376,
        [
            "lg[1] = 0;",
            "for (int i = 2; i <= n; i++)",
            "    lg[i] = lg[i >> 1] + 1;",
        ],
        title="build_lg.cpp", hl_lines=[3],
        size_px=14.8, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )
    add_text(s, 814, 370, 376, 68, "例如：`lg[6] = lg[3] + 1 = 2`！\n比 `<cmath>` 的 `log2()` **快 10 倍**，\n且彻底避开浮点数精度误差！", size=15.2, color=T.TEXT_SUB, line_spacing=1.45)

    add_callout(s, 64, 488, 1152, 132, "记住一个核心词：**可重复贡献问题（幂等律）**！\n只要区间运算满足结合律 + `op(x, x) = x`，两段区间重叠了结果**依然完全正确**，就能放心地用 ST 表 `O(1)` 回答！\n而且注意：ST 表只适合**静态数组**（无修改）；一旦题目要**修改元素**，请直接看第 16 讲的树状数组与线段树！", tone="sky", size=17)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_query_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 查询手推", "在 `a = [3, 1, 5, 4, 2, 8]` 上连查 3 个区间验证公式")

    add_array_strip(
        s, 0, 182, ["3", "1", "5", "4", "2", "8"],
        cell_w=104, cell_h=46, gap=14,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5", "i=6"],
        tones=["white", "sky", "sky", "sky", "mint", "mint"], size=20,
        center_in=(64, 1152),
    )

    add_table(
        s, 64, 256, 1152, 260,
        headers=["查询 `[l, r]`", "长度 `len`", "`k = lg[len]`", "左段 `st[l][k]`", "右段 `st[r - 2^{k} + 1][k]`", "答案 `max`"],
        rows=[
            ["`[1, 6]`", "`6`", "`2`（`2^{2}=4`）", "`st[1][2] = 5` (`[1,4]`)", "`st[3][2] = 8` (`[3,6]`)", "**`8`** （正确）"],
            ["`[2, 4]`", "`3`", "`1`（`2^{1}=2`）", "`st[2][1] = 5` (`[2,3]`)", "`st[3][1] = 5` (`[3,4]`)", "**`5`** （正确）"],
            ["`[5, 5]`", "`1`", "`0`（`2^{0}=1`）", "`st[5][0] = 2` (`[5,5]`)", "`st[5][0] = 2` (`[5,5]`)", "**`2`** （正确）"],
        ],
        col_widths=[160, 120, 175, 250, 277, 170],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "sky"],
    )

    add_callout(s, 64, 548, 1152, 82, "看 `[5, 5]` 这种单点询问：`len = 1, k = 0, 1 << 0 = 1`，\n左右段都退化为 **`st[5][0]`**，**不用写任何特判**就能自动算对！", tone="amber", size=17.5)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_p3865_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 1 思路", "洛谷 P3865：【模板】ST 表 && RMQ 问题")

    add_card(s, 64, 158, 560, 276, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目要求（经典板子题）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 232, 504, 182, [
        "给定长度为 `n`（`1 ≤ n ≤ 10^{5}`）的整数序列。",
        "回答 `m`（`1 ≤ m ≤ 2 × 10^{6}`）次询问。",
        "每次给出 `[l, r]`，输出该区间内的**最大值**。",
        "元素范围 `0 ≤ a[i] ≤ 10^{9}`，`int` 刚好存得下。",
    ], size=16.5, space_after=12)

    add_card(s, 656, 158, 560, 276, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 184, 504, 30, "这题最狠的陷阱：**卡读入！**", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 182, [
        "询问数高达 **`m = 2 × 10^{6}`**！",
        "直接用 `cin / cout` 不关同步，哪怕 `O(1)` 也会 **TLE**！",
        "最稳写法：直接上 **`scanf / printf`**（简洁零负担）。",
        "数组直接读进 **`st[i][0]`**，连 `a[]` 都能省掉！",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 64, 464, 1152, 156, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 488, 1096, 28, "复杂度 & 空间核算", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 92, 526, 1096, 72, "• 空间：`st[100005][20]` 约 `2 × 10^{6}` 个 `int` ≈ **`8 MB`**（远低于常见 128 MB / 512 MB 限制）。\n• 时间：预处理 `O(n log n) ≈ 1.7 × 10^{6}` + `m` 次查询 `O(m) = 2 × 10^{6}`，轻松秒过！", size=16.2, color=T.TEXT, line_spacing=1.55)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_p3865_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 1 代码", "洛谷 P3865：ST 表模板 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 562, P3865_CODE[:16],
        title="p3865_st.cpp (1/2)", hl_lines=[4, 12, 13, 14, 15, 16],
        size_px=13.8, line_h_px=22.4, head_h=28, pad_y=10,
    )
    add_code_box(
        s, 646, 148, 570, P3865_CODE[16:],
        title="p3865_st.cpp (2/2)", hl_lines=[5, 6, 7],
        size_px=13.8, line_h_px=24.0, head_h=28, pad_y=10, start_ln=17,
    )

    add_card(s, 646, 464, 570, 96, tone="sky", radius=14)
    add_text(s, 672, 478, 518, 68, "官方样例 `n = 8, m = 8`：`9 3 1 7 5 6 0 8`\n输出依次：`9, 9, 7, 7, 9, 8, 7, 9` （完全吻合）", size=15.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)

    add_callout(s, 64, 582, 1152, 64, "小贴士：如果原题存在负数也没关系！`st[i][0]` 直接读入真实元素值，无需初始化为 0！", tone="mint", size=16.8)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_p2880_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 思路", "洛谷 P2880：Balanced Lineup（双 ST 表求极差）")

    add_card(s, 64, 158, 560, 276, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 184, 504, 30, "题目描述（`n ≤ 5 × 10^{4}, q ≤ 1.8 × 10^{5}`）", size=19.2, color=T.TEXT, bold=True)
    add_bullets(s, 92, 232, 504, 182, [
        "给出 `n` 头奶牛排成一排的身高 `h[1..n]`。",
        "`q` 次询问，每次给定区间 `[l, r]`。",
        "求这个区间内**最高身高 - 最低身高**的差值！",
        "全程没有身高修改 → **典型静态 RMQ！**",
    ], size=16.5, bullet_color=T.TONES["violet"]["strong"], space_after=12)

    add_card(s, 656, 158, 560, 276, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 184, 504, 30, "思路：同时维护两张 ST 表！", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 232, 504, 182, [
        "`stMax[i][j]`：区间 `[i, i + 2^{j} - 1]` **最大值**。",
        "`stMin[i][j]`：区间 `[i, i + 2^{j} - 1]` **最小值**。",
        "预处理时**同一个二重循环**一起填两张表。",
        "查询时分别 `O(1)` 算出 `mx`、`mn`，输出 **`mx - mn`**！",
    ], size=16.5, bullet_color=T.PRIMARY, space_after=12)

    add_table(
        s, 64, 462, 1152, 168,
        headers=["样例序列 `h[1..6]`", "询问 `[l, r]`", "区间元素", "最大值 `mx`", "最小值 `mn`", "极差 `mx - mn`"],
        rows=[
            ["`[1, 7, 3, 4, 2, 5]`", "`[1, 5]`", "`1, 7, 3, 4, 2`", "7", "1", "**`6`**"],
            ["`[1, 7, 3, 4, 2, 5]`", "`[4, 6]`", "`4, 2, 5`", "5", "2", "**`3`**"],
            ["`[1, 7, 3, 4, 2, 5]`", "`[2, 2]`", "`7`", "7", "7", "**`0`**"],
        ],
        col_widths=[250, 150, 240, 160, 160, 192],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "mint"],
    )
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_p2880_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 例题 2 代码", "洛谷 P2880：Balanced Lineup 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 562, P2880_CODE[:19],
        title="p2880_lineup.cpp (1/2)", hl_lines=[4, 13, 14, 18, 19],
        size_px=13.6, line_h_px=20.0, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 646, 148, 570, P2880_CODE[19:],
        title="p2880_lineup.cpp (2/2)", hl_lines=[3, 4, 5, 6, 13, 14, 15, 16],
        size_px=13.6, line_h_px=20.0, head_h=28, pad_y=8, start_ln=20,
    )

    add_callout(s, 64, 594, 1152, 54, "双表模板一通百通！`n = 5 × 10^{4}` 只需第二维开 **`18`**（`2^{16} = 65536`） · 预处理 `O(n log n)` / 查询 **`O(1)`**", tone="mint", size=16.5)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "写 ST 表最容易翻车的 6 个细节")

    pitfalls = [
        ("1", "内外层循环写反", "写成外层 `i` 内层 `j` 会读到**还没算出来的右侧 `st[p][j-1]`**！必须先 `j` 后 `i`。", "pink"),
        ("2", "右端点漏掉 `- 1`", "预处理循环条件是 `i + (1 << j) - 1 <= n`；漏 `-1` 会少算贴着 `n` 的那一段！", "amber"),
        ("3", "右段起点漏 `+ 1`", "查询右段是 **`r - (1 << k) + 1`**，漏 `+1` 区间长度多 1 且 `r=n` 时越界。", "pink"),
        ("4", "对 `sum / xor` 硬上 ST", "重叠区间会把中间元素算两遍！只有 `max/min/gcd/&/|` 才能用 ST 表。", "violet"),
        ("5", "第二维数组开太小", "`n=10^{5}` 至少开 `18`，`n=10^{6}` 开 `21`；写 `st[Maxn + 5][20]` 可保 `n ≤ 10^{6}`。", "sky"),
        ("6", "移位优先级与快读", "`i + (1 << (j - 1))` **一定要加括号**！`m = 2×10^{6}` 务必用 `scanf` 或关同步。", "amber"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 本讲总结", "一页速查 ST 表四行核心模板 & 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "ST 表四行核心速查", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 160, [
        "**定义**：`st[i][j]` = `[i, i + 2^{j} - 1]` 最值。",
        "**边界**：`st[i][0] = a[i]`（`1 ≤ i ≤ n`）。",
        "**对数**：`lg[i] = lg[i >> 1] + 1`（`lg[1] = 0`）。",
        "**查询**：`k = lg[r - l + 1]`，合并左 `l` 与右 `r - 2^{k} + 1`。",
    ], size=16.5, space_after=10)
    add_code_box(
        s, 92, 412, 504,
        [
            "st[i][j] = max(st[i][j - 1],",
            "               st[i + (1 << (j - 1))][j - 1]);",
            "ans = max(st[l][k], st[r - (1 << k) + 1][k]);",
        ],
        title="st_cheatsheet.cpp", hl_lines=[3],
        size_px=13.8, line_h_px=24.0, head_h=26, pad_y=10, show_ln=False,
    )

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 15 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3865", "【模板】ST 表", "单表 max + 快读"],
            ["P2880", "Balanced Lineup", "双表 max - min 差值"],
            ["P1816", "忠诚", "静态区间最小值"],
            ["P2251", "质量检测", "定长滑动窗口 min"],
            ["P4155", "国旗计划（进阶）", "倍增跳点综合应用"],
        ],
        col_widths=[96, 198, 210],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲预告（第 16 讲）：**树状数组与线段树入门**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "掌握静态 `O(1)` RMQ 后，第 16 讲我们把数组“动起来”，解锁**动态修改 + 区间查询**！", tone="mint", size=17)
    add_footer(s, 17, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_binary_lifting,
        slide_04_lifting_family,
        slide_05_rmq_problem,
        slide_06_st_state,
        slide_07_st_build,
        slide_08_st_trace,
        slide_09_query_principle,
        slide_10_idempotence_and_lg,
        slide_11_query_trace,
        slide_12_p3865_intro,
        slide_13_p3865_code,
        slide_14_p2880_intro,
        slide_15_p2880_code,
        slide_16_pitfalls,
        slide_17_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
