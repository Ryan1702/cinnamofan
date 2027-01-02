#include <iostream>
#include <vector>
#include <iomanip>
using namespace std;
const int Maxn = 100005;
int n, root;
vector<int> adj[Maxn];
double k[Maxn], b[Maxn], f[Maxn];
void dfs1(int u, int fa)
{
    double sum_k = 0.0, sum_b = 0.0;
    int deg = (int)adj[u].size();
    for (size_t i = 0; i < adj[u].size(); i++)
    {
        int v = adj[u][i];
        if (v == fa)
            continue;
        dfs1(v, u);
        sum_k += k[v];
        sum_b += b[v];
    }
    double denom = deg - sum_k;
    k[u] = 1.0 / denom;
    b[u] = (deg + sum_b) / denom;
}
void dfs2(int u, int fa)
{
    if (u == root)
        f[u] = 0.0;
    else
        f[u] = k[u] * f[fa] + b[u];
    for (size_t i = 0; i < adj[u].size(); i++)
    {
        int v = adj[u][i];
        if (v == fa)
            continue;
        dfs2(v, u);
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> root;
    for (int i = 1; i < n; i++)
    {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    dfs1(root, 0);
    dfs2(root, 0);
    cout << fixed << setprecision(6);
    for (int i = 1; i <= n; i++)
        cout << f[i] << (i == n ? "\n" : " ");
    return 0;
}
