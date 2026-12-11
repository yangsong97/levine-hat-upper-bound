# verify_examples.py : for every distinct value pair of pairs.txt, build the level-5 partition of its example (P, merge) in the normal form of
# family A (plane p = 0, u = e_3, v = e_4; top blocks 0, 1, 2), evaluate H_5 and omega_5 from the definition with komega, compare with the formulas.
import subprocess, sys
from fractions import Fraction as Fr
rows = []
with open('examples_in.txt', 'w') as f:
    for l in open('pairs.txt'):
        a = l.split(); eR = int(a[0]); W = int(a[1]); mask = int(a[3]); P = [int(x) for x in a[4].split(',')]
        k = max(P) + 1; ids = {}; nxt = 0; new = 3
        for b in range(k):
            if mask >> b & 1: ids[b] = nxt; nxt += 1
            else: ids[b] = new; new += 1
        assert nxt in (0, 2, 3)
        c = [ids[b] for b in P]
        for a5 in range(8, 32):
            t = a5 >> 3
            lab0, lab1 = {1: (1, 0), 2: (2, 1), 3: (2, 0)}[t]
            c += [lab0, lab1]
        assert len(c) == 62
        f.write('0 ' + ' '.join(map(str, c)) + '\n'); rows.append((eR, W))
subprocess.run(['../komega', 'examples_in.txt', 'examples_vals.txt'], check=True)
bad = 0; n = 0; npf = 0
for (eR, W), v in zip(rows, open('examples_vals.txt')):
    _, S5, m, Wt, pf = (int(x) for x in v.split()); n += 1
    if not pf: npf += 1
    if Fr(S5, 2**m) != 24 + Fr(eR, 2**15) or Fr(Wt, 4 * 2**m) != Fr(W, 2**18): bad += 1
print('examples: %d (one per distinct value pair); not pair-free: %d; H_5 or omega_5 from the definition (komega) different from the formula: %d' % (n, npf, bad))
sys.exit(1 if bad or npf else 0)
