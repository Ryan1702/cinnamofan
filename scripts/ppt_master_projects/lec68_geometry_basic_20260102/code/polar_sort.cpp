#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
typedef long long ll;
typedef __int128 i128;
struct Pt
{
    ll x, y;
};
i128 cross(Pt a, Pt b)
{
    return (i128)a.x * b.y - (i128)a.y * b.x;
}
i128 dist2(Pt a)
{
    return (i128)a.x * a.x + (i128)a.y * a.y;
}
int half(Pt p)
{
    if (p.y > 0 || (p.y == 0 && p.x > 0))
        return 0;
    return 1;
}
bool cmp_polar(Pt a, Pt b)
{
    int ha = half(a), hb = half(b);
    if (ha != hb)
        return ha < hb;
    i128 c = cross(a, b);
    if (c != 0)
        return c > 0;
    return dist2(a) < dist2(b);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<Pt> v;
    for (int i = 0; i < n; i++)
    {
        Pt p;
        cin >> p.x >> p.y;
        if (p.x != 0 || p.y != 0)
            v.push_back(p);
    }
    sort(v.begin(), v.end(), cmp_polar);
    for (size_t i = 0; i < v.size(); i++)
        cout << v[i].x << " " << v[i].y << "\n";
    return 0;
}
