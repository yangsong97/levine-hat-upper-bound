// tb_node_check.cpp : reference test for "top-complete" nodes of level 5 (reductions/d6-shallow-addenda.md, Section 4.9, Lemma TB).
// Input lines: first token = 62 characters, label (a,b) (a = 1..31, b = 0,1) at index 2(a-1)+b, character = block id (0-9a-z) or '.' = free.
// Output per line: "TOPCOMPLETE p u v pairs" for every plane (given by its smallest triple p,u,v) and top for which the node is
// top-complete, or "NOT".   A node is top-complete for (plane, top) iff all 48 class labels of the plane are placed, the 8 labels of each
// of the six classes lie in one block, and two classes share a block iff they form a pair of the top (three pairs of classes of different
// types).   Option "selftest N": checks Lemma TB on random nodes (see the end of the file).   Build: g++ -O2 -o tb_node_check tb_node_check.cpp
#include <bits/stdc++.h>
using namespace std;
static inline int par(int v) { return __builtin_parity(v); }
struct Plane { int p, u, v; unsigned mask; };   // mask: bit a set iff a is a class direction
static vector<Plane> planes;
static void init() { for (int u = 1; u < 32; u++) for (int v = u + 1; v < 32; v++) { int w = u ^ v; if (w < v) continue; vector<char> done(32, 0);
        for (int p = 0; p < 32; p++) { if (done[p]) continue; done[p] = done[p ^ u] = done[p ^ v] = done[p ^ w] = 1; unsigned m = 0; for (int a = 1; a < 32; a++) if (par(a & u) || par(a & v)) m |= 1u << a; planes.push_back({p, u, v, m}); } }
    if (planes.size() != 1240) { fprintf(stderr, "plane count\n"); exit(2); } }
// blk[l] = block id or -1.  Returns true and the class blocks c[alpha|beta<<1][gamma] if the node is top-complete for the plane.
static bool topComplete(const int *blk, const Plane &pl, int c[4][2]) { memset(c, -1, sizeof(int) * 8);
    for (int a = 1; a < 32; a++) { int al = par(a & pl.u), be = par(a & pl.v); if (!al && !be) continue; int t = al | be << 1;
        for (int b = 0; b < 2; b++) { int g = blk[2 * (a - 1) + b]; if (g < 0) return false; int ga = par(a & pl.p) ^ b; if (c[t][ga] < 0) c[t][ga] = g; else if (c[t][ga] != g) return false; } }
    // (ii): two classes share a block iff they are a pair of a top: every class has exactly one partner, of another type
    for (int t = 1; t < 4; t++) for (int ga = 0; ga < 2; ga++) { int partners = 0; bool sameType = false;
            for (int t2 = 1; t2 < 4; t2++) for (int g2 = 0; g2 < 2; g2++) { if (t2 == t && g2 == ga) continue; if (c[t2][g2] == c[t][ga]) { partners++; if (t2 == t) sameType = true; } }
            if (partners != 1 || sameType) return false; }
    return true; }
static int dec(char ch) { return ch == '.' ? -1 : isdigit(ch) ? ch - '0' : ch - 'a' + 10; }
int main(int argc, char **argv) { init();
    if (argc > 1 && string(argv[1]) == "selftest") { int N = argc > 2 ? atoi(argv[2]) : 1000; mt19937 rng(12345); long okA = 0, okB = 0, bad = 0;
        for (int it = 0; it < N; it++) { const Plane &pl = planes[rng() % 1240]; int blk[62]; int c[4][2];
            // a random top: random matching of the six classes into pairs of different types
            int cls[6][2] = {{1, 0}, {1, 1}, {2, 0}, {2, 1}, {3, 0}, {3, 1}}; int id[4][2]; while (true) { int perm[6]; iota(perm, perm + 6, 0); shuffle(perm, perm + 6, rng); bool ok = true; for (int i = 0; i < 3; i++) if (cls[perm[2 * i]][0] == cls[perm[2 * i + 1]][0]) ok = false; if (!ok) continue; for (int i = 0; i < 6; i++) id[cls[perm[i]][0]][cls[perm[i]][1]] = i / 2; break; }
            for (int a = 1; a < 32; a++) { int al = par(a & pl.u), be = par(a & pl.v); for (int b = 0; b < 2; b++) blk[2 * (a - 1) + b] = (al || be) ? id[al | be << 1][par(a & pl.p) ^ b] : -1; }
            if (!topComplete(blk, pl, c)) { bad++; continue; }
            // (a) random completions (free labels into random existing or new blocks) are top-blind for the plane
            for (int rep = 0; rep < 20; rep++) { int q[62]; int nb = 3; for (int l = 0; l < 62; l++) { if (blk[l] >= 0) q[l] = blk[l]; else { int x = rng() % (nb + 1); q[l] = x; if (x == nb) nb++; } } if (topComplete(q, pl, c)) okA++; else bad++; }
            // (b) with one class label freed and every free label a singleton, the completion is top-blind for no plane
            int l0; do { l0 = rng() % 62; } while (blk[l0] < 0); int q[62]; int nb = 3; for (int l = 0; l < 62; l++) q[l] = (blk[l] >= 0 && l != l0) ? blk[l] : nb++;
            bool any = false; for (auto &p2 : planes) if (topComplete(q, p2, c)) any = true; if (!any) okB++; else bad++; }
        printf("selftest: %d random top-complete nodes; (a) %ld of %ld random completions top-blind for the plane; (b) %ld of %d nodes with one class label freed have a completion that is top-blind for no plane; failures %ld\n", N, okA, 20L * N, okB, N, bad);
        puts(bad ? "SELFTEST FAILED" : "SELFTEST OK"); return bad ? 1 : 0; }
    string line; long n = 0, tc = 0; while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue; istringstream ss(line); string s; ss >> s; if (s.size() != 62) continue; int blk[62]; unsigned placed = 0; for (int l = 0; l < 62; l++) blk[l] = dec(s[l]);
        for (int a = 1; a < 32; a++) if (blk[2 * (a - 1)] >= 0 && blk[2 * (a - 1) + 1] >= 0) placed |= 1u << a;
        n++; bool any = false; int c[4][2];
        for (auto &pl : planes) { if ((placed & pl.mask) != pl.mask) continue; if (!topComplete(blk, pl, c)) continue; any = true;
            printf("TOPCOMPLETE %d %d %d ", pl.p, pl.u, pl.v); bool used[4][2] = {{0}}; for (int t = 1; t < 4; t++) for (int ga = 0; ga < 2; ga++) { if (used[t][ga]) continue; for (int t2 = 1; t2 < 4; t2++) for (int g2 = 0; g2 < 2; g2++) if ((t2 != t) && c[t2][g2] == c[t][ga]) { printf("{%d%d%d,%d%d%d}", t & 1, t >> 1, ga, t2 & 1, t2 >> 1, g2); used[t][ga] = used[t2][g2] = true; } }
            printf("\n"); }
        if (any) tc++; else printf("NOT\n"); }
    fprintf(stderr, "nodes %ld, top-complete %ld\n", n, tc); return 0; }
