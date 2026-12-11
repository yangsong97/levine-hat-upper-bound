// osctab.cpp : exact minimum oscillation table for the d=4 instance (a hyperplane of d=5).
// For S subset of {1..15} (set of singly-kept vectors a) and signs b_a:  f(y) = sum_{a in S} 1[a.y = b_a], y in F_2^4.
// mosc[S] = min over b of (max_y f - min_y f).  phi(s) = min over |S| = s of mosc[S].
#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std;
static __m128i ind[16][2]; static uint8_t mosc[1 << 15];
static inline int range8(__m128i v) {
    __m128i mx = v, mn = v;
    mx = _mm_max_epu8(mx, _mm_srli_si128(mx, 8)); mx = _mm_max_epu8(mx, _mm_srli_si128(mx, 4)); mx = _mm_max_epu8(mx, _mm_srli_si128(mx, 2)); mx = _mm_max_epu8(mx, _mm_srli_si128(mx, 1));
    mn = _mm_min_epu8(mn, _mm_srli_si128(mn, 8)); mn = _mm_min_epu8(mn, _mm_srli_si128(mn, 4)); mn = _mm_min_epu8(mn, _mm_srli_si128(mn, 2)); mn = _mm_min_epu8(mn, _mm_srli_si128(mn, 1));
    return (_mm_cvtsi128_si32(mx) & 255) - (_mm_cvtsi128_si32(mn) & 255);
}
static void rec(int a, int S, __m128i f) {
    if (a == 16) { int r = range8(f); if (r < mosc[S]) mosc[S] = (uint8_t)r; return; }
    rec(a + 1, S, f);
    rec(a + 1, S | 1 << (a - 1), _mm_add_epi8(f, ind[a][0]));
    rec(a + 1, S | 1 << (a - 1), _mm_add_epi8(f, ind[a][1]));
}
int main(int argc, char **argv) {
    for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) { uint8_t v[16]; for (int y = 0; y < 16; y++) v[y] = (__builtin_parity(a & y) == b); ind[a][b] = _mm_loadu_si128((const __m128i *)v); }
    memset(mosc, 255, sizeof mosc);
    rec(1, 0, _mm_setzero_si128());
    int phi[16], phimax[16]; for (int s = 0; s < 16; s++) { phi[s] = 99; phimax[s] = 0; }
    for (int S = 0; S < (1 << 15); S++) { int s = __builtin_popcount(S); phi[s] = min(phi[s], (int)mosc[S]); phimax[s] = max(phimax[s], (int)mosc[S]); }
    printf("s  phi(s)=min mosc  max mosc  ceil sqrt\n");
    for (int s = 0; s < 16; s++) printf("%2d %d %d %d\n", s, phi[s], phimax[s], (int)ceil(sqrt((double)s) - 1e-9));
    // monotonicity of the set table under inclusion
    long viol = 0; for (int S = 0; S < (1 << 15); S++) for (int a = 0; a < 15; a++) if (!(S >> a & 1) && mosc[S | 1 << a] < mosc[S]) viol++;
    printf("pairs (S, S+a) with mosc(S+a) < mosc(S): %ld\n", viol);
    bool mono = true; for (int s = 1; s < 16; s++) if (phi[s] < phi[s - 1]) mono = false; printf("phi nondecreasing: %s\n", mono ? "yes" : "no");
    if (argc > 1) { FILE *f = fopen(argv[1], "wb"); fwrite(mosc, 1, sizeof mosc, f); fclose(f); }
    return 0;
}
