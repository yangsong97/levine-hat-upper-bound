#!/usr/bin/env python3
# refwalk.py -- structure agent, 19 November 2026.  A reference for "the root is closed at theta" (paper, Appendix G, "What a checker does"),
# written from the texts of the rules and from no checker:
#   (D)  reductions/d6-light.md, Section 4a.2 (certificate (C1), (C2), the number N, B = 3360 + 80 N / (3 K W)); here with numpy int64 arrays
#        (all values are far below 2^53 for W < 2^31 and at most 16 blocks; larger entries are refused by this reference), compared with
#        the pure Python version refcert.py in the tests;
#   (F)  the k^2 + k + 1 pair-free placements of the two labels of a free direction;
#   (R)  reductions/rule-R-record.md, Section 3, checks 1 to 6;
#   (P)  reductions/rule-P-record.md, Section 3, checks 1 to 7;
#   (S)  the map g(a,b) = (L a, b + u.a + s) of the SYM line; the image node must be closed; a node met again on its own path is not closed there.
# The reference is liberal in what it reads (any entry with the block string of the node may be used, a BRANCH line counts for every entry
# with its identifier, a line of weights is read up to its first token that is not z:value, as treecheck2p reads it, and a line of weights
# without a sign gives no weight) and strict in what it accepts (every closure is one application of a rule to the node itself, with the
# weights that were read).  Whatever the reading, a closure by rule (D) is accepted only if the weights used pass (C1), (C2) and the bound:
# the reading decides which texts the reference accepts, never whether an accepted closure is a true statement.
# closed(root, allowE): allowE = False: no exempt leaf may be used (the bounded form); True: exempt leaves allowed.
import sys
from fractions import Fraction
import numpy as np
DG = '0123456789abcdefghijklmnopqrstuvwxyz'
def par(v): return bin(v).count('1') & 1
def canon(s):
    mp = {}; out = []
    for ch in s:
        if ch == '.': out.append('.'); continue
        if ch not in mp:
            if len(mp) >= 36: return None
            mp[ch] = DG[len(mp)]
        out.append(mp[ch])
    return ''.join(out)
CHI = np.array([[-1 if par(a & x) else 1 for x in range(64)] for a in range(64)], dtype=np.int64)       # chi_a(x)
def rule_d(blk, W, wlist):
    """(ok, B) for the certificate (W, weights) at the node blk; wlist = list of (a, sign '+'/'-', z, value)"""
    if len(blk) != 126 or W is None or W < 1 or W >= 2 ** 31: return (False, None)
    names = []
    for c in blk:
        if c != '.' and c not in names: names.append(c)
    k = len(names)
    if k > 16: return (False, None)
    K = 1 << k; free = []
    for a in range(1, 64):
        f0, f1 = blk[2 * (a - 1)] == '.', blk[2 * (a - 1) + 1] == '.'
        if f0 != f1: return (False, None)                      # (N1)
        if f0: free.append(a)
    nf = len(free); fi = {a: j for j, a in enumerate(free)}
    wp = np.zeros((nf, K), dtype=np.int64); wm = np.zeros((nf, K), dtype=np.int64)
    for a, s, z, v in wlist:
        if a not in fi or not 0 <= z < K or not 0 <= v <= W: return (False, None)       # weights for free directions and patterns only; (C1)
        (wp if s == '+' else wm)[fi[a], z] = v
    vec = np.zeros((k, 64), dtype=np.int64)
    for a in range(1, 64):
        for b in (0, 1):
            c = blk[2 * (a - 1) + b]
            if c != '.': vec[names.index(c)] += (1 if b == 1 else -1) * CHI[a]
    ZB = np.array([[z >> i & 1 for i in range(k)] for z in range(K)], dtype=np.int64).reshape(K, k)
    Pz = ZB @ vec if k else np.zeros((1, 64), dtype=np.int64)
    Ps = Pz.max(axis=1); g2 = Ps[:, None] - Pz
    if nf:
        plus = (CHI[free] == 1).astype(np.int64); minus = 1 - plus                   # nf x 64
        lhs = wp.T @ plus + wm.T @ minus                                             # K x 64
        if (2 * lhs > W * g2).any(): return (False, None)                            # (C2)
        tot = 0
        for j in range(nf):
            L = [int(wp[j].sum() + wm[j].sum())]
            for i in range(k):
                zi = ZB[:, i]
                L.append(2 * int((wp[j] * zi).sum() + (wm[j] * (1 - zi)).sum()))
                L.append(2 * int((wm[j] * zi).sum() + (wp[j] * (1 - zi)).sum()))
                for i2 in range(k):
                    if i2 != i:
                        zj = ZB[:, i2]; L.append(4 * int((wp[j] * zi * (1 - zj)).sum() + (wm[j] * (1 - zi) * zj).sum()))
            assert len(L) == k * k + k + 1
            tot += min(L)
    else: tot = 0
    N = 2 * W * int(Ps.sum()) + nf * K * W - tot
    return (True, Fraction(3360) + Fraction(80 * N, 3 * K * W))
def rule_r(blk, rid, nid, p, u, v, n, D):
    """B_R as a Fraction, or None (rule-R-record.md, Section 3, checks 1 to 5)"""
    if len(blk) != 126 or rid != nid: return None
    if not (0 <= p <= 63 and 1 <= u <= 63 and 1 <= v <= 63 and u != v): return None
    if n != len(D) or not 1 <= n <= 48 or any(not 1 <= a <= 63 for a in D) or any(D[i] >= D[i + 1] for i in range(n - 1)): return None
    chars = set()
    for a in D:
        if par(a & u) == 0 and par(a & v) == 0: return None
        for b in (0, 1):
            if blk[2 * (a - 1) + b] == '.': return None
            chars.add(blk[2 * (a - 1) + b])
    if len(chars) != 3: return None
    chars = sorted(chars); plane = {p, p ^ u, p ^ v, p ^ u ^ v}; S = 0
    for z in range(1, 7):
        kept = [chars[i] for i in range(3) if z >> i & 1]
        P = [sum((1 if b == 1 else -1) * int(CHI[a][x]) for a in D for b in (0, 1) if blk[2 * (a - 1) + b] in kept) for x in range(64)]
        M = max(P[x] for x in plane)
        if any(P[x] > M - 16 for x in range(64) if x not in plane): return None
        S += M
    return Fraction(10335 + 20 * S + 80 * (48 - n), 3)
def rule_p(blk, rid, nid, p, u, v, h, nL, nF):
    """(K, nL, nF) or None (rule-P-record.md, Section 3, checks 1 to 6)"""
    if len(blk) != 126 or rid != nid: return None
    if not (0 <= p <= 63 and 1 <= u <= 63 and 1 <= v <= 63 and u != v): return None
    if len(h) != 6 or '.' in h: return None
    names = []
    for c in h:
        if c not in names: names.append(c)
    if len(names) != 3 or any(h.count(c) != 2 for c in names) or h[0] == h[1] or h[2] == h[3] or h[4] == h[5]: return None
    hm = [names.index(c) for c in h]
    pts = [p, p ^ u, p ^ v, p ^ u ^ v]
    def cls(a, b): return 2 * (par(a & u) + 2 * par(a & v) - 1) + ((par(a & p) + b) & 1)
    def covers(a, b, x): return (par(a & x) + b) & 1 == 1
    q = {}
    for a in range(1, 64):
        if par(a & u) == 0 and par(a & v) == 0: continue
        for b in (0, 1):
            c = cls(a, b); val = tuple(1 if covers(a, b, x) else -1 for x in pts)
            if q.setdefault(c, val) != val: return None
    xs = {}
    for z in range(1, 7):
        Q = [sum(q[c][i] for c in range(6) if z >> hm[c] & 1) for i in range(4)]
        if sorted(Q) != [-2, 0, 0, 2]: return None
        xs[z] = Q.index(2)
    cL = cF = K = 0
    for a in range(1, 64):
        if par(a & u) == 0 and par(a & v) == 0: continue
        for b in (0, 1):
            c = cls(a, b); y = blk[2 * (a - 1) + b]; m = hm[c]
            if y == '.': cF += 1; continue
            if y == h[c]: continue
            if y in names:
                j = names.index(y); kk = Fraction(-sum(((z >> j & 1) - (z >> m & 1)) * q[c][xs[z]] for z in range(1, 7)))
            else:
                kk = -Fraction(2 + sum((1 - 2 * (z >> m & 1)) * q[c][xs[z]] for z in range(1, 7)), 2)
            if kk.denominator != 1 or kk < 1: return None
            cL += 1; K += int(kk)
    if cL != nL or cF != nF or cL + cF > 8: return None
    return (K, cL, cF)
def apply_sym(blk, m):
    """image of the node under g(a,b) = (L a, b + u.a + s); None if L is not a bijection of the directions"""
    L = [0] * 64
    for a in range(1, 64):
        y = 0
        for i in range(6):
            if a >> i & 1: y ^= m[i]
        L[a] = y
    if sorted(L[1:]) != list(range(1, 64)): return None
    u, s = m[6], m[7]
    if not (0 <= u <= 63 and s in (0, 1)): return None
    out = ['.'] * 126
    for a in range(1, 64):
        for b in (0, 1): out[2 * (L[a] - 1) + (b ^ par(u & a) ^ s)] = blk[2 * (a - 1) + b]
    return ''.join(out)
def children(blk, a):
    names = []
    for c in blk:
        if c != '.' and c not in names: names.append(c)
    k = len(names); spare = [c for c in (DG + 'ABCDEFGHIJKLMNOPQRSTUVWXYZ') if c not in names][:2]; out = []
    for i in list(range(k)) + ['*']:
        for j in list(range(k)) + ['*']:
            if i == j and i != '*': continue
            c = list(blk); c[2 * (a - 1) + 1] = names[i] if i != '*' else spare[0]; c[2 * (a - 1)] = names[j] if j != '*' else (spare[1] if i == '*' else spare[0])
            out.append(canon(''.join(c)))
    assert len(out) == k * k + k + 1 and len(set(out)) == len(out)
    return out
class Stream:
    def __init__(self, text):
        self.entries = []; self.by = {}; self.branch = {}; cur = None
        for line in text.split('\n'):
            t = line.split()
            if not t: continue
            if t[0] == 'NODE':
                cur = dict(id=t[1] if len(t) > 1 else '', blk=None, W=None, w=[], R=[], P=[], S=[], wbad=False); self.entries.append(cur); continue
            if t[0] == 'BRANCH' and len(t) == 3 and t[2].isdigit(): self.branch.setdefault(t[1], set()).add(int(t[2])); continue
            if cur is None: continue
            try:
                if t[0] == 'blk' and len(t) == 2 and cur['blk'] is None: cur['blk'] = t[1]
                elif t[0] == 'W' and len(t) == 2 and t[1].isdigit(): cur['W'] = int(t[1]) if cur['W'] is None else -1          # two W lines: not used here
                elif t[0] == 'w':
                    if len(t) < 3 or not t[1].isdigit() or t[2] not in ('+', '-'): continue        # a line of weights without direction or sign gives no weight
                    a = int(t[1])
                    for x in t[3:]:
                        zv = x.split(':')
                        if len(zv) != 2 or not zv[0].isdigit() or not zv[1].isdigit(): break       # a line gives its weights up to the first token that is not z:value
                        cur['w'].append((a, t[2], int(zv[0]), int(zv[1])))
                elif t[0] == 'RULER': cur['R'].append((t[1], int(t[2]), int(t[3]), int(t[4]), int(t[5]), [int(x) for x in t[6:]]))
                elif t[0] == 'RULEP' and len(t) == 8: cur['P'].append((t[1], int(t[2]), int(t[3]), int(t[4]), t[5], int(t[6]), int(t[7])))
                elif t[0] == 'SYM' and len(t) == 10: cur['S'].append((t[1], [int(x) for x in t[2:]]))
            except (ValueError, AssertionError, IndexError):
                if t[0] == 'w': cur['wbad'] = True
        for e in self.entries:
            if e['blk'] is not None and len(e['blk']) == 126 and canon(e['blk']) is not None: self.by.setdefault(canon(e['blk']), []).append(e)
        self.root = canon(self.entries[0]['blk']) if self.entries and self.entries[0]['blk'] and len(self.entries[0]['blk']) == 126 else None
        self.leafcache = {}
    def leaf(self, e, theta):
        """set of leaf closures of the entry: 'B' (bounded), 'E' (exempt)"""
        key = (id(e), theta)
        if key in self.leafcache: return self.leafcache[key]
        res = set(); blk = e['blk']
        if e['W'] is not None and e['W'] >= 1 and not e['wbad'] and len(set((a, s, z) for a, s, z, v in e['w'])) == len(e['w']):
            ok, B = rule_d(blk, e['W'], e['w'])
            if ok and B <= theta: res.add('B')
        for (rid, p, u, v, n, D) in e['R']:
            B = rule_r(blk, rid, e['id'], p, u, v, n, D)
            if B is not None and B <= theta: res.add('B')
        for (rid, p, u, v, h, nL, nF) in e['P']:
            r = rule_p(blk, rid, e['id'], p, u, v, h, nL, nF)
            if r is not None:
                K, cL, cF = r
                if Fraction(14175 - 20 * K, 3) <= theta: res.add('B')
                elif cL == 0 and (cF == 0 or Fraction(14155, 3) <= theta): res.add('E')
        self.leafcache[key] = res; return res
    def closed(self, node, theta, allowE, memo=None, path=None):
        if memo is None: memo = {}
        if path is None: path = set()
        if node in memo: return memo[node], False
        if node in path: return False, True                    # met again on its own path: not closed here; the failure is not remembered
        ents = self.by.get(node, []); tainted = False
        for e in ents:
            lf = self.leaf(e, theta)
            if 'B' in lf or (allowE and 'E' in lf): memo[node] = True; return True, False
        path.add(node)
        try:
            for e in ents:
                for (sid, m) in e['S']:
                    if sid != e['id']: continue
                    im = apply_sym(node, m)
                    if im is None: continue
                    im = canon(im)
                    if im == node: continue
                    r, t = self.closed(im, theta, allowE, memo, path); tainted |= t
                    if r: memo[node] = True; return True, False
                for a in sorted(self.branch.get(e['id'], ())):
                    if not 1 <= a <= 63 or node[2 * (a - 1)] != '.' or node[2 * (a - 1) + 1] != '.': continue
                    allc = True
                    for ch in children(node, a):
                        r, t = self.closed(ch, theta, allowE, memo, path); tainted |= t
                        if not r: allc = False; break
                    if allc: memo[node] = True; return True, False
        finally:
            path.discard(node)
        if not tainted: memo[node] = False
        return False, tainted
def root_closed(text, theta, allowE, root=None):
    sys.setrecursionlimit(100000)
    s = Stream(text); r = canon(root) if root else s.root
    if r is None: return False
    return s.closed(r, theta, allowE)[0]
if __name__ == '__main__':
    th = Fraction(int(sys.argv[1]), int(sys.argv[2])); txt = open(sys.argv[3]).read()
    print('closed without exempt leaves:', root_closed(txt, th, False), '; closed with exempt leaves allowed:', root_closed(txt, th, True))
