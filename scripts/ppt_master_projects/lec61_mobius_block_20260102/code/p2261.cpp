#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    ll n, k;
    cin >> n >> k;
    ll ans = n * k;
    ll lim = min(n, k);
    for (ll l = 1, r = 0; l <= lim; l = r + 1)
    {
        ll q = k / l;
        r = min(lim, k / q);
        ll len = r - l + 1;
        ll sumIdx = (l + r) * len / 2;
        ans -= q * sumIdx;
    }
    cout << ans << '\n';
    return 0;
}
