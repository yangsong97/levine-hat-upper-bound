// d4search.cpp : enumerate all partitions P of the 30 labels of the d=4 affine instance (16x30)
// with H_4(P) > f, up to symmetry, for a rational floor f given in units of 1/13440.
//
// Notation: label index 2(a-1)+b, a in 1..15, b in {0,1}; chi_c(x) = +1 if label c covers x, else -1.
// For a partition into blocks B_1..B_m: u_k(x) = sum_{c in B_k} chi_c(x), T_eps(x) = sum_k eps_k u_k(x),
// Phi(P) = E_eps max_x T_eps(x)  (eps uniform in {+-1}^m).  Then E max count = n/4 + Phi/4 and
// 13440*H_4 = 3360 + 112*Phi_4.   For a frame (d=3): val = 4096*Phi_3.
//
// Reductions and pruning rules (each is proved in solvers/README.md):
//  (R1) pair-free: WLOG no block contains both (a,0) and (a,1).
//  (R2) root: the frame of maximal d=3 score is moved to {a<8} and its restriction to a G_3-orbit
//       representative R; every other frame then scores <= val(R).
//  (R3) frame bound: 7*Phi_4(P) <= sum over the 15 frames of Phi_3(P|frame); a partial frame is
//       bounded by the exact maximum over all its completions (prefix table), clamped at val(R).
//  (R4) kernel: the 16 elements of G_4 fixing every label with a<8 act regularly on the 16 outside
//       labels; we may require label (8,0) to lie in the lowest-numbered root block used by any
//       outside label (or in a new block if no outside label uses a root block).
//  (R2') second-best frame: among the 14 other frames let F* have maximal score; F* meets {a<8} in a
//       line D*.  An element of Stab(F_0) moves D* to {1,2,3} and (kernel) F* to F_1 = {1,2,3,8,..,11}.
//       So roots are the partitions g(R), g in G_3, up to the stabiliser of the line {1,2,3} in G_3
//       (order 384), and every frame other than F_0, F_1 scores <= val(F_1) <= val(R).
//  (R4') kernel with F_1 distinguished: the 8 kernel elements preserving F_1 act regularly on the 8
//       labels with a in 8..11; label (8,0) lies in the lowest-numbered root block used by any of
//       those 8 labels (or in a new block if none of them uses a root block).
//  (R5) direct bound: Phi(P) <= Phi(placed part) + #{a with at least one unplaced label}.
//  (R7) coupled bound: with G the set of complete frames, 7*Phi_4 <= Phi_G + sum_{F not in G} Phi_3(P|F),
//       Phi_G = E max_x sum_{F in G} T^F(x), computed exactly; the other frames by their caps.
//  (R6) Lagrangian pair bound (LPB), for any mu in [0,4]:
//       Phi(P) <= r2*mu/4 + E_eps (1/2) max_y [ D_eps(y) + (4-mu)*#{free a: a.y=1} + 2*#{single a: a.y=1} ],
//       D_eps(y) = max_x (T_eps(x) - T_eps(x+y)) on the placed part, r2 = number of a with both labels unplaced.
//  Surviving complete partitions are scored exactly (integer arithmetic).
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef uint16_t u16; typedef uint8_t u8;

static const u16 *pm[15]; static const u32 *fc[14];
static void *mapfile(const string &path) {
    int fd = open(path.c_str(), O_RDONLY); if (fd < 0) { perror(path.c_str()); exit(1); }
    off_t sz = lseek(fd, 0, SEEK_END); void *p = mmap(nullptr, sz, PROT_READ, MAP_PRIVATE | MAP_POPULATE, fd, 0); close(fd);
    if (p == MAP_FAILED) { perror("mmap"); exit(1); } return p;
}

static int frameA[14][8];
static int fl[30][7];
static __m128i cov16[30], chi16[30];
static __m128i shufy[16];          // shuffle mask x -> x^y
static __m128i lpbw[31][9];        // lpbw[t][j] (bytes over y): (8-j)*cnt2_t(y) + 4*cnt1_t(y)

struct Root { u8 s[14]; int m; u16 val; };
static vector<Root> roots;
static long long THnum, THq;       // frame prune if capsum*THq <= THnum
static long long Pn, Pd;           // Phi threshold = Pn/Pd  (prune if bound <= Pn/Pd; keep leaf iff Phi > Pn/Pd)
static bool PAIRFREE = true, KERNEL = true, RANK2 = true;
static int F1 = -1;
static bool COUPLED[31];
static __m256i chiw[31][30]; static u16 gmask[31]; // at depth t: label vectors weighted by #complete frames containing them; mask of complete non-root frames
static int DIRECT_FROM = 20, LPB_FROM = 21, LPB_TO = 23, JLO = 4;
static int SHARD_I = 0, SHARD_N = 1;

struct Leaf { u8 s[30]; u8 m; u64 N4; };

static inline int hmax8(__m128i x) { x = _mm_max_epi8(x, _mm_srli_si128(x, 8)); x = _mm_max_epi8(x, _mm_srli_si128(x, 4)); x = _mm_max_epi8(x, _mm_srli_si128(x, 2)); x = _mm_max_epi8(x, _mm_srli_si128(x, 1)); return (int8_t)_mm_cvtsi128_si32(x); }
static inline int hmin8(__m128i x) { x = _mm_min_epi8(x, _mm_srli_si128(x, 8)); x = _mm_min_epi8(x, _mm_srli_si128(x, 4)); x = _mm_min_epi8(x, _mm_srli_si128(x, 2)); x = _mm_min_epi8(x, _mm_srli_si128(x, 1)); return (int8_t)_mm_cvtsi128_si32(x); }
static inline int hmaxu8(__m128i x) { x = _mm_max_epu8(x, _mm_srli_si128(x, 8)); x = _mm_max_epu8(x, _mm_srli_si128(x, 4)); x = _mm_max_epu8(x, _mm_srli_si128(x, 2)); x = _mm_max_epu8(x, _mm_srli_si128(x, 1)); return _mm_cvtsi128_si32(x) & 0xff; }

struct State {
    u8 blk[30]; int m, mR; u16 valR; int lowroot;
    u32 node[14]; u8 depth[14]; u8 lm[14]; int8_t lmap[14][32]; u16 cap[14]; // cap[f] = min(valR, prefix max) (not clamped by F_1)
    long capsum; __m128i ub[32];
    u64 nodes = 0, nleaf = 0, prunedDirect = 0, prunedLPB = 0, prunedCoupled = 0; vector<Leaf> out; u64 bestN4 = 0; u64 prof[31] = {0};

    void init(const Root &R) {
        memcpy(blk, R.s, 14); m = mR = R.m; valR = R.val; lowroot = 0; capsum = R.val;
        for (int k = 0; k < 32; k++) ub[k] = _mm_setzero_si128();
        for (int c = 0; c < 14; c++) ub[blk[c]] = _mm_add_epi8(ub[blk[c]], chi16[c]);
        for (int f = 0; f < 14; f++) {
            memset(lmap[f], -1, 32); lm[f] = 0; depth[f] = 0; node[f] = 0;
            for (int i = 1; i <= 3; i++) for (int b = 0; b < 2; b++) {
                int g = R.s[2 * (frameA[f][i] - 1) + b]; int lid = lmap[f][g]; if (lid < 0) { lid = lm[f]; lmap[f][g] = lid; lm[f]++; }
                node[f] = fc[depth[f]][node[f]] + lid; depth[f]++;
            }
            cap[f] = min(valR, pm[6][node[f]]);
        }
        capsum = total(cap);
    }
    // total frame bound: valR + sum of caps; with RANK2 every frame other than F_1 is clamped at cap[F1]
    inline long total(const u16 *c) const {
        long s = valR; if (!RANK2) { for (int f = 0; f < 14; f++) s += c[f]; return s; }
        u16 c1 = c[F1]; for (int f = 0; f < 14; f++) s += min(c[f], c1); return s;
    }
    // S = sum over the 2^(m-1) sign classes {eps,-eps} of (max_x T - min_x T) = sum over all eps of max_x T_eps = 2^m * Phi(placed part)
    long sweepRange() const {
        __m128i T = _mm_setzero_si128(), u2[32];
        for (int k = 0; k < m; k++) { T = _mm_add_epi8(T, ub[k]); u2[k] = _mm_add_epi8(ub[k], ub[k]); }
        long S = hmax8(T) - hmin8(T); u64 n = (u64)1 << (m - 1), gray = 0;
        for (u64 i = 1; i < n; i++) {
            int k = __builtin_ctzll(i); gray ^= (u64)1 << k;
            T = (gray >> k & 1) ? _mm_sub_epi8(T, u2[k]) : _mm_add_epi8(T, u2[k]);
            S += hmax8(T) - hmin8(T);
        }
        return S;
    }
    static inline int hmax16(__m256i v) { __m128i x = _mm_max_epi16(_mm256_castsi256_si128(v), _mm256_extracti128_si256(v, 1)); x = _mm_max_epi16(x, _mm_srli_si128(x, 8)); x = _mm_max_epi16(x, _mm_srli_si128(x, 4)); x = _mm_max_epi16(x, _mm_srli_si128(x, 2)); return (int16_t)_mm_cvtsi128_si32(x); }
    static inline int hmin16(__m256i v) { __m128i x = _mm_min_epi16(_mm256_castsi256_si128(v), _mm256_extracti128_si256(v, 1)); x = _mm_min_epi16(x, _mm_srli_si128(x, 8)); x = _mm_min_epi16(x, _mm_srli_si128(x, 4)); x = _mm_min_epi16(x, _mm_srli_si128(x, 2)); return (int16_t)_mm_cvtsi128_si32(x); }
    // S_G = sum over all eps of max_x sum_{complete frames F} T^F_eps(x)  (labels 0..t-1 placed)
    long sweepCoupled(int t) const {
        __m256i u2[32], T = _mm256_setzero_si256(); for (int k = 0; k < m; k++) u2[k] = _mm256_setzero_si256();
        for (int c = 0; c < t; c++) u2[blk[c]] = _mm256_add_epi16(u2[blk[c]], chiw[t][c]);
        for (int k = 0; k < m; k++) { T = _mm256_add_epi16(T, u2[k]); u2[k] = _mm256_add_epi16(u2[k], u2[k]); }
        long S = hmax16(T) - hmin16(T); u64 n = (u64)1 << (m - 1), gray = 0;
        for (u64 i = 1; i < n; i++) {
            int k = __builtin_ctzll(i); gray ^= (u64)1 << k;
            T = (gray >> k & 1) ? _mm256_sub_epi16(T, u2[k]) : _mm256_add_epi16(T, u2[k]);
            S += hmax16(T) - hmin16(T);
        }
        return S;
    }
    // W[j] = sum over sign classes of max_y [ 2 D(y) + (8-j) cnt2(y) + 4 cnt1(y) ],  j = JLO..7
    void sweepLPB(int t, long *W) const {
        __m128i T = _mm_setzero_si128(), u2[32];
        for (int k = 0; k < m; k++) { T = _mm_add_epi8(T, ub[k]); u2[k] = _mm_add_epi8(ub[k], ub[k]); }
        for (int j = JLO; j < 8; j++) W[j] = 0;
        u64 n = (u64)1 << (m - 1), gray = 0;
        for (u64 i = 0; i < n; i++) {
            if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; T = (gray >> k & 1) ? _mm_sub_epi8(T, u2[k]) : _mm_add_epi8(T, u2[k]); }
            alignas(16) u8 D[16]; D[0] = 0;
            for (int y = 1; y < 16; y++) D[y] = (u8)(2 * hmax8(_mm_sub_epi8(T, _mm_shuffle_epi8(T, shufy[y]))));
            __m128i Dv = _mm_load_si128((const __m128i *)D);
            for (int j = JLO; j < 8; j++) W[j] += hmaxu8(_mm_add_epi8(Dv, lpbw[t][j]));
        }
    }
    static inline int maxbyte16(__m128i x) { return hmaxu8(x); }
    u64 exactN4() const {
        __m128i bc[30]; for (int k = 0; k < m; k++) bc[k] = _mm_setzero_si128();
        for (int t = 0; t < 30; t++) bc[blk[t]] = _mm_add_epi8(bc[blk[t]], cov16[t]);
        __m128i cnt = _mm_setzero_si128(); u64 S = 0; u64 n = (u64)1 << m; u64 gray = 0;
        for (u64 i = 1; i < n; i++) {
            int k = __builtin_ctzll(i); gray ^= (u64)1 << k;
            if (gray >> k & 1) cnt = _mm_add_epi8(cnt, bc[k]); else cnt = _mm_sub_epi8(cnt, bc[k]);
            S += maxbyte16(cnt);
        }
        return S << (30 - m);
    }
    void leaf() {
        nleaf++; u64 N4 = exactN4(); if (N4 > bestN4) bestN4 = N4;
        // Phi = 4*(N4/2^30 - 7.5) > Pn/Pd  <=>  (N4 - 7.5*2^30)*4*Pd > Pn*2^30
        __int128 lhs = ((__int128)N4 - ((__int128)15 << 29)) * 4 * Pd, rhs = (__int128)Pn << 30;
        if (lhs > rhs) { Leaf L; memcpy(L.s, blk, 30); L.m = (u8)m; L.N4 = N4; out.push_back(L); }
    }
    struct Undo { u32 node[7]; u16 cap[7]; bool newl[7]; long capsum; int m; };
    bool place(int t, int j, Undo &u) {
        const int *F = fl[t]; u16 nc[7]; u32 nn[7]; u16 c2[14]; memcpy(c2, cap, sizeof c2);
        for (int k = 0; k < 7; k++) {
            int f = F[k]; int lid = lmap[f][j]; if (lid < 0) lid = lm[f];
            u32 ch = fc[depth[f]][node[f]] + lid; u16 v = pm[depth[f] + 1][ch];
            if (v > valR) { if (depth[f] == 13) return false; v = valR; }
            nc[k] = v; nn[k] = ch; c2[f] = v;
        }
        if (RANK2) { u16 c1 = c2[F1]; for (int k = 0; k < 7; k++) { int f = F[k]; if (f != F1 && depth[f] == 13 && nc[k] > c1) return false; } }
        long sum = total(c2);
        if (sum * THq <= THnum) return false;
        u.capsum = capsum; u.m = m;
        for (int k = 0; k < 7; k++) {
            int f = F[k]; u.node[k] = node[f]; u.cap[k] = cap[f];
            if (lmap[f][j] < 0) { lmap[f][j] = lm[f]; lm[f]++; u.newl[k] = true; } else u.newl[k] = false;
            node[f] = nn[k]; cap[f] = nc[k]; depth[f]++;
        }
        capsum = sum; blk[t] = (u8)j; if (j == m) m++;
        ub[j] = _mm_add_epi8(ub[j], chi16[t]);
        return true;
    }
    void unplace(int t, int j, const Undo &u) {
        const int *F = fl[t];
        for (int k = 0; k < 7; k++) { int f = F[k]; depth[f]--; node[f] = u.node[k]; cap[f] = u.cap[k]; if (u.newl[k]) { lm[f]--; lmap[f][j] = -1; } }
        capsum = u.capsum; m = u.m; ub[j] = _mm_sub_epi8(ub[j], chi16[t]);
    }
    void rec(int t) {
        if (t == 30) { leaf(); return; }
        nodes++; prof[t]++;
        if (COUPLED[t]) {
            long SG = sweepCoupled(t); long rest = 0; u16 c1 = RANK2 ? cap[F1] : (u16)65535;
            for (int f = 0; f < 14; f++) if (!(gmask[t] >> f & 1)) rest += min(cap[f], c1);
            if ((__int128)(4096 * SG + (rest << m)) * THq <= ((__int128)THnum << m)) { prunedCoupled++; return; }
        }
        if (t >= DIRECT_FROM) {
            // (R5): Phi <= S/2^m + resid  ;  prune iff (S + resid*2^m)*Pd <= Pn*2^m
            long S = sweepRange(); int resid = 15 - t / 2;
            if ((__int128)(S + ((long)resid << m)) * Pd <= ((__int128)Pn << m)) { prunedDirect++; return; }
            if (t >= LPB_FROM && t <= LPB_TO) {
                // (R6): Phi <= r2*j/8 + W_j/2^(m+1)  ;  prune iff (r2*j*2^m + 4 W_j)*Pd <= Pn*2^(m+3)
                long W[9]; sweepLPB(t, W); int r2 = 15 - (t + 1) / 2;
                for (int j = JLO; j < 8; j++) if ((__int128)(((long)r2 * j << m) + 4 * W[j]) * Pd <= ((__int128)Pn << (m + 3))) { prunedLPB++; return; }
            }
        }
        int lo = (t == 14 || (RANK2 && t >= 22)) ? 0 : lowroot;
        for (int j = lo; j <= m; j++) {
            if (PAIRFREE && (t & 1) && j == blk[t - 1]) continue;
            Undo u; if (!place(t, j, u)) continue;
            int savelow = lowroot; if (t == 14 && KERNEL) lowroot = (j < mR) ? j : mR;
            rec(t + 1);
            lowroot = savelow; unplace(t, j, u);
        }
    }
};

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: d4search datadir floor_num floor_den [outfile] [nopairfree] [nokernel] [direct=T] [lpb=T1,T2] [jlo=J]\n  floor f = num/den in units of 1/13440: lists all partitions with H_4 > f/13440 (up to the reductions)\n"); return 1; }
    string dir = argv[1]; long long p = atoll(argv[2]), q = atoll(argv[3]); string outf = argc > 4 ? argv[4] : "";
    for (int i = 5; i < argc; i++) {
        if (!strcmp(argv[i], "nopairfree")) PAIRFREE = false; if (!strcmp(argv[i], "nokernel")) KERNEL = false; if (!strcmp(argv[i], "norank2")) RANK2 = false;
        if (!strncmp(argv[i], "direct=", 7)) DIRECT_FROM = atoi(argv[i] + 7);
        if (!strncmp(argv[i], "lpb=", 4)) sscanf(argv[i] + 4, "%d,%d", &LPB_FROM, &LPB_TO);
        if (!strncmp(argv[i], "jlo=", 4)) JLO = atoi(argv[i] + 4);
        if (!strncmp(argv[i], "shard=", 6)) sscanf(argv[i] + 6, "%d/%d", &SHARD_I, &SHARD_N);
        if (!strncmp(argv[i], "coupled=", 8)) { char *q2 = argv[i] + 8; while (*q2) { int t = strtol(q2, &q2, 10); if (t >= 16 && t < 30) COUPLED[t] = true; if (*q2 == ',') q2++; } }
    }
    for (int i = 0; i < 14; i++) { pm[i] = (const u16 *)mapfile(dir + "/d3_pmax_" + to_string(i) + ".u16"); fc[i] = (const u32 *)mapfile(dir + "/d3_fc_" + to_string(i) + ".u32"); }
    pm[14] = (const u16 *)mapfile(dir + "/d3_leaf.u16");
    THq = q; THnum = 256 * (p - 3360 * q);     // sum val > 256 (f - 3360)
    Pn = p - 3360 * q; Pd = 112 * q;           // Phi_4 > (f - 3360)/112
    for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) {
        u8 by[16]; int8_t ch[16]; for (int x = 0; x < 16; x++) { by[x] = (__builtin_parity(a & x) ^ b) == 1; ch[x] = by[x] ? 1 : -1; }
        cov16[2 * (a - 1) + b] = _mm_loadu_si128((const __m128i *)by); chi16[2 * (a - 1) + b] = _mm_loadu_si128((const __m128i *)ch);
    }
    for (int y = 0; y < 16; y++) { u8 sh[16]; for (int x = 0; x < 16; x++) sh[x] = (u8)(x ^ y); shufy[y] = _mm_loadu_si128((const __m128i *)sh); }
    for (int t = 14; t <= 30; t++) for (int j = 0; j <= 8; j++) {
        u8 w[16]; for (int y = 0; y < 16; y++) { int c2 = 0, c1 = 0; for (int a = (t + 1) / 2 + 1; a < 16; a++) c2 += __builtin_parity(a & y); if (t & 1) c1 = __builtin_parity((t / 2 + 1) & y); w[y] = (u8)((8 - j) * c2 + 4 * c1); }
        lpbw[t][j] = _mm_loadu_si128((const __m128i *)w);
    }
    { int f = 0; for (int w = 1; w < 16; w++) { if (w == 8) continue; int k = 0; frameA[f][0] = 0; for (int a = 1; a < 16; a++) if (!__builtin_parity(a & w)) frameA[f][++k] = a;
            if (k != 7) { fprintf(stderr, "frame size\n"); return 2; }
            for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) if ((frameA[f][i] ^ frameA[f][j]) != frameA[f][i ^ j]) { fprintf(stderr, "sorted-subspace lemma fails\n"); return 2; }
            if (!(frameA[f][3] < 8 && frameA[f][4] >= 8)) { fprintf(stderr, "frame shape\n"); return 2; }
            f++; } }
    for (int f = 0; f < 14; f++) if (frameA[f][4] == 8 && frameA[f][5] == 9 && frameA[f][6] == 10 && frameA[f][7] == 11) F1 = f;
    if (F1 < 0 || frameA[F1][1] != 1 || frameA[F1][2] != 2 || frameA[F1][3] != 3) { fprintf(stderr, "F1\n"); return 2; }
    for (int t = 16; t < 30; t++) {
        // frames complete at depth t: all 7 coefficient vectors a satisfy 2(a-1)+1 < t
        int w[16]; for (int a = 1; a < 16; a++) w[a] = (a < 8) ? 1 : 0; gmask[t] = 0;
        for (int f = 0; f < 14; f++) { bool comp = true; for (int i = 1; i <= 7; i++) if (2 * (frameA[f][i] - 1) + 1 >= t) comp = false; if (comp) { gmask[t] |= (u16)(1 << f); for (int i = 1; i <= 7; i++) w[frameA[f][i]]++; } }
        for (int c = 0; c < 30; c++) { int a = c / 2 + 1, b = c & 1; int16_t v[16]; for (int x = 0; x < 16; x++) v[x] = (int16_t)(((__builtin_parity(a & x) ^ b) == 1 ? 1 : -1) * w[a]); chiw[t][c] = _mm256_loadu_si256((const __m256i *)v); }
    }
    { int d[14]; for (int f = 0; f < 14; f++) d[f] = 6;
      for (int t = 14; t < 30; t++) { int a = t / 2 + 1, b = t & 1, k = 0; for (int f = 0; f < 14; f++) for (int i = 4; i <= 7; i++) if (frameA[f][i] == a) { fl[t][k] = f; if (2 * (i - 1) + b != d[f]) { fprintf(stderr, "order\n"); return 2; } d[f]++; k++; } if (k != 7) { fprintf(stderr, "incidence\n"); return 2; } } }
    { ifstream in(dir + "/d3_orbits.txt"); int val, st, pf; unsigned long long cnt; string rgs; int minval = 65536;
        // G_3 elements as label permutations (inverse form), and the subgroup stabilising the line {1,2,3}
        vector<array<u8, 14>> gD; vector<array<u8, 14>> coset; // coset[i]: inverse perm of a linear map sending the i-th line to {1,2,3}
        { auto mulvec = [](const int *M, int a) { int r = 0; for (int i = 0; i < 3; i++) if ((a >> i) & 1) r ^= M[i]; return r; };
          vector<int> lineDone;
          for (int c0 = 1; c0 < 8; c0++) for (int c1 = 1; c1 < 8; c1++) for (int c2 = 1; c2 < 8; c2++) {
            int M[3] = {c0, c1, c2}; bool ok = true; for (int a = 1; a < 8; a++) if (mulvec(M, a) == 0) ok = false; if (!ok) continue;
            // preimage of the line {1,2,3}
            int pre = 0; for (int a = 1; a < 8; a++) if (mulvec(M, a) <= 3) pre |= 1 << a;
            bool stabD = (pre == ((1 << 1) | (1 << 2) | (1 << 3)));
            if (find(lineDone.begin(), lineDone.end(), pre) == lineDone.end()) { lineDone.push_back(pre); array<u8, 14> inv; for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) inv[2 * (mulvec(M, a) - 1) + b] = (u8)(2 * (a - 1) + b); coset.push_back(inv); }
            if (stabD) for (int c = 0; c < 8; c++) for (int s = 0; s < 2; s++) { array<u8, 14> inv; for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) { int a2 = mulvec(M, a); int b2 = b ^ __builtin_parity(a2 & c) ^ s; inv[2 * (a2 - 1) + b2] = (u8)(2 * (a - 1) + b); } gD.push_back(inv); }
          }
          if (coset.size() != 7 || gD.size() != 384) { fprintf(stderr, "group construction\n"); return 2; } }
        auto image = [](const u8 *P, const u8 *inv, u8 *out) { int8_t ren[14]; memset(ren, -1, sizeof ren); int nx = 0; for (int j = 0; j < 14; j++) { int b = P[inv[j]]; if (ren[b] < 0) ren[b] = nx++; out[j] = ren[b]; } };
        while (in >> val >> cnt >> st >> pf >> rgs) {
            minval = min(minval, val); if ((long long)15 * val * THq <= THnum) continue; if (PAIRFREE && !pf) continue;
            Root R; R.val = (u16)val; R.m = 0; for (int i = 0; i < 14; i++) { int c = rgs[i]; R.s[i] = (u8)(c <= '9' ? c - '0' : c - 'a' + 10); R.m = max(R.m, R.s[i] + 1); }
            if (!RANK2) { roots.push_back(R); continue; }
            set<array<u8, 14>> seen;
            for (auto &t : coset) { u8 Ri[14]; image(R.s, t.data(), Ri); array<u8, 14> best; memcpy(best.data(), Ri, 14);
                for (auto &g : gD) { u8 o[14]; image(Ri, g.data(), o); if (memcmp(o, best.data(), 14) < 0) memcpy(best.data(), o, 14); }
                if (seen.insert(best).second) { Root R2 = R; memcpy(R2.s, best.data(), 14); roots.push_back(R2); } }
        }
        if ((long long)15 * (minval - 1) * THq > THnum) { fprintf(stderr, "root list d3_orbits.txt does not reach low enough (min val %d) for this floor\n", minval); return 3; }
    }
    fprintf(stderr, "floor %lld/%lld, %zu roots, pairfree=%d kernel=%d rank2=%d coupled=%s direct>=%d lpb=%d..%d jlo=%d\n", p, q, roots.size(), (int)PAIRFREE, (int)KERNEL, (int)RANK2, [](){ static string c; for (int t = 16; t < 30; t++) if (COUPLED[t]) c += to_string(t) + ","; if (c.empty()) c = "none"; return c.c_str(); }(), DIRECT_FROM, LPB_FROM, LPB_TO, JLO);
    struct Task { int r, j14, j15; }; vector<Task> tasks;
    for (size_t r = 0; r < roots.size(); r++) for (int j14 = 0; j14 <= roots[r].m; j14++) for (int j15 = 0; j15 <= roots[r].m + 1; j15++) tasks.push_back({(int)r, j14, j15});
    int nt = omp_get_max_threads(); vector<State> S(nt); double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1)
    for (size_t ti = 0; ti < tasks.size(); ti++) {
        if ((int)(ti % SHARD_N) != SHARD_I) continue;
        State &st = S[omp_get_thread_num()]; const Task &T = tasks[ti]; const Root &R = roots[T.r];
        st.init(R); if ((long)st.capsum * THq <= THnum) continue;
        State::Undo u14, u15;
        if (!st.place(14, T.j14, u14)) continue;
        st.nodes++;
        st.lowroot = KERNEL ? ((T.j14 < R.m) ? T.j14 : R.m) : 0;
        int j = T.j15;
        if (j > st.m || (j < R.m && j < st.lowroot) || (PAIRFREE && j == st.blk[14])) continue;
        if (!st.place(15, j, u15)) continue;
        st.nodes++;
        st.rec(16);
    }
    u64 nodes = 0, nleaf = 0, best = 0, pd = 0, pl = 0, pc = 0; vector<Leaf> all; u64 prof[31] = {0};
    for (auto &s : S) { nodes += s.nodes; nleaf += s.nleaf; pd += s.prunedDirect; pl += s.prunedLPB; pc += s.prunedCoupled; best = max(best, s.bestN4); all.insert(all.end(), s.out.begin(), s.out.end()); for (int i = 0; i < 31; i++) prof[i] += s.prof[i]; }
    sort(all.begin(), all.end(), [](const Leaf &a, const Leaf &b) { if (a.N4 != b.N4) return a.N4 > b.N4; return memcmp(a.s, b.s, 30) < 0; });
    printf("nodes by label index:"); for (int i = 16; i < 30; i++) printf(" %d:%llu", i, (unsigned long long)prof[i]); printf("\n");
    printf("shard %d/%d of %zu tasks; ", SHARD_I, SHARD_N, tasks.size());
    printf("floor %lld/%lld (x1/13440): roots %zu, nodes %llu (pruned by coupled %llu, direct %llu, LPB %llu), exactly scored leaves %llu, leaves above floor %zu, time %.1f s\n", p, q, roots.size(), (unsigned long long)nodes, (unsigned long long)pc, (unsigned long long)pd, (unsigned long long)pl, (unsigned long long)nleaf, all.size(), omp_get_wtime() - t0);
    printf("best exactly scored leaf: N4 = %llu  => 13440*H_4 = %.6f  (H_4 = %llu / %llu)\n", (unsigned long long)best, 448.0 * best / 1073741824.0, (unsigned long long)best, (unsigned long long)30 << 30);
    map<u64, u64> lev; for (auto &L : all) lev[L.N4]++;
    for (auto it = lev.rbegin(); it != lev.rend(); ++it) printf("  13440*H_4 = %.6f : %llu leaves\n", 448.0 * it->first / 1073741824.0, (unsigned long long)it->second);
    if (!outf.empty()) { FILE *f = fopen(outf.c_str(), "w"); for (auto &L : all) { fprintf(f, "%llu %d ", (unsigned long long)L.N4, L.m); for (int i = 0; i < 30; i++) fputc(L.s[i] < 10 ? '0' + L.s[i] : 'a' + L.s[i] - 10, f); fputc('\n', f); } fclose(f); }
    return 0;
}
