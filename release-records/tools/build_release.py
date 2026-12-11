#!/usr/bin/env python3
"""Build the release tree from a copy of the workstream's shared folder.

Usage: build_release.py DOCS OUT SALTFILE [--prebuilt DIR]

DOCS      copy of the shared folder (read only)
OUT       tree to write (artifacts/, paper/, programs/, status/, release-records/)
SALTFILE  file with the salt of the placeholders (not part of the release)
--prebuilt DIR  take every changed file from DIR instead of rebuilding it (so that the
          result does not depend on the zlib/xz version of the machine)

What it does to every file, recursively through zip, tar.xz and xz containers:
  * a host name mission-agent-<UUID> or mission-<UUID> (also when cut after its first
    8 digits) becomes machine-<8 hex>,
    any other UUID becomes id-<8 hex> (8 hex = first digits of sha256(salt + uuid));
  * members that are compiled files (.pyc, ELF) or byte-identical copies of files of
    the earlier repository are dropped;
  * a container is rewritten only if something inside it changed; otherwise the
    original bytes are kept;
  * every leaf member is searched by a screen for personal data about third parties,
    whose rules are read from the file screen.txt beside SALTFILE (not part of the
    release). A match in a document added beyond the manifest holds it back; a match
    in another file is reported.
"""
import sys, os, re, io, zipfile, tarfile, lzma, hashlib, json, shutil, multiprocessing, collections

UUID = rb'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}'
HOSTRX = re.compile(rb'mission(?:-agent)?-(' + UUID + rb')(?![0-9a-fA-F])')
UUIDRX = re.compile(rb'(?<![0-9a-fA-F])' + UUID + rb'(?![0-9a-fA-F])')
SHORTRX = re.compile(rb'mission(?:-agent)?-([0-9a-f]{8})(?!-?[0-9a-fA-F])')  # a host name cut after its first group

EXCLUDE_FILES = {
    'literature/yangsong97-levine-hat-bounds-22a8342.zip': 'copy of the earlier repository (third party to this release; no licence file); linked by its pinned commit instead',
    'literature/credit-and-review.md': 'it holds a table of named researchers (the credit is in Section 11 of the paper); the folder also holds a later version than the one of the manifest',
}
EXCLUDE_FILES.update({
    'STATUS-log-continued.md': 'log of the status board (not released; the board itself is released as an extract, status/STATUS.md)',
    'verification2/paper-stage8-check.md': 'parts of it are not written for a public reader (decision of the orchestrator of 10 December 2026)',
    'verification2/paper-stage8-check.zip': 'parts of it are not written for a public reader (decision of the orchestrator of 10 December 2026)',
})
# documents that the paper cites and that are neither in the manifest of Appendix J nor in its table of documents
EXTRA_FILES = ['verification2/paper-stage8-check.md', 'verification2/paper-stage8-check.zip',
               'verification2/paper-stage9-check.md', 'verification2/paper-stage9-check.zip',
               'verification2/paper-stage11-check.md', 'verification2/paper-stage11-check.zip']
# documents that matched the screen and were cleared by the orchestrator on 10 and 11 December 2026: path -> (sha256 the clearance is tied to, or None; reason)
ALLOW_AFTER_REVIEW = {
    'literature/summary.md': ('5021ef9a2eab169896dab2044ec1b9768e90f997b9862449a2665ada6747a123',
                              'version 9; the one match is a word of the screen in a sentence saying that remarks of that kind are left out'),
    'verification2/paper-stage11-check.md': ('4eda65011d63d384aa11eabd85eab73129f6e3a376b3242c5f9e4b56d50ce415',
                              'the matches (lines 28, 212, 290) were read by the orchestrator on 11 December 2026: each says that the paper holds no sentence of the kind the screen looks for, or speaks of the author of the paper only'),
    'verification2/paper-stage11-check.zip': ('f98ae58007c1b1b280710d1ad951a50b44d306e0418b0ddb32e8322d341ba88c',
                              'the matches (s11_ids_control.log line 23, s11_persons.log line 11) were read by the orchestrator on 11 December 2026: each is a cut quotation of a sentence of the paper that says that nothing of the kind is in it'),
}
AUTHOR_LIST = 'paper/checks/j16-not-in-release.txt'   # the list, by the writer of the paper, of documents of table J.16 that the first stagings did not hold
EARLIER_REPO_ZIP = 'literature/yangsong97-levine-hat-bounds-22a8342.zip'
PAPER_DOCS = ['changes.md', 'changes-stage4-wording.md', 'changes-stage5-wording.md', 'changes-stage6-wording.md',
              'changes-stage7-wording.md', 'changes-stage8-wording.md', 'changes-stage9-wording.md', 'report-b.md', 'source-errata.md', 'reformulations.md', 's0-table.md', 'outline.md']
STATUS_DOCS = ['STATUS.md', 'STATUS-caveat-xi-history.md']
STATUS_LINES = 111
CODE_EXT = ('.cpp', '.hpp', '.h', '.c', '.py', '.sh')
SUPPORT_EXT = ('.hpp', '.h', '.inc')

SALT = b''
DROP_HASHES = set()
ALLOWED = []  # exact phrases cleared by the orchestrator: a match of the screen inside one of them is passed
SCREEN = []   # rules of the screen for personal data about third parties; read from a file beside the salt, not part of the release

def load_screen(path):
    """lines: ANY<TAB>regex ; LINEPAIR<TAB>regex<TAB>regex (a line, or a name of a member, that matches both; never passed) ;
    ALLOW<TAB>exact phrase (a match of an ANY rule inside the phrase is passed)"""
    if not os.path.exists(path): sys.exit('screen.txt is missing beside the salt file: the build does not run without the rules of the screen')
    for l in open(path, 'rb').read().split(b'\n'):
        t = l.rstrip(b'\r').split(b'\t')
        if l.startswith(b'#') or len(t) < 2: continue
        if t[0] == b'ALLOW':   # the words of the phrase, with any white space (a line break) between them
            ALLOWED.append(re.compile(rb'\s+'.join(re.escape(w) for w in t[1].split()))); continue
        SCREEN.append((t[0].decode(), [re.compile(x) for x in t[1:]]))

def screen_leaf(name, data, st):
    """records (member, number of the rule, line) for every match; the matched words are not recorded"""
    for n, (kind, rx) in enumerate(SCREEN, 1):
        if kind == 'ANY':
            for m in rx[0].finditer(data):
                if any(a.start() <= m.start() and m.end() <= a.end() for ph in ALLOWED for a in ph.finditer(data, max(0, m.start() - 400), m.end() + 400)): continue
                st['screen'].append((name, n, data.count(b'\n', 0, m.start()) + 1))
        elif kind == 'LINEPAIR':
            if rx[0].search(name.encode()) and rx[1].search(name.encode()): st['screen'].append((name, n, 0))
            if rx[0].search(data) and rx[1].search(data):
                for i, l in enumerate(data.split(b'\n'), 1):
                    if rx[0].search(l) and rx[1].search(l): st['screen'].append((name, n, i))

def sha(b): return hashlib.sha256(b).hexdigest()
def tag(u): return hashlib.sha256(SALT + u.lower()).hexdigest()[:8].encode()

def redact(data, st):
    def h(m):
        st['host'] += 1; return b'machine-' + tag(m.group(1))
    def u(m):
        st['uuid'] += 1; return b'id-' + tag(m.group(0))
    if b'-' not in data: return data
    data2 = HOSTRX.sub(h, data)
    data2 = UUIDRX.sub(u, data2)
    data2 = SHORTRX.sub(h, data2)
    return data2

def drop_reason(name, data):
    if name.endswith('.pyc'): return 'compiled Python file'
    if data[:4] == b'\x7fELF': return 'compiled binary'
    if data and sha(data) in DROP_HASHES: return 'byte-identical to a file of the earlier repository'
    return None

def process(name, data, st):
    """returns new bytes (or None if the member is to be dropped)"""
    r = drop_reason(name, data)
    if r:
        st['dropped'].append((name, r, sha(data))); return None
    if data[:4] == b'PK\x03\x04':
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
        except zipfile.BadZipFile:
            z = None
        if z is not None:
            changed = False; out = []
            for m in z.infolist():
                if m.is_dir():
                    out.append((m, b'')); continue
                d = z.read(m)
                nd = process(name + '::' + m.filename, d, st)
                fn = redact(m.filename.encode(), st).decode()
                if nd is None: changed = True; continue
                if nd != d or fn != m.filename:
                    changed = True
                    if not (d[:4] == b'PK\x03\x04' or m.filename.endswith('.xz')):
                        st['members'].append((name + '::' + m.filename, sha(d), sha(nd)))
                out.append((m, nd, fn))
            if not changed: return data
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, 'w') as w:
                for t in out:
                    m = t[0]
                    zi = zipfile.ZipInfo(t[2] if len(t) > 2 else m.filename, m.date_time)
                    zi.compress_type = m.compress_type
                    zi.external_attr = m.external_attr
                    zi.create_system = m.create_system
                    w.writestr(zi, t[1])
            return buf.getvalue()
    if name.endswith('.tar.xz'):
        raw = lzma.decompress(data)
        tf = tarfile.open(fileobj=io.BytesIO(raw))
        changed = False; out = []
        for ti in tf.getmembers():
            if not ti.isfile():
                out.append((ti, None)); continue
            d = tf.extractfile(ti).read()
            nd = process(name + '::' + ti.name, d, st)
            if nd is None: changed = True; continue
            if nd != d:
                changed = True; st['members'].append((name + '::' + ti.name, sha(d), sha(nd)))
            out.append((ti, nd))
        if not changed: return data
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode='w', format=tf.format if hasattr(tf, 'format') else tarfile.GNU_FORMAT) as w:
            for ti, nd in out:
                if nd is None: w.addfile(ti)
                else:
                    ti.size = len(nd); w.addfile(ti, io.BytesIO(nd))
        return lzma.compress(buf.getvalue(), preset=6)
    if name.endswith('.xz') and data[:6] == b'\xfd7zXZ\x00':
        raw = lzma.decompress(data)
        screen_leaf(name + ' (uncompressed)', raw, st)
        nd = redact(raw, st)
        if nd == raw: return data
        st['members'].append((name + ' (uncompressed)', sha(raw), sha(nd)))
        return lzma.compress(nd, preset=6)
    screen_leaf(name, data, st)
    return redact(data, st)

def newst(): return {'host': 0, 'uuid': 0, 'dropped': [], 'members': [], 'screen': []}

def do_file(args):
    docs, out, src, dst, prebuilt = args
    data = open(os.path.join(docs, src), 'rb').read()
    st = newst()
    nd = process(src, data, st)
    changed = nd != data
    if changed and prebuilt and os.path.exists(os.path.join(prebuilt, dst)):
        nd = open(os.path.join(prebuilt, dst), 'rb').read()
    p = os.path.join(out, dst)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'wb').write(nd)
    return {'src': src, 'dst': dst, 'orig_sha': sha(data), 'orig_size': len(data), 'new_sha': sha(nd), 'new_size': len(nd),
            'changed': changed, **st}

def main():
    global SALT, DROP_HASHES
    docs, out, saltfile = sys.argv[1:4]
    prebuilt = sys.argv[sys.argv.index('--prebuilt') + 1] if '--prebuilt' in sys.argv else None
    SALT = open(saltfile, 'rb').read().strip()
    load_screen(os.path.join(os.path.dirname(os.path.abspath(saltfile)), 'screen.txt'))
    z = zipfile.ZipFile(os.path.join(docs, EARLIER_REPO_ZIP))
    DROP_HASHES = {sha(z.read(m)) for m in z.infolist() if not m.is_dir() and m.file_size > 0}
    for d in ('artifacts', 'paper', 'programs', 'status', 'release-records'):
        shutil.rmtree(os.path.join(out, d), ignore_errors=True)
    os.makedirs(os.path.join(out, 'release-records'))
    psrc = zipfile.ZipFile(os.path.join(docs, 'paper/paper-src.zip'))
    man = [l.split(None, 2) for l in psrc.read('paper-src/artifacts.sha256').decode().splitlines() if l.strip()]
    memman = [l.split(None, 2) for l in psrc.read('paper-src/artifacts-members.sha256').decode().splitlines() if l.strip()]
    jobs = []; absent = []
    for h, s, p in man:
        if p in EXCLUDE_FILES: continue
        if not os.path.exists(os.path.join(docs, p)): absent.append(p); continue
        jobs.append((docs, out, p, 'artifacts/' + p, prebuilt))
    # the internal documents of the paper's table of documents (checks/paper_sources.txt), the list of the writer of the paper, later reports
    # their sizes and sha256 are the values that the paper prints in table J.16: the rows of aJ-docs.tex. (checks/paper_sources.txt is the
    # list of paths for the generator of that table and holds no values for many rows; only its paths are used, as a control.)
    j16 = {}
    rowrx = re.compile(r'^\\path\{([^}]*)\}&([0-9{},]+)&\\texttt\{([0-9a-f]{32})\\allowbreak ([0-9a-f]{32})\}\\\\\s*$')
    for l in psrc.read('paper-src/aJ-docs.tex').decode().splitlines():
        if not l.startswith('\\path{'): continue
        m = rowrx.match(l)
        if not m or m.group(1) in j16: raise SystemExit('aJ-docs.tex: a row of table J.16 does not parse, or a path stands twice: ' + l[:120])
        j16[m.group(1)] = (m.group(3) + m.group(4), int(m.group(2).replace('{,}', '')))
    listed = {l.split(None, 2)[2] for l in psrc.read('paper-src/checks/paper_sources.txt').decode().splitlines() if len(l.split(None, 2)) == 3 and not l.startswith('#')}
    if listed != set(j16): raise SystemExit('table J.16 (aJ-docs.tex) and checks/paper_sources.txt do not name the same documents')
    j16_in_man = [q for q in j16 if q in {x[2] for x in man}]
    for h, s_, q in man:
        if q in j16 and j16[q] != (h, int(s_)): raise SystemExit('table J.16 and the manifest of Appendix J give different values for ' + q)
    cand = list(j16)
    if os.path.exists(os.path.join(docs, AUTHOR_LIST)):
        cand += [l.split()[2] for l in open(os.path.join(docs, AUTHOR_LIST)).read().splitlines() if len(l.split()) >= 3 and not l.startswith('#')]
    cand += [p for p in EXTRA_FILES if os.path.exists(os.path.join(docs, p))]
    have = {j[2] for j in jobs}; added = []; cited_excluded = set()
    for p in cand:
        if p in have or p == 'STATUS.md': continue
        if p in EXCLUDE_FILES or p.startswith('sessions/') or p.startswith('STATUS-log'):
            cited_excluded.add(p); continue
        if not os.path.isfile(os.path.join(docs, p)): absent.append(p); continue
        have.add(p); added.append(p)
        jobs.append((docs, out, p, 'artifacts/' + p, prebuilt))
    for f in sorted(x for x in os.listdir(os.path.join(docs, 'paper')) if x.endswith('.md')):   # the documents beside the paper: lists of changes, errata, report, reformulations
        jobs.append((docs, out, 'paper/' + f, 'paper/' + f, prebuilt))
    for f in STATUS_DOCS: jobs.append((docs, out, f, 'status/' + f, prebuilt))
    with multiprocessing.Pool() as pool:
        res = pool.map(do_file, jobs, chunksize=2)
    mh = {p: (h, int(s)) for h, s, p in man}
    for p, hs in j16.items(): mh.setdefault(p, hs)
    # the status board is released as an extract: the board (lines 1 to STATUS_LINES) without its log
    for r in res:
        if r['src'] == 'STATUS.md':
            p = os.path.join(out, r['dst'])
            full = open(os.path.join(docs, 'STATUS.md'), 'rb').read()
            lines = open(p, 'rb').read().splitlines(keepends=True)
            if not lines[STATUS_LINES].startswith(b'## Log'): raise SystemExit('STATUS.md: line %d is not the head of the log' % (STATUS_LINES + 1))
            head = ('> Extract for the public release: lines 1 to %d (the board) of the project\'s file STATUS.md in its state of 19 November 2026 '
                    '(the full file: %d lines, %d bytes, sha256 %s; identifiers replaced as everywhere in this release). '
                    'Lines %d to %d, the log of the board, are not released.\n\n' % (STATUS_LINES, len(lines), len(full), sha(full), STATUS_LINES + 1, len(lines))).encode()
            nd = head + b''.join(lines[:STATUS_LINES])
            open(p, 'wb').write(nd)
            r['new_sha'] = sha(nd); r['new_size'] = len(nd); r['changed'] = True; r['extract'] = True
    # the screen for personal data about third parties (rules in a private file): every leaf member of every file was searched
    held = {}; screen_other = []
    for r in res:
        if r['src'] == 'STATUS.md':
            st2 = newst(); screen_leaf('STATUS.md', open(os.path.join(out, r['dst']), 'rb').read(), st2); r['screen'] = st2['screen']
        if not r['screen']: continue
        places = '; '.join('%s rule %d line %d' % tuple(x) for x in r['screen'][:6]) + (' ...' if len(r['screen']) > 6 else '')
        cl = ALLOW_AFTER_REVIEW.get(r['src'])
        if cl and cl[0] in (None, r['orig_sha']):
            r['screen_cleared'] = cl[1]; continue
        if r['src'] in added:
            held[r['src']] = (r['orig_sha'], 'held back by the screen of the release for personal data about third parties, until it is decided (%s)' % places)
            os.remove(os.path.join(out, r['dst']))
        else:
            screen_other.append((r['src'], places))
    res = [r for r in res if r['src'] not in held]
    added = [p for p in added if p not in held]
    with open(os.path.join(out, 'release-records', 'ADDED-DOCUMENTS.txt'), 'w') as f:
        f.write('# documents that the paper cites and that are not in the manifest of its Appendix J (table of documents, later reports); released under artifacts/\n')
        for p in added: f.write(p + '\n')
    # paper: PDF as it is, sources unpacked
    os.makedirs(os.path.join(out, 'paper'), exist_ok=True)
    shutil.copyfile(os.path.join(docs, 'paper/hat-game-bound.pdf'), os.path.join(out, 'paper/hat-game-bound.pdf'))
    srcrec = []; paper_screen = []
    import subprocess
    st3 = newst(); screen_leaf('pdf', subprocess.run(['pdftotext', '-layout', os.path.join(docs, 'paper/hat-game-bound.pdf'), '-'], capture_output=True).stdout, st3)
    if st3['screen']: paper_screen.append(('paper/hat-game-bound.pdf (text)', '; '.join('rule %d line %d' % (x[1], x[2]) for x in st3['screen'][:6])))
    for m in psrc.infolist():
        if m.is_dir(): continue
        d = psrc.read(m); st = newst()
        nd = process('paper/paper-src.zip::' + m.filename, d, st)
        if nd is None:
            srcrec.append((m.filename, sha(d), 'dropped', st)); continue
        rel = 'paper/src/' + m.filename.split('/', 1)[1]
        if nd != d and prebuilt and os.path.exists(os.path.join(prebuilt, rel)):
            nd = open(os.path.join(prebuilt, rel), 'rb').read()
        p = os.path.join(out, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'wb').write(nd)
        if nd != d: srcrec.append((m.filename, sha(d), sha(nd), st))
        if st['screen']: paper_screen.append(('paper/paper-src.zip::' + m.filename, '; '.join('rule %d line %d' % (x[1], x[2]) for x in st['screen'][:6])))
    # programs: the code members that Appendix J lists, read from the released archives
    prog = []
    byarch = collections.defaultdict(list)
    for h, s, mm in memman:
        a, m = mm.split('::', 1)
        byarch[a].append((m, h))
    for a in sorted(byarch):
        if a in EXCLUDE_FILES: continue
        ap = os.path.join(out, 'artifacts', a)
        if not os.path.exists(ap): continue
        z = zipfile.ZipFile(ap)
        names = set(z.namelist())
        base = 'programs/' + a[:-4] + '/'
        listed = {m: h for m, h in byarch[a] if m.endswith(CODE_EXT)}
        hascpp = any(m.endswith(('.cpp', '.c')) for m in listed)
        extra = [n for n in names if hascpp and n.endswith(SUPPORT_EXT) and n not in listed]
        for m in sorted(listed) + sorted(extra):
            if m not in names:
                prog.append((base + m, '-', listed.get(m, '-'), 'MISSING')); continue
            d = z.read(m)
            p = os.path.join(out, base + m)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'wb').write(d)
            hj = listed.get(m)
            prog.append((base + m, sha(d), hj or '-', ('identical' if sha(d) == hj else 'CHANGED') if hj else 'support file (not listed in Appendix J)'))
    R = os.path.join(out, 'release-records')
    with open(os.path.join(R, 'PROGRAMS.tsv'), 'w') as f:
        f.write('path\tsha256\tsha256 in Appendix J (artifacts-members.sha256)\tstate\n')
        for r in prog: f.write('\t'.join(r) + '\n')
    with open(os.path.join(R, 'FILES.tsv'), 'w') as f:
        f.write('released path\tbytes\tsha256\tfolder path\tbytes in the folder\tsha256 in the folder\tsha256 in Appendix J\tstate\thost names replaced\tother identifiers replaced\tmembers dropped\n')
        for r in sorted(res, key=lambda r: r['dst']):
            hj = mh.get(r['src'], ('-', 0))[0]
            state = 'byte-identical' if not r['changed'] else 'changed'
            if r.get('extract'): state = 'extract: two header lines, then lines 1 to %d of the folder file' % STATUS_LINES
            if hj != '-' and hj != r['orig_sha']: state += '; folder file differs from Appendix J'
            f.write('\t'.join(map(str, [r['dst'], r['new_size'], r['new_sha'], r['src'], r['orig_size'], r['orig_sha'], hj, state, r['host'], r['uuid'], len(r['dropped'])])) + '\n')
    with open(os.path.join(R, 'CHANGED-MEMBERS.tsv'), 'w') as f:
        f.write('member\tsha256 before\tsha256 after\n')
        for r in sorted(res, key=lambda r: r['dst']):
            for m in r['members']: f.write('\t'.join(m) + '\n')
        for fn, a, b, st in srcrec:
            f.write('\t'.join(['paper/paper-src.zip::' + fn, a, b]) + '\n')
            for m in st['members']: f.write('\t'.join(m) + '\n')
    with open(os.path.join(R, 'LEFT-OUT.tsv'), 'w') as f:
        f.write('what\tsha256\treason\n')
        for p, (h, why) in held.items(): f.write('\t'.join([p, h + ' (folder)', why]) + '\n')
        for p, why in EXCLUDE_FILES.items():
            if p not in mh and p not in cited_excluded: continue
            f.write('\t'.join([p, mh.get(p, ('-',))[0] + ' (Appendix J)', why]) + '\n')
        for r in sorted(res, key=lambda r: r['dst']):
            for n, why, h in r['dropped']: f.write('\t'.join([n, h, why]) + '\n')
        for fn, a, b, st in srcrec:
            for n, why, h in st['dropped']: f.write('\t'.join([n, h, why]) + '\n')
    summ = {
        'manifest_rows': len(man), 'j16_rows': len(j16), 'j16_rows_in_manifest_with_equal_values': len(j16_in_man), 'released_from_manifest': sum(1 for r in res if r['dst'].startswith('artifacts/') and r['src'] not in added),
        'added_documents': len(added), 'cited_and_left_out': sorted(cited_excluded), 'held_back': sorted(held), 'screen_rules': len(SCREEN), 'screen_cleared': sorted(r['src'] for r in res if r.get('screen_cleared')),
        'screen_hits_in_other_files': screen_other + paper_screen, 'screen_allowed_phrases': len(ALLOWED),
        'absent_in_folder': absent,
        'changed_files': sum(1 for r in res if r['changed']), 'changed_bytes': sum(r['new_size'] for r in res if r['changed']),
        'identical_files': sum(1 for r in res if not r['changed']),
        'host_replacements': sum(r['host'] for r in res) + sum(s[3]['host'] for s in srcrec),
        'uuid_replacements': sum(r['uuid'] for r in res) + sum(s[3]['uuid'] for s in srcrec),
        'dropped_members': sum(len(r['dropped']) for r in res),
        'paper_src_changed': [(s[0], s[3]['host'], s[3]['uuid']) for s in srcrec],
        'programs': collections.Counter(r[3] for r in prog),
        'bytes_artifacts': sum(r['new_size'] for r in res if r['dst'].startswith('artifacts/')),
    }
    json.dump(summ, open(os.path.join(R, 'build-summary.json'), 'w'), indent=1)
    print(json.dumps(summ, indent=1))
    if screen_other or paper_screen or held: print('SCREEN: %d document(s) held back, %d other file(s) with a match: decide before a release' % (len(held), len(screen_other) + len(paper_screen)), file=sys.stderr)

if __name__ == '__main__':
    main()
