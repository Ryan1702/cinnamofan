#include <bits/stdc++.h>
#define Maxn 500
#define INF 0x3f3f3f3f3f3f3f3f
using namespace std;
typedef long long ll;
int n;
ll w[Maxn + 5][Maxn + 5];
ll lx[Maxn + 5], ly[Maxn + 5], slack[Maxn + 5];
int matchR[Maxn + 5], pre[Maxn + 5];
bool visR[Maxn + 5];
void bfs(int start)
{
    memset(visR, 0, sizeof(visR));
    memset(pre, 0, sizeof(pre));
    for (int j = 1; j <= n; j++)
        slack[j] = INF;
    int y = 0;
    matchR[y] = start;
    while (true)
    {
        visR[y] = true;
        int x = matchR[y];
        int ny = 0;
        ll d = INF;
        for (int j = 1; j <= n; j++)
        {
            if (visR[j])
                continue;
            ll gap = lx[x] + ly[j] - w[x][j];
            if (gap < slack[j])
            {
                slack[j] = gap;
                pre[j] = y;
            }
            if (slack[j] < d)
            {
                d = slack[j];
                ny = j;
            }
        }
        for (int j = 0; j <= n; j++)
        {
            if (visR[j])
            {
                lx[matchR[j]] -= d;
                ly[j] += d;
            }
            else
                slack[j] -= d;
        }
        y = ny;
        if (matchR[y] == 0)
            break;
    }
    while (y)
    {
        matchR[y] = matchR[pre[y]];
        y = pre[y];
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int m;
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
    {
        lx[i] = -INF;
        for (int j = 1; j <= n; j++)
            w[i][j] = -INF / 4;
    }
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        ll c;
        cin >> u >> v >> c;
        w[u][v] = max(w[u][v], c);
    }
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++)
            lx[i] = max(lx[i], w[i][j]);
    for (int i = 1; i <= n; i++)
        bfs(i);
    ll ans = 0;
    for (int j = 1; j <= n; j++)
        ans += w[matchR[j]][j];
    cout << ans << '\n';
    for (int j = 1; j <= n; j++)
        cout << matchR[j] << (j == n ? '\n' : ' ');
    return 0;
}
