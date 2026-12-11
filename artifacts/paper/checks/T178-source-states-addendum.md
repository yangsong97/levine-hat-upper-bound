# Addendum to `paper/checks/T178-source-states.zip`: the missing pipe driver is found

Reductions agent. **Version 2** (2026-11-18, 23:41 UTC by the author's machine clock). Version 1 was of 23:26 UTC (sha256 20060d1d515087d1eeaabc4a9a3cb7cb6c4bb46b6695ee12755b070ff53a460b). **Changes against version 1:** Section 6 is new (the second reading of the three checker states by the literature agent, and one correction of a sentence of `README.txt` of the archive, found by that reading); item 3 of Section 4 is brought up to date (the second reading exists). Sections 1, 2, 3 and 5 and items 1 and 2 of Section 4 are unchanged.

The archive `paper/checks/T178-source-states.zip` (sha256 49f4a2ad4e1182e525c69e87172290a9244ffa12a2892f288e504be4c6f83553, 87,182 bytes) is **not changed**. Its file `README.txt` says "NOT HELD: dnodes_pipe.py with the sha256 3a039887...". That sentence is out of date since 23:20 UTC: the file is now in the shared folder. This addendum says where, and compares it with what the archive holds. Everything below marked [computed] was computed by me on my machine from the files of the shared folder, in the minutes before the time above. Nothing here is new mathematics, and no claim of the paper changes.

## 1. What is now in the folder

Two runners of the six pipe machines of 12 November published the package as it stood on their machines (the orchestrator asked them for a file lookup; their machines had not been reset).

| archive | bytes | sha256 [computed] | runner, machine (from its `README.txt`) |
|---|---|---|---|
| `runners/T178-runner66-package.zip` | 11,664,962 | e5ef85f0dcc0704c59b65803048f743dd8e0898d520f604eb85ac9f729a341c4 | runner 66, host machine-29eb29d8 (the machine of `result_m9.txt`) |
| `runners/T178-runner61-package.zip` | 11,664,464 | e46734e42138b7b7e13fe28b82b36fe9c97c79f1b8c41bc62b14c8ebc418db1e | runner 61 (the machine of `result_m4.txt`; its report was awaited by the orchestrator when this was written) |

Members of both archives, with the sha256 that I computed. The first four are the values in the third header line of all six result files `result_m4.txt` to `result_m9.txt`.

| member | bytes | sha256 [computed; equal in both archives] |
|---|---|---|
| `dnodes_pipe.py` (**the file that was missing**) | 7,515 | 3a0398875d9a43f64b47fdf66c9264ad618e1efe76edb01b91d7c11d6a8b5858 |
| `dnodes_run.py` | 8,825 | a5b305a2824c2e920c7ff5e044bef60c93daa9818b179893b692e33bb361600b |
| `pbb.cpp` (version 16) | 14,187 | d3d26938a95b355766ae976464d24779026c2f32cdd71ba94f221ea92a0179c9 |
| `tree_check_fast.cpp` (rules (F), (D)) | 18,645 | 026ac9c9cecbdf7823461188bdf57caefdb19513e9b100874f307394ca4892d4 |
| `kindD-closures.zip`, **the first version of my archive**, as it went to the runners | 11,642,097 | b15a2b73305eea9fe2a142706861725c73168887b408bc410457ab32cb726508 |
| `result_m9.txt` (runner 66) | 927 | eee9811fc0905e54738710e825e1a5a1408e30453864fe4ca53527769dab4b37, the bytes of `reductions/kindD-pipe/result_m9.txt` |
| `result_m4.txt` (runner 61) | 928 | dfb0ac0cdba973ea0cc8ca403117014d78ff1c0b62b01124375f09ca5d04426c, the bytes of `reductions/kindD-pipe/result_m4.txt` |

`pbb.cpp` d3d26938... and `tree_check_fast.cpp` 026ac9c9... are, byte for byte, the files `states/pbb.version16.d3d26938.cpp` and `states/tree_check_fast.026ac9c9.cpp` of my archive (equal sha256). So the two states that I had taken from backups on my machine are confirmed by a copy from a machine that ran them; the comparison of the checker states in my archive (`diffs/`) therefore concerns the files that the pipe machines used.

Inside the first version of the archive (member `kindD-closures.zip` of runner 66's package, unpacked by me) [computed]:
- its members `dnodes_pipe.py`, `dnodes_run.py`, `pbb.cpp`, `tree_check_fast.cpp` have the four sha256 values above;
- `manifest.txt`: 1,013 lines after the header, 975 with `pbb=CLOSED` and 38 open. **Each of the 975 closed lines is, character for character, a line of `manifest.txt` of the present version 3 of the archive** (0369b4526caf4d753fabbb467fd6b46174f76b02bdf7f32f2979bb131e710590), and these are exactly the 975 lines of version 3 that have no field `checker=`;
- `trees/`: 900 files, 102,534,118 bytes; each has the sha256 of the file of the same name in version 3 (which has 915);
- the Python checker of the first version: `tree_check_stream.py` 22ed87b64dd91b8ed2a0e67b785448ae911c7542e8b47c9ce1daa77e9d349c9d, `tree_check.py` 4ddb72856f62607adb4fd81b44711d673f0bc4e274babbca69aebd9a9571a8ca, `pb_check.py` 792290d027e95a4741ab632f7475e91f30ddedf6cd7922e3cc8da0ea091ff265 (the last two are unchanged in version 3; `tree_check_stream.py` of version 3 is the state that knows rule (R));
- `__pycache__/dnodes_run.cpython-312.pyc`: its header names a source of 8,825 bytes with the modification time 2026-11-12 11:07:51 UTC, that is the state a5b305a2... .

## 2. The recovered `dnodes_pipe.py` against the copy that my archive holds as "related, not the missing file"

My archive has `states/RELATED_NOT_THE_MISSING_FILE.dnodes_pipe.cfd2ac54.py` (3,828 bytes, 42 lines, sha256 cfd2ac54ddb5a296c43f829f227e0a7755acb6e66d66c9e01ec3dc765458e93b): the pipe driver as it ran on my own machine. The recovered file has 7,515 bytes and 93 lines. The complete unified diff is below (117 lines of `diff -u`; 21 lines removed, 72 added). In words, read from the diff [read by me, the author of both]:
- the recovered file takes its directories from its own location and its inputs from the command line (todo file, time limit, number of pipelines, result file); the copy of my machine has the paths of my machine;
- the recovered file writes the three header lines of the result file (todo file and start time; machine; the sha256 of `pbb.cpp`, `tree_check_fast.cpp`, `dnodes_run.py`, `dnodes_pipe.py`, computed with `sha256sum` when the run starts), tests that the two binaries exist, and writes a progress line every ten minutes; the copy of my machine has none of this;
- **the first and the last part of the pipeline are the same commands in both**: `pbb raw 128 4724.9999999 rec 1 30` in dump mode with one thread, and `tree_check_fast - 4725 ROOT` with ROOT the block string of the child (function `canon` of `dnodes_run.py`). The middle part differs: the recovered file passes the stream through its own filter `dnodes_pipe.py --hash` (byte count and sha256 computed in Python; it leaves a note if the checker closed the pipe), the copy of my machine through `tee` to `sha256sum` and `wc -c`. In both, a line gets the words `check=OK` only if `pbb` reported the root as closed and the output of the checker has its line with the word OK, the threshold 4725 and the counts; the recovered file asks in addition that the hash filter left no note. The recovered file writes ABORTED for a pipeline that ended before its time limit without a result and TIMEOUT otherwise; the copy of my machine writes TIMEOUT for both.

```diff
--- dnodes_pipe.py cfd2ac54 (copy of my machine, in T178-source-states.zip)
+++ dnodes_pipe.py 3a039887 (recovered, runners/T178-runner66-package.zip)
@@ -1,42 +1,93 @@
 #!/usr/bin/env python3
-# dnodes_pipe.py TODO TIMEOUT [WORKERS] : closure of children of the kind-D class nodes WITHOUT storing the tree:
-#     pbb (depth-first dump to a pipe) | sha256 and byte count of the stream | tree_check_fast - 4725 ROOT     (stream mode, one pass)
-# TODO: lines "tag node child" (tag = dt|qd|dd, indices as in dnodes_run.py = child ids of designs' child lists).  Appends to dn/manifest.txt.
-import sys, os, re, subprocess, time, threading
-from concurrent.futures import ThreadPoolExecutor
+# dnodes_pipe.py TODO TIMEOUT [WORKERS] [RESULTFILE]
+#   Closure of children of the kind-D class nodes at tau = 4725 WITHOUT storing the tree.  For every child of TODO (lines "tag node child",
+#   tag = dt | qd | dd, indices = the child ids of children.txt) one pipeline is run:
+#       pbb (depth-first dump of the branching tree with the certificates)  |  sha256 + byte count of the stream  |  tree_check_fast - 4725 ROOT
+#   pbb writes the tree with ONE thread and no random choice, so the stream is the same on every run (byte count and sha256 are recorded).
+#   tree_check_fast reads the stream in one pass and checks it exactly (integers only): root = the child, every inner node has all its children,
+#   every leaf carries a valid certificate with bound <= 4725.  Only its verdict counts; pbb is not trusted.
+#   One line per child is appended to RESULTFILE (default: result_<TODO name>.txt) and to dn/manifest.txt.  TIMEOUT in seconds, per child.
+#   Memory: about 50 MB per pipeline.  Uses WORKERS pipelines at a time (default 4); each needs a little more than one core.
+import sys, os, re, subprocess, time, threading, hashlib
+HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
+if len(sys.argv) > 2 and sys.argv[1] == '--hash':          # internal: the middle of the pipeline (sha256 and byte count of the stream, passed on unchanged)
+    res = sys.argv[2]; h = hashlib.sha256(); n = 0; t0 = time.time(); last = t0; inp = sys.stdin.buffer; out = sys.stdout.buffer; note = ''
+    while True:
+        b = inp.read1(1 << 20)
+        if not b: break
+        h.update(b); n += len(b)
+        try: out.write(b)
+        except BrokenPipeError: note = ' checker_closed_the_pipe'; break
+        now = time.time()
+        if now - last >= 60:
+            last = now
+            with open(res + '.progress', 'w') as f: f.write('%d bytes after %.0f s\n' % (n, now - t0))
+    try: out.flush()
+    except BrokenPipeError: note = ' checker_closed_the_pipe'
+    with open(res, 'w') as f: f.write('%s %d%s\n' % (h.hexdigest(), n, note))
+    try: sys.stdout.close()
+    except Exception: pass
+    os._exit(0)
 import importlib.util
-spec = importlib.util.spec_from_file_location('dn', '/home/factory-user/work/hats/d6/ex/dnodes_run.py'); dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
-D = dn.D; OUT = dn.OUT; lock = threading.Lock()
+spec = importlib.util.spec_from_file_location('dn', HERE + 'dnodes_run.py'); dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
+D = dn.D; OUT = dn.OUT; lock = threading.Lock(); running = {}
+def emit(line):
+    with lock:
+        for fn in (RESULT, OUT + 'manifest.txt'):
+            with open(fn, 'a') as f: f.write(line + '\n')
 def run(job):
     tag, k, j, y, desc, timeout = job; name = '%s%03d_c%02d' % (tag, k, j); nf = OUT + name + '.node'; base = OUT + 'pipe_' + name
-    open(nf, 'w').write('6 ' + ' '.join(map(str, y)) + '\n'); root = dn.canon(y); nfree = sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0); kb = max(y) + 1
-    cmd = ('PBBDUMP=/dev/fd/3 PBBSRC=%s OMP_NUM_THREADS=1 timeout %d %spbb raw 128 4724.9999999 rec 1 30 < %s 3>&1 1>%s.sum | tee >(sha256sum > %s.sha) >(wc -c > %s.bytes) | OMP_NUM_THREADS=1 %stree_check_fast - 4725 %s > %s.chk'
-           % (name, timeout, D, nf, base, base, base, D, root, base))
-    t0 = time.time(); subprocess.run(['bash', '-c', cmd]); el = time.time() - t0; time.sleep(0.5)
+    with open(nf, 'w') as f: f.write('6 ' + ' '.join(map(str, y)) + '\n')
+    root = dn.canon(y); nfree = sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0); kb = max(y) + 1
+    for ext in ('.sum', '.sha', '.sha.progress', '.chk'):
+        if os.path.exists(base + ext): os.remove(base + ext)
+    cmd = ('PBBDUMP=/dev/fd/3 PBBSRC=%s OMP_NUM_THREADS=1 timeout %d %spbb raw 128 4724.9999999 rec 1 30 < %s 3>&1 1>%s.sum | python3 %sdnodes_pipe.py --hash %s.sha | OMP_NUM_THREADS=1 %stree_check_fast - 4725 %s > %s.chk'
+           % (name, timeout, D, nf, base, HERE, base, D, root, base))
+    t0 = time.time(); running[name] = (t0, base); subprocess.run(['bash', '-c', cmd]); el = time.time() - t0; running.pop(name, None)
     summ = open(base + '.sum').read() if os.path.exists(base + '.sum') else ''; chk = open(base + '.chk').read() if os.path.exists(base + '.chk') else ''
     m = re.search(r'node 0: k=\d+ free=\d+ bound ([\d.]+) -> (\w+) after (\d+) bound evaluations, depth (\d+)', summ)
     if m: bound, status, evals = m.group(1), m.group(2), int(m.group(3))
     elif '# normals' in summ: bound, status, evals = 'node', 'CLOSED', 1
-    else: bound, status, evals = '', 'TIMEOUT', -1
+    else: bound, status, evals = '', ('TIMEOUT' if el >= timeout - 2 else 'ABORTED'), -1
     line = '%s node=%d child=%d [%s] k=%d free=%d root_bound=%s pbb=%s evals=%d gen_s=%.0f' % (tag, k, j, ' '.join(desc), kb, nfree, bound, status, evals, el)
     c = re.search(r': (\w+); tau = 4725; entries in the file (\d+); inner nodes (\d+), leaves (\d+) .*?depth (\d+), largest number of blocks at a leaf (\d+), largest leaf bound (\S+) = ([\d.]+)', chk)
-    try: sha = open(base + '.sha').read().split()[0]; nbytes = int(open(base + '.bytes').read().split()[0])
-    except Exception: sha = '?'; nbytes = -1
-    if status == 'CLOSED' and c and c.group(1) == 'OK':
+    try: t = open(base + '.sha').read().split(); sha = t[0]; nbytes = int(t[1]); note = ' '.join(t[2:])
+    except Exception: sha = '?'; nbytes = -1; note = 'no_hash_record'
+    if status == 'CLOSED' and c and c.group(1) == 'OK' and not note:
         line += ' checker=fast-stream check=OK root_ok=True inner=%s leaves=%s depth=%s maxk=%s maxleaf=%s (%s) check_s=0 bytes=%d sha256=%s' % (c.group(3), c.group(4), c.group(5), c.group(6), c.group(7), c.group(8), nbytes, sha)
-    elif status == 'CLOSED': line += ' checker=fast-stream check=FAILED ' + chk[:200].replace('\n', ' ')
+    elif status == 'CLOSED': line += ' checker=fast-stream check=FAILED %s %s' % (note, chk[:300].replace('\n', ' '))
     else: line += ' stream_bytes_so_far=%d' % nbytes
-    with lock:
-        with open(OUT + 'manifest.txt', 'a') as f: f.write(line + '\n')
-    return line
+    emit(line); return line
+def monitor():
+    while True:
+        time.sleep(600)
+        for name, (t0, base) in sorted(running.items()):
+            try: p = open(base + '.sha.progress').read().strip()
+            except Exception: p = 'no progress record yet'
+            print('# running %s: %s (elapsed %.0f s)' % (name, p, time.time() - t0), flush=True)
 if __name__ == '__main__':
     todo = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]; timeout = int(sys.argv[2]); workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
+    RESULT = sys.argv[4] if len(sys.argv) > 4 else 'result_' + re.sub(r'^todo_', '', os.path.basename(sys.argv[1]))
+    os.makedirs(OUT, exist_ok=True)
+    for exe in ('pbb', 'tree_check_fast'):
+        if not os.path.exists(D + exe): sys.exit('missing %s%s : build it first (see README.txt)' % (D, exe))
+    def sh(c):
+        try: return subprocess.run(['bash', '-c', c], capture_output=True, text=True).stdout.strip().replace('\n', ' ')
+        except Exception: return '?'
+    if not os.path.exists(RESULT) or os.path.getsize(RESULT) == 0:
+        with open(RESULT, 'w') as f:
+            f.write('# %s : results of dnodes_pipe.py %s (timeout %d s per child, %d at a time); started %s UTC\n' % (os.path.basename(RESULT), os.path.basename(sys.argv[1]), timeout, workers, time.strftime('%Y-%m-%d %H:%M', time.gmtime())))
+            f.write('# machine: %s | %s | %s cores | %s\n' % (sh('hostname'), sh("grep -m1 'model name' /proc/cpuinfo | cut -d: -f2"), sh('nproc'), sh('g++ --version | head -1')))
+            f.write('# sha256: pbb.cpp %s  tree_check_fast.cpp %s  dnodes_run.py %s  dnodes_pipe.py %s\n' % tuple(sh('sha256sum %s%s | cut -c1-64' % (HERE if n.endswith('.py') else D, n)) for n in ('pbb.cpp', 'tree_check_fast.cpp', 'dnodes_run.py', 'dnodes_pipe.py')))
     cache = {}; jobs = []
     for tag, k, j in todo:
         k = int(k); j = int(j)
         if tag not in cache: cache[tag] = dn.load(tag)
         nodes, idx = cache[tag]; ch = dn.children_of(nodes[k], dn.frees_of(tag, nodes[k], idx[k])); y, desc = ch[j]
         jobs.append((sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0), max(y) + 1, tag, k, j, y, desc))
-    jobs.sort(key=lambda t: (t[0], t[1], t[2], t[3], t[4])); print('children to run:', len(jobs), flush=True)
+    jobs.sort(key=lambda t: (t[0], t[1], t[2], t[3], t[4])); print('children to run:', len(jobs), '; results ->', RESULT, flush=True)
+    threading.Thread(target=monitor, daemon=True).start()
+    from concurrent.futures import ThreadPoolExecutor
     with ThreadPoolExecutor(workers) as ex:
-        for line in ex.map(run, [(t, k, j, y, d, timeout) for _, _, t, k, j, y, d in jobs]): print(line[:300], flush=True)
+        for line in ex.map(run, [(t, k, j, y, d, timeout) for _, _, t, k, j, y, d in jobs]): print(line[:420], flush=True)
+    print('done', flush=True)
```

For completeness, the recovered file against the state that version 3 of the archive publishes (`dnodes_pipe.py` eeb4fb2d7666b1af61bb39985e71c2d6aa4165b6e69a0a38b787b31653f9bd97, 8,292 bytes), which is the state after rule (R) was added (81 lines of `diff -u`):

```diff
--- dnodes_pipe.py 3a039887 (recovered)
+++ dnodes_pipe.py eeb4fb2d (reductions/kindD-closures.zip, version 3)
@@ -7,6 +7,9 @@
 #   tree_check_fast reads the stream in one pass and checks it exactly (integers only): root = the child, every inner node has all its children,
 #   every leaf carries a valid certificate with bound <= 4725.  Only its verdict counts; pbb is not trusted.
 #   One line per child is appended to RESULTFILE (default: result_<TODO name>.txt) and to dn/manifest.txt.  TIMEOUT in seconds, per child.
+#   Rules: by default pbb closes nodes by (D)/(F) only.  A TODO line "tag node child DFR" (fourth column), or the environment variable
+#   DN_RULES=DFR for all lines without a fourth column, makes pbb also use rule (R) (Theorem R; record "RULER", reductions/rule-R-record.md);
+#   the checker accepts both kinds of trees.  The result line then has rules=DFR and rleaves=<n> (leaves closed by rule (R)).
 #   Memory: about 50 MB per pipeline.  Uses WORKERS pipelines at a time (default 4); each needs a little more than one core.
 import sys, os, re, subprocess, time, threading, hashlib
 HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
@@ -30,18 +33,18 @@
     os._exit(0)
 import importlib.util
 spec = importlib.util.spec_from_file_location('dn', HERE + 'dnodes_run.py'); dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
-D = dn.D; OUT = dn.OUT; lock = threading.Lock(); running = {}
+D = dn.D; OUT = dn.OUT; lock = threading.Lock(); running = {}; RULES = os.environ.get('DN_RULES', 'DF'); assert RULES in ('DF', 'DFR')
 def emit(line):
     with lock:
         for fn in (RESULT, OUT + 'manifest.txt'):
             with open(fn, 'a') as f: f.write(line + '\n')
 def run(job):
-    tag, k, j, y, desc, timeout = job; name = '%s%03d_c%02d' % (tag, k, j); nf = OUT + name + '.node'; base = OUT + 'pipe_' + name
+    tag, k, j, y, desc, timeout, RULES = job; name = '%s%03d_c%02d' % (tag, k, j); nf = OUT + name + '.node'; base = OUT + 'pipe_' + name
     with open(nf, 'w') as f: f.write('6 ' + ' '.join(map(str, y)) + '\n')
     root = dn.canon(y); nfree = sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0); kb = max(y) + 1
     for ext in ('.sum', '.sha', '.sha.progress', '.chk'):
         if os.path.exists(base + ext): os.remove(base + ext)
-    cmd = ('PBBDUMP=/dev/fd/3 PBBSRC=%s OMP_NUM_THREADS=1 timeout %d %spbb raw 128 4724.9999999 rec 1 30 < %s 3>&1 1>%s.sum | python3 %sdnodes_pipe.py --hash %s.sha | OMP_NUM_THREADS=1 %stree_check_fast - 4725 %s > %s.chk'
+    cmd = (('PBBRULER=1 ' if RULES == 'DFR' else '') + 'PBBDUMP=/dev/fd/3 PBBSRC=%s OMP_NUM_THREADS=1 timeout %d %spbb raw 128 4724.9999999 rec 1 30 < %s 3>&1 1>%s.sum | python3 %sdnodes_pipe.py --hash %s.sha | OMP_NUM_THREADS=1 %stree_check_fast - 4725 %s > %s.chk'
            % (name, timeout, D, nf, base, HERE, base, D, root, base))
     t0 = time.time(); running[name] = (t0, base); subprocess.run(['bash', '-c', cmd]); el = time.time() - t0; running.pop(name, None)
     summ = open(base + '.sum').read() if os.path.exists(base + '.sum') else ''; chk = open(base + '.chk').read() if os.path.exists(base + '.chk') else ''
@@ -50,11 +53,13 @@
     elif '# normals' in summ: bound, status, evals = 'node', 'CLOSED', 1
     else: bound, status, evals = '', ('TIMEOUT' if el >= timeout - 2 else 'ABORTED'), -1
     line = '%s node=%d child=%d [%s] k=%d free=%d root_bound=%s pbb=%s evals=%d gen_s=%.0f' % (tag, k, j, ' '.join(desc), kb, nfree, bound, status, evals, el)
+    rl = re.search(r'leaves closed by rule \(R\): (\d+)', chk)
     c = re.search(r': (\w+); tau = 4725; entries in the file (\d+); inner nodes (\d+), leaves (\d+) .*?depth (\d+), largest number of blocks at a leaf (\d+), largest leaf bound (\S+) = ([\d.]+)', chk)
     try: t = open(base + '.sha').read().split(); sha = t[0]; nbytes = int(t[1]); note = ' '.join(t[2:])
     except Exception: sha = '?'; nbytes = -1; note = 'no_hash_record'
     if status == 'CLOSED' and c and c.group(1) == 'OK' and not note:
         line += ' checker=fast-stream check=OK root_ok=True inner=%s leaves=%s depth=%s maxk=%s maxleaf=%s (%s) check_s=0 bytes=%d sha256=%s' % (c.group(3), c.group(4), c.group(5), c.group(6), c.group(7), c.group(8), nbytes, sha)
+        if RULES != 'DF': line += ' rules=%s rleaves=%s' % (RULES, rl.group(1) if rl else '?')
     elif status == 'CLOSED': line += ' checker=fast-stream check=FAILED %s %s' % (note, chk[:300].replace('\n', ' '))
     else: line += ' stream_bytes_so_far=%d' % nbytes
     emit(line); return line
@@ -66,7 +71,7 @@
             except Exception: p = 'no progress record yet'
             print('# running %s: %s (elapsed %.0f s)' % (name, p, time.time() - t0), flush=True)
 if __name__ == '__main__':
-    todo = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]; timeout = int(sys.argv[2]); workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
+    todo = [(l.split() + [RULES])[:4] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]; timeout = int(sys.argv[2]); workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
     RESULT = sys.argv[4] if len(sys.argv) > 4 else 'result_' + re.sub(r'^todo_', '', os.path.basename(sys.argv[1]))
     os.makedirs(OUT, exist_ok=True)
     for exe in ('pbb', 'tree_check_fast'):
@@ -76,18 +81,18 @@
         except Exception: return '?'
     if not os.path.exists(RESULT) or os.path.getsize(RESULT) == 0:
         with open(RESULT, 'w') as f:
-            f.write('# %s : results of dnodes_pipe.py %s (timeout %d s per child, %d at a time); started %s UTC\n' % (os.path.basename(RESULT), os.path.basename(sys.argv[1]), timeout, workers, time.strftime('%Y-%m-%d %H:%M', time.gmtime())))
+            f.write('# %s : results of dnodes_pipe.py %s (default rules %s; timeout %d s per child, %d at a time); started %s UTC\n' % (os.path.basename(RESULT), os.path.basename(sys.argv[1]), RULES, timeout, workers, time.strftime('%Y-%m-%d %H:%M', time.gmtime())))
             f.write('# machine: %s | %s | %s cores | %s\n' % (sh('hostname'), sh("grep -m1 'model name' /proc/cpuinfo | cut -d: -f2"), sh('nproc'), sh('g++ --version | head -1')))
             f.write('# sha256: pbb.cpp %s  tree_check_fast.cpp %s  dnodes_run.py %s  dnodes_pipe.py %s\n' % tuple(sh('sha256sum %s%s | cut -c1-64' % (HERE if n.endswith('.py') else D, n)) for n in ('pbb.cpp', 'tree_check_fast.cpp', 'dnodes_run.py', 'dnodes_pipe.py')))
     cache = {}; jobs = []
-    for tag, k, j in todo:
-        k = int(k); j = int(j)
+    for tag, k, j, rules in todo:
+        k = int(k); j = int(j); assert rules in ('DF', 'DFR')
         if tag not in cache: cache[tag] = dn.load(tag)
         nodes, idx = cache[tag]; ch = dn.children_of(nodes[k], dn.frees_of(tag, nodes[k], idx[k])); y, desc = ch[j]
-        jobs.append((sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0), max(y) + 1, tag, k, j, y, desc))
+        jobs.append((sum(1 for a in range(1, 64) if y[2 * (a - 1)] < 0), max(y) + 1, tag, k, j, y, desc, rules))
     jobs.sort(key=lambda t: (t[0], t[1], t[2], t[3], t[4])); print('children to run:', len(jobs), '; results ->', RESULT, flush=True)
     threading.Thread(target=monitor, daemon=True).start()
     from concurrent.futures import ThreadPoolExecutor
     with ThreadPoolExecutor(workers) as ex:
-        for line in ex.map(run, [(t, k, j, y, d, timeout) for _, _, t, k, j, y, d in jobs]): print(line[:420], flush=True)
+        for line in ex.map(run, [(t, k, j, y, d, timeout, r) for _, _, t, k, j, y, d, r in jobs]): print(line[:420], flush=True)
     print('done', flush=True)
```

## 3. `dnodes_run.py`: the state of the pipe machines against the state of the pass with rule (R)

The pipe machines used a5b305a2... (8,825 bytes; the published one, also in version 3 of the archive). The header of `result_R_open.txt`, the pass with rule (R) on my machine, names a11026e9db7022add9af1f3d57b90f40f25103d949ca3bdd4f4272ff9828fdf2 (8,708 bytes; `states/dnodes_run.a11026e9.py` of my archive). The complete unified diff, from a11026e9... to a5b305a2..., is one place: the line that sets the directories.

```diff
--- dnodes_run.py a11026e9 (pass with rule (R))
+++ dnodes_run.py a5b305a2 (pipe machines; published)
@@ -9,7 +9,8 @@
 # Each child satisfies (N1); it is closed by pbb (rules (D), (F)) and the tree is checked exactly by tree_check_stream.py (root = the child).
 import sys, os, re, subprocess, time, hashlib, threading
 from concurrent.futures import ThreadPoolExecutor
-D = '/home/factory-user/work/hats/d6/'; KD = '/tmp/kd/universal-nodes-D/'; OUT = D + 'ex/dn/'
+HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
+D = HERE; KD = HERE + 'nodes/'; OUT = os.environ.get('DN_OUT', HERE + 'dn/')     # programs; node files of structure/universal-nodes-D.zip; work directory
 FILES = {'dt': 'd_top_classes', 'qd': 'bstar_d_classes', 'dd': 'd_d_classes'}
 DIG = '0123456789abcdefghijklmnopqrstuvwxyz'
 CHECKER = os.environ.get('CHECKER', 'py')          # py: tree_check_stream.py; fast: tree_check_fast (C++, the same rules)
```

The functions that the pipe driver takes from this file (`load`, `frees_of`, `children_of`, `canon`: the list of the children and the root string of each child) are identical in the two states.

## 4. What stays open

1. **The checker of the 975 lines of the first pass follows from no record**, as before. The recovered first version of the archive does not change this. One observation that I had not stated before [read by me in the two files]: both held states of `dnodes_run.py` (a11026e9... of 10:42:20 UTC and a5b305a2...) write a field `checker=` into the line of every closed child (line 98 of a5b305a2...), and the 975 lines have no such field, in the first version of the manifest as in version 3. So these lines were written by a state of the driver from before 10:42:20 UTC on 12 November that no archive holds, or the field was taken out when the manifest was put together; no record says which. The head comment of both held states says "the tree is checked exactly by tree_check_stream.py", and their default is the Python checker. My reading in `README.txt` of the archive ("very probably the Python checker `tree_check_stream.py` with `pb_check.py`", from the driver's default and from the recorded check times) is unchanged, and it remains a reading, not a record.
2. Claim C11 of the paper does not rest on any of these readings. For (T178) it rests on the trees of the designs agent's generator for all 1,013 children, accepted by Verifier 2's checkers; my 935 trees accepted by Verifier 2's checker are a second family; of my other 78, 75 were produced and read again on 18 November with the published programs (equal to the manifest), and 3 were read only by the state 026ac9c9... on a pipe machine (`README.txt` of the archive, last part).
3. Not done: I did not build or run the recovered files. Sections 1 to 5 of this addendum are by the author of the programs. The second reading of the three checker states by the literature agent exists now (Section 6); it does not cover the recovered driver, the diffs of `pbb.cpp` and of `dnodes_run.py`, and the comparisons of Sections 2 and 3 above.

## 5. Files used

`runners/T178-runner66-package.zip`, `runners/T178-runner61-package.zip` (above); `reductions/kindD-closures.zip` version 3, 0369b4526caf4d753fabbb467fd6b46174f76b02bdf7f32f2979bb131e710590; `paper/checks/T178-source-states.zip`, 49f4a2ad4e1182e525c69e87172290a9244ffa12a2892f288e504be4c6f83553; `reductions/kindD-pipe/result_m4.txt`, `result_m9.txt`. `literature/T178-states-reading.md` (above).

## 6. The second reading of the three checker states, and one correction of `README.txt` of the archive (added in version 2)

The literature agent, which wrote none of these programs, read the three states of `tree_check_fast.cpp` and their diffs and ran them: `literature/T178-states-reading.md` (sha256 1bb6b09e9de8637d866f83f402d336346b04dced5beaf16195e0322f1d59d9af; tests in `literature/T178-states-reading-tests.zip`, sha256 622b8e97472d502a568e8fd64b3db65196416136ac683eaa43b0830071f89bf2). Its verdict, in its words: "the author's reading is right, with one small correction (1.2). No difference between the states touches the certificate arithmetic, the comparison with the threshold, the root, or the generation of the children."

**The correction.** `README.txt` of `T178-source-states.zip`, part (a), says that the function `analyse` of the state 026ac9c9... differs from the published one in three places: "the initialiser of the result, the reading of a RULER line with the entry number, the line that hands such an entry to analyseR". **Wrong in one detail: the entry number is read in the first of the three lines (the initialiser), not in the second.** Right: (i) the first line of the function lacks the result field for rule (R), the pointers to a `RULER` record and the reading of the entry number; (ii) the line that recognises a `RULER` line is absent; (iii) the line that hands the entry to `analyseR` is absent. I looked the three lines up again in `diffs/tree_check_fast.026ac9c9_to_189a8b39.diff` of the archive: the reader is right. Nothing follows from the correction. The archive stays unchanged; this section is the correction.

**What the second reading adds** (its Sections 1.4 and 2; all [tested] by it):
- Four differences between the states touch what is accepted (its D1 to D4): a `RULER` line in an entry judged as a leaf (026ac9c9... ignores it and judges the entry by rule (D) from its weights; the two later states judge it by rule (R) alone); `BRANCH` and `RULER` in one entry of a stream (026ac9c9...: inner node; the others refuse); a `SYM` line (ignored by the two earlier states; rule (S) in the published one); the third argument `-` (the two earlier states compare it with the root and refuse; the published state reads it as "no root given"). A fifth difference (D5) is in the counts of the result line only.
- For an input without a line beginning `RULER ` or `SYM `, called with a root other than `-`, the three states execute the same statements. An acceptance by 026ac9c9... is one by the statements for (F), (D) of the published checker; one by 189a8b39..., by those for (F), (D), (R).
- The defect "no upper limit on $W$" is in all three states alike (the constructed stream of `paper/checks/checker-W-defect.zip` is accepted at 3100 by all three).
- The 915 stored trees of `reductions/kindD-closures.zip`: the published state and 189a8b39... accept all 915 with the numbers of the manifest; 026ac9c9... accepts the 900 without `RULER` lines with the same numbers and refuses the 15 that have them. This is the outcome of my own re-reading (`README.txt` of the archive, part (c)), now by a second agent.
- 6,000 damaged inputs without `RULER` or `SYM` lines, both modes: the three states agree in all 12,000 cases.

**What the second reading lists as not checked** (its Section 3):
- that the programs run on the other machines were built from these sources (it checked that the headers of the result files name the hashes); the compiler options there;
- how the driver of the pipe machines called the checker: when the reading was written the driver `dnodes_pipe.py` 3a039887... was not in the folder. It is there now (Section 1), and Section 2 above gives the call as I read it in the recovered file (`tree_check_fast - 4725 ROOT`, with ROOT the block string of the child; a line gets `check=OK` only with the checker's line of acceptance). That is the reading of the author; the orchestrator has said that the reader will add its own;
- the 23 trees that are not stored (10 of the pipe machines, 13 with rule (R)). For the 10 it infers from the sources that 026ac9c9... ran the published statements on them, because the generator state of the pipe machines (`pbb.cpp` version 16) contains neither `RULER` nor `SYM`: "an inference from sources, not a run";
- whether the rules (D), (R), (S) as coded are right, and my bound for the range of $W$: not examined; it read the differences between the states only;
- no comparison of machine code; one compiler, one machine; the diffs of `pbb.cpp` and `dnodes_run.py` were not read by it.
