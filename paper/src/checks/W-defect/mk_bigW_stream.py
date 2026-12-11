#!/usr/bin/env python3
"""Review experiment (Assumption G.25, limits of the checkers): a one-entry stream with a very large W for a complete partition of level 6
with two blocks.  The true value 13440 H_6 is computed here exactly.  Output: the stream on stdout, the true value on stderr."""
import random, sys
from fractions import Fraction as Fr
def par(v): return bin(v).count('1') & 1
rng = random.Random(3)
while True:
    blk = []
    for a in range(1, 64):
        if rng.random() < 0.5: blk += ['0', '1']      # (a,0) in block 0, (a,1) in block 1
        else: blk += ['1', '0']
    blk[0] = '0'; blk[1] = '1'                         # canonical names
    P1 = [0] * 64
    for a in range(1, 64):
        for b in (0, 1):
            if blk[2 * (a - 1) + b] == '0':
                for x in range(64): P1[x] += (1 if b == 1 else -1) * (-1 if par(a & x) else 1)
    S = max(P1) + max(-v for v in P1)                  # sum over z of P*_z (z = 00 and 11 give 0)
    if 32 <= S < 64: break
true = 3360 + Fr(160, 3) * Fr(S, 4)
sys.stderr.write(f"sumPstar = {S}; true 13440 H_6 = {true} = {float(true):.4f}\n")
print("NODE 1")
print("blk " + ''.join(blk))
print("W %d" % (2 ** 57))
