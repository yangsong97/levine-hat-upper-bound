// pkinds.cpp : the tests of the kinds of level-5 partitions, programmed from Part A of structure/paper-kinds.md (the definitions proposed for the paper)
// and from nothing else.  It shares no code with kind_test, qbar_test, etest, ftest.
//   pkinds FILE            per line of FILE (a block string of 62 characters): "T Q D E F string", T, Q, D, E in {0,1}, F in {0,1,2}
//   pkinds values          13440*H and omega of the partitions Q4*, F1, F2 printed on the page, as integers S, S' (see the output)
#include <bits/stdc++.h>
using namespace std;
static inline int dot(int a, int x) { return __builtin_parity(a & x); }
static inline int L(int a, int b) { return 2 * (a - 1) + b; }          // position of the label (a,b) in a block string (A.0)
typedef array<int, 62> Part;
static const char *Q4S = "010123020404030515150525454535";
static const char *F1S = "01012304141404012526011404041402121303707171701505061671707071";
static const char *F2S = "01012304141404012526011404041402070703247474340705060774546474";
// ---------------- A.1 planes, classes, tops
// class of a class label for (p,u,v): (alpha,beta,gamma); number 2*type+gamma with type 0,1,2 for (alpha,beta) = (1,0),(0,1),(1,1); -1 for a sub-label
static inline int classOf(int a, int b, int p, int u, int v) {
    int al = dot(a, u), be = dot(a, v); if (!al && !be) return -1;
    int ty = al && !be ? 0 : (!al && be ? 1 : 2); return 2 * ty + (dot(a, p) ^ b);
}
static vector<array<int, 6>> tops;      // tops[k][class] = number of the pair of the class
static void mkTops() {                  // all partitions of the six classes into three pairs, the two classes of each pair of different types
    array<int, 6> pr; pr.fill(-1);
    function<void(int)> rec = [&](int np) {
        int i = 0; while (i < 6 && pr[i] >= 0) i++;
        if (i == 6) { tops.push_back(pr); return; }
        for (int j = i + 1; j < 6; j++) if (pr[j] < 0 && j / 2 != i / 2) { pr[i] = pr[j] = np; rec(np + 1); pr[i] = pr[j] = -1; }
    };
    rec(0);
}
// ---------------- A.2 top-blind
static bool topBlind(const Part &Q) {
    for (int u = 1; u < 32; u++) for (int v = u + 1; v < 32; v++) for (int p = 0; p < 32; p++) {
        int blk[6]; for (int c = 0; c < 6; c++) blk[c] = -1; bool ok = true;
        for (int a = 1; a < 32 && ok; a++) for (int b = 0; b < 2; b++) {
            int c = classOf(a, b, p, u, v); if (c < 0) continue;
            if (blk[c] < 0) blk[c] = Q[L(a, b)]; else if (blk[c] != Q[L(a, b)]) { ok = false; break; }      // (i)
        }
        if (!ok) continue;
        for (auto &t : tops) {                                                                                 // (ii)
            bool good = true;
            for (int c = 0; c < 6 && good; c++) for (int e = c + 1; e < 6; e++) if ((blk[c] == blk[e]) != (t[c] == t[e])) { good = false; break; }
            if (good) return true;
        }
    }
    return false;
}
// ---------------- A.4 kind D
static bool kindD(const Part &Q) {
    for (int u = 1; u < 32; u++) for (int v = u + 1; v < 32; v++) for (int p = 0; p < 32; p++) {
        int cl[62];
        for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) cl[L(a, b)] = classOf(a, b, p, u, v);
        for (auto &t : tops) {
            // (D1), (D2) for some class label l  <=>  two pairs lie in one block each, the third pair has 15 labels in one block X and one label l elsewhere,
            // and the three blocks are different
            int X[3], dev = 0; bool ok = true;
            for (int k = 0; k < 3 && ok; k++) {
                int cnt[62]; memset(cnt, 0, sizeof cnt); int n = 0;
                for (int x = 0; x < 62; x++) if (cl[x] >= 0 && t[cl[x]] == k) { cnt[Q[x]]++; n++; }
                if (n != 16) { ok = false; break; }
                int best = -1; for (int q = 0; q < 62; q++) if (cnt[q] >= 15) best = q;
                if (best < 0) { ok = false; break; }
                X[k] = best; dev += 16 - cnt[best];
            }
            if (ok && dev == 1 && X[0] != X[1] && X[0] != X[2] && X[1] != X[2]) return true;
        }
    }
    return false;
}
// ---------------- A.3 the Q-bar test
static bool qbar(const Part &Q) {
    static const int Y[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};   // Y[alpha][c] = j with class (alpha,c) in Y_j; -1 sub-label; -2 mixture label
    for (int f1 = 1; f1 < 32; f1++) for (int f2 = 1; f2 < 32; f2++) { if (f2 == f1) continue;
        for (int f3 = 1; f3 < 32; f3++) { if (f3 == f1 || f3 == f2 || f3 == (f1 ^ f2)) continue;
            int al[32]; for (int a = 1; a < 32; a++) al[a] = dot(a, f1) + 2 * dot(a, f2) + 4 * dot(a, f3);
            for (int p = 0; p < 32; p++) for (int eps = 0; eps < 2; eps++) {
                int B[4] = {-1, -1, -1, -1}; bool ok = true;
                for (int a = 1; a < 32 && ok; a++) for (int b = 0; b < 2; b++) {
                    int c = dot(a, p) ^ b ^ eps, j = Y[al[a]][c]; if (j < 0) continue;
                    if (B[j] < 0) B[j] = Q[L(a, b)]; else if (B[j] != Q[L(a, b)]) { ok = false; break; }           // (Q1)
                }
                if (!ok) continue;
                if (B[0] == B[1] || B[0] == B[2] || B[0] == B[3] || B[1] == B[2] || B[1] == B[3] || B[2] == B[3]) continue;   // four different blocks
                for (int a = 1; a < 32 && ok; a++) if (al[a] == 2) for (int b = 0; b < 2; b++) {                      // (Q2) mixture rule
                    int c = dot(a, p) ^ b ^ eps, q = Q[L(a, b)];
                    if (c == 0 ? (q != B[0] && q != B[2]) : (q != B[1] && q != B[3])) { ok = false; break; }
                }
                if (ok) return true;
            }
        }
    }
    return false;
}
// ---------------- A.5 kind E
static unordered_set<string> imgQ4;     // the images of Q4* under G_4 (exchange included), as block strings with the blocks numbered in the order of first occurrence
static string norm(const vector<int> &v) { int ren[64]; memset(ren, -1, sizeof ren); int n = 0; string s(v.size(), '?'); for (size_t i = 0; i < v.size(); i++) { if (ren[v[i]] < 0) ren[v[i]] = n++; s[i] = (char)('0' + ren[v[i]]); } return s; }
static void mkImages() {
    int q[30]; for (int i = 0; i < 30; i++) q[i] = Q4S[i] - '0';
    for (int b1 = 1; b1 < 16; b1++) for (int b2 = 1; b2 < 16; b2++) for (int b3 = 1; b3 < 16; b3++) for (int b4 = 1; b4 < 16; b4++) {
        int im[16]; bool inj = true; im[0] = 0;
        for (int a = 1; a < 16; a++) { im[a] = ((a & 1) ? b1 : 0) ^ ((a & 2) ? b2 : 0) ^ ((a & 4) ? b3 : 0) ^ ((a & 8) ? b4 : 0); if (!im[a]) { inj = false; break; } }
        if (!inj) continue;                                           // B in GL(4,2)
        for (int t = 0; t < 16; t++) for (int e = 0; e < 2; e++) {
            vector<int> r(30);
            for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) r[L(im[a], b ^ dot(a, t) ^ e)] = q[L(a, b)];     // (a,b) -> (Ba, b + a.t + e)
            imgQ4.insert(norm(r));
        }
    }
}
static bool kindE(const Part &Q) {
    for (int d = 1; d < 32; d++) for (int c = 0; c < 2; c++) {
        bool ok = true;
        for (int a = 1; a < 32 && ok; a++) if (a != d) for (int b = 0; b < 2; b++) if (Q[L(a, b)] != Q[L(a ^ d, b ^ c)]) { ok = false; break; }   // (E1)
        if (!ok) continue;
        int e[4], n = 0, span[16], ns = 1; span[0] = 0;                // a basis of {x : d.x = 0}
        for (int x = 1; x < 32 && n < 4; x++) { if (dot(d, x)) continue; bool in = false; for (int i = 0; i < ns; i++) if (span[i] == x) in = true; if (in) continue; e[n++] = x; for (int i = 0; i < ns; i++) span[ns + i] = span[i] ^ x; ns *= 2; }
        int x0 = 0; if (c) { x0 = 1; while (!dot(d, x0)) x0++; }       // a point of Pi
        vector<int> r(30, -1);                                         // iota(y) = x0 + sum y_i e_i ; the label (a,b) restricted to Pi and read through iota
        for (int a = 1; a < 32; a++) if (a != d) for (int b = 0; b < 2; b++) {
            int a4 = dot(a, e[0]) | (dot(a, e[1]) << 1) | (dot(a, e[2]) << 2) | (dot(a, e[3]) << 3), b4 = dot(a, x0) ^ b;
            r[L(a4, b4)] = Q[L(a, b)];
        }
        // "two level-4 labels in one block iff their classes lie in one block of Q": the block numbers of Q are taken over, so this is the partition r
        if (imgQ4.count(norm(r))) return true;                         // (E2)
    }
    return false;
}
// ---------------- A.6 kinds F1, F2 : Q is the image of F_a under some (a,b) -> (Ba, b + a.t + e)
static Part FP[2];
static bool imageOf(const Part &F, const Part &Q) {
    int szF[62] = {0}, szQ[62] = {0}; for (int x = 0; x < 62; x++) { szF[F[x]]++; szQ[Q[x]]++; }
    { vector<int> a, b; for (int i = 0; i < 62; i++) { if (szF[i]) a.push_back(szF[i]); if (szQ[i]) b.push_back(szQ[i]); } sort(a.begin(), a.end()); sort(b.begin(), b.end()); if (a != b) return false; }
    // necessary: the direction Ba of Q carries blocks of the same two sizes as the direction a of F
    auto sig = [&](const Part &P, const int *sz, int a) { int s = sz[P[L(a, 0)]], t = sz[P[L(a, 1)]]; return min(s, t) * 100 + max(s, t); };
    int sF[32], sQ[32]; for (int a = 1; a < 32; a++) { sF[a] = sig(F, szF, a); sQ[a] = sig(Q, szQ, a); }
    int im[32]; im[0] = 0;
    function<bool(int)> rec = [&](int k) -> bool {                    // images of the basis vectors 1, 2, 4, 8, 16
        if (k == 5) {
            for (int t = 0; t < 32; t++) for (int e = 0; e < 2; e++) {
                int f2q[62], q2f[62]; memset(f2q, -1, sizeof f2q); memset(q2f, -1, sizeof q2f); bool ok = true;
                for (int a = 1; a < 32 && ok; a++) for (int b = 0; b < 2; b++) {
                    int fb = F[L(a, b)], qb = Q[L(im[a], b ^ dot(a, t) ^ e)];
                    if (f2q[fb] < 0 && q2f[qb] < 0) { f2q[fb] = qb; q2f[qb] = fb; } else if (f2q[fb] != qb || q2f[qb] != fb) { ok = false; break; }
                }
                if (ok) return true;
            }
            return false;
        }
        int bit = 1 << k;
        for (int y = 1; y < 32; y++) {
            bool ok = true;
            for (int a = 0; a < bit && ok; a++) { int z = im[a] ^ y; if (z == 0 || sQ[z] != sF[a | bit]) ok = false; }
            if (!ok) continue;
            for (int a = 0; a < bit; a++) im[a | bit] = im[a] ^ y;
            if (rec(k + 1)) return true;
        }
        return false;
    };
    return rec(0);
}
// ---------------- values (A.0): S = sum over the keep patterns of max_x #(kept labels covering x); S' = sum over the keep patterns of min_T osc_T
static void values(const char *s, int d) {
    int n = 2 * ((1 << d) - 1), m = 1 << d; vector<int> q(n); int k = 0; for (int i = 0; i < n; i++) { q[i] = s[i] - '0'; k = max(k, q[i] + 1); }
    long S = 0, S2 = 0; bool pf = true; for (int a = 1; a < m; a++) if (q[L(a, 0)] == q[L(a, 1)]) pf = false;
    for (int z = 0; z < (1 << k); z++) {
        int mx = 0; for (int x = 0; x < m; x++) { int c = 0; for (int a = 1; a < m; a++) for (int b = 0; b < 2; b++) if (((z >> q[L(a, b)]) & 1) && (dot(a, x) ^ b)) c++; mx = max(mx, c); }
        S += mx;
        int mn = 1 << 30;
        for (int w = 1; w < m; w++) { int lo = 1 << 30, hi = -1; for (int x = 0; x < m; x++) { int c = 0; for (int a = 1; a < m; a++) if (!dot(a, w)) for (int b = 0; b < 2; b++) if (((z >> q[L(a, b)]) & 1) && (dot(a, x) ^ b)) c++; lo = min(lo, c); hi = max(hi, c); } mn = min(mn, hi - lo); }
        S2 += mn;
    }
    vector<int> sz(k, 0); for (int i = 0; i < n; i++) sz[q[i]]++;
    printf("level %d string %s : blocks %d, sizes", d, s, k); for (int i = 0; i < k; i++) printf(" %d", sz[i]);
    printf(", pair-free %d, keep patterns %d, S = %ld, S' = %ld   (H = S / (n * 2^k), n = %d; omega = S' / 2^k)\n", (int)pf, 1 << k, S, S2, n);
}
int main(int argc, char **argv) {
    mkTops(); mkImages();
    for (int x = 0; x < 62; x++) { FP[0][x] = F1S[x] - '0'; FP[1][x] = F2S[x] - '0'; }
    fprintf(stderr, "tops: %zu ; images of Q4* under G_4: %zu\n", tops.size(), imgQ4.size());
    if (argc > 1 && string(argv[1]) == "values") { values(Q4S, 4); values(F1S, 5); values(F2S, 5); printf("tops %zu, images of Q4* %zu, F2 an image of F1: %d, F1 of F1: %d\n", tops.size(), imgQ4.size(), (int)imageOf(FP[0], FP[1]), (int)imageOf(FP[0], FP[0])); return 0; }
    vector<string> in; { ifstream f(argv[1]); string l; while (f >> l) in.push_back(l); }
    vector<string> out(in.size());
    #pragma omp parallel for schedule(dynamic, 4)
    for (size_t i = 0; i < in.size(); i++) {
        const string &s = in[i]; if (s.size() != 62) { out[i] = "BAD " + s; continue; }
        Part Q; int ren[128]; memset(ren, -1, sizeof ren); int n = 0;
        for (int x = 0; x < 62; x++) { int &r = ren[(int)s[x]]; if (r < 0) r = n++; Q[x] = r; }
        int T = topBlind(Q), q = qbar(Q), D = kindD(Q), E = kindE(Q), F = imageOf(FP[0], Q) ? 1 : (imageOf(FP[1], Q) ? 2 : 0);
        char buf[200]; snprintf(buf, sizeof buf, "%d %d %d %d %d %s", T, q, D, E, F, s.c_str()); out[i] = buf;
    }
    for (auto &o : out) puts(o.c_str());
    return 0;
}
