#include <iostream>
#include <algorithm>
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
int sgn(i128 v)
{
    return (v > 0) - (v < 0);
}
bool on_seg(Pt p, Pt a, Pt b)
{
    if (cross(a - p, b - p) != 0)
        return false;
    return dot(a - p, b - p) <= 0;
}
bool seg_intersect(Pt a, Pt b, Pt c, Pt d)
{
    if (max(a.x, b.x) < min(c.x, d.x))
        return false;
    if (max(c.x, d.x) < min(a.x, b.x))
        return false;
    if (max(a.y, b.y) < min(c.y, d.y))
        return false;
    if (max(c.y, d.y) < min(a.y, b.y))
        return false;
    int s1 = sgn(cross(b - a, c - a));
    int s2 = sgn(cross(b - a, d - a));
    int s3 = sgn(cross(d - c, a - c));
    int s4 = sgn(cross(d - c, b - c));
    if (s1 * s2 < 0 && s3 * s4 < 0)
        return true;
    return on_seg(c, a, b) || on_seg(d, a, b) ||
           on_seg(a, c, d) || on_seg(b, c, d);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    while (q--)
    {
        Pt a, b, c, d;
        cin >> a.x >> a.y >> b.x >> b.y;
        cin >> c.x >> c.y >> d.x >> d.y;
        cout << (seg_intersect(a, b, c, d) ? "YES" : "NO");
        cout << "\n";
    }
    return 0;
}
