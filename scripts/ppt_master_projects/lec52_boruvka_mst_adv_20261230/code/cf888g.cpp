#include <bits/stdc++.h>
#define Maxn 200000
using namespace std;
typedef long long ll;
int n, a[Maxn + 5], ch[Maxn * 30 + 5][2], L[Maxn * 30 + 5], R[Maxn * 30 + 5], tot = 1;
ll ans;
void insert(int x, int idx)
{
    int u = 1;
    for (int i = 29; i >= 0; i--)
    {
        int b = (x >> i) & 1;
        if (!ch[u][b])
        {
            ch[u][b] = ++tot;
            L[tot] = idx;
        }
        u = ch[u][b];
        R[u] = idx;
    }
}
int queryMin(int u, int x, int bit)
{
    int res = 0;
    for (int i = bit; i >= 0; i--)
    {
        int b = (x >> i) & 1;
        if (ch[u][b])
            u = ch[u][b];
        else
        {
            u = ch[u][b ^ 1];
            res |= (1 << i);
        }
    }
    return res;
}
void solve(int u, int bit)
{
    if (!u || bit < 0)
        return;
    int ls = ch[u][0], rs = ch[u][1];
    if (ls && rs)
    {
        int best = INT_MAX;
        for (int i = L[ls]; i <= R[ls]; i++)
        {
            int cur = (1 << bit) | queryMin(rs, a[i], bit - 1);
            best = min(best, cur);
        }
        ans += best;
    }
    solve(ls, bit - 1);
    solve(rs, bit - 1);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++)
        cin >> a[i];
    sort(a + 1, a + n + 1);
    for (int i = 1; i <= n; i++)
        insert(a[i], i);
    solve(1, 29);
    cout << ans << '\n';
    return 0;
}
