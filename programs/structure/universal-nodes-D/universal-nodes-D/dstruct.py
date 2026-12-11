# dstruct.py : structure of the D lists relative to the lists without free labels (TT for DT and DD, QT for QD):
# (i) is a free label ever placed by the other member? (ii) is every D case a case of the parent list with the free label(s) removed?
# (iii) does every parent case give a D case for every choice of free labels that the other member does not place?
import sys, collections
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def par(x): return bin(x).count('1') & 1
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
tops = []
for x in range(2, 6):
    for y in range(2, 6):
        if y == x or (y >> 1) == (x >> 1): continue
        t = [2] * 6; t[0] = 0; t[x] = 0; t[1] = 1; t[y] = 1; tops.append(t)
def pattern(g, p, u, v, ti):
    X = [set(), set(), set()]
    for a in range(1, 64):
        if par(a & g): continue
        ty = par(a & u) + 2 * par(a & v)
        if not ty: continue
        for b in (0, 1): X[tops[ti][2 * (ty - 1) + (par(a & p) ^ b)]].add(2 * (a - 1) + b)
    return X
REF = pattern(32, 0, 1, 2, 0)
YT = {1: (0, 1), 3: (2, 3), 4: (0, 2), 5: (1, 2), 6: (1, 3), 7: (0, 3)}
QF = [set() for _ in range(4)]
for a in range(1, 32):
    al = (a >> 2) & 7
    for b in (0, 1):
        if al in YT: QF[YT[al][b]].add(2 * (a - 1) + b)
def load(fn):
    d = {}
    for l in open(fn):
        t = l.split(); d.setdefault((int(t[0]), t[5], t[4]), {})[(int(t[1]), int(t[2]))] = t[6]
    return d
for mode, child, parent in (('DT', 'dpat_DT.txt', 'dpat_TT.txt'), ('QD', 'dpat_QD.txt', 'dpat_QT.txt'), ('DD', 'dpat_DD.txt', 'dpat_TT.txt')):
    C = load(child); Pn = load(parent)
    first = REF if mode[0] == 'D' else QF; firstAll = set().union(*first)
    placedFree = 0; noParent = 0; notRestored = 0; total = 0; expected = 0; missingChild = 0
    for key, ch in C.items():
        g, sys_, sig = key; p, u, v, ti = (int(x) for x in sys_.split(','))
        if key not in Pn: noParent += len(ch); total += len(ch); continue
        pnode = Pn[key][(-1, -1)]
        for (l1, l2), node in ch.items():
            total += 1
            if (l1 >= 0 and node[l1] != '.') or (l2 >= 0 and node[l2] != '.'): placedFree += 1
            ok = all(node[k] == pnode[k] for k in range(126) if k not in (l1, l2)) and all(pnode[k] != '.' for k in (l1, l2) if k >= 0)
            if not ok: notRestored += 1
    for key, pd in Pn.items():
        g, sys_, sig = key; p, u, v, ti = (int(x) for x in sys_.split(',')); second = set().union(*pattern(g, p, u, v, ti))
        f1 = sorted(firstAll - second) if mode[0] == 'D' else [-1]; f2 = sorted(second - firstAll) if mode[1] == 'D' else [-1]
        expected += len(f1) * len(f2); ch = C.get(key, {})
        for l1 in f1:
            for l2 in f2:
                if (l1, l2) not in ch: missingChild += 1
    print('%s: cases %d; with a free label placed by the other member: %d; without a parent case (same g, plane, top, sigma) in %s: %d; not equal to the parent node minus the free labels: %d' % (mode, total, placedFree, parent, noParent, notRestored))
    print('    parent cases %d; (parent case, free labels that the other member does not place): %d; of these missing in the D list: %d   => the D list is exactly this set: %s' % (len(Pn), expected, missingChild, 'YES' if expected == total and missingChild == 0 and noParent == 0 and notRestored == 0 and placedFree == 0 else 'NO'))
