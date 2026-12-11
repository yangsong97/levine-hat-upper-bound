// dpat6.cpp : relative positions of two members on two hyperplanes of level 6, at the level of patterns, for the pattern kinds
//   T = top-blind: plane rho and top; the 48 class labels in three blocks (the pairs of the top);
//   D = top-blind up to one class label ("one defect"): plane, top and a class label l; the 47 other class labels in the three blocks,
//       nothing is assumed about l;
//   Q = member of B*: the pattern Q-bar (48 labels in four blocks) with the mixture rule.
// usage: dpat6 MODE OUT     MODE = first kind + second kind:  DT, DD, TT, QD, QT, TD
// First member on T_32 in a reference position:
//   kinds T, D: plane {0,1,2,3} (p = 0, u = 1, v = 2: alpha = bit 0 of a, beta = bit 1 of a, gamma = b), top {100,010},{101,110},{011,111}
//               (classes written alpha beta gamma), blocks X_0, X_1, X_2 in this order; kind D: every one of the 48 class labels as l;
//   kind Q:     system (0;4,8,16;0), blocks B_0..B_3, mixture labels of class (2,c) in B_c or B_{c+2}.
// Second member on T_g, g = 1..31: every plane of F_2^6/<g> (1,240), every top (8), for kind D every class label l' (48).
// sigma: partial injection from the three blocks of the second pattern to the blocks of the first ("X'_i is the block sigma(i)").
// Consistent: (1) a label placed by both patterns in block j of the first and block i of the second forces sigma(i) = j;
//             (2) first kind Q: a mixture label of class (2,c) placed by the second pattern in block i forces sigma(i) in {c, c+2}.
// Left out (covered by another mode): a D pattern whose free label is placed by the other pattern into its own block (then that member
// is top-blind for the plane and top of the pattern).
// Output, one line per consistent case:  g  l1  l2  identified  sigma  p,u,v,top  node
//   l1, l2 = index 2(a-1)+b of the free class label of the first / second pattern (-1 if the kind is not D); sigma: digit i = sigma(i)+1, 0 = none;
//   node: 126 characters; 0.. = blocks of the first pattern, then the blocks of the second pattern that are not identified; '.' = not placed.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef unsigned __int128 u128;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const int YT[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};
static inline int idx(int a, int b) { return 2 * (a - 1) + b; }
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: dpat6 MODE OUT\n"); return 1; }
    char k1 = argv[1][0], k2 = argv[1][1]; if (!strchr("DTQ", k1) || !strchr("DT", k2)) { fprintf(stderr, "mode\n"); return 1; }
    // tops: tops[k][c] = pair index of class c = 2*(type-1) + gamma, type = alpha + 2 beta
    vector<array<int, 6>> tops;
    for (int x = 2; x < 6; x++) for (int y = 2; y < 6; y++) { if (y == x || (y >> 1) == (x >> 1)) continue; array<int, 6> t; for (int c = 0; c < 6; c++) t[c] = 2; t[0] = 0; t[x] = 0; t[1] = 1; t[y] = 1; tops.push_back(t); }
    if (tops.size() != 8) return 3;
    // first pattern
    int nf; u128 F[4] = {0, 0, 0, 0}, M0[2] = {0, 0}; int home1[62]; for (int l = 0; l < 62; l++) home1[l] = -1;
    if (k1 == 'Q') { nf = 4; for (int a = 1; a < 32; a++) { int al = (a >> 2) & 7; if (!al) continue; for (int b = 0; b < 2; b++) { u128 bit = (u128)1 << idx(a, b); if (al == 2) M0[b] |= bit; else F[YT[al][b]] |= bit; } } }
    else { nf = 3; for (int a = 1; a < 32; a++) { int ty = (a & 1) + 2 * ((a >> 1) & 1); if (!ty) continue; for (int b = 0; b < 2; b++) { int j = tops[0][2 * (ty - 1) + b]; F[j] |= (u128)1 << idx(a, b); home1[idx(a, b)] = j; } } }
    vector<int> L1; if (k1 == 'D') { for (int l = 0; l < 62; l++) if (home1[l] >= 0) L1.push_back(l); } else L1.push_back(-1);
    if (k1 == 'D' && L1.size() != 48) return 3;
    // partial injections from 3 blocks to nf blocks
    vector<array<int, 3>> sigmas; { array<int, 3> s; function<void(int)> rec = [&](int i) { if (i == 3) { sigmas.push_back(s); return; } s[i] = -1; rec(i + 1); for (int j = 0; j < nf; j++) { bool used = false; for (int k = 0; k < i; k++) if (s[k] == j) used = true; if (!used) { s[i] = j; rec(i + 1); } } }; rec(0); }
    fprintf(stderr, "mode %c%c: blocks of the first pattern %d, free labels of the first pattern %zu, partial injections %zu\n", k1, k2, nf, L1.size(), sigmas.size());
    vector<vector<string>> outs(32); long total = 0, pairsTested = 0;
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:total,pairsTested)
    for (int g = 1; g < 32; g++) {
        int k = __builtin_ctz(g); vector<int> reps; for (int x = 0; x < 64; x++) if (!(x >> k & 1)) reps.push_back(x);
        struct Pl { array<u128, 6> C; int p, u, v; }; vector<Pl> pls; set<array<u128, 6>> seen;
        for (int p : reps) for (int u : reps) { if (!u) continue; for (int v : reps) { if (!v || v == u) continue;
            Pl P; for (int c = 0; c < 6; c++) P.C[c] = 0;
            for (int a = 1; a < 64; a++) { if (par(a & g)) continue; int ty = par(a & u) + 2 * par(a & v); if (!ty) continue; for (int b = 0; b < 2; b++) P.C[2 * (ty - 1) + (par(a & p) ^ b)] |= (u128)1 << idx(a, b); }
            array<u128, 6> key = P.C; sort(key.begin(), key.end()); if (!seen.insert(key).second) continue; P.p = p; P.u = u; P.v = v; pls.push_back(P); } }
        if (pls.size() != 1240) { fprintf(stderr, "FATAL plane count\n"); exit(3); }
        for (const Pl &P : pls) for (int ti = 0; ti < 8; ti++) {
            u128 X[3] = {0, 0, 0}; for (int c = 0; c < 6; c++) X[tops[ti][c]] |= P.C[c];
            vector<int> L2; int home2[126]; if (k2 == 'D') { for (int t = 0; t < 126; t++) { home2[t] = -1; for (int i = 0; i < 3; i++) if ((u64)(X[i] >> t) & 1) home2[t] = i; if (home2[t] >= 0) L2.push_back(t); } if (L2.size() != 48) { fprintf(stderr, "FATAL class labels\n"); exit(3); } } else L2.push_back(-1);
            for (int l1 : L1) { u128 Fm[4]; for (int j = 0; j < nf; j++) Fm[j] = F[j]; if (l1 >= 0) Fm[home1[l1]] &= ~((u128)1 << l1);
                for (int l2 : L2) { u128 Sm[3]; for (int i = 0; i < 3; i++) Sm[i] = X[i]; if (l2 >= 0) Sm[home2[l2]] &= ~((u128)1 << l2);
                    pairsTested++;
                    // forced identifications
                    int forced[3] = {-1, -1, -1}; bool bad = false; int usedBy[4] = {-1, -1, -1, -1};
                    for (int i = 0; i < 3 && !bad; i++) for (int j = 0; j < nf; j++) if ((Fm[j] & Sm[i]) != 0) { if (forced[i] >= 0 && forced[i] != j) { bad = true; break; } if (usedBy[j] >= 0 && usedBy[j] != i) { bad = true; break; } forced[i] = j; usedBy[j] = i; }
                    if (bad) continue;
                    for (auto &s : sigmas) { bool ok = true;
                        for (int i = 0; i < 3 && ok; i++) { if (forced[i] >= 0 && s[i] != forced[i]) ok = false;
                            if (ok && k1 == 'Q') for (int c = 0; c < 2; c++) if ((M0[c] & Sm[i]) != 0 && s[i] != c && s[i] != c + 2) ok = false; }
                        if (!ok) continue;
                        // a D pattern whose free label is placed by the other pattern into its own block: left out
                        if (l1 >= 0) { bool home = false; for (int i = 0; i < 3; i++) if (((u64)(Sm[i] >> l1) & 1) && s[i] == home1[l1]) home = true; if (home) continue; }
                        if (l2 >= 0) { bool home = false; for (int j = 0; j < nf; j++) if (((u64)(Fm[j] >> l2) & 1) && s[home2[l2]] == j) home = true; if (home) continue; }
                        string node(126, '.'); for (int j = 0; j < nf; j++) for (int t = 0; t < 62; t++) if ((u64)(Fm[j] >> t) & 1) node[t] = (char)('0' + j);
                        int nx = nf; for (int i = 0; i < 3; i++) { char ch = (char)('0' + (s[i] >= 0 ? s[i] : nx++)); for (int t = 0; t < 126; t++) if ((u64)(Sm[i] >> t) & 1) { if (node[t] != '.' && node[t] != ch) { fprintf(stderr, "FATAL: inconsistent node\n"); exit(3); } node[t] = ch; } }
                        int ns = 0; for (int i = 0; i < 3; i++) ns += s[i] >= 0;
                        char buf[200]; snprintf(buf, sizeof buf, "%d %d %d %d %d%d%d %d,%d,%d,%d ", g, l1, l2, ns, s[0] + 1, s[1] + 1, s[2] + 1, P.p, P.u, P.v, ti);
                        outs[g].push_back(string(buf) + node); total++; } } } }
    }
    FILE *fo = fopen(argv[2], "w"); for (int g = 1; g < 32; g++) for (auto &l : outs[g]) fprintf(fo, "%s\n", l.c_str()); fclose(fo);
    printf("mode %c%c: pattern pairs tested %ld; consistent cases written %ld\n", k1, k2, pairsTested, total);
    return 0;
}
