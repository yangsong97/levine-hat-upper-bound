// pbb.cpp version 17: version 16 + rule (R) (Theorem R) as a third closing rule in rec mode, switched on by the environment variable PBBRULER=1 (without it: unchanged).
// pbb.cpp : direct bound (Theorem 5 of reductions/d6-light.md, weights by fictitious play) with branching on free directions.
// Measurement tool (floating point output). Input: partitions "d asg_0 ... asg_{n-1}"; the labels of the directions a with a.t = 1 for all
// normals t are treated as unplaced.
// usage: pbb PLACED R TAU MODE [ARG] < nodes     PLACED = groups of normals separated by '+', e.g. "32+16" (two hyperplanes), "32+16,8" (a hyperplane
//   and a 4-flat): a direction is placed iff it lies in the flat {a : a.t = 0 for all t of the group} of some group.
//   MODE list : print the bound of every node; with PBBDUMP=<file> PBBSRC=<tag> the certificate of the best round of every node is appended to <file>
//   MODE scan : for every node with bound > TAU and every free direction a: the largest bound over the k^2+k+1 pair-free placements of a
//   (with PBBDUMP in rec mode: one thread; every evaluated node is dumped with its certificate, and a line "BRANCH <id> <direction>" follows
//    every node that is branched; tree_check.py verifies such a file in exact arithmetic)
//   MODE rec  : recursive branching (direction chosen by rule ARG: 0 = first free direction, 1 = direction with the smallest weight total
//               in the parent's best system, 2 = the largest, 3 = look-ahead: the direction with the fewest children whose bound, computed with
//               R/4 rounds, is above TAU, ties broken by the smaller largest child bound) until every child has bound <= TAU; prints the number
//               of bound evaluations (look-ahead evaluations are counted separately) and the depth.
//   The choice of the direction is a heuristic only: a tree file is valid or not whatever rule produced it (tree_check_stream.py decides).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef long long ll;
static inline int par(int v) { return __builtin_parity(v); }
struct Res { double T, FP; int k, nf; vector<ll> wtot; vector<int> freeA; };
static FILE *DUMP = nullptr; static string dumpSrc; static int dumpId = 0;   // PBBDUMP=<file> PBBSRC=<tag>: append certificates (list mode)
static bool noDump = false;   // set while rule 3 looks ahead: those evaluations are not part of the tree and are not dumped
static Res boundFP(int d, const vector<int> &asg0, int R, double tau) {
    const int M = 1 << d, n = 2 * (M - 1); Res o{};
    vector<int> freeA; map<int, int> ren; vector<vector<int>> v;
    for (int a = 1; a < M; a++) { if (asg0[2 * (a - 1)] < 0) { freeA.push_back(a); continue; }
        for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b; if (!ren.count(asg0[l])) { int id = (int)ren.size(); ren[asg0[l]] = id; v.push_back(vector<int>(M, 0)); }
            int id = ren[asg0[l]]; for (int x = 0; x < M; x++) v[id][x] += (b ? 1 : -1) * (par(a & x) ? -1 : 1); } }
    const int nf = (int)freeA.size(), k = (int)v.size(); const ll K = 1LL << k;
    vector<int> cls(M); vector<unsigned> csig; { map<unsigned, int> cm; for (int x = 0; x < M; x++) { unsigned s = 0; for (int j = 0; j < nf; j++) if (par(freeA[j] & x)) s |= 1u << j; if (!cm.count(s)) { int id = (int)cm.size(); cm[s] = id; csig.push_back(s); } cls[x] = cm[s]; } }
    const int nC = (int)csig.size();
    vector<int> g((size_t)K * nC); vector<int8_t> sgn((size_t)nf * K); vector<int> gam((size_t)nf * K); ll sumP = 0; vector<int> Pz(M);
    for (ll z = 0; z < K; z++) { for (int x = 0; x < M; x++) Pz[x] = 0; for (int i = 0; i < k; i++) if (z >> i & 1) for (int x = 0; x < M; x++) Pz[x] += v[i][x];
        int ps = INT_MIN; for (int x = 0; x < M; x++) ps = max(ps, Pz[x]); sumP += ps; int *gz = &g[(size_t)z * nC]; for (int c = 0; c < nC; c++) gz[c] = INT_MAX;
        for (int x = 0; x < M; x++) { int gp = ps - Pz[x]; gz[cls[x]] = min(gz[cls[x]], gp / 2); }
        for (int j = 0; j < nf; j++) { int gp = INT_MAX, gm = INT_MAX; for (int c = 0; c < nC; c++) { if (csig[c] >> j & 1) gm = min(gm, gz[c]); else gp = min(gp, gz[c]); }
            sgn[(size_t)j * K + z] = gp > 0 ? 1 : gm > 0 ? -1 : 0; gam[(size_t)j * K + z] = max(gp, gm); } }
    vector<int> oType(nf), oI(nf), oJ(nf);
    auto evalN = [&](const vector<ll> &w, ll W) -> long double {
        long double N = 2.0L * (long double)W * (long double)sumP + (long double)nf * (long double)K * (long double)W;
        vector<ll> S1p(k), S0p(k), S1m(k), S0m(k), A((size_t)k * k), B((size_t)k * k);
        for (int j = 0; j < nf; j++) { fill(S1p.begin(), S1p.end(), 0); fill(S0p.begin(), S0p.end(), 0); fill(S1m.begin(), S1m.end(), 0); fill(S0m.begin(), S0m.end(), 0); fill(A.begin(), A.end(), 0); fill(B.begin(), B.end(), 0); ll tot = 0;
            for (ll z = 0; z < K; z++) { ll wv = w[(size_t)j * K + z]; if (!wv) continue; int s = sgn[(size_t)j * K + z]; tot += wv;
                if (s > 0) { for (int i = 0; i < k; i++) { if (z >> i & 1) { S1p[i] += wv; for (int i2 = 0; i2 < k; i2++) if (!(z >> i2 & 1)) A[(size_t)i * k + i2] += wv; } else S0p[i] += wv; } }
                else { for (int i = 0; i < k; i++) { if (z >> i & 1) S1m[i] += wv; else { S0m[i] += wv; for (int i2 = 0; i2 < k; i2++) if (z >> i2 & 1) B[(size_t)i * k + i2] += wv; } } } }
            ll best = tot; int bt = 3, bi = -1, bj = -1;
            for (int i = 0; i < k; i++) { ll L1 = 2 * (S1p[i] + S0m[i]); if (L1 < best) { best = L1; bt = 1; bi = i; } ll L2 = 2 * (S1m[i] + S0p[i]); if (L2 < best) { best = L2; bt = 2; bj = i; bi = -1; } }
            for (int i = 0; i < k; i++) for (int i2 = 0; i2 < k; i2++) if (i != i2) { ll L = 4 * (A[(size_t)i * k + i2] + B[(size_t)i * k + i2]); if (L < best) { best = L; bt = 0; bi = i; bj = i2; } }
            oType[j] = bt; oI[j] = bi; oJ[j] = bj; N -= (long double)best; }
        return N; };
    auto units = [&](long double N, ll W) { return 3360.0 + 13440.0 / (2.0 * n) * (double)(N / (2.0L * (long double)K * (long double)W)); };
    vector<ll> w((size_t)nf * K, 0); o.T = units(evalN(w, 1), 1); o.k = k; o.nf = nf; o.freeA = freeA; o.wtot.assign(nf, 0);
    vector<ll> u((size_t)nf * K, 0); ll W = 0; double best = o.T; vector<int> rho(nC); vector<array<ll, 3>> ord; vector<ll> bestw = w; ll bestW = 1;
    for (int r = 1; r <= R && nf > 0 && best > tau; r++) {
        for (ll z = 0; z < K; z++) { ord.clear(); for (int j = 0; j < nf; j++) if (gam[(size_t)j * K + z] > 0) ord.push_back({-u[(size_t)j * K + z], gam[(size_t)j * K + z], j}); if (ord.empty()) continue; sort(ord.begin(), ord.end());
            const int *gz = &g[(size_t)z * nC]; for (int c = 0; c < nC; c++) rho[c] = gz[c];
            for (auto &e : ord) { int j = (int)e[2]; int s = sgn[(size_t)j * K + z]; bool ok = true; for (int c = 0; c < nC && ok; c++) { bool in = (csig[c] >> j & 1) ? (s < 0) : (s > 0); if (in && rho[c] < 1) ok = false; }
                if (ok) { w[(size_t)j * K + z] += r; for (int c = 0; c < nC; c++) { bool in = (csig[c] >> j & 1) ? (s < 0) : (s > 0); if (in) rho[c]--; } } } }
        W += r; double b = units(evalN(w, W), W); if (b < best) { best = b; bestw = w; bestW = W; for (int j = 0; j < nf; j++) { ll t = 0; for (ll z = 0; z < K; z++) t += w[(size_t)j * K + z]; o.wtot[j] = t; } }
        for (int j = 0; j < nf; j++) for (ll z = 0; z < K; z++) { int s = sgn[(size_t)j * K + z]; if (!s) continue; ll add = 0;
            if (oType[j] == 0) { bool zi = z >> oI[j] & 1, zj = z >> oJ[j] & 1; if ((s > 0 && zi && !zj) || (s < 0 && !zi && zj)) add = 4 * r; }
            else if (oType[j] == 1) { bool zi = z >> oI[j] & 1; if ((s > 0 && zi) || (s < 0 && !zi)) add = 2 * r; }
            else if (oType[j] == 2) { bool zj = z >> oJ[j] & 1; if ((s < 0 && zj) || (s > 0 && !zj)) add = 2 * r; }
            else add = r;
            u[(size_t)j * K + z] += add; } }
    o.FP = best;
    if (DUMP && !noDump) {   // certificate of the best round in the format of reductions/d6-direct-bound-vectors.txt (list mode only, one thread)
        long double Nld = evalN(bestw, bestW); ll Nint = (ll)llroundl(Nld);
        fprintf(DUMP, "NODE %d level=%d source=%s\nblk ", ++dumpId, d, dumpSrc.c_str());
        for (int a = 1; a < M; a++) for (int b = 0; b < 2; b++) fputc(asg0[2 * (a - 1)] < 0 ? '.' : "0123456789abcdefghijklmnopqrstuvwxyz"[ren[asg0[2 * (a - 1) + b]]], DUMP);
        fprintf(DUMP, "\nblocks %d patterns %lld free", k, K); for (int a : freeA) fprintf(DUMP, " %d", a);
        fprintf(DUMP, "\nW %lld\n", bestW);
        for (int j = 0; j < nf; j++) for (int sg = 1; sg >= -1; sg -= 2) { bool any = false; for (ll z = 0; z < K; z++) if (sgn[(size_t)j * K + z] == sg && bestw[(size_t)j * K + z]) any = true; if (!any) continue;
            fprintf(DUMP, "w %d %c", freeA[j], sg > 0 ? '+' : '-'); for (ll z = 0; z < K; z++) if (sgn[(size_t)j * K + z] == sg && bestw[(size_t)j * K + z]) fprintf(DUMP, " %lld:%lld", z, bestw[(size_t)j * K + z]); fputc('\n', DUMP); }
        fprintf(DUMP, "sumPstar %lld\nN %lld\nbound_approx %.6f\n\n", sumP, Nint, units(Nld, bestW)); fflush(DUMP); }
    return o;
}
static vector<int> normalise(const vector<int> &asg) { map<int, int> ren; vector<int> out(asg.size()); for (size_t l = 0; l < asg.size(); l++) { if (asg[l] < 0) { out[l] = -1; continue; } if (!ren.count(asg[l])) { int id = (int)ren.size(); ren[asg[l]] = id; } out[l] = ren[asg[l]]; } return out; }
static vector<vector<int>> children(const vector<int> &asg, int a) {   // the k^2+k+1 pair-free placements of the free direction a
    int k = 0; for (int x : asg) k = max(k, x + 1); vector<vector<int>> out; int l1 = 2 * (a - 1) + 1, l0 = 2 * (a - 1);
    for (int i = 0; i <= k; i++) for (int j = 0; j <= k; j++) { if (i == j && i < k) continue; vector<int> c = asg; c[l1] = i; c[l0] = (i == k && j == k) ? k + 1 : j; out.push_back(c); }
    return out;
}
// ---- rule (R): Theorem R of reductions/d6-shallow-addenda.md, Section 4.2 (level 6 only) ----
// A node is closed at every tau >= 4725 if there are a plane pi = p + <u,v> and a set D of placed class directions of pi whose labels lie in exactly
// three blocks, such that for the six keep patterns z of these blocks (z != 000, 111), P_z(x) = sum over the labels of D kept by z, M_z = max over pi:
//   (R2) P_z(x) <= M_z - 16 for x outside pi,   and   sum_z M_z + 4 (48 - |D|) <= 192.
// Search used here (any D that passes is valid, the checker verifies the hypotheses): for each of the 10,416 planes, the block that holds most labels
// of each class; if these six blocks form three pairs, D = the directions both of whose labels lie in the block of their class.
static bool useR = false; static long long rClosed = 0;
static vector<array<int, 3>> planesR; static vector<vector<unsigned char>> clsR;
static void initR() {
    for (int u = 1; u < 64; u++) for (int v = u + 1; v < 64; v++) { int w = u ^ v; if (w < v) continue;
        for (int p = 0; p < 64; p++) { if ((p ^ u) < p || (p ^ v) < p || (p ^ w) < p) continue; planesR.push_back({p, u, v}); } }
    clsR.assign(planesR.size(), vector<unsigned char>(126));
    for (size_t i = 0; i < planesR.size(); i++) { int p = planesR[i][0], u = planesR[i][1], v = planesR[i][2];
        for (int a = 1; a < 64; a++) for (int b = 0; b < 2; b++) { int al = par(a & u), be = par(a & v); clsR[i][2 * (a - 1) + b] = (al || be) ? (unsigned char)(2 * (al + 2 * be - 1) + (par(a & p) ^ b)) : 255; } }
}
static bool checkR(const vector<int> &asg, int p, int u, int v, const vector<int> &D) {      // the hypotheses of Theorem R for (pi, D), value <= 24
    int blk[3], nb = 0; int Pz[6][64]; memset(Pz, 0, sizeof Pz);
    for (int a : D) { if (!(par(a & u) || par(a & v))) return false; for (int b = 0; b < 2; b++) { int x = asg[2 * (a - 1) + b]; if (x < 0) return false; bool f = false; for (int i = 0; i < nb; i++) if (blk[i] == x) f = true; if (!f) { if (nb == 3) return false; blk[nb++] = x; } } }
    if (nb != 3) return false;
    for (int a : D) { int i1 = 0, i0 = 0; for (int i = 0; i < 3; i++) { if (blk[i] == asg[2 * (a - 1) + 1]) i1 = i; if (blk[i] == asg[2 * (a - 1)]) i0 = i; }
        for (int z = 1; z <= 6; z++) { int c = (z >> i1 & 1) - (z >> i0 & 1); if (!c) continue; for (int x = 0; x < 64; x++) Pz[z - 1][x] += par(a & x) ? -c : c; } }
    int w = u ^ v; long long S = 0;
    for (int z = 0; z < 6; z++) { int Mz = max(max(Pz[z][p], Pz[z][p ^ u]), max(Pz[z][p ^ v], Pz[z][p ^ w])); S += Mz;
        for (int x = 0; x < 64; x++) { if (x == p || x == (p ^ u) || x == (p ^ v) || x == (p ^ w)) continue; if (Pz[z][x] > Mz - 16) return false; } }
    return S + 4 * (48 - (long long)D.size()) <= 192;
}
static bool ruleR(const vector<int> &asg, int &P, int &U, int &V, vector<int> &D) {
    if (planesR.empty()) initR();
    int k = 0; for (int x : asg) k = max(k, x + 1); vector<int> cnt(6 * k);
    for (size_t i = 0; i < planesR.size(); i++) { const unsigned char *c = clsR[i].data(); fill(cnt.begin(), cnt.end(), 0);
        for (int l = 0; l < 126; l++) if (c[l] != 255 && asg[l] >= 0) cnt[c[l] * k + asg[l]]++;
        int maj[6]; bool ok = true; int tot = 0;
        for (int q = 0; q < 6 && ok; q++) { int best = -1, bc = 0; for (int j = 0; j < k; j++) if (cnt[q * k + j] > bc) { bc = cnt[q * k + j]; best = j; } if (best < 0) ok = false; maj[q] = best; tot += bc; }
        if (!ok || tot < 60) continue;
        for (int q = 0; q < 6 && ok; q++) { int same = 0; for (int r = 0; r < 6; r++) if (maj[r] == maj[q]) same++; if (same != 2 || maj[q ^ 1] == maj[q]) ok = false; }
        if (!ok) continue;
        D.clear(); for (int a = 1; a < 64; a++) { int l0 = 2 * (a - 1), l1 = l0 + 1; if (c[l0] == 255 || asg[l0] < 0 || asg[l1] < 0) continue; if (asg[l0] == maj[c[l0]] && asg[l1] == maj[c[l1]]) D.push_back(a); }
        if (checkR(asg, planesR[i][0], planesR[i][1], planesR[i][2], D)) { P = planesR[i][0]; U = planesR[i][1]; V = planesR[i][2]; return true; } }
    return false;
}
static long long evals, scanEvals; static int maxDepth;
static bool rec(int d, const vector<int> &asg, int R, double tau, int rule, int depth, int depthLimit) {
    Res r = boundFP(d, asg, R, tau);
    #pragma omp atomic
    evals++;
    if (r.FP <= tau) return true;
    if (useR && d == 6) { int p, u, v; vector<int> D; if (ruleR(asg, p, u, v, D)) {      // closed by Theorem R: the entry dumped last gets a RULER line instead of a BRANCH line
        #pragma omp atomic
        rClosed++;
        if (DUMP) { fprintf(DUMP, "RULER %d %d %d %d %zu", dumpId, p, u, v, D.size()); for (int a : D) fprintf(DUMP, " %d", a); fprintf(DUMP, "\n\n"); fflush(DUMP); }
        return true; } }
    if (r.nf == 0 || depth >= depthLimit) return false;
    #pragma omp critical
    maxDepth = max(maxDepth, depth + 1);
    int pick = 0; if (rule == 1) { for (int j = 1; j < r.nf; j++) if (r.wtot[j] < r.wtot[pick]) pick = j; } else if (rule == 2) { for (int j = 1; j < r.nf; j++) if (r.wtot[j] > r.wtot[pick]) pick = j; }
    else if (rule == 3 && r.nf > 1) { int bestAbove = INT_MAX; double bestMx = 1e300; int Rs = max(8, R / 4); bool saved = noDump; noDump = true;
        for (int j = 0; j < r.nf; j++) { auto chj = children(asg, r.freeA[j]); int above = 0; double mx = -1e300;
            for (size_t i = 0; i < chj.size() && above <= bestAbove; i++) { double b = boundFP(d, chj[i], Rs, tau).FP; scanEvals++; if (b > tau) above++; mx = max(mx, b); }
            if (above < bestAbove || (above == bestAbove && mx < bestMx)) { bestAbove = above; bestMx = mx; pick = j; }
            if (bestAbove == 0) break; }
        noDump = saved; }
    if (DUMP) { fprintf(DUMP, "BRANCH %d %d\n\n", dumpId, r.freeA[pick]); fflush(DUMP); }   // the node dumped last is branched on this direction
    auto ch = children(asg, r.freeA[pick]); bool ok = true;
    #pragma omp parallel for schedule(dynamic, 1) if (depth == 0 && rule != 3)
    for (size_t i = 0; i < ch.size(); i++) { if (!ok) continue; if (!rec(d, ch[i], R, tau, rule, depth + 1, depthLimit)) { ok = false; } }
    return ok;
}
int main(int argc, char **argv) {
    vector<vector<int>> groups; { stringstream gs(argv[1]); string grp; while (getline(gs, grp, '+')) { vector<int> nn; stringstream ms(grp); string tok; while (getline(ms, tok, ',')) nn.push_back(atoi(tok.c_str())); groups.push_back(nn); } }
    int R = atoi(argv[2]); double tau = atof(argv[3]); string mode = argv[4];
    useR = getenv("PBBRULER") != nullptr;
    if (getenv("PBBDUMP") && (mode == "list" || mode == "rec")) { DUMP = fopen(getenv("PBBDUMP"), "a"); dumpSrc = getenv("PBBSRC") ? getenv("PBBSRC") : ""; omp_set_num_threads(1); } int arg = argc > 5 ? atoi(argv[5]) : 0; int depthLimit = argc > 6 ? atoi(argv[6]) : 4;
    string line; int idx = -1; long long nOpen = 0, nClosedBranch = 0, nNodes = 0, totEvals = 0;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue; idx++; istringstream ss(line); int d; ss >> d; int M = 1 << d, n = 2 * (M - 1); vector<int> a(n); for (int i = 0; i < n; i++) ss >> a[i];
        if (string(argv[1]) != "raw") for (int dir = 1; dir < M; dir++) { bool placed = false; for (auto &nn : groups) { bool in = true; for (int t : nn) if (par(dir & t)) in = false; if (in) placed = true; } if (!placed) a[2 * (dir - 1)] = a[2 * (dir - 1) + 1] = -1; }
        a = normalise(a); nNodes++; Res r0 = boundFP(d, a, R, -1e18);
        if (mode == "list") { printf("node %d: k=%d free=%d T %.4f FP %.4f\n", idx, r0.k, r0.nf, r0.T, r0.FP); continue; }
        if (r0.FP <= tau) continue; nOpen++;
        if (mode == "scan") { printf("node %d: k=%d free=%d bound %.4f; per free direction the largest child bound:", idx, r0.k, r0.nf, r0.FP); double bestDir = 1e18;
            for (int j = 0; j < r0.nf; j++) { auto ch = children(a, r0.freeA[j]); vector<double> b(ch.size());
                #pragma omp parallel for schedule(dynamic, 1)
                for (size_t i = 0; i < ch.size(); i++) b[i] = boundFP(d, ch[i], R, -1e18).FP;
                double mx = *max_element(b.begin(), b.end()); int above = 0; for (double x : b) if (x > tau) above++; printf(" %d:%.2f(%d/%zu)", r0.freeA[j], mx, above, ch.size()); bestDir = min(bestDir, mx); }
            printf(" | best direction %.4f\n", bestDir); fflush(stdout); }
        else { evals = 0; scanEvals = 0; maxDepth = 0; bool ok = rec(d, a, R, tau, arg, 0, depthLimit); totEvals += evals; if (ok) nClosedBranch++;
            if (arg == 3) fprintf(stderr, "look-ahead evaluations %lld\n", scanEvals);
            printf("node %d: k=%d free=%d bound %.4f -> %s after %lld bound evaluations, depth %d\n", idx, r0.k, r0.nf, r0.FP, ok ? "CLOSED" : "OPEN", evals, maxDepth);
            if (useR) printf("node %d: closed by rule (R): %lld nodes\n", idx, rClosed); fflush(stdout); } }
    printf("# normals %s R=%d tau=%.4f mode %s: nodes %lld, open after the bound %lld", argv[1], R, tau, mode.c_str(), nNodes, nOpen);
    if (mode != "scan") printf(", closed by branching %lld, bound evaluations %lld", nClosedBranch, totEvals);
    printf("\n"); return 0;
}
