// rulecheck.cpp : is "member of B* for a system" a property of the pattern?  For the reference pattern pi_0 (level 5):
// all systems (p; f1,f2,f3; eps) whose four label sets {Y_0..Y_3} equal those of (0;4,8,16;0) as a set are listed, and for each
// the mixture rule is compared with the reference rule: same mixture labels, and for every mixture label the same unordered pair of
// allowed blocks (given by their label sets).  Also: number of systems per pattern over all 1,666,560 systems.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64;
static inline int par(int x) { return __builtin_parity((unsigned)x); }
static const int YT[8][2] = {{-1, -1}, {0, 1}, {-2, -2}, {2, 3}, {0, 2}, {1, 2}, {1, 3}, {0, 3}};
struct Sys { u64 Y[4], M[2]; };
static Sys mk(int p, int f1, int f2, int f3, int eps) { Sys s; memset(&s, 0, sizeof s);
    for (int a = 1; a < 32; a++) { int al = par(a & f1) | (par(a & f2) << 1) | (par(a & f3) << 2); if (!al) continue; for (int b = 0; b < 2; b++) { int c = par(a & p) ^ b ^ eps; u64 bit = 1ull << (2 * (a - 1) + b); if (al == 2) s.M[c] |= bit; else s.Y[YT[al][c]] |= bit; } } return s; }
int main() {
    Sys R = mk(0, 4, 8, 16, 0); array<u64, 4> rk = {R.Y[0], R.Y[1], R.Y[2], R.Y[3]}; sort(rk.begin(), rk.end());
    map<array<u64, 4>, int> cnt; long nsys = 0, same = 0, ruleBad = 0;
    for (int p = 0; p < 32; p++) for (int f1 = 1; f1 < 32; f1++) for (int f2 = 1; f2 < 32; f2++) { if (f2 == f1) continue; for (int f3 = 1; f3 < 32; f3++) { if (f3 == f1 || f3 == f2 || f3 == (f1 ^ f2)) continue;
        for (int eps = 0; eps < 2; eps++) { Sys s = mk(p, f1, f2, f3, eps); nsys++; array<u64, 4> k = {s.Y[0], s.Y[1], s.Y[2], s.Y[3]}; sort(k.begin(), k.end()); cnt[k]++;
            if (k != rk) continue; same++;
            bool ok = (s.M[0] | s.M[1]) == (R.M[0] | R.M[1]);
            for (int l = 0; l < 62 && ok; l++) { u64 bit = 1ull << l; int c = (s.M[0] & bit) ? 0 : (s.M[1] & bit) ? 1 : -1; if (c < 0) continue; int c0 = (R.M[0] & bit) ? 0 : 1;
                u64 a1 = s.Y[c], a2 = s.Y[c + 2], b1 = R.Y[c0], b2 = R.Y[c0 + 2]; if (!((a1 == b1 && a2 == b2) || (a1 == b2 && a2 == b1))) ok = false; }
            if (!ok) ruleBad++;
            printf("system (%d; %d,%d,%d; %d) has the pattern pi_0; mixture rule %s\n", p, f1, f2, f3, eps, ok ? "identical" : "DIFFERENT"); } } }
    map<int, long> hist; for (auto &kv : cnt) hist[kv.second]++;
    printf("systems %ld, patterns %zu; systems per pattern:", nsys, cnt.size()); for (auto &kv : hist) printf(" %d systems: %ld patterns;", kv.first, kv.second); printf("\n");
    printf("systems with the pattern pi_0: %ld; with a different mixture rule: %ld\n%s\n", same, ruleBad, ruleBad == 0 && same == 8 ? "RULECHECK OK" : "RULECHECK FAILED");
    return ruleBad ? 1 : 0;
}
