// gpat6.cpp : relative positions of a first member given by an explicit level-5 pattern on T_32 and a second member on T_g (g = 1..31), at the level of patterns.
// Structure agent; own code (generalisation of epat6.cpp: the first pattern is an argument).
// usage: gpat6 FIRST MODE OUT [SECOND]
//   FIRST : 62 characters (label (a,b), a < 32, at position 2(a-1)+b): block ids 0-9a-z, or '.' for a label that the pattern leaves free. Reference position on T_32.
//   MODE  : T  second member top-blind (plane and top of F_2^6/<g>: 48 labels in three blocks)
//           D  the same without one class label l2 (nothing assumed about l2)
//           Q  pattern Q-bar of a system (p; f1,f2,f3; eps): 48 labels in four blocks, and the mixture rule
//           E  a pattern of kind E (point hyperplane of F_2^6/<g>, 60 labels in six blocks as an image of Q4* under the full level-4 group says)
//           X  all images under G_5 of the fully placed level-5 partition SECOND (62 characters), read on T_g
//           S  no enumeration: the stabiliser of FIRST (fully placed) in G_5 is written to OUT, one element per line: c0 c1 c2 c3 c4 t e
//              (label map (a,b) -> (B a, b + a.t + e), B a = xor of the columns c_j over the bits j of a)
// sigma: partial injection from the blocks of the second pattern to the blocks of the first.  Consistent: a label placed by both patterns forces sigma;
// kind Q: a mixture label of class (2,c) placed by the first pattern in block j needs sigma(c) = j or sigma(c+2) = j.
// Left out: kind D with l2 placed by the first pattern in the block that sigma identifies with its home block (then (D2) fails).
// Output line: g -1 l2 identified sigma parameters node      (node: 126 characters, '.' = unplaced; first pattern blocks 0..n1-1, further blocks of the second pattern after them)
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef unsigned __int128 u128;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const int YT[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};
static inline int idx(int a, int b) { return 2 * (a - 1) + b; }
static const char *Q4S = "010123020404030515150525454535";
static const char *DIG = "0123456789abcdefghijklmnopqrstuvwxyz";
static int dec(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }
static u128 F[16]; static int N1 = 0;
static void emit(const u128 *S, int n2, const u128 *Mc, int l2, int home2, int g, const char *prm, vector<string> &out, long &total) {
    int forced[16], usedBy[16]; for (int i = 0; i < 16; i++) { forced[i] = -1; usedBy[i] = -1; }
    for (int i = 0; i < n2; i++) for (int j = 0; j < N1; j++) if ((F[j] & S[i]) != 0) { if (forced[i] >= 0 && forced[i] != j) return; if (usedBy[j] >= 0 && usedBy[j] != i) return; forced[i] = j; usedBy[j] = i; }
    int s[16]; bool taken[16]; for (int j = 0; j < N1; j++) taken[j] = usedBy[j] >= 0;
    function<void(int)> rec = [&](int i) {
        if (i == n2) {
            if (Mc) for (int j = 0; j < N1; j++) for (int c = 0; c < 2; c++) if ((F[j] & Mc[c]) != 0 && s[c] != j && s[c + 2] != j) return;
            if (l2 >= 0) for (int j = 0; j < N1; j++) if (((u64)(F[j] >> l2) & 1) && s[home2] == j) return;
            string node(126, '.'); for (int j = 0; j < N1; j++) for (int t = 0; t < 62; t++) if ((u64)(F[j] >> t) & 1) node[t] = DIG[j];
            int nx = N1, ns = 0; char sg[20];
            for (int q = 0; q < n2; q++) { char ch = DIG[s[q] >= 0 ? s[q] : nx++]; ns += s[q] >= 0; sg[q] = DIG[s[q] + 1];
                for (int t = 0; t < 126; t++) if ((u64)(S[q] >> t) & 1) { if (node[t] != '.' && node[t] != ch) { fprintf(stderr, "FATAL: inconsistent node\n"); exit(3); } node[t] = ch; } }
            sg[n2] = 0; char buf[256]; snprintf(buf, sizeof buf, "%d -1 %d %d %s %s ", g, l2, ns, sg, prm); out.push_back(string(buf) + node); total++; return; }
        if (forced[i] >= 0) { s[i] = forced[i]; rec(i + 1); return; }
        s[i] = -1; rec(i + 1);
        for (int j = 0; j < N1; j++) if (!taken[j]) { taken[j] = true; s[i] = j; rec(i + 1); taken[j] = false; }
    };
    rec(0);
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: gpat6 FIRST MODE OUT [SECOND]\n"); return 1; }
    string first = argv[1]; char k2 = argv[2][0]; if (first.size() != 62 || !strchr("TDQEXS", k2)) { fprintf(stderr, "arguments\n"); return 1; }
    int first1[62]; { int ren[64]; for (int i = 0; i < 64; i++) ren[i] = -1; for (int t = 0; t < 62; t++) { if (first[t] == '.') { first1[t] = -1; continue; } int v = dec(first[t]); if (ren[v] < 0) ren[v] = N1++; first1[t] = ren[v]; } }
    if (N1 > 16) { fprintf(stderr, "too many blocks\n"); return 1; }
    for (int j = 0; j < 16; j++) F[j] = 0;
    for (int t = 0; t < 62; t++) if (first1[t] >= 0) F[first1[t]] |= (u128)1 << t;
    vector<array<int, 6>> tops;
    for (int x = 2; x < 6; x++) for (int y = 2; y < 6; y++) { if (y == x || (y >> 1) == (x >> 1)) continue; array<int, 6> t; for (int c = 0; c < 6; c++) t[c] = 2; t[0] = 0; t[x] = 0; t[1] = 1; t[y] = 1; tops.push_back(t); }
    if (tops.size() != 8) return 3;
    // GL(5,2) by columns
    vector<array<int, 5>> GL;
    if (k2 == 'X' || k2 == 'S') {
        for (int c0 = 1; c0 < 32; c0++) for (int c1 = 1; c1 < 32; c1++) { if (c1 == c0) continue; for (int c2 = 1; c2 < 32; c2++) { if (c2 == c0 || c2 == c1 || c2 == (c0 ^ c1)) continue;
            bool sp3[32] = {0}; for (int m = 0; m < 8; m++) sp3[((m & 1) ? c0 : 0) ^ ((m & 2) ? c1 : 0) ^ ((m & 4) ? c2 : 0)] = true;
            for (int c3 = 1; c3 < 32; c3++) { if (sp3[c3]) continue; bool sp4[32] = {0}; for (int v = 0; v < 32; v++) if (sp3[v]) { sp4[v] = true; sp4[v ^ c3] = true; }
                for (int c4 = 1; c4 < 32; c4++) if (!sp4[c4]) GL.push_back({c0, c1, c2, c3, c4}); } } }
        if (GL.size() != 9999360) { fprintf(stderr, "FATAL: GL(5,2) has %zu elements\n", GL.size()); return 3; }
    }
    int sec[62], n2x = 0;
    if (k2 == 'X' || k2 == 'S') {
        string second = k2 == 'S' ? first : (argc > 4 ? string(argv[4]) : string());
        if (second.size() != 62) { fprintf(stderr, "SECOND missing\n"); return 1; }
        int ren[64]; for (int i = 0; i < 64; i++) ren[i] = -1; for (int t = 0; t < 62; t++) { if (second[t] == '.') { fprintf(stderr, "SECOND must be fully placed\n"); return 1; } int v = dec(second[t]); if (ren[v] < 0) ren[v] = n2x++; sec[t] = ren[v]; }
        if (n2x > 16) { fprintf(stderr, "too many blocks\n"); return 1; }
    }
    if (k2 == 'S') {
        for (int t = 0; t < 62; t++) if (first1[t] < 0) { fprintf(stderr, "FIRST must be fully placed for mode S\n"); return 1; }
        vector<string> lines;
        #pragma omp parallel for schedule(dynamic, 4096)
        for (size_t bi = 0; bi < GL.size(); bi++) {
            int Ba[32]; Ba[0] = 0; for (int a = 1; a < 32; a++) { int low = __builtin_ctz(a); Ba[a] = Ba[a & (a - 1)] ^ GL[bi][low]; }
            for (int t = 0; t < 32; t++) for (int e = 0; e < 2; e++) {
                int m12[16], m21[16]; for (int i = 0; i < 16; i++) { m12[i] = -1; m21[i] = -1; } bool ok = true;
                for (int a = 1; a < 32 && ok; a++) for (int b = 0; b < 2; b++) { int i = sec[idx(Ba[a], b ^ par(a & t) ^ e)], j = first1[idx(a, b)];
                    if (m12[i] < 0 && m21[j] < 0) { m12[i] = j; m21[j] = i; } else if (m12[i] != j || m21[j] != i) { ok = false; break; } }
                if (!ok) continue;
                char buf[96]; snprintf(buf, sizeof buf, "%d %d %d %d %d %d %d", GL[bi][0], GL[bi][1], GL[bi][2], GL[bi][3], GL[bi][4], t, e);
                #pragma omp critical
                lines.push_back(buf);
            }
        }
        sort(lines.begin(), lines.end()); FILE *fo = fopen(argv[3], "w"); for (auto &l : lines) fprintf(fo, "%s\n", l.c_str()); fclose(fo);
        printf("stabiliser of FIRST in G_5: %zu elements\n", lines.size()); return 0;
    }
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
        if (orbit.size() != 161280) { fprintf(stderr, "FATAL orbit size\n"); return 3; }
    }
    vector<vector<string>> outs(32); long total = 0, tested = 0;
    if (k2 == 'X') {
        // identification of T_g with level 5: coordinates = the unit vectors e_i, i != k (k = lowest bit of g), in increasing order; the level-5 labels with a5 < 16 are the labels of T_32 and T_g
        static int idx6[32][62];
        for (int g = 1; g < 32; g++) { int k = __builtin_ctz(g); int pos[5], n = 0; for (int i = 0; i < 6; i++) if (i != k) pos[n++] = i;
            for (int a5 = 1; a5 < 32; a5++) { int a = 0; for (int j = 0; j < 5; j++) if (a5 >> j & 1) a |= 1 << pos[j]; if (par(a & g)) a |= 1 << k; if (par(a & g) || a == 0) { fprintf(stderr, "FATAL idx6\n"); return 3; }
                for (int b = 0; b < 2; b++) idx6[g][idx(a5, b)] = idx(a, b); }
            for (int l = 0; l < 30; l++) if (idx6[g][l] >= 62) { fprintf(stderr, "FATAL common labels\n"); return 3; } }
        vector<set<string>> seen(32);
        #pragma omp parallel for schedule(dynamic, 2048) reduction(+ : tested)
        for (size_t bi = 0; bi < GL.size(); bi++) {
            int Ba[32]; Ba[0] = 0; for (int a = 1; a < 32; a++) { int low = __builtin_ctz(a); Ba[a] = Ba[a & (a - 1)] ^ GL[bi][low]; }
            int img[62];
            for (int t = 0; t < 32; t++) for (int e = 0; e < 2; e++) {
                bool built = false;
                for (int g = 1; g < 32; g++) {
                    tested++;
                    int m12[16], m21[16]; for (int i = 0; i < 16; i++) { m12[i] = -1; m21[i] = -1; } bool ok = true;
                    for (int l = 0; l < 30; l++) { int a = l / 2 + 1, b = l & 1; int j = first1[idx6[g][l]]; if (j < 0) continue; int i = sec[idx(Ba[a], b ^ par(a & t) ^ e)];
                        if (m12[i] < 0 && m21[j] < 0) { m12[i] = j; m21[j] = i; } else if (m12[i] != j || m21[j] != i) { ok = false; break; } }
                    if (!ok) continue;
                    if (!built) { for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) img[idx(a, b)] = sec[idx(Ba[a], b ^ par(a & t) ^ e)]; built = true; }
                    u128 S[16]; for (int i = 0; i < 16; i++) S[i] = 0; string key(62, '0'); int ren[16]; for (int i = 0; i < 16; i++) ren[i] = -1; int nx = 0;
                    for (int l = 0; l < 62; l++) { S[img[l]] |= (u128)1 << idx6[g][l]; }
                    // key: the image as a partition of the labels of T_g in the order of their level-6 index
                    { vector<pair<int, int>> v; for (int l = 0; l < 62; l++) v.push_back({idx6[g][l], img[l]}); sort(v.begin(), v.end()); for (int q = 0; q < 62; q++) { int &r = ren[v[q].second]; if (r < 0) r = nx++; key[q] = DIG[r]; } }
                    #pragma omp critical
                    { if (seen[g].insert(key).second) { // renumber the blocks of the image by first occurrence (in level-6 label order), so that sigma does not depend on the group element found first
                            u128 S2[16]; for (int i = 0; i < 16; i++) S2[i] = 0; for (int i = 0; i < 16; i++) if (ren[i] >= 0) S2[ren[i]] = S[i];
                            char prm[64]; snprintf(prm, sizeof prm, "img%zu", seen[g].size() - 1); emit(S2, n2x, nullptr, -1, -1, g, prm, outs[g], total); } }
                }
            }
        }
        for (int g = 1; g < 32; g++) sort(outs[g].begin(), outs[g].end());
    } else {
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
    }
    FILE *fo = fopen(argv[3], "w"); for (int g = 1; g < 32; g++) for (auto &l : outs[g]) fprintf(fo, "%s\n", l.c_str()); fclose(fo);
    printf("first pattern: %d blocks, %d placed labels; mode %c: second patterns tested %ld; consistent cases written %ld\n", N1, (int)count_if(first1, first1 + 62, [](int v) { return v >= 0; }), k2, tested, total);
    return 0;
}
