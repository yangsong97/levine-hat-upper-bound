#!/usr/bin/env python3
# l6b_close.py : the 14 pair classes of Theorem PP (pair_classes.nodes.txt) re-closed at theta = 4725 - 103/744 = 3515297/744 = 4724.861559
# (rung L6-b: K_6 <= 4725 - (103/186)(29/16) needs the Qbar-Qbar trees at tau_b + (103/186)(25/16)).
# Generator: pbb (floating point, decides nothing).  Checker: tree_check_fast (exact integers, generates the children itself).
# Usage: python3 l6b_close.py OUTDIR [workers] [node indices...]
import subprocess, os, re, sys, hashlib, time
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
D6 = '/home/factory-user/work/hats/d6/'; NODES = D6 + 'ex/ctpub/nodes/pair_classes.nodes.txt'
OUT = sys.argv[1] + '/'; os.makedirs(OUT, exist_ok=True); W = int(sys.argv[2]) if len(sys.argv) > 2 else 2
TAU_GEN = '4724.8615'; TAU_EXACT = '3515297/744'
assert F(TAU_EXACT) == 4725 - F(103, 744) and float(TAU_GEN) < F(TAU_EXACT)
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def canon(line):
    m = {}; out = []
    for x in line.split()[1:]:
        if x == '-1': out.append('.')
        else:
            if x not in m: m[x] = DIG[len(m)]
            out.append(m[x])
    return ''.join(out)
def sha_size(fn):
    h = hashlib.sha256(); n = 0
    with open(fn, 'rb') as f:
        while True:
            b = f.read(1 << 22)
            if not b: break
            h.update(b); n += len(b)
    return h.hexdigest(), n
def close(i, line):
    name = 'pair%02d' % i; nf = OUT + name + '.node'; tf = OUT + name + '.tree'; open(nf, 'w').write(line); t0 = time.time()
    if os.path.exists(tf): os.remove(tf)
    subprocess.run([D6 + 'pbb', 'raw', '128', TAU_GEN, 'rec', '1', '40'], stdin=open(nf), capture_output=True, text=True, env=dict(os.environ, PBBDUMP=tf, PBBSRC=name, OMP_NUM_THREADS='1'))
    t1 = time.time()
    c = subprocess.run([D6 + 'tree_check_fast', tf, TAU_EXACT, canon(line)], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='1')).stdout.strip()
    m = re.search(r'inner nodes (\d+), leaves (\d+).*largest leaf bound (\d+)(?:/(\d+))?', c)
    sha, size = sha_size(tf)
    if ': OK;' not in c or not m: row = '%s | FAIL: %s' % (name, c[-300:])
    else:
        b = F(int(m.group(3)), int(m.group(4) or 1))
        row = '%s | tau %s | OK | inner %s leaves %s | largest leaf bound %s = %.6f | %d bytes sha256 %s | gen %.0f s check %.0f s' % (name, TAU_EXACT, m.group(1), m.group(2), b, float(b), size, sha, t1 - t0, time.time() - t1)
    if size > 30e6: os.remove(tf)        # large streams are not kept; the generator is deterministic
    open(OUT + name + '.result', 'w').write(row + '\n'); print(row, flush=True); return row
lines = [l for l in open(NODES) if l.strip()]; assert len(lines) == 14
todo = [int(x) for x in sys.argv[3:]] or [4, 3, 0, 12, 1, 9, 5, 2, 6, 7, 8, 10, 11, 13]
with ThreadPoolExecutor(W) as ex: rows = list(ex.map(lambda i: close(i, lines[i]), todo))
print('DONE %d nodes, %d OK' % (len(rows), sum('| OK |' in r for r in rows)))
