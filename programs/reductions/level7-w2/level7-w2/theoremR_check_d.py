#!/usr/bin/env python3
# theoremR_check_d.py LEVEL [seed] [nconf] : hypothesis (R2) of Theorem R at level LEVEL (6: Section 4.2 of reductions/d6-shallow-addenda.md;
# 7: the transcription used for (W2_7), reductions/level7-plan.md).  Node mu(pi, w0, w1, t): the labels (a,b) of the class directions a of the plane
# pi = p + <u,v> that lie in T_w0 or T_w1 are placed, label of class (a.u, a.v, a.p + b) in block t(class); everything else is free.
# Checked for every top t and every non-constant pattern z of the three blocks:
#   P_z(x) <= M_z - S for every x outside the plane, M_z = max of P_z on the plane, S = 2^(LEVEL-2) (16 at level 6, 32 at level 7);
#   sum_z M_z / 8 + (free class directions)/2 = 3 * 2^(LEVEL-3)   (24 at level 6, 48 at level 7);   P_111 = 0.
# Types: A (u, v, w0, w1 independent), B (w0 + w1 = u, v or u + v).
# First the four REFERENCE configurations p = 0, u = 1, v = 2, w0 = 4 with w1 = 8 (type A), w1 = 5, 6, 7 (type B, w0 + w1 = u, v, u + v), all 8 tops:
# every configuration of a type and sub-type is the image of its reference configuration under an affine map of the points, so these 32 nodes
# prove the statement for all configurations.  Then NCONF random configurations of each type and sub-type as a control.
import sys, os, random, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rigidity import par, H
D = int(sys.argv[1]); N = 1 << D; S = 1 << (D - 2); TOT = 3 * (1 << (D - 3))
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1); NCONF = int(sys.argv[3]) if len(sys.argv) > 3 else 25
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
assert len(tops) == 8 and all(len(set(t.values())) == 3 for t in tops)
def rank(vs):
    vs = list(vs); r = 0
    for bit in range(D):
        piv = next((i for i in range(r, len(vs)) if vs[i] >> bit & 1), None)
        if piv is None: continue
        vs[r], vs[piv] = vs[piv], vs[r]
        for i in range(len(vs)):
            if i != r and vs[i] >> bit & 1: vs[i] ^= vs[r]
        r += 1
    return r
chi = np.array([[1 if par(a & x) == 0 else -1 for x in range(N)] for a in range(N)], dtype=np.int64)
def check(p, u, v, w0, w1, t):
    vb = np.zeros((3, N), dtype=np.int64); cfree = 0; placed = 0
    for a in range(1, N):
        au, av = par(a & u), par(a & v)
        if (au, av) == (0, 0): continue
        if par(a & w0) == 1 and par(a & w1) == 1: cfree += 1; continue
        placed += 1
        for b in (0, 1): vb[t[(au, av, (par(a & p) + b) & 1)]] += (1 if b else -1) * chi[a]
    plane = [p, p ^ u, p ^ v, p ^ u ^ v]; off = [x for x in range(N) if x not in plane]; tot = Fr(0); ok = True; Ms = []
    for z in range(1, 7):
        Pz = sum(vb[i] for i in range(3) if z >> i & 1); Mz = int(Pz[plane].max()); ok &= int(Pz[off].max()) <= Mz - S; tot += Fr(Mz, 8); Ms.append(Mz)
    ok &= bool((vb.sum(axis=0) == 0).all())
    return ok, tot + Fr(cfree, 2), cfree, placed, Ms
bad = 0; n = 0; seen = set(); refbad = 0; refn = 0; refseen = set()
for mode, w1 in (('A', 8), ('Bu', 5), ('Bv', 6), ('Buv', 7)):
    p, u, v, w0 = 0, 1, 2, 4
    assert rank([u, v, w0]) == 3 and (rank([u, v, w0, w1]) == 4 if mode == 'A' else w1 == w0 ^ {'Bu': u, 'Bv': v, 'Buv': u ^ v}[mode])
    for t in tops:
        ok, tot, cfree, placed, Ms = check(p, u, v, w0, w1, t); refn += 1; refseen.add((mode, w1, placed, cfree, tuple(sorted(Ms)), tot))
        if not ok or tot != TOT: refbad += 1
print('level %d: reference configurations p = 0, u = 1, v = 2, w0 = 4, w1 = 8 / 5 / 6 / 7, all 8 tops: nodes %d; (R2) fails or the total differs: %d' % (D, refn, refbad))
for s_ in sorted(refseen): print('  type %s (w1 = %d): class directions placed %d, free %d, sorted maxima M_z %s, sum M_z/8 + c/2 = %s' % s_)
for mode in ('A', 'Bu', 'Bv', 'Buv'):
    for _ in range(NCONF):
        while True:
            u, v, w0, w1 = (rng.randrange(1, N) for _ in range(4)); p = rng.randrange(N)
            if rank([u, v]) < 2 or rank([u, v, w0]) < 3: continue
            if mode == 'A':
                if rank([u, v, w0, w1]) == 4: break
            else:
                w1 = w0 ^ {'Bu': u, 'Bv': v, 'Buv': u ^ v}[mode]; break
        for t in tops:
            ok, tot, cfree, placed, Ms = check(p, u, v, w0, w1, t); n += 1; seen.add((mode[0], placed, cfree, tuple(sorted(Ms)), tot))
            if not ok or tot != TOT: bad += 1
print('level %d: off-plane margin S = %d, expected total %d; configurations x tops checked: %d; (R2) fails or the total differs: %d' % (D, S, TOT, n, bad))
for s in sorted(seen): print('  type %s: class directions placed %d, free %d, sorted maxima M_z %s, sum M_z/8 + c/2 = %s' % s)
h1 = Fr(17, 48); h2 = Fr(1401, 3968)
if D == 7:
    for h in (h1, h2): print('  bound 3360 + (3360/127)(48 + 31(h - 1/4)) with max H_5 <= %s: %s = %.6f' % (h, 3360 + Fr(3360, 127) * (48 + 31 * (h - Fr(1, 4))), float(3360 + Fr(3360, 127) * (48 + 31 * (h - Fr(1, 4))))))
if D == 6: print('  bound 3360 + (160/3)(24 + 15(57/160 - 1/4)) = %s' % (3360 + Fr(160, 3) * (24 + 15 * (Fr(57, 160) - Fr(1, 4)))))
sys.exit(1 if bad or refbad else 0)
