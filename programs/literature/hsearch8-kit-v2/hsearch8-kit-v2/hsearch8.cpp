// hsearch: proof search for  max H_d <= tau/13440  over the complete list of (d-1)-dimensional partitions above a floor.
// Written from the mathematics by the literature agent (plan: literature/d5-engine-plan.md).  Compile with -DDIM=5 or -DDIM=4.
//
// Objects.  Directions a = 1..2^d-1, labels (a,b) with index 2(a-1)+b, hyperplanes T_t = {a : a.t = 0}, t = 1..2^d-1.
// The search covers pair-free partitions P of the labels (pair lemma).  N_t = 2^NS * E max (restriction of P to T_t), NS =
// number of labels of a hyperplane.  LIST = all pair-free partitions of the (d-1)-game with N > FLOORN (sorted keys).
//
// Bound at a node (placed hyperplanes, partition B of the placed labels, set "low" of hyperplanes declared N_t <= FLOORN):
//      (m-1) h_d(P) <= sum_t cap_t - Gamma * omega          (h = 13440 H; refined hyperplane average, Gamma0 = 13440/(2 NS))
//   cap_t = value of the member if T_t is complete and its restriction is a member; FLOORN if complete and not a member,
//           if declared low, or if no member extends its placed part; otherwise min(N_root, best member extending it).
//   omega = 2^-K sum over keep patterns z of the K blocks of min_t PHI(|D(z) cap T_t|), D(z) = placed directions with exactly
//           one label kept, PHI(s) = max(min(s,2), ceil(sqrt s))  (non-decreasing lower bound of the oscillation).
// A node is discarded when sum_t cap_t - Gamma*omega <= (m-1)*tau.  Children of a node: for one incomplete hyperplane with
// member extensions, every member extending its placed part (with every matching of its new blocks to existing blocks that
// have no label in it), and "declare it low".  See the plan for the proof of completeness.
// Version 6 (from version 2): the first level is organised by the largest value v of a hyperplane other than the root
// hyperplane, with all hyperplanes clamped at v below such a task (see main); a member is skipped before placement when the
// parent's sum of caps with the member's value in place of the cap is already too small; the roots file may contain roots
// at or below the floor of the member list (-hybrid: the member list has a floor F2 above tau, a hyperplane that is not a
// member has value <= min(F2, N_root); the roots file must then be complete above tau).  Version 2 added: (i) the additive penalty bound (Theorem 1 of structure/pruning-bounds.md; own implementation, the
// penalties are found by rounds of fictitious play and are feasible by construction; option -checkpen re-verifies
// feasibility and the value of the bound from scratch); (ii) at the first level only one member per orbit of the
// kernel subgroup that fixes the root labels and the chosen hyperplane; (iii) exact omega at leaves when Gamma is
// larger than the proven coefficient.
// Version 7 (from version 6 revision 2), all optional: -split (weighted split bound with designs, see below), -phi2 (exact
// minimal-oscillation table in omega and in the split bound), -penchild (a child is discarded before it is evaluated if the
// penalty system of its parent, with the placements of the child for the directions the child places, already gives a
// bound at or below tau).  Without these options the search is that of version 6.
#include <algorithm>
#include <x86intrin.h>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <mutex>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>
typedef unsigned __int128 u128; typedef __int128 i128; typedef uint64_t u64;
#ifndef DIM
#define DIM 5
#endif
static const int M = 1 << DIM, ND = M - 1, NL = 2 * ND, HS = M / 2, NS = 2 * (HS - 1), T0 = M / 2;
static const int PSN = 5;         // number of penalty systems kept per node for the child pre-test

// ---------------- list
static std::vector<u128> KEYS; static std::vector<uint8_t> LEV; static std::vector<u64> LVAL; static u64 FLOORN; static bool LISTREDUCED = false;
static const size_t BS = 64; static std::vector<std::vector<uint8_t>> SP;
static void loadList(const char *fn) {
    FILE *f = fopen(fn, "rb"); char mg[4]; uint32_t ns, nl; u64 n;
    if (f && fread(mg, 1, 4, f) == 4 && !memcmp(mg, "HLSR", 4)) { LISTREDUCED = true; memcpy(mg, "HLST", 4); } else if (f) rewind(f), (void)fread(mg, 1, 4, f);
    if (!f || memcmp(mg, "HLST", 4) || fread(&ns, 4, 1, f) != 1 || fread(&nl, 4, 1, f) != 1 || fread(&n, 8, 1, f) != 1 || fread(&FLOORN, 8, 1, f) != 1) { fprintf(stderr, "list header\n"); exit(1); }
    if ((int)ns != NS) { fprintf(stderr, "list is for NS=%u, program for NS=%d\n", ns, NS); exit(1); }
    LVAL.resize(nl); KEYS.resize(n); LEV.resize(n);
    if (fread(LVAL.data(), 8, nl, f) != nl || fread(KEYS.data(), 16, n, f) != n || fread(LEV.data(), 1, n, f) != n) { fprintf(stderr, "list body\n"); exit(1); }
    fclose(f);
    for (size_t i = 1; i < n; i++) if (!(KEYS[i - 1] < KEYS[i])) { fprintf(stderr, "list not sorted\n"); exit(1); }
    for (auto v : LVAL) if (v <= FLOORN) { fprintf(stderr, "level at or below the floor\n"); exit(1); }
    size_t nb = n / BS; std::vector<uint8_t> b0(nb, 255);
    for (size_t i = 0; i < nb * BS; i++) b0[i / BS] = std::min(b0[i / BS], LEV[i]);
    SP.push_back(b0);
    for (int k = 1; ((size_t)1 << k) <= nb; k++) { std::vector<uint8_t> r(nb - ((size_t)1 << k) + 1); for (size_t i = 0; i < r.size(); i++) r[i] = std::min(SP[k - 1][i], SP[k - 1][i + ((size_t)1 << (k - 1))]); SP.push_back(r); }
}
static inline uint8_t rangeMinLev(size_t lo, size_t hi) {       // smallest level index (= largest value) in [lo,hi), lo < hi
    uint8_t m = 255;
    if (hi - lo <= 2 * BS) { for (size_t i = lo; i < hi; i++) m = std::min(m, LEV[i]); return m; }
    size_t b0 = (lo + BS - 1) / BS, b1 = hi / BS;
    for (size_t i = lo; i < b0 * BS; i++) m = std::min(m, LEV[i]);
    for (size_t i = b1 * BS; i < hi; i++) m = std::min(m, LEV[i]);
    if (b1 > b0) { int k = 63 - __builtin_clzll(b1 - b0); m = std::min(m, std::min(SP[k][b0], SP[k][b1 - ((size_t)1 << k)])); }
    return m;
}
static inline void prefixRange(u128 kp, int p, size_t &lo, size_t &hi) {   // members whose first p labels have key kp
    int sh = 4 * (NS - p); u128 a = kp << sh;
    lo = std::lower_bound(KEYS.begin(), KEYS.end(), a) - KEYS.begin();
    if (sh == 0) hi = (lo < KEYS.size() && KEYS[lo] == a) ? lo + 1 : lo;
    else hi = std::lower_bound(KEYS.begin() + lo, KEYS.end(), (kp + 1) << sh) - KEYS.begin();
}

// ---------------- reduced member lists (format "HLSR", built by mklist3)
// The list then contains only the members whose frame part (the labels of the directions q < HS/2 of the key, i.e. the span
// of the first DIM-2 coordinates) is canonical under the sign group S = { (q,b) -> (q, b + c.(q mod HS/2) + s) }, a subgroup
// of the symmetry group of the hyperplane game under which the full list is closed.  An element of S only exchanges the two
// labels of some directions, so it maps a key prefix to a key prefix of the same length.  To look up a prefix, the element
// g of S that makes its frame part smallest is applied to it: the members of the full list that extend the prefix are the
// images under g^-1 of the members of the reduced list that extend the transformed prefix (g maps one set onto the other,
// and the transformed members have a canonical frame part, so they are in the reduced list).
static bool REDUCED = false; static const int FQ = HS / 2;
struct Xf { uint32_t swap; uint8_t perm[16]; };       // swap: bit q = the labels of direction q are exchanged; perm[local block id after] = local block id before
static inline u128 xfPrefix(u128 kp, int p, Xf &xf) {
    xf.swap = 0; if (!REDUCED) { for (int i = 0; i < 16; i++) xf.perm[i] = i; return kp; }
    uint8_t v[NS]; for (int i = 0; i < p; i++) v[i] = (uint8_t)(kp >> (4 * (p - 1 - i))) & 15;
    const int fl = 2 * (FQ - 1); uint8_t best[NS], w[NS]; int bestCode = 0; memcpy(best, v, fl);
    for (int code = 1; code < 2 * FQ; code++) { int c = code >> 1, s = code & 1; int8_t mp[16]; memset(mp, -1, 16); int k = 0, cmp = 0;
        for (int q = 1; q < FQ && cmp <= 0; q++) { int sw = (__builtin_popcount(c & q) & 1) ^ s;
            for (int b = 0; b < 2; b++) { int g = v[2 * (q - 1) + (b ^ sw)]; if (mp[g] < 0) mp[g] = k++; int pos = 2 * (q - 1) + b; w[pos] = mp[g];
                if (cmp == 0) { if (w[pos] < best[pos]) cmp = -1; else if (w[pos] > best[pos]) { cmp = 1; break; } } } }
        if (cmp < 0) { memcpy(best, w, fl); bestCode = code; } }
    const int c = bestCode >> 1, s = bestCode & 1; int8_t mp[16]; memset(mp, -1, 16); int k = 0; u128 kp2 = 0;
    for (int q = 1; q < HS; q++) { int sw = (__builtin_popcount(c & (q & (FQ - 1))) & 1) ^ s; xf.swap |= (uint32_t)sw << q;
        if (2 * (q - 1) < p) for (int b = 0; b < 2; b++) { int g = v[2 * (q - 1) + (b ^ sw)]; if (mp[g] < 0) { xf.perm[k] = g; mp[g] = k++; } kp2 = (kp2 << 4) | (u128)mp[g]; } }
    for (int i = 0; i < fl; i++) if (((kp2 >> (4 * (p - 1 - i))) & 15) != best[i]) { fprintf(stderr, "reduced list: frame transform\n"); exit(1); }
    return kp2;
}
// a member of the (reduced) list that extends the transformed prefix, written in the original coordinates: nib[i] = local
// block id (ids below nloc are the blocks of the prefix, in the numbering of the untransformed prefix; the others are new)
static inline void xfMember(u128 key, const Xf &xf, int nloc, uint8_t *nib) {
    for (int q = 1; q < HS; q++) { int sw = xf.swap >> q & 1;
        for (int b = 0; b < 2; b++) { int id = (int)(key >> (4 * (NS - 1 - (2 * (q - 1) + (b ^ sw))))) & 15; nib[2 * (q - 1) + b] = id < nloc ? xf.perm[id] : id; } }
}
static inline u128 rgsKey(const uint8_t *nib) { int8_t mp[16]; memset(mp, -1, 16); int k = 0; u128 key = 0; for (int i = 0; i < NS; i++) { if (mp[nib[i]] < 0) mp[nib[i]] = k++; key = (key << 4) | (u128)mp[nib[i]]; } return key; }
static inline bool isMember(u128 key) { Xf xf; u128 k2 = xfPrefix(key, NS, xf); return std::binary_search(KEYS.begin(), KEYS.end(), k2); }
// ---------------- geometry
static uint32_t TM[M];                 // TM[t]: bit a-1 set iff a.t = 0
static int PHI[HS + 1];
static uint8_t COVER[NL][M];
struct Coord { uint8_t psi[HS]; int p; };
static void makeCoord(int t, uint32_t zt, Coord &c) {
    int basis[DIM]; int nb = 0; uint32_t span = 1;
    auto add = [&](int v) { uint32_t s2 = span; for (int u = 0; u < M; u++) if (span >> u & 1) s2 |= 1u << (u ^ v); span = s2; };
    int kq = 0, cpt = 0;
    if (zt) {
        cpt = __builtin_ctz(zt) + 1;
        for (uint32_t z = zt; z; z &= z - 1) { int v = (__builtin_ctz(z) + 1) ^ cpt; if (v && !(span >> v & 1)) { basis[nb++] = v; add(v); } }
        kq = nb;
        if ((1 << kq) != __builtin_popcount(zt)) { fprintf(stderr, "free part of a hyperplane is not a coset\n"); exit(1); }
        for (uint32_t z = zt; z; z &= z - 1) if (!(span >> ((__builtin_ctz(z) + 1) ^ cpt) & 1)) { fprintf(stderr, "coset check\n"); exit(1); }
        add(cpt);
        int acc = cpt;
        for (int a = 1; a <= ND && nb < DIM - 2; a++) if ((TM[t] >> (a - 1) & 1) && !(span >> a & 1)) { basis[nb++] = a; add(a); acc ^= a; }
        if (nb != DIM - 2) { fprintf(stderr, "basis\n"); exit(1); }
        basis[nb++] = acc;
        c.p = 2 * (HS - (1 << kq) - 1);
    } else {
        for (int a = 1; a <= ND && nb < DIM - 1; a++) if ((TM[t] >> (a - 1) & 1) && !(span >> a & 1)) { basis[nb++] = a; add(a); }
        c.p = NS;
    }
    uint32_t seen = 0;
    for (int q = 0; q < HS; q++) { int v = 0; for (int i = 0; i < DIM - 1; i++) if (q >> i & 1) v ^= basis[i]; c.psi[q] = v;
        if (q) { if (!(TM[t] >> (v - 1) & 1) || (seen >> v & 1)) { fprintf(stderr, "psi is not a bijection onto the hyperplane\n"); exit(1); } seen |= 1u << v;
                 bool fr = zt >> (v - 1) & 1; if (fr != (2 * (q - 1) >= c.p)) { fprintf(stderr, "placed labels are not a prefix\n"); exit(1); } } }
}
static const Coord &getCoord(int t, uint32_t zt) {
    static thread_local std::unordered_map<u64, Coord> cache;
    u64 key = ((u64)t << 32) | zt; auto it = cache.find(key);
    if (it != cache.end()) return it->second;
    Coord c; makeCoord(t, zt, c); return cache.emplace(key, c).first->second;
}

// ---------------- parameters and exact tests
static i128 TAUN = 4760, TAUD = 1, GP = 13440, GQ = 2 * NS;       // tau = TAUN/TAUD (units 1/13440), Gamma = GP/GQ
static int KMAXW = 20; static bool NOBOUNDS = false; static i128 LEAFNEARP = 0, LEAFNEARQ = 0;      // NOBOUNDS: test mode, no node is discarded by a bound
// sum_t cap_t - Gamma*omega <= (m-1)*tau   with caps in N units and omega = S/2^K
static inline bool pruned(u64 sumN, u64 S, int K) {
    if (NOBOUNDS) return false;
    i128 A = (i128)NS << NS;
    i128 lhs = (i128)13440 * GQ * TAUD * (i128)sumN * ((i128)1 << K) - GP * TAUD * (i128)S * A;
    i128 rhs = (i128)(M - 1) * TAUN * GQ * A * ((i128)1 << K);
    return lhs <= rhs;
}
// lim, limS, strict: every hyperplane other than the root hyperplane has N <= lim; those in the mask "strict" have N <= limS
struct Node { int8_t blk[NL]; int K; uint32_t freeMask, low; u64 omS; int omK; u64 lim, limS; uint32_t strict; };
static inline u64 limitOf(const Node &nd, int t) { return (nd.strict >> (t - 1) & 1) ? nd.limS : nd.lim; }
static u64 omegaSum(const Node &nd) {       // sum over all 2^K keep patterns of min_t PHI(|D cap T_t|)
    uint32_t beta[NL + 1]; memset(beta, 0, sizeof beta);
    for (int a = 1; a <= ND; a++) if (!(nd.freeMask >> (a - 1) & 1)) { int g0 = nd.blk[2 * (a - 1)], g1 = nd.blk[2 * (a - 1) + 1]; if (g0 != g1) { beta[g0] ^= 1u << (a - 1); beta[g1] ^= 1u << (a - 1); } }
    if (nd.K == 0) return 0;
    u64 S = 0; uint32_t D = 0;
    for (u64 x = 1; x < ((u64)1 << (nd.K - 1)); x++) {
        D ^= beta[__builtin_ctzll(x)]; if (!D) continue;
        int v = 99; for (int t = 1; t <= ND; t++) { int c = PHI[__builtin_popcount(D & TM[t])]; if (c < v) { v = c; if (!v) break; } }
        S += v;
    }
    return 2 * S;                            // a pattern and its complement give the same D
}
static u64 exactTotal(const Node &nd) {      // sum over all 2^K keep patterns of max_x (number of kept labels covering x)
    static thread_local uint8_t bv[NL + 1][M]; memset(bv, 0, (size_t)(nd.K) * M);
    for (int l = 0; l < NL; l++) { uint8_t *b = bv[nd.blk[l]]; for (int x = 0; x < M; x++) b[x] += COVER[l][x]; }
    int8_t cnt[M]; memset(cnt, 0, sizeof cnt); u64 tot = ND; u64 gray = 0;
    for (u64 x = 1; x < ((u64)1 << (nd.K - 1)); x++) {
        int bit = __builtin_ctzll(x); gray ^= (u64)1 << bit; const uint8_t *b = bv[bit];
        if (gray >> bit & 1) for (int i = 0; i < M; i++) cnt[i] += b[i]; else for (int i = 0; i < M; i++) cnt[i] -= b[i];
        int mx = 0, mn = 127; for (int i = 0; i < M; i++) { mx = std::max(mx, (int)cnt[i]); mn = std::min(mn, (int)cnt[i]); }
        tot += mx + ND - mn;                 // the complement pattern has maximum ND - min
    }
    return tot;
}
struct Stats {
    u64 nodes[8] = {0}, prInh[8] = {0}, prOm[8] = {0}, infeasible = 0, spinePruned = 0, leafExact = 0, found = 0, term1 = 0, term1Leaves = 0,
        unhandled = 0, boundViol = 0, omSkipped = 0, children = 0, termSplit = 0, splitChildren = 0,
        penCalls[8] = {0}, penT[8] = {0}, penFP[8] = {0}, penRounds = 0, penChecks = 0, penCheckFail = 0, t1Mismatch = 0, t1Checked = 0, exactOm = 0, penSkipK = 0, memberSkipped = 0, splitCalls[8] = {0}, splitCut[8] = {0}, splitCut1[8] = {0}, splitFull[8] = {0}, tc[6] = {0}, penChild = 0, penChildBy[PSN] = {0}, leafCtr = 0, leafDumped = 0, splitSpine = 0, splitMember = 0, splitChecks = 0, splitCheckFail = 0; int maxK = 0; FILE *out = nullptr, *leafOut = nullptr; i128 uN = 0; int uK = -1;      // largest upper bound among the scored partitions: uN / (UDEN 2^uK)
    void add(const Stats &o) { for (int i = 0; i < 8; i++) { nodes[i] += o.nodes[i]; prInh[i] += o.prInh[i]; prOm[i] += o.prOm[i]; penCalls[i] += o.penCalls[i]; penT[i] += o.penT[i]; penFP[i] += o.penFP[i]; splitCalls[i] += o.splitCalls[i]; splitCut[i] += o.splitCut[i]; splitCut1[i] += o.splitCut1[i]; splitFull[i] += o.splitFull[i]; }
        for (int i = 0; i < 6; i++) tc[i] += o.tc[i]; penChild += o.penChild; leafCtr += o.leafCtr; leafDumped += o.leafDumped;
        if (o.uK >= 0 && (uK < 0 || o.uN * ((i128)1 << uK) > uN * ((i128)1 << o.uK))) { uN = o.uN; uK = o.uK; } for (int i = 0; i < PSN; i++) penChildBy[i] += o.penChildBy[i];
        splitSpine += o.splitSpine; splitMember += o.splitMember; splitChecks += o.splitChecks; splitCheckFail += o.splitCheckFail;
        penRounds += o.penRounds; penChecks += o.penChecks; penCheckFail += o.penCheckFail; t1Mismatch += o.t1Mismatch; t1Checked += o.t1Checked; exactOm += o.exactOm; penSkipK += o.penSkipK; memberSkipped += o.memberSkipped;
        infeasible += o.infeasible; spinePruned += o.spinePruned; leafExact += o.leafExact; found += o.found; term1 += o.term1; term1Leaves += o.term1Leaves;
        unhandled += o.unhandled; boundViol += o.boundViol; omSkipped += o.omSkipped; children += o.children; termSplit += o.termSplit; splitChildren += o.splitChildren; maxK = std::max(maxK, o.maxK); }
};
static bool NOABORT = false; static int SPLITMAX = 4;
// exact sum over all 2^K keep patterns of min_t osc_t(U), osc_t(U) = max_x c^t_U(x) - min_x c^t_U(x), c^t_U(x) = number of
// kept labels with direction in T_t that cover x  (complete partitions only)
static u64 exactOmegaSum(const Node &nd) {
    int K = nd.K; std::vector<int8_t> bvt((size_t)K * ND * M, 0), cnt((size_t)ND * M, 0);
    for (int l = 0; l < NL; l++) { int a = l / 2 + 1, g = nd.blk[l];
        for (int t = 1; t <= ND; t++) if (TM[t] >> (a - 1) & 1) { int8_t *p = &bvt[((size_t)g * ND + (t - 1)) * M]; for (int x = 0; x < M; x++) p[x] += COVER[l][x]; } }
    u64 S = 0, gray = 0;
    for (u64 x = 1; x < ((u64)1 << K); x++) {
        int bit = __builtin_ctzll(x); gray ^= (u64)1 << bit; const int8_t *b = &bvt[(size_t)bit * ND * M];
        if (gray >> bit & 1) for (int i = 0; i < ND * M; i++) cnt[i] += b[i]; else for (int i = 0; i < ND * M; i++) cnt[i] -= b[i];
        int v = 127;
        for (int t = 0; t < ND; t++) { const int8_t *c = &cnt[(size_t)t * M]; int mx = -128, mn = 127; for (int i = 0; i < M; i++) { mx = std::max(mx, (int)c[i]); mn = std::min(mn, (int)c[i]); } v = std::min(v, mx - mn); }
        S += v;
    }
    return S;
}
// exact test of a complete partition; sumN < 0: no bound available (terminal enumeration)
static u64 scoreComplete(const Node &nd, bool haveBound, u64 sumN, Stats &st) {
    st.leafExact++;
    u64 tot = exactTotal(nd); int K = nd.K;
    u64 S = (K <= KMAXW) ? omegaSum(nd) : 0; if (K > KMAXW) st.omSkipped++;
    // found  <=>  13440 H_d - ((Gamma - Gamma0)/(m-1)) omega > tau,  H_d = tot/(NL 2^K), omega = S/2^K
    i128 G = 2 * (i128)NS * GP - 13440 * GQ;
    i128 lhs = (i128)13440 * tot * 2 * NS * GQ * (M - 1) * TAUD - G * (i128)S * NL * TAUD;
    i128 rhs = TAUN * ((i128)1 << K) * NL * 2 * NS * GQ * (M - 1);
    // upper bound U = 13440 H_d - kappa * (size bound of omega) of this partition; the largest one is reported
    { i128 un = (i128)13440 * tot * 2 * NS * GQ * (M - 1) - G * (i128)S * NL; if (st.uK < 0 || un * ((i128)1 << st.uK) > st.uN * ((i128)1 << K)) { st.uN = un; st.uK = K; } }
    if (st.leafOut) {      // -leafnear p q: only the partitions with U > tau - p/q are written, and every 1000th of the others
        bool dump = true;
        if (LEAFNEARQ) { dump = lhs * LEAFNEARQ > rhs * LEAFNEARQ - LEAFNEARP * TAUD * ((i128)1 << K) * NL * 2 * NS * GQ * (M - 1); if (!dump && ++st.leafCtr % 1000 == 0) dump = true; }
        if (dump) { st.leafDumped++; fprintf(st.leafOut, "%llu %d %llu", (unsigned long long)tot, K, (unsigned long long)S); for (int l = 0; l < NL; l++) fprintf(st.leafOut, " %d", nd.blk[l]); fprintf(st.leafOut, "\n"); } }
    if (haveBound) {   // self-check of the refined average with the caps:  tot (m-1) NS 2^NS <= sumN NL 2^K - S NL 2^(NS-1)
        i128 a = (i128)tot * (M - 1) * NS * ((i128)1 << NS), b = (i128)sumN * NL * ((i128)1 << K) - (i128)S * NL * ((i128)1 << (NS - 1));
        if (a > b) st.boundViol++;
    }
    bool fnd = lhs > rhs; u64 Sx = S;
    if (fnd && G != 0) {     // Gamma above the proven coefficient: the leaf test uses the exact omega
        Sx = exactOmegaSum(nd); st.exactOm++;
        if (Sx < S) st.boundViol++;                       // the size bound must not exceed the exact value
        lhs = (i128)13440 * tot * 2 * NS * GQ * (M - 1) * TAUD - G * (i128)Sx * NL * TAUD; fnd = lhs > rhs;
    }
    if (fnd) { st.found++;
        if (st.out) { if (DIM == 4) fprintf(st.out, "%llu %d 0", (unsigned long long)(tot << (NL - K)), K); else fprintf(st.out, "%llu %d", (unsigned long long)tot, K);
            for (int l = 0; l < NL; l++) fprintf(st.out, " %d", nd.blk[l]); fprintf(st.out, "\n"); } }
    return tot;
}

// ---------------- weighted split bound (Theorems S, S' and Proposition 3 of reductions/split-bound.md; own implementation)
// Node whose free directions F form a coset; r = number of independent placed hyperplanes.  A hyperplane T_w is complete
// (no free direction), full (contains F) or generic; generic hyperplanes fall into classes (T_w cap F equal or complementary
// in F), every class covers every free direction the same number of times.  A design S = union of some classes and some full
// hyperplanes; every free direction lies in exactly c hyperplanes of S.  With f_z(a) = z(block of (a,1)) - z(block of (a,0)),
// chi_a(x) = (-1)^(a.x), n_S(a) = #{w in S : a in T_w} and  W_z(x) = sum over placed a of (c - n_S(a)) f_z(a) chi_a(x):
//      c * E max_x fhat_U(x)  <=  sum_{w in S} E max g_w  +  2^-(K+1) * sum_z max_{t != 0} [ D_t(W_z) - 2 [t in S] l_t(z) ],
// D_t(W) = max_x (W(x) - W(x+t)),  l_t(z) = PHI(|D(z) cap T_t|) (a lower bound of the oscillation of T_t for the pattern z),
// 13440 H_d = 3360 + 13440/(2 NL) * E max fhat,  E max g_w = 2 N_w / 2^NS - NS/2 <= 2 cap_w / 2^NS - NS/2.
// The second sum (A_S, an integer) does not depend on the caps: it is computed once per node for all designs, and the bound
// is then evaluated for the caps of the node, for the caps after hyperplanes are declared low, and for the caps with the
// value of a member in place of the cap of its hyperplane (member pre-test).  The node (or member) is discarded when
//      3360 + 13440/(2 NL c) * (sum_{w in S} (2 cap_w/2^NS - NS/2) + A_S/2^(K+1)) - kappa * omega_node <= tau   for some S.
static bool USESPLIT = false; static long CHECKSPLIT = 0; static int SPLITK = 12; static FILE *SPLITDUMP = nullptr; static long SPLITDUMPN = 0; static std::mutex SPLITMTX; static std::atomic<long> SPLITCALLS(0);
struct SplitInfo { int n = 0, k = 0; int c[256], nh[256]; uint32_t hyp[256]; u64 A[256]; };      // A[s] = sum over the 2^(K-1) patterns without the last block (A_S = 2 A[s])
static inline bool mulLE(u128 a, u128 b, u128 c, u128 d) {            // a*b <= c*d with 256-bit products
    auto mul = [](u128 x, u128 y, u128 &hi, u128 &lo) { u64 x0 = (u64)x, x1 = (u64)(x >> 64), y0 = (u64)y, y1 = (u64)(y >> 64);
        u128 p00 = (u128)x0 * y0, p01 = (u128)x0 * y1, p10 = (u128)x1 * y0, p11 = (u128)x1 * y1;
        u128 mid = (p00 >> 64) + (u128)(u64)p01 + (u128)(u64)p10;
        lo = (u128)(u64)p00 | (mid << 64); hi = p11 + (p01 >> 64) + (p10 >> 64) + (mid >> 64); };
    u128 h1, l1, h2, l2; mul(a, b, h1, l1); mul(c, d, h2, l2); return h1 < h2 || (h1 == h2 && l1 <= l2);
}
// is the node discarded by some design, for the caps cap[1..ND] (N units) ?  returns the design + 1, or 0
static int splitTest(const SplitInfo &si, const u64 *cap, const Node &nd, const int *list = nullptr, int nlist = 0) {
    if (NOBOUNDS || si.n == 0) return 0;
    const i128 QQ = 2 * (i128)NS * GQ * (M - 1) * ((i128)1 << nd.omK), GG = 2 * (i128)NS * GP - 13440 * GQ;
    i128 R2 = (TAUN - 3360 * TAUD) * QQ + TAUD * GG * (i128)nd.omS; if (R2 <= 0) return 0;
    u128 L2 = (u128)(TAUD * QQ);
    const int steps = list ? nlist : si.n - 1;
    for (int j = 0; j < steps; j++) { const int s = list ? list[j] : j + 1;
        u128 sumN = 0; for (uint32_t h = si.hyp[s]; h; h &= h - 1) sumN += cap[__builtin_ctz(h) + 1];
        // X / 2^(NS+K+1) = sum_{w in S} (2 cap_w/2^NS - NS/2) + A_S/2^(K+1)
        i128 X = ((i128)sumN << (si.k + 2)) - (((i128)(NS / 2) * si.nh[s]) << (NS + si.k + 1)) + ((i128)si.A[s] << (NS + 1));
        if (X <= 0) return s + 1;
        if (mulLE((u128)13440 * (u128)X, L2, ((u128)(2 * NL * si.c[s])) << (NS + si.k + 1), (u128)R2)) return s + 1;
    }
    return 0;
}
#if DIM == 5 && defined(__AVX512BW__)
#include <immintrin.h>
static __m512i XPERM[M];
#endif
// Preparation: classification of the hyperplanes, the designs, and the per-block vectors.
struct SplitWS { int ne, K; uint32_t elH[8]; int elCov[8]; uint32_t beta[NL + 1]; alignas(64) int16_t Fb[NL + 1][32], Eb[8][NL + 1][32]; };
static bool splitPrep(const Node &nd, SplitInfo &si, SplitWS &ws) {
    const uint32_t F = nd.freeMask; const int K = nd.K; si.n = 0; si.k = K; ws.K = K;
    if (K < 1 || K > SPLITK || !F) return false;
    uint32_t *elH = ws.elH, keyOf[8]; int *elCov = ws.elCov, ne = 0;
    for (int w = 1; w <= ND; w++) { uint32_t m = TM[w] & F; if (!m || m == F) continue; uint32_t key = std::min(m, F ^ m); int e = -1;
        for (int j = 0; j < ne; j++) if (keyOf[j] == key) e = j;
        if (e < 0) { if (ne == 8) return false; e = ne++; keyOf[e] = key; elH[e] = 0; } elH[e] |= 1u << (w - 1); }
    for (int e = 0; e < ne; e++) elCov[e] = __builtin_popcount(elH[e]) / 2;
    for (int w = 1; w <= ND; w++) if ((TM[w] & F) == F) { if (ne == 8) return false; elH[ne] = 1u << (w - 1); elCov[ne] = 1; ne++; }
    if (!ne) return false;
    for (int e = 0; e < ne; e++) for (uint32_t z = F; z; z &= z - 1) { int a = __builtin_ctz(z) + 1;        // covering condition, checked directly
        if (__builtin_popcount(elH[e] & TM[a]) != elCov[e]) { fprintf(stderr, "split bound: covering condition violated\n"); exit(1); } }
    const int nD = 1 << ne; ws.ne = ne;
    for (int q = 1; q < nD; q++) { uint32_t h = 0; int c = 0; for (int e = 0; e < ne; e++) if (q >> e & 1) { h |= elH[e]; c += elCov[e]; }
        si.hyp[q] = h; si.c[q] = c; si.nh[q] = __builtin_popcount(h); si.A[q] = 0; }
    // per block: Fb = sum over its placed labels of s_b chi_a (= 2 COVER - 1), Eb[e] = the same with weight n_e(a) = #{w in element e : a in T_w}
    for (int g = 0; g < K; g++) { memset(ws.Fb[g], 0, sizeof ws.Fb[g]); for (int e = 0; e < ne; e++) memset(ws.Eb[e][g], 0, sizeof ws.Eb[e][g]); ws.beta[g] = 0; }
    for (int l = 0; l < NL; l++) { int g = nd.blk[l]; if (g < 0) continue; int a = l / 2 + 1; ws.beta[g] ^= 1u << (a - 1);
        int ncnt[8]; for (int e = 0; e < ne; e++) ncnt[e] = __builtin_popcount(elH[e] & TM[a]);
        for (int x = 0; x < M; x++) { int v = 2 * COVER[l][x] - 1; ws.Fb[g][x] += v; for (int e = 0; e < ne; e++) ws.Eb[e][g][x] += ncnt[e] * v; } }
    si.n = nD; return true;
}
// Sweep over the keep patterns: A[s] for the designs of the list (nlist > 0) or for all designs (list = nullptr, Gray order).
static void splitSweep(SplitInfo &si, const SplitWS &ws, const int *list, int nlist) {
    const int K = ws.K, ne = ws.ne, nD = 1 << ne;
    if (list) for (int j = 0; j < nlist; j++) si.A[list[j]] = 0; else for (int q = 1; q < nD; q++) si.A[q] = 0;
    alignas(64) int16_t Fz[32], Ez[8][32], Q[8][32], W[32]; memset(Fz, 0, sizeof Fz); memset(Ez, 0, sizeof Ez);
    uint32_t D = 0; u64 gray = 0; const u64 half = (u64)1 << (K - 1);
    for (u64 x = 1; x < half; x++) {
        int bit = __builtin_ctzll(x); gray ^= (u64)1 << bit; D ^= ws.beta[bit];
        if (gray >> bit & 1) { for (int i = 0; i < M; i++) Fz[i] += ws.Fb[bit][i]; for (int e = 0; e < ne; e++) for (int i = 0; i < M; i++) Ez[e][i] += ws.Eb[e][bit][i]; }
        else { for (int i = 0; i < M; i++) Fz[i] -= ws.Fb[bit][i]; for (int e = 0; e < ne; e++) for (int i = 0; i < M; i++) Ez[e][i] -= ws.Eb[e][bit][i]; }
        if (!D) continue;                                   // no half-kept direction: W = 0 and l = 0, the bracket is 0
        int16_t pen[M]; for (int t = 1; t <= ND; t++) pen[t] = 2 * PHI[__builtin_popcount(D & TM[t])];
        for (int e = 0; e < ne; e++) for (int i = 0; i < 32; i++) Q[e][i] = ws.elCov[e] * Fz[i] - Ez[e][i];
        const int steps = list ? nlist : nD - 1; int q = 0;
#if DIM == 5 && defined(__AVX512BW__)
        __m512i Wv = _mm512_setzero_si512(), Qv[8], penv[M]; for (int e = 0; e < ne; e++) Qv[e] = _mm512_load_si512((const void *)Q[e]);
        for (int t = 1; t <= ND; t++) penv[t] = _mm512_set1_epi16(pen[t]);
        const __m512i zero = _mm512_setzero_si512();
        for (int i = 1; i <= steps; i++) {
            if (list) { q = list[i - 1]; Wv = zero; for (int e = 0; e < ne; e++) if (q >> e & 1) Wv = _mm512_add_epi16(Wv, Qv[e]); }
            else { int e = __builtin_ctz(i); q ^= 1 << e; Wv = (q >> e & 1) ? _mm512_add_epi16(Wv, Qv[e]) : _mm512_sub_epi16(Wv, Qv[e]); }
            __m512i acc = _mm512_set1_epi16(-32768); const uint32_t hs = si.hyp[q];
            for (int t = 1; t <= ND; t++) { __m512i d = _mm512_sub_epi16(Wv, _mm512_permutexvar_epi16(XPERM[t], Wv));
                acc = _mm512_max_epi16(acc, _mm512_sub_epi16(d, (hs >> (t - 1) & 1) ? penv[t] : zero)); }
            __m256i m2 = _mm256_max_epi16(_mm512_castsi512_si256(acc), _mm512_extracti64x4_epi64(acc, 1));
            __m128i m1 = _mm_max_epi16(_mm256_castsi256_si128(m2), _mm256_extracti128_si256(m2, 1));
            m1 = _mm_max_epi16(m1, _mm_shuffle_epi32(m1, 0x4E)); m1 = _mm_max_epi16(m1, _mm_shuffle_epi32(m1, 0xB1)); m1 = _mm_max_epi16(m1, _mm_shufflelo_epi16(m1, 0xB1));
            si.A[q] += (u64)(int)(int16_t)_mm_extract_epi16(m1, 0); }
#else
        memset(W, 0, sizeof W);
        for (int i = 1; i <= steps; i++) {
            if (list) { q = list[i - 1]; memset(W, 0, sizeof W); for (int e = 0; e < ne; e++) if (q >> e & 1) for (int j = 0; j < M; j++) W[j] += Q[e][j]; }
            else { int e = __builtin_ctz(i); q ^= 1 << e; if (q >> e & 1) for (int j = 0; j < M; j++) W[j] += Q[e][j]; else for (int j = 0; j < M; j++) W[j] -= Q[e][j]; }
            int best = -32768; const uint32_t hs = si.hyp[q];
            for (int t = 1; t <= ND; t++) { int dt = -32768; for (int j = 0; j < M; j++) dt = std::max(dt, W[j] - W[j ^ t]); if (hs >> (t - 1) & 1) dt -= pen[t]; best = std::max(best, dt); }
            si.A[q] += (u64)best; }
#endif
    }
}
// re-computation of A_S for one design straight from the definition, over all 2^K patterns (test)
static bool verifySplit(const Node &nd, const SplitInfo &si, int s) {
    const int K = nd.K; long long tot = 0;
    for (u64 z = 0; z < ((u64)1 << K); z++) {
        int W[M] = {0}; uint32_t D = 0;
        for (int a = 1; a <= ND; a++) { int l1 = 2 * (a - 1) + 1, l0 = 2 * (a - 1); if (nd.blk[l1] < 0) continue;
            int f = (int)(z >> nd.blk[l1] & 1) - (int)(z >> nd.blk[l0] & 1); if (!f) continue; D |= 1u << (a - 1);
            int coef = si.c[s] - __builtin_popcount(si.hyp[s] & TM[a]);
            for (int x = 0; x < M; x++) W[x] += coef * f * ((__builtin_popcount(a & x) & 1) ? -1 : 1); }
        int best = -1000000;
        for (int t = 1; t <= ND; t++) { int dt = -1000000; for (int x = 0; x < M; x++) dt = std::max(dt, W[x] - W[x ^ t]);
            if (si.hyp[s] >> (t - 1) & 1) dt -= 2 * PHI[__builtin_popcount(D & TM[t])]; best = std::max(best, dt); }
        tot += best;
    }
    for (uint32_t z = nd.freeMask; z; z &= z - 1) if (__builtin_popcount(si.hyp[s] & TM[__builtin_ctz(z) + 1]) != si.c[s]) return false;
    return tot >= 0 && (u64)tot == 2 * si.A[s];
}

// ---------------- additive penalty bound
// Node with K blocks of placed labels and free directions a_1..a_f (both labels unplaced).  For a keep pattern z of the
// blocks: c_z(x) = number of kept placed labels covering x, M_z = max_x c_z(x), gap_z(x) = M_z - c_z(x).  A penalty system
// is p_a(z,s) in [0,1] (s = which label of a is kept alone) with  sum_a p_a(z, s_a(x)) <= gap_z(x)  for all z, x, where
// s_a(x) is the label of a that covers x.  Then for every pair-free completion
//      E max_x c_U(x) <= 2^-K sum_z M_z + (3/4) f - sum_a min_o L_a(o),
// (with Gamma above the proven coefficient the test is  bound - ((Gamma-Gamma0)/(m-1)) omega_node <= tau, see penaltyBound)
// L_a(o) = E[1(a active) p_a(z, s)] for the placement o of the two labels of a (existing blocks i != j, one existing and
// one new block, or two new blocks).  Integer form with p = w/W:  4 W 2^K E max c <= 4 W sum_z M_z + 3 f W 2^K - sum_a min_o L4_a(o).
static const int KPENMAX = 15; static int FPR = 16, KPEN = 15; static bool USEPEN = true, USEPENCHILD = false; static long CHECKPEN = 0;
struct PenWS { std::vector<uint8_t> g, sg, gam, conf; std::vector<uint32_t> w, u, A, B, confZ; u64 calls = 0; };
struct PenOut { i128 num, den; };          // E max c <= num/den for every pair-free completion
// Table of the penalty system of a node for the child pre-test ("restricted placement"): for every completion in which
// the two labels of the free direction fd[i] lie in the blocks p (label b=1) and q (label b=0) of the node (index K = a
// block that is not a block of the node), the term of that direction in the theorem is L[i][p][q]/(4 W 2^K) instead of the
// minimum over all placements.  So for a child that places some of the free directions:
//      4 W 2^K E max c <= baseW - sum_{placed in the child} L[i][p_i][q_i] - sum_{still free} minL[i].
// Several penalty systems of the same node are kept (the cumulative weights after rounds 1, 2, 4, 8, 16 of fictitious play;
// each satisfies (F)); a child is discarded if one of them gives a bound at or below tau.
struct PenTab { bool ok = false; int K = 0, f = 0, ns = 0, fd[HS]; u64 W[PSN]; i128 baseW[PSN]; u64 minL[PSN][HS / 2]; u64 L[PSN][HS / 2][KPENMAX + 1][KPENMAX + 1]; };
static inline bool penPruned(i128 Nb, i128 W, int K, u64 omS, int omK) {     // 13440 Nb/(NL 4 W 2^K) - kappa*omega <= tau
    if (NOBOUNDS) return false;
    const i128 GG = 2 * (i128)NS * GP - 13440 * GQ, QQ = 2 * (i128)NS * GQ * (M - 1) * ((i128)1 << omK), den = (i128)NL * 4 * W * ((i128)1 << K);
    return (i128)13440 * Nb * QQ * TAUD - GG * (i128)omS * den * TAUD <= TAUN * den * QQ;
}
static inline void zetaUp(uint32_t *A, int K) { size_t NZ = (size_t)1 << K;
    for (int b = 0; b < K; b++) { size_t h = (size_t)1 << b; for (size_t z = 0; z < NZ; z += 2 * h) for (size_t y = z; y < z + h; y++) A[y] += A[y + h]; } }
static bool verifyPenalty(const Node &nd, const PenWS &ws, int f, const int *fd, u64 W, i128 Nb) {
    int K = nd.K; size_t NZ = (size_t)1 << K; std::vector<int> bv((size_t)K * M, 0);
    for (int l = 0; l < NL; l++) if (nd.blk[l] >= 0) for (int x = 0; x < M; x++) bv[(size_t)nd.blk[l] * M + x] += COVER[l][x];
    auto wv = [&](size_t z, int i) -> u64 { int s = ws.sg[z * f + i]; return s ? (ws.conf[z] ? ws.w[z * f + i] : W) : 0; };
    u64 sumM = 0;
    for (size_t z = 0; z < NZ; z++) {
        int cnt[M] = {0}; for (int g = 0; g < K; g++) if (z >> g & 1) for (int x = 0; x < M; x++) cnt[x] += bv[(size_t)g * M + x];
        int mx = 0; for (int x = 0; x < M; x++) mx = std::max(mx, cnt[x]); sumM += mx;
        for (int i = 0; i < f; i++) if (wv(z, i) > W) return false;
        for (int x = 0; x < M; x++) { u64 lhs = 0;
            for (int i = 0; i < f; i++) { int s = ws.sg[z * f + i]; if (!s) continue; int par = __builtin_popcount(fd[i] & x) & 1;   // par = 0: x covered by label b=1 (s = 1)
                if ((s == 1 && par == 0) || (s == 2 && par == 1)) lhs += wv(z, i); }
            if (lhs > W * (u64)(mx - cnt[x])) return false; }
    }
    u64 sumMin = 0;
    for (int i = 0; i < f; i++) {
        u64 best = ~(u64)0;
        for (int p = -1; p < K; p++) for (int q = -1; q < K; q++) {      // p: block of label b=1 (-1 = new), q: block of label b=0
            if (p >= 0 && p == q) continue; u64 v = 0;
            for (size_t z = 0; z < NZ; z++) { int s = ws.sg[z * f + i]; if (!s) continue; u64 w = wv(z, i);
                // probability (times 4) that a is active with the label s kept alone, given z
                int k1 = p < 0 ? 1 : ((z >> p & 1) ? 2 : 0), k0 = q < 0 ? 1 : ((z >> q & 1) ? 2 : 0);      // 2 * P(label kept)
                int pr = s == 1 ? k1 * (2 - k0) : k0 * (2 - k1); v += (u64)pr * w; }
            best = std::min(best, v); }
        sumMin += best;
    }
    i128 Nb2 = (i128)W * (4 * (i128)sumM + 3 * (i128)f * (i128)NZ) - (i128)sumMin;
    return Nb2 == Nb;
}
static bool penaltyBound(const Node &nd, Stats &st, int dd, PenOut *po, PenTab *pt = nullptr) {
    int K = nd.K, f = 0, fd[HS]; for (uint32_t z = nd.freeMask; z; z &= z - 1) fd[f++] = __builtin_ctz(z) + 1;
    static thread_local PenWS ws; const size_t NZ = (size_t)1 << K; ws.calls++;
    int nC = 0, cls[M]; uint32_t csig[M];
    for (int x = 0; x < M; x++) { uint32_t s = 0; for (int i = 0; i < f; i++) if (__builtin_popcount(fd[i] & x) & 1) s |= 1u << i;
        int c = -1; for (int j = 0; j < nC; j++) if (csig[j] == s) c = j; if (c < 0) { c = nC; csig[nC++] = s; } cls[x] = c; }
    uint32_t hm[HS][2];                 // hm[i][0]: classes covered by label b=1 of direction i (a.x = 0), hm[i][1]: by label b=0
    for (int i = 0; i < f; i++) { hm[i][0] = hm[i][1] = 0; for (int c = 0; c < nC; c++) hm[i][csig[c] >> i & 1] |= 1u << c; }
    static thread_local uint8_t bv[NL + 1][M]; memset(bv, 0, (size_t)K * M);
    for (int l = 0; l < NL; l++) if (nd.blk[l] >= 0) { uint8_t *b = bv[nd.blk[l]]; for (int x = 0; x < M; x++) b[x] += COVER[l][x]; }
    if (ws.g.size() < NZ * nC) ws.g.resize(NZ * nC); if (ws.sg.size() < NZ * f) { ws.sg.resize(NZ * f); ws.gam.resize(NZ * f); ws.w.resize(NZ * f); ws.u.resize(NZ * f); }
    if (ws.conf.size() < NZ) { ws.conf.resize(NZ); ws.A.resize(NZ); ws.B.resize(NZ); }
    ws.confZ.clear(); uint8_t cnt[M]; memset(cnt, 0, sizeof cnt); u64 sumM = 0; size_t gray = 0;
    for (size_t xx = 0; xx < NZ; xx++) {
        if (xx) { int bit = __builtin_ctzll(xx); gray ^= (size_t)1 << bit; const uint8_t *b = bv[bit];
            if (gray >> bit & 1) for (int i = 0; i < M; i++) cnt[i] += b[i]; else for (int i = 0; i < M; i++) cnt[i] -= b[i]; }
        int mx = 0; uint8_t cm[32]; memset(cm, 0, nC);
        for (int x = 0; x < M; x++) { int c = cnt[x]; if (c > mx) mx = c; if (c > cm[cls[x]]) cm[cls[x]] = c; }
        sumM += mx; uint8_t *g = &ws.g[gray * nC]; uint32_t Z = 0;
        for (int c = 0; c < nC; c++) { g[c] = mx - cm[c]; if (!g[c]) Z |= 1u << c; }
        uint8_t *sg = &ws.sg[gray * f]; uint8_t need[32]; memset(need, 0, nC); bool any = false;
        for (int i = 0; i < f; i++) { int s = (hm[i][0] & Z) == 0 ? 1 : (hm[i][1] & Z) == 0 ? 2 : 0; sg[i] = s;
            if (s) { any = true; int gm = 255; for (uint32_t b = hm[i][s - 1]; b; b &= b - 1) { int c = __builtin_ctz(b); need[c]++; gm = std::min(gm, (int)g[c]); } ws.gam[gray * f + i] = gm; } }
        bool cf = false; if (any) for (int c = 0; c < nC; c++) if (need[c] > g[c]) cf = true;
        ws.conf[gray] = cf; if (cf) ws.confZ.push_back((uint32_t)gray);
    }
    // B = 13440 Nb/(NL 4 W 2^K) bounds 13440 H of every completion; with kappa = (Gamma - Gamma0)/(m-1) and the node's
    // omega (a lower bound of omega of every completion) the node is discarded when  B - kappa*omega <= tau
    const i128 GG = 2 * (i128)NS * GP - 13440 * GQ, QQ = 2 * (i128)NS * GQ * (M - 1) * ((i128)1 << nd.omK);
    auto prunedBy = [&](i128 Nb, i128 W) { i128 den = (i128)NL * 4 * W * (i128)NZ;
        return (i128)13440 * Nb * QQ * TAUD - GG * (i128)nd.omS * den * TAUD <= TAUN * den * QQ; };
    const i128 base = 4 * (i128)sumM + 3 * (i128)f * (i128)NZ;
    if (po) { po->num = base; po->den = 4 * (i128)NZ; }
    if (prunedBy(base, 1)) { st.penT[dd]++; return true; }
    for (uint32_t z : ws.confZ) for (int i = 0; i < f; i++) { ws.w[(size_t)z * f + i] = 0; ws.u[(size_t)z * f + i] = 0; }
    struct Pl { int type, i, j; } ob[HS]; u64 W = 0; int R = ws.confZ.empty() ? 1 : FPR; bool res = false; i128 Nb = 0;
    uint32_t *A = ws.A.data(), *B = ws.B.data();
    for (int r = 1; r <= R; r++) {
        for (uint32_t z : ws.confZ) {
            const uint8_t *sg = &ws.sg[(size_t)z * f], *g = &ws.g[(size_t)z * nC], *gam = &ws.gam[(size_t)z * f]; uint32_t *w = &ws.w[(size_t)z * f], *u = &ws.u[(size_t)z * f];
            int ord[HS], n = 0;
            for (int i = 0; i < f; i++) if (sg[i]) { int j = n++;
                while (j > 0) { int o = ord[j - 1]; bool before = u[i] > u[o] || (u[i] == u[o] && gam[i] < gam[o]); if (!before) break; ord[j] = o; j--; }
                ord[j] = i; }
            uint8_t rho[32]; memcpy(rho, g, nC); uint32_t avail = 0; for (int c = 0; c < nC; c++) if (rho[c]) avail |= 1u << c;
            for (int k = 0; k < n; k++) { int i = ord[k]; uint32_t h = hm[i][sg[i] - 1]; if (h & ~avail) continue; w[i] += r;
                for (uint32_t b = h; b; b &= b - 1) { int c = __builtin_ctz(b); if (--rho[c] == 0) avail &= ~(1u << c); } }
        }
        W += r; u64 sumMin = 0;
        for (int i = 0; i < f; i++) {
            for (size_t z = 0; z < NZ; z++) { int s = ws.sg[z * f + i]; uint32_t wv = s ? (ws.conf[z] ? ws.w[z * f + i] : (uint32_t)W) : 0; A[z] = s == 1 ? wv : 0; B[z] = s == 2 ? wv : 0; }
            zetaUp(A, K); zetaUp(B, K);
            u64 a0 = A[0], b0 = B[0], best = a0 + b0; Pl bp = {3, 0, 0};
            for (int p = 0; p < K; p++) { u64 ap = A[(size_t)1 << p], bq = B[(size_t)1 << p];
                u64 v = 2 * (ap + b0 - bq); if (v < best) { best = v; bp = {1, p, 0}; }          // label b=1 in block p, label b=0 in a new block
                v = 2 * (bq + a0 - ap); if (v < best) { best = v; bp = {2, 0, p}; }              // label b=0 in block p, label b=1 in a new block
                for (int q = 0; q < K; q++) if (q != p) { size_t pq = ((size_t)1 << p) | ((size_t)1 << q);           // label b=1 in block p, label b=0 in block q
                    v = 4 * ((u64)ap - A[pq] + B[(size_t)1 << q] - B[pq]); if (v < best) { best = v; bp = {0, p, q}; } } }
            sumMin += best; ob[i] = bp;
            if (pt && f <= HS / 2 && (r == R || r == 1 || r == 2 || r == 4 || r == 8)) {          // keep the terms of all placements of this direction
                const int sn = pt->ns; pt->minL[sn][i] = best; pt->fd[i] = fd[i];
                for (int p = 0; p <= K; p++) for (int q = 0; q <= K; q++) { u64 v;
                    if (p == K && q == K) v = a0 + b0;
                    else if (q == K) v = 2 * ((u64)A[(size_t)1 << p] + b0 - B[(size_t)1 << p]);
                    else if (p == K) v = 2 * ((u64)B[(size_t)1 << q] + a0 - A[(size_t)1 << q]);
                    else if (p == q) v = 0;
                    else { size_t pq = ((size_t)1 << p) | ((size_t)1 << q); v = 4 * ((u64)A[(size_t)1 << p] - A[pq] + B[(size_t)1 << q] - B[pq]); }
                    pt->L[sn][i][p][q] = v; }
            }
        }
        Nb = base * (i128)W - (i128)sumMin;
        if (po) { po->num = Nb; po->den = 4 * (i128)W * (i128)NZ; }
        if (prunedBy(Nb, W)) { st.penFP[dd]++; st.penRounds += r; res = true; break; }
        if (pt && f <= HS / 2 && (r == R || r == 1 || r == 2 || r == 4 || r == 8)) { pt->W[pt->ns] = W; pt->baseW[pt->ns] = base * (i128)W; pt->ns++; pt->K = K; pt->f = f; }
        if (r == R) { if (pt && pt->ns) pt->ok = true; break; }
        for (uint32_t z : ws.confZ) for (int i = 0; i < f; i++) { int s = ws.sg[(size_t)z * f + i]; if (!s) continue; const Pl &o = ob[i]; int add;
            if (o.type == 3) add = 1;
            else if (o.type == 0) { bool zi = z >> o.i & 1, zj = z >> o.j & 1; add = (s == 1 ? (zi && !zj) : (!zi && zj)) ? 4 : 0; }
            else if (o.type == 1) { bool zi = z >> o.i & 1; add = (s == 1 ? zi : !zi) ? 2 : 0; }
            else { bool zj = z >> o.j & 1; add = (s == 2 ? zj : !zj) ? 2 : 0; }
            ws.u[(size_t)z * f + i] += add * r; }
    }
    if (CHECKPEN > 0 && ws.calls % CHECKPEN == 0) { st.penChecks++; if (!verifyPenalty(nd, ws, f, fd, W, Nb)) st.penCheckFail++;
        if (pt && pt->ok && pt->W[pt->ns - 1] == W) { int i = (int)(ws.calls / CHECKPEN % f); bool good = true;       // the table of one direction, by direct summation over the patterns
            for (int pp = -1; pp < K; pp++) for (int q = -1; q < K; q++) { if (pp >= 0 && pp == q) continue; u64 v = 0;
                for (size_t z = 0; z < NZ; z++) { int sgn = ws.sg[z * f + i]; if (!sgn) continue; u64 w = ws.conf[z] ? ws.w[z * f + i] : W;
                    int k1 = pp < 0 ? 1 : ((z >> pp & 1) ? 2 : 0), k0 = q < 0 ? 1 : ((z >> q & 1) ? 2 : 0); v += (u64)(sgn == 1 ? k1 * (2 - k0) : k0 * (2 - k1)) * w; }
                if (v != pt->L[pt->ns - 1][i][pp < 0 ? K : pp][q < 0 ? K : q] || v < pt->minL[pt->ns - 1][i]) good = false; }
            if (!good) st.penCheckFail++; } }
    return res;
}
// first level: is the member (key, in the coordinates c of hyperplane t at the root) the smallest of its images under the
// kernel elements (a,b) -> (a+u, b+c5) for directions a outside the root hyperplane (identity inside), u.t = 0 ?
static bool kernelCanonical(const Coord &c, int t, u128 key) {
    uint8_t nib[NS]; for (int i = 0; i < NS; i++) nib[i] = (uint8_t)(key >> (4 * (NS - 1 - i))) & 15;
    int posOf[M]; for (int q = 1; q < HS; q++) posOf[c.psi[q]] = q;
    int tl = t & (HS - 1);
    for (int u = 0; u < HS; u++) { if (__builtin_popcount(u & tl) & 1) continue;
        for (int c5 = 0; c5 < 2; c5++) { if (!u && !c5) continue;
            uint8_t im[NS]; memcpy(im, nib, c.p);
            for (int i = c.p; i < NS; i++) { int a = c.psi[i / 2 + 1], b = i & 1; if (a < HS) { fprintf(stderr, "kernel: placed direction among the free ones\n"); exit(1); }
                int q2 = posOf[a ^ u]; if (2 * (q2 - 1) < c.p) { fprintf(stderr, "kernel: image is not free\n"); exit(1); } im[2 * (q2 - 1) + (b ^ c5)] = nib[i]; }
            int mp[16]; memset(mp, -1, sizeof mp); int k = 0; u128 k2 = 0;
            for (int i = 0; i < NS; i++) { if (mp[im[i]] < 0) mp[im[i]] = k++; k2 = (k2 << 4) | (u128)mp[im[i]]; }
            if (k2 < key) return false;
            if (!isMember(k2)) { fprintf(stderr, "kernel image of a member is not a member\n"); exit(1); } } }
    return true;
}
// replay mode: only children consistent with the target partition are followed
static const int8_t *TARGET = nullptr;
static inline bool consistentWithTarget(const Node &nd) {
    int8_t m1[NL + 2], m2[NL + 2]; memset(m1, -1, sizeof m1); memset(m2, -1, sizeof m2);
    for (int l = 0; l < NL; l++) { int g = nd.blk[l]; if (g < 0) continue; int tb = TARGET[l];
        if (m1[g] < 0 && m2[tb] < 0) { m1[g] = tb; m2[tb] = g; } else if (m1[g] != tb || m2[tb] != g) return false; }
    return true;
}
struct Cand { int t; size_t lo, hi; u64 cap; };
// prefix of hyperplane t in its coordinates; returns false if it has more than 16 blocks
static inline bool prefixKey(const Node &nd, const Coord &c, u128 &kp, int8_t *loc, int8_t *l2g, int &nloc) {
    memset(loc, -1, NL + 1); kp = 0; nloc = 0;
    for (int i = 0; i < c.p; i++) { int g = nd.blk[2 * (c.psi[i / 2 + 1] - 1) + (i & 1)];
        if (loc[g] < 0) { if (nloc == 16) return false; l2g[nloc] = g; loc[g] = nloc++; }
        kp = (kp << 4) | (u128)loc[g]; }
    return true;
}
static bool evalCaps(const Node &nd, u64 NR, u64 &sum, Cand *cands, int &nc, u64 *capArr = nullptr) {
    sum = 0; nc = 0; int8_t loc[NL + 1], l2g[16]; int nloc; u128 kp;
    auto put = [&](int t, u64 v) { sum += v; if (capArr) capArr[t] = v; };
    for (int t = 1; t <= ND; t++) {
        if (t == T0) { put(t, NR); continue; }                    // the root hyperplane: complete, value N_root (it need not be a member of the list)
        uint32_t zt = nd.freeMask & TM[t]; bool isLow = nd.low >> (t - 1) & 1;
        u64 lim = limitOf(nd, t), fl = std::min(FLOORN, lim);     // fl: cap of a hyperplane that is not a member
        if (isLow && zt) { put(t, fl); continue; }
        const Coord &c = getCoord(t, zt);
        if (!prefixKey(nd, c, kp, loc, l2g, nloc)) { put(t, fl); continue; }
        Xf xf; size_t lo, hi; prefixRange(xfPrefix(kp, c.p, xf), c.p, lo, hi);
        if (lo == hi) { put(t, fl); continue; }
        if (c.p == NS) { u64 v = LVAL[LEV[lo]]; if (isLow || v > lim) return false; put(t, v); continue; }
        u64 cap = std::min(LVAL[rangeMinLev(lo, hi)], lim); put(t, cap); if (cap > FLOORN) cands[nc++] = {t, lo, hi, cap};
    }
    return true;
}
static void process(Node &nd, u64 NR, int depth, Stats &st);
static void terminalSplit(const Node &nd, u64 NR, int depth, Stats &st);
static void expand(const Node &nd, int t, size_t lo, size_t hi, u64 NR, int depth, Stats &st, u64 curSum, u64 capT, const SplitInfo *si = nullptr, u64 *capArr = nullptr, const PenTab *pt = nullptr) {
    int8_t skipLev[256]; if (si) memset(skipLev, -1, sizeof skipLev);
    const Coord &c = getCoord(t, nd.freeMask & TM[t]);
    int8_t loc[NL + 1], l2g[16]; int nloc; u128 kp;
    if (!prefixKey(nd, c, kp, loc, l2g, nloc)) return;
    Xf xf; const u128 kp2 = xfPrefix(kp, c.p, xf);
    int E[NL], ne = 0; for (int g = 0; g < nd.K; g++) if (loc[g] < 0) E[ne++] = g;
    for (size_t idx = lo; idx < hi; idx++) {
        if (LVAL[LEV[idx]] > limitOf(nd, t)) continue;
        // caps do not increase from a node to its children, and the cap of t becomes the value of the member
        if (curSum && pruned(curSum - capT + LVAL[LEV[idx]], nd.omS, nd.omK)) { st.memberSkipped++; continue; }
        // the same with the split bound of the parent: its caps with the value of the member in place of the cap of t
        if (si) { int li = LEV[idx]; if (skipLev[li] < 0) { u64 old = capArr[t]; capArr[t] = LVAL[li]; skipLev[li] = splitTest(*si, capArr, nd) ? 1 : 0; capArr[t] = old; }
            if (skipLev[li]) { st.splitMember++; continue; } }
        u128 key = KEYS[idx]; uint8_t nib[NS]; int kq = 0;
        if ((key >> (4 * (NS - c.p))) != kp2) { fprintf(stderr, "member does not extend the prefix\n"); exit(1); }
        xfMember(key, xf, nloc, nib); for (int i = 0; i < NS; i++) kq = std::max(kq, nib[i] + 1);
        for (int i = 0; i < c.p; i++) if (nib[i] != ((kp >> (4 * (c.p - 1 - i))) & 15)) { fprintf(stderr, "member does not extend the prefix (original coordinates)\n"); exit(1); }
        int qnew = kq - nloc; int asg[16]; bool used[NL] = {false};
        // all injective partial maps of the new blocks of the member to existing blocks without a label in this hyperplane
        int j = 0; int choice[17]; choice[0] = -1;
        for (;;) {
            if (j == qnew) {
                Node ch = nd; int K2 = nd.K; int mp[16];
                for (int q = 0; q < qnew; q++) mp[q] = asg[q] >= 0 ? asg[q] : K2++;
                for (int i = c.p; i < NS; i++) { int lab = 2 * (c.psi[i / 2 + 1] - 1) + (i & 1); int id = nib[i]; ch.blk[lab] = id < nloc ? l2g[id] : mp[id - nloc]; }
                ch.K = K2; ch.freeMask &= ~TM[t]; st.children++;
                // the new blocks are numbered by first occurrence in label order, so that the child does not depend on the
                // order in which the list presents the member (full or reduced list)
                if (K2 > nd.K) { int8_t ren[NL]; memset(ren, -1, sizeof ren); int kk = nd.K; for (int l = 0; l < NL; l++) { int g = ch.blk[l]; if (g >= nd.K) { if (ren[g] < 0) ren[g] = kk++; ch.blk[l] = ren[g]; } } }
                bool skip = false;
                if (pt && pt->ok) {      // penalty system of the parent with the placements of this child
                    for (int sn = pt->ns - 1; sn >= 0 && !skip; sn--) { i128 Nb = pt->baseW[sn];
                        for (int i = 0; i < pt->f; i++) { int a = pt->fd[i];
                            if (TM[t] >> (a - 1) & 1) { int g1 = ch.blk[2 * (a - 1) + 1], g0 = ch.blk[2 * (a - 1)]; Nb -= pt->L[sn][i][g1 < nd.K ? g1 : nd.K][g0 < nd.K ? g0 : nd.K]; }
                            else Nb -= pt->minL[sn][i]; }
                        if (penPruned(Nb, pt->W[sn], pt->K, nd.omS, nd.omK)) { st.penChild++; st.penChildBy[sn]++; skip = true; } }
                }
                if (!skip && (!TARGET || consistentWithTarget(ch))) process(ch, NR, depth + 1, st);
                j--; if (j < 0) break;
                if (asg[j] >= 0) used[asg[j]] = false;
                continue;
            }
            // next choice for block j: choice[j] = -1 -> fresh, then E[0], E[1], ...
            int cch = choice[j]; bool placed = false;
            while (cch < ne) { if (cch < 0) { asg[j] = -1; placed = true; break; } if (!used[E[cch]]) { asg[j] = E[cch]; used[E[cch]] = true; placed = true; break; } cch++; }
            if (!placed) { j--; if (j < 0) break; if (asg[j] >= 0) used[asg[j]] = false; continue; }
            choice[j] = cch + 1; j++; if (j <= qnew) choice[j] = -1;
        }
    }
}
static void terminalOne(const Node &nd, Stats &st, const PenOut *po) {
    st.term1++; int a = __builtin_ctz(nd.freeMask) + 1; u64 bt = 0; int bk = 0;
    for (int g1 = 0; g1 <= nd.K; g1++) for (int g0 = 0; g0 <= nd.K + (g1 == nd.K ? 1 : 0); g0++) {
        if (g0 == g1) continue;
        Node ch = nd; ch.blk[2 * (a - 1) + 1] = g1; ch.blk[2 * (a - 1)] = g0; ch.K = std::max(nd.K, std::max(g0, g1) + 1); ch.freeMask = 0;
        if (g1 > nd.K || g0 > ch.K - 1) continue;
        if (g0 == nd.K + 1 && g1 != nd.K) continue;
        if (TARGET && !consistentWithTarget(ch)) continue;
        st.term1Leaves++; u64 tot = scoreComplete(ch, false, 0, st);
        if ((u128)tot << bk > (u128)bt << ch.K || !bk) { bt = tot; bk = ch.K; }
    }
    // with one free direction the penalty bound is exact: it must equal the best of the enumerated partitions
    if (po && !TARGET) { st.t1Checked++; if ((i128)bt * po->den != po->num * ((i128)1 << bk)) st.t1Mismatch++; }
}
// Terminal node with 2 or 4 free directions (a coset) and no hyperplane left to branch on: the labels of half of the
// free directions (a sub-coset) are placed in all pair-free ways (existing blocks or new ones, new blocks may be shared);
// each child is again a node of the search (its free directions form a coset).
static void terminalSplit(const Node &nd, u64 NR, int depth, Stats &st) {
    st.termSplit++; int nz = __builtin_popcount(nd.freeMask); int labs[4], nl = 0; uint32_t z = nd.freeMask, half = 0;
    for (int i = 0; i < nz / 2; i++) { int a = __builtin_ctz(z) + 1; z &= z - 1; half |= 1u << (a - 1); labs[nl++] = 2 * (a - 1); labs[nl++] = 2 * (a - 1) + 1; }
    Node ch = nd; ch.freeMask &= ~half; int g[4]; int kc[5]; kc[0] = nd.K; int i = 0; g[0] = -1;
    for (;;) {
        if (i == nl) { for (int j = 0; j < nl; j++) ch.blk[labs[j]] = g[j]; ch.K = kc[nl]; ch.low = nd.low; ch.omS = nd.omS; ch.omK = nd.omK; st.splitChildren++; Node c2 = ch; if (!TARGET || consistentWithTarget(c2)) process(c2, NR, depth, st); i--; }
        g[i]++;
        if ((i & 1) && g[i] == g[i - 1]) g[i]++;                 // pair-free
        if (g[i] > kc[i]) { if (i == 0) break; i--; continue; }
        kc[i + 1] = kc[i] + (g[i] == kc[i] ? 1 : 0); i++; if (i < nl) g[i] = -1;
    }
}
static inline void updateOmega(Node &nd, Stats &st) {
    if (nd.K > KMAXW) { st.omSkipped++; return; }
    u64 S = omegaSum(nd);
    if ((u128)S << nd.omK > (u128)nd.omS << nd.K) { nd.omS = S; nd.omK = nd.K; }
}
static void process(Node &nd, u64 NR, int depth, Stats &st) {
    int dd = std::min(depth, 7); st.nodes[dd]++; st.maxK = std::max(st.maxK, nd.K);
    u64 sum; Cand cands[ND]; int nc; u64 capArr[M];
    u64 c0 = __rdtsc(); bool feas = evalCaps(nd, NR, sum, cands, nc, capArr); st.tc[0] += __rdtsc() - c0;
    if (!feas) { st.infeasible++; return; }
    if (pruned(sum, nd.omS, nd.omK)) { st.prInh[dd]++; return; }
    c0 = __rdtsc(); updateOmega(nd, st); st.tc[1] += __rdtsc() - c0;
    if (pruned(sum, nd.omS, nd.omK)) { st.prOm[dd]++; return; }
    if (!nd.freeMask) { scoreComplete(nd, true, sum, st); return; }
    int nzf = __builtin_popcount(nd.freeMask); PenOut po; bool havePo = false; PenTab pt;
    if (USEPEN && nzf <= HS / 2) {
        if (nd.K > KPEN) st.penSkipK++;
        else { st.penCalls[dd]++; c0 = __rdtsc(); bool pb = penaltyBound(nd, st, dd, &po, USEPENCHILD ? &pt : nullptr); st.tc[2] += __rdtsc() - c0; if (pb) return; havePo = true; }
    }
    if (nzf == 1 && havePo) { terminalOne(nd, st, &po); return; }       // exact bound not below tau: enumerate the placements
    // split bound: first the designs that cut recent nodes (cheap), then, if the node survives, all designs; the complete
    // table A_S is then used for the caps after "declared low" steps and for the member pre-test.
    SplitInfo si; bool haveSplit = false;
    if (USESPLIT && nzf >= 2 && nzf <= HS / 2) {
        static thread_local SplitWS ws; static thread_local int mru[9][6], mruN[9] = {0};
        c0 = __rdtsc();
        if (splitPrep(nd, si, ws)) {
            st.splitCalls[dd]++; long cn = ++SPLITCALLS; int cut = 0; int *ml = mru[ws.ne]; int &mn = mruN[ws.ne];
            bool chk = CHECKSPLIT > 0 && cn % CHECKSPLIT == 0;
            if (mn) { splitSweep(si, ws, ml, mn); cut = splitTest(si, capArr, nd, ml, mn);
                if (chk) { st.splitChecks++; if (!verifySplit(nd, si, ml[0]) || (cut && !verifySplit(nd, si, cut - 1))) st.splitCheckFail++; } }
            st.tc[3] += __rdtsc() - c0; c0 = __rdtsc();
            if (cut) st.splitCut1[dd]++;
            else { splitSweep(si, ws, nullptr, 0); st.tc[4] += __rdtsc() - c0; haveSplit = true; st.splitFull[dd]++; cut = splitTest(si, capArr, nd);
                if (chk) { st.splitChecks++; if (!verifySplit(nd, si, si.n - 1) || !verifySplit(nd, si, cut ? cut - 1 : 1 + (int)(cn / CHECKSPLIT % (si.n - 1)))) st.splitCheckFail++; } }
            if (SPLITDUMP && haveSplit && cn % SPLITDUMPN == 0) { std::lock_guard<std::mutex> lk(SPLITMTX);
                fprintf(SPLITDUMP, "%d %u %llu %d %d", nd.K, nd.freeMask, (unsigned long long)nd.omS, nd.omK, cut); for (int l = 0; l < NL; l++) fprintf(SPLITDUMP, " %d", nd.blk[l]);
                for (int t = 1; t <= ND; t++) fprintf(SPLITDUMP, " %llu", (unsigned long long)capArr[t]); fprintf(SPLITDUMP, " %d", si.n);
                for (int q = 1; q < si.n; q++) fprintf(SPLITDUMP, " %u %d %llu", si.hyp[q], si.c[q], (unsigned long long)si.A[q]); fprintf(SPLITDUMP, "\n"); }
            if (cut) { int d = cut - 1, j = 0; while (j < mn && ml[j] != d) j++;          // move the design to the front of the recent list
                if (j == mn) { if (mn < 6) mn++; j = mn - 1; } for (; j > 0; j--) ml[j] = ml[j - 1]; ml[0] = d;
                st.splitCut[dd]++; return; }
        }
    }
    std::sort(cands, cands + nc, [](const Cand &a, const Cand &b) { return (a.hi - a.lo) != (b.hi - b.lo) ? (a.hi - a.lo) < (b.hi - b.lo) : a.t < b.t; });
    u64 cur = sum;
    for (int i = 0; i < nc; i++) {
        if (i && pruned(cur, nd.omS, nd.omK)) { st.spinePruned++; return; }
        if (i && haveSplit && splitTest(si, capArr, nd)) { st.splitSpine++; return; }
        expand(nd, cands[i].t, cands[i].lo, cands[i].hi, NR, depth, st, cur, cands[i].cap, haveSplit ? &si : nullptr, capArr, pt.ok ? &pt : nullptr);
        cur -= cands[i].cap - FLOORN; nd.low |= 1u << (cands[i].t - 1); capArr[cands[i].t] = FLOORN;
    }
    if (pruned(cur, nd.omS, nd.omK)) { st.spinePruned++; return; }
    if (nc && haveSplit && splitTest(si, capArr, nd)) { st.splitSpine++; return; }
    int nz = __builtin_popcount(nd.freeMask);
    if (nz == 1) { terminalOne(nd, st, nullptr); return; }
    if (nz <= SPLITMAX) { terminalSplit(nd, NR, depth, st); return; }
    st.unhandled++;
    if (!NOABORT) { fprintf(stderr, "UNHANDLED terminal node with %d free directions: the run proves nothing\n", nz); fflush(stdout); quick_exit(3); }
}

struct Task { int t; size_t idx; u64 lim, limS; uint32_t strict; };
static bool ALLOWFLOOR = false, USEKER = true, HYBRID = false, PHI2 = false;
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: hsearch list.bin roots.txt tau [-tauden q] [-gamma p q] [-threads n] [-roots lo hi] [-shard M r] [-maxtasks n] [-found prefix] [-kmaxw K] [-noabort]\n"); return 1; }
    TAUN = atoll(argv[3]); int nth = 4; long rlo = 0, rhi = 1L << 60; u64 SHM = 1, SHR = 0; long maxTasks = -1; std::string foundPrefix, replayFile, leafPrefix; setvbuf(stdout, nullptr, _IOLBF, 0);
    for (int i = 4; i < argc; i++) { std::string a = argv[i];
        if (a == "-tauden") TAUD = atoll(argv[++i]); else if (a == "-gamma") { GP = atoll(argv[++i]); GQ = atoll(argv[++i]); }
        else if (a == "-threads") nth = atoi(argv[++i]); else if (a == "-roots") { rlo = atol(argv[++i]); rhi = atol(argv[++i]); }
        else if (a == "-shard") { SHM = atol(argv[++i]); SHR = atol(argv[++i]); } else if (a == "-maxtasks") maxTasks = atol(argv[++i]);
        else if (a == "-found") foundPrefix = argv[++i]; else if (a == "-leaves") leafPrefix = argv[++i]; else if (a == "-leafnear") { LEAFNEARP = atoll(argv[++i]); LEAFNEARQ = atoll(argv[++i]); if (LEAFNEARP < 0 || LEAFNEARQ < 1) return 1; } else if (a == "-splitmax") SPLITMAX = atoi(argv[++i]); else if (a == "-kmaxw") KMAXW = atoi(argv[++i]); else if (a == "-noabort") NOABORT = true;
        else if (a == "-fpr") FPR = atoi(argv[++i]); else if (a == "-kpen") KPEN = atoi(argv[++i]); else if (a == "-nopen") USEPEN = false; else if (a == "-checkpen") CHECKPEN = atol(argv[++i]);
        else if (a == "-allowfloor") ALLOWFLOOR = true; else if (a == "-nokernel") USEKER = false; else if (a == "-replay") replayFile = argv[++i]; else if (a == "-hybrid") HYBRID = true; else if (a == "-split") USESPLIT = true; else if (a == "-phi2") PHI2 = true; else if (a == "-penchild") USEPENCHILD = true; else if (a == "-checksplit") CHECKSPLIT = atol(argv[++i]); else if (a == "-splitk") SPLITK = atoi(argv[++i]);
        else if (a == "-dumpsplit") { SPLITDUMP = fopen(argv[++i], "w"); SPLITDUMPN = atol(argv[++i]); if (!SPLITDUMP || SPLITDUMPN < 1) return 1; } else if (a == "-nobounds") { NOBOUNDS = true; USEPEN = false; NOABORT = true; }
        else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; } }
    auto t0 = std::chrono::steady_clock::now();
    for (int t = 1; t <= ND; t++) { TM[t] = 0; for (int a = 1; a <= ND; a++) if (!(__builtin_popcount(a & t) & 1)) TM[t] |= 1u << (a - 1); if (__builtin_popcount(TM[t]) != HS - 1) return 1; }
    for (int s = 0; s <= HS; s++) { int r = 0; while (r * r < s) r++; PHI[s] = std::max(std::min(s, 2), r); }
    // -phi2: the non-decreasing minorant of the exact minimal oscillation of s half-kept directions of a hyperplane
    // (exhaustive computation over all 3^(HS-1) sign patterns, mosc_table.py): 0 1 2 2 2 3 4 4 [4 4 4 4 4 4 4 4]
    if (PHI2) for (int s = 0; s <= HS; s++) { static const int tab[8] = {0, 1, 2, 2, 2, 3, 4, 4}; int v = s < 8 ? tab[s] : 4; if (v < PHI[s]) { fprintf(stderr, "phi table\n"); return 1; } PHI[s] = v; }
    for (int l = 0; l < NL; l++) for (int x = 0; x < M; x++) COVER[l][x] = (__builtin_popcount((l / 2 + 1) & x) & 1) ^ (l & 1);
    if (2 * (i128)NS * GP < 13440 * GQ) { fprintf(stderr, "Gamma below the proven coefficient 13440/(2 NS)\n"); return 1; }
#if DIM == 5 && defined(__AVX512BW__)
    for (int t = 0; t < M; t++) { alignas(64) int16_t ix[32]; for (int x = 0; x < 32; x++) ix[x] = x ^ t; XPERM[t] = _mm512_load_si512((const void *)ix); }
#endif
    if (SPLITK > 14) { fprintf(stderr, "-splitk at most 14\n"); return 1; }
    if (KPEN > KPENMAX) { fprintf(stderr, "-kpen at most %d\n", KPENMAX); return 1; }
    loadList(argv[1]); REDUCED = LISTREDUCED;
    printf("hsearch8 d=%d (version 7 with support for reduced member lists; revision 2): %d labels, %d hyperplanes with %d labels each; list: %zu members, %zu levels, floor N = %llu\n", DIM, NL, ND, NS, KEYS.size(), LVAL.size(), (unsigned long long)FLOORN);
    printf("tau = %lld/%lld (units 1/13440), Gamma = %lld/%lld (proven coefficient 13440/%d), PHI =", (long long)TAUN, (long long)TAUD, (long long)GP, (long long)GQ, 2 * NS);
    for (int s = 0; s < HS; s++) printf(" %d", PHI[s]); printf("; omega recomputed for K <= %d; shard %llu of %llu\n", KMAXW, (unsigned long long)SHR, (unsigned long long)SHM);
    printf("penalty bound: %s, rounds %d, K <= %d, re-verified every %ld calls; kernel reduction at the first level: %s\n", USEPEN ? "on" : "off", FPR, KPEN, CHECKPEN, USEKER ? "on" : "off");
    printf("member list: %s\n", REDUCED ? "REDUCED (only members with a sign-canonical frame part are stored; prefixes are transformed before the lookup)" : "full");
    printf("split bound: %s, K <= %d, re-verified every %ld calls; child pre-test with the penalty system of the parent: %s\n", USESPLIT ? "on" : "off", SPLITK, CHECKSPLIT, USEPENCHILD ? "on" : "off");
    if (NOBOUNDS) printf("ALL BOUNDS ARE SWITCHED OFF: this run is a test of the branching and of the leaf rule and proves nothing\n");
    if ((i128)13440 * FLOORN * TAUD > TAUN * ((i128)NS << NS)) {
        if (HYBRID) printf("the floor of the member list is above tau: the roots file must contain every pair-free orbit of the (d-1)-game with value above tau (option -hybrid)\n");
        else { if (!ALLOWFLOOR) { fprintf(stderr, "floor of the list is above tau (use -hybrid with a complete roots file)\n"); return 1; }
            printf("FLOOR OF THE LIST IS ABOVE TAU: this run is a test and proves nothing (partitions whose hyperplanes are all at or below the floor are not covered)\n"); } }
    // replay mode: targets and their kernel images, grouped by the restriction to the root hyperplane
    struct Img { int target; int8_t blk[NL]; }; std::vector<Img> imgs; std::unordered_map<std::string, std::vector<int>> byRoot; std::vector<int> imgFound; int nTargets = 0; u64 replayRuns = 0;
    if (!replayFile.empty()) {
        FILE *tf = fopen(replayFile.c_str(), "r"); if (!tf) { fprintf(stderr, "cannot open %s\n", replayFile.c_str()); return 1; }
        int v[NL]; 
        for (;;) { bool ok = true; for (int i = 0; i < NL; i++) if (fscanf(tf, "%d", &v[i]) != 1) { ok = false; break; } if (!ok) break;
            for (int u = 0; u < HS; u++) for (int c5 = 0; c5 < 2; c5++) { int im[NL];
                for (int l = 0; l < NL; l++) { int a = l / 2 + 1, b = l & 1; if (a < HS) im[l] = v[l]; else im[2 * ((a ^ u) - 1) + (b ^ c5)] = v[l]; }
                Img g; g.target = nTargets; int mp[64]; memset(mp, -1, sizeof mp); int k = 0; std::string key;
                for (int l = 0; l < NL; l++) { if (mp[im[l]] < 0) mp[im[l]] = k++; g.blk[l] = mp[im[l]]; if (l < NS) key.push_back((char)('a' + g.blk[l])); }
                byRoot[key].push_back((int)imgs.size()); imgs.push_back(g); }
            nTargets++; }
        fclose(tf); imgFound.assign(nTargets, 0);
        printf("REPLAY MODE: %d targets, %zu kernel images, %zu distinct restrictions to the root hyperplane; this run is a test and proves nothing\n", nTargets, imgs.size(), byRoot.size());
    }
    // roots
    FILE *rf = fopen(argv[2], "r"); if (!rf) return 1; unsigned long long N, sz; Stats tot; u64 allMembers = 0; long rootsBelowFloor = 0; long ridx = 0, used = 0, rootPruned = 0, incomplete = 0; u64 gtask = 0, tasksRun = 0;
    std::vector<Stats> ths(nth); std::mutex mtx;
    if (!foundPrefix.empty()) for (int i = 0; i < nth; i++) ths[i].out = fopen((foundPrefix + "." + std::to_string(i)).c_str(), "w");
    // -leaves: every complete partition that is scored exactly is written out (total, K, size bound of omega times 2^K, blocks) for an independent evaluation
    if (!leafPrefix.empty()) { for (int i = 0; i < nth; i++) if (!(ths[i].leafOut = fopen((leafPrefix + "." + std::to_string(i)).c_str(), "w"))) { fprintf(stderr, "cannot write %s\n", leafPrefix.c_str()); return 1; }
        if (LEAFNEARQ) printf("complete partitions scored exactly are written to %s.<thread> if their upper bound (exact h minus kappa times the size bound of omega) is above tau - %lld/%lld; of the others every 1000th of each thread\n", leafPrefix.c_str(), (long long)LEAFNEARP, (long long)LEAFNEARQ);
        else printf("complete partitions scored exactly are written to %s.<thread>\n", leafPrefix.c_str()); }
    while (fscanf(rf, "%llu %llu", &N, &sz) == 2) {
        int rg[NS]; for (int i = 0; i < NS; i++) if (fscanf(rf, "%d", &rg[i]) != 1) return 1;
        bool pf = true; for (int a = 0; a < HS - 1; a++) if (rg[2 * a] == rg[2 * a + 1]) pf = false;
        if (!pf || (i128)13440 * N * TAUD <= TAUN * ((i128)NS << NS)) continue;      // only pair-free roots with value > tau (they need not be above the floor of the member list)
        long my = ridx++; if (my < rlo || my >= rhi) continue;
        used++;
        Node root; memset(root.blk, -1, sizeof root.blk); int mp[64]; memset(mp, -1, sizeof mp); int k = 0;
        for (int i = 0; i < NS; i++) { if (mp[rg[i]] < 0) mp[rg[i]] = k++; root.blk[i] = mp[rg[i]]; }
        root.K = k; root.low = 0; root.freeMask = 0; for (int a = HS; a <= ND; a++) root.freeMask |= 1u << (a - 1);
        root.lim = root.limS = N; root.strict = 0;
        root.omS = 0; root.omK = 0; { Stats dummy; updateOmega(root, dummy); }
        u64 sum; Cand cands[ND]; int nc;
        if (!evalCaps(root, N, sum, cands, nc)) { fprintf(stderr, "root %ld infeasible\n", my); return 1; }
        if (N > FLOORN) { const Coord &c = getCoord(T0, 0); int8_t loc[NL + 1], l2g[16]; int nloc; u128 kp; size_t lo, hi;
          if (!prefixKey(root, c, kp, loc, l2g, nloc)) return 1; { Xf xf; prefixRange(xfPrefix(kp, NS, xf), NS, lo, hi); }
          if (lo == hi || LVAL[LEV[lo]] != N) { fprintf(stderr, "root %ld is above the floor but is not a member with the stated value\n", my); return 1; } }
        else rootsBelowFloor++;
        // First level.  Let v be the largest value of a hyperplane other than the root hyperplane (if it is above the floor,
        // it is a level v <= N of the list).  Tasks for the level v: for each frame of the root, in a fixed order, the members of
        // value exactly v on one of its two hyperplanes (smallest kernel image only), with all other hyperplanes clamped at v
        // and the hyperplanes of the earlier frames strictly below v.  Levels are processed from N downwards until the bound
        // with all hyperplanes clamped at v discards the root; the lower levels are then discarded as well.
        std::vector<Task> tasks; bool dead = false;
        {
            std::vector<Cand> reps; for (int i = 0; i < nc; i++) if (cands[i].t < T0) reps.push_back(cands[i]);
            for (auto &r : reps) { bool ok = false; for (int i = 0; i < nc; i++) if (cands[i].t == (r.t ^ T0)) ok = (cands[i].hi - cands[i].lo == r.hi - r.lo && cands[i].cap == r.cap);
                if (!ok) { fprintf(stderr, "partner hyperplanes differ at root %ld\n", my); return 1; } }
            if ((int)reps.size() * 2 != nc) { fprintf(stderr, "root candidates are not in partner pairs\n"); return 1; }
            std::sort(reps.begin(), reps.end(), [](const Cand &a, const Cand &b) { return (a.hi - a.lo) != (b.hi - b.lo) ? (a.hi - a.lo) < (b.hi - b.lo) : a.t < b.t; });
            u64 base = sum; for (int i = 0; i < nc; i++) base -= cands[i].cap;
            bool closed = false, first = true;
            for (size_t li = 0; li < LVAL.size() && !closed; li++) {
                u64 v = LVAL[li], vlow = li + 1 < LVAL.size() ? LVAL[li + 1] : FLOORN; if (v > N) continue;
                u64 s = base; for (int i = 0; i < nc; i++) s += std::min(cands[i].cap, v);
                if (pruned(s, root.omS, root.omK)) { closed = true; if (first) dead = true; break; }
                first = false; uint32_t strict = 0;
                for (auto &r : reps) {
                    if (!pruned(s, root.omS, root.omK)) {
                        const Coord &rc = getCoord(r.t, root.freeMask & TM[r.t]);
                        int8_t rloc[NL + 1], rl2g[16]; int rnloc; u128 rkp; Xf rxf; if (!prefixKey(root, rc, rkp, rloc, rl2g, rnloc)) return 1; xfPrefix(rkp, rc.p, rxf);
                        for (size_t idx = r.lo; idx < r.hi; idx++) if (LVAL[LEV[idx]] == v) { allMembers++; uint8_t onib[NS]; xfMember(KEYS[idx], rxf, rnloc, onib);
                            if (!USEKER || kernelCanonical(rc, r.t, rgsKey(onib))) tasks.push_back({r.t, idx, v, vlow, strict}); }
                    }
                    s -= 2 * (std::min(r.cap, v) - std::min(r.cap, vlow)); strict |= (1u << (r.t - 1)) | (1u << ((r.t ^ T0) - 1));
                }
            }
            // remaining case: no hyperplane other than the root hyperplane is a member
            if (!closed) { if (pruned(base + (u64)nc * FLOORN, root.omS, root.omK)) { if (first) dead = true; }
                else { if (!NOBOUNDS) fprintf(stderr, "UNHANDLED: root %ld is not closed by the bound when no other hyperplane is a member\n", my); if (!NOABORT) return 3; tot.unhandled++; } }
            if (dead) rootPruned++;
        }
        if (!replayFile.empty()) {
            std::string key; for (int i = 0; i < NS; i++) key.push_back((char)('a' + root.blk[i]));
            auto it = byRoot.find(key); size_t ni = 0, nf = 0;
            if (it != byRoot.end()) for (int ii : it->second) { TARGET = imgs[ii].blk; Stats st; ni++; replayRuns++;
                for (const Task &tk : tasks) { Node nd = root; nd.low = 0; nd.lim = tk.lim; nd.limS = tk.limS; nd.strict = tk.strict; expand(nd, tk.t, tk.idx, tk.idx + 1, N, 0, st, 0, 0); }
                if (st.found) { imgFound[imgs[ii].target]++; nf++; } tot.add(st); }
            TARGET = nullptr; if (it != byRoot.end()) byRoot.erase(it);
            printf("root %ld: N=%llu tasks %zu; kernel images of targets with this root: %zu, found %zu\n", my, N, tasks.size(), ni, nf);
            continue;
        }
        // run the tasks of this root
        std::vector<size_t> sel; for (size_t i = 0; i < tasks.size(); i++) { if ((gtask + i) % SHM == SHR) sel.push_back(i); } gtask += tasks.size();
        if (maxTasks >= 0 && (long)sel.size() > maxTasks) { sel.resize(maxTasks); incomplete++; }
        std::atomic<size_t> next(0); Stats before = tot; for (auto &s : ths) before.add(s);
        auto worker = [&](int id) { for (;;) { size_t i = next.fetch_add(1); if (i >= sel.size()) return; const Task &tk = tasks[sel[i]];
            Node nd = root; nd.low = 0; nd.lim = tk.lim; nd.limS = tk.limS; nd.strict = tk.strict; expand(nd, tk.t, tk.idx, tk.idx + 1, N, 0, ths[id], 0, 0); } };
        std::vector<std::thread> th; for (int i = 0; i < nth; i++) th.emplace_back(worker, i); for (auto &t : th) t.join();
        tasksRun += sel.size();
        Stats now = tot; for (auto &s : ths) now.add(s);
        printf("root %ld: N=%llu K=%d omega=%.4f %s tasks %zu (run %zu) | nodes d1..d4+: %llu %llu %llu %llu | scored exactly %llu, found %llu | %.1f s\n", my, N, root.K,
               (double)root.omS / (double)((u64)1 << root.omK), dead ? "CLOSED AT ROOT" : "", tasks.size(), sel.size(),
               (unsigned long long)(now.nodes[1] - before.nodes[1]), (unsigned long long)(now.nodes[2] - before.nodes[2]), (unsigned long long)(now.nodes[3] - before.nodes[3]),
               (unsigned long long)(now.nodes[4] + now.nodes[5] + now.nodes[6] + now.nodes[7] - before.nodes[4] - before.nodes[5] - before.nodes[6] - before.nodes[7]),
               (unsigned long long)(now.leafExact - before.leafExact), (unsigned long long)(now.found - before.found), std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count());
        fflush(stdout);
    }
    fclose(rf);
    for (auto &s : ths) { tot.add(s); if (s.out) fclose(s.out); if (s.leafOut) fclose(s.leafOut); }
    if (!replayFile.empty()) { int ok = 0, bad = 0; size_t noRoot = 0; for (auto &kv : byRoot) noRoot += kv.second.size();
        for (int i = 0; i < nTargets; i++) { if (imgFound[i]) ok++; else { bad++; printf("TARGET %d: none of its kernel images was found\n", i); } }
        printf("REPLAY RESULT: %d targets, found (at least one kernel image reached and reported) %d, NOT FOUND %d; kernel images replayed %llu; kernel images whose root is not in the processed root range %zu\n", nTargets, ok, bad, (unsigned long long)replayRuns, noRoot); }
    printf("roots with value > tau: %ld; in range: %ld; closed at the root: %ld; first-level members before kernel reduction: %llu; first-level tasks: %llu (run: %llu)%s\n", ridx, used, rootPruned, (unsigned long long)allMembers, (unsigned long long)gtask, (unsigned long long)tasksRun, incomplete ? "  SAMPLED RUN, NOT COMPLETE" : "");
    printf("penalty bound calls by depth (1..7+):"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.penCalls[i]); printf("\n");
    printf("discarded by the direct bound (no penalties):"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.penT[i]); printf("\n");
    printf("discarded by the penalty bound:"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.penFP[i]); printf("\n");
    printf("penalty bound skipped (K too large) %llu; rounds used in successful calls %llu; re-verified from scratch %llu, failures (must be 0) %llu; one-free-direction nodes where the bound was compared with the enumeration %llu, mismatches (must be 0) %llu; leaves with exact omega %llu\n",
           (unsigned long long)tot.penSkipK, (unsigned long long)tot.penRounds, (unsigned long long)tot.penChecks, (unsigned long long)tot.penCheckFail, (unsigned long long)tot.t1Checked, (unsigned long long)tot.t1Mismatch, (unsigned long long)tot.exactOm);
    printf("nodes by number of placed hyperplanes beyond the root (1..7+):"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.nodes[i]); printf("\n");
    printf("discarded by the bound with inherited omega:"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.prInh[i]); printf("\n");
    printf("discarded by the bound after recomputing omega:"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.prOm[i]); printf("\n");
    printf("infeasible nodes %llu, spines closed by the bound %llu, children %llu, largest K %d, omega not recomputed (K too large) %llu\n", (unsigned long long)tot.infeasible, (unsigned long long)tot.spinePruned, (unsigned long long)tot.children, tot.maxK, (unsigned long long)tot.omSkipped);
    printf("terminal nodes split by label enumeration %llu (children %llu); ", (unsigned long long)tot.termSplit, (unsigned long long)tot.splitChildren);
    printf("terminal nodes with one free direction %llu (partitions scored there %llu); partitions scored exactly %llu; bound violations at scored partitions (must be 0) %llu; unhandled terminals (must be 0) %llu\n",
           (unsigned long long)tot.term1, (unsigned long long)tot.term1Leaves, (unsigned long long)tot.leafExact, (unsigned long long)tot.boundViol, (unsigned long long)tot.unhandled);
    printf("members skipped before placement by the bound of the parent: %llu; roots at or below the floor of the member list: %ld\n", (unsigned long long)tot.memberSkipped, rootsBelowFloor);
    printf("split bound calls by depth (1..7+):"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.splitCalls[i]); printf("\n");
    printf("discarded by the split bound:"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.splitCut[i]); printf("\n");
    printf("of these, by a design that cut a recent node:"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.splitCut1[i]); printf("\n");
    printf("split bound evaluated for all designs:"); for (int i = 1; i < 8; i++) printf(" %llu", (unsigned long long)tot.splitFull[i]); printf("\n");
    printf("spines closed by the split bound %llu; members skipped before placement by the split bound of the parent %llu; split bound re-verified from the definition %llu, split failures (must be 0) %llu\n",
           (unsigned long long)tot.splitSpine, (unsigned long long)tot.splitMember, (unsigned long long)tot.splitChecks, (unsigned long long)tot.splitCheckFail);
    printf("children discarded before evaluation by the penalty system of the parent: %llu\n", (unsigned long long)tot.penChild);
    printf("  by the system number (tried from the last one):"); for (int i = 0; i < PSN; i++) printf(" %llu", (unsigned long long)tot.penChildBy[i]); printf("\n");
    printf("profile (10^9 cycles, all threads): caps %.1f, omega %.1f, penalty %.1f, split recent designs %.1f, split all designs %.1f\n", tot.tc[0] / 1e9, tot.tc[1] / 1e9, tot.tc[2] / 1e9, tot.tc[3] / 1e9, tot.tc[4] / 1e9);
    if (SPLITDUMP) fclose(SPLITDUMP);
    if (tot.uK >= 0) { const i128 ud = (i128)NL * 2 * NS * GQ * (M - 1);
        printf("largest upper bound (exact h minus kappa times the size bound of omega) among the complete partitions scored: %lld/(%lld*2^%d) = %.6f; complete partitions written: %llu\n",
               (long long)tot.uN, (long long)ud, tot.uK, (double)tot.uN / ((double)ud * (double)((u64)1 << tot.uK)), (unsigned long long)tot.leafDumped); }
    printf("FOUND (partitions with value above the threshold): %llu\n", (unsigned long long)tot.found);
    printf("elapsed %.1f s\n", std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count());
    return 0;
}
