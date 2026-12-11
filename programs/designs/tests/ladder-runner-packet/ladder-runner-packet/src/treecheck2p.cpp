// treecheck2p.cpp : treecheck2.cpp with rule (P) (record RULEP of reductions/rule-P-record.md, version 1) and a rational threshold for it; everything else unchanged.
// A tree with exempt leaves (verdict E of rule (P)) certifies: every pair-free completion of the root with 13440 H_6 > TAU is 2-blind with a top (the checker prints n_E).
// treecheck2.cpp : streaming version of treecheck.cpp (designs agent). Same checks, same file format, but the weights of a leaf are checked and
// discarded as soon as the entry has been read, so that the memory use is about 300 bytes per node of the tree instead of several times the file size,
// and the leaf checks of a batch run in parallel. A file may be given as "-" (standard input), so that a generator can pipe a tree into the checker.
// Format (reductions/d6-code-logs.zip, pb_README.txt; certificate = Section 4a.2 of reductions/d6-light.md):
//   entries "NODE <id>" / "blk <126 chars>" / "W <int>" / "w <a> <+|-> z:val ..." / "sumPstar <int>" / "N <int>", and lines "BRANCH <id> <a>" anywhere.
// Check: the first NODE is the root. A node with a BRANCH line: the direction must be free; all k^2 + k + 1 pair-free placements of its two labels are
// generated here, the blocks of each child renumbered in the order of first appearance, and the child looked up by its block string. A node without
// BRANCH line needs a certificate with (C1), (C2); N is recomputed from the weights (minimum over all placements) and 3360 + 80 N / (3 2^k W) must be
// <= TAU (integer comparison). The stated N and sumPstar are compared with the recomputed ones.
// A node with a line "RULER <id> <p> <u> <v> <n> <a_1> ... <a_n>" (reductions/rule-R-record.md) is a leaf closed by rule (R): the checks 1 to 6 of Section 3 of that note
// (function checkR); no fall-back to the weights of the same entry; BRANCH together with RULER is an error.
// A node with a line "RULEP <id> <p> <u> <v> <h> <nL> <nF>" is a leaf closed by rule (P): the checks 1 to 7 of Section 3 of rule-P-record.md (function checkP); no fall-back
// to the weights of the same entry; an entry may have at most one of BRANCH, RULER, RULEP.
// usage: treecheck2p TAUNUM TAUDEN [--threads T] [--roots NODEFILE] FILE...
//   NODEFILE: lines "... | 126 block ids (-1 free)", or "... | 6 asg_0 ... asg_125", or node lines "6 asg_0 ... asg_125"
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef long long ll; typedef __int128 i128;
static inline int par(int v) { return __builtin_popcount(v) & 1; }
struct Entry { int id = -1; string blk; ll W = 0, sumP = -1, N = -1; bool haveW = false, haveR = false, rFmt = false; int rp = 0, ru = 0, rv = 0; vector<int> rD; bool haveP = false, pFmt = false; int pp = 0, pu = 0, pv = 0, pnL = -1, pnF = -1; string ph; map<pair<int, int>, vector<pair<int, ll>>> w; };   // (a, sign 0:+ 1:-) -> (z, val)
static string canonStr(const string& s) { string o = s; int ren[256]; memset(ren, -1, sizeof ren); int k = 0; const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; for (size_t i = 0; i < s.size(); i++) { if (s[i] == '.') continue; int& t = ren[(unsigned char)s[i]]; if (t < 0) t = k++; o[i] = dig[t]; } return o; }
static int digit(char c) { return c >= '0' && c <= '9' ? c - '0' : 10 + c - 'a'; }
struct Frac { i128 n = 0, d = 1; bool operator<(const Frac& o) const { return n * o.d < o.n * d; } };
static string fracStr(Frac f) { i128 a = f.n, b = f.d; while (b) { i128 t = a % b; a = b; b = t; } if (a == 0) a = 1; char buf[100]; snprintf(buf, sizeof buf, "%lld/%lld = %.6f", (ll)(f.n / a), (ll)(f.d / a), (double)f.n / (double)f.d); return buf; }
static i128 TN, TD;
struct CertRes { bool ok = false, mismatch = false; Frac bound; string err; };
// certificate check; ok iff (C1), (C2) hold and the recomputed bound is <= TAU
static CertRes checkCert(const Entry& e) { CertRes R;
  const string& s = e.blk; if (s.size() != 126) { R.err = "block string of wrong length"; return R; } int k = 0; for (char c : s) if (c != '.') k = max(k, digit(c) + 1); vector<int> F; for (int a = 1; a < 64; a++) { bool f0 = s[2 * (a - 1)] == '.', f1 = s[2 * (a - 1) + 1] == '.'; if (f0 != f1) { R.err = "half placed direction"; return R; } if (f0) F.push_back(a); }
  if (!e.haveW || e.W < 1 || k > 20) { R.err = "no certificate at a leaf (node " + to_string(e.id) + ")"; return R; }
  const int K = 1 << k; int nf = F.size(); vector<int> fidx(64, -1); for (int j = 0; j < nf; j++) fidx[F[j]] = j;
  vector<ll> wt((size_t)2 * nf * K, 0); for (auto& kv : e.w) { int a = kv.first.first, sg = kv.first.second; if (a < 1 || a > 63 || fidx[a] < 0) { R.err = "weight for a direction that is not free"; return R; } for (auto& zv : kv.second) { if (zv.first < 0 || zv.first >= K) { R.err = "pattern out of range"; return R; } wt[((size_t)sg * nf + fidx[a]) * K + zv.first] = zv.second; } }
  for (ll v : wt) if (v < 0 || v > e.W) { R.err = "(C1) fails (node " + to_string(e.id) + ")"; return R; }
  vector<array<int, 64>> bv(k); for (auto& v : bv) v.fill(0);
  for (int a = 1; a < 64; a++) for (int b = 0; b < 2; b++) { char c = s[2 * (a - 1) + b]; if (c == '.') continue; int i = digit(c); for (int x = 0; x < 64; x++) bv[i][x] += (b ? 1 : -1) * (par(a & x) ? -1 : 1); }
  ll sumP = 0;
  for (int z = 0; z < K; z++) { int P[64]; int mx = INT_MIN; for (int x = 0; x < 64; x++) { int v = 0; for (int i = 0; i < k; i++) if (z >> i & 1) v += bv[i][x]; P[x] = v; mx = max(mx, v); } sumP += mx;
    for (int x = 0; x < 64; x++) { int d = mx - P[x]; if (d & 1) { R.err = "parity"; return R; } ll g = d / 2; ll sum = 0; for (int j = 0; j < nf; j++) { int sg = par(F[j] & x) ? 1 : 0; sum += wt[((size_t)sg * nf + j) * K + z]; } if (sum > e.W * g) { R.err = "(C2) fails (node " + to_string(e.id) + ")"; return R; } } }
  ll sumMin = 0;
  for (int j = 0; j < nf; j++) { const ll* wp = &wt[((size_t)0 * nf + j) * K]; const ll* wm = &wt[((size_t)1 * nf + j) * K]; ll best = 0; for (int z = 0; z < K; z++) best += wp[z] + wm[z];
    for (int i = 0; i < k; i++) { ll a1 = 0, a2 = 0; for (int z = 0; z < K; z++) { if (z >> i & 1) { a1 += wp[z]; a2 += wm[z]; } else { a1 += wm[z]; a2 += wp[z]; } } best = min(best, min(2 * a1, 2 * a2)); }
    for (int i = 0; i < k; i++) for (int i2 = 0; i2 < k; i2++) { if (i == i2) continue; ll a = 0; for (int z = 0; z < K; z++) { bool zi = z >> i & 1, zj = z >> i2 & 1; if (zi && !zj) a += wp[z]; else if (!zi && zj) a += wm[z]; } best = min(best, 4 * a); }
    sumMin += best; }
  i128 N = (i128)2 * e.W * sumP + (i128)nf * K * e.W - sumMin;
  if ((e.N >= 0 && (i128)e.N != N) || (e.sumP >= 0 && e.sumP != sumP)) R.mismatch = true;
  R.bound.n = (i128)10080 * K * e.W + (i128)80 * N; R.bound.d = (i128)3 * K * e.W;
  if (R.bound.n * TD > TN * R.bound.d) { R.err = "bound above TAU at a leaf (node " + to_string(e.id) + ")"; return R; }
  R.ok = true; return R; }
// rule (R) (Theorem R of reductions/d6-shallow-addenda.md, Section 4.2, used on a sub-node): plane p + <u, v>, D = directions with both labels placed, class directions of the plane,
// labels of D in exactly three blocks; P_z from these labels alone at the 64 points for the six patterns z other than 000, 111; M_z = maximum over the four points of the plane;
// (R2): P_z(x) <= M_z - 16 at the 60 other points; 3360 + (5/3)(4 sum M_z + 16 (48 - |D|) + 51) <= TAU.
static bool checkR(const Entry& e, string& err) { const string& s = e.blk; int p = e.rp, u = e.ru, v = e.rv; if (s.size() != 126) { err = "block string of wrong length"; return false; }
  if (!e.rFmt) { err = "rule (R): format of the RULER line (node " + to_string(e.id) + ")"; return false; }
  if (u < 1 || u > 63 || v < 1 || v > 63 || u == v || p < 0 || p > 63) { err = "rule (R): bad plane (node " + to_string(e.id) + ")"; return false; }
  bool seen[64]; memset(seen, 0, sizeof seen); char bl[3]; int nb = 0; int vi[3][64]; memset(vi, 0, sizeof vi);
  for (int a : e.rD) { if (a < 1 || a > 63 || seen[a]) { err = "rule (R): bad or repeated direction (node " + to_string(e.id) + ")"; return false; } seen[a] = true;
    if (!par(a & u) && !par(a & v)) { err = "rule (R): a direction of D is not a class direction (node " + to_string(e.id) + ")"; return false; }
    for (int b = 0; b < 2; b++) { char c = s[2 * (a - 1) + b]; if (c == '.') { err = "rule (R): a label of D is not placed (node " + to_string(e.id) + ")"; return false; } int i = 0; while (i < nb && bl[i] != c) i++;
      if (i == nb) { if (nb == 3) { err = "rule (R): more than three blocks (node " + to_string(e.id) + ")"; return false; } bl[nb++] = c; }
      for (int x = 0; x < 64; x++) vi[i][x] += (par(a & x) ^ b) ? 1 : -1; } }
  if (nb != 3) { err = "rule (R): fewer than three blocks (node " + to_string(e.id) + ")"; return false; }
  int pts[4] = {p, p ^ u, p ^ v, p ^ u ^ v}; ll sumM = 0;
  for (int z = 1; z <= 6; z++) { int P[64]; for (int x = 0; x < 64; x++) { P[x] = 0; for (int i = 0; i < 3; i++) if (z >> i & 1) P[x] += vi[i][x]; } int M = INT_MIN; for (int x : pts) M = max(M, P[x]);
    for (int x = 0; x < 64; x++) { if (x == pts[0] || x == pts[1] || x == pts[2] || x == pts[3]) continue; if (P[x] > M - 16) { err = "rule (R): (R2) fails (node " + to_string(e.id) + ")"; return false; } } sumM += M; }
  if (((i128)10080 + 5 * (4 * sumM + 16 * (48 - (ll)e.rD.size()) + 51)) * TD > (i128)3 * TN) { err = "rule (R): value above TAU (node " + to_string(e.id) + ")"; return false; }
  return true; }
// rule (P) (reductions/rule-P-record.md, version 1, Section 3; written from that page): record "RULEP <id> <p> <u> <v> <h> <nL> <nF>".
// Plane {p, p^u, p^v, p^u^v}; class of a class label (a,b): c = 2((a.u) + 2(a.v) - 1) + (a.p + b mod 2); h = six block characters, h[c] = home block of class c:
// exactly three characters, each twice, h0 != h1, h2 != h3, h4 != h5. q_c(x) = +1 if the labels of class c cover the point x of the plane, -1 if not (here it is read off
// the labels themselves: all 16 labels of a class must agree at each of the four points). For the six keep patterns z of the three home blocks: Q_z = sum of q_c over the
// classes with a kept home block; its values on the plane must be 2, 0, 0, -2; x*_z = the point with Q_z = 2.
// Every class label: '.' -> free (nF); in h[c] -> at home; otherwise in L (nL) with k = -(sum_z (z_j - z_m) q_c(x*_z)) if its block is the home block number j (m = number of
// its own home block), and k = -(2 + sum_z (1 - 2 z_m) q_c(x*_z)) / 2 if its block is none of the three; k must be an integer >= 1; K = sum of k.
// nL, nF as stated; nL + nF <= 8. Verdict B: (14175 - 20 K)/3 <= TAU. Verdict E: not B, nL = 0 and (nF = 0 or 14155/3 <= TAU). Otherwise the leaf is not closed.
struct PRes { bool ok = false; int verdict = 0; /* 1 = B, 2 = E */ int nL = 0, nF = 0, K = 0; string err; };
static PRes checkP(const Entry& e) { PRes R; const string& s = e.blk; string at = " (node " + to_string(e.id) + ")"; int p = e.pp, u = e.pu, v = e.pv; const string& h = e.ph;
  if (s.size() != 126) { R.err = "block string of wrong length"; return R; }
  if (!e.pFmt) { R.err = "rule (P): format of the RULEP line" + at; return R; }
  if (p < 0 || p > 63 || u < 1 || u > 63 || v < 1 || v > 63 || u == v) { R.err = "rule (P): bad plane" + at; return R; }
  if (h.size() != 6) { R.err = "rule (P): home string" + at; return R; } for (char c : h) if (c == '.' || !((c >= '0' && c <= '9') || (c >= 'a' && c <= 'z'))) { R.err = "rule (P): home string" + at; return R; }
  char X[3]; int nx = 0, hm[6]; for (int c = 0; c < 6; c++) { int i = 0; while (i < nx && X[i] != h[c]) i++; if (i == nx) { if (nx == 3) { R.err = "rule (P): more than three home blocks" + at; return R; } X[nx++] = h[c]; } hm[c] = i; }
  if (nx != 3) { R.err = "rule (P): fewer than three home blocks" + at; return R; } for (int i = 0; i < 3; i++) { int n = 0; for (int c = 0; c < 6; c++) if (hm[c] == i) n++; if (n != 2) { R.err = "rule (P): a home block without exactly two classes" + at; return R; } }
  if (h[0] == h[1] || h[2] == h[3] || h[4] == h[5]) { R.err = "rule (P): two classes of one type in one home block" + at; return R; }
  int pts[4] = {p, p ^ u, p ^ v, p ^ u ^ v}; int q[6][4]; bool have[6] = {false, false, false, false, false, false}; int cls[126];
  for (int a = 1; a < 64; a++) { int au = par(a & u), av = par(a & v); for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; cls[l] = -1; if (!au && !av) continue; int c = 2 * (au + 2 * av - 1) + ((par(a & p) + b) & 1); cls[l] = c;
      for (int i = 0; i < 4; i++) { int val = ((par(a & pts[i]) + b) & 1) ? 1 : -1; if (!have[c]) q[c][i] = val; else if (q[c][i] != val) { R.err = "rule (P): the labels of a class disagree on the plane" + at; return R; } } have[c] = true; } }
  int xs[7]; for (int z = 1; z <= 6; z++) { int n2 = 0, n0 = 0, nm = 0; xs[z] = -1; for (int i = 0; i < 4; i++) { int Q = 0; for (int c = 0; c < 6; c++) if (z >> hm[c] & 1) Q += q[c][i]; if (Q == 2) { n2++; xs[z] = i; } else if (Q == 0) n0++; else if (Q == -2) nm++; }
    if (n2 != 1 || n0 != 2 || nm != 1) { R.err = "rule (P): the pattern function is not 2, 0, 0, -2 on the plane" + at; return R; } }
  int nL = 0, nF = 0, K = 0;
  for (int l = 0; l < 126; l++) { int c = cls[l]; if (c < 0) continue; char y = s[l]; if (y == '.') { nF++; continue; } if (y == h[c]) continue; int m = hm[c], j = -1; for (int i = 0; i < 3; i++) if (X[i] == y) j = i; int num = 0, k;
    if (j >= 0) { for (int z = 1; z <= 6; z++) num += ((z >> j & 1) - (z >> m & 1)) * q[c][xs[z]]; k = -num; }
    else { for (int z = 1; z <= 6; z++) num += (1 - 2 * (z >> m & 1)) * q[c][xs[z]]; num += 2; if (num & 1) { R.err = "rule (P): k is not an integer" + at; return R; } k = -num / 2; }
    if (k < 1) { R.err = "rule (P): k < 1" + at; return R; } nL++; K += k; }
  R.nL = nL; R.nF = nF; R.K = K;
  if (nL != e.pnL || nF != e.pnF) { R.err = "rule (P): the counts of the record differ from the node (|L| = " + to_string(nL) + ", |F| = " + to_string(nF) + ")" + at; return R; }
  if (nL + nF > 8) { R.err = "rule (P): more than 8 class labels away from home or free" + at; return R; }
  if ((i128)(14175 - 20 * K) * TD <= (i128)3 * TN) { R.ok = true; R.verdict = 1; return R; }
  if (nL == 0 && (nF == 0 || (i128)14155 * TD <= (i128)3 * TN)) { R.ok = true; R.verdict = 2; return R; }
  R.err = "rule (P): bound above TAU and the leaf is not exempt" + at; return R; }struct Small { int id; string blk; bool haveCert; CertRes cr; bool haveR = false, rOK = false; string rErr; bool haveP = false; PRes pr; };
struct Stat { ll inner = 0, leaves = 0, rleaves = 0, bad = 0, missing = 0, mismatchN = 0; Frac maxLeaf; int depth = 0; string firstError; ll pB = 0, pE0 = 0, pE1 = 0; int pMinK = INT_MAX; map<int, ll> pByK; };
struct Tree { vector<Small> ent; unordered_map<string, int> byBlk; unordered_map<int, int> branch; };
static bool check(const Tree& T, int ei, int depth, Stat& st) { const Small& e = T.ent[ei]; st.depth = max(st.depth, depth); auto it = T.branch.find(e.id);
  if (e.haveP) { bool ok = e.pr.ok && it == T.branch.end() && !e.haveR; if (ok) { if (e.pr.verdict == 1) { st.pB++; st.pByK[e.pr.K]++; st.pMinK = min(st.pMinK, e.pr.K); } else if (e.pr.nF == 0) st.pE0++; else st.pE1++; }
    else { st.bad++; if (st.firstError.empty()) st.firstError = !e.pr.ok ? e.pr.err : "RULEP together with BRANCH or RULER for one node (node " + to_string(e.id) + ")"; } return ok; }
  if (e.haveR) { st.rleaves++; bool ok = e.rOK && it == T.branch.end(); if (!ok) { st.bad++; if (st.firstError.empty()) st.firstError = e.rOK ? "BRANCH and RULER for one node (node " + to_string(e.id) + ")" : e.rErr; } return ok; }
  if (it == T.branch.end()) { st.leaves++; bool ok = e.haveCert && e.cr.ok; if (!e.haveCert) { if (st.firstError.empty()) st.firstError = "no certificate at a leaf (node " + to_string(e.id) + ")"; } else { if (e.cr.mismatch) st.mismatchN++; if (st.maxLeaf < e.cr.bound) st.maxLeaf = e.cr.bound; if (!e.cr.ok && st.firstError.empty()) st.firstError = e.cr.err; } if (!ok) st.bad++; return ok; }
  st.inner++; int a = it->second; const string& s = e.blk; if (a < 1 || a > 63 || s[2 * (a - 1)] != '.' || s[2 * (a - 1) + 1] != '.') { st.bad++; if (st.firstError.empty()) st.firstError = "BRANCH on a direction that is not free"; return false; }
  int k = 0; for (char c : s) if (c != '.') k = max(k, digit(c) + 1); const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; bool ok = true; int nchild = 0;
  for (int b0 = 0; b0 <= k; b0++) for (int b1 = 0; b1 <= k; b1++) { if (b0 == b1 && b0 < k) continue; string c = s; c[2 * (a - 1)] = dig[b0]; c[2 * (a - 1) + 1] = dig[(b0 == k && b1 == k) ? k + 1 : b1]; nchild++;
    string cc = canonStr(c); auto ci = T.byBlk.find(cc); if (ci == T.byBlk.end()) { st.missing++; ok = false; if (st.firstError.empty()) st.firstError = "a child of node " + to_string(e.id) + " is not in the file"; continue; }
    if (!check(T, ci->second, depth + 1, st)) ok = false; }
  if (nchild != k * k + k + 1) { ok = false; st.bad++; }
  return ok; }
int main(int argc, char** argv) {
  if (argc < 4) { fprintf(stderr, "usage: treecheck2 TAUNUM TAUDEN [--threads T] [--roots NODEFILE] FILE...   (FILE = - : standard input)\n"); return 1; }
  TN = atoll(argv[1]); TD = atoll(argv[2]); int ai = 3; set<string> want; int threads = 4;
  while (ai < argc && string(argv[ai]).rfind("--", 0) == 0) { string o = argv[ai];
    if (o == "--threads") { threads = atoi(argv[ai + 1]); ai += 2; }
    else if (o == "--roots") { ifstream in(argv[ai + 1]); string line; while (getline(in, line)) { size_t bar = line.rfind('|'); istringstream is(bar == string::npos ? line : line.substr(bar + 1)); vector<int> v; int x; while (is >> x) v.push_back(x); if (v.size() == 127 && v[0] == 6) v.erase(v.begin()); if (v.size() != 126) continue; string s; const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; for (int y : v) s += y < 0 ? '.' : dig[y]; want.insert(canonStr(s)); } ai += 2; }
    else { fprintf(stderr, "unknown option %s\n", o.c_str()); return 1; } }
  omp_set_num_threads(threads);
  ll files = 0, okFiles = 0, totInner = 0, totLeaves = 0, totR = 0, rootsFound = 0, rootsForeign = 0, mism = 0, certs = 0, totPB = 0, totPE0 = 0, totPE1 = 0; map<int, ll> totPK; Frac gmax; set<string> seenRoots; map<pair<ll, ll>, ll> shapes; int nfiles = argc - ai;
  for (; ai < argc; ai++) { string fn = argv[ai]; ifstream fin; istream* in = &cin; if (fn != "-") { fin.open(fn); if (!fin) { printf("FAIL %s: cannot read\n", fn.c_str()); files++; continue; } in = &fin; }
    Tree T; string line; vector<Entry> batch; const size_t B = 512; bool haveCur = false; Entry cur; bool fmtOK = true; string fmtErr;
    auto flush = [&]() { vector<CertRes> res(batch.size());
      #pragma omp parallel for schedule(dynamic, 1)
      for (size_t i = 0; i < batch.size(); i++) if (batch[i].haveW) res[i] = checkCert(batch[i]);
      for (size_t i = 0; i < batch.size(); i++) { Small s; s.id = batch[i].id; s.blk = batch[i].blk; s.haveCert = batch[i].haveW; s.cr = res[i]; if (batch[i].haveR) { s.haveR = true; s.rOK = checkR(batch[i], s.rErr); } if (batch[i].haveP) { s.haveP = true; s.pr = checkP(batch[i]); } if (s.haveCert) certs++; T.ent.push_back(std::move(s)); } batch.clear(); };
    auto finish = [&]() { if (haveCur) { batch.push_back(std::move(cur)); cur = Entry(); haveCur = false; if (batch.size() >= B) flush(); } };
    while (getline(*in, line)) { if (line.empty()) continue; const char* p = line.c_str();
      if (!strncmp(p, "NODE ", 5)) { finish(); haveCur = true; cur.id = atoi(p + 5); }
      else if (!strncmp(p, "BRANCH ", 7)) { int id, a; if (sscanf(p + 7, "%d %d", &id, &a) == 2) { auto it = T.branch.find(id); if (it != T.branch.end() && it->second != a) { fmtOK = false; fmtErr = "two BRANCH lines for one node"; } T.branch[id] = a; } }
      else if (!haveCur) continue;
      else if (!strncmp(p, "blk ", 4)) { cur.blk = string(p + 4); while (!cur.blk.empty() && isspace((unsigned char)cur.blk.back())) cur.blk.pop_back(); }
      else if (!strncmp(p, "W ", 2)) { cur.W = atoll(p + 2); cur.haveW = true; }
      else if (!strncmp(p, "RULER ", 6)) { istringstream is(p + 6); int rid = -1, n = -1; cur.rp = cur.ru = cur.rv = -1; is >> rid >> cur.rp >> cur.ru >> cur.rv >> n; vector<int> d; string tok; bool good = !is.fail(); while (is >> tok) { char* e; long a = strtol(tok.c_str(), &e, 10); if (*e) good = false; d.push_back((int)a); }
        if (cur.haveR) cur.rFmt = false; else cur.rFmt = good && rid == cur.id && n == (int)d.size() && n >= 1 && n <= 48; for (size_t i = 0; i + 1 < d.size(); i++) if (d[i] >= d[i + 1]) cur.rFmt = false; cur.rD = d; cur.haveR = true; }
      else if (!strncmp(p, "RULEP ", 6)) { vector<string> tk; { string t; for (const char* c = p; ; c++) { if (*c == ' ' || *c == 0) { tk.push_back(t); t.clear(); if (!*c) break; } else t += *c; } }
        auto num = [](const string& t, int& out) { if (t.empty() || t.size() > 9) return false; for (char c : t) if (c < '0' || c > '9') return false; out = atoi(t.c_str()); return true; };
        int rid = -1; bool good = tk.size() == 8 && num(tk[1], rid) && num(tk[2], cur.pp) && num(tk[3], cur.pu) && num(tk[4], cur.pv) && num(tk[6], cur.pnL) && num(tk[7], cur.pnF); if (good) cur.ph = tk[5];
        cur.pFmt = good && rid == cur.id && !cur.haveP; cur.haveP = true; }
      else if (!strncmp(p, "sumPstar ", 9)) cur.sumP = atoll(p + 9);
      else if (!strncmp(p, "N ", 2)) cur.N = atoll(p + 2);
      else if (!strncmp(p, "w ", 2)) { char* q; int a = strtol(p + 2, &q, 10); while (*q == ' ') q++; int sg = (*q == '+') ? 0 : 1; q++; auto& v = cur.w[{a, sg}]; while (*q) { while (*q == ' ') q++; if (!*q) break; char* c; long z = strtol(q, &c, 10); if (*c != ':') break; ll val = strtoll(c + 1, &q, 10); v.push_back({(int)z, val}); } } }
    finish(); flush();
    files++; Stat st; bool ok = !T.ent.empty() && fmtOK; if (!fmtOK) st.firstError = fmtErr;
    if (ok) { for (size_t i = 0; i < T.ent.size(); i++) { if (T.ent[i].blk.size() != 126 || canonStr(T.ent[i].blk) != T.ent[i].blk) { ok = false; st.firstError = "block string not canonical or of wrong length (node " + to_string(T.ent[i].id) + ")"; break; } if (!T.byBlk.count(T.ent[i].blk)) T.byBlk[T.ent[i].blk] = i; } }
    // a block string that occurs in several entries: the first entry is used; if any entry with this string is branched, a branched one
    if (ok) for (size_t i = 0; i < T.ent.size(); i++) if (T.branch.count(T.ent[i].id) && !T.branch.count(T.ent[T.byBlk[T.ent[i].blk]].id)) T.byBlk[T.ent[i].blk] = i;
    if (ok) ok = check(T, T.byBlk[T.ent[0].blk], 0, st);
    if (ok) okFiles++; totPB += st.pB; totPE0 += st.pE0; totPE1 += st.pE1; for (auto& kv : st.pByK) totPK[kv.first] += kv.second; totInner += st.inner; totLeaves += st.leaves; totR += st.rleaves; mism += st.mismatchN; if (gmax < st.maxLeaf) gmax = st.maxLeaf; shapes[{st.inner, st.leaves}]++;
    string root = T.ent.empty() ? "" : T.ent[0].blk; if (!want.empty()) { if (want.count(root) && !seenRoots.count(root)) rootsFound++; else rootsForeign++; } seenRoots.insert(root);
    if (!ok) printf("FAIL %s: %s (inner %lld, leaves %lld, bad %lld, missing children %lld)\n", fn.c_str(), st.firstError.c_str(), st.inner, st.leaves, st.bad, st.missing);
    else if (nfiles <= 4) printf("ok %s: inner %lld, leaves by rule (R) %lld, leaves %lld, deepest chain %d, largest leaf bound %s, entries %zu, stated N or sumPstar different from the recomputed: %lld\n", fn.c_str(), st.inner, st.rleaves, st.leaves, st.depth, fracStr(st.maxLeaf).c_str(), T.ent.size(), st.mismatchN);
    if (ok && (st.pB || st.pE0 || st.pE1)) { printf("   %s: leaves by rule (P): verdict B %lld", fn.c_str(), st.pB); for (auto& kv : st.pByK) printf(" [bound (14175 - 20*%d)/3: %lld]", kv.first, kv.second); printf("; EXEMPT leaves n_E = %lld (top-complete %lld, with free class labels %lld)\n", st.pE0 + st.pE1, st.pE0, st.pE1); }
    fflush(stdout); }
  printf("files %lld; valid at TAU = %lld/%lld: %lld; inner nodes %lld, leaves by rule (R) %lld, leaves with a certificate %lld in total; largest leaf bound %s; leaves whose stated N or sumPstar differs from the recomputed value: %lld; certificates read %lld\n", files, (ll)TN, (ll)TD, okFiles, totInner, totR, totLeaves, fracStr(gmax).c_str(), mism, certs);
  printf("(inner nodes, leaves) per file (count):"); for (auto& kv : shapes) printf(" (%lld, %lld): %lld", kv.first.first, kv.first.second, kv.second); printf("\n");
  if (!want.empty()) printf("roots: %zu nodes expected; files whose root is one of them (each counted once): %lld; files with another or a repeated root: %lld; expected nodes without a file: %lld\n", want.size(), rootsFound, rootsForeign, (ll)want.size() - rootsFound);
  printf("rule (P): leaves with verdict B %lld", totPB); for (auto& kv : totPK) printf(" [K = %d: %lld]", kv.first, kv.second); printf("; exempt leaves n_E = %lld (top-complete %lld, with free class labels %lld)\n", totPE0 + totPE1, totPE0, totPE1);
  printf("statement of a valid tree: %s\n", (totPE0 + totPE1) ? "n_E > 0: every pair-free completion of the root with 13440 H_6 > TAU is 2-blind with a top (rule-P-record.md, Section 4)" : "n_E = 0: 13440 H_6 <= TAU for every pair-free completion of the root");
  bool all = okFiles == files && (want.empty() || (rootsFound == (ll)want.size() && rootsForeign == 0)) && mism == 0;
  printf("RESULT: %s\n", all ? "ALL FILES VALID" : "NOT ALL VALID"); return all ? 0 : 2;
}
