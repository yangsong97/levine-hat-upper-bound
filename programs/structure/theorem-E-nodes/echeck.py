# echeck.py MODE LIST : second, independent enumeration of the consistent cases of epat6 (modes ET, ED, EQ, EE), written from the definitions
# with other data structures (Python sets, traces on point sets, numpy filters over all systems / all images of Q4*), all g = 1..31.
# Compares the set of (g, normalised node) with the lines of LIST.
import sys, itertools
import numpy as np
mode, listfile = sys.argv[1], sys.argv[2]
def par(x): return bin(x).count('1') & 1
PAR = np.array([[par(a & x) for x in range(64)] for a in range(64)], dtype=np.int16)
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
def L(a, b): return 2 * (a - 1) + b
Q4 = '010123020404030515150525454535'
# first member: labels of T_32 by their traces on the 16 points of the hyperplane x_4 = 0 of F_2^6/<32>
A = [set() for _ in range(6)]
for a in range(1, 32):
    for b in (0, 1):
        tr = [par(a & y) ^ b for y in range(16)]
        if len(set(tr)) == 1: continue
        a4 = sum((tr[1 << k] ^ tr[0]) << k for k in range(4)); A[int(Q4[2 * (a4 - 1) + tr[0]])].add(L(a, b))
assert sorted(len(x) for x in A) == [6, 6, 8, 8, 16, 16]
E1 = np.full(126, -1, dtype=np.int16)
for j, x in enumerate(A):
    for t in x: E1[t] = j
got = set(); ncase = 0
def finish(g, B, mix=None, l2=None, home2=None):
    """B: label sets of the blocks of the second pattern; all partial matchings to the six blocks of the first member"""
    global ncase
    n2 = len(B); forced = {}; used = {}
    for i in range(n2):
        for j in range(6):
            if A[j] & B[i]:
                if forced.get(i, j) != j or used.get(j, i) != i: return
                forced[i] = j; used[j] = i
    free_i = [i for i in range(n2) if i not in forced]; free_j = [j for j in range(6) if j not in used]
    def rec(q, M):
        global ncase
        if q == len(free_i):
            if mix is not None:
                for c in (0, 1):
                    for j in range(6):
                        if A[j] & mix[c] and M.get(c) != j and M.get(c + 2) != j: return
            if l2 is not None and E1[l2] >= 0 and M.get(home2) == E1[l2]: return
            node = ['.'] * 126; nx = 6
            for j in range(6):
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
    """code: rows x columns block ids of the second pattern (-1 none) on the columns placed by the first member (blocks ecols);
    rows whose map second block -> first block is well defined and injective"""
    ok = np.ones(code.shape[0], dtype=bool); vals = []
    for i in range(nblk):
        m = code == i; lo = np.where(m, ecols[None, :], 99).min(axis=1); hi = np.where(m, ecols[None, :], -1).max(axis=1)
        ok &= (lo == hi) | (hi < 0); vals.append(np.where(hi < 0, -100 - i, lo))
    for i in range(nblk):
        for k in range(i): ok &= vals[i] != vals[k]
    return ok
if mode == 'EE':
    # the images of Q4* under the level-4 group, by breadth-first search (canonical: block ids by first occurrence)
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
    ORB = np.array(queue, dtype=np.int16); print('images of Q4*:', len(queue), flush=True)
for g in range(1, 32):
    k = (g & -g).bit_length() - 1
    reps = [x for x in range(64) if not (x >> k & 1)]
    labsT = [(a, b) for a in range(1, 64) if not par(a & g) for b in (0, 1)]
    placed = [(a, b) for (a, b) in labsT if E1[L(a, b)] >= 0]; ecols = np.array([E1[L(a, b)] for a, b in placed], dtype=np.int16)
    if mode in ('ET', 'ED'):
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
            trs = sorted(cls); comp = lambda t: tuple(1 - x for x in t); tops = set()
            for perm in itertools.permutations(trs):
                prs = [frozenset(perm[0:2]), frozenset(perm[2:4]), frozenset(perm[4:6])]
                if any(comp(tuple(sorted(pr))[0]) == tuple(sorted(pr))[1] for pr in prs): continue
                tops.add(frozenset(prs))
            assert len(tops) == 8
            for top in tops:
                B = [set().union(*(cls[t] for t in pr)) for pr in sorted(top, key=lambda pr: sorted(pr))]
                if mode == 'ET': finish(g, B); continue
                homeB = {l: i for i, x in enumerate(B) for l in x}
                # labels placed by both members, as pairs (second block, first block); a pattern of kind D needs at most one label removed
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
    elif mode == 'EQ':
        YT = np.full((8, 2), -1, dtype=np.int16)
        for al, pr in {1: (0, 1), 3: (2, 3), 4: (0, 2), 5: (1, 2), 6: (1, 3), 7: (0, 3), 2: (4, 5)}.items(): YT[al] = pr
        nz = [x for x in reps if x]
        trip = [(f1, f2, f3) for f1 in nz for f2 in nz if f2 != f1 for f3 in nz if f3 not in (f1, f2, f1 ^ f2)]
        assert len(trip) == 31 * 30 * 28
        T = np.array(trip, dtype=np.int64); n = len(trip)
        Pv = np.repeat(np.array(reps, dtype=np.int64), n * 2); F1 = np.tile(np.repeat(T[:, 0], 2), 32); F2 = np.tile(np.repeat(T[:, 1], 2), 32); F3 = np.tile(np.repeat(T[:, 2], 2), 32); EP = np.tile(np.array([0, 1], dtype=np.int16), n * 32)
        def codes(a, b): return YT[PAR[a][F1] | (PAR[a][F2] << 1) | (PAR[a][F3] << 2), PAR[a][Pv] ^ b ^ EP]
        code = np.stack([codes(a, b) for a, b in placed], axis=1)
        ok = consistent_rows(code, ecols, 4); idx = np.nonzero(ok)[0]; seenp = set()
        for r in idx:
            p, f1, f2, f3, eps = int(Pv[r]), int(F1[r]), int(F2[r]), int(F3[r]), int(EP[r])
            B = [set() for _ in range(4)]; mix = [set(), set()]
            for a, b in labsT:
                al = par(a & f1) | (par(a & f2) << 1) | (par(a & f3) << 2); c = par(a & p) ^ b ^ eps
                if al == 2: mix[c].add(L(a, b))
                elif al: B[int(YT[al, c])].add(L(a, b))
            key = frozenset((frozenset(B[i]), frozenset(mix[i & 1])) for i in range(4))
            if key in seenp: continue
            seenp.add(key); finish(g, B, mix)
    else:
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
    print('g = %d done; cases so far %d' % (g, ncase), flush=True)
want = set()
for l in open(listfile):
    t = l.split(); want.add((int(t[0]), norm(t[6])))
print('mode %s, all g: cases found %d (distinct %d); lines of the list: %d; only here %d, only in the list %d' % (mode, ncase, len(got), len(want), len(got - want), len(want - got)))
print('ECHECK OK' if got == want and ncase == len(got) else 'ECHECK MISMATCH')
