#!/usr/bin/env python3
"""Independent check of a level-3 root file ("N14 orbit-size 14 block numbers" per line), written on 18 Nov 2026 for the
integer-range audit.  No code of d3table/d3orbits/d3canon/d4bb/d4list is used.
(1) every line: block numbers in order of first occurrence; N14 recomputed from the definition in Python integers
    (N14 = 2^(14-K) * sum over the 2^K sets U of blocks of max_x #{labels of U covering x});
(2) the orbit of every line under G_3 (2,688 maps (a,b) -> (Ma, b + c.a + s)) is enumerated; its size must equal the
    size in the file; N14 recomputed on three further members of each orbit; orbits pairwise disjoint;
(3) per value N14: the sum of the orbit sizes must equal the number of entries with that value in the score table
    (read as unsigned 32-bit integers and compared as Python integers);
(4) for given L: the number of partitions with 15*(82944-N14) < 256*L in the whole table and in the file.
usage: rootcheck3.py rootfile d3_scores.bin L [L ...]"""
import sys, random
import numpy as np
def par(v): return bin(v).count("1") & 1
NL = 14
COV = [[par((l // 2 + 1) & x) ^ (l & 1) for x in range(8)] for l in range(NL)]
def canon(p):
    m = {}; return tuple(m.setdefault(v, len(m)) for v in p)
def evalN(rgs):
    K = max(rgs) + 1; blk = [[0] * 8 for _ in range(K)]
    for l, b in enumerate(rgs):
        for x in range(8): blk[b][x] += COV[l][x]
    c = [0] * 8; tot = 0; g = 0
    for i in range(1, 1 << K):
        bit = (i & -i).bit_length() - 1; g ^= 1 << bit
        if g >> bit & 1: c = [u + v for u, v in zip(c, blk[bit])]
        else: c = [u - v for u, v in zip(c, blk[bit])]
        tot += max(c)
    assert K <= 14 and (tot << 14) % (1 << K) == 0
    return (tot << 14) >> K
# the group
perms = []
for u1 in range(1, 8):
    for u2 in range(1, 8):
        for u4 in range(1, 8):
            img = [0] * 8
            for a in range(8): img[a] = (u1 if a & 1 else 0) ^ (u2 if a & 2 else 0) ^ (u4 if a & 4 else 0)
            if len(set(img)) != 8: continue
            for c in range(8):
                for s in range(2):
                    perms.append([2 * (img[l // 2 + 1] - 1) + ((l & 1) ^ par((l // 2 + 1) & c) ^ s) for l in range(NL)])
assert len(perms) == 2688 and all(sorted(p) == list(range(NL)) for p in perms)
rng = random.Random(1)
lines = [l.split() for l in open(sys.argv[1]) if l.strip()]
if not lines: sys.exit("REFUSED: the root file has no line")
bad = 0; seen = {}; level = {}; total = 0
for no, t in enumerate(lines):
    if len(t) != 16: bad += 1; print("BAD LINE", no + 1); continue
    N, sz = int(t[0]), int(t[1]); rgs = tuple(int(v) for v in t[2:])
    if rgs != canon(rgs): bad += 1; print("NOT IN ORDER OF FIRST OCCURRENCE", no + 1)
    if evalN(rgs) != N: bad += 1; print("VALUE DIFFERS", no + 1, N, evalN(rgs))
    orb = set()
    for p in perms:
        q = [0] * NL
        for i in range(NL): q[p[i]] = rgs[i]
        orb.add(canon(q))
    if len(orb) != sz: bad += 1; print("ORBIT SIZE DIFFERS", no + 1, sz, len(orb))
    for q in rng.sample(sorted(orb), min(3, len(orb))):
        if evalN(q) != N: bad += 1; print("VALUE NOT INVARIANT", no + 1)
    key = min(orb)
    if key in seen: bad += 1; print("SAME ORBIT TWICE: lines", seen[key] + 1, no + 1)
    seen[key] = no; level[N] = level.get(N, 0) + len(orb); total += len(orb)
print(f"{sys.argv[1]}: lines {len(lines)}, distinct orbits {len(seen)}, partitions {total}, smallest value {min(level)}, largest {max(level)}")
import os
if os.path.getsize(sys.argv[2]) != 4 * 190899322: sys.exit("REFUSED: the score table does not have 4 x 190,899,322 bytes (190,899,322 = Bell(14) partitions of the 14 labels)")
sc = np.fromfile(sys.argv[2], dtype="<u4")
print("table entries:", int(sc.size), "; largest entry:", int(sc.max()))
vals, cnts = np.unique(sc[sc >= np.uint32(min(level))], return_counts=True)
tab = {int(v): int(c) for v, c in zip(vals, cnts)}
if tab != level: bad += 1; print("LEVEL COUNTS DIFFER", sorted(tab.items()), sorted(level.items()))
else: print("per value, number of partitions in the table = sum of orbit sizes in the file:", ", ".join(f"{v}: {c}" for v, c in sorted(level.items(), reverse=True)))
for L in sys.argv[3:]:
    L = int(L)
    thr = (15 * 82944 - 256 * L) // 15 + 1        # smallest N14 with 15*(82944-N14) < 256*L (Python integers)
    assert 15 * (82944 - thr) < 256 * L <= 15 * (82944 - (thr - 1)) and 0 < thr < 2**32
    need = int(np.count_nonzero(sc >= np.uint32(thr)))                      # over the whole table
    have = sum(c for v, c in level.items() if 15 * (82944 - v) < 256 * L)   # over the file
    nroots = sum(1 for t in lines if 15 * (82944 - int(t[0])) < 256 * L)
    print(f"L = {L}: partitions with 15*(82944-N14) < 256*L, that is N14 >= {thr}: {need} in the whole table, {have} in the file, on {nroots} lines" + ("" if need == have else "  <-- FILE INCOMPLETE FOR THIS L"))
    if need != have: bad += 1
print("RESULT:", f"all checks passed ({len(lines)} lines, {total} partitions, {len(sys.argv) - 3} values of L)" if bad == 0 else f"{bad} PROBLEMS")
sys.exit(0 if bad == 0 else 1)
