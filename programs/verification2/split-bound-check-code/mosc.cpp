// mosc.cpp -- Verifier 2.  mosc(S) = min over signs of (1/2)(max_x - min_x) sum_{a in S} eps_a chi_a(x) for every set S of non-zero
// vectors of F_2^4 (a hyperplane of level 5); prints the smallest and largest mosc for each size and phi(s) = min over sizes >= s.
#include <bits/stdc++.h>
using namespace std;
int main() {
    int lo[16], hi[16]; for (int s = 0; s < 16; s++) { lo[s] = 1000; hi[s] = -1; }
    int chi[16][16]; for (int a = 0; a < 16; a++) for (int x = 0; x < 16; x++) chi[a][x] = __builtin_parity(a & x) ? -1 : 1;
    for (unsigned S = 0; S < (1u << 15); S++) {
        int el[15], n = 0; for (int a = 1; a < 16; a++) if ((S >> (a - 1)) & 1) el[n++] = a;
        int best = 1000;
        for (unsigned e = 0; e < (1u << n); e++) {
            int g[16]; for (int x = 0; x < 16; x++) g[x] = 0;
            for (int i = 0; i < n; i++) { int s = ((e >> i) & 1) ? -1 : 1; for (int x = 0; x < 16; x++) g[x] += s * chi[el[i]][x]; }
            int mx = g[0], mn = g[0]; for (int x = 1; x < 16; x++) { mx = max(mx, g[x]); mn = min(mn, g[x]); }
            if ((mx - mn) % 2) { printf("odd range\n"); return 1; }
            best = min(best, (mx - mn) / 2);
        }
        lo[n] = min(lo[n], best); hi[n] = max(hi[n], best);
    }
    printf("size:    "); for (int s = 0; s < 16; s++) printf(" %d", s); printf("\nsmallest:"); for (int s = 0; s < 16; s++) printf(" %d", lo[s]);
    printf("\nlargest: "); for (int s = 0; s < 16; s++) printf(" %d", hi[s]);
    printf("\nphi:     "); for (int s = 0; s < 16; s++) { int v = 1000; for (int u = s; u < 16; u++) v = min(v, lo[u]); printf(" %d", v); } printf("\n");
    return 0;
}
