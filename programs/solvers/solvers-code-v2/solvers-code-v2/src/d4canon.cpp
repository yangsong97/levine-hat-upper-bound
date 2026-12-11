// d4canon.cpp : orbits under G_4 = AGL(4,2) x <swap> (order 645,120) of d=4 partitions.
// Canonical form = lexicographically smallest RGS over all group images (same definition as the
// brute-force d4orbits.cpp), computed via the coset decomposition G_4 = union over the 15 frames F
// of Stab(F_0) psi_F: first minimise the 14-label prefix over (frame, element of G_3), then the
// remaining 16 labels over the 16 kernel elements for the minimising (frame, G_3 element) pairs.
// Input lines: N4 m rgs.   Output lines: N4 m orbit_size stab_size canonical_rgs
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint8_t u8; typedef uint64_t u64;
static const int NL = 30;
static int dec(char c) { return c <= '9' ? c - '0' : c - 'a' + 10; }
static char enc(int v) { return v < 10 ? '0' + v : 'a' + v - 10; }
static inline int lab(int a, int b) { return 2 * (a - 1) + b; }

static array<u8, NL> psi[15];                 // psi[w][label] = image label (linear map sending frame w to {a<8})
static vector<array<u8, 14>> h14inv;          // for h in G_3: inverse permutation on the 14 root labels
static vector<array<u8, NL>> ginv;            // for (h, kernel element): inverse permutation on all 30 labels, index h*16+k

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: d4canon in.txt out.txt\n"); return 1; }
    // psi_w: complete a basis of the frame w^perp to a basis of F_2^4
    { int idx = 0; for (int w = 1; w < 16; w++, idx++) {
        vector<int> fr; for (int a = 1; a < 16; a++) if (!__builtin_parity(a & w)) fr.push_back(a);
        int b1 = fr[0], b2 = fr[1], b3 = -1; for (int a : fr) if (a != b1 && a != b2 && a != (b1 ^ b2)) { b3 = a; break; }
        int b4 = -1; for (int a = 1; a < 16; a++) if (__builtin_parity(a & w)) { b4 = a; break; }
        // linear map with b1->1, b2->2, b3->4, b4->8
        int img[16]; img[0] = 0; int basis[4] = {b1, b2, b3, b4};
        for (int a = 1; a < 16; a++) { int found = -1; for (int cmb = 1; cmb < 16; cmb++) { int v = 0; for (int i = 0; i < 4; i++) if (cmb >> i & 1) v ^= basis[i]; if (v == a) { found = cmb; break; } } if (found < 0) { fprintf(stderr, "basis\n"); return 2; } img[a] = found; }
        for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) psi[idx][lab(a, b)] = (u8)lab(img[a], b);
        for (int a : fr) if (img[a] >= 8) { fprintf(stderr, "psi\n"); return 2; }
    } }
    auto mulvec = [](const int *M, int a) { int r = 0; for (int i = 0; i < 3; i++) if ((a >> i) & 1) r ^= M[i]; return r; };
    for (int c0 = 1; c0 < 8; c0++) for (int c1 = 1; c1 < 8; c1++) for (int c2 = 1; c2 < 8; c2++) {
        int M[3] = {c0, c1, c2}; bool ok = true; for (int a = 1; a < 8; a++) if (mulvec(M, a) == 0) ok = false; if (!ok) continue;
        for (int cp = 0; cp < 8; cp++) for (int s = 0; s < 2; s++) {
            array<u8, 14> hi; for (int a = 1; a < 8; a++) for (int b = 0; b < 2; b++) { int a2 = mulvec(M, a); int b2 = b ^ __builtin_parity(a2 & cp) ^ s; hi[lab(a2, b2)] = (u8)lab(a, b); }
            h14inv.push_back(hi);
            for (int f = 0; f < 8; f++) for (int cb = 0; cb < 2; cb++) {
                array<u8, NL> gi; int c = cp | (cb << 3);
                for (int a = 1; a < 16; a++) for (int b = 0; b < 2; b++) { int a2 = mulvec(M, a & 7) ^ ((a & 8) ? (8 ^ f) : 0); int b2 = b ^ __builtin_parity(a2 & c) ^ s; gi[lab(a2, b2)] = (u8)lab(a, b); }
                ginv.push_back(gi);
            }
        }
    }
    if (h14inv.size() != 2688 || ginv.size() != 43008) { fprintf(stderr, "group\n"); return 2; }
    struct Rec { u64 N4; int m; array<u8, NL> s; }; vector<Rec> recs;
    { ifstream in(argv[1]); u64 N4; int m; string r; while (in >> N4 >> m >> r) { Rec x; x.N4 = N4; x.m = m; for (int i = 0; i < NL; i++) x.s[i] = (u8)dec(r[i]); recs.push_back(x); } }
    vector<array<u8, NL>> canon(recs.size()); vector<int> stab(recs.size());
    #pragma omp parallel for schedule(dynamic, 64)
    for (size_t i = 0; i < recs.size(); i++) {
        u8 Pw[15][NL]; for (int w = 0; w < 15; w++) for (int c = 0; c < NL; c++) Pw[w][psi[w][c]] = recs[i].s[c];
        u8 best14[14]; memset(best14, 0xff, 14); vector<pair<int, int>> cand;
        for (int w = 0; w < 15; w++) for (int h = 0; h < 2688; h++) {
            const u8 *inv = h14inv[h].data(); int8_t ren[32]; memset(ren, -1, sizeof ren); int nx = 0; u8 out[14]; int cmp = 0; int j;
            for (j = 0; j < 14; j++) { int b = Pw[w][inv[j]]; if (ren[b] < 0) ren[b] = nx++; out[j] = ren[b]; if (cmp == 0) { if (out[j] > best14[j]) { cmp = 1; break; } if (out[j] < best14[j]) cmp = -1; } }
            if (cmp > 0) continue;
            if (cmp < 0) { memcpy(best14, out, 14); cand.clear(); }
            cand.push_back({w, h});
        }
        array<u8, NL> best; best.fill(0xff); int ties = 0;
        for (auto &wh : cand) for (int k = 0; k < 16; k++) {
            const u8 *inv = ginv[wh.second * 16 + k].data(); int8_t ren[32]; memset(ren, -1, sizeof ren); int nx = 0; u8 out[NL]; int cmp = 0; int j;
            for (j = 0; j < NL; j++) { int b = Pw[wh.first][inv[j]]; if (ren[b] < 0) ren[b] = nx++; out[j] = ren[b]; if (cmp == 0) { if (out[j] > best[j]) { cmp = 1; break; } if (out[j] < best[j]) cmp = -1; } }
            if (cmp > 0) continue;
            if (cmp < 0) { memcpy(best.data(), out, NL); ties = 0; }
            ties++;
        }
        canon[i] = best; stab[i] = ties;
    }
    map<pair<u64, array<u8, NL>>, array<int, 3>> orb; bool bad = false;
    for (size_t i = 0; i < recs.size(); i++) { auto key = make_pair(~recs[i].N4, canon[i]); auto it = orb.find(key); if (it == orb.end()) orb[key] = {recs[i].m, stab[i], 1}; else { it->second[2]++; if (it->second[1] != stab[i] || it->second[0] != recs[i].m) bad = true; } }
    { map<array<u8, NL>, u64> seen; for (auto &kv : orb) { auto it = seen.find(kv.first.second); if (it != seen.end()) { bad = true; fprintf(stderr, "same canonical form with two scores\n"); } seen[kv.first.second] = kv.first.first; } }
    FILE *f = fopen(argv[2], "w"); map<u64, array<u64, 2>> lev;
    for (auto &kv : orb) { u64 N4 = ~kv.first.first; if (645120 % kv.second[1]) bad = true; u64 osz = 645120 / kv.second[1]; fprintf(f, "%llu %d %llu %d ", (unsigned long long)N4, kv.second[0], (unsigned long long)osz, kv.second[1]); for (int j = 0; j < NL; j++) fputc(enc(kv.first.second[j]), f); fputc('\n', f); lev[~N4][0]++; lev[~N4][1] += osz; }
    fclose(f);
    u64 to = 0, tl = 0;
    for (auto &kv : lev) { printf("13440*H_4 = %.6f : %llu orbits, %llu labelled partitions\n", 448.0 * (~kv.first) / 1073741824.0, (unsigned long long)kv.second[0], (unsigned long long)kv.second[1]); to += kv.second[0]; tl += kv.second[1]; }
    printf("total: %llu orbits, %llu labelled partitions (from %zu input leaves); consistency %s\n", (unsigned long long)to, (unsigned long long)tl, recs.size(), bad ? "FAILED" : "ok");
    return bad ? 2 : 0;
}
