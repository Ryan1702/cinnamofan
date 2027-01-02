#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>
#include <iomanip>
using namespace std;
typedef long double ld;
const ld Eps = 1e-10;
struct Pt
{
    ld x, y;
};
Pt operator-(Pt a, Pt b)
{
    return {a.x - b.x, a.y - b.y};
}
ld cross(Pt a, Pt b)
{
    return a.x * b.y - a.y * b.x;
}
ld dist(Pt a, Pt b)
{
    return hypot(a.x - b.x, a.y - b.y);
}
bool cmp_pt(Pt a, Pt b)
{
    if (fabs(a.x - b.x) > Eps)
        return a.x < b.x;
    return a.y < b.y;
}
vector<Pt> convex_hull(vector<Pt> p)
{
    sort(p.begin(), p.end(), cmp_pt);
    int n = (int)p.size();
    vector<Pt> h;
    for (int i = 0; i < n; i++)
    {
        while (h.size() >= 2)
        {
            Pt a = h[h.size() - 2], b = h.back();
            if (cross(b - a, p[i] - a) <= Eps)
                h.pop_back();
            else
                break;
        }
        h.push_back(p[i]);
    }
    size_t low = h.size();
    for (int i = n - 2; i >= 0; i--)
    {
        while (h.size() > low)
        {
            Pt a = h[h.size() - 2], b = h.back();
            if (cross(b - a, p[i] - a) <= Eps)
                h.pop_back();
            else
                break;
        }
        h.push_back(p[i]);
    }
    if (h.size() > 1)
        h.pop_back();
    return h;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<Pt> p(n);
    for (int i = 0; i < n; i++)
        cin >> p[i].x >> p[i].y;
    vector<Pt> h = convex_hull(p);
    ld peri = 0;
    int m = (int)h.size();
    for (int i = 0; i < m; i++)
        peri += dist(h[i], h[(i + 1) % m]);
    cout << fixed << setprecision(2) << peri << "\n";
    return 0;
}
