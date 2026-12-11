#!/usr/bin/env python3
"""r3_nodes.py -- Verifier 2.  Proposition R3 of reductions/d6-shallow-addenda.md v2 (Section 4.3), own construction.
Builds the 384 class-only type-B nodes from the definition, the group of 2688 maps, the orbits of four closed nodes,
checks rule (R) on the node of kind (i), the two certificates (iii), (iv) with db_check.check_entry, and compares with the author's files (as data).
Integers / Fractions only."""
import sys, itertools
from fractions import Fraction as Fr
sys.path.insert(0, "/home/factory-user/v2work")
import db_check
DIG = "0123456789abcdefghijklmnopqrstuvwxyz"
def par(v): return bin(v).count("1") & 1
p, u, v, w0 = 0, 1, 2, 4
def cls(a, b): return (par(a & u), par(a & v), par(a & p) ^ b)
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
def canon(asg):
    """asg: dict label->block name (labels absent = free). 126-char string, blocks numbered by first appearance."""
    ids = {}; s = []
    for a in range(1, 64):
        for b in (0, 1):
            if (a, b) in asg:
                nm = asg[(a, b)]
                if nm not in ids: ids[nm] = len(ids)
                s.append(DIG[ids[nm]])
            else: s.append(".")
    return "".join(s)
def node(s, t0, t1, united):
    w1 = w0 ^ s
    su, sv = s & 1, (s >> 1) & 1            # s = su*u + sv*v  (u = 1, v = 2)
    isC = lambda c: (su * c[0] + sv * c[1]) % 2 == 0
    asg = {}
    for a in range(1, 64):
        if (par(a & u), par(a & v)) == (0, 0): continue          # sub-direction
        in0 = par(a & w0) == 0; in1 = par(a & w1) == 0
        if not (in0 or in1): continue
        for b in (0, 1):
            c = cls(a, b)
            if par(a & s) == 0:
                assert in0 and in1 and isC(c)
                asg[(a, b)] = ("X", c)
            else:
                assert in0 != in1 and not isC(c)
                t = t0 if in0 else t1
                m = partner(t, c)
                if isC(m): asg[(a, b)] = ("X", m)
                else: asg[(a, b)] = ("Z", 0 if (united or in0) else 1)
    return asg
nodes = {}   # canon -> (s, i0, i1, united)
for s in (1, 2, 3):
    for i0 in range(8):
        for i1 in range(8):
            for un in (True, False):
                a = node(s, tops[i0], tops[i1], un)
                assert len(a) == 80
                c = canon(a)
                nb = len(set(c) - {"."})
                assert nb == (3 if un else 4), nb
                assert c not in nodes
                nodes[c] = (s, i0, i1, un)
print("nodes built from the definition:", len(nodes), "(all different; 40 placed directions, 23 free; 3 blocks united / 4 blocks split)")
# ---- the group
def gl3():
    out = []
    for c1 in range(1, 8):
        for c2 in range(1, 8):
            if c2 == c1: continue
            for c4 in range(1, 8):
                if c4 in (c1, c2, c1 ^ c2): continue
                out.append((c1, c2, c4))
    return out
GL = gl3(); assert len(GL) == 168
def Bmap(B):
    t = [0] * 8
    for x in range(8):
        r = 0
        for i in range(3):
            if (x >> i) & 1: r ^= B[i]
        t[x] = r
    assert sorted(t) == list(range(8))
    return t
def apply(cstr, B, l, eps):
    t = Bmap(B)
    out = ["."] * 126
    for a in range(1, 64):
        for b in (0, 1):
            ch = cstr[2 * (a - 1) + b]
            a2 = t[a & 7] | (a & 56); b2 = b ^ par((a & 7) & l) ^ eps
            if a2 == 0:
                assert ch == "."  # cannot happen: a&7 = 0 maps to 0 only if a&7 == 0, then a2 = a&56 != 0
            out[2 * (a2 - 1) + b2] = ch
    # renumber
    ids = {}; res = []
    for ch in out:
        if ch == ".": res.append(ch)
        else:
            if ch not in ids: ids[ch] = len(ids)
            res.append(DIG[ids[ch]])
    return "".join(res)
# sanity: each map is a permutation of the 126 labels of the form (a,b)->(Aa, b + a.x0 + eps), A = B (+) I_3 in GL(6,2), x0 = l
def is_G6(B, l, eps):
    t = Bmap(B)
    A = lambda a: t[a & 7] | (a & 56)
    imgs = set()
    for a in range(1, 64):
        for a2 in range(1, 64):
            if A(a ^ a2) != A(a) ^ A(a2): return False
        imgs.add(A(a))
    return len(imgs) == 63
assert all(is_G6(B, 0, 0) for B in GL)
print("group: 168 x 8 x 2 = 2688 maps (a,b) -> (B(a&7)|(a&56), b + l.(a&7) + eps); each linear part is additive and bijective on the 63 directions: checked for all 168 B")
def canon_str(s):
    ids = {}; res = []
    for ch in s:
        if ch == ".": res.append(ch)
        else:
            if ch not in ids: ids[ch] = len(ids)
            res.append(DIG[ids[ch]])
    return "".join(res)
# ---- the four closed nodes
tree_root = None
with open("/home/factory-user/v2work/tree/typeB_split_tree_4725.txt") as f:
    for line in f:
        if line.startswith("blk "):
            tree_root = canon_str(line.split()[1]); break
certs = db_check.parse("/home/factory-user/v2work/d6v10/typeB_twisted_certs.txt")
assert len(certs) == 2
rep_i = canon(node(1, tops[0], tops[0], True))
reps = {"(i)": rep_i, "(ii)": tree_root, "(iii)": canon_str(certs[0]["blk"]), "(iv)": canon_str(certs[1]["blk"])}
for nm, c in reps.items():
    print(f"closed node {nm}: in my set of 384: {c in nodes}; (s, top0, top1, united) = {nodes.get(c)}")
    print("   ", c)
open("/home/factory-user/v2work/r3_rep_ii.txt", "w").write(tree_root + "\n")
orbs = {}
for nm, c in reps.items():
    o = set()
    for B in GL:
        for l in range(8):
            for eps in (0, 1):
                o.add(apply(c, B, l, eps))
    orbs[nm] = o
    inset = o & set(nodes)
    kinds = sorted({(nodes[x][3], nodes[x][1] == nodes[x][2]) for x in inset})
    print(f"orbit of {nm} under the 2688 maps: {len(o)} nodes, of which in the set of 384: {len(inset)}; kinds (united, t0==t1): {kinds}")
cov = set()
for nm in orbs:
    assert not (cov & orbs[nm]), "orbits overlap"
    cov |= orbs[nm]
print("orbits pairwise disjoint: True; union of the four orbits contains all 384 nodes:", set(nodes) <= cov, "; union size", len(cov))
# kinds by orbit: all united t0==t1 in (i)? all split t0==t1 in (ii)?
for un in (True, False):
    for eq in (True, False):
        ks = [c for c, (s, i0, i1, x) in nodes.items() if x == un and (i0 == i1) == eq]
        where = sorted({nm for c in ks for nm in orbs if c in orbs[nm]})
        print(f"  nodes united={un}, t0==t1 {eq}: {len(ks)} nodes, lie in orbits {where}")
# ---- rule (R) / Theorem R on the node (i)
def ruleR(cstr):
    ids = sorted(set(cstr) - {"."}); assert len(ids) == 3
    chi = lambda a, x: -1 if par(a & x) else 1
    placed = [a for a in range(1, 64) if cstr[2 * (a - 1)] != "."]
    assert all(cstr[2 * (a - 1) + 1] != "." for a in placed)
    assert all((par(a & u), par(a & v)) != (0, 0) for a in placed), "placed sub-direction"
    cfree = sum(1 for a in range(1, 64) if (par(a & u), par(a & v)) != (0, 0) and a not in placed)
    plane = {p, p ^ u, p ^ v, p ^ u ^ v}
    bf = {i: [0] * 64 for i in ids}
    for a in placed:
        for b in (0, 1):
            sg = 1 if b == 1 else -1
            blk = cstr[2 * (a - 1) + b]
            for x in range(64): bf[blk][x] += sg * chi(a, x)
    ok = True; Ms = []
    for z in range(1, 7):
        P = [sum(bf[ids[i]][x] for i in range(3) if (z >> i) & 1) for x in range(64)]
        M = max(P[x] for x in plane); Ms.append(M)
        if any(P[x] > M - 16 for x in range(64) if x not in plane): ok = False
    for z in (0, 7):
        P = [sum(bf[ids[i]][x] for i in range(3) if (z >> i) & 1) for x in range(64)]
        assert all(q == 0 for q in P)
    bound = 3360 + Fr(160, 3) * (Fr(sum(Ms), 8) + Fr(cfree, 2) + Fr(51, 32))
    return ok, Ms, cfree, len(placed), bound
ok, Ms, cfree, npl, bound = ruleR(rep_i)
print(f"rule (R) on node (i): placed {npl} class directions, free class directions c = {cfree}, M_z = {sorted(Ms)}, (R2) holds: {ok}, P_000 = P_111 = 0, bound of Theorem R = {bound}")
nR = 0
for c, (s, i0, i1, un) in nodes.items():
    if un and i0 == i1:
        ok2, Ms2, cf2, np2, b2 = ruleR(c); assert ok2 and b2 == 4725 and cf2 == 8; nR += 1
print(f"rule (R) directly on all {nR} nodes with united, t0 == t1: (R2) holds and bound = 4725 on each")
# ---- certificates (iii), (iv)
for e, nm in zip(certs, ("(iii)", "(iv)")):
    r = db_check.check_entry(e["d"], e["blk"], e["W"], e["w"])
    print(f"certificate {nm}: k={r['k']} |F|={len(r['F'])} W={e['W']} C1 {r['c1']} C2 {r['c2']} sumPstar {r['sumP']} (file {e.get('sumP')}) N {r['N']} (file {e['N']}) bound {r['B']} = {float(r['B']):.6f}; <= 4725: {r['c1'] and r['c2'] and r['B'] <= 4725}")
# ---- author's files as data
A = "/home/factory-user/v2work/d6v10/"
def from_asg_line(line):
    t = line.split(); assert t[0] == "6" and len(t) == 127
    return canon_str("".join("." if x == "-1" else DIG[int(x)] for x in t[1:]))
univ = [from_asg_line(l) for l in open(A + "typeB_universal.txt")]
areps = [from_asg_line(l) for l in open(A + "typeB_orbit_reps.txt")]
print("author's typeB_universal.txt: 384 lines, as a set equal to my 384 nodes:", len(univ) == 384 and set(univ) == set(nodes))
print("author's representatives equal to the closed nodes (i)..(iv) used above:", [areps[k] == list(reps.values())[k] for k in range(4)],
      "; author's rep 0 in my orbit (i):", areps[0] in orbs["(i)"])
bad = 0; cnt = [0] * 4
for line in open(A + "typeB_orbit_maps.txt"):
    n, r, b1, b2, b4, l, eps = map(int, line.split())
    img = apply(areps[r], (b1, b2, b4), l, eps)
    if img != univ[n]: bad += 1
    cnt[r] += 1
print("author's typeB_orbit_maps.txt: 384 lines; lines whose element does not map the representative onto the node:", bad, "; nodes per representative", cnt)
