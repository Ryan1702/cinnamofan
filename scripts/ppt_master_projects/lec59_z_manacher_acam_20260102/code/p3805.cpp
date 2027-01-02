#include <bits/stdc++.h>
#define Maxn 11000000
using namespace std;
int n, ans;
int d[Maxn * 2 + 10];
char s[Maxn + 5], t[Maxn * 2 + 10];
int main()
{
    scanf("%s", s);
    int len = (int)strlen(s);
    t[0] = '^';
    t[++n] = '#';
    for (int i = 0; i < len; i++)
    {
        t[++n] = s[i];
        t[++n] = '#';
    }
    t[n + 1] = '$';
    int mid = 0, r = 0;
    for (int i = 1; i <= n; i++)
    {
        if (i < r)
            d[i] = min(d[2 * mid - i], r - i);
        else
            d[i] = 1;
        while (t[i - d[i]] == t[i + d[i]])
            d[i]++;
        if (i + d[i] > r)
        {
            mid = i;
            r = i + d[i];
        }
        ans = max(ans, d[i] - 1);
    }
    printf("%d\n", ans);
    return 0;
}
