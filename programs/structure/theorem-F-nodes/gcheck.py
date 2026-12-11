# gcheck.py FIRST MODE LIST [SECOND] : second, independent enumeration of the consistent cases of gpat6 (modes T, D, Q, E, X), written from the definitions
# with other data structures (Python sets, traces on point sets, numpy filters), all g = 1..31.  FIRST: the first pattern on T_32 (62 characters, '.' = free).
# Mode X (all images of the fully placed partition SECOND on T_g) uses another route than gpat6: not a run through G_5, but for every hyperplane W of the directions
# of SECOND all linear bijections of the common directions onto W, all sign rules and the exchange, compared with the first member on the 30 common labels as
# partitions; each match is extended in its 32 ways.  FIRST must be fully placed for mode X.
# Compares the set of (g, normalised node) with the lines of LIST.
import sys, itertools
import numpy as np
first, mode, listfile = sys.argv[1], sys.argv[2], sys.argv[3]
def par(x): return bin(x).count('1') & 1
PAR = np.array([[par(a & x) for x in range(64)] for a in range(64)], dtype=np.int16)
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
def L(a, b): return 2 * (a - 1) + b
Q4 = '010123020404030515150525454535'
assert len(first) == 62
ren = {}; A = []
for t, ch in enumerate(first):
    if ch == '.': continue
    if ch not in ren: ren[ch] = len(A); A.append(set())
    A[ren[ch]].add(t)
N1 = len(A)
E1 = np.full(126, -1, dtype=np.int16)
for j, x in enumerate(A):
    for t in x: E1[t] = j
got = set(); ncase = 0; TOPCACHE = {}
def finish(g, B, mix=None, l2=None, home2=None):
    """B: label sets of the blocks of the second pattern; all partial matchings to the blocks of the first member"""
    global ncase
    n2 = len(B); forced = {}; used = {}
    for i in range(n2):
        for j in range(N1):
            if A[j] & B[i]:
                if forced.get(i, j) != j or used.get(j, i) != i: return
                forced[i] = j; used[j] = i
    free_i = [i for i in range(n2) if i not in forced]; free_j = [j for j in range(N1) if j not in used]
    def rec(q, M):
        global ncase
        if q == len(free_i):
            if mix is not None:
                for c in (0, 1):
                    for j in range(N1):
                        if A[j] & mix[c] and M.get(c) != j and M.get(c + 2) != j: return
            if l2 is not None and E1[l2] >= 0 and M.get(home2) == E1[l2]: return
            node = ['.'] * 126; nx = N1
            for j in range(N1):
                for x in A[j]: node[x] = DIG[j]
            for i in range(n2):
                if i in M: ch = DIG[M[i]]
                else: ch = DIG[nx]; nx += 1
                for x in B[i]:
                    assert node[x] in ('.', ch); node[x] = ch
            got.add((g, norm(''.join(node)))); ncase += 1; return
        i = free_i[q]; rec(q + 1, M)
        for j in free_j:
            if j not in M.values(): M[i] = j; rec(q + 1, M); del M[i]
    rec(0, dict(forced))
def consistent_rows(code, ecols, nblk):
    ok = np.ones(code.shape[0], dtype=bool); vals = []
    for i in range(nblk):
        m = code == i; lo = np.where(m, ecols[None, :], 99).min(axis=1); hi = np.where(m, ecols[None, :], -1).max(axis=1)
        ok &= (lo == hi) | (hi < 0); vals.append(np.where(hi < 0, -100 - i, lo))
    for i in range(nblk):
        for k in range(i): ok &= vals[i] != vals[k]
    return ok
if mode == 'E':
    def perm4(phi, ex):
        inv = [0] * 16
        for x in range(16): inv[phi[x]] = x
        pm = [0] * 30
        for a in range(1, 16):
            for b in (0, 1):
                f = [par(a & inv[y]) ^ b ^ ex for y in range(16)]; a2 = sum((f[1 << k] ^ f[0]) << k for k in range(4)); pm[2 * (a - 1) + b] = 2 * (a2 - 1) + f[0]
        return pm
    gens4 = [perm4([x ^ t for x in range(16)], 0) for t in (1, 2, 4, 8)] + [perm4(list(range(16)), 1)]
    for i in range(4):
        for j in range(4):
            if i != j: gens4.append(perm4([x ^ (((x >> j) & 1) << i) for x in range(16)], 0))
    def nrm(t):
        ren = {}; return tuple(ren.setdefault(x, len(ren)) for x in t)
    s0 = nrm(tuple(int(ch) for ch in Q4)); seen = {s0}; queue = [s0]; qi = 0
    while qi < len(queue):
        s = queue[qi]; qi += 1
        for pm in gens4:
            t = [0] * 30
            for i in range(30): t[pm[i]] = s[i]
            t = nrm(t)
            if t not in seen: seen.add(t); queue.append(t)
    assert len(queue) == 161280
    ORB = np.array(queue, dtype=np.int16)
if mode == 'X':
    second = sys.argv[4]; assert len(second) == 62 and '.' not in second and '.' not in first
    ren2 = {}; SEC = np.array([ren2.setdefault(ch, len(ren2)) for ch in second], dtype=np.int16); N2 = len(ren2)
    nz = list(range(1, 32))
for g in range(1, 32):
    k = (g & -g).bit_length() - 1
    reps = [x for x in range(64) if not (x >> k & 1)]
    labsT = [(a, b) for a in range(1, 64) if not par(a & g) for b in (0, 1)]
    placed = [(a, b) for (a, b) in labsT if E1[L(a, b)] >= 0]; ecols = np.array([E1[L(a, b)] for a, b in placed], dtype=np.int16)
    if mode in ('T', 'D'):
        planes = set()
        for p in reps:
            for u in reps:
                if not u: continue
                for v in reps:
                    if not v or v == u: continue
                    planes.add(tuple(sorted(q if not (q >> k & 1) else q ^ g for q in (p, p ^ u, p ^ v, p ^ u ^ v))))
        assert len(planes) == 1240
        for pts in planes:
            cls = {}
            for a, b in labsT:
                tr = tuple(par(a & q) ^ b for q in pts)
                if sum(tr) == 2: cls.setdefault(tr, set()).add(L(a, b))
            assert len(cls) == 6 and all(len(x) == 8 for x in cls.values())
            trs = sorted(cls); comp = lambda t: tuple(1 - x for x in t)
            if tuple(trs) not in TOPCACHE:           # the tops depend on the six traces only
                tops = set()
                for perm in itertools.permutations(trs):
                    prs = [frozenset(perm[0:2]), frozenset(perm[2:4]), frozenset(perm[4:6])]
                    if any(comp(tuple(sorted(pr))[0]) == tuple(sorted(pr))[1] for pr in prs): continue
                    tops.add(frozenset(prs))
                assert len(tops) == 8
                TOPCACHE[tuple(trs)] = tops
            tops = TOPCACHE[tuple(trs)]
            for top in tops:
                B = [set().union(*(cls[t] for t in pr)) for pr in sorted(top, key=lambda pr: sorted(pr))]
                if mode == 'T': finish(g, B); continue
                homeB = {l: i for i, x in enumerate(B) for l in x}
                both = [(homeB[t], int(E1[t]), t) for t in homeB if E1[t] >= 0]
                cnt = {}
                for i, j, t in both: cnt[(i, j)] = cnt.get((i, j), 0) + 1
                rows = {}; cols = {}
                for (i, j) in cnt: rows.setdefault(i, set()).add(j); cols.setdefault(j, set()).add(i)
                bad = sum(len(x) - 1 for x in rows.values()) + sum(len(x) - 1 for x in cols.values())
                if bad == 0: cand = sorted(homeB)
                elif bad <= 2: cand = [t for i, j, t in both if cnt[(i, j)] == 1]
                else: cand = []
                for l2 in cand: finish(g, [x - {l2} for x in B], None, l2, homeB[l2])
    elif mode == 'Q':
        YT = np.full((8, 2), -1, dtype=np.int16)
        for al, pr in {1: (0, 1), 3: (2, 3), 4: (0, 2), 5: (1, 2), 6: (1, 3), 7: (0, 3), 2: (4, 5)}.items(): YT[al] = pr
        nzr = [x for x in reps if x]
        trip = [(f1, f2, f3) for f1 in nzr for f2 in nzr if f2 != f1 for f3 in nzr if f3 not in (f1, f2, f1 ^ f2)]
        assert len(trip) == 31 * 30 * 28
        T = np.array(trip, dtype=np.int64); n = len(trip)
        Pv = np.repeat(np.array(reps, dtype=np.int64), n * 2); F1 = np.tile(np.repeat(T[:, 0], 2), 32); F2 = np.tile(np.repeat(T[:, 1], 2), 32); F3 = np.tile(np.repeat(T[:, 2], 2), 32); EP = np.tile(np.array([0, 1], dtype=np.int16), n * 32)
        def codes(a, b): return YT[PAR[a][F1] | (PAR[a][F2] << 1) | (PAR[a][F3] << 2), PAR[a][Pv] ^ b ^ EP]
        code = np.stack([codes(a, b) for a, b in placed], axis=1)
        ok = consistent_rows(code, ecols, 4); idxs = np.nonzero(ok)[0]; seenp = set()
        for r in idxs:
            p, f1, f2, f3, eps = int(Pv[r]), int(F1[r]), int(F2[r]), int(F3[r]), int(EP[r])
            B = [set() for _ in range(4)]; mix = [set(), set()]
            for a, b in labsT:
                al = par(a & f1) | (par(a & f2) << 1) | (par(a & f3) << 2); c = par(a & p) ^ b ^ eps
                if al == 2: mix[c].add(L(a, b))
                elif al: B[int(YT[al, c])].add(L(a, b))
            key = frozenset((frozenset(B[i]), frozenset(mix[i & 1])) for i in range(4))
            if key in seenp: continue
            seenp.add(key); finish(g, B, mix)
    elif mode == 'E':
        for d in range(1, 64):
            if par(d & g): continue
            for c in (0, 1):
                pts = [x for x in reps if par(d & x) == c]; x0 = pts[0]; W = []
                for x in pts[1:]:
                    w = x ^ x0; span = {0}
                    for q in W: span |= {z ^ q for z in span}
                    if w not in span: W.append(w)
                    if len(W) == 4: break
                def lab4(a, b):
                    a4 = sum(par(a & W[i]) << i for i in range(4)); return 2 * (a4 - 1) + (par(a & x0) ^ b) if a4 else -1
                cols = [lab4(a, b) for a, b in placed]; keep = [i for i, x in enumerate(cols) if x >= 0]
                code = ORB[:, [cols[i] for i in keep]]; ok = consistent_rows(code, ecols[keep], 6)
                for r in np.nonzero(ok)[0]:
                    B = [set() for _ in range(6)]
                    for a, b in labsT:
                        q = lab4(a, b)
                        if q >= 0: B[int(ORB[r, q])].add(L(a, b))
                    finish(g, B)
    else:
        # coordinates on V = F_2^6/<g>: a basis of the points with x_k = 0 that is not the standard one
        pos = [i for i in range(6) if i != k]; e = [1 << p for p in pos]
        bas = [e[0] ^ e[1], e[1], e[2] ^ e[0], e[3], e[4] ^ e[3] ^ e[1]]
        span = {0}
        for q in bas: span |= {z ^ q for z in span}
        assert len(span) == 32
        def a5of(a): return sum(par(a & bas[j]) << j for j in range(5))
        lab6 = {}                                   # level-5 label (a5, b) -> level-6 label index
        for a, b in labsT: lab6[(a5of(a), b)] = L(a, b)
        assert len(lab6) == 62
        U = sorted({a5of(a) for a, b in labsT if a < 32}); assert len(U) == 15
        # basis u_1..u_4 of U and u_5 outside
        ub = []; sp = {0}
        for x in U:
            if x not in sp: ub.append(x); sp |= {z ^ x for z in sp}
        assert len(ub) == 4
        u5 = min(x for x in nz if x not in sp); ub5 = ub + [u5]
        def coords(x):                              # coordinates of x in the basis ub5
            for cmb in range(32):
                v = 0
                for i in range(5):
                    if cmb >> i & 1: v ^= ub5[i]
                if v == x: return cmb
        cU = [coords(x) for x in U]                  # coordinates (4 bits) of the 15 common directions
        R = np.array([E1[lab6[(x, b)]] for x in U for b in (0, 1)], dtype=np.int16)     # the first member on the 30 common labels
        assert (R >= 0).all()
        repi = np.array([int(np.nonzero(R == R[i])[0][0]) for i in range(30)]); breps = np.array(sorted(set(repi.tolist()))); nR = len(breps)
        sizesR = sorted(np.bincount(R).tolist())
        found = set()
        for wn in nz:                               # hyperplane W = wn^perp of the directions of SECOND
            Wv = [a for a in nz if not par(a & wn)]
            szW = sorted(np.bincount(np.array([SEC[L(a, b)] for a in Wv for b in (0, 1)])).tolist())
            if [s for s in szW if s] != [s for s in sizesR if s]: continue
            tup = [(w1, w2, w3, w4) for w1 in Wv for w2 in Wv if w2 != w1 for w3 in Wv if w3 not in (w1, w2, w1 ^ w2) for w4 in Wv if w4 not in (w1, w2, w3, w1 ^ w2, w1 ^ w3, w2 ^ w3, w1 ^ w2 ^ w3)]
            assert len(tup) == 20160
            TU = np.array(tup, dtype=np.int64)
            img = np.zeros((len(tup), 15), dtype=np.int64)
            for q, cq in enumerate(cU):
                for i in range(4):
                    if cq >> i & 1: img[:, q] ^= TU[:, i]
            for tau in range(16):
                sgn = np.array([par(cq & tau) for cq in cU], dtype=np.int64)
                for ex in (0, 1):
                    li = np.empty((len(tup), 30), dtype=np.int64)
                    li[:, 0::2] = 2 * (img - 1) + (sgn ^ ex)[None, :]; li[:, 1::2] = 2 * (img - 1) + (1 ^ sgn ^ ex)[None, :]
                    X = SEC[li]
                    ok = (X == X[:, repi]).all(axis=1)
                    if not ok.any(): continue
                    Y = np.sort(X[ok][:, breps], axis=1); ok2 = ((Y[:, 1:] != Y[:, :-1]).sum(axis=1) + 1) == nR
                    for r in np.nonzero(ok)[0][ok2]:
                        beta = [int(v) for v in TU[r]]
                        outside = [v for v in nz if par(v & wn)]
                        for v5 in outside:
                            for t5 in (0, 1):
                                tt = tau | (t5 << 4); bimg = beta + [v5]
                                blocks = {}
                                for x in nz:
                                    cx = coords(x); y = 0
                                    for i in range(5):
                                        if cx >> i & 1: y ^= bimg[i]
                                    s = par(cx & tt) ^ ex
                                    for b in (0, 1): blocks.setdefault(int(SEC[L(y, b ^ s)]), set()).add(lab6[(x, b)])
                                found.add(frozenset(frozenset(v) for v in blocks.values()))
        for fs in found:
            B = sorted((set(v) for v in fs), key=lambda v: min(v)); assert len(B) == N2 and sum(len(v) for v in B) == 62
            finish(g, B)
    print('g = %d done; cases so far %d' % (g, ncase), flush=True)
want = set()
for l in open(listfile):
    t = l.split(); want.add((int(t[0]), norm(t[6])))
print('mode %s, all g: cases found %d (distinct %d); lines of the list: %d; only here %d, only in the list %d' % (mode, ncase, len(got), len(want), len(got - want), len(want - got)))
print('GCHECK OK' if got == want and ncase == len(got) else 'GCHECK MISMATCH')
