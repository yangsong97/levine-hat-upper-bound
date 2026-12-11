"""nodes_d.py -- Verifier 2.  Class nodes of the positions A, B and twisted at an arbitrary level d and for an arbitrary configuration, written
from the words of reductions/d6-shallow-addenda.md, Sections 4.2 (node mu), 4.3 (nodes nu_B), 4.7 (nodes nu_T); the definitions do not
mention the level.  Level 6 with the reference configurations reproduces my earlier constructions (r3_nodes.py, r4_nodes.py)."""
DIG = "0123456789abcdefghijklmnopqrstuvwxyz"
def par(v): return bin(v).count("1") & 1
classes = [(al, be, g) for (al, be) in ((0, 1), (1, 0), (1, 1)) for g in (0, 1)]
def matchings(items):
    if not items:
        yield []; return
    f = items[0]
    for j in range(1, len(items)):
        for m in matchings(items[1:j] + items[j + 1:]): yield [(f, items[j])] + m
tops = [m for m in matchings(classes) if all(x[:2] != y[:2] for x, y in m)]
assert len(tops) == 8
def partner(t, c):
    for x, y in t:
        if x == c: return y
        if y == c: return x
    raise ValueError
def canon(d, asg):
    ids = {}; s = []
    for a in range(1, 1 << d):
        for b in (0, 1):
            if (a, b) in asg:
                nm = asg[(a, b)]
                if nm not in ids: ids[nm] = len(ids)
                s.append(DIG[ids[nm]])
            else: s.append(".")
    return "".join(s)
def canon_str(s):
    ids = {}; res = []
    for ch in s:
        if ch == ".": res.append(ch)
        else:
            if ch not in ids: ids[ch] = len(ids)
            res.append(DIG[ids[ch]])
    return "".join(res)
def node_mu(d, p, u, v, w0, w1, t):
    """Lemma R2: exactly the class directions of p + <u,v> in T_w0 u T_w1 placed, the label of class kappa in the block t(kappa)"""
    asg = {}
    for a in range(1, 1 << d):
        al, be = par(a & u), par(a & v)
        if (al, be) == (0, 0): continue
        if par(a & w0) and par(a & w1): continue
        for b in (0, 1):
            c = (al, be, par(a & p) ^ b)
            asg[(a, b)] = [i for i, pr in enumerate(t) if c in pr][0]
    return asg
def node_B(d, p, u, v, w0, su, sv, t0, t1, united):
    """Section 4.3: s = su*u + sv*v, w1 = w0 + s.  C-classes (a.s = 0) in X_1, X_2; on the side of T_wi the D-class that t_i puts with C_j in X_j, the other two in Z_i"""
    s = (u if su else 0) ^ (v if sv else 0); w1 = w0 ^ s
    isC = lambda c: (su * c[0] + sv * c[1]) % 2 == 0
    asg = {}
    for a in range(1, 1 << d):
        al, be = par(a & u), par(a & v)
        if (al, be) == (0, 0): continue
        in0 = par(a & w0) == 0; in1 = par(a & w1) == 0
        if not (in0 or in1): continue
        for b in (0, 1):
            c = (al, be, par(a & p) ^ b)
            if par(a & s) == 0:
                assert in0 and in1 and isC(c); asg[(a, b)] = ("X", c)
            else:
                assert in0 != in1 and not isC(c)
                m = partner(t0 if in0 else t1, c)
                asg[(a, b)] = ("X", m) if isC(m) else ("Z", 0 if (united or in0) else 1)
    return asg
def node_T(d, w0, w1, d0, d1, p, t0, t1, united):
    """Section 4.7: root side a.w0 = 0, (a.w1, a.d0) != (0,0), class (a.w1, a.d0, a.p+b); second side a.w1 = 0, (a.w0, a.d1) != (0,0), class (a.w0, a.d1, a.p+b)"""
    def blockof(t, c, side):
        if c[:2] == (0, 1): return ("X", c[2])
        m = partner(t, c)
        if m[:2] == (0, 1): return ("X", m[2])
        return ("Z", 0 if united else side)
    asg = {}
    for a in range(1, 1 << d):
        for b in (0, 1):
            names = set()
            if par(a & w0) == 0 and (par(a & w1), par(a & d0)) != (0, 0): names.add(blockof(t0, (par(a & w1), par(a & d0), par(a & p) ^ b), 0))
            if par(a & w1) == 0 and (par(a & w0), par(a & d1)) != (0, 0): names.add(blockof(t1, (par(a & w0), par(a & d1), par(a & p) ^ b), 1))
            assert len(names) <= 1, "the two sides disagree on a common label"
            if names: asg[(a, b)] = names.pop()
    return asg
def even(t): return partner(t, (0, 1, 0))[2] == partner(t, (0, 1, 1))[2]
def rank(vs):
    r = 0; vs = list(vs)
    for bit in range(12):
        piv = [x for x in vs if (x >> bit) & 1]
        if not piv: continue
        r += 1; q = piv[0]; vs = [x ^ q if (x >> bit) & 1 else x for x in vs if x != q]
    return r
def span(vs):
    s = {0}
    for x in vs: s |= {y ^ x for y in s}
    return s
