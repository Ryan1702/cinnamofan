#include <bits/stdc++.h>
#define Maxn 200000
using namespace std;
int n, tot;
int ch[Maxn + 5][26], fail[Maxn + 5];
int ind[Maxn + 5], cnt[Maxn + 5];
int endNode[Maxn + 5], ans[Maxn + 5];
void insert(const string &s, int id)
{
    int u = 0;
    for (char cc : s)
    {
        int c = cc - 'a';
        if (!ch[u][c])
            ch[u][c] = ++tot;
        u = ch[u][c];
    }
    endNode[id] = u;
}
void buildAC()
{
    queue<int> q;
    for (int c = 0; c < 26; c++)
    {
        if (ch[0][c])
            q.push(ch[0][c]);
    }
    while (!q.empty())
    {
        int u = q.front();
        q.pop();
        for (int c = 0; c < 26; c++)
        {
            if (ch[u][c])
            {
                fail[ch[u][c]] = ch[fail[u]][c];
                ind[fail[ch[u][c]]]++;
                q.push(ch[u][c]);
            }
            else
                ch[u][c] = ch[fail[u]][c];
        }
    }
}
void query(const string &t)
{
    int u = 0;
    for (char cc : t)
    {
        u = ch[u][cc - 'a'];
        cnt[u]++;
    }
    queue<int> q;
    for (int i = 1; i <= tot; i++)
    {
        if (ind[i] == 0)
            q.push(i);
    }
    while (!q.empty())
    {
        int x = q.front();
        q.pop();
        int f = fail[x];
        if (f != 0)
        {
            cnt[f] += cnt[x];
            ind[f]--;
            if (ind[f] == 0)
                q.push(f);
        }
    }
    for (int i = 1; i <= n; i++)
        ans[i] = cnt[endNode[i]];
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        string s;
        cin >> s;
        insert(s, i);
    }
    buildAC();
    string t;
    cin >> t;
    query(t);
    for (int i = 1; i <= n; i++)
        cout << ans[i] << '\n';
    return 0;
}
