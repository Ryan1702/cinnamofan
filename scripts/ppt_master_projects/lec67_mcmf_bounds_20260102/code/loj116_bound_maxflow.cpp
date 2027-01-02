#include <iostream>
#include <queue>
#include <cstring>
#include <algorithm>
using namespace std;
typedef long long ll;
const int Maxn = 210;
const int Maxm = 30005;
const ll Inf = 1e15;
int n, m, s, t, ss, tt;
int head[Maxn], cur[Maxn], dep[Maxn];
int to[Maxm], nxt[Maxm], tot = 1;
ll cap[Maxm], bal[Maxn];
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
bool bfs(int src, int snk)
{
    memset(dep, -1, sizeof(dep));
    queue<int> q;
    dep[src] = 0;
    q.push(src);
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
    return dep[snk] != -1;
}
ll dfs(int u, int snk, ll limit)
{
    if (u == snk || limit == 0)
        return limit;
    ll used = 0;
    for (int &i = cur[u]; i; i = nxt[i])
    {
        int v = to[i];
        if (cap[i] <= 0 || dep[v] != dep[u] + 1)
            continue;
        ll f = dfs(v, snk, min(limit - used, cap[i]));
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
ll dinic(int src, int snk)
{
    ll ans = 0;
    while (bfs(src, snk))
    {
        memcpy(cur, head, sizeof(head));
        ans += dfs(src, snk, Inf);
    }
    return ans;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m >> s >> t;
    ss = 0;
    tt = n + 1;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        ll l, r;
        cin >> u >> v >> l >> r;
        bal[u] -= l;
        bal[v] += l;
        add_edge(u, v, r - l);
    }
    ll need = 0;
    for (int i = 1; i <= n; i++)
    {
        if (bal[i] > 0)
        {
            add_edge(ss, i, bal[i]);
            need += bal[i];
        }
        else if (bal[i] < 0)
            add_edge(i, tt, -bal[i]);
    }
    add_edge(t, s, Inf);
    int back_e = tot;
    if (dinic(ss, tt) != need)
    {
        cout << "please go home to sleep\n";
        return 0;
    }
    ll base = cap[back_e];
    cap[back_e] = 0;
    cap[back_e ^ 1] = 0;
    cout << base + dinic(s, t) << "\n";
    return 0;
}
