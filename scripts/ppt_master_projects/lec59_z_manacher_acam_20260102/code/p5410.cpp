#include <bits/stdc++.h>
#define Maxn 2000000
using namespace std;
typedef long long ll;
int n, m;
int z[Maxn + 5], p[Maxn + 5];
string a, b;
void buildZ()
{
    z[0] = m;
    int l = 0, r = 0;
    for (int i = 1; i < m; i++)
    {
        if (i <= r)
            z[i] = min(r - i + 1, z[i - l]);
        while (i + z[i] < m && b[z[i]] == b[i + z[i]])
            z[i]++;
        if (i + z[i] - 1 > r)
        {
            l = i;
            r = i + z[i] - 1;
        }
    }
}
void buildP()
{
    int l = 0, r = -1;
    for (int i = 0; i < n; i++)
    {
        if (i <= r)
            p[i] = min(r - i + 1, z[i - l]);
        while (i + p[i] < n && p[i] < m &&
               a[i + p[i]] == b[p[i]])
            p[i]++;
        if (i + p[i] - 1 > r)
        {
            l = i;
            r = i + p[i] - 1;
        }
    }
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> a >> b;
    n = (int)a.size();
    m = (int)b.size();
    buildZ();
    buildP();
    ll ansZ = 0, ansP = 0;
    for (int i = 0; i < m; i++)
        ansZ ^= (ll)(i + 1) * (z[i] + 1);
    for (int i = 0; i < n; i++)
        ansP ^= (ll)(i + 1) * (p[i] + 1);
    cout << ansZ << '\n' << ansP << '\n';
    return 0;
}
