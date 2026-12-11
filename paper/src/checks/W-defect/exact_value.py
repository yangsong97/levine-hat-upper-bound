#!/usr/bin/env python3
"""Exact value 13440 H_6 of the partition of bigW_stream.txt, from the definition (reductions agent, 18 Nov 2026)."""
import sys
from fractions import Fraction as Fr
def par(v): return bin(v).count('1') & 1
blk = [l.split()[1] for l in open(sys.argv[1]) if l.startswith('blk ')][0]
n = len(blk); M = n // 2 + 1; assert n == 126 and '.' not in blk
names = sorted(set(blk)); K = len(names)
cov = [[0] * M for _ in names]
for a in range(1, M):
    for b in (0, 1):
        i = names.index(blk[2 * (a - 1) + b])
        for x in range(M):
            if (par(a & x) + b) & 1: cov[i][x] += 1          # the label (a,b) covers x iff a.x + b is odd
s = 0
for S in range(1 << K):
    s += max(sum(cov[i][x] for i in range(K) if S >> i & 1) for x in range(M))
v = Fr(13440 * s, (1 << K) * n)
pairs = sum(1 for a in range(1, M) if blk[2 * (a - 1)] == blk[2 * (a - 1) + 1])
print(f"{sys.argv[1]}: {n} labels, {K} blocks, directions with both labels in one block: {pairs}; 13440 H_6 = {v} = {float(v):.6f}")
