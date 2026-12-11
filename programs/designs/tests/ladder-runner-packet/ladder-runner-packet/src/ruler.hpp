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
// rule (P) in the form of reductions/rule-P-record.md (version 1): record "RULEP <id> <p> <u> <v> <h> <nL> <nF>"; exploration, no checker of mine yet.
// A plane (p,u,v) with the class numbering c(a,b) = 2((a.u) + 2(a.v) - 1) + (a.p + b mod 2), the home blocks m[0..5] of the six classes (three different blocks, each the home
// of two classes of different type), L = the placed class labels outside their home block, F = the free class labels, |L| + |F| <= 8.
// k_l = 1 if the block of l is none of the three home blocks, else 2 or 4 by the formula of the page (step (g) of Theorem P); K = sum of k_l; beta_0 = (14175 - 20 K)/3.
// Verdict B (bounded): beta_0 <= tau. Verdict E (exempt): not B, L empty and (F empty or 14155/3 <= tau): every completion above tau is 2-blind with the top.
// Return: -1 not closed by the rule; 0 = E with F empty (top-complete); 1 = E with free class labels; 2 = B.
struct PRec { int p = 0, u = 0, v = 0, m[6] = {0, 0, 0, 0, 0, 0}, L = 0, F = 0, K = 0; };
static int P_MAXF = 8;   // exploration: the rule is used only at nodes with at most P_MAXF free class labels (8 = the rule of the page)
static inline bool rpCovers(int c, int i) { int ty = c / 2, g = c & 1, au = (ty + 1) & 1, av = (ty + 1) >> 1; return ((au & i) ^ (av & (i >> 1)) ^ g) == 1; }
static int rulePEval(const int8_t* blk, const RPlane& pl, const int* m, PRec* rec) {
  int X[3], nx = 0, t[6]; for (int c = 0; c < 6; c++) { int i = 0; while (i < nx && X[i] != m[c]) i++; if (i == nx) { if (nx == 3) return -1; X[nx++] = m[c]; } t[c] = i; }
  if (nx != 3) return -1; for (int i = 0; i < 3; i++) { int n = 0; for (int c = 0; c < 6; c++) if (t[c] == i) n++; if (n != 2) return -1; }
  if (t[0] == t[1] || t[2] == t[3] || t[4] == t[5]) return -1;
  int xs[7]; for (int z = 1; z <= 6; z++) { int n2 = 0, n0 = 0, nm = 0; xs[z] = -1; for (int i = 0; i < 4; i++) { int Q = 0; for (int c = 0; c < 6; c++) if (z >> t[c] & 1) Q += rpCovers(c, i) ? 1 : -1; if (Q == 2) { n2++; xs[z] = i; } else if (Q == 0) n0++; else if (Q == -2) nm++; } if (n2 != 1 || n0 != 2 || nm != 1) return -1; }
  int L = 0, F = 0, K = 0;
  for (int a = 1; a < 64; a++) { int au = r_par(a & pl.u), av = r_par(a & pl.v); if (!au && !av) continue; for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b, c = 2 * (au + 2 * av - 1) + (r_par(a & pl.p) ^ b);
      if (blk[l] < 0) { F++; continue; } if (blk[l] == m[c]) continue; int hh = t[c], j = -1; for (int i = 0; i < 3; i++) if (X[i] == blk[l]) j = i; int num = 0, k;
      if (j < 0) { for (int z = 1; z <= 6; z++) num += (1 - 2 * (z >> hh & 1)) * (rpCovers(c, xs[z]) ? 1 : -1); num += 2; if ((num & 1) || num >= 0) return -1; k = -num / 2; }
      else { for (int z = 1; z <= 6; z++) num += ((z >> j & 1) - (z >> hh & 1)) * (rpCovers(c, xs[z]) ? 1 : -1); if (num >= 0) return -1; k = -num; }
      L++; K += k; } }
  if (L + F > 8 || F > P_MAXF) return -1;
  if (rec) { rec->p = pl.p; rec->u = pl.u; rec->v = pl.v; for (int c = 0; c < 6; c++) rec->m[c] = m[c]; rec->L = L; rec->F = F; rec->K = K; }
  if ((__int128)(14175 - 20 * K) * R_TD <= (__int128)3 * R_TN) return 2;
  if (L == 0 && F == 0) return 0;
  if (L == 0 && (__int128)14155 * R_TD <= (__int128)3 * R_TN) return 1;
  return -1; }
// the record is searched for the candidate planes of the root, with the home block of a class = the block that holds most of its placed labels
static int ruleP2(const int8_t* blk, PRec* rec) { for (const RPlane& pl : RPLANES) { int cnt[6][64]; memset(cnt, 0, sizeof cnt); int F = 0;
    for (int a = 1; a < 64; a++) { int t = r_par(a & pl.u) + 2 * r_par(a & pl.v); if (!t) continue; for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; int c = 2 * (t - 1) + (r_par(a & pl.p) ^ b); if (blk[l] < 0) F++; else cnt[c][blk[l]]++; } }
    if (F > 8) continue; int m[6]; bool ok = true; for (int c = 0; c < 6; c++) { m[c] = -1; int best = 0; for (int B = 0; B < 64; B++) if (cnt[c][B] > best) { best = cnt[c][B]; m[c] = B; } if (m[c] < 0) ok = false; }
    if (!ok) continue; int kd = rulePEval(blk, pl, m, rec); if (kd >= 0) return kd; }
  return -1; }// number of placed class labels of the first candidate plane outside the majority block of their class (-1 if the majority blocks do not form a top)
static int rDefects(const int8_t* blk) { if (RPLANES.empty()) return -1; const RPlane& pl = RPLANES[0]; int cnt[6][64]; memset(cnt, 0, sizeof cnt); int cls[126];
  for (int a = 1; a < 64; a++) { int t = r_par(a & pl.u) + 2 * r_par(a & pl.v); for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; cls[l] = -1; if (!t) continue; cls[l] = 2 * (t - 1) + (r_par(a & pl.p) ^ b); if (blk[l] >= 0) cnt[cls[l]][blk[l]]++; } }
  int m[6]; for (int c = 0; c < 6; c++) { m[c] = -1; int best = 0; for (int B = 0; B < 64; B++) if (cnt[c][B] > best) { best = cnt[c][B]; m[c] = B; } if (m[c] < 0) return -1; }
  for (int t = 0; t < 3; t++) if (m[2 * t] == m[2 * t + 1]) return -1; for (int c = 0; c < 6; c++) { int n = 0; for (int c2 = 0; c2 < 6; c2++) if (m[c2] == m[c]) n++; if (n != 2) return -1; }
  int L = 0; for (int l = 0; l < 126; l++) if (cls[l] >= 0 && blk[l] >= 0 && blk[l] != m[cls[l]]) L++; return L; }// is a a class direction of the first candidate plane?
static inline bool rClassDir(int a) { return !RPLANES.empty() && (r_par(a & RPLANES[0].u) || r_par(a & RPLANES[0].v)); }
// D = the conforming directions, extended greedily by directions of X whenever that keeps (R2) and lowers the value (a direction placed in the three blocks against the top
// adds less than 4 to S); only with R_EXT = 1 (option --ruleRx)
static int R_EXT = 0;
static bool ruleR(const int8_t* blk, RRec* rec) { std::vector<int> D, X; for (const RPlane& pl : RPLANES) { if (!ruleRSet(blk, pl.p, pl.u, pl.v, D, &X)) continue; if ((int)D.size() < 24) continue;
    long S = 0; bool ok = ruleREval(blk, pl.p, pl.u, pl.v, D, S);
    if (R_EXT) for (int e : X) { std::vector<int> D2 = D; D2.insert(std::upper_bound(D2.begin(), D2.end(), e), e); long S2; if (!ruleREval(blk, pl.p, pl.u, pl.v, D2, S2)) continue; if (!ok || ruleRValue3(S2, D2.size()) < ruleRValue3(S, D.size())) { D = D2; S = S2; ok = true; } }
    if (ok && (__int128)ruleRValue3(S, D.size()) * R_TD <= (__int128)3 * R_TN) { if (rec) { rec->p = pl.p; rec->u = pl.u; rec->v = pl.v; rec->D = D; } return true; } } return false; }
