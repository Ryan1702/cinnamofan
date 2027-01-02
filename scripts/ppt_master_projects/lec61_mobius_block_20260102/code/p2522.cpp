#include <bits/stdc++.h>
#define Maxn 50000
using namespace std;
typedef long long ll;
int primes[Maxn + 5], pcnt;
int mu[Maxn + 5], preMu[Maxn + 5];
bool isComp[Maxn + 5];
void sieve(int n)
{
    mu[1] = 1;
    for (int i = 2; i <= n; i++)
    {
        if (!isComp[i])
        {
            primes[++pcnt] = i;
            mu[i] = -1;
        }
        for (int j = 1; j <= pcnt; j++)
        {
            int p = primes[j];
            if (i * p > n)
                break;
            isComp[i * p] = true;
            if (i % p == 0)
            {
                mu[i * p] = 0;
                break;
            }
            mu[i * p] = -mu[i];
        }
    }
    for (int i = 1; i <= n; i++)
        preMu[i] = preMu[i - 1] + mu[i];
}
ll calc(int n, int m)
{
    if (n <= 0 || m <= 0)
        return 0;
    if (n > m)
        swap(n, m);
    ll ret = 0;
    for (int l = 1, r = 0; l <= n; l = r + 1)
    {
        int qn = n / l, qm = m / l;
        r = min(n / qn, m / qm);
        ll s = preMu[r] - preMu[l - 1];
        ret += s * qn * qm;
    }
    return ret;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    sieve(Maxn);
    int T;
    cin >> T;
    while (T--)
    {
        int a, b, c, d, k;
        cin >> a >> b >> c >> d >> k;
        int n1 = b / k, m1 = d / k;
        int n0 = (a - 1) / k, m0 = (c - 1) / k;
        ll ans = calc(n1, m1) - calc(n0, m1) - calc(n1, m0) + calc(n0, m0);
        cout << ans << '\n';
    }
    return 0;
}
