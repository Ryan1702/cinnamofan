#include <bits/stdc++.h>
#define Maxn 50000
using namespace std;
typedef long long ll;
typedef __int128 i128;
ll pre[Maxn + 5], dp[Maxn + 5];
int q[Maxn + 5];
ll getX(int j)
{
    return pre[j];
}
ll getY(int j)
{
    return dp[j] + pre[j] * pre[j];
}
bool popFront(int j1, int j2, ll k)
{
    i128 dy = (i128)getY(j2) - getY(j1);
    i128 dx = (i128)getX(j2) - getX(j1);
    return dy <= (i128)k * dx;
}
bool popBack(int j1, int j2, int j3)
{
    i128 x1 = getX(j2) - getX(j1);
    i128 y1 = getY(j2) - getY(j1);
    i128 x2 = getX(j3) - getX(j2);
    i128 y2 = getY(j3) - getY(j2);
    return y1 * x2 >= y2 * x1;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    ll L;
    cin >> n >> L;
    ll C = L + 1;
    for (int i = 1; i <= n; i++)
    {
        ll x;
        cin >> x;
        pre[i] = pre[i - 1] + x + 1;
    }
    int hh = 1, tt = 1;
    q[1] = 0;
    for (int i = 1; i <= n; i++)
    {
        ll a = pre[i] - C;
        ll k = 2 * a;
        while (hh < tt && popFront(q[hh], q[hh + 1], k))
            hh++;
        int j = q[hh];
        ll d = pre[i] - pre[j] - C;
        dp[i] = dp[j] + d * d;
        while (hh < tt && popBack(q[tt - 1], q[tt], i))
            tt--;
        q[++tt] = i;
    }
    cout << dp[n] << '\n';
    return 0;
}
