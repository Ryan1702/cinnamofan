#include <bits/stdc++.h>
#define Maxn 500000
using namespace std;
vector<int> g[Maxn + 5];
int dep[Maxn + 5], mxDep[Maxn + 5], son[Maxn + 5];
int top[Maxn + 5], fa[Maxn + 5][20], lg[Maxn + 5];
vector<int> up[Maxn + 5], down[Maxn + 5];
void dfs1(int u, int p)
{
    dep[u] = dep[p] + 1;
    mxDep[u] = dep[u];
    fa[u][0] = p;
    for (int k = 1; k < 20; k++)
        fa[u][k] = fa[fa[u][k - 1]][k - 1];
    for (int v : g[u])
    {
        if (v == p)
            continue;
        dfs1(v, u);
        if (mxDep[v] > mxDep[u])
        {
            mxDep[u] = mxDep[v];
            son[u] = v;
        }
    }
}
void dfs2(int u, int t)
{
    top[u] = t;
    if (u == t)
    {
        int len = mxDep[u] - dep[u];
        int x = u;
        for (int i = 0; i <= len; i++)
        {
            up[u].push_back(x);
            x = fa[x][0];
        }
        x = u;
        for (int i = 0; i <= len; i++)
        {
            down[u].push_back(x);
            x = son[x];
        }
    }
    if (son[u])
        dfs2(son[u], t);
    for (int v : g[u])
    {
        if (v != fa[u][0] && v != son[u])
            dfs2(v, v);
    }
}
int query(int x, int k)
{
    if (k == 0)
        return x;
    int r = lg[k];
    x = fa[x][r];
    k -= (1 << r);
    k -= dep[x] - dep[top[x]];
    x = top[x];
    if (k >= 0)
        return up[x][k];
    return down[x][-k];
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, q;
    cin >> n >> q;
    int rt = 1;
    for (int i = 1; i <= n; i++)
    {
        int p;
        cin >> p;
        if (p == 0)
            rt = i;
        else
            g[p].push_back(i);
    }
    for (int i = 2; i <= n; i++)
        lg[i] = lg[i >> 1] + 1;
    dfs1(rt, 0);
    dfs2(rt, rt);
    while (q--)
    {
        int x, k;
        cin >> x >> k;
        cout << query(x, k) << '\n';
    }
    return 0;
}
