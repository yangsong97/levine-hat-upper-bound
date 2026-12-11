// etest.cpp : the test of kind E for level-5 partitions.  Structure agent; own code.
// A partition passes if there are a direction d and a bit c (the point hyperplane {x : d.x = c}) such that
//   (1) for every direction a not in {0, d} and b = 0, 1 the labels (a, b) and (a + d, b + c) lie in one block (they agree on the hyperplane), and
//   (2) the partition of the 30 classes {(a,b), (a+d,b+c)}, read as a level-4 partition through an affine identification of the hyperplane
//       with F_2^4, is an image of Q4* = 010123020404030515150525454535 under the level-4 group (161,280 images; the choice of the identification is irrelevant).
// Nothing is required of the two labels of the direction d.
// usage: etest IN [OUT] | etest selftest      IN: one partition per line, first token = 62 characters (block ids 0-9a-z, label order 2(a-1)+b)
// OUT line: E|NOTE  partition  [d=.. c=.. sub=XY]   X, Y in {o (own block), c (a block with class labels), p (the two sub-labels share a block without class labels)}
#include <bits/stdc++.h>
using namespace std;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const char *Q4S = "010123020404030515150525454535";
static unordered_set<string> orbit;
static string norm30(const string &s) { string o(30, 0); int ren[64]; for (int i = 0; i < 64; i++) ren[i] = -1; int n = 0; for (int i = 0; i < 30; i++) { int &r = ren[(int)s[i]]; if (r < 0) r = n++; o[i] = (char)('0' + r); } return o; }
static void build_orbit() {
    vector<array<int, 30>> gens;
    auto add = [&](function<int(int)> phi, int ex) { int inv[16]; for (int x = 0; x < 16; x++) inv[phi(x)] = x; array<int, 30> pm;
        for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) { auto f = [&](int y) { return par(a & inv[y]) ^ b ^ ex; }; int b2 = f(0), a2 = 0; for (int k = 0; k < 4; k++) a2 |= (f(1 << k) ^ b2) << k; pm[2 * (a - 1) + b] = 2 * (a2 - 1) + b2; }
        gens.push_back(pm); };
    for (int t = 1; t < 16; t <<= 1) add([t](int x) { return x ^ t; }, 0);
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) if (i != j) add([i, j](int x) { return x ^ ((x >> j & 1) << i); }, 0);
    add([](int x) { return x; }, 1);
    string s0(30, 0); for (int i = 0; i < 30; i++) s0[i] = (char)(Q4S[i] - '0' + 40); s0 = norm30(s0);
    vector<string> q; q.push_back(s0); orbit.insert(s0);
    for (size_t i = 0; i < q.size(); i++) { string s = q[i]; for (auto &pm : gens) { string t(30, 0); for (int k = 0; k < 30; k++) t[pm[k]] = s[k]; t = norm30(t); if (orbit.insert(t).second) q.push_back(t); } }
    if (orbit.size() != 161280) { fprintf(stderr, "FATAL: orbit of Q4* has %zu elements\n", orbit.size()); exit(3); }
}
static bool test(const string &s, int &dd, int &cc, string &sub) {
    int c[62]; for (int i = 0; i < 62; i++) c[i] = isdigit(s[i]) ? s[i] - '0' : s[i] - 'a' + 10;
    for (int d = 1; d < 32; d++) for (int e = 0; e < 2; e++) {
        bool ok = true;
        for (int a = 1; a < 32 && ok; a++) { if (a == d) continue; for (int b = 0; b < 2; b++) if (c[2 * (a - 1) + b] != c[2 * ((a ^ d) - 1) + (b ^ e)]) { ok = false; break; } }
        if (!ok) continue;
        vector<int> W; for (int w = 1; w < 32; w++) { if (par(d & w)) continue; bool dep = false; int span[16], ns = 1; span[0] = 0; for (int q : W) { for (int z = 0; z < ns; z++) span[ns + z] = span[z] ^ q; ns *= 2; } for (int z = 0; z < ns; z++) if (span[z] == w) dep = true; if (!dep) W.push_back(w); if (W.size() == 4) break; }
        int x0 = 0; if (e) for (int x = 1; x < 32; x++) if (par(d & x)) { x0 = x; break; }
        string q4(30, 0); bool set_[30] = {0};
        for (int a = 1; a < 32; a++) { if (a == d) continue; int a4 = 0; for (int i = 0; i < 4; i++) a4 |= par(a & W[i]) << i; for (int b = 0; b < 2; b++) { int k = 2 * (a4 - 1) + (par(a & x0) ^ b); q4[k] = (char)(c[2 * (a - 1) + b] + 40); set_[k] = true; } }
        for (int k = 0; k < 30; k++) if (!set_[k]) { fprintf(stderr, "FATAL: identification\n"); exit(3); }
        if (!orbit.count(norm30(q4))) continue;
        dd = d; cc = e; int s0 = c[2 * (d - 1)], s1 = c[2 * (d - 1) + 1]; bool cl0 = false, cl1 = false;
        for (int i = 0; i < 62; i++) { if (i / 2 + 1 == d) continue; if (c[i] == s0) cl0 = true; if (c[i] == s1) cl1 = true; }
        sub = ""; sub += cl0 ? 'c' : (s0 == s1 ? 'p' : 'o'); sub += cl1 ? 'c' : (s0 == s1 ? 'p' : 'o'); return true;
    }
    return false;
}
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: etest IN [OUT] | etest selftest\n"); return 2; }
    build_orbit();
    if (string(argv[1]) == "selftest") {
        // the 43 pair-free placements of the two sub-labels over Q4* (doubled), then images under random maps of G_5; a top-blind partition must fail
        mt19937 rng(7); int bad = 0, n = 0;
        for (int i = 0; i <= 6; i++) for (int j = 0; j <= 6; j++) { if (i == j && i < 6) continue; int bi = i, bj = j; if (i == 6 && j == 6) { bi = 6; bj = 7; }
            int c5[62]; for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) c5[2 * (a - 1) + b] = (a & 15) ? Q4S[2 * ((a & 15) - 1) + b] - '0' : (b ? bj : bi);
            for (int rep = 0; rep < 20; rep++) {
                int col[5]; for (;;) { for (int k = 0; k < 5; k++) col[k] = 1 + rng() % 31; bool seen[32] = {0}; bool ok = true; for (int x = 0; x < 32; x++) { int r = 0; for (int k = 0; k < 5; k++) if (x >> k & 1) r ^= col[k]; if (seen[r]) ok = false; seen[r] = true; } if (ok) break; }
                int t = rng() % 32, ex = rng() & 1, g[32], gi[32]; for (int x = 0; x < 32; x++) { int r = 0; for (int k = 0; k < 5; k++) if (x >> k & 1) r ^= col[k]; g[x] = r ^ t; } for (int x = 0; x < 32; x++) gi[g[x]] = x;
                string s(62, '0');
                for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { auto f = [&](int y) { return par(a & gi[y]) ^ b ^ ex; }; int b2 = f(0), a2 = 0; for (int k = 0; k < 5; k++) a2 |= (f(1 << k) ^ b2) << k; s[2 * (a2 - 1) + b2] = (char)('0' + c5[2 * (a - 1) + b]); }
                int d, cc; string sub; n++; if (!test(s, d, cc, sub)) bad++;
            } }
        string top(62, '0'); for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { int t = a >> 3; top[2 * (a - 1) + b] = t == 0 ? (char)('3' + (a % 7 > 3 ? 1 : 0) + b * 2) : (t == 1 ? (b ? '0' : '1') : (t == 2 ? (b ? '1' : '2') : (b ? '0' : '2'))); }
        int d, cc; string sub; bool tp = test(top, d, cc, sub);
        printf("selftest: %d images of the 43 placements, %d not recognised; a top-blind partition recognised as E: %d\n", n, bad, (int)tp);
        return (bad || tp) ? 1 : 0;
    }
    ifstream in(argv[1]); FILE *fo = argc > 2 ? fopen(argv[2], "w") : nullptr; string l; long nE = 0, nN = 0; map<string, long> subs;
    while (getline(in, l)) { if (l.empty() || l[0] == '#') continue; string s = l.substr(0, l.find(' ')); if (s.size() != 62) continue; int d, c; string sub;
        if (test(s, d, c, sub)) { nE++; subs[sub]++; if (fo) fprintf(fo, "E %s d=%d c=%d sub=%s\n", s.c_str(), d, c, sub.c_str()); } else { nN++; if (fo) fprintf(fo, "NOTE %s\n", s.c_str()); } }
    if (fo) fclose(fo);
    printf("E TEST: %ld partitions: E %ld, not E %ld; sub-labels:", nE + nN, nE, nN); for (auto &kv : subs) printf(" %s:%ld", kv.first.c_str(), kv.second); printf("\n");
    return 0;
}
