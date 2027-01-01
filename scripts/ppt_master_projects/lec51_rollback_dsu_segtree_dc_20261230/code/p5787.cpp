#include <bits/stdc++.h>
#define Maxn 200000
using namespace std;
int n, m, k, fa[Maxn * 2 + 5], siz[Maxn * 2 + 5];
pair<int, int> stk[Maxn * 2 + 5];
int top;
vector<pair<int, int>> seg[Maxn << 2];
int findFa(int x)
{
    while (fa[x] != x)
        x = fa[x];
    return x;
}
void mergeNode(int u, int v)
{
    u = findFa(u);
    v = findFa(v);
    if (u == v)
        return;
    if (siz[u] > siz[v])
        swap(u, v);
    stk[++top] = {u, v};
    fa[u] = v;
    siz[v] += siz[u];
}
void rollback(int snap)
{
    while (top > snap)
    {
        int u = stk[top].first, v = stk[top].second;
        top--;
        siz[v] -= siz[u];
        fa[u] = u;
    }
}
void addEdge(int u, int l, int r, int ql, int qr, int x, int y)
{
    if (ql <= l && r <= qr)
    {
        seg[u].push_back({x, y});
        return;
    }
    int mid = (l + r) >> 1;
    if (ql <= mid)
        addEdge(u << 1, l, mid, ql, qr, x, y);
    if (qr > mid)
        addEdge(u << 1 | 1, mid + 1, r, ql, qr, x, y);
}
void solve(int u, int l, int r)
{
    int snap = top;
    bool ok = true;
    for (int i = 0; i < (int)seg[u].size(); i++)
    {
        int x = seg[u][i].first, y = seg[u][i].second;
        if (findFa(x) == findFa(y))
        {
            for (int t = l; t <= r; t++)
                cout << "No\n";
            ok = false;
            break;
        }
        mergeNode(x, y + n);
        mergeNode(y, x + n);
    }
    if (ok)
    {
        if (l == r)
            cout << "Yes\n";
        else
        {
            int mid = (l + r) >> 1;
            solve(u << 1, l, mid);
            solve(u << 1 | 1, mid + 1, r);
        }
    }
    rollback(snap);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m >> k;
    for (int i = 1; i <= 2 * n; i++)
    {
        fa[i] = i;
        siz[i] = 1;
    }
    for (int i = 1; i <= m; i++)
    {
        int x, y, l, r;
        cin >> x >> y >> l >> r;
        if (l < r)
            addEdge(1, 1, k, l + 1, r, x, y);
    }
    solve(1, 1, k);
    return 0;
}
