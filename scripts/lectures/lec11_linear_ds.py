"""生成第 11 讲 PPTX：链表、栈与队列（CinnamoFan 天空浅蓝白主题，38 页课堂投影大字精讲版）."""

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

TOTAL = 38
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 11 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "11-链表、栈与队列.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# 课堂投影大字标准（1280 x 720 px, 1 px = 0.75 pt）
HDR_KICKER = 18
HDR_TITLE = 38
FTR_SIZE = 15
CODE_TITLE_SZ = 16.0

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
SINGLY_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int val[Maxn + 5], nxt[Maxn + 5];",
    "int head = -1, idx = 0;",
    "void addHead(int x)",
    "{",
    "    val[idx] = x;",
    "    nxt[idx] = head;",
    "    head = idx++;",
    "}",
    "void addAfter(int k, int x)",
    "{",
    "    val[idx] = x;",
    "    nxt[idx] = nxt[k];",
    "    nxt[k] = idx++;",
    "}",
    "void removeAfter(int k)",
    "{",
    "    if (nxt[k] != -1)",
    "        nxt[k] = nxt[nxt[k]];",
    "}",
    "int main()",
    "{",
    "    addHead(30);",
    "    addHead(20);",
    "    addHead(10);",
    "    addAfter(1, 25);",
    "    removeAfter(2);",
    "    for (int i = head; i != -1; i = nxt[i])",
    "        cout << val[i] << ' ';",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

P1160_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int l[Maxn + 5], r[Maxn + 5];",
    "bool del[Maxn + 5];",
    "void addRight(int k, int x)",
    "{",
    "    l[x] = k;",
    "    r[x] = r[k];",
    "    l[r[k]] = x;",
    "    r[k] = x;",
    "}",
    "void addLeft(int k, int x)",
    "{",
    "    addRight(l[k], x);",
    "}",
    "void removeNode(int x)",
    "{",
    "    r[l[x]] = r[x];",
    "    l[r[x]] = l[x];",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n;",
    "    r[0] = l[0] = 1;",
    "    l[1] = r[1] = 0;",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        int k, p;",
    "        cin >> k >> p;",
    "        if (p == 0)",
    "            addLeft(k, i);",
    "        else",
    "            addRight(k, i);",
    "    }",
    "    cin >> m;",
    "    while (m--)",
    "    {",
    "        int x;",
    "        cin >> x;",
    "        if (del[x])",
    "            continue;",
    "        del[x] = true;",
    "        removeNode(x);",
    "    }",
    "    for (int i = r[0]; i != 0; i = r[i])",
    "        cout << i << ' ';",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]

PAREN_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "char st[Maxn + 5];",
    "bool isPair(char a, char b)",
    "{",
    "    if (a == '(' && b == ')')",
    "        return true;",
    "    if (a == '[' && b == ']')",
    "        return true;",
    "    if (a == '{' && b == '}')",
    "        return true;",
    "    return false;",
    "}",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    int top = 0;",
    "    for (int i = 0; i < (int)s.size(); i++)",
    "    {",
    "        char c = s[i];",
    "        if (c == '(' || c == '[' || c == '{')",
    "            st[++top] = c;",
    "        else if (c == ')' || c == ']' || c == '}')",
    "        {",
    "            if (top == 0 || !isPair(st[top], c))",
    "            {",
    "                cout << \"NO\\n\";",
    "                return 0;",
    "            }",
    "            top--;",
    "        }",
    "    }",
    "    if (top == 0)",
    "        cout << \"YES\\n\";",
    "    else",
    "        cout << \"NO\\n\";",
    "    return 0;",
    "}",
]

P1449_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "using namespace std;",
    "typedef long long ll;",
    "ll st[Maxn + 5];",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    int top = 0;",
    "    ll num = 0;",
    "    for (int i = 0; i < (int)s.size(); i++)",
    "    {",
    "        char c = s[i];",
    "        if (c == '@')",
    "            break;",
    "        if (c >= '0' && c <= '9')",
    "            num = num * 10 + (c - '0');",
    "        else if (c == '.')",
    "        {",
    "            st[++top] = num;",
    "            num = 0;",
    "        }",
    "        else",
    "        {",
    "            ll b = st[top--];",
    "            ll a = st[top--];",
    "            if (c == '+')",
    "                st[++top] = a + b;",
    "            else if (c == '-')",
    "                st[++top] = a - b;",
    "            else if (c == '*')",
    "                st[++top] = a * b;",
    "            else if (c == '/')",
    "                st[++top] = a / b;",
    "        }",
    "    }",
    "    cout << st[top] << '\\n';",
    "    return 0;",
    "}",
]

JOSEPHUS_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 105",
    "using namespace std;",
    "int q[Maxn + 5];",
    "int main()",
    "{",
    "    int n, m;",
    "    cin >> n >> m;",
    "    int hh = 0, tt = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        q[tt] = i;",
    "        tt = (tt + 1) % Maxn;",
    "    }",
    "    while (hh != tt)",
    "    {",
    "        for (int j = 1; j < m; j++)",
    "        {",
    "            q[tt] = q[hh];",
    "            tt = (tt + 1) % Maxn;",
    "            hh = (hh + 1) % Maxn;",
    "        }",
    "        cout << q[hh] << ' ';",
    "        hh = (hh + 1) % Maxn;",
    "    }",
    "    cout << '\\n';",
    "    return 0;",
    "}",
]


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SIZE)


def _draw_node_box(s, cx, cy, w, h, top_txt, bot_txt=None, tone="sky", top_size=19, bot_size=16):
    tn = T.TONES[tone]
    add_rect(s, cx - w / 2, cy - h / 2, w, h, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=10)
    if bot_txt is None:
        add_text(
            s, cx - w / 2 + 4, cy - h / 2, w - 8, h, top_txt,
            size=top_size, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
    else:
        add_text(
            s, cx - w / 2 + 4, cy - h / 2 + 4, w - 8, h * 0.56, top_txt,
            size=top_size, color=tn["text"], bold=True,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )
        add_text(
            s, cx - w / 2 + 4, cy - h / 2 + h * 0.54, w - 8, h * 0.42, bot_txt,
            size=bot_size, color=T.TEXT_SUB,
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
            latin_family=T.F_CODE, line_spacing=1.0,
        )


def _draw_pitfall_card(s, x, y, w, h, num, tit, reason, bad, good, rule, tone):
    """结构化四段式避坑卡：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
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
            s, x + 30, y + dy + 6, w - 60, 22, lbl,
            size=16.0, color=lbl_c, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, x + 30, y + dy + 28, w - 60, bh - 34, body,
            size=16.8 if not is_code else 16.0,
            color=body_c, bold=(lbl == "自检口诀"),
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
            latin_family=T.F_CODE if is_code else T.F_CN,
            code_color=body_c,
        )


# =====================================================================
# 封面 + 学习地图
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
    add_chip(s, 178, 112, 260, 38, "CinnamoFan · 第 11 讲", tone="sky", size=17)

    add_text(s, 72, 200, 620, 144, "链表、栈\n与队列", size=56, color=T.TEXT, bold=True, line_spacing=1.2)
    add_text(s, 72, 366, 620, 36, "Linked List, Stack & Queue", size=21, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 74,
        "用最稳的**数组下标**手写三大基础数据结构：\n告别指针空悬，一次搞定插删遍历与表达式求值！",
        size=20, color=T.TEXT_SUB, line_spacing=1.52,
    )

    add_chip(s, 72, 544, 168, 42, "数组模拟链表", tone="sky", size=17)
    add_chip(s, 254, 544, 160, 42, "栈（LIFO）", tone="violet", size=17)
    add_chip(s, 428, 544, 168, 42, "队列（FIFO）", tone="mint", size=17)

    add_text(s, 72, 642, 620, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡
    add_card(s, 726, 128, 490, 476, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 754, 154, 434, 30, "本讲三大核心结构预览", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 1. 哨兵循环双链表（先箭头后节点）
    add_text(s, 754, 198, 434, 24, "双向链表：`l[x]` · `x` · `r[x]`（零指针！）", size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, 868, 248, 932, 248, color=T.PRIMARY, width_px=2.1)
    add_arrow(s, 932, 266, 868, 266, color=T.TONES["mint"]["strong"], width_px=2.1)
    add_arrow(s, 1012, 248, 1076, 248, color=T.PRIMARY, width_px=2.1)
    add_arrow(s, 1076, 266, 1012, 266, color=T.TONES["mint"]["strong"], width_px=2.1)
    for cx, txt, tone in [(826, "0", "slate"), (972, "2", "sky"), (1118, "4", "mint")]:
        add_rect(s, cx - 40, 232, 80, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=10)
        add_text(s, cx - 40, 232, 80, 48, txt, size=20, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    # 2. 栈与队列块
    add_rect(s, 756, 308, 206, 210, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 768, 320, 182, 28, "栈（LIFO）", size=19, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 768, 352, 182, 24, "后进先出 · 动栈顶", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    for i, val in enumerate(["3", "2", "1"]):
        add_rect(s, 810, 390 + i * 38, 98, 32, fill=T.WHITE, border=T.TONES["violet"]["strong"], border_w=1.5, radius=7)
        add_text(s, 810, 390 + i * 38, 98, 32, val, size=18, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    add_rect(s, 978, 308, 206, 210, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 990, 320, 182, 28, "队列（FIFO）", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 990, 352, 182, 24, "先进先出 · 头出尾进", size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    for i, val in enumerate(["1", "2", "3"]):
        add_rect(s, 1002 + i * 54, 404, 48, 46, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.5, radius=8)
        add_text(s, 1002 + i * 54, 404, 48, 46, val, size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_arrow(s, 1158, 468, 1006, 468, color=T.TONES["mint"]["strong"], width_px=2.1)
    add_text(s, 994, 476, 80, 24, "队头出", size=16, color=T.TONES["mint"]["text"], align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 1088, 476, 80, 24, "队尾进", size=16, color=T.TONES["mint"]["text"], align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

    add_chip(s, 756, 542, 428, 42, "配套：P1160 队列安排 · P1449 后缀 · P1996", tone="amber", size=16.5)


def slide_02_roadmap(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "模块三开篇：掌握三大基础线性数据结构")

    cards = [
        ("01", "数组模拟单 / 双向链表", "用 `val/nxt/head/idx` 与 `l/r` 避开指针，\n实现 `O(1)` 任意已知位置插删与遍历。", "sky", 64, 156),
        ("02", "栈（LIFO）与括号匹配", "吃透后进先出原理与 `st[] / top` 写法，\n完整 AC 多种嵌套括号合法性检验。", "violet", 656, 156),
        ("03", "后缀表达式求值（P1449）", "理解中缀转后缀直觉、多位数读取、\n先弹 `b` 再弹 `a` 与完整 AC 代码。", "amber", 64, 350),
        ("04", "队列（FIFO）与约瑟夫环", "掌握 `hh/tt` 数组队列与取模循环队列，\n独立手写排队出圈模拟衔接 STL。", "mint", 656, 350),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 174, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 28, y + 26, 504, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 80, y + 84, 452, 70, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.45)

    add_callout(
        s, 64, 558, T.CONTENT_W, 82,
        "为什么先学**数组手写**再学 STL？懂了下标怎么走，用 `stack` / `queue` 才不踩坑，也为存图打好基础！",
        tone="sky", size=20.5,
    )
    _ftr(s, page_no)


# =====================================================================
# 02 · 数组模拟单链表
# =====================================================================
def slide_03_why_linked_list(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 线性表对比", "明明有数组了，竞赛为什么还需要链表？")

    add_table(
        s, 64, 156, T.CONTENT_W, 276,
        headers=["操作场景", "普通数组 `a[]`", "链表（数组模拟）", "谁更强？"],
        rows=[
            ["按位置访问第 `k` 个", "`O(1)`（直接 `a[k]`）", "`O(n)`（顺藤摸瓜）", "数组完胜"],
            ["已知位置旁插入新元素", "`O(n)`（后面全右移）", "**`O(1)`**（只改边）", "链表完胜"],
            ["删除已知位置的元素", "`O(n)`（后面全左移）", "**`O(1)`**（跨过去）", "链表完胜"],
            ["内存空间分布特点", "必须连续一大块", "逻辑相连、下标随意", "各有所长"],
        ],
        col_widths=[280, 326, 326, 220],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "mint", None],
    )

    add_card(s, 64, 464, 560, 176, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 488, 500, 32, "生活类比：电影院连座 vs 高铁车厢", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 94, 534, 500, 82, "数组像连座：找第 5 座极快，但插人整排右移。\n链表像车厢：**断开挂钩再接上就行！**", size=19.5, color=T.TEXT, line_spacing=1.48)

    add_card(s, 656, 464, 560, 176, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 488, 500, 32, "竞赛铁律：避开 `new` 与裸指针！", size=22.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 686, 534, 500, 82, "动态指针申请慢、易内存泄漏和段错误 RE。\n用**静态数组 + 整数下标**模拟，又快又稳！", size=19.5, color=T.TEXT, line_spacing=1.48)
    _ftr(s, page_no)


def slide_04_singly_vars(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 数组模拟单链表", "4 个核心变量：`val`、`nxt`、`head`、`idx`")

    # 顶部图解卡片（先画箭头再画节点）
    add_card(s, 64, 152, T.CONTENT_W, 188, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 92, 168, 1096, 28,
        "每个下标 `x` 就是一个节点，`val[x]` 存值，`nxt[x]` 存下一个节点的下标（`-1` 表示末尾）",
        size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    xs = [166, 396, 626, 856, 1086]
    add_arrow(s, xs[0] + 54, 272, xs[1] - 78, 272, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, xs[1] + 78, 272, xs[2] - 78, 272, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, xs[2] + 78, 272, xs[3] - 78, 272, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, xs[3] + 78, 272, xs[4] - 58, 272, color=T.TEXT_MUTED, width_px=2.4)

    _draw_node_box(s, xs[0], 272, 108, 56, "head=2", None, tone="amber", top_size=18)
    for cx, idx_s, v_s, n_s, tone in [
        (xs[1], "下标 2", "10", "nxt:1", "sky"),
        (xs[2], "下标 1", "20", "nxt:0", "sky"),
        (xs[3], "下标 0", "30", "nxt:-1", "mint"),
    ]:
        add_text(s, cx - 78, 212, 156, 24, idx_s, size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, cx - 78, 242, 74, 60, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=9)
        add_rect(s, cx - 4, 242, 82, 60, fill=T.WHITE, border=T.TONES[tone]["strong"], border_w=1.8, radius=9)
        add_text(s, cx - 78, 242, 74, 60, v_s, size=21, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, cx - 4, 242, 82, 60, n_s, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)

    _draw_node_box(s, xs[4], 272, 116, 56, "末尾 -1", None, tone="slate", top_size=18)

    # 下方 2x2 变量职责卡
    vars_info = [
        ("val[Maxn + 5]", "存放每个节点的真实数值（如 `10, 20, 30`）。", "sky", 64, 366),
        ("nxt[Maxn + 5]", "存下一节点的**数组下标**；`-1` 表示没有后继。", "mint", 656, 366),
        ("head = -1", "链表头节点下标；初始 `-1` 表示空链表。", "amber", 64, 510),
        ("idx = 0", "下一个可用的空槽编号，每建一个节点就 `idx++`。", "violet", 656, 510),
    ]
    for code_t, desc, tone, x, y in vars_info:
        add_card(s, x, y, 560, 126, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_text(s, x + 26, y + 18, 508, 34, code_t, size=22.5, color=T.TONES[tone]["text"], bold=True, latin_family=T.F_CODE, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, y + 60, 508, 50, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.35, valign=MSO_ANCHOR.MIDDLE)
    _ftr(s, page_no)


def slide_05_singly_add_head(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单链表操作 1", "头插法 `addHead(x)`：三步把新节点挂到最前面")

    steps = [
        ("01", "分配槽位并存值", "`val[idx] = x;`", "先把新数据写进 `idx` 号空位，此时它还没连进链表。", "sky", 64),
        ("02", "新节点指向旧表头", "`nxt[idx] = head;`", "让新节点先抓住旧链表的头（`head`），绝不弄丢原链！", "violet", 458),
        ("03", "表头前移并递增 idx", "`head = idx++;`", "更新 `head` 指向新节点，同时把 `idx` 移到下一个空槽。", "mint", 852),
    ]
    for num, tit, code_s, desc, tone, x in steps:
        add_card(s, x, 156, 364, 240, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, 180, 320, num, tit, tone=tone, r=19, num_size=17, title_size=22)
        add_rect(s, x + 22, 236, 320, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.3, radius=9)
        add_text(s, x + 28, 236, 308, 48, code_s, size=19, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES[tone]["text"])
        add_text(s, x + 24, 298, 316, 82, desc, size=18.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_arrow(s, 432, 276, 454, 276, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 826, 276, 848, 276, color=T.PRIMARY, width_px=2.6)

    # 下方可视化前后对比
    add_card(s, 64, 424, T.CONTENT_W, 146, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 438, 1096, 26, "示例：原链表为 `[20 (下标1) → 30 (下标0) → -1]`，执行 `addHead(10)`（此时 `idx = 2`）：", size=18.5, color=T.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE)

    # 先画箭头
    add_arrow(s, 230, 514, 316, 514, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, 474, 514, 558, 514, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 716, 514, 800, 514, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, 958, 514, 1034, 514, color=T.TEXT_MUTED, width_px=2.2)

    _draw_node_box(s, 166, 514, 128, 56, "head=2", None, tone="amber", top_size=18.5)
    _draw_node_box(s, 395, 514, 158, 60, "新 10", "idx:2 nxt:1", tone="mint", top_size=19, bot_size=16)
    _draw_node_box(s, 637, 514, 158, 60, "20", "idx:1 nxt:0", tone="sky", top_size=19, bot_size=16)
    _draw_node_box(s, 879, 514, 158, 60, "30", "idx:0 nxt:-1", tone="sky", top_size=19, bot_size=16)
    _draw_node_box(s, 1096, 514, 120, 56, "-1", None, tone="slate", top_size=19)

    add_callout(
        s, 64, 588, T.CONTENT_W, 66,
        "连续头插 `30, 20, 10` 会得到正序 `[10 → 20 → 30]`：**头插法天然具有“倒序”效果！**",
        tone="amber", size=20,
    )
    _ftr(s, page_no)


def slide_06_singly_insert_del(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单链表操作 2", "指定节点后插 `addAfter` 与删后继 `removeAfter`")

    # 左侧：addAfter
    add_card(s, 64, 156, 560, 392, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 34, "在 `k` 号节点后插入新节点 `x`", size=23, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)

    # 先画连线/箭头
    add_arrow(s, 232, 276, 304, 276, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_arrow(s, 424, 276, 488, 276, color=T.PRIMARY, width_px=2.6)
    add_line(s, 168, 314, 168, 342, color=T.TEXT_MUTED, width_px=1.6, dash=True)
    add_line(s, 168, 342, 540, 342, color=T.TEXT_MUTED, width_px=1.6, dash=True)
    add_arrow(s, 540, 342, 540, 314, color=T.TEXT_MUTED, width_px=1.6)

    _draw_node_box(s, 168, 276, 128, 60, "节点 k", "旧 nxt", tone="sky", top_size=18.5, bot_size=16)
    _draw_node_box(s, 364, 276, 120, 60, "新 x", "idx", tone="mint", top_size=18.5, bot_size=16)
    _draw_node_box(s, 540, 276, 114, 60, "原后继", "nxt[k]", tone="slate", top_size=17.5, bot_size=16)
    add_text(s, 240, 346, 260, 24, "原边断开，改经新 x 连接", size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_bullets(s, 92, 386, 504, 146, [
        "1. `val[idx] = x;` 先存值",
        "2. `nxt[idx] = nxt[k];` **先连后继！**",
        "3. `nxt[k] = idx++;` **最后改自己！**",
    ], size=19.5, space_after=10, line_spacing=1.36)

    # 右侧：removeAfter
    add_card(s, 656, 156, 560, 392, tone="white", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 684, 180, 504, 34, "删除 `k` 号节点的下一个节点", size=23, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    # 跳过箭头画在上方
    add_line(s, 760, 246, 760, 224, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_line(s, 760, 224, 1132, 224, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_arrow(s, 1132, 224, 1132, 246, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_arrow(s, 824, 276, 892, 276, color=T.TEXT_MUTED, width_px=1.6)
    add_arrow(s, 1020, 276, 1074, 276, color=T.TEXT_MUTED, width_px=1.6)

    _draw_node_box(s, 760, 276, 128, 60, "节点 k", "保留", tone="sky", top_size=18.5, bot_size=16)
    _draw_node_box(s, 956, 276, 128, 60, "nxt[k]", "被跳过", tone="pink", top_size=18.5, bot_size=16)
    _draw_node_box(s, 1132, 276, 114, 60, "再下一个", "接上", tone="mint", top_size=16.5, bot_size=16)
    add_text(s, 832, 326, 240, 24, "逻辑删除，无需清零数组", size=16, color=T.TONES["pink"]["text"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_bullets(s, 684, 386, 504, 146, [
        "先判 `if (nxt[k] != -1)` 防越界！",
        "直接跨过：`nxt[k] = nxt[nxt[k]];`",
        "遍历：`for (int i=head; i!=-1; i=nxt[i])`",
    ], size=19, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.36)

    add_callout(
        s, 64, 574, T.CONTENT_W, 74,
        "万能口诀：**先连后人，再接自己！** 若先写 `nxt[k] = idx`，原来的后继下标就永远丢了！",
        tone="pink", size=20.5,
    )
    _ftr(s, page_no)


def slide_07_singly_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单链表代码 (1/2)", "变量定义、`addHead` 与 `addAfter`（行 1–17）")

    add_code_box(
        s, 64, 144, 704, SINGLY_CODE[:17],
        title="singly_linked.cpp (1/2)", hl_lines=[4, 5, 9, 10, 15, 16],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 792, 144, 424, 248, title="核心设计要点", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 198, 376, 178, [
        "`Maxn + 5` 预留越界缓冲。",
        "`head = -1` 代表空链表。",
        "`idx` 始终指向下一个空位。",
        "两个函数均只需 **`O(1)`**！",
    ], size=19.5, space_after=10, line_spacing=1.35)

    add_card(s, 792, 412, 424, 240, title="断链警报！", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_bullets(s, 816, 466, 376, 170, [
        "第 15 行 `nxt[idx] = nxt[k];` 必须在第 16 行之前。",
        "写反了会把 `k` 原先的后继直接覆盖成自己，造成死循环！",
    ], size=19, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


def slide_08_singly_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 单链表代码 (2/2)", "`removeAfter` 与遍历演示（行 18–34）")

    add_code_box(
        s, 64, 144, 704, SINGLY_CODE[17:],
        title="singly_linked.cpp (2/2)", hl_lines=[3, 4, 13, 14],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, start_ln=18, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 792, 144, 424, 248, title="逐步追踪 `main()`", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 198, 376, 180, [
        "头插 30,20,10 → `[10, 20, 30]`",
        "下标 `2`→`10`, `1`→`20`, `0`→`30`",
        "`addAfter(1, 25)` → `20` 后插 `25`",
        "`removeAfter(2)` → 删去 `20`",
    ], size=18.5, space_after=10, line_spacing=1.35)

    add_card(s, 792, 412, 424, 240, title="最终输出与局限", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(s, 816, 466, 376, 170, [
        "程序输出：**`10 25 30`**。",
        "局限：单链表找不到**前驱节点**，要插到 `k` 左边或删 `k` 自己很麻烦 → 引出双链表！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


# =====================================================================
# 03 · 哨兵循环双链表 + 洛谷 P1160
# =====================================================================
def slide_09_doubly_sentinel(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 哨兵循环双链表", "加上 `l[]` 前驱与 `0` 号哨兵：零边界特判！")

    add_card(s, 64, 154, T.CONTENT_W, 208, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(
        s, 92, 170, 1096, 28,
        "核心技巧：把 `0` 号设为**虚拟头尾哨兵**，首尾连成环！每个真实节点左右永远有人！",
        size=19, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    nodes_x = [196, 480, 764, 1048]
    for i in range(3):
        add_arrow(s, nodes_x[i] + 74, 248, nodes_x[i + 1] - 74, 248, color=T.PRIMARY, width_px=2.4)
        add_arrow(s, nodes_x[i + 1] - 74, 270, nodes_x[i] + 74, 270, color=T.TONES["mint"]["strong"], width_px=2.4)
    # 底部环回虚线
    add_line(s, 1048, 294, 1048, 326, color=T.TEXT_MUTED, width_px=1.8, dash=True)
    add_line(s, 196, 326, 1048, 326, color=T.TEXT_MUTED, width_px=1.8, dash=True)
    add_line(s, 196, 326, 196, 294, color=T.TEXT_MUTED, width_px=1.8, dash=True)

    for cx, txt, tone in [
        (nodes_x[0], "哨兵 0", "slate"),
        (nodes_x[1], "节点 2", "sky"),
        (nodes_x[2], "节点 4", "mint"),
        (nodes_x[3], "节点 1", "violet"),
    ]:
        _draw_node_box(s, cx, 259, 148, 66, txt, None, tone=tone, top_size=20)

    add_text(s, 450, 326, 380, 26, "`r[尾] = 0` 且 `l[0] = 尾`（首尾相接成环）", size=16.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 下方三张特点卡
    feats = [
        ("r[0] 是队头", "从左到右遍历从 `r[0]` 出发，遇到 `i == 0` 停下！", "sky", 64),
        ("l[0] 是队尾", "即使链表只有 1 个节点 `1`，也有 `r[0]=l[0]=1, l[1]=r[1]=0`。", "mint", 458),
        ("省掉全部 if", "插头、插尾、删头、删尾**全用同一套公式**，零特判！", "amber", 852),
    ]
    for tit, desc, tone, x in feats:
        add_card(s, x, 394, 364, 170, tone=tone, radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 26, 418, 312, 32, tit, size=22.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, x + 26, 462, 312, 82, desc, size=19, color=T.TEXT, line_spacing=1.45)

    add_callout(
        s, 64, 586, T.CONTENT_W, 64,
        "如果节点编号本身就是 `1 ~ n`（如洛谷 P1160），甚至不需要 `val[]` 和 `idx` — **下标就是编号！**",
        tone="sky", size=19.5,
    )
    _ftr(s, page_no)


def slide_10_doubly_ops(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 双链表插删图解", "右插 `addRight` 四步顺序，左插直接复用！")

    # 左侧：addRight
    add_card(s, 64, 156, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 34, "`addRight(k, x)`：把 `x` 插到 `k` 右边", size=22.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 214, 266, 298, 266, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 298, 286, 214, 286, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_arrow(s, 418, 266, 488, 266, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 488, 286, 418, 286, color=T.TONES["mint"]["strong"], width_px=2.2)

    _draw_node_box(s, 156, 276, 114, 62, "k", "1) l[x]=k", tone="sky", top_size=21, bot_size=16)
    _draw_node_box(s, 358, 276, 130, 62, "新 x", "2) r[x]=r[k]", tone="mint", top_size=19, bot_size=16)
    _draw_node_box(s, 544, 276, 114, 62, "r[k]", "3) l[..]=x", tone="slate", top_size=19, bot_size=16)

    add_bullets(s, 92, 336, 504, 208, [
        "`l[x] = k;`（新节点左牵 `k`）",
        "`r[x] = r[k];`（新节点右牵原右邻）",
        "`l[r[k]] = x;`（原右邻左牵 `x`）",
        "**`r[k] = x;`（最后才能覆盖 `r[k]`！）**",
    ], size=19, space_after=10, line_spacing=1.34)

    # 右侧：addLeft + removeNode
    add_card(s, 656, 156, 560, 194, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 684, 178, 504, 34, "`addLeft(k, x)`：直接复用右插！", size=22.5, color=T.TONES["violet"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 684, 224, 504, 48, fill=T.WHITE, border=T.TONES["violet"]["border"], border_w=1.3, radius=9)
    add_text(s, 696, 224, 480, 48, "`addRight(l[k], x);`", size=21, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["violet"]["text"])
    add_text(s, 684, 286, 504, 48, "插到 `k` 的左边 = 插到 **`k` 左邻居 `l[k]` 的右边**！", size=19, color=T.TEXT, line_spacing=1.35, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 374, 560, 194, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 396, 504, 34, "`removeNode(x)`：让左右邻居直接牵手", size=22, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 684, 442, 504, 52, fill=T.WHITE, border=T.TONES["pink"]["border"], border_w=1.3, radius=9)
    add_text(s, 696, 442, 480, 52, "`r[l[x]] = r[x];   l[r[x]] = l[x];`", size=19, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, code_color=T.TONES["pink"]["text"])
    add_text(s, 684, 506, 504, 46, "无需清空 `x` 自己的 `l/r`，但**绝不能重复删除！**", size=19, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 588, T.CONTENT_W, 64,
        "前 3 句 `addRight` 都要读取旧的 `r[k]`；把 **`r[k] = x`** 放到第 4 句就万无一失！",
        tone="amber", size=20,
    )
    _ftr(s, page_no)


def slide_11_p1160_intro(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 拆解", "洛谷 P1160：队列安排（双向链表模板题）")

    add_card(s, 64, 158, 560, 290, title="题目要求（`n, m ≤ 10^{5}`）", tone="white", radius=16, accent_left=T.PRIMARY, title_size=23)
    add_bullets(s, 92, 214, 504, 214, [
        "初始队列只有 `1` 号同学。",
        "依次把 `2 ~ n` 号插入 `k` 号同学的左边（`p = 0`）或右边（`p = 1`）。",
        "接着给出 `m` 次删除指令 `x`。",
        "输出最终从左到右的所有同学编号。",
    ], size=19.5, space_after=12, line_spacing=1.38)

    add_card(s, 656, 158, 560, 290, title="为什么必须用双链表 + `del[]`？", tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"], title_size=23)
    add_bullets(s, 684, 214, 504, 214, [
        "普通数组/vector 中间插删是 `O(n)`，总计 `O(n^{2})` 必 TLE！",
        "双链表每次插删均 **`O(1)`**，总时间 `O(n + m)`。",
        "**头号暗坑**：同一同学可能被删**多次**！必须用 `bool del[]` 拦截重复断链！",
    ], size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.38)

    add_card(s, 64, 474, T.CONTENT_W, 168, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 496, 1092, 30, "如果重复执行两次 `removeNode(x)` 会发生什么灾难？", size=22, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 94, 538, 1092, 82,
        "第 1 次删掉 `x` 后，`x` 仍记住旧邻居 `l[x], r[x]`；如果之后它俩之间又插进了新节点 `y`，\n"
        "第 2 次删 `x` 会直接执行 `r[l[x]] = r[x]`，**把无辜的 `y` 一整段连坐删掉！**",
        size=19.5, color=T.TEXT, line_spacing=1.48,
    )
    _ftr(s, page_no)


def slide_12_p1160_trace(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 例题 1 手推", "洛谷 P1160 样例逐步追踪（输出 `2 4 1`）")

    add_table(
        s, 64, 158, T.CONTENT_W, 366,
        headers=["操作步骤", "输入", "动作含义", "当前队列（从 `r[0]` 起）"],
        rows=[
            ["初始", "—", "哨兵 `0` 与 `1` 互连成环", "`[1]`"],
            ["`i = 2`", "`1 0`", "`addLeft(1, 2)` → 插 1 左边", "`[2, 1]`"],
            ["`i = 3`", "`2 1`", "`addRight(2, 3)` → 插 2 右边", "`[2, 3, 1]`"],
            ["`i = 4`", "`1 0`", "`addLeft(1, 4)` → 插 1 左边", "`[2, 3, 4, 1]`"],
            ["删除 2 次", "`3`, `3`", "第 1 次标 `del[3]=true` 删去；第 2 次忽略", "**`[2, 4, 1]`**"],
        ],
        col_widths=[148, 140, 504, 360],
        header_size=19.5, cell_size=18.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "mint"],
    )

    add_callout(
        s, 64, 554, T.CONTENT_W, 92,
        "最终从 `i = r[0]` 开始不断走 `i = r[i]`，直到 `i == 0` 停止：\n"
        "路线 `0 → 2 → 4 → 1 → 0`，输出 **`2 4 1`**！",
        tone="mint", size=20.5,
    )
    _ftr(s, page_no)


def slide_13_p1160_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · P1160 代码 (1/4)", "全局变量与右插 `addRight`（行 1–12）")

    add_code_box(
        s, 64, 148, 704, P1160_CODE[:12],
        title="p1160_queue.cpp (1/4)", hl_lines=[4, 5, 8, 9, 10, 11],
        size_px=18.2, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 594, 704, 56,
        "前 3 句都在读旧 `r[k]`，第 4 句才写 `r[k] = x;`！",
        tone="amber", size=19,
    )

    add_card(s, 792, 148, 424, 240, title="数组说明", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 202, 376, 170, [
        "`l[x]`：`x` 左边的同学编号。",
        "`r[x]`：`x` 右边的同学编号。",
        "`del[x]`：是否已被删除过。",
        "无需 `val[]`：下标本身就是编号！",
    ], size=19, space_after=10, line_spacing=1.35)

    add_card(s, 792, 408, 424, 242, title="记忆口诀", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 464, 376, 168, [
        "先管新节点 `x` 的左右手（行 8–9）。",
        "再改原右邻居的左手（行 10）。",
        "最后才改 `k` 的右手（行 11）。",
    ], size=19, space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


def slide_14_p1160_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · P1160 代码 (2/4)", "左插复用、删除与快读（行 13–27）")

    add_code_box(
        s, 64, 144, 704, P1160_CODE[12:27],
        title="p1160_queue.cpp (2/4)", hl_lines=[3, 7, 8, 12, 13],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=13, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 610, 704, 50,
        "1–10^{5} 规模输入输出，建议开启 `sync_with_stdio(false)`！",
        tone="sky", size=18.5,
    )

    add_card(s, 792, 144, 424, 248, title="代码精简技巧", tone="white", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=22.5)
    add_bullets(s, 816, 200, 376, 174, [
        "`addLeft(k, x)` 直接调 `addRight(l[k], x)`，少写一半代码。",
        "`removeNode(x)` 两行搞定，不管 `x` 在队头还是队尾都安全！",
    ], size=19, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.36)

    add_card(s, 792, 412, 424, 248, title="快读注意点", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(s, 816, 466, 376, 176, [
        "关同步后**不要混用** `cin/cout` 与 `scanf/printf`。",
        "输出换行用 `'\\n'` 代替 `endl`，避免反复刷新缓冲区。",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


def slide_15_p1160_code_3(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · P1160 代码 (3/4)", "哨兵初始化与 `2 ~ n` 插入循环（行 28–38）")

    add_code_box(
        s, 64, 150, 704, P1160_CODE[27:38],
        title="p1160_queue.cpp (3/4)", hl_lines=[1, 2, 7, 8, 9, 10],
        size_px=18.2, line_h_px=28.5, head_h=36, pad_y=12, start_ln=28, title_size=CODE_TITLE_SZ,
    )

    # 下方小型状态图示（补满左侧视觉平衡）
    add_card(s, 64, 526, 704, 124, tone="mint", radius=14, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 536, 648, 24, "初始闭环状态（执行完第 28–29 行）：", size=17, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, 300, 594, 480, 594, color=T.PRIMARY, width_px=2.2)
    add_arrow(s, 480, 610, 300, 610, color=T.TONES["mint"]["strong"], width_px=2.2)
    _draw_node_box(s, 236, 602, 128, 44, "哨兵 0", None, tone="slate", top_size=17)
    _draw_node_box(s, 544, 602, 128, 44, "节点 1", None, tone="sky", top_size=17)

    add_card(s, 792, 150, 424, 240, title="为什么写这两行？", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 206, 376, 168, [
        "`0` 的右边是 `1`，左边也是 `1`。",
        "`1` 的左边是 `0`，右边也是 `0`。",
        "只有 1 人时也构成完整双向环！",
    ], size=19, space_after=12, line_spacing=1.35)

    add_card(s, 792, 410, 424, 240, title="插入循环核对", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 466, 376, 168, [
        "从 `i = 2` 开始（`1` 号已就位）。",
        "`p == 0` 插左边，`p == 1` 插右边。",
        "单次操作严格 **`O(1)`**！",
    ], size=19, space_after=12, line_spacing=1.35)
    _ftr(s, page_no)


def slide_16_p1160_code_4(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · P1160 代码 (4/4)", "去重删除与从 `r[0]` 遍历输出（行 39–53）")

    add_code_box(
        s, 64, 144, 704, P1160_CODE[38:],
        title="p1160_queue.cpp (4/4)", hl_lines=[6, 7, 8, 9, 11],
        size_px=17.8, line_h_px=26.6, head_h=36, pad_y=11, start_ln=39, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 610, 704, 50,
        "总时间复杂度：**`O(n + m)`** · 总空间复杂度：**`O(n)`**",
        tone="mint", size=19,
    )

    add_card(s, 792, 144, 424, 248, title="去重删除不可省", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_bullets(s, 816, 198, 376, 178, [
        "先查 `if (del[x]) continue;`。",
        "确定没删过再置 `del[x] = true;`。",
        "最后才调用 `removeNode(x);`。",
    ], size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.36)

    add_card(s, 792, 412, 424, 248, title="遍历结束条件", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(s, 816, 466, 376, 178, [
        "起点是 `r[0]`（**不是 0 本身！**）。",
        "终点是 `i != 0`（绕回哨兵停下）。",
        "若全员被删，`r[0] == 0`，只输出空行。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


# =====================================================================
# 04 · 栈（LIFO）与括号匹配
# =====================================================================
def slide_17_stack_intro(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 栈（Stack）", "后进先出（LIFO）：只允许在“栈顶”进和出")

    # 左侧叠餐盘示意图
    add_card(s, 64, 156, 460, 480, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 86, 180, 416, 30, "像食堂叠餐盘：先放的压最底", size=20.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 232, 224, 232, 286, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 356, 286, 356, 224, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_text(s, 134, 238, 88, 28, "push", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, latin_family=T.F_CODE, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 366, 238, 88, 28, "pop", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.LEFT, latin_family=T.F_CODE, valign=MSO_ANCHOR.MIDDLE)

    # U 型壁
    add_line(s, 174, 294, 174, 566, color=T.TONES["violet"]["strong"], width_px=3.2)
    add_line(s, 414, 294, 414, 566, color=T.TONES["violet"]["strong"], width_px=3.2)
    add_line(s, 174, 566, 414, 566, color=T.TONES["violet"]["strong"], width_px=3.2)

    for txt, tone, ry in [("30 (栈顶 top=3)", "violet", 374), ("20 (top=2)", "sky", 438), ("10 (栈底 top=1)", "slate", 502)]:
        add_rect(s, 188, ry, 212, 52, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=10)
        add_text(s, 188, ry, 212, 52, txt, size=17.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_text(s, 86, 586, 416, 30, "空栈状态：`top == 0` · 全操作 **`O(1)`**", size=17.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧：数组栈模板 + 4 大应用
    add_code_box(
        s, 554, 156, 662,
        [
            "int st[Maxn + 5], top = 0;",
            "st[++top] = x;             // 入栈 push",
            "top--;                     // 出栈 pop",
            "int cur = st[top];         // 看栈顶 top",
            "bool isEmpty = (top == 0); // 判空",
        ],
        title="array_stack.cpp", hl_lines=[2, 3, 4],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 554, 384, 662, 252, title="栈在竞赛里最常见的 4 大场景", tone="violet", radius=16, title_size=22.5)
    add_bullets(s, 584, 438, 602, 182, [
        "**括号匹配**：`([{}])` 检查成对与嵌套顺序。",
        "**表达式求值**：后缀求值（P1449）与中缀转后缀。",
        "**撤销与回退**：编辑器 `Ctrl+Z`、浏览器返回。",
        "**单调栈（第 13 讲）**：`O(n)` 找左侧第一个更大数！",
    ], size=19.2, bullet_color=T.TONES["violet"]["strong"], space_after=11, line_spacing=1.34)
    _ftr(s, page_no)


def slide_18_stack_safety(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 栈操作细节", "`++top` vs `top++`，以及判空防越界 RE")

    add_table(
        s, 64, 156, T.CONTENT_W, 240,
        headers=["写法风格", "初始值", "入栈 / 取栈顶", "判空条件", "推荐度"],
        rows=[
            ["先加再存（**推荐**）", "`top = 0`", "`st[++top] = x` / `st[top]`", "`top == 0`", "首选！零负下标"],
            ["先存再加", "`top = 0`", "`st[top++] = x` / `st[top - 1]`", "`top == 0`", "易忘写 `- 1`"],
            ["从 `-1` 起步", "`top = -1`", "`st[++top] = x` / `st[top]`", "`top == -1`", "易不小心读 `st[-1]`"],
        ],
        col_widths=[250, 146, 356, 178, 222],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, "amber"],
    )

    add_card(s, 64, 428, 560, 208, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 452, 504, 32, "为什么 `pop` 不用清零 `st[top]`？", size=22, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 92, 496, 504, 122,
        "`top--` 之后，旧元素虽然还在数组里，\n"
        "但下次 `st[++top] = y;` 会直接把它覆盖。\n"
        "这种“只动下标”叫**逻辑删除**，速度最快！",
        size=19.2, color=T.TEXT, line_spacing=1.46,
    )

    add_card(s, 656, 428, 560, 208, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 452, 504, 32, "短路求值防越界：`top == 0 || ...`", size=22, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(
        s, 684, 496, 504, 122,
        "一定要**先写 `top == 0`** 再看 `st[top]`！\n"
        "当 `top == 0` 时，`||` 左边为真会立刻短路，\n"
        "绝不会误读越界脏数据 `st[0]`！",
        size=19.2, color=T.TEXT, line_spacing=1.46,
    )
    _ftr(s, page_no)


def slide_19_paren_trace(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 栈应用：括号匹配", "左括号入栈，右括号必须和栈顶配对！")

    add_card(s, 64, 156, 560, 162, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 30, "合法样例：`([{}])`", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 92, 218, 504, 82, "栈变化：`(` → `([` → `([{` → 消 `{` →\n消 `[` → 消 `(` → 末尾 **`top == 0` 合法！**", size=19, color=T.TEXT, line_spacing=1.46)

    add_card(s, 656, 156, 560, 162, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 30, "非法样例：`([)]`", size=22.5, color=T.TONES["pink"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 684, 218, 504, 82, "读到 `)` 时栈顶是 `[`（不是 `(`）！\n**虽然数量相等，但交叉嵌套 → `NO`！**", size=19, color=T.TEXT, line_spacing=1.46)

    add_table(
        s, 64, 344, T.CONTENT_W, 214,
        headers=["非法类型", "典型反例", "程序在哪一步拦截？"],
        rows=[
            ["右括号多出来", "`())`", "读第 2 个 `)` 时 **`top == 0`**（无左括号可配）"],
            ["括号类型错配", "`([)]`", "读 `)` 时 **`!isPair(st[top], ')')`**"],
            ["左括号有剩余", "`(()`", "扫描结束后 **`top != 0`**（还有没闭合的）"],
        ],
        col_widths=[250, 210, 692],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "amber", "violet"],
    )

    add_callout(
        s, 64, 582, T.CONTENT_W, 64,
        "只统计“左括号数 == 右括号数”远远不够，**必须用栈保证“后开的先关”！**",
        tone="sky", size=20.5,
    )
    _ftr(s, page_no)


def slide_20_paren_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 括号匹配代码 (1/3)", "栈数组与配对判断函数 `isPair`（行 1–14）")

    add_code_box(
        s, 64, 148, 704, PAREN_CODE[:14],
        title="paren_match.cpp (1/3)", hl_lines=[4, 5, 7, 9, 11],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 604, 704, 50,
        "把三种括号的配对规则抽成 `isPair(a, b)`，主函数清爽可读！",
        tone="violet", size=18.5,
    )

    add_card(s, 792, 148, 424, 240, title="函数职责", tone="white", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=22.5)
    add_bullets(s, 816, 202, 376, 170, [
        "`st[]` 存尚未闭合的左括号。",
        "`a` 一定是栈顶的左括号。",
        "`b` 是刚读到的右括号。",
        "三种都匹配不上才 `return false;`。",
    ], size=19, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.34)

    add_card(s, 792, 408, 424, 246, title="扩展：只有小括号？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 462, 376, 174, [
        "像洛谷 P1739 只有 `()` 一种括号时，甚至可以只用计数器 `cnt`。",
        "一旦出现 `[]` 或 `{}`，必须用栈！",
    ], size=19, space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


def slide_21_paren_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 括号匹配代码 (2/3)", "逐字符扫描：入栈与短路检查（行 15–28）")

    add_code_box(
        s, 64, 148, 704, PAREN_CODE[14:28],
        title="paren_match.cpp (2/3)", hl_lines=[5, 9, 10, 11, 13],
        size_px=17.8, line_h_px=27.2, head_h=36, pad_y=12, start_ln=15, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 602, 704, 52,
        "遇到非括号字符（如字母、数字、加减号）自动跳过，可直接检查表达式！",
        tone="sky", size=18,
    )

    add_card(s, 792, 148, 424, 240, title="为什么写 `(int)s.size()`？", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22)
    add_bullets(s, 816, 202, 376, 170, [
        "`s.size()` 返回无符号数 `size_t`。",
        "与 `int i` 比较时显式强转，开启 `-Wall -Wextra` **零警告**！",
    ], size=19, space_after=12, line_spacing=1.36)

    add_card(s, 792, 408, 424, 246, title="第 27 行黄金防线", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_bullets(s, 816, 462, 376, 174, [
        "`top == 0` 拦截“右括号多余”。",
        "`!isPair(st[top], c)` 拦截“错配”。",
        "顺序绝不能反（靠 `||` 短路保护 `st[top]`）！",
    ], size=19, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.35)
    _ftr(s, page_no)


def slide_22_paren_code_3(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 括号匹配代码 (3/3)", "配对出栈与末尾判空判决（行 29–40）")

    add_code_box(
        s, 64, 152, 704, PAREN_CODE[28:],
        title="paren_match.cpp (3/3)", hl_lines=[1, 2, 4, 7, 8],
        size_px=18.2, line_h_px=28.0, head_h=36, pad_y=12, start_ln=29, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 594, 704, 56,
        "时间复杂度：**`O(n)`**（每个字符至多入出栈 1 次） · 空间复杂度：**`O(n)`**",
        tone="mint", size=18.8,
    )

    add_card(s, 792, 152, 424, 236, title="为什么提前 `return 0;`？", tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(s, 816, 206, 376, 166, [
        "一旦中途出现非法右括号，后面的字符再怎么配对也救不回来了！",
        "立刻输出 `NO` 结束程序最干净。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36)

    add_card(s, 792, 408, 424, 242, title="容易漏掉的边界", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(s, 816, 462, 376, 172, [
        "`(((` → 没触发 `else if`，靠结尾 `top != 0` 拦下输出 `NO`！",
        "`)(` → 第 1 步 `top == 0` 拦下！",
        "`([{}])` → 末尾 `top == 0` 输出 `YES`！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.35)
    _ftr(s, page_no)


# =====================================================================
# 05 · 中缀转后缀直觉 & 洛谷 P1449《后缀表达式》
# =====================================================================
def slide_23_postfix_intro(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 后缀表达式", "为什么计算机最喜欢逆波兰表达式？")

    add_card(s, 64, 156, 560, 214, tone="slate", radius=16, accent_top=T.TONES["slate"]["strong"])
    add_text(s, 92, 180, 504, 30, "人类习惯：中缀表达式", size=22.5, color=T.TONES["slate"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 92, 224, 504, 56, fill=T.WHITE, border=T.CARD_BORDER, border_w=1.4, radius=10)
    add_text(s, 92, 224, 504, 56, "3 × (5 - 2) + 7", size=26, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 92, 294, 504, 58, "缺点：必须靠**括号**与**优先级**决定顺序，程序处理麻烦！", size=19, color=T.TEXT_SUB, line_spacing=1.38)

    add_card(s, 656, 156, 560, 214, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 180, 504, 30, "计算机最爱：后缀表达式", size=22.5, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_rect(s, 684, 224, 504, 56, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.5, radius=10)
    add_text(s, 684, 224, 504, 56, "3.5.2.-*7.+@", size=26, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
    add_text(s, 684, 294, 504, 58, "优点：**无括号、无优先级！** 从左到右扫一遍即可。", size=19, color=T.TEXT_SUB, line_spacing=1.38)

    add_card(s, 64, 398, T.CONTENT_W, 242, title="用栈求值的 3 条极简规则（数字压栈，符号弹两个算完压回）", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 94, 452, 1092, 174, [
        "**读到数字**：用 `num = num * 10 + (c - '0')` 拼出多位数；遇 `.` 时压栈 `st[++top] = num;` 并清零 `num = 0`。",
        "**读到运算符**：先弹出的 **`b` 是右操作数**，后弹出的 **`a` 是左操作数**，算 `a op b` 后压回栈！",
        "**读到 `@`**：表达式结束，答案就是栈中唯一剩下的 **`st[top]`**！",
    ], size=19.8, space_after=14, line_spacing=1.38)
    _ftr(s, page_no)


def slide_24_infix_to_postfix(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 中缀转后缀直觉", "把运算符先存进“符号栈”，低优先级的把高的弹出来")

    add_card(s, 64, 156, 560, 296, title="转换口诀（3 句话秒懂）", tone="sky", radius=16, accent_top=T.PRIMARY, title_size=23)
    add_bullets(s, 92, 212, 504, 218, [
        "**数字**：直接输出到后缀结果！",
        "**`(` 入栈，`)` 弹栈**：遇到 `)` 不断把符号弹出输出，直到碰见 `(` 并丢掉这对括号。",
        "**加减乘除**：若栈顶优先级 `≥` 当前符号，就先弹出输出（**先算的先出来！**），再把自己入栈。",
    ], size=19.2, space_after=12, line_spacing=1.36)

    add_card(s, 656, 156, 560, 296, title="手推示例：`3 + 5 * 2`", tone="white", radius=16, accent_top=T.TONES["violet"]["strong"], title_size=23)
    add_table(
        s, 680, 210, 512, 224,
        headers=["读到", "符号栈", "输出（后缀）"],
        rows=[
            ["`3`", "空", "`3`"],
            ["`+`", "`+`", "`3`"],
            ["`5`", "`+`", "`3 5`"],
            ["`*`、`2`", "底 `+`、顶 `*`", "`3 5 2`"],
            ["结束全弹", "空", "**`3 5 2 * +`**"],
        ],
        col_widths=[136, 200, 176],
        header_size=18.5, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "mint"],
    )

    add_callout(
        s, 64, 486, T.CONTENT_W, 148,
        "再试带括号的 **`3 × (5 - 2) + 7`** → `3 5 2 - * 7 +`\n"
        "• `(` 压住 `*`；`-` 进栈；遇 `)` 弹出 `-` 并丢掉括号 → 输出 `3 5 2 -`\n"
        "• 遇 `+` 时，栈顶 `*` 优先级高于 `+`，先把 `*` 弹出输出，再压 `+`；读完 `7` 弹出 `+`！",
        tone="violet", size=19.2, align=PP_ALIGN.LEFT,
    )
    _ftr(s, page_no)


def slide_25_p1449_trace_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 手推 (1/2)", "洛谷 P1449 样例 1：`3.5.2.-*7.+@`")

    add_table(
        s, 64, 158, T.CONTENT_W, 360,
        headers=["读到片段", "执行动作", "计算细节（`b` 先出，`a` 后出）", "当前栈（底 → 顶）"],
        rows=[
            ["`3.` `5.` `2.`", "连续 3 次压栈", "遇 `.` 把 `num` 压栈并归零", "`[3, 5, 2]`"],
            ["`-`", "弹 2 个算完压回", "`b = 2, a = 5` → **`a - b = 3`**", "`[3, 3]`"],
            ["`*`", "弹 2 个算完压回", "`b = 3, a = 3` → **`a × b = 9`**", "`[9]`"],
            ["`7.`", "压栈", "遇 `.` 把 `7` 压栈并归零", "`[9, 7]`"],
            ["`+`", "弹 2 个算完压回", "`b = 7, a = 9` → **`a + b = 16`**", "**`[16]`**"],
        ],
        col_widths=[196, 224, 452, 280],
        header_size=19.5, cell_size=18.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "amber", None, None, "mint"],
    )

    add_callout(
        s, 64, 548, T.CONTENT_W, 96,
        "读到 `@` 循环终止，输出栈顶 **`st[top] = 16`**！\n"
        "头号易错点：**减法 `a - b` 和除法 `a / b` 绝对不能写反！**（先弹的 `2` 是减数 `b`！）",
        tone="pink", size=20,
    )
    _ftr(s, page_no)


def slide_26_p1449_trace_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 2 手推 (2/2)", "洛谷 P1449 样例 2：`10.28.30./*7.-@`")

    add_table(
        s, 64, 158, T.CONTENT_W, 360,
        headers=["读到片段", "执行动作", "计算细节（含多位数与整除）", "当前栈（底 → 顶）"],
        rows=[
            ["`10.` `28.` `30.`", "累积多位数入栈", "`1*10+0=10`, `28`, `30` 分别遇 `.` 入栈", "`[10, 28, 30]`"],
            ["`/`", "弹 2 个做整除", "`b = 30, a = 28` → **`28 / 30 = 0`**", "`[10, 0]`"],
            ["`*`", "弹 2 个相乘", "`b = 0, a = 10` → **`10 × 0 = 0`**", "`[0]`"],
            ["`7.`", "压栈", "遇 `.` 把 `7` 压栈并归零", "`[0, 7]`"],
            ["`-`", "弹 2 个相减", "`b = 7, a = 0` → **`0 - 7 = -7`**", "**`[-7]`**"],
        ],
        col_widths=[216, 204, 464, 268],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "amber", None, None, "mint"],
    )

    add_callout(
        s, 64, 548, T.CONTENT_W, 96,
        "最终输出 **`-7`**！这道样例专门考 3 个细节：\n"
        "① **多位数累积** (`10, 28, 30`)  ·  ② **C++ 整数除法向零取整** (`28/30 = 0`)  ·  ③ **结果为负数**！",
        tone="amber", size=19.8,
    )
    _ftr(s, page_no)


def slide_27_p1449_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1449 代码 (1/3)", "数组栈开 `ll` 防溢出与读入循环（行 1–14）")

    add_code_box(
        s, 64, 148, 704, P1449_CODE[:14],
        title="p1449_postfix.cpp (1/3)", hl_lines=[4, 5, 10, 11, 14],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 604, 704, 50,
        "中间乘法结果可能超 `int`，全程使用 **`typedef long long ll;`** 最稳！",
        tone="amber", size=18.5,
    )

    add_card(s, 792, 148, 424, 240, title="关键变量职责", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 202, 376, 170, [
        "`st[]`：存放操作数（数值）。",
        "`top = 0`：栈顶指针（空栈）。",
        "`num = 0`：正在拼装的当前数字。",
    ], size=19.5, space_after=12, line_spacing=1.36)

    add_card(s, 792, 408, 424, 246, title="为什么不用 `scanf`？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 462, 376, 174, [
        "整串表达式没有空格，用 `string s; cin >> s;` 一行读完！",
        "字符串最长仅几百字符，速度绰绰有余。",
    ], size=19, space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


def slide_28_p1449_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1449 代码 (2/3)", "终止符 `@`、拼多位数与弹出 `b, a`（行 15–28）")

    add_code_box(
        s, 64, 148, 704, P1449_CODE[14:28],
        title="p1449_postfix.cpp (2/3)", hl_lines=[1, 2, 4, 7, 8, 12, 13],
        size_px=17.8, line_h_px=27.2, head_h=36, pad_y=12, start_ln=15, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 602, 704, 52,
        "千万别忘第 22 行 **`num = 0;`**！否则下一位数会接在旧数末尾！",
        tone="pink", size=19,
    )

    add_card(s, 792, 148, 424, 240, title="字符转多位数模板", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22)
    add_bullets(s, 816, 202, 376, 170, [
        "遇到 `'0' ~ '9'` 时累积：\n`num = num * 10 + (c - '0');`",
        "只有遇到 `.` 才说明这个数结束了，此刻入栈并清零！",
    ], size=19, space_after=12, line_spacing=1.36)

    add_card(s, 792, 408, 424, 246, title="生死顺序：`b` 先 `a` 后", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_bullets(s, 816, 462, 376, 174, [
        "栈顶存的是**后入栈的右操作数 `b`**。",
        "先写 `ll b = st[top--];`",
        "再写 `ll a = st[top--];`！",
    ], size=19.2, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.35)
    _ftr(s, page_no)


def slide_29_p1449_code_3(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1449 代码 (3/3)", "四则运算压栈与最终输出（行 29–40）")

    add_code_box(
        s, 64, 152, 704, P1449_CODE[28:],
        title="p1449_postfix.cpp (3/3)", hl_lines=[1, 3, 5, 7, 10],
        size_px=18.2, line_h_px=28.0, head_h=36, pad_y=12, start_ln=29, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 594, 704, 56,
        "时间复杂度：**`O(|s|)`** · 空间复杂度：**`O(|s|)`**（合法表达式末尾 `top == 1`）",
        tone="mint", size=18.8,
    )

    add_card(s, 792, 152, 424, 236, title="运算符分支核对", tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(s, 816, 206, 376, 166, [
        "`+`、`*` 满足交换律，不易错。",
        "`-` 必须是 `a - b`。",
        "`/` 必须是 `a / b`（向零取整）。",
    ], size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35)

    add_card(s, 792, 408, 424, 242, title="自检两个样例", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(s, 816, 462, 376, 172, [
        "`3.5.2.-*7.+@` → **`16`**",
        "`10.28.30./*7.-@` → **`-7`**",
        "若答案变相反数，一定是 `a, b` 写反！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35)
    _ftr(s, page_no)


# =====================================================================
# 06 · 队列（FIFO）、循环队列与约瑟夫环
# =====================================================================
def slide_30_queue_intro(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 队列（Queue）", "先进先出（FIFO）：像排队打饭，先来先走")

    # 顶部数组条可视化
    add_card(s, 64, 154, T.CONTENT_W, 180, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 170, 1088, 28, "双下标维护数组队列：**`hh`（队头）只管出队，`tt`（队尾）只管入队**", size=19.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 290, 268, 214, 268, color=T.TONES["pink"]["strong"], width_px=2.6)
    add_arrow(s, 1044, 268, 968, 268, color=T.PRIMARY, width_px=2.6)
    add_text(s, 88, 254, 118, 28, "出队 hh++", size=17, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 1052, 254, 130, 28, "入队 ++tt", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE)

    add_array_strip(
        s, 0, 240, ["×", "10", "20", "30", "40", " "],
        cell_w=100, cell_h=56, gap=12,
        indices=["已出", "hh=2", "3", "4", "tt=5", "空位"],
        tones=["slate", "mint", "sky", "sky", "sky", "white"], size=20,
        center_in=(300, 660), index_size=16.5,
    )

    add_code_box(
        s, 64, 360, 664,
        [
            "int q[Maxn + 5];",
            "int hh = 1, tt = 0;       // 初始空队！",
            "q[++tt] = x;              // 入队（队尾进）",
            "int cur = q[hh++];        // 出队（队头出）",
            "bool isEmpty = (hh > tt); // 判空",
            "int sz = tt - hh + 1;     // 当前人数",
        ],
        title="array_queue.cpp", hl_lines=[2, 3, 4, 5],
        size_px=17.5, line_h_px=28.0, head_h=34, pad_y=12, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 754, 360, 462, 268, title="为什么初值是 `hh=1, tt=0`？", tone="mint", radius=16, title_size=22)
    add_bullets(s, 780, 414, 410, 198, [
        "初始人数 `tt - hh + 1 = 0`，刚好空队！",
        "首次入队 `q[++tt] = x;` 后变成 `hh = 1, tt = 1`，合法！",
        "它是 **BFS 最短路（第 18 讲）** 核心引擎！",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35)
    _ftr(s, page_no)


def slide_31_circular_queue(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 循环队列", "前端空着太浪费？取模 `% Maxn` 首尾相连复用！")

    add_card(s, 64, 156, 560, 290, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 504, 32, "循环队列核心写法（下标绕回 `0`）", size=22, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_code_box(
        s, 92, 224, 504,
        [
            "int hh = 0, tt = 0;   // 初始空队",
            "q[tt] = x;",
            "tt = (tt + 1) % Maxn; // 到头绕回 0",
            "int cur = q[hh];",
            "hh = (hh + 1) % Maxn; // 到头绕回 0",
        ],
        title="circular_queue.cpp", hl_lines=[3, 5],
        size_px=17.5, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )

    add_card(s, 656, 156, 560, 290, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 180, 504, 32, "判空 vs 判满（留 1 格不冲突）", size=22, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_bullets(s, 684, 232, 504, 198, [
        "**队空**：`hh == tt`（注意与普通数组队列不同！）。",
        "**队满**：`(tt + 1) % Maxn == hh`。",
        "为什么刻意浪费 1 格？如果填满也让 `hh == tt`，程序就分不清是空还是满了！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36)

    # 下方可视化：普通“假溢出” vs 循环绕回
    add_card(s, 64, 472, T.CONTENT_W, 174, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 492, 1092, 28, "什么是“假溢出”？前面已出队腾出了空位，但 `tt` 却撞到了数组右边界！", size=20, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(
        s, 0, 550, ["空(复用)", "空(复用)", "30", "40", "50"],
        cell_w=138, cell_h=52, gap=14,
        indices=["下标 0", "下标 1", "hh=2", "3", "tt=4→绕回0"],
        tones=["mint", "mint", "sky", "sky", "amber"], size=18,
        center_in=(110, 1060), index_size=16,
    )
    add_arrow(s, 848, 618, 290, 618, color=T.TONES["mint"]["strong"], width_px=2.2)
    _ftr(s, page_no)


def slide_32_josephus_trace(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 约瑟夫环模拟", "洛谷 P1996：循环队列报数出圈（`n=5, m=2`）")

    add_table(
        s, 64, 158, T.CONTENT_W, 366,
        headers=["轮次", "未报到 `m`，队头移到队尾 (`m-1` 次)", "报到 `m` 出圈", "剩余队列"],
        rows=[
            ["第 1 轮", "`1` 移到队尾", "**`2`**", "`[3, 4, 5, 1]`"],
            ["第 2 轮", "`3` 移到队尾", "**`4`**", "`[5, 1, 3]`"],
            ["第 3 轮", "`5` 移到队尾", "**`1`**", "`[3, 5]`"],
            ["第 4 轮", "`3` 移到队尾", "**`5`**", "`[3]`"],
            ["第 5 轮", "`3` 移到队尾（自己）", "**`3`**", "空"],
        ],
        col_widths=[148, 464, 180, 360],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "mint"],
    )

    add_callout(
        s, 64, 554, T.CONTENT_W, 92,
        "最终出圈顺序：**`2 4 1 5 3`**！\n"
        "因为元素不断“出队又重新入队”，**循环队列 `% Maxn`** 正好保证数组空间永远不溢出！",
        tone="mint", size=20,
    )
    _ftr(s, page_no)


def slide_33_josephus_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 约瑟夫环代码 (1/2)", "循环队列定义与 `1 ~ n` 入队（行 1–14）")

    add_code_box(
        s, 64, 148, 704, JOSEPHUS_CODE[:14],
        title="p1996_josephus.cpp (1/2)", hl_lines=[2, 4, 9, 12, 13],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 604, 704, 50,
        "题目 `n ≤ 100`，开 `Maxn = 105` 留足空位，保证 `tt` 永不追上 `hh`！",
        tone="sky", size=18.5,
    )

    add_card(s, 792, 148, 424, 240, title="为什么不用 STL？", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 202, 376, 170, [
        "自己手写 10 行循环队列，彻底吃透下标取模原理！",
        "下一讲（第 12 讲）再用 `std::queue` 一键提速！",
    ], size=19, space_after=12, line_spacing=1.36)

    add_card(s, 792, 408, 424, 246, title="初始化状态核对", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(s, 816, 462, 376, 174, [
        "`hh = 0, tt = 0` 代表空队。",
        "入队 `n` 人后：`hh = 0, tt = n`。",
        "队内始终存 `[hh, tt)` 左闭右开区间。",
    ], size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35)
    _ftr(s, page_no)


def slide_34_josephus_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 约瑟夫环代码 (2/2)", "移到队尾与报到 `m` 出圈（行 15–28）")

    add_code_box(
        s, 64, 148, 704, JOSEPHUS_CODE[14:],
        title="p1996_josephus.cpp (2/2)", hl_lines=[1, 3, 5, 6, 7, 9, 10],
        size_px=18.0, line_h_px=27.5, head_h=36, pad_y=12, start_ln=15, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 604, 704, 50,
        "时间复杂度：**`O(n × m)`** · 空间复杂度：**`O(n)`**（`n, m ≤ 100` 轻松 AC！）",
        tone="mint", size=18.8,
    )

    add_card(s, 792, 148, 424, 240, title="为什么内层是 `j < m`？", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(s, 816, 202, 376, 170, [
        "前 `m - 1` 个人只移到队尾，不出圈。",
        "循环结束时，**队头 `q[hh]` 正好是第 `m` 个人**，输出后出队！",
    ], size=19, space_after=12, line_spacing=1.36)

    add_card(s, 792, 408, 424, 246, title="极端边界检查", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(s, 816, 462, 376, 174, [
        "`m = 1`：内层运行 `0` 次，直接依次输出 `1 2 ... n`！",
        "`n = 1`：无论 `m` 多大，自己移尾后再出圈，输出 `1`！",
    ], size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.36)
    _ftr(s, page_no)


# =====================================================================
# 07 · 三大线性结构横向对比
# =====================================================================
def slide_35_compare(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 横向对比", "两张表彻底分清：链表、栈、队列与选型")

    add_table(
        s, 64, 152, T.CONTENT_W, 232,
        headers=["数据结构", "进出规则", "核心操作", "单次复杂度", "一眼认出题型"],
        rows=[
            ["数组模拟链表", "任意已知位置插删", "`addRight` / `remove`", "**`O(1)`**", "插队删人、存图"],
            ["栈（Stack）", "**后进先出 LIFO**", "`push / pop / top`", "**`O(1)`**", "括号匹配、后缀、DFS"],
            ["队列（Queue）", "**先进先出 FIFO**", "`push / pop / front`", "**`O(1)`**", "排队、约瑟夫、BFS"],
        ],
        col_widths=[200, 224, 256, 178, 294],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint"],
    )

    add_table(
        s, 64, 410, T.CONTENT_W, 184,
        headers=["队列实现方式", "初值与判空", "最适合的竞赛场景"],
        rows=[
            ["普通数组队列", "`hh=1, tt=0`，空 `hh > tt`", "每个元素只进出 1 次（**BFS 最快！**）"],
            ["循环队列 `% Maxn`", "`hh=0, tt=0`，空 `hh == tt`", "固定容量反复入队（约瑟夫、缓存区）"],
            ["STL `queue<int>`", "免下标，空 `q.empty()`", "下一讲第 12 讲，日常竞赛首选"],
        ],
        col_widths=[252, 370, 530],
        header_size=19, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", None, "sky"],
    )

    add_callout(
        s, 64, 608, T.CONTENT_W, 50,
        "链表在竞赛里依旧最常用数组模拟 — **因为快、稳、能按编号 `O(1)` 直接定位！**",
        tone="amber", size=19,
    )
    _ftr(s, page_no)


# =====================================================================
# 08 · 结构化避坑卡（2 页 × 3 张 = 6 个高频失误）
# =====================================================================
def slide_36_pitfalls_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单 (1/2)", "链表与栈最容易踩的前 3 个致命坑")

    pitfalls = [
        (
            "01", "P1160 重复删除不标记",
            "同一编号多次删除会改坏邻居",
            "removeNode(x); // 无判重",
            "if (del[x]) continue;\ndel[x] = true;",
            "只要题面允许多次删，必开 del[]！",
            "pink",
        ),
        (
            "02", "链表插节点顺序写反",
            "先覆盖原边导致后继下标丢失",
            "r[k] = x;\nr[x] = r[k];",
            "r[x] = r[k];\nl[r[k]] = x; r[k] = x;",
            "先连新节点左右手，最后改旧边！",
            "amber",
        ),
        (
            "03", "栈空 / 队空直接取值",
            "没先判空就读 st[top] 或 q[hh]",
            "if (!isPair(st[top], c))",
            "if (top == 0 ||\n    !isPair(st[top], c))",
            "取值前必判非空，靠短路防越界！",
            "violet",
        ),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 152, cw, 412, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "口诀：**删除先判 `del[]`  ·  插边最后改旧边  ·  读顶之前先判空！**",
        tone="sky", size=20.5,
    )
    _ftr(s, page_no)


def slide_37_pitfalls_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 避坑清单 (2/2)", "后缀表达式与队列的后 3 个高频坑")

    pitfalls = [
        (
            "04", "P1449 减除顺序写反",
            "把先弹出的栈顶当成了左操作数",
            "ll a = st[top--];\nll b = st[top--];",
            "ll b = st[top--];\nll a = st[top--];",
            "先弹右数 b，再弹左数 a，算 a - b！",
            "pink",
        ),
        (
            "05", "漏拼多位数或忘清零",
            "直接按单字符压栈或 num 不归零",
            "st[++top] = c - '0';",
            "num = num * 10 + (c-'0');\n// 遇 '.' 入栈并 num = 0",
            "数字累积到 '.' 才入栈，入完清零！",
            "amber",
        ),
        (
            "06", "队列 hh/tt 初值搞混",
            "混用普通队列与循环队列判空式",
            "int hh = 1, tt = 0;\nwhile (hh != tt)",
            "普通: hh=1,tt=0 (hh>tt)\n循环: hh=0,tt=0 (hh==tt)",
            "写队列前先确认：是否取模循环！",
            "mint",
        ),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 152, cw, 412, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "提交前 10 秒自检：`P1449` 开 `ll` 了吗？`P1160` 输出起点是 `r[0]` 吗？",
        tone="amber", size=20,
    )
    _ftr(s, page_no)


# =====================================================================
# 09 · 总结与课后必刷题单
# =====================================================================
def slide_38_summary(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 总结与练习", "一页回顾第 11 讲 & 洛谷必刷题单")

    add_card(s, 64, 152, 560, 408, title="今天带走的 4 件核心武器", tone="white", radius=16, accent_top=T.PRIMARY, title_size=23)
    add_bullets(s, 92, 212, 504, 214, [
        "**静态单链表**：`val/nxt/head/idx` 插删 `O(1)`。",
        "**哨兵双链表**：`l/r` + `0` 环，左插复用右插。",
        "**数组栈**：`st[++top]`，括号与 P1449(`a-b`)。",
        "**循环队列**：`hh/tt` 与 `% Maxn` 复用空间。",
    ], size=18.8, space_after=14, line_spacing=1.35)
    add_rect(s, 92, 444, 504, 92, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.4, radius=12)
    add_text(
        s, 106, 452, 476, 76,
        "速记口诀：**数组下标稳如山，插删最后改旧边；**\n"
        "栈顶先弹右数 b，队列取模绕一圈！",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.45,
    )

    add_card(s, 656, 152, 560, 408, title="洛谷课后必刷题单", tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_table(
        s, 680, 210, 512, 290,
        headers=["题号", "题目名称", "练习重点"],
        rows=[
            ["P1160", "队列安排", "双链表 + `del[]`"],
            ["P1449", "后缀表达式", "栈 + 多位数 + `a-b`"],
            ["P1739", "表达式括号匹配", "栈入门（单括号）"],
            ["P1996", "约瑟夫问题", "循环队列模拟"],
            ["P1540", "机器翻译", "队列 + 桶标记"],
        ],
        col_widths=[108, 196, 208],
        header_size=19, cell_size=18,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )
    add_text(
        s, 672, 512, 528, 34,
        "推荐顺序：P1739 → P1449 → P1996 → P1160 → P1540",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 580, T.CONTENT_W, 68,
        "下一讲 · 第 12 讲《STL 常用容器与算法工具》：`stack / queue / deque / priority_queue` 全解锁！",
        tone="mint", size=19.8,
    )
    _ftr(s, page_no)


def build():
    prs = new_deck()
    slide_01_cover(prs)
    content_fns = [
        slide_02_roadmap,
        slide_03_why_linked_list,
        slide_04_singly_vars,
        slide_05_singly_add_head,
        slide_06_singly_insert_del,
        slide_07_singly_code_1,
        slide_08_singly_code_2,
        slide_09_doubly_sentinel,
        slide_10_doubly_ops,
        slide_11_p1160_intro,
        slide_12_p1160_trace,
        slide_13_p1160_code_1,
        slide_14_p1160_code_2,
        slide_15_p1160_code_3,
        slide_16_p1160_code_4,
        slide_17_stack_intro,
        slide_18_stack_safety,
        slide_19_paren_trace,
        slide_20_paren_code_1,
        slide_21_paren_code_2,
        slide_22_paren_code_3,
        slide_23_postfix_intro,
        slide_24_infix_to_postfix,
        slide_25_p1449_trace_1,
        slide_26_p1449_trace_2,
        slide_27_p1449_code_1,
        slide_28_p1449_code_2,
        slide_29_p1449_code_3,
        slide_30_queue_intro,
        slide_31_circular_queue,
        slide_32_josephus_trace,
        slide_33_josephus_code_1,
        slide_34_josephus_code_2,
        slide_35_compare,
        slide_36_pitfalls_1,
        slide_37_pitfalls_2,
        slide_38_summary,
    ]
    assert 1 + len(content_fns) == TOTAL, f"Expected {TOTAL}, got {1 + len(content_fns)}"
    for idx, fn in enumerate(content_fns, start=2):
        fn(prs, idx)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
