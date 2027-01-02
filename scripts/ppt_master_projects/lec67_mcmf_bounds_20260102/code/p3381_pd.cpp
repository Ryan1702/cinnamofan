#include <iostream>
#include <queue>
#include <vector>
#include <cstring>
#include <algorithm>
using namespace std;
typedef long long ll;
typedef pair<ll, int> pli;
const int Maxn = 5005;
const int Maxm = 100005;
const ll Inf = 1e18;
int n, m, s, t;
int head[Maxn], pre_v[Maxn], pre_e[Maxn];
int to[Maxm], nxt[Maxm], tot = 1;
ll cap[Maxm], cost[Maxm], h[Maxn], dis[Maxn];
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
bool dijkstra()
{
    for (int i = 1; i <= n; i++)
        dis[i] = Inf;
    priority_queue<pli, vector<pli>, greater<pli>> pq;
    dis[s] = 0;
    pq.push({0, s});
    while (!pq.empty())
    {
        pli top = pq.top();
        pq.pop();
        ll d = top.first;
        int u = top.second;
        if (d > dis[u])
            continue;
        for (int i = head[u]; i; i = nxt[i])
        {
            int v = to[i];
            ll nw = cost[i] + h[u] - h[v];
            if (cap[i] > 0 && dis[v] > d + nw)
            {
                dis[v] = d + nw;
                pre_v[v] = u;
                pre_e[v] = i;
                pq.push({dis[v], v});
            }
        }
    }
    return dis[t] < Inf;
}
pair<ll, ll> primal_dual()
{
    ll mf = 0, mc = 0;
    for (int i = 1; i <= n; i++)
        h[i] = 0;
    while (dijkstra())
    {
        for (int i = 1; i <= n; i++)
            if (dis[i] < Inf)
                h[i] += dis[i];
        ll f = Inf;
        for (int u = t; u != s; u = pre_v[u])
            f = min(f, cap[pre_e[u]]);
        mf += f;
        mc += f * h[t];
        for (int u = t; u != s; u = pre_v[u])
        {
            int e = pre_e[u];
            cap[e] -= f;
            cap[e ^ 1] += f;
        }
    }
    return {mf, mc};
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
    pair<ll, ll> ans = primal_dual();
    cout << ans.first << " " << ans.second << "\n";
    return 0;
}
