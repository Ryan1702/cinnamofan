#include <bits/stdc++.h>
#define Maxn 100000
#define Maxb 350
using namespace std;
typedef long long ll;
int n, q, B;
ll a[Maxn + 5], sum[Maxb + 5], tag[Maxb + 5];
int bel[Maxn + 5], L[Maxb + 5], R[Maxb + 5];
void init()
{
    B = max(1, (int)sqrt(n));
    int cnt = (n + B - 1) / B;
    for (int i = 1; i <= cnt; i++)
    {
        L[i] = (i - 1) * B + 1;
        R[i] = min(n, i * B);
        for (int j = L[i]; j <= R[i]; j++)
        {
            bel[j] = i;
            sum[i] += a[j];
        }
    }
}
void add(int l, int r, ll v)
{
    int bl = bel[l], br = bel[r];
    if (bl == br)
    {
        for (int i = l; i <= r; i++)
            a[i] += v;
        sum[bl] += (r - l + 1) * v;
        return;
    }
    for (int i = l; i <= R[bl]; i++)
        a[i] += v;
    sum[bl] += (R[bl] - l + 1) * v;
    for (int i = bl + 1; i < br; i++)
        tag[i] += v;
    for (int i = L[br]; i <= r; i++)
        a[i] += v;
    sum[br] += (r - L[br] + 1) * v;
}
ll query(int l, int r)
{
    int bl = bel[l], br = bel[r];
    ll ret = 0;
    if (bl == br)
    {
        for (int i = l; i <= r; i++)
            ret += a[i] + tag[bl];
        return ret;
    }
    for (int i = l; i <= R[bl]; i++)
        ret += a[i] + tag[bl];
    for (int i = bl + 1; i < br; i++)
        ret += sum[i] + tag[i] * (R[i] - L[i] + 1);
    for (int i = L[br]; i <= r; i++)
        ret += a[i] + tag[br];
    return ret;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> q;
    for (int i = 1; i <= n; i++)
        cin >> a[i];
    init();
    while (q--)
    {
        int op, l, r;
        cin >> op >> l >> r;
        if (op == 1)
        {
            ll v;
            cin >> v;
            add(l, r, v);
        }
        else
            cout << query(l, r) << '\n';
    }
    return 0;
}
