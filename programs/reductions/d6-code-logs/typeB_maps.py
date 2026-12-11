#!/usr/bin/env python3
# typeB_maps.py : for each of the 384 class-only nodes of type B (typeB_universal.txt) an explicit element of G_6 that maps one of the four
# orbit representatives (typeB_orbit_reps.txt) onto it.  Reference configuration u = 1, v = 2, w0 = 4, so tau(a) = a & 7.  The element is
#   (a, b) -> ( B(a & 7) | (a & 56),  b + par((a & 7) & l) + eps ),   B in GL(3,2) given by the images of 1, 2, 4.
# Output typeB_orbit_maps.txt: one line per node:  node  representative  B(1) B(2) B(4)  l  eps
import sys, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
def par(v): return bin(v).count('1') & 1
nodes = [list(map(int, l.split()[1:])) for l in open(HERE + 'typeB_universal.txt')]
reps = [list(map(int, l.split()[1:])) for l in open(HERE + 'typeB_orbit_reps.txt')]
def canon(asg):
    ren = {}; return tuple(-1 if g < 0 else ren.setdefault(g, len(ren)) for g in asg)
def apply(asg, c1, c2, c4, l, eps):
    B = [0] * 8
    for t in range(8): B[t] = (c1 if t & 1 else 0) ^ (c2 if t & 2 else 0) ^ (c4 if t & 4 else 0)
    out = [-1] * 126
    for a in range(1, 64):
        a2 = B[a & 7] | (a & 56)
        for b in (0, 1): out[2 * (a2 - 1) + (b ^ par((a & 7) & l) ^ eps)] = asg[2 * (a - 1) + b]
    return out
mats = [c for c in itertools.product(range(1, 8), repeat=3) if len({(c[0] if t & 1 else 0) ^ (c[1] if t & 2 else 0) ^ (c[2] if t & 4 else 0) for t in range(8)}) == 8]
assert len(mats) == 168
images = {}
for ri, r in enumerate(reps):
    for c in mats:
        for l in range(8):
            for eps in (0, 1): images.setdefault(canon(apply(r, c[0], c[1], c[2], l, eps)), (ri, c[0], c[1], c[2], l, eps))
out = []
for i, nd in enumerate(nodes):
    m = images.get(canon(nd)); assert m is not None, 'node %d is not an image of a representative' % i
    out.append('%d %d %d %d %d %d %d' % ((i,) + m))
open(HERE + 'typeB_orbit_maps.txt', 'w').write('\n'.join(out) + '\n')
cnt = {}
for l in out: cnt[int(l.split()[1])] = cnt.get(int(l.split()[1]), 0) + 1
print('nodes', len(out), 'per representative', cnt)
