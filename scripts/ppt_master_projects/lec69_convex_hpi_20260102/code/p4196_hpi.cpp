#include <iostream>
#include <vector>
#include <deque>
#include <cmath>
#include <algorithm>
#include <iomanip>
using namespace std;
typedef long double ld;
const ld Eps = 1e-10;
struct Pt
{
    ld x, y;
};
struct Line
{
    Pt p, v;
    ld ang;
};
Pt operator+(Pt a, Pt b) { return {a.x + b.x, a.y + b.y}; }
Pt operator-(Pt a, Pt b) { return {a.x - b.x, a.y - b.y}; }
Pt operator*(Pt a, ld k) { return {a.x * k, a.y * k}; }
ld cross(Pt a, Pt b) { return a.x * b.y - a.y * b.x; }
bool on_left(Line l, Pt p)
{
    return cross(l.v, p - l.p) > -Eps;
}
Pt inter(Line a, Line b)
{
    Pt u = a.p - b.p;
    ld t = cross(b.v, u) / cross(a.v, b.v);
    return a.p + a.v * t;
}
bool cmp_line(const Line &a, const Line &b)
{
    if (fabs(a.ang - b.ang) > Eps)
        return a.ang < b.ang;
    return cross(b.v, a.p - b.p) > 0;
}
vector<Pt> hpi(vector<Line> ls)
{
    sort(ls.begin(), ls.end(), cmp_line);
    vector<Line> u;
    for (size_t i = 0; i < ls.size(); i++)
    {
        if (u.empty() || fabs(ls[i].ang - u.back().ang) > Eps)
            u.push_back(ls[i]);
    }
    deque<Line> q;
    deque<Pt> p;
    for (size_t i = 0; i < u.size(); i++)
    {
        while (p.size() >= 1 && !on_left(u[i], p.back()))
        {
            p.pop_back();
            q.pop_back();
        }
        while (p.size() >= 1 && !on_left(u[i], p.front()))
        {
            p.pop_front();
            q.pop_front();
        }
        q.push_back(u[i]);
        if (q.size() >= 2)
        {
            Line a = q[q.size() - 2], b = q.back();
            if (fabs(cross(a.v, b.v)) <= Eps)
                return {};
            p.push_back(inter(a, b));
        }
    }
    while (p.size() >= 1 && !on_left(q.front(), p.back()))
    {
        p.pop_back();
        q.pop_back();
    }
    if (q.size() <= 2)
        return {};
    p.push_back(inter(q.back(), q.front()));
    return vector<Pt>(p.begin(), p.end());
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<Line> ls;
    for (int i = 0; i < n; i++)
    {
        int m;
        cin >> m;
        vector<Pt> poly(m);
        for (int j = 0; j < m; j++)
            cin >> poly[j].x >> poly[j].y;
        for (int j = 0; j < m; j++)
        {
            Pt a = poly[j], b = poly[(j + 1) % m];
            Pt v = b - a;
            ls.push_back({a, v, atan2(v.y, v.x)});
        }
    }
    vector<Pt> res = hpi(ls);
    ld s2 = 0;
    for (size_t i = 0; i < res.size(); i++)
        s2 += cross(res[i], res[(i + 1) % res.size()]);
    cout << fixed << setprecision(3) << fabs(s2) / 2 << "\n";
    return 0;
}
