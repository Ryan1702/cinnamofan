#include <iostream>
#include <queue>
#include <cstring>
#include <algorithm>
using namespace std;
typedef long long ll;
const int Maxn = 5005;
const int Maxm = 100005;
const ll Inf = 1e18;
int n, m, s, t;
int head[Maxn], cur[Maxn];
int to[Maxm], nxt[Maxm], tot = 1;
ll cap[Maxm], cost[Maxm], dis[Maxn];
bool inq[Maxn], vis[Maxn];
ll maxflow, mincost;
void add_edge(int u, int v, ll f, ll w)
{
    to[++tot] = v;
    cap[tot] = f;
    cost[tot] = w;
    nxt[tot] = head[u];
    head[u] = tot;
    to[++tot] = u;
    cap[tot] = 0;
    cost[tot] = -w;
    nxt[tot] = head[v];
    head[v] = tot;
}
bool spfa()
{
    for (int i = 1; i <= n; i++)
    {
        dis[i] = Inf;
        inq[i] = false;
    }
    queue<int> q;
    dis[s] = 0;
    inq[s] = true;
    q.push(s);
    while (!q.empty())
    {
        int u = q.front();
        q.pop();
        inq[u] = false;
        for (int i = head[u]; i; i = nxt[i])
        {
            int v = to[i];
            if (cap[i] > 0 && dis[v] > dis[u] + cost[i])
            {
                dis[v] = dis[u] + cost[i];
                if (!inq[v])
                {
                    inq[v] = true;
                    q.push(v);
                }
            }
        }
    }
    return dis[t] < Inf;
}
ll dfs(int u, ll limit)
{
    if (u == t || limit == 0)
        return limit;
    vis[u] = true;
    ll used = 0;
    for (int &i = cur[u]; i; i = nxt[i])
    {
        int v = to[i];
        if (vis[v] || cap[i] <= 0)
            continue;
        if (dis[v] != dis[u] + cost[i])
            continue;
        ll f = dfs(v, min(limit - used, cap[i]));
        if (f > 0)
        {
            cap[i] -= f;
            cap[i ^ 1] += f;
            used += f;
            mincost += f * cost[i];
            if (used == limit)
                break;
        }
    }
    vis[u] = false;
    return used;
}
void mcmf()
{
    maxflow = 0;
    mincost = 0;
    while (spfa())
    {
        memcpy(cur, head, sizeof(head));
        maxflow += dfs(s, Inf);
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m >> s >> t;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        ll f, w;
        cin >> u >> v >> f >> w;
        add_edge(u, v, f, w);
    }
    mcmf();
    cout << maxflow << " " << mincost << "\n";
    return 0;
}
