# orbitsD.py LIST CLASSES_OUT [Q] : classes of the cases of a dpat6 list whose first pattern is of kind T or D (reference plane {0,1,2,3},
# reference top) under maps of G_6 that fix T_32 and the reference (plane, top).  Structure agent; own code.
# Maps: (1) x -> x + (c.x + s) 32;  (2) maps of the bits 0..4 fixing the points 0,1,2,3: shears x -> x + (lam.x) w, lam in {4,8,16},
# w in {1,2,4,8,16} \ {lam};  (3) the symmetries of the top: affine maps of the bits 0,1 (with or without the exchange b -> b+1) that
# map the set of the three blocks of the reference pattern to itself (found by exhaustion over the 48 candidates).
# After a map, a second hyperplane T_w with w >= 32 is moved to T_(w-32) by x -> x + (c.x) 32 with c.w = 1 (fixes T_32 labelwise).
# Every image of a listed node must be a listed node (counted; must be 0 outside).  Union-find gives the classes.
import sys, collections, itertools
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
def lin(phi): return [phi[1 << k] ^ phi[0] for k in range(6)]
def apply_lin(L, w):
    r = 0
    for k in range(6):
        if w >> k & 1: r ^= L[k]
    return r
gens = []
for c, s in [(0, 1)] + [(1 << k, 0) for k in range(5)]: gens.append(('Phi c=%d s=%d' % (c, s), [x ^ (32 if par(c & x) ^ s else 0) for x in range(64)], 0))
for lam in (4, 8, 16):
    for w in (1, 2, 4, 8, 16):
        if w != lam: gens.append(('shear lam=%d w=%d' % (lam, w), [x ^ (w if par(lam & x) else 0) for x in range(64)], 0))
# reference pattern: classes c = 2*(type-1)+gamma, type = bit0 + 2 bit1, gamma = b; top pairs {0,2},{1,4},{3,5}
PAIR = {0: 0, 2: 0, 1: 1, 4: 1, 3: 2, 5: 2}
X = [set() for _ in range(3)]
for a in range(1, 32):
    ty = (a & 1) + 2 * ((a >> 1) & 1)
    if ty:
        for b in (0, 1): X[PAIR[2 * (ty - 1) + b]].add(2 * (a - 1) + b)
target = frozenset(frozenset(x) for x in X); nsym = 0
for A in itertools.product(range(4), repeat=2):
    if A[0] == 0 or A[1] == 0 or A[0] == A[1]: continue
    for t in range(4):
        def f2(y): return (A[0] if y & 1 else 0) ^ (A[1] if y & 2 else 0) ^ t
        phi = [(x & 60) | f2(x & 3) for x in range(64)]
        for ex in (0, 1):
            pm = perm_of(phi, ex)
            if frozenset(frozenset(pm[i] for i in x) for x in X) == target: gens.append(('top symmetry A=%s t=%d exch=%d' % (A, t, ex), phi, ex)); nsym += 1
print('symmetries of the reference top among the 48 maps of the plane:', nsym, '; maps in all:', len(gens))
if len(sys.argv) > 3 and sys.argv[3] == 'Q':
    # first pattern of kind Q: the maps of orbits6.py (stabiliser of (T_32, pi_0) of the pattern Q-bar)
    src6 = open('orbits6.py').read().split("G = [(name, perm_of(phi, ex), lin(phi)) for name, phi, ex in gens]")[0]
    ns6 = {}
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        sv = sys.argv; sys.argv = ['orbits6.py', '/dev/null', '/dev/null']; exec(src6, ns6); sys.argv = sv
    gens = ns6['gens']; print('first pattern of kind Q: maps of orbits6.py:', len(gens))
G = [(name, perm_of(phi, ex), lin(phi)) for name, phi, ex in gens]
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
nodes = []; info = []
for l in open(sys.argv[1]):
    t = l.split(); nodes.append(norm(t[6])); info.append(t[:6])
index = {}; dup = 0
for i, s in enumerate(nodes):
    key = (int(info[i][0]), s)
    if key in index: dup += 1
    else: index[key] = i
print('cases:', len(nodes), '; cases with the same (g, node) as an earlier case:', dup)
parent = list(range(len(nodes)))
def find(i):
    while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
    return i
fix = {}
def fixmap(c0):
    if c0 not in fix: fix[c0] = perm_of([x ^ (32 if par(c0 & x) else 0) for x in range(64)])
    return fix[c0]
for i, s in enumerate(nodes):          # duplicates join their first occurrence
    j = index[(int(info[i][0]), s)]
    if j != i: parent[find(i)] = find(j)
miss = 0
for (g, s), i in index.items():
    for name, pm, L in G:
        img = ['.'] * 126
        for k, ch in enumerate(s):
            if ch != '.': img[pm[k]] = ch
        w = apply_lin(L, g); assert apply_lin(L, 32) == 32
        if w >= 32:
            c0 = (w & 31) & -(w & 31); pm2 = fixmap(c0); img2 = ['.'] * 126
            for k, ch in enumerate(img):
                if ch != '.': img2[pm2[k]] = ch
            img = img2; w ^= 32
        j = index.get((w, norm(''.join(img))))
        if j is None: miss += 1; continue
        a, b = find(i), find(j)
        if a != b: parent[a] = b
print('distinct (g, node):', len(index), '; images that are not in the list (must be 0):', miss)
cls = collections.defaultdict(list)
for i in range(len(nodes)): cls[find(i)].append(i)
print('classes:', len(cls))
rows = []
for r, mem in cls.items():
    ns = collections.Counter(info[i][3] for i in mem); gs = sorted({int(info[i][0]) for i in mem})
    i0 = min(mem); s = nodes[i0]; placed = sum(1 for k in range(0, 126, 2) if s[k] != '.' or s[k + 1] != '.'); nb = len(set(s) - {'.'}); nl = sum(1 for ch in s if ch != '.')
    rows.append((-len(mem), dict(ns), gs, placed, nl, nb, info[i0], s))
rows.sort(key=lambda r: (r[0], r[7]))
hist = collections.Counter()
with open(sys.argv[2], 'w') as f:
    for n, (m, ns, gs, placed, nl, nb, inf, s) in enumerate(rows):
        hist[(nl, nb)] += 1
        f.write('%d cases=%d g=%s l1=%s l2=%s sigma=%s sys=%s placed_labels=%d blocks=%d %s\n' % (n, -m, inf[0], inf[1], inf[2], inf[4], inf[5], nl, nb, s))
print('classes by (placed labels, blocks):', sorted(hist.items()))
print('class sizes:', sorted(collections.Counter(-r[0] for r in rows).items()))
