"""生成第 10 讲 PPTX：双指针与滑动窗口（CinnamoFan 天空浅蓝白主题，40 页大字投影版）."""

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

TOTAL = 40
LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 10 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "10-双指针与滑动窗口.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 完整 C++17 代码（用于幻灯片大字展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
TWO_SUM_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, target;",
    "    cin >> n >> target;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int l = 1, r = n;",
    "    while (l < r)",
    "    {",
    "        int sum = a[l] + a[r];",
    "        if (sum == target)",
    "        {",
    "            cout << l << ' ' << r << '\\n';",
    "            return 0;",
    "        }",
    "        if (sum < target)",
    "            l++;",
    "        else",
    "            r--;",
    "    }",
    "    cout << -1 << '\\n';",
    "    return 0;",
    "}",
]

P1094_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 30000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int w, n;",
    "    cin >> w >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    sort(a + 1, a + n + 1);",
    "    int l = 1, r = n, ans = 0;",
    "    while (l <= r)",
    "    {",
    "        if (l < r && a[l] + a[r] <= w)",
    "        {",
    "            l++;",
    "            r--;",
    "        }",
    "        else",
    "            r--;",
    "        ans++;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

LONGEST_SUB_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "int cnt[128];",
    "int main()",
    "{",
    "    string s;",
    "    cin >> s;",
    "    int l = 0, ans = 0;",
    "    for (int r = 0; r < (int)s.size(); r++)",
    "    {",
    "        int ch = s[r];",
    "        cnt[ch]++;",
    "        while (cnt[ch] > 1)",
    "        {",
    "            cnt[(int)s[l]]--;",
    "            l++;",
    "        }",
    "        ans = max(ans, r - l + 1);",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1638_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 1000000",
    "#define Maxm 2005",
    "using namespace std;",
    "int a[Maxn + 5], cnt[Maxm + 5];",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, m;",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int l = 1, have = 0;",
    "    int bestLen = n + 1, ansL = 1, ansR = n;",
    "    for (int r = 1; r <= n; r++)",
    "    {",
    "        if (cnt[a[r]] == 0)",
    "            have++;",
    "        cnt[a[r]]++;",
    "        while (have == m)",
    "        {",
    "            if (r - l + 1 < bestLen)",
    "            {",
    "                bestLen = r - l + 1;",
    "                ansL = l;",
    "                ansR = r;",
    "            }",
    "            cnt[a[l]]--;",
    "            if (cnt[a[l]] == 0)",
    "                have--;",
    "            l++;",
    "        }",
    "    }",
    "    cout << ansL << ' ' << ansR << '\\n';",
    "    return 0;",
    "}",
]

P1102_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 200000",
    "using namespace std;",
    "typedef long long ll;",
    "ll a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    ll c;",
    "    cin >> n >> c;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    sort(a + 1, a + n + 1);",
    "    int L = 1, R = 1;",
    "    ll ans = 0;",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        ll target = a[i] + c;",
    "        while (L <= n && a[L] < target)",
    "            L++;",
    "        while (R <= n && a[R] <= target)",
    "            R++;",
    "        ans += R - L;",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

DEDUP_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n;",
    "    cin >> n;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int slow = (n == 0 ? 0 : 1);",
    "    for (int fast = 2; fast <= n; fast++)",
    "        if (a[fast] != a[slow])",
    "            a[++slow] = a[fast];",
    "    cout << slow << '\\n';",
    "    return 0;",
    "}",
]

REMOVE_VAL_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000",
    "using namespace std;",
    "int a[Maxn + 5];",
    "int main()",
    "{",
    "    int n, val;",
    "    cin >> n >> val;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    int slow = 0;",
    "    for (int fast = 1; fast <= n; fast++)",
    "        if (a[fast] != val)",
    "            a[++slow] = a[fast];",
    "    cout << slow << '\\n';",
    "    return 0;",
    "}",
]


def _hdr(s, kicker: str, title: str):
    add_header(s, kicker, title, kicker_size=18, title_size=38)


def _ftr(s, page_no: int):
    add_footer(s, page_no, TOTAL, LABEL, size=15)


def _add_pitfall_card(
    s,
    x: float,
    y: float,
    w: float,
    h: float,
    num: str,
    title: str,
    tone: str,
    cause: str,
    bad_code: str,
    good_code: str,
    mantra: str,
):
    add_card(s, x, y, w, h, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
    add_badge_title_row(s, x + 24, y + 18, w - 44, num, title, tone=tone, r=19, num_size=17, title_size=23)

    inner_x = x + 24
    inner_w = w - 44
    bands = [
        (y + 72, 86, "slate", "触发原因", cause, False),
        (y + 168, 104, "pink", "错误写法", bad_code, True),
        (y + 282, 104, "mint", "正确写法", good_code, True),
        (y + 396, 74, "sky", "自检口诀", mantra, False),
    ]
    for by, bh, btone, label, body, is_code in bands:
        tn = T.TONES[btone]
        add_rect(s, inner_x, by, inner_w, bh, fill=tn["fill"], border=tn["border"], border_w=1.2, radius=10)
        add_chip(s, inner_x + 12, by + (bh - 30) / 2, 98, 30, label, tone=btone, size=16)
        txt_x = inner_x + 124
        txt_w = inner_w - 138
        if is_code:
            add_text(
                s, txt_x, by + 6, txt_w, bh - 12, body,
                size=17.5, color=tn["text"], bold=False,
                valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28, latin_family=T.F_CODE,
            )
        else:
            add_text(
                s, txt_x, by + 6, txt_w, bh - 12, body,
                size=18.5, color=tn["text"] if btone == "sky" else T.TEXT,
                bold=(btone == "sky"),
                valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28,
            )


def _split_code_right_cards(
    s,
    title1: str,
    tone1: str,
    items1: list,
    title2: str,
    tone2: str,
    items2: list,
    card_x: float = 776,
    card_w: float = 440,
):
    add_card(s, card_x, 150, card_w, 238, tone=tone1, radius=16, accent_top=T.TONES[tone1]["strong"])
    add_text(s, card_x + 24, 170, card_w - 48, 34, title1, size=23, color=T.TONES[tone1]["text"], bold=True)
    add_bullets(
        s, card_x + 24, 212, card_w - 48, 166, items1,
        size=19.0, bullet_color=T.TONES[tone1]["strong"], space_after=8, line_spacing=1.3,
    )

    add_card(s, card_x, 404, card_w, 238, tone=tone2, radius=16, accent_top=T.TONES[tone2]["strong"])
    add_text(s, card_x + 24, 424, card_w - 48, 34, title2, size=23, color=T.TONES[tone2]["text"], bold=True)
    add_bullets(
        s, card_x + 24, 466, card_w - 48, 166, items2,
        size=19.0, bullet_color=T.TONES[tone2]["strong"], space_after=8, line_spacing=1.3,
    )


# =====================================================================
# 第 1 页：封面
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
    add_chip(s, 178, 111, 276, 38, "CinnamoFan · 第 10 讲", tone="sky", size=17)

    add_text(s, 72, 200, 640, 144, "双指针与\n滑动窗口", size=54, color=T.TEXT, bold=True, line_spacing=1.2)
    add_text(s, 72, 368, 600, 36, "Two Pointers & Sliding Window", size=22, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 422, 116, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(
        s, 72, 448, 620, 74,
        "让两个下标只前进不回头，把 `O(n^2)` 暴力\n两重循环压成丝滑的均摊 `O(n)`！",
        size=21, color=T.TEXT_SUB, line_spacing=1.45,
    )

    add_chip(s, 72, 548, 138, 40, "相向夹逼", tone="sky", size=16.5)
    add_chip(s, 224, 548, 138, 40, "变长滑窗", tone="mint", size=16.5)
    add_chip(s, 376, 548, 138, 40, "相等段计数", tone="violet", size=16.5)
    add_chip(s, 528, 548, 138, 40, "快慢指针", tone="amber", size=16.5)

    add_text(s, 72, 640, 620, 32, "C++ 算法竞赛课程  ·  作者：Wu Youfan (Ryan1702)", size=16, color=T.TEXT_MUTED)

    add_card(s, 734, 130, 482, 468, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 764, 158, 422, 34, "本讲核心模型预览", size=23, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 764, 204, 422, 28, "右端 `r` 扩进来，左端 `l` 弹出去", size=18.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 276, ["2", "5", "3", "1", "3", "2", "4"],
        cell_w=50, cell_h=52, gap=8,
        indices=["", "l", "", "", "", "", "r"],
        tones=["slate", "mint", "sky", "sky", "sky", "sky", "mint"],
        size=21, index_size=17, center_in=(734, 482),
    )
    add_text(
        s, 764, 348, 422, 32,
        "总移动次数 `≤ 2n` → **均摊 `O(n)`！**",
        size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER,
    )

    add_rect(s, 768, 400, 414, 102, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(
        s, 784, 410, 382, 82,
        "最长合法：冲突时 `while` 收缩，循环外更新\n最短达标：满足时 `while` 内边更新边收缩",
        size=17.5, color=T.TONES["violet"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42,
    )

    add_chip(s, 768, 526, 414, 42, "P1094 · LC 3 · P1638 · P1102 全精讲", tone="amber", size=16.5)


# =====================================================================
# 第 2 页：学习地图
# =====================================================================
def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    _hdr(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "均摊 O(n) 势能分析", "看懂为什么 `for` 套 `while`\n两指针总步数永远不超过 `2n`。", "sky", 64, 158),
        ("02", "相向双指针与贪心", "有序两数之和 5 步夹逼推导，\n建模洛谷 P1094 纪念品分组。", "violet", 656, 158),
        ("03", "变长滑窗两大模板", "彻底区分最长合法（LC 3）与\n最短达标（P1638 逛画展）。", "mint", 64, 348),
        ("04", "相等段与快慢指针", "洛谷 P1102 A-B 数对防溢出，\n原地去重移除与负数反例识别。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 166, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 24, 508, num, title, tone=tone, r=19, num_size=17, title_size=24)
        add_text(s, x + 78, y + 78, 452, 70, desc, size=20.5, color=T.TEXT_SUB, line_spacing=1.42)

    add_callout(
        s, 64, 548, 1152, 82,
        "本讲是**模块二（第 6-10 讲 核心基础算法）**收官之战，学完就能进入数据结构与 STL！",
        tone="sky", size=21,
    )
    _ftr(s, 2)


# =====================================================================
# 第 3 页：为什么 for 套 while 是 O(n)
# =====================================================================
def slide_03_why_on(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 核心直觉", "为什么 `for` 套 `while` 却是均摊 `O(n)`？")

    add_card(s, 64, 158, 560, 304, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 186, 500, 36, "暴力两重循环：每次从头重扫", size=24, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(
        s, 94, 240, 500, 200,
        [
            "外层 `l` 每加 1，内层 `r` **重置回 `l`**。",
            "同一个区间会被反复扫描无数遍。",
            "最坏执行 `n(n+1)/2` 次 → **`O(n^2)`**。",
            "`n = 10^5` 时达 `5 × 10^9` 次，**必超时！**",
        ],
        size=20.5, bullet_color=T.TONES["pink"]["strong"], space_after=14, line_spacing=1.35,
    )

    add_card(s, 656, 158, 560, 304, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 186, 500, 36, "双指针：两下标永不回头！", size=24, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 686, 240, 500, 200,
        [
            "外层 `for` 让 `r` 从 `1` 走到 `n`：最多 **`n` 步**。",
            "内层 `while` 让 `l` 从 `1` 走到 `n`：最多 **`n` 步**。",
            "所有内层 `while` 执行次数**总和 ≤ `n`**。",
            "合计最多 **`2n` 步** → **均摊 `O(n)`！**",
        ],
        size=20.5, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.35,
    )

    add_callout(
        s, 64, 496, 1152, 134,
        "看穿本质：**决定复杂度的不是循环嵌套几层，而是每个指针总共能走几步！**\n如果某次 `while` 走了 `n` 步，后面几乎就走不动了 —— 就像两条只往右爬的毛毛虫。",
        tone="sky", size=20.5,
    )
    _ftr(s, 3)


# =====================================================================
# 第 4 页（新增）：双指针 L / R 只增不减步数进度条势能图
# =====================================================================
def slide_04_pointer_tracks(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 步数轨道图", "只增不减进度条：`R` 与 `L` 各最多走 `n` 步")

    n = 8
    track_x = 186
    track_w = 800
    step_px = track_w / n  # 100 px per step

    # ---------- 上轨道：右指针 R 从 0 单向推进到 8 ----------
    add_card(s, 64, 148, 1152, 152, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 162, 360, 30, "右指针 `R` 进度条（`for` 每轮 +1）", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_chip(s, 1008, 160, 184, 34, "共走 8 步 = n", tone="sky", size=16)

    # 轨道底槽
    r_bar_y = 222
    bar_h = 34
    add_rect(s, track_x, r_bar_y, track_w, bar_h, fill="#F1F5F9", border=T.CARD_BORDER, border_w=1.2, radius=9)
    # 实心进度条（0 -> 8）
    add_rect(s, track_x, r_bar_y, track_w, bar_h, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=1.8, radius=9)
    for k in range(1, n):
        lx = track_x + k * step_px
        add_line(s, lx, r_bar_y + 2, lx, r_bar_y + bar_h - 2, color=T.PRIMARY_LIGHT, width_px=1.2, dash=True)
    for k in range(n):
        cx = track_x + k * step_px
        add_text(
            s, cx, r_bar_y + 1, step_px, bar_h - 2, "+1",
            size=16, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    # 刻度数字 0..8
    for k in range(n + 1):
        lx = track_x + k * step_px
        add_text(
            s, lx - 16, r_bar_y + bar_h + 6, 32, 22, str(k),
            size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    # 方向箭头与起终点标注
    add_text(s, 92, r_bar_y + 3, 82, 28, "起点 0", size=16, color=T.TEXT_SUB, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, track_x + track_w + 14, r_bar_y + 3, 196, 28, "终点 n = 8 (停)", size=16, color=T.PRIMARY_DARK, bold=True, valign=MSO_ANCHOR.MIDDLE)
    add_arrow(s, track_x + 2, r_bar_y - 12, track_x + track_w - 2, r_bar_y - 12, color=T.PRIMARY, width_px=2.4)

    # ---------- 下轨道：左指针 L 分段单向推进（示例序列 [0,0,0,0,4,1,0,2]）----------
    add_card(s, 64, 314, 1152, 228, tone="white", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 92, 328, 520, 30, "左指针 `L` 进度条（`while` 按需向右连弹）", size=20.5, color=T.TONES["mint"]["text"], bold=True)
    add_chip(s, 1008, 326, 184, 34, "共走 7 步 ≤ n", tone="mint", size=16)

    # 上方单向说明胶囊（与标题留足 10 px 净空）
    add_chip(s, track_x + 16, 368, 368, 28, "前 4 轮（R=1~4）L 弹 0 次，攒下空间", tone="slate", size=16)

    l_bar_y = 420
    # 轨道底槽（总长 8）
    add_rect(s, track_x, l_bar_y, track_w, bar_h, fill="#F1F5F9", border=T.CARD_BORDER, border_w=1.2, radius=9)
    # 三段真实推进块：R=5 连弹 4 格(0->4)、R=6 弹 1 格(4->5)、R=8 弹 2 格(5->7)
    segs = [
        (0, 4, "pink", "R=5 连弹 4 格"),
        (4, 5, "mint", "R=6: 1"),
        (5, 7, "amber", "R=8 弹 2 格"),
    ]
    for s0, s1, st, slabel in segs:
        tn = T.TONES[st]
        sx = track_x + s0 * step_px
        sw = (s1 - s0) * step_px
        add_rect(s, sx, l_bar_y, sw, bar_h, fill=tn["fill"], border=tn["strong"], border_w=1.8, radius=8)
        add_text(
            s, sx + 2, l_bar_y + 1, sw - 4, bar_h - 2, slabel,
            size=16, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
        )
    # 未用完的剩余预算 [7, 8]
    rem_x = track_x + 7 * step_px
    add_text(
        s, rem_x, l_bar_y + 1, step_px, bar_h - 2, "剩 1",
        size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )
    # 刻度线与数字 0..8
    for k in range(n + 1):
        lx = track_x + k * step_px
        add_text(
            s, lx - 16, l_bar_y + bar_h + 5, 32, 22, str(k),
            size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    add_text(s, 92, l_bar_y + 3, 82, 28, "起点 0", size=16, color=T.TEXT_SUB, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    add_text(s, track_x + track_w + 14, l_bar_y + 3, 196, 28, "绝不越过 R 与 n", size=16, color=T.TONES["mint"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE)
    # 上方单向箭头（位于说明胶囊下方 12 px）
    add_arrow(s, track_x + 2, l_bar_y - 12, track_x + 7 * step_px, l_bar_y - 12, color=T.TONES["mint"]["strong"], width_px=2.4)

    # 下方总账说明条
    add_rect(s, 92, 490, 1096, 38, fill=T.SKY_TINT, border=T.TONES["sky"]["border"], border_w=1.2, radius=10)
    add_text(
        s, 110, 493, 1060, 32,
        "合算总移动步数：`R` 走 **8** 步 + `L` 走 **7** 步 = **15 步** ≤ `2n = 16`  →  每步 `O(1)` 时，总时间铁定 **`O(n)`**！",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    add_callout(
        s, 64, 558, 1152, 78,
        "两根轨道都**只允许从 `0` 向 `n` 单向推进**，绝不掉头！\n哪怕 `R=5` 那一轮 `while` 一口气连弹 4 次，也只是花掉轨道上的有限刻度。",
        tone="sky", size=20,
    )
    _ftr(s, 4)


# =====================================================================
# 第 5 页（新增）：条形预算图（某轮连弹 4 次，前几轮弹 0 次）
# =====================================================================
def slide_05_amortized_budget(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 摊还预算图", "某轮 `while` 连弹 4 次，为什么依然不超时？")

    # 左侧原生矢量柱状图卡片
    add_card(s, 64, 150, 692, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 90, 166, 440, 30, "每轮 `R` 触发的 `while` 弹出次数（`n = 8`）", size=20, color=T.TEXT, bold=True)
    add_chip(s, 540, 164, 196, 32, "总面积 = 7 ≤ 8", tone="mint", size=16)

    # 精确坐标系
    ax_x = 122
    ax_w = 594
    ax_top = 244
    ax_bot = 460
    y_max = 4
    y_unit = (ax_bot - ax_top) / y_max  # 54 px per unit

    # 水平网格线 + Y 轴刻度（先画底层）
    for v in range(y_max + 1):
        gy = ax_bot - v * y_unit
        is_base = (v == 0)
        add_line(
            s, ax_x, gy, ax_x + ax_w, gy,
            color=T.TEXT_SUB if is_base else T.LINE,
            width_px=2.0 if is_base else 1.2,
            dash=(not is_base and v != 1),
        )
        add_text(
            s, ax_x - 36, gy - 12, 28, 24, str(v),
            size=16, color=T.TEXT_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    # 均摊上限虚线 y = 1（胶囊放在左侧 R=1..4 空白带，绝不压柱与数字）
    avg_y = ax_bot - 1 * y_unit
    add_line(s, ax_x, avg_y, ax_x + ax_w, avg_y, color=T.TONES["mint"]["strong"], width_px=2.0, dash=True)
    add_chip(s, ax_x + 20, avg_y - 36, 194, 28, "均摊上限 1 次/轮", tone="mint", size=16)

    # Y 轴竖线
    add_line(s, ax_x, ax_top - 10, ax_x, ax_bot, color=T.TEXT_SUB, width_px=2.0)

    pops = [0, 0, 0, 0, 4, 1, 0, 2]
    bar_colors = ["slate", "slate", "slate", "slate", "pink", "mint", "slate", "amber"]
    slot_w = ax_w / 8.0  # 74.25 px
    bar_w = 46

    for idx, val in enumerate(pops):
        cx = ax_x + (idx + 0.5) * slot_w
        bx = cx - bar_w / 2.0
        tn = T.TONES[bar_colors[idx]]
        if val > 0:
            bh = val * y_unit
            by = ax_bot - bh
            add_rect(s, bx, by, bar_w, bh, fill=tn["fill"], border=tn["strong"], border_w=2.0, radius=7)
            add_text(
                s, bx - 6, by - 28, bar_w + 12, 24, str(val),
                size=17.5, color=tn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )
        else:
            # 零弹出用底线小胶囊标示，直观对比“攒预算”
            add_rect(s, bx, ax_bot - 8, bar_w, 8, fill=T.TONES["slate"]["border"], border=None, radius=4)
            add_text(
                s, bx - 6, ax_bot - 34, bar_w + 12, 24, "0",
                size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )
        add_text(
            s, cx - 28, ax_bot + 10, 56, 24, f"R={idx + 1}",
            size=16, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )

    # 标注“前 4 轮攒下预算 → 第 5 轮一次花光”
    add_rect(s, ax_x + 12, 268, 272, 62, fill=T.TONES["slate"]["fill"], border=T.TONES["slate"]["border"], border_w=1.2, radius=10)
    add_text(
        s, ax_x + 22, 274, 252, 50,
        "前 4 轮共弹 0 次\n攒下 **4 份可弹预算**",
        size=16.5, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.24,
    )
    add_arrow(s, ax_x + 286, 299, ax_x + 4 * slot_w + 12, 299, color=T.TONES["pink"]["strong"], width_px=2.2)

    # 图例底部小说明（严格单行无孤字）
    add_text(
        s, ax_x - 24, ax_bot + 44, ax_w + 48, 28,
        "虚线 `y = 1` 下方共 `8` 格预算，全部柱高总和 = `4 + 1 + 2 = 7` 格",
        size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 右侧双堆叠卡片
    add_card(s, 780, 150, 436, 190, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 806, 170, 384, 32, "为什么不会每轮都弹 4 次？", size=21.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 806, 212, 384, 118,
        [
            "能被弹出的，必须是已进窗的元素。",
            "每个元素**进窗 1 次、出窗最多 1 次**。",
            "弹完 4 个后窗空了，下轮无货可弹！",
        ],
        size=18.5, bullet_color=T.TONES["mint"]["strong"], space_after=8, line_spacing=1.28,
    )

    add_card(s, 780, 356, 436, 190, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 806, 376, 384, 32, "整趟流程步数账本（`n = 8`）", size=21.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 806, 416, 384, 114,
        headers=["指针", "累计步数", "上界"],
        rows=[
            ["右 `R`", "`8` 次", "`≤ n`"],
            ["左 `L`", "`4+1+2 = 7` 次", "`≤ n`"],
        ],
        col_widths=[100, 172, 112],
        header_size=16.5, cell_size=16.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["sky", "mint"],
    )

    add_callout(
        s, 64, 566, 1152, 72,
        "核心结论：单轮最坏可以是 `O(n)`，但把全部 `n` 轮打包相加，**总操作 `≤ 2n` = 均摊 `O(n)`！**",
        tone="amber", size=20.5,
    )
    _ftr(s, 5)


# =====================================================================
# 第 6 页：势能分析严格证明
# =====================================================================
def slide_04_potential(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 势能分析", "用“不回头势能”严格证明总时间 `O(n)`")

    add_card(s, 64, 156, 1152, 198, tone="white", radius=16, accent_top=T.PRIMARY)
    # 先画背景轴与箭头，再画前景节点
    add_line(s, 130, 258, 1150, 258, color=T.PRIMARY_LIGHT, width_px=3.0)
    add_arrow(s, 230, 224, 520, 224, color=T.TONES["mint"]["strong"], width_px=3.0)
    add_arrow(s, 640, 224, 1020, 224, color=T.PRIMARY, width_px=3.0)
    add_text(s, 240, 180, 280, 32, "`l` 只向右走（最多 `n` 次）", size=19, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 670, 180, 310, 32, "`r` 只向右走（最多 `n` 次）", size=19, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)

    for idx, label in enumerate(["1", "...", "l", "...", "r", "...", "n"]):
        cx = 160 + idx * 160
        is_ptr = label in ("l", "r")
        c_fill = T.TONES["mint"]["fill"] if label == "l" else (T.TONES["sky"]["fill"] if label == "r" else T.WHITE)
        c_brd = T.TONES["mint"]["strong"] if label == "l" else (T.PRIMARY if label == "r" else T.CARD_BORDER)
        add_circle(s, cx, 258, 26 if is_ptr else 20, fill=c_fill, border=c_brd, border_w=2.2 if is_ptr else 1.5)
        add_text(
            s, cx - 26, 234, 52, 48, label,
            size=20, color=T.TEXT if not is_ptr else (T.TONES["mint"]["text"] if label == "l" else T.PRIMARY_DARK),
            bold=is_ptr, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
        )
    add_text(
        s, 110, 300, 1060, 34,
        "每步要么 `r++`（距离终点近 1），要么 `l++`（距离终点近 1），永远不会出现 `l--` 或 `r--`",
        size=19, color=T.TEXT_SUB, align=PP_ALIGN.CENTER,
    )

    add_card(s, 64, 380, 560, 248, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 92, 404, 504, 34, "势能函数 `S = (n - l) + (n - r)`", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 92, 454, 504, 158,
        [
            "**初始值**：`l = 1, r = 1` → `S = 2n - 2`。",
            "**每轮动作**：`r++` 或 `l++` → `S` 严格减 1。",
            "**结束下界**：`l, r ≤ n` → `S ≥ 0`。",
        ],
        size=20, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.35,
    )

    add_card(s, 656, 380, 560, 248, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 684, 404, 504, 34, "结论与唯一前提", size=23, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(
        s, 684, 454, 504, 158,
        [
            "势能最多减 `2n` 次 → **均摊 `O(1)`/次**。",
            "前提：每次移指针耗时必须是 **`O(1)`**！",
            "反例：若窗口里用 `O(n)` 重新扫，就变 `O(n^2)`。",
        ],
        size=20, bullet_color=T.TONES["amber"]["strong"], space_after=14, line_spacing=1.35,
    )
    _ftr(s, 6)


# =====================================================================
# 第 5 页：四种双指针形态全景图
# =====================================================================
def slide_05_four_forms(prs):
    s = add_blank_slide(prs)
    _hdr(s, "02 · 家族全景", "四种双指针形态：一眼认出用哪一种")

    forms = [
        ("相向双指针", "l -> ... <- r", "sky", "从有序序列两头往中间夹逼。\n例题：两数之和、**P1094 纪念品分组**", "有序 / 对称", 64, 156),
        ("变长滑动窗口", "l -> ... r ->", "mint", "维护连续子区间 `[l, r]` 最长/最短。\n例题：**LC 3 无重复子串、P1638 逛画展**", "单调可增量", 656, 156),
        ("相等段双指针", "[L, R) 随 i 滑", "violet", "半开区间 `[L, R)` 框出全部等于 `target`。\n例题：**P1102 A-B 数对**", "升序后计数", 64, 360),
        ("快慢指针", "slow / fast ->", "amber", "同向不同速原地覆写合法元素。\n模板：**有序去重、移除指定元素 `val`**", "O(1) 额外空间", 656, 360),
    ]
    for title, arrow_txt, tone, desc, tag, x, y in forms:
        add_card(s, x, y, 560, 182, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_text(s, x + 28, y + 20, 260, 36, title, size=24, color=T.TEXT, bold=True)
        add_chip(s, x + 312, y + 20, 222, 34, arrow_txt, tone=tone, size=16.5)
        add_text(s, x + 28, y + 70, 504, 68, desc, size=19.5, color=T.TEXT_SUB, line_spacing=1.38)
        add_chip(s, x + 28, y + 138, 178, 30, tag, tone=tone, size=16)

    add_callout(
        s, 64, 566, 1152, 70,
        "下面按 **建模 → 手推 → 大字分栏代码** 逐一吃透全部四种形态！",
        tone="sky", size=20.5,
    )
    _ftr(s, 7)


# =====================================================================
# 第 6 页：相向双指针原理（有序两数之和）
# =====================================================================
def slide_06_two_sum_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 形态一：相向双指针", "有序两数之和：为什么能放心夹逼？")

    add_card(s, 64, 156, 1152, 166, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 174, 1092, 30, "升序数组 `a[1..6]`，寻找下标 `l < r` 使 `a[l] + a[r] == 10`", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 240, ["1", "3", "4", "6", "8", "11"],
        cell_w=104, cell_h=54, gap=16,
        indices=["l=1", "2", "3", "4", "5", "r=6"],
        tones=["sky", "white", "white", "white", "white", "pink"],
        size=23, index_size=17, center_in=(64, 1152),
    )

    add_card(s, 64, 348, 560, 198, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 94, 372, 500, 34, "若 `a[l] + a[r] > target` → 放心 `r--`", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(
        s, 94, 420, 500, 110,
        [
            "连当前**最小**的 `a[l]` 配 `a[r]` 都偏大。",
            "`a[l+1..r-1]` 只会更大 → **`a[r]` 彻底出局！**",
        ],
        size=20, bullet_color=T.TONES["pink"]["strong"], space_after=12,
    )

    add_card(s, 656, 348, 560, 198, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 686, 372, 500, 34, "若 `a[l] + a[r] < target` → 放心 `l++`", size=22.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 686, 420, 500, 110,
        [
            "连当前**最大**的 `a[r]` 都救不了 `a[l]`。",
            "`a[l+1..r-1]` 只会更小 → **`a[l]` 彻底出局！**",
        ],
        size=20, bullet_color=T.PRIMARY, space_after=12,
    )

    add_callout(
        s, 64, 570, 1152, 66,
        "核心不变量：所有还没被排除的合法解，**永远都落在 `[l, r]` 内部！**",
        tone="mint", size=20.5,
    )
    _ftr(s, 8)


# =====================================================================
# 第 7 页：有序两数之和 5 步手推
# =====================================================================
def slide_07_two_sum_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 两数之和手推", "手推 `target = 10`：5 步精准夹逼命中")

    add_array_strip(
        s, 0, 184, ["1", "3", "4", "6", "8", "11"],
        cell_w=104, cell_h=52, gap=16,
        indices=["1", "2", "l=3", "r=4", "5", "6"],
        tones=["slate", "slate", "mint", "mint", "slate", "slate"],
        size=22, index_size=17, center_in=(64, 1152),
    )

    add_table(
        s, 64, 260, 1152, 290,
        headers=["步骤", "`l`", "`r`", "`a[l] + a[r]`", "与 `10` 比较", "指针动作"],
        rows=[
            ["第 1 步", "1", "6", "`1 + 11 = 12`", "太大 (`12 > 10`)", "`r--` → `r = 5`"],
            ["第 2 步", "1", "5", "`1 + 8 = 9`", "太小 (`9 < 10`)", "`l++` → `l = 2`"],
            ["第 3 步", "2", "5", "`3 + 8 = 11`", "太大 (`11 > 10`)", "`r--` → `r = 4`"],
            ["第 4 步", "2", "4", "`3 + 6 = 9`", "太小 (`9 < 10`)", "`l++` → `l = 3`"],
            ["第 5 步", "3", "4", "`4 + 6 = 10`", "相等 (`10 == 10`)", "**命中！输出 `3 4`**"],
        ],
        col_widths=[132, 86, 86, 256, 264, 328],
        header_size=19.5, cell_size=19,
        aligns=[PP_ALIGN.CENTER] * 6,
        row_tones=[None, None, None, None, "mint"],
    )

    add_callout(
        s, 64, 574, 1152, 62,
        "每步至少排除 1 个下标；若一直走到 `l == r` 还没命中，就说明无解，输出 **`-1`**！",
        tone="sky", size=20,
    )
    _ftr(s, 9)


# =====================================================================
# 第 8 页：有序两数之和代码 (1/2)
# =====================================================================
def slide_08_two_sum_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 两数之和代码 (1/2)", "有序两数之和完整代码：读入与初始化")

    add_code_box(
        s, 64, 152, 700, TWO_SUM_CODE[:13],
        title="two_sum.cpp (1-13)", hl_lines=[11, 12],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _split_code_right_cards(
        s,
        "前提检查：必须有序",
        "sky",
        [
            "题面保证升序时，直接双指针。",
            "若**无序**，不能直接夹逼，必须先排序。",
            "需要原始下标时，用结构体记原位置。",
        ],
        "指针初值 `l = 1, r = n`",
        "mint",
        [
            "数组采用 `1`-based 存储，对齐题面。",
            "`l` 指最左最小值，`r` 指最右最大值。",
            "每轮检查至少剩余 2 个不同元素。",
        ],
    )
    _ftr(s, 10)


# =====================================================================
# 第 9 页：有序两数之和代码 (2/2)
# =====================================================================
def slide_09_two_sum_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 两数之和代码 (2/2)", "有序两数之和完整代码：夹逼主循环")

    add_code_box(
        s, 64, 152, 700, TWO_SUM_CODE[13:],
        title="two_sum.cpp (14-27)", hl_lines=[2, 7, 8, 9, 10],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    _split_code_right_cards(
        s,
        "为什么写 `l < r`？",
        "pink",
        [
            "要求选**两个不同位置**的数。",
            "若写成 `l <= r`，可能误配 `a[l]+a[l]`。",
            "当 `l == r` 循环结束，直接输出 `-1`。",
        ],
        "进阶：三数之和怎么办？",
        "violet",
        [
            "先 `sort` 排序，固定 `a[i]`。",
            "内层相向双指针找 `target - a[i]`。",
            "时间从 `O(n^3)` 骤降至 **`O(n^2)`**！",
        ],
    )
    _ftr(s, 11)


# =====================================================================
# 第 10 页：洛谷 P1094 纪念品分组建模
# =====================================================================
def slide_10_p1094_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · 洛谷 P1094 建模", "纪念品分组：贪心 + 相向双指针")

    add_card(s, 64, 156, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 180, 500, 34, "题意（`w ≤ 200, n ≤ 30000`）", size=23, color=T.TEXT, bold=True)
    add_bullets(
        s, 94, 228, 500, 174,
        [
            "给出 `n` 件纪念品的价格 `a[i]`。",
            "每组**最多放 2 件**，总价不能超过 **`w`**。",
            "问最少能分成多少组？",
        ],
        size=20.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.36,
    )

    add_card(s, 656, 156, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 180, 500, 34, "贪心核心：排序后配最轻与最重", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 686, 228, 500, 174,
        [
            "先 `sort` 升序，`l` 指最轻、`r` 指最重。",
            "若 `a[l]+a[r] <= w`：最轻陪最重走，最不亏！",
            "若 `a[l]+a[r] > w`：谁也配不上最重，`r` 独走。",
        ],
        size=20, bullet_color=T.TONES["mint"]["strong"], space_after=14, line_spacing=1.36,
    )

    add_card(s, 64, 444, 560, 184, tone="sky", radius=16)
    add_text(s, 94, 470, 500, 32, "分支 1：能凑成一对", size=22, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 94, 514, 500, 90,
        "`if (l < r && a[l] + a[r] <= w)`\n→ **`l++; r--; ans++;`**（组数 + 1，消耗 2 件）",
        size=19.5, color=T.TEXT, line_spacing=1.45,
    )

    add_card(s, 656, 444, 560, 184, tone="amber", radius=16)
    add_text(s, 686, 470, 500, 32, "分支 2：只能最重单飞", size=22, color=T.TONES["amber"]["text"], bold=True)
    add_text(
        s, 686, 514, 500, 90,
        "`else`\n→ **`r--; ans++;`**（最重独自占 1 组，消耗 1 件）",
        size=19.5, color=T.TEXT, line_spacing=1.45,
    )
    _ftr(s, 12)


# =====================================================================
# 第 11 页：洛谷 P1094 官方样例手推
# =====================================================================
def slide_11_p1094_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · P1094 手推", "官方样例 `w = 100`：一步步配出 6 组")

    add_array_strip(
        s, 0, 182, ["20", "20", "30", "50", "60", "70", "80", "90", "90"],
        cell_w=82, cell_h=48, gap=10,
        indices=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
        tones=["mint", "mint", "mint", "amber", "sky", "sky", "sky", "pink", "pink"],
        size=20, index_size=16, center_in=(64, 1152),
    )

    add_table(
        s, 64, 254, 1152, 290,
        headers=["轮次", "区间 `[l, r]`", "`a[l] + a[r]`", "能否 `≤ 100`", "分组方案与动作"],
        rows=[
            ["第 1 组", "`[1, 9]`", "`20 + 90 = 110`", "超重", "`90` 单独一组 → `r = 8`"],
            ["第 2 组", "`[1, 8]`", "`20 + 90 = 110`", "超重", "`90` 单独一组 → `r = 7`"],
            ["第 3 组", "`[1, 7]`", "`20 + 80 = 100`", "可以", "`(20, 80)` 一组 → `l=2, r=6`"],
            ["第 4 组", "`[2, 6]`", "`20 + 70 = 90`", "可以", "`(20, 70)` 一组 → `l=3, r=5`"],
            ["第 5 组", "`[3, 5]`", "`30 + 60 = 90`", "可以", "`(30, 60)` 一组 → `l=4, r=4`"],
        ],
        col_widths=[128, 176, 232, 168, 448],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=["pink", "pink", "mint", "mint", "mint"],
    )

    add_callout(
        s, 64, 568, 1152, 68,
        "第 6 组：只剩 **`l == r == 4`**（价格 `50`）单独成组 → `r = 3` 退出循环，总计 **`ans = 6`**！",
        tone="amber", size=20.5,
    )
    _ftr(s, 13)


# =====================================================================
# 第 12 页：P1094 代码 (1/2)
# =====================================================================
def slide_12_p1094_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · P1094 代码 (1/2)", "洛谷 P1094 完整代码：读入与排序")

    add_code_box(
        s, 64, 152, 700, P1094_CODE[:13],
        title="p1094_souvenir.cpp (1-13)", hl_lines=[11, 12, 13],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _split_code_right_cards(
        s,
        "注意读入顺序！",
        "amber",
        [
            "题面先给上限 `w`，再给件数 `n`！",
            "不要惯性写成 `cin >> n >> w;`。",
            "先 `sort(a + 1, a + n + 1)` 排升序。",
        ],
        "为何这里是 `l <= r`？",
        "sky",
        [
            "两数之和要选 2 个不同数，用 `l < r`。",
            "分组题**最后剩 1 件也要算 1 组**！",
            "漏写 `=` 会少算最后落单的纪念品。",
        ],
    )
    _ftr(s, 14)


# =====================================================================
# 第 13 页：P1094 代码 (2/2)
# =====================================================================
def slide_13_p1094_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "03 · P1094 代码 (2/2)", "洛谷 P1094 完整代码：配对计数主循环")

    add_code_box(
        s, 64, 152, 700, P1094_CODE[13:],
        title="p1094_souvenir.cpp (14-26)", hl_lines=[2, 4, 5, 8, 9],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    _split_code_right_cards(
        s,
        "为何加 `l < r &&`？",
        "mint",
        [
            "当只剩 `l == r` 时，不能当成两件配对。",
            "走 `else` 让 `r--`，`l > r` 干净退出。",
            "语义清晰，杜绝“一件变两件”错觉。",
        ],
        "复杂度与边界自测",
        "violet",
        [
            "排序 `O(n log n)` + 双指针 `O(n)`。",
            "边界 1：`n = 1` → 输出 `1`。",
            "边界 2：每件都 `> w/2` → 输出 `n`。",
        ],
    )
    _ftr(s, 15)


# =====================================================================
# 第 14 页：变长滑动窗口骨架
# =====================================================================
def slide_14_window_framework(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 形态二：滑动窗口", "变长滑动窗口：伸头缩尾 4 步骨架")

    add_code_box(
        s, 64, 156, 700,
        [
            "int l = 1;",
            "for (int r = 1; r <= n; r++)",
            "{",
            "    // 1. 拉入右端 a[r]，更新 cnt / sum",
            "    while (l <= r && 需要收缩窗口)",
            "    {",
            "        // 2. [最短题] 在这里更新答案",
            "        // 3. 弹出左端 a[l]，更新 cnt / sum",
            "        l++;",
            "    }",
            "    // 4. [最长题] 在这里更新答案",
            "}",
        ],
        title="window_template.cpp", hl_lines=[2, 5, 7, 9, 11],
        size_px=18.0, line_h_px=29.0, head_h=36, pad_y=12, title_size=16,
    )
    _split_code_right_cards(
        s,
        "毛毛虫运行法则",
        "mint",
        [
            "**伸头 (`r++`)**：每轮无条件吞进 `a[r]`。",
            "**维护状态**：增删单元素必须 `O(1)`。",
            "**缩尾 (`l++`)**：冲突或达标时吐出 `a[l]`。",
        ],
        "闭区间长度公式",
        "sky",
        [
            "窗口包含 `a[l], a[l+1], ..., a[r]`。",
            "元素个数永远是 **`r - l + 1`**！",
            "若 `l = r + 1`，表示空窗，长度 `0`。",
        ],
    )
    add_callout(
        s, 64, 580, 700, 62,
        "模板口诀：**先扩右端，再缩左端，长度闭区间必 `+ 1`！**",
        tone="sky", size=19,
    )
    _ftr(s, 16)


# =====================================================================
# 第 15 页：求最长 vs 求最短 对比
# =====================================================================
def slide_15_longest_vs_shortest(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 核心区分", "求最长 vs 求最短：更新位置截然不同！")

    add_card(s, 64, 156, 560, 386, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 182, 500, 34, "求【最长】合法窗口（LC 3）", size=23, color=T.PRIMARY_DARK, bold=True)
    add_code_box(
        s, 94, 232, 500,
        [
            "// 1. 吞进 a[r]",
            "while (窗口不合法)",
            "    吐出 a[l], l++;",
            "// 2. 出循环刚好合法",
            "ans = max(ans, r - l + 1);",
        ],
        title="longest.cpp", hl_lines=[2, 5],
        size_px=17.5, line_h_px=27.5, head_h=34, pad_y=12, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 94, 444, 500, 76,
        "**在 `while` 循环外面更新答案！**\n因为进循环时不合法，吐到退出才重新合法。",
        size=19.5, color=T.PRIMARY_DARK, bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_card(s, 656, 156, 560, 386, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 182, 500, 34, "求【最短】达标窗口（P1638）", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 232, 500,
        [
            "// 1. 吞进 a[r]",
            "while (窗口已经达标)",
            "{",
            "    ans = min(ans, r - l + 1);",
            "    吐出 a[l], l++;",
            "}",
        ],
        title="shortest.cpp", hl_lines=[2, 4],
        size_px=17.5, line_h_px=25.5, head_h=34, pad_y=10, show_ln=False, title_size=15.5,
    )
    add_text(
        s, 686, 444, 500, 76,
        "**在 `while` 循环里面更新答案！**\n趁着还没丢掉达标资格，能缩多短记多短。",
        size=19.5, color=T.TONES["mint"]["text"], bold=True,
        align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.38,
    )

    add_callout(
        s, 64, 568, 1152, 68,
        "万能口诀：**最长在“外”修合法，最短在“内”榨极致！** 写代码前先问自己求最长还是最短。",
        tone="amber", size=20.5,
    )
    _ftr(s, 17)


# =====================================================================
# 第 16 页：LC 3 手推追踪
# =====================================================================
def slide_16_lc3_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · 最长合法窗手推", "LC 3 无重复最长子串：追踪 `\"abcabcbb\"`")

    add_array_strip(
        s, 0, 182, ["a", "b", "c", "a", "b", "c", "b", "b"],
        cell_w=86, cell_h=48, gap=12,
        indices=["0", "1", "2", "3", "4", "5", "6", "7"],
        tones=["sky", "sky", "sky", "amber", "white", "white", "white", "white"],
        size=21, index_size=16, center_in=(64, 1152),
    )

    add_table(
        s, 64, 254, 1152, 290,
        headers=["`r`", "加入字符", "冲突 (`cnt > 1`)?", "收缩 `l` 动作", "当前合法窗", "`ans`"],
        rows=[
            ["0~2", "`a, b, c`", "否（各 1 次）", "不动 (`l = 0`)", "`\"abc\"` [0..2]", "**3**"],
            ["3", "`a`", "是 (`cnt['a']=2`)", "删 `'a'` → `l = 1`", "`\"bca\"` [1..3]", "3"],
            ["4", "`b`", "是 (`cnt['b']=2`)", "删 `'b'` → `l = 2`", "`\"cab\"` [2..4]", "3"],
            ["5", "`c`", "是 (`cnt['c']=2`)", "删 `'c'` → `l = 3`", "`\"abc\"` [3..5]", "3"],
            ["6", "`b`", "是 (`cnt['b']=2`)", "连删 `a, b` → `l = 5`", "`\"cb\"` [5..6]", "3"],
        ],
        col_widths=[96, 152, 256, 286, 252, 110],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=["mint", None, None, None, "amber"],
    )

    add_callout(
        s, 64, 568, 1152, 68,
        "看 `r = 6`：遇新 `'b'` 需用 **`while`** 连删 `'a'` 和旧 `'b'`！继续 `r = 7` 剩 `\"b\"`，最终 **`ans = 3`**。",
        tone="sky", size=20,
    )
    _ftr(s, 18)


# =====================================================================
# 第 17 页：LC 3 代码 (1/2)
# =====================================================================
def slide_17_lc3_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · LC 3 代码 (1/2)", "无重复最长子串完整代码：桶与读入")

    add_code_box(
        s, 64, 152, 700, LONGEST_SUB_CODE[:12],
        title="longest_sub.cpp (1-12)", hl_lines=[3, 8, 9, 11, 12],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _split_code_right_cards(
        s,
        "为何开 `int cnt[128]`？",
        "violet",
        [
            "标准 ASCII 编码范围是 `0 ~ 127`。",
            "直接拿字符当数组下标，**无需 `map`**。",
            "含中文则改用 `unordered_map`。",
        ],
        "0-based 下标注意什么？",
        "sky",
        [
            "`string s` 从下标 `0` 开始存。",
            "`l = 0`，外层 `r < (int)s.size()`。",
            "强转 `(int)` 消除有无符号警告。",
        ],
    )
    add_callout(
        s, 64, 576, 700, 66,
        "提示：全局数组 `cnt[128]` 在 `main()` 外定义，启动时自动全为 **`0`**。",
        tone="violet", size=19,
    )
    _ftr(s, 19)


# =====================================================================
# 第 18 页：LC 3 代码 (2/2)
# =====================================================================
def slide_18_lc3_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "04 · LC 3 代码 (2/2)", "无重复最长子串完整代码：收缩与更新")

    add_code_box(
        s, 64, 152, 688, LONGEST_SUB_CODE[12:],
        title="longest_sub.cpp (13-22)", hl_lines=[1, 3, 4, 6],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=13, title_size=16,
    )
    _split_code_right_cards(
        s,
        "必须用 `while` 而非 `if`！",
        "pink",
        [
            "重复的 `ch` 常在窗口中段，不在左端。",
            "只用 `if` 删 1 个，`cnt[ch]` 仍为 `2`。",
            "`while` 删到 **`cnt[ch] == 1`** 才停。",
        ],
        "三组自测样例与复杂度",
        "mint",
        [
            "`\"abcabcbb\"` → **`3`**（`\"abc\"`）",
            "`\"bbbbb\"` → **`1`**，`\"pwwkew\"` → **`3`**",
            "时间 **`O(n)`** · 空间 **`O(1)`**（固定 128）。",
        ],
    )
    add_callout(
        s, 64, 536, 688, 106,
        "本题是**【最长合法窗口】**模板：\n出 `while` 时窗口刚恢复无重复，立刻更新 **`max(ans, r - l + 1)`**！",
        tone="mint", size=19.5,
    )
    _ftr(s, 20)


# =====================================================================
# 第 19 页：P1638 逛画展建模
# =====================================================================
def slide_19_p1638_intro(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1638 逛画展建模", "洛谷 P1638：最短达标窗口经典")

    add_card(s, 64, 158, 560, 290, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 184, 500, 34, "题意（`n ≤ 10^6, m ≤ 2000`）", size=23, color=T.TEXT, bold=True)
    add_bullets(
        s, 94, 232, 500, 196,
        [
            "`n` 幅画排成一排，第 `i` 幅属大师 `a[i]`。",
            "找连续区间 `[ansL, ansR]`，含**全部 `m` 位大师**。",
            "求**最短**区间；一样短时选**左端点最小**。",
        ],
        size=20.5, bullet_color=T.PRIMARY, space_after=14, line_spacing=1.38,
    )

    add_card(s, 656, 158, 560, 290, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 184, 500, 34, "如何 `O(1)` 判断集齐 `m` 种？", size=23, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(
        s, 686, 232, 500, 196,
        [
            "桶 `cnt[x]` = 窗内大师 `x` 的画数。",
            "变量 **`have`** = 窗内**不同大师种数**。",
            "加入：`cnt[x]` 从 `0 → 1` 时 **`have++`**。",
            "弹出：`cnt[x]` 从 `1 → 0` 时 **`have--`**。",
        ],
        size=20, bullet_color=T.TONES["mint"]["strong"], space_after=11, line_spacing=1.32,
    )

    add_callout(
        s, 64, 488, 1152, 134,
        "建模完成：等价于求**最短**连续子区间，使 **`have == m`**！\n一样短时要求选左端点最小，只需把更新条件写成**严格 `<`**（`r - l + 1 < bestLen`）！",
        tone="sky", size=21,
    )
    _ftr(s, 21)


# =====================================================================
# 第 20 页：P1638 完整 10 步追踪 (1/2)：r = 1..5
# =====================================================================
def slide_20_p1638_trace1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1638 追踪 (1/2)", "10 步追踪官方样例（第 1-5 步）：右扩集画")

    add_array_strip(
        s, 0, 180, ["2", "5", "3", "1", "3", "2", "4", "1", "1", "5", "4", "3"],
        cell_w=68, cell_h=46, gap=8,
        indices=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],
        tones=["sky", "sky", "sky", "sky", "amber", "white", "white", "white", "white", "white", "white", "white"],
        size=20, index_size=16, center_in=(64, 1152),
    )

    add_table(
        s, 64, 248, 1152, 294,
        headers=["`r`", "新画 `a[r]`", "桶变化", "`have`", "窗口 `[l, r]`", "是否达标 (`m=5`)"],
        rows=[
            ["1", "2", "`cnt[2]: 0→1`", "1", "`[1, 1]`", "否（缺 1,3,4,5）"],
            ["2", "5", "`cnt[5]: 0→1`", "2", "`[1, 2]`", "否（缺 1,3,4）"],
            ["3", "3", "`cnt[3]: 0→1`", "3", "`[1, 3]`", "否（缺 1,4）"],
            ["4", "1", "`cnt[1]: 0→1`", "4", "`[1, 4]`", "否（缺 4）"],
            ["5", "3", "`cnt[3]: 1→2`", "4", "`[1, 5]`", "否（`3` 重复，仍缺 4）"],
        ],
        col_widths=[74, 128, 224, 102, 200, 424],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_tones=[None, None, None, None, "amber"],
    )

    add_callout(
        s, 64, 566, 1152, 68,
        "看第 5 步：画 `3` 第 2 次出现，`cnt[3]` 从 `1` 变 `2`，**`have` 保持 4 不增加**！",
        tone="sky", size=20,
    )
    _ftr(s, 22)


# =====================================================================
# 第 21 页：P1638 完整 10 步追踪 (2/2)：r = 6..10
# =====================================================================
def slide_21_p1638_trace2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1638 追踪 (2/2)", "10 步追踪官方样例（第 6-10 步）：收缩刷新")

    add_array_strip(
        s, 0, 180, ["2", "5", "3", "1", "3", "2", "4", "1", "1", "5", "4", "3"],
        cell_w=68, cell_h=46, gap=8,
        indices=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"],
        tones=["slate", "mint", "sky", "sky", "sky", "sky", "mint", "white", "white", "white", "white", "white"],
        size=20, index_size=16, center_in=(64, 1152),
    )

    add_table(
        s, 64, 248, 1152, 294,
        headers=["`r`", "画", "`have`", "收缩 `l` 过程（`while have == 5`）", "当前最优解"],
        rows=[
            ["6", "2", "4", "`cnt[2]: 1→2` 仍缺 4，不进 `while`", "无"],
            ["7", "4", "5", "记 `[1,7]`(7) → 吐 `a[1]=2` → 记 **`[2,7]`(6)** → 吐 5 停在 `l=3`", "**`[2, 7]` (6)**"],
            ["8", "1", "4", "`cnt[1]: 1→2` 仍缺 5，不进 `while`", "`[2, 7]` (6)"],
            ["9", "1", "4", "`cnt[1]: 2→3` 仍缺 5，不进 `while`", "`[2, 7]` (6)"],
            ["10", "5", "5", "吐 `3, 1` 得 `[5,10]`(6，不小于 6!) → 吐 3 停在 `l=6`", "**`[2, 7]` (6)**"],
        ],
        col_widths=[64, 62, 86, 738, 202],
        header_size=19.5, cell_size=18.2,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=[None, "mint", None, None, "amber"],
    )

    add_callout(
        s, 64, 566, 1152, 68,
        "第 10 步缩出等长 `[5, 10]`（长 6），因严格 **`<`** 稳保 **`[2, 7]`**！第 11-12 步仍无法更短。",
        tone="mint", size=20,
    )
    _ftr(s, 23)


# =====================================================================
# 第 22 页：P1638 代码 (1/3)
# =====================================================================
def slide_22_p1638_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1638 代码 (1/3)", "洛谷 P1638 完整代码：快读与数组读入")

    add_code_box(
        s, 64, 152, 700, P1638_CODE[:13],
        title="p1638.cpp (1-13)", hl_lines=[2, 3, 5, 8, 9],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _split_code_right_cards(
        s,
        "为何必须加加速读入？",
        "pink",
        [
            "`n` 高达 `10^6`，普通 `cin` 可能超时。",
            "`ios::sync_with_stdio(false);`",
            "关闭同步 + `cin.tie(0)` 提速显著。",
        ],
        "数组空间与全局开法",
        "sky",
        [
            "`a[Maxn + 5]` 存画作编号（4 MB）。",
            "`cnt[Maxm + 5]` 计频次（开到 2005）。",
            "全部放全局，自动清零为 `0`。",
        ],
    )
    _ftr(s, 24)


# =====================================================================
# 第 23 页：P1638 代码 (2/3)
# =====================================================================
def slide_23_p1638_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1638 代码 (2/3)", "洛谷 P1638 完整代码：扩窗与计数 `have`")

    add_code_box(
        s, 64, 152, 700, P1638_CODE[13:25],
        title="p1638.cpp (14-25)", hl_lines=[2, 5, 6, 7, 8],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=14, title_size=16,
    )
    _split_code_right_cards(
        s,
        "初值 `bestLen = n + 1`",
        "violet",
        [
            "最长合法区间不过 `n`，所以 `n + 1` 足够大。",
            "保证首次集齐 `m` 种画时必定触发更新。",
            "题面保证有解，无需额外判 `-1`。",
        ],
        "加元素顺序绝不能反！",
        "mint",
        [
            "**先判** `if (cnt[a[r]] == 0) have++;`",
            "**再加** `cnt[a[r]]++;`。",
            "顺序颠倒会导致 `have` 永远是 `0`！",
        ],
    )
    add_callout(
        s, 64, 576, 700, 66,
        "入窗口诀：**先判零加 `have`，再让桶频次 `cnt++`！**",
        tone="mint", size=19,
    )
    _ftr(s, 25)


# =====================================================================
# 第 24 页：P1638 代码 (3/3)
# =====================================================================
def slide_24_p1638_code3(prs):
    s = add_blank_slide(prs)
    _hdr(s, "05 · P1638 代码 (3/3)", "洛谷 P1638 完整代码：收缩与记录答案")

    add_code_box(
        s, 64, 152, 700, P1638_CODE[25:],
        title="p1638.cpp (26-37)", hl_lines=[4, 5, 6, 7, 10],
        size_px=18.5, line_h_px=29.0, head_h=36, pad_y=12, start_ln=26, title_size=16,
    )
    _split_code_right_cards(
        s,
        "弹元素顺序恰好相反！",
        "amber",
        [
            "**先减** `cnt[a[l]]--;`",
            "**再判** `if (cnt[a[l]] == 0) have--;`",
            "只有归零才代表彻底丢失该大师。",
        ],
        "最终输出与复杂度",
        "sky",
        [
            "严格 `<` 保证等长时保留更靠左的解。",
            "官方样例输出 **`2 7`**。",
            "总时间 **`O(n)`** · 空间 **`O(n + m)`**。",
        ],
    )
    add_callout(
        s, 64, 576, 700, 66,
        "出窗口诀：**先让桶频次 `cnt--`，再判归零减 `have`！**",
        tone="amber", size=19,
    )
    _ftr(s, 26)


# =====================================================================
# 第 25 页：相等段双指针原理
# =====================================================================
def slide_25_equal_seg_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · 形态三：相等段双指针", "用半开区间 `[L, R)` 框住全部相等元素")

    add_card(s, 64, 156, 1152, 178, tone="white", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 94, 172, 1092, 30, "排序后固定 `B = a[1] = 1`, `C = 2` → 目标 **`target = B + C = 3`**", size=20.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 244, ["1", "3", "3", "5", "5"],
        cell_w=126, cell_h=54, gap=18,
        indices=["i=1 (B)", "L=2 (≥3)", "3 (=3)", "R=4 (>3)", "5"],
        tones=["amber", "mint", "mint", "pink", "white"],
        size=23, index_size=17, center_in=(64, 1152),
    )

    add_card(s, 64, 358, 560, 184, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 382, 500, 32, "左界 `L`：第一个 `≥ target`", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 94, 426, 500, 96,
        "`while (L <= n && a[L] < target) L++;`\n跳过所有比 `target` 小的数，\n停在相等段**最左端**（或 `n + 1`）。",
        size=19, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 656, 358, 560, 184, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 686, 382, 500, 32, "右界 `R`：第一个 `> target`", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(
        s, 686, 426, 500, 96,
        "`while (R <= n && a[R] <= target) R++;`\n跨过全部等于 `target` 的数，\n等于 `target` 的个数正好是 **`R - L`**！",
        size=19, color=T.TEXT, line_spacing=1.42,
    )

    add_callout(
        s, 64, 566, 1152, 70,
        "因 `a[i]` 单调不减，`target = a[i] + C` 也单调不减 → **`L`、`R` 都不重置，滑窗仅 `O(n)`！**",
        tone="sky", size=20,
    )
    _ftr(s, 27)


# =====================================================================
# 第 26 页：洛谷 P1102 建模与手推
# =====================================================================
def slide_26_p1102_trace(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P1102 推导与手推", "洛谷 P1102：A - B 数对（`n ≤ 2 × 10^5`）")

    add_card(s, 64, 152, 1152, 82, tone="white", radius=14, accent_left=T.TONES["amber"]["strong"])
    add_text(
        s, 92, 162, 1096, 62,
        "题意：求满足 `A - B = C`（等价于 **`A = B + C`**）的数对总数；**同值不同位算不同对**。\n下面追踪 `n = 5, C = 2`，排序后数组 `a = [1, 3, 3, 5, 5]`：",
        size=19.5, color=T.TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35,
    )

    add_table(
        s, 64, 254, 1152, 266,
        headers=["`i`", "`B = a[i]`", "`target = B + 2`", "`L` (停处)", "`R` (停处)", "新增 `R - L`", "累计 `ans`"],
        rows=[
            ["1", "1", "3", "2 (`a[2]=3`)", "4 (`a[4]=5`)", "`4 - 2 = 2`", "2"],
            ["2", "3", "5", "4 (`a[4]=5`)", "6 (越界)", "`6 - 4 = 2`", "4"],
            ["3", "3", "5", "4 (不动!)", "6 (不动!)", "`6 - 4 = 2`", "**6**"],
            ["4~5", "5", "7", "6 (越界)", "6 (越界)", "`6 - 6 = 0`", "**6**"],
        ],
        col_widths=[90, 134, 200, 186, 186, 196, 160],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER] * 7,
        row_tones=[None, None, "mint", "slate"],
    )

    add_callout(
        s, 64, 546, 1152, 90,
        "**双防溢出警告**：`n = 2 × 10^5` 时，答案 `ans` 最多可达 `n^2 / 4 = 10^{10}`；\n且 `a[i] + c` 也可能超 `2.1 × 10^9` → **`a[]`、`c`、`target`、`ans` 全部开 `long long` (`ll`)！**",
        tone="pink", size=20,
    )
    _ftr(s, 28)


# =====================================================================
# 第 27 页：P1102 代码 (1/2)
# =====================================================================
def slide_27_p1102_code1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P1102 代码 (1/2)", "洛谷 P1102 完整代码：防溢出读入与排序")

    add_code_box(
        s, 64, 152, 700, P1102_CODE[:14],
        title="p1102_pairs.cpp (1-14)", hl_lines=[4, 5, 9, 13, 14],
        size_px=18.0, line_h_px=27.8, head_h=36, pad_y=12, start_ln=1, title_size=16,
    )
    _split_code_right_cards(
        s,
        "为什么全部开 `ll`？",
        "pink",
        [
            "数值达 `2^{31} - 1`，`a[i] + c` 会爆。",
            "全相同且 `C = 0` 时对数达 `4×10^{10}`。",
            "统一 `typedef long long ll;` 最稳妥。",
        ],
        "为什么 `L = 1, R = 1`？",
        "sky",
        [
            "当 `C = 0` 时，目标就是 `a[i]` 自己。",
            "如果 `C ≥ 1`，`L, R` 会自动滑到 `i` 右侧。",
            "写 `1` 起点同时兼容 `C = 0` 或 `C < 0`！",
        ],
    )
    _ftr(s, 29)


# =====================================================================
# 第 28 页：P1102 代码 (2/2)
# =====================================================================
def slide_28_p1102_code2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "06 · P1102 代码 (2/2)", "洛谷 P1102 完整代码：`[L, R)` 滑窗计数")

    add_code_box(
        s, 64, 152, 700, P1102_CODE[14:],
        title="p1102_pairs.cpp (15-27)", hl_lines=[4, 5, 6, 7, 8, 9],
        size_px=18.5, line_h_px=28.5, head_h=36, pad_y=12, start_ln=15, title_size=16,
    )
    _split_code_right_cards(
        s,
        "严防越界 & `<` vs `<=`",
        "amber",
        [
            "必须把 **`L <= n`** 写在 `&&` 左边！",
            "`L` 用 `<` 找首个 `≥ target`。",
            "`R` 用 `<=` 找首个 `> target`。",
        ],
        "三种解法与样例验证",
        "mint",
        [
            "本题：`sort` + 双指针（极快）。",
            "另解：`upper_bound - lower_bound`。",
            "样例 `4 1` / `1 1 2 3` → **`3`**。",
        ],
    )
    _ftr(s, 30)


# =====================================================================
# 第 29 页：快慢指针原理
# =====================================================================
def slide_29_fast_slow_idea(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 形态四：快慢指针", "原地修改数组：`slow` 守成果，`fast` 探路")

    add_card(s, 64, 154, 1152, 166, tone="white", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 94, 170, 1092, 28, "示例：移除 `val = 2`（绿格 = 已保留合法区 `[1..slow]`，黄格 = 待探路 `fast`）", size=19.5, color=T.TEXT, bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 236, ["3", "5", "2", "3", "2", "7"],
        cell_w=108, cell_h=52, gap=16,
        indices=["1", "slow=2", "3 (跳过)", "fast=4", "5", "6"],
        tones=["mint", "mint", "pink", "amber", "white", "white"],
        size=22, index_size=16, center_in=(64, 1152),
    )

    add_card(s, 64, 348, 560, 198, tone="violet", radius=16, accent_left=T.TONES["violet"]["strong"])
    add_text(s, 94, 372, 500, 32, "模板 1：有序数组原地去重", size=22.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(
        s, 94, 418, 500, 114,
        [
            "第 1 个元素必保留：`slow = 1`。",
            "发现 `a[fast] != a[slow]` 就写入 `a[++slow]`。",
            "去重后长度 = **`slow`**（`a[1..slow]`）。",
        ],
        size=19.5, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.32,
    )

    add_card(s, 656, 348, 560, 198, tone="amber", radius=16, accent_left=T.TONES["amber"]["strong"])
    add_text(s, 686, 372, 500, 32, "模板 2：原地移除指定元素 `val`", size=22.5, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(
        s, 686, 418, 500, 114,
        [
            "第 1 个也可能被删：`slow = 0`。",
            "发现 `a[fast] != val` 就写入 `a[++slow]`。",
            "剩余有效元素保持**原本相对顺序**。",
        ],
        size=19.5, bullet_color=T.TONES["amber"]["strong"], space_after=10, line_spacing=1.32,
    )

    add_callout(
        s, 64, 570, 1152, 66,
        "核心优势：不用新开第二个数组，**时间 `O(n)`、额外空间 `O(1)`** 原地完成！",
        tone="mint", size=20.5,
    )
    _ftr(s, 31)


# =====================================================================
# 第 30 页：快慢指针模板 1 完整代码（有序去重）
# =====================================================================
def slide_30_dedup_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 快慢指针模板 1", "有序数组原地去重：完整 C++17 代码")

    add_code_box(
        s, 64, 150, 688, DEDUP_CODE,
        title="dedup_inplace.cpp", hl_lines=[11, 12, 13, 14],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, start_ln=1, title_size=16,
    )
    _split_code_right_cards(
        s,
        "关键细节：空数组守卫",
        "sky",
        [
            "`n == 0` 时 `slow = 0`，防误输 `1`。",
            "`fast = 2` 起扫，避免重复比 `a[1]`。",
            "`++slow` **先加再写**，保留原 `a[slow]`。",
        ],
        "手推样例与输出结果",
        "violet",
        [
            "输入：`6` / `1 1 2 2 2 5`",
            "输出长度 **`3`**，前 3 项为 **`1 2 5`**。",
            "打印：`for i = 1..slow` 输出 `a[i]`。",
        ],
    )
    _ftr(s, 32)


# =====================================================================
# 第 31 页：快慢指针模板 2 完整代码（移除元素）
# =====================================================================
def slide_31_remove_val_code(prs):
    s = add_blank_slide(prs)
    _hdr(s, "07 · 快慢指针模板 2", "原地移除指定元素 `val`：完整 C++17 代码")

    add_code_box(
        s, 64, 150, 688, REMOVE_VAL_CODE,
        title="remove_val.cpp", hl_lines=[11, 12, 13, 14],
        size_px=17.5, line_h_px=26.5, head_h=34, pad_y=10, start_ln=1, title_size=16,
    )
    _split_code_right_cards(
        s,
        "与去重代码的唯一差异",
        "amber",
        [
            "`slow` 从 **`0`** 开始，`fast` 从 **`1`** 开始。",
            "条件改为 **`a[fast] != val`**。",
            "不要求数组有序，任意序列均适用！",
        ],
        "手推样例与边界检查",
        "mint",
        [
            "输入：`6 2` / `3 5 2 3 2 7`",
            "输出长度 **`4`**，前 4 项为 **`3 5 3 7`**。",
            "全为 `val` 时 `slow` 保持 `0`，安全！",
        ],
    )
    _ftr(s, 33)


# =====================================================================
# 第 32 页：失效反例（负数）
# =====================================================================
def slide_32_when_fails(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 失效反例", "双指针什么时候绝对不能用？—— 负数！")

    add_card(s, 64, 154, 1152, 178, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 170, 1092, 30, "反例：数组**含负数**，求连续子数组和等于 `K = 3` 的个数", size=20.5, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_array_strip(
        s, 0, 238, ["2", "4", "-3", "0", "3"],
        cell_w=126, cell_h=54, gap=20,
        indices=["1", "2", "3 (-3!)", "4", "5"],
        tones=["sky", "amber", "pink", "white", "mint"],
        size=23, index_size=17, center_in=(64, 1152),
    )

    add_card(s, 64, 358, 560, 192, tone="pink", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 94, 382, 500, 32, "为什么滑窗会漏解 WA？", size=22.5, color=T.TONES["pink"]["text"], bold=True)
    add_text(
        s, 94, 426, 500, 104,
        "窗口 `[1, 2]` 和为 `2 + 4 = 6 > 3`，\n若强行扔掉 `2`，就永远错过后面\n`[1, 3] = 2 + 4 + (-3) = 3` 这个合法解！",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )

    add_card(s, 656, 358, 560, 192, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 686, 382, 500, 32, "正确替代方案（联动第 7 + 12 讲）", size=22.5, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 686, 426, 500, 104,
        "先算前缀和 `s[i]`，\n再用 **`map` 哈希**统计有多少个 `j < i`\n满足 **`s[j] == s[i] - K`**，时间 `O(n log n)`。",
        size=19.5, color=T.TEXT, line_spacing=1.42,
    )

    add_callout(
        s, 64, 572, 1152, 64,
        "铁律：滑动窗口成立的前提是**“右扩必不减，左缩必不增”**，遇负数立刻切换前缀和！",
        tone="sky", size=20.5,
    )
    _ftr(s, 34)


# =====================================================================
# 第 35 页（新增）：全正数 vs 含负数 前缀和折线精确对比图
# =====================================================================
def slide_35_prefix_line_compare(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 前缀和折线对比", "全正数 vs 含负数：折线一眼看穿单调性")

    def _draw_prefix_chart(card_x: float, tone: str, title: str, subtitle: str, vals: list, seg_styles: list, dot_tones: list, note: str):
        # seg_styles: list of (color, label_or_None, label_pos) for i=0..4
        # dot_tones: list of tone keys for i=0..5
        add_card(s, card_x, 148, 560, 408, tone="white", radius=16, accent_top=T.TONES[tone]["strong"])
        add_text(s, card_x + 24, 162, 512, 30, title, size=21.5, color=T.TONES[tone]["text"], bold=True, align=PP_ALIGN.CENTER)
        add_text(s, card_x + 24, 194, 512, 24, subtitle, size=16.5, color=T.TEXT_SUB, align=PP_ALIGN.CENTER)

        plot_x = card_x + 62
        plot_w = 430
        step_x = plot_w / 5.0  # 86 px
        y_top = 248  # val = 10
        unit_px = 17.0  # val=-3 -> 469
        y_bot = y_top + 13 * unit_px  # 469

        def _px_pt(i: int, v: int):
            return plot_x + i * step_x, y_top + (10 - v) * unit_px

        # 第 1 层：网格线与 Y 刻度（共同坐标系：ticks -2..10 步长 2）
        for tv in [-2, 0, 2, 4, 6, 8, 10]:
            gy = y_top + (10 - tv) * unit_px
            is_zero = (tv == 0)
            add_line(
                s, plot_x, gy, plot_x + plot_w + 10, gy,
                color=T.TEXT_SUB if is_zero else T.LINE,
                width_px=1.9 if is_zero else 1.1,
                dash=(not is_zero),
            )
            add_text(
                s, card_x + 12, gy - 11, 36, 22, str(tv),
                size=16, color=T.TEXT_SUB if is_zero else T.TEXT_MUTED,
                bold=is_zero, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )
        add_line(s, plot_x, y_top - 8, plot_x, y_bot, color=T.TEXT_SUB, width_px=1.8)
        add_line(s, plot_x, y_bot, plot_x + plot_w + 10, y_bot, color=T.CARD_BORDER, width_px=1.2)

        # 第 2 层：折线与负下降胶囊标注
        pts = [_px_pt(i, vals[i]) for i in range(6)]
        for i in range(5):
            x1, y1 = pts[i]
            x2, y2 = pts[i + 1]
            col, lbl, pos = seg_styles[i]
            add_line(s, x1, y1, x2, y2, color=col, width_px=3.0)
            if lbl:
                mx = (x1 + x2) / 2.0
                my = (y1 + y2) / 2.0
                if pos == "mid":
                    cap_y = my - 12
                elif pos == "below":
                    cap_y = my + 12
                else:
                    cap_y = my - 32
                add_rect(s, mx - 23, cap_y, 46, 24, fill=T.WHITE, border=col, border_w=1.5, radius=12)
                add_text(
                    s, mx - 23, cap_y, 46, 24, lbl,
                    size=16, color=col, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
                )

        # 第 3 层：前景圆点与数值标签（避免压线）
        for i in range(6):
            cx, cy = pts[i]
            dt = dot_tones[i]
            dtn = T.TONES[dt]
            add_circle(s, cx, cy, 7.5, fill=T.WHITE, border=dtn["strong"], border_w=2.8)
            add_circle(s, cx, cy, 3.0, fill=dtn["strong"], border=None)
            # 数值标签位置按上下走势避让
            if vals[i] == -1:
                lx, ly, lw = cx - 24, cy + 10, 48
            elif i == 0:
                lx, ly, lw = cx + 6, cy + 8, 30
            elif tone == "mint" and i == 2:
                lx, ly, lw = cx - 20, cy + 11, 40
            elif tone == "mint" and i == 3:
                lx, ly, lw = cx - 32, cy - 31, 40
            else:
                lx, ly, lw = cx - 22, cy - 31, 44
            add_text(
                s, lx, ly, lw, 22, str(vals[i]),
                size=16, color=dtn["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )
            # X 轴下标
            add_text(
                s, cx - 18, y_bot + 6, 36, 22, f"i={i}",
                size=16, color=T.TEXT_MUTED, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, latin_family=T.F_CODE,
            )

        # 底部结论胶囊
        add_chip(s, card_x + 36, 506, 488, 36, note, tone=tone, size=16.5)

    # 左图：全正数 [2, 1, 3, 2, 1] -> 前缀和 [0, 2, 3, 6, 8, 9]
    mint_c = T.TONES["mint"]["strong"]
    _draw_prefix_chart(
        64, "mint",
        "全正数 `[2, 1, 3, 2, 1]`",
        "前缀和 `s = [0, 2, 3, 6, 8, 9]`（严格上升）",
        [0, 2, 3, 6, 8, 9],
        [(mint_c, None, "")] * 5,
        ["mint"] * 6,
        "每步 Δ > 0：左缩必减，右扩必增 √",
    )

    # 右图：含负数 [2, -3, 5, -1, 4] -> 前缀和 [0, 2, -1, 4, 3, 7]
    pink_c = T.TONES["pink"]["strong"]
    sky_c = T.PRIMARY
    _draw_prefix_chart(
        656, "pink",
        "含负数 `[2, -3, 5, -1, 4]`",
        "前缀和 `s = [0, 2, -1, 4, 3, 7]`（锯齿起伏）",
        [0, 2, -1, 4, 3, 7],
        [
            (sky_c, None, ""),
            (pink_c, "-3", "mid"),
            (sky_c, None, ""),
            (pink_c, "-1", "below"),
            (sky_c, None, ""),
        ],
        ["amber", "sky", "pink", "sky", "pink", "mint"],
        "粉段下降：扩右反而变小，单调崩塌！",
    )

    add_callout(
        s, 64, 572, 1152, 66,
        "同用纵轴 `-2..10` 对比：正数折线**只上不下**可预测；含负数出现**谷底 `s[2] = -1`**，滑窗立刻失效！",
        tone="sky", size=20,
    )
    _ftr(s, 35)


# =====================================================================
# 第 36 页（新增）：删左反而变大 & 后续解法预告
# =====================================================================
def slide_36_negative_breakdown(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 反直觉现象拆解", "为什么“删左变大 / 扩右变小”？该换什么？")

    # 左侧大图解卡：拆解 [1, 5] 总和 7 与子段 [3, 5] 总和 8
    add_card(s, 64, 150, 684, 404, tone="white", radius=16, accent_left=T.TONES["pink"]["strong"])
    add_text(s, 92, 168, 628, 32, "盯住同一数组：`[2, -3, 5, -1, 4]`", size=22.5, color=T.TEXT, bold=True)

    add_array_strip(
        s, 0, 238, ["2", "-3", "5", "-1", "4"],
        cell_w=104, cell_h=50, gap=14,
        indices=["a[1]", "a[2]", "a[3]", "a[4]", "a[5]"],
        tones=["pink", "pink", "mint", "mint", "mint"],
        size=22, index_size=16, center_in=(64, 684),
    )

    # 区间横条精确对齐：数组总宽 = 5*104 + 4*14 = 576, 起点 = 64 + (684-576)/2 = 118
    ax0 = 118
    cw, cg = 104, 14

    # 条 1：全区间 [1, 5] 总和 = 7
    w_all = 5 * cw + 4 * cg  # 576
    add_rect(s, ax0, 314, w_all, 44, fill=T.TONES["sky"]["fill"], border=T.PRIMARY, border_w=1.8, radius=10)
    add_text(
        s, ax0 + 12, 316, w_all - 24, 40,
        "完整区间 [1, 5]：`s[5] - s[0] = 7 - 0 = 7`",
        size=18.5, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE,
    )

    # 箭头提示：删掉左端 [1, 2]
    w_left = 2 * cw + cg  # 222
    x_right = ax0 + 2 * (cw + cg)  # 354
    w_right = 3 * cw + 2 * cg  # 340
    add_arrow(s, ax0 + w_left / 2, 362, ax0 + w_left / 2, 396, color=T.TONES["pink"]["strong"], width_px=2.4)
    add_arrow(s, x_right + w_right / 2, 362, x_right + w_right / 2, 396, color=T.TONES["mint"]["strong"], width_px=2.4)

    # 条 2a：删掉的左前缀 [1, 2] = -1
    add_rect(s, ax0, 400, w_left, 56, fill=T.TONES["pink"]["fill"], border=T.TONES["pink"]["strong"], border_w=1.8, radius=10)
    add_text(
        s, ax0 + 6, 404, w_left - 12, 48,
        "删左 [1, 2] = **-1**\n（负累赘！）",
        size=16, color=T.TONES["pink"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
    )

    # 条 2b：剩下的子段 [3, 5] = 8
    add_rect(s, x_right, 400, w_right, 56, fill=T.TONES["mint"]["fill"], border=T.TONES["mint"]["strong"], border_w=2.0, radius=10)
    add_text(
        s, x_right + 8, 404, w_right - 16, 48,
        "子段 [3, 5]：`7 - (-1) =` **8**\n（删左反而更大：`8 > 7`！）",
        size=16, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.18,
    )

    # 底部扩右变小摘要条
    add_rect(s, 92, 474, 628, 62, fill=T.TONES["amber"]["fill"], border=T.TONES["amber"]["border"], border_w=1.3, radius=10)
    add_text(
        s, 108, 480, 596, 50,
        "**扩右变小**也同时出现：`[1, 1] = 2` → 扩右到 `[1, 2] = -1`（骤降 `-3`）\n`[1, 3] = 4` → 扩右到 `[1, 4] = 3`（又降 `-1`），毫无规律可言！",
        size=17, color=T.TONES["amber"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28,
    )

    # 右侧双堆叠卡：错乱原因 + 后续解法预告
    add_card(s, 772, 150, 444, 194, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 798, 170, 392, 32, "双指针判断为何直接失灵？", size=21.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(
        s, 798, 212, 392, 122,
        [
            "求**和 ≥ 8**：看到 `[1, 5] = 7 < 8`，错以为没救，**漏掉 `[3, 5] = 8`**！",
            "求**和 ≤ 3**：`[1, 3] = 4 > 3`，缩左变 `2`，扩右到 `[1, 4]` 却又掉回 `3`。",
        ],
        size=18, bullet_color=T.TONES["pink"]["strong"], space_after=10, line_spacing=1.28,
    )

    add_card(s, 772, 360, 444, 194, tone="violet", radius=16, accent_top=T.TONES["violet"]["strong"])
    add_text(s, 798, 380, 392, 32, "后续解法预告（告别硬套）", size=21.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(
        s, 798, 422, 392, 122,
        [
            "**前缀和 + 哈希表**：求子段和等于 `K`，查 `s[j] == s[r] - K`（第 12 讲）。",
            "**前缀和 + 单调队列**：求限长最大子段和，维护历史最小 `s[j]`（`O(n)`）。",
        ],
        size=18, bullet_color=T.TONES["violet"]["strong"], space_after=10, line_spacing=1.28,
    )

    add_callout(
        s, 64, 572, 1152, 66,
        "做题先做“负数体检”：**含负数立刻停手别套滑窗** —— 等和用哈希，最值用单调队列！",
        tone="mint", size=20.5,
    )
    _ftr(s, 36)


# =====================================================================
# 第 37 页：四种形态速查 & 二分 vs 双指针
# =====================================================================
def slide_33_quick_ref(prs):
    s = add_blank_slide(prs)
    _hdr(s, "08 · 速查与选型", "四种形态速查表 & 二分 vs 双指针")

    add_table(
        s, 64, 156, 1152, 290,
        headers=["双指针形态", "指针走法与循环", "关键前提", "本讲代表题 / 模板"],
        rows=[
            ["相向夹逼", "`l = 1, r = n`，`l` 右 `r` 左", "有序或对称 / 贪心", "两数之和 · **P1094**"],
            ["变长滑窗", "`l, r` 同向右，`while` 收缩", "性质单调、`O(1)` 增删", "**LC 3** · **P1638**"],
            ["相等段计数", "`[L, R)` 随 `i` 同向右滑", "升序排好、目标单调", "**P1102 A-B 数对**"],
            ["快慢指针", "`slow` 写成果、`fast` 探路", "就地覆写保留相对序", "去重 · 移除元素"],
        ],
        col_widths=[180, 344, 286, 342],
        header_size=19.5, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", "violet", "amber"],
    )

    add_card(s, 64, 474, 560, 158, tone="mint", radius=16, accent_left=T.TONES["mint"]["strong"])
    add_text(s, 94, 496, 500, 32, "优先选双指针（更短更快 `O(n)`）", size=22, color=T.TONES["mint"]["text"], bold=True)
    add_text(
        s, 94, 538, 500, 74,
        "求**最长/最短连续区间**、有序两数和、相等段计数，且窗状态可 `O(1)` 增量维护。",
        size=19.5, color=T.TEXT, line_spacing=1.38,
    )

    add_card(s, 656, 474, 560, 158, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 686, 496, 500, 32, "果断选二分答案（第 9 讲利器）", size=22, color=T.PRIMARY_DARK, bold=True)
    add_text(
        s, 686, 538, 500, 74,
        "题目出现“**最大化最小值 / 最小化最大值**”，或单点 `check(mid)` 明显更容易写。",
        size=19.5, color=T.TEXT, line_spacing=1.38,
    )
    _ftr(s, 37)


# =====================================================================
# 第 34 页：结构化避坑卡 (1/2)
# =====================================================================
def slide_34_pitfalls1(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 结构化避坑卡 (1/2)", "高频 Bug 卡片：越界与更新位置")

    _add_pitfall_card(
        s, 64, 154, 560, 488, "1", "闭区间漏 `+ 1` & 漏判越界", "pink",
        "区间 `[l, r]` 计数写错，或 `while` 冲出数组边界导致 RE。",
        "len = r - l;\nwhile (a[L] < t && L <= n)",
        "len = r - l + 1;\nwhile (L <= n && a[L] < t)",
        "两端闭加 1，越界判定永远写左边！",
    )
    _add_pitfall_card(
        s, 656, 154, 560, 488, "2", "最长 / 最短更新位置放反", "amber",
        "把最短题答案写在循环外，或把最长题答案写在冲突循环内。",
        "while (have == m) l++;\nans = min(ans, r - l + 1);",
        "while (have == m)\n{ ans = min(...); l++; }",
        "最长在“外”修合法，最短在“内”榨极致！",
    )
    _ftr(s, 38)


# =====================================================================
# 第 35 页：结构化避坑卡 (2/2)
# =====================================================================
def slide_35_pitfalls2(prs):
    s = add_blank_slide(prs)
    _hdr(s, "09 · 结构化避坑卡 (2/2)", "高频 Bug 卡片：溢出、快读与负数")

    _add_pitfall_card(
        s, 64, 154, 560, 488, "3", "爆 `int` 与 `n=10^6` 忘快读", "violet",
        "P1102 数对数达 `10^{10}` 溢出；P1638 默认同步流 `cin` TLE。",
        "int ans = 0, target;\ncin >> n >> m; // 慢",
        "ll ans = 0, target;\nios::sync_with_stdio(false);",
        "计数先估 `n^2`，百万读入必关同步！",
    )
    _add_pitfall_card(
        s, 656, 154, 560, 488, "4", "含负数强行用滑动窗口", "pink",
        "数组有负数时，右扩和变小、左缩和变大，单调性彻底崩塌。",
        "while (sum > k)\n    sum -= a[l++]; // WA",
        "// 改用前缀和 + map 统计\nans += mp[s[r] - k];",
        "负数破单调，立刻换前缀和加哈希！",
    )
    _ftr(s, 39)


# =====================================================================
# 第 36 页：总结与模块二收官
# =====================================================================
def slide_36_summary(prs):
    s = add_blank_slide(prs)
    _hdr(s, "10 · 总结与模块二收官", "一页回顾第 10 讲 & 课后必刷题单")

    add_card(s, 64, 154, 540, 396, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 180, 484, 34, "模块二（第 6-10 讲）五大基石", size=23, color=T.PRIMARY_DARK, bold=True)
    add_bullets(
        s, 92, 232, 484, 294,
        [
            "**第 6 讲 递推 / 快速幂**：`O(log b)`。",
            "**第 7 讲 前缀和与差分**：静态 `O(1)`。",
            "**第 8 讲 贪心**：邻项交换与区间调度。",
            "**第 9 讲 二分**：`best` 与实数 100 次。",
            "**第 10 讲 双指针**：均摊 `O(n)` 四形态！",
        ],
        size=20, bullet_color=T.PRIMARY, space_after=16, line_spacing=1.35,
    )

    add_card(s, 632, 154, 584, 396, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 660, 180, 528, 34, "第 10 讲课后必刷题单", size=23, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 660, 228, 528, 292,
        headers=["题号", "题目名称", "核心练习点"],
        rows=[
            ["P1094", "纪念品分组", "排序 + 贪心相向"],
            ["LC 3", "无重复最长子串", "最长合法滑窗"],
            ["P1638", "逛画展", "最短达标 + `have`"],
            ["P1102", "A-B 数对", "相等段 `[L,R)` + `ll`"],
            ["P1147", "连续自然数和", "正整数滑窗入门"],
        ],
        col_widths=[104, 198, 226],
        header_size=19, cell_size=18.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )

    add_callout(
        s, 64, 570, 1152, 68,
        "恭喜收官模块二！下一讲开启**模块三（第 11 讲）：链表、栈与队列**！",
        tone="mint", size=21,
    )
    _ftr(s, 40)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_why_on,
        slide_04_pointer_tracks,
        slide_05_amortized_budget,
        slide_04_potential,
        slide_05_four_forms,
        slide_06_two_sum_idea,
        slide_07_two_sum_trace,
        slide_08_two_sum_code1,
        slide_09_two_sum_code2,
        slide_10_p1094_intro,
        slide_11_p1094_trace,
        slide_12_p1094_code1,
        slide_13_p1094_code2,
        slide_14_window_framework,
        slide_15_longest_vs_shortest,
        slide_16_lc3_trace,
        slide_17_lc3_code1,
        slide_18_lc3_code2,
        slide_19_p1638_intro,
        slide_20_p1638_trace1,
        slide_21_p1638_trace2,
        slide_22_p1638_code1,
        slide_23_p1638_code2,
        slide_24_p1638_code3,
        slide_25_equal_seg_idea,
        slide_26_p1102_trace,
        slide_27_p1102_code1,
        slide_28_p1102_code2,
        slide_29_fast_slow_idea,
        slide_30_dedup_code,
        slide_31_remove_val_code,
        slide_32_when_fails,
        slide_35_prefix_line_compare,
        slide_36_negative_breakdown,
        slide_33_quick_ref,
        slide_34_pitfalls1,
        slide_35_pitfalls2,
        slide_36_summary,
    ]:
        fn(prs)
    assert len(prs.slides) == TOTAL, f"Expected {TOTAL} slides, got {len(prs.slides)}"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
