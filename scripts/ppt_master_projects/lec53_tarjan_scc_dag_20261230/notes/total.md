# Slide 1
欢迎来到第 53 讲：强连通分量（Tarjan SCC）与缩点 DAG。

---

# Slide 2
本讲路线：DFS 树四大边、Tarjan 核心原理、P3387 缩点 DP、P2341 受欢迎的牛。

---

# Slide 3
有向图 DFS 树四大边中，只有返祖边与仍在栈内的横叉边可能成环。

---

# Slide 4
dfn[u] 是首次访问时间戳，low[u] 是能追溯到的栈内最小 dfn。

---

# Slide 5
横叉边反例说明必须检查 inStk[v]，并养成非树边用 dfn[v] 更新的习惯。

---

# Slide 6
Tarjan SCC 编号自带逆拓扑序，任意跨分量边满足 scc[u] > scc[v]。

---

# Slide 7
母题一 P3387《缩点》：进入一个 SCC 就吃光全部点权，缩点后转化为 DAG 最长路。

---

# Slide 8
P3387 代码第一段：Tarjan 入点与 DFS 递归。

---

# Slide 9
P3387 代码第二段：low[u] == dfn[u] 时弹栈结算 SCC。

---

# Slide 10
P3387 代码第三段：跨分量构建缩点 DAG。

---

# Slide 11
P3387 代码第四段：拓扑排序最长路 DP。

---

# Slide 12
手推小样例 dfn/low 与栈演化过程。

---

# Slide 13
母题二 P2341《受欢迎的牛 G》：充要条件是出度为 0 的 SCC 恰好 1 个。

---

# Slide 14
图解唯一汇点与多个汇点两种结局。

---

# Slide 15
P2341 代码第一段：统计 sccSiz。

---

# Slide 16
P2341 代码第二段：统计出度并输出答案。

---

# Slide 17
横向对比 Tarjan 与 Kosaraju 两大算法。

---

# Slide 18
缩点后三大经典题型总览。

---

# Slide 19
多测场景 Tarjan 清空核对清单。

---

# Slide 20
时间复杂度 O(n+m) 与长链爆栈提示。

---

# Slide 21
高频易错坑第一页：inStk、出栈标记、非连通枚举。

---

# Slide 22
高频易错坑第二页：自环、循环上界 sccCnt、单点特判。

---

# Slide 23
三赛制实战要点。

---

# Slide 24
Tarjan SCC 盲打五步核查表。

---

# Slide 25
本讲核心收获四句话。

---

# Slide 26
识别缩点建模的三大题面信号。

---

# Slide 27
随堂思考题：P2746 最少加边公式 max(inZero, outZero)。

---

# Slide 28
Tarjan 家族横向总览，衔接第 54 讲。

---

# Slide 29
课后巩固题单。

---

# Slide 30
下一讲第 54 讲预告：割点、割边、双连通分量与 2-SAT。
