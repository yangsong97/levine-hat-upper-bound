#!/usr/bin/env python3
"""runs_table.py: reads the published logs of the runs behind C1 to C4 that used programs of the literature agent and
prints, for each run, the fields that show that the work was done, against expected values where one exists.
Written on 18 Nov 2026 for literature/integer-ranges.md.  Reads only published zips of the shared folder (argument 1 =
the local copy of the shared folder), the rerun kit's compare_rerun.py and the logs of rootcheck3.py in this directory."""
import zipfile, re, glob, os, sys, collections, subprocess, tempfile
from fractions import Fraction as Fr
S = sys.argv[1]; D = S + '/literature'
HERE = os.path.dirname(os.path.abspath(__file__))
def P(*a): print(*a)
# ---------------------------------------------------------------- expected values
zf = zipfile.ZipFile(D + '/d4list-F4720-run.zip')
PF = [(int(t[0]), int(t[2])) for t in (l.split() for l in zf.read('F4720.pairfree.orbits_solvers_format').decode().split('\n')) if t]
P("A. EXPECTED VALUES from the pair-free level-4 list of floor 4720 (d4list-F4720-run.zip, member F4720.pairfree.orbits_solvers_format):", len(PF), "orbits")
def exp_roots(tau): return sum(1 for n, _ in PF if Fr(448 * n, 2**30) > tau)
def exp_list(floorN): 
    v = [(n, sz) for n, sz in PF if n > floorN]; return (sum(sz for _, sz in v), len(set(n for n, _ in v)), len(v))
for t in (Fr(4760), Fr(4750), Fr(4746), Fr(4744), Fr(4742), Fr(4740), Fr(18803685, 3968), Fr(4723), Fr(4722)): P(f"   pair-free orbits with value > {t}: {exp_roots(t)}")
for fl, name in ((11408506880, '4760'), (11391729664, '4753'), (11374952448, '4746'), (11365365467, 'floor(4742*2^30/448)')):
    m, lv, no = exp_list(fl); P(f"   floor N = {fl} ({name}): {no} orbits, {m} labelled members (sum of the orbit sizes), {lv} distinct values (levels)")
    assert fl == int(Fr(name.split('*')[0].replace('floor(', '')) * 2**30 / 448) if name[0] != 'f' else fl == (4742 * 2**30) // 448
rc = {}
for f in ('rootcheck3_317.log', 'rootcheck3_80576.log'):
    for m in re.finditer(r'^L = (\d+): .*?: (\d+) in the whole table, (\d+) in the file, on (\d+) lines', open(HERE + '/' + f).read(), re.M): rc[int(m.group(1))] = (int(m.group(2)), int(m.group(4)), f)
P("   level-3 roots by rootcheck3.py (L: partitions in the table, root lines):", {k: v[:2] for k, v in sorted(rc.items())})
# ---------------------------------------------------------------- d4bb / d4list
P("\nB. d4bb AND d4list LOGS (C1, C3)")
def info(s):
    g = lambda p: (re.search(p, s, re.M).group(1) if re.search(p, s, re.M) else None)
    return dict(L=g(r'^L = (\d+):'), need=g(r': (\d+) in table'), have=g(r'in table, (\d+) in orbit file'), roots=g(r'roots used: (\d+)'), tasks=g(r'^tasks: (\d+)'),
        threads=g(r'^tasks: \d+ \(depth \d+\), threads (\d+)'), kernel=g(r'kernel symmetry (\w+)'), gen=g(r'^task-generation nodes: (\d+)'), nodes=g(r'^nodes \(placements tried\): (\d+)'),
        leaves=g(r'^leaves \(complete.*\): (\d+)'), written=g(r'leaves written: (\d+)'), viol=g(r'must be 0\): (\d+)'), shard=g(r'^SHARD (\d+) of (?:\d+)'), M=g(r'^SHARD \d+ of (\d+)'),
        rev=g(r'^d4list (revision \d)'), best=g(r'^best leaf: N30 = (\d+)'), res=g(r'^(RESULT.*)$'), el=g(r'^elapsed ([\d.]+)'))
def exp_r(L): return rc.get(int(L), (None, None))
for z, names in (('baseline-code-logs.zip', ['logs/d4_L40.log', 'logs/d4_L56.log', 'logs/d4_L72.log', 'logs/d4_L72_kernel.log']),
                 ('d4-lists-code-logs.zip', ['logs/d4list_F4760.log', 'logs/d4list_F4750.log', 'logs/d4list_F4740.log', 'logs/d4list_F4730.log'])):
    zf = zipfile.ZipFile(D + '/' + z)
    for n in names:
        r = info(zf.read(n).decode()); e = exp_r(r['L'])
        ok = (int(r['roots']) == e[1] and int(r['need']) == e[0] == int(r['have']) and int(r['threads']) >= 1 and int(r['nodes']) > int(r['tasks']) and r['res'] is not None and r['el'] is not None)
        P(f"   {z}:{n}: L={r['L']}, threads {r['threads']}, roots used {r['roots']} (expected {e[1]}), partitions in table/in root file {r['need']}/{r['have']} (expected {e[0]}), tasks {r['tasks']}, nodes {r['nodes']}, complete partitions reached {r['leaves']}, written {r['written']}, kernel {r['kernel']}, best leaf N30 {r['best']}, finished {'yes' if r['el'] else 'NO'} -> {'as expected' if ok else 'PROBLEM'}")
for z in ('d4list-F4720-run.zip', 'd4list-F4724-shards-orchestrator.zip', 'd4list-F4724-shards-runner2.zip'):
    zf = zipfile.ZipFile(D + '/' + z); R = []
    for n in sorted(zf.namelist()):
        if re.search(r'shard_\d+_\d+\.log$', n): R.append(info(zf.read(n).decode()))
    f = lambda k: sorted(set(r[k] for r in R)); L = f('L')[0]; e = exp_r(L); M = int(f('M')[0])
    ok = (f('roots') == [str(e[1])] and f('need') == f('have') == [str(e[0])] and all(int(r['threads']) >= 1 for r in R) and all(int(r['nodes']) > int(r['gen']) for r in R) and all(r['el'] for r in R) and len(f('tasks')) == 1 and f('viol') == ['0'])
    P(f"   {z}: {len(R)} shard logs of {M}, indices {sorted(int(r['shard']) for r in R) if len(R) < 12 else 'all 0..%d' % (M - 1) if sorted(int(r['shard']) for r in R) == list(range(M)) else 'INCOMPLETE'}; L={L}; threads {f('threads')}; roots used {f('roots')} (expected {e[1]}); in table/in root file {f('need')}/{f('have')} (expected {e[0]}); tasks {f('tasks')}; task-generation nodes {f('gen')}; {f('rev')}; kernel {f('kernel')}; violations {f('viol')}; nodes: sum {sum(int(r['nodes']) for r in R)}, smallest shard {min(int(r['nodes']) for r in R)}; complete partitions reached {sum(int(r['leaves']) for r in R)}; written {sum(int(r['written'] or 0) for r in R)} -> {'as expected' if ok else 'PROBLEM'}")
zf = zipfile.ZipFile(D + '/d4list-F4720-run.zip'); cs = zf.read('check_shards.log').decode()
P("   d4list-F4720-run.zip:check_shards.log, last lines:"); [P("      " + l[:230]) for l in cs.strip().split('\n')[-6:]]
for m in ('F4720.orbits', 'F4720.pairfree.orbits', 'F4720.orbits_solvers_format', 'F4720.pairfree.orbits_solvers_format'): P(f"      lines of {m}: {zf.read(m).count(bytes([10]))}")
# ---------------------------------------------------------------- the lists of the floors 4750 and 4760 (C3 in version 2 of the outline)
P("\nB2. THE LISTS OF THE FLOORS 4760, 4750 AND 4740 (d4-lists-orbits.zip) against the cut of the pair-free list of floor 4720 and against the solvers' lists")
import hashlib
zo = zipfile.ZipFile(D + '/d4-lists-orbits.zip'); big = [l for l in zipfile.ZipFile(D + '/d4list-F4720-run.zip').read('F4720.pairfree.orbits_solvers_format').decode().split('\n') if l.strip()]
pfree = lambda lab: all(lab[2 * k] != lab[2 * k + 1] for k in range(15)); hh = lambda L: hashlib.sha256(('\n'.join(L) + '\n').encode()).hexdigest()
sol50 = [l for l in zipfile.ZipFile(S + '/solvers/lists/d4_list_f4750.zip').read('orbits.txt').decode().split('\n') if l.strip()]
for fl in (4760, 4750, 4740):
    mine = [l for l in zo.read(f'F{fl}.orbits_solvers_format').decode().split('\n') if l.strip()]; pf = [l for l in mine if pfree(l.split()[4])]
    c = [l for l in big if 448 * int(l.split()[0]) > fl * 2**30]; sc = [l for l in sol50 if 448 * int(l.split()[0]) > fl * 2**30] if fl >= 4750 else None
    P(f"   floor {fl}: my list (one run of d4list revision 1) has {len(mine)} orbits, {len(pf)} of them pair-free, sha256 of the pair-free lines {hh(pf)}")
    P(f"        cut at {fl} of the pair-free list of floor 4720 (40 shards, revision 2): {len(c)} lines, identical: {pf == c}")
    if sc is not None: P(f"        cut at {fl} of the solvers' list of floor 4750 (solvers/lists/d4_list_f4750.zip, orbits.txt, {len(sol50)} lines): {len(sc)} lines, identical to my pair-free lines: {pf == sc}")
# ---------------------------------------------------------------- bb5V rerun
P("\nC. RERUN OF bb5V (C2, producer): compare_rerun.py on the logs of the three machines")
tmp = tempfile.mkdtemp(prefix='rr'); dirs = []
for x in 'ABC':
    zipfile.ZipFile(f'{D}/rerun-d5-logs-{x}.zip').extractall(f'{tmp}/{x}'); dirs += [d for d in glob.glob(f'{tmp}/{x}/*') if os.path.isdir(d)]
zipfile.ZipFile(D + '/yangsong97-levine-hat-bounds-22a8342.zip').extractall(tmp + '/Y'); zipfile.ZipFile(D + '/rerun-d5-kit.zip').extractall(tmp + '/kit')
repo = glob.glob(tmp + '/Y/*/results')[0][:-8]; cr = glob.glob(tmp + '/kit/*/compare_rerun.py')[0]
p = subprocess.run([sys.executable, cr, repo] + dirs, capture_output=True, text=True)
P("   exit status", p.returncode); [P("   " + l[:200]) for l in p.stdout.strip().split('\n')[-3:]]
vals = collections.Counter(); logs = [f for d in dirs for f in glob.glob(d + '/c*.log')]
for f in logs:
    s = open(f).read()
    for lab, pat in (('roots', r'; roots = (\d+)'), ('total tasks', r'^total tasks generated: (\d+)'), ('labelled partitions of the level lists', r'^level lists: (\d+) labelled'), ('levels of the level lists', None), ('violations', r'violations\(H5>tau\)=(\d+)'), ('consistency failures', r'consistencyFail=(\d+)')):
        if pat: m = re.search(pat, s, re.M); vals[(lab, m.group(1) if m else None)] += 1
        else: m = re.search(r'^level lists: \d+ labelled partitions;(.*) floor', s, re.M); vals[(lab, str(len(m.group(1).split())) if m else None)] += 1
P(f"   {len(logs)} chunk logs; values of the fields (field, value): number of logs"); [P("      ", k, v) for k, v in sorted(vals.items())]
P(f"   expected: roots {exp_roots(Fr(4760))} pair-free ... note: the roots of bb5V are all orbits above 4760, pair-free or not; the list of floor 4760 has {exp_list(11408506880)[0]} labelled pair-free members")
# ---------------------------------------------------------------- hsearch
P("\nD. hsearch LOGS (C2 check at tau 4760 / Gamma 224; C4 check: the list run at 18803685/3968)")
rootre = re.compile(r'^root (\d+): N=(\d+) K=(\d+) omega=[\d.]+\s+(CLOSED AT ROOT)?\s*tasks (\d+) \(run (\d+)\) \| nodes d1\.\.d4\+: (\d+) (\d+) (\d+) (\d+) \| scored exactly (\d+), found (\d+)')
allz = sorted(glob.glob(D + '/runs/*.zip')) + [D + '/d5-engine-code-logs.zip']
nlog = 0; nroot = 0; zero = 0; maxK = {4: 0, 5: 0}; nz = collections.defaultdict(list); groups = collections.defaultdict(list); pens = 0; oms = 0
for z in allz:
    zf = zipfile.ZipFile(z); bz = os.path.basename(z)
    for name in zf.namelist():
        if not re.search(r'\.(log|txt|out)$', name) or zf.getinfo(name).file_size > 60_000_000: continue
        s = zf.read(name).decode('utf-8', 'replace')
        m0 = re.search(r'^(hsearch\d*) d=(\d).*list: (\d+) members, (\d+) levels, floor N = (\d+)', s, re.M)
        if not m0: continue
        d = int(m0.group(2)); rl = [m for m in map(rootre.match, s.split('\n')) if m]
        nlog += 1; nroot += len(rl); zero += sum(1 for m in rl if int(m.group(6)) > 0 and sum(int(m.group(i)) for i in (7, 8, 9, 10)) == 0)
        mk = re.search(r'largest K (\d+)', s); maxK[d] = max(maxK[d], int(mk.group(1)) if mk else 0)
        for lab, pat in (('unhandled terminals', r'unhandled terminals \(must be 0\) (\d+)'), ('bound violations', r'bound violations at scored partitions \(must be 0\) (\d+)'), ('penalty check failures', r'failures \(must be 0\) (\d+)'), ('split failures', r'split failures \(must be 0\) (\d+)'), ('mismatches', r'mismatches \(must be 0\) (\d+)')):
            m = re.search(pat, s)
            if m and int(m.group(1)): nz[lab].append((bz, name, int(m.group(1)), 'UNHANDLED' in s or '-noabort' in s, bool(re.search(r'replay|nobounds', name))))
        m = re.search(r'penalty bound skipped \(K too large\) (\d+)', s); pens += int(m.group(1)) if m else 0
        m = re.search(r'omega not recomputed \(K too large\) (\d+)', s); oms += int(m.group(1)) if m else 0
        mh = re.search(r'^tau = (-?\d+)/(-?\d+) .*Gamma = (-?\d+)/(-?\d+).*shard (\d+) of (\d+)', s, re.M)
        mr = re.search(r'^roots with value > tau: (\d+); in range: (\d+); closed at the root: (\d+); .*first-level tasks: (\d+) \(run: (\d+)\)', s, re.M)
        if d != 5 or not mh or not mr or int(mh.group(2)) <= 0: continue
        w = re.search(r'complete partitions written: (\d+)', s); fd = re.search(r'^FOUND \(partitions with value above the threshold\): (\d+)', s, re.M); nd = re.search(r'^nodes by number of placed hyperplanes beyond the root \(1\.\.7\+\): ([\d ]+)', s, re.M)
        groups[(m0.group(1), str(Fr(int(mh.group(1)), int(mh.group(2)))), str(Fr(int(mh.group(3)), int(mh.group(4)))), 'replay' if 'REPLAY' in s or 'replay' in name else 'run', 'runs' if '/runs/' in z else 'own')].append(
            dict(zip=bz, name=name, lst=(int(m0.group(3)), int(m0.group(4)), int(m0.group(5))), SHR=int(mh.group(5)), SHM=int(mh.group(6)), A=int(mr.group(1)), tasks=int(mr.group(4)), run=int(mr.group(5)), closed=int(mr.group(3)),
                 written=int(w.group(1)) if w else 0, found=int(fd.group(1)) if fd else None, nodes=sum(map(int, nd.group(1).split())) if nd else None, done=bool(re.search(r'^elapsed', s, re.M)),
                 roots=[(int(m.group(1)), int(m.group(5)), int(m.group(6)), sum(int(m.group(i)) for i in (7, 8, 9, 10))) for m in rl]))
P(f"   all hsearch logs in literature/runs/*.zip ({len(allz) - 1} zips) and d5-engine-code-logs.zip: {nlog} logs, {nroot} root lines; root lines with tasks run > 0 and no node: {zero}")
P(f"   largest K (blocks of a node) over all logs: level 5: {maxK[5]}, level 4: {maxK[4]}; 'omega not recomputed (K too large)' total {oms}; 'penalty bound skipped (K too large)' total {pens}")
for lab in ('unhandled terminals', 'bound violations', 'penalty check failures', 'split failures', 'mismatches'):
    v = nz[lab]; P(f"   logs with a nonzero counter '{lab}': {len(v)}" + (f"; all of them are test runs (replay or -nobounds in the file name): {all(x[4] for x in v)}; sum {sum(x[2] for x in v)}" if v else ""))
def cover(L, exp):
    cov = collections.defaultdict(dict)
    for l in L:
        for (i, tasks, run, nodes) in l['roots']:
            d = cov[i]; d.setdefault('M', l['SHM']); d.setdefault('tasks', tasks); d.setdefault('parts', {})
            if d['M'] == l['SHM'] and d['tasks'] == tasks: d['parts'].setdefault(l['SHR'], []).append((run, nodes))
    missing = [i for i in range(exp) if i not in cov or len(cov[i]['parts']) != cov[i]['M']]
    notadd = [i for i, d in cov.items() if len(d['parts']) == d['M'] and sum(p[0][0] for p in d['parts'].values()) != d['tasks']]
    twice = sum(1 for d in cov.values() for p in d['parts'].values() if len(p) > 1); differ = sum(1 for d in cov.values() for p in d['parts'].values() if len(set(p)) > 1)
    extra = [i for i in cov if i >= exp]
    return len(cov), missing, notadd, twice, differ, extra, sum(d['tasks'] for d in cov.values()), sum(p[0][1] for d in cov.values() for p in d['parts'].values())
for key in sorted(groups):
    L = groups[key]; tau = Fr(key[1]); e = exp_roots(tau)
    if key[3] == 'replay': continue
    if not ((key[1] == '4760' and key[2] == '224') or key[1] == '18803685/3968'): continue
    lists = sorted(set(l['lst'] for l in L)); A = sorted(set(l['A'] for l in L)); c = cover(L, e)
    P(f"   {key[0]}, tau = {key[1]}, Gamma = {key[2]}, {'fleet and own logs in literature/runs' if key[4] == 'runs' else 'logs in d5-engine-code-logs.zip'}: {len(L)} logs ({sum(1 for l in L if l['done'])} finished)")
    for l in (L if len(L) <= 4 else []): P(f"        {l['zip']}:{l['name']}: tasks {l['tasks']} (run {l['run']}), nodes {l['nodes']}, closed at the root {l['closed']}, FOUND {l['found']}")
    P(f"        'roots with value > tau' in the logs: {A}; expected {e}")
    for (mem, lv, fl) in lists:
        idx = sorted(i for l in L if l['lst'] == (mem, lv, fl) for (i, _, _, _) in l['roots']); P(f"        roots run with the list of floor N {fl}: indices {idx[0]} to {idx[-1]} ({len(set(idx))} roots)")
    for (mem, lv, fl) in lists: ex = exp_list(fl); P(f"        member list in the header: {mem} members, {lv} levels, floor N {fl}; expected levels {ex[1]}; expected members of the full list {ex[0]} ({'equal' if ex[0] == mem else 'the list of the header is a reduced list, no independent expected number'})")
    P(f"        roots with a root line: {c[0]}; roots 0..{e - 1} not completely covered: {len(c[1])}; roots whose shards do not add up to the task count: {len(c[2])}; (root, shard) pairs present twice: {c[3]}, of which with different counters: {c[4]}; root indices >= {e}: {len(c[5])}")
    P(f"        tasks, summed over the roots: {c[6]}; nodes, summed over the root lines (first copy of each): {c[7]}; sum of 'complete partitions written': {sum(l['written'] for l in L)}; sum of FOUND: {sum(l['found'] or 0 for l in L)}")
# leaf and found files of the list run
tw = tl = tf = tfd = 0; bad = 0; n = 0
for z in sorted(glob.glob(D + '/runs/hsearch8v2_list_*.zip')):
    zf = zipfile.ZipFile(z); W = {}; Lc = {}; Fc = {}; FD = {}
    for name in zf.namelist():
        b = os.path.basename(name); m = re.match(r'hsearch8_5_(.*)\.log$', b)
        if m:
            s = zf.read(name).decode(); w = re.search(r'complete partitions written: (\d+)', s); f = re.search(r'^FOUND \(partitions with value above the threshold\): (\d+)', s, re.M)
            W[m.group(1)] = int(w.group(1)) if w else 0; FD[m.group(1)] = int(f.group(1)) if f else None
        m = re.match(r'leaves_(.*)\.txt$', b)
        if m: Lc[m.group(1)] = zf.read(name).count(bytes([10]))
        m = re.match(r'found_(.*)\.txt$', b)
        if m: Fc[m.group(1)] = zf.read(name).count(bytes([10]))
    for tag in sorted(set(W) | set(Lc) | set(Fc)):
        n += 1; w, l, f, fd = W.get(tag), Lc.get(tag), Fc.get(tag), FD.get(tag)
        if w is None or l is None or f is None or fd is None or w != l or f != fd: bad += 1; P("        DIFFERENCE", os.path.basename(z), tag, w, l, fd, f)
        tw += w or 0; tl += l or 0; tf += f or 0; tfd += fd or 0
P(f"   list run, leaf and found files in the {len(glob.glob(D + '/runs/hsearch8v2_list_*.zip'))} zips: {n} runs; per run the log's 'complete partitions written' against the lines of its leaf file, and the log's FOUND against the lines of its found file: differences {bad}")
P(f"        totals: written {tw} = leaf lines {tl}; FOUND {tfd} = found lines {tf}")
zf = zipfile.ZipFile(D + '/d5-engine-code-logs.zip')
for n in zf.namelist():
    if re.search(r'listfinal_leafcheck\.log$|listfinal_full\.log$', n):
        s = zf.read(n).decode(); P(f"   d5-engine-code-logs.zip:{n}:")
        for l in s.split('\n'):
            if re.match(r'^(lines \d+|RESULT|partitions with exact K|found files|VERDICT|masses|orbits)', l): P("        " + l[:260])
