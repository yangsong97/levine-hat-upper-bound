// Exhaustive exact evaluation of the d=3 matrix game (8x14 matrix of non-constant affine functions on F_2^3).
// For every partition P of the 14 labels (restricted-growth string, lexicographic order) computes
//   N(P) = sum over all subsets S of blocks of  max_x #{labels in S covering x}   (an integer),
// so that V(M;P) = N(P) / (14 * 2^K) * ... = N14(P) / (14 * 2^14) with N14 = N * 2^(14-K).
// Writes N14 for every partition to a binary file (uint32, lexicographic RGS order).
#include "rgs.h"
#include <atomic>
#include <thread>
#include <cstring>
#include <map>
#include <chrono>

static uint32_t COV[NL3];        // packed cover vectors: 8 lanes of 3 bits (lane x = point x)
static uint8_t  MAX12[4096];     // max of four 3-bit lanes
static Levels LV;
static uint32_t *SCORE;

static inline uint32_t maxlanes(uint32_t v) { uint8_t a = MAX12[v & 4095], b = MAX12[v >> 12]; return a > b ? a : b; }

// N(P) for blocks with packed cover sums bv[0..K-1]; Gray-code walk over all subsets.
static inline uint32_t evalBlocks(const uint32_t *bv, int K) {
    uint32_t v = 0, total = 0;               // empty subset contributes max = 0
    uint32_t gray = 0;
    for (uint32_t s = 1; s < (1u << K); s++) {
        int bit = __builtin_ctz(s);
        gray ^= 1u << bit;
        if (gray >> bit & 1) v += bv[bit]; else v -= bv[bit];
        total += maxlanes(v);
    }
    return total;
}

struct Task { uint8_t rgs[NL3]; uint32_t id; };
static const int TL = 7;         // task level
static std::vector<Task> tasks;
static std::atomic<size_t> nextTask(0);

static void genTasks(int j, uint8_t *rgs, int k, uint32_t id) {
    if (j == TL) { Task t; memcpy(t.rgs, rgs, NL3); t.id = id; tasks.push_back(t); return; }
    for (int c = 0; c <= k; c++) { rgs[j] = c; genTasks(j + 1, rgs, c == k ? k + 1 : k, LV.fc[j][id] + c); }
}

static void dfs(int j, int k, uint32_t *bv, uint32_t &leaf) {
    if (j == NL3 - 1) {                       // place the last label, evaluate each child
        for (int c = 0; c <= k; c++) {
            bv[c] += COV[j];
            int K = c == k ? k + 1 : k;
            uint32_t N = evalBlocks(bv, K);
            SCORE[leaf++] = N << (NL3 - K);
            bv[c] -= COV[j];
        }
        return;
    }
    for (int c = 0; c <= k; c++) {
        bv[c] += COV[j];
        dfs(j + 1, c == k ? k + 1 : k, bv, leaf);
        bv[c] -= COV[j];
    }
}

static void worker() {
    for (;;) {
        size_t t = nextTask.fetch_add(1);
        if (t >= tasks.size()) return;
        uint32_t bv[NL3 + 1]; memset(bv, 0, sizeof bv);
        int k = 0;
        for (int j = 0; j < TL; j++) { int c = tasks[t].rgs[j]; bv[c] += COV[j]; if (c == k) k++; }
        uint32_t leaf = LV.firstLeaf(TL, tasks[t].id);
        dfs(TL, k, bv, leaf);
    }
}

int main(int argc, char **argv) {
    const char *out = argc > 1 ? argv[1] : "d3_scores.bin";
    int nth = argc > 2 ? atoi(argv[2]) : 4;
    auto t0 = std::chrono::steady_clock::now();
    for (int i = 0; i < NL3; i++) { COV[i] = 0; for (int x = 0; x < 8; x++) COV[i] |= (uint32_t)cover3(i, x) << (3 * x); }
    for (int v = 0; v < 4096; v++) { int m = 0; for (int l = 0; l < 4; l++) { int c = v >> (3 * l) & 7; if (c > m) m = c; } MAX12[v] = m; }
    // sanity: every point is covered by exactly 7 labels, every label covers exactly 4 points
    { uint32_t s = 0; for (int i = 0; i < NL3; i++) { s += COV[i]; if (__builtin_popcount(COV[i]) != 4) { fprintf(stderr, "label weight\n"); return 1; } }
      for (int x = 0; x < 8; x++) if ((s >> (3 * x) & 7) != 7) { fprintf(stderr, "point cover\n"); return 1; } }
    LV.build();
    printf("levels built: Bell(14) = %zu\n", LV.nb[NL3].size());
    SCORE = (uint32_t *)malloc(sizeof(uint32_t) * BELL[NL3]);
    memset(SCORE, 0xFF, sizeof(uint32_t) * BELL[NL3]);
    uint8_t rgs[NL3]; memset(rgs, 0, sizeof rgs);
    genTasks(0, rgs, 0, 0);
    printf("tasks: %zu, threads: %d\n", tasks.size(), nth);
    std::vector<std::thread> th;
    for (int i = 0; i < nth; i++) th.emplace_back(worker);
    for (auto &t : th) t.join();
    std::map<uint32_t, uint64_t> hist;
    uint64_t unset = 0;
    for (uint64_t i = 0; i < BELL[NL3]; i++) { if (SCORE[i] == 0xFFFFFFFFu) unset++; hist[SCORE[i]]++; }
    printf("unset entries: %llu\n", (unsigned long long)unset);
    printf("distinct score values: %zu\n", hist.size());
    printf("min N14 = %u, max N14 = %u  (value = N14 / (14*2^14) = N14/229376)\n", hist.begin()->first, hist.rbegin()->first);
    printf("top score levels (N14, N14/256 in units of 1/896, count):\n");
    int shown = 0;
    for (auto it = hist.rbegin(); it != hist.rend() && shown < 12; ++it, ++shown)
        printf("  %u  %.4f  %llu\n", it->first, it->first / 256.0, (unsigned long long)it->second);
    FILE *f = fopen(out, "wb");
    if (!f || fwrite(SCORE, sizeof(uint32_t), BELL[NL3], f) != BELL[NL3]) { fprintf(stderr, "write failed\n"); return 1; }
    fclose(f);
    FILE *h = fopen("d3_hist.txt", "w");
    for (auto &kv : hist) fprintf(h, "%u %llu\n", kv.first, (unsigned long long)kv.second);
    fclose(h);
    double sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    printf("done in %.1f s; wrote %s\n", sec, out);
    return 0;
}
