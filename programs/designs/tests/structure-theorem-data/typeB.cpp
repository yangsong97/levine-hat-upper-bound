// typeB.cpp : own recomputation of Proposition R3 of reductions/d6-shallow-addenda.md (version 2, Section 4.3): the 384 class-only nodes of type B.
// Reference configuration p = 0, u = 1, v = 2, w_0 = 4, s in {1, 2, 3}, w_1 = w_0 + s. The nodes are rebuilt from the definition in the text.
// Every one of the 384 nodes is closed here separately (no use of the orbit argument): rule (R) (Theorem R), or the direct bound at the node, or a
// free-direction tree with the direct bound at every child (smallest free direction; k^2 + k + 1 pair-free placements). The threshold is 4725 and
// every verdict is an exact integer comparison (fpbound.hpp, with the re-check of the penalty conditions for the system that reaches the threshold).
// The orbits under the 2688 maps (tau -> B tau, b -> b + l.tau + eps) are computed independently for the table.
// usage: typeB [rounds=32] [threads=4]
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef long long ll; typedef __int128 i128;
#include "fpbound.hpp"
static inline int par(int v) { return __builtin_popcount(v) & 1; }
static inline int lab6(int a, int b) { return 2 * (a - 1) + b; }
// classes (al, be, ga), (al, be) in {01, 10, 11}: index 2 * (2 al + be - 1) + ga; complementary: same (al, be)
static vector<array<int, 6>> tops() { vector<array<int, 6>> out; // partitions of the six classes into three pairs of non-complementary classes; mate[c]
  for (int a = 1; a < 6; a++) { if (a / 2 == 0) continue; vector<int> rest; for (int c = 1; c < 6; c++) if (c != a) rest.push_back(c);
    for (int j = 1; j < 4; j++) { int b = rest[0], c = rest[j]; if (b / 2 == c / 2) continue; vector<int> r2; for (int x : rest) if (x != b && x != c) r2.push_back(x); if (r2[0] / 2 == r2[1] / 2) continue;
      array<int, 6> m; m[0] = a; m[a] = 0; m[b] = c; m[c] = b; m[r2[0]] = r2[1]; m[r2[1]] = r2[0]; out.push_back(m); } }
  return out; }
struct NodeB { int s, t0, t1; bool split; int8_t blk[126]; int pat[14]; };
static int ROUNDS = 32;
static i128 TN[1] = {4725}, TD[1] = {1};   // threshold of every verdict (default: bound <= 4725)
struct Frac { i128 n = 0, d = 1; bool operator<(const Frac& o) const { return n * o.d < o.n * d; } double val() const { return (double)n / (double)d; } };
static Frac boundFrac(const FPResult& r, bool best) { i128 K = (i128)1 << r.k; i128 N = best ? r.bestN : r.N; i128 W = best ? r.bestW : r.W; Frac f; f.n = (i128)10080 * K * W + (i128)80 * N; f.d = (i128)3 * K * W; return f; }
static string fracStr(Frac f) { i128 a = f.n, b = f.d; while (b) { i128 t = a % b; a = b; b = t; } i128 n = f.n / a, d = f.d / a; char buf[100]; snprintf(buf, sizeof buf, "%lld/%lld = %.6f", (ll)n, (ll)d, (double)n / (double)d); return buf; }
// rule (R) for one plane with D = all placed class directions of that plane
static bool ruleRplane(const int8_t* blk, int p, int u, int v) { int bid[3], nbk = 0, nD = 0; int cnt[3][64]; memset(cnt, 0, sizeof cnt);
  for (int a = 1; a < 64; a++) { if (!par(a & u) && !par(a & v)) continue; if (blk[lab6(a, 0)] < 0) continue; nD++;
    for (int b = 0; b < 2; b++) { int B = blk[lab6(a, b)]; int j = 0; while (j < nbk && bid[j] != B) j++; if (j == nbk) { if (nbk == 3) return false; bid[nbk++] = B; } for (int x = 0; x < 64; x++) cnt[j][x] += (par(a & x) ^ b) ? 1 : -1; } }
  if (nbk != 3) return false; const int pts[4] = {p, p ^ u, p ^ v, p ^ u ^ v}; ll sumM = 0;
  for (int z = 1; z < 7; z++) { int P[64]; for (int x = 0; x < 64; x++) P[x] = ((z & 1) ? cnt[0][x] : 0) + ((z & 2) ? cnt[1][x] : 0) + ((z & 4) ? cnt[2][x] : 0);
    int Mz = max(max(P[pts[0]], P[pts[1]]), max(P[pts[2]], P[pts[3]])); for (int x = 0; x < 64; x++) if (x != pts[0] && x != pts[1] && x != pts[2] && x != pts[3] && P[x] > Mz - 16) return false; sumM += Mz; }
  return sumM + 4 * (48 - nD) <= 192; }
// rule (R): 1 = the reference plane p = 0, u = 1, v = 2 closes the node; 2 = another of the 10,416 planes does; 0 = none
static int RP[3];
static int ruleR(const int8_t* blk, int* pl) { if (ruleRplane(blk, 0, 1, 2)) { pl[0] = 0; pl[1] = 1; pl[2] = 2; return 1; }
  for (int u = 1; u < 64; u++) for (int v = u + 1; v < 64; v++) { int uv = u ^ v; if (uv < v) continue; for (int p = 0; p < 64; p++) { if ((p ^ u) < p || (p ^ v) < p || (p ^ uv) < p) continue; if (ruleRplane(blk, p, u, v)) { pl[0] = p; pl[1] = u; pl[2] = v; return 2; } } }
  return 0; }
static int DIRRULE = 1;
// branching direction: rule 0 = the free direction with the smallest index; rule 1 = the free direction with the smallest total weight in the last penalty system of ws
static int pickDir(const int8_t* blk, const FPWork& ws, int nf) { if (DIRRULE == 0 || nf <= 0) { int a = 1; while (blk[lab6(a, 0)] >= 0) a++; return a; }
  int bj = 0; ll bt = -1; for (int j = 0; j < nf; j++) { ll t = 0; for (int z : ws.act) t += ws.w[(size_t)z * nf + j]; if (bt < 0 || t < bt) { bt = t; bj = j; } } return ws.freeA[bj]; }
struct TreeStat { ll inner = 0, leaves = 0, complete = 0, failed = 0, budget = 0; int depth = 0; Frac maxLeaf, maxLeafBest; };
static ll BUDGET = 400000; static bool BESTTOO = false;
// exact H_6 of a complete partition: 13440 F / (126 2^k) <= 4725 ?
static bool completeOK(const int8_t* blk) { int id[256]; memset(id, -1, sizeof id); int k = 0; int v[64][64]; memset(v, 0, sizeof v); for (int l = 0; l < 126; l++) { int& t = id[(uint8_t)blk[l]]; if (t < 0) t = k++; int a = l / 2 + 1, b = l & 1; for (int x = 0; x < 64; x++) v[t][x] += par(a & x) ^ b; }
  if (k > 24) return false; unsigned long long F = 0; int cur[64]; memset(cur, 0, sizeof cur); for (unsigned long long t = 1; t < (1ULL << k); t++) { int bit = __builtin_ctzll(t); unsigned long long z = t ^ (t >> 1); int sg = (z >> bit & 1) ? 1 : -1; int mx = 0; for (int x = 0; x < 64; x++) { cur[x] += sg * v[bit][x]; mx = max(mx, cur[x]); } F += mx; }
  return (unsigned __int128)128 * F <= (unsigned __int128)5670 << k; }
static void tree(const int8_t* blk, int nb, int a, int depth, TreeStat& st, FPWork& ws) { st.depth = max(st.depth, depth + 1); st.inner++;
  if (st.inner + st.leaves > BUDGET) { st.failed++; st.budget++; return; }
  for (int b0 = 0; b0 <= nb; b0++) for (int b1 = 0; b1 <= nb; b1++) { if (b0 == b1 && b0 < nb) continue; int8_t ch[126]; memcpy(ch, blk, 126); ch[lab6(a, 0)] = b0; ch[lab6(a, 1)] = (b0 == nb && b1 == nb) ? nb + 1 : b1; int nb2 = nb + (b0 == nb) + (b1 == nb);
    bool full = true; for (int l = 0; l < 126; l += 2) if (ch[l] < 0) { full = false; break; }
    if (full) { st.complete++; if (!completeOK(ch)) st.failed++; continue; }
    FPResult r = fpBound(ch, ROUNDS, 1, TN, TD, 0, ws);
    if (!r.tooBig && r.feasible && r.first[0] >= 0) { st.leaves++; Frac f = boundFrac(r, false); if (st.maxLeaf < f) st.maxLeaf = f; if (BESTTOO) { FPResult r2 = fpBound(ch, ROUNDS, 0, nullptr, nullptr, -1, ws); Frac g = boundFrac(r2, true); if (st.maxLeafBest < g) st.maxLeafBest = g; } continue; }
    if (depth > 12) { st.failed++; continue; }
    int a2 = pickDir(ch, ws, r.nf); tree(ch, nb2, a2, depth + 1, st, ws); } }
int main(int argc, char** argv) {
  if (argc > 1) ROUNDS = atoi(argv[1]); int threads = argc > 2 ? atoi(argv[2]) : 4; omp_set_num_threads(threads); size_t first = argc > 3 ? atoi(argv[3]) : 0, last = argc > 4 ? atoi(argv[4]) : 384; if (argc > 5) BUDGET = atoll(argv[5]); if (argc > 6) BESTTOO = atoi(argv[6]); if (argc > 7) DIRRULE = atoi(argv[7]); if (argc > 9) { TN[0] = atoll(argv[8]); TD[0] = atoll(argv[9]); }
  printf("threshold %lld/%lld; rounds %d; branching rule %d\n", (ll)TN[0], (ll)TD[0], ROUNDS, DIRRULE);
  auto T = tops(); if (T.size() != 8) { fprintf(stderr, "tops: %zu\n", T.size()); return 1; }
  vector<NodeB> nodes; map<array<int, 14>, vector<int>> orb; vector<string> groupName;
  // FAMILY=T: the 128 twisted class-only nodes of Section 4.7 (version 3): w_0 = 1, w_1 = 2, d_0 = 4, d_1 = 8, p = 0.
  //   root side: a.w_0 = 0, (a.w_1, a.d_0) != (0,0), class (a.w_1, a.d_0, b); second side: a.w_1 = 0, (a.w_0, a.d_1) != (0,0), class (a.w_0, a.d_1, b);
  //   X_0 contains the classes (0,1,0) of both sides and the class that t_i joins to it, X_1 the same with (0,1,1); the other two classes of side i are in Z_i.
  const bool TW = getenv("FAMILY") && string(getenv("FAMILY")) == "T";
  if (TW) { groupName = {"united, t_0 or t_1 not even", "united, t_0 and t_1 even", "split, t_0 or t_1 not even", "split, t_0 and t_1 even"};
    for (int t0 = 0; t0 < 8; t0++) for (int t1 = 0; t1 < 8; t1++) for (int sp = 0; sp < 2; sp++) { NodeB n; n.s = 0; n.t0 = t0; n.t1 = t1; n.split = sp; memset(n.blk, -1, 126); for (int i = 0; i < 14; i++) n.pat[i] = -1; int placed = 0;
      for (int a = 1; a < 64; a++) { int aw0 = a & 1, aw1 = a >> 1 & 1, ad0 = a >> 2 & 1, ad1 = a >> 3 & 1; bool any = false;
        for (int b = 0; b < 2; b++) { int B0 = -1, B1 = -1;
          if (!aw0 && (aw1 || ad0)) { int c = 2 * (2 * aw1 + ad0 - 1) + b; B0 = (c == 0 || T[t0][c] == 0) ? 0 : (c == 1 || T[t0][c] == 1) ? 1 : 2; }
          if (!aw1 && (aw0 || ad1)) { int c = 2 * (2 * aw0 + ad1 - 1) + b; B1 = (c == 0 || T[t1][c] == 0) ? 0 : (c == 1 || T[t1][c] == 1) ? 1 : (sp ? 3 : 2); }
          if (B0 >= 0 && B1 >= 0 && B0 != B1) { fprintf(stderr, "twisted node: the two sides disagree on a common label\n"); return 1; }
          int B = B0 >= 0 ? B0 : B1; if (B >= 0) { n.blk[lab6(a, b)] = B; any = true; } }
        placed += any; }
      if (placed != 44) { fprintf(stderr, "placed directions %d\n", placed); return 1; }
      bool even = ((T[t0][0] & 1) == (T[t0][1] & 1)) && ((T[t1][0] & 1) == (T[t1][1] & 1)); array<int, 14> key; key.fill(0); key[0] = 2 * sp + even; orb[key].push_back(nodes.size()); nodes.push_back(n); } }
  else
  for (int s = 1; s <= 3; s++) for (int t0 = 0; t0 < 8; t0++) for (int t1 = 0; t1 < 8; t1++) for (int sp = 0; sp < 2; sp++) { NodeB n; n.s = s; n.t0 = t0; n.t1 = t1; n.split = sp; memset(n.blk, -1, 126); for (int i = 0; i < 14; i++) n.pat[i] = -1;
    // C_1, C_2: the classes (al, be, 0), (al, be, 1) of the class directions with a.s = 0
    int cal = 0, cbe = 0; for (int ab = 1; ab < 4; ab++) { int al = ab >> 1, be = ab & 1; /* a.u = al, a.v = be; a.s = al*s_u + be*s_v */ int as = (al & (s & 1)) ^ (be & (s >> 1 & 1)); if (!as) { cal = al; cbe = be; } }
    int C1 = 2 * (2 * cal + cbe - 1), C2 = C1 + 1; int w1 = 4 ^ s; int placed = 0;
    for (int a = 1; a < 64; a++) { int al = a & 1, be = a >> 1 & 1; if (!al && !be) continue; int as = par(a & s), aw0 = par(a & 4), aw1 = par(a & w1);
      for (int b = 0; b < 2; b++) { int cls = 2 * (2 * al + be - 1) + b; int B = -1;   // p = 0: third coordinate of the class is b
        if (!as) { if (aw0) continue; B = (cls == C1) ? 0 : 1; }
        else { const array<int, 6>& t = aw0 == 0 ? T[t0] : T[t1]; if (aw0 == 0 || aw1 == 0) { if (t[cls] == C1) B = 0; else if (t[cls] == C2) B = 1; else B = (aw0 == 0) ? 2 : (sp ? 3 : 2); } }
        if (B >= 0) { n.blk[lab6(a, b)] = B; n.pat[2 * ((a & 7) - 1) + b] = B; if (!b) placed++; } } }
    if (placed != 40) { fprintf(stderr, "placed directions %d\n", placed); return 1; }
    // the block depends on (a & 7, b) only
    for (int a = 1; a < 64; a++) for (int b = 0; b < 2; b++) if ((a & 7) && n.blk[lab6(a, b)] != n.pat[2 * ((a & 7) - 1) + b]) { fprintf(stderr, "pattern error\n"); return 1; }
    nodes.push_back(n); }
  // orbits of the 384 patterns under the 2688 maps (tau, b) -> (B tau, b + l.tau + eps)
  vector<array<int, 3>> GL; for (int x = 1; x < 8; x++) for (int y = 1; y < 8; y++) for (int z = 1; z < 8; z++) { if (y == x || z == x || z == y || z == (x ^ y)) continue; GL.push_back({x, y, z}); }
  if (GL.size() != 168) { fprintf(stderr, "GL(3,2): %zu\n", GL.size()); return 1; }
  auto canon = [&](const int* pat) { array<int, 14> best; bool have = false;
    for (auto& B : GL) for (int l = 0; l < 8; l++) for (int e = 0; e < 2; e++) { array<int, 14> q; q.fill(-1);
      for (int tau = 1; tau < 8; tau++) for (int b = 0; b < 2; b++) { int t2 = ((tau & 1) ? B[0] : 0) ^ ((tau & 2) ? B[1] : 0) ^ ((tau & 4) ? B[2] : 0); int b2 = b ^ par(l & tau) ^ e; q[2 * (t2 - 1) + b2] = pat[2 * (tau - 1) + b]; }
      int ren[8]; memset(ren, -1, sizeof ren); int k = 0; for (int i = 0; i < 14; i++) if (q[i] >= 0) { if (ren[q[i]] < 0) ren[q[i]] = k++; q[i] = ren[q[i]]; }
      if (!have || q < best) { best = q; have = true; } }
    return best; };
  if (!TW) { for (size_t i = 0; i < nodes.size(); i++) orb[canon(nodes[i].pat)].push_back(i);
    printf("class-only nodes of type B: %zu; orbits under the 2688 maps: %zu; sizes:", nodes.size(), orb.size()); for (auto& kv : orb) printf(" %zu", kv.second.size()); printf("\n"); }
  else { printf("twisted class-only nodes: %zu; groups:", nodes.size()); for (auto& kv : orb) printf(" [%s: %zu]", groupName[kv.first[0]].c_str(), kv.second.size()); printf("\n"); }
  if (last > nodes.size()) last = nodes.size();
  vector<int> orbOf(nodes.size(), -1); { int oi = 0; for (auto& kv : orb) { for (int i : kv.second) orbOf[i] = oi; oi++; } }
  // every node: (R); direct bound; tree
  struct Res { int R = 0; int pl[3] = {0, 0, 0}; bool D = false, tree = false, ok = false; Frac bound, boundBest; int round = -1, k = 0; TreeStat ts; }; vector<Res> res(nodes.size());
  #pragma omp parallel for schedule(dynamic, 1)
  for (size_t i = first; i < min(last, nodes.size()); i++) { FPWork ws; Res& r = res[i]; r.R = ruleR(nodes[i].blk, r.pl); double t0 = omp_get_wtime();
    FPResult f = fpBound(nodes[i].blk, ROUNDS, 1, TN, TD, 0, ws); r.k = f.k; r.D = !f.tooBig && f.feasible && f.first[0] >= 0; r.round = f.first[0]; r.bound = boundFrac(f, false); int a0 = pickDir(nodes[i].blk, ws, f.nf);
    FPResult f2 = fpBound(nodes[i].blk, ROUNDS, 0, nullptr, nullptr, -1, ws); r.boundBest = boundFrac(f2, true);
    if ((TW || !r.R) && !r.D) { tree(nodes[i].blk, f.k, a0, 0, r.ts, ws); r.tree = r.ts.failed == 0; }
    r.ok = (!TW && r.R) || r.D || r.tree;     // twisted family: rule (R) is recorded but not used for the verdict
    #pragma omp critical
    { fprintf(stderr, "node %zu s %d t0 %d t1 %d %s orbit %d: R %d (plane p %d u %d v %d) D %d (round %d, best of %d rounds %.4f) tree %d inner %lld leaves %lld failed %lld budget %lld depth %d maxleaf %.6f  %.1f s\n", i, nodes[i].s, nodes[i].t0, nodes[i].t1, nodes[i].split ? "split" : "united", orbOf[i], (int)r.R, r.pl[0], r.pl[1], r.pl[2], (int)r.D, r.round, ROUNDS, r.boundBest.val(), (int)r.tree, r.ts.inner, r.ts.leaves, r.ts.failed, r.ts.budget, r.ts.depth, r.ts.maxLeaf.val(), omp_get_wtime() - t0); } }
  int oi = 0; ll bad = 0;
  for (auto& kv : orb) { int nsplit = 0, same = 0, nR = 0, nR2 = 0, nD = 0, nT = 0, nOK = 0; Frac maxD, minD, maxLeaf, maxLeafBest, maxNodeBest; minD.n = 1; minD.d = 0; minD.n = (i128)1 << 100; minD.d = 1; set<pair<ll, ll>> shapes; int maxDepth = 0;
    for (int i : kv.second) { if ((size_t)i < first || (size_t)i >= last) continue; const Res& r = res[i]; nsplit += nodes[i].split; same += nodes[i].t0 == nodes[i].t1; nR += r.R == 1; nR2 += r.R == 2; nD += r.D; nT += r.tree; nOK += r.ok; if (!r.ok) bad++;
      if (maxNodeBest < r.boundBest) maxNodeBest = r.boundBest; if (r.D) { if (maxD < r.bound) maxD = r.bound; }
      if (r.ts.inner) { shapes.insert({r.ts.inner, r.ts.leaves}); if (maxLeaf < r.ts.maxLeaf) maxLeaf = r.ts.maxLeaf; if (maxLeafBest < r.ts.maxLeafBest) maxLeafBest = r.ts.maxLeafBest; maxDepth = max(maxDepth, r.ts.depth); } }
    if (TW) printf("[%s] ", groupName[kv.first[0]].c_str());
    printf("orbit %d: %zu nodes; split %d, united %zu; with t_0 = t_1: %d; blocks %d; closed by rule (R) with the reference plane: %d, with another plane: %d; by the direct bound at the node (<= 4725 within %d rounds): %d", oi, kv.second.size(), nsplit, kv.second.size() - nsplit, same, res[kv.second[0]].k, nR, nR2, ROUNDS, nD);
    if (nD) printf(" (largest bound at the closing round %s)", fracStr(maxD).c_str());
    printf("; best bound at the node over %d rounds, largest over the orbit: %s", ROUNDS, fracStr(maxNodeBest).c_str());
    if (!shapes.empty()) { printf("; free-direction trees: closed %d; (inner nodes, leaves) of the trees:", nT); for (auto& sh : shapes) printf(" (%lld, %lld)", sh.first, sh.second); printf("; deepest chain %d; largest leaf bound at the closing round %s; largest leaf bound, best of %d rounds: %s", maxDepth, fracStr(maxLeaf).c_str(), ROUNDS, fracStr(maxLeafBest).c_str()); }
    printf("; nodes closed at 4725: %d of %zu\n", nOK, kv.second.size()); oi++; }
  for (size_t i = 0; i < nodes.size(); i++) { const Res& r = res[i]; printf("NODE %zu s %d t0 %d t1 %d %s orbit %d R %d plane %d %d %d D %d round %d tree %d inner %lld leaves %lld complete %lld failed %lld |", i, nodes[i].s, nodes[i].t0, nodes[i].t1, nodes[i].split ? "split" : "united", orbOf[i], (int)r.R, r.pl[0], r.pl[1], r.pl[2], (int)r.D, r.round, (int)r.tree, r.ts.inner, r.ts.leaves, r.ts.complete, r.ts.failed); for (int l = 0; l < 126; l++) printf(" %d", nodes[i].blk[l]); printf("\n"); }
  printf("RESULT: %s (%lld of %zu nodes not closed at 4725)\n", bad ? "NOT ALL NODES CLOSED" : "all nodes of the family closed at the threshold, each separately, exact integer verdicts", bad, nodes.size());
  return bad != 0;
}
