// komega_list.cpp : exact H_5 and omega_5 for every partition of a file (lines "Ns c_0 ... c_61", label index 2(a-1)+b).
// Output per line: blk=<62 chars> blocks=k PHI=<sphi> OM=<som>   where over the C = 2^(k-1) sign classes
//   sphi = sum (max_x T - min_x T), Phi_5 = sphi/(2C), 13440 H_5 = 3360 + (1680/31) Phi_5;  som = sum min_w (range of T(x)+T(x+w)), omega_5 = som/(8C).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef long long ll;
static const int M = 32, N = 62;
static int8_t chi[N][M];
struct Res { ll sphi, som; int k; };
static Res eval(const int *asg) {
    int ren[64]; memset(ren, -1, sizeof ren); int k = 0; int vec[20][M];
    for (int l = 0; l < N; l++) { int b = asg[l]; if (ren[b] < 0) { if (k >= 20) { fprintf(stderr, "too many blocks\n"); exit(1); } ren[b] = k; memset(vec[k], 0, sizeof vec[k]); k++; } int id = ren[b]; for (int x = 0; x < M; x++) vec[id][x] += chi[l][x]; }
    ll C = 1LL << (k - 1); int T[M]; for (int x = 0; x < M; x++) { T[x] = 0; for (int i = 0; i < k; i++) T[x] += vec[i][x]; }
    ll sphi = 0, som = 0; unsigned prev = 0;
    for (ll z = 0; z < C; z++) {
        unsigned g = (unsigned)(z ^ (z >> 1));
        if (z) { unsigned diff = g ^ prev; int i = __builtin_ctz(diff) + 1; if (g & diff) for (int x = 0; x < M; x++) T[x] -= 2 * vec[i][x]; else for (int x = 0; x < M; x++) T[x] += 2 * vec[i][x]; }
        prev = g;
        int mx = INT_MIN, mn = INT_MAX; for (int x = 0; x < M; x++) { mx = max(mx, T[x]); mn = min(mn, T[x]); } sphi += mx - mn;
        int mnr = INT_MAX;
        for (int w = 1; w < M; w++) { int a = INT_MIN, b = INT_MAX; for (int x = 0; x < M; x++) { if ((x ^ w) < x) continue; int v = T[x] + T[x ^ w]; a = max(a, v); b = min(b, v); } mnr = min(mnr, a - b); if (mnr == 0) break; }
        som += mnr;
    }
    return {sphi, som, k};
}
int main(int argc, char **argv) {
    for (int l = 0; l < N; l++) { int a = l / 2 + 1, b = l & 1; for (int x = 0; x < M; x++) chi[l][x] = (__builtin_parity(a & x) ^ b) ? 1 : -1; }
    FILE *f = fopen(argv[1], "r"); if (!f) return 1;
    vector<ll> ns; vector<int> A; char buf[1024];
    while (fgets(buf, sizeof buf, f)) { char *p = buf; ns.push_back(strtoll(p, &p, 10)); for (int l = 0; l < N; l++) A.push_back((int)strtol(p, &p, 10)); }
    int n = (int)ns.size(); vector<Res> R(n);
    #pragma omp parallel for schedule(dynamic, 64)
    for (int i = 0; i < n; i++) R[i] = eval(&A[(size_t)i * N]);
    for (int i = 0; i < n; i++) { printf("%lld ", ns[i]); int ren[64]; memset(ren, -1, sizeof ren); int k = 0;
        for (int l = 0; l < N; l++) { int b = A[(size_t)i * N + l]; if (ren[b] < 0) ren[b] = k++; putchar("0123456789abcdefghijklmnopqrstuvwxyz"[ren[b]]); }
        printf(" %d %lld %lld\n", R[i].k, R[i].sphi, R[i].som); }
    return 0;
}
