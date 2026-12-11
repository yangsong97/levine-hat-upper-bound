// komega.cpp : exact Phi_5 and omega_5 of complete d=5 partitions (structure agent; own code, plain integers).
// input lines:  Ns c_0 ... c_61   (block id per label, label index 2(a-1)+b, a = 1..31)
// output lines: Ns S5 m Wt pairfree      Phi_5 = S5/2^m,  omega_5 = Wt/(4*2^m),
//   S5 = sum over the 2^(m-1) sign classes of (max_x T - min_x T),  Wt = sum over the sign classes of min_{t != 0} range_x (T(x) + T(x+t)),
//   T(x) = sum_k eps_k sum_{labels (a,b) in block k} (+1 if a.x + b = 1, else -1).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: komega in out\n"); return 1; }
    vector<string> lines; { ifstream in(argv[1]); string l; while (getline(in, l)) if (!l.empty()) lines.push_back(l); }
    vector<string> out(lines.size());
    #pragma omp parallel for schedule(dynamic, 64)
    for (size_t li = 0; li < lines.size(); li++) {
        istringstream ss(lines[li]); long long ns; ss >> ns; int c[62], ren[256]; for (int i = 0; i < 256; i++) ren[i] = -1; int m = 0;
        for (int i = 0; i < 62; i++) { int v; ss >> v; if (ren[v] < 0) ren[v] = m++; c[i] = ren[v]; }
        bool pf = true; for (int a = 0; a < 31; a++) if (c[2 * a] == c[2 * a + 1]) pf = false;
        vector<array<short, 32>> ub(m); for (auto &u : ub) u.fill(0);
        for (int a = 1; a < 32; a++) for (int b = 0; b < 2; b++) { int k = c[2 * (a - 1) + b]; for (int x = 0; x < 32; x++) ub[k][x] += ((__builtin_parity(a & x) ^ b) ? 1 : -1); }
        short T[32]; for (int x = 0; x < 32; x++) { T[x] = 0; for (int k = 0; k < m; k++) T[x] += ub[k][x]; }
        unsigned long long S = 0, W = 0, n = 1ULL << (m - 1), gray = 0;
        for (unsigned long long i = 0; i < n; i++) {
            if (i) { int k = __builtin_ctzll(i); gray ^= 1ULL << k; if (gray >> k & 1) { for (int x = 0; x < 32; x++) T[x] -= 2 * ub[k][x]; } else { for (int x = 0; x < 32; x++) T[x] += 2 * ub[k][x]; } }
            short mx = T[0], mn = T[0]; for (int x = 1; x < 32; x++) { mx = max(mx, T[x]); mn = min(mn, T[x]); }
            S += (unsigned long long)(mx - mn);
            int best = INT_MAX;
            for (int t = 1; t < 32 && best > 0; t++) { short vx = SHRT_MIN, vn = SHRT_MAX; for (int x = 0; x < 32; x++) { short v = T[x] + T[x ^ t]; vx = max(vx, v); vn = min(vn, v); } best = min(best, (int)(vx - vn)); }
            W += (unsigned long long)best;
        }
        char buf[128]; snprintf(buf, sizeof buf, "%lld %llu %d %llu %d", ns, S, m, W, (int)pf); out[li] = buf;
    }
    FILE *fo = fopen(argv[2], "w"); for (auto &s : out) fprintf(fo, "%s\n", s.c_str()); fclose(fo);
    return 0;
}
