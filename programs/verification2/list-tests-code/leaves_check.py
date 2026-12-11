
import sys, glob, os
from fractions import Fraction as Fr
from lib import evaluate_parallel, KAPPA5
DIG = "0123456789abcdefghijklmnopqrstuvwxyz"
d = sys.argv[1]; F = Fr(sys.argv[2])
files = sorted(glob.glob(os.path.join(d, "**", "*.above"), recursive=True))
leaves = []; 
for fn in files:
    for line in open(fn):
        t = line.split()
        if len(t) >= 7 and t[0] == "A": leaves.append((t[2], int(t[3]), int(t[4]), int(t[5]), int(t[6])))
uniq = sorted({l[0] for l in leaves})
vals = dict(zip(uniq, evaluate_parallel(5, [[DIG.index(c) for c in s] for s in uniq], restr=False)))
bad = 0; notabove = 0; npf = 0
for s, S5, m, oscW, oscM in leaves:
    v = vals[s]
    H = 3360 + Fr(1680, 31) * Fr(S5, 1 << m); om = Fr(oscW, 16 * (1 << oscM))
    if v.H != H or v.om != om or v.k != m: bad += 1
    if not (v.H - KAPPA5 * v.om > F): notabove += 1
for s in uniq:
    if any(s[2 * a] == s[2 * a + 1] for a in range(31)): npf += 1
Ks = [vals[s].H - KAPPA5 * vals[s].om for s in uniq]
M = max(Ks)
print(f"{len(files)} .above files, {len(leaves)} leaf lines, {len(uniq)} distinct partitions; engine values (S5, m, oscW, oscM) against my exact H_5, omega_5, blocks: {bad} mismatches; leaves with K_5 <= f: {notabove}; not pair-free: {npf}")
print(f"largest K_5 over all leaves (my evaluator): {M} = {float(M):.6f}; number of distinct leaves attaining it: {sum(1 for k in Ks if k == M)}; smallest: {min(Ks)} = {float(min(Ks)):.6f}; distinct values of K_5: {len(set(Ks))}")
