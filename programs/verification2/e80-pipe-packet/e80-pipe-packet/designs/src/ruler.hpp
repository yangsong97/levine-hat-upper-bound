// ruler.hpp : rule (R) = Theorem R of reductions/d6-shallow-addenda.md, Section 4.2 (plane bound), as a leaf rule at tau >= 4725 (designs agent).
// Plane pi = p + <u, v>. A direction a is a class direction if (a.u, a.v) != (0, 0); the class of a label (a, b) is (a.u, a.v, a.p + b): six classes.
// Sub-node mu: the labels of a set D of placed class directions, lying in exactly three blocks B_0, B_1, B_2 of the node.
// P_z(x) = sum over the labels (a, b) of D in the kept blocks of +1 if a.x + b = 1 and -1 otherwise; M_z = max over x in pi, for the six z other than 000, 111.
// (R2): P_z(x) <= M_z - 16 for every x outside pi and these six z.  Value: (1/8) sum M_z + (48 - |D|) / 2 <= 24, i.e. sum M_z + 4 (48 - |D|) <= 192.
// Then 13440 H_6 <= 3360 + (160/3)(24 + 51/32) = 4725 for every completion of the node (every completion of the node is a completion of mu).
struct RRec { int p = 0, u = 0, v = 0; std::vector<int> D; };
struct RPlane { int p, u, v; };
static std::vector<RPlane> RPLANES; static __int128 R_TN = 4725, R_TD = 1;
static inline int r_par(int v) { return __builtin_popcount(v) & 1; }
// evaluation for a given plane and a given set D: false if a formal condition or (R2) fails; S = sum of the six M_z
static bool ruleREval(const int8_t* blk, int p, int u, int v, const std::vector<int>& D, long& S) {
  if (u <= 0 || v <= 0 || u == v || u > 63 || v > 63 || p < 0 || p > 63) return false; int bl[3], nb3 = 0; int vi[3][64]; memset(vi, 0, sizeof vi); bool seen[64]; memset(seen, 0, sizeof seen);
  for (int a : D) { if (a < 1 || a > 63 || seen[a]) return false; seen[a] = true; if (!r_par(a & u) && !r_par(a & v)) return false;
    for (int b = 0; b < 2; b++) { int B = blk[2 * (a - 1) + b]; if (B < 0) return false; int i = 0; while (i < nb3 && bl[i] != B) i++; if (i == nb3) { if (nb3 == 3) return false; bl[nb3++] = B; }
      for (int x = 0; x < 64; x++) vi[i][x] += ((r_par(a & x) ^ b) == 1) ? 1 : -1; } }
  if (nb3 != 3) return false; int pts[4] = {p, p ^ u, p ^ v, p ^ u ^ v}; bool inPi[64]; memset(inPi, 0, sizeof inPi); for (int x : pts) inPi[x] = true; long sumM = 0;
  for (int z = 1; z <= 6; z++) { int M = INT_MIN; for (int x : pts) { int s = 0; for (int i = 0; i < 3; i++) if (z >> i & 1) s += vi[i][x]; M = std::max(M, s); }
    for (int x = 0; x < 64; x++) if (!inPi[x]) { int s = 0; for (int i = 0; i < 3; i++) if (z >> i & 1) s += vi[i][x]; if (s > M - 16) return false; } sumM += M; }
  S = sumM; return true; }
// 3 B_R = 10335 + 20 S + 80 (48 - |D|)
static inline long ruleRValue3(long S, size_t n) { return 10335 + 20 * S + 80 * (48 - (long)n); }
// the test for a given plane and a given set D: three blocks, (R2), value <= tau
static bool ruleRCheck(const int8_t* blk, int p, int u, int v, const std::vector<int>& D) { long S; if (!ruleREval(blk, p, u, v, D, S)) return false; return (__int128)ruleRValue3(S, D.size()) * R_TD <= (__int128)3 * R_TN; }
// D for a plane: the placed class directions whose two labels lie in the majority blocks of their classes, if these blocks form a top (three blocks, two non-complementary classes each)
// X (optional): the other placed class directions with both labels in the three top blocks (not as the top says)
static bool ruleRSet(const int8_t* blk, int p, int u, int v, std::vector<int>& D, std::vector<int>* X = nullptr) { int cnt[6][64]; memset(cnt, 0, sizeof cnt); int cls[126];
  for (int a = 1; a < 64; a++) { int t = r_par(a & u) + 2 * r_par(a & v); for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; cls[l] = -1; if (!t || blk[l] < 0) continue; cls[l] = 2 * (t - 1) + (r_par(a & p) ^ b); cnt[cls[l]][blk[l]]++; } }
  int m[6]; for (int c = 0; c < 6; c++) { m[c] = -1; int best = 0; for (int B = 0; B < 64; B++) if (cnt[c][B] > best) { best = cnt[c][B]; m[c] = B; } if (m[c] < 0) return false; }
  for (int t = 0; t < 3; t++) if (m[2 * t] == m[2 * t + 1]) return false; for (int c = 0; c < 6; c++) { int n = 0; for (int c2 = 0; c2 < 6; c2++) if (m[c2] == m[c]) n++; if (n != 2) return false; }
  D.clear(); if (X) X->clear(); auto top = [&](int B) { for (int c = 0; c < 6; c++) if (m[c] == B) return true; return false; };
  for (int a = 1; a < 64; a++) { int l = 2 * (a - 1); if (cls[l] < 0 || cls[l + 1] < 0) continue; if (blk[l] == m[cls[l]] && blk[l + 1] == m[cls[l + 1]]) D.push_back(a); else if (X && top(blk[l]) && top(blk[l + 1])) X->push_back(a); }
  return true; }
// candidate planes of a root: the planes with the largest number of conforming class directions (all 10,416 planes are tried once)
static void ruleRInit(const int8_t* blk, int keepBelowMax) { RPLANES.clear(); std::vector<std::pair<int, RPlane>> all; int mx = 0;
  for (int u = 1; u < 64; u++) for (int v = u + 1; v < 64; v++) { if ((u ^ v) < v) continue; for (int p = 0; p < 64; p++) { if ((p ^ u) < p || (p ^ v) < p || (p ^ u ^ v) < p) continue; std::vector<int> D; if (!ruleRSet(blk, p, u, v, D)) continue; all.push_back({(int)D.size(), RPlane{p, u, v}}); mx = std::max(mx, (int)D.size()); } }
  for (auto& x : all) if (x.first >= mx - keepBelowMax && x.first >= 12) RPLANES.push_back(x.second);
  printf("  rule (R): %zu candidate planes (largest number of conforming class directions at the root: %d)", RPLANES.size(), mx); for (size_t i = 0; i < RPLANES.size() && i < 4; i++) printf(" [p=%d u=%d v=%d]", RPLANES[i].p, RPLANES[i].u, RPLANES[i].v); printf("\n"); }
// rule (P), exploration only (Theorem P of structure/plateau-exact.md): a node in which all 48 class directions of the plane are placed, three top blocks (majority blocks of the
// six classes, forming a top) and at most 8 class labels L outside their home block: every completion has 13440 H_6 <= 4725 - (20/3) |L|.
static bool ruleP(const int8_t* blk) { for (const RPlane& pl : RPLANES) { int cnt[6][64]; memset(cnt, 0, sizeof cnt); int cls[126]; bool all = true;
    for (int a = 1; a < 64 && all; a++) { int t = r_par(a & pl.u) + 2 * r_par(a & pl.v); for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; cls[l] = -1; if (!t) continue; if (blk[l] < 0) { all = false; break; } cls[l] = 2 * (t - 1) + (r_par(a & pl.p) ^ b); cnt[cls[l]][blk[l]]++; } }
    if (!all) continue; int m[6]; bool ok = true; for (int c = 0; c < 6; c++) { m[c] = -1; int best = 0; for (int B = 0; B < 64; B++) if (cnt[c][B] > best) { best = cnt[c][B]; m[c] = B; } }
    for (int t = 0; t < 3; t++) if (m[2 * t] == m[2 * t + 1]) ok = false; for (int c = 0; c < 6 && ok; c++) { int n = 0; for (int c2 = 0; c2 < 6; c2++) if (m[c2] == m[c]) n++; if (n != 2) ok = false; }
    if (!ok) continue; int L = 0; for (int l = 0; l < 126; l++) if (cls[l] >= 0 && blk[l] != m[cls[l]]) L++;
    if (L <= 8 && (__int128)(14175 - 20 * L) * R_TD <= (__int128)3 * R_TN) return true; }
  return false; }
// is a a class direction of the first candidate plane?
static inline bool rClassDir(int a) { return !RPLANES.empty() && (r_par(a & RPLANES[0].u) || r_par(a & RPLANES[0].v)); }
// D = the conforming directions, extended greedily by directions of X whenever that keeps (R2) and lowers the value (a direction placed in the three blocks against the top
// adds less than 4 to S); only with R_EXT = 1 (option --ruleRx)
static int R_EXT = 0;
static bool ruleR(const int8_t* blk, RRec* rec) { std::vector<int> D, X; for (const RPlane& pl : RPLANES) { if (!ruleRSet(blk, pl.p, pl.u, pl.v, D, &X)) continue; if ((int)D.size() < 24) continue;
    long S = 0; bool ok = ruleREval(blk, pl.p, pl.u, pl.v, D, S);
    if (R_EXT) for (int e : X) { std::vector<int> D2 = D; D2.insert(std::upper_bound(D2.begin(), D2.end(), e), e); long S2; if (!ruleREval(blk, pl.p, pl.u, pl.v, D2, S2)) continue; if (!ok || ruleRValue3(S2, D2.size()) < ruleRValue3(S, D.size())) { D = D2; S = S2; ok = true; } }
    if (ok && (__int128)ruleRValue3(S, D.size()) * R_TD <= (__int128)3 * R_TN) { if (rec) { rec->p = pl.p; rec->u = pl.u; rec->v = pl.v; rec->D = D; } return true; } } return false; }
