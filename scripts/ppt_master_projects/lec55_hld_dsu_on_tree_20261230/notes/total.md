# Slide 1
欢迎来到第 55 讲：树链剖分（重链剖分 HLD）与 DSU on Tree。

---

# Slide 2
本讲路线：HLD 核心概念、P3384 模板、DSU on Tree 原理、CF 600E 实战。

---

# Slide 3
重儿子、重边、轻边、重链定义；dfs2 先递归重儿子使重链与子树双双连续。

---

# Slide 4
证明任意路径最多经过 O(log n) 条轻边/重链。

---

# Slide 5
路径跳链核心口诀：比较链头深度 dep[top[x]]。

---

# Slide 6
洛谷 P3384 四种操作与线段树对应区间。

---

# Slide 7
P3384 代码第一段：dfs1 求重儿子。

---

# Slide 8
P3384 代码第二段：dfs2 优先重儿子编排 dfn 与映射 wt[]。

---

# Slide 9
P3384 代码第三段：线段树 pushup / pushdown。

---

# Slide 10
P3384 代码第四段：build 与 update。

---

# Slide 11
P3384 代码第五段：addPath 与 askPath。

---

# Slide 12
P3384 代码第六段：main() 启动顺序与自测。

---

# Slide 13
边权树下放至深点，收尾改用 dfn[x] + 1。

---

# Slide 14
5 行超快 HLD 求 LCA。

---

# Slide 15
DSU on Tree 核心魔法：轻儿子清空、重儿子保留。

---

# Slide 16
证明每个节点最多被暴力扫描 O(log n) 次。

---

# Slide 17
CF 600E 四点树小样例手推轨迹。

---

# Slide 18
CF 600E 代码第一段：dfs1。

---

# Slide 19
CF 600E 代码第二段：带 skip 参数的 add()。

---

# Slide 20
CF 600E 代码第三段：dsu() 四步核心。

---

# Slide 21
树上统计与维护五大神器横向对比。

---

# Slide 22
DSU on Tree 三大高频变体。

---

# Slide 23
高频易错坑第一页：HLD 三大坑。

---

# Slide 24
高频易错坑第二页：DSU on Tree 三大坑。

---

# Slide 25
三赛制实战要点总结。

---

# Slide 26
不可交换信息的方向敏感合并技巧（resX / resY）。

---

# Slide 27
Stage 5 前 5 讲通关里程碑（累计 60 讲）。

---

# Slide 28
本讲核心收获四句话。

---

# Slide 29
HLD 两次 DFS 快速记忆清单。

---

# Slide 30
课后巩固刷题清单。

---

# Slide 31
代码提交前 4 项自检。

---

# Slide 32
下一讲第 56 讲预告：分块、根号分治与莫队算法。
