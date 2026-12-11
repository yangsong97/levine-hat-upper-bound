// qbar_test.cpp : the Q-bar test (membership in B*) for a file of level-5 partitions.  Structure agent; own code.
//
// Build:  g++ -O2 -fopenmp -std=c++17 -o qbar_test qbar_test.cpp
// Use:    ./qbar_test IN [OUT]        IN: one partition per line; the first token of 62 characters 0-9a-z of the line is the partition
//                                     (label (a,b), a = 1..31, b = 0,1, at index 2(a-1)+b; character = block id).  Lines that are empty or
//                                     start with '#' are skipped.  This reads the solvers' exceptions5.txt / orbits5.txt (first column),
//                                     .above files (third column) and plain lists of block strings.
//         ./qbar_test selftest        built-in test (members in standard position, images, violated patterns)
// Output: one line per partition to OUT (default: standard output):
//           PASS <partition> pattern=<p>,<e1>,<e2>,<e3>,<eps> nQ=<n> nB=<n> sub=<arr> mask=<m>
//           FAIL <partition> nQ=<n> nB=0 <reason>
//         and the summary as the last line of standard output:
//           QBAR TEST PASSED: N partitions, all members of B* ...     (exit status 0)
//           QBAR TEST: N partitions, k FAIL ...                       (exit status 1)
//
// Definition (structure/lift-lemma.md, Section 1; structure/bstar-orbits.zip, README).  a.x = parity(a AND x).
// A coordinate system is (p; e1,e2,e3; eps): p in 0..31, e1,e2,e3 linearly independent, eps in {0,1}.  For a label (a,b):
//   alpha = (a.e1) + 2 (a.e2) + 4 (a.e3),   c = a.p + b + eps (mod 2).
//   alpha = 0: sub-label (6 labels).  alpha = 2: mixture label of class (2,c) (8 labels).  Otherwise the label belongs to Y_j, j = YT[alpha][c]:
//   Y_0 = {(1,0),(4,0),(7,0)}, Y_1 = {(1,1),(5,0),(6,0)}, Y_2 = {(3,0),(4,1),(5,1)}, Y_3 = {(3,1),(6,1),(7,1)}   (classes (alpha,c); 12 labels each).
// The partition is Q-bar-blind for the system iff each Y_j lies in one block B_j and B_0..B_3 are four different blocks.
// It is a member of B* for the system iff moreover every label of class (2,0) lies in B_0 or B_2 and every label of class (2,1) lies in
// B_1 or B_3.  PASS iff this holds for at least one system.  The 1,666,560 systems give 208,320 different patterns {Y_0..Y_3}; the program
// checks at start-up that all systems with the same pattern have the same mixture rule (fatal otherwise), and tests one system per pattern.
//   nQ = number of patterns for which the partition is Q-bar-blind;  nB = number of patterns for which it is a member of B*;
//   pattern = the first system (in the order p, e1, e2, e3, eps increasing) for which it is a member of B*;
//   sub = blocks of the six sub-labels (3 directions in increasing order, b = 0,1): 0..3 = B_0..B_3, 4.. = other blocks in order of appearance;
//   mask (0..255): the four directions with alpha = 2 in increasing order, j = 0..3; bit 2j: the label of class (2,0) is in B_2 (not B_0);
//   bit 2j+1: the label of class (2,1) is in B_3 (not B_1).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const int YT[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};
struct Pat { u64 Y[4], M[2]; int p, e1, e2, e3, eps; };
static vector<Pat> pats;
static void buildPatterns() {
    map<array<u64, 4>, int> idx; long nsys = 0;
    for (int p = 0; p < 32; p++) for (int e1 = 1; e1 < 32; e1++) for (int e2 = 1; e2 < 32; e2++) { if (e2 == e1) continue;
        for (int e3 = 1; e3 < 32; e3++) { if (e3 == e1 || e3 == e2 || e3 == (e1 ^ e2)) continue;
            for (int eps = 0; eps < 2; eps++) { nsys++; Pat P; memset(&P, 0, sizeof P); P.p = p; P.e1 = e1; P.e2 = e2; P.e3 = e3; P.eps = eps;
                for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { int al = par(a & e1) | (par(a & e2) << 1) | (par(a & e3) << 2), c = par(a & p) ^ b ^ eps; u64 bit = 1ULL << (2 * (a - 1) + b);
                    if (al == 0) continue; if (al == 2) P.M[c] |= bit; else P.Y[YT[al][c]] |= bit; }
                array<u64, 4> key = {P.Y[0], P.Y[1], P.Y[2], P.Y[3]}; sort(key.begin(), key.end());
                auto it = idx.find(key);
                if (it == idx.end()) { idx.emplace(key, (int)pats.size()); pats.push_back(P); }
                else { const Pat &O = pats[it->second];   // the mixture rule must be the same for every system with the same pattern
                    pair<u64, u64> r1[2] = {{P.M[0], P.Y[0] | P.Y[2]}, {P.M[1], P.Y[1] | P.Y[3]}}, r2[2] = {{O.M[0], O.Y[0] | O.Y[2]}, {O.M[1], O.Y[1] | O.Y[3]}};
                    sort(r1, r1 + 2); sort(r2, r2 + 2); if (r1[0] != r2[0] || r1[1] != r2[1]) { fprintf(stderr, "FATAL: mixture rule not determined by the pattern\n"); exit(3); } } } } }
    if (nsys != 1666560 || pats.size() != 208320) { fprintf(stderr, "FATAL: unexpected counts of systems or patterns\n"); exit(3); }
    for (auto &P : pats) { for (int j = 0; j < 4; j++) if (__builtin_popcountll(P.Y[j]) != 12) exit(3); if (__builtin_popcountll(P.M[0]) != 4 || __builtin_popcountll(P.M[1]) != 4) exit(3); }
}
struct Res { long nQ = 0, nB = 0; int wit = -1; string sub; int mask = -1; };
static Res testOne(const int *c) {
    u64 BM[64]; memset(BM, 0, sizeof BM); for (int i = 0; i < 62; i++) BM[c[i]] |= 1ULL << i;
    Res r;
    for (size_t pi = 0; pi < pats.size(); pi++) { const Pat &P = pats[pi]; int bl[4]; bool ok = true;
        for (int j = 0; j < 4 && ok; j++) { bl[j] = c[__builtin_ctzll(P.Y[j])]; if (P.Y[j] & ~BM[bl[j]]) ok = false; }
        if (!ok) continue;
        if (bl[0] == bl[1] || bl[0] == bl[2] || bl[0] == bl[3] || bl[1] == bl[2] || bl[1] == bl[3] || bl[2] == bl[3]) continue;
        r.nQ++;
        bool isB = !(P.M[0] & ~(BM[bl[0]] | BM[bl[2]])) && !(P.M[1] & ~(BM[bl[1]] | BM[bl[3]]));
        if (isB) { r.nB++; if (r.wit < 0) r.wit = (int)pi; } }
    if (r.wit >= 0) { const Pat &P = pats[r.wit]; int bl[4]; for (int j = 0; j < 4; j++) bl[j] = c[__builtin_ctzll(P.Y[j])];
        int ren[64]; for (int i = 0; i < 64; i++) ren[i] = -1; for (int j = 0; j < 4; j++) ren[bl[j]] = j; int nx = 4, jd = 0; r.mask = 0;
        for (int a = 1; a < 32; a++) { int al = par(a & P.e1) | (par(a & P.e2) << 1) | (par(a & P.e3) << 2);
            if (al == 0) for (int b = 0; b < 2; b++) { int k = c[2 * (a - 1) + b]; if (ren[k] < 0) ren[k] = nx++; r.sub += "0123456789abcdefghijklmnopqrstuvwxyz"[ren[k]]; }
            if (al == 2) { for (int b = 0; b < 2; b++) { int cc = par(a & P.p) ^ b ^ P.eps; int k = c[2 * (a - 1) + b]; if (cc == 0 && k == bl[2]) r.mask |= 1 << (2 * jd); if (cc == 1 && k == bl[3]) r.mask |= 1 << (2 * jd + 1); } jd++; } } }
    return r;
}
static bool parseLine(const string &l, int *c, string &tok) { istringstream ss(l); string t;
    while (ss >> t) if (t.size() == 62 && t.find_first_not_of("0123456789abcdefghijklmnopqrstuvwxyz") == string::npos) { tok = t; for (int i = 0; i < 62; i++) c[i] = (t[i] <= '9') ? t[i] - '0' : t[i] - 'a' + 10; return true; }
    return false; }
static int selftest() {
    mt19937 rng(20261112); long bad = 0, nMember = 0, nImage = 0, nBroken = 0, nRule = 0;
    // labels as covered point sets, for the action of G_5
    map<uint32_t, int> byMask; for (int l = 0; l < 62; l++) { int a = l / 2 + 1, b = l & 1; uint32_t m = 0; for (int x = 0; x < 32; x++) if ((par(a & x) ^ b) == 1) m |= 1u << x; byMask[m] = l; }
    for (int it = 0; it < 400; it++) {
        // member in standard position (0;4,8,16;0): alpha = a >> 2, c = b
        int c[62]; int nblocks = 4 + (int)(rng() % 3);
        for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { int al = a >> 2, l = 2 * (a - 1) + b; if (al == 0) c[l] = (int)(rng() % nblocks); else if (al == 2) c[l] = b + 2 * (int)(rng() % 2); else c[l] = YT[al][b]; }
        Res r = testOne(c); nMember++; if (r.nB < 1) bad++;
        // random image under G_5: affine bijection of the points and optional exchange
        int A[5]; for (;;) { for (int i = 0; i < 5; i++) A[i] = (int)(rng() % 32); int rows[5]; memcpy(rows, A, sizeof rows); int rk = 0; for (int bit = 0; bit < 5; bit++) { int piv = -1; for (int i = rk; i < 5; i++) if (rows[i] >> bit & 1) { piv = i; break; } if (piv < 0) continue; swap(rows[rk], rows[piv]); for (int i = 0; i < 5; i++) if (i != rk && (rows[i] >> bit & 1)) rows[i] ^= rows[rk]; rk++; } if (rk == 5) break; }
        int t = (int)(rng() % 32), ex = (int)(rng() % 2); int d[62];
        for (int l = 0; l < 62; l++) { int a = l / 2 + 1, b = l & 1; uint32_t m = 0; for (int x = 0; x < 32; x++) if ((par(a & x) ^ b ^ ex) == 1) { int y = t; for (int i = 0; i < 5; i++) if (x >> i & 1) y ^= A[i]; m |= 1u << y; } d[byMask.at(m)] = c[l]; }
        Res r2 = testOne(d); nImage++; if (r2.nB != r.nB || r2.nQ != r.nQ) bad++;
        // one pattern label moved to another of the four blocks: no longer a member for that pattern; here: for no pattern
        { int e[62]; memcpy(e, c, sizeof e); int l; do l = (int)(rng() % 62); while (((l / 2 + 1) >> 2) == 0 || ((l / 2 + 1) >> 2) == 2); e[l] = (e[l] + 1 + (int)(rng() % 3)) % 4; Res r3 = testOne(e); nBroken++; if (r3.nB != 0) bad++; }
        // one mixture label against the rule (class (2,0) into B_1 or B_3): Q-bar-blind but not a member
        { int e[62]; memcpy(e, c, sizeof e); int a = 8 + (int)(rng() % 4); e[2 * (a - 1)] = 1 + 2 * (int)(rng() % 2); Res r4 = testOne(e); nRule++; if (r4.nB != 0 || r4.nQ < 1) bad++; }
    }
    printf("selftest: %ld members in standard position (all must pass), %ld random images under G_5 (same nQ and nB), %ld with one pattern label moved (must fail), %ld with one mixture label against the rule (Q-bar-blind, must fail); failures %ld\n%s\n", nMember, nImage, nBroken, nRule, bad, bad ? "QBAR SELFTEST FAILED" : "QBAR SELFTEST OK");
    return bad ? 1 : 0;
}
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: qbar_test IN [OUT]   |   qbar_test selftest\n"); return 2; }
    buildPatterns();
    if (string(argv[1]) == "selftest") return selftest();
    vector<string> lines; long skipped = 0; { ifstream in(argv[1]); if (!in) { fprintf(stderr, "cannot open %s\n", argv[1]); return 2; } string l; while (getline(in, l)) { if (l.empty() || l[0] == '#') continue; lines.push_back(l); } }
    vector<string> out(lines.size()); vector<int> st(lines.size(), 0);   // 1 pass (one pattern), 2 pass (several), 3 fail not Q-bar-blind, 4 fail rule, 5 no partition on the line
    #pragma omp parallel for schedule(dynamic, 64)
    for (size_t li = 0; li < lines.size(); li++) { int c[62]; string tok; char buf[400];
        if (!parseLine(lines[li], c, tok)) { st[li] = 5; out[li] = "NOPARTITION " + lines[li].substr(0, 80); continue; }
        Res r = testOne(c);
        if (r.nB > 0) { const Pat &P = pats[r.wit]; snprintf(buf, sizeof buf, "PASS %s pattern=%d,%d,%d,%d,%d nQ=%ld nB=%ld sub=%s mask=%d", tok.c_str(), P.p, P.e1, P.e2, P.e3, P.eps, r.nQ, r.nB, r.sub.c_str(), r.mask); st[li] = r.nB == 1 ? 1 : 2; }
        else { snprintf(buf, sizeof buf, "FAIL %s nQ=%ld nB=0 %s", tok.c_str(), r.nQ, r.nQ ? "Q-bar-blind, but the mixture rule is violated for every such pattern" : "not Q-bar-blind for any pattern"); st[li] = r.nQ ? 4 : 3; }
        out[li] = buf; }
    FILE *fo = argc > 2 ? fopen(argv[2], "w") : stdout; if (!fo) { fprintf(stderr, "cannot open the output file\n"); return 2; }
    for (auto &o : out) fprintf(fo, "%s\n", o.c_str()); if (fo != stdout) fclose(fo);
    long n[6] = {0}; for (int s : st) n[s]++; skipped = n[5]; long N = (long)lines.size() - skipped, fail = n[3] + n[4];
    if (skipped) { printf("QBAR TEST: %ld lines without a partition of 62 characters: input not understood\n", skipped); return 2; }
    if (N == 0) { printf("QBAR TEST: no partitions in the input\n"); return 2; }
    if (fail == 0) printf("QBAR TEST PASSED: %ld partitions, all members of B* (for exactly one pattern: %ld; for several patterns: %ld)\n", N, n[1], n[2]);
    else printf("QBAR TEST: %ld partitions, %ld FAIL (not Q-bar-blind for any pattern: %ld; Q-bar-blind but mixture rule violated: %ld), %ld PASS (one pattern: %ld; several: %ld)\n", N, fail, n[3], n[4], n[1] + n[2], n[1], n[2]);
    return fail ? 1 : 0;
}
