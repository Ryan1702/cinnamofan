"""生成第 28 讲 PPTX：基础数论（CinnamoFan 天空浅蓝白主题，19 页）."""

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from ppt_kit import theme as T
from ppt_kit.components import (
    add_array_strip,
    add_badge_title_row,
    add_blank_slide,
    add_bullets,
    add_callout,
    add_card,
    add_chip,
    add_circle,
    add_code_box,
    add_footer,
    add_grid,
    add_header,
    add_rect,
    add_table,
    add_text,
    new_deck,
)

TOTAL = 19
LABEL = "CinnamoFan · C++ 算法零基础课程 · 第 28 讲"
OUT_PATH = os.path.join(ROOT, "docs", "teaching", "courseware", "28-基础数论.pptx")
LOGO_PATH = os.path.join(ROOT, "scripts", "ppt_kit", "assets", "logo_circle.png")

# =====================================================================
# 核心完整 C++17 代码（用于幻灯片展示 + 独立提取编译自测）
# 严格遵循 Allman 大括号、4 空格缩进、Vim = 空格、函数间不空行
# =====================================================================
P3383_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 100000000",
    "using namespace std;",
    "bool vis[Maxn + 5];",
    "int primes[6000005], tot;",
    "void initSieve(int n)",
    "{",
    "    vis[0] = true;",
    "    vis[1] = true;",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        if (!vis[i])",
    "            primes[++tot] = i;",
    "        for (int j = 1; j <= tot && primes[j] <= n / i; j++)",
    "        {",
    "            vis[i * primes[j]] = true;",
    "            if (i % primes[j] == 0)",
    "                break;",
    "        }",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n, q;",
    "    cin >> n >> q;",
    "    initSieve(n);",
    "    while (q--)",
    "    {",
    "        int k;",
    "        cin >> k;",
    "        cout << primes[k] << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

FACTORIZE_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "int main()",
    "{",
    "    ll n;",
    "    cin >> n;",
    "    for (ll i = 2; i <= n / i; i++)",
    "    {",
    "        if (n % i == 0)",
    "        {",
    "            int cnt = 0;",
    "            while (n % i == 0)",
    "            {",
    "                n /= i;",
    "                cnt++;",
    "            }",
    "            cout << i << ' ' << cnt << '\\n';",
    "        }",
    "    }",
    "    if (n > 1)",
    "        cout << n << ' ' << 1 << '\\n';",
    "    return 0;",
    "}",
]

P1029_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "ll gcd(ll a, ll b)",
    "{",
    "    return b == 0 ? a : gcd(b, a % b);",
    "}",
    "int main()",
    "{",
    "    ll x, y;",
    "    cin >> x >> y;",
    "    if (y % x != 0)",
    "    {",
    "        cout << 0 << '\\n';",
    "        return 0;",
    "    }",
    "    ll k = y / x, ans = 0;",
    "    for (ll a = 1; a <= k / a; a++)",
    "    {",
    "        if (k % a == 0)",
    "        {",
    "            ll b = k / a;",
    "            if (gcd(a, b) == 1)",
    "                ans += (a == b ? 1 : 2);",
    "        }",
    "    }",
    "    cout << ans << '\\n';",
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
    add_chip(s, 178, 118, 250, 34, "CinnamoFan · 第 28 讲", tone="sky", size=15)

    add_text(s, 72, 208, 660, 134, "基础数论\n核心模板", size=52, color=T.TEXT, bold=True, line_spacing=1.22)
    add_text(s, 72, 366, 620, 34, "Sieve · Factorization · GCD & Mod", size=20, color=T.PRIMARY, latin_family=T.F_CODE)
    add_rect(s, 72, 418, 110, 6, fill=T.PRIMARY, border=None, radius=3)
    add_text(s, 72, 444, 620, 64, "从试除法到 `O(n)` 欧拉线性筛，\n掌握质因数分解、GCD/LCM 与安全取模！", size=18.5, color=T.TEXT_SUB, line_spacing=1.55)

    add_chip(s, 72, 536, 152, 38, "素数与筛法", tone="sky", size=15)
    add_chip(s, 236, 536, 148, 38, "质因数分解", tone="mint", size=15)
    add_chip(s, 396, 536, 144, 38, "GCD 与 LCM", tone="violet", size=15)
    add_chip(s, 552, 536, 148, 38, "同余与取模", tone="amber", size=15)

    add_text(s, 72, 642, 600, 30, "C++ 算法零基础课程  ·  作者：Wu Youfan (Ryan1702)", size=15, color=T.TEXT_MUTED)

    # 右侧预览卡：2..13 线性筛最小质因子示例
    add_card(s, 742, 138, 470, 446, tone="white", radius=22, accent_top=T.PRIMARY, border_w=1.6)
    add_text(s, 774, 166, 406, 28, "本讲核心模型预览", size=17, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 774, 210, 406, 24, "欧拉线性筛：每个合数只被**最小质因子**筛一次", size=15, color=T.TEXT_SUB, bold=True, align=PP_ALIGN.CENTER)

    add_array_strip(
        s, 0, 272, ["2", "3", "4", "5", "6", "7", "8", "9"],
        cell_w=42, cell_h=48, gap=7,
        indices=["P", "P", "÷2", "P", "÷2", "P", "÷2", "÷3"],
        tones=["mint", "mint", "slate", "mint", "slate", "mint", "slate", "slate"], size=18,
        center_in=(742, 470),
    )
    add_text(s, 774, 338, 406, 26, "`if (i % primes[j] == 0) break;` → **`O(n)`！**", size=15.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)

    add_rect(s, 782, 388, 390, 92, fill=T.TONES["violet"]["fill"], border=T.TONES["violet"]["border"], border_w=1.3, radius=14)
    add_text(s, 796, 398, 362, 72, "LCM 防溢出：`a / gcd(a, b) × b`（先除后乘）\n负数安全取模：`((a % m) + m) % m`", size=14.6, color=T.TONES["violet"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.55)

    add_chip(s, 790, 514, 374, 38, "配套：洛谷 P3383 线性筛 · P1029 最大公约数", tone="amber", size=14)


def slide_02_roadmap(prs):
    s = add_blank_slide(prs)
    add_header(s, "01 · 学习地图", "这一讲学完，你能掌握什么？")

    cards = [
        ("01", "素数判定与两大筛法", "试除法 `O(√n)`、埃氏筛 `O(n log log n)`，\n到 `O(n)` 欧拉线性筛（AC 洛谷 P3383）。", "sky", 64, 158),
        ("02", "质因数分解完整模板", "基于算术基本定理，一次 `O(√n)` 分解出\n所有质因子及其指数，别漏 `n > 1`！", "mint", 656, 158),
        ("03", "欧几里得 GCD 与 LCM", "两行写出 `gcd(a, b)`，牢记 LCM 先除后乘\n防溢出，AC 洛谷 P1029！", "violet", 64, 348),
        ("04", "同余与负数安全取模", "掌握加减乘同余性质、除法禁忌，\n以及 C++ 负数取模的标准写法。", "amber", 656, 348),
    ]
    for num, title, desc, tone, x, y in cards:
        add_card(s, x, y, 560, 162, tone="white", radius=16, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 26, y + 26, 506, num, title, tone=tone, r=18, num_size=15, title_size=21)
        add_text(s, x + 76, y + 76, 456, 68, desc, size=17, color=T.TEXT_SUB, line_spacing=1.5)

    add_callout(s, 64, 550, 1152, 72, "本讲开启**模块七（数论与数学专题）**，是后续学习扩展欧几里得、逆元与组合数学的必经地基！", tone="sky", size=18)
    add_footer(s, 2, TOTAL, LABEL)


def slide_03_trial_division(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 素数判定", "试除法判素数：为什么只枚举到 `√n`？")

    add_card(s, 64, 162, 550, 326, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 188, 490, 30, "核心定理：因子成对出现", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 234, 490, 178, [
        "若合数 `n = d × (n / d)`，两个因子中**至少有一个 `≤ √n`**。",
        "例子：`36` 的因子对 `(2,18), (3,12), (4,9), (6,6)`，小因子都不超过 `6 = √36`！",
        "所以只要在 **`2 ~ √n`** 没找到因子，`n` 就一定是素数！",
    ], size=16.2, bullet_color=T.PRIMARY, space_after=12)
    add_chip(s, 94, 426, 490, 38, "规定：0 和 1 既不是素数，也不是合数！", tone="amber", size=14.6)

    add_code_box(
        s, 644, 162, 572,
        [
            "bool isPrime(int n)",
            "{",
            "    if (n < 2)",
            "        return false;",
            "    for (int i = 2; i <= n / i; i++)",
            "        if (n % i == 0)",
            "            return false;",
            "    return true;",
            "}",
        ],
        title="is_prime.cpp", hl_lines=[3, 5],
        size_px=14.8, line_h_px=27.0, head_h=30, pad_y=12,
    )

    add_callout(s, 64, 524, 1152, 92, "防溢出细节：循环条件写 **`i <= n / i`**，不要写 `i * i <= n`！（当 `n` 接近 `2 × 10^{9}` 时，`i * i` 会直接爆 `int`！）\n单次判定复杂度 **`O(√n)`** —— 但如果要判断 **`10^{6}` 个数**是不是素数，就要靠**筛法**了！", tone="pink", size=17.0)
    add_footer(s, 3, TOTAL, LABEL)


def slide_04_sieve_eratosthenes(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 埃氏筛", "批量找素数：埃拉托斯特尼筛法（划倍数）")

    add_card(s, 64, 158, 520, 360, tone="white", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 84, 178, 480, 26, "`2 ~ 21` 筛法演示（绿 = 素数，灰 = 倍数划掉）", size=16.5, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_grid(
        s, 146, 220,
        [
            ["2", "3", "4", "5", "6"],
            ["7", "8", "9", "10", "11"],
            ["12", "13", "14", "15", "16"],
            ["17", "18", "19", "20", "21"],
        ],
        cell_size=62, gap=10,
        highlights={
            (0, 0): "mint", (0, 1): "mint", (0, 2): "slate", (0, 3): "mint", (0, 4): "slate",
            (1, 0): "mint", (1, 1): "slate", (1, 2): "amber", (1, 3): "slate", (1, 4): "mint",
            (2, 0): "pink", (2, 1): "mint", (2, 2): "slate", (2, 3): "amber", (2, 4): "slate",
            (3, 0): "mint", (3, 1): "pink", (3, 2): "mint", (3, 3): "slate", (3, 4): "amber",
        },
        font_size=19,
    )

    add_code_box(
        s, 610, 158, 606,
        [
            "// 埃氏筛: 复杂度 O(n log log n)",
            "vis[0] = vis[1] = true;",
            "for (int i = 2; i <= n; i++)",
            "{",
            "    if (!vis[i])",
            "    {",
            "        primes[++tot] = i;",
            "        if (i <= n / i)",
            "            for (int j = i * i; j <= n; j += i)",
            "                vis[j] = true;",
            "    }",
            "}",
        ],
        title="eratosthenes.cpp", hl_lines=[5, 8, 9],
        size_px=14.0, line_h_px=24.0, head_h=30, pad_y=12,
    )

    add_callout(s, 64, 548, 1152, 74, "仔细看左图粉色格 **`12`、`18`**：`12` 被 `2` 划了一次，又被 `3` 划了一次！\n**怎么让每个合数只被划掉“唯一一次”？** 下面请出欧拉线性筛！", tone="amber", size=17.0)
    add_footer(s, 4, TOTAL, LABEL)


def slide_05_euler_idea(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 欧拉线性筛思想", "每个合数只被它的“最小质因子”筛掉唯一一次！")

    add_card(s, 64, 162, 560, 260, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 188, 500, 30, "埃氏筛的痛点：重复标记", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 94, 234, 500, 162, [
        "`12` 被 `2` 和 `3` 重复筛了 **2 次**。",
        "`30` 被 `2, 3, 5` 重复筛了 **3 次**。",
        "数据量到 `n = 10^{8}` 时，多出来的倍数操作会拖慢速度！",
    ], size=16.5, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_card(s, 656, 162, 560, 260, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 188, 500, 30, "欧拉线性筛的魔法：严格 `1` 次！", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 686, 234, 500, 162, [
        "枚举每个整数 `i`（无论素数还是合数！）。",
        "用已有素数 `p_{j}` 去筛掉 **`i × p_{j}`**。",
        "一旦发现 **`i % p_{j} == 0`**，**立刻 `break`！**",
    ], size=16.5, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 64, 456, 1152, 160, tone="sky", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 476, 1088, 28, "核心结论：`if (i % primes[j] == 0) break;` 保证 `primes[j]` 永远是 `i × primes[j]` 的最小质因子！", size=18.2, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 96, 518, 1088, 76, "举个例子：`i = 6` 时，素数表里有 `[2, 3, 5]`。\n• `j = 1` (`p = 2`)：筛掉 `6 × 2 = 12`（最小质因子确是 `2`）。发现 `6 % 2 == 0` → **立刻 `break`！**\n• **绝不筛 `6 × 3 = 18`！** 因为 `18` 的最小质因子是 `2`，它应该留给 **`i = 9, p = 2`** 去筛（`9 × 2 = 18`）！", size=15.6, color=T.TEXT, line_spacing=1.42)
    add_footer(s, 5, TOTAL, LABEL)


def slide_06_euler_trace(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 欧拉筛手推", "逐行追踪 `i = 2 ~ 9`：看每个合数被谁唯一筛掉")

    add_table(
        s, 64, 158, 1152, 376,
        headers=["`i`", "新加入 `primes`?", "当前素数表 `primes`", "筛掉的合数 `i × p_{j}`", "何时触发 `break`？"],
        rows=[
            ["`2`", "**是**", "`[2]`", "`2 × 2 = 4`", "`2 % 2 == 0` 停"],
            ["`3`", "**是**", "`[2, 3]`", "`3 × 2 = 6`, `3 × 3 = 9`", "`3 % 3 == 0` 停"],
            ["`4`", "否", "`[2, 3]`", "`4 × 2 = 8`（不筛 12!）", "`4 % 2 == 0` 停"],
            ["`5`", "**是**", "`[2, 3, 5]`", "`5 × 2 = 10`, `5 × 3 = 15`...", "`5 % 5 == 0` 停"],
            ["`6`", "否", "`[2, 3, 5]`", "`6 × 2 = 12`（不筛 18!）", "`6 % 2 == 0` 停"],
            ["`7`", "**是**", "`[2, 3, 5, 7]`", "`7 × 2 = 14`, `7 × 3 = 21`...", "`7 % 7 == 0` 停"],
            ["`8`", "否", "`[2, 3, 5, 7]`", "`8 × 2 = 16`", "`8 % 2 == 0` 停"],
            ["`9`", "否", "`[2, 3, 5, 7]`", "`9 × 2 = 18`, `9 × 3 = 27`", "`9 % 3 == 0` 停"],
        ],
        col_widths=[74, 150, 224, 412, 292],
        header_size=15.0, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.CENTER],
        row_tones=["sky", None, "amber", None, "amber", None, None, "mint"],
    )

    add_callout(s, 64, 560, 1152, 66, "看 `12`、`18`：**`12` 只在 `i = 6` 被筛一次；`18` 只在 `i = 9` 被筛一次！** 真正做到每个合数被划 1 次，总时间 **`O(n)`**！", tone="mint", size=16.8)
    add_footer(s, 6, TOTAL, LABEL)


def slide_07_sieve_compare(prs):
    s = add_blank_slide(prs)
    add_header(s, "02 · 筛法对比", "埃氏筛 vs 欧拉线性筛：比赛时怎么选？")

    add_table(
        s, 64, 166, 1152, 300,
        headers=["对比维度", "埃氏筛", "欧拉线性筛"],
        rows=[
            ["时间复杂度", "`O(n log log n)`（非常接近线性）", "**`O(n)`**（严格线性！）"],
            ["每个合数被标记次数", "被每个不同质因子筛一次", "**恰好 1 次**（被最小质因子）"],
            ["内层循环边界", "只需从 `i × i` 开始", "需写 **`primes[j] <= n / i`** 防溢出"],
            ["扩展能力", "仅求素数表", "顺带 `O(n)` 求最小质因子 / 欧拉函数"],
            ["适合范围", "`n ≤ 10^{7}` 写起来极短", "**`n ≤ 10^{8}`** 或需要积性函数时必用"],
        ],
        col_widths=[240, 456, 456],
        header_size=16, cell_size=15.5,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", "mint", None, "violet", "amber"],
    )

    add_callout(s, 64, 504, 1152, 112, "竞赛黄金法则：**把欧拉线性筛背成肌肉记忆！**\n只有 12 行代码，不仅能 AC 洛谷 P3383，后面做质因数分解、欧拉函数 `φ(n)`、莫比乌斯反演都能直接复用！", tone="sky", size=17.5)
    add_footer(s, 7, TOTAL, LABEL)


def slide_08_p3383_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "03 · 例题 1 代码", "洛谷 P3383：【模板】线性筛素数（`n ≤ 10^{8}, q ≤ 10^{6}`）")

    add_code_box(
        s, 64, 148, 560, P3383_CODE[:21],
        title="p3383_part1.cpp", hl_lines=[4, 5, 14, 16, 17, 18],
        size_px=14.0, line_h_px=18.2, head_h=28, pad_y=8,
    )
    add_code_box(
        s, 648, 148, 568, P3383_CODE[21:],
        title="p3383_part2.cpp", hl_lines=[3, 4, 7, 12],
        size_px=14.0, line_h_px=20.0, head_h=28, pad_y=8, start_ln=22,
    )

    add_card(s, 648, 494, 568, 86, tone="amber", radius=12)
    add_text(s, 670, 504, 524, 66, "内存账本：`bool vis` ≈ **`100 MB`**，`primes[6×10^{6}]` ≈ **`24 MB`**！\n`10^{8}` 以内素数共 **`5,761,455`** 个，别把 `primes` 开成 `10^{8}`！", size=14.8, color=T.TONES["amber"]["text"], bold=True, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.42)

    add_callout(s, 64, 594, 1152, 54, "`q ≤ 10^{6}` → 务必加 `ios::sync_with_stdio(false); cin.tie(0);` 且用 `'\\n'` 不用 `endl`！", tone="mint", size=16.0)
    add_footer(s, 8, TOTAL, LABEL)


def slide_09_factorize_theory(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 质因数分解", "算术基本定理：每个 `n ≥ 2` 都能唯一拆成素数幂乘积")

    add_card(s, 64, 162, 1152, 180, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 96, 184, 1088, 32, "`n = p1^{c1} × p2^{c2} × ... × pk^{ck}`（其中 `p1 < p2 < ... < pk` 全是素数）", size=21, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_array_strip(
        s, 0, 248, ["360", "÷ 2^{3} (8)", "45", "÷ 3^{2} (9)", "5", "÷ 5^{1}"],
        cell_w=146, cell_h=52, gap=14,
        indices=["原数", "除尽 2", "剩余", "除尽 3", "n > 1!", "最后质因子"],
        tones=["sky", "mint", "white", "mint", "amber", "violet"], size=18,
        center_in=(64, 1152),
    )

    add_card(s, 64, 372, 560, 238, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 398, 500, 30, "为什么不用先筛素数也能分解？", size=19, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 94, 442, 500, 148, [
        "从小到大枚举 `i = 2, 3, 4, ...`，遇到能整除的 **`i`** 时，**把所有 `i` 都除干净**！",
        "这样轮到合数 `4` 时，质因子 `2` 早被除光，`n % 4` 必不为 `0`！",
        "所以每次命中 `n % i == 0` 的 `i` **自动就是素数**！",
    ], size=15.6, bullet_color=T.TONES["mint"]["strong"], space_after=10)

    add_card(s, 656, 372, 560, 238, tone="amber", radius=16, accent_top=T.TONES["amber"]["strong"])
    add_text(s, 686, 398, 500, 30, "循环结束后为什么必判 `if (n > 1)`？", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_bullets(s, 686, 442, 500, 148, [
        "数学性质：`n` 最多只有 **1 个**大于 `√n` 的质因子！",
        "例子：分解 `14`，除掉 `2` 后剩 `n = 7` 即退出循环。",
        "漏写 **`if (n > 1)`** 就会直接丢掉最大质因子 **`7`**！",
    ], size=15.6, bullet_color=T.TONES["amber"]["strong"], space_after=10)
    add_footer(s, 9, TOTAL, LABEL)


def slide_10_factorize_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "04 · 例题 2 代码", "质因数分解完整 C++17 模板（支持 `long long`）")

    add_code_box(
        s, 64, 150, 648, FACTORIZE_CODE,
        title="factorize.cpp", hl_lines=[8, 10, 13, 15, 21, 22],
        size_px=14.0, line_h_px=18.2, head_h=28, pad_y=8,
    )

    add_card(s, 740, 150, 476, 224, tone="sky", radius=16)
    add_text(s, 768, 176, 420, 28, "四组必测样例", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_text(s, 768, 216, 420, 136, "`360` → `2 3` / `3 2` / `5 1`\n`17`（素数）→ 循环不进，靠 `n > 1` 输出 `17 1`\n`1000000007` → `1000000007 1`\n`1` → 无输出（无质因子）", size=15.2, color=T.TEXT, line_spacing=1.52)

    add_card(s, 740, 396, 476, 228, tone="violet", radius=16)
    add_text(s, 768, 422, 420, 28, "顺手推论：约数个数 & 约数和", size=19.5, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 768, 464, 420, 138, [
        "若 `n = p1^{c1} × ... × pk^{ck}`：",
        "**约数个数** = `(c1 + 1)(c2 + 1)...(ck + 1)`。",
        "**时间复杂度**：**`O(√n)`**（因为 `n` 在不断变小，实际更快！）。",
    ], size=15.6, bullet_color=T.TONES["violet"]["strong"], space_after=10)
    add_footer(s, 10, TOTAL, LABEL)


def slide_11_gcd_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 欧几里得算法", "求最大公约数：`gcd(a, b) = gcd(b, a % b)`")

    add_card(s, 64, 160, 580, 232, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 94, 184, 520, 28, "两行看懂为什么成立", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 94, 226, 520, 148, [
        "设 `d` 同时整除 `a` 和 `b`，那么 `a % b = a - k × b` 也一定被 `d` 整除！",
        "所以 **`(a, b)` 的公约数集合与 `(b, a % b)` 完全相同**，最大公约数自然相等！",
        "每两步数字至少减半 → 时间复杂度仅 **`O(log(min(a, b)))`**！",
    ], size=15.8, bullet_color=T.PRIMARY, space_after=10)

    add_code_box(
        s, 672, 160, 544,
        [
            "// 递归版（竞赛最常用）",
            "ll gcd(ll a, ll b)",
            "{",
            "    return b == 0 ? a : gcd(b, a % b);",
            "}",
            "// 迭代版（零栈开销）",
            "ll gcdIter(ll a, ll b)",
            "{",
            "    while (b != 0)",
            "    {",
            "        ll t = a % b; a = b; b = t;",
            "    }",
            "    return a;",
            "}",
        ],
        title="gcd_template.cpp", hl_lines=[4, 11],
        size_px=14.0, line_h_px=18.5, head_h=28, pad_y=8, show_ln=False,
    )

    add_table(
        s, 64, 424, 580, 196,
        headers=["步骤", "`a`", "`b`", "`a % b`", "下一轮"],
        rows=[
            ["1", "48", "18", "12", "`gcd(18, 12)`"],
            ["2", "18", "12", "6", "`gcd(12, 6)`"],
            ["3", "12", "6", "0", "`gcd(6, 0)` → **`6`**"],
        ],
        col_widths=[74, 88, 88, 100, 230],
        header_size=15.0, cell_size=14.8,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, None, "mint"],
    )

    add_callout(s, 672, 504, 544, 116, "实用补充：无论 `a < b` 还是 `a > b` 都直接能算！\n（如 `gcd(18, 48)` 第一步自动交换成 `gcd(48, 18)`。）\n特殊边界：**`gcd(0, x) = x`**！", tone="mint", size=15.4)
    add_footer(s, 11, TOTAL, LABEL)


def slide_12_lcm_overflow(prs):
    s = add_blank_slide(prs)
    add_header(s, "05 · 最小公倍数 LCM", "防溢出铁律：永远**先除后乘** `a / gcd(a, b) × b`！")

    add_card(s, 64, 166, 560, 250, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 94, 194, 500, 30, "错误写法：先乘后除（爆炸！）", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_code_box(
        s, 94, 240, 500,
        [
            "ll lcmBad(ll a, ll b)",
            "{",
            "    return a * b / gcd(a, b);  // 先乘易溢出!",
            "}",
        ],
        title="bad_lcm.cpp", hl_lines=[3],
        size_px=14.0, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 656, 166, 560, 250, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 686, 194, 500, 30, "正确写法：先除后乘（安全！）", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_code_box(
        s, 686, 240, 500,
        [
            "ll lcm(ll a, ll b)",
            "{",
            "    return a / gcd(a, b) * b;  // 一定整除!",
            "}",
        ],
        title="safe_lcm.cpp", hl_lines=[3],
        size_px=14.0, line_h_px=26.0, head_h=28, pad_y=12, show_ln=False,
    )

    add_card(s, 64, 448, 1152, 168, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 96, 472, 1088, 28, "活生生的溢出案例：`a = 10^{10}, b = 10^{10}`（结果本该是 `10^{10}`！）", size=18.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 96, 512, 1088, 86, [
        "先乘 `a × b = 10^{20}`，直接超过 `long long` 上限 **`9.22 × 10^{18}`** → **彻底算错！**",
        "先除 `(a / gcd) × b = (10^{10} / 10^{10}) × 10^{10} = 10^{10}` → **稳稳正确！**（因为 `gcd` 一定整除 `a`！）",
    ], size=16.5, space_after=10)
    add_footer(s, 12, TOTAL, LABEL)


def slide_13_p1029_intro(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 转化", "洛谷 P1029：最大公约数和最小公倍数问题")

    add_card(s, 64, 160, 560, 260, tone="white", radius=16, accent_left=T.PRIMARY)
    add_text(s, 94, 184, 500, 30, "题目描述", size=19.5, color=T.TEXT, bold=True)
    add_bullets(s, 94, 228, 500, 174, [
        "输入两个正整数 `x_{0}, y_{0}`。",
        "求满足以下条件的**有序正整数对 `(P, Q)`** 有多少个：",
        "1. `gcd(P, Q) = x_{0}`     2. `lcm(P, Q) = y_{0}`",
        "样例 `3 60` → **`4`**（`(3,60), (60,3), (12,15), (15,12)`）。",
    ], size=16.2, space_after=10)

    add_card(s, 656, 160, 560, 260, tone="sky", radius=16, accent_top=T.PRIMARY)
    add_text(s, 686, 184, 500, 30, "三步漂亮代数化简！", size=19.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 686, 228, 500, 174, [
        "**特判无解**：若 `y_{0} % x_{0} != 0`，答案直接是 **`0`**！",
        "**令 `k = y_{0} / x_{0}`**：设 `P = a × x_{0}, Q = b × x_{0}`。",
        "条件瞬间等价于：**`a × b = k`** 且 **`gcd(a, b) = 1`**！",
    ], size=16.2, bullet_color=T.PRIMARY, space_after=12)

    add_card(s, 64, 452, 1152, 164, tone="mint", radius=16)
    add_text(s, 96, 474, 1088, 28, "枚举技巧：只需枚举 `a` 从 `1` 到 **`√k`**，复杂度瞬间降成 `O(√k log k)`！", size=18.2, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER)
    add_text(s, 96, 514, 1088, 82, "当 `k % a == 0` 且令 `b = k / a`，若 **`gcd(a, b) == 1`**：\n• 如果 `a != b`：`(a, b)` 与 `(b, a)` 是两对不同的有序对 → **`ans += 2`**！\n• 如果 `a == b`（即 **`x_{0} == y_{0}`**，如 `5 5`）：`(1, 1)` 只算一对 → **`ans += 1`**！", size=15.8, color=T.TEXT, line_spacing=1.42)
    add_footer(s, 13, TOTAL, LABEL)


def slide_14_p1029_code(prs):
    s = add_blank_slide(prs)
    add_header(s, "06 · 例题 3 代码", "洛谷 P1029：最大公约数和最小公倍数问题 完整代码")

    add_code_box(
        s, 64, 148, 650, P1029_CODE,
        title="p1029_gcd_lcm.cpp", hl_lines=[12, 17, 18, 22, 23, 24],
        size_px=14.0, line_h_px=16.2, head_h=24, pad_y=6,
    )

    add_card(s, 742, 148, 474, 218, tone="amber", radius=16)
    add_text(s, 770, 174, 418, 28, "追踪官方样例 `x_{0} = 3, y_{0} = 60`", size=19, color=T.TONES["amber"]["text"], bold=True)
    add_text(s, 770, 214, 418, 132, "`k = 60 / 3 = 20`，枚举 `a = 1..4`：\n• `a = 1, b = 20`：`gcd = 1` → **`ans += 2`**\n• `a = 2, b = 10`：`gcd = 2` → 跳过\n• `a = 4, b = 5`：`gcd = 1` → **`ans += 2`**\n最终输出 **`4`** （正确）！", size=15.2, color=T.TEXT, line_spacing=1.46)

    add_card(s, 742, 388, 474, 230, tone="violet", radius=16)
    add_text(s, 770, 414, 418, 28, "两个必测边界", size=19, color=T.TONES["violet"]["text"], bold=True)
    add_bullets(s, 770, 456, 418, 140, [
        "**`x_{0} = 5, y_{0} = 5`**：`k = 1, a = b = 1`，输出 **`1`**（不是 2！）。",
        "**`x_{0} = 4, y_{0} = 10`**：`10 % 4 != 0`，输出 **`0`**。",
        "时间 **`O(√(y / x) log(y / x))`** · 支持 `ll` 大数！",
    ], size=15.6, bullet_color=T.TONES["violet"]["strong"], space_after=10)
    add_footer(s, 14, TOTAL, LABEL)


def slide_15_congruence(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 同余基础", "模运算三大性质 + 绝对不能直接做除法！")

    add_card(s, 64, 160, 1152, 86, tone="sky", radius=14)
    add_text(s, 96, 174, 1088, 58, "同余定义：若 `a` 和 `b` 除以正整数 `m` 的**余数相同**，记作 **`a ≡ b (mod m)`**（等价于 `m` 整除 `a - b`）。", size=18.2, color=T.PRIMARY_DARK, bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(s, 64, 274, 560, 238, tone="mint", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 94, 300, 500, 30, "可以拆开取模的 3 种运算", size=19.5, color=T.TONES["mint"]["text"], bold=True)
    add_bullets(s, 94, 344, 500, 148, [
        "**加法**：`(a + b) % m = (a % m + b % m) % m`",
        "**减法**：`(a - b) % m = (a % m - b % m + m) % m`",
        "**乘法**：`(a × b) % m = ((a % m) × (b % m)) % m`",
    ], size=16.0, bullet_color=T.TONES["mint"]["strong"], space_after=12)

    add_card(s, 656, 274, 560, 238, tone="pink", radius=16, accent_top=T.TONES["pink"]["strong"])
    add_text(s, 686, 300, 500, 30, "绝对禁止直接取模：除法！", size=19.5, color=T.TONES["pink"]["text"], bold=True)
    add_bullets(s, 686, 344, 500, 148, [
        "反例：`(6 / 2) % 4 = 3`",
        "但 `(6 % 4) / (2 % 4) = 2 / 2 = 1 ≠ 3`！",
        "解法：下讲学习**乘法逆元**，把除法变乘法！",
    ], size=16.0, bullet_color=T.TONES["pink"]["strong"], space_after=12)

    add_callout(s, 64, 544, 1152, 74, "大数乘法防溢出技巧：即使 `a, b` 都已 `< MOD = 10^{9} + 7`，`a × b` 可达 **`10^{18}`**，务必强转 `1LL * a * b % MOD`！", tone="amber", size=17.0)
    add_footer(s, 15, TOTAL, LABEL)


def slide_16_neg_mod(prs):
    s = add_blank_slide(prs)
    add_header(s, "07 · 负数取模陷阱", "为什么 C++ 里 `(-1) % 5 == -1` 而不是 `4`？")

    add_table(
        s, 64, 162, 620, 266,
        headers=["表达式", "数学非负余数 (`0..4`)", "C++ 实际结果", "是否安全？"],
        rows=[
            ["`7 % 5`", "`2`", "`2`", "安全"],
            ["`(-1) % 5`", "**`4`**", "**`-1`**", "危险!"],
            ["`(-7) % 5`", "**`3`**", "**`-2`**", "危险!"],
            ["`(-5) % 5`", "`0`", "`0`", "安全"],
        ],
        col_widths=[146, 180, 154, 140],
        header_size=15.0, cell_size=15.0,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_tones=[None, "pink", "pink", "mint"],
    )

    add_code_box(
        s, 710, 162, 506,
        [
            "// 万能安全取模: 保证结果在 [0, m - 1]",
            "ll safeMod(ll a, ll m)",
            "{",
            "    return (a % m + m) % m;",
            "}",
            "// 常见减法取模（防止出现负数）",
            "ans = (ans - x % MOD + MOD) % MOD;",
        ],
        title="safe_mod.cpp", hl_lines=[4, 7],
        size_px=14.0, line_h_px=26.5, head_h=30, pad_y=12, show_ln=False,
    )

    add_callout(s, 64, 470, 1152, 144, "原因：C++ 标准规定**整除向 0 取整**，所以 `a % m` 的符号与被除数 `a` 相同！\n用 **`(a % m + m) % m`** 后：\n• 若 `a % m` 是负数（比如 `-1`）：`-1 + 5 = 4`，再 `% 5` 仍是 **`4`**！\n• 若 `a % m` 已是非负数（比如 `2`）：`2 + 5 = 7`，再 `% 5` 仍是 **`2`**！", tone="sky", size=16.8)
    add_footer(s, 16, TOTAL, LABEL)


def slide_17_toolbox(prs):
    s = add_blank_slide(prs)
    add_header(s, "08 · 基础数论工具箱", "一张速查表带走第 28 讲全部模板与复杂度")

    add_table(
        s, 64, 160, 1152, 398,
        headers=["工具 / 模板", "时间复杂度", "核心关键句", "最大注意事项"],
        rows=[
            ["试除法判素数", "`O(√n)`", "`for (i = 2; i <= n / i; i++)`", "`n < 2` 返回 `false`；防 `i × i` 溢出"],
            ["埃氏筛", "`O(n log log n)`", "`for (j = i * i; j <= n; j += i)`", "外层需判 `i <= n / i` 防溢出"],
            ["欧拉线性筛", "`O(n)`", "`if (i % primes[j] == 0) break;`", "只开 `bool vis`；`primes` 按质数数量开"],
            ["质因数分解", "`O(√n)`", "`while (n % i == 0) { n /= i; cnt++; }`", "循环后必判 **`if (n > 1)`**"],
            ["欧几里得 GCD", "`O(log min(a,b))`", "`b == 0 ? a : gcd(b, a % b)`", "支持 `gcd(0, x) = x`，不要求 `a >= b`"],
            ["安全 LCM", "`O(log min(a,b))`", "`a / gcd(a, b) * b`", "永远**先除后乘**防 `ll` 溢出"],
            ["负数安全取模", "`O(1)`", "`(a % m + m) % m`", "除法不能直接取模，等逆元！"],
        ],
        col_widths=[180, 174, 412, 386],
        header_size=15.4, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
        row_tones=["sky", None, "mint", None, "violet", "amber", "pink"],
    )

    add_callout(s, 64, 586, 1152, 58, "建议：把上面 7 个函数整理进你的个人比赛模板文件，做数论题直接秒调！", tone="sky", size=16.8)
    add_footer(s, 17, TOTAL, LABEL)


def slide_18_pitfalls(prs):
    s = add_blank_slide(prs)
    add_header(s, "09 · 避坑清单", "基础数论最容易踩中的 6 个低级 Bug")

    pitfalls = [
        ("1", "判素数漏特判 `n < 2`", "`isPrime(0)` 和 `isPrime(1)` 不进循环会误返回 `true`！", "pink"),
        ("2", "循环写 `i * i <= n`", "`n` 接近 `INT_MAX` 时 `i * i` 溢出变负，死循环或 WA！", "amber"),
        ("3", "分解质因数漏 `n > 1`", "大于 `√n` 的那个唯一大质因子会被直接漏掉。", "pink"),
        ("4", "LCM 先乘后除爆炸", "`a * b / gcd` 极易爆 `long long`，务必写 `a / gcd * b`。", "amber"),
        ("5", "P1029 漏 `y % x` 和 `a == b`", "无解要输出 `0`；`x == y` 时只能算 `1` 对不是 `2` 对！", "violet"),
        ("6", "负数直接 `% m` 当数组下标", "`(-1) % m` 是负数会导致 RE 越界，务必 `(a % m + m) % m`！", "sky"),
    ]
    for idx, (num, title, desc, tone) in enumerate(pitfalls):
        col = idx % 2
        row = idx // 2
        x = 64 + col * 592
        y = 158 + row * 158
        add_card(s, x, y, 560, 136, tone="white", radius=14, accent_left=T.TONES[tone]["strong"])
        add_badge_title_row(s, x + 22, y + 18, 514, num, title, tone=tone, r=16, num_size=14, title_size=19)
        add_text(s, x + 68, y + 64, 466, 62, desc, size=15.5, color=T.TEXT_SUB, line_spacing=1.45)
    add_footer(s, 18, TOTAL, LABEL)


def slide_19_summary(prs):
    s = add_blank_slide(prs)
    add_header(s, "10 · 总结与下讲预告", "一页回顾第 28 讲核心精华 & 数论起航")

    add_card(s, 64, 158, 560, 412, tone="white", radius=16, accent_top=T.PRIMARY)
    add_text(s, 92, 184, 504, 30, "本讲四大核心口诀", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_bullets(s, 92, 232, 504, 314, [
        "**筛法**：欧拉筛 `i % primes[j] == 0` 立刻 `break`，合数只被最小质因子筛 1 次。",
        "**分解**：从小到大除尽 `i`，循环后务必补判 **`if (n > 1)`**。",
        "**GCD/LCM**：`gcd(b, a % b)`；LCM 永远先除后乘防溢出。",
        "**取模**：除法不能直接取模；防负用 **`(a % m + m) % m`**。",
    ], size=16.5, space_after=14)

    add_card(s, 656, 158, 560, 412, tone="sky", radius=16, accent_top=T.TONES["mint"]["strong"])
    add_text(s, 684, 184, 504, 30, "课后推荐巩固题单", size=20.5, color=T.PRIMARY_DARK, bold=True)
    add_table(
        s, 684, 232, 504, 250,
        headers=["题号", "题目", "练习重点"],
        rows=[
            ["P3383", "【模板】线性筛素数", "欧拉筛 `O(n)` + 快读"],
            ["P1029", "GCD 和 LCM 问题", "整除转化 + `gcd` 枚举"],
            ["P1075", "质因数分解", "分解入门（最大质因子）"],
            ["P1217", "回文质数", "筛法 + 回文判定"],
            ["P1835", "素数密度", "区间筛进阶挑战"],
        ],
        col_widths=[96, 198, 210],
        header_size=15.0, cell_size=14.4,
        aligns=[PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.LEFT],
    )
    add_text(s, 684, 506, 504, 42, "下一讲（第 29 讲）：**进阶数论（exgcd/逆元/组合数）**", size=16.0, color=T.TONES["mint"]["text"], bold=True, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_callout(s, 64, 594, 1152, 56, "打好基础数论的地基，下一讲我们将用扩展欧几里得和费马小定理彻底攻克模意义下的除法！", tone="mint", size=17)
    add_footer(s, 19, TOTAL, LABEL)


def build():
    prs = new_deck()
    for fn in [
        slide_01_cover,
        slide_02_roadmap,
        slide_03_trial_division,
        slide_04_sieve_eratosthenes,
        slide_05_euler_idea,
        slide_06_euler_trace,
        slide_07_sieve_compare,
        slide_08_p3383_code,
        slide_09_factorize_theory,
        slide_10_factorize_code,
        slide_11_gcd_intro,
        slide_12_lcm_overflow,
        slide_13_p1029_intro,
        slide_14_p1029_code,
        slide_15_congruence,
        slide_16_neg_mod,
        slide_17_toolbox,
        slide_18_pitfalls,
        slide_19_summary,
    ]:
        fn(prs)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
