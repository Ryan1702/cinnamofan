"""生成第 15 讲 PPTX：倍增思想与 ST 表（CinnamoFan 天空浅蓝白主题，35 页课堂投影大字版）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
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

TOTAL = 35
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 15 讲"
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

GCD_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int st[Maxn + 5][20], lg[Maxn + 5];",
    "int Gcd(int a, int b)",
    "{",
    "    return b == 0 ? a : Gcd(b, a % b);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> st[i][0];",
    "    for (int i = 2; i <= n; i++)",
    "        lg[i] = lg[i >> 1] + 1;",
    "    for (int j = 1; j <= lg[n]; j++)",
    "        for (int i = 1; i + (1 << j) - 1 <= n; i++)",
    "            st[i][j] = Gcd(st[i][j - 1],",
    "                           st[i + (1 << (j - 1))][j - 1]);",
    "    while (m--)",
    "    {",
    "        int l, r;",
    "        cin >> l >> r;",
    "        int k = lg[r - l + 1];",
    "        int p = r - (1 << k) + 1;",
    "        cout << Gcd(st[l][k], st[p][k]) << '\\n';",
    "    }",
    "    return 0;",
    "}",
]


def _next_shape_id(slide):
    max_id = 1
    for el in slide.shapes._spTree.iter():
        if el.tag.endswith("}cNvPr"):
            try:
                max_id = max(max_id, int(el.get("id", "0")))
            except ValueError:
                pass
    return max_id + 1


def _add_curved_arrow(slide, x1, y1, x2, y2, peak_h, color=T.PRIMARY, width_px=2.8, dash=False):
    """原生 OpenXML 三次贝塞尔弧形跳跃箭头（严格无阴影、无裁剪，起点->终点向上拱起）."""
    dx = x2 - x1
    cp_off = peak_h / 0.75
    box_x = min(x1, x2)
    box_y = min(y1, y2) - cp_off
    box_w = max(2.0, abs(dx))
    box_h = max(2.0, max(y1, y2) - box_y)

    p0x = int(round((x1 - box_x) * T.EMU_PER_PX))
    p0y = int(round((y1 - box_y) * T.EMU_PER_PX))
    p1x = int(round((x1 + 0.18 * dx - box_x) * T.EMU_PER_PX))
    p1y = int(round((y1 - cp_off - box_y) * T.EMU_PER_PX))
    p2x = int(round((x2 - 0.18 * dx - box_x) * T.EMU_PER_PX))
    p2y = int(round((y2 - cp_off - box_y) * T.EMU_PER_PX))
    p3x = int(round((x2 - box_x) * T.EMU_PER_PX))
    p3y = int(round((y2 - box_y) * T.EMU_PER_PX))
    w_emu = int(round(box_w * T.EMU_PER_PX))
    h_emu = int(round(box_h * T.EMU_PER_PX))
    lw_emu = int(round(width_px * T.EMU_PER_PX))
    c_hex = color.lstrip("#")
    dash_xml = '<a:prstDash val="dash"/>' if dash else '<a:prstDash val="solid"/>'
    sid = _next_shape_id(slide)

    shp_xml = (
        f'<p:sp {nsdecls("p", "a")}>'
        f'  <p:nvSpPr>'
        f'    <p:cNvPr id="{sid}" name="CurvedArrow {sid}"/>'
        f'    <p:cNvSpPr/>'
        f'    <p:nvPr/>'
        f'  </p:nvSpPr>'
        f'  <p:spPr>'
        f'    <a:xfrm>'
        f'      <a:off x="{int(round(box_x * T.EMU_PER_PX))}" y="{int(round(box_y * T.EMU_PER_PX))}"/>'
        f'      <a:ext cx="{w_emu}" cy="{h_emu}"/>'
        f'    </a:xfrm>'
        f'    <a:custGeom>'
        f'      <a:avLst/>'
        f'      <a:gdLst/>'
        f'      <a:ahLst/>'
        f'      <a:cxnLst/>'
        f'      <a:rect l="0" t="0" r="{w_emu}" b="{h_emu}"/>'
        f'      <a:pathLst>'
        f'        <a:path w="{w_emu}" h="{h_emu}" fill="none">'
        f'          <a:moveTo><a:pt x="{p0x}" y="{p0y}"/></a:moveTo>'
        f'          <a:cubicBezTo>'
        f'            <a:pt x="{p1x}" y="{p1y}"/>'
        f'            <a:pt x="{p2x}" y="{p2y}"/>'
        f'            <a:pt x="{p3x}" y="{p3y}"/>'
        f'          </a:cubicBezTo>'
        f'        </a:path>'
        f'      </a:pathLst>'
        f'    </a:custGeom>'
        f'    <a:noFill/>'
        f'    <a:ln w="{lw_emu}" cap="rnd">'
        f'      <a:solidFill><a:srgbClr val="{c_hex}"/></a:solidFill>'
        f'      {dash_xml}'
        f'      <a:tailEnd type="triangle" w="med" len="med"/>'
        f'    </a:ln>'
        f'    <a:effectLst/>'
        f'  </p:spPr>'
        f'</p:sp>'
    )
    el = parse_xml(shp_xml)
    slide.shapes._spTree.append(el)
    return el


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
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(84), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 15 讲", tone="sky", size=17)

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

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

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
    add_chip(s, 768, 534, 412, 40, "配套：P3865 · P2880 · 区间 GCD", tone="amber", size=16.5)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？", kicker_size=18, title_size=38)

    cards = [
        ("01", "通用倍增跳表 `f[u][k]`", "把跳 13 步拆成 `+8 + 4 + 1`，\n衔接第 19 讲 LCA 与 `P4155`。", "sky", 64, 156),
        ("02", "幂等律与适用边界", "彻底分清为何 `max/min/gcd`\n能重叠覆盖，而 `sum` 不行。", "violet", 656, 156),
        ("03", "`st[i][j]` 建表与查询", "对半合并预处理 `O(n log n)`，\n配合 `lg[]` 实现 **`O(1)`** 查询。", "mint", 64, 352),
        ("04", "RMQ 与区间 GCD 实战", "P3865 单表最值、P2880 双表极差，\n外加完整区间 `gcd` ST 表代码。", "amber", 656, 352),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 24, y + 22, 512, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 78, 456, 78, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.38)

    add_callout(
        s, 64, 556, 1152, 86,
        "知识脉络：**前缀和**（第 7 讲）搞定区间**求和** `O(1)` → **ST 表**（本讲）搞定静态区间**最值 / GCD**！\n文末附**倍增全景路线图**，串联快速幂 → 跳表 → ST 表 → LCA → 环形倍增 → 后缀数组。",
        tone="sky", size=19.8,
    )
    add_footer(s, 2, TOTAL, LABEL, size=15)


def slide_03_binary_lifting_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 倍增直觉", "从节点 1 跳 13 步到节点 14，怎么跳最快？", kicker_size=18, title_size=38)

    # 主图卡：节点链 1 -> 2 -> ... -> 14 + 三条彩色弧形跳跃箭头
    add_card(s, 64, 144, 1152, 306, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 88, 158, 1104, 30,
        "规定每次只能沿链跳 **`1, 2, 4, 8, ...`**（`2^{k}` 步），用弧形跳跃把 13 步拆成 **3 跳**：",
        size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    x0 = 114
    step = 81.0
    cy = 370.0
    r = 18.0
    xs = {i: x0 + (i - 1) * step for i in range(1, 15)}

    # 第 1 层：短链箭头 i -> i+1（位于节点底层两侧净空）
    for i in range(1, 14):
        add_arrow(s, xs[i] + r + 2, cy, xs[i + 1] - r - 2, cy, color="#B9D7FA", width_px=2.0)

    # 第 2 层：三条不同颜色原生矢量弧形跳跃箭头（从圆顶上方起止，零穿透）
    arcs = [
        (1, 9, 102, "+8 (= 2^{3})", "sky", 142, 0),
        (9, 13, 70, "+4 (= 2^{2})", "mint", 142, 0),
        (13, 14, 42, "+1 (= 2^{0})", "amber", 124, -14),
    ]
    for u, v, peak_h, lbl, tone, cw, dx_chip in arcs:
        col = T.TONES[tone]["strong"]
        _add_curved_arrow(s, xs[u], cy - r - 2, xs[v], cy - r - 2, peak_h, color=col, width_px=3.0)
        mid_x = (xs[u] + xs[v]) / 2.0 + dx_chip
        chip_x = max(80.0, min(1200.0 - cw, mid_x - cw / 2.0))
        chip_y = (cy - r - 2) - peak_h - 34
        add_chip(s, chip_x, chip_y, cw, 28, lbl, tone=tone, size=16)

    # 第 3 层：前景节点圆 1..14
    key_nodes = {1: "slate", 9: "sky", 13: "mint", 14: "amber"}
    for i in range(1, 15):
        if i in key_nodes:
            tn = T.TONES[key_nodes[i]]
            add_circle(s, xs[i], cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.4)
            tcol = tn["text"]
            is_b = True
        else:
            add_circle(s, xs[i], cy, r - 1.5, fill=T.WHITE, border="#B9D7FA", border_w=1.5)
            tcol = T.TEXT_SUB
            is_b = False
        add_text(
            s, xs[i] - r, cy - r, 2 * r, 2 * r, str(i),
            size=16.5 if is_b else 16, color=tcol, bold=is_b,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
        )

    add_text(
        s, 88, 404, 1104, 30,
        "轨迹：**`1`**  →(+8)→  **`9`**  →(+4)→  **`13`**  →(+1)→  **`14`**    ·    步数总和 `8 + 4 + 1 = 13`",
        size=19, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 下左：二进制拆分卡
    add_card(s, 64, 466, 568, 108, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(
        s, 88, 478, 520, 28,
        "本质是二进制拆分：`13 = (1101)_{2} = 8 + 4 + 1`",
        size=18.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE,
    )
    bit_specs = [
        ("2^{3}: 1 跳", "sky"),
        ("2^{2}: 1 跳", "mint"),
        ("2^{1}: 0 跳过", "slate"),
        ("2^{0}: 1 跳", "amber"),
    ]
    bx = 88
    for btxt, btone in bit_specs:
        add_chip(s, bx, 518, 120, 36, btxt, tone=btone, size=16)
        bx += 132

    # 下右：对应 f[u][k] 跳转
    add_card(s, 648, 466, 568, 108, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(
        s, 672, 478, 520, 28,
        "用跳表 **`f[u][k]`**（从 `u` 跳 `2^{k}` 步的终点）查询：",
        size=18.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE,
    )
    add_text(
        s, 672, 516, 520, 40,
        "`f[1][3] = 9`  →  `f[9][2] = 13`  →  `f[13][0] = 14`",
        size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, latin_family=T.F_CODE,
    )

    add_callout(
        s, 64, 590, 1152, 62,
        "倍增一句话：**预处理“走 `2^{k}` 步”的终点 `f[u][k]`，任意 `step` 最多只需 `log_{2}(step)` 次跳跃！**",
        tone="sky", size=20,
    )
    add_footer(s, 3, TOTAL, LABEL, size=15)


def slide_04_lifting_table_visual(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 跳表倍增建表", "如何合成 `f[u][k]`？两次 `2^{k-1}` 拼出 `2^{k}`", kicker_size=18, title_size=38)

    # 顶部：节点 1..9 演示 f[1][3] = f[f[1][2]][2]
    add_card(s, 64, 140, 1152, 222, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    x0 = 144
    step = 124.0
    cy = 308.0
    r = 19.0
    xs = {i: x0 + (i - 1) * step for i in range(1, 10)}

    for i in range(1, 9):
        add_arrow(s, xs[i] + r + 3, cy, xs[i + 1] - r - 3, cy, color="#B9D7FA", width_px=2.2)

    # 两段下半弧 + 一段大上弧（Z 序位于节点下方）
    _add_curved_arrow(s, xs[1], cy - r - 2, xs[9], cy - r - 2, 106, color=T.TONES["violet"]["strong"], width_px=3.0)
    _add_curved_arrow(s, xs[1], cy - r - 2, xs[5], cy - r - 2, 42, color=T.TONES["sky"]["strong"], width_px=2.8)
    _add_curved_arrow(s, xs[5], cy - r - 2, xs[9], cy - r - 2, 42, color=T.TONES["mint"]["strong"], width_px=2.8)

    add_chip(s, (xs[1] + xs[9]) / 2 - 140, 148, 280, 28, "f[1][3] = 9  (跳 8 = 2^{3} 步)", tone="violet", size=16)
    add_chip(s, (xs[1] + xs[5]) / 2 - 110, 214, 220, 26, "f[1][2] = 5  (+4 步)", tone="sky", size=16)
    add_chip(s, (xs[5] + xs[9]) / 2 - 110, 214, 220, 26, "f[5][2] = 9  (+4 步)", tone="mint", size=16)

    hl_map = {1: "slate", 5: "sky", 9: "violet"}
    for i in range(1, 10):
        if i in hl_map:
            tn = T.TONES[hl_map[i]]
            add_circle(s, xs[i], cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.4)
            tcol, is_b = tn["text"], True
        else:
            add_circle(s, xs[i], cy, r - 1.5, fill=T.WHITE, border="#B9D7FA", border_w=1.5)
            tcol, is_b = T.TEXT_SUB, False
        add_text(
            s, xs[i] - r, cy - r, 2 * r, 2 * r, str(i),
            size=17 if is_b else 16, color=tcol, bold=is_b,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0,
        )

    add_text(
        s, 88, 333, 1104, 24,
        "核心递推：**`f[1][3] = f[ f[1][2] ][2] = f[5][2] = 9`**（先跳 4 步到 `5`，再从 `5` 跳 4 步到 `9`）",
        size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 左下：节点 1 的跳表值（预留充足底边距，防止表格默认行高溢出）
    add_card(s, 64, 376, 560, 208, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 88, 386, 512, 26, "示例：起点 `u = 1` 的跳表值", size=19, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    t_left = add_table(
        s, 88, 415, 512, 134,
        headers=["`k`", "步长 `2^{k}`", "递推来源", "`f[1][k]`"],
        rows=[
            ["`0`", "`1`", "直接后继", "**`2`**"],
            ["`1`", "`2`", "`f[f[1][0]][0]`", "**`3`**"],
            ["`2`", "`4`", "`f[f[1][1]][1]`", "**`5`**"],
            ["`3`", "`8`", "`f[f[1][2]][2]`", "**`9`**"],
        ],
        col_widths=[72, 116, 206, 118],
        header_size=16.5, cell_size=16.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "sky", "violet"],
    )

    # 右下：跳 13 步逐位执行跟踪
    add_card(s, 648, 376, 568, 208, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 672, 386, 520, 26, "示例：查询 `u = 1, step = 13 (1101)_{2}`", size=19, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    t_right = add_table(
        s, 672, 415, 520, 134,
        headers=["`k`", "第 `k` 位", "动作", "当前 `u`"],
        rows=[
            ["`3`", "`1`", "`u = f[1][3]` (+8)", "**`9`**"],
            ["`2`", "`1`", "`u = f[9][2]` (+4)", "**`13`**"],
            ["`1`", "`0`", "该位为 0，跳过", "`13`"],
            ["`0`", "`1`", "`u = f[13][0]` (+1)", "**`14`**"],
        ],
        col_widths=[72, 106, 234, 108],
        header_size=16.5, cell_size=16.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", None, "amber"],
    )
    # 略微收紧这两张紧凑 5 行表的上下内边距，确保真实渲染高度严格留在卡片内
    for tbl_gf in (t_left, t_right):
        for r_idx, row in enumerate(tbl_gf.table.rows):
            row.height = T.px(32 if r_idx == 0 else 28)
            for cell in row.cells:
                cell.margin_top = T.px(3)
                cell.margin_bottom = T.px(3)

    add_callout(
        s, 64, 598, 1152, 56,
        "小提示：预处理必须**外层枚举 `k`、内层枚举 `u`**，保证算 `k` 层时第 `k - 1` 层已全部就绪！",
        tone="amber", size=19.5,
    )
    add_footer(s, 4, TOTAL, LABEL, size=15)


def slide_05_binary_lifting_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 通用跳表模板", "10 行通用 `f[u][k]` 核心模板与进阶衔接", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 690,
        [
            "// f[u][k]: 从 u 出发跳 2^k 步后的位置",
            "for (int k = 1; k <= maxK; k++)",
            "    for (int u = 1; u <= n; u++)",
            "        f[u][k] = f[f[u][k - 1]][k - 1];",
            "int u = 1, step = 13;",
            "for (int k = maxK; k >= 0; k--)",
            "    if ((step >> k) & 1)",
            "        u = f[u][k];",
            "// 结果: u = 14 (1 -> 9 -> 13 -> 14)",
            "// 约定 f[0][k] = 0 防止越界访问",
        ],
        title="lifting_template.cpp", hl_lines=[4, 7, 8],
        size_px=18.0, line_h_px=31.0, head_h=36, pad_y=14, show_ln=True, title_size=16, h=384,
    )

    _add_dual_cards(
        s, 776, 148, 440, 384, 18,
        ("1", "衔接第 19 讲：树上 LCA", [
            "将 `f[u][k]` 改为 `fa[u][k]`。",
            "表示节点 `u` 向上 `2^{k}` 层祖先。",
            "对齐深度后齐跳，`O(log n)` 求 LCA！",
        ], "violet"),
        ("2", "衔接进阶：环形 `P4155`", [
            "破环成链后建贪心下一跳表。",
            "`f[i][k]` 存连续选 `2^{k}` 段终点。",
            "同样套用此 10 行骨架过关！",
        ], "amber"),
        title_size=21.5, body_size=19,
    )

    add_callout(
        s, 64, 554, 1152, 92,
        "万能迁移心法：**`f[u][k] = f[f[u][k - 1]][k - 1]`** 把“跳 `2^{k}` 步”拆成两次“跳 `2^{k-1}` 步”！\n只需换掉初值 `f[u][0]` 的含义（链后继 / 树父亲 / 下一段区间），就打通了整套倍增题型。",
        tone="sky", size=19.8,
    )
    add_footer(s, 5, TOTAL, LABEL, size=15)


def slide_06_lifting_family(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 倍增算法家族", "学透倍增，打通一整套竞赛算法全家桶", kicker_size=18, title_size=38)

    add_table(
        s, 64, 154, 1152, 360,
        headers=["算法 / 结构", "预处理什么 `2^{k}` 信息？", "查询怎么拼？", "单次查询"],
        rows=[
            ["快速幂（第 6 讲）", "`a^{1}, a^{2}, a^{4}, a^{8}, ...`", "按指数 `b` 二进制位连乘", "`O(log b)`"],
            ["**ST 表（本讲）**", "`[i, i+2^{j}-1]` 区间最值 / `gcd`", "**两段重叠区间直接合并**", "**`O(1)` / `O(log V)`**"],
            ["树上倍增 LCA（第 19 讲）", "`fa[u][k]` = 向上 `2^{k}` 步祖先", "对齐深度后从高位齐跳", "`O(log n)`"],
            ["环形区间倍增（`P4155`）", "`f[i][k]` = 贪心跳 `2^{k}` 段终点", "从高位试探未覆盖圈长", "`O(log n)`"],
            ["后缀数组倍增（Stage 6）", "长为 `2^{k}` 子串排名 `rk[]`", "双关键字排序倍增至 `n`", "建表 `O(n log n)`"],
        ],
        col_widths=[292, 366, 304, 190],
        header_size=19, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "violet", "amber", None],
    )

    add_callout(
        s, 64, 540, 1152, 102,
        "惊喜对比：普通倍增查询需拆成 `log n` 段，复杂度 `O(log n)`；\n**ST 表**利用 `max / min / gcd` 允许重叠的幂等律，**只需 2 段就能盖满区间！**",
        tone="mint", size=20.2,
    )
    add_footer(s, 6, TOTAL, LABEL, size=15)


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
        "`n × m` 约 `2 × 10^{11}` 次比较，**必 TLE！**",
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
    add_footer(s, 7, TOTAL, LABEL, size=15)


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
    add_footer(s, 8, TOTAL, LABEL, size=15)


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
    add_footer(s, 9, TOTAL, LABEL, size=15)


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
    add_footer(s, 10, TOTAL, LABEL, size=15)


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
    add_footer(s, 11, TOTAL, LABEL, size=15)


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
        "空间核算：P3865 开 `st[100005][20]` 共约 `2 × 10^{6}` 个 `int` 约 **`8 MB`**，\n远低于常见 128 MB / 512 MB 内存限制，开多 1~2 层完全没压力！",
        tone="mint", size=20.5,
    )
    add_footer(s, 12, TOTAL, LABEL, size=15)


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
    add_footer(s, 13, TOTAL, LABEL, size=15)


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
    add_footer(s, 14, TOTAL, LABEL, size=15)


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
    add_footer(s, 15, TOTAL, LABEL, size=15)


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
    add_footer(s, 16, TOTAL, LABEL, size=15)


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
    add_footer(s, 17, TOTAL, LABEL, size=15)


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
    add_footer(s, 18, TOTAL, LABEL, size=15)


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
    add_footer(s, 19, TOTAL, LABEL, size=15)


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
    add_footer(s, 20, TOTAL, LABEL, size=15)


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
    add_footer(s, 21, TOTAL, LABEL, size=15)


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
    add_footer(s, 22, TOTAL, LABEL, size=15)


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
    add_footer(s, 23, TOTAL, LABEL, size=15)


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
    add_footer(s, 24, TOTAL, LABEL, size=15)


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
    add_footer(s, 25, TOTAL, LABEL, size=15)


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
    add_footer(s, 26, TOTAL, LABEL, size=15)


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
    add_footer(s, 27, TOTAL, LABEL, size=15)


def slide_28_gcd_build(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 拓展：区间 GCD (1/4)", "为何 `gcd` 能用 ST 表？建表手推演示", kicker_size=18, title_size=38)

    # 顶部：幂等律核心依据
    add_card(s, 64, 142, 1152, 108, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(
        s, 90, 152, 1100, 34,
        "核心依据：**`gcd` 满足结合律与幂等律** — `gcd(a, a) = a`（元素重复参与不影响最大公约数）！",
        size=20, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE,
    )
    gx = 90
    for txt, tone in [
        ("gcd(12, 12) = 12", "white"),
        ("gcd(18, 18) = 18", "white"),
        ("gcd(6, 6) = 6", "white"),
        ("属可重复贡献问题 √", "sky"),
    ]:
        cw = 228 if "√" in txt else 206
        add_chip(s, gx, 198, cw, 34, txt, tone=tone, size=16.5)
        gx += cw + 18

    # 中部：[12, 18, 24, 36, 9] ST 表构建图（j = 0, 1, 2）
    add_card(s, 64, 266, 1152, 308, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 88, 278, 1104, 28,
        "样例数组 **`a[1..5] = [12, 18, 24, 36, 9]`** 的区间 `gcd` ST 表构建（逐层对半求 `gcd`）：",
        size=18.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    cell_w = 160
    gap = 16
    left_x = 248
    row_meta = [
        ("j = 0 (长 1)", 324, T.TEXT_MUTED),
        ("j = 1 (长 2)", 400, T.TONES["sky"]["text"]),
        ("j = 2 (长 4)", 492, T.TONES["mint"]["text"]),
    ]
    for rtxt, ry, rcol in row_meta:
        add_text(s, 80, ry, 152, 42, rtxt, size=17.5, color=rcol, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 先画合并箭头（从下子行 st[1][1] 与 st[3][1] 垂直无遮挡指向 st[1][2]）
    add_arrow(s, left_x + 0.5 * (2 * cell_w + gap), 468, left_x + 0.5 * (2 * cell_w + gap), 494, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, left_x + 2 * (cell_w + gap) + 0.5 * (2 * cell_w + gap), 468, left_x + 2 * (cell_w + gap) + 0.5 * (2 * cell_w + gap), 494, color=T.TONES["mint"]["strong"], width_px=2.6)

    # j = 0
    vals = ["12", "18", "24", "36", "9"]
    for i, v in enumerate(vals):
        cx = left_x + i * (cell_w + gap)
        add_rect(s, cx, 322, cell_w, 42, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=9)
        add_text(s, cx, 322, cell_w, 42, f"a[{i+1}] = {v}", size=17, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # j = 1（把 st[1][1] 和 st[3][1] 放在下子行，箭头直下无遮挡！）
    j1_specs = [
        (1, "st[2][1]=6", "white", 384),
        (3, "st[4][1]=9", "white", 384),
        (0, "st[1][1]=6", "sky", 430),
        (2, "st[3][1]=12", "sky", 430),
    ]
    for st_i, lbl, tone, ry in j1_specs:
        cx = left_x + st_i * (cell_w + gap)
        bw = 2 * cell_w + gap
        tn = T.TONES[tone]
        add_rect(s, cx, ry, bw, 38, fill=tn["fill"], border=tn["strong"] if tone != "white" else T.CARD_BORDER, border_w=1.8 if tone != "white" else 1.4, radius=9)
        add_text(s, cx, ry, bw, 38, f"{lbl}  [{st_i+1}, {st_i+2}]", size=16, color=tn["text"], bold=(tone != "white"), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # j = 2（两个合法长 4 区间）
    bw4 = 4 * cell_w + 3 * gap
    add_rect(s, left_x, 496, bw4, 42, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(s, left_x, 496, bw4, 42, "st[1][2] = gcd(6, 12) = 6  （区间 [1, 4]）", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(
        s, left_x, 542, 5 * cell_w + 4 * gap, 24,
        "注：另一长 4 区间 `st[2][2] = gcd(st[2][1], st[4][1]) = gcd(6, 9) = 3`（覆盖 `[2, 5]`）",
        size=16, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 588, 1152, 66,
        "复杂度提醒：每次合并调用一次 `gcd`（约 `O(log V)`）→ 建表 **`O(n log n log V)`**，查询 **`O(log V)`**！",
        tone="amber", size=20,
    )
    add_footer(s, 28, TOTAL, LABEL, size=15)


def slide_29_gcd_overlap(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 拓展：区间 GCD (2/4)", "重叠覆盖演示：`[1, 4]` 全覆盖与 `[1, 5]` 部分重叠", kicker_size=18, title_size=38)

    add_card(s, 64, 142, 1152, 324, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_line(s, 640, 162, 640, 448, color=T.LINE, width_px=1.8)

    # 左半：查询 [1, 4]（len=4, k=2, p=1）全重叠幂等
    add_text(s, 84, 156, 536, 30, "查询 **`[1, 4]`**：`len = 4, k = 2, p = 1`", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    lx0, cw, cgap = 136, 80, 10
    add_array_strip(
        s, lx0, 218, ["12", "18", "24", "36", "9"],
        cell_w=cw, cell_h=46, gap=cgap,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5"],
        tones=["violet", "violet", "violet", "violet", "slate"], size=20, index_size=16,
    )
    w4 = 4 * cw + 3 * cgap  # 350
    add_rect(s, lx0, 280, w4, 38, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=9)
    add_text(s, lx0, 280, w4, 38, "st[1][2] = [1, 4] = 6", size=17, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, lx0, 328, w4, 38, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=9)
    add_text(s, lx0, 328, w4, 38, "st[1][2] = [1, 4] = 6", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_chip(s, 136, 384, 432, 40, "gcd(6, 6) = gcd(12, 18, 24, 36) = 6", tone="violet", size=16.5)
    add_text(s, 84, 430, 536, 26, "4 格全重叠，因 `gcd(6, 6) = 6` 答案精确无误！", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右半：查询 [1, 5]（len=5, k=2, p=2）部分重叠
    add_text(s, 660, 156, 536, 30, "查询 **`[1, 5]`**：`len = 5, k = 2, p = 2`", size=20, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    rx0 = 708
    add_array_strip(
        s, rx0, 218, ["12", "18", "24", "36", "9"],
        cell_w=cw, cell_h=46, gap=cgap,
        indices=["i=1", "i=2", "i=3", "i=4", "i=5"],
        tones=["sky", "violet", "violet", "violet", "mint"], size=20, index_size=16,
    )
    add_rect(s, rx0, 280, w4, 38, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=9)
    add_text(s, rx0, 280, w4, 38, "st[1][2] = [1, 4] = 6", size=17, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_rect(s, rx0 + cw + cgap, 328, w4, 38, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=9)
    add_text(s, rx0 + cw + cgap, 328, w4, 38, "st[2][2] = [2, 5] = 3", size=17, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_chip(s, 728, 384, 400, 40, "gcd(st[1][2], st[2][2]) = gcd(6, 3) = 3", tone="mint", size=16.5)
    add_text(s, 660, 430, 536, 26, "中间 `[2, 4] = {18, 24, 36}` 重叠两次，结果依然精确！", size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 底部核验表
    add_table(
        s, 64, 482, 1152, 170,
        headers=["查询 `[l, r]`", "`len`", "`k`", "左段 `st[l][k]`", "右段 `st[p][k]`", "最终结果"],
        rows=[
            ["`[1, 4]`", "`4`", "`2`", "`st[1][2] = 6`", "`st[1][2] = 6`", "**`gcd(6, 6) = 6`**"],
            ["`[2, 4]`", "`3`", "`1`", "`st[2][1] = 6`", "`st[3][1] = 12`", "**`gcd(6, 12) = 6`**"],
            ["`[1, 5]`", "`5`", "`2`", "`st[1][2] = 6`", "`st[2][2] = 3`", "**`gcd(6, 3) = 3`**"],
        ],
        col_widths=[160, 100, 96, 276, 276, 244],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["violet", None, "mint"],
    )
    add_footer(s, 29, TOTAL, LABEL, size=15)


def slide_30_gcd_code_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 拓展：区间 GCD (3/4)", "完整 C++17 区间 GCD ST 表代码 (1/2)", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 720, GCD_CODE[0:16],
        title="st_gcd.cpp (1/2 · Gcd 与读入)", hl_lines=[4, 5, 7, 16],
        size_px=17.8, line_h_px=27.0, head_h=36, pad_y=12, start_ln=1, title_size=16, h=492,
    )

    _add_dual_cards(
        s, 804, 148, 412, 492, 20,
        ("1", "欧几里得 `Gcd` 函数", [
            "命名 `Gcd` 避开与 `std::gcd` 撞名。",
            "`b == 0` 返回 `a`，兼容元素 `0`。",
            "若输入含负数，读入时先取 `abs`！",
        ], "sky"),
        ("2", "与 P3865 完全同构", [
            "数组 `st[Maxn + 5][20]` 原样保留。",
            "只需把合并运算 **`max` 换成 `Gcd`**。",
            "C++17 也可直接调用 `std::gcd`。",
        ], "mint"),
        title_size=21.5, body_size=19,
    )
    add_footer(s, 30, TOTAL, LABEL, size=15)


def slide_31_gcd_code_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 拓展：区间 GCD (4/4)", "完整 C++17 区间 GCD ST 表代码 (2/2)", kicker_size=18, title_size=38)

    add_code_box(
        s, 64, 148, 720, GCD_CODE[16:32],
        title="st_gcd.cpp (2/2 · 建表与查询)", hl_lines=[5, 6, 11, 12, 13],
        size_px=17.8, line_h_px=27.0, head_h=36, pad_y=12, start_ln=17, title_size=16, h=492,
    )

    _add_dual_cards(
        s, 804, 148, 412, 492, 20,
        ("1", "高频误区：查询非 O(1)", [
            "`max` 合并 `O(1)` → 查询 `O(1)`。",
            "`gcd` 合并与查询均为 **`O(log V)`**。",
            "仍远快于暴力扫描 `O(n log V)`！",
        ], "amber"),
        ("2", "边界与样例自检", [
            "`n = 1` 时 `lg[1] = 0`，建表跳过。",
            "查 `[1, 1]`：`k=0, p=1` → `a[1]`。",
            "已通过 `g++-15 -Werror` 零警告测通！",
        ], "violet"),
        title_size=21.5, body_size=19,
    )
    add_footer(s, 31, TOTAL, LABEL, size=15)


def slide_32_lifting_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 倍增全景路线图", "从快速幂到后缀数组：一图串起倍增全家桶", kicker_size=18, title_size=38)

    # 背景分组虚线框（Z 序最底层）
    add_rect(s, 64, 144, 466, 424, fill="#F3F8FF", border="#CCE0F7", border_w=1.4, radius=16)
    add_text(s, 84, 154, 426, 26, "第一层：核心思维根基", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 550, 144, 326, 424, fill="#F5F9FF", border="#CCE0F7", border_w=1.4, radius=16)
    add_text(s, 570, 154, 286, 26, "第二层：三大实战分支", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 896, 144, 320, 424, fill="#FDF5F9", border="#F5B7D2", border_w=1.4, radius=16)
    add_text(s, 916, 154, 280, 26, "第三层：高阶跃迁", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 第 2 层：连接箭头（严格停在目标卡片外缘，箭头尖 100% 可见）
    # 快速幂 -> 通用跳表（阶梯向上，直指左缘）
    add_arrow(s, 185, 416, 274, 326, color=T.PRIMARY, width_px=2.8)
    # 通用跳表 -> 三大分支
    add_arrow(s, 512, 278, 568, 247, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_arrow(s, 512, 316, 568, 373, color=T.TONES["violet"]["strong"], width_px=2.8)
    add_arrow(s, 512, 348, 568, 499, color=T.TONES["amber"]["strong"], width_px=2.8)
    # ST 表 / LCA -> 后缀数组（LCP + 倍增排序）
    add_arrow(s, 856, 247, 914, 300, color=T.TONES["pink"]["strong"], width_px=2.8)
    add_arrow(s, 856, 373, 914, 373, color=T.TONES["violet"]["strong"], width_px=2.2)

    # 第 3 层：节点卡片
    def _stage_card(x, y, w, h, tag, title, sub, tone, badge_txt):
        tn = T.TONES[tone]
        add_rect(s, x, y, w, h, fill=T.WHITE, border=tn["strong"], border_w=2.0, radius=14)
        add_rect(s, x, y + 10, 5, h - 20, fill=tn["strong"], border=None, radius=2.5)
        add_chip(s, x + 16, y + 9, min(w - 32, 168), 26, badge_txt, tone=tone, size=16)
        add_text(s, x + 16, y + 39, w - 26, 26, title, size=19, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, x + 16, y + 66, w - 26, h - 72, sub, size=16, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)

    # 1. 快速幂（左下，阶梯起点）
    _stage_card(80, 416, 210, 132, "1", "1 · 快速幂", "二进制拆指数 `b`\n`O(log b)` 连乘幂次", "slate", "第 6 讲 · 起点")
    # 2. 通用跳表（左上，阶梯上升，断行整齐无截断）
    _stage_card(276, 224, 236, 152, "2", "2 · 通用跳表", "`f[u][k] =`\n`f[f[u][k-1]][k-1]`\n链上跳步 `O(log k)`", "sky", "本讲 · 内核")

    # 中栏 3 大分支
    _stage_card(570, 188, 286, 118, "3", "3 · ST 表 RMQ / GCD", "幂等律重叠覆盖\nRMQ `O(1)` · GCD `O(log V)`", "mint", "本讲 · 重点")
    _stage_card(570, 314, 286, 118, "4", "4 · 树上倍增 LCA", "`fa[u][k]` 向上 `2^{k}` 祖先\n对齐深度齐跳 `O(log n)`", "violet", "第 19 讲 · 预告")
    _stage_card(570, 440, 286, 118, "5", "5 · 环形区间倍增", "破环成链 + 贪心选下段\n最少区间覆盖一整圈", "amber", "P4155 国旗计划")

    # 右栏：后缀数组倍增（Stage 6）
    tn_p = T.TONES["pink"]
    add_rect(s, 916, 222, 280, 286, fill=T.WHITE, border=tn_p["strong"], border_w=2.2, radius=16)
    add_rect(s, 916, 234, 5, 262, fill=tn_p["strong"], border=None, radius=2.5)
    add_chip(s, 938, 240, 200, 30, "Stage 6 · 进阶", tone="pink", size=16)
    add_text(s, 938, 284, 240, 32, "6 · 后缀数组倍增", size=21.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 938, 324, 240, 102,
        "按长度 **`1, 2, 4, ...`**\n双关键字倍增排序\n建表 **`O(n log n)`**\n搭配 ST 表 `O(1)` 求 LCP！",
        size=16.5, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.34,
    )
    add_chip(s, 938, 444, 236, 38, "内核：2^{k-1} 拼 2^{k}", tone="pink", size=16)

    add_callout(
        s, 64, 586, 1152, 66,
        "一脉相承：**快速幂** → **通用跳表** → **ST 表** → **树上 LCA** → **环形倍增 `P4155`** → **后缀数组（Stage 6）**！",
        tone="sky", size=19.8,
    )
    add_footer(s, 32, TOTAL, LABEL, size=15)


def slide_27_pitfalls_1(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 避坑卡 (1/2)", "常见避坑卡：建表顺序与区间下标", kicker_size=18, title_size=38)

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
    add_footer(s, 33, TOTAL, LABEL, size=15)


def slide_28_pitfalls_2(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 避坑卡 (2/2)", "常见避坑卡：适用条件、数组与快读", kicker_size=18, title_size=38)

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
    add_footer(s, 34, TOTAL, LABEL, size=15)


def slide_29_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "11 · 总结与题单", "ST 表核心速查卡片 & 课后必刷题单", kicker_size=18, title_size=38)

    add_card(s, 64, 154, 560, 404, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 176, 504, 34, "ST 表四步核心速查", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 224, 504, 174, [
        "**通用跳表**：`f[u][k] = f[f[u][k-1]][k-1]`。",
        "**ST 定义**：`st[i][j]` = `[i, i+2^{j}-1]` 最值/`gcd`。",
        "**建表**：外 `j` 内 `i`，左 `i` 右 `i + 2^{j-1}`。",
        "**查询**：`k = lg[len]`，合并 `l` 与 `r-2^{k}+1`。",
    ], size=19.0, space_after=10, line_spacing=1.28)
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
    add_footer(s, 35, TOTAL, LABEL, size=15)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_binary_lifting_visual,
        slide_04_lifting_table_visual,
        slide_05_binary_lifting_code,
        slide_06_lifting_family,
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
        slide_28_gcd_build,
        slide_29_gcd_overlap,
        slide_30_gcd_code_1,
        slide_31_gcd_code_2,
        slide_32_lifting_roadmap,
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
