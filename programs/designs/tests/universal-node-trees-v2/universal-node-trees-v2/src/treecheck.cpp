// treecheck.cpp : own exact checker (designs agent) of free-direction trees with direct-bound certificates in the file format of the reductions
// agent (reductions/d6-code-logs.zip, pb_README.txt; certificate = Section 4a.2 of reductions/d6-light.md, conventions of d6-direct-bound-vectors.txt).
// Written from those two texts; no code of the reductions agent is used.
// A file: entries "NODE <id> ..." / "blk <126 chars>" / "W <int>" / "w <a> <+|-> z:val ..." / "sumPstar <int>" / "N <int>", and lines "BRANCH <id> <a>".
// Check: the first NODE is the root. A node with a BRANCH line: the direction must be free; all k^2 + k + 1 pair-free placements of its two labels are
// generated here, the blocks of each child renumbered in the order of first appearance, and the child looked up by its block string. A node without
// BRANCH line needs a certificate with (C1), (C2); N is recomputed from the weights (all placements) and the bound 3360 + 80 N / (3 2^k W) must be <= TAU
// (integer comparison). The stated N and sumPstar are compared with the recomputed ones.
// usage: treecheck TAUNUM TAUDEN [--roots NODEFILE] FILE...      NODEFILE: lines "... | 126 block ids (-1 free)": every such node must be the root of
//        exactly one of the files and every file root must be one of these nodes.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 i128;
static inline int par(int v) { return __builtin_popcount(v) & 1; }
struct Entry { int id = -1; string blk; ll W = 0, sumP = -1, N = -1; bool haveW = false; map<pair<int, int>, vector<pair<int, ll>>> w; };   // (a, sign 0:+ 1:-) -> (z, val)
static string canonStr(const string& s) { string o = s; int ren[256]; memset(ren, -1, sizeof ren); int k = 0; const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; for (size_t i = 0; i < s.size(); i++) { if (s[i] == '.') continue; int& t = ren[(unsigned char)s[i]]; if (t < 0) t = k++; o[i] = dig[t]; } return o; }
static int digit(char c) { return c >= '0' && c <= '9' ? c - '0' : 10 + c - 'a'; }
struct Frac { i128 n = 0, d = 1; bool operator<(const Frac& o) const { return n * o.d < o.n * d; } };
static string fracStr(Frac f) { i128 a = f.n, b = f.d; while (b) { i128 t = a % b; a = b; b = t; } if (a == 0) a = 1; char buf[100]; snprintf(buf, sizeof buf, "%lld/%lld = %.6f", (ll)(f.n / a), (ll)(f.d / a), (double)f.n / (double)f.d); return buf; }
struct Stat { ll inner = 0, leaves = 0, bad = 0, missing = 0, mismatchN = 0; Frac maxLeaf; int depth = 0; string firstError; };
static i128 TN, TD;
// certificate check; returns true iff (C1), (C2) hold and the recomputed bound is <= TAU
static bool checkCert(const Entry& e, Stat& st) {
  const string& s = e.blk; int k = 0; for (char c : s) if (c != '.') k = max(k, digit(c) + 1); vector<int> F; for (int a = 1; a < 64; a++) { bool f0 = s[2 * (a - 1)] == '.', f1 = s[2 * (a - 1) + 1] == '.'; if (f0 != f1) { st.firstError = "half placed direction"; return false; } if (f0) F.push_back(a); }
  if (!e.haveW || e.W < 1 || k > 20) { if (st.firstError.empty()) st.firstError = "no certificate at a leaf (node " + to_string(e.id) + ")"; return false; }
  const int K = 1 << k; int nf = F.size(); vector<int> fidx(64, -1); for (int j = 0; j < nf; j++) fidx[F[j]] = j;
  // weights: wt[sign][j][z]
  vector<ll> wt((size_t)2 * nf * K, 0); for (auto& kv : e.w) { int a = kv.first.first, sg = kv.first.second; if (a < 1 || a > 63 || fidx[a] < 0) { st.firstError = "weight for a direction that is not free"; return false; } for (auto& zv : kv.second) { if (zv.first < 0 || zv.first >= K) { st.firstError = "pattern out of range"; return false; } wt[((size_t)sg * nf + fidx[a]) * K + zv.first] = zv.second; } }
  for (ll v : wt) if (v < 0 || v > e.W) { st.firstError = "(C1) fails"; return false; }
  // block vectors: contribution of (a,1) is +chi_a, of (a,0) is -chi_a
  vector<array<int, 64>> bv(k); for (auto& v : bv) v.fill(0);
  for (int a = 1; a < 64; a++) for (int b = 0; b < 2; b++) { char c = s[2 * (a - 1) + b]; if (c == '.') continue; int i = digit(c); for (int x = 0; x < 64; x++) bv[i][x] += (b ? 1 : -1) * (par(a & x) ? -1 : 1); }
  ll sumP = 0;
  for (int z = 0; z < K; z++) { int P[64]; int mx = INT_MIN; for (int x = 0; x < 64; x++) { int v = 0; for (int i = 0; i < k; i++) if (z >> i & 1) v += bv[i][x]; P[x] = v; mx = max(mx, v); } sumP += mx;
    for (int x = 0; x < 64; x++) { int d = mx - P[x]; if (d & 1) { st.firstError = "parity"; return false; } ll g = d / 2; ll sum = 0; for (int j = 0; j < nf; j++) { int sg = par(F[j] & x) ? 1 : 0; sum += wt[((size_t)sg * nf + j) * K + z]; } if (sum > e.W * g) { if (st.firstError.empty()) st.firstError = "(C2) fails (node " + to_string(e.id) + ")"; return false; } } }
  // N = 2 W sumP + |F| K W - sum_a min_o L_a(o)
  ll sumMin = 0;
  for (int j = 0; j < nf; j++) { const ll* wp = &wt[((size_t)0 * nf + j) * K]; const ll* wm = &wt[((size_t)1 * nf + j) * K]; ll best = 0; for (int z = 0; z < K; z++) best += wp[z] + wm[z];   // L(*,*)
    for (int i = 0; i < k; i++) { ll a1 = 0, a2 = 0; for (int z = 0; z < K; z++) { if (z >> i & 1) { a1 += wp[z]; a2 += wm[z]; } else { a1 += wm[z]; a2 += wp[z]; } } best = min(best, min(2 * a1, 2 * a2)); }   // L(i,*), L(*,i)
    for (int i = 0; i < k; i++) for (int i2 = 0; i2 < k; i2++) { if (i == i2) continue; ll a = 0; for (int z = 0; z < K; z++) { bool zi = z >> i & 1, zj = z >> i2 & 1; if (zi && !zj) a += wp[z]; else if (!zi && zj) a += wm[z]; } best = min(best, 4 * a); }   // L(i,j)
    sumMin += best; }
  i128 N = (i128)2 * e.W * sumP + (i128)nf * K * e.W - sumMin;
  if ((e.N >= 0 && (i128)e.N != N) || (e.sumP >= 0 && e.sumP != sumP)) st.mismatchN++;
  Frac b; b.n = (i128)10080 * K * e.W + (i128)80 * N; b.d = (i128)3 * K * e.W; if (st.maxLeaf < b) st.maxLeaf = b;
  if (b.n * TD > TN * b.d) { if (st.firstError.empty()) st.firstError = "bound above TAU at a leaf (node " + to_string(e.id) + ")"; return false; }
  return true; }
struct Tree { vector<Entry> ent; map<string, int> byBlk; map<int, int> branch; map<int, int> byId; };
static bool check(const Tree& T, int ei, int depth, Stat& st) { const Entry& e = T.ent[ei]; st.depth = max(st.depth, depth); auto it = T.branch.find(e.id);
  if (it == T.branch.end()) { st.leaves++; bool ok = checkCert(e, st); if (!ok) st.bad++; return ok; }
  st.inner++; int a = it->second; const string& s = e.blk; if (a < 1 || a > 63 || s[2 * (a - 1)] != '.' || s[2 * (a - 1) + 1] != '.') { st.bad++; if (st.firstError.empty()) st.firstError = "BRANCH on a direction that is not free"; return false; }
  int k = 0; for (char c : s) if (c != '.') k = max(k, digit(c) + 1); const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; bool ok = true; int nchild = 0;
  for (int b0 = 0; b0 <= k; b0++) for (int b1 = 0; b1 <= k; b1++) { if (b0 == b1 && b0 < k) continue; string c = s; c[2 * (a - 1)] = dig[b0]; c[2 * (a - 1) + 1] = dig[(b0 == k && b1 == k) ? k + 1 : b1]; nchild++;
    string cc = canonStr(c); auto ci = T.byBlk.find(cc); if (ci == T.byBlk.end()) { st.missing++; ok = false; if (st.firstError.empty()) st.firstError = "a child of node " + to_string(e.id) + " is not in the file"; continue; }
    if (!check(T, ci->second, depth + 1, st)) ok = false; }
  if (nchild != k * k + k + 1) { ok = false; st.bad++; }
  return ok; }
int main(int argc, char** argv) {
  if (argc < 4) { fprintf(stderr, "usage: treecheck TAUNUM TAUDEN [--roots NODEFILE] FILE...\n"); return 1; }
  TN = atoll(argv[1]); TD = atoll(argv[2]); int ai = 3; set<string> want; if (string(argv[ai]) == "--roots") { ifstream in(argv[ai + 1]); string line; while (getline(in, line)) { size_t bar = line.rfind('|'); if (bar == string::npos) continue; istringstream is(line.substr(bar + 1)); string s; int x, n = 0; const char* dig = "0123456789abcdefghijklmnopqrstuvwxyz"; while (n < 126 && is >> x) { s += x < 0 ? '.' : dig[x]; n++; } if (n == 126) want.insert(canonStr(s)); } ai += 2; }
  ll files = 0, okFiles = 0, totInner = 0, totLeaves = 0, rootsFound = 0, rootsForeign = 0, mism = 0; Frac gmax; set<string> seenRoots; map<pair<ll, ll>, ll> shapes;
  for (; ai < argc; ai++) { ifstream in(argv[ai]); if (!in) continue; Tree T; string line; Entry* cur = nullptr; vector<pair<int, int>> br;
    while (getline(in, line)) { istringstream is(line); string t; if (!(is >> t)) continue;
      if (t == "NODE") { T.ent.emplace_back(); cur = &T.ent.back(); is >> cur->id; }
      else if (t == "BRANCH") { int id, a; is >> id >> a; br.push_back({id, a}); }
      else if (!cur) continue;
      else if (t == "blk") { is >> cur->blk; }
      else if (t == "W") { is >> cur->W; cur->haveW = true; }
      else if (t == "sumPstar") is >> cur->sumP;
      else if (t == "N") is >> cur->N;
      else if (t == "w") { int a; string sg; is >> a >> sg; auto& v = cur->w[{a, sg == "+" ? 0 : 1}]; string zv; while (is >> zv) { size_t c = zv.find(':'); v.push_back({atoi(zv.substr(0, c).c_str()), atoll(zv.substr(c + 1).c_str())}); } } }
    files++; Stat st; bool ok = !T.ent.empty();
    if (ok) { for (size_t i = 0; i < T.ent.size(); i++) { if (T.ent[i].blk.size() != 126 || canonStr(T.ent[i].blk) != T.ent[i].blk) { ok = false; st.firstError = "block string not canonical or of wrong length (node " + to_string(T.ent[i].id) + ")"; break; } if (!T.byBlk.count(T.ent[i].blk)) T.byBlk[T.ent[i].blk] = i; T.byId[T.ent[i].id] = i; }
      for (auto& b : br) { if (T.branch.count(b.first) && T.branch[b.first] != b.second) { ok = false; st.firstError = "two BRANCH lines for one node"; } T.branch[b.first] = b.second; } }
    // a block string that occurs in several entries: the first entry is used; if any entry with this string is branched, use a branched one
    if (ok) for (size_t i = 0; i < T.ent.size(); i++) if (T.branch.count(T.ent[i].id) && !T.branch.count(T.ent[T.byBlk[T.ent[i].blk]].id)) T.byBlk[T.ent[i].blk] = i;
    if (ok) ok = check(T, T.byBlk[T.ent[0].blk], 0, st);     // the root is the block string of the first NODE entry
    if (ok) okFiles++; totInner += st.inner; totLeaves += st.leaves; mism += st.mismatchN; if (gmax < st.maxLeaf) gmax = st.maxLeaf; shapes[{st.inner, st.leaves}]++;
    string root = T.ent.empty() ? "" : T.ent[0].blk; if (!want.empty()) { if (want.count(root) && !seenRoots.count(root)) rootsFound++; else rootsForeign++; } seenRoots.insert(root);
    if (!ok) printf("FAIL %s: %s (inner %lld, leaves %lld, bad %lld, missing children %lld)\n", argv[ai], st.firstError.c_str(), st.inner, st.leaves, st.bad, st.missing);
    else if (argc - 3 <= 4) printf("ok %s: inner %lld, leaves %lld, deepest chain %d, largest leaf bound %s, entries %zu, stated N or sumPstar different from the recomputed: %lld\n", argv[ai], st.inner, st.leaves, st.depth, fracStr(st.maxLeaf).c_str(), T.ent.size(), st.mismatchN); }
  printf("files %lld; valid at TAU = %lld/%lld: %lld; inner nodes %lld, leaves %lld in total; largest leaf bound %s; leaves whose stated N or sumPstar differs from the recomputed value: %lld\n", files, (ll)TN, (ll)TD, okFiles, totInner, totLeaves, fracStr(gmax).c_str(), mism);
  printf("(inner nodes, leaves) per file (count):"); for (auto& kv : shapes) printf(" (%lld, %lld): %lld", kv.first.first, kv.first.second, kv.second); printf("\n");
  if (!want.empty()) printf("roots: %zu nodes expected; files whose root is one of them (each counted once): %lld; files with another or a repeated root: %lld; expected nodes without a file: %lld\n", want.size(), rootsFound, rootsForeign, (ll)want.size() - rootsFound);
  bool all = okFiles == files && (want.empty() || (rootsFound == (ll)want.size() && rootsForeign == 0)) && mism == 0;
  printf("RESULT: %s\n", all ? "ALL FILES VALID" : "NOT ALL VALID"); return all ? 0 : 2;
}
