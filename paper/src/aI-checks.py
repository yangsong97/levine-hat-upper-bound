#!/usr/bin/env python3
# aI-checks.py : small exact checks for Appendix I (Theorem W2_7).  python3 aI-checks.py   (a few seconds, no packages)
# Part 1: every constant of the proof (fractions).  Part 2: Computation comp:I:R27 (Lemma R2_7 at the four reference configurations),
# own evaluation in integers.  Part 3: counts used in the text.  Part 4: Computation comp:I:classes (the four classes of the 384 patterns
# of type B under G_3), own enumeration from Definition I.12.  Parts 5, 6 (added after the review): the representatives of
# Appendix E as patterns; the inflations at level 6 against the nodes nu_B, nu_T built from the words of Appendix E (lem:I:nuE).
from fractions import Fraction as Fr
import itertools

def par(x): return bin(x).count('1') & 1

# ---------------- Part 1: constants
h = Fr(17, 48); h2 = Fr(1401, 3968)
def R17(h): return 3360 + Fr(3360, 127) * (48 + 31 * (h - Fr(1, 4)))
assert R17(h) == Fr(598850, 127) and R17(h2) == Fr(2394945, 508)
assert 31 * (h - Fr(1, 4)) == Fr(155, 48) and 3360 + Fr(3360, 127) * Fr(2459, 48) == Fr(598850, 127)
c6 = 13440 * h; c6b = 13440 * h2
assert c6 == 4760 and c6b == Fr(147105, 31)
def AVa(c): return (120 * Fr(47171, 10) + 2 * 4725 + 5 * c) / 127
def AVb(c): return (112 * 4712 + 2 * 4725 + 13 * c) / 127
assert AVa(c6) == Fr(599302, 127) and AVb(c6) == Fr(599074, 127)
assert 120 * Fr(47171, 10) == 566052 and 5 * 4760 == 23800 and 566052 + 9450 + 23800 == 599302
assert 112 * 4712 == 527744 and 13 * 4760 == 61880 and 527744 + 9450 + 61880 == 599074
assert AVa(c6b) == Fr(18576087, 3937) and AVb(c6b) == Fr(18565379, 3937)
assert max(R17(h), AVa(c6), AVb(c6)) == Fr(599302, 127)
assert Fr(13440, 2 * 254) == Fr(3360, 127) and Fr(13440, 2 * 126) == Fr(160, 3)
assert 3360 + Fr(160, 3) * (24 + Fr(51, 32)) == 4725 and Fr(1, 4) * 60 * (Fr(57, 160) - Fr(1, 4)) == Fr(51, 32)
assert all(Fr(2 * (2 ** (d - 1) - 1), 2 * (2 ** d - 1) * (2 ** (d - 1) - 1)) == Fr(1, 2 ** d - 1) for d in range(2, 9))
for fr, dec in ((Fr(599302, 127), '4718.9134'), (Fr(598850, 127), '4715.3543'), (Fr(599074, 127), '4717.1181'), (Fr(2394945, 508), '4714.4587')):
    assert '%.4f' % float(fr) == dec
assert 10416 * 10416 == 108493056 == 79360 + 496 + 29760 + 108383440
print('part 1: constants OK')

# ---------------- tops: the partitions of the six classes into three pairs of different types
classes = [(al, be, c) for al in (0, 1) for be in (0, 1) for c in (0, 1) if (al, be) != (0, 0)]
def matchings(items):
    if not items: yield []; return
    a = items[0]
    for i in range(1, len(items)):
        b = items[i]; rest = items[1:i] + items[i + 1:]
        for m in matchings(rest): yield [(a, b)] + m
tops = [m for m in matchings(classes) if all((x[0], x[1]) != (y[0], y[1]) for x, y in m)]
assert len(tops) == 8

# ---------------- Part 2: Computation comp:I:R27
D = 7; N = 1 << D
res = set(); bad = 0; nn = 0
for name, w1 in (('A', 8), ('B s=u', 5), ('B s=v', 6), ('B s=u+v', 7)):
    p, u, v, w0 = 0, 1, 2, 4
    for m in tops:
        t = {c: i for i, pr in enumerate(m) for c in pr}
        vb = [[0] * N for _ in range(3)]; cfree = 0; placed = 0
        for a in range(1, N):
            au, av = par(a & u), par(a & v)
            if (au, av) == (0, 0): continue
            if par(a & w0) == 1 and par(a & w1) == 1: cfree += 1; continue
            placed += 1
            for b in (0, 1):
                row = vb[t[(au, av, (par(a & p) + b) & 1)]]; sgn = 1 if b else -1
                for x in range(N): row[x] += sgn * (1 if par(a & x) == 0 else -1)
        plane = {p, p ^ u, p ^ v, p ^ u ^ v}; Ms = []; ok = True
        for z in range(1, 7):
            Pz = [sum(vb[i][x] for i in range(3) if z >> i & 1) for x in range(N)]
            Mz = max(Pz[x] for x in plane); off = max(Pz[x] for x in range(N) if x not in plane)
            ok &= off <= Mz - 32; Ms.append(Mz)
        ok &= all(sum(vb[i][x] for i in range(3)) == 0 for x in range(N))
        tot = Fr(sum(Ms), 8) + Fr(cfree, 2); nn += 1
        if not ok or tot != 48: bad += 1
        res.add((name[0], placed, cfree, tuple(sorted(Ms)), tot))
assert nn == 32 and bad == 0
assert res == {('A', 72, 24, (48,) * 6, Fr(48)), ('B', 80, 16, (48, 48, 48, 48, 64, 64), Fr(48))}
print('part 2: Computation comp:I:R27 OK (32 nodes)')

# ---------------- Part 3: counts
u, v, w0 = 1, 2, 4
for s in (1, 2, 3):
    w1 = w0 ^ s
    cls = [a for a in range(1, N) if (par(a & u), par(a & v)) != (0, 0)]
    inG = [a for a in cls if par(a & s) == 0 and par(a & w0) == 0]; fr = [a for a in cls if par(a & s) == 0 and par(a & w0) == 1]
    one = [a for a in cls if par(a & s) == 1]
    assert (len(cls), len(inG), len(fr), len(one)) == (96, 16, 16, 64)
    assert len([a for a in one if par(a & w0) == 0]) == 32 and len([a for a in one if par(a & w1) == 0]) == 32
    assert len(inG) + len(one) == 80 and 127 - 80 == 47
w0, w1, d0, d1 = 1, 2, 4, 8
root = {a for a in range(1, N) if par(a & w0) == 0 and (par(a & w1), par(a & d0)) != (0, 0)}
sec = {a for a in range(1, N) if par(a & w1) == 0 and (par(a & w0), par(a & d1)) != (0, 0)}
assert (len(root), len(sec), len(root & sec), len(root | sec)) == (48, 48, 8, 88) and 127 - 88 == 39
assert 127 - 7 == 120 and 127 - 15 == 112 and (64 * 63 * 62) // 24 == 10416
print('part 3: counts OK')

# ---------------- Part 4: Computation comp:I:classes
def partner(t, k):
    for x, y in t:
        if x == k: return y
        if y == k: return x
def pattern(sig, t0, t1, chi):                 # tau as an integer: bit 0 = tau_1, bit 1 = tau_2, bit 2 = tau_3
    blocks = {}
    for tau in range(1, 8):
        al, be, w = tau & 1, tau >> 1 & 1, tau >> 2 & 1
        if (al, be) == (0, 0): continue
        ds = (sig[0] & al) ^ (sig[1] & be)
        for b in (0, 1):
            if ds == 0:
                if w == 0: blocks.setdefault('X1' if b == 0 else 'X2', set()).add((tau, b))
            else:
                t = t0 if w == 0 else t1
                q = partner(t, (al, be, b)); qs = (sig[0] & q[0]) ^ (sig[1] & q[1])
                if qs == 0: name = 'X1' if q[2] == 0 else 'X2'
                else: name = 'Z0' if (w == 0 or chi == 'united') else 'Z1'
                blocks.setdefault(name, set()).add((tau, b))
    return frozenset(frozenset(x) for x in blocks.values())
pats = {(sig, i0, i1, chi): pattern(sig, t0, t1, chi) for sig in ((1, 0), (0, 1), (1, 1))
        for i0, t0 in enumerate(tops) for i1, t1 in enumerate(tops) for chi in ('united', 'split')}
assert len(set(pats.values())) == 384
assert all(sum(len(b) for b in pt) == 10 and len(pt) == (3 if k[3] == 'united' else 4) for k, pt in pats.items())
G3 = []
for rows in itertools.product(range(1, 8), repeat=3):
    if len({sum(par(rows[i] & tau) << i for i in range(3)) for tau in range(8)}) == 8:
        G3 += [(rows, l, e) for l in range(8) for e in (0, 1)]
assert len(G3) == 2688
def act(g, pt):
    rows, l, e = g
    return frozenset(frozenset((sum(par(rows[i] & tau) << i for i in range(3)), b ^ par(l & tau) ^ e) for tau, b in blk) for blk in pt)
inv = {v_: k for k, v_ in pats.items()}
cls = {}; reps = []
for k in pats:
    if k in cls: continue
    orbit = {act(g, pats[k]) for g in G3}
    mem = [inv[o] for o in orbit if o in inv]
    for m_ in mem: cls[m_] = len(reps)
    reps.append((k, len(orbit), len(mem)))
assert len(reps) == 4 and all(no == 672 and nm == 96 for _, no, nm in reps)
ci = {cls[k] for k in cls if k[3] == 'united' and k[1] == k[2]}; cii = {cls[k] for k in cls if k[3] == 'split' and k[1] == k[2]}
assert len(ci) == 1 and len(cii) == 1 and ci != cii
(ci,) = ci; (cii,) = cii
assert all(k[3] == 'united' for k in cls if cls[k] == ci) and all(k[3] == 'split' for k in cls if cls[k] == cii)
others = [c for c in range(4) if c not in (ci, cii)]
kinds = sorted({k[3] for k in cls if cls[k] == c} == {'united'} for c in others)
assert kinds == [False, True]
assert all({k[3] for k in cls if cls[k] == c} in ({'united'}, {'split'}) for c in others)
assert all(k[1] != k[2] for k in cls if cls[k] in others)
print('part 4: Computation comp:I:classes OK (four classes of 96)')
print('parts 1 to 4 pass')
# ---------------- Part 5: the four representatives of Appendix E (aE-twotop.tex) are patterns Pi_B((1,0), ., ., .) of the classes (i) to (iv)
def pattern_named(sig, t0, t1, chi):
    blocks = {}
    for tau in range(1, 8):
        al, be, w = tau & 1, tau >> 1 & 1, tau >> 2 & 1
        if (al, be) == (0, 0): continue
        ds = (sig[0] & al) ^ (sig[1] & be)
        for b in (0, 1):
            if ds == 0:
                if w == 0: blocks[(tau, b)] = 0 if b == 0 else 1           # X1 = 0, X2 = 1
            else:
                t = t0 if w == 0 else t1
                q = partner(t, (al, be, b)); qs = (sig[0] & q[0]) ^ (sig[1] & q[1])
                if qs == 0: blocks[(tau, b)] = 0 if q[2] == 0 else 1
                else: blocks[(tau, b)] = 2 if (w == 0 or chi == 'united') else 3   # Z0 = 2, Z1 = 3
    return blocks
def pstring(bl): return ''.join(str(bl[(tau, b)]) if (tau, b) in bl else '.' for tau in range(1, 8) for b in (0, 1))
ta = [((0, 1, 0), (1, 1, 1)), ((0, 1, 1), (1, 0, 0)), ((1, 0, 1), (1, 1, 0))]
tb = [((0, 1, 0), (1, 1, 0)), ((0, 1, 1), (1, 0, 0)), ((1, 0, 1), (1, 1, 1))]
def topindex(t): return next(i for i, m in enumerate(tops) if {frozenset(pr) for pr in m} == {frozenset(pr) for pr in t})
ia, ib = topindex(ta), topindex(tb)
want = {('united', ia, ia): '120120..12..20', ('split', ia, ia): '120120..13..30', ('united', ia, ib): '120120..12..02', ('split', ia, ib): '120120..13..03'}
for (chi, i0, i1), s_ in want.items():
    assert pstring(pattern_named((1, 0), tops[i0], tops[i1], chi)) == s_, (chi, i0, i1)
assert cls[((1, 0), ia, ia, 'united')] == ci and cls[((1, 0), ia, ia, 'split')] == cii
c3, c4 = cls[((1, 0), ia, ib, 'united')], cls[((1, 0), ia, ib, 'split')]
assert len({ci, cii, c3, c4}) == 4
print('part 5: the four representatives of Appendix E are the patterns of classes (i) to (iv): OK')

# ---------------- Part 6: Lemma lem:I:nuE (a), (b): the inflation for a frame in F_2^6 is the node
# nu_B, respectively nu_T, built from the words of the definitions of Appendix E (def:E:nuB, def:E:nuT)
import random
rng = random.Random(7); D6 = 6; N6 = 1 << D6
def rank(vs):
    vs = list(vs); r = 0
    for bit in range(8):
        piv = next((i for i in range(r, len(vs)) if vs[i] >> bit & 1), None)
        if piv is None: continue
        vs[r], vs[piv] = vs[piv], vs[r]
        for i in range(len(vs)):
            if i != r and vs[i] >> bit & 1: vs[i] ^= vs[r]
        r += 1
    return r
def as_partition(d):                                   # dict label -> block name  ->  set of blocks
    out = {}
    for l, k in d.items(): out.setdefault(k, set()).add(l)
    return frozenset(frozenset(x) for x in out.values())
def inflate(pat, frame):                               # pat: dict (tau tuple, delta) -> block ; frame = (p, [y1..yk])
    p, ys = frame; d = {}
    for a in range(1, N6):
        tau = tuple(par(a & y) for y in ys)
        if not any(tau): continue
        for b in (0, 1):
            key = (tau, par(a & p) ^ b)
            if key in pat: d[(a, b)] = pat[key]
    return as_partition(d)
def patB(sig, t0, t1, chi):
    return {((tau & 1, tau >> 1 & 1, tau >> 2 & 1), b): k for (tau, b), k in pattern_named(sig, t0, t1, chi).items()}
def nuB_words(p, u, v, w0, sig, t0, t1, chi):          # Definition def:E:nuB, read literally
    s = (u if sig[0] else 0) ^ (v if sig[1] else 0); w1 = w0 ^ s; d = {}
    def cl(a, b): return (par(a & u), par(a & v), par(a & p) ^ b)
    Cclass = {}                                        # the classes of C1, C2: those of the type with a.s = 0
    for a in range(1, N6):
        if (par(a & u), par(a & v)) != (0, 0) and par(a & s) == 0 and par(a & w0) == 0 and par(a & w1) == 0:
            for b in (0, 1): Cclass[cl(a, b)] = 'X1' if cl(a, b)[2] == 0 else 'X2'; d[(a, b)] = Cclass[cl(a, b)]
    for a in range(1, N6):
        if (par(a & u), par(a & v)) == (0, 0) or par(a & s) == 0: continue
        side = 0 if par(a & w0) == 0 else 1
        assert par(a & (w0 if side == 0 else w1)) == 0 and par(a & (w1 if side == 0 else w0)) == 1
        t = t0 if side == 0 else t1
        for b in (0, 1):
            q = partner(t, cl(a, b))
            d[(a, b)] = Cclass[q] if q in Cclass else ('Z0' if (side == 0 or chi == 'united') else 'Z1')
    return as_partition(d)
for _ in range(40):
    while True:
        u, v, w0 = (rng.randrange(1, N6) for _ in range(3))
        if rank([u, v, w0]) == 3: break
    p = rng.randrange(N6); sig = rng.choice(((1, 0), (0, 1), (1, 1))); t0, t1 = rng.choice(tops), rng.choice(tops); chi = rng.choice(('united', 'split'))
    assert inflate(patB(sig, t0, t1, chi), (p, [u, v, w0])) == nuB_words(p, u, v, w0, sig, t0, t1, chi)
def patT(t0, t1, chi):
    d = {}
    for tau in itertools.product((0, 1), repeat=4):
        for dl in (0, 1):
            names = []
            if tau[0] == 0 and (tau[1], tau[2]) != (0, 0):
                k = (tau[1], tau[2], dl); q = partner(t0, k)
                names.append('X%d' % k[2] if k[:2] == (0, 1) else ('X%d' % q[2] if q[:2] == (0, 1) else 'Z0'))
            if tau[1] == 0 and (tau[0], tau[3]) != (0, 0):
                k = (tau[0], tau[3], dl); q = partner(t1, k)
                names.append('X%d' % k[2] if k[:2] == (0, 1) else ('X%d' % q[2] if q[:2] == (0, 1) else ('Z0' if chi == 'united' else 'Z1')))
            if names:
                assert len(set(names)) == 1                # the two rules agree on the labels that are on both sides
                d[(tau, dl)] = names[0]
    return d
assert all(len(patT(t0, t1, 'split')) == 22 for t0 in tops for t1 in tops)
assert len({as_partition(patT(t0, t1, chi)) for t0 in tops for t1 in tops for chi in ('united', 'split')}) == 128
def nuT_words(w0, w1, d0, d1, p, t0, t1, chi):          # Definition def:E:nuT, read literally
    d = {}
    for a in range(1, N6):
        for b in (0, 1):
            g_ = par(a & p) ^ b
            if par(a & w0) == 0 and (par(a & w1), par(a & d0)) != (0, 0):
                k = (par(a & w1), par(a & d0), g_); q = partner(t0, k)
                d[(a, b)] = 'X%d' % k[2] if k[:2] == (0, 1) else ('X%d' % q[2] if q[:2] == (0, 1) else 'Z0')
            if par(a & w1) == 0 and (par(a & w0), par(a & d1)) != (0, 0):
                k = (par(a & w0), par(a & d1), g_); q = partner(t1, k)
                nm = 'X%d' % k[2] if k[:2] == (0, 1) else ('X%d' % q[2] if q[:2] == (0, 1) else ('Z0' if chi == 'united' else 'Z1'))
                assert d.get((a, b), nm) == nm
                d[(a, b)] = nm
    return as_partition(d)
for _ in range(30):
    while True:
        w0, w1, d0, d1 = (rng.randrange(1, N6) for _ in range(4))
        if rank([w0, w1, d0, d1]) == 4: break
    p = rng.randrange(N6); t0, t1 = rng.choice(tops), rng.choice(tops); chi = rng.choice(('united', 'split'))
    nd = inflate(patT(t0, t1, chi), (p, [w0, w1, d0, d1]))
    assert nd == nuT_words(w0, w1, d0, d1, p, t0, t1, chi) and sum(len(x) for x in nd) == 88
print('part 6: inflations at level 6 are the nodes nu_B, nu_T built from the words of the definitions: OK (40 + 30 random frames)')
print('ALL CHECKS PASS (parts 1 to 6)')
