// fpbound.hpp : the additive penalty bound "FP-R" of structure/pruning-bounds.md (Theorem 1) at a node of level 6, re-implemented from
// reductions/d6-code-logs.zip : pb.cpp (function nodeBound) with the same packing order and the same choice of the optimal placement types,
// so that it returns the same numbers; faster (bit masks, AVX-512), with exact integer comparison against thresholds and optional early stop.
// Node: blk[126], blk[l] < 0 for the labels of the free directions (any set of free directions). Upper bound for 13440 H_6 over all pair-free completions:
//   round 0 (no penalties, "T"): 3360 + 80 (2 sumP + nf K) / (3 K)
//   round r >= 1:                3360 + 80 N_r / (3 K W_r),   N_r = 2 W_r sumP + nf K W_r - sum_j best_j,  W_r = r (r + 1) / 2   (all integers)
// blocks are numbered in the order of their first label (label index 2(a-1)+b), z runs over the subsets of blocks (bit i = block i kept).
#include <immintrin.h>
static const int FP_MAXTHR = 8;
struct FPResult { long long bestW = 1; __int128 bestN = 0; double best = 1e18, last = 0, T = 0; int rounds = 0, bestRound = 0, k = 0, nf = 0, nC = 0; bool feasible = true, tooBig = false; long long W = 0, sumP = 0; __int128 N = 0; int first[FP_MAXTHR]; };
struct FPWork { std::vector<uint8_t> g, gam; std::vector<int8_t> sgn; std::vector<int32_t> w, u; std::vector<int> act; int freeA[64]; };
static inline int fp_par(int v) { return __builtin_popcount(v) & 1; }
// thresholds tn[i]/td[i], i < nthr: first[i] = first round whose bound is <= threshold i (0 = round 0), -1 if none within Rmax.
// stopIdx >= 0: return as soon as threshold stopIdx is reached. After the call ws.w (K x nf, index z*nf+j), ws.sgn, ws.g, ws.freeA hold the last penalty system.
// Omega = ou/ov >= 0: the thresholds are compared with beta = B - (103/186) Omega (test 4 of reductions/d6-light.md, Section 4a.3):
//   (10080 K W + 80 N) 186 ov td - 103 ou 3 K W td <= tn 3 K W 186 ov
static FPResult fpBound(const int8_t* blk, int Rmax, int nthr, const __int128* tn, const __int128* td, int stopIdx, FPWork& ws, __int128 ou = 0, __int128 ov = 1, int d = 6) {
  // d = 5: the same bound one level lower (62 labels in blk, bound 3360 + 1680 N / (31 K W) on 13440 H_5); thresholds are not used then (nthr = 0)
  typedef long long ll; FPResult o; const int M = 1 << d; const double fac = 3360.0 / (double)(2 * (M - 1)); for (int i = 0; i < FP_MAXTHR; i++) o.first[i] = -1;
  int* freeA = ws.freeA; int nf = 0; bool placed[64]; for (int a = 1; a < M; a++) { placed[a] = blk[2 * (a - 1)] >= 0; if (!placed[a]) freeA[nf++] = a; }
  int ren[256]; memset(ren, -1, sizeof ren); int k = 0; alignas(64) int8_t v[20][64];
  for (int a = 1; a < M; a++) if (placed[a]) for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; int& id = ren[(uint8_t)blk[l]]; if (id < 0) { if (k >= 16) { o.tooBig = true; return o; } id = k++; memset(v[id], 0, 64); }
    for (int x = 0; x < M; x++) v[id][x] += (b ? 1 : -1) * (fp_par(a & x) ? -1 : 1); }
  const ll K = 1LL << k; o.k = k; o.nf = nf; if (nf > 32) { o.tooBig = true; return o; }
  int cls[64]; unsigned long long csig[64]; int nC = 0; { std::map<unsigned long long, int> cm; for (int x = 0; x < M; x++) { unsigned long long s = 0; for (int j = 0; j < nf; j++) if (fp_par(freeA[j] & x)) s |= 1ULL << j; auto it = cm.find(s); if (it == cm.end()) { cm[s] = nC; csig[nC] = s; cls[x] = nC++; } else cls[x] = it->second; } }
  o.nC = nC; unsigned long long inM[64][2]; for (int j = 0; j < nf; j++) { inM[j][0] = inM[j][1] = 0; for (int c = 0; c < nC; c++) inM[j][csig[c] >> j & 1] |= 1ULL << c; }   // [0]: classes on the + side (penalised when s > 0), [1]: - side
  ws.g.assign((size_t)K * 64, 255); ws.gam.assign((size_t)K * nf + 1, 0); ws.sgn.assign((size_t)K * nf + 1, 0); ws.w.assign((size_t)K * nf + 1, 0); ws.u.assign((size_t)K * nf + 1, 0); ws.act.clear();
  ll sumP = 0; alignas(64) int8_t cur[64]; __m512i cv = _mm512_setzero_si512();
  for (ll t = 0; t < K; t++) { ll z = t ^ (t >> 1);   // Gray code
    if (t) { int bit = __builtin_ctzll(t); if (z >> bit & 1) cv = _mm512_add_epi8(cv, _mm512_load_si512((const void*)v[bit])); else cv = _mm512_sub_epi8(cv, _mm512_load_si512((const void*)v[bit])); }
    _mm512_store_si512((void*)cur, cv); int ps = -128; for (int x = 0; x < M; x++) ps = std::max(ps, (int)cur[x]); sumP += ps;
    uint8_t* gz = &ws.g[(size_t)z * 64]; unsigned long long zero = 0;
    for (int x = 0; x < M; x++) { int gp = (ps - cur[x]) >> 1; int c = cls[x]; if (gp < gz[c]) gz[c] = gp; }
    for (int c = 0; c < nC; c++) if (!gz[c]) zero |= 1ULL << c;
    bool any = false;
    for (int j = 0; j < nf; j++) { int s = 0; if (!(zero & inM[j][0])) s = 1; else if (!(zero & inM[j][1])) s = -1; if (!s) continue;
      unsigned long long m = inM[j][s > 0 ? 0 : 1]; int mn = 255; while (m) { int c = __builtin_ctzll(m); m &= m - 1; if (gz[c] < mn) mn = gz[c]; }
      ws.sgn[(size_t)z * nf + j] = s; ws.gam[(size_t)z * nf + j] = mn; any = true; }
    if (any) ws.act.push_back((int)z); }
  std::sort(ws.act.begin(), ws.act.end()); o.sumP = sumP;
  auto check = [&](__int128 N, ll W, int r) { bool stop = false; for (int i = 0; i < nthr; i++) if (o.first[i] < 0 && ((__int128)10080 * K * W + (__int128)80 * N) * 186 * ov * td[i] - (__int128)103 * ou * 3 * K * W * td[i] <= tn[i] * 3 * K * W * 186 * ov) { o.first[i] = r; } if (stopIdx >= 0 && o.first[stopIdx] >= 0) stop = true; return stop; };
  { __int128 N0 = (__int128)2 * sumP + (__int128)nf * K; o.T = 3360.0 + fac * (double)N0 / (double)K; o.best = o.last = o.T; o.N = N0; o.W = 1; o.bestRound = 0; o.bestN = N0; o.bestW = 1; if (check(N0, 1, 0) || !nf || Rmax <= 0) return o; }
  alignas(64) int32_t C[32][2][16][16]; int oType[32], oI[32], oJ[32]; ll W = 0; const int UMAX = 4 * Rmax * (Rmax + 1) / 2 + 1; const __m512i one = _mm512_set1_epi8(1);
  for (int r = 1; r <= Rmax; r++) {
    for (int z : ws.act) { const uint8_t* gm_ = &ws.gam[(size_t)z * nf]; const int8_t* sg = &ws.sgn[(size_t)z * nf]; int32_t* wz = &ws.w[(size_t)z * nf]; const int32_t* uz = &ws.u[(size_t)z * nf];
      unsigned long long key[32]; int ni = 0; for (int j = 0; j < nf; j++) if (gm_[j]) key[ni++] = ((unsigned long long)(UMAX - uz[j]) << 16) | ((unsigned long long)gm_[j] << 8) | (unsigned)j;
      if (ni > 1) std::sort(key, key + ni);
      __m512i rho = _mm512_loadu_si512((const void*)&ws.g[(size_t)z * 64]);
      for (int q = 0; q < ni; q++) { int j = key[q] & 255; unsigned long long m = inM[j][sg[j] > 0 ? 0 : 1]; __mmask64 zm = _mm512_cmpeq_epi8_mask(rho, _mm512_setzero_si512());
        if (!(zm & m)) { wz[j] += r; rho = _mm512_mask_sub_epi8(rho, (__mmask64)m, rho, one); } } }
    W += r;
    memset(C, 0, sizeof(int32_t) * (size_t)nf * 2 * 16 * 16); ll tot[32], totP[32]; for (int j = 0; j < nf; j++) tot[j] = totP[j] = 0;
    for (int z : ws.act) { const int32_t* wz = &ws.w[(size_t)z * nf]; const int8_t* sg = &ws.sgn[(size_t)z * nf];
      for (int j = 0; j < nf; j++) { int wv = wz[j]; if (!wv) continue; tot[j] += wv; if (sg[j] > 0) totP[j] += wv; int32_t (*Cj)[16] = C[j][sg[j] > 0 ? 0 : 1]; const __m512i add = _mm512_set1_epi32(wv); unsigned zz = z;
        while (zz) { int i = __builtin_ctz(zz); zz &= zz - 1; __m512i row = _mm512_load_si512((const void*)Cj[i]); _mm512_store_si512((void*)Cj[i], _mm512_mask_add_epi32(row, (__mmask16)z, row, add)); } } }
    ll sumBest = 0;
    for (int j = 0; j < nf; j++) { const int32_t (*Cp)[16] = C[j][0]; const int32_t (*Cm)[16] = C[j][1]; ll tP = totP[j], tM = tot[j] - totP[j];
      ll best = tot[j]; int bt = 3, bi = -1, bj = -1;
      for (int i = 0; i < k; i++) { ll S1p = Cp[i][i], S1m = Cm[i][i]; ll L1 = 2 * (S1p + (tM - S1m)); if (L1 < best) { best = L1; bt = 1; bi = i; } ll L2 = 2 * (S1m + (tP - S1p)); if (L2 < best) { best = L2; bt = 2; bj = i; bi = -1; } }
      for (int i = 0; i < k; i++) for (int i2 = 0; i2 < k; i2++) if (i != i2) { ll A = (ll)Cp[i][i] - Cp[i][i2], B = (ll)Cm[i2][i2] - Cm[i][i2]; ll L = 4 * (A + B); if (L < best) { best = L; bt = 0; bi = i; bj = i2; } }
      oType[j] = bt; oI[j] = bi; oJ[j] = bj; sumBest += best; }
    __int128 N = (__int128)2 * W * sumP + (__int128)nf * K * W - sumBest;
    double b = 3360.0 + fac * (double)N / ((double)K * (double)W); o.last = b; o.N = N; o.W = W; o.rounds = r; if (N * o.bestW < o.bestN * W) { o.best = b; o.bestRound = r; o.bestN = N; o.bestW = W; }
    if (check(N, W, r) || r == Rmax) break;
    for (int z : ws.act) { const int8_t* sg = &ws.sgn[(size_t)z * nf]; int32_t* uz = &ws.u[(size_t)z * nf];
      for (int j = 0; j < nf; j++) { int s = sg[j]; if (!s) continue; int add = 0;
        if (oType[j] == 0) { bool zi = z >> oI[j] & 1, zj = z >> oJ[j] & 1; if ((s > 0 && zi && !zj) || (s < 0 && !zi && zj)) add = 4 * r; }
        else if (oType[j] == 1) { bool zi = z >> oI[j] & 1; if ((s > 0 && zi) || (s < 0 && !zi)) add = 2 * r; }
        else if (oType[j] == 2) { bool zj = z >> oJ[j] & 1; if ((s < 0 && zj) || (s > 0 && !zj)) add = 2 * r; }
        else add = r;
        uz[j] += add; } } }
  // re-check of condition (F') for the last penalty system: for every z and class c, the sum of w over the directions whose penalised half contains c is <= W g(z, c)
  for (int z : ws.act) { const int32_t* wz = &ws.w[(size_t)z * nf]; const int8_t* sg = &ws.sgn[(size_t)z * nf]; const uint8_t* gz = &ws.g[(size_t)z * 64]; ll s[64]; for (int c = 0; c < nC; c++) s[c] = 0;
    for (int j = 0; j < nf; j++) if (wz[j]) { if (wz[j] < 0 || wz[j] > W) o.feasible = false; unsigned long long m = inM[j][sg[j] > 0 ? 0 : 1]; while (m) { int c = __builtin_ctzll(m); m &= m - 1; s[c] += wz[j]; } }
    for (int c = 0; c < nC; c++) if (s[c] > W * (ll)gz[c]) o.feasible = false; }
  if (!o.feasible) for (int i = 0; i < FP_MAXTHR; i++) o.first[i] = -1;
  return o;
}
