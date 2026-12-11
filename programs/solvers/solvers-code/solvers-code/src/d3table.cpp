// d3table.cpp : exhaustive exact scoring of all Bell(14)=190,899,322 partitions of the
// 14 labels of the d=3 affine hint instance (8 rows x 14 columns).
//
// Label index i = 2*(a-1)+b for a in 1..7, b in {0,1}; label (a,b) covers point x in F_2^3
// iff parity(a&x) xor b == 1.  A partition is a restricted-growth string (RGS) s[0..13].
// Score: N(P) = 2^(14-m) * sum over all 2^m subsets K of blocks of max_x #{labels in kept
// blocks covering x}  (so N = 2^14 * E max).  Stored value: val = N - 57344 = 4096 * Phi,
// where Phi = 4*(E max - 14/4).  H_3(P) = E max / 14 = 1/4 + Phi/56.
//
// Output (directory argv[1]):
//   d3_leaf.u16        val for every complete RGS, in lexicographic (DFS) order
//   d3_pmax_<i>.u16    for every RGS prefix of length i (lex order): max val over completions
//   d3_fc_<i>.u32      for every prefix of length i: index (at length i+1) of its first child
//   d3_top.bin         records (14 bytes RGS, u16 val) of all partitions with val >= argv[2]
//   d3_hist.txt        full histogram val -> count
#include <bits/stdc++.h>
#include <immintrin.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef uint16_t u16; typedef uint8_t u8;

static const int NL = 14, SD = 7;
static u64 cov[NL];
static u64 gcnt[NL + 2][NL + 2]; // gcnt[r][m] = #completions by r more labels given m blocks
static vector<u16> leafv; static vector<u16> pmax[NL]; static vector<u32> fc[NL];
static u64 bell[NL + 1];
static u16 TOPTHR = 23808;

static inline int maxbyte(u64 v) {
    __m128i x = _mm_cvtsi64_si128((long long)v);
    x = _mm_max_epu8(x, _mm_srli_si128(x, 4));
    x = _mm_max_epu8(x, _mm_srli_si128(x, 2));
    x = _mm_max_epu8(x, _mm_srli_si128(x, 1));
    return _mm_cvtsi128_si32(x) & 0xff;
}

struct Task { u8 s[SD]; int m; u64 idx; u64 start[NL + 1]; };
struct TopRec { u8 s[NL]; u16 val; };

struct Worker {
    vector<u64> A[NL + 1];
    u64 cl[NL + 1];
    u8 s[NL];
    vector<TopRec> top;
    vector<u64> hist; // val -> count
    vector<int> mx0, mx1;
    Worker() { for (int i = 0; i <= NL; i++) A[i].resize((size_t)1 << min(i, NL)); hist.assign(65536, 0); mx0.resize(1 << 13); mx1.resize(1 << 13); }

    // node at depth i (i labels placed), m blocks, index idx among depth-i nodes; returns max val
    u16 rec(int i, int m, u64 idx) {
        const u64 *a = A[i].data();
        if (i == NL - 1) {
            u64 base = cl[NL]; cl[NL] += m + 1; fc[i][idx] = (u32)base;
            u64 mask = cov[i]; int n = 1 << m; long s0 = 0, s1 = 0;
            for (int t = 0; t < n; t++) { int p = maxbyte(a[t]); int q = maxbyte(a[t] + mask); mx0[t] = p; mx1[t] = q; s0 += p; s1 += q; }
            u16 best = 0;
            for (int j = 0; j <= m; j++) {
                long S; int mm;
                if (j == m) { S = s0 + s1; mm = m + 1; }
                else { S = 0; for (int t = 0; t < n; t++) S += ((t >> j) & 1) ? mx1[t] : mx0[t]; mm = m; }
                long N = S << (NL - mm);
                u16 val = (u16)(N - 57344);
                leafv[base + j] = val; hist[val]++;
                if (val >= TOPTHR) { TopRec r; memcpy(r.s, s, NL - 1); r.s[NL - 1] = (u8)j; r.val = val; top.push_back(r); }
                if (val > best) best = val;
            }
            pmax[i][idx] = best; return best;
        }
        u64 base = cl[i + 1]; cl[i + 1] += m + 1; fc[i][idx] = (u32)base;
        u64 mask = cov[i]; int n = 1 << m; u64 *b = A[i + 1].data();
        u16 best = 0;
        for (int j = 0; j <= m; j++) {
            if (j == m) { for (int t = 0; t < n; t++) { b[t] = a[t]; b[t + n] = a[t] + mask; } }
            else { for (int t = 0; t < n; t++) b[t] = a[t] + (((t >> j) & 1) ? mask : 0); }
            s[i] = (u8)j;
            u16 v = rec(i + 1, j == m ? m + 1 : m, base + j);
            if (v > best) best = v;
        }
        pmax[i][idx] = best; return best;
    }
};

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: d3table outdir [topthr_val]\n"); return 1; }
    string dir = argv[1]; if (argc > 2) TOPTHR = (u16)atoi(argv[2]);
    for (int a = 1; a <= 7; a++) for (int b = 0; b < 2; b++) {
        u64 m = 0; for (int x = 0; x < 8; x++) if ((__builtin_parity(a & x) ^ b) == 1) m |= (u64)1 << (8 * x);
        cov[2 * (a - 1) + b] = m;
    }
    for (int m = 0; m <= NL + 1; m++) gcnt[0][m] = 1;
    for (int r = 1; r <= NL; r++) for (int m = 0; m + r <= NL + 1; m++) gcnt[r][m] = (u64)m * gcnt[r - 1][m] + gcnt[r - 1][m + 1];
    for (int i = 0; i <= NL; i++) bell[i] = gcnt[i][0];
    fprintf(stderr, "Bell(14)=%llu\n", (unsigned long long)bell[NL]);
    leafv.resize(bell[NL]);
    for (int i = 0; i < NL; i++) { pmax[i].resize(bell[i]); fc[i].resize(bell[i]); }

    // enumerate nodes of depth <= SD sequentially
    vector<Task> tasks; u64 counter[NL + 1]; memset(counter, 0, sizeof counter);
    {
        u8 s[SD]; 
        function<void(int, int, u64)> go = [&](int i, int m, u64 idx) {
            if (i == SD) {
                Task t; memcpy(t.s, s, SD); t.m = m; t.idx = idx;
                for (int j = SD + 1; j <= NL; j++) { t.start[j] = counter[j]; counter[j] += gcnt[j - SD][m]; }
                tasks.push_back(t); return;
            }
            u64 base = counter[i + 1]; counter[i + 1] += m + 1; fc[i][idx] = (u32)base;
            for (int j = 0; j <= m; j++) { s[i] = (u8)j; go(i + 1, j == m ? m + 1 : m, base + j); }
        };
        counter[0] = 1; go(0, 0, 0);
    }
    for (int j = 0; j <= NL; j++) if (counter[j] != bell[j]) { fprintf(stderr, "count mismatch depth %d\n", j); return 2; }
    fprintf(stderr, "%zu tasks\n", tasks.size());

    int nt = omp_get_max_threads(); vector<Worker> W(nt);
    double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1)
    for (size_t ti = 0; ti < tasks.size(); ti++) {
        Worker &w = W[omp_get_thread_num()]; const Task &t = tasks[ti];
        // rebuild arrays along the prefix
        w.A[0][0] = 0; int m = 0;
        for (int i = 0; i < SD; i++) {
            int j = t.s[i]; int n = 1 << m; const u64 *a = w.A[i].data(); u64 *b = w.A[i + 1].data(); u64 mask = cov[i];
            if (j == m) { for (int q = 0; q < n; q++) { b[q] = a[q]; b[q + n] = a[q] + mask; } m++; }
            else { for (int q = 0; q < n; q++) b[q] = a[q] + (((q >> j) & 1) ? mask : 0); }
            w.s[i] = (u8)j;
        }
        for (int j = SD + 1; j <= NL; j++) w.cl[j] = t.start[j];
        w.rec(SD, t.m, t.idx);
    }
    fprintf(stderr, "scored in %.1f s\n", omp_get_wtime() - t0);
    // prefix maxima for depths < SD
    for (int i = SD - 1; i >= 0; i--) {
        // children of node idx at depth i: fc[i][idx] .. next node's fc - 1 (or end)
        for (u64 idx = 0; idx < bell[i]; idx++) {
            u64 lo = fc[i][idx], hi = (idx + 1 < bell[i]) ? fc[i][idx + 1] : bell[i + 1];
            u16 best = 0; for (u64 c = lo; c < hi; c++) best = max(best, pmax[i + 1][c]);
            pmax[i][idx] = best;
        }
    }
    // outputs
    auto wr = [&](const string &name, const void *p, size_t bytes) { FILE *f = fopen((dir + "/" + name).c_str(), "wb"); if (!f) { perror("fopen"); exit(3); } fwrite(p, 1, bytes, f); fclose(f); };
    wr("d3_leaf.u16", leafv.data(), leafv.size() * 2);
    for (int i = 0; i < NL; i++) { wr("d3_pmax_" + to_string(i) + ".u16", pmax[i].data(), pmax[i].size() * 2); wr("d3_fc_" + to_string(i) + ".u32", fc[i].data(), fc[i].size() * 4); }
    vector<u64> hist(65536, 0); vector<TopRec> top;
    for (auto &w : W) { for (int v = 0; v < 65536; v++) hist[v] += w.hist[v]; top.insert(top.end(), w.top.begin(), w.top.end()); }
    {
        FILE *f = fopen((dir + "/d3_top.bin").c_str(), "wb");
        for (auto &r : top) { fwrite(r.s, 1, NL, f); fwrite(&r.val, 2, 1, f); }
        fclose(f);
        f = fopen((dir + "/d3_hist.txt").c_str(), "w"); u64 tot = 0;
        for (int v = 65535; v >= 0; v--) if (hist[v]) { fprintf(f, "%d %.6f %llu\n", v, v / 256.0 + 224.0, (unsigned long long)hist[v]); tot += hist[v]; }
        fclose(f);
        if (tot != bell[NL]) { fprintf(stderr, "histogram total mismatch\n"); return 4; }
    }
    int shown = 0; printf("max prefix (root) val = %d  => max N = %d, max H_3 = %d/%d\n", pmax[0][0], pmax[0][0] + 57344, pmax[0][0] + 57344, 14 << 14);
    for (int v = 65535; v >= 0 && shown < 12; v--) if (hist[v]) { printf("val %5d  (x1/896: %.4f)  count %llu\n", v, v / 256.0 + 224.0, (unsigned long long)hist[v]); shown++; }
    printf("top records: %zu (val >= %d)\n", top.size(), TOPTHR);
    return 0;
}
