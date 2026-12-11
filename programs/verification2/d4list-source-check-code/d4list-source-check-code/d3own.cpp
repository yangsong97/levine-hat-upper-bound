// d3own.cpp -- Verifier 2.  Own exhaustive table of the d=3 game: for every partition of the 14 labels (a,b), a = 1..7, b = 0,1,
// index 2(a-1)+b, label covers x in F_2^3 iff a.x + b = 1:  N14 = 2^14 * E max_x #{kept labels covering x}, blocks kept independently
// with probability 1/2.  Partitions as restricted-growth strings in lexicographic order; the position of a string is computed by counting
// completions (R[r][k] = number of ways to complete a prefix with k blocks by r further labels), not by any table of prefixes.
// Output: uint32 per partition (the format of the kit's d3_scores.bin), so that the two files can be compared byte by byte.
// usage: d3own OUT [threads]
#include <bits/stdc++.h>
#include <thread>
using namespace std;
typedef unsigned long long ull;
static ull R[16][16];
static unsigned char COVB[14][8];
static uint32_t* T;
static ull rankOf(const int* g, int len) {      // number of complete strings that precede every completion of the prefix g[0..len)
    ull r = 0; int k = 0;
    for (int j = 0; j < len; j++) { r += (ull)g[j] * R[14 - j - 1][k]; if (g[j] == k) { /* digits below k keep k blocks */ } 
        // strings with a smaller digit c < g[j] at position j: c < k always here except c ranges 0..g[j]-1 <= k-1, all keep k blocks
        if (g[j] == k) k++; }
    return r;
}
static void rec(int j, int k, int cnt[][8], ull& pos) {
    if (j == 14) {
        // sum over all subsets of blocks of max_x: plain Gray code on small integer arrays
        int cur[8] = {0,0,0,0,0,0,0,0}; ull tot = 0; unsigned gray = 0;
        for (unsigned s = 1; s < (1u << k); s++) { int b = __builtin_ctz(s); gray ^= 1u << b;
            if (gray >> b & 1) for (int x = 0; x < 8; x++) cur[x] += cnt[b][x]; else for (int x = 0; x < 8; x++) cur[x] -= cnt[b][x];
            int m = cur[0]; for (int x = 1; x < 8; x++) if (cur[x] > m) m = cur[x]; tot += m; }
        T[pos++] = (uint32_t)(tot << (14 - k)); return; }
    for (int c = 0; c <= k; c++) {
        for (int x = 0; x < 8; x++) cnt[c][x] += COVB[j][x];
        rec(j + 1, c == k ? k + 1 : k, cnt, pos);
        for (int x = 0; x < 8; x++) cnt[c][x] -= COVB[j][x]; }
}
int main(int argc, char** argv) {
    const char* out = argc > 1 ? argv[1] : "d3own.bin"; int nth = argc > 2 ? atoi(argv[2]) : 4;
    for (int k = 0; k < 16; k++) R[0][k] = 1;
    for (int r = 1; r < 16; r++) for (int k = 0; k + 1 < 16; k++) R[r][k] = (ull)k * R[r - 1][k] + R[r - 1][k + 1];
    if (R[14][0] != 190899322ULL) { fprintf(stderr, "Bell(14) = %llu\n", R[14][0]); return 1; }
    for (int i = 0; i < 14; i++) { int a = i / 2 + 1, b = i & 1; for (int x = 0; x < 8; x++) COVB[i][x] = (__builtin_parity(a & x) ^ b) ? 1 : 0; }
    T = (uint32_t*)malloc(4ULL * R[14][0]); memset(T, 0xFF, 4ULL * R[14][0]);
    // tasks: all prefixes of length 6
    vector<array<int,6>> pre; { array<int,6> g; function<void(int,int)> gen = [&](int j, int k) { if (j == 6) { pre.push_back(g); return; } for (int c = 0; c <= k; c++) { g[j] = c; gen(j + 1, c == k ? k + 1 : k); } }; gen(0, 0); }
    if (pre.size() != 203) { fprintf(stderr, "prefixes %zu\n", pre.size()); return 1; }
    atomic<size_t> next(0); vector<thread> th; atomic<ull> done(0);
    for (int t = 0; t < nth; t++) th.emplace_back([&]() { for (;;) { size_t i = next.fetch_add(1); if (i >= pre.size()) return;
        int cnt[15][8]; memset(cnt, 0, sizeof cnt); int k = 0; int g[6];
        for (int j = 0; j < 6; j++) { g[j] = pre[i][j]; for (int x = 0; x < 8; x++) cnt[g[j]][x] += COVB[j][x]; if (g[j] == k) k++; }
        ull pos = rankOf(g, 6), start = pos; rec(6, k, cnt, pos); if (pos - start != R[8][k]) { fprintf(stderr, "count\n"); exit(1); } done += pos - start; } });
    for (auto& t : th) t.join();
    if (done != R[14][0]) { fprintf(stderr, "leaves %llu\n", (ull)done); return 1; }
    ull unset = 0; map<uint32_t, ull> hist; for (ull i = 0; i < R[14][0]; i++) { if (T[i] == 0xFFFFFFFFu) unset++; hist[T[i]]++; }
    printf("partitions %llu, unset %llu, distinct values %zu, min %u, max %u (count %llu); N14 >= 80576: ", R[14][0], unset, hist.size(), hist.begin()->first, hist.rbegin()->first, hist.rbegin()->second);
    ull c = 0; for (auto& kv : hist) if (kv.first >= 80576) c += kv.second; printf("%llu\n", c);
    FILE* f = fopen(out, "wb"); if (!f || fwrite(T, 4, R[14][0], f) != R[14][0]) { fprintf(stderr, "write failed\n"); return 1; } if (fclose(f)) { fprintf(stderr, "close failed\n"); return 1; }
    FILE* h = fopen("d3own_hist.txt", "w"); for (auto& kv : hist) fprintf(h, "%u %llu\n", kv.first, kv.second); fclose(h);
    return 0;
}
