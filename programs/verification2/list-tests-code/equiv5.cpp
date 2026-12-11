// equiv5.cpp -- Verifier 2.  Decide whether two partitions of the 62 labels of level 5 are equivalent under G_5,
// and print an explicit group element (certificate) if they are.  Written from the definition of the group action;
// shares no code with any engine or orbit program.
//   G_5 = { (a,b) -> (N a, b + u.a + s) : N in GL(5,2), u in F_2^5, s in F_2 }   (order 9,999,360 * 32 * 2 = 639,959,040)
//   label (a,b) has index 2(a-1)+b, a = 1..31.
// Input lines:  R L        (two strings of 62 block digits 0-9a-z)
// Output:       EQ v0 v1 v2 v3 v4 u s     (v_i = N e_i with e_i = 1<<i; u as bit mask, u.a = parity(u & a); g(R) = L as set partitions)
//          or   NONE
#include <bits/stdc++.h>
using namespace std;
static int bR[62], bL[62], szR[64], szL[64], kR, kL, S;
static int img[32], uu[32], mapRL[64], mapLR[64];
static vector<int> trail;
static long long nodes;
static int dec(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }
static int load(const string& s, int* b, int* sz) {
    map<int,int> id; for (int i = 0; i < 62; i++) { int v = dec(s[i]); if (!id.count(v)) { int t = id.size(); id[v] = t; } b[i] = id[v]; }
    int k = id.size(); for (int j = 0; j < k; j++) sz[j] = 0; for (int i = 0; i < 62; i++) sz[b[i]]++; return k;
}
static bool place(int a) {
    for (int b = 0; b < 2; b++) {
        int r = bR[2 * (a - 1) + b], l = bL[2 * (img[a] - 1) + (b ^ uu[a] ^ S)];
        if (mapRL[r] < 0 && mapLR[l] < 0) { if (szR[r] != szL[l]) return false; mapRL[r] = l; mapLR[l] = r; trail.push_back(r); }
        else if (mapRL[r] != l || mapLR[l] != r) return false;
    }
    return true;
}
static void undo(size_t mark) { while (trail.size() > mark) { int r = trail.back(); trail.pop_back(); mapLR[mapRL[r]] = -1; mapRL[r] = -1; } }
static int V[5], U[5];
static bool COUNT = false; static long long nsol = 0;
static bool rec(int i, unsigned span) {
    if (i == 5) { if (COUNT) { nsol++; return false; } return true; }
    int e = 1 << i;
    for (int v = 1; v < 32; v++) { if ((span >> v) & 1) continue;
        for (int ui = 0; ui < 2; ui++) {
            nodes++;
            size_t mark = trail.size(); bool ok = true; unsigned sp2 = span;
            for (int t = 0; t < e && ok; t++) { int a = e | t; img[a] = v ^ img[t]; uu[a] = ui ^ uu[t]; sp2 |= 1u << img[a]; if (!place(a)) ok = false; }
            if (ok) { V[i] = v; U[i] = ui; if (rec(i + 1, sp2)) return true; }
            undo(mark);
        }
    }
    return false;
}
int main(int argc, char** argv) {
    string r, l; long long tot = 0;
    if (argc > 1 && string(argv[1]) == "count") {       // stabiliser order: number of g in G_5 with g(R) = R as a set partition
        COUNT = true;
        while (cin >> r) { kR = load(r, bR, szR); kL = load(r, bL, szL); nsol = 0;
            for (S = 0; S < 2; S++) { for (int j = 0; j < 64; j++) mapRL[j] = mapLR[j] = -1; trail.clear(); img[0] = 0; uu[0] = 0; rec(0, 1u); }
            printf("%lld\n", nsol); }
        return 0;
    }
    while (cin >> r >> l) {
        if (r.size() != 62 || l.size() != 62) { fprintf(stderr, "bad input\n"); return 1; }
        kR = load(r, bR, szR); kL = load(l, bL, szL);
        bool found = false; nodes = 0;
        vector<int> a(szR, szR + kR), b(szL, szL + kL); sort(a.begin(), a.end()); sort(b.begin(), b.end());
        if (kR == kL && a == b) {
            for (S = 0; S < 2 && !found; S++) {
                for (int j = 0; j < 64; j++) mapRL[j] = mapLR[j] = -1; trail.clear(); img[0] = 0; uu[0] = 0;
                if (rec(0, 1u)) { found = true; int um = 0; for (int i = 0; i < 5; i++) um |= U[i] << i;
                    printf("EQ %d %d %d %d %d %d %d\n", V[0], V[1], V[2], V[3], V[4], um, S); }
            }
        }
        if (!found) printf("NONE\n");
        tot += nodes;
    }
    fprintf(stderr, "search nodes %lld\n", tot);
    return 0;
}
