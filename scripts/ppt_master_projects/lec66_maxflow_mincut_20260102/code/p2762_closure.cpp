#include <iostream>
#include <vector>
#include <queue>
#include <sstream>
#include <string>
#include <cstring>
#include <algorithm>
using namespace std;
typedef long long ll;
const int Maxn = 110;
const int Maxm = 20005;
const ll Inf = 1e15;
int m, n, s, t;
int head[Maxn], cur[Maxn], dep[Maxn];
int to[Maxm], nxt[Maxm], tot = 1;
ll cap[Maxm];
void add_edge(int u, int v, ll c)
{
    to[++tot] = v;
    cap[tot] = c;
    nxt[tot] = head[u];
    head[u] = tot;
    to[++tot] = u;
    cap[tot] = 0;
    nxt[tot] = head[v];
    head[v] = tot;
}
bool bfs()
{
    memset(dep, -1, sizeof(dep));
    queue<int> q;
    dep[s] = 0;
    q.push(s);
    while (!q.empty())
    {
        int u = q.front();
        q.pop();
        for (int i = head[u]; i; i = nxt[i])
        {
            int v = to[i];
            if (cap[i] > 0 && dep[v] == -1)
            {
                dep[v] = dep[u] + 1;
                q.push(v);
            }
        }
    }
    return dep[t] != -1;
}
ll dfs(int u, ll limit)
{
    if (u == t || limit == 0)
        return limit;
    ll used = 0;
    for (int &i = cur[u]; i; i = nxt[i])
    {
        int v = to[i];
        if (cap[i] <= 0 || dep[v] != dep[u] + 1)
            continue;
        ll f = dfs(v, min(limit - used, cap[i]));
        if (f > 0)
        {
            cap[i] -= f;
            cap[i ^ 1] += f;
            used += f;
            if (used == limit)
                return used;
        }
        else
            dep[v] = -1;
    }
    return used;
}
ll dinic()
{
    ll ans = 0;
    while (bfs())
    {
        memcpy(cur, head, sizeof(head));
        ans += dfs(s, Inf);
    }
    return ans;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> m >> n;
    s = 0;
    t = m + n + 1;
    string line;
    getline(cin, line);
    ll sum_pos = 0;
    for (int i = 1; i <= m; i++)
    {
        getline(cin, line);
        stringstream ss(line);
        ll w;
        ss >> w;
        sum_pos += w;
        add_edge(s, i, w);
        int x;
        while (ss >> x)
            add_edge(i, m + x, Inf);
    }
    for (int j = 1; j <= n; j++)
    {
        ll cost;
        cin >> cost;
        add_edge(m + j, t, cost);
    }
    ll ans = sum_pos - dinic();
    bool first = true;
    for (int i = 1; i <= m; i++)
        if (dep[i] != -1)
        {
            if (!first)
                cout << " ";
            cout << i;
            first = false;
        }
    cout << "\n";
    first = true;
    for (int j = 1; j <= n; j++)
        if (dep[m + j] != -1)
        {
            if (!first)
                cout << " ";
            cout << j;
            first = false;
        }
    cout << "\n" << ans << "\n";
    return 0;
}
