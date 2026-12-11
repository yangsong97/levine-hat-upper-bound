#!/usr/bin/env python3
# aB-check.py : small exact checks for Appendix B (inputs at levels 3, 4 and 5).
# Reads only published files of the shared folder, extracted to /tmp/aB (see aB-notes.md, list (e)).
from fractions import Fraction as Fr
from itertools import product
import re, glob, sys

def par(v): return bin(v).count('1') & 1

def H_and_omega(rgs, d):
    """exact H_d and omega_d of a partition given as block string (label index 2(a-1)+b), from the definitions"""
    n = 2*(2**d-1); assert len(rgs) == n
    blk = [int(c, 36) for c in rgs]; K = max(blk)+1
    pts = range(2**d)
    cover = [[(par((i//2+1) & x) ^ (i & 1)) == 1 for x in pts] for i in range(n)]
    # per block: count vector over points, and per hyperplane
    hyps = list(range(1, 2**d))
    bc = [[0]*(2**d) for _ in range(K)]
    bch = [[[0]*(2**d) for _ in hyps] for _ in range(K)]
    for i in range(n):
        a = i//2+1
        for x in pts:
            if cover[i][x]:
                bc[blk[i]][x] += 1
                for hi, w in enumerate(hyps):
                    if par(a & w) == 0: bch[blk[i]][hi][x] += 1
    smax = 0; somin = 0
    for z in range(2**K):
        cnt = [0]*(2**d); ch = [[0]*(2**d) for _ in hyps]
        for k in range(K):
            if z >> k & 1:
                for x in pts: cnt[x] += bc[k][x]
                for hi in range(len(hyps)):
                    row = bch[k][hi]; t = ch[hi]
                    for x in pts: t[x] += row[x]
        smax += max(cnt)
        somin += min(max(t)-min(t) for t in ch)
    return Fr(smax, n*2**K), Fr(somin, 2**K)

print("== 1. constants")
assert Fr(13440, 15*14*2**14) == Fr(1, 256) and Fr(13440, 2*15*14) == 32
assert 15*82944 == 256*4860 and Fr(82944, 14*2**14) == Fr(81, 224)
assert Fr(4788, 13440) == Fr(57, 160) and Fr(4760, 13440) == Fr(17, 48)
assert Fr(448*11475615744, 2**30) == 4788
assert Fr(589, 2) - 224 == 31*Fr(141, 62)
M = Fr(2351283, 496)
assert Fr(147105, 31) - Fr(141, 62)*Fr(17, 8) == M and M/13440 == Fr(783761, 2222080)
assert 4740 < M < 4741 and Fr(18803685, 3968) < M
assert Fr(17, 48) - Fr(44747, 126976) == Fr(671, 380928)
assert 13440*Fr(1, 2*31*30) == Fr(224, 31)   # 13440*beta_5 ; 31*13440*beta_5 = 224
f = Fr(18739679, 3968); assert Fr(585615, 124) - f == Fr(1, 3968)
print("ok")

print("== 2. one optimal partition of level 4 (first line of the list of the cut 4722)")
A = '/tmp/aB/solvers_lists_d4_list_f4720/d4_f4722_orbits.txt'
L = [l.split() for l in open(A)]
h, om = H_and_omega(L[0][4], 4)
print("H_4 =", h, " N4 column gives", Fr(int(L[0][0]), 30*2**30)); assert h == Fr(57, 160) == Fr(int(L[0][0]), 30*2**30)

print("== 3. the list of the cut 4722: counts")
vals = [Fr(448*int(l[0]), 2**30) for l in L]
assert len(L) == 30179 and all(vals[i] >= vals[i+1] for i in range(len(vals)-1))
for c, want in [(Fr(4760), 291), (Fr(4750), 1972), (Fr(4740), 4185), (Fr(4723), 30089), (f, 30090), (Fr(4722), 30179), (Fr(2342783, 496), 29752), (Fr(18803685, 3968), 5362)]:
    got = sum(1 for v in vals if v > c); print("  value >", c, ":", got); assert got == want
assert all(l[4][2*a] != l[4][2*a+1] for l in L for a in range(15)), "pair-free"
assert all(int(l[2])*int(l[3]) == 645120 for l in L)
top = [l for l, v in zip(L, vals) if v == 4788]
print("  orbits at 4788:", len(top), "labelled:", sum(int(l[2]) for l in top), " smallest value:", min(vals), " labelled in all:", sum(int(l[2]) for l in L))
assert len(top) == 11 and sum(int(l[2]) for l in top) == 250880 and min(vals) == Fr(37779, 8)

print("== 4. the 962 orbits of the list run at the floor 4740")
p = '/tmp/aB/solvers_lists_d5list_tau4740_1_f4740_run1_runner3/d5list_tau4740_1_f4740_run1_runner3/orbits5.txt'
rows = [l.split() for l in open(p) if not l.startswith('#')]
Ks = []
for r in rows:
    S5, m, Wt = int(r[1]), int(r[2]), int(r[3])
    Hh = 3360 + Fr(1680*S5, 31*2**m); om = Fr(Wt, 4*2**m); Ks.append((Hh - Fr(141, 62)*om, Hh, om, int(r[5])))
assert len(rows) == 962 and max(k[0] for k in Ks) == M and all(k[0] > 4740 for k in Ks)
print("  orbits:", len(rows), " with K_5 = M:", sum(1 for k in Ks if k[0] == M), " labelled:", sum(k[3] for k in Ks), " smallest K_5:", min(k[0] for k in Ks))
assert sum(1 for k in Ks if k[0] == M) == 58 and sum(k[3] for k in Ks) == 7952824320
first = next(r for r, k in zip(rows, Ks) if k[0] == M)
h5, om5 = H_and_omega(first[0], 5)
print("  representative", first[0], ": 13440 H_5 =", 13440*h5, " omega_5 =", om5, " K_5 =", 13440*h5 - Fr(141, 62)*om5)
assert 13440*h5 == Fr(147105, 31) and om5 == Fr(17, 8)
assert all(first[0][2*a] != first[0][2*a+1] for a in range(31))

print("== 5. threshold run at tau = M: sums over the 16 shard logs of both copies")
for rr in ['runner12', 'runner13']:
    tot = {'rootsDone': 0, 'pairRoots': 0, 'nodes': 0, 'completes': 0, 'above': 0}
    for fn in glob.glob('/tmp/aB/solvers_runs_d5_tau2351283_496_f4740_1_g589_2_v5_%s/*/shard_*.log' % rr):
        s = [l for l in open(fn) if l.startswith('SUMMARY')][-1]
        for k in tot: tot[k] += int(re.search(k + r'=(\d+)', s).group(1))
    print(" ", rr, tot)
    assert tot == {'rootsDone': 4185, 'pairRoots': tot['pairRoots'], 'nodes': 198173366, 'completes': 547940, 'above': 0}

print("== 6. list run at 4740: sums over the 16 shard logs")
tot = {'rootsDone': 0, 'pairRoots': 0, 'nodes': 0, 'completes': 0, 'above': 0}
for fn in glob.glob('/tmp/aB/solvers_runs_d5_tau4740_1_f4740_1_g589_2_list_run1_runner3/*/shard_*.log'):
    s = [l for l in open(fn) if l.startswith('SUMMARY')][-1]
    for k in tot: tot[k] += int(re.search(k + r'=(\d+)', s).group(1))
print(" ", tot); assert tot == {'rootsDone': 4185, 'pairRoots': 25080742, 'nodes': 198270377, 'completes': 647334, 'above': 119610}

print("== 7. oscillation lemma at level 4: exact minimum of osc over the sign patterns with s half-kept directions in a hyperplane")
W = [a for a in range(1, 16) if par(a & 8) == 0]   # T_8 = {1..7}
best = {}
for fpat in product((-1, 0, 1), repeat=7):
    s = sum(1 for v in fpat if v)
    g = [sum(v*(-1)**par(a & x) for v, a in zip(fpat, W)) for x in range(16)]
    o = Fr(max(g)-min(g), 2)
    best[s] = min(best.get(s, o), o)
print("  s -> min osc:", [str(best[s]) for s in range(8)])
assert [best[s] for s in range(8)] == [0, 1, 2, 2, 2, 3, 4, 4] and all(best[s] >= min(s, 2) for s in range(8))

print("== 8. the elements of G_4 that fix every label of T_8 (direct enumeration of the 645,120 elements)")
def lin_maps():
    vecs = range(1, 16)
    for c0 in vecs:
        for c1 in vecs:
            if c1 == c0: continue
            for c2 in vecs:
                if c2 in (c0, c1, c0 ^ c1): continue
                span = {0, c0, c1, c2, c0 ^ c1, c0 ^ c2, c1 ^ c2, c0 ^ c1 ^ c2}
                for c3 in vecs:
                    if c3 in span: continue
                    yield (c0, c1, c2, c3)
def app(Lm, a):
    r = 0
    for i in range(4):
        if a >> i & 1: r ^= Lm[i]
    return r
cnt = 0; ker = []
for Lm in lin_maps():
    cnt += 1
    if not all(app(Lm, a) == a for a in range(1, 8)): continue
    for u in range(16):
        for s in range(2):
            if all((par(u & a) ^ s) == 0 for a in range(1, 8)): ker.append((Lm, u, s))
print("  |GL(4,2)| =", cnt, " |G_4| =", cnt*32, " elements fixing the 14 labels:", len(ker))
assert cnt == 20160 and cnt*32 == 645120 and len(ker) == 16
imgs = set()
for Lm, u, s in ker:
    a2 = app(Lm, 8); b2 = (par(u & 8) ^ s)
    imgs.add((a2, b2))
assert len(imgs) == 16 and all(a >= 8 for a, b in imgs)
print("  images of the label (8,0): 16 different outside labels (simply transitive)")
print("ALL CHECKS PASSED")
