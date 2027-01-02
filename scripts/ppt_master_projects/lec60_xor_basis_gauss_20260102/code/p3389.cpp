#include <bits/stdc++.h>
#define Maxn 105
using namespace std;
const double Eps = 1e-8;
int n;
double a[Maxn + 5][Maxn + 5];
int main()
{
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= n + 1; j++)
            cin >> a[i][j];
    }
    int row = 1;
    for (int col = 1; col <= n; col++)
    {
        int piv = row;
        for (int i = row + 1; i <= n; i++)
        {
            if (fabs(a[i][col]) > fabs(a[piv][col]))
                piv = i;
        }
        if (fabs(a[piv][col]) < Eps)
            continue;
        swap(a[row], a[piv]);
        double div = a[row][col];
        for (int j = col; j <= n + 1; j++)
            a[row][j] /= div;
        for (int i = 1; i <= n; i++)
        {
            if (i == row)
                continue;
            double f = a[i][col];
            for (int j = col; j <= n + 1; j++)
                a[i][j] -= f * a[row][j];
        }
        row++;
    }
    if (row <= n)
    {
        for (int i = row; i <= n; i++)
        {
            if (fabs(a[i][n + 1]) > Eps)
            {
                cout << "No Solution" << '\n';
                return 0;
            }
        }
        cout << "No Solution" << '\n';
        return 0;
    }
    for (int i = 1; i <= n; i++)
        printf("%.2f\n", a[i][n + 1]);
    return 0;
}
