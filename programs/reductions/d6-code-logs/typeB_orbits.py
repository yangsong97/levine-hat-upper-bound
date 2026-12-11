#!/usr/bin/env python3
# typeB_orbits.py : orbits of the 384 class-only nodes of type B (typeB_universal.txt) under the symmetries of level 6 that respect the
# construction.  A node of this kind is the inflation of a partial partition of the 14 labels (tau, b) of level 3, tau = (a.u, a.v, a.w0):
# the block of the label (a, b) depends only on (tau(a), b).  The group AGL(3,2) x {exchange} (order 2688) acts on these patterns
# (tau -> B tau, b -> b + l(tau) + eps) and every element lifts to an element of G_6 mapping inflation to inflation.
# Output: one representative per orbit (typeB_orbit_reps.txt), with the orbit sizes and the kinds (united / split, same top or not).
import sys, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE)
from rigidity import par
u, v, w0 = 1, 2, 4
nodes = [list(map(int, l.split()[1:])) for l in open(HERE + 'typeB_universal.txt')]; idx = [l.split() for l in open(HERE + 'typeB_universal.idx')]
def pattern(asg):
    pat = {}
    for a in range(1, 64):
        tau = (par(a & u), par(a & v), par(a & w0)); t = tau[0] | tau[1] << 1 | tau[2] << 2
        for b in (0, 1):
            g = asg[2 * (a - 1) + b]
            if t == 0: assert g == -1; continue
            assert pat.setdefault((t, b), g) == g       # the block depends only on (tau, b)
    return pat
# GL(3,2) as 3x3 matrices over F_2 acting on t (bit vectors)
def mats():
    out = []
    for cols in itertools.product(range(1, 8), repeat=3):
        img = {}
        for t in range(8):
            x = 0
            for i in range(3):
                if t >> i & 1: x ^= cols[i]
            img[t] = x
        if len(set(img.values())) == 8: out.append(img)
    return out
GL = mats(); assert len(GL) == 168
def canon(pat):
    best = None
    for B in GL:
        for l in range(8):
            for eps in (0, 1):
                new = {}
                for (t, b), g in pat.items(): new[(B[t], (b + par(t & l) + eps) & 1)] = g
                ren = {}; key = []
                for t in range(1, 8):
                    for b in (0, 1):
                        g = new[(t, b)]
                        if g < 0: key.append(-1)
                        else: key.append(ren.setdefault(g, len(ren)))
                key = tuple(key)
                if best is None or key < best: best = key
    return best
orb = {}
for i, asg in enumerate(nodes):
    orb.setdefault(canon(pattern(asg)), []).append(i)
print('nodes', len(nodes), 'orbits', len(orb))
reps = []
for key, members in sorted(orb.items(), key=lambda kv: kv[1][0]):
    kinds = sorted(set((idx[i][4], idx[i][2][3:] == idx[i][3][3:]) for i in members))
    print('orbit of size %3d, representative node %3d (%s), kinds (united/split, t0 == t1): %s; level-3 pattern %s' % (len(members), members[0], ' '.join(idx[members[0]][1:]), kinds, ''.join('.' if x < 0 else str(x) for x in key)))
    reps.append(members[0])
open(HERE + 'typeB_orbit_reps.txt', 'w').write('\n'.join('6 ' + ' '.join(map(str, nodes[i])) for i in reps) + '\n')
open(HERE + 'typeB_orbit_reps.idx', 'w').write('\n'.join(' '.join(idx[i]) for i in reps) + '\n')
