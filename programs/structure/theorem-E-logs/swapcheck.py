def par(x): return bin(x).count('1') & 1
Q4 = '010123020404030515150525454535'
def perm4(phi, ex):
    inv = [0] * 16
    for x in range(16): inv[phi[x]] = x
    pm = [0] * 30
    for a in range(1, 16):
        for b in (0, 1):
            f = [par(a & inv[y]) ^ b ^ ex for y in range(16)]; a2 = sum((f[1 << k] ^ f[0]) << k for k in range(4)); pm[2 * (a - 1) + b] = 2 * (a2 - 1) + f[0]
    return pm
aff = [perm4([x ^ t for x in range(16)], 0) for t in (1, 2, 4, 8)]
for i in range(4):
    for j in range(4):
        if i != j: aff.append(perm4([x ^ (((x >> j) & 1) << i) for x in range(16)], 0))
exch = perm4(list(range(16)), 1)
def nrm(t):
    ren = {}; return tuple(ren.setdefault(x, len(ren)) for x in t)
def orbit(s0, gens):
    seen = {s0}; q = [s0]; i = 0
    while i < len(q):
        s = q[i]; i += 1
        for pm in gens:
            t = [0] * 30
            for k in range(30): t[pm[k]] = s[k]
            t = nrm(t)
            if t not in seen: seen.add(t); q.append(t)
    return seen
s0 = nrm(tuple(int(ch) for ch in Q4))
t = [0] * 30
for k in range(30): t[exch[k]] = s0[k]
s1 = nrm(t)
A = orbit(s0, aff); B = orbit(s0, aff + [exch])
print('orbit of Q4* under the affine maps: %d; under the full level-4 group (with the exchange): %d; exchanged Q4* in the affine orbit: %s; in the full orbit: %s' % (len(A), len(B), s1 in A, s1 in B))
