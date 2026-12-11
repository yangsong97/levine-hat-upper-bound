// ftest.cpp : the F test.  For every partition of the 62 labels of level 5 in LIST (first 62-character token of the line that consists of block characters)
// decide whether it is an image under G_5 of F1 or of F2 (the two orbits at K_5 = 37484529/7936), by a direct search for a group element:
// all B in GL(5,2), all t in F_2^5, e in {0,1}; label map (a,b) -> (B a, b + a.t + e).  No canonical form is used.
// Quick exit: the multiset of block sizes must be {16,16,8,8,5,3,3,3}.
// usage: ftest LIST OUT      output line: "F1" | "F2" | "NONE", then for F1/F2 one group element "c0 c1 c2 c3 c4 t e" with image = input, then the partition
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static inline int idx(int a, int b) { return 2 * (a - 1) + b; }
static const char *FSTR[2] = {"01012304141404012526011404041402121303707171701505061671707071", "01012304141404012526011404041402070703247474340705060774546474"};
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: ftest LIST OUT\n"); return 1; }
    vector<array<int, 5>> GL;
    for (int c0 = 1; c0 < 32; c0++) for (int c1 = 1; c1 < 32; c1++) { if (c1 == c0) continue; for (int c2 = 1; c2 < 32; c2++) { if (c2 == c0 || c2 == c1 || c2 == (c0 ^ c1)) continue;
        bool sp3[32] = {0}; for (int m = 0; m < 8; m++) sp3[((m & 1) ? c0 : 0) ^ ((m & 2) ? c1 : 0) ^ ((m & 4) ? c2 : 0)] = true;
        for (int c3 = 1; c3 < 32; c3++) { if (sp3[c3]) continue; bool sp4[32] = {0}; for (int v = 0; v < 32; v++) if (sp3[v]) { sp4[v] = true; sp4[v ^ c3] = true; }
            for (int c4 = 1; c4 < 32; c4++) if (!sp4[c4]) GL.push_back({c0, c1, c2, c3, c4}); } } }
    if (GL.size() != 9999360) { fprintf(stderr, "FATAL: GL(5,2)\n"); return 3; }
    int F[2][62]; for (int f = 0; f < 2; f++) for (int i = 0; i < 62; i++) F[f][i] = FSTR[f][i] - '0';
    ifstream in(argv[1]); FILE *fo = fopen(argv[2], "w"); string line; long n = 0, cnt[3] = {0, 0, 0};
    while (getline(in, line)) {
        string s; { istringstream ss(line); string tok; while (ss >> tok) if (tok.size() == 62 && tok.find_first_not_of("0123456789abcdefghijklmnopqrstuvwxyz") == string::npos) { s = tok; break; } }
        if (s.empty()) continue; n++;
        int q[62], ren[128]; memset(ren, -1, sizeof ren); int nb = 0; for (int i = 0; i < 62; i++) { int &r = ren[(int)s[i]]; if (r < 0) r = nb++; q[i] = r; }
        int res = -1; char el[96] = "";
        vector<int> sz(nb, 0); for (int i = 0; i < 62; i++) sz[q[i]]++; sort(sz.begin(), sz.end());
        if (nb == 8 && sz == vector<int>({3, 3, 3, 5, 8, 8, 16, 16})) {
            for (int f = 0; f < 2 && res < 0; f++) {
                volatile bool found = false;
                #pragma omp parallel for schedule(dynamic, 4096)
                for (size_t bi = 0; bi < GL.size(); bi++) {
                    if (found) continue;
                    int Ba[32]; Ba[0] = 0; for (int a = 1; a < 32; a++) { int low = __builtin_ctz(a); Ba[a] = Ba[a & (a - 1)] ^ GL[bi][low]; }
                    for (int t = 0; t < 32; t++) for (int e = 0; e < 2; e++) {
                        // image of F_f under the label map: label (a,b) of F_f goes to (B a, b + a.t + e); the image must equal the input as a partition
                        int m12[8], m21[8]; for (int i = 0; i < 8; i++) { m12[i] = -1; m21[i] = -1; } bool ok = true;
                        for (int a = 1; a < 32 && ok; a++) for (int b = 0; b < 2; b++) { int i = F[f][idx(a, b)], j = q[idx(Ba[a], b ^ par(a & t) ^ e)];
                            if (m12[i] < 0 && m21[j] < 0) { m12[i] = j; m21[j] = i; } else if (m12[i] != j || m21[j] != i) { ok = false; break; } }
                        if (!ok) continue;
                        #pragma omp critical
                        { if (!found) { found = true; snprintf(el, sizeof el, "%d %d %d %d %d %d %d", GL[bi][0], GL[bi][1], GL[bi][2], GL[bi][3], GL[bi][4], t, e); } }
                    }
                }
                if (found) res = f;
            }
        }
        cnt[res < 0 ? 2 : res]++;
        if (res < 0) fprintf(fo, "NONE %s\n", s.c_str()); else fprintf(fo, "F%d %s %s\n", res + 1, el, s.c_str());
    }
    fclose(fo); printf("partitions: %ld ; F1 %ld, F2 %ld, NONE %ld\n", n, cnt[0], cnt[1], cnt[2]); return 0;
}
