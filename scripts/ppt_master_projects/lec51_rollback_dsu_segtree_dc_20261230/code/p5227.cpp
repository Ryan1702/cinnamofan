#include <bits/stdc++.h>
#define Maxn 100000
#define Maxm 200000
using namespace std;
int n, m, k, ex[Maxm + 5], ey[Maxm + 5];
int fa[Maxn + 5], siz[Maxn + 5], comps, top;
pair<int, int> stk[Maxm + 5];
vector<int> seg[Maxm << 2], delT[Maxm + 5];
int findFa(int x)
{
    while (fa[x] != x)
        x = fa[x];
    return x;
}
void mergeEdge(int id)
{
    int u = findFa(ex[id]), v = findFa(ey[id]);
    if (u == v)
        return;
    if (siz[u] > siz[v])
        swap(u, v);
    stk[++top] = {u, v};
    fa[u] = v;
    siz[v] += siz[u];
    comps--;
}
void rollback(int snap)
{
    while (top > snap)
    {
        int u = stk[top].first, v = stk[top].second;
        top--;
        siz[v] -= siz[u];
        fa[u] = u;
        comps++;
    }
}
void addInt(int u, int l, int r, int ql, int qr, int id)
{
    if (ql > qr)
        return;
    if (ql <= l && r <= qr)
    {
        seg[u].push_back(id);
        return;
    }
    int mid = (l + r) >> 1;
    if (ql <= mid)
        addInt(u << 1, l, mid, ql, qr, id);
    if (qr > mid)
        addInt(u << 1 | 1, mid + 1, r, ql, qr, id);
}
void solve(int u, int l, int r)
{
    int snap = top;
    for (int i = 0; i < (int)seg[u].size(); i++)
        mergeEdge(seg[u][i]);
    if (l == r)
        cout << (comps == 1 ? "Connected\n" : "Disconnected\n");
    else
    {
        int mid = (l + r) >> 1;
        solve(u << 1, l, mid);
        solve(u << 1 | 1, mid + 1, r);
    }
    rollback(snap);
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    comps = n;
    for (int i = 1; i <= n; i++)
    {
        fa[i] = i;
        siz[i] = 1;
    }
    for (int i = 1; i <= m; i++)
        cin >> ex[i] >> ey[i];
    cin >> k;
    for (int i = 1; i <= k; i++)
    {
        int c, x;
        cin >> c;
        for (int j = 0; j < c; j++)
        {
            cin >> x;
            delT[x].push_back(i);
        }
    }
    for (int i = 1; i <= m; i++)
    {
        int last = 1;
        for (int j = 0; j < (int)delT[i].size(); j++)
        {
            addInt(1, 1, k, last, delT[i][j] - 1, i);
            last = delT[i][j] + 1;
        }
        addInt(1, 1, k, last, k, i);
    }
    solve(1, 1, k);
    return 0;
}
