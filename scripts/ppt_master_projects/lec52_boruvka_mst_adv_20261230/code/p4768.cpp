#include <bits/stdc++.h>
#define Maxn 400000
#define Maxm 400000
using namespace std;
struct Edge
{
    int u, v, l, a;
    bool operator<(const Edge& o) const
    {
        return a > o.a;
    }
} e[Maxm + 5];
int n, m, q, k, s, nodeCnt;
int fa[Maxn + 5], val[Maxn + 5], up[Maxn + 5][20];
int dis[Maxn + 5], minDis[Maxn + 5];
vector<pair<int, int>> g[Maxn + 5];
vector<int> krt[Maxn + 5];
int findFa(int x)
{
    return fa[x] == x ? x : fa[x] = findFa(fa[x]);
}
void dijkstra()
{
    for (int i = 1; i <= n; i++)
        dis[i] = INT_MAX;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    dis[1] = 0;
    pq.push({0, 1});
    while (!pq.empty())
    {
        pair<int, int> cur = pq.top();
        pq.pop();
        int d = cur.first, u = cur.second;
        if (d != dis[u])
            continue;
        for (int i = 0; i < (int)g[u].size(); i++)
        {
            int v = g[u][i].first, w = g[u][i].second;
            if (dis[v] > d + w)
            {
                dis[v] = d + w;
                pq.push({dis[v], v});
            }
        }
    }
}
void buildKRT()
{
    sort(e + 1, e + m + 1);
    nodeCnt = n;
    for (int i = 1; i <= 2 * n; i++)
        fa[i] = i, krt[i].clear();
    for (int i = 1; i <= m; i++)
    {
        int fu = findFa(e[i].u), fv = findFa(e[i].v);
        if (fu == fv)
            continue;
        nodeCnt++;
        val[nodeCnt] = e[i].a;
        fa[fu] = fa[fv] = nodeCnt;
        krt[nodeCnt].push_back(fu);
        krt[nodeCnt].push_back(fv);
    }
}
void dfs(int u, int p)
{
    up[u][0] = p;
    for (int j = 1; j < 20; j++)
        up[u][j] = up[up[u][j - 1]][j - 1];
    minDis[u] = (u <= n ? dis[u] : INT_MAX);
    for (int i = 0; i < (int)krt[u].size(); i++)
    {
        int v = krt[u][i];
        dfs(v, u);
        minDis[u] = min(minDis[u], minDis[v]);
    }
}
int query(int v, int p)
{
    for (int j = 19; j >= 0; j--)
        if (up[v][j] && val[up[v][j]] > p)
            v = up[v][j];
    return minDis[v];
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int T;
    cin >> T;
    while (T--)
    {
        cin >> n >> m;
        for (int i = 1; i <= n; i++)
            g[i].clear();
        for (int i = 1; i <= m; i++)
        {
            cin >> e[i].u >> e[i].v >> e[i].l >> e[i].a;
            g[e[i].u].push_back({e[i].v, e[i].l});
            g[e[i].v].push_back({e[i].u, e[i].l});
        }
        dijkstra();
        buildKRT();
        dfs(nodeCnt, 0);
        cin >> q >> k >> s;
        int lastAns = 0;
        while (q--)
        {
            int v0, p0;
            cin >> v0 >> p0;
            int v = (v0 + (long long)k * lastAns - 1) % n + 1;
            int p = (p0 + (long long)k * lastAns) % (s + 1);
            lastAns = query(v, p);
            cout << lastAns << '\n';
        }
    }
    return 0;
}
