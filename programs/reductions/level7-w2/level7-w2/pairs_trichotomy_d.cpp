// pairs_trichotomy_d.cpp : all pairs of 2-blind-with-a-top hyperplane structures at level LEVEL (6 or 7); the level-6 case is
// pairs_trichotomy.cpp of reductions/d6-shallow-addenda.md, Section 4.7, and must reproduce its counts.
// Hyperplanes T_w0, T_w1 with w0 = 2^(LEVEL-1), w1 = 2^(LEVEL-2).  pi_0 = p0 + <u0,v0> is a plane of F_2^LEVEL/<w0>, pi_1 = p1 + <u1,v1> a plane
// of F_2^LEVEL/<w1>.  For tops t0, t1 (8 x 8): the labels of the class directions of pi_0 in T_w0 are put into three blocks according to t0,
// those of pi_1 in T_w1 according to t1; the pair is CONSISTENT if identifying the blocks that share a label never identifies two of the
// three blocks of one side (necessary for the existence of a partition with both structures).  Geometry of the preimages
// A_0 = p0 + <w0,u0,v0>, A_1 = p1 + <w1,u1,v1>, D_i = dir A_i:
//   type A : w1 not in D0, w0 not in D1, A_0 + <w1> = A_1 + <w0>
//   type B : A_0 = A_1
//   type T : w1 in D0, w0 in D1, D0 != D1, A_0 and A_1 meet
//   other  : everything else  (claim: never consistent)
// Build: g++ -O2 -fopenmp -DLEVEL=7 -o pairs_trichotomy7 pairs_trichotomy_d.cpp
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
#ifndef LEVEL
#define LEVEL 7
#endif
static const int NP = 1 << LEVEL, NL = 2 * (NP - 1), W0 = 1 << (LEVEL - 1), W1 = 1 << (LEVEL - 2);
static inline int par(int v) { return __builtin_parity(v); }
struct Plane { int p, u, v; };
static vector<Plane> planesMod(int w) { vector<int> vec; for (int x = 0; x < NP; x++) if (!(x & w)) vec.push_back(x); vector<Plane> out;
    for (int u : vec) for (int v : vec) { if (!u || v <= u) continue; int s = u ^ v; if (s < v) continue;
        vector<char> done(NP, 0); for (int p : vec) { if (done[p]) continue; done[p] = done[p ^ u] = done[p ^ v] = done[p ^ s] = 1; out.push_back({p, u, v}); } }
    return out; }
static int tops[8][6];
static void makeTops() { int n = 0; int perm[6];
    for (int a = 1; a < 6; a++) { if (a == 1) continue; vector<int> rest; for (int x = 1; x < 6; x++) if (x != a) rest.push_back(x);
        for (int j = 1; j < 4; j++) { int b0 = rest[0], b1 = rest[j]; if ((b0 ^ 1) == b1) continue; vector<int> r2; for (int x : rest) if (x != b0 && x != b1) r2.push_back(x); if ((r2[0] ^ 1) == r2[1]) continue;
            perm[0] = 0; perm[a] = 0; perm[b0] = 1; perm[b1] = 1; perm[r2[0]] = 2; perm[r2[1]] = 2; for (int x = 0; x < 6; x++) tops[n][x] = perm[x]; n++; } }
    if (n != 8) { fprintf(stderr, "tops %d\n", n); exit(2); } }
static int spanDim(const vector<int> &g) { int basis[16], nb = 0; for (int x : g) { for (int i = 0; i < nb; i++) x = min(x, x ^ basis[i]); if (x) basis[nb++] = x; } return nb; }
static bool inSpan(vector<int> g, int x) { int d = spanDim(g); g.push_back(x); return spanDim(g) == d; }
// number of consistent pairs of tops for a 6x6 matrix of shared classes
static int consistent(const bool share[6][6]) { int ok = 0;
    for (int t0 = 0; t0 < 8; t0++) for (int t1 = 0; t1 < 8; t1++) { int p6[6]; for (int x = 0; x < 6; x++) p6[x] = x; function<int(int)> fd = [&](int x) { return p6[x] == x ? x : p6[x] = fd(p6[x]); };
        for (int x = 0; x < 6; x++) for (int y = 0; y < 6; y++) if (share[x][y]) p6[fd(tops[t0][x])] = fd(3 + tops[t1][y]);
        bool good = fd(0) != fd(1) && fd(0) != fd(2) && fd(1) != fd(2) && fd(3) != fd(4) && fd(3) != fd(5) && fd(4) != fd(5); if (good) ok++; }
    return ok; }
int main() { makeTops(); auto P0 = planesMod(W0), P1 = planesMod(W1); printf("level %d: labels %d, planes %zu %zu\n", LEVEL, NL, P0.size(), P1.size());
    auto cls = [](const Plane &pl, int w, vector<signed char> &c) { c.assign(NL, -1); for (int a = 1; a < NP; a++) { if (par(a & w)) continue; int au = par(a & pl.u), av = par(a & pl.v); if (!au && !av) continue;
            for (int b = 0; b < 2; b++) c[2 * (a - 1) + b] = 2 * ((au | av << 1) - 1) + (par(a & pl.p) ^ b); } };
    vector<vector<signed char>> C0(P0.size()), C1(P1.size()); for (size_t i = 0; i < P0.size(); i++) cls(P0[i], W0, C0[i]); for (size_t i = 0; i < P1.size(); i++) cls(P1[i], W1, C1[i]);
    // labels of the common hyperplane only (both normals cleared) can be class labels on both sides
    vector<int> common; for (int a = 1; a < NP; a++) if (!par(a & W0) && !par(a & W1)) { common.push_back(2 * (a - 1)); common.push_back(2 * (a - 1) + 1); }
    long cnt[4][2] = {{0}}; long cfg[4] = {0}; map<pair<int, int>, long> hist; long distinctMasks = 0;
    #pragma omp parallel
    { unordered_map<unsigned long long, int> memo; long lc[4][2] = {{0}}, lcfg[4] = {0}; map<pair<int, int>, long> lh;
      #pragma omp for schedule(dynamic, 8)
      for (size_t i = 0; i < P0.size(); i++) {
        for (size_t j = 0; j < P1.size(); j++) { const Plane &a = P0[i], &b = P1[j];
            vector<int> D0 = {W0, a.u, a.v}, D1 = {W1, b.u, b.v}; int type;
            bool w1in0 = inSpan(D0, W1), w0in1 = inSpan(D1, W0);
            if (!w1in0 && !w0in1) { vector<int> B0 = {W0, W1, a.u, a.v}; bool same = inSpan(B0, b.u) && inSpan(B0, b.v) && inSpan(B0, a.p ^ b.p); type = same ? 0 : 3; }
            else if (w1in0 && w0in1) { bool sameD = inSpan(D0, b.u) && inSpan(D0, b.v); if (sameD) type = inSpan(D0, a.p ^ b.p) ? 1 : 3; else { vector<int> S = {W0, W1, a.u, a.v, b.u, b.v}; type = inSpan(S, a.p ^ b.p) ? 2 : 3; } }
            else type = 3;
            unsigned long long mask = 0; const auto &c0 = C0[i]; const auto &c1 = C1[j]; for (int l : common) if (c0[l] >= 0 && c1[l] >= 0) mask |= 1ULL << (6 * c0[l] + c1[l]);
            int ok; auto it = memo.find(mask); if (it != memo.end()) ok = it->second; else { bool share[6][6]; for (int x = 0; x < 6; x++) for (int y = 0; y < 6; y++) share[x][y] = (mask >> (6 * x + y)) & 1; ok = consistent(share); memo[mask] = ok; }
            lcfg[type]++; lc[type][0] += ok ? 1 : 0; lc[type][1] += ok; lh[{type, ok}]++; } }
      #pragma omp critical
      { for (int t = 0; t < 4; t++) { cfg[t] += lcfg[t]; cnt[t][0] += lc[t][0]; cnt[t][1] += lc[t][1]; } for (auto &kv : lh) hist[kv.first] += kv.second; distinctMasks = max(distinctMasks, (long)memo.size()); } }
    const char *nm[4] = {"A (common lift)", "B (common lift)", "T (twisted)", "other"};
    for (int t = 0; t < 4; t++) printf("type %-16s: configurations %10ld, with a consistent pair of tops %10ld, consistent pairs of tops %11ld\n", nm[t], cfg[t], cnt[t][0], cnt[t][1]);
    for (auto &kv : hist) printf("  type %d: %ld configurations with %d consistent pairs of tops\n", kv.first.first, kv.second, kv.first.second);
    printf("distinct matrices of shared classes (largest per thread): %ld\n", distinctMasks);
    bool pass = cnt[3][1] == 0; printf("%s\n", pass ? "CLAIM HOLDS: every consistent pair is of type A, B or T" : "CLAIM FAILS"); return pass ? 0 : 1; }
