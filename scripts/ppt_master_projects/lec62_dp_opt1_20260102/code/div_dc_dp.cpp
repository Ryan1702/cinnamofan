#include <bits/stdc++.h>
#define Maxn 5000
#define INF 0x3f3f3f3f3f3f3f3f
using namespace std;
typedef long long ll;
ll pre[Maxn + 5];
ll f[Maxn + 5], g[Maxn + 5];
ll cost(int l, int r)
{
    ll s = pre[r] - pre[l - 1];
    return s * s;
}
void solve(int l, int r, int optL, int optR)
{
    if (l > r)
        return;
    int mid = (l + r) >> 1;
    ll best = INF;
    int pos = optL;
    int lim = min(mid - 1, optR);
    for (int k = optL; k <= lim; k++)
    {
        ll val = f[k] + cost(k + 1, mid);
        if (val < best)
        {
            best = val;
            pos = k;
        }
    }
    g[mid] = best;
    solve(l, mid - 1, optL, pos);
    solve(mid + 1, r, pos, optR);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
    {
        ll x;
        cin >> x;
        pre[i] = pre[i - 1] + x;
        f[i] = cost(1, i);
    }
    for (int layer = 2; layer <= m; layer++)
    {
        solve(layer, n, layer - 1, n - 1);
        for (int i = layer; i <= n; i++)
            f[i] = g[i];
    }
    cout << f[n] << '\n';
    return 0;
}
