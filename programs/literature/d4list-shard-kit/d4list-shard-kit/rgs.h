// Shared helpers: level structure of restricted-growth strings (RGS) of length 14.
// Level j holds the Bell(j) prefixes of length j in lexicographic order.
// The children of a prefix with k blocks are the k+1 prefixes obtained by appending 0..k;
// they are stored contiguously at firstChild .. firstChild+k.
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

static const int NL3 = 14;                       // labels of the d=3 problem
static const uint64_t BELL[15] = {1ULL,1ULL,2ULL,5ULL,15ULL,52ULL,203ULL,877ULL,4140ULL,21147ULL,
                                  115975ULL,678570ULL,4213597ULL,27644437ULL,190899322ULL};

struct Levels {
    std::vector<uint8_t>  nb[NL3 + 1];           // number of blocks of each prefix
    std::vector<uint32_t> fc[NL3];               // index of first child at the next level
    void build() {
        nb[0].assign(1, 0);
        for (int j = 0; j < NL3; j++) {
            size_t n = nb[j].size();
            fc[j].resize(n);
            uint64_t tot = 0;
            for (size_t i = 0; i < n; i++) { fc[j][i] = (uint32_t)tot; tot += nb[j][i] + 1; }
            if (tot != BELL[j + 1]) { fprintf(stderr, "Bell mismatch at level %d: %llu\n", j + 1, (unsigned long long)tot); exit(1); }
            nb[j + 1].resize(tot);
            for (size_t i = 0; i < n; i++) {
                uint8_t k = nb[j][i];
                uint32_t f = fc[j][i];
                for (uint8_t c = 0; c < k; c++) nb[j + 1][f + c] = k;
                nb[j + 1][f + k] = k + 1;
            }
        }
    }
    // index of the first leaf (level 14) below prefix `id` of level j
    uint32_t firstLeaf(int j, uint32_t id) const {
        while (j < NL3) { id = fc[j][id]; j++; }
        return id;
    }
};

// d=3 labels: index i = 2*(a-1)+b, a in 1..7, b in 0..1. Label covers point x in 0..7 iff <a,x> xor b = 1.
static inline int cover3(int i, int x) { int a = i / 2 + 1, b = i & 1; return (__builtin_popcount(a & x) & 1) ^ b; }
