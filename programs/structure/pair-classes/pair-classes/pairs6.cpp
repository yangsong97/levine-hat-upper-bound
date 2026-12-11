// pairs6.cpp : all relative positions of two members of B* on two hyperplanes of level 6, at the level of patterns (structure agent; own code).
// Reference pattern pi_0 on T_32 (directions 1..31): system (0; 4,8,16; 0): alpha = (a >> 2) & 7, c = b.
// Second hyperplane T_g, g = 1..31 (the third hyperplane through G = T_32 n T_g is the image of T_g under a map fixing T_32 labelwise).
// For each of the 208,320 patterns pi on T_g (system (p; f1,f2,f3; eps) of F_2^6/<g>) and each partial injection sigma from the four
// blocks of pi_0 to the four blocks of pi ("block i of pi_0 = block sigma(i) of pi"):  (pi, sigma) is CONSISTENT if a partition of
// the labels of G can satisfy both patterns with their mixture rules:
//  (1) a label of G in Y0_i and Y_j forces sigma(i) = j;
//  (2) a mixture label of pi_0 of class (2,c) that is in Y_j: block j of pi is block c or c+2 of pi_0, i.e. sigma^-1(j) in {c, c+2};
//  (3) a label of Y0_i that is a mixture label of pi of class (2,c'): sigma(i) in {c', c'+2};
//  (4) a label that is a mixture label of both, classes (2,c) and (2,c'): some i in {c, c+2} has sigma(i) in {c', c'+2}.
// (Necessary for the existence of a partition P with P|T_32 in B* for pi_0 and P|T_g in B* for pi; sub-labels impose nothing.)
// Output: OUT (one line per consistent (pi, sigma)): g type0 typex nsigma sigma sys node(126 characters; blocks 0..3 = those of pi_0,
// 4.. = blocks of pi that are not identified; '.' = not a Q-bar label of either pattern)
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef unsigned __int128 u128;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const int YT[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};
struct Pat { u128 Y[4], M[2]; int p, f1, f2, f3, eps, ty; };
static inline int idx(int a, int b) { return 2 * (a - 1) + b; }
static void masks(int g, int p, int f1, int f2, int f3, int eps, u128 Y[4], u128 M[2]) {
    for (int j = 0; j < 4; j++) Y[j] = 0; M[0] = M[1] = 0;
    for (int a = 1; a < 64; a++) { if (par(a & g)) continue; int al = par(a & f1) | (par(a & f2) << 1) | (par(a & f3) << 2); if (al == 0) continue;
        for (int b = 0; b < 2; b++) { int c = par(a & p) ^ b ^ eps; u128 bit = (u128)1 << idx(a, b); if (al == 2) M[c] |= bit; else Y[YT[al][c]] |= bit; } }
}
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: pairs6 OUT\n"); return 1; }
    u128 Y0[4], M0[2]; masks(32, 0, 4, 8, 16, 0, Y0, M0);
    uint32_t Um = 0, Wm = 0; for (int t = 0; t < 8; t++) { int s = ((t & 1) ? 4 : 0) ^ ((t & 2) ? 8 : 0) ^ ((t & 4) ? 16 : 0); Um |= 1u << s; if (!(t & 2)) Wm |= 1u << s; }
    vector<array<int, 4>> sigmas; { array<int, 4> s; function<void(int)> rec = [&](int i) { if (i == 4) { sigmas.push_back(s); return; } s[i] = -1; rec(i + 1); for (int j = 0; j < 4; j++) { bool used = false; for (int k = 0; k < i; k++) if (s[k] == j) used = true; if (!used) { s[i] = j; rec(i + 1); } } }; rec(0); }
    fprintf(stderr, "partial injections: %zu\n", sigmas.size());
    vector<vector<string>> outs(32); long table[3][3] = {{0}}, tableP[3][3] = {{0}};
    #pragma omp parallel for schedule(dynamic, 1)
    for (int g = 1; g < 32; g++) {
        int k = __builtin_ctz(g); vector<int> reps; for (int x = 0; x < 64; x++) if (!(x >> k & 1)) reps.push_back(x);
        vector<Pat> pats; set<array<u128, 4>> seen;
        for (int p : reps) for (int f1 : reps) { if (!f1) continue; for (int f2 : reps) { if (!f2 || f2 == f1) continue; for (int f3 : reps) { if (!f3 || f3 == f1 || f3 == f2 || f3 == (f1 ^ f2)) continue;
            for (int eps = 0; eps < 2; eps++) { Pat P; masks(g, p, f1, f2, f3, eps, P.Y, P.M); array<u128, 4> key = {P.Y[0], P.Y[1], P.Y[2], P.Y[3]}; sort(key.begin(), key.end()); if (!seen.insert(key).second) continue;
                P.p = p; P.f1 = f1; P.f2 = f2; P.f3 = f3; P.eps = eps; bool inU = false, inW = false;
                for (int t = 1; t < 8; t++) { int s = ((t & 1) ? f1 : 0) ^ ((t & 2) ? f2 : 0) ^ ((t & 4) ? f3 : 0); if (s == 32) { inU = true; if (!(t & 2)) inW = true; } }
                P.ty = !inU ? 0 : (inW ? 2 : 1); pats.push_back(P); } } } }
        if (pats.size() != 208320) { fprintf(stderr, "FATAL pattern count\n"); exit(3); }
        int ty0 = !(Um >> g & 1) ? 0 : ((Wm >> g & 1) ? 2 : 1); long tab[3] = {0, 0, 0}, tabP[3] = {0, 0, 0};
        for (const Pat &P : pats) {
            bool O[4][4], A[2][4], B[4][2], C[2][2]; bool bad = false;
            for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) O[i][j] = (Y0[i] & P.Y[j]) != 0;
            for (int i = 0; i < 4 && !bad; i++) { int n = 0, n2 = 0; for (int j = 0; j < 4; j++) { n += O[i][j]; n2 += O[j][i]; } if (n > 1 || n2 > 1) bad = true; }
            if (bad) continue;
            for (int c = 0; c < 2; c++) for (int j = 0; j < 4; j++) { A[c][j] = (M0[c] & P.Y[j]) != 0; B[j][c] = (Y0[j] & P.M[c]) != 0; }
            for (int c = 0; c < 2; c++) for (int d = 0; d < 2; d++) C[c][d] = (M0[c] & P.M[d]) != 0;
            int nsol = 0;
            for (auto &s : sigmas) { bool ok = true; int inv[4] = {-1, -1, -1, -1}; for (int i = 0; i < 4; i++) if (s[i] >= 0) inv[s[i]] = i;
                for (int i = 0; i < 4 && ok; i++) for (int j = 0; j < 4; j++) if (O[i][j] && s[i] != j) { ok = false; break; }
                for (int c = 0; c < 2 && ok; c++) for (int j = 0; j < 4; j++) if (A[c][j] && inv[j] != c && inv[j] != c + 2) { ok = false; break; }
                for (int i = 0; i < 4 && ok; i++) for (int c = 0; c < 2; c++) if (B[i][c] && s[i] != c && s[i] != c + 2) { ok = false; break; }
                for (int c = 0; c < 2 && ok; c++) for (int d = 0; d < 2; d++) if (C[c][d]) { bool any = false; for (int i = c; i < 4; i += 2) if (s[i] == d || s[i] == d + 2) any = true; if (!any) { ok = false; break; } }
                if (!ok) continue; nsol++;
                string node(126, '.'); for (int i = 0; i < 4; i++) for (int t = 0; t < 62; t++) if ((u64)(Y0[i] >> t) & 1) node[t] = (char)('0' + i);
                int nid[4], nx = 4; for (int j = 0; j < 4; j++) nid[j] = inv[j] >= 0 ? inv[j] : nx++;
                for (int j = 0; j < 4; j++) for (int t = 0; t < 126; t++) if ((u64)(P.Y[j] >> t) & 1) { char ch = (char)('0' + nid[j]); if (node[t] != '.' && node[t] != ch) { fprintf(stderr, "FATAL: inconsistent node\n"); exit(3); } node[t] = ch; }
                int ns = 0; for (int i = 0; i < 4; i++) ns += s[i] >= 0;
                char buf[128]; snprintf(buf, sizeof buf, "%d %c %c %d %d%d%d%d %d,%d,%d,%d,%d ", g, "OTW"[ty0], "OTW"[P.ty], ns, s[0] + 1, s[1] + 1, s[2] + 1, s[3] + 1, P.p, P.f1, P.f2, P.f3, P.eps);
                outs[g].push_back(string(buf) + node); }
            if (nsol) { tab[P.ty] += nsol; tabP[P.ty]++; }
        }
        #pragma omp critical
        { for (int j = 0; j < 3; j++) { table[ty0][j] += tab[j]; tableP[ty0][j] += tabP[j]; } }
    }
    FILE *fo = fopen(argv[1], "w"); long n = 0; for (int g = 1; g < 32; g++) for (auto &l : outs[g]) { fprintf(fo, "%s\n", l.c_str()); n++; } fclose(fo);
    printf("consistent (pattern, identification) pairs: %ld\n", n);
    printf("by (type of g for pi_0, type of h for pi): consistent patterns / consistent (pattern, identification) pairs\n");
    for (int i = 0; i < 3; i++) printf("   %c: O %ld / %ld, T %ld / %ld, W %ld / %ld\n", "OTW"[i], tableP[i][0], table[i][0], tableP[i][1], table[i][1], tableP[i][2], table[i][2]);
    return 0;
}
