#include <bits/stdc++.h>
#define Maxn 150000
#define Maxb 400
using namespace std;
typedef long long ll;
int n, m, B;
int a[Maxn + 5];
ll f[Maxb + 5][Maxb + 5];
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    B = max(1, (int)sqrt(n));
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
        for (int p = 1; p <= B; p++)
            f[p][i % p] += a[i];
    }
    while (m--)
    {
        char op;
        int x, y;
        cin >> op >> x >> y;
        if (op == 'A')
        {
            if (x <= B)
                cout << f[x][y] << '\n';
            else
            {
                ll ret = 0;
                for (int i = y; i <= n; i += x)
                    ret += a[i];
                cout << ret << '\n';
            }
        }
        else
        {
            int delta = y - a[x];
            for (int p = 1; p <= B; p++)
                f[p][x % p] += delta;
            a[x] = y;
        }
    }
    return 0;
}
