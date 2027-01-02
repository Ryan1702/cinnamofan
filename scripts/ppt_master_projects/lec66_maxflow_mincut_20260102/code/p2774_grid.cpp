#include <iostream>
#include <queue>
#include <cstring>
#include <algorithm>
using namespace std;
typedef long long ll;
const int Maxn = 10005;
const int Maxm = 100005;
const ll Inf = 1e15;
int n, m, s, t;
int head[Maxn], cur[Maxn], dep[Maxn];
int to[Maxm], nxt[Maxm], tot = 1;
ll cap[Maxm];
int dx[4] = {-1, 1, 0, 0};
int dy[4] = {0, 0, -1, 1};
int id(int r, int c)
{
    return (r - 1) * m + c;
}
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
    cin >> n >> m;
    s = 0;
    t = n * m + 1;
    ll total = 0;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
        {
            ll w;
            cin >> w;
            total += w;
            int u = id(i, j);
            if ((i + j) % 2 == 0)
            {
                add_edge(s, u, w);
                for (int k = 0; k < 4; k++)
                {
                    int ni = i + dx[k];
                    int nj = j + dy[k];
                    if (ni < 1 || ni > n || nj < 1 || nj > m)
                        continue;
                    add_edge(u, id(ni, nj), Inf);
                }
            }
            else
                add_edge(u, t, w);
        }
    cout << total - dinic() << "\n";
    return 0;
}
