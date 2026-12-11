#!/usr/bin/env python3
"""exchange_own.py -- Verifier 2.  Step 7 of structure/theorem-F.md (exchange of the two members in the lists F_aF_b), with my own lists.
For a case X = (g, node) of my list F_aF_b, with one element (B,t,e) of G_5 that produces its second member (file .elems of fpat_own), a map psi of
G_6 is built with psi(T_g) = T_32, psi(node) restricted to T_32 = F_b, psi(T_32) = T_g', g' < 32; it is checked to be an element of G_6
(a linear bijection of the directions and an affine sign rule) and the exchanged case (g', psi(node)) is looked up in my list F_bF_a.
Reported: whether every exchanged case is a listed case; the induced map of classes (well defined? a bijection? for a = b: fixed classes and
transpositions), also in the numbering of the published class nodes."""
import sys, collections, random, os
T = "/home/factory-user/v2work/thmF/"
DG = "0123456789abcdefghijklmnopqrstuvwxyz"
F = {"1": open(T + "F1.txt").read().split()[0], "2": open(T + "F2.txt").read().split()[0]}
def par(x): return bin(x).count("1") & 1
def canon(s):
    mp = {}; out = []
    for ch in s:
        if ch == '.': out.append('.'); continue
        if ch not in mp: mp[ch] = DG[len(mp)]
        out.append(mp[ch])
    return ''.join(out)
def load(name):
    cls = {}
    for l in open(T + "own/%s.members" % name):
        t = l.split(); cls[(int(t[1]), t[3])] = int(t[0])
    el = {}
    for l in open(T + "own/%s.elems" % name):
        t = l.split(); el[(int(t[0]), t[1])] = list(map(int, t[2:]))
    reps = [(int(l.split()[0]), int(l.split()[2]), l.split()[4]) for l in open(T + "own/%s.reps" % name)]
    return cls, el, reps
def published(name, cls):
    base = {"F1F1": "f1_f1", "F1F2": "f1_f2", "F2F1": "f2_f1", "F2F2": "f2_f2"}[name]; out = []
    idxl = [l for l in open(T + base + "_classes.idx")]
    for k, line in enumerate(open(T + base + "_classes.nodes.txt")):
        t = line.split(); s = canon(''.join('.' if x == '-1' else DG[int(x)] for x in t[1:])); fd = dict(x.split("=", 1) for x in idxl[k].split() if "=" in x)
        out.append((cls[(int(fd["g"]), s)], fd.get("exchanged_class"), fd.get("needed")))
    return out
def exchange(g, node, el, Fb):
    c = el[:5]; t, e = el[5], el[6]; eb = el[7:12]
    Bimg = [0] * 32
    for a in range(1, 32):
        y = 0
        for i in range(5):
            if a >> i & 1: y ^= c[i]
        Bimg[a] = y
    Binv = [0] * 32
    for a in range(1, 32): Binv[Bimg[a]] = a
    phi = [0] * 32
    for a in range(1, 32):
        y = 0
        for i in range(5):
            if a >> i & 1: y ^= eb[i]
        phi[a] = y
        assert par(y & g) == 0
    x0 = next(x for x in range(1, 64) if par(x & g) == 1)
    for w in range(32):
        D = [0] * 64; sg = [0] * 64
        for a2 in range(1, 32): D[phi[a2]] = Binv[a2]; sg[phi[a2]] = par(Binv[a2] & t) ^ e
        D[x0] = 32 ^ w; sg[x0] = e
        for a2 in range(1, 32): D[phi[a2] ^ x0] = Binv[a2] ^ D[x0]; sg[phi[a2] ^ x0] = par(Binv[a2] & t) ^ e
        assert sorted(D[1:]) == list(range(1, 64))
        # element of G_6: D linear, sign rule affine
        assert all(D[x ^ y] == D[x] ^ D[y] for x in (1, 2, 4, 8, 16, 32) for y in range(1, 64) if x != y)
        assert all((sg[x ^ y] ^ sg[x] ^ sg[y] ^ e) == 0 for x in (1, 2, 4, 8, 16, 32) for y in range(1, 64) if x != y)
        gp = [h for h in range(1, 64) if all(par(D[a] & h) == 0 for a in range(1, 32))]; assert len(gp) == 1
        if gp[0] >= 32: continue
        out = ["."] * 126
        for a in range(1, 64):
            for b in (0, 1):
                ch = node[2 * (a - 1) + b]
                if ch != ".": out[2 * (D[a] - 1) + (b ^ sg[a])] = ch
        s = canon("".join(out)); assert s[:62] == Fb, "the image of the second member is not F_b"
        return gp[0], s
    raise RuntimeError("no g' below 32")
random.seed(3); ok = True
have = [n for n in ("F1F1", "F1F2", "F2F1", "F2F2") if os.path.exists(T + "own/%s.elems" % n) and os.path.exists(T + "own/%s.members" % n)]
data = {n: load(n) for n in have}
for name in ("F1F1", "F2F2", "F1F2", "F2F1"):
    a, b = name[1], name[3]; other = "F%sF%s" % (b, a)
    if name not in data or other not in data: print("%s: lists not there yet" % name); ok = False; continue
    cls, el, reps = data[name]; ocls = data[other][0]
    keys = list(cls); sample = keys if len(sys.argv) > 1 and sys.argv[1] == "all" else [(g, n) for _, g, n in reps] + random.sample(keys, 300)
    cmap = collections.defaultdict(set); notlisted = 0
    for (g, node) in sample:
        gp, s = exchange(g, node, el[(g, node)], F[b])
        if (gp, s) not in ocls: notlisted += 1; continue
        cmap[cls[(g, node)]].add(ocls[(gp, s)])
    ncl = len(reps); welldef = all(len(v) == 1 for v in cmap.values()); m = {k: next(iter(v)) for k, v in cmap.items()} if welldef else {}
    bij = welldef and len(m) == ncl and len(set(m.values())) == len(data[other][2])
    print("%s: %d cases tested (all %d class representatives among them); exchanged cases that are not in my list %s: %d; map of classes well defined: %s; defined on all %d classes: %s; a bijection onto the %d classes of %s: %s" % (
        name, len(sample), ncl, other, notlisted, welldef, ncl, len(m) == ncl, len(data[other][2]), other, bij))
    ok &= notlisted == 0 and bij
    pub = published(name, cls); opub = published(other, ocls); o_of = {c: i for i, (c, _, _) in enumerate(opub)}; mine_of = {c: i for i, (c, _, _) in enumerate(pub)}
    pm = [o_of[m[c]] for (c, _, _) in pub]                     # published class i -> published class of the exchanged case
    stated = [int(x.split(":")[1]) for (_, x, _) in pub]; need = [n for (_, _, n) in pub]
    print("   in the numbering of the published class nodes: exchange map %s; equal to the index field exchanged_class: %s" % (pm, pm == stated)); ok &= pm == stated
    if a == b:
        fixed = [i for i, j in enumerate(pm) if i == j]; swaps = sorted({tuple(sorted((i, j))) for i, j in enumerate(pm) if i != j}); inv = all(pm[pm[i]] == i for i in range(len(pm)))
        notneeded = [i for i, n in enumerate(need) if n != "yes"]
        print("   an involution: %s; fixed classes %d; transpositions %s; classes marked not needed in the index file: %s (each is exchanged with a needed class: %s)" % (inv, len(fixed), swaps, notneeded, all(need[pm[i]] == "yes" and pm[i] != i for i in notneeded)))
        ok &= inv and len(fixed) == 17 and swaps == [(1, 3), (2, 4)] and notneeded == [3, 4]
print("RESULT:", "AS STATED IN STEP 7" if ok else "DEVIATIONS")
