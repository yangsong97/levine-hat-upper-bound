#!/usr/bin/env python3
# w2_level6.py : the level-6 inputs of (W2_7) (reductions/level7-w2.md, Section 5), regenerated and checked exactly.
#   type B, classes (ii), (iii), (iv) of Proposition R3 (representatives = lines 2, 3, 4 of typeB_orbit_reps.txt): 13440 H_6 <= 47171/10 for every completion;
#   the 128 twisted nodes of Proposition R4 (twisted_nodes.txt): 13440 H_6 <= 4712 for every completion.
# Generator: pbb (free-direction trees, rules (F), (D); floating point, decides nothing).  Checker: tree_check_fast (exact integers; it generates the
# children itself and recomputes every certificate).  Build both first:
#   g++ -O2 -fopenmp -o pbb pbb.cpp ; g++ -O2 -std=c++17 -fopenmp -o tree_check_fast tree_check_fast.cpp
# Usage: python3 w2_level6.py [OUTDIR]     (about 3 minutes; writes 280 MB of tree files, a manifest with sha256 and the summary)
import subprocess, os, re, sys, hashlib
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; OUT = (sys.argv[1] if len(sys.argv) > 1 else HERE + 'out') + '/'; os.makedirs(OUT, exist_ok=True)
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def canon(line):
    m = {}; out = []
    for x in line.split()[1:]:
        if x == '-1': out.append('.')
        else:
            if x not in m: m[x] = DIG[len(m)]
            out.append(m[x])
    return ''.join(out)
def close(name, line, tau_gen, tau_exact):
    nf = OUT + name + '.node'; tf = OUT + name + '.tree'; open(nf, 'w').write(line)
    if os.path.exists(tf): os.remove(tf)
    subprocess.run([HERE + 'pbb', 'raw', '128', tau_gen, 'rec', '1', '40'], stdin=open(nf), capture_output=True, text=True, env=dict(os.environ, PBBDUMP=tf, PBBSRC=name))
    c = subprocess.run([HERE + 'tree_check_fast', tf, tau_exact, canon(line)], capture_output=True, text=True).stdout.strip()
    m = re.search(r'inner nodes (\d+), leaves (\d+).*largest leaf bound (\d+)(?:/(\d+))?', c)
    if ': OK;' not in c or not m: return None, '%s | FAIL: %s' % (name, c[-300:])
    b = F(int(m.group(3)), int(m.group(4) or 1))
    return (int(m.group(1)), int(m.group(2)), b), '%s | tau %s | inner %s leaves %s | largest leaf bound %s = %.6f | %d bytes sha256 %s' % (name, tau_exact, m.group(1), m.group(2), b, float(b), os.path.getsize(tf), hashlib.sha256(open(tf, 'rb').read()).hexdigest())
rows = []; allok = True
B = [l for l in open(HERE + 'typeB_orbit_reps.txt') if l.strip()]
for i, cl in [(1, '(ii)'), (2, '(iii)'), (3, '(iv)')]:
    st, row = close('typeB_rep%d' % i, B[i], '4717.0999999', '47171/10'); rows.append(row); allok &= st is not None
    print('type B class %s: %s' % (cl, row.split(' | ', 1)[1]), flush=True)
T = [l for l in open(HERE + 'twisted_nodes.txt') if l.strip()]; idx = [l.strip() for l in open(HERE + 'twisted_nodes.idx')]
ti = tl = 0; worst = F(0); ok = 0; kinds = {}
for i, l in enumerate(T):
    st, row = close('twisted_%03d' % i, l, '4711.9999999', '4712'); rows.append(row + ' | ' + idx[i])
    if st: ok += 1; ti += st[0]; tl += st[1]; worst = max(worst, st[2]); k = (idx[i].split()[-1], st[0], st[1]); kinds[k] = kinds.get(k, 0) + 1
    else: allok = False
open(OUT + 'manifest.txt', 'w').write('\n'.join(rows) + '\n')
print('twisted nodes %d; closed and exactly checked at 4712: %d; inner nodes %d, leaves %d; largest leaf bound %s = %.6f' % (len(T), ok, ti, tl, worst, float(worst)))
for k, v in sorted(kinds.items()): print('  %d nodes: %s, inner nodes %d, leaves %d' % (v, *k))
print('ALL LEVEL-6 INPUTS OF (W2_7) CHECKED' if allok else 'FAILURE'); sys.exit(0 if allok else 1)
