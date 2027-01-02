#include <bits/stdc++.h>
#define Maxn 100000
#define Maxq 300000
using namespace std;
int n, m, tot, qcnt;
int a[Maxn + 5], tr[Maxn + 5], ans[Maxn + 5];
struct node
{
    int op, x, y, k, id;
} q[Maxq + 5], q1[Maxq + 5], q2[Maxq + 5];
int lowbit(int x)
{
    return x & (-x);
}
void add(int x, int v)
{
    for (int i = x; i <= n; i += lowbit(i))
        tr[i] += v;
}
int ask(int x)
{
    int ret = 0;
    for (int i = x; i > 0; i -= lowbit(i))
        ret += tr[i];
    return ret;
}
void solve(int vl, int vr, int ql, int qr)
{
    if (ql > qr)
        return;
    if (vl == vr)
    {
        for (int i = ql; i <= qr; i++)
        {
            if (q[i].op == 2)
                ans[q[i].id] = vl;
        }
        return;
    }
    int mid = (vl + vr) >> 1;
    int c1 = 0, c2 = 0;
    for (int i = ql; i <= qr; i++)
    {
        if (q[i].op == 1)
        {
            if (q[i].y <= mid)
            {
                add(q[i].x, q[i].k);
                q1[++c1] = q[i];
            }
            else
                q2[++c2] = q[i];
        }
        else
        {
            int cnt = ask(q[i].y) - ask(q[i].x - 1);
            if (q[i].k <= cnt)
                q1[++c1] = q[i];
            else
            {
                q[i].k -= cnt;
                q2[++c2] = q[i];
            }
        }
    }
    for (int i = 1; i <= c1; i++)
    {
        if (q1[i].op == 1)
            add(q1[i].x, -q1[i].k);
    }
    for (int i = 1; i <= c1; i++)
        q[ql + i - 1] = q1[i];
    for (int i = 1; i <= c2; i++)
        q[ql + c1 + i - 1] = q2[i];
    solve(vl, mid, ql, ql + c1 - 1);
    solve(mid + 1, vr, ql + c1, qr);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
        q[++tot] = {1, i, a[i], 1, 0};
    }
    for (int i = 1; i <= m; i++)
    {
        char op;
        cin >> op;
        if (op == 'Q')
        {
            int l, r, k;
            cin >> l >> r >> k;
            q[++tot] = {2, l, r, k, ++qcnt};
        }
        else
        {
            int pos, val;
            cin >> pos >> val;
            q[++tot] = {1, pos, a[pos], -1, 0};
            a[pos] = val;
            q[++tot] = {1, pos, a[pos], 1, 0};
        }
    }
    solve(0, 1000000000, 1, tot);
    for (int i = 1; i <= qcnt; i++)
        cout << ans[i] << '\n';
    return 0;
}
