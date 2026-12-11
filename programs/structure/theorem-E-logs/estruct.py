import collections
for mode in ('ET', 'ED', 'EQ', 'EE'):
    gs = collections.Counter(); sig = collections.Counter(); nid = collections.Counter(); sub = collections.Counter(); nb = collections.Counter()
    for l in open('dpat_%s.txt' % mode):
        t = l.split(); g = int(t[0]); gs[g] += 1; nid[int(t[3])] += 1; node = t[6]
        sub[(node[30] != '.') + (node[31] != '.')] += 1; nb[len(set(node) - {'.'})] += 1
    print(mode, 'cases', sum(gs.values()), '; by g:', dict(sorted(gs.items())))
    print('    number of identified blocks -> cases:', dict(sorted(nid.items())), '; sub-labels (16,0),(16,1) placed by the second pattern (0/1/2) -> cases:', dict(sorted(sub.items())), '; blocks of the node -> cases:', dict(sorted(nb.items())))
# EE classes: g of representative, sub-labels
c = collections.Counter()
for l in open('e_e_classes.idx'):
    t = l.split(); kv = dict(x.split('=', 1) for x in t[2:]); c[(kv['placed_labels'], kv['blocks'], 'placed' if 'block' in kv['first_sub_labels'] else 'unplaced')] += 1
print('EE classes by (placed labels, blocks, sub-labels of the first member):', dict(sorted(c.items())))
