#!/usr/bin/env python3
# check_class_trees.py NODES.txt TAU FILE:LINE [FILE:LINE ...] : for each certificate file, (1) the root (first NODE entry) must be the node of
# line LINE (counted from 0) of NODES.txt, blocks renumbered in order of first appearance; (2) tree_check_stream.check must return OK at TAU.
import sys, os, time, hashlib
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE)
import tree_check_stream
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def canon(asg):
    ren = {}; return ''.join('.' if x < 0 else DIG[ren.setdefault(x, len(ren))] for x in asg)
lines = [list(map(int, l.split()[1:])) for l in open(sys.argv[1]) if l.startswith('6 ')]; tau = Fr(sys.argv[2]); allok = True
for arg in sys.argv[3:]:
    fn, k = arg.rsplit(':', 1); k = int(k); t0 = time.time()
    root = None
    with open(fn) as f:
        for l in f:
            if l.startswith('blk '): root = l.split()[1]; break
    rootok = root == canon(lines[k])
    verdict, st = tree_check_stream.check(fn, tau, int(os.environ.get('WORKERS', '2')))
    h = hashlib.sha256()
    with open(fn, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 24), b''): h.update(chunk)
    ok = rootok and verdict == 'OK'; allok &= ok
    print('%s line %d: root is the node line: %s; check: %s; inner %d, leaves %d, depth %d, blocks at a leaf <= %d, largest leaf bound %s = %.6f; %d bytes, sha256 %s; %.0f s' % (
        os.path.basename(fn), k, rootok, verdict, st['inner'], st['leaves'], st['depth'], st['maxk'], st['maxbound'], float(st['maxbound']), os.path.getsize(fn), h.hexdigest(), time.time() - t0), flush=True)
print('ALL OK' if allok else 'SOME FAILED'); sys.exit(0 if allok else 1)
