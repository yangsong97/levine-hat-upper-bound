// d5orbits_stream.cpp : d5orbits.cpp with a main() that reads and reduces the leaves in chunks (memory = orbits + one chunk).
// Everything above main() is the text of d5orbits.cpp; the orbit file written is byte-identical to that of d5orbits.
//
// usage: d5orbits_stream f_num f_den out.txt [selftest=N] [threads=T] [chunk=N] file1.above [file2.above ...]   (default chunk 2,000,000 leaves)
//
// Input lines:  "A <root> <partition> <S5> <m> <oscW> <oscM>"  (d5glue list mode)  or a bare partition of 62 characters.
// Labels (a,b), a = 1..31, b = 0,1, index 2(a-1)+b; characters 0-9a-z = block ids.
//
// G_5 = { (a,b) -> (L a, b + s(L a)) : L in GL(5,2), s an affine function F_2^5 -> F_2 },  order 9,999,360 * 64 = 639,959,040
// (linear maps, the 32 translations and the global exchange of reductions/d6-light.md, Section 3).
//
// For every input partition P the program computes a canonical image C(P) = g(P), g in G_5 (blocks renumbered in order of
// first appearance), and the set of ALL g in G_5 with g(P) = C(P) (so |Stab(P)| = size of that set).  Every g that is used is
// verified to be an element of G_5 (L linear and bijective, s affine) and the image is recomputed from g, so each output
// representative is certainly an image of an input partition under G_5: merging can never lose an orbit.
// (That C is a canonical form, i.e. two partitions of one orbit get the same C, is what makes the count "orbits"; it is tested
// by the self-test with random elements of G_5 and by a brute-force stabiliser count.  If it failed, the output would contain
// an orbit twice, which the use of the list allows.)
//
// Canonical form, by recursion on the level d (5, 4, 3):  level 3: minimum of the image strings over all 2688 elements of G_3.
// Level d: for a hyperplane T_w let r_w be the restriction in fixed local coordinates and v_w = its exact Phi_(d-1) value;
// among the hyperplanes with the largest v_w take those whose canonical restriction C_(d-1)(r_w) is smallest (= C*); C_d(P) is
// the smallest image g(P) over all g in G_d that map such a T_w onto the hyperplane {top bit = 0} with g(P) restricted to it
// equal to C*.  These g are: (extension of gamma) followed by a kernel element, gamma running over all elements of G_(d-1)
// with gamma(r_w) = C* and the kernel over the 2^(d-1)*2 elements of G_d fixing every label of {top bit = 0}.
//
// Exact values: Phi_5 = S5/2^m, omega_5 = Wt/(4*2^m) (Wt = sum over the 2^(m-1) sign classes of min_w range(T(x)+T(x+w))),
// 13440*H_5 = 3360 + (1680/31)*Phi_5,  K = 13440*H_5 - (141/62)*omega_5 = 3360 + (13440*S5 - 141*Wt)/(248*2^m).
// They are recomputed here (plain integer code, independent of d5glue) for every orbit and compared with the values given
// for every input leaf of that orbit.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint8_t u8; typedef uint64_t u64; typedef __int128 i128;
static void fatal(const char *m) { fprintf(stderr, "FATAL: %s\n", m); exit(3); }
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static inline int IDX(int a, int b) { return 2 * (a - 1) + b; }
static int dec(char c) { if (c >= '0' && c <= '9') return c - '0'; if (c >= 'a' && c <= 'z') return c - 'a' + 10; return -1; }
static char enc(int v) { return v < 10 ? (char)('0' + v) : (char)('a' + v - 10); }

struct G { u8 vm[32]; u8 sg[32]; };   // (a,b) -> (vm[a], b ^ sg[vm[a]]);  vm linear bijection of F_2^d, sg affine
static bool isGroupElement(int d, const G &g) {
    int N = 1 << d; if (g.vm[0] != 0) return false; u8 seen[32] = {0};
    for (int a = 0; a < N; a++) { if (g.vm[a] >= N || seen[g.vm[a]]) return false; seen[g.vm[a]] = 1; }
    for (int a = 0; a < N; a++) for (int b = 0; b < N; b++) { if (g.vm[a ^ b] != (g.vm[a] ^ g.vm[b])) return false; if ((g.sg[a ^ b] ^ g.sg[a] ^ g.sg[b] ^ g.sg[0]) != 0) return false; }
    for (int a = 0; a < N; a++) if (g.sg[a] > 1) return false;
    return true;
}
typedef vector<u8> Part;   // block id per label
static void rgs(Part &p) { int ren[64]; for (int i = 0; i < 64; i++) ren[i] = -1; int nx = 0; for (auto &x : p) { if (ren[x] < 0) ren[x] = nx++; x = (u8)ren[x]; } }
static Part applyG(int d, const G &g, const Part &p) {
    int N = 1 << d; Part q(p.size());
    for (int a = 1; a < N; a++) for (int b = 0; b < 2; b++) { int a2 = g.vm[a]; q[IDX(a2, b ^ g.sg[a2])] = p[IDX(a, b)]; }
    rgs(q); return q;
}
static int nblocks(const Part &p) { int m = 0; for (u8 x : p) m = max(m, x + 1); return m; }
// S = sum over the 2^(m-1) sign classes of (max_x T - min_x T),  T(x) = sum_k eps_k sum_{labels in block k} chi;  Phi_d = S/2^m.
// With Wt != nullptr (level 5 only): *Wt = sum over the sign classes of min_w range_x (T(x) + T(x^w)).
static u64 sweep(int d, const Part &p, u64 *Wt) {
    int N = 1 << d, m = nblocks(p); if (m > 40) fatal("too many blocks");
    vector<array<int, 32>> ub(m); for (auto &u : ub) u.fill(0);
    for (int a = 1; a < N; a++) for (int b = 0; b < 2; b++) { int k = p[IDX(a, b)]; for (int x = 0; x < N; x++) ub[k][x] += (par(a & x) ^ b) ? 1 : -1; }
    int T[32]; for (int x = 0; x < N; x++) { T[x] = 0; for (int k = 0; k < m; k++) T[x] += ub[k][x]; }
    u64 S = 0, W = 0, n = (u64)1 << (m - 1), gray = 0;
    for (u64 i = 0; i < n; i++) {
        if (i) { int k = __builtin_ctzll(i); gray ^= (u64)1 << k; int sgn = (gray >> k & 1) ? -2 : 2; for (int x = 0; x < N; x++) T[x] += sgn * ub[k][x]; }
        int mx = INT_MIN, mn = INT_MAX; for (int x = 0; x < N; x++) { mx = max(mx, T[x]); mn = min(mn, T[x]); }
        S += (u64)(mx - mn);
        if (Wt) { int best = INT_MAX; for (int w = 1; w < N; w++) { int vx = INT_MIN, vn = INT_MAX; for (int x = 0; x < N; x++) { int v = T[x] + T[x ^ w]; vx = max(vx, v); vn = min(vn, v); } best = min(best, vx - vn); } W += (u64)best; }
    }
    if (Wt) *Wt = W;
    return S;
}
// local coordinates of the hyperplane T_w = {a : a.w = 0} of F_2^d: inv[j] = vector of T_w with local index j (linear in j), v0 not in T_w
struct Hyp { u8 inv[16]; u8 loc[32]; int v0; };
static Hyp HY[6][32];
static void initHyp() {
    for (int d = 2; d <= 5; d++) for (int w = 1; w < (1 << d); w++) { Hyp &h = HY[d][w]; int N = 1 << d; vector<int> basis; u8 span[32] = {0}; span[0] = 1;
        for (int a = 1; a < N && (int)basis.size() < d - 1; a++) { if (par(a & w) || span[a]) continue; basis.push_back(a); for (int x = 0; x < N; x++) if (span[x] == 1) span[x ^ a] = 2; for (int x = 0; x < N; x++) if (span[x]) span[x] = 1; }
        if ((int)basis.size() != d - 1) fatal("hyperplane basis");
        memset(h.loc, 255, sizeof h.loc);
        for (int j = 0; j < (1 << (d - 1)); j++) { int a = 0; for (int i = 0; i < d - 1; i++) if (j >> i & 1) a ^= basis[i]; h.inv[j] = (u8)a; h.loc[a] = (u8)j; }
        h.v0 = 1; while (!par(h.v0 & w)) h.v0++; }
}
static vector<G> G3;   // all 2688 elements of G_3
static void initG3() {
    for (int c0 = 1; c0 < 8; c0++) for (int c1 = 1; c1 < 8; c1++) for (int c2 = 1; c2 < 8; c2++) { G g; memset(&g, 0, sizeof g); bool ok = true;
        for (int a = 0; a < 8; a++) { int r = 0; if (a & 1) r ^= c0; if (a & 2) r ^= c1; if (a & 4) r ^= c2; g.vm[a] = (u8)r; if (a && !r) ok = false; }
        if (!ok) continue;
        for (int c = 0; c < 8; c++) for (int s = 0; s < 2; s++) { for (int a = 0; a < 8; a++) g.sg[a] = (u8)(par(c & a) ^ s); if (!isGroupElement(3, g)) fatal("G_3 element"); G3.push_back(g); } }
    if (G3.size() != 2688) fatal("|G_3|");
}
struct Canon { Part c; vector<G> gs; };   // canonical image and all group elements producing it
static map<Part, Canon> cache4; static long cacheHits = 0, cacheMiss = 0;
static Canon canon(int d, const Part &p);
static Canon canon3(const Part &p) {
    Canon r; bool first = true;
    for (const G &g : G3) { Part q = applyG(3, g, p); if (first || q < r.c) { r.c = q; r.gs.clear(); r.gs.push_back(g); first = false; } else if (q == r.c) r.gs.push_back(g); }
    return r;
}
static Canon canonCached(int d, const Part &p) {
    if (d == 3) return canon3(p);
    if (d != 4) return canon(d, p);
    bool have = false; Canon r;
    #pragma omp critical(cache)
    { auto it = cache4.find(p); if (it != cache4.end()) { r = it->second; have = true; cacheHits++; } }
    if (have) return r;
    r = canon(4, p);
    #pragma omp critical(cache)
    { cacheMiss++; if (cache4.size() < 200000) cache4.emplace(p, r); }
    return r;
}
static Canon canon(int d, const Part &p) {
    int N = 1 << d, n1 = 2 * ((1 << (d - 1)) - 1), top = 1 << (d - 1);
    // restrictions and their values
    vector<Part> rs(N); vector<u64> val(N, 0); u64 best = 0;
    for (int w = 1; w < N; w++) { const Hyp &h = HY[d][w]; Part r(n1); for (int j = 1; j < top; j++) for (int b = 0; b < 2; b++) r[IDX(j, b)] = p[IDX(h.inv[j], b)]; rgs(r);
        int mw = nblocks(r); val[w] = sweep(d - 1, r, nullptr) << (n1 - mw); best = max(best, val[w]); rs[w] = r; }
    vector<int> ws; vector<Canon> cs; Part cstar; bool first = true;
    for (int w = 1; w < N; w++) if (val[w] == best) { Canon c = canonCached(d - 1, rs[w]); if (first || c.c < cstar) { cstar = c.c; first = false; } ws.push_back(w); cs.push_back(std::move(c)); }
    Canon out; first = true;
    for (size_t i = 0; i < ws.size(); i++) { if (cs[i].c != cstar) continue; int w = ws[i]; const Hyp &h = HY[d][w];
        for (const G &gam : cs[i].gs) {
            // extension of gamma: a = inv[j] ^ t*v0  ->  gam.vm[j] | t*top ;  sign function independent of the top bit
            G e; memset(&e, 0, sizeof e);
            for (int j = 0; j < top; j++) for (int t = 0; t < 2; t++) { int a = h.inv[j] ^ (t ? h.v0 : 0); e.vm[a] = (u8)(gam.vm[j] | (t ? top : 0)); }
            for (int a2 = 0; a2 < N; a2++) e.sg[a2] = gam.sg[a2 & (top - 1)];
            for (int f = 0; f < top; f++) for (int cb = 0; cb < 2; cb++) {
                // kernel element k: (a', b') -> (a' ^ f, b' ^ cb) if a' has the top bit, identity otherwise;  g = k o e
                G g; for (int a = 0; a < N; a++) { int a1 = e.vm[a]; g.vm[a] = (u8)((a1 & top) ? (a1 ^ f) : a1); }
                for (int a2 = 0; a2 < N; a2++) { int a1 = (a2 & top) ? (a2 ^ f) : a2; g.sg[a2] = (u8)(e.sg[a1] ^ ((a2 & top) ? cb : 0)); }
                Part q = applyG(d, g, p);
                if (first || q < out.c) { out.c = q; out.gs.clear(); out.gs.push_back(g); first = false; } else if (q == out.c) out.gs.push_back(g);
            } } }
    if (first) fatal("canon: no candidate");
    for (int i = 0; i < n1; i++) if (out.c[i] != cstar[i]) fatal("canon: restriction of the canonical image is not the canonical restriction");
    for (const G &g : out.gs) { if (!isGroupElement(d, g)) fatal("canon: map is not a group element"); if (applyG(d, g, p) != out.c) fatal("canon: image mismatch"); }
    return out;
}
// brute-force stabiliser order in G_5 (all 9,999,360 linear maps, 64 affine sign functions)
static u64 bruteStab(const Part &p0) {
    Part p = p0; rgs(p); u64 cnt = 0; int im[5];
    vector<array<int, 5>> mats;
    function<void(int, uint32_t)> rec = [&](int i, uint32_t span) { if (i == 5) { mats.push_back({im[0], im[1], im[2], im[3], im[4]}); return; }
        for (int v = 1; v < 32; v++) if (!(span >> v & 1)) { im[i] = v; uint32_t s2 = span; for (int x = 0; x < 32; x++) if (span >> x & 1) s2 |= 1u << (x ^ v); rec(i + 1, s2); } };
    rec(0, 1u);
    if (mats.size() != 9999360) fatal("|GL(5,2)|");
    #pragma omp parallel for reduction(+ : cnt) schedule(dynamic, 4096)
    for (size_t mi = 0; mi < mats.size(); mi++) { u8 vm[32]; for (int a = 0; a < 32; a++) { int r = 0; for (int i = 0; i < 5; i++) if (a >> i & 1) r ^= mats[mi][i]; vm[a] = (u8)r; }
        // quick necessary test: the pair structure {block(a,0), block(a,1)} must be preserved up to renaming; then try the 64 sign functions
        for (int c = 0; c < 32; c++) for (int s = 0; s < 2; s++) { int8_t ab[64], ba[64]; memset(ab, -1, sizeof ab); memset(ba, -1, sizeof ba); bool ok = true;
            for (int a = 1; a < 32 && ok; a++) for (int b = 0; b < 2 && ok; b++) { int a2 = vm[a]; int x = p[IDX(a, b)], y = p[IDX(a2, b ^ par(c & a2) ^ s)]; if (ab[x] < 0 && ba[y] < 0) { ab[x] = (int8_t)y; ba[y] = (int8_t)x; } else if (ab[x] != y || ba[y] != x) ok = false; }
            if (ok) cnt++; } }
    return cnt;
}
struct Leaf { Part p; bool hasVal; u64 S5, m, oscW, oscM; };
// Streaming variant of d5orbits: the leaves are read and reduced in chunks, so the memory is that of the orbits and of one
// chunk, not of all leaves.  The canonical form, the group checks, the exact values, the comparison of the engine values of
// every leaf with the recomputed values of its orbit, the order and the format of the output file are those of d5orbits.cpp
// (the functions above are unchanged); the orbit file is byte-identical to the one d5orbits writes for the same input.
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: d5orbits_stream f_num f_den out.txt [selftest=N] [threads=T] [chunk=N] files...\n"); return 1; }
    long long FN = atoll(argv[1]), FD = atoll(argv[2]); string outp = argv[3]; int selfN = 0; vector<string> files; size_t CHUNK = 2000000;
    for (int i = 4; i < argc; i++) { if (!strncmp(argv[i], "selftest=", 9)) selfN = atoi(argv[i] + 9); else if (!strncmp(argv[i], "threads=", 8)) omp_set_num_threads(atoi(argv[i] + 8)); else if (!strncmp(argv[i], "chunk=", 6)) CHUNK = (size_t)atoll(argv[i] + 6); else files.push_back(argv[i]); }
    if (FD < 1) fatal("f_den"); if (CHUNK < 1) fatal("chunk");
    initHyp(); initG3();
    struct Orb { u64 stab; u64 S5, Wt; int m; size_t nleaves; }; map<Part, Orb> orbs;
    const u64 GORD = 639959040ULL;
    size_t nleaves = 0, withVal = 0, ncanon = 0, nchunks = 0; double tcanon = 0;
    vector<Leaf> leaves;
    auto process = [&]() {
        if (leaves.empty()) return;
        nchunks++;
        // identical leaves (same block string) of the chunk need only one canonicalisation
        vector<size_t> order(leaves.size()); iota(order.begin(), order.end(), 0); sort(order.begin(), order.end(), [&](size_t a, size_t b) { return leaves[a].p < leaves[b].p; });
        vector<size_t> uniq; for (size_t i = 0; i < order.size(); i++) if (i == 0 || leaves[order[i]].p != leaves[order[i - 1]].p) uniq.push_back(order[i]);
        vector<int> grp(leaves.size()); { int gidx = -1; for (size_t i = 0; i < order.size(); i++) { if (i == 0 || leaves[order[i]].p != leaves[order[i - 1]].p) gidx++; grp[order[i]] = gidx; } }
        vector<Part> can(uniq.size()); vector<u64> stab(uniq.size());
        double t0 = omp_get_wtime();
        #pragma omp parallel for schedule(dynamic, 16)
        for (size_t i = 0; i < uniq.size(); i++) { Canon c = canon(5, leaves[uniq[i]].p); can[i] = c.c; stab[i] = c.gs.size(); }
        tcanon += omp_get_wtime() - t0; ncanon += uniq.size();
        // orbits met for the first time: exact values from the representative
        vector<pair<Part, Orb *>> fresh;
        for (size_t i = 0; i < uniq.size(); i++) { auto it = orbs.find(can[i]); if (it == orbs.end()) { Orb o; o.stab = stab[i]; o.nleaves = 0; o.S5 = o.Wt = 0; o.m = 0; auto ins = orbs.emplace(can[i], o); fresh.push_back({can[i], &ins.first->second}); } else if (it->second.stab != stab[i]) fatal("stabiliser orders differ within an orbit"); }
        #pragma omp parallel for schedule(dynamic, 4)
        for (size_t i = 0; i < fresh.size(); i++) { Orb &o = *fresh[i].second; u64 Wt; o.S5 = sweep(5, fresh[i].first, &Wt); o.Wt = Wt; o.m = nblocks(fresh[i].first); if (GORD % o.stab) fatal("stabiliser order does not divide |G_5|"); }
        // every input leaf: values given by the engine must equal the recomputed values of its orbit (both are invariants)
        for (size_t i = 0; i < leaves.size(); i++) { const Part &c = can[grp[i]]; Orb &o = orbs[c]; o.nleaves++;
            if (leaves[i].hasVal) { withVal++; const Leaf &L = leaves[i];
                if ((i128)L.S5 << o.m != (i128)o.S5 << L.m) fatal("Phi_5 given for a leaf differs from the recomputed value of its orbit");
                if (((i128)L.oscW * 4) << o.m != ((i128)o.Wt * 16) << L.oscM) fatal("omega_5 given for a leaf differs from the recomputed value of its orbit"); } }
        nleaves += leaves.size(); leaves.clear();
        fprintf(stderr, "chunk %zu: %zu leaves read so far, %zu orbits, %.1f s in canonical forms\n", nchunks, nleaves, orbs.size(), tcanon);
    };
    for (auto &fn : files) { ifstream in(fn); if (!in) fatal("cannot open input"); string line;
        while (getline(in, line)) { if (line.empty() || line[0] == '#') continue; istringstream ss(line); string t0; ss >> t0; Leaf L; L.hasVal = false; string ps;
            if (t0 == "A") { long root; ss >> root >> ps >> L.S5 >> L.m >> L.oscW >> L.oscM; if (!ss) fatal("bad A line"); L.hasVal = true; } else ps = t0;
            if (ps.size() != 62) fatal("partition must have 62 characters");
            L.p.resize(62); for (int c = 0; c < 62; c++) { int v = dec(ps[c]); if (v < 0) fatal("bad character"); L.p[c] = (u8)v; }
            for (int a = 1; a < 32; a++) if (L.p[IDX(a, 0)] == L.p[IDX(a, 1)]) fatal("input partition is not pair-free");
            rgs(L.p); leaves.push_back(L); if (leaves.size() >= CHUNK) process(); } }
    process();
    fprintf(stderr, "read %zu leaves from %zu files in %zu chunks; canonical forms of %zu block strings in %.1f s (level-4 cache: %ld hits, %ld misses)\n", nleaves, files.size(), nchunks, ncanon, tcanon, cacheHits, cacheMiss);
    vector<pair<Part, Orb *>> ol; for (auto &kv : orbs) ol.push_back({kv.first, &kv.second});
    // output, sorted by K descending
    auto Knum = [&](const Orb &o) { return (i128)13440 * o.S5 - (i128)141 * o.Wt; };   // K = 3360 + Knum/(248*2^m)
    auto Kval = [&](const Orb &o) { return 3360.0 + (double)Knum(o) / 248.0 / (double)((u64)1 << o.m); };
    sort(ol.begin(), ol.end(), [&](const pair<Part, Orb *> &a, const pair<Part, Orb *> &b) { i128 l = Knum(*a.second) << b.second->m, r = Knum(*b.second) << a.second->m; if (l != r) return l > r; return a.first < b.first; });
    FILE *fo = fopen(outp.c_str(), "w"); if (!fo) fatal("cannot open output");
    fprintf(fo, "# d5orbits: orbits under G_5 (order 639959040) of the input leaves; f = %lld/%lld\n# columns: representative  S5  m  Wt  |Stab|  orbit_size  input_leaves  13440*H_5  omega_5  K   (Phi_5 = S5/2^m, omega_5 = Wt/(4*2^m), K = 3360 + (13440*S5 - 141*Wt)/(248*2^m))\n", FN, FD);
    size_t above = 0, notAbove = 0; i128 labelled = 0;
    map<long long, array<double, 2>> krange; map<long long, size_t> hcount; map<long long, i128> hlab;
    for (auto &pr : ol) { const Orb &o = *pr.second; double H = 3360.0 + 1680.0 / 31.0 * (double)o.S5 / (double)((u64)1 << o.m), om = (double)o.Wt / 4.0 / (double)((u64)1 << o.m), K = Kval(o);
        bool ab = Knum(o) * FD > ((i128)(FN - 3360 * FD) * 248) << o.m;
        if (ab) above++; else notAbove++;
        if (ab) { labelled += GORD / o.stab; long long hk = llround(H * 1e6); hcount[hk]++; hlab[hk] += GORD / o.stab; if (!krange.count(hk)) krange[hk] = {K, K}; krange[hk][0] = min(krange[hk][0], K); krange[hk][1] = max(krange[hk][1], K); }
        for (int c = 0; c < 62; c++) fputc(enc(pr.first[c]), fo);
        fprintf(fo, " %llu %d %llu %llu %llu %zu %.6f %.6f %.6f%s\n", (unsigned long long)o.S5, o.m, (unsigned long long)o.Wt, (unsigned long long)o.stab, (unsigned long long)(GORD / o.stab), o.nleaves, H, om, K, ab ? "" : " NOT_ABOVE_f"); }
    fclose(fo);
    printf("input: %zu leaves (%zu with values from the engine, all equal to the recomputed values; canonical forms computed for %zu block strings, distinct within chunks of %zu leaves)\n", nleaves, withVal, ncanon, CHUNK);
    printf("orbits under G_5: %zu, of which %zu with K > f = %lld/%lld and %zu not above f\n", ol.size(), above, FN, FD, notAbove);
    for (auto it = hcount.rbegin(); it != hcount.rend(); ++it) printf("  level 13440*H_5 = %.6f : %zu orbits, %s labelled partitions, K from %.6f to %.6f\n", (double)it->first / 1e6, it->second, to_string((unsigned long long)hlab[it->first]).c_str(), krange[it->first][0], krange[it->first][1]);
    printf("total above f: %zu orbits, %s labelled partitions\n", above, to_string((unsigned long long)labelled).c_str());
    if (selfN > 0) {
        // (1) random elements of G_5 must not change the canonical form; (2) brute-force stabiliser order for the first orbits
        mt19937_64 rng(12345); long tests = 0; int nb = 0;
        for (size_t i = 0; i < ol.size(); i++) { if ((int)i >= selfN && i % 97 != 0) continue;
            for (int rep = 0; rep < 8; rep++) { G g; memset(&g, 0, sizeof g);
                for (;;) { int im[5]; for (int j = 0; j < 5; j++) im[j] = 1 + (int)(rng() % 31); bool ok = true; u8 seen[32] = {0}; for (int a = 0; a < 32; a++) { int r = 0; for (int j = 0; j < 5; j++) if (a >> j & 1) r ^= im[j]; g.vm[a] = (u8)r; if (a && (!r || seen[r])) ok = false; seen[r] = 1; } if (ok) break; }
                int c = (int)(rng() % 32), s = (int)(rng() % 2); for (int a = 0; a < 32; a++) g.sg[a] = (u8)(par(c & a) ^ s);
                if (!isGroupElement(5, g)) fatal("selftest: random element");
                Part q = applyG(5, g, ol[i].first); Canon cq = canon(5, q);
                if (cq.c != ol[i].first || cq.gs.size() != ol[i].second->stab) fatal("selftest: canonical form is not invariant under G_5");
                tests++; }
            if (nb < selfN) { u64 bs = bruteStab(ol[i].first); if (bs != ol[i].second->stab) { fprintf(stderr, "orbit %zu: brute force %llu, canon %llu\n", i, (unsigned long long)bs, (unsigned long long)ol[i].second->stab); fatal("selftest: stabiliser order differs from brute force"); } nb++; } }
        printf("selftest: %ld random images re-canonicalised to the same representative with the same stabiliser order; %d stabiliser orders confirmed by brute force over all of G_5\n", tests, nb);
    }
    printf("D5ORBITS OK\n");
    return 0;
}
