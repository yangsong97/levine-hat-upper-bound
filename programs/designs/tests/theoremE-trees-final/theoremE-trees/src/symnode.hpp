// symnode.hpp : affine symmetries of a node of level 6 (designs agent).
// An affine bijection phi(x) = A x + c of F_2^6 maps the half-space (a, b) = {x : a.x = b} onto (M a, b + (M a).c) with M = A^{-T}; it maps pair-free
// partitions to pair-free partitions with the same H_6, so two nodes X and phi(X) have the same supremum over their completions.
// symEnumerate lists the maps that fix the node (free directions onto free directions, blocks onto blocks) as permutations of the 126 labels.
struct SymGroup { std::vector<std::array<uint8_t, 126>> inv, fwd; std::vector<std::array<uint8_t, 7>> mc; bool capped = false; };
static inline int sym_par(int v) { return __builtin_popcount(v) & 1; }
static void symEnumerate(const int8_t* blk, SymGroup& G, size_t cap) {
  G.inv.clear(); G.fwd.clear(); G.mc.clear(); G.capped = false;
  for (int c = 0; c < 64 && !G.capped; c++) { int m[6], img[64]; img[0] = 0; bool used[64]; memset(used, 0, sizeof used); used[0] = true; int sigma[64], sinv[64]; memset(sigma, -1, sizeof sigma); memset(sinv, -1, sizeof sinv);
    std::function<void(int)> rec = [&](int j) { if (G.capped) return;
      if (j == 6) { std::array<uint8_t, 126> p, q; for (int a = 1; a < 64; a++) for (int b = 0; b < 2; b++) { int l = 2 * (a - 1) + b, l2 = 2 * (img[a] - 1) + (b ^ sym_par(img[a] & c)); p[l] = (uint8_t)l2; q[l2] = (uint8_t)l; }
        G.fwd.push_back(p); G.inv.push_back(q); std::array<uint8_t, 7> r; for (int i = 0; i < 6; i++) r[i] = (uint8_t)m[i]; r[6] = (uint8_t)c; G.mc.push_back(r); if (G.inv.size() >= cap) G.capped = true; return; }
      for (int cand = 1; cand < 64; cand++) { if (used[cand]) continue; int trail[128], nt = 0; bool ok = true; const int base = 1 << j;
        for (int s = 0; s < base && ok; s++) { int a = base ^ s, ia = cand ^ img[s]; img[a] = ia; bool fa = blk[2 * (a - 1)] < 0, fi = blk[2 * (ia - 1)] < 0; if (fa != fi) { ok = false; break; } if (fa) continue;
          for (int b = 0; b < 2; b++) { int B = blk[2 * (a - 1) + b], B2 = blk[2 * (ia - 1) + (b ^ sym_par(ia & c))];
            if (sigma[B] < 0 && sinv[B2] < 0) { sigma[B] = B2; sinv[B2] = B; trail[nt++] = B; } else if (sigma[B] != B2) { ok = false; break; } } }
        if (ok) { m[j] = cand; for (int s = 0; s < base; s++) used[cand ^ img[s]] = true; rec(j + 1); for (int s = 0; s < base; s++) used[cand ^ img[s]] = false; }
        while (nt) { int B = trail[--nt]; sinv[sigma[B]] = -1; sigma[B] = -1; } } };
    rec(0); } }
// canonical key of a node under the listed maps: the smallest image, blocks renumbered in the order of their first label, free = 0; bestG = a map that gives it
static void symCanon(const SymGroup& G, const int8_t* blk, uint8_t* best, int& bestG) { bool first = true; bestG = -1; uint8_t out[126];
  for (size_t g = 0; g < G.inv.size(); g++) { const uint8_t* iv = G.inv[g].data(); int8_t ren[64]; memset(ren, -1, sizeof ren); int nb = 0; int cmp = first ? -1 : 0; bool worse = false;
    for (int l = 0; l < 126; l++) { int b = blk[iv[l]]; uint8_t code = 0; if (b >= 0) { if (ren[b] < 0) ren[b] = (int8_t)nb++; code = (uint8_t)(1 + ren[b]); }
      if (cmp == 0) { if (code > best[l]) { worse = true; break; } if (code < best[l]) cmp = -1; } out[l] = code; }
    if (!worse && cmp < 0) { memcpy(best, out, 126); bestG = (int)g; first = false; } } }
