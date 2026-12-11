#!/usr/bin/env python3
# typeB_universal.py : writes the class-only nodes of type B (reductions/d6-shallow-addenda.md, Section 4): plane p + <u,v>, w0 outside <u,v>,
# s in <u,v> \ 0, w1 = w0 + s; the root side (class directions in T_w0) follows the top t0, the second side (class directions in T_w1) the top t1;
# block 0 = the block containing the class C_1 (a.s = 0, third coordinate 0), block 1 = the block containing C_2 (a.s = 0, third coordinate 1),
# block 2 = the third (private) top block of the root side, and the private top block of the second side is block 2 (united) or block 3 (split).
# Output: typeB_universal.txt ("6 asg..." lines, -1 = free) and typeB_universal.idx (one line per node: s-index, t0, t1, united/split).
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
p, u, v, w0 = 0, 1, 2, 4                      # reference configuration (u, v, w0 independent)
out = []; idx = []
for si, (i, j) in enumerate(((1, 0), (0, 1), (1, 1))):
    s = (u if i else 0) ^ (v if j else 0); w1 = w0 ^ s
    C1 = next(c for c in classes if (i * c[0] + j * c[1]) % 2 == 0 and c[2] == 0); C2 = (C1[0], C1[1], 1)
    def ids(t, third):
        m = {t[C1]: 0, t[C2]: 1}; assert len(m) == 2
        return {c: m.get(g, third) for c, g in t.items()}
    for a0, t0 in enumerate(tops):
        for a1, t1 in enumerate(tops):
            for split in (0, 1):
                b0 = ids(t0, 2); b1 = ids(t1, 3 if split else 2); asg = [-1] * 126
                for a in range(1, 64):
                    au, av = par(a & u), par(a & v)
                    if (au, av) == (0, 0): continue
                    in0, in1 = par(a & w0) == 0, par(a & w1) == 0
                    if not (in0 or in1): continue
                    for b in (0, 1):
                        c = (au, av, (par(a & p) + b) & 1)
                        if in0 and in1: assert b0[c] == b1[c] and b0[c] < 2
                        asg[2 * (a - 1) + b] = b0[c] if in0 else b1[c]
                out.append('6 ' + ' '.join(map(str, asg))); idx.append('%d s=%d t0=%d t1=%d %s' % (len(idx), s, a0, a1, 'split' if split else 'united'))
open(HERE + 'typeB_universal.txt', 'w').write('\n'.join(out) + '\n'); open(HERE + 'typeB_universal.idx', 'w').write('\n'.join(idx) + '\n')
print('nodes', len(out), 'distinct', len(set(out)))
