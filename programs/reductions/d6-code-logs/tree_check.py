#!/usr/bin/env python3
# tree_check.py FILE TAU : exact check of a free-direction tree written by "pbb ... rec" with PBBDUMP (reductions/d6-shallow-addenda.md,
# rules (F) and (D)).  FILE contains NODE entries (block string + certificate, format of reductions/d6-direct-bound-vectors.txt) and lines
# "BRANCH <id> <direction>".  The root is the first NODE entry.  The checker does not trust the program's tree: starting from the root block
# string it generates the k^2 + k + 1 pair-free placements of the stated direction itself, renumbers the blocks of each child in order of
# first appearance, and looks the child up among the entries.  A node without a BRANCH line must have a certificate that pb_check.analyse
# accepts ((C1), (C2), N recomputed in integers) with exact bound <= TAU.  If the check passes, every completion of the root node has
# 13440 H_d <= TAU.
import sys, os
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE)
from pb_check import parse, analyse
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def canon(blk):
    ren = {}; out = []
    for c in blk:
        if c == '.': out.append('.')
        else: out.append(DIG[ren.setdefault(c, len(ren))])
    return ''.join(out)
def children(blk, a):
    k = len(set(blk) - {'.'}); l0 = 2 * (a - 1); l1 = l0 + 1; assert blk[l0] == '.' and blk[l1] == '.'
    out = []
    for i in range(k + 1):
        for j in range(k + 1):
            if i == j and i < k: continue
            c = list(blk); c[l1] = DIG[i]; c[l0] = DIG[k + 1] if (i == k and j == k) else DIG[j]; out.append(canon(''.join(c)))
    assert len(out) == k * k + k + 1 and len(set(out)) == len(out)
    return out
def check(fn, tau):
    ents = parse(fn); branch = {}
    for l in open(fn):
        if l.startswith('BRANCH'): t = l.split(); branch[int(t[1])] = int(t[2])
    by = {}
    for e in ents:
        assert canon(e['blk']) == e['blk'], 'entry %d: blocks not numbered in order of first appearance' % e['id']
        by.setdefault(e['blk'], []).append(e)
    root = ents[0]['blk']; stats = dict(inner=0, leaves=0, maxbound=Fr(0), depth=0, maxk=0); seen = {}
    stack = [(root, 0)]
    while stack:
        blk, depth = stack.pop()
        if blk in seen: continue
        seen[blk] = 1; es = by.get(blk)
        if es is None: return 'FAIL: a child is missing from the file (block string %s)' % blk, stats
        dirs = [branch[e['id']] for e in es if e['id'] in branch]
        if dirs:
            stats['inner'] += 1; stats['depth'] = max(stats['depth'], depth + 1)
            for c in children(blk, dirs[0]): stack.append((c, depth + 1))
        else:
            ok = False
            for e in es:
                r = analyse(e)
                if not r['fail'] and r['bound'] <= tau: ok = True; stats['maxbound'] = max(stats['maxbound'], r['bound']); stats['maxk'] = max(stats['maxk'], r['k']); break
            if not ok: return 'FAIL: leaf without a valid certificate with bound <= tau (block string %s)' % blk, stats
            stats['leaves'] += 1
    return 'OK', stats
if __name__ == '__main__':
    tau = Fr(sys.argv[2]); verdict, st = check(sys.argv[1], tau)
    print('%s: %s; tau = %s; inner nodes %d, leaves %d (each with an exactly checked certificate), depth %d, largest number of blocks at a leaf %d, largest leaf bound %s = %.6f' % (
        sys.argv[1], verdict, tau, st['inner'], st['leaves'], st['depth'], st['maxk'], st['maxbound'], float(st['maxbound'])))
    sys.exit(0 if verdict == 'OK' else 1)
