// trichotomy.cpp : exhaustion for Proposition T of reductions/d6-shallow-addenda.md (version 3, Section 4.7), written from the statement (designs agent).
// w_0 = 32, w_1 = 16. Side i: the labels (a, b) with a.w_i = 0, a partition of level 5 with point space F_2^6 / <w_i>.
// For every pair (pi_0, pi_1) of planes (1,240 x 1,240) and every pair (t_0, t_1) of tops (8 x 8):
//   the classes of pi_i are the triples (a.u_i, a.v_i, a.p_i + b) of the labels of its class directions; t_i puts the six classes into three blocks;
//   a label of G = T_32 n T_16 that is a class label on both sides identifies the block of its class on side 0 with the block of its class on side 1;
//   (t_0, t_1) is CONSISTENT if these identifications never identify two different blocks of one side.
// Types from the statement, with A_i = preimage of pi_i in F_2^6, D_i = dir(A_i):
//   (A) w_1 not in D_0, w_0 not in D_1, A_0 + <w_1> = A_1 + <w_0>;   (B) A_0 = A_1;   (T) w_1 in D_0, w_0 in D_1, D_0 != D_1, A_0 n A_1 non-empty.
// usage: trichotomy
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
static inline int dot(int a, int x) { return __builtin_popcount(a & x) & 1; }
struct Plane { int p, u, v; u64 A, D; int8_t cls[16][2]; };
static vector<array<int, 6>> tops() { vector<array<int, 6>> out;   // perfect matchings of the six classes (index 2*(2 al + be - 1) + ga) without a complementary pair; mate[]
  for (int a = 2; a < 6; a++) { vector<int> rest; for (int c = 1; c < 6; c++) if (c != a) rest.push_back(c);
    for (int j = 1; j < 4; j++) { int b = rest[0], c = rest[j]; if (b / 2 == c / 2) continue; vector<int> r2; for (int x : rest) if (x != b && x != c) r2.push_back(x); if (r2[0] / 2 == r2[1] / 2) continue;
      array<int, 6> m; m[0] = a; m[a] = 0; m[b] = c; m[c] = b; m[r2[0]] = r2[1]; m[r2[1]] = r2[0]; out.push_back(m); } }
  return out; }
int main() {
  const int W[2] = {32, 16};
  // planes of side i: points are the 6-bit vectors with the bit of w_i equal to 0 (representatives of F_2^6 / <w_i>)
  vector<Plane> PL[2];
  for (int side = 0; side < 2; side++) { int w = W[side]; vector<int> pts; for (int x = 0; x < 64; x++) if (!(x & w)) pts.push_back(x); set<array<int, 4>> seen;
    for (int u : pts) for (int v : pts) { if (!u || !v || u == v) continue; for (int p : pts) { array<int, 4> s = {p, p ^ u, p ^ v, p ^ u ^ v}; sort(s.begin(), s.end()); if (!seen.insert(s).second) continue;
      Plane P; P.p = p; P.u = u; P.v = v; P.A = 0; P.D = 0; int d[8] = {0, u, v, u ^ v, w, u ^ w, v ^ w, u ^ v ^ w}; for (int i = 0; i < 8; i++) { P.D |= 1ULL << d[i]; P.A |= 1ULL << (p ^ d[i]); }
      for (int a = 1; a < 16; a++) { int al = dot(a, u), be = dot(a, v); for (int b = 0; b < 2; b++) P.cls[a][b] = (!al && !be) ? -1 : 2 * (2 * al + be - 1) + (dot(a, p) ^ b); }
      PL[side].push_back(P); } }
    if (PL[side].size() != 1240) { fprintf(stderr, "planes of side %d: %zu\n", side, PL[side].size()); return 1; } }
  auto T = tops(); if (T.size() != 8) return 1; int blockOf[8][6];
  for (int t = 0; t < 8; t++) { int nb = 0; for (int c = 0; c < 6; c++) blockOf[t][c] = -1; for (int c = 0; c < 6; c++) if (blockOf[t][c] < 0) { blockOf[t][c] = nb; blockOf[t][T[t][c]] = nb; nb++; } if (nb != 3) return 1; }
  auto shift = [](u64 A, int w) { u64 o = 0; for (int x = 0; x < 64; x++) if (A >> x & 1) o |= 1ULL << (x ^ w); return o; };
  long long cnt[4] = {0, 0, 0, 0}, multi = 0; map<int, long long> hist[4];   // type index: 0 = A, 1 = B, 2 = T, 3 = none; histogram of the number of consistent pairs of tops
  long long detA[9] = {0}; long long t1DeterminedByT0 = 0, typeAconf = 0;
  for (auto& P0 : PL[0]) for (auto& P1 : PL[1]) {
    bool tA = !(P0.D >> 16 & 1) && !(P1.D >> 32 & 1) && (P0.A | shift(P0.A, 16)) == (P1.A | shift(P1.A, 32));
    bool tB = P0.A == P1.A;
    bool tT = (P0.D >> 16 & 1) && (P1.D >> 32 & 1) && P0.D != P1.D && (P0.A & P1.A) != 0;
    int nt = tA + tB + tT; if (nt > 1) multi++; int type = tA ? 0 : tB ? 1 : tT ? 2 : 3;
    bool S[6][6]; memset(S, 0, sizeof S); for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) { int c0 = P0.cls[a][b], c1 = P1.cls[a][b]; if (c0 >= 0 && c1 >= 0) S[c0][c1] = true; }
    int ncons = 0; bool perT0[8]; int cntT0[8];
    for (int t0 = 0; t0 < 8; t0++) { cntT0[t0] = 0; for (int t1 = 0; t1 < 8; t1++) { bool M[3][3]; memset(M, 0, sizeof M); for (int c0 = 0; c0 < 6; c0++) for (int c1 = 0; c1 < 6; c1++) if (S[c0][c1]) M[blockOf[t0][c0]][blockOf[t1][c1]] = true;
      bool ok = true; for (int i = 0; i < 3 && ok; i++) { if (M[i][0] + M[i][1] + M[i][2] > 1) ok = false; if (M[0][i] + M[1][i] + M[2][i] > 1) ok = false; }
      if (ok) { ncons++; cntT0[t0]++; } } perT0[t0] = cntT0[t0] == 1; }
    cnt[type]++; hist[type][ncons]++;
    if (type == 0) { typeAconf++; bool all1 = true; for (int t0 = 0; t0 < 8; t0++) if (!perT0[t0]) all1 = false; if (all1) t1DeterminedByT0++; } }
  static const char* nm[4] = {"(A)", "(B)", "(T)", "none of (A), (B), (T)"}; long long total = 0;
  for (int i = 0; i < 4; i++) { total += cnt[i]; printf("type %s: %lld configurations; number of consistent pairs of tops (count: configurations):", nm[i], cnt[i]); for (auto& kv : hist[i]) printf(" %d:%lld", kv.first, kv.second); printf("\n"); }
  printf("configurations in total %lld; satisfying more than one of the three definitions: %lld\n", total, multi);
  printf("type (A): configurations in which every t_0 has exactly one consistent t_1: %lld of %lld\n", t1DeterminedByT0, typeAconf);
  bool ok = total == 1537600 && multi == 0 && hist[3].size() == 1 && hist[3].count(0) && hist[0].size() == 1 && hist[0].count(8) && hist[1].size() == 1 && hist[1].count(64) && hist[2].size() == 1 && hist[2].count(64);
  printf("RESULT: %s\n", ok ? "consistent pairs of tops exist exactly in the configurations of types (A) (8 each), (B) (64 each), (T) (64 each); none elsewhere" : "DIFFERENT FROM THE STATEMENT, see the counts above");
  return ok ? 0 : 2;
}
