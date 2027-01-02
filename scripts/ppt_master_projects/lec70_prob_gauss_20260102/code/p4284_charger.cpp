#include <iostream>
#include <vector>
#include <cmath>
#include <iomanip>
using namespace std;
const int Maxn = 500005;
const double Eps = 1e-12;
int n;
double q[Maxn], down[Maxn], up[Maxn];
vector<pair<int, double>> adj[Maxn];
void dfs1(int u, int fa)
{
    down[u] = 1.0 - q[u];
    for (size_t i = 0; i < adj[u].size(); i++)
    {
        int v = adj[u][i].first;
        double w = adj[u][i].second;
        if (v == fa)
            continue;
        dfs1(v, u);
        down[u] *= (1.0 - w + w * down[v]);
    }
}
void dfs2(int u, int fa)
{
    for (size_t i = 0; i < adj[u].size(); i++)
    {
        int v = adj[u][i].first;
        double w = adj[u][i].second;
        if (v == fa)
            continue;
        double self_off = up[u] * down[u];
        double child = 1.0 - w + w * down[v];
        if (child < Eps)
            up[v] = 1.0;
        else
        {
            double rest = self_off / child;
            up[v] = 1.0 - w + w * rest;
        }
        dfs2(v, u);
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    for (int i = 1; i < n; i++)
    {
        int u, v, p;
        cin >> u >> v >> p;
        double w = p / 100.0;
        adj[u].push_back({v, w});
        adj[v].push_back({u, w});
    }
    for (int i = 1; i <= n; i++)
    {
        int p;
        cin >> p;
        q[i] = p / 100.0;
    }
    dfs1(1, 0);
    up[1] = 1.0;
    dfs2(1, 0);
    double ans = 0.0;
    for (int i = 1; i <= n; i++)
        ans += 1.0 - down[i] * up[i];
    cout << fixed << setprecision(6) << ans << "\n";
    return 0;
}
