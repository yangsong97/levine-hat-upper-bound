# dump_gensF.py FIRST STAB OUT : generator maps for orbitsD.cpp (label permutations of level 6, linear parts, the five maps x -> x + (c0.x) 32) of the group of
# all elements of G_6 that fix T_32 and take the fully placed level-5 partition FIRST on T_32 to itself: the maps x -> x + (c.x + s) 32 (they fix every label of T_32)
# and the elements of the stabiliser of FIRST in G_5 (file STAB of "gpat6 FIRST S": lines c0 c1 c2 c3 c4 t e, label map (a,b) -> (B a, b + a.t + e)), acting on x_0..x_4.
# Each stabiliser element is built twice: as a label map from the formula, and as a point map phi(x) = M x + v, M = inverse transpose of B, v = M t, with the
# label action l -> l o phi^-1 (+ e); the two must agree.  Every generator is checked to permute the blocks of FIRST.
import sys
first, stabf, out = sys.argv[1], sys.argv[2], sys.argv[3]
def par(x): return bin(x).count('1') & 1
def perm_of(phi, exch=0):
    inv = [0] * 64
    for x in range(64): inv[phi[x]] = x
    assert sorted(phi) == list(range(64))
    pm = [None] * 126
    for a in range(1, 64):
        for b in (0, 1):
            f = [par(a & inv[y]) ^ b ^ exch for y in range(64)]
            b2 = f[0]; a2 = sum((f[1 << k] ^ b2) << k for k in range(6))
            assert a2 and all(f[y] == par(a2 & y) ^ b2 for y in range(64)), 'not affine'
            pm[2 * (a - 1) + b] = 2 * (a2 - 1) + b2
    assert sorted(pm) == list(range(126))
    return pm
def lin(phi): return [phi[1 << k] ^ phi[0] for k in range(6)]
assert len(first) == 62 and '.' not in first
blocks = {}
for i, ch in enumerate(first): blocks.setdefault(ch, set()).add(i)
target = frozenset(frozenset(s) for s in blocks.values())
def fixes(pm): return frozenset(frozenset(pm[i] for i in s) for s in target) == target and all(pm[i] < 62 for i in range(62))
gens = []
for c, s in [(0, 1)] + [(1 << k, 0) for k in range(5)]: gens.append(('Phi c=%d s=%d' % (c, s), [x ^ (32 if par(c & x) ^ s else 0) for x in range(64)], 0))
nst = 0
for l in open(stabf):
    t = [int(x) for x in l.split()]
    if not t: continue
    cols, tt, e = t[:5], t[5], t[6]
    def B(a):
        r = 0
        for j in range(5):
            if a >> j & 1: r ^= cols[j]
        return r
    assert sorted(B(a) for a in range(32)) == list(range(32))
    # label map from the formula, on level 6: a = a' + 32 a5
    pmf = [None] * 126
    for a in range(1, 64):
        for b in (0, 1):
            a1 = a & 31; pmf[2 * (a - 1) + b] = 2 * ((B(a1) | (a & 32)) - 1) + (b ^ par(a1 & tt) ^ e)
    # point map: M with (B a).(M x) = a.x for all a, x
    Mcol = []
    for k in range(5):
        w = [w for w in range(32) if all(par(B(a) & w) == (a >> k & 1) for a in range(32))]; assert len(w) == 1; Mcol.append(w[0])
    def M(x):
        r = 0
        for k in range(5):
            if x >> k & 1: r ^= Mcol[k]
        return r
    v = M(tt); phi = [(M(x & 31) ^ v) | (x & 32) for x in range(64)]
    pm = perm_of(phi, e); assert pm == pmf, 'conventions'
    gens.append(('stabiliser element: columns %s t=%d exch=%d' % (cols, tt, e), phi, e)); nst += 1
print('stabiliser elements read:', nst)
with open(out, 'w') as f:
    f.write('%d\n' % len(gens))
    for name, phi, ex in gens:
        pm = perm_of(phi, ex); L = lin(phi); assert L[5] == 32 and fixes(pm), name
        f.write(' '.join(map(str, pm)) + ' ' + ' '.join(map(str, L)) + '\n')
    for k in range(5):
        c0 = 1 << k; pm = perm_of([x ^ (32 if par(c0 & x) else 0) for x in range(64)]); assert fixes(pm)
        f.write(' '.join(map(str, pm)) + '\n')
print('generators written:', len(gens), '(6 maps x -> x + (c.x + s) 32 and the stabiliser elements); every generator fixes T_32 and permutes the blocks of FIRST')
