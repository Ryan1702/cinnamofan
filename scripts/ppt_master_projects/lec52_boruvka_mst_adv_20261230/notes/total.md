# Slide 1
欢迎来到第 52 讲：Boruvka 算法与 MST 高级变形。

---

# Slide 2
本讲覆盖 Boruvka 并行合并、隐式异或完全图 CF 888G、Kruskal 重构树与洛谷 P4768 归程核心模型。

---

# Slide 3
隐式完全图边数高达 n(n-1)/2，Kruskal 存不下。Boruvka 每轮让每个连通块并行找最小出边，最多 log2(n) 轮全图合并。

---

# Slide 4
等边权情况下可能成环，必须按 (边权, 编号) 全序破平局，并在合并时判 Find(u) != Find(v)。

---

# Slide 5
CF 888G《Xor-MST》：按最高位把排好序的数组分成 0/1 两半，只需在两半之间找一条最小异或边连接。

---

# Slide 6
手推样例 [1, 2, 3, 4, 5]，逐层分治累加边权 4 + 2 + 1 + 1 = 8。

---

# Slide 7
CF 888G 代码第一段：局部清空 Trie 与插入。

---

# Slide 8
CF 888G 代码第二段：queryMin 尽量走相同位求最小异或。

---

# Slide 9
CF 888G 代码第三段：solve 高位分治递归函数。

---

# Slide 10
CF 888G 代码第四段：main() 中务必先 sort 再调用 solve。

---

# Slide 11
Kruskal 重构树把每次合并的边权存入新建虚点，得到一棵具有严格堆性质的二叉树。

---

# Slide 12
图解 P4768 样例如何按海拔降序建出虚点 5、6、7 的重构树。

---

# Slide 13
P4768《归程》两步解法：Dijkstra 预处理步行最短路 + 降序重构树倍增上跳定位可达子树。

---

# Slide 14
P4768 代码第一段：数据结构与降序比较函数，注意开 2 倍空间。

---

# Slide 15
P4768 代码第二段：Find 与堆优化 Dijkstra 开头。

---

# Slide 16
P4768 代码第三段：Dijkstra 松弛循环。

---

# Slide 17
P4768 代码第四段：dfs 一次预处理倍增表与子树最小距离 minD。

---

# Slide 18
P4768 代码第五段：main() 构建 Kruskal 重构树 7 行核心。

---

# Slide 19
P4768 代码第六段：倍增上跳回答询问，单次 O(log n)。

---

# Slide 20
顺手掌握严格次小生成树直觉：倍增同时维护路径最大与严格次大边权 mx1/mx2。

---

# Slide 21
三大 MST 算法横向对比与选型口诀。

---

# Slide 22
Kruskal 重构树三大高频题型。

---

# Slide 23
通用 Boruvka 轮次骨架模板。

---

# Slide 24
避坑清单第一页：Boruvka 与 CF 888G。

---

# Slide 25
避坑清单第二页：Kruskal 重构树 2n 空间与清空细节。

---

# Slide 26
三赛制实战要点总结。

---

# Slide 27
升序 vs 降序重构树选择速查表。

---

# Slide 28
本讲四大核心收获总结。

---

# Slide 29
课后巩固刷题清单。

---

# Slide 30
下一讲第 53 讲预告：Tarjan 强连通分量与缩点 DAG！
