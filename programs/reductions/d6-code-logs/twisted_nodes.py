#!/usr/bin/env python3
# twisted_nodes.py : the class-only nodes of twisted pairs (reductions/d6-shallow-addenda.md, Section 4.7).
# Reference configuration: w0 = 1, w1 = 2, d0 = 4, d1 = 8, p = 0.  pi_0 = <w1, d0> is a plane of F_2^6/<w0>, pi_1 = <w0, d1> a plane of F_2^6/<w1>.
# Root side: the labels (a, b) of the class directions of pi_0 in T_w0 (a.w0 = 0, (a.w1, a.d0) != 0), class (a.w1, a.d0, b), follow the top t0;
# second side: the class directions of pi_1 in T_w1 (a.w1 = 0, (a.w0, a.d1) != 0), class (a.w0, a.d1, b), follow the top t1.
# The classes (0,1,g) of the two sides share the labels with a.w0 = a.w1 = 0, a.d0 = a.d1 = 1, so they lie in one block:
# block 0 = the block containing the classes (0,1,0) of both sides, block 1 = the block containing the classes (0,1,1),
# block 2 = the third top block of the root side, and the third top block of the second side is block 2 (united) or block 3 (split).
# Output: twisted_nodes.txt ("6 asg..." lines, -1 = free; 44 directions placed, 19 free) and twisted_nodes.idx.
import sys, os
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE)
from rigidity import par, H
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
assert len(tops) == 8
w0, w1, d0, d1 = 1, 2, 4, 8
C0, C1 = (0, 1, 0), (0, 1, 1)
def ids(t, third):
    m = {t[C0]: 0, t[C1]: 1}; assert len(m) == 2
    return {c: m.get(g, third) for c, g in t.items()}
out = []; idx = []
for a0, t0 in enumerate(tops):
    for a1, t1 in enumerate(tops):
        for split in (0, 1):
            b0 = ids(t0, 2); b1 = ids(t1, 3 if split else 2); asg = [-1] * 126; placed = 0
            for a in range(1, 64):
                x0, x1, y0, y1 = par(a & w0), par(a & w1), par(a & d0), par(a & d1)
                side0 = x0 == 0 and (x1, y0) != (0, 0); side1 = x1 == 0 and (x0, y1) != (0, 0)
                if not (side0 or side1): continue
                placed += 1
                for b in (0, 1):
                    g0 = b0[(x1, y0, b)] if side0 else None; g1 = b1[(x0, y1, b)] if side1 else None
                    if side0 and side1: assert g0 == g1 and g0 < 2
                    asg[2 * (a - 1) + b] = g0 if side0 else g1
            assert placed == 44
            out.append('6 ' + ' '.join(map(str, asg))); idx.append('%d t0=%d t1=%d %s' % (len(idx), a0, a1, 'split' if split else 'united'))
open(HERE + 'twisted_nodes.txt', 'w').write('\n'.join(out) + '\n'); open(HERE + 'twisted_nodes.idx', 'w').write('\n'.join(idx) + '\n')
print('nodes', len(out), 'distinct', len(set(out)))
