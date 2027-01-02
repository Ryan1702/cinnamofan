#include <bits/stdc++.h>
#define Maxn 50000
using namespace std;
typedef long long ll;
int n, m, B;
int c[Maxn + 5], cnt[Maxn + 5];
ll cur, ansNum[Maxn + 5], ansDen[Maxn + 5];
struct node
{
    int l, r, id;
} q[Maxn + 5];
bool cmp(node x, node y)
{
    int bx = (x.l - 1) / B;
    int by = (y.l - 1) / B;
    if (bx != by)
        return bx < by;
    if (bx & 1)
        return x.r < y.r;
    return x.r > y.r;
}
void addPos(int x)
{
    cur += cnt[c[x]];
    cnt[c[x]]++;
}
void delPos(int x)
{
    cnt[c[x]]--;
    cur -= cnt[c[x]];
}
ll myGcd(ll a, ll b)
{
    while (b != 0)
    {
        ll tmp = a % b;
        a = b;
        b = tmp;
    }
    return a;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    B = max(1, (int)(n / sqrt(max(1, m))));
    for (int i = 1; i <= n; i++)
        cin >> c[i];
    for (int i = 1; i <= m; i++)
    {
        cin >> q[i].l >> q[i].r;
        q[i].id = i;
    }
    sort(q + 1, q + m + 1, cmp);
    int l = 1, r = 0;
    for (int i = 1; i <= m; i++)
    {
        if (q[i].l == q[i].r)
        {
            ansNum[q[i].id] = 0;
            ansDen[q[i].id] = 1;
            continue;
        }
        while (l > q[i].l)
            addPos(--l);
        while (r < q[i].r)
            addPos(++r);
        while (l < q[i].l)
            delPos(l++);
        while (r > q[i].r)
            delPos(r--);
        ll len = q[i].r - q[i].l + 1;
        ll den = len * (len - 1) / 2;
        ll g = myGcd(cur, den);
        ansNum[q[i].id] = cur / g;
        ansDen[q[i].id] = den / g;
    }
    for (int i = 1; i <= m; i++)
        cout << ansNum[i] << '/' << ansDen[i] << '\n';
    return 0;
}
