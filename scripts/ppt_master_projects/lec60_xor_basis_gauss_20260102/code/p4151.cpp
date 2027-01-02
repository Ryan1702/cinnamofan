#include <bits/stdc++.h>
#define Maxn 50000
using namespace std;
typedef long long ll;
int n, m;
bool vis[Maxn + 5];
ll dis[Maxn + 5], p[65];
struct node
{
    int to;
    ll w;
};
vector<node> g[Maxn + 5];
void insert(ll x)
{
    for (int i = 62; i >= 0; i--)
    {
        if (!((x >> i) & 1LL))
            continue;
        if (!p[i])
        {
            p[i] = x;
            return;
        }
        x ^= p[i];
    }
}
void dfs(int u, ll cur)
{
    vis[u] = true;
    dis[u] = cur;
    for (node e : g[u])
    {
        if (!vis[e.to])
            dfs(e.to, cur ^ e.w);
        else
            insert(cur ^ e.w ^ dis[e.to]);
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
        ll w;
        cin >> u >> v >> w;
        g[u].push_back({v, w});
        g[v].push_back({u, w});
    }
    dfs(1, 0);
    ll ans = dis[n];
    for (int i = 62; i >= 0; i--)
    {
        if ((ans ^ p[i]) > ans)
            ans ^= p[i];
    }
    cout << ans << '\n';
    return 0;
}
