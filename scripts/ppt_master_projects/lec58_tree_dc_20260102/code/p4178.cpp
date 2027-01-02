#include <bits/stdc++.h>
#define Maxn 40000
using namespace std;
typedef long long ll;
int n, k, rt, totSz;
int siz[Maxn + 5], mx[Maxn + 5], vis[Maxn + 5];
int dist[Maxn + 5], dcnt;
ll ans;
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
    dist[++dcnt] = d;
    for (node e : g[u])
    {
        if (e.to == fa || vis[e.to])
            continue;
        getDist(e.to, u, d + e.w);
    }
}
ll calc(int u, int initD)
{
    dcnt = 0;
    getDist(u, 0, initD);
    sort(dist + 1, dist + dcnt + 1);
    ll ret = 0;
    int l = 1, r = dcnt;
    while (l < r)
    {
        if (dist[l] + dist[r] <= k)
        {
            ret += (r - l);
            l++;
        }
        else
            r--;
    }
    return ret;
}
void solve(int u)
{
    vis[u] = 1;
    ans += calc(u, 0);
    for (node e : g[u])
    {
        int v = e.to;
        if (vis[v])
            continue;
        ans -= calc(v, e.w);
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
    cin >> n;
    for (int i = 1; i < n; i++)
    {
        int u, v, w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});
        g[v].push_back({u, w});
    }
    cin >> k;
    totSz = n;
    rt = 0;
    getRoot(1, 0);
    solve(rt);
    cout << ans << '\n';
    return 0;
}
