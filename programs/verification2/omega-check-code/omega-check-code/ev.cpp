// Exact evaluator (integers only). Verifier 2; written from the definitions, no shared code.
// Input lines:  d  blk[0] ... blk[n-1]      (n = 2(2^d - 1), label (a,b) at index 2(a-1)+b)
// Output line:  d k NH NW2  then for w = 1..2^d-1:  k_w NH_w NW2_w   (restriction to T_w = {a : a.w = 0})
//   NH  = sum over the 2^k keep patterns of max_x c_U(x)                    -> H_d = NH / (n 2^k)
//   NW2 = sum over keep patterns of min_t [max_x - min_x of c_U(x)+c_U(x+t)] -> omega_d = NW2 / 2^(k+1)
//   (c_U(x) + c_U(x+t) = 2 c^T_U(x) + #{kept labels with a.t = 1}, T = t^perp, so max-min = 2 osc_T(U).)
// With option "-norestr" the restrictions are omitted.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
static inline int par(unsigned v) { return __builtin_parity(v); }

struct Res { int k; ull NH, NW2; };

static Res eval(int d, const vector<int>& blk) {
    int m = 1 << d, n = 2 * (m - 1);
    if ((int)blk.size() != n) { fprintf(stderr, "bad length\n"); exit(1); }
    map<int,int> id; vector<int> b(n);
    for (int i = 0; i < n; i++) { if (!id.count(blk[i])) { int s = id.size(); id[blk[i]] = s; } b[i] = id[blk[i]]; }
    int k = id.size();
    if (k > 40) { fprintf(stderr, "too many blocks\n"); exit(1); }
    vector<vector<int>> cov(k, vector<int>(m, 0));
    for (int a = 1; a < m; a++) for (int bb = 0; bb < 2; bb++) {
        int i = 2 * (a - 1) + bb;
        for (int x = 0; x < m; x++) if ((par(a & x) ^ bb) == 1) cov[b[i]][x]++;
    }
    vector<int> c(m, 0); vector<char> kept(k, 0);
    ull NH = 0, NW2 = 0, total = 1ULL << k;
    for (ull g = 0; g < total; g++) {
        if (g > 0) {
            int j = __builtin_ctzll(g);
            if (kept[j]) { for (int x = 0; x < m; x++) c[x] -= cov[j][x]; kept[j] = 0; }
            else { for (int x = 0; x < m; x++) c[x] += cov[j][x]; kept[j] = 1; }
        }
        int mx = c[0]; for (int x = 1; x < m; x++) mx = max(mx, c[x]);
        NH += mx;
        int best = INT_MAX;
        for (int t = 1; t < m; t++) {
            int hi = INT_MIN, lo = INT_MAX;
            for (int x = 0; x < m; x++) { int s = c[x] + c[x ^ t]; hi = max(hi, s); lo = min(lo, s); }
            best = min(best, hi - lo);
        }
        NW2 += best;
    }
    return {k, NH, NW2};
}

static vector<int> restrict_(int d, const vector<int>& blk, int w) {
    int m = 1 << d;
    vector<int> basis; vector<char> inspan(m, 0); inspan[0] = 1;
    for (int a = 1; a < m; a++) if (par(a & w) == 0 && !inspan[a]) {
        basis.push_back(a);
        for (int s = 0; s < m; s++) if (inspan[s] && !inspan[s ^ a]) inspan[s ^ a] = 2;
        for (int s = 0; s < m; s++) if (inspan[s] == 2) inspan[s] = 1;
    }
    if ((int)basis.size() != d - 1) { fprintf(stderr, "basis error\n"); exit(1); }
    vector<int> out;
    for (int e = 1; e < (1 << (d - 1)); e++) {
        int a = 0; for (int i = 0; i < d - 1; i++) if ((e >> i) & 1) a ^= basis[i];
        out.push_back(blk[2 * (a - 1)]); out.push_back(blk[2 * (a - 1) + 1]);
    }
    return out;
}

int main(int argc, char** argv) {
    bool norestr = (argc > 1 && string(argv[1]) == "-norestr");
    string line;
    while (getline(cin, line)) {
        if (line.empty()) continue;
        istringstream is(line); int d; is >> d; vector<int> blk; int v; while (is >> v) blk.push_back(v);
        Res r = eval(d, blk);
        printf("%d %d %llu %llu", d, r.k, r.NH, r.NW2);
        if (!norestr && d >= 2) {
            int m = 1 << d;
            for (int w = 1; w < m; w++) {
                vector<int> q = restrict_(d, blk, w);
                Res s = eval(d - 1, q);
                printf(" %d %llu %llu", s.k, s.NH, s.NW2);
            }
        }
        printf("\n"); fflush(stdout);
    }
    return 0;
}
