#!/usr/bin/env python3
"""Reductions agent, 18 Nov 2026.  Own evaluation, from the definition of H_d, of the nodes of Verifier 2's report
verification2/S0-hypothesis-check.md, Section 2.2.  The nodes are built here from their description in words (not read from files);
afterwards they are compared with the files of the zip.  Exact integers / fractions only."""
import sys, numpy as np
from fractions import Fraction as Fr
def par(v): return bin(v).count('1') & 1
def covers(a, b, x): return (par(a & x) + b) & 1          # label (a,b) covers x iff a.x + b is odd
def build(d, singles, z2):
    """blocks as lists of labels; unplaced label (1,1)"""
    M = 1 << d
    X = [(1, 0)] + [(b, 1) for b in range(2, M)]
    Z = [(b, 0) for b in range(2, M, 2)]
    blocks = [X, Z]
    if z2: blocks.append([(b, 0) for b in z2])
    for b in singles: blocks.append([(b, 0)])
    placed = sorted(l for B in blocks for l in B)
    alll = sorted((a, b) for a in range(1, M) for b in (0, 1))
    assert len(placed) == len(set(placed)) and sorted(placed + [(1, 1)]) == alll, "not all labels but (1,1) placed exactly once"
    for B in blocks:                                          # no block holds both labels of a direction
        ds = [a for a, b in B]; assert len(ds) == len(set(ds))
    return blocks
def value(d, blocks):
    """13440 H_d of the partition 'blocks' (list of lists of labels), from the definition: average over all sets of kept blocks of
    the largest number of kept labels that cover one point, divided by n."""
    M = 1 << d; n = 2 * (M - 1); K = len(blocks)
    assert sum(len(B) for B in blocks) == n
    cov = np.zeros((K, M), dtype=np.int32)
    for i, B in enumerate(blocks):
        for (a, b) in B:
            for x in range(M):
                if covers(a, b, x): cov[i, x] += 1
    tot = np.zeros((1, M), dtype=np.int32)
    for i in range(K): tot = np.concatenate([tot, tot + cov[i]], axis=0)      # all 2^K kept sets
    assert tot.shape[0] == 1 << K
    s = int(tot.max(axis=1).astype(np.int64).sum())
    return Fr(13440 * s, (1 << K) * n), s
def run(name, d, singles, z2, fileblocks=None):
    blocks = build(d, singles, z2); k = len(blocks)
    print(f"== {name}: level {d}, {2*((1<<d)-1)} labels, {k} blocks of the node (sizes {[len(B) for B in blocks]}), unplaced label (1,1), partner (1,0) in block X")
    res = []
    for j in range(k + 1):
        P = [list(B) for B in blocks]
        if j < k: P[j].append((1, 1))
        else: P.append([(1, 1)])
        pairfree = all(len({a for a, b in B}) == len(B) for B in P)
        v, s = value(d, P)
        res.append((j, pairfree, v))
        where = "X (block of its partner)" if j == 0 else "Z" if j == 1 else ("a new block" if j == k else f"block {j} ({len(blocks[j])} placed labels)")
        print(f"   (1,1) in {where:34s} pair-free: {'yes' if pairfree else 'NO '}  13440 H_{d} = {v} = {float(v):.6f}")
    assert [r[1] for r in res] == [False] + [True] * k
    withpair = res[0][2]; best = max(r[2] for r in res[1:])
    print(f"   completion with the pair: {withpair};  largest pair-free completion: {best};  difference {withpair - best} = {float(withpair-best):.6f}")
    print(f"   VERDICT: {'the completion with the pair is STRICTLY LARGER than every pair-free completion' if withpair > best else 'no counterexample'}")
    # control of the partition form: moving BOTH labels of direction 1 into two new blocks does not lower H
    P = [list(B) for B in blocks]; P[0] = [l for l in P[0] if l != (1, 0)]; P.append([(1, 0)]); P.append([(1, 1)])
    v2, _ = value(d, P); print(f"   control (partition form): both labels of direction 1 in two new blocks: {v2} = {float(v2):.6f} >= {withpair}: {v2 >= withpair}")
    assert v2 >= withpair
    if fileblocks:
        t = [int(w) for w in open(fileblocks).read().split()]
        mine = [None] * len(t)
        for i, B in enumerate(blocks):
            for (a, b) in B: mine[2 * (a - 1) + b] = i
        mine[1] = -1
        # same partition of the placed labels (block numbers may differ)
        m = {}; ok = len(t) == len(mine)
        for u, w in zip(mine, t):
            if (u == -1) != (w == -1): ok = False
            if u != -1:
                if m.setdefault(u, w) != w: ok = False
        ok = ok and len(set(m.values())) == len(m)
        print(f"   node equals the node of the file {fileblocks.split('/')[-1]} (as a partition of the placed labels): {ok}")
        assert ok
    return withpair, best
Z = '/tmp/s0v2/S0-hypothesis-check/'
r4 = run("level 4 (N_4)", 4, range(3, 16, 2), None, Z + 'design_A_4.txt')
r5 = run("level 5", 5, range(3, 32, 2), None, Z + 'design_A_5.txt')
r6 = run("level 6 (N_6)", 6, range(3, 16, 2), range(17, 64, 2), Z + 'design_B4_6.txt')
r6b = run("level 6, second node", 6, range(3, 32, 2), range(33, 64, 2), Z + 'design_B5_6.txt')
exp = {4: (Fr(18137, 4), Fr(36253, 8)), 5: (Fr(71659035, 15872), Fr(286397895, 63488)), 6: (Fr(4460), Fr(71255, 16)), 7: (Fr(13540, 3), Fr(27655205, 6144))}
for k, r in ((4, r4), (5, r5), (6, r6), (7, r6b)):
    print(("level %d" % k if k < 7 else "level 6, second node"), "equal to the values of the report:", r == exp[k])
    assert r == exp[k]
print("ALL EQUAL")
