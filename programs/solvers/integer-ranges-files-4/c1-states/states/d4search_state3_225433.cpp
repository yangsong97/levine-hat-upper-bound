// d4search.cpp : enumerate all partitions P of the 30 labels of the d=4 affine instance (16x30)
// with H_4(P) > f, up to symmetry, for a rational floor f given in units of 1/13440.
//
// Soundness of each reduction (see solvers/README.md for the write-up):
//  (R1) pair-free: WLOG no block contains both (a,0) and (a,1)  [BFG+ remark; value never decreases
//       when such a pair is split off into singletons].  Invariant under the symmetry group.
//  (R2) root: every P has a frame (3-dim subspace of the coefficient space) of maximal d=3 score;
//       by G_4 = AGL(4,2) x swap we may move it to {a<8} and make the restriction a G_3-orbit
//       representative R.  Then every other frame scores <= val(R).
//  (R3) frame bound: 7*Phi_4(P) <= sum over the 15 frames of Phi_3(P|frame); each partial frame is
//       bounded by the exact maximum over all completions (prefix table), clamped at val(R).
//  (R4) kernel: the 16 elements of G_4 fixing every label with a<8 act regularly on the 16 labels
//       with a>=8, so we may require label (8,0) to lie in the lowest-numbered root block used by
//       any outside label (or in a new block if no outside label uses a root block).
//  Surviving complete partitions are scored exactly (integer arithmetic).
//
// Units: val = 4096*Phi_3 (u16).  13440*H_4 = 3360 + 112*Phi_4.  N4 = 2^30 * E max count.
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

static int frameA[14][8];      // frameA[f][i], i=1..7 sorted coefficient vectors of frame f (f = non-root frames)
static int fl[30][7], fposn[30][7]; // for outside label t: the 7 frames containing it and its local index there
static __m128i cov16[30];      // byte x = 1 iff label covers point x

struct Root { u8 s[14]; int m; u16 val; };
static vector<Root> roots;
static long long THnum, THq; // prune if capsum*THq <= THnum
static __int128 FLp; static long long FLq; // keep leaf iff 448*N4*FLq > FLp * 2^30
static bool PAIRFREE = true, KERNEL = true;

struct Leaf { u8 s[30]; u8 m; u64 N4; };

struct State {
    u8 blk[30]; int m, mR; u16 valR; int lowroot;
    u32 node[14]; u8 depth[14]; u8 lm[14]; int8_t lmap[14][32]; u16 cap[14];
    long capsum;
    u64 nodes = 0, nleaf = 0; vector<Leaf> out; u64 bestN4 = 0; u64 prof[31] = {0};

    void init(const Root &R) {
        memcpy(blk, R.s, 14); m = mR = R.m; valR = R.val; lowroot = 0; capsum = R.val;
        for (int f = 0; f < 14; f++) {
            memset(lmap[f], -1, 32); lm[f] = 0; depth[f] = 0; node[f] = 0;
            for (int i = 1; i <= 3; i++) for (int b = 0; b < 2; b++) {
                int g = R.s[2 * (frameA[f][i] - 1) + b]; int lid = lmap[f][g]; if (lid < 0) { lid = lm[f]; lmap[f][g] = lid; lm[f]++; }
                node[f] = fc[depth[f]][node[f]] + lid; depth[f]++;
            }
            cap[f] = min(valR, pm[6][node[f]]); capsum += cap[f];
        }
    }
    static inline int maxbyte16(__m128i x) {
        x = _mm_max_epu8(x, _mm_srli_si128(x, 8)); x = _mm_max_epu8(x, _mm_srli_si128(x, 4));
        x = _mm_max_epu8(x, _mm_srli_si128(x, 2)); x = _mm_max_epu8(x, _mm_srli_si128(x, 1));
        return _mm_cvtsi128_si32(x) & 0xff;
    }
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
        if ((__int128)448 * N4 * FLq > FLp) { Leaf L; memcpy(L.s, blk, 30); L.m = (u8)m; L.N4 = N4; out.push_back(L); }
    }
    // try to place label t in block j; returns false if pruned (state unchanged)
    struct Undo { u32 node[7]; u16 cap[7]; bool newl[7]; long capsum; int m; };
    bool place(int t, int j, Undo &u) {
        const int *F = fl[t]; long sum = capsum; u16 nc[7]; u32 nn[7];
        for (int k = 0; k < 7; k++) {
            int f = F[k]; int lid = lmap[f][j]; if (lid < 0) lid = lm[f];
            u32 ch = fc[depth[f]][node[f]] + lid; u16 v = pm[depth[f] + 1][ch];
            if (v > valR) { if (depth[f] == 13) return false; v = valR; }
            nc[k] = v; nn[k] = ch; sum += (long)v - cap[f];
        }
        if (sum * THq <= THnum) return false;
        u.capsum = capsum; u.m = m;
        for (int k = 0; k < 7; k++) {
            int f = F[k]; u.node[k] = node[f]; u.cap[k] = cap[f];
            if (lmap[f][j] < 0) { lmap[f][j] = lm[f]; lm[f]++; u.newl[k] = true; } else u.newl[k] = false;
            node[f] = nn[k]; cap[f] = nc[k]; depth[f]++;
        }
        capsum = sum; blk[t] = (u8)j; if (j == m) m++;
        return true;
    }
    void unplace(int t, int j, const Undo &u) {
        const int *F = fl[t];
        for (int k = 0; k < 7; k++) { int f = F[k]; depth[f]--; node[f] = u.node[k]; cap[f] = u.cap[k]; if (u.newl[k]) { lm[f]--; lmap[f][j] = -1; } }
        capsum = u.capsum; m = u.m;
    }
    void rec(int t) {
        if (t == 30) { leaf(); return; }
        nodes++; prof[t]++;
        int lo = (t == 14) ? 0 : lowroot;
        for (int j = lo; j <= m; j++) {
            if (j < mR && j < lo) continue;
            if (PAIRFREE && (t & 1) && j == blk[t - 1]) continue;
            Undo u; if (!place(t, j, u)) continue;
            int savelow = lowroot; if (t == 14 && KERNEL) lowroot = (j < mR) ? j : mR;
            rec(t + 1);
            lowroot = savelow; unplace(t, j, u);
        }
    }
};

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: d4search datadir floor_num floor_den [outfile] [nopairfree] [nokernel]\n  floor f = num/den in units of 1/13440: lists all partitions with H_4 > f/13440 (up to the reductions)\n"); return 1; }
    string dir = argv[1]; long long p = atoll(argv[2]), q = atoll(argv[3]); string outf = argc > 4 ? argv[4] : "";
    for (int i = 5; i < argc; i++) { if (!strcmp(argv[i], "nopairfree")) PAIRFREE = false; if (!strcmp(argv[i], "nokernel")) KERNEL = false; }
    for (int i = 0; i < 14; i++) { pm[i] = (const u16 *)mapfile(dir + "/d3_pmax_" + to_string(i) + ".u16"); fc[i] = (const u32 *)mapfile(dir + "/d3_fc_" + to_string(i) + ".u32"); }
    pm[14] = (const u16 *)mapfile(dir + "/d3_leaf.u16");
    // thresholds:  sum val > 256 (f - 3360)  <=>  sum*q > 256 (p - 3360 q)
    THq = q; THnum = 256 * (p - 3360 * q);
    FLq = q; FLp = (__int128)p << 30;
    // geometry
    for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) {
        u8 by[16]; for (int x = 0; x < 16; x++) by[x] = (__builtin_parity(a & x) ^ b) == 1;
        cov16[2 * (a - 1) + b] = _mm_loadu_si128((const __m128i *)by);
    }
    { int f = 0; for (int w = 1; w < 16; w++) { if (w == 8) continue; int k = 0; frameA[f][0] = 0; for (int a = 1; a < 16; a++) if (!__builtin_parity(a & w)) frameA[f][++k] = a;
            if (k != 7) { fprintf(stderr, "frame size\n"); return 2; }
            for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) if ((frameA[f][i] ^ frameA[f][j]) != frameA[f][i ^ j]) { fprintf(stderr, "sorted-subspace lemma fails\n"); return 2; }
            if (!(frameA[f][3] < 8 && frameA[f][4] >= 8)) { fprintf(stderr, "frame shape\n"); return 2; }
            f++; } }
    for (int t = 14; t < 30; t++) { int a = t / 2 + 1, b = t & 1, k = 0; for (int f = 0; f < 14; f++) for (int i = 4; i <= 7; i++) if (frameA[f][i] == a) { fl[t][k] = f; fposn[t][k] = 2 * (i - 1) + b; k++; } if (k != 7) { fprintf(stderr, "incidence\n"); return 2; } }
    // check that labels arrive at each frame in local order
    { int d[14]; for (int f = 0; f < 14; f++) d[f] = 6; for (int t = 14; t < 30; t++) for (int k = 0; k < 7; k++) { if (fposn[t][k] != d[fl[t][k]]) { fprintf(stderr, "order\n"); return 2; } d[fl[t][k]]++; } }
    // roots
    { ifstream in(dir + "/d3_orbits.txt"); int val, st, pf; unsigned long long cnt; string rgs; int minval = 65536;
        while (in >> val >> cnt >> st >> pf >> rgs) { minval = min(minval, val); if ((long long)15 * val * THq <= THnum) continue; if (PAIRFREE && !pf) continue; Root R; R.val = (u16)val; R.m = 0; for (int i = 0; i < 14; i++) { int c = rgs[i]; R.s[i] = (u8)(c <= '9' ? c - '0' : c - 'a' + 10); R.m = max(R.m, R.s[i] + 1); } roots.push_back(R); }
        // completeness of the root list: every orbit with 15*val > TH must be in the file, i.e. the file's cutoff must be low enough
        if ((long long)15 * (minval - 1) * THq > THnum) { fprintf(stderr, "root list d3_orbits.txt does not reach low enough (min val %d) for this floor\n", minval); return 3; }
    }
    fprintf(stderr, "floor %lld/%lld, %zu roots, pairfree=%d kernel=%d\n", p, q, roots.size(), (int)PAIRFREE, (int)KERNEL);
    // tasks: (root, j14, j15)
    struct Task { int r, j14, j15; }; vector<Task> tasks;
    for (size_t r = 0; r < roots.size(); r++) for (int j14 = 0; j14 <= roots[r].m; j14++) for (int j15 = 0; j15 <= roots[r].m + 1; j15++) tasks.push_back({(int)r, j14, j15});
    int nt = omp_get_max_threads(); vector<State> S(nt); double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1)
    for (size_t ti = 0; ti < tasks.size(); ti++) {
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
    u64 nodes = 0, nleaf = 0, best = 0; vector<Leaf> all; u64 prof[31] = {0}; for (auto &s : S) for (int i = 0; i < 31; i++) prof[i] += s.prof[i];
    printf("nodes by label index:"); for (int i = 16; i < 30; i++) printf(" %d:%llu", i, (unsigned long long)prof[i]); printf("\n");
    for (auto &s : S) { nodes += s.nodes; nleaf += s.nleaf; best = max(best, s.bestN4); all.insert(all.end(), s.out.begin(), s.out.end()); }
    sort(all.begin(), all.end(), [](const Leaf &a, const Leaf &b) { if (a.N4 != b.N4) return a.N4 > b.N4; return memcmp(a.s, b.s, 30) < 0; });
    printf("floor %lld/%lld (x1/13440): roots %zu, nodes %llu, exactly scored leaves %llu, leaves above floor %zu, time %.1f s\n", p, q, roots.size(), (unsigned long long)nodes, (unsigned long long)nleaf, all.size(), omp_get_wtime() - t0);
    printf("best exactly scored leaf: N4 = %llu  => 13440*H_4 = %.6f  (H_4 = %llu / %llu)\n", (unsigned long long)best, 448.0 * best / 1073741824.0, (unsigned long long)best, (unsigned long long)30 << 30);
    map<u64, u64> lev; for (auto &L : all) lev[L.N4]++;
    for (auto it = lev.rbegin(); it != lev.rend(); ++it) printf("  13440*H_4 = %.6f : %llu leaves\n", 448.0 * it->first / 1073741824.0, (unsigned long long)it->second);
    if (!outf.empty()) { FILE *f = fopen(outf.c_str(), "w"); for (auto &L : all) { fprintf(f, "%llu %d ", (unsigned long long)L.N4, L.m); for (int i = 0; i < 30; i++) fputc(L.s[i] < 10 ? '0' + L.s[i] : 'a' + L.s[i] - 10, f); fputc('\n', f); } fclose(f); }
    return 0;
}
