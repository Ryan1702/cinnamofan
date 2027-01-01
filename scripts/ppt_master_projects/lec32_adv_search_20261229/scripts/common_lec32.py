"""Shared constants, exact verified C++17 sources, and domain diagram helpers for Lecture 32."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECTS_ROOT = Path(__file__).resolve().parents[2]
PROJ = Path(__file__).resolve().parents[1]
if str(PROJECTS_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECTS_ROOT))

import cinnamo_svg as C  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 51
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 32 讲"

# 100% verified with g++-15 -std=c++17 -O2 -Wall -Wextra -Werror (0 warnings, 0 errors)
P4799_CODE = [
    "#include <bits/stdc++.h>",
    "#define Maxn 40",
    "using namespace std;",
    "typedef long long ll;",
    "int n, mid;",
    "ll m, a[Maxn + 5];",
    "vector<ll> va, vb;",
    "void dfs(int l, int r, ll sum, vector<ll> &v)",
    "{",
    "    if (sum > m)",
    "        return;",
    "    if (l > r)",
    "    {",
    "        v.push_back(sum);",
    "        return;",
    "    }",
    "    dfs(l + 1, r, sum, v);",
    "    if (a[l] <= m - sum)",
    "        dfs(l + 1, r, sum + a[l], v);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    cin >> n >> m;",
    "    for (int i = 1; i <= n; i++)",
    "        cin >> a[i];",
    "    mid = n >> 1;",
    "    dfs(1, mid, 0, va);",
    "    dfs(mid + 1, n, 0, vb);",
    "    sort(vb.begin(), vb.end());",
    "    ll ans = 0;",
    "    for (int i = 0; i < (int)va.size(); i++)",
    "    {",
    "        ll rem = m - va[i];",
    "        ans += upper_bound(vb.begin(), vb.end(), rem) - vb.begin();",
    "    }",
    "    cout << ans << '\\n';",
    "    return 0;",
    "}",
]

P1379_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    'string ed = "123804765";',
    "int dx[4] = {-1, 1, 0, 0};",
    "int dy[4] = {0, 0, -1, 1};",
    "unordered_map<string, int> dis, vis;",
    "queue<string> qa, qb;",
    "int expand(queue<string> &q, int side)",
    "{",
    "    int sz = q.size();",
    "    while (sz--)",
    "    {",
    "        string u = q.front();",
    "        q.pop();",
    "        int pos = u.find('0');",
    "        int x = pos / 3, y = pos % 3;",
    "        for (int i = 0; i < 4; i++)",
    "        {",
    "            int nx = x + dx[i];",
    "            int ny = y + dy[i];",
    "            if (nx < 0 || nx >= 3 || ny < 0 || ny >= 3)",
    "                continue;",
    "            string v = u;",
    "            swap(v[pos], v[nx * 3 + ny]);",
    "            if (vis.count(v))",
    "            {",
    "                if (vis[v] != side)",
    "                    return dis[u] + 1 + dis[v];",
    "                continue;",
    "            }",
    "            vis[v] = side;",
    "            dis[v] = dis[u] + 1;",
    "            q.push(v);",
    "        }",
    "    }",
    "    return -1;",
    "}",
    "int bfs(string st)",
    "{",
    "    if (st == ed)",
    "        return 0;",
    "    qa.push(st);",
    "    qb.push(ed);",
    "    vis[st] = 1;",
    "    dis[st] = 0;",
    "    vis[ed] = 2;",
    "    dis[ed] = 0;",
    "    while (!qa.empty() && !qb.empty())",
    "    {",
    "        int ret;",
    "        if (qa.size() <= qb.size())",
    "            ret = expand(qa, 1);",
    "        else",
    "            ret = expand(qb, 2);",
    "        if (ret != -1)",
    "            return ret;",
    "    }",
    "    return -1;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    string st;",
    "    cin >> st;",
    "    cout << bfs(st) << '\\n';",
    "    return 0;",
    "}",
]

P2324_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "string goal[5] = {",
    '    "11111",',
    '    "01111",',
    '    "00*11",',
    '    "00001",',
    '    "00000"',
    "};",
    "char a[5][6];",
    "int dx[8] = {-2, -2, -1, -1, 1, 1, 2, 2};",
    "int dy[8] = {-1, 1, -2, 2, -2, 2, -1, 1};",
    "int lim;",
    "bool ok;",
    "int cal()",
    "{",
    "    int cnt = 0;",
    "    for (int i = 0; i < 5; i++)",
    "    {",
    "        for (int j = 0; j < 5; j++)",
    "        {",
    "            if (a[i][j] != '*' && a[i][j] != goal[i][j])",
    "                cnt++;",
    "        }",
    "    }",
    "    return cnt;",
    "}",
    "void dfs(int step, int x, int y, int px, int py)",
    "{",
    "    if (ok)",
    "        return;",
    "    int h = cal();",
    "    if (h == 0)",
    "    {",
    "        ok = true;",
    "        return;",
    "    }",
    "    if (step + h > lim)",
    "        return;",
    "    for (int i = 0; i < 8; i++)",
    "    {",
    "        int nx = x + dx[i];",
    "        int ny = y + dy[i];",
    "        if (nx < 0 || nx >= 5 || ny < 0 || ny >= 5)",
    "            continue;",
    "        if (nx == px && ny == py)",
    "            continue;",
    "        swap(a[x][y], a[nx][ny]);",
    "        dfs(step + 1, nx, ny, x, y);",
    "        swap(a[x][y], a[nx][ny]);",
    "        if (ok)",
    "            return;",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int T;",
    "    cin >> T;",
    "    while (T--)",
    "    {",
    "        int sx = 0, sy = 0;",
    "        for (int i = 0; i < 5; i++)",
    "        {",
    "            cin >> a[i];",
    "            for (int j = 0; j < 5; j++)",
    "            {",
    "                if (a[i][j] == '*')",
    "                {",
    "                    sx = i;",
    "                    sy = j;",
    "                }",
    "            }",
    "        }",
    "        int ans = -1;",
    "        for (lim = 0; lim <= 15; lim++)",
    "        {",
    "            ok = false;",
    "            dfs(0, sx, sy, -1, -1);",
    "            if (ok)",
    "            {",
    "                ans = lim;",
    "                break;",
    "            }",
    "        }",
    "        cout << ans << '\\n';",
    "    }",
    "    return 0;",
    "}",
]


def draw_board_3x3(
    g,
    x: float,
    y: float,
    state: str,
    *,
    cell: float = 54.0,
    gap: float = 5.0,
    blank_tone: str = "amber",
    hi_indices=None,
    hi_tone: str = "mint",
    val_size: float = 22.0,
    show_idx: bool = False,
) -> float:
    """Draw a crisp native 3x3 8-puzzle board from a 9-char string."""
    hi_set = set(hi_indices or [])
    total = 3 * cell + 2 * gap
    g.rect(x - 6, y - 6, total + 12, total + 12, rx=12, fill="#EBF4FF", stroke="#B9D7FA", stroke_width=1.4)
    for r in range(3):
        for c in range(3):
            idx = r * 3 + c
            ch = state[idx]
            cx = x + c * (cell + gap)
            cy = y + r * (cell + gap)
            if ch == "0":
                tn = C.TONES[blank_tone]
                g.rect(cx, cy, cell, cell, rx=8, fill=tn["fill"], stroke=tn["strong"], stroke_width=2.0, dash="4,3")
                g.text(
                    cx + cell / 2.0, cy, cell,
                    spans=C._split_cjk_spans("0", size=val_size, color=tn["text"], bold=True, latin_font=C.F_CODE),
                    size=val_size, leading=1.0, valign="middle", box_h=cell, align="center",
                )
            else:
                tn = C.TONES[hi_tone if idx in hi_set else "white"]
                bw = 2.0 if idx in hi_set else 1.3
                g.rect(cx, cy, cell, cell, rx=8, fill=tn["fill"], stroke=tn["strong"] if idx in hi_set else tn["border"], stroke_width=bw)
                g.text(
                    cx + cell / 2.0, cy, cell,
                    spans=C._split_cjk_spans(ch, size=val_size, color=tn["text"], bold=True, latin_font=C.F_CODE),
                    size=val_size, leading=1.0, valign="middle", box_h=cell, align="center",
                )
            if show_idx:
                g.text(
                    cx + cell - 4, cy + 1, 18,
                    spans=C._split_cjk_spans(str(idx), size=14.0, color=C.TEXT_MUTED, latin_font=C.F_CODE),
                    size=14.0, leading=1.0, valign="top", box_h=16, align="end",
                )
    return total


def draw_board_5x5(
    g,
    x: float,
    y: float,
    rows,
    *,
    cell: float = 48.0,
    gap: float = 4.0,
    wrong_set=None,
    star_tone: str = "amber",
    val_size: float = 19.0,
    show_rc: bool = False,
) -> float:
    """Draw a crisp native 5x5 Knight's Spirit board ('1'=black, '0'=white, '*'=blank)."""
    wset = set(wrong_set or [])
    total = 5 * cell + 4 * gap
    g.rect(x - 6, y - 6, total + 12, total + 12, rx=12, fill="#EBF4FF", stroke="#B9D7FA", stroke_width=1.4)
    if show_rc:
        for k in range(5):
            g.text(
                x + k * (cell + gap) + cell / 2.0, y - 28, cell,
                spans=C._split_cjk_spans(str(k), size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE),
                size=16.0, leading=1.0, valign="middle", box_h=20, align="center",
            )
            g.text(
                x - 26, y + k * (cell + gap), 18,
                spans=C._split_cjk_spans(str(k), size=16.0, color=C.TEXT_MUTED, latin_font=C.F_CODE),
                size=16.0, leading=1.0, valign="middle", box_h=cell, align="end",
            )
    for r in range(5):
        for c in range(5):
            ch = rows[r][c]
            cx = x + c * (cell + gap)
            cy = y + r * (cell + gap)
            is_bad = (r, c) in wset
            if ch == "*":
                tn = C.TONES[star_tone]
                g.rect(cx, cy, cell, cell, rx=8, fill=tn["fill"], stroke=tn["strong"], stroke_width=2.0)
                g.text(
                    cx + cell / 2.0, cy, cell,
                    spans=C._split_cjk_spans("*", size=val_size + 4, color=tn["text"], bold=True, latin_font=C.F_CODE),
                    size=val_size + 4, leading=1.0, valign="middle", box_h=cell, align="center",
                )
            elif is_bad:
                g.rect(cx, cy, cell, cell, rx=8, fill="#FDF0F6", stroke="#E86CA0", stroke_width=2.2)
                g.text(
                    cx + cell / 2.0, cy, cell,
                    spans=C._split_cjk_spans(ch, size=val_size, color="#BE2E6B", bold=True, latin_font=C.F_CODE),
                    size=val_size, leading=1.0, valign="middle", box_h=cell, align="center",
                )
            elif ch == "1":
                g.rect(cx, cy, cell, cell, rx=8, fill="#2563EB", stroke="#1D4ED8", stroke_width=1.4)
                g.text(
                    cx + cell / 2.0, cy, cell,
                    spans=C._split_cjk_spans("1", size=val_size, color="#FFFFFF", bold=True, latin_font=C.F_CODE),
                    size=val_size, leading=1.0, valign="middle", box_h=cell, align="center",
                )
            else:
                g.rect(cx, cy, cell, cell, rx=8, fill="#FFFFFF", stroke="#B9D7FA", stroke_width=1.4)
                g.text(
                    cx + cell / 2.0, cy, cell,
                    spans=C._split_cjk_spans("0", size=val_size, color="#1B3550", bold=True, latin_font=C.F_CODE),
                    size=val_size, leading=1.0, valign="middle", box_h=cell, align="center",
                )
    return total


def code_slide_full(
    filename: str,
    page_no: int,
    kicker: str,
    title: str,
    lines,
    *,
    code_title: str,
    start_ln: int,
    hl_lines,
    left_title: str,
    left_bullets,
    right_title: str,
    right_bullets,
    right_tone: str = "amber",
    line_h_px: float = 25.0,
    size_px: float = 17.5,
):
    """Full-width code box on top + two balanced explanatory cards below (for long lines > 56 chars)."""
    s = C.new_slide(PROJ)
    C.add_header(s, kicker, title)
    box_h = C.add_code_box(
        s, f"code-{page_no}", 64, 142, 1152, lines,
        title=code_title, hl_lines=hl_lines, size_px=size_px,
        line_h_px=line_h_px, head_h=34.0, pad_y=10.0, start_ln=start_ln,
    )
    bot_y = 142.0 + box_h + 18.0
    bot_h = 654.0 - bot_y
    with s.group(f"note-l-{page_no}", bounds=C.Rect(64, bot_y, 564, bot_h)) as g:
        C.add_card_in(g, 64, bot_y, 564, bot_h, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, 86, bot_y + 14, 520, "1", left_title, tone="sky", r=16, title_size=20.5)
        C.add_bullets_in(g, 86, bot_y + 58, 518, left_bullets, size=17.5, space_after=8.0)
    with s.group(f"note-r-{page_no}", bounds=C.Rect(652, bot_y, 564, bot_h)) as g:
        C.add_card_in(g, 652, bot_y, 564, bot_h, tone=right_tone, radius=14, accent_left=C.TONES[right_tone]["strong"])
        C.add_badge_title_row_in(g, 674, bot_y + 14, 520, "!", right_title, tone=right_tone, r=16, title_size=20.5)
        C.add_bullets_in(g, 674, bot_y + 58, 518, right_bullets, size=17.5, space_after=8.0, code_color=C.TONES[right_tone]["text"])
    C.add_footer(s, page_no, TOTAL, FOOTER_LABEL)
    s.save(OUT / filename, force=True)


def code_slide_split(
    filename: str,
    page_no: int,
    kicker: str,
    title: str,
    lines,
    *,
    code_title: str,
    start_ln: int,
    hl_lines,
    top_title: str,
    top_bullets,
    bot_title: str,
    bot_bullets,
    bot_tone: str = "amber",
    callout: str = "",
    callout_tone: str = "mint",
    code_w: float = 740.0,
    line_h_px: float = 26.0,
    size_px: float = 17.5,
):
    """Golden layout: left code box + right stacked dual cards + optional bottom callout."""
    s = C.new_slide(PROJ)
    C.add_header(s, kicker, title)
    C.add_code_box(
        s, f"code-{page_no}", 64, 144, code_w, lines,
        title=code_title, hl_lines=hl_lines, size_px=size_px,
        line_h_px=line_h_px, head_h=34.0, pad_y=10.0, start_ln=start_ln,
    )
    rx = 64.0 + code_w + 24.0
    rw = 1216.0 - rx
    avail_h = 446.0 if callout else 506.0
    top_h = round(avail_h * 0.52, 1)
    bot_y = 144.0 + top_h + 18.0
    bot_h = avail_h - top_h - 18.0
    with s.group(f"rt-{page_no}", bounds=C.Rect(rx, 144, rw, top_h)) as g:
        C.add_card_in(g, rx, 144, rw, top_h, tone="white", radius=14, accent_left=C.PRIMARY)
        C.add_badge_title_row_in(g, rx + 20, 160, rw - 40, "1", top_title, tone="sky", r=16, title_size=20.5)
        C.add_bullets_in(g, rx + 20, 206, rw - 38, top_bullets, size=17.0, space_after=8.0)
    with s.group(f"rb-{page_no}", bounds=C.Rect(rx, bot_y, rw, bot_h)) as g:
        C.add_card_in(g, rx, bot_y, rw, bot_h, tone=bot_tone, radius=14, accent_left=C.TONES[bot_tone]["strong"])
        C.add_badge_title_row_in(g, rx + 20, bot_y + 16, rw - 40, "!", bot_title, tone=bot_tone, r=16, title_size=20.5)
        C.add_bullets_in(g, rx + 20, bot_y + 62, rw - 38, bot_bullets, size=17.0, space_after=8.0, code_color=C.TONES[bot_tone]["text"])
    if callout:
        C.add_callout(s, f"co-{page_no}", 64, 608, 1152, 48, callout, tone=callout_tone, size=18.0)
    C.add_footer(s, page_no, TOTAL, FOOTER_LABEL)
    s.save(OUT / filename, force=True)
