#!/usr/bin/env python3
"""Independent exact evaluation of the complete partitions that an hsearch run scored (files written with -leaves).
For every distinct partition: exact h_5 = 13440 H_5 (must equal the engine's total), exact omega_5 (the engine's size
bound must not exceed it), K = h_5 - ((Gamma-224)/31) omega_5.  Prints the number of partitions, the largest h_5, the
largest upper bound and the largest K.
usage: leafcheck.py tauNum tauDen gammaNum gammaDen leaf-files...  [--lazy]  [--found found-files...]
Threshold run (no --found): checks that no K exceeds tau.
List run (--found, must be the last option): the set of partitions of the leaf files with exact K > tau must be equal to
the set of partitions in the found files (lines "total K labels..."); prints the levels (h_5, omega_5, K) of that set.
--lazy: exact omega_5 only where it is needed: for every partition whose upper bound h_5 - kappa*sizebound is above tau,
and below that in decreasing order of the upper bound until it is at or below the largest exact K (<= tau) seen."""
import sys
from fractions import Fraction as Fr
import numpy as np
def par(v): return bin(v).count("1") & 1
cov = np.array([[par((l // 2 + 1) & x) ^ (l & 1) for x in range(32)] for l in range(62)], dtype=np.float32)
hyp = [[l for l in range(62) if par((l // 2 + 1) & t) == 0] for t in range(1, 32)]
def keepmat(asg, k): return ((np.arange(1 << k)[:, None] >> np.array(asg)[None, :]) & 1).astype(np.float32)
def exact_total(asg, k): return int(np.rint((keepmat(asg, k) @ cov).max(1).astype(np.float64).sum()))
def norm(asg):
    """block numbers in the order of first occurrence (the numbering of the blocks has no meaning)"""
    m = {}; return tuple(m.setdefault(v, len(m)) for v in asg)
def exact_omega_sum(asg, k):
    keep = keepmat(asg, k); osc = None
    for ls in hyp:
        c = keep[:, ls] @ cov[ls]; o = c.max(1) - c.min(1); osc = o if osc is None else np.minimum(osc, o)
    return int(np.rint(osc.astype(np.float64).sum()))
if __name__ == "__main__":
    av = sys.argv[1:]; found_files = None
    if '--found' in av: i = av.index('--found'); found_files = av[i + 1:]; av = av[:i]
    args = [a for a in av if not a.startswith('--')]; lazy = '--lazy' in av
    tau = Fr(int(args[0]), int(args[1])); G = Fr(int(args[2]), int(args[3])); kappa = (G - 224) / 31
    lines = 0; leaves = {}; bad_lines = 0
    for fn in args[4:]:
        for line in open(fn):
            t = line.split()
            if len(t) != 65: sys.exit("bad line in " + fn)
            lines += 1; asg = tuple(int(v) for v in t[3:]); key = norm(asg); rec = (int(t[0]), int(t[1]), int(t[2]))
            if max(asg) + 1 != rec[1]: bad_lines += 1
            if leaves.setdefault(key, rec) != rec: bad_lines += 1
    bad = bad_lines; recs = []
    if bad_lines: print("LINES WITH A WRONG BLOCK COUNT OR WITH DATA THAT DIFFER FROM AN EARLIER LINE OF THE SAME PARTITION:", bad_lines)
    for asg, (tot, k, S) in leaves.items():
        if max(asg) + 1 != k or any(asg[2 * a] == asg[2 * a + 1] for a in range(31)): bad += 1; print("MALFORMED LEAF", asg)
        et = exact_total(asg, k)
        if et != tot: bad += 1; print("TOTAL DIFFERS", asg, tot, et)
        h = Fr(13440 * et, 62 << k); recs.append((h - kappa * Fr(S, 1 << k), h, asg, k, S))
    recs.sort(key=lambda r: r[0], reverse=True)
    best = None; below = None; nex = 0; maxh = max((r[1] for r in recs), default=None); above = {}
    for U, h, asg, k, S in recs:
        if lazy and U <= tau and below is not None and U <= below[0]: break
        Sx = exact_omega_sum(asg, k); nex += 1
        if Sx < S: bad += 1; print("SIZE BOUND ABOVE EXACT OMEGA", asg, S, Sx)
        om = Fr(Sx, 1 << k); K = h - kappa * om
        if K > U: bad += 1
        if best is None or K > best[0]: best = (K, h, om, k, asg)
        if K > tau: above[asg] = (h, om, K)
        elif below is None or K > below[0]: below = (K, h, om, k, asg)
    print(f"lines {lines}, distinct complete partitions {len(leaves)}; exact omega_5 computed for {nex}{' (lazy mode)' if lazy else ''}")
    if recs:
        print(f"largest h_5 among them: {maxh} = {float(maxh):.6f}; largest upper bound h_5 - kappa*sizebound: {recs[0][0]} = {float(recs[0][0]):.6f}")
        K, h, om, k, asg = best
        print(f"largest K = h_5 - ({kappa}) omega_5 among them: {K} = {float(K):.6f}  (h_5 = {h} = {float(h):.6f}, omega_5 = {om}, {k} blocks)")
        print("attained by:", " ".join(map(str, asg)))
        if below is not None: print(f"largest K at or below tau among them: {below[0]} = {float(below[0]):.6f}  (h_5 = {float(below[1]):.6f}, omega_5 = {below[2]})")
    print(f"partitions with exact K > tau = {tau} = {float(tau):.6f}: {len(above)}")
    if found_files is None:
        if above: bad += 1; print("A PARTITION WITH K ABOVE TAU")
        print("RESULT:", f"all engine totals equal the independent exact values; no partition with K > {tau}" if bad == 0 else f"{bad} PROBLEMS")
    else:
        fl = 0; fset = {}
        for fn in found_files:
            for line in open(fn):
                t = line.split()
                if len(t) != 64: sys.exit("bad line in " + fn)
                fl += 1; fset[norm(tuple(int(v) for v in t[2:]))] = (int(t[0]), int(t[1]))
        same = set(fset) == set(above)
        if not same: bad += 1
        for asg, (tot, k) in fset.items():
            if asg in leaves and leaves[asg][:2] != (tot, k): bad += 1; print("FOUND LINE DIFFERS FROM LEAF LINE", asg)
        print(f"found files: {fl} lines, {len(fset)} distinct partitions; in the found files but not above tau by the exact evaluation (or not in the leaf files): {len(set(fset) - set(above))}; above tau but not in the found files: {len(set(above) - set(fset))}")
        lev = {}
        for v in above.values(): lev[v] = lev.get(v, 0) + 1
        for (h, om, K), c in sorted(lev.items(), key=lambda x: -x[0][2]): print(f"  K = {K} = {float(K):.6f}, h_5 = {h} = {float(h):.6f}, omega_5 = {om}: {c} reported partitions")
        print("RESULT:", f"all engine totals equal the independent exact values; the found files contain exactly the scored partitions with K > {tau}" if bad == 0 else f"{bad} PROBLEMS")
    sys.exit(0 if bad == 0 else 1)
