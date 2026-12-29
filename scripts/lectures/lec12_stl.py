"""生成第 12 讲 PPTX：STL 常用容器与算法工具（CinnamoFan 天空浅蓝白主题，38 页课堂投影大字精讲版）."""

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
    add_flow_node,
    add_footer,
    add_header,
    add_line,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 38
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 12 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "12-STL常用容器与算法工具.pptx")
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
P1090_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    priority_queue<ll, vector<ll>, greater<ll>> pq;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll x;",
    "        cin >> x;",
    "        pq.push(x);",
    "    }",
    "    ll ans = 0;",
    "    while (pq.size() > 1)",
    "    {",
    "        ll a = pq.top();",
    "        pq.pop();",
    "        ll b = pq.top();",
    "        pq.pop();",
    "        ans += a + b;",
    "        pq.push(a + b);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P5250_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int m;",
    "    cin >> m;",
    "    set<int> s;",
    "    while (m--)",
    "    {",
    "        int op, len;",
    "        cin >> op >> len;",
    "        if (op == 1)",
    "        {",
    "            if (s.count(len))",
    "                cout << \"Already Exist\\n\";",
    "            else",
    "                s.insert(len);",
    "        }",
    "        else",
    "        {",
    "            if (s.empty())",
    "            {",
    "                cout << \"Empty\\n\";",
    "                continue;",
    "            }",
    "            set<int>::iterator it = s.lower_bound(len);",
    "            set<int>::iterator best = it;",
    "            if (it == s.end())",
    "                best = prev(it);",
    "            else if (it != s.begin())",
    "            {",
    "                set<int>::iterator pre = prev(it);",
    "                if (len - *pre <= *it - len)",
    "                    best = pre;",
    "            }",
    "            cout << *best << '\\n';",
    "            s.erase(best);",
    "        }",
    "    }",
    "    return 0;",
    "}",
]

P5266_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n;",
    "    cin >> n;",
    "    map<string, int> mp;",
    "    while (n--)",
    "    {",
    "        int op;",
    "        cin >> op;",
    "        if (op == 1)",
    "        {",
    "            string name;",
    "            int score;",
    "            cin >> name >> score;",
    "            mp[name] = score;",
    "            cout << \"OK\\n\";",
    "        }",
    "        else if (op == 2)",
    "        {",
    "            string name;",
    "            cin >> name;",
    "            if (mp.find(name) == mp.end())",
    "                cout << \"Not found\\n\";",
    "            else",
    "                cout << mp[name] << '\\n';",
    "        }",
    "        else if (op == 3)",
    "        {",
    "            string name;",
    "            cin >> name;",
    "            if (mp.find(name) == mp.end())",
    "                cout << \"Not found\\n\";",
    "            else",
    "            {",
    "                mp.erase(name);",
    "                cout << \"Deleted successfully\\n\";",
    "            }",
    "        }",
    "        else",
    "            cout << mp.size() << '\\n';",
    "    }",
    "    return 0;",
    "}",
]


def _hdr(s, kicker, title):
    add_header(s, kicker, title, kicker_size=HDR_KICKER, title_size=HDR_TITLE)


def _ftr(s, page_no):
    add_footer(s, page_no, TOTAL, LABEL, size=FTR_SIZE)


def _draw_pitfall_card(s, x, y, w, h, num, tit, reason, bad, good, rule, tone):
    """结构化避坑卡片：触发原因 / 错误写法 / 正确写法 / 自检口诀."""
    add_card(s, x, y, w, h, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
    add_badge_title_row(s, x + 18, y + 16, w - 36, num, tit, tone=tone, r=18, num_size=16.5, title_size=21.5)
    add_line(s, x + 18, y + 62, x + w - 18, y + 62, color=T.LINE, width_px=1.2)

    bands = [
        ("触发原因", reason, "#F5F9FF", T.CARD_BORDER, T.PRIMARY_DARK, T.TEXT, 74, 76, False),
        ("错误写法", bad, T.TONES["pink"]["fill"], T.TONES["pink"]["border"], T.TONES["pink"]["text"], T.TONES["pink"]["text"], 159, 76, True),
        ("正确写法", good, T.TONES["mint"]["fill"], T.TONES["mint"]["border"], T.TONES["mint"]["text"], T.TONES["mint"]["text"], 244, 76, True),
        ("自检口诀", rule, T.TONES[tone]["fill"], T.TONES[tone]["border"], T.TONES[tone]["text"], T.TONES[tone]["text"], 329, 68, False),
    ]
    for lbl, body, fill_c, bdr_c, lbl_c, body_c, dy, bh, is_code in bands:
        add_rect(s, x + 16, y + dy, w - 32, bh, fill=fill_c, border=bdr_c, border_w=1.2, radius=10)
        add_text(
            s, x + 28, y + dy + 6, w - 56, 22, lbl,
            size=16.0, color=lbl_c, bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
        )
        add_text(
            s, x + 28, y + dy + 28, w - 56, bh - 34, body,
            size=16.8 if not is_code else 16.0,
            color=body_c, bold=(lbl == "自检口诀"),
            valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
            latin_family=T.F_CODE if is_code else T.F_CN,
            code_color=body_c,
        )


def _node_box(s, cx, cy, r, val, tone="sky", size=19):
    """堆二叉树节点（先画连线再调此函数，避免线压字）."""
    tn = T.TONES[tone]
    add_circle(s, cx, cy, r, fill=tn["fill"], border=tn["strong"], border_w=2.0)
    add_text(
        s, cx - r, cy - r, 2 * r, 2 * r, str(val),
        size=size, color=tn["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        latin_family=T.F_CODE, line_spacing=1.0,
    )


# =====================================================================
# 00 · 封面 + 01 · 学习地图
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 12 讲", tone="sky", size=17)

    add_text(s, 72, 202, 650, 146, "STL 常用容器\n与算法工具", size=54, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 630, 36, "C++ STL Containers & Algorithms", size=22, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 112, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 444, 620, 74,
        "把 50 行手写数据结构浓缩成 **3 行标准库调用**！\n竞赛提速神器与容器选型决策表一网打尽。",
        size=21, color=T.TEXT_SUB, line_spacing=1.48,
    )

    add_chip(s, 72, 542, 168, 42, "vector / deque", tone="sky", size=16.5)
    add_chip(s, 254, 542, 190, 42, "priority_queue", tone="amber", size=16.5)
    add_chip(s, 458, 542, 154, 42, "set / map", tone="mint", size=16.5)

    add_text(s, 72, 638, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16.5, color=T.TEXT_MUTED)

    # 右侧预览卡：STL 兵器库
    add_card(s, 726, 126, 492, 474, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 756, 154, 432, 34, "本讲 STL 兵器库预览", size=22, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    items = [
        ("vector", "倍增扩容 / 邻接表", "sky", 206),
        ("stack / queue / deque", "LIFO · FIFO · 双端", "violet", 268),
        ("priority_queue", "大/小根堆 · P1090", "amber", 330),
        ("set / map", "有序去重 · 键值映射", "mint", 392),
        ("unique · perm · nth", "去重 · 排列 · 第k小", "pink", 454),
    ]
    for name, desc, tone, ry in items:
        add_rect(s, 756, ry, 432, 50, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.3, radius=10)
        add_text(s, 770, ry, 232, 50, name, size=16.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE, line_spacing=1.0)
        add_text(s, 1002, ry, 174, 50, desc, size=16.0, color=T.TEXT_SUB, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    add_chip(s, 756, 526, 432, 44, "配套：洛谷 P1090 · P5250 · P5266", tone="sky", size=16.5)


def slide_02_roadmap(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "学会 STL，你的代码量直接砍掉一半！")

    cards = [
        ("01", "总览与序列容器", "掌握 `[begin, end)` 迭代器、`vector`\n扩容与 `stack` / `queue` / `deque`。", "sky", 64, 158),
        ("02", "堆与优先队列（P1090）", "掌握 `greater<int>` 与结构体 `operator<`\n反向写法，AC《合并果子》。", "amber", 656, 158),
        ("03", "有序集合与映射", "掌握 `set` 前驱后继与 `map` 安全查询，\nAC《木材仓库》与《学籍管理》。", "mint", 64, 348),
        ("04", "算法工具与避坑总表", "`unique`、`next_permutation` 与\n`nth_element` + 6 张结构化避坑卡！", "violet", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 166, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=19, num_size=17, title_size=23.5)
        add_text(s, x + 78, y + 80, 452, 70, desc, size=20, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 548, T.CONTENT_W, 88,
        "所有容器与算法都包含在万能头 **`#include <bits/stdc++.h>`** 里，\n记住核心接口、时间复杂度与常见暗坑就能直接上场！",
        tone="sky", size=20.5,
    )
    _ftr(s, page_no)


# =====================================================================
# 02 · STL 总览与左闭右开迭代器
# =====================================================================
def slide_03_stl_overview(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · STL 总览", "STL 三大支柱：容器、迭代器、算法")

    add_arrow(s, 392, 236, 480, 236, color=T.PRIMARY, width_px=3.0)
    add_arrow(s, 796, 236, 884, 236, color=T.TONES["violet"]["strong"], width_px=3.0)
    add_flow_node(s, 64, 166, 328, 140, "容器 Containers", "vector / set / map / queue", tone="sky", title_size=23.5, sub_size=17.5)
    add_flow_node(s, 480, 166, 316, 140, "迭代器 Iterators", "把算法与容器连成桥梁", tone="violet", title_size=23.5, sub_size=17.5)
    add_flow_node(s, 884, 166, 332, 140, "算法 Algorithms", "sort / unique / lower_bound", tone="mint", title_size=23.5, sub_size=17.5)

    add_card(s, 64, 344, 560, 294, title="零基础用 STL 的 3 大优势", tone="white", radius=16, accent_left=T.PRIMARY, title_size=23.5)
    add_bullets(
        s, 94, 404, 500, 210,
        [
            "**少写 Bug**：省掉手写堆、链表、红黑树。",
            "**结构统一**：接口高度相似，举一反三。",
            "**性能可靠**：标准库由顶尖专家深度优化。",
        ],
        size=20.5, space_after=16, line_spacing=1.38,
    )

    add_card(s, 656, 344, 560, 294, title="学 STL 必须先过这 3 关", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=23.5)
    add_bullets(
        s, 686, 404, 500, 210,
        [
            "看懂半开区间 **`[begin, end)`** 的含义。",
            "分清各容器**复杂度**（`O(1)` 还是 `O(log n)`）。",
            "背熟**避坑点**（`mp[k]`、迭代器失效等）。",
        ],
        size=20.5, bullet_color=T.TONES["amber"]["strong"], space_after=16, line_spacing=1.38,
    )
    _ftr(s, page_no)


def slide_04_half_open_range(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 左闭右开区间", "图解 `[begin, end)`：为什么 `end()` 指向空位？")

    add_card(s, 64, 152, T.CONTENT_W, 250, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(
        s, 96, 170, 1088, 32,
        "以包含 5 个元素的 `vector<int> v = {10, 20, 30, 40, 50}` 为例：",
        size=20.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    add_array_strip(
        s, 0, 248, ["10", "20", "30", "40", "50", "哨兵空位"],
        cell_w=138, cell_h=62, gap=14,
        indices=["0", "1", "2", "3", "4", "end()"],
        tones=["sky", "sky", "sky", "sky", "sky", "pink"],
        size=20, index_size=16.5, center_in=(64, T.CONTENT_W),
    )
    # 指向 begin 和 end 的箭头
    add_arrow(s, 257, 352, 257, 316, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_text(s, 146, 354, 224, 34, "`v.begin()`（包含）", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, 1017, 352, 1017, 316, color=T.TONES["pink"]["strong"], width_px=2.8)
    add_text(s, 904, 354, 226, 34, "`v.end()`（不含！）", size=17.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 428, 560, 210, title="为什么一定要左闭右开？", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_bullets(
        s, 94, 486, 500, 134,
        [
            "元素个数正好等于 **`end - begin`**（`5 - 0 = 5`）。",
            "空容器统一表示为 **`begin() == end()`**。",
            "“没找到”统一返回 **`end()`**，无需特殊 `-1`。",
        ],
        size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34,
    )

    add_card(s, 656, 428, 560, 210, title="绝不能犯的 2 个红线", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=23)
    add_bullets(
        s, 686, 486, 500, 134,
        [
            "严禁解引用 `*v.end()`（直接 RE 崩溃！）。",
            "遍历区间写成 **`it != v.end()`** 而非 `<=`。",
            "数组传参同样：`sort(a+1, a+n+1)`。",
        ],
        size=19.5, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.34,
    )
    _ftr(s, page_no)


def slide_05_iterators(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 迭代器语法", "显式迭代器类型与安全遍历写法")

    add_code_box(
        s, 64, 154, 656,
        [
            "set<int>::iterator it = s.begin(); // 第 1 个元素",
            "int val = *it;                     // 解引用取值",
            "it = next(it);                     // 后一个位置",
            "it = prev(it);                     // 前一个位置",
            "if (it == s.end())                 // 判“没找到”",
            "    cout << \"None\\n\";",
            "for (it = s.begin(); it != s.end(); it++)",
            "    cout << *it << ' ';            // 显式遍历 set",
            "for (int i = 0; i < (int)v.size(); i++)",
            "    v[i] += 1;                     // 下标改原值",
        ],
        title="iterator_basics.cpp", hl_lines=[1, 5, 7, 9],
        size_px=17.5, line_h_px=28.0, head_h=36, pad_y=12, show_ln=True, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 748, 154, 468, 286, title="两类常用迭代器差异", tone="white", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=23)
    add_table(
        s, 768, 214, 428, 198,
        headers=["容器", "支持 +k?", "步进方式"],
        rows=[
            ["`vector`/`deque`", "支持", "`it + 3`"],
            ["`set`/`map`", "不支持", "`prev(it)`"],
            ["`stack`/`queue`", "无", "`top`/`front`"],
        ],
        col_widths=[168, 108, 152],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "amber", "pink"],
    )

    add_card(s, 748, 460, 468, 178, title="C++17 实用小贴士", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=23)
    add_bullets(
        s, 774, 514, 416, 108,
        [
            "在 `set`/`map` 上求 `it + 1` 会**编译报错**！",
            "改用 **`next(it)`** 与 **`prev(it)`** 最通用安全。",
        ],
        size=19.5, space_after=10, line_spacing=1.35,
    )

    add_callout(
        s, 64, 514, 656, 124,
        "特别注意第 9 行：想**修改元素**用下标 `v[i]` 或引用；\n"
        "`auto` 仅作长类型简写，竞赛日常优先显式类型更清晰！",
        tone="amber", size=19.5, align=PP_ALIGN.LEFT,
    )
    _ftr(s, page_no)


# =====================================================================
# 03 · vector 动态数组与扩容
# =====================================================================
def slide_06_vector_growth(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · vector 扩容", "空间满就翻倍：为什么尾插均摊 `O(1)`？")

    add_card(s, 64, 152, T.CONTENT_W, 240, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 168, 1092, 30, "扩容演示：容量 `cap = 4` 塞满后，再 `push_back(50)` 触发 **2 倍扩容**！", size=20.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 94, 214, 120, 48, "扩容前", size=19, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 224, 214, ["10", "20", "30", "40"], cell_w=92, cell_h=48, gap=10, tones=["sky", "sky", "sky", "sky"], size=18.5)
    add_text(s, 640, 214, 250, 48, "`size = 4, cap = 4`（满）", size=18.5, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 424, 268, 424, 302, color=T.PRIMARY, width_px=2.8)
    add_text(s, 444, 266, 420, 34, "新申请 `cap = 8` 空间并搬迁旧元素", size=17.5, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 94, 310, 120, 48, "扩容后", size=19, color=T.TEXT_SUB, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 224, 310, ["10", "20", "30", "40", "50", "空", "空", "空"], cell_w=92, cell_h=48, gap=10, tones=["sky", "sky", "sky", "sky", "mint", "slate", "slate", "slate"], size=18.5)
    add_text(s, 1044, 310, 152, 48, "`size=5, cap=8`", size=17.0, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 418, 560, 224, title="搬迁总成本其实很小！", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_bullets(
        s, 94, 476, 500, 148,
        [
            "连续插入 `n` 个元素，搬迁发生在 `1, 2, 4, ...`。",
            "总拷贝次数 = `1 + 2 + 4 + ... + n/2 < n`！",
            "平摊到每个元素不到 1 次 → 均摊 **`O(1)`**。",
        ],
        size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35,
    )

    add_card(s, 656, 418, 560, 224, title="两个性能优化小技巧", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=23)
    add_bullets(
        s, 686, 476, 500, 148,
        [
            "提前知道长度 `n`：先写 **`v.reserve(n)`** 避免扩容。",
            "扩容时旧地址失效：别长期保存 `vector` 迭代器！",
            "`v.clear()` 只清元素个数，**不释放**底层容量。",
        ],
        size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.35,
    )
    _ftr(s, page_no)


def slide_07_vector_api(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · vector 常用 API", "构造、增删、清空与排序一页掌握")

    add_code_box(
        s, 64, 152, 684,
        [
            "vector<int> a;                // 空数组",
            "vector<int> b(n + 1, 0);      // 长 n+1, 全 0",
            "vector<int> c = {1, 2, 3};    // 列表初始化",
            "a.push_back(10);              // 尾插 均摊 O(1)",
            "a.pop_back();                 // 尾删 O(1)",
            "int x = a.back();             // 读末尾元素",
            "int sz = (int)a.size();       // 强转防下溢!",
            "bool emp = a.empty();         // 判空",
            "a.resize(n, -1);              // 改长并填充",
            "a.clear();                    // 清空内容",
            "sort(a.begin(), a.end());     // 整体升序",
        ],
        title="vector_api.cpp", hl_lines=[2, 4, 7, 11],
        size_px=17.8, line_h_px=27.5, head_h=36, pad_y=12, show_ln=True, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 538, 684, 102,
        "时间复杂度速记：随机下标 `a[i]` 与尾插尾删都是 **`O(1)`**；\n"
        "中间 `insert` / `erase` 要挪动后缀元素，耗时 **`O(n)`**，尽量别用！",
        tone="sky", size=19.5, align=PP_ALIGN.LEFT,
    )

    add_card(s, 772, 152, 444, 240, title="头号坑：`size()` 无符号！", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_bullets(
        s, 798, 208, 392, 166,
        [
            "`a.size()` 返回 **`size_t`** 无符号类型。",
            "当 `a` 为空时，`a.size() - 1` 下溢成超大数！",
            "写循环务必强转 **`(int)a.size() - 1`**。",
        ],
        size=19, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 772, 404, 444, 236, title="下标从 0 还是从 1？", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 798, 458, 392, 168,
        [
            "默认从 **`0`** 开始：`0 .. sz - 1`。",
            "1-indexed 开 **`vector<int> a(n+1)`**。",
            "先开空间再读写 `a[i]`，防越界 RE！",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34,
    )
    _ftr(s, page_no)


def slide_08_vector_adj(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 二维邻接表预告", "图论存图神器：`vector<int> g[Maxn + 5]`")

    add_code_box(
        s, 64, 152, 684,
        [
            "#include <bits/stdc++.h>",
            "#define Maxn 100005",
            "using namespace std;",
            "vector<int> g[Maxn + 5];   // 每个点一个动态数组",
            "void addEdge(int u, int v)",
            "{",
            "    g[u].push_back(v);     // 存有向边 u -> v",
            "    g[v].push_back(u);     // 无向图再存 v -> u",
            "}",
            "void printNeighbors(int u)",
            "{",
            "    for (int v : g[u])     // 遍历 u 的所有邻居",
            "        cout << v << ' ';",
            "}",
        ],
        title="adj_vector.cpp", hl_lines=[4, 7, 8, 12],
        size_px=17.8, line_h_px=26.5, head_h=36, pad_y=10, show_ln=True, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 594, 684, 56,
        "带权图：`vector<pair<int,int>> g[Maxn+5]` 存 `(点, 权)`！",
        tone="mint", size=18.5,
    )

    # 右侧上卡：图例可视化（先画边，再画点）
    add_card(s, 772, 152, 444, 244, title="图与邻接表一一对应", tone="white", radius=16, accent_top=T.PRIMARY, title_size=22.5)
    add_line(s, 848, 260, 960, 232, color=T.PRIMARY, width_px=2.4)
    add_line(s, 848, 260, 946, 336, color=T.PRIMARY, width_px=2.4)
    add_line(s, 960, 232, 946, 336, color=T.PRIMARY, width_px=2.4)
    _node_box(s, 848, 260, 22, "1", "sky", 18)
    _node_box(s, 960, 232, 22, "2", "mint", 18)
    _node_box(s, 946, 336, 22, "3", "amber", 18)

    add_text(s, 1006, 214, 194, 38, "`g[1] = {2, 3}`", size=18, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 1006, 262, 194, 38, "`g[2] = {1, 3}`", size=18, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 1006, 310, 194, 38, "`g[3] = {1, 2}`", size=18, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)

    # 右侧下卡：为何比二维数组强
    add_card(s, 772, 416, 444, 232, title="比二维数组 `a[n][n]` 强在哪？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22)
    add_bullets(
        s, 798, 470, 392, 162,
        [
            "空间从 **`O(n^{2})`** 降到 **`O(n + m)`**！",
            "`n = 10^{5}` 稀疏图也能轻松存下。",
            "多组测试别忘逐个 `g[i].clear()`。",
        ],
        size=19, space_after=10, line_spacing=1.35,
    )
    _ftr(s, page_no)


# =====================================================================
# 04 · 线性适配器 stack / queue / deque
# =====================================================================
def slide_09_stack_queue(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · stack 与 queue", "受限双兄弟：后进先出 vs 先进先出")

    # 左侧 stack
    add_card(s, 64, 152, 560, 424, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 174, 504, 34, "`stack<int>` · 后进先出 (LIFO)", size=23.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 0, 236, ["栈底 1", "2", "栈顶 3"], cell_w=138, cell_h=48, gap=14, tones=["slate", "violet", "pink"], size=17.5, center_in=(64, 560))
    add_code_box(
        s, 94, 304, 500,
        [
            "stack<int> st;",
            "st.push(x);          // 压栈 O(1)",
            "int t = st.top();    // 读栈顶 O(1)",
            "st.pop();            // 弹栈(无返回值)",
            "st.empty(); st.size();",
        ],
        title="stack_api.cpp", hl_lines=[3, 4],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_text(s, 94, 508, 500, 48, "典型场景：括号匹配 · 表达式求值 · 单调栈", size=17.5, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 右侧 queue
    add_card(s, 656, 152, 560, 424, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 174, 504, 34, "`queue<int>` · 先进先出 (FIFO)", size=23.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 0, 236, ["队头 1", "2", "队尾 3"], cell_w=138, cell_h=48, gap=14, tones=["pink", "mint", "slate"], size=17.5, center_in=(656, 560))
    add_code_box(
        s, 686, 304, 500,
        [
            "queue<int> q;",
            "q.push(x);           // 入队尾 O(1)",
            "int f = q.front();   // 读队头 O(1)",
            "q.pop();             // 出队头(无返回值)",
            "int b = q.back();    // 亦可偷看队尾",
        ],
        title="queue_api.cpp", hl_lines=[3, 4],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_text(s, 686, 508, 500, 48, "典型场景：BFS 最短路 · 拓扑排序 · 排队模拟", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(
        s, 64, 594, T.CONTENT_W, 56,
        "口诀：栈只有 **`top()`**，队头是 **`front()`**；调用 `pop()` / `top()` / `front()` 前必须先判 **`!empty()`**！",
        tone="amber", size=19.5,
    )
    _ftr(s, page_no)


def slide_10_deque(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · deque 双端队列", "两头都能 `O(1)` 进出，还支持随机下标 `dq[i]`！")

    add_card(s, 64, 152, T.CONTENT_W, 184, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 168, 1088, 28, "`deque` 操作示意图：两端都可以插入或弹出", size=19.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_arrow(s, 232, 250, 326, 250, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_text(s, 80, 206, 260, 36, "`push_front` / `pop_front`", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_array_strip(s, 0, 224, ["12", "25", "38", "49"], cell_w=112, cell_h=52, gap=12, indices=["0", "1", "2", "3"], tones=["sky", "sky", "sky", "sky"], size=19.5, index_size=16, center_in=(64, T.CONTENT_W))
    add_arrow(s, 1048, 250, 954, 250, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_text(s, 940, 206, 260, 36, "`push_back` / `pop_back`", size=16.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_text(s, 96, 286, 1088, 30, "支持 **`dq[i]`** 随机访问、`dq.front()`、`dq.back()`、`dq.clear()`", size=18.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_code_box(
        s, 64, 356, 650,
        [
            "deque<int> dq;",
            "dq.push_back(20);     // {20}",
            "dq.push_front(10);    // {10, 20}",
            "dq.push_back(30);     // {10, 20, 30}",
            "int x = dq[1];        // 20 (O(1)下标!)",
            "dq.pop_front();       // {20, 30}",
            "dq.pop_back();        // {20}",
        ],
        title="deque_api.cpp", hl_lines=[3, 5, 6],
        size_px=17.8, line_h_px=28.0, head_h=36, pad_y=12, show_ln=True, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 742, 356, 474, 280, title="竞赛中 `deque` 两大王牌用途", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 768, 414, 422, 206,
        [
            "**单调队列（第 13 讲）**：队尾去劣、队头去过期，滑动窗口 `O(n)`！",
            "**0-1 BFS（第 18 讲）**：边权 `0` 插队头、边权 `1` 插队尾，省掉堆！",
            "提醒：常数比数组略大，普通场景够用。",
        ],
        size=19.5, space_after=12, line_spacing=1.35,
    )
    _ftr(s, page_no)


def slide_11_linear_compare(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 线性容器速查", "`vector` / `stack` / `queue` / `deque` 怎么选？")

    add_table(
        s, 64, 158, T.CONTENT_W, 332,
        headers=["容器", "支持哪端操作", "能否用下标", "常用复杂度", "典型适用场景"],
        rows=[
            ["`vector<T>`", "尾部增删", "可以 `v[i]`", "尾插均摊 `O(1)`", "动态数组、邻接表"],
            ["`stack<T>`", "仅栈顶 `top`", "不行", "进出 `O(1)`", "括号匹配、DFS 模拟"],
            ["`queue<T>`", "队尾进、队头出", "不行", "进出 `O(1)`", "BFS、拓扑排序"],
            ["`deque<T>`", "首尾双向进出", "可以 `dq[i]`", "双端 `O(1)`", "单调队列、0-1 BFS"],
        ],
        col_widths=[190, 220, 174, 210, 358],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint", "amber"],
    )

    add_callout(
        s, 64, 522, T.CONTENT_W, 114,
        "清空技巧提醒：`vector` 和 `deque` 有 **`.clear()`**，但 `stack` 和 `queue` **没有 `.clear()`**！\n"
        "想清空栈或队列，直接写：`while (!q.empty()) q.pop();` 或重新赋值 `q = queue<int>();`！",
        tone="pink", size=20, align=PP_ALIGN.LEFT,
    )
    _ftr(s, page_no)


# =====================================================================
# 05 · priority_queue 优先队列 + 洛谷 P1090 合并果子
# =====================================================================
def slide_12_pq_basics(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · priority_queue", "大/小根堆：随时 `O(log n)` 取出最大或最小值")

    # 左：大根堆
    add_card(s, 64, 152, 560, 350, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 172, 504, 32, "默认：**大根堆**（最大值永远在堆顶）", size=22, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_line(s, 344, 232, 268, 286, color=T.TONES["amber"]["strong"], width_px=2.2)
    add_line(s, 344, 232, 420, 286, color=T.TONES["amber"]["strong"], width_px=2.2)
    _node_box(s, 344, 232, 22, "9", "amber", 19)
    _node_box(s, 268, 286, 20, "3", "white", 17.5)
    _node_box(s, 420, 286, 20, "1", "white", 17.5)
    add_code_box(
        s, 94, 322, 500,
        [
            "priority_queue<int> pq;",
            "pq.push(3); pq.push(9); pq.push(1);",
            "cout << pq.top();   // 输出 9!",
        ],
        title="max_heap.cpp", hl_lines=[1, 3],
        size_px=17.6, line_h_px=26.8, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    # 右：小根堆
    add_card(s, 656, 152, 560, 350, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 172, 504, 32, "常用：**小根堆**（最小值永远在堆顶）", size=22, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_line(s, 936, 232, 860, 286, color=T.TONES["mint"]["strong"], width_px=2.2)
    add_line(s, 936, 232, 1012, 286, color=T.TONES["mint"]["strong"], width_px=2.2)
    _node_box(s, 936, 232, 22, "1", "mint", 19)
    _node_box(s, 860, 286, 20, "3", "white", 17.5)
    _node_box(s, 1012, 286, 20, "9", "white", 17.5)
    add_code_box(
        s, 686, 322, 500,
        [
            "priority_queue<int, vector<int>,",
            "               greater<int>> pq;",
            "cout << pq.top();   // 输出 1!",
        ],
        title="min_heap.cpp", hl_lines=[1, 2],
        size_px=17.6, line_h_px=26.8, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_callout(
        s, 64, 526, T.CONTENT_W, 114,
        "小技巧：不想背 `greater<int>` 时，可往默认大根堆存**负数 `-x`**，取出再取负 `-pq.top()`！\n"
        "时间复杂度：`push` / `pop` 都是 **`O(log n)`**，`top()` 查堆顶 **`O(1)`**（注意**没有 `front()`**！）。",
        tone="sky", size=20, align=PP_ALIGN.LEFT,
    )
    _ftr(s, page_no)


def slide_13_pq_struct(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 结构体比较规则", "为什么结构体堆的 `operator<` 要“反着写”？")

    add_code_box(
        s, 64, 152, 684,
        [
            "struct Node",
            "{",
            "    int id, dist;",
            "    bool operator < (const Node &o) const",
            "    {",
            "        return dist > o.dist; // 反向 -> 小根堆!",
            "    }",
            "};",
            "priority_queue<Node> pq;",
            "pq.push({1, 10});",
            "pq.push({2, 3});",
            "cout << pq.top().dist;      // 输出 3!",
        ],
        title="struct_min_heap.cpp", hl_lines=[4, 6, 9, 12],
        size_px=17.8, line_h_px=27.2, head_h=36, pad_y=12, show_ln=True, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 560, 684, 82,
        "Dijkstra 最短路（第 22 讲）就天天用这套写法！\n"
        "别漏掉函数末尾的 **`const`** 和参数里的 **`const Node &o`**！",
        tone="mint", size=19,
    )

    add_card(s, 772, 152, 444, 240, title="一句话想通“为什么反着写”", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22)
    add_bullets(
        s, 798, 206, 392, 168,
        [
            "优先队列永远把**“更大”**的放在堆顶。",
            "写 `return dist > o.dist;` 就是骗它：",
            "**距离越小，反而越“大”** → 优先上浮！",
        ],
        size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 772, 404, 444, 238, title="对比记忆：`sort` vs 堆", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_table(
        s, 788, 456, 412, 168,
        headers=["场景", "`a.d < b.d`", "`a.d > b.d`"],
        rows=[
            ["`sort`", "小在前\n(升序)", "大在前\n(降序)"],
            ["`priority_queue`", "大在顶\n(大根堆)", "小在顶\n(小根堆)"],
        ],
        col_widths=[174, 119, 119],
        header_size=16.5, cell_size=16.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "pink"],
    )
    _ftr(s, page_no)


def slide_14_p1090_intro(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 转化", "洛谷 P1090：合并果子（贪心 + 小根堆）")

    add_card(s, 64, 154, T.CONTENT_W, 182, title="题目描述（数据规模：`n ≤ 10^{4}`, 每堆 `≤ 20000`）", tone="white", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=23.5)
    add_bullets(
        s, 94, 210, 1088, 108,
        [
            "桌上有 `n` 堆果子，每次任选**两堆**合并成一堆，消耗体力等于**两堆重量之和**。",
            "反复合并 `n - 1` 次直到只剩 1 堆，求**最小总消耗体力**。",
        ],
        size=20.5, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.38,
    )

    add_card(s, 64, 362, 560, 270, title="为什么每步选“最小的两堆”？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=23)
    add_bullets(
        s, 94, 420, 500, 194,
        [
            "越早被合并的果子，在后面会被**重复相加越多次**！",
            "把大堆早早合并，会像雪球一样把总消耗滚大。",
            "这就是经典的**哈夫曼树 (Huffman)** 贪心思想！",
        ],
        size=19.5, space_after=12, line_spacing=1.36,
    )

    add_card(s, 656, 362, 560, 270, title="为什么非用 `priority_queue` 不可？", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=23)
    add_bullets(
        s, 686, 420, 500, 194,
        [
            "合并出的新堆**必须放回集合**继续参与比较！",
            "若每轮重新 `sort` → `O(n^{2} log n)` 直接超时。",
            "小根堆弹出两个 + 压回一个只需 **`O(log n)`**！",
        ],
        size=19.5, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.36,
    )
    _ftr(s, page_no)


def slide_15_p1090_trace(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 手推", "官方样例 `{1, 2, 9}`：一步步模拟小根堆")

    add_card(s, 64, 152, T.CONTENT_W, 180, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_arrow(s, 290, 242, 344, 242, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_arrow(s, 610, 242, 664, 242, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_arrow(s, 930, 242, 984, 242, color=T.TONES["mint"]["strong"], width_px=2.8)
    add_flow_node(s, 96, 188, 194, 108, "初始小根堆", "{1, 2, 9}", tone="white", title_size=19, sub_size=19)
    add_flow_node(s, 344, 188, 266, 108, "弹 1 和 2", "耗费 +3 · 压回 3", tone="sky", title_size=19, sub_size=17.5)
    add_flow_node(s, 664, 188, 266, 108, "弹 3 和 9", "耗费 +12 · 压回 12", tone="amber", title_size=19, sub_size=17.5)
    add_flow_node(s, 984, 188, 200, 108, "总消耗", "3 + 12 = 15", tone="white", title_size=19, sub_size=19)

    add_table(
        s, 64, 356, T.CONTENT_W, 206,
        headers=["轮次", "堆内状态（升序视图）", "弹出最小两堆", "本次消耗", "累计 `ans`"],
        rows=[
            ["初始", "`{1, 2, 9}`", "—", "—", "0"],
            ["第 1 轮", "pop `1, 2` → push `3` → `{3, 9}`", "`1` 与 `2`", "`1 + 2 = 3`", "3"],
            ["第 2 轮", "pop `3, 9` → push `12` → `{12}`", "`3` 与 `9`", "`3 + 9 = 12`", "**`15`**"],
        ],
        col_widths=[120, 444, 200, 200, 188],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "sky", "mint"],
    )

    add_callout(
        s, 64, 584, T.CONTENT_W, 60,
        "反例对照：若先合 `2` 和 `9`（花 `11`），再合 `1` 和 `11`（花 `12`），总消耗高达 **`23 > 15`**！",
        tone="pink", size=19.5,
    )
    _ftr(s, page_no)


def slide_16_p1090_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 代码 (1/2)", "洛谷 P1090：建小根堆并读入果子（行 1–16）")

    add_code_box(
        s, 64, 148, 704, P1090_CODE[:16],
        title="p1090_merge_fruits.cpp (1/2)", hl_lines=[3, 10, 15],
        size_px=17.6, line_h_px=26.5, head_h=36, pad_y=10, start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 792, 148, 424, 240, title="小根堆三参数模板", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 206, 372, 166,
        [
            "第 1 个：**元素类型** `ll`。",
            "第 2 个：**底层容器** `vector<ll>`。",
            "第 3 个：**比较器** `greater<ll>`。",
        ],
        size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.35,
    )

    add_card(s, 792, 412, 424, 212, title="为什么要开 `ll`？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 818, 468, 372, 140,
        [
            "本题最坏答案接近 `10^{9}`，",
            "养成累加题全开 **`long long`** 的习惯，",
            "换到加强版数据也绝不爆 `int`！",
        ],
        size=19, space_after=10, line_spacing=1.35,
    )
    _ftr(s, page_no)


def slide_17_p1090_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "05 · 例题 1 代码 (2/2)", "洛谷 P1090：合并两堆并压回新堆（行 17–29）")

    add_code_box(
        s, 64, 148, 704, P1090_CODE[16:],
        title="p1090_merge_fruits.cpp (2/2)", hl_lines=[2, 4, 6, 8, 9],
        size_px=18.2, line_h_px=28.0, head_h=36, pad_y=12, start_ln=17, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 588, 704, 58,
        "时间复杂度：**`O(n log n)`**（共 `n - 1` 轮）  ·  空间：**`O(n)`**",
        tone="mint", size=19.5,
    )

    add_card(s, 792, 148, 424, 232, title="为什么写 `pq.size() > 1`？", tone="white", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 204, 372, 160,
        [
            "每轮必须弹出 **2 堆**合并成 1 堆。",
            "只剩 1 堆时，全部果子已合成完毕。",
            "若 `n = 1`：循环 0 次，直接输出 `0`！",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 400, 424, 246, title="扩展：加强版怎么做？", tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 456, 372, 174,
        [
            "若 `n = 10^{7}`，堆的 `log n` 也会超时！",
            "桶排后开两个普通队列（原堆队列 + 新堆队列），每次比队头即可做到 **`O(n)`**！",
        ],
        size=19, bullet_color=T.TONES["violet"]["strong"], space_after=12, line_spacing=1.38,
    )
    _ftr(s, page_no)


# =====================================================================
# 06 · set / multiset + 洛谷 P5250 木材仓库
# =====================================================================
def slide_18_set_basics(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · set 有序集合", "自动升序 + 自动去重：底层红黑树")

    add_code_box(
        s, 64, 152, 684,
        [
            "set<int> s;",
            "s.insert(5); s.insert(2); s.insert(5);",
            "// 此时 s 为 {2, 5}（自动升序 + 去重!）",
            "s.count(2);                 // 存在返回 1",
            "set<int>::iterator it = s.lower_bound(3); // >= 3",
            "set<int>::iterator up = s.upper_bound(3); // > 3",
            "s.erase(2);                 // 按值删 O(log n)",
            "int mn = *s.begin();        // 最小值",
            "int mx = *s.rbegin();       // 最大值",
        ],
        title="set_basics.cpp", hl_lines=[3, 5, 8, 9],
        size_px=17.8, line_h_px=27.8, head_h=36, pad_y=12, show_ln=True, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 512, 684, 130,
        "性能铁律：务必调**成员函数 `s.lower_bound(x)`**（`O(log n)`）！\n"
        "若误写成全局 `lower_bound(s.begin(), s.end(), x)`，会退化成 **`O(n)` TLE**！",
        tone="pink", size=19.2, align=PP_ALIGN.LEFT,
    )

    add_card(s, 772, 152, 444, 240, title="常用操作复杂度", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 798, 208, 392, 166,
        [
            "`insert` / `erase` / `find`：全 **`O(log n)`**。",
            "`s.begin()` / `s.rbegin()`：查最值 **`O(1)`**。",
            "`s.empty()` / `s.size()`：**`O(1)`**。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 772, 412, 444, 226, title="前驱后继怎么写？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 798, 468, 392, 152,
        [
            "后继（`>= x`）：`s.lower_bound(x)`。",
            "前驱（`< x`）：先判 `it != s.begin()`，",
            "再取 **`prev(it)`**（防越界！）",
        ],
        size=19, space_after=12, line_spacing=1.35,
    )
    _ftr(s, page_no)


def slide_19_multiset_erase(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · multiset 与失效坑", "删一个 vs 全删光，以及 `erase` 迭代器失效")

    add_card(s, 64, 152, 560, 294, title="`multiset` 允许重复元素：怎么单删？", tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"], title_size=22)
    add_code_box(
        s, 88, 206, 512,
        [
            "multiset<int> ms = {1, 2, 2, 2, 5};",
            "// 错误: 把 3 个 2 全部删光!",
            "ms.erase(2);",
            "// 正确: 只删找到的那 1 个 2!",
            "multiset<int>::iterator it = ms.find(2);",
            "if (it != ms.end()) ms.erase(it);",
        ],
        title="multiset_erase.cpp", hl_lines=[3, 5, 6],
        size_px=17.6, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 656, 152, 560, 294, title="头号暗坑：`erase(it)` 会让 `it` 失效！", tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"], title_size=22)
    add_code_box(
        s, 680, 206, 512,
        [
            "// 错误: 删除后再读 *it 或 it++ 崩溃!",
            "s.erase(it); cout << *it;",
            "// 正确 1: 先输出再删除!",
            "cout << *it << '\\n'; s.erase(it);",
            "// 正确 2: 循环删除接收新迭代器!",
            "it = s.erase(it);",
        ],
        title="iterator_invalidate.cpp", hl_lines=[2, 4, 6],
        size_px=17.6, line_h_px=27.0, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_callout(
        s, 64, 480, T.CONTENT_W, 156,
        "记住 `erase` 的返回值（C++11/17 标准）：\n"
        "`s.erase(it)` 会**销毁** `it` 指向的节点，使旧 `it` 变成悬空野指针，\n"
        "但它同时会返回**下一个有效元素的迭代器**！边遍历边删必写 `it = s.erase(it);`！",
        tone="sky", size=20, align=PP_ALIGN.LEFT,
    )
    _ftr(s, page_no)


def slide_20_p5250_intro(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题 2 转化", "洛谷 P5250：木材仓库（`set` 定位前驱后继）")

    add_card(s, 64, 152, T.CONTENT_W, 134, tone="white", radius=16, accent_left=T.PRIMARY)
    add_bullets(
        s, 94, 168, 1088, 102,
        [
            "**`1 len`（进货）**：存入长 `len` 的木材；若已存在，输出 `Already Exist`。",
            "**`2 len`（出货）**：取出最接近 `len` 的木材（距离相同取**较短**的）并删除；空则输出 `Empty`。",
        ],
        size=19.8, space_after=10, line_spacing=1.36,
    )

    # 数轴示意图（先画轴线再画点）
    add_card(s, 64, 308, T.CONTENT_W, 212, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 326, 1088, 30, "核心动作：一次 `it = s.lower_bound(len)` 夹住左右**唯二候选者**！", size=20, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_line(s, 170, 424, 1110, 424, color=T.PRIMARY, width_px=3.0)
    add_circle(s, 410, 424, 11, fill=T.TONES["mint"]["strong"], border=T.WHITE, border_w=2.2)
    add_circle(s, 640, 424, 9, fill=T.TONES["amber"]["strong"], border=T.WHITE, border_w=2.2)
    add_circle(s, 840, 424, 11, fill=T.TONES["violet"]["strong"], border=T.WHITE, border_w=2.2)

    add_text(s, 290, 376, 240, 30, "`pre = prev(it)`", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 540, 376, 200, 30, "目标 `len`", size=17.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, 706, 376, 268, 30, "`it = lower_bound(len)`", size=17.0, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text(s, 270, 444, 280, 58, "左边最近（`< len`）\n距离 = `len - *pre`", size=17.0, color=T.TONES["mint"]["text"], align=PP_ALIGN.CENTER, line_spacing=1.35)
    add_text(s, 700, 444, 280, 58, "右边最近（`>= len`）\n距离 = `*it - len`", size=17.0, color=T.TONES["violet"]["text"], align=PP_ALIGN.CENTER, line_spacing=1.35)

    add_callout(
        s, 64, 544, T.CONTENT_W, 96,
        "距离相等必须选较短的！所以比较条件写 `len - *pre <= *it - len`（**带等号** `<=`）！\n"
        "两个边界绝不能漏：`it == s.end()` 只能选 `prev(it)`；`it == s.begin()` 只能选 `it`！",
        tone="amber", size=19.5,
    )
    _ftr(s, page_no)


def slide_21_p5250_trace(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题 2 手推", "样例追踪：三种边界与等距选短一网打尽")

    add_table(
        s, 64, 156, T.CONTENT_W, 336,
        headers=["操作", "`lower_bound(len)`", "命中分支", "输出与操作后 `set`"],
        rows=[
            ["`1 1`, `1 3`, `1 5`", "—", "进货插入", "`{1, 3, 5}`"],
            ["`2 4`", "`it` 指向 `5`", "`4-3 <= 5-4`（等距！）", "选 **`3`** → `{1, 5}`"],
            ["`2 0`", "`it` 指向 `1` (`begin`)", "左边没人，只能选 `it`", "选 **`1`** → `{5}`"],
            ["`2 9`", "`it` 为 `end()`", "右边没人，选 `prev(it)`", "选 **`5`** → `{}`"],
            ["`2 2`", "—", "`s.empty()` 为真", "输出 **`Empty`**"],
        ],
        col_widths=[216, 280, 316, 340],
        header_size=19.5, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "amber", "sky", "violet", "pink"],
    )

    add_callout(
        s, 64, 524, T.CONTENT_W, 114,
        "看第 2 行 **`2 4`**：`3` 和 `5` 到 `4` 的距离都是 `1`，题目要求取较短的 **`3`**！\n"
        "看第 4 行 **`2 9`**：`lower_bound(9)` 返回 `end()`，必须先用 `prev(it)` 退回 `5`，绝不能 `*it`！",
        tone="mint", size=19.8, align=PP_ALIGN.LEFT,
    )
    _ftr(s, page_no)


def slide_22_p5250_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题 2 代码 (1/3)", "洛谷 P5250：读入与 `op == 1` 进货（行 1–13）")

    add_code_box(
        s, 64, 148, 704, P5250_CODE[:13],
        title="p5250_warehouse.cpp (1/3)", hl_lines=[5, 6, 9, 13],
        size_px=18.0, line_h_px=28.0, head_h=36, pad_y=12, start_ln=1, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 588, 704, 58,
        "操作数 `m ≤ 10^{5}`，加上 **`sync_with_stdio(false)`** 读入更快！",
        tone="sky", size=19.5,
    )

    add_card(s, 792, 148, 424, 240, title="为什么不用 `vector`？", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 818, 204, 372, 166,
        [
            "本题需**动态增删 + 查前驱后继**。",
            "`vector` 插入删除是 `O(n)` 会 TLE。",
            "`set` 全部操作稳定 **`O(log m)`**！",
        ],
        size=19, space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 412, 424, 234, title="小细节：木材长度唯一", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 468, 372, 160,
        [
            "题目明确要求“相同长度不能重复存放”，",
            "因此用 **`set<int>`** 正好合适，",
            "不需要上 `multiset<int>`。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35,
    )
    _ftr(s, page_no)


def slide_23_p5250_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题 2 代码 (2/3)", "洛谷 P5250：判重插入与出货判空（行 14–27）")

    add_code_box(
        s, 64, 148, 704, P5250_CODE[13:27],
        title="p5250_warehouse.cpp (2/3)", hl_lines=[3, 6, 10, 13],
        size_px=18.0, line_h_px=26.8, head_h=36, pad_y=10, start_ln=14, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 594, 704, 56,
        "先判 **`s.empty()`**，否则空集 `prev(end())` 直接 RE！",
        tone="pink", size=19,
    )

    add_card(s, 792, 148, 424, 236, title="进货判重 `s.count(len)`", tone="white", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 200, 372, 168,
        [
            "在 `set` 中 `count` 只返回 `0` 或 `1`。",
            "存在输出 **`Already Exist`**。",
            "不存在再 `s.insert(len)`。",
        ],
        size=19, bullet_color=T.TONES["amber"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 404, 424, 244, title="小技巧：`continue` 扁平缩进", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 818, 460, 372, 170,
        [
            "仓库为空时输出 `Empty` 后立刻 `continue`；",
            "保证进入后面代码的 `set` **至少有 1 根木材**！",
            "代码更短，也绝不会忘掉判空。",
        ],
        size=19, space_after=12, line_spacing=1.35,
    )
    _ftr(s, page_no)


def slide_24_p5250_code_3(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 例题 2 代码 (3/3)", "洛谷 P5250：比距离与安全 `erase`（行 28–43）")

    add_code_box(
        s, 64, 148, 704, P5250_CODE[27:],
        title="p5250_warehouse.cpp (3/3)", hl_lines=[1, 3, 5, 8, 11, 12],
        size_px=17.5, line_h_px=26.5, head_h=36, pad_y=8, start_ln=28, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 792, 148, 424, 240, title="三分支精准覆盖所有情况", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 204, 372, 166,
        [
            "`it == s.end()` → 只能选 `prev(it)`。",
            "`it == s.begin()` → 保持 `it`。",
            "否则左右都有 → 用 **`<=`** 比较距离。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 404, 424, 240, title="第 38–39 行顺序绝不能反！", tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22)
    add_bullets(
        s, 818, 458, 372, 170,
        [
            "先 **`cout <<`** `*best`，再 **`s.erase(best)`**！",
            "一旦先 `erase`，`best` 立即失效崩溃！",
            "按迭代器删除均摊 **`O(1)`**，最快最稳。",
        ],
        size=19, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.34,
    )
    _ftr(s, page_no)


# =====================================================================
# 07 · map vs unordered_map + 洛谷 P5266 学籍管理
# =====================================================================
def slide_25_map_basics(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "07 · map 键值映射", "连“字符串”和 `10^{18}` 都能直接当下标！")

    add_code_box(
        s, 64, 152, 684,
        [
            "map<string, int> mp;",
            "mp[\"Alice\"] = 95;            // 插入或修改",
            "if (mp.find(\"Bob\") == mp.end())",
            "    cout << \"Not found\\n\";   // 安全查询!",
            "mp.erase(\"Alice\");           // 按键删除",
            "int sz = mp.size();          // 键的总个数",
            "map<string, int>::iterator it;",
            "for (it = mp.begin(); it != mp.end(); it++)",
            "    cout << it->first << ' ' << it->second << '\\n';",
        ],
        title="map_basics.cpp", hl_lines=[2, 3, 7, 8],
        size_px=17.5, line_h_px=27.0, head_h=36, pad_y=11, show_ln=True, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 480, 684, 158,
        "头号暗坑：**`if (mp[\"Bob\"] == 0)` 会偷偷插入 `(\"Bob\", 0)`！**\n"
        "`mp.size()` 莫名变大，还分不清“0 分”还是“不存在”！\n"
        "查询前先判 **`mp.find(k) == mp.end()`** 或 `count(k) == 0`！",
        tone="pink", size=19.2, align=PP_ALIGN.LEFT,
    )

    add_card(s, 772, 152, 444, 238, title="`map` 的三大超能力", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 798, 208, 392, 164,
        [
            "键任意：`string`、`ll`、`pair` 均支持。",
            "内部自动按**键升序**排列，遍历有序。",
            "增删查改稳定 **`O(log n)`**，不怕爆数组。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 772, 402, 444, 238, title="`map` 遍历与风格规范", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_bullets(
        s, 798, 456, 392, 168,
        [
            "键取 **`it->first`**，值取 **`it->second`**。",
            "改值可直接写 `it->second += 1;`。",
            "统一显式迭代器，不用 `auto [k, v]`。",
        ],
        size=19, space_after=10, line_spacing=1.34,
    )
    _ftr(s, page_no)


def slide_26_map_vs_umap(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "07 · map vs unordered_map", "红黑树稳还是哈希表快？一张表彻底看懂")

    add_table(
        s, 64, 162, T.CONTENT_W, 314,
        headers=["对比维度", "`map<K, V>`（红黑树）", "`unordered_map<K, V>`（哈希表）"],
        rows=[
            ["键是否有序", "按 `K` 严格**升序**排列", "完全**无序**"],
            ["单次操作复杂度", "稳定 **`O(log n)`**", "均摊 `O(1)`，最坏可退化 **`O(n)`**"],
            ["自定义键类型", "需定义 `operator<`（支持 `pair`）", "需手写哈希函数（不支持 `pair`）"],
            ["比赛推荐场景", "**首选！** 稳妥不怕被卡哈希", "极度卡常、且无构造 hack 数据时"],
        ],
        col_widths=[210, 460, 482],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "amber"],
    )

    add_callout(
        s, 64, 514, T.CONTENT_W, 120,
        "避坑提示：Codeforces 等赛事经常有专门构造的 **Anti-Hash 测试点**，\n"
        "会让默认 `unordered_map` 直接退化到 `O(n^{2})` 超时！平时做题优先用 **`map`**！",
        tone="amber", size=20,
    )
    _ftr(s, page_no)


def slide_27_p5266_intro(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 转化", "洛谷 P5266：学籍管理（`map<string, int>`）")

    add_table(
        s, 64, 152, T.CONTENT_W, 250,
        headers=["操作", "输入格式", "要求行为", "输出结果"],
        rows=[
            ["`1`", "`1 name score`", "插入学生成绩；若已存在则覆盖", "`OK`"],
            ["`2`", "`2 name`", "查询成绩（**严防 `mp[k]` 误插！**）", "成绩 或 `Not found`"],
            ["`3`", "`3 name`", "删除该学生记录", "`Deleted successfully` 或 `Not found`"],
            ["`4`", "`4`", "输出当前学生总人数", "`mp.size()`"],
        ],
        col_widths=[100, 240, 420, 392],
        header_size=19.5, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "amber", None, "mint"],
    )

    add_card(s, 64, 424, T.CONTENT_W, 214, title="官方样例追踪（`n = 5`）", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22.5)
    add_table(
        s, 92, 476, 1096, 138,
        headers=["`1 lxl 10`", "`2 lxl`", "`3 lxl`", "`2 lxl`", "`4`"],
        rows=[
            ["`OK`", "`10`", "`Deleted successfully`", "`Not found`", "`0`"],
            ["size = 1", "存在", "size = 0", "未误插!", "size = 0"],
        ],
        col_widths=[219, 219, 222, 218, 218],
        header_size=18.5, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["white", "mint"],
    )
    _ftr(s, page_no)


def slide_28_p5266_code_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 代码 (1/3)", "洛谷 P5266：框架与操作 1 插入修改（行 1–16）")

    add_code_box(
        s, 64, 148, 704, P5266_CODE[:16],
        title="p5266_students.cpp (1/3)", hl_lines=[9, 10, 14],
        size_px=17.6, line_h_px=26.5, head_h=36, pad_y=10, start_ln=1, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 792, 148, 424, 236, title="为什么选 `map<string, int>`？", tone="white", radius=16, accent_left=T.PRIMARY, title_size=22)
    add_bullets(
        s, 818, 204, 372, 162,
        [
            "学生姓名是**字符串**，无法做普通数组下标。",
            "用 `map<string, int>` 把姓名映射到成绩，",
            "查、改、删全部一行搞定！",
        ],
        size=19, space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 400, 424, 240, title="小技巧：插入/覆盖通吃", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 454, 372, 170,
        [
            "操作 `1` 直接写 **`mp[name] = score;`**。",
            "不存在自动新建，已存在直接覆盖！",
            "写入时正适合用 `operator[]`。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.34,
    )
    _ftr(s, page_no)


def slide_29_p5266_code_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 代码 (2/3)", "洛谷 P5266：操作 2 安全查询防误插（行 17–31）")

    add_code_box(
        s, 64, 148, 704, P5266_CODE[16:31],
        title="p5266_students.cpp (2/3)", hl_lines=[3, 10, 11, 13],
        size_px=17.8, line_h_px=26.5, head_h=36, pad_y=10, start_ln=17, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 610, 704, 50,
        "绝不能写 `if (mp[name] == 0)`——学生真考 **0 分**也会被误判！",
        tone="pink", size=18.5,
    )

    add_card(s, 792, 148, 424, 246, title="写对查询的两步公式", tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 202, 372, 176,
        [
            "第 1 步：`mp.find(name) == mp.end()`。",
            "第 2 步：存在后，再读 `mp[name]`。",
            "进阶：存 `it` 后直接读 `it->second`！",
        ],
        size=19, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.34,
    )

    add_card(s, 792, 412, 424, 248, title="为什么不用 `mp.count` 查两遍？", tone="sky", radius=16, accent_left=T.PRIMARY, title_size=22)
    add_bullets(
        s, 818, 468, 372, 170,
        [
            "用显式迭代器接 `mp.find(name)`，",
            "一次判存在 + 读 **`it->second`**，",
            "卡常题比 `find` + `mp[name]` 快一倍！",
        ],
        size=19, space_after=12, line_spacing=1.36,
    )
    _ftr(s, page_no)


def slide_30_p5266_code_3(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 例题 3 代码 (3/3)", "洛谷 P5266：删除学生与汇总人数（行 32–47）")

    add_code_box(
        s, 64, 148, 704, P5266_CODE[31:],
        title="p5266_students.cpp (3/3)", hl_lines=[4, 8, 9, 13],
        size_px=17.6, line_h_px=26.5, head_h=36, pad_y=10, start_ln=32, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 792, 148, 424, 232, title="删除前也必须判存在！", tone="white", radius=16, accent_left=T.TONES["pink"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 204, 372, 158,
        [
            "题意要求不存在时输出 `Not found`。",
            "存在时先 `mp.erase(name)`，",
            "再输出 `Deleted successfully`！",
        ],
        size=19, bullet_color=T.TONES["pink"]["strong"], space_after=12, line_spacing=1.35,
    )

    add_card(s, 792, 400, 424, 224, title="操作 4 一行秒杀", tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"], title_size=22.5)
    add_bullets(
        s, 818, 456, 372, 150,
        [
            "因为前面操作 2 从没误插过幽灵数据，",
            "`mp.size()` 永远严格等于**真实学生数**！",
            "复杂度：`O(1)`。",
        ],
        size=19, bullet_color=T.TONES["mint"]["strong"], space_after=10, line_spacing=1.35,
    )
    _ftr(s, page_no)


# =====================================================================
# 08 · <algorithm> 高频工具
# =====================================================================
def slide_31_algo_unique(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 算法工具 1", "`lower_bound` 与 `unique` 离散化三行模板")

    add_card(s, 64, 152, 560, 290, title="排序数组二分计数（先排序！）", tone="white", radius=16, accent_top=T.PRIMARY, title_size=22.5)
    add_code_box(
        s, 88, 206, 512,
        [
            "// a[1..n] 已按升序排列",
            "int p = lower_bound(a+1, a+n+1, x) - a;",
            "int q = upper_bound(a+1, a+n+1, x) - a;",
            "// p: 首个 >= x | q: 首个 > x",
            "int cnt = q - p; // x 出现的次数!",
        ],
        title="binary_search_stl.cpp", hl_lines=[2, 3, 5],
        size_px=17.5, line_h_px=27.5, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 656, 152, 560, 290, title="去重 + 离散化三行模板", tone="white", radius=16, accent_top=T.TONES["mint"]["strong"], title_size=22.5)
    add_code_box(
        s, 680, 206, 512,
        [
            "sort(v.begin(), v.end());",
            "v.erase(unique(v.begin(), v.end()),",
            "        v.end());",
            "int id = lower_bound(v.begin(),",
            "         v.end(), x) - v.begin() + 1;",
        ],
        title="discretize.cpp", hl_lines=[1, 2, 4],
        size_px=17.5, line_h_px=27.5, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )

    add_card(s, 64, 466, T.CONTENT_W, 174, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 482, 1088, 28, "图解 `unique`：只合并**相邻**重复，且**不会自动缩短容器**！", size=19.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_array_strip(s, 96, 534, ["1", "2", "2", "5", "5", "9"], cell_w=64, cell_h=44, gap=8, tones=["sky", "sky", "pink", "sky", "pink", "sky"], size=18)
    add_arrow(s, 540, 556, 616, 556, color=T.TONES["amber"]["strong"], width_px=2.8)
    add_array_strip(s, 636, 534, ["1", "2", "5", "9", "?", "?"], cell_w=64, cell_h=44, gap=8, tones=["mint", "mint", "mint", "mint", "slate", "slate"], size=18)
    add_text(s, 1068, 526, 132, 60, "末尾垃圾\n需 `erase`!", size=16.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)
    _ftr(s, page_no)


def slide_32_algo_perm(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 算法工具 2", "`next_permutation`：一键生成全部排列")

    add_code_box(
        s, 64, 152, 684,
        [
            "int a[4] = {0, 1, 2, 3};",
            "sort(a + 1, a + 4); // 务必先排成最小字典序!",
            "do",
            "{",
            "    for (int i = 1; i <= 3; i++)",
            "        cout << a[i] << ' ';",
            "    cout << '\\n';",
            "} while (next_permutation(a + 1, a + 4));",
        ],
        title="all_perm.cpp", hl_lines=[2, 3, 8],
        size_px=17.8, line_h_px=28.0, head_h=36, pad_y=12, show_ln=True, title_size=CODE_TITLE_SZ,
    )
    add_callout(
        s, 64, 514, 684, 124,
        "必须用 **`do ... while`**，才能把最初的 `1 2 3` 也输出出来！\n"
        "遇到**重复元素**（如 `{1, 1, 2}`）它会自动去重，只输出 3 种不同排列！",
        tone="sky", size=19.5, align=PP_ALIGN.LEFT,
    )

    add_card(s, 772, 152, 444, 290, title="数据规模红线：`n!` 爆炸！", tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"], title_size=22.5)
    add_table(
        s, 792, 210, 404, 206,
        headers=["`n`", "排列数 `n!`", "能否暴搜？"],
        rows=[
            ["`8`", "`40,320`", "轻松秒过"],
            ["`10`", "`3,628,800`", "卡时间可过"],
            ["`11`", "`39,916,800`", "危险！易 TLE"],
            ["`12`", "`479,001,600`", "绝对超时"],
        ],
        col_widths=[74, 178, 152],
        header_size=18.0, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", "amber", "pink", "pink"],
    )

    add_card(s, 772, 464, 444, 174, title="配套函数", tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"], title_size=22.5)
    add_bullets(
        s, 798, 518, 392, 106,
        [
            "求上一个排列：**`prev_permutation`**。",
            "先降序排列，再倒着枚举全部排列。",
        ],
        size=19, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.35,
    )
    _ftr(s, page_no)


def slide_33_algo_nth(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 算法工具 3", "`nth_element` 线性找第 `k` 小与高频工具")

    add_card(s, 64, 152, 560, 404, title="`nth_element`：均摊 `O(n)` 找第 `k` 小！", tone="white", radius=16, accent_top=T.TONES["violet"]["strong"], title_size=22.5)
    add_code_box(
        s, 88, 206, 512,
        [
            "// 目标: 找 a[0..n-1] 第 k 小 (0-based)",
            "nth_element(a, a + k, a + n);",
            "cout << a[k] << '\\n';",
            "// 左边都 <= a[k]，右边都 >= a[k]",
            "// 左右两侧内部不一定完全有序!",
        ],
        title="nth_element.cpp", hl_lines=[2, 3],
        size_px=17.5, line_h_px=27.5, head_h=34, pad_y=10, show_ln=False, title_size=CODE_TITLE_SZ,
    )
    add_array_strip(s, 0, 448, ["<= ?", "<= ?", "第k小", ">= ?", ">= ?"], cell_w=88, cell_h=48, gap=10, tones=["sky", "sky", "violet", "mint", "mint"], size=16.5, center_in=(64, 560))
    add_text(s, 88, 504, 512, 34, "只把 `a[k]` 放回正确位置，比全排序 `O(n log n)` 快！", size=17.0, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_table(
        s, 656, 152, 560, 404,
        headers=["高频函数", "一句话作用", "复杂度"],
        rows=[
            ["`reverse(l, r)`", "原地反转 `[l, r)`", "`O(n)`"],
            ["`*max_element(l, r)`", "返回区间最大值", "`O(n)`"],
            ["`*min_element(l, r)`", "返回区间最小值", "`O(n)`"],
            ["`fill(l, r, val)`", "整段赋任意初值", "`O(n)`"],
            ["`swap(a, b)`", "交换两个变量", "`O(1)`"],
        ],
        col_widths=[236, 214, 110],
        header_size=19.0, cell_size=18.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_callout(
        s, 64, 582, T.CONTENT_W, 60,
        "`memset` 只能按字节赋 `0` 或 `-1`；想给数组全赋 `1` 或 `INF`，请用 **`fill(a+1, a+n+1, INF)`**！",
        tone="mint", size=19.5,
    )
    _ftr(s, page_no)


# =====================================================================
# 09 · 容器选型总表 (2 页 × 4 行大字)
# =====================================================================
def slide_34_decision_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 容器选型总表 (1/2)", "序列容器与线性适配器：4 选 1 速查")

    add_table(
        s, 64, 162, T.CONTENT_W, 336,
        headers=["题目核心需求", "首选容器", "核心操作", "复杂度", "一句避坑"],
        rows=[
            ["变长数组 / 邻接表", "`vector<T>`", "`push_back` / `[i]`", "均摊 `O(1)`", "避免中间频繁插删"],
            ["后进先出 / 括号匹配", "`stack<T>`", "`push` / `top` / `pop`", "`O(1)`", "取值是 `top` 非 `front`"],
            ["先进先出 / BFS 搜图", "`queue<T>`", "`push` / `front` / `pop`", "`O(1)`", "无 `.clear()` 方法"],
            ["双端进出 / 单调队列", "`deque<T>`", "`push_front` / `back`", "`O(1)`", "常数比手写数组略大"],
        ],
        col_widths=[262, 180, 260, 160, 290],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["sky", "violet", "mint", "amber"],
    )

    add_callout(
        s, 64, 530, T.CONTENT_W, 106,
        "选型口诀：只要随机下标和尾插 → **`vector`**；只动一头 → **`stack`**；\n"
        "一头进一头出 → **`queue`**；两头都要动 → **`deque`**！",
        tone="sky", size=20.5,
    )
    _ftr(s, page_no)


def slide_35_decision_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 容器选型总表 (2/2)", "堆与有序关联容器：按需求 3 秒锁定")

    add_table(
        s, 64, 162, T.CONTENT_W, 336,
        headers=["题目核心需求", "首选容器", "核心操作", "复杂度", "一句避坑"],
        rows=[
            ["动态取最大/最小值", "`priority_queue`", "`push` / `top` / `pop`", "`O(log n)`", "默认大根，小根传 `greater`"],
            ["有序去重 / 前驱后继", "`set<T>`", "`insert` / `lower_bound`", "`O(log n)`", "调成员 `s.lower_bound`"],
            ["允许重复有序集合", "`multiset<T>`", "`erase(find(x))`", "`O(log n)`", "别直接 `erase(x)` 全删"],
            ["字符串 / 大值域映射", "`map<K, V>`", "`find` / `[k]` / `erase`", "`O(log n)`", "查询绝不用 `mp[k]`"],
        ],
        col_widths=[262, 198, 250, 152, 290],
        header_size=19.5, cell_size=18.2,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["amber", "mint", "pink", "sky"],
    )

    add_callout(
        s, 64, 530, T.CONTENT_W, 106,
        "实战原则：先用**稳定可靠**的容器拿满分（如 `map` / `set`）；\n"
        "遇到极度卡常的题目，再考虑 `unordered_map` 或手写数组/离散化优化！",
        tone="mint", size=20.5,
    )
    _ftr(s, page_no)


# =====================================================================
# 10 · 结构化避坑卡（2 页 × 3 张 = 6 个高频翻车点）
# =====================================================================
def slide_36_pitfalls_1(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑清单 (1/2)", "堆与有序集合最常翻车的 3 个失误")

    pitfalls = [
        (
            "01", "堆比较器写反",
            "把 priority_queue 当成升序 sort",
            "return dist < o.dist;",
            "return dist > o.dist;",
            "小根堆要反向，记 greater！",
            "amber",
        ),
        (
            "02", "multiset 删光同类",
            "想删一个 x，却把所有 x 都清空",
            "ms.erase(x);",
            "ms.erase(ms.find(x));",
            "单删传迭代器，且先判 != end！",
            "pink",
        ),
        (
            "03", "set 用全局二分",
            "红黑树不支持随机跳转，退化 O(n)",
            "lower_bound(s.begin(),s.end(),x)",
            "s.lower_bound(x);",
            "set/map 永远调成员二分函数！",
            "violet",
        ),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 150, cw, 414, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "口诀：**小根堆 `>` 反向  ·  `multiset` 删迭代器  ·  `set` 调成员二分！**",
        tone="sky", size=20.5,
    )
    _ftr(s, page_no)


def slide_37_pitfalls_2(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 避坑清单 (2/2)", "映射、迭代器与去重最常翻车的 3 个失误")

    pitfalls = [
        (
            "04", "mp[k] 意外插 0",
            "查询不存在键时顺手创建默认值 0",
            "if (mp[name] == 0)",
            "if (mp.find(name)==mp.end())",
            "查用 find，改才用 []！",
            "pink",
        ),
        (
            "05", "erase 后迭代器失效",
            "节点被销毁后继续读取 *it 或 it++",
            "s.erase(it); cout << *it;",
            "cout << *it; s.erase(it);",
            "先读后删；循环写 it=s.erase(it)",
            "amber",
        ),
        (
            "06", "unique 忘排序或删尾",
            "只去相邻重复，且不自动缩短容器",
            "unique(v.begin(), v.end());",
            "sort + v.erase(unique(...),end)",
            "排序、unique、erase 三件套齐全！",
            "sky",
        ),
    ]
    cw = 366
    for idx, (num, tit, reason, bad, good, rule, tone) in enumerate(pitfalls):
        _draw_pitfall_card(s, 64 + idx * (cw + 27), 150, cw, 414, num, tit, reason, bad, good, rule, tone)

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "提交前 10 秒自检：`pop/top/front` 判空了吗？`size()-1` 强转 `(int)` 了吗？",
        tone="amber", size=20,
    )
    _ftr(s, page_no)


# =====================================================================
# 11 · 总结与课后必刷
# =====================================================================
def slide_38_summary(prs, page_no):
    s = add_blank_slide(prs)
    _hdr(s, "11 · 总结与课后必刷", "一页回顾第 12 讲 STL 全家桶 & 配套题单")

    add_card(s, 64, 152, 560, 410, title="STL 实战四条黄金习惯", tone="white", radius=16, accent_top=T.PRIMARY, title_size=23)
    add_bullets(
        s, 92, 210, 504, 224,
        [
            "牢记 **`[begin, end)`**，`end()` 不可解引用。",
            "写 `set` / `map`：**查 `find`，`set` 成员二分**。",
            "写小根堆：记得 `greater` 或 **`operator<` 反向**。",
            "离散化三板斧：`sort` + `erase(unique)` + `lower_bound`。",
        ],
        size=19.5, space_after=14, line_spacing=1.36,
    )
    add_rect(s, 92, 446, 504, 92, fill=T.TONES["sky"]["fill"], border=T.TONES["sky"]["border"], border_w=1.4, radius=12)
    add_text(
        s, 108, 454, 472, 76,
        "选容器先问三件事：\n**有序吗？允许重复吗？要动态最值吗？**",
        size=19.0, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.4,
    )

    add_card(s, 656, 152, 560, 410, title="洛谷课后必刷题单", tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"], title_size=23)
    add_table(
        s, 680, 208, 512, 286,
        headers=["题号", "题目名称", "巩固重点"],
        rows=[
            ["P1090", "合并果子", "小根堆 `priority_queue`"],
            ["P5250", "木材仓库", "`set` 前驱后继二分"],
            ["P5266", "学籍管理", "`map` 增删查改"],
            ["P3156", "询问学号", "`vector` 动态数组"],
            ["P1706", "全排列问题", "`next_permutation`"],
        ],
        col_widths=[94, 152, 266],
        header_size=19.0, cell_size=17.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        col_code=[True, False, False],
    )
    add_text(
        s, 672, 514, 528, 34,
        "顺序：P3156 → P1090 → P5250 → P5266 → P1706",
        size=16.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 582, T.CONTENT_W, 66,
        "下一讲 · 第 13 讲《单调栈与单调队列》：用 `stack` / `deque` 把 `O(n^{2})` 压成 `O(n)`！",
        tone="mint", size=20,
    )
    _ftr(s, page_no)


def build():
    prs = new_deck()
    slide_01_cover(prs)
    content_fns = [
        slide_02_roadmap,
        slide_03_stl_overview,
        slide_04_half_open_range,
        slide_05_iterators,
        slide_06_vector_growth,
        slide_07_vector_api,
        slide_08_vector_adj,
        slide_09_stack_queue,
        slide_10_deque,
        slide_11_linear_compare,
        slide_12_pq_basics,
        slide_13_pq_struct,
        slide_14_p1090_intro,
        slide_15_p1090_trace,
        slide_16_p1090_code_1,
        slide_17_p1090_code_2,
        slide_18_set_basics,
        slide_19_multiset_erase,
        slide_20_p5250_intro,
        slide_21_p5250_trace,
        slide_22_p5250_code_1,
        slide_23_p5250_code_2,
        slide_24_p5250_code_3,
        slide_25_map_basics,
        slide_26_map_vs_umap,
        slide_27_p5266_intro,
        slide_28_p5266_code_1,
        slide_29_p5266_code_2,
        slide_30_p5266_code_3,
        slide_31_algo_unique,
        slide_32_algo_perm,
        slide_33_algo_nth,
        slide_34_decision_1,
        slide_35_decision_2,
        slide_36_pitfalls_1,
        slide_37_pitfalls_2,
        slide_38_summary,
    ]
    assert 1 + len(content_fns) == TOTAL, f"Expected {TOTAL} slides, got {1 + len(content_fns)}"
    for idx, fn in enumerate(content_fns, start=2):
        fn(prs, idx)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
