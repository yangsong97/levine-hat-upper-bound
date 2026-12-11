#!/usr/bin/env python3
# theoremR_check.py : hypothesis (R2) of Theorem R (reductions/d6-shallow-addenda.md, Section 5) for all class partitions that are tops and
# for nodes of type A (u, v, w0, w1 independent) and of type B (w0 + w1 = u, v or u + v), on random configurations (plane, w0, w1).
# Node mu: the labels (a,b) of the class directions a (not orthogonal to both u and v) that lie in T_w0 or T_w1 are placed, label of
# class (a.u, a.v, a.p + b) in block t(class); everything else is free.  Checked for every non-flat pattern z of the three blocks:
#   P_z(x) <= M_z - 16 for every x outside the plane, M_z = max of P_z on the plane;   and  sum_z M_z / 8 + (free class directions)/2 = 24.
import sys, os, random, itertools, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigidity import par, H
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1); NCONF = int(sys.argv[2]) if len(sys.argv) > 2 else 20
classes = [(au, av, c) for au in (0, 1) for av in (0, 1) for c in (0, 1) if (au, av) != (0, 0)]
def set_partitions(items):
    if not items: yield []; return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        for i in range(len(p)): yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p
tops = []
for sp in set_partitions(classes):
    t = {c: i for i, b in enumerate(sp) for c in b}; asg = [0] * 6
    for (au, av, c), g in t.items(): asg[2 * ((au | av << 1) - 1) + c] = g
    if H(2, asg) == Fr(3, 8): tops.append(t)
print('partitions of the 6 classes: 203; tops (H_2 = 3/8):', len(tops), '; numbers of blocks:', sorted(set(len(set(t.values())) for t in tops)))
def rank(vs):
    vs = list(vs); r = 0
    for bit in range(6):
        piv = next((i for i in range(r, len(vs)) if vs[i] >> bit & 1), None)
        if piv is None: continue
        vs[r], vs[piv] = vs[piv], vs[r]
        for i in range(len(vs)):
            if i != r and vs[i] >> bit & 1: vs[i] ^= vs[r]
        r += 1
    return r
chi = np.array([[1 if par(a & x) == 0 else -1 for x in range(64)] for a in range(64)], dtype=np.int64)
def check(p, u, v, w0, w1, t):
    nb = len(set(t.values())); vb = np.zeros((nb, 64), dtype=np.int64); cfree = 0
    for a in range(1, 64):
        au, av = par(a & u), par(a & v)
        if (au, av) == (0, 0): continue
        if par(a & w0) == 1 and par(a & w1) == 1: cfree += 1; continue
        for b in (0, 1): vb[t[(au, av, (par(a & p) + b) & 1)]] += (1 if b else -1) * chi[a]
    plane = [p, p ^ u, p ^ v, p ^ u ^ v]; off = [x for x in range(64) if x not in plane]; tot = Fr(0); ok = True; Ms = []
    for z in range(1, (1 << nb) - 1):
        Pz = sum(vb[i] for i in range(nb) if z >> i & 1); Mz = int(Pz[plane].max()); ok &= int(Pz[off].max()) <= Mz - 16; tot += Fr(Mz, 1 << nb); Ms.append(Mz)
    Pall = sum(vb[i] for i in range(nb)); ok &= bool((Pall == 0).all())
    return ok, tot + Fr(cfree, 2), cfree, Ms
bad = 0; n = 0; seen = set()
for mode in ('A', 'Bu', 'Bv', 'Buv'):
    for _ in range(NCONF):
        while True:
            u, v, w0, w1 = (rng.randrange(1, 64) for _ in range(4)); p = rng.randrange(64)
            if rank([u, v]) < 2 or rank([u, v, w0]) < 3: continue
            if mode == 'A':
                if rank([u, v, w0, w1]) == 4: break
            else:
                w1 = w0 ^ {'Bu': u, 'Bv': v, 'Buv': u ^ v}[mode]; break
        for t in tops:
            ok, tot, cfree, Ms = check(p, u, v, w0, w1, t); n += 1; seen.add((mode[0], cfree, tuple(sorted(Ms)), tot))
            if not ok or tot != 24: bad += 1
print('configurations x tops checked:', n, '; (R2) fails or the total differs from 24:', bad)
for s in sorted(seen): print('  type %s: free class directions %d, sorted maxima M_z %s, sum M_z/8 + c/2 = %s' % s)
