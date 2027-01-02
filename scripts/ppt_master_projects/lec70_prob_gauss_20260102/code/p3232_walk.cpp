#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>
#include <iomanip>
using namespace std;
const int Maxn = 505;
int n, m, deg[Maxn];
vector<int> adj[Maxn];
pair<int, int> edges[125005];
double mat[Maxn][Maxn], val[Maxn];
void gauss(int sz)
{
    for (int i = 1; i <= sz; i++)
    {
        int piv = i;
        for (int r = i + 1; r <= sz; r++)
            if (fabs(mat[r][i]) > fabs(mat[piv][i]))
                piv = r;
        swap(mat[i], mat[piv]);
        double div = mat[i][i];
        for (int c = i; c <= sz + 1; c++)
            mat[i][c] /= div;
        for (int r = 1; r <= sz; r++)
        {
            if (r == i)
                continue;
            double f = mat[r][i];
            for (int c = i; c <= sz + 1; c++)
                mat[r][c] -= f * mat[i][c];
        }
    }
    for (int i = 1; i <= sz; i++)
        val[i] = mat[i][sz + 1];
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        cin >> u >> v;
        edges[i] = {u, v};
        adj[u].push_back(v);
        adj[v].push_back(u);
        deg[u]++;
        deg[v]++;
    }
    int sz = n - 1;
    for (int u = 1; u <= sz; u++)
    {
        mat[u][u] = 1.0;
        for (size_t i = 0; i < adj[u].size(); i++)
        {
            int v = adj[u][i];
            if (v != n)
                mat[u][v] -= 1.0 / deg[v];
        }
        if (u == 1)
            mat[u][sz + 1] = 1.0;
    }
    gauss(sz);
    vector<double> ev(m);
    for (int i = 1; i <= m; i++)
    {
        int u = edges[i].first, v = edges[i].second;
        double e = 0.0;
        if (u != n)
            e += val[u] / deg[u];
        if (v != n)
            e += val[v] / deg[v];
        ev[i - 1] = e;
    }
    sort(ev.begin(), ev.end(), greater<double>());
    double ans = 0.0;
    for (int i = 0; i < m; i++)
        ans += ev[i] * (i + 1);
    cout << fixed << setprecision(3) << ans << "\n";
    return 0;
}
