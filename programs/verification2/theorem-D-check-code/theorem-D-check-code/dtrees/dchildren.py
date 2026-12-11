# dchildren.py -- Verifier 2.  Rule (L) of designs/kindD-tree-rules.md, implemented from its Section 2 and from Theorem D (sharper form):
# the children of a kind-D class node = all placements of its free label(s) in an old block other than the block of the partner
# (pair-freeness) and other than the home block ((D2)), or in a new block; two free labels one after the other, the second one being
# offered the new block of the first as well.
# Input: my own marked parents of the 178 published nodes (univ_XX_marked.txt, made by mk_univ_marked.py from MY lists of cases: the free
# labels are the capital letters, written into their home blocks).  The free labels and home blocks are therefore mine, not those of the
# .idx files.  Output: own_children_XX.txt, lines "KIND node child  l=block[,l'=block]  childstring" (blocks renamed by first appearance).
# Comparison with the designs agent's lists children_XX.txt (data): per class node, the set of child node strings.
import sys, re, collections
DG = "0123456789abcdefghijklmnopqrstuvwxyz"
def canon(s):
    mp = {}; out = []
    for ch in s:
        if ch == '.': out.append('.'); continue
        if ch not in mp: mp[ch] = DG[len(mp)]
        out.append(mp[ch])
    return ''.join(out)
def low(par): return ''.join(DG[ord(c) - 65] if c.isupper() else c for c in par)
def children(par):
    lw = low(par); frees = [i for i in range(126) if par[i].isupper()]
    node = list(lw)
    for i in frees: node[i] = '.'
    blocks = sorted(set(c for c in node if c != '.'))
    k = len(blocks); assert blocks == list(DG[:k]) or set(blocks) == set(DG[:k])
    # every half-placed direction of the node belongs to a free label, and the partner of a free label is placed outside the home block
    for a in range(63):
        x, y = node[2 * a], node[2 * a + 1]
        if (x == '.') != (y == '.'):
            fl = 2 * a if x == '.' else 2 * a + 1
            assert fl in frees, "half-placed direction that is not a free label"
    info = []
    for l in frees:
        p = node[l ^ 1]; h = lw[l]
        assert p != '.' and p != h and h in blocks
        info.append((l, p, h))
    res = []
    def rec(cur, i, nblocks, placed):
        if i == len(info):
            res.append((placed, ''.join(cur))); return
        l, p, h = info[i]
        for j in list(DG[:nblocks]):
            if j == p or j == h: continue
            c2 = cur[:]; c2[l] = j; rec(c2, i + 1, nblocks, placed + [(l, j, False)])
        c2 = cur[:]; c2[l] = DG[nblocks]; rec(c2, i + 1, nblocks + 1, placed + [(l, DG[nblocks], True)])
    rec(node, 0, k, [])
    return k, info, res
src = sys.argv[1]; des = sys.argv[2] if len(sys.argv) > 2 else None
tot = 0
for tag in ("DT", "QD", "DD"):
    mine = collections.defaultdict(list); out = open("own_children_%s.txt" % tag, "w"); hist = collections.Counter()
    for line in open("%s/univ_%s_marked.txt" % (src, tag)):
        nm, par = line.split(); n = int(nm[2:])
        k, info, res = children(par)
        hist[len(res)] += 1
        for c, (placed, s) in enumerate(res):
            cs = canon(s); mine[n].append(cs)
            desc = ','.join("(%d,%d)=%s%s" % (l // 2 + 1, l % 2, j, ":new" if nw else "") for l, j, nw in placed)
            out.write("%s %d %d %s %s\n" % (tag, n, c, desc, cs))
        # children of one node are pairwise different
        assert len(set(mine[n])) == len(mine[n])
    out.close()
    nch = sum(len(v) for v in mine.values()); tot += nch
    print("%s: %d class nodes, %d children; children per node: %s" % (tag, len(mine), nch, dict(sorted(hist.items()))))
    if des:
        theirs = collections.defaultdict(list); nl = 0
        for line in open("%s/children_%s.txt" % (des, tag)):
            if not line.startswith("D-CHILD"): continue
            head, nodeline = line.split('|'); t = head.split(); assert t[1] == tag
            a = nodeline.split(); assert a[0] == '6' and len(a) == 127
            s = ''.join('.' if int(x) < 0 else DG[int(x)] for x in a[1:])
            theirs[int(t[2])].append(canon(s)); nl += 1
        diff = sum(1 for n in set(mine) | set(theirs) if sorted(mine.get(n, [])) != sorted(theirs.get(n, [])))
        print("    designs' list: %d lines for %d nodes; class nodes whose set of children differs from mine: %d" % (nl, len(theirs), diff))
print("children in all: %d" % tot)
