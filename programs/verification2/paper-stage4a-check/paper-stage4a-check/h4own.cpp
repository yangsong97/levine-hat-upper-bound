// h4own.cpp -- Verifier 2, 19 November 2026.  My own implementation of the search A_4(L) of Definition "The search A_4(L)" of Appendix B
// of the paper (stage 4a), written from that definition alone; no program of another agent was read before this file was written
// (the logs and the root file of literature/baseline-code-logs.zip were read as data).  Integers only; no floating point anywhere.
//
//   usage: h4own TABLE L ROOTS THREADS OUTPREFIX
//     TABLE    my table of level 3 (d3own.bin: one uint32 N(Q) = 2^14 * 14 * H_3(Q) per partition of the 14 labels, block strings in
//              lexicographic order)
//     L        the integer L >= 0 of the definition
//     ROOTS    "own": one representative (the lexicographically smallest block string) of every G_3-orbit of the partitions R with
//              15 (82944 - N(R)) < 256 L, computed here;  or a file with lines "N size g0 ... g13" (the format of the literature
//              agent's file of orbit representatives): the lines with 15 (82944 - N) < 256 L are taken as the roots, after the check
//              that they contain exactly one representative of each of MY orbits and that N and size are mine.
//   Labels: (a,b), a = 1..15, b = 0,1, index 2(a-1)+b; label (a,b) covers the point x of F_2^4 iff a.x + b = 1.
//   Hyperplanes T_n = {a != 0 : a.n = 0}, n = 1..15; root hyperplane T_8 = {1..7}; root labels 0..13, outside labels 14..29.
//   Rules, for every node (the root node or a child):  (i) some T_n, n != 8, has all its labels placed and N_n > N(R);
//   (ii) N(R) + sum_{n != 8} min(B_n, N(R)) <= 256 (4860 - L), B_n = prefix maximum of the level-3 node of T_n.
//   A complete partition that is not discarded is a leaf; its Nt = 2^30 * 30 * H_4 is computed from the definition.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef unsigned long long ull; typedef uint32_t u32; typedef uint8_t u8;
static void die(const char* s) { fprintf(stderr, "FATAL: %s\n", s); exit(3); }
static inline int par(unsigned v) { return __builtin_parity(v); }

// ---------- level 3: table, prefix maxima, ranks ----------
static const u32 NMAX = 82944;
static ull BELL[16]; static u32* PM[15]; static u32* CS[14]; static ull cntj[16];
static long long L256;                                   // 256 L
static inline bool rootCond(u32 N) { return 15LL * ((long long)NMAX - (long long)N) < L256; }
typedef array<u8, 14> Str;
static vector<Str> cand; static Str gcur;                // the partitions that satisfy the root condition, in lexicographic order
static u32 build(int j, int k) {
    u32 r = (u32)cntj[j]++;
    if (j == 14) { u32 v = PM[14][r]; if (rootCond(v)) cand.push_back(gcur); return v; }
    CS[j][r] = (u32)cntj[j + 1]; u32 m = 0;
    for (int c = 0; c <= k; c++) { gcur[j] = (u8)c; u32 v = build(j + 1, c == k ? k + 1 : k); if (v > m) m = v; }
    PM[j][r] = m; return m; }
static inline u32 rankOf(const u8* g) { u32 r = 0; for (int j = 0; j < 14; j++) r = CS[j][r] + g[j]; return r; }   // g a block string
static inline void renum(const u8* h, u8* g) { signed char mp[32]; memset(mp, -1, sizeof mp); int k = 0; for (int i = 0; i < 14; i++) { if (mp[h[i]] < 0) mp[h[i]] = (signed char)k++; g[i] = (u8)mp[h[i]]; } }
static vector<array<u8, 14>> G3;                          // the 2,688 label permutations of G_3: (a,b) -> (La, b + u.a + s)
static void makeG3() {
    for (int c1 = 1; c1 < 8; c1++) for (int c2 = 1; c2 < 8; c2++) for (int c4 = 1; c4 < 8; c4++) {
        int im[8]; bool ok = true; unsigned seen = 0;
        for (int a = 0; a < 8; a++) { im[a] = ((a & 1) ? c1 : 0) ^ ((a & 2) ? c2 : 0) ^ ((a & 4) ? c4 : 0); if (seen >> im[a] & 1) ok = false; seen |= 1u << im[a]; }
        if (!ok) continue;
        for (int u = 0; u < 8; u++) for (int s = 0; s < 2; s++) { array<u8, 14> p;
            for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) p[2 * (a - 1) + b] = (u8)(2 * (im[a] - 1) + (b ^ par(u & a) ^ s));
            G3.push_back(p); } }
    set<array<u8, 14>> S(G3.begin(), G3.end()); if (G3.size() != 2688 || S.size() != 2688) die("order of G_3");
    for (auto& p : G3) { unsigned seen = 0; for (int i = 0; i < 14; i++) seen |= 1u << p[i]; if (seen != (1u << 14) - 1) die("not a permutation"); } }

// ---------- level 4: geometry ----------
static u8 COV4[30][16];                                   // label i covers point x
static int HYP[14];                                       // the 14 hyperplanes n != 8
static int HL[16][7];                                     // for the outside label 14 + t: the 7 indices h with direction in T_{HYP[h]}
static int JB[17][14];                                    // number of labels of T_{HYP[h]} placed before the outside step t
static int W3[14][3];                                     // the three smallest directions of T_{HYP[h]} (all below 8)
static void makeGeom() {
    for (int i = 0; i < 30; i++) { int a = i / 2 + 1, b = i & 1; for (int x = 0; x < 16; x++) COV4[i][x] = (u8)(par(a & x) ^ b); }
    int nh = 0; for (int n = 1; n < 16; n++) if (n != 8) HYP[nh++] = n;
    for (int h = 0; h < 14; h++) { int n = HYP[h]; vector<int> w; for (int a = 1; a < 16; a++) if (par(a & n) == 0) w.push_back(a);
        if (w.size() != 7 || !(w[2] < 8 && w[3] >= 8)) die("hyperplane");
        for (int i = 0; i < 7; i++) for (int j = 0; j < 7; j++) { int s = w[i] ^ w[j]; if (i != j && par(s & n)) die("not a subspace"); }
        // sorted-subspace property used by the standard transport: w_i + w_j = w_{i xor j} (indices from 1; w_0 = 0)
        for (int i = 1; i <= 7; i++) for (int j = 1; j <= 7; j++) if (i != j && (w[i - 1] ^ w[j - 1]) != w[(i ^ j) - 1]) die("sorted-subspace lemma fails");
        for (int i = 0; i < 3; i++) W3[h][i] = w[i];
        JB[0][h] = 6; }
    for (int t = 0; t < 16; t++) { int a = (14 + t) / 2 + 1, b = (14 + t) & 1, q = 0;
        for (int h = 0; h < 14; h++) { int n = HYP[h]; JB[t + 1][h] = JB[t][h];
            if (par(a & n) == 0) { if (q >= 7) die("more than 7 hyperplanes");
                HL[t][q++] = h; int idx = 0; for (int c = 1; c < a; c++) if (par(c & n) == 0) idx++;      // a = w_{idx+1}: level-3 label index 2 idx + b
                if (2 * idx + b != JB[t][h]) die("order of the labels of a hyperplane"); JB[t + 1][h]++; } }
        if (q != 7) die("a direction lies in 7 hyperplanes"); }
    for (int h = 0; h < 14; h++) if (JB[16][h] != 14) die("14 labels per hyperplane"); }

// ---------- the search ----------
struct St { u32 rank[14], B[14]; int k[14]; signed char mp[14][32]; u8 cnt[32][16]; u8 blk[30]; int K; long long S; u32 NR; };
struct Undo { u32 nr[7], nb[7], orank[7], oB[7]; bool isnew[7]; long long oS; bool newblk; };
static long long THR;                                     // 256 (4860 - L)
struct Leaf { ull Nt; u8 blk[30]; int K; long long sumN; };
struct Cnt { ull tried = 0, d1 = 0, d2 = 0, leaves = 0, avgViol = 0, directChecked = 0, directBad = 0, maxK = 0; map<ull, ull> hist; vector<Leaf> best; ull bestNt = 0; ull byDepthKept[17] = {0}; };
static void initRoot(St& s, const u8* g) {
    memset(&s, 0, sizeof s); memset(s.mp, -1, sizeof s.mp); int K = 0;
    for (int i = 0; i < 14; i++) { s.blk[i] = g[i]; if (g[i] + 1 > K) K = g[i] + 1; for (int x = 0; x < 16; x++) s.cnt[g[i]][x] += COV4[i][x]; }
    s.K = K; s.NR = PM[14][rankOf(g)]; s.S = 0;
    for (int h = 0; h < 14; h++) { u32 r = 0; int k = 0;
        for (int j = 0; j < 6; j++) { int a = W3[h][j / 2], b = j & 1; int c = g[2 * (a - 1) + b]; int d = s.mp[h][c]; if (d < 0) { d = k; s.mp[h][c] = (signed char)k; k++; } r = CS[j][r] + d; }
        s.rank[h] = r; s.k[h] = k; s.B[h] = PM[6][r]; s.S += min(s.B[h], s.NR); } }
static inline int tryPlace(St& s, int t, int c, Undo& u) {     // 0 kept (state changed), 1 discarded by (i), 2 discarded by (ii)
    const int* H = HL[t]; long long S = s.S; bool d1 = false;
    for (int q = 0; q < 7; q++) { int h = H[q], j = JB[t][h]; int d = s.mp[h][c]; u.isnew[q] = d < 0; if (d < 0) d = s.k[h];
        u32 nr = CS[j][s.rank[h]] + d, nb = PM[j + 1][nr]; u.nr[q] = nr; u.nb[q] = nb;
        if (j + 1 == 14 && nb > s.NR) d1 = true;
        S += (long long)min(nb, s.NR) - (long long)min(s.B[h], s.NR); }
    if (d1) return 1;
    if ((long long)s.NR + S <= THR) return 2;
    for (int q = 0; q < 7; q++) { int h = H[q]; u.orank[q] = s.rank[h]; u.oB[q] = s.B[h]; s.rank[h] = u.nr[q]; s.B[h] = u.nb[q]; if (u.isnew[q]) { s.mp[h][c] = (signed char)s.k[h]; s.k[h]++; } }
    u.oS = s.S; s.S = S; int l = 14 + t; for (int x = 0; x < 16; x++) s.cnt[c][x] += COV4[l][x]; s.blk[l] = (u8)c;
    u.newblk = (c == s.K); if (u.newblk) s.K++;
    return 0; }
static inline void undo(St& s, int t, int c, const Undo& u) {
    const int* H = HL[t]; int l = 14 + t;
    for (int q = 0; q < 7; q++) { int h = H[q]; s.rank[h] = u.orank[q]; s.B[h] = u.oB[q]; if (u.isnew[q]) { s.k[h]--; s.mp[h][c] = -1; } }
    s.S = u.oS; for (int x = 0; x < 16; x++) s.cnt[c][x] -= COV4[l][x]; if (u.newblk) s.K--; }
static ull directN(const u8* blk, int n) {                // N of the restriction to T_n from the definition, as maxima over the 16 points of level 4
    signed char mp[32]; memset(mp, -1, sizeof mp); int k = 0; int cn[14][16]; memset(cn, 0, sizeof cn);
    for (int i = 0; i < 30; i++) { int a = i / 2 + 1; if (par(a & n)) continue; int c = blk[i]; if (mp[c] < 0) mp[c] = (signed char)k++; for (int x = 0; x < 16; x++) cn[mp[c]][x] += COV4[i][x]; }
    int cur[16]; memset(cur, 0, sizeof cur); ull tot = 0; unsigned gray = 0;
    for (unsigned m = 1; m < (1u << k); m++) { int b = __builtin_ctz(m); gray ^= 1u << b;
        if (gray >> b & 1) for (int x = 0; x < 16; x++) cur[x] += cn[b][x]; else for (int x = 0; x < 16; x++) cur[x] -= cn[b][x];
        int mx = cur[0]; for (int x = 1; x < 16; x++) if (cur[x] > mx) mx = cur[x]; tot += mx; }
    return tot << (14 - k); }
static const ull NT4788 = 11475615744ULL;                 // 4788 * 2^30 / 448
static void leaf(St& s, Cnt& q) {
    q.leaves++; int K = s.K; if (K > 30) die("blocks"); if ((ull)K > q.maxK) q.maxK = K;
    u8 cur[16]; memset(cur, 0, sizeof cur); ull tot = 0; u32 gray = 0;
    for (u32 m = 1; m < (1u << K); m++) { int b = __builtin_ctz(m); gray ^= 1u << b;
        if (gray >> b & 1) for (int x = 0; x < 16; x++) cur[x] = (u8)(cur[x] + s.cnt[b][x]); else for (int x = 0; x < 16; x++) cur[x] = (u8)(cur[x] - s.cnt[b][x]);
        u8 mx = cur[0]; for (int x = 1; x < 16; x++) if (cur[x] > mx) mx = cur[x]; tot += mx; }
    ull Nt = tot << (30 - K);
    long long sumN = s.NR; for (int h = 0; h < 14; h++) sumN += s.B[h];
    if (7 * Nt > ((ull)sumN << 16)) q.avgViol++;         // h <= (1/256) sum_n N_n  <=>  448 Nt / 2^30 <= sumN / 256  <=>  7 Nt <= 2^16 sumN
    q.hist[Nt]++;
    if (Nt > q.bestNt) { q.bestNt = Nt; q.best.clear(); }
    if (Nt == q.bestNt) { Leaf lf; lf.Nt = Nt; memcpy(lf.blk, s.blk, 30); lf.K = K; lf.sumN = sumN; q.best.push_back(lf); }
    if ((q.leaves & 1023) == 0 || Nt >= NT4788) { q.directChecked++; bool bad = directN(s.blk, 8) != s.NR; for (int h = 0; h < 14; h++) if (directN(s.blk, HYP[h]) != s.B[h]) bad = true; if (bad) q.directBad++; } }
static void dfs(St& s, int t, Cnt& q) {
    if (t == 16) { leaf(s, q); return; }
    int K = s.K; Undo u;
    for (int c = 0; c <= K; c++) { q.tried++; int r = tryPlace(s, t, c, u); if (r == 1) { q.d1++; continue; } if (r == 2) { q.d2++; continue; } q.byDepthKept[t + 1]++; dfs(s, t + 1, q); undo(s, t, c, u); } }
struct Task { int root; int ch[3]; };
static const int TD = 3;
static void dfsTop(St& s, int t, Cnt& q, vector<Task>& tasks, Task& cur) {
    if (t == TD) { tasks.push_back(cur); return; }
    int K = s.K; Undo u;
    for (int c = 0; c <= K; c++) { q.tried++; int r = tryPlace(s, t, c, u); if (r == 1) { q.d1++; continue; } if (r == 2) { q.d2++; continue; } q.byDepthKept[t + 1]++; cur.ch[t] = c; dfsTop(s, t + 1, q, tasks, cur); undo(s, t, c, u); } }

int main(int argc, char** argv) {
    if (argc != 6) { fprintf(stderr, "usage: h4own TABLE L ROOTS THREADS OUTPREFIX\n"); return 2; }
    char* e; long Lv = strtol(argv[2], &e, 10); if (*e || e == argv[2] || Lv < 0 || Lv > 4860) { fprintf(stderr, "bad L\n"); return 2; }
    long nth = strtol(argv[4], &e, 10); if (*e || e == argv[4] || nth < 1 || nth > 256) { fprintf(stderr, "bad number of threads\n"); return 2; }
    L256 = 256LL * Lv; THR = 256LL * (4860 - Lv); string outp = argv[5];
    BELL[0] = 1; { ull S2[16][16]; memset(S2, 0, sizeof S2); S2[0][0] = 1; for (int n = 1; n < 16; n++) for (int k = 1; k <= n; k++) S2[n][k] = S2[n - 1][k - 1] + (ull)k * S2[n - 1][k]; for (int n = 1; n < 16; n++) { BELL[n] = 0; for (int k = 1; k <= n; k++) BELL[n] += S2[n][k]; } }
    if (BELL[14] != 190899322ULL) die("Bell(14)");
    for (int j = 0; j <= 14; j++) { PM[j] = (u32*)malloc(4 * BELL[j]); if (!PM[j]) die("memory"); } for (int j = 0; j < 14; j++) { CS[j] = (u32*)malloc(4 * BELL[j]); if (!CS[j]) die("memory"); }
    { FILE* f = fopen(argv[1], "rb"); if (!f) { fprintf(stderr, "cannot open the table\n"); return 2; }
      size_t got = fread(PM[14], 4, BELL[14], f); int extra = fgetc(f); fclose(f); if (got != BELL[14] || extra != EOF) { fprintf(stderr, "the table has not exactly Bell(14) entries\n"); return 2; } }
    build(0, 0); for (int j = 0; j <= 14; j++) if (cntj[j] != BELL[j]) die("number of prefixes");
    // counts on the table (Computation "The table of level 3", (b) and (c))
    { map<u32, ull> hist; for (ull i = 0; i < BELL[14]; i++) hist[PM[14][i]]++;
      ull ge81920 = 0, ge80576 = 0; u32 below81920 = 0, below80576 = 0; for (auto& kv : hist) { if (kv.first >= 81920) ge81920 += kv.second; else below81920 = max(below81920, kv.first); if (kv.first >= 80576) ge80576 += kv.second; else below80576 = max(below80576, kv.first); }
      printf("TABLE: %llu entries; %zu different values; largest %u on %llu partitions; smallest %u; prefix maximum of the empty node %u\n", BELL[14], hist.size(), hist.rbegin()->first, hist.rbegin()->second, hist.begin()->first, PM[0][0]);
      printf("TABLE: N >= 81920: %llu partitions, largest entry below 81920: %u;  N >= 80576: %llu partitions, largest entry below 80576: %u\n", ge81920, below81920, ge80576, below80576);
      printf("TABLE: the levels from the top:"); int q = 0; for (auto it = hist.rbegin(); it != hist.rend() && q < 9; ++it, ++q) printf(" %u:%llu", it->first, it->second); printf("\n");
      if (hist.rbegin()->first != NMAX || PM[0][0] != NMAX) die("the largest entry is not 82944"); }
    makeG3(); makeGeom();
    // orbits of the partitions with the root condition: the first partition of an orbit in lexicographic order is its representative
    printf("L = %ld: root condition 15 (82944 - N) < %lld; discard when N(R) + sum <= %lld = 256 * %ld\n", Lv, L256, THR, 4860 - Lv);
    vector<Str> reps; vector<u32> repN; vector<int> repSize; ull inOrbits = 0, invViol = 0;
    { unordered_set<u32> seen; seen.reserve(cand.size() * 2 + 16); u32 lowest = NMAX;
      for (auto& g : cand) { u32 r = rankOf(g.data()); if (seen.count(r)) continue; u32 N = PM[14][r]; lowest = min(lowest, N); set<u32> orb;
          for (auto& p : G3) { u8 h[14], gg[14]; for (int i = 0; i < 14; i++) h[p[i]] = g[i]; renum(h, gg); u32 r2 = rankOf(gg); if (PM[14][r2] != N) invViol++; orb.insert(r2); }
          if (*orb.begin() != r) die("representative is not the first of its orbit"); if (2688 % orb.size()) die("orbit size");
          for (u32 x : orb) { if (seen.count(x)) die("orbits overlap"); seen.insert(x); }
          reps.push_back(g); repN.push_back(N); repSize.push_back((int)orb.size()); inOrbits += orb.size(); }
      printf("ROOTS (own): partitions with the root condition: %zu; orbits under G_3: %zu; partitions in these orbits: %llu; images with another N: %llu; lowest N of a root: %u\n", cand.size(), reps.size(), inOrbits, invViol, cand.empty() ? 0 : lowest);
      if (inOrbits != cand.size() || invViol) die("orbits do not partition the candidates");
      for (auto& g : cand) if (!seen.count(rankOf(g.data()))) die("a candidate outside the orbits"); }
    { FILE* f = fopen((outp + ".roots").c_str(), "w"); if (!f) die("cannot write"); for (size_t i = 0; i < reps.size(); i++) { fprintf(f, "%u %d", repN[i], repSize[i]); for (int j = 0; j < 14; j++) fprintf(f, " %d", reps[i][j]); fprintf(f, "\n"); } if (fclose(f)) die("close"); }
    vector<Str> roots;
    if (string(argv[3]) == "own") roots = reps;
    else { FILE* f = fopen(argv[3], "r"); if (!f) { fprintf(stderr, "cannot open the root file\n"); return 2; }
        map<u32, int> repIdx; for (size_t i = 0; i < reps.size(); i++) repIdx[rankOf(reps[i].data())] = (int)i; vector<int> hit(reps.size(), 0);
        char line[512]; ull nl = 0, taken = 0, same = 0;
        while (fgets(line, sizeof line, f)) { nl++; if (!strchr(line, '\n')) { fprintf(stderr, "root file: line %llu is not complete\n", nl); return 2; }
            long v[16]; char* p = line; int n = 0; while (n < 16) { char* q; long x = strtol(p, &q, 10); if (q == p) break; v[n++] = x; p = q; } while (*p == ' ' || *p == '\n' || *p == '\r') p++;
            if (n != 16 || *p) { fprintf(stderr, "root file: line %llu is not 16 numbers\n", nl); return 2; }
            Str g; int k = 0; for (int j = 0; j < 14; j++) { if (v[2 + j] < 0 || v[2 + j] > k) { fprintf(stderr, "root file: line %llu is not a block string\n", nl); return 2; } if (v[2 + j] == k) k++; g[j] = (u8)v[2 + j]; }
            u32 r = rankOf(g.data()); if ((long)PM[14][r] != v[0]) { fprintf(stderr, "root file: line %llu: N is not mine\n", nl); return 2; }
            if (!rootCond(PM[14][r])) continue;
            u32 mn = r; for (auto& pp : G3) { u8 h[14], gg[14]; for (int i = 0; i < 14; i++) h[pp[i]] = g[i]; renum(h, gg); mn = min(mn, rankOf(gg)); }
            auto it = repIdx.find(mn); if (it == repIdx.end()) die("root file: an orbit that is not mine"); hit[it->second]++; if (v[1] != repSize[it->second]) { fprintf(stderr, "root file: line %llu: orbit size is not mine\n", nl); return 2; }
            if (mn == r) same++; roots.push_back(g); taken++; }
        fclose(f); ull once = 0; for (int x : hit) once += x == 1;
        printf("ROOTS (file %s): %llu lines, %llu with the root condition; of MY %zu orbits exactly one line each: %llu; lines that are the block string of my representative: %llu\n", argv[3], nl, taken, reps.size(), once, same);
        if (once != reps.size() || taken != reps.size()) { fprintf(stderr, "the root file does not hold exactly one representative of every orbit\n"); return 1; } }
    // the search
    Cnt top; vector<Task> tasks; ull rootsDiscarded = 0;
    for (size_t i = 0; i < roots.size(); i++) { St s; initRoot(s, roots[i].data()); if ((long long)s.NR + s.S <= THR) { rootsDiscarded++; continue; } top.byDepthKept[0]++; Task cur; cur.root = (int)i; cur.ch[0] = cur.ch[1] = cur.ch[2] = 0; dfsTop(s, 0, top, tasks, cur); }
    printf("SEARCH: roots %zu, root nodes discarded by (ii): %llu; tasks (nodes kept after %d outside labels): %zu; threads %ld\n", roots.size(), rootsDiscarded, TD, tasks.size(), nth); fflush(stdout);
    omp_set_num_threads((int)nth); vector<Cnt> per(nth); ull done = 0;
    #pragma omp parallel for schedule(dynamic, 1)
    for (size_t i = 0; i < tasks.size(); i++) { Cnt& q = per[omp_get_thread_num()]; St s; initRoot(s, roots[tasks[i].root].data()); Undo u;
        for (int t = 0; t < TD; t++) if (tryPlace(s, t, tasks[i].ch[t], u) != 0) die("replay");
        dfs(s, TD, q);
        #pragma omp atomic
        done++; }
    if (done != tasks.size()) die("tasks not all done");
    Cnt all = top; for (auto& q : per) { all.tried += q.tried; all.d1 += q.d1; all.d2 += q.d2; all.leaves += q.leaves; all.avgViol += q.avgViol; all.directChecked += q.directChecked; all.directBad += q.directBad; all.maxK = max(all.maxK, q.maxK);
        for (int t = 0; t <= 16; t++) all.byDepthKept[t] += q.byDepthKept[t]; for (auto& kv : q.hist) all.hist[kv.first] += kv.second;
        if (q.bestNt > all.bestNt) { all.bestNt = q.bestNt; all.best.clear(); } if (q.bestNt == all.bestNt) all.best.insert(all.best.end(), q.best.begin(), q.best.end()); }
    if (all.tried != all.d1 + all.d2 + (all.leaves + 0) + 0 && false) die("never");
    ull kept = 0; for (int t = 1; t <= 16; t++) kept += all.byDepthKept[t];
    if (all.tried != all.d1 + all.d2 + kept || all.byDepthKept[16] != all.leaves) die("counts do not add up");
    printf("SEARCH: children generated (placements tried) %llu = discarded by (i) %llu + discarded by (ii) %llu + kept %llu\n", all.tried, all.d1, all.d2, kept);
    printf("SEARCH: nodes kept by number of outside labels placed:"); for (int t = 0; t <= 16; t++) printf(" %d:%llu", t, all.byDepthKept[t]); printf("\n");
    printf("SEARCH: leaves (complete partitions not discarded) %llu; largest number of blocks at a leaf %llu; different values Nt among the leaves %zu\n", all.leaves, all.maxK, all.hist.size());
    printf("SEARCH: leaves with 7 Nt > 2^16 sum_n N_n (violations of the hyperplane average): %llu; leaves whose 15 N_n were recomputed from the definition on the 16 points: %llu, different from the table values: %llu\n", all.avgViol, all.directChecked, all.directBad);
    { FILE* f = fopen((outp + ".values").c_str(), "w"); if (!f) die("cannot write"); for (auto it = all.hist.rbegin(); it != all.hist.rend(); ++it) fprintf(f, "%llu %llu\n", it->first, it->second); if (fclose(f)) die("close"); }
    { sort(all.best.begin(), all.best.end(), [](const Leaf& a, const Leaf& b) { return memcmp(a.blk, b.blk, 30) < 0; });
      FILE* f = fopen((outp + ".best").c_str(), "w"); if (!f) die("cannot write"); for (auto& lf : all.best) { fprintf(f, "%llu %d %lld", lf.Nt, lf.K, lf.sumN); for (int i = 0; i < 30; i++) fprintf(f, " %d", lf.blk[i]); fprintf(f, "\n"); } if (fclose(f)) die("close"); }
    if (all.avgViol || all.directBad) { printf("RESULT: SELF-CHECK FAILED\n"); return 1; }
    if (all.leaves == 0) { printf("RESULT: the search ended with no leaf: every partition of level 4 has h <= 4860 - L = %ld\n", 4860 - Lv); return 0; }
    // best leaf against 4860 - L, in integers: h(leaf) = 448 Nt / 2^30 = 7 Nt / 2^24
    ull lhs = 7 * all.bestNt, rhs = (ull)(4860 - Lv) << 24; ull num = 7 * all.bestNt, g = __gcd(num, (ull)1 << 24);
    printf("SEARCH: largest Nt among the leaves %llu, on %zu leaves; its value h = 7 Nt / 2^24 = %llu/%llu; compared with 4860 - L = %ld: %s\n", all.bestNt, all.best.size(), num / g, ((ull)1 << 24) / g, 4860 - Lv, lhs < rhs ? "smaller" : (lhs == rhs ? "equal" : "LARGER"));
    if (lhs <= rhs) printf("RESULT: the search ended; by the proposition every partition of level 4 has h <= max(4860 - L, best leaf) = %ld\n", 4860 - Lv);
    else printf("RESULT: the search ended; by the proposition every partition of level 4 has h <= the value of the best leaf = %llu/%llu\n", num / g, ((ull)1 << 24) / g);
    return 0; }
