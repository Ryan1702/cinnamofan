#include <bits/stdc++.h>
#define Maxn 20000
using namespace std;
int n, m, dfn[Maxn + 5], low[Maxn + 5], clk;
bool isCut[Maxn + 5];
vector<int> g[Maxn + 5];
void tarjan(int u, int rt)
{
    dfn[u] = low[u] = ++clk;
    int child = 0;
    for (int i = 0; i < (int)g[u].size(); i++)
    {
        int v = g[u][i];
        if (!dfn[v])
        {
            tarjan(v, rt);
            low[u] = min(low[u], low[v]);
            if (low[v] >= dfn[u] && u != rt)
                isCut[u] = true;
            if (u == rt)
                child++;
        }
        else
            low[u] = min(low[u], dfn[v]);
    }
    if (u == rt && child >= 2)
        isCut[u] = true;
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
        g[v].push_back(u);
    }
    for (int i = 1; i <= n; i++)
        if (!dfn[i])
            tarjan(i, i);
    vector<int> ans;
    for (int i = 1; i <= n; i++)
        if (isCut[i])
            ans.push_back(i);
    cout << ans.size() << '\n';
    for (int i = 0; i < (int)ans.size(); i++)
        cout << ans[i] << (i + 1 == (int)ans.size() ? '\n' : ' ');
    return 0;
}
