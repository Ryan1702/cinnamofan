"""Shared constants, verified C++17 sources, and vector helpers for Lecture 34."""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Optional, Sequence, Tuple

PROJ = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = PROJ.parent
if str(PROJECTS_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECTS_ROOT))

import cinnamo_svg as C  # noqa: E402

OUT = PROJ / "svg_output"
TOTAL = 51
FOOTER_LABEL = "CinnamoFan · C++ 算法竞赛课程 · 第 34 讲"

# ---------------------------------------------------------------------------
# 4 Verified C++17 Programs (compiled with g++-15 -std=c++17 -O2 -Wall -Wextra -Werror)
# ---------------------------------------------------------------------------
DFA_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "enum State",
    "{",
    "    NORMAL = 0,",
    "    SLASH = 1,",
    "    LINE_CMT = 2,",
    "    BLOCK_CMT = 3,",
    "    STAR = 4,",
    "    STR = 5,",
    "    ESC = 6",
    "};",
    "// 输入类别: 0:'/' 1:'*' 2:'\"' 3:'\\' 4:'\\n' 5:其他",
    "const int nxt[7][6] =",
    "{",
    "    {SLASH, NORMAL, STR, NORMAL, NORMAL, NORMAL},",
    "    {LINE_CMT, BLOCK_CMT, STR, NORMAL, NORMAL, NORMAL},",
    "    {LINE_CMT, LINE_CMT, LINE_CMT, LINE_CMT, NORMAL, LINE_CMT},",
    "    {BLOCK_CMT, STAR, BLOCK_CMT, BLOCK_CMT, BLOCK_CMT, BLOCK_CMT},",
    "    {NORMAL, STAR, BLOCK_CMT, BLOCK_CMT, BLOCK_CMT, BLOCK_CMT},",
    "    {STR, STR, NORMAL, ESC, STR, STR},",
    "    {STR, STR, STR, STR, STR, STR}",
    "};",
    "// 动作: 0:丢弃 1:输出c 2:输出'/'和c 3:输出空格",
    "const int act[7][6] =",
    "{",
    "    {0, 1, 1, 1, 1, 1},",
    "    {0, 3, 2, 2, 2, 2},",
    "    {0, 0, 0, 0, 1, 0},",
    "    {0, 0, 0, 0, 0, 0},",
    "    {0, 0, 0, 0, 0, 0},",
    "    {1, 1, 1, 1, 1, 1},",
    "    {1, 1, 1, 1, 1, 1}",
    "};",
    "int classify(char c)",
    "{",
    "    if (c == '/')",
    "        return 0;",
    "    if (c == '*')",
    "        return 1;",
    "    if (c == '\"')",
    "        return 2;",
    "    if (c == '\\\\')",
    "        return 3;",
    "    if (c == '\\n')",
    "        return 4;",
    "    return 5;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int st = NORMAL;",
    "    char c;",
    "    while (cin.get(c))",
    "    {",
    "        int k = classify(c);",
    "        int op = act[st][k];",
    "        if (op == 1)",
    "            cout.put(c);",
    "        else if (op == 2)",
    "        {",
    "            cout.put('/');",
    "            cout.put(c);",
    "        }",
    "        else if (op == 3)",
    "            cout.put(' ');",
    "        st = nxt[st][k];",
    "    }",
    "    if (st == SLASH)",
    "        cout.put('/');",
    "    return 0;",
    "}",
]

RD_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "string s;",
    "int pos;",
    "ll parseExpr();",
    "void skipSpace()",
    "{",
    "    while (pos < (int)s.size() && (s[pos] == ' ' || s[pos] == '\\t'))",
    "        pos++;",
    "}",
    "ll parseNumber()",
    "{",
    "    ll val = 0;",
    "    while (pos < (int)s.size() && isdigit((unsigned char)s[pos]))",
    "    {",
    "        val = val * 10 + (s[pos] - '0');",
    "        pos++;",
    "    }",
    "    return val;",
    "}",
    "ll parseFactor()",
    "{",
    "    skipSpace();",
    "    if (pos < (int)s.size() && s[pos] == '-')",
    "    {",
    "        pos++;",
    "        return -parseFactor();",
    "    }",
    "    if (pos < (int)s.size() && s[pos] == '(')",
    "    {",
    "        pos++;",
    "        ll val = parseExpr();",
    "        skipSpace();",
    "        if (pos < (int)s.size() && s[pos] == ')')",
    "            pos++;",
    "        return val;",
    "    }",
    "    return parseNumber();",
    "}",
    "ll parseTerm()",
    "{",
    "    ll val = parseFactor();",
    "    while (true)",
    "    {",
    "        skipSpace();",
    "        if (pos >= (int)s.size())",
    "            break;",
    "        char op = s[pos];",
    "        if (op != '*' && op != '/')",
    "            break;",
    "        pos++;",
    "        ll rhs = parseFactor();",
    "        if (op == '*')",
    "            val = val * rhs;",
    "        else",
    "            val = val / rhs;",
    "    }",
    "    return val;",
    "}",
    "ll parseExpr()",
    "{",
    "    ll val = parseTerm();",
    "    while (true)",
    "    {",
    "        skipSpace();",
    "        if (pos >= (int)s.size())",
    "            break;",
    "        char op = s[pos];",
    "        if (op != '+' && op != '-')",
    "            break;",
    "        pos++;",
    "        ll rhs = parseTerm();",
    "        if (op == '+')",
    "            val = val + rhs;",
    "        else",
    "            val = val - rhs;",
    "    }",
    "    return val;",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    while (getline(cin, s))",
    "    {",
    "        pos = 0;",
    "        skipSpace();",
    "        if (pos < (int)s.size())",
    "            cout << parseExpr() << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

JULIAN_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "const int md[13] = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};",
    "int jY[1465], jM[1465], jD[1465];",
    "int gY[146105], gM[146105], gD[146105];",
    "bool isGregLeap(int y)",
    "{",
    "    return (y % 400 == 0) || (y % 4 == 0 && y % 100 != 0);",
    "}",
    "int monthDays(int y, int m, bool greg)",
    "{",
    "    if (m != 2)",
    "        return md[m];",
    "    if (greg)",
    "        return isGregLeap(y) ? 29 : 28;",
    "    return (y % 4 == 0) ? 29 : 28;",
    "}",
    "void initTables()",
    "{",
    "    int y = 0, m = 1, d = 1;",
    "    for (int i = 0; i < 1461; i++)",
    "    {",
    "        jY[i] = y;",
    "        jM[i] = m;",
    "        jD[i] = d;",
    "        d++;",
    "        if (d > monthDays(y, m, false))",
    "        {",
    "            d = 1;",
    "            m++;",
    "            if (m > 12)",
    "            {",
    "                m = 1;",
    "                y++;",
    "            }",
    "        }",
    "    }",
    "    y = 0;",
    "    m = 1;",
    "    d = 1;",
    "    for (int i = 0; i < 146097; i++)",
    "    {",
    "        gY[i] = y;",
    "        gM[i] = m;",
    "        gD[i] = d;",
    "        d++;",
    "        if (d > monthDays(y, m, true))",
    "        {",
    "            d = 1;",
    "            m++;",
    "            if (m > 12)",
    "            {",
    "                m = 1;",
    "                y++;",
    "            }",
    "        }",
    "    }",
    "}",
    "void solve(ll r)",
    "{",
    "    if (r <= 2299160)",
    "    {",
    "        ll y = -4712 + (r / 1461) * 4;",
    "        int rem = (int)(r % 1461);",
    "        y += jY[rem];",
    "        if (y <= 0)",
    "            cout << jD[rem] << ' ' << jM[rem]",
    "                 << ' ' << (1 - y) << \" BC\\n\";",
    "        else",
    "            cout << jD[rem] << ' ' << jM[rem] << ' ' << y << '\\n';",
    "    }",
    "    else",
    "    {",
    "        ll off = r - 2159351;",
    "        ll y = 1200 + (off / 146097) * 400;",
    "        int rem = (int)(off % 146097);",
    "        y += gY[rem];",
    "        cout << gD[rem] << ' ' << gM[rem] << ' ' << y << '\\n';",
    "    }",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    initTables();",
    "    int q;",
    "    cin >> q;",
    "    while (q--)",
    "    {",
    "        ll r;",
    "        cin >> r;",
    "        solve(r);",
    "    }",
    "    return 0;",
    "}",
]

GEN_CODE = [
    "#include <bits/stdc++.h>",
    "using namespace std;",
    "typedef long long ll;",
    "mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());",
    "ll randInt(ll l, ll r)",
    "{",
    "    uniform_int_distribution<ll> dist(l, r);",
    "    return dist(rng);",
    "}",
    "int main()",
    "{",
    "    ios::sync_with_stdio(false);",
    "    cin.tie(0);",
    "    int n = (int)randInt(2, 10);",
    "    cout << n << '\\n';",
    "    for (int i = 1; i <= n; i++)",
    "    {",
    "        cout << randInt(-10, 20);",
    "        cout << (i == n ? '\\n' : ' ');",
    "    }",
    "    for (int i = 2; i <= n; i++)",
    "    {",
    "        int fa = (int)randInt(1, i - 1);",
    "        int w = (int)randInt(1, 50);",
    "        cout << fa << ' ' << i << ' ' << w << '\\n';",
    "    }",
    "    return 0;",
    "}",
]

CHECK_SH = [
    "#!/bin/bash",
    "g++ -std=c++17 -O2 -Wall gen.cpp -o gen",
    "g++ -std=c++17 -O2 -Wall brute.cpp -o brute",
    "g++ -std=c++17 -O2 -Wall sol.cpp -o sol",
    "for ((t = 1; t <= 1000; t++)); do",
    "    ./gen > in.txt",
    "    ./brute < in.txt > ans.txt",
    "    ./sol < in.txt > out.txt",
    "    if ! diff -bB ans.txt out.txt > /dev/null; then",
    "        echo \"WA on test #$t!\"",
    "        echo \"--- Input ---\"; cat in.txt",
    "        echo \"--- Expected ---\"; cat ans.txt",
    "        echo \"--- Got ---\"; cat out.txt",
    "        exit 1",
    "    fi",
    "    echo \"AC #$t\"",
    "done",
]


# ---------------------------------------------------------------------------
# Slide & Vector Graph Helpers
# ---------------------------------------------------------------------------
def save_slide(s, idx: int, slug: str) -> None:
    s.save(OUT / f"{idx:02d}_{slug}.svg", force=True)


def base_content(idx: int, kicker: str, title: str, title_size: float = 38.0):
    s = C.new_slide(PROJ)
    C.add_header(s, kicker, title, title_size=title_size)
    C.add_footer(s, idx, TOTAL, FOOTER_LABEL)
    return s


def pill_in(
    g,
    cx: float,
    cy: float,
    text: str,
    *,
    w: Optional[float] = None,
    h: float = 26.0,
    tone: str = "white",
    border: Optional[str] = None,
    text_color: Optional[str] = None,
    size: float = 16.0,
    bold: bool = True,
) -> None:
    tn = C.TONES[tone]
    pw = w if w is not None else max(38.0, C.est_line_width(text, size) + 20.0)
    fill = tn["fill"]
    stroke = border if border is not None else tn["border"]
    tc = text_color if text_color is not None else tn["text"]
    g.rect(cx - pw / 2.0, cy - h / 2.0, pw, h, rx=h / 2.0, fill=fill, stroke=stroke, stroke_width=1.3)
    g.text(
        cx, cy - h / 2.0, pw - 8.0,
        spans=C.parse_spans(text, size=size, color=tc, bold=bold, code_color=tc),
        size=size, leading=1.0, valign="middle", box_h=h, align="center",
    )


def rim_line(
    g,
    x1: float,
    y1: float,
    r1: float,
    x2: float,
    y2: float,
    r2: float,
    *,
    color: str = C.PRIMARY,
    width: float = 2.4,
    dash: Optional[str] = None,
    arrow: bool = True,
    curve: float = 0.0,
    end_pad: float = 2.0,
) -> Tuple[float, float]:
    """Draw a straight or quadratic-bezier edge strictly from circle rim to circle rim."""
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1e-3:
        return (x1, y1)
    ux, uy = dx / dist, dy / dist
    nx, ny = -uy, ux

    if abs(curve) < 0.5:
        sx = x1 + ux * r1
        sy = y1 + uy * r1
        ex = x2 - ux * (r2 + (end_pad if arrow else 0.0))
        ey = y2 - uy * (r2 + (end_pad if arrow else 0.0))
        if arrow:
            g.line(sx, sy, ex, ey, stroke=color, stroke_width=width, dash=dash, marker_end="arrow", marker_size="med")
        else:
            g.line(sx, sy, ex, ey, stroke=color, stroke_width=width, dash=dash)
        return ((sx + ex) / 2.0, (sy + ey) / 2.0)

    mid_x = (x1 + x2) / 2.0
    mid_y = (y1 + y2) / 2.0
    cpx = mid_x + nx * curve
    cpy = mid_y + ny * curve

    sdx, sdy = cpx - x1, cpy - y1
    sd = max(1e-3, math.hypot(sdx, sdy))
    sx = x1 + (sdx / sd) * r1
    sy = y1 + (sdy / sd) * r1

    edx, edy = x2 - cpx, y2 - cpy
    ed = max(1e-3, math.hypot(edx, edy))
    ex = x2 - (edx / ed) * (r2 + (end_pad if arrow else 0.0))
    ey = y2 - (edy / ed) * (r2 + (end_pad if arrow else 0.0))

    d_str = f"M {sx:.1f} {sy:.1f} Q {cpx:.1f} {cpy:.1f} {ex:.1f} {ey:.1f}"
    g.path(
        d_str, fill="none", stroke=color, stroke_width=width, dash=dash,
        marker_end="arrow" if arrow else None, marker_size="med",
    )
    lx = 0.25 * sx + 0.5 * cpx + 0.25 * ex
    ly = 0.25 * sy + 0.5 * cpy + 0.25 * ey
    return (lx, ly)


def self_loop_in(
    g,
    cx: float,
    cy: float,
    r: float,
    angle_deg: float,
    *,
    loop_r: float = 34.0,
    spread_deg: float = 28.0,
    color: str = C.PRIMARY,
    width: float = 2.2,
    dash: Optional[str] = None,
) -> Tuple[float, float]:
    """Draw a smooth self-loop arc leaving and re-entering circle rim with arrow."""
    a0 = math.radians(angle_deg)
    a1 = math.radians(angle_deg - spread_deg)
    a2 = math.radians(angle_deg + spread_deg)
    sx = cx + r * math.cos(a1)
    sy = cy + r * math.sin(a1)
    ex = cx + (r + 2.5) * math.cos(a2)
    ey = cy + (r + 2.5) * math.sin(a2)
    cp1x = cx + (r + loop_r * 1.45) * math.cos(a1 - 0.14)
    cp1y = cy + (r + loop_r * 1.45) * math.sin(a1 - 0.14)
    cp2x = cx + (r + loop_r * 1.45) * math.cos(a2 + 0.14)
    cp2y = cy + (r + loop_r * 1.45) * math.sin(a2 + 0.14)
    d = f"M {sx:.1f} {sy:.1f} C {cp1x:.1f} {cp1y:.1f} {cp2x:.1f} {cp2y:.1f} {ex:.1f} {ey:.1f}"
    g.path(d, fill="none", stroke=color, stroke_width=width, dash=dash, marker_end="arrow", marker_size="med")
    lx = cx + (r + loop_r * 1.25) * math.cos(a0)
    ly = cy + (r + loop_r * 1.25) * math.sin(a0)
    return (lx, ly)


def code_walk_slide(
    idx: int,
    slug: str,
    kicker: str,
    title: str,
    code_lines: Sequence[str],
    start_ln: int,
    file_title: str,
    hl_lines: Sequence[int],
    top_num: str,
    top_tone: str,
    top_title: str,
    top_bullets: Sequence[str],
    bot_num: str,
    bot_tone: str,
    bot_title: str,
    bot_bullets: Sequence[str],
    callout: str,
    callout_tone: str = "sky",
    code_w: float = 700.0,
    size_px: float = 17.5,
    line_h_px: float = 24.5,
) -> None:
    """Golden code walkthrough layout: spacious left code box + stacked right dual cards + callout."""
    s = base_content(idx, kicker, title)
    code_y = 144.0
    code_h = C.add_code_box(
        s, f"code-{idx}", 64.0, code_y, code_w, code_lines,
        title=file_title, hl_lines=hl_lines, size_px=size_px,
        line_h_px=line_h_px, head_h=34.0, pad_y=10.0, start_ln=start_ln,
    )
    rx = 64.0 + code_w + 22.0
    rw = 1216.0 - rx
    col_h = max(416.0, min(468.0, code_h))
    top_h = round(col_h * 0.52, 0)
    bot_y = code_y + top_h + 16.0
    bot_h = col_h - top_h - 16.0
    with s.group(f"walk-top-{idx}", bounds=C.Rect(rx, code_y, rw, top_h)) as g:
        C.add_card_in(g, rx, code_y, rw, top_h, tone="white", radius=14, accent_left=C.TONES[top_tone]["strong"])
        C.add_badge_title_row_in(g, rx + 20, code_y + 14, rw - 40, top_num, top_title, tone=top_tone, r=16, title_size=19.5)
        C.add_bullets_in(g, rx + 20, code_y + 56, rw - 38, top_bullets, size=16.5, bullet_color=C.TONES[top_tone]["strong"], line_h=24.0, space_after=8.0)
    with s.group(f"walk-bot-{idx}", bounds=C.Rect(rx, bot_y, rw, bot_h)) as g:
        bt = bot_tone if bot_tone in ("amber", "sky", "mint", "pink", "violet") else "white"
        C.add_card_in(g, rx, bot_y, rw, bot_h, tone=bt, radius=14, accent_left=C.TONES[bot_tone]["strong"])
        C.add_badge_title_row_in(g, rx + 20, bot_y + 14, rw - 40, bot_num, bot_title, tone=bot_tone, r=16, title_size=19.5)
        C.add_bullets_in(g, rx + 20, bot_y + 56, rw - 38, bot_bullets, size=16.5, bullet_color=C.TONES[bot_tone]["strong"], line_h=24.0, space_after=8.0, code_color=C.TONES[bot_tone]["text"])
    call_y = max(code_y + code_h, bot_y + bot_h) + 14.0
    call_h = min(56.0, 658.0 - call_y)
    if call_h >= 40.0:
        C.add_callout(s, f"walk-tip-{idx}", 64.0, call_y, 1152.0, call_h, callout, tone=callout_tone, size=17.5)
    save_slide(s, idx, slug)
