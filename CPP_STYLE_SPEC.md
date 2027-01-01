# WYF（CinnamoFan）C++ 代码风格与排版规范（通用 AI 执行手册）

> **用途**：本文件是完全独立、跨工作区、跨 AI 的 **C++ 代码风格唯一规范**。把本文件放到任意工作区并指示「严格按 `CPP_STYLE_SPEC.md` 编写代码」，任何 AI 模型都必须 **100% 原样复刻** 以下代码排版、大括号、空格、命名、存图、I/O 与语言克制习惯，不得擅自套用 Google / LLVM / K&R 风格或“顺手美化”。
>
> **统计基准**：本规范提炼自以下三处一手资料：
> 1. 黄金标杆：用户 Vim `=` 格式化后的 [`线段树.cpp`](file:///Users/wuwei/Downloads/rush/模板/线段树.cpp)（93 行）；
> 2. 仓库全量 95 篇算法模板（`docs/algorithms/`）实测画像：**792 / 792** 处 Allman 大括号、**222 / 222** 处函数间零空行、**239 : 4** 使用 `i++` 而非 `++i`；
> 3. 用户在对话中补充的全部硬性要求（Vim `=` 空格、函数间不空行、朴素易懂 C++17、不炫技、图论三种存图均可）。

---

## 1. AI 强制执行协议

1. **禁止擅自改风格**：无论输出完整程序还是核心片段，均不得把 `{` 放回行尾、不得在函数之间插入空行、不得把 4 空格改成 2 空格或 Tab。
2. **禁止擅自“升级语法”**：默认写**朴素、直观、零基础学生也能读懂的 C++17**，不要强行换成 lambda、结构化绑定或花哨模板。
3. **以黄金范例为最高裁决**：若任何细节存在歧义，一律以第 9 节原样嵌入的 `线段树.cpp` 为准。

---

## 2. 文件顶部标准骨架与声明顺序

所有完整 C++ 程序严格按以下 **7 层顺序**自上而下排布，层间**不留多余空行**：

1. **万能头文件**：`#include <bits/stdc++.h>`（91/95 模板统一使用）
2. **宏定义常量**：
   - `#define Maxn 100000`（首字母大写 `Maxn`、`Maxm`）
   - `#define INF 0x3f3f3f3f`（`int` 级）或 `#define INF 0x3f3f3f3f3f3f3f3f`（`ll` 级）
3. **命名空间**：`using namespace std;`
4. **类型别名**：需要 64 位整数时固定写 `typedef long long ll;`（**不要**写 `using ll = long long;`）
5. **全局数组与结构体**：
   - `ll a[Maxn + 5];`
   - `struct node` + 左大括号另起一行 + 成员 + `} t[Maxn << 2];`
6. **辅助函数**：`init`、`add`、`pushup`、`pushdown`、`build`、`update`、`query`、`dfs`、`bfs` 等（**函数之间零空行**）
7. **主函数**：`int main()`，末尾**显式 `return 0;`**

---

## 3. 核心排版铁律：Allman 大括号 + Vim `=` 空格 + 函数间不空行

### 3.1 缩进与大括号（100% Allman 风格）

- **缩进**：严格使用 **4 个半角空格**（严禁 Tab，严禁 2 空格）。
- **左大括号 `{`**：函数、结构体、`if`、`else`、`for`、`while` 的 `{` **必须单独占一行**，与对应头部左对齐。
- **`else` 换行**：`else` 单独占一行，紧跟在上一块 `}` 的下一行。
- **单行简单体**：只有 1 条简单语句时优先省略 `{}` 并缩进 4 空格，例如：
  ```cpp
  if (!t[u].tag)
      return;
  for (int i = 1; i <= n; i++)
      cin >> a[i];
  ```
  多条语句、嵌套需要对称或容易引发 `else` 悬挂歧义时，统一加 Allman `{}`。
- **函数之间绝不空行**：上一个函数或结构体的顶层 `}` 之后，**下一行紧接**下一个函数的返回类型或 `int main()`（仓库 222 处顶层 `}` 全部 0 空行）。函数内部同样保持紧凑，不插装饰空行。

### 3.2 Vim `=` 精确空格细则（逐项对照表）

| 语法位置 | 规则 | 正确示例 | 错误示例 |
| --- | --- | --- | --- |
| 控制关键字与 `(` | **留 1 个空格** | `if (L <= mid)`、`for (int i = 1; i <= n; i++)`、`while (m--)` | `if(L<=mid)`、`for(int i=1;...)` |
| 函数名与 `(` | **无空格** | `pushup(u)`、`query(u << 1, L, R)`、`scanf("%d", &n)` | `pushup (u)` |
| 二元/赋值/比较/逻辑/位/流运算符 | **两侧各留 1 个空格** | `a + b`、`u << 1 | 1`、`L <= t[u].l && t[u].r <= R`、`cin >> l >> r;`、`cout << ans << '\n';` | `a+b`、`i<=n`、`cin>>n;`、`t[u].sum+=v;` |
| 一元运算符与操作数 | **无空格** | `!t[u].tag`、`i++`、`m--`、`++tot`、`-dis[to[i]]`、`&n` | `! t[u].tag`、`i ++` |
| 圆括号/方括号内侧 | **无空格** | `(l + r) >> 1`、`t[u].sum`、`a[i]` | `( l + r )`、`a[ i ]` |
| 逗号 `,` 与 `for` 内分号 `;` | **前无空格，后留 1 个空格** | `int l, r;`、`build(u << 1, l, mid);`、`for (int i = 1; i <= n; i++)` | `int l,r;`、`build(1,1,n);` |
| 嵌套模板右尖括号 | **直接写 `>>`**（C++17） | `priority_queue<pair<int, int>> q;`、`vector<pair<int, pair<int, int>>> v;` | 不必刻意写成 `> >` |
| 聚合初始化花括号 | **紧贴内侧，逗号后空格** | `t[u] = {l, r, a[l], 0};` | `t[u] = { l,r,a[l],0 };` |
| 注释前与 `//` 后 | **留 1 个空格**（教学/说明注释） | `int mid = (l + r) >> 1; // 区间中点` | `int mid=(l+r)>>1;//区间中点` |

---

## 4. 真实命名词典与避撞名铁律

归纳自全部 95 篇模板（括号内为高频出现次数，优先沿用这些熟悉的名字）：

| 类别 | 首选命名习惯 |
| --- | --- |
| **规模宏** | `Maxn`、`Maxm`、`INF`（首字母大写，**不要**混用 `MAXN` 或 `const int N`） |
| **结构体** | `node`（线段树/通用结点）、`matrix`（矩阵），定义时顺手声明全局数组 `} t[Maxn << 2];` |
| **常用函数名** | `init`（40）、`add`（37）、`dfs`（13）、`dfs1`/`dfs2`（各 9）、`tarjan`（8）、`query`（5）、`bfs`/`pushup`/`build`/`insert`/`exgcd`（各 4）、`spfa`/`pushdown`/`inv`/`lowbit`/`ask`（各 3）、`path`/`dij`/`lca`/`dinic`/`cal`/`Find`/`KM`（各 2） |
| **区间与临时变量** | 查询目标区间用大写 `L, R`；当前区间/双指针用小写 `l, r`；中点用 `mid`；临时值用 `tmp`；函数累计返回值用 `ret` 或 `ans`；操作编号用 `op`；边计数用 `tot` 或 `cnt` |
| **高频数组名** | 通用：`a[], b[], p[], h[], ans[], cnt[], flag[], vis[]`；图论：`head[], to[], nex[], w[], dis[], pre[]`；树上：`dep[], siz[], son[], fa[], dfn[], low[]`；数据结构：`t[], tr[], c[], ch[][]`；字符串：`s[], t[], nx[]`；DP：`dp[], f[], w[], v[], W` |

### C++17 `using namespace std;` 强制防撞名表

| 严禁使用的名字 | 冲突来源 | 强制替代名 |
| --- | --- | --- |
| `find(...)` | `std::find` | **`Find(...)`** |
| `next[...]` | `std::next` | **`nex[...]`**（前向星）或 **`nx[...]`**（KMP） |
| `fmin[...]` / `fmax[...]` | `<cmath>` `std::fmin` / `std::fmax` | **`dpMin[...]` / `dpMax[...]`** |
| `y1` | POSIX `<cmath>` 贝塞尔函数 | **`yy1` / `row1`** |
| `hash[...]` | `std::hash` | **`hs[...]` / `h[...]`** |

---

## 5. 数组定义、下标与初始化习惯

1. **全局静态数组优先**：自动清零、不爆栈、访问快。容量统一写成 **`Maxn + 5`** / **`Maxm + 5`**（预留 5 个防越界缓冲）；线段树固定 **`Maxn << 2`**（4 倍空间）。
2. **下标习惯**：**默认优先 `1-indexed`**（`for (int i = 1; i <= n; i++)`）；在 0 起点更顺手的场景（如读入字符串/排序数组）可用 `0-indexed`（`for (int i = 0; i < n; i++)`），同一文件内保持清晰一致、不混乱。
3. **初始化方式**：
   - `memset(head, -1, sizeof(head));`（前向星 `-1` 哨兵版）
   - `memset(vis, 0, sizeof(vis));`
   - `memset(dis, 0x3f, sizeof(dis));`（或搭配 `INF = 0x3f3f3f3f`）
   - **多测大数据量注意**：类似 Trie / 链式前向星，严禁在多测循环里反复 `memset` 整个大数组，改为只清空本次用到的 `0..tot` / `1..n`。

---

## 6. 图论存图三大允许范式

按题目规模与讲解清晰度，以下 **3 种存图方式均可自由选用**：

### 范式 A：链式前向星（个人模板最常用主力）
```cpp
int head[Maxn + 5], to[Maxm + 5], nex[Maxm + 5], w[Maxm + 5], tot;
void init()
{
    memset(head, -1, sizeof(head));
    tot = 0;
}
void add(int x, int y, int z)
{
    to[++tot] = y;
    nex[tot] = head[x];
    w[tot] = z;
    head[x] = tot;
}
// 遍历 x 的出边：
// for (int i = head[x]; i != -1; i = nex[i])
```
> 若不调用 `init()` 而依赖全局 `head` 默认 0 哨兵，则遍历写 `for (int i = head[u]; i; i = nex[i])`；无向图边数组务必开 `2 * Maxm + 5`。

### 范式 B：`vector` 邻接表（教学与代码清爽首选）
```cpp
struct node
{
    int to, w;
};
vector<node> g[Maxn + 5];
// 加边：g[u].push_back({v, w});
// 无权图直接：vector<int> g[Maxn + 5];
```

### 范式 C：邻接矩阵（稠密图 / Floyd 专用）
```cpp
int g[Maxn + 5][Maxn + 5];
// 重边处理：g[u][v] = min(g[u][v], w);
```

---

## 7. 输入输出（I/O）习惯

支持以下两套标准写法，**严禁在解绑同步后混用**：

1. **现代 `cin / cout` 流写法（对齐 `线段树.cpp` 标杆，教学首选）**：
   - 大数据量在 `main()` 开头加：
     ```cpp
     ios::sync_with_stdio(false);
     cin.tie(0);
     ```
   - 换行**一律使用 `'\n'`**，**严禁 `endl`**（防止反复刷新缓冲区导致 TLE）。
2. **传统 `scanf / printf` 写法（95 篇模板主力，紧凑快速）**：
   - `scanf("%d%d", &n, &m);`
   - `printf("%d\n", ans);`

---

## 8. 语言特性克制与常用编程习惯

1. **朴素清晰至上**：面向零基础与竞赛考场稳定 AC，**禁止使用**：
   - lambda 表达式（`[&](...) { ... }`）
   - 结构化绑定（`auto [u, w]`）
   - 复杂模板元编程 / 泛化宏技巧 / 重型 `class` 与继承 / 智能指针
   - 牺牲可读性的极端压缩一行流
2. **循环增量**：统一使用 **`i++` / `j++` / `r--`**（仅在数组下标赋值等需要前自增语义时使用 `++tot`）。
3. **位运算习惯**：线段树左儿子 `u << 1`、右儿子 `u << 1 | 1`、中点 `(l + r) >> 1`、树状数组 `x & (-x)`。
4. **常用基础 STL**：`vector`、`pair`（配 `make_pair` 或 `{a, b}`）、`priority_queue`、`queue`、`stack`、`deque`、`set`、`map`、`unordered_map`、`sort`、`lower_bound`、`upper_bound`、`swap`、`min`、`max`。

---

## 9. 黄金标准完整范例（1:1 对齐基准）

### 范例 1：`cin / cout` + 数据结构标杆（原样取自 `线段树.cpp`）

```cpp
#include <bits/stdc++.h>
#define Maxn 100000
using namespace std;
typedef long long ll;
ll a[Maxn + 5];
struct node
{
    int l, r;
    ll sum, tag;
} t[Maxn << 2];
void pushup(int u)
{
    t[u].sum = t[u << 1].sum + t[u << 1 | 1].sum;
}
void pushdown(int u)
{
    if (!t[u].tag)
        return;
    ll v = t[u].tag;
    t[u << 1].sum += (t[u << 1].r - t[u << 1].l + 1) * v;
    t[u << 1 | 1].sum += (t[u << 1 | 1].r - t[u << 1 | 1].l + 1) * v;
    t[u << 1].tag += v;
    t[u << 1 | 1].tag += v;
    t[u].tag = 0;
}
void build(int u, int l, int r)
{
    t[u] = {l, r, a[l], 0};
    if (l == r)
        return;
    int mid = (l + r) >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    pushup(u);
}
void update(int u, int L, int R, ll v)
{
    if (L <= t[u].l && t[u].r <= R)
    {
        t[u].sum += (t[u].r - t[u].l + 1) * v;
        t[u].tag += v;
        return;
    }
    pushdown(u);
    int mid = (t[u].l + t[u].r) >> 1;
    if (L <= mid)
        update(u << 1, L, R, v);
    if (R > mid)
        update(u << 1 | 1, L, R, v);
    pushup(u);
}
ll query(int u, int L, int R)
{
    if (L <= t[u].l && t[u].r <= R)
    {
        return t[u].sum;
    }
    pushdown(u);
    int mid = (t[u].l + t[u].r) >> 1;
    ll ret = 0;
    if (L <= mid)
        ret += query(u << 1, L, R);
    if (R > mid)
        ret += query(u << 1 | 1, L, R);
    return ret;
}
int main()
{
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
        cin >> a[i];
    build(1, 1, n);
    while (m--)
    {
        int op;
        cin >> op;
        if (op == 1)
        {
            int l, r;
            ll v;
            cin >> l >> r >> v;
            update(1, l, r, v);
        }
        else
        {
            int l, r;
            cin >> l >> r;
            cout << query(1, l, r) << '\n';
        }
    }
    return 0;
}
```

### 范例 2：`scanf / printf` + 链式前向星标杆（节选自 `Dijkstra` 模板）

```cpp
#include <bits/stdc++.h>
#define Maxn 100000
#define Maxm 200000
#define INF 1e9
using namespace std;
int n, m, s;
int head[Maxn + 5], to[Maxm + 5], nex[Maxm + 5], w[Maxm + 5], tot;
int dis[Maxn + 5], pre[Maxn + 5];
bool vis[Maxn + 5];
priority_queue<pair<int, int>> q;
void init()
{
    memset(head, -1, sizeof(head));
    tot = 0;
}
void add(int x, int y, int z)
{
    to[++tot] = y;
    nex[tot] = head[x];
    w[tot] = z;
    head[x] = tot;
}
void dij(int s)
{
    q.push(make_pair(0, s));
    memset(vis, 0, sizeof(vis));
    memset(dis, 127, sizeof(dis));
    dis[s] = 0;
    while (!q.empty())
    {
        int x = q.top().second;
        q.pop();
        if (vis[x])
            continue;
        vis[x] = true;
        for (int i = head[x]; i != -1; i = nex[i])
        {
            if (dis[x] + w[i] < dis[to[i]])
            {
                dis[to[i]] = dis[x] + w[i];
                pre[to[i]] = x;
                q.push(make_pair(-dis[to[i]], to[i]));
            }
        }
    }
    for (int i = 1; i <= n; i++)
        printf("%d ", dis[i]);
}
int main()
{
    init();
    scanf("%d%d%d", &n, &m, &s);
    for (int i = 0; i < m; i++)
    {
        int x, y, z;
        scanf("%d%d%d", &x, &y, &z);
        add(x, y, z);
    }
    dij(s);
    return 0;
}
```

---

## 10. 十一条严格红线（出现任意一条即判违规）

| # | 禁止写法（红线） | 必须改为 |
| :---: | --- | --- |
| 1 | `if (a < b) {` 或 `int main() {`（K&R 尾随 `{`） | Allman：`{` 单独占一行 |
| 2 | 函数与函数之间留空行 | 顶层 `}` 下一行紧接下一个函数 |
| 3 | 2 空格缩进或 Tab 缩进 | 严格 4 个半角空格 |
| 4 | `for(int i=1;i<=n;i++)`、`a+b`、`cin>>n;` | Vim `=` 空格：`for (int i = 1; i <= n; i++)`、`a + b`、`cin >> n;` |
| 5 | `cout << ans << endl;` | `cout << ans << '\n';` 或 `printf("%d\n", ans);` |
| 6 | `using ll = long long;` | `typedef long long ll;` |
| 7 | `sort(..., [&](...) { ... })` 或 `auto [x, y] = ...` | 普通 `bool cmp(...)` 函数 + `pair` / `struct` |
| 8 | 硬编码魔法数 `int a[100005];` | `#define Maxn 100000` + `int a[Maxn + 5];` |
| 9 | 全局命名 `find`、`next`、`fmin`、`fmax`、`y1`、`hash` | `Find`、`nex`/`nx`、`dpMin`/`dpMax`、`yy1`、`hs` |
| 10 | `main()` 末尾省略 `return 0;` | 显式写出 `return 0;` |
| 11 | **任何形式的代码压行**：单行函数（`int findFa(int x) { while (...) ...; return x; }`）、同行多语句（`u = findFa(u); v = findFa(v);`）、`if/else/while/for` 与语句体挤在同一行（`if (u == v) return;`） | 一条语句独占一行，Allman 多行展开；PPT 展示代码宁可拆页也不压行，单页代码框严格控制 `<= 16` 行 |

---

## 11. AI 输出前 11 项自检清单与编译验收

每次输出 C++ 代码前必须逐条核对：
- [ ] 是否使用 `#include <bits/stdc++.h>` + `#define Maxn ...` + `using namespace std;` + `typedef long long ll;`？
- [ ] 是否 100% 为 **4 空格缩进 + Allman 独立 `{` + `else` 换行**？
- [ ] 是否 **函数之间零空行**、顶部声明之间零空行？
- [ ] 是否严格符合 **Vim `=` 空格**（控制关键字后 1 空格、函数名后无空格、二元运算符两侧各 1 空格、一元运算符无空格、`,` 与 `;` 后 1 空格）？
- [ ] 是否所有变量/数组/函数名贴合第 4 节词典，且零 `std` 撞名？
- [ ] 是否无 `endl`、无解绑后混用 `cin`/`scanf`？
- [ ] 是否零 lambda、零结构化绑定、零过度炫技语法？
- [ ] 是否 **零代码压行**（无单行函数、无同行多语句、无 `if/else/while/for` 同行语句体；PPT 单页代码框 `<= 16` 行）？
- [ ] 循环增量是否统一使用 `i++` / `j++`？
- [ ] `main()` 末尾是否显式写了 `return 0;`？
- [ ] 是否经过 `g++ -std=c++17 -O2 -Wall -Wextra` 严格编译且 **0 警告、0 错误**并通过样例与边界测试？
