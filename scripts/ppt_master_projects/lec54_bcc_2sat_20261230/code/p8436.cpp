#include <bits/stdc++.h>
#define Maxn 500000
#define Maxm 2000000
using namespace std;
int n, m, head[Maxn + 5], to[Maxm * 2 + 5], nxt[Maxm * 2 + 5], tot = 1;
int dfn[Maxn + 5], low[Maxn + 5], clk;
bool isBridge[Maxm * 2 + 5], vis[Maxn + 5];
vector<vector<int>> comps;
void addEdge(int u, int v)
{
    to[++tot] = v;
    nxt[tot] = head[u];
    head[u] = tot;
}
void tarjan(int u, int inEdge)
{
    dfn[u] = low[u] = ++clk;
    for (int e = head[u]; e; e = nxt[e])
    {
        int v = to[e];
        if (!dfn[v])
        {
            tarjan(v, e);
            low[u] = min(low[u], low[v]);
            if (low[v] > dfn[u])
                isBridge[e] = isBridge[e ^ 1] = true;
        }
        else if (e != (inEdge ^ 1))
            low[u] = min(low[u], dfn[v]);
    }
}
void dfs(int u, vector<int>& cur)
{
    vis[u] = true;
    cur.push_back(u);
    for (int e = head[u]; e; e = nxt[e])
    {
        int v = to[e];
        if (!vis[v] && !isBridge[e])
            dfs(v, cur);
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        cin >> u >> v;
        addEdge(u, v);
        addEdge(v, u);
    }
    for (int i = 1; i <= n; i++)
        if (!dfn[i])
            tarjan(i, 0);
    for (int i = 1; i <= n; i++)
        if (!vis[i])
        {
            vector<int> cur;
            dfs(i, cur);
            comps.push_back(cur);
        }
    cout << comps.size() << '\n';
    for (int i = 0; i < (int)comps.size(); i++)
    {
        cout << comps[i].size();
        for (int j = 0; j < (int)comps[i].size(); j++)
            cout << ' ' << comps[i][j];
        cout << '\n';
    }
    return 0;
}
