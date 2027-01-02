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
Pt operator-(Pt a, Pt b)
{
    return {a.x - b.x, a.y - b.y};
}
i128 cross(Pt a, Pt b)
{
    return (i128)a.x * b.y - (i128)a.y * b.x;
}
ll dist2(Pt a, Pt b)
{
    ll dx = a.x - b.x, dy = a.y - b.y;
    return dx * dx + dy * dy;
}
bool cmp_pt(Pt a, Pt b)
{
    return a.x != b.x ? a.x < b.x : a.y < b.y;
}
vector<Pt> convex_hull(vector<Pt> p)
{
    sort(p.begin(), p.end(), cmp_pt);
    vector<Pt> h;
    for (int i = 0; i < (int)p.size(); i++)
    {
        while (h.size() >= 2 &&
               cross(h.back() - h[h.size() - 2],
                     p[i] - h[h.size() - 2]) <= 0)
            h.pop_back();
        h.push_back(p[i]);
    }
    size_t low = h.size();
    for (int i = (int)p.size() - 2; i >= 0; i--)
    {
        while (h.size() > low &&
               cross(h.back() - h[h.size() - 2],
                     p[i] - h[h.size() - 2]) <= 0)
            h.pop_back();
        h.push_back(p[i]);
    }
    if (h.size() > 1)
        h.pop_back();
    return h;
}
ll max_dist2(const vector<Pt> &h)
{
    int m = (int)h.size();
    if (m <= 1)
        return 0;
    if (m == 2)
        return dist2(h[0], h[1]);
    ll ans = 0;
    int j = 1;
    for (int i = 0; i < m; i++)
    {
        Pt a = h[i], b = h[(i + 1) % m];
        while (cross(b - a, h[(j + 1) % m] - a) >
               cross(b - a, h[j] - a))
            j = (j + 1) % m;
        ans = max(ans, max(dist2(a, h[j]), dist2(b, h[j])));
    }
    return ans;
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
    cout << max_dist2(h) << "\n";
    return 0;
}
