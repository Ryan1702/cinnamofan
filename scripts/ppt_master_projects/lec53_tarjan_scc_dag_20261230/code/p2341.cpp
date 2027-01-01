#include <bits/stdc++.h>
#define Maxn 10000
using namespace std;
int n, m, dfn[Maxn + 5], low[Maxn + 5], clk;
int stk[Maxn + 5], top, scc[Maxn + 5], sccCnt, siz[Maxn + 5], outDeg[Maxn + 5];
bool inStk[Maxn + 5];
vector<int> g[Maxn + 5];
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
            siz[sccCnt]++;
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
            if (scc[u] != scc[g[u][i]])
                outDeg[scc[u]]++;
    int zeroCnt = 0, ans = 0;
    for (int i = 1; i <= sccCnt; i++)
        if (outDeg[i] == 0)
        {
            zeroCnt++;
            ans = siz[i];
        }
    cout << (zeroCnt == 1 ? ans : 0) << '\n';
    return 0;
}
