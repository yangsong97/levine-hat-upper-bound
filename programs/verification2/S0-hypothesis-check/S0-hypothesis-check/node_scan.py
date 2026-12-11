#!/usr/bin/env python3
"""node_scan.py -- Verifier 2.  Count, on node files and tree files, the directions of which exactly one label is placed ("half placed") and the
directions whose two labels are placed in one block ("placed pair").  Written for the question of Lemma S0 (the node form of the pair-free
reduction needs a node without half-placed direction and without placed pair).

A node is read from a line in one of two forms:
  (i)  "6 a_0 ... a_125"  (127 integers; a_i = block of the label with index i = 2(a-1)+b, -1 = not placed), anywhere in the line;
  (ii) a word of 126 characters from 0-9, a-z, A-Z and '.', ('.' = not placed).
Every such node of every scanned file is counted (tree files: every entry, i.e. every 'blk' line; index files repeat the nodes of their
node files and are counted too).  Nothing else of the files is used."""
import sys, re, zipfile, os, collections
INT = re.compile(r"(?<![\d-])6((?: -?\d+){126})(?![\d ])|(?<![\d-])6((?: -?\d+){126})\s*$")
WORD = re.compile(r"(?<![0-9a-zA-Z.])[0-9a-zA-Z.]{126}(?![0-9a-zA-Z.])")
def nodes_of_line(line):
    out = []
    for m in re.finditer(r"(?:^|[^\d-])6((?: -?\d+){126})(?!\d)", line):
        v = [int(x) for x in m.group(1).split()]
        if len(v) == 126: out.append([None if x < 0 else x for x in v])
    if not out:
        for m in WORD.finditer(line):
            w = m.group(0)
            if any(c != "." for c in w) and not w.isalpha(): out.append([None if c == "." else c for c in w])
    return out
def stats(v):
    half = pair = free = placed_dir = 0
    for d in range(63):
        a, b = v[2 * d], v[2 * d + 1]
        if a is None and b is None: free += 1
        elif a is None or b is None: half += 1
        else:
            placed_dir += 1
            if a == b: pair += 1
    return half, pair, free, placed_dir, len(set(x for x in v if x is not None))
class Acc:
    def __init__(s): s.n = 0; s.half = collections.Counter(); s.pairnodes = 0; s.blocks = collections.Counter(); s.first = None; s.distinct = set()
    def add(s, v):
        h, p, f, pd, k = stats(v); s.n += 1; s.half[h] += 1; s.pairnodes += p > 0; s.blocks[k] += 1
        if s.first is None: s.first = (h, p, f, pd, k)
        s.distinct.add(tuple(v))
    def line(s):
        if s.n == 0: return "no node found"
        return "nodes %d (different %d); half-placed directions per node: %s; nodes with a placed pair: %d; blocks %d..%d" % (
            s.n, len(s.distinct), ", ".join("%d: %d" % kv for kv in sorted(s.half.items())), s.pairnodes, min(s.blocks), max(s.blocks))
def scan_text(lines, acc, only_blk=False):
    for line in lines:
        if only_blk and not line.startswith("blk "): continue
        for v in nodes_of_line(line): acc.add(v)
def scan_zip(zpath, select, label, per_member=False, trees=False):
    tot = Acc(); roots = Acc(); nm = 0
    with zipfile.ZipFile(zpath) as z:
        for info in sorted(z.infolist(), key=lambda i: i.filename):
            if info.filename.endswith("/") or not select(info.filename): continue
            nm += 1; acc = Acc()
            with z.open(info) as f:
                first = True
                for raw in f:
                    line = raw.decode("ascii", errors="replace").rstrip("\n")
                    if trees and not line.startswith("blk "): continue
                    for v in nodes_of_line(line):
                        acc.add(v); tot.add(v)
                        if first: roots.add(v); first = False
            if per_member: print("      %-55s %s" % (info.filename[-55:], acc.line()))
    print("%s\n      files %d; all entries: %s" % (label, nm, tot.line()))
    if trees: print("      first entry of each file (the root): %s" % roots.line())
    return tot
if __name__ == "__main__":
    D = "/home/factory-user/.factory/spaces/id-e7ad6d36/docs/"; W = "/home/factory-user/v2work/"
    print("== A. The nodes of Propositions R3, R4, R3', R4' (type B, twisted)")
    scan_zip(D + "reductions/d6-code-logs.zip", lambda n: n == "typeB_universal.txt", "A1 the 384 type-B nodes: reductions/d6-code-logs.zip, typeB_universal.txt")
    scan_zip(D + "reductions/d6-code-logs.zip", lambda n: n == "typeB_orbit_reps.txt", "A2 the four class representatives: d6-code-logs.zip, typeB_orbit_reps.txt")
    scan_zip(D + "reductions/d6-code-logs.zip", lambda n: n == "twisted_nodes.txt", "A3 the 128 twisted nodes: d6-code-logs.zip, twisted_nodes.txt")
    scan_zip(D + "reductions/level7-w2.zip", lambda n: n.endswith("level6/typeB_orbit_reps.txt"), "A4 reductions/level7-w2.zip, level6/typeB_orbit_reps.txt (lines 2 to 4 are the roots of R3')")
    scan_zip(D + "reductions/level7-w2.zip", lambda n: n.endswith("level6/twisted_nodes.txt"), "A5 reductions/level7-w2.zip, level6/twisted_nodes.txt (the 128 roots of R4')")
    scan_zip(D + "reductions/typeB-split-tree-4725.zip", lambda n: True, "A6 the tree of class (ii) at 4725: reductions/typeB-split-tree-4725.zip, every entry", trees=True)
    scan_zip(D + "reductions/twisted-nodes-4725.zip", lambda n: "/node_" in n, "A7 the 128 twisted trees at 4725: reductions/twisted-nodes-4725.zip, every entry", trees=True)
    print("== B. Class nodes of the pair theorems")
    scan_zip(D + "structure/universal-nodes-UV.zip", lambda n: n.endswith("uv_classes.nodes.txt"), "B1 UV, 5 nodes: structure/universal-nodes-UV.zip")
    scan_zip(D + "structure/pair-classes.zip", lambda n: n.endswith("pair_classes.nodes.txt"), "B2 PP, 14 nodes: structure/pair-classes.zip")
    scan_zip(D + "structure/universal-nodes-D.zip", lambda n: n.endswith(".nodes.txt"), "B3 D: structure/universal-nodes-D.zip, the node files", per_member=True)
    scan_zip(D + "reductions/kindD-closures.zip", lambda n: n.endswith(".nodes.txt"), "B4 D, 178 nodes as used for the trees: reductions/kindD-closures.zip, nodes/", per_member=True)
    scan_zip(D + "structure/theorem-E-nodes.zip", lambda n: n.endswith(".nodes.txt"), "B5 E: structure/theorem-E-nodes.zip", per_member=True)
    scan_zip(D + "structure/theorem-F-nodes.zip", lambda n: n.endswith(".nodes.txt"), "B6 F: structure/theorem-F-nodes.zip", per_member=True)
    print("== C. Roots of trees")
    acc = Acc(); fam = collections.defaultdict(Acc)
    for l in open(W + "ladder/roots1306.txt"):
        t = l.split(); v = [None if c == "." else c for c in t[4]]; acc.add(v); fam[t[1]].add(v)
    print("C1 the 1,306 roots of the trees of run K (my file roots1306.txt of verification2/ladder-check-packet.zip)\n      all: %s" % acc.line())
    for k in fam: print("      %-8s %s" % (k, fam[k].line()))
    scan_zip(D + "reductions/kindD-closures.zip", lambda n: n.endswith("children.txt"), "C2 the 1,013 D children at 4725: reductions/kindD-closures.zip, children.txt (each line has the root twice, as a word and as integers: the first form found is counted)")
    scan_zip(D + "reductions/kindE-closures.zip", lambda n: n.endswith("roots104_desfinal.txt"), "C3 the 104 E roots at 4725: reductions/kindE-closures.zip, verifier2/roots104_desfinal.txt")
    scan_zip(D + "reductions/class-node-trees-4725.zip", lambda n: n.startswith("own_trees/"), "C4 the trees of the 19 class nodes at 4725: reductions/class-node-trees-4725.zip, own_trees/, every entry", trees=True)
    scan_zip(D + "reductions/corollary-S8E.zip", lambda n: n.endswith("l6b/pair_classes.nodes.txt"), "C5 Proposition R7, the 14 pair class nodes: reductions/corollary-S8E.zip, l6b/pair_classes.nodes.txt")
