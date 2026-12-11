// epat6.cpp : relative positions of a member of kind E on T_32 and a second member on T_g (g = 1..31), at the level of patterns.
// Structure agent; own code (method of dpat6.cpp).
// First pattern (kind E, reference position): the 60 labels (a,b), a < 32, a & 15 != 0, in the six blocks Q4*[2((a & 15) - 1) + b]
//   (the labels that are not constant on the point hyperplane {x_4 = 0} of F_2^6/<32>); the two labels of the direction 16 are free.
// Second pattern on T_g:
//   T: plane and top of F_2^6/<g>: 48 labels in three blocks;         D: the same without one class label l2 (nothing assumed about l2);
//   Q: pattern Q-bar of a system (p; f1,f2,f3; eps): 48 labels in four blocks B_0..B_3, and the mixture rule: a label of class (2,c) lies in B_c or B_{c+2};
//   E: a pattern of kind E: point hyperplane {d.x = c} of F_2^6/<g>, 60 labels in six blocks as an image of Q4* says.
// sigma: partial injection from the blocks of the second pattern to the six blocks of the first.  Consistent: a label placed by both patterns
// forces sigma; kind Q: a mixture label placed by the first pattern in block j needs sigma(c) = j or sigma(c+2) = j.
// Left out: kind D with l2 placed by the first pattern in its home block (then the second member is top-blind for this plane and top: mode ET).
// usage: epat6 MODE OUT     MODE = ET, ED, EQ, EE.   Output line: g -1 l2 identified sigma parameters node
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef unsigned __int128 u128;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const int YT[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};
static inline int idx(int a, int b) { return 2 * (a - 1) + b; }
static const char *Q4S = "010123020404030515150525454535";
static const char *DIG = "0123456789abcdefghijklmnopqrstuvwxyz";
static u128 F[6];
static void emit(const u128 *S, int n2, const u128 *Mc, int l2, int home2, int g, const char *prm, vector<string> &out, long &total) {
    int forced[6], usedBy[6]; for (int i = 0; i < 6; i++) { forced[i] = -1; usedBy[i] = -1; }
    for (int i = 0; i < n2; i++) for (int j = 0; j < 6; j++) if ((F[j] & S[i]) != 0) { if (forced[i] >= 0 && forced[i] != j) return; if (usedBy[j] >= 0 && usedBy[j] != i) return; forced[i] = j; usedBy[j] = i; }
    int s[6]; bool taken[6]; for (int j = 0; j < 6; j++) taken[j] = usedBy[j] >= 0;
    function<void(int)> rec = [&](int i) {
        if (i == n2) {
            if (Mc) for (int j = 0; j < 6; j++) for (int c = 0; c < 2; c++) if ((F[j] & Mc[c]) != 0 && s[c] != j && s[c + 2] != j) return;
            if (l2 >= 0) for (int j = 0; j < 6; j++) if (((u64)(F[j] >> l2) & 1) && s[home2] == j) return;
            string node(126, '.'); for (int j = 0; j < 6; j++) for (int t = 0; t < 62; t++) if ((u64)(F[j] >> t) & 1) node[t] = DIG[j];
            int nx = 6, ns = 0; char sg[8];
            for (int q = 0; q < n2; q++) { char ch = DIG[s[q] >= 0 ? s[q] : nx++]; ns += s[q] >= 0; sg[q] = DIG[s[q] + 1];
                for (int t = 0; t < 126; t++) if ((u64)(S[q] >> t) & 1) { if (node[t] != '.' && node[t] != ch) { fprintf(stderr, "FATAL: inconsistent node\n"); exit(3); } node[t] = ch; } }
            sg[n2] = 0; char buf[256]; snprintf(buf, sizeof buf, "%d -1 %d %d %s %s ", g, l2, ns, sg, prm); out.push_back(string(buf) + node); total++; return; }
        if (forced[i] >= 0) { s[i] = forced[i]; rec(i + 1); return; }
        s[i] = -1; rec(i + 1);
        for (int j = 0; j < 6; j++) if (!taken[j]) { taken[j] = true; s[i] = j; rec(i + 1); taken[j] = false; }
    };
    rec(0);
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: epat6 MODE OUT\n"); return 1; }
    char k2 = argv[1][1]; if (argv[1][0] != 'E' || !strchr("TDQE", k2)) { fprintf(stderr, "mode\n"); return 1; }
    for (int j = 0; j < 6; j++) F[j] = 0;
    for (int a = 1; a < 32; a++) { int a4 = a & 15; if (!a4) continue; for (int b = 0; b < 2; b++) F[Q4S[2 * (a4 - 1) + b] - '0'] |= (u128)1 << idx(a, b); }
    vector<array<int, 6>> tops;
    for (int x = 2; x < 6; x++) for (int y = 2; y < 6; y++) { if (y == x || (y >> 1) == (x >> 1)) continue; array<int, 6> t; for (int c = 0; c < 6; c++) t[c] = 2; t[0] = 0; t[x] = 0; t[1] = 1; t[y] = 1; tops.push_back(t); }
    if (tops.size() != 8) return 3;
    // orbit of Q4* under the level-4 group (order 645120)
    vector<array<char, 30>> orbit;
    if (k2 == 'E') {
        vector<array<int, 30>> gens;
        auto add = [&](function<int(int)> phi, int ex) { int inv[16]; for (int x = 0; x < 16; x++) inv[phi(x)] = x; array<int, 30> pm;
            for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) { auto f = [&](int y) { return par(a & inv[y]) ^ b ^ ex; }; int b2 = f(0), a2 = 0; for (int k = 0; k < 4; k++) a2 |= (f(1 << k) ^ b2) << k; pm[2 * (a - 1) + b] = 2 * (a2 - 1) + b2; }
            gens.push_back(pm); };
        for (int t = 1; t < 16; t <<= 1) add([t](int x) { return x ^ t; }, 0);
        for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) if (i != j) add([i, j](int x) { return x ^ ((x >> j & 1) << i); }, 0);
        add([](int x) { return x; }, 1);
        auto norm = [](const array<char, 30> &s) { array<char, 30> o; int ren[16]; for (int i = 0; i < 16; i++) ren[i] = -1; int n = 0; for (int i = 0; i < 30; i++) { int &r = ren[(int)s[i]]; if (r < 0) r = n++; o[i] = (char)r; } return o; };
        array<char, 30> s0; for (int i = 0; i < 30; i++) s0[i] = (char)(Q4S[i] - '0'); s0 = norm(s0);
        set<array<char, 30>> seen; seen.insert(s0); orbit.push_back(s0);
        for (size_t q = 0; q < orbit.size(); q++) { array<char, 30> s = orbit[q]; for (auto &pm : gens) { array<char, 30> t; for (int i = 0; i < 30; i++) t[pm[i]] = s[i]; t = norm(t); if (seen.insert(t).second) orbit.push_back(t); } }
        fprintf(stderr, "orbit of Q4* under the level-4 group: %zu partitions\n", orbit.size());
        if (orbit.size() != 161280) { fprintf(stderr, "FATAL orbit size\n"); return 3; }
    }
    vector<vector<string>> outs(32); long total = 0, tested = 0;
    #pragma omp parallel for schedule(dynamic, 1) reduction(+ : total, tested)
    for (int g = 1; g < 32; g++) {
        int k = __builtin_ctz(g); vector<int> reps; for (int x = 0; x < 64; x++) if (!(x >> k & 1)) reps.push_back(x);
        vector<string> &out = outs[g];
        if (k2 == 'T' || k2 == 'D') {
            struct Pl { array<u128, 6> C; int p, u, v; }; vector<Pl> pls; set<array<u128, 6>> seen;
            for (int p : reps) for (int u : reps) { if (!u) continue; for (int v : reps) { if (!v || v == u) continue;
                Pl P; for (int c = 0; c < 6; c++) P.C[c] = 0;
                for (int a = 1; a < 64; a++) { if (par(a & g)) continue; int ty = par(a & u) + 2 * par(a & v); if (!ty) continue; for (int b = 0; b < 2; b++) P.C[2 * (ty - 1) + (par(a & p) ^ b)] |= (u128)1 << idx(a, b); }
                array<u128, 6> key = P.C; sort(key.begin(), key.end()); if (!seen.insert(key).second) continue; P.p = p; P.u = u; P.v = v; pls.push_back(P); } }
            if (pls.size() != 1240) { fprintf(stderr, "FATAL plane count\n"); exit(3); }
            for (const Pl &P : pls) for (int ti = 0; ti < 8; ti++) {
                u128 X[3] = {0, 0, 0}; for (int c = 0; c < 6; c++) X[tops[ti][c]] |= P.C[c];
                char prm[64]; snprintf(prm, sizeof prm, "%d,%d,%d,%d", P.p, P.u, P.v, ti);
                if (k2 == 'T') { tested++; emit(X, 3, nullptr, -1, -1, g, prm, out, total); }
                else for (int t = 0; t < 126; t++) { int h = -1; for (int i = 0; i < 3; i++) if ((u64)(X[i] >> t) & 1) h = i; if (h < 0) continue; u128 S[3] = {X[0], X[1], X[2]}; S[h] &= ~((u128)1 << t); tested++; emit(S, 3, nullptr, t, h, g, prm, out, total); }
            }
        } else if (k2 == 'Q') {
            set<array<u128, 8>> seen;
            for (int p : reps) for (int f1 : reps) { if (!f1) continue; for (int f2 : reps) { if (!f2 || f2 == f1) continue; for (int f3 : reps) { if (!f3 || f3 == f1 || f3 == f2 || f3 == (f1 ^ f2)) continue; for (int eps = 0; eps < 2; eps++) {
                u128 B[4] = {0, 0, 0, 0}, M[2] = {0, 0};
                for (int a = 1; a < 64; a++) { if (par(a & g)) continue; int al = par(a & f1) | (par(a & f2) << 1) | (par(a & f3) << 2); if (!al) continue;
                    for (int b = 0; b < 2; b++) { int c = par(a & p) ^ b ^ eps; u128 bit = (u128)1 << idx(a, b); if (al == 2) M[c] |= bit; else B[YT[al][c]] |= bit; } }
                array<pair<u128, u128>, 4> pr; for (int i = 0; i < 4; i++) pr[i] = {B[i], M[i & 1]}; sort(pr.begin(), pr.end());
                array<u128, 8> key; for (int i = 0; i < 4; i++) { key[2 * i] = pr[i].first; key[2 * i + 1] = pr[i].second; }
                if (!seen.insert(key).second) continue;
                char prm[64]; snprintf(prm, sizeof prm, "%d;%d,%d,%d;%d", p, f1, f2, f3, eps); tested++; emit(B, 4, M, -1, -1, g, prm, out, total);
            } } } }
            if (seen.size() != 208320) { fprintf(stderr, "FATAL: number of Q-bar patterns %zu\n", seen.size()); exit(3); }
        } else {
            vector<int> labs; for (int a = 1; a < 64; a++) if (!par(a & g)) { labs.push_back(idx(a, 0)); labs.push_back(idx(a, 1)); }
            for (int d = 1; d < 64; d++) { if (par(d & g)) continue; for (int c = 0; c < 2; c++) {
                // affine identification of F_2^4 with {x in reps : d.x = c}
                vector<int> W; for (int w : reps) { if (!w || par(d & w)) continue; bool dep = false; int span[16], ns = 1; span[0] = 0; for (int q : W) { for (int z = 0; z < ns; z++) span[ns + z] = span[z] ^ q; ns *= 2; } for (int z = 0; z < ns; z++) if (span[z] == w) dep = true; if (!dep) W.push_back(w); if (W.size() == 4) break; }
                int x0 = 0; if (c) for (int x : reps) if (par(d & x)) { x0 = x; break; }
                int lab4[62], pos[62];
                for (int q = 0; q < 62; q++) { int a = labs[q] / 2 + 1, b = labs[q] & 1; pos[q] = labs[q]; int a4 = 0; for (int i = 0; i < 4; i++) a4 |= par(a & W[i]) << i; lab4[q] = a4 ? 2 * (a4 - 1) + (par(a & x0) ^ b) : -1; }
                char prm[64]; snprintf(prm, sizeof prm, "%d,%d", d, c);
                for (size_t oi = 0; oi < orbit.size(); oi++) { const array<char, 30> &Q = orbit[oi]; u128 S[6] = {0, 0, 0, 0, 0, 0};
                    for (int q = 0; q < 62; q++) if (lab4[q] >= 0) S[(int)Q[lab4[q]]] |= (u128)1 << pos[q];
                    tested++; char prm2[80]; snprintf(prm2, sizeof prm2, "%s,%zu", prm, oi); emit(S, 6, nullptr, -1, -1, g, prm2, out, total); }
            } }
        }
    }
    FILE *fo = fopen(argv[2], "w"); for (int g = 1; g < 32; g++) for (auto &l : outs[g]) fprintf(fo, "%s\n", l.c_str()); fclose(fo);
    printf("mode E%c: second patterns tested %ld; consistent cases written %ld\n", k2, tested, total);
    return 0;
}
