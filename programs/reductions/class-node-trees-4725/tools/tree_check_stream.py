#!/usr/bin/env python3
# tree_check_stream.py FILE TAU [WORKERS] : the check of tree_check.py for large files (same rules, same verdict), without loading the file
# (accepts NODE lines with or without "level=d"; without it the level is taken from the length of the block string):
#   pass 1 reads the file once and records, for every NODE entry, its block string and its position, and the BRANCH lines;
#   then the tree is walked from the root (first NODE entry): the children of every inner node are generated here (tree_check.children),
#   each must occur in the file; a node without a BRANCH line is a leaf and needs a certificate that pb_check.analyse accepts
#   ((C1), (C2), N recomputed in integers) with exact bound <= TAU.  The leaf certificates are read from their positions and checked in
#   WORKERS processes (default 4).  If the check passes, every completion of the root node has 13440 H_d <= TAU.
import sys, os, multiprocessing
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE)
for extra in (HERE + '../', ):
    if os.path.exists(extra + 'pb_check.py'): sys.path.insert(0, extra)
from pb_check import analyse
import tree_check
def parse_entry(text):
    e = None
    for l in text.split('\n'):
        t = l.split()
        if not t or t[0].startswith('#'): continue
        if t[0] == 'NODE': e = {'id': int(t[1]), 'w': {}, 'expect': 'ok'}; e['level'] = int(t[2].split('=')[1]) if len(t) > 2 and t[2].startswith('level=') else None
        elif t[0] == 'blk':
            e['blk'] = t[1]
            if e['level'] is None: e['level'] = (len(t[1]) // 2 + 1).bit_length() - 1   # n = 2 (2^d - 1) labels
        elif t[0] == 'blocks': e['k'] = int(t[1]); e['free'] = list(map(int, t[t.index('free') + 1:]))
        elif t[0] == 'W': e['W'] = int(t[1])
        elif t[0] == 'w': e['w'][(int(t[1]), t[2])] = [tuple(map(int, x.split(':'))) for x in t[3:]]
        elif t[0] == 'sumPstar': e['sumP'] = int(t[1])
        elif t[0] == 'N': e['N'] = int(t[1])
    return e
FN = None; TAU = None
def check_leaf(job):
    blk, spans = job
    with open(FN, 'rb') as f:
        for (o0, o1) in spans:
            f.seek(o0); e = parse_entry(f.read(o1 - o0).decode())
            if e is None or e.get('blk') != blk: continue
            r = analyse(e)
            if not r['fail'] and r['bound'] <= TAU: return (True, r['bound'], r['k'])
    return (False, blk, 0)
def check(fn, tau, workers=4):
    global FN, TAU
    FN = fn; TAU = tau
    ids = []; blks = []; starts = []; branch = {}; pos = 0; cur = -1
    with open(fn, 'rb') as f:
        for raw in f:
            if raw.startswith(b'NODE'): ids.append(int(raw.split()[1])); starts.append(pos); blks.append(None); cur = len(ids) - 1
            elif raw.startswith(b'blk ') and cur >= 0 and blks[cur] is None: blks[cur] = raw.split()[1].decode()
            elif raw.startswith(b'BRANCH'): t = raw.split(); branch[int(t[1])] = int(t[2])
            pos += len(raw)
    ends = starts[1:] + [pos]; by = {}
    for i, b in enumerate(blks):
        assert b is not None and tree_check.canon(b) == b, 'entry %d: blocks not numbered in order of first appearance' % ids[i]
        by.setdefault(b, []).append(i)
    root = blks[0]; stats = dict(inner=0, leaves=0, maxbound=Fr(0), depth=0, maxk=0, entries=len(ids)); seen = set(); stack = [(root, 0)]; leaves = []
    while stack:
        blk, depth = stack.pop()
        if blk in seen: continue
        seen.add(blk); es = by.get(blk)
        if es is None: return 'FAIL: a child is missing from the file (block string %s)' % blk, stats
        dirs = [branch[ids[i]] for i in es if ids[i] in branch]
        if dirs:
            stats['inner'] += 1; stats['depth'] = max(stats['depth'], depth + 1)
            for c in tree_check.children(blk, dirs[0]): stack.append((c, depth + 1))
        else: leaves.append((blk, [(starts[i], ends[i]) for i in es]))
    with multiprocessing.Pool(workers) as pool:
        for ok, b, k in pool.imap_unordered(check_leaf, leaves, chunksize=16):
            if not ok: return 'FAIL: leaf without a valid certificate with bound <= tau (block string %s)' % b, stats
            stats['leaves'] += 1; stats['maxbound'] = max(stats['maxbound'], b); stats['maxk'] = max(stats['maxk'], k)
    return 'OK', stats
if __name__ == '__main__':
    tau = Fr(sys.argv[2]); w = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    verdict, st = check(sys.argv[1], tau, w)
    print('%s: %s; tau = %s; entries in the file %d; inner nodes %d, leaves %d (each with an exactly checked certificate), depth %d, largest number of blocks at a leaf %d, largest leaf bound %s = %.6f' % (
        sys.argv[1], verdict, tau, st['entries'], st['inner'], st['leaves'], st['depth'], st['maxk'], st['maxbound'], float(st['maxbound'])))
    sys.exit(0 if verdict == 'OK' else 1)
