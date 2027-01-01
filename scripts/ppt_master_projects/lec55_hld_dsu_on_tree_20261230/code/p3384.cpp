#include <bits/stdc++.h>
#define Maxn 100000
using namespace std;
typedef long long ll;
int n, m, r;
ll mod, w[Maxn + 5], wt[Maxn + 5];
int fa[Maxn + 5], dep[Maxn + 5], siz[Maxn + 5], son[Maxn + 5];
int top[Maxn + 5], dfn[Maxn + 5], clk;
vector<int> g[Maxn + 5];
struct node
{
    int l, r;
    ll sum, tag;
} t[Maxn << 2];
void dfs1(int u, int p)
{
    fa[u] = p;
    dep[u] = dep[p] + 1;
    siz[u] = 1;
    for (int i = 0; i < (int)g[u].size(); i++)
    {
        int v = g[u][i];
        if (v == p)
            continue;
        dfs1(v, u);
        siz[u] += siz[v];
        if (siz[v] > siz[son[u]])
            son[u] = v;
    }
}
void dfs2(int u, int tp)
{
    top[u] = tp;
    dfn[u] = ++clk;
    wt[clk] = w[u] % mod;
    if (!son[u])
        return;
    dfs2(son[u], tp);
    for (int i = 0; i < (int)g[u].size(); i++)
    {
        int v = g[u][i];
        if (v == fa[u] || v == son[u])
            continue;
        dfs2(v, v);
    }
}
void pushup(int u)
{
    t[u].sum = (t[u << 1].sum + t[u << 1 | 1].sum) % mod;
}
void pushdown(int u)
{
    if (!t[u].tag)
        return;
    ll v = t[u].tag;
    int ls = u << 1, rs = u << 1 | 1;
    t[ls].sum = (t[ls].sum + (t[ls].r - t[ls].l + 1) * v) % mod;
    t[rs].sum = (t[rs].sum + (t[rs].r - t[rs].l + 1) * v) % mod;
    t[ls].tag = (t[ls].tag + v) % mod;
    t[rs].tag = (t[rs].tag + v) % mod;
    t[u].tag = 0;
}
void build(int u, int l, int r)
{
    t[u] = {l, r, wt[l], 0};
    if (l == r)
        return;
    int mid = (l + r) >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    pushup(u);
}
void update(int u, int L, int R, ll v)
{
    if (L <= t[u].l && t[u].r <= R)
    {
        t[u].sum = (t[u].sum + (t[u].r - t[u].l + 1) * v) % mod;
        t[u].tag = (t[u].tag + v) % mod;
        return;
    }
    pushdown(u);
    int mid = (t[u].l + t[u].r) >> 1;
    if (L <= mid)
        update(u << 1, L, R, v);
    if (R > mid)
        update(u << 1 | 1, L, R, v);
    pushup(u);
}
ll query(int u, int L, int R)
{
    if (L <= t[u].l && t[u].r <= R)
        return t[u].sum;
    pushdown(u);
    int mid = (t[u].l + t[u].r) >> 1;
    ll ret = 0;
    if (L <= mid)
        ret = (ret + query(u << 1, L, R)) % mod;
    if (R > mid)
        ret = (ret + query(u << 1 | 1, L, R)) % mod;
    return ret;
}
void addPath(int x, int y, ll v)
{
    v %= mod;
    while (top[x] != top[y])
    {
        if (dep[top[x]] < dep[top[y]])
            swap(x, y);
        update(1, dfn[top[x]], dfn[x], v);
        x = fa[top[x]];
    }
    if (dep[x] > dep[y])
        swap(x, y);
    update(1, dfn[x], dfn[y], v);
}
ll askPath(int x, int y)
{
    ll ret = 0;
    while (top[x] != top[y])
    {
        if (dep[top[x]] < dep[top[y]])
            swap(x, y);
        ret = (ret + query(1, dfn[top[x]], dfn[x])) % mod;
        x = fa[top[x]];
    }
    if (dep[x] > dep[y])
        swap(x, y);
    ret = (ret + query(1, dfn[x], dfn[y])) % mod;
    return ret;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m >> r >> mod;
    for (int i = 1; i <= n; i++)
        cin >> w[i];
    for (int i = 1; i < n; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfs1(r, 0);
    dfs2(r, r);
    build(1, 1, n);
    while (m--)
    {
        int op, x, y;
        ll z;
        cin >> op;
        if (op == 1)
        {
            cin >> x >> y >> z;
            addPath(x, y, z);
        }
        else if (op == 2)
        {
            cin >> x >> y;
            cout << askPath(x, y) << '\n';
        }
        else if (op == 3)
        {
            cin >> x >> z;
            update(1, dfn[x], dfn[x] + siz[x] - 1, z % mod);
        }
        else
        {
            cin >> x;
            cout << query(1, dfn[x], dfn[x] + siz[x] - 1) << '\n';
        }
    }
    return 0;
}
