// d4list: d4bb plus the "direct" bound.  Enumerates every partition P of the 30 labels with H_4(P) > F/13440
// (F = 4860 - L), up to the kernel symmetry.  A node is discarded only if
//   (1) a completed frame beats the root frame (the partition is found under another root),
//   (2) the frame-average bound is <= F/13440 (as in d4bb), or
//   (3) direct bound:  30 H_4(P) = E max_x c(x) <= E max_x c_placed(x) + (3/4) #unplaced pairs + (1/2) #unplaced singles,
//       and the right side is <= 30 F/13440.  Proof: max(u+v) <= max u + max v pointwise in the keep pattern; an unplaced
//       label adds at most 1[its block is kept] at every point (mean 1/2); an unplaced pair (a,0),(a,1) covers every
//       point exactly once, so it adds at most 1[one of its two blocks is kept] (mean <= 3/4).
//   (4) kernel symmetry rule (as in d4bb).
//   (5) refined frame bound (option -refined).  For m = 16 the refined hyperplane average reads
//         13440 H_4(P) <= (1/256) sum_W N_W(P|W) - 32 E_U[ min_W osc_W(U) ],
//       osc_W(U) = max_x c^W_U(x) - min_x c^W_U(x) over the kept labels with a in W.  With D(U) = set of a such that
//       exactly one of (a,0),(a,1) is kept:  osc_W(U) = 0 iff D(U) misses W;  osc_W(U) = 1 iff |D(U) cap W| = 1
//       (g_W = sum_{a in D cap W} +-chi_a takes two values at distance 2 only if it is a single character);
//       so osc_W(U) >= min(|D(U) cap W|, 2).  At a node, D_node(U) uses only the pairs with both labels placed; it
//       depends only on the bits of existing blocks and D(U) contains D_node(U) for every completion.  Hence
//         E_U[min_W osc_W(U)] >= 2^-K sum_{U subset of the K current blocks} min_W min(|D_node(U) cap W|, 2) =: omega,
//       omega is non-decreasing along a path, and a node is discarded when  sum of frame bounds - 8192 omega <= 256 F.
// Original header of d4bb follows.
// Exact branch and bound for the d=4 matrix game (16x30 matrix of non-constant affine functions on F_2^4).
//
// Claim proved by a run with loss threshold L (integer, units of 1/896 summed over the 15 frames):
//   every partition P of the 30 labels satisfies  H_4(P) <= max( (4860-L)/13440 , best exact leaf ).
//
// Method (frame averaging):  H_4(P) <= (1/15) sum_W F_W(P|W)  over the 15 three-dimensional subspaces W
// ("frames") of the coefficient space; F_W is the d=3 objective, known exactly for all Bell(14) partitions.
// In integers:  N_W = 2^14 * 14 * F_W  and  H_4(P) <= sum_W N_W / (256*13440).
// By symmetry (AGL(4,2) x swap) the frame of largest score is {a<8} (labels 0..13) and the restriction of P
// to it is a fixed orbit representative R.  The 16 labels with a>=8 are placed in increasing order; each
// other frame is bounded by the maximum of the d=3 table over all completions of its current prefix,
// clamped at N_R.  A node is pruned when the 15 bounds sum to at most 256*(4860-L).
#include "rgs.h"
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstring>
#include <map>
#include <mutex>
#include <string>
#include <thread>

static const int NL4 = 30, NF = 15, ROOTN = 8;
static Levels LV;
static uint32_t *SCORE;                    // exact d=3 scores (level 14)
static std::vector<uint32_t> PM[NL3 + 1];  // PM[j][id] = max score over completions of prefix id (j = 6..13)
static inline uint32_t pm(int j, uint32_t id) { return j == NL3 ? SCORE[id] : PM[j][id]; }

static int frameElems[NF + 1][8];          // frameElems[n][r], r=1..7: sorted nonzero elements of n^perp
static int nFramesOf[NL4];                 // for outside labels: number of frames (7)
static int framesOf[NL4][7], posOf[NL4][7];// frame normal and canonical position (6..13) of the label in it
static uint64_t COV4[NL4];                 // packed covers: 16 lanes of 4 bits
static uint8_t MAX16[65536];

struct Root { uint32_t N; uint64_t orbit; uint8_t rgs[NL3]; int K; };
static std::vector<Root> roots;

static uint64_t PRUNE;                     // prune when sum of bounds <= PRUNE
static bool KERNEL = false, NOCOMP = false;
static uint64_t DUMP448 = ~0ULL;           // dump leaves with N30*448 >= DUMP448 (or > if DUMPSTRICT)
static bool DUMPSTRICT = false;
static int TDEPTH = 3;                     // outside labels fixed per task
static uint64_t FLOOR = 0;                 // F: list threshold in units 1/13440
static uint32_t DMASK = 0;                 // bit p set: apply the direct bound at nodes with p labels placed
static int KMAXD = 13;                     // direct bound only for nodes with at most this many blocks
static bool REFINED = false;               // refined frame bound
static int KMAXR = 18;                     // refined correction recomputed only for nodes with at most this many blocks
static uint8_t VAL[32768];                 // VAL[D] = min over the 15 frames W of phi(|D cap W|)
// phi(s) = smallest possible osc_W when exactly s of the 7 elements of W are in D (s = 0..7): default min(s, 2) (proved by
// parity and Parseval); with -phi the exact minima 0,1,2,2,2,3,4,4 (exhaustive over the 3^7 sign patterns of a frame,
// recomputed at start-up).  Both are non-decreasing in s, which is what the node rule needs.
static bool PHI = false;
static size_t SMOD = 0, SRES = 0, SFROM = 0;   // run only tasks i >= SFROM with i % SMOD == SRES
static bool SHARD = false;                 // -shard M R: the M runs R = 0..M-1 together are one complete search (tasks are
                                           // generated deterministically from the root file and L, identically in every run)

struct State {
    uint32_t NR; int KR;
    uint8_t blk[NL4]; int K;
    uint64_t bv[NL4];                       // cover sums of the blocks (16 lanes of 4 bits)
    uint32_t fid[NF + 1]; uint8_t fnloc[NF + 1]; int8_t lmap[NF + 1][NL4 + 1]; uint32_t fb[NF + 1];
    uint64_t sumB;
    int g0;                                 // block of label 14 (kernel symmetry)
    uint64_t corr;                          // floor(8192 * omega) of the current node (0 without -refined)
};
struct Stats {
    uint64_t nodes = 0, leaves = 0, best = 0, bestCount = 0, overRoot = 0, refViol = 0, dumped = 0;
    uint64_t at[NL4 + 1] = {0}, dtried[NL4 + 1] = {0}, dpruned[NL4 + 1] = {0}, rtried[NL4 + 1] = {0}, rpruned[NL4 + 1] = {0};
    std::map<uint64_t, uint64_t> hist;      // N30 -> number of leaves
    std::map<uint64_t, uint64_t> env;       // frame-bound sum of the leaf -> largest N30 among such leaves
    FILE *dump = nullptr;
};

static void initRoot(State &s, const Root &r) {
    s.NR = r.N; s.KR = r.K; s.K = r.K; s.g0 = -1; s.corr = 0;
    memcpy(s.blk, r.rgs, NL3);
    memset(s.bv, 0, sizeof s.bv); for (int i = 0; i < NL3; i++) s.bv[r.rgs[i]] += COV4[i];
    memset(s.lmap, -1, sizeof s.lmap);
    s.sumB = r.N;
    for (int n = 1; n <= NF; n++) {
        if (n == ROOTN) continue;
        uint32_t id = 0; int nloc = 0;
        for (int p = 0; p < 6; p++) {
            int lab = 2 * (frameElems[n][p / 2 + 1] - 1) + (p & 1);
            int g = s.blk[lab];
            int loc = s.lmap[n][g];
            if (loc < 0) { loc = nloc++; s.lmap[n][g] = loc; }
            id = LV.fc[p][id] + loc;
        }
        s.fid[n] = id; s.fnloc[n] = nloc;
        s.fb[n] = std::min(pm(6, id), s.NR);
        s.sumB += s.fb[n];
    }
}

struct Undo { uint32_t fid[7]; uint32_t fb[7]; uint8_t fnloc[7]; bool newloc[7]; uint64_t sumB; int K; };

// place label t into block c; returns false if the node is pruned (state is restored in that case)
static inline bool place(State &s, int t, int c, Undo &u) {
    u.sumB = s.sumB; u.K = s.K;
    bool over = false;
    uint64_t sum = s.sumB;
    for (int q = 0; q < 7; q++) {
        int n = framesOf[t][q], p = posOf[t][q];
        u.fid[q] = s.fid[n]; u.fb[q] = s.fb[n]; u.fnloc[q] = s.fnloc[n];
        int loc = s.lmap[n][c];
        u.newloc[q] = loc < 0;
        if (loc < 0) { loc = s.fnloc[n]++; s.lmap[n][c] = loc; }
        uint32_t id = LV.fc[p][s.fid[n]] + loc;
        s.fid[n] = id;
        uint32_t ub = pm(p + 1, id);
        if (p + 1 == NL3 && ub > s.NR) over = true;      // a completed frame beats the root: other root covers it
        uint32_t b = std::min(ub, s.NR);
        sum += b; sum -= s.fb[n];
        s.fb[n] = b;
    }
    s.sumB = sum; s.blk[t] = c; if (c == s.K) s.K++;
    s.bv[c] += COV4[t];
    return !over && sum > PRUNE + s.corr;                 // s.corr is the parent's correction, valid for the child
}
static inline void unplace(State &s, int t, int c, const Undo &u) {
    for (int q = 0; q < 7; q++) {
        int n = framesOf[t][q];
        s.fid[n] = u.fid[q]; s.fb[n] = u.fb[q]; s.fnloc[n] = u.fnloc[q];
        if (u.newloc[q]) s.lmap[n][c] = -1;
    }
    s.sumB = u.sumB; s.K = u.K;
    s.bv[c] -= COV4[t];
}

static inline uint32_t max16(uint64_t v) {
    uint8_t a = MAX16[v & 65535], b = MAX16[v >> 16 & 65535], c = MAX16[v >> 32 & 65535], d = MAX16[v >> 48];
    uint8_t m = a > b ? a : b, m2 = c > d ? c : d; return m > m2 ? m : m2;
}
// exact N30 = 2^30 * E max_x (number of kept labels covering x)
static uint64_t exactN30(const uint8_t *blk, int K) {
    uint64_t bv[NL4]; memset(bv, 0, sizeof(uint64_t) * K);
    for (int i = 0; i < NL4; i++) bv[blk[i]] += COV4[i];
    uint64_t v = 0, total = 0; uint32_t gray = 0;
    for (uint32_t x = 1; x < (1u << K); x++) {
        int bit = __builtin_ctz(x); gray ^= 1u << bit;
        if (gray >> bit & 1) v += bv[bit]; else v -= bv[bit];
        total += max16(v);
    }
    return total << (NL4 - K);
}

// floor(8192 * omega) at a node with `placed` labels placed (placed even: all placed labels are complete pairs)
static inline uint64_t refinedCorr(const State &s, int placed) {
    int K = s.K; if (K > KMAXR) return s.corr;
    uint16_t d[NL4]; memset(d, 0, sizeof(uint16_t) * K);
    for (int a = 1; a <= placed / 2; a++) { d[s.blk[2 * (a - 1)]] ^= 1u << (a - 1); d[s.blk[2 * (a - 1) + 1]] ^= 1u << (a - 1); }
    uint32_t D = 0; uint64_t S = 0;
    for (uint32_t x = 1; x < (1u << K); x++) { D ^= d[__builtin_ctz(x)]; S += VAL[D]; }
    return (S << 13) >> K;
}
// after a successful place() that brought the number of placed labels to p: update the refined correction.
// Returns false if the node is discarded; `saved` receives the previous correction (restore with s.corr = saved).
static inline bool enterRefined(State &s, int p, uint64_t &saved, Stats &st) {
    saved = s.corr;
    if (!REFINED || (p & 1)) return true;
    st.rtried[p]++;
    uint64_t c = refinedCorr(s, p);
    if (c > s.corr) s.corr = c;
    if (s.sumB <= PRUNE + s.corr) { st.rpruned[p]++; s.corr = saved; return false; }
    return true;
}

// direct bound at a node with `placed` labels placed; true = every completion has H_4 <= FLOOR/13440
static inline bool directPrune(const State &s, int placed) {
    int K = s.K; uint64_t v = 0, total = 0; uint32_t gray = 0;
    for (uint32_t x = 1; x < (1u << K); x++) {
        int bit = __builtin_ctz(x); gray ^= 1u << bit;
        if (gray >> bit & 1) v += s.bv[bit]; else v -= s.bv[bit];
        total += max16(v);
    }
    int rem = NL4 - placed; uint64_t R4 = 3 * (uint64_t)(rem / 2) + 2 * (uint64_t)(rem & 1);   // 4 * residual
    return 112 * (4 * total + (R4 << K)) <= (FLOOR << K);     // 13440 H_4 <= 448 (total/2^K + R4/4)
}

static inline int lowBlock(const State &s, int t) {
    if (!KERNEL || t == NL3) return 0;
    return std::min(s.g0, s.KR);
}

static void dfs(State &s, int t, Stats &st) {
    if (t == NL4) {
        st.leaves++;
        uint64_t N30 = exactN30(s.blk, s.K);
        // self-check of the refined inequality on every complete partition reached: 13440 H_4 <= (sumB - 8192 omega)/256
        if (N30 * 448 * 256 > ((s.sumB - s.corr) << 30)) st.refViol++;
        st.hist[N30]++;
        if (N30 > st.best) { st.best = N30; st.bestCount = 1; } else if (N30 == st.best) st.bestCount++;
        { uint64_t &e = st.env[s.sumB]; if (N30 > e) e = N30; }
        if (st.dump && (DUMPSTRICT ? N30 * 448 > DUMP448 : N30 * 448 >= DUMP448)) {
            st.dumped++;
            fprintf(st.dump, "%llu %d %llu", (unsigned long long)N30, s.K, (unsigned long long)s.sumB);
            for (int i = 0; i < NL4; i++) fprintf(st.dump, " %d", s.blk[i]);
            fprintf(st.dump, "\n");
        }
        return;
    }
    Undo u;
    int lo = lowBlock(s, t);
    for (int c = lo; c <= s.K; c++) {
        if (NOCOMP && (t & 1) && c == s.blk[t - 1]) continue;
        st.nodes++;
        if (t == NL3) s.g0 = c;
        uint64_t savedCorr = s.corr;
        if (place(s, t, c, u) && enterRefined(s, t + 1, savedCorr, st)) {
            st.at[t + 1]++;
            bool cut = false;
            if ((DMASK >> (t + 1) & 1) && s.K <= KMAXD) { st.dtried[t + 1]++; cut = directPrune(s, t + 1); if (cut) st.dpruned[t + 1]++; }
            if (!cut) dfs(s, t + 1, st);
            s.corr = savedCorr;
        }
        unplace(s, t, c, u);
    }
}

struct Task { int root; uint8_t c[8]; };
static std::vector<Task> tasks;
static void genTasks(State &s, int t, int root, uint8_t *c, Stats &st) {
    if (t == NL3 + TDEPTH) { Task k; k.root = root; memcpy(k.c, c, 8); tasks.push_back(k); return; }
    Undo u;
    int lo = lowBlock(s, t);
    for (int b = lo; b <= s.K; b++) {
        if (NOCOMP && (t & 1) && b == s.blk[t - 1]) continue;
        st.nodes++;
        if (t == NL3) s.g0 = b;
        c[t - NL3] = b;
        uint64_t savedCorr = s.corr;
        if (place(s, t, b, u) && enterRefined(s, t + 1, savedCorr, st)) { genTasks(s, t + 1, root, c, st); s.corr = savedCorr; }
        unplace(s, t, b, u);
    }
}

static std::atomic<size_t> nextTask(0);
static std::mutex mtx;
static void worker(int id, Stats *st, const std::string &dumpPrefix) {
    if (!dumpPrefix.empty()) { std::string fn = dumpPrefix + "." + std::to_string(id); st->dump = fopen(fn.c_str(), "w");
        if (!st->dump) { fprintf(stderr, "cannot open dump file %s: stopped\n", fn.c_str()); fflush(stderr); quick_exit(2); } }   // revision 2
    State s;
    for (;;) {
        size_t i = nextTask.fetch_add(1);
        if (i >= tasks.size()) break;
        if (SMOD && (i < SFROM || i % SMOD != SRES)) continue;
        const Task &k = tasks[i];
        initRoot(s, roots[k.root]);
        Undo u; bool ok = true;
        for (int d = 0; d < TDEPTH && ok; d++) { if (d == 0) s.g0 = k.c[0]; uint64_t sv; ok = place(s, NL3 + d, k.c[d], u) && enterRefined(s, NL3 + d + 1, sv, *st); }
        if (!ok) { fprintf(stderr, "task replay inconsistent\n"); exit(1); }
        dfs(s, NL3 + TDEPTH, *st);
        if ((i + 1) % 5000 == 0) { std::lock_guard<std::mutex> g(mtx); fprintf(stderr, "task %zu / %zu\n", i + 1, tasks.size()); }
    }
    if (st->dump && (ferror(st->dump) | fclose(st->dump))) { fprintf(stderr, "write error on a dump file: stopped\n"); fflush(stderr); quick_exit(2); }   // revision 2
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: d4bb scores.bin orbits.txt L [threads] [-kernel] [-nocomp] [-dump prefix t] [-eval file]\n"); return 1; }
    int L = atoi(argv[3]); int nth = 4; std::string dumpPrefix, evalFile, envFile; long dumpT = -1;
    for (int i = 4; i < argc; i++) {
        std::string a = argv[i];
        if (a == "-kernel") KERNEL = true; else if (a == "-nocomp") NOCOMP = true;
        else if (a == "-dump") { dumpPrefix = argv[++i]; dumpT = atol(argv[++i]); }
        else if (a == "-dumpgt") { dumpPrefix = argv[++i]; dumpT = atol(argv[++i]); DUMPSTRICT = true; }
        else if (a == "-env") envFile = argv[++i];
        else if (a == "-dmask") DMASK = (uint32_t)strtoul(argv[++i], nullptr, 16);
        else if (a == "-kmax") KMAXD = atoi(argv[++i]);
        else if (a == "-refined") REFINED = true;
        else if (a == "-phi") { REFINED = true; PHI = true; }
        else if (a == "-sample") { SMOD = atol(argv[++i]); SRES = atol(argv[++i]); SFROM = atol(argv[++i]); }
        else if (a == "-shard") { SMOD = atol(argv[++i]); SRES = atol(argv[++i]); SFROM = 0; SHARD = true; if (!SMOD || SRES >= SMOD) { fprintf(stderr, "bad shard\n"); return 1; } }
        else if (a == "-eval") evalFile = argv[++i];
        else { char *e; long v = strtol(argv[i], &e, 10);      // revision 2: the only bare argument is the thread count
            if (argv[i][0] == 0 || *e || v < 1 || v > 256) { fprintf(stderr, "unknown option or bad thread count: %s\n", argv[i]); return 2; }
            nth = (int)v; }
    }
    auto t0 = std::chrono::steady_clock::now();
    // ---- geometry
    for (int i = 0; i < NL4; i++) { int a = i / 2 + 1, b = i & 1; COV4[i] = 0; for (int x = 0; x < 16; x++) COV4[i] |= (uint64_t)((__builtin_popcount(a & x) & 1) ^ b) << (4 * x); }
    { uint64_t sum = 0; for (int i = 0; i < NL4; i++) sum += COV4[i]; if (sum != 0xFFFFFFFFFFFFFFFFULL) { fprintf(stderr, "cover check failed\n"); return 1; } }
    for (int v = 0; v < 65536; v++) { int m = 0; for (int l = 0; l < 4; l++) m = std::max(m, v >> (4 * l) & 15); MAX16[v] = m; }
    memset(nFramesOf, 0, sizeof nFramesOf);
    for (int n = 1; n <= NF; n++) {
        int r = 0;
        for (int a = 1; a < 16; a++) if ((__builtin_popcount(a & n) & 1) == 0) frameElems[n][++r] = a;
        if (r != 7) { fprintf(stderr, "frame size\n"); return 1; }
        for (int q = 1; q <= 7; q++) {       // Lemma: sorted subspace is linear in the rank
            int e = ((q & 1) ? frameElems[n][1] : 0) ^ ((q & 2) ? frameElems[n][2] : 0) ^ ((q & 4) ? frameElems[n][4] : 0);
            if (e != frameElems[n][q]) { fprintf(stderr, "sorted-subspace lemma fails\n"); return 1; }
        }
        if (n == ROOTN) { for (int q = 1; q <= 7; q++) if (frameElems[n][q] != q) { fprintf(stderr, "root frame\n"); return 1; } continue; }
        for (int q = 1; q <= 7; q++) if ((frameElems[n][q] < 8) != (q <= 3)) { fprintf(stderr, "frame/root intersection\n"); return 1; }
        for (int q = 4; q <= 7; q++) for (int b = 0; b < 2; b++) {
            int lab = 2 * (frameElems[n][q] - 1) + b;
            framesOf[lab][nFramesOf[lab]] = n; posOf[lab][nFramesOf[lab]] = 2 * (q - 1) + b; nFramesOf[lab]++;
        }
    }
    for (int t = NL3; t < NL4; t++) if (nFramesOf[t] != 7) { fprintf(stderr, "label incidence\n"); return 1; }
    { // each frame must receive its outside labels in canonical order when labels are placed in index order
        for (int n = 1; n <= NF; n++) { if (n == ROOTN) continue; int next = 6;
            for (int t = NL3; t < NL4; t++) for (int q = 0; q < 7; q++) if (framesOf[t][q] == n) { if (posOf[t][q] != next) { fprintf(stderr, "order\n"); return 1; } next++; }
            if (next != 14) { fprintf(stderr, "frame count\n"); return 1; } }
    }
    // ---- tables
    LV.build();
    SCORE = (uint32_t *)malloc(4 * BELL[NL3]);
    { FILE *f = fopen(argv[1], "rb"); if (!f || fread(SCORE, 4, BELL[NL3], f) != BELL[NL3]) { fprintf(stderr, "read scores failed\n"); return 1; } fclose(f); }
    for (int j = NL3 - 1; j >= 6; j--) {
        PM[j].resize(BELL[j]);
        for (uint64_t id = 0; id < BELL[j]; id++) {
            uint32_t f = LV.fc[j][id], m = 0; int k = LV.nb[j][id];
            for (int c = 0; c <= k; c++) m = std::max(m, pm(j + 1, f + c));
            PM[j][id] = m;
        }
    }
    uint32_t NMAX = 0; for (uint64_t id = 0; id < BELL[6]; id++) NMAX = std::max(NMAX, PM[6][id]);
    printf("d=3 maximum N14 = %u (= %g/896)\n", NMAX, NMAX / 256.0);
    if (NMAX != 82944) { fprintf(stderr, "unexpected d=3 maximum\n"); return 1; }
    PRUNE = 256ULL * (4860 - L); FLOOR = 4860 - L;
    // ---- roots
    {
        FILE *f = fopen(argv[2], "r"); if (!f) { fprintf(stderr, "orbits file\n"); return 1; }
        unsigned N; unsigned long long sz; uint64_t partsBelow = 0, allParts = 0;
        std::map<uint32_t, uint64_t> levelParts;
        while (fscanf(f, "%u %llu", &N, &sz) == 2) {
            Root r; r.N = N; r.orbit = sz; int k = 0;
            for (int i = 0; i < NL3; i++) { int v; if (fscanf(f, "%d", &v) != 1) return 1; r.rgs[i] = v; k = std::max(k, v + 1); }
            r.K = k; allParts += sz; levelParts[N] += sz;
            bool comp = false; for (int a = 0; a < 7; a++) if (r.rgs[2 * a] == r.rgs[2 * a + 1]) comp = true;
            if (15ULL * (NMAX - N) < 256ULL * L) { partsBelow += sz; if (!(NOCOMP && comp)) roots.push_back(r); }
        }
        fclose(f);
        // completeness of the root list: the orbit file must contain every d=3 partition with 15*(NMAX-N) < 256*L
        uint64_t need = 0; uint32_t lowestLevel = 0xFFFFFFFFu;
        for (uint64_t i = 0; i < BELL[NL3]; i++) if (15ULL * (NMAX - SCORE[i]) < 256ULL * L) { need++; lowestLevel = std::min(lowestLevel, SCORE[i]); }
        printf("L = %d: prune when sum of 15 frame bounds <= %llu; target (4860-L)/13440 = %d/13440\n", L, (unsigned long long)PRUNE, 4860 - L);
        printf("d=3 partitions with 15*loss < L: %llu in table, %llu in orbit file (lowest root level N14 = %u); roots used: %zu%s\n",
               (unsigned long long)need, (unsigned long long)partsBelow, lowestLevel, roots.size(), NOCOMP ? " (complement-free only)" : "");
        if (need != partsBelow) { fprintf(stderr, "root list incomplete\n"); return 1; }
    }
    if (!evalFile.empty()) {   // exact evaluation of given partitions (30 block ids per line)
        FILE *f = fopen(evalFile.c_str(), "r"); int v;
        for (;;) { uint8_t blk[NL4]; int8_t m[64]; memset(m, -1, sizeof m); int k = 0, i;
            for (i = 0; i < NL4 && fscanf(f, "%d", &v) == 1; i++) { if (m[v] < 0) m[v] = k++; blk[i] = m[v]; }
            if (i < NL4) break;
            uint64_t N30 = exactN30(blk, k);
            printf("eval: blocks %d  N30 = %llu  H4 = N30/(30*2^30) = %.9f  = %.4f/13440\n", k, (unsigned long long)N30, N30 / (30.0 * (1 << 30)), N30 * 448.0 / (1 << 30)); }
        fclose(f); return 0;
    }
    if (dumpT >= 0) DUMP448 = (uint64_t)dumpT << 30;
    // ---- tasks
    Stats st0; State s; uint8_t c[8];
    int phi[8] = {0, 1, 2, 2, 2, 2, 2, 2};
    if (PHI) {   // exact minimum of osc over all functions sum_a f(a) chi_a on F_2^3 with f in {-1,0,1}^7 and |supp f| = s
        int mn[8]; for (int s = 0; s < 8; s++) mn[s] = 99;
        for (int code = 0; code < 2187; code++) { int f[8], c = code, s = 0; for (int a = 1; a < 8; a++) { f[a] = c % 3 - 1; c /= 3; s += f[a] != 0; }
            int hi = -99, lo = 99; for (int x = 0; x < 8; x++) { int g = 0; for (int a = 1; a < 8; a++) g += (__builtin_popcount(a & x) & 1) ? -f[a] : f[a]; hi = std::max(hi, g); lo = std::min(lo, g); }
            if ((hi - lo) & 1) { fprintf(stderr, "odd range\n"); return 1; } mn[s] = std::min(mn[s], (hi - lo) / 2); }
        for (int s = 0; s < 8; s++) { phi[s] = mn[s]; if (s && phi[s] < phi[s - 1]) { fprintf(stderr, "phi not monotone\n"); return 1; } }
    }
    printf("phi = %d %d %d %d %d %d %d %d\n", phi[0], phi[1], phi[2], phi[3], phi[4], phi[5], phi[6], phi[7]);
    for (int D = 0; D < 32768; D++) { int v = 99; for (int n = 1; n <= NF; n++) { int k = 0; for (int q = 1; q <= 7; q++) k += D >> (frameElems[n][q] - 1) & 1; v = std::min(v, phi[k]); } VAL[D] = v; }
    for (size_t r = 0; r < roots.size(); r++) { initRoot(s, roots[r]); uint64_t sv; if (s.sumB > PRUNE && enterRefined(s, NL3, sv, st0)) genTasks(s, NL3, (int)r, c, st0); }
    printf("tasks: %zu (depth %d), threads %d, kernel symmetry %s\n", tasks.size(), TDEPTH, nth, KERNEL ? "on" : "off");
    printf("task-generation nodes: %llu\n", (unsigned long long)st0.nodes);
    printf("d4list revision 2 (revision 1 plus strict options, a hard stop on dump file errors, and this line and the complete table of written values in the log)\n");
    if (dumpT >= 0) printf("dump: complete partitions with 13440*H_4 %s %ld are written to %s.<thread>, threads %d\n", DUMPSTRICT ? ">" : ">=", dumpT, dumpPrefix.c_str(), nth);
    else printf("dump: off\n");
    fflush(stdout);
    std::vector<Stats> st(nth); std::vector<std::thread> th;
    for (int i = 0; i < nth; i++) th.emplace_back(worker, i, &st[i], dumpPrefix);
    for (auto &t : th) t.join();
    Stats tot = st0;
    for (auto &x : st) { tot.nodes += x.nodes; tot.leaves += x.leaves; tot.refViol += x.refViol; tot.dumped += x.dumped;
        for (int p = 0; p <= NL4; p++) { tot.at[p] += x.at[p]; tot.dtried[p] += x.dtried[p]; tot.dpruned[p] += x.dpruned[p]; tot.rtried[p] += x.rtried[p]; tot.rpruned[p] += x.rpruned[p]; } for (auto &kv : x.hist) tot.hist[kv.first] += kv.second;
        for (auto &kv : x.env) { uint64_t &e = tot.env[kv.first]; if (kv.second > e) e = kv.second; } }
    if (!envFile.empty()) {   // envelope: for each exact frame loss (units 1/896, = (15*82944 - sum)/256) the largest exact H4
        FILE *e = fopen(envFile.c_str(), "w");
        fprintf(e, "# frame_bound_sum  frame_loss_x256  max_N30  max_H4_x13440\n");
        for (auto it = tot.env.rbegin(); it != tot.env.rend(); ++it)
            fprintf(e, "%llu %llu %llu %.6f\n", (unsigned long long)it->first, (unsigned long long)(15ULL * 82944 - it->first), (unsigned long long)it->second, it->second * 448.0 / (1 << 30));
        fclose(e);
    }
    { FILE *h = fopen((!envFile.empty() ? envFile + ".values" : !dumpPrefix.empty() ? dumpPrefix + ".values" : std::string("d4_values.txt")).c_str(), "w");   // revision 2: next to the dump
      if (!h) { fprintf(stderr, "cannot write the values file\n"); return 2; }
      for (auto it = tot.hist.rbegin(); it != tot.hist.rend(); ++it) fprintf(h, "%llu %.6f %llu\n", (unsigned long long)it->first, it->first * 448.0 / (1 << 30), (unsigned long long)it->second);
      fclose(h); }
    if (SHARD) printf("SHARD %zu of %zu (tasks i with i mod %zu == %zu): complete only together with the other shards\n", SRES, SMOD, SMOD, SRES);
    else if (SMOD) printf("SAMPLE RUN (tasks i >= %zu with i mod %zu == %zu): NOT A COMPLETE SEARCH\n", SFROM, SMOD, SRES);
    printf("direct bound: floor F = %llu, depth mask 0x%x, max blocks %d\n", (unsigned long long)FLOOR, DMASK, KMAXD);
    printf("refined frame bound: %s; leaves violating the refined inequality (must be 0): %llu; leaves written: %llu\n", REFINED ? "on" : "off", (unsigned long long)tot.refViol, (unsigned long long)tot.dumped);
    printf("depth profile (labels placed: nodes kept after frame/refined tests | refined tried, pruned | direct tried, pruned):\n");
    for (int p = NL3; p <= NL4; p++) printf("  %d: %llu | %llu %llu | %llu %llu\n", p, (unsigned long long)tot.at[p], (unsigned long long)tot.rtried[p], (unsigned long long)tot.rpruned[p], (unsigned long long)tot.dtried[p], (unsigned long long)tot.dpruned[p]);
    printf("nodes (placements tried): %llu\nleaves (complete partitions with frame-bound sum > %llu): %llu\n", (unsigned long long)tot.nodes, (unsigned long long)PRUNE, (unsigned long long)tot.leaves);
    printf("distinct exact values among leaves: %zu; top values (N30, H4*13440, count):\n", tot.hist.size());
    int shown = 0;
    for (auto it = tot.hist.rbegin(); it != tot.hist.rend() && (shown < 25 || (dumpT >= 0 && (DUMPSTRICT ? it->first * 448 > DUMP448 : it->first * 448 >= DUMP448))); ++it, ++shown)   // revision 2: every written value
        printf("  %llu  %.6f  %llu\n", (unsigned long long)it->first, it->first * 448.0 / (1 << 30), (unsigned long long)it->second);
    uint64_t best = tot.hist.empty() ? 0 : tot.hist.rbegin()->first;
    // exact comparison of best leaf with the frame-bound target: best/(30*2^30) vs (4860-L)/13440
    uint64_t lhs = best * 448, rhs = (uint64_t)(4860 - L) << 30;
    printf("best leaf: N30 = %llu, i.e. H4 = %llu/(30*2^30); target T_L = %d/13440; best leaf %s T_L\n", (unsigned long long)best, (unsigned long long)best, 4860 - L, lhs < rhs ? "<" : lhs == rhs ? "==" : ">");
    printf("RESULT: max H4 <= max(T_L, best leaf) = %s\n", lhs <= rhs ? "T_L" : "best leaf");
    printf("elapsed %.1f s\n", std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count());
    return 0;
}
