#include <bits/stdc++.h>
#define Maxn 100000
using namespace std;
typedef long long ll;
ll a[Maxn + 5];
struct node
{
    ll sum, mx;
} t[Maxn << 2];
void pushup(int u)
{
    t[u].sum = t[u << 1].sum + t[u << 1 | 1].sum;
    t[u].mx = max(t[u << 1].mx, t[u << 1 | 1].mx);
}
void build(int u, int l, int r)
{
    if (l == r)
    {
        t[u].sum = a[l];
        t[u].mx = a[l];
        return;
    }
    int mid = (l + r) >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    pushup(u);
}
void update(int u, int l, int r, int L, int R)
{
    if (t[u].mx <= 1)
        return;
    if (l == r)
    {
        t[u].sum = (ll)sqrt((long double)t[u].sum);
        t[u].mx = t[u].sum;
        return;
    }
    int mid = (l + r) >> 1;
    if (L <= mid)
        update(u << 1, l, mid, L, R);
    if (R > mid)
        update(u << 1 | 1, mid + 1, r, L, R);
    pushup(u);
}
ll query(int u, int l, int r, int L, int R)
{
    if (L <= l && r <= R)
        return t[u].sum;
    int mid = (l + r) >> 1;
    ll ret = 0;
    if (L <= mid)
        ret += query(u << 1, l, mid, L, R);
    if (R > mid)
        ret += query(u << 1 | 1, mid + 1, r, L, R);
    return ret;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, m;
    cin >> n;
    for (int i = 1; i <= n; i++)
        cin >> a[i];
    build(1, 1, n);
    cin >> m;
    while (m--)
    {
        int op, l, r;
        cin >> op >> l >> r;
        if (l > r)
            swap(l, r);
        if (op == 0)
            update(1, 1, n, l, r);
        else
            cout << query(1, 1, n, l, r) << '\n';
    }
    return 0;
}
