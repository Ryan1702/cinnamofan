#include <iostream>
#include <vector>
#include <queue>
#include <cstring>
#include <algorithm>
using namespace std;
typedef long long ll;
const int Maxn = 205;
const int Maxm = 10005;
const ll Inf = 1e18;
int n, m, s, t;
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
    cin >> n >> m >> s >> t;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        ll c;
        cin >> u >> v >> c;
        add_edge(u, v, c);
    }
    cout << dinic() << "\n";
    return 0;
}
