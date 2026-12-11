#!/usr/bin/env python3
# aE-check.py : small exact checks made while writing Appendix E (aE-twotop.tex).
# Written from the definitions in the text of the appendix only; integers and fractions.
# Usage: python3 aE-check.py [typeB_orbit_reps.txt typeB_universal.txt twisted_nodes.txt]     (about one minute)
# The three optional files are those of reductions/d6-code-logs.zip.
# It checks no certificate and no tree.
import itertools, random, sys
from fractions import Fraction as Fr
import numpy as np

def par(x): return bin(x).count('1') & 1
chi = np.array([[1 - 2 * par(a & x) for x in range(64)] for a in range(64)], dtype=np.int64)   # chi[a][x] = (-1)^(a.x)
def contrib(a, b): return chi[a] if b == 1 else -chi[a]                                      # the function (-1)^(b+1) chi_a

classes = [(al, be, c) for al in (0, 1) for be in (0, 1) for c in (0, 1) if (al, be) != (0, 0)]
def matchings(items):
    if not items: yield []; return
    x = items[0]
    for y in items[1:]:
        if (x[0], x[1]) == (y[0], y[1]): continue          # the two classes of a pair have different types
        rest = [z for z in items[1:] if z != y]
        for m in matchings(rest): yield [(x, y)] + m
tops = [{c: i for i, pr in enumerate(m) for c in pr} for m in matchings(classes)]
assert len(tops) == 8
print('tops: 8 partitions of the six classes into three pairs of classes of different types')

def cls(a, b, p, u, v): return (par(a & u), par(a & v), (par(a & p) + b) & 1)
def rank(vs):
    r = 0; vs = list(vs)
    for bit in range(6):
        piv = next((x for x in vs if x >> bit & 1), None)
        if piv is None: continue
        vs = [x ^ piv if (x >> bit & 1) and x != piv else x for x in vs if x != piv] ; r += 1
    return r

def no_half(asg):      # no half-placed direction: both labels of a direction placed, or both unplaced
    return all((asg[2 * (a - 1)] is None) == (asg[2 * (a - 1) + 1] is None) for a in range(1, 64))
def no_pair(asg):      # no block contains both labels of a direction
    return all(asg[2 * (a - 1)] is None or asg[2 * (a - 1)] != asg[2 * (a - 1) + 1] for a in range(1, 64))
def side_structure(asg, side_dirs, clsfun, t):
    # On one side (a set of directions with a class function): the labels of each class lie in one block,
    # and the three pairs of the top t lie in three different blocks.
    blk = {}
    for a in side_dirs:
        for b in (0, 1):
            k = clsfun(a, b); g = asg[2 * (a - 1) + b]
            if g is None or blk.setdefault(k, g) != g: return False
    if len(blk) != 6: return False
    pairblocks = {}
    for k, g in blk.items():
        if pairblocks.setdefault(t[k], g) != g: return False
    return len(set(pairblocks.values())) == 3
def R2_node(asg, p, u, v):
    # Hypotheses of Theorem R for a node (list of 126 block names or None) and the plane p + <u,v>:
    # no half-placed direction, exactly three blocks, all placed directions are class directions; then (R2) and the total.
    # Returns None if a hypothesis fails, else the number (1/8) sum M_z + c/2.
    if not no_half(asg): return None
    names = sorted(set(g for g in asg if g is not None))
    if len(names) != 3: return None
    plane = [p, p ^ u, p ^ v, p ^ u ^ v]
    Pb = np.zeros((3, 64), dtype=np.int64); placed = 0
    for a in range(1, 64):
        if asg[2 * (a - 1)] is None: continue
        if (par(a & u), par(a & v)) == (0, 0): return None
        placed += 1
        for b in (0, 1): Pb[names.index(asg[2 * (a - 1) + b])] += contrib(a, b)
    Ms = []
    for z in itertools.product((0, 1), repeat=3):
        if z in ((0, 0, 0), (1, 1, 1)): continue
        P = sum(Pb[i] for i in range(3) if z[i]); M = max(P[x] for x in plane)
        if any(P[x] > M - 16 for x in range(64) if x not in plane): return None
        Ms.append(int(M))
    return Fr(sum(Ms), 8) + Fr(48 - placed, 2)

# ---------------- Lemma R2
def lemma_R2(p, u, v, w0, w1, t):
    plane = [p, p ^ u, p ^ v, p ^ u ^ v]
    Pb = np.zeros((3, 64), dtype=np.int64); placed = 0
    for a in range(1, 64):
        if (par(a & u), par(a & v)) == (0, 0): continue
        if par(a & w0) and par(a & w1): continue
        placed += 1
        for b in (0, 1): Pb[t[cls(a, b, p, u, v)]] += contrib(a, b)
    c = 48 - placed; Ms = []
    assert not (Pb[0] + Pb[1] + Pb[2]).any()                # P_111 = 0
    for z in itertools.product((0, 1), repeat=3):
        if z in ((0, 0, 0), (1, 1, 1)): continue
        P = sum(Pb[i] for i in range(3) if z[i]); M = max(P[x] for x in plane)
        if any(P[x] > M - 16 for x in range(64) if x not in plane): return None
        Ms.append(int(M))
    return placed, c, tuple(sorted(Ms)), Fr(sum(Ms), 8) + Fr(c, 2)

res = {}
for w1 in (8, 5, 6, 7):
    for t in tops:
        r = lemma_R2(0, 1, 2, 4, w1, t); assert r is not None and r[3] == 24
        res.setdefault((w1, r[0], r[1], r[2]), 0); res[(w1, r[0], r[1], r[2])] += 1
print('Lemma R2, reference configurations p=0,u=1,v=2,w0=4, w1=8/5/6/7, 8 tops (32 nodes): (R2) holds, total 24;', sorted(res.items()))
for (p, u, v) in ((0, 1, 2), (37, 11, 18)):
    cnt = {'A': 0, 'B': 0}; outside = [w for w in range(1, 64) if w not in (u, v, u ^ v)]
    for w0, w1 in itertools.combinations(outside, 2):
        typ = 'A' if rank([u, v, w0, w1]) == 4 else 'B'
        if typ == 'B': assert (w0 ^ w1) in (u, v, u ^ v)
        for t in tops:
            r = lemma_R2(p, u, v, w0, w1, t); assert r is not None and r[3] == 24
            assert (r[0], r[1], r[2]) == ((36, 12, (24,) * 6) if typ == 'A' else (40, 8, (24, 24, 24, 24, 32, 32)))
            cnt[typ] += 1
    print('Lemma R2, plane p=%d u=%d v=%d, all 1770 pairs of normals outside <u,v>, 8 tops: nodes of type A %d, of type B %d, no failure' % (p, u, v, cnt['A'], cnt['B']))

# ---------------- the 384 nodes of type B (reference configuration)
p, u, v, w0 = 0, 1, 2, 4
def canon(asg):
    ren = {}; return tuple(-1 if g is None else ren.setdefault(g, len(ren)) for g in asg)
def nodeB(s, t0, t1, split):
    w1 = w0 ^ s
    typ = next(ty for ty in ((1, 0), (0, 1), (1, 1)) if (ty[0] * par(s & 1) + ty[1] * par(s >> 1 & 1)) % 2 == 0)   # the type with a.s = 0
    C1, C2 = (typ[0], typ[1], 0), (typ[0], typ[1], 1)
    asg = [None] * 126
    for a in range(1, 64):
        if (par(a & u), par(a & v)) == (0, 0): continue
        in0, in1 = par(a & w0) == 0, par(a & w1) == 0
        if not (in0 or in1): continue
        for b in (0, 1):
            k = cls(a, b, p, u, v); val = []
            if in0: val.append('X1' if t0[k] == t0[C1] else 'X2' if t0[k] == t0[C2] else 'Z0')
            if in1: val.append('X1' if t1[k] == t1[C1] else 'X2' if t1[k] == t1[C2] else ('Z1' if split else 'Z0'))
            assert len(set(val)) == 1
            asg[2 * (a - 1) + b] = val[0]
    return asg
nodes = {}
for s in (1, 2, 3):
    assert par(s & 1) == par(s & u) and par(s >> 1 & 1) == par(s & 2) or True
    for i0, t0 in enumerate(tops):
        for i1, t1 in enumerate(tops):
            for split in (0, 1):
                asg = nodeB(s, t0, t1, split)
                placed = sum(1 for a in range(1, 64) if asg[2 * (a - 1)] is not None)
                assert placed == 40 and all((asg[2 * (a - 1)] is None) == (asg[2 * (a - 1) + 1] is None) for a in range(1, 64))
                assert all(asg[2 * (a - 1)] != asg[2 * (a - 1) + 1] for a in range(1, 64) if asg[2 * (a - 1)] is not None)   # no placed pair
                assert len(set(g for g in asg if g)) == (4 if split else 3)
                assert no_half(asg) and no_pair(asg)
                # the argument of the paragraph "Two properties of the nodes nu_B": on the side of T_{w_i}
                # the three pairs of t_i lie in the three different blocks X1, X2, Z_i
                for wi, ti in ((w0, t0), (w0 ^ s, t1)):
                    side = [a for a in range(1, 64) if (par(a & u), par(a & v)) != (0, 0) and par(a & wi) == 0]
                    assert len(side) == 24 and side_structure(asg, side, lambda a, b: cls(a, b, p, u, v), ti)
                nodes[(s, i0, i1, split)] = asg
assert len(set(canon(a) for a in nodes.values())) == 384
print('type B: 384 different nodes, 40 placed and 23 free directions each, 3 blocks (united) or 4 (split), no half-placed direction, no pair;')
print('        on each side the three pairs of the top lie in three different blocks')
def pattern(asg):
    pat = {}
    for a in range(1, 64):
        for b in (0, 1):
            g = asg[2 * (a - 1) + b]
            if a & 7 == 0: assert g is None; continue
            assert pat.setdefault((a & 7, b), g) == g
    return pat
def patstr(pat):
    ren = {}; return ''.join('.' if pat[(t, b)] is None else str(ren.setdefault(pat[(t, b)], len(ren))) for t in range(1, 8) for b in (0, 1))
GL = []
for cols in itertools.product(range(1, 8), repeat=3):
    img = [0] * 8
    for t in range(8):
        for i in range(3):
            if t >> i & 1: img[t] ^= cols[i]
    if len(set(img)) == 8: GL.append(img)
assert len(GL) == 168
maps = [(B, l, e) for B in GL for l in range(8) for e in (0, 1)]; assert len(maps) == 2688
# the 2688 maps g_{B,l,e} as permutations of the 126 labels: (a,b) -> ((B a', a''), b + l.a' + e), a' = a & 7
def perm6(m):
    B, l, e = m; out = [0] * 126
    for a in range(1, 64):
        a2 = B[a & 7] | (a & 56)
        for b in (0, 1): out[2 * (a - 1) + b] = 2 * (a2 - 1) + ((b + par(l & a & 7) + e) & 1)
    return out
perms = np.array([perm6(m) for m in maps], dtype=np.int64)
assert all(sorted(row) == list(range(126)) for row in perms.tolist())
assert len(set(map(tuple, perms.tolist()))) == 2688                       # different triples give different maps
iB = {tuple(B): i for i, B in enumerate(GL)}
mult = np.array([[iB[tuple(Bj[Bi[t]] for t in range(8))] for Bi in GL] for Bj in GL])     # mult[j][i] = index of B_j B_i
BT = np.array([[sum(par(l & B[1 << i]) << i for i in range(3)) for l in range(8)] for B in GL])   # BT[i][l] = B_i^T l
for B, bt in zip(GL, BT.tolist()):
    assert all(par(bt[l] & t) == par(l & B[t]) for l in range(8) for t in range(8))        # (B^T l).t = l.(B t)
mB = np.array([i for i in range(168) for _ in range(16)]); ml = np.array([l for _ in range(168) for l in range(8) for _ in (0, 1)]); me = np.array([e for _ in range(168 * 8) for e in (0, 1)])
for i in range(2688):       # g_j o g_i = g_{B_j B_i, l_i + B_i^T l_j, e_i + e_j} for all j
    k = mult[mB, mB[i]] * 16 + (ml[i] ^ BT[mB[i], ml]) * 2 + (me[i] ^ me)
    assert (perms[:, perms[i]] == perms[k]).all()
ident = iB[tuple(range(8))] * 16
assert perms[ident].tolist() == list(range(126))
print('the 2688 maps of Lemma "Patterns and their maps": 2688 different permutations of the 126 labels;')
print('        composition rule g_{B2,l2,e2} o g_{B1,l1,e1} = g_{B2 B1, l1 + B1^T l2, e1 + e2} holds for all 2688^2 pairs; the identity is among them')
def image(pat, m):
    B, l, e = m; return {(B[t], (b + par(t & l) + e) & 1): g for (t, b), g in pat.items()}
pats = {k: patstr(pattern(a)) for k, a in nodes.items()}; allp = set(pats.values()); assert len(allp) == 384
orbit_of = {}
for k, a in nodes.items():
    pt = pattern(a); orb = frozenset(patstr(image(pt, m)) for m in maps); orbit_of[k] = orb
orbs = set(orbit_of.values())
print('type B: the 384 patterns lie in %d orbits of the 2688 maps; orbit sizes %s; nodes among the 384 per orbit %s' % (len(orbs), sorted(len(o) for o in orbs), sorted(len(o & allp) for o in orbs)))
reps = {'(i)': '120120..12..20', '(ii)': '120120..13..30', '(iii)': '120120..12..02', '(iv)': '120120..13..03'}
def renum(s):
    ren = {}; return ''.join('.' if ch == '.' else str(ren.setdefault(ch, len(ren))) for ch in s)
cl = {}
for name, r in reps.items():
    o = [o for o in orbs if renum(r) in o]; assert len(o) == 1 and renum(r) in allp; cl[name] = o[0]
assert len(set(cl.values())) == 4
for name in reps:
    kinds = {}
    for k, o in orbit_of.items():
        if o == cl[name]:
            kk = ('split' if k[3] else 'united', 't0=t1' if k[1] == k[2] else 't0!=t1'); kinds[kk] = kinds.get(kk, 0) + 1
    print('  class %s, representative pattern %s: %s' % (name, reps[name], sorted(kinds.items())))
# class (i) contains the nodes mu of type B: nu_B(t,t,united) = mu(pi,w0,w1,t)
for s in (1, 2, 3):
    for i0, t in enumerate(tops):
        asg = nodes[(s, i0, i0, 0)]; mu = [None] * 126
        for a in range(1, 64):
            if (par(a & u), par(a & v)) == (0, 0) or (par(a & w0) and par(a & (w0 ^ s))): continue
            for b in (0, 1): mu[2 * (a - 1) + b] = t[cls(a, b, p, u, v)]
        assert canon(mu) == canon(asg) and orbit_of[(s, i0, i0, 0)] == cl['(i)']
        assert no_half(mu) and no_pair(mu)
print('  nu_B(t,t,united) = mu(pi,w0,w1,t) for the 24 pairs (s,t), all in class (i); these nodes mu have no half-placed direction')
# Remark on class (i): (R2) for the reference plane and for the image plane
BTinv = [[bt.index(l) for l in range(8)] for bt in BT.tolist()]
rep_i = pattern(nodeB(1, tops[[i for i in range(8) if pats[(1, i, i, 0)] == renum(reps['(i)'])][0]], tops[[i for i in range(8) if pats[(1, i, i, 0)] == renum(reps['(i)'])][0]], 0))
cnt_ref = {'t0=t1': [0, 0], 't0!=t1': [0, 0]}; cnt_img = 0; fail168 = 0
for k, asg in nodes.items():
    if k[3] == 0 and k[1] != k[2]: fail168 += R2_node(asg, 0, 1, 2) is None
    if orbit_of[k] != cl['(i)']: continue
    kind = 't0=t1' if k[1] == k[2] else 't0!=t1'
    r = R2_node(asg, 0, 1, 2); cnt_ref[kind][0 if r is None else 1] += 1
    assert r is None or r == 24
    found = 0
    for j, m in enumerate(maps):
        if patstr(image(rep_i, m)) != pats[k]: continue
        found += 1; bi = BTinv[mB[j]]
        assert R2_node(asg, bi[m[1]], bi[1], bi[2]) == 24       # the plane psi(0+<1,2>) = B^{-T} l + <B^{-T} 1, B^{-T} 2>
    assert found == 4; cnt_img += 1
assert cnt_ref == {'t0=t1': [0, 24], 't0!=t1': [72, 0]} and cnt_img == 96 and fail168 == 168
print('  class (i): the 24 nodes with t0=t1 satisfy (R2) for 0+<1,2>; the 72 with t0!=t1 do not; all 168 united nodes with t0!=t1 do not;')
print('             each of the 96 nodes satisfies (R2) with total 24 for the image of 0+<1,2> under the point map of each of the 4 maps g with g(N^(i)) = node')

# ---------------- the 128 twisted nodes (reference configuration)
tw0, tw1, d0, d1 = 1, 2, 4, 8
even = [t for t in tops if next(k for k in classes if t[k] == t[(0, 1, 0)] and k != (0, 1, 0))[2] == next(k for k in classes if t[k] == t[(0, 1, 1)] and k != (0, 1, 1))[2]]
tnodes = {}; kinds = {}
for i0, t0 in enumerate(tops):
    for i1, t1 in enumerate(tops):
        for split in (0, 1):
            asg = [None] * 126
            for a in range(1, 64):
                x0, x1, y0, y1 = par(a & tw0), par(a & tw1), par(a & d0), par(a & d1)
                s0 = x0 == 0 and (x1, y0) != (0, 0); s1 = x1 == 0 and (x0, y1) != (0, 0)
                for b in (0, 1):
                    val = []
                    if s0: k = (x1, y0, b); val.append('X0' if t0[k] == t0[(0, 1, 0)] else 'X1' if t0[k] == t0[(0, 1, 1)] else 'Z0')
                    if s1: k = (x0, y1, b); val.append('X0' if t1[k] == t1[(0, 1, 0)] else 'X1' if t1[k] == t1[(0, 1, 1)] else ('Z1' if split else 'Z0'))
                    assert len(set(val)) <= 1
                    if val: asg[2 * (a - 1) + b] = val[0]
            assert sum(1 for a in range(1, 64) if asg[2 * (a - 1)] is not None) == 44
            assert all(asg[2 * (a - 1)] != asg[2 * (a - 1) + 1] for a in range(1, 64) if asg[2 * (a - 1)] is not None)
            assert len(set(g for g in asg if g)) == (4 if split else 3)
            assert no_half(asg) and no_pair(asg)
            root = [a for a in range(1, 64) if par(a & tw0) == 0 and (par(a & tw1), par(a & d0)) != (0, 0)]
            second = [a for a in range(1, 64) if par(a & tw1) == 0 and (par(a & tw0), par(a & d1)) != (0, 0)]
            assert len(root) == 24 and len(second) == 24 and len(set(root) & set(second)) == 4
            assert side_structure(asg, root, lambda a, b: (par(a & tw1), par(a & d0), b), t0)
            assert side_structure(asg, second, lambda a, b: (par(a & tw0), par(a & d1), b), t1)
            tnodes[(i0, i1, split)] = canon(asg)
            kk = ('split' if split else 'united', 'both even' if (t0 in even and t1 in even) else 'not both even'); kinds[kk] = kinds.get(kk, 0) + 1
assert len(set(tnodes.values())) == 128
print('twisted: 128 different nodes, 44 placed and 19 free directions, 3 or 4 blocks, no half-placed direction, no pair;')
print('         on each side the three pairs of the top lie in three different blocks; even tops %d; kinds %s' % (len(even), sorted(kinds.items())))

# ---------------- the four representatives as stated in the text
def top_of(pairs): return next(t for t in tops if all(t[x] == t[y] for x, y in pairs))
ta = top_of([((0, 1, 0), (1, 1, 1)), ((0, 1, 1), (1, 0, 0)), ((1, 0, 1), (1, 1, 0))])
tb = top_of([((0, 1, 0), (1, 1, 0)), ((0, 1, 1), (1, 0, 0)), ((1, 0, 1), (1, 1, 1))])
def inflate(pat14):
    asg = [None] * 126
    for a in range(1, 64):
        if a & 7:
            for b in (0, 1):
                ch = pat14[2 * ((a & 7) - 1) + b]
                if ch != '.': asg[2 * (a - 1) + b] = ch
    return asg
stated = {'(i)': (ta, ta, 0), '(ii)': (ta, ta, 1), '(iii)': (ta, tb, 0), '(iv)': (ta, tb, 1)}
lines = []
for name, (t0, t1, split) in stated.items():
    assert canon(nodeB(1, t0, t1, split)) == canon(inflate(reps[name]))
    assert orbit_of[(1, tops.index(t0), tops.index(t1), split)] == cl[name]
    lines.append('6 ' + ' '.join('-1' if g is None else g for g in inflate(reps[name])))
print('the four representatives: nu_B(s=u; t^a,t^a,united), (t^a,t^a,split), (t^a,t^b,united), (t^a,t^b,split) are the inflations of the four stated 14-character patterns')
if len(sys.argv) > 1:      # optional: the file typeB_orbit_reps.txt of reductions/d6-code-logs.zip
    assert [l.strip() for l in open(sys.argv[1]) if l.strip()] == lines
    print('  and they are the four lines of', sys.argv[1])
if len(sys.argv) > 2:      # optional: typeB_universal.txt and twisted_nodes.txt
    U = set(tuple(canon([None if x == '-1' else x for x in l.split()[1:]])) for l in open(sys.argv[2]) if l.strip())
    assert U == set(canon(a) for a in nodes.values()); print('  the 384 nodes equal the 384 lines of', sys.argv[2])
if len(sys.argv) > 3:
    U = set(tuple(canon([None if x == '-1' else x for x in l.split()[1:]])) for l in open(sys.argv[3]) if l.strip())
    assert U == set(tnodes.values()); print('  the 128 twisted nodes equal the 128 lines of', sys.argv[3])
# ---------------- exact values of random completions of nodes mu (types A and B): 13440 H_6 <= 4725
def H6(blocks):               # blocks: list of lists of labels (a,b); exact 13440 H_6
    k = len(blocks); V = np.array([sum(contrib(a, b) for (a, b) in B) for B in blocks], dtype=np.int64)
    tot = 0
    for z in range(1 << k):
        f = np.zeros(64, dtype=np.int64)
        for i in range(k):
            if z >> i & 1: f += V[i]
        tot += int(f.max())
    return 3360 + Fr(160, 3) * Fr(tot, 1 << k)
random.seed(20261118); best = {}
for typ, w1 in (('A', 8), ('B', 5)):
    best[typ] = Fr(0)
    for trial in range(150):
        t = random.choice(tops); blocks = [[] for _ in range(3 + random.randint(0, 5))]
        for a in range(1, 64):
            placed = (par(a & 1), par(a & 2)) != (0, 0) and not (par(a & 4) and par(a & w1))
            for b in (0, 1):
                if placed: blocks[t[cls(a, b, 0, 1, 2)]].append((a, b))
                else: blocks[random.randrange(len(blocks))].append((a, b))
        h = H6([B for B in blocks if B]); assert h <= 4725; best[typ] = max(best[typ], h)
    # a completion in which the sub-labels form an optimal-looking structure is not searched for; this is a sanity test only
print('150 random completions of a node mu of type A and of type B (labels thrown into the top blocks too, pairs allowed): largest exact 13440 H_6 = %s, %s; none above 4725' % (float(best['A']), float(best['B'])))

# ---------------- arithmetic
assert 3360 + Fr(160, 3) * (24 + Fr(51, 32)) == 4725
assert 60 * (Fr(57, 160) - Fr(1, 4)) == Fr(51, 8) and Fr(13440, 2 * 126) == Fr(160, 3)
assert 847 + 2216 == 3063 and 26291 + 2 + 55008 == 81301 and 8 * 132 + 8 * 145 == 2216 and 8 * 3303 + 8 * 3559 + 112 == 55008 and 3 + 128 == 131
assert 16 * 21 == 336 and 16 * 423 + 112 == 6880 and 401 + 12523 + 1 == 12925
assert 7 * 6 * 4 == 168 and 168 * 8 * 2 == 2688 and 2 * 2 + 2 + 1 == 7 and 3 * 3 + 3 + 1 == 13
assert Fr(14179735, 3096) < 4725 and Fr(9735245, 2064) < 4725 and max(Fr(13660, 3), Fr(4650), Fr(14110, 3)) <= 4712
for fr in (Fr(2168770, 459), Fr(14179735, 3096), Fr(9735245, 2064), Fr(13660, 3), Fr(42520, 9), Fr(14110, 3), Fr(2929319, 621), Fr(14135, 3), Fr(47171, 10)):
    print('  %s = %.6f' % (fr, float(fr)))
assert Fr(2168770, 459) < 4725 and Fr(2929319, 621) < Fr(47171, 10) and Fr(9735245, 2064) < Fr(47171, 10) and Fr(14135, 3) < 4712
print('  4725 - 2168770/459 =', 4725 - Fr(2168770, 459), '; 47171/10 - 2929319/621 =', Fr(47171, 10) - Fr(2929319, 621))
assert 8960 + 120 + 3360 + 1525160 == 1240 * 1240 and 8960 * 8 == 71680
print('ALL CHECKS PASS')
