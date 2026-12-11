// d5glue.cpp : upper bound search for max H_5 by gluing listed d=4 partitions on hyperplanes.
//
// Claim certified by a full run with parameters (tau = p/q, list L with floor f), all in units 1/13440:
//   every pair-free partition P of the 62 labels of the d=5 affine instance has H_5(P) <= tau,
//   provided the run reports no complete partition with exact H_5 > tau.
// (Pair-free is WLOG: splitting a block containing (a,0),(a,1) never decreases the value.)
//
// Notation.  Hyperplane T_w = {a : a.w = 0}, w = 1..31 (15 coefficient vectors, 30 labels); T_16 = {a<16}.
// h_T = 13440*H_4(P|T), stored as N4 = 2^30 * E max count (h = 448*N4/2^30).  Phi_5 = E_eps max_x T_eps(x),
// 13440*H_5 = 3360 + (1680/31)*Phi_5.  Hyperplane average: 31*13440*H_5 <= sum_T h_T.
//
// Rules used (proofs in solvers/README.md):
//  (G1) root: if H_5(P) > tau some hyperplane has h > tau >= f; by G_5 it is T_16 with P|T_16 an orbit
//       representative of the list, and h_T <= h_16 for all T.
//  (G2) second hyperplane: let T_1 be a best hyperplane among the other 30; the kernel (32 elements fixing
//       every label of T_16) lets us assume 16 in T_1 and normalise P|T_1 by the 16 kernel elements
//       preserving T_1.  30*h_1 + h_16 > 31*tau, so P|T_1 is a list member; all other h_T <= h_1.
//  (G3) single-hyperplane rule: at a node with complete hyperplanes C (exact values) and incomplete ones I
//       with valid caps, every T in I satisfies h_T > cap_T - (sum_C h + sum_I cap - 31*tau).  So either
//       P|T is a list member consistent with the placed labels, within its clamp and above that bound
//       (finitely many candidates, each placed in all ways), or h_T <= f (then T is clamped at f).  The T with
//       the fewest options is branched on.  When every incomplete hyperplane is clamped at f, the two labels
//       of one unplaced coefficient vector are placed in all possible ways.
//  (G7) refined hyperplane average (structure/notes-limits-and-solvers.md B3): with osc_T(U) = max - min of the
//       count of kept labels of T over the points,  sum_T h_T >= 31*13440*H_5 + 224 * E_U min_T osc_T(U).
//       Monotonicity: for a subspace W of T, osc_T(U) >= osc_W(U) (the view of W is an average of the view of T).
//       So at a node E_U min_T osc_T(U) >= E_eps min_T max{osc_W(eps) : W complete hyperplane or complete frame, W in T},
//       which only depends on the placed labels (eps = signs of the existing blocks).
//       Also osc_T(U) >= ceil(sqrt(|D(U) n T|)), D(U) = {a : exactly one of (a,0),(a,1) kept} (variance of the count
//       on the 16 points of T is |D n T|/4, and a zero-mean function with values in [lo,hi] has variance <= -lo*hi);
//       D restricted to the fully placed a only grows under completion.
//  (G8) an incomplete hyperplane without list member is also capped by its direct bound
//       Phi_4 <= Phi_4(placed part) + #{a in T not fully placed}.
//  (G4) cap of an incomplete hyperplane: min(clamp, value of the best list member consistent with the
//       placed labels, or f if there is none).
//  (G5) complete hyperplanes are scored exactly; complete partitions are scored exactly.
//  (G6) direct bound (few coefficient vectors left): Phi_5 <= Phi(placed) + #{a not fully placed}.
//  (G9)-(G13): additive penalty bound, direct mode, coefficient Gamma, stabiliser of the root, restricted placements
//       (see the comments at penBound, directSolve, buildRoot and README).
//  (G14) weighted split bound at pair-root nodes (reductions/split-bound.md; functions splitEll, splitEval, splitCut).
//  List mode (option listmode): every leaf with K > tau is written to <outprefix>.above; the run then certifies that
//       every pair-free partition with K > tau is equivalent under G_5 to a listed leaf (orbit reduction: d5orbits.cpp).
//  (TB) v7, option topclose (list mode): a node of direct mode that is top-complete is closed; the run then certifies that every
//       pair-free partition with K > tau is top-blind or equivalent under G_5 to a listed leaf (see "closing rules of pattern type").
//
//  (PC) v7.2, option piece=p/P (list mode): of every root that the run processes only the first-level tasks (pair roots, rule (G2)) with
//       index = p mod P are searched; the index is the position in the task list of the root, which depends on the root and the d=4
//       list only.  The searches below different pair roots share nothing but counters, so the P pieces of a shard together
//       search exactly what the run without the option searches: the union of their leaf files and of their closed nodes are those of
//       the plain run, and every per-root counter is the sum over the pieces.  One piece alone certifies nothing about its shard;
//       its log says so (header token piece=p/P, last line), and the checkers refuse it until all pieces are assembled.
//       The loop over the first-level tasks hands them out one at a time (schedule(dynamic, 1); v7: chunks of 8), which changes no output.
//       tasktimes: side file <outprefix>.tasks with the seconds of the first-level tasks; it has no influence on the search.
//  (HP) v7.3: a thread that has no first-level task left takes children of direct-mode nodes of the threads that are still busy.
//       At a direct-mode node the children (placements of one free coefficient vector) are searched independently of each other:
//       directSolve(child) reads the child's labels and constants and writes counters, leaf lines and closed-node lines of the
//       searcher of the thread that runs it.  All outputs of a root are sums or unions over the threads, so which thread searches
//       which child changes none of them.  A child is handed over only while idle threads outnumber the children already waiting,
//       and only at nodes with at least HELP_MINFREE free vectors; every first-level task waits for the children it handed over
//       (taskgroup).  Not used with planted tests, topcount and directtest; switched off by the option nohelp.  helpmin=K sets
//       HELP_MINFREE; helptest (for tests) hands children over whether or not a thread is idle.
//
// Options: shard=i/n roots=a-b piece=p/P tasktimes nohelp helpmin=K pen=R penquick=Q penmaxm=M directf=F dpen=R gamma=n/d listmode leafcheck topclose closednodes
//          switches that restore older behaviour: nostab nog13 nosplit v4order splitnoframes splitmaxm=M ceilsqrt
//          tests: eval= pen2= plant= plantfile= plantjobs= directtest= splitvec= splitcheck= topcount
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
#include <sys/wait.h>
#include <unistd.h>
using namespace std;
typedef uint64_t u64; typedef uint8_t u8; typedef __int128 i128;
static inline int LB(int a, int b) { return 2 * (a - 1) + b; }
static int dec(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }
static char enc(int v) { return v < 10 ? '0' + v : 'a' + v - 10; }
[[noreturn]] static void fatal(const char *msg) { fprintf(stderr, "FATAL: %s\n", msg); fflush(stderr); exit(99); }

// ---------------- geometry ----------------
static int hypA[32][16]; static u8 gl[32][30]; static int8_t loc[32][62];
static __m256i chi5v[62]; static __m128i chi4v[30];
static int planeIdx[256];
static __m512i permX[32], chi5w[62];   // epi16 lanes: index vector of x -> x^t ; label vectors
static uint32_t hypMask[32];           // bit a set iff a in T_t
static int frameReps[32][15];          // representatives t2 of the 15 classes {t2, t2^t}, t2 not in {0,t}
// PHI[s] = min over |S| >= s of mosc(S) (exact table, osctab.cpp); CEILSQRT is the weaker closed form.
static const u8 CEILSQRT[16] = {0, 1, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4};
static const u8 PHI[16] = {0, 1, 2, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4};
static const u8 *OSCTAB = PHI;
// ---------------- d=4 symmetry data ----------------
static vector<array<u8, 14>> h14inv;   // G_3: inverse perm on the 14 frame labels
static vector<array<u8, 30>> hlift;    // G_3 lifted to the 30 labels (forward)
static array<u8, 30> psi[16], ker[16]; // forward perms: frame v -> {a<8}; kernel elements
// ---------------- thresholds ----------------
static long long TP, TQ, FP, FQ;       // tau = TP/TQ, floor = FP/FQ  (units 1/13440)
static u64 FloorCap;                   // largest N4 with 448*N4/2^30 <= floor
static i128 SUMRHS;                    // 31 * TP * 2^30 ; test  (sum N4) * 448 * TQ > SUMRHS
static inline bool sumExceeds(i128 sumN4) { return sumN4 * 448 * TQ > SUMRHS; }
// Oscillation coefficient Gamma = GAMN/GAMD (default 224: the refined hyperplane average for H_5).  With Gamma > 224 the run bounds
// K(Q) = 13440*H_5(Q) - ((Gamma-224)/31)*omega_5(Q) instead of 13440*H_5(Q)  (reductions/d6-feasibility.md); omega_5 = E min_T osc_T.
static long long GAMN = 224, GAMD = 1;
// K > tau ?  for Phi_5 <= (Ssum + resid*2^m)/2^m and omega_5 >= oscW/(16*2^oscM)   (exact when both are exact)
static inline bool kExceeds(u64 Ssum, int m, int resid, u64 oscW, int oscM) {
    if (m > 34 || oscM > 34) fatal("kExceeds: too many blocks");
    i128 lhs = (((i128)1680 * TQ * GAMD * 16) * ((i128)Ssum + ((i128)resid << m))) << oscM;
    i128 rhs = ((((i128)31 * (TP - 3360 * TQ) * GAMD * 16) << m) << oscM) + (((i128)(GAMN - 224 * GAMD) * TQ * (i128)oscW) << m);
    return lhs > rhs;
}
// threshold for the penalty bound: prune iff N*B <= A*K*W
static inline void penThresh(u64 oscW, int oscM, i128 &A, i128 &B) {
    if (oscM > 34) fatal("penThresh: too many blocks");
    A = (((i128)31 * (TP - 3360 * TQ) * GAMD * 16) << oscM) + (i128)(GAMN - 224 * GAMD) * TQ * (i128)oscW; B = ((i128)1680 * TQ * GAMD * 16) << oscM; }

// ---------------- planted-solution test (option plant=<62 characters>) ----------------
// Omega = all images P' of the planted partition under G_5 with P'|T_16 = the root representative and T_16 a best hyperplane.
// The search is restricted to nodes consistent with some member of Omega (labels and clamps); any pruning of such a node by a
// bound, and any branching step that loses a member, is a fatal error.  Every orbit of the kernel K_5 must reach a leaf.
static bool PLANT = false, PLANT_NONE = false;   // PLANT_NONE: the planted partition is not above tau; the guided run must report no leaf
static FILE *FLOG = nullptr; static long LEAFLINES = 0, LEAFCAP = 20000;
// List mode (option listmode): every leaf with K > tau is written, without any cap, to <outprefix>.above as
//   A <root index> <partition, 62 characters> <S5> <m> <oscW> <oscM>      (Phi_5 = S5/2^m, omega_5 = oscW/(16*2^oscM), exact)
// The run then certifies: every pair-free partition with K > tau is equivalent under G_5 to one of the listed leaves.
static bool LISTMODE = false;
static int PIECE_I = 0, PIECE_N = 1;   // piece=p/P (v7.2): only the first-level tasks with index = p mod P of every root; 0/1 = all
struct Searcher;
static bool HELP = true;                       // (HP) v7.3; option nohelp
static int HELP_MINFREE = 3;                   // children are handed over at nodes with at least this many free vectors (option helpmin=K, 1 <= K <= 8)
static bool HELP_TEST = false;                 // option helptest (tests): hand over whenever fewer than 64 children wait, idle threads or not
static Searcher *TEAM = nullptr;               // searchers of the threads of the current root (null: no handing over)
static std::atomic<int> HELP_IDLE{0};          // threads without a first-level task that are not running a handed-over child
static std::atomic<int> HELP_PENDING{0};       // children handed over and not yet started
static std::atomic<unsigned long long> HELP_GIVEN{0};   // children handed over at this root (statistics, side file only)
static char HELP_FLAG[1024];                   // per thread: 1 while the thread counts as idle
static bool TASKTIMES = false;          // tasktimes (v7.2): <outprefix>.tasks gets the seconds of every first-level task of at least one second and a line per root
// The leaves of a root are written in blocks while the root is searched: a thread that holds LISTFLUSH leaves appends them to the
// file (ABOVE_FILE, lines of the root ABOVE_ROOT); the rest is written when the root ends.  Output only: the set of leaf lines of
// a root is the same for every LISTFLUSH; their order inside a root is not fixed (it never was: it depends on the thread schedule).
static FILE *ABOVE_FILE = nullptr; static size_t ABOVE_ROOT = 0, LISTFLUSH = 65536;
// ---------------- closing rules of pattern type (v7; README, Section 11) ----------------
// A pattern rule is a test on a node (blk[c] = block of label c, -1 = free label) with the property
//   (P) if the test is positive at a node, every completion of the node (a partition of the 62 labels in which two placed labels
//       share a block iff they share a block of the node) lies in a class of partitions that is invariant under G_5;
//       a positive test needs at least 48 placed labels.
// With a rule switched on, a node of direct mode with a positive test is closed: no children, nothing scored, nothing recorded.
// A complete partition is a node without free vectors, so a complete partition with the pattern is not recorded.  The run then
// certifies: every pair-free partition with K > tau lies in the class of a rule that is switched on, or is equivalent under G_5 to
// a leaf written to the .above file.  Nothing else in the search changes (a node without the pattern is treated as before).
// Rule "top" (option topclose; reductions/d6-shallow-addenda.md, Section 4.9): class = the top-blind partitions.
//   Plane pi = p + {0, u, v, u+v} of F_2^5 (1,240 planes = 155 direction planes x 8 cosets).  For a label (a,b):
//   alpha = a.u, beta = a.v, gamma = a.p + b;  class label of pi iff (alpha,beta) != (0,0);  class (alpha,beta,gamma): six classes of
//   8 labels;  type (alpha,beta).  The 7 vectors a with a.u = a.v = 0 are the sub-directions of pi (bit mask sub).
//   A node is TOP-COMPLETE for pi iff all 48 class labels are placed, the labels of each class lie in one block, and every block
//   that contains a class contains exactly two classes, of different types (the six classes then lie in exactly three blocks,
//   paired as in one of the 8 tops).  Every completion of such a node is top-blind for pi with that top (Lemma TB (a)).
// A further rule is one more test function, one more witness printer and one more entry of PRULES.
// topcount (diagnostic, pattern of rule "top"): nothing is closed, search and output are those of the plain list run; per root the
//   first top-complete nodes on every path, the complete partitions and the leaves above tau below them, and the leaves above
//   tau elsewhere (top-blind or not) are counted.
// Every closed node has the line
//   <tag of the rule> <root index> <free vectors> <witness> <node, 62 characters, '.' = free label>    (rule top: tag T, witness u v p)
// The log gives for every root the number of closed nodes and closeddig = the sum modulo 2^256 of the sha256 values of their lines
// (order-independent), and for the shard the line "CLOSED nodes=N digest=D".  Option closednodes: the lines of ALL closed nodes
// are written to <outprefix>.closed, so that a program that does not belong to this package can test every closed node.
// plantfile=FILE [plantjobs=J]: the first 62-character token of every line of FILE is run as a planted test in a child process
//   created after the list has been prepared (one thread, so that fork is safe); child i does exactly what a run with
//   plant=<partition i> and output prefix <outprefix>_<i> does.  The parent writes the verdicts to <outprefix>.plants.
struct TBPlane { int u, v, p; uint32_t sub; };
static vector<TBPlane> TBP;   // entries 8k .. 8k+7: the 8 cosets of the k-th direction plane
static void tbInit() {
    bool seen[32][32]; memset(seen, 0, sizeof seen); vector<pair<int, int>> U;
    for (int u = 1; u < 32; u++) for (int v = u + 1; v < 32; v++) { int w = u ^ v; if (seen[u][v]) continue;
        seen[u][v] = seen[v][u] = seen[u][w] = seen[w][u] = seen[v][w] = seen[w][v] = true; U.push_back({u, v}); }
    if (U.size() != 155) fatal("top rule: number of direction planes");
    for (auto &uv : U) { int u = uv.first, v = uv.second; uint32_t sub = 0; for (int a = 1; a < 32; a++) if (!__builtin_parity(a & u) && !__builtin_parity(a & v)) sub |= 1u << a;
        if (__builtin_popcount(sub) != 7) fatal("top rule: sub-directions"); bool used[32] = {false}; int cnt = 0;
        for (int p = 0; p < 32; p++) { if (used[p]) continue; used[p] = used[p ^ u] = used[p ^ v] = used[p ^ u ^ v] = true; TBP.push_back({u, v, p, sub}); cnt++; }
        if (cnt != 8) fatal("top rule: cosets"); }
    if (TBP.size() != 1240) fatal("top rule: number of planes");
}
// test of rule "top": index of a plane for which the node is top-complete, or -1
static int tbNode(const int8_t *blk) {
    uint32_t freeMask = 0; for (int a = 1; a < 32; a++) if (blk[LB(a, 0)] < 0 || blk[LB(a, 1)] < 0) freeMask |= 1u << a;
    for (size_t iu = 0; iu < 155; iu++) { if (freeMask & ~TBP[iu * 8].sub) continue;   // a class label of every plane with this direction plane is free
        for (int ip = 0; ip < 8; ip++) { const TBPlane &P = TBP[iu * 8 + ip]; int cb[8]; for (int i = 0; i < 8; i++) cb[i] = -1; bool ok = true;
            for (int a = 1; a < 32 && ok; a++) { int al = __builtin_parity(a & P.u), be = __builtin_parity(a & P.v); if (!al && !be) continue; int g0 = __builtin_parity(a & P.p);
                for (int b = 0; b < 2; b++) { int c = al * 4 + be * 2 + (g0 ^ b), k = blk[LB(a, b)]; if (k < 0) fatal("top rule: free class label"); if (cb[c] < 0) cb[c] = k; else if (cb[c] != k) { ok = false; break; } } }
            // cb[c] = block of the class c = (alpha beta gamma), c = 2..7; type = c >> 1.  Each class must share its block with exactly one other class, of another type.
            for (int i = 2; i < 8 && ok; i++) { int same = 0, partner = -1; for (int j = 2; j < 8; j++) if (j != i && cb[j] == cb[i]) { same++; partner = j; } if (same != 1 || (partner >> 1) == (i >> 1)) ok = false; }
            if (ok) return (int)(iu * 8 + ip); } }
    return -1;
}
static void tbWitness(int w, char *buf, size_t n) { snprintf(buf, n, "%d %d %d", TBP[w].u, TBP[w].v, TBP[w].p); }
struct PatternRule { const char *name; char tag; int (*test)(const int8_t *blk); void (*witness)(int w, char *buf, size_t n); bool on; };
static const int NPRULES = 1;
static PatternRule PRULES[NPRULES] = { {"top", 'T', tbNode, tbWitness, false} };
static bool ANYRULE = false, TOPCOUNT = false; static int PLANT_PAT = -1;   // PLANT_PAT: rule whose pattern the planted partition has (-1: none)
static bool CLOSEDNODES = false; static FILE *CLOSED_FILE = nullptr;
static string PLANTFILE, PLANTSTR; static int PLANTJOBS = 1;
// first rule that is switched on and positive at the node (its witness in *w), or -1
static inline int patternOf(const int8_t *blk, int *w) { for (int r = 0; r < NPRULES; r++) if (PRULES[r].on) { int x = PRULES[r].test(blk); if (x >= 0) { *w = x; return r; } } return -1; }
// SHA-256 (FIPS 180-4), output only: digest of the lines of the closed nodes
struct Sha256 { uint32_t h[8]; u8 buf[64]; u64 len = 0; size_t n = 0;
    Sha256() { static const uint32_t iv[8] = {0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au, 0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u}; memcpy(h, iv, sizeof h); }
    static uint32_t rotr(uint32_t x, int c) { return (x >> c) | (x << (32 - c)); }
    void block(const u8 *p) {
        static const uint32_t K[64] = {0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u, 0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u, 0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u, 0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
            0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu, 0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau, 0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u, 0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
            0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u, 0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u, 0xa2bfe8a1u, 0xa81a664bu, 0xc24b8b70u, 0xc76c51a3u, 0xd192e819u, 0xd6990624u, 0xf40e3585u, 0x106aa070u,
            0x19a4c116u, 0x1e376c08u, 0x2748774cu, 0x34b0bcb5u, 0x391c0cb3u, 0x4ed8aa4au, 0x5b9cca4fu, 0x682e6ff3u, 0x748f82eeu, 0x78a5636fu, 0x84c87814u, 0x8cc70208u, 0x90befffau, 0xa4506cebu, 0xbef9a3f7u, 0xc67178f2u};
        uint32_t w[64]; for (int i = 0; i < 16; i++) w[i] = (uint32_t)p[4 * i] << 24 | (uint32_t)p[4 * i + 1] << 16 | (uint32_t)p[4 * i + 2] << 8 | (uint32_t)p[4 * i + 3];
        for (int i = 16; i < 64; i++) { uint32_t s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >> 3), s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >> 10); w[i] = w[i - 16] + s0 + w[i - 7] + s1; }
        uint32_t a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], hh = h[7];
        for (int i = 0; i < 64; i++) { uint32_t t1 = hh + (rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i], t2 = (rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22)) + ((a & b) ^ (a & c) ^ (b & c)); hh = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2; }
        h[0] += a; h[1] += b; h[2] += c; h[3] += d; h[4] += e; h[5] += f; h[6] += g; h[7] += hh; }
    void update(const void *data, size_t l) { const u8 *p = (const u8 *)data; len += l; while (l) { size_t t = min(l, (size_t)64 - n); memcpy(buf + n, p, t); n += t; p += t; l -= t; if (n == 64) { block(buf); n = 0; } } }
    void finish() { u64 bits = len * 8; u8 pad = 0x80, z = 0; update(&pad, 1); while (n != 56) update(&z, 1); u8 lb[8]; for (int i = 0; i < 8; i++) lb[i] = (u8)(bits >> (56 - 8 * i)); update(lb, 8); }   // digest = h[0..7], big-endian
};
// acc += x modulo 2^256 (words big-endian: index 0 is the most significant)
static inline void add256(uint32_t *acc, const uint32_t *x) { u64 carry = 0; for (int i = 7; i >= 0; i--) { u64 t = (u64)acc[i] + x[i] + carry; acc[i] = (uint32_t)t; carry = t >> 32; } }
static string hex256(const uint32_t *x) { char s[65]; for (int i = 0; i < 8; i++) snprintf(s + 8 * i, 9, "%08x", x[i]); return string(s, 64); }
// line of a closed node: added to the digest acc; written to the .closed file with closednodes
static void closedRecord(int r, const int8_t *blk, int nfree, int w, uint32_t *acc) {
    char wb[64], line[256]; PRULES[r].witness(w, wb, sizeof wb);
    int l = snprintf(line, 160, "%c %zu %d %s ", PRULES[r].tag, ABOVE_ROOT, nfree, wb); for (int c = 0; c < 62; c++) line[l++] = blk[c] < 0 ? '.' : enc(blk[c]); line[l] = 0;
    Sha256 sh; sh.update(line, (size_t)l); sh.finish(); add256(acc, sh.h);
    if (CLOSEDNODES) {
        #pragma omp critical(closedfile)
        { fputs(line, CLOSED_FILE); fputc('\n', CLOSED_FILE); } }
}
struct Guide { vector<array<int8_t, 62>> P; vector<array<u64, 32>> h; vector<int> orbit; vector<char> found; int norbit = 0; map<string, vector<int>> byT1[16]; };
static Guide *GD = nullptr;
struct Entry { u64 N4; array<u8, 30> p; };
struct Cand { u64 N4; array<u8, 30> q; };
// G_4 = AGL(4,2) x swap as permutations of the 30 labels (forward: label c -> perm[c]); s = swap bit (needed for the lift to d=5)
struct G4 { u8 perm[30]; u8 s; };
static vector<G4> g4all;
static bool USE_STAB = true;   // (G12) second hyperplane up to the stabiliser of the root
static void buildG4() {
    for (int c0 = 1; c0 < 16; c0++) for (int c1 = 1; c1 < 16; c1++) for (int c2 = 1; c2 < 16; c2++) for (int c3 = 1; c3 < 16; c3++) {
        int M[16]; bool ok = true; for (int a = 1; a < 16; a++) { M[a] = ((a & 1) ? c0 : 0) ^ ((a & 2) ? c1 : 0) ^ ((a & 4) ? c2 : 0) ^ ((a & 8) ? c3 : 0); if (!M[a]) ok = false; } if (!ok) continue;
        for (int c = 0; c < 16; c++) for (int s = 0; s < 2; s++) { G4 g; g.s = (u8)s; for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) g.perm[LB(a, b)] = (u8)LB(M[a], b ^ __builtin_parity(M[a] & c) ^ s); g4all.push_back(g); } }
    if (g4all.size() != 645120) fatal("G_4");
}
// Candidates of a frame class are stored once, in "canonical coordinates" (restriction to the frame labels
// 0..13 equals the canonical G_3 representative).  A root whose frame pattern pi satisfies h(pi) = canon uses
// them through the relabelling j -> lift(h)(j).
struct Class { array<u8, 14> canon; int mc; vector<int> stab; vector<Entry> ent; vector<Cand> cands; vector<int> cand1, repOf; vector<pair<u64, int>> idx[14]; };
static bool candLess(const Cand &a, const Cand &b) { if (a.N4 != b.N4) return a.N4 > b.N4; return a.q < b.q; }
// index of the candidate (N4, q) in the sorted candidate list of a class, or -1
static map<u64, int> classOf; static vector<Class> classes;
static int findCand(const Class &C, u64 N4, const array<u8, 30> &q) { Cand key; key.N4 = N4; key.q = q; auto it = lower_bound(C.cands.begin(), C.cands.end(), key, candLess); if (it == C.cands.end() || it->N4 != N4 || it->q != q) return -1; return (int)(it - C.cands.begin()); }
static u64 key14(const u8 *s) { u64 k = 0; for (int i = 0; i < 14; i++) k = k << 4 | s[i]; return k; }

template <size_t N> static void rgsNorm(array<u8, N> &p) { int8_t ren[64]; memset(ren, -1, sizeof ren); int nx = 0; for (size_t i = 0; i < N; i++) { if (ren[p[i]] < 0) ren[p[i]] = nx++; p[i] = ren[p[i]]; } }
// canonical form of a 14-label partition under G_3; returns index of one minimising element
static int canon3(const u8 *part, array<u8, 14> &best) {
    memset(best.data(), 0xff, 14); int bh = -1;
    for (size_t h = 0; h < h14inv.size(); h++) {
        const u8 *inv = h14inv[h].data(); int8_t ren[16]; memset(ren, -1, sizeof ren); int nx = 0; u8 out[14]; int cmp = 0;
        for (int j = 0; j < 14; j++) { int b = part[inv[j]]; if (ren[b] < 0) ren[b] = nx++; out[j] = ren[b]; if (cmp == 0) { if (out[j] > best[j]) { cmp = 1; break; } if (out[j] < best[j]) cmp = -1; } }
        if (cmp < 0) { memcpy(best.data(), out, 14); bh = (int)h; }
    }
    return bh;
}
static void applyPerm(const array<u8, 30> &g, const array<u8, 30> &in, array<u8, 30> &out) { for (int c = 0; c < 30; c++) out[g[c]] = in[c]; }

struct RootData {
    array<u8, 30> r0; u64 N40; int m0;
    int cls[16]; u8 sig[16][30]; // class index (or -1) and relabelling local label -> canonical label, per frame v
    // stabiliser of r0 in G_4 (lifted to d=5): for element t and frame v, the image frame stabV[v][t] and the induced map
    // stabRho[v][t] from canonical labels of the class of v to canonical labels of the class of the image frame
    int nstab = 0; vector<u8> stabV[16]; vector<array<u8, 30>> stabRho[16];
    const vector<Cand> &cands(int v) const { static const vector<Cand> empty; return cls[v] < 0 ? empty : classes[cls[v]].cands; }
};
static u64 key22(const u8 *ids, int mask) {
    int8_t ren[64]; memset(ren, -1, sizeof ren); int nx = 0;
    for (int j = 0; j < 14; j++) if (ren[ids[j]] < 0) ren[ids[j]] = nx++;
    u64 key = 0;
    for (int j = 14; j < 30; j++) if (mask >> (j / 2 - 7) & 1) { int id = ids[j]; if (ren[id] < 0) ren[id] = nx++; key = key << 5 | ren[id]; }
    return key;
}
static void buildClass(Class &C) {
    vector<Cand> all, one;
    for (const Entry &E : C.ent) for (int st : C.stab) { array<u8, 30> E1; applyPerm(hlift[st], E.p, E1);
        for (int k = 0; k < 16; k++) { Cand c; c.N4 = E.N4; applyPerm(ker[k], E1, c.q); rgsNorm(c.q);
            if (memcmp(c.q.data(), C.canon.data(), 14)) fatal("candidate does not restrict to the canonical frame pattern");
            all.push_back(c); if (k == 0) one.push_back(c); } }
    auto cmp = [](const Cand &a, const Cand &b) { if (a.N4 != b.N4) return a.N4 > b.N4; return a.q < b.q; };
    auto eq = [](const Cand &a, const Cand &b) { return a.N4 == b.N4 && a.q == b.q; };
    sort(all.begin(), all.end(), cmp); all.erase(unique(all.begin(), all.end(), eq), all.end());
    sort(one.begin(), one.end(), cmp); one.erase(unique(one.begin(), one.end(), eq), one.end());
    C.cands.swap(all); C.cand1.clear();
    if (!USE_STAB) { for (const Cand &c : one) { auto it = lower_bound(C.cands.begin(), C.cands.end(), c, cmp); if (it == C.cands.end() || !eq(*it, c)) fatal("cand1 lookup"); C.cand1.push_back((int)(it - C.cands.begin())); } }
    else {
        // repOf[i] = smallest index in the orbit of candidate i under the 16 kernel elements; cand1 = the orbit minima
        C.repOf.assign(C.cands.size(), -1);
        for (size_t i = 0; i < C.cands.size(); i++) { if (C.repOf[i] >= 0) continue; int ix[16], mn = INT_MAX;
            for (int k = 0; k < 16; k++) { array<u8, 30> q; applyPerm(ker[k], C.cands[i].q, q); rgsNorm(q); ix[k] = findCand(C, C.cands[i].N4, q); if (ix[k] < 0) fatal("kernel image of a candidate is not a candidate"); mn = min(mn, ix[k]); }
            for (int k = 0; k < 16; k++) { if (C.repOf[ix[k]] >= 0 && C.repOf[ix[k]] != mn) fatal("kernel orbits of the candidates are inconsistent"); C.repOf[ix[k]] = mn; } }
        for (size_t i = 0; i < C.cands.size(); i++) if (C.repOf[i] == (int)i) C.cand1.push_back((int)i);
    }
    for (int mask = 0; mask < 256; mask++) { int p = planeIdx[mask]; if (p < 0) continue; auto &ix = C.idx[p]; ix.clear(); ix.reserve(C.cands.size());
        for (size_t i = 0; i < C.cands.size(); i++) ix.push_back({key22(C.cands[i].q.data(), mask), (int)i});
        sort(ix.begin(), ix.end()); }
}
static void buildRoot(RootData &R, const array<u8, 30> &r0, u64 N40) {
    R.r0 = r0; R.N40 = N40; R.m0 = 0; for (int i = 0; i < 30; i++) R.m0 = max(R.m0, r0[i] + 1);
    for (int v = 1; v < 16; v++) {
        array<u8, 14> pi; for (int j = 0; j < 14; j++) pi[j] = r0[gl[v][j]]; rgsNorm(pi);
        { array<u8, 14> pi2; for (int j = 0; j < 14; j++) pi2[j] = r0[gl[v ^ 16][j]]; rgsNorm(pi2); if (pi != pi2) fatal("frame pattern mismatch"); }
        array<u8, 14> cn; int hpi = canon3(pi.data(), cn);
        auto it = classOf.find(key14(cn.data())); R.cls[v] = (it == classOf.end()) ? -1 : it->second;
        for (int j = 0; j < 30; j++) R.sig[v][j] = hlift[hpi][j];
        { int8_t ab[16], ba[16]; memset(ab, -1, sizeof ab); memset(ba, -1, sizeof ba);
          for (int j = 0; j < 14; j++) { int a = pi[j], b = cn[R.sig[v][j]]; if (ab[a] < 0 && ba[b] < 0) { ab[a] = (int8_t)b; ba[b] = (int8_t)a; } else if (ab[a] != b || ba[b] != a) fatal("relabelling does not carry the frame pattern to its canonical form"); } }
    }
    R.nstab = 0;
    if (USE_STAB) for (const G4 &g : g4all) {
        { int8_t ab[32], ba[32]; memset(ab, -1, sizeof ab); memset(ba, -1, sizeof ba); bool ok = true;
          for (int c = 0; c < 30 && ok; c++) { int x = r0[c], y = r0[g.perm[c]]; if (ab[x] < 0 && ba[y] < 0) { ab[x] = (int8_t)y; ba[y] = (int8_t)x; } else if (ab[x] != y || ba[y] != x) ok = false; }
          if (!ok) continue; }
        R.nstab++;
        // lift to the 62 labels: a = al + 16*hi -> M(al) + 16*hi, b shifted as for al (a = 16: by the swap bit)
        auto lift = [&](int c) -> int { int a = c / 2 + 1, b = c & 1; if (a < 16) return g.perm[c]; int al = a & 15; if (!al) return LB(16, b ^ g.s); int im0 = g.perm[LB(al, 0)]; return LB((im0 / 2 + 1) | 16, b ^ (im0 & 1)); };
        for (int v = 1; v < 16; v++) {
            int vp = -1; for (int w = 1; w < 16 && vp < 0; w++) { bool all = true; for (int j = 0; j < 30 && all; j += 2) if (loc[w][lift(gl[v][j])] < 0) all = false; if (all) vp = w; }
            if (vp < 0) fatal("stabiliser element does not map a hyperplane through 16 to a hyperplane through 16");
            array<u8, 30> rho; bool used[30] = {false};
            for (int j = 0; j < 30; j++) { int t = loc[vp][lift(gl[v][j])]; if (t < 0 || used[t]) fatal("stabiliser element: induced map is not a bijection of the hyperplane labels"); used[t] = true; if ((j < 14) != (t < 14)) fatal("stabiliser element: frame not mapped to frame"); rho[R.sig[v][j]] = R.sig[vp][t]; }
            R.stabV[v].push_back((u8)vp); R.stabRho[v].push_back(rho);
        }
    }
    if (USE_STAB && R.nstab < 1) fatal("identity missing from the stabiliser");
}

struct Stats {
    u64 pairRoots = 0, nodes = 0, h4evals = 0, completes = 0, labelBranch[32] = {0}, prunedDirect = 0, candChecks = 0, depthMax = 0, byDepth[16] = {0}, expanded[16] = {0}, fullMat = 0, dcaps = 0, oscs = 0, oscPruned = 0, oscD = 0, oscDPruned = 0, penCalls = 0, penPruned = 0, plantLeaves = 0, plantF2 = 0, penByM[20] = {0}, penFailByM[20] = {0}, penRoundsHist[8] = {0};
    double tPen = 0, tOsc = 0, tOscD = 0, tRefresh = 0, tCaps = 0, tSel = 0, tPlace = 0;
    u64 why[16][6] = {{0}}, penQuick = 0, penQuickPruned = 0, dnodes[9] = {0}, dpruned[9] = {0}, dcalls = 0, dskipped = 0, dnopen = 0;
    double tDirect = 0;   // per depth: pruned by refresh, hyperplane sum, oscD, penalty, osc sweep, direct
    u64 splitCalls = 0, splitPruned = 0, splitDesigns = 0, splitCutC[16] = {0}; double tSplit = 0;   // (G14)
    u64 leafOsc = 0, leafOscChecked = 0;   // leaves whose exact omega_5 was needed; of these compared with the scalar evaluation
    u64 bestS = 0; int bestM = 1; array<int8_t, 62> bestP; bool haveBest = false;
    u64 aboveFlushed = 0;   // list mode: leaves already written to the .above file (they are no longer in `above`)
    // pattern rules: nodes closed by rule and number of free vectors; images of a planted partition that ended at a closed node.
    // topcount: first top-complete nodes on a path by free vectors; complete partitions and leaves above tau below them;
    // top-blind complete partitions elsewhere; leaves above tau elsewhere (top-blind / not)
    u64 prClosed[NPRULES][9] = {{0}}, plantClosed = 0, tcFirst[9] = {0}, tcCompletes = 0, tcAbove = 0, outTB = 0, outAboveTB = 0, outAboveNot = 0; double tBelow = 0; bool inTC = false;
    uint32_t closedDig[8] = {0};   // sum modulo 2^256 of the sha256 of the lines of the closed nodes
    vector<array<int8_t, 62>> above; vector<array<u64, 4>> aboveVal; u64 aboveN = 0;   // leaves above tau; exact values {S5, m, oscW, oscM}: Phi_5 = S5/2^m, omega_5 = oscW/(16*2^oscM)
    void add(const Stats &o) { leafOsc += o.leafOsc; leafOscChecked += o.leafOscChecked; splitCalls += o.splitCalls; splitPruned += o.splitPruned; splitDesigns += o.splitDesigns; tSplit += o.tSplit; for (int i = 0; i < 16; i++) splitCutC[i] += o.splitCutC[i]; tDirect += o.tDirect; dcalls += o.dcalls; dskipped += o.dskipped; dnopen += o.dnopen; penQuick += o.penQuick; penQuickPruned += o.penQuickPruned; for (int i = 0; i < 9; i++) { dnodes[i] += o.dnodes[i]; dpruned[i] += o.dpruned[i]; } tRefresh += o.tRefresh; tCaps += o.tCaps; tSel += o.tSel; tPlace += o.tPlace; for (int i = 0; i < 16; i++) for (int j = 0; j < 6; j++) why[i][j] += o.why[i][j]; tPen += o.tPen; tOsc += o.tOsc; tOscD += o.tOscD; for (int i = 0; i < 20; i++) { penByM[i] += o.penByM[i]; penFailByM[i] += o.penFailByM[i]; } for (int i = 0; i < 8; i++) penRoundsHist[i] += o.penRoundsHist[i]; plantLeaves += o.plantLeaves; plantF2 += o.plantF2; penCalls += o.penCalls; penPruned += o.penPruned; dcaps += o.dcaps; oscs += o.oscs; oscPruned += o.oscPruned; oscD += o.oscD; oscDPruned += o.oscDPruned; fullMat += o.fullMat; pairRoots += o.pairRoots; nodes += o.nodes; h4evals += o.h4evals; completes += o.completes; prunedDirect += o.prunedDirect; candChecks += o.candChecks; depthMax = max(depthMax, o.depthMax);
        for (int i = 0; i < 32; i++) labelBranch[i] += o.labelBranch[i];
        for (int i = 0; i < 16; i++) { byDepth[i] += o.byDepth[i]; expanded[i] += o.expanded[i]; }
        if (o.haveBest && (!haveBest || (i128)o.bestS << bestM > (i128)bestS << o.bestM)) { bestS = o.bestS; bestM = o.bestM; bestP = o.bestP; haveBest = true; }
        above.insert(above.end(), o.above.begin(), o.above.end()); aboveVal.insert(aboveVal.end(), o.aboveVal.begin(), o.aboveVal.end()); aboveN += o.aboveN; aboveFlushed += o.aboveFlushed;
        for (int r = 0; r < NPRULES; r++) for (int i = 0; i < 9; i++) prClosed[r][i] += o.prClosed[r][i]; add256(closedDig, o.closedDig);
        for (int i = 0; i < 9; i++) tcFirst[i] += o.tcFirst[i]; plantClosed += o.plantClosed; tcCompletes += o.tcCompletes; tcAbove += o.tcAbove; outTB += o.outTB; outAboveTB += o.outAboveTB; outAboveNot += o.outAboveNot; tBelow += o.tBelow; }
    // list mode: append the held leaves to the .above file (one writer at a time) and forget them
    void flushAbove() {
        if (above.size() != aboveVal.size()) fatal("leaf bookkeeping");
        if (!ABOVE_FILE) fatal("list mode: the .above file is not open (listmode cannot be combined with this test option)");
        #pragma omp critical(abovefile)
        { for (size_t j = 0; j < above.size(); j++) { fprintf(ABOVE_FILE, "A %zu ", ABOVE_ROOT); for (int c = 0; c < 62; c++) fputc(enc(above[j][c]), ABOVE_FILE); fprintf(ABOVE_FILE, " %llu %llu %llu %llu\n", (unsigned long long)aboveVal[j][0], (unsigned long long)aboveVal[j][1], (unsigned long long)aboveVal[j][2], (unsigned long long)aboveVal[j][3]); } }
        if (ferror(ABOVE_FILE)) fatal("write error on the .above file (disk full?)");
        aboveFlushed += above.size(); above.clear(); aboveVal.clear();
    }
};

struct State {
    int8_t blk[62]; int m; int nplaced;
    u8 complete[32], mat[32], npRef[32]; u64 val[32], clamp[32];
    u64 oscW; int oscM, oscC;   // 16 * 2^oscM * (lower bound on E min_T osc_T), computed when oscC hyperplanes were complete
    u64 dcap[32]; u8 dcapNp[32];
    vector<int> cur[32];   // candidates (indices into the class list, N4 descending); entries [0,checked) are consistent with the placed labels
    int checked[32];
    int penNp;   // number of placed labels at the last evaluation of the penalty bound
    vector<int> alive; int tok = 0; bool f2 = false;   // planted-solution test only
};
static inline int hmax8_256(__m256i v) { __m128i x = _mm_max_epi8(_mm256_castsi256_si128(v), _mm256_extracti128_si256(v, 1)); x = _mm_max_epi8(x, _mm_srli_si128(x, 8)); x = _mm_max_epi8(x, _mm_srli_si128(x, 4)); x = _mm_max_epi8(x, _mm_srli_si128(x, 2)); x = _mm_max_epi8(x, _mm_srli_si128(x, 1)); return (int8_t)_mm_cvtsi128_si32(x); }
static inline int hmin8_256(__m256i v) { __m128i x = _mm_min_epi8(_mm256_castsi256_si128(v), _mm256_extracti128_si256(v, 1)); x = _mm_min_epi8(x, _mm_srli_si128(x, 8)); x = _mm_min_epi8(x, _mm_srli_si128(x, 4)); x = _mm_min_epi8(x, _mm_srli_si128(x, 2)); x = _mm_min_epi8(x, _mm_srli_si128(x, 1)); return (int8_t)_mm_cvtsi128_si32(x); }
static inline int hmax8(__m128i x) { x = _mm_max_epi8(x, _mm_srli_si128(x, 8)); x = _mm_max_epi8(x, _mm_srli_si128(x, 4)); x = _mm_max_epi8(x, _mm_srli_si128(x, 2)); x = _mm_max_epi8(x, _mm_srli_si128(x, 1)); return (int8_t)_mm_cvtsi128_si32(x); }
static inline int hmin8(__m128i x) { x = _mm_min_epi8(x, _mm_srli_si128(x, 8)); x = _mm_min_epi8(x, _mm_srli_si128(x, 4)); x = _mm_min_epi8(x, _mm_srli_si128(x, 2)); x = _mm_min_epi8(x, _mm_srli_si128(x, 1)); return (int8_t)_mm_cvtsi128_si32(x); }

// exact N4 of a complete hyperplane
static u64 exactH4(const State &S, int w) {
    int8_t ren[64]; memset(ren, -1, sizeof ren); int mw = 0; __m128i ub[30];
    for (int j = 0; j < 30; j++) { int g = S.blk[gl[w][j]]; if (ren[g] < 0) { ren[g] = mw; ub[mw] = _mm_setzero_si128(); mw++; } ub[ren[g]] = _mm_add_epi8(ub[ren[g]], chi4v[j]); }
    __m128i T = _mm_setzero_si128(); for (int k = 0; k < mw; k++) { T = _mm_add_epi8(T, ub[k]); ub[k] = _mm_add_epi8(ub[k], ub[k]); }
    u64 Ssum = hmax8(T) - hmin8(T); u64 n = (u64)1 << (mw - 1), gray = 0;
    for (u64 i = 1; i < n; i++) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; T = (gray >> k & 1) ? _mm_sub_epi8(T, ub[k]) : _mm_add_epi8(T, ub[k]); Ssum += hmax8(T) - hmin8(T); }
    if (mw > 28) fatal("too many blocks in a hyperplane");
    return ((u64)15 << 29) + (Ssum << (28 - mw));
}
// S5 = 2^m * Phi_5 of the placed labels (all eps; = sum over sign classes of range)
static u64 sweep5blk(const int8_t *blk, int m) {
    __m256i ub[62]; for (int k = 0; k < m; k++) ub[k] = _mm256_setzero_si256();
    for (int c = 0; c < 62; c++) if (blk[c] >= 0) ub[blk[c]] = _mm256_add_epi8(ub[blk[c]], chi5v[c]);
    __m256i T = _mm256_setzero_si256(); for (int k = 0; k < m; k++) { T = _mm256_add_epi8(T, ub[k]); ub[k] = _mm256_add_epi8(ub[k], ub[k]); }
    if (m > 40) fatal("too many blocks for the exact sweep");
    u64 Ssum = hmax8_256(T) - hmin8_256(T); u64 n = (u64)1 << (m - 1), gray = 0;
    for (u64 i = 1; i < n; i++) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; T = (gray >> k & 1) ? _mm256_sub_epi8(T, ub[k]) : _mm256_add_epi8(T, ub[k]); Ssum += hmax8_256(T) - hmin8_256(T); }
    return Ssum;
}
static u64 sweep5(const State &S) { return sweep5blk(S.blk, S.m); }
// Phi_5 > 31 (p - 3360 q) / (1680 q)   <=>   S * 1680 q > 31 (p - 3360 q) 2^m
static inline bool phiExceeds(u64 Ssum, int m, int resid) { return ((i128)Ssum + ((i128)resid << m)) * 1680 * TQ > ((i128)31 * (TP - 3360 * TQ)) << m; }

// node test: can sum_T h_T (N4 units) = sumN4 still exceed 31*tau + 224 * OscLB ?
static inline bool exceeds(const State &S, i128 sumN4) { return (sumN4 * 448 * TQ * GAMD * 16) << S.oscM > ((SUMRHS * GAMD * 16) << S.oscM) + (i128)GAMN * TQ * ((i128)S.oscW << 30); }
// direct cap (N4 units) of an incomplete hyperplane: exact Phi_4 of its placed labels + number of a not fully placed
static u64 directCapH4(const State &S, int w) {
    int8_t ren[64]; memset(ren, -1, sizeof ren); int mw = 0, resid = 0; __m128i ub[30];
    for (int j = 0; j < 30; j++) { int g = S.blk[gl[w][j]]; if (g < 0) { if (!(j & 1) || S.blk[gl[w][j - 1]] >= 0) resid++; continue; } if (ren[g] < 0) { ren[g] = mw; ub[mw] = _mm_setzero_si128(); mw++; } ub[ren[g]] = _mm_add_epi8(ub[ren[g]], chi4v[j]); }
    __m128i T = _mm_setzero_si128(); for (int k = 0; k < mw; k++) { T = _mm_add_epi8(T, ub[k]); ub[k] = _mm_add_epi8(ub[k], ub[k]); }
    u64 Ssum = hmax8(T) - hmin8(T); u64 n = (u64)1 << (mw - 1), gray = 0;
    for (u64 i = 1; i < n; i++) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; T = (gray >> k & 1) ? _mm_sub_epi8(T, ub[k]) : _mm_add_epi8(T, ub[k]); Ssum += hmax8(T) - hmin8(T); }
    if (mw > 28) fatal("too many blocks in a hyperplane");
    return ((u64)15 << 29) + (Ssum << (28 - mw)) + ((u64)resid << 28);
}
// (G7): W16 = sum over all sign vectors eps of min_T L_T(eps), L_T = max(2*range(view of T) if T complete, range(view of F) for
// the frames F of complete hyperplanes with F in T), in units where 16*osc(count) = L.
static void computeOsc(State &S) {
    int m = S.m; if (m > 30) fatal("too many blocks for the oscillation sweep");
    static thread_local vector<int16_t> ubuf; ubuf.assign((size_t)m * 32, 0); int16_t *ub = ubuf.data();
    static int8_t chi5s[62][32]; static bool init = false;
    #pragma omp critical
    { if (!init) { for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) for (int x = 0; x < 32; x++) chi5s[LB(a, b)][x] = ((__builtin_parity(a & x) ^ b) == 1) ? 1 : -1; init = true; } }
    for (int c = 0; c < 62; c++) if (S.blk[c] >= 0) { int16_t *u = ub + S.blk[c] * 32; for (int x = 0; x < 32; x++) u[x] += chi5s[c][x]; }
    int comp[32], nc = 0; for (int w = 1; w < 32; w++) if (S.complete[w]) comp[nc++] = w;
    int16_t T[32]; for (int x = 0; x < 32; x++) { int v = 0; for (int k = 0; k < m; k++) v += ub[k * 32 + x]; T[x] = (int16_t)v; }
    u64 W = 0; u64 n = (u64)1 << (m - 1), gray = 0;
    for (u64 i = 0; i < n; i++) {
        if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; const int16_t *u = ub + k * 32; if (gray >> k & 1) { for (int x = 0; x < 32; x++) T[x] -= 2 * u[x]; } else { for (int x = 0; x < 32; x++) T[x] += 2 * u[x]; } }
        int L[32]; for (int t = 1; t < 32; t++) L[t] = 0;
        for (int ci = 0; ci < nc; ci++) { int tc = comp[ci]; int16_t V[32]; int mx = -32768, mn = 32767;
            for (int x = 0; x < 32; x++) { V[x] = (int16_t)(T[x] + T[x ^ tc]); mx = max(mx, (int)V[x]); mn = min(mn, (int)V[x]); }
            L[tc] = max(L[tc], 2 * (mx - mn));
            for (int t2 = 1; t2 < 32; t2++) { if (t2 == tc || (t2 ^ tc) < t2) continue;   // one representative of each class {t2, t2^tc}
                int fx = -32768, fn = 32767; for (int x = 0; x < 32; x++) { int v = V[x] + V[x ^ t2]; fx = max(fx, v); fn = min(fn, v); }
                int r = fx - fn; L[t2] = max(L[t2], r); L[t2 ^ tc] = max(L[t2 ^ tc], r); }
        }
        int mnL = INT_MAX; for (int t = 1; t < 32; t++) mnL = min(mnL, L[t]);
        W += mnL;
    }
    S.oscW = 2 * W; S.oscM = m; S.oscC = nc;
}
static inline int range16(__m512i v) {
    __m256i lo = _mm512_castsi512_si256(v), hi = _mm512_extracti64x4_epi64(v, 1);
    __m256i mx = _mm256_max_epi16(lo, hi), mn = _mm256_min_epi16(lo, hi);
    __m128i mx1 = _mm_max_epi16(_mm256_castsi256_si128(mx), _mm256_extracti128_si256(mx, 1)), mn1 = _mm_min_epi16(_mm256_castsi256_si128(mn), _mm256_extracti128_si256(mn, 1));
    const __m128i off = _mm_set1_epi16(2048);   // all views are within (-2048, 2048)
    int mnv = _mm_extract_epi16(_mm_minpos_epu16(_mm_add_epi16(mn1, off)), 0) - 2048;
    int mxv = 2048 - _mm_extract_epi16(_mm_minpos_epu16(_mm_sub_epi16(off, mx1)), 0);
    return mxv - mnv;
}
// D-only lower bound: W16 = sum over eps of min_T 16*ceil(sqrt(|D(eps) n T|)); early exit once >= Wneed
static u64 oscSweepD(const State &S, u64 Wneed) {
    int m = S.m; uint32_t Mk[64]; for (int k = 0; k < m; k++) Mk[k] = 0;
    for (int a = 1; a < 32; a++) { int b0 = S.blk[LB(a, 0)], b1 = S.blk[LB(a, 1)]; if (b0 >= 0 && b1 >= 0) { Mk[b0] ^= 1u << a; Mk[b1] ^= 1u << a; } }
    uint32_t D = 0; u64 W = 0, n = (u64)1 << (m - 1), gray = 0;
    for (u64 i = 0; i < n; i++) {
        if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; D ^= Mk[k]; }
        int mn = 99; for (int t = 1; t < 32; t++) { int c = __builtin_popcount(D & hypMask[t]); if (c < mn) { mn = c; if (!mn) break; } }
        W += 16 * OSCTAB[mn];
        if (2 * W >= Wneed) return 2 * W;
    }
    return 2 * W;
}
// full lower bound (G7): views of complete hyperplanes and of their frames, combined with the D term; early exit once >= Wneed
static u64 oscSweep(const State &S, u64 Wneed) {
    int m = S.m; if (m > 40) fatal("too many blocks for the oscillation sweep");
    __m512i ub[64]; uint32_t Mk[64]; for (int k = 0; k < m; k++) { ub[k] = _mm512_setzero_si512(); Mk[k] = 0; }
    for (int c = 0; c < 62; c++) if (S.blk[c] >= 0) ub[S.blk[c]] = _mm512_add_epi16(ub[S.blk[c]], chi5w[c]);
    for (int a = 1; a < 32; a++) { int b0 = S.blk[LB(a, 0)], b1 = S.blk[LB(a, 1)]; if (b0 >= 0 && b1 >= 0) { Mk[b0] ^= 1u << a; Mk[b1] ^= 1u << a; } }
    int comp[32], nc = 0; for (int w = 1; w < 32; w++) if (S.complete[w]) comp[nc++] = w;
    __m512i T = _mm512_setzero_si512(); for (int k = 0; k < m; k++) { T = _mm512_add_epi16(T, ub[k]); ub[k] = _mm512_add_epi16(ub[k], ub[k]); }
    uint32_t D = 0; u64 W = 0, n = (u64)1 << (m - 1), gray = 0;
    for (u64 i = 0; i < n; i++) {
        if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; D ^= Mk[k]; T = (gray >> k & 1) ? _mm512_sub_epi16(T, ub[k]) : _mm512_add_epi16(T, ub[k]); }
        int L[32]; for (int t = 1; t < 32; t++) L[t] = 16 * OSCTAB[__builtin_popcount(D & hypMask[t])];
        for (int ci = 0; ci < nc; ci++) { int tc = comp[ci]; __m512i V = _mm512_add_epi16(T, _mm512_permutexvar_epi16(permX[tc], T));
            L[tc] = max(L[tc], 2 * range16(V));
            for (int j = 0; j < 15; j++) { int t2 = frameReps[tc][j]; int r = range16(_mm512_add_epi16(V, _mm512_permutexvar_epi16(permX[t2], V))); if (r > L[t2]) L[t2] = r; if (r > L[t2 ^ tc]) L[t2 ^ tc] = r; } }
        int mnL = INT_MAX; for (int t = 1; t < 32; t++) mnL = min(mnL, L[t]);
        W += mnL;
        if (2 * W >= Wneed) return 2 * W;
    }
    return 2 * W;
}
// Exact W16 of a complete partition (same normalisation as computeOsc: omega_5 = W16/(16*2^m)): sum over the sign classes of
// min_T 2*range(view of T).  The frame terms of computeOsc cannot exceed this: the view of the frame T n T' is
// V_T(x) + V_T(x+t'), a sum of two values of V_T, so its range is at most 2*range(V_T).  Used at leaves; compared with
// computeOsc on a sample of the leaves (on all of them with the option leafcheck).
static u64 oscExactComplete(const int8_t *blk, int m) {
    if (m < 1 || m > 40) fatal("too many blocks for the oscillation sweep");
    __m512i ub[64]; for (int k = 0; k < m; k++) ub[k] = _mm512_setzero_si512();
    for (int c = 0; c < 62; c++) { if (blk[c] < 0 || blk[c] >= m) fatal("exact oscillation: partition is not complete"); ub[blk[c]] = _mm512_add_epi16(ub[blk[c]], chi5w[c]); }
    __m512i T = _mm512_setzero_si512(); for (int k = 0; k < m; k++) { T = _mm512_add_epi16(T, ub[k]); ub[k] = _mm512_add_epi16(ub[k], ub[k]); }
    u64 W = 0, n = (u64)1 << (m - 1), gray = 0;
    for (u64 i = 0; i < n; i++) {
        if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; T = (gray >> k & 1) ? _mm512_sub_epi16(T, ub[k]) : _mm512_add_epi16(T, ub[k]); }
        int mn = INT_MAX; for (int t = 1; t < 32; t++) { int r = range16(_mm512_add_epi16(T, _mm512_permutexvar_epi16(permX[t], T))); if (r < mn) { mn = r; if (!mn) break; } }
        W += (u64)(2 * mn);
    }
    return 2 * W;
}
static bool LEAFCHECK = false;
// smallest W16 (relative to 2^m) for which the node test fails for the given total
static inline u64 oscNeed(i128 total, int m) { i128 num = (((total * 448 * TQ - SUMRHS) * GAMD * 16) << m), den = (i128)GAMN * TQ * ((i128)1 << 30); if (num <= 0) return 0; return (u64)((num + den - 1) / den); }
// ---------------- additive penalty bound ----------------
// Theorem 1 of structure/pruning-bounds.md (own implementation; proof also in solvers/README.md, rule G9).
// Node: placed labels in m blocks, F free vectors a (both labels unplaced).  z = keep pattern of the blocks (bit k = 1 iff kept),
// T_z(x) = sum of +-chi over placed labels, gap_z(x) = (max T_z - T_z(x))/4 (integer, count units).
// For each (z, a) at most one sign of an "active" pair (exactly one label kept) is penalisable: if no maximiser of T_z lies in
// Hp(a) = {x : a.x = 1} the event "(a,0) kept, (a,1) not kept" (the pair then adds 1 exactly on Hp(a)) gets a penalty w_a(z)/W in [0,1],
// AG_a(z) = Hp(a); if no maximiser lies outside Hp(a) the opposite event is penalised, AG_a(z) = complement.
// Feasibility (F'): for all z, x:  sum_{a : x in AG_a(z)} w_a(z) <= W * gap_z(x).
// Then for every completion  K*W*Phi_5 <= N := W*S + F*K*W - sum_a min_o L_a(o),  S = sum_z max_x T_z(x),  K = 2^m, where o runs over
// the placements of the pair ((a,0) in block k0 or a new block, (a,1) in block k1 != k0 or a new block) and
// L_a(o) = 4*K*W*E[penalty of a | o].  Penalties by fictitious play with linear round weights; validity does not depend on them.
static int PEN_R = 0, PEN_MAXM = 16, PEN_QUICK = 1, DIRECT_F = 0, DPEN_R = 0;   // DPEN_R: rounds of the penalty bound in direct mode (0 = PEN_R)
static bool USE_G13 = true;   // restricted placements and choice of the branching vector in direct mode
static bool DIRECT_NOBOUND = false;   // directtest only: enumerate all completions without any bound
struct PenBuf { vector<uint8_t> gap, gam; vector<uint32_t> ag, oi, zm; vector<uint16_t> w; vector<int32_t> B, U, sc; };
struct PenOut { int rounds = 0; double T = 0, GR = 0, best = 0; long Nfinal = 0, Wfinal = 0, NT = 0, NGR = 0; };
// (G13) branching information of a node that the penalty bound did not prune: a free vector a and the placements (k0, k1) of
// (a,0), (a,1) (block index, or m for "new block") that the final penalty system does not exclude.  n = -1: no information.
struct PenChild { int a = -1, n = -1; int8_t k0[2048], k1[2048]; };   // (m+1)^2 <= 2048 placements for m <= 44
static inline int hminu8_256(__m256i v) { __m128i x = _mm_min_epu8(_mm256_castsi256_si128(v), _mm256_extracti128_si256(v, 1)); x = _mm_min_epu8(x, _mm_srli_si128(x, 8)); x = _mm_min_epu8(x, _mm_srli_si128(x, 4)); x = _mm_min_epu8(x, _mm_srli_si128(x, 2)); x = _mm_min_epu8(x, _mm_srli_si128(x, 1)); return _mm_cvtsi128_si32(x) & 255; }
// min over placements of L_a for one direction; A = oriented penalty sums (destroyed); returns the minimum and a minimiser
static long penMinL(int32_t *A, int m, size_t K, int &bk0, int &bk1) {
    for (int b = 0; b < m; b++) { size_t h = (size_t)1 << b; for (size_t base = 0; base < K; base += 2 * h) for (size_t y = base; y < base + h; y++) A[y] += A[y + h]; }
    long z0 = A[0], best = z0; bk0 = -1; bk1 = -1;
    for (int k = 0; k < m; k++) { long s1 = A[(size_t)1 << k]; long v = 2 * s1; if (v < best) { best = v; bk0 = k; bk1 = -1; } v = 2 * (z0 - s1); if (v < best) { best = v; bk0 = -1; bk1 = k; } }
    for (int k0 = 0; k0 < m; k0++) { long s1 = A[(size_t)1 << k0]; for (int k1 = 0; k1 < m; k1++) { if (k1 == k0) continue; long v = 4 * (s1 - A[((size_t)1 << k0) | ((size_t)1 << k1)]); if (v < best) { best = v; bk0 = k0; bk1 = k1; } } }
    return best;
}
// Returns true iff the bound proves 13440*H_5 <= tau for every completion of the node (then (F') has been re-checked exactly).
// With out != nullptr all R rounds are run and statistics are returned (T and GR bounds, best FP bound).
static bool penBound(const int8_t *blk, int m, int R, i128 thrA, i128 thrB, PenOut *out, int *roundsOut = nullptr, PenChild *child = nullptr) {
    if (child) { child->a = -1; child->n = -1; }
    int fa[8], F = 0;
    for (int a = 1; a < 32; a++) { int b0 = blk[LB(a, 0)], b1 = blk[LB(a, 1)]; if (b0 < 0 && b1 < 0) { if (F == 8) return false; fa[F++] = a; } else if (b0 < 0 || b1 < 0) fatal("penalty bound: half placed coefficient vector"); }
    if (F == 0 || m < 1 || m > PEN_MAXM) return false;
    const size_t K = (size_t)1 << m; const uint32_t KM = (uint32_t)K - 1;
    static thread_local PenBuf pb;
    pb.gap.resize(K * 32); pb.gam.resize(K * F); pb.ag.resize(K * F); pb.oi.resize(K * F); pb.zm.resize(K); pb.w.assign(K * F, 0); pb.B.assign(K * F, 0); pb.U.assign(K * F, 0); pb.sc.resize(K);
    uint32_t Hp[8]; for (int f = 0; f < F; f++) { Hp[f] = 0; for (int x = 0; x < 32; x++) if (__builtin_parity(fa[f] & x)) Hp[f] |= 1u << x; }
    __m256i ub[64]; for (int k = 0; k < m; k++) ub[k] = _mm256_setzero_si256();
    for (int c = 0; c < 62; c++) if (blk[c] >= 0) { if (blk[c] >= m) fatal("penalty bound: block id"); ub[blk[c]] = _mm256_add_epi8(ub[blk[c]], chi5v[c]); }
    __m256i T = _mm256_setzero_si256(); for (int k = 0; k < m; k++) { T = _mm256_add_epi8(T, ub[k]); ub[k] = _mm256_add_epi8(ub[k], ub[k]); }
    long S = 0; const __m256i three = _mm256_set1_epi8(3), m3f = _mm256_set1_epi8(0x3f), ff = _mm256_set1_epi8((char)0xff), zero = _mm256_setzero_si256(), one = _mm256_set1_epi8(1);
    uint32_t gray = 0; const uint32_t half = (uint32_t)(K >> 1);
    for (uint32_t i = 0; i < half; i++) {
        if (i) { int k = __builtin_ctz(i); gray ^= 1u << k; T = (gray >> k & 1) ? _mm256_sub_epi8(T, ub[k]) : _mm256_add_epi8(T, ub[k]); }
        int mx = hmax8_256(T), mn = hmin8_256(T); S += mx - mn;
        __m256i d[2] = {_mm256_sub_epi8(_mm256_set1_epi8((char)mx), T), _mm256_sub_epi8(T, _mm256_set1_epi8((char)mn))};
        if (!_mm256_testz_si256(_mm256_or_si256(d[0], d[1]), three)) fatal("penalty bound: gap not a multiple of 4");
        uint32_t zz[2] = {(~gray) & KM, gray};   // gray bit k set <=> block k not kept;  the second entry is the complementary pattern (T -> -T)
        for (int s = 0; s < 2; s++) { uint32_t z = zz[s]; __m256i g = _mm256_and_si256(_mm256_srli_epi16(d[s], 2), m3f);
            _mm256_storeu_si256((__m256i *)&pb.gap[(size_t)z * 32], g);
            uint32_t zmask = (uint32_t)_mm256_movemask_epi8(_mm256_cmpeq_epi8(g, zero)); pb.zm[z] = zmask;
            for (int f = 0; f < F; f++) { uint32_t ag = 0, oi = 0;
                if (!(zmask & Hp[f])) { ag = Hp[f]; oi = z; } else if (!(zmask & ~Hp[f])) { ag = ~Hp[f]; oi = ~z & KM; }
                pb.ag[(size_t)z * F + f] = ag; pb.oi[(size_t)z * F + f] = oi;
                pb.gam[(size_t)z * F + f] = ag ? (uint8_t)hminu8_256(_mm256_mask_blend_epi8((__mmask32)ag, ff, g)) : 0; }
        }
    }
    const i128 rhsUnit = thrA * (i128)K;   // prune iff N * thrB <= rhsUnit * W
    auto h5 = [&](long N, long W) { return 3360.0 + 1680.0 / 31.0 * (double)N / ((double)K * (double)W); };
    long NT = S + (long)F * (long)K;
    if (out) { out->NT = NT; out->T = h5(NT, 1); out->best = out->T; out->rounds = 0; out->Nfinal = NT; out->Wfinal = 1;
        // GR: one nested greedy sweep (directions by increasing gamma, ties by index), W = 1
        long sumMin = 0;
        for (int f = 0; f < F; f++) pb.sc.assign(K, 0), (void)0;
        vector<int32_t> Bg(K * F, 0);
        for (size_t z = 0; z < K; z++) { int ord[8], n = 0; for (int f = 0; f < F; f++) if (pb.ag[z * F + f]) { int j = n++; while (j > 0 && pb.gam[z * F + ord[j - 1]] > pb.gam[z * F + f]) { ord[j] = ord[j - 1]; j--; } ord[j] = f; }
            int used = 0; for (int i = 0; i < n; i++) { int f = ord[i]; int wv = min(1, (int)pb.gam[z * F + f] - used); if (wv > 0) { Bg[(size_t)f * K + pb.oi[z * F + f]] += wv; used += wv; } } }
        for (int f = 0; f < F; f++) { int k0, k1; sumMin += penMinL(&Bg[(size_t)f * K], m, K, k0, k1); }
        out->NGR = NT - sumMin; out->GR = h5(out->NGR, 1); }
    if ((i128)NT * thrB <= rhsUnit) { if (!out) return true; }
    long W = 0, bestN = NT, bestW = 1, Nlast = NT; bool pruned = false; int rUsed = 0;
    for (int r = 1; r <= R; r++) {
        rUsed = r;
        for (size_t z = 0; z < K; z++) {
            const uint32_t *ag = &pb.ag[z * F], *oi = &pb.oi[z * F]; const uint8_t *gm = &pb.gam[z * F];
            int ord[8], n = 0; int32_t key[8];
            for (int f = 0; f < F; f++) if (ag[f]) { int32_t u = pb.U[(size_t)f * K + oi[f]]; int j = n++;
                while (j > 0 && (key[ord[j - 1]] < u || (key[ord[j - 1]] == u && gm[ord[j - 1]] > gm[f]))) { ord[j] = ord[j - 1]; j--; }
                ord[j] = f; key[f] = u; }
            if (!n) continue;
            __m256i resid = _mm256_loadu_si256((const __m256i *)&pb.gap[z * 32]); uint32_t zmask = pb.zm[z];
            for (int i = 0; i < n; i++) { int f = ord[i]; if (zmask & ag[f]) continue;
                pb.w[z * F + f] = (uint16_t)(pb.w[z * F + f] + r); pb.B[(size_t)f * K + oi[f]] += r;
                resid = _mm256_mask_sub_epi8(resid, (__mmask32)ag[f], resid, one); zmask = ~(uint32_t)_mm256_test_epi8_mask(resid, resid); }
        }
        W += r;
        long sumMin = 0; int o0[8], o1[8];
        for (int f = 0; f < F; f++) { memcpy(pb.sc.data(), &pb.B[(size_t)f * K], K * sizeof(int32_t)); sumMin += penMinL(pb.sc.data(), m, K, o0[f], o1[f]); }
        long N = W * S + (long)F * (long)K * W - sumMin; Nlast = N;
        if ((i128)N * bestW < (i128)bestN * W) { bestN = N; bestW = W; }
        if ((i128)N * thrB <= rhsUnit * W) { pruned = true; if (!out) break; }
        if (r == R) break;
        for (int f = 0; f < F; f++) { int32_t *U = &pb.U[(size_t)f * K]; int k0 = o0[f], k1 = o1[f];
            if (k0 >= 0 && k1 >= 0) { for (size_t y = 0; y < K; y++) U[y] += (int32_t)(4 * r * ((y >> k0) & 1) * (1 - ((y >> k1) & 1))); }
            else if (k0 >= 0) { for (size_t y = 0; y < K; y++) U[y] += (int32_t)(2 * r * ((y >> k0) & 1)); }
            else if (k1 >= 0) { for (size_t y = 0; y < K; y++) U[y] += (int32_t)(2 * r * (1 - ((y >> k1) & 1))); }
            else { for (size_t y = 0; y < K; y++) U[y] += r; } }
    }
    if (roundsOut) *roundsOut = rUsed;
    if (out) { out->rounds = rUsed; out->best = h5(bestN, bestW); out->Nfinal = bestN; out->Wfinal = bestW; }
    if ((pruned || out || child) && W > 0) {
        // exact re-check: (F') for the final penalties, w <= W, and the oriented sums B used for the bound agree with w
        if (W > 2080) fatal("penalty bound: too many rounds for the 16-bit check");
        const __m512i Wv = _mm512_set1_epi16((short)W); pb.sc.assign(K * (size_t)F, 0);
        for (size_t z = 0; z < K; z++) { __m512i acc = _mm512_setzero_si512();
            for (int f = 0; f < F; f++) { uint16_t wv = pb.w[z * F + f]; if (!wv) continue; if (wv > W || !pb.ag[z * F + f]) fatal("penalty bound: weight out of range");
                acc = _mm512_mask_add_epi16(acc, (__mmask32)pb.ag[z * F + f], acc, _mm512_set1_epi16((short)wv)); pb.sc[(size_t)f * K + pb.oi[z * F + f]] += wv; }
            __m512i lim = _mm512_mullo_epi16(_mm512_cvtepu8_epi16(_mm256_loadu_si256((const __m256i *)&pb.gap[z * 32])), Wv);
            if (_mm512_cmpgt_epu16_mask(acc, lim)) fatal("penalty bound: (F') violated"); }
        for (size_t i = 0; i < K * (size_t)F; i++) if (pb.B[i] != pb.sc[i]) fatal("penalty bound: oriented sums inconsistent");
    }
    if (child && !pruned && W > 0) {
        // Restricted placements (Theorem 1 with O_a = {o}): if a is placed at o, the final penalty system gives
        // K*W*Phi <= Nlast - (L_a(o) - min_o' L_a(o')).  Count, for every free vector, the placements this does not exclude,
        // and return the vector with the fewest (ties: smallest vector) together with these placements.
        int bestF = -1, bestCnt = INT_MAX; static thread_local vector<int32_t> A; A.resize(K);
        const i128 rhs = rhsUnit * W;
        for (int f = 0; f < F; f++) { memcpy(A.data(), &pb.B[(size_t)f * K], K * sizeof(int32_t));
            for (int b = 0; b < m; b++) { size_t h = (size_t)1 << b; for (size_t base = 0; base < K; base += 2 * h) for (size_t y = base; y < base + h; y++) A[y] += A[y + h]; }
            long z0 = A[0], mnL = z0; static thread_local vector<long> Lv; Lv.assign((size_t)(m + 1) * (m + 1), 0); auto L = [&](int i, int j) -> long & { return Lv[(size_t)i * (m + 1) + j]; };
            for (int k0 = 0; k0 <= m; k0++) for (int k1 = 0; k1 <= m; k1++) { long v;
                if (k0 == m && k1 == m) v = z0; else if (k1 == m) v = 2 * (long)A[(size_t)1 << k0]; else if (k0 == m) v = 2 * (z0 - A[(size_t)1 << k1]); else if (k0 == k1) v = LONG_MAX; else v = 4 * ((long)A[(size_t)1 << k0] - A[((size_t)1 << k0) | ((size_t)1 << k1)]);
                L(k0, k1) = v; if (v < mnL) mnL = v; }
            int cnt = 0; static thread_local vector<int8_t> c0v, c1v; c0v.resize((size_t)(m + 1) * (m + 1)); c1v.resize((size_t)(m + 1) * (m + 1)); int8_t *c0 = c0v.data(), *c1 = c1v.data();
            for (int k0 = 0; k0 <= m; k0++) for (int k1 = 0; k1 <= m; k1++) { if (k0 == k1 && k0 < m) continue; if ((i128)(Nlast - (L(k0, k1) - mnL)) * thrB > rhs) { c0[cnt] = (int8_t)k0; c1[cnt] = (int8_t)k1; cnt++; } }
            if (cnt > 2048) fatal("penalty bound: too many placements");
            if (cnt < bestCnt) { bestCnt = cnt; bestF = f; child->n = cnt; memcpy(child->k0, c0, cnt); memcpy(child->k1, c1, cnt); }
        }
        child->a = fa[bestF];
    }
    return pruned;
}// ---------------- weighted split bound (G14) ----------------
// reductions/split-bound.md, Theorem S' in the integer form of its Section 4; own implementation, exact integers only.
// Node: two (or more) hyperplanes placed; S = a set of incomplete hyperplanes such that every free vector lies in exactly c of them.
// coef(a) = c - #{w in S : a in T_w} for placed a;  Wt_eps(x) = sum over placed labels of coef(a) * eps_block * chi_label(x);
// D_t(Wt) = max_x (Wt(x) - Wt(x+t));  l_t(eps) = PHI[|D(eps) n T_t|] (a lower bound of osc_t(U) for every completion, L6(b)).
// Then for every completion whose hyperplane values respect the caps:
//   c * 2^(m+29) * Phi_5  <=  X := 2^(m+1) * sum_{w in S} (N4cap_w - 15*2^29)  +  2^28 * sum over all eps of max_{t != 0} [ D_t(Wt_eps) - 4*[t in S]*l_t(eps) ].
// (Phi_4cap(w) = (N4cap_w - 15*2^29)/2^28.)  The sum over eps is twice the sum over the sign classes {eps, -eps}.
static inline int hmax16_512(__m512i v) {
    __m256i mx = _mm256_max_epi16(_mm512_castsi512_si256(v), _mm512_extracti64x4_epi64(v, 1));
    __m128i m1 = _mm_max_epi16(_mm256_castsi256_si128(mx), _mm256_extracti128_si256(mx, 1));
    return 32767 - _mm_extract_epi16(_mm_minpos_epu16(_mm_sub_epi16(_mm_set1_epi16(32767), m1)), 0);
}
// Returns true iff X * thrB <= thrA * c * 2^(m+29), i.e. the design proves Phi_5 <= thrA/thrB (the node is cut).
// With Xout != nullptr the whole sum is evaluated and X, c are returned.
// Table of 4*l_t(eps) for the 2^(m-1) sign classes in the Gray order used by splitEval (entry [i*32 + t]).
// l_t(eps) = max( PHI[|D(eps) n T_t|],  osc of the view of every frame F = T_t n T_tc of a complete hyperplane T_tc,
// the exact osc_t if T_t is complete ): each is a lower bound of osc_t(U) for every completion (L6(a), L6(b)); with
// frames = false only the first term is used.
static void splitEll(const int8_t *blk, int m, const u8 *complete, bool frames, vector<int16_t> &ell) {
    if (m < 1 || m > 20) fatal("split bound: number of blocks");
    __m512i ub[32]; uint32_t Mk[32]; for (int k = 0; k < m; k++) { ub[k] = _mm512_setzero_si512(); Mk[k] = 0; }
    for (int c = 0; c < 62; c++) if (blk[c] >= 0) { if (blk[c] >= m) fatal("split bound: block id"); ub[blk[c]] = _mm512_add_epi16(ub[blk[c]], chi5w[c]); }
    for (int a = 1; a < 32; a++) { int b0 = blk[LB(a, 0)], b1 = blk[LB(a, 1)]; if (b0 >= 0 && b1 >= 0) { Mk[b0] ^= 1u << a; Mk[b1] ^= 1u << a; } }
    int comp[32], nc = 0; if (frames) for (int w = 1; w < 32; w++) if (complete[w]) { for (int j = 0; j < 30; j++) if (blk[gl[w][j]] < 0) fatal("split bound: hyperplane marked complete is not"); comp[nc++] = w; }
    __m512i T = _mm512_setzero_si512(); for (int k = 0; k < m; k++) { T = _mm512_add_epi16(T, ub[k]); ub[k] = _mm512_add_epi16(ub[k], ub[k]); }
    size_t n = (size_t)1 << (m - 1); ell.assign(n * 32, 0); uint32_t D = 0; u64 gray = 0;
    for (size_t i = 0; i < n; i++) {
        if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; D ^= Mk[k]; T = (gray >> k & 1) ? _mm512_sub_epi16(T, ub[k]) : _mm512_add_epi16(T, ub[k]); }
        int L[32]; for (int t = 1; t < 32; t++) L[t] = 16 * OSCTAB[__builtin_popcount(D & hypMask[t])];
        for (int ci = 0; ci < nc; ci++) { int tc = comp[ci]; __m512i V = _mm512_add_epi16(T, _mm512_permutexvar_epi16(permX[tc], T));
            L[tc] = max(L[tc], 2 * range16(V));
            for (int j = 0; j < 15; j++) { int t2 = frameReps[tc][j]; int r = range16(_mm512_add_epi16(V, _mm512_permutexvar_epi16(permX[t2], V))); if (r & 15) fatal("split bound: frame oscillation is not an integer"); if (r > L[t2]) L[t2] = r; if (r > L[t2 ^ tc]) L[t2 ^ tc] = r; } }
        int16_t *e = ell.data() + i * 32; e[0] = 0; for (int t = 1; t < 32; t++) { if (L[t] & 15) fatal("split bound: oscillation bound is not an integer"); e[t] = (int16_t)(L[t] / 4); }
    }
}
// With ell4 == nullptr:  l_t(eps) = PHI[|D(eps) n T_t|];  otherwise the table of splitEll is used.
static bool splitEval(const int8_t *blk, int m, const u64 *capN4, uint32_t Smask, i128 thrA, i128 thrB, i128 *Xout, int *cout, const int16_t *ell4 = nullptr) {
    if (m < 1 || m > 20) fatal("split bound: number of blocks");
    int c = -1; bool anyFree = false;
    for (int a = 1; a < 32; a++) { bool f0 = blk[LB(a, 0)] < 0, f1 = blk[LB(a, 1)] < 0; if (f0 != f1) fatal("split bound: half placed vector"); if (!f0) continue; anyFree = true;
        int n = __builtin_popcount(Smask & ~1u & (uint32_t)0xfffffffeu & [&]() { uint32_t msk = 0; for (int w = 1; w < 32; w++) if (!__builtin_parity(a & w)) msk |= 1u << w; return msk; }());
        if (c < 0) c = n; else if (c != n) fatal("split bound: the design does not cover the free vectors uniformly"); }
    if (!anyFree || c < 1) fatal("split bound: empty design or no free vector");
    i128 capTerm = 0;
    for (int w = 1; w < 32; w++) if (Smask >> w & 1) { for (int j = 0; j < 30; j += 2) if (blk[gl[w][j]] < 0) goto incomplete_ok; fatal("split bound: complete hyperplane in the design"); incomplete_ok: capTerm += (i128)capN4[w] - ((i128)15 << 29); }
    capTerm <<= (m + 1);
    // largest admissible value of the half sum:  capTerm + 2^29 * half <= thrA * c * 2^(m+29) / thrB
    i128 lim = (thrA * c) << (m + 29); i128 halfMax = -1;
    if (lim >= capTerm * thrB) halfMax = (lim / thrB - capTerm) >> 29;   // floor; exact test repeated at the end
    if (halfMax < 0 && !Xout) return false;
    __m512i v[32]; uint32_t Mk[32]; for (int k = 0; k < m; k++) { v[k] = _mm512_setzero_si512(); Mk[k] = 0; }
    for (int a = 1; a < 32; a++) { int b0 = blk[LB(a, 0)], b1 = blk[LB(a, 1)]; if (b0 < 0) continue; if (b0 >= m || b1 >= m) fatal("split bound: block id");
        int n = 0; for (int w = 1; w < 32; w++) if ((Smask >> w & 1) && !__builtin_parity(a & w)) n++;
        __m512i cf = _mm512_set1_epi16((short)(c - n));
        v[b0] = _mm512_add_epi16(v[b0], _mm512_mullo_epi16(chi5w[LB(a, 0)], cf)); v[b1] = _mm512_add_epi16(v[b1], _mm512_mullo_epi16(chi5w[LB(a, 1)], cf));
        Mk[b0] ^= 1u << a; Mk[b1] ^= 1u << a; }
    __m512i Wt = _mm512_setzero_si512(); for (int k = 0; k < m; k++) { Wt = _mm512_add_epi16(Wt, v[k]); v[k] = _mm512_add_epi16(v[k], v[k]); }
    int inS[32], nS = 0, outS[32], nO = 0; for (int t = 1; t < 32; t++) { if (Smask >> t & 1) inS[nS++] = t; else outS[nO++] = t; }
    uint32_t D = 0; i128 half = 0; u64 n = (u64)1 << (m - 1), gray = 0;
    for (u64 i = 0; i < n; i++) {
        if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; D ^= Mk[k]; Wt = (gray >> k & 1) ? _mm512_sub_epi16(Wt, v[k]) : _mm512_add_epi16(Wt, v[k]); }
        // max over t and x of  Wt(x) - Wt(x+t) - 4*[t in S]*l_t   (all lanes stay within int16: |Wt| <= 46*29)
        __m512i acc = _mm512_set1_epi16(-32768);
        for (int j = 0; j < nO; j++) acc = _mm512_max_epi16(acc, _mm512_sub_epi16(Wt, _mm512_permutexvar_epi16(permX[outS[j]], Wt)));
        const int16_t *e = ell4 ? ell4 + i * 32 : nullptr;
        for (int j = 0; j < nS; j++) { int t = inS[j]; int l4 = e ? e[t] : 4 * OSCTAB[__builtin_popcount(D & hypMask[t])];
            acc = _mm512_max_epi16(acc, _mm512_sub_epi16(_mm512_sub_epi16(Wt, _mm512_permutexvar_epi16(permX[t], Wt)), _mm512_set1_epi16((short)l4))); }
        int best = hmax16_512(acc);
        if (nO > 0 && best < 0) fatal("split bound: negative term");
        half += best;
        if (!Xout && nO > 0 && half > halfMax) return false;   // the terms are >= 0 when some t is outside S
    }
    i128 X = capTerm + (half << 29);
    if (Xout) *Xout = X; if (cout) *cout = c;
    return X * thrB <= lim;
}
// Designs of a pair-root node (complete hyperplanes T_16 and T_w1; the 8 free vectors are a + <16, w1>-orthogonal coset):
// unions of the 7 classes w + <16, w1> (w outside <16, w1>; every free vector lies in 2 of the 4 members) and the full
// hyperplane T_(16^w1) (contains all 8 free vectors); design ds: bits 0..6 = classes, bit 7 = full hyperplane, c = 2*classes + full.
// The order in which the designs are tried is irrelevant for validity.
static bool USE_SPLIT = true, SPLIT_FRAMES = true, ORDER5 = true; static int SPLIT_MAXM = 14; static int SPLIT_ORDER[255];
static void splitInitOrder() {
    static const int pref[8] = {7, 6, 5, 3, 0, 2, 1, 4};   // rank of the number of classes j (j = 4 first, then 6, 5, 3, ...)
    vector<pair<int, int>> v; for (int ds = 1; ds < 256; ds++) { int j = __builtin_popcount(ds & 127), q = ds >> 7; int key = (q ? 0 : 8) + pref[j]; if (ds == 128) key = 1; v.push_back({key * 256 + ds, ds}); }
    sort(v.begin(), v.end()); for (int i = 0; i < 255; i++) SPLIT_ORDER[i] = v[i].second;
}
static void splitClasses(int w1, uint32_t *clsMask) {
    if (w1 < 1 || w1 > 31 || w1 == 16) fatal("split bound: second hyperplane");
    int wf = 16 ^ w1, ncls = 0, clsRep[8];
    for (int j = 0; j < 8; j++) clsMask[j] = 0;
    for (int w = 1; w < 32; w++) { if (w == 16 || w == w1 || w == wf) continue; int r = min(min(w, w ^ 16), min(w ^ w1, w ^ wf)); int id = -1; for (int j = 0; j < ncls; j++) if (clsRep[j] == r) id = j; if (id < 0) { if (ncls == 7) fatal("split bound: classes"); id = ncls; clsRep[ncls++] = r; } clsMask[id] |= 1u << w; }
    if (ncls != 7) fatal("split bound: classes");
    clsMask[7] = 1u << wf;
}
static bool consistent(const State &S, int w, const Cand &c, const u8 *sig) {
    int8_t mapQ[32], mapG[64]; memset(mapQ, -1, sizeof mapQ); memset(mapG, -1, sizeof mapG);
    for (int j = 0; j < 30; j++) { int g = S.blk[gl[w][j]]; if (g < 0) continue; int q = c.q[sig[j]];
        if (mapQ[q] < 0 && mapG[g] < 0) { mapQ[q] = (int8_t)g; mapG[g] = (int8_t)q; } else if (mapQ[q] != g || mapG[g] != q) return false; }
    return true;
}

struct Searcher {
    const RootData *R; Stats st; u64 rootOscW = 0; int rootOscM = 0;
    vector<vector<int>> seen; int tokCounter = 0;
    struct Leaf { array<int8_t, 62> p; u64 Ssum; int m; }; vector<Leaf> *collect = nullptr;   // directtest only
    // planted test: keep the members of Omega that agree with the placed labels and respect all clamps
    void filterAlive(State &S) {
        size_t wr = 0;
        for (size_t i = 0; i < S.alive.size(); i++) { int idx = S.alive[i]; const int8_t *P = GD->P[idx].data(); bool ok = true;
            int8_t ab[64], ba[64]; memset(ab, -1, sizeof ab); memset(ba, -1, sizeof ba);
            for (int c = 0; c < 62 && ok; c++) { int g = S.blk[c]; if (g < 0) continue; int q = P[c]; if (ab[g] < 0 && ba[q] < 0) { ab[g] = (int8_t)q; ba[q] = (int8_t)g; } else if (ab[g] != q || ba[q] != g) ok = false; }
            for (int t = 1; t < 32 && ok; t++) if (GD->h[idx][t] > S.clamp[t]) ok = false;
            if (ok) S.alive[wr++] = idx; }
        S.alive.resize(wr);
    }
    void plantPruned(const char *rule) { if (PLANT && !PLANT_NONE) { fprintf(stderr, "planted partition pruned by rule: %s\n", rule); fatal("planted-solution test failed"); } }
    // (A) count placed labels per hyperplane, score hyperplanes that became complete; returns false if the node is pruned
    bool refreshA(State &S, int *npOut, int *maskOut) {
        for (int w = 1; w < 32; w++) { npOut[w] = 30; if (S.complete[w]) continue;
            int np = 0, mask = 0; for (int j = 0; j < 30; j++) if (S.blk[gl[w][j]] >= 0) { np++; if (j >= 14 && !(j & 1)) mask |= 1 << (j / 2 - 7); }
            npOut[w] = np; maskOut[w] = mask;
            if (np == 30) { int v = w & 15; const vector<Cand> &CS = R->cands(v); const u8 *sig = R->sig[v];
                u64 val = exactH4(S, w); st.h4evals++;
                if (val > S.clamp[w]) return false;
                // self-check against the list (only when the consistent candidates of w are materialised)
                if (S.mat[w]) { bool found = false;
                    for (int ci : S.cur[w]) { st.candChecks++; if (consistent(S, w, CS[ci], sig)) { found = true; if (CS[ci].N4 != val) fatal("list value differs from exact evaluation"); } }
                    if (!found && val > FloorCap) fatal("complete hyperplane above the floor is not in the list (list incomplete or candidate generation bug)"); }
                S.complete[w] = 1; S.val[w] = val; S.cur[w].clear(); }
        }
        return true;
    }
    // (B) candidate lists of the incomplete hyperplanes whose placed labels changed
    void refreshB(State &S, const int *npIn, const int *maskIn) {
        for (int w = 1; w < 32; w++) { if (S.complete[w]) continue;
            int np = npIn[w], mask = maskIn[w]; int v = w & 15; const vector<Cand> &CS = R->cands(v); const u8 *sig = R->sig[v];
            if (np == S.npRef[w]) continue;
            if (S.mat[w]) { S.checked[w] = 0; }
            else if (np == 22 && planeIdx[mask] >= 0 && __builtin_popcount(mask) == 4) {
                S.cur[w].clear();
                if (R->cls[v] >= 0) {
                    u8 ids[30]; int cmask = 0; for (int j = 0; j < 30; j++) { int g = S.blk[gl[w][j]]; ids[sig[j]] = (u8)(g < 0 ? 63 : g); if (g >= 0 && j >= 14 && !(j & 1)) cmask |= 1 << (sig[j] / 2 - 7); }
                    if (planeIdx[cmask] < 0) fatal("relabelled plane is not a plane");
                    u64 key = key22(ids, cmask); const auto &ix = classes[R->cls[v]].idx[planeIdx[cmask]];
                    auto lo = lower_bound(ix.begin(), ix.end(), make_pair(key, -1));
                    for (auto it = lo; it != ix.end() && it->first == key; ++it) if (CS[it->second].N4 <= R->N40) S.cur[w].push_back(it->second);
                }
                S.mat[w] = 1; S.checked[w] = (int)S.cur[w].size();
            } else if (np > 14) { S.cur[w].clear(); for (size_t i = 0; i < CS.size(); i++) { if (CS[i].N4 > R->N40) continue; st.candChecks++; if (consistent(S, w, CS[i], sig)) S.cur[w].push_back((int)i); } S.mat[w] = 1; S.checked[w] = (int)S.cur[w].size(); }
            S.npRef[w] = (u8)np;
        }
    }
    // leaf test K > tau with the exact omega_5 (computed only if the lower bound lbW/2^lbM does not already decide)
    bool leafAbove(const int8_t *blk, int m, u64 Ssum, u64 lbW, int lbM) {
        if (!kExceeds(Ssum, m, 0, lbW, lbM)) return false;
        State Q; memcpy(Q.blk, blk, 62); Q.m = m; Q.nplaced = 62; for (int w = 0; w < 32; w++) Q.complete[w] = 1;
        Q.oscW = oscExactComplete(blk, m); Q.oscM = m; Q.oscC = 31; st.leafOsc++;
        if (LEAFCHECK || (st.leafOsc & 127) == 1) { State Q2 = Q; computeOsc(Q2); st.leafOscChecked++; if (Q2.oscW != Q.oscW || Q2.oscM != Q.oscM) fatal("exact omega_5 of a leaf: vectorised and scalar evaluation differ"); }
        bool ab = kExceeds(Ssum, m, 0, Q.oscW, Q.oscM);
        if (ab) { array<int8_t, 62> a; memcpy(a.data(), blk, 62); st.above.push_back(a); st.aboveVal.push_back({Ssum, (u64)m, Q.oscW, (u64)Q.oscM}); st.aboveN++; if (LISTMODE && st.above.size() >= LISTFLUSH) st.flushAbove(); }
        #pragma omp critical
        { if (FLOG && LEAFLINES < LEAFCAP) { LEAFLINES++; fprintf(FLOG, "LEAF 13440*H_5=%.6f (Phi_5=%llu/2^%d) omega_5=%llu/(16*2^%d)=%.6f %s partition ", 3360.0 + 1680.0 / 31.0 * (double)Ssum / (double)((u64)1 << m), (unsigned long long)Ssum, m, (unsigned long long)Q.oscW, Q.oscM, (double)Q.oscW / 16.0 / (double)((u64)1 << Q.oscM), ab ? "ABOVE" : "not above"); for (int i = 0; i < 62; i++) fputc(enc(blk[i]), FLOG); fputc('\n', FLOG); } }
        return ab;
    }
    // Direct mode: place the free coefficient vectors one at a time in all pair-free ways; bound = additive penalty bound
    // (exact evaluation when nothing is free).  Clamps and hyperplane sums are not used below this point.
    // Entry of every node of direct mode (complete partitions included: nfree = 0).  Pattern rules act here and nowhere else:
    // a node with the pattern of a rule that is switched on is closed; every other node is passed on unchanged to directNode.
    void directSolve(int8_t *blk, int m, int nfree, vector<int> &alive, int depth, u64 lbW, int lbM, bool f2) {
        if (ANYRULE) { int w = -1, r = patternOf(blk, &w);
            if (r >= 0) { st.dnodes[min(nfree, 8)]++; st.prClosed[r][min(nfree, 8)]++;
                if (PLANT) for (int idx : alive) { if (PRULES[r].test(GD->P[idx].data()) < 0) fatal("planted test: an image of the planted partition lies below a node closed by a pattern rule and does not have the pattern"); GD->found[idx] = 1; st.plantClosed++; }
                else closedRecord(r, blk, nfree, w, st.closedDig);
                return; } }
        else if (TOPCOUNT && !st.inTC) { int pl = tbNode(blk);
            if (nfree == 0) { u64 a0 = st.aboveN; directNode(blk, m, nfree, alive, depth, lbW, lbM, f2); if (pl >= 0) st.outTB++; if (st.aboveN > a0) { if (pl >= 0) st.outAboveTB++; else st.outAboveNot++; } return; }
            if (pl >= 0) { st.tcFirst[min(nfree, 8)]++; u64 c0 = st.completes, a0 = st.aboveN; double t0 = omp_get_wtime(); st.inTC = true;
                directNode(blk, m, nfree, alive, depth, lbW, lbM, f2);
                st.inTC = false; st.tBelow += omp_get_wtime() - t0; st.tcCompletes += st.completes - c0; st.tcAbove += st.aboveN - a0; return; } }
        directNode(blk, m, nfree, alive, depth, lbW, lbM, f2);
    }
    static void helpChild(int8_t *b, int m2, int nf1, int dp1, u64 lbW, int lbM, bool f2);
    void directNode(int8_t *blk, int m, int nfree, vector<int> &alive, int depth, u64 lbW, int lbM, bool f2) {
        st.dnodes[min(nfree, 8)]++;
        if (nfree == 0) {
            u64 Ssum = sweep5blk(blk, m); st.completes++;
            if (collect) { Leaf L; memcpy(L.p.data(), blk, 62); L.Ssum = Ssum; L.m = m; collect->push_back(L); if (DIRECT_NOBOUND) return; }
            if (!st.haveBest || (i128)Ssum << st.bestM > (i128)st.bestS << m) { st.bestS = Ssum; st.bestM = m; memcpy(st.bestP.data(), blk, 62); st.haveBest = true; }
            bool ab = leafAbove(blk, m, Ssum, lbW, lbM);
            if (PLANT) { if (!ab && !PLANT_NONE) fatal("planted test: leaf not above tau (direct mode)"); if (ab) for (int idx : alive) { GD->found[idx] = 1; st.plantLeaves++; if (f2) st.plantF2++; } }
            return;
        }
        PenChild pc;
        if (!DIRECT_NOBOUND) {
            if (m > PEN_MAXM || nfree > 8) {   // penalty bound not available: direct bound L4 (with nog13: no bound, as in v3)
                st.dnopen++;
                if (m > 30) fatal("direct mode: too many blocks");
                if (USE_G13 && !kExceeds(sweep5blk(blk, m), m, nfree, lbW, lbM)) { st.dpruned[min(nfree, 8)]++; plantPruned("direct bound (direct mode)"); return; } }
            else { i128 pa, pb2; penThresh(lbW, lbM, pa, pb2); if (penBound(blk, m, DPEN_R > 0 ? DPEN_R : PEN_R, pa, pb2, nullptr, nullptr, USE_G13 ? &pc : nullptr)) { st.dpruned[min(nfree, 8)]++; plantPruned("additive penalty bound (direct mode)"); return; } } }
        int a; int nch = 0;
        if ((m + 1) * (m + 1) > 2048) fatal("direct mode: too many blocks");
        int8_t l0[2048], l1[2048];
        if (pc.n >= 0) { a = pc.a; nch = pc.n; memcpy(l0, pc.k0, nch); memcpy(l1, pc.k1, nch); st.dskipped += (u64)((long)m * m + m + 1 - nch); }
        else { a = 1; while (a < 32 && blk[LB(a, 0)] >= 0) a++; for (int k = 0; k <= m; k++) for (int k2 = 0; k2 <= m; k2++) { if (k2 == k && k < m) continue; l0[nch] = (int8_t)k; l1[nch] = (int8_t)k2; nch++; } }
        if (a < 1 || a >= 32 || blk[LB(a, 0)] >= 0 || blk[LB(a, 1)] >= 0) fatal("direct mode: no free coefficient vector");
        size_t covered = 0;
        for (int i = 0; i < nch; i++) { int k = l0[i], k2 = (l1[i] == m && k == m) ? m + 1 : l1[i];   // (m, m) means two different new blocks
            blk[LB(a, 0)] = (int8_t)k; blk[LB(a, 1)] = (int8_t)k2; int m2 = max(m, max(k, k2) + 1);
            if (PLANT) { vector<int> al2; for (int idx : alive) { const int8_t *P = GD->P[idx].data(); bool ok = true; int8_t ab[64], ba[64]; memset(ab, -1, sizeof ab); memset(ba, -1, sizeof ba);
                    for (int c = 0; c < 62 && ok; c++) { int g = blk[c]; if (g < 0) continue; int q = P[c]; if (ab[g] < 0 && ba[q] < 0) { ab[g] = (int8_t)q; ba[q] = (int8_t)g; } else if (ab[g] != q || ba[q] != g) ok = false; }
                    if (ok) al2.push_back(idx); }
                covered += al2.size(); if (!al2.empty()) directSolve(blk, m2, nfree - 1, al2, depth + 1, lbW, lbM, f2); }
            else if (TEAM && nfree >= HELP_MINFREE && !collect && (HELP_TEST ? HELP_PENDING.load(std::memory_order_relaxed) < 64 : HELP_IDLE.load(std::memory_order_relaxed) > HELP_PENDING.load(std::memory_order_relaxed))) {
                // (HP) hand this child over: a copy of the labels; it is searched by directSolve on the searcher of the thread that takes it
                struct Child { int8_t b[62]; } ch; memcpy(ch.b, blk, 62); HELP_PENDING.fetch_add(1); HELP_GIVEN.fetch_add(1);
                int nf1 = nfree - 1, dp1 = depth + 1;
                #pragma omp task firstprivate(ch, m2, nf1, dp1, lbW, lbM, f2)
                helpChild(ch.b, m2, nf1, dp1, lbW, lbM, f2);
            }
            else directSolve(blk, m2, nfree - 1, alive, depth + 1, lbW, lbM, f2);
        }
        blk[LB(a, 0)] = -1; blk[LB(a, 1)] = -1;
        if (PLANT && !PLANT_NONE && covered != alive.size()) fatal("planted test: completion lost or duplicated at a direct branching step");
    }
    // make entries [0, upto) of cur[w] consistent (dropping inconsistent ones); returns false if the list ends before upto
    bool ensure(State &S, int w, int upto) {
        vector<int> &cu = S.cur[w]; int &ck = S.checked[w]; if (ck >= upto) return true;
        const vector<Cand> &cs = R->cands(w & 15); const u8 *sig = R->sig[w & 15];
        int rd = ck, wr = ck, n = (int)cu.size();
        while (rd < n && wr < upto) { st.candChecks++; if (consistent(S, w, cs[cu[rd]], sig)) cu[wr++] = cu[rd]; rd++; }
        if (rd > wr) { cu.erase(cu.begin() + wr, cu.begin() + rd); }
        ck = wr; return ck >= upto;
    }
    u64 dcapOf(State &S, int w) {
        int np = 0; for (int j = 0; j < 30; j++) if (S.blk[gl[w][j]] >= 0) np++;
        if (S.dcapNp[w] != np) { S.dcap[w] = directCapH4(S, w); S.dcapNp[w] = (u8)np; st.dcaps++; }
        return S.dcap[w];
    }
    u64 capOf(State &S, int w) {
        int v = w & 15; u64 cl = S.clamp[w];
        const vector<Cand> &cs = R->cands(v); // sorted by N4 descending
        if (S.mat[w]) { for (int i = 0; ensure(S, w, i + 1); i++) if (cs[S.cur[w][i]].N4 <= cl) return cs[S.cur[w][i]].N4; return min(min(cl, FloorCap), dcapOf(S, w)); }
        size_t lo = 0, hi = cs.size(); while (lo < hi) { size_t mid = (lo + hi) / 2; if (cs[mid].N4 > cl) lo = mid + 1; else hi = mid; }
        if (lo < cs.size()) return cs[lo].N4; return min(cl, FloorCap);
    }
    // (G14) exhaustive search over the 255 designs of a pair-root node; true iff one of them proves K <= tau for all completions
    bool splitCut(const State &S, int w1, const u64 *cap) {
        uint32_t clsMask[8]; splitClasses(w1, clsMask);
        static thread_local vector<int16_t> ell; splitEll(S.blk, S.m, S.complete, SPLIT_FRAMES, ell);
        i128 A, B; penThresh(S.oscW, S.oscM, A, B);
        for (int i = 0; i < 255; i++) { int ds = SPLIT_ORDER[i]; uint32_t Sm = 0; for (int j = 0; j < 8; j++) if (ds >> j & 1) Sm |= clsMask[j];
            st.splitDesigns++;
            if (splitEval(S.blk, S.m, cap, Sm, A, B, nullptr, nullptr, ell.data())) { st.splitCutC[2 * __builtin_popcount(ds & 127) + (ds >> 7)]++; return true; } }
        return false;
    }
    // place candidate c on hyperplane w in all ways (identification of free blocks), call solve on each child
    void placeCand(const State &S, int w, const Cand &c0, const u64 *newClamp, int depth) {
        Cand c; c.N4 = c0.N4; { const u8 *sig = R->sig[w & 15]; for (int j = 0; j < 30; j++) c.q[j] = c0.q[sig[j]]; }
        int8_t mapQ[32]; memset(mapQ, -1, sizeof mapQ); bool usedG[64] = {false};
        for (int j = 0; j < 30; j++) { int g = S.blk[gl[w][j]]; if (g >= 0) { mapQ[c.q[j]] = (int8_t)g; usedG[g] = true; } }
        int freeIds[32], nfree = 0; for (int j = 0; j < 30; j++) if (S.blk[gl[w][j]] < 0 && mapQ[c.q[j]] < 0) { bool seen = false; for (int i = 0; i < nfree; i++) if (freeIds[i] == c.q[j]) seen = true; if (!seen) freeIds[nfree++] = c.q[j]; }
        int outside[64], nout = 0; for (int g = 0; g < S.m; g++) if (!usedG[g]) outside[nout++] = g;
        int choice[32]; bool usedOut[64] = {false};
        function<void(int)> rec = [&](int i) {
            if (i == nfree) {
                State C = S; int8_t mq[32]; memcpy(mq, mapQ, sizeof mq);
                for (int t = 0; t < nfree; t++) mq[freeIds[t]] = (int8_t)(choice[t] >= 0 ? choice[t] : C.m++);
                for (int j = 0; j < 30; j++) { int g = gl[w][j]; if (C.blk[g] < 0) { C.blk[g] = mq[c.q[j]]; C.nplaced++; } }
                for (int t = 1; t < 32; t++) C.clamp[t] = newClamp[t];
                if (depth == 0) for (int t = 0; t < nfree; t++) if (choice[t] >= 0) C.f2 = true;
                C.complete[w] = 1; C.val[w] = c.N4; C.cur[w].clear(); st.h4evals++;
                if (exactH4(C, w) != c.N4) fatal("placed candidate does not have its listed value");
                solve(C, depth + 1); return;
            }
            choice[i] = -1; rec(i + 1);
            for (int o = 0; o < nout; o++) if (!usedOut[o]) { usedOut[o] = true; choice[i] = outside[o]; rec(i + 1); usedOut[o] = false; }
        };
        rec(0);
    }
    void solve(State &S, int depth) {
        if ((ANYRULE || TOPCOUNT) && S.nplaced >= 48) fatal("pattern rules: node with 48 or more placed labels outside direct mode");
        st.nodes++; st.depthMax = max<u64>(st.depthMax, depth); st.byDepth[min(depth, 15)]++;
        int myTok = 0;
        if (PLANT) { if (depth >= 60) fatal("planted test: depth"); filterAlive(S); if (S.alive.empty()) return; for (int idx : S.alive) seen[depth][idx] = S.tok; myTok = ++tokCounter; S.tok = myTok; }
        const int dd = min(depth, 15);
        int npNow[32], maskNow[32];
        { double t0 = omp_get_wtime(); bool ok = refreshA(S, npNow, maskNow); st.tRefresh += omp_get_wtime() - t0; if (!ok) { st.why[dd][0]++; plantPruned("complete hyperplane above its clamp"); return; } }
        // Order of the node tests (irrelevant for validity).  v4order: quick penalty round, sum, D-only oscillation, full penalty
        // bound, oscillation sweep.  Default (v5): sum, D-only oscillation, quick penalty round, oscillation sweep, split bound,
        // full penalty bound (omitted where direct mode follows, whose first step is the same penalty bound).
        bool quickDone = false;
        if (!ORDER5 && PEN_R > 0 && PEN_QUICK > 0 && S.nplaced < 62 && S.penNp != S.nplaced) { quickDone = true; st.penQuick++; double t0 = omp_get_wtime(); i128 pa, pb2; penThresh(S.oscW, S.oscM, pa, pb2); bool pr = penBound(S.blk, S.m, PEN_QUICK, pa, pb2, nullptr); st.tPen += omp_get_wtime() - t0;
            if (pr) { st.penQuickPruned++; st.why[dd][5]++; plantPruned("additive penalty bound (quick)"); return; } }
        { double t0 = omp_get_wtime(); refreshB(S, npNow, maskNow); st.tRefresh += omp_get_wtime() - t0; }
        u64 cap[32]; i128 sumC, total; int bestT = -1, bestCnt = INT_MAX; bool bestUnl = false;
        // (G14) pair-root node: exactly T_16 and one more hyperplane T_w1 complete, 8 free vectors
        int splitW1 = 0; bool splitTried = false; i128 splitTotal = 0;
        if (USE_SPLIT && S.nplaced == 46 && S.m <= SPLIT_MAXM && S.complete[16]) { int nc = 0, w1 = 0; for (int w = 1; w < 32; w++) if (S.complete[w]) { nc++; if (w != 16) w1 = w; } if (nc == 2) splitW1 = w1; }
        for (;;) {
            sumC = 0; total = 0;
            { double t0 = omp_get_wtime(); for (int w = 1; w < 32; w++) { if (S.complete[w]) { sumC += S.val[w]; continue; } cap[w] = capOf(S, w); total += cap[w]; } st.tCaps += omp_get_wtime() - t0; }
            total += sumC;
            if (!exceeds(S, total)) { st.why[dd][1]++; plantPruned("hyperplane sum"); return; }
            { int nc = 0; for (int w = 1; w < 32; w++) nc += S.complete[w];
              bool needOsc = (nc != S.oscC); u64 need = 0;
              if (needOsc) { need = oscNeed(total, S.m); st.oscD++; double t0 = omp_get_wtime();
                  u64 wd = oscSweepD(S, need); st.tOscD += omp_get_wtime() - t0; if (wd >= need) { st.oscDPruned++; st.why[dd][2]++; plantPruned("oscillation term (D only)"); return; } }
              // (G14) order with the split bound: full oscillation sweep first (its OscLB is then used by the split bound and
              // the penalty bound of this node), then the split bound, then the penalty bound.  The order of the tests does not
              // affect validity; with nosplit the order of v4 is kept.
              if (ORDER5 && !quickDone && PEN_R > 0 && PEN_QUICK > 0 && S.nplaced < 62 && S.penNp != S.nplaced) { quickDone = true; st.penQuick++; double t0 = omp_get_wtime(); i128 pa, pb2; penThresh(S.oscW, S.oscM, pa, pb2); bool pr = penBound(S.blk, S.m, PEN_QUICK, pa, pb2, nullptr); st.tPen += omp_get_wtime() - t0;
                  if (pr) { st.penQuickPruned++; st.why[dd][5]++; plantPruned("additive penalty bound (quick)"); return; } }
              if (ORDER5 && needOsc) { double t0 = omp_get_wtime(); u64 wf = oscSweep(S, need); st.tOsc += omp_get_wtime() - t0; st.oscs++; S.oscW = wf; S.oscM = S.m; S.oscC = nc; needOsc = false;
                  if (wf >= need) { st.oscPruned++; st.why[dd][4]++; plantPruned("oscillation term"); return; } }
              if (splitW1 && (!splitTried || total != splitTotal)) { splitTried = true; splitTotal = total; st.splitCalls++; double t0 = omp_get_wtime(); bool cut = splitCut(S, splitW1, cap); st.tSplit += omp_get_wtime() - t0;
                  if (cut) { st.splitPruned++; plantPruned("weighted split bound"); return; } }
              const bool directNext = ORDER5 && (62 - S.nplaced + 1) / 2 <= DIRECT_F;
              if (PEN_R > 0 && S.nplaced < 62 && S.penNp != S.nplaced && !directNext) { S.penNp = S.nplaced; st.penCalls++; st.penByM[min(S.m, 19)]++; int ru = 0; double t0 = omp_get_wtime();
                  i128 pa, pb2; penThresh(S.oscW, S.oscM, pa, pb2); bool pr = penBound(S.blk, S.m, PEN_R, pa, pb2, nullptr, &ru); st.tPen += omp_get_wtime() - t0;
                  if (pr) { st.penPruned++; st.why[dd][3]++; st.penRoundsHist[ru == 0 ? 0 : min(7, 32 - __builtin_clz((unsigned)ru))]++; plantPruned("additive penalty bound"); return; }
                  st.penFailByM[min(S.m, 19)]++; }
              if (needOsc) { double t0 = omp_get_wtime(); u64 wf = oscSweep(S, need); st.tOsc += omp_get_wtime() - t0; st.oscs++; S.oscW = wf; S.oscM = S.m; S.oscC = nc;
                  if (wf >= need) { st.oscPruned++; st.why[dd][4]++; plantPruned("oscillation term"); return; } } }
            if (S.nplaced == 62) break;
            // (G3') single-hyperplane rule: every incomplete T satisfies h_T > cap_T - (total - 31 tau).  Count the
            // list members of T that are consistent, within the clamp and above that bound; pick the T with fewest options.
            bestT = -1; bestCnt = INT_MAX; bestUnl = false; bool changed = false;
            for (int w = 1; w < 32; w++) { if (S.complete[w] || !S.mat[w] || S.clamp[w] <= FloorCap) continue;
                const vector<Cand> &cs = R->cands(w & 15); i128 base = total - cap[w]; int cnt = 0;
                for (int i = 0; ensure(S, w, i + 1); i++) { u64 n = cs[S.cur[w][i]].N4; if (n > S.clamp[w]) continue; if (!exceeds(S, base + n)) break; cnt++; if (cnt > bestCnt) break; }
                if (cnt == 0) { S.clamp[w] = FloorCap; changed = true; continue; }   // T cannot be a list member: h_T <= floor
                bool unl = exceeds(S, base + FloorCap) && exceeds(S, base + min(FloorCap, dcapOf(S, w)));
                if (cnt + (unl ? 1 : 0) < bestCnt) { bestCnt = cnt + (unl ? 1 : 0); bestT = w; bestUnl = unl; }
            }
            if (changed) continue;
            if (bestT >= 0) break;
            // no selectable hyperplane: materialise one that has only its frame (or an irregular set) placed
            int um = -1; for (int w = 1; w < 32; w++) if (!S.complete[w] && !S.mat[w] && S.clamp[w] > FloorCap && R->cls[w & 15] >= 0) { um = w; break; }
            if (um < 0) break;
            { const vector<Cand> &cs = R->cands(um & 15); const u8 *sig = R->sig[um & 15]; S.cur[um].clear(); st.fullMat++;
              for (size_t i = 0; i < cs.size(); i++) { if (cs[i].N4 > R->N40) continue; st.candChecks++; if (consistent(S, um, cs[i], sig)) S.cur[um].push_back((int)i); }
              S.mat[um] = 1; S.checked[um] = (int)S.cur[um].size(); }
        }
        if (PLANT) { size_t before = S.alive.size(); filterAlive(S); if (S.alive.size() != before && !PLANT_NONE) fatal("planted test: a deduced clamp excludes a planted completion"); }
        int unplacedA = (62 - S.nplaced + 1) / 2;
        if (S.nplaced == 62) {
            u64 Ssum = sweep5(S); st.completes++;
            if (!st.haveBest || (i128)Ssum << st.bestM > (i128)st.bestS << S.m) { st.bestS = Ssum; st.bestM = S.m; memcpy(st.bestP.data(), S.blk, 62); st.haveBest = true; }
            bool ab = leafAbove(S.blk, S.m, Ssum, S.oscW, S.oscM);
            if (PLANT) { if (!ab && !PLANT_NONE) fatal("planted test: leaf not above tau"); if (ab) for (int idx : S.alive) { GD->found[idx] = 1; st.plantLeaves++; if (S.f2) st.plantF2++; } }
            return;
        }
        if (unplacedA <= 2) { u64 Ssum = sweep5(S); if (!kExceeds(Ssum, S.m, unplacedA, S.oscW, S.oscM)) { st.prunedDirect++; plantPruned("direct bound"); return; } }
        st.expanded[min(depth, 15)]++;
        if (PEN_R > 0 && unplacedA <= DIRECT_F) { st.dcalls++; double t0 = omp_get_wtime(); int8_t b2[62]; memcpy(b2, S.blk, 62);
            directSolve(b2, S.m, unplacedA, S.alive, depth + 1, S.oscW, S.oscM, S.f2); st.tDirect += omp_get_wtime() - t0; return; }
        if (bestT >= 0) {
            int w = bestT; const vector<Cand> &cs = R->cands(w & 15); i128 base = total - cap[w];
            u64 nc[32]; for (int t = 1; t < 32; t++) nc[t] = S.clamp[t];
            for (int i = 0; ensure(S, w, i + 1); i++) { const Cand &c = cs[S.cur[w][i]]; if (c.N4 > S.clamp[w]) continue; if (!exceeds(S, base + c.N4)) break; placeCand(S, w, c, nc, depth); }
            if (bestUnl) { State C = S; C.clamp[w] = FloorCap; solve(C, depth + 1); }
            if (PLANT && !PLANT_NONE) for (int idx : S.alive) if (seen[depth + 1][idx] != myTok) fatal("planted test: completion lost at a hyperplane branching step");
            return;
        }
        // every incomplete hyperplane is now capped at the floor (or has no class): place one coefficient vector in all ways
        st.labelBranch[unplacedA]++;
        int a = 1; while (a < 32 && S.blk[LB(a, 0)] >= 0 && S.blk[LB(a, 1)] >= 0) a++;
        if (a == 32) fatal("no unplaced coefficient vector");
        if (S.blk[LB(a, 0)] >= 0 || S.blk[LB(a, 1)] >= 0) fatal("half placed coefficient vector");
        for (int k = 0; k <= S.m; k++) for (int k2 = 0; k2 <= S.m + (k == S.m ? 1 : 0); k2++) { if (k2 == k) continue;
            State D = S; D.blk[LB(a, 0)] = (int8_t)k; D.blk[LB(a, 1)] = (int8_t)k2; D.nplaced += 2; D.m = max(S.m, max(k, k2) + 1);
            solve(D, depth + 1); }
        if (PLANT && !PLANT_NONE) for (int idx : S.alive) if (seen[depth + 1][idx] != myTok) fatal("planted test: completion lost at a label branching step");
    }
    // pair root: T_16 = root, T_w1 = candidate c1
    void pairRoot(int w1, const Cand &c1) {
        State S; memset(S.blk, -1, sizeof S.blk); for (int i = 0; i < 30; i++) S.blk[i] = (int8_t)R->r0[i]; S.m = R->m0; S.nplaced = 30;
        memset(S.complete, 0, sizeof S.complete); memset(S.mat, 0, sizeof S.mat);
        for (int w = 1; w < 32; w++) { S.clamp[w] = c1.N4; S.npRef[w] = 14; S.val[w] = 0; S.checked[w] = 0; S.dcapNp[w] = 0; S.dcap[w] = 0; }
        S.oscW = rootOscW; S.oscM = rootOscM; S.oscC = 1; S.penNp = -1;
        S.complete[16] = 1; S.val[16] = R->N40; S.clamp[16] = R->N40; S.clamp[w1] = c1.N4; S.npRef[w1] = 14;
        if (PLANT) { array<u8, 30> q; const u8 *sig = R->sig[w1 & 15]; for (int j = 0; j < 30; j++) q[j] = c1.q[sig[j]]; rgsNorm(q); string key((const char *)q.data(), 30);
            auto it = GD->byT1[w1].find(key); if (it == GD->byT1[w1].end()) return; S.alive = it->second; S.tok = 0;
            if (seen.empty()) seen.assign(64, vector<int>(GD->P.size(), -1)); }
        u64 nc[32]; for (int t = 1; t < 32; t++) nc[t] = S.clamp[t];
        st.pairRoots++;
        placeCand(S, w1, c1, nc, 0);
    }
};

// (HP) a handed-over child: searched on the searcher of the thread that runs the task
void Searcher::helpChild(int8_t *b, int m2, int nf1, int dp1, u64 lbW, int lbM, bool f2) {
    int tid = omp_get_thread_num(); HELP_PENDING.fetch_sub(1);
    bool wasIdle = HELP_FLAG[tid]; if (wasIdle) { HELP_FLAG[tid] = 0; HELP_IDLE.fetch_sub(1); }
    vector<int> noalive; double t0 = omp_get_wtime();
    TEAM[tid].directSolve(b, m2, nf1, noalive, dp1, lbW, lbM, f2);
    TEAM[tid].st.tDirect += omp_get_wtime() - t0;
    if (wasIdle) { HELP_FLAG[tid] = 1; HELP_IDLE.fetch_add(1); }
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: d5glue orbits4.txt tau_num tau_den floor_num floor_den outprefix [shard=i/n] [roots=a-b] [pen=R] [directf=F] [gamma=n/d] [listmode] (see the head of the source for all options)\n"); return 1; }
    string listf = argv[1]; TP = atoll(argv[2]); TQ = atoll(argv[3]); FP = atoll(argv[4]); FQ = atoll(argv[5]); string outp = argv[6];
    int shI = 0, shN = 1; long rootA = 0, rootB = LONG_MAX;
    for (int i = 7; i < argc; i++) { if (!strncmp(argv[i], "shard=", 6)) sscanf(argv[i] + 6, "%d/%d", &shI, &shN); if (!strncmp(argv[i], "roots=", 6)) sscanf(argv[i] + 6, "%ld-%ld", &rootA, &rootB);
        if (!strncmp(argv[i], "piece=", 6)) { char pc; if (sscanf(argv[i] + 6, "%d/%d%c", &PIECE_I, &PIECE_N, &pc) != 2 || PIECE_N < 2 || PIECE_N > 65536 || PIECE_I < 0 || PIECE_I >= PIECE_N) fatal("piece=p/P needs 0 <= p < P and 2 <= P <= 65536"); }
        if (!strcmp(argv[i], "tasktimes")) TASKTIMES = true; if (!strcmp(argv[i], "nohelp")) HELP = false; if (!strcmp(argv[i], "helptest")) HELP_TEST = true;
        if (!strncmp(argv[i], "helpmin=", 8)) { HELP_MINFREE = atoi(argv[i] + 8); if (HELP_MINFREE < 1 || HELP_MINFREE > 8) fatal("helpmin=K needs 1 <= K <= 8"); }
        if (!strncmp(argv[i], "pen=", 4)) PEN_R = atoi(argv[i] + 4); if (!strncmp(argv[i], "penmaxm=", 8)) PEN_MAXM = atoi(argv[i] + 8); if (!strcmp(argv[i], "ceilsqrt")) OSCTAB = CEILSQRT; if (!strncmp(argv[i], "plant=", 6)) PLANT = true; if (!strncmp(argv[i], "directf=", 8)) DIRECT_F = atoi(argv[i] + 8); if (!strncmp(argv[i], "penquick=", 9)) PEN_QUICK = atoi(argv[i] + 9); if (!strncmp(argv[i], "gamma=", 6)) { GAMD = 1; sscanf(argv[i] + 6, "%lld/%lld", &GAMN, &GAMD); } if (!strcmp(argv[i], "nostab")) USE_STAB = false; if (!strcmp(argv[i], "nog13")) USE_G13 = false; if (!strncmp(argv[i], "dpen=", 5)) DPEN_R = atoi(argv[i] + 5);
        if (!strcmp(argv[i], "topclose")) PRULES[0].on = true; if (!strcmp(argv[i], "topcount")) TOPCOUNT = true; if (!strcmp(argv[i], "closednodes")) CLOSEDNODES = true;
        if (!strncmp(argv[i], "plantfile=", 10)) { PLANT = true; PLANTFILE = argv[i] + 10; } if (!strncmp(argv[i], "plantjobs=", 10)) PLANTJOBS = max(1, atoi(argv[i] + 10));
        if (!strcmp(argv[i], "leafcheck")) LEAFCHECK = true; if (!strcmp(argv[i], "listmode")) { LISTMODE = true; LEAFCAP = 0; } if (!strncmp(argv[i], "listflush=", 10)) { LISTFLUSH = (size_t)atoll(argv[i] + 10); if (LISTFLUSH < 1) fatal("listflush"); } if (!strcmp(argv[i], "v4order")) ORDER5 = false; if (!strcmp(argv[i], "nosplit")) USE_SPLIT = false; if (!strcmp(argv[i], "splitnoframes")) SPLIT_FRAMES = false; if (!strncmp(argv[i], "splitmaxm=", 10)) SPLIT_MAXM = atoi(argv[i] + 10); }
    if (PEN_MAXM > 16) fatal("penmaxm <= 16");
    if (SPLIT_MAXM > 16) fatal("splitmaxm <= 16");
    if (!ORDER5 && USE_SPLIT) fatal("v4order needs nosplit");
    if (LISTMODE && PLANT) fatal("listmode cannot be combined with plant");
    if (PIECE_N > 1 && (PLANT || !LISTMODE)) fatal("piece= needs listmode (pieces exist for list runs only, not for planted tests)");
    for (int r = 0; r < NPRULES; r++) if (PRULES[r].on) ANYRULE = true;
    if (ANYRULE && TOPCOUNT) fatal("topcount cannot be combined with a pattern rule");
    if ((ANYRULE || TOPCOUNT) && !LISTMODE && !PLANT) fatal("pattern rules and topcount need listmode (or plant)");
    if (TOPCOUNT && PLANT) fatal("topcount cannot be combined with plant");
    if ((ANYRULE || TOPCOUNT) && (PEN_R <= 0 || DIRECT_F < 8)) fatal("pattern rules act in direct mode: they need pen > 0 and directf >= 8");
    if (CLOSEDNODES && (!ANYRULE || PLANT)) fatal("closednodes needs a pattern rule in list mode");
    { Sha256 t; t.update("abc", 3); t.finish(); if (hex256(t.h) != "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") fatal("sha256 self-test"); }
    tbInit();
    splitInitOrder();
    buildG4();
    // Only proven values of Gamma are accepted (reductions/d6-feasibility.md): 224 (plain H_5), 832/3 = Gamma_6 (valid for D >= 6),
    // 290 <= Gamma_7 (D >= 7), 589/2 <= Gamma_10 (D >= 10).
    const char *gammaValid = nullptr;
    if (GAMN == 224 && GAMD == 1) gammaValid = "H_5"; else if (GAMN == 832 && GAMD == 3) gammaValid = "H_D,D>=6"; else if (GAMN == 290 && GAMD == 1) gammaValid = "H_D,D>=7"; else if (GAMN == 589 && GAMD == 2) gammaValid = "H_D,D>=10";
    if (!gammaValid) fatal("gamma must be one of 224, 832/3, 290, 589/2");
    if (TQ < 1 || TQ > 4096) fatal("need 1 <= tau_den <= 4096");
    if (PLANT) omp_set_num_threads(1);
    if (!PLANT && (i128)TP * FQ < (i128)FP * TQ) fatal("tau must be >= floor");
    FloorCap = (u64)((((i128)FP) << 30) / ((i128)448 * FQ)); SUMRHS = ((i128)31 * TP) << 30;
    // geometry
    for (int w = 1; w < 32; w++) { int k = 0; hypA[w][0] = 0; for (int a = 1; a < 32; a++) if (!__builtin_parity(a & w)) hypA[w][++k] = a; if (k != 15) fatal("hyperplane size");
        for (int i = 0; i < 16; i++) for (int j = 0; j < 16; j++) if ((hypA[w][i] ^ hypA[w][j]) != hypA[w][i ^ j]) fatal("sorted subspace lemma");
        memset(loc[w], -1, 62); for (int i = 1; i <= 15; i++) for (int b = 0; b < 2; b++) { gl[w][LB(i, b)] = (u8)LB(hypA[w][i], b); loc[w][LB(hypA[w][i], b)] = (int8_t)LB(i, b); }
        if (w != 16 && !(hypA[w][7] < 16 && hypA[w][8] >= 16)) fatal("hyperplane shape"); }
    for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { int8_t v[32]; for (int x = 0; x < 32; x++) v[x] = ((__builtin_parity(a & x) ^ b) == 1) ? 1 : -1; chi5v[LB(a, b)] = _mm256_loadu_si256((const __m256i *)v); }
    for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) { int8_t v[16]; for (int x = 0; x < 16; x++) v[x] = ((__builtin_parity(a & x) ^ b) == 1) ? 1 : -1; chi4v[LB(a, b)] = _mm_loadu_si128((const __m128i *)v); }
    { for (int i = 0; i < 256; i++) planeIdx[i] = -1; int np = 0; for (int u = 1; u < 8; u++) for (int cst = 0; cst < 2; cst++) { int mask = 0; for (int t = 0; t < 8; t++) if (__builtin_parity(t & u) == cst) mask |= 1 << t; planeIdx[mask] = np++; } if (np != 14) fatal("planes"); }
    for (int t = 1; t < 32; t++) { int16_t ix[32]; for (int x = 0; x < 32; x++) ix[x] = (int16_t)(x ^ t); permX[t] = _mm512_loadu_si512((const void *)ix);
        hypMask[t] = 0; for (int a = 1; a < 32; a++) if (!__builtin_parity(a & t)) hypMask[t] |= 1u << a;
        int k = 0; for (int t2 = 1; t2 < 32; t2++) if (t2 != t && t2 < (t2 ^ t)) frameReps[t][k++] = t2; if (k != 15) fatal("frame classes"); }
    for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { int16_t v[32]; for (int x = 0; x < 32; x++) v[x] = ((__builtin_parity(a & x) ^ b) == 1) ? 1 : -1; chi5w[LB(a, b)] = _mm512_loadu_si512((const void *)v); }
    // G_3 and lifts, kernel, psi
    { auto mulvec = [](const int *M, int a) { int r = 0; for (int i = 0; i < 3; i++) if ((a >> i) & 1) r ^= M[i]; return r; };
      for (int c0 = 1; c0 < 8; c0++) for (int c1 = 1; c1 < 8; c1++) for (int c2 = 1; c2 < 8; c2++) { int M[3] = {c0, c1, c2}; bool ok = true; for (int a = 1; a < 8; a++) if (mulvec(M, a) == 0) ok = false; if (!ok) continue;
        for (int c = 0; c < 8; c++) for (int s = 0; s < 2; s++) { array<u8, 14> hi; array<u8, 30> hf;
            for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) { int a2 = mulvec(M, a & 7) ^ (a & 8); int b2 = b ^ __builtin_parity(a2 & c) ^ s; hf[LB(a, b)] = (u8)LB(a2, b2); if (a < 8) hi[LB(a2, b2)] = (u8)LB(a, b); }
            h14inv.push_back(hi); hlift.push_back(hf); } }
      if (h14inv.size() != 2688) fatal("G_3");
      for (int f = 0; f < 8; f++) for (int cb = 0; cb < 2; cb++) { array<u8, 30> k; for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) k[LB(a, b)] = (u8)((a & 8) ? LB(a ^ f, b ^ cb) : LB(a, b)); ker[f * 2 + cb] = k; }
      for (int v = 1; v < 16; v++) { vector<int> fr; for (int a = 1; a < 16; a++) if (!__builtin_parity(a & v)) fr.push_back(a);
        int b1 = fr[0], b2 = fr[1], b3 = -1; for (int a : fr) if (a != b1 && a != b2 && a != (b1 ^ b2)) { b3 = a; break; } int b4 = -1; for (int a = 1; a < 16; a++) if (__builtin_parity(a & v)) { b4 = a; break; }
        int basis[4] = {b1, b2, b3, b4}; for (int cmb = 1; cmb < 16; cmb++) { int x = 0; for (int i = 0; i < 4; i++) if (cmb >> i & 1) x ^= basis[i]; for (int b = 0; b < 2; b++) psi[v][LB(x, b)] = (u8)LB(cmb, b); } } }
    // list
    struct Orb { u64 N4; int m; array<u8, 30> p; }; vector<Orb> orbs;
    { ifstream in(listf); if (!in) fatal("cannot open list"); u64 N4, osz; int m, stb; string r; while (in >> N4 >> m >> osz >> stb >> r) { Orb o; o.N4 = N4; o.m = m; for (int i = 0; i < 30; i++) o.p[i] = (u8)dec(r[i]); orbs.push_back(o); if (N4 <= FloorCap) fatal("list entry at or below the floor"); for (int a = 1; a < 16; a++) if (o.p[LB(a, 0)] == o.p[LB(a, 1)]) fatal("list entry not pair-free"); } }
    sort(orbs.begin(), orbs.end(), [](const Orb &a, const Orb &b) { if (a.N4 != b.N4) return a.N4 > b.N4; return a.p < b.p; });
    double t0 = omp_get_wtime();
    { vector<vector<pair<u64, Entry>>> tmp(orbs.size());
      #pragma omp parallel for schedule(dynamic, 4)
      for (size_t i = 0; i < orbs.size(); i++) for (int v = 1; v < 16; v++) { array<u8, 30> Ov; applyPerm(psi[v], orbs[i].p, Ov); array<u8, 14> cn; int h0 = canon3(Ov.data(), cn); Entry E; E.N4 = orbs[i].N4; applyPerm(hlift[h0], Ov, E.p); rgsNorm(E.p); if (memcmp(E.p.data(), cn.data(), 14)) fatal("entry canonicalisation"); tmp[i].push_back({key14(cn.data()), E}); }
      for (auto &tv : tmp) for (auto &ke : tv) { auto it = classOf.find(ke.first); int ci; if (it == classOf.end()) { ci = (int)classes.size(); classOf[ke.first] = ci; Class C; memcpy(C.canon.data(), ke.second.p.data(), 14); C.mc = 0; for (int j = 0; j < 14; j++) C.mc = max(C.mc, C.canon[j] + 1); classes.push_back(C); } else ci = it->second; classes[ci].ent.push_back(ke.second); }
      #pragma omp parallel for schedule(dynamic, 1)
      for (size_t ci = 0; ci < classes.size(); ci++) { Class &C = classes[ci];
        sort(C.ent.begin(), C.ent.end(), [](const Entry &a, const Entry &b) { if (a.N4 != b.N4) return a.N4 > b.N4; return a.p < b.p; });
        C.ent.erase(unique(C.ent.begin(), C.ent.end(), [](const Entry &a, const Entry &b) { return a.N4 == b.N4 && a.p == b.p; }), C.ent.end());
        for (size_t h = 0; h < h14inv.size(); h++) { const u8 *inv = h14inv[h].data(); int8_t ren[16]; memset(ren, -1, sizeof ren); int nx = 0; bool same = true; for (int j = 0; j < 14 && same; j++) { int b = C.canon[inv[j]]; if (ren[b] < 0) ren[b] = nx++; if (ren[b] != C.canon[j]) same = false; } if (same) C.stab.push_back((int)h); }
        buildClass(C); }
    }
    size_t nent = 0, ncandAll = 0; for (auto &C : classes) { nent += C.ent.size(); ncandAll += C.cands.size(); }
    for (int i = 7; i < argc; i++) if (!strncmp(argv[i], "eval=", 5)) {
        const char *ps = argv[i] + 5; if (strlen(ps) != 62) fatal("eval needs 62 characters");
        State S; S.m = 0; S.nplaced = 62; for (int c = 0; c < 62; c++) { S.blk[c] = (int8_t)dec(ps[c]); S.m = max(S.m, S.blk[c] + 1); }
        i128 sum = 0; printf("hyperplane values:"); for (int w = 1; w < 32; w++) { S.complete[w] = 1; S.val[w] = exactH4(S, w); sum += S.val[w]; printf(" %.3f", 448.0 * S.val[w] / 1073741824.0); } printf("\n");
        computeOsc(S); u64 S5 = sweep5(S); { u64 wv = oscSweep(S, ~(u64)0); if (wv < S.oscW) fatal("vectorised oscillation sweep below the scalar one"); printf("oscillation sweep: scalar (views only) W16 = %llu, vectorised (views + D term) W16 = %llu, D only W16 = %llu\n", (unsigned long long)S.oscW, (unsigned long long)wv, (unsigned long long)oscSweepD(S, ~(u64)0)); } double avg = 448.0 * (double)sum / 1073741824.0 / 31.0, emin = (double)S.oscW / 16.0 / (double)((u64)1 << S.oscM);
        printf("gamma = %lld/%lld: K = 13440*H_5 - ((gamma-224)/31)*omega_5 = %.6f\n", GAMN, GAMD, 3360.0 + 1680.0 / 31.0 * (double)S5 / (double)((u64)1 << S.m) - ((double)GAMN / (double)GAMD - 224.0) / 31.0 * emin);
        printf("blocks %d; exact 13440*H_5 = %.6f (Phi_5 = %llu/2^%d); hyperplane average %.6f; E min_T osc_T = %.6f; refined bound %.6f\n", S.m, 3360.0 + 1680.0 / 31.0 * (double)S5 / (double)((u64)1 << S.m), (unsigned long long)S5, S.m, avg, emin, avg - 224.0 * emin / 31.0);
        return 0; }
    for (int i = 7; i < argc; i++) if (!strncmp(argv[i], "pen2=", 5)) {
        // statistics of the penalty bound on all 465 two-hyperplane nodes of a complete partition
        const char *ps = argv[i] + 5; if (strlen(ps) != 62) fatal("pen2 needs 62 characters");
        State S; S.m = 0; S.nplaced = 62; for (int c = 0; c < 62; c++) { S.blk[c] = (int8_t)dec(ps[c]); S.m = max(S.m, S.blk[c] + 1); }
        u64 S5 = sweep5(S); double exact = 3360.0 + 1680.0 / 31.0 * (double)S5 / (double)((u64)1 << S.m);
        int R = PEN_R > 0 ? PEN_R : 32; vector<double> exT, exG, exF; double tsum = 0; int viol = 0, npr = 0;
        for (int t0 = 1; t0 < 32; t0++) for (int t1 = t0 + 1; t1 < 32; t1++) {
            int8_t blk[62]; int8_t ren[64]; memset(ren, -1, sizeof ren); int mm = 0;
            for (int c = 0; c < 62; c++) { int a = c / 2 + 1; if (__builtin_parity(a & t0) && __builtin_parity(a & t1)) { blk[c] = -1; continue; } int g = S.blk[c]; if (ren[g] < 0) ren[g] = (int8_t)mm++; blk[c] = ren[g]; }
            PenOut po; double ta = omp_get_wtime(); i128 pa, pb2; penThresh(0, 0, pa, pb2); bool pr = penBound(blk, mm, R, pa, pb2, &po); tsum += omp_get_wtime() - ta; npr += pr;
            exT.push_back(po.T - exact); exG.push_back(po.GR - exact); exF.push_back(po.best - exact);
            if (po.best < exact - 1e-9 || po.GR < exact - 1e-9 || po.T < exact - 1e-9) viol++;
            if (argc > 0 && getenv("PEN_VERBOSE")) printf("t0=%d t1=%d m=%d T=%.4f GR=%.4f FP=%.4f\n", t0, t1, mm, po.T, po.GR, po.best);
        }
        auto stat = [](vector<double> v, const char *nm) { sort(v.begin(), v.end()); printf("%s excess: min %.3f median %.3f q90 %.3f q95 %.3f max %.3f; within 5 units: %.1f%%\n", nm, v[0], v[v.size() / 2], v[v.size() * 9 / 10], v[v.size() * 95 / 100], v.back(), 100.0 * (double)(upper_bound(v.begin(), v.end(), 5.0) - v.begin()) / (double)v.size()); };
        printf("exact 13440*H_5 = %.6f, blocks %d, R = %d, nodes %zu, pruned at tau %d, violations %d, mean time %.3f ms\n", exact, S.m, R, exT.size(), npr, viol, 1000.0 * tsum / (double)exT.size());
        stat(exT, "T "); stat(exG, "GR"); stat(exF, "FP");
        return viol ? 5 : 0; }
    for (int i = 7; i < argc; i++) if (!strncmp(argv[i], "directtest=", 11)) {
        // Self-test of direct mode (G10) and of the penalty bound inside it.  Node = partial partition ('.' = free label).
        // (1) Without any bound, direct mode must produce exactly the pair-free completions: all leaves distinct, each a pair-free
        //     completion, and their number equal to the count given by an independent label-by-label recursion.
        // (2) For several thresholds the bounded search must report exactly the completions whose exact value is above the threshold.
        const char *ps = argv[i] + 11; if (strlen(ps) != 62) fatal("directtest needs 62 characters");
        int8_t blk0[62]; int8_t ren[64]; memset(ren, -1, sizeof ren); int m0 = 0, nfree = 0;
        for (int c = 0; c < 62; c++) { if (ps[c] == '.') { blk0[c] = -1; continue; } int g = dec(ps[c]); if (ren[g] < 0) ren[g] = (int8_t)m0++; blk0[c] = ren[g]; }
        for (int a = 1; a < 32; a++) { bool f0 = blk0[LB(a, 0)] < 0, f1 = blk0[LB(a, 1)] < 0; if (f0 != f1) fatal("directtest: half placed vector"); if (f0) nfree++; else if (blk0[LB(a, 0)] == blk0[LB(a, 1)]) fatal("directtest: node not pair-free"); }
        if (nfree < 1 || nfree > 4) fatal("directtest: 1 to 4 free vectors");
        function<u64(int, int)> g = [&](int j, int mc) -> u64 { if (j == 2 * nfree) return 1; return (u64)((j & 1) ? mc - 1 : mc) * g(j + 1, mc) + g(j + 1, mc + 1); };
        u64 expected = g(0, m0);
        if (PEN_R <= 0) PEN_R = 32;
        Searcher W; W.R = nullptr; vector<Searcher::Leaf> all; vector<int> noalive;
        { int8_t b[62]; memcpy(b, blk0, 62); W.collect = &all; DIRECT_NOBOUND = true; W.directSolve(b, m0, nfree, noalive, 0, 0, 0, false); DIRECT_NOBOUND = false; W.collect = nullptr; }
        for (auto &L : all) { for (int c = 0; c < 62; c++) if (blk0[c] >= 0 && L.p[c] != blk0[c]) fatal("directtest: leaf changes a placed label"); for (int a = 1; a < 32; a++) if (L.p[LB(a, 0)] == L.p[LB(a, 1)]) fatal("directtest: leaf not pair-free");
            int8_t r2[64]; memset(r2, -1, sizeof r2); int nx = 0; for (int c = 0; c < 62; c++) { if (r2[L.p[c]] < 0) r2[L.p[c]] = (int8_t)nx++; } if (nx != L.m) fatal("directtest: block count"); }
        { vector<array<int8_t, 62>> keys; for (auto &L : all) { array<int8_t, 62> k = L.p; int8_t r2[64]; memset(r2, -1, sizeof r2); int nx = 0; for (int c = 0; c < 62; c++) { if (r2[k[c]] < 0) r2[k[c]] = (int8_t)nx++; k[c] = r2[k[c]]; } keys.push_back(k); }
          sort(keys.begin(), keys.end()); if (adjacent_find(keys.begin(), keys.end()) != keys.end()) fatal("directtest: the same completion was produced twice"); }
        printf("directtest: %d free vectors, %d blocks placed; completions produced without bounds: %zu, expected (independent recursion): %llu\n", nfree, m0, all.size(), (unsigned long long)expected);
        if (all.size() != expected) fatal("directtest: number of completions differs from the independent count");
        // exact omega_5 of every completion (needed for gamma > 224) and the oscillation lower bound of the node
        vector<pair<u64, int>> om(all.size(), {0, 0});
        if (GAMN != 224 * GAMD) for (size_t j = 0; j < all.size(); j++) { State Q; memcpy(Q.blk, all[j].p.data(), 62); Q.m = all[j].m; Q.nplaced = 62; for (int w = 0; w < 32; w++) Q.complete[w] = 1; computeOsc(Q); om[j] = {Q.oscW, Q.oscM}; }
        State N0; memcpy(N0.blk, blk0, 62); N0.m = m0; N0.nplaced = 62 - 2 * nfree; for (int w = 1; w < 32; w++) { N0.complete[w] = 1; for (int j = 0; j < 30; j++) if (blk0[gl[w][j]] < 0) N0.complete[w] = 0; }
        u64 lbW = oscSweep(N0, ~(u64)0); int lbM = m0;
        double vmax = 0; for (size_t j = 0; j < all.size(); j++) { double v = 3360.0 + 1680.0 / 31.0 * (double)all[j].Ssum / (double)((u64)1 << all[j].m) - ((double)GAMN / (double)GAMD - 224.0) / 31.0 * (double)om[j].first / 16.0 / (double)((u64)1 << om[j].second); vmax = max(vmax, v); }
        printf("gamma = %lld/%lld; node oscillation lower bound %.4f; largest value among the completions %.6f\n", GAMN, GAMD, (double)lbW / 16.0 / (double)((u64)1 << lbM), vmax);
        for (int j = 0; j < 10; j++) {
            TQ = 64; TP = (long long)floor(64.0 * vmax) - 1 - 256 * j;   // thresholds 1/64 .. 36 units below the largest value
            size_t brute = 0; set<array<int8_t, 62>> bset;
            auto norm62 = [](array<int8_t, 62> k) { int8_t r2[64]; memset(r2, -1, sizeof r2); int nx = 0; for (int c = 0; c < 62; c++) { if (r2[k[c]] < 0) r2[k[c]] = (int8_t)nx++; k[c] = r2[k[c]]; } return k; };
            for (size_t t = 0; t < all.size(); t++) if (kExceeds(all[t].Ssum, all[t].m, 0, om[t].first, om[t].second)) { brute++; bset.insert(norm62(all[t].p)); }
            Searcher B; B.R = nullptr; int8_t b[62]; memcpy(b, blk0, 62); B.directSolve(b, m0, nfree, noalive, 0, lbW, lbM, false);
            set<array<int8_t, 62>> fset; for (auto &p : B.st.above) fset.insert(norm62(p));
            u64 dn = 0; for (int f = 0; f < 9; f++) dn += B.st.dnodes[f];
            printf("tau = %lld/64 = %.4f: completions above tau by brute force %zu, reported by the bounded search %zu (%llu direct nodes) %s\n", TP, (double)TP / 64.0, brute, fset.size(), (unsigned long long)dn, fset == bset ? "EQUAL" : "DIFFERENT");
            if (fset != bset || B.st.above.size() != fset.size()) fatal("directtest: bounded search and brute force disagree");
        }
        printf("DIRECT TEST PASSED\n");
        return 0; }
    for (int i = 7; i < argc; i++) if (!strncmp(argv[i], "splitcheck=", 11)) {
        // Exact test of the split bound (G14) as implemented, on a complete partition P: for every second hyperplane w1 != 16 the
        // node "T_16 and T_w1 placed" with the true hyperplane values of P as caps; for each of the 255 designs, with and without
        // the frame terms in l_t, the bound X/(c*2^(m+29)) must be >= Phi_5(P).  Prints the smallest slack; any violation is fatal.
        const char *ps = argv[i] + 11; if (strlen(ps) != 62) fatal("splitcheck needs 62 characters");
        State P; P.m = 0; P.nplaced = 62; for (int c = 0; c < 62; c++) { P.blk[c] = (int8_t)dec(ps[c]); P.m = max(P.m, P.blk[c] + 1); }
        for (int a = 1; a < 32; a++) if (P.blk[LB(a, 0)] == P.blk[LB(a, 1)]) fatal("splitcheck: partition is not pair-free");
        u64 S5 = sweep5(P), caps[32]; for (int w = 1; w < 32; w++) caps[w] = exactH4(P, w);
        long cases = 0, tight = 0; double minSlack = 1e300; i128 A, B; penThresh(0, 0, A, B);
        for (int w1 = 1; w1 < 32; w1++) { if (w1 == 16) continue;
            int8_t blk[62]; int8_t ren[64]; memset(ren, -1, sizeof ren); int mm = 0; u8 comp[32]; memset(comp, 0, sizeof comp); comp[16] = comp[w1] = 1;
            for (int c = 0; c < 62; c++) { int a = c / 2 + 1; if (__builtin_parity(a & 16) && __builtin_parity(a & w1)) { blk[c] = -1; continue; } int g = P.blk[c]; if (ren[g] < 0) ren[g] = (int8_t)mm++; blk[c] = ren[g]; }
            if (mm > 16) fatal("splitcheck: too many blocks");
            uint32_t clsMask[8]; splitClasses(w1, clsMask);
            for (int fr = 0; fr < 2; fr++) { vector<int16_t> ell; splitEll(blk, mm, comp, fr == 1, ell);
                for (int ds = 1; ds < 256; ds++) { uint32_t Sm = 0; for (int j = 0; j < 8; j++) if (ds >> j & 1) Sm |= clsMask[j];
                    i128 X; int c; splitEval(blk, mm, caps, Sm, A, B, &X, &c, ell.data()); cases++;
                    if (c != 2 * __builtin_popcount(ds & 127) + (ds >> 7)) fatal("splitcheck: cover count");
                    // bound >= truth:  X / (c 2^(mm+29)) >= S5 / 2^(P.m)
                    i128 lhs = X << P.m, rhs = ((i128)c * S5) << (mm + 29);
                    if (lhs < rhs) { printf("VIOLATION w1=%d design=%d frames=%d\n", w1, ds, fr); fatal("splitcheck: the split bound is below the exact value of a completion"); }
                    if (lhs == rhs) tight++;
                    double slack = 1680.0 / 31.0 * ((double)X / (double)c / (double)((u64)1 << (mm + 29)) - (double)S5 / (double)((u64)1 << P.m)); if (slack < minSlack) minSlack = slack;
                    if (fr == 1) { i128 X0; int c0; splitEval(blk, mm, caps, Sm, A, B, &X0, &c0, nullptr); if (X > X0) fatal("splitcheck: frame terms made the bound larger"); } } } }
        printf("splitcheck: %ld node/design cases (30 second hyperplanes x 255 designs x 2), 0 violations, %ld with equality, smallest slack %.6f units\n", cases, tight, minSlack);
        return 0; }
    for (int i = 7; i < argc; i++) if (!strncmp(argv[i], "splitvec=", 9)) {
        // Comparison of the split bound with the test vectors of the reductions agent (exact rationals):
        // for every NODE and every listed design the refined bound B_ref must agree exactly; the best design found by the
        // exhaustive search of this program must have the same B_ref as the listed "best".
        ifstream in(argv[i] + 9); if (!in) fatal("cannot open the vector file"); string line; int8_t blk[62]; int m = 0; u64 caps[32]; int nodes = 0, designs = 0, bad = 0, bestBad = 0; int w1 = 0;
        auto parseFrac = [](const string &s, i128 &p, i128 &q) { size_t sl = s.find('/'); p = 0; q = 1; string a = s.substr(0, sl); bool neg = false; for (char ch : a) { if (ch == '-') neg = true; else p = p * 10 + (ch - '0'); } if (neg) p = -p; if (sl != string::npos) { q = 0; for (char ch : s.substr(sl + 1)) q = q * 10 + (ch - '0'); } };
        while (getline(in, line)) {
            if (line.rfind("blk ", 0) == 0) { string b = line.substr(4); if (b.size() != 62) fatal("vector: blk length"); m = 0; for (int c = 0; c < 62; c++) { blk[c] = (int8_t)(b[c] == '.' ? -1 : dec(b[c])); m = max(m, blk[c] + 1); } nodes++; }
            else if (line.rfind("caps ", 0) == 0) { istringstream ss(line.substr(5)); string tok; w1 = 0; for (int w = 1; w < 32; w++) { ss >> tok; bool comp = tok.back() == 'c'; if (comp) { tok.pop_back(); if (w != 16) w1 = w; } caps[w] = strtoull(tok.c_str(), nullptr, 10); } }
            else if (line.rfind("design ", 0) == 0) {
                istringstream ss(line); string d, name, tok; ss >> d >> name; uint32_t Sm = 0; int cgiven = 0; i128 bp = 0, bq = 1;
                while (ss >> tok) { if (tok.rfind("c=", 0) == 0) cgiven = atoi(tok.c_str() + 2); else if (tok.rfind("S=", 0) == 0) { istringstream s2(tok.substr(2)); string x; while (getline(s2, x, ',')) Sm |= 1u << atoi(x.c_str()); } else if (tok.rfind("B_ref=", 0) == 0) parseFrac(tok.substr(6), bp, bq); }
                i128 X; int c; i128 A, B; penThresh(0, 0, A, B); splitEval(blk, m, caps, Sm, A, B, &X, &c); designs++;
                // B_ref = 3360 + 1680*X/(31*c*2^(m+29))
                i128 den = ((i128)31 * c) << (m + 29), num = (i128)3360 * den + (i128)1680 * X;
                bool ok = (c == cgiven) && (num * bq == bp * den);
                if (!ok) { bad++; printf("MISMATCH node %d design %s: c=%d (given %d), B_ref=%.6f (given %.6f)\n", nodes, name.c_str(), c, cgiven, (double)num / (double)den, (double)bp / (double)bq); }
                if (name == "best") {
                    // exhaustive search over the 255 designs of the pair root (16, w1)
                    int wf = 16 ^ w1; int rep[32], ncls = 0, clsRep[8]; for (int w = 1; w < 32; w++) { rep[w] = -1; if (w == 16 || w == w1 || w == wf) continue; int r = min(min(w, w ^ 16), min(w ^ w1, w ^ 16 ^ w1)); int id = -1; for (int j = 0; j < ncls; j++) if (clsRep[j] == r) id = j; if (id < 0) { id = ncls; clsRep[ncls++] = r; } rep[w] = id; }
                    if (ncls != 7) fatal("vector: classes");
                    i128 bestNum = 0, bestDen = 0;
                    for (int ds = 1; ds < 256; ds++) { uint32_t S2 = 0; if (ds & 128) S2 |= 1u << wf; for (int w = 1; w < 32; w++) if (rep[w] >= 0 && (ds >> rep[w] & 1)) S2 |= 1u << w;
                        i128 X2; int c2; splitEval(blk, m, caps, S2, A, B, &X2, &c2); i128 d2 = ((i128)31 * c2) << (m + 29), n2 = (i128)3360 * d2 + (i128)1680 * X2;
                        if (bestDen == 0 || n2 * bestDen < bestNum * d2) { bestNum = n2; bestDen = d2; } }
                    if (bestNum * bq != bp * bestDen) { bestBad++; printf("BEST DIFFERS node %d: mine %.6f, given %.6f\n", nodes, (double)bestNum / (double)bestDen, (double)bp / (double)bq); }
                }
            }
        }
        printf("split bound vectors: %d nodes, %d designs compared, %d mismatches; best design: %d differences\n", nodes, designs, bad, bestBad);
        return (bad || bestBad) ? 6 : 0; }    // roots: list members with h > tau
    vector<int> rootIdx; for (size_t i = 0; i < orbs.size(); i++) if ((i128)orbs[i].N4 * 448 * TQ > ((i128)TP << 30)) rootIdx.push_back((int)i);
    fprintf(stderr, "list: %zu orbits, %zu frame classes, %zu canonical entries, %zu candidates; roots %zu; tau=%lld/%lld floor=%lld/%lld; prep %.1f s\n", orbs.size(), classes.size(), nent, ncandAll, rootIdx.size(), TP, TQ, FP, FQ, omp_get_wtime() - t0);
    if (!PLANTFILE.empty()) {
        vector<string> pl; { ifstream in(PLANTFILE); if (!in) fatal("cannot open the plant file"); string line; while (getline(in, line)) { if (line.empty() || line[0] == '#') continue; istringstream ss(line); string tok; while (ss >> tok) if (tok.size() == 62) { pl.push_back(tok); break; } } }
        if (pl.empty()) fatal("plant file without partitions");
        int running = 0; bool child = false; string base = outp;
        for (size_t i = 0; i < pl.size() && !child; i++) {
            while (running >= PLANTJOBS) { int stt; if (wait(&stt) < 0) fatal("wait"); running--; }
            fflush(stdout); fflush(stderr);
            pid_t pid = fork(); if (pid < 0) fatal("fork");
            if (pid == 0) { child = true; PLANTSTR = pl[i]; outp = base + "_" + to_string(i); } else running++;
        }
        if (!child) {
            while (running > 0) { int stt; if (wait(&stt) < 0) fatal("wait"); running--; }
            // verdicts from the logs of the children (a child that failed has no PASSED line)
            FILE *fp = fopen((base + ".plants").c_str(), "w"); if (!fp) fatal("cannot open the .plants file"); size_t nLeaf = 0, nClosed = 0, nNone = 0, nFail = 0;
            for (size_t i = 0; i < pl.size(); i++) { ifstream in(base + "_" + to_string(i) + ".log"); string line, verdict = "FAILED";
                while (getline(in, line)) { if (line.rfind("PLANT TEST PASSED: every kernel orbit", 0) == 0) verdict = "leaf"; else if (line.rfind("PLANT TEST PASSED (closed)", 0) == 0) verdict = "closed"; else if (line.rfind("PLANT TEST PASSED: planted partition is not above tau", 0) == 0) verdict = "none"; else if (line.rfind("PLANT TEST FAILED", 0) == 0) verdict = "FAILED"; }
                if (verdict == "leaf") nLeaf++; else if (verdict == "closed") nClosed++; else if (verdict == "none") nNone++; else nFail++;
                fprintf(fp, "%zu %s %s\n", i, pl[i].c_str(), verdict.c_str()); }
            for (FILE *o : {fp, stdout}) fprintf(o, "PLANTFILE: %zu partitions: every kernel orbit of every image reached as a leaf above tau: %zu; every image ended at a node closed by a pattern rule: %zu; not above tau and no leaf reported: %zu; FAILED: %zu\n", pl.size(), nLeaf, nClosed, nNone, nFail);
            fclose(fp); return nFail ? 3 : 0;
        }
    }
    map<int, Guide> guides;
    if (PLANT) {
        const char *ps = nullptr; for (int i = 7; i < argc; i++) if (!strncmp(argv[i], "plant=", 6)) ps = argv[i] + 6;
        if (!PLANTSTR.empty()) ps = PLANTSTR.c_str(); if (!ps) fatal("plant");
        if (strlen(ps) != 62) fatal("plant needs 62 characters");
        State S; S.m = 0; S.nplaced = 62; for (int c = 0; c < 62; c++) { S.blk[c] = (int8_t)dec(ps[c]); S.m = max(S.m, S.blk[c] + 1); }
        for (int a = 1; a < 32; a++) if (S.blk[LB(a, 0)] == S.blk[LB(a, 1)]) fatal("planted partition is not pair-free");
        { State Q = S; for (int w = 0; w < 32; w++) Q.complete[w] = 1; computeOsc(Q); if (!kExceeds(sweep5(S), S.m, 0, Q.oscW, Q.oscM)) { PLANT_NONE = true; fprintf(stderr, "planted partition is not above tau: the guided run must report no leaf\n"); } }
        if (ANYRULE && !PLANT_NONE) { int w = -1; PLANT_PAT = patternOf(S.blk, &w); if (PLANT_PAT >= 0) fprintf(stderr, "planted partition has the pattern of rule %s: every image must end at a closed node\n", PRULES[PLANT_PAT].name); }
        u64 hv[32], hmaxv = 0; for (int w = 1; w < 32; w++) { hv[w] = exactH4(S, w); hmaxv = max(hmaxv, hv[w]); }
        const vector<G4> &g4 = g4all; map<pair<int, int>, int> oidOf;
        map<array<int8_t, 62>, int> seenP;
        vector<size_t> rootsAtMax; for (size_t ri = 0; ri < rootIdx.size(); ri++) if (orbs[rootIdx[ri]].N4 == hmaxv) rootsAtMax.push_back(ri);
        for (int w = 1; w < 32; w++) { if (hv[w] != hmaxv) continue;
            // linear map of the coefficient space sending T_w to T_16 (local coordinates), then P'' = image of the planted partition
            int v0 = 1; while (!__builtin_parity(v0 & w)) v0++;
            int L[32]; for (int a = 1; a < 32; a++) { if (!__builtin_parity(a & w)) L[a] = loc[w][LB(a, 0)] / 2 + 1; else { int t = a ^ v0; L[a] = 16 ^ (t ? loc[w][LB(t, 0)] / 2 + 1 : 0); } }
            int8_t P2[62]; for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) P2[LB(L[a], b)] = S.blk[LB(a, b)];
            array<u8, 30> pi; for (int j = 0; j < 30; j++) pi[j] = (u8)P2[j];
            for (const G4 &g : g4) { array<u8, 30> im; for (int j = 0; j < 30; j++) im[g.perm[j]] = pi[j]; rgsNorm(im);
                for (size_t ri : rootsAtMax) { const auto &O = orbs[rootIdx[ri]]; if (O.p != im) continue;
                    // lift g to G_5 and apply; then the 32 kernel elements
                    array<int8_t, 62> P3; for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { int al = a & 15, a2, b2; if (!al) { a2 = 16; b2 = b ^ g.s; } else { int im0 = g.perm[LB(al, 0)]; a2 = (im0 / 2 + 1) | (a & 16); b2 = b ^ (im0 & 1); } P3[LB(a2, b2)] = P2[LB(a, b)]; }
                    Guide &G = guides[(int)ri]; static map<pair<int, array<int8_t, 62>>, int> all;
                    auto kimg = [&](int f, int cb) { array<int8_t, 62> P4; for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) P4[LB(a >= 16 ? a ^ f : a, a >= 16 ? b ^ cb : b)] = P3[LB(a, b)];
                        int8_t ren[64]; memset(ren, -1, sizeof ren); int nx = 0; for (int c = 0; c < 62; c++) { if (ren[P4[c]] < 0) ren[P4[c]] = (int8_t)nx++; P4[c] = ren[P4[c]]; } return P4; };
                    if (all.count({(int)ri, kimg(0, 0)})) continue;   // this image and its whole kernel orbit are already present
                    // orbit to be found: with G12 one leaf per (root, best hyperplane) class, i.e. per orbit of Stab(root) x kernel; without it one per kernel orbit
                    int oid; if (USE_STAB) { auto key = make_pair((int)ri, w); if (!oidOf.count(key)) oidOf[key] = G.norbit++; oid = oidOf[key]; } else oid = G.norbit++;
                    for (int f = 0; f < 16; f++) for (int cb = 0; cb < 2; cb++) { array<int8_t, 62> P4 = kimg(f, cb); if (all.count({(int)ri, P4})) continue; all[{(int)ri, P4}] = (int)G.P.size(); G.P.push_back(P4); G.orbit.push_back(oid); } } }
        }
        for (auto &kv : guides) { Guide &G = kv.second; G.found.assign(G.P.size(), 0); G.h.resize(G.P.size());
            for (size_t i = 0; i < G.P.size(); i++) { State Q; Q.m = 0; Q.nplaced = 62; for (int c = 0; c < 62; c++) { Q.blk[c] = G.P[i][c]; Q.m = max(Q.m, Q.blk[c] + 1); }
                for (int t = 1; t < 32; t++) G.h[i][t] = exactH4(Q, t);
                if (G.h[i][16] != hmaxv) fatal("planted test: image does not have the best hyperplane at T_16");
                for (int w1 = 1; w1 < 16; w1++) { array<u8, 30> q; for (int j = 0; j < 30; j++) q[j] = (u8)G.P[i][gl[w1][j]]; rgsNorm(q); G.byT1[w1][string((const char *)q.data(), 30)].push_back((int)i); } }
            fprintf(stderr, "planted test: root %d, %zu images in %d kernel orbits\n", kv.first, G.P.size(), G.norbit); }
        if (guides.empty()) fatal("planted test: the best hyperplane of the planted partition is not a root of the list");
    }
    FILE *flog = fopen((outp + ".log").c_str(), "w"); FLOG = flog;
    string pieceTok = PIECE_N > 1 ? " piece=" + to_string(PIECE_I) + "/" + to_string(PIECE_N) : "";   // empty without the option: the log is then that of v7
    u64 pieceTasks = 0, pieceDone = 0;
    FILE *ftask = nullptr; if (TASKTIMES) { ftask = fopen((outp + ".tasks").c_str(), "w"); if (!ftask) fatal("cannot open the .tasks file"); fprintf(ftask, "# first-level tasks: T root index w1 candidate seconds (tasks of at least 1 s);  R root tasks= done= sum= max= atleast1s= wall=  (seconds; sum over the tasks done, on all threads)\n"); }
    string rulesOn; for (int r = 0; r < NPRULES; r++) if (PRULES[r].on) { if (!rulesOn.empty()) rulesOn += ","; rulesOn += PRULES[r].name; } if (rulesOn.empty()) rulesOn = "-";
    fprintf(flog, "d5glue tau=%lld/%lld floor=%lld/%lld list=%s orbits=%zu roots=%zu shard=%d/%d gamma=%lld/%lld bounds=%s pen=%d penquick=%d penmaxm=%d directf=%d osctab=%s stab=%d g13=%d dpen=%d split=%d splitframes=%d splitmaxm=%d order=%s listmode=%d plant=%d rules=%s topcount=%d%s\n", TP, TQ, FP, FQ, listf.c_str(), orbs.size(), rootIdx.size(), shI, shN, GAMN, GAMD, gammaValid, PEN_R, PEN_QUICK, PEN_MAXM, DIRECT_F, OSCTAB == PHI ? "phi" : "ceilsqrt", (int)USE_STAB, (int)USE_G13, DPEN_R > 0 ? DPEN_R : PEN_R, (int)USE_SPLIT, (int)SPLIT_FRAMES, SPLIT_MAXM, ORDER5 ? "v5" : "v4", (int)LISTMODE, (int)PLANT, rulesOn.c_str(), (int)TOPCOUNT, pieceTok.c_str()); fflush(flog);
    FILE *fabove = nullptr; if (LISTMODE) { fabove = fopen((outp + ".above").c_str(), "w"); if (!fabove) fatal("cannot open the .above file"); ABOVE_FILE = fabove; }
    if (CLOSEDNODES) { CLOSED_FILE = fopen((outp + ".closed").c_str(), "w"); if (!CLOSED_FILE) fatal("cannot open the .closed file"); }
    Stats total; int nt = omp_get_max_threads(); size_t ntask = 0, ndone = 0;
    for (size_t ri = 0; ri < rootIdx.size(); ri++) {
        ntask++; if ((long)ri < rootA || (long)ri > rootB || (int)(ri % shN) != shI) continue;
        if (PLANT) { auto it = guides.find((int)ri); if (it == guides.end()) continue; GD = &it->second; }
        double t1 = omp_get_wtime(); const Orb &O = orbs[rootIdx[ri]];
        RootData *RD = new RootData; buildRoot(*RD, O.p, O.N4);
        size_t ncand = 0; for (int v = 1; v < 16; v++) ncand += RD->cands(v).size();
        State S0; memset(S0.blk, -1, sizeof S0.blk); for (int i = 0; i < 30; i++) S0.blk[i] = (int8_t)O.p[i]; S0.m = RD->m0; S0.nplaced = 30; memset(S0.complete, 0, sizeof S0.complete); S0.complete[16] = 1;
        if (exactH4(S0, 16) != O.N4) fatal("root value in the list differs from the exact evaluation");
        S0.oscW = oscSweep(S0, ~(u64)0); S0.oscM = S0.m; S0.oscC = 1;
        { State S1 = S0; computeOsc(S1); if (S1.oscW > S0.oscW) fatal("vectorised oscillation sweep below the scalar one (root)"); }
        // (G2) needs: a second hyperplane with value <= floor is impossible, i.e. h_16 + 30 f <= 31 tau + 224 OscLB(root)
        if (!PLANT && exceeds(S0, (i128)30 * FloorCap + O.N4)) fatal("floor too high for this root: h_16 + 30*floor > 31*tau + 224*OscLB(root), the second hyperplane need not be a list member");
        struct PR { int w1, ci; }; vector<PR> prs; size_t ncandT1 = 0;
        for (int w1 = 1; w1 < 16; w1++) { if (RD->cls[w1] < 0) continue; const Class &C = classes[RD->cls[w1]];
            for (int ci : C.cand1) { u64 n1 = C.cands[ci].N4; if (n1 > O.N4) continue; if (!exceeds(S0, (i128)30 * n1 + O.N4)) break;
                ncandT1++;
                if (USE_STAB) { bool isMin = true;
                    for (int t = 0; t < RD->nstab && isMin; t++) { int vp = RD->stabV[w1][t]; const u8 *rho = RD->stabRho[w1][t].data();
                        if (RD->cls[vp] != RD->cls[w1]) fatal("stabiliser maps a frame to a frame of another class");
                        array<u8, 30> q; for (int x = 0; x < 30; x++) q[rho[x]] = C.cands[ci].q[x]; rgsNorm(q);
                        if (memcmp(q.data(), C.canon.data(), 14)) fatal("stabiliser image of a candidate does not restrict to the canonical frame pattern");
                        int j = findCand(C, n1, q); if (j < 0) fatal("stabiliser image of a candidate is not a candidate");
                        int rj = C.repOf[j]; if (vp < w1 || (vp == w1 && rj < ci)) isMin = false; }
                    if (!isMin) continue; }
                prs.push_back({w1, ci}); } }
        vector<Searcher> W(nt); for (auto &s : W) { s.R = RD; s.rootOscW = S0.oscW; s.rootOscM = S0.oscM; }
        ABOVE_ROOT = ri;
        // (PC) piece p/P: only the tasks with index = p mod P in prs (0/1 without the option: all of them)
        size_t ndo = 0; for (size_t i = 0; i < prs.size(); i++) if ((int)(i % (size_t)PIECE_N) == PIECE_I) ndo++;
        vector<double> tsec(TASKTIMES ? prs.size() : 0, -1.0);   // tasktimes: seconds of every task (side file, no effect on the search)
        // v7.3: the tasks are taken one at a time from a shared counter (as schedule(dynamic, 1) did).  (HP): a thread that finds none left
        // is idle; at the barrier that ends the parallel region it runs children handed over by the busy threads.  The taskgroup makes a
        // first-level task wait for the children it handed over.
        bool help = HELP && !PLANT && !TOPCOUNT && nt > 1 && nt <= 1024; std::atomic<size_t> nextTask{0};
        HELP_IDLE = 0; HELP_PENDING = 0; HELP_GIVEN = 0; memset(HELP_FLAG, 0, sizeof HELP_FLAG); TEAM = help ? W.data() : nullptr;
        #pragma omp parallel
        {
            int tid = omp_get_thread_num();
            for (;;) { size_t i = nextTask.fetch_add(1); if (i >= prs.size()) break; if ((int)(i % (size_t)PIECE_N) != PIECE_I) continue;
                double tt = TASKTIMES ? omp_get_wtime() : 0.0;
                #pragma omp taskgroup
                W[tid].pairRoot(prs[i].w1, RD->cands(prs[i].w1)[prs[i].ci]);
                if (TASKTIMES) tsec[i] = omp_get_wtime() - tt; }
            if (help) { HELP_FLAG[tid] = 1; HELP_IDLE.fetch_add(1); }
        }
        TEAM = nullptr;
        if (HELP_PENDING.load() != 0) fatal("handed-over children left at the end of a root");
        Stats rs; for (auto &s : W) rs.add(s.st);
        if (!PLANT && rs.pairRoots != ndo) fatal("first-level task bookkeeping");
        pieceTasks += prs.size(); pieceDone += ndo;
        if (TASKTIMES) { double ts = 0, tm = 0; size_t nt1 = 0; for (size_t i = 0; i < prs.size(); i++) if (tsec[i] >= 0) { ts += tsec[i]; tm = max(tm, tsec[i]); if (tsec[i] >= 1.0) { nt1++; fprintf(ftask, "T %zu %zu %d %d %.3f\n", ri, i, prs[i].w1, prs[i].ci, tsec[i]); } }
            fprintf(ftask, "R %zu tasks=%zu done=%zu sum=%.1f max=%.3f atleast1s=%zu wall=%.1f handedover=%llu\n", ri, prs.size(), ndo, ts, tm, nt1, omp_get_wtime() - t1, (unsigned long long)HELP_GIVEN.load()); fflush(ftask); }
        fprintf(flog, "root %zu F1=%s stab=%d t1cands=%zu N4=%llu h=%.4f m=%d cands=%zu pairRootCands=%zu pairRoots=%llu nodes=%llu h4=%llu completes=%llu above=%zu direct=%llu rootOsc=%.4f oscD=%llu/%llu oscs=%llu/%llu dcaps=%llu pen=%llu/%llu time=%.2f lb:", ri, PLANT ? "skipped" : "ok", RD->nstab, ncandT1, (unsigned long long)O.N4, 448.0 * O.N4 / 1073741824.0, O.m, ncand, prs.size(), (unsigned long long)rs.pairRoots, (unsigned long long)rs.nodes, (unsigned long long)rs.h4evals, (unsigned long long)rs.completes, rs.above.size() + (size_t)rs.aboveFlushed, (unsigned long long)rs.prunedDirect, (double)S0.oscW / 16.0 / (double)((u64)1 << S0.oscM), (unsigned long long)rs.oscDPruned, (unsigned long long)rs.oscD, (unsigned long long)rs.oscPruned, (unsigned long long)rs.oscs, (unsigned long long)rs.dcaps, (unsigned long long)rs.penPruned, (unsigned long long)rs.penCalls, omp_get_wtime() - t1);
        for (int i = 1; i < 32; i++) if (rs.labelBranch[i]) fprintf(flog, " %d:%llu", i, (unsigned long long)rs.labelBranch[i]);
        fprintf(flog, " depth:"); for (int i = 0; i < 16; i++) if (rs.byDepth[i]) fprintf(flog, " %d:%llu/%llu", i, (unsigned long long)rs.byDepth[i], (unsigned long long)rs.expanded[i]);
        if (rs.haveBest) fprintf(flog, " best=%.6f", 3360.0 + 1680.0 / 31.0 * (double)rs.bestS / (double)((u64)1 << rs.bestM));
        fprintf(flog, " prof: tPen=%.1f tOsc=%.1f tOscD=%.1f penByM:", rs.tPen, rs.tOsc, rs.tOscD); for (int i = 0; i < 20; i++) if (rs.penByM[i]) fprintf(flog, " %d:%llu/%llu", i, (unsigned long long)(rs.penByM[i] - rs.penFailByM[i]), (unsigned long long)rs.penByM[i]);
        fprintf(flog, " penQuick=%llu/%llu directCalls=%llu dskipped=%llu dnopen=%llu tDirect=%.1f dnodes(F:pruned/nodes):", (unsigned long long)rs.penQuickPruned, (unsigned long long)rs.penQuick, (unsigned long long)rs.dcalls, (unsigned long long)rs.dskipped, (unsigned long long)rs.dnopen, rs.tDirect); for (int i = 0; i < 9; i++) if (rs.dnodes[i]) fprintf(flog, " %d:%llu/%llu", i, (unsigned long long)rs.dpruned[i], (unsigned long long)rs.dnodes[i]);
        fprintf(flog, " tRefresh=%.1f tCaps=%.1f why(depth:refresh/sum/oscD/pen/osc):", rs.tRefresh, rs.tCaps); for (int i = 0; i < 16; i++) if (rs.byDepth[i]) fprintf(flog, " %d:%llu/%llu/%llu/%llu/%llu", i, (unsigned long long)rs.why[i][0], (unsigned long long)rs.why[i][1], (unsigned long long)rs.why[i][2], (unsigned long long)rs.why[i][3], (unsigned long long)rs.why[i][4]);
        fprintf(flog, " penRounds(0,1,2-3,4-7,8-15,16-31,32+):"); for (int i = 0; i < 7; i++) fprintf(flog, " %llu", (unsigned long long)rs.penRoundsHist[i]);
        fprintf(flog, " split=%llu/%llu splitDesigns=%llu tSplit=%.1f splitCutByC:", (unsigned long long)rs.splitPruned, (unsigned long long)rs.splitCalls, (unsigned long long)rs.splitDesigns, rs.tSplit); for (int i = 0; i < 16; i++) if (rs.splitCutC[i]) fprintf(flog, " %d:%llu", i, (unsigned long long)rs.splitCutC[i]);
        for (int r = 0; r < NPRULES; r++) if (PRULES[r].on) { u64 tc = 0; for (int i = 0; i < 9; i++) tc += rs.prClosed[r][i]; fprintf(flog, " rule %s: closed=%llu byFree:", PRULES[r].name, (unsigned long long)tc); for (int i = 0; i < 9; i++) if (rs.prClosed[r][i]) fprintf(flog, " %d:%llu", i, (unsigned long long)rs.prClosed[r][i]); }
        if (ANYRULE) { u64 tc = 0; for (int r = 0; r < NPRULES; r++) for (int i = 0; i < 9; i++) tc += rs.prClosed[r][i]; fprintf(flog, " closedn=%llu closeddig=%s", (unsigned long long)tc, tc ? ("v2:" + hex256(rs.closedDig)).c_str() : "-"); }
        if (TOPCOUNT) { fprintf(flog, " topcount: first:"); for (int i = 1; i < 9; i++) if (rs.tcFirst[i]) fprintf(flog, " %d:%llu", i, (unsigned long long)rs.tcFirst[i]);
            fprintf(flog, " completesBelow=%llu aboveBelow=%llu tBelow=%.1f topBlindCompletesOutside=%llu aboveOutsideTopBlind=%llu aboveOutsideNotTopBlind=%llu", (unsigned long long)rs.tcCompletes, (unsigned long long)rs.tcAbove, rs.tBelow, (unsigned long long)rs.outTB, (unsigned long long)rs.outAboveTB, (unsigned long long)rs.outAboveNot);
            if (rs.tcAbove + rs.outAboveTB + rs.outAboveNot != rs.aboveN) fatal("topcount bookkeeping"); }
        if (PIECE_N > 1) {   // number of tasks of the root, tasks of this piece, sha256 of the task list "w1:ci " in order
            Sha256 th; for (const PR &q : prs) { char tb[40]; int tl = snprintf(tb, sizeof tb, "%d:%d ", q.w1, q.ci); th.update(tb, (size_t)tl); } th.finish();
            fprintf(flog, " piece=%d/%d tasks=%zu tasksdone=%zu taskdig=%s", PIECE_I, PIECE_N, prs.size(), ndo, hex256(th.h).c_str()); }
        fprintf(flog, "\n"); fflush(flog);
        if (PLANT) { vector<char> orbFound(GD->norbit, 0); size_t nf = 0; for (size_t i = 0; i < GD->P.size(); i++) if (GD->found[i]) { orbFound[GD->orbit[i]] = 1; nf++; }
            int no = 0; for (char c : orbFound) no += c;
            fprintf(flog, "PLANT root %zu: images %zu, kernel orbits %d, orbits with a leaf %d, distinct leaves %zu, leaf visits %llu, of which through a pair-root identification with an existing root block %llu", ri, GD->P.size(), GD->norbit, no, nf, (unsigned long long)rs.plantLeaves, (unsigned long long)rs.plantF2);
            if (ANYRULE) fprintf(flog, "; with pattern rules a leaf here means a leaf above tau or the end at a closed node (images that ended at a closed node: %llu)", (unsigned long long)rs.plantClosed);
            fprintf(flog, "\n");
            if (no != GD->norbit && !PLANT_NONE) { fprintf(flog, "PLANT TEST FAILED\n"); fclose(flog); fatal("planted test: a kernel orbit of the planted partition was not found"); } }
        if (rs.above.size() != rs.aboveVal.size() || rs.above.size() + rs.aboveFlushed != rs.aboveN || (!LISTMODE && rs.aboveFlushed)) fatal("leaf bookkeeping");
        if (LISTMODE) { rs.flushAbove(); if (rs.aboveFlushed != rs.aboveN) fatal("leaf bookkeeping"); if (fflush(fabove) != 0 || ferror(fabove)) fatal("write error on the .above file (disk full?)"); }
        if (CLOSED_FILE && (fflush(CLOSED_FILE) != 0 || ferror(CLOSED_FILE))) fatal("write error on the .closed file (disk full?)");
        total.add(rs); ndone++; delete RD;
    }
    fprintf(flog, "SUMMARY tau=%lld/%lld floor=%lld/%lld shard=%d/%d rootsTotal=%zu rootsDone=%zu pairRoots=%llu nodes=%llu h4evals=%llu completes=%llu above=%llu pen=%llu/%llu directCalls=%llu directNodesWithoutPenaltyBound=%llu split=%llu/%llu leafOmega=%llu leafOmegaChecked=%llu time=%.1f\n", TP, TQ, FP, FQ, shI, shN, ntask, ndone, (unsigned long long)total.pairRoots, (unsigned long long)total.nodes, (unsigned long long)total.h4evals, (unsigned long long)total.completes, (unsigned long long)total.aboveN, (unsigned long long)total.penPruned, (unsigned long long)total.penCalls, (unsigned long long)total.dcalls, (unsigned long long)total.dnopen, (unsigned long long)total.splitPruned, (unsigned long long)total.splitCalls, (unsigned long long)total.leafOsc, (unsigned long long)total.leafOscChecked, omp_get_wtime() - t0);
    if (PIECE_N > 1) fprintf(flog, "PIECE piece=%d/%d roots=%zu tasks=%llu tasksdone=%llu: of every root of this run only the first-level tasks with index = %d mod %d were searched\n", PIECE_I, PIECE_N, ndone, (unsigned long long)pieceTasks, (unsigned long long)pieceDone, PIECE_I, PIECE_N);
    for (int r = 0; r < NPRULES; r++) if (PRULES[r].on) { u64 tc = 0; for (int i = 0; i < 9; i++) tc += total.prClosed[r][i]; fprintf(flog, "RULE %s closed=%llu byFree:", PRULES[r].name, (unsigned long long)tc); for (int i = 0; i < 9; i++) fprintf(flog, " %d:%llu", i, (unsigned long long)total.prClosed[r][i]); fprintf(flog, "\n"); }
    if (ANYRULE) { u64 tc = 0; for (int r = 0; r < NPRULES; r++) for (int i = 0; i < 9; i++) tc += total.prClosed[r][i]; fprintf(flog, "CLOSED nodes=%llu digest=%s nodefile=%d\n", (unsigned long long)tc, tc ? ("v2:" + hex256(total.closedDig)).c_str() : "-", (int)CLOSEDNODES); }
    if (TOPCOUNT) { fprintf(flog, "TOPCOUNT first:"); for (int i = 1; i < 9; i++) fprintf(flog, " %d:%llu", i, (unsigned long long)total.tcFirst[i]); fprintf(flog, " completesBelow=%llu aboveBelow=%llu tBelow=%.1f topBlindCompletesOutside=%llu aboveOutsideTopBlind=%llu aboveOutsideNotTopBlind=%llu\n", (unsigned long long)total.tcCompletes, (unsigned long long)total.tcAbove, total.tBelow, (unsigned long long)total.outTB, (unsigned long long)total.outAboveTB, (unsigned long long)total.outAboveNot); }
    if (CLOSED_FILE && fclose(CLOSED_FILE) != 0) fatal("write error on the .closed file (disk full?)");
    if (total.haveBest) { fprintf(flog, "BEST exact complete partition: Phi_5 = %llu / 2^%d, 13440*H_5 = %.6f, partition ", (unsigned long long)total.bestS, total.bestM, 3360.0 + 1680.0 / 31.0 * (double)total.bestS / (double)((u64)1 << total.bestM)); for (int i = 0; i < 62; i++) fputc(enc(total.bestP[i]), flog); fputc('\n', flog); }
    for (auto &a : total.above) { fprintf(flog, "ABOVE "); for (int i = 0; i < 62; i++) fputc(enc(a[i]), flog); fputc('\n', flog); }
    if (PLANT && PLANT_NONE) fprintf(flog, total.aboveN == 0 ? "PLANT TEST PASSED: planted partition is not above tau and the guided run reported no leaf above tau; this run is a test, not a certificate\n" : "PLANT TEST FAILED: leaf above tau reported\n");
    else if (PLANT && PLANT_PAT >= 0) fprintf(flog, total.aboveN == 0 ? "PLANT TEST PASSED (closed): the planted partition has the pattern of rule %s; every kernel orbit of every normalised image ends at a node closed by a pattern rule (%llu closures on their paths) and no leaf was recorded; this run is a test, not a certificate\n" : "PLANT TEST FAILED: a leaf was recorded for a planted partition with the pattern of rule %s (%llu closures)\n", PRULES[PLANT_PAT].name, (unsigned long long)total.plantClosed);
    else if (PLANT) fprintf(flog, "PLANT TEST PASSED: every kernel orbit of every normalised image was reached as a leaf (%llu leaf visits, %llu through an identification at the pair root); this run is a test, not a certificate\n", (unsigned long long)total.plantLeaves, (unsigned long long)total.plantF2);
    else if (LISTMODE && ANYRULE) { fprintf(flog, "CLOSELIST: %llu leaves with K = 13440*H_5 - ((gamma-224)/31)*omega_5 > tau and without the pattern of a rule that is switched on (%s) written to the .above file of this %s; nodes with such a pattern were closed and complete partitions with it were not recorded%s\n", (unsigned long long)total.aboveN, rulesOn.c_str(), PIECE_N > 1 ? "piece" : "shard", PIECE_N > 1 ? " (a piece is not a certificate for its shard: all pieces are needed)" : ""); if (fclose(fabove) != 0) fatal("write error on the .above file (disk full?)"); }
    else if (LISTMODE) { fprintf(flog, "LIST: %llu leaves with K = 13440*H_5 - ((gamma-224)/31)*omega_5 > tau written to the .above file of this %s (every leaf of the search above tau, not reduced to orbits)%s\n", (unsigned long long)total.aboveN, PIECE_N > 1 ? "piece" : "shard", PIECE_N > 1 ? " (a piece is not a certificate for its shard: all pieces are needed)" : ""); if (fclose(fabove) != 0) fatal("write error on the .above file (disk full?)"); }
    else if (GAMN == 224 * GAMD) fprintf(flog, total.aboveN == 0 ? "RESULT: no complete partition with 13440*H_5 > tau in this shard\n" : "RESULT: partitions above tau found\n");
    else fprintf(flog, total.aboveN == 0 ? "RESULT: no complete partition with K = 13440*H_5 - ((gamma-224)/31)*omega_5 > tau in this shard\n" : "RESULT: partitions above tau found\n");
    fclose(flog); if (ftask) fclose(ftask);
    fprintf(stderr, "done: roots %zu/%zu, pair roots %llu, nodes %llu, completes %llu, above %llu, %.1f s\n", ndone, ntask, (unsigned long long)total.pairRoots, (unsigned long long)total.nodes, (unsigned long long)total.completes, (unsigned long long)total.aboveN, omp_get_wtime() - t0);
    if (PLANT && (PLANT_NONE || PLANT_PAT >= 0) && total.aboveN != 0) return 3;   // planted test failed (the log says why)
    return 0;
}
