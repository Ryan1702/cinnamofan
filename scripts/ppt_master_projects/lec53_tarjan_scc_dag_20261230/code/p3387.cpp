#include <bits/stdc++.h>
#define Maxn 10000
using namespace std;
int n, m, a[Maxn + 5], dfn[Maxn + 5], low[Maxn + 5], clk;
int stk[Maxn + 5], top, scc[Maxn + 5], sccCnt, val[Maxn + 5], dp[Maxn + 5];
bool inStk[Maxn + 5];
vector<int> g[Maxn + 5], dag[Maxn + 5];
void tarjan(int u)
{
    dfn[u] = low[u] = ++clk;
    stk[++top] = u;
    inStk[u] = true;
    for (int i = 0; i < (int)g[u].size(); i++)
    {
        int v = g[u][i];
        if (!dfn[v])
        {
            tarjan(v);
            low[u] = min(low[u], low[v]);
        }
        else if (inStk[v])
            low[u] = min(low[u], dfn[v]);
    }
    if (dfn[u] == low[u])
    {
        sccCnt++;
        while (true)
        {
            int x = stk[top--];
            inStk[x] = false;
            scc[x] = sccCnt;
            val[sccCnt] += a[x];
            if (x == u)
                break;
        }
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
        cin >> a[i];
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
    }
    for (int i = 1; i <= n; i++)
        if (!dfn[i])
            tarjan(i);
    for (int u = 1; u <= n; u++)
        for (int i = 0; i < (int)g[u].size(); i++)
        {
            int v = g[u][i];
            if (scc[u] != scc[v])
                dag[scc[u]].push_back(scc[v]);
        }
    int ans = 0;
    for (int u = sccCnt; u >= 1; u--)
    {
        dp[u] = max(dp[u], val[u]);
        for (int i = 0; i < (int)dag[u].size(); i++)
        {
            int v = dag[u][i];
            dp[v] = max(dp[v], dp[u] + val[v]);
        }
        ans = max(ans, dp[u]);
    }
    cout << ans << '\n';
    return 0;
}
