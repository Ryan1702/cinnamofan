#include <bits/stdc++.h>
#define Maxn 10000000
using namespace std;
typedef long long ll;
const ll MOD = 20101009;
int primes[Maxn / 10 + 5], pcnt;
int mu[Maxn + 5];
int pre[Maxn + 5];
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
    {
        ll val = 1LL * i * i % MOD;
        val = val * (mu[i] + MOD) % MOD;
        pre[i] = (pre[i - 1] + val) % MOD;
    }
}
ll sumSeq(ll x)
{
    return x * (x + 1) / 2 % MOD;
}
ll calcF(int n, int m)
{
    ll ret = 0;
    int lim = min(n, m);
    for (int l = 1, r = 0; l <= lim; l = r + 1)
    {
        int qn = n / l, qm = m / l;
        r = min(n / qn, m / qm);
        ll sMu = (pre[r] - pre[l - 1] + MOD) % MOD;
        ll prod = sumSeq(qn) * sumSeq(qm) % MOD;
        ret = (ret + sMu * prod) % MOD;
    }
    return ret;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, m;
    cin >> n >> m;
    if (n > m)
        swap(n, m);
    sieve(n);
    ll ans = 0;
    for (int l = 1, r = 0; l <= n; l = r + 1)
    {
        int qn = n / l, qm = m / l;
        r = min(n / qn, m / qm);
        ll sD = (sumSeq(r) - sumSeq(l - 1) + MOD) % MOD;
        ans = (ans + sD * calcF(qn, qm)) % MOD;
    }
    cout << ans << '\n';
    return 0;
}
