#include <bits/stdc++.h>
#define Maxn 1005
#define Maxm 2005
using namespace std;
int n, m, ans;
bitset<Maxn + 5> a[Maxm + 5];
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= m; i++)
    {
        string s;
        int res;
        cin >> s >> res;
        for (int j = 0; j < n; j++)
            a[i][j + 1] = (s[j] - '0');
        a[i][n + 1] = res;
    }
    for (int col = 1; col <= n; col++)
    {
        int piv = -1;
        for (int i = col; i <= m; i++)
        {
            if (a[i][col])
            {
                piv = i;
                break;
            }
        }
        if (piv == -1)
        {
            cout << "Cannot Determine" << '\n';
            return 0;
        }
        ans = max(ans, piv);
        if (piv != col)
            swap(a[col], a[piv]);
        for (int i = 1; i <= m; i++)
        {
            if (i != col && a[i][col])
                a[i] ^= a[col];
        }
    }
    cout << ans << '\n';
    for (int i = 1; i <= n; i++)
        cout << (a[i][n + 1] ? "?y7M#" : "Earth") << '\n';
    return 0;
}
