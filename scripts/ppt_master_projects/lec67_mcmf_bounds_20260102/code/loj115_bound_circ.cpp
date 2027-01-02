#include <iostream>
#include <queue>
#include <cstring>
#include <algorithm>
using namespace std;
typedef long long ll;
const int Maxn = 205;
const int Maxm = 25005;
const ll Inf = 1e15;
int n, m, ss, tt;
int head[Maxn], cur[Maxn], dep[Maxn];
int to[Maxm], nxt[Maxm], tot = 1;
ll cap[Maxm], bal[Maxn];
int eid[10205];
ll low[10205];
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
    dep[ss] = 0;
    q.push(ss);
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
    return dep[tt] != -1;
}
ll dfs(int u, ll limit)
{
    if (u == tt || limit == 0)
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
        ans += dfs(ss, Inf);
    }
    return ans;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    ss = 0;
    tt = n + 1;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        ll l, r;
        cin >> u >> v >> l >> r;
        low[i] = l;
        bal[u] -= l;
        bal[v] += l;
        add_edge(u, v, r - l);
        eid[i] = tot;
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
    if (dinic() != need)
    {
        cout << "NO\n";
        return 0;
    }
    cout << "YES\n";
    for (int i = 1; i <= m; i++)
        cout << low[i] + cap[eid[i]] << "\n";
    return 0;
}
