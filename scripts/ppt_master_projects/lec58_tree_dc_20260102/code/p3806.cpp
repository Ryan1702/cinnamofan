#include <bits/stdc++.h>
#define Maxn 10000
#define Maxk 10000000
using namespace std;
int n, m, rt, totSz;
int siz[Maxn + 5], mx[Maxn + 5], vis[Maxn + 5];
int qry[105], ans[105];
bool exist[Maxk + 5];
int dist[Maxn + 5], dcnt;
int rec[Maxn + 5], rcnt;
struct node
{
    int to, w;
};
vector<node> g[Maxn + 5];
void getRoot(int u, int fa)
{
    siz[u] = 1;
    mx[u] = 0;
    for (node e : g[u])
    {
        int v = e.to;
        if (v == fa || vis[v])
            continue;
        getRoot(v, u);
        siz[u] += siz[v];
        mx[u] = max(mx[u], siz[v]);
    }
    mx[u] = max(mx[u], totSz - siz[u]);
    if (rt == 0 || mx[u] < mx[rt])
        rt = u;
}
void getDist(int u, int fa, int d)
{
    if (d > Maxk)
        return;
    dist[++dcnt] = d;
    for (node e : g[u])
    {
        if (e.to == fa || vis[e.to])
            continue;
        getDist(e.to, u, d + e.w);
    }
}
void calc(int u)
{
    rcnt = 0;
    exist[0] = true;
    rec[++rcnt] = 0;
    for (node e : g[u])
    {
        if (vis[e.to])
            continue;
        dcnt = 0;
        getDist(e.to, u, e.w);
        for (int i = 1; i <= dcnt; i++)
        {
            for (int j = 1; j <= m; j++)
            {
                int need = qry[j] - dist[i];
                if (need >= 0 && exist[need])
                    ans[j] = 1;
            }
        }
        for (int i = 1; i <= dcnt; i++)
        {
            if (!exist[dist[i]])
            {
                exist[dist[i]] = true;
                rec[++rcnt] = dist[i];
            }
        }
    }
    for (int i = 1; i <= rcnt; i++)
        exist[rec[i]] = false;
}
void solve(int u)
{
    vis[u] = 1;
    calc(u);
    for (node e : g[u])
    {
        int v = e.to;
        if (vis[v])
            continue;
        totSz = siz[v];
        rt = 0;
        getRoot(v, 0);
        solve(rt);
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i < n; i++)
    {
        int u, v, w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});
        g[v].push_back({u, w});
    }
    for (int i = 1; i <= m; i++)
        cin >> qry[i];
    totSz = n;
    rt = 0;
    getRoot(1, 0);
    solve(rt);
    for (int i = 1; i <= m; i++)
        cout << (ans[i] ? "AYE" : "NAY") << '\n';
    return 0;
}
