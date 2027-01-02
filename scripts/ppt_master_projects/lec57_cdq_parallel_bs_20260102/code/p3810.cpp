#include <bits/stdc++.h>
#define Maxn 100000
#define Maxk 200000
using namespace std;
int n, k, m;
int tr[Maxk + 5], ans[Maxn + 5];
struct node
{
    int a, b, c, w, res;
} p[Maxn + 5], q[Maxn + 5], tmp[Maxn + 5];
bool cmpA(node x, node y)
{
    if (x.a != y.a)
        return x.a < y.a;
    if (x.b != y.b)
        return x.b < y.b;
    return x.c < y.c;
}
int lowbit(int x)
{
    return x & (-x);
}
void add(int x, int v)
{
    for (int i = x; i <= k; i += lowbit(i))
        tr[i] += v;
}
int ask(int x)
{
    int ret = 0;
    for (int i = x; i > 0; i -= lowbit(i))
        ret += tr[i];
    return ret;
}
void cdq(int l, int r)
{
    if (l >= r)
        return;
    int mid = (l + r) >> 1;
    cdq(l, mid);
    cdq(mid + 1, r);
    int i = l, j = mid + 1, t = l;
    while (i <= mid && j <= r)
    {
        if (q[i].b <= q[j].b)
        {
            add(q[i].c, q[i].w);
            tmp[t++] = q[i++];
        }
        else
        {
            q[j].res += ask(q[j].c);
            tmp[t++] = q[j++];
        }
    }
    while (i <= mid)
    {
        add(q[i].c, q[i].w);
        tmp[t++] = q[i++];
    }
    while (j <= r)
    {
        q[j].res += ask(q[j].c);
        tmp[t++] = q[j++];
    }
    for (int x = l; x <= mid; x++)
        add(q[x].c, -q[x].w);
    for (int x = l; x <= r; x++)
        q[x] = tmp[x];
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> k;
    for (int i = 1; i <= n; i++)
        cin >> p[i].a >> p[i].b >> p[i].c;
    sort(p + 1, p + n + 1, cmpA);
    int cnt = 0;
    for (int i = 1; i <= n; i++)
    {
        cnt++;
        if (i == n || p[i].a != p[i + 1].a ||
            p[i].b != p[i + 1].b || p[i].c != p[i + 1].c)
        {
            q[++m] = {p[i].a, p[i].b, p[i].c, cnt, 0};
            cnt = 0;
        }
    }
    cdq(1, m);
    for (int i = 1; i <= m; i++)
        ans[q[i].res + q[i].w - 1] += q[i].w;
    for (int i = 0; i < n; i++)
        cout << ans[i] << '\n';
    return 0;
}
