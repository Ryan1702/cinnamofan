#include <bits/stdc++.h>
#define Maxn 200
#define INF 0x3f3f3f3f
using namespace std;
int a[Maxn + 5], pre[Maxn + 5];
int dpMin[Maxn + 5][Maxn + 5];
int opt[Maxn + 5][Maxn + 5];
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin >> n;
    int m = 2 * n;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
        a[i + n] = a[i];
    }
    for (int i = 1; i <= m; i++)
    {
        pre[i] = pre[i - 1] + a[i];
        opt[i][i] = i;
    }
    for (int len = 2; len <= n; len++)
    {
        for (int l = 1; l + len - 1 <= m; l++)
        {
            int r = l + len - 1;
            dpMin[l][r] = INF;
            int st = opt[l][r - 1];
            int ed = opt[l + 1][r];
            for (int k = st; k <= ed && k < r; k++)
            {
                int val = dpMin[l][k] + dpMin[k + 1][r] + pre[r] - pre[l - 1];
                if (val < dpMin[l][r])
                {
                    dpMin[l][r] = val;
                    opt[l][r] = k;
                }
            }
        }
    }
    int ans = INF;
    for (int i = 1; i <= n; i++)
        ans = min(ans, dpMin[i][i + n - 1]);
    cout << ans << '\n';
    return 0;
}
