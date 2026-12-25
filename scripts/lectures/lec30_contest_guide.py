"""生成第 30 讲 PPTX：上机考试与竞赛实战指南（CinnamoFan 天空浅蓝白主题，19 页）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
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
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 30 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "30-上机考试与竞赛实战指南.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
GEN_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int main(int argc, char *argv[])",
    "{",
    "    unsigned int seed = (argc > 1) ? stoul(argv[1]) : 42u;",
    "    mt19937 rng(seed);",
    "    uniform_int_distribution<int> distN(1, 10);",
    "    uniform_int_distribution<int> distA(1, 20);",
    "    int n = distN(rng);",
    "    uniform_int_distribution<int> distS(1, n * 15);",
    "    int S = distS(rng);",
    "    cout << n << ' ' << S << '\\n';",
    "    for (int i = 1; i <= n; i++)",
    "        cout << distA(rng) << (i == n ? '\\n' : ' ');",
    "    return 0;",
    "}",
]

BRUTE_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, S;",
    "    cin >> n >> S;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int ans = n + 1;",
    "    for (int l = 1; l <= n; l++)",
    "    {",
    "        int sum = 0;",
    "        for (int r = l; r <= n; r++)",
    "        {",
    "            sum += a[r];",
    "            if (sum >= S)",
    "            {",
    "                ans = min(ans, r - l + 1);",
    "                break;",
    "            }",
            "        }",
            "    }",
            "    cout << (ans > n ? 0 : ans) << '\\n';",
            "    return 0;",
            "}",
]

SOL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    ll S;",
    "    cin >> n >> S;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int l = 1, ans = n + 1;",
    "    ll sum = 0;",
    "    for (int r = 1; r <= n; r++)",
    "    {",
    "        sum += a[r];",
    "        while (sum >= S)",
    "        {",
    "            ans = min(ans, r - l + 1);",
    "            sum -= a[l];",
    "            l++;",
    "        }",
    "    }",
    "    cout << (ans > n ? 0 : ans) << '\\n';",
    "    return 0;",
    "}",
]

MODEL1_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "typedef long long ll;",
    "int n, m;",
    "ll a[Maxn + 5];",
    "bool check(ll mid)",
    "{",
    "    int cnt = 1;",
    "    ll cur = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        if (cur + a[i] > mid)",
    "        {",
    "            cnt++;",
    "            cur = a[i];",
    "        }",
    "        else",
    "            cur += a[i];",
    "    }",
    "    return cnt <= m;",
    "}",
    "int main()",
    "{",
    "    cin >> n >> m;",
    "    ll l = 0, r = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cin >> a[i];",
    "        l = max(l, a[i]);",
    "        r += a[i];",
    "    }",
    "    ll best = r;",
    "    while (l <= r)",
    "    {",
    "        ll mid = l + (r - l) / 2;",
    "        if (check(mid))",
    "        {",
    "            best = mid;",
    "            r = mid - 1;",
    "        }",
    "        else",
    "            l = mid + 1;",
    "    }",
    "    cout << best << '\\n';",
    "    return 0;",
    "}",
]

MODEL2_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "struct Act",
    "{",
    "    ll l, r, w;",
    "};",
    "Act act[Maxn + 5];",
    "ll dp[Maxn + 5];",
    "bool cmp(const Act &x, const Act &y)",
    "{",
    "    if (x.r != y.r)",
    "        return x.r < y.r;",
    "    return x.l < y.l;",
    "}",
    "int lastOk(int i)",
    "{",
    "    int l = 1, r = i - 1, best = 0;",
    "    while (l <= r)",
    "    {",
    "        int mid = l + (r - l) / 2;",
    "        if (act[mid].r <= act[i].l)",
    "        {",
    "            best = mid;",
    "            l = mid + 1;",
    "        }",
    "        else",
    "            r = mid - 1;",
    "    }",
    "    return best;",
    "}",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> act[i].l >> act[i].r >> act[i].w;",
    "    sort(act + 1, act + n + 1, cmp);",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        int j = lastOk(i);",
    "        dp[i] = max(dp[i - 1], dp[j] + act[i].w);",
    "    }",
    "    cout << dp[n] << '\\n';",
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
    add_chip(s, 178, 118, 282, 34, "CinnamoFan · 第 30 讲（收官）", tone="sky", size=14.5)

    add_text(s, 72, 208, 660, 134, "上机考试与\n竞赛实战指南", size=50, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Contest Strategy, Stress Testing & Modeling", size=18.5, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 66, "串联全部 30 讲算法武器：把“会写模板”\n真正升级为“考场稳拿高分的解题战斗力”！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 162, 38, "30 讲知识总览", tone="sky", size=15)
    add_chip(s, 248, 536, 152, 38, "对拍与排坑", tone="mint", size=15)
    add_chip(s, 414, 536, 152, 38, "时间与建模", tone="violet", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：考场四步闭环
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "考场解题四步闭环", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    wf = [
        ("1. 审题看范围 `n`", "抓关键词 + 反推目标复杂度", "sky", 216),
        ("2. 选算法定模型", "查速查表 + 先写暴力保底", "violet", 296),
        ("3. 随机对拍排坑", "`gen + brute + sol` 自动找反例", "mint", 376),
        ("4. 终检稳交卷", "`freopen` · `-Wall` · 极端数据", "amber", 456),
    ]
    for title, sub, tone, wy in wf:
        add_rect(s, 782, wy, 390, 62, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["border"], border_w=1.3, radius=12)
        add_text(s, 800, wy + 8, 354, 24, title, size=15.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, 800, wy + 34, 354, 22, sub, size=14.2, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

    add_chip(s, 790, 530, 374, 34, "配套：完整对拍三件套 · 2 道建模示范", tone="pink", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "第 30 讲收官：把考场胜率拉满的 4 大维度")

    cards = [
        ("01", "30 讲全景地图与选型表", "一眼看清 6 大模块全部武器，\n拿到题先看 `n` 秒选复杂度与算法。", "sky", 64, 158),
        ("02", "十大高频排坑清单", "汇总赛场丢分最惨的 10 个低级 Bug：\n溢出、越界、清空、取模、`freopen`。", "pink", 656, 158),
        ("03", "暴力对拍调试流程", "手写 `gen + brute + sol` 完整 C++17 代码，\n配一键脚本自动揪出最小反例！", "mint", 64, 348),
        ("04", "时间分配与综合建模", "部分分保底节奏 + 两道近年典型考题风格\n完整审题、建模与 AC 代码示范。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=16.8, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "这不仅是一节收官课，更是一份考前 1 天可以反复翻阅的**《上机实战保命手册》**！", tone="sky", size=17.8)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_knowledge_map(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 30 讲知识总览图", "六大模块全景：从零基础 `Hello World` 到竞赛全栈武器")

    modules = [
        ("M1", "模块一 · 编程基石（1–5 讲）", "01 复杂度与模拟 · 02 字符串与进制\n03 位运算 · 04 枚举与高精度\n05 排序、自定义规则与离散化", "sky"),
        ("M2", "模块二 · 核心算法（6–10 讲）", "06 递推、递归与快速幂\n07 前缀和与差分 · 08 贪心算法\n09 二分答案 · 10 双指针与滑窗", "mint"),
        ("M3", "模块三 · 数据结构（11–16 讲）", "11 链表/栈/队列 · 12 STL 工具\n13 单调栈与单调队列 · 14 并查集\n15 倍增与 ST 表 · 16 树状数组/线段树", "violet"),
        ("M4", "模块四 · 搜索与图论（17–23 讲）", "17 DFS 剪枝 · 18 BFS 最短路\n19 二叉树与树算法 · 20 存图与二分图\n21 最短路/MST · 22 拓扑/连通 · 23 LCA", "amber"),
        ("M5", "模块五 · 动态规划（24–27 讲）", "24 线性 DP 与基础转移\n25 背包 DP 全家族\n26 区间 DP 与树形 DP · 27 状压/数位 DP", "pink"),
        ("M6", "模块六 · 数学与实战（28–30 讲）", "28 基础数论、GCD 与筛法\n29 exgcd、逆元、组合数与矩阵幂\n30 考场策略、对拍与综合建模", "slate"),
    ]
    for idx, (tag, title, body, tone) in enumerate(modules):
        col = idx % 3
        row = idx // 3
        x = 64 + col * 392
        y = 158 + row * 226
        add_card(s, x, y, 368, 200, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 18, y + 18, 332, tag, title, tone=tone, r=16, num_size=13.5, title_size=16.5)
        add_text(s, x + 22, y + 66, 324, 114, body, size=14.6, color=T.TEXT_SUB, line_spacing=1.62)

    add_callout(s, 64, 608, 1152, 48, "复习秘诀：每道难题几乎都是 **2 ~ 3 个模块** 的拼装（如：排序 + 二分 + DP、前缀和 + 哈希、建图 + 最短路）！", tone="sky", size=16.2)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_n_to_algo(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 算法选型速查总表", "拿到题目第一眼：看 **`n` 的范围** → 反推复杂度 → 锁定候选算法！")

    add_table(
        s, 64, 152, 1152, 422,
        headers=["数据范围 `n`", "可接受复杂度", "典型算法与数据结构（1 秒时限 ≈ `10^8` 次运算）"],
        rows=[
            ["`n ≤ 10 ~ 12`", "`O(n!)`", "全排列枚举、暴搜回溯（`next_permutation` / DFS）"],
            ["`n ≤ 20 ~ 22`", "`O(2^n × n)`", "子集枚举、状压 DP、折半搜索 Meet in the Middle"],
            ["`n ≤ 300 ~ 500`", "`O(n^3)`", "Floyd 全源最短路、区间 DP、高斯消元 / 小矩阵"],
            ["`n ≤ 3000 ~ 5000`", "`O(n^2)`", "二重循环、基础二维 DP、杨辉三角、朴素枚举"],
            ["`n ≤ 10^5 ~ 2 × 10^5`", "`O(n log n)`", "排序、二分答案、堆/优先队列、并查集、树状数组/线段树、ST 表"],
            ["`n ≤ 10^6`", "`O(n)`", "双指针/滑动窗口、单调栈/队列、线性筛、前缀和、BFS/DFS、线性逆元"],
            ["`n ≤ 10^9 ~ 10^{18}`", "`O(log n)` / `O(√n)`", "快速幂、**矩阵快速幂**、二分答案、数论 `exgcd`、数位 DP"],
        ],
        col_widths=[240, 220, 692],
        header_size=15.8, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "amber", "violet", None, "sky", "mint", "sky"],
    )

    add_callout(s, 64, 594, 1152, 54, "黄金法则：先算**最坏运算量**再写代码！`10^5 × 10^5 = 10^{10}` 必 TLE，别抱着“万一跑得过”的侥幸心理！", tone="amber", size=16.5)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_pitfalls_1_5(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 考场十大高频排坑（1–5）", "90% 的“莫名其妙 WA / RE / TLE”，都藏在这 5 个坑里！")

    items = [
        ("1", "`int` 溢出，忘开 `long long`", "乘积、前缀和、答案总数可达 `10^{12} ~ 10^{18}` 时，数组、`sum`、`ans`、临时乘法 `1LL * a * b` **全要开 `ll`**！", "pink"),
        ("2", "数组开小 / 漏 `+ 5` 越界 RE", "题目说 `n ≤ 10^5`，务必写 `#define Maxn 100000` 并开 **`[Maxn + 5]`**；无向图边数组必须开 **`2 × Maxm`**！", "amber"),
        ("3", "多测（`T` 组数据）忘清空！", "上一组残留的 `cnt[]`、`head[]`、`dp[]` 直接污染下一组。用 **`for (int i = 1; i <= n; i++)`** 局部清空，少用全数组 `memset` 防 TLE。", "pink"),
        ("4", "读入慢 / 用 `endl` 导致 TLE", "输入输出超过 `10^5` 行时，务必加 **`ios::sync_with_stdio(false); cin.tie(0);`**，换行一律用 **`'\\n'`**！", "amber"),
        ("5", "取模漏加 `+ MOD` / 负模", "做减法或 `exgcd` 后可能出现负数，务必写 **`((x % MOD) + MOD) % MOD`**；连乘时每乘一次立刻 `% MOD`！", "violet"),
    ]
    for i, (num, title, desc, tone) in enumerate(items):
        y = 148 + i * 102
        add_card(s, 64, y, 1152, 86, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 86, y + 12, 1080, num, title, tone=tone, r=15, num_size=14, title_size=18.5)
        add_text(s, 130, y + 48, 1060, 30, desc, size=15.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_pitfalls_6_10(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 考场十大高频排坑（6–10）", "别让辛辛苦苦推出来的正解，死在最后 1 分钟的低级失误！")

    items = [
        ("6", "递归爆栈 / `while` 死循环", "`n = 10^5` 的链状树跑深搜可能爆栈；二分写错 `mid` 取整（`l = mid` 未上取整）会直接死循环 TLE！", "sky"),
        ("7", "浮点精度误差与 `==` 判等", "尽量用整数运算；实数二分直接固定跑 **100 次 `for`**，比较用 **`fabs(a - b) < 1e-9`**，别写 `a == b`！", "mint"),
        ("8", "贪心没找反例 / 漏特判 `n = 1`", "写完贪心立刻在草稿纸构造 `n = 1`、全相等、全负数、递减等极端小样例；拿不准就**上对拍**！", "amber"),
        ("9", "`freopen` 文件名或路径拼错", "CSP / NOIP 必须严格核对 **`题目英文名.in` / `.out`**（全小写），删掉测试用重定向或交卷前测一遍！", "pink"),
        ("10", "混用 `ios` 与 `scanf` / 留调试输出", "开了 `sync_with_stdio(false)` 就**绝不能**混用 `scanf/printf`！提交前逐行扫一遍删掉所有 `cerr` 或多余 `cout`！", "violet"),
    ]
    for i, (num, title, desc, tone) in enumerate(items):
        y = 148 + i * 102
        add_card(s, 64, y, 1152, 86, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, 86, y + 12, 1080, num, title, tone=tone, r=15, num_size=14, title_size=18.5)
        add_text(s, 130, y + 48, 1060, 30, desc, size=15.0, color=T.TEXT_SUB, valign=MSO_ANCHOR.MIDDLE)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_stress_flow(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 暴力对拍调试流程", "样例全过却 WA？用 `gen + brute + sol` 自动揪出反例！")

    add_card(s, 64, 158, 1152, 266, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])

    # 先画全部连接线与箭头，再画前景节点（Z-order 安全）
    add_arrow(s, 294, 290, 344, 290, color=T.PRIMARY, width_px=2.6)
    add_line(s, 498, 290, 540, 290, color=T.PRIMARY, width_px=2.6)
    add_line(s, 540, 224, 540, 356, color=T.PRIMARY, width_px=2.6)
    add_arrow(s, 540, 224, 582, 224, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_arrow(s, 540, 356, 582, 356, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_line(s, 814, 224, 856, 224, color=T.TONES["violet"]["strong"], width_px=2.6)
    add_line(s, 814, 356, 856, 356, color=T.TONES["mint"]["strong"], width_px=2.6)
    add_line(s, 856, 224, 856, 356, color=T.TONES["amber"]["strong"], width_px=2.6)
    add_arrow(s, 856, 290, 902, 290, color=T.TONES["amber"]["strong"], width_px=2.6)

    add_flow_node(s, 92, 240, 202, 100, "gen.cpp", "随机造**小数据**", tone="sky", title_size=18, sub_size=14.5)
    add_flow_node(s, 344, 250, 154, 80, "in.txt", "同一份输入", tone="slate", title_size=17, sub_size=14.2)
    add_flow_node(s, 582, 178, 232, 92, "brute.cpp", "慢但**绝对正确**的暴力", tone="violet", title_size=18, sub_size=14)
    add_flow_node(s, 582, 310, 232, 92, "sol.cpp", "你想检验的高效正解", tone="mint", title_size=18, sub_size=14)
    add_flow_node(s, 902, 236, 280, 108, "diff 逐字比对", "发现不同 → **立刻停机！**\n留存最小反例 `in.txt`", tone="amber", title_size=18, sub_size=14.0)

    add_card(s, 64, 456, 560, 166, tone="sky", radius=16)
    add_text(s, 94, 480, 500, 28, "什么时候最值得写对拍？", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 518, 500, 92, [
        "过了样例，但觉得某处边界 / 贪心心里发虚。",
        "T1 / T2 正解写完还剩充裕时间，**确保一分不丢！**",
    ], size=16.0, bullet_color=T.PRIMARY, space_after=8)

    add_card(s, 656, 456, 560, 166, tone="mint", radius=16)
    add_text(s, 686, 480, 500, 28, "对拍的核心秘密：先造**小数据**！", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 518, 500, 92, [
        "先把 `n` 设在 **`1 ~ 10`**、值域 `1 ~ 20`！",
        "小反例**一眼能手算**，30 秒锁定 Bug，比对着 `n = 10^5` 瞪眼强 100 倍！",
    ], size=16.0, bullet_color=T.TONES["mint"]["strong"], space_after=8)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_gen_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 对拍造数据示范", "随机造数据程序 `gen.cpp`：示范问题“和 ≥ S 的最短子数组”")

    add_code_box(
        s, 64, 152, 650, GEN_CODE,
        title="gen.cpp", hl_lines=[5, 6, 7, 8, 10],
        size_px=14.0, line_h_px=24.6, head_h=28, pad_y=12,
    )

    add_card(s, 744, 152, 472, 224, tone="violet", radius=16)
    add_text(s, 774, 178, 412, 28, "为什么用 `mt19937` 不用 `rand()`？", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 774, 220, 412, 134, [
        "Windows 下 `rand()` 最大值只有 `32767`，数据太局限！",
        "`mt19937` 周期极长、分布均匀，配合**均匀整数分布类**（第 7–8 行）开箱即用！",
    ], size=15.8, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 744, 398, 472, 224, tone="amber", radius=16)
    add_text(s, 774, 424, 412, 28, "为什么种子从命令行 `argv[1]` 传入？", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 774, 466, 412, 134, [
        "千万别用 `srand(time(0))`——1 秒内跑 50 组全是一模一样的数据！",
        "脚本传循环变量 `$i` 当种子，**100% 不重复 + 可随时复现**！",
    ], size=15.5, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_brute_vs_sol(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 对拍双方代码示范", "暴力 `brute.cpp`（`O(n^2)`）vs 正解 `sol.cpp`（`O(n)`）")

    add_code_box(
        s, 64, 144, 566, BRUTE_CODE,
        title="brute.cpp (稳如磐石)", hl_lines=[12, 15, 18, 20, 21],
        size_px=13.5, line_h_px=15.2, head_h=24, pad_y=11,
    )
    add_code_box(
        s, 650, 144, 566, SOL_CODE,
        title="sol.cpp (高效正解)", hl_lines=[15, 18, 20, 21, 22],
        size_px=13.5, line_h_px=15.2, head_h=24, pad_y=11,
    )

    add_callout(s, 64, 608, 1152, 48, "注意一个小细节：`sol.cpp` 故意只写了最简洁的滑窗，如果忘了 `ll` 或把 `while` 写成 `if`，对拍 **10 组内必抓现行！**", tone="mint", size=16.2)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_stress_script(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 一键对拍脚本", "终端一行命令，1 秒自动跑完 1000 组随机数据！")

    add_code_box(
        s, 64, 158, 660,
        [
            "g++ -std=c++17 -O2 -Wall gen.cpp -o gen",
            "g++ -std=c++17 -O2 -Wall brute.cpp -o brute",
            "g++ -std=c++17 -O2 -Wall sol.cpp -o sol",
            "for i in $(seq 1 1000); do",
            "    ./gen $i > in.txt",
            "    ./brute < in.txt > ans.txt",
            "    ./sol < in.txt > out.txt",
            "    if ! diff -Z -q ans.txt out.txt; then",
            "        echo \"WA on case $i\"",
            "        cat in.txt",
            "        echo \"--- brute ---\" && cat ans.txt",
            "        echo \"--- sol ---\" && cat out.txt",
            "        break",
            "    fi",
            "done",
            "echo \"Done!\"",
        ],
        title="check.sh (macOS / Linux)", hl_lines=[5, 6, 7, 8, 9],
        size_px=14.0, line_h_px=23.2, head_h=28, pad_y=12, show_ln=True,
    )

    add_card(s, 754, 158, 462, 434, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 784, 184, 402, 28, "拿到 WA 反例后的 4 步排查法", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 784, 232, 402, 336, [
        "**先纸上手推**：拿 `in.txt` 算出正确答案，确认是 `sol` 错而不是 `brute` 写错了！",
        "**看边界与符号**：重点查 `n = 1`、无解、`==` 和 `<`。",
        "**修好后重拍 1000 组**：防改旧 Bug 引入新问题。",
        "**再测一组极限速度**：把 `gen` 里的 `n` 改成最大值跑 1 次，用 `time ./sol` 看是否 `< 1s`！",
    ], size=15.8, bullet_color=T.PRIMARY, space_after=14)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_time_alloc(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 考试时间分配黄金节奏", "以 3.5 ~ 4 小时 4 道题（CSP / NOIP）为例，绝不头铁死磕一题！")

    # 横向时间条可视化（先画底框再画分段）
    segs = [
        ("通读 + 模板", "15 min", 130, "slate"),
        ("T1 稳切", "35 min", 210, "mint"),
        ("T2 冲正解", "55 min", 260, "sky"),
        ("T3 / T4 部分分 + 冲高分", "80 min", 342, "violet"),
        ("终检 + 对拍", "25 min", 210, "amber"),
    ]
    cx = 64
    for title, dur, w, tone in segs:
        add_rect(s, cx, 180, w - 6, 86, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=12)
        add_text(s, cx + 6, 194, w - 18, 30, title, size=15.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, cx + 6, 228, w - 18, 26, dur, size=14.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
        cx += w

    add_card(s, 64, 308, 368, 272, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 90, 334, 316, 28, "开场 15 分钟做什么？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 90, 376, 316, 180, [
        "**4 题全部通读一遍**，标记数据范围。",
        "建好 4 个目录 + `freopen` 骨架。",
        "把**暴力分最好拿**的题标出来！",
    ], size=15.8, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 456, 308, 368, 272, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 482, 334, 316, 28, "中间 3 小时止损原则", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 482, 376, 316, 180, [
        "卡某题思路超过 **25 min** 没进展？先写暴力拿部分分！",
        "切完 T1 / T2 顺手用 **5 分钟对拍**保底。",
        "时刻问自己：现在性价比最高的分数在哪？",
    ], size=15.8, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 848, 308, 368, 272, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 874, 334, 316, 28, "最后 25 分钟绝不写新题", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 874, 376, 316, 180, [
        "停手！逐题核对 `freopen` 与文件名。",
        "全部代码重新 **`-O2 -Wall`** 编译。",
        "测样例 + 极端小数据，保住已有 100%！",
    ], size=15.8, bullet_color=T.TONES["amber"]["strong"], space_after=12)

    add_callout(s, 64, 600, 1152, 52, "比赛得分逻辑：**100 + 100 + 50 + 30 = 280** 远胜于 **100 + 0（卡死）+ 0 + 0**！", tone="amber", size=17)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_partial_score(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 部分分（稳拿分）策略总表", "不会正解没关系！看懂测试点特殊性质，稳拿 30% ~ 60%！")

    add_table(
        s, 64, 158, 1152, 360,
        headers=["测试点常见特殊性质", "立刻触发的保底写法", "典型拿分比例"],
        rows=[
            ["`n ≤ 10 ~ 20`", "DFS 爆搜 / 二进制子集枚举 / `next_permutation`", "20 ~ 40 分"],
            ["图退化为**一条链**或菊花图", "把树/图问题当**普通一维数组**做（前缀和/DP/公式）", "15 ~ 25 分"],
            ["所有边权 / 价值**全部相等**", "BFS 替代 Dijkstra、直接贪心排序或数学公式", "10 ~ 20 分"],
            ["保证是 **DAG（有向无环图）**", "拓扑排序 + 简单线性 DP", "15 ~ 25 分"],
            ["`n ≤ 3000` 或询问 `Q ≤ 1000`", "二重循环暴力、直接每次重建答案", "30 ~ 50 分"],
            ["只求方案存在性 / 特殊边界", "先特判 `n = 1`、无解 `-1`、全 `0` 情况", "5 ~ 15 分"],
        ],
        col_widths=[360, 582, 210],
        header_size=16, cell_size=15.2,
        aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", "mint", "violet", "amber", None, "pink"],
    )

    add_callout(s, 64, 554, 1152, 82, "实战秘技：写好多个独立子任务时，用 `if (n <= 20) solveBrute(); else if (isChain) solveChain();` 拼接！\n**先拿稳部分分，心稳了反而更容易想出正解！**", tone="mint", size=17)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_model1_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 典型建模示范 1：《搬运货箱》", "近年 CSP-J / NOIP T2 高频风：关键词触发**二分答案 + 贪心 check**！")

    add_card(s, 64, 158, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 184, 504, 28, "题意（`n ≤ 10^5, 1 ≤ m ≤ n, a[i] ≤ 10^9`）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 228, 504, 198, [
        "一排 `n` 个货箱，第 `i` 个重量为 `a[i]`（正整数）。",
        "把它们按**原顺序**分成至多 **`m` 段连续货箱**。",
        "求：**最大一段货箱总重量的最小值**是多少？",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 290, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 684, 184, 504, 28, "三步审题拆解", size=19, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 684, 228, 504, 198, [
        "**信号词**：“最大值最小” → 立刻想到**二分答案 `mid`**！",
        "**单调性**：每段上限 `mid` 越大，所需段数越**少**（单调不增）！",
        "**贪心 `check(mid)`**：每段能多塞就多塞，装不下就新开一段，最后看段数 `≤ m`？",
    ], size=15.8, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 64, 480, 1152, 146, tone="mint", radius=16)
    add_text(s, 96, 500, 1088, 28, "二分区间边界 & 样例手推：`n = 5, m = 3, a = [1, 2, 3, 4, 5]`", size=18, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 96, 540, 1088, 66, "左边界 `l = max(a[i]) = 5`（再小连单个货箱都装不下！） · 右边界 `r = sum(a[i]) = 15`（全装一段，务必开 `ll`！）\n试 `mid = 6`：`[1, 2, 3]` (6) | `[4]` (4) | `[5]` (5) → **3 段 ≤ 3（可行！）**   |   试 `mid = 5`：需 4 段（不可行！）→ **答案 = `6`！**", size=15.5, color=T.TEXT, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.5)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_model1_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 建模示范 1 代码：《搬运货箱》", "二分答案 + 贪心 check 完整 C++17 代码")

    add_code_box(
        s, 64, 144, 566, MODEL1_CODE[:22],
        title="boxes_part1.cpp", hl_lines=[7, 13, 15, 21],
        size_px=13.5, line_h_px=18.2, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 650, 144, 566, MODEL1_CODE[22:],
        title="boxes_part2.cpp", hl_lines=[8, 9, 12, 14, 15, 17, 18],
        size_px=13.5, line_h_px=16.0, head_h=24, pad_y=6, start_ln=23,
    )

    add_callout(s, 64, 598, 1152, 54, "复杂度 **`O(n log S)`**（`S = sum a[i] ≤ 10^{14}`，约 47 次 `check`） | 关键防爆：`r`, `mid`, `best`, `cur` **全开 `ll`！**", tone="sky", size=16.2)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_model2_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 典型建模示范 2：《带权活动排班》", "近年 CSP-S / 蓝桥杯高频风：**排序 + 二分 + 线性 DP** 组合拳！")

    add_card(s, 64, 156, 560, 210, tone="white", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 92, 180, 504, 28, "题意（`n ≤ 2 × 10^5, 0 ≤ l < r ≤ 10^9`）", size=18.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 92, 222, 504, 132, [
        "`n` 个活动，第 `i` 个占用时间 **`[l_{i}, r_{i}]`**，收益 **`w_{i}`**。",
        "选出一组**互不重叠**的活动（允许 `r_{j} ≤ l_{i}` 端点相接）。",
        "求：能获得的**最大总收益**是多少？",
    ], size=15.8, bullet_color=T.TONES["violet"]["strong"], space_after=10)

    add_card(s, 656, 156, 560, 210, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 684, 180, 504, 28, "为什么贪心不行？→ 转 DP！", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 684, 222, 504, 132, [
        "加权后“早结束”不一定更优（可能错过高收益大活动）。",
        "按**右端点 `r` 升序排序**，设 `dp[i]` = 前 `i` 个最大收益。",
        "转移：`dp[i] = max(dp[i-1], dp[j] + w[i])`（`j` 为最后 `r_{j} ≤ l_{i}`）。",
    ], size=15.4, bullet_color=T.TONES["violet"]["strong"], space_after=8)

    # 下方时间轴手推图示（先画水平底线与刻度虚线，再画活动条！）
    add_card(s, 64, 392, 1152, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 412, 1088, 26, "样例时间轴手推（按右端点 `r` 排序后）：选 **`#1` + `#3` + `#4`** → 总收益 **`5 + 5 + 4 = 14`**！", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    ax0, step = 160, 108
    # 背景竖直虚线 + 主轴线
    for t in range(1, 9):
        tx = ax0 + (t - 1) * step
        add_line(s, tx, 456, tx, 584, color=T.LINE, width_px=1.2, dash=True)
        add_text(s, tx - 14, 588, 28, 20, str(t), size=13.5, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, latin_family=T.F_CODE)
    add_line(s, ax0 - 20, 584, ax0 + 7 * step + 40, 584, color=T.CARD_BORDER, width_px=2.0)

    bars = [
        ("#1  w=5", 1, 3, 458, "mint"),
        ("#2  w=6", 2, 5, 490, "slate"),
        ("#3  w=5", 4, 6, 522, "mint"),
        ("#4  w=4", 6, 8, 554, "mint"),
    ]
    for label, st, ed, by, tone in bars:
        bx = ax0 + (st - 1) * step
        bw = (ed - st) * step
        add_rect(s, bx, by, bw, 24, fill=T.TONES[tone]["fill"], border=T.TONES[tone]["strong"], border_w=1.8, radius=6)
        add_text(s, bx + 4, by, bw - 8, 24, label, size=13.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_model2_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 建模示范 2 代码：《带权活动排班》", "排序 + 二分 `lastOk` + 线性 DP 完整 C++17 代码")

    add_code_box(
        s, 64, 144, 566, MODEL2_CODE[:25],
        title="weighted_interval_part1.cpp", hl_lines=[11, 17, 19, 23],
        size_px=13.5, line_h_px=16.6, head_h=24, pad_y=6,
    )
    add_code_box(
        s, 650, 144, 566, MODEL2_CODE[25:],
        title="weighted_interval_part2.cpp", hl_lines=[14, 17, 18],
        size_px=13.5, line_h_px=19.2, head_h=24, pad_y=6, start_ln=26,
    )

    add_callout(s, 64, 598, 1152, 54, "复杂度 **`O(n log n)`**（排序 + `n` 次二分） | 把 `dp[i-1]`（不选）与 `dp[j]+w[i]`（选）结合，无敌丝滑！", tone="violet", size=16.2)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_final_checklist(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 提交前 10 分钟终极核对清单", "像飞行员起飞前检查单一样，逐项打勾才交卷！")

    checks = [
        ("1", "目录与文件名一字不差", "对照考场 PDF 确认文件夹名、`.cpp` 名、`.in` / `.out` 名**全部小写无拼写错误**。", "sky"),
        ("2", "`freopen` 启用且成对", "交卷前确认 `freopen` **未注释**，并实际跑一遍真文件读写测试！", "pink"),
        ("3", "清空所有调试输出", "搜一遍 `cerr`、多余 `cout`、`printf(\"debug\")` 和测试打印语句，**零残留！**", "amber"),
        ("4", "`-O2 -Wall` 编译零警告", "检查是否有未初始化局部变量、非 `void` 函数漏 `return`、有符号/无符号对比。", "violet"),
        ("5", "测 3 组极端数据", "`n = 1`、全 0/相等、最大 `n`，确认**不爆内存不超时**！", "mint"),
        ("6", "`long long` 与数组 `+ 5`", "最后扫一眼全局变量大小与关键累加乘法，确认没有隐藏 `int` 溢出！", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(checks):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.4, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_mindset(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 赛场心态与卡题止损法则", "决定最终奖项的，往往不是会不会难题，而是“稳不稳”！")

    cards = [
        ("01", "T1 没思路？先去读后题", "不要陷入“第一题我都不会就完了”的恐慌，换道题往往思路瞬间通了！", "sky", 64, 160),
        ("02", "正解难写？先落袋暴力分", "花 10 分钟拿到 30~50 分心里就踏实了，而且暴力还能顺便拿来**对拍**！", "mint", 656, 160),
        ("03", "Debug 超 15 min？停手！", "盯着屏幕只会越看越盲。起身喝口水、在草稿纸重推公式、或直接写小数据对拍！", "amber", 64, 356),
        ("04", "赛后复盘胜过盲目刷百题", "每场考完补齐差一步的题 + 把这次踩的坑记进**自己的排坑本**，下次绝不二犯！", "violet", 656, 356),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 166, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 70, desc, size=16.5, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 560, 1152, 68, "稳住心态：**把你会的每一分 100% 拿到手**，你就已经赢过绝大多数考场选手了！", tone="pink", size=18)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_epilogue(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 全课程结语", "恭喜你通关全部 30 讲！从零基础到竞赛选手的下一步")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "你已经走完了这段超棒的旅程", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**入门筑基**：复杂度、模拟、位运算、排序、高精度。",
        "**思维跃迁**：递推、前缀和差分、贪心、二分、双指针。",
        "**数据结构**：栈/队列、STL、单调结构、并查集、线段树。",
        "**图论与 DP**：DFS/BFS、树论、最短路、背包/区间/状压。",
        "**数论与实战**：筛法、`exgcd`、逆元、矩阵幂、对拍！",
    ], size=16.0, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "结课后的进阶刷题路线图", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["阶段", "推荐平台与题单", "核心目标"],
        rows=[
            ["阶段 1", "洛谷官方入门/普及题单", "30 讲模板脱稿盲写"],
            ["阶段 2", "CSP-J / 蓝桥杯省赛真题", "限时模拟 + 对拍习惯"],
            ["阶段 3", "洛谷提高题单 / CSP-S", "攻克综合建模与 DP"],
            ["阶段 4", "AtCoder ABC / Codeforces", "高频实战提升思维速度"],
        ],
        col_widths=[96, 224, 184],
        header_size=15.5, cell_size=14.6,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "作者：Wu Youfan (Ryan1702) · **CinnamoFan**", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "算法之路没有终点，保持好奇、坚持手推与对拍——祝你在每一场竞赛中稳稳发挥、次次 AC！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_knowledge_map,
        slide_04_n_to_algo,
        slide_05_pitfalls_1_5,
        slide_06_pitfalls_6_10,
        slide_07_stress_flow,
        slide_08_gen_code,
        slide_09_brute_vs_sol,
        slide_10_stress_script,
        slide_11_time_alloc,
        slide_12_partial_score,
        slide_13_model1_intro,
        slide_14_model1_code,
        slide_15_model2_intro,
        slide_16_model2_code,
        slide_17_final_checklist,
        slide_18_mindset,
        slide_19_epilogue,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
