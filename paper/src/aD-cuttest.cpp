// aD-cuttest.cpp : check made by the writer of Appendix D (aD-topblind.tex). The test of step (E1) (the cut rule), written literally as in the text
// (function abandoned), against the function check of omres.cpp of structure/omega-lower-bound.zip (copied unchanged, with gen_group).
// Build and run: g++ -O2 -o aD-cuttest aD-cuttest.cpp && ./aD-cuttest   (about 7 seconds)
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static int perm_[2688][14], inv_[2688][14]; static int NG = 0;
static inline int par(int x) { return __builtin_parity(x); }
static void gen_group() {
    for (int m = 0; m < 512; m++) {
        int col[3] = {m & 7, (m >> 3) & 7, (m >> 6) & 7};
        auto mul = [&](int a) { int r = 0; for (int i = 0; i < 3; i++) if (a >> i & 1) r ^= col[i]; return r; };
        bool ok = true, seen[8] = {0}; for (int a = 0; a < 8; a++) { int r = mul(a); if (seen[r]) ok = false; seen[r] = true; }
        if (!ok) continue;
        for (int c = 0; c < 8; c++) for (int s = 0; s < 2; s++) {
            for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) { int a2 = mul(a); int b2 = b ^ par(a2 & c) ^ s; perm_[NG][2 * (a - 1) + b] = 2 * (a2 - 1) + b2; }
            for (int i = 0; i < 14; i++) inv_[NG][perm_[NG][i]] = i;
            NG++;
        }
    }
}
// copied from omres.cpp
static int check(const int *c, int j) {
    int stab = 0;
    for (int g = 0; g < NG; g++) {
        signed char mp[16]; memset(mp, -1, sizeof mp); int nb = 0; int m = 0;
        for (; m < 14; m++) {
            int src = inv_[g][m]; if (src >= j || m >= j) break;
            int b = c[src]; if (mp[b] < 0) mp[b] = nb++;
            int val = mp[b]; if (val < c[m]) return -1; if (val > c[m]) break;
        }
        if (m == 14) stab++;
    }
    return stab;
}
// the rule as stated in the text: returns true if the prefix is abandoned; *stab = number of g with L = 14 and equal string
static bool abandoned(const int *c, int j, int *stab) {
    *stab = 0;
    for (int g = 0; g < NG; g++) {
        int L = 0; while (L < 14 && inv_[g][L] < j) L++;          // largest L with g^{-1}(0..L-1) all below j
        if (L > j) { fprintf(stderr, "L > j\n"); exit(1); }
        int d[14]; int ren[16]; for (int i = 0; i < 16; i++) ren[i] = -1; int nb = 0;
        for (int m = 0; m < L; m++) { int b = c[inv_[g][m]]; if (ren[b] < 0) ren[b] = nb++; d[m] = ren[b]; }
        int cmp = 0; for (int m = 0; m < L && !cmp; m++) cmp = (d[m] < c[m]) ? -1 : (d[m] > c[m]) ? 1 : 0;   // lexicographic comparison of d[0..L-1] with c[0..L-1]
        if (cmp < 0) return true;
        if (cmp == 0 && L == 14) (*stab)++;
    }
    return false;
}
static ll ntest = 0, ndiff = 0, nab = 0;
static void cmpall(int *c, int i, int nb, int maxlen) {
    if (i >= 2) { int st; bool ab = abandoned(c, i, &st); int r = check(c, i); ntest++; if (ab) nab++; if (ab != (r < 0)) ndiff++; if (!ab && i == 14 && st != r) ndiff++; }
    if (i == maxlen) return;
    for (int b = 0; b <= nb; b++) { if ((i & 1) && b == c[i - 1]) continue; c[i] = b; cmpall(c, i + 1, max(nb, b + 1), maxlen); }
}
static ll leaves = 0, nodes = 0, orb = 0; static ll byk[15];
static void rec(int *c, int i, int nb) {
    nodes++; int st = 1;
    if (i >= 2) { if (abandoned(c, i, &st)) return; }
    if (i == 14) { leaves++; orb += NG / st; byk[nb]++; return; }
    for (int b = 0; b <= nb; b++) { if ((i & 1) && b == c[i - 1]) continue; c[i] = b; rec(c, i + 1, max(nb, b + 1)); }
}
int main() {
    gen_group();
    { set<vector<int>> S; for (int g = 0; g < NG; g++) S.insert(vector<int>(perm_[g], perm_[g] + 14)); printf("group elements %d, different permutations %zu\n", NG, S.size()); }
    int c[14]; c[0] = 0; cmpall(c, 1, 1, 10);
    printf("all pair-free prefixes of lengths 2 to 10: %lld tests, %lld abandoned by the stated rule, %lld differences with check()\n", ntest, nab, ndiff);
    mt19937 rng(2026); ll rt = 0, rd = 0, ra = 0;
    for (int q = 0; q < 300000; q++) {
        int j = 11 + rng() % 4; int nb = 1; c[0] = 0;
        for (int i = 1; i < j; i++) { int b; do { b = rng() % (nb + 1); } while ((i & 1) && b == c[i - 1]); c[i] = b; nb = max(nb, b + 1); }
        int st; bool ab = abandoned(c, j, &st); int r = check(c, j); rt++; if (ab) ra++; if (ab != (r < 0)) rd++; if (!ab && j == 14 && st != r) rd++;
    }
    printf("random pair-free prefixes of lengths 11 to 14: %lld tests, %lld abandoned, %lld differences\n", rt, ra, rd);
    c[0] = 0; rec(c, 1, 1);
    printf("search with the stated rule: canonical %lld, sum of orbit sizes %lld, search nodes %lld; by blocks", leaves, orb, nodes);
    for (int k = 2; k <= 14; k++) printf(" %d:%lld", k, byk[k]); printf("\n");
    return 0;
}
