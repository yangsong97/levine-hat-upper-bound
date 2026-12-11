#!/usr/bin/env python3
# dnodes_pipe.py TODO TIMEOUT [WORKERS] [RESULTFILE]
#   Closure of children of the kind-D class nodes at tau = 4725 WITHOUT storing the tree.  For every child of TODO (lines "tag node child",
#   tag = dt | qd | dd, indices = the child ids of children.txt) one pipeline is run:
#       pbb (depth-first dump of the branching tree with the certificates)  |  sha256 + byte count of the stream  |  tree_check_fast - 4725 ROOT
#   pbb writes the tree with ONE thread and no random choice, so the stream is the same on every run (byte count and sha256 are recorded).
#   tree_check_fast reads the stream in one pass and checks it exactly (integers only): root = the child, every inner node has all its children,
#   every leaf carries a valid certificate with bound <= 4725.  Only its verdict counts; pbb is not trusted.
#   One line per child is appended to RESULTFILE (default: result_<TODO name>.txt) and to dn/manifest.txt.  TIMEOUT in seconds, per child.
#   Memory: about 50 MB per pipeline.  Uses WORKERS pipelines at a time (default 4); each needs a little more than one core.
import sys, os, re, subprocess, time, threading, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
if len(sys.argv) > 2 and sys.argv[1] == '--hash':          # internal: the middle of the pipeline (sha256 and byte count of the stream, passed on unchanged)
    res = sys.argv[2]; h = hashlib.sha256(); n = 0; t0 = time.time(); last = t0; inp = sys.stdin.buffer; out = sys.stdout.buffer; note = ''
    while True:
        b = inp.read1(1 << 20)
        if not b: break
        h.update(b); n += len(b)
        try: out.write(b)
        except BrokenPipeError: note = ' checker_closed_the_pipe'; break
        now = time.time()
        if now - last >= 60:
            last = now
            with open(res + '.progress', 'w') as f: f.write('%d bytes after %.0f s\n' % (n, now - t0))
    try: out.flush()
    except BrokenPipeError: note = ' checker_closed_the_pipe'
    with open(res, 'w') as f: f.write('%s %d%s\n' % (h.hexdigest(), n, note))
    try: sys.stdout.close()
    except Exception: pass
    os._exit(0)
import importlib.util
spec = importlib.util.spec_from_file_location('dn', HERE + 'dnodes_run.py'); dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
D = dn.D; OUT = dn.OUT; lock = threading.Lock(); running = {}
def emit(line):
    with lock:
        for fn in (RESULT, OUT + 'manifest.txt'):
            with open(fn, 'a') as f: f.write(line + '\n')
def run(job):
    tag, k, j, y, desc, timeout = job; name = '%s%03d_c%02d' % (tag, k, j); nf = OUT + name + '.node'; base = OUT + 'pipe_' + name
    with open(nf, 'w') as f: f.write('6 ' + ' '.join(map(str, y)) + '\n')
    root = dn.canon(y); nfree = sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0); kb = max(y) + 1
    for ext in ('.sum', '.sha', '.sha.progress', '.chk'):
        if os.path.exists(base + ext): os.remove(base + ext)
    cmd = ('PBBDUMP=/dev/fd/3 PBBSRC=%s OMP_NUM_THREADS=1 timeout %d %spbb raw 128 4724.9999999 rec 1 30 < %s 3>&1 1>%s.sum | python3 %sdnodes_pipe.py --hash %s.sha | OMP_NUM_THREADS=1 %stree_check_fast - 4725 %s > %s.chk'
           % (name, timeout, D, nf, base, HERE, base, D, root, base))
    t0 = time.time(); running[name] = (t0, base); subprocess.run(['bash', '-c', cmd]); el = time.time() - t0; running.pop(name, None)
    summ = open(base + '.sum').read() if os.path.exists(base + '.sum') else ''; chk = open(base + '.chk').read() if os.path.exists(base + '.chk') else ''
    m = re.search(r'node 0: k=\d+ free=\d+ bound ([\d.]+) -> (\w+) after (\d+) bound evaluations, depth (\d+)', summ)
    if m: bound, status, evals = m.group(1), m.group(2), int(m.group(3))
    elif '# normals' in summ: bound, status, evals = 'node', 'CLOSED', 1
    else: bound, status, evals = '', ('TIMEOUT' if el >= timeout - 2 else 'ABORTED'), -1
    line = '%s node=%d child=%d [%s] k=%d free=%d root_bound=%s pbb=%s evals=%d gen_s=%.0f' % (tag, k, j, ' '.join(desc), kb, nfree, bound, status, evals, el)
    c = re.search(r': (\w+); tau = 4725; entries in the file (\d+); inner nodes (\d+), leaves (\d+) .*?depth (\d+), largest number of blocks at a leaf (\d+), largest leaf bound (\S+) = ([\d.]+)', chk)
    try: t = open(base + '.sha').read().split(); sha = t[0]; nbytes = int(t[1]); note = ' '.join(t[2:])
    except Exception: sha = '?'; nbytes = -1; note = 'no_hash_record'
    if status == 'CLOSED' and c and c.group(1) == 'OK' and not note:
        line += ' checker=fast-stream check=OK root_ok=True inner=%s leaves=%s depth=%s maxk=%s maxleaf=%s (%s) check_s=0 bytes=%d sha256=%s' % (c.group(3), c.group(4), c.group(5), c.group(6), c.group(7), c.group(8), nbytes, sha)
    elif status == 'CLOSED': line += ' checker=fast-stream check=FAILED %s %s' % (note, chk[:300].replace('\n', ' '))
    else: line += ' stream_bytes_so_far=%d' % nbytes
    emit(line); return line
def monitor():
    while True:
        time.sleep(600)
        for name, (t0, base) in sorted(running.items()):
            try: p = open(base + '.sha.progress').read().strip()
            except Exception: p = 'no progress record yet'
            print('# running %s: %s (elapsed %.0f s)' % (name, p, time.time() - t0), flush=True)
if __name__ == '__main__':
    todo = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]; timeout = int(sys.argv[2]); workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    RESULT = sys.argv[4] if len(sys.argv) > 4 else 'result_' + re.sub(r'^todo_', '', os.path.basename(sys.argv[1]))
    os.makedirs(OUT, exist_ok=True)
    for exe in ('pbb', 'tree_check_fast'):
        if not os.path.exists(D + exe): sys.exit('missing %s%s : build it first (see README.txt)' % (D, exe))
    def sh(c):
        try: return subprocess.run(['bash', '-c', c], capture_output=True, text=True).stdout.strip().replace('\n', ' ')
        except Exception: return '?'
    if not os.path.exists(RESULT) or os.path.getsize(RESULT) == 0:
        with open(RESULT, 'w') as f:
            f.write('# %s : results of dnodes_pipe.py %s (timeout %d s per child, %d at a time); started %s UTC\n' % (os.path.basename(RESULT), os.path.basename(sys.argv[1]), timeout, workers, time.strftime('%Y-%m-%d %H:%M', time.gmtime())))
            f.write('# machine: %s | %s | %s cores | %s\n' % (sh('hostname'), sh("grep -m1 'model name' /proc/cpuinfo | cut -d: -f2"), sh('nproc'), sh('g++ --version | head -1')))
            f.write('# sha256: pbb.cpp %s  tree_check_fast.cpp %s  dnodes_run.py %s  dnodes_pipe.py %s\n' % tuple(sh('sha256sum %s%s | cut -c1-64' % (HERE if n.endswith('.py') else D, n)) for n in ('pbb.cpp', 'tree_check_fast.cpp', 'dnodes_run.py', 'dnodes_pipe.py')))
    cache = {}; jobs = []
    for tag, k, j in todo:
        k = int(k); j = int(j)
        if tag not in cache: cache[tag] = dn.load(tag)
        nodes, idx = cache[tag]; ch = dn.children_of(nodes[k], dn.frees_of(tag, nodes[k], idx[k])); y, desc = ch[j]
        jobs.append((sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0), max(y) + 1, tag, k, j, y, desc))
    jobs.sort(key=lambda t: (t[0], t[1], t[2], t[3], t[4])); print('children to run:', len(jobs), '; results ->', RESULT, flush=True)
    threading.Thread(target=monitor, daemon=True).start()
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(workers) as ex:
        for line in ex.map(run, [(t, k, j, y, d, timeout) for _, _, t, k, j, y, d in jobs]): print(line[:420], flush=True)
    print('done', flush=True)
