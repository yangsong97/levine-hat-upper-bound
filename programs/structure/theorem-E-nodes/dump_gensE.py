# dump_gensE.py OUT : generator maps (label permutations of level 6, linear parts, the five maps x -> x + (c0.x) 32) of a group of symmetries
# of G_6 that fix T_32 and the reference pattern of kind E (60 labels in six blocks as Q4* says), for orbitsD.cpp.
import sys, itertools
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
Q4 = '010123020404030515150525454535'
blocks = {}
for a in range(1, 32):
    a4 = a & 15
    if a4:
        for b in (0, 1): blocks.setdefault(Q4[2 * (a4 - 1) + b], set()).add(2 * (a - 1) + b)
target = frozenset(frozenset(s) for s in blocks.values()); assert len(target) == 6 and sum(len(s) for s in target) == 60
def fixes(pm): return frozenset(frozenset(pm[i] for i in s) for s in target) == target
gens = []
for c, s in [(0, 1)] + [(1 << k, 0) for k in range(5)]: gens.append(('Phi c=%d s=%d' % (c, s), [x ^ (32 if par(c & x) ^ s else 0) for x in range(64)], 0))
for w in (1, 2, 4, 8): gens.append(('shear along the blind hyperplane, w=%d' % w, [x ^ (w if x >> 4 & 1 else 0) for x in range(64)], 0))
# stabiliser of Q4* in the level-4 group: all affine maps of the bits 0..3, with or without the exchange
def perm4(phi, ex):
    inv = [0] * 16
    for x in range(16): inv[phi[x]] = x
    pm = [None] * 30
    for a in range(1, 16):
        for b in (0, 1):
            f = [par(a & inv[y]) ^ b ^ ex for y in range(16)]
            b2 = f[0]; a2 = sum((f[1 << k] ^ b2) << k for k in range(4)); pm[2 * (a - 1) + b] = 2 * (a2 - 1) + b2
    return pm
t4 = frozenset(frozenset(i for i in range(30) if Q4[i] == ch) for ch in set(Q4))
nst = 0; ngl = 0
for cols in itertools.product(range(1, 16), repeat=4):
    # linear map with columns cols; invertible iff the 16 images are distinct
    img = [0] * 16
    for x in range(16):
        r = 0
        for k in range(4):
            if x >> k & 1: r ^= cols[k]
        img[x] = r
    if len(set(img)) != 16: continue
    ngl += 1
    for t in range(16):
        phi = [img[x] ^ t for x in range(16)]
        for ex in (0, 1):
            pm = perm4(phi, ex)
            if frozenset(frozenset(pm[i] for i in s) for s in t4) == t4:
                nst += 1
                gens.append(('stabiliser of Q4*: columns %s t=%d exch=%d' % (cols, t, ex), [(x & 48) | phi[x & 15] for x in range(64)], ex))
print('GL(4,2):', ngl, '; stabiliser of Q4* in the level-4 group (order 645120):', nst)
assert ngl == 20160 and nst == 4
with open(sys.argv[1], 'w') as f:
    f.write('%d\n' % len(gens))
    for name, phi, ex in gens:
        pm = perm_of(phi, ex); L = lin(phi); assert L[5] == 32 and fixes(pm), name
        f.write(' '.join(map(str, pm)) + ' ' + ' '.join(map(str, L)) + '\n')
    for k in range(5):
        c0 = 1 << k; pm = perm_of([x ^ (32 if par(c0 & x) else 0) for x in range(64)]); assert fixes(pm)
        f.write(' '.join(map(str, pm)) + '\n')
print('generators written:', len(gens)); [print('  ', g[0]) for g in gens]
