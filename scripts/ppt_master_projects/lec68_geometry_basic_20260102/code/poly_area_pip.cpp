#include <iostream>
#include <vector>
#include <cmath>
#include <iomanip>
using namespace std;
typedef long long ll;
typedef __int128 i128;
struct Pt
{
    ll x, y;
};
Pt operator-(Pt a, Pt b)
{
    return {a.x - b.x, a.y - b.y};
}
i128 cross(Pt a, Pt b)
{
    return (i128)a.x * b.y - (i128)a.y * b.x;
}
i128 dot(Pt a, Pt b)
{
    return (i128)a.x * b.x + (i128)a.y * b.y;
}
bool on_seg(Pt p, Pt a, Pt b)
{
    return cross(a - p, b - p) == 0 && dot(a - p, b - p) <= 0;
}
i128 area2(const vector<Pt> &poly)
{
    int n = (int)poly.size();
    i128 res = 0;
    for (int i = 0; i < n; i++)
        res += cross(poly[i], poly[(i + 1) % n]);
    return res < 0 ? -res : res;
}
int in_polygon(Pt p, const vector<Pt> &poly)
{
    int n = (int)poly.size();
    int wn = 0;
    for (int i = 0; i < n; i++)
    {
        Pt a = poly[i], b = poly[(i + 1) % n];
        if (on_seg(p, a, b))
            return 0;
        i128 k = cross(b - a, p - a);
        ll d1 = a.y - p.y, d2 = b.y - p.y;
        if (k > 0 && d1 <= 0 && d2 > 0)
            wn++;
        if (k < 0 && d2 <= 0 && d1 > 0)
            wn--;
    }
    return wn != 0 ? 1 : -1;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<Pt> poly(n);
    for (int i = 0; i < n; i++)
        cin >> poly[i].x >> poly[i].y;
    i128 s2 = area2(poly);
    cout << fixed << setprecision(1) << (long double)s2 / 2;
    cout << "\n";
    while (q--)
    {
        Pt p;
        cin >> p.x >> p.y;
        int r = in_polygon(p, poly);
        if (r == 1)
            cout << "IN\n";
        else if (r == 0)
            cout << "ON\n";
        else
            cout << "OUT\n";
    }
    return 0;
}
