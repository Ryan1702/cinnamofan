#include <bits/stdc++.h>
#define Maxn 100000
#define Maxv 1000000
#define INF 4000000000000000000LL
using namespace std;
typedef long long ll;
ll h[Maxn + 5], w[Maxn + 5];
ll pre[Maxn + 5], dp[Maxn + 5];
struct line
{
    ll k, b;
} p[Maxn + 5];
int cnt;
int best[(Maxv + 5) << 2];
ll calc(int id, int x)
{
    if (id == 0)
        return INF;
    return p[id].k * x + p[id].b;
}
void insert(int u, int l, int r, int id)
{
    int &cur = best[u];
    int mid = (l + r) >> 1;
    if (calc(id, mid) < calc(cur, mid))
        swap(id, cur);
    if (l == r)
        return;
    if (calc(id, l) < calc(cur, l))
        insert(u << 1, l, mid, id);
    if (calc(id, r) < calc(cur, r))
        insert(u << 1 | 1, mid + 1, r, id);
}
ll query(int u, int l, int r, int x)
{
    ll ret = calc(best[u], x);
    if (l == r)
        return ret;
    int mid = (l + r) >> 1;
    if (x <= mid)
        return min(ret, query(u << 1, l, mid, x));
    return min(ret, query(u << 1 | 1, mid + 1, r, x));
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++)
        cin >> h[i];
    for (int i = 1; i <= n; i++)
    {
        cin >> w[i];
        pre[i] = pre[i - 1] + w[i];
    }
    dp[1] = 0;
    cnt = 1;
    p[1] = {-2 * h[1], dp[1] + h[1] * h[1] - pre[1]};
    insert(1, 0, Maxv, 1);
    for (int i = 2; i <= n; i++)
    {
        ll qv = query(1, 0, Maxv, (int)h[i]);
        dp[i] = h[i] * h[i] + pre[i - 1] + qv;
        cnt++;
        p[cnt] = {-2 * h[i], dp[i] + h[i] * h[i] - pre[i]};
        insert(1, 0, Maxv, cnt);
    }
    cout << dp[n] << '\n';
    return 0;
}
