#include <bits/stdc++.h>
#define Maxn 100000
using namespace std;
int n, m, rt, totSz, dfnCnt;
int val[Maxn + 5], dep[Maxn + 5], pos[Maxn + 5];
int st[20][Maxn * 2 + 5], lg2[Maxn * 2 + 5];
int siz[Maxn + 5], mx[Maxn + 5], vis[Maxn + 5];
int pfa[Maxn + 5];
vector<int> g[Maxn + 5];
struct BIT
{
    int sz;
    vector<int> tr;
    void init(int s)
    {
        sz = s + 2;
        tr.assign(sz + 2, 0);
    }
    void add(int x, int v)
    {
        x++;
        if (x > sz)
            return;
        for (int i = x; i <= sz; i += i & (-i))
            tr[i] += v;
    }
    int ask(int x)
    {
        x++;
        if (x <= 0)
            return 0;
        if (x > sz)
            x = sz;
        int ret = 0;
        for (int i = x; i > 0; i -= i & (-i))
            ret += tr[i];
        return ret;
    }
} t1[Maxn + 5], t2[Maxn + 5];
void dfsEuler(int u, int fa)
{
    dep[u] = dep[fa] + 1;
    st[0][++dfnCnt] = dep[u];
    pos[u] = dfnCnt;
    for (int v : g[u])
    {
        if (v == fa)
            continue;
        dfsEuler(v, u);
        st[0][++dfnCnt] = dep[u];
    }
}
void buildST()
{
    lg2[1] = 0;
    for (int i = 2; i <= dfnCnt; i++)
        lg2[i] = lg2[i >> 1] + 1;
    for (int k = 1; (1 << k) <= dfnCnt; k++)
    {
        for (int i = 1; i + (1 << k) - 1 <= dfnCnt; i++)
            st[k][i] = min(st[k - 1][i], st[k - 1][i + (1 << (k - 1))]);
    }
}
int getDist(int u, int v)
{
    int l = pos[u], r = pos[v];
    if (l > r)
        swap(l, r);
    int k = lg2[r - l + 1];
    int lcaDep = min(st[k][l], st[k][r - (1 << k) + 1]);
    return dep[u] + dep[v] - 2 * lcaDep;
}
void getRoot(int u, int fa)
{
    siz[u] = 1;
    mx[u] = 0;
    for (int v : g[u])
    {
        if (v == fa || vis[v])
            continue;
        getRoot(v, u);
        siz[u] += siz[v];
        mx[u] = max(mx[u], siz[v]);
    }
    mx[u] = max(mx[u], totSz - siz[u]);
    if (rt == 0 || mx[u] < mx[rt])
        rt = u;
}
void buildCT(int u, int curSz)
{
    vis[u] = 1;
    t1[u].init(curSz);
    t2[u].init(curSz);
    for (int v : g[u])
    {
        if (vis[v])
            continue;
        totSz = siz[v];
        rt = 0;
        getRoot(v, 0);
        pfa[rt] = u;
        buildCT(rt, siz[v]);
    }
}
void update(int u, int delta)
{
    for (int x = u; x != 0; x = pfa[x])
    {
        t1[x].add(getDist(u, x), delta);
        if (pfa[x] != 0)
            t2[x].add(getDist(u, pfa[x]), delta);
    }
}
int query(int u, int k)
{
    int ret = t1[u].ask(k);
    for (int x = u; pfa[x] != 0; x = pfa[x])
    {
        int d = getDist(u, pfa[x]);
        ret += t1[pfa[x]].ask(k - d) - t2[x].ask(k - d);
    }
    return ret;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
        cin >> val[i];
    for (int i = 1; i < n; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfsEuler(1, 0);
    buildST();
    totSz = n;
    rt = 0;
    getRoot(1, 0);
    buildCT(rt, n);
    for (int i = 1; i <= n; i++)
        update(i, val[i]);
    int lastAns = 0;
    while (m--)
    {
        int op, x, y;
        cin >> op >> x >> y;
        x ^= lastAns;
        y ^= lastAns;
        if (op == 0)
        {
            lastAns = query(x, y);
            cout << lastAns << '\n';
        }
        else
        {
            update(x, y - val[x]);
            val[x] = y;
        }
    }
    return 0;
}
