#include <bits/stdc++.h>
#define Maxn 1000000
using namespace std;
vector<int> g[Maxn + 5];
int len[Maxn + 5], son[Maxn + 5];
int buf[Maxn + 5], *cur = buf;
int *f[Maxn + 5], ans[Maxn + 5];
void dfs1(int u, int p)
{
    for (int v : g[u])
    {
        if (v == p)
            continue;
        dfs1(v, u);
        if (len[v] > len[son[u]])
            son[u] = v;
    }
    len[u] = len[son[u]] + 1;
}
void dfs2(int u, int p)
{
    f[u][0] = 1;
    if (son[u])
    {
        f[son[u]] = f[u] + 1;
        dfs2(son[u], u);
        ans[u] = ans[son[u]] + 1;
    }
    for (int v : g[u])
    {
        if (v == p || v == son[u])
            continue;
        f[v] = cur;
        cur += len[v];
        dfs2(v, u);
        for (int j = 1; j <= len[v]; j++)
        {
            f[u][j] += f[v][j - 1];
            bool better = f[u][j] > f[u][ans[u]];
            if (better || (f[u][j] == f[u][ans[u]] && j < ans[u]))
                ans[u] = j;
        }
    }
    if (f[u][ans[u]] == 1)
        ans[u] = 0;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin >> n;
    for (int i = 1; i < n; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfs1(1, 0);
    f[1] = cur;
    cur += len[1];
    dfs2(1, 0);
    for (int i = 1; i <= n; i++)
        cout << ans[i] << '\n';
    return 0;
}
