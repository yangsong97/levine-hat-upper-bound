# fstruct.py : structure of the lists of Theorem F.  FD = FT x (class labels of the second plane outside T_32)?  identified blocks, g, blocks of the nodes.
import collections
def par(x): return bin(x).count('1') & 1
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else '0123456789abcdefghijklmnopqrstuvwxyz'[ren.setdefault(ch, len(ren))] for ch in s)
for a in (1, 2):
    for mode in ('T', 'D', 'Q', 'E', 'F1', 'F2'):
        gs = collections.Counter(); nid = collections.Counter(); nb = collections.Counter(); npl = collections.Counter(); sg = collections.Counter()
        for l in open('dpat_F%d%s.txt' % (a, mode)):
            t = l.split(); gs[int(t[0])] += 1; nid[int(t[3])] += 1; node = t[6]; nb[len(set(node) - {'.'})] += 1; npl[sum(ch != '.' for ch in node)] += 1; sg[t[4]] += 1
        print('F%d%s: cases %d; by g: %s' % (a, mode, sum(gs.values()), dict(sorted(gs.items()))))
        print('    identified blocks -> cases: %s; blocks of the node -> cases: %s; placed labels -> cases: %s' % (dict(sorted(nid.items())), dict(sorted(nb.items())), dict(sorted(npl.items()))))
        if mode in ('T', 'D', 'Q', 'E'): print('    sigma -> cases:', dict(sorted(sg.items())))
    et = {}
    for l in open('dpat_F%dT.txt' % a):
        t = l.split(); et[(int(t[0]), t[5], t[4])] = t[6]
    cnt = collections.Counter(); bad = 0; inT32 = 0; notclass = 0
    for l in open('dpat_F%dD.txt' % a):
        t = l.split(); g = int(t[0]); l2 = int(t[2]); prm = t[5]; sgm = t[4]; node = t[6]
        p, u, v, ti = (int(x) for x in prm.split(','))
        aa, b = l2 // 2 + 1, l2 & 1
        if aa < 32: inT32 += 1
        ty = par(aa & u) + 2 * par(aa & v)
        if ty == 0 or par(aa & g): notclass += 1; continue
        key = (g, prm, sgm)
        if key not in et: bad += 1; continue
        n0 = et[key]
        if node[l2] != '.' or n0[l2] == '.' or norm(node) != norm(n0[:l2] + '.' + n0[l2 + 1:]): bad += 1; continue
        cnt[key] += 1
    print('F%dD cases: %d; free label inside T_32: %d; not a class label of the second plane: %d; not "F%dT case minus the free label": %d' % (a, sum(cnt.values()) + bad + notclass, inT32, notclass, a, bad))
    print('F%dT cases: %d; F%dD cases per F%dT case: %s' % (a, len(et), a, a, sorted(collections.Counter(cnt.values()).items())))
    ok = True
    for (g, prm, sgm), n0 in et.items():
        p, u, v, ti = (int(x) for x in prm.split(','))
        out = [2 * (x - 1) + b for x in range(32, 64) if not par(x & g) and (par(x & u) + 2 * par(x & v)) for b in (0, 1)]
        if len(out) != 24 or cnt[(g, prm, sgm)] != 24: ok = False
    print('every F%dT case has exactly 24 class labels of the second plane outside T_32, and each gives one F%dD case: %s' % (a, a, ok))
