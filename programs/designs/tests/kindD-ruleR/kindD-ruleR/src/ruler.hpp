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
// the test for a given plane and a given set D (also used to re-check a record): three blocks, (R2), value
static bool ruleRCheck(const int8_t* blk, int p, int u, int v, const std::vector<int>& D) {
  if (u <= 0 || v <= 0 || u == v || u > 63 || v > 63 || p < 0 || p > 63) return false; int bl[3], nb3 = 0; int vi[3][64]; memset(vi, 0, sizeof vi); bool seen[64]; memset(seen, 0, sizeof seen);
  for (int a : D) { if (a < 1 || a > 63 || seen[a]) return false; seen[a] = true; if (!r_par(a & u) && !r_par(a & v)) return false;
    for (int b = 0; b < 2; b++) { int B = blk[2 * (a - 1) + b]; if (B < 0) return false; int i = 0; while (i < nb3 && bl[i] != B) i++; if (i == nb3) { if (nb3 == 3) return false; bl[nb3++] = B; }
      for (int x = 0; x < 64; x++) vi[i][x] += ((r_par(a & x) ^ b) == 1) ? 1 : -1; } }
  if (nb3 != 3) return false; int pts[4] = {p, p ^ u, p ^ v, p ^ u ^ v}; bool inPi[64]; memset(inPi, 0, sizeof inPi); for (int x : pts) inPi[x] = true; long sumM = 0;
  for (int z = 1; z <= 6; z++) { int M = INT_MIN; for (int x : pts) { int s = 0; for (int i = 0; i < 3; i++) if (z >> i & 1) s += vi[i][x]; M = std::max(M, s); }
    for (int x = 0; x < 64; x++) if (!inPi[x]) { int s = 0; for (int i = 0; i < 3; i++) if (z >> i & 1) s += vi[i][x]; if (s > M - 16) return false; } sumM += M; }
  // 3360 + (5/3)(4 sum M_z + 16 (48 - |D|) + 51) <= tau
  return ((__int128)10080 + 5 * (4 * sumM + 16 * (48 - (long)D.size()) + 51)) * R_TD <= (__int128)3 * R_TN; }
// D for a plane: the placed class directions whose two labels lie in the majority blocks of their classes, if these blocks form a top (three blocks, two non-complementary classes each)
static bool ruleRSet(const int8_t* blk, int p, int u, int v, std::vector<int>& D) { int cnt[6][64]; memset(cnt, 0, sizeof cnt); int cls[126];
  for (int a = 1; a < 64; a++) { int t = r_par(a & u) + 2 * r_par(a & v); for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; cls[l] = -1; if (!t || blk[l] < 0) continue; cls[l] = 2 * (t - 1) + (r_par(a & p) ^ b); cnt[cls[l]][blk[l]]++; } }
  int m[6]; for (int c = 0; c < 6; c++) { m[c] = -1; int best = 0; for (int B = 0; B < 64; B++) if (cnt[c][B] > best) { best = cnt[c][B]; m[c] = B; } if (m[c] < 0) return false; }
  for (int t = 0; t < 3; t++) if (m[2 * t] == m[2 * t + 1]) return false; for (int c = 0; c < 6; c++) { int n = 0; for (int c2 = 0; c2 < 6; c2++) if (m[c2] == m[c]) n++; if (n != 2) return false; }
  D.clear(); for (int a = 1; a < 64; a++) { int l = 2 * (a - 1); if (cls[l] < 0 || cls[l + 1] < 0) continue; if (blk[l] == m[cls[l]] && blk[l + 1] == m[cls[l + 1]]) D.push_back(a); }
  return true; }
// candidate planes of a root: the planes with the largest number of conforming class directions (all 10,416 planes are tried once)
static void ruleRInit(const int8_t* blk, int keepBelowMax) { RPLANES.clear(); std::vector<std::pair<int, RPlane>> all; int mx = 0;
  for (int u = 1; u < 64; u++) for (int v = u + 1; v < 64; v++) { if ((u ^ v) < v) continue; for (int p = 0; p < 64; p++) { if ((p ^ u) < p || (p ^ v) < p || (p ^ u ^ v) < p) continue; std::vector<int> D; if (!ruleRSet(blk, p, u, v, D)) continue; all.push_back({(int)D.size(), RPlane{p, u, v}}); mx = std::max(mx, (int)D.size()); } }
  for (auto& x : all) if (x.first >= mx - keepBelowMax && x.first >= 12) RPLANES.push_back(x.second);
  printf("  rule (R): %zu candidate planes (largest number of conforming class directions at the root: %d)", RPLANES.size(), mx); for (size_t i = 0; i < RPLANES.size() && i < 4; i++) printf(" [p=%d u=%d v=%d]", RPLANES[i].p, RPLANES[i].u, RPLANES[i].v); printf("\n"); }
static bool ruleR(const int8_t* blk, RRec* rec) { std::vector<int> D; for (const RPlane& pl : RPLANES) { if (!ruleRSet(blk, pl.p, pl.u, pl.v, D)) continue; if ((int)D.size() < 24) continue; if (ruleRCheck(blk, pl.p, pl.u, pl.v, D)) { if (rec) { rec->p = pl.p; rec->u = pl.u; rec->v = pl.v; rec->D = D; } return true; } } return false; }
