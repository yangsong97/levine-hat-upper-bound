// f1enum.cpp : enumeration of the consistent configurations of Appendix F1, written from the text of the appendix
// (writer of the appendix; a check of the description, independent of the programs of the sources).
// usage: f1enum MODE OUT   MODE = L0 | PP | UV | DT | QD | DD
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned __int128 u128; typedef uint64_t u64;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static inline u128 bit(int a, int b) { return (u128)1 << (2 * (a - 1) + b); }
// block of the class (alpha, c) in the fixed pattern; -1: not a pattern label
static int blockOf(int al, int c) {
    switch (al) { case 1: return c ? 1 : 0; case 3: return c ? 3 : 2; case 4: return c ? 2 : 0; case 5: return c ? 2 : 1; case 6: return c ? 3 : 1; case 7: return c ? 3 : 0; }
    return -1;
}
struct Sys { u128 Y[4], M[2]; int p, f1, f2, f3, eps; };
// system of the quotient by <g>; labels: directions a with a.g = 0 among 1..lim-1
static Sys mkSys(int g, int lim, int p, int f1, int f2, int f3, int eps) {
    Sys s; for (int j = 0; j < 4; j++) s.Y[j] = 0; s.M[0] = s.M[1] = 0; s.p = p; s.f1 = f1; s.f2 = f2; s.f3 = f3; s.eps = eps;
    for (int a = 1; a < lim; a++) { if (par(a & g)) continue; int al = par(a & f1) + 2 * par(a & f2) + 4 * par(a & f3);
        for (int b = 0; b < 2; b++) { int c = par(a & p) ^ b ^ eps; if (al == 2) s.M[c] |= bit(a, b); else if (al) s.Y[blockOf(al, c)] |= bit(a, b); } }
    return s;
}
static vector<int> repsOf(int g) { int k = __builtin_ctz(g); vector<int> r; for (int x = 0; x < 64; x++) if (!(x >> k & 1)) r.push_back(x); return r; }
// all systems of F_2^6/<g>, one per pattern; also checks "8 systems per pattern with the same mixture rule"
static vector<Sys> patterns(int g, int lim, const vector<int> &reps, long &nsys, long &clash) {
    map<array<u128, 4>, int> seen; vector<Sys> pats; vector<int> cnt; nsys = 0; clash = 0;
    for (int p : reps) for (int f1 : reps) if (f1) for (int f2 : reps) if (f2 && f2 != f1) for (int f3 : reps) if (f3 && f3 != f1 && f3 != f2 && f3 != (f1 ^ f2))
        for (int eps = 0; eps < 2; eps++) { Sys s = mkSys(g, lim, p, f1, f2, f3, eps); nsys++; array<u128, 4> key = {s.Y[0], s.Y[1], s.Y[2], s.Y[3]}; sort(key.begin(), key.end());
            auto it = seen.find(key); if (it == seen.end()) { seen[key] = pats.size(); pats.push_back(s); cnt.push_back(1); continue; }
            const Sys &r = pats[it->second]; cnt[it->second]++;
            // same mixture labels, same unordered pair of allowed sets for each mixture label
            bool ok = (s.M[0] | s.M[1]) == (r.M[0] | r.M[1]);
            for (int c = 0; c < 2 && ok; c++) for (int d = 0; d < 2 && ok; d++) if (s.M[c] & r.M[d]) { if (!((s.Y[c] == r.Y[d] && s.Y[c + 2] == r.Y[d + 2]) || (s.Y[c] == r.Y[d + 2] && s.Y[c + 2] == r.Y[d]))) ok = false; }
            if (!ok) clash++; }
    for (int c : cnt) if (c != 8) clash++;
    return pats;
}
struct Pl { u128 P[3]; };   // a plane with a top: the three pairs as label sets
// all (plane, top) of F_2^6/<g>: planes as sets of four cosets, classes by the two points covered
static vector<Pl> planeTops(int g, const vector<int> &reps, long &nplanes) {
    set<array<int, 4>> seen; vector<Pl> out; nplanes = 0;
    // the 6 two-subsets of {0,1,2,3} as bit masks, and all matchings into pairs sharing exactly one point
    int sub[6] = {3, 5, 6, 9, 10, 12}; vector<array<int, 6>> tops;
    int perm[6] = {0, 1, 2, 3, 4, 5};
    set<set<set<int>>> ts;
    do { bool ok = true; set<set<int>> t; for (int i = 0; i < 6; i += 2) { if (__builtin_popcount(sub[perm[i]] & sub[perm[i + 1]]) != 1) ok = false; t.insert({perm[i], perm[i + 1]}); } if (ok) ts.insert(t); } while (next_permutation(perm, perm + 6));
    for (auto &t : ts) { array<int, 6> a; int n = 0; for (auto &pr : t) { for (int c : pr) a[c] = n; n++; } tops.push_back(a); }
    if (tops.size() != 8) { fprintf(stderr, "FATAL tops %zu\n", tops.size()); exit(3); }
    for (int p : reps) for (int u : reps) if (u) for (int v : reps) if (v && v != u) {
        array<int, 4> pts = {p, p ^ u, p ^ v, p ^ u ^ v}; array<int, 4> key = pts; sort(key.begin(), key.end()); if (!seen.insert(key).second) continue; nplanes++;
        u128 C[6] = {0, 0, 0, 0, 0, 0};
        for (int a = 1; a < 64; a++) { if (par(a & g)) continue; for (int b = 0; b < 2; b++) { int m = 0; for (int i = 0; i < 4; i++) if (par(a & pts[i]) ^ b) m |= 1 << i; for (int c = 0; c < 6; c++) if (m == sub[c]) C[c] |= bit(a, b); } }
        for (auto &t : tops) { Pl P; P.P[0] = P.P[1] = P.P[2] = 0; for (int c = 0; c < 6; c++) P.P[t[c]] |= C[c]; out.push_back(P); } }
    return out;
}
static vector<array<int, 4>> injections(int m, int n) {   // partial injections {0..m-1} -> {0..n-1}; -1 = undefined
    vector<array<int, 4>> r; array<int, 4> s = {-1, -1, -1, -1};
    function<void(int)> rec = [&](int i) { if (i == m) { r.push_back(s); return; } s[i] = -1; rec(i + 1); for (int j = 0; j < n; j++) { bool used = false; for (int k = 0; k < i; k++) if (s[k] == j) used = true; if (!used) { s[i] = j; rec(i + 1); } } s[i] = -1; };
    rec(0); return r;
}
static string nodeString(const u128 *F, int nf, const u128 *S, int ns, const int *blk) {   // F_j -> j ; S_i -> blk[i]; then renamed by first appearance
    int a[126]; for (int t = 0; t < 126; t++) a[t] = -1;
    for (int j = 0; j < nf; j++) for (int t = 0; t < 126; t++) if ((u64)(F[j] >> t) & 1) a[t] = j;
    for (int i = 0; i < ns; i++) for (int t = 0; t < 126; t++) if ((u64)(S[i] >> t) & 1) { if (a[t] >= 0 && a[t] != blk[i]) { fprintf(stderr, "FATAL two blocks\n"); exit(3); } a[t] = blk[i]; }
    int ren[16]; for (int i = 0; i < 16; i++) ren[i] = -1; int n = 0; string s(126, '.');
    for (int t = 0; t < 126; t++) if (a[t] >= 0) { if (ren[a[t]] < 0) ren[a[t]] = n++; s[t] = (char)('0' + ren[a[t]]); }
    return s;
}
int main(int argc, char **argv) {
    if (argc < 3) return 1; string mode = argv[1];
    Sys K0 = mkSys(32, 32, 0, 4, 8, 16, 0);
    if (mode == "L0") {   // level 5: all systems, patterns, 8 per pattern, mixture rule
        vector<int> reps; for (int x = 0; x < 32; x++) reps.push_back(x); long nsys, clash; vector<Sys> pats = patterns(32, 32, reps, nsys, clash);
        printf("L0: systems %ld, patterns %zu, patterns without 8 systems or with different mixture rules among their systems: %ld\n", nsys, pats.size(), clash); return 0;
    }
    vector<vector<array<u64, 6>>> packs(32);
    vector<vector<string>> outs(32); long total = 0, tested = 0, freePlaced = 0, omitted = 0, same = 0; long perg[32] = {0};
    // reference plane and top for a first member of kind D: plane {0,1,2,3}, alpha = bit 0, beta = bit 1, gamma = b
    u128 R[3] = {0, 0, 0};
    for (int a = 1; a < 32; a++) { int al = a & 1, be = (a >> 1) & 1; if (!al && !be) continue; for (int b = 0; b < 2; b++) { int c = al * 100 + be * 10 + b; int j = (c == 100 || c == 10) ? 0 : (c == 101 || c == 110) ? 1 : 2; R[j] |= bit(a, b); } }
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:total,tested,freePlaced,omitted,same)
    for (int g = 1; g < 32; g++) {
        vector<int> reps = repsOf(g); vector<string> &out = outs[g]; long cntg = 0;
        if (mode == "PP") {
            long nsys, clash; vector<Sys> pats = patterns(g, 64, reps, nsys, clash); if (pats.size() != 208320 || clash) { fprintf(stderr, "FATAL patterns\n"); exit(3); }
            vector<array<int, 4>> sg = injections(4, 4);
            for (const Sys &P : pats) for (auto &s : sg) { tested++; bool ok = true;
                for (int i = 0; i < 4 && ok; i++) for (int j = 0; j < 4; j++) if ((K0.Y[i] & P.Y[j]) && s[i] != j) { ok = false; break; }                         // (1)
                for (int c = 0; c < 2 && ok; c++) for (int j = 0; j < 4; j++) if (K0.M[c] & P.Y[j]) { if (!(s[c] == j || s[c + 2] == j)) { ok = false; break; } }       // (2)
                for (int i = 0; i < 4 && ok; i++) for (int c = 0; c < 2; c++) if ((K0.Y[i] & P.M[c]) && s[i] != c && s[i] != c + 2) { ok = false; break; }               // (3)
                for (int c = 0; c < 2 && ok; c++) for (int d = 0; d < 2; d++) if (K0.M[c] & P.M[d]) { bool any = false; for (int i = c; i < 4; i += 2) if (s[i] == d || s[i] == d + 2) any = true; if (!any) { ok = false; break; } }  // (4)
                if (!ok) continue;
                int blk[4], nx = 4; for (int j = 0; j < 4; j++) { blk[j] = -1; for (int i = 0; i < 4; i++) if (s[i] == j) blk[j] = i; if (blk[j] < 0) blk[j] = nx++; }
                out.push_back(to_string(g) + " " + nodeString(K0.Y, 4, P.Y, 4, blk)); cntg++; }
        } else {
            long npl; vector<Pl> pts = planeTops(g, reps, npl); if (npl != 1240 || pts.size() != 9920) { fprintf(stderr, "FATAL planes\n"); exit(3); }
            bool firstQ = (mode == "UV" || mode == "QD"), firstD = (mode == "DT" || mode == "DD"), secondD = (mode == "QD" || mode == "DD");
            int nf = firstQ ? 4 : 3; const u128 *F0 = firstQ ? K0.Y : R; vector<array<int, 4>> sg = injections(3, nf);
            vector<int> L1; if (firstD) { for (int t = 0; t < 62; t++) if ((u64)((R[0] | R[1] | R[2]) >> t) & 1) L1.push_back(t); } else L1.push_back(-1);
            for (const Pl &P : pts) {
                vector<int> L2; if (secondD) { for (int t = 0; t < 126; t++) if ((u64)((P.P[0] | P.P[1] | P.P[2]) >> t) & 1) L2.push_back(t); } else L2.push_back(-1);
                for (int l1 : L1) for (int l2 : L2) { tested++;
                    u128 F[4] = {0, 0, 0, 0}, S[3]; int h1 = -1, h2 = -1;
                    for (int j = 0; j < nf; j++) { F[j] = F0[j]; if (l1 >= 0 && ((u64)(F[j] >> l1) & 1)) { h1 = j; F[j] &= ~((u128)1 << l1); } }
                    for (int i = 0; i < 3; i++) { S[i] = P.P[i]; if (l2 >= 0 && ((u64)(S[i] >> l2) & 1)) { h2 = i; S[i] &= ~((u128)1 << l2); } }
                    bool O[4][3]; bool mx[2][3]; for (int j = 0; j < nf; j++) for (int i = 0; i < 3; i++) O[j][i] = (F[j] & S[i]) != 0;
                    for (int c = 0; c < 2; c++) for (int i = 0; i < 3; i++) mx[c][i] = firstQ && (K0.M[c] & S[i]) != 0;
                    for (auto &s : sg) { bool ok = true;
                        for (int i = 0; i < 3 && ok; i++) { for (int j = 0; j < nf; j++) if (O[j][i] && s[i] != j) { ok = false; break; }                             // (1)
                            for (int c = 0; c < 2 && ok; c++) if (mx[c][i] && s[i] != c && s[i] != c + 2) ok = false; }                                          // (2)
                        if (!ok) continue;
                        bool home = false;                                                                                                                       // (H)
                        if (l1 >= 0) for (int i = 0; i < 3; i++) if (((u64)(S[i] >> l1) & 1) && s[i] == h1) home = true;
                        if (l2 >= 0) for (int j = 0; j < nf; j++) if (((u64)(F[j] >> l2) & 1) && s[h2] == j) home = true;
                        if (home) { omitted++; continue; }
                        bool fp = false; if (l1 >= 0) for (int i = 0; i < 3; i++) if ((u64)(S[i] >> l1) & 1) fp = true; if (l2 >= 0) for (int j = 0; j < nf; j++) if ((u64)(F[j] >> l2) & 1) fp = true; if (fp) freePlaced++;
                        cntg++; if (l1 >= 0 && l1 == l2) same++;
                        { int blk[3], nx = nf; for (int i = 0; i < 3; i++) blk[i] = s[i] >= 0 ? s[i] : nx++; string st = nodeString(F, nf, S, 3, blk);
                          array<u64, 6> pk = {0, 0, 0, 0, 0, 0}; for (int t = 0; t < 126; t++) { u64 v = st[t] == '.' ? 0 : (u64)(st[t] - '0' + 1); pk[t / 21] |= v << (3 * (t % 21)); } packs[g].push_back(pk);   // exact packing, 3 bits per label
                          if (mode != "DD") out.push_back(to_string(g) + " " + to_string(l1) + " " + to_string(l2) + " " + st); } } } }
        }
        total += cntg; perg[g] = cntg;
    }
    FILE *fo = fopen(argv[2], "w"); for (int g = 1; g < 32; g++) for (auto &l : outs[g]) fprintf(fo, "%s\n", l.c_str()); fclose(fo);
    printf("%s: tested %ld; consistent %ld; omitted by (H) %ld; consistent with a free label placed by the other pattern %ld\nper g:", mode.c_str(), tested, total, omitted, freePlaced);
    for (int g = 1; g < 32; g++) printf(" %d:%ld", g, perg[g]); printf("\n");
    printf("%s: consistent cases with the same free label for both patterns: %ld\n", mode.c_str(), same);
    if (mode != "PP") { vector<array<u64, 6>> all; for (int g = 1; g < 32; g++) all.insert(all.end(), packs[g].begin(), packs[g].end()); size_t n = all.size(); sort(all.begin(), all.end()); size_t d = unique(all.begin(), all.end()) - all.begin();
        printf("%s: nodes of consistent cases %zu; different nodes (all g together, blocks renamed by first appearance) %zu\n", mode.c_str(), n, d); }
    return 0;
}
