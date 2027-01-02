#include <bits/stdc++.h>
#define Maxn 300000
using namespace std;
typedef long long ll;
int n, m, k;
ll need[Maxn + 5], tr[Maxn + 5];
int ans[Maxn + 5];
int id[Maxn + 5], q1[Maxn + 5], q2[Maxn + 5];
vector<int> own[Maxn + 5];
struct node
{
    int l, r;
    ll v;
} met[Maxn + 5];
int lowbit(int x)
{
    return x & (-x);
}
void add(int x, ll v)
{
    for (int i = x; i <= m; i += lowbit(i))
        tr[i] += v;
}
ll ask(int x)
{
    ll ret = 0;
    for (int i = x; i > 0; i -= lowbit(i))
        ret += tr[i];
    return ret;
}
void applyMeteor(int idx, int sgn)
{
    ll v = met[idx].v * sgn;
    if (met[idx].l <= met[idx].r)
    {
        add(met[idx].l, v);
        if (met[idx].r + 1 <= m)
            add(met[idx].r + 1, -v);
    }
    else
    {
        add(met[idx].l, v);
        add(1, v);
        if (met[idx].r + 1 <= m)
            add(met[idx].r + 1, -v);
    }
}
void solve(int vl, int vr, int ql, int qr)
{
    if (ql > qr)
        return;
    if (vl == vr)
    {
        for (int i = ql; i <= qr; i++)
            ans[id[i]] = vl;
        return;
    }
    int mid = (vl + vr) >> 1;
    for (int i = vl; i <= mid; i++)
        applyMeteor(i, 1);
    int c1 = 0, c2 = 0;
    for (int i = ql; i <= qr; i++)
    {
        int u = id[i];
        ll got = 0;
        for (int pos : own[u])
        {
            got += ask(pos);
            if (got >= need[u])
                break;
        }
        if (got >= need[u])
            q1[++c1] = u;
        else
        {
            need[u] -= got;
            q2[++c2] = u;
        }
    }
    for (int i = vl; i <= mid; i++)
        applyMeteor(i, -1);
    for (int i = 1; i <= c1; i++)
        id[ql + i - 1] = q1[i];
    for (int i = 1; i <= c2; i++)
        id[ql + c1 + i - 1] = q2[i];
    solve(vl, mid, ql, ql + c1 - 1);
    solve(mid + 1, vr, ql + c1, qr);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= m; i++)
    {
        int o;
        cin >> o;
        own[o].push_back(i);
    }
    for (int i = 1; i <= n; i++)
    {
        cin >> need[i];
        id[i] = i;
    }
    cin >> k;
    for (int i = 1; i <= k; i++)
        cin >> met[i].l >> met[i].r >> met[i].v;
    solve(1, k + 1, 1, n);
    for (int i = 1; i <= n; i++)
    {
        if (ans[i] == k + 1)
            cout << "NIE" << '\n';
        else
            cout << ans[i] << '\n';
    }
    return 0;
}
