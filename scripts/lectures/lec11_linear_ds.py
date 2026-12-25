"""生成第 11 讲 PPTX：链表、栈与队列（CinnamoFan 天空浅蓝白主题，19 页）."""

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

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 11 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "11-链表、栈与队列.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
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
    "    r[0] = 1, l[0] = 1;",
    "    l[1] = 0, r[1] = 0;",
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


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 11 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "链表、栈\n与队列", size=54, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Linked List, Stack & Queue", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "用最稳的**数组下标**手写三大基础数据结构：\n告别指针空悬，一次搞定增删改查与表达式求值！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 158, 38, "数组模拟链表", tone="sky", size=15)
    add_chip(s, 244, 536, 156, 38, "栈（LIFO）", tone="violet", size=15)
    add_chip(s, 414, 536, 158, 38, "队列（FIFO）", tone="mint", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：三大线性结构一览
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲三大核心结构预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    # 1. 双向链表示意（先画箭头再画节点）
    add_text(s, 774, 206, 406, 22, "双向链表：`l[x]` · `x` · `r[x]`（零指针！）", size=14.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_arrow(s, 870, 249, 940, 249, color=T.PRIMARY, width_px=1.9)
    add_arrow(s, 940, 263, 870, 263, color=T.TONES["mint"]["strong"], width_px=1.9)
    add_arrow(s, 1012, 249, 1082, 249, color=T.PRIMARY, width_px=1.9)
    add_arrow(s, 1082, 263, 1012, 263, color=T.TONES["mint"]["strong"], width_px=1.9)
    for cx, txt, tone in [(834, "0", "slate"), (976, "2", "sky"), (1118, "4", "mint")]:
        add_rect(s, cx - 36, 236, 72, 40, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=10)
        add_text(s, cx - 36, 236, 72, 40, txt, size=18, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 2. 栈与队列对比块
    add_rect(s, 776, 304, 192, 178, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 788, 318, 168, 26, "栈（LIFO）", size=16, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 788, 348, 168, 22, "后进先出 · 只动栈顶", size=13.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    for i, val in enumerate(["3", "2", "1"]):
        add_rect(s, 830, 382 + i * 30, 84, 26, fill=T.WHITE, border=T.TONES["violet"]["strong"], border_w=1.4, radius=6)
        add_text(s, 830, 382 + i * 30, 84, 26, val, size=14.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, 986, 304, 192, 178, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["border"], border_w=1.3, radius=14)
    add_text(s, 998, 318, 168, 26, "队列（FIFO）", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 998, 348, 168, 22, "先进先出 · 队尾进队头出", size=13.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)
    for i, val in enumerate(["1", "2", "3"]):
        add_rect(s, 1012 + i * 50, 392, 42, 40, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.4, radius=8)
        add_text(s, 1012 + i * 50, 392, 42, 40, val, size=15.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_arrow(s, 1152, 452, 1012, 452, color=T.TONES["mint"]["strong"], width_px=2.0)
    add_text(s, 996, 456, 70, 20, "队头出", size=13.5, color=T.TONES["mint"]["text"], align=PP_ALIGN.LEFT)
    add_text(s, 1098, 456, 70, 20, "队尾进", size=13.5, color=T.TONES["mint"]["text"], align=PP_ALIGN.RIGHT)

    add_chip(s, 782, 514, 390, 38, "配套：括号匹配 · 洛谷 P1449 & P1160", tone="amber", size=14)


def slide_02_roadmap(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "模块三开篇：掌握三大最常用的线性数据结构")

    cards = [
        ("01", "数组模拟单 / 双向链表", "用 `l[]`、`r[]`、`val[]` 替代指针，\n零段错误实现 `O(1)` 任意位置插删。", "sky", 64, 158),
        ("02", "栈（Stack）与括号匹配", "理解后进先出 LIFO 原理，\n手写数组栈完成多括号合法性检验。", "violet", 656, 158),
        ("03", "后缀表达式求值（P1449）", "拆解逆波兰表达式的多位数字读取、\n弹栈顺序与四则运算完整 AC 程序。", "amber", 64, 348),
        ("04", "队列（Queue）与模拟", "掌握先进先出 FIFO 与循环队列，\n学会排队模拟并无缝衔接第 12 讲 STL。", "mint", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "为什么先学**数组手写**再学 STL？懂了底层下标如何移动，用 `stack` / `queue` 才不会出 Bug，也能写链式前向星存图！", tone="sky", size=17.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_03_why_linked_list(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "02 · 线性表对比", "明明有数组了，为什么竞赛还需要“链表”？")

    add_table(
        s, 64, 162, 1152, 266,
        headers=["操作场景", "普通数组 `a[]`", "链表（`l[] / r[]`）", "谁更强？"],
        rows=[
            ["按位置随机访问第 `k` 个", "`O(1)`（直接 `a[k]`）", "`O(n)`（只能顺藤摸瓜）", "数组完胜"],
            ["在**已知位置**旁插入新元素", "`O(n)`（后面全部右移）", "**`O(1)`**（只改两条边）", "链表完胜"],
            ["删除**已知位置**的元素", "`O(n)`（后面全部左移）", "**`O(1)`**（跨过去即可）", "链表完胜"],
            ["内存布局特点", "必须连续一大块", "可以东一块西一块", "视场景而定"],
        ],
        col_widths=[300, 310, 310, 232],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "mint", "mint", None],
    )

    add_card(s, 64, 462, 560, 168, tone="sky", radius=16)
    add_text(s, 94, 488, 500, 28, "生活类比：电影院座位 vs 高铁挂车厢", size=19, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 94, 530, 500, 76, "数组像电影院连座：找第 5 个很快，但中间加人要整排往右挪。\n链表像火车车厢：想插一节，**断开挂钩再接上就行！**", size=16, color=T.TEXT, line_spacing=1.5)

    add_card(s, 656, 462, 560, 168, tone="amber", radius=16)
    add_text(s, 686, 488, 500, 28, "竞赛铁律：尽量避开 `new` / `*ptr` 指针！", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 686, 530, 500, 76, "动态指针申请慢、容易内存泄漏和段错误（RE）。\n用**静态数组 + 整数下标**模拟链表，又快又稳！", size=16, color=T.TEXT, line_spacing=1.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_04_singly_linked(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "02 · 数组模拟单链表", "只用 `val[]`、`nxt[]` 和 `tot`，实现零指针单链表")

    # 顶部图解卡片（先画箭头再画节点）
    add_card(s, 64, 150, 1152, 158, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 162, 1096, 24, "链表本质：每个下标 `x` 是一个节点，`val[x]` 存数值，`nxt[x]` 存**下一个节点的下标**（`-1` 表示末尾）", size=15.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    xs = [160, 390, 620, 850, 1080]
    add_arrow(s, xs[0] + 44, 256, xs[1] - 72, 256, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, xs[1] + 72, 256, xs[2] - 72, 256, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, xs[2] + 72, 256, xs[3] - 72, 256, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, xs[3] + 72, 256, xs[4] - 44, 256, color=T.TEXT_MUTED, width_px=2.2)

    add_rect(s, xs[0] - 44, 232, 88, 48, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["strong"], border_w=1.8, radius=10)
    add_text(s, xs[0] - 44, 232, 88, 48, "head=2", size=15, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    nodes = [
        (xs[1], "2", "10", "3", "sky"),
        (xs[2], "3", "20", "1", "sky"),
        (xs[3], "1", "30", "-1", "mint"),
    ]
    for cx, idx_s, v_s, n_s, tone in nodes:
        add_text(s, cx - 72, 202, 144, 24, f"下标 {idx_s}", size=13.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_rect(s, cx - 72, 232, 72, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=8)
        add_rect(s, cx, 232, 72, 48, fill=T.WHITE, border=T.TONES[tone]["strong"], border_w=1.6, radius=8)
        add_text(s, cx - 72, 232, 72, 48, v_s, size=18, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, cx, 232, 72, 48, f"nxt:{n_s}", size=13.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    add_rect(s, xs[4] - 44, 232, 88, 48, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["strong"], border_w=1.5, radius=10)
    add_text(s, xs[4] - 44, 232, 88, 48, "NULL(-1)", size=14, color=T.TONES["slate"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)

    # 下方左侧核心代码，右侧解释
    add_code_box(
        s, 64, 326, 650,
        [
            "int val[Maxn + 5], nxt[Maxn + 5];",
            "int head = -1, tot = 0;",
            "void addHead(int x) // 头插法",
            "{",
            "    val[++tot] = x;",
            "    nxt[tot] = head;",
            "    head = tot;",
            "}",
            "void addAfter(int k, int x) // 插到 k 后面",
            "{",
            "    val[++tot] = x;",
            "    nxt[tot] = nxt[k];",
            "    nxt[k] = tot;",
            "}",
        ],
        title="singly_linked.cpp", hl_lines=[6, 7, 12, 13],
        size_px=14.0, line_h_px=18.2, head_h=26, pad_y=8,
    )

    add_card(s, 742, 326, 474, 314, tone="sky", radius=16)
    add_text(s, 770, 352, 418, 28, "操作口诀：先连后人，再接自己！", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 770, 396, 418, 216, [
        "第 12 行 `nxt[tot] = nxt[k];` **必须先写！**",
        "如果先写 `nxt[k] = tot;` 就会把原来的后继弄丢！",
        "删除 `k` 的下一个节点只需一行：\n`nxt[k] = nxt[nxt[k]];`",
        "遍历全链：\n`for (int i = head; i != -1; i = nxt[i])`",
    ], size=15.8, bullet_color=T.PRIMARY, space_after=10)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_05_doubly_linked(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "02 · 数组模拟双向链表", "加上 `l[]` 前驱与 `0` 号哨兵：左右插删全 `O(1)`！")

    # 双向链表图解卡片
    add_card(s, 64, 152, 1152, 148, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 92, 166, 1096, 24, "巧妙技巧：设 `0` 号为**虚拟头尾哨兵**，首尾连成环！每个真实节点左右永远有人，不用特判边界！", size=15.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    nodes_x = [200, 480, 760, 1040]
    for i in range(3):
        add_arrow(s, nodes_x[i] + 64, 232, nodes_x[i + 1] - 64, 232, color=T.PRIMARY, width_px=2.0)
        add_arrow(s, nodes_x[i + 1] - 64, 250, nodes_x[i] + 64, 250, color=T.TONES["mint"]["strong"], width_px=2.0)
    # 环回虚线指示
    add_line(s, 1040, 268, 1040, 286, color=T.TEXT_MUTED, width_px=1.5, dash=True)
    add_line(s, 200, 286, 1040, 286, color=T.TEXT_MUTED, width_px=1.5, dash=True)
    add_line(s, 200, 286, 200, 268, color=T.TEXT_MUTED, width_px=1.5, dash=True)

    info = [
        (nodes_x[0], "哨兵 0", "slate"),
        (nodes_x[1], "节点 2", "sky"),
        (nodes_x[2], "节点 4", "mint"),
        (nodes_x[3], "节点 1", "violet"),
    ]
    for cx, txt, tone in info:
        add_rect(s, cx - 64, 214, 128, 54, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=12)
        add_text(s, cx - 64, 214, 128, 54, txt, size=17, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_code_box(
        s, 64, 322, 650,
        [
            "int l[Maxn + 5], r[Maxn + 5];",
            "void addRight(int k, int x) // 插到 k 右边",
            "{",
            "    l[x] = k;        r[x] = r[k];",
            "    l[r[k]] = x;     r[k] = x;",
            "}",
            "void addLeft(int k, int x) // 复用右插!",
            "{",
            "    addRight(l[k], x);",
            "}",
            "void removeNode(int x) // 删除 x 自己",
            "{",
            "    r[l[x]] = r[x];",
            "    l[r[x]] = l[x];",
            "}",
        ],
        title="doubly_linked.cpp", hl_lines=[4, 5, 9, 13, 14],
        size_px=14.0, line_h_px=17.8, head_h=26, pad_y=8,
    )

    add_card(s, 742, 322, 474, 324, tone="mint", radius=16)
    add_text(s, 770, 348, 418, 28, "为什么右插顺序也超级关键？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 770, 392, 418, 224, [
        "`addRight` 前 3 句都在读取原来的 `r[k]`。",
        "**最后一句**才能覆盖 `r[k] = x;`！",
        "`addLeft(k, x)` 直接插到 `l[k]` 的右边，**少写一半代码、少一半 Bug！**",
        "删除节点时，它自己不用管，只要让左右邻居**绕过它互相牵手**！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=11)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_06_p1160_intro(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 转化", "洛谷 P1160：队列安排（双向链表模板题）")

    add_card(s, 64, 156, 540, 220, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 180, 484, 28, "题目描述（`n, m ≤ 10^5`）", size=19, color=T.TEXT, bold=True)
    add_bullets(s, 92, 222, 484, 142, [
        "初始队列只有 `1` 号同学。",
        "依次把 `2 ~ n` 号插入 `k` 号的左边（`p = 0`）或右边（`p = 1`）。",
        "然后给出 `m` 次删除指令 `x`（若已被删则忽略！）。",
        "输出最终从左到右的同学编号。",
    ], size=15.8, space_after=8)

    add_card(s, 628, 156, 588, 220, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 656, 180, 532, 28, "为什么必须用双向链表 + `del[]` 标记？", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 656, 222, 532, 142, [
        "普通数组/vector 中间插删是 `O(n^2)` → `10^5` 必超时！",
        "双向链表每一步插删都是 **`O(1)`**，总时间 `O(n + m)`。",
        "题目坑点：**同一名同学可能被要求删除多次！**\n必须开 `bool del[Maxn + 5]` 防止重复断链破坏链表。",
    ], size=15.5, bullet_color=T.TONES["amber"]["strong"], space_after=8)

    add_table(
        s, 64, 404, 1152, 240,
        headers=["操作步骤", "输入", "含义", "当前队列（从左到右）"],
        rows=[
            ["初始", "—", "先放入 1 号", "`[1]`"],
            ["`i = 2`", "`1 0`", "把 2 插到 1 的左边", "`[2, 1]`"],
            ["`i = 3`", "`2 1`", "把 3 插到 2 的右边", "`[2, 3, 1]`"],
            ["`i = 4`", "`1 0`", "把 4 插到 1 的左边", "`[2, 3, 4, 1]`"],
            ["删除 1 & 2", "`3`, `3`", "删 3 号；第 2 次已被删直接忽略", "**`[2, 4, 1]`**"],
        ],
        col_widths=[160, 140, 450, 402],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "mint"],
    )
    add_footer(s, page_no, TOTAL, LABEL)


def slide_07_p1160_code(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "洛谷 P1160：队列安排 完整 C++17 代码")

    mid = 27
    add_code_box(
        s, 64, 144, 560, P1160_CODE[:mid],
        title="p1160_part1.cpp (1/2)", hl_lines=[8, 9, 10, 11, 15, 19, 20],
        size_px=13.5, line_h_px=15.0, head_h=24, pad_y=10,
    )
    add_code_box(
        s, 648, 144, 568, P1160_CODE[mid:],
        title="p1160_part2.cpp (2/2)", hl_lines=[1, 2, 17, 19, 20, 22],
        size_px=13.5, line_h_px=15.4, head_h=24, pad_y=10, start_ln=mid + 1,
    )

    add_callout(s, 64, 600, 1152, 52, "哨兵 `0` 初始化：`r[0] = 1, l[0] = 1, l[1] = 0, r[1] = 0`  |  遍历 `for (int i = r[0]; i != 0; i = r[i])`  |  样例输出 **`2 4 1`**", tone="mint", size=15.8)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_08_stack_intro(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "04 · 栈（Stack）", "后进先出（LIFO）：只允许在“栈顶”进和出")

    # 左侧：叠盘子可视化示意图
    add_card(s, 64, 158, 460, 462, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 90, 184, 408, 28, "像食堂叠餐盘：先放的压在最底下", size=18.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER)

    # 先画进出箭头与竖槽底壁
    add_arrow(s, 232, 228, 232, 284, color=T.PRIMARY, width_px=2.4)
    add_arrow(s, 356, 284, 356, 228, color=T.TONES["pink"]["strong"], width_px=2.4)
    add_text(s, 146, 240, 82, 26, "push", size=14, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.RIGHT, latin_family=T.F_CODE)
    add_text(s, 366, 240, 82, 26, "pop", size=14, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.LEFT, latin_family=T.F_CODE)

    # U 型栈壁
    add_line(s, 186, 294, 186, 558, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_line(s, 402, 294, 402, 558, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_line(s, 186, 558, 402, 558, color=T.TONES["violet"]["strong"], width_px=3.0)

    items = [("30（栈顶 top=3）", "violet", 374), ("20（top=2）", "sky", 434), ("10（栈底 top=1）", "slate", 494)]
    for txt, tone, ry in items:
        add_rect(s, 200, ry, 188, 48, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.6, radius=10)
        add_text(s, 200, ry, 188, 48, txt, size=15, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 90, 576, 408, 28, "空栈状态：`top == 0`  ·  所有操作均 **`O(1)`**", size=15.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    # 右侧：数组模拟栈模板 + 典型应用
    add_code_box(
        s, 554, 158, 662,
        [
            "int st[Maxn + 5], top = 0;",
            "st[++top] = x;    // 入栈 push（先加再存）",
            "top--;            // 出栈 pop（逻辑删除）",
            "int cur = st[top]; // 访问栈顶 top",
            "bool isEmpty = (top == 0); // 判空",
        ],
        title="array_stack.cpp", hl_lines=[2, 3, 4],
        size_px=14.6, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 554, 384, 662, 236, tone="violet", radius=16)
    add_text(s, 584, 410, 602, 28, "栈在算法竞赛里最常见的 4 大场景", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 584, 454, 602, 148, [
        "**括号匹配**：`([{}])` 检查是否成对且正确嵌套。",
        "**表达式求值**：后缀表达式（P1449）与中缀计算器。",
        "**撤销/回退**：浏览器后退、编辑器 `Ctrl+Z`。",
        "**单调栈**：`O(n)` 寻找每个元素左边第一个更大的数！",
    ], size=16.2, bullet_color=T.TONES["violet"]["strong"], space_after=10)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_09_paren_trace(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "04 · 栈应用 1：括号匹配", "遇到左括号就入栈，遇到右括号必须和栈顶配对！")

    add_card(s, 64, 156, 560, 148, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 178, 504, 28, "合法样例：`([{}])`", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(s, 92, 218, 504, 66, "栈变化：`(` → `([` → `([{` → 遇 `}` 消 `{` →\n遇 `]` 消 `[` → 遇 `)` 消 `(` → 末尾 **`top == 0` 合法！**", size=15.5, color=T.TEXT, line_spacing=1.5)

    add_card(s, 656, 156, 560, 148, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 684, 178, 504, 28, "非法样例：`([)]`", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(s, 684, 218, 504, 66, "读到 `)` 时栈顶是 `[`（不是 `(`）！\n**虽然数量一样，但嵌套顺序错了 → 直接 `NO`！**", size=15.5, color=T.TEXT, line_spacing=1.5)

    add_table(
        s, 64, 336, 1152, 214,
        headers=["非法类型", "典型反例", "程序在哪一步拦截？"],
        rows=[
            ["右括号多出来", "`())`", "读第 2 个 `)` 时发现 **`top == 0`**（空栈无左括号可配）"],
            ["括号类型错配", "`([)]`", "读 `)` 时发现 **`!isPair(st[top], ')')`**"],
            ["左括号有剩余", "`(()`", "扫描完整个字符串后发现 **`top != 0`**（还有没关掉的）"],
        ],
        col_widths=[240, 200, 712],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "amber", "violet"],
    )

    add_callout(s, 64, 580, 1152, 58, "只检查“左括号个数 == 右括号个数”是不够的，**必须用栈保证“后开的先关”！**", tone="sky", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_10_paren_code(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "04 · 括号匹配代码", "多种括号匹配（`()` `[]` `{}`）完整 C++17 代码")

    mid = 20
    add_code_box(
        s, 64, 148, 560, PAREN_CODE[:mid],
        title="paren_match_part1.cpp (1/2)", hl_lines=[5, 7, 9, 11],
        size_px=13.5, line_h_px=19.2, head_h=26, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, PAREN_CODE[mid:],
        title="paren_match_part2.cpp (2/2)", hl_lines=[4, 7, 12, 15, 16],
        size_px=13.5, line_h_px=19.2, head_h=26, pad_y=8, start_ln=mid + 1,
    )

    add_callout(s, 64, 594, 1152, 54, "遇到右括号先判 **`top == 0`** 再看 `st[top]`（短路求值防越界） | 时间 **`O(n)`** · 空间 **`O(n)`**", tone="mint", size=16.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_11_postfix_intro(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "05 · 后缀表达式", "为什么计算机最喜欢“后缀表达式（逆波兰）”？")

    add_card(s, 64, 160, 560, 214, tone="slate", radius=16, accent_top=T.TONES["slate"]["strong"])
    add_text(s, 94, 186, 500, 28, "人类习惯：中缀表达式", size=19.5, color=T.TONES["slate"]["text"], bold=True)
    add_rect(s, 94, 232, 500, 56, fill=T.WHITE, border=T.CARD_BORDER, border_w=1.4, radius=10)
    add_text(s, 94, 232, 500, 56, "3 × (5 - 2) + 7", size=24, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 94, 304, 500, 52, "缺点：必须靠**括号**和**先乘除后加减**决定顺序，程序处理麻烦！", size=15.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_card(s, 656, 160, 560, 214, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 186, 500, 28, "计算机最爱：后缀表达式（运算符放后面）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_rect(s, 686, 232, 500, 56, fill=T.WHITE, border=T.TONES["mint"]["strong"], border_w=1.5, radius=10)
    add_text(s, 686, 232, 500, 56, "3.5.2.-*7.+@", size=24, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_text(s, 686, 304, 500, 52, "优点：**不需要任何括号，也不看优先级！** 从左到右扫一遍即可。", size=15.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_card(s, 64, 408, 1152, 210, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 434, 1088, 30, "用栈求值的 3 条极简规则（遇到数字压栈，遇到符号弹两个算完再压回）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 96, 480, 1088, 122, [
        "**读到数字**：用 `num = num * 10 + (c - '0')` 累积多位数；遇到 `.` 时把 `num` 压栈并清零！",
        "**读到运算符**：先弹出的 `b` 是**右操作数**，后弹出的 `a` 是**左操作数**，计算 `a op b` 后压回栈！",
        "**读到 `@`**：表达式结束，答案就是栈中唯一剩下的 **`st[top]`**！",
    ], size=16.5, space_after=10)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_12_p1449_trace(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 手推", "洛谷 P1449：逐字符追踪官方样例 `3.5.2.-*7.+@`")

    add_table(
        s, 64, 158, 1152, 366,
        headers=["读到片段", "执行动作", "计算细节（注意 `a` 和 `b` 顺序）", "当前栈（底 → 顶）"],
        rows=[
            ["`3.` `5.` `2.`", "连续 3 次压栈", "数字遇到 `.` 入栈并重置 `num = 0`", "`[3, 5, 2]`"],
            ["`-`", "弹 2 个算完压回", "`b = 2, a = 5` → **`a - b = 3`**", "`[3, 3]`"],
            ["`*`", "弹 2 个算完压回", "`b = 3, a = 3` → **`a × b = 9`**", "`[9]`"],
            ["`7.`", "压栈", "读到 `.` 把 `7` 压栈", "`[9, 7]`"],
            ["`+`", "弹 2 个算完压回", "`b = 7, a = 9` → **`a + b = 16`**", "`[16]`"],
            ["`@`", "结束并输出", "输出栈顶 `st[top]`", "**输出 `16`**"],
        ],
        col_widths=[180, 220, 440, 312],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "amber", None, None, None, "mint"],
    )

    add_callout(s, 64, 554, 1152, 82, "头号易错点：**减法 `a - b` 和除法 `a / b` 绝对不能写反！**\n因为 `5` 先入栈、`2` 后入栈，所以先弹出来的 `2` 才是**减数 `b`**，后弹出来的 `5` 才是**被减数 `a`**！", tone="pink", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_13_p1449_code(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P1449：后缀表达式 完整 C++17 代码")

    mid = 20
    add_code_box(
        s, 64, 148, 560, P1449_CODE[:mid],
        title="p1449_part1.cpp (1/2)", hl_lines=[15, 16, 17, 18, 19],
        size_px=13.5, line_h_px=19.2, head_h=26, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P1449_CODE[mid:],
        title="p1449_part2.cpp (2/2)", hl_lines=[1, 2, 6, 7, 11, 15],
        size_px=13.5, line_h_px=19.2, head_h=26, pad_y=8, start_ln=mid + 1,
    )

    add_callout(s, 64, 594, 1152, 54, "样例 1：`3.5.2.-*7.+@` → **`16`**   |   样例 2：`10.28.30./*7.-@` → **`-7`**（向零取整） |  使用 `ll` 防溢出", tone="mint", size=16.0)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_14_queue_intro(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "06 · 队列（Queue）", "先进先出（FIFO）：像排队打饭，先来的先走")

    # 顶部可视化卡片
    add_card(s, 64, 156, 1152, 162, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 170, 1088, 22, "用双下标维护数组队列：**`hh`（队头）只管出队，`tt`（队尾）只管入队**", size=15.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_arrow(s, 300, 248, 232, 248, color=T.TONES["pink"]["strong"], width_px=2.4)
    add_arrow(s, 1024, 248, 956, 248, color=T.PRIMARY, width_px=2.4)
    add_text(s, 128, 235, 98, 26, "出队 hh++", size=14.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.RIGHT)
    add_text(s, 1030, 235, 110, 26, "入队 ++tt", size=14.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.LEFT)

    add_array_strip(
        s, 0, 226, ["×", "10", "20", "30", "40", " "],
        cell_w=98, cell_h=46, gap=10,
        indices=["已出队", "hh=2", "3", "4", "tt=5", "空位"],
        tones=["slate", "mint", "sky", "sky", "sky", "white"], size=18,
        center_in=(308, 642),
    )

    # 下方模板 + 应用
    add_code_box(
        s, 64, 344, 650,
        [
            "int q[Maxn + 5];",
            "int hh = 1, tt = 0;       // 初始空队！",
            "q[++tt] = x;              // 入队（队尾进）",
            "int cur = q[hh++];        // 出队（队头出）",
            "bool isEmpty = (hh > tt); // 判空",
            "int sz = tt - hh + 1;     // 当前人数",
        ],
        title="array_queue.cpp", hl_lines=[2, 3, 4, 5],
        size_px=14.2, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 742, 344, 474, 276, tone="mint", radius=16)
    add_text(s, 770, 370, 418, 28, "一定要记住初值 `hh = 1, tt = 0`", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 770, 414, 418, 184, [
        "刚开始队列里没有元素，`tt - hh + 1 = 0 - 1 + 1 = 0`！",
        "第 1 次入队 `q[++tt] = x;` 后 `hh = 1, tt = 1`，刚好合法！",
        "队列是后续 **BFS 广度优先搜索**（求迷宫最短路）的核心引擎！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=11)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_15_queue_sim(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "06 · 队列排队模拟", "经典模拟：报数出圈（约瑟夫问题 `n = 5, m = 2`）")

    add_code_box(
        s, 64, 158, 560,
        [
            "for (int i = 1; i <= n; i++)",
            "    q.push(i);",
            "while (!q.empty())",
            "{",
            "    for (int j = 1; j < m; j++)",
            "    {",
            "        q.push(q.front()); // 没到 m，排回队尾",
            "        q.pop();",
            "    }",
            "    cout << q.front() << ' '; // 报到 m，出圈!",
            "    q.pop();",
            "}",
        ],
        title="josephus_queue.cpp", hl_lines=[7, 8, 10, 11],
        size_px=14.0, line_h_px=21.0, head_h=28, pad_y=10, show_ln=False,
    )

    add_table(
        s, 648, 158, 568, 354,
        headers=["轮次", "队头移到队尾 (`m-1` 次)", "本轮出圈", "剩余队列"],
        rows=[
            ["第 1 轮", "`1` 移到队尾", "**`2`**", "`[3, 4, 5, 1]`"],
            ["第 2 轮", "`3` 移到队尾", "**`4`**", "`[5, 1, 3]`"],
            ["第 3 轮", "`5` 移到队尾", "**`1`**", "`[3, 5]`"],
            ["第 4 轮", "`3` 移到队尾", "**`5`**", "`[3]`"],
            ["第 5 轮", "`3` 移到队尾（自己）", "**`3`**", "空"],
        ],
        col_widths=[96, 200, 102, 170],
        header_size=14.8, cell_size=14.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, None, None, "mint"],
    )

    add_callout(s, 64, 548, 1152, 82, "小思考：这种“不断把队头塞回队尾”的模拟，如果用普通数组队列且不循环，空间会一直涨！\n**解决办法**：用**循环队列（取模 `%`）**，或直接使用下一讲的 **`std::queue`**！", tone="sky", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_16_circular_queue(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "06 · 循环队列", "数组前端空着太浪费？首尾取模，空间循环复用！")

    add_card(s, 64, 160, 560, 268, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 28, "线性数组队列 vs 循环队列", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 224, 504,
        [
            "// 循环队列核心：下标到末尾就绕回 0",
            "q[tt] = x;",
            "tt = (tt + 1) % Maxn;",
            "int cur = q[hh];",
            "hh = (hh + 1) % Maxn;",
        ],
        title="circular_queue.cpp", hl_lines=[3, 5],
        size_px=14.0, line_h_px=23.5, head_h=26, pad_y=10, show_ln=False,
    )

    add_card(s, 656, 160, 560, 268, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 684, 184, 504, 28, "判空 vs 判满（留 1 个空位不冲突）", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 684, 232, 504, 174, [
        "**队空**：`hh == tt`（初始都设 `0`）。",
        "**队满**：`(tt + 1) % Maxn == hh`。",
        "为什么浪费 1 格？如果填满也让 `hh == tt`，就分不清是空还是满了！",
    ], size=16.2, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_table(
        s, 64, 462, 1152, 166,
        headers=["队列写法", "代码难度", "空间利用率", "最推荐场景"],
        rows=[
            ["普通数组队列（`hh=1, tt=0`）", "极简", "适合每个元素只进出 1 次", "BFS（最稳最快！）"],
            ["循环队列（`% Maxn`）", "中等", "固定容量重复利用", "缓存区、反复入队模拟"],
            ["STL `queue<int>`（第 12 讲）", "一行即用", "自动动态管理内存", "绝大多数日常竞赛题"],
        ],
        col_widths=[320, 140, 360, 332],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["mint", None, "sky"],
    )
    add_footer(s, page_no, TOTAL, LABEL)


def slide_17_compare(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "07 · 三大结构横向对比", "一张表彻底分清：链表、栈、队列")

    add_table(
        s, 64, 166, 1152, 336,
        headers=["结构", "进出规则", "核心操作", "单次复杂度", "一眼认出题型"],
        rows=[
            ["数组模拟链表", "任意已知位置插删", "`addRight` / `removeNode`", "**`O(1)`**（查找 `O(n)`）", "队伍插队/删人、图论存边"],
            ["栈（Stack）", "**后进先出 LIFO**", "`push` / `pop` / `top`", "**`O(1)`**", "括号匹配、后缀表达式、DFS"],
            ["队列（Queue）", "**先进先出 FIFO**", "`push` / `pop` / `front`", "**`O(1)`**", "排队模拟、约瑟夫、BFS 最短路"],
        ],
        col_widths=[200, 210, 260, 212, 270],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint"],
    )

    add_callout(s, 64, 536, 1152, 86, "下一讲（第 12 讲 STL）会把 `stack`、`queue`、`deque`、`priority_queue` 全部送给你！\n但**双向链表**在竞赛里依旧最常用 `l[] / r[]` 数组模拟——因为快、稳、还能随时按编号 `O(1)` 定位！", tone="amber", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_18_pitfalls(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "链表、栈与队列最容易踩的 6 个坑")

    pitfalls = [
        ("1", "P1160 重复删除不标记", "同一编号删两次会改坏链表，务必先判 `if (del[x]) continue;`。", "pink"),
        ("2", "链表插节点顺序写反", "先接新节点的 `l/r`，**最后**再改原节点的 `nxt` / `r[k]`。", "amber"),
        ("3", "栈空 / 队空直接取值", "取 `st[top]` 或 `q[hh]` 前务必先判非空，防越界 RE。", "pink"),
        ("4", "P1449 减除顺序写反", "先弹出的是**右操作数 `b`**，必须算 `a - b` 和 `a / b`！", "amber"),
        ("5", "漏读多位数或 `.` 分隔", "不要写 `c - '0'` 直接压栈，要累积到遇到 `.` 才压栈清零。", "violet"),
        ("6", "数组队列 `hh/tt` 初值错", "初始 `hh = 1, tt = 0` 时判空用 `hh > tt`；\n循环队列才用 `hh == tt`。", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_19_summary(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "09 · 总结与课后必刷", "一页回顾第 11 讲核心模板与洛谷练习清单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "今天你掌握的 4 件核心武器", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**静态单链表**：`val[]` + `nxt[]` + `head = -1`，头插/后插 `O(1)`。",
        "**哨兵双向链表**：`l[]` + `r[]` + `0` 号哨兵，`addLeft` 复用 `addRight`。",
        "**数组栈**：`st[++top] = x`；括号匹配 & 后缀表达式\n（切记先弹 `b` 再弹 `a`，算 `a - b`！）。",
        "**数组队列**：`hh = 1, tt = 0`；循环队列取模复用空间。",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 11 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1160", "队列安排", "双向链表 + `del[]` 标记"],
            ["P1449", "后缀表达式", "栈 + 多位数 + `a - b`"],
            ["P1739", "表达式括号匹配", "栈入门（单括号）"],
            ["P1996", "约瑟夫问题", "队列/循环模拟"],
            ["P1540", "机器翻译", "队列 + 桶标记"],
        ],
        col_widths=[96, 198, 210],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲（第 12 讲）：**STL 常用容器与算法工具**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "数据结构第一步已稳稳踏出！把 P1160 和 P1449 盲敲一遍，你的手感就会起飞！", tone="mint", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def build():
    prs = new_deck()
    slide_01_cover(prs)
    content_fns = [
        slide_02_roadmap,
        slide_03_why_linked_list,
        slide_04_singly_linked,
        slide_05_doubly_linked,
        slide_06_p1160_intro,
        slide_07_p1160_code,
        slide_08_stack_intro,
        slide_09_paren_trace,
        slide_10_paren_code,
        slide_11_postfix_intro,
        slide_12_p1449_trace,
        slide_13_p1449_code,
        slide_14_queue_intro,
        slide_15_queue_sim,
        slide_16_circular_queue,
        slide_17_compare,
        slide_18_pitfalls,
        slide_19_summary,
    ]
    assert 1 + len(content_fns) == TOTAL
    for idx, fn in enumerate(content_fns, start=2):
        fn(prs, idx)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
