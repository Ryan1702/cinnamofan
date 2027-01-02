#include <bits/stdc++.h>
#define Maxn 100000
#define Maxx 39989
using namespace std;
const double EPS = 1e-9;
const int MODX = 39989;
const int MODY = 1000000000;
struct line
{
    double k, b;
} p[Maxn + 5];
int cnt;
int best[Maxx << 2];
double calc(int id, int x)
{
    return p[id].k * x + p[id].b;
}
int cmp(double a, double b)
{
    if (a - b > EPS)
        return 1;
    if (b - a > EPS)
        return -1;
    return 0;
}
void addLine(int x0, int y0, int x1, int y1)
{
    cnt++;
    if (x0 == x1)
    {
        p[cnt].k = 0.0;
        p[cnt].b = max(y0, y1);
    }
    else
    {
        p[cnt].k = 1.0 * (y1 - y0) / (x1 - x0);
        p[cnt].b = y0 - p[cnt].k * x0;
    }
}
void upd(int u, int l, int r, int id)
{
    int &cur = best[u];
    int mid = (l + r) >> 1;
    int cMid = cmp(calc(id, mid), calc(cur, mid));
    if (cMid == 1 || (cMid == 0 && id < cur))
        swap(id, cur);
    int cL = cmp(calc(id, l), calc(cur, l));
    int cR = cmp(calc(id, r), calc(cur, r));
    if (cL == 1 || (cL == 0 && id < cur))
        upd(u << 1, l, mid, id);
    if (cR == 1 || (cR == 0 && id < cur))
        upd(u << 1 | 1, mid + 1, r, id);
}
void update(int u, int l, int r, int L, int R, int id)
{
    if (L <= l && r <= R)
    {
        upd(u, l, r, id);
        return;
    }
    int mid = (l + r) >> 1;
    if (L <= mid)
        update(u << 1, l, mid, L, R, id);
    if (R > mid)
        update(u << 1 | 1, mid + 1, r, L, R, id);
}
pair<double, int> better(pair<double, int> a, pair<double, int> b)
{
    int c = cmp(a.first, b.first);
    if (c == 1)
        return a;
    if (c == -1)
        return b;
    return a.second < b.second ? a : b;
}
pair<double, int> query(int u, int l, int r, int x)
{
    pair<double, int> ret = make_pair(calc(best[u], x), best[u]);
    if (l == r)
        return ret;
    int mid = (l + r) >> 1;
    if (x <= mid)
        return better(ret, query(u << 1, l, mid, x));
    return better(ret, query(u << 1 | 1, mid + 1, r, x));
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int q, lastAns = 0;
    cin >> q;
    while (q--)
    {
        int op;
        cin >> op;
        if (op == 0)
        {
            int k;
            cin >> k;
            k = (k + lastAns - 1) % MODX + 1;
            lastAns = query(1, 1, MODX, k).second;
            cout << lastAns << '\n';
        }
        else
        {
            int x0, y0, x1, y1;
            cin >> x0 >> y0 >> x1 >> y1;
            x0 = (x0 + lastAns - 1) % MODX + 1;
            y0 = (y0 + lastAns - 1) % MODY + 1;
            x1 = (x1 + lastAns - 1) % MODX + 1;
            y1 = (y1 + lastAns - 1) % MODY + 1;
            if (x0 > x1)
            {
                swap(x0, x1);
                swap(y0, y1);
            }
            addLine(x0, y0, x1, y1);
            update(1, 1, MODX, x0, x1, cnt);
        }
    }
    return 0;
}
