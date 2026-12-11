#!/usr/bin/env python3
# dnodes_run.py TAG[,TAG..] TIMEOUT [WORKERS] [FREE_MAX] : closure of the kind-D class nodes of structure/universal-nodes-D.zip at tau = 4725.
#   TAG = dt | qd | dd  (d_top_classes, bstar_d_classes, d_d_classes).
# Statement certified for a node N:  13440 H_6(P) <= 4725 for every pair-free completion P of N in which no free label of N lies in its home block
# (the block of the other 15 labels of its pair of classes; this is (D2) of the definition of kind D).
# A D node has one or two half-placed directions (the free label is unplaced, its partner is placed), which Theorem 5 does not allow (N1).  So first
# the free labels are placed in every way that is pair-free (not the block of the partner) and not home: an old block, or a new block (a later free
# label may also join a new block made by an earlier one).  Every pair-free completion with (D2) is a completion of exactly one of these children.
# Each child satisfies (N1); it is closed by pbb (rules (D), (F)) and the tree is checked exactly by tree_check_stream.py (root = the child).
import sys, os, re, subprocess, time, hashlib, threading
from concurrent.futures import ThreadPoolExecutor
D = '/home/factory-user/work/hats/d6/'; KD = '/tmp/kd/universal-nodes-D/'; OUT = D + 'ex/dn/'
FILES = {'dt': 'd_top_classes', 'qd': 'bstar_d_classes', 'dd': 'd_d_classes'}
DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
CHECKER = os.environ.get('CHECKER', 'py')          # py: tree_check_stream.py; fast: tree_check_fast (C++, the same rules)
MAXBYTES = int(os.environ.get('MAXBYTES', str(14 << 30)))
def par(v): return bin(v).count('1') & 1
def canon(asg):
    ren = {}; return ''.join('.' if x < 0 else DIG[ren.setdefault(x, len(ren))] for x in asg)
def load(tag):
    nodes = [list(map(int, l.split()[1:])) for l in open(KD + FILES[tag] + '.nodes.txt') if l.startswith('6 ')]
    idx = [l for l in open(KD + FILES[tag] + '.idx') if l.strip()]
    assert len(nodes) == len(idx)
    return nodes, idx
def home_block(x, lab, hyper, p, u, v):
    a, b = lab; cls = (par(a & u), par(a & v)); gam = par(a & p) ^ b; assert cls != (0, 0) and a in hyper
    # the pair of classes of the top that contains the class of the label: all placed class labels of the plane in the block of the 7 other labels of its class
    others = [(c, e) for c in hyper for e in (0, 1) if (par(c & u), par(c & v)) == cls and (par(c & p) ^ e) == gam and (c, e) != (a, b)]
    assert len(others) == 7
    bl = {x[2 * (c - 1) + e] for c, e in others}; assert len(bl) == 1 and -1 not in bl, (lab, bl)
    return bl.pop()
def frees_of(tag, x, idxline):
    g = int(re.search(r' g=(\d+)', idxline).group(1))
    f1 = re.search(r'first_free=\((\d+),(\d)\)', idxline); f2 = re.search(r'second_free=\((\d+),(\d)\)', idxline)
    p2, u2, v2 = map(int, re.search(r'second_plane=(\d+),(\d+),(\d+)', idxline).group(1, 2, 3))
    T32 = list(range(1, 32)); Tg = [a for a in range(1, 64) if par(a & g) == 0]
    fr = {}
    if f1:
        lab = (int(f1.group(1)), int(f1.group(2))); assert tag in ('dt', 'dd')
        fr.setdefault(lab, set()).add(home_block(x, lab, T32, 0, 1, 2))          # reference plane {0,1,2,3}: alpha = a_0, beta = a_1, gamma = b
    if f2:
        lab = (int(f2.group(1)), int(f2.group(2))); fr.setdefault(lab, set()).add(home_block(x, lab, Tg, p2, u2, v2))
    out = []
    for (a, b), homes in sorted(fr.items()):
        li = 2 * (a - 1) + b; pi = 2 * (a - 1) + (1 - b); assert x[li] < 0 and x[pi] >= 0, 'free label placed, or partner free'
        out.append((li, pi, homes))
    half = sorted(a for a in range(1, 64) if (x[2 * (a - 1)] < 0) != (x[2 * (a - 1) + 1] < 0))
    assert half == sorted(set(li // 2 + 1 for li, _, _ in out)), 'half-placed directions are exactly those of the free labels'
    return out
def children_of(x, frees):
    out = []
    def rec(y, i, desc):
        if i == len(frees): out.append((y, desc)); return
        li, pi, homes = frees[i]; k = max(y) + 1
        for blk in range(k):
            if blk == y[pi] or blk in homes: continue
            z = list(y); z[li] = blk; rec(z, i + 1, desc + ['(%d,%d)->%d' % (li // 2 + 1, li % 2, blk)])
        z = list(y); z[li] = k; rec(z, i + 1, desc + ['(%d,%d)->new' % (li // 2 + 1, li % 2)])
    rec(list(x), 0, []); return out
lock = threading.Lock()
def run_child(job):
    tag, k, j, y, desc, timeout = job
    name = '%s%03d_c%02d' % (tag, k, j); nf = OUT + name + '.node'; tf = OUT + name + '.txt'
    open(nf, 'w').write('6 ' + ' '.join(map(str, y)) + '\n')
    if os.path.exists(tf): os.remove(tf)
    nfree = sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0); kb = max(y) + 1
    t0 = time.time(); env = dict(os.environ, PBBDUMP=tf, PBBSRC=name, OMP_NUM_THREADS='1'); status = '?'; evals = 0; bound = ''
    proc = subprocess.Popen([D + 'pbb', 'raw', '128', '4724.9999999', 'rec', '1', '30'], stdin=open(nf), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=env)
    killed = None
    while True:
        try: out, _ = proc.communicate(timeout=5); break
        except subprocess.TimeoutExpired:
            if time.time() - t0 > timeout: killed = 'TIMEOUT'
            elif os.path.exists(tf) and os.path.getsize(tf) > MAXBYTES: killed = 'TOOBIG'
            if killed: proc.kill(); out, _ = proc.communicate(); break
    if killed:
        status = killed
        try: evals = int(subprocess.run(['grep', '-c', '^NODE', tf], capture_output=True, text=True).stdout.strip() or 0)
        except Exception: evals = -1
    else:
        m = re.search(r'node 0: k=\d+ free=\d+ bound ([\d.]+) -> (\w+) after (\d+) bound evaluations, depth (\d+)', out)
        if m: bound = m.group(1); status = m.group(2); evals = int(m.group(3))
        else: status = 'CLOSED'; evals = 1; bound = 'node'
    gen = time.time() - t0; line = '%s node=%d child=%d [%s] k=%d free=%d root_bound=%s pbb=%s evals=%d gen_s=%.0f' % (tag, k, j, ' '.join(desc), kb, nfree, bound, status, evals, gen)
    if status == 'CLOSED':
        t1 = time.time(); root = None
        with open(tf) as f:
            for l in f:
                if l.startswith('blk '): root = l.split()[1]; break
        rootok = root == canon(y)
        if CHECKER == 'fast': c = subprocess.run([D + 'tree_check_fast', tf, '4725', canon(y)], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='2'))
        else: c = subprocess.run(['python3', D + 'tree_check_stream.py', tf, '4725', '1'], capture_output=True, text=True)
        m = re.search(r': (\w+); tau = 4725; entries in the file (\d+); inner nodes (\d+), leaves (\d+) .*?depth (\d+), largest number of blocks at a leaf (\d+), largest leaf bound (\S+) = ([\d.]+)', c.stdout)
        h = hashlib.sha256()
        with open(tf, 'rb') as f:
            for chunk in iter(lambda: f.read(1 << 24), b''): h.update(chunk)
        if m: line += ' checker=%s' % CHECKER
        if m: line += ' check=%s root_ok=%s inner=%s leaves=%s depth=%s maxk=%s maxleaf=%s (%s) check_s=%.0f bytes=%d sha256=%s' % (m.group(1) if rootok else 'ROOTFAIL', rootok, m.group(3), m.group(4), m.group(5), m.group(6), m.group(7), m.group(8), time.time() - t1, os.path.getsize(tf), h.hexdigest())
        else: line += ' check=ERROR ' + c.stdout[-200:].replace('\n', ' ') + c.stderr[-200:].replace('\n', ' ')
    if os.path.exists(tf) and (status != 'CLOSED' or os.path.getsize(tf) > 3000000): os.remove(tf)
    with lock:
        with open(OUT + 'manifest.txt', 'a') as f: f.write(line + '\n')
    return line
if __name__ == '__main__':
    tags = sys.argv[1].split(','); timeout = int(sys.argv[2]); workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4; fmax = int(sys.argv[4]) if len(sys.argv) > 4 else 99
    only = None
    if len(sys.argv) > 5: only = set(l.strip() for l in open(sys.argv[5]) if l.strip())      # file with "tag node child" lines to (re)run
    os.makedirs(OUT, exist_ok=True); jobs = []
    for tag in tags:
        nodes, idx = load(tag)
        for k, x in enumerate(nodes):
            fr = frees_of(tag, x, idx[k]); ch = children_of(x, fr)
            for j, (y, desc) in enumerate(ch):
                assert all((y[2 * (a - 1)] < 0) == (y[2 * (a - 1) + 1] < 0) for a in range(1, 64))
                nfree = sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0)
                if nfree > fmax: continue
                if only is not None and ('%s %d %d' % (tag, k, j)) not in only: continue
                jobs.append((nfree, tag, k, j, y, desc))
    jobs.sort(key=lambda t: (t[0], t[1], t[2], t[3]))
    print('children to run:', len(jobs), flush=True)
    with ThreadPoolExecutor(workers) as ex:
        for line in ex.map(run_child, [(t, k, j, y, d, timeout) for _, t, k, j, y, d in jobs]): print(line[:260], flush=True)
