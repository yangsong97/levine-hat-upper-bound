#!/usr/bin/env python3
# structure_check.py : stand-alone exact check of the finite computations behind Proposition R3 and Lemma R2 of
# reductions/d6-shallow-addenda.md (Sections 4.2, 4.3).  Python 3 with numpy; all arithmetic in integers and fractions.
# Needs in the same directory: pb_check.py (exact certificate checker), tree_check.py (exact tree checker), and the data files
#   typeB_orbit_reps.txt   the four representatives ("6 asg..." lines, -1 = free label)
#   typeB_orbit_maps.txt   per node: node, representative, B(1) B(2) B(4), l, eps   (element of G_6, see step 2)
#   typeB_split_tree_4725.txt   the free-direction tree of the representative of orbit (ii)  (unzip typeB_split_tree_4725.zip)
#   typeB_twisted_certs.txt     the certificates of the representatives of orbits (iii), (iv)
# Steps: 1. build the 384 class-only nodes of type B from their definition.  2. every node is the image of a representative under the stated
# element of G_6.  3. representative (i): the hypothesis (R2) of Theorem R and the value 24 (so the bound is 4725).  4. representative (ii):
# the tree, every leaf certificate recomputed, all leaf bounds <= 4725.  5. representatives (iii), (iv): certificates, bounds <= 4725.
# 6. Lemma R2 for the nodes of type A and of type B (same top, united) at the reference configuration, all 8 tops.
import sys, os, itertools
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE)
from pb_check import parse, analyse
import tree_check
def par(v): return bin(v).count('1') & 1
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def canon(asg):
    ren = {}; return tuple(-1 if g < 0 else ren.setdefault(g, len(ren)) for g in asg)
def blk_of(asg): return ''.join('.' if g < 0 else DIG[g] for g in canon(asg))
ok_all = True
def report(step, ok, text):
    global ok_all; ok_all &= bool(ok); print('step %s: %s  %s' % (step, 'PASS' if ok else 'FAIL', text), flush=True)
# tops: the partitions of the six classes (alpha, beta, c) into three blocks of two non-complementary classes
classes = [(al, be, c) for al in (0, 1) for be in (0, 1) for c in (0, 1) if (al, be) != (0, 0)]
def matchings(items):
    if not items: yield []; return
    x = items[0]
    for y in items[1:]:
        if (x[0], x[1]) == (y[0], y[1]): continue
        rest = [z for z in items[1:] if z != y]
        for m in matchings(rest): yield [(x, y)] + m
tops = [{c: i for i, pr in enumerate(m) for c in pr} for m in matchings(classes)]
assert len(tops) == 8
p, u, v, w0 = 0, 1, 2, 4
# step 1
nodes = []
for (i, j) in ((1, 0), (0, 1), (1, 1)):
    s = (u if i else 0) ^ (v if j else 0); w1 = w0 ^ s
    C1 = next(c for c in classes if (i * c[0] + j * c[1]) % 2 == 0 and c[2] == 0); C2 = (C1[0], C1[1], 1)
    for t0 in tops:
        for t1 in tops:
            for split in (0, 1):
                def ids(t, third): return {c: (0 if t[c] == t[C1] else 1 if t[c] == t[C2] else third) for c in classes}
                b0 = ids(t0, 2); b1 = ids(t1, 3 if split else 2); asg = [-1] * 126
                for a in range(1, 64):
                    al, be = par(a & u), par(a & v)
                    if (al, be) == (0, 0): continue
                    in0, in1 = par(a & w0) == 0, par(a & w1) == 0
                    if not (in0 or in1): continue
                    for b in (0, 1):
                        c = (al, be, (par(a & p) + b) & 1); asg[2 * (a - 1) + b] = b0[c] if in0 else b1[c]
                        if in0 and in1: assert b0[c] == b1[c]
                nodes.append(canon(asg))
report('1', len(set(nodes)) == 384, '384 class-only nodes of type B built (3 choices of s, 8 x 8 tops, united / split), all different')
# step 2
reps = [list(map(int, l.split()[1:])) for l in open(HERE + 'typeB_orbit_reps.txt')]
def apply(asg, c1, c2, c4, l, eps):
    B = [(c1 if t & 1 else 0) ^ (c2 if t & 2 else 0) ^ (c4 if t & 4 else 0) for t in range(8)]; assert len(set(B)) == 8
    out = [-1] * 126
    for a in range(1, 64):
        a2 = B[a & 7] | (a & 56)
        for b in (0, 1): out[2 * (a2 - 1) + (b ^ par((a & 7) & l) ^ eps)] = asg[2 * (a - 1) + b]
    return out
covered = set(); cnt = [0, 0, 0, 0]; good = True
for l in open(HERE + 'typeB_orbit_maps.txt'):
    t = list(map(int, l.split())); img = canon(apply(reps[t[1]], t[2], t[3], t[4], t[5], t[6]))
    if img in set(nodes): covered.add(img); cnt[t[1]] += 1
    else: good = False
report('2', good and covered == set(nodes), 'every node is the image of a representative under an element (a,b) -> (B(a&7)|(a&56), b + par((a&7)&l) + eps) of G_6; nodes per representative %s' % cnt)
# step 3 and 6: hypothesis (R2) and the value sum M_z/8 + c/2 for three-block class nodes
def R2(asg, plane):
    pp, uu, vv = plane; blocks = sorted(set(g for g in asg if g >= 0))
    if len(blocks) != 3: return None
    P = [[0] * 64 for _ in range(3)]; D = 0
    for a in range(1, 64):
        if asg[2 * (a - 1)] < 0: continue
        if (par(a & uu), par(a & vv)) == (0, 0): return None       # a placed sub-direction: Theorem R does not apply
        D += 1
        for b in (0, 1):
            g = blocks.index(asg[2 * (a - 1) + b])
            for x in range(64): P[g][x] += (1 if b else -1) * (1 if par(a & x) == 0 else -1)
    pts = [pp, pp ^ uu, pp ^ vv, pp ^ uu ^ vv]; tot = Fr(0)
    for z in range(1, 7):
        Pz = [sum(P[g][x] for g in range(3) if z >> g & 1) for x in range(64)]; Mz = max(Pz[x] for x in pts)
        if max(Pz[x] for x in range(64) if x not in pts) > Mz - 16: return None
        tot += Fr(Mz, 8)
    return 3360 + Fr(160, 3) * (tot + Fr(48 - D, 2) + Fr(51, 32))
b = R2(reps[0], (p, u, v)); report('3', b is not None and b <= 4725, 'representative (i): (R2) holds for the plane <1,2> through 0, bound of Theorem R = %s' % b)
# step 4
e = parse(HERE + 'typeB_split_tree_4725.txt')[0]
verdict, st = tree_check.check(HERE + 'typeB_split_tree_4725.txt', Fr(4725))
report('4', e['blk'] == blk_of(reps[1]) and verdict == 'OK', 'representative (ii): root of the tree is the representative; tree check %s: inner nodes %d, leaves %d, largest leaf bound %s' % (verdict, st['inner'], st['leaves'], st['maxbound']))
# step 5
ents = parse(HERE + 'typeB_twisted_certs.txt'); good = len(ents) == 2; txt = []
for e, r in zip(ents, reps[2:4]):
    a = analyse(e); good &= (e['blk'] == blk_of(r)) and not a['fail'] and a['bound'] <= 4725; txt.append(str(a['bound']))
report('5', good, 'representatives (iii), (iv): certificates valid, bounds %s' % ', '.join(txt))
# step 6
good = True; n = 0
for kind in ('A', 'B'):
    for (i, j) in ((1, 0), (0, 1), (1, 1)):
        w1 = 8 if kind == 'A' else w0 ^ (u if i else 0) ^ (v if j else 0)
        for t in tops:
            asg = [-1] * 126
            for a in range(1, 64):
                al, be = par(a & u), par(a & v)
                if (al, be) == (0, 0) or (par(a & w0) == 1 and par(a & w1) == 1): continue
                for b in (0, 1): asg[2 * (a - 1) + b] = t[(al, be, (par(a & p) + b) & 1)]
            bb = R2(asg, (p, u, v)); good &= (bb == 4725); n += 1
        if kind == 'A': break
report('6', good, 'Lemma R2 at the reference configuration: %d nodes (type A: w1 = 8; type B: w1 = w0 + s), all 8 tops: (R2) holds and the bound is exactly 4725' % n)
print('ALL STEPS PASS' if ok_all else 'SOME STEP FAILED'); sys.exit(0 if ok_all else 1)
