#include <bits/stdc++.h>
#define Maxn 100000
using namespace std;
vector<int> g[Maxn + 5];
int cur[Maxn + 5];
int indeg[Maxn + 5], outdeg[Maxn + 5];
vector<int> path;
void dfs(int u)
{
    int sz = (int)g[u].size();
    while (cur[u] < sz)
    {
        int v = g[u][cur[u]];
        cur[u]++;
        dfs(v);
    }
    path.push_back(u);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        outdeg[u]++;
        indeg[v]++;
    }
    for (int i = 1; i <= n; i++)
        sort(g[i].begin(), g[i].end());
    int st = 1, cntOut = 0, cntIn = 0;
    for (int i = 1; i <= n; i++)
    {
        int diff = outdeg[i] - indeg[i];
        if (diff == 1)
        {
            st = i;
            cntOut++;
        }
        else if (diff == -1)
            cntIn++;
        else if (diff != 0)
        {
            cout << "No\n";
            return 0;
        }
    }
    if (!((cntOut == 0 && cntIn == 0) || (cntOut == 1 && cntIn == 1)))
    {
        cout << "No\n";
        return 0;
    }
    dfs(st);
    if ((int)path.size() != m + 1)
    {
        cout << "No\n";
        return 0;
    }
    reverse(path.begin(), path.end());
    for (int i = 0; i <= m; i++)
        cout << path[i] << (i == m ? '\n' : ' ');
    return 0;
}
