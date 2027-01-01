"""Part 2 (Slides 17-27): Recursive Descent Parsing & AST Module."""

from __future__ import annotations

import cinnamo_svg as C
import common as M


def build_s17_rd_why() -> None:
    s = M.base_content(17, "02 · 递归下降", "表达式求值痛点：为什么双栈易错")
    with s.group("rdw-l", bounds=C.Rect(64, 150, 562, 414)) as g:
        C.add_card_in(g, 64, 150, 562, 414, tone="pink", radius=16, accent_left=C.TONES["pink"]["strong"])
        C.add_badge_title_row_in(g, 86, 170, 518, "×", "手写双栈（调度场）常见翻车", tone="pink", r=18, title_size=21.5)
        C.add_bullets_in(g, 88, 224, 512, [
            "**一元负号灾难**：`-(3+4)`、`3*-2`、`--5` 里 `-` 到底是减号还是负号？需要额外状态位判断。",
            "**优先级表易写反**：左结合/右结合、`>=` 还是 `>`，一不小心把 `10-3-2` 算成 `9`。",
            "**括号弹出漏检查**：遇到 `)` 弹栈时忘记同时判空或忘记弹出对应的 `(`。",
            "**代码难扩展**：未来想加乘方 `^` 或函数 `max(a, b)`，双栈几乎要重写。",
        ], size=18.0, bullet_color=C.TONES["pink"]["strong"], line_h=26.5, space_after=11.0, code_color=C.TONES["pink"]["text"])

    with s.group("rdw-r", bounds=C.Rect(654, 150, 562, 414)) as g:
        C.add_card_in(g, 654, 150, 562, 414, tone="mint", radius=16, accent_left=C.TONES["mint"]["strong"])
        C.add_badge_title_row_in(g, 676, 170, 518, "√", "递归下降：让调用栈替你管括号", tone="mint", r=18, title_size=21.5)
        C.add_bullets_in(g, 678, 224, 512, [
            "**文法即代码**：每一条产生式直接对应一个 12 行左右的函数，读完文法就能盲打。",
            "**优先级天然分层**：低优先级函数调用高优先级函数，绝不会写反先后顺序。",
            "**负号自动区分**：二元减号在 `parseExpr` 处理；一元负号只在 `parseFactor` 出现！",
            "**左结合零难度**：用 `while` 循环不断吃同级运算符，天然计算 `((10-3)-2)`。",
        ], size=18.0, bullet_color=C.TONES["mint"]["strong"], line_h=26.5, space_after=11.0, code_color=C.TONES["mint"]["text"])

    C.add_callout(s, "rdw-tip", 64, 586, 1152, 62, "核心洞见：计算机最擅长维护栈——直接用 **C++ 函数调用栈** 替代你手写的 `stack<char>`！", tone="sky", size=18.5)
    M.save_slide(s, 17, "rd_why")


def build_s18_rd_grammar() -> None:
    s = M.base_content(18, "02 · 递归下降", "三层 BNF 文法锁死运算优先级")
    layers = [
        ("第 1 层 · 最低优先级", "expr → term { (+ | -) term }", "parseExpr()", "加减法：先算左右 term，再左结合循环累加。", "sky"),
        ("第 2 层 · 中间优先级", "term → factor { (* | /) factor }", "parseTerm()", "乘除法：先算左右 factor，天然抢在加减前完成。", "mint"),
        ("第 3 层 · 最高优先级", "factor → number | '(' expr ')' | '-' factor", "parseFactor()", "原子层：多位数、括号内递归 expr、一元负号。", "violet"),
    ]
    y0, h, gap = 152.0, 120.0, 26.0
    for i, (lv, rule, fn, desc, tone) in enumerate(layers):
        cy = y0 + i * (h + gap)
        with s.group(f"bnf-{i}", bounds=C.Rect(64, cy, 1152, h)) as g:
            C.add_card_in(g, 64, cy, 1152, h, tone="white", radius=16, accent_left=C.TONES[tone]["strong"])
            C.add_chip_in(g, 88, cy + 20, 212, 34, lv, tone=tone, size=16.0)
            C.add_rich_text_in(g, 88, cy + 68, 466, desc, size=17.5, color=C.TEXT_SUB)
            # Rule box on right (wide enough for single-line factor BNF!)
            g.rect(564, cy + 22, 444, 76, rx=12, fill=C.TONES[tone]["fill"], stroke=C.TONES[tone]["border"], stroke_width=1.4)
            C.add_rich_text_in(g, 572, cy + 22, 428, rule, size=16.0, bold=True, color=C.TONES[tone]["text"], align="center", valign="middle", box_h=76, latin_font=C.F_CODE)
            # Corresponding function pill
            C.add_arrow_in(g, 1012, cy + 60, 1036, cy + 60, color=C.TONES[tone]["strong"], width=2.2)
            C.add_chip_in(g, 1040, cy + 40, 156, 40, f"`{fn}`", tone=tone, size=16.0)
        if i < 2:
            with s.group(f"bnf-arr-{i}", bounds=C.Rect(790, cy + h, 180, gap)) as g:
                C.add_arrow_in(g, 808, cy + h + 2, 808, cy + h + gap - 2, color=C.PRIMARY, width=2.2)
                C.add_rich_text_in(g, 822, cy + h, 120, "调用下层", size=16.0, color=C.TEXT_MUTED, valign="middle", box_h=gap)

    C.add_callout(s, "bnf-tip", 64, 588, 1152, 60, "记忆口诀：**越底层的函数优先级越高**！括号之所以最高，是因为 `factor` 把 `'(' expr ')'` 包回顶层。", tone="amber", size=18.5)
    M.save_slide(s, 18, "rd_grammar")


def build_s19_rd_ast() -> None:
    s = M.base_content(19, "02 · 语法树图解", "3 + 4 × (2 - 1) 抽象语法树 AST")
    with s.group("ast-card", bounds=C.Rect(64, 144, 760, 428)) as g:
        C.add_card_in(g, 64, 144, 760, 428, tone="white", radius=16)
        C.add_chip_in(g, 86, 162, 260, 32, "输入：3 + 4 * (2 - 1)", tone="sky", size=16.0)

        # AST nodes: (cx, cy, r, op_label, val_tag, tone)
        n_plus = (344.0, 240.0)
        n_3 = (196.0, 356.0)
        n_mul = (516.0, 356.0)
        n_4 = (408.0, 480.0)
        n_sub = (636.0, 480.0)
        n_2 = (568.0, 520.0)  # wait adjust vertically so leaves have clean height!

        # Cleaner vertical spacing inside y=200..550:
        n_plus = (340.0, 232.0)
        n_3 = (190.0, 338.0)
        n_mul = (500.0, 338.0)
        n_4 = (394.0, 444.0)
        n_sub = (610.0, 444.0)
        n_2 = (534.0, 524.0)
        n_1 = (686.0, 524.0)

        # Edges first (below circles)
        for a, b, col in [
            (n_plus, n_3, C.PRIMARY), (n_plus, n_mul, C.PRIMARY),
            (n_mul, n_4, C.TONES["mint"]["strong"]), (n_mul, n_sub, C.TONES["mint"]["strong"]),
            (n_sub, n_2, C.TONES["violet"]["strong"]), (n_sub, n_1, C.TONES["violet"]["strong"]),
        ]:
            M.rim_line(g, a[0], a[1], 30, b[0], b[1], 27, color=col, width=2.5, arrow=False)

        # Dashed grouping halo around (2 - 1)
        g.rect(488, 404, 244, 154, rx=16, fill="none", stroke=C.TONES["violet"]["strong"], stroke_width=1.6, dash="6,4")
        M.pill_in(g, 704, 412, "括号子树", w=92, h=24, tone="violet", size=16.0)

        # Nodes
        C.add_graph_node_in(g, *n_plus, 30, "+", tone="sky", size=24.0)
        C.add_graph_node_in(g, *n_3, 27, "3", tone="white", size=21.0)
        C.add_graph_node_in(g, *n_mul, 30, "*", tone="mint", size=24.0)
        C.add_graph_node_in(g, *n_4, 27, "4", tone="white", size=21.0)
        C.add_graph_node_in(g, *n_sub, 28, "-", tone="violet", size=24.0)
        C.add_graph_node_in(g, *n_2, 24, "2", tone="white", size=19.0)
        C.add_graph_node_in(g, *n_1, 24, "1", tone="white", size=19.0)

        # Evaluated return-value pills (strictly offset beside nodes, zero overlap!)
        M.pill_in(g, n_plus[0] + 74, n_plus[1], "= 7", w=58, h=26, tone="sky", size=16.5)
        M.pill_in(g, n_mul[0] + 74, n_mul[1], "= 4", w=58, h=26, tone="mint", size=16.5)
        M.pill_in(g, n_sub[0] - 74, n_sub[1] - 4, "= 1", w=58, h=26, tone="violet", size=16.5)

    # Right explanation card
    with s.group("ast-side", bounds=C.Rect(846, 144, 370, 428)) as g:
        C.add_card_in(g, 846, 144, 370, 428, tone="white", radius=16, accent_top=C.TONES["mint"]["strong"])
        C.add_badge_title_row_in(g, 866, 166, 330, "√", "自底向上求值顺序", tone="mint", r=17, title_size=20.0)
        C.add_bullets_in(g, 866, 220, 326, [
            "**Step 1**：最先抵达叶子 `2` 和 `1`，在括号子树 `-` 算出 **`1`**。",
            "**Step 2**：返回上层 `*`，用 `4 * 1` 算出 **`4`**。",
            "**Step 3**：返回根 `+`，用 `3 + 4` 得到最终答案 **`7`**！",
        ], size=17.5, bullet_color=C.TONES["mint"]["strong"], line_h=25.5, space_after=12.0)
        g.rect(866, 404, 330, 1.2, fill=C.LINE, stroke="none")
        C.add_rich_text_in(g, 866, 420, 330, "对应树层级 = 函数层级", size=17.5, bold=True, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 866, 454, 330, "• 蓝 `+` → `parseExpr()`\n• 绿 `*` → `parseTerm()`\n• 紫框 → `parseFactor()` 递归", size=17.0, color=C.TEXT_SUB, leading=1.42)

    C.add_callout(s, "ast-tip", 64, 590, 1152, 58, "我们根本不用把 AST 节点真的 `new` 出来——函数**边解析边返回值**，就是对语法树的后序遍历！", tone="sky", size=18.0)
    M.save_slide(s, 19, "rd_ast")


def build_s20_rd_stack() -> None:
    s = M.base_content(20, "02 · 调用栈展开", "递归下降调用栈与游标 pos 推进")
    # Top strip: input character array with indices
    chars = ["3", "+", "4", "*", "(", "2", "-", "1", ")"]
    idxs = [str(i) for i in range(9)]
    tones = ["white", "sky", "white", "mint", "violet", "white", "violet", "white", "violet"]
    with s.group("st-arr", bounds=C.Rect(64, 144, 1152, 108)) as g:
        C.add_card_in(g, 64, 144, 1152, 108, tone="white", radius=14)
        C.add_rich_text_in(g, 88, 160, 200, "共享全局字符串 `s`", size=17.0, bold=True, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 88, 192, 210, "游标 `pos` 只进不退！", size=16.5, color=C.TEXT_SUB)
        C.add_array_strip_in(g, 330, 180, chars, cell_w=72, cell_h=48, gap=10, tones=tones, indices=idxs, index_size=16.0, val_size=19.0)

    # Bottom: indented call stack trace bars
    frames = [
        (0, "parseExpr()", "pos=0", "读左 term=3，吃 '+'，调右 term", "sky", "返回 7"),
        (1, "parseTerm()", "pos=2", "读左 factor=4，吃 '*'，调右 factor", "mint", "返回 4"),
        (2, "parseFactor()", "pos=4", "见到 '('，跳过 '('，递归调用 expr", "violet", "返回 1"),
        (3, "parseExpr()", "pos=5", "读 2，吃 '-'，读 1，算出 2-1", "sky", "返回 1"),
        (4, "跳过 ')'", "pos=8", "pos++ 消费右括号，帧弹出", "amber", "pos=9"),
    ]
    with s.group("st-frames", bounds=C.Rect(64, 270, 1152, 304)) as g:
        C.add_card_in(g, 64, 270, 1152, 304, tone="white", radius=16)
        C.add_rich_text_in(g, 88, 282, 400, "调用栈深度变化（右移 = 压栈一层）", size=17.0, bold=True, color=C.TEXT_SUB)
        fy = 318.0
        for depth, fn, pstr, desc, tone, ret in frames:
            fx = 88.0 + depth * 56.0
            fw = 1104.0 - depth * 56.0
            tn = C.TONES[tone]
            g.rect(fx, fy, fw, 42, rx=10, fill=tn["fill"], stroke=tn["strong"], stroke_width=1.4)
            C.add_chip_in(g, fx + 10, fy + 7, 152, 28, fn, tone="white", size=16.0)
            C.add_rich_text_in(g, fx + 174, fy, 84, pstr, size=16.0, bold=True, color=tn["text"], valign="middle", box_h=42, latin_font=C.F_CODE)
            C.add_rich_text_in(g, fx + 264, fy, max(120, fw - 380), desc, size=16.5, color=C.TEXT, valign="middle", box_h=42)
            C.add_chip_in(g, fx + fw - 108, fy + 7, 98, 28, ret, tone=tone, size=16.0)
            fy += 49.0

    C.add_callout(s, "stk-tip", 64, 592, 1152, 58, "时间复杂度 **O(n)**：虽然函数互相递归，但每个字符最多被 `pos++` 消费 **一次**，绝不重复扫描！", tone="mint", size=18.5)
    M.save_slide(s, 20, "rd_stack")


def build_s21_rd_edge() -> None:
    s = M.base_content(21, "02 · 边界剖析", "一元负号、括号与空格跳过边界")
    cards = [
        ("1", "violet", "一元负号递归", "`-parseFactor()`", [
            "`--5` → `-(-5)` = **`5`**。",
            "`-(3 + 4)` → `-(7)` = **`-7`**。",
            "`3 * -2` → `3 * (-2)` = **`-6`**。",
            "写在 `parseFactor` 开头，天然高优先级！",
        ]),
        ("2", "sky", "连续减法左结合", "`while` 而非递归右侧", [
            "`10 - 3 - 2` 必须等于 `(10 - 3) - 2 = 5`。",
            "若写成 `val - parseExpr()` 会变成 `10 - (3 - 2) = 9`（右结合大错！）。",
            "`while` 循环把每次结果滚入 `val`。",
        ]),
        ("3", "amber", "空格与 unsigned char", "`skipSpace()` 到处调", [
            "每次读符号、左括号、右括号前均调 `skipSpace()`。",
            "`isdigit((unsigned char)s[pos])` 防负字节 UB。",
            "用 `getline(cin, s)` 整行读取含空格表达式。",
        ]),
    ]
    cw, gap = 368.0, 24.0
    for i, (num, tone, title, tag, bullets) in enumerate(cards):
        cx = 64.0 + i * (cw + gap)
        with s.group(f"rde-{i}", bounds=C.Rect(cx, 150, cw, 416)) as g:
            C.add_card_in(g, cx, 150, cw, 416, tone="white", radius=16, accent_top=C.TONES[tone]["strong"])
            C.add_badge_title_row_in(g, cx + 20, 172, cw - 40, num, title, tone=tone, r=17, title_size=21.0)
            C.add_chip_in(g, cx + 20, 224, cw - 40, 36, tag, tone=tone, size=16.5)
            C.add_bullets_in(g, cx + 20, 282, cw - 38, bullets, size=17.5, bullet_color=C.TONES[tone]["strong"], line_h=26.0, space_after=11.0, code_color=C.TONES[tone]["text"])
    C.add_callout(s, "rde-tip", 64, 588, 1152, 60, "最隐蔽的坑：把 `parseTerm`/`parseExpr` 写成右递归，会瞬间毁掉减法和除法的**左结合性**！", tone="pink", size=18.5)
    M.save_slide(s, 21, "rd_edge")


def build_s22_rd_code_1() -> None:
    M.code_walk_slide(
        22, "rd_code_1", "02 · 表达式求值", "源码 (1/5)：全局状态与 skipSpace",
        M.RD_CODE[0:11], 1, "rd_eval.cpp", [4, 5, 6, 9],
        "1", "sky", "前向声明与全局游标",
        [
            "`ll parseExpr();` 必须提前声明，因为 `parseFactor` 遇到 `'('` 会回调它。",
            "全局 `s` 与 `pos` 让所有函数零拷贝共享同一条读取游标。",
        ],
        "!", "amber", "防御性细节",
        [
            "使用 `typedef long long ll;` 防止中间乘积溢出 32 位 `int`。",
            "同时跳过空格 `' '` 与制表符 `'\\t'`，兼容各类评测格式。",
        ],
        "写 `pos < (int)s.size()` 避免无符号 `size_t` 与 `int` 混比产生 `-Werror` 警告！",
        "sky", code_w=788.0, size_px=16.5, line_h_px=27.5,
    )


def build_s23_rd_code_2() -> None:
    M.code_walk_slide(
        23, "rd_code_2", "02 · 表达式求值", "源码 (2/5)：parseNumber 多位数字",
        M.RD_CODE[11:21], 12, "rd_eval.cpp", [15, 17, 18],
        "1", "mint", "霍纳法则累计整数",
        [
            "初始 `val = 0`，每遇到一个数字字符就执行 `val = val * 10 + (s[pos] - '0')`。",
            "遇到非数字（空格、运算符、右括号或末尾）自动停下。",
        ],
        "!", "amber", "实测追踪：\"123+4\"",
        [
            "`pos=0`: `'1'` → `val = 1`, `pos=1`",
            "`pos=1`: `'2'` → `val = 12`, `pos=2`",
            "`pos=2`: `'3'` → `val = 123`, `pos=3`（停在 `'+'`）",
        ],
        "强转 `(unsigned char)s[pos]` 是 C++ 调用 `<cctype>` 中 `isdigit` 的安全铁律。",
        "mint", code_w=760.0, size_px=16.5, line_h_px=28.0,
    )


def build_s24_rd_code_3() -> None:
    s = M.base_content(24, "02 · 表达式求值", "源码 (3/5)：parseFactor 负号与括号")
    C.add_code_box(
        s, "rd-c3-l", 64, 146, 520, M.RD_CODE[21:30],
        title="rd_eval.cpp (L22-L30)", hl_lines=[25, 28],
        size_px=17.0, line_h_px=28.5, head_h=34.0, pad_y=12.0, start_ln=22,
    )
    C.add_code_box(
        s, "rd-c3-r", 608, 146, 608, M.RD_CODE[30:40],
        title="rd_eval.cpp (L31-L40)", hl_lines=[33, 35, 36, 39],
        size_px=17.0, line_h_px=28.5, head_h=34.0, pad_y=12.0, start_ln=31,
    )
    with s.group("rd-c3-n", bounds=C.Rect(64, 514, 1152, 134)) as g:
        C.add_card_in(g, 64, 514, 560, 134, tone="violet", radius=14, accent_left=C.TONES["violet"]["strong"])
        C.add_rich_text_in(g, 86, 528, 516, "分支一：一元负号 `return -parseFactor();`", size=18.0, bold=True, color=C.TONES["violet"]["text"])
        C.add_rich_text_in(g, 86, 564, 516, "因为调用自身，所以 `--5`、`---5`、`-(2+3)`、`3*-4` 全部一次通吃，零特判！", size=17.0, color=C.TEXT, leading=1.38)
        C.add_card_in(g, 656, 514, 560, 134, tone="sky", radius=14, accent_left=C.TONES["sky"]["strong"])
        C.add_rich_text_in(g, 678, 528, 516, "分支二：括号子表达式 `parseExpr()`", size=18.0, bold=True, color=C.PRIMARY_DARK)
        C.add_rich_text_in(g, 678, 564, 516, "消费 `'('` → 求完整 `expr` → 跳过空格 → 消费 `')'`；分支三兜底读数字。", size=17.0, color=C.TEXT, leading=1.38)
    M.save_slide(s, 24, "rd_code_3")


def build_s25_rd_code_4() -> None:
    s = M.base_content(25, "02 · 表达式求值", "源码 (4/5)：parseTerm 乘除层")
    C.add_code_box(
        s, "rd-c4-l", 64, 146, 560, M.RD_CODE[40:50],
        title="rd_eval.cpp (L41-L50)", hl_lines=[43, 44, 49, 50],
        size_px=17.5, line_h_px=28.5, head_h=34.0, pad_y=12.0, start_ln=41,
    )
    C.add_code_box(
        s, "rd-c4-r", 656, 146, 560, M.RD_CODE[50:60],
        title="rd_eval.cpp (L51-L60)", hl_lines=[52, 53, 55, 57],
        size_px=17.5, line_h_px=28.5, head_h=34.0, pad_y=12.0, start_ln=51,
    )
    with s.group("rd-c4-n", bounds=C.Rect(64, 514, 1152, 134)) as g:
        C.add_callout_in(g, 64, 514, 1152, 124,
            "为什么遇到非 `'*'` / `'/'`（例如 `'+'`、`'-'`、`')'`）时**只 `break` 不执行 `pos++`**？\n"
            "因为那个字符属于**上层** `parseExpr()` 或括号匹配逻辑——留给外层去消费，各层边界严丝合缝！",
            tone="mint", size=18.0, align="center",
        )
    M.save_slide(s, 25, "rd_code_4")


def build_s26_rd_code_5() -> None:
    s = M.base_content(26, "02 · 表达式求值", "源码 (5/5)：parseExpr 与主函数")
    C.add_code_box(
        s, "rd-c5-l1", 64, 144, 560, M.RD_CODE[60:71],
        title="rd_eval.cpp (L61-L71)", hl_lines=[63, 68, 71],
        size_px=16.5, line_h_px=19.2, head_h=26.0, pad_y=6.0, start_ln=61,
    )
    C.add_code_box(
        s, "rd-c5-l2", 64, 398, 560, M.RD_CODE[71:80],
        title="rd_eval.cpp (L72-L80)", hl_lines=[73, 75, 77],
        size_px=16.5, line_h_px=18.2, head_h=26.0, pad_y=6.0, start_ln=72,
    )
    C.add_code_box(
        s, "rd-c5-r", 656, 144, 560, M.RD_CODE[80:93],
        title="rd_eval.cpp (L81-L93)", hl_lines=[85, 87, 90],
        size_px=17.5, line_h_px=23.5, head_h=30.0, pad_y=8.0, start_ln=81,
    )
    # Right side bottom card matching left code height nicely
    with s.group("rd-c5-card", bounds=C.Rect(656, 502, 560, 92)) as g:
        C.add_card_in(g, 656, 502, 560, 92, tone="amber", radius=14, accent_left=C.TONES["amber"]["strong"])
        C.add_rich_text_in(g, 678, 514, 516, "空行过滤（L88-89）", size=17.5, bold=True, color=C.TONES["amber"]["text"])
        C.add_rich_text_in(g, 678, 542, 516, "多行输入若遇全空行，`skipSpace()` 后跳过，防输出 `0`。", size=16.5, color=C.TEXT, leading=1.2)

    C.add_callout(s, "rd-c5-tip", 64, 610, 1152, 46, "整份求值器共 93 行、零指针、零手写栈，考场 8 分钟即可稳稳写完！", tone="sky", size=17.5)
    M.save_slide(s, 26, "rd_code_5")


def build_s27_rd_verify() -> None:
    s = M.base_content(27, "02 · 实测验证", "递归下降求值器编译与边界实测")
    with s.group("rv-hdr", bounds=C.Rect(64, 144, 1152, 46)) as g:
        C.add_card_in(g, 64, 144, 1152, 46, tone="mint", radius=10, border_w=1.2)
        C.add_rich_text_in(g, 84, 144, 1112, "编译命令：`g++-15 -std=c++17 -O2 -Wall -Wextra -Werror rd_eval.cpp`   →   **0 警告 · 0 错误**", size=17.5, color=C.TONES["mint"]["text"], align="center", valign="middle", box_h=46, code_color=C.TONES["mint"]["text"])

    with s.group("rv-tbl", bounds=C.Rect(64, 208, 1152, 362)) as g:
        C.add_card_in(g, 64, 208, 1152, 362, tone="white", radius=16)
        C.add_table_in(
            g, 84, 224, 1112, 330,
            ["测试表达式", "实测输出", "覆盖边界能力"],
            [
                ["`3 + 4 * (2 - 1)`", "`7`", "乘除优先级 + 括号"],
                ["`--5`", "`5`", "连续一元负号递归"],
                ["`-(3 + 4) * 2`", "`-14`", "括号前整体取负"],
                ["`100 / (5 - 10) + 7`", "`-13`", "负数整除（向零截断）"],
                ["`  ( 10 - 2 ) * ( 3 + -1 ) `", "`16`", "前后多余空格 + 乘负号"],
            ],
            [440, 200, 472], header_size=18.5, cell_size=17.5,
            aligns=["start", "center", "center"],
            row_tones=[None, "violet", "pink", "amber", "mint"], head_h=46,
        )
    C.add_callout(s, "rv-tip", 64, 590, 1152, 58, "拓展作业：只需再加一层 `parsePow()`（**右递归**），就能立刻支持右结合乘方 `2 ^ 3 ^ 2 = 512`！", tone="sky", size=18.0)
    M.save_slide(s, 27, "rd_verify")


def build_part2() -> None:
    build_s17_rd_why()
    build_s18_rd_grammar()
    build_s19_rd_ast()
    build_s20_rd_stack()
    build_s21_rd_edge()
    build_s22_rd_code_1()
    build_s23_rd_code_2()
    build_s24_rd_code_3()
    build_s25_rd_code_4()
    build_s26_rd_code_5()
    build_s27_rd_verify()
