// omres.cpp : level-3 reduction of H_5 and omega_5 for top-blind level-5 partitions (structure agent; own code, integers only).
//   omres enum OUT        : all pair-free level-3 partitions P up to G_3 (order 2688), all merges S of 0, 2 or 3 blocks;
//                           writes the distinct pairs (eR, W18) with a count and one example.
//   omres check REPS VALS : line-by-line comparison of the reduction formulas with komega output on family-A representatives.
// eP = 2^14 E(P), eR = 2^14 E(R), wR4 = 2^16 omega_3(R), W18 = 2^18 omega_5 = 16 eP - 4 eR + wR4,
// 13440 H_5 = 144480/31 + (840/31) eR / 2^14,  K_5 = 144480/31 + KN / (62 * 2^18),  KN = 26880 eR - 141 W18.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef long long ll;
static int perm_[2688][14], inv_[2688][14]; static int NG = 0;
static inline int par(int x) { return __builtin_parity(x); }
static void gen_group() {
    for (int m = 0; m < 512; m++) {
        int col[3] = {m & 7, (m >> 3) & 7, (m >> 6) & 7};
        auto mul = [&](int a) { int r = 0; for (int i = 0; i < 3; i++) if (a >> i & 1) r ^= col[i]; return r; };
        bool ok = true, seen[8] = {0}; for (int a = 0; a < 8; a++) { int r = mul(a); if (seen[r]) ok = false; seen[r] = true; }
        if (!ok) continue;
        for (int c = 0; c < 8; c++) for (int s = 0; s < 2; s++) {
            for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) { int a2 = mul(a); int b2 = b ^ par(a2 & c) ^ s; perm_[NG][2 * (a - 1) + b] = 2 * (a2 - 1) + b2; }
            for (int i = 0; i < 14; i++) inv_[NG][perm_[NG][i]] = i;
            NG++;
        }
    }
}
// returns -1 if the prefix c[0..j-1] has an image with a smaller determined prefix; otherwise the number of g whose image equals c on all 14 positions (only meaningful for j = 14)
static int check(const int *c, int j) {
    int stab = 0;
    for (int g = 0; g < NG; g++) {
        signed char mp[16]; memset(mp, -1, sizeof mp); int nb = 0; int m = 0;
        for (; m < 14; m++) {
            int src = inv_[g][m]; if (src >= j || m >= j) break;
            int b = c[src]; if (mp[b] < 0) mp[b] = nb++;
            int val = mp[b]; if (val < c[m]) return -1; if (val > c[m]) break;
        }
        if (m == 14) stab++;
    }
    return stab;
}
struct Res { ll eP, eR, wR4; };
// values for the partition c (k blocks) and all merges; calls f(mask, eP, eR, wR4)
template <class Fn> static void evaluate(const int *c, int k, bool all_merges, unsigned only_mask, Fn fn) {
    int v[14][8]; memset(v, 0, sizeof v);
    for (int i = 0; i < 14; i++) { int a = i / 2 + 1, b = i & 1; for (int z = 0; z < 8; z++) v[c[i]][z] += (b ? 1 : -1) * (par(a & z) ? -1 : 1); }
    size_t n = (size_t)1 << k; vector<array<signed char, 8>> F(n); vector<signed char> mx(n), mo(n);
    F[0].fill(0);
    for (size_t x = 0; x < n; x++) {
        if (x) { int l = __builtin_ctzll(x); size_t y = x & (x - 1); for (int z = 0; z < 8; z++) F[x][z] = F[y][z] + v[l][z]; }
        int M = -100; for (int z = 0; z < 8; z++) M = max(M, (int)F[x][z]); mx[x] = M;
        int best = 1000; for (int t = 1; t < 8; t++) { int hi = -100, lo = 100; for (int z = 0; z < 8; z++) { int G = F[x][z] + F[x][z ^ t]; hi = max(hi, G); lo = min(lo, G); } best = min(best, hi - lo); }
        mo[x] = best;
    }
    ll sMx = 0, sMo = 0; for (size_t x = 0; x < n; x++) { sMx += mx[x]; sMo += mo[x]; }
    ll eP = sMx << (14 - k);
    auto merged = [&](unsigned mask) {
        int s = __builtin_popcount(mask); ll a = 0, b = 0;
        for (size_t x = 0; x < n; x++) { unsigned y = x & mask; if (y == 0 || y == mask) { a += mx[x]; b += mo[x]; } }
        int kR = k - s + 1; fn(mask, eP, a << (14 - kR), b << (14 - kR));
    };
    if (!all_merges) { if (__builtin_popcount(only_mask) <= 1) fn(0u, eP, eP, sMo << (14 - k)); else merged(only_mask); return; }
    fn(0u, eP, eP, sMo << (14 - k));
    for (int i = 0; i < k; i++) for (int j = i + 1; j < k; j++) { merged((1u << i) | (1u << j)); for (int l = j + 1; l < k; l++) merged((1u << i) | (1u << j) | (1u << l)); }
}
static vector<array<int, 15>> leaves; static ll orbit_total = 0, nodes = 0;
static bool noprune = false; static ll rawcount = 0;
static void rec(int *c, int i, int nb) {
    nodes++;
    if (noprune) { if (i == 14) { rawcount++; return; } }
    else {
        int st = (i >= 2) ? check(c, i) : 1; if (st < 0) return;
        if (i == 14) { array<int, 15> L; for (int q = 0; q < 14; q++) L[q] = c[q]; L[14] = st; leaves.push_back(L); orbit_total += NG / st; return; }
    }
    for (int b = 0; b <= nb; b++) { if ((i & 1) && b == c[i - 1]) continue; c[i] = b; rec(c, i + 1, max(nb, b + 1)); }
}
int main(int argc, char **argv) {
    gen_group(); fprintf(stderr, "group order %d\n", NG);
    string mode = argc > 1 ? argv[1] : "";
    if (mode == "count") { noprune = true; int c[14]; c[0] = 0; rec(c, 1, 1); printf("pair-free level-3 partitions: %lld\n", rawcount); return 0; }
    if (mode == "enum") {
        int c[14]; c[0] = 0; rec(c, 1, 1);
        printf("canonical pair-free level-3 partitions (orbits under G_3): %zu; sum of orbit sizes: %lld; search nodes: %lld\n", leaves.size(), orbit_total, nodes);
        // invariance self-test: values of images of 40 leaves under 5 group elements each
        { mt19937 rng(12345); int bad = 0, tests = 0;
          for (int q = 0; q < 40; q++) { auto &L = leaves[rng() % leaves.size()]; int k = 0; for (int i = 0; i < 14; i++) k = max(k, L[i] + 1);
            Res r0{}; evaluate(L.data(), k, false, 0u, [&](unsigned, ll a, ll b, ll w) { r0 = {a, b, w}; });
            for (int e = 0; e < 5; e++) { int g = rng() % NG; int d[14]; for (int i = 0; i < 14; i++) d[perm_[g][i]] = L[i];
              int ren[14], nb = 0, d2[14]; for (int i = 0; i < 14; i++) ren[i] = -1; for (int i = 0; i < 14; i++) { if (ren[d[i]] < 0) ren[d[i]] = nb++; d2[i] = ren[d[i]]; }
              Res r1{}; evaluate(d2, k, false, 0u, [&](unsigned, ll a, ll b, ll w) { r1 = {a, b, w}; }); tests++; if (r1.eP != r0.eP || r1.wR4 != r0.wR4) bad++; } }
          printf("invariance self-test: %d images, %d differences\n", tests, bad); if (bad) return 2; }
        struct Ex { ll cnt; array<int, 15> L; unsigned mask; };
        int nt = omp_get_max_threads(); vector<map<pair<ll, ll>, Ex>> maps(nt); vector<ll> combos(nt, 0);
        #pragma omp parallel for schedule(dynamic, 16)
        for (size_t li = 0; li < leaves.size(); li++) {
            auto &L = leaves[li]; int k = 0; for (int i = 0; i < 14; i++) k = max(k, L[i] + 1); int t = omp_get_thread_num();
            evaluate(L.data(), k, true, 0u, [&](unsigned mask, ll eP, ll eR, ll wR4) {
                ll W18 = 16 * eP - 4 * eR + wR4; combos[t]++;
                auto it = maps[t].find({eR, W18}); if (it == maps[t].end()) maps[t][{eR, W18}] = Ex{1, L, mask}; else it->second.cnt++;
            });
        }
        map<pair<ll, ll>, Ex> all; ll tc = 0;
        for (int t = 0; t < nt; t++) { tc += combos[t]; for (auto &kv : maps[t]) { auto it = all.find(kv.first); if (it == all.end()) all[kv.first] = kv.second; else it->second.cnt += kv.second.cnt; } }
        printf("configurations (canonical P, merge): %lld; distinct pairs (eR, W18): %zu\n", tc, all.size());
        FILE *fo = fopen(argv[2], "w");
        for (auto &kv : all) { fprintf(fo, "%lld %lld %lld %u ", kv.first.first, kv.first.second, kv.second.cnt, kv.second.mask); for (int i = 0; i < 14; i++) fprintf(fo, "%d%s", kv.second.L[i], i < 13 ? "," : "\n"); }
        fclose(fo); return 0;
    }
    if (mode == "check") {
        ifstream fr(argv[2]), fv(argv[3]); string lr, lv; ll n = 0, badH = 0, badW = 0, skipped = 0; vector<pair<string, string>> buf;
        auto flush = [&]() {
            ll bH = 0, bW = 0, sk = 0;
            #pragma omp parallel for schedule(dynamic, 256) reduction(+ : bH, bW, sk)
            for (size_t q = 0; q < buf.size(); q++) {
                istringstream sr(buf[q].first), sv(buf[q].second); ll ns, ns2, S5, Wt; int m, pf; int c[62]; sr >> ns; for (int i = 0; i < 62; i++) sr >> c[i]; sv >> ns2 >> S5 >> m >> Wt >> pf;
                if (ns != ns2) { sk++; continue; }
                set<int> tops; for (int i = 14; i < 62; i++) tops.insert(c[i]);
                int ren[256]; for (int i = 0; i < 256; i++) ren[i] = -1; int k = 0, d[14]; unsigned mask = 0;
                for (int i = 0; i < 14; i++) { if (ren[c[i]] < 0) ren[c[i]] = k++; d[i] = ren[c[i]]; if (tops.count(c[i])) mask |= 1u << d[i]; }
                if (tops.size() != 3) { sk++; continue; }
                Res r{}; evaluate(d, k, false, mask, [&](unsigned, ll a, ll b, ll w) { r = {a, b, w}; });
                ll W18 = 16 * r.eP - 4 * r.eR + r.wR4;
                // 2 E max f_5 = S5 / 2^m = 24 + eR / 2^15 ;  omega_5 = Wt / (4 * 2^m) = W18 / 2^18
                __int128 lhsH = (__int128)S5 << 15, rhsH = ((__int128)(24LL << 15) + r.eR) << m; if (lhsH != rhsH) bH++;
                __int128 lhsW = (__int128)Wt << 16, rhsW = (__int128)W18 << m; if (lhsW != rhsW) bW++;
                if (ns != 57344 + r.eR / 2 || (r.eR & 1)) bH++;
            }
            badH += bH; badW += bW; skipped += sk; buf.clear();
        };
        while (getline(fr, lr) && getline(fv, lv)) { buf.emplace_back(lr, lv); n++; if (buf.size() >= 200000) flush(); }
        flush();
        printf("lines %lld: H_5 formula violations %lld, omega_5 formula violations %lld, skipped %lld\n", n, badH, badW, skipped);
        return (badH || badW || skipped) ? 2 : 0;
    }
    fprintf(stderr, "usage: omres count | enum OUT | check REPS VALS\n"); return 1;
}
