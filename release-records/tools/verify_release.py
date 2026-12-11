#!/usr/bin/env python3
"""Prove that the released files differ from the files of the shared folder only by the replacement
of machine and session identifiers and by the members listed in release-records/LEFT-OUT.tsv.

Usage: verify_release.py DOCS TREE

For every row of TREE/release-records/FILES.tsv and every member of paper/paper-src.zip the folder file
and the released file are unpacked recursively (zip, tar.xz, xz) and compared member by member:
the released bytes must be the folder bytes with every match of
    mission-agent-<UUID> | mission-<UUID>      replaced by machine-<8 hex>   (also a host name cut after 8 digits)
    <UUID>                                      replaced by id-<8 hex>
and nothing else. The map identifier -> placeholder must be a function and injective over the whole
release. No salt is needed. Exit status 0 only if everything holds."""
import sys, os, re, io, zipfile, tarfile, lzma, hashlib, csv

UUID = rb'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}'
PAT = re.compile(rb'mission(?:-agent)?-(' + UUID + rb')(?![0-9a-fA-F])|(?<![0-9a-fA-F])(' + UUID + rb')(?![0-9a-fA-F])'
                 rb'|mission(?:-agent)?-([0-9a-f]{8})(?!-?[0-9a-fA-F])')
PH = re.compile(rb'(machine|id)-[0-9a-f]{8}')
fwd = {}; back = {}; errors = []; stats = {'leaves': 0, 'identical': 0, 'replaced': 0, 'replacements': 0, 'dropped': 0}

def sha(b): return hashlib.sha256(b).hexdigest()

def flatten(name, data, out):
    if data[:4] == b'PK\x03\x04':
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
            for m in z.infolist():
                if not m.is_dir(): flatten(name + '::' + m.filename, z.read(m), out)
            return
        except zipfile.BadZipFile: pass
    if name.endswith('.tar.xz'):
        tf = tarfile.open(fileobj=io.BytesIO(lzma.decompress(data)))
        for ti in tf.getmembers():
            if ti.isfile(): flatten(name + '::' + ti.name, tf.extractfile(ti).read(), out)
        return
    if name.endswith('.xz') and data[:6] == b'\xfd7zXZ\x00':
        out.append((name + ' (uncompressed)', lzma.decompress(data))); return
    out.append((name, data))

def cmp_leaf(name, a, b):
    stats['leaves'] += 1
    if a == b and not PAT.search(a):
        stats['identical'] += 1; return
    pos = 0; last = 0; n = 0
    for m in PAT.finditer(a):
        piece = a[last:m.start()]
        if not b.startswith(piece, pos): errors.append(name + ': bytes differ outside an identifier'); return
        pos += len(piece)
        p = PH.match(b, pos)
        kind = b'machine' if (m.group(1) or m.group(3)) else b'id'
        if not p or p.group(1) != kind: errors.append(name + ': identifier not replaced by a placeholder'); return
        u = (m.group(1) or m.group(2) or m.group(3)).lower(); t = p.group(0)[-8:]
        if fwd.setdefault(u, t) != t: errors.append(name + ': one identifier with two placeholders')
        if back.setdefault(t, u) != u: errors.append(name + ': one placeholder for two identifiers')
        pos = p.end(); last = m.end(); n += 1
    if b[pos:] != a[last:]: errors.append(name + ': bytes differ outside an identifier'); return
    stats['replaced'] += 1; stats['replacements'] += n

def compare(name, a, b, left_out):
    fa = []; fb = []
    flatten(name, a, fa); flatten(name, b, fb)
    db = dict(fb)
    if len(db) != len(fb): errors.append(name + ': duplicate member names')
    seen = set()
    for n, d in fa:
        n2 = PAT.sub(lambda m: b'*', n.encode()).decode()
        if n in db: cmp_leaf(n, d, db[n]); seen.add(n)
        elif n in left_out and left_out[n] == sha(d): stats['dropped'] += 1
        else: errors.append(n + ': missing in the release and not listed in LEFT-OUT.tsv')
    for n in db:
        if n not in seen: errors.append(n + ': in the release but not in the folder file')

def main():
    docs, tree = sys.argv[1:3]
    R = os.path.join(tree, 'release-records')
    left_out = {}
    for r in csv.reader(open(os.path.join(R, 'LEFT-OUT.tsv')), delimiter='\t'):
        left_out[r[0]] = r[1].split()[0]
    rows = list(csv.reader(open(os.path.join(R, 'FILES.tsv')), delimiter='\t'))[1:]
    nfiles = 0
    for r in rows:
        dst, src = r[0], r[3]
        a = open(os.path.join(docs, src), 'rb').read(); b = open(os.path.join(tree, dst), 'rb').read()
        if sha(a) != r[5]: errors.append(src + ': folder file is not the one the release was built from')
        if sha(b) != r[2]: errors.append(dst + ': released file differs from FILES.tsv')
        if r[7].startswith('byte-identical') and a != b: errors.append(dst + ': stated byte-identical, is not')
        if r[7].startswith('extract'):
            n = int(re.search(r'lines 1 to (\d+)', r[7]).group(1)); bl = b.splitlines(keepends=True)
            if not bl[0].startswith(b'> Extract for the public release') or bl[1] != b'\n' or hashlib.sha256(a).hexdigest().encode() not in bl[0]: errors.append(dst + ': header of the extract')
            cmp_leaf(src + ' (lines 1 to %d)' % n, b''.join(a.splitlines(keepends=True)[:n]), b''.join(bl[2:])); nfiles += 1; continue
        compare(src, a, b, left_out); nfiles += 1
    # the paper: PDF identical, sources member by member
    pa = open(os.path.join(docs, 'paper/hat-game-bound.pdf'), 'rb').read()
    if pa != open(os.path.join(tree, 'paper/hat-game-bound.pdf'), 'rb').read(): errors.append('paper PDF differs')
    z = zipfile.ZipFile(os.path.join(docs, 'paper/paper-src.zip')); nsrc = 0
    names = set()
    for m in z.infolist():
        if m.is_dir(): continue
        rel = os.path.join(tree, 'paper/src', m.filename.split('/', 1)[1]); names.add(os.path.normpath(rel))
        if not os.path.exists(rel): errors.append(m.filename + ': missing in paper/src'); continue
        compare('paper/paper-src.zip::' + m.filename, z.read(m), open(rel, 'rb').read(), left_out); nsrc += 1
    for d, _, fs in os.walk(os.path.join(tree, 'paper/src')):
        for f in fs:
            if os.path.normpath(os.path.join(d, f)) not in names: errors.append(os.path.join(d, f) + ': not a member of paper-src.zip')
    # programs/: copies of members of the released archives
    nprog = 0
    for r in list(csv.reader(open(os.path.join(R, 'PROGRAMS.tsv')), delimiter='\t'))[1:]:
        p = r[0]; rest = p[len('programs/'):]
        d = open(os.path.join(tree, p), 'rb').read()
        ok = False
        parts = rest.split('/')
        for i in range(1, len(parts)):
            ap = os.path.join(tree, 'artifacts', '/'.join(parts[:i]) + '.zip')
            if os.path.isfile(ap):
                try: ok = zipfile.ZipFile(ap).read('/'.join(parts[i:])) == d
                except KeyError: ok = False
                break
        if not ok: errors.append(p + ': not equal to the member of the released archive')
        if sha(d) != r[1]: errors.append(p + ': differs from PROGRAMS.tsv')
        nprog += 1
    print(f'files of FILES.tsv compared: {nfiles}; members of paper-src.zip compared: {nsrc}; programs compared: {nprog}')
    print(f"leaf members compared: {stats['leaves']}; without an identifier and identical: {stats['identical']}; "
          f"with replacements only: {stats['replaced']}; replacements: {stats['replacements']}; members left out as listed: {stats['dropped']}")
    print(f'distinct identifiers: {len(fwd)}; distinct placeholders: {len(back)}')
    print(f'errors: {len(errors)}')
    for e in errors[:50]: print('  ERROR', e)
    print('RESULT: ' + ('ONLY THE LISTED REPLACEMENTS AND OMISSIONS' if not errors else 'FAILED'))
    sys.exit(1 if errors else 0)

if __name__ == '__main__':
    main()
