// mosc.cpp : exact minimum oscillation tables.
// For a set S of non-zero directions of F_2^e (e = 3 or 4; bit a-1 of the mask for direction a) let
//   mosc(S) = min over signs eps in {+1,-1}^S of  (max_x g - min_x g)/2,   g(x) = sum_{a in S} eps_a (-1)^{a.x}.
// This is the smallest possible oscillation osc_T(U) of the restricted count on a hyperplane T whose set of
// half-kept directions D(U) ∩ T equals S.   env(S) = min over supersets S' of S of mosc(S')  (monotone envelope).
#include <bits/stdc++.h>
using namespace std;
static int e, m, nd;
static vector<uint8_t> tab;
static int g[16];
static void rec(int a, int mask) {
    if (a > nd) { int mx = -100, mn = 100; for (int x = 0; x < m; x++) { mx = max(mx, g[x]); mn = min(mn, g[x]); } int o = (mx - mn) / 2; if (o < tab[mask]) tab[mask] = (uint8_t)o; return; }
    rec(a + 1, mask);
    for (int sgn = 1; sgn >= -1; sgn -= 2) { for (int x = 0; x < m; x++) g[x] += sgn * (__builtin_parity(a & x) ? -1 : 1); rec(a + 1, mask | (1 << (a - 1))); for (int x = 0; x < m; x++) g[x] -= sgn * (__builtin_parity(a & x) ? -1 : 1); }
}
int main(int argc, char **argv) {
    e = atoi(argv[1]); m = 1 << e; nd = m - 1; int N = 1 << nd; tab.assign(N, 255); memset(g, 0, sizeof g); rec(1, 0);
    vector<uint8_t> env(tab);
    for (int b = 0; b < nd; b++) for (int s = 0; s < N; s++) if (!(s >> b & 1)) env[s] = min(env[s], env[s | (1 << b)]);
    printf("e=%d: %d subsets\n size : #sets | mosc min..max (histogram) | lemma min(s,2) | ceil(sqrt s) | env min..max (histogram)\n", e, N);
    long viol1 = 0, viol2 = 0, nonmono = 0;
    for (int s = 0; s <= nd; s++) {
        map<int, long> h, he; long cnt = 0;
        for (int S = 0; S < N; S++) if (__builtin_popcount(S) == s) { cnt++; h[tab[S]]++; he[env[S]]++; if (tab[S] < min(s, 2)) viol1++; if ((int)tab[S] * tab[S] < s) viol2++; }
        int cs = 0; while (cs * cs < s) cs++;
        printf(" %2d : %5ld | ", s, cnt); for (auto &p : h) printf("%d:%ld ", p.first, p.second); printf("| %d | %d | ", min(s, 2), cs); for (auto &p : he) printf("%d:%ld ", p.first, p.second); printf("\n");
    }
    for (int S = 0; S < N; S++) for (int b = 0; b < nd; b++) if (!(S >> b & 1) && tab[S | (1 << b)] < tab[S]) nonmono++;
    printf("violations of mosc >= min(|S|,2): %ld ; of mosc^2 >= |S|: %ld ; pairs S < S+{a} with mosc(S+{a}) < mosc(S): %ld\n", viol1, viol2, nonmono);
    // example of non-monotonicity
    for (int S = 0; S < N; S++) { bool done = false; for (int b = 0; b < nd && !done; b++) if (!(S >> b & 1) && tab[S | (1 << b)] < tab[S]) { printf("example: S = {"); for (int a = 1; a <= nd; a++) if (S >> (a - 1) & 1) printf("%d ", a); printf("} mosc %d ; adding %d gives mosc %d\n", tab[S], b + 1, tab[S | (1 << b)]); done = true; } if (done) break; }
    if (argc > 2) { FILE *f = fopen(argv[2], "wb"); fwrite(tab.data(), 1, N, f); fwrite(env.data(), 1, N, f); fclose(f); }
    return 0;
}
