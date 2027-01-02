#include <bits/stdc++.h>
#define Maxn 200000
using namespace std;
int n, m, B, sz;
int a[Maxn + 5], b[Maxn + 5], bel[Maxn + 5];
int mn[Maxn + 5], mx[Maxn + 5];
int tmpMn[Maxn + 5], tmpMx[Maxn + 5];
int ans[Maxn + 5], rec[Maxn + 5], top;
struct node
{
    int l, r, id;
} q[Maxn + 5];
bool cmp(node x, node y)
{
    if (bel[x.l] != bel[y.l])
        return bel[x.l] < bel[y.l];
    return x.r < y.r;
}
int brute(int l, int r)
{
    int ret = 0;
    for (int i = l; i <= r; i++)
    {
        int v = a[i];
        if (!tmpMn[v])
            tmpMn[v] = i;
        ret = max(ret, i - tmpMn[v]);
    }
    for (int i = l; i <= r; i++)
        tmpMn[a[i]] = 0;
    return ret;
}
void solve()
{
    int i = 1;
    while (i <= m)
    {
        int blk = bel[q[i].l];
        int br = min(n, blk * B);
        int r = br, cur = 0;
        top = 0;
        while (i <= m && bel[q[i].l] == blk)
        {
            int ql = q[i].l, qr = q[i].r;
            if (bel[ql] == bel[qr])
            {
                ans[q[i].id] = brute(ql, qr);
                i++;
                continue;
            }
            while (r < qr)
            {
                r++;
                int v = a[r];
                if (!mn[v])
                {
                    mn[v] = r;
                    rec[++top] = v;
                }
                mx[v] = r;
                cur = max(cur, mx[v] - mn[v]);
            }
            int save = cur;
            for (int j = br; j >= ql; j--)
            {
                int v = a[j];
                if (!tmpMx[v])
                    tmpMx[v] = j;
                int far = mx[v] ? mx[v] : tmpMx[v];
                save = max(save, far - j);
            }
            for (int j = br; j >= ql; j--)
                tmpMx[a[j]] = 0;
            ans[q[i].id] = save;
            i++;
        }
        for (int k = 1; k <= top; k++)
        {
            mn[rec[k]] = 0;
            mx[rec[k]] = 0;
        }
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n;
    B = max(1, (int)sqrt(n));
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
        b[i] = a[i];
        bel[i] = (i - 1) / B + 1;
    }
    sort(b + 1, b + n + 1);
    sz = unique(b + 1, b + n + 1) - (b + 1);
    for (int i = 1; i <= n; i++)
        a[i] = lower_bound(b + 1, b + sz + 1, a[i]) - b;
    cin >> m;
    for (int i = 1; i <= m; i++)
    {
        cin >> q[i].l >> q[i].r;
        q[i].id = i;
    }
    sort(q + 1, q + m + 1, cmp);
    solve();
    for (int i = 1; i <= m; i++)
        cout << ans[i] << '\n';
    return 0;
}
