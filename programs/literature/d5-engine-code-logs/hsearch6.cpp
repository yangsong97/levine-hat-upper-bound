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
#include <algorithm>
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

// ---------------- list
static std::vector<u128> KEYS; static std::vector<uint8_t> LEV; static std::vector<u64> LVAL; static u64 FLOORN;
static const size_t BS = 64; static std::vector<std::vector<uint8_t>> SP;
static void loadList(const char *fn) {
    FILE *f = fopen(fn, "rb"); char mg[4]; uint32_t ns, nl; u64 n;
    if (!f || fread(mg, 1, 4, f) != 4 || memcmp(mg, "HLST", 4) || fread(&ns, 4, 1, f) != 1 || fread(&nl, 4, 1, f) != 1 || fread(&n, 8, 1, f) != 1 || fread(&FLOORN, 8, 1, f) != 1) { fprintf(stderr, "list header\n"); exit(1); }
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
static int KMAXW = 20; static bool NOBOUNDS = false;      // NOBOUNDS: test mode, no node is discarded by a bound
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
        penCalls[8] = {0}, penT[8] = {0}, penFP[8] = {0}, penRounds = 0, penChecks = 0, penCheckFail = 0, t1Mismatch = 0, t1Checked = 0, exactOm = 0, penSkipK = 0, memberSkipped = 0; int maxK = 0; FILE *out = nullptr, *leafOut = nullptr;
    void add(const Stats &o) { for (int i = 0; i < 8; i++) { nodes[i] += o.nodes[i]; prInh[i] += o.prInh[i]; prOm[i] += o.prOm[i]; penCalls[i] += o.penCalls[i]; penT[i] += o.penT[i]; penFP[i] += o.penFP[i]; }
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
    if (st.leafOut) { fprintf(st.leafOut, "%llu %d %llu", (unsigned long long)tot, K, (unsigned long long)S); for (int l = 0; l < NL; l++) fprintf(st.leafOut, " %d", nd.blk[l]); fprintf(st.leafOut, "\n"); }
    // found  <=>  13440 H_d - ((Gamma - Gamma0)/(m-1)) omega > tau,  H_d = tot/(NL 2^K), omega = S/2^K
    i128 G = 2 * (i128)NS * GP - 13440 * GQ;
    i128 lhs = (i128)13440 * tot * 2 * NS * GQ * (M - 1) * TAUD - G * (i128)S * NL * TAUD;
    i128 rhs = TAUN * ((i128)1 << K) * NL * 2 * NS * GQ * (M - 1);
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

// ---------------- additive penalty bound
// Node with K blocks of placed labels and free directions a_1..a_f (both labels unplaced).  For a keep pattern z of the
// blocks: c_z(x) = number of kept placed labels covering x, M_z = max_x c_z(x), gap_z(x) = M_z - c_z(x).  A penalty system
// is p_a(z,s) in [0,1] (s = which label of a is kept alone) with  sum_a p_a(z, s_a(x)) <= gap_z(x)  for all z, x, where
// s_a(x) is the label of a that covers x.  Then for every pair-free completion
//      E max_x c_U(x) <= 2^-K sum_z M_z + (3/4) f - sum_a min_o L_a(o),
// (with Gamma above the proven coefficient the test is  bound - ((Gamma-Gamma0)/(m-1)) omega_node <= tau, see penaltyBound)
// L_a(o) = E[1(a active) p_a(z, s)] for the placement o of the two labels of a (existing blocks i != j, one existing and
// one new block, or two new blocks).  Integer form with p = w/W:  4 W 2^K E max c <= 4 W sum_z M_z + 3 f W 2^K - sum_a min_o L4_a(o).
static int FPR = 16, KPEN = 15; static bool USEPEN = true; static long CHECKPEN = 0;
struct PenWS { std::vector<uint8_t> g, sg, gam, conf; std::vector<uint32_t> w, u, A, B, confZ; u64 calls = 0; };
struct PenOut { i128 num, den; };          // E max c <= num/den for every pair-free completion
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
static bool penaltyBound(const Node &nd, Stats &st, int dd, PenOut *po) {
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
        }
        Nb = base * (i128)W - (i128)sumMin;
        if (po) { po->num = Nb; po->den = 4 * (i128)W * (i128)NZ; }
        if (prunedBy(Nb, W)) { st.penFP[dd]++; st.penRounds += r; res = true; break; }
        if (r == R) break;
        for (uint32_t z : ws.confZ) for (int i = 0; i < f; i++) { int s = ws.sg[(size_t)z * f + i]; if (!s) continue; const Pl &o = ob[i]; int add;
            if (o.type == 3) add = 1;
            else if (o.type == 0) { bool zi = z >> o.i & 1, zj = z >> o.j & 1; add = (s == 1 ? (zi && !zj) : (!zi && zj)) ? 4 : 0; }
            else if (o.type == 1) { bool zi = z >> o.i & 1; add = (s == 1 ? zi : !zi) ? 2 : 0; }
            else { bool zj = z >> o.j & 1; add = (s == 2 ? zj : !zj) ? 2 : 0; }
            ws.u[(size_t)z * f + i] += add * r; }
    }
    if (CHECKPEN > 0 && ws.calls % CHECKPEN == 0) { st.penChecks++; if (!verifyPenalty(nd, ws, f, fd, W, Nb)) st.penCheckFail++; }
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
            if (!std::binary_search(KEYS.begin(), KEYS.end(), k2)) { fprintf(stderr, "kernel image of a member is not a member\n"); exit(1); } } }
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
static bool evalCaps(const Node &nd, u64 NR, u64 &sum, Cand *cands, int &nc) {
    sum = 0; nc = 0; int8_t loc[NL + 1], l2g[16]; int nloc; u128 kp;
    for (int t = 1; t <= ND; t++) {
        if (t == T0) { sum += NR; continue; }                    // the root hyperplane: complete, value N_root (it need not be a member of the list)
        uint32_t zt = nd.freeMask & TM[t]; bool isLow = nd.low >> (t - 1) & 1;
        u64 lim = limitOf(nd, t), fl = std::min(FLOORN, lim);     // fl: cap of a hyperplane that is not a member
        if (isLow && zt) { sum += fl; continue; }
        const Coord &c = getCoord(t, zt);
        if (!prefixKey(nd, c, kp, loc, l2g, nloc)) { sum += fl; continue; }
        size_t lo, hi; prefixRange(kp, c.p, lo, hi);
        if (lo == hi) { sum += fl; continue; }
        if (c.p == NS) { u64 v = LVAL[LEV[lo]]; if (isLow || v > lim) return false; sum += v; continue; }
        u64 cap = std::min(LVAL[rangeMinLev(lo, hi)], lim); sum += cap; if (cap > FLOORN) cands[nc++] = {t, lo, hi, cap};
    }
    return true;
}
static void process(Node &nd, u64 NR, int depth, Stats &st);
static void terminalSplit(const Node &nd, u64 NR, int depth, Stats &st);
static void expand(const Node &nd, int t, size_t lo, size_t hi, u64 NR, int depth, Stats &st, u64 curSum, u64 capT) {
    const Coord &c = getCoord(t, nd.freeMask & TM[t]);
    int8_t loc[NL + 1], l2g[16]; int nloc; u128 kp;
    if (!prefixKey(nd, c, kp, loc, l2g, nloc)) return;
    int E[NL], ne = 0; for (int g = 0; g < nd.K; g++) if (loc[g] < 0) E[ne++] = g;
    for (size_t idx = lo; idx < hi; idx++) {
        if (LVAL[LEV[idx]] > limitOf(nd, t)) continue;
        // caps do not increase from a node to its children, and the cap of t becomes the value of the member
        if (curSum && pruned(curSum - capT + LVAL[LEV[idx]], nd.omS, nd.omK)) { st.memberSkipped++; continue; }
        u128 key = KEYS[idx]; uint8_t nib[NS]; int kq = 0;
        for (int i = 0; i < NS; i++) { nib[i] = (uint8_t)(key >> (4 * (NS - 1 - i))) & 15; kq = std::max(kq, nib[i] + 1); }
        if ((key >> (4 * (NS - c.p))) != kp) { fprintf(stderr, "member does not extend the prefix\n"); exit(1); }
        int qnew = kq - nloc; int asg[16]; bool used[NL] = {false};
        // all injective partial maps of the new blocks of the member to existing blocks without a label in this hyperplane
        int j = 0; int choice[17]; choice[0] = -1;
        for (;;) {
            if (j == qnew) {
                Node ch = nd; int K2 = nd.K; int mp[16];
                for (int q = 0; q < qnew; q++) mp[q] = asg[q] >= 0 ? asg[q] : K2++;
                for (int i = c.p; i < NS; i++) { int lab = 2 * (c.psi[i / 2 + 1] - 1) + (i & 1); int id = nib[i]; ch.blk[lab] = id < nloc ? l2g[id] : mp[id - nloc]; }
                ch.K = K2; ch.freeMask &= ~TM[t]; st.children++;
                if (!TARGET || consistentWithTarget(ch)) process(ch, NR, depth + 1, st);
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
    u64 sum; Cand cands[ND]; int nc;
    if (!evalCaps(nd, NR, sum, cands, nc)) { st.infeasible++; return; }
    if (pruned(sum, nd.omS, nd.omK)) { st.prInh[dd]++; return; }
    updateOmega(nd, st);
    if (pruned(sum, nd.omS, nd.omK)) { st.prOm[dd]++; return; }
    if (!nd.freeMask) { scoreComplete(nd, true, sum, st); return; }
    int nzf = __builtin_popcount(nd.freeMask); PenOut po; bool havePo = false;
    if (USEPEN && nzf <= HS / 2) {
        if (nd.K > KPEN) st.penSkipK++;
        else { st.penCalls[dd]++; if (penaltyBound(nd, st, dd, &po)) return; havePo = true; }
    }
    if (nzf == 1 && havePo) { terminalOne(nd, st, &po); return; }       // exact bound not below tau: enumerate the placements
    std::sort(cands, cands + nc, [](const Cand &a, const Cand &b) { return (a.hi - a.lo) != (b.hi - b.lo) ? (a.hi - a.lo) < (b.hi - b.lo) : a.t < b.t; });
    u64 cur = sum;
    for (int i = 0; i < nc; i++) {
        if (i && pruned(cur, nd.omS, nd.omK)) { st.spinePruned++; return; }
        expand(nd, cands[i].t, cands[i].lo, cands[i].hi, NR, depth, st, cur, cands[i].cap);
        cur -= cands[i].cap - FLOORN; nd.low |= 1u << (cands[i].t - 1);
    }
    if (pruned(cur, nd.omS, nd.omK)) { st.spinePruned++; return; }
    int nz = __builtin_popcount(nd.freeMask);
    if (nz == 1) { terminalOne(nd, st, nullptr); return; }
    if (nz <= SPLITMAX) { terminalSplit(nd, NR, depth, st); return; }
    st.unhandled++;
    if (!NOABORT) { fprintf(stderr, "UNHANDLED terminal node with %d free directions: the run proves nothing\n", nz); fflush(stdout); quick_exit(3); }
}

struct Task { int t; size_t idx; u64 lim, limS; uint32_t strict; };
static bool ALLOWFLOOR = false, USEKER = true, HYBRID = false;
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: hsearch list.bin roots.txt tau [-tauden q] [-gamma p q] [-threads n] [-roots lo hi] [-shard M r] [-maxtasks n] [-found prefix] [-kmaxw K] [-noabort]\n"); return 1; }
    TAUN = atoll(argv[3]); int nth = 4; long rlo = 0, rhi = 1L << 60; u64 SHM = 1, SHR = 0; long maxTasks = -1; std::string foundPrefix, replayFile, leafPrefix; setvbuf(stdout, nullptr, _IOLBF, 0);
    for (int i = 4; i < argc; i++) { std::string a = argv[i];
        if (a == "-tauden") TAUD = atoll(argv[++i]); else if (a == "-gamma") { GP = atoll(argv[++i]); GQ = atoll(argv[++i]); }
        else if (a == "-threads") nth = atoi(argv[++i]); else if (a == "-roots") { rlo = atol(argv[++i]); rhi = atol(argv[++i]); }
        else if (a == "-shard") { SHM = atol(argv[++i]); SHR = atol(argv[++i]); } else if (a == "-maxtasks") maxTasks = atol(argv[++i]);
        else if (a == "-found") foundPrefix = argv[++i]; else if (a == "-leaves") leafPrefix = argv[++i]; else if (a == "-splitmax") SPLITMAX = atoi(argv[++i]); else if (a == "-kmaxw") KMAXW = atoi(argv[++i]); else if (a == "-noabort") NOABORT = true;
        else if (a == "-fpr") FPR = atoi(argv[++i]); else if (a == "-kpen") KPEN = atoi(argv[++i]); else if (a == "-nopen") USEPEN = false; else if (a == "-checkpen") CHECKPEN = atol(argv[++i]);
        else if (a == "-allowfloor") ALLOWFLOOR = true; else if (a == "-nokernel") USEKER = false; else if (a == "-replay") replayFile = argv[++i]; else if (a == "-hybrid") HYBRID = true; else if (a == "-nobounds") { NOBOUNDS = true; USEPEN = false; NOABORT = true; }
        else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; } }
    auto t0 = std::chrono::steady_clock::now();
    for (int t = 1; t <= ND; t++) { TM[t] = 0; for (int a = 1; a <= ND; a++) if (!(__builtin_popcount(a & t) & 1)) TM[t] |= 1u << (a - 1); if (__builtin_popcount(TM[t]) != HS - 1) return 1; }
    for (int s = 0; s <= HS; s++) { int r = 0; while (r * r < s) r++; PHI[s] = std::max(std::min(s, 2), r); }
    for (int l = 0; l < NL; l++) for (int x = 0; x < M; x++) COVER[l][x] = (__builtin_popcount((l / 2 + 1) & x) & 1) ^ (l & 1);
    if (2 * (i128)NS * GP < 13440 * GQ) { fprintf(stderr, "Gamma below the proven coefficient 13440/(2 NS)\n"); return 1; }
    loadList(argv[1]);
    printf("hsearch6 d=%d (first level by the value of the second hyperplane, clamps, member pre-test): %d labels, %d hyperplanes with %d labels each; list: %zu members, %zu levels, floor N = %llu\n", DIM, NL, ND, NS, KEYS.size(), LVAL.size(), (unsigned long long)FLOORN);
    printf("tau = %lld/%lld (units 1/13440), Gamma = %lld/%lld (proven coefficient 13440/%d), PHI =", (long long)TAUN, (long long)TAUD, (long long)GP, (long long)GQ, 2 * NS);
    for (int s = 0; s < HS; s++) printf(" %d", PHI[s]); printf("; omega recomputed for K <= %d; shard %llu of %llu\n", KMAXW, (unsigned long long)SHR, (unsigned long long)SHM);
    printf("penalty bound: %s, rounds %d, K <= %d, re-verified every %ld calls; kernel reduction at the first level: %s\n", USEPEN ? "on" : "off", FPR, KPEN, CHECKPEN, USEKER ? "on" : "off");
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
        printf("complete partitions scored exactly are written to %s.<thread>\n", leafPrefix.c_str()); }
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
          if (!prefixKey(root, c, kp, loc, l2g, nloc)) return 1; prefixRange(kp, NS, lo, hi);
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
                        for (size_t idx = r.lo; idx < r.hi; idx++) if (LVAL[LEV[idx]] == v) { allMembers++; if (!USEKER || kernelCanonical(rc, r.t, KEYS[idx])) tasks.push_back({r.t, idx, v, vlow, strict}); }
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
    printf("FOUND (partitions with value above the threshold): %llu\n", (unsigned long long)tot.found);
    printf("elapsed %.1f s\n", std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count());
    return 0;
}
