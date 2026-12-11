import sys, collections
from fractions import Fraction as Fr
M = Fr(2351283, 496)
rows = []
for l in open('pairs.txt'):
    a = l.split(); eR = int(a[0]); W = int(a[1]); cnt = int(a[2]); mask = int(a[3]); ex = a[4]
    H = Fr(144480, 31) + Fr(840, 31) * Fr(eR, 2**14); om = Fr(W, 2**18); K = H - Fr(141, 62) * om
    rows.append((K, om, H, eR, W, cnt, mask, ex))
rows.sort(reverse=True)
print('distinct (H_5, omega_5) pairs:', len(rows), ' max K_5 =', rows[0][0], float(rows[0][0]), 'omega', rows[0][1], ' equals M:', rows[0][0] == M)
print('global min omega_5 over all top-blind pair-free:', min(r[1] for r in rows), ' max:', max(r[1] for r in rows))
# step function: min omega among K_5 > t
print('--- records of the running minimum of omega_5 (sorted by K_5 descending): K_5, omega_5, 13440H_5, example P, merge mask')
cur = None
steps = []
for r in rows:
    if cur is None or r[1] < cur:
        cur = r[1]; steps.append(r)
        if r[0] > 4700: print('  K_5 = %s = %.6f  omega_5 = %s = %.6f  13440H_5 = %.4f  P = %s  mask = %d' % (r[0], float(r[0]), r[1], float(r[1]), float(r[2]), r[7], r[6]))
def wmin(t, strict=True):
    c = [r[1] for r in rows if (r[0] > t if strict else r[0] >= t)]
    return min(c) if c else None
for t in [Fr(4740), Fr(1173333, 248), Fr(4730), Fr(1172211, 248), Fr(4725), Fr(18899, 4), Fr(3514679, 744), Fr(4724), Fr(18895, 4), Fr(4723), Fr(4722), Fr(4720), Fr(4715), Fr(4710), Fr(4700)]:
    print('t = %s = %.6f : min omega_5 over top-blind pair-free with K_5 > t : %s' % (t, float(t), wmin(t)))
# self-consistent threshold: smallest t with t >= 4725 - (103/186) * wmin(t)
c = Fr(103, 186)
cands = sorted(set([Fr(4725) - c * r[1] for r in rows]))
for t in cands:
    w = wmin(t)
    if w is not None and t >= Fr(4725) - c * w:
        print('smallest t of the form 4725 - (103/186) w with t >= 4725 - (103/186) * min{omega_5 : top-blind, K_5 > t}: t = %s = %.6f, min omega = %s, t/13440 = %.7f' % (t, float(t), w, float(t / 13440))); break
# all pairs with omega < 2 and K > 4720
print('--- pairs with omega_5 < 2 and K_5 > 4720:')
for r in rows:
    if r[1] < 2 and r[0] > 4720: print('  K_5 = %.6f (%s)  omega_5 = %s  13440H_5 = %.4f  Ns = %d  count %d' % (float(r[0]), r[0], r[1], float(r[2]), 57344 + r[3] // 2, r[5]))
# per-level min/max omega for comparison with the family-A table
lev = collections.defaultdict(list)
for r in rows: lev[57344 + Fr(r[3], 2)].append(r[1])
print('--- per level Ns >= 79616: omega_5 min..max, number of distinct omega values')
for ns in sorted(lev, reverse=True):
    if ns >= 79000: print('  %s  %.4f  %s..%s  (%d)' % (ns, float(Fr(144480, 31) + Fr(840, 31) * Fr(2 * (ns - 57344), 2**14)), min(lev[ns]), max(lev[ns]), len(lev[ns])))
