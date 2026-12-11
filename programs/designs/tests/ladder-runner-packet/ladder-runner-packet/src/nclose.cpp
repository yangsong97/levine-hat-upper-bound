// nclose.cpp : closing single (hard) nodes of level 6 at a threshold TAU with list-free rules only (designs agent):
//   (D) the additive penalty bound (fpbound.hpp; exact integer verdict, penalty conditions re-checked for the weights used),
//   (F) exhaustive branching on a free direction: all k^2 + k + 1 pair-free placements of its two labels (k = number of blocks of the node).
// No orbit list, no exception list, no ceilings, no symmetry. A complete partition is evaluated exactly (13440 H_6 <= TAU).
// The tree is built breadth-first until the frontier has FSPLIT nodes, then depth-first below every frontier node in parallel. A time limit stops
// the search; the nodes that are then still open are reported by depth (count, largest bound, one example).
// usage: nclose NODEFILE TAUNUM TAUDEN [--line i] [--rounds R] [--threads T] [--timelimit SEC] [--fsplit N] [--dirrule 0|1|2] [--maxdepth D]
//               [--cert PREFIX | --cert -] [--look c]
//   --ruleP       : exploration only: Theorem P of structure/plateau-exact.md as a leaf rule (all class directions placed, at most 8 defect labels: 4725 - (20/3)|L|);
//                   not written to certificates.  --classfirst : branch on the free class directions of the plane before the others
//   --ruleP2      : exploration only: rule (P) of reductions/rule-P-record.md (free class labels allowed, |L| + |F| <= 8; verdicts B and E); tested before (D);
//                   record "RULEP id p u v h nL nF" in the certificate stream (no checker of mine yet).  --classhome : class directions first
//                   only at nodes without a defect.  --classp : class directions first only at nodes with at most 8 defects (where rule (P) can still apply below)
//   --evallimit N : stop (nodes left open) after about N bound evaluations, a limit that does not depend on the load of the machine
//   --cert PREFIX : the tree is built by one thread, depth first, and written to PREFIX_node<i>.txt in the tree format of the reductions agent
//   --ruleR       : third closing rule (R) (Theorem R of reductions/d6-shallow-addenda.md, Section 4.2; record "RULER id p u v n a_1 ... a_n" of reductions/rule-R-record.md),
//                   tested at the nodes that (D) does not close. D = the directions placed as a top says (value exactly 4725, so only for TAU >= 4725).
//   --ruleRx      : the same with D extended by directions placed in the three top blocks against the top when that lowers the value (the rule can then close below 4725)
//   --cert -      : the same, written to standard output (messages to standard error); use with --line, e.g.  nclose F 4725 1 --line 0 --cert - | treecheck2 4725 1 -
//   NODEFILE: lines "6 asg_0 ... asg_125" (-1 = free) or "... | 126 block ids"
#include <bits/stdc++.h>
#include <omp.h>
#include <unistd.h>
using namespace std; typedef long long ll; typedef __int128 i128;
#include "fpbound.hpp"
#include "symnode.hpp"
#include "ruler.hpp"
static int RULER = 0;
#include <atomic>
static std::atomic<long long> EVCOUNT{0}, PCOUNT{0}; static long long EVLIMIT = (long long)4e18; static int RULEP = 0, CLASSFIRST = 0, RULEP2 = 0;
static std::atomic<long long> P2K[3], P2L[9], P2B[40];
static inline int par(int v) { return __builtin_popcount(v) & 1; }
static inline int lab(int a, int b) { return 2 * (a - 1) + b; }
static i128 TN[1], TD[1]; static int ROUNDS = 64, DIRRULE = 1, MAXDEPTH = 40; static double DEADLINE = 1e18; static size_t FSPLIT = 3000;
struct Frac { i128 n = 0, d = 1; bool operator<(const Frac& o) const { return n * o.d < o.n * d; } double val() const { return (double)n / (double)d; } };
static Frac boundFrac(const FPResult& r, bool best) { i128 K = (i128)1 << r.k; i128 N = best ? r.bestN : r.N; i128 W = best ? r.bestW : r.W; Frac f; f.n = (i128)10080 * K * W + (i128)80 * N; f.d = (i128)3 * K * W; return f; }
static string fracStr(Frac f) { i128 a = f.n, b = f.d; while (b) { i128 t = a % b; a = b; b = t; } if (a == 0) a = 1; char buf[100]; snprintf(buf, sizeof buf, "%lld/%lld = %.6f", (ll)(f.n / a), (ll)(f.d / a), (double)f.n / (double)f.d); return buf; }
static string canonStr(const int8_t* blk) { string o(126, '.'); int ren[256]; memset(ren, -1, sizeof ren); int k = 0; const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; for (int i = 0; i < 126; i++) { if (blk[i] < 0) continue; int& t = ren[(uint8_t)blk[i]]; if (t < 0) t = k++; o[i] = dig[t]; } return o; }
// branching direction: 0 = smallest index; 1 = smallest total weight in the last penalty system; 2 = largest total weight
// rule 3: the free direction with the smallest certified loss min_o L_a(o) in the last penalty system (largest remaining slack)
static int pickDirLoss(const int8_t* blk, const FPWork& ws, int nf) { int k = 0; for (int l = 0; l < 126; l++) k = max(k, blk[l] + 1); int bj = 0; ll bestLoss = -1;
  for (int j = 0; j < nf; j++) { ll tP = 0, tM = 0; vector<ll> Sp(k, 0), Sm(k, 0); vector<ll> Ap((size_t)k * k, 0), Bm((size_t)k * k, 0);
    for (int z : ws.act) { ll w = ws.w[(size_t)z * nf + j]; if (!w) continue; bool pos = ws.sgn[(size_t)z * nf + j] > 0; if (pos) tP += w; else tM += w;
      for (int i = 0; i < k; i++) { bool zi = z >> i & 1; if (zi) { if (pos) Sp[i] += w; else Sm[i] += w; }
        for (int i2 = 0; i2 < k; i2++) { if (i == i2) continue; bool zj = z >> i2 & 1; if (pos && zi && !zj) Ap[(size_t)i * k + i2] += w; if (!pos && !zi && zj) Bm[(size_t)i * k + i2] += w; } } }
    ll best = tP + tM; for (int i = 0; i < k; i++) { best = min(best, 2 * (Sp[i] + (tM - Sm[i]))); best = min(best, 2 * (Sm[i] + (tP - Sp[i]))); for (int i2 = 0; i2 < k; i2++) if (i != i2) best = min(best, 4 * (Ap[(size_t)i * k + i2] + Bm[(size_t)i * k + i2])); }
    if (bestLoss < 0 || best < bestLoss) { bestLoss = best; bj = j; } }
  return ws.freeA[bj]; }
static int pickDir(const int8_t* blk, const FPWork& ws, int nf) { if (DIRRULE == 0 || nf <= 0) { int a = 1; while (blk[lab(a, 0)] >= 0) a++; return a; }
  if (DIRRULE == 3) return pickDirLoss(blk, ws, nf);
  bool anyClass = false; if (CLASSFIRST == 1 || (CLASSFIRST == 2 && rDefects(blk) == 0) || (CLASSFIRST == 3 && [&] { int L = rDefects(blk); return L >= 0 && L <= 8; }())) for (int j = 0; j < nf; j++) if (rClassDir(ws.freeA[j])) anyClass = true;
  int bj = -1; ll bt = -1; for (int j = 0; j < nf; j++) { if (anyClass && !rClassDir(ws.freeA[j])) continue; ll t = 0; for (int z : ws.act) t += ws.w[(size_t)z * nf + j]; if (bt < 0 || (DIRRULE == 1 ? t < bt : t > bt)) { bt = t; bj = j; } } return ws.freeA[bj]; }
static int LOOK = 0, LOOKTHR = -1, EST = 0, SAMPLE = 0, SYMD = -1, BFSD = 0, KIDS = 0; static long long SEED = 1;
static bool completeOK(const int8_t* blk);
static int pickDirLook(const int8_t* blk, int nb, FPWork& ws, int nf);
static bool completeOK(const int8_t* blk) { int id[256]; memset(id, -1, sizeof id); int k = 0; static thread_local int v[64][64]; memset(v, 0, sizeof v); for (int l = 0; l < 126; l++) { int& t = id[(uint8_t)blk[l]]; if (t < 0) t = k++; int a = l / 2 + 1, b = l & 1; for (int x = 0; x < 64; x++) v[t][x] += par(a & x) ^ b; }
  if (k > 24) return false; unsigned long long F = 0; int cur[64]; memset(cur, 0, sizeof cur); for (unsigned long long t = 1; t < (1ULL << k); t++) { int bit = __builtin_ctzll(t); unsigned long long z = t ^ (t >> 1); int sg = (z >> bit & 1) ? 1 : -1; int mx = 0; for (int x = 0; x < 64; x++) { cur[x] += sg * v[bit][x]; mx = max(mx, cur[x]); } F += mx; }
  return (i128)13440 * F * TD[0] <= TN[0] * 126 * ((i128)1 << k); }
// look-ahead: among the LOOK free directions of smallest total weight, the one with the fewest children that (D) does not close (ties: smaller weight);
// --lookthr t: the candidates are tried in the order of their weight and the first one with at most t open children is taken
static int pickDirLook(const int8_t* blk, int nb, FPWork& ws, int nf) { if (LOOK <= 1 || nf <= 1) return pickDir(blk, ws, nf);
  vector<pair<ll, int>> tw; for (int j = 0; j < nf; j++) { ll t = 0; for (int z : ws.act) t += ws.w[(size_t)z * nf + j]; tw.push_back({t, ws.freeA[j]}); } sort(tw.begin(), tw.end());
  int c = min(LOOK, nf), best = tw[0].second, bestOpen = INT_MAX;
  for (int i = 0; i < c; i++) { int a = tw[i].second, open = 0;
    for (int b0 = 0; b0 <= nb && open < bestOpen; b0++) for (int b1 = 0; b1 <= nb; b1++) { if (b0 == b1 && b0 < nb) continue; int8_t ch[126]; memcpy(ch, blk, 126); ch[lab(a, 0)] = b0; ch[lab(a, 1)] = (b0 == nb && b1 == nb) ? nb + 1 : b1;
      bool full = true; for (int l = 0; l < 126; l += 2) if (ch[l] < 0) { full = false; break; }
      if (full) { if (!completeOK(ch)) open++; continue; }
      FPResult r = fpBound(ch, ROUNDS, 1, TN, TD, 0, ws); if (!(!r.tooBig && r.feasible && r.first[0] >= 0) && !(RULER && ruleR(ch, nullptr))) { open++; if (open >= bestOpen) break; } }
    if (open < bestOpen) { bestOpen = open; best = a; } if (bestOpen <= LOOKTHR) break; }
  return best; }
static double DEADLINE_FWD();
static inline bool stopNow() { return omp_get_wtime() > DEADLINE_FWD() || EVCOUNT.load(std::memory_order_relaxed) > EVLIMIT; }
struct DStat { ll inner = 0, leaves = 0, rleaves = 0, open = 0, complete = 0, failed = 0, evals = 0; double maxOpen = 0; Frac maxLeaf; string example; };
struct Stats { DStat d[64]; void merge(const Stats& o) { for (int i = 0; i < 64; i++) { d[i].inner += o.d[i].inner; d[i].leaves += o.d[i].leaves; d[i].rleaves += o.d[i].rleaves; d[i].open += o.d[i].open; d[i].complete += o.d[i].complete; d[i].failed += o.d[i].failed; d[i].evals += o.d[i].evals; if (o.d[i].maxOpen > d[i].maxOpen) { d[i].maxOpen = o.d[i].maxOpen; d[i].example = o.d[i].example; } if (d[i].maxLeaf < o.d[i].maxLeaf) d[i].maxLeaf = o.d[i].maxLeaf; } } };
struct Open { int8_t blk[126]; uint8_t nb, dir; double best; };
// children of a node; closed ones are counted, open ones are returned through the callback
template <class Fn> static void expand(const int8_t* blk, int nb, int a, int depth, Stats& st, FPWork& ws, Fn&& onOpen) { st.d[depth].inner++;
  for (int b0 = 0; b0 <= nb; b0++) for (int b1 = 0; b1 <= nb; b1++) { if (b0 == b1 && b0 < nb) continue; Open ch; memcpy(ch.blk, blk, 126); ch.blk[lab(a, 0)] = b0; ch.blk[lab(a, 1)] = (b0 == nb && b1 == nb) ? nb + 1 : b1; ch.nb = nb + (b0 == nb) + (b1 == nb);
    if (RULEP2) { PRec pr; int kd = ruleP2(ch.blk, &pr); if (kd >= 0) { st.d[depth + 1].rleaves++; PCOUNT.fetch_add(1, std::memory_order_relaxed); P2K[kd].fetch_add(1, std::memory_order_relaxed); P2L[pr.L].fetch_add(1, std::memory_order_relaxed); if (kd == 2) P2B[min(pr.K, 39)].fetch_add(1, std::memory_order_relaxed); continue; } }
    bool full = true; for (int l = 0; l < 126; l += 2) if (ch.blk[l] < 0) { full = false; break; }
    if (full) { st.d[depth + 1].complete++; if (!completeOK(ch.blk)) { st.d[depth + 1].failed++; st.d[depth + 1].example = canonStr(ch.blk); } continue; }
    FPResult r = fpBound(ch.blk, ROUNDS, 1, TN, TD, 0, ws); st.d[depth + 1].evals++; EVCOUNT.fetch_add(1, std::memory_order_relaxed);
    if (!r.tooBig && r.feasible && r.first[0] >= 0) { st.d[depth + 1].leaves++; Frac f = boundFrac(r, false); if (st.d[depth + 1].maxLeaf < f) st.d[depth + 1].maxLeaf = f; continue; }
    if (RULER && ruleR(ch.blk, nullptr)) { st.d[depth + 1].rleaves++; continue; }
    if (RULEP && ruleP(ch.blk)) { st.d[depth + 1].rleaves++; PCOUNT.fetch_add(1, std::memory_order_relaxed); continue; }
    if (r.tooBig || depth + 1 >= MAXDEPTH) { st.d[depth + 1].failed++; st.d[depth + 1].example = canonStr(ch.blk); continue; }
    ch.best = r.best; ch.dir = pickDirLook(ch.blk, ch.nb, ws, r.nf); onOpen(ch); } }
static void dfs(const Open& n, int depth, Stats& st, FPWork& ws) {
  if (stopNow()) { DStat& d = st.d[depth]; d.open++; if (n.best > d.maxOpen) { d.maxOpen = n.best; d.example = canonStr(n.blk); } return; }
  expand(n.blk, n.nb, n.dir, depth, st, ws, [&](const Open& ch) { dfs(ch, depth + 1, st, ws); }); }
// sequential tree with certificate output in the format of the reductions agent's tree files (NODE / blk / W / w / sumPstar / N, BRANCH)
static void writeLeaf(FILE* o, int id, const int8_t* blk, const FPResult& r, const FPWork& ws) { fprintf(o, "NODE %d\nblk %s\nW %lld\n", id, canonStr(blk).c_str(), r.W); int nf = r.nf;
  for (int j = 0; j < nf; j++) for (int sg = 1; sg >= -1; sg -= 2) { bool any = false; for (int z : ws.act) { int w = ws.w[(size_t)z * nf + j]; if (w > 0 && ws.sgn[(size_t)z * nf + j] == sg) { if (!any) { fprintf(o, "w %d %c", ws.freeA[j], sg > 0 ? '+' : '-'); any = true; } fprintf(o, " %d:%d", z, w); } } if (any) fprintf(o, "\n"); }
  fprintf(o, "sumPstar %lld\nN %lld\n", r.sumP, (ll)r.N); }
static void writeR(FILE* o, int id, const int8_t* blk, const RRec& rr) { fprintf(o, "NODE %d\nblk %s\nRULER %d %d %d %d %zu", id, canonStr(blk).c_str(), id, rr.p, rr.u, rr.v, rr.D.size()); for (int a : rr.D) fprintf(o, " %d", a); fprintf(o, "\n"); }
static void certDfs(FILE* o, const Open& n, int id, int& nextId, int depth, Stats& st, FPWork& ws) { st.d[depth].inner++; fprintf(o, "NODE %d\nblk %s\nBRANCH %d %d\n", id, canonStr(n.blk).c_str(), id, (int)n.dir); int nb = n.nb, a = n.dir;
  for (int b0 = 0; b0 <= nb; b0++) for (int b1 = 0; b1 <= nb; b1++) { if (b0 == b1 && b0 < nb) continue; Open ch; memcpy(ch.blk, n.blk, 126); ch.blk[lab(a, 0)] = b0; ch.blk[lab(a, 1)] = (b0 == nb && b1 == nb) ? nb + 1 : b1; ch.nb = nb + (b0 == nb) + (b1 == nb);
    bool full = true; for (int l = 0; l < 126; l += 2) if (ch.blk[l] < 0) { full = false; break; } int cid = nextId++;
    if (RULEP2) { PRec pr; int kd = ruleP2(ch.blk, &pr); if (kd >= 0) { st.d[depth + 1].rleaves++; PCOUNT.fetch_add(1, std::memory_order_relaxed); P2K[kd].fetch_add(1, std::memory_order_relaxed); P2L[pr.L].fetch_add(1, std::memory_order_relaxed); if (kd == 2) P2B[min(pr.K, 39)].fetch_add(1, std::memory_order_relaxed);
        { int ren[256]; memset(ren, -1, sizeof ren); int kk = 0; const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; for (int i = 0; i < 126; i++) { if (ch.blk[i] < 0) continue; int& t = ren[(uint8_t)ch.blk[i]]; if (t < 0) t = kk++; } char hs[7]; for (int c = 0; c < 6; c++) hs[c] = dig[ren[(uint8_t)pr.m[c]]]; hs[6] = 0;
          fprintf(o, "NODE %d\nblk %s\nRULEP %d %d %d %d %s %d %d\n", cid, canonStr(ch.blk).c_str(), cid, pr.p, pr.u, pr.v, hs, pr.L, pr.F); } continue; } }
    if (full) { st.d[depth + 1].complete++; if (!completeOK(ch.blk)) st.d[depth + 1].failed++; fprintf(o, "NODE %d\nblk %s\nW 1\n", cid, canonStr(ch.blk).c_str()); continue; }
    FPResult r = fpBound(ch.blk, ROUNDS, 1, TN, TD, 0, ws); st.d[depth + 1].evals++;
    if (!r.tooBig && r.feasible && r.first[0] >= 0) { st.d[depth + 1].leaves++; Frac f = boundFrac(r, false); if (st.d[depth + 1].maxLeaf < f) st.d[depth + 1].maxLeaf = f; writeLeaf(o, cid, ch.blk, r, ws); continue; }
    if (RULER) { RRec rr; if (ruleR(ch.blk, &rr)) { st.d[depth + 1].rleaves++; writeR(o, cid, ch.blk, rr); continue; } }
    if (r.tooBig || depth + 1 >= MAXDEPTH) { st.d[depth + 1].failed++; st.d[depth + 1].example = canonStr(ch.blk); continue; }
    ch.best = r.best; ch.dir = pickDirLook(ch.blk, ch.nb, ws, r.nf); certDfs(o, ch, cid, nextId, depth + 1, st, ws); } }
static double DEADLINE_FWD() { return DEADLINE; }
int main(int argc, char** argv) {
  if (argc < 4) { fprintf(stderr, "usage: nclose NODEFILE TAUNUM TAUDEN [--line i] [--rounds R] [--threads T] [--timelimit SEC] [--fsplit N] [--dirrule 0|1|2]\n"); return 1; }
  string in = argv[1]; TN[0] = atoll(argv[2]); TD[0] = atoll(argv[3]); int threads = 4, only = -1; double tl = 1e18; string certPrefix;
  for (int ai = 4; ai < argc; ai++) { string o = argv[ai]; if (o == "--rounds") ROUNDS = atoi(argv[++ai]); else if (o == "--threads") threads = atoi(argv[++ai]); else if (o == "--line") only = atoi(argv[++ai]); else if (o == "--timelimit") tl = atof(argv[++ai]); else if (o == "--fsplit") FSPLIT = atoll(argv[++ai]); else if (o == "--dirrule") DIRRULE = atoi(argv[++ai]); else if (o == "--maxdepth") MAXDEPTH = atoi(argv[++ai]); else if (o == "--cert") certPrefix = argv[++ai]; else if (o == "--look") LOOK = atoi(argv[++ai]); else if (o == "--lookthr") LOOKTHR = atoi(argv[++ai]); else if (o == "--evallimit") EVLIMIT = atoll(argv[++ai]); else if (o == "--ruleR") RULER = 1; else if (o == "--ruleRx") { RULER = 1; R_EXT = 1; } else if (o == "--ruleP") RULEP = 1; else if (o == "--ruleP2") RULEP2 = 1; else if (o == "--pmaxf") P_MAXF = atoi(argv[++ai]); else if (o == "--classfirst") CLASSFIRST = 1; else if (o == "--classhome") CLASSFIRST = 2; else if (o == "--classp") CLASSFIRST = 3; else if (o == "--sym") SYMD = atoi(argv[++ai]); else if (o == "--bfsdepth") BFSD = atoi(argv[++ai]); else if (o == "--kids") KIDS = atoi(argv[++ai]); else if (o == "--estimate") EST = atoi(argv[++ai]); else if (o == "--sample") SAMPLE = atoi(argv[++ai]); else if (o == "--seed") SEED = atoll(argv[++ai]); else { fprintf(stderr, "unknown option %s\n", o.c_str()); return 1; } }
  // --cert - : the certificate goes to standard output (for a pipe into a checker), all messages to standard error; use with --line
  FILE* certStream = nullptr; if (certPrefix == "-") { fflush(stdout); certStream = fdopen(dup(1), "w"); dup2(2, 1); }
  omp_set_num_threads(threads); ifstream f(in); if (!f) { fprintf(stderr, "cannot read %s\n", in.c_str()); return 1; } string line; int idx = 0; int rc = 0;
  while (getline(f, line)) { if (line.empty() || line[0] == '#') continue; vector<int> e; size_t bar = line.rfind('|'); { istringstream is(bar == string::npos ? line : line.substr(bar + 1)); int x; while (is >> x) e.push_back(x); }
    if (e.size() == 127 && e[0] == 6) e.erase(e.begin()); if (e.size() != 126) continue; int me = idx++; if (only >= 0 && me != only) continue;
    Open root; int nb = 0, placed = 0; for (int l = 0; l < 126; l++) { root.blk[l] = e[l]; nb = max(nb, e[l] + 1); if (e[l] >= 0 && !(l & 1)) placed++; } root.nb = nb;
    for (int a = 1; a < 64; a++) if ((root.blk[lab(a, 0)] < 0) != (root.blk[lab(a, 1)] < 0)) { fprintf(stderr, "half placed direction %d\n", a); return 1; }
    { vector<int> cnt(nb, 0); for (int l = 0; l < 126; l++) if (e[l] >= 0) cnt[e[l]]++; printf("NODE %d: %d directions placed, %d free, %d blocks, sizes", me, placed, 63 - placed, nb); for (int c : cnt) printf(" %d", c); printf("\n  %s\n", canonStr(root.blk).c_str()); }
    double t0 = omp_get_wtime(); DEADLINE = t0 + tl; EVCOUNT = 0; PCOUNT = 0; for (auto& x : P2K) x = 0; for (auto& x : P2L) x = 0; for (auto& x : P2B) x = 0; FPWork ws0; Stats tot;
    FPResult r0 = fpBound(root.blk, ROUNDS, 1, TN, TD, -1, ws0); Frac bb = boundFrac(r0, true);
    printf("  bound at the node: without penalties %.6f; best of %d rounds %s (round %d); TAU = %lld/%lld = %.6f; closed at the node: %s\n", r0.T, ROUNDS, fracStr(bb).c_str(), r0.bestRound, (ll)TN[0], (ll)TD[0], (double)TN[0] / (double)TD[0], (!r0.tooBig && r0.feasible && r0.first[0] >= 0) ? "YES" : "no"); fflush(stdout);
    if (!r0.tooBig && r0.feasible && r0.first[0] >= 0) { printf("RESULT node %d: CLOSED at the node\n", me); if (!certPrefix.empty()) { FPWork wsc; FPResult rc0 = fpBound(root.blk, ROUNDS, 1, TN, TD, 0, wsc); FILE* o = certStream ? certStream : fopen((certPrefix + "_node" + to_string(me) + ".txt").c_str(), "w"); writeLeaf(o, 0, root.blk, rc0, wsc); if (certStream) fflush(o); else fclose(o); } continue; }
    if (RULEP2 && !RULER) { R_TN = TN[0]; R_TD = TD[0]; ruleRInit(root.blk, 0); }
    if (RULER) { R_TN = TN[0]; R_TD = TD[0]; ruleRInit(root.blk, 8); }
    if (RULEP2) { PRec pr; int kd = ruleP2(root.blk, &pr); if (kd >= 0) { printf("RESULT node %d: CLOSED at the node by rule (P) (verdict %s, plane p=%d u=%d v=%d, |L| %d, |F| %d, K %d)\n", me, kd == 2 ? "B" : "E", pr.p, pr.u, pr.v, pr.L, pr.F, pr.K); continue; } }
    if (RULER) { RRec rr; if (ruleR(root.blk, &rr)) { printf("RESULT node %d: CLOSED at the node by rule (R) (plane p=%d u=%d v=%d, %zu directions)\n", me, rr.p, rr.u, rr.v, rr.D.size()); if (!certPrefix.empty()) { FILE* o = certStream ? certStream : fopen((certPrefix + "_node" + to_string(me) + ".txt").c_str(), "w"); writeR(o, 0, root.blk, rr); if (certStream) fflush(o); else fclose(o); } continue; } }
    if (r0.tooBig) { printf("RESULT node %d: too many blocks or free directions for the bound\n", me); rc = 1; continue; }
    root.best = r0.best; root.dir = pickDirLook(root.blk, root.nb, ws0, r0.nf); vector<Open> frontier{root}; int depth = 0;
    // --kids a : the bounds of all placements of the free direction a (exploration only)
    if (KIDS > 0) { int a = KIDS, nbk = root.nb; FPWork wk; printf("  placements of direction %d (blocks 0..%d, N = new block):\n", a, nbk - 1);
      for (int b0 = 0; b0 <= nbk; b0++) for (int b1 = 0; b1 <= nbk; b1++) { if (b0 == b1 && b0 < nbk) continue; int8_t ch[126]; memcpy(ch, root.blk, 126); ch[lab(a, 0)] = b0; ch[lab(a, 1)] = (b0 == nbk && b1 == nbk) ? nbk + 1 : b1;
        FPResult r = fpBound(ch, ROUNDS, 1, TN, TD, -1, wk); Frac f = boundFrac(r, true); printf("  KID (%d,0)=%s (%d,1)=%s : bound %s (round %d) %s\n", a, b0 == nbk ? "N" : to_string(b0).c_str(), a, b1 == nbk ? (b0 == nbk ? "N'" : "N") : to_string(b1).c_str(), fracStr(f).c_str(), r.bestRound, (r.feasible && r.first[0] >= 0) ? "closed" : "open"); }
      continue; }
    SymGroup G; unordered_set<string> symSeen; ll symDup = 0;
    if (SYMD >= 0) { double ts = omp_get_wtime(); symEnumerate(root.blk, G, 4000000); printf("  affine maps fixing the node: %zu%s (%.1f s)\n", G.inv.size(), G.capped ? " (list cut off)" : "", omp_get_wtime() - ts); fflush(stdout); }
    // --estimate P : Knuth's random-probe estimate of the size of the tree (no proof value; planning only). Probe p uses the seed (SEED, p), so the estimate does not depend on the number of threads.
    if (EST > 0) { vector<double> sL(threads, 0), sL2(threads, 0), sI(threads, 0), mxL(threads, 0); vector<ll> sD(threads, 0);
      #pragma omp parallel
      { FPWork ws; int t = omp_get_thread_num(); vector<Open> kids;
        #pragma omp for schedule(dynamic, 4)
        for (int p = 0; p < EST; p++) { mt19937_64 rng((unsigned long long)SEED * 1000003ULL + (unsigned long long)p); Open cur = root; double w = 1, L = 0, I = 0; int dep = 0;
          while (true) { kids.clear(); Stats s2; expand(cur.blk, cur.nb, cur.dir, dep, s2, ws, [&](const Open& ch) { kids.push_back(ch); }); I += w; L += w * (double)(s2.d[dep + 1].leaves + s2.d[dep + 1].complete);
            if (kids.empty() || dep >= 60) break; w *= (double)kids.size(); cur = kids[rng() % kids.size()]; dep++; }
          sL[t] += L; sL2[t] += L * L; sI[t] += I; sD[t] += dep; mxL[t] = max(mxL[t], L); } }
      double L = 0, L2 = 0, I = 0, mx = 0; ll D = 0; for (int t = 0; t < threads; t++) { L += sL[t]; L2 += sL2[t]; I += sI[t]; D += sD[t]; mx = max(mx, mxL[t]); }
      double mean = L / EST, se = sqrt(max(0.0, (L2 / EST - mean * mean) / max(1, EST - 1)));
      printf("ESTIMATE node %d at TAU = %lld/%lld: probes %d, leaves %.4g +- %.2g (standard error), inner nodes %.4g, mean probe depth %.1f, largest single probe %.4g, %.1f s wall, %d threads\n", me, (ll)TN[0], (ll)TD[0], EST, mean, se, I / EST, (double)D / EST, mx, omp_get_wtime() - t0, threads); fflush(stdout); continue; }
    if (!certPrefix.empty()) { FILE* o = certStream ? certStream : fopen((certPrefix + "_node" + to_string(me) + ".txt").c_str(), "w"); int nextId = 1; FPWork wsc; certDfs(o, root, 0, nextId, 0, tot, wsc); if (certStream) fflush(o); else fclose(o); frontier.clear(); }
    // breadth first
    while (!frontier.empty() && (frontier.size() < FSPLIT || depth < BFSD) && !stopNow()) { vector<Open> next; vector<Stats> ts(threads);
      #pragma omp parallel
      { FPWork ws; vector<Open> mine; Stats& st = ts[omp_get_thread_num()];
        #pragma omp for schedule(dynamic, 1) nowait
        for (size_t i = 0; i < frontier.size(); i++) expand(frontier[i].blk, frontier[i].nb, frontier[i].dir, depth, st, ws, [&](const Open& ch) { mine.push_back(ch); });
        #pragma omp critical
        next.insert(next.end(), mine.begin(), mine.end()); }
      for (auto& s : ts) tot.merge(s); depth++; double mx = 0; for (auto& o : next) mx = max(mx, o.best);
      // --sym D : open nodes of depth <= D that are images of one another under a map fixing the root are counted once (exploration only: no certificate output for this rule yet)
      if (SYMD >= depth && !G.inv.empty()) { sort(next.begin(), next.end(), [](const Open& a, const Open& b) { return memcmp(a.blk, b.blk, 126) < 0; }); vector<string> keys(next.size());
        #pragma omp parallel for schedule(dynamic, 1)
        for (size_t i = 0; i < next.size(); i++) { uint8_t best[126]; int bg; symCanon(G, next[i].blk, best, bg); keys[i].assign((const char*)best, 126); }
        vector<Open> kept; for (size_t i = 0; i < next.size(); i++) { if (symSeen.insert(keys[i]).second) kept.push_back(next[i]); else symDup++; }
        printf("  depth %d: open children %zu, inequivalent under the maps fixing the root %zu\n", depth, next.size(), kept.size()); next.swap(kept); }
      printf("  depth %d: expanded %zu, open children %zu (largest bound %.4f), leaves so far %lld, %.1f s\n", depth - 1, frontier.size(), next.size(), mx, [&] { ll s = 0; for (auto& d : tot.d) s += d.leaves; return s; }(), omp_get_wtime() - t0); fflush(stdout);
      frontier.swap(next); }
    // --sample m : planning only. After the breadth-first phase, m random frontier nodes are closed depth first; the size of the tree is estimated from them.
    if (SAMPLE > 0 && !frontier.empty()) { size_t F = frontier.size(); mt19937_64 rng((unsigned long long)SEED); shuffle(frontier.begin(), frontier.end(), rng); size_t m = min((size_t)SAMPLE, F); vector<double> lv(m, 0), in(m, 0), op(m, 0);
      #pragma omp parallel
      { FPWork ws;
        #pragma omp for schedule(dynamic, 1)
        for (size_t i = 0; i < m; i++) { Stats st; dfs(frontier[i], depth, st, ws); for (auto& d : st.d) { lv[i] += d.leaves + d.complete; in[i] += d.inner; op[i] += d.open + d.failed; } } }
      double topL = 0, topI = 0; for (auto& d : tot.d) { topL += d.leaves + d.complete; topI += d.inner; }
      double sl = 0, sl2 = 0, si = 0, so = 0, mx = 0; for (size_t i = 0; i < m; i++) { sl += lv[i]; sl2 += lv[i] * lv[i]; si += in[i]; so += op[i]; mx = max(mx, lv[i]); }
      double mean = sl / m, sd = sqrt(max(0.0, (sl2 / m - mean * mean) * m / max<double>(1, m - 1)));
      printf("ESTIMATE node %d at TAU = %lld/%lld: frontier %zu nodes of depth %d (top tree: %.0f leaves, %.0f inner), sample %zu, leaves below the sample %.0f (largest %.0f), open in the sample %.0f; estimated leaves %.4g +- %.2g (standard error), inner nodes %.4g; %.1f s wall, %d threads\n", me, (ll)TN[0], (ll)TD[0], F, depth, topL, topI, m, sl, mx, so, topL + F * mean, F * sd / sqrt((double)m), topI + F * si / m, omp_get_wtime() - t0, threads); fflush(stdout); continue; }
    // depth first below every frontier node
    if (!frontier.empty()) { sort(frontier.begin(), frontier.end(), [](const Open& a, const Open& b) { return a.best > b.best; }); vector<Stats> ts(threads); ll done = 0; double lastPrint = omp_get_wtime();
      printf("  depth-first below %zu frontier nodes of depth %d\n", frontier.size(), depth); fflush(stdout);
      #pragma omp parallel
      { FPWork ws; Stats& st = ts[omp_get_thread_num()];
        #pragma omp for schedule(dynamic, 1)
        for (size_t i = 0; i < frontier.size(); i++) { dfs(frontier[i], depth, st, ws);
          #pragma omp critical
          { done++; double now = omp_get_wtime(); if (now - lastPrint > 60) { lastPrint = now; ll lv = 0, in = 0, op = 0; for (auto& s : ts) for (auto& d : s.d) { lv += d.leaves; in += d.inner; op += d.open; } fprintf(stderr, "  %lld / %zu frontier nodes, inner %lld, leaves %lld, open %lld, %.0f s\n", done, frontier.size(), in + 0, lv, op, now - t0); } } } }
      for (auto& s : ts) tot.merge(s); }
    ll inner = 0, leaves = 0, rleaves = 0, open = 0, failed = 0, complete = 0, evals = 1; Frac maxLeaf; int deepest = 0;
    for (int d = 0; d < 64; d++) { const DStat& s = tot.d[d]; inner += s.inner; leaves += s.leaves; rleaves += s.rleaves; open += s.open; failed += s.failed; complete += s.complete; evals += s.evals; if (maxLeaf < s.maxLeaf) maxLeaf = s.maxLeaf; if (s.inner || s.leaves || s.open) deepest = d;
      if (s.inner || s.leaves || s.rleaves || s.open || s.failed) printf("  depth %2d: inner %lld, leaves %lld, by rule (R) %lld, complete partitions %lld, open %lld%s, failed %lld\n", d, s.inner, s.leaves, s.rleaves, s.complete, s.open, s.open ? (" (largest bound " + to_string(s.maxOpen) + ")").c_str() : "", s.failed); }
    for (int d = 0; d < 64; d++) if (tot.d[d].open || tot.d[d].failed) printf("  example of an open node of depth %d (bound %.4f): %s\n", d, tot.d[d].maxOpen, tot.d[d].example.c_str());
    if (RULEP2) { printf("  rule (P) leaves: verdict E top-complete %lld; verdict E with free class labels %lld; verdict B %lld; by |L| = 0..8:", (ll)P2K[0].load(), (ll)P2K[1].load(), (ll)P2K[2].load()); for (auto& x : P2L) printf(" %lld", (ll)x.load()); printf("; verdict B by K (bound (14175 - 20 K)/3):"); for (int K = 0; K < 40; K++) if (P2B[K].load()) printf(" K=%d: %lld", K, (ll)P2B[K].load()); printf("\n"); }
    bool ok = open == 0 && failed == 0;
    printf("RESULT node %d at TAU = %lld/%lld: %s; inner nodes %lld, leaves %lld, complete partitions %lld, bound evaluations %lld, deepest level %d, largest leaf bound %s; closed by rule (R) %lld (of these by rule (P) %lld); open %lld, failed %lld; rounds %d, direction rule %d, look-ahead %d, %.1f s wall, %d threads\n", me, (ll)TN[0], (ll)TD[0], ok ? "CLOSED" : "NOT CLOSED (time limit or failure)", inner, leaves, complete, evals, deepest, fracStr(maxLeaf).c_str(), rleaves, (ll)PCOUNT.load(), open, failed, ROUNDS, DIRRULE, LOOK, omp_get_wtime() - t0, threads); fflush(stdout);
    if (!ok) rc = 2; }
  return rc; }
