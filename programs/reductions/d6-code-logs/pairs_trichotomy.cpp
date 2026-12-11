// pairs_trichotomy.cpp : all pairs of top-blind hyperplane structures at level 6 (reductions/d6-shallow-addenda.md, Section 4.7).
// Hyperplanes T_32 and T_16.  pi_0 = p0 + <u0,v0> is a plane of F_2^6/<32> (1,240 planes), pi_1 = p1 + <u1,v1> a plane of F_2^6/<16> (1,240).
// For tops t0, t1 (8 x 8): the labels of the class directions of pi_0 in T_32 are put into three blocks according to t0, those of pi_1 in T_16
// according to t1; the pair is CONSISTENT if a partition of the 126 labels can have both structures, i.e. if identifying the blocks that share
// a label never identifies two of the three blocks of one side.  Every consistent case is classified by the geometry of the preimages
// A_0 = p0 + <32,u0,v0>, A_1 = p1 + <16,u1,v1>:
//   type A : 16 not in D0, 32 not in D1, A_0 + <16> = A_1 + <32>        (common lift, four independent vectors)
//   type B : A_0 = A_1                                                   (common lift, 32 + 16 in dir)
//   type T : 16 in D0, 32 in D1, D0 != D1, A_0 and A_1 meet              (twisted: two lines through one point of F_2^6/<32,16>)
//   other  : everything else  (claim: never consistent)
// Build: g++ -O2 -fopenmp -o pairs_trichotomy pairs_trichotomy.cpp
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
static inline int par(int v) { return __builtin_parity(v); }
struct Plane { int p, u, v; };
// planes of F_2^6/<w>: representatives with the bit of w cleared
static vector<Plane> planesMod(int w) { vector<int> vec; for (int x = 0; x < 64; x++) if (!(x & w)) vec.push_back(x); vector<Plane> out;
    for (int u : vec) for (int v : vec) { if (!u || v <= u) continue; int s = u ^ v; if (s < v) continue;   // u < v < u^v : each 2-dim subspace once
        set<int> done; for (int p : vec) { if (done.count(p)) continue; done.insert(p); done.insert(p ^ u); done.insert(p ^ v); done.insert(p ^ s); out.push_back({p, u, v}); } }
    return out; }
static int tops[8][6];   // tops[t][class index] -> block 0..2 ; class index = 2*((au | av<<1) - 1) + c
static void makeTops() { int n = 0; int perm[6];
    // all partitions of the six classes into three pairs of non-complementary classes (classes 2i, 2i+1 are complementary)
    for (int a = 1; a < 6; a++) { if (a == 1) continue; vector<int> rest; for (int x = 1; x < 6; x++) if (x != a) rest.push_back(x);
        for (int j = 1; j < 4; j++) { int b0 = rest[0], b1 = rest[j]; if ((b0 ^ 1) == b1) continue; vector<int> r2; for (int x : rest) if (x != b0 && x != b1) r2.push_back(x); if ((r2[0] ^ 1) == r2[1]) continue;
            perm[0] = 0; perm[a] = 0; perm[b0] = 1; perm[b1] = 1; perm[r2[0]] = 2; perm[r2[1]] = 2; for (int x = 0; x < 6; x++) tops[n][x] = perm[x]; n++; } }
    if (n != 8) { fprintf(stderr, "tops %d\n", n); exit(2); } }
static int spanDim(vector<int> g) { int basis[6], nb = 0; for (int x : g) { for (int i = 0; i < nb; i++) x = min(x, x ^ basis[i]); if (x) basis[nb++] = x; } return nb; }
static bool inSpan(vector<int> g, int x) { return spanDim(g) == spanDim([&] { auto h = g; h.push_back(x); return h; }()); }
int main() { makeTops(); auto P0 = planesMod(32), P1 = planesMod(16); printf("planes %zu %zu\n", P0.size(), P1.size());
    // class index of every label for every plane, restricted to the hyperplane; -1 = not a class label or not in the hyperplane
    auto cls = [](const Plane &pl, int w, vector<signed char> &c) { c.assign(126, -1); for (int a = 1; a < 64; a++) { if (par(a & w)) continue; int au = par(a & pl.u), av = par(a & pl.v); if (!au && !av) continue;
            for (int b = 0; b < 2; b++) c[2 * (a - 1) + b] = 2 * ((au | av << 1) - 1) + (par(a & pl.p) ^ b); } };
    vector<vector<signed char>> C0(P0.size()), C1(P1.size()); for (size_t i = 0; i < P0.size(); i++) cls(P0[i], 32, C0[i]); for (size_t i = 0; i < P1.size(); i++) cls(P1[i], 16, C1[i]);
    long cnt[4][2] = {{0}}; long cfg[4] = {0}; map<pair<int, int>, long> hist;   // per type: configurations, consistent pairs of tops; histogram (type, consistent tops per configuration)
    #pragma omp parallel for schedule(dynamic, 8)
    for (size_t i = 0; i < P0.size(); i++) { long lc[4][2] = {{0}}, lcfg[4] = {0}; map<pair<int, int>, long> lh;
        for (size_t j = 0; j < P1.size(); j++) { const Plane &a = P0[i], &b = P1[j];
            vector<int> D0 = {32, a.u, a.v}, D1 = {16, b.u, b.v}; int type;
            bool w1in0 = inSpan(D0, 16), w0in1 = inSpan(D1, 32);
            if (!w1in0 && !w0in1) { vector<int> B0 = {32, 16, a.u, a.v}, B1 = {32, 16, b.u, b.v}; bool same = inSpan(B0, b.u) && inSpan(B0, b.v) && inSpan(B0, a.p ^ b.p); type = same ? 0 : 3; }
            else if (w1in0 && w0in1) { bool sameD = inSpan(D0, b.u) && inSpan(D0, b.v); if (sameD) type = inSpan(D0, a.p ^ b.p) ? 1 : 3; else { vector<int> S = {32, 16, a.u, a.v, b.u, b.v}; type = inSpan(S, a.p ^ b.p) ? 2 : 3; } }
            else type = 3;
            // pairs of classes (c0, c1) that share a label
            bool share[6][6]; memset(share, 0, sizeof share); const auto &c0 = C0[i]; const auto &c1 = C1[j]; for (int l = 0; l < 126; l++) if (c0[l] >= 0 && c1[l] >= 0) share[c0[l]][c1[l]] = true;
            int ok = 0; for (int t0 = 0; t0 < 8; t0++) for (int t1 = 0; t1 < 8; t1++) { int par6[6]; for (int x = 0; x < 6; x++) par6[x] = x; function<int(int)> fd = [&](int x) { return par6[x] == x ? x : par6[x] = fd(par6[x]); };
                    for (int x = 0; x < 6; x++) for (int y = 0; y < 6; y++) if (share[x][y]) par6[fd(tops[t0][x])] = fd(3 + tops[t1][y]);
                    bool good = fd(0) != fd(1) && fd(0) != fd(2) && fd(1) != fd(2) && fd(3) != fd(4) && fd(3) != fd(5) && fd(4) != fd(5); if (good) ok++; }
            lcfg[type]++; lc[type][0] += ok ? 1 : 0; lc[type][1] += ok; lh[{type, ok}]++; }
        #pragma omp critical
        { for (int t = 0; t < 4; t++) { cfg[t] += lcfg[t]; cnt[t][0] += lc[t][0]; cnt[t][1] += lc[t][1]; } for (auto &kv : lh) hist[kv.first] += kv.second; } }
    const char *nm[4] = {"A (common lift)", "B (common lift)", "T (twisted)", "other"};
    for (int t = 0; t < 4; t++) printf("type %-16s: configurations %8ld, with a consistent pair of tops %8ld, consistent pairs of tops %9ld\n", nm[t], cfg[t], cnt[t][0], cnt[t][1]);
    for (auto &kv : hist) printf("  type %d: %ld configurations with %d consistent pairs of tops\n", kv.first.first, kv.second, kv.first.second);
    bool pass = cnt[3][1] == 0; printf("%s\n", pass ? "CLAIM HOLDS: every consistent pair is of type A, B or T" : "CLAIM FAILS"); return pass ? 0 : 1; }
