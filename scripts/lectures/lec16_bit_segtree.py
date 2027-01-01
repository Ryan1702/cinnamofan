"""生成第 16 讲 PPTX：树状数组与线段树入门（CinnamoFan 天空浅蓝白主题，61 页投影大字旗舰版）."""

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

TOTAL = 61
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 16 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "16-树状数组与线段树入门.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译与对拍自测）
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

P3368_CODE = [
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
    "    ll last = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll x;",
    "        cin >> x;",
    "        add(i, x - last);",
    "        last = x;",
    "    }",
    "    while (m--)",
    "    {",
    "        int op;",
    "        cin >> op;",
    "        if (op == 1)",
    "        {",
    "            int l, r;",
    "            ll v;",
    "            cin >> l >> r >> v;",
    "            add(l, v);",
    "            if (r + 1 <= n)",
    "                add(r + 1, -v);",
    "        }",
    "        else",
    "        {",
    "            int x;",
    "            cin >> x;",
    "            cout << ask(x) << '\\n';",
    "        }",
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

P1908_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 500000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, m, a[Maxn + 5], b[Maxn + 5];",
    "ll t[Maxn + 5];",
    "int lowbit(int x)",
    "{",
    "    return x & -x;",
    "}",
    "void add(int x, ll v)",
    "{",
    "    for (; x <= m; x += lowbit(x))",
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
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        b[i] = a[i];",
    "    }",
    "    sort(b + 1, b + n + 1);",
    "    m = unique(b + 1, b + n + 1) - b - 1;",
    "    ll ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int rk = lower_bound(b + 1, b + m + 1, a[i]) - b;",
    "        add(rk, 1);",
    "        ans += i - ask(rk);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P3373_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, q;",
    "ll mod, a[Maxn + 5];",
    "struct node",
    "{",
    "    int l, r;",
    "    ll sum, mul, add;",
    "} t[Maxn << 2];",
    "void pushup(int u)",
    "{",
    "    t[u].sum = (t[u << 1].sum + t[u << 1 | 1].sum) % mod;",
    "}",
    "void apply(int u, ll m, ll d)",
    "{",
    "    ll len = t[u].r - t[u].l + 1;",
    "    t[u].sum = (t[u].sum * m + len * d) % mod;",
    "    t[u].mul = t[u].mul * m % mod;",
    "    t[u].add = (t[u].add * m + d) % mod;",
    "}",
    "void pushdown(int u)",
    "{",
    "    if (t[u].mul == 1 && t[u].add == 0)",
    "        return;",
    "    apply(u << 1, t[u].mul, t[u].add);",
    "    apply(u << 1 | 1, t[u].mul, t[u].add);",
    "    t[u].mul = 1;",
    "    t[u].add = 0;",
    "}",
    "void build(int u, int l, int r)",
    "{",
    "    t[u] = {l, r, a[l] % mod, 1, 0};",
    "    if (l == r)",
    "        return;",
    "    int mid = (l + r) >> 1;",
    "    build(u << 1, l, mid);",
    "    build(u << 1 | 1, mid + 1, r);",
    "    pushup(u);",
    "}",
    "void updateMul(int u, int L, int R, ll v)",
    "{",
    "    if (L <= t[u].l && t[u].r <= R)",
    "    {",
    "        apply(u, v, 0);",
    "        return;",
    "    }",
    "    pushdown(u);",
    "    int mid = (t[u].l + t[u].r) >> 1;",
    "    if (L <= mid)",
    "        updateMul(u << 1, L, R, v);",
    "    if (R > mid)",
    "        updateMul(u << 1 | 1, L, R, v);",
    "    pushup(u);",
    "}",
    "void updateAdd(int u, int L, int R, ll v)",
    "{",
    "    if (L <= t[u].l && t[u].r <= R)",
    "    {",
    "        apply(u, 1, v);",
    "        return;",
    "    }",
    "    pushdown(u);",
    "    int mid = (t[u].l + t[u].r) >> 1;",
    "    if (L <= mid)",
    "        updateAdd(u << 1, L, R, v);",
    "    if (R > mid)",
    "        updateAdd(u << 1 | 1, L, R, v);",
    "    pushup(u);",
    "}",
    "ll query(int u, int L, int R)",
    "{",
    "    if (L <= t[u].l && t[u].r <= R)",
    "        return t[u].sum;",
    "    pushdown(u);",
    "    int mid = (t[u].l + t[u].r) >> 1;",
    "    ll ret = 0;",
    "    if (L <= mid)",
    "        ret = (ret + query(u << 1, L, R)) % mod;",
    "    if (R > mid)",
    "        ret = (ret + query(u << 1 | 1, L, R)) % mod;",
    "    return ret;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> n >> q >> mod;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    build(1, 1, n);",
    "    while (q--)",
    "    {",
    "        int op, l, r;",
    "        ll v;",
    "        cin >> op >> l >> r;",
    "        if (op == 1)",
    "        {",
    "            cin >> v;",
    "            updateMul(1, l, r, v % mod);",
    "        }",
    "        else if (op == 2)",
    "        {",
    "            cin >> v;",
    "            updateAdd(1, l, r, v % mod);",
    "        }",
    "        else",
    "            cout << query(1, l, r) << '\\n';",
    "    }",
    "    return 0;",
    "}",
]


# =====================================================================
# 共享投影大字布局辅助函数
# =====================================================================
def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


def _draw_node(slide, cx, cy, w, h, top_txt, bot_txt=None, tone="white", border_w=1.8, top_size=16.5, bot_size=16.0):
    tn = T.TONES[tone]
    add_rect(
        slide, cx - w / 2, cy - h / 2, w, h,
        fill=tn["fill"],
        border=tn["strong"] if tone != "white" else T.CARD_BORDER,
        border_w=border_w, radius=10,
    )
    if bot_txt is not None:
        if "\n" in bot_txt:
            add_text(
                slide, cx - w / 2 + 4, cy - h / 2 + 6, w - 8, h * 0.34,
                top_txt, size=top_size, color=tn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE, line_spacing=1.0,
            )
            add_text(
                slide, cx - w / 2 + 4, cy - h / 2 + h * 0.40, w - 8, h * 0.54,
                bot_txt, size=bot_size, color=T.TEXT_SUB, bold=(tone != "white"),
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE, line_spacing=1.18,
            )
        else:
            add_text(
                slide, cx - w / 2 + 4, cy - h / 2 + 4, w - 8, h * 0.44,
                top_txt, size=top_size, color=tn["text"], bold=True,
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE, line_spacing=1.0,
            )
            add_text(
                slide, cx - w / 2 + 4, cy - h / 2 + h * 0.48, w - 8, h * 0.44,
                bot_txt, size=bot_size, color=T.TEXT_SUB, bold=(tone != "white"),
                align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
                latin_family=T.F_CODE, line_spacing=1.0,
            )
    else:
        add_text(
            slide, cx - w / 2 + 4, cy - h / 2 + 2, w - 8, h - 4,
            top_txt, size=top_size, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )


def _draw_side_card(s, x, y, w, h, badge, title, bullets, tone="white", bullet_size=19.5, space_after=10):
    tn = T.TONES[tone]
    add_card(s, x, y, w, h, tone="white" if tone == "white" else tone, radius=16, accent_left=tn["strong"])
    add_badge_title_row(s, x + 22, y + 18, w - 40, badge, title, tone=tone if tone != "white" else "sky", r=18, num_size=16.5, title_size=22.5)
    add_bullets(
        s, x + 24, y + 68, w - 44, h - 82,
        bullets, size=bullet_size, bullet_color=tn["strong"],
        space_after=space_after, line_spacing=1.36,
    )


def _code_split_slide(
    prs, page_no, kicker, title, lines, start_ln, code_title, hl_lines,
    card1, card2, code_w=620, size_px=18.0, line_h_px=27.0, head_h=36, pad_y=12,
    bottom_left=None, code_y=148, card1_h=236,
):
    """左侧大字代码块 + 右侧双均衡解析卡（可选左下快照条，杜绝空白）."""
    s = add_blank_slide(prs)
    _hdr(s, kicker, title)

    code_h = add_code_box(
        s, 64, code_y, code_w, lines,
        title=code_title, hl_lines=hl_lines,
        size_px=size_px, line_h_px=line_h_px, head_h=head_h, pad_y=pad_y,
        start_ln=start_ln, title_size=15.5,
    )

    if bottom_left is not None:
        bl_text, bl_tone, bl_size = bottom_left
        by = code_y + code_h + 16
        bh = 652 - by
        assert bh >= 48, f"Slide {page_no}: bottom_left too tight (bh={bh})"
        add_callout(s, 64, by, code_w, bh, bl_text, tone=bl_tone, size=bl_size)

    rx = 64 + code_w + 26
    rw = 1216 - rx
    gap = 24
    total_rh = 650 - code_y
    c2_h = total_rh - card1_h - gap

    b1, t1, items1, tn1, bs1 = card1
    b2, t2, items2, tn2, bs2 = card2
    _draw_side_card(s, rx, code_y, rw, card1_h, b1, t1, items1, tone=tn1, bullet_size=bs1, space_after=9)
    _draw_side_card(s, rx, code_y + card1_h + gap, rw, c2_h, b2, t2, items2, tone=tn2, bullet_size=bs2, space_after=9)

    _ftr(s, page_no)


def _pitfall_slide(
    prs, page_no, kicker, title, cause_txt,
    wrong_code, wrong_title, wrong_note,
    right_code, right_title, right_note,
    rule_txt, hl_wrong=None, hl_right=None, code_size=17.5,
):
    """结构化四段式避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    s = add_blank_slide(prs)
    _hdr(s, kicker, title)

    # 第 1 带：触发原因
    add_card(s, 64, 148, 1152, 92, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_chip(s, 88, 174, 134, 40, "触发原因", tone="amber", size=17.5)
    add_text(s, 240, 158, 954, 72, cause_txt, size=20.5, color=T.TEXT, bold=False, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    # 第 2、3 带：错误写法 vs 正确写法
    cw = 562
    cy = 260
    ch = 268
    # 左：错误写法
    add_card(s, 64, cy, cw, ch, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 88, cy + 16, cw - 48, "X", "错误写法", tone="pink", r=17, num_size=16, title_size=23, title_color=T.TONES["pink"]["text"])
    w_h = add_code_box(
        s, 86, cy + 62, cw - 44, wrong_code,
        title=wrong_title, hl_lines=hl_wrong,
        size_px=code_size, line_h_px=26.5, head_h=34, pad_y=10,
        show_ln=False, title_size=15.5,
    )
    add_text(s, 88, cy + 68 + w_h, cw - 48, ch - 78 - w_h, wrong_note, size=18.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)

    # 右：正确写法
    rx = 654
    add_card(s, rx, cy, cw, ch, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, rx + 24, cy + 16, cw - 48, "O", "正确写法", tone="mint", r=17, num_size=16, title_size=23, title_color=T.TONES["mint"]["text"])
    r_h = add_code_box(
        s, rx + 22, cy + 62, cw - 44, right_code,
        title=right_title, hl_lines=hl_right,
        size_px=code_size, line_h_px=26.5, head_h=34, pad_y=10,
        show_ln=False, title_size=15.5,
    )
    add_text(s, rx + 24, cy + 68 + r_h, cw - 48, ch - 78 - r_h, right_note, size=18.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)

    # 第 4 带：自检口诀
    add_card(s, 64, 548, 1152, 98, tone="violet", radius=14, accent_left=T.TONES["violet"]["strong"])
    add_chip(s, 88, 577, 134, 40, "自检口诀", tone="violet", size=17.5)
    add_text(s, 240, 558, 954, 78, rule_txt, size=21, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    _ftr(s, page_no)


# =====================================================================
# Part 0: 封面与全景导航 (Slides 01–04)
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 16 讲", tone="sky", size=17)

    add_text(s, 72, 200, 640, 146, "树状数组与\n线段树入门", size=54, color=T.TEXT, bold=True, line_spacing=1.18)
    add_text(s, 72, 368, 620, 36, "Fenwick Tree (BIT) & Segment Tree", size=22, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 74, "告别静态限制！用 **`O(log n)`** 同时搞定\n**动态修改**与**区间查询**两大难题！", size=21, color=T.TEXT_SUB, line_spacing=1.48)

    add_chip(s, 72, 540, 198, 42, "lowbit 与树状数组", tone="mint", size=16.5)
    add_chip(s, 286, 540, 170, 42, "线段树 5 函数", tone="sky", size=16.5)
    add_chip(s, 472, 540, 160, 42, "Lazy 懒标记", tone="violet", size=16.5)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：迷你线段树
    add_card(s, 720, 128, 496, 476, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 748, 154, 440, 32, "本讲核心结构预览", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 748, 192, 440, 26, "线段树：把 `[1, 4]` 分治成二叉树维护", size=17, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 先连线再画节点
    add_line(s, 968, 266, 858, 352, color=T.PRIMARY_LIGHT, width_px=2.4)
    add_line(s, 968, 266, 1078, 352, color=T.PRIMARY_LIGHT, width_px=2.4)
    add_line(s, 858, 352, 800, 438, color=T.CARD_BORDER, width_px=2.2)
    add_line(s, 858, 352, 916, 438, color=T.CARD_BORDER, width_px=2.2)
    add_line(s, 1078, 352, 1020, 438, color=T.CARD_BORDER, width_px=2.2)
    add_line(s, 1078, 352, 1136, 438, color=T.CARD_BORDER, width_px=2.2)

    _draw_node(s, 968, 266, 168, 60, "u=1 [1,4]", "sum = 12", tone="sky", top_size=16.5, bot_size=16)
    _draw_node(s, 858, 352, 152, 58, "u=2 [1,2]", "sum = 6", tone="mint", top_size=16.5, bot_size=16)
    _draw_node(s, 1078, 352, 152, 58, "u=3 [3,4]", "sum = 6", tone="violet", top_size=16.5, bot_size=16)
    for cx, lb, val in ((800, "[1]", "1"), (916, "[2]", "5"), (1020, "[3]", "4"), (1136, "[4]", "2")):
        _draw_node(s, cx, 438, 86, 56, lb, val, tone="white", top_size=16, bot_size=16.5)

    add_rect(s, 754, 492, 428, 44, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=10)
    add_text(s, 762, 492, 412, 44, "单点改 / 区间改 / 区间查 全程 **`O(log n)`**", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_chip(s, 754, 548, 428, 40, "P3374 · P3368 · P1908 · P3372 · P3373", tone="amber", size=16.0)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "四大核心板块：动态区间双神器")

    cards = [
        ("01", "`lowbit` 与树状数组", "吃透 `x & -x` 二进制规律，\n画通 `t[1..8]` 叠层管辖图与 `add / ask`。", "mint", 64, 156),
        ("02", "差分与逆序对（P3368/P1908）", "差分实现区间加单点查，\n离散化 + 桶 BIT 精确统计逆序对！", "sky", 656, 156),
        ("03", "线段树 5 函数与懒标记", "理解 `4n` 堆式编号、`pushup`、`build`、\n`query`、`pushdown` 与 P3372 原版模板。", "violet", 64, 356),
        ("04", "双懒标记 P3373 与避坑", "乘加双标记顺序推导与完整代码，\n附 6 张四段式避坑卡与题单！", "amber", 656, 356),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 82, 456, 74, desc, size=20, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(s, 64, 562, 1152, 82, "演进主线：第 7 讲（静态求和） → 第 15 讲（静态最值） → **第 16 讲（动态修改 + 区间查询）**！", tone="sky", size=21)
    _ftr(s, 2)


def slide_03_static_vs_dynamic(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 为什么升级", "静态工具遭遇“边改边查”就哑火")

    add_card(s, 64, 156, 560, 374, tone="slate", radius=16, accent_top=T.TONES["slate"]["strong"])
    add_badge_title_row(s, 92, 182, 504, "静", "静态数据结构（数组不变）", tone="slate", r=19, num_size=17, title_size=24)
    add_bullets(s, 92, 240, 504, 260, [
        "**前缀和**：查区间和只需 `O(1)`，但改一个数要重算一整段 **`O(n)`**！",
        "**差分**：区间加只需 `O(1)`，但查某点数值要还原前缀 **`O(n)`**！",
        "**ST 表**：静态最值 `O(1)`，但**完全不能修改**原数组！",
    ], size=20.5, bullet_color=T.TONES["slate"]["strong"], space_after=16, line_spacing=1.38)

    add_card(s, 656, 156, 560, 374, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 684, 182, 504, "动", "动态数据结构（边改边查）", tone="sky", r=19, num_size=17, title_size=24)
    add_bullets(s, 684, 240, 504, 260, [
        "**折中艺术**：放弃 `O(1)` 极端查询，换取修改与查询**全部 `O(log n)`**！",
        "**树状数组 BIT**：把区间按 `lowbit` 分层存储，代码短、常数极小。",
        "**线段树 SegTree**：用分治二叉树显式保存区间，区间操作通吃！",
    ], size=20.5, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.38)

    add_callout(s, 64, 558, 1152, 86, "只要题目出现 **`n, m ≤ 10^{5}` 且操作交替混合修改与查询**，\n暴力、前缀和、差分、ST 表全部 TLE，必须请出本讲两大主角！", tone="amber", size=20.5)
    _ftr(s, 3)


def slide_04_evolution_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 为什么升级", "一张表看清 5 大区间工具能力")

    add_table(
        s, 64, 158, 1152, 376,
        headers=["数据结构", "单点修改", "区间修改", "区间求和", "区间最值", "代表场景"],
        rows=[
            ["暴力数组", "`O(1)`", "`O(n)`", "`O(n)`", "`O(n)`", "`n ≤ 5000`"],
            ["前缀和（第 7 讲）", "退化 `O(n)`", "退化 `O(n)`", "**`O(1)`**", "不行", "纯静态求和"],
            ["ST 表（第 15 讲）", "不行", "不行", "不行", "**`O(1)`**", "纯静态 RMQ"],
            ["**树状数组 BIT**", "**`O(log n)`**", "差分可做", "**`O(log n)`**", "受限", "代码短、常数小"],
            ["**线段树 SegTree**", "**`O(log n)`**", "**`O(log n)`**", "**`O(log n)`**", "**`O(log n)`**", "动态区间全能王"],
        ],
        col_widths=[240, 156, 156, 156, 156, 288],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, "mint", "sky"],
    )

    add_callout(s, 64, 560, 1152, 86, "补充：**差分数组（第 7 讲）**适合“先离线完成全部区间加，最后一次性还原”；\n与树状数组合体后，就能升级为**在线区间加 + 单点查**（洛谷 P3368）！", tone="mint", size=20.5)
    _ftr(s, 4)


# =====================================================================
# Part 1: 树状数组 Fenwick Tree (BIT) (Slides 05–17)
# =====================================================================
def slide_05_lowbit(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 树状数组基石", "`lowbit(x)`：提取最低位那个 `1`")

    # 左卡：代码 + 含义
    add_card(s, 64, 154, 520, 412, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 92, 180, 464, "1", "补码魔法：仅需一行位运算", tone="mint", r=19, num_size=17, title_size=23)
    add_code_box(
        s, 92, 238, 464,
        [
            "int lowbit(int x)",
            "{",
            "    return x & -x;",
            "}",
        ],
        title="lowbit.cpp", hl_lines=[3],
        size_px=19.0, line_h_px=29.0, head_h=36, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_bullets(s, 92, 424, 464, 128, [
        "计算机用**补码**存负数：`-x = (~x) + 1`。",
        "取反后最低位 `1` 变 `0`，右边的 `0` 全变 `1`。",
        "再 `+ 1`，进位刚好停在**原最低位 `1`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.3)

    # 右卡：x = 12 逐位对齐条
    add_card(s, 610, 154, 606, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 638, 180, 550, "2", "手算 `x = 12` 的 8 位二进制", tone="sky", r=19, num_size=17, title_size=23)

    bit_rows = [
        ("`x  =`", ["0", "0", "0", "0", "1", "1", "0", "0"], ["slate", "slate", "slate", "slate", "slate", "mint", "slate", "slate"], "12"),
        ("`~x =`", ["1", "1", "1", "1", "0", "0", "1", "1"], ["slate", "slate", "slate", "slate", "slate", "amber", "slate", "slate"], "取反"),
        ("`-x =`", ["1", "1", "1", "1", "0", "1", "0", "0"], ["slate", "slate", "slate", "slate", "slate", "mint", "slate", "slate"], "加 1"),
        ("`&  =`", ["0", "0", "0", "0", "0", "1", "0", "0"], ["white", "white", "white", "white", "white", "sky", "white", "white"], "= 4"),
    ]
    for ri, (lbl, bits, tones, tag) in enumerate(bit_rows):
        ry = 250 + ri * 70
        add_text(s, 630, ry, 72, 46, lbl, size=18, color=T.TEXT, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_array_strip(
            s, 712, ry, bits, cell_w=46, cell_h=46, gap=6,
            indices=["128", "64", "32", "16", "8", "4", "2", "1"] if ri == 0 else None,
            tones=tones, size=18.5, index_size=16,
        )
        add_text(s, 1130, ry, 72, 46, tag, size=17.5, color=T.PRIMARY_DARK if ri == 3 else T.TEXT_SUB, bold=(ri == 3), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_rect(s, 638, 520, 550, 32, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=8)
    add_text(s, 646, 520, 534, 32, "左边高位 `0 & 1 = 0`，右边低位 `0 & 0 = 0`，只留最低的 `1`！", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 586, 1152, 64, "结论：**`lowbit(x) = x & -x`** = 最低位 `1` 对应的 `2` 的幂（如 `lowbit(12) = 4`、`lowbit(8) = 8`）！", tone="mint", size=19.5)
    _ftr(s, 5)


def slide_06_lowbit_table(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 树状数组基石", "`1 ~ 8` 的 `lowbit` 与管辖区间规律")

    add_table(
        s, 64, 160, 562, 344,
        headers=["`x`", "二进制", "`lowbit`", "`t[x]` 区间"],
        rows=[
            ["1", "`0001`", "1", "`[1, 1]`"],
            ["2", "`0010`", "2", "`[1, 2]`"],
            ["3", "`0011`", "1", "`[3, 3]`"],
            ["4", "`0100`", "**4**", "**`[1, 4]`**"],
        ],
        col_widths=[74, 134, 128, 226],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", None, "mint"],
    )

    add_table(
        s, 654, 160, 562, 344,
        headers=["`x`", "二进制", "`lowbit`", "`t[x]` 区间"],
        rows=[
            ["5", "`0101`", "1", "`[5, 5]`"],
            ["6", "`0110`", "2", "`[5, 6]`"],
            ["7", "`0111`", "1", "`[7, 7]`"],
            ["8", "`1000`", "**8**", "**`[1, 8]`**"],
        ],
        col_widths=[74, 134, 128, 226],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", None, "violet"],
    )

    add_callout(s, 64, 536, 1152, 108, "铁律：**`t[x]` 保存区间 `[x - lowbit(x) + 1, x]` 的元素和**，长度恰好等于 `lowbit(x)`！\n特例提醒：**`lowbit(0) = 0`**，所以树状数组下标必须从 **`1`** 开始，否则会死循环！", tone="sky", size=20.5)
    _ftr(s, 6)


def slide_07_bit_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 管辖区间图", "`t[1..8]` 叠层总图与查询路径")

    add_card(s, 64, 148, 1152, 412, tone="white", radius=16)

    cw = 110
    gap = 12
    sx = 166  # 8*110 + 7*12 = 964; right edge = 1130; labels on left 76..156

    # 先画背景竖向虚线网格
    for i in range(8):
        cx = sx + i * (cw + gap) + cw / 2
        add_line(s, cx, 174, cx, 532, color="#E2ECF8", width_px=1.4, dash=True)

    # 层级标签
    for lbl, y, col in (
        ("长 8", 190, T.TONES["violet"]["text"]),
        ("长 4", 262, T.TONES["mint"]["text"]),
        ("长 2", 334, T.TONES["sky"]["text"]),
        ("长 1", 406, T.TONES["amber"]["text"]),
        ("原数组", 486, T.TEXT_MUTED),
    ):
        add_text(s, 72, y, 82, 44, lbl, size=17, color=col, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

    # 第 4 层: t[8] [1..8]
    w8 = 8 * cw + 7 * gap
    add_rect(s, sx, 190, w8, 46, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, sx, 190, w8, 46, "t[8] = a[1..8]  (lowbit(8) = 8)", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 第 3 层: t[4] [1..4] (高亮用于 ask(7))
    w4 = 4 * cw + 3 * gap
    add_rect(s, sx, 262, w4, 46, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.6, radius=10)
    add_text(s, sx, 262, w4, 46, "t[4] = a[1..4] ★", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 第 2 层: t[2], t[6]
    w2 = 2 * cw + gap
    add_rect(s, sx, 334, w2, 46, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=1.8, radius=10)
    add_text(s, sx, 334, w2, 46, "t[2] = a[1..2]", size=17.5, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    x6 = sx + 4 * (cw + gap)
    add_rect(s, x6, 334, w2, 46, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.6, radius=10)
    add_text(s, x6, 334, w2, 46, "t[6] = a[5..6] ★", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 第 1 层: t[1], t[3], t[5], t[7]
    for st_i in (0, 2, 4, 6):
        x = sx + st_i * (cw + gap)
        is_hit = (st_i == 6)
        tn = T.TONES["mint"] if is_hit else T.TONES["amber"]
        add_rect(s, x, 406, cw, 44, fill=tn["fill"], border=tn["strong"], border_w=2.6 if is_hit else 1.8, radius=9)
        add_text(s, x, 406, cw, 44, f"t[{st_i+1}]" + (" ★" if is_hit else ""), size=17.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 原数组 a[1..8]
    for i in range(8):
        x = sx + i * (cw + gap)
        add_rect(s, x, 486, cw, 44, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=9)
        add_text(s, x, 486, cw, 44, f"a[{i+1}]", size=17.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_callout(s, 64, 580, 1152, 72, "看绿色三站：**`ask(7)` = `t[7]` + `t[6]` + `t[4]`** = `a[7] + a[5..6] + a[1..4]`，恰好**不重不漏**拼满 `[1, 7]`！", tone="mint", size=20.5)
    _ftr(s, 7)


def slide_08_bit_add(prs):
    _code_split_slide(
        prs, 8, "03 · 核心操作 1", "单点修改 `add(x, v)`：往右上爬树",
        [
            "void add(int x, ll v)",
            "{",
            "    for (; x <= n; x += lowbit(x))",
            "        t[x] += v;",
            "}",
        ],
        start_ln=11, code_title="bit_add.cpp", hl_lines=[3, 4],
        card1=("1", "为什么是 `+= lowbit(x)`？", [
            "修改 `a[x]` 后，所有管辖 `x` 的 **`t[p]`** 都要跟着加 `v`！",
            "`p = x + lowbit(x)` 正是管辖它的直接父节点。",
        ], "sky", 19.5),
        card2=("2", "边界与复杂度分析", [
            "循环条件 **`x <= n`**，跳出数组范围立刻停止。",
            "每次进位至少消去一个最低位 `1`，最多跳 **`log_{2} n`** 步！",
        ], "mint", 19.5),
        code_w=540, size_px=18.5, line_h_px=30.0, head_h=38, pad_y=16, code_y=156, card1_h=232,
        bottom_left=("**记忆口诀**：修改往上爬（**`+=`**），越过 `n` 就停！\n示例 `add(3, +5)`：依次更新 **`t[3] → t[4] → t[8]`**！\n**严禁**传入 `x = 0`（会死循环 `0 += 0`）！", "amber", 19.0),
    )


def slide_09_bit_add_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 核心操作 1", "手推 `add(3, +5)`：到底改了哪些格子？")

    steps = [
        ("1", "第 1 步：`x = 3`", "`t[3] += 5`\n`lowbit(3) = 1`\n跳到 **`3 + 1 = 4`**", "sky"),
        ("2", "第 2 步：`x = 4`", "`t[4] += 5`\n`lowbit(4) = 4`\n跳到 **`4 + 4 = 8`**", "mint"),
        ("3", "第 3 步：`x = 8`", "`t[8] += 5`\n`lowbit(8) = 8`\n跳到 `16 > 8` **结束**", "violet"),
    ]
    for i, (num, st, desc, tone) in enumerate(steps):
        x = 64 + i * 392
        add_card(s, x, 156, 368, 224, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 180, 324, num, st, tone=tone, r=19, num_size=17, title_size=22)
        add_text(s, x + 24, 240, 320, 120, desc, size=20.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)
        if i < 2:
            add_arrow(s, x + 370, 268, x + 390, 268, color=T.PRIMARY, width_px=3.0)

    add_card(s, 64, 412, 1152, 160, tone="white", radius=16)
    add_text(s, 92, 428, 1096, 30, "数组 `t[1..8]` 增量快照（仅标有颜色的 3 个格子被 `+5`！）", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 494, ["0", "0", "+5", "+5", "0", "0", "0", "+5"],
        cell_w=112, cell_h=54, gap=14,
        indices=["t[1]", "t[2]", "t[3]", "t[4]", "t[5]", "t[6]", "t[7]", "t[8]"],
        tones=["slate", "slate", "sky", "mint", "slate", "slate", "slate", "violet"],
        size=20, index_size=16.5, center_in=(64, 1152),
    )

    add_callout(s, 64, 594, 1152, 58, "验证：`t[3]` 含 `a[3]`、`t[4]` 含 `a[1..4]`、`t[8]` 含 `a[1..8]` —— **包含 3 的区间全部更新，一个不多一个不少！**", tone="mint", size=19.5)
    _ftr(s, 9)


def slide_10_bit_ask(prs):
    _code_split_slide(
        prs, 10, "03 · 核心操作 2", "前缀求和 `ask(x)`：往左上拼区间",
        [
            "ll ask(int x)",
            "{",
            "    ll ret = 0;",
            "    for (; x > 0; x -= lowbit(x))",
            "        ret += t[x];",
            "    return ret;",
            "}",
        ],
        start_ln=16, code_title="bit_ask.cpp", hl_lines=[3, 4, 5],
        card1=("1", "为什么是 `-= lowbit(x)`？", [
            "`t[x]` 管辖 `[x - lowbit(x) + 1, x]`。",
            "减去 `lowbit(x)` 刚好落到**上一块不重叠区间的右端点**！",
        ], "mint", 19.5),
        card2=("2", "返回值为什么必开 `ll`？", [
            "`n ≤ 5 × 10^{5}` 时元素总和轻松突破 **`2^{31} - 1`**。",
            "`ret` 和函数返回类型必须统一开 **`long long`**！",
        ], "sky", 19.5),
        code_w=540, size_px=18.5, line_h_px=29.0, head_h=38, pad_y=14, code_y=156, card1_h=232,
        bottom_left=("**记忆口诀**：查询往下跳（**`-=`**），到 `0` 自然结束！\n每次把最低位的 `1` 擦掉，最多跳 **`popcount(x)`** 次！", "violet", 19.5),
    )


def slide_11_bit_ask_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 核心操作 2", "手推 `ask(7)` 与任意区间 `[l, r]` 求和")

    # 上卡：ask(7) 拼图条
    add_card(s, 64, 154, 1152, 232, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 174, 1096, 30, "分解过程：`7 = 0111`（含 3 个 `1` → 恰好拼 3 块区间！）", size=21.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 三块无缝拼成 [1..7]
    add_rect(s, 128, 232, 480, 68, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["strong"], border_w=2.0, radius=10)
    add_text(s, 128, 232, 480, 68, "t[4] = a[1..4]  (长 4)", size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 622, 232, 280, 68, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["strong"], border_w=2.0, radius=10)
    add_text(s, 622, 232, 280, 68, "t[6] = a[5..6]  (长 2)", size=20, color=T.TONES["sky"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 916, 232, 236, 68, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(s, 916, 232, 236, 68, "t[7] = a[7] (长 1)", size=19.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_text(s, 92, 322, 1096, 42, "执行顺序：先 **`t[7]`**（`7 → 6`） → 再 **`t[6]`**（`6 → 4`） → 最后 **`t[4]`**（`4 → 0` 停）！", size=20, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 下双卡：任意区间 [l, r]
    add_card(s, 64, 416, 560, 224, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 438, 504, "?", "如何求任意区间 `[l, r]` 的和？", tone="sky", r=19, num_size=17, title_size=23)
    add_text(s, 92, 496, 504, 52, "**`sum(l, r) = ask(r) - ask(l - 1)`**", size=24, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 92, 558, 504, 54, "与第 7 讲前缀和公式相同，\n只是静态查表升级成了动态 **`ask()`**！", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, line_spacing=1.32)

    add_card(s, 656, 416, 560, 224, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 684, 438, 504, "!", "当 `l = 1` 时 `ask(0)` 安全吗？", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 498, 504, 120, [
        "**完全安全！** `ask(0)` 的循环条件是 `x > 0`。",
        "`0 > 0` 直接为假，立刻返回 **`0`**，不会死循环！",
        "危险的是 **`add(0, v)`**，千万别搞混！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=8, line_spacing=1.3)
    _ftr(s, 11)


def slide_12_bit_diff_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 差分扩展（P3368）", "BIT + 差分：轻松实现区间加单点查")

    add_card(s, 64, 154, 1152, 232, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 174, 1096, 30, "思路：不直接维护 `a[]`，改用树状数组维护**差分数组 `d[i] = a[i] - a[i - 1]`**！", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 250, ["0", "+3", "0", "0", "0", "-3", "0"],
        cell_w=120, cell_h=54, gap=14,
        indices=["d[1]", "d[2]=l", "d[3]", "d[4]", "d[5]=r", "d[6]=r+1", "d[7]"],
        tones=["slate", "mint", "sky", "sky", "sky", "pink", "slate"],
        size=21, index_size=16.5, center_in=(64, 1152),
    )
    add_text(s, 92, 326, 1096, 40, "给区间 **`[2, 5]`** 整体 `+3` → 差分数组只需改两个端点：**`d[2] += 3`** 和 **`d[6] -= 3`**！", size=20, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 412, 560, 232, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 92, 434, 504, "改", "区间加 `[l, r]` 整体 `+v`", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 490, 504, 140, [
        "调用 **`add(l, v)`** 让后面所有位置 `+v`。",
        "若 `r + 1 <= n`，再 **`add(r + 1, -v)`** 抵消！",
        "复杂度从 `O(n)` 骤降到 **`O(log n)`**！",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.32)

    add_card(s, 656, 412, 560, 232, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 684, 434, 504, "查", "单点查询 `a[x]` 的最新值", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 490, 504, 140, [
        "差分性质：**`a[x] = d[1] + ... + d[x]`**。",
        "直接输出 **`ask(x)`** 就是 `a[x]` 当前值！",
        "区间加、单点查**全部 `O(log n)`**！",
    ], size=19.5, bullet_color=T.PRIMARY, space_after=8, line_spacing=1.32)
    _ftr(s, 12)


def slide_13_p3368_code(prs):
    _code_split_slide(
        prs, 13, "04 · 差分扩展（P3368）", "洛谷 P3368 核心代码：初始化与查询",
        [
            "ll last = 0;",
            "for (int i = 1; i <= n; i++)",
            "{",
            "    ll x;",
            "    cin >> x;",
            "    add(i, x - last);",
            "    last = x;",
            "}",
            "// 操作 1: [l, r] 整体加 v",
            "add(l, v);",
            "if (r + 1 <= n)",
            "    add(r + 1, -v);",
            "// 操作 2: 单点查询 a[x]",
            "cout << ask(x) << '\\n';",
        ],
        start_ln=28, code_title="p3368_core.cpp", hl_lines=[6, 10, 12, 14],
        card1=("1", "免开原数组的建树技巧", [
            "读入时顺手记上一个数 **`last = 0`**。",
            "每次 **`add(i, x - last)`**，边读入边建好差分 BIT，省掉一个 `a[]` 数组！",
        ], "mint", 19.5),
        card2=("2", "`r + 1 <= n` 边界保护", [
            "当 `r == n` 时，`r + 1` 越出上限 `n`，**无需抵消**。",
            "加上判断可避免无意义越界写入 `t[n + 1]`！",
        ], "amber", 19.5),
        code_w=570, size_px=18.0, line_h_px=26.5, head_h=34, pad_y=10, code_y=146, card1_h=236,
        bottom_left=("**思考**：若题目改成**区间加 + 区间查**，就交给后半讲的**线段树**！", "sky", 19.0),
    )


def slide_14_p3374_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1：P3374", "洛谷 P3374：【模板】树状数组 1")

    add_card(s, 64, 152, 560, 266, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 92, 176, 504, "题", "题目要求（`n, m ≤ 5 × 10^{5}`）", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 232, 504, 170, [
        "初始给出长度为 `n` 的整数序列 `a[1..n]`。",
        "**操作 1**：`1 x k` —— 把第 `x` 个数加上 `k`。",
        "**操作 2**：`2 x y` —— 输出区间 `[x, y]` 的和。",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 266, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 684, 176, 504, "!", "写前 3 个必查细节", tone="amber", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 232, 504, 170, [
        "`5 × 10^{5}` 必加 `ios::sync_with_stdio(false);`！",
        "区间和可能爆 `int` → **`t[]` 全开 `ll`！**",
        "下标从 **`1`** 开始，切勿把 `x = 0` 传给 `add`！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.34)

    add_table(
        s, 64, 446, 1152, 198,
        headers=["样例操作", "操作后序列（初始 `[1, 5, 4, 2, 3]`）", "调用", "输出"],
        rows=[
            ["`1 1 3`", "`[4, 5, 4, 2, 3]`", "`add(1, 3)`", "—"],
            ["`2 2 5`", "`[4, 5, 4, 2, 3]`", "`ask(5) - ask(1)`", "**`14`**"],
            ["`1 3 -1` · `1 4 2` · `2 1 4`", "`[4, 5, 3, 4, 3]`", "`ask(4) - ask(0)`", "**`16`**"],
        ],
        col_widths=[300, 404, 290, 158],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "mint"],
    )
    _ftr(s, 14)


def slide_15_p3374_code1(prs):
    _code_split_slide(
        prs, 15, "05 · P3374 完整代码 (1/3)", "P3374 第 1–15 行：全局、`lowbit`、`add`",
        P3374_CODE[:15],
        start_ln=1, code_title="p3374_bit.cpp (1/3)", hl_lines=[2, 6, 9, 13, 14],
        card1=("1", "宏与数组规范", [
            "`#define Maxn 500000`，数组开 **`[Maxn + 5]`** 留足余量。",
            "`t[]` 全局默认清零，类型必须开 **`ll`** 防溢出。",
        ], "sky", 19.5),
        card2=("2", "`lowbit` 与 `add` 联动", [
            "第 9 行：`return x & -x;` 一步提取最低位 `1`。",
            "第 13–14 行：沿父链 **`x += lowbit(x)`** 累加。",
            "单次 `add` 严格 **`O(log n)`**，常数极小！",
        ], "mint", 19.5),
        code_w=588, size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, code_y=154, card1_h=230,
        bottom_left=None,
    )


def slide_16_p3374_code2(prs):
    _code_split_slide(
        prs, 16, "05 · P3374 完整代码 (2/3)", "P3374 第 16–27 行：`ask` 与快读开场",
        P3374_CODE[15:27],
        start_ln=16, code_title="p3374_bit.cpp (2/3)", hl_lines=[3, 4, 5, 10, 11],
        card1=("1", "前缀查询 `ask(x)`", [
            "局部变量 **`ll ret = 0;`** 累加途径的所有区间块。",
            "每次 **`x -= lowbit(x)`**，到 `0` 拼满 **`[1, x]`**。",
        ], "mint", 19.5),
        card2=("2", "为什么要加这两行快读？", [
            "`n, m ≤ 5 × 10^{5}`，输入输出超百万行。",
            "关同步 + 解绑 `cin.tie(0)` 后速度直接追平 `scanf`！",
        ], "amber", 19.5),
        code_w=588, size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, code_y=148, card1_h=236,
        bottom_left=("**记住**：开了快读之后，**输出换行一律用 `'\\n'`**，绝不用 `endl`！", "amber", 19.0),
    )


def slide_17_p3374_code3(prs):
    _code_split_slide(
        prs, 17, "05 · P3374 完整代码 (3/3)", "P3374 第 28–44 行：建树与处理询问",
        P3374_CODE[27:],
        start_ln=28, code_title="p3374_bit.cpp (3/3)", hl_lines=[5, 12, 14],
        card1=("1", "读入即建树（第 28–33 行）", [
            "无需另开 `a[]` 数组，读入一个 **`v`** 就直接 `add(i, v)`。",
            "建树总时间 **`O(n log n)`**（另有 `O(n)` 线性建树进阶写法）。",
        ], "sky", 19.5),
        card2=("2", "动态响应询问（第 34–42 行）", [
            "`op == 1`：单点修改 **`add(x, y)`**。",
            "`op == 2`：输出 **`ask(y) - ask(x - 1)`**，样例为 `14` 和 `16`！",
        ], "mint", 19.5),
        code_w=632, size_px=17.5, line_h_px=26.5, head_h=34, pad_y=9, code_y=146, card1_h=236,
        bottom_left=None,
    )


# =====================================================================
# Part 1.5: 树状数组求逆序对（离散化 + BIT，洛谷 P1908）(Slides 18–22)
# =====================================================================
def slide_p1908_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05B · 例题：P1908 逆序对", "值域达 `10^{9}`？离散化三步曲 + 桶 BIT")

    add_card(s, 64, 152, 560, 272, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 176, 504, "题", "什么是逆序对？（`n ≤ 5 × 10^{5}`）", tone="sky", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 92, 232, 504, 178, [
        "满足 **`i < j`** 且 **`a[i] > a[j]`** 的下标对 `(i, j)`。",
        "数值范围 **`|a[i]| ≤ 10^{9}`**，不能直接开桶数组。",
        "答案上限约 **`1.25 × 10^{11}`**，**必开 `ll`** 防爆！",
    ], size=19.0, bullet_color=T.PRIMARY, space_after=13, line_spacing=1.30)

    add_card(s, 656, 152, 560, 272, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 176, 504, "法", "离散化三步曲（保序压缩值域）", tone="mint", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 684, 232, 504, 178, [
        "① **排序**：`sort(b + 1, b + n + 1)`。",
        "② **去重**：`m = unique(b + 1, b + n + 1) - b - 1`。",
        "③ **排名**：`lower_bound(b + 1, b + m + 1, x) - b`。",
    ], size=17.5, bullet_color=T.TONES["mint"]["strong"], space_after=15, line_spacing=1.30)

    add_card(s, 64, 446, 1152, 118, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_chip(s, 88, 485, 162, 40, "核心计数公式", tone="amber", size=17)
    add_text(s, 270, 456, 924, 98, "从左到右遍历第 `i` 个数：先 **`add(rk, 1)`** 把它放进值域桶，`ask(rk)` 统计已插入且 **`≤ a[i]`** 的个数，\n因此前面**严格大于 `a[i]`** 的个数 = **`i - ask(rk)`**（包含自身后，等值元素已被 `ask(rk)` 减掉）！", size=19.5, color=T.TEXT, bold=False, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.36)

    add_callout(s, 64, 582, 1152, 68, "为什么必须先 `sort` 再 **`unique`**？去重后相等元素共享**同一排名 `rk`**，避免桶浪费且绝不把相等对误算为逆序对！", tone="violet", size=19.5)
    _ftr(s, 18)


def slide_p1908_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05B · P1908 过程图解", "桶 BIT 逐个插入演示：`[5, 2, 4, 1, 3]`")

    # 顶栏图例与原序列排名映射
    add_card(s, 64, 144, 1152, 54, tone="sky", radius=12)
    add_text(s, 84, 144, 620, 54, "排序去重 `b = [1, 2, 3, 4, 5]` → 排名 `rk = [5, 2, 4, 1, 3]`", size=18.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_chip(s, 728, 154, 146, 34, "新插入 rk", tone="sky", size=16)
    add_chip(s, 888, 154, 146, 34, "已插 ≤ rk", tone="mint", size=16)
    add_chip(s, 1048, 154, 152, 34, "已插 > rk ★", tone="pink", size=16)

    # 5 行逐步状态矢量图（主体 y = 212..556）
    add_card(s, 64, 212, 1152, 352, tone="white", radius=16)

    # 列头
    add_text(s, 84, 222, 198, 28, "当前读入元素", size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    bx0, cw, gap = 310, 68, 10
    for k in range(5):
        add_text(s, bx0 + k * (cw + gap), 222, cw, 28, f"桶[{k+1}]", size=16, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 718, 222, 234, 28, "查询 `i - ask(rk)`", size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 962, 222, 236, 28, "新增逆序对", size=16.5, color=T.TEXT_MUTED, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 5 行数据：i, val, rk, bucket_vals, ask_val, new_inv, pairs_txt
    rows = [
        (1, 5, 5, [0, 0, 0, 0, 1], 1, 0, "无"),
        (2, 2, 2, [0, 1, 0, 0, 1], 1, 1, "(5,2)"),
        (3, 4, 4, [0, 1, 0, 1, 1], 2, 1, "(5,4)"),
        (4, 1, 1, [1, 1, 0, 1, 1], 1, 3, "(5,1)(2,1)(4,1)"),
        (5, 3, 3, [1, 1, 1, 1, 1], 3, 2, "(5,3)(4,3)"),
    ]
    for ri, (i_idx, val, rk, cnts, ask_v, inv_v, pairs_t) in enumerate(rows):
        ry = 258 + ri * 60
        # 左侧输入标签
        add_rect(s, 84, ry, 198, 46, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.2, radius=9)
        add_text(s, 88, ry, 190, 46, f"i={i_idx}: a={val} (rk={rk})", size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

        # 矢量箭头指向桶阵列
        add_arrow(s, 286, ry + 23, 306, ry + 23, color=T.PRIMARY_LIGHT, width_px=2.0)

        # 5 个桶格
        for k in range(5):
            cx = bx0 + k * (cw + gap)
            cval = cnts[k]
            col_rk = k + 1
            if col_rk == rk:
                tn_k, bw_k = "sky", 2.4
            elif cval == 1 and col_rk > rk:
                tn_k, bw_k = "pink", 2.2
            elif cval == 1 and col_rk < rk:
                tn_k, bw_k = "mint", 1.8
            else:
                tn_k, bw_k = "white", 1.2
            tn = T.TONES[tn_k]
            add_rect(s, cx, ry, cw, 46, fill=tn["fill"], border=tn["strong"] if tn_k != "white" else T.CARD_BORDER, border_w=bw_k, radius=9)
            add_text(s, cx, ry, cw, 46, str(cval), size=18.5, color=tn["text"] if cval == 1 else T.TEXT_MUTED, bold=(cval == 1), align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

        # 右侧公式与新增逆序对
        add_arrow(s, 694, ry + 23, 714, ry + 23, color=T.TONES["pink"]["strong"] if inv_v > 0 else T.CARD_BORDER, width_px=2.0)
        add_rect(s, 718, ry, 234, 46, fill=T.TONES["white"]["fill"], border=T.CARD_BORDER, border_w=1.2, radius=9)
        add_text(s, 722, ry, 226, 46, f"{i_idx} - ask({rk}) = {i_idx} - {ask_v} = {inv_v}", size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

        p_tone = "pink" if inv_v > 0 else "slate"
        add_rect(s, 962, ry, 236, 46, fill=T.TONES[p_tone]["fill"], border=T.TONES[p_tone]["border"], border_w=1.2, radius=9)
        add_text(s, 966, ry, 228, 46, f"+{inv_v}  {pairs_t}", size=16.0, color=T.TONES[p_tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 底部总计与重复元素注记（左右双卡）
    add_card(s, 64, 580, 560, 74, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 88, 586, 514, 62, "总逆序对 = **`0 + 1 + 1 + 3 + 2 = 7`**\n（每一行粉色格子数之和，恰好等于 **`7`**！）", size=18.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

    add_card(s, 656, 580, 560, 74, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 680, 586, 514, 62, "重复值如 `[2, 2, 1]`：`unique` 后 `b=[1,2]`，\n第二个 `2` 的 `rk=2`，`2 - ask(2) = 0`，**不误计！**", size=17.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)
    _ftr(s, 19)


def slide_p1908_code1(prs):
    _code_split_slide(
        prs, 20, "05B · P1908 完整代码 (1/3)", "P1908 第 1–15 行：桶数组与 `add`",
        P1908_CODE[:15],
        start_ln=1, code_title="p1908_inv.cpp (1/3)", hl_lines=[5, 6, 13, 14],
        card1=("1", "两个原数组 `a[]` 与 `b[]`", [
            "`a[]` 保留**原始顺序**用于遍历。",
            "`b[]` 专门拿去排序去重，构建值域字典！",
        ], "sky", 19.5),
        card2=("2", "循环上限从 `n` 改为 `m`", [
            "`m` 是去重后**不同元素个数**（`m ≤ n`）。",
            "桶 BIT 只维护下标 **`1..m`**，紧凑又快！",
        ], "mint", 19.5),
        code_w=626, size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, code_y=152, card1_h=230,
        bottom_left=None,
    )


def slide_p1908_code2(prs):
    _code_split_slide(
        prs, 21, "05B · P1908 完整代码 (2/3)", "P1908 第 16–32 行：`ask` 与读入备份",
        P1908_CODE[15:32],
        start_ln=16, code_title="p1908_inv.cpp (2/3)", hl_lines=[3, 4, 10, 11, 15, 16],
        card1=("1", "`ask(x)` 与快读保持一致", [
            "完全复用 `P3374` 的 **`ask(x)`** 前缀求和模板。",
            "`n ≤ 5 × 10^{5}` 必加 `sync_with_stdio(false)`。",
        ], "mint", 19.5),
        card2=("2", "边读入边备份 `b[i] = a[i]`", [
            "严格使用 **`1-indexed`**，方便 `b + 1` 排序与去重。",
            "数组大小 `Maxn + 5`，防越界零风险。",
        ], "sky", 19.5),
        code_w=594, size_px=17.5, line_h_px=25.5, head_h=34, pad_y=10, code_y=146, card1_h=234,
        bottom_left=None,
    )


def slide_p1908_code3(prs):
    _code_split_slide(
        prs, 22, "05B · P1908 完整代码 (3/3)", "P1908 第 33–44 行：离散化与统计 `ans`",
        P1908_CODE[32:],
        start_ln=33, code_title="p1908_inv.cpp (3/3)", hl_lines=[1, 2, 3, 6, 7, 8],
        card1=("1", "离散化三步曲（第 33–38 行）", [
            "`sort` + `unique` 后 **`m`** 是严格递增元素数。",
            "`lower_bound(..., a[i]) - b` 直接得到 **`1..m`** 排名！",
        ], "sky", 19.0),
        card2=("2", "防爆 `ll` 与重复元素验证", [
            "**`ll ans = 0;`** 防 `1.25 × 10^{11}` 爆 `int`。",
            "样例 `[5,4,2,6,3,1]` 输出 **`11`**，全降序亦零溢出！",
        ], "mint", 19.0),
        code_w=706, size_px=18.0, line_h_px=28.5, head_h=36, pad_y=12, code_y=152, card1_h=228,
        bottom_left=("**复杂度**：时间 **`O(n log n)`**，空间 **`O(n)`**！\n先 `add(rk, 1)` 再 `i - ask(rk)`，相等值**绝不计入**逆序对！", "amber", 18.5),
    )


# =====================================================================
# Part 3: 线段树原理与 5 大函数 (Slides 23–33)
# =====================================================================
def slide_18_why_segtree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 从 BIT 走向线段树", "有了树状数组，为什么还要学线段树？")

    add_card(s, 64, 158, 560, 356, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 92, 184, 504, "!", "树状数组的 3 大短板", tone="amber", r=19, num_size=17, title_size=24)
    add_bullets(s, 92, 244, 504, 246, [
        "区间查询依赖 `ask(r) - ask(l - 1)`，要求操作**必须可减**（如求和 / 异或）。",
        "遇到**动态区间最大值 / 最小值**，没法用减法还原！",
        "遇到**区间赋值、区间乘加、最大子段和合并**，BIT 直接投降！",
    ], size=20, bullet_color=T.TONES["amber"]["strong"], space_after=15, line_spacing=1.36)

    add_card(s, 656, 158, 560, 356, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 684, 184, 504, "O", "线段树的降维打击", tone="sky", r=19, num_size=17, title_size=24)
    add_bullets(s, 684, 244, 504, 246, [
        "用一棵**分治二叉树**显式保存每个子区间的答案。",
        "只要能把左、右子区间信息**合并**起来（`pushup`），",
        "最值、求和、GCD、涂色 —— 全部 **`O(log n)`**！",
    ], size=20, bullet_color=T.PRIMARY, space_after=15, line_spacing=1.36)

    add_callout(s, 64, 544, 1152, 96, "学习策略：**树状数组当“快刀”，线段树当“万能瑞士军刀”！**\n下面按经典模板 5 大函数（**`pushup` / `pushdown` / `build` / `update` / `query`**）逐一吃透！", tone="sky", size=20.5)
    _ftr(s, 23)


def slide_19_segtree_struct(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 线段树结构", "堆式编号完整树图（`a = [1, 5, 4, 2, 3]`）")

    add_card(s, 64, 148, 1152, 412, tone="white", radius=16)

    pos = {
        1: (540, 206, "u=1 [1,5]", "sum = 15", "sky", 158),
        2: (330, 304, "u=2 [1,3]", "sum = 10", "mint", 152),
        3: (850, 304, "u=3 [4,5]", "sum = 5", "mint", 152),
        4: (218, 404, "u=4 [1,2]", "sum = 6", "violet", 148),
        5: (484, 404, "u=5 [3,3]", "a[3] = 4", "amber", 146),
        6: (750, 404, "u=6 [4,4]", "a[4] = 2", "amber", 146),
        7: (1016, 404, "u=7 [5,5]", "a[5] = 3", "amber", 146),
        8: (146, 504, "u=8 [1]", "a[1]=1", "white", 124),
        9: (294, 504, "u=9 [2]", "a[2]=5", "white", 124),
    }
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7), (4, 8), (4, 9)]
    for p, c in edges:
        add_line(s, pos[p][0], pos[p][1], pos[c][0], pos[c][1], color=T.PRIMARY_LIGHT, width_px=2.4)
    for u, (cx, cy, top_t, bot_t, tone, w) in pos.items():
        _draw_node(s, cx, cy, w, 58, top_t, bot_t, tone=tone, top_size=16.5, bot_size=16)

    # 右上编号公式卡
    add_rect(s, 796, 170, 392, 74, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 808, 174, 368, 66, "左儿子：**`u << 1`**（即 `2u`）\n右儿子：**`u << 1 | 1`**（即 `2u + 1`）", size=18, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_callout(s, 64, 582, 1152, 68, "根节点固定为 **`u = 1`**，管辖整段 `[1, n]`；每个非叶子节点均从 **`mid = (l + r) >> 1`** 一分为二！", tone="sky", size=20)
    _ftr(s, 24)


def slide_20_why_4n(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 空间铁律", "为什么线段树数组必须开 `4n`（`Maxn << 2`）？")

    add_card(s, 64, 156, 560, 368, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 182, 504, "!", "为什么只开 `2n` 会当场 RE？", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 240, 504, 260, [
        "仅 `n = 2^{k}` 时为满二叉树（共 `2n - 1` 节点）。",
        "`n = 5` 时最大编号已达 **`9`**（逼近 `2n`）！",
        "`n = 9` 时底层伸出尾巴，最大编号 **`25`**！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.36)

    add_card(s, 656, 156, 560, 368, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 182, 504, "O", "严谨上界估算：绝对不超过 `4n`", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 240, 504, 260, [
        "取最小 2 的幂 `M` 满足 `n ≤ M < 2n`。",
        "倒数第二层至多 `2M - 1`，末层右儿子 ≤ `4M - 1`。",
        "实际只裂半层，严格上界 **`< 4n`**！",
    ], size=19.8, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.36)

    add_table(
        s, 64, 546, 1152, 98,
        headers=["`n = 4`", "`n = 5`", "`n = 9`", "`n = 10`", "竞赛统一写法"],
        rows=[
            ["最大编号 `7`", "最大编号 `9`", "最大编号 **`25`**", "最大编号 **`29`**", "**`t[Maxn << 2]`**（`4n`）"],
        ],
        col_widths=[184, 184, 210, 210, 364],
        header_size=18.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["amber"],
    )
    _ftr(s, 25)


def slide_21_node_pushup(prs):
    _code_split_slide(
        prs, 26, "07 · 核心函数 1：`pushup`", "结构体设计 `struct node` 与上传汇总",
        [
            "struct node",
            "{",
            "    int l, r;",
            "    ll sum, tag;",
            "} t[Maxn << 2];",
            "void pushup(int u)",
            "{",
            "    t[u].sum = t[u << 1].sum",
            "             + t[u << 1 | 1].sum;",
            "}",
        ],
        start_ln=6, code_title="node_pushup.cpp", hl_lines=[3, 4, 5, 8, 9],
        card1=("1", "`l, r` 直接存进结构体", [
            "每个节点自带区间端点 **`[t[u].l, t[u].r]`**。",
            "`update / query` 少传 2 个参数，考场少犯 10 个错！",
        ], "sky", 19.5),
        card2=("2", "`pushup(u)` 的单一职责", [
            "只干一件事：用左右儿子信息**汇总更新父亲**。",
            "以后题目改成**区间最大值**，只需把 `+` 换成 `max(...)`！",
        ], "mint", 19.5),
        code_w=560, size_px=18.0, line_h_px=28.5, head_h=36, pad_y=14, code_y=154, card1_h=236,
        bottom_left=("**注**：第 35 页保留 `线段树.cpp` 原版单行写法！", "violet", 19.0),
    )


def slide_22_build_code(prs):
    _code_split_slide(
        prs, 27, "07 · 核心函数 2：`build`", "递归建树 `build(u, l, r)` 逐行拆解",
        [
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
        start_ln=26, code_title="segtree_build.cpp", hl_lines=[3, 4, 7, 8, 9],
        card1=("1", "神仙初始化一行搞定", [
            "**`t[u] = {l, r, a[l], 0};`** 同时填好端点与清零 `tag`！",
            "非叶子节点暂时借放的 `a[l]`，会在回溯 **`pushup(u)`** 时被覆盖！",
        ], "sky", 19.5),
        card2=("2", "自底向上汇总（后序遍历）", [
            "先建左 **`[l, mid]`** 和右 **`[mid + 1, r]`**。",
            "两个儿子都就绪后，最后执行 **`pushup(u)`** 计算父亲 `sum`！",
        ], "mint", 19.5),
        code_w=588, size_px=18.0, line_h_px=28.5, head_h=36, pad_y=14, code_y=154, card1_h=236,
        bottom_left=("调用入口：**`build(1, 1, n);`** —— 根 `1`，管 **`[1, n]`**！", "amber", 19.5),
    )


def slide_23_build_complexity(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 核心函数 2：`build`", "建树复杂度：为什么是 `O(n)` 而非 `O(n log n)`？")

    add_card(s, 64, 156, 1152, 260, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 176, 1096, 30, "逐层统计节点数（`build` 每个节点**只进一次、只出一次**！）", size=21, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)

    # 水平柱状图展示每层节点数
    bars = [
        ("第 1 层（根）", 52, "1 个", "violet"),
        ("第 2 层", 104, "2 个", "sky"),
        ("第 3 层", 208, "4 个", "sky"),
        ("...", 360, "倍增递增", "slate"),
        ("最底层（叶子）", 560, "n 个（超过整棵树一半！）", "mint"),
    ]
    for i, (lbl, bw, val, tone) in enumerate(bars):
        by = 224 + i * 36
        add_text(s, 92, by, 190, 28, lbl, size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, 300, by + 2, bw, 24, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=6)
        add_text(s, 316 + bw, by, 310, 28, val, size=17.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 444, 560, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 468, 504, "=", "等比数列求和", tone="sky", r=19, num_size=17, title_size=23)
    add_text(s, 92, 526, 504, 50, "**`1 + 2 + 4 + ... + n` 约 `2n`**", size=24, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 92, 582, 504, 40, "总节点数最多不超过 `4n`，每个节点只做 `O(1)` 合并。", size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 444, 560, 198, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 468, 504, "O", "面试/笔试高频结论", tone="mint", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 526, 504, 100, [
        "线段树 **`build`**：严格 **`O(n)`**！",
        "对比：BIT 逐点 `add` 建树是 `O(n log n)`。",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35)
    _ftr(s, 28)


def slide_24_query_tree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 核心函数 3：`query`", "区间拆解演示：查询 `[L, R] = [2, 4]`")

    add_card(s, 64, 148, 1152, 412, tone="white", radius=16)

    qpos = {
        1: (540, 206, "u=1 [1,5]", "横跨→拆", "amber", 158),
        2: (330, 304, "u=2 [1,3]", "横跨→拆", "amber", 158),
        3: (850, 304, "u=3 [4,5]", "横跨→拆", "amber", 158),
        4: (218, 404, "u=4 [1,2]", "横跨→拆", "amber", 154),
        5: (484, 404, "u=5 [3,3]", "命中! 4", "mint", 150),
        6: (750, 404, "u=6 [4,4]", "命中! 2", "mint", 150),
        7: (1016, 404, "u=7 [5,5]", "不相交跳过", "slate", 150),
        9: (300, 504, "u=9 [2,2]", "命中! 5", "mint", 150),
    }
    for p, c in ((1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7), (4, 9)):
        add_line(s, qpos[p][0], qpos[p][1], qpos[c][0], qpos[c][1], color=T.CARD_BORDER, width_px=2.4)
    for u, (cx, cy, t1, t2, tone, w) in qpos.items():
        _draw_node(s, cx, cy, w, 58, t1, t2, tone=tone, top_size=16.5, bot_size=16)

    # 图例放在右上角空白处
    add_rect(s, 840, 168, 344, 78, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], radius=12)
    add_text(s, 854, 174, 316, 66, "绿色：完全包含 → 直接返回!\n橙色：部分相交 → 先 `pushdown` 再拆", size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(s, 64, 582, 1152, 68, "返回总和：**`5 + 4 + 2 = 11`**！数学可证：任意查询 `[L, R]` 在树的**每一层最多访问 4 个节点** → 总时间 **`O(log n)`**！", tone="mint", size=20)
    _ftr(s, 29)


def slide_25_query_code(prs):
    _code_split_slide(
        prs, 30, "07 · 核心函数 3：`query`", "区间查询 `query(u, L, R)` 黄金三步",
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
        start_ln=52, code_title="segtree_query.cpp", hl_lines=[3, 5, 7, 10, 12],
        card1=("1", "注意 `L, R` 与 `t[u].l, t[u].r`", [
            "大写 **`L, R`** 是目标查询区间，递归全程**不变**！",
            "小写 **`t[u].l, t[u].r`** 是当前节点管的区间。",
        ], "sky", 19.5),
        card2=("2", "为什么 `pushdown` 放第 58 行？", [
            "完全包含时 `t[u].sum` 已是最新，直接返回！",
            "一旦往下拆分，先 **`pushdown(u)`** 再左右递归！",
            "口诀：**全包直接返，要拆先下传！**",
        ], "violet", 19.5),
        code_w=598, size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, code_y=154, card1_h=228,
        bottom_left=None,
    )


def slide_26_lazy_concept(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · Lazy 懒标记", "区间修改如果改到叶子就废了 —— 学会打欠条")

    add_card(s, 64, 154, 560, 310, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 92, 180, 504, "X", "没有懒标记：一路改到底", tone="pink", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 92, 240, 504, 206, [
        "执行 `update(1, 1, 100000, +5)`。",
        "必须把整棵树 `10^{5}` 个叶子**全部修改**！",
        "单次退化为 **`O(n)`**，`m` 次询问 **`O(nm)` 必超时！**",
    ], size=20, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.35)

    add_card(s, 656, 154, 560, 310, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 684, 180, 504, "O", "有 `tag` 懒标记：先记账再下传", tone="mint", r=19, num_size=17, title_size=23.5)
    add_bullets(s, 684, 240, 504, 206, [
        "一旦 `[L, R]` **完全覆盖**节点 `u`，**立刻收手！**",
        "① 本节点 `sum` 一次加够：**`+ (r - l + 1) × v`**。",
        "② 贴欠条 **`tag += v`**：“欠儿子 `+v`，用到再发！”",
    ], size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.35)

    add_card(s, 64, 494, 1152, 150, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_chip(s, 92, 520, 152, 38, "生活神比喻", tone="amber", size=17.5)
    add_text(s, 92, 566, 1096, 62, "老板给某部门全体每人发 100 元：**懒老板**只改“部门总工资表”，在经理门口贴条 **`欠每人 100`**。\n只有以后有人真要查某员工工资时，经理才撕掉纸条把钱发给下级小组 —— **这就是 `pushdown`！**", size=19.8, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38)
    _ftr(s, 31)


def slide_27_pushdown_visual(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 核心函数 4：`pushdown`", "下传欠条三步视觉图：左发、右发、父清零")

    add_card(s, 64, 148, 1152, 388, tone="white", radius=16)

    # 先画背景箭头
    add_arrow(s, 540, 270, 310, 382, color=T.TONES["amber"]["strong"], width_px=3.6)
    add_arrow(s, 740, 270, 970, 382, color=T.TONES["amber"]["strong"], width_px=3.6)

    # 第 1、2、3 步标签圆章
    add_chip(s, 290, 292, 186, 38, "第 1 步：左发 +3", tone="sky", size=17)
    add_chip(s, 804, 292, 186, 38, "第 2 步：右发 +3", tone="mint", size=17)

    # 父节点 u
    _draw_node(s, 640, 236, 396, 94, "u [1, 4]   sum = 24 (已含 +12)", "tag = +3  →  第 3 步：清零为 0!", tone="violet", top_size=17.5, bot_size=17)

    # 左儿子
    _draw_node(s, 310, 428, 396, 112, "左 u << 1   [1, 2]  (长 2)", "sum += 2 × 3  (+6)\ntag += 3  (累加旧欠条!)", tone="sky", top_size=17.0, bot_size=17)

    # 右儿子
    _draw_node(s, 970, 428, 396, 112, "右 u << 1 | 1   [3, 4]  (长 2)", "sum += 2 × 3  (+6)\ntag += 3  (累加旧欠条!)", tone="mint", top_size=17.0, bot_size=17)

    # 底部双红线提示
    add_card(s, 64, 558, 562, 88, tone="pink", radius=14, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 88, 568, 514, 68, "子节点 `tag` 必须写 **`+= v`**！\n写成 `=` 会直接覆盖子节点未下传的旧欠条！", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)

    add_card(s, 654, 558, 562, 88, tone="amber", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 678, 568, 514, 68, "下传完立刻 **`t[u].tag = 0;`**！\n忘记清零会导致下次路过时重复加钱翻倍 WA！", size=19, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.32)
    _ftr(s, 32)


def slide_28_update_tree(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 核心函数 5：`update`", "区间修改演示：`update(1, 2, 4, +2)`")

    add_card(s, 64, 148, 1152, 412, tone="white", radius=16)

    upos = {
        1: (540, 206, "u=1 [1,5]", "回溯 pushup", "amber", 162),
        2: (330, 304, "u=2 [1,3]", "回溯 pushup", "amber", 162),
        3: (850, 304, "u=3 [4,5]", "回溯 pushup", "amber", 162),
        4: (218, 404, "u=4 [1,2]", "回溯 pushup", "amber", 162),
        5: (484, 404, "u=5 [3,3]", "打标 +2", "mint", 150),
        6: (750, 404, "u=6 [4,4]", "打标 +2", "mint", 150),
        7: (1016, 404, "u=7 [5,5]", "不动", "slate", 150),
        9: (300, 504, "u=9 [2,2]", "打标 +2", "mint", 150),
    }
    for p, c in ((1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7), (4, 9)):
        add_line(s, upos[p][0], upos[p][1], upos[c][0], upos[c][1], color=T.CARD_BORDER, width_px=2.4)
    for u, (cx, cy, t1, t2, tone, w) in upos.items():
        _draw_node(s, cx, cy, w, 58, t1, t2, tone=tone, top_size=16.5, bot_size=16)

    add_rect(s, 840, 168, 344, 78, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], radius=12)
    add_text(s, 854, 174, 316, 66, "原 sum = 15 → 新 sum = **21**\n三个绿色区间恰好覆盖 `[2, 4]`！", size=16.8, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(s, 64, 582, 1152, 68, "对比记忆：`update` 和 `query` 骨架几乎一模一样！只多了两步：完全包含时**打 `tag`**、递归末尾**`pushup(u)`**！", tone="sky", size=20)
    _ftr(s, 33)


# =====================================================================
# Part 4: 洛谷 P3372 完整 93 行逐行精讲（100% 对齐 线段树.cpp）(Slides 34–41)
# =====================================================================
def slide_29_p3372_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 例题 2：P3372", "洛谷 P3372：【模板】线段树 1")

    add_card(s, 64, 152, 560, 266, tone="white", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 92, 176, 504, "题", "题目要求（`n, m ≤ 10^{5}`）", tone="sky", r=19, num_size=17, title_size=23)
    add_bullets(s, 92, 232, 504, 170, [
        "初始给出长度为 `n` 的序列 `a[1..n]`。",
        "**操作 1**：`1 x y k` —— `[x, y]` 每个数 **`+k`**。",
        "**操作 2**：`2 x y` —— 输出 `[x, y]` 所有数的和。",
    ], size=20, bullet_color=T.PRIMARY, space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 266, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 684, 176, 504, "!", "接下来 7 页：100% 原版模板精讲", tone="pink", r=19, num_size=17, title_size=23)
    add_bullets(s, 684, 232, 504, 170, [
        "`a[], sum, tag, v, ret` **全开 `ll`** 防爆 `int`。",
        "随后第 35–41 页 **100% 逐行对齐 `线段树.cpp`**（全 93 行）！",
        "每个函数独占一页大字，边看代码边核对状态！",
    ], size=19.8, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.34)

    add_table(
        s, 64, 446, 1152, 198,
        headers=["官方样例操作（初始 `[1, 5, 4, 2, 3]`）", "操作后序列", "输出"],
        rows=[
            ["`2 2 4`（查询 `[2, 4]`）", "`[1, 5, 4, 2, 3]`", "**`11`**"],
            ["`1 2 3 2` → `2 3 4`（`[2,3]+2`，查 `[3,4]`）", "`[1, 7, 6, 2, 3]`", "**`8`**"],
            ["`1 1 5 1` → `2 1 4`（全加 1，查 `[1,4]`）", "`[2, 8, 7, 3, 4]`", "**`20`**"],
        ],
        col_widths=[510, 440, 202],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "mint"],
    )
    _ftr(s, 34)


def slide_30_p3372_part1(prs):
    _code_split_slide(
        prs, 35, "09 · 线段树.cpp (1/7)", "第 1–14 行：全局定义、`node` 与 `pushup`",
        P3372_CODE[0:14],
        start_ln=1, code_title="线段树.cpp (lines 1-14)", hl_lines=[2, 5, 8, 9, 10, 13],
        card1=("1", "空间与类型检查清单", [
            "`Maxn = 100000`，节点数组 **`t[Maxn << 2]`** 开足 `4 × 10^{5}`！",
            "原数组 `a[]` 与节点 `sum, tag` 全用 **`ll`**。",
        ], "sky", 19.0),
        card2=("2", "`pushup(u)` 合并公式", [
            "第 13 行用左右儿子求和更新父节点 `t[u].sum`。",
            "写完 `build` 和 `update` 回溯时都会调用它！",
        ], "mint", 19.0),
        code_w=644, size_px=18.0, line_h_px=26.5, head_h=34, pad_y=10, code_y=146, card1_h=236,
        bottom_left=("**快照**：此时 `t[u]` 默认为 `{0,0,0,0}`，待 `build` 填充！", "slate", 18.5),
    )


def slide_31_p3372_part2(prs):
    """pushdown 全宽大字展示：完美零截断容纳第 21 行（69 字符）！"""
    s = add_blank_slide(prs)
    _hdr(s, "09 · 线段树.cpp (2/7)", "第 15–25 行：`pushdown` 懒标记下传")

    # 全宽代码块：w=1152 -> code_w=1088，69 字符在 18.5px 下仅占 768px，极度清晰宽敞！
    add_code_box(
        s, 64, 144, 1152, P3372_CODE[14:25],
        title="线段树.cpp (lines 15-25)  ·  全宽大字防截断", hl_lines=[3, 5, 6, 7, 8, 9, 10],
        size_px=18.5, line_h_px=26.5, head_h=34, pad_y=9,
        start_ln=15, title_size=15.5,
    )

    # 下方左右双均衡卡 (y=502..654, h=152)
    add_card(s, 64, 502, 562, 152, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_badge_title_row(s, 88, 516, 514, "1", "为什么先判 `if (!t[u].tag) return;`？", tone="sky", r=17, num_size=16, title_size=21.5)
    add_bullets(s, 88, 562, 514, 80, [
        "没有欠条就直接返回，节省大量无效计算。",
        "第 19 行暂存 **`ll v = t[u].tag;`**，代码更清爽！",
    ], size=18.5, bullet_color=T.PRIMARY, space_after=6, line_spacing=1.28)

    add_card(s, 654, 502, 562, 152, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_badge_title_row(s, 678, 516, 514, "2", "第 20–24 行：三件套一个不能少", tone="pink", r=17, num_size=16, title_size=21.5)
    add_bullets(s, 678, 562, 514, 80, [
        "左右儿子 `sum` 加 `(r - l + 1) * v`，且 `tag += v`！",
        "第 24 行 **`t[u].tag = 0;`** 必清零，防重复下传！",
    ], size=18.5, bullet_color=T.TONES["pink"]["strong"], space_after=6, line_spacing=1.28)

    _ftr(s, 36)


def slide_32_p3372_part3(prs):
    _code_split_slide(
        prs, 37, "09 · 线段树.cpp (3/7)", "第 26–35 行：`build` 递归建树",
        P3372_CODE[25:35],
        start_ln=26, code_title="线段树.cpp (lines 26-35)", hl_lines=[3, 4, 7, 8, 9],
        card1=("1", "逐行核对建树流程", [
            "第 28 行：顺手写入 `{l, r, a[l], 0}`。",
            "第 29 行：到达叶子 **`l == r`** 时 `a[l]` 就是最终答案，直接返回。",
        ], "sky", 19.5),
        card2=("2", "状态快照（`a = [1, 5, 4, 2, 3]`）", [
            "`build(1, 1, 5)` 结束后：`t[1].sum = 15`，",
            "`t[2]=10`、`t[3]=5`，所有节点 **`tag = 0`**！",
        ], "mint", 19.5),
        code_w=590, size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, code_y=150, card1_h=236,
        bottom_left=("**复杂度**：共创建 ≤ `2n - 1` 个有效区间，总时间严格 **`O(n)`**！", "mint", 19.5),
    )


def slide_33_p3372_part4(prs):
    _code_split_slide(
        prs, 38, "09 · 线段树.cpp (4/7)", "第 36–51 行：`update` 区间修改",
        P3372_CODE[35:51],
        start_ln=36, code_title="线段树.cpp (lines 36-51)", hl_lines=[3, 5, 6, 9, 15],
        card1=("1", "命中即停（第 38–43 行）", [
            "当 `[t[u].l, t[u].r]` **完全落在 `[L, R]` 内**：",
            "`sum` 加 **`len × v`**，贴 **`tag += v`** 即返回！",
        ], "mint", 19.0),
        card2=("2", "向下拆分与回溯（第 44–50 行）", [
            "未全包时先 **`pushdown(u)`** 结清旧账。",
            "递归完必补 **`pushup(u)`**，防父节点过期！",
        ], "amber", 19.0),
        code_w=612, size_px=18.0, line_h_px=27.0, head_h=36, pad_y=10, code_y=146, card1_h=236,
        bottom_left=None,
    )


def slide_34_p3372_part5(prs):
    _code_split_slide(
        prs, 39, "09 · 线段树.cpp (5/7)", "第 52–66 行：`query` 区间求和",
        P3372_CODE[51:66],
        start_ln=52, code_title="线段树.cpp (lines 52-66)", hl_lines=[3, 5, 7, 10, 12],
        card1=("1", "为什么 `query` 不用 `pushup`？", [
            "`query` 只读不改，不会改变任何节点的 `sum`。",
            "但必须先 **`pushdown(u)`**，保证子孙读取到最新值！",
        ], "sky", 19.5),
        card2=("2", "状态快照（官方样例第 1 次查询）", [
            "`query(1, 2, 4)` 命中 `[2,2]=5`、`[3,3]=4`、`[4,4]=2`。",
            "`ret` 累加返回 **`11`**，与官方样例完全一致！",
            "`L <= mid` / `R > mid` 与 `update` 完全对称！",
        ], "mint", 19.5),
        code_w=594, size_px=18.5, line_h_px=28.0, head_h=36, pad_y=12, code_y=154, card1_h=224,
        bottom_left=None,
    )


def slide_35_p3372_part6(prs):
    _code_split_slide(
        prs, 40, "09 · 线段树.cpp (6/7)", "第 67–81 行：`main()` 读入与操作 1",
        P3372_CODE[66:81],
        start_ln=67, code_title="线段树.cpp (lines 67-81)", hl_lines=[5, 6, 7, 12, 15],
        card1=("1", "建树前的 3 步固定模板", [
            "读入 `n, m` 并从下标 **`1`** 读入 `a[1..n]`。",
            "调用 **`build(1, 1, n);`** 别忘了！漏写整棵树都是 0！",
        ], "sky", 19.5),
        card2=("2", "操作 1 的类型细节", [
            "端点 `l, r` 用 `int`，增量 **`v`** 必用 **`ll`**！",
            "卡常题可在 `cin >> n` 前补 `sync_with_stdio(false)`。",
            "调用入口统一为 **`update(1, l, r, v)`**！",
        ], "amber", 19.5),
        code_w=560, size_px=18.5, line_h_px=28.0, head_h=36, pad_y=12, code_y=154, card1_h=224,
        bottom_left=None,
    )


def slide_36_p3372_part7(prs):
    _code_split_slide(
        prs, 41, "09 · 线段树.cpp (7/7)", "第 82–93 行：`main()` 操作 2 与收尾",
        P3372_CODE[81:],
        start_ln=82, code_title="线段树.cpp (lines 82-93)", hl_lines=[2, 6, 8],
        card1=("1", "操作 2：查询与换行", [
            "调用 **`query(1, l, r)`** 输出区间 `[l, r]` 最新和。",
            "输出使用 **`'\\n'`**，避免 `endl` 频繁刷新缓冲区导致 TLE！",
        ], "mint", 19.5),
        card2=("2", "全 93 行复杂度与样例核对", [
            "建树 **`O(n)`** · 单次改/查 **`O(log n)`** · 空间 **`4n`**。",
            "官方样例输出：**`11`、`8`、`20`**（编译 0 警告已实测通过）！",
        ], "violet", 19.5),
        code_w=594, size_px=18.5, line_h_px=28.0, head_h=36, pad_y=12, code_y=148, card1_h=236,
        bottom_left=("**恭喜通关！** 93 行 `线段树.cpp`\n已 100% 完整呈现在第 35–41 页！", "mint", 19.0),
    )


# =====================================================================
# Part 5: 线段树双懒标记：区间乘 + 区间加（洛谷 P3373）(Slides 42–51)
# =====================================================================
def slide_p3373_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09B · 进阶模板：P3373", "线段树双懒标记：区间乘 + 区间加")

    add_card(s, 64, 152, 560, 272, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_badge_title_row(s, 92, 176, 504, "题", "题目要求（`n, q ≤ 10^{5}`，对 `m` 取模）", tone="violet", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 92, 232, 504, 178, [
        "**操作 1**：`1 x y k` —— `[x, y]` 每个数 **`× k`**。",
        "**操作 2**：`2 x y k` —— `[x, y]` 每个数 **`+ k`**。",
        "**操作 3**：`3 x y` —— 输出 `[x, y]` 和 **`% mod`**。",
    ], size=19.8, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.34)

    add_card(s, 656, 152, 560, 272, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_badge_title_row(s, 684, 176, 504, "!", "双懒标记 3 条黄金铁律", tone="amber", r=19, num_size=17, title_size=22.5)
    add_bullets(s, 684, 232, 504, 178, [
        "节点维护统一仿射变换：**`v → v × mul + add`**。",
        "**`mul` 初值与清零值必须是 `1`**（写成 `0` 全清零！）。",
        "每步乘加都 **`% mod`**，所有值与标记开 **`ll`**！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.34)

    add_table(
        s, 64, 448, 1152, 198,
        headers=["官方样例操作（`mod = 38`，初值 `[1,5,4,2,3]`）", "操作后序列", "输出"],
        rows=[
            ["`2 1 4 1` → `3 2 5`（`[1,4]+1`，查 `[2,5]`）", "`[2, 6, 5, 3, 3]`", "**`17`**"],
            ["`1 2 4 2`（`[2,4] × 2`）", "`[2, 12, 10, 6, 3]`", "—"],
            ["`2 3 5 5` → `3 1 4`（`[3,5]+5`，查 `[1,4]`）", "`[2, 12, 15, 11, 8]`", "**`2`**"],
        ],
        col_widths=[530, 420, 202],
        header_size=19.0, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "mint"],
    )
    _ftr(s, 42)


def slide_p3373_order_diagram(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09B · P3373 核心推导", "下传顺序对比：先 `+3` 再 `×2` 到底等于几？")

    # 顶部真实值基准条
    add_card(s, 64, 144, 1152, 82, tone="sky", radius=14)
    add_chip(s, 86, 166, 134, 38, "真实基准", tone="sky", size=17)

    add_rect(s, 240, 156, 250, 58, fill=T.WHITE, border=T.PRIMARY_LIGHT, border_w=1.8, radius=10)
    add_text(s, 244, 156, 242, 58, "原 **`[4, 6]`**\n`len = 2, sum = 10`", size=16.0, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18)

    add_arrow(s, 496, 185, 558, 185, color=T.PRIMARY, width_px=2.6)
    add_text(s, 502, 153, 52, 26, "+3", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 564, 156, 224, 58, fill=T.WHITE, border=T.PRIMARY_LIGHT, border_w=1.8, radius=10)
    add_text(s, 568, 156, 216, 58, "加 3 后 **`[7, 9]`**\n`sum = 16`", size=16.0, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18)

    add_arrow(s, 794, 185, 856, 185, color=T.PRIMARY, width_px=2.6)
    add_text(s, 800, 153, 52, 26, "×2", size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 862, 156, 332, 58, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.2, radius=10)
    add_text(s, 866, 156, 324, 58, "`[(4+3)×2, (6+3)×2] = [14, 18]`\n**真实总和 = 32**", size=16.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18)

    # 左卡：正确顺序（先乘后加）
    cw, cy, ch = 562, 246, 320
    add_card(s, 64, cy, cw, ch, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 88, cy + 16, cw - 48, "√", "正确：先乘后加（`v = v × mul + add`）", tone="mint", r=17, num_size=16, title_size=21.0, title_color=T.TONES["mint"]["text"])

    lx = 92
    lw = cw - 56
    ok_steps = [
        ("初值 `(1, 0)` → 执行 ① **`+3`**", "`(mul=1, add=3)`", "slate"),
        ("执行 ② **`×2`**：`mul` 与 **`add`** 同乘", "`(mul=2, add=6)`", "mint"),
        ("新和 `10×2 + 2×6 = 20 + 12`", "**`= 32` √**", "mint"),
    ]
    for si, (desc, res, tone_s) in enumerate(ok_steps):
        sy = cy + 68 + si * 78
        if si > 0:
            add_arrow(s, lx + lw / 2, sy - 20, lx + lw / 2, sy - 2, color=T.TONES["mint"]["strong"], width_px=2.4)
        tn_s = T.TONES[tone_s]
        add_rect(s, lx, sy, lw, 56, fill=tn_s["fill"], border=tn_s["strong"] if si == 2 else tn_s["border"], border_w=2.2 if si == 2 else 1.4, radius=10)
        add_text(s, lx + 14, sy, lw * 0.62, 56, desc, size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, lx + lw * 0.62, sy, lw * 0.36, 56, res, size=16.5, color=tn_s["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # 右卡：错误顺序（漏乘 add）
    rx = 654
    add_card(s, rx, cy, cw, ch, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_badge_title_row(s, rx + 24, cy + 16, cw - 48, "X", "错误：先加后乘 / 忘把 `add` 也乘 `mul`", tone="pink", r=17, num_size=16, title_size=21.0, title_color=T.TONES["pink"]["text"])

    rrx = rx + 28
    bad_steps = [
        ("初值 `(1, 0)` → 执行 ① **`+3`**", "`(mul=1, add=3)`", "slate"),
        ("执行 ② **`×2`**：**忘把 `add` 乘 2!**", "`(mul=2, add=3)`", "pink"),
        ("新和 `10×2 + 2×3 = 20 + 6`", "**`= 26 ≠ 32`**", "pink"),
    ]
    for si, (desc, res, tone_s) in enumerate(bad_steps):
        sy = cy + 68 + si * 78
        if si > 0:
            add_arrow(s, rrx + lw / 2, sy - 20, rrx + lw / 2, sy - 2, color=T.TONES["pink"]["strong"], width_px=2.4)
        tn_s = T.TONES[tone_s]
        add_rect(s, rrx, sy, lw, 56, fill=tn_s["fill"], border=tn_s["strong"] if si == 2 else tn_s["border"], border_w=2.2 if si == 2 else 1.4, radius=10)
        add_text(s, rrx + 14, sy, lw * 0.62, 56, desc, size=16.5, color=T.TEXT, bold=True, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
        add_text(s, rrx + lw * 0.62, sy, lw * 0.36, 56, res, size=16.5, color=tn_s["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_callout(s, 64, 586, 1152, 66, "**`(v × m1 + d1) × m2 + d2 = v × (m1 × m2) + (d1 × m2 + d2)`** —— 乘标记一来，旧 `mul, add` **一起乘**！", tone="violet", size=19.0)
    _ftr(s, 43)


def slide_p3373_code1(prs):
    _code_split_slide(
        prs, 44, "09B · P3373 代码 (1/8)", "第 1–15 行：取模、`node` 与 `pushup`",
        P3373_CODE[:15],
        start_ln=1, code_title="p3373_segtree2.cpp (1/8)", hl_lines=[6, 10, 14],
        card1=("1", "结构体新增 `mul` 与 `add`", [
            "`node` 维护 **`sum, mul, add`**（均 `ll`）。",
            "表示欠儿子的组合操作：`v → v × mul + add`。",
        ], "violet", 19.0),
        card2=("2", "处处取模防爆 `ll`", [
            "`mod` 用 **`ll`** 存储（兼容 `571373` 与 `10^{9}+7`）。",
            "`pushup` 合并时立刻 **`% mod`**，防止越界。",
        ], "sky", 19.0),
        code_w=706, size_px=18.0, line_h_px=25.5, head_h=34, pad_y=10, code_y=146, card1_h=236,
        bottom_left=("**注意**：`mul` 单位元是 **`1`**，不是 `0`！", "amber", 18.5),
    )


def slide_p3373_code2(prs):
    _code_split_slide(
        prs, 45, "09B · P3373 代码 (2/8)", "第 16–31 行：`apply` 与 `pushdown`",
        P3373_CODE[15:31],
        start_ln=16, code_title="p3373_segtree2.cpp (2/8)", hl_lines=[4, 5, 6, 10, 14, 15],
        card1=("1", "封装 `apply(u, m, d)`", [
            "同时更新 `sum`、`mul` 与 **`add × m + d`**。",
            "即使 `m = 0`（全区间清零）也完全正确！",
        ], "mint", 19.0),
        card2=("2", "`pushdown` 清空为 **`(1, 0)`**", [
            "第 25 行：`(mul == 1 && add == 0)` 无标记直接返回。",
            "第 29–30 行：清空成 **`mul = 1, add = 0`**！",
        ], "pink", 19.0),
        code_w=646, size_px=17.8, line_h_px=25.8, head_h=34, pad_y=10, code_y=146, card1_h=236,
        bottom_left=None,
    )


def slide_p3373_code3(prs):
    _code_split_slide(
        prs, 46, "09B · P3373 代码 (3/8)", "第 32–41 行：`build` 初始化双懒标记",
        P3373_CODE[31:41],
        start_ln=32, code_title="p3373_segtree2.cpp (3/8)", hl_lines=[3, 7, 8, 9],
        card1=("1", "初始 `mul = 1, add = 0`", [
            "第 34 行：**`{l, r, a[l] % mod, 1, 0}`**！",
            "若误把 `mul` 写成 `0`，整棵树一 `pushdown` 就全变 0！",
        ], "amber", 19.5),
        card2=("2", "先取模再回溯 `pushup`", [
            "叶子 `a[l]` 先 **`% mod`**，保证 `sum < mod`。",
            "复杂度仍为严格 **`O(n)`**。",
        ], "mint", 19.5),
        code_w=626, size_px=18.5, line_h_px=29.0, head_h=36, pad_y=14, code_y=154, card1_h=232,
        bottom_left=("**溢出演算**：当 `mod = 10^{9}+7` 时，`sum × m + len × d` 约 `10^{18} < LLONG_MAX`（`9.22 × 10^{18}`），安全！", "sky", 18.0),
    )


def slide_p3373_code4(prs):
    _code_split_slide(
        prs, 47, "09B · P3373 代码 (4/8)", "第 42–56 行：`updateMul` 区间乘法",
        P3373_CODE[41:56],
        start_ln=42, code_title="p3373_segtree2.cpp (4/8)", hl_lines=[3, 5, 8, 14],
        card1=("1", "完全包含：调用 `apply(u, v, 0)`", [
            "把区间乘 `v` 视作仿射变换 **`(m = v, d = 0)`**。",
            "同步更新 `sum`、`mul` 与 **`add ×= v`**！",
        ], "violet", 19.0),
        card2=("2", "骨架完全沿用 `P3372`", [
            "未全包时先 **`pushdown(u)`**，再递归左右子树。",
            "返回前必补 **`pushup(u)`** 汇总最新 `sum`。",
        ], "mint", 19.0),
        code_w=620, size_px=18.0, line_h_px=25.5, head_h=34, pad_y=10, code_y=146, card1_h=236,
        bottom_left=("**记住**：乘法改区间时，**旧 `add` 标记也会自动乘上 `v`**！", "amber", 18.5),
    )


def slide_p3373_code5(prs):
    _code_split_slide(
        prs, 48, "09B · P3373 代码 (5/8)", "第 57–71 行：`updateAdd` 区间加法",
        P3373_CODE[56:71],
        start_ln=57, code_title="p3373_segtree2.cpp (5/8)", hl_lines=[3, 5, 8, 14],
        card1=("1", "完全包含：调用 `apply(u, 1, v)`", [
            "把区间加 `v` 视作仿射变换 **`(m = 1, d = v)`**。",
            "`sum += len × v`、`mul` 不变、**`add += v`**！",
        ], "sky", 19.0),
        card2=("2", "乘与加为何能任意交替？", [
            "因为 **`apply`** 统一维护了“先乘后加”的闭环。",
            "不管外部先加后乘还是先乘后加，标记始终正确！",
        ], "mint", 19.0),
        code_w=620, size_px=18.0, line_h_px=25.5, head_h=34, pad_y=10, code_y=146, card1_h=236,
        bottom_left=("**进阶**：也可合并为单个 `update(u, L, R, m, d)` 函数省一半行数！", "slate", 18.5),
    )


def slide_p3373_code6(prs):
    _code_split_slide(
        prs, 49, "09B · P3373 代码 (6/8)", "第 72–84 行：`query` 区间求和取模",
        P3373_CODE[71:84],
        start_ln=72, code_title="p3373_segtree2.cpp (6/8)", hl_lines=[3, 4, 5, 9, 11],
        card1=("1", "每合并一次立刻 **`% mod`**", [
            "左儿子返回值与右儿子返回值相加后立刻取模。",
            "若 `mod` 很大，`ret` 也不会逼近溢出边界。",
        ], "sky", 19.0),
        card2=("2", "下传仍不能省！", [
            "只有完全包含 `[L, R]` 时 `t[u].sum` 才是最新。",
            "一旦往下拆分，先 **`pushdown(u)`** 再递归！",
        ], "amber", 19.0),
        code_w=626, size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, code_y=152, card1_h=232,
        bottom_left=("**核对**：单次 `query` 时间复杂度严格 **`O(log n)`**。", "mint", 19.0),
    )


def slide_p3373_code7(prs):
    _code_split_slide(
        prs, 50, "09B · P3373 代码 (7/8)", "第 85–97 行：`main()` 读入与建树",
        P3373_CODE[84:97],
        start_ln=85, code_title="p3373_segtree2.cpp (7/8)", hl_lines=[5, 8, 13],
        card1=("1", "读入顺序别搞反！", [
            "洛谷 `P3373` 第一行依次是 **`n, q, mod`**。",
            "先读完 `a[1..n]` 再调用 **`build(1, 1, n);`**。",
        ], "amber", 19.0),
        card2=("2", "快读与循环读操作", [
            "大数据量必加 `sync_with_stdio(false);`。",
            "每轮先读 **`op, l, r`**，再按需读 `v`。",
        ], "violet", 19.0),
        code_w=604, size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, code_y=152, card1_h=232,
        bottom_left=("**提醒**：操作 3 没有参数 `k`，**不要**提前统一 `cin >> v;`！", "amber", 18.5),
    )


def slide_p3373_code8(prs):
    _code_split_slide(
        prs, 51, "09B · P3373 代码 (8/8)", "第 98–112 行：`main()` 操作分发与收尾",
        P3373_CODE[97:],
        start_ln=98, code_title="p3373_segtree2.cpp (8/8)", hl_lines=[1, 4, 6, 9, 12],
        card1=("1", "先 `v % mod` 再进树", [
            "`op == 1`：`updateMul(1, l, r, v % mod)`。",
            "`op == 2`：`updateAdd(1, l, r, v % mod)`。",
            "`op == 3`：输出 **`query(1, l, r) << '\\n'`**。",
        ], "mint", 19.0),
        card2=("2", "编译与多模数自测通过", [
            "已用 `g++-15 -std=c++17 -O2 -Wall -Wextra -Werror` 通过。",
            "样例 **`17`、`2`**；`571373` 与 `10^{9}+7` 全 AC！",
        ], "sky", 19.0),
        code_w=604, size_px=18.0, line_h_px=25.5, head_h=34, pad_y=10, code_y=146, card1_h=236,
        bottom_left=("**双懒标记通关！** 区间乘加模版直接套用！", "mint", 18.5),
    )


# =====================================================================
# Part 6: 全景对比、6 张四段式避坑卡与总结 (Slides 52–61)
# =====================================================================
def slide_37_compare_perf(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · BIT vs 线段树", "全景对比（上）：代码量、空间与常数")

    add_table(
        s, 64, 160, 1152, 364,
        headers=["对比维度", "树状数组（BIT）", "线段树（Segment Tree）"],
        rows=[
            ["核心代码行数", "**~15 行**（极简好背）", "~65 行（五函数结构固定）"],
            ["空间开销", "**`1n`**（只开 `t[Maxn + 5]`）", "`4n`（开 `struct t[Maxn << 2]`）"],
            ["时间常数", "**极小**（纯循环 + 位运算）", "稍大（递归函数调用）"],
            ["调试难度", "**极低**（不易写错）", "中等（盯紧 `pushdown / pushup`）"],
        ],
        col_widths=[250, 451, 451],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "mint", "mint", None],
    )

    add_callout(s, 64, 554, 1152, 88, "同样都是 `O(log n)`，**`n = 5 × 10^{5}` 时 BIT 通常比线段树快 2~4 倍、内存少 4 倍以上**！\n卡常题或单点改区间和题，树状数组永远是第一选择！", tone="mint", size=20.5)
    _ftr(s, 52)


def slide_38_compare_scenarios(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · BIT vs 线段树", "全景对比（下）：考场题型怎么选？")

    add_table(
        s, 64, 160, 1152, 364,
        headers=["题目操作类型", "树状数组（BIT）", "线段树（Segment Tree）"],
        rows=[
            ["单点修改 + 区间求和", "**首选！**（P3374）", "可行，略大材小用"],
            ["区间加 + 单点查询", "**首选！**（差分，P3368）", "可行，代码长 4 倍"],
            ["区间加 + 区间求和", "双 BIT 较绕弯", "**首选！**（P3372）"],
            ["动态最值 / 乘加 / 合并", "基本不行或极难", "**唯一正解！**（P3373 等）"],
        ],
        col_widths=[300, 426, 426],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", "mint", "sky", "sky"],
    )

    add_callout(s, 64, 554, 1152, 88, "考场黄金法则：**“能用前缀和不用 BIT，能用 BIT 不用线段树；**\n**一旦碰到区间最值、区间赋值或复杂懒标记，果断敲 `线段树.cpp`！”**", tone="amber", size=20.5)
    _ftr(s, 53)


def slide_39_pitfall_1(prs):
    _pitfall_slide(
        prs, 54, "11 · 避坑卡 (1/6)", "线段树空间只开 `2n` 导致 RE",
        "以为 `n` 个叶子对应二叉树最多 `2n` 个节点，忽略了 `n` 不是 `2` 的幂时会多出一层“尾巴”。",
        [
            "struct node",
            "{",
            "    int l, r;",
            "} t[Maxn << 1];",
        ],
        "wrong_2n.cpp", "当 n = 9 时访问到 t[25]，直接 RE！",
        [
            "struct node",
            "{",
            "    int l, r;",
            "} t[Maxn << 2];",
        ],
        "right_4n.cpp", "严格保证编号 < 4n，安全零越界！",
        "写线段树第一件事：数组下标括号里永远写 **`Maxn << 2`**（`4` 倍空间）！",
        hl_wrong=[4], hl_right=[4],
    )


def slide_40_pitfall_2(prs):
    _pitfall_slide(
        prs, 55, "11 · 避坑卡 (2/6)", "`pushdown` 懒标记误写成赋值 `=`",
        "对同一区间连续两次 `update` 后再 `pushdown`，误以为子节点原本没有待下传的 `tag`。",
        [
            "t[u << 1].tag = v;",
            "t[u << 1 | 1].tag = v;",
            "t[u].tag = 0;",
        ],
        "wrong_assign.cpp", "直接覆盖旧欠条，先前的修改全丢！",
        [
            "t[u << 1].tag += v;",
            "t[u << 1 | 1].tag += v;",
            "t[u].tag = 0;",
        ],
        "right_plus_eq.cpp", "新旧欠条叠加累计，一分不漏！",
        "区间加的欠条是**累加债**：只要是给儿子传递加标记，一律写 **`+=`**！",
        hl_wrong=[1, 2], hl_right=[1, 2],
    )


def slide_41_pitfall_3(prs):
    _pitfall_slide(
        prs, 56, "11 · 避坑卡 (3/6)", "下传完忘清零父节点 `t[u].tag`",
        "写了左儿子和右儿子的 `sum +=` 与 `tag +=`，手快直接结束了 `pushdown`，忘了撕掉父节点欠条。",
        [
            "t[u << 1].tag += v;",
            "t[u << 1 | 1].tag += v;",
            "// 忘记清零 t[u].tag!",
        ],
        "wrong_no_clear.cpp", "下次再经过 u 会重复发钱，答案翻倍 WA！",
        [
            "t[u << 1].tag += v;",
            "t[u << 1 | 1].tag += v;",
            "t[u].tag = 0;",
        ],
        "right_clear.cpp", "欠条发完当场作废，保证只生效一次！",
        "检查 `pushdown` 末尾永远要以 **`t[u].tag = 0;`** 收尾，少这一行必 WA！",
        hl_wrong=[3], hl_right=[3],
    )


def slide_42_pitfall_4(prs):
    _pitfall_slide(
        prs, 57, "11 · 避坑卡 (4/6)", "区间加时忘乘区间长度 `(r - l + 1)`",
        "区间 `[l, r]` 每个元素都 `+v`，误把整个区间的总和只加了 `v`，或算长度时漏掉了 **`+ 1`**。",
        [
            "t[u].sum += v;",
            "// 或漏 + 1:",
            "t[u].sum += (t[u].r - t[u].l) * v;",
        ],
        "wrong_len.cpp", "节点总和少算元素个数，查询立刻错！",
        [
            "int len = t[u].r - t[u].l + 1;",
            "t[u].sum += len * v;",
            "t[u].tag += v;",
        ],
        "right_len.cpp", "闭区间 [l, r] 元素个数必为 r - l + 1！",
        "看到 `sum +=`，立刻反射：**“有几个数？闭区间 `(r - l + 1)` 乘上 `v`！”**",
        hl_wrong=[1, 3], hl_right=[1, 2],
    )


def slide_43_pitfall_5(prs):
    _pitfall_slide(
        prs, 58, "11 · 避坑卡 (5/6)", "递归前漏 `pushdown` 或返回前漏 `pushup`",
        "改完子树后忘了回溯更新父亲的 `sum`，或在 `query` 拆分前没把父亲的旧账发给儿子。",
        [
            "// update 拆分分支",
            "if (L <= mid) update(...);",
            "if (R > mid) update(...);",
            "// 漏了 pushdown 和 pushup!",
        ],
        "wrong_miss_push.cpp", "父节点 sum 过期，或儿子读到旧数据！",
        [
            "pushdown(u);",
            "if (L <= mid) update(...);",
            "if (R > mid) update(...);",
            "pushup(u);",
        ],
        "right_push.cpp", "下钻前必 pushdown，回溯前必 pushup！",
        "**下钻先 `pushdown`，回头必 `pushup`**（`query` 只下钻不修改，只需前者）！",
        hl_wrong=[4], hl_right=[1, 4],
    )


def slide_44_pitfall_6(prs):
    _pitfall_slide(
        prs, 59, "11 · 避坑卡 (6/6)", "BIT 传入 `x = 0` 死循环与爆 `int`",
        "题目下标从 `0` 开始却没整体 `+1` 直接传给 `add(0, v)`，或求和数组开 `int` 导致负数溢出。",
        [
            "int t[Maxn + 5];",
            "for (int i = 0; i < n; i++)",
            "    add(i, a[i]);",
        ],
        "wrong_bit0.cpp", "lowbit(0) = 0 死循环 TLE，且总和爆 int！",
        [
            "ll t[Maxn + 5];",
            "for (int i = 1; i <= n; i++)",
            "    add(i, a[i]);",
        ],
        "right_bit1.cpp", "1-based 安全推进，ll 稳稳托住大数据！",
        "树状数组双底线：**下标从 `1` 开始，求和变量一律开 `long long`！**",
        hl_wrong=[1, 2, 3], hl_right=[1, 2, 3],
    )


def slide_45_cheatsheet(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 本讲总结", "BIT & 线段树考场核心速查卡")

    add_card(s, 64, 152, 560, 416, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_badge_title_row(s, 92, 176, 504, "1", "树状数组（BIT）速记", tone="mint", r=19, num_size=17, title_size=24)
    add_bullets(s, 92, 236, 504, 308, [
        "**`lowbit`**：`return x & -x;`。",
        "**单点加**：`x <= n; x += lowbit(x)`。",
        "**前缀和**：`x > 0; x -= lowbit(x)`。",
        "**区间和**：`ask(r) - ask(l - 1)`。",
        "**差分 / 逆序对**：端点加减；`i - ask(rk)`。",
    ], size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.30)

    add_card(s, 656, 152, 560, 416, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_badge_title_row(s, 684, 176, 504, "2", "线段树（`线段树.cpp`）五件套", tone="sky", r=19, num_size=17, title_size=24)
    add_bullets(s, 684, 236, 504, 308, [
        "**空间结构**：`struct node t[Maxn << 2];`。",
        "**`pushup`**：左右儿子合并更新父亲。",
        "**`pushdown`**：`sum+=len*v`、`tag+=v`、清零。",
        "**`build`**：`O(n)` 后序建树，初值 `{l, r, a[l], 0}`。",
        "**双懒标记**：`mul=1`；`add = add * m + d`。",
    ], size=18.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.30)

    add_callout(s, 64, 588, 1152, 60, "共同底线：**下标统一从 `1` 开始** · **总和与标记统一开 `long long`** · **大数据加快速 IO 与 `'\\n'`**！", tone="amber", size=20)
    _ftr(s, 60)


def slide_46_practice(prs):
    s = add_blank_slide(prs)
    _hdr(s, "12 · 本讲总结", "课后必刷题单与下一步路线")

    add_table(
        s, 64, 158, 1152, 356,
        headers=["题号", "题目名称", "核心练习点", "推荐工具"],
        rows=[
            ["P3374", "【模板】树状数组 1", "单点加 + 区间求和", "BIT"],
            ["P3368", "【模板】树状数组 2", "差分 + 区间加单点查", "BIT + 差分"],
            ["P3372", "【模板】线段树 1", "区间加 + 区间和懒标记", "`线段树.cpp`"],
            ["P3373", "【模板】线段树 2", "乘加双懒标记（√ 已精讲）", "线段树"],
            ["P1908", "逆序对", "离散化 + 桶 BIT（√ 已精讲）", "BIT"],
        ],
        col_widths=[146, 326, 420, 260],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["mint", "mint", "sky", "violet", "amber"],
    )

    add_callout(s, 64, 542, 1152, 102, "从第 15 讲 **ST 表** 到第 16 讲 **树状数组与线段树**，你已打通中级数据结构两大支柱！\n把 `P3374`、`P3368`、`P1908`、`P3372`、`P3373` 全部亲手 AC 一遍，再向**动态最值与图论 / DP** 冲刺！", tone="mint", size=20.0)
    _ftr(s, 61)


def build():
    prs = new_deck()
    slides = [
        # Part 0: 封面与全景 (01–04)
        slide_01_cover,
        slide_02_roadmap,
        slide_03_static_vs_dynamic,
        slide_04_evolution_table,
        # Part 1: 树状数组 BIT (05–17)
        slide_05_lowbit,
        slide_06_lowbit_table,
        slide_07_bit_diagram,
        slide_08_bit_add,
        slide_09_bit_add_trace,
        slide_10_bit_ask,
        slide_11_bit_ask_trace,
        slide_12_bit_diff_idea,
        slide_13_p3368_code,
        slide_14_p3374_intro,
        slide_15_p3374_code1,
        slide_16_p3374_code2,
        slide_17_p3374_code3,
        # Part 1.5: P1908 逆序对 (18–22)
        slide_p1908_intro,
        slide_p1908_diagram,
        slide_p1908_code1,
        slide_p1908_code2,
        slide_p1908_code3,
        # Part 3: 线段树原理 (23–33)
        slide_18_why_segtree,
        slide_19_segtree_struct,
        slide_20_why_4n,
        slide_21_node_pushup,
        slide_22_build_code,
        slide_23_build_complexity,
        slide_24_query_tree,
        slide_25_query_code,
        slide_26_lazy_concept,
        slide_27_pushdown_visual,
        slide_28_update_tree,
        # Part 4: P3372 全 93 行逐行精讲 (34–41)
        slide_29_p3372_intro,
        slide_30_p3372_part1,
        slide_31_p3372_part2,
        slide_32_p3372_part3,
        slide_33_p3372_part4,
        slide_34_p3372_part5,
        slide_35_p3372_part6,
        slide_36_p3372_part7,
        # Part 5: P3373 双懒标记区间乘加 (42–51)
        slide_p3373_intro,
        slide_p3373_order_diagram,
        slide_p3373_code1,
        slide_p3373_code2,
        slide_p3373_code3,
        slide_p3373_code4,
        slide_p3373_code5,
        slide_p3373_code6,
        slide_p3373_code7,
        slide_p3373_code8,
        # Part 6: 对比、避坑卡与总结 (52–61)
        slide_37_compare_perf,
        slide_38_compare_scenarios,
        slide_39_pitfall_1,
        slide_40_pitfall_2,
        slide_41_pitfall_3,
        slide_42_pitfall_4,
        slide_43_pitfall_5,
        slide_44_pitfall_6,
        slide_45_cheatsheet,
        slide_46_practice,
    ]
    assert len(slides) == TOTAL, f"Expected {TOTAL} slides, got {len(slides)}"
    for fn in slides:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
