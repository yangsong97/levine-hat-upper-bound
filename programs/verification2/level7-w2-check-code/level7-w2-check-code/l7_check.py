#!/usr/bin/env python3
"""l7_check.py -- Verifier 2.  Computations for reductions/level7-w2.md (Theorem W2_7), own code, exact (integers / Fractions).
 1. my node constructions at level 6 against the files I verified before (384 nodes of type B, 128 twisted nodes);
 2. the level-7 nodes: counts of placed and free directions, blocks;
 3. Lemma R2_7: (R2_7) with margin 32, P_000 = P_111 = 0, total 48, for all 8 tops, reference and random configurations (level 6: margin 16, total 24);
 4. the representative of class (i) is a node mu^7 of type B; classes (i) to (iv) at level 7 by the 2,688 pattern maps lifted to G_7;
 5. Lemma INF: restriction of every level-7 node of type B / twisted to T_g, g outside the span, transported to level 6, equals my level-6 node
    of the image configuration with the same (s, t0, t1, united / split);
 6. exact H_7 of some completions (attainment of 2394945/508; bounds of Proposition AV; Lemma AVG on examples);
 7. the constants."""
import sys, random, itertools, collections
from fractions import Fraction as Fr
import numpy as np
W = "/home/factory-user/v2work/"; sys.path.insert(0, W + "l7"); sys.path.insert(0, W)
from nodes_d import *
random.seed(77)
def line2str(line):
    t = line.split(); return canon_str("".join("." if x == "-1" else DIG[int(x)] for x in t[1:]))
# ---------------------------------------------------------------- 1
ref6 = {}
for (su, sv) in ((1, 0), (0, 1), (1, 1)):
    for i0 in range(8):
        for i1 in range(8):
            for un in (True, False): ref6[canon(6, node_B(6, 0, 1, 2, 4, su, sv, tops[i0], tops[i1], un))] = (su + 2 * sv, i0, i1, un)
old = set(line2str(l) for l in open(W + "d6v10/typeB_universal.txt") if l.strip())
print(f"1. level 6, type B, reference configuration: {len(ref6)} nodes from nodes_d.py; equal as a set to the 384 nodes verified before: {set(ref6) == old}")
tw6 = {}
for i0 in range(8):
    for i1 in range(8):
        for un in (True, False): tw6[canon(6, node_T(6, 1, 2, 4, 8, 0, tops[i0], tops[i1], un))] = (i0, i1, un)
oldt = set(line2str(l) for l in open(W + "l7/level7-w2/level6/twisted_nodes.txt") if l.strip())
import glob
oldt2 = set()
for fn in glob.glob(W + "twisted/twisted_trees/*.txt"):
    for line in open(fn):
        if line.startswith("blk "): oldt2.add(canon_str(line.split()[1])); break
print(f"   level 6, twisted, reference configuration: {len(tw6)} nodes; equal to the roots of the 128 tree files verified before: {set(tw6) == oldt2}; equal to twisted_nodes.txt of the zip (data): {set(tw6) == oldt}")
# ---------------------------------------------------------------- 2
def stats(d, asg):
    pl = set(a for a, b in asg); assert all((a, 0) in asg and (a, 1) in asg for a in pl)
    assert all(asg[(a, 0)] != asg[(a, 1)] for a in pl), "placed pair"
    return len(pl), (1 << d) - 1 - len(pl), len(set(asg.values()))
B7 = {}; cnt = collections.Counter()
for (su, sv) in ((1, 0), (0, 1), (1, 1)):
    for i0 in range(8):
        for i1 in range(8):
            for un in (True, False):
                a = node_B(7, 0, 1, 2, 4, su, sv, tops[i0], tops[i1], un); cnt[stats(7, a)] += 1; B7[(su + 2 * sv, i0, i1, un)] = canon(7, a)
print(f"2. level 7, type B: {len(set(B7.values()))} different nodes; (placed directions, free directions, blocks): {dict(cnt)}")
T7 = {}; cnt = collections.Counter()
for i0 in range(8):
    for i1 in range(8):
        for un in (True, False):
            a = node_T(7, 1, 2, 4, 8, 0, tops[i0], tops[i1], un); cnt[stats(7, a)] += 1; T7[(i0, i1, un)] = canon(7, a)
print(f"   level 7, twisted: {len(set(T7.values()))} different nodes; (placed directions, free directions, blocks): {dict(cnt)}")
# ---------------------------------------------------------------- 3
CHI = {}
def chi(d):
    if d not in CHI:
        n = 1 << d; CHI[d] = np.array([[-1 if par(a & x) else 1 for x in range(n)] for a in range(n)], dtype=np.int32)
    return CHI[d]
def check_R2(d, asg, p, u, v):
    n = 1 << d; X = chi(d); ids = sorted(set(asg.values())); assert len(ids) == 3
    placed = sorted(set(a for a, b in asg)); assert all((a, 0) in asg and (a, 1) in asg for a in placed)
    assert all((par(a & u), par(a & v)) != (0, 0) for a in placed)
    c = sum(1 for a in range(1, n) if (par(a & u), par(a & v)) != (0, 0) and a not in placed)
    bf = {i: np.zeros(n, dtype=np.int32) for i in ids}
    for (a, b), blk in asg.items(): bf[blk] += (1 if b == 1 else -1) * X[a]
    plane = [p, p ^ u, p ^ v, p ^ u ^ v]; off = np.ones(n, dtype=bool); off[plane] = False
    ok = True; Ms = []
    for z in range(1, 7):
        P = sum(bf[ids[i]] for i in range(3) if (z >> i) & 1); M = int(P[plane].max()); Ms.append(M)
        if int(P[off].max()) > M - n // 4: ok = False
    P7 = bf[ids[0]] + bf[ids[1]] + bf[ids[2]]
    return ok and not P7.any(), tuple(sorted(Ms)), c, len(placed), Fr(sum(Ms), 8) + Fr(c, 2)
def rand_indep(d, k):
    while True:
        vs = [random.randrange(1, 1 << d) for _ in range(k)]
        if rank(vs) == k: return vs
for d in (6, 7):
    res = collections.Counter(); nn = 0
    cfgs = [("A", 0, 1, 2, 4, 8), ("B", 0, 1, 2, 4, 4 ^ 1), ("B", 0, 1, 2, 4, 4 ^ 2), ("B", 0, 1, 2, 4, 4 ^ 3)]
    for _ in range(100):
        u, v, w0, w1 = rand_indep(d, 4); cfgs.append(("A", random.randrange(1 << d), u, v, w0, w1))
        for s in (u, v, u ^ v): cfgs.append(("B", random.randrange(1 << d), u, v, w0, w0 ^ s))
    for (ty, p, u, v, w0, w1) in cfgs:
        for t in tops:
            r = check_R2(d, node_mu(d, p, u, v, w0, w1, t), p, u, v); res[(ty,) + r] += 1; nn += 1
    print(f"3. Lemma R2 at level {d}: margin {(1 << d) // 4}; {len(cfgs)} configurations (4 reference, {len(cfgs) - 4} random) x 8 tops = {nn} nodes")
    for k, v in sorted(res.items()): print(f"   type {k[0]}: (R2) and P_111 = 0: {k[1]}; sorted M_z {k[2]}; free class directions c = {k[3]}; placed {k[4]}; sum M_z/8 + c/2 = {k[5]}: {v} nodes")
# ---------------------------------------------------------------- 4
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
    return t
def apply(d, cstr, B, l, eps):
    t = Bmap(B); n = 1 << d; out = ["."] * (2 * (n - 1))
    for a in range(1, n):
        a2 = t[a & 7] | (a & ~7 & (n - 1))
        for b in (0, 1): out[2 * (a2 - 1) + (b ^ par((a & 7) & l) ^ eps)] = cstr[2 * (a - 1) + b]
    return canon_str("".join(out))
# the lifted maps are elements of G_7: additive and bijective on the directions
okg = True
for B in GL:
    t = Bmap(B); A = lambda a: t[a & 7] | (a & 120)
    img = [A(a) for a in range(128)]
    if sorted(img) != list(range(128)) or any(img[a ^ c] != img[a] ^ img[c] for a in (1, 2, 4, 8, 16, 32, 64, 3, 5, 77) for c in range(128)): okg = False
print(f"4. the 2,688 pattern maps (a,b) -> (B(a&7) | (a & 120), b + l.(a&7) + eps) at level 7: linear part additive and bijective for all 168 B: {okg}")
t0 = tops[0]
mu7 = canon(7, node_mu(7, 0, 1, 2, 4, 4 ^ 1, t0)); nb7 = B7[(1, 0, 0, True)]
print(f"   node mu^7 of type B (s = u, top 0) equals nu^7_B(top 0, top 0, united): {mu7 == nb7}")
r = check_R2(7, node_mu(7, 0, 1, 2, 4, 5, t0), 0, 1, 2)
print(f"   Theorem R_7 on it: (R2_7) {r[0]}, M_z {r[1]}, c = {r[2]}, total {r[4]}; bound 3360 + (3360/127)(48 + 31(h - 1/4)): h = 17/48: {3360 + Fr(3360, 127) * (r[4] + 31 * (Fr(17, 48) - Fr(1, 4)))}; h = 1401/3968: {3360 + Fr(3360, 127) * (r[4] + 31 * (Fr(1401, 3968) - Fr(1, 4)))}")
def classes_at(d, nodes):          # nodes: dict key -> string ; classes by orbits of the representatives
    inv = {s: k for k, s in nodes.items()}
    reps = {"(i)": (1, 0, 0, True)}
    # (ii): split with t0 = t1; (iii): united, other pairs; (iv): split, other pairs -- representatives = the nodes with the indices of the verified level-6 representatives
    return inv
rep6 = [line2str(l) for l in open(W + "l7/level7-w2/level6/typeB_orbit_reps.txt") if l.strip()]
myrep_ii = open(W + "r3_rep_ii.txt").read().strip()
print(f"   level-6 representatives of the zip (data): all four among my 384 nodes: {[x in ref6 for x in rep6]}; indices (s, t0, t1, united): {[ref6.get(x) for x in rep6]}; line 2 equals the root of the class (ii) tree I verified at 4725: {rep6[1] == myrep_ii}")
repkeys = [ref6[x] for x in rep6]
inv6 = {v: k for k, v in ref6.items()}
cls6 = {}; cls7 = {}
for ci, key in enumerate(repkeys):
    o6 = set(); o7 = set()
    for B in GL:
        for l in range(8):
            for eps in (0, 1):
                o6.add(apply(6, inv6[key], B, l, eps)); o7.add(apply(7, B7[key], B, l, eps))
    for k, s in inv6.items():
        if s in o6: assert k not in cls6; cls6[k] = ci
    for k, s in B7.items():
        if s in o7: assert k not in cls7; cls7[k] = ci
    print(f"   class {('(i)', '(ii)', '(iii)', '(iv)')[ci]}: representative {key}; orbit under the 2,688 maps: {len(o6)} nodes at level 6, {len(o7)} at level 7; of the 384 nodes: {sum(1 for k in cls6 if cls6[k] == ci)} at level 6, {sum(1 for k in cls7 if cls7[k] == ci)} at level 7")
print(f"   every one of the 384 index tuples classified at both levels: {len(cls6) == 384 and len(cls7) == 384}; the class of (s, t0, t1, united) is the same at level 6 and level 7 for all 384: {cls6 == cls7}")
print(f"   class (i) = images of mu^7 of type B: {sum(1 for k in cls7 if cls7[k] == 0)} nodes, all united: {all(k[3] for k in cls7 if cls7[k] == 0)}, contains all united nodes with t0 = t1: {all(cls7[k] == 0 for k in cls7 if k[3] and k[1] == k[2])}")
# ---------------------------------------------------------------- 5
def make_L(d, g):
    basis = [g]
    for j in range(d):
        if len(basis) == d: break
        if rank(basis + [1 << j]) == len(basis) + 1: basis.append(1 << j)
    assert len(basis) == d
    Lp = {}
    for cmb in range(1 << d):
        x = 0
        for i in range(d):
            if (cmb >> i) & 1: x ^= basis[i]
        Lp[x] = cmb >> 1                       # drop the coefficient of g
    assert len(Lp) == 1 << d
    def pull(a6):                              # functional of level d-1 -> functional of level d that vanishes at g
        a = 0
        for j in range(d):
            if par(a6 & Lp[1 << j]): a |= 1 << j
        return a
    return Lp, pull
def restrict(d, asg, g):
    Lp, pull = make_L(d, g); out = {}
    for a6 in range(1, 1 << (d - 1)):
        a = pull(a6); assert a and par(a & g) == 0
        for b in (0, 1):
            if (a, b) in asg: out[(a6, b)] = asg[(a, b)]
    return Lp, out
def inf_B(p, u, v, w0, tag):
    S3 = span([u, v, w0]); gs = [g for g in range(1, 128) if g not in S3]; bad = 0; n = 0; cl = collections.Counter()
    for (su, sv) in ((1, 0), (0, 1), (1, 1)):
        for i0 in range(8):
            for i1 in range(8):
                for un in (True, False):
                    a7 = node_B(7, p, u, v, w0, su, sv, tops[i0], tops[i1], un)
                    for g in gs:
                        Lp, r = restrict(7, a7, g)
                        a6 = node_B(6, Lp[p], Lp[u], Lp[v], Lp[w0], su, sv, tops[i0], tops[i1], un)
                        n += 1
                        if canon(6, r) != canon(6, a6) or len(set(r.values())) != len(set(a7.values())): bad += 1
    print(f"5. Lemma INF, type B, {tag}: 384 nodes x {len(gs)} normals outside <u,v,w0> = {n} restrictions; not equal to the level-6 node nu_B(t0,t1,chi) of the image configuration: {bad}")
def inf_T(w0, w1, d0, d1, p, tag):
    S4 = span([w0, w1, d0, d1]); gs = [g for g in range(1, 128) if g not in S4]; bad = 0; n = 0
    for i0 in range(8):
        for i1 in range(8):
            for un in (True, False):
                a7 = node_T(7, w0, w1, d0, d1, p, tops[i0], tops[i1], un)
                for g in gs:
                    Lp, r = restrict(7, a7, g)
                    a6 = node_T(6, Lp[w0], Lp[w1], Lp[d0], Lp[d1], Lp[p], tops[i0], tops[i1], un)
                    n += 1
                    if canon(6, r) != canon(6, a6) or len(set(r.values())) != len(set(a7.values())): bad += 1
    print(f"   Lemma INF, twisted, {tag}: 128 nodes x {len(gs)} normals outside <w0,w1,d0,d1> = {n} restrictions; not equal to the level-6 node nu_T(t0,t1,chi) of the image configuration: {bad}")
inf_B(0, 1, 2, 4, "reference configuration")
u, v, w0 = rand_indep(7, 3); p = random.randrange(128)
inf_B(p, u, v, w0, f"random configuration p={p}, u={u}, v={v}, w0={w0}")
inf_T(1, 2, 4, 8, 0, "reference configuration")
a, b, c, e = rand_indep(7, 4); p = random.randrange(128)
inf_T(a, b, c, e, p, f"random configuration w0={a}, w1={b}, d0={c}, d1={e}, p={p}")
# the two members: the restriction of the node to T_w0 and T_w1 has all 96 class labels of the projected plane in three blocks
def member_ok(asg, w, pl):
    Lp, r = restrict(7, asg, w); p6, u6, v6 = Lp[pl[0]], Lp[pl[1]], Lp[pl[2]]
    cl = [a for a in range(1, 64) if (par(a & u6), par(a & v6)) != (0, 0)]
    if not all((a, b) in r for a in cl for b in (0, 1)): return False
    blk = collections.defaultdict(set)
    for a in cl:
        for b in (0, 1): blk[r[(a, b)]].add((par(a & u6), par(a & v6), par(a & p6) ^ b))
    return len(blk) == 3 and sorted(sorted(x) for x in blk.values()) in [sorted(sorted(pr) for pr in t) for t in tops]
okm = all(member_ok(node_B(7, 0, 1, 2, 4, su, sv, tops[i0], tops[i1], un), w, (0, 1, 2)) for (su, sv) in ((1, 0), (0, 1), (1, 1)) for i0 in range(8) for i1 in range(8) for un in (True, False) for w in (4, 4 ^ (su * 1) ^ (sv * 2)))
# twisted: side 0 plane of F_2^7/<w0> has directions (w1, d0), side 1 (w0, d1)
okt = all(member_ok(node_T(7, 1, 2, 4, 8, 0, tops[i0], tops[i1], un), w, pl) for i0 in range(8) for i1 in range(8) for un in (True, False) for (w, pl) in ((1, (0, 2, 4)), (2, (0, 1, 8))))
print(f"   the restrictions of every level-7 node to T_w0 and T_w1 contain all 96 class labels of the projected plane in three blocks according to a top: type B {okm}, twisted {okt}")
# ---------------------------------------------------------------- 6
def Emax(d, blocks):
    n = 1 << d; X = chi(d); ids = sorted(set(blocks)); k = len(ids); bf = np.zeros((k, n), dtype=np.int64)
    for a in range(1, n):
        for b in (0, 1): bf[ids.index(blocks[2 * (a - 1) + b])] += (1 if b else -1) * X[a]
    cur = np.zeros(n, dtype=np.int64); tot = 0; g = 0
    for y in range(1, 1 << k):
        low = (y & -y).bit_length() - 1; g ^= 1 << low
        cur = cur + bf[low] if (g >> low) & 1 else cur - bf[low]
        tot += int(cur.max())
    return Fr(tot, 1 << k)                    # the empty pattern contributes 0
def H(d, blocks): return 3360 + Fr(13440, 4 * ((1 << d) - 1)) * Emax(d, blocks)
def restr_blocks(d, blocks, g):
    Lp, pull = make_L(d, g); out = []
    for a6 in range(1, 1 << (d - 1)):
        a = pull(a6)
        for b in (0, 1): out.append(blocks[2 * (a - 1) + b])
    return out
import lib, cert_tests as ct
rows = [l.split()[0] for l in open(W + "lists/f4735b/d5list_tau9395193_1984_run1_runner11/orbits5.txt") if l.strip() and not l.startswith("#")][:400]
vals = lib.evaluate(5, [ct.s2p(s) for s in rows], restr=False)
opt = [ct.s2p(s) for s, vv in zip(rows, vals) if vv.H == Fr(147105, 31)]
P5 = opt[0]; assert H(5, P5) == Fr(147105, 31)
asg = node_mu(7, 0, 1, 2, 4, 8, tops[3]); full = {}
for a in range(1, 128):
    for b in (0, 1):
        if (par(a & 1), par(a & 2)) != (0, 0): full[(a, b)] = [i for i, pr in enumerate(tops[3]) if (par(a & 1), par(a & 2), b) in pr][0]
        else: full[(a, b)] = 3 + P5[2 * ((a >> 2) - 1) + b]
blocks = [full[(a, b)] for a in range(1, 128) for b in (0, 1)]
h7 = H(7, blocks)
print(f"6. level-7 partition that is 2-blind with a top, residual = a level-5 optimum ({len(set(P5))} blocks, 13440 H_5 = 147105/31): 13440 H_7 = {h7} = {float(h7):.6f}; equal to 2394945/508: {h7 == Fr(2394945, 508)}")
# random completions of the class nodes: exact H_7 against the bounds of Proposition AV; Lemma AVG on the first of each kind
def complete(d, asg, extra):
    names = sorted(set(asg.values()), key=str); k = len(names); out = []
    for a in range(1, 1 << d):
        for b in (0, 1):
            if (a, b) in asg: out.append(names.index(asg[(a, b)]))
            else:
                while True:
                    x = random.randrange(k + extra)
                    if b == 1 and out[-1] == x and (a, 0) not in asg: continue
                    out.append(x); break
    return out
bndB = Fr(599302, 127); bndT = Fr(599074, 127); mxB = Fr(0); mxT = Fr(0); viol = 0; n = 0
keysB = [k for k in B7 if cls7[k] != 0]
for it in range(24):
    k = random.choice(keysB); su, sv = k[0] & 1, k[0] >> 1
    bl = complete(7, node_B(7, 0, 1, 2, 4, su, sv, tops[k[1]], tops[k[2]], k[3]), random.choice([0, 1, 3])); h = H(7, bl); mxB = max(mxB, h); n += 1
    if h > bndB: viol += 1
    if it == 0:
        avg = sum(H(6, restr_blocks(7, bl, g)) for g in range(1, 128)) / 127
        print(f"   Lemma AVG on a random completion of a node of type B: 13440 H_7 = {float(h):.4f} <= average of 13440 H_6 over the 127 hyperplanes = {float(avg):.4f}: {h <= avg}")
for it in range(24):
    i0, i1, un = random.randrange(8), random.randrange(8), random.choice([True, False])
    bl = complete(7, node_T(7, 1, 2, 4, 8, 0, tops[i0], tops[i1], un), random.choice([0, 1, 3])); h = H(7, bl); mxT = max(mxT, h); n += 1
    if h > bndT: viol += 1
    if it == 0:
        avg = sum(H(6, restr_blocks(7, bl, g)) for g in range(1, 128)) / 127
        print(f"   Lemma AVG on a random completion of a twisted node: 13440 H_7 = {float(h):.4f} <= average = {float(avg):.4f}: {h <= avg}")
print(f"   exact 13440 H_7 of {n} random completions: type B, classes (ii) to (iv): largest {float(mxB):.4f} (bound 599302/127 = {float(bndB):.4f}); twisted: largest {float(mxT):.4f} (bound 599074/127 = {float(bndT):.4f}); violations {viol}")
# ---------------------------------------------------------------- 7
print("7. constants:")
for nm, c6 in (("c6 = 4760", Fr(4760)), ("c6 = 147105/31", Fr(147105, 31))):
    a = (120 * Fr(47171, 10) + 2 * 4725 + 5 * c6) / 127; b = (112 * 4712 + 2 * 4725 + 13 * c6) / 127
    print(f"   {nm}: AV (a) (120*47171/10 + 2*4725 + 5 c6)/127 = {a} = {float(a):.4f}; AV (b) (112*4712 + 2*4725 + 13 c6)/127 = {b} = {float(b):.4f}")
for nm, h in (("h = 17/48", Fr(17, 48)), ("h = 1401/3968", Fr(1401, 3968))):
    r1 = 3360 + Fr(3360, 127) * (48 + 31 * (h - Fr(1, 4))); print(f"   {nm}: Corollary R1_7: {r1} = {float(r1):.4f}; crude bound 13440 h = {13440 * h}")
print("   120 + 2 + 5 =", 120 + 2 + 5, "; 112 + 2 + 13 =", 112 + 2 + 13, "; normals outside a 3-dimensional space:", 127 - 7, "; outside a 4-dimensional space:", 127 - 15)
