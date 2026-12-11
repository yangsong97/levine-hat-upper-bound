#!/usr/bin/env python3
"""Independent exact checks (plain Python, fractions only) of the d<=4 results and of explicit partitions.
Everything is computed from the definitions; nothing is shared with the C++ programs except the files they wrote."""
import itertools, random, struct, sys, os
from fractions import Fraction as Fr

random.seed(20261111)
DATA = sys.argv[1] if len(sys.argv) > 1 else "data"
ok_all = True
def report(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS" if ok else "FAIL"), name, detail)
    sys.stdout.flush()

def par(v): return bin(v).count("1") & 1

# ---------- generic matrix game ----------
def game_value(M, blocks, weights=None):
    """M: list of rows (lists of 0/1); blocks: block id per column.
    Returns (1/n) E max_r #{kept columns j with M[r][j]=1}, blocks kept independently w.p. 1/2."""
    n = len(blocks); K = max(blocks) + 1; m = len(M)
    bv = [[0] * m for _ in range(K)]
    for j, b in enumerate(blocks):
        for r in range(m):
            bv[b][r] += M[r][j]
    total = 0
    cur = [0] * m
    def rec(k):
        nonlocal total
        if k == K:
            total += max(cur) if m else 0
            return
        rec(k + 1)
        for r in range(m): cur[r] += bv[k][r]
        rec(k + 1)
        for r in range(m): cur[r] -= bv[k][r]
    rec(0)
    return Fr(total, n * 2 ** K)

def rgs_all(n):
    a = [0] * n
    def rec(j, k):
        if j == n:
            yield list(a); return
        for c in range(k + 1):
            a[j] = c
            yield from rec(j + 1, k + 1 if c == k else k)
    yield from rec(0, 0)

def affine_matrix(d):
    labels = [(a, b) for a in range(1, 2 ** d) for b in (0, 1)]
    return [[par(a & x) ^ b for (a, b) in labels] for x in range(2 ** d)], labels

def H(d, blocks):
    M, _ = affine_matrix(d)
    return game_value(M, blocks)

def canon(blocks):
    m = {}; out = []
    for b in blocks:
        if b not in m: m[b] = len(m)
        out.append(m[b])
    return out

# ---------- 1. d = 1, 2 exhaustive ----------
for d in (1, 2):
    M, labels = affine_matrix(d)
    best = max(game_value(M, p) for p in rgs_all(len(labels)))
    report(f"max H_{d} by exhaustive enumeration", best == Fr(3, 8), f"= {best}")

# ---------- 2. small balanced matrices ----------
I2 = [[1, 0], [0, 1]]
report("2x2 identity hint", max(game_value(I2, p) for p in rgs_all(2)) == Fr(3, 8))
cols = [c for c in itertools.product((0, 1), repeat=4) if sum(c) == 2]
U4 = [[c[r] for c in cols] for r in range(4)]
report("4x6 hint U_4 (all weight-2 columns)", max(game_value(U4, p) for p in rgs_all(6)) == Fr(3, 8))

# ---------- 3. true finite game V_2^(h), h <= 3, by best response ----------
def V2h(h):
    xs = list(itertools.product((0, 1), repeat=h))
    best = Fr(0)
    for g in itertools.product(range(h), repeat=len(xs)):      # B's strategy: A's stack -> index in B's stack
        tot = 0
        for y in xs:                                             # B's stack
            good = [x for x, gi in zip(xs, g) if y[gi] == 1]     # A-stacks for which B names a black hat
            tot += max(sum(x[i] for x in good) for i in range(h))
        best = max(best, Fr(tot, 4 ** h))
    return best
vals = [V2h(h) for h in (1, 2, 3)]
report("V_2^(h) for h=1,2,3 by brute force", vals == [Fr(1, 4), Fr(5, 16), Fr(11, 32)], str([str(v) for v in vals]))

# ---------- 4. one-sided truncated games L_t (B looks at t hats of A; A picks among her first t hats) ----------
for t in (1, 2, 3):
    cols = list(itertools.product((0, 1), repeat=t))
    Lt = [[c[r] for c in cols] for r in range(t)]
    v = max(game_value(Lt, p) for p in rgs_all(len(cols)))
    # variant: A may also name a hat that B does not look at (an independent fair coin): extra "row" worth 1/2 per kept column
    Lt2 = [[2 * c[r] for c in cols] for r in range(t)] + [[1] * len(cols)]
    v2 = max(game_value(Lt2, p) for p in rgs_all(len(cols))) / 2
    print(f"INFO truncated game L_{t}: value {v} = {float(v):.6f}; with an outside hat allowed for A: {v2} = {float(v2):.6f}")

# ---------- 5. d = 3 table spot checks ----------
D = [[0] * 17 for _ in range(15)]
for k in range(17): D[0][k] = 1
for r in range(1, 15):
    for k in range(0, 16 - r + 1): D[r][k] = k * D[r - 1][k] + D[r - 1][k + 1]
assert D[14][0] == 190899322
def rank(g):
    r = 0; k = 0
    for j, c in enumerate(g):
        r += c * D[13 - j][k]
        if c == k: k += 1
    return r
tab = open(os.path.join(DATA, "d3_scores.bin"), "rb")
def table(g):
    tab.seek(4 * rank(g)); return struct.unpack("<I", tab.read(4))[0]
def random_rgs(n, maxblocks):
    return canon([random.randrange(maxblocks) for _ in range(n)])
bad = 0
for i in range(300):
    g = random_rgs(14, random.randint(1, 9))
    if H(3, g) != Fr(table(g), 14 * 2 ** 14): bad += 1
report("d=3 table: 300 random partitions rescored from the definition", bad == 0, f"mismatches {bad}")
tops = [l.split() for l in open(os.path.join(DATA, "d3_orbits_317plus.txt"))]
bad = 0; n_top = 0
for l in tops:
    N = int(l[0]); g = [int(x) for x in l[2:]]
    if N >= 81920 or random.random() < 0.05:
        n_top += 1
        if H(3, g) != Fr(N, 14 * 2 ** 14): bad += 1
report("d=3 orbit representatives rescored", bad == 0, f"{n_top} representatives, mismatches {bad}")
best3 = [l for l in tops if int(l[0]) == 82944]
report("max H_3 = 81/224", all(H(3, [int(x) for x in l[2:]]) == Fr(81, 224) for l in best3) and Fr(82944, 14 * 2 ** 14) == Fr(81, 224),
       f"{len(best3)} optimal orbits, {sum(int(l[1]) for l in best3)} optimal partitions")

# ---------- 6. d = 4: optimal leaves ----------
frames = [[a for a in range(1, 16) if par(a & n) == 0] for n in range(1, 16)]
M4, lab4 = affine_matrix(4)
def frame_scores(blocks):
    out = []
    for W in frames:
        idx = [i for i, (a, b) in enumerate(lab4) if a in W]
        sub = [[M4[x][i] for i in idx] for x in range(16)]
        out.append(game_value(sub, canon([blocks[i] for i in idx])))          # (1/14) E max over all 16 points
    return out
leaves = []
for fn in sorted(os.listdir(DATA)):
    if fn.startswith("d4_L72_top."):
        for l in open(os.path.join(DATA, fn)):
            t = l.split(); leaves.append((int(t[0]), int(t[1]), int(t[2]), [int(x) for x in t[3:]]))
bad = badsum = badavg = 0; kset = set(); lossset = set(); n324 = set()
for (N30, K, sumB, blk) in leaves:
    h = H(4, blk)
    if h != Fr(57, 160) or Fr(N30, 30 * 2 ** 30) != h: bad += 1
    fs = frame_scores(blk)
    s = sum(f * 14 * 2 ** 14 for f in fs)
    if s != sumB: badsum += 1
    if h > sum(fs) / 15: badavg += 1
    kset.add(K); lossset.add(Fr(15 * 82944 - sumB, 256)); n324.add(sum(1 for f in fs if f == Fr(81, 224)))
report("d=4: all dumped optimal leaves equal 57/160 exactly", bad == 0 and len(leaves) == 832, f"{len(leaves)} leaves, mismatches {bad}")
report("d=4: frame-score sums recomputed from the definition", badsum == 0, f"mismatches {badsum}")
report("d=4: averaging inequality H_4 <= mean frame score on these leaves", badavg == 0)
print(f"INFO d=4 optimal leaves: block counts {sorted(kset)}, frame losses {sorted(str(x) for x in lossset)}, number of frames at 81/224: {sorted(n324)}")

# ---------- 7. explicit partitions from the repository ----------
ex = {}
blocks_txt = ["0001,0 0010,0 0100,0 0111,0 1001,0 1010,0 1100,0 1111,0",
              "0001,1 0010,1 0101,0 0110,0 1000,1 1001,1 1010,1 1011,0 1101,0 1110,0",
              "0011,0 1011,1", "0011,1 1000,0",
              "0100,1 0101,1 0110,1 0111,1 1100,1 1101,1 1110,1 1111,1"]
asg = [None] * 30
for k, bt in enumerate(blocks_txt):
    for it in bt.split():
        a, b = it.split(","); asg[2 * (int(a, 2) - 1) + int(b)] = k
report("repo's example optimum for d=4", None not in asg and H(4, asg) == Fr(57, 160), f"H_4 = {H(4, asg)}")
best5 = [int(x) for x in "0 1 2 3 4 2 5 0 0 5 0 5 5 0 0 5 5 0 5 0 0 5 0 3 4 5 5 2 2 6 7 5 5 7 5 7 7 5 7 0 0 7 0 7 7 0 0 7 7 0 7 0 0 7 5 7 7 5 7 5 5 7".split()]
h5 = H(5, best5)
report("d=5 partition (8 blocks) from repo", h5 == Fr(1401, 3968), f"H_5 = {h5} = {float(h5):.6f}  => max H_5 >= 1401/3968")
best6 = [int(x) for x in "0 1 0 2 2 1 1 2 2 0 1 0 2 3 2 1 0 2 0 1 4 2 4 3 1 0 2 0 1 2 2 0 1 2 3 2 1 0 0 1 2 5 2 1 0 2 1 0 3 4 1 2 2 0 0 2 2 1 2 4 0 1 2 0 1 2 3 4 1 0 0 1 2 4 2 1 0 2 1 0 3 2 1 2 2 0 0 2 2 1 6 5 0 1 4 2 0 1 0 2 2 1 1 2 2 0 1 0 4 3 2 1 0 2 0 1 0 6 2 3 1 0 2 0 1 2".split()]
h6 = H(6, best6)
report("d=6 partition (7 blocks) from repo", h6 == Fr(45, 128), f"H_6 = {h6} = {float(h6):.6f}  => max H_6 >= 45/128")
# hyperplane values of the d=5 partition (averaging lemma, d=5 -> d=4)
M5, lab5 = affine_matrix(5)
hv = []
for n in range(1, 32):
    idx = [i for i, (a, b) in enumerate(lab5) if par(a & n) == 0]
    sub = [[M5[x][i] for i in idx] for x in range(32)]
    hv.append(game_value(sub, canon([best5[i] for i in idx])))
report("d=5: H_5 <= mean of the 31 hyperplane values", h5 <= sum(hv) / 31, f"mean = {float(sum(hv) / 31 * 13440):.2f}/13440, values x13440: {sorted(set(float(v * 13440) for v in hv))}")

# ---------- 8. symmetry (AGL(4,2) x swap) preserves H_4 ----------
def rand_gl(d):
    while True:
        cols = [random.randrange(1, 2 ** d) for _ in range(d)]
        span = {0}
        good = True
        for c in cols:
            if c in span: good = False; break
            span |= {s ^ c for s in span}
        if good: return cols
def apply_lin(cols, a):
    r = 0; i = 0
    while a:
        if a & 1: r ^= cols[i]
        a >>= 1; i += 1
    return r
bad = 0
for _ in range(40):
    g = random_rgs(30, random.randint(2, 6))
    cols = rand_gl(4); c = random.randrange(16); s = random.randrange(2)
    img = [None] * 30
    for i, (a, b) in enumerate(lab4):
        img[2 * (apply_lin(cols, a) - 1) + (b ^ par(a & c) ^ s)] = g[i]
    if H(4, canon(img)) != H(4, g): bad += 1
report("symmetry: 40 random elements of AGL(4,2) x swap preserve H_4", bad == 0)

# ---------- 9. complementary-pair lemma on d=3 ----------
bad = 0; tested = 0
while tested < 300:
    g = random_rgs(14, random.randint(1, 5))
    pairs = [a for a in range(7) if g[2 * a] == g[2 * a + 1]]
    if not pairs: continue
    a = random.choice(pairs); tested += 1
    g2 = list(g); k = max(g) + 1; g2[2 * a] = k; g2[2 * a + 1] = k + 1
    if table(canon(g2)) < table(g): bad += 1
report("complementary-pair lemma: splitting a pair into two singleton blocks never lowers the d=3 value (300 samples)", bad == 0)

print("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED")
