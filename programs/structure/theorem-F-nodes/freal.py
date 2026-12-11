# freal.py [EXTRA_PARTITIONS] : test of Theorem F on explicit level-6 partitions (not on patterns).
# Partitions P with P|T_32 = F_a (reference position):
#   (L) the lift of F_a along the direction 32 (label (a,b), a & 31 != 0, in the block of (a & 31, b)), the labels (32,0), (32,1) in two new blocks / in old blocks;
#   (W) twisted lifts: the labels with a >= 32 in the block of gamma(a & 31, b), gamma an element of the stabiliser of F_a that permutes the blocks of F_a;
#   (X) the 126-character partitions of the file EXTRA_PARTITIONS (lines of 126 characters), if they restrict to F_1 or F_2 on T_32.
# For every hyperplane T_w, w != 32, the kind of P|T_w is determined by the test programs (kind_test: TOP, QBAR, D; etest: E; ftest: F1, F2), independently of the lists.
# If it has a kind, Theorem F says: after the map of Step 1 (w -> g < 32), P is a completion of the node of a listed case with this g of the list of the mode.
# This is checked (for the kinds F1, F2 by exact membership of (g, P restricted to T_32 and T_g)).
import sys, subprocess, collections
def par(x): return bin(x).count('1') & 1
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
FS = {a: open('F%d.txt' % a).read().strip() for a in (1, 2)}
def L(a, b): return 2 * (a - 1) + b
tests = []          # (name, a, list of 126 block ids)
for a in (1, 2):
    F = [DIG.index(ch) for ch in FS[a]]
    base = [None] * 126
    for x in range(1, 64):
        for b in (0, 1):
            if x & 31: base[L(x, b)] = F[L(x & 31, b)]
    for nm, p0, p1 in (('own blocks', 8, 9), ('(32,0) new, (32,1) in block 0', 8, 0), ('blocks 2 and 3', 2, 3), ('blocks 0 and 1', 0, 1)):
        c = list(base); c[L(32, 0)] = p0; c[L(32, 1)] = p1; tests.append(('L: lift of F%d, sub-labels (32,.): %s' % (a, nm), a, c))
    nW = 0
    for l in open('stab_F%d.txt' % a):
        t = [int(x) for x in l.split()]; cols, tt, e = t[:5], t[5], t[6]
        def gam(x, b):
            v = 0
            for j in range(5):
                if x >> j & 1: v ^= cols[j]
            return L(v, b ^ par(x & tt) ^ e)
        beta = {}
        for x in range(1, 32):
            for b in (0, 1): beta[F[L(x, b)]] = F[gam(x, b)]
        if all(k == v for k, v in beta.items()): continue
        c = list(base)
        for x in range(33, 64):
            for b in (0, 1): c[L(x, b)] = F[gam(x & 31, b)]
        c[L(32, 0)] = 8; c[L(32, 1)] = 9; nW += 1
        tests.append(('W: twisted lift of F%d by the stabiliser element %s' % (a, l.strip()), a, c))
    print('F%d: stabiliser elements that permute the blocks non-trivially: %d' % (a, nW))
if len(sys.argv) > 1:
    for l in open(sys.argv[1]):
        s = l.strip()
        if len(s) != 126 or any(ch not in DIG for ch in s): continue
        for a in (1, 2):
            if norm(s[:62]) == norm(FS[a]): tests.append(('X: ' + sys.argv[1], a, [DIG.index(ch) for ch in norm(s)]))
def embed(g):
    k = (g & -g).bit_length() - 1; pos = [i for i in range(6) if i != k]; m = {}
    for a5 in range(1, 32):
        x = sum(1 << pos[j] for j in range(5) if a5 >> j & 1)
        if par(x & g): x |= 1 << k
        m[a5] = x
    return m
EMB = {g: embed(g) for g in range(1, 32)}
rows = []           # (test index, w, g, folded partition, restriction string)
for ti, (nm, a, c) in enumerate(tests):
    assert None not in c and norm(''.join(DIG[x] for x in c[:62])) == norm(FS[a])
    for w in range(1, 64):
        if w == 32: continue
        cc = c; g = w
        if w >= 32:
            c0 = (w & 31) & -(w & 31); cc = [None] * 126
            for x in range(1, 64):
                for b in (0, 1): cc[L(x ^ (c0 if x >= 32 else 0), b)] = c[L(x, b)]
            g = w ^ 32
        m = EMB[g]; s = norm(''.join(DIG[cc[L(m[a5], b)]] for a5 in range(1, 32) for b in (0, 1)))
        rows.append((ti, w, g, cc, s))
uniq = sorted({r[4] for r in rows})
open('freal_restr.txt', 'w').write('\n'.join(uniq) + '\n')
subprocess.run(['/home/factory-user/work/famA/kind/kind_test', 'freal_restr.txt', 'freal.kind'], stdout=subprocess.DEVNULL)
subprocess.run(['/home/factory-user/work/famA/thmE/etest', 'freal_restr.txt', 'freal.etest'], check=True, stdout=subprocess.DEVNULL)
subprocess.run(['./ftest', 'freal_restr.txt', 'freal.ftest'], check=True, stdout=subprocess.DEVNULL)
kd = {}
for s, l1, l2, l3 in zip(uniq, open('freal.kind'), open('freal.etest'), open('freal.ftest')):
    k1, k2, k3 = l1.split()[0], l2.split()[0], l3.split()[0]
    ks = [k for k in (k1,) if k != 'NONE'] + (['E'] if k2 == 'E' else []) + ([k3] if k3 != 'NONE' else [])
    kd[s] = ks
print('partitions: %d; restrictions: %d (distinct strings %d)' % (len(tests), len(rows), len(uniq)))
LIST = {}
def load(a, mode):
    if (a, mode) not in LIST:
        d = collections.defaultdict(list)
        for l in open('dpat_F%d%s.txt' % (a, mode)):
            t = l.split(); d[int(t[0])].append((norm(t[6]), int(t[2])))
        LIST[(a, mode)] = d
    return LIST[(a, mode)]
MODE = {'TOP': 'T', 'QBAR': 'Q', 'D': 'D', 'E': 'E', 'F1': 'F1', 'F2': 'F2'}
stat = collections.Counter(); fail = 0; multi = 0
for ti, w, g, cc, s in rows:
    a = tests[ti][1]; ks = kd[s]
    if not ks: stat[(tests[ti][0][0], 'F%d' % a, 'no kind')] += 1; continue
    if len(ks) > 1: multi += 1
    for k in ks:
        cases = load(a, MODE[k])[g]; ok = False
        for node, l2 in cases:
            pl = [i for i in range(126) if node[i] != '.']
            if norm(''.join(DIG[cc[i]] for i in pl)) == node.replace('.', ''):
                if k in ('F1', 'F2'):
                    onTg = [i for i in range(126) if not par((i // 2 + 1) & g)]; assert all(node[i] != '.' for i in onTg) and len(pl) == 94
                ok = True; break
        stat[(tests[ti][0][0], 'F%d' % a, k, 'case found' if ok else 'NOT IN THE LIST')] += 1
        if not ok: fail += 1; print('FAIL', tests[ti][0], 'w =', w, 'kind', k)
for k in sorted(stat): print('  ', k, stat[k])
print('restrictions with more than one kind:', multi)
print('FREAL OK' if fail == 0 else 'FREAL FAILED: %d' % fail)
