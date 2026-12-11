#!/usr/bin/env python3
# checks/j16_not_in_release.py TREE : which internal documents of the table of Section J.16 (aJ-docs.tex) are not in a build
# of the release.  TREE is the list of the files of the build (one line per file: path, tab, bytes, tab, sha256), as the
# release agent writes it (release/tree.txt of the project's folder).  A document PATH counts as released if the list has
# the line artifacts/PATH.  Output: checks/j16-not-in-release.txt.  Run in the paper directory, after checks/gen_aJ_docs.py.
import re, sys, os, hashlib, datetime
tree = open(sys.argv[1], 'rb').read()
T = {l.split('\t')[0]: l.split('\t') for l in tree.decode().split('\n') if l.strip()}
rows = re.findall(r'\\path\{([^}]*)\}&([0-9{},]+)&\\texttt\{([0-9a-f]{32})\\allowbreak ([0-9a-f]{32})\}', open('aJ-docs.tex').read())
PIN = {}
for l in open('checks/pinned.txt'):
    if l.strip() and not l.startswith('#'):
        h, b, p = l.rstrip('\n').split('  ', 2); PIN[p] = (h, int(b))
S = os.environ.get('HATS_FOLDER')
old = set(re.findall(r'\\path\{([^}]*)\}&', open('../paper-stage8-full/aJ-docs.tex').read())) if os.path.exists('../paper-stage8-full/aJ-docs.tex') else None
out = []; n = 0
for p, b, h1, h2 in rows:
    if 'artifacts/' + p in T: continue
    n += 1; rem = []
    if p in PIN and S and os.path.exists(S + p):
        cur = hashlib.sha256(open(S + p, 'rb').read()).hexdigest()
        if cur != h1 + h2: rem.append('the folder holds a later version (%d bytes, sha256 %s); the table keeps the version that the paper names' % (os.path.getsize(S + p), cur))
    if p == 'STATUS.md' and 'status/STATUS.md' in T: rem.append('the build has an extract of it, status/STATUS.md')
    if p == 'literature/credit-and-review.md': rem.append('stays out: left out by the release agent on purpose (it holds a table of named researchers; Section 10 of the paper, exception (b))')
    if p == 'STATUS-log-continued.md': rem.append('stays out (Section 10 of the paper, exception (c))')
    if p in ('verification2/paper-stage8-check.md', 'verification2/paper-stage8-check.zip'): rem.append('stays out by a decision of the orchestrator of 10 December 2026 (Section 10 of the paper, exception (e))')
    if old is not None and p not in old: rem.append('new row of the table since stage 8')
    out.append('%s%s  %s  %s%s' % (h1, h2, b.replace('{,}', ''), p, ('  # ' + '; '.join(rem)) if rem else ''))
d = datetime.datetime.now(datetime.timezone.utc)
head = ['# paper/checks/j16-not-in-release.txt : the internal documents of the table of Section J.16 of the paper',
        '# (stage 10: %d rows) that are not in the build of the release of 10 December 2026 that holds stage 8 of the paper.' % len(rows),
        '# List of the files of that build: release/tree.txt of the folder as it stood at 21:08 UTC of that day, %d lines, sha256 %s.' % (len(T), hashlib.sha256(tree).hexdigest()),
        '# A document PATH counts as released if that list has the line artifacts/PATH.  Not released: %d of %d.' % (n, len(rows)),
        '# Rows with the remark "stays out" are not to be added to the release; the other rows are to be added (for a row with the',
        '# remark "the folder holds a later version", in the version of the folder).',
        '# Made by checks/j16_not_in_release.py of the sources of the paper, %s UTC, by the clock of the machine of the' % d.strftime('%-d %B %Y, %H:%M'),
        '# reductions agent (the writer of the paper).  Sub-agent task: none.',
        '# Columns: sha256 and bytes as in table J.16; path; after #, a remark.']
open('checks/j16-not-in-release.txt', 'w').write('\n'.join(head + out) + '\n')
print('table J.16:', len(rows), 'rows; released:', len(rows) - n, '; not released:', n)
