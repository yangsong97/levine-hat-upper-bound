#!/usr/bin/env python3
# pb_check.py VECTORS [-v] : exact, independent check of certificates for the direct bound at a node of level d
# (reductions/d6-light.md, Section 4a, Theorem 5; file format: header of reductions/d6-direct-bound-vectors.txt).
# For every NODE entry everything is recomputed from the block string and the weights, in integers:
#   chi_a(x) = (-1)^popcount(a & x);  label (a,1) contributes +chi_a, label (a,0) contributes -chi_a;
#   v_i(x) = sum of the contributions of the labels of block i;  P_z = sum of v_i over the kept blocks (bit i of z);  P*_z = max_x P_z(x);
#   g_z(x) = (P*_z - P_z(x))/2  (the gaps are even);
#   (C1) 0 <= w_a^s(z) <= W;   (C2) for all z, x:  sum over the free a of w_a^{sign of chi_a(x)}(z) <= W g_z(x);
#   L_a(i,j) = 4[sum_{z_i=1,z_j=0} w_a^+ + sum_{z_i=0,z_j=1} w_a^-],  L_a(i,*) = 2[sum_{z_i=1} w_a^+ + sum_{z_i=0} w_a^-],
#   L_a(*,j) = 2[sum_{z_j=1} w_a^- + sum_{z_j=0} w_a^+],  L_a(*,*) = sum_z (w_a^+ + w_a^-);
#   N = 2 W sum_z P*_z + |F| 2^k W - sum_a min_o L_a(o)   (the minimum over ALL k(k-1) + 2k + 1 placements is recomputed here,
#   the "placements" line of the file is not used);   bound on 13440 H_d = 3360 + 13440 N / (4 n 2^k W),  n = 2(2^d - 1).
# Verdict per entry: ok (C1 and C2 hold, N and sumPstar as in the file), or the list of what fails; compared with the EXPECT line (default ok).
import sys, numpy as np
from fractions import Fraction as Fr
def par(v): return bin(v).count('1') & 1
def analyse(e):
    d = e['level']; M = 1 << d; n = 2 * (M - 1); blk = e['blk']
    if len(blk) != n: return dict(fail=['format: length of blk'])
    for a in range(1, M):
        if (blk[2 * (a - 1)] == '.') != (blk[2 * (a - 1) + 1] == '.'): return dict(fail=['format: half-placed direction %d' % a])
    free = [a for a in range(1, M) if blk[2 * (a - 1)] == '.']
    ids = sorted(set(int(c, 36) for c in blk if c != '.')); k = len(ids)
    if ids != list(range(k)): return dict(fail=['format: block ids must be 0..k-1'])
    K = 1 << k
    chi = np.array([[1 if par(a & x) == 0 else -1 for x in range(M)] for a in range(M)], dtype=np.int64)
    v = np.zeros((k, M), dtype=np.int64)
    for a in range(1, M):
        if blk[2 * (a - 1)] == '.': continue
        v[int(blk[2 * (a - 1) + 1], 36)] += chi[a]; v[int(blk[2 * (a - 1)], 36)] -= chi[a]
    Z = np.array([[(z >> i) & 1 for i in range(k)] for z in range(K)], dtype=np.int64).reshape(K, k)
    P = Z @ v if k else np.zeros((1, M), dtype=np.int64); Ps = P.max(axis=1); gap = Ps[:, None] - P
    if (gap % 2 != 0).any(): return dict(fail=['internal: odd gap'])
    g = gap // 2
    W = e['W']; fail = []
    if W < 1: return dict(fail=['format: W < 1'])
    wp = {a: np.zeros(K, dtype=np.int64) for a in free}; wm = {a: np.zeros(K, dtype=np.int64) for a in free}
    for (a, s), lst in e['w'].items():
        if a not in wp: return dict(fail=['format: weight for the placed direction %d' % a])
        for z, val in lst:
            if not 0 <= z < K: return dict(fail=['format: pattern out of range'])
            (wp if s == '+' else wm)[a][z] = val
    c1 = all((wp[a] >= 0).all() and (wp[a] <= W).all() and (wm[a] >= 0).all() and (wm[a] <= W).all() for a in free)
    lhs = np.zeros((K, M), dtype=np.int64)
    for a in free: lhs += np.where(chi[a][None, :] == 1, wp[a][:, None], wm[a][:, None])
    c2 = bool((lhs <= W * g).all()); tight = int((lhs == W * g).sum())
    if not c1: fail.append('C1')
    if not c2: fail.append('C2')
    Lsum = 0; plc = []
    for a in free:
        best = (int((wp[a] + wm[a]).sum()), '(*,*)')
        for i in range(k):
            zi = Z[:, i] == 1
            L1 = 2 * int(wp[a][zi].sum() + wm[a][~zi].sum()); L2 = 2 * int(wm[a][zi].sum() + wp[a][~zi].sum())
            if L1 < best[0]: best = (L1, '(%d,*)' % i)
            if L2 < best[0]: best = (L2, '(*,%d)' % i)
            for j in range(k):
                if i == j: continue
                zj = Z[:, j] == 1
                L = 4 * int(wp[a][zi & ~zj].sum() + wm[a][~zi & zj].sum())
                if L < best[0]: best = (L, '(%d,%d)' % (i, j))
        Lsum += best[0]; plc.append('%d:%s:%d' % (a, best[1], best[0]))
    sumP = int(Ps.sum()); N = 2 * W * sumP + len(free) * K * W - Lsum
    bound = 3360 + Fr(13440 * N, 4 * n * K * W)
    if 'N' in e and e['N'] != N: fail.append('N')
    if 'sumP' in e and e['sumP'] != sumP: fail.append('sumPstar')
    if 'k' in e and e['k'] != k: fail.append('format: number of blocks')
    if 'free' in e and e['free'] != free: fail.append('format: list of free directions')
    return dict(fail=fail, k=k, K=K, nf=len(free), sumP=sumP, N=N, bound=bound, tight=tight, plc=plc, c1=c1, c2=c2, n=n)
def parse(fn):
    out = []; e = None
    for l in open(fn):
        t = l.split()
        if not t or t[0].startswith('#'): continue
        if t[0] == 'NODE': e = {'id': int(t[1]), 'level': int(t[2].split('=')[1]), 'w': {}, 'src': t[3] if len(t) > 3 else '', 'expect': 'ok'}; out.append(e)
        elif t[0] == 'EXPECT': e['expect'] = t[1]
        elif t[0] == 'blk': e['blk'] = t[1]
        elif t[0] == 'normals': e['normals'] = list(map(int, t[1:]))
        elif t[0] == 'blocks': e['k'] = int(t[1]); e['free'] = list(map(int, t[t.index('free') + 1:]))
        elif t[0] == 'W': e['W'] = int(t[1])
        elif t[0] == 'w': e['w'][(int(t[1]), t[2])] = [tuple(map(int, x.split(':'))) for x in t[3:]]
        elif t[0] == 'sumPstar': e['sumP'] = int(t[1])
        elif t[0] == 'N': e['N'] = int(t[1])
        elif t[0] == 'bound_exact': e['bound'] = Fr(t[1])
    return out
if __name__ == '__main__':
    ok = True; verbose = len(sys.argv) > 2
    for e in parse(sys.argv[1]):
        r = analyse(e); verdict = 'ok' if not r['fail'] else '+'.join(r['fail']); agrees = verdict == e['expect']
        if agrees and verdict == 'ok' and 'bound' in e and e['bound'] != r['bound']: agrees = False; verdict = 'bound_exact differs'
        ok &= agrees
        if 'N' not in r: print('NODE %d: %s  [expected %s: %s]' % (e['id'], verdict, e['expect'], 'AGREES' if agrees else 'DISAGREES')); continue
        print('NODE %d: blocks %d, free directions %d, W %d, (C1) %s, (C2) %s (%d of %d inequalities tight), sumPstar %d, N %d, 13440 H <= %s = %.6f%s | verdict %s [expected %s: %s]' % (
            e['id'], r['k'], r['nf'], e['W'], 'holds' if r['c1'] else 'FAILS', 'holds' if r['c2'] else 'FAILS', r['tight'], r['K'] * (1 << e['level']), r['sumP'], r['N'], r['bound'], float(r['bound']),
            '' if verdict == 'ok' else ' (NOT a valid bound)', verdict, e['expect'], 'AGREES' if agrees else 'DISAGREES'))
        if verbose: print('   minimising placements a:o:L  ' + ' '.join(r['plc']))
    print('all entries as expected' if ok else 'SOME ENTRIES NOT AS EXPECTED'); sys.exit(0 if ok else 1)
