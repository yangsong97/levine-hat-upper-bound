# swapD.py CLASSES QUERY_OUT : for every class representative of a D x D class file (orbitsD output), the case obtained by exchanging the
# two members: a map of G_6 takes the second hyperplane T_g to T_32 and the second pattern (plane, top) to the reference pattern; the
# first pattern then lies on a hyperplane T_w, moved to w < 32 by x -> x + (c0.x) 32.  Writes "w node" lines for the look-up by orbitsD.
import sys, itertools
def par(x): return bin(x).count('1') & 1
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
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
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
# tops as in dpat6.cpp
tops = []
for x in range(2, 6):
    for y in range(2, 6):
        if y == x or (y >> 1) == (x >> 1): continue
        t = [2] * 6; t[0] = 0; t[x] = 0; t[1] = 1; t[y] = 1; tops.append(t)
assert len(tops) == 8
def pattern(g, p, u, v, ti, n):       # blocks of the pattern (plane p + <u,v> of F_2^n/<g>, top ti) as label sets
    X = [set(), set(), set()]
    for a in range(1, 1 << n):
        if par(a & g): continue
        ty = par(a & u) + 2 * par(a & v)
        if not ty: continue
        for b in (0, 1): X[tops[ti][2 * (ty - 1) + (par(a & p) ^ b)]].add(2 * (a - 1) + b)
    return X
REF = pattern(32, 0, 1, 2, 0, 6); REFSET = frozenset(frozenset(x) for x in REF)
assert all(len(x) == 16 for x in REF)
def rank_insert(basis, v):            # basis: list of (vector, pivot bit); returns True if v is independent (and inserts)
    for b, piv in basis:
        if v >> piv & 1: v ^= b
    if v == 0: return False
    basis.append((v, v.bit_length() - 1))
    # keep reduced: not needed for the independence test done in this order
    return True
def solve_lin(src, dst):              # linear map with src[i] -> dst[i], src a basis of F_2^6; returns images of the 64 points
    img = {0: 0}
    for s, d in zip(src, dst):
        for x, y in list(img.items()): img[x ^ s] = y ^ d
    assert len(img) == 64 and sorted(img.values()) == list(range(64))
    return [img[x] for x in range(64)]
plane_maps = []
for A in itertools.product(range(4), repeat=2):
    if A[0] == 0 or A[1] == 0 or A[0] == A[1]: continue
    for t in range(4):
        for ex in (0, 1):
            plane_maps.append(([(x & 60) | ((A[0] if x & 1 else 0) ^ (A[1] if x & 2 else 0) ^ t) for x in range(64)], ex))
assert len(plane_maps) == 48
out = open(sys.argv[2], 'w'); nmaps = []
for line in open(sys.argv[1]):
    t = line.split(); kv = dict(x.split('=') for x in t[1:-1]); node = t[-1]; g = int(kv['g']); l2 = int(kv['l2'])
    p, u, v, ti = (int(x) for x in kv['sys'].split(','))
    X2 = pattern(g, p, u, v, ti, 6)
    for x in X2:                       # the node places the second pattern (without l2) as listed
        assert len({node[k] for k in x if k != l2}) == 1 and all(node[k] != '.' for k in x if k != l2)
    basis = []; src = []
    for w in (u, v, g) + tuple(1 << k for k in range(6)):
        if rank_insert(basis, w): src.append(w)
    assert len(src) == 6 and src[:3] == [u, v, g]
    A = solve_lin(src, [1, 2, 32, 4, 8, 16]); phi0 = [A[x ^ p] for x in range(64)]
    found = None; cnt = 0
    for psi, ex in plane_maps:
        phi = [psi[phi0[x]] for x in range(64)]; pm = perm_of(phi, ex)
        if frozenset(frozenset(pm[k] for k in x) for x in X2) == REFSET:
            cnt += 1
            if found is None: found = (phi, pm)
    assert found is not None
    nmaps.append(cnt)
    phi, pm = found
    img = ['.'] * 126
    for k, ch in enumerate(node):
        if ch != '.': img[pm[k]] = ch
    w = phi[32] ^ phi[0]; assert w != 32 and w != 0
    if w >= 32:
        c0 = (w & 31) & -(w & 31); pm2 = perm_of([x ^ (32 if par(c0 & x) else 0) for x in range(64)]); img2 = ['.'] * 126
        for k, ch in enumerate(img):
            if ch != '.': img2[pm2[k]] = ch
        img = img2; w ^= 32
    out.write('%d %s\n' % (w, norm(''.join(img))))
out.close()
print('class representatives:', len(nmaps), '; plane maps taking the second pattern to the reference pattern (per representative):', sorted(set(nmaps)))
