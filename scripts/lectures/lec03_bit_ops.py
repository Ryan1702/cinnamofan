"""生成第 3 讲 PPTX：位运算与二进制思维（CinnamoFan 天空浅蓝白主题，36 页精讲版）."""

import math
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    _set_line_spacing,
    _set_para_indent,
    _set_run_font,
    _set_space_after,
    add_array_strip,
    add_arrow,
    add_badge_title_row,
    add_blank_slide,
    add_callout,
    add_card,
    add_chip,
    add_circle,
    add_code_box,
    add_footer,
    add_header,
    add_line,
    add_mixed_runs,
    add_rect,
    add_table,
    add_text,
    new_deck,
)


def add_bullets(
    slide,
    x,
    y,
    w,
    h,
    items,
    size=18,
    color=T.TEXT,
    bullet_color=T.PRIMARY,
    space_after=10,
    line_spacing=1.42,
):
    """无制表符的项目符号列表（规避 LibreOffice 下 tabLst + CJK 的缩进错位与圆点偏移）."""
    tb = slide.shapes.add_textbox(T.px(x), T.px(y), T.px(w), T.px(h))
    tf = tb.text_frame
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = T.px(0)
    mar_l_px = size * 0.85
    first_para = True
    for item in items:
        sublines = item.split("\n")
        for s_idx, sub in enumerate(sublines):
            p = tf.paragraphs[0] if first_para else tf.add_paragraph()
            first_para = False
            p.alignment = PP_ALIGN.LEFT
            _set_line_spacing(p, line_spacing)
            is_last_sub = (s_idx == len(sublines) - 1)
            _set_space_after(p, space_after if is_last_sub else max(2.0, space_after * 0.25))
            if s_idx == 0:
                _set_para_indent(p, mar_l_px, -mar_l_px)
                rb = p.add_run()
                rb.text = "• "
                _set_run_font(rb, T.F_CODE, size, bullet_color, bold=True)
            else:
                _set_para_indent(p, mar_l_px, 0)
            add_mixed_runs(p, sub, size_px=size, color=color, bold=False)
    return tb

TOTAL = 36
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 03 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "03-位运算与二进制思维.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# 课堂投影大字标准（1280x720，1 px = 0.75 pt）
HDR_KICKER = 18
HDR_TITLE = 38
FTR_SIZE = 15
CODE_TITLE_SZ = 16.0  # >= 16px 硬底线，同时清晰优雅

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# 注意：正文中异或运算符 ^ 前后必须留空格，以免被 _SCRIPT_RE 误转为上标！
# =====================================================================
LOWBIT_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int lowbit(int x)",
    "{",
    "    return x & (-x);",
    "}",
    "int countOnes(int x)",
    "{",
    "    int cnt = 0;",
    "    while (x > 0)",
    "    {",
    "        x -= lowbit(x);",
    "        cnt++;",
    "    }",
    "    return cnt;",
    "}",
    "bool isPow2(int x)",
    "{",
    "    return x > 0 && (x & (x - 1)) == 0;",
    "}",
    "int main()",
    "{",
    "    int x;",
    "    cin >> x;",
    "    cout << countOnes(x) << ' ';",
    "    cout << isPow2(x) << '\\n';",
    "    return 0;",
    "}",
]

MISSING_NUM_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int n, x, ans = 0;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        ans ^= i;",
    "    for (int i = 1; i < n; i++)",
    "    {",
    "        cin >> x;",
    "        ans ^= x;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1100_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    unsigned int n;",
    "    cin >> n;",
    "    unsigned int hi = n >> 16;",
    "    unsigned int lo = n << 16;",
    "    unsigned int ans = hi | lo;",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1469_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    int n, x, ans = 0;",
    "    scanf(\"%d\", &n);",
    "    for (int i = 0; i < n; i++)",
    "    {",
    "        scanf(\"%d\", &x);",
    "        ans ^= x;",
    "    }",
    "    printf(\"%d\\n\", ans);",
    "    return 0;",
    "}",
]

SUBSET_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 20",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, target;",
    "    cin >> n >> target;",
    "    for (int i = 0; i < n; i++)",
    "        cin >> a[i];",
    "    int ans = 0;",
    "    for (int mask = 0; mask < (1 << n); mask++)",
    "    {",
    "        int sum = 0;",
    "        for (int i = 0; i < n; i++)",
    "            if ((mask >> i) & 1)",
    "                sum += a[i];",
    "        if (sum == target)",
    "            ans++;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

XOR_PREFIX_CORE = [
    "// 1-indexed 预处理，全局 pre[0] 默认 0",
    "for (int i = 1; i <= n; i++)",
    "{",
    "    cin >> a[i];",
    "    pre[i] = pre[i - 1] ^ a[i];",
    "}",
    "// 每次 O(1) 查询区间 [l, r] 异或和",
    "while (q--)",
    "{",
    "    int l, r;",
    "    cin >> l >> r;",
    "    cout << (pre[r] ^ pre[l - 1]) << '\\n';",
    "}",
]

XOR_CONTRIB_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    ll ans = 0;",
    "    for (int k = 0; k < 30; k++)",
    "    {",
    "        int cnt1 = 0;",
    "        for (int i = 1; i <= n; i++)",
    "            cnt1 += (a[i] >> k) & 1;",
    "        int cnt0 = n - cnt1;",
    "        ans += 1LL * cnt0 * cnt1 * (1LL << k);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SIZE)


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 03 讲", tone="sky", size=17)

    add_text(
        s, 72, 200, 640, 146,
        "位运算与\n二进制思维",
        size=56, color=T.TEXT, bold=True, line_spacing=1.22,
    )
    add_text(
        s, 72, 368, 620, 36,
        "Bitwise Operations & Binary Thinking",
        size=22, color=T.PRIMARY, latin_family=T.F_CODE,
    )
    add_rect(s, 72, 420, 118, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 624, 72,
        "把整数看成一排 0/1 开关，掌握补码与六大位运算、\n`lowbit`、异或消消乐，以及二进制枚举子集。",
        size=20.5, color=T.TEXT_SUB, line_spacing=1.50,
    )

    add_chip(s, 72, 542, 168, 42, "补码与位运算", tone="sky", size=16.5)
    add_chip(s, 254, 542, 174, 42, "lowbit 与异或", tone="mint", size=16.5)
    add_chip(s, 442, 542, 188, 42, "二进制子集枚举", tone="violet", size=16.5)

    add_text(
        s, 72, 640, 640, 30,
        "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)",
        size=16.5, color=T.TEXT_MUTED, line_spacing=1.0,
    )

    # 右侧预览卡：8 位开关条
    add_card(s, 738, 130, 478, 466, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 158, 426, 32, "本讲核心模型预览", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_text(s, 764, 206, 426, 28, "一个整数 = 一排独立开关（1 开 / 0 关）", size=18, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 276, ["1", "0", "1", "1", "0", "1", "0", "0"],
        cell_w=46, cell_h=54, gap=7,
        indices=["7", "6", "5", "4", "3", "2", "1", "0"],
        tones=["sky", "white", "sky", "sky", "white", "mint", "white", "white"],
        size=22, index_size=16,
        center_in=(738, 478),
    )
    add_text(
        s, 764, 344, 426, 32,
        "最低位的 1：第 2 位 → `lowbit = 2^{2} = 4`",
        size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_rect(s, 774, 396, 406, 94, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.4, radius=14)
    add_text(
        s, 788, 408, 378, 70,
        "异或消消乐：`a ^ a = 0`，`a ^ 0 = a`\n子集压缩：`mask` 在 `[0, 2^{n} - 1]`",
        size=18.5, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.48,
    )

    add_chip(s, 784, 520, 386, 44, "配套洛谷经典：P1100 & P1469", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "补码与六大位运算符", "彻底理解负数补码表示，\n熟练掌握 `& | ^ ~ << >>`。", "sky", 64, 158),
        ("02", "位操作四件套基本功", "用一行位运算完成判奇偶、\n查位、置 1、清 0 与翻转。", "violet", 656, 158),
        ("03", "`lowbit` 与异或进阶", "推导 `x & (-x)`、异或前缀和与按位拆贡献，\n用 `O(1)` 空间解决找落单题。", "mint", 64, 352),
        ("04", "二进制表示与子集枚举", "用一个整数 `mask` 记录选或不选，\n优雅衔接第 27 讲状压 DP。", "amber", 656, 352),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 168, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        rh = add_badge_title_row(
            s, x + 26, y + 26, 510, num, title,
            tone=tone, r=19, num_size=17, title_size=23,
        )
        add_text(s, x + 78, y + 26 + rh + 12, 456, 72, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.46)

    add_callout(
        s, 64, 554, T.CONTENT_W, 92,
        "两道洛谷实战：P1100《高低位交换》（移位与或）  +  P1469《找筷子》（异或 `O(1)` 空间）\n"
        "目标：真正建立「把状态装进二进制位里」的竞赛思维。",
        tone="sky", size=20.0,
    )
    _ftr(s, 2)


def slide_03_binary_switches(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 二进制直觉", "整数的本质：从第 0 位编号的一排开关")

    add_card(s, 64, 152, 1152, 286, title="例子：整数 `13` 的 8 位二进制 `(1101)_{2}`", tone="white", accent_top=T.PRIMARY, title_size=23)

    weights = ["128", "64", "32", "16", "8", "4", "2", "1"]
    bits = ["0", "0", "0", "0", "1", "1", "0", "1"]
    tones = ["white", "white", "white", "white", "sky", "mint", "white", "violet"]
    sx, cw, gap = 228, 92, 12
    for i, wt in enumerate(weights):
        add_text(
            s, sx + i * (cw + gap), 214, cw, 26,
            f"权 {wt}", size=16.5, color=T.TEXT_MUTED,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    add_array_strip(
        s, sx, 282, bits,
        cell_w=cw, cell_h=68, gap=gap,
        indices=["位 7", "位 6", "位 5", "位 4", "位 3", "位 2", "位 1", "位 0"],
        tones=tones, size=28, index_size=16,
    )
    add_text(
        s, 92, 372, 1096, 46,
        "`13 = 1 × 8 + 1 × 4 + 0 × 2 + 1 × 1 = 2^{3} + 2^{2} + 2^{0}`",
        size=22.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 64, 468, 560, 174, title="核心编号约定", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=23)
    add_text(
        s, 90, 524, 508, 96,
        "最右边永远叫 **第 0 位**，位权 `2^{0} = 1`；\n往左第 `k` 位的位权是 `2^{k}`，\n每个开关只有 `0`（关）和 `1`（开）。",
        size=20.0, color=T.TEXT, line_spacing=1.45,
    )

    add_card(s, 656, 468, 560, 174, title="C++ 常用整数宽度", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_text(
        s, 682, 524, 508, 96,
        "`int`：**32 位**（有符号，约 `±2 × 10^{9}`）\n`unsigned int`：**32 位**（`0 ~ 2^{32} - 1`）\n`long long`：**64 位**（约 `±9 × 10^{18}`）",
        size=20.0, color=T.TEXT, line_spacing=1.45,
    )
    _ftr(s, 3)


def slide_04_twos_complement(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 负数表示原理", "有符号整数与补码：`-x = ~x + 1`")

    add_card(s, 64, 152, 520, 490, title="为什么计算机要用补码？", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_bullets(
        s, 88, 214, 472, 260,
        [
            "最高位是**符号位**：`0` 表示正/零，`1` 表示负。",
            "补码定义：**`-x = (~x) + 1`**（取反再加 1）。",
            "好处：减法变加法 `a + (-b)`，**0 唯一**！",
        ],
        size=20.5, space_after=18, line_spacing=1.46,
    )
    add_callout(
        s, 88, 494, 472, 118,
        "记住一条黄金恒等式：\n`x + (-x) = x + (~x) + 1 = 全 1 + 1 = 0`\n（超出位宽的进位自动丢弃！）",
        tone="sky", size=19.0,
    )

    add_card(s, 616, 152, 600, 490, title="4 位补码手推：`+5` 变 `-5`（范围 `-8 ~ 7`）", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=22)

    rows = [
        ("x = +5", ["0", "1", "0", "1"], ["sky", "sky", "white", "sky"], "符号位 0", 220),
        ("~x", ["1", "0", "1", "0"], ["pink", "white", "pink", "white"], "按位取反", 294),
        ("~x + 1", ["1", "0", "1", "1"], ["mint", "white", "mint", "mint"], "补码 -5", 368),
        ("x + (-x)", ["0", "0", "0", "0"], ["slate", "slate", "slate", "slate"], "进位丢弃=0", 464),
    ]
    for lbl, vals, tones, note, ry in rows:
        add_text(
            s, 632, ry, 132, 52, f"`{lbl}`",
            size=19, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT,
        )
        add_array_strip(s, 780, ry, vals, cell_w=54, cell_h=52, gap=9, tones=tones, size=24)
        add_text(s, 1034, ry, 166, 52, note, size=17.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    add_line(s, 646, 442, 1186, 442, color=T.LINE, width_px=2.0)

    add_callout(
        s, 642, 536, 548, 86,
        "8 位：`5 = 00000101` → `-5 = 11111011` (`~5 + 1`)\n这就是 **`lowbit(x) = x & (-x)`** 的全部秘密！",
        tone="mint", size=18.0,
    )
    _ftr(s, 4)


def slide_05_twos_ring(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 补码圆环图", "4 位补码圆环：顺时针 +1、溢出回绕与对称")

    # 左侧主卡：16 个等角节点圆环
    add_card(
        s, 64, 148, 688, 504,
        title="16 个等角节点（蓝：非负 0..+7  ·  粉：负数 -8..-1）",
        tone="white", accent_top=T.PRIMARY, title_size=21.0,
    )
    cx, cy, R, nr = 408, 418, 174, 29

    # 第 1 层：背景导轨圆 + 垂直对称虚轴
    add_circle(s, cx, cy, R, fill=None, border=T.LINE, border_w=2.0)
    add_line(s, cx, cy - R + nr + 6, cx, cy + R - nr - 6, color="#CBD5E1", width_px=1.4, dash=True)

    # 计算 16 个节点坐标（0000 在 12 点钟方向，顺时针递增）
    nodes = []
    for k in range(16):
        ang = math.radians(-90.0 + k * 22.5)
        nx = cx + R * math.cos(ang)
        ny = cy + R * math.sin(ang)
        dec = k if k <= 7 else k - 16
        dec_str = f"+{dec}" if dec > 0 else str(dec)
        nodes.append((k, f"{k:04b}", dec_str, nx, ny, ang))

    # 第 2 层：-5 ↔ +5 水平虚线对称弦 + 外侧顺时针溢出回绕箭头 (0111 -> 1000)
    p_pos5 = nodes[5]
    p_neg5 = nodes[11]
    sym_y = p_pos5[4]
    add_line(s, p_neg5[3] + nr + 2, sym_y, p_pos5[3] - nr - 2, sym_y, color=T.TONES["pink"]["strong"], width_px=2.2, dash=True)

    # 外侧溢出回绕箭头：沿着 R_out = 212 从 0111(+7, 67.5°) 指向 1000(-8, 90°)
    r_out = 212
    a1 = math.radians(67.5)
    a2 = math.radians(88.5)
    add_arrow(
        s,
        cx + r_out * math.cos(a1), cy + r_out * math.sin(a1),
        cx + r_out * math.cos(a2), cy + r_out * math.sin(a2),
        color=T.TONES["amber"]["strong"], width_px=2.8,
    )
    add_chip(s, 514, 598, 126, 32, "溢出 +1 回绕", tone="amber", size=16.0)

    # 圆环内侧语义标签 + 顺时针提示
    add_chip(s, cx - 72, cy - 118, 144, 30, "顺时针 → +1", tone="sky", size=16.0)
    add_text(
        s, cx - 134, cy - 56, 118, 52,
        "负数区\n-8 .. -1", size=17.5, color=T.TONES["pink"]["text"],
        bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22,
    )
    add_text(
        s, cx + 16, cy - 56, 118, 52,
        "非负区\n0 .. +7", size=17.5, color=T.TONES["sky"]["text"],
        bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22,
    )
    # 对称关系白底胶囊
    add_rect(s, cx - 88, sym_y - 17, 176, 34, fill=T.WHITE, border=T.TONES["pink"]["strong"], border_w=1.6, radius=17)
    add_text(
        s, cx - 84, sym_y - 17, 168, 34,
        "-5 = ~5 + 1", size=16.0, color=T.TONES["pink"]["text"],
        bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )

    # 第 3 层：16 个等角圆节点（前景）
    for k, bstr, dstr, nx, ny, _ in nodes:
        is_neg = (k >= 8)
        tn = T.TONES["pink"] if is_neg else T.TONES["sky"]
        if k in (7, 8):
            bdr_col, bdr_w = T.TONES["amber"]["strong"], 3.0
        elif k in (5, 11):
            bdr_col, bdr_w = T.TONES["pink"]["strong"] if is_neg else T.PRIMARY_DARK, 3.0
        else:
            bdr_col, bdr_w = tn["strong"], 1.5
        add_circle(s, nx, ny, nr, fill=tn["fill"], border=bdr_col, border_w=bdr_w)
        add_text(
            s, nx - nr, ny - nr, 2 * nr, 2 * nr,
            f"{bstr}\n{dstr}",
            size=16.0, color=tn["text"], bold=(k in (5, 7, 8, 11)),
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )

    # 右侧双卡片解释
    add_card(
        s, 772, 148, 444, 232,
        title="溢出回绕：`0111 + 1 = 1000`",
        tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=21.5,
    )
    add_bullets(
        s, 796, 204, 396, 130,
        [
            "最大正数 **`+7 (0111)`** 加 1 变 **`1000`**。",
            "符号位翻成 1，瞬间回绕成 **`-8`**！",
            "32 位 `int` 同理：加过 `INT_MAX` 属 UB。",
        ],
        size=18.5, space_after=9, line_spacing=1.34, bullet_color=T.TONES["amber"]["strong"],
    )
    add_rect(s, 796, 326, 396, 38, fill=T.WHITE, border=T.TONES["amber"]["border"], border_w=1.3, radius=9)
    add_text(
        s, 804, 326, 380, 38,
        "`0111 (+7)` + 1 → `1000 (-8)`",
        size=17.0, color=T.TONES["amber"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["amber"]["text"],
    )

    add_card(
        s, 772, 396, 444, 256,
        title="对称关系：`-x = ~x + 1`",
        tone="white", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=21.5,
    )
    add_bullets(
        s, 796, 452, 396, 142,
        [
            "圆环左右镜像：`+v` 与 `-v` 模 `16` 同归 0。",
            "**`+5(0101)`** 取反再 `+1` 得 **`1011(-5)`**。",
            "唯一落单：**`1000 (-8)`** 无正数对称项！",
        ],
        size=18.5, space_after=9, line_spacing=1.34, bullet_color=T.TONES["pink"]["strong"],
    )
    add_rect(s, 796, 594, 396, 40, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.3, radius=9)
    add_text(
        s, 804, 594, 380, 40,
        "w 位有符号范围：`[-2^{w-1}, 2^{w-1} - 1]`",
        size=17.0, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 5)


def slide_05_ops_part1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 六大位运算符 (1/2)", "按位与 `&`、按位或 `|`、按位异或 `^`")

    add_table(
        s, 64, 154, T.CONTENT_W, 336,
        ["位 A", "位 B", "A & B（按位与）", "A | B（按位或）", "A ^ B（按位异或）"],
        [
            ["0", "0", "0", "0", "0"],
            ["0", "1", "0", "1", "1"],
            ["1", "0", "0", "1", "1"],
            ["1", "1", "1", "1", "0"],
        ],
        col_widths=[140, 140, 290, 290, 292],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", "white", "white", "sky"],
        col_code=[True, True, True, True, True],
        header_size=20.0,
        cell_size=21.0,
    )

    mnemonics = [
        ("& 按位与", "都 1 才 1", "用于清 0、取某一位", "sky"),
        ("| 按位或", "有 1 就 1", "用于置 1、合并两个数", "mint"),
        ("^ 按位异或", "不同为 1", "用于翻转、消消乐", "violet"),
    ]
    for i, (tit, rule, use, tone) in enumerate(mnemonics):
        x = 64 + i * 394
        add_card(s, x, 514, 364, 132, tone=tone, radius=14, accent_left=T.TONES[tone]["strong"])
        add_text(s, x + 24, 530, 320, 34, f"**{tit}**  →  {rule}", size=21.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 24, 578, 320, 42, use, size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 6)


def slide_06_ops_part2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 六大位运算符 (2/2)", "按位取反 `~`、左移 `<<`、右移 `>>`")

    add_table(
        s, 64, 152, T.CONTENT_W, 270,
        ["运算符", "名称", "逐位规则", "极小例子"],
        [
            ["~", "按位取反", "0 变 1，1 变 0（含符号位！）", "`~5 = -6`、`~0 = -1`"],
            ["<<", "左移", "整体左移 k 位，右侧补 0（`× 2^{k}`）", "`5 << 2 = 20`"],
            [">>", "右移", "整体右移 k 位，丢弃末位（非负 `÷ 2^{k}`）", "`13 >> 1 = 6`"],
        ],
        col_widths=[130, 190, 502, 330],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["pink", "amber", "sky"],
        col_code=[True, False, False, False],
        header_size=20.0,
        cell_size=19.5,
    )

    add_card(s, 64, 448, 560, 196, title="取反必记公式：`~x = -(x + 1)`", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_text(
        s, 90, 504, 508, 120,
        "由补码 `-x = ~x + 1` 移项即得：`~x = -x - 1`！\n验证：`~0 = -1`、`~5 = -6`、`~(-1) = 0`。\n比赛中常用 `~scanf(...)` 判断是否读到 EOF（`-1`）！",
        size=19.5, color=T.TEXT, line_spacing=1.48,
    )

    add_card(s, 656, 448, 560, 196, title="有符号 vs 无符号右移区别", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_text(
        s, 682, 504, 508, 120,
        "**`unsigned int`**（逻辑右移）：左侧严格**补 `0`**。\n**`int` 负数**（算术右移）：通常左侧**补符号位 `1`**！\n做位拼接、高低位交换时务必开 **`unsigned int`**。",
        size=19.5, color=T.TEXT, line_spacing=1.48,
    )
    _ftr(s, 7)


def slide_07_bitwise_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 极小手推", "逐位对齐：`a = 12 (1100)` 与 `b = 10 (1010)`")

    add_card(s, 64, 152, 1152, 488, title="上下对齐看同一列，每一位互不影响！", tone="white", accent_top=T.PRIMARY, title_size=23)

    rows = [
        ("a = 12", ["1", "1", "0", "0"], ["sky", "sky", "white", "white"], "十进制 12（8 + 4）", 216),
        ("b = 10", ["1", "0", "1", "0"], ["sky", "white", "sky", "white"], "十进制 10（8 + 2）", 282),
        ("a & b", ["1", "0", "0", "0"], ["mint", "white", "white", "white"], "= 8（仅第 3 位都是 1）", 374),
        ("a | b", ["1", "1", "1", "0"], ["amber", "amber", "amber", "white"], "= 14（仅第 0 位全为 0）", 446),
        ("a ^ b", ["0", "1", "1", "0"], ["white", "violet", "violet", "white"], "= 6（第 2、1 位不同！）", 518),
    ]
    for label, vals, tones, note, ry in rows:
        add_text(
            s, 114, ry, 180, 52, f"`{label}`",
            size=22, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT,
        )
        add_array_strip(s, 326, ry, vals, cell_w=72, cell_h=52, gap=14, tones=tones, size=25)
        add_text(s, 692, ry, 484, 52, note, size=20.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)

    add_line(s, 128, 352, 1152, 352, color=T.LINE, width_px=2.0)

    add_callout(
        s, 128, 582, 1024, 46,
        "小彩蛋：任何非负整数恒有 **`(a & b) + (a | b) == a + b`**（验证：`8 + 14 = 22 = 12 + 10`）",
        tone="sky", size=18.5,
    )
    _ftr(s, 8)


def slide_08_shift_visual(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 移位视觉演示", "`5 << 2 = 20` 与 `13 >> 1 = 6` 的移位画面")

    # 左：左移
    add_card(s, 64, 152, 560, 386, title="左移：`5 << 2`（整体左移 2 格）", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_text(s, 90, 214, 508, 30, "原数 `5 = (00101)_{2}`：", size=20, color=T.TEXT, bold=True)
    add_array_strip(
        s, 0, 260, ["0", "0", "1", "0", "1"],
        cell_w=68, cell_h=56, gap=12,
        tones=["white", "white", "sky", "white", "sky"], size=24,
        center_in=(64, 560),
    )
    add_text(s, 90, 330, 508, 30, "↓ 左移 2 位，右侧补两个 `0`", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 374, ["1", "0", "1", "0", "0"],
        cell_w=68, cell_h=56, gap=12,
        tones=["mint", "white", "mint", "amber", "amber"], size=24,
        center_in=(64, 560),
    )
    add_callout(
        s, 92, 452, 504, 62,
        "结果 `(10100)_{2} = 16 + 4 = 20 = 5 × 2^{2}`",
        tone="mint", size=19.5,
    )

    # 右：右移
    add_card(s, 656, 152, 560, 386, title="右移：`13 >> 1`（整体右移 1 格）", tone="white", accent_top=T.TONES["pink"]["strong"], title_size=23)
    add_text(s, 682, 214, 508, 30, "原数 `13 = (1101)_{2}`：", size=20, color=T.TEXT, bold=True)
    add_array_strip(
        s, 0, 260, ["1", "1", "0", "1"],
        cell_w=72, cell_h=56, gap=14,
        tones=["sky", "sky", "white", "pink"], size=24,
        center_in=(656, 560),
    )
    add_text(s, 682, 330, 508, 30, "↓ 右移 1 位，最低位 `1` 被丢弃", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 374, ["0", "1", "1", "0"],
        cell_w=72, cell_h=56, gap=14,
        tones=["slate", "mint", "mint", "white"], size=24,
        center_in=(656, 560),
    )
    add_callout(
        s, 684, 452, 504, 62,
        "结果 `(110)_{2} = 4 + 2 = 6`（整除 `13 / 2`）",
        tone="sky", size=19.5,
    )

    add_callout(
        s, 64, 562, T.CONTENT_W, 82,
        "高频习惯：`1 << k` 就是 **`2^{k}`**；二分求中点常写 **`int mid = (l + r) >> 1;`**\n"
        "（提示：若 `l + r` 可能爆 `int`，改写 `l + ((r - l) >> 1)` 更安全！）",
        tone="violet", size=19.5,
    )
    _ftr(s, 9)


def slide_09_shift_pitfalls(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 移位两大坑", "写位运算之前，先避开这两个必踩之坑！")

    # 左：坑 1
    add_card(s, 64, 152, 560, 404, title="坑 1：优先级比 `==` 和 `+ -` 还低！", tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"], title_size=23)
    add_text(
        s, 90, 212, 508, 64,
        "C++ 里 `==` 和 `+ -` 优先级都高于 `& | ^ << >>`。\n不加括号，编译器会按你**完全没想到的顺序**算！",
        size=19.5, color=T.TEXT, line_spacing=1.45,
    )
    add_code_box(
        s, 88, 296, 512,
        [
            "if (x & 1 == 0)     // 错！先算 1 == 0",
            "if ((x & 1) == 0)   // 对！加上外层括号",
            "int y = a + b << 1; // 错！先算 a + b",
            "int z = a + (b << 1); // 对！意图清晰",
        ],
        title="precedence.cpp", hl_lines=[2, 4],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_text(
        s, 90, 488, 508, 44,
        "口诀：先算 `1 == 0` 得 `0`，`x & 0` 永远是假！",
        size=19.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 右：坑 2
    add_card(s, 656, 152, 560, 404, title="坑 2：`1 << 31` 会爆有符号 `int`！", tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"], title_size=23)
    add_text(
        s, 682, 212, 508, 64,
        "字面量 `1` 默认是 32 位有符号 `int`（最大 `2^{31} - 1`）。\n左移 31 位及以上会触发**有符号溢出（UB）**！",
        size=19.5, color=T.TEXT, line_spacing=1.45,
    )
    add_code_box(
        s, 680, 296, 512,
        [
            "int a = 1 << 31;       // 错！溢出 UB",
            "long long b = 1 << 40; // 错！先算 int",
            "long long c = 1LL << 31; // 对！64 位",
            "long long d = 1LL << 40; // 对！安全",
        ],
        title="overflow.cpp", hl_lines=[3, 4],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_text(
        s, 682, 488, 508, 44,
        "记住：写 `k >= 31` 时，必须写成 **`1LL << k`**！",
        size=19.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 578, T.CONTENT_W, 68,
        "终生受益的习惯：**只要写了位运算，不管记没记住优先级，统统加括号！**",
        tone="sky", size=20.5,
    )
    _ftr(s, 10)


def slide_10_four_tricks_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 位操作四件套 (1/2)", "判奇偶、查第 `k` 位、第 `k` 位置 1")

    items = [
        ("01", "判奇偶", "x & 1", "最低位是 `1` 为奇数，是 `0` 为偶数。\n`13 & 1 = 1`（奇），`10 & 1 = 0`（偶）。", "mint"),
        ("02", "查第 k 位", "(x >> k) & 1", "先把第 `k` 位右移到最右边，再用 `& 1` 取出。\n`(1010 >> 2) & 1 = 0`（第 2 位是 0）。", "sky"),
        ("03", "第 k 位置 1", "x | (1 << k)", "构造只有第 `k` 位为 `1` 的掩码，按位或强制点亮。\n`1010 | 0100 = 1110`（10 → 14）。", "amber"),
    ]
    for i, (num, tit, expr, desc, tone) in enumerate(items):
        y = 156 + i * 162
        add_card(s, 64, y, T.CONTENT_W, 142, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 92, y + 22, 320, num, tit, tone=tone, r=19, num_size=17, title_size=24)
        add_rect(s, 404, y + 36, 300, 70, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.6, radius=12)
        add_text(
            s, 412, y + 36, 284, 70, f"`{expr}`",
            size=24, color=T.TONES[tone]["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES[tone]["text"],
        )
        add_text(
            s, 734, y + 26, 456, 90, desc,
            size=19.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.46,
        )
    _ftr(s, 11)


def slide_11_four_tricks_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 位操作四件套 (2/2)", "清 0、翻转第 `k` 位 + 速查汇总表")

    add_table(
        s, 64, 152, T.CONTENT_W, 290,
        ["操作目标", "一行写法", "核心原理", "示例（x = 10, k = 2）"],
        [
            ["查看第 k 位", "(x >> k) & 1", "移到末位再 `& 1` 取出", "(1010 >> 2) & 1 = 0"],
            ["第 k 位置 1", "x | (1 << k)", "与 `00100` 做或，其他不变", "1010 | 0100 = 14"],
            ["第 k 位清 0", "x & ~(1 << k)", "与 `11011` 做与，其他不变", "1010 & 1011 = 10"],
            ["第 k 位翻转", "x ^ (1 << k)", "异或 1 取反，异或 0 不变", "1010 ^ 0100 = 14"],
        ],
        col_widths=[188, 250, 396, 318],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "amber", "pink", "violet"],
        col_code=[False, True, False, True],
        header_size=19.5,
        cell_size=19.0,
    )

    add_card(s, 64, 468, 1152, 174, title="图解：把 `x = 10 (1010)` 的第 2 位（0）翻转成 1", tone="white", accent_left=T.TONES["violet"]["strong"], title_size=22.5)
    add_array_strip(
        s, 112, 548, ["1", "0", "1", "0"],
        cell_w=62, cell_h=52, gap=10,
        indices=["3", "2", "1", "0"],
        tones=["white", "pink", "white", "white"], size=23, index_size=16,
    )
    add_text(s, 400, 548, 46, 52, "`^`", size=26, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.PRIMARY_DARK)
    add_array_strip(
        s, 462, 548, ["0", "1", "0", "0"],
        cell_w=62, cell_h=52, gap=10,
        indices=["3", "2", "1", "0"],
        tones=["white", "amber", "white", "white"], size=23, index_size=16,
    )
    add_text(s, 750, 548, 46, 52, "`=`", size=26, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.PRIMARY_DARK)
    add_array_strip(
        s, 812, 548, ["1", "1", "1", "0"],
        cell_w=62, cell_h=52, gap=10,
        indices=["3", "2", "1", "0"],
        tones=["white", "mint", "white", "white"], size=23, index_size=16,
    )
    add_text(s, 1098, 548, 86, 52, "= 14", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, 12)


def slide_12_lowbit_proof(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 补码神器 lowbit", "`lowbit(x) = x & (-x)` 逐位推导")

    add_card(s, 64, 152, 460, 488, title="四步锁定最低位的 1", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_bullets(
        s, 88, 214, 412, 266,
        [
            "补码恒有 **`-x = (~x) + 1`**。",
            "取反：末尾 `0` 变 `1`，最低位 `1` 变 `0`。",
            "`+ 1` 连锁进位归 `0`，停在最低位 `1`！",
            "高位相反，一做 `&` 只剩**最低位 1**！",
        ],
        size=20.0, space_after=16, line_spacing=1.42,
    )
    add_callout(
        s, 88, 514, 412, 96,
        "例子：`lowbit(12) = 4`\n`12 = 8 + 4`，最低位 1 权是 **4**！",
        tone="mint", size=19.5,
    )

    add_card(s, 556, 152, 660, 488, title="8 位手推：`x = 12`（完整 4 行对齐）", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=23)
    rows = [
        ("x = 12", ["0", "0", "0", "0", "1", "1", "0", "0"], ["white", "white", "white", "white", "sky", "mint", "white", "white"], 224),
        ("~x", ["1", "1", "1", "1", "0", "0", "1", "1"], ["slate", "slate", "slate", "slate", "slate", "amber", "pink", "pink"], 302),
        ("-x = ~x+1", ["1", "1", "1", "1", "0", "1", "0", "0"], ["slate", "slate", "slate", "slate", "slate", "mint", "white", "white"], 380),
        ("x & (-x)", ["0", "0", "0", "0", "0", "1", "0", "0"], ["white", "white", "white", "white", "white", "mint", "white", "white"], 482),
    ]
    for lbl, vals, tones, ry in rows:
        add_text(
            s, 574, ry, 148, 52, f"`{lbl}`",
            size=19, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT,
        )
        add_array_strip(s, 738, ry, vals, cell_w=49, cell_h=52, gap=7, tones=tones, size=22)

    add_line(s, 594, 456, 1180, 456, color=T.LINE, width_px=2.0)
    add_chip(s, 616, 560, 540, 48, "结果：`(00000100)_{2} = 4`（精确锁定第 2 位！）", tone="mint", size=18.5)
    _ftr(s, 13)


def slide_13_lowbit_apps(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · lowbit 两大应用", "数二进制 1 的个数 & `O(1)` 判 2 的幂")

    # 左：数 1 的个数
    add_card(s, 64, 152, 560, 488, title="应用 1：统计二进制里 1 的个数", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_callout(
        s, 90, 212, 508, 72,
        "核心动作：**`x -= lowbit(x);`**\n每次精准删掉最右边的一个 `1`！",
        tone="sky", size=20.0,
    )
    add_table(
        s, 90, 306, 508, 224,
        ["轮数", "当前 x", "lowbit(x)", "删掉后"],
        [
            ["1", "12 (1100)", "4 (0100)", "8 (1000)"],
            ["2", "8 (1000)", "8 (1000)", "0 (0000)"],
        ],
        col_widths=[76, 152, 140, 140],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint"],
        col_code=[True, True, True, True],
        header_size=19.0,
        cell_size=18.5,
    )
    add_text(
        s, 90, 550, 508, 66,
        "循环了几次，就有几个 `1` → 时间 **`O(1 的个数)`**。\n（比赛里也可直接调用 `__builtin_popcount(x)`。）",
        size=19.5, color=T.TEXT_SUB, line_spacing=1.45,
    )

    # 右：判 2 的幂
    add_card(s, 656, 152, 560, 488, title="应用 2：`O(1)` 判断是否是 2 的幂", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_callout(
        s, 682, 212, 508, 72,
        "**`x > 0 && (x & (x - 1)) == 0`**",
        tone="mint", size=22.0,
    )
    add_bullets(
        s, 682, 308, 508, 216,
        [
            "2 的幂（1, 2, 4, 8...）二进制**只有一个 `1`**。",
            "`x - 1` 把最低位 `1` 变 `0`、后面 `0` 全变 `1`。",
            "所以 `x & (x - 1)` 恰好**删掉最低位的 1**！",
        ],
        size=20.0, space_after=14, line_spacing=1.44,
    )
    add_callout(
        s, 682, 536, 508, 76,
        "别漏写 **`x > 0`**！否则 `x = 0` 时 `0 & (-1) == 0`\n会误判 `0` 是 2 的幂！",
        tone="pink", size=19.0,
    )
    _ftr(s, 14)


def slide_14_lowbit_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · lowbit 完整代码 (1/2)", "`lowbit` 与 `countOnes` 函数实现")

    add_code_box(
        s, 64, 148, 700, LOWBIT_CODE[:16],
        title="lowbit_demo.cpp (1/2)", hl_lines=[5, 12],
        size_px=18.5, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, h=500, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 794, 148, 422, 276, title="逐段解读（行 1–16）", tone="white", accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 818, 206, 374, 204,
        [
            "**第 5 行**：`x & (-x)` 取最低位 `2^{k}`。",
            "**第 10–14 行**：逐次删最低位 `1` 计数。",
            "**注意**：负数勿直接传入此函数。",
        ],
        size=19.0, space_after=12, line_spacing=1.38,
    )

    add_card(s, 794, 438, 422, 210, title="常用 `lowbit` 速查表", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.0)
    add_table(
        s, 818, 492, 374, 138,
        ["x", "二进制", "lowbit(x)"],
        [
            ["6", "0110", "2 (0010)"],
            ["8", "1000", "8 (1000)"],
            ["12", "1100", "4 (0100)"],
        ],
        col_widths=[74, 130, 170],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["white", "sky", "mint"],
        col_code=[True, True, True],
        header_size=18.5,
        cell_size=18.5,
    )
    _ftr(s, 15)


def slide_15_lowbit_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · lowbit 完整代码 (2/2)", "`isPow2` 判定与主函数 `main`")

    add_code_box(
        s, 64, 148, 700, LOWBIT_CODE[16:],
        title="lowbit_demo.cpp (2/2)", hl_lines=[3],
        size_px=19.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=17, h=408, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 572, 700, 76,
        "第 15 讲《树状数组》核心循环：\n`for (int i = x; i <= n; i += lowbit(i))`",
        tone="violet", size=18.5,
    )

    add_card(s, 794, 148, 422, 500, title="样例核对（多组输入）", tone="white", accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_table(
        s, 818, 212, 374, 294,
        ["输入 x", "countOnes", "isPow2"],
        [
            ["1", "1", "1 (true)"],
            ["8", "1", "1 (true)"],
            ["12", "2", "0 (false)"],
            ["0", "0", "0 (false)"],
        ],
        col_widths=[84, 158, 132],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "sky", "pink"],
        col_code=[True, True, True],
        header_size=19.0,
        cell_size=18.5,
    )
    add_callout(
        s, 818, 528, 374, 90,
        "编译选项建议：\n`g++ -std=c++17 -O2`（零警告）",
        tone="sky", size=19.0,
    )
    _ftr(s, 16)


def slide_16_xor_props(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 异或四大神级性质", "记住这 4 条规律，消消乐秒杀一大片题")

    props = [
        ("01", "归零律", "a ^ a = 0", "任何数和自己异或全为 `0`，**成对自动抵消**。\n验证：`5 ^ 5 = 0`", "pink", 64, 152),
        ("02", "恒等律", "a ^ 0 = a", "任何数和 `0` 异或不变，**初值必须设为 `0`**。\n验证：`7 ^ 0 = 7`", "sky", 656, 152),
        ("03", "交换与结合律", "a ^ b = b ^ a", "顺序无关，`(a ^ b) ^ c = a ^ (b ^ c)`。\n**隔再远也能配对！**", "mint", 64, 344),
        ("04", "自反性（逆运算）", "a ^ b ^ b = a", "同一个数异或两次等于**没操作**！\n验证：`3 ^ 5 ^ 5 = 3`", "violet", 656, 344),
    ]
    for num, tit, eq, desc, tone, x, y in props:
        add_card(s, x, y, 560, 170, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, y + 20, 290, num, tit, tone=tone, r=18, num_size=16.5, title_size=22)
        add_rect(s, x + 318, y + 16, 218, 46, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.5, radius=10)
        add_text(
            s, x + 324, y + 16, 206, 46, f"`{eq}`",
            size=20.0, color=T.TONES[tone]["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES[tone]["text"],
        )
        add_text(s, x + 74, y + 82, 462, 68, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.44)

    add_callout(
        s, 64, 542, T.CONTENT_W, 96,
        "消消乐总演示：哪怕相同数字不挨着，也会自动消掉！\n**`3 ^ 5 ^ 7 ^ 3 ^ 5  =  (3 ^ 3) ^ (5 ^ 5) ^ 7  =  0 ^ 0 ^ 7  =  7`**",
        tone="violet", size=21.0,
    )
    _ftr(s, 17)


def slide_17_xor_missing(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 异或实战技巧", "1~n 缺数秒杀模板 & 同变量交换陷阱")

    add_code_box(
        s, 64, 148, 566, MISSING_NUM_CODE,
        title="missing_num.cpp", hl_lines=[7, 8, 12],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, h=492, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 658, 148, 558, 250, title="思路：把 `1..n` 和输入全异或！", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_bullets(
        s, 684, 206, 506, 124,
        [
            "出现的 `n - 1` 个数各异或 **2 次**（全部归零）。",
            "只有缺失的数异或 **1 次**，最终留在 `ans` 里！",
        ],
        size=19.5, space_after=10, line_spacing=1.38,
    )
    add_rect(s, 684, 326, 506, 52, fill=T.WHITE, border=T.TONES["mint"]["border"], border_w=1.4, radius=10)
    add_text(
        s, 694, 326, 486, 52,
        "例：`n = 5`，输入 `1 2 4 5` → **`ans = 3`**（`O(1)` 空间）",
        size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(s, 658, 418, 558, 222, title="陷阱警示：同变量异或交换会清零！", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_code_box(
        s, 682, 472, 510,
        [
            "a ^= b; b ^= a; a ^= b; // 若 a 与 b 同变量",
            "// 第一步 a ^= a 直接把原值清成 0！",
        ],
        title="swap_trap.cpp", hl_lines=[2],
        size_px=17.5, line_h_px=26.5, head_h=32, pad_y=10, show_ln=False, title_size=16.0,
    )
    add_text(
        s, 684, 580, 506, 44,
        "比赛直接用 **`swap(a, b)`**，绝不写异或交换！",
        size=19.0, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 18)


def slide_19_xor_prefix_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 异或前缀和 (1/2)", "区间异或：`pre[r] ^ pre[l - 1]` 抵消公共前缀")

    add_card(
        s, 64, 148, 1152, 412,
        title="实例：`a = [3, 5, 2, 7, 4, 1]`，查询区间 `[l, r] = [3, 5]`（1-indexed）",
        tone="white", accent_top=T.PRIMARY, title_size=21.5,
    )

    # 第 1 层：底层分组框（公共前缀粉色虚线框 + 目标区间薄荷绿框）
    # 列几何：i = 1..5，sx=294, cw=120, gap=18
    sx, cw, gap = 294, 120, 18
    # 公共前缀框 (cols 1..2)
    pref_x = sx - 10
    pref_w = 2 * cw + gap + 14
    add_rect(s, pref_x, 208, pref_w, 218, fill=T.TONES["pink"]["fill"], border=None, radius=14)
    # 虚线边框（四条原生 dash 线）
    px1, py1, px2, py2 = pref_x, 208, pref_x + pref_w, 426
    add_line(s, px1, py1, px2, py1, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_line(s, px1, py2, px2, py2, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_line(s, px1, py1, px1, py2, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_line(s, px2, py1, px2, py2, color=T.TONES["pink"]["strong"], width_px=2.0, dash=True)
    add_text(
        s, pref_x, 214, pref_w, 26,
        "共同前缀 1..l-1（抵消）",
        size=16.5, color=T.TONES["pink"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    # 目标区间框 (cols 3..5)
    tgt_x = sx + 2 * (cw + gap) - 6
    tgt_w = 3 * cw + 2 * gap + 16
    add_rect(s, tgt_x, 208, tgt_w, 122, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=14)
    add_text(
        s, tgt_x, 214, tgt_w, 26,
        "目标区间 l..r（保留下来）",
        size=16.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    # 第 2 层：公共前缀垂直抵消虚线 + 向下结果箭头
    vals_r = [("a[1]=3", "pink"), ("a[2]=5", "pink"), ("a[3]=2", "mint"), ("a[4]=7", "mint"), ("a[5]=4", "mint")]
    vals_l = [("a[1]=3", "pink"), ("a[2]=5", "pink"), ("0", "slate"), ("0", "slate"), ("0", "slate")]
    y1, y2, ch = 252, 354, 56
    for idx in range(2):
        col_cx = sx + idx * (cw + gap) + cw / 2
        add_line(s, col_cx, y1 + ch, col_cx, y2, color=T.TONES["pink"]["strong"], width_px=2.2, dash=True)
        add_line(s, col_cx, y2 + ch, col_cx, 466, color=T.TONES["pink"]["strong"], width_px=1.8, dash=True)

    # 目标区间向下箭头
    tgt_cx = tgt_x + tgt_w / 2
    add_arrow(s, tgt_cx, y2 + ch + 4, tgt_cx, 466, color=T.TONES["mint"]["strong"], width_px=2.6)

    # 第 3 层：行标签与两行对齐方格
    add_text(
        s, 86, y1, 186, ch, "`pre[5] =`",
        size=20.0, color=T.TEXT, bold=True,
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT,
    )
    add_text(
        s, 114, y1 + ch, 158, y2 - (y1 + ch), "`^`（异或）",
        size=18.5, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.PRIMARY_DARK,
    )
    add_text(
        s, 86, y2, 186, ch, "`pre[2] =`",
        size=20.0, color=T.TEXT, bold=True,
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT,
    )

    for idx, (txt, tone) in enumerate(vals_r):
        cx0 = sx + idx * (cw + gap)
        tn = T.TONES[tone]
        add_rect(s, cx0, y1, cw, ch, fill=T.WHITE, border=tn["strong"], border_w=2.0, radius=10)
        add_text(
            s, cx0, y1, cw, ch, txt,
            size=19.5, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )

    for idx, (txt, tone) in enumerate(vals_l):
        cx0 = sx + idx * (cw + gap)
        tn = T.TONES[tone]
        if tone == "slate":
            add_rect(s, cx0, y2, cw, ch, fill=tn["fill"], border=tn["border"], border_w=1.4, radius=10)
            add_text(
                s, cx0, y2, cw, ch, txt,
                size=19.0, color=T.TEXT_MUTED, bold=False,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )
        else:
            add_rect(s, cx0, y2, cw, ch, fill=T.WHITE, border=tn["strong"], border_w=2.0, radius=10)
            add_text(
                s, cx0, y2, cw, ch, txt,
                size=19.5, color=tn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )

    # 粉色叉号圆徽标（直观划掉每一对相同前缀）
    for idx in range(2):
        col_cx = sx + idx * (cw + gap) + cw / 2
        mid_y = (y1 + ch + y2) / 2
        add_circle(s, col_cx, mid_y, 15, fill=T.TONES["pink"]["strong"], border=T.WHITE, border_w=1.6)
        add_text(
            s, col_cx - 15, mid_y - 15, 30, 30, "×",
            size=18.0, color=T.WHITE, bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )

    # 右侧数值结果列
    add_rect(s, 996, y1, 192, ch, fill=T.SKY_TINT, border=T.PRIMARY, border_w=1.6, radius=10)
    add_text(s, 1002, y1, 180, ch, "= 7 (111)", size=19.0, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, 996, y2, 192, ch, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.6, radius=10)
    add_text(s, 1002, y2, 180, ch, "= 6 (110)", size=19.0, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 水平分隔线与底部抵消结果行
    add_line(s, 88, 444, 1188, 444, color=T.LINE, width_px=2.0)
    add_text(
        s, 86, 470, 186, 62, "结果 =",
        size=20.0, color=T.TEXT, bold=True,
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE,
    )
    add_chip(s, sx, 476, cw, 50, "3 ^ 3 = 0", tone="pink", size=17.5)
    add_chip(s, sx + cw + gap, 476, cw, 50, "5 ^ 5 = 0", tone="pink", size=17.5)
    add_rect(s, tgt_x + 10, 470, tgt_w - 20, 62, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=12)
    add_text(
        s, tgt_x + 14, 470, tgt_w - 28, 62,
        "`a[3] ^ a[4] ^ a[5] = 2 ^ 7 ^ 4`",
        size=19.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["mint"]["text"],
    )
    add_rect(s, 996, 470, 192, 62, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=12)
    add_text(s, 1002, 470, 180, 62, "= 1 (001)", size=20.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(
        s, 64, 576, T.CONTENT_W, 74,
        "核心恒等式：**`pre[r] ^ pre[l - 1] = a[l] ^ ... ^ a[r]`**（`x ^ x = 0`，`x ^ 0 = x`）\n"
        "核对：`pre[5] ^ pre[2] = 7 ^ 6 = 1`，直接异或 `2 ^ 7 ^ 4 = 1` √",
        tone="sky", size=19.5,
    )
    _ftr(s, 19)


def slide_20_xor_prefix_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 异或前缀和 (2/2)", "速查卡片与 `O(1)` 区间异或查询代码")

    add_code_box(
        s, 64, 148, 610, XOR_PREFIX_CORE,
        title="xor_prefix.cpp", hl_lines=[5, 12],
        size_px=18.0, line_h_px=26.5, head_h=36, pad_y=12, h=412, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 576, 610, 74,
        "括号红线：`<<` 优先级**高于** `^`！\n不加括号 `cout << pre[r] ^ pre[l - 1]` 会直接编译报错！",
        tone="pink", size=18.0,
    )

    # 右侧上下双卡
    add_card(
        s, 696, 148, 520, 224,
        title="异或前缀和速查卡",
        tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.0,
    )
    add_bullets(
        s, 720, 200, 472, 160,
        [
            "预处理：`pre[0]=0`，`pre[i]=pre[i-1] ^ a[i]`。",
            "查询：`xor(l, r) =` **`pre[r] ^ pre[l - 1]`**。",
            "用 **1-indexed**：`l = 1` 读 `pre[0]` 不越界！",
        ],
        size=17.5, space_after=12, line_spacing=1.34,
    )

    add_card(
        s, 696, 388, 520, 262,
        title="对比：哪些运算能用前缀法？",
        tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=21.5,
    )
    add_table(
        s, 718, 442, 476, 142,
        ["区间问题", "查询式", "能否前缀"],
        [
            ["区间和", "pre[r] - pre[l-1]", "√ 有逆运算"],
            ["区间异或", "pre[r] ^ pre[l-1]", "√ 自反抵消"],
            ["区间 max", "无法直接相减", "× 换 ST 表"],
        ],
        col_widths=[122, 202, 152],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", "pink"],
        col_code=[False, True, False],
        header_size=18.0,
        cell_size=17.5,
    )
    add_rect(s, 718, 594, 476, 40, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.3, radius=9)
    add_text(
        s, 726, 594, 460, 40,
        "`pre = [0, 3, 6, 4, 3, 7, 6]` → `[3,5]`: `7 ^ 6 = 1`",
        size=16.5, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 20)


def slide_21_xor_contrib_matrix(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 按位独立拆贡献 (1/4)", "求所有数对异或之和：按位拆开互不干扰")

    add_callout(
        s, 64, 144, T.CONTENT_W, 66,
        "经典题：给 `n` 个非负整数 `a[1..n]`（`n ≤ 10^{5}`，`0 ≤ a[i] < 2^{30}`），求无序数对异或之和：**`sum(a[i] ^ a[j])`（`i < j`）**",
        tone="sky", size=19.0,
    )

    add_card(
        s, 64, 226, 1152, 336,
        title="开关矩阵图解：以 `[3, 5, 6]` 为例，拆成 3 列独立二进制位（`1` 开 / `0` 关）",
        tone="white", accent_top=T.PRIMARY, title_size=21.5,
    )

    # 3 列二进制位拆分矩阵（位 2 / 位 1 / 位 0）
    sx, cw, gap = 278, 204, 22
    col_meta = [
        ("第 2 位（权 2^{2} = 4）", "cnt0 = 1, cnt1 = 2", "(1 × 2) × 4 = 8"),
        ("第 1 位（权 2^{1} = 2）", "cnt0 = 1, cnt1 = 2", "(2 × 1) × 2 = 4"),
        ("第 0 位（权 2^{0} = 1）", "cnt0 = 1, cnt1 = 2", "(2 × 1) × 1 = 2"),
    ]
    mat = [
        ("a[1] = 3 (011)", ["0", "1", "1"]),
        ("a[2] = 5 (101)", ["1", "0", "1"]),
        ("a[3] = 6 (110)", ["1", "1", "0"]),
    ]

    for c, (hdr_txt, cnt_txt, val_txt) in enumerate(col_meta):
        cx0 = sx + c * (cw + gap)
        add_chip(s, cx0, 280, cw, 34, hdr_txt, tone="sky", size=16.5)
        add_arrow(s, cx0 + cw / 2, 476, cx0 + cw / 2, 492, color=T.PRIMARY, width_px=2.2)
        add_rect(s, cx0, 494, cw, 54, fill=T.SKY_TINT, border=T.PRIMARY, border_w=1.5, radius=10)
        add_text(
            s, cx0 + 6, 496, cw - 12, 24, cnt_txt,
            size=16.0, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
        add_text(
            s, cx0 + 6, 520, cw - 12, 24, val_txt,
            size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )

    for r_idx, (rlbl, bits) in enumerate(mat):
        ry = 324 + r_idx * 50
        add_text(
            s, 84, ry, 178, 44, f"`{rlbl}`",
            size=18.0, color=T.TEXT, bold=True,
            align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, code_color=T.TEXT,
        )
        for c_idx, b in enumerate(bits):
            cx0 = sx + c_idx * (cw + gap)
            is_one = (b == "1")
            tn = T.TONES["mint"] if is_one else T.TONES["slate"]
            add_rect(
                s, cx0, ry, cw, 44,
                fill=tn["fill"], border=tn["strong"] if is_one else tn["border"],
                border_w=1.8 if is_one else 1.3, radius=9,
            )
            add_text(
                s, cx0, ry, cw, 44,
                f"{b}（开）" if is_one else f"{b}（关）",
                size=18.5, color=tn["text"], bold=is_one,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            )

    # 右侧暴力两两异或核对卡
    add_rect(s, 956, 280, 238, 268, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.6, radius=14)
    add_text(
        s, 968, 294, 214, 30, "暴力两两异或核对",
        size=18.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_line(s, 976, 332, 1174, 332, color=T.TONES["mint"]["border"], width_px=1.4)
    pairs = [
        "3 ^ 5 = 6  (110)",
        "3 ^ 6 = 5  (101)",
        "5 ^ 6 = 3  (011)",
    ]
    for i, pt in enumerate(pairs):
        add_text(
            s, 972, 348 + i * 38, 206, 32, pt,
            size=17.5, color=T.TEXT, bold=False,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
    add_line(s, 976, 470, 1174, 470, color=T.TONES["mint"]["border"], width_px=1.4)
    add_text(
        s, 968, 484, 214, 48,
        "6 + 5 + 3 = 14 √",
        size=21.0, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    add_callout(
        s, 64, 578, T.CONTENT_W, 70,
        "拆位求和：**`(2×1)×1 + (2×1)×2 + (1×2)×4 = 2 + 4 + 8 = 14`**  （暴力：`6 + 5 + 3 = 14` √）",
        tone="mint", size=18.5,
    )
    _ftr(s, 21)


def slide_22_xor_contrib_pair(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 按位独立拆贡献 (2/4)", "为什么只算 `cnt0 × cnt1`？复杂度与防爆")

    # 左侧：双色开关二分连线图
    add_card(
        s, 64, 148, 556, 420,
        title="第 `k` 位开关配对图（只有「0 配 1」得 1）",
        tone="white", accent_top=T.PRIMARY, title_size=21.5,
    )
    lx, rx, nr = 196, 486, 26
    left_ys = [302, 408]
    right_ys = [268, 355, 442]

    add_chip(s, lx - 108, 212, 216, 32, "位 k = 0（共 cnt0 个）", tone="slate", size=16.0)
    add_chip(s, rx - 108, 212, 216, 32, "位 k = 1（共 cnt1 个）", tone="mint", size=16.0)

    # 第 2 层：全部 2 × 3 = 6 条配对连线（置于圆节点底层）
    for ly in left_ys:
        for ry in right_ys:
            add_line(s, lx + nr - 2, ly, rx - nr + 2, ry, color=T.PRIMARY_LIGHT, width_px=2.0)

    # 中间标签白底胶囊
    add_rect(s, 274, 336, 134, 36, fill=T.WHITE, border=T.PRIMARY, border_w=1.5, radius=18)
    add_text(
        s, 278, 336, 126, 36,
        "2 × 3 = 6 对", size=16.5, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
    )

    # 第 3 层：前景圆节点
    for ly in left_ys:
        add_circle(s, lx, ly, nr, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["strong"], border_w=2.2)
        add_text(
            s, lx - nr, ly - nr, 2 * nr, 2 * nr, "0",
            size=22.0, color=T.TONES["slate"]["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
    for ry in right_ys:
        add_circle(s, rx, ry, nr, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.2)
        add_text(
            s, rx - nr, ry - nr, 2 * nr, 2 * nr, "1",
            size=22.0, color=T.TONES["mint"]["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )

    add_rect(s, 90, 494, 504, 54, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.4, radius=10)
    add_text(
        s, 98, 494, 488, 54,
        "`0 ^ 0 = 0`  ·  `1 ^ 1 = 0`  ·  **`0 ^ 1 = 1`**（贡献 `2^{k}`）",
        size=17.0, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 右侧上下双卡
    add_card(
        s, 644, 148, 572, 198,
        title="复杂度飞跃：`O(n^{2})` → `O(30n)`",
        tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=21.5,
    )
    add_table(
        s, 668, 206, 524, 118,
        ["解法", "时间复杂度", "n = 10^{5} 估算"],
        [
            ["暴力双循环 (i < j)", "O(n^{2})", "约 5×10^{9} (TLE)"],
            ["按位独立拆贡献", "O(30n)", "约 3×10^{6} (AC)"],
        ],
        col_widths=[184, 128, 212],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["pink", "mint"],
        col_code=[False, True, False],
        header_size=18.0,
        cell_size=17.5,
    )

    add_card(
        s, 644, 366, 572, 202,
        title="防爆红线：必须写 `1LL` 防 32 位溢出！",
        tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=21.5,
    )
    add_bullets(
        s, 668, 420, 524, 136,
        [
            "`n = 10^{5}` 时 `cnt0 × cnt1 ≤ 2.5×10^{9}`（**爆 int**）。",
            "总和 `≤ 2.68×10^{18} < LLONG_MAX`（开 `ll` 稳装）。",
            "写法：`ans += 1LL * cnt0 * cnt1 * (1LL << k);`",
        ],
        size=17.5, space_after=10, line_spacing=1.34, bullet_color=T.TONES["pink"]["strong"],
    )

    add_callout(
        s, 64, 584, T.CONTENT_W, 66,
        "举一反三：按位拆贡献同样秒杀**所有数对按位与之和**（`C(cnt1, 2) × 2^{k}`）与**按位或之和**（补集法）！",
        tone="amber", size=19.0,
    )
    _ftr(s, 22)


def slide_23_xor_contrib_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 按位独立拆贡献 (3/4)", "完整代码 (1/2)：快读与读入数组（行 1–13）")

    add_code_box(
        s, 64, 148, 688, XOR_CONTRIB_CODE[:13],
        title="xor_pair_sum.cpp (1/2)", hl_lines=[2, 4, 12],
        size_px=18.5, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, h=420, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 584, 688, 64,
        "数组按 **1-indexed** 存 `a[1..n]`（`Maxn = 100000`，预留 `+5` 缓冲）。",
        tone="sky", size=18.5,
    )

    add_card(
        s, 776, 148, 440, 236,
        title="逐段解读（行 1–13）",
        tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.0,
    )
    add_bullets(
        s, 800, 206, 392, 162,
        [
            "**第 4 行**：`typedef long long ll;`。",
            "**第 8–9 行**：解绑流同步，轻松读入 `10^{5}` 项。",
            "**第 12–13 行**：单层循环读入 `a[1..n]`。",
        ],
        size=18.5, space_after=12, line_spacing=1.36,
    )

    add_card(
        s, 776, 402, 440, 246,
        title="为什么枚举 `k = 0..29`？",
        tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=21.5,
    )
    add_bullets(
        s, 800, 458, 392, 122,
        [
            "题面：`0 ≤ a[i] < 2^{30}`（约 `10^{9}`）。",
            "若值域达 `10^{18}`，改 `k < 60` 并按题意取模！",
        ],
        size=18.5, space_after=12, line_spacing=1.36, bullet_color=T.TONES["amber"]["strong"],
    )
    add_chip(s, 800, 588, 392, 40, "30 个二进制位 → 全程无遗漏", tone="amber", size=17.0)
    _ftr(s, 23)


def slide_24_xor_contrib_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 按位独立拆贡献 (4/4)", "完整代码 (2/2)：逐位统计与防爆累加（行 14–25）")

    add_code_box(
        s, 64, 148, 688, XOR_CONTRIB_CODE[13:],
        title="xor_pair_sum.cpp (2/2)", hl_lines=[2, 6, 8],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=14, h=420, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 584, 688, 64,
        "核心句：`ans += 1LL * cnt0 * cnt1 * (1LL << k);`（防爆 `ll`）",
        tone="mint", size=17.5,
    )

    add_card(
        s, 776, 148, 440, 266,
        title="样例核对：`[3, 5, 6]`",
        tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.0,
    )
    add_table(
        s, 798, 204, 396, 144,
        ["位 k", "cnt0", "cnt1", "本位贡献"],
        [
            ["0", "1", "2", "2 × 1 = 2"],
            ["1", "1", "2", "2 × 2 = 4"],
            ["2", "1", "2", "2 × 4 = 8"],
        ],
        col_widths=[74, 84, 84, 154],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["white", "sky", "mint"],
        col_code=[True, True, True, True],
        header_size=18.0,
        cell_size=17.5,
    )
    add_rect(s, 798, 360, 396, 38, fill=T.WHITE, border=T.TONES["mint"]["border"], border_w=1.3, radius=9)
    add_text(
        s, 806, 360, 380, 38,
        "输出：**`14`**（与 `6 + 5 + 3 = 14` 一致 √）",
        size=17.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_card(
        s, 776, 432, 440, 216,
        title="代码细节与防爆自查",
        tone="white", radius=16, accent_left=T.PRIMARY, title_size=21.5,
    )
    add_bullets(
        s, 800, 488, 392, 144,
        [
            "**第 19 行**：`(a[i] >> k) & 1` 取第 `k` 位。",
            "**第 20 行**：`cnt0 = n - cnt1` 省分支。",
            "**第 21 行**：前置 `1LL` 强制转 64 位！",
        ],
        size=18.5, space_after=10, line_spacing=1.32,
    )
    _ftr(s, 24)


def slide_18_p1100_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题一 · 题面与拆解", "洛谷 P1100《高低位交换》：32 位半区移位合并")

    # 左侧：题面 + 样例 + unsigned 原因
    add_card(s, 64, 150, 464, 212, title="题目描述", tone="white", accent_top=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 86, 206, 420, 144,
        [
            "给非负整数 `n`（`0 ≤ n < 2^{32}`）。",
            "按 32 位拆为**高 16 位**与**低 16 位**。",
            "互换两半位置，输出新的十进制整数。",
        ],
        size=19.0, space_after=10, line_spacing=1.36,
    )

    add_card(s, 64, 376, 464, 132, title="数据范围与样例", tone="sky", radius=16, accent_top=T.PRIMARY_DARK, title_size=21.5)
    add_rect(s, 86, 430, 198, 60, fill=T.WHITE, border=T.CARD_BORDER, border_w=1.4, radius=10)
    add_text(s, 92, 434, 186, 52, "输入：`1314520`", size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, 290, 460, 314, 460, color=T.PRIMARY, width_px=2.2)
    add_rect(s, 320, 430, 186, 60, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.4, radius=10)
    add_text(s, 324, 434, 178, 52, "`249036820`", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 522, 464, 124, title="为何必开 `unsigned int`？", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=21.0)
    add_bullets(
        s, 86, 568, 420, 68,
        [
            "`int` 装不下 `≥ 2^{31}` 的输入数据。",
            "`unsigned int` 右移高位**严格补 0**！",
        ],
        size=18.0, space_after=6, line_spacing=1.30,
    )

    # 右侧：32 位高低半区拆分合并图解
    add_card(s, 552, 150, 664, 496, title="可视化：高 16 位与低 16 位互换（以 `1314520` 为例）", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22.0)

    add_text(s, 578, 204, 612, 26, "原数 `n`（32 位，不足 32 位高位补 0）：", size=18.5, color=T.TEXT_SUB, bold=True)
    add_rect(s, 578, 238, 300, 70, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=10)
    add_text(s, 578, 238, 300, 70, "高 16 位 (A)\n0x0014 = 20", size=19.0, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.26)
    add_rect(s, 890, 238, 300, 70, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=2.0, radius=10)
    add_text(s, 890, 238, 300, 70, "低 16 位 (B)\n0x0ED8 = 3800", size=19.0, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.26)

    add_text(s, 578, 318, 300, 26, "`lo = n << 16`（左移丢高位）", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 890, 318, 300, 26, "`hi = n >> 16`（右移补 0）", size=17.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 578, 352, 300, 56, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.8, radius=10)
    add_text(s, 578, 352, 300, 56, "B（新 · 高 16 位）", size=18.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 890, 352, 300, 56, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.4, radius=10)
    add_text(s, 890, 352, 300, 56, "16 个 0", size=18.0, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 578, 418, 300, 56, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.4, radius=10)
    add_text(s, 578, 418, 300, 56, "16 个 0", size=18.0, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 890, 418, 300, 56, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=10)
    add_text(s, 890, 418, 300, 56, "A（新 · 低 16 位）", size=18.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_line(s, 578, 486, 1190, 486, color=T.LINE, width_px=1.8)
    add_rect(s, 578, 496, 300, 56, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=10)
    add_text(s, 578, 496, 300, 56, "B：0x0ED8", size=19.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 890, 496, 300, 56, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=1.8, radius=10)
    add_text(s, 890, 496, 300, 56, "A：0x0014", size=19.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 578, 566, 612, 62,
        "按位或 `|`：**`ans = (n >> 16) | (n << 16);`**（`O(1)` 时空）",
        tone="mint", size=18.5,
    )
    _ftr(s, 25)


def slide_19_p1100_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 例题一 · 完整代码", "P1100：3 行位运算直接 AC")

    add_code_box(
        s, 64, 150, 588, P1100_CODE,
        title="P1100.cpp", hl_lines=[5, 7, 8, 9],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=14, h=414, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 580, 588, 62,
        "复杂度：时间 **`O(1)`**，空间 **`O(1)`**（零数组！）",
        tone="mint", size=19.5,
    )

    add_card(s, 680, 150, 536, 492, title="样例拆解：`1314520 → 249036820`", tone="white", accent_left=T.PRIMARY, title_size=23)
    add_table(
        s, 704, 212, 488, 294,
        ["步骤", "十六进制", "十进制"],
        [
            ["输入 n", "0x00140ED8", "1314520"],
            ["hi = n >> 16", "0x00000014", "20"],
            ["lo = n << 16", "0x0ED80000", "249036800"],
            ["ans = hi | lo", "0x0ED80014", "249036820"],
        ],
        col_widths=[174, 166, 148],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", "sky", "pink", "mint"],
        col_code=[True, True, True],
        header_size=19.0,
        cell_size=18.5,
    )
    add_callout(
        s, 704, 526, 488, 90,
        "验算：`3800 × 2^{16} + 20`\n`= 3800 × 65536 + 20 = 249036820`（AC）",
        tone="sky", size=18.5,
    )
    _ftr(s, 26)


def slide_20_p1469_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题二 · 题面与思路", "洛谷 P1469《找筷子》：异或消消乐降维打击")

    # 左侧：题面 + 极限限制 + 样例
    add_card(s, 64, 150, 472, 196, title="题目描述", tone="white", accent_top=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 86, 206, 428, 130,
        [
            "`n` 根筷子（`n` 为**奇数**），各有整数长度。",
            "除 **1 根落单**外，其余都**成对出现**。",
            "找出这根落单筷子的长度！",
        ],
        size=19.0, space_after=9, line_spacing=1.35,
    )

    add_card(s, 64, 360, 472, 174, title="极限限制（卡空间杀手锏！）", tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"], title_size=21.5)
    add_bullets(
        s, 86, 412, 428, 110,
        [
            "规模：**`1 ≤ n ≤ 10^{7}`**，空间：**仅 `4 MB`！**",
            "开 `int a[10^{7}]` 需 `40 MB`（**MLE**）。",
            "排序 `O(n log n)` 直接超时（**TLE**）。",
        ],
        size=18.5, space_after=7, line_spacing=1.34,
    )

    add_callout(
        s, 64, 548, 472, 98,
        "样例：`n = 5`，`[2, 2, 1, 3, 1]` → **`3`**\n需要：**零数组 `O(1)` 空间 + 单遍 `O(n)`**！",
        tone="amber", size=18.5,
    )

    # 右侧：异或消消乐推导
    add_card(s, 560, 150, 656, 496, title="思路：边读入边异或，成对自动抵消！", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22.5)

    add_callout(
        s, 588, 210, 600, 62,
        "初始化 **`ans = 0`**，每读入一个 `x` 执行 **`ans ^= x;`**",
        tone="mint", size=20.0,
    )

    add_array_strip(
        s, 0, 316, ["2", "2", "1", "3", "1"],
        cell_w=88, cell_h=64, gap=18,
        indices=["a[0]", "a[1]", "a[2]", "a[3]", "a[4]"],
        tones=["sky", "sky", "amber", "mint", "amber"],
        size=26, index_size=16,
        center_in=(560, 656),
    )

    add_rect(s, 588, 404, 600, 134, fill=T.SKY_TINT, border=T.CARD_BORDER, border_w=1.5, radius=14)
    add_text(
        s, 604, 418, 568, 106,
        "`2 ^ 2 ^ 1 ^ 3 ^ 1`\n"
        "`= (2 ^ 2) ^ (1 ^ 1) ^ 3`\n"
        "`= 0 ^ 0 ^ 3  =  3`（落单胜出！）",
        size=21.5, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_chip(s, 588, 564, 192, 48, "空间 `O(1)`", tone="mint", size=18.0)
    add_chip(s, 792, 564, 192, 48, "时间 `O(n)`", tone="sky", size=18.0)
    add_chip(s, 996, 564, 192, 48, "乱序照样消！", tone="violet", size=18.0)
    _ftr(s, 27)


def slide_21_p1469_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题二 · 完整代码", "P1469：零数组 `O(1)` 空间 + `scanf` 加速")

    add_code_box(
        s, 64, 148, 566, P1469_CODE,
        title="P1469.cpp", hl_lines=[5, 10],
        size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12, h=438, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 600, 566, 52,
        "`10^{7}` 级读入必用 **`scanf / printf`** 提速！",
        tone="amber", size=18.0,
    )

    add_card(s, 658, 148, 558, 504, title="逐步追踪：`[2, 2, 1, 3, 1]`", tone="white", accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_table(
        s, 682, 210, 510, 322,
        ["步数 i", "读入 x", "计算 `ans ^= x`", "二进制"],
        [
            ["0", "2", "0 ^ 2 = 2", "10"],
            ["1", "2", "2 ^ 2 = 0（2 消掉）", "00"],
            ["2", "1", "0 ^ 1 = 1", "01"],
            ["3", "3", "1 ^ 3 = 2", "10"],
            ["4", "1", "2 ^ 1 = 3（1 消掉）", "11"],
        ],
        col_widths=[84, 86, 240, 100],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "amber", "white", "white", "mint"],
        col_code=[True, True, False, True],
        header_size=19.0,
        cell_size=18.5,
    )
    add_callout(
        s, 682, 548, 510, 82,
        "最终输出 **`3`**！\n内存占用不到 1 KB，轻松通过 `4 MB` 限制！",
        tone="mint", size=19.0,
    )
    _ftr(s, 28)


def slide_22_subset_concept(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 进阶思维", "用一个整数 `mask` 表示整个集合的子集")

    add_card(s, 64, 152, 476, 488, title="把「选或不选」压进 0/1", tone="white", accent_top=T.PRIMARY, title_size=23)
    add_bullets(
        s, 88, 216, 428, 260,
        [
            "有 `n` 个物品（编号 `0..n-1`），用 `n` 位整数 `mask` 记录选法。",
            "第 `i` 位为 **`1`** → 选；为 **`0`** → 不选。",
            "`mask` 从 **`0`** 遍历到 **`(1 << n) - 1`**，即全部 **`2^{n}`** 个子集！",
        ],
        size=20.0, space_after=16, line_spacing=1.45,
    )
    add_callout(
        s, 88, 514, 428, 96,
        "判断第 `i` 个物品选没选：\n**`if ((mask >> i) & 1)`**",
        tone="violet", size=20.0,
    )

    add_card(s, 568, 152, 648, 488, title="`n = 3`（物品 `{A, B, C}`）全部 `2^{3} = 8` 个子集", tone="white", accent_top=T.TONES["mint"]["strong"], title_size=22)

    add_table(
        s, 586, 216, 300, 326,
        ["mask", "二进制", "子集"],
        [
            ["0", "000", "{}"],
            ["1", "001", "{A}"],
            ["2", "010", "{B}"],
            ["3", "011", "{A, B}"],
        ],
        col_widths=[94, 92, 114],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["slate", "white", "white", "sky"],
        col_code=[True, True, False],
        header_size=19.0,
        cell_size=19.0,
    )
    add_table(
        s, 898, 216, 300, 326,
        ["mask", "二进制", "子集"],
        [
            ["4", "100", "{C}"],
            ["5", "101", "{A, C}"],
            ["6", "110", "{B, C}"],
            ["7", "111", "{A,B,C}"],
        ],
        col_widths=[94, 92, 114],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["white", "mint", "sky", "violet"],
        col_code=[True, True, False],
        header_size=19.0,
        cell_size=19.0,
    )
    add_callout(
        s, 586, 560, 612, 56,
        "高位到低位对应 `C B A` → `mask = 5 (101)` 就是 **`{A, C}`**！",
        tone="sky", size=19.0,
    )
    _ftr(s, 29)


def slide_23_subset_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 子集枚举手推", "在 `{2, 5, 7}` 中找和为 `9` 的子集")

    cards = [
        ("mask = 3", ["0", "1", "1"], ["white", "sky", "sky"], "选 `a[0]=2`、`a[1]=5`\n和 = `2 + 5 = 7` ≠ 9", "sky"),
        ("mask = 5", ["1", "0", "1"], ["mint", "white", "mint"], "选 `a[0]=2`、`a[2]=7`\n和 = `2 + 7 = 9` → **命中！**", "mint"),
        ("mask = 6", ["1", "1", "0"], ["amber", "amber", "white"], "选 `a[1]=5`、`a[2]=7`\n和 = `5 + 7 = 12` ≠ 9", "amber"),
    ]
    for idx, (tit, bits, tones, desc, tone) in enumerate(cards):
        x = 64 + idx * 394
        add_card(s, x, 158, 366, 364, title=tit, tone="white", accent_top=T.TONES[tone]["strong"], title_size=24)
        add_text(s, x + 22, 218, 322, 28, "位下标 → 对应元素：", size=18.0, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
        add_array_strip(
            s, 0, 290, bits,
            cell_w=82, cell_h=66, gap=14,
            indices=["a[2]=7", "a[1]=5", "a[0]=2"],
            tones=tones, size=28, index_size=16,
            center_in=(x, 366),
        )
        add_rect(s, x + 24, 386, 318, 110, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.5, radius=12)
        add_text(
            s, x + 32, 396, 302, 90, desc,
            size=19.5, color=T.TONES[tone]["text"], bold=(tone == "mint"),
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.46,
        )

    add_callout(
        s, 64, 548, T.CONTENT_W, 92,
        "全部 8 个 `mask = 0..7` 检查完，只有 **`mask = 5 (101)`** 满足和为 `9`，答案 `ans = 1`！\n"
        "比起递归 DFS，二进制枚举**无需回溯、代码短、极不容易写错**。",
        tone="sky", size=20.0,
    )
    _ftr(s, 30)


def slide_24_subset_code_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 子集枚举代码 (1/2)", "读入数组与外层 `mask` 枚举（行 1–12）")

    add_code_box(
        s, 64, 148, 710, SUBSET_CODE[:12],
        title="subset_sum.cpp (1/2)", hl_lines=[2, 12],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=14, start_ln=1, h=420, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 586, 710, 60,
        "注意第 12 行：`1 << n` 要用括号括住；若 `n = 30` 则须用 `1LL << n`！",
        tone="sky", size=18.5,
    )

    # 右侧：双卡片紧凑堆叠，消除中间空白
    add_card(s, 802, 148, 414, 224, title="数组与循环剖析", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.0)
    add_bullets(
        s, 824, 200, 370, 156,
        [
            "数组 **`a[Maxn+5]`**（`Maxn=20`，`100B`）",
            "`1 << 20 = 1,048,576` 约 `10^{6}` 个子集。",
            "外层 `mask` 从 `0` 遍历到 `2^{n} - 1`。",
        ],
        size=18.5, space_after=10, line_spacing=1.36,
    )

    add_card(s, 802, 384, 414, 262, title="规模上限实测表", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.0)
    add_table(
        s, 824, 434, 370, 144,
        ["n", "n × 2^{n}", "状态"],
        [
            ["18", "约 4.7 × 10^{6}", "瞬过 AC"],
            ["20", "约 2.1 × 10^{7}", "稳过 AC"],
            ["25", "约 8.4 × 10^{8}", "超时 TLE"],
        ],
        col_widths=[64, 174, 132],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "sky", "pink"],
        col_code=[True, False, False],
        header_size=18.0,
        cell_size=17.5,
    )
    add_rect(s, 824, 590, 370, 42, fill=T.WHITE, border=T.TONES["amber"]["border"], border_w=1.3, radius=9)
    add_text(
        s, 832, 590, 354, 42,
        "经验线：**`n ≤ 20`** 稳过；更大换 DP / 折半",
        size=17.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 31)


def slide_25_subset_code_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 子集枚举代码 (2/2)", "内层检查第 `i` 位与求和统计（行 13–23）")

    add_code_box(
        s, 64, 148, 710, SUBSET_CODE[12:],
        title="subset_sum.cpp (2/2)", hl_lines=[4, 5],
        size_px=19.0, line_h_px=29.5, head_h=36, pad_y=14, start_ln=13, h=400, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 566, 710, 80,
        "小技巧：若题目要求**恰好选 `k` 个物品**，在外层加一句：\n**`if (__builtin_popcount(mask) != k) continue;`**",
        tone="violet", size=18.5,
    )

    add_card(s, 802, 148, 414, 198, title="复杂度与关键句", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.0)
    add_bullets(
        s, 824, 202, 370, 134,
        [
            "时间复杂度：**`O(n × 2^{n})`**",
            "空间复杂度：**`O(n)`**",
            "判选法：`(mask >> i) & 1`",
        ],
        size=19.0, space_after=10, line_spacing=1.35,
    )

    add_card(s, 802, 362, 414, 284, title="样例核对：`n=3, target=9`", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=21.5)
    add_text(
        s, 824, 412, 370, 26,
        "输入：`2 5 7`（位 0→2，位 1→5，位 2→7）",
        size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_table(
        s, 824, 446, 370, 136,
        ["mask", "选中集合", "总和"],
        [
            ["3 (011)", "{2, 5}", "7"],
            ["5 (101)", "{2, 7}", "9 (命中)"],
            ["6 (110)", "{5, 7}", "12"],
        ],
        col_widths=[118, 132, 120],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["white", "mint", "white"],
        col_code=[True, False, True],
        header_size=18.0,
        cell_size=17.5,
    )
    add_rect(s, 824, 592, 370, 42, fill=T.WHITE, border=T.TONES["mint"]["border"], border_w=1.3, radius=9)
    add_text(
        s, 832, 592, 354, 42,
        "输出：**`1`**（仅 `mask = 5` 满足）",
        size=18.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    _ftr(s, 32)


def slide_26_submask_template(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 拓展模板", "枚举 `mask` 的全部非空子集（衔接状压 DP）")

    add_code_box(
        s, 64, 152, 604,
        [
            "// 枚举 mask 的所有非空子集 sub",
            "for (int sub = mask; sub > 0; sub = (sub - 1) & mask)",
            "{",
            "    // 这里处理当前子集 sub",
            "}",
            "// 若还要枚举空集 0，循环外单独处理即可",
        ],
        title="submask.cpp", hl_lines=[2],
        size_px=17.5, line_h_px=28.0, head_h=36, pad_y=14, show_ln=False, h=242, title_size=CODE_TITLE_SZ,
    )
    add_card(s, 64, 418, 604, 224, title="为什么这么神奇？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 90, 474, 552, 146,
        [
            "`sub - 1` 把最低位的 `1` 借位成 `0`，后面变 `1`。",
            "再 **`& mask`**：自动把不属于 `mask` 的位全部抹成 `0`！",
            "总枚举次数之和：**`O(3^{n})`**（第 27 讲状压 DP 常用）。",
        ],
        size=19.0, space_after=10, line_spacing=1.40,
    )

    add_card(s, 690, 152, 526, 490, title="手推：`mask = 5 (101)` 非空子集", tone="white", accent_top=T.TONES["violet"]["strong"], title_size=22)
    add_table(
        s, 710, 214, 486, 294,
        ["当前 sub", "sub-1", "(sub-1) & 101", "选中"],
        [
            ["101 (5)", "100", "100 (4)", "{0, 2}"],
            ["100 (4)", "011", "001 (1)", "{2}"],
            ["001 (1)", "000", "000 (停)", "{0}"],
        ],
        col_widths=[110, 96, 188, 92],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["violet", "sky", "mint"],
        col_code=[True, True, True, False],
        header_size=18.5,
        cell_size=18.5,
    )
    add_callout(
        s, 710, 530, 486, 86,
        "严格递减：`101 → 100 → 001`（不重不漏）\n不浪费时间检查不属于 `mask` 的无关位！",
        tone="violet", size=18.5,
    )
    _ftr(s, 33)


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
            size=17.0 if not is_code else 16.5,
            color=body_c, bold=(lbl == "自检口诀"),
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
            latin_family=T.F_CODE if is_code else T.F_CN,
            code_color=body_c,
        )


def slide_27_pitfalls_1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑清单 (1/2)", "写位运算必查的前 3 个高频错误")

    pitfalls = [
        ("01", "优先级忘加括号", "`==` 和 `+ -` 比位运算更先算", "`if (x & 1 == 0)`", "`if ((x & 1) == 0)`", "只要有位运算，一律加括号！", "sky"),
        ("02", "`1 << 31` 溢出", "字面量 `1` 默认是 32 位 `int`", "`long long x = 1 << 35;`", "`long long x = 1LL << 35;`", "移位超过 30 位必写 `1LL`！", "amber"),
        ("03", "有符号右移补 1", "负数右移高位通常补符号位 `1`", "`int n; ans = n >> 16;`", "`unsigned int n; // 补 0`", "高低位拼接务必开 `unsigned`！", "violet"),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 152, cw, 412, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "检查口诀：**括号加满  ·  超 30 位用 `1LL`  ·  拼接用 `unsigned`！**",
        tone="sky", size=20.5,
    )
    _ftr(s, 34)


def slide_28_pitfalls_2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 避坑清单 (2/2)", "写位运算必查的后 3 个高频错误")

    pitfalls = [
        ("04", "混淆 `&` 与 `&&`", "`&` 算按位值（`2 & 1 = 0`）", "`if (a & b) // 2&1→0`", "`if (a && b) // 2&&1→真`", "条件「并且」务必打两个 `&`！", "sky"),
        ("05", "同变量异或清零", "同地址时 `a ^= a` 直接清成 `0`", "`a ^= b; b ^= a; a ^= b;`", "`swap(a, b);`", "交换永远直接写 `swap(a, b)`！", "amber"),
        ("06", "子集枚举超 `n=20`", "`O(n × 2^{n})` 到 `n=25` 已超时", "`n = 25: m < (1 << n)`", "`n ≤ 20: m < (1 << n)`", "超 `n = 20` 换 DP 或折半搜索！", "mint"),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 152, cw, 412, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "提交前 10 秒自检：数据范围多大？有没有负数？有没有少打括号？",
        tone="amber", size=20.5,
    )
    _ftr(s, 35)


def slide_29_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 总结与刷题", "本讲核心复盘 & 课后阶梯刷题清单")

    add_card(s, 64, 152, 560, 404, title="一定要带走的 3 个核心", tone="white", accent_left=T.PRIMARY, title_size=23)
    takeaways = [
        ("01", "补码与四件套", "理解 `-x = ~x + 1`，位运算**一律加括号**。", "sky"),
        ("02", "`lowbit` 与异或", "`x & (-x)` 取最低位 1；前缀异或与按位拆贡献。", "mint"),
        ("03", "二进制枚举子集", "`mask` 在 `[0, 2^{n}-1]`，衔接状压 DP。", "violet"),
    ]
    for idx, (num, tit, desc, tone) in enumerate(takeaways):
        yy = 212 + idx * 112
        rh = add_badge_title_row(
            s, 90, yy, 508, num, tit,
            tone=tone, r=19, num_size=17, title_size=22.5,
        )
        add_text(s, 142, yy + rh + 6, 456, 56, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.40)

    add_card(s, 656, 152, 560, 404, title="课后阶梯刷题（洛谷）", tone="white", accent_left=T.TONES["amber"]["strong"], title_size=23)
    add_table(
        s, 680, 212, 512, 316,
        ["题号", "题目名称", "巩固重点"],
        [
            ["P1100", "高低位交换", "移位与 `unsigned int`"],
            ["P1469", "找筷子", "异或消消乐 `O(1)` 空间"],
            ["P5657", "格雷码", "二进制规律与 `ull`"],
            ["P1036", "选数", "用 `mask` 枚举子集"],
        ],
        col_widths=[108, 144, 260],
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
        header_size=19.5,
        cell_size=18.5,
    )

    add_callout(
        s, 64, 578, T.CONTENT_W, 70,
        "下一讲 · 第 4 讲《枚举优化与高精度运算》：减少枚举维度 · 高精度加减乘除",
        tone="sky", size=20.5,
    )
    _ftr(s, 36)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = new_deck()
    slide_01_cover(prs)
    slide_02_roadmap(prs)
    slide_03_binary_switches(prs)
    slide_04_twos_complement(prs)
    slide_05_twos_ring(prs)
    slide_05_ops_part1(prs)
    slide_06_ops_part2(prs)
    slide_07_bitwise_trace(prs)
    slide_08_shift_visual(prs)
    slide_09_shift_pitfalls(prs)
    slide_10_four_tricks_1(prs)
    slide_11_four_tricks_2(prs)
    slide_12_lowbit_proof(prs)
    slide_13_lowbit_apps(prs)
    slide_14_lowbit_code_1(prs)
    slide_15_lowbit_code_2(prs)
    slide_16_xor_props(prs)
    slide_17_xor_missing(prs)
    slide_19_xor_prefix_diagram(prs)
    slide_20_xor_prefix_code(prs)
    slide_21_xor_contrib_matrix(prs)
    slide_22_xor_contrib_pair(prs)
    slide_23_xor_contrib_code_1(prs)
    slide_24_xor_contrib_code_2(prs)
    slide_18_p1100_idea(prs)
    slide_19_p1100_code(prs)
    slide_20_p1469_idea(prs)
    slide_21_p1469_code(prs)
    slide_22_subset_concept(prs)
    slide_23_subset_trace(prs)
    slide_24_subset_code_1(prs)
    slide_25_subset_code_2(prs)
    slide_26_submask_template(prs)
    slide_27_pitfalls_1(prs)
    slide_28_pitfalls_2(prs)
    slide_29_summary(prs)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
