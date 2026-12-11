// Orbits of d=3 partitions with score >= threshold under G_3 = AGL(3,2) x <swap> (order 2688),
// acting on labels by (a,b) -> (M a, b + <a,c> + s).  Also checks that the exact score is invariant
// under every group element (lookup in the exhaustive table).
#include "rgs.h"
#include <algorithm>
#include <array>
#include <cstring>
#include <map>
#include <set>

typedef std::array<uint8_t, NL3> RGS;
static uint32_t *SCORE;
static uint64_t D[NL3 + 1][NL3 + 2];   // D[r][k]: number of completions of length r of a prefix with k blocks

static uint64_t rankRGS(const RGS &g) {
    uint64_t r = 0; int k = 0;
    for (int j = 0; j < NL3; j++) {
        int c = g[j], rem = NL3 - 1 - j;
        // children 0..c-1 precede: those with value < k keep k blocks, value == k would be new (only if c > k, impossible)
        r += (uint64_t)c * D[rem][k];
        if (c == k) k++;
    }
    return r;
}
static RGS canon(const uint8_t *blk) {   // renumber blocks by first appearance
    RGS g; int8_t m[32]; memset(m, -1, sizeof m); int k = 0;
    for (int i = 0; i < NL3; i++) { if (m[blk[i]] < 0) m[blk[i]] = k++; g[i] = m[blk[i]]; }
    return g;
}

static std::vector<RGS> found; static std::vector<uint32_t> foundN;
static uint32_t THR;
static void dfs(int j, int k, RGS &g, uint64_t &leaf) {
    if (j == NL3) { if (SCORE[leaf] >= THR) { found.push_back(g); foundN.push_back(SCORE[leaf]); } leaf++; return; }
    for (int c = 0; c <= k; c++) { g[j] = c; dfs(j + 1, c == k ? k + 1 : k, g, leaf); }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: d3orbits scores.bin threshold_N14 [out]\n"); return 1; }
    THR = atoi(argv[2]);
    SCORE = (uint32_t *)malloc(4 * BELL[NL3]);
    FILE *f = fopen(argv[1], "rb");
    if (!f || fread(SCORE, 4, BELL[NL3], f) != BELL[NL3]) { fprintf(stderr, "read failed\n"); return 1; }
    fclose(f);
    for (int k = 0; k <= NL3 + 1; k++) D[0][k] = 1;
    for (int r = 1; r <= NL3; r++) for (int k = 0; k + r <= NL3 + 1; k++) D[r][k] = (uint64_t)k * D[r - 1][k] + D[r - 1][k + 1];
    if (D[NL3][0] != BELL[NL3]) { fprintf(stderr, "D table wrong\n"); return 1; }
    RGS g; uint64_t leaf = 0; dfs(0, 0, g, leaf);
    if (leaf != BELL[NL3]) { fprintf(stderr, "leaf count wrong\n"); return 1; }
    // self-check of rank
    for (size_t i = 0; i < found.size(); i++) if (SCORE[rankRGS(found[i])] != foundN[i]) { fprintf(stderr, "rank check failed\n"); return 1; }
    printf("partitions with N14 >= %u: %zu\n", THR, found.size());

    // group elements as label permutations
    std::vector<std::array<uint8_t, NL3>> perms; std::vector<int> isSwap;
    for (int m1 = 1; m1 < 8; m1++) for (int m2 = 1; m2 < 8; m2++) for (int m4 = 1; m4 < 8; m4++) {
        if (m2 == m1) continue;
        if (m4 == m1 || m4 == m2 || m4 == (m1 ^ m2)) continue;
        for (int c = 0; c < 8; c++) for (int s = 0; s < 2; s++) {
            std::array<uint8_t, NL3> p;
            for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) {
                int Ma = ((a & 1) ? m1 : 0) ^ ((a & 2) ? m2 : 0) ^ ((a & 4) ? m4 : 0);
                int nb = b ^ (__builtin_popcount(a & c) & 1) ^ s;
                p[2 * (a - 1) + b] = 2 * (Ma - 1) + nb;
            }
            perms.push_back(p); isSwap.push_back(s);
        }
    }
    printf("group size: %zu\n", perms.size());
    std::map<RGS, std::pair<uint64_t, uint32_t>> orbits;       // canonical rep -> (size, N)
    std::map<RGS, uint64_t> orbitsNoSwap;                      // orbits under AGL(3,2) only
    uint64_t violations = 0;
    for (size_t i = 0; i < found.size(); i++) {
        RGS best = found[i], bestNS = found[i];
        for (size_t e = 0; e < perms.size(); e++) {
            uint8_t img[NL3];
            for (int l = 0; l < NL3; l++) img[perms[e][l]] = found[i][l];
            RGS c = canon(img);
            if (SCORE[rankRGS(c)] != foundN[i]) violations++;
            if (c < best) best = c;
            if (!isSwap[e] && c < bestNS) bestNS = c;
        }
        auto &o = orbits[best]; o.first++; o.second = foundN[i];
        orbitsNoSwap[bestNS]++;
    }
    printf("score invariance violations: %llu (over %zu x %zu images)\n", (unsigned long long)violations, found.size(), perms.size());
    std::map<uint32_t, std::pair<uint64_t, uint64_t>> byN;     // N -> (orbits, partitions)
    for (auto &kv : orbits) { byN[kv.second.second].first++; byN[kv.second.second].second += kv.second.first; }
    std::map<uint32_t, uint64_t> byNns;
    for (auto &kv : orbitsNoSwap) byNns[SCORE[rankRGS(kv.first)]]++;
    for (auto it = byN.rbegin(); it != byN.rend(); ++it)
        printf("N14=%u (%.4f/896): partitions %llu, orbits under G_3 %llu, orbits under AGL(3,2) only %llu\n", it->first, it->first / 256.0,
               (unsigned long long)it->second.second, (unsigned long long)it->second.first, (unsigned long long)byNns[it->first]);
    if (argc > 3) {
        FILE *o = fopen(argv[3], "w");
        std::vector<std::pair<uint32_t, RGS>> v;
        for (auto &kv : orbits) v.push_back({kv.second.second, kv.first});
        std::sort(v.begin(), v.end(), [](const std::pair<uint32_t, RGS> &a, const std::pair<uint32_t, RGS> &b) { return a.first != b.first ? a.first > b.first : a.second < b.second; });
        for (auto &e : v) { fprintf(o, "%u %llu", e.first, (unsigned long long)orbits[e.second].first); for (int l = 0; l < NL3; l++) fprintf(o, " %d", e.second[l]); fprintf(o, "\n"); }
        fclose(o);
        printf("wrote %zu orbit representatives to %s\n", v.size(), argv[3]);
    }
    return violations ? 2 : 0;
}
