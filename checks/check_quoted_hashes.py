#!/usr/bin/env python3
"""Check every sha256 quoted in README.md, REPRODUCING.md and AI-USE.md against the tree.
Usage: python3 checks/check_quoted_hashes.py      (from the root of the repository)"""
import csv, hashlib, io, lzma, os, re, sys, zipfile
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sha = lambda b: hashlib.sha256(b).hexdigest()
rows = list(csv.reader(open(os.path.join(root, 'checks/QUOTED-HASHES.tsv')), delimiter='\t'))[1:]
known = {(r[0], r[1]) for r in rows}; bad = 0
for d in ('README.md', 'REPRODUCING.md', 'AI-USE.md'):
    for h in set(re.findall(r'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])', open(os.path.join(root, d)).read())):
        if (d, h) not in known: print('NOT IN THE TABLE', d, h); bad += 1
for d, h, kind, what in rows:
    if kind == 'file': got = sha(open(os.path.join(root, what), 'rb').read()); ok = got == h
    elif kind == 'infile': ok = h.encode() in open(os.path.join(root, what), 'rb').read()
    else:
        a, m = what.split('::'); data = zipfile.ZipFile(os.path.join(root, a)).read(m)
        if kind == 'member': ok = sha(data) == h
        elif kind == 'xzmember': ok = sha(lzma.decompress(data)) == h
        else: ok = h.encode() in data
    print(('equal    ' if ok else 'DIFFERENT') + f' {kind:9s} {h}  {what}   (quoted in {d})')
    bad += not ok
print(f'{len(rows)} quoted hashes checked, {bad} failures')
print('QUOTED HASHES: ' + ('ALL EQUAL' if not bad else 'FAILED'))
sys.exit(1 if bad else 0)
