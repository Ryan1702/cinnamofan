#include <bits/stdc++.h>
#define Maxn 500
using namespace std;
vector<int> g[Maxn + 5];
int matchR[Maxn + 5];
int vis[Maxn + 5], stamp;
bool dfs(int u)
{
    for (int v : g[u])
    {
        if (vis[v] == stamp)
            continue;
        vis[v] = stamp;
        if (!matchR[v] || dfs(matchR[v]))
        {
            matchR[v] = u;
            return true;
        }
    }
    return false;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, m, e;
    cin >> n >> m >> e;
    for (int i = 1; i <= e; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
    }
    int ans = 0;
    for (int i = 1; i <= n; i++)
    {
        stamp++;
        if (dfs(i))
            ans++;
    }
    cout << ans << '\n';
    return 0;
}
