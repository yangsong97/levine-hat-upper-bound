// h4own.cpp -- structure agent, 19 November 2026.  Written from the text of Appendix B, Sections B.1 to B.3, of the paper
// (paper/stage4a-appendixB.zip, aB-inputs.tex) and from the definitions of its Section 2, and from nothing else: no program of the
// literature agent, of the solvers agent or of Verifier 2 was opened for it.
//   h4own table  T3FILE                 the table of level 3 (Computation B:d3): N(Q) for all 190,899,322 partitions, written as u32
//                                        (little endian) in the lexicographic order of the block strings; histogram and counts
//   h4own orbits T3FILE CUT             the partitions with N >= CUT: number, number of orbits under G_3, sum of orbit sizes
//   h4own search T3FILE L [MAXBLOCKS]   the search A_4(L) of Definition B:A4 (rules (i) and (ii), all leaves evaluated from the definition)
//   h4own two    FLOOR                  all partitions of level 4 with at most two blocks, evaluated from the definition:
//                                        sum over those with h > FLOOR of the number of their best hyperplanes
//   h4own orbits4 FILE                  orbits under G_4 of the partitions of level 4 in FILE (block strings of 30 characters)
// Build: g++ -O2 -march=native -fopenmp -std=c++17 -o h4own h4own.cpp
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32; typedef long long ll;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static inline int maxbyte8(u64 v) { __m128i a = _mm_cvtsi64_si128((long long)v); a = _mm_max_epu8(a, _mm_srli_epi64(a, 32)); a = _mm_max_epu8(a, _mm_srli_epi64(a, 16)); a = _mm_max_epu8(a, _mm_srli_epi64(a, 8)); return _mm_cvtsi128_si32(a) & 255; }
static void die(const char *m) { fprintf(stderr, "FATAL: %s\n", m); exit(3); }

// ------------------------------------------------------------------ block strings of level 3: ranks, children
// KB[j][r] = number of blocks of the block string of length j with lexicographic rank r; CS[j][r] = rank (at length j+1) of its first child;
// its children are the next digit c = 0..k, with ranks CS[j][r] + c.
static std::vector<uint8_t> KB[15]; static std::vector<u32> CS[14]; static std::vector<u32> PM[15]; static u32 *T3 = nullptr;
static const ll BELL[15] = {1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975, 678570, 4213597, 27644437, 190899322};
static void build_index() {
    KB[0].assign(1, 0);
    for (int j = 0; j < 14; j++) {
        size_t n = KB[j].size(); CS[j].resize(n); ll tot = 0;
        for (size_t r = 0; r < n; r++) { CS[j][r] = (u32)tot; tot += KB[j][r] + 1; }
        if (tot != BELL[j + 1]) die("number of block strings is not the Bell number");
        KB[j + 1].resize((size_t)tot);
        for (size_t r = 0; r < n; r++) { int k = KB[j][r]; for (int c = 0; c <= k; c++) KB[j + 1][CS[j][r] + c] = (uint8_t)(k + (c == k)); }
    }
}
static u64 cov3[14];     // label i = 2(a-1)+b of level 3, a = 1..7: byte x is 1 iff the label covers the point x (a.x + b = 1)
struct TabCtx { std::vector<u64> S[14]; ll rank; };
static void tabrec(TabCtx &C, int j, int k) {      // block string of length j with k blocks; C.S[j][z] = cover counts of the union of the blocks in z
    const u64 cv = cov3[j]; const u64 *S = C.S[j].data(); size_t n = (size_t)1 << k;
    if (j == 13) {
        for (int c = 0; c <= k; c++) { ll sum = 0;
            if (c < k) { for (size_t z = 0; z < n; z++) sum += maxbyte8(S[z] + (cv & (0 - (u64)((z >> c) & 1)))); T3[C.rank++] = (u32)(sum << (14 - k)); }
            else { for (size_t z = 0; z < n; z++) sum += maxbyte8(S[z]) + maxbyte8(S[z] + cv); T3[C.rank++] = (u32)(sum << (13 - k)); } }
        return; }
    u64 *S2 = C.S[j + 1].data();
    for (int c = 0; c <= k; c++) {
        if (c < k) { for (size_t z = 0; z < n; z++) S2[z] = S[z] + (cv & (0 - (u64)((z >> c) & 1))); tabrec(C, j + 1, k); }
        else { for (size_t z = 0; z < n; z++) { S2[z] = S[z]; S2[z | n] = S[z] + cv; } tabrec(C, j + 1, k + 1); } }
}
static void init3() { for (int i = 0; i < 14; i++) { int a = i / 2 + 1, b = i & 1; u64 v = 0; for (int x = 0; x < 8; x++) if ((par(a & x) ^ b) == 1) v |= (u64)1 << (8 * x); cov3[i] = v; }
    for (int x = 0; x < 8; x++) { int n = 0; for (int i = 0; i < 14; i++) n += (cov3[i] >> (8 * x)) & 1; if (n != 7) die("a point of level 3 is not covered by 7 labels"); } }
static void compute_table() {
    T3 = (u32 *)malloc(sizeof(u32) * (size_t)BELL[14]); if (!T3) die("memory");
    memset(T3, 0xff, sizeof(u32) * (size_t)BELL[14]);
    // tasks: the 877 block strings of length 7, in lexicographic order
    std::vector<std::array<int, 8>> pre; { int c[7]; std::function<void(int, int)> rec = [&](int j, int k) { if (j == 7) { std::array<int, 8> a; for (int i = 0; i < 7; i++) a[i] = c[i]; a[7] = k; pre.push_back(a); return; } for (int d = 0; d <= k; d++) { c[j] = d; rec(j + 1, k + (d == k)); } }; rec(0, 0); }
    if ((ll)pre.size() != BELL[7]) die("tasks");
    ll done = 0;
    #pragma omp parallel for schedule(dynamic, 1) reduction(+ : done)
    for (size_t t = 0; t < pre.size(); t++) {
        TabCtx C; for (int j = 0; j < 14; j++) C.S[j].assign((size_t)1 << j, 0);
        // the node of the task: its rank at length 7, then the rank of its first complete descendant
        u32 r = 0; for (int j = 0; j < 7; j++) r = CS[j][r] + pre[t][j]; if (r != t) die("rank of a task");
        u32 q = r; for (int j = 7; j < 14; j++) q = CS[j][q]; C.rank = q;
        // cover counts of the prefix
        int k = 0; C.S[0][0] = 0;
        for (int j = 0; j < 7; j++) { int c = pre[t][j]; size_t n = (size_t)1 << k; const u64 *S = C.S[j].data(); u64 *S2 = C.S[j + 1].data();
            if (c < k) { for (size_t z = 0; z < n; z++) S2[z] = S[z] + (cov3[j] & (0 - (u64)((z >> c) & 1))); } else { for (size_t z = 0; z < n; z++) { S2[z] = S[z]; S2[z | n] = S[z] + cov3[j]; } k++; } }
        if (k != pre[t][7]) die("blocks of a task");
        ll r0 = C.rank; tabrec(C, 7, k); done += C.rank - r0; }
    if (done != BELL[14]) die("number of table entries written");
    for (ll i = 0; i < BELL[14]; i++) if (T3[i] == 0xffffffffu) die("unset table entry");
}
static void load_or_make_table(const char *fn, bool must_exist) {
    FILE *f = fopen(fn, "rb");
    if (f) { T3 = (u32 *)malloc(sizeof(u32) * (size_t)BELL[14]); if (!T3) die("memory"); size_t n = fread(T3, sizeof(u32), (size_t)BELL[14], f); int extra = fgetc(f); fclose(f);
        if ((ll)n != BELL[14] || extra != EOF) die("table file has not exactly 190899322 entries of 4 bytes"); fprintf(stderr, "table read from %s\n", fn); return; }
    if (must_exist) die("table file missing (make it with: h4own table FILE)");
    compute_table(); f = fopen(fn, "wb"); if (!f) die("cannot write the table file"); if (fwrite(T3, sizeof(u32), (size_t)BELL[14], f) != (size_t)BELL[14] || fclose(f) != 0) die("write of the table file");
}
static void prefix_maxima() {      // PM[j][r] = largest N of a completion of the block string of length j and rank r
    PM[14].assign(T3, T3 + BELL[14]);
    for (int j = 13; j >= 0; j--) { size_t n = KB[j].size(); PM[j].resize(n); for (size_t r = 0; r < n; r++) { u32 m = 0; u32 s = CS[j][r]; for (int c = 0; c <= KB[j][r]; c++) m = std::max(m, PM[j + 1][s + c]); PM[j][r] = m; } }
}
// ------------------------------------------------------------------ the group G_3 on the 14 labels
static int G3inv[2688][14]; static int NG3 = 0;      // G3inv[g][m] = the label whose image under g is m
static void gen_G3() {
    for (int c0 = 1; c0 < 8; c0++) for (int c1 = 1; c1 < 8; c1++) for (int c2 = 1; c2 < 8; c2++) {
        int img[8]; bool seen[8] = {0}; bool ok = true; for (int a = 0; a < 8; a++) { int r = ((a & 1) ? c0 : 0) ^ ((a & 2) ? c1 : 0) ^ ((a & 4) ? c2 : 0); img[a] = r; if (seen[r]) ok = false; seen[r] = true; }
        if (!ok) continue;
        for (int u = 0; u < 8; u++) for (int s = 0; s < 2; s++) { for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) { int m = 2 * (img[a] - 1) + (b ^ par(u & a) ^ s); G3inv[NG3][m] = 2 * (a - 1) + b; } NG3++; } }
    if (NG3 != 2688) die("order of G_3");
}
// 0 if some image of the block string c is lexicographically smaller; otherwise the number of g with g(c) = c
static int canon3(const int *c) { int stab = 0;
    for (int g = 0; g < NG3; g++) { int ren[14]; for (int i = 0; i < 14; i++) ren[i] = -1; int nb = 0, m = 0;
        for (; m < 14; m++) { int b = c[G3inv[g][m]]; if (ren[b] < 0) ren[b] = nb++; int v = ren[b]; if (v < c[m]) return 0; if (v > c[m]) break; }
        if (m == 14) stab++; }
    return stab; }
struct Root { int c[14]; int K; u32 N; int osize; };
// all partitions of level 3 with N >= cut (and at most maxb blocks): count; the lexicographically smallest member of every orbit
static void collect_roots(u32 cut, int maxb, std::vector<Root> &roots, ll &nparts, ll &orbsum) {
    std::vector<std::array<int, 15>> sel; { int c[14]; ll rank = 0;
        std::function<void(int, int)> rec = [&](int j, int k) { if (j == 14) { if (T3[rank] >= cut && k <= maxb) { std::array<int, 15> a; for (int i = 0; i < 14; i++) a[i] = c[i]; a[14] = k; sel.push_back(a); } rank++; return; }
            for (int d = 0; d <= k; d++) { c[j] = d; rec(j + 1, k + (d == k)); } };
        rec(0, 0); if (rank != BELL[14]) die("enumeration of level 3"); }
    nparts = (ll)sel.size(); std::vector<int> st(sel.size(), 0);
    #pragma omp parallel for schedule(dynamic, 256)
    for (size_t i = 0; i < sel.size(); i++) st[i] = canon3(sel[i].data());
    orbsum = 0; roots.clear();
    for (size_t i = 0; i < sel.size(); i++) if (st[i]) { if (2688 % st[i]) die("stabiliser order does not divide 2688"); Root R; for (int q = 0; q < 14; q++) R.c[q] = sel[i][q]; R.K = sel[i][14]; R.osize = 2688 / st[i];
        u32 r = 0; for (int j = 0; j < 14; j++) r = CS[j][r] + R.c[j]; R.N = T3[r]; orbsum += R.osize; roots.push_back(R); }
}
// ------------------------------------------------------------------ level 4
static u64 cov4lo[30], cov4hi[30];        // cover of the 16 points by the label i = 2(a-1)+b, a = 1..15: bytes of two words
static int HN[14];                         // the 14 hyperplanes T_n, n != 8, by slot
static int HL[14][14];                     // their labels in the order of the indices of level 4
static int LH[30][7];                      // for an outside label (index 14..29): the 7 slots that contain it
static void init4() {
    for (int i = 0; i < 30; i++) { int a = i / 2 + 1, b = i & 1; u64 lo = 0, hi = 0; for (int x = 0; x < 16; x++) if ((par(a & x) ^ b) == 1) { if (x < 8) lo |= (u64)1 << (8 * x); else hi |= (u64)1 << (8 * (x - 8)); } cov4lo[i] = lo; cov4hi[i] = hi; }
    int h = 0; int cnt[30] = {0};
    for (int n = 1; n < 16; n++) { if (n == 8) continue; HN[h] = n; int q = 0; for (int a = 1; a < 16; a++) if (!par(a & n)) { HL[h][q++] = 2 * (a - 1); HL[h][q++] = 2 * (a - 1) + 1; } if (q != 14) die("hyperplane size");
        for (int z = 0; z < 6; z++) if (HL[h][z] >= 14) die("the first six labels of T_n are not root labels"); for (int z = 6; z < 14; z++) { if (HL[h][z] < 14) die("more than three root directions in T_n"); LH[HL[h][z]][cnt[HL[h][z]]++] = h; } h++; }
    for (int i = 14; i < 30; i++) if (cnt[i] != 7) die("an outside label is not in 7 hyperplanes");
}
// N30 = 2^30 * 30 * H_4 from the definition: sum over the sets of kept blocks of the largest number of kept labels that cover a point
static ll evalN30(const int *c, int K) {
    u64 lo[30], hi[30]; for (int b = 0; b < K; b++) lo[b] = hi[b] = 0; for (int i = 0; i < 30; i++) { lo[c[i]] += cov4lo[i]; hi[c[i]] += cov4hi[i]; }
    u64 slo = 0, shi = 0; ll sum = 0;
    for (u64 z = 1; z < ((u64)1 << K); z++) { int b = __builtin_ctzll(z); u64 gray = z ^ (z >> 1); if ((gray >> b) & 1) { slo += lo[b]; shi += hi[b]; } else { slo -= lo[b]; shi -= hi[b]; } sum += std::max(maxbyte8(slo), maxbyte8(shi)); }
    return sum << (30 - K); }
// N_n from the definition, as a maximum over the 16 points, without a transport: labels with direction a, a.n = 0
static ll evalNn(const int *c, int n) {
    int ren[30]; for (int i = 0; i < 30; i++) ren[i] = -1; int k = 0; u64 lo[14], hi[14];
    for (int a = 1; a < 16; a++) if (!par(a & n)) for (int b = 0; b < 2; b++) { int i = 2 * (a - 1) + b; int g = c[i]; if (ren[g] < 0) { ren[g] = k; lo[k] = hi[k] = 0; k++; } lo[ren[g]] += cov4lo[i]; hi[ren[g]] += cov4hi[i]; }
    u64 slo = 0, shi = 0; ll sum = 0;
    for (u64 z = 1; z < ((u64)1 << k); z++) { int b = __builtin_ctzll(z); u64 gray = z ^ (z >> 1); if ((gray >> b) & 1) { slo += lo[b]; shi += hi[b]; } else { slo -= lo[b]; shi -= hi[b]; } sum += std::max(maxbyte8(slo), maxbyte8(shi)); }
    return sum << (14 - k); }
struct Ctx {
    u32 r[14]; uint8_t jl[14], kl[14]; int8_t lm[14][32]; u32 B[14]; ll S; int c[30]; u32 NR; ll thr; int maxb; int ri;
    ll gen = 0, kept = 0, d1 = 0, d2 = 0, leaves = 0, above = 0, avgviol = 0, tchecks = 0, tbad = 0; ll best = -1; int maxK = 0;
    std::vector<std::pair<std::string, int>> bestl; std::unordered_map<ll, ll> vals; std::vector<ll> bestPerRoot, abovePerRoot;
};
static std::vector<Root> ROOTS;
static void init_root(Ctx &X, int ri) { const Root &R = ROOTS[ri]; X.ri = ri; X.NR = R.N; memset(X.lm, -1, sizeof X.lm); X.S = R.N;
    for (int h = 0; h < 14; h++) { u32 r = 0; int k = 0; for (int q = 0; q < 6; q++) { int g = R.c[HL[h][q]]; int d = X.lm[h][g]; if (d < 0) { d = k; X.lm[h][g] = (int8_t)d; k++; } r = CS[q][r] + d; }
        X.r[h] = r; X.jl[h] = 6; X.kl[h] = (uint8_t)k; X.B[h] = PM[6][r]; X.S += std::min(X.B[h], X.NR); }
    for (int i = 0; i < 14; i++) X.c[i] = R.c[i]; }
static inline bool apply(Ctx &X, int i, int g) {       // places the label i into the block g; returns true if rule (i) discards
    bool dis = false;
    for (int q = 0; q < 7; q++) { int h = LH[i][q]; int d = X.lm[h][g]; if (d < 0) { d = X.kl[h]; X.lm[h][g] = (int8_t)d; X.kl[h]++; }
        int j = X.jl[h]; u32 nr = CS[j][X.r[h]] + d; X.r[h] = nr; X.jl[h] = (uint8_t)(j + 1); u32 nb = PM[j + 1][nr];
        X.S += (ll)std::min(nb, X.NR) - (ll)std::min(X.B[h], X.NR); X.B[h] = nb; if (j + 1 == 14 && nb > X.NR) dis = true; }
    X.c[i] = g; return dis; }
static ll FLOORNUM;      // 4860 - L
static void leaf(Ctx &X, int K) {
    X.leaves++; if (K > X.maxK) X.maxK = K; ll N30 = evalN30(X.c, K); X.vals[N30]++;
    ll sumN = X.NR; for (int h = 0; h < 14; h++) { if (X.jl[h] != 14) die("leaf with an incomplete hyperplane"); sumN += X.B[h]; }
    if ((__int128)7 * N30 > (__int128)sumN * 65536) X.avgviol++;                    // Lemma B:avg (a): 448 N30 / 2^30 <= sum N_n / 256
    if ((__int128)448 * N30 > (__int128)FLOORNUM * ((ll)1 << 30)) { X.above++; X.abovePerRoot[X.ri]++; }
    if (N30 > X.bestPerRoot[X.ri]) X.bestPerRoot[X.ri] = N30;
    bool isbest = N30 >= X.best;
    if (N30 > X.best) { X.best = N30; X.bestl.clear(); }
    if (isbest) { std::string s(30, '0'); for (int i = 0; i < 30; i++) s[i] = "0123456789abcdefghijklmnopqrstuvwxyz"[X.c[i]]; X.bestl.push_back({s, X.ri}); }
    if (isbest || (X.leaves & 63) == 0) {       // the 15 numbers N_n from the definition against the table and the standard transport
        X.tchecks++; if (evalNn(X.c, 8) != (ll)X.NR) X.tbad++; for (int h = 0; h < 14; h++) if (evalNn(X.c, HN[h]) != (ll)X.B[h]) X.tbad++; }
}
static void rec(Ctx &X, int i, int K, int stop, std::vector<std::vector<int>> *tasks, std::vector<int> &path) {
    for (int g = 0; g <= K; g++) {
        if (g == K && K >= X.maxb) break;
        u32 sr[7]; uint8_t sk[7]; u32 sB[7]; int8_t sl[7]; ll S0 = X.S;
        for (int q = 0; q < 7; q++) { int h = LH[i][q]; sr[q] = X.r[h]; sk[q] = X.kl[h]; sB[q] = X.B[h]; sl[q] = X.lm[h][g]; }
        bool dis = apply(X, i, g); X.gen++;
        if (dis) X.d1++; else if (X.S <= X.thr) X.d2++;
        else { X.kept++; int K2 = K + (g == K);
            if (i == 29) leaf(X, K2);
            else if (i + 1 == stop) { path.push_back(g); std::vector<int> t = path; t.push_back(K2); tasks->push_back(t); path.pop_back(); }
            else { path.push_back(g); rec(X, i + 1, K2, stop, tasks, path); path.pop_back(); } }
        for (int q = 0; q < 7; q++) { int h = LH[i][q]; X.r[h] = sr[q]; X.kl[h] = sk[q]; X.B[h] = sB[q]; X.lm[h][g] = sl[q]; X.jl[h]--; }
        X.S = S0; }
}
// ------------------------------------------------------------------ G_4 on the 30 labels
static std::vector<std::array<uint8_t, 30>> G4inv;
static void gen_G4() {
    for (int c0 = 1; c0 < 16; c0++) for (int c1 = 1; c1 < 16; c1++) for (int c2 = 1; c2 < 16; c2++) for (int c3 = 1; c3 < 16; c3++) {
        int img[16]; bool seen[16] = {0}; bool ok = true; for (int a = 0; a < 16; a++) { int r = ((a & 1) ? c0 : 0) ^ ((a & 2) ? c1 : 0) ^ ((a & 4) ? c2 : 0) ^ ((a & 8) ? c3 : 0); img[a] = r; if (seen[r]) ok = false; seen[r] = true; }
        if (!ok) continue;
        for (int u = 0; u < 16; u++) for (int s = 0; s < 2; s++) { std::array<uint8_t, 30> p; for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) p[2 * (img[a] - 1) + (b ^ par(u & a) ^ s)] = (uint8_t)(2 * (a - 1) + b); G4inv.push_back(p); } }
    if (G4inv.size() != 645120) die("order of G_4");
}
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: h4own table T3FILE | orbits T3FILE CUT | search T3FILE L [MAXBLOCKS] | two FLOOR | orbits4 FILE\n"); return 2; }
    std::string mode = argv[1]; init3(); init4();
    if (mode == "table") {
        if (argc < 3) return 2; build_index(); compute_table(); FILE *f = fopen(argv[2], "wb"); if (!f) die("cannot write the table file");
        if (fwrite(T3, sizeof(u32), (size_t)BELL[14], f) != (size_t)BELL[14] || fclose(f) != 0) die("write of the table file");
        std::vector<ll> hist(114689, 0); for (ll i = 0; i < BELL[14]; i++) { if (T3[i] > 114688) die("table entry above 7 * 2^14"); hist[T3[i]]++; }
        int nv = 0; u32 mx = 0, mn = 0xffffffffu; for (u32 v = 0; v <= 114688; v++) if (hist[v]) { nv++; mx = v; if (mn == 0xffffffffu) mn = v; }
        printf("table of level 3: %lld entries; %d different values; largest %u on %lld partitions; smallest %u on %lld partitions\n", BELL[14], nv, mx, hist[mx], mn, hist[mn]);
        for (u32 cut : {81920u, 80576u}) { ll n = 0; u32 below = 0; for (u32 v = 0; v <= 114688; v++) if (hist[v]) { if (v >= cut) n += hist[v]; else below = v; } printf("partitions with N >= %u: %lld; largest entry below %u: %u\n", cut, n, cut, below); }
        printf("values and numbers of partitions, from the largest:\n"); for (int v = 114688; v >= 0; v--) if (hist[v]) printf("  %d %lld\n", v, hist[v]);
        return 0; }
    if (mode == "orbits") {
        if (argc < 4) return 2; build_index(); load_or_make_table(argv[2], true); gen_G3(); u32 cut = (u32)atol(argv[3]); if (cut < 57344 || cut > 82944) die("CUT out of range");
        std::vector<Root> roots; ll np, os; collect_roots(cut, 14, roots, np, os);
        printf("partitions of level 3 with N >= %u: %lld; orbits under G_3 (block strings that are the smallest of their 2688 images): %zu; sum of the orbit sizes: %lld (%s)\n", cut, np, roots.size(), os, os == np ? "equal" : "DIFFERENT");
        std::map<u32, std::pair<ll, ll>> lev; for (auto &R : roots) { lev[R.N].first++; lev[R.N].second += R.osize; }
        for (auto it = lev.rbegin(); it != lev.rend(); ++it) printf("  N = %u: %lld orbits, %lld partitions\n", it->first, it->second.first, it->second.second);
        if (argc > 4) { FILE *f = fopen(argv[4], "w"); if (!f) die("cannot write"); for (auto &R : roots) { for (int i = 0; i < 14; i++) fputc("0123456789abcdef"[R.c[i]], f); fprintf(f, " %u %d\n", R.N, R.osize); } fclose(f); }
        return os == np ? 0 : 1; }
    if (mode == "search") {
        if (argc < 4) return 2; char *end; long L = strtol(argv[3], &end, 10); if (*end || L < 0 || L > 4860) die("L must be an integer from 0 to 4860");
        int maxb = argc > 4 ? atoi(argv[4]) : 30; if (maxb < 1 || maxb > 30) die("MAXBLOCKS");
        build_index(); load_or_make_table(argv[2], true); prefix_maxima(); gen_G3(); FLOORNUM = 4860 - L;
        // roots: 15 (82944 - N) < 256 L
        u32 cut = 0xffffffffu; for (ll v = 82944; v >= 0; v--) { if (15 * (82944 - v) < 256 * L) cut = (u32)v; else break; }
        ll np = 0, os = 0; if (cut != 0xffffffffu) collect_roots(cut, maxb, ROOTS, np, os);
        if (np != os) die("the orbit sizes of the roots do not add up to the number of partitions");
        ll thr = 256 * (4860 - L); int nt = omp_get_max_threads();
        printf("search A_4(L), L = %ld, 4860 - L = %lld%s: roots %zu (partitions of level 3 with 15 (82944 - N) < 256 L, that is N >= %u: %lld = sum of the orbit sizes); threads %d\n", L, FLOORNUM, maxb < 30 ? " [restricted to MAXBLOCKS blocks]" : "", ROOTS.size(), cut == 0xffffffffu ? 0u : cut, np, nt);
        // nodes above the tasks: the root nodes and three outside labels, sequentially
        Ctx P; P.maxb = maxb; P.thr = thr; P.bestPerRoot.assign(ROOTS.size(), -1); P.abovePerRoot.assign(ROOTS.size(), 0); std::vector<std::vector<int>> tasks;
        for (size_t ri = 0; ri < ROOTS.size(); ri++) { init_root(P, (int)ri); P.gen++; if (P.S <= thr) { P.d2++; continue; } P.kept++; std::vector<std::vector<int>> tk; std::vector<int> path; rec(P, 14, ROOTS[ri].K, 17, &tk, path); for (auto &t : tk) { t.push_back((int)ri); tasks.push_back(t); } }
        std::vector<Ctx> ctx(nt); for (auto &X : ctx) { X.maxb = maxb; X.thr = thr; X.bestPerRoot.assign(ROOTS.size(), -1); X.abovePerRoot.assign(ROOTS.size(), 0); }
        ll ndone = 0;
        #pragma omp parallel for schedule(dynamic, 1)
        for (size_t t = 0; t < tasks.size(); t++) { Ctx &X = ctx[omp_get_thread_num()]; const std::vector<int> &tk = tasks[t]; int ri = tk[4]; init_root(X, ri);
            for (int q = 0; q < 3; q++) if (apply(X, 14 + q, tk[q])) die("a task node is discarded");
            if (X.S <= thr) die("a task node is discarded by rule (ii)");
            std::vector<int> path; rec(X, 17, tk[3], -1, nullptr, path);
            #pragma omp critical
            { ndone++; if (ndone % 2000 == 0) { fprintf(stderr, "  tasks done %lld of %zu\n", ndone, tasks.size()); fflush(stderr); } } }
        // totals
        ll gen = P.gen, kept = P.kept, d1 = P.d1, d2 = P.d2, leaves = P.leaves, above = P.above, av = P.avgviol, tc = P.tchecks, tb = P.tbad, best = P.best; int maxK = P.maxK; std::map<ll, ll> vals; std::vector<ll> bpr(ROOTS.size(), -1);
        for (auto &kv : P.vals) vals[kv.first] += kv.second;
        for (auto &X : ctx) { gen += X.gen; kept += X.kept; d1 += X.d1; d2 += X.d2; leaves += X.leaves; above += X.above; av += X.avgviol; tc += X.tchecks; tb += X.tbad; best = std::max(best, X.best); maxK = std::max(maxK, X.maxK); for (auto &kv : X.vals) vals[kv.first] += kv.second; for (size_t i = 0; i < bpr.size(); i++) bpr[i] = std::max(bpr[i], X.bestPerRoot[i]); }
        for (size_t i = 0; i < bpr.size(); i++) bpr[i] = std::max(bpr[i], P.bestPerRoot[i]);
        std::vector<std::pair<std::string, int>> bl; for (auto &s : P.bestl) if (P.best == best) bl.push_back(s); for (auto &X : ctx) if (X.best == best) for (auto &s : X.bestl) bl.push_back(s);
        std::sort(bl.begin(), bl.end());
        printf("tasks %zu; nodes generated %lld (root nodes included); discarded by rule (i) %lld, by rule (ii) %lld; not discarded %lld; leaves (complete partitions not discarded) %lld; most blocks of a leaf %d\n", tasks.size(), gen, d1, d2, kept, leaves, maxK);
        printf("different values N30 among the leaves: %zu\n", vals.size());
        if (leaves) { ll g = std::__gcd(best * 448, (ll)1 << 30); printf("largest N30 among the leaves: %lld, that is h = 448 N30 / 2^30 = %lld/%lld; leaves with this value: %zu; leaves with h > 4860 - L: %lld\n", best, best * 448 / g, ((ll)1 << 30) / g, bl.size(), above); }
        printf("leaves that violate h <= (sum of the 15 N_n)/256 (must be 0): %lld; leaves on which the 15 N_n were computed from the definition without transport: %lld, differences from the table values (must be 0): %lld\n", av, tc, tb);
        ll wsum = 0, wall = 0; std::map<int, ll> perRoot; for (auto &s : bl) perRoot[s.second]++; for (auto &kv : perRoot) wsum += kv.second * ROOTS[kv.first].osize;
        for (size_t i = 0; i < ROOTS.size(); i++) { ll a = P.abovePerRoot[i]; for (auto &X : ctx) a += X.abovePerRoot[i]; wall += a * ROOTS[i].osize; }
        printf("sum over the roots of (orbit size of the root) x (number of its leaves with the largest value): %lld; times 15: %lld\n", wsum, 15 * wsum);
        printf("sum over the roots of (orbit size of the root) x (number of its leaves with h > 4860 - L): %lld; times 15: %lld\n", wall, 15 * wall);
        if (leaves) { std::string fn = std::string("leaves_L") + argv[3] + (maxb < 30 ? std::string("_b") + argv[4] : std::string()) + "_top.txt"; FILE *f = fopen(fn.c_str(), "w"); if (!f) die("cannot write the leaf file"); for (auto &s : bl) { fprintf(f, "%s %d ", s.first.c_str(), s.second); for (int i = 0; i < 14; i++) fputc("0123456789abcdef"[ROOTS[s.second].c[i]], f); fputc('\n', f); } fclose(f); printf("the leaves with the largest value: file %s\n", fn.c_str()); }
        std::string fv = std::string("values_L") + argv[3] + (maxb < 30 ? std::string("_b") + argv[4] : std::string()) + ".txt"; { FILE *f = fopen(fv.c_str(), "w"); if (f) { for (auto it = vals.rbegin(); it != vals.rend(); ++it) fprintf(f, "%lld %lld\n", it->first, it->second); fclose(f); } }
        // weighted count of the leaves above the floor, for the identity with a complete enumeration (mode two)
        return 0; }
    if (mode == "two") {
        if (argc < 3) return 2; ll floorv = atoll(argv[2]);
        // label 0 in block 0; the other 29 labels by a Gray code; c0 = cover counts of block 0, for all labels and for the labels of each T_n
        __m128i cv[30]; for (int i = 0; i < 30; i++) cv[i] = _mm_set_epi64x((long long)cov4hi[i], (long long)cov4lo[i]);
        std::vector<int> hyp[30]; for (int i = 0; i < 30; i++) { int a = i / 2 + 1; for (int n = 1; n < 16; n++) if (!par(a & n)) hyp[i].push_back(n); if (hyp[i].size() != 7) die("7 hyperplanes"); }
        auto mx = [](__m128i v) { v = _mm_max_epu8(v, _mm_srli_si128(v, 8)); v = _mm_max_epu8(v, _mm_srli_si128(v, 4)); v = _mm_max_epu8(v, _mm_srli_si128(v, 2)); v = _mm_max_epu8(v, _mm_srli_si128(v, 1)); return _mm_cvtsi128_si32(v) & 255; };
        auto mnf = [](__m128i v) { v = _mm_min_epu8(v, _mm_srli_si128(v, 8)); v = _mm_min_epu8(v, _mm_shufflelo_epi16(v, 0x0e)); __m128i w = _mm_min_epu8(v, _mm_srli_epi32(v, 16)); w = _mm_min_epu8(w, _mm_srli_epi16(w, 8)); return _mm_cvtsi128_si32(w) & 255; };
        ll nabove = 0, wabove = 0, total = 0; int best = 0; ll nbest = 0;
        #pragma omp parallel for schedule(static, 1) reduction(+ : nabove, wabove, total)
        for (int top = 0; top < 64; top++) {        // labels 24..29 fixed by top; labels 1..23 by the Gray code
            int c[30]; c[0] = 0; for (int i = 1; i < 24; i++) c[i] = 0; for (int i = 24; i < 30; i++) c[i] = (top >> (i - 24)) & 1;
            __m128i G = _mm_setzero_si128(), Hn[16]; for (int n = 0; n < 16; n++) Hn[n] = _mm_setzero_si128();
            for (int i = 0; i < 30; i++) if (c[i] == 0) { G = _mm_add_epi8(G, cv[i]); for (int n : hyp[i]) Hn[n] = _mm_add_epi8(Hn[n], cv[i]); }
            int lbest = 0; ll lnbest = 0;
            for (u32 z = 0; z < (1u << 23); z++) {
                if (z) { int bit = __builtin_ctz(z); int i = 1 + bit; if (c[i] == 0) { c[i] = 1; G = _mm_sub_epi8(G, cv[i]); for (int n : hyp[i]) Hn[n] = _mm_sub_epi8(Hn[n], cv[i]); } else { c[i] = 0; G = _mm_add_epi8(G, cv[i]); for (int n : hyp[i]) Hn[n] = _mm_add_epi8(Hn[n], cv[i]); } }
                total++; int sum = mx(G) + 15 - mnf(G) + 15;        // N30 = sum << 28 ; h = 112 sum
                if (sum > lbest) { lbest = sum; lnbest = 0; } if (sum == lbest) lnbest++;
                if ((ll)112 * sum > floorv) { nabove++; int bn = 0, m = 0; for (int n = 1; n < 16; n++) { int s = mx(Hn[n]) + 7 - mnf(Hn[n]) + 7; if (s > bn) { bn = s; m = 0; } if (s == bn) m++; } wabove += m; } }
            #pragma omp critical
            { if (lbest > best) { best = lbest; nbest = 0; } if (lbest == best) nbest += lnbest; } }
        printf("partitions of level 4 with at most two blocks: %lld; largest h = 112 * %d = %d on %lld partitions; with h > %lld: %lld partitions; sum of the numbers of their best hyperplanes: %lld\n", total, best, 112 * best, nbest, floorv, nabove, wabove);
        return 0; }
    if (mode == "orbits4") {
        if (argc < 3) return 2; gen_G4(); std::vector<std::array<int, 30>> parts; { std::ifstream in(argv[2]); if (!in) die("cannot open"); std::string l; while (std::getline(in, l)) { if (l.empty()) continue; if (l.size() < 30) die("short line"); std::array<int, 30> c; for (int i = 0; i < 30; i++) { char ch = l[i]; if (!((ch >= '0' && ch <= '9') || (ch >= 'a' && ch <= 'z'))) die("bad character"); c[i] = ch <= '9' ? ch - '0' : ch - 'a' + 10; } parts.push_back(c); } if (in.bad()) die("read error"); }
        if (parts.empty()) die("no partitions in the file");
        std::vector<std::array<uint8_t, 30>> can(parts.size()); std::vector<int> stab(parts.size());
        #pragma omp parallel for schedule(dynamic, 4)
        for (size_t p = 0; p < parts.size(); p++) { std::array<uint8_t, 30> best; best.fill(255); int st = 0;
            for (size_t g = 0; g < G4inv.size(); g++) { int ren[36]; for (int i = 0; i < 36; i++) ren[i] = -1; int nb = 0; std::array<uint8_t, 30> im; int cmp = 0;      // cmp: -1 smaller than best, 1 larger
                for (int m = 0; m < 30; m++) { int b = parts[p][G4inv[g][m]]; if (ren[b] < 0) ren[b] = nb++; im[m] = (uint8_t)ren[b]; if (cmp == 0) { if (im[m] < best[m]) cmp = -1; else if (im[m] > best[m]) { cmp = 1; break; } } }
                if (cmp == -1) { best = im; st = 1; } else if (cmp == 0) st++; }
            can[p] = best; stab[p] = st; }
        std::map<std::array<uint8_t, 30>, std::pair<int, int>> orb; for (size_t p = 0; p < parts.size(); p++) { auto &o = orb[can[p]]; o.first++; o.second = stab[p]; }
        ll tot = 0, wm = 0; printf("partitions read: %zu; orbits under G_4: %zu\n", parts.size(), orb.size());
        for (auto &kv : orb) { if (645120 % kv.second.second) die("stabiliser"); ll sz = 645120 / kv.second.second; tot += sz; int c[30]; for (int i = 0; i < 30; i++) c[i] = kv.first[i]; int K = 0; for (int i = 0; i < 30; i++) K = std::max(K, c[i] + 1);
            ll bn = 0; int m = 0; for (int n = 1; n < 16; n++) { ll v = evalNn(c, n); if (v > bn) { bn = v; m = 0; } if (v == bn) m++; } wm += sz * m; bool pf = true; for (int a = 0; a < 15; a++) if (c[2 * a] == c[2 * a + 1]) pf = false;
            printf("  "); for (int i = 0; i < 30; i++) putchar("0123456789abcdefghijklmnopqrstuvwxyz"[c[i]]); printf("  blocks %d  N30 %lld  stabiliser %d  orbit size %lld  lines of the file in it %d  best hyperplanes %d (N = %lld)  pair-free %d\n", K, evalN30(c, K), kv.second.second, sz, kv.second.first, m, bn, (int)pf); }
        printf("sum of the orbit sizes: %lld; sum over these partitions of the number of best hyperplanes: %lld\n", tot, wm);
        return 0; }
    fprintf(stderr, "unknown mode\n"); return 2;
}
