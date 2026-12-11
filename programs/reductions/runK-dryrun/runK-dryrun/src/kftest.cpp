// kftest.cpp : kind F test, written from the definition (structure/theorem-F.md, Section 1) by the reductions agent.
//   A partition Q of the 62 labels of level 5 is of kind F_a (a = 1, 2) iff Q = g(F_a) for some g in G_5, where G_5 is the group of the maps
//   (a,b) -> (B a, b + a.t + e),  B in GL(5,2), t in F_2^5, e in {0,1}   (label (a,b) = the function x -> a.x + b; index 2(a-1)+b in a block string).
//   Method: no canonical form.  (1) If the multiset of block sizes of Q is not that of F_a, Q is not an image (G_5 permutes the labels).
//   (2) Otherwise ALL 639,959,040 elements of G_5 are tried; g(F_a) = Q iff g maps every block of F_a into one block of Q of the same size
//   (then the images of the blocks are disjoint blocks of Q and cover everything).  A hit is printed with the element and checked again by applying it.
//   Usage:  kftest FILE        one partition per line (first field: 62 characters), '#' lines skipped; prints one line per candidate of step (2) and a summary
//           kftest --selftest  stabiliser orders of F_1, F_2; F_1 against F_2; random images; a partition with the block sizes of F_1 that is not an image
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <random>
using namespace std;
static const char *FSTR[2] = {"01012304141404012526011404041402121303707171701505061671707071", "01012304141404012526011404041402070703247474340705060774546474"};
struct Part { int blk[62]; int k; int size[62]; };
static bool parse(const char *s, Part &P) {
    if (strlen(s) != 62) return false;
    int id[128]; for (int i = 0; i < 128; i++) id[i] = -1;
    P.k = 0; memset(P.size, 0, sizeof P.size);
    for (int i = 0; i < 62; i++) { unsigned char c = s[i]; if (c >= 128 || !((c >= '0' && c <= '9') || (c >= 'a' && c <= 'z'))) return false; if (id[c] < 0) id[c] = P.k++; P.blk[i] = id[c]; P.size[id[c]]++; }
    return true;
}
static vector<int> sizes(const Part &P) { vector<int> v(P.size, P.size + P.k); sort(v.begin(), v.end()); return v; }
static int PAR[32];
struct Elt { int c[5]; int t, e; };
static void images(const int c[5], int img[32]) { img[0] = 0; for (int a = 1; a < 32; a++) { int low = a & -a, i = __builtin_ctz(a); img[a] = img[a ^ low] ^ c[i]; } }
static int apply_label(const int img[32], int t, int e, int l) { int a = l / 2 + 1, b = l & 1; return 2 * (img[a] - 1) + (b ^ PAR[a & t] ^ e); }
// number of g in G_5 with g(F) = Q (all of them if all = true, else stops at the first); the first one found is stored in *first
static long long search(const Part &F, const Part &Q, bool all, Elt *first) {
    int order[62]; for (int i = 0; i < 62; i++) order[i] = i;
    stable_sort(order, order + 62, [&](int x, int y) { return F.size[F.blk[x]] < F.size[F.blk[y]]; });
    int oa[62], ob[62], of[62]; for (int i = 0; i < 62; i++) { oa[i] = order[i] / 2 + 1; ob[i] = order[i] & 1; of[i] = F.blk[order[i]]; }
    long long found = 0; int c[5], img[32];
    for (c[0] = 1; c[0] < 32; c[0]++) {
        unsigned s1 = 1u | (1u << c[0]);
        for (c[1] = 1; c[1] < 32; c[1]++) { if (s1 >> c[1] & 1) continue;
            unsigned s2 = s1; for (int v = 0; v < 32; v++) if (s1 >> v & 1) s2 |= 1u << (v ^ c[1]);
            for (c[2] = 1; c[2] < 32; c[2]++) { if (s2 >> c[2] & 1) continue;
                unsigned s3 = s2; for (int v = 0; v < 32; v++) if (s2 >> v & 1) s3 |= 1u << (v ^ c[2]);
                for (c[3] = 1; c[3] < 32; c[3]++) { if (s3 >> c[3] & 1) continue;
                    unsigned s4 = s3; for (int v = 0; v < 32; v++) if (s3 >> v & 1) s4 |= 1u << (v ^ c[3]);
                    for (c[4] = 1; c[4] < 32; c[4]++) { if (s4 >> c[4] & 1) continue;
                        images(c, img);
                        for (int t = 0; t < 32; t++) for (int e = 0; e < 2; e++) {
                            int map[62]; for (int i = 0; i < F.k; i++) map[i] = -1;
                            bool ok = true;
                            for (int i = 0; i < 62 && ok; i++) {
                                int l2 = 2 * (img[oa[i]] - 1) + (ob[i] ^ PAR[oa[i] & t] ^ e), qb = Q.blk[l2], fb = of[i];
                                if (map[fb] < 0) { if (Q.size[qb] != F.size[fb]) ok = false; else map[fb] = qb; }
                                else if (map[fb] != qb) ok = false;
                            }
                            if (ok) { if (!found && first) { memcpy(first->c, c, sizeof c); first->t = t; first->e = e; } found++; if (!all) return found; }
                        }
                    }
                }
            }
        }
    }
    return found;
}
static bool check(const Part &F, const Part &Q, const Elt &g) {      // g(F) = Q, by applying g: two labels in one block of F iff their images in one block of Q
    int img[32]; images(g.c, img); int im[62]; bool seen[62] = {false};
    for (int l = 0; l < 62; l++) { im[l] = apply_label(img, g.t, g.e, l); if (im[l] < 0 || im[l] >= 62 || seen[im[l]]) return false; seen[im[l]] = true; }
    for (int x = 0; x < 62; x++) for (int y = 0; y < x; y++) if ((F.blk[x] == F.blk[y]) != (Q.blk[im[x]] == Q.blk[im[y]])) return false;
    return true;
}
int main(int argc, char **argv) {
    for (int v = 0; v < 32; v++) PAR[v] = __builtin_parity(v);
    Part F[2]; for (int a = 0; a < 2; a++) if (!parse(FSTR[a], F[a])) { fprintf(stderr, "bad F string\n"); return 2; }
    vector<int> fs[2] = {sizes(F[0]), sizes(F[1])};
    if (argc == 2 && !strcmp(argv[1], "--selftest")) {
        printf("block sizes of F_1:"); for (int x : fs[0]) printf(" %d", x); printf("; of F_2:"); for (int x : fs[1]) printf(" %d", x); printf("\n");
        long long ng = 0; { int c[5]; Part I = F[0]; (void)I; }
        for (int a = 0; a < 2; a++) { Elt g; long long n = search(F[a], F[a], true, &g); printf("elements g of G_5 with g(F_%d) = F_%d (stabiliser order): %lld\n", a + 1, a + 1, n); fflush(stdout); }
        for (int a = 0; a < 2; a++) { long long n = search(F[a], F[1 - a], true, NULL); printf("elements g with g(F_%d) = F_%d: %lld\n", a + 1, 2 - a, n); fflush(stdout); }
        mt19937 rng(20261112); int okimg = 0, tot = 0;
        for (int a = 0; a < 2; a++) for (int r = 0; r < 3; r++) {
            Elt g; for (;;) { unsigned s = 1; bool good = true; for (int i = 0; i < 5 && good; i++) { g.c[i] = 1 + rng() % 31; if (s >> g.c[i] & 1) good = false; else { unsigned s2 = s; for (int v = 0; v < 32; v++) if (s >> v & 1) s2 |= 1u << (v ^ g.c[i]); s = s2; } } if (good) break; }
            g.t = rng() % 32; g.e = rng() % 2; int img[32]; images(g.c, img);
            char q[63]; q[62] = 0; for (int l = 0; l < 62; l++) q[apply_label(img, g.t, g.e, l)] = "0123456789"[F[a].blk[l]];
            Part Q; parse(q, Q); Elt h; long long n1 = search(F[a], Q, false, &h); bool c1 = n1 && check(F[a], Q, h); long long n2 = search(F[1 - a], Q, false, NULL);
            printf("random image %s of F_%d: found as F_%d: %s (checked by applying the element: %s); found as F_%d: %s\n", q, a + 1, a + 1, n1 ? "yes" : "NO", c1 ? "yes" : "NO", 2 - a, n2 ? "YES" : "no"); fflush(stdout);
            tot++; if (n1 && c1 && !n2) okimg++;
        }
        // a partition with the block sizes of F_1 that should not be an image: exchange one label of the block of 5 with one label of a block of 3
        Part Q = F[0]; int b5 = -1, b3 = -1; for (int i = 0; i < Q.k; i++) { if (Q.size[i] == 5) b5 = i; if (Q.size[i] == 3 && b3 < 0) b3 = i; }
        int x = -1, y = -1; for (int l = 0; l < 62; l++) { if (Q.blk[l] == b5 && x < 0) x = l; if (Q.blk[l] == b3 && y < 0) y = l; }
        swap(Q.blk[x], Q.blk[y]); long long n1 = search(F[0], Q, false, NULL), n2 = search(F[1], Q, false, NULL);
        printf("F_1 with the labels %d and %d exchanged (same block sizes): image of F_1: %s; of F_2: %s\n", x, y, n1 ? "yes" : "no", n2 ? "yes" : "no");
        printf("SELFTEST %s\n", okimg == tot ? "random images recognised with the right index" : "FAILED");
        return okimg == tot ? 0 : 1;
    }
    if (argc != 2) { fprintf(stderr, "usage: kftest FILE | kftest --selftest\n"); return 2; }
    FILE *f = fopen(argv[1], "r"); if (!f) { perror(argv[1]); return 2; }
    char line[4096]; long long n = 0, cand = 0, nF[2] = {0, 0}, bad = 0;
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        char rep[4096]; if (sscanf(line, "%s", rep) != 1) continue;
        Part Q; if (!parse(rep, Q)) { bad++; continue; }
        n++; vector<int> s = sizes(Q); bool c0 = s == fs[0], c1 = s == fs[1];
        if (!c0 && !c1) continue;
        cand++; int verdict = 0; Elt g;
        for (int a = 0; a < 2 && !verdict; a++) if ((a == 0 ? c0 : c1) && search(F[a], Q, false, &g)) { if (!check(F[a], Q, g)) { fprintf(stderr, "internal error: element does not map F to Q\n"); return 3; } verdict = a + 1; }
        if (verdict) { nF[verdict - 1]++; printf("%s verdict=F%d B_columns=%d,%d,%d,%d,%d t=%d e=%d\n", rep, verdict, g.c[0], g.c[1], g.c[2], g.c[3], g.c[4], g.t, g.e); }
        else printf("%s verdict=NOTF (block sizes of F; no element of G_5 maps F_1 or F_2 onto it)\n", rep);
        fflush(stdout);
    }
    printf("# partitions %lld; with the block sizes of F_1 or F_2 (all of G_5 searched for these): %lld; kind F_1: %lld; kind F_2: %lld; malformed lines %lld\n", n, cand, nF[0], nF[1], bad);
    return 0;
}
