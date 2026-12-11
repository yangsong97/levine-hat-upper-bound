# dcheck.py MODE LIST g1,g2,... [L1 labels] : second, independent enumeration of the consistent cases of dpat6 (modes DT, DD, QD) for the
# given second hyperplanes T_g, written from the definitions with other data structures (Python sets of labels; classes by traces on
# the four points of the plane; tops as pairings of traces; identifications as partial matchings).  Compares the set of
# (g, normalised node) with the lines of LIST for these g (and, if L1 is given, for these free labels of the first member only).
import sys, itertools
mode, listfile = sys.argv[1], sys.argv[2]; GS = [int(x) for x in sys.argv[3].split(',')]
L1SEL = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
def par(x): return bin(x).count('1') & 1
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
def L(a, b): return 2 * (a - 1) + b
# first member on T_32
if mode[0] == 'D':
    A = [set(), set(), set()]
    for a in range(1, 32):
        al, be = a & 1, (a >> 1) & 1
        for b in (0, 1):
            cl = (al, be, b)
            if cl in ((1, 0, 0), (0, 1, 0)): A[0].add(L(a, b))
            elif cl in ((1, 0, 1), (1, 1, 0)): A[1].add(L(a, b))
            elif cl in ((0, 1, 1), (1, 1, 1)): A[2].add(L(a, b))
    MIX = None; FREE1 = sorted(set().union(*A)) if L1SEL is None else L1SEL
else:
    YT = {1: (0, 1), 3: (2, 3), 4: (0, 2), 5: (1, 2), 6: (1, 3), 7: (0, 3)}
    A = [set() for _ in range(4)]; MIX = [set(), set()]
    for a in range(1, 32):
        al = (a >> 2) & 7
        for b in (0, 1):
            if al == 2: MIX[b].add(L(a, b))
            elif al: A[YT[al][b]].add(L(a, b))
    FREE1 = [None]
nA = len(A)
assert all(len(x) == (16 if nA == 3 else 12) for x in A)
homeA = {l: j for j, x in enumerate(A) for l in x}
# partial matchings between the 3 blocks of the second member and the nA blocks of the first
matchings = []
def rec(i, cur):
    if i == 3: matchings.append(dict(cur)); return
    rec(i + 1, cur)
    for j in range(nA):
        if j not in cur.values(): cur[i] = j; rec(i + 1, cur); del cur[i]
rec(0, {})
assert len(matchings) == (34 if nA == 3 else 73)
want = set()
for l in open(listfile):
    t = l.split()
    if int(t[0]) in GS and (L1SEL is None or int(t[1]) in L1SEL): want.add((int(t[0]), norm(t[6])))
got = set(); ncase = 0
for g in GS:
    k = (g & -g).bit_length() - 1
    reps = [x for x in range(64) if not (x >> k & 1)]            # one point per coset of <g>
    planes = set()
    for p in reps:
        for u in reps:
            if not u: continue
            for v in reps:
                if not v or v == u: continue
                pts = []
                for q in (p, p ^ u, p ^ v, p ^ u ^ v): pts.append(q if not (q >> k & 1) else q ^ g)
                planes.add(tuple(sorted(pts)))
    assert len(planes) == 1240
    labsT = [(a, b) for a in range(1, 64) if not par(a & g) for b in (0, 1)]
    for pts in planes:
        cls = {}
        for a, b in labsT:
            tr = tuple(par(a & q) ^ b for q in pts)
            if sum(tr) == 2: cls.setdefault(tr, set()).add(L(a, b))
        assert len(cls) == 6 and all(len(x) == 8 for x in cls.values())
        trs = sorted(cls)
        comp = lambda t: tuple(1 - x for x in t)
        tops = set()
        for perm in itertools.permutations(trs):
            prs = [frozenset(perm[0:2]), frozenset(perm[2:4]), frozenset(perm[4:6])]
            if any(comp(tuple(sorted(pr))[0]) == tuple(sorted(pr))[1] for pr in prs): continue
            tops.add(frozenset(prs))
        assert len(tops) == 8
        for top in tops:
            B = [set().union(*(cls[t] for t in pr)) for pr in sorted(top, key=lambda pr: sorted(pr))]
            homeB = {l: i for i, x in enumerate(B) for l in x}
            FREE2 = sorted(homeB) if mode[1] == 'D' else [None]
            for l1 in FREE1:
                A1 = [x - {l1} for x in A] if l1 is not None else A
                for l2 in FREE2:
                    B1 = [x - {l2} for x in B] if l2 is not None else B
                    forced = [(i, j) for i in range(3) for j in range(nA) if A1[j] & B1[i]]
                    for M in matchings:
                        if any(M.get(i) != j for i, j in forced): continue
                        if MIX is not None and any(B1[i] & MIX[c] and M.get(i) not in (c, c + 2) for i in range(3) for c in (0, 1)): continue
                        # a free label that the other member puts into its home block: left out
                        if l1 is not None and any(l1 in B1[i] and M.get(i) == homeA[l1] for i in range(3)): continue
                        if l2 is not None and l2 in homeA and (l1 is None or l2 != l1) and M.get(homeB[l2]) == homeA[l2]: continue
                        node = ['.'] * 126; nx = nA
                        for j in range(nA):
                            for x in A1[j]: node[x] = DIG[j]
                        for i in range(3):
                            ch = DIG[M[i]] if i in M else DIG[nx]
                            if i not in M: nx += 1
                            for x in B1[i]:
                                assert node[x] in ('.', ch); node[x] = ch
                        got.add((g, norm(''.join(node)))); ncase += 1
    print('g = %d done; cases so far %d' % (g, ncase), flush=True)
print('mode %s, g in %s%s: cases found %d (distinct %d); lines of the list for these g: %d; only here %d, only in the list %d' % (mode, GS, '' if L1SEL is None else ', first free labels %s' % L1SEL, ncase, len(got), len(want), len(got - want), len(want - got)))
print('DCHECK OK' if got == want and ncase == len(got) else 'DCHECK MISMATCH')
