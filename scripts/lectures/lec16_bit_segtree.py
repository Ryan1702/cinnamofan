"""生成第 16 讲 PPTX：树状数组与线段树入门（CinnamoFan 天空浅蓝白主题，22 页）."""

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

TOTAL = 22
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 16 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "16-树状数组与线段树入门.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# P3372 线段树模板 100% 逐行对齐 /Users/wuwei/Downloads/rush/模板/线段树.cpp
# =====================================================================
P3374_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 500000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, m;",
    "ll t[Maxn + 5];",
    "int lowbit(int x)",
    "{",
    "    return x & -x;",
    "}",
    "void add(int x, ll v)",
    "{",
    "    for (; x <= n; x += lowbit(x))",
    "        t[x] += v;",
    "}",
    "ll ask(int x)",
    "{",
    "    ll ret = 0;",
    "    for (; x > 0; x -= lowbit(x))",
    "        ret += t[x];",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll v;",
    "        cin >> v;",
    "        add(i, v);",
    "    }",
    "    while (m--)",
    "    {",
    "        int op, x, y;",
    "        cin >> op >> x >> y;",
    "        if (op == 1)",
    "            add(x, y);",
    "        else",
    "            cout << ask(y) - ask(x - 1) << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

P3372_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "struct node",
    "{",
    "    int l, r;",
    "    ll sum, tag;",
    "} t[Maxn << 2];",
    "void pushup(int u)",
    "{",
    "    t[u].sum = t[u << 1].sum + t[u << 1 | 1].sum;",
    "}",
    "void pushdown(int u)",
    "{",
    "    if (!t[u].tag)",
    "        return;",
    "    ll v = t[u].tag;",
    "    t[u << 1].sum += (t[u << 1].r - t[u << 1].l + 1) * v;",
    "    t[u << 1 | 1].sum += (t[u << 1 | 1].r - t[u << 1 | 1].l + 1) * v;",
    "    t[u << 1].tag += v;",
    "    t[u << 1 | 1].tag += v;",
    "    t[u].tag = 0;",
    "}",
    "void build(int u, int l, int r)",
    "{",
    "    t[u] = {l, r, a[l], 0};",
    "    if (l == r)",
    "        return;",
    "    int mid = (l + r) >> 1;",
    "    build(u << 1, l, mid);",
    "    build(u << 1 | 1, mid + 1, r);",
    "    pushup(u);",
    "}",
    "void update(int u, int L, int R, ll v)",
    "{",
    "    if (L <= t[u].l && t[u].r <= R)",
    "    {",
    "        t[u].sum += (t[u].r - t[u].l + 1) * v;",
    "        t[u].tag += v;",
    "        return;",
    "    }",
    "    pushdown(u);",
    "    int mid = (t[u].l + t[u].r) >> 1;",
    "    if (L <= mid)",
    "        update(u << 1, L, R, v);",
    "    if (R > mid)",
    "        update(u << 1 | 1, L, R, v);",
    "    pushup(u);",
    "}",
    "ll query(int u, int L, int R)",
    "{",
    "    if (L <= t[u].l && t[u].r <= R)",
    "    {",
    "        return t[u].sum;",
    "    }",
    "    pushdown(u);",
    "    int mid = (t[u].l + t[u].r) >> 1;",
    "    ll ret = 0;",
    "    if (L <= mid)",
    "        ret += query(u << 1, L, R);",
    "    if (R > mid)",
    "        ret += query(u << 1 | 1, L, R);",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    build(1, 1, n);",
    "    while (m--)",
    "    {",
    "        int op;",
    "        cin >> op;",
    "        if (op == 1)",
    "        {",
    "            int l, r;",
    "            ll v;",
    "            cin >> l >> r >> v;",
    "            update(1, l, r, v);",
    "        }",
    "        else",
    "        {",
    "            int l, r;",
    "            cin >> l >> r;",
    "            cout << query(1, l, r) << '\\n';",
    "        }",
    "    }",
    "    return 0;",
    "}",
]


def _draw_node(slide, cx, cy, w, h, top_txt, bot_txt=None, tone="white", border_w=1.8):
    tn = T.TONES[tone]
    add_rect(slide, cx - w / 2, cy - h / 2, w, h, fill=tn["fill"], border=tn["strong"] if tone != "white" else T.CARD_BORDER, border_w=border_w, radius=10)
    if bot_txt is not None:
        if "\n" in bot_txt:
            add_text(slide, cx - w / 2 + 4, cy - h / 2 + 5, w - 8, h * 0.34, top_txt, size=13.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            add_text(slide, cx - w / 2 + 4, cy - h / 2 + h * 0.39, w - 8, h * 0.54, bot_txt, size=13.4, color=T.TEXT_SUB, bold=(tone != "white"), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.18)
        else:
            add_text(slide, cx - w / 2 + 4, cy - h / 2 + 3, w - 8, h * 0.45, top_txt, size=13.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
            add_text(slide, cx - w / 2 + 4, cy - h / 2 + h * 0.48, w - 8, h * 0.44, bot_txt, size=13.4, color=T.TEXT_SUB, bold=(tone != "white"), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    else:
        add_text(slide, cx - w / 2 + 4, cy - h / 2 + 2, w - 8, h - 4, top_txt, size=14, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 16 讲", tone="sky", size=15)

    add_text(s, 72, 208, 650, 134, "树状数组与\n线段树入门", size=50, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Fenwick Tree (BIT) & Segment Tree", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "告别静态限制！用 **`O(log n)`** 同时搞定\n**动态修改**与**区间查询**两大难题！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 166, 38, "lowbit 与树状数组", tone="mint", size=14.5)
    add_chip(s, 252, 536, 152, 38, "线段树 5 函数", tone="sky", size=14.5)
    add_chip(s, 418, 536, 140, 38, "Lazy 懒标记", tone="violet", size=14.5)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：迷你线段树
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 164, 406, 28, "本讲核心结构预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 198, 406, 24, "线段树：把 `[1, 4]` 分治成二叉树维护", size=14.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 先连线再画节点
    add_line(s, 977, 268, 882, 336, color=T.PRIMARY_LIGHT, width_px=2.2)
    add_line(s, 977, 268, 1072, 336, color=T.PRIMARY_LIGHT, width_px=2.2)
    add_line(s, 882, 336, 832, 408, color=T.CARD_BORDER, width_px=2.0)
    add_line(s, 882, 336, 932, 408, color=T.CARD_BORDER, width_px=2.0)
    add_line(s, 1072, 336, 1022, 408, color=T.CARD_BORDER, width_px=2.0)
    add_line(s, 1072, 336, 1122, 408, color=T.CARD_BORDER, width_px=2.0)

    _draw_node(s, 977, 266, 136, 52, "u=1 [1,4]", "sum = 12", tone="sky")
    _draw_node(s, 882, 336, 122, 50, "u=2 [1,2]", "sum = 6", tone="mint")
    _draw_node(s, 1072, 336, 122, 50, "u=3 [3,4]", "sum = 6", tone="violet")
    for cx, lb, val in ((832, "[1]", "1"), (932, "[2]", "5"), (1022, "[3]", "4"), (1122, "[4]", "2")):
        _draw_node(s, cx, 408, 72, 48, lb, val, tone="white")

    add_rect(s, 782, 456, 390, 42, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=10)
    add_text(s, 792, 456, 370, 42, "单点改 / 区间改 / 区间查 全程 **`O(log n)`**", size=14.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 784, 514, 386, 38, "配套：洛谷 P3374 树状数组 1 & P3372 线段树 1", tone="amber", size=13.6)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能彻底掌握的两大区间神器")

    cards = [
        ("01", "`lowbit` 与树状数组", "看懂 `x & -x` 的二进制魔法，画通 `t[]`\n管辖区间图，10 行写出 `add` 与 `ask`。", "mint", 64, 158),
        ("02", "树状数组差分扩展", "结合第 7 讲差分思想，让树状数组\n轻松支持**区间加 + 单点查询**。", "sky", 656, 158),
        ("03", "线段树 5 大核心函数", "`struct node` + `pushup` / `pushdown` /\n`build` / `update` / `query` 全景拆解。", "violet", 64, 348),
        ("04", "Lazy 懒标记与两道模板题", "吃透“先记账、需要再下传”的精髓，\nAC 洛谷 P3374 与 P3372！", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "演进主线：第 7 讲（静态求和） → 第 15 讲（静态最值） → **第 16 讲（动态修改 + 区间查询）**！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_evolution(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 为什么升级", "静态数据结构够用了吗？一张表看清所有工具")

    add_table(
        s, 64, 162, 1152, 356,
        headers=["数据结构", "单点修改", "区间修改", "区间求和", "区间最值", "代表场景"],
        rows=[
            ["暴力数组", "`O(1)`", "`O(n)`", "`O(n)`", "`O(n)`", "`n ≤ 5000`"],
            ["前缀和（第 7 讲）", "退化 `O(n)`", "退化 `O(n)`", "**`O(1)`**", "不行", "纯静态求和"],
            ["差分（第 7 讲）", "`O(1)`", "**`O(1)`**", "退化 `O(n)`", "不行", "先改完再统一查"],
            ["ST 表（第 15 讲）", "不行", "不行", "不行", "**`O(1)`**", "纯静态 RMQ"],
            ["**树状数组 BIT**", "**`O(log n)`**", "差分可做", "**`O(log n)`**", "受限", "**代码极短、常数极小**"],
            ["**线段树 SegTree**", "**`O(log n)`**", "**`O(log n)`**", "**`O(log n)`**", "**`O(log n)`**", "**动态区间全能王！**"],
        ],
        col_widths=[236, 152, 152, 152, 152, 308],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "mint", "sky"],
    )

    add_callout(s, 64, 548, 1152, 78, "只要题目出现**“一边改、一边查”**（在线动态维护），前缀和、差分、ST 表全部哑火！\n这时候就轮到本讲两位主角登场：**树状数组（BIT）** 和 **线段树（Segment Tree）**！", tone="amber", size=17.5)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_lowbit(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 树状数组基石", "什么是 `lowbit(x)`？—— 提取最低位的那个 `1`！")

    add_card(s, 64, 158, 560, 444, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 184, 504, 30, "补码魔法：为什么 **`x & -x`** 刚好是最低位的 `1`？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 92, 228, 504,
        [
            "int lowbit(int x)",
            "{",
            "    return x & -x;",
            "}",
        ],
        title="lowbit.cpp", hl_lines=[3],
        size_px=15.5, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_rect(s, 92, 384, 504, 190, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=12)
    add_text(s, 112, 398, 464, 162, "以 **`x = 12`** 为例（8 位二进制）：\n• `x  = 0000 1100`（最低的 `1` 在 `4` 的位置）\n• `~x = 1111 0011`（按位取反）\n• `-x = 1111 0100`（再加 `1`，进位刚好停在原最低 `1`！）\n• **`x & -x = 0000 0100 = 4`** （精准提取！）", size=15.2, color=T.TEXT, line_spacing=1.55)

    add_card(s, 656, 158, 560, 444, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 184, 504, 30, "`1 ~ 8` 每个位置对应的 `lowbit` 与管辖范围", size=19, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 230, 504, 304,
        headers=["`x`", "二进制", "`lowbit(x)`", "`t[x]` 管辖区间"],
        rows=[
            ["1", "`0001`", "1", "`[1, 1]`"],
            ["2", "`0010`", "2", "`[1, 2]`"],
            ["3", "`0011`", "1", "`[3, 3]`"],
            ["4", "`0100`", "4", "`[1, 4]`"],
            ["5", "`0101`", "1", "`[5, 5]`"],
            ["6", "`0110`", "2", "`[5, 6]`"],
            ["7", "`0111`", "1", "`[7, 7]`"],
            ["8", "`1000`", "**8**", "**`[1, 8]`**"],
        ],
        col_widths=[74, 120, 120, 190],
        header_size=14.8, cell_size=14.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", None, "mint", None, "sky", None, "violet"],
    )
    add_text(s, 684, 548, 504, 34, "规律：**`t[x]` 管辖 `[x - lowbit(x) + 1, x]`**，长度正是 `lowbit(x)`！", size=14.6, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_bit_diagram(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 管辖区间图", "一张图看懂树状数组 `t[1..8]` 到底是怎么叠起来的！")

    add_card(s, 64, 154, 1152, 412, tone="white", radius=16)

    cw = 112
    gap = 12
    sx = 152  # 8 * 112 + 7 * 12 = 980, center inside 64..1216 -> 64 + (1152-980)/2 = 150

    # 先画背景竖向虚线网格
    for i in range(8):
        cx = sx + i * (cw + gap) + cw / 2
        add_line(s, cx, 184, cx, 492, color="#E2ECF8", width_px=1.2, dash=True)

    # 层级标签
    for lbl, y, col in (
        ("长 8", 204, T.TONES["violet"]["text"]),
        ("长 4", 274, T.TONES["mint"]["text"]),
        ("长 2", 344, T.TONES["sky"]["text"]),
        ("长 1", 414, T.TONES["slate"]["text"]),
        ("原数组", 488, T.TEXT_MUTED),
    ):
        add_text(s, 72, y, 70, 36, lbl, size=14, color=col, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

    # 第 4 层: t[8] [1..8]
    w8 = 8 * cw + 7 * gap
    add_rect(s, sx, 204, w8, 42, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, sx, 204, w8, 42, "t[8]  =  a[1..8]  (lowbit(8) = 8)", size=15.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 第 3 层: t[4] [1..4]
    w4 = 4 * cw + 3 * gap
    add_rect(s, sx, 274, w4, 42, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=10)
    add_text(s, sx, 274, w4, 42, "t[4] = a[1..4] (lowbit=4)", size=15, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 第 2 层: t[2], t[6]
    w2 = 2 * cw + gap
    for st_i, lb in ((0, "t[2] = a[1..2]"), (4, "t[6] = a[5..6]")):
        x = sx + st_i * (cw + gap)
        add_rect(s, x, 344, w2, 42, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=10)
        add_text(s, x, 344, w2, 42, lb, size=14.8, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 第 1 层: t[1], t[3], t[5], t[7]
    for st_i in (0, 2, 4, 6):
        x = sx + st_i * (cw + gap)
        add_rect(s, x, 414, cw, 40, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.6, radius=9)
        add_text(s, x, 414, cw, 40, f"t[{st_i+1}]", size=14.8, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 最底层原数组 a[1..8]
    for i in range(8):
        x = sx + i * (cw + gap)
        add_rect(s, x, 488, cw, 40, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=9)
        add_text(s, x, 488, cw, 40, f"a[{i+1}]", size=14.8, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(s, 64, 584, 1152, 64, "看出来了吗？比如查 **`ask(7)`**：从 `7` 往左依次跳 **`t[7] → t[6] → t[4]`**（`a[7] + a[5..6] + a[1..4]`），刚好不重不漏拼满 `[1, 7]`！", tone="mint", size=16.5)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_bit_add_ask(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 树状数组两大操作", "只需 8 行代码：单点加 `add(x, v)` 与前缀和 `ask(x)`")

    # 左卡：add
    add_card(s, 64, 158, 560, 398, tone="white", radius=16, accent_top=T.TONES["sky"]["strong"])
    add_text(s, 92, 184, 504, 30, "单点修改 `add(x, v)`：往右上找所有管辖 `x` 的祖先", size=18.2, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 228, 504,
        [
            "void add(int x, ll v)",
            "{",
            "    for (; x <= n; x += lowbit(x))",
            "        t[x] += v;",
            "}",
        ],
        title="bit_add.cpp", hl_lines=[3, 4],
        size_px=15.0, line_h_px=22.0, head_h=28, pad_y=10, show_ln=False,
    )
    add_rect(s, 92, 398, 504, 136, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 110, 408, 468, 116, "手推 `add(3, +5)`（`n = 8`）：\n• `x = 3`：`t[3] += 5`，跳到 `3 + 1 = 4`\n• `x = 4`：`t[4] += 5`，跳到 `4 + 4 = 8`\n• `x = 8`：`t[8] += 5`，跳到 `16 > 8` 结束！", size=14.8, color=T.PRIMARY_DARK, bold=True, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE)

    # 右卡：ask
    add_card(s, 656, 158, 560, 398, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "前缀求和 `ask(x)`：往左上拼出 `[1, x]` 全部区间", size=18.2, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 228, 504,
        [
            "ll ask(int x)",
            "{",
            "    ll ret = 0;",
            "    for (; x > 0; x -= lowbit(x))",
            "        ret += t[x];",
            "    return ret;",
            "}",
        ],
        title="bit_ask.cpp", hl_lines=[4, 5],
        size_px=14.8, line_h_px=21.0, head_h=28, pad_y=9, show_ln=False,
    )
    add_rect(s, 684, 434, 504, 100, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], radius=12)
    add_text(s, 702, 444, 468, 80, "手推 `ask(7)`：\n• `t[7] (7→6) + t[6] (6→4) + t[4] (4→0)`\n刚好覆盖 `a[7] + a[5..6] + a[1..4]`！", size=14.8, color=T.TONES["mint"]["text"], bold=True, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 582, 1152, 62, "求任意区间 `[l, r]` 的和：直接 **`ask(r) - ask(l - 1)`**！单次修改、查询均严格 **`O(log n)`**！", tone="violet", size=17.5)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_bit_diff(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 树状数组差分扩展", "不会写线段树，也能用 BIT 做“区间加 + 单点查”！")

    add_card(s, 64, 158, 1152, 168, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 178, 1096, 26, "联动第 7 讲**差分思想**：用树状数组维护**差分数组 `d[i] = a[i] - a[i - 1]`**！", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 232, ["0", "+3", "0", "0", "0", "-3", "0"],
        cell_w=108, cell_h=44, gap=14,
        indices=["d[1]", "d[2]=l", "d[3]", "d[4]", "d[5]=r", "d[6]=r+1", "d[7]"],
        tones=["slate", "mint", "sky", "sky", "sky", "pink", "slate"], size=18,
        center_in=(64, 1152),
    )
    add_text(s, 92, 288, 1096, 26, "想给 `[2, 5]` 整体加 `+3`？只改两个端点：`add(2, +3)` 和 `add(6, -3)`！", size=15.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_code_box(
        s, 64, 354, 620,
        [
            "// 区间 [l, r] 整体加 v (洛谷 P3368 核心)",
            "add(l, v);",
            "add(r + 1, -v);",
            "// 单点查询 a[x]: 差分数组的前缀和!",
            "ll val = ask(x);",
        ],
        title="bit_diff.cpp", hl_lines=[2, 3, 5],
        size_px=15.0, line_h_px=28.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 712, 354, 504, 212, tone="sky", radius=16)
    add_text(s, 740, 380, 448, 30, "建树技巧：读入 `a[i]` 怎么初始化？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 740, 426, 448, 124, [
        "记上一个数 `last = 0`，每次读入 `x`：",
        "直接 **`add(i, x - last); last = x;`**！",
        "区间加 / 单点查都只要 **`O(log n)`**，代码短到飞起！",
    ], size=16, space_after=12)

    add_callout(s, 64, 588, 1152, 56, "如果题目要求**“区间加 + 区间查”**呢？虽然双 BIT 也能凑，但**线段树**更直观、更通用！", tone="mint", size=16.8)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p3374_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 思路", "洛谷 P3374：【模板】树状数组 1")

    add_card(s, 64, 158, 560, 276, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 184, 504, 30, "题目要求（`n, m ≤ 5 × 10^{5}`）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 232, 504, 182, [
        "初始给出长度为 `n` 的整数序列 `a[1..n]`。",
        "**操作 1**：`1 x k` —— 将第 `x` 个数加上 `k`。",
        "**操作 2**：`2 x y` —— 输出区间 `[x, y]` 内所有数的和。",
        "典型**动态单点加 + 区间求和**！",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 158, 560, 276, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 184, 504, 30, "写前 3 个必查细节！", size=20, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 182, [
        "数据范围 `5 × 10^{5}` → **加 `ios::sync_with_stdio(false); cin.tie(0);`**！",
        "区间和可能爆 `int` → **`t[]` 和返回值全开 `ll`！**",
        "下标必须从 **`1`** 开始（传入 `x = 0` 会让 `lowbit(0) = 0` **死循环**！）。",
    ], size=16.5, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_table(
        s, 64, 464, 1152, 162,
        headers=["操作步骤", "当前序列（初始 `[1, 5, 4, 2, 3]`）", "调用", "输出"],
        rows=[
            ["`1 1 3`", "`[4, 5, 4, 2, 3]`", "`add(1, 3)`", "—"],
            ["`2 2 5`", "`[4, 5, 4, 2, 3]`", "`ask(5) - ask(1)`", "**`14`**"],
            ["`1 3 -1` · `1 4 2` · `2 1 4`", "`[4, 5, 3, 4, 3]`", "`ask(4) - ask(0)`", "**`16`**"],
        ],
        col_widths=[290, 390, 290, 182],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "mint"],
    )
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_p3374_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 1 代码", "洛谷 P3374：【模板】树状数组 1 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 562, P3374_CODE[:22],
        title="p3374_bit.cpp (1/2)", hl_lines=[7, 9, 13, 14, 19, 20],
        size_px=13.6, line_h_px=18.8, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 646, 148, 570, P3374_CODE[22:],
        title="p3374_bit.cpp (2/2)", hl_lines=[3, 4, 10, 17, 19],
        size_px=13.6, line_h_px=18.8, head_h=28, pad_y=8, start_ln=23,
    )

    add_callout(s, 64, 608, 1152, 48, "总时间 **`O((n + m) log n)`** · 仅开 1 个数组 `t[Maxn + 5]`，内存极省 · 样例输出 **`14`**、**`16`** （完全吻合）", tone="mint", size=16)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_why_segtree(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 从 BIT 走向线段树", "树状数组这么短，为什么我们还要学线段树？")

    add_card(s, 64, 166, 560, 326, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 194, 504, 30, "树状数组的短板", size=20.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 92, 246, 504, 212, [
        "区间查询依赖 **`ask(r) - ask(l - 1)`**，本质上只擅长“有逆运算”的求和 / 异或！",
        "遇到**动态区间最大值 / 最小值**，没法做减法！",
        "遇到**区间赋值、区间乘 + 区间加、最大子段和合并**，BIT 直接投降！",
    ], size=16.8, bullet_color=T.TONES["amber"]["strong"], space_after=16)

    add_card(s, 656, 166, 560, 326, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 194, 504, 30, "线段树的降维打击", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 246, 504, 212, [
        "直接用一棵**分治二叉树**显式保存每个子区间！",
        "只要能把左、右子区间的信息**合并**起来（`pushup`），",
        "不管求和、最值、GCD、区间乘加还是涂色，**全部 `O(log n)` 拿下！**",
    ], size=16.8, bullet_color=T.PRIMARY, space_after=16)

    add_callout(s, 64, 526, 1152, 92, "学习策略：**树状数组当“快刀”，线段树当“万能瑞士军刀”！**\n下面我们严格按经典模板（**`pushup / pushdown / build / update / query`**）逐一拆透！", tone="sky", size=17.8)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_segtree_struct(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 线段树长什么样", "以 `a = [1, 5, 4, 2, 3]` 为例：堆式编号与 **`4n`** 空间")

    add_card(s, 64, 152, 1152, 386, tone="white", radius=16)

    # 坐标设计：4 层 (y = 204, 294, 384, 474)
    # 1: [1,5] sum=15
    #   2: [1,3] sum=10            3: [4,5] sum=5
    #     4:[1,2]=6   5:[3,3]=4      6:[4,4]=2   7:[5,5]=3
    #       8:[1]=1 9:[2]=5
    pos = {
        1: (640, 206, "u=1  [1, 5]", "sum = 15", "sky", 146),
        2: (400, 298, "u=2  [1, 3]", "sum = 10", "mint", 136),
        3: (890, 298, "u=3  [4, 5]", "sum = 5", "mint", 136),
        4: (265, 390, "u=4  [1, 2]", "sum = 6", "violet", 132),
        5: (525, 390, "u=5  [3, 3]", "a[3] = 4", "amber", 124),
        6: (785, 390, "u=6  [4, 4]", "a[4] = 2", "amber", 124),
        7: (1000, 390, "u=7  [5, 5]", "a[5] = 3", "amber", 124),
        8: (185, 480, "u=8 [1]", "a[1]=1", "white", 112),
        9: (345, 480, "u=9 [2]", "a[2]=5", "white", 112),
    }
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7), (4, 8), (4, 9)]
    # 先画边
    for p, c in edges:
        add_line(s, pos[p][0], pos[p][1], pos[c][0], pos[c][1], color=T.PRIMARY_LIGHT, width_px=2.2)
    # 再画点
    for u, (cx, cy, top_t, bot_t, tone, w) in pos.items():
        _draw_node(s, cx, cy, w, 50, top_t, bot_t, tone=tone)

    # 右上编号公式提示
    add_rect(s, 842, 174, 342, 68, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=10)
    add_text(s, 856, 180, 314, 56, "左儿子：**`u << 1`**（即 `2u`）\n右儿子：**`u << 1 | 1`**（即 `2u + 1`）", size=14.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45)

    add_callout(s, 64, 558, 1152, 74, "为什么数组必须开 **`t[Maxn << 2]`（`4n` 倍）**？\n因为 `n` 不一定是 2 的幂（如图中 `n = 5` 最大编号已到 **`9`**！），严格证明最坏编号不超过 **`4n`**（开 `2n` 必 RE）！", tone="pink", size=16.8)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_node_pushup_build(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 核心函数 1–2", "结构体定义、`pushup` 上传汇总与 `build` 建树")

    add_code_box(
        s, 64, 152, 616,
        [
            "struct node",
            "{",
            "    int l, r;",
            "    ll sum, tag;",
            "} t[Maxn << 2];",
            "void pushup(int u)",
            "{",
            "    t[u].sum = t[u << 1].sum + t[u << 1 | 1].sum;",
            "}",
            "void build(int u, int l, int r)",
            "{",
            "    t[u] = {l, r, a[l], 0};",
            "    if (l == r)",
            "        return;",
            "    int mid = (l + r) >> 1;",
            "    build(u << 1, l, mid);",
            "    build(u << 1 | 1, mid + 1, r);",
            "    pushup(u);",
            "}",
        ],
        title="segtree_build.cpp", hl_lines=[4, 8, 12, 18],
        size_px=13.8, line_h_px=21.2, head_h=28, pad_y=10, show_ln=False,
    )

    add_card(s, 706, 152, 510, 456, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 734, 180, 454, 30, "这套模板的 3 个神仙设计", size=20, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 734, 232, 454, 344, [
        "**`l, r` 直接存在节点里**：以后调用 `update / query` 时不用每次传 `l, r`，少写 2 个参数、少犯 10 个错！",
        "**`t[u] = {l, r, a[l], 0};`**：一行把区间范围、叶子初值、懒标记清零全做好！非叶子节点的 `sum` 会在回溯 **`pushup(u)`** 时被正确覆盖。",
        "**`pushup(u)` 只干一件事**：用左右儿子信息汇总父亲；以后改写“区间最大值”，只改这一行！",
    ], size=16.5, space_after=18)

    add_callout(s, 64, 616, 1152, 42, "建树时间复杂度：每个节点只访问一次 → **`O(n)`**！（注意：**不是** `O(n log n)`）", tone="mint", size=15.8)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_query_principle(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 核心函数 3：`query`", "区间查询 `query(u, L, R)`：完全覆盖就停，横跨就劈两半")

    add_card(s, 64, 152, 560, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 28, "演示：查询 **`[L, R] = [2, 4]`** 在树上怎么走", size=18, color=T.TONES["mint"]["text"], bold=True)

    # 迷你树图
    qpos = {
        1: (344, 240, "u=1 [1,5]", "横跨→拆", "amber", 122),
        2: (224, 330, "u=2 [1,3]", "横跨→拆", "amber", 122),
        3: (474, 330, "u=3 [4,5]", "横跨→拆", "amber", 122),
        4: (146, 420, "[1,2]", "拆", "white", 86),
        5: (286, 420, "[3,3]=4", "命中!", "mint", 94),
        6: (424, 420, "[4,4]=2", "命中!", "mint", 94),
        7: (542, 420, "[5,5]", "跳过", "slate", 82),
        9: (196, 502, "[2,2]=5", "命中!", "mint", 94),
    }
    for p, c in ((1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7), (4, 9)):
        add_line(s, qpos[p][0], qpos[p][1], qpos[c][0], qpos[c][1], color=T.CARD_BORDER, width_px=2.0)
    for u, (cx, cy, t1, t2, tone, w) in qpos.items():
        _draw_node(s, cx, cy, w, 46, t1, t2, tone=tone)
    add_text(s, 92, 530, 504, 24, "合计返回：`5 + 4 + 2 = 11`！（每层最多访问 4 个节点）", size=14.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_code_box(
        s, 650, 152, 566,
        [
            "ll query(int u, int L, int R)",
            "{",
            "    if (L <= t[u].l && t[u].r <= R)",
            "    {",
            "        return t[u].sum;",
            "    }",
            "    pushdown(u);",
            "    int mid = (t[u].l + t[u].r) >> 1;",
            "    ll ret = 0;",
            "    if (L <= mid)",
            "        ret += query(u << 1, L, R);",
            "    if (R > mid)",
            "        ret += query(u << 1 | 1, L, R);",
            "    return ret;",
            "}",
        ],
        title="segtree_query.cpp", hl_lines=[3, 5, 7, 10, 12],
        size_px=13.8, line_h_px=22.4, head_h=28, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 580, 1152, 64, "记住黄金顺序：① **完全包含**直接返回  ② **`pushdown(u)`** 下传旧账  ③ 按 `mid` 左右递归相加！（单次 **`O(log n)`**）", tone="sky", size=16.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_lazy_concept(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · Lazy 懒标记", "区间加如果一路改到叶子就废了 —— 学会“打欠条”！")

    add_card(s, 64, 162, 560, 290, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 92, 190, 504, 30, "没有懒标记：每次区间加都改到底", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 92, 240, 504, 190, [
        "比如执行 `update(1, 1, 100000, +5)`。",
        "要把整棵树 `10^{5}` 个叶子全部改一遍！",
        "单次退化成 **`O(n)`**，`m` 次询问 **`O(nm)` 必超时！**",
    ], size=16.8, bullet_color=T.TONES["pink"]["strong"], space_after=14)

    add_card(s, 656, 162, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 190, 504, 30, "有 `tag` 懒标记：先记账，用到再下传！", size=20, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 684, 240, 504, 190, [
        "节点 `u` 若被 `[L, R]` **完全覆盖**，**立刻收手！**",
        "① 把自己的 `sum` 一次加够：**`+ (r - l + 1) × v`**。",
        "② 在自己的 **`tag`** 贴张欠条：**`tag += v`**，表示“欠下面儿子每人 `+v`，下次路过再发！”",
    ], size=16.8, bullet_color=T.TONES["mint"]["strong"], space_after=14)

    add_callout(s, 64, 488, 1152, 134, "生活神比喻：老板要给某部门全体每人发 100 元奖金。\n**懒老板**不会挨个敲门发钱，而是只更新“部门总工资表”，再在部门经理门口贴条 **`每人欠 100 元`**。\n只有以后有人真要查具体某位员工工资时，经理才撕下纸条把钱发到下级小组手里 —— **这就是 `pushdown`！**", tone="amber", size=17.2)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_pushdown(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 核心函数 4：`pushdown`", "下传欠条 3 步走：算左儿子、算右儿子、自己清零！")

    # 左：可视化 3 步
    add_card(s, 64, 152, 560, 424, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 178, 504, 28, "图示：父节点 `u` 带着欠条 `tag = +3` 下传", size=18, color=T.TONES["violet"]["text"], bold=True)

    # 先画向下箭头
    add_arrow(s, 344, 276, 206, 366, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_arrow(s, 344, 276, 482, 366, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_chip(s, 204, 306, 76, 24, "+3", tone="amber", size=13.5)
    add_chip(s, 412, 306, 76, 24, "+3", tone="amber", size=13.5)

    _draw_node(s, 344, 248, 244, 58, "u [1, 4]  sum = 24", "tag = +3  →  清零为 0!", tone="violet")
    _draw_node(s, 206, 406, 224, 76, "左 u<<1 [1, 2]", "sum += 2 × 3\ntag += 3", tone="sky")
    _draw_node(s, 482, 406, 224, 76, "右 u<<1|1 [3, 4]", "sum += 2 × 3\ntag += 3", tone="mint")

    add_rect(s, 92, 464, 504, 96, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["border"], radius=12)
    add_text(s, 108, 472, 472, 80, "注意两处致命细节：\n• 子节点 `tag` 必须写 **`+= v`**（不能 `=`，否则覆盖旧欠条！）\n• 父节点 `t[u].tag = 0` 必须清零（否则下次重复发钱！）", size=14.6, color=T.TONES["pink"]["text"], bold=True, line_spacing=1.42, valign=MSO_ANCHOR.MIDDLE)

    # 右：严格对齐模板的代码
    add_code_box(
        s, 648, 152, 568,
        [
            "void pushdown(int u)",
            "{",
            "    if (!t[u].tag)",
            "        return;",
            "    ll v = t[u].tag;",
            "    int ls = u << 1, rs = u << 1 | 1;",
            "    t[ls].sum += (t[ls].r - t[ls].l + 1) * v;",
            "    t[rs].sum += (t[rs].r - t[rs].l + 1) * v;",
            "    t[ls].tag += v;",
            "    t[rs].tag += v;",
            "    t[u].tag = 0;",
            "}",
        ],
        title="segtree_pushdown_demo.cpp", hl_lines=[3, 7, 8, 9, 10, 11],
        size_px=13.8, line_h_px=25.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_callout(s, 64, 594, 1152, 54, "小提示：完整代码页（第 18 页）直接保留模板原汁原味的 `t[u << 1]` / `t[u << 1 | 1]` 写法，零多余变量！", tone="sky", size=16)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_update_flow(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 核心函数 5：`update`", "区间修改 `update(u, L, R, v)`：完整流程演示")

    add_card(s, 64, 152, 560, 420, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 178, 504, 28, "演示：执行 **`update(1, 2, 4, +2)`**（给 `[2, 4]` 加 2）", size=17.8, color=T.PRIMARY_DARK, bold=True)

    upos = {
        1: (344, 240, "u=1 [1,5]", "回溯 pushup", "amber", 122),
        2: (224, 332, "u=2 [1,3]", "回溯 pushup", "amber", 122),
        3: (474, 332, "u=3 [4,5]", "回溯 pushup", "amber", 122),
        4: (146, 424, "[1,2]", "pushup", "amber", 86),
        5: (286, 424, "[3,3] +2", "tag=+2", "mint", 94),
        6: (424, 424, "[4,4] +2", "tag=+2", "mint", 94),
        7: (542, 424, "[5,5]", "不动", "slate", 82),
        9: (196, 508, "[2,2] +2", "tag=+2", "mint", 94),
    }
    for p, c in ((1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7), (4, 9)):
        add_line(s, upos[p][0], upos[p][1], upos[c][0], upos[c][1], color=T.CARD_BORDER, width_px=2.0)
    for u, (cx, cy, t1, t2, tone, w) in upos.items():
        _draw_node(s, cx, cy, w, 46, t1, t2, tone=tone)
    add_text(s, 92, 536, 504, 22, "绿色节点**直接打标返回**；橙色祖先**递归完后 `pushup`**！", size=14.2, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_code_box(
        s, 650, 152, 566,
        [
            "void update(int u, int L, int R, ll v)",
            "{",
            "    if (L <= t[u].l && t[u].r <= R)",
            "    {",
            "        t[u].sum += (t[u].r - t[u].l + 1) * v;",
            "        t[u].tag += v;",
            "        return;",
            "    }",
            "    pushdown(u);",
            "    int mid = (t[u].l + t[u].r) >> 1;",
            "    if (L <= mid)",
            "        update(u << 1, L, R, v);",
            "    if (R > mid)",
            "        update(u << 1 | 1, L, R, v);",
            "    pushup(u);",
            "}",
        ],
        title="segtree_update.cpp", hl_lines=[3, 5, 6, 9, 15],
        size_px=13.8, line_h_px=21.2, head_h=28, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 588, 1152, 56, "对比记忆：`update` 和 `query` 结构几乎一模一样！只多了两步：命中时**打 `tag`**、末尾**`pushup(u)`**！", tone="mint", size=16.8)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_p3372_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 例题 2 思路", "洛谷 P3372：【模板】线段树 1")

    add_card(s, 64, 158, 560, 268, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "题目描述（`n, m ≤ 10^{5}`）", size=20, color=T.TEXT, bold=True)
    add_bullets(s, 92, 232, 504, 174, [
        "初始给出长度为 `n` 的序列 `a[1..n]`。",
        "**操作 1**：`1 x y k` —— 将 `[x, y]` 每个数加上 `k`。",
        "**操作 2**：`2 x y` —— 输出 `[x, y]` 所有数的和。",
        "标准**区间加 + 区间求和**线段树模板！",
    ], size=16.5, space_after=12)

    add_card(s, 656, 158, 560, 268, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 184, 504, 30, "两个防 WA / 防 TLE 提醒", size=20, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 174, [
        "总和远超 `int` 上限 → **`a[], sum, tag, v, ret` 全开 `ll`！**",
        "若时限卡得紧，可在 `main()` 开头补两行：",
        "`ios::sync_with_stdio(false); cin.tie(0);`",
        "下两页代码严格对齐你的 **`线段树.cpp`** 模板！",
    ], size=16.2, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_table(
        s, 64, 456, 1152, 172,
        headers=["官方样例操作（初始 `[1, 5, 4, 2, 3]`）", "操作后序列", "输出"],
        rows=[
            ["`2 2 4`（查 `[2, 4]`）", "`[1, 5, 4, 2, 3]`", "**`11`**"],
            ["`1 2 3 2` → `2 3 4`（`[2,3]+2`，查 `[3,4]`）", "`[1, 7, 6, 2, 3]`", "**`8`**"],
            ["`1 1 5 1` → `2 1 4`（全加 1，查 `[1,4]`）", "`[2, 8, 7, 3, 4]`", "**`20`**"],
        ],
        col_widths=[490, 440, 222],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "mint"],
    )
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_p3372_code1(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 例题 2 代码 (1/2)", "洛谷 P3372：线段树.cpp 完整代码（第 1–50 行）")

    # 左 panel 更宽（664px），完美容纳 67 字符的 pushdown 行而不换行
    add_code_box(
        s, 64, 146, 668, P3372_CODE[:25],
        title="线段树.cpp (lines 1-25)", hl_lines=[6, 9, 10, 13, 20, 21, 24],
        size_px=13.5, line_h_px=17.4, head_h=26, pad_y=8, start_ln=1,
    )
    add_code_box(
        s, 752, 146, 464, P3372_CODE[25:50],
        title="线段树.cpp (lines 26-50)", hl_lines=[3, 9, 15, 16, 19, 25],
        size_px=13.5, line_h_px=17.4, head_h=26, pad_y=8, start_ln=26,
    )

    add_callout(s, 64, 632, 1152, 32, "第 1–50 行：`node` 结构体 · `pushup` 上传 · `pushdown` 下传 · `build` 建树 · `update` 区间加", tone="sky", size=14.8)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_p3372_code2(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 例题 2 代码 (2/2)", "洛谷 P3372：线段树.cpp 完整代码（第 51–93 行）")

    add_code_box(
        s, 64, 146, 566, P3372_CODE[50:66],
        title="线段树.cpp (lines 51-66)", hl_lines=[4, 6, 8, 12, 14],
        size_px=13.6, line_h_px=19.8, head_h=26, pad_y=8, start_ln=51,
    )
    add_card(s, 64, 514, 566, 134, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 530, 510, 26, "复杂度 & 官方样例核对", size=17.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 92, 564, 510, 68, "• 建树 `O(n)`  |  单次 `update / query` **`O(log n)`**\n• 空间：`t[Maxn << 2]` 约 **`4 × 10^{5}`** 个节点\n• 样例输出：**`11`、`8`、`20`** （完全吻合）", size=14.8, color=T.TEXT, line_spacing=1.45)

    add_code_box(
        s, 650, 146, 566, P3372_CODE[66:],
        title="线段树.cpp (lines 67-93)", hl_lines=[7, 17, 23],
        size_px=13.6, line_h_px=16.8, head_h=26, pad_y=8, start_ln=67,
    )

    add_footer(s, 19, TOTAL, LABEL)


def slide_20_bit_vs_segtree(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 终极对比", "树状数组 vs 线段树：考场上到底该选哪一个？")

    add_table(
        s, 64, 162, 1152, 344,
        headers=["对比维度", "树状数组（Fenwick Tree / BIT）", "线段树（Segment Tree）"],
        rows=[
            ["核心代码行数", "**~15 行**（极简好写零手误）", "~65 行（结构规范固定）"],
            ["空间开销", "**`1n`**（只开 `t[Maxn + 5]`）", "`4n`（开 `struct t[Maxn << 2]`）"],
            ["时间常数", "**极小**（纯循环 + 位运算）", "稍大（递归函数调用）"],
            ["单点改 + 区间和", "**首选！**又快又短", "杀鸡用牛刀"],
            ["区间加 + 区间和", "双 BIT 也能写但绕弯", "**首选！**逻辑直白"],
            ["动态区间最值 / 乘加 / 合并", "基本不行或极难写", "**唯一正解！**全能王者"],
        ],
        col_widths=[250, 451, 451],
        header_size=16, cell_size=15.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "mint", "mint", None, "sky", "sky"],
    )

    add_callout(s, 64, 540, 1152, 86, "考场黄金法则：**“能用前缀和不用 BIT，能用 BIT 不用线段树；一旦碰到区间最值/复杂懒标记，果断上 `线段树.cpp`！”**", tone="amber", size=17.5)
    add_footer(s, 20, TOTAL, LABEL)


def slide_21_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 避坑清单", "树状数组与线段树最常见的 6 个致命 Bug")

    pitfalls = [
        ("1", "线段树只开 `2n` 空间", "非 2 的幂时节点编号可达 `4n`，必须写 **`t[Maxn << 2]`**，否则 RE！", "pink"),
        ("2", "`pushdown` 的 `tag` 写成 `=`", "会覆盖子节点还没下传的旧标记！务必写 **`t[...].tag += v;`**。", "pink"),
        ("3", "下传后忘清零 `t[u].tag = 0`", "下次再递归下来会把同一笔账发两遍，结果直接翻倍 WA！", "amber"),
        ("4", "区间加忘乘区间长度", "`sum += (r - l + 1) * v`，别漏掉 **`+ 1`** 也别误加 `v`！", "amber"),
        ("5", "漏 `pushdown` 或 `pushup`", "`update / query` 递归前必 `pushdown`，`update` 回来必 **`pushup`**！", "violet"),
        ("6", "BIT 传入 `x = 0` 或爆 `int`", "`lowbit(0) = 0` 会让 `add(0, v)` **死循环 TLE**；和值务必全开 **`ll`**！", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 21, TOTAL, LABEL)


def slide_22_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "12 · 本讲总结", "BIT & 线段树速查卡 + 课后必刷题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "两大模板核心记忆卡", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**`lowbit(x) = x & -x`**：提取最低位 `1`。",
        "**BIT `add`**：`x += lowbit(x)`；**`ask`**：`x -= lowbit(x)`。",
        "**BIT 区间和**：`ask(r) - ask(l - 1)`。",
        "**线段树空间**：`struct node t[Maxn << 2];`。",
        "**线段树五件套**：`pushup`（合）/ `pushdown`（传）/ `build`（建）/ `update`（改）/ `query`（查）。",
        "**全开 `long long`**，下标统一从 **`1`** 开始！",
    ], size=16.2, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 16 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3374", "【模板】树状数组 1", "单点加 + 区间和"],
            ["P3368", "【模板】树状数组 2", "差分 + 区间加单点查"],
            ["P3372", "【模板】线段树 1", "区间加 + 区间和懒标记"],
            ["P3373", "【模板】线段树 2", "乘加双懒标记（进阶）"],
            ["P1908", "逆序对", "离散化 + 树状数组"],
        ],
        col_widths=[96, 198, 210],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "恭喜解锁中级数据结构两大支柱！继续冲刺图论与 DP！", size=15.8, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "从第 15 讲 ST 表到第 16 讲 BIT / 线段树，你已经完全掌握区间问题的核心武器库！", tone="mint", size=17)
    add_footer(s, 22, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_evolution,
        slide_04_lowbit,
        slide_05_bit_diagram,
        slide_06_bit_add_ask,
        slide_07_bit_diff,
        slide_08_p3374_intro,
        slide_09_p3374_code,
        slide_10_why_segtree,
        slide_11_segtree_struct,
        slide_12_node_pushup_build,
        slide_13_query_principle,
        slide_14_lazy_concept,
        slide_15_pushdown,
        slide_16_update_flow,
        slide_17_p3372_intro,
        slide_18_p3372_code1,
        slide_19_p3372_code2,
        slide_20_bit_vs_segtree,
        slide_21_pitfalls,
        slide_22_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
