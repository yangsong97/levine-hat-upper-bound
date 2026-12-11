# halfplaced.py : in every class node of Theorems UV, PP, D, E, F the directions with exactly one placed label are exactly the directions of the free labels
# named in the index file (none in the nodes without a member of kind D); no node has the two labels of a direction in one block.
import re, glob
def L(a, b): return 2 * (a - 1) + b
def check(name, nodes, idx=None, fields=()):
    tot = 0; withfree = 0; pairs = 0; bad = 0; nfree = {}
    il = open(idx).read().splitlines() if idx else None
    for k, l in enumerate(open(nodes).read().splitlines()):
        v = [int(t) for t in l.split()[1:]]; assert len(v) == 126
        half = sorted(d for d in range(1, 64) if (v[L(d, 0)] < 0) != (v[L(d, 1)] < 0))
        pairs += sum(1 for d in range(1, 64) if v[L(d, 0)] >= 0 and v[L(d, 0)] == v[L(d, 1)])
        exp = set()
        if il:
            for f in fields:
                m = re.search(f + r'=\((\d+),(\d+)\)', il[k])
                if m:
                    a, b = int(m.group(1)), int(m.group(2)); assert v[L(a, b)] < 0 and v[L(a, 1 - b)] >= 0, (name, k); exp.add(a)
                    h = re.search(f + r'_home=(?:block)?(\d+)', il[k]); hb = int(h.group(1))
                    # the home block holds the 15 other labels of the pair of the free label: it is a block of the node and not the block of the partner
                    assert hb in set(v) and hb != v[L(a, 1 - b)], (name, k)
        if half != sorted(exp): bad += 1
        tot += 1; withfree += bool(exp); nfree[len(exp)] = nfree.get(len(exp), 0) + 1
    print('%-34s nodes %3d; with free labels %3d (number of directions of free labels: %s); nodes where the half-placed directions are not exactly these: %d; directions with both labels in one block: %d' % (name, tot, withfree, dict(sorted(nfree.items())), bad, pairs))
    return bad + pairs
P = '/tmp/pk/'
b = 0
b += check('UV uv_classes', P + 'uv/universal-nodes-UV/uv_classes.nodes.txt')
b += check('PP pair_classes', P + 'pc/pair-classes/pair_classes.nodes.txt')
b += check('D  d_top_classes', P + 'dd/universal-nodes-D/d_top_classes.nodes.txt', P + 'dd/universal-nodes-D/d_top_classes.idx', ('first_free', 'second_free'))
b += check('D  bstar_d_classes', P + 'dd/universal-nodes-D/bstar_d_classes.nodes.txt', P + 'dd/universal-nodes-D/bstar_d_classes.idx', ('first_free', 'second_free'))
b += check('D  d_d_classes', P + 'dd/universal-nodes-D/d_d_classes.nodes.txt', P + 'dd/universal-nodes-D/d_d_classes.idx', ('first_free', 'second_free'))
for m in ('e_top', 'e_d', 'e_bstar', 'e_e'):
    b += check('E  %s_classes' % m, P + 'thE/%s_classes.nodes.txt' % m, P + 'thE/%s_classes.idx' % m, ('second_free',))
for f in sorted(glob.glob(P + 'tf/f?_*_classes.nodes.txt')):
    b += check('F  ' + f.split('/')[-1].replace('.nodes.txt', ''), f, f.replace('.nodes.txt', '.idx'), ('second_free',))
print('HALFPLACED OK' if b == 0 else 'HALFPLACED FAILED')
