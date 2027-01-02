#include <bits/stdc++.h>
#define Maxn 50
using namespace std;
typedef long long ll;
int n;
ll p[65];
bool zero;
void insert(ll x)
{
    for (int i = 60; i >= 0; i--)
    {
        if (!((x >> i) & 1LL))
            continue;
        if (!p[i])
        {
            p[i] = x;
            return;
        }
        x ^= p[i];
    }
    zero = true;
}
ll queryMax()
{
    ll ret = 0;
    for (int i = 60; i >= 0; i--)
    {
        if ((ret ^ p[i]) > ret)
            ret ^= p[i];
    }
    return ret;
}
vector<ll> buildRREF()
{
    for (int i = 60; i >= 0; i--)
    {
        for (int j = i - 1; j >= 0; j--)
        {
            if ((p[i] >> j) & 1LL)
                p[i] ^= p[j];
        }
    }
    vector<ll> base;
    for (int i = 0; i <= 60; i++)
    {
        if (p[i])
            base.push_back(p[i]);
    }
    return base;
}
ll queryKth(ll k, const vector<ll> &base)
{
    if (zero)
        k--;
    if (k == 0)
        return 0;
    int sz = (int)base.size();
    if (sz < 61 && k >= (1LL << sz))
        return -1;
    ll ret = 0;
    for (int i = 0; i < sz; i++)
    {
        if ((k >> i) & 1LL)
            ret ^= base[i];
    }
    return ret;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        ll x;
        cin >> x;
        insert(x);
    }
    cout << queryMax() << '\n';
    return 0;
}
