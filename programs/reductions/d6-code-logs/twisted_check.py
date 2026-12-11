#!/usr/bin/env python3
# twisted_check.py : stand-alone exact check of Proposition R4 of reductions/d6-shallow-addenda.md (Section 4.7): every completion of each of
# the 128 class-only nodes of a twisted pair (reference configuration w0 = 1, w1 = 2, d0 = 4, d1 = 8, p = 0) has 13440 H_6 <= 4725.
# Needs pb_check.py, tree_check.py and the directory twisted_trees/ (node_000.txt ... node_127.txt: for each node the certificate of the node
# or a free-direction tree in the format checked by tree_check.py).  The nodes are rebuilt here from the definition; the files are data.
import sys, os
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE)
from pb_check import parse
import tree_check
def par(v): return bin(v).count('1') & 1
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def blk_of(asg):
    ren = {}; return ''.join('.' if g < 0 else DIG[ren.setdefault(g, len(ren))] for g in asg)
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
w0, w1, d0, d1 = 1, 2, 4, 8
C0, C1 = (0, 1, 0), (0, 1, 1)
def ids(t, third): return {c: (0 if t[c] == t[C0] else 1 if t[c] == t[C1] else third) for c in classes}
nodes = []
for t0 in tops:
    for t1 in tops:
        for split in (0, 1):
            b0 = ids(t0, 2); b1 = ids(t1, 3 if split else 2); asg = [-1] * 126
            for a in range(1, 64):
                x0, x1, y0, y1 = par(a & w0), par(a & w1), par(a & d0), par(a & d1)
                s0 = x0 == 0 and (x1, y0) != (0, 0); s1 = x1 == 0 and (x0, y1) != (0, 0)
                for b in (0, 1):
                    if s0 and s1: assert b0[(x1, y0, b)] == b1[(x0, y1, b)]
                    if s0: asg[2 * (a - 1) + b] = b0[(x1, y0, b)]
                    elif s1: asg[2 * (a - 1) + b] = b1[(x0, y1, b)]
            assert sum(1 for a in range(1, 64) if asg[2 * (a - 1)] >= 0) == 44
            nodes.append((blk_of(asg), split, len(set(asg) - {-1})))
assert len(set(n[0] for n in nodes)) == 128
found = set(); ok_all = True; tot_inner = tot_leaves = 0; worst = Fr(0); kinds = {}
for fn in sorted(os.listdir(HERE + 'twisted_trees')):
    if not fn.startswith('node_'): continue
    path = HERE + 'twisted_trees/' + fn; root = parse(path)[0]['blk']
    verdict, st = tree_check.check(path, Fr(4725))
    if verdict != 'OK': ok_all = False; print(fn, verdict)
    else: found.add(root); tot_inner += st['inner']; tot_leaves += st['leaves']; worst = max(worst, st['maxbound'])
    split, k = next((n[1], n[2]) for n in nodes if n[0] == root) if root in set(n[0] for n in nodes) else (None, None)
    key = ('split' if split else 'united', st['inner'], st['leaves'], str(st['maxbound'])); kinds[key] = kinds.get(key, 0) + 1
missing = set(n[0] for n in nodes) - found
for key in sorted(kinds): print('  %3d nodes: %s, inner nodes %d, leaves %d, largest leaf bound %s = %.4f' % (kinds[key], key[0], key[1], key[2], key[3], float(Fr(key[3]))))
print('nodes built from the definition: 128; nodes with a file whose root is the node and whose check is OK: %d; missing: %d' % (len(found & set(n[0] for n in nodes)), len(missing)))
print('inner nodes %d, leaves %d (every certificate recomputed in exact integers), largest leaf bound %s = %.6f' % (tot_inner, tot_leaves, worst, float(worst)))
ok_all &= not missing
print('ALL 128 TWISTED NODES CLOSED AT 4725' if ok_all else 'CHECK FAILED'); sys.exit(0 if ok_all else 1)
