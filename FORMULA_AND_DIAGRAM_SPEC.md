# CinnamoFan 公式排版、推导美学与矢量箭头零缺陷规范（长期执行手册）

> **用途**：本文件是 [PPTX_DESIGN_SPEC.md](PPTX_DESIGN_SPEC.md) 的**强制配套规范**，专门根治以下三大历史顽疾：
> 1. **公式与数学符号显示怪异、缺字回落、上下标拼凑感重**；
> 2. **有向图 / 流程图箭头重叠、穿透节点、或导出后“只剩线段看不见箭头”**；
> 3. **公式推导过程纯文字堆砌、不对齐、不美观，缺乏教材级视觉层次**。
>
> **适用范围**：本规范同时约束**所有新建讲次**与**历史讲次（`Pre-01`–`55`）的回溯精修**，必须与 CinnamoFan 天空浅蓝白体系（`#F8FBFF` / `#FFFFFF` / `#4A90E2` / `#1B3550` + 7 大语义色）100% 协调统一。

---

## 0. 根因诊断：为什么之前会出现这些问题？

在 `ppt-master` v8.3.0 插件内部，**原生数学公式引擎（OMML）是完整内置的**（见 `references/native-formula.md` 与 `svg_slide.py` 的 `Slide.formula()`），但在我们此前的管线里出现了 3 个断层：

| 痛点现象 | 真实根因 | 本规范根治方案 |
| --- | --- | --- |
| 数学符号奇怪 / 方块 / 缺字 | 把 `⌈ ⌉ ⌊ ⌋ ¬ ∨ ∧ ⊕ ∑ ∫ √` 等裸写进普通文本，但 `Hiragino Sans GB` 对这些字形支持不全或基线错位 | **分级制**：简单变量用普通文本，一切结构化/特殊符号全部升级为 `ppt-master` **原生 LaTeX → OMML**（`Cambria Math`） |
| 导出 PPTX 后公式变回扁平文字 / 字体被改掉 | `cinnamo_svg.py` 的 `normalize_macos_pptx()` 会把所有 run 强行刷成 `Hiragino Sans GB`/`Menlo`，连带误伤原生 OMML 所需的 `Cambria Math` | 改造 `normalize_macos_pptx()` 与 `verify.py`，**保护 `<a14:m>` / `<m:oMath>` 子树**并合法放行 `Cambria Math` |
| PDF 预览公式退化为纯文本 | `export_svg_pdf.py` 直接渲染 SVG 的 `<text>` 回退预览，未接入 KaTeX 渲染器 | 在 `export_svg_pdf.py` 的 `_wrap_html()` 中接入**离线 KaTeX**，与 PPTX 原生 OMML 共享同一份 `latex` 源码 |
| 箭头“只剩线段” | 圆节点盖住了箭头尖（回退距离不足）、线太短、或 `marker_size="sm"` 在小字号缩放后箭翼过小 | 统一 `marker_size="med"/"lg"` + 精确圆缘回退公式 `end_trim = r + 5 + stroke_width` + 最小净杆长守卫 |
| 箭头重叠 / 穿透节点 | 双向边共线直连、非相邻边直接直线穿过中间圆节点 | 强制法向量平行偏移或**二次贝塞尔弧线绕行** + 节点圆距检测 |
| 推导过程丑陋、难读 | 多步代数变形被硬塞进无序列表 `• ` 或纯文本段落，没有 `=` 对齐与关键项着色 | 建立 **5 大标准推导版式原型**（横幅、左式右注阶梯、解剖图、分段转移、等价对照） |

---

## 第一部分：数学公式与符号分级规范

严格对齐 `ppt-master` 插件的 [`references/native-formula.md`](file:///Users/wuwei/.gemini/config/plugins/ppt-master/skills/ppt-master/references/native-formula.md) 契约，按复杂度分为三级：

### 1.1 三级公式选型矩阵

| 级别 | 适用内容 | 书写与渲染方式 | 导出 PPTX 形态 | 导出 PDF 形态 |
| :---: | :--- | :--- | :--- | :--- |
| **Level 0**<br>极简符号 | 单个变量 `n`, `x`, `i`、数组 `a[i]`、简单复杂度 `O(n log n)`、ASCII 比较 `<=`, `>=`, `!=`、简单上下标 `10^{9}`, `dp_{i,j}` | 普通 SVG 文本 + 现有 `^{...}` / `_{...}` 原生 `baseline` | 普通可编辑 `<a:r>`（`Hiragino Sans GB` / `Menlo`） | 普通矢量文字 |
| **Level 1**<br>行内公式 | 行内分式 `\frac{a}{b}`、根号 `\sqrt{n}`、上下取整 `\lfloor \log_2 n \rfloor` / `\lceil x \rceil`、逻辑/集合 `\neg, \lor, \land, \in, \notin, \subseteq, \oplus, \neq, \le, \ge` | `<tspan data-pptx-inline-formula="LATEX">可读预览</tspan>`（无外层 `$`） | 原生可编辑 **`<m:oMath>`**（`Cambria Math`） | **离线 KaTeX** 行内矢量排版 |
| **Level 2**<br>独立块公式 | 求和 `\sum`、连乘 `\prod`、极限 `\lim`、组合数 `\binom{n}{m}`、矩阵 `\begin{pmatrix}`、分段函数 `\begin{cases}`、多行推导 `\begin{aligned}`、带分数的独立等式 | `svg_slide.py` 原生 **`s.formula(id, latex, x, y, w, h, size=..., color=..., align=...)`** | 原生可编辑 **`<m:oMathPara>`**（`Cambria Math`） | **离线 KaTeX** 独立块矢量排版 |

> **绝对红线**：
> 1. **禁止裸写缺字/易歪符号**：正文中严禁直接裸写 `⌈ ⌉ ⌊ ⌋ ¬ ∨ ∧ ⊕ ⊗ ∑ ∏ ∫ ∬ √ ≠ ≡ ≈ ↔ ⇒ ⟺ ∤ ∈ ∉ ⊆ ∪ ∩ ∀ ∃`。凡出现这些符号，一律升级为 **Level 1** 或 **Level 2** 原生 LaTeX！
> 2. **禁止在公式中夹带未转义中文**：`s.formula()` 内仅放纯数学表达式；说明性中文必须放在右侧标注栏或公式下方说明框中。
> 3. **下标/上标内严禁用 `\text{...}`，一律用 `\mathrm{...}`**：实测 `\text{pre}` 会在 OMML 中生成 `<m:nor m:val="on"/>`，导致 PowerPoint 按 100% 原始字号渲染下标（`a_{\text{pre}}` 巨化错位）；`\mathrm{pre}` 生成 `<m:sty m:val="p"/>`，自动按 ~70% 正确缩小。
> 4. **禁止用 PNG 位图或网页截图冒充公式**：必须 100% 为原生可编辑 OMML（PPTX）+ 矢量 KaTeX（PDF）。
> 5. **禁止残留原始 LaTeX 源码**：不得出现裸露的 `\frac`、`_{`、`^{`、`$`。

### 1.2 防复发硬性守卫（实测踩坑总结）

1. **OMML 下标/上标自动兜底**：`cinnamo_svg.py` 的 `normalize_macos_pptx()` 会遍历 `<m:sub>`、`<m:sup>`、`<m:lim>`，凡发现 `<m:nor .../>` 一律强制替换为 `<m:sty m:val="p"/>`；`verify.py` Check 12 直接拦截任何残留。
2. **公式盒宽高硬底线（绝不溢出、绝不重合）**：
   - 含 `\sum` / `\prod` / `\frac` 的单行块公式：盒高 **`h >= 68 px`**（封面/紧排下限 `66 px`），上下与邻近标题/胶囊净空 **`>= 10–12 px`**；
   - 多行 `\begin{aligned}` 推导块：**严禁**塞进窄三栏（`w < 460 px`）；左侧有图示时改用右侧宽栏 **3 张水平阶梯卡（`w >= 680 px`）**，避免水平撑爆与大片纵向空白；
   - `export_svg_pdf.py` 严禁静默大幅缩字：若任意块公式缩放系数 **`scale < 0.92`**，立即报错中断导出并打印实际尺寸与盒尺寸。
3. **投影清晰大字号标准**：独立块公式默认 **`22–26 px`**（紧凑 2×2 / 速查卡 **`>= 20–22 px`**，绝不 `< 19 px`）；正文/要点优先 **`18–20 px`**。
4. **自动化全套流水线与 Check 15–16 守卫**：后续批量修改讲次统一调用 `python3 scripts/ppt_master_projects/run_pipeline.py <project_dir> <out_stem>`，单命令自动串行执行 `build_slides.py` → `svg_quality_checker.py` → `svg_to_pptx.py --quick-generate` → `normalize_macos_pptx()` → `verify.py`（**Checks 1–16**）→ `export_svg_pdf.py`（含 KaTeX `scale >= 0.92` 与水平 `10 px` 留白硬拦截）。
5. **圆圈内文字与图形留白铁律（Check 16）**：
   - 有标号数字时**只写纯数字**（如 `1`，严禁 `问1`、`5★`、`1(c=1)`）；
   - 需要写中文时**最多 1 个汉字**（如 `树`、`图`，严禁把 `起点`/`终点`/`态 i` 塞进圆圈）；
   - 圆圈内文字宽度 **`<= 1.55 × r`**；胶囊/小框内单行文字左右至少各留 **`>= 5 px`** 净空；块公式渲染宽 **`<= box_w - 10 px`**，严禁任何文字贴边或溢出。
6. **LaTeX 公式美观性自动检查（Check 16）**：块公式内严禁出现 ASCII `<=`、`>=`、`!=`、`->`、`=>`、`*`（乘号），以及未转义裸函数名（`max`、`min`、`log`、`gcd`、`lcm`、`floor`、`ceil`、`sum`、`prod` 必须用标准 LaTeX 命令如 `\max`、`\log`、`\lfloor`、`\sum`）。

### 1.3 行内公式（Level 1）垂直留白硬规则

- `ppt-master` 校验器按**解析后的 LaTeX 原生高度**（而非扁平预览高度）计算行盒包络。
- 包含分式 `\frac`、根号 `\sqrt`、上下标求和 `\sum` 的行内公式：
  - 所在列表/段落行距至少放宽到 **`1.55–1.75`**；
  - 若行内放不下或导致上下行拥挤，**立即拆为独立一行 Level 2 `s.formula()` 块**。

### 1.3 常用算法竞赛 LaTeX 写法速查（兼容 Microsoft 365 OMML 与 KaTeX）

```latex
% 分式与组合数
\frac{a + b}{2}                    \binom{n}{m} = \frac{n!}{m!(n - m)!}

% 取整与根号
\lfloor \log_2 n \rfloor           \lceil \frac{n}{B} \rceil           \sqrt{n}

% 求和、连乘与取模
\sum_{i=1}^{n} a_i \pmod{M}        \prod_{p \mid n} \left(1 - \frac{1}{p}\right)

% 逻辑、集合与位运算（严禁裸写 ¬ ∨ ∧ ⊕）
\neg A \to B                       A \lor B                            A \land B
x \in S                            u \oplus v                          \text{dist}(u, v)

% 分段转移（DP / 边界）
dp_{i,j} = \begin{cases}
0, & i = 0 \\
\max(dp_{i-1,j},\; dp_{i-1,j-w_i} + v_i), & j \ge w_i
\end{cases}

% 多行等号对齐推导
\begin{aligned}
T(n) &= 2T(n/2) + O(n) \\
     &= O(n \log n)
\end{aligned}
```

### 1.4 底层管线 3 项必须同步升级的工程契约

> 在开始“往前修改”历史讲次之前，必须先完成以下 3 处公共脚本升级（一次升级，全套 120 讲永久受益）：

1. **`scripts/ppt_master_projects/cinnamo_svg.py`（保护 OMML 字体）**
   - 在 `normalize_macos_pptx()` 中注册 XML 命名空间：
     `m = "http://schemas.openxmlformats.org/officeDocument/2006/math"` 与 `a14 = "http://schemas.microsoft.com/office/drawing/2010/main"`。
   - 遍历所有文本 run 时，**严格跳过** `<a14:m>`、`<m:oMath>`、`<m:oMathPara>` 子树，禁止将公式内的 `Cambria Math` 强行改写回 `Hiragino Sans GB` 或 `Menlo`。
   - 同时保留非公式区域原有的双字体白名单与 `spAutoFit` 清除逻辑。

2. **`scripts/ppt_kit/verify.py`（新增 Check 12：OMML 原生公式守卫）**
   - **Check 2（字体白名单）升级**：普通文本框依然严格限定 `{"Hiragino Sans GB", "Menlo"}`；`<m:oMath>` / `<m:oMathPara>` 节点内部合法放行 `Cambria Math`。
   - **Check 10（字形覆盖）升级**：跳过 `<m:oMath>` 子树（由 Office 原生数学字体负责渲染，不再用 `Hiragino Sans GB.ttc` cmap 误报）。
   - **新增 Check 12（OMML 结构与零泄漏）**：
     - 确认 `<m:oMathPara>` 下恰好包含一个有效 `<m:oMath>`；
     - 确认全课件普通文本与 `<m:t>` 内均**零残留**未编译 LaTeX 命令（如 `\frac`, `\sum`, `\begin{`, `\end{`, `\neg`, `\lfloor`）；
     - 确认公式块边界不越过 `x ∈ [64, 1216], y ∈ [138, 656]`。

3. **`scripts/ppt_master_projects/export_svg_pdf.py`（PDF 离线 KaTeX 矢量渲染）**
   - 在 `_wrap_html()` 中加载本地离线 KaTeX CSS/JS（或仓库内静态资源，不依赖外网 CDN，保证离线稳定）。
   - 在 `page.set_content()` 后执行一段轻量 JS 扫描：
     - 将每个 `<g data-pptx-replace-with="formula">` 中的 `<metadata type="application/json">` 解析出 `latex` / `font_size` / `color` / `align`，在绝对定位叠加层中用 `katex.render(..., { displayMode: true, throwOnError: true })` 渲染并隐藏原扁平 `<text>` 预览；
     - 将每个 `<tspan data-pptx-inline-formula="...">` 替换为对应坐标的 `katex.render(..., { displayMode: false, throwOnError: true })` 行内矢量排版。
   - **验证指标**：`throwOnError: true` 确保任意写错的 LaTeX 当场报错拦截，绝不静默导出丑陋文本！

---

## 第二部分：公式推导美学版式体系（5 大标准原型）

所有公式推导页继续使用 **CinnamoFan 天空浅蓝白**底色与圆角卡片基因，杜绝“黑板式密密麻麻纯白字”。

### 2.1 五大标准版式原型

#### 原型 A：核心定理 / 结论横幅（Formula Hero Banner）
- **适用**：开篇抛出核心公式、母题闭式解、复杂定理结论。
- **结构**：全宽或半宽浅色圆角卡（`radius = 14`, `tone = "sky"` 或 `"mint"`, 左 `5 px` 强色竖条）→ 居中大号 Level 2 `s.formula()`（`size = 24–28 px`, `#1B3550`）→ 下方 1 行简明中文直觉解读（`17 px`, `#526A85`）。
- **留白**：公式上下净空各 `>= 18 px`。

#### 原型 B：左式右注推导阶梯（Aligned Derivation Ladder，62% : 38%）
- **适用**：2–6 步代数/复杂度/数学期望/组合推导。**严禁**再把多步推导写成无序列表 `• `！
- **左侧（`w ≈ 700 px`）**：白卡包裹单块 `s.formula()`，使用 `\begin{aligned} ... \end{aligned}` 让所有 `=` / `\le` / `\iff` **严格垂直对齐**。每步行距充裕（等价 `line-height >= 1.8`）。
- **右侧（`w ≈ 428 px`）**：与左侧每一行**水平中心线对齐**的「编号圆徽标（`r = 14`）+ 简短推理依据胶囊（如“交换求和顺序”“代入诱导假设”“裂项相消”）」。
- **局部着色**：仅对“本步发生变形的关键项”使用 `\textcolor{HEX}{...}` 标色，引导视线秒懂变化位置。

#### 原型 C：公式解剖图（Formula Anatomy）
- **适用**：解释复杂转移方程、期望公式、贡献法通式、容斥通式每一项的含义。
- **结构**：居中大号 `s.formula()` → 上方/下方以细矢量引导线（`1.4 px`, `#74B4FA` 或对应语义色）指向各个子表达式 → 末梢挂载圆角小标签胶囊（白底浅描边，如“左端可选起点数”“单次贡献权重”“冲突去重修正项”）。

#### 原型 D：分段函数与状态转移卡（Cases & Recurrence Card）
- **适用**：DP 状态转移、递归基与递推式、分段费用函数、数位 DP 边界。
- **结构**：强制使用 `\begin{cases} ... \end{cases}` 排版所有分支（左侧表达式，右侧 `, & \text{条件}`），右侧搭配 1 张边界自检小卡或状态依赖示意箭头。

#### 原型 E：前后等价对照推导卡（Before → After / Wrong vs Right）
- **适用**：展示「暴力表达式 → 优化后表达式」「原式 → 移项后等价式（如 0-1 分数规划）」「错误式 → 正确式」。
- **结构**：左卡（`tone = "slate"` 或 `"pink"`，暴力/错解公式）→ 居中粗矢量箭头（`2.8 px` + 简短变换名胶囊，如“两边同乘分母移项”）→ 右卡（`tone = "mint"`，化简后公式 + 复杂度徽标 `O(n^2) → O(n)`）。

### 2.2 公式配色克制铁律

| 语义角色 | 精确 HEX | 使用约束 |
| --- | :---: | :--- |
| 公式默认主色 | `#1B3550` | 占整条公式 **75%–90%** 面积，保证沉稳耐看 |
| 主焦点 / 当前高亮项 | `#2563EB` | 对齐 `sky` 语义 |
| 正确结果 / 优化收益 / 保留项 | `#047857` | 对齐 `mint` 语义 |
| 消去项 / 冲突项 / 反例错误项 | `#BE2E6B` | 对齐 `pink` 语义 |
| 辅助代换 / 第二集合 / 参数 | `#6D28D9` | 对齐 `violet` 语义 |

> 单条推导公式同时使用的彩色高亮**不超过 2 种**；其余一律保持 `#1B3550`。

---

## 第三部分：矢量图与箭头零缺陷硬规则

彻底消灭「箭头重叠」「箭杆穿过节点」「导出后只剩线段看不见箭头」三类低级错误。

### 3.1 箭头可见性硬标准（杜绝“只剩线段”）

1. **禁止使用 `marker_size="sm"`**：所有有向边、流程箭头、推导箭头一律使用：
   - 常规图边：`stroke_width = 2.4 px`，`marker_end="arrow"`，`marker_size="med"`；
   - 强调主路径 / 跨卡流转箭头：`stroke_width = 2.8–3.2 px`，`marker_end="arrow"`，`marker_size="lg"`。
2. **精确圆缘回退公式（严禁箭头尖刺进圆内被遮挡）**：
   设起点圆心 `(x1, y1)`、终点圆心 `(x2, y2)`、圆半径 `r`、欧氏距离 `d = hypot(x2 - x1, y2 - y1)`，单位方向向量 `(ux, uy) = ((x2 - x1) / d, (y2 - y1) / d)`：
   ```python
   start_trim = r + 3.0
   end_trim = r + 5.0 + stroke_width  # 给三角箭头留出完整净空，绝不被圆边吞掉！
   sx, sy = x1 + ux * start_trim, y1 + uy * start_trim
   ex, ey = x2 - ux * end_trim,   y2 - uy * end_trim
   ```
   > 对于矩形流程框的连线，同样向外回退 **`4–6 px`**，绝不让箭头尖埋进矩形边框或圆角里。
3. **最小可见箭杆长度**：
   - 两圆节点圆心间距必须满足 **`d >= 2 * r + 48 px`**（确保可见净箭杆 + 箭头的总长度 `>= 36 px`）；
   - 如果空间紧张，优先**缩小圆半径 `r`** 或**扩大画布横向跨度**，绝不允许把箭头挤成 10 px 的小短棍。
4. **导出 OpenXML 强制校验**：
   每条有向边的 `<a:ln>` 中必须显式存在 `<a:tailEnd type="triangle" w="med|lg" len="med|lg"/>`，**严禁出现退化为普通直线的无头箭头**。
5. **弯曲有向边严禁裸写无 `marker-end` 的 `<path>`**：
   在任何有向图（DAG / 状态转移图 / 流程图）中，弯曲弧线（`Q` / `C` / `A`）必须显式设置 `marker_end="arrow"`（`marker_size="med"` 或 `"lg"`），且终点须沿切线方向回退 `r + 5 + stroke_width` 离开目标圆边；由 `verify.py` **Check 14b** 自动拦截。

### 3.2 零重叠与零穿刺硬规则（杜绝箭头打架与穿过节点）

1. **双向边 / 平行重边强制分离（严禁共线直线）**：
   只要同一对节点间存在 **2 条及以上**的边（例如 `u → v` 且 `v → u`，或重边 `e2` 与 `e4`）：
   - **方法 1（推荐，短边适用）**：法向量平行偏移——计算垂直单位向量 `(-uy, ux)`，两条边分别向两侧偏移 **`±9 px`**；
   - **方法 2（视觉更佳，图论教学首选）**：二次贝塞尔弧线 `Q(mx, my)`——控制点沿法向量偏移 **`±24..36 px`**，两端切线自然进出圆缘，箭头互不干扰。
2. **第三方节点绕行规则（严禁穿刺）**：
   对于任意边 `u → v` 与任意非端点节点 `w`（圆心 `(wx, wy)`，半径 `r`）：
   - 若点 `w` 到线段 `u-v` 的最短距离 **`< r + 10 px`**，**严禁画直线**！
   - 必须改用向外侧弯曲的二次贝塞尔弧线（偏移量 `>= 1.6 × r + 18 px`），确保弧线与 `w` 圆缘之间留出 **`>= 12 px`** 净空。
3. **边标签与边权避让规则**：
   - 边权/说明文字**严禁裸字直接压在线上**；
   - **方案 A**：沿法向量偏移 **`>= 14 px`** 放置到外侧空白区域；
   - **方案 B（交叉密集时推荐）**：放入白底浅描边圆角小胶囊（`fill="#FFFFFF"`, `stroke="#D6E6F8"`, `rx=6`, 上下左右内边距 `>= 4 px`）悬浮于线段中点（或弧线 `t = 0.5` 处）。
4. **严格三层 Z 序**：
   1. **底层**：背景分组框、辅助虚线、坐标系/网格底板；
   2. **中层**：所有连接线、弧线、有向箭头；
   3. **顶层**：节点圆形、流程卡片、边权胶囊、文字标注。

### 3.3 后续必加的 4 项自动化几何体检（并入 `verify.py`）

后续升级 `verify.py` 时，对每一页 SVG / PPTX 图形执行以下 4 项自动拦截：

1. **无头箭头守卫**：检查所有声明为 `arrow` / 有向图的连接线，确认 `<a:tailEnd type="triangle">` 真实存在。
2. **共线重叠守卫**：任意两条边若起止方向相反或重合且距离 `< 4 px`、重叠长度占比 `> 80%`，立即报错并指出节点对。
3. **穿透节点守卫**：任意非端点圆节点圆心到线段最短距离 `< r + 6 px`，立即报错。
4. **过短箭杆守卫**：任意有向边起止端点净距 `< 28 px`，立即报错。

---

## 第四部分：历史课件“往前修改”分批执行 SOP

当开始系统性升级已有 60 讲课件（`Pre-01`–`55`）时，严格按以下 **4 步顺序**推进，保证投入产出比最高且绝不返工：

1. **第 0 步：一次性升级 3 个公共基础设施（全套共享）**
   - 升级 `scripts/ppt_master_projects/cinnamo_svg.py`（OMML 跳过保护 + 统一升级 `draw_graph()` 支持双向边弧线分离与精确圆缘回退 + 封装 `add_derivation_ladder()` 等 5 大推导原型助手函数）；
   - 升级 `scripts/ppt_master_projects/export_svg_pdf.py`（接入本地离线 KaTeX 渲染）；
   - 升级 `scripts/ppt_kit/verify.py`（放行 OMML 内 `Cambria Math` + 新增 Check 12 OMML 守卫 + 新增 4 项箭头几何体检）。
2. **第一批（公式收益最高）：数论 / 组合 / 概率 / 思维讲次**
   - 优先改造：`28`、`29`、`30`、`40`、`46`、`49`、`50`、`35`（三分与分数规划）、`48`（数位 DP）。
   - 重点把所有推导页改造成「左式右注推导阶梯 / 公式解剖图 / `cases` 分段卡」，彻底消灭纯文本公式。
3. **第二批（箭头收益最高）：图论 / 搜索 / 树上算法讲次**
   - 优先改造：`19`、`20`、`21`、`22`、`33`、`44`、`45`、`51`、`52`、`53`、`54`、`55`。
   - 重点修复双向边重叠、边穿透第三方节点、小箭头看不清问题（例如 `53` 讲第 3 页前向边绕行 `2` 号点、`51` 讲 `floor(log_2 n)` 升级为真 `\lfloor \log_2 n \rfloor`、`54` 讲 `!A` 升级为真 `\neg A`）。
4. **第三批（全面统一收官）：DP / 数据结构 / 基础与先导篇**
   - 其余讲次按需扫描缺字符号与箭头几何体检，凡触发新校验报错的页面逐一升级至 100% 绿灯。
   - **每批验收铁律**：`build_slides.py` → `svg_quality_checker.py` → `svg_to_pptx.py` → `normalize_macos_pptx()` → `verify.py`（含 Check 12 与几何体检全绿）→ `export_svg_pdf.py`（KaTeX `throwOnError: true`）→ 内置 `read_file` 高清静默目视抽检（严禁启动 PowerPoint GUI / LibreOffice）。
