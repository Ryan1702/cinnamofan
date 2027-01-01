#include <bits/stdc++.h>
#define Maxn 100000
using namespace std;
typedef long long ll;
int n, c[Maxn + 5], siz[Maxn + 5], son[Maxn + 5];
int cnt[Maxn + 5], mx;
ll sum, ans[Maxn + 5];
vector<int> g[Maxn + 5];
void dfs1(int u, int p)
{
    siz[u] = 1;
    for (int i = 0; i < (int)g[u].size(); i++)
    {
        int v = g[u][i];
        if (v == p)
            continue;
        dfs1(v, u);
        siz[u] += siz[v];
        if (siz[v] > siz[son[u]])
            son[u] = v;
    }
}
void add(int u, int p, int val, int skip)
{
    cnt[c[u]] += val;
    if (val > 0)
    {
        if (cnt[c[u]] > mx)
        {
            mx = cnt[c[u]];
            sum = c[u];
        }
        else if (cnt[c[u]] == mx)
            sum += c[u];
    }
    for (int i = 0; i < (int)g[u].size(); i++)
    {
        int v = g[u][i];
        if (v == p || v == skip)
            continue;
        add(v, u, val, skip);
    }
}
void dsu(int u, int p, bool keep)
{
    for (int i = 0; i < (int)g[u].size(); i++)
    {
        int v = g[u][i];
        if (v == p || v == son[u])
            continue;
        dsu(v, u, false);
    }
    if (son[u])
        dsu(son[u], u, true);
    add(u, p, 1, son[u]);
    ans[u] = sum;
    if (!keep)
    {
        add(u, p, -1, 0);
        mx = 0;
        sum = 0;
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++)
        cin >> c[i];
    for (int i = 1; i < n; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfs1(1, 0);
    dsu(1, 0, true);
    for (int i = 1; i <= n; i++)
        cout << ans[i] << (i == n ? '\n' : ' ');
    return 0;
}
