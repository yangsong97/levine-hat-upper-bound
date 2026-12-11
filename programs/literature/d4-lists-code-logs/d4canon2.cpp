// d4canon2: same task and output as d4canon.cpp (orbits under G_4 = AGL(4,2) x swap of a list of d=4 partitions by
// canonical forms), but the minimum over the 645120 group elements is found stage by stage instead of one by one.
//
// A group element acts on labels by (a,b) -> (Ma, b + a.c + s).  The image partition has, at the position of label
// (a',b'), the block of the preimage (N a', b' + (N a').c + s), N = M^-1.  With v_k = N e_k (a basis) and
// sigma_k = s + v_k.c, the preimage of (a',b'), a' = sum eps_k e_k, is
//      ( xor eps_k v_k ,  b' + xor eps_k sigma_k + s * [number of eps_k = 1 is even] ).
// So the first 2 entries of the image (a' = 1) depend on (v_1, sigma_1) only: 30 choices; the next 4 (a' = 2,3) on
// (v_2, sigma_2, s): 14*2*2 choices; the next 8 (a' = 4..7) on (v_3, sigma_3): 12*2; the last 16 on (v_4, sigma_4): 8*2.
// 30*56*24*16 = 645120.  The lexicographically smallest restricted-growth string has the smallest prefix at each stage,
// so only the choices attaining the minimal prefix are kept from stage to stage.  The number of group elements that attain
// the minimum at the last stage is the order of the stabiliser.
// Input lines (stdin): N30 K frameSum b0 ... b29.  Output (stdout), one line per orbit, sorted by value then representative:
//   N30 orbitSize rgs0..rgs29.   Summary per value on stderr.
// Optional second argument: file that receives the same orbits in the format of the solvers agent
//   N4 m orbit_size stabiliser_size canonical_rgs     (N4 = N30, m = number of blocks, rgs = 30 base-36 digits).
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <thread>
#include <vector>
static const int NL4 = 30;
struct Leaf { unsigned long long N30; std::array<uint8_t, NL4> asg; std::array<uint8_t, NL4> canon; uint32_t stab; };
static std::vector<Leaf> leaves;
static std::atomic<size_t> nextLeaf(0);

struct Cand { uint8_t v[4], sig[4], s; int8_t mp[32]; uint8_t k; uint32_t span; };   // span: bit mask of the span of chosen v's

// append the entries of a' = lo..hi-1 (both b') to `out`, updating the relabelling map of c
static inline void extend(const Leaf &L, Cand &c, int lo, int hi, uint8_t *out) {
    for (int a = lo; a < hi; a++) {
        int na = 0, par = 0, cnt = 0;
        for (int k = 0; k < 4; k++) if (a >> k & 1) { na ^= c.v[k]; par ^= c.sig[k]; cnt++; }
        if (!(cnt & 1)) par ^= c.s;
        for (int b = 0; b < 2; b++) {
            int blk = L.asg[2 * (na - 1) + (b ^ par)];
            if (c.mp[blk] < 0) c.mp[blk] = c.k++;
            *out++ = c.mp[blk];
        }
    }
}
static void canon(Leaf &L) {
    std::vector<Cand> cur, nxt; uint8_t best[NL4];
    Cand root; memset(&root, 0, sizeof root); memset(root.mp, -1, sizeof root.mp); root.span = 1; cur.push_back(root);
    static const int LO[4] = {1, 2, 4, 8}, HI[4] = {2, 4, 8, 16};
    int pos = 0;
    for (int st = 0; st < 4; st++) {
        int len = 2 * (HI[st] - LO[st]); bool have = false; nxt.clear();
        for (const Cand &p : cur) for (int v = 1; v < 16; v++) {
            if (p.span >> v & 1) continue;
            for (int sg = 0; sg < 2; sg++) for (int s = 0; s < (st == 1 ? 2 : 1); s++) {
                Cand c = p; c.v[st] = v; c.sig[st] = sg; if (st == 1) c.s = s;
                uint32_t sp = c.span; for (int w = 0; w < 16; w++) if (p.span >> w & 1) sp |= 1u << (w ^ v); c.span = sp;
                uint8_t ent[16]; extend(L, c, LO[st], HI[st], ent);
                int cmp = have ? memcmp(ent, best + pos, len) : -1;
                if (cmp > 0) continue;
                if (cmp < 0) { memcpy(best + pos, ent, len); have = true; nxt.clear(); }
                nxt.push_back(c);
            }
        }
        cur.swap(nxt); pos += len;
    }
    memcpy(L.canon.data(), best, NL4); L.stab = (uint32_t)cur.size();
}
static void worker() { for (;;) { size_t i = nextLeaf.fetch_add(1); if (i >= leaves.size()) return; canon(leaves[i]); } }

int main(int argc, char **argv) {
    int nth = argc > 1 ? atoi(argv[1]) : 4;
    for (;;) {
        Leaf L; int K; unsigned long long fs;
        if (scanf("%llu %d %llu", &L.N30, &K, &fs) != 3) break;
        bool ok = true; for (int i = 0; i < NL4; i++) { int v; if (scanf("%d", &v) != 1) { ok = false; break; } if (v < 0 || v > 31) { fprintf(stderr, "block id out of range\n"); return 1; } L.asg[i] = v; }
        if (!ok) break;
        leaves.push_back(L);
    }
    std::vector<std::thread> th; for (int i = 0; i < nth; i++) th.emplace_back(worker); for (auto &t : th) t.join();
    std::map<std::array<uint8_t, NL4>, std::pair<unsigned long long, uint32_t>> orb; size_t bad = 0;
    for (auto &L : leaves) {
        if (645120 % L.stab) { fprintf(stderr, "stabiliser order %u does not divide the group order\n", L.stab); return 1; }
        auto it = orb.find(L.canon);
        if (it == orb.end()) orb[L.canon] = {L.N30, L.stab};
        else if (it->second.first != L.N30 || it->second.second != L.stab) bad++;
    }
    std::vector<std::pair<unsigned long long, std::array<uint8_t, NL4>>> v; for (auto &kv : orb) v.push_back({kv.second.first, kv.first});
    std::sort(v.begin(), v.end(), [](const auto &a, const auto &b) { return a.first != b.first ? a.first > b.first : a.second < b.second; });
    std::map<unsigned long long, std::pair<unsigned long long, unsigned long long>, std::greater<unsigned long long>> lev; unsigned long long tot = 0;
    FILE *o2 = argc > 2 ? fopen(argv[2], "w") : nullptr;
    for (auto &x : v) { uint32_t st = orb[x.second].second; unsigned long long sz = 645120 / st; printf("%llu %llu", x.first, sz); for (int i = 0; i < NL4; i++) printf(" %d", x.second[i]); printf("\n");
        if (o2) { int m = 0; for (int i = 0; i < NL4; i++) m = std::max(m, x.second[i] + 1); fprintf(o2, "%llu %d %llu %u ", x.first, m, sz, st);
            for (int i = 0; i < NL4; i++) fputc("0123456789abcdefghijklmnopqrstuvwxyz"[x.second[i]], o2); fputc('\n', o2); }
        lev[x.first].first++; lev[x.first].second += sz; tot += sz; }
    if (o2) fclose(o2);
    fprintf(stderr, "%zu input leaves -> %zu orbits, %llu labelled partitions; leaves inconsistent with their orbit's value or stabiliser: %zu\n", leaves.size(), orb.size(), tot, bad);
    unsigned long long co = 0, cl = 0;
    for (auto &kv : lev) { co += kv.second.first; cl += kv.second.second;
        fprintf(stderr, "  N30=%llu (H4 x 13440 = %.4f): %llu orbits, %llu labelled partitions; cumulative %llu orbits, %llu labelled\n", kv.first, kv.first * 448.0 / (1 << 30), kv.second.first, kv.second.second, co, cl); }
    return bad ? 1 : 0;
}
