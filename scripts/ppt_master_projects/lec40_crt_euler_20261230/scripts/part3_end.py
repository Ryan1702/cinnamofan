"""Part 3 (Slides 22–28): Comparison, Pitfalls, Contest Tips, Stage 4 Halfway Recap & Preview."""

from __future__ import annotations

import cinnamo_svg as C
import common as M
from svg_slide import Rect


def slide_22_crt_summary() -> None:
    s = M.make_slide(22, "09 · 全景对比", "同余工具箱全景选型：遇题 3 秒定方案")
    with s.group("s22-tbl", bounds=Rect(64, 152, 1152, 316)) as g:
        C.add_table_in(
            g, 64, 152, 1152, 316,
            headers=["定理 / 算法", "适用前提", "核心用途", "复杂度"],
            rows=[
                ["费马小定理", "m 为质数且 gcd(a, m)=1", "求逆元 / 指数模 m-1", "O(log m)"],
                ["标准 CRT", "模数两两互质", "一次拼装多条同余方程", "O(n log M)"],
                ["exCRT", "任意正整数模数", "滚动合并并判无解", "O(n log M)"],
                ["扩展欧拉定理", "任意 a, m（无需互质）", "超大指数/指数塔降幂", "O(√m + |b|)"],
            ],
            col_widths=[2.1, 2.8, 3.1, 2.0],
            header_size=18.5,
            cell_size=18.0,
            aligns=["center", "center", "center", "center"],
            row_tones=["slate", "sky", "violet", "mint"],
        )
    with s.group("s22-tip", bounds=Rect(64, 488, 1152, 92)) as g:
        C.add_card_in(g, 64, 488, 1152, 92, tone="violet", radius=14, accent_left="#8B5CF6")
        C.add_rich_text_in(g, 90, 488, 1100, "经典进阶组合：**指数塔 `a^(b^{c}) mod m`**（如 P4139《上帝与集合的正确用法》）→ 递归套扩展欧拉定理 `f(m) = qpow(2, f(φ(m)) + φ(m), m)`，仅 **`O(log m)` 层**就收束到 `m = 1`！", size=18.0, color=C.TEXT, valign="middle", box_h=92, leading=1.35)
    C.add_callout(s, "s22-call", 64, 598, 1152, 56, "顺手悟透：第 28、29、40 三讲已拼成「数论同余完整体系」，未来第 49 讲 Lucas 与第 71 讲 exLucas 都建立于此！", tone="violet", size=18.5)
    M.save_slide(s, 22, "crt_summary")


def slide_23_pitfalls1() -> None:
    s = M.make_slide(23, "10 · 结构化避坑 (1/2)", "四大高频翻车现场：互质误判与乘法爆 ll")
    with s.group("s23-p1", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "1", "非互质模数强套标准 CRT / 费马小定理",
            [
                ("触发原因", "忽略 gcd(m1, m2) > 1\n或模数并非质数", "slate"),
                ("错误写法", "qpow(M/m[i], m[i]-2)\n直接套用 CRT", "pink"),
                ("正确写法", "合数逆元用 exgcd\n不互质改用 exCRT", "mint"),
                ("自检口诀", "非质数禁费马\n不互质必 exCRT", "amber"),
            ],
        )
    with s.group("s23-p2", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "2", "CRT / exCRT 连乘溢出 long long（变负）",
            [
                ("触发原因", "10^{18} × 10^{18} = 10^{36}\n远超 ll 上限 9×10^{18}", "slate"),
                ("错误写法", "ans += r * s * Mi;\nmod = mod * m / g;", "pink"),
                ("正确写法", "(__int128)r * s * Mi\nmod = mod / g * m;", "mint"),
                ("自检口诀", "两数相乘上 __int128\n求 lcm 先除后乘", "amber"),
            ],
        )
    C.add_callout(s, "s23-call", 64, 598, 1152, 56, "排查神器：若 CRT 输出了一个奇怪的大负数或错了一点点，99% 是中间乘法爆了 `long long`！", tone="pink", size=19.0)
    M.save_slide(s, 23, "pitfalls1")


def slide_24_pitfalls2() -> None:
    s = M.make_slide(24, "10 · 结构化避坑 (2/2)", "四大高频翻车现场：指数降幂与 m = 1 边界")
    with s.group("s24-p3", bounds=Rect(64, 152, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 152, 1152, 206, "3", "扩展欧拉定理 b < φ(m) 时误加 φ(m)",
            [
                ("触发原因", "不互质时 b 尚在柄部\n误套 b%φ(m) + φ(m)", "slate"),
                ("错误写法", "b = (b % phi) + phi;\n(无条件直接加 phi!)", "pink"),
                ("正确写法", "if (b >= phi) big=1;\nif (big) b += phi;", "mint"),
                ("自检口诀", "big 标记只置不消\n满 phi 才加 phi", "amber"),
            ],
        )
    with s.group("s24-p4", bounds=Rect(64, 376, 1152, 206)) as g:
        C.add_pitfall_row_in(
            g, 64, 376, 1152, 206, "4", "qpow 未判 m = 1 或试除 φ(m) 漏 if (m > 1)",
            [
                ("触发原因", "mod 1 任意数都应为 0\n或遗漏大质因子", "slate"),
                ("错误写法", "ll ret = 1;\n(结尾忘 if m > 1)", "pink"),
                ("正确写法", "ll ret = 1 % m;\nif (m > 1) ret=ret/m*(m-1);", "mint"),
                ("自检口诀", "快速幂初值 1 % m\n试除结尾查 m > 1", "amber"),
            ],
        )
    C.add_callout(s, "s24-call", 64, 598, 1152, 56, "顺手验算：`getPhi(7)` 如果漏掉 `if (m > 1)` 会返回 `7` 而不是正确的 `6`！", tone="amber", size=19.0)
    M.save_slide(s, 24, "pitfalls2")


def slide_25_contest_tips() -> None:
    s = M.make_slide(25, "11 · 赛制实战", "OI / ICPC / CF 三大舞台数论实战策略")
    with s.group("s25-cols", bounds=Rect(64, 152, 1152, 422)) as g:
        specs = [
            ("tabler-outline/trophy", "OI（NOIP / 省选）", "sky", [
                "遇到非质数模数求组合数，靠 **CRT/exCRT 拆质因子幂**（第 71 讲 exLucas）",
                "遇到「`a^(b^{c})` 指数塔」秒写扩展欧拉递归",
                "谨记 `exgcd` 判无解和 `__int128` 防止丢部分分",
            ]),
            ("tabler-outline/scale", "ICPC / CCPC 区域赛", "violet", [
                "团队模板只需放一份稳健的 **exCRT**，互质非互质通吃",
                "若题目禁 `__int128`（极少见），改写龟速乘 `mul(a, b, mod)`",
                "关注 `φ(φ(...(m)))` 在 `2 log m` 步内必衰减到 `1`！",
            ]),
            ("tabler-outline/bolt", "Codeforces / AtCoder", "mint", [
                "CF 常用 CRT 解决多周期事件同步相遇问题（如齿轮/交通灯）",
                "AtCoder 常把 `φ(m)` 筛与莫比乌斯反演结合考 GCD 求和",
                "遇极大指数 `b` 时先判是否与 `m` 互质，再用欧拉降幂",
            ]),
        ]
        cw = (1152 - 36) / 3.0
        for i, (ic, tt, tn, items) in enumerate(specs):
            x = 64 + i * (cw + 18)
            C.add_card_in(g, x, 152, cw, 422, tone="white", radius=16, accent_top=C.TONES[tn]["strong"])
            by = M.icon_card_header(g, x + 20, 174, cw - 40, ic, tt, tone=tn, title_size=19.5)
            C.add_bullets_in(g, x + 20, by + 16, cw - 40, items, size=18.5, bullet_color=C.TONES[tn]["strong"], space_after=16)
    C.add_callout(s, "s25-call", 64, 596, 1152, 56, "顺手彩蛋：`φ` 迭代衰减极快 — 即使 `m = 10^{9}`，反复套 `φ` 不到 **35 次**就掉到 `1`！", tone="sky", size=19.0)
    M.save_slide(s, 25, "contest_tips")


def slide_26_hw_stage4_half() -> None:
    s = M.make_slide(26, "12 · Stage 4 半程碑", "第 31–40 讲成长回顾 & 第 40 讲刷题阶梯")
    with s.group("s26-l", bounds=Rect(64, 152, 560, 326)) as g:
        by = M.card_with_badge(g, 64, 152, 560, 326, "√", "Stage 4 前半程已达成（31–40）", tone="mint", accent_top="#10B981")
        C.add_bullets_in(g, 88, by + 6, 512, [
            "**31–35**：反悔贪心 · 折半/IDA* · 分层图 · 大模拟对拍 · 三分/分数规划",
            "**36–37**：权值树/动态开点/树上二分 · 扫描线/二维数点",
            "**38–39**：换根 DP/树背包/基环树 · 0-1 Trie",
            "**40**：CRT / exCRT · 欧拉函数 · 扩展欧拉降幂",
        ], size=17.5, bullet_color="#10B981", space_after=12)
    with s.group("s26-r", bounds=Rect(644, 152, 572, 326)) as g:
        C.add_card_in(g, 644, 152, 572, 326, tone="white", radius=16, accent_top=C.PRIMARY)
        C.add_badge_title_row_in(g, 668, 166, 524, "练", "本讲课后刷题阶梯", tone="sky", r=17, title_size=21.5)
        C.add_table_in(
            g, 666, 222, 528, 240,
            headers=["层级", "推荐题目", "核心练法"],
            rows=[
                ["核心", "洛谷 P1495《曹冲养猪》", "CRT + __int128"],
                ["核心", "洛谷 P4777《EXCRT》", "exgcd 滚动合并"],
                ["核心", "洛谷 P5091《扩展欧拉定理》", "big 标记降幂"],
                ["拔高", "洛谷 P4139《上帝与集合》", "递归指数塔降幂"],
            ],
            col_widths=[1.1, 3.2, 2.5],
            header_size=17.5,
            cell_size=17.0,
            aligns=["center", "start", "start"],
            row_tones=["sky", "violet", "mint", "amber"],
        )
    with s.group("s26-nav", bounds=Rect(64, 498, 1152, 78)) as g:
        C.add_flow_node_in(g, 64, 498, 340, 78, "第 39 讲（已完成）", subtitle="0-1 Trie 与位运算综合", tone="slate")
        C.add_arrow_in(g, 414, 537, 464, 537, color=C.PRIMARY, width=2.8)
        C.add_flow_node_in(g, 474, 498, 340, 78, "第 40 讲（半程碑完成）", subtitle="CRT · exCRT · 欧拉定理", tone="mint")
        C.add_arrow_in(g, 824, 537, 874, 537, color="#8B5CF6", width=2.8)
        C.add_flow_node_in(g, 884, 498, 332, 78, "第 41–50 讲（下半程）", subtitle="构造 · 交互 · 博弈 · 期望", tone="violet")
    C.add_callout(s, "s26-call", 64, 598, 1152, 56, "CinnamoFan · C++ 算法竞赛课程 —— Stage 4 半程达成！下一讲正式破壁：构造、不变量与极端原理！", tone="violet", size=18.5)
    M.save_slide(s, 26, "hw_stage4_half")


def build_part3() -> None:
    slide_22_crt_summary()
    slide_23_pitfalls1()
    slide_24_pitfalls2()
    slide_25_contest_tips()
    slide_26_hw_stage4_half()
