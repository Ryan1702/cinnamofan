#include <bits/stdc++.h>
#define Maxw 40000
using namespace std;
int dp[Maxw + 5], g[Maxw + 5];
int q[Maxw + 5];
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, W;
    cin >> n >> W;
    for (int i = 1; i <= n; i++)
    {
        int v, w, m;
        cin >> v >> w >> m;
        for (int j = 0; j <= W; j++)
            g[j] = dp[j];
        for (int r = 0; r < w; r++)
        {
            int hh = 1, tt = 0;
            for (int j = r; j <= W; j += w)
            {
                while (hh <= tt && j - q[hh] > m * w)
                    hh++;
                if (hh <= tt)
                {
                    int k = q[hh];
                    int cand = g[k] + (j - k) / w * v;
                    if (cand > dp[j])
                        dp[j] = cand;
                }
                while (hh <= tt)
                {
                    int back = q[tt];
                    int lhs = g[j] - (j - r) / w * v;
                    int rhs = g[back] - (back - r) / w * v;
                    if (lhs >= rhs)
                        tt--;
                    else
                        break;
                }
                q[++tt] = j;
            }
        }
    }
    cout << dp[W] << '\n';
    return 0;
}
