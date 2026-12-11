# fswap.py A B [SAMPLE] : exchange of the two members.  For the class representatives (and SAMPLE further cases chosen at random, seed fixed) of the list
# dpat_F{A}F{B}.txt (first member F_A in reference position on T_32, second member an image of F_B on T_g): a map psi of G_6 is built that takes T_g to T_32 and
# the second member to F_B in reference position; T_32 goes to some T_w, which is moved to w < 32 by x -> x + (c0.x) 32 if necessary.  The image case must be a
# case of the list dpat_F{B}F{A}.txt (query of orbitsD); its class is printed.  The group element of G_5 that takes F_B to the second member comes from ftest
# (direct search in G_5), not from the enumeration.
import sys, subprocess, random, collections
A, B = int(sys.argv[1]), int(sys.argv[2]); SAMPLE = int(sys.argv[3]) if len(sys.argv) > 3 else 0
def par(x): return bin(x).count('1') & 1
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
def norm(s):
    ren = {}; return ''.join('.' if ch == '.' else DIG[ren.setdefault(ch, len(ren))] for ch in s)
FS = {a: open('F%d.txt' % a).read().strip() for a in (1, 2)}
cases = [l.split() for l in open('dpat_F%dF%d.txt' % (A, B))]
members = [int(x) for x in open('dpat_F%dF%d_members.txt' % (A, B))]
ncls = max(members) + 1
classes = [l.split() for l in open('dpat_F%dF%d_classes.txt' % (A, B))]
key = {(int(t[0]), norm(t[6])): i for i, t in enumerate(cases)}
chosen = []
for c in classes:
    kv = dict(x.split('=') for x in c[1:-1]); i = key[(int(kv['g']), c[-1])]; assert members[i] == int(c[0]); chosen.append(i)
random.seed(20261112 + 10 * A + B)
chosen += random.sample([i for i in range(len(cases)) if i not in set(chosen)], SAMPLE)
def embed(g):
    k = (g & -g).bit_length() - 1; pos = [i for i in range(6) if i != k]; m = {}
    for a5 in range(1, 32):
        a = sum(1 << pos[j] for j in range(5) if a5 >> j & 1)
        if par(a & g): a |= 1 << k
        assert not par(a & g); m[a5] = a
    return k, m
tag = 'F%dF%d' % (A, B)
with open('fswap_%s_in.txt' % tag, 'w') as f:
    for i in chosen:
        g = int(cases[i][0]); node = cases[i][6]; k, m = embed(g)
        s = ''.join(node[2 * (m[a5] - 1) + b] for a5 in range(1, 32) for b in (0, 1)); assert '.' not in s
        f.write(norm(s) + '\n')
subprocess.run(['./ftest', 'fswap_%s_in.txt' % tag, 'fswap_%s_ftest.txt' % tag], check=True, stdout=subprocess.DEVNULL)
res = [l.split() for l in open('fswap_%s_ftest.txt' % tag)]
assert len(res) == len(chosen) and all(r[0] == 'F%d' % B for r in res), 'second member is not an image of F_B'
queries = []
for i, r in zip(chosen, res):
    g = int(cases[i][0]); node = cases[i][6]; k, m = embed(g); cols = [int(x) for x in r[1:6]]; t = int(r[6]); e = int(r[7])
    def Bm(a):
        v = 0
        for j in range(5):
            if a >> j & 1: v ^= cols[j]
        return v
    # ftest: label (a5,b) of F_B corresponds to the label (B a5, b + a5.t + e) of the second member (level-5 coordinates of T_g)
    # psi on T_g: embed(B a5) with sign b' goes to (a5, b' + a5.t + e); extension: the direction z = 2^k (not in T_g) goes to 32, sign rule 0 on z
    C = {}; S = {}
    for a5 in range(1, 32): C[m[Bm(a5)]] = a5; S[m[Bm(a5)]] = par(a5 & t)
    z = 1 << k; C[0] = 0; S[0] = 0
    for a0 in list(C):
        C[a0 ^ z] = C[a0] | 32; S[a0 ^ z] = S[a0]
    assert sorted(C.values()) == list(range(64))
    # linearity
    assert all(C[x ^ y] == C[x] ^ C[y] and S[x ^ y] == S[x] ^ S[y] for x in (1, 2, 4, 8, 16, 32) for y in range(64))
    img = ['.'] * 126
    for a in range(1, 64):
        for b in (0, 1): img[2 * (C[a] - 1) + (b ^ S[a] ^ e)] = node[2 * (a - 1) + b]
    w = [w for w in range(1, 64) if all(not par(C[a] & w) for a in range(1, 32))]; assert len(w) == 1; w = w[0]; assert w != 32
    if w >= 32:
        c0 = (w & 31) & -(w & 31); img2 = ['.'] * 126
        for a in range(1, 64):
            for b in (0, 1): img2[2 * ((a ^ (c0 if a >= 32 else 0)) - 1) + b] = img[2 * (a - 1) + b]
        img = img2; w ^= 32
    img = ''.join(img)
    assert norm(img[:62]) == norm(FS[B]) and '.' not in img[:62], 'first member of the image is not F_B in reference position'
    # the labels of T_w must carry the image of the old first member
    onTw = [2 * (a - 1) + b for a in range(1, 64) if not par(a & w) for b in (0, 1)]; assert all(img[x] != '.' for x in onTw)
    queries.append((w, norm(img)))
with open('fswap_%s_query.txt' % tag, 'w') as f:
    for w, nd in queries: f.write('%d %s\n' % (w, nd))
out = subprocess.run(['../thmE/orbitsD', 'gensF%d.txt' % B, 'dpat_F%dF%d.txt' % (B, A), '/tmp/fswap_cls.txt', '/tmp/fswap_mem.txt', 'fswap_%s_query.txt' % tag], capture_output=True, text=True).stdout
qc = [int(l.split()[2]) for l in out.splitlines() if l.startswith('QUERY')]
assert len(qc) == len(chosen)
missing = sum(1 for x in qc if x < 0)
pairs = collections.defaultdict(set)
for i, x in zip(chosen, qc): pairs[members[i]].add(x)
print('F%d x F%d: cases tested %d (the %d class representatives and %d random cases); image cases that are not in the list F%d x F%d: %d' % (A, B, len(chosen), ncls, SAMPLE, B, A, missing))
print('class of F%dF%d -> class of the exchanged case in F%dF%d: %s' % (A, B, B, A, ' '.join('%d->%s' % (c, ','.join(map(str, sorted(pairs[c])))) for c in sorted(pairs))))
print('well defined on classes:', all(len(v) == 1 for v in pairs.values()), '; a bijection of the classes:', len({min(v) for v in pairs.values()}) == ncls)
