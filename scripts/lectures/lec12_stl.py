"""生成第 12 讲 PPTX：STL 常用容器与算法工具（CinnamoFan 天空浅蓝白主题，19 页）."""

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

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 12 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "12-STL常用容器与算法工具.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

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
    "            auto it = s.lower_bound(len);",
    "            auto best = it;",
    "            if (it == s.begin())",
    "                best = it;",
    "            else if (it == s.end())",
    "                best = prev(it);",
    "            else",
    "            {",
    "                auto pre = prev(it);",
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


def slide_01_cover(prs):
    s = add_blank_slide(prs)
    add_circle(s, 1140, 110, 260, fill="#E8F2FF", border=None)
    add_circle(s, 1080, 620, 220, fill="#FCEFF6", border=None)
    add_circle(s, 60, 660, 160, fill="#EFF6FF", border=None)
    add_rect(s, 0, 0, 960, 6, fill=T.PRIMARY, border=None)
    add_rect(s, 960, 0, 320, 6, fill="#F497BE", border=None)

    if os.path.exists(LOGO_PATH):
        s.shapes.add_picture(LOGO_PATH, T.px(68), T.px(88), width=T.px(92), height=T.px(92))
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 12 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "STL 常用容器\n与算法工具", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "C++ STL Containers & Algorithms", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "把 50 行手写数据结构浓缩成 **3 行标准库调用**！\n竞赛提速神器与容器选型决策表一网打尽。", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "vector / deque", tone="sky", size=14.5)
    add_chip(s, 238, 536, 168, 38, "priority_queue", tone="amber", size=14.5)
    add_chip(s, 420, 536, 136, 38, "set / map", tone="mint", size=14.5)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：STL 兵器库
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲 STL 兵器库预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    items = [
        ("vector", "动态数组 / 存图邻接表", "sky", 214),
        ("stack / queue / deque", "LIFO · FIFO · 双端进出", "violet", 272),
        ("priority_queue", "大/小根堆 · 动态最值", "amber", 330),
        ("set / map", "自动排序 · 键值映射", "mint", 388),
        ("lower_bound · unique · perm", "二分 · 离散化 · 全排列", "pink", 446),
    ]
    for name, desc, tone, ry in items:
        add_rect(s, 776, ry, 402, 46, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.3, radius=10)
        add_text(s, 790, ry, 214, 46, name, size=13.5, color=T.TONES[tone]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        add_text(s, 1000, ry, 166, 46, desc, size=13.5, color=T.TEXT_SUB, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

    add_chip(s, 782, 514, 390, 38, "配套：洛谷 P1090 · P5250 · P5266", tone="sky", size=14)


def slide_02_roadmap(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "学会 STL，你的代码量直接砍掉一半！")

    cards = [
        ("01", "序列与线性适配器", "掌握 `vector` 动态数组，以及\n`stack` / `queue` / `deque` 核心 API。", "sky", 64, 158),
        ("02", "堆与优先队列（P1090）", "看懂大根堆与小根堆模板写法，\nAC 经典贪心题《合并果子》。", "amber", 656, 158),
        ("03", "有序关联容器（P5250/5266）", "掌握 `set`（前驱/后继）与 `map`（键值），\nAC《木材仓库》与《学籍管理》。", "mint", 64, 348),
        ("04", "算法工具与选型决策表", "`lower_bound`、`unique`、`next_permutation`，\n遇到新题一眼选对最快容器！", "violet", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "所有容器与算法都包含在万能头 **`#include <bits/stdc++.h>`** 里，记住常用接口与复杂度就能直接起飞！", tone="sky", size=17.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_03_stl_overview(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "02 · STL 总览", "STL 三大支柱：容器、迭代器、算法")

    add_flow_node(s, 84, 184, 310, 120, "容器 (Containers)", "vector / set / map / queue", tone="sky", title_size=21, sub_size=15)
    add_arrow(s, 394, 244, 484, 244, color=T.PRIMARY, width_px=2.6)
    add_flow_node(s, 484, 184, 310, 120, "迭代器 (Iterators)", "像指针一样指向容器里的元素", tone="violet", title_size=21, sub_size=15)
    add_arrow(s, 794, 244, 884, 244, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_flow_node(s, 884, 184, 310, 120, "算法 (Algorithms)", "sort / lower_bound / unique", tone="mint", title_size=21, sub_size=15)

    add_card(s, 64, 344, 560, 266, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 370, 500, 28, "迭代器的 3 个最常用语法（C++17）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 414, 500, 178, [
        "`auto it = s.begin();`：用 `auto` 省掉超长类型名。",
        "`*it`：取出迭代器当前指向的元素值。",
        "`prev(it)` / `next(it)`：前一个 / 后一个位置。",
        "`for (auto x : v)`：最清爽的范围 `for` 遍历！",
    ], size=16.2, space_after=10)

    add_card(s, 656, 344, 560, 266, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 370, 500, 28, "记住：半开区间 **`[begin, end)`**！", size=19.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 686, 414, 500, 178, [
        "`v.begin()` 指向**第 1 个**元素。",
        "`v.end()` 指向**最后一个元素的下一格**（空位！）。",
        "所以判断“没找到”永远写：`it == s.end()`！",
        "千万别写 `*s.end()`，解引用末尾空位会直接崩溃！",
    ], size=16.2, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_04_vector(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "03 · vector 动态数组", "不知道开多大？就用会自动倍增扩容的 `vector`！")

    add_card(s, 64, 154, 1152, 134, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 168, 1096, 22, "底层原理：空间满时自动申请 **2 倍**新空间 → 尾插均摊 **`O(1)`**（随机下标访问 **`O(1)`**）", size=15.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 220, ["10", "20", "30", "40", "50", "空", "空", "空"],
        cell_w=96, cell_h=44, gap=10,
        indices=["0", "1", "2", "3", "4", "5", "6", "7"],
        tones=["sky", "sky", "sky", "sky", "mint", "slate", "slate", "slate"], size=17,
        center_in=(64, 1152),
    )

    add_code_box(
        s, 64, 314, 650,
        [
            "vector<int> a;                // 空数组",
            "vector<int> b(n + 1, 0);      // 长 n+1，全 0",
            "a.push_back(10);              // 尾插 O(1)",
            "a.pop_back();                 // 尾删 O(1)",
            "int sz = a.size();            // 当前长度",
            "a.clear();                    // 清空内容",
            "vector<int> g[Maxn + 5];      // 图论邻接表!",
            "sort(a.begin(), a.end());     // 整体排序",
        ],
        title="vector_basics.cpp", hl_lines=[2, 3, 7, 8],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 742, 314, 474, 286, tone="pink", radius=16)
    add_text(s, 770, 340, 418, 28, "`vector` 常见 3 个小坑", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 770, 384, 418, 198, [
        "`a.size()` 是**无符号整数**，写 `a.size() - 1` 在空时会下溢成超大数！建议先强转 `(int)a.size()`。",
        "不要频繁用 `insert/erase` 操作中间位置（`O(n)`）。",
        "下标从 **`0`** 开始；若想从 `1` 开始，初始化 `vector<int> a(n + 1)`。",
    ], size=15.8, bullet_color=T.TONES["pink"]["strong"], space_after=12)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_05_adapters(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "03 · 线性适配器", "一行搞定：`stack`、`queue`、`deque` 速查卡")

    cards = [
        (
            "stack<T>", "LIFO 后进先出", "violet",
            [
                "stack<int> st;",
                "st.push(x);",
                "st.pop();",
                "int t = st.top();",
                "st.empty();",
                "st.size();",
            ],
            "取值是 **`top()`**\n没有 `front()`！",
        ),
        (
            "queue<T>", "FIFO 先进先出", "mint",
            [
                "queue<int> q;",
                "q.push(x);",
                "q.pop();",
                "int f = q.front();",
                "int b = q.back();",
                "q.empty();",
            ],
            "队头 **`front()`**\n队尾 **`back()`**！",
        ),
        (
            "deque<T>", "双端队列（两头都能进出）", "sky",
            [
                "deque<int> dq;",
                "dq.push_front(x);",
                "dq.push_back(x);",
                "dq.pop_front();",
                "dq.pop_back();",
                "dq[i]; // 支持下标",
            ],
            "做**单调队列**和\n**0-1 BFS** 的神器！",
        ),
    ]
    for idx, (title, sub, tone, code_lines, note) in enumerate(cards):
        x = 64 + idx * 396
        add_card(s, x, 162, 360, 412, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, x + 22, 186, 316, 30, title, size=22, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
        add_chip(s, x + 56, 224, 248, 30, sub, tone=tone, size=13.8)
        add_code_box(
            s, x + 20, 270, 320, code_lines,
            title="api.cpp", size_px=14.0, line_h_px=24.0, head_h=24, pad_y=8, show_ln=False,
        )
        add_rect(s, x + 24, 484, 312, 70, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.2, radius=10)
        add_text(s, x + 32, 488, 296, 62, note, size=15, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    add_callout(s, 64, 598, 1152, 48, "提醒：以上所有进出操作复杂度都是 **`O(1)`**；但 `pop()` 没有返回值，必须先取 `top()/front()` 再 `pop()`！", tone="amber", size=16)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_06_priority_queue(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "04 · priority_queue 优先队列", "大/小根堆：随时 `O(log n)` 拿出最大或最小值！")

    add_card(s, 64, 158, 560, 286, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 92, 184, 504, 28, "默认：**大根堆**（最大值永远在堆顶）", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_code_box(
        s, 92, 224, 504,
        [
            "priority_queue<int> pq;",
            "pq.push(3); pq.push(9); pq.push(1);",
            "// 堆顶 pq.top() == 9 !",
            "pq.pop(); // 弹出 9，新堆顶变成 3",
        ],
        title="max_heap.cpp", hl_lines=[1, 3],
        size_px=14.0, line_h_px=25.0, head_h=26, pad_y=10, show_ln=False,
    )
    add_text(s, 92, 392, 504, 34, "入堆 / 出堆 **`O(log n)`** · 查堆顶 **`O(1)`**", size=15.5, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 656, 158, 560, 286, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 28, "常用：**小根堆**（最小值永远在堆顶）", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 224, 504,
        [
            "priority_queue<ll, vector<ll>,",
            "    greater<ll>> pq;",
            "pq.push(3); pq.push(9); pq.push(1);",
            "// 堆顶 pq.top() == 1 !",
        ],
        title="min_heap.cpp", hl_lines=[1, 2, 4],
        size_px=14.0, line_h_px=25.0, head_h=26, pad_y=10, show_ln=False,
    )
    add_text(s, 684, 392, 504, 34, "记住三个模板参数：`<类型, vector<类型>, greater<类型>>`", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 480, 1152, 134, "高频提醒：优先队列**没有 `front()`，只有 `top()`！**\n进阶写法：如果不想背长长的 `greater<ll>`，也可以往默认大根堆里放**负数** `-x`，取出时再 `-pq.top()`，照样当小根堆用！\n（而在结构体堆里如 Dijkstra 最短路，通常写 `bool operator < (const Node &o) const`。）", tone="sky", size=16.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_07_p1090_intro(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 转化", "洛谷 P1090：合并果子（贪心 + 小根堆经典）")

    add_card(s, 64, 158, 1152, 146, tone="white", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 96, 180, 1088, 28, "题意：有 `n` 堆果子（`n ≤ 10^4`, 每堆 `≤ 20000`），每次把两堆合并成一堆，消耗体力为两堆之和，求最小总消耗！", size=17, color=T.TEXT, bold=True)
    add_text(s, 96, 224, 1088, 56, "贪心核心：越早被合并的果子，在后面会被**重复算越多次**！\n所以每一步都应该挑当前**最小的两堆**先合并，合并出的新堆再放回去继续参与挑选！（这就是**哈夫曼树**思想！）", size=16.5, color=T.TEXT_SUB, line_spacing=1.5)

    # 样例可视化流程图
    add_card(s, 64, 336, 1152, 198, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 96, 356, 1088, 26, "官方样例：`n = 3`，果子堆 `{1, 2, 9}`", size=17.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_flow_node(s, 104, 404, 210, 92, "初始堆", "{1, 2, 9}", tone="white", title_size=17, sub_size=17)
    add_arrow(s, 314, 450, 384, 450, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 384, 404, 250, 92, "弹出 1 和 2", "耗费 +3 · 压回 3", tone="sky", title_size=17, sub_size=15)
    add_arrow(s, 634, 450, 704, 450, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 704, 404, 250, 92, "弹出 3 和 9", "耗费 +12 · 压回 12", tone="amber", title_size=17, sub_size=15)
    add_arrow(s, 954, 450, 1018, 450, color=T.TONES["mint"]["strong"], width_px=2.4)
    add_flow_node(s, 1018, 404, 158, 92, "最小总消耗", "3 + 12 = 15", tone="white", title_size=16, sub_size=17)

    add_callout(s, 64, 566, 1152, 66, "每次“拿两个最小的 + 放回一个新堆” → **小根堆 `priority_queue`** 简直是量身定制！", tone="sky", size=17.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_08_p1090_code(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 1 代码", "洛谷 P1090：合并果子 完整 C++17 代码")

    add_code_box(
        s, 64, 148, 668, P1090_CODE,
        title="p1090_merge_fruits.cpp", hl_lines=[10, 18, 20, 22, 24, 25],
        size_px=13.6, line_h_px=16.5, head_h=24, pad_y=6,
    )

    add_card(s, 756, 148, 460, 228, tone="amber", radius=16)
    add_text(s, 784, 174, 404, 28, "为什么循环条件是 `pq.size() > 1`？", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 784, 214, 404, 136, "每次循环需要弹出 **2 堆**合并成 1 堆。\n当只剩 1 堆时就已经全部合完！\n（如果 `n == 1`，循环 0 次，输出 `0` 正好正确。）", size=15.8, color=T.TEXT, line_spacing=1.5)

    add_card(s, 756, 398, 460, 224, tone="mint", radius=16)
    add_text(s, 784, 424, 404, 28, "复杂度 & 扩展思考", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 784, 466, 404, 134, [
        "一共合并 `n - 1` 次，每次堆操作 `O(log n)`。\n总时间 **`O(n log n)`**，轻松通过！",
        "虽然本题答案 `< 2^{31}`，但养成习惯开 **`ll`** 更稳\n（加强版 `n = 10^7` 可用双队列 `O(n)`！）。",
    ], size=15.2, bullet_color=T.TONES["mint"]["strong"], space_after=8)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_09_set(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "05 · set 与 multiset", "自动升序 + 自动去重：底层红黑树的有序集合")

    add_code_box(
        s, 64, 156, 650,
        [
            "set<int> s;",
            "s.insert(5); s.insert(2); s.insert(5);",
            "// 现在 s 里面是 {2, 5}（自动排序+去重!）",
            "s.count(2);               // 存在返回 1，否则 0",
            "auto it = s.lower_bound(3); // 第一个 >= 3",
            "s.erase(2);               // 按值删除 O(log n)",
            "s.erase(it);              // 按迭代器删除 O(1)均摊",
            "// multiset 允许重复，删单个千万用 erase(find(x))!",
        ],
        title="set_basics.cpp", hl_lines=[3, 5, 6, 8],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 742, 156, 474, 290, tone="mint", radius=16)
    add_text(s, 770, 182, 418, 28, "核心性能（全部 `O(log n)`）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 770, 224, 418, 200, [
        "**最小值**：`*s.begin()`",
        "**最大值**：`*prev(s.end())` 或 `*s.rbegin()`",
        "**成员二分**：务必用 **`s.lower_bound(x)`**！\n千万别用 `lower_bound(s.begin(), s.end(), x)`（会退化成 `O(n)`！）。",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_callout(s, 64, 480, 1152, 128, "**`set` vs `multiset` 头号杀手**：在 `multiset` 里执行 `ms.erase(x)` 会把**所有等于 `x` 的元素全删光**！\n只想删掉**其中一个**，必须写成：`auto it = ms.find(x); if (it != ms.end()) ms.erase(it);`！", tone="pink", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_10_p5250_intro(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 转化", "洛谷 P5250：木材仓库（`set` 找前驱后继经典）")

    add_card(s, 64, 156, 1152, 126, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 174, 1088, 26, "两个操作（`m ≤ 10^5`）：", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 96, 208, 1088, 60, "• **`1 len`（进货）**：放入一根长 `len` 的木材；若已存在则输出 `Already Exist`。\n• **`2 len`（出货）**：取出最接近 `len` 的木材（距离相等取**较短**的）并删除；若空则输出 `Empty`。", size=16.0, color=T.TEXT, line_spacing=1.5)

    # 数轴示意图
    add_card(s, 64, 310, 1152, 206, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 328, 1088, 26, "核心定位：用 `it = s.lower_bound(len)` 一次切出**最近的两个候选者**！", size=17.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    add_line(s, 180, 424, 1100, 424, color=T.PRIMARY, width_px=2.6)
    add_circle(s, 420, 424, 10, fill=T.TONES["mint"]["strong"], border=T.WHITE, border_w=2)
    add_circle(s, 640, 424, 8, fill=T.TONES["amber"]["strong"], border=T.WHITE, border_w=2)
    add_circle(s, 820, 424, 10, fill=T.TONES["violet"]["strong"], border=T.WHITE, border_w=2)

    add_text(s, 330, 380, 180, 26, "pre = prev(it)", size=14.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_text(s, 550, 380, 180, 26, "目标 len", size=15, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 720, 380, 200, 26, "it = lower_bound(len)", size=14, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)

    add_text(s, 310, 444, 220, 46, "左边最近（< len）\n距离 = len - *pre", size=14.2, color=T.TONES["mint"]["text"], align=PP_ALIGN.CENTER, line_spacing=1.35)
    add_text(s, 710, 444, 220, 46, "右边最近（>= len）\n距离 = *it - len", size=14.2, color=T.TONES["violet"]["text"], align=PP_ALIGN.CENTER, line_spacing=1.35)

    add_callout(s, 64, 546, 1152, 84, "比距离细节：若 `len - *pre <= *it - len`（含**相等 `<=`**），就选较短的 **`pre`**，否则选 **`it`**！\n边界特判：若 `it == s.begin()` 只能选 `it`；若 `it == s.end()` 只能选 `prev(it)`！", tone="amber", size=16.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_11_p5250_code(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "05 · 例题 2 代码", "洛谷 P5250：木材仓库 完整 C++17 代码")

    mid = 23
    add_code_box(
        s, 64, 146, 560, P5250_CODE[:mid],
        title="p5250_part1.cpp (1/2)", hl_lines=[9, 16, 17, 19],
        size_px=13.5, line_h_px=17.4, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 648, 146, 568, P5250_CODE[mid:],
        title="p5250_part2.cpp (2/2)", hl_lines=[5, 7, 9, 10, 14, 17, 18],
        size_px=13.5, line_h_px=17.4, head_h=24, pad_y=6, start_ln=mid + 1,
    )

    add_callout(s, 64, 598, 1152, 52, "样例输出：**`3`、`1`、`5`、`Empty`**  |  每次操作 **`O(log m)`** · 边界 `begin()` 和 `end()` 一个都别漏！", tone="mint", size=16.2)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_12_map(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "06 · map 与 unordered_map", "超级数组：连“字符串”和 `10^{18}` 都能直接当下标！")

    add_code_box(
        s, 64, 156, 650,
        [
            "map<string, int> mp;",
            "mp[\"Alice\"] = 95;          // 插入/修改 O(log n)",
            "if (mp.find(\"Bob\") == mp.end())",
            "    cout << \"Not found\";   // 安全查询，不误插!",
            "mp.erase(\"Alice\");         // 删除键",
            "int cnt = mp.size();       // 当前键的总个数",
            "for (auto [k, v] : mp)     // C++17 结构化绑定",
            "    cout << k << ' ' << v << '\\n';",
        ],
        title="map_basics.cpp", hl_lines=[2, 3, 7],
        size_px=14.0, line_h_px=24.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 742, 156, 474, 290, tone="pink", radius=16)
    add_text(s, 770, 182, 418, 28, "头号暗坑：`mp[k]` 查询会偷偷插入！", size=19, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 770, 224, 418, 200, [
        "如果 `\"Bob\"` 根本不在 `mp` 里，写 `if (mp[\"Bob\"] == 0)` 会自动新建一对 `(\"Bob\", 0)`！",
        "直接导致 **`mp.size()` 莫名变大、WA！**",
        "正确查法：先判 **`mp.find(k) == mp.end()`** 或 `mp.count(k) == 0`！",
    ], size=15.5, bullet_color=T.TONES["pink"]["strong"], space_after=10)

    add_table(
        s, 64, 480, 1152, 138,
        headers=["容器", "底层结构", "键是否有序", "查询复杂度", "什么时候选它？"],
        rows=[
            ["`map<K, V>`", "红黑树", "升序排列", "稳定 **`O(log n)`**", "最稳！不怕被卡哈希"],
            ["`unordered_map<K, V>`", "哈希表", "无序", "均摊 `O(1)`（最坏 `O(n)`）", "极卡常且无 hack 数据时"],
        ],
        col_widths=[240, 160, 160, 280, 312],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["mint", "amber"],
    )
    add_footer(s, page_no, TOTAL, LABEL)


def slide_13_p5266_intro(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 转化", "洛谷 P5266：学籍管理（`map<string, int>` 经典）")

    add_table(
        s, 64, 158, 1152, 238,
        headers=["操作编号", "输入格式", "要求行为", "输出结果"],
        rows=[
            ["`1`", "`1 name score`", "插入学生成绩；若已存在则修改", "`OK`"],
            ["`2`", "`2 name`", "查询成绩（**注意别误插！**）", "成绩 或 `Not found`"],
            ["`3`", "`3 name`", "删除该学生记录", "`Deleted successfully` 或 `Not found`"],
            ["`4`", "`4`", "汇总当前学生总人数", "`mp.size()`"],
        ],
        col_widths=[130, 250, 412, 360],
        header_size=15.5, cell_size=15,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "amber", None, "mint"],
    )

    add_card(s, 64, 428, 1152, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 452, 1088, 28, "追踪官方样例（`n = 5`）", size=19, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 96, 492, 1088, 114,
        headers=["`1 lxl 10`", "`2 lxl`", "`3 lxl`", "`2 lxl`", "`4`"],
        rows=[
            ["输出 **`OK`**", "输出 **`10`**", "输出 **`Deleted successfully`**", "输出 **`Not found`**", "输出 **`0`**"],
            ["size = 1", "存在", "size = 0", "未误插!", "size = 0"],
        ],
        col_widths=[217, 217, 220, 217, 217],
        header_size=14.8, cell_size=14.0,
        aligns=[PP_ALIGN.CENTER] * 5,
        row_tones=["white", "mint"],
    )
    add_footer(s, page_no, TOTAL, LABEL)


def slide_14_p5266_code(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 代码", "洛谷 P5266：学籍管理 完整 C++17 代码")

    mid = 24
    add_code_box(
        s, 64, 146, 560, P5266_CODE[:mid],
        title="p5266_part1.cpp (1/2)", hl_lines=[9, 19, 20],
        size_px=13.5, line_h_px=16.8, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 648, 146, 568, P5266_CODE[mid:],
        title="p5266_part2.cpp (2/2)", hl_lines=[2, 11, 15, 20],
        size_px=13.5, line_h_px=16.8, head_h=24, pad_y=6, start_ln=mid + 1,
    )

    add_callout(s, 64, 598, 1152, 52, "注意第 2、3 操作都用 **`mp.find(name) == mp.end()`** 判存在，绝不用 `mp[name] == 0`（成绩可能本来就是 0 分！）", tone="mint", size=16.0)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_15_algo_tools1(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "07 · 算法工具 1", "高频三板斧：`lower_bound`、`upper_bound`、`unique`")

    add_card(s, 64, 158, 560, 316, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 28, "有序数组二分查找（必须先排序！）", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 92, 224, 504,
        [
            "// 数组下标 1..n（已升序）",
            "int p = lower_bound(a + 1, a + n + 1, x) - a;",
            "// p = 第一个 >= x 的下标（找不到返回 n+1）",
            "int q = upper_bound(a + 1, a + n + 1, x) - a;",
            "// q = 第一个 > x 的下标",
            "// 数组中 x 出现的次数 = q - p !",
        ],
        title="binary_search_stl.cpp", hl_lines=[2, 4, 6],
        size_px=14.0, line_h_px=24.0, head_h=26, pad_y=10, show_ln=False,
    )

    add_card(s, 656, 158, 560, 316, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 28, "排序去重 + 离散化三行模板", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 684, 224, 504,
        [
            "sort(v.begin(), v.end());",
            "v.erase(unique(v.begin(), v.end()), v.end());",
            "// 之后查询原值 x 的排名（从 1 开始）:",
            "int id = lower_bound(v.begin(), v.end(), x)",
            "       - v.begin() + 1;",
        ],
        title="discretize.cpp", hl_lines=[1, 2, 4],
        size_px=14.0, line_h_px=26.5, head_h=26, pad_y=10, show_ln=False,
    )

    add_callout(s, 64, 506, 1152, 114, "为什么 `unique` 前**必须先 `sort`**？因为 `unique` 只会合并**相邻**的重复元素！\n并且它**不会真正缩短容器**，只是把不重复的挤到前面并返回新尾迭代器，必须配合 **`erase`** 才算彻底去重！", tone="amber", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_16_algo_tools2(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "07 · 算法工具 2", "`next_permutation` 全排列与常用 `<algorithm>` 速查")

    add_card(s, 64, 158, 560, 356, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 92, 184, 504, 28, "一键生成全部排列（暴搜小数据利器）", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_code_box(
        s, 92, 226, 504,
        [
            "int a[4] = {0, 1, 2, 3};",
            "sort(a + 1, a + 4); // 务必先排成最小!",
            "do",
            "{",
            "    for (int i = 1; i <= 3; i++)",
            "        cout << a[i] << ' ';",
            "    cout << '\\n';",
            "} while (next_permutation(a + 1, a + 4));",
        ],
        title="all_perm.cpp", hl_lines=[2, 8],
        size_px=14.0, line_h_px=23.5, head_h=26, pad_y=10, show_ln=False,
    )

    add_table(
        s, 656, 158, 560, 356,
        headers=["常用函数", "作用", "复杂度"],
        rows=[
            ["`reverse(l, r)`", "原地反转区间 `[l, r)`", "`O(n)`"],
            ["`*max_element(l, r)`", "区间最大值（`min` 同理）", "`O(n)`"],
            ["`swap(a, b)`", "交换两个变量", "`O(1)`"],
            ["`fill(l, r, val)`", "整段赋任意值（可赋 1）", "`O(n)`"],
            ["`nth_element(...)`", "把第 `k` 小放回第 `k` 位", "均摊 `O(n)`"],
        ],
        col_widths=[216, 234, 110],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
    )

    add_callout(s, 64, 546, 1152, 80, "避坑提示：全排列总数是 **`n!`**（`10! = 3.6 × 10^6`），`n > 10` 绝对不能暴力跑 `next_permutation`！\n还有用 **`do ... while`**，才能把最开始排好序的第一个排列 `1 2 3` 也输出出来！", tone="sky", size=16.5)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_17_decision_table(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "08 · 容器选型决策表", "做题别再犹豫！按需求 3 秒锁定最优 STL 容器")

    add_table(
        s, 64, 158, 1152, 404,
        headers=["题目需求", "首选 STL 容器", "核心操作", "时间复杂度", "一句避坑"],
        rows=[
            ["变长数组 / 存图邻接表", "`vector<T>`", "`push_back` / `[i]`", "均摊 `O(1)`", "避免中间频繁插删"],
            ["后进先出 / 括号 / 回退", "`stack<T>`", "`push` / `top` / `pop`", "`O(1)`", "取值是 `top`"],
            ["先进先出 / BFS 搜最短路", "`queue<T>`", "`push` / `front` / `pop`", "`O(1)`", "取值是 `front`"],
            ["两头都要进出 / 单调队列", "`deque<T>`", "`push_front` / `back`", "`O(1)`", "常数比手写略大"],
            ["动态取最大或最小值", "`priority_queue`", "`push` / `top` / `pop`", "`O(log n)`", "默认大根堆"],
            ["有序去重 / 前驱后继", "`set<T>`", "`insert` / `lower_bound`", "`O(log n)`", "用成员 `lower_bound`"],
            ["允许重复的有序集合", "`multiset<T>`", "`erase(find(x))`", "`O(log n)`", "别直接 `erase(x)`"],
            ["字符串 / 超大值域映射", "`map<K, V>`", "`find` / `[k]` / `erase`", "`O(log n)`", "查询别用 `mp[k]`"],
        ],
        col_widths=[252, 200, 240, 170, 290],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=[None, "violet", "mint", "sky", "amber", "mint", "pink", "sky"],
    )

    add_callout(s, 64, 586, 1152, 58, "先用**简单稳健**的容器保正确性（如 `map` / `set`），遇到卡常再用数组/哈希优化！", tone="mint", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def slide_18_pitfalls(prs, page_no):
    s = add_blank_slide(prs)
    add_header(s, "08 · 避坑清单", "使用 STL 最容易翻车的 6 个经典错误")

    pitfalls = [
        ("1", "`mp[k]` 查不存在的键", "会偷偷插入默认值 `0`，导致 `size()` 错误！查询必用 `find`。", "pink"),
        ("2", "`multiset.erase(x)` 全删光", "按值删会清空所有等于 `x` 的元素；单删用 `erase(ms.find(x))`。", "amber"),
        ("3", "`set` 用错全局 `lower_bound`", "`lower_bound(s.begin(), ...)` 会退化成 `O(n)` TLE！要用 `s.lower_bound(x)`。", "pink"),
        ("4", "`priority_queue` 记反大小根", "默认是大根堆（最大在顶）；小根堆需传 `greater<T>` 或存负数。", "amber"),
        ("5", "`unique` 前忘先 `sort`", "`unique` 只去相邻重复且不缩容，务必 `sort` + `erase(unique(...))`。", "violet"),
        ("6", "解引用 `end()` 或空容器 `top`", "使用 `*it` 前务必检查 `it != s.end()`；调用 `top()/pop()` 前判非空。", "sky"),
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
    add_header(s, "09 · 总结与课后必刷", "一页回顾第 12 讲 STL 全家桶 & 配套练习题单")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "STL 实战四条黄金习惯", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "永远记住左闭右开 **`[begin, end)`**，`end()` 不可解引用。",
        "拿容器存东西时，先想清楚：\n**有序？去重？还是要动态最值？**",
        "写 `map` / `set` 前默念两遍：查 `find`，`set` 调成员二分！",
        "掌握离散化三板斧（`sort` + `unique` + `lower_bound`），后面树状数组/线段树天天用！",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "第 12 讲课后必刷题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P1090", "合并果子", "小根堆 `priority_queue`"],
            ["P5250", "木材仓库", "`set` 前驱/后继二分"],
            ["P5266", "学籍管理", "`map<string, int>` 增删查"],
            ["P3156", "询问学号", "`vector` 动态数组入门"],
            ["P1706", "全排列问题", "`next_permutation`"],
        ],
        col_widths=[96, 190, 218],
        header_size=15.5, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "学完 STL，接下来就能畅快学习 **搜索、图论、树与 DP**！", size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "建议把 P1090、P5250、P5266 三题一口气 AC，你就彻底毕业 STL 常用工具啦！", tone="mint", size=17)
    add_footer(s, page_no, TOTAL, LABEL)


def build():
    prs = new_deck()
    slide_01_cover(prs)
    content_fns = [
        slide_02_roadmap,
        slide_03_stl_overview,
        slide_04_vector,
        slide_05_adapters,
        slide_06_priority_queue,
        slide_07_p1090_intro,
        slide_08_p1090_code,
        slide_09_set,
        slide_10_p5250_intro,
        slide_11_p5250_code,
        slide_12_map,
        slide_13_p5266_intro,
        slide_14_p5266_code,
        slide_15_algo_tools1,
        slide_16_algo_tools2,
        slide_17_decision_table,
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
