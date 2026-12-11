// d3orbits.cpp : orbits of high-scoring d=3 partitions under G_3 = AGL(3,2) x <swap> (order 2688).
// Reads data/d3_top.bin (records: 14 bytes RGS + u16 val), writes data/d3_orbits.txt:
//   val  orbit_size  stab_size  pairfree  rgs(14 hex digits)
// Group element (M,c,s): label (a,b) -> (M a, b xor (M a).c xor s).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint8_t u8; typedef uint16_t u16; typedef uint64_t u64;
static const int NL = 14;
struct Rec { u8 s[NL]; u16 val; };
static vector<array<u8, NL>> ginv; // ginv[g][j] = preimage label of j

static inline bool canon_step(const u8 *P, const u8 *inv, u8 *best) {
    // compute image RGS; if lexicographically smaller than best, overwrite best and return true
    int8_t ren[NL]; memset(ren, -1, sizeof ren); int nx = 0; u8 out[NL]; bool better = false;
    for (int j = 0; j < NL; j++) {
        int b = P[inv[j]]; if (ren[b] < 0) ren[b] = nx++; out[j] = ren[b];
        if (!better) { if (out[j] > best[j]) return false; if (out[j] < best[j]) better = true; }
    }
    if (better) memcpy(best, out, NL);
    return better;
}

int main(int argc, char **argv) {
    string dir = argc > 1 ? argv[1] : "data";
    // build group
    auto mulvec = [](const int M[3], int a) { int r = 0; for (int i = 0; i < 3; i++) if ((a >> i) & 1) r ^= M[i]; return r; }; // columns M[i] = image of e_i
    vector<array<u8, NL>> gperm;
    for (int c0 = 1; c0 < 8; c0++) for (int c1 = 1; c1 < 8; c1++) for (int c2 = 1; c2 < 8; c2++) {
        int M[3] = {c0, c1, c2};
        // invertible iff images of 1..7 are all nonzero
        bool ok = true; for (int a = 1; a < 8; a++) if (mulvec(M, a) == 0) ok = false;
        if (!ok) continue;
        for (int c = 0; c < 8; c++) for (int s = 0; s < 2; s++) {
            array<u8, NL> p;
            for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) {
                int a2 = mulvec(M, a); int b2 = b ^ __builtin_parity(a2 & c) ^ s;
                p[2 * (a - 1) + b] = (u8)(2 * (a2 - 1) + b2);
            }
            gperm.push_back(p);
        }
    }
    fprintf(stderr, "group order %zu\n", gperm.size());
    ginv.resize(gperm.size());
    for (size_t g = 0; g < gperm.size(); g++) for (int i = 0; i < NL; i++) ginv[g][gperm[g][i]] = (u8)i;

    vector<Rec> recs;
    { FILE *f = fopen((dir + "/d3_top.bin").c_str(), "rb"); if (!f) { perror("open"); return 1; } Rec r; while (fread(r.s, 1, NL, f) == NL && fread(&r.val, 2, 1, f) == 1) recs.push_back(r); fclose(f); }
    fprintf(stderr, "%zu records\n", recs.size());
    vector<array<u8, NL>> canon(recs.size()); vector<int> stab(recs.size());
    #pragma omp parallel for schedule(dynamic, 1024)
    for (size_t i = 0; i < recs.size(); i++) {
        u8 best[NL]; memcpy(best, recs[i].s, NL); int st = 0;
        for (size_t g = 0; g < ginv.size(); g++) canon_step(recs[i].s, ginv[g].data(), best);
        // stabiliser size: number of g fixing the partition
        for (size_t g = 0; g < ginv.size(); g++) {
            int8_t ren[NL]; memset(ren, -1, sizeof ren); int nx = 0; bool same = true;
            for (int j = 0; j < NL && same; j++) { int b = recs[i].s[ginv[g][j]]; if (ren[b] < 0) ren[b] = nx++; if (ren[b] != recs[i].s[j]) same = false; }
            st += same;
        }
        memcpy(canon[i].data(), best, NL); stab[i] = st;
    }
    map<pair<int, array<u8, NL>>, pair<u64, int>> orb; // (-val, canon) -> (count, stab)
    bool bad = false;
    for (size_t i = 0; i < recs.size(); i++) {
        auto key = make_pair(-(int)recs[i].val, canon[i]);
        auto it = orb.find(key);
        if (it == orb.end()) orb[key] = {1, stab[i]}; else { it->second.first++; if (it->second.second != stab[i]) bad = true; }
    }
    // score invariance check: no canonical form may appear with two different vals
    { map<array<u8, NL>, int> seen; for (auto &kv : orb) { auto it = seen.find(kv.first.second); if (it != seen.end() && it->second != kv.first.first) { bad = true; fprintf(stderr, "score not invariant!\n"); } seen[kv.first.second] = kv.first.first; } }
    FILE *f = fopen((dir + "/d3_orbits.txt").c_str(), "w");
    map<int, pair<int, u64>> lev; map<int, int> levpf;
    for (auto &kv : orb) {
        int val = -kv.first.first; const auto &c = kv.first.second; u64 cnt = kv.second.first; int st = kv.second.second;
        if (cnt * (u64)st != ginv.size()) { bad = true; fprintf(stderr, "orbit-stabiliser mismatch: cnt %llu stab %d\n", (unsigned long long)cnt, st); }
        bool pf = true; for (int a = 0; a < 7; a++) if (c[2 * a] == c[2 * a + 1]) pf = false;
        fprintf(f, "%d %llu %d %d ", val, (unsigned long long)cnt, st, (int)pf); for (int j = 0; j < NL; j++) fprintf(f, "%x", c[j]); fprintf(f, "\n");
        lev[-val].first++; lev[-val].second += cnt; if (pf) levpf[-val]++;
    }
    fclose(f);
    for (auto &kv : lev) printf("val %d (x1/896 %.4f): %d orbits (%d pair-free), %llu partitions\n", -kv.first, -kv.first / 256.0 + 224, kv.second.first, levpf[kv.first], (unsigned long long)kv.second.second);
    printf("total orbits %zu; consistency %s\n", orb.size(), bad ? "FAILED" : "ok");
    return bad ? 2 : 0;
}
