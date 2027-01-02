#include <bits/stdc++.h>
#define Maxn 250000
#define INF 0x3f3f3f3f3f3f3f3f
using namespace std;
typedef long long ll;
struct edge
{
    int to;
    ll w;
};
vector<edge> g[Maxn + 5];
vector<int> vg[Maxn + 5];
int dfn[Maxn + 5], tim;
int dep[Maxn + 5], fa[Maxn + 5][20];
ll mn[Maxn + 5];
bool isKey[Maxn + 5];
void dfs1(int u, int p)
{
    dfn[u] = ++tim;
    dep[u] = dep[p] + 1;
    fa[u][0] = p;
    for (int k = 1; k < 20; k++)
        fa[u][k] = fa[fa[u][k - 1]][k - 1];
    for (auto e : g[u])
    {
        if (e.to == p)
            continue;
        mn[e.to] = min(mn[u], e.w);
        dfs1(e.to, u);
    }
}
int lca(int u, int v)
{
    if (dep[u] < dep[v])
        swap(u, v);
    int d = dep[u] - dep[v];
    for (int k = 0; k < 20; k++)
        if ((d >> k) & 1)
            u = fa[u][k];
    if (u == v)
        return u;
    for (int k = 19; k >= 0; k--)
        if (fa[u][k] != fa[v][k])
        {
            u = fa[u][k];
            v = fa[v][k];
        }
    return fa[u][0];
}
bool cmpDfn(int a, int b)
{
    return dfn[a] < dfn[b];
}
ll dp(int u)
{
    ll sum = 0;
    for (int v : vg[u])
        sum += dp(v);
    vg[u].clear();
    if (isKey[u])
    {
        isKey[u] = false;
        return mn[u];
    }
    return min(mn[u], sum);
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
        ll w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});
        g[v].push_back({u, w});
    }
    mn[1] = INF;
    dfs1(1, 0);
    int m;
    cin >> m;
    while (m--)
    {
        int k;
        cin >> k;
        vector<int> a;
        a.push_back(1);
        for (int i = 0; i < k; i++)
        {
            int x;
            cin >> x;
            isKey[x] = true;
            a.push_back(x);
        }
        sort(a.begin(), a.end(), cmpDfn);
        int sz = (int)a.size();
        for (int i = 0; i + 1 < sz; i++)
            a.push_back(lca(a[i], a[i + 1]));
        sort(a.begin(), a.end(), cmpDfn);
        a.erase(unique(a.begin(), a.end()), a.end());
        for (int i = 0; i + 1 < (int)a.size(); i++)
            vg[lca(a[i], a[i + 1])].push_back(a[i + 1]);
        cout << dp(1) << '\n';
    }
    return 0;
}
