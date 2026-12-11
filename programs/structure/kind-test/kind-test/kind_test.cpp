// kind_test.cpp : classifies level-5 partitions as TOP (top-blind), QBAR (member of B*), D (top-blind up to one free class label)
// or NONE.  Structure agent; own code.  The Q-bar part is the text of qbar_test.cpp (structure/qbar-test.zip).
//
// Build:  g++ -O2 -fopenmp -std=c++17 -o kind_test kind_test.cpp
// Use:    ./kind_test IN [OUT]     IN: one partition per line; the first token of 62 characters 0-9a-z is the partition (label (a,b),
//                                  a = 1..31, b = 0,1, at index 2(a-1)+b; character = block id).  Empty lines and lines starting with '#'
//                                  are skipped.
//         ./kind_test selftest
// Output, one line per partition:
//   <KIND> <partition> nT=<n> nD=<n> nB=<n> [plane=<4 points> label=<a>,<b> to=<in|out>]
//     nT = number of planes (of the 1,240) for which the partition is top-blind; nD = number of planes for which it is of kind D with a
//     free label that is NOT in its home block; nB = number of Q-bar patterns for which it is a member of B*.
//     KIND = TOP if nT > 0; else QBAR if nB > 0; else D if nD > 0; else NONE.
//     For nD > 0 (first such plane): the four points of the plane, the free label, and whether the free label lies in one of the three
//     blocks of the top ("in") or in another block ("out").
//   Last line of standard output: summary; exit status 0 iff no partition is of kind NONE (2 = input not understood).
//
// Definitions.  A plane is a set {p, p+u, p+v, p+u+v} of points of F_2^5.  The trace of a label (a,b) on the plane is the 4-bit vector of
// its values a.x + b at the four points.  The 48 labels with a trace of weight 2 are the class labels; they fall into 6 classes of 8 labels
// (one per trace); two classes are of the same type if their traces are complementary.  A top is a division of the 6 classes into 3 pairs
// of classes of different types (8 tops).
//   top-blind for (plane, top): for each pair of the top its 16 labels lie in one block, and the three blocks are different.
//   kind D for (plane, top, l), l a class label: the same for the 47 class labels other than l (nothing is asked of l).
// For a given plane the top, and for kind D the label l, are determined by the partition (every class has at least 7 of its 8 labels in
// its block).  nD counts the planes for which the partition is of kind D for some (top, l) but not top-blind.
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
// ---------------------------------------------------------------- planes
static vector<array<int, 4>> PL; static vector<array<array<int, 8>, 6>> CL;     // CL[plane][class][k] = label index
static const int T6[6] = {3, 5, 6, 9, 10, 12};
static void buildPlanes() { set<array<int, 4>> S;
    for (int p = 0; p < 32; p++) for (int u = 1; u < 32; u++) for (int v = 1; v < 32; v++) { if (u == v) continue; array<int, 4> q = {p, p ^ u, p ^ v, p ^ u ^ v}; sort(q.begin(), q.end()); S.insert(q); }
    if (S.size() != 1240) { fprintf(stderr, "FATAL: plane count\n"); exit(3); }
    for (auto &q : S) { PL.push_back(q); array<array<int, 8>, 6> C; int cnt[6] = {0, 0, 0, 0, 0, 0}, blind = 0;
        for (int l = 0; l < 62; l++) { int a = l / 2 + 1, b = l & 1, t = 0; for (int j = 0; j < 4; j++) if ((par(a & q[j]) ^ b) == 1) t |= 1 << j;
            if (t == 0 || t == 15) { blind++; continue; } int k = 0; for (; k < 6; k++) if (T6[k] == t) break; if (k == 6 || cnt[k] == 8) { fprintf(stderr, "FATAL: trace\n"); exit(3); } C[k][cnt[k]++] = l; }
        if (blind != 14) { fprintf(stderr, "FATAL: blind labels\n"); exit(3); } for (int k = 0; k < 6; k++) if (cnt[k] != 8) { fprintf(stderr, "FATAL: class size\n"); exit(3); }
        CL.push_back(C); } }
// state of a plane: 0 = neither, 1 = top-blind, 2 = kind D and not top-blind (free label *lab, *in = it lies in one of the three blocks)
static int planeState(const int *c, int i, int *lab, int *in) {
    int maj[6], dev = 0, devLab = -1;
    for (int k = 0; k < 6; k++) { const array<int, 8> &L = CL[i][k]; int x = c[L[0]], y = c[L[1]], z = c[L[2]]; int m = (x == y || x == z) ? x : (y == z ? y : -1); if (m < 0) return 0;
        for (int j = 0; j < 8; j++) if (c[L[j]] != m) { if (++dev > 1) return 0; devLab = L[j]; } maj[k] = m; }
    // the six majority blocks: exactly three different blocks, two classes each, of different types (traces not complementary)
    for (int k = 0; k < 6; k++) { int n = 0, other = -1; for (int j = 0; j < 6; j++) if (maj[j] == maj[k]) { n++; if (j != k) other = j; } if (n != 2) return 0; if (T6[k] + T6[other] == 15) return 0; }
    if (dev == 0) return 1;
    *lab = devLab; *in = 0; for (int k = 0; k < 6; k++) if (c[devLab] == maj[k]) *in = 1;
    return 2; }
// ---------------------------------------------------------------- Q-bar (text of qbar_test.cpp)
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
                else { const Pat &O = pats[it->second];
                    pair<u64, u64> r1[2] = {{P.M[0], P.Y[0] | P.Y[2]}, {P.M[1], P.Y[1] | P.Y[3]}}, r2[2] = {{O.M[0], O.Y[0] | O.Y[2]}, {O.M[1], O.Y[1] | O.Y[3]}};
                    sort(r1, r1 + 2); sort(r2, r2 + 2); if (r1[0] != r2[0] || r1[1] != r2[1]) { fprintf(stderr, "FATAL: mixture rule not determined by the pattern\n"); exit(3); } } } } }
    if (nsys != 1666560 || pats.size() != 208320) { fprintf(stderr, "FATAL: unexpected counts of systems or patterns\n"); exit(3); }
}
static long countB(const int *c) {
    u64 BM[64]; memset(BM, 0, sizeof BM); for (int i = 0; i < 62; i++) BM[c[i]] |= 1ULL << i; long nB = 0;
    for (size_t pi = 0; pi < pats.size(); pi++) { const Pat &P = pats[pi]; int bl[4]; bool ok = true;
        for (int j = 0; j < 4 && ok; j++) { bl[j] = c[__builtin_ctzll(P.Y[j])]; if (P.Y[j] & ~BM[bl[j]]) ok = false; }
        if (!ok) continue;
        if (bl[0] == bl[1] || bl[0] == bl[2] || bl[0] == bl[3] || bl[1] == bl[2] || bl[1] == bl[3] || bl[2] == bl[3]) continue;
        if (!(P.M[0] & ~(BM[bl[0]] | BM[bl[2]])) && !(P.M[1] & ~(BM[bl[1]] | BM[bl[3]]))) nB++; }
    return nB; }
// ---------------------------------------------------------------- driver
struct Res { int nT = 0, nD = 0; long nB = 0; int plane = -1, lab = -1, in = 0; };
static Res classify(const int *c) { Res r; for (int i = 0; i < 1240; i++) { int lab = -1, in = 0; int s = planeState(c, i, &lab, &in); if (s == 1) r.nT++; else if (s == 2) { if (r.nD == 0) { r.plane = i; r.lab = lab; r.in = in; } r.nD++; } } r.nB = countB(c); return r; }
static bool parseLine(const string &l, int *c, string &tok) { istringstream ss(l); string t;
    while (ss >> t) if (t.size() == 62 && t.find_first_not_of("0123456789abcdefghijklmnopqrstuvwxyz") == string::npos) { tok = t; for (int i = 0; i < 62; i++) c[i] = (t[i] <= '9') ? t[i] - '0' : t[i] - 'a' + 10; return true; }
    return false; }
static int selftest() {
    mt19937 rng(20261112); long bad = 0, n1 = 0, n2 = 0, n3 = 0, n4 = 0;
    map<uint32_t, int> byMask; for (int l = 0; l < 62; l++) { int a = l / 2 + 1, b = l & 1; uint32_t m = 0; for (int x = 0; x < 32; x++) if ((par(a & x) ^ b) == 1) m |= 1u << x; byMask[m] = l; }
    // reference pattern: plane {0,1,2,3}; classes (alpha, beta, gamma) = (bit 0 of a, bit 1 of a, b); top {100,010},{101,110},{011,111}
    auto home = [](int l) { int a = l / 2 + 1, b = l & 1, al = a & 1, be = (a >> 1) & 1; if (!al && !be) return -1; int code = al * 4 + be * 2 + b; return (code == 4 || code == 2) ? 0 : (code == 5 || code == 6) ? 1 : 2; };
    for (int it = 0; it < 400; it++) {
        int c[62], nb = 3 + (int)(rng() % 4); for (int l = 0; l < 62; l++) { int h = home(l); c[l] = h >= 0 ? h : (int)(rng() % nb); }
        Res r = classify(c); n1++; if (r.nT < 1) bad++;
        // random image under G_5
        int A[5]; for (;;) { for (int i = 0; i < 5; i++) A[i] = (int)(rng() % 32); int rows[5]; memcpy(rows, A, sizeof rows); int rk = 0; for (int bit = 0; bit < 5; bit++) { int piv = -1; for (int i = rk; i < 5; i++) if (rows[i] >> bit & 1) { piv = i; break; } if (piv < 0) continue; swap(rows[rk], rows[piv]); for (int i = 0; i < 5; i++) if (i != rk && (rows[i] >> bit & 1)) rows[i] ^= rows[rk]; rk++; } if (rk == 5) break; }
        int t = (int)(rng() % 32), ex = (int)(rng() % 2); int pm[62];
        for (int l = 0; l < 62; l++) { int a = l / 2 + 1, b = l & 1; uint32_t m = 0; for (int x = 0; x < 32; x++) if ((par(a & x) ^ b ^ ex) == 1) { int y = t; for (int i = 0; i < 5; i++) if (x >> i & 1) y ^= A[i]; m |= 1u << y; } pm[l] = byMask.at(m); }
        int d[62]; for (int l = 0; l < 62; l++) d[pm[l]] = c[l];
        Res r2 = classify(d); n2++; if (r2.nT != r.nT || r2.nD != r.nD || r2.nB != r.nB) bad++;
        // one class label moved out of its home block: kind D for the image plane with exactly this label (and possibly top-blind for another plane)
        { int e[62]; memcpy(e, d, sizeof e); int l; do l = (int)(rng() % 62); while (home(l) < 0); int to; do to = (int)(rng() % (nb + 1)); while (to == c[l]); e[pm[l]] = to;
          int lab = -1, in = 0, found = 0; for (int i = 0; i < 1240; i++) { int s = planeState(e, i, &lab, &in); if (s == 2 && lab == pm[l]) { found++; if (in != (to < 3)) bad++; } } n3++; if (found < 1) bad++; }
        // two class labels of the reference plane moved out of their home blocks: not top-blind and not of kind D for that plane
        { int e[62]; memcpy(e, c, sizeof e); int l1, l2; do l1 = (int)(rng() % 62); while (home(l1) < 0); do l2 = (int)(rng() % 62); while (home(l2) < 0 || l2 == l1); e[l1] = (c[l1] + 1) % 3; e[l2] = (c[l2] + 2) % 3;
          int ref = -1; for (int i = 0; i < 1240; i++) if (PL[i][0] == 0 && PL[i][1] == 1 && PL[i][2] == 2 && PL[i][3] == 3) ref = i; int lab, in; n4++; if (ref < 0 || planeState(e, ref, &lab, &in) != 0) bad++; }
    }
    printf("selftest: %ld top-blind partitions in reference position (nT >= 1), %ld images under G_5 (same nT, nD, nB), %ld with one class label moved (kind D with that label, in/out correct), %ld with two class labels moved (neither, for that plane); failures %ld\n%s\n", n1, n2, n3, n4, bad, bad ? "KIND SELFTEST FAILED" : "KIND SELFTEST OK");
    return bad ? 1 : 0; }
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: kind_test IN [OUT]   |   kind_test selftest\n"); return 2; }
    buildPlanes(); buildPatterns();
    if (string(argv[1]) == "selftest") return selftest();
    vector<string> lines; { ifstream in(argv[1]); if (!in) { fprintf(stderr, "cannot open %s\n", argv[1]); return 2; } string l; while (getline(in, l)) { if (l.empty() || l[0] == '#') continue; lines.push_back(l); } }
    vector<string> out(lines.size()); vector<int> st(lines.size(), 0);     // 1 TOP, 2 QBAR, 3 D, 4 NONE, 5 no partition
    #pragma omp parallel for schedule(dynamic, 64)
    for (size_t li = 0; li < lines.size(); li++) { int c[62]; string tok; char buf[400];
        if (!parseLine(lines[li], c, tok)) { st[li] = 5; out[li] = "NOPARTITION " + lines[li].substr(0, 80); continue; }
        Res r = classify(c); int k = r.nT > 0 ? 1 : r.nB > 0 ? 2 : r.nD > 0 ? 3 : 4; st[li] = k; static const char *NM[5] = {"", "TOP", "QBAR", "D", "NONE"};
        int n = snprintf(buf, sizeof buf, "%s %s nT=%d nD=%d nB=%ld", NM[k], tok.c_str(), r.nT, r.nD, r.nB);
        if (r.nD > 0) snprintf(buf + n, sizeof buf - n, " plane=%d,%d,%d,%d label=%d,%d to=%s", PL[r.plane][0], PL[r.plane][1], PL[r.plane][2], PL[r.plane][3], r.lab / 2 + 1, r.lab & 1, r.in ? "in" : "out");
        out[li] = buf; }
    FILE *fo = argc > 2 ? fopen(argv[2], "w") : stdout; if (!fo) { fprintf(stderr, "cannot open the output file\n"); return 2; }
    for (auto &o : out) fprintf(fo, "%s\n", o.c_str()); if (fo != stdout) fclose(fo);
    long n[6] = {0}; for (int s : st) n[s]++;
    if (n[5]) { printf("KIND TEST: %ld lines without a partition of 62 characters: input not understood\n", n[5]); return 2; }
    long N = (long)lines.size(); if (N == 0) { printf("KIND TEST: no partitions in the input\n"); return 2; }
    printf("KIND TEST%s: %ld partitions: TOP %ld, QBAR %ld, D %ld, NONE %ld\n", n[4] ? "" : " PASSED", N, n[1], n[2], n[3], n[4]);
    return n[4] ? 1 : 0;
}
