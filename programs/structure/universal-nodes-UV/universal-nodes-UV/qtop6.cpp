// qtop6.cpp : all relative positions of a member of B* on T_32 and a top-blind member on a second hyperplane of level 6, at the
// level of patterns (structure agent; own code).
// Reference pattern pi_0 on T_32 (directions 1..31): system (0; 4,8,16; 0): alpha = (a >> 2) & 7, c = b; blocks B_0..B_3 hold Y0_0..Y0_3;
// mixture labels of class (2,c) lie in B_c or B_{c+2}; the six sub-labels are free.
// Second hyperplane T_g = {(a,b): a.g = 0}, g = 1..31 (T_{g+32} is the image of T_g under a map x -> x + (c.x)32 that fixes T_32 labelwise).
// Top-blind pattern on T_g: plane rho = p + <u,v> of F_2^6/<g> (p, u, v representatives), classes C_{alpha beta gamma},
// alpha = a.u, beta = a.v, gamma = a.p + b for the labels of T_g, and a top (three pairs of classes of different types); the three
// top blocks X_0, X_1, X_2 are the unions of the pairs.
// Partial injection sigma from {X_0,X_1,X_2} to {B_0,..,B_3}: "X_i = B_sigma(i)" or X_i is none of the four blocks.
// (plane, top, sigma) is CONSISTENT if
//  (1) a label of T_32 n T_g in Y0_j and in X_i forces sigma(i) = j;
//  (2) a mixture label of pi_0 of class (2,c) in X_i forces sigma(i) in {c, c+2}.
// (Necessary for the existence of a partition P with P|T_32 in B* for pi_0 and P|T_g top-blind for (rho, top) with X_i = B_sigma(i)
//  exactly for the identified blocks; sub-labels of pi_0 and sub-labels of rho impose nothing.)
// Output OUT, one line per consistent triple: g, type of g for pi_0 (O/T/W), case (U: 32 not in <u,v,g>; V: 32 in <u,v,g>), number of
// identified blocks, sigma (digit = sigma(i)+1, 0 = none), "p,u,v,top", node (126 characters; 0..3 = B_0..B_3, 4.. = top blocks that are
// not identified, '.' = neither a Q-bar class label of pi_0 nor a class label of rho).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef unsigned __int128 u128;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const int YT[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};
static inline int idx(int a, int b) { return 2 * (a - 1) + b; }
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: qtop6 OUT\n"); return 1; }
    u128 Y0[4] = {0, 0, 0, 0}, M0[2] = {0, 0};
    for (int a = 1; a < 32; a++) { int al = (a >> 2) & 7; if (al == 0) continue; for (int b = 0; b < 2; b++) { u128 bit = (u128)1 << idx(a, b); if (al == 2) M0[b] |= bit; else Y0[YT[al][b]] |= bit; } }
    uint32_t Um = 0, Wm = 0; for (int t = 0; t < 8; t++) { int s = ((t & 1) ? 4 : 0) ^ ((t & 2) ? 8 : 0) ^ ((t & 4) ? 16 : 0); Um |= 1u << s; if (!(t & 2)) Wm |= 1u << s; }
    // the 8 tops: pairs of class indices c = 2*(type-1) + gamma, type = alpha + 2*beta in 1..3
    vector<array<int, 6>> tops;   // tops[k][c] = index (0,1,2) of the pair of class c; pair 0 contains class (1,0), pair 1 contains class (1,1)
    for (int x = 2; x < 6; x++) for (int y = 2; y < 6; y++) { if (y == x || (y >> 1) == (x >> 1)) continue; array<int, 6> t; for (int c = 0; c < 6; c++) t[c] = 2; t[0] = 0; t[x] = 0; t[1] = 1; t[y] = 1;
        int rest[2], n = 0; for (int c = 2; c < 6; c++) if (c != x && c != y) rest[n++] = c; if ((rest[0] >> 1) == (rest[1] >> 1)) { fprintf(stderr, "FATAL top\n"); return 3; } tops.push_back(t); }
    if (tops.size() != 8) { fprintf(stderr, "FATAL: %zu tops\n", tops.size()); return 3; }
    vector<array<int, 3>> sigmas; { array<int, 3> s; function<void(int)> rec = [&](int i) { if (i == 3) { sigmas.push_back(s); return; } s[i] = -1; rec(i + 1); for (int j = 0; j < 4; j++) { bool used = false; for (int k = 0; k < i; k++) if (s[k] == j) used = true; if (!used) { s[i] = j; rec(i + 1); } } }; rec(0); }
    fprintf(stderr, "partial injections: %zu\n", sigmas.size());
    vector<vector<string>> outs(32); long table[3][2] = {{0}}, tableP[3][2] = {{0}}, tablePl[3][2] = {{0}};
    #pragma omp parallel for schedule(dynamic, 1)
    for (int g = 1; g < 32; g++) {
        int k = __builtin_ctz(g); vector<int> reps; for (int x = 0; x < 64; x++) if (!(x >> k & 1)) reps.push_back(x);
        struct Pl { array<u128, 6> C; int p, u, v, cs; }; vector<Pl> pls; set<array<u128, 6>> seen;
        for (int p : reps) for (int u : reps) { if (!u) continue; for (int v : reps) { if (!v || v == u) continue;
            Pl P; for (int c = 0; c < 6; c++) P.C[c] = 0;
            for (int a = 1; a < 64; a++) { if (par(a & g)) continue; int ty = par(a & u) + 2 * par(a & v); if (!ty) continue; for (int b = 0; b < 2; b++) P.C[2 * (ty - 1) + (par(a & p) ^ b)] |= (u128)1 << idx(a, b); }
            array<u128, 6> key = P.C; sort(key.begin(), key.end()); if (!seen.insert(key).second) continue;
            P.p = p; P.u = u; P.v = v; P.cs = (32 == u || 32 == v || 32 == (u ^ v) || 32 == (u ^ g) || 32 == (v ^ g) || 32 == (u ^ v ^ g)) ? 1 : 0; pls.push_back(P); } }
        if (pls.size() != 1240) { fprintf(stderr, "FATAL plane count %zu\n", pls.size()); exit(3); }
        int ty0 = !(Um >> g & 1) ? 0 : ((Wm >> g & 1) ? 2 : 1); long tab[2] = {0, 0}, tabP[2] = {0, 0}, tabPl[2] = {0, 0};
        for (const Pl &P : pls) { bool anyPl = false;
            for (int ti = 0; ti < 8; ti++) { u128 X[3] = {0, 0, 0}; for (int c = 0; c < 6; c++) X[tops[ti][c]] |= P.C[c];
                int nsol = 0;
                for (auto &s : sigmas) { bool ok = true;
                    for (int i = 0; i < 3 && ok; i++) { for (int j = 0; j < 4; j++) if ((Y0[j] & X[i]) != 0 && s[i] != j) { ok = false; break; }
                        for (int c = 0; c < 2 && ok; c++) if ((M0[c] & X[i]) != 0 && s[i] != c && s[i] != c + 2) ok = false; }
                    if (!ok) continue; nsol++;
                    string node(126, '.'); for (int i = 0; i < 4; i++) for (int t = 0; t < 62; t++) if ((u64)(Y0[i] >> t) & 1) node[t] = (char)('0' + i);
                    int nx = 4; for (int i = 0; i < 3; i++) { char ch = (char)('0' + (s[i] >= 0 ? s[i] : nx++)); for (int t = 0; t < 126; t++) if ((u64)(X[i] >> t) & 1) { if (node[t] != '.' && node[t] != ch) { fprintf(stderr, "FATAL: inconsistent node\n"); exit(3); } node[t] = ch; } }
                    int ns = 0; for (int i = 0; i < 3; i++) ns += s[i] >= 0;
                    char buf[160]; snprintf(buf, sizeof buf, "%d %c %c %d %d%d%d %d,%d,%d,%d ", g, "OTW"[ty0], "UV"[P.cs], ns, s[0] + 1, s[1] + 1, s[2] + 1, P.p, P.u, P.v, ti);
                    outs[g].push_back(string(buf) + node); }
                if (nsol) { tab[P.cs] += nsol; tabP[P.cs]++; anyPl = true; } }
            if (anyPl) tabPl[P.cs]++; }
        #pragma omp critical
        { for (int j = 0; j < 2; j++) { table[ty0][j] += tab[j]; tableP[ty0][j] += tabP[j]; tablePl[ty0][j] += tabPl[j]; } }
    }
    FILE *fo = fopen(argv[1], "w"); long n = 0; for (int g = 1; g < 32; g++) for (auto &l : outs[g]) { fprintf(fo, "%s\n", l.c_str()); n++; } fclose(fo);
    printf("consistent (plane, top, identification) triples: %ld\n", n);
    printf("by (type of g for pi_0; case U/V): consistent planes / (plane, top) / (plane, top, identification)\n");
    for (int i = 0; i < 3; i++) printf("   %c: U %ld / %ld / %ld, V %ld / %ld / %ld\n", "OTW"[i], tablePl[i][0], tableP[i][0], table[i][0], tablePl[i][1], tableP[i][1], table[i][1]);
    return 0;
}
