#!/usr/bin/env python3
"""r4_nodes.py -- Verifier 2.  Proposition R4 of reductions/d6-shallow-addenda.md (Section 4.7): the 128 twisted class-only nodes, built from the definition
(reference configuration w0 = 1, w1 = 2, d0 = 4, d1 = 8, p = 0), each checked with my own tree / certificate checker treechk against the author's file
whose root is the node (files of reductions/twisted-nodes-4725.zip used as data).  Exact integers."""
import sys, os, glob, subprocess, re
from fractions import Fraction as Fr
W = "/home/factory-user/v2work/"
DIG = "0123456789abcdefghijklmnopqrstuvwxyz"
def par(v): return bin(v).count("1") & 1
w0, w1, d0, d1, p = 1, 2, 4, 8, 0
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
def canon(asg):
    ids = {}; s = []
    for a in range(1, 64):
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
def blockof(t, c, side, united):
    """block name of the class c under the top t: X_gamma for the class (0,1,gamma) and its partner, Z for the other two"""
    if c[:2] == (0, 1): return ("X", c[2])
    m = partner(t, c)
    if m[:2] == (0, 1): return ("X", m[2])
    return ("Z", 0 if united else side)
def node(t0, t1, united):
    asg = {}
    for a in range(1, 64):
        for b in (0, 1):
            names = set()
            if par(a & w0) == 0 and (par(a & w1), par(a & d0)) != (0, 0):
                names.add(blockof(t0, (par(a & w1), par(a & d0), par(a & p) ^ b), 0, united))
            if par(a & w1) == 0 and (par(a & w0), par(a & d1)) != (0, 0):
                names.add(blockof(t1, (par(a & w0), par(a & d1), par(a & p) ^ b), 1, united))
            assert len(names) <= 1, "the two sides disagree on a common label"
            if names: asg[(a, b)] = names.pop()
    return asg
def even(t):
    return partner(t, (0, 1, 0))[2] == partner(t, (0, 1, 1))[2]
nodes = {}
for i0, t0 in enumerate(tops):
    for i1, t1 in enumerate(tops):
        for un in (True, False):
            a = node(t0, t1, un); c = canon(a)
            assert len(a) == 88 and c not in nodes and len(set(c) - {"."}) == (3 if un else 4)
            assert all(c[2 * (x - 1)] != c[2 * (x - 1) + 1] or c[2 * (x - 1)] == "." for x in range(1, 64))
            nodes[c] = (i0, i1, un, even(t0) and even(t1))
print(f"twisted nodes built from the definition: {len(nodes)} (all different; 44 placed directions, 19 free; 3 blocks united / 4 blocks split; no placed pair)")
print("even tops:", sum(1 for t in tops if even(t)), "of 8")
# author's files: root = first blk
files = {}
for fn in sorted(glob.glob(W + "twisted/twisted_trees/*.txt")):
    with open(fn) as f:
        for line in f:
            if line.startswith("blk "):
                files[canon_str(line.split()[1])] = fn; break
print("files with a root:", len(files), "; every node has a file whose first entry is the node:", set(nodes) <= set(files))
res = {}
for c, info in nodes.items():
    out = subprocess.run([W + "treechk", files[c], c, "4725", "1"], capture_output=True, text=True).stdout
    closed = "root closed: YES" in out
    m = re.search(r"inner nodes (\d+), leaves (\d+)", out); inner, leaves = int(m.group(1)), int(m.group(2))
    m = re.search(r"largest leaf bound = (\d+)/(\d+)", out); bound = Fr(int(m.group(1)), int(m.group(2)))
    res[c] = (closed, inner, leaves, bound)
allclosed = all(r[0] for r in res.values())
print("all 128 nodes closed at 4725 by my checker:", allclosed, "; inner nodes in total", sum(r[1] for r in res.values()), "; leaves in total", sum(r[2] for r in res.values()))
import collections
tab = collections.defaultdict(list)
for c, info in nodes.items(): tab[(info[2], info[3])].append(res[c])
for (un, ev), rs in sorted(tab.items(), key=lambda x: (not x[0][0], x[0][1])):
    print(f"  {'united' if un else 'split'}, t0 and t1 even: {ev}: {len(rs)} nodes; inner nodes per node {sorted(set(r[1] for r in rs))}; leaves per node {sorted(set(r[2] for r in rs))}; largest bound {max(r[3] for r in rs)} = {float(max(r[3] for r in rs)):.4f}; smallest {min(r[3] for r in rs)}")
# negative control: threshold below the largest bound of the tree nodes
worst = max(res.items(), key=lambda kv: kv[1][3])
out = subprocess.run([W + "treechk", files[worst[0]], worst[0], str(worst[1][3].numerator - 1), str(worst[1][3].denominator)], capture_output=True, text=True).stdout
print("control: the node with the largest bound, tau = (its largest leaf bound minus 1 unit of the numerator):", "root closed: YES" in out)
