#include <bits/stdc++.h>
#define Maxn 2000000
using namespace std;
int n, m, dfn[Maxn + 5], low[Maxn + 5], clk;
int stk[Maxn + 5], top, scc[Maxn + 5], sccCnt;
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
        int x, a, y, b;
        cin >> x >> a >> y >> b;
        g[x + n * (1 - a)].push_back(y + n * b);
        g[y + n * (1 - b)].push_back(x + n * a);
    }
    for (int i = 1; i <= 2 * n; i++)
        if (!dfn[i])
            tarjan(i);
    for (int i = 1; i <= n; i++)
        if (scc[i] == scc[i + n])
        {
            cout << "IMPOSSIBLE\n";
            return 0;
        }
    cout << "POSSIBLE\n";
    for (int i = 1; i <= n; i++)
        cout << (scc[i + n] < scc[i] ? 1 : 0) << (i == n ? '\n' : ' ');
    return 0;
}
