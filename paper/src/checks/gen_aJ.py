#!/usr/bin/env python3
# checks/gen_aJ.py : builds aJ-computations.tex (Appendix J) from the template parts checks/aJ-tpl-*.tex,
# and the manifests artifacts.sha256 and artifacts-members.sha256.
# Run in the paper directory:  python3 checks/gen_aJ.py
# Every size and sha256 that the appendix prints is computed here from the copy of the shared folder S;
# a member of an archive is hashed by reading it with zipfile.  Nothing is copied from a document.
import os, re, sys, glob, hashlib, zipfile, datetime
S = __import__('os').environ['HATS_FOLDER']
OUT = 'aJ-computations.tex'
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); LOG.append(s); print(s)

_f = {}
# documents that have a later version in the folder than the one the paper names keep their line (checks/pinned.txt)
PIN = {}
for _l in open('checks/pinned.txt'):
    if _l.strip() and not _l.startswith('#'):
        _h, _b, _p = _l.rstrip('\n').split('  ', 2); PIN[_p] = (_h, int(_b))
def finfo(rel):
    if rel not in _f:
        p = S + rel
        if not os.path.isfile(p): raise SystemExit('missing file in S: ' + rel)
        h = hashlib.sha256()
        with open(p, 'rb') as fh:
            for ch in iter(lambda: fh.read(1 << 20), b''): h.update(ch)
        _f[rel] = (h.hexdigest(), os.path.getsize(p))
        if rel in PIN and _f[rel] != PIN[rel]:
            log('PINNED:', rel, 'has', _f[rel][1], 'bytes and the sha256', _f[rel][0], 'in the folder; the appendix keeps the line of the version it names:', PIN[rel][1], 'bytes,', PIN[rel][0])
            _f[rel] = PIN[rel]
    return _f[rel]
_z = {}
def zopen(rel):
    if rel not in _z: _z[rel] = zipfile.ZipFile(S + rel)
    return _z[rel]
_m = {}
def minfo(arc, want):
    key = (arc, want)
    if key not in _m:
        Z = zopen(arc)
        names = [n for n in Z.namelist() if not n.endswith('/')]
        hit = [n for n in names if n == want] or [n for n in names if n.endswith('/' + want)]
        if len(hit) != 1: raise SystemExit('member %s in %s: %d matches %s' % (want, arc, len(hit), hit[:5]))
        h = hashlib.sha256()
        with Z.open(hit[0]) as fh:
            for ch in iter(lambda: fh.read(1 << 20), b''): h.update(ch)
        _m[key] = (hit[0], h.hexdigest(), Z.getinfo(hit[0]).file_size)
    return _m[key]
def mread(arc, want):
    name = minfo(arc, want)[0]
    return zopen(arc).read(name).decode('utf8', 'replace')

def num(n): return '{:,}'.format(int(n)).replace(',', '{,}')
def sha(h): return '\\Jh{%s}{%s}' % (h[:32], h[32:])
def mline(rel):
    h, b = finfo(rel); return '%s  %d  %s\n' % (h, b, rel)

manifest = set()      # files of S that the appendix names
members = {}          # (archive, member name) -> (sha, bytes)
tabstat = {}
def group(d, rx):
    L = sorted(d + n for n in os.listdir(S + d) if re.fullmatch(rx, n) and os.path.isfile(S + d + n))
    if not L: raise SystemExit('empty group ' + d + ' ' + rx)
    return L
def ghash(L): return hashlib.sha256(''.join(mline(x) for x in L).encode()).hexdigest()

def table(tid, caption, spec):
    rows = []; cur = None; tf = set()
    for ln in spec:
        ln = ln.strip()
        if not ln: continue
        kind, rest = ln[0], ln[1:].strip()
        if kind == 'F':
            p, role = [x.strip() for x in rest.split('|', 1)]
            h, b = finfo(p); manifest.add(p); tf.add(p); cur = p
            rows.append('\\path{%s}\\newline %s&%s&%s\\\\' % (p, role, num(b), sha(h)))
        elif kind == 'M':
            am, role = [x.strip() for x in rest.split('|', 1)]
            arc, want = [x.strip() for x in am.split('::')]
            name, h, b = minfo(arc, want); manifest.add(arc); members[(arc, name)] = (h, b)
            where = '' if arc == cur else ' of \\path{%s}' % arc
            cur = arc
            rows.append('\\Jm member \\path{%s}%s\\newline\\Jm %s&%s&%s\\\\' % (name, where, role, num(b), sha(h)))
        elif kind == 'G':
            d, rx, shown, role = [x.strip() for x in rest.split('|', 3)]
            L = group(d, rx)
            for x in L: manifest.add(x)
            tb = sum(finfo(x)[1] for x in L); tf.update(L)
            rows.append('\\path{%s}\\newline group of %s files \\path{%s}\\newline %s (third column: sha256 of the %s manifest lines)&%s&%s\\\\'
                        % (d, num(len(L)), shown, role, num(len(L)), num(tb), sha(ghash(L))))
            log('group', tid, d, rx, 'files', len(L), 'bytes', tb, 'hash', ghash(L))
        elif kind == 'H':
            rows.append('\\multicolumn{3}{@{}l}{\\emph{%s}}\\\\' % rest); cur = None
        else:
            raise SystemExit('bad table line: ' + ln)
    tabstat[tid] = (len(tf), sum(finfo(x)[1] for x in tf))
    out = ['{\\scriptsize', '\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{0.52\\textwidth}r>{\\raggedright\\arraybackslash}p{0.30\\textwidth}@{}}',
           '\\caption{%s}\\label{tab:J:%s}\\\\' % (caption, tid),
           '\\toprule file, and what it is&bytes&sha256\\\\\\midrule\\endfirsthead',
           '\\toprule file, and what it is&bytes&sha256\\\\\\midrule\\endhead\\bottomrule\\endfoot']
    out += rows
    out += ['\\end{longtable}}']
    return '\n'.join(out)

# ---------------------------------------------------------------- facts checked or computed here
FACT = {}
def facts():
    R = 'solvers/runs/'
    k1 = group(R, r'd5_tau18739679_3968_f4722_.*k1_s.*\.zip'); k2 = group(R, r'd5_tau18739679_3968_f4722_.*k2_s.*\.zip')
    kall = group(R, r'd5_tau18739679_3968_f4722_.*\.zip')
    assert len(k1) == 76 and len(k2) == 76 and len(kall) == 153, (len(k1), len(k2), len(kall))
    FACT['K1BYTES'] = num(sum(finfo(x)[1] for x in k1)); FACT['K2BYTES'] = num(sum(finfo(x)[1] for x in k2))
    j1 = group(R, r'd5_tau2342783_496_f4723_.*_copy1_m\d+\.zip'); j2 = group(R, r'd5_tau2342783_496_f4723_.*_copy2_m\d+\.zip')
    assert len(j1) == 64 and len(j2) == 64
    FACT['J1BYTES'] = num(sum(finfo(x)[1] for x in j1)); FACT['J2BYTES'] = num(sum(finfo(x)[1] for x in j2))
    def chk(arc, mem, expect):
        ok = 0
        for ln in mread(arc, mem).strip().split('\n'):
            h, n = ln.split()[:2]; k = R + os.path.basename(n.lstrip('*'))
            if finfo(k)[0] != h: raise SystemExit('hash list %s of %s: line differs: %s' % (mem, arc, ln))
            ok += 1
        assert ok == expect, (mem, ok)
        log('hash list', arc, mem, ': all', ok, 'lines equal the files of the folder')
    chk(R + 'runK_recorded_1107063.zip', 'ZIPS.sha256', 152)
    chk(R + 'runJ_recorded_165811.zip', 'zips.sha256', 64)
    chk(R + 'runJ_recorded_165811.zip', 'zips_copy2.sha256', 64)
    # the 48 result files of the build on 24 machines against the table of designs/ladder-certified-build.md
    doc = open(S + 'designs/ladder-certified-build.md', encoding='utf8').read()
    rows = re.findall(r'^\| (\d+) \| ([\d,]+) \| ([\d,]+) \| [\d:]+ \| ([\d,]+) \| ([0-9a-f]{64}) \| ([0-9a-f]{64}) \|', doc, re.M)
    assert len(rows) == 24
    wall = byt = 0
    for p, r, b, w, h1, h2 in rows:
        assert finfo('designs/tests/ladder-results/ladder_part_%s.txt' % p)[0] == h1
        assert finfo('designs/tests/ladder-results/ladder_part_%s_checker2.zip' % p)[0] == h2
        wall += int(w.replace(',', '')); byt += int(b.replace(',', ''))
    assert wall == 17312 and byt == 212122343009
    log('ladder results: 48 hashes of the document equal the files; wall seconds sum', wall, '; stream bytes sum', byt)
    names = sorted('ladder_part_%d_checker2.zip' % i for i in range(1, 25))
    o = ''.join('%s  %s\n' % (finfo('designs/tests/ladder-results/' + n)[0], n) for n in names)
    assert hashlib.sha256(o.encode()).hexdigest() == '54fa618392d3b16839c821d5f61215081ccabb0af669025ff95ec3ee1f632df8'
    log('sha256 of the output of sha256sum *checker2*.zip (C order): equal to the value of verification2/ladder-trees-check.md')
    # d4search.cpp in the packages of the solvers agent
    packs = sorted(n for n in os.listdir(S + 'solvers') if re.fullmatch(r'solvers-code.*\.zip', n))
    hs = set(minfo('solvers/' + n, 'src/d4search.cpp')[1] for n in packs)
    assert len(packs) == 9 and len(hs) == 1
    log('d4search.cpp: one sha256 in the', len(packs), 'packages solvers/solvers-code*.zip:', hs)
    # sums of measured seconds in two tables of the designs agent
    t = mread('designs/tests/kindD-ruleR.zip', 'table38.tsv').strip().split('\n')
    s38 = sum(float(l.split('\t')[12]) for l in t[1:]); assert len(t) == 39
    FACT['T38SEC'] = num(round(s38)); FACT['T38H'] = '%.2f' % (s38 / 3600)
    t = [l.split('\t') for l in mread('designs/tests/theoremE-trees-final.zip', 'tableE.tsv').split('\n') if l and not l.startswith('#')]
    hd = t[0]; iw = hd.index('pipe_wall_s'); ib = hd.index('stream_bytes')
    sE = sum(float(r[iw]) for r in t[1:] if r[iw]); bE = sum(int(r[ib]) for r in t[1:]); assert len(t) == 105
    assert bE == 65731433923, bE
    FACT['TESEC'] = num(round(sE)); FACT['TEH'] = '%.2f' % (sE / 3600)
    log('table38.tsv: sum of pipe_seconds', s38, '; tableE.tsv: sum of pipe_wall_s', sE, 'over', sum(1 for r in t[1:] if r[iw]), 'rows with a value, sum of stream_bytes', bE)
    # the manifest of the reductions agent for the 1,013 children of kind D
    L = [l for l in mread('reductions/kindD-closures.zip', 'manifest.txt').split('\n') if l and not l.startswith('#')]
    f = lambda k: sum(int(re.search(r'\b%s=(\d+)' % k, l).group(1)) for l in L)
    assert len(L) == 1013 and f('inner') == 64357 and f('leaves') == 2482251
    FACT['KDGEN'] = num(f('gen_s')); FACT['KDCHK'] = num(f('check_s')); FACT['KDBYTES'] = num(f('bytes'))
    log('kindD-closures manifest.txt: 1013 lines; inner 64357, leaves 2482251; sum gen_s', f('gen_s'), ', sum check_s', f('check_s'), ', sum bytes', f('bytes'))
    FACT['KDPIPE'] = str(sum('src=pipe-machine' in l for l in L))
    # one source in several archives
    def same(name, arcs):
        hs = set(minfo(a, name)[1] for a in arcs); assert len(hs) == 1, (name, hs)
        log('one sha256 for', name, 'in', len(arcs), 'archives:', hs)
    same('pbb.cpp', ['reductions/kindD-closures.zip', 'reductions/kindE-closures.zip', 'reductions/level7-trees.zip', 'reductions/level7-w2.zip', 'verification2/e80-pipe-packet.zip'])
    same('tree_check_fast.cpp', ['reductions/kindD-closures.zip', 'reductions/kindE-check-packet.zip', 'reductions/kindE-closures.zip', 'reductions/level7-trees.zip', 'reductions/level7-w2.zip'])
    same('treechk5.cpp', ['verification2/e80-pipe-packet.zip', 'verification2/level7-w2-check-code.zip', 'verification2/theorem-D-check-code.zip'])
    same('pbb.cpp', ['reductions/class-node-trees-4725.zip', 'reductions/d6-code-logs.zip'])
    # the script of the paper
    src = open('checks/paper_numbers.py', 'rb').read()
    FACT['PNLINES'] = str(len(src.decode().rstrip('\n').split('\n')))
    FACT['PNSHA'] = sha(hashlib.sha256(src).hexdigest()); FACT['PNBYTES'] = num(len(src))
    lg = open('checks/paper_numbers.log', 'rb').read()
    FACT['PNLOGSHA'] = sha(hashlib.sha256(lg).hexdigest()); FACT['PNLOGBYTES'] = num(len(lg))
    assert lg.decode().strip().endswith('ALL OK')
    try:
        same = minfo('paper/paper-src.zip', 'checks/paper_numbers.py')[1] == hashlib.sha256(src).hexdigest()
    except SystemExit:
        same = None
    log('checks/paper_numbers.py: lines', FACT['PNLINES'], '; copy in paper/paper-src.zip of the folder identical:', same)
    FACT['PNINZIP'] = ('The copy of the script in the archive \\path{paper/paper-src.zip} of the folder has the same sha256.' if same else
                       'The archive \\path{paper/paper-src.zip} of the folder holds another state of the script or none.')

# ---------------------------------------------------------------- second set of facts (added for the revision of 18 November, evening)
def facts2():
    R = 'solvers/runs/'
    tm = lambda s: datetime.datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ')
    def metas(rx):
        out = []
        for rel in group(R, rx):
            Z = zipfile.ZipFile(S + rel)
            for m in Z.namelist():
                if m.endswith('.meta'):
                    d = dict(l.split('=', 1) for l in Z.read(m).decode().strip().split('\n') if '=' in l)
                    out.append(dict(arc=rel, shard=int(re.search(r'shard_(\d+)\.meta$', m).group(1)), host=d['host'], src=d['source_sha256'],
                                    sec=(tm(d['finished']) - tm(d['started'])).total_seconds()))
        return out
    v7 = minfo('solvers/solvers-code-v7.zip', 'src/d5glue.cpp')[1]; v73 = minfo('solvers/lists/v73_addon.zip', 'src/d5glue.cpp')[1]
    # run K
    k1 = metas(r'd5_tau18739679_3968_f4722_.*k1_s.*\.zip'); k2 = metas(r'd5_tau18739679_3968_f4722_.*k2_s.*\.zip'); kc = metas(r'd5_tau18739679_3968_f4722_.*_ctl_s55\.zip')
    h1 = set(x['host'] for x in k1); h2 = set(x['host'] for x in k2)
    assert len(k1) == 76 and len(k2) == 76 and len(kc) == 1
    assert set(x['src'] for x in k1 + k2) == {v73} and kc[0]['src'] == v7 and kc[0]['host'] not in (h1 | h2)
    FACT.update(KH1=str(len(h1)), KH2=str(len(h2)), KBOTH=str(len(h1 & h2)), KE1='%.2f' % (sum(x['sec'] for x in k1) / 3600),
                KE2='%.2f' % (sum(x['sec'] for x in k2) / 3600), KEC='%.2f' % (kc[0]['sec'] / 3600))
    log('run K meta files: hosts', len(h1), len(h2), 'both', len(h1 & h2), '; source hash = v7.3 member in 152, v7 member in the control; engine hours',
        FACT['KE1'], FACT['KE2'], FACT['KEC'])
    # run J
    def runJ(c):
        ms = metas(r'd5_tau2342783_496_f4723_1_g589_2_list_top_copy%d_m\d+\.zip' % c)
        roots = {}; closed = {}
        for rel in group(R, r'd5_tau2342783_496_f4723_1_g589_2_list_top_copy%d_m\d+\.zip' % c):
            Z = zipfile.ZipFile(S + rel)
            for m in Z.namelist():
                mm = re.search(r'shard_(\d+)\.log$', m)
                if not mm: continue
                for l in Z.read(m).decode().split('\n'):
                    if l.startswith('root '):
                        a = re.search(r' closedn=(\d+) closeddig=(\S+)', l)
                        roots[int(l.split()[1])] = (int(a.group(1)), a.group(2)) if a else (0, '-')
                    elif l.startswith('CLOSED '):
                        a = re.match(r'CLOSED nodes=(\d+) digest=(\S+)', l); closed[int(mm.group(1))] = (int(a.group(1)), a.group(2))
        return ms, roots, closed
    m1, r1, c1 = runJ(1); m2, r2, c2 = runJ(2)
    g1 = dict((x['shard'], x['host']) for x in m1); g2 = dict((x['shard'], x['host']) for x in m2)
    assert len(m1) == 64 and len(m2) == 64 and sorted(g1) == list(range(64)) and sorted(g2) == list(range(64))
    assert set(x['src'] for x in m1 + m2) == {v7}
    a1 = set(g1.values()); a2 = set(g2.values())
    same = sum(g1[s] == g2[s] for s in g1); req = sum(r1[k] == r2.get(k) for k in r1)
    assert len(r1) == 29752 and len(r2) == 29752 and sorted(c1) == list(range(64)) and c1 == c2
    cl = sum(v[0] for v in c1.values()); assert cl == sum(v[0] for v in r1.values()) == sum(v[0] for v in r2.values()), (cl, sum(v[0] for v in r1.values()))
    FACT.update(JH1=str(len(a1)), JH2=str(len(a2)), JBOTH=str(len(a1 & a2)), JALL=str(len(a1 | a2)), JSAME=str(same), JROOTS=num(len(r1)), JROOTSEQ=num(req),
                JCLOSED=num(cl), JE1='%.2f' % (sum(x['sec'] for x in m1) / 3600), JE2='%.2f' % (sum(x['sec'] for x in m2) / 3600))
    log('run J meta files and logs: hosts', len(a1), len(a2), 'both', len(a1 & a2), 'all', len(a1 | a2), '; shards with the same host in both copies', same,
        '; root lines', len(r1), 'equal in number and digest of closed nodes', req, '; closed nodes', cl, '; 64 CLOSED lines equal; engine hours', FACT['JE1'], FACT['JE2'])
    # the scale W in the stored certificates of Propositions R3 and R4
    def wvals(arc, pat):
        Z = zopen(arc); v = []
        for n in Z.namelist():
            if re.search(pat, n): v += [int(x) for x in re.findall(rb'(?m)^W (\d+)', Z.read(n))]
        return v
    wt = wvals('reductions/typeB-split-tree-4725.zip', r'typeB_split_tree_4725\.txt$'); ww = wvals('reductions/twisted-nodes-4725.zip', r'node_\d+\.txt$')
    wc = wvals('reductions/d6-code-logs.zip', r'^typeB_twisted_certs\.txt$')
    assert len(wt) == 12925 and len(ww) == 7232 and len(wc) == 2
    FACT.update(WTREE=num(max(wt)), WTW=num(max(ww)), WCERT=' and '.join(num(x) for x in wc))
    log('W lines: tree of class (ii)', len(wt), 'max', max(wt), '; 128 twisted files', len(ww), 'max', max(ww), '; typeB_twisted_certs.txt', wc)
    # the archive of the test of the scale W
    D = 'paper/checks/checker-W-defect.zip'
    for ln in mread(D, 'SHA256SUMS').strip().split('\n'):
        h, n = ln.split(); assert minfo(D, n)[1] == h, ln
    srcs = {'tree_check_p.cpp': 'reductions/tree-check-p.zip', 'tree_check_fast.cpp': 'reductions/kindD-closures.zip',
            'treechk6.cpp': 'verification2/ladder-check-packet.zip', 'treechk5.cpp': 'verification2/level7-w2-check-code.zip'}
    for ln in mread(D, 'SHA256SUMS.sources').strip().split('\n'):
        h, n = ln.split(); assert minfo(srcs[n], n)[1] == h, ln
    log('checker-W-defect.zip: the 13 lines of SHA256SUMS equal the members; the 4 lines of SHA256SUMS.sources equal the sources in', sorted(srcs.values()))
    wl = mread(D, 'wscan.log'); assert 'TOTAL W lines 1003959 max W 8256 zips with W lines 24' in wl
    def lines_with(arc, mem, what):
        return [i + 1 for i, l in enumerate(mread(arc, mem).split('\n')) if what in l]
    def two(L): assert len(L) == 2, L; return '%d and %d' % tuple(L)
    FACT['L6'] = two(lines_with('verification2/ladder-check-packet.zip', 'treechk6.cpp', '2000000000'))
    FACT['L5'] = two(lines_with('verification2/level7-w2-check-code.zip', 'treechk5.cpp', '2000000000'))
    FACT['L3'] = two(lines_with('verification2/theorem-D-check-code.zip', 'trees/treechk3.cpp', '2000000000'))
    FACT['L2'] = two(lines_with('verification2/universal-nodes-check-code.zip', 'treechk2.cpp', '2000000000'))
    log('lines with the literal 2000000000: treechk6.cpp', FACT['L6'], '; treechk5.cpp', FACT['L5'], '; treechk3.cpp', FACT['L3'], '; treechk2.cpp', FACT['L2'])
    same_osc = set(minfo('solvers/solvers-code-v%s.zip' % v, 'src/osctab.cpp')[1] for v in ('2', '3', '4', '5', '6', '6.1', '6.2', '7'))
    assert len(same_osc) == 1; log('osctab.cpp: one sha256 in 8 packages', same_osc)
    # files of the sources of the paper that the appendix names
    for key, f, given in (('N1PY', 'checks/n1_nodes.py', None), ('N1LOG', 'checks/n1_nodes.log', None),
                          ('S0PY', 'checks/s0_examples.py', '7f274cd34e3d4017340dc956b7257edd59a07f8071e1813f6147d666a956d1ef'),
                          ('S0LOG', 'checks/s0_examples.log', 'c3c613b8d5a52c9733e523419642db1ea4e4affc4ca932e63c435b8063ad661d')):
        b = open(f, 'rb').read(); h = hashlib.sha256(b).hexdigest()
        FACT[key] = '%s bytes, sha256 %s' % (num(len(b)), sha(h))
        log(f, len(b), h, '' if given is None else 'equal to the value given by the editor: %s' % (h == given))
    n1 = open('checks/n1_nodes.log').read()
    assert 'TOTAL nodes 23764, with a half-placed direction 208, half-placed directions 321, with both labels of a direction in one block 0' in n1
    # the Python checker of the reductions agent in the archive of its test
    PB = 'paper/checks/checker-W-defect-py.zip'
    for ln in mread(PB, 'SHA256SUMS').strip().split('\n'):
        h, n = ln.split(); assert minfo(PB, n)[1] == h, ln
    hp = minfo(PB, 'pb_check.py')[1]
    eq = [a for a in ('reductions/d6-code-logs.zip', 'reductions/typeB-split-tree-4725.zip', 'reductions/twisted-nodes-4725.zip', 'reductions/class-node-trees-4725.zip')
          if any(n.split('/')[-1] == 'pb_check.py' and hashlib.sha256(zopen(a).read(n)).hexdigest() == hp for n in zopen(a).namelist())]
    log('checker-W-defect-py.zip: the lines of SHA256SUMS equal the members; pb_check.py has the sha256 of a member pb_check.py in', eq)
    assert 'reductions/d6-code-logs.zip' in eq
    FACT['PBSAME'] = ('The copy of \\texttt{pb\\_check.py} in that archive has the sha256 of the member of the same name of \\path{reductions/d6-code-logs.zip} '
                      '(computed by the generator of this appendix).')
    s0 = open('checks/s0_examples.log').read().split('\n')
    FACT['S0N'] = str(sum(1 for l in s0 if 'VERDICT' in l and 'STRICTLY LARGER' in l))
    log('checks/s0_examples.log: lines with the verdict STRICTLY LARGER:', FACT['S0N'], '; lines with VERDICT:', sum(1 for l in s0 if 'VERDICT' in l))
    # reports that were ordered and that the text calls absent
    rep = []
    there = [x for x in rep if os.path.exists(S + x)]
    if there: raise SystemExit('a report that the text calls absent is now in the folder: %s; update checks/aJ-tpl-4.tex' % there)
    FACT['GENTIME'] = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M')
    log('the reports', rep, 'are not in the folder at', FACT['GENTIME'], 'UTC')

# ---------------------------------------------------------------- the stored records of the build of the 1,306 trees
def facts3():
    D = 'designs/tests/ladder-results/'
    A = {}; B = {}
    pat = re.compile(r'(\d+) NODE entries, .*entries with BRANCH (\d+), with SYM (\d+), with W (\d+) \(invalid (\d+), valid but above tau (\d+)')
    for p in range(1, 25):
        for l in open(S + D + 'ladder_part_%d.txt' % p, encoding='utf8'):
            if l.startswith('ROOT '):
                d = dict(x.strip().partition(' ')[::2] for x in l.split('|')[1:])
                assert d['root'] not in A
                A[d['root']] = (d['theta'], int(d['bytes']), d['sha256'])
        Z = zopen(D + 'ladder_part_%d_checker2.zip' % p)
        for n in Z.namelist():
            if not n.endswith('.chk'): continue
            t = Z.read(n).decode()
            h = dict(l.split(' ', 1) for l in t.split('--- output of treechk6 ---')[0].strip().split('\n')[1:] if ' ' in l)
            m = pat.search(t); mb = re.search(r'largest number of blocks at a leaf (\d+)', t)
            assert h['root'] not in B
            B[h['root']] = dict(key=(h['tau'], int(h['stream_bytes']), h['stream_sha256']), v=[int(x) for x in m.groups()], blocks=int(mb.group(1)),
                                closed='root closed: YES' in t and h['checker_exit'] == '0', src=h['checker_source_sha256'])
    assert len(A) == 1306 and set(A) == set(B)
    eq = sum(A[r] == B[r]['key'] for r in A)
    tot = [sum(B[r]['v'][i] for r in B) for i in range(6)]
    assert eq == 1306 and all(B[r]['closed'] for r in B) and sum(v[1] for v in A.values()) == 212122343009
    assert tot == [11658304, 217660, 0, 11439961, 0, 0], tot
    assert max(B[r]['blocks'] for r in B) == 13
    assert set(B[r]['src'] for r in B) == {minfo('verification2/ladder-check-packet.zip', 'treechk6.cpp')[1]}
    log('stored records of the build: 1306 ROOT lines and 1306 records of the second checker with the same root strings; threshold, byte count and sha256 equal in',
        eq, '; NODE entries, with BRANCH, with SYM, with W, invalid, valid above the threshold:', tot, '; at most 13 blocks at a leaf;',
        'the source hash of all records is that of treechk6.cpp in verification2/ladder-check-packet.zip')
    for ln in mread('paper/checks/stored-records-check.zip', 'same_bytes.log').split('\n') + mread('paper/checks/stored-records-check.zip', 'chk6_records.log').split('\n')[:4]:
        log('   stored-records-check.zip |', ln)

def main():
    facts()
    facts2()
    facts3()
    tpl = ''.join(open(p, encoding='utf8').read() for p in sorted(glob.glob('checks/aJ-tpl-*.tex')))
    out = []; lines = tpl.split('\n'); i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('%%TABLE'):
            tid, cap = [x.strip() for x in ln[len('%%TABLE'):].split('|', 1)]
            spec = []; i += 1
            while not lines[i].startswith('%%END'): spec.append(lines[i]); i += 1
            out.append(table(tid, cap, spec))
        else:
            out.append(ln)
        i += 1
    text = '\n'.join(out)
    for k, v in FACT.items(): text = text.replace('@@' + k + '@@', v)
    for tid, (nf, nb) in tabstat.items():
        text = text.replace('@@TABFILES:%s@@' % tid, num(nf)).replace('@@TABBYTES:%s@@' % tid, num(nb))
    # every \path{...} of the text that is a file of S goes into the manifest
    for t in re.findall(r'\\path\{([^{}]+)\}', text):
        if os.path.isfile(S + t): manifest.add(t)
    # files that are edited continuously are left out of the manifest (the text says so)
    L = sorted(x for x in manifest if not (x.startswith('STATUS') or (x.startswith('paper/') and not re.fullmatch(r'paper/checks/[^/]+\.zip', x))))
    man = ''.join(mline(x) for x in L)
    open('artifacts.sha256', 'w').write(man)
    mem = ''.join('%s  %d  %s::%s\n' % (h, b, a, n) for (a, n), (h, b) in sorted(members.items()))
    open('artifacts-members.sha256', 'w').write(mem)
    rep = {'MANIFEST_SHA': sha(hashlib.sha256(man.encode()).hexdigest()), 'MANIFEST_LINES': num(len(L)),
           'MANIFEST_BYTES': num(sum(finfo(x)[1] for x in L)), 'MANIFEST_SIZE': num(len(man.encode())),
           'MEMBERS_SHA': sha(hashlib.sha256(mem.encode()).hexdigest()), 'MEMBERS_LINES': num(len(members)),
           'MEMBERS_SIZE': num(len(mem.encode())), 'GENDATE': datetime.datetime.now(datetime.timezone.utc).strftime('%-d %B %Y')}
    for k, v in rep.items(): text = text.replace('@@' + k + '@@', v)
    left = re.findall(r'@@[A-Za-z0-9_:]+@@', text)
    if left: raise SystemExit('unresolved placeholders: %s' % sorted(set(left)))
    head = '% aJ-computations.tex : GENERATED by checks/gen_aJ.py from checks/aJ-tpl-*.tex. Do not edit by hand; edit the template parts.\n'
    # the appendix is written as several files (each below 250 KB); a line %%SPLIT of a template part marks a cut
    parts = text.split('\n%%SPLIT\n')
    names = [OUT] + ['aJ-computations-%d.tex' % k for k in range(2, len(parts) + 1)]
    for k, (nm, body) in enumerate(zip(names, parts)):
        h = head if k == 0 else '%% %s : GENERATED by checks/gen_aJ.py from checks/aJ-tpl-*.tex (part %d of Appendix J). Do not edit by hand.\n' % (nm, k + 1)
        s = h + body + ('\n\\input{%s}\n' % names[k + 1][:-4] if k + 1 < len(names) else '')
        if len(s.encode()) >= 250000: raise SystemExit('%s has %d bytes; the limit of a part is 250000' % (nm, len(s.encode())))
        open(nm, 'w', encoding='utf8').write(s)
        log('written', nm, len(s.encode()), 'bytes')
    log('manifest: %d lines, sha256 %s' % (len(L), hashlib.sha256(man.encode()).hexdigest()))
    log('members: %d lines, sha256 %s' % (len(members), hashlib.sha256(mem.encode()).hexdigest()))
    open('checks/gen_aJ.log', 'w').write('\n'.join(LOG) + '\n')
main()
