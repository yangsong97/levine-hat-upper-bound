import collections
def par(x): return bin(x).count('1') & 1
def L(a, b): return 2 * (a - 1) + b
for nm in ('F1', 'F2'):
    s = open(nm + '.txt').read().strip()
    blocks = collections.defaultdict(list)
    for a in range(1, 32):
        for b in (0, 1): blocks[s[L(a, b)]].append((a, b))
    print(nm, s)
    for k in sorted(blocks): print('   block %s (%d labels): %s' % (k, len(blocks[k]), ' '.join('(%d,%d)' % x for x in blocks[k])))
    print('   pair-free:', all(s[L(a, 0)] != s[L(a, 1)] for a in range(1, 32)))
    res = collections.Counter(); best = []
    for d in range(1, 32):
        for c in (0, 1):
            broken = 0
            for a in range(1, 32):
                if a == d or a > (a ^ d): continue
                for b in (0, 1):
                    if s[L(a, b)] != s[L(a ^ d, b ^ c)]: broken += 1
            res[broken] += 1
            if broken <= 6: best.append((d, c, broken, s[L(d, 0)], s[L(d, 1)]))
    print('   broken classes (of 30) -> number of point hyperplanes (d,c):', dict(sorted(res.items())))
    print('   point hyperplanes with at most 6 broken classes (d, c, broken, blocks of the two sub-labels):', best)
